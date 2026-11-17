# Arco do estudo — guia para escrever o short paper

**Atualizado em 15/11/2026.** Distinguir trajetória exploratória, resultados atuais e trabalho futuro. Este guia não substitui código, dados ou protocolo.

## 1. O arco em um parágrafo

Exploramos GitSkills e SpecMine e concentramos a rastreabilidade em SpecMine/OpenSpec, onde os campos disponíveis combinam tarefa marcada como concluída, referência de código e commit-âncora. Migramos do sample para o corpus completo para não depender de sua composição particular. No censo, 34.227 de 332.168 **referências** de tarefas concluídas com âncora foram registradas como ausentes (10,3%); a taxa é maior em changes ativas (17,7%) do que em arquivadas (9,0%), embora estas concentrem 73,5% dos casos. Aproximadamente 91% dos ausentes têm formato compatível com referência a arquivo, o que não valida existência ou resolução. Na amostra histórica, selecionamos 152 repositórios por popularidade e linguagem; obtivemos 1.298 referências classificadas em 137 repositórios. O procedimento atribuiu 54,5% a `never` e 29,5% a `deleted_before_anchor`: 84% é a soma dessas categorias, não prova de não implementação. A composição varia por popularidade. Acessibilidade permanece exploratória: o detector lexical recebeu decisão **repensar** e a associação task-level não foi executada.

## 2. Título e perguntas finais

**Done but Missing: Measuring the Reference-to-Code Gap in OpenSpec**

**RQ1 — principal, censitária:** How frequently are code references attached to completed OpenSpec tasks absent at the anchor commit, and how does this frequency vary across the change lifecycle?

**RQ2 — secundária, descritiva/preliminar:** How are sampled missing relative-path references classified by the repository-history procedure?

Acessibilidade é observação exploratória e motivação futura, não terceira pergunta respondida.

### Perguntas históricas

Na exploração consideramos rastreabilidade, acessibilidade e revisão de PRs. A camada de PRs observada contém somente merged, limitando comparação aceito/rejeitado e não medindo confiança. Rastreabilidade tornou-se o eixo central. A extração lexical produziu candidatos, não uma resposta validada sobre tarefas de acessibilidade. Não confundir Q1–Q3 históricos com RQ1/RQ2 finais.

## 3. Vocabulário e unidade

| Termo | Significado e limite |
|---|---|
| Referência | Registro em `openspec_code_refs`, unidade do censo; não tarefa ou arquivo distinto. Uma tarefa pode mencionar vários arquivos. |
| Concluída | `task_done=1`, declaração no documento, não implementação conferida. |
| Âncora | Versão indicada por `anchor_sha`; não nulo é o filtro histórico, não validação independente de toda âncora. |
| Ausente | Estado registrado `exists_at_anchor=0`, não ausência comprovada da funcionalidade. |
| Ambíguo | Estado `2`; no denominador histórico, fora do numerador de ausência. |
| Taxa | Ausentes de um grupo / referências daquele grupo. |
| Composição | Categoria / conjunto já selecionado, como ausentes ou classificadas. |
| Censo | Todos os registros do universo operacional no corpus, não todos os projetos do mundo nem ausência de erro de mensuração. |
| Popularidade | Faixas de estrelas, não maturidade, qualidade ou seriedade. |

## 4. Da exploração ao censo (M0–M4)

O corpus completo tem 470.795 specs, sendo 274.955 OpenSpec (58,4%). A rastreabilidade fica no OpenSpec por disponibilidade dos campos; não é exclusividade universal da ferramenta. A observação lexical multi-tool tem outro escopo.

O sample inicial tem 28.583 specs (6,1%), com composição diferente: OpenSpec é 77,4% contra 58,4% no completo, e a camada de PRs cobre fração muito maior do completo que a de specs. A assimetria dos tamanhos orienta resumos, não determina testes posteriores. Migramos para o completo sem presumir representatividade probabilística do sample. Não inferir direção exata de viés apenas dessas marginais. O sample inicial é diferente da amostra M8.

Filtro do censo: `task_done=1 AND anchor_sha IS NOT NULL`.

| Estado | Referências |
|---|---:|
| Ausentes (`0`) | 34.227 |
| Presentes (`1`) | 297.822 |
| Ambíguas (`2`) | 119 |
| **Total histórico** | **332.168** |
| Sem âncora, excluídas | 8.746 |

Taxa: 34.227/332.168 = 10,3041%, publicada como **10,3%**. Manter as 119 ambiguidades explícitas, sem chamá-las de presentes e sem trocar silenciosamente o denominador. Os 51.979 ausentes na tabela completa incluem tarefas não marcadas como concluídas e não são o numerador de RQ1.

### Ciclo de vida: papel derivado do caminho

`classify_spec_role()` usa `artifact_path`: change ativa e arquivada são categorias irmãs de diretório, não uma comprovação da entrega. `living` e `na` não contribuem com referências no recorte.

