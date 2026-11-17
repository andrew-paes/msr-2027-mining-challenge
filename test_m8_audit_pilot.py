"""Offline tests for blind training packet generation and Git evidence."""
import csv
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from m8_audit_pilot import build, collect, select_cases, stable_id


def rows():
    return [dict(repo_name=f'example/repo{i}', code_path='src/missing.py',
                 artifact_path='openspec/tasks.md', anchor_sha='a'*40,
                 classification=cat, star_bucket='100+', alt_path='')
            for i, cat in enumerate(['never', 'never', 'deleted_before_anchor',
                                      'deleted_before_anchor', 'created_later',
                                      'renamed', 'other'])]


class PilotTests(unittest.TestCase):
    def test_selection_order_independent(self):
        a, b = select_cases(rows()), select_cases(list(reversed(rows())))
        self.assertEqual([stable_id(r) for r in a], [stable_id(r) for r in b])
        self.assertEqual(len({r['repo_name'] for r in a}), 7)

    def test_build_blind_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root/'source.csv'
            with source.open('w', newline='', encoding='utf-8') as f:
                w = csv.DictWriter(f, fieldnames=list(rows()[0]))
                w.writeheader()
                w.writerows(rows())
            output = root/'out'
            result = build(source, output, root/'cache')
            self.assertEqual(result['cases'], 7)
            self.assertEqual(set(result['collection_statuses'].values()), {'blocked_no_clone'})
            for reviewer in ['Andrew', 'Leticia']:
                folder = output/reviewer
                self.assertEqual(len(list(folder.glob('P*.md'))), 7)
                for file in folder.glob('P*.md'):
                    self.assertNotIn('star_bucket', file.read_text(encoding='utf-8'))
                    self.assertNotIn('classification', file.read_text(encoding='utf-8'))
                with (folder/'respostas.csv').open(encoding='utf-8-sig') as f:
                    answers = list(csv.DictReader(f))
                self.assertTrue(all(not r['history_category'] for r in answers))
            with self.assertRaises(FileExistsError):
                build(source, output, root/'cache')

    def test_real_git_tree_and_missing_anchor(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            dest = root/'example__repo'
            dest.mkdir()

            def git(*args):
                return subprocess.run(['git', '-C', str(dest), *args],
                                      check=True, capture_output=True, text=True).stdout.strip()

            git('init')
            git('config', 'user.name', 'Pilot Test')
            git('config', 'user.email', 'pilot@example.invalid')
            (dest/'present.txt').write_text('test', encoding='utf-8')
            git('add', '.')
            git('commit', '-m', 'initial')
            row = dict(repo_name='example/repo', code_path='present.txt',
                       artifact_path='tasks.md', anchor_sha=git('rev-parse', 'HEAD'))
            result = collect(row, root)
            self.assertEqual(result['status'], 'collected_not_human_verified')
            exact = [r for r in result['records'] if r['command'][0] == 'derived'][0]
            self.assertEqual(json.loads(exact['stdout'])[0][1], 'present.txt')
            row['anchor_sha'] = 'a'*40
            self.assertEqual(collect(row, root)['status'], 'blocked_anchor_unavailable')

    def test_reject_unsafe_repo(self):
        row = rows()[0]
        row['repo_name'] = '../../elsewhere'
        with self.assertRaises(ValueError):
            collect(row, Path('.'))


if __name__ == '__main__':
    unittest.main()