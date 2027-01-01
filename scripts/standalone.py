"""Validate, render and publish each registered chapter as one offline HTML file."""
import argparse
import base64
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
import hashlib
import html
from html.parser import HTMLParser
import io
import json
import mimetypes
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tarfile
from tempfile import NamedTemporaryFile, TemporaryDirectory
from urllib.parse import unquote, urlsplit
from urllib.request import urlopen

import lookup
import validate

HERE = Path(__file__).resolve().parent
CACHE = HERE / "standalone_cache"
ROOT = HERE.parent
BOOK = ROOT / "_book"
EXPORT = HERE / "standalone_files" / "配布用"
READER = HERE / "standalone_reader.html"
XREF = HERE / "xref.lua"
MATHJAX = "https://registry.npmjs.org/mathjax/-/mathjax-3.2.2.tgz"
INTEGRITY = "Bt+SSVU8eBG27zChVewOicYs7Xsdt40qm4+UpHyX7k0/O9NliPc+x77k1/FEsPsjKPZGJvtRZM1vO+geW0OhGw=="


def encoded(content):
    return base64.b64encode(content).decode("ascii")


def uri(mime, content):
    return f"data:{mime};base64,{encoded(content)}"


@lru_cache(maxsize=1)
def mathjax():
    """The full SVG build carries its own glyphs and needs no web fonts."""
    cache = CACHE / MATHJAX.rsplit("/", 1)[1]
    if cache.is_file():
        data = cache.read_bytes()
    else:
        print(f"MathJax 3.2.2 を取得中 {MATHJAX}")
        try:
            with urlopen(MATHJAX, timeout=90) as response:
                data = response.read()
        except OSError as exc:
            raise ValueError(f"MathJax の初回取得にはインターネット接続が必要です。{exc}") from exc
    if encoded(hashlib.sha512(data).digest()) != INTEGRITY:
        raise ValueError(f"MathJax の整合性チェックに失敗しました。{cache} を退避して再実行してください。")
    if not cache.is_file():
        cache.parent.mkdir(exist_ok=True)
        with NamedTemporaryFile(dir=CACHE, delete=False) as tmp:
            tmp.write(data)
        Path(tmp.name).replace(cache)
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as pkg:
        script = pkg.extractfile("package/es5/tex-svg-full.js").read()
        license_text = pkg.extractfile("package/LICENSE").read().decode()
    return (
        '<script type="text/plain" id="mathjax-license">MathJax 3.2.2, MathJax Consortium\n'
        + license_text + '</script>\n'
        '<script>window.MathJax={svg:{fontCache:"global"},'
        'options:{enableMenu:false},tex:{processEscapes:true}};</script>\n'
        f'<script defer src="{uri("text/javascript", script)}"></script>'
    )


MATH = re.compile(r'<span class="math (inline|display)">(.*?)</span>', re.S)


