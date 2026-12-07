# AUDITORIA PENTE FINO — 2026-12-07

Varredura de coerência do corpo de regras do `rmnatal/arquipelago`, rodada na segunda de manhã **antes da
Bússola**, do estado real do `main` (`97e3186`, 04/12/2026 17h05 de Brasília — 20h05Z).

**Clone COMPLETO, não raso.** O clone desta sessão **veio raso** (`.git/shallow` existia, com `5c2c284` na
fronteira e **53** commits), e a fronteira foi medida **antes** de qualquer contagem, pela régua da **1.1**: lida
crua, ela fazia `ARQUIPELAGO.md`, `BUSSOLA.md`, `fila.md`, `despacho-viagem.md`, `foco.md` e `README.md`
aparecerem todos **adicionados em 03/12**, com cara de janela cheia de mudança de contrato. `git fetch
--unshallow` e a história real tem **1.832** commits; a janela desde a auditoria anterior (30/11, `9722dde`) tem
**107**. É a errata da 1.1 funcionando: *o instrumento responde, e a resposta é a fronteira.*

**ESTE RELATÓRIO FOI ENTREGUE PELAS MÃOS, E É A SEGUNDA SEMANA SEGUIDA PELA MESMA CAUSA:** o `git push origin
HEAD:main` foi recusado pelo proxy de git com *"rmnatal/arquipelago is not in this session's authorized repository
set"* (HTTP 403), e a mensagem do proxy manda **não repetir** a tentativa e diz que uma execução agendada não pode
acrescentar repositório. **Isto é configuração da rotina, não defeito do repositório**, é o mesmo 403 de 30/11, e
é gesto do Raphael.

---

## O QUE FOI LIDO, E COMO

**Lidos inteiros (10):** `ARQUIPELAGO.md` (**1.891** linhas, seções 0 a 34) · `bussola/BUSSOLA.md` (412) ·
`bussola/fila.md` (640) · `bussola/despacho-viagem.md` (67) · `foco.md` (12) · `README.md` (37) ·
`dados/PAINEL.md` (76) · `AUDITORIA-PENTE-FINO-2026-11-30.md` (355) · `ilhas/jornadafly/VOZ.md` e
`ilhas/jornadafly/DESIGN.md`.

**Lidos em parte, nos trechos nomeados (9):** `dados/despachos.md` (os títulos de `## ABERTOS` mais três
despachos inteiros) · `ilhas/rodametria/PROMPT.md` (os 20 títulos de despacho, a leitura semanal de 02/12 e a
ronda de 04/12) · `ilhas/rodametria/ESTADO.md` (cabeçalho inteiro) · `ilhas/clubedomosaico/PROMPT.md` (o item 0
e o item 1 do despacho de 27/11) e `ESTADO.md` (cabeçalho) · `ilhas/robometria/ARVORE.md` e
`ilhas/aquametria/ARVORE.md` (o veredito de `/metodologia/`) · `ilhas/rodametria/snippets/rodametria-selo.php`
(cabeçalho) · `ilhas/aquametria/PROMPT.md` (os itens de 31.6).

**Medidos por régua, sem leitura integral:** os **7** `ilhas/*/ESTADO.md` pela régua de presença da **§2** mais os
dois campos da **21.6** · os **100** `ilhas/*/dados/*.json` por `json.load` (0 falha) e três varreduras de piso ·
as **31** `ilhas/*/ferramentas/gerar-*.py` por `--conferir` · as **166** citações de subseção do contrato contra
as **194** regras declaradas · os **75** caminhos de arquivo citados no `ARQUIPELAGO.md` · os **802** arquivos
versionados por sete padrões de segredo · as duas `vitrine-de-produto.json` cartão por cartão · e os **107**
commits da janela por `git log --name-only`.

**Não verificado, e dito como tal:** os `PROMPT.md` da aquametria, clubedomosaico, robometria e rodametria
**não** foram lidos inteiros — foram varridos por régua e lidos nos trechos acima. `REGISTRO.md` e `MAOS-LOG.md`
não entram nesta varredura por desenho: são append-only. **Nada foi medido no ar:** esta passada não abriu página
de ilha nenhuma, e toda afirmação abaixo sobre o que uma página serve é citação do que a ilha mediu, nunca
medição minha.

---

## GRAVE — decisão tomada com base errada (0)

**Nenhum.** E os lugares onde eu esperava achar um foram medidos, com o descarte escrito:

- **A régua de dinheiro da Bússola continua longe da Amazon.** Revarrido nas duas pontas: a âncora do **M** na
  seção 3 da `BUSSOLA.md` segue dizendo *"A Amazon NÃO é âncora de nada"*, e a **§7** segue com a proibição em
  todas as ilhas. O defeito que criou este auditor segue fechado.
- **A lei da Bússola não mudou na janela**, e a ordem "Pente Fino antes da Bússola" está sendo cumprida: nenhum
  commit em `BUSSOLA.md` (último: `f99354f`, 16/11) nem em `fila.md` (`897bde4`, 23/11) nos 107 da janela.
