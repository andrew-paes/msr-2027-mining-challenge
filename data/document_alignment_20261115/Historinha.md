# A historinha da obra

Imagine que cada projeto de software é uma **reforma de casa**. Antes de começar, alguém escreve o que deseja — a *spec* — e prepara uma **lista de tarefas**, com quadradinhos para marcar: “instalar a torneira do banheiro”, “pintar a sala”, “colocar uma rampa na entrada”. No OpenSpec, essa lista costuma ficar em um documento chamado `tasks.md`.

Alguns itens também mencionam arquivos: “a mudança está em `banheiro/torneira.ts`”. É como deixar um endereço indicando onde procurar o trabalho.

**Esse endereço é a nossa unidade de contagem: a referência, ou *ref*. Não é a tarefa inteira.**

Uma tarefa pode mencionar três arquivos. Nesse caso, contamos três referências, mesmo que exista apenas um quadradinho marcado. E encontrar um arquivo não significa conferir se a torneira funciona: significa apenas verificar se o endereço apontado corresponde a um arquivo presente.

## Primeiro, escolhemos o que era possível conferir

Começamos explorando duas coleções de dados, GitSkills e SpecMine. Para esta pergunta, seguimos com o SpecMine e concentramos a análise de rastreabilidade no OpenSpec.

Por quê? Porque, entre as ferramentas examinadas no corpus, era nele que tínhamos os dados necessários para combinar:

- a declaração de que uma tarefa estava concluída;
- uma referência a código;
- uma versão do projeto usada para conferir a presença daquele código.

Isso não significa que só o OpenSpec permita esse tipo de organização no mundo inteiro. Significa que **era o recorte que os dados disponíveis permitiam estudar dessa maneira**.

## O caderno tem gavetas

No OpenSpec, os documentos ficam organizados conforme a fase declarada da mudança:

- **Change ativa:** a pasta da reforma ainda está na gaveta “em andamento”.
- **Change arquivada:** a pasta foi transferida para o arquivo.
- **Spec viva:** funciona como a planta de referência da casa; não contribuiu com listas de tarefas para esta comparação.

Essas gavetas ajudam a organizar a análise, mas não são uma inspeção da obra. **Estar na gaveta “arquivada” não prova que tudo foi entregue**, assim como estar em “ativa” não prova que nada foi concluído.

## A foto de conferência

Marcar um quadradinho é uma declaração: “considerei isto concluído”.

Para conferir a referência, usamos uma **foto da casa em uma versão específica**. No código, essa foto é o *commit-âncora*.

A pergunta é limitada:

> **O arquivo mencionado estava presente naquela versão do projeto?**

Não perguntamos, nessa etapa, se a funcionalidade estava correta, se havia testes ou se o trabalho poderia estar implementado em outro lugar.

Também nem toda conferência produz uma resposta clara. Há três situações:

- o arquivo foi registrado como **presente**;
- foi registrado como **ausente**;
- o resultado ficou **ambíguo**.

E existe um quarto problema: referências para as quais não havia uma âncora utilizável. É como receber um endereço sem conseguir identificar a foto que deveria ser consultada.

## Contando os endereços ligados aos quadradinhos marcados

Reunimos **332.168 referências associadas a tarefas marcadas como concluídas e com commit-âncora**.

Nesse conjunto:

| Resultado da conferência | Referências |
|---|---:|
| Presentes | 297.822 |
| Ausentes | 34.227 |
| Ambíguas | 119 |
| **Total** | **332.168** |

Assim, **10,3% das referências foram registradas como ausentes na âncora**.

Em linguagem de obra:

> **De cada dez endereços de arquivo associados a tarefas marcadas como concluídas, aproximadamente um não foi encontrado na foto de conferência.**

Não é “uma em cada dez tarefas”. Ainda não fizemos a ligação e a agregação necessárias para contar tarefas distintas dessa forma.

Mantivemos as **119 referências ambíguas no denominador histórico**, deixando isso explícito. Outras **8.746 referências de tarefas concluídas sem âncora** ficaram fora dessa conta — não foram tratadas como presentes nem como ausentes.

## Dividindo pelas gavetas — e aqui mora uma pegadinha

Separamos as referências conforme o local da lista:

| Gaveta | Referências com âncora | Ausentes | Taxa |
|---|---:|---:|---:|
| Change ativa | 51.174 | 9.062 | **17,7%** |
| Change arquivada | 280.869 | 25.159 | **9,0%** |

Há ainda um pequeno grupo residual: **125 referências, das quais seis ausentes**, incluído no total geral.

A pergunta foi feita **dentro de cada gaveta**:

> Entre as referências deste grupo, quantas estavam ausentes?

Na gaveta ativa, foram quase duas em cada dez. Na arquivada, aproximadamente uma em cada onze.

