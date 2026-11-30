# AUDITORIA PENTE FINO — 2026-11-30

Varredura de coerência do corpo de regras do `rmnatal/arquipelago`, rodada na segunda de manhã **antes da
Bússola**, do estado real do `main` (`2e26b2d`, 27/11/2026 16h26 de Brasília — 19h26Z).

**Clone COMPLETO, não raso** (`.git/shallow` não existe; medido antes de contar, pela régua da **1.1**). Contei
sobre os **1.724** commits do `main`. A janela desde a auditoria anterior (23/11, `a56ca24`) tem **91 commits**.

**ESTE RELATÓRIO FOI ENTREGUE PELAS MÃOS, E A CAUSA FICA REGISTRADA:** o `git push origin HEAD:main` desta
auditoria foi recusado pelo proxy de git com *"rmnatal/arquipelago is not in this session's authorized repository
set"* (HTTP 403) — o repositório não estava no conjunto autorizado da sessão agendada do Pente Fino, e a própria
mensagem do proxy manda não repetir a tentativa. **Isto é configuração da rotina, não defeito do repositório**, e
é gesto do Raphael: a rotina do Pente Fino precisa de `rmnatal/arquipelago` no conjunto autorizado dela.

---

## O QUE FOI LIDO, E COMO

**Lidos inteiros, linha por linha (6):** `ARQUIPELAGO.md` (1.877 linhas na leitura, seções 0 a 34) ·
`bussola/BUSSOLA.md` (412) · `bussola/despacho-viagem.md` (67) · `foco.md` (11) · `README.md` (37) ·
`AUDITORIA-PENTE-FINO-2026-11-23.md` (323).

**Lidos em parte, nos trechos nomeados (11):** `dados/PAINEL.md` (cabeçalho, tabela de ilhas e os blocos de
prosa) · `dados/despachos.md` (os 14 títulos de item de `## ABERTOS`) · `ilhas/rodametria/ESTADO.md` (cabeçalho
inteiro) e `REGISTRO.md` (os 30 títulos de entrada mais as duas entradas de 26/11 19h16Z e 26/11 16h19Z) ·
`ilhas/clubedomosaico/ESTADO.md` (cabeçalho) e `PROMPT.md` (os 12 títulos de despacho) ·
`ilhas/robometria/ESTADO.md` (cabeçalho) · `ilhas/ohmetria/ESTADO.md` (cabeçalho) e
`dados/esquema-banco.json` · `ilhas/jornadafly/dados/experiencias.json` · `bussola/dossies/rodametria/VOZ.md`
(o ponteiro de 23/11).

**Medidos por régua ou varredura, sem leitura integral:** os **7** `ilhas/*/ESTADO.md` pela régua de presença da
**§2** mais os dois campos da **21.6**, antes e depois das minhas edições · os **97** `ilhas/*/dados/*.json` por
`json.load` e pela varredura do piso da **25.2** e do par da **25.4-b**, registro por registro, com `publicar`,
`gerado_por` e `status` lidos · as referências de subseção do contrato, conferidas contra os **203** cabeçalhos e
regras declarados (**106** citações distintas em prosa) · os **91** caminhos de arquivo citados no
`ARQUIPELAGO.md` (78 qualificados, 13 genéricos), e os **25** qualificados do próprio repositório conferidos um a
um contra o disco · os **785** arquivos versionados por varredura de segredo (token, chave, e-mail pessoal) · os
**15** arquivos de `bussola/dossies/` por `diff` contra a cópia viva da ilha · os **26** arquivos de lei de ilha
(`PROMPT.md`/`ESTADO.md`/`VOZ.md`/`DESIGN.md`) e os **34** snippets por varredura de token, mandato e endereço ·
os **4** `manifest.json` · e os 91 commits da janela por `git log --name-only`.

**Não verificado, e dito como tal:** os `PROMPT.md` da **aquametria, clubedomosaico, robometria e rodametria**
não foram lidos inteiros — foram varridos por régua. Os `REGISTRO.md` e o `MAOS-LOG.md` não entram nesta
varredura por desenho: são append-only e histórico (li só os títulos do da rodametria, que é onde a série da
**34.1** mora, e duas entradas inteiras). **Nada foi medido no ar:** esta passada não abriu página de ilha
nenhuma, e por isso toda afirmação abaixo sobre o que uma página serve é citação do que a ilha mediu, nunca
medição minha.

---

## GRAVE — decisão tomada com base errada (0)

**Nenhum.** E os dois lugares onde eu esperava achar um foram medidos e o descarte está escrito:

- **O achado 1 (a contagem errada dentro da `34`) NÃO contaminou a decisão que a seção tomou.** A **34.2**
  dispara *"da terceira em diante"*, e a série de verdade era **três** — o gatilho estava cumprido, a escalada
  era devida e a seção nasceu legítima. Medido também o que ela proíbe: as **cinco** execuções seguintes da ilha
  (26/11 19h16Z e as quatro de 27/11) fecharam **sem escrever regra nenhuma**, o que os próprios títulos do
  `REGISTRO.md` declaram uma a uma. A 34 está sendo obedecida.