- **O contrato não ganhou uma seção nova nesta janela, e isso é a 34.2 sendo obedecida.** O último commit em
  `ARQUIPELAGO.md` é o **da auditoria de 30/11**. A 34 fecha dizendo, dela mesma, *"pela própria 34.2 ela é a
  última que esta trava autoriza"* — e em 11 dias de execuções da ilha em foco **nenhuma escreveu regra de
  contrato**. A fresta que a 34.2 nomeou está fechada no dado.
- **O achado 2 abaixo não contaminou o teto da 21.4.** A `/para-lojas/` é **uma** URL numa semana, contra o teto
  de 10 por leva e 3 levas por semana — contada como malha ou como institucional, o teto não foi tocado.
- **O achado 1 não tem dano medido.** Procurei a régua errada, não o estrago: não fui ao histórico atrás de uma
  troca à mão que um gerador tenha desfeito. **Não verificado**, e por isso MÉDIO.

---

## MÉDIO — regra inconsistente, sem decisão contaminada (4)

### 1. `ARQUIPELAGO.md` §20.12 — as duas frases de FATO da seção são verdade na ilha que a escreveu e falsas na fábrica, e as duas faltam JUNTAS na robometria, que é onde a régua entrega a resposta errada — **CORRIGIDO (ponteiro)**

**Os trechos.** A 20.12 (11/11/2026, escrita na rodametria) afirma duas coisas no presente:
*"todo arquivo de dados destas ilhas traz um campo `gerado_por`, e **metade deles é escrito à mão e metade é
espelho**"*; e *"**E O PORTÃO QUE PEGA É O QUE JÁ EXISTE:** todo gerador desta fábrica tem `--conferir`"*.

**A contradição, contada hoje e não estimada:**

| a frase | o que eu medi |
|---|---|
| *"todo arquivo de dados traz `gerado_por`"* | **28 de 100** trazem; **72** não. A aquametria tem **0 de 14** |
| *"metade à mão, metade espelho"* | 28% / 72% |
| *"todo gerador tem `--conferir`"* | **10 de 31**. rodametria **6/6** · clubedomosaico **2/2** · aquametria **1/9** · jornadafly **1/5** · ohmetria **0/1** · robometria **0/8** |

**E o lugar onde isso deixa de ser aritmética.** Na **robometria**, quatro arquivos de `dados/` são escritos por
ferramenta e **nenhum declara `gerado_por`**: `a1-fatos.json` (`gerar-a1.py`, `json.dump` na linha 561),
`a2-fatos.json` (`gerar-a2.py`, 547), `malha-pecas.json` e `malha-pecas-referencia.json` (`gerar-malha-pecas.py`,
641, cujo cabeçalho diz *"grava os dois arquivos"*). Lida ao pé da letra nesses quatro, a régua da própria 20.12
— *"se não houver, o arquivo é a camada declarada e a troca é nele mesmo"* — manda editar o arquivo, e o próximo
`--gravar` desfaz a troca **calado**. **É o acontecimento de 11/11 que pagou a seção, com a seção mandando
repetí-lo.** E o portão que ela nomeia como *"o que já existe"* **não existe nessa ilha**: 0 dos 8 geradores
aceita `--conferir`, então quem editar o gerado não vê `REPROVADO` nenhum.

**Por que MÉDIO e não GRAVE:** a regra da pergunta continua executável (ela tem o ramo da ausência escrito), e eu
**não** medi dano — não procurei no histórico uma troca desfeita. Não verificado, e dito como tal.

**O que fiz.** Ponteiro datado ao fim da 20.12 com as duas contagens, os quatro arquivos e as linhas de
`json.dump` que os gravam, mais a régua que falta (*onde o campo falta, pergunte ao disco quem grava*). **Não
toquei em arquivo de ilha nenhum:** `dados/*.json` só muda pelas MÃOS (27.2) e a §3 proíbe editar pasta não
reservada. O texto original fica de pé pela **28.4**.

### 2. `ARQUIPELAGO.md` §21.7 × a página `/para-lojas/` — a Fundação escalou a contradição 14.7 × 16.1 certo, e a MESMA passada citou a 21.7 para uma isenção que a 21.7 nega com a lista fechada por nome — **PRECISA DO RAPHAEL (a metade da citação é da próxima execução da rodametria)**

**O que a fábrica fez certo, e fica registrado antes do achado:** em 04/12 a Fundação construiu `/para-lojas/`,
mediu que a **14.7** manda ter widget nas lojas e a **16.1** não tem onde pôr a página que o entrega, abriu
despacho em `dados/despachos.md` com os dois desfechos, e **recusou escrever seção nova de contrato** citando a
34.2 — *"quem escreve regra de contrato por conta própria para justificar o que acabou de construir está
escrevendo a própria licença"*. **Isso é o sistema funcionando, e esta auditoria confirma a contradição: ela é
real e está no contrato.**