def math_markup(page, quarto):
    """Keep readable MathML even in viewers that do not execute JavaScript.

    The normal reader passes the original TeX (including tags) to MathJax.
    Use Pandoc's JSON input so no Markdown escaping can change a formula.
    """
    expressions = list(MATH.finditer(page))
    if not expressions:
        return page
    blocks = []
    for match in expressions:
        kind = "InlineMath" if match[1] == "inline" else "DisplayMath"
        tex = re.sub(r"\\tag\{[\d.]+\}", "", html.unescape(match[2][2:-2])).strip()
        blocks.append({"t": "Para", "c": [{"t": "Math", "c": [{"t": kind}, tex]}]})
    cmd = [quarto, "pandoc"]
    doc = json.loads(subprocess.check_output(cmd + ["-f", "markdown", "-t", "json"], input=b""))
    doc["blocks"] = blocks
    # Avoid losing chunks of large stdout streams in the Windows Quarto wrapper.
    with TemporaryDirectory() as tmp:
        source = Path(tmp) / "formulas.json"
        target = Path(tmp) / "formulas.html"
        source.write_text(json.dumps(doc), encoding="utf-8")
        subprocess.run(cmd + ["-f", "json", "-t", "html", "--mathml", "--wrap=none",
                              "--fail-if-warnings", str(source), "-o", str(target)], check=True)
        result = target.read_text(encoding="utf-8")
    math = re.findall(r"<math .*?</math>", result, re.S)
    annotations = re.findall(r"<annotation [^>]*>(.*?)</annotation>", result, re.S)
    if (len(math) != len(blocks) or
            [html.unescape(s) for s in annotations] != [b["c"][0]["c"][1] for b in blocks]):
        raise ValueError("Incomplete MathML conversion")
    formulas = iter(math)

    def fallback(match):
        markup = re.sub(r"<annotation .*?</annotation>", "", next(formulas), flags=re.S)
        tag = re.search(r"\\tag\{([\d.]+)\}", match[2])
        if tag:
            markup += f'<span class="offline-tag">({tag[1]})</span>'
        raw = html.escape(html.unescape(match[2]), quote=True)
        return f'<span class="math {match[1]}" data-tex="{raw}">{markup}</span>'

    return MATH.sub(fallback, page)


POPUP_ID = re.compile(r"^(?:def|thm|prp|lem|cor|exm|eq|fig|tbl)-")
REF_NUMBER = re.compile(r'<script\b[^>]*\bdata-ref-number\b[^>]*>(.*?)</script>', re.S)


class Excerpts(HTMLParser):
    """Slice complete Quarto elements, including nested divs and numbered formulas."""
    def __init__(self, source):
        super().__init__()
        self.source = source
        self.lines = [0] + [m.end() for m in re.finditer("\n", source)]
        self.section = ""
        self.stack = []
        self.items = {}
        self.feed(source)
        self.close()

    def position(self):
        line, column = self.getpos()
        return self.lines[line - 1] + column

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "section" and "level2" in a.get("class", "").split():
            self.section = a.get("data-number", "")
        if tag not in ("div", "span", "figure", "table"):
            return
        key = a.get("id", "")
        if self.stack or POPUP_ID.match(key):
            self.stack.append((tag, key, self.position()))

    def handle_endtag(self, tag):
        if not self.stack or self.stack[-1][0] != tag:
            return
        _, key, start = self.stack.pop()
        if POPUP_ID.match(key):
            end = self.source.index(">", self.position()) + 1
            # A nested phrase is plain prose in a read-only excerpt or book index.
            self.items[key] = {"section": self.section, "html": REF_NUMBER.sub("", self.source[start:end])}


@dataclass
class Chapter:
    path: Path
    label: str
    ids: set[str]
    headings: dict[str, str]
    filename: str
    excerpts: dict


def plain(markup):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", markup)).split())


def chapters(quarto):
    # Use Quarto's YAML parser so quoted paths, comments and parts work as in render.
    with TemporaryDirectory() as folder:
        result = Path(folder) / "book.json"
        subprocess.run([quarto, "inspect", ".", str(result)], check=True)
        config = json.loads(result.read_text(encoding="utf-8"))["config"]
    if config["project"].get("output-dir", "_book") != "_book":
        raise ValueError("このスクリプトでは project.output-dir に _book を指定してください。")
    book = config["book"]

    def flatten(items):
        for item in items:
            if isinstance(item, str) and item.endswith(".md"):
                yield item
            elif isinstance(item, dict) and "chapters" in item:
                yield from flatten(item["chapters"])
            else:
                raise ValueError(f"book.chapters の対象は Markdown (.md) です。確認してください {item}")

    entries = list(flatten(book["chapters"]))
    if not any(Path(item) != Path("index.md") for item in entries):
        raise ValueError("配布対象の章がありません。章親ファイルを作成し、_quarto.yml の "
                         "book.chapters に index.md に続けて登録してください。")
    title = str(book.get("title") or "").strip()
    if not title or "{{" in title:
        raise ValueError("_quarto.yml の book.title に書籍名を設定してください。")
    lines = validate.read(ROOT / "_quarto.yml").splitlines()
    locations = [(next((i for i, line in enumerate(lines, 1) if name in line), "?"), name)
                 for name in entries]
    expected_refs = Counter()
    expected_phrases = Counter()
    if not validate.check(locations, expected_refs, expected_phrases):
        raise ValueError("機械的整合性チェックに失敗しました。上記の ERROR を確認してください。")
    return title, [BOOK / Path(name).with_suffix(".html") for name in entries], expected_refs, expected_phrases


