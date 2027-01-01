r"""教科書間の参照用索引。Python 3.10 以上、外部ライブラリ不要。

各教科書のルートで実行します。
  .\scripts\lookup.cmd --list
  .\scripts\lookup.cmd "量化子の否定" "逆写像の存在" --limit 1
  .\scripts\lookup.cmd "[xref:set:thm-01-03-quantifier-negation]" --detail
  .\scripts\lookup.cmd --check

原稿には検索結果の [xref:書籍ID:項目ID] をそのまま貼ります。
例　[xref:set:thm-01-03-quantifier-negation]より、…
自書内の番号参照は @thm-... を使います。例示する記法はコードで囲みます。
語句リンクは自書内なら [表示語句](@項目ID)、他書なら [表示語句](xref:書籍ID:項目ID) です。
他書参照の直後に半角の丸括弧を続けるときは空白を入れます。

新しい教科書を他書から参照できるようにする場合は、数学/ または IT/ の
教科書で一度だけ --register 書籍ID を実行し、scripts/book-id.txt を保持します。
参照される本の standalone.cmd が成功すると、その本の索引が更新されます。
参照する本は preview.cmd で確認し、standalone.cmd で配布版に反映します。
索引は scripts/standalone_cache 内の生成物です。別のPCでも先に参照先をビルドします。
"""
import argparse
import hashlib
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REGISTRATION = Path("scripts/book-id.txt")
INDEX = Path("scripts/standalone_cache/book-index.json")
BOOK = r"[a-z][a-z0-9-]*"
LABEL = r"(?:def|thm|prp|lem|cor|exm|eq|fig|tbl)-[a-zA-Z0-9_-]+"
KEY = rf"{BOOK}:{LABEL}"
TOKEN = re.compile(rf"\[xref:({KEY})\]")
DATA = re.compile(r'<script [^>]*id="book-external-data"[^>]*>(.*?)</script>', re.S)


def registration(root):
    marker = root / REGISTRATION
    if not marker.is_file():
        return None
    name = marker.read_text(encoding="utf-8-sig").strip()
    if not re.fullmatch(BOOK, name):
        raise ValueError(f"{marker} 書籍IDには英小文字で始まる英小文字・数字・ハイフンを使用してください")
    return name


def books():
    roots = {}
    for group in ("数学", "IT"):
        for marker in sorted((ROOT.parent.parent / group).glob(f"*/{REGISTRATION.as_posix()}")):
            root = marker.resolve().parents[1]
            code = registration(root)
            if code in roots:
                raise ValueError(f"書籍ID {code} が重複しています {roots[code]} / {root}")
            roots[code] = root
    return roots


def fingerprint(root):
    digest = hashlib.sha256()
    files = [root / "_quarto.yml", root / "index.md", *sorted((root / "chapters").rglob("*.md")),
             *sorted((root / "assets/figures").rglob("*"))]
    for path in files:
        if path.is_file():
            digest.update(path.relative_to(root).as_posix().encode())
            digest.update(hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


class Fragment(HTMLParser):
    """Keep static text, TeX, tables and embedded images. Never follow nested references."""
    tags = set("div p span strong em b i sub sup ol ul li br blockquote code pre figure figcaption "
               "table caption thead tbody tfoot tr th td colgroup col img dl dt dd small hr".split())

    def __init__(self, source, image):
        super().__init__()
        self.image = image
        self.parts = []
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attrs):
        if tag not in self.tags:
            return
        fields = {k: v for k, v in attrs if k in ("class", "type", "start", "rowspan", "colspan", "alt") and v}
        if tag == "img":
            url = self.image(dict(attrs)["src"])
            if not url.startswith("data:image/"):
                raise ValueError("索引に埋め込めない画像形式です")
            fields["src"] = url
        attributes = "".join(f' {k}="{html.escape(v)}"' for k, v in fields.items())
        self.parts.append(f"<{tag}{attributes}>")

    def handle_data(self, data):
        self.parts.append(html.escape(data, quote=False))

    def handle_endtag(self, tag):
        if tag in self.tags and tag not in ("img", "br", "col", "hr"):
            self.parts.append(f"</{tag}>")


def plain(markup):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", markup)).split())


def export_index(path, code, title, chapters, asset, revision):
    items = {}
    for chapter in chapters:
        for key, item in chapter.excerpts.items():
            if not item["section"] or key in items:
                raise ValueError(f"{chapter.path.name} 節番号が未確定または重複したID #{key}")
            fragment = Fragment(item["html"], lambda url: asset(url, chapter.path.parent))
            markup = "".join(fragment.parts)
            caption = re.search(r'<(?:span class="theorem-title"><strong|figcaption[^>]*)>(.*?)</(?:strong|figcaption)>', markup, re.S)
            name = plain(caption[1]) if caption else plain(markup)[:84]
            items[key] = dict(section=item["section"], name=name, html=markup)
    if fingerprint(ROOT) != revision:
        raise ValueError("ビルド中に原稿が変更されました。再実行してください")
    data = dict(version=1, code=code, title=title, revision=revision, items=items)
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"  書籍索引 {code}  {len(items)} 件")


