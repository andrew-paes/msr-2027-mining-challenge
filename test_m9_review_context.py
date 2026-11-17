"""Context-review tests use synthetic sources and never change original labels."""
import json
from pathlib import Path
import tempfile
import unittest

import pandas as pd

from m9_analysis import CATEGORIES, write_sample
from m9_review_context import (REVIEW_FIELDS, build, extract_context, fenced,
                               load_sources, make_rows, select_items)


def candidates():
    rows = [{"file_url_sha16": "negative", "line_number": "1", "label": 0,
             "matched_categories": "general"}]
    for category in CATEGORIES:
        for i in range(4):
            rows.append({"file_url_sha16": f"{category}{i}", "line_number": "1",
                         "label": 1, "matched_categories": category})
    return pd.DataFrame(rows)


class ContextTests(unittest.TestCase):
    def test_reproducible_order_independent_coverage(self):
        frame = candidates()
        groups = {("negative", 1): "A"}
        a = select_items(frame, groups)
        b = select_items(frame.sample(frac=1, random_state=3), groups)
        pd.testing.assert_frame_equal(a, b)
        pos = a[a.label.eq(1)]
        self.assertEqual(len(pos), 20)
        self.assertEqual(set(pos.matched_categories), set(CATEGORIES))
        self.assertTrue(pos.review_inclusion_probability.eq("").all())
        self.assertTrue(pos.review_group.eq("").all())
        self.assertFalse(a.duplicated(["file_url_sha16", "line_number"]).any())
        self.assertTrue(a.selection_reason.ne("").all())

    def test_groups_must_match(self):
        with self.assertRaisesRegex(ValueError, "match exactly"):
            select_items(candidates(), {})

    def test_ancestor_stack_and_sample_heading(self):
        text = "# Root\n## Old\nold\n## New\n### Child\nbody\n"
        ctx = extract_context(text, 6)
        self.assertEqual(ctx["heading_path"], "# Root > ## New > ### Child")
        self.assertEqual(ctx["parent_heading_line"], 5)
        heading = extract_context(text, 4)
        self.assertEqual(heading["parent_heading"], "# Root")
        self.assertEqual(heading["sampled_heading"], "## New")

    def test_fences_and_invalid_hash_heading(self):
        text = "# Root\n```python\n# Fake\n```\n#hashtag\nbody"
        self.assertEqual(extract_context(text, 6)["heading_path"], "# Root")
        self.assertEqual(extract_context(text, 3)["sampled_heading"], "")

    def test_setext_and_bounds(self):
        text = "Root\n====\nChild\n-----\nbody"
        self.assertEqual(extract_context(text, 5)["heading_path"], "# Root > ## Child")
        self.assertEqual(extract_context(text, 3)["sampled_heading"], "## Child")
        self.assertEqual(extract_context(text, 1)["context_start_line"], 1)
        self.assertEqual(extract_context(text, 5)["context_end_line"], 5)
        for number in (0, 6):
            with self.assertRaises(ValueError):
                extract_context(text, number)

    def test_safe_markdown_fence(self):
        self.assertTrue(fenced("hello ``` goodbye").startswith("````text\n"))

    def test_source_duplicates_and_missing(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "specs.jsonl"
            selected = pd.DataFrame({"file_url_sha16": ["s"]})
            record = {"file_url_sha16": "s", "content": "text"}
            source.write_text(json.dumps(record) + "\n" + json.dumps(record), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Duplicate"):
                load_sources(source, selected)
            source.write_text("", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "not found"):
                load_sources(source, selected)

    def test_synthetic_build_integrity_and_overwrite(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "sample.csv"
            frame = pd.DataFrame([{
                "file_url_sha16": "0123456789abcdef", "line_number": "2",
                "repo_name": "org/repo", "file_path": "spec.md", "spec_tool": "openspec",
                "requirement_text": "Accessibility", "matched_categories": "general",
                "stratum": "openspec|general"}, {
                "file_url_sha16": "fedcba9876543210", "line_number": "2",
                "repo_name": "org/repo", "file_path": "other.md", "spec_tool": "openspec",
                "requirement_text": "Accessible behavior", "matched_categories": "general",
                "stratum": "openspec|general"}])
            write_sample(frame, {"openspec|general": 2}, source, {})
            coded = pd.read_csv(source, dtype=str, keep_default_na=False)
            coded["label"] = ["0", "1"]
            coded["human_categories"] = ["", "general"]
            coded.to_csv(source, index=False)
            original = source.read_bytes()
            groups = root / "groups.md"
            groups.write_text("| A | 0123456789abcdef | 2 | explanation |\n", encoding="utf-8")
            records = [dict(file_url_sha16=r.file_url_sha16, repo_name=r.repo_name,
                            file_path=r.file_path, spec_tool=r.spec_tool,
                            content="# Parent\n" + r.requirement_text) for r in frame.itertuples()]
            jsonl = root / "specs.jsonl"
            jsonl.write_text("\n".join(json.dumps(r) for r in records), encoding="utf-8")
            prefix = root / "review"
            out, manifest = build(source, jsonl, groups, prefix)
            self.assertEqual(len(out), 2)
            self.assertTrue(out[list(REVIEW_FIELDS)].eq("").all().all())
            self.assertEqual(source.read_bytes(), original)
            self.assertEqual(manifest["negative_selected_n"], 1)
            with self.assertRaises(FileExistsError):
                build(source, jsonl, groups, prefix)
            selected = select_items(coded.assign(label=[0, 1]), {("0123456789abcdef", 2): "A"})
            records[0]["content"] = "# Parent\nCHANGED"
            with self.assertRaisesRegex(ValueError, "line mismatch"):
                make_rows(selected, {r["file_url_sha16"]: r for r in records}, 3)


if __name__ == "__main__":
    unittest.main()