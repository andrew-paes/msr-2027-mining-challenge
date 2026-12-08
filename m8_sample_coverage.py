"""Derive M8 coverage from preserved selection/results, without Git or network."""
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
BUCKETS = ['0-9', '10-99', '100+']


def summarize(sample, results):
    """Count repositories separately from reference rows; reject inconsistent keys."""
    for frame in (sample, results):
        if frame[['repo_name', 'star_bucket']].isna().any().any():
            raise ValueError('Missing repository or star band')
        if not set(frame.star_bucket).issubset(BUCKETS):
            raise ValueError('Unknown star band')
    if sample.repo_name.duplicated().any():
        raise ValueError('Repeated selected repository')
    selected = sample.set_index('repo_name').star_bucket
    if not results.repo_name.isin(selected.index).all():
        raise ValueError('Result outside preserved selection')
    if not results.star_bucket.eq(results.repo_name.map(selected)).all():
        raise ValueError('Result star band differs from selection')
    rows = []
    for band in BUCKETS:
        n = int(sample.star_bucket.eq(band).sum())
        observed = results.loc[results.star_bucket.eq(band)]
        count = int(observed.repo_name.nunique())
        rows.append(dict(star_bucket=band, selected_repos=n,
                         observed_repos=count, no_results_repos=n-count,
                         classified_references=len(observed)))
    table = pd.DataFrame(rows)
    total = {'star_bucket': 'Total', **table.drop(columns='star_bucket').sum().to_dict()}
    return pd.concat([table, pd.DataFrame([total])], ignore_index=True)


def render(table):
    """Render portable Markdown without an optional tabulate dependency."""
    lines = [
        '# Historical M8 sample coverage', '',
        'Supporting table derived from the preserved selection and results; this is not a new human audit.', '',
        '| Star band | Selected repositories | With results | Without results | Classified references |',
        '|---|---:|---:|---:|---:|',
    ]
    for row in table.itertuples(index=False, name=None):
        lines.append('| ' + ' | '.join(str(value) for value in row) + ' |')
    lines += ['',
        'Sources: `data/classification_sample.csv` and `data/classification_results.csv`, under the root '
        '`C:\\Users\\andre\\source\\repos\\msr-2027\\msr-2027-mining-challenge`.', '',
        'Reproduction: `python -B m8_sample_coverage.py` at the root above. '
        'Numerical output: `data/m8_sample_coverage.csv`. No cloning or reclassification.', '',
        '“Without results” means absent from the classifications CSV; it does not establish deletion, '
        'privacy or any other specific cause. Even in the 100+ band, selecting the entire frame '
        'did not yield complete observed coverage. References are not distinct files or tasks.', '',
        'Editorial use: supporting table; inclusion in the body depends on space. '
        'The two figures and the global category table remain the main selection. '
        'M8 proportions are observed and unweighted, not estimates for the entire population.', '',
    ]
    return '\n'.join(lines)


def main():
    table = summarize(pd.read_csv(HERE/'data/classification_sample.csv'),
                      pd.read_csv(HERE/'data/classification_results.csv'))
    (HERE/'docs/m8_sample_coverage.md').write_text(render(table), encoding='utf-8')
    table.to_csv(HERE/'data/m8_sample_coverage.csv', index=False)
    print(table.to_string(index=False))


if __name__ == '__main__':
    main()