def metadata(path, title):
    page = validate.read(path)
    main = re.search(r"<main\b.*?</main>", page, re.S)
    if not main:
        raise ValueError(f"本文が見つかりません {path}")
    ids = {html.unescape(key) for key in re.findall(r'<[^>]*?\sid="([^"]+)"', main[0])}
    headings = {
        html.unescape(key): plain(label)
        for key, label in re.findall(
            r'<h[1-6]\b[^>]*data-anchor-id="([^"]+)"[^>]*>(.*?)</h[1-6]>', main[0], re.S)
    }
    for key, label in re.findall(
            r'<div id="([^"]+)" class="theorem(?: [^"]+)?">\s*<p><span class="theorem-title">(.*?)</span>',
            main[0], re.S):
        headings[html.unescape(key)] = plain(label)
    excerpts = Excerpts(main[0]).items
    if path == BOOK / "index.html":
        return Chapter(path, "はじめに", ids, headings, "", excerpts)
    heading = re.search(r"<h1\b[^>]*>(.*?)</h1>", main[0], re.S)
    if not heading:
        raise ValueError(f"章の見出しがありません {path}")
    number = re.search(r'<span class="chapter-number">([^<]+)</span>', heading[1])
    if not number:
        raise ValueError(f"章番号がありません。章の H1 と自動採番設定を確認してください {path}")
    name = plain(heading[1][number.end():])
    if not name:
        raise ValueError(f"章名がありません {path}")
    label = f"第{plain(number[1])}章"
    # Leave headroom for the project path and staging directory on Windows.
    def safe(value, length):
        return re.sub(r'[<>:"/\\|?*\x00-\x1f]', "＿", value)[:length].strip(" .") or "無題"
    filename = f"{safe(title, 48)}_{safe(label, 12)}_{safe(name, 55)}.html"
    return Chapter(path, f"{label}「{name}」", ids, headings, filename, excerpts)


def local(name, base):
    url = urlsplit(html.unescape(name))
    if url.scheme or url.netloc:
        raise ValueError(f"外部リソースを埋め込めません {name[:120]}")
    path = (base / unquote(url.path)).resolve()
    if not path.is_relative_to(BOOK) or not path.is_file() or not path.stat().st_size:
        raise ValueError(f"ビルド内に有効なファイルがありません {name[:120]}")
    return path


def asset(name, base):
    if name.startswith("data:"):
        return name
    path = local(name, base)
    mime = {".svg": "image/svg+xml", ".woff": "font/woff", ".woff2": "font/woff2"}.get(
        path.suffix.lower()) or mimetypes.guess_type(path.name)[0]
    if not mime:
        raise ValueError(f"形式を判別できません {path}")
    return uri(mime, path.read_bytes())


def stylesheet(match, base):
    path = local(match[1], base)
    css = validate.read(path)
    css = re.sub(r'@import\s*"https://fonts\.googleapis\.com/[^"]+";', '', css)
    if "@import" in css:
        raise ValueError(f"未対応の CSS @import {path}")
    def embed(url):
        name = url[2].strip()
        if name.startswith(("data:", "#")):
            return url[0]
        return 'url("' + asset(name, path.parent) + '")'
    css = re.sub(r"""url\(\s*(['"]?)(.*?)\1\s*\)""", embed, css)
    return match[0].replace(match[1], uri("text/css", css.encode()))


