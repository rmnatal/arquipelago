# AUDITORIA PENTE FINO — 2026-12-14

Varredura de coerência do corpo de regras do `rmnatal/arquipelago`, rodada na segunda de manhã **antes da
Bússola**, do estado real do `main` (`4245a99`, 11/12/2026 16h23 de Brasília — 19h23Z).

**Clone COMPLETO, e a fronteira foi medida antes de contar.** `.git/shallow` **não existe** nesta sessão; a
história tem **1.933** commits e a janela desde a auditoria anterior (07/12, `07bad3c`) tem **100**, com **94**
arquivos tocados. A régua da **1.1** foi aplicada antes de qualquer contagem, como ela manda.

> **ERRATA DA PRÓPRIA AUDITORIA, escrita antes do commit e não depois: A PRIMEIRA VERSÃO DESTAS LINHAS DIZIA
> `38` COMMITS NA JANELA, E 38 ERA O QUE O MEU PRÓPRIO `head -40` TINHA DEIXADO PASSAR.** Eu varri a janela com
> `git log --since="7 days ago" --format=… | head -40` e li as linhas que vieram como se fossem a janela inteira.
> São **100**. É, letra por letra, a família que a **1.1** registra sobre o `git log` raso e a **20.8** sobre o
> corte do log do `/status` — *o instrumento responde, e a resposta é curta* —, desta vez no auditor que existe
> para a nomear. **O que isto NÃO muda, e foi remedido depois de descoberto:** a varredura de arquivos de lei foi
> refeita sobre a janela **inteira**, commit a commit, e o resultado é o mesmo — `ARQUIPELAGO.md` tem **um**
> commit na janela (`b6b4ea4`, a 20.17 do achado 3) e `BUSSOLA.md`, `fila.md`, `despacho-viagem.md`, `foco.md`,
> `README.md` e os dois arquivos do `ilhas/_modelo/` têm **zero**. Nenhum achado nasceu nem morreu com a
> correção; o que estava errado era a procedência do número, e a **23.4** não admite número sem ela.

**ESTE RELATÓRIO FOI ENTREGUE PELAS MÃOS, E É A TERCEIRA SEMANA SEGUIDA PELA MESMA CAUSA, QUE É DE
CONFIGURAÇÃO E NÃO DO REPOSITÓRIO.** O `git push origin HEAD:main` foi recusado pelo proxy de git com
*"rmnatal/arquipelago is not in this session's authorized repository set"* (HTTP 403), e a mensagem do proxy
manda **não repetir** a tentativa e diz que uma execução agendada não pode acrescentar repositório. **A leitura
funciona e a escrita não** — o `git clone` e o `git fetch` passaram normalmente nesta mesma sessão. É o mesmo 403
de 30/11 e de 07/12, e é gesto do Raphael: a rotina precisa do repositório `rmnatal/arquipelago` liberado no
conjunto autorizado da sessão.

---

## O QUE FOI LIDO, E COMO

**Lidos inteiros (8):** `ARQUIPELAGO.md` (**1.919** linhas, seções 0 a 34) · `bussola/BUSSOLA.md` (412) ·
`bussola/fila.md` (640) · `bussola/despacho-viagem.md` (67) · `foco.md` (12) · `README.md` (37) ·
`dados/PAINEL.md` (81) · `AUDITORIA-PENTE-FINO-2026-12-07.md` (346).

**Lidos em parte, nos trechos nomeados (7):** `dados/despachos.md` (os títulos de `## ABERTOS`, os dois
despachos ALTA da família da 34 inteiros e o despacho 14.7 × 16.1 inteiro) · `ilhas/rodametria/REGISTRO.md` (os
títulos das 14 entradas mais novas) · `ilhas/rodametria/ferramentas/medir-console-no-navegador.mjs` (o cabeçalho
e o bloco `provaDoTunelNoNavegador` inteiro) · `ilhas/ohmetria/PROMPT.md` (o ponteiro do desfecho) ·
`ilhas/clubedomosaico/ESTADO.md` (cabeçalho) · `ilhas/jornadafly/VOZ.md` e `DESIGN.md` (as linhas de lockup e
tipografia do herdado 36).