**Esses percentuais não são fatias dos 10,3%.** Cada grupo tem seu próprio denominador. É como comparar a proporção de faltas em duas turmas de tamanhos diferentes.

A taxa nas changes ativas foi quase o dobro da taxa nas arquivadas. Mas isso, sozinho, não explica o motivo. Pode haver diferenças de organização, atualização das listas, resolução de caminhos ou composição dos projetos.

**A foto mostra uma diferença; não revela a causa.**

### Taxa maior não é a mesma coisa que mais casos

Apesar da taxa menor, a gaveta arquivada reúne **73,5% de todas as referências ausentes**.

Como isso é possível? Porque ela contém muito mais referências.

É como comparar uma turma pequena com muitas faltas proporcionalmente e uma turma enorme com uma proporção menor: a turma enorme ainda pode acumular mais faltas no total.

Portanto, as duas afirmações são verdadeiras:

- a **taxa de ausência é maior nas changes ativas**;
- a **maior quantidade de ausências está nas arquivadas**.

Essa é a história contada pela **Figura 1 do paper**.

## “Mas esses endereços parecem endereços de arquivo?”

Antes de investigar o passado da obra, examinamos a aparência dos endereços que não foram encontrados.

Entre as 34.227 referências ausentes:

- **17.799** tinham caminho relativo com extensão, como `banheiro/torneira.ts`;
- **13.326** tinham apenas nome e extensão, como `torneira.ts`.

Juntas, essas categorias representam **aproximadamente 91%**.

Os outros 9% incluíam padrões como `banheiro/*.ts`, caminhos absolutos e nomes sem extensão.

Mas aqui há uma distinção importante:

> **Um endereço com aparência plausível não é um endereço validado.**

`torneira.ts` pode ser ambíguo: pode haver vários arquivos com esse nome. Um caminho pode estar desatualizado ou ter sido interpretado incorretamente. E um endereço fora das categorias selecionadas não é necessariamente inútil.

Portanto, os 91% dizem:

> “A maioria tem formato compatível com referência a arquivo.”

Eles **não dizem**:

> “Provamos que eram arquivos reais e eliminamos qualquer problema de endereço.”

## Virando detetives: os diários que conseguimos recuperar

A foto informa que o endereço não foi encontrado naquela versão. Para investigar o que pode ter acontecido, consultamos o **diário da obra**: o histórico do Git.

Só que esse diário não é uma câmera que viu tudo. Ele registra versões de arquivos, e nossa investigação alcança **o histórico que conseguimos recuperar e os caminhos que o procedimento procurou**.

Não conseguimos observar automaticamente código que nunca foi registrado, versões inacessíveis ou uma implementação equivalente em outro endereço.

Por custo e viabilidade, escolhemos uma amostra de repositórios. Para essa etapa, restringimos o universo a referências ausentes com **caminho relativo e extensão** — não incluímos os nomes isolados como `torneira.ts`.

## Como escolhemos as obras

Organizamos os repositórios pela quantidade de estrelas, uma medida de **popularidade**, e pela linguagem de programação.

Popularidade não é sinônimo de qualidade, maturidade ou seriedade. Uma obra pouco conhecida pode ser excelente; uma famosa pode ter problemas.

A seleção ficou assim:

| Popularidade | Repositórios no quadro de seleção | Selecionados |
|---|---:|---:|
| 0–9 estrelas | 2.332 | 50 |
| 10–99 estrelas | 147 | 45 |
| 100+ estrelas | 57 | 57 |
| **Total** | **2.536** | **152** |

Dentro das faixas, a seleção também considerou a linguagem de programação.

Os resultados contêm referências de **137 dos 152 repositórios selecionados**. Os outros 15 ficaram sem resultados após as falhas de clonagem relatadas.

Não podemos concluir, só com essa informação, que todos foram apagados ou ficaram privados. **Os motivos específicos precisam dos registros das falhas.**

E atenção: embora todos os 57 repositórios da faixa 100+ tenham sido selecionados, nem todos produziram resultados. Portanto, **a observação final dessa faixa não é um censo completo**.

## O robô embaralhador e a página 42

Para sortear, o computador usou uma receita de números pseudoaleatórios com um número inicial, chamado *semente*: **42**.

Imagine um robô embaralhador. Se receber as mesmas cartas, na mesma ordem, com a mesma receita e a mesma semente, ele repete a seleção.

Isso ajuda outra pessoa a conferir o procedimento, mas não é uma garantia mágica:

- **As chances não eram iguais entre todos os grupos.** Projetos populares tiveram uma fração de seleção maior. Dentro de cada combinação de faixa e linguagem, o sorteio selecionava a quantidade alocada.
- **A semente não impede toda escolha enviesada.** Também é preciso documentar como os grupos foram construídos, quais projetos eram elegíveis e se houve mudanças após observar resultados.
- **Reproduzir exige mais que lembrar o número 42.** A ordem das linhas e a implementação do sorteio também importam.