| Grupo | Referências | Ausentes | Taxa | Parcela dos ausentes |
|---|---:|---:|---:|---:|
| Ativa | 51.174 | 9.062 | 17,7% | 26,5% |
| Arquivada | 280.869 | 25.159 | 9,0% | 73,5% |
| Residual | 125 | 6 | 4,8% | 0,02% |
| **Total** | **332.168** | **34.227** | **10,3%** | **100%** |

Parcelas arredondadas podem não somar exatamente 100%. **Taxa não é composição:** 17,7% usa 51.174; 9,0% usa 280.869; 73,5% usa 34.227. A global é a média das taxas não arredondadas ponderada pelos tamanhos. Não usar igualdade exata com taxas já arredondadas.

Ativas têm razão de taxas próxima de 1,98 e diferença próxima de 8,75 pontos percentuais. Arquivadas têm cerca de 5,49 vezes mais referências, não necessariamente mais tarefas ou projetos na mesma proporção. São contrastes descritivos; não provar causalidade, abandono ou marcação antecipada de conclusão.

## 5. Formato não é existência (M5/M7)

Entre os ausentes: 17.799 caminhos relativos com extensão, 13.326 nomes isolados com extensão, 2.041 globs, 807 nomes sem extensão e 254 caminhos absolutos.

Os dois primeiros somam 31.125/34.227 = 90,9%, aproximadamente 91%. Isso descreve **sintaxe**, não arquivos reais, semântica ou validade do resolvedor. Os outros 9% não são necessariamente ruído. Um nome isolado pode ser ambíguo.

A calibração M7 em referências presentes mede diferenças entre caminho escrito e resolvido; não transferir essa taxa automaticamente para ausentes. Bare filenames continuam limitação de cobertura.

## 6. Amostra e diário recuperado (M8)

Frame restrito a repositórios com referências ausentes `relative_ext`. Sorteio por estrela × linguagem, alocação desproporcional, semente 42.

| Estrelas | Frame (repos) | Selecionados | Sem resultados | Refs classificadas |
|---|---:|---:|---:|---:|
| 0–9 | 2.332 | 50 | 6 | 247 |
| 10–99 | 147 | 45 | 4 | 486 |
| 100+ | 57 | 57 | 5 | 565 |
| **Total** | **2.536** | **152** | **15** | **1.298** |

Resultados cobrem 137 repositórios. Seleção integral de 100+ não implica censo observado: cinco não produziram resultados. Não atribuir falhas a exclusão/privacidade sem logs.

A semente não basta: a ordem do frame importa e sua consulta não fixa `ORDER BY`. Preservar `classification_frame.csv` e `classification_sample.csv`; reconstrução do Parquet pode mudar a seleção. Não afirmar que sorteio elimina todo viés nem que todos os estratos têm a mesma chance.

| Categoria atribuída | n | % |
|---|---:|---:|
| `never` | 707 | 54,5 |
| `deleted_before_anchor` | 383 | 29,5 |
| `created_later` | 120 | 9,2 |
| `renamed` | 53 | 4,1 |
| `other` | 35 | 2,7 |
| **Total** | **1.298** | **100,0** |

Nenhuma observação recebeu `alternative_path`; isso não prova inexistência de implementação em outro caminho. `never` significa nenhuma adição detectada para o caminho no histórico recuperado pesquisado com `--all`, não funcionalidade nunca implementada. `deleted_before_anchor` indica classificação baseada no histórico detectado, não não implementação. A soma 1.090/1.298 = 84,0% é soma de duas categorias.

**Limites:** falhas Git não são distinguidas de saída vazia; datas não estabelecem ancestralidade; renomeações não demonstram presença na âncora; basename/resolução requer auditoria. Não houve validação independente caso a caso. RQ2 permanece secundária e preliminar.

**Composição por popularidade:** em 0–9, `deleted_before_anchor` é 46,2% e `never` 40,9%; `never` é 56,4% em 10–99 e 58,8% em 100+. Não interpretar como churn versus não implementação conforme amadurecimento.

São proporções **não ponderadas das referências observadas**. Generalização requer probabilidades por estrela × linguagem, tratamento da não resposta e definição da população elegível. Frações agregadas por faixa não bastam. Bare filenames não estão cobertos.

## 7. Acessibilidade: pista com mensuração pendente

Multi-tool: 97.883 linhas candidatas, 10.717 repositórios, indicador lexical `verifiable` em 27,1% (OpenSpec 37,0%, SpecKit 35,6%, `docs_embedded` 8,9%). Não são requisitos humanos confirmados; ausência do indicador não prova não verificabilidade.

| Detecção no repo | Refs M8 | `never` agregado | Repos | Mediana por repo |
|---|---:|---:|---:|---:|
| Com | 891 | 60,4% | 56 | 70,7% |
| Sem | 407 | 41,5% | 81 | 50,0% |

