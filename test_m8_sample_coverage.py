"""Regression tests for observed M8 coverage and invalid selection keys."""
import unittest

import pandas as pd

from m8_sample_coverage import HERE, render, summarize


class CoverageTests(unittest.TestCase):
    def setUp(self):
        self.sample = pd.DataFrame({'repo_name': ['a', 'b'], 'star_bucket': ['0-9', '0-9']})
        self.results = pd.DataFrame({'repo_name': ['a', 'a'], 'star_bucket': ['0-9', '0-9']})

    def test_references_are_not_repository_counts(self):
        table = summarize(self.sample, self.results)
        self.assertEqual(table.iloc[0].tolist(), ['0-9', 2, 1, 1, 2])
        self.assertEqual(table.iloc[1].tolist(), ['10-99', 0, 0, 0, 0])
        self.assertIn('| Total | 2 | 1 | 1 | 2 |', render(table))

    def test_english_render_preserves_methodological_limits(self):
        text = render(summarize(self.sample, self.results))
        self.assertIn('| Star band | Selected repositories |', text)
        self.assertIn('not a new human audit', text)
        self.assertIn('References are not distinct files or tasks', text)
        self.assertIn('observed and unweighted', text)
        self.assertNotIn('Cobertura', text)

    def test_invalid_keys_rejected(self):
        with self.assertRaises(ValueError):
            summarize(pd.concat([self.sample, self.sample]), self.results)
        for repo, band in [('x', '0-9'), ('a', '100+'), ('a', 'unknown'), (None, '0-9')]:
            with self.subTest(repo=repo, band=band), self.assertRaises(ValueError):
                summarize(self.sample, pd.DataFrame({'repo_name': [repo], 'star_bucket': [band]}))

    def test_preserved_outputs_match_sources(self):
        table = summarize(pd.read_csv(HERE/'data/classification_sample.csv'),
                          pd.read_csv(HERE/'data/classification_results.csv'))
        self.assertEqual(table.iloc[-1].tolist(), ['Total', 152, 137, 15, 1298])
        pd.testing.assert_frame_equal(table, pd.read_csv(HERE/'data/m8_sample_coverage.csv'))
        self.assertEqual(render(table), (HERE/'docs/m8_sample_coverage.md').read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()