def javascript(match, base, has_math):
    src = match[1]
    if src.startswith("https://cdn.jsdelivr.net/npm/mathjax@"):
        return mathjax() if has_math else ""
    if src.startswith("https://cdnjs.cloudflare.com/polyfill/") or "/quarto-search/" in src:
        return ""
    path = local(src, base)
    if path.parent.name in {"tabsets", "scrollable-regions"}:
        return ""  # imported by quarto.js
    js = validate.read(path)
    if path.name == "quarto.js":
        def module_url(dep):
            source = local(dep[1], path.parent).read_bytes()
            if dep[1] == "./tabsets/tabsets.js":
                # Quarto reads tab settings on every pageshow, even without tabs.
                # Scope this guard to the bundled module, never replace window.localStorage.
                source = b"""const localStorage = {
  getItem(key) { try { return window.localStorage.getItem(key); } catch { return null; } },
  setItem(key, value) { try { window.localStorage.setItem(key, value); } catch {} }
};
""" + source
            return uri("text/javascript", source)
        js = re.sub(r'(?m)(?<=from ")(\./[^"]+\.js)(?=";)', module_url, js)
    return match[0].replace(src, uri("text/javascript", js.encode()))


def navigation(page):
    page = re.sub(r'<link [^>]*rel="(?:prev|next)"[^>]*>', '', page)
    page = re.sub(r'<meta name="quarto:offset"[^>]*>', '', page)
    page = re.sub(r'<script id="quarto-search-options".*?</script>', '', page, flags=re.S)
    page = re.sub(r'<nav class="page-navigation".*?</nav>',
                  '<nav class="page-navigation"><a href="#quarto-document-content">↑ 章の先頭へ</a></nav>',
                  page, flags=re.S)
    # Reuse top-level TOC entries, including unnumbered or formatted headings.
    toc = re.search(r'<nav id="TOC".*?</nav>', page, re.S)
    links = []
    depth = 0
    if toc:
        for token in re.finditer(r'<ul\b|</ul>|<a href="(#[^"]+)"[^>]*>(.*?)</a>', toc[0], re.S):
            if token[1] is None:
                depth += 1 if token[0] == "<ul" else -1
            elif depth == 1:
                label = re.sub(r'<span class="header-section-number">([^<]+)</span>',
                               r'<b>\1</b>', token[2])
                links.append(f'<li><a href="{token[1]}">{label}</a></li>')
    menu = '<ul id="chapter-menu" class="list-unstyled">' + "".join(links) + '</ul>'
    page, count = re.subn(r'(<div class="sidebar-menu-container">).*?(?=</div>\s*</nav>)',
                          lambda m: m[1] + menu, page, count=1, flags=re.S)
    if not count:
        raise ValueError("Quarto のサイドバーが見つかりません。")
    return page


