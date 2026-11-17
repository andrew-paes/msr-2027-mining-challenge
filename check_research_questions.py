"""Check frozen RQ blocks in current project documentation (standard library)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
START = '<!-- BEGIN FROZEN RESEARCH QUESTIONS v1.0 -->'
END = '<!-- END FROZEN RESEARCH QUESTIONS -->'
DOCUMENTS = ['README.md', 'reasoning.md', 'reproduction-steps.md',
             'docs/related_work_plan.md', 'docs/short_paper_results.md',
             'docs/m9_analysis_plan.md', 'docs/m8_audit_pilot.md',
             'docs/research_questions.md']


def block(data):
    return '\n'.join([START,
        '**RQs congeladas — versão 1.0 (2026-11-15). Fonte: `docs/research_questions.json`.**',
        '', '**RQ1 — principal, censo por referência**', '', data['rq1_pt'], '',
        '**RQ2 — secundária, descritiva/preliminar**', '', data['rq2_pt'], '',
        '**Canonical English wording**', '',
        '**RQ1:** ' + data['rq1_en'], '', '**RQ2:** ' + data['rq2_en'], '',
        'Acessibilidade/M9 não integra as RQs do short. Categorias históricas não comprovam falha de implementação; popularidade não é maturidade.',
        END])


def check(root=HERE):
    data = json.loads((root/'docs/research_questions.json').read_text(encoding='utf-8'))
    expected = block(data)
    errors = []
    for name in DOCUMENTS:
        text = (root/name).read_text(encoding='utf-8-sig')
        if text.count(START) != 1 or text.count(END) != 1:
            errors.append(name + ': bloco ausente ou duplicado')
        elif text[text.index(START):text.index(END)+len(END)] != expected:
            errors.append(name + ': redação divergente')
    draft = (root/'docs/short_paper_results.md').read_text(encoding='utf-8')
    for key in ['rq1_en', 'rq2_en']:
        if draft.count(data[key]) != 2:
            errors.append('docs/short_paper_results.md: pergunta da seção diverge de ' + key)
    return errors


if __name__ == '__main__':
    problems = check()
    if problems:
        raise SystemExit('\n'.join(problems))
    print('OK: RQs v1.0 idênticas nos 8 documentos e nas seções de resultados.')