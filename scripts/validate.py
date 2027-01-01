"""Check registered chapters, included sections and textbook sources (Python 3.10+)."""
import argparse
from collections import Counter
import re
from pathlib import Path
from xml.etree import ElementTree

import lookup

ROOT = Path(__file__).resolve().parents[1]
SPEC = re.compile(r"<!--\s*FIGURE_SPEC\b(.*?)-->", re.S)
IMAGE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)(?:\{#([\w-]+)\})?")


def specifications(path, text):
    """Only extract the four unindented scalar fields used by the SVG scripts."""
    for block in SPEC.finditer(text):
        fields = dict(re.findall(r"^(id|type|output|size):[ \t]*(\S+)", block[1], re.M))
        location = f"{path}:{text.count(chr(10), 0, block.start()) + 1}"
        if len(fields) != 4:
            raise ValueError(f"{location}: incomplete FIGURE_SPEC")
        yield block.start(), fields


LABEL = lookup.LABEL
PHRASE_START = re.compile(r"\]\(\s*(?:@|(?i:xref)\s*:)")
PHRASE = re.compile(r"(?<![!\\])\[((?:\\.|[^\[\]\\]|\[[^\[\]]*\])*)\]\((\s*(?:@|(?i:xref)\s*:)[^)]*)(\)|$)")
ENTRY = re.compile(r"""^\s*-\s+['"]?([^'"#\s]+\.md)['"]?\s*(?:#.*)?$""")
INCLUDE = re.compile(r"""\{\{<\s*include\s+['"]?([^'"\s>]+)['"]?\s*>\}\}""")


def read(path):
    return path.read_text(encoding="utf-8-sig")


def book_chapters():
    """Read the project's block list at book.chapters, ignoring other YAML lists."""
    keys = []
    for number, line in enumerate(read(ROOT / "_quarto.yml").splitlines(), 1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        indent = len(line) - len(line.lstrip())
        while keys and keys[-1][0] >= indent:
            keys.pop()
        key = re.fullmatch(r"([\w-]+):\s*(?:#.*)?", stripped)
        if key:
            keys.append((indent, key[1]))
        elif [name for _, name in keys] == ["book", "chapters"]:
            entry = ENTRY.fullmatch(line)
            if entry:
                yield number, entry[1]


def external_keys(line, loc, errors):
    if "[xref:" not in line:
        return []
    if "[xref:" in lookup.TOKEN.sub("", line):
        errors.append(f"{loc}: invalid [xref:book:id]")
    return lookup.TOKEN.findall(line)


def references(line, loc, errors, refs, phrases=None):
    """Validate reserved link destinations separately from bare @refs and #IDs."""
    keys = []
    def phrase(match):
        text, target, close = match.groups()
        # Pandoc treats [outer]([inner](@id)) as a file link, not a phrase.
        if match.string[:match.start()].rstrip().endswith("]("):
            errors.append(f"{loc}: 語句リンク {match[0]} がリンク先に入れ子になっています。"
                          f"外側のリンク先には {target} だけを指定してください。")
            return ""
        if re.search(r"(?<!\\)\[[^\[\]]*\]\(", text) or lookup.TOKEN.search(text):
            errors.append(f"{loc}: 語句リンクの表示語句に別のリンクが含まれています。"
                          "リンクを入れ子にせず、個別に記述してください。")
            return ""
        if text.strip() and close:
            if target.startswith("@") and re.fullmatch(LABEL, target[1:]):
                refs.append((loc, target[1:]))
                if phrases is not None:
                    phrases[target[1:]] += 1
                return ""
            if target.startswith("xref:") and re.fullmatch(lookup.KEY, target[5:]):
                keys.append(target[5:])
                if phrases is not None:
                    phrases[target[5:]] += 1
                return ""
        errors.append(f"{loc}: invalid phrase link {match[0]}")
        return ""

    if PHRASE_START.search(line):
        line = PHRASE.sub(phrase, line)
        if PHRASE_START.search(line):
            errors.append(f"{loc}: invalid phrase link")
    keys.extend(external_keys(line, loc, errors))
    return line, keys


def check(entries=None, book_refs=None, phrase_refs=None):
    errors, warnings, refs = [], [], []
    external = {}
    ids, figures = {}, {}
    counts = Counter()
    registered, included = set(), {}
    for number, name in (book_chapters() if entries is None else entries):
        path = (ROOT / name).resolve()
        if not path.is_relative_to(ROOT):
            errors.append(f"_quarto.yml:{number}: outside project: {name}")
            continue
        if path in registered:
            errors.append(f"_quarto.yml:{number}: duplicate chapter {name}")
        registered.add(path)
        if not path.is_file():
            errors.append(f"_quarto.yml:{number}: missing {name}")
    index = ROOT / "index.md"
    if index not in registered:
        errors.append("_quarto.yml: index.md missing from chapter list")

    files = [index, *sorted((registered | set((ROOT / "chapters").rglob("*.md"))) - {index})]
    for path in files:
        name = path.relative_to(ROOT).as_posix()
        if not path.is_file():
            continue
        parent = path != index and (path in registered or path.stem == path.parent.name)
        text = read(path)
        if len(re.findall(r"<!--\s*FIGURE_SPEC\b", text)) > len(SPEC.findall(text)):
            errors.append(f"{name}: unterminated FIGURE_SPEC")
        if re.search(r"<!--\s*CODE_CHECK\b", text):
            errors.append(f"{name}: CODE_CHECK requires separate validation per profiles/it.md")
        try:
            blocks = list(specifications(path, text))
        except ValueError as exc:
            errors.append(str(exc))
            blocks = []
        for offset, spec in blocks:
            loc = f"{name}:{text.count(chr(10), 0, offset) + 1}"
            before = text[:offset].rstrip().splitlines()
            image = IMAGE.fullmatch(before[-1].strip()) if before else None
            asset = ROOT / spec["output"]
            if not image or image[3] != spec["id"] or (path.parent / image[2]).resolve() != asset.resolve():
                errors.append(f"{loc}: preceding image does not match {spec['id']} or its path")
            if not asset.is_file() or not asset.stat().st_size:
                errors.append(f"{loc}: missing/empty {asset.name}")
            elif asset.suffix == ".svg":
                try:
                    svg = ElementTree.parse(asset).getroot()
                    if svg.tag != "{http://www.w3.org/2000/svg}svg" or (
                            svg.get("width"), svg.get("height")) != tuple(spec["size"].split("x")):
                        errors.append(f"{loc}: invalid SVG or unexpected size")
                except ElementTree.ParseError as exc:
                    errors.append(f"{loc}: {asset.name}: {exc}")
            if spec["id"] in figures:
                errors.append(f"{loc}: duplicate FIGURE_SPEC {spec['id']}")
            figures[spec["id"]] = spec["output"]

        # Mask comments without disturbing line numbers.
        text = re.sub(r"<!--.*?-->", lambda m: "\n" * m[0].count("\n"), text, flags=re.S)
        divs = []
        math = fence = None
        for number, line in enumerate(text.splitlines(), 1):
            loc = f"{name}:{number}"
            if fence:
                if line.strip().startswith(fence[0]) and not line.strip().strip(fence[0][0]):
                    fence = None
                continue
            start = re.match(r"\s*(`{3,}|~{3,})", line)
            if start:
                fence = (start[1], loc)
                continue
            line = re.sub(r"`[^`]*`", "", line)
            if parent:
                for include in INCLUDE.finditer(line):
                    section = (path.parent / include[1]).resolve()
                    if not section.is_file():
                        errors.append(f"{loc}: missing include {include[1]}")
                    if section in included:
                        errors.append(f"{loc}: duplicate include {include[1]} (first at {included[section]})")
                    included[section] = loc
            div = re.fullmatch(r"\s*:{3,}\s*(.*?)\s*", line)
            if div:
                if div[1]:
                    divs.append(loc)
                    counts["divs"] += 1
                elif divs:
                    divs.pop()
                else:
                    errors.append(f"{loc}: unexpected Div close")
            # Preserve a nonempty placeholder for math inside a phrase label.
            prose = []
            pos = 0
            for delimiter in re.finditer(r"(?<!\\)\${1,2}", line):
                token = delimiter[0]
                if not math:
                    prose.append(line[pos:delimiter.start()] + "$")
                    math = (token, loc)
                elif math[0] == token:
                    pos = delimiter.end()
                    counts["display" if token == "$$" else "inline"] += 1
                    math = None
                else:
                    errors.append(f"{loc}: {token} inside {math[0]} from {math[1]}")
            if not math:
                prose.append(line[pos:])
            if math and not line.strip():
                errors.append(f"{math[1]}: unclosed {math[0]} before paragraph break")
                math = None
            for image in IMAGE.finditer(line):
                target = path.parent / image[2]
                counts["images"] += 1
                if not target.is_file() or not target.stat().st_size:
                    errors.append(f"{loc}: missing/empty {image[2]}")
            line, keys = references("".join(prose), loc, errors, refs,
                                    phrase_refs if path != index else None)
            for key in keys:
                external.setdefault(key, set()).add(loc)
                if book_refs is not None and path != index:
                    book_refs[key] += 1
            for prefix, label in re.findall(rf"([#@])({LABEL})", line):
                if prefix == "@":
                    refs.append((loc, label))
                elif label in ids:
                    errors.append(f"{loc}: duplicate #{label} from {ids[label]}")
                else:
                    ids[label] = loc
        if math:
            errors.append(f"{math[1]}: unclosed {math[0]}")
        if fence:
            errors.append(f"{fence[1]}: unclosed code block")
        errors.extend(f"{loc}: unclosed Div" for loc in divs)

    # A section can sort before its parent, so identify orphans only after all includes.
    for path in files:
        if path != index and path not in registered and path not in included:
            warnings.append(f"{path.relative_to(ROOT).as_posix()}: orphan Markdown file "
                            "(neither registered nor included)")
    indexed = set()
    # Symbol rows use basenames, whereas definition and figure rows use full paths.
    basenames = {path.name for path in files}
    master = re.sub(r"<!--.*?-->", lambda m: "\n" * m[0].count("\n"),
                    read(ROOT / "MASTER_INDEX.md"), flags=re.S)
    for number, line in enumerate(master.splitlines(), 1):
        if re.match(r"^\s*\|\s*（例）", line):  # Sample rows in a freshly copied template.
            continue
        loc = f"MASTER_INDEX.md:{number}"
        # Index cells use backticks for real IDs. The introductory syntax example
        # is not a dependency. Index-only entries never count as rendered links.
        if "|" not in line:
            line = line.replace("[xref:書籍ID:項目ID]", "")
        line, keys = references(line, loc, errors, refs)
        for key in keys:
            external.setdefault(key, set()).add(loc)
        for source in re.findall(r"`([^`]+\.md)`", line):
            if source not in basenames and not (ROOT / source).is_file():
                errors.append(f"{loc}: missing source {source}")
        for label in re.findall(rf"#({LABEL})", line):
            if label not in ids:
                errors.append(f"{loc}: unknown #{label}")
        row = re.match(rf"^\|\s*`#({LABEL})`", line)
        if row and row[1] in ids:
            label = row[1]
            indexed.add(label)
            if ids[label].rsplit(":", 1)[0] not in line or (label in figures and figures[label] not in line):
                errors.append(f"{loc}: file path mismatch for #{label}")
    for loc, label in refs:
        if label not in ids:
            errors.append(f"{loc}: unresolved @{label}")
    try:
        code = lookup.registration(ROOT)
        library = lookup.Library() if external or code else None
        if code and library.roots.get(code) != ROOT:
            errors.append(f"書籍ID {code} の登録場所が不正です")
        for key, locations in external.items():
            try:
                library.resolve(key)
            except (ValueError, OSError) as exc:
                errors.append(f"{', '.join(sorted(locations))}: {exc}")
    except (ValueError, OSError) as exc:
        errors.append(str(exc))
    for label in ids.keys() - indexed:
        if label.startswith(("def-", "thm-", "prp-", "lem-", "cor-", "fig-")):
            errors.append(f"{ids[label]}: #{label} missing from MASTER_INDEX.md")

    print(f"{len(files)} sources ({len(registered)} registered, {len(included)} included), "
          f"{len(ids)} IDs, {len(refs)} references, {len(external)} external targets, "
          f"{len(figures)} specs, {dict(counts)}")
    for warning in warnings:
        print("WARN", warning)
    for error in errors:
        print("ERROR", error)
    print("FAIL" if errors else "PASS", f"({len(errors)} errors, {len(warnings)} warnings)")
    return not errors


if __name__ == "__main__":
    argparse.ArgumentParser(description=__doc__).parse_args()
    raise SystemExit(0 if check() else 1)