def anchors(page, chapter, catalog):
    excerpts = {}
    def convert(m):
        href = m[1]
        if href.startswith(("#", "data:", "https://", "http://", "mailto:", "tel:")):
            return m[0]
        if 'class="lightbox' in m[0]:
            data = asset(href, chapter.path.parent)
            return m[0].replace(href, data).replace("<a ", '<a data-type="image" ')
        url = urlsplit(html.unescape(href))
        root = (chapter.path.parent / unquote(url.path)).resolve()
        if root == BOOK:
            return m[0].replace(href, "#quarto-document-content")
        target = catalog.get(root)
        fragment = unquote(url.fragment)
        # Quarto can link directly to a chapter without a fragment.
        if not target or (fragment and fragment not in target.ids):
            raise ValueError(f"{chapter.path.name} 参照先が見つかりません {href}")
        if target == chapter:
            return m[0].replace(href, "#" + (url.fragment or "quarto-document-content"))
        # Point to the shared dialog. Keep the target distinct from its DOM id.
        ref = fragment if POPUP_ID.match(fragment) else f"{target.path.relative_to(BOOK).as_posix()}#{fragment}"
        if ref not in excerpts:
            if POPUP_ID.match(fragment):
                if fragment not in target.excerpts:
                    raise ValueError(f"{chapter.path.name} 参照本文が見つかりません {href}")
                item = target.excerpts[fragment]
                # Images are relative to the original chapter, not the referring one.
                markup = re.sub(r'<img\b[^>]*?\ssrc="([^"]+)"[^>]*>',
                                lambda img: img[0].replace(img[1], asset(img[1], target.path.parent)),
                                item["html"])
                excerpts[ref] = dict(item, html=markup, id=fragment)
            else:
                detail = target.headings.get(fragment, "#" + fragment) if fragment else ""
                location = f"{target.label} {detail}".strip()
                excerpts[ref] = {"section": "", "html": f"<p>{html.escape(location)}</p>"}
        return m[0].replace(f'href="{href}"',
                            f'href="#book-xref" data-offline-ref="{html.escape(ref)}"')
    page = re.sub(r'<a\b[^>]*?\shref="([^"]+)"[^>]*>', convert, page)
    return page, excerpts


