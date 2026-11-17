"""Build blind M8 training packets without changing historical classifications.

Uses only the standard library. Network access requires --clone. No labels
are generated: human reviewers must complete their own forms independently.
"""
import argparse
import csv
import hashlib
import json
import posixpath
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY = ('repo_name', 'code_path', 'artifact_path', 'anchor_sha')
FIELDS = ['case_id', 'reviewer', 'started_utc', 'minutes', 'evidence_sufficient',
          'path_interpretation', 'anchor_state', 'history_category',
          'evidence_ids', 'justification', 'blockers', 'finished_utc']


def stable_id(row):
    return hashlib.sha256(json.dumps([row[k] for k in KEY],
                                    ensure_ascii=False).encode()).hexdigest()


def select_cases(rows):
    """Purposive diversity training set, NOT a probability validation sample."""
    selected, repos = [], set()
    for category in ['never', 'deleted_before_anchor', 'created_later',
                     'renamed', 'other', 'never', 'deleted_before_anchor']:
        pool = sorted((r for r in rows if r['classification'] == category
                       and r['repo_name'] not in repos), key=stable_id)
        if not pool:
            raise ValueError('Insufficient distinct repositories for training')
        selected.append(dict(pool[0]))
        repos.add(pool[0]['repo_name'])
    return sorted(selected, key=lambda r: hashlib.sha256(
        ('pilot-order:' + stable_id(r)).encode()).hexdigest())


def run(args, timeout=60):
    try:
        p = subprocess.run(args, capture_output=True, text=True,
                           encoding='utf-8', errors='replace', timeout=timeout)
        return dict(command=args, returncode=p.returncode,
                    stdout=p.stdout, stderr=p.stderr, timed_out=False)
    except (subprocess.TimeoutExpired, OSError) as exc:
        return dict(command=args, returncode=None, stdout='',
                    stderr=str(exc), timed_out=isinstance(exc, subprocess.TimeoutExpired))


def collect(row, cache, clone=False):
    repo = row['repo_name']
    if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', repo):
        raise ValueError('Unsafe repository name')
    if not re.fullmatch(r'[0-9a-fA-F]{40}', row['anchor_sha']):
        raise ValueError('Invalid anchor SHA')
    dest = cache / repo.replace('/', '__')
    records = []

    def git(*args):
        result = run(['git', '-C', str(dest), *args])
        records.append(result)
        return result

    if not dest.exists() and clone:
        records.append(run(['git', 'clone', '--no-checkout',
                            'https://github.com/' + repo + '.git', str(dest)], 120))
    if not dest.exists():
        return dict(status='blocked_no_clone', resolved_path=None, records=records)
    check = git('rev-parse', '--git-dir')
    if check['returncode'] != 0:
        return dict(status='blocked_invalid_clone', resolved_path=None, records=records)
    git('remote', '-v')
    git('rev-parse', '--is-shallow-repository')
    git('show-ref')
    git('config', '--get', 'remote.origin.fetch')
    git('replace', '-l')
    git('status', '--porcelain')
    anchor = row['anchor_sha']
    check = git('cat-file', '-t', anchor)
    if check['returncode'] != 0 or check['stdout'].strip() != 'commit':
        return dict(status='blocked_anchor_unavailable', resolved_path=None, records=records)
    cp = row['code_path'].strip()
    if cp.startswith(('./', '../')):
        cp = posixpath.normpath(posixpath.join(posixpath.dirname(row['artifact_path']), cp))
    git('show', '-s', '--format=fuller', anchor)
    tree = git('ls-tree', '-rz', '--full-tree', anchor)
    # Exact tree entry comparison avoids basename/pathspec guesses.
    entries = [item.split('\t', 1) for item in tree['stdout'].split('\0') if '\t' in item]
    matches = [entry for entry in entries if entry[1] == cp]
    records.append(dict(command=['derived', 'exact-tree-match', cp],
                        returncode=0 if tree['returncode'] == 0 else None,
                        stdout=json.dumps(matches, ensure_ascii=False), stderr='', timed_out=False))
    git('show', anchor + ':' + row['artifact_path'])
    git('--literal-pathspecs', 'log', '--all', '--full-history',
        '--format=commit %H %P %cI', '--name-status', '--', cp)
    git('--literal-pathspecs', 'log', '--all', '--follow', '--find-renames',
        '--format=commit %H %P %cI', '--name-status', '--', cp)
    events = git('--literal-pathspecs', 'log', '--all', '--diff-filter=AD',
                 '--format=%H', '--', cp)
    hashes = list(dict.fromkeys(re.findall(r'(?m)^[0-9a-f]{40}$', events['stdout'])))
    for commit in hashes[:60]:
        git('merge-base', '--is-ancestor', commit, anchor)
        git('merge-base', '--is-ancestor', anchor, commit)
    return dict(status='collected_not_human_verified', resolved_path=cp,
                ancestry_events_total=len(hashes), ancestry_events_checked=min(60, len(hashes)),
                records=records)