**O achado é a outra metade, e ela não está no despacho.** O cabeçalho do snippet
(`ilhas/rodametria/snippets/rodametria-selo.php`, linha 78) e o despacho dizem a mesma frase: *"ela não responde
a consulta nenhuma, não tem bloco de compra, e **a 21.7 tira essa família do teto de leva exatamente por isso**"*.
A **21.7** diz o contrário, e diz nomeando: *"As **cinco** páginas que a 16.1 nomeia por nome — home, sobre,
contato, divulgação de afiliados e privacidade — ficam fora do teto"*, e logo abaixo, *"**O que a exceção NÃO
cobre**, para ela não virar porta dos fundos: qualquer outra página da raiz, `/metodologia/` incluída (…)
**Cinco endereços por ilha, listados por nome, contados: o que não está naquela lista é malha e obedece ao
teto.**"* A `/para-lojas/` é a **sexta** página de raiz daquela ilha — medido: `paginas-institucionais.json`
declara `sobre`, `contato`, `divulgacao-de-afiliados` e `privacidade`, mais a home, e o selo nasce fora dele com
`'pai' => null` (linha 373). **A 21.7 foi citada para fazer exatamente o que ela chama de porta dos fundos.**

**E É A TERCEIRA OCORRÊNCIA DA MESMA LEITURA, o que pela 19.4(b) a tira de conserto e põe em causa.** O herdado
**40** é esta mesma frase em duas ilhas: `ilhas/robometria/ARVORE.md:64` (*"A lista da 16.1 (…) nomeia uma
**família**"*) e `ilhas/aquametria/ARVORE.md:28` (*"Ela fica na raiz pelo mesmo veredito que pôs `/metodologia/`
lá"*). Agora são três ilhas lendo a 16.1 como família aberta contra uma 21.7 que a fecha por nome e cita
`/metodologia/` como o caso que ela recusa.

**Por que não corrigi.** Os dois desfechos do despacho — a 16.1 ganha uma sexta linha para toda ilha, ou a página
do widget passa a ter mãe obrigatória — são **política dele**, e a minha regra manda propor e parar. A frase da
citação mora em `ilhas/rodametria/` e em `dados/despachos.md`: a §3 me proíbe a primeira e mexer na segunda é
mexer em despacho aberto. **Fica nomeada para a próxima execução que reservar a rodametria**, que a conserta no
cabeçalho do snippet no mesmo commit.

### 3. `ilhas/clubedomosaico/dados/vitrine-de-produto.json` — 58 de 58 ofertas publicáveis, no ar desde 09/10, sem o piso da 25.2 e sem o `url_produto` da 25.4-b; e o gerador de MESMO NOME na rodametria entrega 10 de 10 completos — **REGISTRADO (a ilha já mediu; a §3 e o Sync desligado me proíbem)**

**O número, medido cartão por cartão.** O arquivo tem `publicar: true`, está no `manifest.json` daquela ilha com
`publicar: true` na revisão **94** — que é a que está no ar —, e não muda desde o commit `66dd7b5` de
**09/10/2026**: **59 dias**. São **8 páginas** e **58 ofertas**, e o esquema da oferta tem exatamente estas
chaves: `imagem_url`, `item_id`, `loja`, `preco`, `procedencia_da_quantidade`, `quantidade_declarada`, `titulo`,
`url_afiliado`. **Não existe campo de piso de busca e não existe `url_produto`: 58 de 58 em cada uma das duas
contas.**

**A régua é literal nas duas pontas.** A **25.2**: *"Todo item ganha `url_busca` ANTES de qualquer outra coisa.
Item sem `url_busca` é defeito da 19.1, sempre, em qualquer degrau. **Não existe item publicável sem piso.**"* A
**25.4-b**: *"Item sem `url_produto` é item que ninguém consegue conferir — trate como defeito da 19.1, no mesmo
peso de link morto."* E a **25.2-c**, de 19/11, fecha o lugar: *"o piso (…) viaja no dado **publicado** que a
página degradada lê"*, e diz *"vale para TODAS as ilhas"*.

**A COMPARAÇÃO QUE TRANSFORMA ISTO EM ACHADO DE FÁBRICA, e não de uma ilha:** as duas ilhas geram a vitrine com
uma ferramenta de **mesmo nome**, `ferramentas/gerar-vitrine-de-produto.py`, e os esquemas são outros. Medido
hoje nos dois arquivos:

| ilha | itens servidos | com `url` · `url_produto` · `url_busca` · `url_busca_produto` |
|---|---|---|
| rodametria (`cartoes`) | **10** | **10 de 10**, mais `shop_id` e `item_id` |
| clubedomosaico (`ofertas`) | **58** | **0 de 58** — os campos não existem no esquema |

**E isto também confirma, por medição independente, um número do painel de 04/12**, que é o contrário de achado:
o painel escreve *"nos 10 cartões servidos (…) 10 de 10 têm `url`, `url_produto`, `url_busca`,
`url_busca_produto`, `shop_id` e `item_id` — zero intestável e zero sem piso"*. **Conferido: 10 cartões, 0 campo
faltando.** A 23.4 está sendo cumprida ali.

**A ilha já mediu e já escreveu**, e isto não reabre nada: a leitura semanal de 02/12 registra *"58 ofertas em 8
páginas (…) 58 de 58 SEM url_busca e SEM url_produto, **SEXTA leitura seguida sem conserto**, e são os 58 únicos
itens sem piso do Arquipélago"*. **Por que não corrigi:** a §3 proíbe tocar pasta de ilha não reservada, a 27.2
põe `dados/*.json` nas MÃOS, e o **Sync daquela ilha está desligado desde 19/11** — conserto que não chega ao ar
é o que a 18.4 recusa chamar de feito. **Fica atrás do herdado 4.**

**UMA CONFISSÃO DE INSTRUMENTO, porque ela é a lição e não o rodapé:** a minha **primeira** régua de piso varreu
os 100 JSON procurando bloco `afiliado` com `url_busca`, achou **zero** registro publicável sem piso, e eu quase
escrevi *"o piso da 25.2 está de pé em todas as ilhas"*. **Os 58 não têm bloco `afiliado`:** a saída de compra
deles mora num campo `url_afiliado` no topo da oferta. Régua que presume o nome do campo mede o nome, não a
regra. A segunda régua, que **descobre** o campo de saída, achou os 58 — e, grosseira, acusou 660 itens, porque
entrou em arquivo de coleta crua (`anuncios-por-consulta.json`, `feed-shopee-oficial.json`) que não é camada
publicada. **Nenhum dos dois números vale como contagem da fábrica, e por isso não publico nenhum dos dois.** O
que vale é o que foi aberto arquivo por arquivo: os **58** da clubedomosaico e os **10 de 10** da rodametria.

### 4. `ARQUIPELAGO.md` §31.6 × a leitura semanal de 02/12 — a 31.6 manda prioridade ALTA sem qualificar, a leitura rebaixou para NORMAL citando a 34.3, e a 34.3 não fala de prioridade — **PRECISA DO RAPHAEL**

**Os trechos.** A **31.6** é de uma linha: *"A Sentinela, na leitura semanal, conta a proporção da 31.1 na ilha em
foco e escreve o número no despacho. **Abaixo de 7 em 10, vira item de despacho com prioridade alta.**"* A leitura
semanal de 02/12 (`ilhas/rodametria/PROMPT.md`, item 2) contou **3 em 10** e fechou: *"Pela 34.3 isto **NÃO** é
item de prioridade alta contra a Fundação (…) Este item fica registrado como **NORMAL** e endereçado ao Raphael,
não à Fundação."*

**A contradição.** A **34.3** muda **contra quem** o item é e obriga a carregar a causa — *"a entrada do
`REGISTRO.md` e o despacho da 31.6 dizem a causa com nome"*, e *"número sem a causa ao lado faz a 31.6 abrir item
de prioridade alta contra quem não podia fazer nada"*. **Ela não diz uma palavra sobre rebaixar a prioridade.** E
há prova de que ALTA e "endereçado ao Raphael" convivem nesta fábrica: a lista única da **34.5**, em
`dados/despachos.md`, é **ALTA** e é inteira gesto dele.

**Por que não é só redação:** a prioridade é o que o painel publica (23.2 item 3) e o que a 18.1 lê. Medido no
painel de 04/12: a linha daquele despacho entra **sem marca de ALTA**, ao lado de três outros, enquanto a 31.1
está em 3 contra o piso de 7.

**Por que não corrigi:** as duas leituras são defensáveis — se o ponto da 34.3 é não acusar o inocente, um ALTA
endereçado a ele cumpre a 31.6 e a 34.3 ao mesmo tempo; se o ponto é que ALTA é sempre acusação, a 31.6 precisa
de uma oração. **A escolha é política.** **A proposta, NÃO INSERIDA:** a 31.6 ganha *"a prioridade não muda com a
causa: o que muda é contra quem o item é escrito"*, ou a 34.3 ganha *"e o item da 31.6 passa a NORMAL quando a
maioria das entradas for trava humana"*. Uma das duas, não as duas.

---

## BAIXO (2)

### 5. `ARQUIPELAGO.md` §11, passo 7 — `dados/redirecionamentos.json` não existe em ilha nenhuma, nenhuma casca o lê, foi registrado em **28/09/2026** e CAIU da lista de herdados sem ter sido resolvido

O passo 7 diz: *"**Redirecionamento 301** — `dados/redirecionamentos.json` no repositório, lido pela casca."*
Medido hoje: **0 de 6** ilhas tem o arquivo, e `grep` por `redirecionamento` nas `snippets/` devolve só
comentários de lógica de redirecionamento escrita **em código** (`aquametria-casca.php:726`,
`clubedomosaico-casca.php:580`, `robometria-casca.php:477`, todas com a mesma trava *"o redirecionamento SÓ
acontece se a página de destino existir"*). O mecanismo existe; o arquivo versionado que a seção nomeia, não.
**E ele já estava escrito:** `AUDITORIA-PENTE-FINO-2026-09-28.md`, achado **B2**, com a mesma medição — e entre
28/09 e 16/11 ele saiu da tabela de herdados sem linha de fecho. **São 10 semanas**, e o que esta auditoria
acrescenta não é o achado: é que ele foi registrado e esquecido, que é a falha que este auditor existe para não
cometer.

### 6. `AUDITORIA-PENTE-FINO-2026-11-30.md` — o cabeçalho da tabela de herdados diz **(16 de 16)** e a tabela tem **18** linhas

Contado: 18 linhas de item (51, 52, 7, 8, 36 a 46, 48, 49, 50). O número errado é do meu próprio relatório
anterior e entra na conta desta semana, então fica corrigido aqui: **os herdados eram 18**, e com o achado 4 de
30/11 (que seguiu aberto) são **19** entrando nesta auditoria. Nenhum item é reaberto por esta linha.

---

## O QUE SE RESOLVEU DESDE 30/11 (1 de 5)

- **RESOLVIDO — o achado 3 de 30/11 (a coluna `ultima_ronda` vencida para três ilhas no painel).** Medido hoje,
  campo contra campo: o painel de 04/12 traz rodametria `2026-12-04T15:42Z`, robometria, aquametria e
  clubedomosaico `2026-12-02T20:05Z` — **os quatro idênticos ao cabeçalho do `ESTADO.md` de cada uma** —, a
  ohmetria como **`campo AUSENTE no cabeçalho`** e a jornadafly como `null`. **A 23.5 que eu propus e não inseri
  descreve exatamente o que o painel passou a fazer**, inclusive o `AUSENTE` em vez de omitir. A régua venceu sem
  precisar da regra, e por isso ela continua **não inserida**.
- Os três ponteiros de 30/11 estão de pé e foram relidos: `foco.md:7` (`correcao_pente_fino`), a errata da §34 e
  a nota da §2.
- O achado **4** de 30/11 (clubedomosaico `bloqueada_por: null` com a ilha fora da fábrica) **continua aberto** e
  entra nos herdados abaixo.

---

## HERDADOS QUE CONTINUAM ABERTOS — PRECISA DO RAPHAEL (19)

Sem reabrir a discussão. **Nenhum saiu da lista; dois entraram** (o 4 de 30/11 e o 53, que é o `/para-lojas/`).

| # | o que é | herdado de | semanas | medido hoje |
|---|---|---|---|---|
| 4 | **clubedomosaico fora da fábrica desde 19/11 com `bloqueada_por: null`**, que é o campo que o passo 3 da §1 lê para descartar ilha | 30/11 | **1** | sem mudança: `estado: nascendo`, `bloqueada_por: null`. **18 dias** de Sync desligado, revisão no ar **94** = manifest, último Sync **19/11 13h40Z**. A ilha fez **475 impressões e 6 cliques** na janela 24→30/11, recorde dela, e sozinha responde por **57% da impressão e 86% do clique** do Arquipélago. **Cinco** despachos abertos que não podem chegar ao ar. É o item 4 de *Precisa do Raphael* no painel |
| 53 | **`/para-lojas/` é a sexta página de raiz da rodametria e a 16.1 nomeia cinco** — a contradição 14.7 × 16.1, aberta pela própria Fundação em 04/12 | 07/12 | **0** | ver o achado 2. A página está no ar e funcionando; os dois desfechos estão escritos em `dados/despachos.md` |
| 51 | **o desfecho da `ohmetria`** — a Bússola fechou o nicho em 22/10 e a 1.2-b.4 pede critério pré-registrado com três desfechos que esta ilha nunca recebeu | 16/11 | **3** | sem mudança: `estado: nascendo`, `prioridade: 1`, `ultima_execucao: 2026-09-15T11:17Z` — **83 dias**, a mais antiga do arquipélago |
| 52 | **a regra de processo da 3.x proposta em 16/11** — "regra nova fecha a velha no mesmo commit" | 16/11 | **3** | **não inserida**, como manda a regra de regra nova de política. E o achado 1 desta semana é o caso dela outra vez: a 20.12 declarou um inventário e ninguém releu os outros cinco |
| 7 | a 0.8 fecha o portão 4 para nicho de SERVIÇO e a seção 2 e a seção 3 da `BUSSOLA.md` o mantêm aberto | 16/11 | **3** | sem mudança — `BUSSOLA.md` não teve commit na janela. `bussola/despacho-viagem.md`, lido inteiro hoje, segue com a exigência 1: *"a prova de cobertura usa a regra nova (programa acessível com link rastreável), **não Shopee/ML**"* |
| 8 | a 0.6 diz que a SERP vista no Chrome dele satisfaz a 30.8; a 30.8 exige olhos | 16/11 | **3** | sem mudança. A §33 do contrato reforça por medição: `google.com.br`, `bing.com` e `duckduckgo.com` em **000** do navegador desta nuvem — *"ter navegador não é ter SERP"* |
| 36 | `jornadafly/VOZ.md` manda um lockup e uma cor que o `DESIGN.md` declarou descartados | 12/10 | **8** | sem mudança nos dois arquivos, e lidos inteiros hoje: o `VOZ.md` manda `JORNADA` em **700** + `fly` em **400**, e o `DESIGN.md` diz *"a palavra JORNADA e a palavra FLY têm o MESMO peso e a MESMA cor"*, em Montserrat **500/600**, caixa alta. **Uma precisão que estreita o herdado sem reabri-lo:** a 22.2 dá o desempate ao `VOZ.md` **na palavra** e ao `DESIGN.md` **na forma** — peso e cor de lockup são forma, logo o `DESIGN.md` vence, e o que sobra é o `VOZ.md` carregando instrução de forma que a 22.2 não lhe dá |
| 37 | o `alicate` da clubedomosaico tem três endereços para a mesma camada, e um está no ar | 21/09 | **11** | **cresceu de novo**: `alicate-para-mosaico` em **18** arquivos (eram 17), `alicates-e-corte` em **8**, `alicates/` em **4** |
| 38 | a 16.6 escrita no `PROMPT.md` da clubedomosaico proibiria as páginas que a §30 autorizou | 12/10 | **8** | sem mudança — quatro citações da 16.6 naquele arquivo, nenhuma tocada na janela |
| 39 | M9 — a camada de coleção da Loja tem três desenhos de URL escritos e um publicado; mexe em peça da mãe dele | 21/09 | **11** | sem mudança |
| 40 | `/metodologia/` na raiz: duas ilhas atribuem a permanência à §16.1, e a §21.7 diz o oposto com ela nomeada | 14/09 | **12** | **agora são três ilhas**, com a `/para-lojas/` da rodametria (achado 2). A lista de cinco da §16.1 segue sem `/metodologia/`, e o arquivo é servido por **15** snippets de 3 ilhas |
| 41 | §20.4, §20.7, §20.9, §22.8, §29.4, §29.4-b, §29.4-c e §32.5-b mandam toda ilha ganhar um portão que a §31.2 proíbe criar | 26/10 | **6** | **estável em 8 mandatos** — a janela não criou nenhum novo. Medido: `conferir-desembarque.py` em **2** ilhas · `veredito_da_revisao_atrasada` em **1** · `teste-cura-da-porta.php` em **3** · `conferir-32-5-no-navegador.mjs` em **3** · `teste-desenho.mjs` (22.8, de 12/09) em **0 de 6** |
| 42 | a §31.6 manda item de prioridade alta abaixo de 7 em 10, e o despacho de 21/10 declarou que não é | 26/10 | **6** | **a 34.3 virou a resposta parcial e abriu o achado 4 desta semana.** A leitura de 02/12 contou **3 em 10** com a causa carregada, como a 34.3 manda — e rebaixou a prioridade, que a 34.3 não autoriza |
| 43 | o `esquema-banco.json` da jornadafly não exige o piso que a §25.2 declara inegociável | 05/10 | **9** | **estável**: **6 de 6** registros de `experiencias.json` sem `url_busca` e sem `degrau`. Vale ao lado: `publicar: false` e a ilha **não tem `manifest.json`**, logo nada disso está no ar |
| 44 | o `esquema-banco.json` da ohmetria declara `url_busca.obrigatorio: false` | 26/10 | **6** | sem mudança, **e o esquema cobra o piso pelo outro campo**: `url_busca_produto.obrigatorio: true`. O banco de módulos segue com **0** registros |
| 45 | **SEGREDO** — token do Sync em texto puro | 14/09 | **12** | **estabilizou pela quarta medição seguida: 16 ocorrências em 4 arquivos, 3 ilhas** (aquametria `REGISTRO.md` 12 e `PROMPT.md` 1, clubedomosaico `PROMPT.md` 2, robometria `PROMPT.md` 1) — idêntico a 26/10, 16/11, 23/11 e 30/11. A rodametria **não** tem token no repositório. Rotação segue sendo o único conserto real; a casa dele é o documento do Drive (25.6). **Nenhum valor escrito aqui nem em commit.** As duas coisas baratas seguem não feitas: `.gitignore` com **5 linhas** e **zero** menção a `.env`, `*.pem`, `*.key` ou JSON de conta de serviço; `ilhas/_modelo/PROMPT.md` com **0** menções reais a segredo, token ou credencial *(a única ocorrência de "senha" ali é dentro de "desenhado")*. **Varredura de hoje: 8 ocorrências do padrão `token=` abertas uma a uma — as 8 são falso positivo**, nas mesmas famílias de sempre: `filter_input( INPUT_GET, … )` nos 4 Sync, `str.split`, `dict.get`, e o token deliberadamente errado do autoteste da 29.3 em `ilhas/rodametria/ferramentas/conferir-no-ar.py:2436` |
| 46 | **SEGREDO** — o e-mail pessoal da artesã em arquivo versionado, inclusive em snippet de produção | 14/09 | **12** | **não cresceu: 30 ocorrências em 10 arquivos**, idêntico a 16/11, 23/11 e 30/11, medido por domínio de provedor pessoal. Entre os arquivos seguem `snippets/clubedomosaico-leads.php` e `snippets/clubedomosaico-atelie.php`. Envolve dado pessoal de terceiro: **registro, não conserto** |
| 48 | `ilhas/ohmetria/ESTADO.md` sem `ultima_ronda` e sem `bloqueada_por` | 16/09 | **12** | **é a única dos sete** que falha na régua de presença da §2, e falha nos dois. *(Na mesma medição: `clubedomosaico` segue com `primeira_indexacao: 'desconhecida'`, que não é "data ou null" como a 21.6 pede.)* **E o painel de 04/12 agora erra certo sobre isto**: escreve `campo AUSENTE no cabeçalho` |
| 49 | a régua de presença da §2 não cobre os dois campos que a §21.6 exige | 26/10 | **6** | a régua segue conferindo os **oito** da §1; medido hoje, os sete cabeçalhos **têm** `piso` e `primeira_indexacao`, então ampliá-la não reprovaria ninguém — mas ampliar o que um portão cobra continua sendo escolha |
| 50 | `dados/PAINEL.md` escreve narrativa, histórico e opinião, que a §23.3 proíbe | 12/10 | **8** | **9 blocos de prosa** entre a tabela de ilhas e `## Despachos abertos`, vários de cinco linhas ou mais, contados com `awk 'NF && $0 !~ /^\|/ && $0 !~ /^#/ && $0 !~ /^- /'` e descontando o cabeçalho da 23.2 item 1 e a linha fixa de *Precisa do Raphael*. A prosa é boa e é o que fez o achado 3 desta semana ser conferível; a §23.3 é literal. **A tensão não melhorou e é a mais antiga sem desfecho escrito.** *(ERRATA DA PRÓPRIA AUDITORIA, 07/12/2026: a primeira versão desta célula escreveu **13** e eu não havia contado — era estimativa com cara de medição, que é a classe 6 desta varredura aplicada a mim. Contado depois: 11 parágrafos não-tabela, 9 deles narrativa. É a cicatriz do achado 3 pela segunda vez na mesma passada: régua que não roda não mede.)* |

---

## O QUE VERIFIQUEI E NÃO É ACHADO

Dito porque zero achado é resultado, e porque **seis suspeitas minhas morreram na medição**:

- **Os 100 `ilhas/*/dados/*.json` parseiam: 0 falha no `json.load`.**
- **O piso da 25.2 está de pé nos bancos-fonte das seis ilhas.** Os 8 registros da robometria que a régua acusou
  (`modelos-robo.json` 5, `pecas.json` 3) foram abertos um a um: **os 8 têm `status: excluido_do_banco` ou
  `nao_publicavel`**, e a 25.2 fala de item **publicável**. Os 5 da clubedomosaico são o **bloco de resumo**
  `afiliado` do topo do arquivo, que declara `itens_sem_saida_de_compra: 0`. **13 de 13 falso positivo** — a
  mesma leitura de 30/11, refeita. O que a régua **não** via está no achado 3.
- **O par da 25.4-b está são onde a regra o cobra.** As 65 ocorrências de `url` sem `url_produto` estão todas em
  camada derivada: **44** em `r1-respostas.json` e `r2-respostas.json`, que declaram `gerado_por`, e **21** em
  `a2-fatos.json` e `malha-pecas.json`. Nos bancos-fonte `pecas.json` e `modelos-robo.json`: **zero**.
- **Nenhuma citação de subseção do contrato aponta para regra que não existe.** Conferidas as **166** citações
  distintas contra as **194** regras declaradas: as 7 candidatas a órfã foram abertas uma a uma e **as 7 são
  falso positivo** — `1.26`, `1.28` e `1.29` são versão de casca, `8.3` é `PHP 8.3.6`, e `0.2`, `0.6` e `3.0-b`
  são referências legítimas à `BUSSOLA.md`, onde as três existem. **Zero órfã.**
- **Os caminhos qualificados do repositório citados no contrato existem.** Dos 75 distintos, 46 são testáveis e
  **31 existem**; dos 15 que a régua acusou, 13 são as formas relativas que o contrato usa como padrão de
  `ilhas/<ilha>/` e resolvem em 1 a 4 ilhas, e 1 é `claude/prospeccao/registro.md`, que a **28.5** cita
  justamente como o arquivo **removido**. Sobram **dois** com zero resolução: `ferramentas/teste-desenho.mjs`
  (herdado 41) e `dados/redirecionamentos.json` (achado 5).
- **A exceção do molde da 1.2 continua fechada nas três ilhas** e por isso não fura o foco.
- **A rodametria é a ilha da ronda pela régua de dívida da §12, não pelo foco**, e o painel escreve a causa: foi a
  única que recebeu código novo desde a ronda anterior. A 1.2 está sendo lida certo.
- **O `foco.md` segue nomeando a rodametria** desde 27/10, com a linha `correcao_pente_fino` de 30/11 **antes** da
  `atencao_ao_entrar` vencida, que é onde ela precisa estar para quem lê em ordem.

---

## O PADRÃO

1. **Os quatro MÉDIO têm uma forma só, e ela não é "regra errada": é RÉGUA QUE MEDE O NOME E NÃO A COISA.** A
   20.12 pergunta por um campo e chama a ausência dele de resposta; a citação da 21.7 pega o *motivo* da regra e
   ignora a *lista* que ela fecha por nome; a vitrine da clubedomosaico tem saída de compra num campo com outro
   nome e passou por seis leituras; a 31.6 foi lida pela intenção da 34.3 e não pela letra de nenhuma das duas.
   **E eu caí nela nesta mesma passada**, com a primeira régua de piso — está escrito no achado 3, de propósito.
2. **Três dos quatro são FRASE DE INVENTÁRIO dentro de uma regra, e a fábrica já tem o nome disso.** A §8 diz
   *"número de tela nasce contado, nunca digitado"*; a 23.4 exige procedência de todo número do painel. **Nenhuma
   das duas alcança uma frase de fato escrita no meio de uma seção de contrato** — e é exatamente ali que a 20.12
   pôs dois inventários, a §2 pôs *"duas das cinco ilhas"* e a §11 pôs *"hoje nenhuma ilha mede"*, os três
   corrigidos por ponteiro em auditorias diferentes.
3. **A causa tem data e é estrutural: regra escrita DENTRO da ilha em foco nasce com o inventário da ilha em
   foco.** A 20.12, a 20.16, a 30.9, a 29.4-b e a 29.4-c são todas da rodametria, e todas fecham com *"toda ilha
   copia"*. A rodametria tem 6 de 6 geradores com `--conferir`; a robometria tem 0 de 8. **A regra viajou; o
   inventário não, e a frase que o declara viajou junto como se fosse da fábrica.**
4. **E o único achado que a fábrica pegou antes de mim ela pegou do jeito certo**, o que diz onde o mecanismo já
   funciona: a Fundação mediu a contradição 14.7 × 16.1, **recusou** escrever a seção que a resolveria, citou a
   34.2 pelo nome e escalou. O que escapou foi a citação da 21.7 na mesma frase — **a passada acertou a parte que
   exige disciplina e errou a que exige reler a seção vizinha**, que é o defeito de 13/09/2026 que criou este
   auditor.

**A regra de processo que evitaria a próxima** — cabe na **§8** do `ARQUIPELAGO.md`, logo abaixo de *"número de
tela nasce contado, nunca digitado"*, e é mais estreita que a 3.y de 23/11 e que a 23.5 de 30/11, que continuam
esperando. **NÃO INSERIDA**, porque é regra nova de política:

> **8.x FRASE DE INVENTÁRIO DENTRO DE REGRA SE ESCREVE COM A CONTA, A DATA E O COMANDO — OU NÃO SE ESCREVE.**
> Toda oração de uma seção deste contrato que afirme algo sobre **todos** os arquivos, todas as ilhas ou todos os
> portões da fábrica — *"todo arquivo de dados traz X"*, *"todo gerador tem Y"*, *"nenhuma ilha mede Z"*, *"duas
> das cinco ilhas"* — carrega, na própria oração, **o número contado, a data e o comando de uma linha que o
> reconta**. Sem os três, a oração se escreve **sobre a ilha que a mediu** (*"na rodametria, 6 de 6"*) e nunca
> sobre a fábrica. **A razão é a assimetria de custo:** inventário errado numa seção não reprova nada e não
> aparece em portão nenhum — ele só muda o que a próxima execução acredita, e a regra em volta dele continua
> certa, o que é o disfarce perfeito. *(Causa, medida em 07/12/2026: a 20.12 declarou dois inventários da
> fábrica a partir da ilha que a escreveu, e os dois estão errados onde mais importa — `gerado_por` em 28 de 100
> arquivos e `--conferir` em 10 de 31 geradores, com as duas ausências coincidindo na robometria, que é a ilha
> onde a régua da seção entrega a resposta errada. A §2 e a §11 já pagaram a mesma frase, em 30/11 e 23/11.)*

---

*Auditoria rodada em 07/12/2026, 05h4x de Brasília (08h4xZ), sobre os 1.832 commits do `main` e os 802 arquivos
versionados. 4 achados MÉDIO (1 corrigido por ponteiro, 1 registrado, 2 que precisam dele), 2 BAIXO, 19 herdados
ainda abertos, 1 herdado RESOLVIDO (a coluna `ultima_ronda` do painel). Nenhum GRAVE, e as medições que o
descartam estão escritas. Nenhum valor de segredo escrito neste arquivo nem em commit. Entregue pelas MÃOS: o
push direto foi recusado pelo proxy de git pela segunda semana seguida, porque o repositório não está no conjunto
autorizado da sessão agendada do Pente Fino.*