**Medidos por régua, sem leitura integral:** os **7** `ilhas/*/ESTADO.md` pela régua de presença da **§2** mais os
dois campos da **21.6** · os **104** `ilhas/*/dados/*.json` por `json.load` (**0 falha**) e três varreduras de
piso · as **31** `ilhas/*/ferramentas/gerar-*.py` por `--conferir` · as **156** subseções declaradas do contrato
contra as **79** citações distintas (**0 órfã**) · os **87** caminhos de arquivo citados no `ARQUIPELAGO.md` · os
**832** arquivos versionados por dois padrões de segredo · as duas `vitrine-de-produto.json` cartão por cartão ·
os **32** portões de navegador `.mjs` das quatro ilhas que os têm · e os **100** commits da janela por
`git log --name-only`, com os oito arquivos de lei conferidos um a um contra a janela inteira.

**Uma medição em navegador, nesta nuvem, para testar a 20.17 nova:** `egresso-recusa-isto.invalid` aberto no
Chromium do Playwright, com o resultado no fim deste relatório.

**Não verificado, e dito como tal:** os `PROMPT.md` da aquametria, clubedomosaico, robometria e rodametria
**não** foram lidos inteiros — foram varridos por régua e lidos nos trechos acima. `REGISTRO.md` e `MAOS-LOG.md`
não entram nesta varredura por desenho: são append-only. **Nada foi medido no ar:** esta passada não abriu página
de ilha nenhuma, e toda afirmação abaixo sobre o que uma página serve é citação do que a ilha mediu.

---

## GRAVE — decisão tomada com base errada (0)

**Nenhum.** E os lugares onde eu esperava achar um foram medidos, com o descarte escrito:

- **A régua de dinheiro da Bússola continua longe da Amazon.** Revarrido nas duas pontas: a âncora do **M** na
  seção 3 da `BUSSOLA.md` segue dizendo *"A Amazon NÃO é âncora de nada"*, e a **§7** segue com a proibição em
  todas as ilhas. O defeito que criou este auditor segue fechado, quinta medição seguida.
- **A ordem "Pente Fino antes da Bússola" está sendo cumprida, e desta vez a lei dela mudou menos ainda:**
  nos **100** commits da janela, **zero** tocaram `BUSSOLA.md` (último: `f99354f`, 16/11), `fila.md`
  (`897bde4`, 23/11), `despacho-viagem.md`, `foco.md`, `README.md` ou o `ilhas/_modelo/`, e **um só** tocou o
  `ARQUIPELAGO.md` — contado por arquivo, não por amostra.
- **Nenhuma decisão foi tomada sobre os números errados do achado 1.** O despacho pede decisão e ela não foi
  tomada: os gestos seguem de pé e a fila de construção segue vazia. É por isso que ele é MÉDIO e não GRAVE.

---

## MÉDIO — regra inconsistente, sem decisão contaminada (3)

### 1. `dados/despachos.md` — A CONTAGEM DA 34.1 ESTÁ SENDO MANTIDA EM **DOIS** DESPACHOS ALTA AO MESMO TEMPO, E AS DUAS PASSADAS DE 11/12 DEIXARAM NÚMEROS DIFERENTES: UMA DIZ `TRÊS`, A OUTRA DIZ `QUATRO` — **CORRIGIDO (ponteiro) + PRECISA DO RAPHAEL (qual dos dois sobrevive)**

