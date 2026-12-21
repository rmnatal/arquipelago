# AUDITORIA PENTE FINO — 2026-12-21

Varredura de coerência do corpo de regras do `rmnatal/arquipelago`, rodada na segunda de manhã **antes da
Bússola**, do estado real do `main` (`5d66c3e`, 19/12/2026).

**Clone COMPLETO, e a fronteira foi medida antes de contar.** `.git/shallow` **não existe** nesta sessão; a
história tem **2.016** commits, e a janela desde a auditoria anterior (`7de3f21`, 14/12) tem **82**. A régua da
**1.1** (hash junto com a data, descartar a resposta que cair na fronteira) foi aplicada antes de qualquer
contagem.

**O CONTRATO NÃO MUDOU NESTA JANELA, e isso foi medido commit a commit, não presumido.** `ARQUIPELAGO.md`,
`bussola/BUSSOLA.md`, `bussola/fila.md`, `bussola/despacho-viagem.md`, `foco.md`, `README.md` e os dois arquivos
de `ilhas/_modelo/` têm **zero** commits na janela. Os únicos arquivos de lei tocados foram os quatro
`ilhas/*/PROMPT.md` das ilhas no ar. **É por isso que oito dos dez achados desta semana estão em documento de
ilha e na pasta da Bússola, e não no contrato.**

**ESTE RELATÓRIO FOI ENTREGUE PELAS MÃOS, E É A QUARTA SEMANA SEGUIDA PELA MESMA CAUSA, QUE É DE CONFIGURAÇÃO E
NÃO DO REPOSITÓRIO.** O `git push origin HEAD:main` foi recusado pelo proxy de git com *"rmnatal/arquipelago is
not in this session's authorized repository set"* (HTTP 403), e a mensagem do proxy manda **não repetir** a
tentativa e diz que uma execução agendada não pode acrescentar repositório. **A leitura funciona e a escrita
não** — o `git clone` e o `git fetch` passaram normalmente nesta mesma sessão. É o mesmo 403 de 30/11, 07/12 e
14/12, e é gesto do Raphael: a rotina precisa do repositório `rmnatal/arquipelago` liberado no conjunto
autorizado da sessão.

---

## O QUE FOI LIDO, E COMO — dito com a procedência que a 23.4 cobra

**Lidos inteiros por mim (7):** `bussola/BUSSOLA.md` (412 linhas, seções 0 a 6) · `bussola/despacho-viagem.md`
(67) · `foco.md` (12) · `README.md` (37) · `ilhas/clubedomosaico/camada-do-site/LEIA-ME.md` (24) ·
`ilhas/clubedomosaico/camada-do-site/rotas-fora-do-repositorio.md` (60) · `AUDITORIA-PENTE-FINO-2026-12-14.md`.

**Lido EM PARTE, e esta linha existe para não afirmar leitura que não houve:** `ARQUIPELAGO.md` —
**seções 0 a 8 inteiras** (linhas 1 a 400) e, por citação conferida, as **17**, **25.2**, **25.4-b**, **30** e
**31**. As outras seções **não** foram lidas linha a linha nesta passada; sobre as **1.919** linhas rodei duas
varreduras mecânicas (citações de subseção e caminhos citados, abaixo). **Também em parte:** `bussola/fila.md`
(linhas 1 a 100, 370 a 390 e 600 a 608 de 640).

**Lidos inteiros por cinco leitores auxiliares, e NENHUM achado deles entrou aqui sem eu remedir no disco:**
`ilhas/*/PROMPT.md`, `ESTADO.md`, `VOZ.md` e `DESIGN.md` das seis ilhas (14.100 linhas, das quais
`clubedomosaico/PROMPT.md` 3.766, `rodametria/PROMPT.md` 2.892 e `robometria/PROMPT.md` 2.128) e os cinco
`bussola/dossies/*/`. Eles levantaram 41 candidatos; **10 sobreviveram à remedição** e estão abaixo. Os outros
caíram por três motivos, e vale dizer: já estavam marcados por errata datada no próprio arquivo, eram prosa longa
sem defeito, ou o número que parecia errado estava certo quando remedido (p. ex. *"revisão 98, a mesma de 20/11"*
na robometria e *"revisão 94, a mesma de 12/11"* na clubedomosaico — **as duas verdadeiras**, conferidas no
`manifest.json` e no `git log`; só a irmã aquametria errou, e é o achado 1).

**Medido por régua, não lido:** 853 arquivos versionados · **7** cabeçalhos de `ESTADO.md` em `yaml.safe_load`
(7 parseiam) · **104** `dados/*.json` em `json.load` (**zero** quebrado) · **204** subseções declaradas no
contrato contra **61** citadas · **87** caminhos citados resolvidos por nome de arquivo contra a árvore inteira ·
as ocorrências em claro dos quatro tokens de Sync e dos endereços de e-mail pessoais (nenhum valor transcrito).

