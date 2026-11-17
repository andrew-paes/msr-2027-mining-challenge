# M9: fechamento da rodada 1 e plano de revisão humana

## Estado e proveniência

Atualização de estado em 15/11/2026: a rodada 1 foi registrada no commit `d1baabd`, posterior à rotulagem. O futuro “ocorrerá” no registro histórico abaixo descreve aquele momento, não uma pendência atual. Resultados/rótulos permanecem congelados; associação task-level não executada. O plano vigente está em `m9_analysis_plan.md`.

Registro posterior à observação dos resultados, em 14/11/2026. Este documento não é um pré-registro e não substitui o plano prospectivo necessário antes do 9.4. A regra de decisão foi escrita no fluxo de trabalho antes da aplicação dos rótulos; seu primeiro registro em commit nesta entrega ocorrerá depois da rotulagem. Não há comprovação por commit de anterioridade aos rótulos.

Os julgamentos foram fornecidos pelo pesquisador na conversa e aplicados sem adjudicação pelo agente. A precisão tem 100 julgamentos explícitos; a amostra negativa tem quatro positivos explícitos e 196 negativos por instrução do pesquisador. Não houve segundo avaliador independente. Os arquivos `data/m9_vocab_sample.csv` e `data/m9_recall_sample.csv` são a rodada 1 encerrada e não devem ser sobrescritos durante a revisão. A proveniência e os hashes estão em `data/m9_user_labels_provenance.json`; `data/m9_labels_before_user` preserva os arquivos anteriores à rotulagem, não uma avaliação independente. O script auxiliar de aplicação foi removido a pedido do pesquisador; seu hash no registro é apenas uma referência histórica, não um arquivo atualmente disponível.

## Resultado fechado

Saída completa reproduzível: `data/m9_round1_analysis.txt`, gerada por `python -B m9_analysis.py` com os rótulos originais.

| Medida | Numerador e denominador | Estimativa | Limites aproximados de 95% propagados |
|---|---|---:|---:|
| Precisão ponderada | 17.168,30 verdadeiros positivos estimados / 31.792 linhas detectadas | 54,00% | 14,22% a 88,31% |
| Revocação condicional | 17.168,30 TP estimados / (17.168,30 TP + 18.670,44 FN estimados) | 47,90% | 5,47% a 86,89% |
| Proporção positiva na amostra de precisão, sem pesos | 78 / 100 linhas humanas | 78,00% | Não substitui a precisão ponderada |
| Proporção positiva na amostra negativa | 4 / 200 linhas humanas | 2,00% | Wilson 95%: 0,78% a 5,03% |

Os limites agregados são propagados de Wilson por estrato com Bonferroni, não Wilson sobre contagens sintéticas. São aproximados, amplos e sem ajuste por agrupamento em spec/repositório. A revocação é condicional a specs com ao menos uma detecção; não abrange specs inteiramente ignoradas nem mede erro de exposição por repositório. Não sustenta a alegação de que a ponte com `never` é conservadora.

A regra aplicada à precisão ponderada não arredondada resulta em **repensar** (<60%). Isso não identifica sozinho a causa: o resultado caracteriza o detector sob a unidade linha, o codebook v1 e os julgamentos da rodada 1, não uma propriedade isolada das regexes. A regra e os resultados permanecem registrados mesmo se a adjudicação futura mudar a interpretação.

## Justificativa do avaliador, posterior à rodada 1

Esta seção preserva o relato do pesquisador responsável pelos julgamentos. As citações abaixo foram fornecidas por ele na conversa, após observar os resultados; não representam adjudicação pelo agente nem uma segunda avaliação independente.

> A regra 6 do codebook ("quando não resolvido, marque 0") me levou a marcar muitos cenários de teste e precondições como 0. Mas o próprio codebook (regra 2) diz: "a test... can be positive without shall or must" e "descriptive prose counts when it states required product behavior".

> Dos 22 negativos que eu marquei, só ~6 são falsos positivos reais (homônimos/incidentais). Os outros ~16 são limítrofes que eu marquei 0 por conservadorismo, e vários deles provavelmente deveriam ser 1.

> Isso significa que a precisão real é provavelmente maior que 54%: o meu viés conservador puxou a estimativa para baixo. Não é "o vocabulário falhou 46% das vezes"; é "o vocabulário falha claramente em ~6 casos, e há ~16 casos ambíguos que precisam de adjudicação".

Na leitura do avaliador, os grupos se distinguem assim:

- **Grupo A, seis falsos positivos claros:** NVDA como nome próprio e `role='student'` como autorização são homônimos; atalhos para power-users são erro de sentido; os dois casos de tabela e o item de release notes são incidentais. O avaliador considera esses seis casos reais de sobre-detecção e sugere, como possibilidades a avaliar depois, exigir contexto para `role=` e remover NVDA como termo solto. Essas sugestões não foram implementadas.
- **Grupo B, seis testes/precondições:** se os cenários validam comportamento de acessibilidade, o avaliador considera que devem receber `1` e que seu `0` foi conservador demais. É necessário verificar a finalidade do teste, não presumir positividade pelo uso de ARIA ou AT.
- **Grupo C, cinco headings:** o avaliador considera correta a regra de heading isolado igual a `0`, mas relata que o conteúdo logo abaixo, não amostrado, é claramente a11y. Seu diagnóstico é um problema de unidade linha versus bloco, não necessariamente de vocabulário.
- **Grupo D, cinco casos contextuais:** o avaliador relata conservadorismo em menções contrastivas, conteúdo meta e linguagem simples; considera necessária adjudicação humana com contexto, não uma correção automática de regex.

## Status metodológico da justificativa

O relato do avaliador é preservado como tal, inclusive sua avaliação de seis erros claros e sua hipótese de precisão maior. Não se conclui, sem revisão, que os outros 16 sejam positivos, que seis sejam o total verdadeiro de falsos positivos, ou que uma precisão corrigida exceda um limiar. Contagens de casos não explicam diretamente a queda ponderada, pois as probabilidades de seleção diferem. Tampouco 54% de precisão estimada significa que foram observadas falhas em 46 das 100 linhas: houve 22 negativos amostrais, com pesos desiguais.

A tensão percebida entre as regras 6 e 2 é uma justificativa para revisar sua aplicação, não demonstração automática de contradição lógica: a regra de dúvida se aplica ao caso não resolvido, enquanto a regra 2 admite testes substantivos. O contexto deverá esclarecer quais julgamentos permaneceram realmente não resolvidos. Os resultados e rótulos originais permanecem congelados; não foi calculada precisão corrigida.

## Fila de revisão dos 22 negativos

As chaves completas abaixo correspondem aos negativos da rodada 1. A coluna de justificativa registra a leitura fornecida pelo avaliador, não novos rótulos. Os textos entre aspas foram relatados pelo avaliador e ainda não foram reconferidos no JSONL durante esta atualização.

| Grupo | Spec SHA16 | Linha | Justificativa ou questão fornecida pelo avaliador |
|---|---|---:|---|
| A | 772793fbc9ced42b | 64 | NVDA como nome próprio de fixture de mídia |
| A | 582a5d2e0c72febe | 74 | role='student' como autorização, não ARIA |
| A | 07c9273003decd71 | 37 | Atalhos de teclado para power-users; erro de sentido |
| A | 79ab37216defd053 | 449 | Cabeçalho de tabela de documentação; incidental |
| A | 3915f86c5f61098f | 21 | Tabela enumerando contrast/focus/reduced motion; incidental |
| A | e1b3c2dae94505ce | 24 | Release notes: accessibility como item de lista; incidental |
| B | 60ee87e718808713 | 94 | Testa render com aria-label: o teste valida comportamento a11y? |
| B | 6a0b2e293f99dc8a | 31 | "WHEN a screen reader is attached": precondição de teste a11y |
| B | 767b14fd71d1e9cc | 23 | Lê aria-controls: teste de semântica |
| B | 8c4fdf82ea0565d1 | 32 | "assistive technology exposes": teste de AT |
| B | 699d69a62ab16bd9 | 198 | Clica em role=group aria-label: teste de semântica |
| B | 71cfb745846deff1 | 507 | "analyzed with axe/WCAG": precondição de auditoria |
| C | b008d6b82b5a8cfe | 185 | "Scenario: Screen reader support" |
| C | e736bc4760ce4101 | 170 | "Scenario: aria-modal role=dialog focus trap" |
| C | 425ce3f9b15678fb | 35 | "Scenario: Keyboard accessibility" |
| C | 30a1d08c51034fa8 | 44 | "Scenario: Keyboard navigation" |
| C | fad3cc54687b33aa | 34 | "Scenario: Toggle is keyboard accessible" |
| D | a52792ebb4de1d7d | 42 | "not a bare aria-busy div": menção contrastiva, não requisito na leitura do avaliador |
| D | 1b48cdb25e609c44 | 165 | "findings cite WCAG ratios": meta, mas sobre a11y |
| D | 64dd52ebe6085e3c | 245 | "plain language" genérico, sem deficiência |
| D | a7f9d33c3d3f40c8 | 5 | "plain language" para não técnicos |
| D | 2ef7bccf0fe5f170 | 80 | "no role=button/tabindex": ambíguo |

