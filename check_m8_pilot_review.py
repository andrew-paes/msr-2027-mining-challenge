"""Read-only reconciliation of pilot evidence and independent answer files.

No historical labels are loaded and no human judgment is generated. An optional
JSON report is created exclusively; existing reports are never overwritten.
"""
import argparse
import csv
import hashlib
import json
import re
from datetime import datetime
from pathlib import Path

from m8_audit_pilot import FIELDS

HERE = Path(__file__).resolve().parent
ALLOWED = {
    'evidence_sufficient': {'sim', 'parcial', 'nao'},
    'path_interpretation': {'claro', 'ambiguo', 'nao_determinavel'},
    'anchor_state': {'presente', 'ausente', 'ambiguo', 'nao_verificavel'},
    'history_category': {'never', 'deleted_before_anchor', 'created_later',
                         'renamed', 'other', 'nao_determinavel'},
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def legacy_records(text):
    """Decode the initial packet's JSON blocks without rendering differences."""
    records = []
    for eid, body in re.findall(r'^## (E\d+)\n(.*?)(?=^## E\d+\n|\Z)',
                                text, re.M | re.S):
        command = json.loads(re.search(r'^Comando \(argumentos\): (.+)$',
                                       body, re.M)[1])
        code, timeout = re.search(r'Retorno: (None|-?\d+); timeout: (True|False)', body).groups()
        output = json.loads(re.search(r'```json\n(.*?)\n```', body, re.S)[1])
        records.append((eid, dict(command=command,
                                  returncode=None if code == 'None' else int(code),
                                  timed_out=timeout == 'True', **output)))
    if not records:
        raise ValueError('No legacy evidence blocks found')
    return records


def reconcile(old, new):
    """Match commands, then independently compare all result fields."""
    result, used = [], set()
    for old_id, record in old:
        matches = [(f'E{i:03d}', item) for i, item in enumerate(new, 1)
                   if item['command'] == record['command'] and i not in used]
        # Repeated identical commands (e.g. anchor against itself) are paired
        # in snapshot order, never reused for another legacy evidence block.
        new_id, item = matches[0] if matches else (None, {})
        if new_id:
            used.add(int(new_id[1:]))
        result.append(dict(
            old_id=old_id, v2_id=new_id,
            command_sha256=hashlib.sha256(json.dumps(
                record['command'], ensure_ascii=False).encode()).hexdigest(),
            changed_fields=[field for field in ['returncode', 'timed_out', 'stdout', 'stderr']
                            if new_id and record[field] != item[field]],
            unmatched_command=record['command'] if not new_id else None))
    mapped = {row['v2_id'] for row in result}
    return dict(mapping=result, v2_only_ids=[f'E{i:03d}' for i in range(1, len(new) + 1)
                                           if f'E{i:03d}' not in mapped])


def audit(root=HERE):
    old = root / 'data/m8_audit_pilot'
    new = root / 'data/m8_audit_pilot_v2'
    hashes, cases, answers, checks = {}, {}, {}, {}

    def remember(path):
        hashes[path.relative_to(root).as_posix()] = digest(path)

    for i in range(1, 8):
        cid = f'P{i:02d}'
        source = old / 'Andrew' / f'{cid}.md'
        raw = new / 'COORDENACAO_NAO_COMPARTILHAR' / f'{cid}_raw_evidence.json'
        remember(source)
        remember(raw)
        records = json.loads(raw.read_text(encoding='utf-8'))['records']
        cases[cid] = reconcile(legacy_records(source.read_text(encoding='utf-8')), records)
        for reviewer in ['Andrew', 'Leticia']:
            packet = new / reviewer / f'{cid}.md'
            remember(packet)
            ids = re.findall(r'^## (E\d+)\s*$', packet.read_text(encoding='utf-8'), re.M)
            if ids != [f'E{j:03d}' for j in range(1, len(records) + 1)]:
                raise ValueError(f'Packet/raw evidence ID mismatch: {packet}')
        cases[cid]['v2_reviewer_packets_identical'] = (
            (new / 'Andrew' / f'{cid}.md').read_bytes()
            == (new / 'Leticia' / f'{cid}.md').read_bytes())

    for reviewer in ['Andrew', 'Leticia']:
        source = new / reviewer / f'respostas_{reviewer}.csv'
        remember(source)
        with source.open(encoding='utf-8-sig', newline='') as stream:
            reader = csv.DictReader(stream)
            if reader.fieldnames != FIELDS:
                raise ValueError(f'Unexpected answer columns: {source}')
            rows = list(reader)
        if len(rows) != 7 or {r['case_id'] for r in rows} != set(cases):
            raise ValueError(f'Expected seven unique pilot cases: {source}')
        answers[reviewer] = {r['case_id']: r for r in rows}
        checks[reviewer] = {}
        for row in rows:
            if None in row or any(row[field] not in values for field, values in ALLOWED.items()):
                raise ValueError(f'Invalid answer values: {reviewer} {row["case_id"]}')
            if row['reviewer'] != reviewer or any(not row[f].strip() for f in FIELDS if f != 'blockers'):
                raise ValueError(f'Missing required answer: {reviewer} {row["case_id"]}')
            elapsed = (datetime.fromisoformat(row['finished_utc'])
                       - datetime.fromisoformat(row['started_utc'])).total_seconds() / 60
            ids = row['evidence_ids'].split(';')
            if any(not re.fullmatch(r'E\d{3}', eid) for eid in ids):
                raise ValueError('Malformed evidence reference')
            mapping = cases[row['case_id']]['mapping']
            v2_ids = {m['v2_id'] for m in mapping if m['v2_id']}
            v2_ids.update(cases[row['case_id']]['v2_only_ids'])
            checks[reviewer][row['case_id']] = dict(
                invalid_v2_ids=sorted(set(ids) - v2_ids),
                invalid_legacy_ids=sorted(set(ids) - {m['old_id'] for m in mapping}),
                duration_matches=elapsed == float(row['minutes']),
                empty_blockers=not row['blockers'].strip())

    comparison = {
        cid: {field: {w: answers[w][cid][field] for w in answers} for field in ALLOWED}
        for cid in cases}
    summary = {
        field: sum(answers['Andrew'][cid][field] == answers['Leticia'][cid][field]
                   for cid in cases) for field in ALLOWED}
    times = {w: dict(total_minutes=sum(float(r['minutes']) for r in rows.values()),
                     median_minutes=sorted(float(r['minutes']) for r in rows.values())[3])
             for w, rows in answers.items()}
    return dict(schema_version=1, human_adjudication='pending',
                input_sha256=hashes, evidence=cases, answer_checks=checks,
                comparison=comparison, equal_answer_counts=summary, time=times)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    report = audit()
    text = json.dumps(report, ensure_ascii=False, indent=2) + '\n'
    if args.output:
        with args.output.open('x', encoding='utf-8', newline='\n') as stream:
            stream.write(text)
    else:
        print(text, end='')


if __name__ == '__main__':
    main()