---

## GRAVE — decisão tomada com base errada (1)

### 1. `ilhas/aquametria/PROMPT.md:113` — **"A REVISÃO 138 É A MESMA DE 21/10, NENHUMA EXECUÇÃO ENTREGOU NADA DESDE ENTÃO"** É FALSO NAS DUAS METADES, E A FRASE É O MOTIVO ESCRITO DE NENHUM ITEM TER SIDO RISCADO — **CORRIGIDO (a frase) + FICA PARA A LEITURA SEGUINTE (quais itens riscar)**

**O trecho:** *"**NADA FOI APAGADO DE DESPACHO ANTERIOR NESTA PASSADA, e isso é medição:** o `manifest.json`
desta ilha segue na revisão 138, a mesma de 21/10 — nenhuma execução entregou nada desde então, então não há item
cumprido a riscar."*

**A contradição, e ela é com o disco, não com outro documento.** A execução de **21/10** fechou na **revisão
135** — `ESTADO.md`, campo `bloco_atual`: *"Revisao 135, /status em 135"*, e o commit `d248d25` daquele dia diz
*"manifest 135"*. A revisão **138** é de **06/11/2026**: commit **`22c20e4`**, mensagem *"Aquametria: titulos
tetra cardinal e litragem (**despacho 04/11 itens 2 e 3**), revisao 138"*, e o `manifest.json` carrega
`atualizado_em: 2026-11-06`. Reconstruída a série do campo, commit a commit: `135` (21/10) → `136` (06/11,
rascunho **não** publicado) → `138` (06/11, no `main`).

**A evidência de que a frase decidiu algo:** ela é a oração subordinada que justifica *"não há item cumprido a
riscar"*. Uma execução entregou, e entregou **fechando itens 2 e 3 de um despacho** — que continuam escritos como
abertos no arquivo que a próxima execução lê como fila de trabalho.

**A causa está um nível acima, e não é desta leitura:** a execução de 06/11 não escreveu o **passo 7 da §1** —
`ultima_execucao` segue em `2026-10-21T21:48Z`. Com o cabeçalho afirmando 21/10, toda leitura posterior que
confiou nele concluiu "nada entregue desde 21/10" **sem errar nada no próprio raciocínio**. É a família da **§4**
(*o site fica para trás em silêncio*) aplicada ao cabeçalho em vez de ao site, e é a terceira vez que este
contrato paga por resumo velho lido como fato.

**O que fiz:** escrevi a errata acima da frase, com os três commits nomeados, e **deixei a frase de pé** pela
28.4. **O que NÃO fiz, de propósito:** (a) não risquei item nenhum — dizer quais itens de 04/11 estão cumpridos
exige medir no ar, e o Pente Fino não mede ar; (b) **não toquei `ultima_execucao`** — corrigi-lo de 21/10 para
06/11 mudaria a ordem da rotação da §1 (a ilha deixaria de ser a mais antiga), e mudar a ordem da fila é
explicitamente o que esta rotina registra em vez de consertar.

---

## MÉDIO — regra inconsistente, sem decisão contaminada (6)

### 2. `ilhas/clubedomosaico/camada-do-site/LEIA-ME.md` — O ARQUIVO QUE EXISTE PARA DIZER O QUE A PASTA É AFIRMA QUE O CÓDIGO DO AR NÃO ESTÁ NELA, E ELE ESTÁ NELA DESDE O DIA SEGUINTE — **CORRIGIDO**

**O trecho (item 5, de 18/12):** *"**MAS O CÓDIGO DESTE REPOSITÓRIO NÃO É O QUE RODA NO AR.** O `/status`
devolve `versao_sync: 1.2.0` e este repositório tem **1.1.5**. O próprio interruptor que desligou a ilha em 19/11
**não está aqui**. Logo o item 4 é forte, **não é prova**: foi lido numa versão que não é a que roda."*

**A contradição:** em **19/12** — um dia depois — `clubedomosaico-sync-1.2.0-no-ar.php` entrou **nesta mesma
pasta** (commit `3d31fb3`), e o vizinho `rotas-fora-do-repositorio.md` abre uma seção com *"A DÍVIDA DE CÓPIA
ESTÁ PAGA — 19/12/2026"*.