No código atual, a construção do quadro de seleção usa uma consulta sem ordenação explícita. Reconstruí-lo do zero pode produzir outra ordem.

Por isso, guardamos **o quadro e a seleção efetivamente usados**, em `classification_frame.csv` e `classification_sample.csv`. É como guardar o baralho e a lista das cartas que saíram, não apenas a instrução “embaralhe começando na página 42”.

## O que o detetive escreveu nas etiquetas

Nas 137 obras com resultados, o procedimento classificou **1.298 referências ausentes**.

Ele distribuiu essas referências em etiquetas:

| Etiqueta | Referências | Percentual | Leitura cuidadosa |
|---|---:|---:|---|
| `never` | 707 | **54,5%** | Não foi detectada adição daquele caminho no histórico recuperado |
| `deleted_before_anchor` | 383 | **29,5%** | O procedimento encontrou histórico compatível com remoção anterior à âncora |
| `created_later` | 120 | **9,2%** | A regra temporal classificou o caminho como criado depois |
| `renamed` | 53 | **4,1%** | Foi detectado sinal de renomeação no histórico pesquisado |
| `other` | 35 | **2,7%** | O caso não foi resolvido pelas demais regras |

**São etiquetas do procedimento, não veredictos sobre a obra.**

A etiqueta `never`, por exemplo, não autoriza dizer “a torneira nunca foi instalada”. Ela diz:

> “Nesta busca, não encontramos uma adição registrada para este endereço.”

A funcionalidade pode ter sido construída em outro lugar. O histórico pode estar incompleto. E há limitações do próprio programa: ele ainda não separa adequadamente falhas de comandos Git de respostas vazias, e algumas decisões usam datas sem comprovar a relação entre versões.

Da mesma forma, encontrar uma renomeação no diário não prova, sozinho, que o arquivo correto estava presente na foto da âncora.

**O procedimento foi executado; sua classificação ainda não é uma verdade conferida caso a caso por avaliação independente.**

### E os famosos 84%?

Somando `never` e `deleted_before_anchor`, chegamos a **84,0% das referências classificadas**.

Essa conta está correta. A interpretação precisa permanecer limitada:

> **84% receberam uma dessas duas etiquetas.**

Não significa “84% nunca foram implementadas”. Uma das etiquetas procura justamente identificar arquivos que tiveram histórico anterior.

Também não significa que resolvemos todas as causas da ausência. O grupo `created_later` corresponde a 9,2% segundo as regras utilizadas, mas isso não prova que todos os demais casos sejam falta de implementação.

## A composição muda com a popularidade

Na faixa de **0–9 estrelas**, o procedimento atribuiu:

- **46,2%** a `deleted_before_anchor`;
- **40,9%** a `never`.

Nas faixas seguintes, a participação de `never` foi maior:

- **56,4%** em 10–99 estrelas;
- **58,8%** em 100+ estrelas.

Essa mudança de composição é o que aparece na **Figura 2 do paper**.

É tentador contar uma história pronta: “obras pequenas vivem mudando; obras famosas deixam de construir o prometido”. Mas os dados não demonstram essa explicação.

O que podemos dizer é:

> **Na amostra observada, a distribuição das etiquetas varia entre as faixas de popularidade. Ainda precisamos investigar por quê.**

### Por que isso não representa automaticamente todas as obras?

Porque selecionamos frações muito diferentes dos grupos, houve repositórios sem resultados e cada repositório contribuiu com quantidades diferentes de referências.

Os percentuais apresentados são **não ponderados**: descrevem as referências que conseguimos classificar.

Para estimar a distribuição na população elegível, seria necessário reconstruir as chances de seleção por **faixa de estrelas e linguagem**, considerar as falhas de obtenção e definir os pesos apropriados.

Além disso, essa etapa não cobre as referências com nomes isolados. **A amostra do diário tem alcance menor que o censo da foto.**

## A rampa de acesso: uma pista, não uma resposta

Também investigamos referências a acessibilidade: navegação por teclado, leitores de tela, contraste e outros aspectos.

Primeiro, um detector procurou palavras e expressões relacionadas ao tema. Em várias ferramentas, encontrou **97.883 linhas candidatas**, em **10.717 repositórios**.

Dessas linhas, **27,1%** tinham um sinal lexical que chamamos de `verifiable`, como certas palavras de obrigação ou critérios numéricos.

Isso não significa que confirmamos manualmente todos esses pedidos, nem que os demais eram impossíveis de verificar. **São resultados de um detector e de uma regra operacional.**

