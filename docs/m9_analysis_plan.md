# Plano de análise M9 — protocolo prospectivo

<!-- BEGIN FROZEN RESEARCH QUESTIONS v1.0 -->
**RQs congeladas — versão 1.0 (2026-11-15). Fonte: `docs/research_questions.json`.**

**RQ1 — principal, censo por referência**

Com que frequência as referências a código associadas a tarefas OpenSpec concluídas estão ausentes no commit-âncora, e como essa frequência varia entre mudanças ativas e arquivadas?

**RQ2 — secundária, descritiva/preliminar**

Como as referências ausentes da amostra M8, com caminhos relativos e extensão, são classificadas pelo procedimento de análise histórica, e como essa composição varia entre faixas de popularidade dos repositórios?

**Canonical English wording**

**RQ1:** How frequently are code references attached to completed OpenSpec tasks absent at the anchor commit, and how does this frequency vary between active and archived changes?

**RQ2:** How are sampled missing references with relative paths and extensions in M8 classified by the repository-history procedure, and how does this composition vary across repository popularity bands?

Acessibilidade/M9 não integra as RQs do short. Categorias históricas não comprovam falha de implementação; popularidade não é maturidade.
<!-- END FROZEN RESEARCH QUESTIONS -->

**Registro:** 2026-11-15. **Status:** decisões abaixo fixadas; associação M9 não executada.

Este documento registra decisões para a pergunta de acessibilidade × rastreabilidade no nível da tarefa. Não é um pré-registro anterior aos resultados históricos M3/M8 ou à validação lexical já observados. O protocolo ainda precisa dos detalhes e critérios abaixo antes da análise; registrar este arquivo não autoriza o 9.4.

## Decisões fixadas

- **Unidade primária:** tarefa, não referência. A análise por referência será secundária.
- **Exposição A=1:** tarefa classificada como relacionada à acessibilidade por procedimento ainda a implementar e validar. A=0 exige classificação negativa, não mera ausência de vínculo.
- **Y=1:** existe pelo menos uma referência elegível confirmadamente ausente na âncora (`exists_at_anchor=0`). Não usar `never` como substituto.
- **Y=0:** todas as referências elegíveis estão presentes e não há pendência que impeça determinar o desfecho.
- **Observação parcial:** uma ausência confirmada determina Y=1 mesmo que outra referência tenha estado desconhecido; sem ausência confirmada e com pendência, Y permanece desconhecido, nunca zero.
- **Exposição desconhecida:** excluída da comparação primária, contabilizada separadamente e considerada em sensibilidade. Ausência de vínculo não é não acessibilidade.
- **Universo primário:** tarefas concluídas com referência elegível, âncora utilizável, desfecho determinável e exposição conhecida. Tarefas sem referências não são casos de presença.

Com p1=P(Y=1|A=1) e p0=P(Y=1|A=0), H0: p1=p0; H1: p1≠p0. O contraste é associativo, não causal; ausência de referência não prova falha de implementação.

## Pendências obrigatórias antes do 9.4

1. Definir identidade estável da tarefa, subtarefas, deduplicação, revisões e múltiplas âncoras.
2. Definir elegibilidade de referências, normalização e estados não resolvidos; auditar a resolução na âncora.
3. Implementar e auditar a ponte spec → bloco → tarefa → referência, com cobertura, ambiguidades e desconhecidos explícitos. O join por change não demonstra atribuição ao item de tarefa.
4. Revisar segmentador e codebook v2 draft, implementar o classificador contextual e congelar a versão candidata antes da nova amostra. Os casos de desenvolvimento não são validação independente.
5. Fixar amostragem, pesos, tamanho, critérios de aprovação e tratamento de discordâncias antes de rotular. Validar a exposição final em tarefas, inclusive negativos e regiões sem detecção. Não extrapolar revocação condicional para global. Um único revisor não fornece concordância interavaliadores.
6. Completar e fixar o plano estatístico antes de inspecionar a associação: população-alvo, exclusões, magnitude principal, medidas complementares, dependência por repositório, sensibilidades e eventual confundimento. Distinguir descrição do corpus de inferência para população/processo mais amplo; não introduzir p-valores em análises puramente censitárias.
7. Fixar apresentação de denominadores, fluxo de inclusão, desconhecidos e sensibilidades (unidade tarefa/referência, número de referências, erros de exposição e casos parcialmente observáveis).

Não há exigência de GEE, nem introdução de `statsmodels` (proibido no projeto). A escolha do método de inferência permanece pendente, não autoriza tratar tarefas do mesmo repositório como independentes.

## Separação do short paper

O short usa o censo por referência (RQ1) e categorias históricas M8 descritivas/preliminares (RQ2), sem nova auditoria humana. Acessibilidade/M9 fica fora dos resultados do short, como frente histórica/futura separada. A precisão ponderada de 54% da rodada 1 em linhas OpenSpec resultou em **repensar**; não valida exposição por tarefa ou repositório. Os resultados históricos não respondem a H0/H1 acima. Implementação/validação task-level ficam para trabalho posterior. Fixar e commitar o plano completo antes do 9.4; nenhum commit/push é realizado nesta entrega.