**A evidência, medida por mim no arquivo novo e não deduzida:** a mesma saída antecipada por revisão igual está na
**linha 489** do 1.2.0 (`if ( ! $forcar && (int) $m['revisao'] === (int) $estado['revisao'] )`, contra a linha
473 da 1.1.5), e a **linha 469**, antes dela, sai sem fazer nada enquanto `CLUBEDOMOSAICO_SYNC_LIGADO` estiver
desligado. **O item 4 deixou de ser "forte" e virou prova, lida na versão que roda.** Na mesma passada: as frases
*"Não é o código-fonte guardado no wp-admin"* e *"Enquanto a fonte do wp-admin não estiver aqui, esta pasta é a
única cópia que existe fora do site"* valem hoje só para a camada `cdml-` colhida por `curl`; e a tabela do
arquivo lista **4** arquivos numa pasta que tem **7**.

**Por que MÉDIO e não GRAVE, dito para a gravidade não inflar:** a errata de 19/12 dentro do despacho do
`PROMPT.md` **acertou** — ela declara os itens 2 e 3 fechados e o item 4 liberado. A decisão sobre religar o Sync
não foi tomada em cima do erro; quem ficou para trás foi o LEIA-ME, que é justamente o arquivo que a próxima
execução abre primeiro naquela pasta. **O que isso custava se não fosse pego:** o Sync está desligado há **32
dias** e religá-lo é o item 4 da lista *Precisa do Raphael*; quem fosse decidir lendo este arquivo leria que a
prova não existe.

### 3. `ilhas/jornadafly/PROMPT.md` e `ilhas/ohmetria/PROMPT.md` — AS DUAS DECLARAM O PISO DA 25.2 NO CAMPO ERRADO, E ISSO É A CAUSA DO HERDADO 43 — **CORRIGIDO**

**O trecho, idêntico nas duas:** *"**Seção 25.2 — o piso de busca vem antes de qualquer link de produto.**
Nenhum item entra no banco sem `afiliado.url_busca_produto`."*

**A contradição com o contrato, citada ao pé da letra.** A **25.2** (`ARQUIPELAGO.md:1154`) diz: *"Todo item
ganha `url_busca` ANTES de qualquer outra coisa. Item sem `url_busca` é defeito da 19.1, **sempre**, em qualquer
degrau."* A **25.4-b** (`:1260`) define `afiliado.url_busca_produto` como *"a URL crua da busca"* — um campo **a
mais**, não o piso. As duas linhas nomeiam o segundo e omitem o primeiro.

**A evidência de que isso não ficou no papel:** `ilhas/jornadafly/dados/experiencias.json` tem 6 registros com
`afiliado.url_busca_produto` em **6 de 6** e `afiliado.url_busca` em **0 de 6**. **A ilha obedeceu à letra do
próprio `PROMPT.md` e reprovou no piso do contrato.** Para comparar, medido hoje nas quatro ilhas no ar: elas
contam os **dois** campos (aquametria 78/78 nos dois; robometria 54/54 e 45/45; rodametria 3/3 das consultas;
clubedomosaico 43/43).

**E a parte que esta rotina tem de dizer sobre si mesma: a linha foi escrita pelo Pente Fino.** O próprio
parêntese dela registra *"Corrigido pelo Pente Fino em 21/09/2026"* — aquela passada trocou
`afiliado.url_busca_bruta` por `afiliado.url_busca_produto` e **derrubou o `url_busca` na troca**. Consertou um
ponto e criou a contradição com o contrato: é o defeito que esta auditoria existe para caçar, cometido por ela.
**É também a causa do herdado 43**, que seis relatórios vinham medindo como se fosse desleixo do banco.

### 4. `bussola/rodadas/005.md`, `bussola/fila.md`, `bussola/dossies/som-automotivo/DOSSIE.md` (2 pontas) e `ilhas/ohmetria/PROMPT.md` — **"6 DOS 7 FABRICANTES PUBLICAM THIELE-SMALL"** ACIMA DE UMA LISTA DE **OITO** — **CORRIGIDO NOS CINCO LUGARES**

**O trecho (origem, `rodadas/005.md:82`):** *"### 2.3 THIELE-SMALL — a F2 da Ohmetria é construível. **6 dos 7
fabricantes publicam.**"*

**A contradição é com a própria lista, contada por mim nos cinco arquivos:** Bomber, JBL/Selenium, Eros,
Ultravox, Hinor, Triton, Pioneer BR e Oversound — **oito**, com valor lido em documento oficial em **sete** e só
a Oversound em *"não verificado: publica datasheet oficial por produto, mas em PDF sem camada de texto"*. **É 7
de 8.** O número contradiz a evidência que ele resume, e é dos poucos casos em que o erro é **para menos**.