- **O achado 3 (a coluna vencida do painel) não mudou escolha de ronda.** A régua de dívida da **§12** manda
  rondar *"a ilha de `ultima_ronda` mais antiga"*, e com os valores do painel a aquametria apareceria como
  única mais antiga. Só que a **1.2** suspende a régua de dívida enquanto `foco.md` nomear uma ilha, a ronda
  técnica roda em **toda** ilha no ar pela decisão de 28/09, e a ronda de 27/11 foi para a **clubedomosaico** —
  que é justamente a que o painel lista com o `ultima_ronda` mais **novo**. Ela não escolheu pela coluna errada.
- **A régua de dinheiro da Bússola continua longe da Amazon.** Revarrido no `ARQUIPELAGO.md` e na `BUSSOLA.md`:
  a âncora do **M** na seção 3 segue dizendo, com todas as letras, *"A Amazon NÃO é âncora de nada"*, e a §7
  segue com a proibição em todas as ilhas. O defeito que criou este auditor segue fechado nas duas pontas.
- **O corpo da lei da Bússola não mudou desde 23/11**: `git log` da janela não traz um commit em `BUSSOLA.md`
  nem em `fila.md`. A ordem "Pente Fino antes da Bússola" está sendo cumprida, e a régua que ela vai ler hoje é
  a de 27/10 com os ponteiros de 16/11 em cima.

---

## MÉDIO — regra inconsistente, sem decisão contaminada (4)

### 1. `ARQUIPELAGO.md` §34 — a seção escrita nesta janela diz **"sexta vez seguida"**, a régua da própria 34.1 conta **três**, e quem corrigiu a conta foi a ilha três horas depois — **CORRIGIDO (ponteiro)**

**O trecho.** §34, parágrafo de abertura (escrito em 26/11/2026 às 16h25Z): *"Em 26/11/2026 às 16h2xZ a Fundação
reservou a ilha em **foco total** (rodametria, desde 27/10) pela **sexta** vez seguida sem ter um byte de tela
para entregar. Contado no `REGISTRO.md` dela, as cinco anteriores estão nomeadas — 18/11 19h17Z, 24/11 10h17Z,
24/11 13h16Z, 26/11 10h16Z e 26/11 13h16Z."*