def write_csv(path, fields, rows):
    with path.open('w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def render_case(case_id, row, evidence):
    lines = [f'# {case_id} — treinamento', '',
             '**Sem julgamento humano ou categoria sugerida.**', '',
             f"- Repositório: `{row['repo_name']}`",
             f"- Referência extraída: `{row['code_path']}`",
             f"- Artefato: `{row['artifact_path']}`",
             f"- Âncora: `{row['anchor_sha']}`",
             f"- Caminho operacional do resolvedor: `{evidence['resolved_path']}`",
             f"- Estado da coleta: `{evidence['status']}`", '',
             'O caminho operacional é uma hipótese do resolvedor, não um julgamento semântico.',
             'A árvore completa e o artefato ajudam a avaliar alternativas. Não há prova de funcionalidade.',
             'Histórico limitado às refs recuperadas; sem garantia de branches apagadas ou histórico reescrito.',
             'Clone sem checkout: status com D não significa remoção histórica; use a árvore da âncora.',
             'merge-base: retorno 0 = ancestral; 1 = não ancestral; outros = erro.',
             f"Eventos com ancestralidade verificada: {evidence.get('ancestry_events_checked', 0)}"
             f"/{evidence.get('ancestry_events_total', 0)} (limite 60).", '']
    for i, record in enumerate(evidence['records'], 1):
        lines.extend([f'## E{i:03d}', '',
                      'Comando (argumentos): ' + json.dumps(record['command'], ensure_ascii=False),
                      f"Retorno: {record['returncode']}; timeout: {record['timed_out']}", '',
                      'Saída padrão (NUL da árvore exibido como quebra de linha):', ''])
        for value in [record['stdout'].replace('\0', '\n'), record['stderr']]:
            fence = '`' * max(3, 1 + max((len(m) for m in re.findall(r'`+', value)), default=0))
            lines.extend([fence + 'text', value or '(vazio)', fence, ''])
            if value == record['stdout'].replace('\0', '\n'):
                lines.extend(['Saída de erro:', ''])
    return '\n'.join(lines) + '\n'


def build(source, output, cache, clone=False):
    # Refuse overwriting independent answers or evidence snapshots.
    if output.exists():
        raise FileExistsError(f'Output already exists: {output}')
    with source.open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    selected = select_cases(rows)
    output.mkdir(parents=True)
    cache.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        evidence = list(pool.map(lambda r: collect(r, cache, clone), selected))
    private = output / 'COORDENACAO_NAO_COMPARTILHAR'
    private.mkdir()
    manifest = dict(generated_utc=datetime.now(timezone.utc).isoformat(),
                    source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                    script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                    selection='purposive category diversity; deterministic SHA256 ordering; seven distinct repos',
                    training_only=True, blind_limit='Prior exposure and repository browsing can reveal labels.',
                    cases=[dict(case_id=f'P{i:02d}', identity_sha256=stable_id(r),
                                original=r, collection_status=e['status'])
                           for i, (r, e) in enumerate(zip(selected, evidence), 1)])
    (private / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    for i, ev in enumerate(evidence, 1):
        (private / f'P{i:02d}_raw_evidence.json').write_text(
            json.dumps(ev, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    for reviewer in ['Andrew', 'Leticia']:
        folder = output / reviewer
        folder.mkdir()
        forms = []
        for i, (row, ev) in enumerate(zip(selected, evidence), 1):
            cid = f'P{i:02d}'
            (folder / (cid + '.md')).write_text(render_case(cid, row, ev), encoding='utf-8')
            forms.append({**dict.fromkeys(FIELDS, ''), 'case_id': cid, 'reviewer': reviewer})
        write_csv(folder / 'respostas.csv', FIELDS, forms)
        (folder / 'LEIA_PRIMEIRO.md').write_text(
            '# Piloto individual\n\nLeia o protocolo compartilhado antes de P01.\n'
            'Preencha somente seu respostas.csv. Não consulte a pasta do outro avaliador,\n'
            'a coordenação ou classification_results.csv. Não compartilhe julgamentos até\n'
            'entregar uma cópia datada. Casos bloqueados recebem não determinável, não never.\n'
            'Este é treinamento: não usar para estimar acurácia ou kappa de validação.\n', encoding='utf-8')
    status = dict(training_only=True, cases=len(selected),
                  collection_statuses={f'P{i:02d}': e['status'] for i, e in enumerate(evidence, 1)})
    (output / 'collection_status.json').write_text(json.dumps(status, indent=2)+'\n', encoding='utf-8')
    return status


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=HERE/'data'/'classification_results.csv')
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--cache', required=True, type=Path)
    parser.add_argument('--clone', action='store_true')
    args = parser.parse_args()
    print(json.dumps(build(args.source, args.output, args.cache, args.clone), indent=2))


if __name__ == '__main__':
    main()