**Por que importa esta semana, e não em qualquer semana:** a frase está na coluna de evidência da **linha 1 da
`fila.md`** (som automotivo, índice histórico **4,00**, o mais alto da página) e sustenta a nota **V = 4** da F2
na tabela do dossiê — e a **Bússola lê esses dois arquivos minutos depois desta rotina**. Corrigi com ponteiro
nos cinco lugares, mantendo a data de 14/09/2026 e o veredito *"a F2 é construível"*, que a aritmética nova só
reforça.

### 5. `bussola/fila.md` — A CORREÇÃO DO PENTE FINO DE 16/11 CONSERTOU UMA DAS TRÊS OCORRÊNCIAS DA MESMA FRASE E DEIXOU DUAS DE PÉ NO MESMO ARQUIVO — **CORRIGIDO**

**O trecho que ficou (linha 82, no bloco que é o veredito da página):** *"**(b) Seção 3.0-c — nenhum nicho desta
página tem tráfego medido.** O piso de **1.000 visitas orgânicas por dia** é **eliminatório** e vale para todo
candidato."* E o segundo (linha 604, passo 0-B): *"Sem volume, o portão **eliminatório** da 3.0-d.1 fica fechado
para todo nicho desta página."*

**A contradição:** a **0.9** da `BUSSOLA.md`, de 27/10/2026, diz textual *"A 3.0-c.1 e a 3.0-d.1 (1.000
visitas/dia) **deixam de ser eliminatórias**"* e põe no lugar o piso de **comissão projetada de R$ 10.000/mês**
no conservador, só Shopee.

**A evidência de que isto é a família do achado, e não só uma frase velha:** o ponteiro do Pente Fino de
**16/11/2026** está **neste mesmo arquivo**, no bloco da ⚖️, e corrige nominalmente *"a frase (…) **mais
acima**"* — isto é, a ocorrência da linha 26, a única que ele olhou. As outras duas sobreviveram por dois meses.
**É, letra por letra, o caso que o relatório de 14/12 propôs a 20.7-b para impedir**, e a passada que não
perguntou ao disco foi a desta rotina.

### 6. `ilhas/aquametria/PROMPT.md` e `ilhas/robometria/PROMPT.md` — OS DOIS CRITÉRIOS PRÉ-REGISTRADOS DA 1.2-b.4 ESTÃO SEM DESFECHO: UM DISPAROU, O OUTRO VENCEU — **CORRIGIDO (ponteiro, sem escolher) + PRECISA DO RAPHAEL**

**Aquametria, o critério (`:75`):** *"1. **VOLTA AO FOCO** se a linha de 28/10 registrar **3 ou mais cliques em 7
dias** ou **CTR ≥ 1,0%**."* **A linha de 28/10, no mesmo arquivo (`:220`):** *"A semana foi a melhor da história
desta ilha em clique: 641 impressões e **4 cliques** (janela 20→26/10)."* **4 ≥ 3: o desfecho 1 fechou na
primeira janela medida.** O despacho de 28/10 não cita o critério, e os oito seguintes (04/11 a 16/12) repetem
*"ILHA EM MODO DE MEDIÇÃO (1.2-b.1)"* sem dizer que ele disparou, foi revogado ou virou pergunta.

**Robometria, o critério (`:1191`):** declara-se permanente — *"**ESTA SECAO NAO MORRE COM DESPACHO NENHUM**"* —,
fixa *"as leituras que contam sao **23/09, 30/09, 07/10 e 14/10** — quatro pontos, e nenhum a mais"* e proíbe
adiar com todas as letras: *"**O QUE NAO PODE ACONTECER** (…) a decisao ser adiada por falta de dado (…) Adiar
por mais um mes e o jeito educado de nunca decidir."* Hoje é 21/12: **dez semanas** depois do último ponto, e
nenhum dos três desfechos está escrito no `PROMPT.md`, no `ESTADO.md`, no `REGISTRO.md` nem no `dados/PAINEL.md`.

**Por que isto é PRECISA DO RAPHAEL e não conserto:** as duas pontas são defensáveis. A 1.2-b.4 é lei e manda o
desfecho existir; e o `foco.md` traz decisão escrita dele de **27/10** — *"Foco total e absoluto"*, *"próxima
troca só por decisão nova dele"* —, posterior em um dia ao gatilho da aquametria. **Escolher qual vence é mudar a
ordem do foco, que é a linha que esta rotina não cruza.** Os ponteiros que escrevi nomeiam o disparo e o
vencimento e **não escolhem**.

### 7. `ARQUIPELAGO.md` §17 — O TERCEIRO NÍVEL DA MALHA DEPENDE DE UM ARQUIVO QUE NUNCA EXISTIU, EM **14 SEMANAS** — **REGISTRADO, PRECISA DO RAPHAEL**

