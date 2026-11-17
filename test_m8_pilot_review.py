"""Offline regression checks for evidence reconciliation, not human labels."""
import unittest

from check_m8_pilot_review import audit, legacy_records, reconcile


class ReviewTests(unittest.TestCase):
    def test_legacy_decoding_and_material_difference(self):
        text = '''## E002
Comando (argumentos): ["git", "cat-file"]
Retorno: 128; timeout: False
```json
{"stdout": "", "stderr": "missing\\n"}
```
'''
        records = legacy_records(text)
        result = reconcile(records, [records[0][1]])
        self.assertEqual(result['mapping'][0]['v2_id'], 'E001')
        self.assertEqual(result['mapping'][0]['changed_fields'], [])
        changed = dict(records[0][1], returncode=0)
        self.assertEqual(reconcile(records, [changed])['mapping'][0]['changed_fields'],
                         ['returncode'])

    def test_unmatched_and_repeated_commands(self):
        record = dict(command=['git'], returncode=0, timed_out=False, stdout='', stderr='')
        self.assertIsNone(reconcile([('E001', record)], [])['mapping'][0]['v2_id'])
        result = reconcile([('E001', record), ('E002', record)], [record, record])
        self.assertEqual([r['v2_id'] for r in result['mapping']], ['E001', 'E002'])

    def test_archived_inputs_are_reconcilable(self):
        report = audit()
        self.assertEqual(len(report['evidence']), 7)
        for case in report['evidence'].values():
            self.assertTrue(case['v2_reviewer_packets_identical'])
            self.assertEqual(case['v2_only_ids'], [])
            for row in case['mapping']:
                self.assertEqual(row['changed_fields'], [])
                if row['v2_id'] is None:
                    self.assertEqual(row['unmatched_command'][:2], ['git', 'clone'])
        for checks in report['answer_checks'].values():
            self.assertTrue(all(c['duration_matches'] for c in checks.values()))
        # No inferred source packet or human consensus is manufactured.
        self.assertEqual(report['human_adjudication'], 'pending')


if __name__ == '__main__':
    unittest.main()