## Procedimento futuro de revisão

1. Preparação implementada em `m9_review_context.py`: recuperar o texto original e contexto local do JSONL usando o mesmo SHA16 e linha; exigir correspondência com o CSV e metadados. O pacote bilateral inclui todos os 22 negativos e 20 positivos aleatórios com cobertura das oito categorias detectadas, semente 42 e janela inicial de três linhas antes/depois. A hierarquia de headings acompanha cada item; ampliar manualmente o contexto quando necessário e registrar o intervalo adicional consultado, sem inferir automaticamente um bloco como nova unidade. A receita e a execução estão em `reproduction-steps.md`; a justificativa e os limites analíticos, na seção M9 de `reasoning.md`.
2. Criar um artefato separado com chave, texto, intervalo/contexto, rótulo e comentário originais, grupo proposto, rótulo revisado proposto, categorias propostas, justificativa, avaliador, data, versão do codebook e decisão final. Campos novos ficam vazios até julgamento humano.
3. Examinar se o teste expressa comportamento de acessibilidade ou usa um atributo apenas instrumentalmente. Formato GIVEN/WHEN/THEN não determina o rótulo sozinho.
4. Manter separados o julgamento da linha sob v1 e uma eventual interpretação do bloco. Um heading pode continuar negativo para a unidade linha, mesmo que o bloco seja positivo. Mudar para bloco exige definir fronteiras, deduplicação, universo e denominadores novos; não é só relabeling.
5. Não converter automaticamente os grupos B, C ou D em positivos. Registrar inclusive decisões de manter `0`. Se só o avaliador original revisar, chamar de revisão intra-avaliador, não confiabilidade independente. Kappa após adjudicação não estima a concordância inicial.
6. Os 42 itens constituem diagnóstico bilateral, não nova aprovação. Os 22 negativos têm inclusão igual a um dentro dos negativos da rodada 1; as probabilidades individuais dos positivos com cobertura de categorias não foram calculadas. A fração 20/78 não é essa probabilidade. Não substituir simplesmente 42 rótulos para recalcular precisão: revisar os 100 ou definir formalmente um estimador de duas fases. Também será necessário examinar a política aplicada à amostra de revocação. O pacote exibe os julgamentos e grupos originais, portanto não é uma avaliação cega independente.
7. Só então decidir entre desambiguação lexical, contexto, revisão do codebook, mudança de unidade ou combinação. As 300 linhas atuais tornam-se material de diagnóstico/desenvolvimento. Congelar a nova definição antes de avaliar outra amostra aleatória, sem reutilizar as 300 como validação independente; registrar exclusões e eventual mudança do universo-alvo.

## Estado posterior: rascunho contextual aplicado, confirmação pendente

O pacote de 42 itens recebeu os campos enviados pelo pesquisador, identificados como `Andrew`, em `data/m9_review_context.csv`. A data 2026-11-14 é de registro local. O pacote anterior está em `data/m9_review_before_draft`; a proveniência posterior está em `data/m9_review_draft_provenance.json`. Não houve adjudicação humana independente nem alteração da rodada 1. A contagem detalhada é um flip para cima, zero para baixo e 11 itens `block`; nove corresponde somente aos negativos que continuam `0` e têm `block`. A receita consta em `reproduction-steps.md`, e a interpretação em `reasoning.md`, sem recalcular precisão.

A identificação inicial era `ai-draft`; Andrew foi posteriormente identificado pelo pesquisador como único revisor, não independente, sem kappa intercodificador. O hash atual foi reconciliado na proveniência com preservação do anterior no histórico, sem apagar a origem do rascunho. A investigação de blocos agora tem uma definição separada em `m9_v2_definition.md`, ainda draft e sem nova amostra; ela não converte automaticamente os casos vizinhos em positivos nem confirma uma decomposição causal exclusiva dos 22 negativos.

## Limites do commit de transparência

O commit deve preservar scripts, testes, codebook v1, amostras/manifestos, proveniência, saída da análise e esta decisão posterior. Não é aprovação do detector nem pré-registro retroativo. Não alterar limiares para acomodar resultados. O M9 de rastreabilidade continua bloqueado e seu plano completo deve ser registrado antes do 9.4.