**O trecho (§17.1):** *"A rotina **Pauta das ilhas** (terças, no computador do Raphael, como as Sentinelas)
descobre e ranqueia temas e grava `ilhas/<ilha>/pauta.md` pelas mãos."*

**Medido, não presumido:** `find` por `pauta.md` na árvore inteira devolve **zero**. O arquivo é citado por **14
arquivos** — o contrato, e o `PROMPT.md`, o `ARVORE.md` e o `REGISTRO.md` das quatro ilhas no ar, mais
`dados/despachos.md` — e a rodametria nomeia a ausência dele como o que trava o **bloco 5 (guias)**.

**É regra impossível de obedecer pela nuvem** (classe 3): a Fundação escreve os artigos, a rotina que produz o
insumo roda na máquina dele, e o insumo nunca chegou. O relatório de **14/09/2026** registrou a metade disto como
BAIXO, sobre a redação de um `ARVORE.md`; a metade estrutural nunca foi nomeada e **14 semanas depois continua
em zero**. Não consertei: criar pauta é trabalho de descoberta de tema, não de auditor.

---

## BAIXO (3)

### 8. `ilhas/jornadafly/PROMPT.md:6` e `ilhas/clubedomosaico/PROMPT.md:5` — AS DUAS ILHAS SE DECLARAM EM FOCO; O `foco.md` NOMEIA A RODAMETRIA DESDE 27/10 — **CORRIGIDO NAS DUAS**

**Os trechos:** *"**ESTA ILHA ESTÁ EM FOCO DESDE 22/10/2026, E ELA É O FOCO PRINCIPAL.**"* (jornadafly) e
*"**ESTA ILHA ESTÁ EM FOCO desde 24/09/2026.** (…) a Fundação trabalha **só nela**."* (clubedomosaico).
**A evidência:** `foco.md` traz `ilha: rodametria`, `desde: 2026-10-27`, e o `historico:` do mesmo arquivo
registra *"jornadafly em foco de 2026-10-22 a 2026-10-27"* e *"clubedomosaico de 2026-09-24 a 2026-10-14"*.
O parágrafo da jornadafly ainda diz, duas linhas abaixo, *"`foco.md` continua sendo a fonte, nunca este
parágrafo"* — e é o parágrafo que mente. **A da clubedomosaico já era item aberto** (ITEM 5, BAIXA, do despacho
de 14/12), e a Sentinela não o reescreveu por 19.2; **a correção que escrevi é exatamente a forma que o "pronto
quando" dele pede** — *"o aviso disser qual ilha está em foco hoje, com a data, mantendo o texto original como
registro"* —, então **este achado fecha aquele item**. A da jornadafly não estava registrada em lugar nenhum.
Mantive os dois textos originais pela 28.4.

### 9. `ilhas/jornadafly` — O BANCO ESTÁ NA **VERSÃO 8** E QUATRO LUGARES DIZEM QUE ESQUEMA E BANCO ESTÃO NA **9** — **CORRIGIDO (ponteiro)**

Medido no disco: `dados/esquema-banco.json` traz `"versao": 9`, `dados/experiencias.json` traz **`"versao": 8`**,
e a última nota dele é **`nota_da_versao_8`** — **não existe `nota_da_versao_9`**. Dizem "esquema e banco na
versão 9" o `PROMPT.md:181` e o `ESTADO.md` em `:8`, `:16` e `:138`; e o `ESTADO.md:74` manda ler *"a nota da
versão 9"* para a divergência do `travel.com.br`, nota que nunca foi escrita. Sete linhas abaixo daquele "versão
9", o `ESTADO.md:145` ainda diz que os dois arquivos estão *"na **versão 7**"*. **Não toquei o JSON** (27.2 e §3)
e **não escolhi qual ponta vira 9** — ou a carga de 27/10 não gravou o campo do banco, ou os documentos
adiantaram o número; quem reservar a ilha mede antes de escrever.

### 10. `bussola/fila.md:372` — *"O que falta remedir (**oito** buscas de minutos)"* SEGUIDO DE UMA LISTA DE **DOZE** — **REGISTRADO, herdado de 14/12 e sem mudança**

Contados por mim hoje: coifa · nobreak · compressor · portão automático · bicicleta elétrica · bomba d'água ·
fechadura eletrônica · fita LED · airsoft · ciclismo · drone · airfryer = **12**. Não corrigi porque não sei qual
ponta é a verdadeira — se a lista cresceu sem o cabeçalho acompanhar, ou se quatro dos doze já foram remedidos e
não saíram da lista —, e chutar o número é fabricar a medição que a 23.4 proíbe.

---

