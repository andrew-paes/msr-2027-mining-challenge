"""Structural tests only; these do not validate an accessibility classifier."""
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from m9_block_segmentation import (
    build_blocks, development_run, parse_headings, physical_lines, sha,
    validate_segmentation,
)


IDENTITY = {"file_url_sha16": "synthetic", "repo_name": "test/repo",
            "file_path": "spec.md", "spec_tool": "openspec"}


class SegmentationTests(unittest.TestCase):
    def segment(self, content):
        result = build_blocks(content, IDENTITY)
        self.assertTrue(validate_segmentation(content, result))
        self.assertEqual("".join(b["body"] for b in result["blocks"]), content)
        return result

    def kinds(self, content):
        return [b["block_type"] for b in self.segment(content)["blocks"]]

    def test_requirement_contains_scenarios_until_sibling(self):
        content = "# Feature\n## Requirement: R1\nText\n### Scenario: A\nWHEN x\n### Scenario: B\nTHEN y\n## Other\nBody\n"
        result = self.segment(content)
        block = result["blocks"][1]
        self.assertEqual((block["block_type"], block["start_line"], block["end_line"]),
                         ("requirement", 2, 7))
        self.assertEqual(block["context"][0]["start_line"], 1)

    def test_orphan_scenarios_and_different_level(self):
        content = "# Scenario: A\nWHEN x\n## Scenario: B\nTHEN y\n# End\n"
        self.assertEqual(self.kinds(content), ["scenario", "scenario", "heading"])

    def test_singular_heading_grammar(self):
        for title in ("Requirements", "Scenario-based design", "Accessibility Requirements"):
            self.assertEqual(self.kinds(f"# {title}\nBody\n"), ["heading", "paragraph"])
        for title in ("Requirement R-1", "Requisito: foco", "Requirement"):
            self.assertEqual(self.kinds(f"# {title}\nBody\n"), ["requirement"])

    def test_headings_and_fences(self):
        content = "Title\n=====\n~~~md\n# fake\n~~~\n## Child ##\nText\n"
        headings = parse_headings(content)
        self.assertEqual([h["title"] for h in headings], ["Title", "Child"])
        self.assertEqual(headings[0]["end_line"], 2)
        self.assertEqual(headings[1]["ancestors"][0]["title"], "Title")
        self.assertEqual(self.kinds(content), ["heading", "code", "heading", "paragraph"])

    def test_hierarchy_does_not_retain_previous_section(self):
        h = parse_headings("# A\n## Old\n# B\n### New\n")[-1]
        self.assertEqual([a["title"] for a in h["ancestors"]], ["B"])

    def test_task_nested_items_and_continuations(self):
        content = "- [ ] Task\n  detail\n  - child\n\n  more\n- [x] Next\nDone\n\nOutside\n"
        blocks = self.segment(content)["blocks"]
        self.assertEqual([b["block_type"] for b in blocks], ["task", "task", "blank", "paragraph"])
        self.assertEqual(blocks[0]["end_line"], 5)
        self.assertEqual(blocks[1]["end_line"], 7)

    def test_list_and_ordered_list(self):
        self.assertEqual(self.kinds("1. first\n   child\n2) second\n"), ["list_item", "list_item"])

    def test_table_and_bold_label_separated(self):
        content = "### Visual Identity\n| Color | Value |\n| --- | --- |\n| Background | X |\n\n**Accessibility Requirements**:\n- WCAG compliance\n"
        blocks = self.segment(content)["blocks"]
        row = next(b for b in blocks if b["block_type"] == "table_row")
        self.assertEqual((row["start_line"], row["end_line"]), (4, 4))
        self.assertEqual([c["kind"] for c in row["context"]], ["ancestor_heading", "table_header"])
        self.assertNotIn("Accessibility Requirements", row["body"])
        self.assertEqual(blocks[-2]["block_type"], "paragraph")

    def test_table_without_outer_pipes_and_escaped_pipe(self):
        self.assertEqual(self.kinds("A | B\n--- | :---:\nx\\|z | y\n"), ["table_header", "table_row"])

    def test_blank_gap_table_extension(self):
        result = self.segment("| A | B |\n\n| --- | --- |\n| x | y |\n\n**Next**:\n")
        self.assertEqual(result["blocks"][1]["block_type"], "table_row")
        self.assertEqual(result["blocks"][1]["start_line"], 4)
        self.assertEqual(result["diagnostics"][0]["reason"], "table_header_blank_gap_extension")

    def test_heading_only_requirement_is_structural(self):
        self.assertEqual(self.kinds("# Requirement: empty\n\n# Next\n"), ["heading", "blank", "heading"])

    def test_line_endings_and_empty(self):
        for content in ("", "\n", "\n\n", "a\r\n\r\nb", "a\n", "a\u2028b"):
            with self.subTest(content=repr(content)):
                self.segment(content)
        self.assertEqual(len(physical_lines("a\n")), 1)
        self.assertEqual(len(physical_lines("a\u2028b")), 1)

    def test_unclosed_fence_and_unsupported(self):
        result = self.segment("```py\n# not heading\n")
        self.assertEqual(result["diagnostics"][0]["reason"], "unclosed_fence")
        self.assertEqual(self.kinds("    # code\n> quote\n| malformed | row |\n"),
                         ["unsupported", "unsupported", "unsupported"])

    def test_wrong_fence_does_not_close(self):
        self.assertEqual(self.kinds("````\n```\n# fake\n````\n# Real\n"), ["code", "heading"])

    def test_paragraphs_and_separator(self):
        self.assertEqual(self.kinds("one\ntwo\n\n***\n\nthree"),
                         ["paragraph", "blank", "separator", "blank", "paragraph"])

    def test_determinism_identity_and_content(self):
        first = self.segment("text\n")
        self.assertEqual(first, build_blocks("text\n", IDENTITY))
        other = build_blocks("text\n", {**IDENTITY, "file_url_sha16": "other"})
        self.assertNotEqual(first["blocks"][0]["block_id"], other["blocks"][0]["block_id"])
        self.assertNotEqual(first["blocks"][0]["block_id"], self.segment("text")["blocks"][0]["block_id"])

    def test_validator_detects_corruption(self):
        content = "# H\ntext\n\nmore\n"
        original = self.segment(content)
        for mutate in (
            lambda r: r["blocks"].pop(),
            lambda r: r["blocks"][1].update(start_line=1),
            lambda r: r["blocks"][1].update(body="corrupt"),
            lambda r: r["blocks"][1].update(body_sha256="corrupt"),
            lambda r: r["blocks"][1].update(block_id="corrupt"),
            lambda r: r["blocks"][1]["context"][0].update(end_line=99),
            lambda r: r.update(source_content_sha256="corrupt"),
            lambda r: r["blocks"][1].update(block_type="requirement"),
        ):
            result = deepcopy(original)
            mutate(result)
            with self.assertRaises(ValueError):
                validate_segmentation(content, result)

    def test_development_export_and_refuse_overwrite(self):
        import pandas as pd
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            content = "# Heading\nText\n"
            source = root / "specs.jsonl"
            source.write_text(json.dumps({**IDENTITY, "content": content}) + "\n", encoding="utf-8")
            selection = root / "selected.csv"
            pd.DataFrame([{**IDENTITY, "source_content_sha256": sha(content),
                           "line_number": 2, "requirement_text": "Text"}]).to_csv(selection, index=False)
            prefix = root / "out"
            result = development_run(selection, source, prefix, True)
            self.assertTrue(result["validated"])
            self.assertEqual(result["selected_line_mapping"][0]["block_type"], "paragraph")
            self.assertEqual(sha((root / "out.jsonl").read_bytes().decode("utf-8")), result["output_jsonl_sha256"])
            with self.assertRaises(FileExistsError):
                development_run(selection, source, prefix, True)
            proc = subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("m9_block_segmentation.py")),
                                   "--source", str(source), "--selection", str(selection),
                                   "--output-prefix", str(prefix), "--validate"], capture_output=True, text=True)
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("Refusing to overwrite", proc.stderr)


if __name__ == "__main__":
    unittest.main()