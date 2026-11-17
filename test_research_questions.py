"""Regression checks for frozen research-question copies."""
import json
import tempfile
import unittest
from pathlib import Path

from check_research_questions import HERE, DOCUMENTS, check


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
            path.write_text(path.read_text(encoding='utf-8').replace(data['rq2_pt'], 'Outra pergunta'), encoding='utf-8')
            self.assertTrue(any('reasoning.md' in error for error in check(root)))


if __name__ == '__main__':
    unittest.main()