**A contradição, e ela é com a régua escrita quatro parágrafos abaixo.** A **34.1** diz como se conta:
*"lê-se do mais novo para o mais velho e conta-se a execução que fechou **sem nada que um visitante veja**"*, e
*"mesma causa"* exige que o bloqueio continue nomeado na entrada seguinte **sem gesto novo no meio**. Aplicada ao
`REGISTRO.md` da rodametria, a leitura **para na primeira que entregou**, e ela está dentro da lista: entre
24/11 13h16Z e 26/11 10h16Z existem **quatro** execuções de 25/11, e pelo menos duas entregaram no ar —
**25/11 19h16Z** (*"A BARRA FIXA DO TELEFONE NEGAVA O BLOCO DE COMPRA NAS DUAS PÁGINAS QUE GANHARAM O PISO NA
VÉSPERA"*) e **25/11 16h16Z** (*"A FERRAMENTA PRINCIPAL DA ILHA SERVIA O RESULTADO NAS QUATRO CATEGORIAS COM
ZERO LINK DE LOJA"*). **Logo 18/11 19h17Z e as duas de 24/11 não estão na série de 26/11, e a série era três.**

**A evidência de que isto não é leitura minha: a ilha escreveu a conta certa três horas depois.** A entrada de
**26/11 19h16Z** do `REGISTRO.md` abre com *"O QUE ELA ENTREGA É A CONTA CORRIGIDA"* e afirma, em maiúsculas:
*"ESTA É A QUARTA EXECUÇÃO SEGUIDA SEM UM BYTE DE TELA, **TODAS AS QUATRO DE HOJE**"*. As quatro entradas
seguintes contam **cinco, seis, sete e oito** seguidas, e a aritmética só fecha a partir de **26/11 10h16Z** como
a primeira — 27/11 19h16Z é a oitava contando dali, e seria a décima contando de 18/11. **A série do
`REGISTRO.md` e a da §34 divergem desde a noite do dia em que a §34 nasceu.**

**Por que MÉDIO e não GRAVE, e eu medi antes de graduar:** o gatilho da 34.2 é *"da terceira em diante"* e a
série era três — a escalada era devida, o despacho ALTA único da 34.5 está aberto em `dados/despachos.md`, e a
decisão não dependeu do número ter seis. O que estava errado era o **tamanho** da série e a lista de datas que a
sustentava. É o MÉDIO mais caro da semana porque mora no **contrato**, que é o que as quatro ilhas leem, e porque
a seção contradiz a própria régua de contagem quatro parágrafos abaixo.

**Conferido de passagem, e está são:** as cinco idades de gesto da §34 (29, 27, 22, 15 dias e os 76 da *Pauta
das ilhas*) fecham todas contra as datas que ela mesma cita (28/10, 30/10, 04/11, 11/11), e os 76 dias batem com
os 74 que `dados/despachos.md` mediu em 24/11. **A aritmética dessa metade está certa; o que não estava era a
contagem da série.**

**O que fiz.** Ponteiro datado logo abaixo do parágrafo, com a régua da 34.1 aplicada, as duas entradas de 25/11
nomeadas, a citação literal da conta corrigida pela ilha, e a frase que diz o que isto **não** muda (o gatilho
estava cumprido). **Não apaguei nem reescrevi uma palavra do parágrafo original:** ele é a medição que pagou a
seção, e a **28.4** manda guardar a causa — apagá-lo deixaria a 34 como proibição sem o acontecimento que a
justifica.

### 2. `foco.md` — o arquivo que TODO papel lê primeiro afirma, no presente, que a ilha em foco **não está no ar**, e manda executar uma fila que não existe mais — **CORRIGIDO (ponteiro)**

**O trecho.** `foco.md:7`, a linha `atencao_ao_entrar`, escrita em **27/10/2026**: *"a rodametria **NÃO ESTÁ NO
AR ainda**. Os blocos 1 (levantamento de buscas), 2 (especificação F1/F2/F3…) e 3 (modelo do banco) NÃO dependem
de site e **são a fila imediata** (…) Os passos **4b a 9** da seção 11 (Search Console, WordPress, SSL, plugins,
Rodametria Sync, conta de serviço) são feitos pela conversa do Raphael no navegador dele, **assim que o DNS
delegar**."*

**A contradição.** A ilha está no ar há cinco semanas, e isso está medido em quatro lugares do repositório:
`ilhas/rodametria/ESTADO.md` traz `estado: viva` com o comentário do próprio campo datando a virada em
**29/10/2026 às 12h1xZ** (*"a ilha SERVE PAGINA"*); `urls_publicadas: 11`; `manifest.json` na revisão **147**; e
a **20.14** do contrato registra, em 23/11, *"as 11 URLs em 200 na leitura crua"* daquela ilha. Os passos 4b a 9
estão feitos — o Sync existe (`versao_sync 1.1.5`), e o que sobra deles são os **campos de configuração** que a
§34 nomeia como gesto do Raphael. E a fila imediata não é mais a dos blocos 1 a 3: as oito últimas execuções
fecharam com a fila de construção **vazia e reconferida no dado**.

**Por que é operacional e não cosmético.** A **1.2** item 1 manda *"leia `foco.md` ANTES de listar as ilhas"*, e
a 1.2 está na linha *"Sempre, para todo papel"* do mapa de leitura — **este arquivo é a primeira coisa que toda
execução de todo papel lê**, e ele descreve uma ilha sem site. É a mesma classe do achado de 28/09/2026, quando
cinco de cinco `PROMPT.md` contradiziam o `foco.md`, agora **dentro** do próprio `foco.md`.

**Por que não achou decisão contaminada:** a **34.2** item 2 obriga a releitura da fila *"contra o dado, nunca
herdada do cabeçalho"*, e as entradas do `REGISTRO.md` mostram que foi isso que as execuções fizeram — a de
26/11 19h16Z relê as 11 consultas de `dados/consultas-de-produto.json` uma por uma e confere três URLs no
sitemap servido. **O mecanismo que pega esta linha existe e rodou.**

**O que fiz.** Linha `correcao_pente_fino` **antes** da `atencao_ao_entrar`, para quem lê em ordem bater nela
primeiro, com as quatro medições de hoje, as três consequências (a fila, os passos 4b a 9, e o que trava a ilha
hoje) e a lista do que **continua valendo** naquela linha: a última oração, o foco total e absoluto, e a
exceção da 1.2 só para despacho ALTA. **Não toquei nas linhas `ilha:`, `desde:` nem `decidido_por:`** — são
decisão escrita dele — e não apaguei o texto original, pela 28.4.

### 3. `dados/PAINEL.md` — a coluna `ultima_ronda` do painel de 27/11 traz valor vencido para **TRÊS** das quatro ilhas, e o painel declara conformidade com a 23.4 no próprio cabeçalho — **NÃO CORRIGIDO, a 23.1 proíbe (vai para a próxima ronda). É a REINCIDÊNCIA do achado 5 de 23/11**

**O trecho.** A tabela de ilhas do painel escrito em 27/11/2026 às 14h5xZ: aquametria `2026-11-18T20:01Z`,
robometria `2026-11-20T14:54Z`, rodametria `2026-11-25T15:40Z`.

**A contradição, medida na árvore do PRÓPRIO commit do painel (`f9e4af2`)** — não na de hoje, para a medição não
ser sobre um arquivo que mudou depois:

| ilha | o painel escreveu | o cabeçalho dizia no mesmo commit | atraso |
|---|---|---|---|
| aquametria | `2026-11-18T20:01Z` | **`2026-11-25T20:15Z`** | 7 dias |
| robometria | `2026-11-20T14:54Z` | **`2026-11-25T20:15Z`** | 5 dias |
| rodametria | `2026-11-25T15:40Z` | **`2026-11-25T20:15Z`** | 4h35 |

Os três valores certos entraram pela leitura semanal de 25/11, commit `af5ff0d` de **25/11 às 20h22Z** — **dois
dias antes** do painel. E o caso da rodametria é o mais nítido: o comentário do próprio campo dela diz que
`2026-11-25T20:15Z` *"SUBSTITUI o valor anterior `2026-11-25T15:40Z`, que era da RONDA DIÁRIA TÉCNICA do mesmo
dia"* — **o painel escreveu exatamente o valor que o cabeçalho declara substituído.**

**A 23.4 é literal** — *"todo número do painel sai de arquivo do repositório ou de medição da própria ronda (…)
nunca repete o número velho com cara de novo"* — e o cabeçalho deste painel **declara** essa conformidade na
primeira linha: *"Pela 23.4, todo número aqui sai de arquivo do repositório ou de medição desta ronda; o que não
foi medido hoje diz `não medido hoje`"*. É a classe 6 desta auditoria: **número que ninguém mediu apresentado
como medição**, com a régua citada ao lado.

**E há um segundo número errado no mesmo arquivo, na mesma seção.** O painel escreve: *"a `ohmetria` segue sem
`ultima_ronda` e sem `bloqueada_por` no cabeçalho, e a **`robometria` sem os dois**"*. Medido hoje com a régua de
presença da §2 nos sete cabeçalhos: a **robometria tem os dois**, desde o commit `e22b409` de **26/10/2026** —
cujo título é literalmente *"ultima_ronda + bloqueada_por"*. **A ohmetria é a única das sete incompleta** (ver o
achado 5 e o herdado 48).

**Por que isto é mais grave que na semana passada, sem ser GRAVE:** em 23/11 eram **duas** ilhas e uma coluna; são
**três** ilhas, a mesma coluna e mais uma afirmação de cabeçalho. Pela **19.4(b)** — *"defeito que volta não é
defeito, é sintoma de causa que ninguém enxerga"* — a segunda ocorrência deixa de ser conserto de linha. A causa
tem nome e está no achado do PADRÃO abaixo: **aquela coluna é digitada, e a §8 proíbe número de tela digitado.**

**Por que não corrigi.** A **23.1** é categórica: *"A Sentinela, ao fim de toda ronda diária (…) **Ninguém mais
escreve nesse arquivo.** A Fundação não escreve, o boletim não escreve."* Eu também não. Fica registrado para a
próxima ronda, com os três valores certos na tabela acima, prontos para copiar.

### 4. `ilhas/clubedomosaico/ESTADO.md` — a ilha está **fora da fábrica** desde 19/11 por decisão dele e o cabeçalho diz `bloqueada_por: null`, que é o campo que a §1 lê para descartar ilha — **PRECISA DO RAPHAEL**

**O trecho.** `bloqueada_por: null` e `estado: nascendo` no cabeçalho, contra o que a ronda de 27/11 mediu e
escreveu no `PROMPT.md` dela e no painel: o log que o `/status` daquela ilha serve traz
*"2026-11-19 14:01 SYNC DESLIGADO em 19/11/2026 por decisão do Raphael: ilha fora da fábrica, nada mais é
aplicado do repositório"*.

**A contradição.** A **§2** é explícita sobre o que o campo é: *"`bloqueada_por` só existe para dependência
**humana ou externa** (domínio não propagou, senha que só o Raphael tem)"* — e um Sync desligado por decisão
dele é exatamente isso: **nenhum commit chega ao site**. E o campo não é decorativo: o **passo 3 da §1** manda
*"descarte as ilhas com `bloqueada_por` preenchido"*. Com ele em `null`, a ilha segue elegível para a Fundação
reservar e construir o que não pode chegar ao ar. Medido no `PROMPT.md` dela: **três despachos da Sentinela
abertos** (11/11, 18/11, 25/11) pedindo trabalho que o Sync desligado não entrega.

**O que NÃO é defeito, e eu fui conferir antes de escrever:** a decisão **já está** no repositório hoje — a
ronda de 27/11 a gravou no comentário do `ultima_ronda` do `ESTADO.md`, no `PROMPT.md`, em
`ilhas/clubedomosaico/dados/consertos.md`, em `dados/despachos.md` e no painel. A frase do painel de que ela
*"não está escrita em lugar nenhum do repositório"* era verdadeira quando foi medida e a **mesma ronda a
fechou**. O que sobra é o **campo do cabeçalho**, que é o que a §1 lê — a §4 ao pé da letra, com o cabeçalho
como resumo e a prosa como fato.

**Por que não corrigi, e são três razões independentes.** (a) A **§3** manda *"toque apenas na pasta da ilha que
você reservou"*, e eu não reservei nenhuma. (b) Preencher o campo **muda a ordem da fila** da §1, e a minha
regra manda registrar em vez de consertar o que mexe nela. (c) **As duas leituras são defensáveis:** a §2 oferece
`bloqueada_por` *e* `estado: pausada` para isto, e qual dos dois descreve "fora da fábrica por decisão do
Raphael" é escolha de política dele, não de uma execução. **A pergunta, com número:** a ilha tem 105 URLs em 200
e 102 indexadas; ela fica `pausada`, fica `bloqueada_por: "Sync desligado em 19/11 por decisão do Raphael"`, ou
o Sync volta?

---

## MÉDIO — PRECISA DO RAPHAEL, novos (1)

O achado **4** acima. Entra na lista de herdados da próxima auditoria se continuar aberto.

E uma segunda coisa que precisa dele e não é achado de coerência, e sim de configuração desta rotina: **o
`rmnatal/arquipelago` não está no conjunto de repositórios autorizados da sessão agendada do Pente Fino**, então
o `git push` desta auditoria foi recusado com 403 e ela chegou ao `main` pelas MÃOS. Mesma classe do campo de
configuração da §34: a fábrica mediu, escreveu, e a entrega ficou atrás de um gesto.

---

## BAIXO (1)

### 5. `ARQUIPELAGO.md` §2 — a nota de 26/10 segue pedindo à `robometria` dois campos que ela ganhou no mesmo dia, e conta "duas das cinco ilhas" quando é uma das seis — **CORRIGIDO (ponteiro)**

A nota fecha mandando *"quem reservar a `robometria` ou a `ohmetria` acrescenta os dois campos no mesmo commit"*.
Medido hoje: **7 de 7 cabeçalhos parseiam** e a **ohmetria é a única incompleta**, nos dois campos. A robometria
os tem desde `e22b409`, de **26/10/2026** — horas depois da nota, e pela **Sentinela**, que não precisa reservar
ilha para escrever `ultima_ronda` (12.2 item 3). Quem lesse a frase iria acrescentar dois campos que já estão lá.
Os dois contadores da mesma frase também envelheceram: *"duas"* é **uma**, e *"cinco ilhas"* são **seis** desde
27/10. Ponteiro datado com a medição e com o commit que pagou a metade; o texto original fica, pela 28.4, porque
é o registro da medição que criou a régua de presença.

---

## HERDADOS QUE CONTINUAM ABERTOS — PRECISA DO RAPHAEL (16 de 16)

Sem reabrir a discussão. **Nenhum saiu da lista esta semana e nenhum entrou** — o achado 4 acima entra na
próxima se continuar aberto.

| # | o que é | herdado de | semanas | medido hoje |
|---|---|---|---|---|
| 51 | **o desfecho da `ohmetria`** — a Bússola fechou o nicho em 22/10 e a 1.2-b.4 pede um critério pré-registrado com três desfechos que esta ilha nunca recebeu | 16/11 | **2** | sem mudança: `estado: nascendo`, `prioridade: 1`, `ultima_execucao: 2026-09-15T11:17Z` — segue a mais antiga do arquipélago, **76 dias**. No dia em que `foco.md` disser `nenhuma`, o passo 4 da §1 aponta para cá primeiro |
| 52 | **a regra de processo da 3.x proposta em 16/11** — "regra nova fecha a velha no mesmo commit, e fechar é deixar ponteiro onde a velha é EXECUTADA" | 16/11 | **2** | **não inserida**, como manda a regra de regra nova de política. E o achado 1 desta semana é o caso dela: a 34 não fechou a contagem que a ilha corrigiu |
| 7 | a 0.8 fecha o portão 4 para nicho de SERVIÇO e a seção 2 e a seção 3 da mesma lei o mantêm aberto | 16/11 | **2** | sem mudança — `BUSSOLA.md` não teve um commit na janela. `bussola/despacho-viagem.md`, lido inteiro hoje, segue reforçando a tensão: a exigência 1 dele diz *"a prova de cobertura usa a regra nova (programa acessível com link rastreável), **não Shopee/ML**"* |
| 8 | a 0.6 diz que a SERP vista pela rotina no Chrome dele satisfaz a 30.8; a 30.8 exige olhos | 16/11 | **2** | sem mudança. **E a janela trouxe um fato que pesa nele:** a Bússola caçadora rodou em 26/11 (`3552691`) e gravou **20 linhas** em `bussola/cacados.md`, **dez com veredito de SERP classificado a olho** — o instrumento está rodando, em outros nichos |
| 36 | `jornadafly/VOZ.md` manda um lockup e uma cor que o `DESIGN.md` declarou descartados, e a §22.2 dá o desempate ao arquivo velho | 12/10 | **7** | sem mudança nos dois arquivos |
| 37 | o `alicate` da clubedomosaico tem três endereços escritos para a mesma camada, e um está no ar | 21/09 | **10** | os três seguem, e a contagem **cresceu**: `alicate-para-mosaico` em **17** arquivos (eram 13), `alicates-e-corte` em **8** (eram 6), `alicates/` em **4** (eram 3) |
| 38 | a 16.6 escrita no `PROMPT.md` da clubedomosaico proibiria as páginas que a §30 autorizou | 12/10 | **7** | sem mudança |
| 39 | M9 — a camada de coleção da Loja tem três desenhos de URL escritos e um publicado; mexe em peça da mãe dele | 21/09 | **10** | sem mudança |
| 40 | `/metodologia/` na raiz: duas ilhas atribuem a permanência à §16.1, e a §21.7 diz o oposto com ela nomeada | 14/09 | **11** | sem mudança: a lista de cinco da §16.1 segue sem ela |
| 41 | §20.4, §20.7, §20.9, §22.8, §29.4, §29.4-b, §29.4-c e §32.5-b mandam toda ilha ganhar um portão que a §31.2 proíbe criar | 26/10 | **5** | **estável em 8 mandatos** (a janela não criou nenhum novo, e a 34.2 proíbe nascer portão nesta trava). Medido hoje: `conferir-desembarque.py` em **2** ilhas · `veredito_da_revisao_atrasada` (20.9) em **1** · `teste-cura-da-porta` (29.4) em **3** · `conferir-32-5-no-navegador.mjs` (32.5-b) em **3** · `teste-desenho.mjs` (22.8, de 12/09) em **0 de 6** |
| 42 | a §31.6 manda item de prioridade alta abaixo de 7 em 10, e o despacho de 21/10 declarou que não é | 26/10 | **5** | **a tensão APERTOU:** o `ESTADO.md` da rodametria declara a proporção da 31.1 em **1 em 10** (2 contando a dúbia de 25/11 13h17Z), contra o piso de 7. A **34.3**, escrita em 26/11, é a resposta parcial — manda a conta carregar a causa —, mas não resolve quem abre o item da 31.6 nem contra quem |
| 43 | o `esquema-banco.json` da jornadafly não exige o piso que a §25.2 declara inegociável | 05/10 | **8** | **estável**: **6 de 6** registros de `experiencias.json` sem `url_busca` e sem `degrau` (os seis têm `url`, `url_produto`, `url_busca_produto` e `intestavel`). Medido hoje e vale ao lado: o arquivo tem `publicar: false` e a ilha **não tem `manifest.json`**, logo nada disso está no ar. As duas leituras defensáveis continuam |
| 44 | o `esquema-banco.json` da ohmetria declara `url_busca.obrigatorio: false` | 26/10 | **5** | sem mudança, **e o esquema cobra o piso pelo outro campo**: `url_busca_produto.obrigatorio: true`, com *"item sem `url_busca_produto`: erro duro, em qualquer degrau"* e a §25.2 citada por nome na `regra`. O banco segue com **0** registros |
| 45 | **SEGREDO** — token do Sync em texto puro | 14/09 | **11** | **estabilizou pela terceira quinzena: 16 linhas em 4 arquivos, 3 ilhas** (aquametria `REGISTRO.md` 12 e `PROMPT.md` 1, clubedomosaico `PROMPT.md` 2, robometria `PROMPT.md` 1) — idêntico a 26/10, 16/11 e 23/11. Rotação segue sendo o único conserto real. **Nenhum valor escrito aqui nem em commit.** As duas coisas baratas seguem não feitas: `.gitignore` com **5 linhas** e nenhuma menção a `.env`, `*.pem`, `*.key` ou JSON de conta de serviço; `ilhas/_modelo/PROMPT.md` com **0** menções a segredo, token ou credencial. *(Varredura de hoje: 8 ocorrências de padrão de token nas `ferramentas/` e nos `snippets/` abertas uma a uma — **as 8 são falso positivo**: `filter_input`, `dict.get`, `str.split`, e o **token deliberadamente errado** do autoteste da 29.3 em `ilhas/rodametria/ferramentas/conferir-no-ar.py:1806`, cujo comentário ao lado diz que o token real "não está no repositório e não deve estar".)* |
| 46 | **SEGREDO** — o e-mail pessoal da artesã em arquivo versionado, inclusive em snippet de produção | 14/09 | **11** | **não cresceu: 30 ocorrências em 10 arquivos**, idêntico a 16/11 e 23/11, com a mesma régua. Entre os arquivos seguem `snippets/clubedomosaico-leads.php` e `snippets/clubedomosaico-atelie.php`. Envolve dado pessoal de terceiro: **registro, não conserto** |
| 48 | `ilhas/ohmetria/ESTADO.md` sem `ultima_ronda` e sem `bloqueada_por` | 16/09 | **11** | **é a única dos sete** que falha na régua de presença da §2, e falha nos dois — medido antes e depois das minhas edições. Quem **reservar** a ohmetria acrescenta os dois no mesmo commit, e eu não a reservei. *(Na mesma medição: `clubedomosaico` segue com `primeira_indexacao: 'desconhecida'`, que não é "data ou null" como a 21.6 pede.)* **E agora o painel também erra sobre isto** — ver o achado 3 |
| 49 | a régua de presença da §2 não cobre os dois campos que a §21.6 exige | 26/10 | **5** | a régua segue conferindo os **oito** da §1; medido hoje, os sete cabeçalhos **têm** `piso` e `primeira_indexacao`, então ampliá-la não reprovaria ninguém — mas ampliar o que um portão cobra continua sendo escolha |
| 50 | `dados/PAINEL.md` escreve narrativa, histórico e opinião, que a §23.3 proíbe | 12/10 | **7** | o painel de 27/11 tem parágrafos inteiros de prosa (*"A PORTA DE ENTRADA DA SEÇÃO 29, MEDIDA NESTA RONDA"*, *"O TESTE DE VIDA DA 25.4 FECHOU UMA TERCEIRA PORTA HOJE"*, um bloco ALTA de cinco linhas). A prosa é boa; a §23.3 é literal. **E agora há DOIS achados de número no mesmo arquivo** (achado 3) |

---

## O QUE VERIFIQUEI E NÃO É ACHADO

Dito porque zero achado é resultado, e porque **sete suspeitas minhas morreram na medição**:

- **O piso da 25.2 está de pé em todos os registros publicáveis das seis ilhas, e isto é a medição mais larga
  desta passada.** Varridos os **97** `ilhas/*/dados/*.json`: **0 falham no `json.load`**, e a varredura do piso,
  registro por registro, não achou **nenhum** registro publicável com bloco `afiliado` e sem `url_busca`. Os 14
  arquivos que a primeira régua acusou foram abertos um a um e os 14 são falso positivo: **7** são `esquema-*`
  (definição de campo, não registro), **28** carregam `gerado_por` (espelho, pela 20.12), e os cinco da
  clubedomosaico eram o **bloco de resumo** `afiliado` do topo do arquivo — que declara
  `itens_com_piso_nao_rastreavel: 0` e `itens_sem_saida_de_compra: 0`. **A régua grosseira contava a prestação de
  contas como se fosse o item.** Era onde eu mais esperava um achado de dado contra regra e não há.
- **O par da 25.4-b também está são onde a regra o cobra.** As 21 ocorrências de `afiliado.url` sem `url_produto`
  estão todas em `a2-fatos.json` e `malha-pecas.json` da robometria, que são **camada derivada** (vitrine e
  malha) — os bancos-fonte `pecas.json` e `modelos-robo.json` não têm uma única. É a mesma leitura que a
  auditoria de 23/11 fez, com a régua ao lado.
- **Nenhuma citação de subseção do contrato aponta para regra que não existe.** Conferidas as **106** citações em
  prosa contra os **203** cabeçalhos e regras declarados: zero órfã. As que a régua acusou são medida ou versão
  (1.057 bytes, 1.400 px, casca 1.26.0, PHP 8.3.6) e as duas referências legítimas à `BUSSOLA.md` (0.6 e 3.0-b).
  **As duas seções novas da janela — 20.16 e 34 — citam 20.2, 20.3, 23.4, 30.9, 31.1, 31.6, 33, 1.2, 1.2-b.4 e
  25, e as dez resolvem.** Era a segunda coisa que eu esperava quebrar numa semana que escreveu duas seções.
- **Os 25 caminhos qualificados do repositório citados no contrato existem, os 25.** Inclusive os que as seções
  novas e a errata da 1.1 trouxeram: `ilhas/rodametria/ferramentas/atualizar-manifest.py`,
  `ilhas/rodametria/dados/serie-da-porta-2026-11-17.md` e `ilhas/rodametria/REGISTRO.md`. Os 43 que a régua
  acusou como ausentes são as formas genéricas que o contrato usa como padrão de `ilhas/<ilha>/` (`ESTADO.md`,
  `conferir-no-ar.py`, `dados/indexacao.md`), URLs do site (`/robots.txt`), um caminho de memória, e
  `claude/prospeccao/registro.md`, que a **28.5** cita justamente como o arquivo **removido**.
- **A exceção do molde da 1.2 está fechada nas três ilhas e por isso não fura o foco.** A 1.2 diz *"quando as
  três estiverem com o molde no ar e conferido, o foco volta a mandar sozinho"*, e eu fui conferir se alguma
  tinha ficado aberta — o que mandaria a Fundação sair da ilha em foco. Medido nos `PROMPT.md`: aquametria
  **FECHADO** em 21/10 às 18h2xZ, clubedomosaico **FECHADO** em 21/10 às 19h1xZ, robometria **FECHADO** em 21/10
  às 16h1xZ. A exceção se fechou pelos próprios termos.
- **O ponteiro de 23/11 no `VOZ.md` do dossiê da rodametria está de pé**, e o `DESIGN.md` do mesmo dossiê segue
  **idêntico** à cópia viva da ilha (0 linhas divergentes). A divergência do `VOZ.md` continua e é esperada: o
  ponteiro declara que aquele arquivo é a cópia de nascimento de 27/10 e nomeia qual é o arquivo vivo.
- **A proporção `4 em 10` da §34 e o `1 em 10` do `ESTADO.md` não se contradizem.** São medições de dias
  diferentes — 26/11 e 27/11 — e as duas dizem a data. Fui atrás porque dois números para o mesmo fato é
  exatamente o que esta auditoria caça, e aqui a procedência está escrita nos dois lados.

---

## O PADRÃO

1. **Os cinco achados têm uma só forma, e ela não é "regra errada": é CONTA CERTA NUM LUGAR E VELHA NO OUTRO.**
   A série da 34 foi corrigida no `REGISTRO.md` e não no contrato; o `ultima_ronda` foi gravado no cabeçalho e
   digitado velho no painel; o `bloqueada_por` foi medido na prosa e não no campo; o "não está no ar" do
   `foco.md` e o "duas das cinco ilhas" da §2 são retratos certos na data em que foram tirados.
2. **Três dos cinco são o mesmo defeito do número DIGITADO, e a §8 já o proíbe pelo nome.** *"Número de tela
   nasce contado, nunca digitado"* — e a coluna `ultima_ronda` do painel é digitada à mão a cada ronda, a partir
   de um arquivo que está a um `grep` de distância. Foi o que falhou em 23/11 e falhou de novo em 27/11, com uma
   ilha a mais. **Pela 19.4(b), a segunda ocorrência deixa de ser conserto e passa a ser causa.**
3. **O gatilho desta semana tem nome e é novo: a ilha em foco parou de entregar, e a documentação que a descreve
   parou com ela.** Oito execuções seguidas sem byte de tela produziram duas seções de contrato e nenhuma
   releitura dos arquivos que dizem o que aquela ilha é — o `foco.md` segue em 27/10. **Execução travada ainda
   escreve; o que ela não faz é revisitar.**
4. **E o achado 1 é a 20.4 virada do avesso, que é o que o torna o mais caro.** A 20.4 ensinou que *"conserto
   escrito em registro de ilha conserta aquele dia; regra escrita no contrato vale para as quatro"*. Aqui o
   conserto **ficou** no registro da ilha e foi o **contrato** que envelheceu — e o contrato é o documento que as
   quatro leem. A direção do remédio inverteu e ninguém notou.

**A regra de processo que evitaria a próxima** — cabe na **§23** do `ARQUIPELAGO.md`, e é mais estreita e mais
executável que a 3.y que a auditoria de 23/11 propôs e que continua esperando. **NÃO INSERIDA**, porque é regra
nova de política:

> **23.5 CAMPO QUE EXISTE NO CABEÇALHO DE UMA ILHA NÃO SE DIGITA NO PAINEL: SE COPIA DO ARQUIVO, E A LINHA DIZ
> DE QUAL COMMIT.** Toda coluna do `dados/PAINEL.md` cujo valor **já existe** como campo de
> `ilhas/*/ESTADO.md` — `estado`, `prioridade`, `piso`, `ultima_execucao`, `ultima_ronda`,
> `primeira_indexacao`, `bloqueada_por` — é lida do arquivo **na hora de escrever o painel**, nunca da memória
> da ronda, nunca do painel anterior e nunca de uma medição de outra ilha na mesma passada. A 23.4 já exige
> procedência; esta linha diz **de onde**, e a diferença é operacional: a régua é um comando
> (`grep -m1 '^ultima_ronda' ilhas/*/ESTADO.md`), e campo ausente se escreve `AUSENTE` em vez de omitido. **E o
> painel declara, no fim, de qual commit do `main` os campos foram lidos** — painel que afirma conformidade com
> a 23.4 no cabeçalho e digita a coluna à mão é pior que painel sem a frase, porque a frase manda ninguém
> conferir. *(Causa, medida: a coluna `ultima_ronda` saiu vencida em 20/11 para duas ilhas e em 27/11 para três,
> com os valores certos no repositório havia dois dias nas duas vezes — e nas duas o painel abria dizendo que
> seguia a 23.4.)*

---

*Auditoria rodada em 30/11/2026, 05h3x de Brasília (08h3xZ). 4 achados MÉDIO (2 corrigidos no ponto operacional,
1 reservado à ronda pela 23.1, 1 que precisa dele), 1 BAIXO (corrigido), 16 herdados ainda abertos, nenhum
herdado resolvido. Nenhum GRAVE, e as medições que o descartam estão escritas. Nenhum valor de segredo escrito
neste arquivo nem em commit. Entregue pelas MÃOS: o push direto foi recusado pelo proxy de git porque o
repositório não estava no conjunto autorizado da sessão agendada.*
