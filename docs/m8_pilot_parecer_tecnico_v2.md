# Parecer técnico de reconciliação — P06 e P07

- **Versão do parecer:** 2.
- **Rodada de referência:** 15/11/2026.
- **Material de referência informado:** primeira versão, primeira numeração (P01–P07).
- **Identificação das evidências:** IDs do pacote v2, correspondentes aos comandos e resultados do snapshot inicial conforme o registro de reconciliação. Essa correspondência não altera as citações dos formulários individuais originais.
- **Escopo:** divergências na aplicação do codebook e critérios de classificação.
- **Situação deste parecer:** proposta técnica finalizada; a aprovação posterior está registrada separadamente em `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\docs\m8_pilot_adjudicacao.md`.

Este arquivo preserva o conteúdo técnico do parecer v2 fornecido pelo responsável pelo estudo. As pendências de proveniência que acompanhavam a proposta foram resolvidas por confirmações posteriores, documentadas no registro de adjudicação; não se presume que a proposta já tivesse sido aprovada quando redigida.

## P06 — packages/shared/src/resolve-jiti.ts

Julgamentos individuais preservados: Andrew — `deleted_before_anchor`; Letícia — `nao_determinavel`.

O histórico reúne renomeação de entrada e exclusão posterior. A renomeação, isoladamente, não explica a ausência do caminho na árvore da âncora. A exclusão posterior, com ancestralidade verificada, fornece a explicação mais direta, desde que não existam recriações ou trajetórias conflitantes relevantes não resolvidas.

**Categoria proposta:** `deleted_before_anchor`.

**Ajuste proposto ao codebook:** uma renomeação de entrada não determina, por si só, a categoria `renamed`. Quando a trajetória recuperada demonstra uma exclusão posterior que explica a ausência do caminho na âncora, sem conflito relevante não resolvido, classificar como `deleted_before_anchor`.

**Evidências:** pacote v2 — E014, E016 e E018 (trajetória e ancestralidade).

## P07 — src/lib/integrations/openclaw-legacy.js

Julgamentos individuais preservados: Andrew — `nao_determinavel`; Letícia — `nao_determinavel`.

A exclusão ocorre no próprio commit-âncora. A incerteza identificada diz respeito ao limite temporal da regra, não à ocorrência do evento. Como a árvore do commit-âncora já incorpora a exclusão, propõe-se incluir a própria âncora na abrangência operacional da categoria, sem criar outra etiqueta.

**Categoria proposta:** `deleted_before_anchor`, condicionada à adoção do ajuste abaixo.

**Ajuste proposto ao codebook:** `deleted_before_anchor` abrange remoção ocorrida em ancestral da âncora ou no próprio commit-âncora, compatível com a ausência na árvore observada. Descrição operacional: **removido até a âncora, inclusive**.

**Evidências:** pacote v2 — E014, E016 e E017 (exclusão na âncora e comparação do commit consigo mesmo).

## Distinção metodológica e preservação

P06 e P07 expõem questões de interpretação ou redação da regra histórica. P03 apresenta indisponibilidade da evidência da âncora. Essas situações devem ser discriminadas nas justificativas, sem ampliar o conjunto de categorias históricas.

Os formulários individuais e suas citações originais permanecem inalterados. Este parecer não substitui os julgamentos originais nem constitui validação do procedimento automático.