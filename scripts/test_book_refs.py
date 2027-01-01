"""Run with python -m unittest discover -s scripts -p test_book_refs.py."""
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import lookup
import validate


class BookReferenceTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        base = Path(directory.name).resolve() / "数学"
        self.source = base / "集合と論理"
        self.root = base / "線形代数"
        for book, code in ((self.source, "set"), (self.root, "la")):
            (book / "scripts").mkdir(parents=True)
            (book / lookup.REGISTRATION).write_text(code, encoding="utf-8")
            (book / "index.md").write_text("# はじめに\n", encoding="utf-8")
        index = self.source / lookup.INDEX
        index.parent.mkdir()
        data = dict(version=1, code="set", title="集合と論理", revision=lookup.fingerprint(self.source),
                    items={"thm-ok": dict(section="1.3", html="<p>定理</p>")})
        index.write_text(json.dumps(data), encoding="utf-8")
        (self.root / "_quarto.yml").write_text(
            "book:\n  chapters:\n    - index.md\n    - chapters/test.md\n", encoding="utf-8")
        (self.root / "chapters").mkdir()

    def check_book(self, master, body="", *, valid=True):
        (self.root / "MASTER_INDEX.md").write_text(master, encoding="utf-8")
        (self.root / "chapters/test.md").write_text(body, encoding="utf-8")
        counts = Counter()
        output = StringIO()
        with patch.object(lookup, "ROOT", self.root), patch.object(validate, "ROOT", self.root), \
                redirect_stdout(output):
            result = validate.check(book_refs=counts)
        self.assertEqual(result, valid, output.getvalue())
        return counts, output.getvalue()

    def test_index_only_and_repeated_body_links(self):
        token = "[xref:set:thm-ok]"
        row = f"| 出典 | `{token}`、{token} |"
        counts, report = self.check_book(row)
        self.assertFalse(counts)
        self.assertIn("1 external targets", report)
        counts, report = self.check_book(row, f"{token}{token} `{token}`")
        self.assertEqual(counts, {"set:thm-ok": 2})
        self.assertIn("1 external targets", report)

    def test_template_examples_and_comments(self):
        self.check_book("記法 `[xref:書籍ID:項目ID]`\n| （例）記号 | [xref:unknown:def-test] |\n"
                        "<!--\n[xref:set:thm-missing]\n-->\n")

    def test_invalid_index_entries(self):
        for token, reason in (("set:thm-missing", "参照先がありません"),
                              ("missing:def-id", "未登録の書籍ID"),
                              ("la:def-id", "同じ教科書"),
                              ("set:bad", "invalid [xref:book:id]"),
                              ("書籍ID:項目ID", "invalid [xref:book:id]")):
            with self.subTest(token=token):
                _, report = self.check_book(f"<!--\n-->\n| 出典 | `[xref:{token}]` |", valid=False)
                self.assertIn(f"MASTER_INDEX.md:3: {reason}", report)

    def test_outdated_index(self):
        (self.source / "index.md").write_text("# 変更後\n", encoding="utf-8")
        _, report = self.check_book("| 出典 | [xref:set:thm-ok] |", valid=False)
        self.assertIn("MASTER_INDEX.md:1: set の索引が未生成または古い状態", report)

    def test_all_error_locations(self):
        token = "[xref:set:thm-missing]"
        _, report = self.check_book(f"| 依存 | {token} |", token, valid=False)
        self.assertIn("MASTER_INDEX.md:1", report)
        self.assertIn("chapters/test.md:1", report)

    def test_phrase_counts_and_math(self):
        other = "[写像 $f$ の逆像](xref:set:thm-ok)"
        body = (f"$$ x $$ {{#eq-test}}\n[式 $f([x])$](@eq-test)と @eq-test。"
                f"{other}{other}[xref:set:thm-ok] `{other}`\n"
                f"<!-- {other} -->\n~~~\n{other}\n~~~\n$[語句](@eq-missing)$")
        counts, report = self.check_book(f"| 出典 | `{other}` | [式](@eq-test) |", body)
        self.assertEqual(counts, {"set:thm-ok": 3})
        self.assertIn("1 IDs, 3 references", report)

    def test_invalid_phrases(self):
        for target, reason in (("@thm-missing", "unresolved @thm-missing"),
                               ("@def-", "invalid phrase"),
                               ("@thm-a!", "invalid phrase"),
                               ("@sec-test", "invalid phrase"),
                               ("xref:set:thm-missing", "参照先がありません"),
                               ("xref:la:thm-ok", "同じ教科書"),
                               ("xref:nope:thm-ok", "未登録の書籍ID"),
                               ("xref:set:sec-test", "invalid phrase"),
                               ("xref:set:#thm-ok", "invalid phrase"),
                               ("xref:Bad:thm-ok", "invalid phrase")):
            with self.subTest(target=target):
                token = f"[語句]({target})"
                _, report = self.check_book(f"| {token} |", token, valid=False)
                self.assertIn(reason, report)
                self.assertIn("MASTER_INDEX.md:1", report)
                self.assertIn("chapters/test.md:1", report)
        for token in ("[ ](@thm-x)", "[](xref:set:thm-ok)", "[語句](xref:set:thm-ok"):
            with self.subTest(token=token):
                _, report = self.check_book("", token, valid=False)
                self.assertIn("invalid phrase", report)

    def test_phrase_stale_index(self):
        (self.source / "index.md").write_text("# 新版\n", encoding="utf-8")
        _, report = self.check_book("", "[語句](xref:set:thm-ok)", valid=False)
        self.assertIn("索引が未生成または古い状態", report)

    def test_phrase_only_export_update(self):
        dest = self.root / "scripts/standalone_files/配布用"
        dest.mkdir(parents=True)
        key = "set:thm-ok"
        with patch.object(lookup, "ROOT", self.root), redirect_stdout(StringIO()):
            saved = json.dumps({key: lookup.Library().resolve(key)})
            (dest / "test.html").write_text(
                f'<a class="book-phrase" data-book-ref="{key}">語句</a>'
                f'<script id="book-external-data">{saved}</script>', encoding="utf-8")
            self.assertEqual(lookup.check_exports(lookup.Library()), 0)
            index = self.source / lookup.INDEX
            data = json.loads(index.read_text(encoding="utf-8"))
            data["items"]["thm-ok"]["html"] = "<p>改訂後</p>"
            index.write_text(json.dumps(data), encoding="utf-8")
            self.assertEqual(lookup.check_exports(lookup.Library()), 1)