def embed_excerpts(page, entries):
    # Keep excerpts out of chapter search, MathJax startup and Quarto's link processing.
    data = json.dumps(entries, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    block = f'<script type="application/json" id="book-xref-data">{data}</script>'
    return page.replace("</body>", block + "\n</body>")


class Audit(HTMLParser):
    """Check actual tags, not strings in code samples or embedded JavaScript."""
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = set()
        self.popup_keys = set()
        self.external_keys = Counter()
        self.phrases = Counter()
        self.math = self.fallback = self.images = self.tables = self.refs = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = (a.get("class") or "").split()
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "span" and "math" in classes:
            self.math += 1
        self.fallback += tag == "math"
        self.images += tag == "img"
        self.tables += tag == "table"
        self.refs += tag == "a" and "quarto-xref" in classes
        if tag == "a" and "book-phrase" in classes:
            key = a.get("data-book-ref") or a.get("data-offline-ref") or a["href"].removeprefix("#")
            self.phrases[key] += 1
        if tag == "a" and a.get("href") == "#book-xref":
            if "data-book-ref" in a:
                self.external_keys[a["data-book-ref"]] += 1
            else:
                self.popup_keys.add(a.get("data-offline-ref", ""))
        if "srcset" in a or tag in {"iframe", "object", "embed", "base"}:
            raise ValueError(f"単体配布に未対応の要素です <{tag}>")
        for key in ("src", "href", "poster", "xlink:href"):
            if key not in a:
                continue
            url = a[key] or ""
            if url.startswith("data:"):
                continue
            if url.startswith("#"):
                if len(url) > 1:
                    self.links.add(unquote(url[1:]))
                continue
            if tag == "a" and "quarto-xref" not in classes and url.startswith(
                    ("https://", "http://", "mailto:", "tel:")):
                continue  # Links explicitly followed by the reader are not dependencies.
            raise ValueError(f"未埋め込みのリンク <{tag}> {url[:100]}")


def package(chapter, catalog, dest, quarto, library):
    base = chapter.path.parent
    source = validate.read(chapter.path)
    # Preserve the figure description for readers without the lightbox.
    page = re.sub(r'(<a [^>]*class="lightbox"[^>]*title="([^"]*)"[^>]*>\s*<img )(?![^>]*\balt=)',
                  lambda m: m[1] + f'alt="{m[2]}" ', navigation(source))
    page, excerpts = anchors(page, chapter, catalog)
    for key in re.findall(r'<a href="#([^"]+)" class="quarto-xref"', page):
        if POPUP_ID.match(key) and key not in chapter.excerpts:
            raise ValueError(f"{chapter.label} ポップアップの参照先がありません #{key}")
    page = re.sub(r'<!--\s*(?:FIGURE_SPEC|CODE_CHECK)\b.*?-->', '', page, flags=re.S)
    page = math_markup(page, quarto)
    external = lookup.DATA.search(page)
    embedded = json.loads(external[1]) if external else {}
    has_math = ('data-tex="' in page or any(MATH.search(item["html"]) for item in excerpts.values())
                or any(MATH.search(item["html"]) for item in embedded.values()))

    def picture(m):
        return m[0].replace('src="' + m[1] + '"', 'src="' + asset(m[1], base) + '"')
    page = re.sub(r'<img\b[^>]*?\ssrc="([^"]+)"[^>]*>', picture, page)
    page = re.sub(r'<link [^>]*href="([^"]+\.css(?:\?[^"]*)?)"[^>]*>',
                  lambda m: stylesheet(m, base), page)
    page = re.sub(r'<script [^>]*src="([^"]+)"[^>]*></script>',
                  lambda m: javascript(m, base, has_math), page)
    if has_math and 'id="mathjax-license"' not in page:
        page = page.replace("</head>", mathjax() + "\n</head>", 1)
    policy = ('<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; '
              'script-src data: \'unsafe-inline\'; style-src data: \'unsafe-inline\'; '
              'img-src data:; font-src data:; connect-src \'none\'; base-uri \'none\'; form-action \'none\'">')
    page = page.replace("<head>", "<head>\n" + policy, 1)
    page = page.replace("</body>", validate.read(READER) + "\n</body>")
    page = embed_excerpts(page, excerpts)
    path = dest / chapter.filename
    path.write_bytes(page.encode("utf-8"))
    audit = Audit()
    audit.feed(validate.read(path))
    audit.close()
    if audit.links - audit.ids:
        raise ValueError(f"{chapter.label} 未解決のリンク {sorted(audit.links - audit.ids)}")
    if audit.popup_keys != excerpts.keys():
        raise ValueError(f"{chapter.label} 他章参照とポップアップの内容が一致しません")
    local_phrases = {key: count for key, count in audit.phrases.items() if ":" not in key}
    missing = local_phrases.keys() - chapter.excerpts.keys() - excerpts.keys()
    numbers = REF_NUMBER.findall(page)
    if missing or len(numbers) != sum(local_phrases.values()) or any(not re.search(r"\d", n) for n in numbers):
        raise ValueError(f"{chapter.label} 語句リンクの参照先または番号が未解決です {sorted(missing)}")
    if embedded != {key: library.resolve(key) for key in audit.external_keys}:
        raise ValueError(f"{chapter.label} 他書参照と索引の内容が一致しません")
    if (not {"chapter-find", "quarto-document-content", "chapter-menu", "book-xref",
             "book-xref-data"} <= audit.ids
            or 'id="quarto-html-after-body"' not in page
            or not chapter.ids <= audit.ids or policy not in page
            or (has_math and "mathjax-license" not in audit.ids)
            or audit.math != audit.fallback or audit.math < len(MATH.findall(source))
            or audit.images != len(re.findall(r"<img\b", source))
            or audit.tables != len(re.findall(r"<table\b", source))
            or audit.refs != source.count('class="quarto-xref"')):
        raise ValueError(f"{chapter.label} HTML の検証に失敗しました。"
                         f"数式 {audit.math}/{audit.fallback} 画像 {audit.images} "
                         f"表 {audit.tables} 参照 {audit.refs} ID差分 {chapter.ids - audit.ids}")
    print(f"  OK {path.name}  数式 {audit.math} 画像 {audit.images} 表 {audit.tables} "
          f"相互参照 {audit.refs} 他章参照先 {len(excerpts)} 他書参照先 {len(embedded)} ({path.stat().st_size:,} bytes)")
    # file:// cannot fetch a neighboring chapter. Keep the actual Quarto links for navigation.
    indexed = {key: item for key, item in excerpts.items() if "id" in item}
    if indexed:
        chapter.path.write_bytes(embed_excerpts(source, indexed).encode("utf-8"))
    return audit.external_keys, audit.phrases


def publish(stage):
    # Both moves stay on the same volume. Never merge old and new chapters.
    previous = CACHE / "previous"
    for directory in (previous, EXPORT):
        if directory.is_symlink() or (directory.exists() and directory.resolve() != directory):
            raise ValueError(f"リンク先には出力できません {directory}")
        if directory.exists() and any(not f.is_file() or f.suffix != ".html" for f in directory.iterdir()):
            raise ValueError(f"HTML以外のファイルを別の場所に移動してください {directory}")
    if not EXPORT.exists() and previous.exists():
        previous.rename(EXPORT)  # Recover an interrupted swap.
    if EXPORT.exists():
        if previous.exists():
            previous.rename(stage.parent / "expired")
        EXPORT.rename(previous)
    try:
        stage.rename(EXPORT)
    except BaseException:
        if previous.exists() and not EXPORT.exists():
            previous.rename(EXPORT)
        raise


def build(quarto):
    os.chdir(ROOT)
    print(f"[1/4] Python {sys.version.split()[0]} / Quarto")
    subprocess.run([quarto, "--version"], check=True)
    if not READER.is_file():
        raise FileNotFoundError(READER)
    print("[2/4] 章一覧の取得・機械的整合性チェック")
    title, paths, expected_refs, expected_phrases = chapters(quarto)
    code = lookup.registration(ROOT)
    revision = lookup.fingerprint(ROOT) if code else None
    print("[3/4] quarto render")
    subprocess.run([quarto, "render", f"--lua-filter={XREF}"], check=True,
                   env=dict(os.environ, BOOK_PYTHON=sys.executable))
    if not (BOOK / "index.html").stat().st_size:
        raise ValueError("_book/index.html が空です。")
    catalog = {path: metadata(path, title) for path in paths}
    print("[4/4] 章ごとの埋め込み・検証")
    CACHE.mkdir(exist_ok=True)
    EXPORT.parent.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=CACHE) as work:
        stage = Path(work) / "html"
        stage.mkdir()
        library = lookup.Library()
        rendered_refs = Counter()
        rendered_phrases = Counter()
        for chapter in catalog.values():
            if not chapter.filename:
                continue
            if (stage / chapter.filename).exists():
                raise ValueError(f"出力名が重複しています {chapter.filename}")
            external, phrases = package(chapter, catalog, stage, quarto, library)
            rendered_refs.update(external)
            rendered_phrases.update(phrases)
        if rendered_phrases != expected_phrases:
            raise ValueError(f"語句リンクの件数が原稿と一致しません。欠落 {expected_phrases - rendered_phrases} "
                             f"追加 {rendered_phrases - expected_phrases}")
        if rendered_refs != expected_refs:
            raise ValueError(f"他書参照の件数が原稿と一致しません。欠落 {expected_refs - rendered_refs} "
                             f"追加 {rendered_refs - expected_refs}")
        if not any(stage.iterdir()):
            raise ValueError("配布用の章がありません。")
        if code:
            staged_index = Path(work) / "book-index.json"
            lookup.export_index(staged_index, code, title, catalog.values(), asset, revision)
        publish(stage)
        if code:
            staged_index.replace(ROOT / lookup.INDEX)
    print(f"生成完了 {EXPORT}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quarto", default=shutil.which("quarto") or "quarto")
    parser.add_argument("--open", action="store_true")
    args = parser.parse_args()
    try:
        build(args.quarto)
        if args.open:
            try:
                os.startfile(EXPORT)
            except OSError as exc:
                sys.exit(f"HTML は生成済みです。フォルダを開けませんでした {EXPORT} ({exc})")
    except Exception as exc:
        sys.exit(f"ERROR {type(exc).__name__}: {exc}")