As proporções são por referência com exposição por repo; medianas e Mann–Whitney são por repo. O teste bilateral histórico deu p=0,169212 (publicar 0,169), sem correção pelo desenho amostral. Não estima chance de ser só sorte, não prova igualdade e não responde à hipótese task-level.

Validação rodada 1 em **linhas OpenSpec**: precisão ponderada 54,00% (limites aproximados 14,22%–88,31%), decisão **repensar**. Revocação condicional 47,90% (5,47%–86,89%), sem specs inteiramente não detectadas. Não extrapolar para tarefas, repos ou outras ferramentas. O detector não foi aprovado; material contextual posterior é desenvolvimento, não nova validação independente.

## 8. Roteiro de escrita e duas figuras

1. Introdução: declaração de conclusão versus presença de referências; RQ1/RQ2; escopo OpenSpec.
2. Dados/método: filtro, estados, papéis por caminho; frame, sorteio M8 e regras/limitações.
3. RQ1: censo, taxa versus composição; formato de caminhos como complemento.
4. RQ2: categorias e distribuição por estrelas, descritiva/preliminar.
5. Discussão/limitações: resolvedor, histórico, amostra, não resposta, acessibilidade e futuro.
6. Conclusão: gap observado de referências, não falha de implementação comprovada.

| Figura | Arquivo | Papel |
|---|---|---|
| 1 | `chart_paper_gap.png` | Censo total/ativa/arquivada, contagens/denominadores, ambiguidades/residual; sem p-valor ou intervalo amostral. |
| 2 | `chart_by_bucket.png` | Categorias por popularidade; proporções observadas não ponderadas e limites da cobertura. |

Imagens em `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\data`. Não criar outra Figura 1. `chart_census.png`, `chart_outcomes.png`, `chart_bridge.png` e `chart_bridge_repo.png` permanecem no projeto, fora do short. Acessibilidade fica em texto.

Não alegar primeiro estudo sem revisão bibliográfica específica, nem atribuição causal à IA, nem que arquivos ausentes provam funcionalidade faltante.

## 9. Próximo capítulo: protocolo task-level M9

Pergunta bilateral: tarefas de acessibilidade diferem das demais na probabilidade de ter ≥1 referência elegível ausente?

- Unidade: tarefa; análise por referência secundária.
- A=1 exige classificação validada atribuída à tarefa; ausência de vínculo não define A=0.
- Y=1: ≥1 referência elegível confirmadamente ausente na âncora, `exists_at_anchor=0`, nunca `never` como substituto.
- Y=0: referências elegíveis presentes, sem pendência; observação parcial sem ausência confirmada é desconhecida.
- Exposição desconhecida: fora da comparação primária, reportada e considerada em sensibilidade.
- Universo: concluídas com referência elegível, âncora utilizável, desfecho determinável e exposição conhecida.

Faltam identidade/subtarefas/âncoras, elegibilidade, ponte spec → bloco → tarefa → referência, classificador contextual v2, validação nova independente do desenvolvimento e plano agrupado por repositório. Segmentador draft não é classificador validado. Não exigir GEE nem usar `statsmodels`. Fixar e commitar o plano completo antes do 9.4. Associação ainda não executada.

Demais prioridades: mensuração comparável fora do OpenSpec, auditoria histórica, pesos/não resposta e extensão a `bare_ext`.

## 10. Mapa de números para consulta

| Número | Leitura permitida | Denominador |
|---|---|---|
| 10,3% | Ausentes registradas | 332.168 refs concluídas com âncora, incluindo ambiguidades |
| 17,7% / 9,0% | Taxas ativa/arquivada | 51.174 / 280.869 refs |
| 73,5% | Parcela em arquivadas | 34.227 ausentes |
| ≈91% | Formato relativo+extensão ou nome+extensão | 34.227 ausentes |
| 54,5% / 29,5% | Categorias atribuídas | 1.298 classificadas |
| 84% | Soma de duas categorias | 1.298 classificadas |
| 27,1% | Indicador lexical | 97.883 candidatos multi-tool |
| 60,4% / 41,5% | `never` agregado, exposição por repo | 891 / 407 refs |
| 70,7% / 50,0% | Medianas por repo | 56 / 81 repos |
| 54% | Precisão ponderada rodada 1: repensar | Universo de linhas OpenSpec detectadas auditado por amostra |

## 11. Fontes de verdade e checklist

Raiz: `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge`. Consultar `docs\short_paper_results.md`, `docs\m9_analysis_plan.md`, `reasoning.md` e `reproduction-steps.md`. Este guia e a historinha ficam fora do repositório e não aparecem em seu git diff.

Antes de submeter: todo percentual tem unidade/denominador? Separou medida, categoria e interpretação? Distinguiu resultado histórico e decisão futura? As duas figuras têm ressalvas? Não regenerar resultados silenciosamente para alinhar narrativa e não executar M9 para completar o short.