**A contradição, com as duas pontas na mesa.** A **34.5** é literal: *"A ESCALADA É UM DESPACHO SÓ, ATUALIZADO —
NUNCA UM NOVO POR EXECUÇÃO"*, e explica o custo — *"despacho que se multiplica a cada passada deixa de ser pedido
e vira ruído, e ruído é como um pedido de 29 dias fica sem resposta"*. A **34.2 item 3** manda **um** despacho
ALTA *"aberto se não existir e atualizado se existir, com a contagem da 34.1"*. Medido hoje, há **dois** abertos
carregando essa contagem, e as duas passadas consecutivas da mesma trava atualizaram **cada uma o seu**:

| despacho ALTA aberto | atualizado por | contagem da 34.1 que ficou escrita |
|---|---|---|
| *"RAPHAEL, UMA DECISÃO — A SÉRIE DA 34.1 VOLTOU A `TRÊS`…"* | passada de **11/12 16h16Z**, commit `647e71b` | **três** — `10h16Z`, `13h34Z`, `16h16Z` · e `6 EM 10` na proporção da 31.1 |
| *"A ILHA EM FOCO TOTAL ESTÁ INTEIRA ATRÁS DE UM CAMPO DE CONFIGURAÇÃO"* | passada de **11/12 19h16Z**, commit `4245a99` | **quatro** — as três acima mais `19h16Z` |

**A evidência, contada e não estimada.** `git show 647e71b -- dados/despachos.md` reescreve o **título** do
primeiro; `git show 4245a99 -- dados/despachos.md` acrescenta um bloco `> ATUALIZADO EM 11/12/2026 ÀS 19h2xZ`
dentro do segundo, e **não toca no primeiro**. O `REGISTRO.md` da ilha fecha a passada das 19h16Z com
*"QUARTA EXECUÇÃO SEGUIDA SEM UM BYTE DE TELA, AS QUATRO DE HOJE"*, então **quatro é o número certo**.

**E a proporção da 31.1 do título também envelheceu no mesmo gesto.** Recontada hoje nas dez últimas entradas do
`REGISTRO.md`, com a mesma classificação que o próprio despacho usou para as entradas antigas — sem tela: as
quatro de 11/12 mais `10/12 16h19Z`; com tela: `10/12 19h16Z`, `13h17Z` e `10h16Z` mais `09/12 19h17Z` e
`16h17Z` — ela é **5 em 10**, e não `6 em 10`. O piso continua 7 em 10.

**O QUE TORNA ISTO MAIS QUE DOIS NÚMEROS VELHOS, e é a parte que vale guardar:** a mensagem do commit `4245a99`
diz, com todas as letras, *"o despacho **unico** ALTA atualizado com a idade de cada gesto"* — **no singular**,
enquanto atualizava o segundo e deixava o primeiro com a contagem de três horas antes. **A fábrica acredita estar
obedecendo à 34.5 e não está**, e é exatamente o sintoma que a 34.5 nomeia: o pedido mais velho desta lista tem
hoje **44 dias**.

**O que eu fiz:** escrevi um ponteiro datado no despacho de contagem velha, com os dois números remedidos, a
evidência e a nota de que **nada foi apagado** (28.4 — o título era verdade às 16h4xZ). **O que eu NÃO fiz, de
propósito:** fundir os dois despachos. Qual deles sobrevive é escolha entre duas leituras defensáveis — o
`dados/PAINEL.md` chama o segundo de *"a lista única da 34.5"*, e o primeiro é a *"pergunta com número"* da
**34.4** —, e fundir despacho é reorganizar trabalho feito, não consertar coerência.

### 2. `ARQUIPELAGO.md` §20.16 — A NOTA DE 07/12 DECLARA FALSA UMA FRASE QUE ATRIBUI À **30.9**, E A FRASE É DA PRÓPRIA 20.16, DEZ LINHAS ACIMA, ONDE FICOU DE PÉ SEM MARCA — **CORRIGIDO**

**A contradição, dentro do mesmo documento e da mesma seção.** A nota acrescentada em 07/12 diz: *"(2) a frase da
**30.9** sobre parede — «nenhuma parede desta fábrica jamais foi medida abrindo por conta própria» — **deixou de
ser verdade**"*. Duas coisas estão erradas nessa oração, e as duas se medem:

| o que a nota diz | o que eu medi |
|---|---|
| a frase é da **30.9** | `git grep` hoje: ela aparece no `ARQUIPELAGO.md` em **dois** lugares — na linha 978, que é o parágrafo *"POR QUE A RÉGUA DA 30.9 NÃO SERVE AQUI"* da **própria 20.16**, e na nota que a corrige. A **30.9 não a contém.** O que a 20.16 cita da 30.9 é a régua do intervalo, e essa citação está certa |
| a frase *"deixou de ser verdade"* | e mesmo assim ela segue escrita, **sem marca nenhuma**, dez linhas acima da nota — quem lê a seção de cima para baixo encontra primeiro a afirmação desmentida |

**Por que isto não é preciosismo:** a frase é **load-bearing**. É ela que sustenta o argumento central da 20.16
— *"logo a cadência certa não é um intervalo: é um gatilho"*. E o conserto que a nota pede fica **inalcançável**:
quem fosse à 30.9 consertar a frase não a acharia. É o arquétipo desta auditoria com um agravante de endereço —
**consertou-se um ponto, não se releu o resto, e ainda se mandou o próximo leitor para o arquivo errado.**

**O que eu fiz, nas duas pontas e sem perda (28.4):** (a) corrigi a atribuição na nota, apontando para o parágrafo
desta mesma seção e registrando que a atribuição à 30.9 estava errada; (b) pus na frase da linha 978 um ponteiro
datado dizendo que ela deixou de ser verdade em 07/12, que a medição está na nota abaixo e que **a regra do
gatilho continua inteira**. O texto original fica de pé nas duas: é o registro da medição que pagou a seção.

### 3. `ARQUIPELAGO.md` §20.17 (nascida em 07/12, DEPOIS da auditoria passada) — É O MANDATO NOVO DA FAMÍLIA DO HERDADO 41, E ELE ALCANÇA **2 DE 32** PORTÕES DE NAVEGADOR — **REGISTRADO**

A **20.17** entrou no contrato em `b6b4ea4`, **07/12/2026**, horas depois de a auditoria daquele dia ter escrito
*"o contrato não ganhou uma seção nova nesta janela, e isso é a 34.2 sendo obedecida"*. Ela é legítima — nasceu
do item 1 de um despacho da Sentinela, numa passada que entregou —, e o que ela acrescenta é um **mandato
universal**: *"vale para **todo** portão de navegador desta fábrica"*, com três desfechos e código de saída 2.

**Medido hoje, contado e não estimado:** há **32** portões de navegador `.mjs` em quatro ilhas — aquametria
**20**, rodametria **6**, clubedomosaico **4**, robometria **2** — e o terceiro desfecho existe em **dois**, os
dois da rodametria (`medir-console-no-navegador.mjs` e `conferir-32-5-no-navegador.mjs`). Os arquivos que a seção
nomeia como molde e como implementação de referência **existem todos**, medidos um a um.

**Por que isto é registro e não achado novo:** é o **herdado 41** crescendo. Ele lista oito subseções que mandam
toda ilha ganhar um portão que a **31.2** proíbe criar; varridas hoje, as subseções com mandato universal de
portão são **§20.4, §20.7, §20.9, §20.17, §22.8, §29.2, §29.4, §29.4-b, §29.4-c e §32.5-b**. A **20.17 é a que a
janela acrescentou** — o herdado 41 vinha *"estável em 8 mandatos"* desde 26/10 e deixou de estar. **Não proponho
régua:** a tensão 31.2/31.3 × mandato universal é decisão do Raphael e já está no herdado.

---

## BAIXO (2)

### 4. `ARQUIPELAGO.md` §20.4 diz *"o Sync é o mesmo código nas **três**"* e a correção dentro da própria §20.4, mais a §20.9 e a §20.10, dizem *"nas **quatro** ilhas"* — **REGISTRADO, e de propósito não corrigido**