## O QUE VERIFIQUEI E **NÃO** É ACHADO (para não gastar passada reconferindo)

- **Zero citação órfã de subseção no contrato, e o primeiro instrumento que usei estava errado.** A primeira
  varredura acusou **55** órfãs, entre elas `30.2`, `30.5`, `31.1` e `31.6` com 21 citações somadas. **Eram falso
  positivo do meu próprio padrão:** a 30.2 e a 30.5 nascem como `30.2 O dado…` (número fora do negrito) e a 31.1
  e a 31.6 como `**31.1**` (sem espaço antes do fecho), formas que o regex não casava. Corrigido o instrumento:
  **204 declaradas, 61 citadas, 1 "órfã"** — a `3.0-b`, que é seção da `BUSSOLA.md` e está citada como tal. É a
  família que a própria 1.1 registra duas vezes (*o instrumento responde, e a resposta não é sobre o que se
  perguntou*), desta vez no auditor, e por isso está escrita aqui em vez de virar achado.
- **Os 7 cabeçalhos de `ESTADO.md` parseiam** e os **104** `dados/*.json` passam em `json.load` sem uma falha.
- **Os três PHP que entraram em 19/12 não trouxeram segredo novo:** os três leem de `get_option`
  (`clubedomosaico_sync_token`, `cdma_secret`); as únicas cadeias longas em aspas são prefixo de chave de cache.
- **A aritmética dos dossiês fecha** (contraste WCAG, medianas de ticket, `M = 2,2·log10(R$) − 0,07`,
  `Facilidade = 0,6S + 0,4P`, média harmônica) — conferida por script nos cinco.
- **A seção 5 da `BUSSOLA.md` ("Bússola pausada") não é achado:** o bloco inteiro está marcado
  *"[REVOGADA EM 27/10/2026 pela seção 0]"*, e as frases de pausa estão **dentro** da marca. Lido ao pé da letra
  há autorreferência (*"enquanto esta pausa estiver escrita aqui"*), mas há leitura defensável e a 0.7 fecha o
  que importava. Ruído, não defeito.
- **Caminhos citados e inexistentes, varridos por nome contra os 853 arquivos:** só quatro, e **nenhum novo** —
  `dados/redirecionamentos.json` e `ferramentas/teste-desenho.mjs` (herdados 5 e 41), `pauta.md` (achado 7) e
  `dados/cotacoes.json`, que o próprio `PROMPT.md` da clubedomosaico declara ausente (*"segue não existindo"*).
  Os `/areas/…` e `/topics/…` são caminhos da memória do Raphael citados como memória, não do repositório.

---

## HERDADOS QUE CONTINUAM ABERTOS — PRECISA DO RAPHAEL (19)

Nenhum foi reaberto para discussão; todos foram **remedidos** hoje.

