"""Tests for paper exports; no source dataset required for unit tests."""
import tempfile
import unittest
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from PIL import Image

import export_paper_figures as paper
from chart_paper_gap import summarize


class PaperExportTests(unittest.TestCase):
    def setUp(self):
        self.context = plt.rc_context()
        self.context.__enter__()
        paper.apply_paper_style()
        self.frame = pd.DataFrame([
            {"repo_name": bucket, "star_bucket": bucket, "classification": key}
            for bucket in paper.BUCKETS for key in paper.HATCHES
        ])

    def tearDown(self):
        plt.close("all")
        self.context.__exit__(None, None, None)

    def test_counts_and_stratum_totals_preserve_references(self):
        outcomes, cross = paper.history_tables(self.frame)
        self.assertEqual(outcomes.references.sum(), len(self.frame))
        self.assertEqual(cross.to_numpy().sum(), len(self.frame))
        self.assertAlmostEqual(outcomes.share_pct.sum(), 100)
        self.assertEqual(outcomes.loc["never", "references"], 3)

    def test_unknown_category_rejected(self):
        self.frame.loc[0, "classification"] = "unrecognized"
        with self.assertRaises(ValueError):
            paper.history_tables(self.frame)

    def test_missing_metadata_rejected(self):
        self.frame.loc[0, "classification"] = None
        with self.assertRaises(ValueError):
            paper.history_tables(self.frame)

    def test_all_categories_have_distinct_noncolor_patterns(self):
        self.assertTrue(all(paper.HATCHES.values()))
        self.assertEqual(len(set(paper.HATCHES.values())), len(paper.HATCHES))

    def test_text_contrast(self):
        self.assertGreaterEqual(paper.cs.contrast(paper.cs.INK, "#ffffff"), 4.5)
        for key in paper.HATCHES:
            self.assertGreaterEqual(paper.cs.contrast(paper.cs.CLASS_COLOR[key], "#ffffff"), 3)

    def test_excessive_height_rejected(self):
        fig = plt.figure(figsize=(paper.COLUMN_WIDTH, paper.COLUMN_WIDTH))
        with self.assertRaisesRegex(ValueError, "proportion"):
            paper.validate_figure(fig)

    def test_readability_exception_boundary(self):
        fig = plt.figure(figsize=(paper.COLUMN_WIDTH, paper.COLUMN_WIDTH * 0.75))
        paper.validate_figure(fig)
        fig.set_size_inches(paper.COLUMN_WIDTH, paper.COLUMN_WIDTH * 0.751)
        with self.assertRaisesRegex(ValueError, "proportion"):
            paper.validate_figure(fig)

    def test_height_reduction_at_least_fifteen_percent(self):
        self.assertLessEqual(paper.HEIGHT_SCALE, 0.85)

    def test_exported_pairs_and_text_bounds(self):
        outcomes, cross = paper.history_tables(self.frame)
        census = summarize([
            ("openspec/changes/x/tasks.md", 0),
            ("openspec/changes/archive/y/tasks.md", 1),
        ])
        figures = {"gap": paper.gap_figure(census),
                   "outcomes": paper.outcomes_figure(outcomes),
                   "bucket": paper.bucket_figure(cross)}
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            for stem, fig in figures.items():
                self.assertAlmostEqual(fig.get_figwidth(), paper.COLUMN_WIDTH)
                self.assertLess(fig.get_figheight(), fig.get_figwidth())
                self.assertLessEqual(fig.get_figheight() / fig.get_figwidth(),
                                     paper.MAX_HEIGHT_RATIO)
                if stem != "bucket":
                    self.assertAlmostEqual(fig.get_figheight() / fig.get_figwidth(),
                                           paper.IDEAL_HEIGHT_RATIO * paper.HEIGHT_SCALE)
                else:
                    self.assertAlmostEqual(fig.get_figheight() / fig.get_figwidth(),
                                           paper.STRATA_HEIGHT_RATIO * paper.HEIGHT_SCALE)
                self.assertGreater(paper.validate_figure(fig), 0)
                paper.export(fig, stem, "Accessible test description", output)
                self.assertTrue((output / f"{stem}.pdf").read_bytes().startswith(b"%PDF-"))
                with Image.open(output / f"{stem}.png") as image:
                    self.assertEqual(image.width, round(paper.COLUMN_WIDTH * paper.DPI))
                    self.assertEqual(image.info["Description"], "Accessible test description")
                    self.assertGreaterEqual(round(image.info["dpi"][0]), paper.DPI)


if __name__ == "__main__":
    unittest.main()