class Library:
    def __init__(self):
        self.roots = books()
        self.cache = {}

    def load(self, code):
        if code not in self.roots:
            raise ValueError(f"未登録の書籍ID {code}")
        if code not in self.cache:
            root = self.roots[code]
            path = root / INDEX
            data = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
            if (data.get("version") != 1 or data.get("code") != code
                    or data.get("revision") != fingerprint(root)):
                raise ValueError(f"{code} の索引が未生成または古い状態です。{root / 'scripts/standalone.cmd'} を実行してください")
            self.cache[code] = data
        return self.cache[code]

    def resolve(self, key):
        if not re.fullmatch(KEY, key):
            raise ValueError(f"教科書間参照の書式が不正です [xref:{key}]")
        code, label = key.split(":")
        if self.roots.get(code) == ROOT:
            raise ValueError(f"同じ教科書の参照には @{label} または [表示語句](@{label}) を使用してください")
        data = self.load(code)
        if label not in data["items"]:
            raise ValueError(f"参照先がありません [xref:{key}]")
        item = data["items"][label]
        return {"label": f"［{data['title']} §{item['section']}］", "html": item["html"]}


def check_exports(library):
    """Compare just the excerpts used in each published chapter with today's catalog."""
    stale = 0
    files = sorted((ROOT / "scripts/standalone_files/配布用").glob("*.html"))
    if not files:
        raise ValueError("配布用 HTML がありません")
    for path in files:
        match = DATA.search(path.read_text(encoding="utf-8"))
        if match:
            for key, saved in json.loads(match[1]).items():
                if saved != library.resolve(key):
                    print(f"更新あり {path.name} [xref:{key}]")
                    stale += 1
    print(f"{len(files)} 章を確認、更新が必要な他書参照 {stale} 件")
    return int(bool(stale))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("terms", nargs="*", help="名称、ID、参照記法。複数指定可")
    parser.add_argument("--book", help="検索対象の書籍ID")
    parser.add_argument("--limit", type=int, default=5, help="検索語ごとの最大件数（初期値5）")
    parser.add_argument("--detail", action="store_true", help="該当項目の本文も表示")
    parser.add_argument("--list", action="store_true", help="登録済みの書籍一覧")
    parser.add_argument("--check", action="store_true", help="この本の配布版に埋め込んだ他書参照の更新を確認")
    parser.add_argument("--register", metavar="ID", help="この本の書籍IDを初回登録。登録後は standalone.cmd を実行")
    parser.add_argument("--resolve", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    lib = Library()
    if args.resolve:
        keys = dict.fromkeys(sys.stdin.read().splitlines())
        data = {key: lib.resolve(key) for key in keys}
        # Plain JSON inside a script element must never contain literal HTML delimiters.
        payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
        sys.stdout.buffer.write(payload.encode("utf-8"))
        return 0
    if args.register:
        if ROOT.parent.name not in ("数学", "IT") or not re.fullmatch(BOOK, args.register):
            raise ValueError("数学/ または IT/ の教科書で英小文字から始まる英小文字・数字・ハイフンのIDを指定してください")
        if args.register in lib.roots or (ROOT / REGISTRATION).exists():
            raise ValueError("書籍またはIDが登録済みです")
        with (ROOT / REGISTRATION).open("x", encoding="utf-8") as file:
            print(args.register, file=file)
        print(f"{args.register} を登録しました。scripts/standalone.cmd で索引を生成してください")
        return 0
    if args.check:
        return check_exports(lib)
    if args.list or not args.terms:
        for code, root in lib.roots.items():
            status = "" if (root / INDEX).is_file() else "（索引未生成）"
            print(code, root.name + status)
        if not lib.roots:
            print("登録済みの書籍はありません")
        return 0
    if args.limit < 1:
        parser.error("--limit must be positive")
    missing = False
    skipped = set()
    for term in args.terms:
        token = TOKEN.fullmatch(term) or re.fullmatch(rf"\[.+\]\(xref:({KEY})\)", term)
        query = (token[1] if token else term).casefold()
        matches = []
        for code in ([args.book] if args.book else lib.roots):
            if ":" in query and not query.startswith(code + ":"):
                continue
            if code in skipped:
                continue
            try:
                data = lib.load(code)
            except (ValueError, OSError) as exc:
                if args.book or ":" in query:
                    raise
                skipped.add(code)
                print(f"WARN {exc}", file=sys.stderr)
                continue
            for label, item in data["items"].items():
                key = f"{code}:{label}"
                title = item["name"].casefold()
                if query in (key.casefold(), label.casefold()):
                    rank = 0
                elif query in title:
                    rank = 1 if "(" + query in title else 2
                elif query in label.casefold():
                    rank = 3
                else:
                    continue
                matches.append((rank, key, data["title"], item))
        if not matches:
            print(f"該当なし {term}")
            missing = True
        for _, key, book, item in sorted(matches)[:args.limit]:
            print(f"[xref:{key}]  {book} §{item['section']}  {item['name']}")
            if args.detail:
                print(plain(item["html"]))
        if len(matches) > args.limit:
            print(f"ほか {len(matches)-args.limit} 件")
    return int(missing)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError) as exc:
        sys.exit(f"ERROR {exc}")
