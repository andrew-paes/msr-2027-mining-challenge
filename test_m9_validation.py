"""Synthetic, independent tests; never label or inspect the real human samples."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

import pandas as pd

from m9_analysis import (CATEGORIES, HUMAN_COLUMNS, allocate, analyze, cohen_kappa,
                         decision, estimated_total, load_positive_frame,
                         read_labeled, wilson, write_sample)
from m9_recall_sample import collect, detected
from m9_vocab_sample import draw


class ValidationTests(unittest.TestCase):
    def test_decision_boundaries(self):
        self.assertTrue(decision(.8).startswith("PROCEED"))
        self.assertTrue(decision(.79999).startswith("TIGHTEN"))
        self.assertTrue(decision(.6).startswith("TIGHTEN"))
        self.assertTrue(decision(.59999).startswith("RETHINK"))
        with self.assertRaises(ValueError):
            decision(2)

    def test_wilson_edges(self):
        lo, hi = wilson(0, 100)
        self.assertAlmostEqual(lo, 0)
        self.assertAlmostEqual(hi, .0369935, places=6)
        lo, hi = wilson(100, 100)
        self.assertAlmostEqual(lo, .9630065, places=6)
        self.assertAlmostEqual(hi, 1)
        self.assertAlmostEqual(wilson(50, 100)[0], .4038315, places=6)

    def test_category_coverage(self):
        counts = {"openspec|" + cat: 10 for cat in CATEGORIES}
        counts["openspec|media"] = 2
        quotas = allocate(counts, 30, True)
        self.assertEqual(sum(quotas.values()), 30)
        for key, n in quotas.items():
            self.assertGreaterEqual(n, min(3, counts[key]))

    def test_weighted_estimate(self):
        frame = pd.DataFrame({"stratum": ["a", "a", "b", "b"],
                              "population_n": [100, 100, 10, 10]})
        point, low, high = estimated_total(frame, pd.Series([1, 1, 0, 0]), .025)
        self.assertEqual(point, 100)
        self.assertLess(low, point)
        self.assertGreater(high, point)

    def test_kappa(self):
        agreement, kappa = cohen_kappa([0, 0, 1, 1], [0, 0, 1, 1])
        self.assertEqual((agreement, kappa), (1, 1))

    def test_multitool_small_target_allocation(self):
        self.assertEqual(allocate({"a": 100, "b": 10}, 1), {"a": 2, "b": 2})

    def test_actual_detector(self):
        self.assertTrue(detected("Add closed captions for the video."))
        self.assertFalse(detected("Export the AI transcript."))
        self.assertFalse(detected("Increase target size to 44px."))
        self.assertFalse(detected("The API is accessible."))

    def fixtures(self, directory):
        rows = []
        for i, category in enumerate(CATEGORIES):
            for j in range(5):
                rows.append({"file_url_sha16": f"s{i}", "line_number": str(j + 1),
                             "spec_tool": "openspec", "matched_categories": category,
                             "requirement_text": "Accessibility requirement"})
        source = directory / "source.csv"
        pd.DataFrame(rows + [rows[0]]).to_csv(source, index=False)
        return source, load_positive_frame(source)

    def test_dedup_reproducibility_and_protection(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _, frame = self.fixtures(root)
            self.assertEqual(len(frame), 40)
            first, counts = draw(frame, 25)
            second, _ = draw(frame, 25)
            pd.testing.assert_frame_equal(first, second)
            output = root / "sample.csv"
            write_sample(first, counts, output, {})
            raw = pd.read_csv(output, keep_default_na=False)
            self.assertTrue(raw[list(HUMAN_COLUMNS)].eq("").all().all())
            with self.assertRaises(FileExistsError):
                write_sample(first, counts, output, {})
            with self.assertRaisesRegex(ValueError, "PENDING"):
                read_labeled(output)
            raw["label"] = 1
            raw["human_categories"] = raw.matched_categories
            raw.to_csv(output, index=False)
            labeled, _ = read_labeled(output)
            self.assertEqual(len(labeled), 25)
            raw.loc[0, "label_2"] = "1"
            raw.to_csv(output, index=False)
            with self.assertRaisesRegex(ValueError, "Second-coder"):
                read_labeled(output)
            raw["label_2"] = ""
            raw.loc[0, "requirement_text"] = "tampered"
            raw.to_csv(output, index=False)
            with self.assertRaisesRegex(ValueError, "Machine fields"):
                read_labeled(output)

    def test_conflicting_duplicates(self):
        with tempfile.TemporaryDirectory() as tmp:
            source, _ = self.fixtures(Path(tmp))
            raw = pd.read_csv(source, dtype=str)
            raw.loc[len(raw)-1, "requirement_text"] = "conflict"
            raw.to_csv(source, index=False)
            with self.assertRaisesRegex(ValueError, "Conflicting"):
                load_positive_frame(source)

    def test_reservoir_and_source_consistency(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            positives = pd.DataFrame([{"file_url_sha16": "s", "line_number": "1",
                                       "spec_tool": "openspec", "requirement_text": "Accessibility requirement"}])
            record = {"file_url_sha16": "s", "spec_tool": "openspec",
                      "content": "Accessibility requirement\n\n" + "\n".join(f"ordinary line {i}" for i in range(100))}
            source = root / "specs.jsonl"
            source.write_text(json.dumps(record) + "\n", encoding="utf-8")
            first, counts, sha, specs = collect(source, positives, 20)
            second, _, _, _ = collect(source, positives, 20)
            pd.testing.assert_frame_equal(first, second)
            self.assertEqual(counts, {"openspec": 100})
            self.assertEqual((len(first), specs, len(sha)), (20, 1, 64))
            self.assertFalse(first.duplicated(["file_url_sha16", "line_number"]).any())
            positives.loc[0, "requirement_text"] = "stale"
            with self.assertRaisesRegex(ValueError, "mismatch"):
                collect(source, positives, 20)

    def test_synthetic_end_to_end(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _, frame = self.fixtures(root)
            sample, counts = draw(frame, 30)
            metadata = {"scope": "openspec", "positive_source_sha256": "synthetic",
                        "extractor_sha256": "synthetic", "positive_population_n": 40}
            positive = root / "positive.csv"
            negative = root / "negative.csv"
            write_sample(sample, counts, positive, metadata)
            neg = pd.DataFrame([{"file_url_sha16": f"n{i}", "line_number": 1,
                                 "stratum": "openspec", "matched_categories": "",
                                 "requirement_text": "synthetic negative"} for i in range(20)])
            write_sample(neg, {"openspec": 100}, negative, metadata)
            for path in (positive, negative):
                raw = pd.read_csv(path, dtype=str, keep_default_na=False)
                raw["label"] = "1" if path == positive else "0"
                raw["human_categories"] = raw.matched_categories if path == positive else ""
                raw.to_csv(path, index=False)
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                analyze(positive, negative)
            self.assertIn("PROCEED", output.getvalue())
            self.assertIn("CONDITIONAL", output.getvalue())
            self.assertIn("FN=0.00", output.getvalue())


if __name__ == "__main__":
    unittest.main()