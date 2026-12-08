"""Regression checks for frozen research-question copies."""
import json
import tempfile
import unittest
from pathlib import Path

from check_research_questions import HERE, DOCUMENTS, START, END, block, check


class ResearchQuestionTests(unittest.TestCase):
    def test_project_consistency(self):
        self.assertEqual(check(), [])

    def test_divergent_copy_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in DOCUMENTS + ['docs/research_questions.json']:
                dest = root/name
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes((HERE/name).read_bytes())
            path = root/'reasoning.md'
            data = json.loads((root/'docs/research_questions.json').read_text(encoding='utf-8'))
            path.write_text(path.read_text(encoding='utf-8').replace(data['rq2_en'], 'Another question'), encoding='utf-8')
            self.assertTrue(any('reasoning.md' in error for error in check(root)))

    def test_english_block_preserves_canonical_questions(self):
        data = json.loads((HERE/'docs/research_questions.json').read_text(encoding='utf-8'))
        rendered = block(data)
        for key in ['rq1_en', 'rq2_en']:
            self.assertEqual(rendered.count(data[key]), 1)
        for key in ['rq1_pt', 'rq2_pt']:
            self.assertNotIn(data[key], rendered)
        self.assertIn('Frozen RQs', rendered)

    def test_missing_duplicate_and_section_drift_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in DOCUMENTS + ['docs/research_questions.json']:
                dest = root/name
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes((HERE/name).read_bytes())
            path = root/'README.md'
            original = path.read_text(encoding='utf-8-sig')
            for text in [original.replace(START, ''), original + '\n' + START + '\n' + END]:
                path.write_text(text, encoding='utf-8')
                self.assertIn('README.md: missing or duplicate block', check(root))
            path.write_text(original, encoding='utf-8')
            draft = root/'docs/short_paper_results.md'
            data = json.loads((root/'docs/research_questions.json').read_text(encoding='utf-8'))
            text = draft.read_text(encoding='utf-8')
            head, tail = text.split(END, 1)
            draft.write_text(head + END + tail.replace(data['rq1_en'], 'Another question'), encoding='utf-8')
            self.assertIn('docs/short_paper_results.md: section question differs from rq1_en', check(root))


if __name__ == '__main__':
    unittest.main()