Medido: **4** ilhas têm Sync no ar (aquametria, clubedomosaico, robometria, rodametria) e **3** têm o código do
Sync no repositório — a rodametria é a exceção que a própria **29.4** nomeia (*"o snippet do Sync nasceu no site,
pela mão do Raphael"*). A §20.4 afirma `três` em duas linhas (734 e 720) e a correção de 20/11 **dentro dela**
afirma `quatro` (*"o mesmo código nas quatro ilhas"*), assim como a §20.9 e a §20.10.

**Por que BAIXO e por que não corrigi:** a instrução operativa não depende do número — ela é *"**Toda ilha com
Sync** copia esse portão"* —, então nenhuma decisão se apoia na contagem. E as ocorrências de `três` na **20.6**,
**20.9**, **25.9**, **25.10**, **30.8** e **33** são **citações** literais da 20.4: reescrever citação é um defeito
pior que o que se conserta. É a família do *"inventário certo na data em que foi contado, sem dono que o feche
quando o mundo cresce"* que a própria §2 já registra.

### 5. `bussola/fila.md` — o cabeçalho *"O que falta remedir (**oito** buscas de minutos, no mesmo painel)"* é seguido de uma lista de **doze** nichos — **REGISTRADO**

Contados um a um: coifa · nobreak · compressor · portão automático · bicicleta elétrica · bomba d'água ·
fechadura eletrônica · fita LED · airsoft · ciclismo · drone · airfryer. **Doze.** Não corrigi porque as duas
leituras são defensáveis — "oito buscas" pode ter querido dizer oito *consultas* no painel cobrindo doze nichos,
e não há como saber de fora qual era a intenção. O número fica medido aqui; a página é registro de medição
(0.3) e a dívida está bloqueada em duas sessões logadas de qualquer forma.

---

## O QUE VERIFIQUEI E NÃO É ACHADO

- **A receita do `.invalid` da 20.17 é verdadeira, e agora está medida em DOIS ambientes.** A seção afirma que um
  host sob `.invalid` *"é recusado pelo egresso em qualquer nuvem e em qualquer dia"*, e a tentação era tratar
  isso como suposição — `.invalid` normalmente morre em `ERR_NAME_NOT_RESOLVED`, que a própria 20.17 manda
  **continuar reprovando**. Medido no Chromium do Playwright **desta nuvem (a do Pente Fino — a parede é uma por
  ambiente, 20.16)**: `egresso-recusa-isto.invalid` devolve `net::ERR_TUNNEL_CONNECTION_FAILED`, com o guarda do
  ambiente dizendo `connect_rejected, HTTP 403`. **A assinatura é a de túnel, e o ramo `NAO SABIDO` é
  exercitável.** E a implementação é honesta no caso que falta: ela degrada para `NAO MEDIDA` quando não há
  recusa real, em vez de ficar verde por omissão.
- **Zero citação órfã de subseção no contrato.** As **79** citações distintas batem com as **156** subseções
  declaradas; as duas que sobravam na varredura (`0.6` e `3.0-b`) são seções da `BUSSOLA.md`, citadas como tais, e
  existem lá.
- **Os 7 cabeçalhos de `ESTADO.md` parseiam** em `yaml.safe_load` e os **104** `dados/*.json` passam em
  `json.load` sem uma falha.
- **A contagem da 34.1 da passada das 19h16Z está certa** pela régua da 34.1: as quatro de 11/12 fecharam sem
  byte de tela e a série para em `10/12 19h16Z`, que nomeia o que mudou na tela. O defeito do achado 1 é de
  **lugar**, não de aritmética.
- **O despacho 14.7 × 16.1 continua sendo o modelo de como se escala contradição de contrato:** a Fundação mediu,
  escreveu os dois desfechos, **não** escreveu seção nova e nomeou a razão — *"quem escreve regra de contrato por
  conta própria para justificar o que acabou de construir está escrevendo a própria licença, e a 34.2 nomeia essa
  fresta"*. É o comportamento que esta auditoria existe para premiar.

---

## HERDADOS QUE CONTINUAM ABERTOS — PRECISA DO RAPHAEL (19)

Nenhum foi reaberto para discussão; todos foram **remedidos** hoje.

| # | o que é | herdado de | semanas | medido hoje |
|---|---|---|---|---|
| 4 | **clubedomosaico fora da fábrica com `bloqueada_por: null`**, que é o campo que o passo 3 da §1 lê para descartar ilha | 30/11 | **2** | sem mudança: `estado: nascendo`, `bloqueada_por: null`, manifest na revisão **94**. **25 dias** de Sync desligado (eram 18). É o item 5 de *Precisa do Raphael* no painel |
| 53 | **`/para-lojas/` é a sexta página de raiz da rodametria e a 16.1 nomeia cinco** | 07/12 | **1** | sem mudança, e o despacho está exemplar: os dois desfechos escritos, a escolha registrada no cabeçalho do snippet, nada decidido por conta própria |
| 51 | **o desfecho da `ohmetria`** — a 1.2-b.4 pede critério pré-registrado com três desfechos que esta ilha nunca recebeu | 16/11 | **4** | sem mudança: `ultima_execucao: 2026-09-15T11:17Z` — **90 dias** (eram 83), a mais antiga do arquipélago. A única menção a "três desfechos" no `PROMPT.md` dela é o ponteiro desta auditoria dizendo que ela nunca o recebeu |
| 52 | **a regra de processo da 3.x proposta em 16/11** — "regra nova fecha a velha no mesmo commit" | 16/11 | **4** | **não inserida**, como manda a regra de regra nova de política. E o achado 2 desta semana é o caso dela outra vez |
| 7 | a 0.8 fecha o portão 4 para nicho de SERVIÇO e a seção 2 e a seção 3 da `BUSSOLA.md` o mantêm aberto | 16/11 | **4** | sem mudança — `BUSSOLA.md` sem commit na janela. Relido hoje: a §2 aceita *"serviço com preço e condição publicados por quem opera"*, a §3 aceita *"o programa próprio do operador quando a ilha for de serviço"*, e a 0.8 exige *"7 de 10 produtos na Shopee"*. `despacho-viagem.md`, lido inteiro, segue com a exigência 1: *"a prova de cobertura usa a regra nova, **não Shopee/ML**"* |
| 8 | a 0.6 diz que a SERP vista no Chrome dele satisfaz a 30.8; a 30.8 exige olhos | 16/11 | **4** | sem mudança. A §33 reforça por medição: `google.com.br`, `bing.com` e `duckduckgo.com` em **000** do navegador desta nuvem |
| 36 | `jornadafly/VOZ.md` manda um lockup que o `DESIGN.md` declarou descartado | 12/10 | **9** | sem mudança nos dois: o `VOZ.md` manda `JORNADA` em **700** + `fly` em **400**; o `DESIGN.md` diz *"a palavra JORNADA e a palavra FLY têm o MESMO peso e a MESMA cor"*, Montserrat **500/600**, caixa alta. A 22.2 dá a forma ao `DESIGN.md`, logo ele vence, e o que sobra é o `VOZ.md` carregando instrução de forma |
| 37 | o `alicate` da clubedomosaico tem três endereços para a mesma camada | 21/09 | **12** | **cresceu de novo**: `alicate-para-mosaico` em **19** arquivos (eram 18), `alicates-e-corte` em **8**, `alicates/` em **4** |
| 38 | a 16.6 escrita no `PROMPT.md` da clubedomosaico proibiria as páginas que a §30 autorizou | 12/10 | **9** | sem mudança — **4** citações da 16.6 naquele arquivo |
| 39 | M9 — a camada de coleção da Loja tem três desenhos de URL escritos e um publicado; mexe em peça da mãe dele | 21/09 | **12** | sem mudança |
| 40 | `/metodologia/` na raiz: a §21.7 a exclui por nome da família das cinco | 14/09 | **13** | sem mudança: citada por **aquametria** e **robometria**, e servida por **15** snippets de **3** ilhas (aquametria 8, robometria 6, clubedomosaico 1) |
| 41 | §20.4, §20.7, §20.9, §22.8, §29.4, §29.4-b, §29.4-c e §32.5-b mandam toda ilha ganhar um portão que a §31.2 proíbe criar | 26/10 | **7** | **CRESCEU: são 10 mandatos, e a janela acrescentou a §20.17** (ver o achado 3). Medido: `conferir-desembarque.py` em **2** ilhas · `veredito_da_revisao_atrasada` em **1** · `teste-cura-da-porta.php` em **3** · `conferir-32-5-no-navegador.mjs` em **3** · `teste-desenho.mjs` (22.8, de 12/09) em **0 de 6** · o terceiro desfecho da 20.17 em **2 de 32** portões de navegador |
| 42 | a §31.6 manda item de prioridade alta abaixo de 7 em 10, e o despacho de 21/10 declarou que não é | 26/10 | **7** | **é o achado 1 desta semana pela terceira ponta**: a proporção está em **5 em 10**, o despacho que a carrega diz `6 em 10`, e a causa está nomeada como a 34.3 manda |
| 43 | o `esquema-banco.json` da jornadafly não exige o piso que a §25.2 declara inegociável | 05/10 | **10** | **estável**: **6 de 6** registros de `experiencias.json` sem `url_busca` e sem `degrau`. E segue inerte: `publicar: false` em todos os arquivos e a ilha **não tem `manifest.json`** |
| 44 | o `esquema-banco.json` da ohmetria declara `url_busca.obrigatorio: false` | 26/10 | **7** | sem mudança, e os dois bancos de item (`modulos.json`, `alto-falantes.json`) seguem com **0** registros e `publicar: false` |
| 45 | **SEGREDO** — token do Sync em texto puro | 14/09 | **13** | **estabilizou pela quinta medição seguida: 16 ocorrências em 4 arquivos, 3 ilhas** (aquametria `REGISTRO.md` 12 e `PROMPT.md` 1, clubedomosaico `PROMPT.md` 2, robometria `PROMPT.md` 1) — idêntico a 26/10, 16/11, 23/11, 30/11 e 07/12. A rodametria **não** tem token no repositório. Rotação segue sendo o único conserto real; a casa dele é o documento do Drive (25.6). **Nenhum valor escrito aqui nem em commit.** As duas coisas baratas seguem não feitas: `.gitignore` com **5 linhas** e **zero** menção a `.env`, `*.pem`, `*.key` ou JSON de conta de serviço; `ilhas/_modelo/PROMPT.md` com **0** menções reais a segredo, token ou credencial *(a única ocorrência de "senha" ali é dentro de "desenha")* |
| 46 | **SEGREDO** — o e-mail pessoal da artesã em arquivo versionado, inclusive em snippet de produção | 14/09 | **13** | **não cresceu: 30 ocorrências em 10 arquivos**, idêntico a 16/11, 23/11, 30/11 e 07/12. Entre os arquivos seguem `snippets/clubedomosaico-leads.php` e `snippets/clubedomosaico-atelie.php`. Envolve dado pessoal de terceiro: **registro, não conserto** |
| 48 | `ilhas/ohmetria/ESTADO.md` sem `ultima_ronda` e sem `bloqueada_por` | 16/09 | **13** | **é a única dos sete** que falha na régua de presença da §2, e falha nos dois. *(Na mesma medição: `clubedomosaico` segue com `primeira_indexacao: 'desconhecida'`, que não é "data ou null" como a 21.6 pede.)* |
| 49 | a régua de presença da §2 não cobre os dois campos que a §21.6 exige | 26/10 | **7** | a régua segue conferindo os **oito** da §1; medido hoje, os sete cabeçalhos **têm** `piso` e `primeira_indexacao`, então ampliá-la não reprovaria ninguém — mas ampliar o que um portão cobra continua sendo escolha |
| 50 | `dados/PAINEL.md` escreve narrativa, que a §23.3 proíbe | 12/10 | **9** | **estável em 9 blocos** de prosa entre a tabela de ilhas e `## Despachos abertos`, os nove com mais de 150 caracteres, contados e não estimados. A prosa é boa e é o que torna o painel conferível; a §23.3 é literal. **Continua sendo a tensão mais antiga sem desfecho escrito** |

**Resolvido desde 07/12: nenhum.** O herdado 5 do relatório passado (`dados/redirecionamentos.json` citado no §11
passo 7 e inexistente) foi remedido hoje e segue em **zero** ocorrências no repositório inteiro; ele estava
classificado como BAIXO e continua aberto.

---

## O PADRÃO

1. **Os três MÉDIO têm uma forma só, e ela não é "regra errada": é CONSERTO QUE NÃO RELEU A VIZINHANÇA QUE
   CITAVA.** No achado 2 a nota desmentiu uma frase e não a marcou onde ela mora — e ainda mandou o leitor para
   outro arquivo. No achado 1 uma passada atualizou um despacho e a seguinte atualizou **o outro**, cada uma
   certa sozinha. No achado 3 uma seção nova entrou horas depois de um relatório afirmar que nenhuma entraria.
2. **E a diferença entre esta semana e as anteriores é o LUGAR, não o número.** Nos três, o número de quem
   escreveu estava certo **na hora em que escreveu**. O que faltou foi perguntar *"quem mais afirma este mesmo
   fato?"* antes de fechar — que é a 20.7 (*"duas declarações do mesmo fato começam iguais e só uma sobe"*)
   aplicada a documento em vez de a campo de dado.
3. **A 20.7 já diz a regra e não diz onde ela se executa.** A proposta abaixo é só o passo que falta, e ele é de
   dez segundos.

**TEXTO PROPOSTO, e NÃO inserido** (caberia como **20.7-b**, ou na 3.x que o herdado 52 já propõe — e, pela regra
de regra nova de política, quem decide é o Raphael):

> **20.7-b QUEM CORRIGE UM NÚMERO OU DESMENTE UMA FRASE PERGUNTA AO DISCO QUEM MAIS A AFIRMA, ANTES DE FECHAR.**
> Um `git grep` da frase ou do número corrigido, no repositório inteiro, e **cada ocorrência fora do arquivo
> corrigido vira uma linha do fecho** — consertada, ou nomeada com o motivo de não ter sido. Não é releitura do
> documento: é uma pergunta ao disco, e ela custa dez segundos. **Correção sem essa linha conserta o lugar onde o
> defeito foi visto e deixa de pé todos os lugares de onde ele é lido.** Vale para contrato, despacho, painel e
> registro de ilha, e o caso que a paga é de 11/12/2026: duas passadas consecutivas da mesma trava escreveram a
> contagem da 34.1 em dois despachos ALTA diferentes, com números diferentes, e a segunda declarou no commit ter
> atualizado *"o despacho único"*.

---

## FECHO

**Lidos 8 arquivos inteiros e 7 em parte; 7 cabeçalhos, 104 bancos, 31 geradores, 32 portões de navegador, 87
caminhos citados, 79 citações de subseção e 832 arquivos versionados medidos por régua; 100 commits na janela.**
**Zero GRAVE.** 3 MÉDIO (2 corrigidos, 1 registrado, e um deles também precisa dele), 2 BAIXO, **19 herdados
ainda abertos e nenhum resolvido na janela**. As duas correções aplicadas são de coerência e sem perda: nenhuma
apagou texto, as duas carregam data, e o `dados/*.json` de ilha nenhuma foi tocado (27.2 e §3).
