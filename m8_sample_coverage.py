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
        '# Cobertura da amostra histórica M8', '',
        'Tabela de suporte derivada da seleção e dos resultados preservados; não é nova auditoria humana.', '',
        '| Faixa de estrelas | Repositórios selecionados | Com resultados | Sem resultados | Referências classificadas |',
        '|---|---:|---:|---:|---:|',
    ]
    for row in table.itertuples(index=False, name=None):
        lines.append('| ' + ' | '.join(str(value) for value in row) + ' |')
    lines += ['',
        'Fontes: `data/classification_sample.csv` e `data/classification_results.csv`, sob a raiz '
        '`C:\\Users\\andre\\source\\repos\\msr-2027\\msr-2027-mining-challenge`.', '',
        'Reprodução: `python -B m8_sample_coverage.py` na raiz acima. '
        'Saída numérica: `data/m8_sample_coverage.csv`. Sem clone ou reclassificação.', '',
        '“Sem resultados” significa ausência no CSV de classificações; não demonstra exclusão, '
        'privacidade ou outra causa específica. Mesmo na faixa 100+, a seleção integral do frame '
        'não produziu cobertura observada integral. Referências não são arquivos ou tarefas distintos.', '',
        'Uso editorial: tabela de suporte; inclusão no corpo depende do espaço. '
        'As duas figuras e a tabela global de categorias permanecem a seleção principal. '
        'Proporções M8 são observadas e não ponderadas, não estimativas de toda a população.', '',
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