| # | o que é | herdado de | semanas | medido hoje |
|---|---|---|---|---|
| 4 | **clubedomosaico fora da fábrica com `bloqueada_por: null`** | 30/11 | **3** | sem mudança: `estado: nascendo`, `bloqueada_por: null`, manifest na revisão **94**. **32 dias** de Sync desligado (eram 25). O achado 2 desta semana é a prova que faltava para decidir |
| 53 | **`/para-lojas/` é a sexta página de raiz da rodametria e a 16.1 nomeia cinco** | 07/12 | **2** | sem mudança; o despacho segue exemplar (dois desfechos escritos, nada decidido por conta própria) |
| 51 | **o desfecho da `ohmetria`** — a 1.2-b.4 pede critério com três desfechos que esta ilha nunca recebeu | 16/11 | **5** | sem mudança: `ultima_execucao: 2026-09-15T11:17Z` — **97 dias**, a mais antiga do arquipélago |
| 52 | **a regra de processo da 3.x** — "regra nova fecha a velha no mesmo commit" | 16/11 | **5** | **não inserida**, como manda a regra de regra nova de política. Os achados 2, 5 e 9 desta semana são o caso dela outra vez |
| 7 | a 0.8 fecha o portão 4 para nicho de SERVIÇO e a seção 2 e a seção 3 da `BUSSOLA.md` o mantêm aberto | 16/11 | **5** | sem mudança — `BUSSOLA.md` **zero** commits na janela. Relido inteiro hoje: a §2 aceita *"serviço com preço e condição publicados por quem opera"* e diz *"Marketplace não é requisito"*; a §3 aceita *"o programa próprio do operador quando a ilha for de serviço"*; a 0.8 exige *"7 de 10 produtos na Shopee"* e reprova *"nicho que só passa contando Mercado Livre"*. Para nicho de serviço não existem 7 produtos na Shopee: o portão está fechado para o que a §2 abre |
| 8 | a 0.6 diz que a SERP vista no Chrome dele satisfaz a 30.8; a 30.8 exige olhos | 16/11 | **5** | sem mudança |
| 36 | `jornadafly/VOZ.md` manda um lockup que o `DESIGN.md` declarou descartado | 12/10 | **10** | sem mudança nos dois, e **com um agravante novo medido**: os quatro lockups SVG estão em curvas e o `DESIGN.md` proíbe remontá-los, então obedecer ao `VOZ.md` exige refazer o que o `DESIGN.md` veda. (Na mesma leitura: `DESIGN.md:44` manda pintar "FLY" com `--sinal` e `:34` diz *"Ninguém pinta FLY de azul"*; a arte concorda com a `:34`) |
| 37 | o `alicate` da clubedomosaico tem três endereços para a mesma camada | 21/09 | **13** | **cresceu de novo**: `alicate-para-mosaico` em **22** arquivos (eram 19), `alicates-e-corte` em **8**, `alicates/` em **4** |
| 38 | a 16.6 escrita no `PROMPT.md` da clubedomosaico proibiria as páginas que a §30 autorizou | 12/10 | **10** | sem mudança — **4** citações da 16.6 naquele arquivo |
| 39 | M9 — a camada de coleção da Loja tem três desenhos de URL escritos e um publicado | 21/09 | **13** | sem mudança; mexe em peça da mãe dele |
| 40 | `/metodologia/` na raiz: a §21.7 a exclui por nome da família das cinco | 14/09 | **14** | sem mudança: servida por **15** snippets de **3** ilhas |
| 41 | oito subseções mandam toda ilha ganhar um portão que a §31.2 proíbe criar | 26/10 | **8** | sem mudança no alcance: `conferir-desembarque.py` em **2** ilhas · `teste-cura-da-porta.php` em **3** · `conferir-32-5-no-navegador.mjs` em **3** · `teste-desenho.mjs` (22.8, de 12/09) em **0 de 6** |
| 42 | a §31.6 manda item de prioridade alta abaixo de 7 em 10, e o despacho de 21/10 declarou que não é | 26/10 | **8** | sem mudança |
| 43 | o `esquema-banco.json` da jornadafly não exige o piso que a §25.2 declara inegociável | 05/10 | **11** | **a CAUSA foi achada e corrigida hoje — ver o achado 3.** O banco segue em **0 de 6** com `url_busca` e 6 de 6 com `url_busca_produto`; `publicar: false` em todos os arquivos e a ilha **não tem `manifest.json`** |
| 44 | o `esquema-banco.json` da ohmetria declara `url_busca.obrigatorio: false` | 26/10 | **8** | sem mudança, e os dois bancos de item seguem com **0** registros e `publicar: false`. O achado 3 também corrigiu a linha do `PROMPT.md` desta ilha |
| 45 | **SEGREDO** — token do Sync em texto puro | 14/09 | **14** | **estabilizou pela sétima medição seguida: 16 ocorrências em 4 arquivos, 3 ilhas** (aquametria `REGISTRO.md` 12 e `PROMPT.md` 1, clubedomosaico `PROMPT.md` 2, robometria `PROMPT.md` 1) — idêntico a 26/10, 16/11, 23/11, 30/11, 07/12 e 14/12. A rodametria **não** tem token no repositório. Rotação segue sendo o único conserto real. **Nenhum valor escrito aqui nem em commit.** As duas coisas baratas seguem não feitas: `.gitignore` com **5 linhas** e **zero** menção a `.env`, `*.pem`, `*.key` ou JSON de conta de serviço; `ilhas/_modelo/PROMPT.md` sem uma menção a segredo, token ou credencial |
| 46 | **SEGREDO** — o e-mail pessoal da artesã em arquivo versionado | 14/09 | **14** | **não cresceu: 30 ocorrências em 10 arquivos**, idêntico a 16/11, 23/11, 30/11, 07/12 e 14/12. Entre os arquivos seguem `snippets/clubedomosaico-leads.php` e `snippets/clubedomosaico-atelie.php`. Dado pessoal de terceiro: **registro, não conserto** |
| 48 | `ilhas/ohmetria/ESTADO.md` sem `ultima_ronda` e sem `bloqueada_por` | 16/09 | **14** | **é a única dos sete** que falha na régua de presença da §2, e falha nos dois. *(Na mesma medição: `clubedomosaico` segue com `primeira_indexacao: desconhecida`, que não é "data ou null" como a 21.6 pede.)* |
| 49 | a régua de presença da §2 não cobre os dois campos que a §21.6 exige | 26/10 | **8** | sem mudança: os sete cabeçalhos **têm** `piso` e `primeira_indexacao`, então ampliá-la não reprovaria ninguém — mas ampliar o que um portão cobra continua sendo escolha |
| 50 | `dados/PAINEL.md` escreve narrativa, que a §23.3 proíbe | 12/10 | **10** | **estável em 9 blocos** de prosa com mais de 150 caracteres entre a tabela de ilhas e `## Despachos abertos`, contados e não estimados. **Continua sendo a tensão mais antiga sem desfecho escrito** |

