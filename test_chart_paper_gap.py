"""Tests for the paper figure's denominator and role aggregation."""
import unittest

from chart_paper_gap import summarize


class PaperGapTests(unittest.TestCase):
    def test_ambiguous_and_residual_stay_in_denominator(self):
        table = summarize([
            ("openspec/changes/a/tasks.md", 0),
            ("openspec/changes/a/tasks.md", 2),
            ("openspec/changes/archive/b/tasks.md", 1),
            ("other/tasks.md", 0),
        ])
        self.assertEqual(table.loc["total", "total"], 4)
        self.assertEqual(table.loc["total", "absent"], 2)
        self.assertEqual(table.loc["total", "ambiguous"], 1)
        self.assertEqual(table.loc["change_proposal", "rate"], 50)
        self.assertEqual(table.loc["archived", "rate"], 0)
        self.assertEqual(table.loc["non-openspec", "absent"], 1)
        self.assertEqual(table.drop(index="total").total.sum(), 4)

    def test_references_are_not_deduplicated_as_tasks(self):
        row = ("openspec/changes/a/tasks.md", 0)
        table = summarize([row, row])
        self.assertEqual(table.loc["total", "total"], 2)
        self.assertEqual(table.loc["total", "rate"], 100)


if __name__ == "__main__":
    unittest.main()