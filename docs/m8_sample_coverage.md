# Cobertura da amostra histórica M8

Tabela de suporte derivada da seleção e dos resultados preservados; não é nova auditoria humana.

| Faixa de estrelas | Repositórios selecionados | Com resultados | Sem resultados | Referências classificadas |
|---|---:|---:|---:|---:|
| 0-9 | 50 | 44 | 6 | 247 |
| 10-99 | 45 | 41 | 4 | 486 |
| 100+ | 57 | 52 | 5 | 565 |
| Total | 152 | 137 | 15 | 1298 |

Fontes: `data/classification_sample.csv` e `data/classification_results.csv`, sob a raiz `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge`.

Reprodução: `python -B m8_sample_coverage.py` na raiz acima. Saída numérica: `data/m8_sample_coverage.csv`. Sem clone ou reclassificação.

“Sem resultados” significa ausência no CSV de classificações; não demonstra exclusão, privacidade ou outra causa específica. Mesmo na faixa 100+, a seleção integral do frame não produziu cobertura observada integral. Referências não são arquivos ou tarefas distintos.

Uso editorial: tabela de suporte; inclusão no corpo depende do espaço. As duas figuras e a tabela global de categorias permanecem a seleção principal. Proporções M8 são observadas e não ponderadas, não estimativas de toda a população.