**Resolvido desde 14/12: um.** O **ITEM 5 (BAIXA) do despacho de 14/12 da clubedomosaico** (o aviso de foco)
fechou hoje pelo achado 8, na forma exata que o "pronto quando" dele pedia. O herdado **43** teve a **causa**
achada e corrigida (achado 3), mas o banco não mudou e ele continua aberto.

---

## O PADRÃO

1. **Seis dos dez achados têm uma forma só, e não é "regra errada": é CORREÇÃO QUE NÃO PERGUNTOU AO DISCO QUEM
   MAIS AFIRMAVA AQUILO.** No 2, a dívida de cópia foi paga em 19/12 e o LEIA-ME da própria pasta não foi relido.
   No 4, um número saiu de `rodadas/005.md` para quatro documentos e nenhum foi reconferido contra a lista que
   ele resume. No 5, a correção consertou uma de três ocorrências **no mesmo arquivo**. No 9, "versão 9" entrou
   em quatro lugares e no banco não entrou. No 1, uma execução entregou e não escreveu o passo 7.
2. **E a diferença desta semana é de autoria: duas dessas correções são do Pente Fino.** O achado 3 é a troca de
   campo de 21/09 que derrubou o `url_busca` — e virou o herdado 43, que seis relatórios mediram como desleixo do
   banco. O achado 5 é o ponteiro de 16/11 que corrigiu *"a frase mais acima"* e não as duas abaixo. **O auditor
   produz o mesmo defeito que audita, e pela mesma causa.**
3. **O relatório de 14/12 já escreveu a regra que teria pego cinco destes.** Ela não foi inserida — e não deve
   ser por mim, porque regra nova de política é gesto do Raphael. Está abaixo de novo, agora com o caso desta
   semana, que é mais forte que o de 11/12: **uma correção do próprio auditor, no próprio arquivo, a duas telas
   de distância.**

**TEXTO PROPOSTO, e NÃO inserido** (caberia como **20.7-b**, ou na 3.x que o herdado 52 propõe — quem decide é o
Raphael; é o mesmo texto de 14/12, com o caso novo):

> **20.7-b QUEM CORRIGE UM NÚMERO OU DESMENTE UMA FRASE PERGUNTA AO DISCO QUEM MAIS A AFIRMA, ANTES DE FECHAR.**
> Um `git grep` da frase ou do número corrigido, no repositório inteiro, e **cada ocorrência fora do arquivo
> corrigido vira uma linha do fecho** — consertada, ou nomeada com o motivo de não ter sido. Não é releitura do
> documento: é uma pergunta ao disco, e ela custa dez segundos. **Correção sem essa linha conserta o lugar onde o
> defeito foi visto e deixa de pé todos os lugares de onde ele é lido.** Vale para contrato, despacho, painel,
> registro de ilha e **relatório de auditoria**. O caso que a paga é de 16/11/2026: um ponteiro do Pente Fino em
> `bussola/fila.md` corrigiu, nominalmente, *"a frase mais acima"* — e **duas outras ocorrências da mesma frase,
> no mesmo arquivo, sobreviveram dois meses**, no arquivo que a Bússola lê para pontuar.

---

## FECHO

**Lidos 7 arquivos inteiros por mim e 8 seções do contrato; 14.100 linhas de documento de ilha lidas inteiras por
cinco leitores auxiliares, com os 10 achados remedidos por mim no disco; 7 cabeçalhos, 104 bancos, 204 subseções,
87 caminhos citados e 853 arquivos versionados medidos por régua; 82 commits na janela, sobre uma história de
2.016.** **1 GRAVE** (corrigido na frase; o que ele deixou aberto está nomeado), **6 MÉDIO** (5 corrigidos, 1
registrado, e 2 deles também precisam dele), **3 BAIXO** (2 corrigidos, 1 registrado), **19 herdados ainda
abertos** e **1 resolvido na janela**. As correções são **16 erratas em 9 arquivos**: nenhuma apagou texto — as
**cinco** linhas que aparecem como removidas no diff foram substituídas por versões que as contêm inteiras, e
isso foi conferido linha a linha —, todas carregam data, e **o `dados/*.json` de ilha nenhuma foi tocado**
(27.2 e §3).