### O detector também precisou passar por uma vistoria

Na rodada de validação em linhas OpenSpec, sua precisão ponderada foi de **54%**, com incerteza ampla. Pela regra estabelecida para essa avaliação, a decisão foi **repensar**.

Em termos da reforma:

> O ajudante que procurava pedidos de rampa ainda confundia pedidos legítimos com outras menções. Não seria prudente usar suas marcações como se fossem uma inspeção aprovada.

Essa avaliação foi feita em **linhas**, não validou a classificação de tarefas nem de repositórios inteiros.

### O que a comparação exploratória mostrou?

Entre as referências já ausentes e classificadas na amostra M8:

- nos repositórios **com detecção de acessibilidade**, **60,4%** receberam a etiqueta `never`;
- nos repositórios **sem detecção**, foram **41,5%**.

Essas proporções foram calculadas sobre **891 referências** no primeiro grupo e **407** no segundo. Não são percentuais de tarefas de acessibilidade nem médias das obras.

Mas não estávamos comparando “tarefas de rampa” com “outras tarefas”.

Estávamos comparando referências de **obras que tinham alguma detecção de acessibilidade** com referências das demais obras. Um pedido de rampa em uma parte da casa não transforma todos os trabalhos daquela casa em trabalhos de acessibilidade.

Além disso, o resultado era `never` **entre referências já ausentes**, e não a probabilidade de uma tarefa ter algum arquivo ausente.

São perguntas diferentes.

### E o p = 0,169?

O teste histórico comparou a distribuição das taxas por repositório, não diretamente aqueles dois percentuais agregados. Produziu **p = 0,169**, sem correção pelo desenho amostral.

Foram **56 repositórios com detecção** e **81 sem**. A mediana da taxa por repositório foi 70,7% e 50,0%, respectivamente: outra forma de resumir os dados, diferente dos percentuais agregados por referência.

Esse número **não é a probabilidade de a diferença ser “só sorte”**, nem prova que os grupos sejam iguais. Pelo critério convencional de 5%, o teste não forneceu evidência suficiente para rejeitar sua hipótese nula.

Mais importante: **ele não responde à nova pergunta sobre tarefas de acessibilidade**, e nenhum teste estatístico conserta uma exposição ainda não validada.

A rampa permanece uma **motivação para investigar**, não uma conclusão demonstrada.

## O próximo capítulo: contar tarefas, não endereços

Para responder à pergunta de acessibilidade no nível certo, ainda precisamos ligar cada pedido ao item da lista e cada item aos arquivos que menciona.

A regra já está definida:

- uma **tarefa de acessibilidade** precisa ser classificada e vinculada com um procedimento validado;
- uma tarefa tem desfecho positivo quando possui **ao menos uma referência elegível confirmadamente ausente na âncora**;
- se não conseguimos descobrir se ela é de acessibilidade, isso é **desconhecido**, não “não acessibilidade”;
- tarefas da mesma obra não devem ser tratadas como se viessem de obras totalmente independentes.

É como descobrir quais quadradinhos realmente tratam da rampa, juntar os endereços de cada quadradinho e só então comparar os grupos.

**Essa etapa ainda não foi executada.**

## As duas ilustrações que acompanham o paper

- **Figura 1 — `chart_paper_gap.png`:** a conferência das fotos, contando referências no total e nas gavetas ativa e arquivada. É o resultado principal do censo.
- **Figura 2 — `chart_by_bucket.png`:** as etiquetas atribuídas às referências dos diários recuperados, separadas por popularidade. É um retrato preliminar e não ponderado da amostra, não prova do que foi ou não construído.

As imagens ficam em `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\data`. A acessibilidade fica no texto como pergunta aberta, sem uma terceira figura. Os gráficos antigos continuam disponíveis no projeto, mas não entram na seleção do short.

## A moral da história

> **Marcar uma tarefa como concluída não garante que todos os arquivos mencionados nela estejam presentes na versão usada para conferência.**

No corpus analisado, aproximadamente **uma em cada dez referências associadas a tarefas concluídas foi registrada como ausente na âncora**. A taxa foi maior nas changes ativas, embora as arquivadas reunissem a maior quantidade de casos.

A consulta aos diários acrescentou uma descrição preliminar: **as categorias atribuídas pelo procedimento variaram com a popularidade dos repositórios**. Mas essas etiquetas ainda não provam as causas da ausência nem se a funcionalidade foi implementada.

E a acessibilidade deixou uma pergunta aberta:

> **Tarefas de acessibilidade têm maior probabilidade de apresentar pelo menos uma referência ausente?**

**Ainda não sabemos.** Já sabemos, porém, o que falta conferir para responder sem confundir endereço com tarefa, etiqueta com prova ou pista com conclusão.