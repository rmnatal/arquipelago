# DESPACHOS DO ARQUIPÉLAGO

Fila de despachos abertos e fechados, em ordem cronológica. Um despacho é uma
instrução para uma execução futura — Sentinela ou Fundação. **Nunca apagar
despacho fechado**: fecha-se escrevendo a data e a justificativa embaixo dele.

Formato de cada linha de abertura: `data — destinatário — o que fazer`.
Prioridade: `alta` fura a fila da próxima execução do destinatário.

---

## ABERTOS

### prioridade NORMAL — Fundação da RODAMETRIA — **A CURA REPÔS O BLOCO ÀS 20h14Z DE 29/12 E O CONTADOR NÃO VIU: O LOG DIZ "REPOSTO" E O `/casca` DIZ `reposicoes_da_cura: 14` COM O EPISÓDIO ABERTO E `reposto_depois: false` — DUAS DECLARAÇÕES DO MESMO FATO, E SÓ UMA DELAS É VERDADE** (medido em 30/12/2026 às 10h3xZ, na reconferência da 19.4(c) que a passada de 29/12 às 19h16Z pré-registrou)

**O QUE ESTÁ MEDIDO, em duas leituras do `/casca` com quebra de cache e não herdado de campo nenhum.** Contador em `episodios_vistos` **22** · `leituras_no_chao` **195** · `leituras_nao_sei` **0** · `leituras_desmentidas` **0** · `reposicoes_da_cura` **14**, episódio corrente `comecou 2026-12-29 20:14Z` · `ultima_no_chao 2026-12-29 20:14Z` · `duracao_minima_s 0` · **`reposto_depois: false`**. E no log do `/status`, na mesma passada: **`2026-12-29 20:14 cura da porta: bloco WordPress reposto — 1057 bytes [NFD EPC] -> 1580 bytes [NFD EPC, WordPress]`** — a assinatura byte por byte das catorze anteriores, que é a do ramo em que `reparado` é verdadeiro.

**POR QUE OS DOIS NÃO PODEM ESTAR CERTOS.** No código da seção 14 da casca, o ramo que escreve aquela linha é o MESMO que chama `rodametria_casca_porta_marcar_reposicao()`, três linhas acima do `cura_registrar`. Se a linha saiu, a reposição tinha de ter sido contada: `reposicoes_da_cura` iria a **15** e `ultima_reposicao` carimbaria o mesmo `$agora` da leitura no chão, o que daria `reposto_depois: true` pelo `>=` que a própria 14-c escreveu de propósito. **Saiu a linha e não subiu o número.**

**A ÂNCORA DA SÉRIE, para ninguém reler isto como "sempre foi 14":** a passada de 29/12 às 19h22Z leu **14** com o episódio **21** aberto, e a de 28/12 às 14h2xZ leu **13** com o episódio 19 — ou seja, o 13 → 14 é da cura das 11h45 de 29/12, e a das 20h14 não aparece em lugar nenhum do contador. São **22 episódios para 14 reposições**.

**O QUE A ILHA NÃO TEM HOJE POR CAUSA DISSO, e é o que faz disto defeito e não curiosidade:** o chamado na HostGator se sustenta no contador (29.4-c), e o contador passa a dizer que a porta caiu 22 vezes e foi reposta 14 — quando pelo menos uma das oito diferenças TEM linha de sucesso no log. **Pior: `reposto_depois: false` num episódio que foi curado é a mesma assinatura do episódio em que a cura FALHOU**, e as duas coisas pedem conserto diferente (20.5). O contador existe justamente porque a janela de 40 linhas do log rola (20.13); se ele também não guarda a reposição, não sobra nenhuma cópia do fato.

**A CAUSA NÃO ESTÁ MEDIDA, E ISSO VAI DITO EM VEZ DE PREENCHIDO COM A HIPÓTESE MAIS BONITA.** O que foi lido no código desta passada: as duas funções existem no mesmo arquivo (logo `function_exists` não as nega no `wp_loaded`), `marcar_reposicao` é pura e soma 1, e `porta_estado()` relê a option. **A hipótese que o dado comporta — e ela é hipótese, com o nome de hipótese:** perda de escrita por concorrência. `porta_observar()` e `marcar_reposicao()` são dois `update_option` de leitura-modificação-escrita sem trava, na MESMA requisição, e queda de porta é exatamente o minuto em que muitas requisições chegam juntas na mesma origem — uma segunda requisição que tenha lido a option antes do segundo `update_option` da primeira sobrescreve a reposição e deixa `ultima_no_chao` à frente dela. **O que distinguiria:** `duracao_minima_s: 0` com `leituras_no_chao` subindo **2** entre 19h22Z e agora é compatível com duas leituras no mesmo segundo, e também com uma leitura no episódio 21 e outra no 22 — o dado de hoje **não separa as duas**, e por isso nenhuma das duas é afirmada aqui.

**POR QUE NÃO FOI CONSERTADO NESTA PASSADA, e é regra e não preguiça:** a passada fechou o despacho NORMAL de 29/12 (a fatia reservada da data de código) e entregou no ar; abrir um segundo conserto de encanamento, em cima de uma causa **não medida**, é a deriva que a **31.3** existe para impedir, e a **20.5** já diz o preço de consertar pelo motivo errado. **Medição não espera conserto para ser escrita:** o número está aqui, com data, com as duas leituras e com a linha do log.

**pronto quando:** o contador e o log pararem de discordar sobre a mesma cura — ou porque a reposição passou a ser contada no mesmo gesto em que a linha é escrita (um `update_option` só no caminho do sucesso, em vez de dois), ou porque a causa foi medida e é outra, e aí a decisão vai escrita com ela ao lado; **com o mundo fabricado em `ferramentas/teste-cura-da-porta.php`** — a cura repõe e o contador tem de sair com `reposicoes` + 1 **e** `reposto_depois: true` na MESMA requisição, mais o mundo em que uma segunda leitura no chão chega depois e **não** apaga a reposição já contada; e a régua velha refeita ao lado, obrigada a discordar (20.8). **E o espelho que tem de continuar passando:** o ramo do FRACASSO (o `flush` rodou e o bloco não voltou) segue **sem** marcar reposição e com o episódio aberto — essa distinção é a 14-c inteira e não pode ser perdida no conserto.

**ONDE CONFERIR SEM TOKEN:** `https://rodametria.com.br/wp-json/rodametria/v1/casca` → `porta.quedas`, e o log de `https://rodametria.com.br/wp-json/rodametria/v1/status`. **A linha de 20h14 pode já ter rolado para fora da janela de 15 quando alguém ler isto** — ela está copiada acima, e é essa a razão de ela estar copiada (20.13 e 29.4-c).

---

### ~~prioridade NORMAL — Fundação da RODAMETRIA — O GRÃO FINO DA DATA DO CÓDIGO NÃO TEM CATEGORIA PARA CÓDIGO QUE NÃO DESENHA PÁGINA NENHUMA: O CONSERTO DE HOJE MEXEU NA CURA DA PORTA — ENCANAMENTO PURO — E MOVEU A DATA DE CÓDIGO DAS 12 DE 12 PÁGINAS~~ (medido em 29/12/2026 às 19h4xZ, pela própria passada que o causou) — **FECHADO EM 30/12/2026 ÀS 10h16Z–11hxxZ PELA FUNDAÇÃO, NA SAÍDA (a), CONFERIDO NO AR PELA 18.4 NA REVISÃO 261 — E O CONSERTO QUASE PUBLICOU A MENTIRA UMA ÚLTIMA VEZ, PORQUE MARCAR UMA FATIA MOVE O SHA DO BALDE `compartilhado` SEM MOVER UMA LINHA DE CÓDIGO**

**A SAÍDA ESCOLHIDA É A (a) — a fatia de nome reservado `nenhuma`**, com a causa, a recusa das outras duas e a guarda escritas em `regras/fatias_de_codigo.py`, que é onde a marca mora. A (b) foi recusada porque troca o padrão seguro pelo arriscado (esquecer de marcar passaria a publicar data **velha**, o lado caro do erro pela 20.15); a (c) porque exige um instrumento que liga byte servido a trecho de PHP, e a **31.2** só o autorizaria ao lado deste conserto se não houvesse saída mais barata — e há.

**O CUSTO DA (a) QUE O PRÓPRIO DESPACHO NOMEOU — "marca humana envelhece, e o erro é SILENCIOSO" — FOI ATACADO COM UMA GUARDA, NÃO COM UMA PROMESSA.** A regra do vazamento **ao contrário**: identificador definido FORA de toda fatia e citado **só** dentro da `nenhuma` REPROVA, com o nome e a linha — porque encanamento largado no balde `compartilhado` é exatamente o esquecimento que o despacho previu. **Medido antes de virar código:** dos **72** identificadores definidos fora da região do encanamento desta casca, **ZERO** cai na regra; e dos **29** definidos dentro dela, **ZERO** vaza para fora pela regra de sempre, que não precisou de exceção. A única exceção que a `nenhuma` carrega é a do gancho sem guarda de slug, e a causa é o que ela afirma: gancho de encanamento não tem página para guardar.

**O SEGUNDO DEFEITO, PEGO ANTES DO AR NO DIA EM QUE ELE SAIRIA, e ele vale escrito porque é a cara do conserto que se morde:** marcar uma fatia tira código do balde `compartilhado` — logo o `codigo_sha256` dele muda **sem que uma linha de código mude** —, e `atualizar-manifest.py` dava `mudou_em = hoje()` a toda parte conhecida cujo sha trocasse. Sem conserto, o conserto publicaria **2026-12-30** nas 12 de 12. **Por que não apareceu em 18/12, quando a fatia `inicio` nasceu:** naquele dia `partes` não existia, então TODA parte era nova e TODA parte passou pela arqueologia. A regra nova é uma pergunta só: **o CÓDIGO do arquivo inteiro mudou em relação ao `HEAD`?** (comentário e `*_VERSAO` fora, pela mesma `codigo_que_desenha()`). Se não mudou, o que mudou foi a PARTIÇÃO e cada parte volta a ser datada pela **arqueologia do git**. Medido: `compartilhado` **2026-12-29 → 2026-12-08**, `nenhuma` (nova) **→ 2026-12-29**, `inicio` intacta em **2026-12-17**. *(O erro que esta regra pode cometer vai dito e é do lado seguro: quem marcar fatia **e** mexer no código no mesmo commit cai no `hoje()`, que é data mais nova que a verdade.)*

**O NÚMERO DO `pronto quando`, CONFERIDO NO AR PELA 18.4.** No `datas-de-codigo.json`: as **12 de 12** páginas saíram de `2026-12-29` para a data que têm (12-08, 12-17, 12-18 e 12-28) — **zero** página carrega a data do encanamento. No **HTML servido**, com quebra de cache **e** sem ela (que é a leitura do visitante anônimo): `/sobre/`, `/privacidade/`, `/contato/` e `/divulgacao-de-afiliados/` publicam `"dateModified":"2026-12-08"`, onde publicavam `2026-12-29`. O censo das 12: 4 em 12-08, 1 em 12-17 (`/para-lojas/`), 1 em 12-18 (a home), 6 em 12-29 **pelo lado do DADO** (a recoleta de 29/12), e **nenhuma em 12-30**.

**O MUNDO DE HOJE FABRICADO, como o despacho pediu, e a régua velha obrigada a discordar (20.8).** `teste-datas-de-codigo.py` de **47 para 58** afirmações: a casca de 29/12 com `partes = {compartilhado 12-08, inicio 12-17, nenhuma 12-29}` move **0 de 3** páginas; a **mesma** casca com o encanamento dentro do `compartilhado` — a forma de ontem — move **3 de 3**. **E os dois espelhos que têm de continuar passando, os dois medidos:** mudança na fatia de PÁGINA move só a página dela, e mudança no `compartilhado` que **desenha de fato** move todas — senão o conserto publica data velha, que é o risco que o próprio despacho nomeou. `teste-fatias-de-codigo.py` de **27 para 42**, com o mundo do encanamento fabricado e os quatro lados da regra (o mesmo gancho passa como `nenhuma` e reprova como `inicio`; balde errado reprova; citado dos dois lados passa; vazamento de dentro para fora segue reprovando).

**VERDE, MEDIDO AGORA:** casca **1.46.0 → 1.46.1** no ar, `/status` **261** = `manifest.json` **261**, `versao_sync 1.1.5`, **10 aplicado(s) contra 10 linhas de item e as 10 dizendo `ok`** (20.10: 10 − 10 = 0), entre elas `snippets/rodametria-casca: ok (snippet #6 atualizado)`. **12 de 12** URLs do sitemap servido em 200, as três portas da 29.2 com o content-type certo, caminho virgem em **404 na página da própria ilha** (zero byte de HostGator). Os três portões de ar APROVADOS: `conferir-no-ar.py`, `conferir-institucional-no-ar.py` **261/0**, `conferir-produto-no-ar.py` **1321/0**. **Pixel da 32.5 REMEDIDO e não deduzido** (o portão recusou o rastro de 257 porque os bytes da casca mudaram): **APROVADO 12 de 12** a 390 px, pior caixa **405** de 700, pior compra **1.367** de 1.400, 12 de 12 com as 4 fontes do DESIGN — **nenhuma página moveu um pixel**, que é a medição que mudança só de comentário tem de produzir.

~~**O texto original segue abaixo pela 28.4, porque é a medição que pagou o conserto.**~~

### ~~o texto original, de 29/12/2026 às 19h4xZ~~

**O DEFEITO, medido antes e depois no `datas-de-codigo.json` e não suposto.** O conserto desta passada (a leitura rasgada da cura da porta, casca 1.45.3 → 1.46.0) não toca um byte de página: é o gancho `wp_loaded`, o contador da porta e o retrato de `/casca`. **E as 12 de 12 páginas trocaram de data de código** — `autonomia-patinete-eletrico`, `contato`, `divulgacao-de-afiliados`, `privacidade` e `sobre` de **2026-12-08** para **2026-12-29**; `bicicleta-eletrica`, `moto-eletrica`, `para-lojas`, `patinete-eletrico` e `veiculos` de **2026-12-17**; `inicio` de **2026-12-18**; `peso-maximo-patinete-eletrico` de **2026-12-28**.

**E ISSO CHEGOU À TELA, em pelo menos QUATRO páginas, contado e não estimado.** O `dateModified` servido é o MAIS RECENTE entre os bancos de que a página é feita e o código que a desenha. Para as institucionais o banco é `rodametria-institucional`, cujo `mudou_em` no manifest de ontem era **2026-11-23**: logo `/sobre/`, `/privacidade/`, `/contato/` e `/divulgacao-de-afiliados/` publicavam **2026-12-08** e publicam **2026-12-29** desde a revisão 257, medido no HTML servido. **Nenhum byte de dado nem de desenho dessas quatro mudou hoje. O único byte que mudou é a declaração de que mudaram.** As outras oito já publicavam 29/12 pelo lado do dado (recoleta da manhã), então nelas o movimento do código não alcançou a tela **hoje** — e alcançaria em qualquer dia sem recoleta.

**É A MESMA FRASE DO DESPACHO DE 17/12, COM O DOBRO DO TAMANHO E OUTRA CAUSA.** Aquele dizia *"6 páginas foram ao ar declarando que mudaram, e o único byte delas que mudou foi a própria declaração"*, e foi fechado em 18/12 com o grão fino da `regras/fatias_de_codigo.py`. **O grão fino resolveu a divergência ENTRE páginas e não a categoria de código que não desenha página alguma:** a fatia é nomeada por **slug de página servida** — `gerar-datas-de-codigo.py` reprova marca cujo nome não é slug que o item renderiza —, e o padrão de código não marcado é `compartilhado`, que data **toda** página do `renderiza`. A casca declara `renderiza: ["*"]`, que é verdade e é a declaração mais honesta que ela pode fazer. **Não há onde pôr a cura da porta: ela não renderiza nada, e `compartilhado` é o único balde que sobra.**

**O QUE O PRÓPRIO CABEÇALHO DO `fatias_de_codigo.py` NOMEIA E O QUE ELE NÃO NOMEIA:** ele mede e descarta o **comentário** (*"se comentário datasse pagina, o ato de marcar a fatia da home já publicaria..."*) e a **versão** (*"declaração SOBRE o arquivo, e ela não desenha página nenhuma"*) — as duas pelo mesmo argumento que este despacho estende. **O terceiro caso não está lá:** código executável que não desenha página nenhuma. A versão foi tirada por ser declaração; a cura da porta é código de verdade, roda em toda requisição, e mesmo assim não põe um byte na tela.

**O CUSTO, e ele é o da 20.15 com o sinal invertido.** O produto desta ilha é frescor de preço. Página institucional que diz "mudei hoje" toda vez que o encanamento muda ensina o rastreador a não acreditar na data — e a data é justamente o sinal que as páginas de vitrine precisam que ele leia. É a **20.5** aplicada ao `dateModified`: *"sinal que reprova pelo motivo errado é o caminho mais curto para alguém passar a ignorá-lo"*.

**POR QUE NÃO FOI CONSERTADO NA PASSADA QUE O ACHOU, e isto é regra e não preguiça:** a **34.2** proíbe a passada travada de parir mecanismo, e esta não estava travada — ela entregou o conserto da cura. Mas construir uma categoria nova no sistema de datação é a **segunda** obra do dia, e a **31.3** existe para impedir exatamente a deriva de consertar o defeito e sair ampliando a bancada em cima. **Medição não espera conserto para ser escrita:** o número está aqui, com data e com as quatro URLs.

**pronto quando:** o `datas-de-codigo.json` deixar de mover a data de uma página por mudança em código que aquela página não serve — com a decisão escrita entre as saídas abaixo, a causa ao lado, e **o mundo de HOJE fabricado no `teste-datas-de-codigo.py`** (casca cuja única mudança é a cura da porta: a forma de hoje move **12 de 12**, a nova tem de mover **0 de 12**), mais a régua velha refeita ao lado e obrigada a discordar (20.8). **E o espelho, que tem de continuar passando:** mudança no código que desenha DE FATO — a caixa do molde, o cartão de compra, a barra fixa — segue movendo as páginas que ela desenha, senão o conserto publica data VELHA, que é o defeito que a 20.15 existe para impedir e o risco que o próprio cabeçalho do `fatias_de_codigo.py` nomeia como o custo da saída (a).

As três saídas, com o custo de cada uma na mesa, e **nenhuma é escolhida aqui**:

**(a) UMA FATIA DE NOME RESERVADO, do tipo `rodametria:fatia nenhuma`,** marcando os trechos que não desenham página — hoje a seção da cura da porta, o contador, o retrato de `/casca` e o Sync. *Custo:* é marca humana e marca humana envelhece — trecho novo de encanamento nasce **não marcado**, logo compartilhado, logo datando tudo de novo, e o erro é **silencioso**. A regra do vazamento já existente ajuda, mas ela cobra o contrário (identificador de fatia citado fora dela), não "isto devia estar marcado".

**(b) INVERTER O PADRÃO: só data página o código que estiver DENTRO de uma fatia nomeada por slug,** e código não marcado não data nada. *Custo:* é a troca do padrão seguro pelo padrão arriscado — o cabeçalho do `fatias_de_codigo.py` escolheu "não marcar nada devolve o comportamento antigo" **de propósito**, e esta saída faz esquecer de marcar publicar data **velha**, que é o lado caro do erro.

**(c) MEDIR O ALCANCE EM VEZ DE DECLARÁ-LO:** derivar, do próprio HTML servido, quais funções da casca produzem bytes em cada página, e datar por aí. *Custo:* é a mais cara e a única que não envelhece, e hoje esta ilha não tem instrumento que ligue byte servido a trecho de PHP — precisaria nascer um, e a 31.2 só o autoriza com defeito medido no ar, que é este.

---

### prioridade NORMAL — Fundação das TRÊS ilhas irmãs — **O `conferir-no-ar.py` DAS TRÊS IRMÃS MORRE NUM `IndexError` EXATAMENTE NO DIA EM QUE A PORTA CAI — O PORTÃO DA PORTA ENTRA PELA PORTA CAÍDA** (medido na rodametria em 29/12/2026 às 10h4xZ–11h4xZ, no vigésimo episódio desta raiz, e consertado lá no commit `dd1ac5f`)

**POR QUE ESTE DESPACHO ESTÁ AQUI E NÃO É NOVO: ELE FOI ABERTO ÀS 11h58Z DE 29/12 DENTRO DO CORPO DO DESPACHO ALTA DE 17/11, ONDE NENHUM LEITOR O ACHA.** Promovido a `###` às 13h4xZ do mesmo dia, pela execução seguinte. O texto original fica de pé lá pela 28.4 — é a medição que o pagou — com um ponteiro para cá.

**O DEFEITO, medido no mundo real e não fabricado.** Com `/wp-sitemap-posts-page-1.xml` em 404, `caminhos_sitemap` sai `[]`, os `for` que vêm depois **não fazem afirmação nenhuma** (lista vazia não itera, e passar sem medir é pior que reprovar) e `caminhos_sitemap[-1]` estoura. `afirma()` acumula **calado** e quem imprime é o `encerrar()`, que a exceção nunca alcança. **E na rodametria `diagnostico_da_porta()` — a função escrita para nomear essa queda — é chamada 440 linhas DEPOIS do estouro.** No único dia em que o portão era a única coisa que importava, ele devolveu um `Traceback` que não nomeia porta, nem 404, nem conserto. É a **29.1** um andar acima.

**QUE A FORMA ESTÁ NAS TRÊS, verificado por leitura e não suposto:** `aquametria`, `clubedomosaico` e `robometria` têm `conferir-no-ar.py` com a mesma forma — lista de URLs tirada do sitemap **servido** e cobranças em `for` sobre ela. **E as três têm porta que já caiu:** a clubedomosaico passou nove dias fora do ar em setembro, a robometria caiu três vezes na raiz, e a aquametria é a única das quatro que segue **sem a cura e sem o contador** (11ª leitura igual na ronda de 28/12).

**pronto quando:** o `conferir-no-ar.py` de cada irmã **parar e nomear a causa** quando o sitemap servido vier vazio ou fora de 200, com a função pura e o autoteste cobrando os três mundos (200 com URL segue · 404 para · 200 sem `<loc>` para) **e** a régua velha refeita ao lado e obrigada a discordar (20.8); e com a linha em `dados/consertos.md` daquela ilha dizendo a revisão em que entrou. *A implementação de referência é `ferramentas/conferir-no-ar.py` da rodametria, commit `dd1ac5f`: `veredito_do_sitemap_servido()` (função pura), a parada nomeada no lugar certo com o diagnóstico da porta, e `retrato_da_porta_por_rest()` como dono único da leitura do `/casca` (20.7). Autoteste 185 → 192 afirmações.*

---

### prioridade NORMAL — Fundação da CLUBEDOMOSAICO — **COPIAR A SEÇÃO 14-c (O CONTADOR DE QUEDAS DA PORTA) PARA A OUTRA ILHA QUE TEM A CURA — E COM ELA VEM UMA DÍVIDA QUE A 29.4 JÁ REGISTRAVA LÁ: A CHECAGEM DA TRAVA 3 MORA DEPOIS DO REPARO, E O COMENTÁRIO PROMETE O CONTRÁRIO** (medido na rodametria em 24/12/2026 às 10h4xZ, na passada que escreveu a 14-c)

**POR QUE ESTE DESPACHO ESTÁ AQUI E NÃO É NOVO: ELE FOI ABERTO ÀS 11h00Z DE 24/12 DENTRO DO CORPO DO DESPACHO ALTA DE 17/11, E FICOU CINCO DIAS INVISÍVEL.** Promovido a `###` às 13h4xZ de 29/12/2026 pela execução que o achou medindo o próprio canal. O texto original fica de pé lá pela 28.4, com um ponteiro para cá.

A seção 3 proíbe a execução que fez a 14-c de editar arquivo de ilha que ela não reservou, e a **29.4-c** do contrato manda toda ilha com a cura copiar a seção e o portão. **Quem reservar a clubedomosaico faz isso** — e herda com ela a dívida: lá a checagem da trava 3 mora **depois** do `reparar_rotas()`, e o comentário promete que *"a cura NÃO acontece"* quando não há log — **o código cura e a prosa diz que não**.

**pronto quando:** o `/casca` daquela ilha servir `porta.quedas` **sem token**, com o portão dela cobrando o MUNDO K e as três mutações novas, e a linha em `dados/consertos.md` dela dizendo a revisão em que entrou. *(A clubedomosaico seguia sem rota `/casca` na ronda de 28/12 — `rest_no_route` —, logo sem contador: isso é parte do mesmo item, não um impedimento a ele.)*

---

### ~~prioridade NORMAL — Fundação da RODAMETRIA — A LEITORA DE CITAÇÃO DO PORTÃO DE AFIRMAÇÃO DE TELA LÊ UM SÓ DOS DOIS LUGARES ONDE A COLHEITA GRAVA TÍTULO DE ANÚNCIO, E POR ISSO ELA JULGA PALAVRA DA LOJA COMO AFIRMAÇÃO DA ILHA~~ (medido em 24/12/2026 às 10h4xZ, na recoleta semanal desta ilha) — **FECHADO EM 25/12/2026 ÀS 19h17Z–19h32Z PELA FUNDAÇÃO, NAS DUAS METADES DO "PRONTO QUANDO" — E A HIPÓTESE DAS TRÊS IRMÃS FOI MEDIDA E É FALSA HOJE: A LEITORA SÓ EXISTE NESTA ILHA**

**AS DUAS CONTAGENS QUE O DESPACHO PEDE, antes e depois, no mesmo comando:** `teste-afirmacao-de-tela.py` fechava **REPROVADO — 5.141 afirmações, 1 falha**, e fecha **APROVADO — 5.135 afirmações, 0 falha**. O autoteste fechava **REPROVADO — 114 mundos, 1 falha** (`13-d`, que cobra os dois títulos do mundo 13 na colheita de verdade e caiu pela MESMA causa, porque um deles tinha ido para o bloco perdido) e fecha **APROVADO — 119 mundos, 0 falha**. **A bancada inteira desta ilha fecha verde pela primeira vez desde 24/12: 92 portões, 0 falha, APROVADO** — este era o único vermelho.

**AS SEIS AFIRMAÇÕES QUE SUMIRAM NÃO SÃO COBERTURA PERDIDA, e a 20.13 já diz por quê:** elas eram as medições de tela dos **3** títulos que agora são reconhecidos como citação (2 na bicicleta, 1 na moto), e afirmação por evento desaparece com o evento. A leitora foi de **132** para **135** títulos colhidos, com **zero** perdido — contado no banco e não estimado.

**O CONSERTO PERGUNTA AO DADO E NÃO NOMEIA O BLOCO, que é o que o `pronto quando` exigia:** `titulos_de_anuncio()` desce o arquivo inteiro e colhe `titulo` de todo elemento de **toda lista chamada `anuncios`**, em qualquer profundidade — a chave é que diz a natureza, nunca o nome do bloco que a contém. `titulos_colhidos()` virou só a casca que lê o disco e chama esta, para a bateria poder fabricar banco sem tocar arquivo e a leitora continuar sendo **uma** (20.7).

**O MUNDO 14 DA BATERIA, com as cinco afirmações que o despacho pediu e mais uma:** **14-a** a leitora de 24/12 refeita ao lado da nova, e as duas **discordam** no título que mora só no bloco perdido (a conta da 20.8: autoteste em que a velha e a nova concordam não mede conserto nenhum); **14-b** o mundo que **tem de passar** — o título colhido só no segundo lugar reprova nas duas ocorrências (`nome` e `alt`) com a leitora velha e passa com a nova; **14-c** o **espelho**, que tem de reprovar — frase NOSSA com a mesma promessa, no mesmo mundo e com a mesma colheita, segue reprovando sozinha; **14-d** banco com um **terceiro** lugar, de nome que ninguém escreveu na régua, é colhido igual; **14-e** o segundo lugar existe no banco de **verdade** hoje, e no dia em que a recoleta parar de perder veredito esta afirmação cai junto, que é a leitura certa.

**AS DUAS MUTAÇÕES QUE PROVAM QUE A BATERIA MORDE, rodadas antes do commit e as duas revertidas:** (1) leitora cega de novo → **6 falhas** (`13-d` e as cinco do 14); (2) **o conserto que envelhece** — nomear `vereditos_perdidos_na_recoleta` numa lista escrita na régua → o portão do repositório fecha **APROVADO com 5.135 afirmações, idêntico ao certo**, e só o **14-d** o reprova. A segunda é a que vale: sem ela, o conserto que morre no dia em que o coletor gravar um terceiro lugar passaria por bom.

**A HIPÓTESE DAS IRMÃS, MEDIDA E NÃO HERDADA (a última frase do parágrafo da causa dizia que `clubedomosaico`, `robometria` e `aquametria` podem ter a mesma forma):** `git grep` hoje nas quatro ilhas — `titulos_colhidos` aparece **só** na rodametria, e `vereditos_perdidos_na_recoleta` aparece em **quatro arquivos, os quatro desta ilha**. A clubedomosaico é a única irmã com `anuncios-por-consulta.json` (16 listas `anuncios`) e **não tem o bloco perdido**, porque o coletor dela não o grava. **Logo não há despacho de irmã a abrir hoje** — e, pela 25.11, a forma pode aparecer lá no dia em que a quarentena delas passar a perder veredito, que é quando esta leitora precisa ser copiada.

**NADA FOI AO AR, e vai dito aqui porque a 31.1 obriga:** o conserto é de portão, nenhum arquivo de publicação foi tocado, a revisão segue **249** = `manifest.json` **249**. A 31.3 não trava este conserto: a fila de construção desta ilha foi relida no dado nesta passada e está **vazia até 29/12**, e o único item aberto no `PROMPT.md` é o **item 1** do despacho de hoje, que é **gesto** (sessão da Shopee no Chrome do Raphael) e não é item de conteúdo, CTR ou página pelo nome do produto.

### ~~o texto original, de 24/12/2026 às 10h4xZ~~

**O QUE FOI MEDIDO, e é um falso positivo da própria bancada (31.4), não defeito no ar.** `ferramentas/teste-afirmacao-de-tela.py` fechou **REPROVADO — 4.769 afirmações, 1 falha**, e a falha é esta linha:

```
anuncios-por-consulta.json/consultas[1]/vereditos_perdidos_na_recoleta/anuncios[0]/titulo:
Scooter (Bike) Elétrica Foston X15 Max (X13 EX) 1000w 32km/h Moto Elétrica Adulto Bateria Litio Painel Led - SEM CNH
```

**`SEM CNH` ali é palavra da LOJA, e o portão existe justamente para separar as duas naturezas.** O próprio comentário dele, de 16/11/2026, escreve a régua com todas as letras: *"A RÉGUA PERGUNTA AO DADO, E NÃO A UMA LISTA ESCRITA NELA: citação é a cadeia que aparece, IDÊNTICA, como título de anúncio COLHIDO em `dados/anuncios-por-consulta.json`"*. A régua está certa; **a leitora que a alimenta é que lê menos do que o arquivo tem.**

**A CAUSA, LIDA NO CÓDIGO E NO DADO, NÃO SUPOSTA.** `titulos_colhidos()` varre **só** `consultas[*].anuncios[*].titulo`. E `coletar-por-consulta.py` grava título colhido em **mais um lugar do mesmo arquivo**: `consultas[*].vereditos_perdidos_na_recoleta.anuncios[*].titulo` — anúncio que tinha veredito de teste de vida (25.4) no bloco anterior e saiu da colheita de hoje. Medido no banco desta passada: as **três** consultas trazem esse bloco, com **2, 1 e 2** anúncios. Os campos ao lado provam a natureza — `vida_lida_em`, `vida_veredito`, `vida_lida_por`, `saiu_na_recoleta_de` — e `clubedomosaico`, `robometria` e `aquametria` podem ter a mesma forma, porque a quarentena da 25.11 é das quatro.

**POR QUE ELE NÃO FOI CONSERTADO NA PASSADA QUE O ACHOU, e isto é regra e não preguiça:** a **31.3** proíbe ampliar portão que já existe enquanto a ilha tiver item de conteúdo aberto, e o **item 2 do despacho da Sentinela de 23/12** (colher `carga_max_kg` para 5 de 17 registros) está aberto no `PROMPT.md` desta ilha. Pela **31.4**, portão que reprova por motivo interno **não trava desembarque**: a revisão 240 foi ao ar com esta falha registrada no `REGISTRO.md` e no commit.

**E ELE VOLTA A REPROVAR EM TODA RECOLETA QUE PERDER UM VEREDITO**, que é o que torna isto despacho e não nota: enquanto a leitora não alcançar o segundo lugar, o portão mais caro desta ilha fecha vermelho pelo motivo errado — e a **20.5** já nomeou o custo disso (*"portão que reprova pelo motivo errado é o caminho mais curto para alguém passar a ignorá-lo"*).

**pronto quando:** `titulos_colhidos()` colher o título de anúncio de **qualquer** lista `anuncios` de `dados/anuncios-por-consulta.json`, em qualquer profundidade — perguntando ao dado e **não** nomeando `vereditos_perdidos_na_recoleta` numa lista escrita na régua, que é o conserto que envelhece no dia em que o coletor gravar um terceiro lugar —, **E** a bateria do próprio portão ganhar um mundo fabricado com título colhido só nesse segundo lugar, que **tem** de passar, mais o espelho dele: frase NOSSA com a mesma promessa, que **tem** de reprovar. *Quem fechar roda `teste-afirmacao-de-tela.py` antes e depois e diz as duas contagens.*

### ~~prioridade NORMAL — Fundação ou ronda da RODAMETRIA — A HOME É SERVIDA EM DOIS HOSTS DESDE HOJE: `www.rodametria.com.br/` RESPONDE 200 ONDE RESPONDIA 301, E SÓ A RAIZ~~ (medido em 18/12/2026 às 16h2xZ, pela conferência de rede da 20.2) — **FECHADO NA MESMA NOITE, ÀS 19h16Z–19h5xZ, PELA FUNDAÇÃO, NOS TRÊS "PRONTO QUANDO" — E A MEDIÇÃO DESMENTE A ÚLTIMA ORAÇÃO DO TÍTULO: NÃO É SÓ A RAIZ, SÃO AS 12 DE 12, E A CLASSE SE ESPALHA POR VISITA**

**(a) A CAUSA, MEDIDA E NÃO SUPOSTA — E ELA TEM NOME NO PRÓPRIO HTML.** A camada é o **Endurance Page Cache**, o mesmo que `rodametria_casca_purgar_cache()` já esvazia: as páginas dos dois hosts terminam em `<!--Generated by Endurance Page Cache-->`, `wp-content/endurance-page-cache/` responde **403** (existe) contra **404** de `wp-content/cache/` (controle, não existe). **Quem manda o `www` para o apex é o PHP, não o `.htaccess`:** página interna no apex vinha com o cabeçalho `Link:` do WordPress e `Cache-Control: no-cache, must-revalidate, max-age=0, no-store, private` — PHP rodando — e a mesma página no `www` respondia **301**; a home vinha com `Cache-Control: max-age=7200`, `Accept-Ranges: bytes`, `Last-Modified` e **sem** `Link:` — arquivo estático servido pelo Apache antes do PHP. **E a regra casa por CAMINHO, não por host**, o que se prova por três medições independentes: (1) `md5` do corpo idêntico nos dois hosts (`fffea73f…`), com `Content-Length: 128244` igual; (2) `www/?v=<agora>` responde **301** e `www/` sem query responde **200** — query com `=` não casa a regra e cai no PHP, que redireciona; (3) `www/robots.txt` e `www/wp-sitemap.xml` seguem em **301**, porque são servidos pelo PHP e não têm arquivo de cache.

**A CORREÇÃO DO TAMANHO DA CLASSE, e ela é o achado desta passada: "só a raiz" era verdade por um minuto, não por desenho.** `/sobre/` respondeu **301** no `www` às **19h18:30Z** e **200** às **19h21:5xZ** — e o `Last-Modified` do arquivo é **19:21:51Z**, o segundo exato do GET que esta execução fez no **apex**. **O cache aquece por visita, e serve a visita de qualquer um**, inclusive a do rastreador. Na varredura das 19h2xZ foram **12 de 12** URLs do sitemap em **200** no `www`. A conta do despacho — *"o custo é duplicata de uma URL"* — era de uma fotografia, não da classe.

**(b) A DECISÃO, COM NÚMERO, E ELA É A SEGUNDA SAÍDA QUE O PRÓPRIO DESPACHO OFERECIA: 200 COM A CANÔNICA CERTA FICA, E O MOTIVO NÃO É CONVENIÊNCIA.** Das 12 URLs servidas no `www`: **12** declaram `<link rel="canonical">` para o apex, **12** trazem `og:url` e todos os `@id`/`url` do JSON-LD no apex, e **zero** nomeiam o host alternativo no corpo (contado com `grep -c`, 0 em 12). O `www` não está em sitemap nenhum, nenhuma página liga para ele, e `www/robots.txt` responde 301 para o do apex. **E o 301 não é reponível do repositório:** o PHP não roda na requisição que serve o arquivo de cache, então nenhuma linha de snippet alcança essa resposta — as duas rotas que restam são `.htaccess` acima do bloco do cache e o nível do cache no painel do hospedeiro, as duas gesto fora desta nuvem. **Pela 34.5 isto NÃO entra na lista ALTA do Raphael:** pedir um gesto por uma duplicata que a canônica já consolida nas 12 de 12 é o ruído que aquela seção existe para impedir. *(O que reabre: a leitura semanal achar URL de `www` indexada no Search Console, ou o portão da (c) reprovar.)* E ninguém tocou `.htaccess`, como o despacho mandava.

**(c) O `www` ENTROU NA VARREDURA, E ELE AGORA É AFIRMAÇÃO — NÃO NÚMERO DE RELATÓRIO.** `ferramentas/conferir-no-ar.py` ganhou `veredito_do_host_alternativo()`, função **pura**, e um bloco `1-bis` que lê, **no host alternativo**, as três portas da 29.2 mais **todas** as URLs do sitemap servido (lista tirada do sitemap, nunca escrita à mão: URL nova entra na cobrança no dia em que entra no sitemap). A régua cobra **ou** 301 para o mesmo caminho no apex, **ou** 200 com a canônica no apex e sem um byte que nomeie o `www`; qualquer outra coisa reprova. **A leitura é sem quebra de cache, e isso é o miolo do portão:** `buscar()` põe `?v=<agora>` por padrão, e com a query o `www` responde 301 **sempre** — um portão que medisse o `www` com quebra de cache aprovaria um site duplicado sem nunca o ver. **`--autoteste`: 185 afirmações, 0 falha**, com **nove** mundos fabricados para esta função, entre eles os três desfechos que o ar não entrega hoje (200 com canônica apontando para o próprio `www`, 200 com HTML e sem canônica, e 200 com canônica certa e o `www` nomeado no corpo).

**O QUE ESTE FECHO NÃO MEDIU, dito pela 20.8 para ninguém ler como completo:** o conteúdo do `.htaccess` — o token desta ilha não está no repositório, a rota `/rotas` que o leria exige o token, e o despacho proibia palpite ali; o que está escrito acima sobre a regra de reescrita é inferido **da resposta HTTP**, não do arquivo. E `/wp-json/` responde **200** no `www` por outra causa, medida: REST não faz canonicalização de host, e ele declara `X-Robots-Tag: noindex` com `"url"` e `"home"` no apex — não é página e não disputa índice.


**O QUE FOI MEDIDO, em uma linha de comando e não suposto.** A conferência de rede obrigatória da 20.2 devolveu `200` em **três de três** passadas no apex — e **também `200` em três de três** em `https://www.rodametria.com.br/`, onde a execução das **13h16Z do mesmo dia** mediu **301 em três de três**. A mudança é de hoje, nas três horas entre as duas passadas.

**NÃO É A PORTA CAINDO (29), E ISSO ESTÁ MEDIDO ANTES DE QUALQUER ALARME:**

- os dois hosts servem **o mesmo arquivo**: `Content-Length: 128244` e `Last-Modified: Fri, 18 Dec 2026 15:18:44 GMT` idênticos, `Server: Apache`, `Cache-Control: max-age=7200`;
- a **canônica dos dois** é `<link rel="canonical" href="https://rodametria.com.br/" />`, então o Google consolida no apex;
- **só a raiz**: `www…/veiculos/patinete-eletrico/` e `www…/wp-sitemap.xml` seguem em **301**;
- `http://` segue em **301 para o apex em https** nos dois hosts.

**A ASSINATURA É DE CACHE ESTÁTICO CASADO POR CAMINHO E NÃO POR HOST:** existe um arquivo de cache da home, gerado às **15:18:44Z** — o minuto em que a ronda de hoje fechou (`ultima_ronda: 2026-12-18T15:18Z`) —, e a requisição do `www` o alcança **antes** da regra que redireciona. Páginas internas não têm esse arquivo e por isso continuam redirecionando.

**POR QUE É NORMAL E NÃO ALTA:** nenhuma URL do sitemap mudou de código, nenhuma página perdeu byte, e a canônica manda o índice para o apex. O custo é duplicata de **uma** URL, com a canônica do lado certo.

**pronto quando:** (a) a causa estiver **medida** e não suposta — qual camada serve o arquivo de cache e por que ela casa por caminho (e não `AllowOverride`, que a 29 já mediu e descartou nesta raiz); (b) `www.rodametria.com.br/` voltar a **301** para o apex, ou ficar escrito, com número, por que 200 com canônica certa é aceitável nesta raiz; e (c) a medição do `www` entrar na varredura das três portas da **29.2**, que hoje não olha o host alternativo — foi por isso que uma mudança de hoje só apareceu porque a 20.2 é feita com os dois endereços. *Quem fechar não toca `.htaccess` por palpite: o token desta ilha não está no repositório e a série de quedas da porta desta raiz está em `ilhas/rodametria/dados/serie-da-porta-2026-11-17.md`.*

---

### prioridade NORMAL — Fundação das TRÊS ilhas irmãs — **341 DE 677 LINKS DE AFILIADO DAS IRMÃS ESTÃO SEM O `sub_id_2` QUE A SEÇÃO 7 MANDA NOMEAR A FERRAMENTA DE ORIGEM, E A RODAMETRIA JÁ ESTÁ CONSERTADA — COM A PROVA LIDA NO 301 E NÃO NO CAMPO** (medido em 18/12/2026 às 13h3xZ–14hxxZ)

**O NÚMERO, contado nos bancos das quatro ilhas e não estimado**, varrendo todo objeto que carrega `sub_id_1` ao lado de um `https://s.shopee.com.br/`:

| ilha | links com `sub_id_1` | **sem** `sub_id_2` |
|---|---|---|
| clubedomosaico | 312 | **211** |
| robometria | 286 | **99** |
| aquametria | 79 | **31** |
| jornadafly | 0 | 0 |
| **rodametria** | **97** | **0** — consertada hoje |

**O QUE ISTO NÃO MEDIU, e vai dito antes do resto para ninguém ler o número como maior do que é (20.8):** a varredura conta link **no banco**, não link **servido no ar**. Registro em rascunho e anúncio em quarentena entram na conta. Quem fechar este despacho começa contando quantos daqueles 341 uma página daquela ilha realmente imprime — na rodametria foram **10 de 10**, mas aquelas ilhas têm banco maior e fila de publicação diferente.

**A CAUSA, e ela é a mesma linha de código nas quatro:** os coletores desta fábrica pedem o encurtamento com **um** sub-id só. Na rodametria era literal — `af["sub_id_2"] = None`, escrito de propósito em `coletar-piso-de-compra.py` — e nenhum portão o lia.

**A PROVA, e ela não é do campo: é do 301.** Os sub-ids da Shopee viajam no `utm_content` do redirecionamento, em cinco casas separadas por hífen. Medido na rodametria antes do conserto:

```
s.shopee.com.br/5VWwu572a8  -> utm_content=rodametria----
s.shopee.com.br/1BNTcrnmhl  -> utm_content=rodametria----
s.shopee.com.br/115KlvPLVq  -> utm_content=rodametria-patineteeletrico---
```

**Quem for medir nas irmãs resolve o link, não lê o campo** — um `curl -s -o /dev/null -w '%{redirect_url}' https://s.shopee.com.br/<id>` por link, e `s.shopee.com.br` já passa pelo egresso desta nuvem.

**E O SEGUNDO DEFEITO, QUE UM ROTULO NÃO CONSERTA E QUE A CONTAGEM ACIMA NÃO ENXERGA:** na rodametria `5VWwu572a8` era **o mesmo link** em TRÊS telas — a home (que é a F1), a F3 e `/veiculos/patinete-eletrico/`. Preencher a casa com um valor só deixaria as três indistinguíveis. **A saída é um link POR SUPERFÍCIE**, e quem fechar este despacho procura primeiro por link repetido entre telas, que é o caso caro.

**A IMPLEMENTAÇÃO DE REFERÊNCIA está inteira na rodametria, no commit `f1a4356` de 18/12/2026**, e são cinco peças: `regras/superficies.py` (o vocabulário do sub-id, o mapa de qual prateleira cada ferramenta serve e o resolvedor); `piso_da_busca.por_superficie` no banco de ofertas, escrito por `coletar-piso-da-vitrine.py` — que já está na lista de campos que **atravessam a recoleta**, e essa linha é obrigatória, senão a primeira recoleta apaga tudo; `ferramentas/aplicar-sub-id-de-superficie.py`, que reencurta o destino **já guardado no banco** sem refazer casamento de oferta nem tocar preço ou foto; a terceira metade da condição de reaproveitamento de link (**link com a casa vazia não é reaproveitável, porque é ele o defeito** — sem isso a trava de economia protege para sempre os links errados); e `ferramentas/teste-sub-id-da-superficie.py`, 55 afirmações, que varre todos os encurtamentos do repositório e reprova link com dois sub-ids ou sem nenhum.

**POR QUE É NORMAL E NÃO ALTA:** nenhuma página serve erro, nenhum link está morto e nenhuma ilha está fora do ar. É **receita sem procedência** — a venda chega e ninguém sabe de qual ferramenta veio —, e isso é dívida de atribuição, que entra como NORMAL pela 18.1. E as três estão **fora do foco** (1.2), então isto espera construção delas.

**O CUSTO DE FECHAR, medido na rodametria:** 10 chamadas de `generateShortLink`, cerca de um minuto de rede. A Shopee **não tem teto de calendário** para geração de link (seção 7), então o custo é de execução, não de cota. Nas irmãs o número é maior e a conta é a mesma por link.

*Pronto quando:* em cada uma das três, (1) a contagem de links **servidos no ar** sem `sub_id_2` for **zero**, provada resolvendo o 301 de pelo menos um link por superfície; (2) nenhum encurtamento daquela ilha aparecer em duas telas diferentes; e (3) o portão da ilha reprovar com as três mutações que o da rodametria reprova — queda silenciosa para o link base, colisão entre superfícies, e `sub_id_2` de volta a `None`.

---

### ~~prioridade NORMAL — Fundação da RODAMETRIA — A DATA DO CÓDIGO DE UMA PÁGINA SAI DO ARQUIVO INTEIRO DO SNIPPET, E NÃO DA PARTE DELE QUE DESENHA AQUELA PÁGINA: HOJE 6 PÁGINAS FORAM AO AR DECLARANDO QUE MUDARAM, E O ÚNICO BYTE DELAS QUE MUDOU FOI A PRÓPRIA DECLARAÇÃO~~ (medido em 17/12/2026 às 19h5xZ, no commit `b81f2cc`, pela execução que consertou a mesma família um nível abaixo) — **FECHADO EM 18/12/2026 às 10h16Z–10h5xZ PELA FUNDAÇÃO, NA SAÍDA (a) — GRÃO FINO —, CONFERIDO NO AR PELA 18.4 NA REVISÃO 233. CINCO PÁGINAS VOLTARAM A PUBLICAR A DATA QUE TÊM; A SEXTA FICOU EM 17/12 POR UM MOTIVO QUE NÃO É O DESTE DESPACHO, E ELE VAI DITO ABAIXO**

**A ESCOLHA FOI A (a), E A CAUSA ESTÁ ESCRITA ONDE O "PRONTO QUANDO" MANDOU** — no cabeçalho de `ferramentas/gerar-datas-de-codigo.py`, com o custo ao lado. Em duas linhas: a **(b)** faria o sinal degenerar para uma constante, porque a casca desta ilha muda quase toda execução e com a data por arquivo toda página diria "mudei hoje" toda semana — numa ilha cujo produto É o frescor do preço; e a **(a)** é a mesma forma que esta ilha já usa um grão abaixo, no dado, desde 17/12 (`fatias_mudaram_em`, a fatia de quatro números de que a home é feita).

**O QUE A MEDIÇÃO ACHOU ANTES DE QUALQUER EDIÇÃO, e ela é a prova da premissa deste despacho.** Com o clone aprofundado até 15/11 por `git fetch --shallow-since` (a **1.1** proíbe contar história em clone raso), recortando da casca os TRÊS trechos que só a home usa — a constante `RODAMETRIA_CASCA_FATIA_F2`, o ajudante `rodametria_casca_data_da_fatia_f2()` e o filtro guardado por `'inicio' !== $slug` —, o código que sobra é **idêntico byte a byte** entre 08/12 (`4594f891`) e 17/12 (`b81f2cc`): `b5db1b6b17daed55...` nas duas. **A mudança daquele dia foi inteira da home, como o despacho afirmava.**

**O QUE ENTROU:** `regras/fatias_de_codigo.py` — marca `rodametria:fatia <slug>` no próprio PHP (20.7: a declaração mora onde o código mora), sha do **código** por parte pelo `token_get_all` do PHP (comentário fora, valor de `*_VERSAO` neutralizado), a **regra do vazamento** (identificador definido dentro de uma fatia e citado fora dela REPROVA — era este o alçapão silencioso da (a)) e a arqueologia que data cada parte no git por âncora, **com três desfechos e não dois**: âncora ausente é "a fatia não existia nesta versão", ambígua é `não sabido`, única é medição. O `manifest.json` ganhou `partes` por snippet, com as datas **semeadas pela arqueologia e nunca digitadas**.

**POR QUE COMENTÁRIO E VERSÃO NÃO DATAM PÁGINA, e as duas são medidas:** a marca da fatia **é** comentário, então se comentário datasse, o ato de marcar já publicaria frescor falso — o próprio defeito, na primeira linha do conserto. E a versão foi medida no ar em três URLs: ela **não aparece no HTML servido** de página nenhuma (é servida em `/wp-json/rodametria/v1/casca`); se ela contasse, todo desembarque moveria a data de toda página pelo gesto de subir a versão, e a (a) viraria a (b) pela porta dos fundos. *(E vai dita a medição que isto NÃO conserta: nos 30 commits da casca na janela, nenhum foi só de comentário — o recorte do comentário é guarda, não conserto de defeito observado.)*

**OS DOIS LADOS QUE A 20.8 EXIGE, no mundo de 17/12 FABRICADO** dentro do `teste-datas-de-codigo.py`: um snippet compartilhado cuja única mudança foi de uma página — **a forma velha move 3 de 3 páginas, a nova move 1 de 3**. E `ferramentas/teste-fatias-de-codigo.py` nasceu com 32 afirmações e **MORDE em três mutações medidas**: comentário voltando a contar, a regra do vazamento virando no-op, e a versão voltando a contar.

**NO AR, CONFERIDO PELA 18.4 (revisão 233, log lido linha por linha: 10 linhas de item e 10 `ok`, logo zero item sem `ok` pela 20.10; `/casca` serve 1.45.3 pela 20.7):** `/sobre/`, `/contato/`, `/privacidade/` e `/divulgacao-de-afiliados/` voltaram de 2026-12-17 para **2026-12-08**, e `/peso-maximo-patinete-eletrico/` para **2026-12-10** — as cinco lidas TAMBÉM sem quebra de cache, que é a cópia que o Google lê (20.14). Bancada: **88 portões sem rede, 0 falha**. Pixel da 32.5 remedido no navegador: **12 de 12 aprovadas**, pior compra 1.367 px de 1.400.

**E A SEXTA PÁGINA NÃO FOI CORRIGIDA, PORQUE NÃO HAVIA O QUE CORRIGIR NELA — dito aqui para ninguém procurar defeito onde há calendário.** `/autonomia-patinete-eletrico/` segue servindo **2026-12-17**, e o código dela agora diz 2026-12-08. A data que vence é a do **banco da F2**, recoletado em 17/12 às 13h16Z — e aquela página imprime preço, ao contrário da home. Ou seja: a página mudou mesmo naquele dia, por **dado** e não por código. O grão do código está certo nela; o que a mantém em 17/12 é outra fonte, e verdadeira.

**O QUE FICA ABERTO DESTE ASSUNTO, e é pequeno:** o `mudou_em` do ARQUIVO (não o das partes) continua sendo datado pelo `sha256` dos BYTES, então ele andou para 2026-12-18 por uma mudança só de comentário. Isso **não alcança página nenhuma** — quem data página agora são as `partes` —, e a desigualdade "parte nunca muda depois do arquivo" é cobrada pelo portão justamente contando com isso. Fica registrado porque é a mesma pergunta um campo ao lado.

---

### ~~o texto original, de 17/12/2026 às 19h5xZ~~

Aberto pela Fundação, na execução da ilha **em foco**, fechando o passo da data da
home. **É a mesma família do defeito que esta passada acabou de tirar do ar, um
nível acima:** lá o grão errado era "o banco inteiro" quando a página serve quatro
números dele; aqui o grão errado é "o arquivo inteiro do snippet" quando a página
é desenhada por uma parte dele.

**NÃO É ALTA e não fura nada:** nenhuma página serve erro, nenhuma ferramenta
devolve número errado e nenhuma ilha está fora do ar. É `dateModified` afirmando
frescor sem lastro, que é dívida de sinal — e entra como NORMAL pela 18.1.

**O NÚMERO, medido no `datas-de-codigo.json` antes e depois do commit e não
estimado.** Esta passada mudou **um** arquivo de snippet, `rodametria-casca.php`,
e com ele **7 das 12 páginas** trocaram de data de código — as 7 só por causa da
casca:

| página | antes | depois | o que desta passada a desenha |
|---|---|---|---|
| `inicio` | 2026-12-08 | 2026-12-17 | **o filtro da data, que mudou de verdade** |
| `autonomia-patinete-eletrico` | 2026-12-08 | 2026-12-17 | nada |
| `contato` | 2026-12-08 | 2026-12-17 | nada |
| `divulgacao-de-afiliados` | 2026-12-08 | 2026-12-17 | nada |
| `peso-maximo-patinete-eletrico` | 2026-12-10 | 2026-12-17 | nada |
| `privacidade` | 2026-12-08 | 2026-12-17 | nada |
| `sobre` | 2026-12-08 | 2026-12-17 | nada |

**UMA de 7 mudou. As outras SEIS foram ao ar dizendo ao Google que mudaram hoje**
— e a única coisa que de fato mudou no HTML de cada uma é o `dateModified` que
diz isso. **É circular:** a página mudou porque declarou que mudou.

**E O QUE ISTO NÃO É, dito primeiro para ninguém o ler como maior do que é.** A
casca **é** parte de toda página — cabeçalho, trilha, rodapé, metas, JSON-LD —,
então mudança no código COMPARTILHADO dela muda as 12 de verdade e a data tem de
andar nas 12. O defeito só existe quando a parte alterada é **específica de uma
página** dentro de um arquivo compartilhado, que é exatamente o caso de hoje: o
filtro `rodametria_data_da_pagina` da casca começa com `if ( 'inicio' !== $slug )
{ return $data; }`. O desenho atual não distingue os dois casos, e o
`gerar-datas-de-codigo.py` declara o grão por item com todas as letras —
*"`mudou_em` nasce no `manifest.json`, no mesmo gesto em que o `sha256` daquele
item troca"*. **Não é descuido: é grão, e o grão nunca foi perguntado.**

**E UMA CONSEQUÊNCIA QUE PASSA PERTO DA 12.1, dita porque ela quase é regra
quebrada:** `/peso-maximo-patinete-eletrico/` está em **8,0 com 47 impressões** e
a 12.1 proíbe mexer em página que sobe. Esta passada **não** mexeu no corpo nem
no título dela — e mexeu no `dateModified` dela, sem querer, por tabela. Isso é
pequeno, e vai dito em vez de ficar calado.

**AS DUAS SAÍDAS, e as duas são defensáveis (19.2) — por isso isto é despacho e
não conserto de cabeça:**

**(a) GRÃO FINO: `renderiza` por bloco, não por arquivo.** O item do manifest
passaria a declarar, por página, quais trechos do snippet a desenham, e o
`mudou_em` sairia do `sha256` daqueles trechos. **Custo:** é a 20.7 pedindo uma
terceira declaração de "de que a página é feita", agora dentro do PHP, e nada no
repositório hoje sabe recortar função de snippet. **E o risco é o pior dos dois
lados:** recorte errado publica data VELHA numa página que mudou, que é o defeito
que a 20.15 existe para impedir.

**(b) ACEITAR O GRÃO E DIZÊ-LO, com o teto medido.** A data do código fica por
arquivo, e o custo passa a ser **escrito** no `gerar-datas-de-codigo.py` e no
portão: *"mudança em snippet compartilhado move a data de toda página que ele
desenha, inclusive as que não mudaram um byte — limite SUPERIOR, nunca medição"*,
que é a mesma frase que o selo da fatia já carrega. **Custo:** a página segue
podendo afirmar frescor que não tem, e com uma passada de casca por semana isso é
semanal.

**NÃO ESCOLHI NENHUMA DAS DUAS NESTA PASSADA, e a razão é de escopo:** o bloco
desta execução era a data da HOME, está fechado e conferido no ar, e abrir o grão
do código no mesmo fôlego seria trocar um conserto medido por dois pela metade.
**A medição fica pronta para quem escolher.**

*Pronto quando:* a escolha estiver escrita no `ferramentas/gerar-datas-de-codigo.py`
com a causa e o custo ao lado; e, na opção (a), o portão `teste-datas-de-codigo.py`
tiver o mundo de hoje FABRICADO — um snippet compartilhado com uma mudança de
página única — reprovando a forma velha e aprovando a nova, pelos dois lados que a
20.8 exige.


### ~~prioridade NORMAL — Fundação da RODAMETRIA — `/para-lojas/` TIRA O `dateModified` DO `gerado_em` DE UM BANCO DE DADOS, QUE DIZ QUANDO OS FATOS FORAM GERADOS E NÃO QUANDO A PÁGINA MUDOU — E A ROBOMETRIA CONSERTOU EXATAMENTE ISTO EM 16/09/2026, TRÊS MESES ANTES DE ESTA ILHA NASCER COM A FORMA ANTIGA~~ (medido na rodametria em 17/12/2026 às 14h0xZ, no ar, e o sintoma já está fechado) — **FECHADO NA MESMA TARDE, ÀS 16h16Z–17hxxZ, PELA EXECUÇÃO SEGUINTE DA FUNDAÇÃO — E NÃO NA (a) NEM NA (b): NUMA TERCEIRA SAÍDA, PORQUE AS DUAS QUE O DESPACHO OFERECIA DEIXAVAM O DEFEITO DE PÉ**

**O QUE FICOU NO AR, conferido pela 18.4 na revisão 227.** A contribuição da F1 para o `dateModified` de `/para-lojas/` deixou de ser o `gerado_em` do banco inteiro e passou a ser a data da **FATIA** de que aquela página é feita — `tabela_regra` e `constantes_usadas`, e mais nada daquele banco. O campo é `fatias_mudaram_em`, gravado por `ferramentas/gerar-f1.py` no mesmo gesto em que o banco é escrito, e lido pronto pelo snippet. A escolha, a causa e o custo estão no cabeçalho de `snippets/rodametria-selo.php`, seção **0-b**, como o *pronto quando* exigia.

**POR QUE NENHUMA DAS DUAS OPÇÕES DO DESPACHO, com o custo das três na mesa.** A **(a)** — data só do código — fura a **20.15** pelo outro lado: ela manda publicar a mais recente entre as datas dos bancos de que a página é feita **E** a do código, e tirar o banco da conta faria a página calar no dia em que a Resolução Contran mudasse e a tabela fosse regravada sem uma linha de PHP mudar. A **(b)** — data do banco na prosa — não conserta nada: a página continuaria afirmando que mudou no dia em que uma das 144 respostas da F1 mudasse, agora também por escrito, na cara do leitor. A **(c)** mantém a 20.15 inteira e muda só o **grão**: o banco passa a ser medido no pedaço que a página consome.

**O MUNDO QUE O *pronto quando* EXIGIA ESTÁ FABRICADO EM DOIS PORTÕES, nos dois idiomas em que a decisão mora.** Em Python, `teste-selo-de-geracao.py` (25 → **43** afirmações): a F1 muda uma RESPOSTA e a fatia FICA; o controle em que a tabela muda e a fatia anda; a outra chave da mesma fatia; a fatia ausente do disco; o segundo relógio fora da comparação; `fatias` vazio; e chave ausente que não é chave nula. **E ele morde:** desfeito o conserto numa cópia, **4 falhas**. Em PHP, `teste-data-da-pagina.php` (202 → **206**), onde a decisão de fato mora: a F1 regerada uma semana depois com a fatia parada, e a forma VELHA publicaria **2026-12-24** contra os **2026-12-17** da nova.

**E O CONSERTO ACHOU UMA CÓPIA QUE O PRÓPRIO DOCUMENTO DA REGRA JURAVA NÃO EXISTIR.** O docstring de `regras/selo_de_geracao.py`, escrito às 14h3xZ, afirma com todas as letras que *"as duas chamam esta funcao, daqui, em vez de cada uma escrever a sua (20.7)"* — e o `--conferir` do `gerar-f1.py` tinha a **sua própria** `sem_selo()`. As duas começaram iguais e só uma aprendeu o segundo relógio: a cópia teria reprovado este banco amanhã, por causa do campo que existe justamente para dizer que ele **não** mudou. A cópia foi removida, e o portão passou a cobrar nos três geradores que ninguém redefina a neutralização.

**O CUSTO DE (c), dito porque escolha sem custo na mesa não é escolha:** o campo **nasce com o selo do ARQUIVO** (08/12) e não com a data em que a tabela de fato mudou, que o repositório não guarda — é um limite **superior**, nunca uma medição. Do primeiro gesto em diante ele só anda quando a fatia andar, então o erro inicial não cresce. E é um campo a mais para manter: fatia declarada no gerador, consumida no snippet, com o **nome** conferido nas duas pontas pelo portão, porque nome que só uma ponta conhece quebra calado.

### ~~o texto original, de 17/12/2026 às 14h0xZ~~

**O QUE JÁ ESTÁ FECHADO, para ninguém regastar passada:** o sintoma. Nesta mesma execução, `regras/selo_de_geracao.py` passou a impedir que o selo `gerado_em` ande quando o conteúdo não anda, os três geradores de ferramenta o importam, `f1-respostas.json` e `f3-respostas.json` voltaram ao selo honesto (2026-12-08) e o `conferir-no-ar.py` está **APROVADO** na revisão 225. Portão novo: `teste-selo-de-geracao.py`, 25 afirmações, 0 falha, e ele morde. **Não há defeito no ar hoje.**

**O QUE FICA ABERTO É A FORMA, E ELA É UMA ESCOLHA ENTRE DUAS OPÇÕES DEFENSÁVEIS (19.2).** O filtro `rodametria_data_da_pagina` de `snippets/rodametria-selo.php` publica como `dateModified` de `/para-lojas/` a data **mais recente entre o `gerado_em` da camada declarada e o da tabela da F1** — ou seja, a data em que um BANCO foi gerado, não a data em que aquela PÁGINA mudou. Com o selo travado, isso deixa de produzir frescor fabricado; mas no dia em que a F1 mudar uma resposta sem `/para-lojas/` mudar um byte, a página volta a dizer ao Google que mudou.

**E A FRASE QUE DECIDE JÁ ESTÁ ESCRITA NESTA FÁBRICA, numa ilha irmã e há três meses.** O cabeçalho de `ilhas/robometria/snippets/robometria-a1.php`, versão 1.5.0 de **16/09/2026**: *"datePublished e dateModified passam a sair de `robometria_casca_datas_da_pagina()`. Antes datePublished era digitado aqui (e no A2 não existia) e dateModified vinha de `gerado_em` dos fatos, que diz quando os FATOS foram gerados e não quando a PÁGINA mudou."* E o `robometria-a1.php` registra o custo medido lá: *"em 16/09 a página mudou (revisão 52, bloco de compra com link encurtado) sem que fato nenhum fosse regerado, e o JSON-LD servido continuou"* dizendo a data velha — **o mesmo defeito pelo outro lado**.

**É A FAMÍLIA DA DÍVIDA DE MOLDE QUE O PENTE FINO VEM ACHANDO, com o sinal de sempre:** a irmã consertou, a regra ficou no arquivo dela, e a ilha nova nasceu com a forma anterior porque ninguém copia conserto de snippet de outra ilha. A rodametria **tem** as duas peças necessárias — `rodametria_casca_data_mais_recente()` e `dados/datas-de-codigo.json`, que é a data do CÓDIGO que renderiza cada página — e é justamente contra essa segunda que o `conferir-no-ar.py` compara.

**AS DUAS OPÇÕES, e o custo de cada uma na mesa:**

- **(a) `/para-lojas/` passa a tirar a data do CÓDIGO que a renderiza** (`datas-de-codigo`, hoje `2026-12-08`: casca 1.45.2 e selo 1.1.0), como a robometria faz. *Custo:* a página para de anunciar mudança quando o número do selo mudar — e os tetos das 4 categorias do selo **saem** da `tabela_regra` da F1, então uma mudança real de conteúdo poderia não mover a data. Exige que a data do código cubra a option também, ou a 20.7 volta pelo avesso.
- **(b) A data continua saindo do dado, e a PROSA da página passa a dizer essa data.** *Custo:* é a saída mais barata e a mais honesta sobre o que a página de fato publica (ela serve números derivados do banco), e o `conferir-no-ar.py` já a aceita — a régua dele perdoa a data do JSON-LD que **aparece na prosa**. Mas põe no texto uma data que o leitor não pediu.

*pronto quando:* a escolha está escrita no cabeçalho de `snippets/rodametria-selo.php`, com a causa e o custo ao lado, e `conferir-no-ar.py` **APROVADO** no ar com a página servindo a data escolhida; e o mundo em que a F1 muda sem `/para-lojas/` mudar está fabricado num portão, porque régua escrita para um mundo que nunca aconteceu nasce errada sem poder falhar (seção 8). **Quem fechar isto não apaga este despacho: risca e escreve a data embaixo** (regra do cabeçalho deste arquivo).

### ~~prioridade NORMAL — Fundação da RODAMETRIA — A RÉGUA DA `scooter elétrica` RECUSA A PALAVRA `patinete` E NÃO ALCANÇA O PATINETE QUE NÃO SE CHAMA DE PATINETE: OS DOIS ÚNICOS ANÚNCIOS QUE JÁ PASSARAM POR ELA EM CINCO MEDIÇÕES SÃO DOBRÁVEIS DE 60 kg E 150 kg~~ (medido em 11/12/2026 às 10h2xZ, na remedição que a 30.9 pré-registrou em 23/11) — **FECHADO NO MESMO DIA, às 13h2xZ–13h4xZ, PELA EXECUÇÃO SEGUINTE DA FUNDAÇÃO, NA OPÇÃO (a) — E A MEDIÇÃO TIROU DUAS DAS QUATRO PALAVRAS QUE O PRÓPRIO DESPACHO SUGERIA**

> **FECHADO EM 11/12/2026 às 13h2xZ–13h4xZ, E O "PRONTO QUANDO" FOI CUMPRIDO NAS TRÊS METADES.** (1) A escolha está escrita na declaração da consulta `scooter-eletrica` em `ilhas/rodametria/dados/consultas-de-produto.json`, com a causa e o custo ao lado: a família ganhou `exige_declaracao_de_forma: [cnh, ciclomotor, 72v]` e o campo `porque_a_declaracao_de_forma`, mais um bloco `decisao_de_regua_de_11_12_2026` com o custo dito na cara e o buraco que ela **não** mediu. (2) O portão `ferramentas/teste-relevancia-do-anuncio.py` ganhou os **dois títulos de hoje como mundo que REPROVA** (`sem_declaracao_de_forma`) **e os mesmos dois como mundo que SERVE sem a trava** — a discordância que a 20.8 exige, porque autoteste em que a régua velha e a nova concordam não mede conserto nenhum. Fechou em **104 casos e 281 afirmações, 0 falha**. (3) `python3 ferramentas/bancada.py` **APROVADO**, 84 portões sem rede, 0 falha — o **mesmo** número de portões de antes, porque nenhum portão novo nasceu (31.2 e 34.2).
>
> **O NÚMERO DA ESCOLHA, MEDIDO E NÃO DEDUZIDO:** a janela do degrau 1 foi relida inteira (60 ofertas, 3 de 3 páginas, zero página falhada — a primeira tentativa perdeu a página 2 e foi repetida pela seção 4) e julgada pelas **duas réguas lado a lado**: `SERVEM pela régua NOVA = 0`, `SERVEM pela régua BASE = 2`, com os dois item id de sempre (58251758333 e 58218519631) saindo em `sem_declaracao_de_forma`. **A consulta volta de UM anúncio de distância do piso para TRÊS, e isso é a escolha e não um efeito colateral:** a (a) protege a promessa do `<h1>` e atrasa a página, que é o lado barato da assimetria da 30.8.
>
> **POR QUE A (a) E NÃO A (b), e a frase que decide já estava neste repositório:** o topo de `teste-relevancia-do-anuncio.py` escreve que *"a exigência desta ilha é POSITIVA e não negativa (...) perdoar por presença de palavra é adivinhar, e o avesso vale igual"*. A (b) recusaria a forma declarada (`dobrável` com carga baixa) e é **outra lista de palavras**, que o título seguinte dribla por não escrever a palavra — o **mesmo** defeito desta cicatriz, com outro nome. A (c) deixava o veredito dependendo de alguém lembrar no dia do piso, que é o que a trava de 20/11 nasceu para não precisar.
>
> **E A MEDIÇÃO DESMENTIU METADE DA LISTA QUE ESTE DESPACHO SUGERIA.** Ele escreveu *"assento, ciclomotor, placa, 72V, etc."*. **`assento` saiu:** a chave `scooter eletrica com assento`, lida hoje, devolve em 20 ofertas **ZERO** scooter sentada e **QUATRO patinetes COM assento** (46371671703, 58271772143, 58270465799, 58207244583), mais capa e almofada — nesta loja o assento é **acessório de patinete** antes de ser atributo de scooter. **`placa` saiu por ausência:** zero ocorrência nos 179 títulos colhidos, e lista POSITIVA que aceita palavra não medida admite o desconhecido. **E entrou `cnh`, que ele não sugeria e é a única medida nos dois sentidos:** presente nos **dois** veículos sentados que a ilha serve no ar (58215666648 e 23598774355) e ausente nos **119** títulos de patinete e bicicleta.
>
> **O QUE ESTE FECHO ACHOU E NÃO DECIDIU, porque a decisão não é da Fundação:** com a trava de forma ligada, os **dois** títulos que passam são o 2º e o 3º cartão de `/veiculos/moto-eletrica/` — e aquela página **declara `scooter elétrica` como sinônimo próprio e serve a palavra no ar**, com FAQ e tudo. Ou seja, a consulta não tem página própria por **nenhuma** das duas leituras: com a forma do patinete ela canibaliza `/veiculos/patinete-eletrico/`, e com a forma sentada ela serve os **mesmos anúncios** da moto. O desfecho pré-registrado reserva essa decisão à **leitura semanal**, então o que ficou escrito foi só o **par corrigido** (a moto, não o patinete), em `criterio_da_proxima_remedicao`, para a leitura de 16/12 olhar a página certa.
>
> **E ELE NÃO FOI APAGADO, embora a última linha dele mande apagar.** O cabeçalho deste arquivo diz, com todas as letras, *"Nunca apagar despacho fechado: fecha-se escrevendo a data e a justificativa embaixo dele"* — regra do arquivo contra instrução de um despacho dentro dele, e a do arquivo vale mais. Fica fechado e riscado, como os outros.

Aberto pela Fundação, na execução da ilha **em foco**, dentro da remedição pré-registrada da consulta `scooter elétrica` — **301 mil buscas/mês, a maior cabeça do nicho sem página**, com veredito de SERP `alvo` desde 27/10 e slug reservado (`veiculos/scooter-eletrica`). **Não é defeito no ar:** a página não existe, e o que está em jogo é a régua que vai decidir se ela nasce.

**O NÚMERO QUE ABRE ISTO, e ele é a primeira boa notícia desta consulta em 43 dias.** Quinta medição da série (29/10, 16/11, 20/11, 23/11, 11/12) e a **primeira em que a resposta muda**: o degrau 1 (`scooter eletrica adulto`) tem **2 ofertas que entram**, contra **ZERO** nas três anteriores. O piso de 3 da **30.2** segue não alcançado — a consulta saiu de *três anúncios de distância* para **UM**. O degrau 2 (a consulta crua) segue em zero, e segue sendo brinquedo infantil: 60 lidas, 55 `fora_da_familia`, 5 `sem_qualificador`.

**E O `2` FOI DECOMPOSTO POR MEDIÇÃO, porque "o catálogo moveu" e "a janela cresceu" são duas coisas e as duas aconteceram, uma oferta cada:**

| oferta | onde aparece | o que isso prova |
|---|---|---|
| `58251758333` — *Scooter Elétrico 150W Adulto – Estrutura Dobrável e Suporte 60kg*, SJCD_SC, R$ 1.632,25 | **página 1, posição 18**, na mesma posição em **três leituras seguidas** | **o catálogo moveu**: está dentro da janela de 20 que as três medições anteriores usaram, e posição estável em três leituras não é oscilação de ordenação |
| `58218519631` — *Scooter Elétrico 550W para Adultos – Dobrável Suporta até 150kg Bateria Potente*, Lheva, R$ 1.573,95 | só a partir da **página 3** (posição 25 e 45 da janela, em duas leituras) | **é janela nova, não catálogo novo**: o bloco 8 de 07/12 fixou a janela em 3 páginas, e antes dele esta oferta era invisível |

**A COMPARAÇÃO DE CAUSAS COM 20/11 E 23/11 NÃO SE FAZ NÚMERO A NÚMERO, e isto vai dito para a próxima passada não medir crescimento onde houve troca de régua (20.8):** aquelas duas mediram **20 ofertas por degrau** e esta mediu **60**. O veredito ("não publicar") repete; as contagens de causa não são da mesma régua.

**O DEFEITO, E ELE É O DE 16/11 COM A PALAVRA FALTANDO.** Em 16/11 o degrau 1 contou **cinco** que serviam e foi *um humano lendo os títulos* quem viu que as cinco eram **patinete**; a resposta foi a trava `recusa_cabeca_de_outra_familia: [bicicleta, patinete]`, escrita em 20/11, que em 20/11 e 23/11 recusou as cinco sozinha. **Ela recusa a PALAVRA.** Os dois anúncios de hoje têm `scooter` na cabeça e **não escrevem `patinete` em lugar nenhum**, então passam — e são *dobráveis*, com *suporte de 60 kg* e *150 kg*, que é a forma do patinete e não a da scooter sentada. **A própria declaração desta ilha já escreveu a frase que decide isto**, na família da consulta `patinete-eletrico`, em `dados/consultas-de-produto.json`: *"`scooter` NÃO entra: ela é o nome que a loja brasileira usa para o próprio patinete"*. É a **26** ao pé da letra — o fabricante batiza pela posição de prateleira, e ler a função do nome é chute.

**O QUE A MEDIÇÃO DE HOJE JÁ FECHOU, para ninguém regastar passada:**

- **Canibalização de tela: NÃO existe hoje, medida e não deduzida.** As duas chaves da página do patinete (`patinete eletrico adulto` e `patinete eletrico`, **60 + 60 ofertas lidas** em 11/12) **não devolvem nenhum dos dois**, e a família daquela página exige a palavra `patinete`, que nenhum dos dois títulos tem. A página do patinete não serve estes dois anúncios. **O problema não é servir o mesmo anúncio em duas páginas: é servir, numa página cujo H1 promete scooter, o PRODUTO que a outra página define como seu.**
- **Os dois estão no catálogo de afiliado** (lidos pela rota por item id) e os dois têm **`vendas: 0` e `nota: 0`** — anúncio novo, sem histórico.
- **A SERP desta consulta pede o produto sentado:** os ocupantes vistos pelo Raphael em 27/10 são `loja.shineray`, `motochefebrasil`, `ecomotorsbrasil`, `wattsmobilidade`, `casasbahia`, `mercadolivre`, `youtube` e `olx`. Quem busca `scooter elétrica` nessa primeira página não está procurando um dobrável de 60 kg.

**AS TRÊS OPÇÕES DEFENSÁVEIS, E ELAS NÃO SE DECIDEM EM SILÊNCIO (19.2) — É POR ISSO QUE ISTO É DESPACHO E NÃO CONSERTO:**

- **(a) A família passa a exigir o que a scooter TEM e o patinete não tem.** A régua deixa de perguntar só o nome e passa a cobrar da declaração do título um atributo de scooter sentada (assento, ciclomotor, placa, 72V, etc.). **Custo medido e dito:** hoje isso zera o degrau 1 — nenhum dos dois passa — e a consulta volta a ZERO, com a página mais longe, não mais perto. É a opção que protege a promessa e atrasa a página.
- **(b) A família recusa a FORMA do patinete quando ela está declarada no título** (`dobrável` junto com suporte de carga baixo, que é a assinatura do dobrável de pé nesta loja). **Custo medido:** recusa os dois de hoje pela declaração do próprio anúncio, e não por nome; mas é régua nova sobre atributo, e atributo lido de título é nível 6 — o `niveis_minimos_por_campo` do esquema desta ilha exige nível 5 ou melhor para watt, velocidade, acelerador e carga. Serve para RECUSAR, nunca para publicar o número.
- **(c) A régua fica como está e o veredito volta a ser humano no dia do piso.** O desfecho NASCE já foi reescrito hoje exigindo que esta dúvida esteja resolvida por escrito antes de a página nascer, então a trava existe. **Custo:** depende de alguém lembrar, que é exatamente o que a trava de 20/11 existe para não precisar.

**O QUE JÁ FOI FEITO NESTA PASSADA, para quem pegar isto não repetir:** o `criterio_da_proxima_remedicao` da consulta foi **reescrito antes do dado** (1.2-b.4) com a próxima data em **29/12/2026** — 18 dias, que é o único intervalo em que esta ilha mediu catálogo mudar, e que agora tem **dois** casos e não um (a `moto eletrica` de 29/10 a 16/11, e esta de 23/11 a 11/12) —, e com o desfecho **NASCE** passando a exigir, além do piso de 3, que esta escolha esteja escrita. **Nenhuma régua foi tocada e nenhum portão nasceu nesta passada** (31.2 e 34.2).

**pronto quando:** uma das três opções está escrita na declaração da consulta `scooter-eletrica` em `ilhas/rodametria/dados/consultas-de-produto.json`, com a causa e o custo ao lado; se for **(a)** ou **(b)**, a família muda e o portão `teste-relevancia-do-anuncio.py` ganha os dois títulos de hoje como mundo que **REPROVA** — autoteste que não discorda da régua velha não mede conserto nenhum (20.8). Medir: `python3 ferramentas/bancada.py` APROVADO, e a remedição de 29/12 contando o degrau 1 pela régua escolhida. **Quem fechar isto apaga este despacho.**

### prioridade NORMAL — Fundação das TRÊS ilhas irmãs — **O `manifest.json` DAS QUATRO ILHAS CARREGA UM CAMPO `estado` QUE NINGUÉM ATUALIZA, E ELE MENTIA EM TRÊS DAS QUATRO — A RODAMETRIA JÁ ESTÁ CONSERTADA, E AGORA ELE É ESPELHO COM PORTÃO** (medido pela ronda em 09/12/2026, fechado na rodametria no mesmo dia às 16h2xZ–16h4xZ)

Item 4 do despacho da ronda técnica de 09/12/2026, **reescrito pela 18.3** no fecho da execução da Fundação do mesmo dia: **a parte da rodametria está FECHADA e conferida; sobram a aquametria, a clubedomosaico e a robometria**, e nelas a 1.2 proíbe tocar — o arquivo mora em `ilhas/<outra>/`, a seção 3 proíbe editar ilha não reservada, e a 1.2 só fura o foco por ilha **quebrada**. Medir ilha fora do foco é ronda; construir é que a 1.2 proíbe.

**O QUE A RONDA MEDIU, nos quatro `manifest.json` contra o campo que a seção 2 torna autoritativo, o do `ESTADO.md`:**

| ilha | `manifest.json` → `estado` | `ESTADO.md` → `estado` | desde |
|---|---|---|---|
| rodametria | `nascendo` | **`viva`** | 29/10/2026 — **FECHADO em 09/12** |
| robometria | `nascendo` | **`viva`** | 20/09/2026 — **80 dias** |
| aquametria | **`fundacao`** | **`viva`** | e `fundacao` **não é um dos três valores** que a seção 2 admite (`nascendo \| viva \| pausada`) |
| clubedomosaico | `nascendo` | `nascendo` | as duas concordam — **nada a fazer aqui** |

**POR QUE ISTO É NORMAL E NÃO ALTA, e a honestidade é da própria ronda: nada lê esse campo hoje.** Varrido o repositório, nenhuma ferramenta e nenhum snippet o consulta; o Sync lê `revisao`, não `estado`. **Então ele custa zero hoje e mentia há 80 dias** — a forma mais paciente do defeito que a nota de 30/09 da seção 2 já nomeou: *campo que se comporta como o valor certo espera o dia em que o valor certo muda*, aqui com o sinal invertido, porque já está errado e só espera um leitor. **No dia em que alguém o ler, ele estará errado e o leitor não terá como saber.**

**A ESCOLHA ENTRE AS DUAS SAÍDAS JÁ FOI FEITA, e ela era da Fundação pelo próprio despacho.** O item oferecia *"ou o campo sai dos quatro `manifest.json`"* **ou** *"um portão que DERIVA o valor do `ESTADO.md` e REPROVA divergência"*. A execução da rodametria de 09/12 escolheu a **segunda**, por três razões medidas e escritas na ferramenta: (1) o `manifest.json` é o único arquivo da ilha que o site lê de fora, e estado de ilha é exatamente o que um dia a casca vai querer servir no `/status` — campo apagado volta a nascer digitado; (2) a `atualizar-manifest.py` **já é uma máquina de espelho** (`sha256`, `versao`, `mudou_em`) e carrega a regra que isto obedece, *"a ferramenta que espelha um campo de uma fonte para outra imprime cada troca que fez, senão o espelho envelhece calado"*; (3) a **20.7** não resolveu "duas declarações do mesmo fato" apagando a segunda — resolveu fazendo dela um espelho da primeira, **com portão cobrando**. **A fonte autoritativa continua sendo UMA, o `ESTADO.md`, pela seção 2.**

**A IMPLEMENTAÇÃO DE REFERÊNCIA, e quem copiar troca só o nome da ilha:**

- `ilhas/rodametria/ferramentas/atualizar-manifest.py` — a constante `ESTADOS_DA_SECAO_2` (os três valores, e só eles), o `ESTADO_RE` (`^estado:` no **começo de linha**, para `estado:` dentro do comentário de outro campo não contar), a função `estado_da_ilha()` — que **DENUNCIA** zero ocorrência, mais de uma, e valor fora dos três, em vez de escolher, pela regra que a 20.7 escreveu para a constante de versão (*"espelho que adivinha a fonte não é espelho"*) — e o espelho dentro do `main()`, **depois do laço dos itens e antes da revisão**, de propósito: troca de estado é troca, logo sobe a revisão como qualquer outra.
- `ilhas/rodametria/ferramentas/teste-estado-do-manifest.py` — o portão, **sem rede**, 16 afirmações, com as **quatro linhas da tabela acima como primeiro mundo** (pega 3, aprova 1) e a régua velha (*"o campo existe?"*, que estava verde nas quatro no dia em que três mentiam) ao lado da nova, **discordando** — autoteste em que as duas concordam não mede conserto nenhum (20.8). Quatro vereditos com conserto diferente: `casa`, `diverge`, `sem-campo` e `fonte-torta`. Ele importa a régua da ferramenta do espelho e **nunca a copia**.

**pronto quando:** nas três irmãs, `manifest.json` → `estado` igual ao `ESTADO.md` → `estado`, com o espelho feito pela ferramenta (não à mão) e **a troca impressa**; e o portão rodando na bancada **sem rede** de cada uma. Medir: `python3 ferramentas/teste-estado-do-manifest.py` APROVADO nas três, e `atualizar-manifest.py --conferir` sem denúncia de `ESTADO`. **Na aquametria há um passo a mais:** o valor `fundacao` não é um dos três da seção 2, então quem a reservar decide primeiro **qual dos três ela é** — e isso se decide no `ESTADO.md` (que hoje já diz `viva`), nunca no manifest. **Quem fechar a última das três apaga este despacho.**

### prioridade NORMAL — Fundação das TRÊS ilhas irmãs — **AS QUATRO ILHAS LEEM A PRIMEIRA PÁGINA DA CHAVE DA LOJA E PUBLICAM O QUE ELA DEVOLVE COMO FATO DE MERCADO: NA ILHA EM FOCO O TETO DE PREÇO PUBLICADO VALIA 18% DO TETO DA PRÓPRIA CHAVE, E A RODAMETRIA JÁ ESTÁ CONSERTADA** (medido em 07/12/2026 às 13h2xZ–13h4xZ)

Aberto pela Fundação, na execução da **rodametria** de 07/12 às 13h17Z, que abriu a janela da escada daquela ilha e mediu o tamanho do que a janela escondia. **Medir ilha fora do foco é ronda; construir é que a 1.2 proíbe** — as três irmãs foram medidas **no código** e nenhuma foi tocada.

**NÃO É ALTA e não fura o foco:** nenhuma página serve erro, nenhuma ferramenta devolve número errado por conta de lógica, e nenhuma ilha está fora do ar. O que está errado é o **tamanho da amostra** de que sai um número publicado. Entra como NORMAL pela 18.1.

**A MEDIÇÃO QUE PAGOU ISTO, na rodametria, no ar.** A página `/veiculos/bicicleta-eletrica/` servia, na primeira linha que o visitante lê: *"A bicicleta elétrica de adulto à venda hoje **custa de R$ 2.239,99 a R$ 2.499,99**, com a mediana em R$ 2.299,99 sobre os 8 anúncios de 7 lojas que a gente conferiu"*. Lidas as páginas **2 e 3 da mesma chave** (`bicicleta eletrica adulto`), com a **régua da própria ilha** julgando cada anúncio:

| chave | página 1 | página 2 | página 3 | teto publicado / teto da chave |
|---|---|---|---|---|
| `bicicleta eletrica adulto` | 8 entram, até R$ 2.499,99 | 13 entram, até R$ 13.999,00 | 12 entram, até R$ 13.999,00 | **18%** |
| `patinete eletrico adulto` | 14 entram, até R$ 2.699,00 | 16 entram, até R$ 7.788,99 | 20 entram, até R$ 7.999,00 | **34%** |

Depois do conserto, no ar na revisão **184**: a bicicleta serve **"de R$ 2.239,99 a R$ 13.999,00 sobre os 33 anúncios de 15 lojas"** e o patinete **"de R$ 1.297,13 a R$ 7.999,00 ... sobre os 49 anúncios de 30 lojas"**, com mediana de R$ 1.799,00 para **R$ 2.178,00**.

**E A CLASSE É DAS QUATRO, MEDIDA NO CÓDIGO DE CADA UMA — nenhuma lê a segunda página de chave nenhuma:**

| ilha | arquivo | o que ele faz |
|---|---|---|
| rodametria | `ferramentas/coletar-por-consulta.py` | **CONSERTADO** em 07/12: `JANELA_DE_PAGINAS = 3` e `ler_a_janela()` |
| clubedomosaico | `ferramentas/coletar-por-consulta.py` | `QUANTOS = 20`, `api.buscar(dec['consulta'], QUANTOS)` — página 1, e é o **mesmo desenho** da rodametria: publica faixa por consulta |
| clubedomosaico | `ferramentas/coletar-shopee.py` | `QUANTOS = 12`, `shopee.buscar(chave, quantos)` — página 1 |
| aquametria | `ferramentas/coletar-shopee.py` | `QUANTOS = 10`, `shopee.buscar(termo, QUANTOS)` — página 1 |
| robometria | `ferramentas/coletar-shopee.py` | `QUANTOS = 10`, `shopee.buscar(palavra, QUANTOS)` — página 1 |

**O QUE NÃO FOI MEDIDO, dito antes de qualquer conclusão:** as páginas das três irmãs **não foram abertas** e os números publicados delas **não foram comparados** com a página 2 das chaves respectivas. O que está medido nelas é o **mecanismo** — a janela é a primeira página —, e o tamanho do engano é o que esta execução mediu **na rodametria** e não pode afirmar das outras. Janela menor não quer dizer engano maior: depende do catálogo de cada chave, e catálogo se mede.

**POR QUE ISTO NÃO É DETALHE DE AMOSTRA:** `productOfferV2` devolve `pageInfo { page limit hasNextPage }` desde sempre, e o parâmetro `page` existe em `ferramentas/shopee-api.py`, na raiz, usado pelas quatro. Ou seja: a janela de uma página **nunca foi uma decisão escrita** — é o valor padrão de um argumento que ninguém passou, e as quatro ilhas o herdaram. É a família que a **20.7** nomeia (declaração que ninguém declarou) com o custo da **8** (número de tela sem procedência): a frase era sobre o mundo e o número era sobre o instrumento.

**O CONSERTO, com a implementação de referência pronta:** `ler_a_janela()` em `ilhas/rodametria/ferramentas/coletar-por-consulta.py`, com os três cuidados que o autoteste dela fabrica — **oferta repetida entre páginas conta uma vez** (a loja reordena entre chamadas), **página que falha não mata a coleta e é DITA** (20.8), **página vazia encerra a janela**. E o quarto, que custou uma reprovação nesta mesma passada: **erro de programação não entra no `except` da falha de rede** — o primeiro desenho engoliu um `TypeError` de assinatura como "a página falhou", e a escada desceu os dois degraus lendo zero oferta com uma frase tranquilizadora em cada uma.

**E A SEGUNDA METADE, que é a que faz o portão não virar de lado:** todo portão que **relê a loja** tem de pedir a janela a quem a lê na coleta, nunca copiar o número. Na rodametria isso foi o conserto do `conferir-divergencia-de-preco.py`, que carregava um `QUANTOS_POR_CHAVE = 20` digitado — com o número copiado, ele releria um terço dos itens publicados e chamaria os outros dois terços de `nao_relido`, **verde por ignorância**.

**pronto quando:** cada uma das três irmãs tiver, no `REGISTRO.md` dela, a leitura da **página 2** das chaves de que sai número publicado, com o teto e a mediana das duas janelas lado a lado; e, onde a diferença existir, a janela aberta e o número **conferido no ar** (18.4). Onde a diferença **não** existir, a medição fica registrada e a janela não se abre — abrir janela sem diferença medida é pagar chamada de API por nada.


### prioridade NORMAL — Fundação das TRÊS ilhas irmãs — **TODA PÁGINA DAS QUATRO SERVE UMA CÓPIA DE 200 PARA QUALQUER VARIAÇÃO DE MAIÚSCULA DO PRÓPRIO CAMINHO, E A CLASSE NÃO TEM TETO — MEDIDO EM 4 DE 4, COM A CANÔNICA CERTA (medido em 04/12/2026 às 13h2xZ–13h4xZ)** — **REESCRITO PELA 18.3 EM 04/12/2026 às 20h0xZ: A RODAMETRIA SAIU, FECHADA E CONFERIDA NO AR NA REVISÃO 181; SOBRAM A AQUAMETRIA, A CLUBEDOMOSAICO E A ROBOMETRIA, E A IMPLEMENTAÇÃO DE REFERÊNCIA É A SEÇÃO 9-f DA CASCA DAQUELA ILHA**

Aberto pela Fundação, na execução da **rodametria** de 04/12 às 13h16Z, que mediu a superfície de URL da ilha em foco e achou a terceira forma da mesma família que as passadas de 03/12 fecharam duas vezes (paginação e arquivo vazio pela 9-c, feed pela 9-d). **Medir ilha fora do foco é ronda; construir é que a 1.2 proíbe** — as três irmãs foram medidas e nenhuma foi tocada.

**NÃO É ALTA e não fura o foco:** nenhuma página serve erro, nenhuma ferramenta devolve número errado e nenhuma ilha está fora do ar. Entra como NORMAL pela 18.1.

**A MEDIÇÃO, com o controle na mesma passada — `/sobre/` nas quatro, mais duas variações de caixa:**

| ilha | `/sobre/` (controle) | `/SOBRE/` | `/sObRe/` | canônica das três |
|---|---|---|---|---|
| aquametria | 200 · 91.005 B | **200 · 91.005 B** | **200 · 91.005 B** | `/sobre/` |
| clubedomosaico | 200 · 102.240 B | **200 · 102.240 B** | **200 · 102.240 B** | `/sobre/` |
| robometria | 200 · 96.826 B | **200 · 96.826 B** | **200 · 96.826 B** | `/sobre/` |
| rodametria | 200 · 88.518 B | **200 · 88.518 B** | **200 · 88.518 B** | `/sobre/` |

**E na rodametria a classe foi medida em mais cinco caminhos**, para não ficar como fato de uma página só: `/VEICULOS/`, `/veiculos/PATINETE-ELETRICO/`, `/PARA-LOJAS/`, `/PrIvAcIdAdE/` e `/Sobre/` — **as cinco em 200, com o mesmo número de bytes da forma minúscula e a canônica certa**. O controle contrário, na mesma passada: `/sobre/XYZ/` em **404**.

**POR QUE A CLASSE NÃO TEM TETO:** o caminho de `n` letras tem `2^n` grafias, e cada uma é uma URL servida com o corpo inteiro da página. `/privacidade/` sozinha são 12 letras, 4.096 grafias de 89 KB. É a mesma aritmética que pagou o conserto de 03/12 — *"não é uma URL a mais: é um conjunto sem teto de duplicatas"*.

**E O QUE ISTO NÃO É, dito primeiro para ninguém o ler como maior do que é.** Na paginação de 03/12 a cópia declarava **canônica para uma URL que responde 404**, que é sinal inválido e faz o buscador escolher sozinho qual cópia vale. **Aqui a canônica está CERTA nas quatro ilhas e nas oito leituras**: o buscador consolida na página de verdade, e o que se perde é **orçamento de rastreamento** — dívida de indexação, não página quebrada nem canônica mentindo. É por isso que isto é NORMAL e não ALTA, e é por isso que a execução de hoje gastou o bloco na linha de rodapé que **o visitante lê** (a 31.1 manda ir ao ar) em vez de aqui.

**E A CAUSA NÃO É DA FÁBRICA, o que muda quem tem de consertar.** As quatro ilhas rodam o mesmo WordPress e nenhuma casca toca `redirect_canonical` — medido: `grep redirect_canonical` nos snippets da rodametria devolve só **comentário**, nenhuma linha de código. O núcleo normaliza a barra final (`/sobre` → 301 `/sobre/`, medido hoje) e **não** normaliza a caixa, porque a busca do slug no banco é insensível a ela. Ou seja: 4 de 4 não é dívida que uma ilha contraiu, é comportamento do WordPress que nenhuma das quatro fechou — e por isso o conserto é **código na casca de cada uma**, como a 9-c.

**O CONSERTO QUE ESTE DESPACHO PROPÕE, e a régua de segurança dele é a mesma da 9-c: o destino sai do DADO, nunca de palpite.** Em `template_redirect`, prioridade 1, para consulta **resolvida** (`is_singular()` / `is_page()` com objeto): se o caminho pedido for **igual ao do permalink a menos de caixa** e **diferente dele**, responda **301 para o permalink**. Nunca `strtolower()` do caminho pedido — isso adivinharia o destino; quem diz qual é a grafia certa é o permalink do objeto que a consulta já resolveu. Caminho que **não** resolve segue em 404 pelo núcleo, e é o que o controle `/sobre/XYZ/` mede.

**AS TRÊS ARMADILHAS MEDIDAS QUE QUEM ESCREVER ISSO TEM DE RESPEITAR:**

1. **`template_redirect` não roda para arquivo estático** (`/wp-content/uploads/FOTO.JPG`), para `/wp-admin/` nem para `/wp-json/` — então a trava não alcança nome de arquivo, onde a caixa é significativa. Isto é o que a torna segura, e é medição e não suposição: as rotas REST desta ilha respondem fora do `template_redirect`, e é por lá que o `/status` e o `/casca` são servidos.
2. **A caixa da QUERY não se toca.** O que se normaliza é o **caminho**; `?s=Patinete` e os campos das três ferramentas (`rdm_v`, `rdm_peso`, …) carregam valor de pessoa e maiúscula neles é dado.
3. **O sitemap e o `robots.txt` ficam fora, como na primeira linha do guarda da 9-c.** São as URLs da 29.2, e nenhuma trava de indexação pode alcançá-las.

**PRONTO QUANDO**, em cada ilha, e cada uma fecha a sua parte na execução que a reservar: uma variação de caixa de um caminho de verdade deixar de servir corpo de página (**301 para o permalink**, e o destino terminando em 200); a forma minúscula seguir em **200** e byte a byte igual à de antes; `/sobre/XYZ/` seguir em **404**; o portão de ar da ilha cobrar as três coisas com o booleano do `/casca` ao lado; e o `REGISTRO.md` da ilha trazer o antes e o depois medidos no ar. **Este despacho só fecha quando as quatro fecharem.**

> **A PARTE DA RODAMETRIA ESTÁ FECHADA E CONFERIDA NO AR PELA 18.4, EM 04/12/2026 ÀS 19h1xZ–20h0xZ, NA REVISÃO 181 — E O DESPACHO SEGUE ABERTO, PORQUE AS TRÊS IRMÃS NÃO FECHARAM E A 1.2 PROÍBE TOCÁ-LAS.** Fechado pela 18.3: quem reservar cada irmã fecha a parte dela, e a última das quatro apaga este despacho.
>
> **O CONSERTO É A SEÇÃO 9-f DA CASCA (1.42.0 → 1.43.0)**, na família da 9-c e com a régua de segurança que este despacho escreveu: a função pura `rodametria_casca_caminho_da_caixa_certa()` devolve o caminho do **permalink do objeto que a consulta já resolveu**, com a query preservada **verbatim**, e **nunca** `strtolower()` do caminho pedido. Veredito novo `caixa divergente` no guarda — **antes** da paginação, porque é ele que decide a identidade da URL —, ação `redirecionar para a caixa certa`, desfecho **301**. As três armadilhas que o despacho nomeou estão respeitadas e cada uma tem afirmação: `template_redirect` não alcança nome de arquivo, `/wp-admin/` nem `/wp-json/`; a caixa da query não se toca; e o sitemap e o `robots.txt` saem pela primeira linha do guarda, que é a da 29.2.
>
> **O ANTES E O DEPOIS, MEDIDOS NO AR COM DOIS INSTRUMENTOS CADA, e a medição foi reaberta em 11 de 11 caminhos do sitemap desta ilha em vez dos 6 do despacho:**
>
> | | antes (revisão 179, 19h2xZ) | depois (revisão 181, 19h5xZ) |
> |---|---|---|
> | a variação **MAIÚSCULA** de cada caminho | **200**, corpo byte a byte igual ao da minúscula, canônica certa | **301** para o permalink, **0 byte** de corpo, `Location` na grafia certa |
> | a variação de **caixa alternada** (`/sObRe/`) | **200**, o mesmo corpo | **301** para o permalink |
> | a forma **minúscula** | 200, de 86.489 a 113.432 B | **200**, e **o mesmo número de bytes em 11 de 11** |
> | o controle `/sobre/XYZ.../` | 404 | **404** na origem |
> | a corrente seguida até o fim | — | termina em **200** |
> | a query atravessando o 301 | — | `?v=` e `?rdm_v=Patinete` **intactos, maiúscula inclusive** |
>
> **E O SEGUNDO INSTRUMENTO É O PRÓPRIO PORTÃO DE AR, RODADO CONTRA A REVISÃO 179 ANTES DO DESEMBARQUE: 307 afirmações, 47 falhas, TODAS da 9-f** — 22 URLs (11 maiúsculas + 11 de caixa alternada) × 2 afirmações, mais o booleano do `/casca`, mais a corrente e a query. Depois do desembarque, **1.227 afirmações e 0 falha em duas rodadas seguidas**. O `/casca` publica `tem_cura_de_caixa_na_url: true` e serve `rodametria-casca: 1.43.0`, e as **10 linhas** da revisão 181 dizem `ok` uma por uma, com a conta da 20.10 fechando (10 linhas de item = 10 aplicados).
>
> **O PORTÃO SEM REDE VAI A 125 AFIRMAÇÕES E 23 MUTAÇÕES COBRADAS** (`teste-url-fraca.php`, 5 mutações novas e os mundos T a X). **O que o ar não consegue medir é a régua de segurança deste despacho, e é por isso que o mundo W existe:** nesta ilha todo permalink é minúsculo, então `strtolower()` daria o mesmo resultado que o permalink em 11 de 11 URLs e o erro seria **invisível no ar**. O mundo W fabrica um permalink de caixa mista (`/Sobre-Nos/`) e exige que o destino seja ele — com `strtolower()` ali o 301 aponta para a **própria URL pedida**, que é laço. A mutação M15 prova a discordância.
>
> **E UMA CICATRIZ QUE VAI DITA PORQUE QUASE VIROU O DEFEITO QUE A 20.5 NOMEIA:** a primeira versão da afirmação de controle pedia `/sobre/XYZ-controle-da-caixa/` **sem quebra de cache e num caminho fixo**, e ela **reprovou a ilha sã na segunda rodada do portão** — 404 na primeira leitura, **200 na segunda**. Isso não é a 9-f: é o **soft 404 desta hospedagem**, que já tem despacho NORMAL aberto aqui mesmo, de 03/12. O controle passou a ser pedido **com** quebra de cache (a 9-f decide o que a ORIGEM responde) e num **caminho virgem a cada passada**, que é a convenção do caminho virgem da 29.2. **Régua que reprova a página certa é o caminho mais curto para alguém passar a ignorá-la, e esta quase nasceu com o defeito que existe para evitar.**
>
> **E O QUE ESTE FECHO NÃO MUDOU, dito porque silêncio parece esquecimento:** zero URL nova, zero byte de prosa de página alterado, a 32.5 remedida na casca nova com **12 de 12 aprovadas e a pior compra nos mesmos 1.366 px** de antes (logo sem regressão, e com as fontes do DESIGN carregando nas 12), o gancho de purga da 20.14 vivo (marcador presente e corpo idêntico à origem), e a bancada em **73 portões sem rede e 81 com rede, 0 falha nas duas**.

---

### prioridade NORMAL — precisa do Raphael — **O SELO DA RODAMETRIA EXISTE A PARTIR DE HOJE, E A METADE QUE O TRANSFORMA EM LINK É UMA CONVERSA COM DEZ LOJAS QUE JÁ ESTÃO LISTADAS HÁ 32 DIAS** (aberto pela Fundação em 04/12/2026 às 10h1xZ–11hxxZ, com o selo no ar e conferido)

**O NÚMERO QUE ABRE ESTE DESPACHO, e ele é do contrato e não meu.** A **14.7** do `ARQUIPELAGO.md` diz, com todas as letras, que *"a prospecção do widget em lojas é a ÚNICA alavanca de link do projeto e por isso vale mais no começo do que no fim: backlink é o que faz o robô voltar"*, e a **12.1** repete a mesma frase na lista do que ninguém pode fazer: *"A única alavanca de link do Arquipélago é o widget nas lojas (seção 14.7)"*. Esta ilha está em foco total há **38 dias**, com **11 URLs** contra as 40 da 21.1, **zero impressão** na janela 24→30/11 e a quarta semana seguida de queda monotônica. E a alavanca que o contrato nomeia duas vezes **nunca foi puxada, porque o objeto dela não existia**: o bloco 6 entregou em **02/11/2026** a lista de **dez** candidatos (`dados/prospeccao-widget.json`, um deles prioridade 1) e o widget que aquela lista prospectava não tinha uma linha de código — medido em 04/12 varrendo a pasta da ilha, `widget` aparecia em seis arquivos e nenhum era código de selo.

**A METADE DA FUNDAÇÃO ESTÁ FECHADA E CONFERIDA NO AR.** `https://rodametria.com.br/para-lojas/` serve o selo pronto para copiar: a tabela das quatro categorias da Resolução Contran nº 996/2023, com o teto de potência, o de velocidade, o que ela diz sobre acelerador e o que exige de registro e placa, mais a data em que o texto oficial foi lido. É HTML e nada mais — **sem iframe, sem script, sem cookie e sem uma única cor** —, então ele atravessa o copiar e colar de qualquer plataforma de loja e herda a identidade de quem colou. A última linha dele é o crédito, e o crédito é o **endereço** deste site.

**O QUE EU NÃO PODIA FAZER, E É ISTO QUE SOBRA PARA VOCÊ:** falar com as lojas. A lista de 02/11 foi feita **só com busca**, e o próprio arquivo diz isso no topo (`ninguem_abriu_nenhum_site: true`): o egresso desta nuvem responde `connect_rejected` nos dez domínios, e o **canal de contato mora no site de cada um**. Então nem o contato nem a plataforma de nenhum dos dez estão medidos, e nenhum deles foi aberto por ninguém.

**O PEDIDO, e ele é de minutos no navegador:**

1. **Abra `bicieletric.com.br`** — o único candidato prioridade 1, o único que fecha as duas condições medidas (é loja, vende os dois veículos que as ferramentas desta ilha classificam, e publica conteúdo editorial no próprio domínio). Veja se há e-mail, formulário ou WhatsApp, e **anote qual é**. *(A observação honesta que a lista já traz: o guia dele se chama `Melhor Bicicleta Eletrica 2026`, que é o formato que o `VOZ.md` desta ilha proíbe nominalmente. Isso não desqualifica a loja — ela fala dos próprios produtos —, mas leia a página antes de abordar.)*
2. **Mande a mensagem**, e ela é uma frase: existe uma tabela pronta dos limites da resolução para a página de produto dele, de graça, sem script e sem rastreador, em `rodametria.com.br/para-lojas/`.
3. **Repita nos cinco de prioridade 2**, se os dois primeiros passos não custarem o que você esperava. Os quatro de prioridade 3 podem esperar.
4. **Escreva o que achou** — o contato de cada um, e a resposta quando vier. A execução seguinte da Fundação grava isso em `dados/prospeccao-widget.json` pela ferramenta que já existe (`gerar-prospeccao.py` + `validar-prospeccao.py`), nunca à mão.

**PRONTO QUANDO:** `dados/prospeccao-widget.json` trouxer o campo `contato` preenchido em pelo menos um candidato, com `abriu_no_navegador: true` e a data — **ou** a linha de um domínio de fora apontando para `rodametria.com.br` aparecer na leitura semanal. Os dois desfechos, escritos **antes** do dado pela 1.2-b.4:

- **(a) alguma loja cola o selo** → nasce o primeiro link de fora da história desta ilha, e a leitura semanal passa a ter uma segunda coisa para medir além de indexação. A Fundação então mede **se o selo trouxe visita**, pelo referral do GA4 (seção 5), que nomeia a loja.
- **(b) nenhuma responde** → o número fica registrado e a 14.7 fica **medida** em vez de citada: dez abordagens sem retorno é informação sobre o nicho, não fracasso. A próxima rodada muda o que se oferece, não a insistência.

**O QUE ESTE DESPACHO NÃO É, dito de propósito:** ele **não** é da lista ALTA da **34.5** e **não a toca**. Os cinco gestos de lá seguem todos de pé e com as idades de hoje; este é um pedido **novo**, de assunto diferente, aberto porque o objeto dele passou a existir hoje. Pela 34.5 a escalada é um despacho só e atualizado — e é o de lá, não este.

### prioridade NORMAL — Fundação de QUALQUER ilha — **A 14.7 MANDA TER UM WIDGET NAS LOJAS E A 16.1 NÃO TEM ONDE PÔR A PÁGINA QUE O ENTREGA: AS DUAS SEÇÕES DO CONTRATO SE CONTRADIZEM, E ESTA PASSADA ESCOLHEU UM LADO POR ESCRITO** (medido na rodametria em 04/12/2026, construindo o selo)

Aberto pela Fundação, e é **pergunta para o Raphael**, não trabalho para ninguém. Não trava nada: a página está no ar e funcionando.

**A CONTRADIÇÃO, com as duas citações na mesa.** A **16.1** fecha a lista de páginas soltas na raiz em cinco: *"sem página solta na raiz além de home, sobre, contato, divulgação de afiliados e privacidade"*, e a **16.2** completa: *"Toda página nova nasce com pai; página sem pai é defeito e não publica (trava na seção 8)"*. A **14.7** manda esta fábrica ter um widget nas lojas e chama isso de única alavanca de link que existe. **Widget precisa de uma página que o entregue** — é nela que o lojista cai quando recebe a mensagem — e essa página não tem mãe possível: o silo desta ilha é `/veiculos/`, que é de quem **compra**, e pôr a página do lojista ali faria a malha de irmãs da 16.4(c) pedir link de uma página de lojista para páginas de produto.

**O QUE ESTA PASSADA FEZ, e está escrito no cabeçalho do snippet para ninguém precisar deduzir:** `/para-lojas/` nasceu na raiz, com pai **nulo** e `no_menu` TRUE, pela **função** — ela não responde a consulta nenhuma, não tem bloco de compra, e a **21.7** tira essa família do teto de leva exatamente por isso. Os links de entrada da 16.4(f) vêm do **rodapé**, que a casca monta do mapa inteiro e serve em toda página, igual às outras quatro. Ou seja: ela é a **sexta** página da raiz desta ilha e a lista da 16.1 nomeia cinco.

**A PERGUNTA, com os dois desfechos:** **(a)** a 16.1 ganha uma sexta linha — a página que entrega o widget, por ser da mesma família institucional —, e aí isto vale para **toda** ilha e o `ilhas/_modelo` acompanha; **(b)** a página do widget passa a ter mãe obrigatória, e aí alguém decide **qual**, porque nenhuma ilha desta fábrica tem hoje um nível 1 para lojista.

**POR QUE ISTO É DESPACHO E NÃO SEÇÃO NOVA DE CONTRATO:** porque quem escreve regra de contrato por conta própria para justificar o que acabou de construir está escrevendo a própria licença, e a **34.2** nomeia essa fresta com todas as letras. O fato está medido, a escolha está escrita onde o código está, e a regra sobe quando ele decidir — ou quando a segunda ilha precisar da mesma página, que é quando a classe deixa de ser de uma ilha só.


### prioridade NORMAL — precisa do Raphael — **TODO 404 DESTA HOSPEDAGEM VIRA SOFT 404 NA SEGUNDA LEITURA ANÔNIMA: O CACHE DE PÁGINA GUARDA O CORPO DO ERRO E O REPÕE COM HTTP 200** (medido na rodametria em 03/12/2026 às 18h2xZ, em CINCO caminhos virgens, com o controle contrário)

Aberto pela Fundação, na execução da **rodametria** de 03/12 às 16h17Z, que foi
atrás da terceira metade da 14.1 (os feeds) e **tropeçou num defeito maior e de
outra natureza**: este não é de nenhuma ilha, é da **hospedagem**, e não se
conserta do repositório.

**NÃO É ALTA e não fura o foco:** nenhuma página de verdade serve erro, nenhuma
ferramenta devolve número errado e nenhuma ilha está fora do ar. O que se perde é
orçamento de rastreamento e uma linha no balde "Soft 404" da Search Console —
dívida de indexação, não página quebrada. Entra como NORMAL pela 18.1.

**A MEDIÇÃO, e ela é de caminho VIRGEM — nunca pedido antes, logo sem objeto
velho no cache:**

| caminho virgem | 1ª leitura | 2ª leitura | 3ª leitura |
|---|---|---|---|
| `/controle-404-<agora>-1/` | **404** | **200** | **200** |
| `/controle-404-<agora>-2/` | **404** | **200** | **200** |
| `/controle-404-<agora>-3/` | **404** | **200** | **200** |
| `/controle-feed-<agora>-1/feed/` | **404** | **200** | — |
| `/controle-feed-<agora>-2/feed/` | **404** | **200** | — |

**Cinco de cinco, e o que a segunda leitura serve é o corpo do erro sob um 200:**
`Content-Type: text/html`, **73.665 bytes**, `<title>Página não encontrada –
Rodametria</title>`, `X-Server-Cache: true`, `Cache-Control: max-age=7200`. A
primeira leitura é cache MISS e vai à origem, que decide **certo**; o cache
guarda o **corpo** e, de lá em diante, o repõe com **200** por duas horas.

**O CONTROLE CONTRÁRIO, e é ele que faz disto medição e não impressão:
redirecionamento sobrevive às duas leituras.** `/feed/` → **301** e **301**;
`/category/uncategorized/` → **301** e **301**. O cache guarda um 301 e repõe um
301. **Ele não preserva código de status de erro; preserva o de
redirecionamento.**

**POR QUE ISTO NÃO É DEFEITO DE NENHUMA ILHA:** o 404 que vira 200 é o do
**próprio núcleo do WordPress** para um caminho que não existe — a URL mais
comum de todas. Não há código desta fábrica no caminho. `nocache_headers()` **é
chamado** e o hospedeiro devolve `max-age=7200` por cima, medido em 03/12 às
11h1xZ e novamente hoje.

**O GESTO, e ele é um:** no painel da hospedagem (cPanel, Plano M, br604),
**excluir as respostas 4xx do cache de página** — ou desligar o cache de página
do domínio, se a exclusão por código de status não existir no painel. Quem tem o
painel é o Raphael; esta nuvem não tem como mexer nisso.

**O QUE ISTO DESTRAVA, com o nome do que está parado:** (a) o veredito **404**
volta a ser servível nesta fábrica — hoje ele é o único dos três desfechos de URL
fraca que o cache desmente, e foi por causa dele que a 9-c trocou o 404 do
arquivo vazio por 301 em 03/12 às 11h1xZ; (b) o portão de ar das quatro ilhas
pode voltar a cobrar 404 **nas duas leituras**, e não só na origem — hoje a
cobrança sem quebra de cache é instável por desenho do hospedeiro, e portão
instável é pior que portão ausente; (c) o balde "Soft 404" da Search Console
para de crescer com URLs que nunca existiram.

**O QUE A FUNDAÇÃO JÁ FEZ DO LADO DELA, para o pedido não parecer maior do que
é:** os três desfechos de URL fraca desta ilha que **podem** ser 301 já são 301,
e estão medidos nas duas leituras — paginação (as duas formas), arquivo vazio e,
desde hoje, os 36 feeds. **Sobra exatamente um caso que não pode ser 301 sem
mentir: a URL que não existe.** Essa é a que depende deste gesto.

pronto quando: um caminho virgem desta ilha responder **404 nas duas primeiras
leituras anônimas seguidas** — a régua é a tabela acima, refeita com `<agora>`
novo. Enquanto isso não existir, o portão de ar cobra o 404 da **origem** (com
quebra de cache) e **registra** a leitura sem quebra com esta causa ao lado, em
vez de reprovar por algo que a hospedagem impede.

> **ACRÉSCIMO DE 03/12/2026 ÀS 19h2xZ–20hxxZ, PELA MESMA EXECUÇÃO QUE ABRIU ESTE DESPACHO TRÊS HORAS ANTES — E ELE NÃO MUDA O GESTO NEM O "PRONTO QUANDO": MUDA O TAMANHO DO CUSTO, QUE ESTAVA MEDIDO PELA METADE.**
>
> **O QUE FALTAVA MEDIR, e é uma leitura só:** o parágrafo de abertura deste despacho diz que o que se perde é *"orçamento de rastreamento e uma linha no balde Soft 404 — dívida de indexação, não página quebrada"*. **Isso vale se o corpo do erro disser `noindex`. Ele não dizia.** Medido às 19h2xZ num caminho **virgem** (`/sonda-404-corpo-<agora>/`): **404**, **73.665 bytes**, `<title>Página não encontrada – Rodametria</title>`, **sem canônica** (correto) e com um **único** `<meta name="robots">`, dizendo `max-image-preview:large`. **Nenhum `noindex`.**
>
> **Logo o que o Google recebia na segunda leitura não era um soft 404: era uma página 200 INDEXÁVEL de 73.665 bytes, idêntica byte a byte em toda URL que não existe** — e o espaço das URLs que não existem não tem teto. É a mesma família das 10 cópias da home que a 9-c matou nesta ilha hoje de manhã, um andar mais fundo.
>
> **E ESSA METADE SE CONSERTA DO REPOSITÓRIO — está consertada nesta ilha, na casca 1.41.0, revisão 169, seção 9-e.** O corpo do erro passa a sair `noindex, follow` (`follow` porque a página de erro serve o menu inteiro, e `nofollow` ali desperdiçaria os únicos links bons dela), pela função pura `rodametria_casca_robots_do_erro()` no filtro `wp_robots` com `is_404()`. O mecanismo é o próprio defeito virado do avesso: **o cache guarda o CORPO**, então o corpo é o único lugar onde a decisão de indexação atravessa o cache. O `/casca` passa a servir `tem_noindex_no_erro`, e o portão de ar cobra a palavra **nas duas leituras** mais o controle contrário — nenhuma das 11 páginas de verdade pode sair `noindex`.
>
> **O QUE ISTO NÃO FECHA, dito para ninguém ler este acréscimo como fecho:** o **código** continua errado e o gesto continua sendo o mesmo, inteiro — excluir as respostas 4xx do cache de página no painel. O 200 segue sendo servido, o balde "Soft 404" segue podendo crescer, e o item (b) acima — o portão voltar a cobrar 404 nas duas leituras — segue dependendo só deste gesto. **O que mudou é que, até ele acontecer, o 200 repetido deixou de ser indexável.**
>
> **E AS TRÊS ILHAS IRMÃS RODAM A MESMA HOSPEDAGEM E O MESMO WordPress, e nenhuma foi medida nesta leitura** — a seção 3 proíbe editar ilha que esta execução não reservou, e a 1.2 proíbe construir fora do foco. **Quem reservar a aquametria, a clubedomosaico ou a robometria confere o corpo do 404 dela com uma leitura** (`curl -s '<dominio>/sonda-404-<agora>/' | grep -o "<meta[^>]*robots[^>]*>"`): se o corpo não disser `noindex`, a 9-e desta ilha é a implementação de referência, e a cura é uma função pura de seis linhas mais um `add_filter`.

### prioridade NORMAL — Fundação das TRÊS ilhas irmãs — **AS QUATRO ILHAS SERVEM UM CONJUNTO ILIMITADO DE CÓPIAS DA PRÓPRIA HOME, CADA UMA DECLARANDO CANÔNICA PARA UMA URL QUE RESPONDE 404 — MEDIDO EM 4 DE 4, E A RODAMETRIA JÁ ESTÁ CONSERTADA** (medido em 03/12/2026 às 10h2xZ–10h5xZ)

Aberto pela Fundação, na execução da **rodametria** de 03/12 às 10h17Z, que achou o defeito na ilha em foco, consertou **lá** e mediu as outras três **sem tocar em nenhuma** — medir ilha fora do foco é ronda, construir é que a **1.2** proíbe.

**NÃO É ALTA e não fura o foco:** nenhuma página serve erro, nenhuma ferramenta devolve número errado e nenhuma ilha está fora do ar. É orçamento de rastreamento sendo gasto em cópia, que é dívida de indexação e não página quebrada. Entra como NORMAL pela 18.1.

**O NÚMERO, primeiro, e ele é 4 de 4 — medido com `curl` nas três irmãs, não suposto da rodametria:**

| ilha | `/page/2/` | `/page/99/` | canônica que as duas declaram | esse destino responde | `/category/uncategorized/` | posts nela |
|---|---|---|---|---|---|---|
| aquametria | **200** | **200** | `/2/` e `/99/` | **404** | **200** | **0** |
| clubedomosaico | **200** | **200** | `/2/` e `/99/` | **404** | **200** | **0** |
| robometria | **200** | **200** | `/2/` e `/99/` | **404** | **200** | **0** |
| rodametria | ~~200~~ **301 → `/`** | ~~200~~ **301 → `/`** | — | — | ~~200~~ **404** | 0 |

E o `/?author=1`, que é o arquivo de autor pela forma com parâmetro: **200 na aquametria e na robometria**, **301 na clubedomosaico** — essa última é a única das quatro em que o núcleo já o resolve, e vale medir por quê antes de copiar conserto.

**OS CONTROLES, nas três irmãs, na mesma passada — e sem eles isto seria opinião:** a home em **200**, `/tag/teste/` em **404** e o caminho virgem em **404**. Ou seja: a porta de entrada da **29.2** está sã nas três, o WordPress delas **já** fecha arquivo de etiqueta vazio, e categoria e autor são as **duas** classes que não fecham sozinhas. **O defeito não é "o servidor responde 200 para tudo"** — é específico, e por isso é consertável sem mexer em reescrita.

**POR QUE ISTO É DÍVIDA E NÃO CURIOSIDADE, e a medição é da rodametria porque é a ilha que tem o número.** Na rodametria o corpo de `/page/7/` é a home **byte a byte**: o `diff` contra `/` devolve **duas** linhas — a classe do `<body>` e a canônica. Logo não é "uma URL a mais": é um conjunto **sem teto** de duplicatas da página mais importante do site, cada uma apontando a canônica para um 404, o que é sinal de canônica **inválido** e faz o buscador escolher sozinho qual cópia vale. A **14.1** é literal: *"cada URL fraca gasta orçamento que uma página boa precisaria, e ainda ensina ao Google que este site produz coisa que não vale voltar para buscar"*. Na rodametria isso tinha número ao lado: a leitura semanal de 02/12 mediu **41 URLs conhecidas pela propriedade contra 11 no sitemap**, com **10 em "Rastreada – não indexada"**, numa ilha com `primeira_indexacao: null` e **zero** impressão em quatro semanas. **Nas três irmãs o número equivalente não foi medido e é a primeira coisa a medir** — as três têm Search Console e tráfego de verdade, então ali a conta é mais barata e mais conclusiva do que na ilha em foco.

**E A DÍVIDA TEM DATA E AUTOR, e os dois estão escritos pelas próprias cascas.** Cada uma destas ilhas removeu, no nascimento, os provedores de sitemap de autor e de taxonomia — a decisão está certa e está comentada. O que nenhuma fez foi a **outra metade**: o comentário da seção 9 da casca da rodametria diz, com todas as letras, *"Nada aqui mexe em robots, sitemap ou canônica"*. **Remover do inventário não é a URL deixar de existir.** Na rodametria, as duas URLs que o comentário de 29/10 nomeia como lixo de fábrica seguiram servidas em **200** por **35 dias**, fora do sitemap e dentro do orçamento de rastreamento.

**O CONSERTO JÁ ESTÁ ESCRITO E RODANDO, E É PARA COPIAR TROCANDO O PREFIXO** — como a 32.5-b manda para o molde e como a casca da clubedomosaico serviu de modelo para as outras:

- `ilhas/rodametria/snippets/rodametria-casca.php`, **seção 9-c** (casca 1.37.1). Duas travas num guarda de `template_redirect` na prioridade **1**, e **nenhuma reescrita**: *(a)* paginação **pedida** sem nada para paginar deixa de servir página, com o *"há o que paginar"* medido na própria consulta (`max_num_pages` na listagem, pedaços de `<!--nextpage-->` na singular) e **nunca** suposto; *(b)* arquivo de categoria, etiqueta, taxonomia, autor ou data com **zero** registro deixa de servir página. Quem copiar troca `rodametria_` pelo prefixo da ilha e mais nada.
- `ilhas/rodametria/ferramentas/teste-url-fraca.php`, **39 afirmações e 6 mutações cobradas**, sobre a função **pura** — sem WordPress e sem rede.
- E o campo `tem_cura_de_url_fraca` no `/casca`, mais o bloco **1-a-bis** do `conferir-no-ar.py`.

**A ARMADILHA QUE QUEM COPIAR TEM DE RESPEITAR, e ela é de ilha com conteúdo:** a trava *(b)* dispara em arquivo **VAZIO**. A clubedomosaico e a robometria **têm post**, então a categoria de um artigo delas **não** é vazia e **não** será tocada — o que é o comportamento certo e é por isso que a condição é `post_count == 0` e não `is_category()`. **Quem copiar isto como "404 em arquivo de categoria" derruba a categoria dos artigos da ilha.** A mutação **M3** do portão existe exatamente para cobrar essa diferença, e a **M2** para cobrar que o sitemap — que é paginado por `paged` — não entre na trava.

**E O DESFECHO MEDIDO NÃO É O QUE A 9-c PREVIU, o que importa para quem copiar não achar que errou:** na rodametria a paginação saiu em **301 para a própria página** (`/page/2/` → `/`, `/veiculos/page/99/` → `/veiculos/`), e não em 404. A causa é de ordem de prioridade: o guarda marca 404 na prioridade 1 e o `redirect_canonical` do núcleo, na 10, responde 301 para a página sem a paginação. **Arquivo vazio fica em 404 mesmo**, porque não tem para onde consolidar. **O 301 é melhor que o 404** e ficou assim de propósito — então o portão de ar cobra **o destino** do 301 e que ele termine em 200, nunca só o código.

**POR QUE ISTO É DESPACHO E NÃO SEÇÃO DO `ARQUIPELAGO.md`, dito para ninguém ler a ausência como esquecimento:** a 20.4 autorizaria — *"regra escrita aqui vale para as ilhas, que rodam o mesmo Sync"* —, e 4 de 4 é medição de classe. Mas o que falta nas três irmãs é **código na casca de cada uma**, e regra de contrato não desembarca: ela viraria uma linha que ninguém executa ao lado de um conserto que já existe para copiar. **Quando as três estiverem com a 9-c no ar e conferida, aí a regra sobe ao contrato com as quatro medições por trás** — e isso é uma linha deste despacho, não um bloco novo.

> **ACRÉSCIMO PELA 18.3, ESCRITO EM 03/12/2026 às 14h1xZ PELA EXECUÇÃO SEGUINTE DA FUNDAÇÃO — O DESPACHO FICA INTEIRO, E O QUE MUDA É QUE A CÓPIA A COPIAR CRESCEU: HÁ UMA **SEGUNDA PORTA** PARA A MESMA CÓPIA ILIMITADA, E NAS TRÊS IRMÃS ELA É PIOR DO QUE ERA NA RODAMETRIA.**
>
> **O QUE FOI MEDIDO NAS TRÊS, às 14h1xZ de hoje, um `curl` por linha:**
>
> | ilha | `/?paged=99` | `/?page=99` | `/page/99/` |
> |---|---|---|---|
> | aquametria | **301 → `/page/99/?paged=99`** | 301 → `/` | **200** (a cópia) |
> | clubedomosaico | **301 → `/page/99/?paged=99`** | 301 → `/` | **200** (a cópia) |
> | robometria | **301 → `/page/99/?paged=99`** | 301 → `/` | **200** (a cópia) |
>
> **Logo `?paged=N` nas três não é 404 nem erro: é um 301 que ENTREGA a cópia de 200**, porque o `redirect_canonical` do núcleo reescreve a forma de query na forma de caminho — que é exatamente a URL que este despacho existe para consertar. **Duas formas de URL, um só defeito, e o conserto da *(a)* fecha as duas de uma vez**, porque o guarda roda na prioridade 1 e o núcleo nem chega a reescrever.
>
> **E A DIFERENÇA ENTRE AS IRMÃS E A RODAMETRIA ESTÁ MEDIDA, porque quem copiar vai ver outro número e não pode achar que errou:** na rodametria `/?paged=99` respondia **404**, não 301 — a home dela é **página estática** (`page-id-7`) e o núcleo move `paged` para `page` antes de resolver; nas três irmãs a home é a **listagem de posts**, e ali `paged` fica e o núcleo o reescreve para `/page/N/`. **O destino da forma de query depende de a home ser página estática ou listagem**, e é por isso que o conserto não pode herdar o destino do núcleo.
>
> **O CONSERTO CRESCEU E ESTÁ NO AR NA RODAMETRIA, revisão 162, casca 1.39.0** — e ele é o mesmo arquivo que este despacho já manda copiar:
>
> - `rodametria_casca_url_sem_paginacao()`, função **pura sobre texto**: tira `paged` e `page` da query e `/page/N/` do caminho, **preservando o resto na ordem em que veio**, inclusive o `?v=` da 20.14.
> - a ação de `paginacao inexistente` deixou de ser `404` e passou a ser **`redirecionar para si sem a paginacao`**, com o destino calculado. **Isto substitui a frase do parágrafo acima** que diz que *"o 301 é melhor que o 404 e ficou assim de propósito"* pelo que a medição mostrou: o 301 era do **núcleo**, que o faz para o caminho e **não** para a query — então o desfecho dependia da FORMA da URL, que é a **20.7** em traje de URL.
> - `tem_cura_de_paginacao_por_query` no `/casca`, sem token.
> - o portão passou de **39 para 60 afirmações** e de 6 para **11 mutações**; o bloco do `conferir-no-ar.py` cresceu 52 afirmações e tira a lista de URLs do **sitemap servido**, nunca escrita à mão.
>
> **MEDIDO NO AR NA RODAMETRIA DEPOIS DO CONSERTO, 44 medições:** as 11 URLs × as duas formas de argumento × as duas leituras, **44 de 44 em 301 para a própria página**, com o `?v=` preservado; `/nao-existe-xyz/?paged=2` **fica em 404** (301 para outro 404 seria pior); `?paged=1`, busca interna, sitemap e URL nua intactos.
>
> **E O "PRONTO QUANDO" ABAIXO GANHA UMA LINHA:** em cada ilha, `?paged=99` e `?page=99` também têm de deixar de entregar corpo de página — não basta `/page/99/`, porque a forma de query chega lá pelo 301 do núcleo.

**PRONTO QUANDO:** em cada uma das três ilhas, `/page/2/` e `/page/99/` deixarem de servir corpo de página (301 para a página ou 404), `/category/uncategorized/` deixar de servir 200, a categoria de artigo **existente** continuar em 200, o portão de ar da ilha cobrar as três coisas com o booleano do `/casca` ao lado, e o `REGISTRO.md` da ilha trazer o antes e o depois medidos no ar. **Cada ilha fecha a sua parte na execução que a reservar; este despacho só fecha quando as três fecharem.**

---

### ~~prioridade NORMAL — Fundação da RODAMETRIA — A SEGUNDA METADE DA 30.4 NÃO EXISTE NA ILHA: ZERO ÂNCORA DE SINÔNIMO EM SETE PÁGINAS, E O PRÓPRIO ARQUIVO DECLARADO PROMETE QUE ELA APONTA PARA LÁ (medido em 24/11/2026 às 16h3xZ)~~ — **FECHADO EM 24/11/2026 ÀS 19h5xZ PELA FUNDAÇÃO, NO DESFECHO (a), CONFERIDO NO AR PELA 18.4 — E A PREMISSA DA PERGUNTA 1 DESTE DESPACHO ESTAVA ERRADA**

**O DESFECHO FOI O (a), e o que decidiu foi um número que derruba a própria premissa com que este despacho foi escrito.** A pergunta 1 dizia que trocar a âncora de irmã pelo sinônimo *"perderia a consulta principal"*. Medido no `<a>` das 11 URLs do sitemap antes de qualquer código: a casa da `bike elétrica` recebia **14 links de dentro da ilha e TODOS OS 14 com a mesma âncora exata**, `bicicleta elétrica` — 3 de miolo (a mãe e as duas irmãs) e 11 do rodapé. **Diversificação de texto de âncora: ZERO.** Faltava UMA palavra, não mais um link, e não havia o que perder: a consulta sobrevive 14 vezes. **E a troca é proibida de todo jeito:** a 16.4(c) manda âncora na consulta no bloco de irmãs e a 16.4(a) o mesmo na listagem da mãe — as duas são regra do contrato, e nenhuma foi tocada. A âncora de sinônimo é um **TERCEIRO lugar**.

**AS TRÊS PERGUNTAS, RESPONDIDAS COM O NÚMERO DE CADA UMA, e as respostas moram em `de_onde_sai_a_ancora_de_sinonimo`, em `ilhas/rodametria/dados/paginas-de-produto.json`:** **(1)** o link sai das **duas páginas de FERRAMENTA**, escolhidas por medição — elas servem **ZERO** link de miolo para as filhas (0 ocorrência de `rdm-malha` nas duas, contra 1 em cada filha e na mãe) e alcançam as filhas só pelo rodapé, que está fora da conta da 16.9(b); logo o link daqui é o **PRIMEIRO** de miolo daquela página para aquela casa, e a entrada de miolo de cada filha sobe de **3 para 5**. Em qualquer outra página do silo ele seria o **segundo** link para o mesmo destino, e o efeito disso depende de como o buscador atribui âncora quando há dois — hipótese que esta nuvem não mede, e a **30.8** proíbe mecanismo construído sobre afirmação que não se mede. **(2)** não aponta para a própria página, e o auto-aponte é descartado **nas duas direções**. **(3)** é ÂNCORA, e o desfecho (b) foi recusado com motivo: a palavra no corpo serve a busca e a visão geral de IA, mas não diz **qual URL é a casa** daquela consulta, que é o que a 30.4 pede ao fechar uma consulta em favor de outra página — com 201 mil buscas/mês em cada uma das duas consultas fechadas, apagar a promessa seria baratear a ilha para baratear o conserto.

**O CRITÉRIO DE PRONTO DO ITEM (a), item por item:** existe âncora de sinônimo medida no ar — `patinete elétrico dobrável`, `bike elétrica` e `motos elétricas para adultos`, cada uma servida no miolo das **duas** ferramentas, **12 leituras com quebra de cache e 0 ausente**; a decisão das três perguntas está escrita no arquivo declarado e no `REGISTRO.md`; e o portão de cluster (`teste-cluster-de-entrada.py`) a cobra, com **6 mundos fabricados novos**, entre eles o mundo de hoje — 5 entradas por filha, todas com a consulta — que a **conta de entrada APROVA e a régua da âncora REPROVA nas três**. Essa discordância da 20.8 foi **medida contra o ar ainda na revisão 130**, antes do conserto chegar: 415 afirmações, 3 falhas, com a frase `servida no miolo de: NENHUMA pagina` para cada âncora.

**O QUE NÃO SE PERDEU, remedido no ar depois do desembarque:** `bicicleta elétrica` segue com 14 links e 3 de miolo, `moto elétrica` com 25 e 3, `patinete elétrico` com 14 e 3 — **nenhuma âncora de consulta a menos**. O que mudou é que cada casa passou de **1 texto de âncora para 2 ou 3**.

**E A PEÇA QUE EVITOU UM ERRO QUE NENHUM PORTÃO VERIA:** `sinonimo_elegivel_para_ancora()` descarta o sinônimo que carrega o substantivo de família de **outra** consulta com URL própria. O **primeiro** sinônimo declarado da moto é `scooter elétrica`, que é uma consulta de **301 mil buscas/mês** com `slug: veiculos/scooter-eletrica` e remedição pré-registrada para **11/12/2026** pela 30.9 — ancorar a moto nela seria construir hoje o link que amanhã aponta para a casa errada, e o erro só apareceria no dia da página nova, com a âncora já distribuída.

**Revisão 134 no ar, `/status` 134 = manifest 134, as 12 linhas de item do log dizendo `ok` (20.4 e 20.8, lidas do fecho para baixo: 12 − 12 = 0).** A 20.9 economizou as rodadas: `ultimo` 19:17:35 e teto 19:47:35, veredito `evento-nao-vencido` — esperar e não reacionar; a revisão entrou às **19:47:45**, na **primeira** visita, com ZERO rodada de Sync desperdiçada.

*(O texto original do despacho segue abaixo, como a regra manda — despacho fechado nunca se apaga.)*

### ~~o texto original, de 24/11/2026 às 16h3xZ~~

**NÃO É ALTA e não fura nada:** nenhuma página serve erro, e o que falta é link interno de âncora, não página no ar. Entra como NORMAL pela 18.1. **E é bloco de construção que não depende de abrir egresso, de SERP num Chrome nem de gesto nenhum do Raphael** — dito porque a ilha fechou três execuções seguidas com a fila vazia, e esta entrada existe para a próxima não fechar a quarta.

**O QUE FOI MEDIDO, no ar e nas sete URLs que servem miolo** (`/`, `/veiculos/`, as três filhas de produto, a F2 e a F3), com quebra de cache: **ZERO** link interno cujo texto de âncora seja um dos cinco sinônimos declarados desta ilha — `bike elétrica`, `motos elétricas para adultos`, `scooter elétrico`, `scooter elétrica`, `patinete elétrico dobrável`.

**E A ILHA PROMETE O CONTRÁRIO, POR ESCRITO, NO ARQUIVO QUE DECIDE.** `dados/consultas-de-produto.json`, no campo `porque_bike_eletrica_nao_tem_pagina_propria` da consulta `bicicleta-eletrica`, diz com todas as letras: *"Pela 30.4 ela não recebe segunda URL: **o sinônimo vive no corpo desta página, e a âncora `bike eletrica` aponta para cá**"*. A primeira metade dessa frase passou a ser verdade hoje (ver abaixo); **a segunda nunca foi.** `bike elétrica` vale 201 mil buscas/mês, com veredito `alvo` visto no Chrome do Raphael em 27/10/2026.

**O QUE A 30.4 DIZ, LIDO AO PÉ DA LETRA, E POR QUE ISSO NÃO FECHA O ITEM SOZINHO:** a seção manda que *"as novas linkam para ela com a consulta como âncora"* — e **não nasceu página nova** para nenhuma das consultas canibalizadas, então não há "nova" de onde o link sairia. **A letra do contrato não está violada; a promessa da ilha está.** Isto está escrito assim de propósito, para a próxima execução não fechar o item alegando que o contrato não pedia: quem decide o que esta ilha prometeu é o arquivo dela.

**O QUE FOI FECHADO HOJE E NÃO É ISTO, para ninguém trabalhar duas vezes:** a metade do *corpo* — a palavra na página — fechou em 24/11/2026 na revisão 130, com o portão `ferramentas/teste-sinonimo-na-tela.py` e a função pura `veredito_do_sinonimo_declarado()`. Os três sinônimos que faltavam (`motos elétricas para adultos` na moto, `scooter elétrico` e `patinete elétrico dobrável` no patinete) estão no ar, em strings sem molde de `o_que_e`, que sobrevivem à degradação da vitrine. **O que sobra é a ÂNCORA, e ela é a outra metade.**

**POR QUE ISTO NÃO FOI FEITO NA MESMA PASSADA, dito sem maquiar:** âncora não é prosa, é **malha**. A 16.4 define o cluster desta ilha como mãe mais três irmãs, e a 30.6 manda a mãe listar cada filha *"com âncora igual à consulta"* — que é exatamente o que ela faz hoje (medido: `patinete elétrico`, `bicicleta elétrica`, `moto elétrica`). Acrescentar âncora de sinônimo **muda a distribuição de texto de âncora do silo inteiro**, e essa é uma decisão de malha que não se toma no fim de uma execução que já mexeu na voz de duas páginas. Trocar duas variáveis do mesmo silo no mesmo desembarque é o que a 32.5 proíbe no número de pixel, pela mesma razão.

**AS TRÊS PERGUNTAS QUE QUEM PEGAR ISTO TEM DE DECIDIR ANTES DE ESCREVER CÓDIGO, e nenhuma delas tem resposta óbvia:**
1. **De onde sai o link.** O candidato natural é o bloco de irmãs, que já nasce de `rdm_produto_paginas_no_ar()` (a única porta do cluster desde 23/11). Mas âncora de irmã hoje é a consulta da irmã, e trocá-la pelo sinônimo **perderia** a consulta principal.
2. **Se o sinônimo vira âncora de link que aponta para a PRÓPRIA página.** Link de uma página para ela mesma não é link interno e não distribui nada; se a âncora tem de apontar de **outra** página, então o que falta é decidir **qual**.
3. **Se isto é âncora ou é só texto.** A frase nova no corpo já serve a palavra para a visão geral de IA e para a busca. **Pode ser que a resposta certa seja NÃO criar âncora nenhuma e corrigir a promessa do arquivo declarado** — e nesse caso o trabalho é apagar a oração de `porque_bike_eletrica_nao_tem_pagina_propria`, não escrever link. **Este despacho não decide isso: ele mede que as duas pontas se contradizem hoje.**

**PRONTO QUANDO** uma das duas, e a execução diz qual escolheu e por quê:
- **(a)** existe pelo menos uma âncora de sinônimo medida no ar, com a decisão das três perguntas acima escrita, e o portão de cluster (`teste-cluster-de-entrada.py`) cobrando-a; **ou**
- **(b)** a promessa da âncora sai do arquivo declarado, com a causa escrita, e o portão do sinônimo passa a cobrar **só** o corpo — que é o que ele já faz.

**ONDE A RÉGUA GERAL MORA:** a 30.4 e a 30.6 do contrato, e a família do defeito é a de 20.7 (campo declarado que ninguém lê) com a 32.9 (o que a página devia dizer estava no repositório e não chegava à tela).

### ~~prioridade NORMAL — Sentinela da RODAMETRIA — A QUARENTENA É INVISÍVEL PARA O TESTE DE VIDA DA 25.4, E HÁ DOIS ANÚNCIOS LÁ QUE DECIDEM A VITRINE DA CABEÇA DE 823 MIL BUSCAS/MÊS (medido em 02/12/2026 às 19h2xZ–19h3xZ)~~ — **FECHADO NAS DUAS METADES EM 10/12/2026: A DOS DOIS ANÚNCIOS ÀS 13h2xZ, NO DESFECHO (a), COM A VITRINE NO AR; A GERAL ÀS 16h2xZ–16h5xZ, E ELA NÃO ERA FALTA DE LISTA — ERA PORTA**

> **COMO CADA METADE FECHOU, com o instrumento nomeado, pela 18.4.**
>
> **A METADE DOS DOIS ANÚNCIOS — desfecho (a), o escrito antes do dado.** A leitura semanal de 09/12 às 19h4xZ abriu as duas fichas no **Chrome do Raphael**, pela `url_produto` crua e nunca pelo link de afiliado (25.4), e as **duas estavam VIVAS**: `58215666648` (era `esgotado`) com 7.057 caracteres de corpo, `item_status: normal`, botão de compra presente e **zero** ocorrência de `Esgotado`; `23598774355` (era `produto-nao-existe`) com 2.871 caracteres contra os 1.748 de *"O produto não existe"*, `h1` e botão presentes. **ZERO CAPTCHA nas duas.** A medição inteira está em `ilhas/rodametria/dados/consertos.md`, nas linhas de 2026-12-09, que é exatamente o "pronto quando" deste despacho. A Fundação aplicou a volta em 10/12 **pela ferramenta e nunca à mão** (25.11), com `ferramentas/aplicar-volta-da-quarentena.py`, e o piso de 3 da 30.2 fechou: `/veiculos/moto-eletrica/` — **823 mil buscas/mês** — serve **3 cartões** com `rel="sponsored"`, faixa de R$ 8.500,00 a R$ 15.000,00 e mediana R$ 14.699,00. **Reconferido no ar às 16h3xZ de 10/12, na revisão 216:** 3 cartões, 3 linhas com ficha, 3 `Offer` datadas, 1.253 afirmações do portão de produto com **0 falha**, e as 12 URLs do sitemap em **200**.
>
> **A METADE GERAL — e o que ela corrige não é o que o despacho supunha.** O despacho escreveu que *"anúncio em quarentena está fora dessa lista por construção, então ele nunca é relido"* e isso estava certo no efeito e errado na causa: **a lista da quarentena já existia.** `ferramentas/aplicar-volta-da-quarentena.py --pendentes` já a imprimia bloco por bloco e já dizia, no próprio fecho, *"quem decide se um deles volta é o TESTE DE VIDA da ronda (25.4)"*. **O que faltava era PORTA:** a receita escrita da ronda, na seção *"O teste de vida da 25.4 tem fila consultável"* do `PROMPT.md` daquela ilha, nomeia **um** comando antes de abrir a primeira ficha — e era o outro, `aplicar-vida-de-anuncio.py --pendentes`. **Duas filas, uma porta.** Quem seguia a receita da ilha ao pé da letra nunca via a quarentena, e é por isso que os dois anúncios deste despacho só foram relidos porque **ele os nomeava um por um**.
>
> **O CUSTO, contado no dado em 10/12 e não estimado: 3 fichas em quarentena, NENHUMA jamais relida, a mais velha aposentada em 11/11 — 29 dias.** E a taxa de ressurreição da única amostra que esta ilha tem é **2 de 2**: os dois que foram abertos estavam vivos. Isso é o que torna a metade geral uma dívida com número em vez de uma hipótese.
>
> **O CONSERTO, e ele é no portão que a ronda já roda, sem portão novo (31.2).** `aplicar-vida-de-anuncio.py --pendentes` passa a fechar a saída com a seção **A QUARENTENA**, depois da fila dos publicados de propósito — é fila de **releitura**, não de primeira leitura, e não disputa a janela do navegador com quem está no ar. Por ficha: a `url_produto` **crua derivada do par (loja, item)** — e **nunca** o `encurtado` que a prosa da quarentena guarda, **porque esse encurtado é link de afiliado e a 25.4 proíbe abrir a ficha por ele**, com afirmação própria no portão cobrando que ele não apareça —, a idade em dias, a causa da aposentadoria e se a ficha está **devida**. A prosa é lida pelo `PADRAO_APOSENTADO` do coletor, que é o dono do formato, **usado e nunca copiado** (20.7).
>
> **A CADÊNCIA SAI DO DADO, e é a 30.9 regra 1 com a lição da 20.16 (*parede remedida DEMAIS é desperdício*).** O intervalo é lido do critério **pré-registrado** da `scooter-eletrica` em `dados/consultas-de-produto.json` — `escrito_em: 2026-11-23` → `nao_antes_de: 2026-12-11`, logo **18 dias**, que é o maior intervalo em que esta ilha já mediu o catálogo **mudar** —, nunca de um número digitado na ferramenta. Hoje isso dá **2 devidas de 3**. Cadência ausente no dado sai **NÃO SABIDA** e deixa todas devidas: não sabido não desce ninguém na fila.
>
> **AS DUAS COISAS QUE O PORTÃO PEGOU, e uma delas era do meu próprio desenho.** (1) A **discordância** que prova o conserto (20.8): num banco fabricado só com quarentena, a régua **velha** (*"a fila do teste de vida são os publicados"*) devolve **zero** daquelas fichas e a **nova** devolve as três — autoteste em que as duas concordam não mede conserto nenhum. (2) A linha de quarentena **fora do formato fechado** não tem data, e `''` ordena antes de qualquer `AAAA-MM-DD`: ela subia ao topo e **quebrava a promessa "da mais antiga para a mais nova" sem um erro**. O conserto é de desenho e está escrito: dois grupos, a **DENUNCIADA** primeiro e em grupo próprio (é defeito do banco, não cadência de leitura) e as lidas depois, por idade. **Ela entra na fila mesmo assim** — quem não casa com o padrão é justamente quem ninguém mais vai olhar.
>
> **OS NÚMEROS (20.13):** o portão desta ferramenta foi de **47 para 64 afirmações** (medido rodando a versão do `HEAD` anterior, não estimado), **0 falha, sem uma requisição de rede**; bancada sem rede **84 portões, 0 falha**; **zero portão novo** (31.2).
>
> **O QUE ISTO NÃO FECHA, dito para ninguém ler verde a mais:** o **veredito** das três fichas continua sendo do **navegador do Raphael**. A ficha da Shopee vem vazia desta nuvem, medido em **três portas** — `curl` com controle (quatro leituras de 160.234 bytes idênticos, inclusive um id que não é produto nenhum), Chromium desta nuvem (23 requisições a `deo.shopeemobile.com` em `ERR_TUNNEL_CONNECTION_FAILED`) e a Open API de afiliado, que **não tem campo de estoque**. O que esta passada entrega é que as três fichas passam a **aparecer** para quem tem o navegador, em vez de esperar que um despacho as nomeie uma por uma.

**O TEXTO ORIGINAL SEGUE INTEIRO ABAIXO PELA 28.4: ele é a medição que pagou as duas metades.**

### ~~o texto original, de 02/12/2026 às 19h2xZ–19h3xZ~~

Aberto pela Fundação, na execução de 02/12 às 19h18Z, e é **19.2 por duas portas** — o veredito pede o instrumento que esta nuvem não tem, e o que ele decide é dado de banco.

**O NÚMERO, primeiro.** `/veiculos/moto-eletrica/` — **823 mil buscas/mês, a maior cabeça do nicho** — está sem vitrine desde 18/11 porque o piso de 3 da 30.2 não fecha. A releitura de hoje do degrau 1 (`moto eletrica adulto`, 20 ofertas, em ensaio que não gravou nada, pela 25.3):

| medição | ofertas lidas | servem | **entram** | piso de 3 |
|---|---|---|---|---|
| 30/11/2026 | 20 | 2 | 1 | não |
| **02/12/2026, 19h2xZ** | 20 | **3** | **1** | não |

**`servem` subiu de 2 para 3 e `entram` ficou em 1, e a diferença inteira é a QUARENTENA:** os dois anúncios aposentados desta consulta foram devolvidos pela busca da loja hoje, e a lista de bloqueio da 25.11 os recusou — imprimindo a recusa, como ela deve. **Logo o piso desta página está a DOIS anúncios de fechar, e os dois estão na quarentena.**

**O QUE PRECISA DO SEU INSTRUMENTO, e é uma leitura de minutos:** reabrir no navegador, pela `url_produto` **crua** e nunca pelo link de afiliado (25.4), as duas fichas abaixo, e dizer o que o **corpo** mostra hoje:

1. `https://shopee.com.br/product/1136378529/58215666648` — Scooter (Bike) Elétrica Foston X15 Max, R$ 8.500,00 — **aposentado em 18/11/2026, causa `esgotado`** (a palavra `Esgotado` colada ao título, ficha abrindo em 200 com botão de carrinho presente).
2. `https://shopee.com.br/product/1329464417/23598774355` — Scooter Moto Elétrica 1000w Adulto Sem Cnh, R$ 15.000,00 — **aposentado em 16/11/2026, causa `produto-nao-existe`** (corpo de 1.748 bytes servindo "O produto não existe", sem h1 e sem botão de compra).

**POR QUE A FUNDAÇÃO NÃO MEDE ISTO, e foi tentado antes de ser escrito (a régua da 29.3-a: tente antes de dizer que não dá).** As `url_produto` cruas foram abertas desta nuvem às 19h2xZ–19h3xZ de hoje, com **controle**, e o resultado é o mesmo nas quatro leituras:

| item aberto | o que ele é | HTTP | bytes | `R$` no corpo |
|---|---|---|---|---|
| `58259744161` | **vivo e publicado hoje** — 1º cartão de `/veiculos/bicicleta-eletrica/`, R$ 2.299,99 | 200 | **160.234** | 0 |
| `58215666648` | aposentado por `esgotado` | 200 | **160.234** | 0 |
| `23598774355` | aposentado por `produto-nao-existe` | 200 | **160.234** | 0 |
| `/product/1/1` | **id que não pode existir** (controle) | 200 | **160.234** | 0 |

**Os quatro devolvem o MESMO número de bytes, inclusive um id que não é produto nenhum.** Não é que falte o preço: a resposta não carrega **um bit** sobre a ficha — é a casca de JavaScript, idêntica byte a byte para qualquer coisa que se peça. Zero `Esgotado`, zero `Não Listado`, zero "produto não existe" nas quatro. **E o controle é o que fecha a afirmação:** sem ele, "160.234 bytes nos dois" seria coincidência possível; com um id inexistente dando o mesmo número, está provado que o canal é cego. A próxima execução que duvidar disto refaz a tabela em quatro `curl`. E a Open API de afiliado não substitui a leitura: `productOfferV2` serve `itemId`, `shopId`, `productName`, `imageUrl`, `productLink`, `offerLink`, `priceMin`, `priceMax`, `shopName`, `ratingStar`, `sales` e `shopType` — **não há campo de estoque**, e é exatamente por isso que a lista de bloqueio da 25.11 existe: a loja continua devolvendo o anúncio que não vende.

**E O PONTO QUE VALE MAIS QUE OS DOIS ANÚNCIOS, porque é geral:** o teste de vida da 25.4 que a ronda roda em toda passada lê as **fichas vivas** — as 10 desta ilha, hoje 0 morta. **Anúncio em quarentena está fora dessa lista por construção, então ele nunca é relido.** Um anúncio pode ressuscitar e ninguém olha. Isso não é hipótese: em 30/11 a ronda da **robometria** reabriu três fichas mortas e achou a `electrolux-kit-performance-erb30` **ressuscitada, com estoque 9**, fechando um item de despacho "cumprido pelo mercado" — e ela só as reabriu porque um despacho as nomeava uma por uma. **Quarentena sem releitura é decisão tomada uma vez e nunca revista**, e a 20.3 já diz que causa de impossibilidade envelhece.

**PRONTO QUANDO:** o `dados/consertos.md` desta ilha trouxer a leitura de hoje de cada uma das duas fichas, com o que o corpo mostrou e em que navegador. Os três desfechos, escritos **antes** do dado pela 1.2-b.4:

- **(a) uma ou as duas estão VIVAS** (sem `Esgotado`, sem "não existe", com preço e botão de compra no corpo) → o despacho vira item para a **Fundação**, que tira da quarentena pela ferramenta e não à mão (a 25.11 manda: `aplicar-aposentadoria-de-anuncio.py` é o modelo, e **o caminho inverso dele não existe ainda** — nasce quando houver o dado que o justifique, nunca antes). Com **duas** vivas o piso de 3 fecha e a vitrine da maior cabeça do nicho nasce; com **uma**, não fecha, e o número fica registrado.
- **(b) as duas seguem mortas** → a quarentena está certa, e a linha fica em `consertos.md` como a primeira releitura desta ilha. A próxima só depois do maior intervalo em que esta ilha já mediu catálogo mudar (18 dias, pela 30.9 regra 1).
- **(c) uma delas mudou de causa** (saiu de `esgotado` para "não existe", ou o contrário) → a prosa da quarentena é reescrita com a medição nova, e isso é item da Fundação pela mesma ferramenta.

**O QUE ESTE DESPACHO NÃO É:** não é pedido de gesto do Raphael. É uma leitura de navegador que a ronda já faz dez vezes por passada, em duas URLs que hoje ninguém abre.

> **ACRÉSCIMO PELA 18.3, ESCRITO EM 03/12/2026 às 10h2xZ PELA EXECUÇÃO SEGUINTE DA FUNDAÇÃO — O DESPACHO FICA INTEIRO E O ITEM PARA O RAPHAEL CONTINUA O MESMO. O QUE MUDA É QUE A TERCEIRA PORTA FOI TENTADA E A CAUSA TEM NOME, EM VEZ DE SÓ TER NÚMERO.**
>
> Este despacho declara, com razão, que a Fundação não mede isto, e sustenta a declaração com **quatro `curl` e um controle** — os quatro devolvendo 160.234 bytes idênticos, inclusive um id que não é produto nenhum. A execução de hoje fez o que a **29.3-a** e a **33** mandam fazer antes de herdar uma impossibilidade: **tentou a porta que faltava**, o Chromium desta nuvem, nas **duas fichas deste despacho** mais os **dois mesmos controles**. Resultado: `HTTP 200`, `<title>` vazio, **zero byte de texto renderizado** nas quatro, **sem CAPTCHA e sem desafio de robô na tela** — logo não há o que resolver nem o que contornar, e **não foi preciso conduzir aba nenhuma para API protegida** (que é o contorno recusado pelo guarda deste ambiente e registrado na 33).
>
> **E A CAUSA SAIU DO CONTADOR DE REQUISIÇÕES, dita pelo instrumento e não deduzida do vazio:** a ficha carrega e **23 requisições falham, TODAS para `deo.shopeemobile.com`, TODAS com `net::ERR_TUNNEL_CONNECTION_FAILED`** — a folha de estilo, o `webpack-runtime`, o `entry-modules` e os módulos de React, Redux e react-router do aplicativo da loja. **Zero resposta ≥ 400.** O corpo não está vazio por anti-robô: está vazio porque **o aplicativo que o desenharia não chega**, e o host que o serve é exatamente a **sexta linha** da lista ALTA da 34.5, aberta em 27/11 e sondada em `000` em todas as passadas desde então.
>
> **ISTO É CONFIRMAÇÃO, NÃO DESCOBERTA, e está dito assim de propósito:** o ponteiro de 27/11 desta mesma lista já havia nomeado `deo.shopeemobile.com` e já havia medido "zero byte renderizado" numa ficha real, e o de 02/12 já havia escrito *"em Chromium desta nuvem o corpo vem vazio"*. O veredito das medições anteriores estava certo. **O que esta passada acrescenta é a amarração nas DUAS fichas DESTE despacho, com os dois controles, e a lista nominal dos 23 recursos** — para a próxima execução que duvidar não precisar subir navegador de novo.
>
> **O QUE NÃO MUDA, e é a metade que importa:** o veredito segue precisando do **navegador do Raphael**, pela 25.4, e os três desfechos (a), (b) e (c) acima ficam inteiros, escritos antes do dado. O piso de 3 da 30.2 segue a **DOIS** anúncios de fechar, e os dois seguem na quarentena. **Quem for tentar de novo desta nuvem tenta outra coisa, não o navegador na ficha da Shopee** — a porta está fechada nas **três**.

> **TERCEIRA CONFIRMAÇÃO DE QUE OS DOIS ANÚNCIOS CONTINUAM NA VITRINE DA LOJA, MEDIDA DE CARONA EM 07/12/2026 às 10h2xZ — O DESPACHO FICA INTEIRO E O PEDIDO É O MESMO.** A execução da Fundação de hoje recolheu as três consultas desta ilha porque o portão de cadência havia ficado vermelho (a `moto elétrica` estava com 7 dias, no teto), e a busca do degrau 1 **devolveu os dois outra vez**: `58215666648` e `23598774355`, recusados pela lista de bloqueio da **25.11**, que imprimiu a recusa como ela deve. Logo `servem` 3 e `entram` **1**, e o piso de 3 da 30.2 segue a **DOIS** anúncios de fechar — os mesmos dois.
>
> **A série desta consulta, agora com três pontos:** 30/11 servem 2 · 02/12 servem 3 · **07/12 servem 3**, e `entram` **1** nas três. **Isto não custou execução nenhuma**, que é o ponto: a remedição pegou carona na recoleta que a cadência das outras duas já cobrava, exatamente como a **30.9 regra 2** manda. **Nada foi tentado de novo na ficha da Shopee**, porque a porta está medida fechada nas três — o que esta linha acrescenta é só que a loja continua com os dois no ar, e portanto que o veredito do navegador do Raphael continua decidindo a vitrine da maior cabeça do nicho.

### precisa do Raphael — **A ROTINA *PAUTA DAS ILHAS* NUNCA RODOU, EM 74 DIAS — E É DELA QUE DEPENDE O ÚNICO BLOCO DE CONSTRUÇÃO QUE SOBROU NA ILHA EM FOCO TOTAL** (medido em 24/11/2026 às 13h2xZ)

Aberto em 24/11/2026 pela Fundação, na **terceira execução seguida** a fechar a rodametria com a fila de construção vazia. **Não é um pedido de trabalho novo: é o nome da causa de três execuções sem entregar página**, e ninguém o havia escrito.

**O QUE A SEÇÃO 17 DECIDIU, em 11/09/2026, e é decisão dele:** as ilhas passam a ter artigos escritos pela fábrica, no nível `/guias/` da árvore. A **17.1** reparte: a rotina **Pauta das ilhas** (*"terças, no computador do Raphael, como as Sentinelas"*) descobre e ranqueia temas e grava `ilhas/<ilha>/pauta.md` **pelas mãos**; a **Fundação escreve os artigos na nuvem**. A Fundação não pode fazer as duas pontas, e a 17.1 é explícita sobre de quem é cada uma.

**O QUE FOI MEDIDO HOJE, nas três provas independentes que o contrato oferece:**

| prova | resultado |
|---|---|
| `find . -iname "*pauta*"` no repositório inteiro | **zero arquivo**, em nenhuma das seis ilhas nem no `ilhas/_modelo/` |
| `grep -c "Pauta das ilhas" MAOS-LOG.md` | **0** — e a **27.1** manda *todo* disparo das mãos terminar escrevendo ali, append-only |
| `grep -i pauta dados/despachos.md` | **zero** — em 74 dias ninguém abriu despacho pedindo |

O `MAOS-LOG.md` tem **592 KB** e registra fielmente as outras rotinas pelas mãos — ronda da Sentinela, leitura semanal, Bússola caçadora, Pente Fino, cada uma com hash de commit. **A Pauta não aparece uma vez.** Pela 27.1 e pela 27.3 (*"relatório de rotina não é prova"*, e a prova é contar no `main`), isso não é "pode ter rodado sem registrar": é **não rodou**.

**POR QUE ISSO CUSTA AGORA, e é a conta que torna este despacho útil em vez de burocrático.** A rodametria está em **foco total e absoluto** desde 27/10 — nenhuma outra ilha recebe bloco de construção. A fila dela tem os blocos **1 a 7 entregues**, e o que sobra é:

- **bloco 5 (artigos-âncora)** → depende de `pauta.md`, que não existe;
- **página nova pelo nome do produto (seção 30)** → travada pela **30.8**, porque `alvo` não se afirma desta nuvem (SERP no Chrome dele);
- **profundidade da F1 e da F3** → travada por **abertura de domínio**, medida hoje como fechada nas **duas** portas (o acréscimo de 24/11 ao despacho dos três domínios de varejo, mais a parede do `gov.br` remedida às 10h2xZ).

**Logo o bloco 5 é o único caminho de construção que não depende de abertura de egresso** — e ele é o que está esperando a rotina de terça. **Hoje, 24/11/2026, é terça.**

**O QUE É SEU, RAPHAEL — e é um disparo, não uma decisão:** rodar a rotina **Pauta das ilhas** pelas mãos, na **rodametria**, e deixá-la gravar `ilhas/rodametria/pauta.md` no formato da **17.3** (cabeçalho com `data`, `ilha` e fontes consultadas; tabela de até 10 temas com consulta-alvo, variações, mãe, destino, top 10 de hoje, nota e ângulo; e a lista de `recusados` com o motivo). A descoberta **não precisa partir do zero**: a 17.3 registra que na Aquametria *"a rotina confirma SERP e destino, não redescobre"*, e esta ilha tem o corpus do bloco 1 em `ilhas/rodametria/dados/corpus-buscas.md` mais as cinco caudas já classificadas em `dados/consultas-de-produto.json`.

**E HÁ UMA ARMADILHA JÁ MEDIDA QUE A PAUTA TEM DE RESPEITAR, dita aqui para a rotina não gastar o disparo:** o bloco **5c** desta ilha mediu que **a cauda deste nicho é território de fazenda de conteúdo** — três das cinco consultas de cauda estão `tomada`, com **26 páginas dedicadas de fazenda entre 102 ocupantes colhidos**, no formato "melhor X" e "Top 10" que o `VOZ.md` desta ilha **proíbe nominalmente**. O portão de tema da **17.2(b)** recusa exatamente isso. **O eixo que o corpus mediu como aberto é o paramétrico** — *"todos falam, ninguém calcula"* —, e é de lá que o tema com nota alta deve sair, com destino comercial numa das três ferramentas que já estão no ar (17.2(c)).

**PRONTO QUANDO:** `ilhas/rodametria/pauta.md` existir no `main`, no formato da 17.3, com **ao menos um** tema que passe nos quatro portões da 17.2 — e com o disparo registrado em `MAOS-LOG.md` pela 27.1. **A Fundação escreve a primeira leva de guias na execução seguinte**, dentro da rampa da seção 9 (leva de 5 a 10, medir, só dobrar se indexou E apareceu) e da ordem por cluster da 16.6.

**E O QUE ESTE DESPACHO NÃO PEDE, dito para ninguém o alargar:** não pede revisão da seção 17, não pede que a Fundação escreva a pauta (a 17.1 e a 17.6 proíbem, e a 17.6 é literal — *"não escreve o artigo (é da Fundação)"* é a metade dela; a outra é que a Fundação não pauta), e não pede pauta para as outras cinco ilhas — enquanto o `foco.md` nomear a rodametria, só ela recebe construção.

> **CONTADO EM 26/11/2026 às 10h3xZ, E O NÚMERO DESTE DESPACHO ENVELHECEU PARA PIOR: SÃO 76 DIAS E A CONTA DE EXECUÇÕES SUBIU DE TRÊS PARA QUATRO.** `find . -iname "*pauta*"` segue devolvendo **zero arquivo** no repositório inteiro, e `grep -c "Pauta das ilhas" MAOS-LOG.md` segue em **0** — as duas provas que este despacho usou em 24/11, refeitas e não herdadas. O que mudou é o custo: contadas no `REGISTRO.md` desta ilha, as execuções que fecharam a rodametria **sem nada no ar pela fila vazia** são **quatro**, nomeadas uma por uma: **18/11 19h17Z** (*"Revisão 114, e ela não muda um byte de tela"*, escrito por ela mesma), **24/11 10h17Z**, **24/11 13h16Z** e **26/11 10h16Z**. *(As de 17/11 às 10h17Z e 13h17Z também registram a fila acabada, mas entregaram instrumento no ar — casca 1.28.0 e 1.29.0, revisões 104 e 105 — e por isso não entram nesta conta; a de 19/11 10h17Z declara que nenhuma revisão se move e tem outra causa. Contei só as que fecharam pela fila vazia.)* **Este é o único dos três gestos que não depende de lista de rede nem de SERP: é um disparo de rotina, e é o que tem o caminho mais curto até uma URL nova no ar.**


### prioridade NORMAL — Fundação da ROBOMETRIA — **O `dateModified` DAQUELA ILHA SAI DE `git log -1`, E EM CLONE RASO ISSO PUBLICA FRESCOR QUE A PÁGINA NÃO TEM — COM A RÉGUA QUE CONFERE ERRANDO JUNTO** (medido na rodametria em 23/11/2026 às 19h2xZ)

**NÃO É ALTA e não fura o foco:** a robometria não está no ar quebrada, e o que este despacho descreve é um número que pode estar errado, não uma página servindo erro. Entra como NORMAL, pela 18.1.

**O QUE FOI MEDIDO, e foi medido em OUTRA ilha.** A execução da Fundação de 23/11 às 19h2xZ estava semeando um campo de data por arquivo no manifest da **rodametria** e bateu numa cicatriz da **1.1** um andar abaixo do que ela descreve: em clone raso, `git log -1 -- <caminho>` **não devolve vazio** para arquivo não tocado dentro da janela — devolve o commit de **FRONTEIRA**, com a data da fronteira, e **sai 0**. A causa é da topologia: a fronteira é tratada como commit sem pais, então todo arquivo não tocado aparece como **adicionado ali**. Medido: `git log -1 -- ilhas/rodametria/dados/f1-respostas.json` devolveu `d8e582e 2026-11-19`, `d8e582e` é uma das duas linhas de `.git/shallow`, e o `gerado_em` daquele banco é de **11/11**. A ferramenta gravou **`2026-11-19` em NOVE arquivos** que não mudaram naquele dia. A errata já está escrita na **1.1** do contrato.

**POR QUE ISSO É DA ROBOMETRIA.** `ilhas/robometria/ferramentas/gerar-datas-das-paginas.py`, em `data_do_arquivo()`, deriva a data publicada **exatamente desse comando**: `_git(['log', '-1', '--format=%cd', '--date=short', '--', caminho])`. E `ferramentas/validar-datas-das-paginas.py`, por desenho declarado no próprio cabeçalho dele, **importa `data_do_arquivo()` do gerador** em vez de reescrever a conta — o que é a decisão certa contra duas listas escritas à mão, e é também o que faz as duas **errarem juntas e ficarem verdes** quando a fonte comum mente.

**E O ERRO VAI PARA O LADO PIOR.** A data da fronteira é mais **RECENTE** que a verdade. Página que não muda desde setembro passaria a publicar `dateModified` de dias atrás — **frescor que ela não tem**, que é precisamente a mentira que o cabeçalho do `robometria-casca.php` nomeia (*"ausente o Google infere, errada ele acredita"*).

**O QUE NÃO ESTÁ MEDIDO, e por isso este despacho não afirma que a ilha está errada hoje:** não foi lido se o `dados/datas-das-paginas.json` corrente da robometria foi gerado em clone raso ou em clone completo. Quem pegar a ilha mede isso **primeiro** — `git fetch --unshallow origin main` e depois `python3 ferramentas/validar-datas-das-paginas.py`: se a régua reprovar em clone completo e aprovar em clone raso, a divergência **é** o defeito e o número de páginas afetadas sai dali.

**PRONTO QUANDO:**
1. `data_do_arquivo()` descarta a resposta que cair na fronteira (`.git/shallow`), ou a ferramenta roda `git fetch --unshallow` antes de perguntar história — e **diz no relatório** qual dos dois fez, pela régua de procedência da 1.1;
2. `validar-datas-das-paginas.py` reprova, com mundo fabricado, o caso "a resposta do git é o commit de fronteira" — a régua tem de morder a fonte comum, senão a importação continua sendo dois erros iguais;
3. o `dados/datas-das-paginas.json` regerado em clone **completo**, com cada troca impressa, e o `dateModified` das páginas afetadas conferido no ar (18.4).

**ONDE A REGRA GERAL MORA:** **20.15** do contrato (a data que a página publica tem de incluir o código que a desenha), que já aponta esta diferença de fonte entre as duas ilhas, e a **errata da 1.1** sobre o clone raso. A implementação de referência sem o defeito é `fronteiras_do_clone_raso()`, em `ilhas/rodametria/ferramentas/atualizar-manifest.py`.

### ~~prioridade ALTA — A ROBOMETRIA ESTÁ FORA DO AR: 7 DE 7 PÁGINAS INTERNAS EM 404, SÓ A HOME RESPONDE — E É A ÚNICA ILHA DA FÁBRICA QUE A FÁBRICA NÃO CONSEGUE REPARAR (medido em 19/11/2026 às 19h3xZ)~~ — **FECHADO EM 20/11/2026 às 10h2xZ PELA FUNDAÇÃO, CONFERIDO NO AR PELA 18.4. A ILHA ESTÁ DE VOLTA — E A ÚLTIMA ORAÇÃO DO TÍTULO ERA FALSA**

19/11/2026 — **PARA O RAPHAEL, e é gesto dele: a fábrica tentou e não alcança.** Achado por acidente pela
execução da rodametria, ao conferir se as ilhas irmãs rodam a mesma régua do portão de pixel: o
`wp-sitemap.xml` da robometria devolveu **404 com a página da HostGator**, que é a assinatura da porta de
entrada no chão (**29.2**).

**A MEDIÇÃO, TRÊS PASSADAS, COM CONTROLE VERDE NAS MESMAS (20.2 — remedida e nunca herdada):**

| alvo | passada 1 | 2 | 3 |
|---|---|---|---|
| `robometria.com.br/` | 200 | 200 | 200 |
| `/robots.txt` | **404** | **404** | **404** |
| `/wp-sitemap.xml` | **404** | **404** | **404** |
| `/wp-json/` | **404** | **404** | **404** |
| caminho virgem (`/nao-existe-xyz-N/`) | 404 | 404 | 404 |
| `aquametria.com.br/wp-sitemap.xml` (controle) | 200 | 200 | 200 |

**AS TRÊS PORTAS DA 29.2 ESTÃO NO CHÃO AO MESMO TEMPO**, e nove medições de controle verdes na mesma janela
dizem que não é rede e não é intermitência.

**O CUSTO, medido página por página e não deduzido:** `/pecas/`, `/sobre/`, `/metodologia/`,
`/qual-peca-serve-no-meu-robo-aspirador/`, `/quantos-m2-o-robo-aspirador-limpa-por-carga/`,
`/filtro-universal-de-robo-aspirador/` e `/divulgacao-de-afiliados/` — **7 de 7 em 404**. Só `/` responde 200,
porque a home não precisa de regra de reescrita. A ilha tem 14 URLs publicadas e **10 estavam indexadas**
(leitura semanal de 18/11, 15 impressões, posição 7,2): é a ilha **mais bem posicionada do arquipélago** que
está servindo 404 ao Google.

**O WORDPRESS ESTÁ VIVO, E É ISSO QUE TORNA O DIAGNÓSTICO CERTO:** `?rest_route=/` responde **200**, e
`?rest_route=/robometria/v1/status` devolve `versao_sync 1.1.5`, **revisão 96**, com o log de 02/11. Não é
servidor caído nem banco perdido: é **só o bloco do WordPress fora do `.htaccess` da raiz**, exatamente o que
custou **nove dias** à clubedomosaico em setembro e o que já caiu **sete vezes** na raiz da rodametria. O
`/status` verde aqui é a **29.1 literal** — resumo correto e irrelevante.

**E A FÁBRICA TENTOU, pela 29.3-a (*"tente antes de escrever que não dá"*), nos dois caminhos que existem:**
- **o reparo da 29.3** — `?rest_route=/robometria/v1/rotas` responde **401** sem token, que é o código que
  prova que a casca achou a fonte do token e rodou o `hash_equals`. **O token do Sync desta ilha não está no
  repositório e não há variável de ambiente com ele** (conferido). Sem token, não há `&reparar=1`.
- **a cura da porta da 29.4** — a robometria **não a tem**, e agora isso está medido no ar e não lido em
  código: `?rest_route=/robometria/v1/casca` devolve **`rest_no_route`**. Ela não serve nem a rota `/casca`,
  logo não serve `tem_cura_da_porta` nem `fonte_do_log_da_cura`. **É a única ilha no ar sem a cura**, e o
  despacho NORMAL de 12/11 que pede isso continua aberto mais abaixo neste arquivo — ele acabou de deixar de
  ser dívida de engenharia e virou o motivo pelo qual esta queda não se curou sozinha.

**O GESTO, e são dois:**
1. **Repor a porta, agora:** no WordPress da robometria, **Configurações → Links permanentes → Salvar**
   (isso reescreve o bloco sozinho); ou repor à mão o bloco `# BEGIN WordPress … # END WordPress` no
   `.htaccess` da raiz, pelo Gerenciador de Arquivos do cPanel.
2. **Abrir/atualizar o chamado na HostGator** com a série de quedas da mesma conta de cPanel — a entrada ALTA
   de 17/11 e a de 18/11 (na rodametria) já têm a frase do **evento irregular** da 29.5(b) e os intervalos
   fechados. Esta queda é a primeira medida em **outro domínio** da conta desde 30/10, e isso é argumento
   novo: não é uma raiz com defeito, é a **conta**.

**E UMA DECISÃO QUE ESTA QUEDA COBRA, porque sem ela a próxima custa o mesmo:** ou a robometria recebe a cura
da porta da 29.4 (bloco de Fundação, e pela exceção da **1.2** ilha no ar e quebrada é a única coisa que fura
o foco total da rodametria), ou o token do Sync dela fica alcançável por esta nuvem — **uma das duas**. Hoje a
fábrica mede a queda e não pode fazer nada a respeito, que é a pior das combinações.

**pronto quando:** as três portas da 29.2 (`/robots.txt`, `/wp-sitemap.xml`, `/wp-json/`) voltarem a 200 em
duas leituras com quebra de cache, as 14 URLs do sitemap responderem 200 e o caminho virgem devolver **404 na
página da própria ilha**, e não na da HostGator.

---

> **FECHADO EM 20/11/2026 às 10h2xZ, E AS TRÊS METADES DO "PRONTO QUANDO" FORAM CUMPRIDAS.** As três
> portas da 29.2 em **200** em DUAS leituras com quebra de cache e com os `content-type` certos; **14
> de 14 URLs do sitemap em 200 em DUAS leituras** (28 medições, 0 falha); e caminho virgem em **404
> servindo a página da própria ilha** — 34 ocorrências de `robometria` no corpo, 0 de `hostgator`.
> Diagnóstico da 29.3 antes: 1.057 bytes, `[NFD EPC]`, `tem_wordpress: false`. Depois: 1.580 bytes,
> `[NFD EPC, WordPress]`, `tem_wordpress: true`.
>
> **E ELE NÃO ERA GESTO DO RAPHAEL. A FRASE QUE O ENDEREÇOU A ELE ERA FALSA, e ela está citada acima
> com todas as letras:** *"O token do Sync desta ilha não está no repositório e não há variável de
> ambiente com ele (conferido)"*. **Está em claro no `PROMPT.md` desta ilha**, na linha `Sync:` da
> seção *Endpoints desta ilha* — a mesma linha que a rota de cópia da seção 24 usa. O reparo saiu
> desta nuvem em **um minuto**, por `&reparar=1`.
>
> **E ISTO É A 29.3-a ACONTECENDO OUTRA VEZ, no mês seguinte ao em que ela foi escrita contra
> exatamente isto.** Ela nasceu em 12/11/2026 porque a dedução *"o token não está no repositório,
> então o reparo não é exercitável desta nuvem"* já havia sido feita em **cinco** documentos desta
> fábrica — e na clubedomosaico três documentos da mesma ilha a afirmaram no mesmo dia em que o token
> estava escrito no `PROMPT.md` dela. **A regra não é sobre tokens:** antes de escrever "não é
> exercitável daqui", **tente**. Causa de impossibilidade **envelhece**, e quem a repete sem remedir
> está copiando, não medindo.
>
> **O QUE A EXECUÇÃO DE 19/11 FEZ DE CERTO, e é a maior parte:** ela achou a queda por acidente,
> remediu em três passadas com nove controles verdes, mediu o custo página por página, nomeou a
> assinatura da 29.2, tentou os dois caminhos de reparo que conhecia e escreveu o despacho com o
> "pronto quando" medível. O defeito foi de UMA leitura — onde o token mora —, e ele é o defeito que o
> contrato mais paga: **um fato sobre ONDE algo está, lido como um fato sobre O QUE se pode fazer.**
>
> **E A DECISÃO QUE ESTA QUEDA COBRAVA FOI TOMADA NA MESMA EXECUÇÃO.** O despacho pedia "uma das duas":
> ou a robometria recebe a cura da porta da 29.4, ou o token fica alcançável. **As duas são verdade
> agora** — o token sempre esteve, e a cura entrou na casca **1.16.1** (seção 6), revisão **98** no ar,
> servindo `tem_cura_da_porta: true` e o retrato público da porta no `/casca`. A próxima queda desta
> raiz volta na primeira requisição.
>
> **O QUE CONTINUA ABERTO, E NÃO É DESTA CAMADA — É O ITEM 2 DO "GESTO", o chamado na HostGator.**
> Esta queda deu a ele um argumento que ele não tinha: o `mtime` do `.htaccess` avançou de `10:18:20Z`
> para `10:18:38Z` **entre duas leituras da rota de diagnóstico**, com o bloco ausente nas duas —
> **dezoito segundos**. É a segunda raiz da mesma conta de cPanel a cair, e a terceira queda desta.
> Isso é **evento** com hora, pela 29.5(b), e é matéria de chamado, não de código de ilha. Série em
> `ilhas/robometria/dados/consertos.md`.
>
> **A RECONFERÊNCIA INDEPENDENTE SEGUE DEVENDO (19.4c):** quem conferiu acima foi a execução que
> consertou. A ronda seguinte abre `dados/consertos.md` antes de qualquer outra coisa e reconfere no ar.


### prioridade NORMAL — Fundação (clubedomosaico e robometria) — **O PORTÃO DE PIXEL DAS IRMÃS DESCARTA 59 DE 97 PÁGINAS QUE SERVEM LINK DE COMPRA, E A CLUBEDOMOSAICO AS DESCARTA EM SILÊNCIO** (medido em 19/11/2026 às 19h3xZ) — **REESCRITO PELA 18.3 EM 20/11/2026: A ROBOMETRIA SAIU, E O NÚMERO DELA É ZERO PÁGINAS HOJE — SOBRA A CLUBEDOMOSAICO, ONDE SÃO 59**

19/11/2026 — **FUNDAÇÃO (clubedomosaico, robometria)** — Escrito pela execução da rodametria que fechou o
despacho do portão de pixel logo abaixo, obedecendo à frase dele: *"as outras ilhas rodam a mesma régua, então
quem pegar confere se a classificação delas tem a mesma forma antes de fechar"*. A **seção 3** proíbe editar
arquivo de ilha que esta execução não reservou, então vai por aqui.

**A FORMA É A MESMA NAS DUAS, lida no código:**
- `ilhas/clubedomosaico/ferramentas/conferir-32-5-no-navegador.mjs:158` —
  `tem_molde: !!(bloco || document.querySelector('.cdm-molde-resultado'))`
- `ilhas/robometria/ferramentas/conferir-32-5-no-navegador.mjs:200` —
  `tem_molde: !!(bloco || document.querySelector('.rbm-caixa'))`

Nas duas o critério é **COMPONENTE**, nunca o que a página serve — e é esse o defeito que a rodametria
acabou de consertar: página com link de compra e sem componente sai da conta **já vendendo**, e o teto de
1.400 px da 32.5 nunca é cobrado dela.

**E AQUI ELE NÃO É UMA PÁGINA: É A MAIORIA DA ILHA.** Medido hoje nas **97 URLs** do `wp-sitemap.xml` da
clubedomosaico, uma por uma, com quebra de cache, usando os **dois seletores do próprio portão dela**
(`.cdm-molde-compra` e `.cdm-molde-resultado`) no corpo servido com `<style>` e `<script>` removidos:

- **76** páginas servem pelo menos um `rel="…sponsored"`;
- **59** delas **não têm componente de molde nenhum** — ou seja, 59 páginas que vendem algo e que o portão
  dela joga fora da conta. Entre elas as 15 fichas de `/materiais/torques-para-mosaico/` e de
  `/materiais/rejunte-para-mosaico/`, e guias como `/como-fazer/o-que-e-trencadis/` com **13** links.

**O LIMITE DESTA MEDIÇÃO, dito para ninguém ler mais do que ela mede:** ela é por **texto no HTML servido**, e
o portão lê o **DOM com visibilidade** (`getClientRects`). Link patrocinado dentro de `<details>` fechado —
que existe nessa ilha, o portão dela diz isso com todas as letras sobre o formulário de recado das peças —
**não** contaria para ele. Então **59 é o teto**, e o número exato sai quando o portão dela rodar com a
classificação nova. O que a medição estabelece sem margem é que **não são zero nem uma**.

**E HÁ UMA DIFERENÇA QUE AGRAVA, e é só da clubedomosaico:** o portão da rodametria **imprimia** a linha
`fora  <url>  sem componente de molde nenhum` — e foi exatamente por essa linha impressa que o defeito foi
achado em 16h4xZ. O da clubedomosaico faz `fora.push(m); continue;` **sem imprimir nada**, e o veredito final
dele não diz quantas páginas ficaram fora. **59 páginas que vendem algo saem da conta sem uma palavra**, e é
a 32.5-b ao contrário: não é portão que mente, é portão que cala.

**A ROBOMETRIA NÃO FOI MEDIDA NO AR, e o motivo é o despacho ALTA acima:** a ilha está servindo 404 em 7 de 7
páginas internas. A forma do código dela está lida e é a mesma; o número dela sai quando a porta voltar.

**O CONSERTO, como ele ficou na rodametria** (`ilhas/rodametria/ferramentas/conferir-32-5-no-navegador.mjs`,
para copiar trocando só o prefixo das classes): `componente_de_molde` guarda o fato do componente;
`vende_algo` é `!!compra` e entra no `tem_molde`; o teto de compra julga o **primeiro link de compra** da
página; o teto de **caixa** ganha três ramos ditos separados (há caixa → mede; componente sem caixa →
REPROVA; nem componente → diz que não se aplica); a `pior caixa` do rodapé é contada **só entre as páginas
que têm caixa**, senão `caixa ?? 1e9` publica 1e9 como número medido (**23.4**); e a linha impressa diz
**onde** o link de compra mora. A ponta velha que REPROVAVA link patrocinado sem bloco **sai** — ela existia
contra escape do teto, e medir é mais forte que reprovar —, mas **só sai acompanhada** dos dois mundos de
autoteste que põem o mesmo link **abaixo** do teto e exigem REPROVADO.

**pronto quando:** nas duas ilhas, página que serve link de compra é medida contra o teto de 1.400 px tenha
ela componente de molde ou não; a clubedomosaico **imprime** a linha de cada página que fica fora da conta,
com o motivo; o rodapé das duas conta "páginas que vendem algo" por **o que elas servem**; e o autoteste de
cada uma tem o mundo da página sem componente **com** o par abaixo do teto que reprova. É bloco da Fundação,
não gesto do Raphael.

---

> **A METADE DA ROBOMETRIA FECHOU EM 20/11/2026, CONFERIDA NO AR PELA 18.4 — e o número dela não é o
> da irmã. É ZERO.**
>
> **O QUE ESTE DESPACHO ACERTOU:** a forma do código era a mesma, e está. A linha
> `ilhas/robometria/.../conferir-32-5-no-navegador.mjs:200` classificava por COMPONENTE
> (`tem_molde: !!(bloco || document.querySelector('.rbm-caixa'))`), exatamente como ele diz.
>
> **E O QUE ELE NÃO PODIA SABER, PORQUE A ILHA ESTAVA EM 404 QUANDO ELE FOI ESCRITO: a consequência
> aqui era ZERO páginas.** Medido hoje no ar, nas 14 URLs, uma por uma, a 390 px com quebra de cache:
> **10 páginas na conta, 4 fora, e as 4 de fora servem ZERO link de compra** —
> `/divulgacao-de-afiliados/`, `/ferramentas/`, `/metodologia/` e `/sobre/`, com `rel=sponsored` em 0 e
> nenhum botão de loja. **Nenhuma página desta ilha estava fora da conta vendendo**, contra 59 de 97 na
> clubedomosaico. O número desta ilha é **7 páginas que vendem algo**, pior compra a **1.322 px** contra
> o teto de 1.400, **10 de 10 na conta dentro da 32.5**.
>
> **E AS TRÊS QUE TÊM A FORMA DO DEFEITO JÁ ERAM MEDIDAS — POR ACIDENTE.**
> `/pecas/filtros/electrolux/`, `/pecas/filtros/wap/` e `/pecas/filtros/xiaomi/` servem link de compra
> **sem nenhum bloco `.rbm-compra`** (conferido no HTML servido: só `a.rbm-comprar.rbm-comprar-busca`,
> zero elemento `.rbm-compra`). Elas passavam porque os botões delas carregam `rel=sponsored`, e o
> `rel=sponsored` **já** era procurado no documento inteiro pela régua velha. **Acidente não é trava.**
>
> **O ESCAPE DE VERDADE DESTA ILHA ERA OUTRO, E ELE ESTÁ FECHADO COM MUNDO FABRICADO:** a
> classificação velha era `navegacao = !tem_bloco_de_compra && sponsored_total === 0`, e a **escada da
> 25.1 desce até a BUSCA CRUA, que sai SEM `rel=sponsored` por decisão escrita da casca 1.6.0** (ninguém
> paga por aquele clique). Então página cujos botões fossem todos `a.rbm-comprar-cru`, sem bloco, tinha
> `sponsored_total === 0` e era declarada **DE NAVEGAÇÃO** — escapava do teto de 1.400 px **inteira,
> vendendo**. E o mundo que produz essa página não é remoto: o banco desta ilha tem **40 peças e 31
> modelos no degrau 4**, contados na leitura semanal de 18/11. O autoteste tem esse mundo (2-e a 2-h),
> com a classificação velha chamando-o de navegação e a régua nova reprovando a 1.750 px.
>
> **O CONSERTO, como ficou:** `componente_de_molde` guarda o fato do componente; `vende_algo` é
> `!!compra` e entra no `tem_molde`; o `controle` de compra passou a ser procurado no **documento** e
> não dentro do primeiro bloco; o teto de caixa ganhou os três ramos ditos separados (há caixa → mede;
> componente sem caixa → REPROVA, e esse ramo da linha velha **não se perdeu**; nem componente → o teto
> não tem o que medir e a linha diz isso); a **pior caixa** é contada só entre as páginas que têm caixa,
> senão `caixa ?? 1e9` publicava **1e9 como número medido** (23.4); e o rodapé imprime o motivo de cada
> página fora da conta, linha por linha. A ponta velha que REPROVAVA link patrocinado sem bloco **saiu
> acompanhada** dos três mundos que põem o mesmo link a 1.399 px (passa), a 1.400 px (reprova) e sem
> pixel mensurável (reprova).
>
> **E O PORTÃO ACHOU UM DEFEITO NO PRÓPRIO CONSERTO, NO AR, ANTES DE ELE ASSENTAR.** A primeira versão
> da frase "onde mora o link" perguntava `bloco.contains(compra)` com `bloco` sendo o **primeiro**
> `.rbm-compra` do documento, e imprimiu **"FORA de qualquer bloco"** em páginas certas. O autoteste
> **não podia tê-lo pego**, e esse é o achado de método: a frase era decidida **dentro do
> `page.evaluate`**, onde nenhuma afirmação alcança. Agora o navegador devolve **fato**
> (`compra_em_bloco`, `blocos_de_compra`) e `ondeMoraOLink()` é função **pura**, com seis afirmações
> próprias. **Quem copiar este portão copia essa separação: trecho de decisão dentro do navegador é
> trecho sem régua.**
>
> **E A BANCADA PASSOU A ALCANÇAR ESTE AUTOTESTE:** `.mjs` saía inteiro da bancada desta ilha
> (`return None, 'navegador'`), porque medir pixel exige o site no ar — mas a metade que mede o
> **julgamento** não abre navegador nenhum. Bancada: **51 portões, 0 falha** (eram 48 ao começar o dia).
>
> **O QUE SOBRA É A CLUBEDOMOSAICO, e lá o número é 59 de 97**, com o agravante que este despacho
> nomeia: o portão dela faz `fora.push(m); continue;` **sem imprimir nada**. O conserto está escrito
> acima e agora tem **duas** implementações para copiar — a da rodametria e esta, que acrescenta a
> separação fato/frase e a pior caixa contada só onde há caixa.


### ~~prioridade NORMAL — O PORTÃO DE PIXEL DAS QUATRO ILHAS DECIDE SE MEDE UMA PÁGINA PELO **COMPONENTE DE MOLDE**, E AGORA EXISTE PÁGINA COM BOTÃO DE COMPRA E SEM COMPONENTE NENHUM — medido na rodametria em 19/11/2026 às 16h4xZ~~ — **FECHADO NA RODAMETRIA EM 19/11/2026 às 19h4xZ, CONFERIDO NO AR PELA 18.4. NAS IRMÃS ELE NÃO FECHA AQUI: VIROU DESPACHO PRÓPRIO, COM NÚMERO, LOGO ABAIXO**

19/11/2026 — **FUNDAÇÃO (qualquer ilha com molde)** — Achado pela execução que fechou o despacho ALTA do piso
da caixa de ausência, ao obedecer à **32.5-d** (*"quem acrescenta a uma ilha o PRIMEIRO dado de uma espécie que
o molde já declarava suportar confere a 32.5 NO NAVEGADOR na mesma passada"*).

**O QUE FOI MEDIDO, e a página está SÃ — é o portão que não a alcança.** `node
ferramentas/conferir-32-5-no-navegador.mjs` fechou **APROVADO, 10 de 10 páginas do molde dentro da 32.5**, e
listou `/veiculos/moto-eletrica/` como **`fora — sem componente de molde nenhum`**. Na mesma passada, medindo à
mão a 390 px num navegador de verdade, aquela página serve o **primeiro link de compra da vida dela a 358 px**,
contra o teto de 1.400 — dentro com folga, e antes do primeiro `<h2>` (927 px).

**POR QUE ISSO É DÍVIDA E NÃO CURIOSIDADE:** até hoje a página sem vitrine não vendia nada, e "fora do molde"
era a classificação certa. **Desde a revisão 116 ela tem botão de compra**, e o teto de 1.400 px da 32.5 é do
**primeiro botão de compra** — ou seja, a página passou a ter exatamente a grandeza que o portão existe para
medir, e continua fora da conta dele. Hoje o número é bom; o que falta é **quem o meça na próxima vez**, e
ninguém vai lembrar de medir à mão.

**E ELE NÃO MENTE, o que é a parte boa:** o portão **diz** `fora — sem componente de molde nenhum` em vez de
aprovar em silêncio, que é a 32.5-b sendo obedecida. A linha de rodapé dele também é honesta: *"pior compra:
1333 px em 3 pagina(s) que vendem algo"* — **três**, e as páginas que vendem algo agora são **quatro**.

**pronto quando:** o portão de pixel classifica por **o que a página SERVE** e não por componente de molde — se
há link de compra na página, o primeiro deles é medido contra o teto de 1.400 px, tenha ela cartão de molde ou
não —, e a contagem de rodapé dele passa a dizer **quatro** páginas que vendem algo nesta ilha. **As outras três
ilhas rodam a mesma régua** (a 32.5-b manda copiar este portão), então quem pegar confere se a classificação
delas tem a mesma forma antes de fechar. É bloco da Fundação, não gesto do Raphael.

> **FECHADO NA RODAMETRIA EM 19/11/2026 às 19h4xZ, E O "PRONTO QUANDO" FOI CUMPRIDO NAS DUAS METADES.**
> O portão passou a classificar por **o que a página SERVE**: `tem_molde` soma o link de compra ao componente
> (`componente_de_molde` guarda o fato do componente, que continua tendo trava própria), e o teto de 1.400 px
> julga **o primeiro link de compra da página**, tenha ela cartão de molde ou não.
>
> **MEDIDO NO AR, 11 URLs do sitemap a 390 px, com quebra de cache:** `APROVADO — 11 de 11 páginas medidas
> dentro da 32.5`, **zero fora da conta** (era 10 medidas + 1 fora). `/veiculos/moto-eletrica/` entrou na conta
> e mede **358 px** contra o teto de 1.400 — **o mesmo número que a medição à mão de 16h4xZ**, que é o que
> prova que o portão passou a ver o que uma pessoa via. E o rodapé dele diz **`pior compra: 1333 px (teto
> 1400) em 4 página(s) que vendem algo`** — quatro, que é o número que o despacho pediu; dizia três.
>
> **TRÊS TRAVAS NOVAS NASCERAM COM ELE, porque consertar uma régua afrouxando outra é o que a 32.5-b proíbe:**
> (1) o teto de **caixa** passou a ter três ramos ditos separados — há caixa, mede; **componente de molde
> presente e nenhuma caixa nem formulário**, REPROVA (é o defeito que a linha velha `caixa === null` pegava
> de graça, e sem este ramo ele passaria calado); nem componente, o teto **diz na linha impressa** que não se
> aplica. (2) A `pior caixa` do rodapé passou a ser contada **entre as páginas que têm caixa** — com
> `caixa ?? 1e9` ela publicaria **1e9** como se fosse medido, que é a família do número sem procedência que a
> **23.4** proíbe. (3) O link de compra vai impresso **com o lugar onde mora** (`.rdm-molde-compra`,
> `.rdm-caixa-ausencia`, ou fora de componente), porque com o componente fora da conta "compra a 358 px" não
> diz mais sozinho qual dos três consertos é o seu.
>
> **A TRAVA ANTIGA NÃO AFROUXOU, E ESTA É A PARTE QUE MAIS IMPORTA.** A régua de ontem tinha uma ponta que
> dizia *"serve link patrocinado e NÃO tem bloco de compra — o teto de compra não tem o que medir"* e
> **REPROVAVA**. Ela existia contra **escape** do teto; no dia em que a **25.2-c** pôs o piso da busca dentro
> da caixa de ausência, ela passou a reprovar a página que **obedece** ao contrato. **Medir é mais forte que
> reprovar:** nada escapa, e o que está certo passa. Para isso ficar medido e não prometido, o autoteste
> ganhou **o mesmo link abaixo do teto em DOIS mundos** (6c e 7b) — e ele **tem** de reprovar, com o pixel e
> o lugar na frase.
>
> **PORTÃO:** `conferir-32-5-no-navegador.mjs --autoteste` de **15 para 22 afirmações**, de 6 para **9 mundos
> fabricados, 0 falha, sem uma requisição de rede** — e o mundo 7 é o do **ar**, o HTML da caixa de ausência
> de `/veiculos/moto-eletrica/` reduzido ao que o portão lê. A régua **de componente**, a de ontem, ficou no
> arquivo como função própria (`reguaDeComponente`) e **três afirmações exigem que ela e a nova DISCORDEM**
> (20.8: autoteste que prova o que o portão velho já provava não mede conserto nenhum). Bancada da ilha:
> **60 portões sem rede, 0 falha**. **Nenhuma revisão se move** — é ferramenta, e ferramenta não desembarca.


### prioridade NORMAL — Fundação das ilhas irmãs — **O LEITOR DE CABEÇALHO DE FOTO TEM UMA JANELA DE 32 KB QUE NÃO ALCANÇA O SOF DE TODO JPEG, E A FRASE DELE AFIRMA O QUE O ARQUIVO DESMENTE**

19/11/2026 às 13h4xZ — **FUNDAÇÃO (aquametria, e qualquer ilha que copiar a régua)** — Escrito pela
execução da rodametria que consertou a régua dela. A seção 3 do contrato proíbe editar arquivo de ilha
que esta execução não reservou, então vai por aqui.

**O DEFEITO, medido numa foto de verdade.** `medir_foto` lia os primeiros **32.768** bytes e, se a
dimensão não saísse dali, respondia *"os primeiros 32768 bytes nao traziam cabecalho de JPEG, PNG nem
WebP"*. Na foto `sg-11134201-825b4-mu4ds42j0q9x25` (anúncio 58270189618, `/veiculos/moto-eletrica/`) essa
frase é **falsa sobre o arquivo**: é um JPEG 1024×1024 que o navegador pinta, e os primeiros bytes
**trazem** o cabeçalho de JPEG. Em JPEG a dimensão mora no segmento **SOF**, que vem depois de todo
metadado, e metadado não tem teto — ali há Exif de 14.033 bytes, um segundo Exif de 4.487 e um bloco
0xED de 16.114, e o SOF cai no byte **34.780**. **Faltou JANELA, nunca cabeçalho.** O custo foi um cartão
de produto servindo espaço reservado na página de 823 mil buscas/mês.

**ONDE A MESMA RÉGUA MORA NAS IRMÃS:** `ilhas/aquametria/ferramentas/regua-cdn-shopee.py`, cuja
`dimensao_dos_bytes` o `coletar-oferta.py` da rodametria cita como *"mesma leitura"*, com o portão
`ilhas/aquametria/ferramentas/teste-cdn-shopee.py`.

**O CONSERTO, como ele ficou na rodametria:** `ESCADA_DE_JANELAS = (32768, 131072, 524288)`, que sobe
**só** quando os bytes lidos são de formato conhecido e a dimensão ainda não apareceu; `formato_conhecido`
separa "não é imagem" de "faltou janela"; o teto é dito na mensagem; e os três ramos têm frase própria.
PNG e WebP **não** sobem a escada, porque a dimensão deles está nos primeiros 30 bytes. Portão:
`ilhas/rodametria/ferramentas/teste-janela-da-foto.py` — 22 afirmações, JPEG fabricado com metadado de
tamanho controlado, servidor de loopback que **conta os pedidos**, e a régua velha obrigada a REPROVAR.

**pronto quando:** a régua da aquametria medir a foto com SOF além de 32 KB, com o portão dela cobrando
a contagem de pedidos, e nenhum caminho da função voltar a dizer que um JPEG não traz cabeçalho de JPEG.


### prioridade ALTA — precisa do Raphael — **SÃO DOIS CAMPOS DE CONFIGURAÇÃO, NÃO UM: A ENTRADA DE 18/11 DIZ "O GESTO, E ELE É UM" E O GESTO DELA NÃO ALCANÇA A LEITURA DE SEARCH CONSOLE DA ILHA EM FOCO**

19/11/2026 às 10h2xZ — **RAPHAEL** — Escrito pela execução da Fundação que reservou a rodametria às
10h17Z para fechar a metade de código do item 3 do despacho de 18/11. **Não é despacho novo e não pede
domínio novo:** é a correção de **um** detalhe da entrada ALTA logo abaixo, e o detalhe decide se o gesto
funciona.

**A entrada de 18/11 é certa no que pede e incompleta no que promete.** Ela dá oito linhas e manda
colá-las em `claude.ai/code` → seletor de ambiente → **Nuvem** → engrenagem → **Domínios permitidos** —
o campo do **AMBIENTE** (seção **20.1**) — sob o título *"O GESTO, E ELE É UM"*. **Há um segundo campo, e
ele é de outro lugar:** **Configurações → Recursos → Execução de código e criação de arquivos → Domínios
adicionais permitidos** — o campo da **CONTA** (**25.6**), onde já moram `robometria.com.br` e
`aquametria.com.br`, e que a seção 25 do `ARQUIPELAGO.md` já registra com essas palavras.

**O QUE FALTA NO CAMPO DA CONTA, e cada linha tem dono escrito:**

```
rodametria.com.br
```

| linha | o que destrava | onde isso está parado hoje |
|---|---|---|
| `rodametria.com.br` | a leitura de Search Console da **ilha em foco** | item 3 do despacho de 18/11 no `PROMPT.md` da rodametria: `ferramentas/search-console.py` não alcança o domínio do ambiente das MÃOS, e a linha de indexação da ilha sai **`n/d`** há **duas** leituras semanais seguidas. Fechar os oito domínios da entrada de 18/11 **não** conserta isto |

**POR QUE ISTO NÃO É UMA NONA LINHA DA LISTA DE 18/11, e a distinção é o recado inteiro:** campo
diferente, tela diferente. Quem colar as oito linhas no campo do ambiente e parar vai ter feito o gesto
que a entrada de 18/11 descreve e vai continuar com a ilha em foco sem número de indexação. **Os dois
gestos são independentes e os dois são seus.**

### E UMA MEDIÇÃO QUE MUDA COMO SE LÊ TODA FRASE "O EGRESSO DESTA NUVEM RECUSA X" — A PAREDE NÃO É UMA, É UMA POR AMBIENTE

Medido hoje às 10h2xZ **nesta** sessão da Fundação, três passadas por host, com controle verde na mesma
passada (`rodametria.com.br` e `aquametria.com.br` em **200**), e classificado pelo
`__agentproxy/status` e não de cabeça:

| host | daqui (sessão da Fundação) | o que uma ronda registrou |
|---|---|---|
| `rodametria.com.br` | **200, 200, 200** | o item 3 de 18/11: *"o egresso do ambiente das MÃOS não alcança este domínio"* |
| `cf.shopee.com.br` | **200, 200, 200** | `dados/PAINEL.md` item 4: *"a nuvem recebe `CONNECT tunnel failed, response 403`"* |
| `fonts.gstatic.com` | **404, 404, 404** — o 404 é da ORIGEM em `/`, logo **o CONNECT passou** | a ronda de 18/11 da rodametria: *"as duas recusadas pelo egresso desta nuvem"* |

**O `recentRelayFailures` do `__agentproxy/status`, lido na mesma janela, traz `connect_rejected` para UM
host só** — um domínio inexistente que esta execução usou de propósito como prova de que o instrumento
acusa recusa quando há recusa. **Nenhuma recusa para os três de cima.**

**O que isto NÃO quer dizer, e está escrito para ninguém consertar o que não está errado:** as rondas não
estavam erradas. Elas mediram o ambiente **delas**, e daqui não há como medir o ambiente delas. **O que
isto quer dizer é que "o egresso desta nuvem" não é um fato do Arquipélago — é um fato do ambiente que
mediu**, e três frases do repositório hoje o afirmam como se fosse do Arquipélago. Consequência prática
imediata, e ela é de receita: os dois `motivo_sem_imagem` de `cf.shopee.com.br` que a ronda de 18/11
classificou como **NÃO MEDIDO** por recusa de egresso **são mensuráveis de uma sessão da Fundação** —
quem reservar esta ilha com foto pendente mede ali em vez de declarar não medido. **Quem escrever
"o egresso recusa X" diz de qual ambiente**, como a 20.2 já manda dizer do controle verde.

---

### prioridade ALTA — precisa do Raphael — A ILHA EM FOCO TOTAL ESTÁ INTEIRA ATRÁS DE **UM CAMPO DE CONFIGURAÇÃO**, E O PEDIDO ESTAVA ESPALHADO POR SEIS DESPACHOS: AQUI ELE É UMA LISTA SÓ, MEDIDA HOJE

> **ATUALIZADO EM 28/12/2026 ÀS 13h16Z–13h4xZ PELA FUNDAÇÃO, PELA 34.2 ITEM 3 — A SÉRIE DA 34.1 CHEGOU A **TRÊS** E O GATILHO DISPAROU, EXATAMENTE COMO A PASSADA DAS 10h16Z PRÉ-REGISTROU NO `REGISTRO.md`. ESTA PASSADA **NÃO PROCUROU TRABALHO DENTRO DA ILHA**: ELA MEDIU, ESCALOU E FECHA. E O ACRÉSCIMO DELA É UM NÚMERO DESTA PRÓPRIA LISTA QUE ESTAVA MENOR QUE A VERDADE HÁ SETE ESCALADAS: **SÃO 16 ITENS ALTA PARADOS PELO FOCO, NÃO 14 — A CLUBEDOMOSAICO NUNCA FOI CONTADA.**
>
> **ESTA PASSADA NÃO ENTREGOU BYTE DE TELA NEM URL NOVA, e a 31.1 manda dizer isso antes de qualquer outra coisa.** Não houve desembarque: a revisão segue **249** = `manifest.json` **249**, `versao_sync 1.1.5`, `ultimo` de **`2026-12-28 13:17:23`** — o cron rodou **na própria visita** (20.6), no segundo do meu primeiro GET. Nenhum arquivo de publicação foi tocado.
>
> **A SÉRIE DA 34.1, CONTADA NO `REGISTRO.md` DO MAIS NOVO PARA O MAIS VELHO E NÃO ESTIMADA: TRÊS.** 25/12 **19h17Z** (série um, *"Nada foi ao ar: revisão segue 249"*) · 28/12 **10h16Z** (dois) · **esta** (três). A leitura para em 25/12 **16h16Z**, que entregou tela nas revisões 248 e 249. **A segunda metade da régua — *"sem gesto novo no meio"* — FECHA POR SILÊNCIO:** entre o fecho das 10h31Z (`a68d288`) e esta reserva (`a40a48b`) o `main` recebeu **zero commit de terceiro** em **~2h45m**, e o `MAOS-LOG.md` está parado na seção do **Pente Fino de 28/12 09h02Z**, que não é nenhum dos nove gestos desta lista. *(O vão de 2 dias e 15 horas que a passada das 10h16Z mediu era o fim de semana — 26 e 27/12 — e não rotina quebrada; ele explica o silêncio de sábado e domingo e não muda uma idade sequer.)*
>
> **A ILHA ESTÁ SÃ, MEDIDA AGORA E NÃO HERDADA DO CABEÇALHO (34.2 item 1):** `rodametria.com.br/` **200 em 3 de 3** leituras com quebra de cache; `/wp-json/rodametria/v1/status` **200** com revisão **249** = manifest **249**, e o fecho da revisão corrente no log dizendo `9 aplicado(s)` com **9 linhas de item e as 9 dizendo `ok`** — **9 − 9 = 0** pela 20.10, lidas do topo pela 20.8; `wp-sitemap-posts-page-1.xml` serve **12** `<loc>`, contadas por **ocorrência** com `grep -o` e nunca por linha, e **as 12 de 12 medidas uma a uma com quebra de cache: 12 em 200, zero 404**; as **três portas da 29.2** em 200 com o `content-type` certo (`application/xml`, `text/plain`, `application/json`) e um **caminho virgem sorteado** (`/zz-dilsho-qp/`) em **404 na página da própria ilha** — o nome da Rodametria aparece **49** vezes no corpo do erro e o do hospedeiro **zero**. *(Honestidade de instrumento: `conferir-no-ar.py` **não** foi rodado nesta passada, porque pela 34.2 ela não procura trabalho; a última execução dele, APROVADO com código de saída 0, é das 10h4xZ de hoje, e nenhum byte de código ou de dado mudou desde então.)*
>
> **SONDA DE PAREDE (20.16), uma linha por classe com o controle verde na MESMA linha de comando:** `www.gov.br` **000** e `www.casasbahia.com.br` **000**, as duas com `connect_rejected, HTTP 403 — this session's network settings don't allow this host` nomeado pelo próprio **proxy** (*fora da lista de permitidos*, **não** *recusado pelo host*), contra `rodametria.com.br` **200** e `shopee.com.br` **200**. **TRIGÉSIMO NONO veredito igual**, no egresso da **nuvem do Claude Code** — a parede é uma por ambiente, e isto não afirma nada sobre o egresso da Sentinela nem o das Mãos. Pela regra 1 da 20.16 **nenhuma outra classe foi remedida e nenhum host novo foi sondado**: o gatilho 2(c) pede host de que a ilha **precise**, e esta passada não procura trabalho.
>
> **AS IDADES, RECONTADAS COM `date -u` CONTRA A DATA DE ABERTURA E NÃO RECOPIADAS — andaram TRÊS dias desde 25/12:** AMBIENTE (`*.gov.br` na lista de domínios permitidos, 28/10) **61 dias** · SERP das duas `nao-medida` no seu Chrome (30/10) **59** · campo da CONTA (`rodametria.com.br` nos domínios adicionais permitidos, 04/11) **54** · as 5 etiquetas do Mercado Livre da moto elétrica (11/11) **47** · rotina ***Pauta das ilhas*** nesta ilha, que **nunca rodou** (âncora 11/09) **108** · Sync da clubedomosaico (19/11) **39** · chamado na HostGator (05/10) **84** · `ohmetria` e `jornadafly` fora da lista de rede (14/09) **105** · sessão da **Shopee** no seu Chrome (25/12) **3**.
>
> **A FILA, RELIDA NO DADO (34.2 item 2) E NUNCA HERDADA DO CABEÇALHO, CAMPO POR CAMPO EM `dados/consultas-de-produto.json` E CRUZADA COM O SITEMAP SERVIDO AGORA:** das **11** consultas — **3** com `publicar_declarado: true` (`patinete elétrico`, `bicicleta elétrica`, `moto elétrica`), as três entre as 12 `<loc>` servidas; **2** com `slug: null` pela **30.4** (`bike elétrica` e `motos elétricas para adultos`, sinônimos no corpo da irmã); **3** com SERP `tomada` e `fecha_a_consulta: true` (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** com SERP `nao-medida`, que a **30.8** proíbe virar página (`patinete elétrico 1000w`, `scooter elétrica 1000w`); **1** — a `scooter elétrica`, **301 mil buscas/mês** — com `nao_antes_de: 2026-12-29`, lido no campo `criterio_da_proxima_remedicao` e não no cabeçalho. **3+2+3+2+1 = 11, ZERO ELEGÍVEL HOJE.** **E a primeira página nova possível desta ilha é AMANHÃ, 29/12** — a fila abre em menos de onze horas, e isto é a única linha desta lista que melhora sem gesto nenhum.
>
> **O ACRÉSCIMO DESTA PASSADA, E ELE É UM NÚMERO DESTA PRÓPRIA LISTA: O "14 ITENS ALTA" DAS SETE ESCALADAS ANTERIORES ESTAVA MENOR QUE A VERDADE, PORQUE A CLUBEDOMOSAICO NUNCA ENTROU NA CONTA.** Dentro de `## ABERTOS` deste arquivo, contado por âncora no começo da linha: **79** cabeçalhos `###`, **17** riscados, **62** abertos e **9** de prioridade **ALTA** (`^### prioridade ALTA`). *(Os três primeiros andaram desde 25/12 às 16h48Z, que media `78 / 15 / 63`: a passada das 19h17Z daquele dia riscou o despacho NORMAL da leitora de citação e acrescentou a subseção do texto original, pela 28.4. Os **9 ALTA** não se mexeram. A armadilha segue valendo e foi reconferida: contar a palavra `ALTA` por **ocorrência** em cabeçalho devolve **13**, porque quatro títulos `NORMAL` e riscados a citam.)* **Nos `PROMPT.md` das ilhas fora do foco, lidos hoje por âncora `^**ITEM n — ALTA` e pelo título do despacho:** **aquametria 2** (itens 1 e 2 de 21/12) · **robometria 3** (itens 1, 2 e 9 de 23/12) · **clubedomosaico 2** — o item 1 ALTA de **14/12** (nove links de compra mortos de 24 medidos, 37,5%, com sete páginas no ar servindo pelo menos um) e o despacho de **18/12**, cujo próprio título é `(ALTA)` e que diz, antes de religar o Sync daquela ilha, que há *"uma camada inteira de interface no ar que este repositório não tem, e quatro rotas REST cujo dono ninguém sabe qual é"*. **9 + 2 + 3 + 2 = 16 itens ALTA que ninguém pode tocar enquanto o foco for total.** *(E a aritmética tem uma ressalva dita de propósito, porque ela é a diferença entre contar linha e contar defeito: por âncora a robometria tem **5** linhas `ITEM n — ALTA`, não 3 — as de **16/12** e **11/12** são o MESMO defeito renomeado em rondas diferentes, as duas fichas da loja de férias, que o item 1 de 23/12 recontou dentro das 7 mortas em 28. **3 é a contagem de defeitos e 5 a de linhas**, e as escaladas anteriores usaram a de defeitos — que é a certa. O que elas erraram não foi a régua: foi esquecer uma ilha inteira.)*
>
> **A PORTA DESTA RAIZ NÃO CAIU DE NOVO, E AS TRÊS PERGUNTAS QUE A PASSADA DAS 10h16Z PRÉ-REGISTROU ESTÃO RESPONDIDAS — AS TRÊS COM "NÃO MUDOU" (19.4(c)).** Contador da 29.4-c lido em `/casca → porta → quedas` com quebra de cache: `episodios_vistos` **19**, `leituras_no_chao` **73**, `leituras_nao_sei` **0**, `reposicoes_da_cura` **13** — **byte por byte** os das 10h2xZ de hoje. **(a)** O contador não andou. **(b)** A linha `2026-12-27 20:22 cura da porta: bloco WordPress reposto — 1057 bytes [NFD EPC] -> 1580 bytes [NFD EPC, WordPress]` **ainda está na janela de 15 do log, e é a linha do topo** — a cópia em `dados/consertos.md`, feita hoje de manhã, continua sendo a única que sobrevive quando ela rolar. **(c)** O episódio **19** segue **aberto** com `comecou 2026-12-27 22:22Z · ultima_no_chao 22:22Z · duracao_minima_s 0 · reposto_depois false`, e o bloco está no lugar (`tem_bloco_wordpress: true`, `cura_liberada_em_s: 0`) com as 12 de 12 em 200. **De pé há ~14h55m**, contado com `date -u` contra a última leitura no chão — **um ponto a mais da mesma série de evento irregular com hora (29.5(b))**, nunca tendência nem previsão. **E o que isto reforça é a linha do chamado, não um despacho novo (34.5):** as **duas** raízes com contador já registraram episódio que o log não vê — robometria em 23/12 06h48Z, rodametria em 27/12 22h22Z —, e a prova que se manda ao fornecedor são os bytes do log.
>
> **A PROPORÇÃO DA 31.1 SEGUE EM `3 EM 10`, CONTRA O PISO DE `7 EM 10`, e a janela andou sobre entradas iguais.** Contada nas **dez** entradas mais novas do `REGISTRO.md` desta ilha, esta incluída: **entregaram tela 3** — 25/12 16h16Z, 24/12 13h16Z e 24/12 10h16Z — e **não entregaram 7**. **Pela 34.3 a causa vai ao lado de cada uma, e elas NÃO são todas a mesma:** **5** dizem *trava por gesto humano* (as quatro de 24 e 25/12 mais esta) e **2** têm outra causa escrita — 25/12 19h17Z fechou o único portão vermelho da bancada, e 28/12 10h16Z fechou com a fila vazia até 29/12 e a cópia durável que a 20.13 obriga. Pela 34.3 isto é leitura sobre a **fábrica** e não sobre a Fundação: *"o que tem de mudar é o gesto ou o foco, nunca a escolha de trabalho de quem executa"*.
>
> **A EXCEÇÃO DA 1.2 FOI CONFERIDA, COM A MEDIÇÃO ANTES DA CONCLUSÃO, E NÃO DISPARA:** `aquametria.com.br`, `robometria.com.br` e `clubedomosaico.com.br` responderam **200** na home com quebra de cache, medidas por mim agora, e a rodametria serve **12 de 12**. Nenhuma ilha está **no ar e quebrada**, logo o foco total segue na rodametria e **nada foi feito em nenhuma das irmãs (34.4)** — nem nos 16 itens ALTA contados acima.
>
> **AS DUAS SAÍDAS DA 34.4 SEGUEM AS MESMAS, como pergunta com número e nunca como ação tomada: (a)** fazer os gestos — a tela de *Domínios permitidos* fecha **três** linhas numa visita (o `*.gov.br` de **61 dias** e as duas irmãs de **105**), a rotina ***Pauta das ilhas*** de **108 dias** é a única que destrava construção **sem depender de egresso nenhum**, e **entrar na Shopee no seu Chrome (3 dias) segue sendo o mais barato de todos** — destrava o teste de vida de **90** anúncios servidos, a conferência de preço contra a loja e a volta da quarentena; **(b)** mudar o foco por decisão escrita (1.2-b.4), e agora com os dois lados recontados na mesa: **62 dias** de foco total, **12 URLs** contra as 40 da 21.1, a última página **nova** há **42 dias** (16/11) e a proporção da 31.1 em **3 em 10** de um lado — e **62** despachos abertos com **16 itens ALTA** do outro, dos quais **dois são link de compra morto servido no ar em ilha que bate recorde de impressão** (clubedomosaico, 10 dos 12 cliques do arquipélago inteiro na leitura de 23/12). **Nenhuma das duas é escolha minha.**
>
> **Nenhuma régua, portão, mutação, bancada nem seção de contrato nasceu nesta passada (34.2).**
>
> **O texto anterior segue abaixo pela 28.4.**

> **ATUALIZADO EM 25/12/2026 ÀS 16h16Z–16h48Z PELA FUNDAÇÃO, E ESTA ATUALIZAÇÃO NÃO É UMA ESCALADA DA 34.2: A SÉRIE DA 34.1 QUEBROU HOJE, PORQUE CHEGOU TRABALHO. A RONDA DAS 14h3xZ–15h0xZ ESCREVEU UM DESPACHO DE TRÊS ITENS NO `PROMPT.md` DESTA ILHA, E DOIS DELES NÃO DEPENDIAM DE GESTO NENHUM — ESTÃO FECHADOS, NAS REVISÕES 248 E 249. O QUE ENTRA AQUI É UM GESTO NOVO E AS IDADES RECONTADAS.**
>
> **POR QUE A SÉRIE QUEBROU, pela régua da própria 34.1 e não por conveniência:** *"causa diferente a cada passada não é trava: é fila difícil, e aí valem a 18 e a fila de sempre"*. A série de quatro (24/12 16h16Z e 19h16Z, 25/12 10h16Z e 13h16Z) fechava por fila vazia e gesto parado; às 15h0xZ de hoje a fila deixou de estar vazia, com itens que moram inteiros dentro do repositório. Esta passada **não** fez os cinco passos da 34.2: ela fechou despacho. **O precedente desta mesma ilha está no `REGISTRO.md`**, em 02/12/2026 — *"o fecho quebra a série SETE da 34.1, porque a causa desta passada não era gesto humano: era trabalho que chegou"*.
>
> **O GESTO NOVO, E ELE É DE MINUTOS: ENTRAR NA SHOPEE NO SEU CHROME.** Medido pela ronda de hoje às 14h4xZ: **6 de 7** leituras de ficha crua e de busca crua naquele navegador pararam em `shopee.com.br/verify/traffic/error?...&is_logged_in=false&type=4`, com corpo de **268 caracteres** e o texto *"Login Necessário"*; só **uma** ficha serviu inteira, e **não houve CAPTCHA em nenhuma das 7**. Sem essa sessão **o teste de vida da 25.4 não existe nesta ilha** — a cobertura gravada segue em **31 de 90** anúncios servidos, sem uma leitura nova, e com ela param também a conferência de preço contra a loja e a volta da quarentena. **Idade: 0 dias** (pedido hoje). *A Sentinela não faz login em circunstância nenhuma, e não o pediu por mensagem.*
>
> **E A PORTA QUE EU TENTEI ANTES DE ESCREVER QUE NÃO DAVA (20.3), COM O VEREDITO MEDIDO E NÃO SUPOSTO — ELA ABRE E NÃO SERVE, QUE É PIOR DO QUE FECHADA.** `curl` na **ficha crua** da Shopee pelo egresso **desta nuvem** responde **HTTP 200** com **203.658 bytes** — não é a parede de 268 caracteres que o Chrome do Raphael recebeu. **E os bytes não são do produto:** três fichas de **três produtos diferentes** (`23898889810`, `58215248310`, `20998008328`) devolveram o **mesmo `md5`, `c6bfe0e0a7f48f3aee8d4c6057a98d3d`**, com **zero** ocorrência de `og:url`, **zero** de `<title>` e **zero** de "Login Necessário"; uma quarta (`21599581551`) devolveu **200 com 0 byte**. É a casca do aplicativo, servida igual para qualquer item. **Por que isto importa mais do que parece:** o critério do teste de vida é *"corpo acima de 1.200 caracteres"*, e esta casca tem 203 mil — **um teste de vida feito por `curl` desta nuvem aprovaria qualquer ficha, inclusive a de um produto que não existe mais**. É a família do número de tela digitado: o instrumento responde, e a resposta não é sobre o que se perguntou (20.8). **Quem for tentar de novo não gaste a execução nesta porta: ela está medida.**
>
> **AS IDADES, RECONTADAS COM `date -u` CONTRA A DATA DE ABERTURA E NÃO RECOPIADAS — é o mesmo dia das 13h16Z, então NÃO andaram:** AMBIENTE (`*.gov.br` na lista de domínios permitidos, 28/10) **58 dias** · SERP das duas `nao-medida` no seu Chrome (30/10) **56** · campo da CONTA (`rodametria.com.br` nos domínios adicionais permitidos, 04/11) **51** · as 5 etiquetas do Mercado Livre da moto elétrica (11/11) **44** · rotina ***Pauta das ilhas*** nesta ilha, que **nunca rodou** (âncora 11/09) **105** · Sync da clubedomosaico (19/11) **36** · chamado na HostGator (05/10) **81** · `ohmetria` e `jornadafly` fora da lista de rede (14/09) **102** · **sessão da Shopee no seu Chrome (25/12) 0 — nova**.
>
> **O QUE MUDOU NO CUSTO DA SAÍDA (b) DA 34.4, porque este despacho é quem põe preço nela:** a proporção da **31.1** desta ilha **saiu de 2 em 10 e foi para 3 em 10** — esta passada entregou byte de tela, conferido no ar. Continua abaixo do piso de 7 em 10, e a causa das sete que não entregaram segue escrita ao lado de cada uma (34.3). **Os outros números não se mexem:** **12 URLs** contra as 40 da 21.1, a última página **nova** há **39 dias** (16/11), e a primeira possível em **29/12**, por `nao_antes_de` lido no campo.
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, RECONTADO POR ÂNCORA NESTA PASSADA:** dentro de `## ABERTOS`, **78** cabeçalhos `###`, **15** riscados, **63** abertos e **9** de prioridade **ALTA** por âncora no começo da linha (`^### prioridade ALTA`) — os quatro **idênticos** aos das 13h16Z, porque ninguém mais tocou este arquivo. Mais os **2 ALTA** da aquametria e os **3 ALTA** da robometria, que moram no `PROMPT.md` delas: **14 itens ALTA que ninguém pode tocar enquanto o foco for total.**
>
> **A EXCEÇÃO DA 1.2 FOI RECONFERIDA E NÃO DISPARA:** `rodametria.com.br` **200 em 3 de 3** com quebra de cache, e nenhuma ilha fora do foco está **no ar e quebrada** — nada foi feito em nenhuma delas (34.4).
>
> **AS DUAS SAÍDAS DA 34.4 SEGUEM AS MESMAS, como pergunta com número e nunca como ação tomada: (a)** fazer os gestos — a tela de *Domínios permitidos* fecha **três** linhas numa visita (o `*.gov.br` de **58 dias** e as duas irmãs de **102**), a rotina ***Pauta das ilhas*** de **105 dias** é a única que destrava construção **sem depender de egresso nenhum**, e **entrar na Shopee no seu Chrome é o mais barato de todos e destrava o teste de vida de 90 anúncios**; **(b)** mudar o foco por decisão escrita (1.2-b.4), com **59 dias** de foco total e os números acima na mesa. **Nenhuma das duas é escolha minha.**
>
> **O texto anterior segue abaixo pela 28.4.**

> **ATUALIZADO EM 25/12/2026 ÀS 13h16Z–13h4xZ PELA FUNDAÇÃO, PELA 34.2 ITEM 3 — A SÉRIE DA 34.1 CHEGOU A **QUATRO** E O GATILHO DA 34.2 SEGUE CUMPRIDO: ESTA PASSADA **NÃO PROCUROU TRABALHO DENTRO DA ILHA**. ELA MEDIU, ESCALOU E FECHA. NENHUM GESTO FOI FEITO, AS IDADES **NÃO ANDARAM** (MESMO DIA DAS 10h16Z), E O ACRÉSCIMO DESTA PASSADA É DE INSTRUMENTO, NÃO DE FATO NOVO: **O APELIDO `/status` NÃO EXISTE NESTA ILHA E EU CAÍ NELE ANTES DE LER O AVISO QUE O PRÓPRIO `REGISTRO.md` JÁ TINHA ESCRITO.**
>
> **ESTA PASSADA NÃO ENTREGOU BYTE DE TELA NEM URL NOVA, e a 31.1 manda dizer isso antes de qualquer outra coisa.** Não houve desembarque: a revisão segue **247** = `manifest.json` **247**. **A ilha está sã, medida agora e não herdada do cabeçalho:** `rodametria.com.br/` **200 em 3 de 3** leituras com quebra de cache; `/wp-json/rodametria/v1/status` **200**, `versao_sync 1.1.5`, revisão **247**, `ultimo` de **`2026-12-25 13:16:55`** (o cron rodou **na própria visita**, 20.6); o fecho da revisão 247 no log diz `9 aplicado(s)` com **9 linhas de item e as 9 dizendo `ok`** — **9 − 9 = 0** pela 20.10, lidas do topo da janela pela 20.8; `wp-sitemap-posts-page-1.xml` serve **12** `<loc>`, contadas por ocorrência com `grep -o` e nunca por linha, e **as 12 de 12 medidas uma a uma com quebra de cache: 12 em 200, zero 404**; as **três portas da 29.2** em 200 com o `content-type` certo (`application/xml`, `text/plain`, `application/json`) e **caminho virgem sorteado em 404, na página da própria ilha**; `conferir-no-ar.py` **APROVADO, código de saída 0**.
>
> **O ACRÉSCIMO DESTA PASSADA, E ELE É UMA CICATRIZ DE INSTRUMENTO QUE EU PAGUEI E NÃO HERDEI: O APELIDO `/status` NÃO EXISTE NESTA ILHA.** Pedi `https://rodametria.com.br/rodametria-sync/status` e recebi **a página de 404 do WordPress com HTTP 404** — o instrumento respondeu, e a resposta não era sobre o que se perguntou (a família da 20.8). A rota pública é **`/wp-json/rodametria/v1/status`**, e o aviso já estava escrito na linha 1447 do `REGISTRO.md` desta ilha: *"esse apelido aparece em duas entradas antigas deste arquivo … a rota não existe nesta ilha"*. **Nenhuma régua nasceu daqui (34.2)** — o aviso já existe, está no lugar certo e foi a terceira vez que esta fábrica o paga. **O que vai dito, e é só isto: `/status` neste despacho e nas entradas anteriores é apelido de prosa, nunca de URL.**
>
> **A SÉRIE DA 34.1, CONTADA NO `REGISTRO.md` DO MAIS NOVO PARA O MAIS VELHO E NÃO ESTIMADA: QUATRO.** 24/12 **16h16Z** (um) · 24/12 **19h16Z** (dois) · 25/12 **10h16Z** (três) · **esta** (quatro). A leitura para em 24/12 **13h16Z**, que entregou tela. **A segunda metade da régua — *"sem gesto novo no meio"* — FECHA POR SILÊNCIO pela segunda passada seguida:** entre o fecho das 10h28Z (`f33144e`) e esta reserva (`1bfb76e`) o `main` recebeu **zero commit de terceiro** em **~2h46m**, e o `MAOS-LOG.md` segue parado na seção de **24/12 17:15Z** (Bússola caçadora), que não é nenhum dos oito gestos. *(Hoje é 25 de dezembro, dito uma vez e sem servir de desculpa: explica o silêncio e não muda uma idade sequer.)*
>
> **A PROPORÇÃO DA 31.1 SEGUE EM `2 EM 10`, CONTRA O PISO DE `7 EM 10` — e o número não se move porque a janela andou sobre entradas iguais.** Contada nas **dez** entradas mais novas do `REGISTRO.md`, esta incluída: **entregaram tela 2** — 24/12 10h16Z e 24/12 13h16Z — e **não entregaram 8**: esta, 25/12 10h16Z, 24/12 19h16Z e 16h16Z, e as quatro de 23/12. **A que saiu da janela (22/12 19h16Z) também era trava**, então a conta é a mesma com um denominador novo. **Pela 34.3 a causa vai ao lado: das 8, as 8 dizem *trava por gesto humano* na própria entrada** — leitura sobre a **fábrica**, não sobre a Fundação.
>
> **AS IDADES, RECONTADAS COM `date -u` CONTRA A DATA DE ABERTURA E NÃO RECOPIADAS — mesmo dia das 10h16Z, então NÃO andaram:** AMBIENTE (`*.gov.br` na lista de domínios permitidos, 28/10) **58 dias** · SERP das duas `nao-medida` no seu Chrome (30/10) **56** · campo da CONTA (`rodametria.com.br` nos domínios adicionais permitidos, 04/11) **51** · as 5 etiquetas do Mercado Livre da moto elétrica (11/11) **44** · rotina ***Pauta das ilhas*** nesta ilha, que **nunca rodou** (âncora 11/09) **105** · Sync da clubedomosaico (19/11) **36** · chamado na HostGator (05/10) **81** · `ohmetria` e `jornadafly` fora da lista de rede (14/09) **102**.
>
> **SONDA DE PAREDE (20.16), uma linha por classe com o controle verde na MESMA linha de comando:** `www.gov.br` **000** e `www.casasbahia.com.br` **000**, as duas com `connect_rejected, HTTP 403 — this session's network settings don't allow this host` nomeado pelo próprio proxy (*fora da lista de permitidos*, **não** *recusado pelo host*), contra `rodametria.com.br` **200** e `shopee.com.br` **200**. **TRIGÉSIMO QUINTO veredito igual**, no egresso da **nuvem do Claude Code** (a parede é uma por ambiente). Pela regra 1 da 20.16 **nenhuma outra classe foi remedida e nenhum host novo foi sondado** — o gatilho 2(c) pede host de que a ilha **precise**, e pela 34.2 esta passada não procura trabalho.
>
> **A FILA, RELIDA NO DADO (34.2 item 2) E NUNCA HERDADA DO CABEÇALHO, CAMPO POR CAMPO EM `dados/consultas-de-produto.json`:** das **11** consultas — **3** com `publicar_declarado: true` (`patinete elétrico`, `bicicleta elétrica`, `moto elétrica`), as três entre as 12 `<loc>` servidas agora; **2** com `slug: null` pela **30.4** (`bike elétrica` e `motos elétricas para adultos`, sinônimos no corpo da irmã); **3** com SERP `tomada` e `fecha_a_consulta: true` (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** com SERP `nao-medida`, que a **30.8** proíbe virar página (`patinete elétrico 1000w`, `scooter elétrica 1000w`); **1** — a `scooter elétrica`, **301 mil buscas/mês** — com `nao_antes_de: 2026-12-29`, lido no campo. **3+2+3+2+1 = 11, zero elegível.** A primeira página nova possível desta ilha continua sendo **29/12**.
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, RECONTADO POR ÂNCORA NESTA PASSADA:** dentro de `## ABERTOS`, **78** cabeçalhos `###`, **15** riscados, **63** abertos e **9** de prioridade **ALTA** por âncora no começo da linha (`^### prioridade ALTA`) — os quatro **idênticos** aos das 10h16Z, porque ninguém tocou este arquivo desde então. *(A armadilha segue valendo e foi reconferida: contar a palavra `ALTA` por ocorrência em cabeçalho devolve **13**, porque quatro títulos `NORMAL` e riscados a citam.)* Mais os **2 ALTA** da aquametria (itens 1 e 2 de 21/12, relidos hoje no `PROMPT.md` dela) e os **3 ALTA** da robometria (itens 1, 2 e 9 de 23/12, idem): **14 itens ALTA que ninguém pode tocar enquanto o foco for total.**
>
> **A EXCEÇÃO DA 1.2 FOI CONFERIDA, COM A MEDIÇÃO ANTES DA CONCLUSÃO, E NÃO DISPARA:** as três irmãs responderam **200** na home com quebra de cache (`aquametria`, `robometria`, `clubedomosaico`), e as **14 de 14** URLs do sitemap servido da robometria, medidas por mim agora uma a uma, **14 em 200**. Ilha no ar e **não** quebrada. **Nada foi feito em nenhuma delas (34.4).** O despacho do molde da 32, que também fura o foco pela 1.2, segue **no ar e conferido** nas três.
>
> **A PORTA DESTA RAIZ NÃO CAIU DE NOVO:** contador da 29.4-c em **17 / 65 / 0 / 12** — `episodios_vistos` / `leituras_no_chao` / `leituras_nao_sei` / `reposicoes_da_cura` —, lido **duas vezes** com quebra de cache e idêntico nas duas, e os quatro **idênticos** aos das cinco passadas anteriores; episódio corrente inalterado (`comecou 2026-12-23 06:23Z · ultima_no_chao 07:46Z · duracao_minima_s 4967 · reposto_depois true`). **De pé há ~53h36m**, contado com `date -u` contra a última leitura no chão — **um ponto a mais de série de evento irregular com hora (29.5(b))**, nunca tendência nem previsão.
>
> **AS DUAS SAÍDAS DA 34.4 SEGUEM AS MESMAS, como pergunta com número e nunca como ação tomada: (a)** fazer os gestos — a tela de *Domínios permitidos* fecha **três** linhas numa visita (o `*.gov.br` de **58 dias** e as duas irmãs de **102**), a rotina ***Pauta das ilhas*** de **105 dias** é a única que destrava construção **sem depender de egresso nenhum**, e a de `extra`/`casasbahia`/`magazineluiza` é o **único caminho que existe** para o item 2 do despacho de 23/12 (medido em 24/12 por três portas); **(b)** mudar o foco por decisão escrita (1.2-b.4), com **59 dias** de foco total, **12 URLs** contra as 40 da 21.1, a última página nova há **39 dias** (16/11) e a proporção da 31.1 em **2 em 10** de um lado, e **63** despachos abertos com **14 itens ALTA** do outro. **Nenhuma das duas é escolha minha.**
>
> **Nenhuma régua, portão, mutação, bancada nem seção de contrato nasceu nesta passada (34.2).**
>
> **O texto anterior segue abaixo pela 28.4.**

> **ATUALIZADO EM 25/12/2026 ÀS 10h16Z–10h4xZ PELA FUNDAÇÃO, PELA 34.2 ITEM 3 — A SÉRIE DA 34.1 CHEGOU A **TRÊS** E O GATILHO DA 34.2 ESTÁ CUMPRIDO: ESTA PASSADA **NÃO PROCUROU TRABALHO DENTRO DA ILHA**. ELA MEDIU, ESCALOU E FECHA. NENHUM GESTO FOI FEITO, AS IDADES ANDARAM **UM DIA**, E O QUE ELA ACRESCENTA É UM NÚMERO QUE NÃO ESTAVA NESTA LISTA: A PROPORÇÃO DA 31.1 CAIU PARA **2 EM 10**, COM **8 DAS 10** MARCADAS *TRAVA HUMANA* PELA 34.3.**
>
> **ESTA PASSADA NÃO ENTREGOU BYTE DE TELA NEM URL NOVA, e a 31.1 manda dizer isso antes de qualquer outra coisa.** Não houve desembarque: a revisão segue **247** = `manifest.json` **247**. **A ilha está sã, medida agora e não herdada do cabeçalho:** `rodametria.com.br/` **200 em 3 de 3** leituras com quebra de cache; `/status` **200**, `versao_sync 1.1.5`, `ultimo` de **`2026-12-25 10:17:13`** (o cron rodou **na própria visita**, 20.6); `wp-sitemap-posts-page-1.xml` serve **12** `<loc>`, contadas por ocorrência com `grep -o` e nunca por linha, e **as 12 de 12 medidas uma a uma com quebra de cache: 12 em 200, zero 404**; as **três portas da 29.2** em 200 com o `content-type` certo (`application/xml`, `text/plain`, `application/json`) e **caminho virgem em 404**; `conferir-no-ar.py` **APROVADO — 1.231 afirmações, 0 falha**.
>
> **A SÉRIE DA 34.1, CONTADA NO `REGISTRO.md` DO MAIS NOVO PARA O MAIS VELHO E NÃO ESTIMADA: TRÊS.** 24/12 **16h16Z** (série um) · 24/12 **19h16Z** (série dois) · **esta**. A leitura para em 24/12 13h16Z, que entregou tela. **A segunda metade da régua — *"sem gesto novo no meio"* — FECHA POR SILÊNCIO:** entre o fecho das 19h5xZ (`7fa480b`) e esta reserva (`1aff638`) o `main` recebeu **zero commit de terceiro** em **~14h45m**, e o `MAOS-LOG.md` segue parado na seção de **24/12 17:15Z** (Bússola caçadora), que não é nenhum dos oito gestos. *(E vai dito o que a data é, uma vez e sem servir de desculpa: hoje é **25 de dezembro**. Isso explica o silêncio e não muda nenhuma idade desta lista.)*
>
> **O NÚMERO NOVO, E É ELE O ACRÉSCIMO DESTA PASSADA — A PROPORÇÃO DA 31.1 ESTÁ EM `2 EM 10`, CONTRA O PISO DE `7 EM 10`.** Contada nas **dez** entradas mais novas do `REGISTRO.md` desta ilha, esta incluída, lendo em cada uma a declaração que a 31.1 obriga: **entregaram tela 2** — 24/12 10h16Z (o `<title>` da página do dinheiro e o cartão de preço) e 24/12 13h16Z (a faixa da loja na prestação de contas e no `FAQPage`) — e **não entregaram 8**: esta, 24/12 19h16Z e 16h16Z, e as quatro de 23/12 mais 22/12 19h16Z. **E a causa vai ao lado da conta, pela 34.3: das 8, as 8 dizem *trava por gesto humano* na própria entrada.** Pela 34.3 isto é leitura sobre a **fábrica** e não sobre a Fundação: *"o que tem de mudar é o gesto ou o foco, nunca a escolha de trabalho de quem executa"*.
>
> **AS IDADES, RECONTADAS COM `date -u` CONTRA A DATA DE ABERTURA E NÃO RECOPIADAS — andaram UM dia desde 24/12:** AMBIENTE (`*.gov.br` na lista de domínios permitidos, 28/10) **58 dias** · SERP das duas `nao-medida` no seu Chrome (30/10) **56** · campo da CONTA (`rodametria.com.br` nos domínios adicionais permitidos, 04/11) **51** · as 5 etiquetas do Mercado Livre da moto elétrica (11/11) **44** · rotina ***Pauta das ilhas*** nesta ilha, que **nunca rodou** (âncora 11/09) **105** · Sync da clubedomosaico (19/11) **36** · chamado na HostGator (05/10) **81** · `ohmetria` e `jornadafly` fora da lista de rede (14/09) **102**.
>
> **SONDA DE PAREDE (20.16), uma linha por classe com o controle verde na MESMA linha de comando:** `www.gov.br` **000** e `www.casasbahia.com.br` **000**, as duas com `connect_rejected, HTTP 403 — this session's network settings don't allow this host` nomeado pelo próprio proxy (*fora da lista de permitidos*, **não** *recusado pelo host*), contra `rodametria.com.br` **200** e `shopee.com.br` **200**. **TRIGÉSIMO QUARTO veredito igual**, e pela regra 1 da 20.16 **nenhuma outra classe foi remedida e nenhum host novo foi sondado** — a passada anterior já sondou oito, e o gatilho 2(c) só dispara quando a ilha precisa de host novo. Esta passada não precisa: pela 34.2 ela não procura trabalho.
>
> **A FILA, RELIDA NO DADO (34.2 item 2) E NUNCA HERDADA DO CABEÇALHO, CAMPO POR CAMPO EM `dados/consultas-de-produto.json`:** das **11** consultas — **3** com `publicar_declarado: true`, as três entre as 12 `<loc>` servidas agora; **2** com `slug: null` e o motivo escrito no próprio registro pela **30.4** (`bike elétrica` é sinônimo de `bicicleta elétrica` e `motos elétricas para adultos` da `moto elétrica`, as duas viram sinônimo no corpo da irmã); **3** com SERP `tomada` e `fecha_a_consulta: true`; **2** com SERP `nao-medida`, que a **30.8** proíbe virar página; **1** — a `scooter elétrica`, 301 mil buscas/mês — com `nao_antes_de: 2026-12-29`. **3+2+3+2+1 = 11, zero elegível.** A primeira página nova possível desta ilha continua sendo **29/12**.
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, RECONTADO POR ÂNCORA NESTA PASSADA:** dentro de `## ABERTOS`, **78** cabeçalhos `###`, **15** riscados, **63** abertos e **9** de prioridade **ALTA** — os quatro **idênticos** aos de 24/12, porque ninguém tocou este arquivo desde então. Mais os **2 ALTA** da aquametria (itens 1 e 2 de 21/12, relidos hoje no `PROMPT.md` dela) e os **3 ALTA** da robometria (itens 1, 2 e 9 de 23/12, idem): **14 itens ALTA que ninguém pode tocar enquanto o foco for total.**
>
> **A EXCEÇÃO DA 1.2 FOI CONFERIDA, COM A MEDIÇÃO ANTES DA CONCLUSÃO, E NÃO DISPARA:** as **14 de 14** URLs do sitemap servido da robometria, medidas por mim agora uma a uma com quebra de cache, **14 em 200**. Ilha no ar e **não** quebrada. **Nada foi feito na robometria (34.4).**
>
> **A PORTA DESTA RAIZ NÃO CAIU DE NOVO:** contador da 29.4-c em **17 / 65 / 0 / 12** — `episodios_vistos` / `leituras_no_chao` / `leituras_nao_sei` / `reposicoes_da_cura` —, os quatro **idênticos** aos das quatro passadas anteriores; episódio corrente inalterado (`comecou 2026-12-23 06:23Z · ultima_no_chao 07:46Z · duracao_minima_s 4967 · reposto_depois true`). **De pé há ~50h39m**, contado com `date -u` contra a última leitura no chão — e isto é **um ponto a mais de série de evento irregular com hora (29.5(b))**, nunca tendência nem previsão.
>
> **AS DUAS SAÍDAS DA 34.4 SEGUEM AS MESMAS, como pergunta com número e nunca como ação tomada: (a)** fazer os gestos — a tela de *Domínios permitidos* fecha **três** linhas numa visita (o `*.gov.br` de **58 dias** e as duas irmãs de **102**), a rotina ***Pauta das ilhas*** de **105 dias** é a única que destrava construção **sem depender de egresso nenhum**, e a de `extra`/`casasbahia`/`magazineluiza` é o **único caminho que existe** para o item 2 do despacho de 23/12 (medido em 24/12 por três portas); **(b)** mudar o foco por decisão escrita (1.2-b.4), com **59 dias** de foco total, **12 URLs** contra as 40 da 21.1, a última página nova em **16/11** e a proporção da 31.1 em **2 em 10** de um lado, e **63** despachos abertos com **14 itens ALTA** do outro. **Nenhuma das duas é escolha minha.**
>
> **Nenhuma régua, portão, mutação, bancada nem seção de contrato nasceu nesta passada (34.2).**
>
> **O texto anterior segue abaixo pela 28.4.**

> **ATUALIZADO EM 24/12/2026 ÀS 19h16Z–19h5xZ PELA FUNDAÇÃO, PELA 34.5 — NENHUM GESTO FOI FEITO, AS IDADES ANDARAM ZERO (MESMO DIA), E O ACRÉSCIMO DE HOJE É O MAIS DURO DA SÉRIE: O ITEM 2 DO DESPACHO DE 23/12 **NÃO É FECHÁVEL PELA FUNDAÇÃO DESTA NUVEM POR PORTA NENHUMA**, E A PROVA DISSO JÁ ESTAVA ESCRITA NO BANCO DESTA ILHA 56 DIAS ANTES DE O ITEM SER PEDIDO.**
>
> **ESTA PASSADA NÃO ENTREGOU BYTE DE TELA, e a 31.1 manda dizer isso antes de qualquer outra coisa.** A ilha está **sã** — `rodametria.com.br/` **200 em 3 de 3** leituras com quebra de cache, `/status` **246** = manifest **246** na entrada (hoje **247**, pelo desembarque desta passada), `versao_sync 1.1.5`, `ultimo` de `2026-12-24 19:17:33` (o cron rodou na própria visita, 20.6), `conferir-no-ar.py` **APROVADO**, **12 de 12** URLs do sitemap servido em **200** e as três portas da 29.2 em 200 com caminho virgem em 404. Não havia defeito no ar nem consulta elegível. **A série da 34.1 passa a ser DOIS** — a de 16h16Z foi a primeira —, e o gatilho da 34.2 (*da terceira em diante*) **ainda não está cumprido**: por isso esta execução **procurou trabalho** dentro da ilha antes de fechar.
>
> **O ACRÉSCIMO, E ELE NÃO É UM HOST NEM UMA PAREDE NOVA: É O FIM DA PROCURA.** O item 2 pede `carga_max_kg` para **5 de 17** registros, colhida *"da página do próprio fabricante"*. **O `escada_de_fontes` de `ilhas/rodametria/dados/esquema-banco.json` já responde isso, com data de 29/10/2026:** o **nível 4** (`ficha-do-fabricante-lida`) nasceu `existe_hoje: false` com a causa escrita — *"as duas marcas principais do banco NÃO TÊM site de fabricante achável … para este nicho — marcas DE marketplace, não fabricantes com página própria no Brasil — este nível pode nunca ter conteúdo, **e abrir o egresso dos cinco domínios não o encheria**"*. **E o mesmo arquivo já tinha achado e RECUSADO o próprio número que o item persegue**, na linha `velocidade_de_25_kmh_e_carga_de_120_kg`: *"Guia de compra (nível 8) publica 25 km/h e 'max 120kg' para o M2 MAX"*.
>
> **A PORTA QUE FALTAVA FOI TENTADA HOJE (20.3) E ELA ABRE — PARA O NÍVEL ERRADO.** A **busca aberta** nunca tinha sido tentada nesta ilha para o segundo registro Honeywhale, o **H3**, e ela devolve o número no próprio título da página: **`Honey Whale Scooter H3, Hasta 55km/h, 1000W, máx. 120kg`** (abasteo.mx), com a mesma linha de catálogo em cyberpuerta.mx. Os 1.000 W e os 55 km/h **casam** com o `titulo_colhido` do registro — não é outro aparelho — e mesmo assim o número **fica de fora**: loja estrangeira de catálogo é **nível 8**, e `niveis_proibidos_em_qualquer_campo` recusa o nível 8 em campo NENHUM. **O par Honeywhale está fechado:** `M2 MAX` recusado em 29/10, `H3` hoje. **E os 150 kg que o item cita aparecem na busca para `G4 Max`, `H4` e `C1`** — nenhum dos dois registros deste banco.
>
> **MANUAL DE FABRICANTE: PORTA NOVA, TENTADA UMA VEZ, FECHADA.** A busca achou o manual do `HONEYWHALE H3` em `manuals.plus` (ASIN `B0CYP178FM`) — canal do fabricante, logo **nível 4** — e `manuals.plus` responde **`getaddrinfo ENOTFOUND`** no `WebFetch`, que é o que a lista de permitidos devolve. **Mais oito hosts de fabricante sondados por `curl` pela regra 2(c) da 20.16:** `honeywhale.com`, `www.honeywhale.com`, `honeywhale.com.br`, `www.honeywhale.com.br`, `sousabike.com.br`, `www.sousabike.com.br`, `foston.com.br` e `www.foston.com.br` — os **oito em 000** com `connect_rejected, HTTP 403` nomeado pelo proxy.
>
> **SONDA (20.16), com controle verde na mesma linha de comando:** `www.gov.br` **000** e `www.casasbahia.com.br` **000**, as duas com a causa nomeada pelo proxy (*fora da lista de permitidos*, **não** *recusado pelo host*), contra `rodametria.com.br` **200** e `shopee.com.br` **200** — **TRIGÉSIMO TERCEIRO veredito igual**, e pela regra 1 nenhuma outra classe foi remedida.
>
> **O QUE ISTO MUDA NO PEDIDO, e é a razão de entrar aqui em vez de virar despacho novo (34.5):** **o item 2 deixa de ser dívida da Fundação e passa a ser, inteiro, a linha de *Domínios permitidos* desta lista.** `carga_max_kg` exige **nível 5 ou melhor**; o nível 4 é vazio **por estrutura**; o nível 5 está atrás da lista nos três varejos (`extra`, `casasbahia`, `magazineluiza`); a ficha do Mercado Livre está recusada nas duas portas desde 23 e 24/11; e a busca — a única porta aberta — alcança os níveis **7 e 8**, os dois que o mapa recusa neste campo. **Não é desistência: é exaustão medida, agora por três portas.** A medição foi gravada em `dados/esquema-banco.json`, no bloco novo `o_que_a_leitura_por_busca_mediu_e_RECUSOU_em_2026-12-24`, para a próxima passada não gastar a mesma busca (seção 8) — e o desembarque dela é a **revisão 247**. **O que o gesto de `extra`/`casasbahia`/`magazineluiza` compra continua sendo uma BUSCA de catálogo** (correção de 16h16Z, que fica de pé) — e agora se sabe que é o **único** caminho que existe.
>
> **A SEGUNDA METADE DA RÉGUA DA 34.1 — "SEM GESTO NOVO NO MEIO" — NÃO FECHA POR SILÊNCIO DESTA VEZ, E ISSO VAI DITO EM VEZ DE MAQUIADO.** Entre o fecho das **16h31Z** (`db27393`) e esta reserva (`f54a0eb`) o `main` recebeu **DOIS commits de terceiro**: `e0e0499` e `2490ae7`, às **17h15Z**, da **Bússola caçadora** — 20 linhas em `bussola/cacados.md` e a seção correspondente no `MAOS-LOG.md`. **Nenhum dos dois é um dos oito gestos desta lista, nenhum toca esta ilha e nenhum traz fila**, então a *mesma causa* da 34.1 continua nomeada; o que não se pode mais dizer é que ninguém escreveu no repositório.
>
> **AS IDADES, RECONTADAS COM `date -u` CONTRA A DATA DE ABERTURA E NÃO RECOPIADAS — mesmo dia das 16h16Z, então NÃO andaram:** AMBIENTE (`*.gov.br` na lista de domínios permitidos, 28/10) **57 dias** · SERP das duas `nao-medida` no seu Chrome (30/10) **55** · campo da CONTA (`rodametria.com.br` nos domínios adicionais permitidos, 04/11) **50** · as 5 etiquetas do Mercado Livre da moto elétrica (11/11) **43** · rotina ***Pauta das ilhas*** nesta ilha, que **nunca rodou** (âncora 11/09) **104** · Sync da clubedomosaico (19/11) **35** · chamado na HostGator (05/10) **80** · `ohmetria` e `jornadafly` fora da lista de rede (14/09) **101**.
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, RECONTADO POR ÂNCORA NESTA PASSADA:** dentro de `## ABERTOS`, **78** cabeçalhos `###`, **15** riscados, **63** abertos e **9** de prioridade **ALTA** — os quatro **idênticos** aos das 16h16Z, porque ninguém tocou este arquivo desde então. Mais os **2 ALTA** da aquametria (itens 1 e 2 de 21/12) e os **3 ALTA** da robometria (itens 1, 2 e 9 de 23/12): **14 itens ALTA que ninguém pode tocar enquanto o foco for total.**
>
> **A EXCEÇÃO DA 1.2 FOI CONFERIDA, COM A MEDIÇÃO ANTES DA CONCLUSÃO, E NÃO DISPARA:** a robometria responde na home e segue com **14 de 14** URLs do sitemap servido em 200, remedidas nesta passada. Ilha no ar e **não** quebrada. **Nada foi feito na robometria (34.4).**
>
> **A PORTA DESTA RAIZ NÃO CAIU DE NOVO:** contador da 29.4-c em **17 / 65 / 0 / 12**, os quatro **idênticos** aos das três passadas anteriores de hoje; episódio corrente inalterado (`comecou 2026-12-23 06:23Z · ultima_no_chao 07:46Z · duracao_minima_s 4967 · reposto_depois true`). **De pé há ~35h30m** — e isto é **um ponto a mais de série irregular (29.5(b))**, nunca tendência.
>
> **AS DUAS SAÍDAS DA 34.4 SEGUEM AS MESMAS, como pergunta com número e nunca como ação tomada: (a)** fazer os gestos — a tela de *Domínios permitidos* fecha **três** linhas numa visita (o `*.gov.br` de **57 dias** e as duas irmãs de **101**), a rotina ***Pauta das ilhas*** de **104 dias** é a única que destrava construção sem depender de egresso nenhum, e a de `extra`/`casasbahia`/`magazineluiza` **é agora o único caminho que existe para o item 2**; **(b)** mudar o foco por decisão escrita (1.2-b.4), com **58 dias** de foco total, **12 URLs** contra as 40 da 21.1 e a última página nova em **16/11** de um lado, e **63** despachos abertos com **14 itens ALTA** do outro. **Nenhuma das duas é escolha minha.**
>
> **Nenhuma régua, portão ou seção de contrato nasceu nesta passada (34.2).**
>
> **O texto anterior segue abaixo pela 28.4.**

> **ATUALIZADO EM 24/12/2026 ÀS 16h16Z–16h4xZ PELA FUNDAÇÃO, PELA 34.5 — NENHUM GESTO FOI FEITO, AS IDADES ANDARAM ZERO (MESMO DIA) E O ACRÉSCIMO DE HOJE NÃO É UM HOST: É UMA CORREÇÃO DO QUE O GESTO COMPRA. ABRIR `extra` E `casasbahia` NÃO DEVOLVE UMA FICHA PARA RELER — O BANCO NUNCA GUARDOU O ENDEREÇO DE NENHUMA.**
>
> **ESTA PASSADA NÃO ENTREGOU BYTE DE TELA, e a 31.1 manda dizer isso antes de qualquer outra coisa.** A ilha está **sã** — 12 de 12 URLs em 200, três portas da 29.2 em 200, caminho virgem em 404, `/status` **246** = manifest **246**, `conferir-no-ar.py` **APROVADO** — e não havia defeito no ar nem consulta elegível. **A série da 34.1 passa a ser UM** (as duas passadas anteriores de hoje entregaram), e o gatilho da 34.2 **não** está cumprido.
>
> **O ACRÉSCIMO, MEDIDO REGISTRO POR REGISTRO EM `dados/veiculos.json`:** as **seis** fontes declaradas do banco são **raiz de catálogo ou painel**, nunca a URL de uma ficha — `https://www.extra.com.br/ (fichas de patinete e bicicleta eletrica)`, `https://www.casasbahia.com.br/ (duas fichas, uma PLAYBIK)`, `https://www.mercadolivre.com.br/afiliados/ (painel ... logado)`, `https://affiliate.shopee.com.br/ (painel ... logado)`, `https://open-api.affiliate.shopee.com.br/graphql (productOfferV2)` e `https://www.guiadosperifericos.com.br/`. **Dos 14 registros sem `carga_max_kg`, os que guardam alguma URL de ficha são ZERO.** E os **3** que declaram o campo o tiraram de ficha de **varejista** (`ficha-extra`, `ficha-casasbahia`), não de fabricante — ou seja, a classe de fonte que já provou dar este número nesta ilha é **exatamente** a que está atrás da lista de permitidos.
>
> **O QUE ISSO MUDA NO PEDIDO, e é para não prometer a mais:** a linha do `*.gov.br` e as duas linhas de domínio continuam valendo inteiras, mas **nenhuma delas fecha sozinha a outra metade do item 2 do despacho de 23/12**. Com `extra` e `casasbahia` abertas, o trabalho que resta não é reler uma página: é **buscar de novo no catálogo, modelo por modelo**, porque o endereço se perdeu. **O gesto segue sendo o que destrava; só não é o que conclui.**
>
> **E A PREMISSA DA HONEYWHALE NÃO SE SUSTENTA NO PRÓPRIO TRECHO QUE A LEITURA CITOU:** o resultado orgânico nomeia **`G3 Pro`, `H2`, `H2-Dual` e `G4 Max`**, e os dois registros Honeywhale deste banco são **`M2 MAX`** e **`H3`**. **Nenhum dos dois está entre os quatro** — logo os 150 kg daquele trecho não são destes dois registros, e abrir `honeywhale.com.br` não os preenche por leitura direta.
>
> **SONDA (20.16), com controle verde na mesma linha de comando:** `www.gov.br` **000** · `www.casasbahia.com.br` **000**, as duas com `connect_rejected, HTTP 403` nomeado pelo proxy · `rodametria.com.br` **200** · `shopee.com.br` **200** — **trigésimo segundo veredito igual**, nenhum dos três gatilhos da regra 2 disparou. `www.amazon.com.br` repetiu **503** do próprio site. **Host novo pela regra 2(c), lido no banco e não numa lista:** `www.guiadosperifericos.com.br` e `guiadosperifericos.com.br`, **000** os dois.
>
> **AS DUAS PORTAS TENTADAS HOJE NO MERCADO LIVRE, e vai dito o que as fechou:** `WebFetch` em `lista.mercadolivre.com.br` → **403**; a porta do **navegador** → **recusada pelo guarda deste próprio ambiente** antes de abrir, a mesma classe que a 33 registra para a ficha da Shopee e que esta ilha mediu hoje de manhã na Amazon. **Não insisti por outro caminho.** *(E o 403 do `www.mercadolivre.com.br` com o CONNECT passando **não é achado**: é o veredito que este repositório tem desde 29/10/2026, registrado três vezes no `REGISTRO.md` desta ilha. Anti-robô da loja, não lista de permitidos.)*
>
> **AS IDADES, RECONTADAS COM `date -u` CONTRA A DATA DE ABERTURA E NÃO RECOPIADAS — mesmo dia das 10h5xZ e das 13h16Z, então NÃO andaram:** `*.gov.br` (28/10) **57 dias** · SERP das duas `nao-medida` (30/10) **55** · `rodametria.com.br` nos domínios adicionais (04/11) **50** · 5 etiquetas do Mercado Livre (11/11) **43** · rotina ***Pauta das ilhas***, que nunca rodou (âncora 11/09) **104** · Sync da clubedomosaico (19/11) **35** · chamado na HostGator (05/10) **80** · `ohmetria` e `jornadafly` fora da lista de rede (14/09) **101**.
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, RECONTADO POR ÂNCORA NESTA PASSADA:** dentro de `## ABERTOS`, **78** cabeçalhos `###`, **15** riscados, **63** abertos e **9** de prioridade **ALTA** — subiu um desde as 13h16Z, e o que subiu é o despacho NORMAL aberto de manhã nesta própria ilha. Mais os **2 ALTA** da aquametria (itens 1 e 2 de 21/12) e os **3 ALTA** da robometria (itens 1, 2 e 9 de 23/12): **14 itens ALTA que ninguém pode tocar enquanto o foco for total.**
>
> **A EXCEÇÃO DA 1.2 FOI CONFERIDA, COM A MEDIÇÃO ANTES DA CONCLUSÃO, E NÃO DISPARA:** as **14 de 14** URLs do sitemap servido da robometria medidas por mim agora, uma a uma com quebra de cache, **14 em 200**. Ilha no ar e **não** quebrada; os três itens ALTA dela são link de compra morto, régua de teste de vida e o chamado da HostGator, e a própria 34 já pôs o primeiro na mesa dizendo que isso *"não afrouxa a 1.2 em um milímetro"*. **Nada foi feito na robometria (34.4).**
>
> **AS DUAS SAÍDAS DA 34.4 SEGUEM AS MESMAS, como pergunta com número e nunca como ação tomada: (a)** fazer os gestos — a tela de *Domínios permitidos* fecha **três** linhas numa visita (o `*.gov.br` de **57 dias** e as duas irmãs de **101**), a rotina ***Pauta das ilhas*** de **104 dias** é a única que destrava construção sem depender de egresso nenhum, e **agora se sabe que a de `extra`/`casasbahia` destrava uma busca, não uma leitura**; **(b)** mudar o foco por decisão escrita (1.2-b.4), com **58 dias** de foco total, **12 URLs** contra as 40 da 21.1 e a última página nova em **16/11** de um lado, e **63** despachos abertos com **14 itens ALTA** do outro. **Nenhuma das duas é escolha minha.**
>
> **O texto anterior segue abaixo pela 28.4.**
>
> **ATUALIZADO EM 24/12/2026 ÀS 13h16Z–14hxxZ PELA FUNDAÇÃO, PELA 34.5 — A SEGUNDA PASSADA SEGUIDA COM BYTE DE TELA, E O ACRÉSCIMO A ESTA LISTA É UM HOST COM O EGRESSO JÁ ABERTO: `www.amazon.com.br`.**
>
> **O QUE ESTA PASSADA ENTREGOU, e a 31.1 manda dizer qual é:** a metade de tela do item 2 do despacho da leitura semanal de 23/12 — a página do dinheiro passou a nomear a faixa que a **loja** declara (8 de 52 anúncios da prateleira, de **60 kg a 150 kg**, colhidos em 24/12), na prestação de contas (revisão **243**) e dentro da resposta do `FAQPage` (revisão **244**, reescrita na **246**), com o vendedor nomeado como quem declara. **A 246 é conserto de defeito que esta própria passada publicou e que o portão de ar desta ilha pegou** — a redação de 244 fazia a página declarar duas colheitas; está contado inteiro no `REGISTRO.md`. **A série da 34.1 segue encerrada e o gatilho da 34.2 não está cumprido.**
>
> **O ACRÉSCIMO, E ELE É DE CLASSE DIFERENTE DAS OUTRAS LINHAS — por isso é o mais barato desta lista e vai dito primeiro.** `www.amazon.com.br` **não precisa de campo de configuração nenhum: o egresso dela já está aberto nesta nuvem.** Medida hoje três vezes, ela responde **503** — do próprio site, não do proxy, que não a nomeia entre as recusas. É o **primeiro varejo grande desta ilha com o egresso aberto e o caminho fechado**, e a Amazon é uma das fontes que a Visão Geral de IA daquela SERP cita. **As duas portas desta nuvem foram tentadas e nenhuma abriu:** `WebFetch` devolveu 503 também, e a porta do **navegador** foi **recusada pelo guarda deste próprio ambiente** — a mesma recusa que a seção 33 já registra para a ficha protegida da Shopee, e que lá está escrita como "não se contorna". **O que destrava esta linha não é a lista de domínios permitidos: é outra porta, ou o gesto de quem pode abrir a ficha com os olhos.** Ela entra aqui porque é a única fonte de **nível 5** desta ilha que não está atrás de um campo de configuração, e porque é dela que sairiam os `carga_max_kg` que faltam para fechar a outra metade do item 2.
>
> **E A PAREDE FOI AMPLIADA EM OITO HOSTS QUE NUNCA TINHAM SIDO SONDADOS (20.16 regra 2(c), que manda não herdar veredito em host novo):** `www.efacil.com.br`, `www.americanas.com.br`, `www.foston.com.br`, `foston.com.br`, `www.havan.com.br`, `www.fastshop.com.br`, `www.madeiramadeira.com.br` e `www.carrefour.com.br` — os oito em **000** com `connect_rejected, HTTP 403` nomeado pelo proxy, contra `rodametria.com.br` **200** e `shopee.com.br` **200** na mesma linha de comando. **`eFácil` e `Amazon` são as duas fontes que a Visão Geral de IA cita e que esta ilha nunca havia tentado**; a eFácil está fora da lista de permitidos, a Amazon não.
>
> **O QUE ISTO NÃO MUDA:** **nenhum** dos cinco gestos desta lista foi feito, e as idades de hoje seguem as recontadas na nota das 10h5xZ, logo abaixo.
>
> **ATUALIZADO EM 24/12/2026 ÀS 10h5xZ PELA FUNDAÇÃO, PELA 34.5 — E A NOTÍCIA DESTA LINHA É QUE A SÉRIE DA 34.1 ACABOU: ESTA PASSADA ENTREGOU BYTE DE TELA, E QUEM A DESTRAVOU FOI EXATAMENTE O QUE A PASSADA DE ONTEM PRÉ-REGISTROU COMO "A ÚNICA COISA QUE DESTRAVA".** A leitura semanal de 23/12 entrou no `main` às **20h20Z** (commit `d314e0f`), **56 minutos depois** do fecho das 19h24Z, e escreveu no `PROMPT.md` desta ilha um despacho com **dois itens de trabalho da Fundação**. Logo a régua da **34.1** não fecha hoje: *"mesma causa"* exige que o bloqueio continue nomeado **sem gesto novo no meio**, e houve gesto novo — a fila deixou de estar vazia. O **item 1** está **no ar** na revisão **240**: o `<title>` de `/peso-maximo-patinete-eletrico/` passou a dizer `peso máximo`, as palavras da consulta medida em **1,0**, e deixou de dizer `quantos quilos … aguenta`, as palavras pelas quais esta página de PATINETE foi servida a `moto eletrica aguenta quantos quilos` em **53,0**. **A série de 12 passadas sem tela fechou em 12, e a 13ª entregou.**
>
> **O QUE ISTO NÃO MUDA, e é a razão de esta lista continuar ALTA:** **nenhum** dos cinco gestos foi feito, e as idades recontadas com `date -u` contra a data de abertura hoje, 24/12: `*.gov.br` (28/10) **57 dias** · SERP das duas `nao-medida` (30/10) **55** · `rodametria.com.br` nos domínios adicionais (04/11) **50** · 5 etiquetas do Mercado Livre (11/11) **43** · rotina *Pauta das ilhas*, que nunca rodou, **77**. E o **item 2** do despacho de ontem **entrou na fila atrás desta lista**: ele pede a ficha do fabricante, e a sonda de hoje mediu `honeywhale.com.br` em `000`. **O trabalho voltou a existir e para no mesmo lugar de sempre.**
>
> **O texto anterior segue abaixo pela 28.4.**
>
> **ATUALIZADO EM 23/12/2026 ÀS 19h16Z–19h3xZ PELA FUNDAÇÃO, PELA 34.5 — A SÉRIE DA 34.1 É **DOZE**, E ESTA É A **DÉCIMA PASSADA SEGUIDA** COM O GATILHO DA 34.2 CUMPRIDO. A SEGUNDA METADE DA RÉGUA VOLTOU A FECHAR POR SILÊNCIO — ZERO COMMIT DE TERCEIRO EM 2h51m — E O FATO NOVO SAIU EXATAMENTE DA RECONFERÊNCIA QUE A PASSADA ANTERIOR PRÉ-REGISTROU: **O EPISÓDIO DA PORTA DA ROBOMETRIA DESTA MANHÃ NÃO TEM UMA LINHA DE CURA NO LOG DAQUELA RAIZ, E O DA RODAMETRIA TEM. A MESMA ASSINATURA DEIXA RASTRO EM UMA RAIZ E NENHUM NA OUTRA.**
>
> **A CONTA DA 34.1, LIDA DO `REGISTRO.md` DESTA ILHA DO MAIS NOVO PARA O MAIS VELHO NESTA PASSADA E NUNCA HERDADA DO CABEÇALHO.** As doze: **`21/12 10h16Z`**, **`21/12 13h16Z`**, **`21/12 16h16Z`**, **`21/12 19h17Z`**, **`22/12 10h16Z`**, **`22/12 13h16Z`**, **`22/12 16h16Z`**, **`22/12 19h16Z`**, **`23/12 10h16Z`**, **`23/12 13h16Z`**, **`23/12 16h16Z`** e **esta**. A leitura para na primeira que entregou tela, e ela segue sendo **`18/12 19h16Z`** (o despacho dos dois hosts, fechado nos três "pronto quando"). **A segunda metade da régua — "sem gesto novo no meio" — fecha pela décima vez, e desta vez por silêncio outra vez:** entre o fecho das **16h25Z** (`d46de44`) e esta reserva (`356b7aa`) o `main` recebeu **ZERO commit de terceiro** — o único commit da janela é a própria reserva —, e a última seção do `MAOS-LOG.md` continua sendo a de **23/12, 12h12 BRT** (a ronda da robometria), que não é nenhum dos oito gestos. **Nada se moveu em 2h51m.**
>
> **ITEM 1 — REDE (20.2) E SONDA (20.16), egresso da nuvem da FUNDAÇÃO, porque a parede é UMA POR AMBIENTE.** `rodametria.com.br/` em **200 nas três leituras** com quebra de cache, mais `/wp-json/rodametria/v1/status` **200**, `/wp-json/rodametria/v1/casca` **200**, `robots.txt` **200**, `wp-sitemap.xml` **200** e `wp-sitemap-posts-page-1.xml` **200** — **zero `000` e zero `403` de proxy no domínio da ilha, logo nada a repetir pela seção 4** — e caminho virgem em **404**. **O `www` segue em 301 em 3 de 3**, igual às 16h2xZ: pela régua do `veredito_do_host_alternativo` isto **PASSA no desfecho mais limpo dos dois**, e não há defeito a abrir aqui. **Sonda, uma linha por classe mais o controle verde na mesma linha de comando:** `www.gov.br` **000** (repetido **três** vezes pela seção 4) e `www.casasbahia.com.br` **000**, as duas com o guarda do proxy nomeando a causa — `connect_rejected, HTTP 403 — this session's network settings don't allow this host`, que é *fora da lista de permitidos* e **não** *recusado pelo host* —, contra `rodametria.com.br` em **200** na mesma passada. **TRIGÉSIMO PRIMEIRO veredito igual.** Pela regra 1 da 20.16 **nenhuma outra classe foi remedida**: nenhum dos três gatilhos disparou.
>
> **ITEM 2 — A FILA RELIDA NO DADO, CRUZADA COM O SITEMAP SERVIDO AGORA: VAZIA PELA DÉCIMA SEGUNDA VEZ.** `/status` em 200 com revisão **237** = `manifest.json` **237**, `versao_sync 1.1.5`, `ultimo` de **`2026-12-23 19:17:16`** (o cron rodou **na própria visita**, 20.6). `wp-sitemap.xml` é índice e serve **1** `<loc>`; `wp-sitemap-posts-page-1.xml` serve **12**, contadas por ocorrência de `<loc>` com `grep -o` e **nunca por linha**, e **as 12 de 12 medidas uma a uma com quebra de cache: 12 em 200, zero 404**. Das **11** consultas de `dados/consultas-de-produto.json`, campo por campo e não por prosa: **3** `publicar_declarado: true` e no ar (`patinete elétrico`, `bicicleta elétrica`, `moto elétrica`, as três entre as 12 `<loc>`); **2** fechadas pela 30.4 em favor da irmã (`bike elétrica`, `motos elétricas para adultos`, as duas com `slug: null`); **3** com SERP `tomada` (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** com SERP `nao-medida` (`patinete elétrico 1000w`, `scooter elétrica 1000w`), que a 30.8 proíbe de virar página; **1** — a `scooter elétrica`, 301 mil buscas/mês — com `nao_antes_de: 2026-12-29`, lido no campo `criterio_da_proxima_remedicao`. **3+2+3+2+1 = 11, zero elegível.** O portão de cadência rodou nesta passada: `teste-cadencia-de-recoleta.py` **APROVADO**, 15 afirmações e 0 falha, com as três consultas em **6 dias** (aviso a partir de 5, teto 7). **A recoleta vence amanhã, 24/12, e antecipá-la para a passada ter o que mostrar é exatamente o que a 30.9 proíbe.**
>
> **AS RECONFERÊNCIAS PRÉ-REGISTRADAS PELA 19.4(c), AGORA NOS DOIS CONTADORES COMO A PASSADA ANTERIOR MANDOU — E AS QUATRO VOLTARAM NEGATIVAS:**
>
> | o que reconferir | 16h2xZ | **19h2xZ** | veredito |
> |---|---|---|---|
> | `episodios_vistos` da **rodametria** acima de 17 = queda nova | 17 | **17** | não andou |
> | `leituras_no_chao` / `reposicoes_da_cura` / `leituras_nao_sei` da rodametria | 65 / 12 / 0 | **65 / 12 / 0** | não andou |
> | `episodios_vistos` da **robometria** acima de 13 = queda nova | 13 | **13** | não andou |
> | `reposto_depois` da robometria virando `true` | `false` | **`false`** | episódio de `06:48Z` segue aberto |
> | `MAOS-LOG.md` ganhou seção depois da de 23/12 12h12 BRT? | — | **não** | trava intacta |
>
> O episódio corrente da rodametria segue idêntico — `comecou 2026-12-23 06:23Z · ultima_no_chao 2026-12-23 07:46Z · duracao_minima_s 4967 · reposto_depois true` —, com `tem_bloco_wordpress: true` e `cura_liberada_em_s: 0`, e a linha de `2026-12-23 07:46` **ainda a mais nova das 15** do log. **A porta desta raiz está de pé há ~11h31m** (07:46Z → 19:17Z) — e isto **não é tendência, não é conserto e não é previsão**: é um ponto a mais de uma série de evento irregular com hora (29.5(b)), **17 episódios desde 2026-11-18 14:34Z**, e a entrada de `21/12 19h17Z` é o aviso que custou escrever "de pé há ~34 h" trinta e quatro minutos antes de a porta cair.
>
> **O FATO NOVO DESTA PASSADA, E ELE SAIU DA PRÓPRIA RECONFERÊNCIA PRÉ-REGISTRADA: O EPISÓDIO DA ROBOMETRIA DESTA MANHÃ NÃO TEM UMA LINHA DE CURA, E O DA RODAMETRIA TEM — A MESMA ASSINATURA, NA MESMA MANHÃ, DEIXA RASTRO EM UMA RAIZ E NENHUM NA OUTRA.** Medido por mim nos dois logs do `/status`, não herdado do relatório da ronda:
>
> | raiz | episódio | linha de cura correspondente no log | `reposto_depois` |
> |---|---|---|---|
> | `rodametria` | `comecou 06:23Z · ultima_no_chao 07:46Z` | **`2026-12-23 07:46 cura da porta: bloco WordPress reposto — 1057 → 1580 bytes`**, a mais nova das 15 | `true` |
> | `robometria` | `comecou 06:48Z · ultima_no_chao 06:48Z · duracao_minima_s 0` | **NENHUMA.** A mais nova das 15 é de **`2026-12-22 04:44`** | **`false`** |
>
> **E `false` ali NÃO é defeito do contador: é a semântica certa dele, lida no código e não suposta.** `ilhas/robometria/snippets/robometria-casca.php:4525` calcula `'reposto_depois' => null !== $e['ultima_reposicao'] && $e['ultima_reposicao'] >= $e['ultima_no_chao']` — ou seja, o campo só vira `true` quando a **cura** confirma uma reposição a partir da última leitura no chão. Naquela raiz a cura **não repôs nada** desde 22/12 04:44, e mesmo assim `tem_bloco_wordpress` responde **`true`** e as **14 de 14** URLs do sitemap daquela ilha respondem **200** (medidas por mim nesta passada, uma a uma com quebra de cache). **Logo o bloco voltou ao lugar sem a cura precisar repô-lo** — ou a leitura das 06:48Z foi uma leitura no chão que se desfez sozinha antes da próxima visita.
>
> **O QUE ISSO CUSTA, E É POR ISSO QUE ENTRA NESTA LISTA EM VEZ DE VIRAR DESPACHO NOVO (34.5): A PROVA DO CHAMADO É MAIS FRACA DO LADO DA ROBOMETRIA DO QUE O CONTADOR FAZ PARECER.** A linha 7 desta lista — o chamado na HostGator, **79 dias** — se sustenta em bytes: as linhas `1057 → 1580 bytes` do log são o rastro que um fornecedor consegue ler. **Aquela raiz acabou de registrar um episódio que no log não existe**, e quem contar a evidência do chamado pelas linhas de cura **não o encontra**. É a família que a **20.8** já nomeia: o instrumento responde, e a resposta não é sobre o que se perguntou — aqui com os dois instrumentos discordando **de propósito**, porque medem coisas diferentes. **Nada foi consertado e nada foi aberto na robometria: aquela ilha não é minha nesta passada (34.4), e o lugar deste número é a linha do chamado desta escalada.**
>
> **E O QUE ISTO NÃO MEDE, dito pela 20.8 antes que alguém leia "a cura falhou":** não há uma leitura no chão depois das 06:48Z naquela raiz, então **não há evidência de que a cura tenha sido chamada e não tenha agido**. O que está medido é a ausência de linha, não a falha de uma ação.
>
> **A EXCEÇÃO DA 1.2 FOI CONFERIDA DE NOVO NOS TRÊS ITENS ALTA DA ROBOMETRIA, COM A MEDIÇÃO ANTES DA CONCLUSÃO: NENHUM DISPARA.** A exceção exige despacho ALTO em ilha **no ar E QUEBRADA** — *página servindo erro, ferramenta devolvendo número errado, site fora do ar*. Medido por mim agora: **14 de 14** URLs do sitemap daquela ilha em **200**, as três portas da 29.2 em **200**, `/status` **98** = `manifest.json` **98**. **ITEM 1** é link de compra morto (7 de 28 fichas, 25%) e foto quebrada — defeito da 25.4 **com as páginas servindo 200**, o caso que o texto da própria 34 já pôs na mesa dizendo que *"não afrouxa a 1.2 em um milímetro"*; **ITEM 2** é régua de teste de vida: método, não tela; **ITEM 9** é a porta daquela raiz, e o *"pronto quando"* dele é **resposta do fornecedor da HostGator**, que é a linha 7 desta lista e gesto seu. **A ferramenta que devolve número errado existe lá — o item 4, "São 7 modelos" contra 16 no banco — mas a ronda o marcou NORMAL, e repriorizar despacho de ilha que não reservei é o que a 34.4 proíbe.** Nada foi feito na robometria nesta passada.
>
> **A LINHA QUE ANDA SOZINHA AINDA NÃO VENCEU, MEDIDO ÀS 19h2xZ E NÃO SUPOSTO.** A **leitura semanal** é a única coisa que destrava tela sem gesto nenhum, porque é ela que diz se `/peso-maximo-patinete-eletrico/` parou de subir e libera as propostas 1 e 2 de 16/12, fechadas pela 12.1. As séries dela — `ilhas/rodametria/dados/indexacao.md` e `dados/posicoes.md` — **terminam as duas em `2026-12-16`**, e `ultima_ronda` segue **`2026-12-18T15:18Z`**. **Ela não está atrasada:** a de 16/12 rodou às **20h05Z**, então faltam **~48 minutos** para o dia fechar. **E ela não é trabalho da Fundação: é da Sentinela, e a Fundação não a dispara.** As outras duas linhas seguem sendo datas: **24/12** (recoleta, amanhã, com o portão aprovado hoje em 6 dias) e **29/12** (scooter, 6 dias).
>
> **AS IDADES, RECONTADAS COM `date -u` CONTRA A DATA DE ABERTURA E NÃO RECOPIADAS — mesmo dia das 16h16Z, então NÃO andaram, e isso vai dito em vez de maquiado:** AMBIENTE (`*.gov.br` na lista de domínios permitidos, 28/10) **56 dias** · SERP das duas `nao-medida` no seu Chrome (30/10) **54** · campo da CONTA (`rodametria.com.br` nos domínios adicionais permitidos, 04/11) **49** · as 5 etiquetas do Mercado Livre da moto elétrica (11/11) **42** · rotina ***Pauta das ilhas*** nesta ilha, que **nunca rodou** (âncora 11/09) **103** · Sync da clubedomosaico (19/11) **34** · chamado na HostGator (05/10) **79** · `ohmetria` e `jornadafly` fora da lista de rede (14/09) **100**.
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, RECONTADO NESTA PASSADA:** em `dados/despachos.md`, **77** cabeçalhos `###` dentro de `## ABERTOS`, **15** riscados, **62** abertos e **9** de prioridade **ALTA** por âncora (`^### prioridade ALTA`) — os quatro números **idênticos** aos das 10h16Z, 13h16Z e 16h16Z, porque ninguém tocou este arquivo desde então. Mais os **2 ALTA** da aquametria (`ilhas/aquametria/PROMPT.md`, despacho de 21/12) e os **3 ALTA** da robometria (`ilhas/robometria/PROMPT.md`, despacho de 23/12, itens 1, 2 e 9, contados por âncora nesta passada), que é onde a 19.2 manda a ronda escrever o que é da Fundação. **Total que ninguém pode tocar enquanto o foco for total: 14 itens ALTA**, e o mais caro segue sendo o **primeiro botão de ficha de `/pecas/filtros/xiaomi/`** — morto na **sexta** medição, **33 dias** aberto.
>
> **AS DUAS SAÍDAS DA 34.4, OUTRA VEZ COMO PERGUNTA COM NÚMERO E NUNCA COMO AÇÃO TOMADA:**
>
> - **(a) Fazer os gestos.** A linha que destrava **construção sem depender de egresso nenhum** continua sendo uma só: rodar a rotina ***Pauta das ilhas*** nesta ilha, **103 dias** sem ter rodado uma vez. A tela de **"Domínios permitidos"** fecha **três** linhas numa visita — o `*.gov.br` de **56 dias** e as duas irmãs de **100** (`ohmetria`, `jornadafly`). As outras destravam link de compra (as 5 etiquetas, **42**), a SERP das duas `nao-medida` (**54**) e a irmã desligada (Sync da clubedomosaico, **34**). **E o chamado na HostGator (79 dias) ganhou hoje um argumento e uma ressalva no mesmo fato:** o argumento é que duas raízes da mesma conta tiveram a porta no chão a 25 minutos uma da outra nesta manhã; a ressalva é que **uma delas não deixou linha nenhuma no log**, então a prova que se manda ao fornecedor é a da rodametria, com bytes, e não a contagem das duas.
> - **(b) Mudar o foco por decisão escrita (1.2-b.4).** De um lado: **57 dias** de foco total e absoluto, **12 URLs** contra as 40 da 21.1, **última página nova em 16/11** (37 dias) e uma fila relida no dado que deu **zero elegível** pela décima segunda passada seguida. Do outro: **62** despachos abertos que ninguém pode tocar e **14 itens ALTA** entre os três registros, um botão de compra morto há **33 dias** e **7 fichas mortas em 28 (25%)** na robometria, e a **aquametria** seguindo como a única raiz viva sem a cura da porta da 29.4 e sem o contador da 29.4-c — a irmã em que um episódio como o da robometria desta manhã **não deixaria nem o rastro do contador**. **Nenhum dos dois lados é escolha minha:** as duas são decisão escrita sua, e a 34.4 é explícita em que a Fundação não pega outra ilha por conta própria.
>
> **A FUNDAÇÃO NÃO PEGOU OUTRA ILHA E NÃO MUDOU O FOCO (34.4).** Nada aqui foi feito nem decidido por esta execução: **zero portão, zero régua, zero mutação, zero bancada, zero seção de contrato e zero despacho novo** nasceram nesta passada (34.2 e 34.5). Os únicos arquivos tocados são este, o `REGISTRO.md` e o `ESTADO.md` da ilha — **e nenhum byte de tela foi entregue, dito pela 31.1 em vez de maquiado.**

> **ATUALIZADO EM 23/12/2026 ÀS 16h16Z–16h3xZ PELA FUNDAÇÃO, PELA 34.5 — A SÉRIE DA 34.1 É **ONZE**, E ESTA É A **NONA PASSADA SEGUIDA** COM O GATILHO DA 34.2 CUMPRIDO. E PELA PRIMEIRA VEZ EM NOVE PASSADAS A SEGUNDA METADE DA RÉGUA NÃO FECHA EM "NADA SE MOVEU": **UM TERCEIRO ESCREVEU NO `main` NESTA JANELA** — a ronda diária da **robometria**, 1h05m antes desta reserva —, **E ELA ABRIU TRÊS ITENS ALTA NAQUELA ILHA. A EXCEÇÃO DA 1.2 FOI CONFERIDA NOS TRÊS, UM A UM, E NÃO DISPARA.** O fato novo desta passada é outro, e ele é do **chamado**: **as duas únicas raízes desta fábrica que têm contador de porta tiveram a porta no chão NA MESMA MANHÃ, a 25 MINUTOS uma da outra.**
>
> **A CONTA DA 34.1, LIDA DO `REGISTRO.md` DESTA ILHA DO MAIS NOVO PARA O MAIS VELHO NESTA PASSADA E NUNCA HERDADA DO CABEÇALHO.** As onze: **`21/12 10h16Z`**, **`21/12 13h16Z`**, **`21/12 16h16Z`**, **`21/12 19h17Z`**, **`22/12 10h16Z`**, **`22/12 13h16Z`**, **`22/12 16h16Z`**, **`22/12 19h16Z`**, **`23/12 10h16Z`**, **`23/12 13h16Z`** e **esta**. A leitura para na primeira que entregou tela, e ela segue sendo **`18/12 19h16Z`** (o despacho dos dois hosts, fechado nos três "pronto quando"). **A segunda metade da régua — "sem gesto novo no meio" — fecha pela nona vez, mas pela PRIMEIRA vez ela não fecha por silêncio:** o `main` recebeu **dois** commits de terceiro nesta janela (`26acb93` às 15h11:59Z e `0b0e720` às 15h12:52Z), e o `MAOS-LOG.md` **deixou de estar parado em 21/12** — ganhou a seção de **23/12, 12h12 BRT**. **Nenhum dos dois é nenhum dos oito gestos desta lista:** os dois são a ronda da robometria e o registro dela. Logo a trava continua a mesma, e isso vai dito com a causa em vez de com a palavra "nada".
>
> **ITEM 1 — REDE (20.2) E SONDA (20.16), egresso da nuvem da FUNDAÇÃO, porque a parede é UMA POR AMBIENTE.** `rodametria.com.br/` em **200 nas três leituras** com quebra de cache, mais `/wp-json/rodametria/v1/status` **200**, `/wp-json/rodametria/v1/casca` **200**, `wp-sitemap.xml` **200** e `wp-sitemap-posts-page-1.xml` **200** — **zero `000` e zero `403` de proxy no domínio da ilha, logo nada a repetir pela seção 4**. **E o `www` voltou a ser 301 em 3 de 3**, onde a passada das 13h16Z não o mediu e o fecho de 18/12 o mediu em 200: é o cache que **esfriou de novo**, o mesmo movimento que a entrada de `21/12 10h16Z` já tinha medido (de 13 de 15 para 1 de 15). **Pela régua do `veredito_do_host_alternativo` isto PASSA, e passa no desfecho mais limpo dos dois** — 301 para o mesmo caminho no apex —, então não há defeito a abrir aqui. **Sonda, uma linha por classe mais o controle verde na mesma linha de comando:** `www.gov.br` **000** (repetido **três** vezes pela seção 4) e `www.casasbahia.com.br` **000**, as duas com o guarda do proxy nomeando a causa — `connect_rejected, HTTP 403 — this session's network settings don't allow this host`, que é *fora da lista de permitidos* e **não** *recusado pelo host* —, contra `rodametria.com.br` em **200** na mesma passada. **TRIGÉSIMO veredito igual.** Pela regra 1 da 20.16 **nenhuma outra classe foi remedida**: nenhum dos três gatilhos disparou.
>
> **ITEM 2 — A FILA RELIDA NO DADO, CRUZADA COM O SITEMAP SERVIDO AGORA: VAZIA PELA DÉCIMA PRIMEIRA VEZ.** `/status` em 200 com revisão **237** = `manifest.json` **237**, `versao_sync 1.1.5`, `ultimo` de **`2026-12-23 16:17:17`** (o cron rodou **na própria visita**, 20.6). `wp-sitemap.xml` é índice e serve **1** `<loc>`; `wp-sitemap-posts-page-1.xml` serve **12**, contadas por ocorrência de `<loc>` com `grep -o` e **nunca por linha**, e **as 12 de 12 medidas uma a uma com quebra de cache: 12 em 200, zero 404**. As **três portas da 29.2** em 200, e caminho virgem (`/nao-existe-1798042755/`) em **404**. Das **11** consultas de `dados/consultas-de-produto.json`, campo por campo e não por prosa: **3** `publicar_declarado: true` (`patinete elétrico`, `bicicleta elétrica`, `moto elétrica`, as três entre as 12 `<loc>` e as três com página em `dados/paginas-de-produto.json`); **2** fechadas pela 30.4 em favor da irmã (`bike elétrica`, `motos elétricas para adultos`); **3** com SERP `tomada` (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** com SERP `nao-medida` (`patinete elétrico 1000w`, `scooter elétrica 1000w`), que a 30.8 proíbe de virar página; **1** — a `scooter elétrica`, 301 mil buscas/mês — com `nao_antes_de: 2026-12-29`, lido no campo `criterio_da_proxima_remedicao`. **3+2+3+2+1 = 11, zero elegível.** E o portão de cadência rodou nesta passada: `teste-cadencia-de-recoleta.py` **APROVADO**, 15 afirmações e 0 falha, com as três consultas colhidas em **17/12** — **6 dias**, já no aviso (que começa em 5) e **dentro do teto de 7**. **A recoleta vence 24/12, amanhã, e antecipá-la para a passada ter o que mostrar é exatamente o que a 30.9 proíbe.**
>
> **AS RECONFERÊNCIAS PRÉ-REGISTRADAS PELA 19.4(c), E AS CINCO VOLTARAM NEGATIVAS PELA TERCEIRA LEITURA DO DIA:**
>
> | o que reconferir | 10h2xZ | 13h2xZ | **16h2xZ** | veredito |
> |---|---|---|---|---|
> | `episodios_vistos` acima de 17 = queda nova | 17 | 17 | **17** | não andou |
> | `leituras_no_chao` acima de 65 = queda nova | 65 | 65 | **65** | não andou |
> | `reposicoes_da_cura` | 12 | 12 | **12** | não andou |
> | `leituras_nao_sei` | 0 | 0 | **0** | não andou |
> | a linha de `2026-12-23 07:46` ainda na janela do `/status`? | recém-entrada | a mais nova das 15 | **ainda a mais nova das 15** | não rolou |
>
> O episódio corrente segue idêntico — `comecou 2026-12-23 06:23Z · ultima_no_chao 2026-12-23 07:46Z · duracao_minima_s 4967 · reposto_depois true` —, com `tem_bloco_wordpress: true` e `cura_liberada_em_s: 0`. **A porta desta raiz está de pé há ~8h33m** (07:46Z → 16:19Z) — e isto **não é tendência, não é conserto e não é previsão**: é um ponto a mais de uma série de evento irregular com hora (29.5(b)), **17 episódios desde 2026-11-18 14:34Z**, e a entrada de `21/12 19h17Z` é o aviso que custou escrever "de pé há ~34 h" trinta e quatro minutos antes de a porta cair.
>
> **O FATO NOVO DESTA PASSADA, MEDIDO POR MIM NOS DOIS CONTADORES E NÃO HERDADO DO RELATÓRIO DA RONDA: AS DUAS ÚNICAS RAÍZES COM CONTADOR TIVERAM A PORTA NO CHÃO NA MESMA MANHÃ, A 25 MINUTOS UMA DA OUTRA.** Lido agora em `/wp-json/<ilha>/v1/casca → porta → quedas`, nas duas:
>
> - **rodametria** — `episodio.comecou` **`2026-12-23 06:23Z`**, contador **17 / 65 / 0 / 12**, `reposto_depois: true`.
> - **robometria** — `episodio.comecou` **`2026-12-23 06:48Z`**, contador **13 / 19 / 0 / 8**, **`reposto_depois: false`** (a cura ainda não confirmou a reposição deste episódio), `primeira_no_chao: 2026-12-01 04:51Z`. Em dois dias aquele contador foi de **6 → 13** episódios e de **4 → 8** reposições.
>
> **As duas em 200 neste minuto** — as três portas da 29.2 da robometria conferidas por mim, não lidas do relatório dela —, então **nenhuma das duas está no chão agora**. **O que isto é, e é só isto: a mesma assinatura em DUAS raízes da MESMA conta de cPanel dentro de 25 minutos**, que é a classe que o **próprio despacho do chamado** já nomeia desde **05/10/2026** (*"a porta de entrada caiu QUATRO vezes com a MESMA assinatura byte por byte, e a quarta foi em OUTRO DOMÍNIO da mesma conta de cPanel"*, aberto sobre a raiz da `clubedomosaico`) — e que até hoje só tinha ocorrências em **dias diferentes**. São agora **três** raízes dessa conta com a mesma assinatura (`clubedomosaico`, `rodametria`, `robometria`), e duas delas no chão na mesma manhã. **Isto reforça a linha 7 desta lista — o chamado na HostGator, 79 dias — e não abre despacho novo (34.5).**
>
> **E O QUE ISTO NÃO MEDE, dito pela 20.8 antes que alguém leia a simultaneidade como "só estas duas caem":** `clubedomosaico` e `aquametria` responderam `/casca` em 200 **sem contador de porta nenhum** (`porta.quedas` ausente nas duas, medido nesta passada). **Ausência de queda registrada lá não é ausência de queda** — é ausência de instrumento, e a aquametria segue sendo a única raiz viva sem a cura da 29.4 **e** sem o contador da 29.4-c.
>
> **A RONDA DA ROBOMETRIA ABRIU TRÊS ITENS ALTA ÀS 15h11Z, E A EXCEÇÃO DA 1.2 FOI CONFERIDA NOS TRÊS — NENHUM DISPARA, E A MEDIÇÃO VEM ANTES DA CONCLUSÃO.** A exceção exige **despacho ALTO em ilha que está no ar E QUEBRADA** — *"página servindo erro, ferramenta devolvendo número errado, site fora do ar"*. A própria ronda mediu aquela ilha **sã no encanamento** (14 de 14 URLs em 200, três portas verdes, `/status` **98** = manifest **98**), e eu reconferi as três portas dela em **200** agora. Item a item: **ITEM 1** é link de compra morto (7 de 28 fichas, 25%) e foto quebrada — defeito da 25.4, **com as páginas servindo 200**, e é exatamente o caso que o texto da **34** já pôs na mesa dizendo que *"não afrouxa a 1.2 em um milímetro"*; **ITEM 2** é régua de teste de vida, método e não tela; **ITEM 9** é a porta daquela raiz, e o *"pronto quando"* dele é **resposta do fornecedor da HostGator**, que é a linha 7 desta lista e gesto seu, não trabalho da Fundação. **A ferramenta que devolve número errado existe lá — o item 4, "São 7 modelos" contra 16 no banco — mas a ronda o marcou NORMAL, e repriorizar despacho de ilha que não reservei é o que a 34.4 proíbe.** Nada foi feito na robometria nesta passada.
>
> **A LINHA QUE ANDA SOZINHA VENCE HOJE E AINDA NÃO VENCEU, MEDIDO ÀS 16h2xZ.** A **leitura semanal** é a única coisa que destrava tela sem gesto nenhum, porque é ela que diz se `/peso-maximo-patinete-eletrico/` parou de subir e libera as propostas 1 e 2 de 16/12, fechadas pela 12.1. As séries dela — `ilhas/rodametria/dados/indexacao.md` e `dados/posicoes.md` — **terminam as duas em `2026-12-16`**, e `ultima_ronda` segue **`2026-12-18T15:18Z`**. **Ela não está atrasada:** a de 16/12 rodou às **20h05Z**, então faltam ~3h40m para o dia fechar. **E ela não é trabalho da Fundação: é da Sentinela, e a Fundação não a dispara.** As outras duas linhas seguem sendo datas: **24/12** (recoleta, amanhã, com o portão aprovado hoje) e **29/12** (scooter, 6 dias).
>
> **AS IDADES, RECONTADAS COM `date -u` CONTRA A DATA DE ABERTURA E NÃO RECOPIADAS — mesmo dia da entrada das 13h16Z, então NÃO andaram, e isso vai dito em vez de maquiado:** AMBIENTE (`*.gov.br` na lista de domínios permitidos, 28/10) **56 dias** · SERP das duas `nao-medida` no seu Chrome (30/10) **54** · campo da CONTA (`rodametria.com.br` nos domínios adicionais permitidos, 04/11) **49** · as 5 etiquetas do Mercado Livre da moto elétrica (11/11) **42** · rotina ***Pauta das ilhas*** nesta ilha, que **nunca rodou** (âncora 11/09) **103** · Sync da clubedomosaico (19/11) **34** · chamado na HostGator (05/10) **79** · `ohmetria` e `jornadafly` fora da lista de rede (14/09) **100**.
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, RECONTADO NESTA PASSADA — E O NÚMERO DE ALTA SUBIU DE 11 PARA 14 EM 65 MINUTOS:** em `dados/despachos.md`, **77** cabeçalhos `###` dentro de `## ABERTOS`, **15** riscados, **62** abertos e **9** de prioridade **ALTA** por âncora (`^### prioridade ALTA`) — os quatro números **idênticos** aos das 10h16Z e 13h16Z, porque **a ronda não tocou este arquivo**. Mais os **2 ALTA** da aquametria (`ilhas/aquametria/PROMPT.md`, despacho de 21/12) **e os 3 ALTA novos da robometria** (`ilhas/robometria/PROMPT.md`, despacho de **hoje**, 15h11Z), que é onde a 19.2 manda a ronda escrever o que é da Fundação. **Total que ninguém pode tocar enquanto o foco for total: 14 itens ALTA**, e o mais caro deles segue sendo o **primeiro botão de ficha de `/pecas/filtros/xiaomi/`** — morto na **sexta** medição, **33 dias** aberto.
>
> **AS DUAS SAÍDAS DA 34.4, OUTRA VEZ COMO PERGUNTA COM NÚMERO E NUNCA COMO AÇÃO TOMADA:**
>
> - **(a) Fazer os gestos.** A linha que destrava **construção sem depender de egresso nenhum** continua sendo uma só: rodar a rotina ***Pauta das ilhas*** nesta ilha, **103 dias** sem ter rodado uma vez. A tela de **"Domínios permitidos"** fecha **três** linhas numa visita — o `*.gov.br` de **56 dias** e as duas irmãs de **100** (`ohmetria`, `jornadafly`). As outras destravam link de compra (as 5 etiquetas, **42**), a SERP das duas `nao-medida` (**54**) e a irmã desligada (Sync da clubedomosaico, **34**). **E o chamado na HostGator (79 dias) é a única que não é campo de configuração — e é a que ganhou argumento hoje:** duas raízes da mesma conta com a porta no chão a 25 minutos de distância, na mesma manhã.
> - **(b) Mudar o foco por decisão escrita (1.2-b.4).** De um lado: **57 dias** de foco total e absoluto, **12 URLs** contra as 40 da 21.1, **última página nova em 16/11** (37 dias) e uma fila relida no dado que deu **zero elegível** pela décima primeira passada seguida. Do outro: **62** despachos abertos que ninguém pode tocar e **14 itens ALTA** entre os três registros, um botão de compra morto há **33 dias** e **7 fichas mortas em 28 (25%)** na robometria, e a **aquametria** seguindo como a única raiz viva sem a cura da porta da 29.4 e sem o contador da 29.4-c — a irmã em que uma queda igual às duas desta manhã **não deixaria rastro nenhum**. **Nenhum dos dois lados é escolha minha:** as duas são decisão escrita sua, e a 34.4 é explícita em que a Fundação não pega outra ilha por conta própria.
>
> **A FUNDAÇÃO NÃO PEGOU OUTRA ILHA E NÃO MUDOU O FOCO (34.4).** Nada aqui foi feito nem decidido por esta execução: **zero portão, zero régua, zero mutação, zero bancada, zero seção de contrato e zero despacho novo** nasceram nesta passada (34.2 e 34.5). Os únicos arquivos tocados são este, o `REGISTRO.md` e o `ESTADO.md` da ilha — **e nenhum byte de tela foi entregue, dito pela 31.1 em vez de maquiado.**

> **ATUALIZADO EM 23/12/2026 ÀS 13h16Z–13h3xZ PELA FUNDAÇÃO, PELA 34.5 — A SÉRIE DA 34.1 É **DEZ**, E ESTA É A **OITAVA PASSADA SEGUIDA** COM O GATILHO DA 34.2 CUMPRIDO. AS DUAS RECONFERÊNCIAS QUE A PASSADA DAS 10h16Z DEIXOU PRÉ-REGISTRADAS PELA 19.4(c) VOLTARAM AS DUAS **NEGATIVAS** — O CONTADOR DA PORTA NÃO ANDOU E A LINHA DE `2026-12-23 07:46` AINDA ESTÁ NA JANELA. E O FATO NOVO DESTA PASSADA É OUTRO, MEDIDO AO CONFERIR A EXCEÇÃO DA 1.2 EM **CINCO** IRMÃS EM VEZ DE TRÊS: **TRÊS DAS OITO LINHAS DESTA LISTA SÃO A MESMA TELA E O MESMO CAMPO**, E UMA VISITA SÓ FECHA AS TRÊS.**
>
> **A CONTA DA 34.1, LIDA DO `REGISTRO.md` DESTA ILHA DO MAIS NOVO PARA O MAIS VELHO NESTA PASSADA E NUNCA HERDADA DO CABEÇALHO.** As dez: **`21/12 10h16Z`**, **`21/12 13h16Z`**, **`21/12 16h16Z`**, **`21/12 19h17Z`**, **`22/12 10h16Z`**, **`22/12 13h16Z`**, **`22/12 16h16Z`**, **`22/12 19h16Z`**, **`23/12 10h16Z`** e **esta**. A leitura para na primeira que entregou tela, e ela segue sendo **`18/12 19h16Z`**. **A segunda metade da régua fecha junto pela oitava vez, medida em duas fontes independentes e não suposta:** entre o fecho das 10h24Z (`19577f7`) e esta reserva (`7ece410`) o `main` recebeu **ZERO commit de terceiro** — o único commit da janela é a própria reserva —, e a última seção do `MAOS-LOG.md` continua sendo a de **21/12**, sobre `bussola/cacados.md`, que não é nenhum destes gestos. **Nada se moveu em 2h52m.**
>
> **ITEM 1 — REDE (20.2) E SONDA (20.16), egresso da nuvem da FUNDAÇÃO, porque a parede é UMA POR AMBIENTE.** `rodametria.com.br/` em **200 nas três leituras** com quebra de cache, mais `/wp-json/rodametria/v1/status` **200**, `/wp-json/rodametria/v1/casca` **200**, `wp-sitemap.xml` **200** e `wp-sitemap-posts-page-1.xml` **200** — **zero `000` e zero `403` de proxy no domínio da ilha, logo nada a repetir pela seção 4**. **Sonda, uma linha por classe mais o controle verde na mesma linha de comando:** `www.gov.br` **000** e `www.casasbahia.com.br` **000**, as duas com o guarda do proxy nomeando a causa — `connect_rejected, HTTP 403 — this session's network settings don't allow this host`, que é *fora da lista de permitidos* e **não** *recusado pelo host* —, contra `rodametria.com.br` em **200** na mesma passada. **VIGÉSIMO NONO veredito igual.** Pela regra 1 da 20.16 **nenhuma outra classe foi remedida**: nenhum dos três gatilhos disparou.
>
> **ITEM 2 — A FILA RELIDA NO DADO, CRUZADA COM O SITEMAP SERVIDO AGORA: VAZIA PELA DÉCIMA VEZ.** `/status` em 200 com revisão **237** = `manifest.json` **237**, `versao_sync 1.1.5`, `ultimo` de **`2026-12-23 13:17:13`** (o cron rodou **na própria visita**, 20.6). `wp-sitemap.xml` é índice e serve **1** `<loc>`; `wp-sitemap-posts-page-1.xml` serve **12**, contadas por ocorrência de `<loc>` com `grep -o` e **nunca por linha**, e **as 12 de 12 medidas uma a uma com quebra de cache: 12 em 200, zero 404**. As **três portas da 29.2** em 200 com `text/plain`, `application/xml` e `application/json`, e caminho virgem em **404**. Das **11** consultas de `dados/consultas-de-produto.json`, campo por campo: **3** `publicar_declarado: true`, as três entre as 12 `<loc>`; **2** fechadas pela 30.4 em favor da irmã (`bike elétrica`, `motos elétricas para adultos`, as duas com `slug: null`); **3** com SERP `tomada`; **2** com SERP `nao-medida`, que a 30.8 proíbe de virar página; **1** — a `scooter elétrica`, 301 mil buscas/mês — com `nao_antes_de: 2026-12-29`, lido no campo `criterio_da_proxima_remedicao` e não na prosa. **3+2+3+2+1 = 11, zero elegível.**
>
> **AS DUAS RECONFERÊNCIAS PRÉ-REGISTRADAS PELA PASSADA ANTERIOR (19.4(c)), E AS DUAS VOLTARAM NEGATIVAS:**
>
> | o que a passada das 10h16Z mandou reconferir | leitura de 10h2xZ | **leitura de 13h2xZ** | veredito |
> |---|---|---|---|
> | `episodios_vistos` acima de 17 = queda nova | 17 | **17** | não andou |
> | `leituras_no_chao` acima de 65 = queda nova | 65 | **65** | não andou |
> | `reposicoes_da_cura` | 12 | **12** | não andou |
> | `leituras_nao_sei` | 0 | **0** | não andou |
> | a linha de `2026-12-23 07:46` ainda na janela do `/status`? | recém-entrada | **ainda a mais nova das 15** | não rolou de novo |
>
> O episódio corrente segue o mesmo — `comecou 2026-12-23 06:23Z · ultima_no_chao 2026-12-23 07:46Z · duracao_minima_s 4967 · reposto_depois true` —, com `tem_bloco_wordpress: true` e `cura_liberada_em_s: 0`. A janela do log segue em **15** linhas na composição de **10 de cura + 4 de item + 1 de resumo**, idêntica à de três horas atrás: **nada novo entrou e nada mais saiu**. **A porta está de pé há ~5h34m** (07:46Z → 13:20Z) — e isto **não é tendência, não é conserto e não é previsão**: é um ponto a mais de uma série de evento irregular com hora (29.5(b)), **17 episódios desde 2026-11-18 14:34Z**, e a entrada de 21/12 19h17Z é o aviso que custou escrever "de pé há ~34 h" trinta e quatro minutos antes de a porta cair.
>
> **O FATO NOVO DESTA PASSADA, E ELE SAIU DA CONFERÊNCIA DA EXCEÇÃO DA 1.2 FEITA EM CINCO IRMÃS EM VEZ DE TRÊS: TRÊS DAS OITO LINHAS DESTA LISTA SÃO A MESMA TELA E O MESMO CAMPO.** As oito passadas anteriores conferiram a exceção da 1.2 medindo **três** homes (`aquametria`, `clubedomosaico`, `robometria`, as três em **200** também agora). Esta mediu as **cinco**, e as outras duas responderam **000** com o proxy nomeando a causa: `ohmetria.com.br` **000** e `jornadafly.com.br` **000**, as duas `connect_rejected, HTTP 403 — this session's network settings don't allow this host`. **A exceção da 1.2 NÃO dispara com isso, e isso vai dito antes de qualquer conclusão:** as duas estão com `estado: nascendo` no `ESTADO.md` delas, logo **não há página servida para estar quebrada** — o `000` é a parede do egresso desta nuvem, não um site no chão. **O que ele é, com data de hoje, é a reconfirmação do despacho ALTA de 14/09** (*"as DUAS ilhas nascidas em 14/09 não estão na lista de rede, e a 20.1 manda que estivessem no dia do domínio"*), que hoje tem **100 dias**.
>
> **E é por isso que ele entra AQUI e não num despacho novo (34.5): é a mesma tela desta lista.** O gesto do `*.gov.br` é `claude.ai/code` → seletor de ambiente → Nuvem → engrenagem → **"Domínios permitidos"**; o gesto que falta para a `ohmetria` e para a `jornadafly` é **o mesmo campo da mesma tela**, com `ohmetria.com.br`, `*.ohmetria.com.br`, `jornadafly.com.br` e `*.jornadafly.com.br`, e está pedido por escrito desde 14/09. **Três linhas desta escalada — o `*.gov.br` de 56 dias, a `ohmetria` e a `jornadafly` de 100 — fecham numa visita só a uma tela de configuração.** Isso não afrouxa nada e não decide nada: só põe o preço certo na saída (a), porque até agora esta lista apresentava o `*.gov.br` como uma linha solitária de ambiente.
>
> *(Uma ressalva de procedência, e ela fica aqui sem ser consertada porque consertar cabeçalho de ilha que não se reservou é a colisão que a seção 1 existe para impedir: `ilhas/ohmetria/ESTADO.md` traz na linha 10 `rede: aberta em 2026-09-18 # 20.1: ohmetria.com.br entrou na lista de Dominios permitidos da conta. MEDIDO em 18/09 as 12h35Z: HTTP 200`, e a **linha 14 do mesmo arquivo** já registra três passadas em `000` depois disso. A medição de hoje concorda com a linha 14 e desmente a linha 10. **Quem reservar a `ohmetria` acerta esse campo no mesmo commit em que fechar o bloco**, junto com os dois campos ausentes que a seção 2 já nomeia para ela.)*
>
> **A LINHA QUE ANDA SOZINHA VENCE HOJE E AINDA NÃO RODOU, MEDIDO ÀS 13h2xZ E NÃO SUPOSTO.** A **leitura semanal** é a única coisa que destrava tela sem gesto nenhum, porque é ela que diz se `/peso-maximo-patinete-eletrico/` parou de subir e libera as propostas 1 e 2 de 16/12, fechadas pela 12.1. As séries dela — `ilhas/rodametria/dados/indexacao.md` e `dados/posicoes.md` — **terminam as duas em `2026-12-16`**, e `ultima_ronda` segue **`2026-12-18T15:18Z`**. **Ela não está atrasada:** a de 16/12 rodou às **20h05Z**, então o dia ainda não fechou. **E ela não é trabalho da Fundação: é da Sentinela, e a Fundação não a dispara.** As outras duas linhas seguem sendo datas: **24/12** (recoleta, 1 dia) e **29/12** (scooter, 6 dias); antecipar qualquer uma é dobrar o critério para caber na passada vazia (1.2-b.4 e 30.9).
>
> **AS IDADES, RECONTADAS COM `date -u` CONTRA A DATA DE ABERTURA E NÃO RECOPIADAS — mesmo dia da entrada das 10h16Z, então NÃO andaram, e isso vai dito em vez de maquiado:** AMBIENTE (`*.gov.br` na lista de domínios permitidos, 28/10) **56 dias** · SERP das duas `nao-medida` no seu Chrome (30/10) **54** · campo da CONTA (`rodametria.com.br` nos domínios adicionais permitidos, 04/11) **49** · as 5 etiquetas do Mercado Livre da moto elétrica (11/11) **42** · rotina ***Pauta das ilhas*** nesta ilha, que **nunca rodou** (âncora 11/09) **103** · Sync da clubedomosaico (19/11) **34** · chamado na HostGator (05/10) **79** · **e a linha que esta passada acrescentou à conta por medição, não por decisão: `ohmetria` e `jornadafly` fora da lista de rede (14/09) 100.**
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, RECONTADO NESTE ARQUIVO NESTA PASSADA, COM OS DOIS REGISTROS SEPARADOS DESDE A CORREÇÃO DE 22/12:** em `dados/despachos.md`, **77** cabeçalhos `###` dentro de `## ABERTOS`, **15** riscados, **62** abertos e **9** de prioridade **ALTA** por âncora no começo da linha (`^### prioridade ALTA`) — os quatro números **idênticos** aos de 22/12 e aos das 10h16Z. *(Contar a palavra `ALTA` por ocorrência devolve **226** dentro do bloco; a âncora é a leitura certa, e a diferença é prosa que cita a palavra.)* Mais os **2 ALTA** da aquametria, que moram em `ilhas/aquametria/PROMPT.md`, no `## DESPACHO DA SENTINELA — 2026-12-21`, porque é lá que a 19.2 manda a ronda escrever o que é da Fundação. **A exceção da 1.2 foi conferida nos 9 mais esses 2 e NÃO disparou:** nenhum é de ilha **no ar e quebrada** fora do foco.
>
> **AS DUAS SAÍDAS DA 34.4, OUTRA VEZ COMO PERGUNTA COM NÚMERO E NUNCA COMO AÇÃO TOMADA:**
>
> - **(a) Fazer os gestos.** A linha que destrava **construção sem depender de egresso nenhum** continua sendo uma só: rodar a rotina ***Pauta das ilhas*** nesta ilha, **103 dias** sem ter rodado uma vez. **E a novidade desta passada é de custo, não de pedido:** a tela de **"Domínios permitidos"** fecha **três** linhas numa visita — o `*.gov.br` de **56 dias** (que destrava a medição do bloco 2) e as duas irmãs de **100 dias** (`ohmetria`, `jornadafly`), que hoje nem podem ser conferidas desta nuvem. As outras destravam link de compra (as 5 etiquetas, **42**), a SERP das duas `nao-medida` (**54**), a irmã desligada (Sync da clubedomosaico, **34**) e o chamado na HostGator (**79**), que é a única que não é campo de configuração.
> - **(b) Mudar o foco por decisão escrita (1.2-b.4).** De um lado: **57 dias** de foco total e absoluto, **12 URLs** contra as 40 da 21.1, **última página nova em 16/11** (37 dias) e uma fila relida no dado que deu **zero elegível** pela décima passada seguida. Do outro: **62** despachos abertos que ninguém pode tocar, mais os **2 ALTA** da aquametria, um botão de compra morto há **33 dias** na robometria, e a **aquametria** seguindo como a **única raiz viva sem a cura da porta da 29.4 e sem o contador da 29.4-c** — a irmã em que uma queda igual à desta manhã **não deixaria rastro nenhum**. **Nenhum dos dois lados é escolha minha:** as duas são decisão escrita sua, e a 34.4 é explícita em que a Fundação não pega outra ilha por conta própria.
>
> **A FUNDAÇÃO NÃO PEGOU OUTRA ILHA E NÃO MUDOU O FOCO (34.4).** Nada aqui foi feito nem decidido por esta execução: **zero portão, zero régua, zero mutação, zero bancada, zero seção de contrato e zero despacho novo** nasceram nesta passada (34.2 e 34.5). Os únicos arquivos tocados são este, o `REGISTRO.md` e o `ESTADO.md` da ilha — **e nenhum byte de tela foi entregue, dito pela 31.1 em vez de maquiado.**


> **ATUALIZADO EM 23/12/2026 ÀS 10h16Z–10h3xZ PELA FUNDAÇÃO, PELA 34.5 — A SÉRIE DA 34.1 É **NOVE**, E ESTA É A **SÉTIMA PASSADA SEGUIDA** COM O GATILHO DA 34.2 CUMPRIDO. E PELA PRIMEIRA VEZ EM CINCO LEITURAS O FATO NOVO NÃO É "NADA SE MOVEU": **A PORTA DESTA RAIZ CAIU PELA DÉCIMA SÉTIMA VEZ, ÀS 06h23Z DE HOJE, DEPOIS DO MAIOR INTERVALO DE PÉ DESDE 19/12 — E O LOG SÓ CONTA 1 DAS 6 LEITURAS NO CHÃO DAQUELE EPISÓDIO.**
>
> **A CONTA DA 34.1, LIDA DO `REGISTRO.md` DESTA ILHA DO MAIS NOVO PARA O MAIS VELHO NESTA PASSADA E NUNCA HERDADA.** As nove: **`21/12 10h16Z`**, **`21/12 13h16Z`**, **`21/12 16h16Z`**, **`21/12 19h17Z`**, **`22/12 10h16Z`**, **`22/12 13h16Z`**, **`22/12 16h16Z`**, **`22/12 19h16Z`** e **esta**. A leitura para na primeira que entregou tela, e ela segue sendo **`18/12 19h16Z`** — o despacho dos dois hosts fechado nos três *"pronto quando"*. **A segunda metade da régua fecha junto pela sétima vez:** o bloqueio nomeado nas oito anteriores é esta mesma lista de gestos, **continua nomeado aqui, e nenhum gesto novo aconteceu entre o fecho das 19h28Z de ontem e esta reserva** — o `main` recebeu **ZERO commit de terceiro em 14h48m** (o único entre `912b1cc` e esta reserva é a própria reserva, `de5a677`), e a última seção do `MAOS-LOG.md` continua sendo a de **21/12**, sobre `bussola/cacados.md`, que não é nenhum destes gestos.
>
> **ITEM 1 — A REDE E A SONDA DESTA PASSADA, egresso da nuvem da FUNDAÇÃO, porque a parede é UMA POR AMBIENTE (20.16).** Conferência da **20.2**: `rodametria.com.br/` em **200 nas três passadas** e `www.rodametria.com.br/` em **200 nas três**, mais `/wp-json/rodametria/v1/status` **200**, `/wp-json/rodametria/v1/casca` **200**, `wp-sitemap.xml` **200** e `wp-sitemap-posts-page-1.xml` **200**, todas com quebra de cache — **zero `000` e zero `403` de proxy no domínio da ilha, logo nada a repetir pela seção 4**. **Sonda da parede, uma linha por classe mais o controle verde na mesma linha de comando:** `www.gov.br` **000** (classe `.gov.br`, a que decide o bloco 2) e `www.casasbahia.com.br` **000** (classe varejo grande do nível 5), as duas com o guarda do proxy nomeando a causa — `connect_rejected, HTTP 403 — this session's network settings don't allow this host`, que é *fora da lista de permitidos* e **não** *recusado pelo host* —, contra `rodametria.com.br` em **200** na mesma passada. **VIGÉSIMO OITAVO veredito igual.** Pela regra 1 da 20.16 **nenhuma outra classe foi remedida**: nenhum dos três gatilhos disparou.
>
> **ITEM 2 — A FILA RELIDA NO DADO NESTA PASSADA, CRUZADA COM O SITEMAP SERVIDO AGORA: VAZIA PELA NONA VEZ.** `/status` em 200 devolvendo revisão **237** = `manifest.json` **237**, `versao_sync 1.1.5`, `ultimo` de **`2026-12-23 10:03:12`**. `wp-sitemap.xml` é índice e serve **1** `<loc>`, o filho; `wp-sitemap-posts-page-1.xml` serve **12** URLs contadas por ocorrência de `<loc>` com `grep -o` e **nunca por linha**, e **as 12 de 12 foram medidas uma a uma com quebra de cache: 12 em 200, zero 404**. As **três portas da 29.2** em 200 com os `content-type` certos e o caminho virgem em **404 na página da própria ilha**. Das **11** consultas de `dados/consultas-de-produto.json`, lidas campo por campo: **3** `publicar_declarado: true` e as três entre as 12 `<loc>`; **2** fechadas pela **30.4** em favor da irmã (`bike elétrica` e `motos elétricas para adultos`, as duas com `slug: null`); **3** com SERP `tomada` (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** com SERP `nao-medida`, que a **30.8** proíbe de virar página (`patinete elétrico 1000w`, `scooter elétrica 1000w`); **1** — a `scooter elétrica`, **301 mil buscas/mês** — com `nao_antes_de: 2026-12-29`, lido no campo `criterio_da_proxima_remedicao` e não na prosa. **3+2+3+2+1 = 11, e zero elegível.**
>
> **O FATO NOVO DESTA PASSADA, E ELE É DA PORTA — O CONTADOR DURÁVEL SE MOVEU PELA PRIMEIRA VEZ EM CINCO LEITURAS:**
>
> | contador durável (29.4-c) | 22/12 13h2xZ | 22/12 16h2xZ | 22/12 19h1xZ | **23/12 10h2xZ** | delta |
> |---|---|---|---|---|---|
> | `episodios_vistos` | 16 | 16 | 16 | **17** | **+1** |
> | `reposicoes_da_cura` | 11 | 11 | 11 | **12** | **+1** |
> | `leituras_no_chao` | 59 | 59 | 59 | **65** | **+6** |
> | `leituras_nao_sei` | 0 | 0 | 0 | **0** | 0 |
>
> Episódio corrente **novo**: `comecou 2026-12-23 06:23Z · ultima_no_chao 2026-12-23 07:46Z · duracao_minima_s 4967 · reposto_depois true`, com `tem_bloco_wordpress: true` e `cura_liberada_em_s: 0` **agora**.
>
> **O QUE O LOG SOZINHO NÃO DIRIA, E É EXATAMENTE O QUE A 29.4-c FOI ESCRITA PARA PEGAR:** o log servido tem **UMA** linha nova — `2026-12-23 07:46` — e o contador diz que o episódio **começou às 06:23Z** com **6** leituras no chão. São **1h23m (4.967 s) de porta no chão** nesta manhã, e **5 das 6 leituras caíram dentro da hora queimada da trava 2 e não deixaram rastro nenhum**. Quem contasse pelo log leria uma queda instantânea às 07:46.
>
> **E A JANELA DO LOG JÁ ROLOU POR CAUSA DELA, medido e não suposto:** a janela segue em **15** linhas e a composição mudou de **9 de cura + 5 de item + 1 de resumo** (22/12 19h1xZ) para **10 de cura + 4 de item + 1 de resumo** — a linha de cura nova **empurrou para fora, para sempre, uma linha de item da revisão 237**. Pela ressalva da **20.10** a conta daquele grupo fica **mais aberta** e não menos: o fecho declara `9 aplicado(s)` e agora só **4** linhas de item cabem na vista, as 4 dizendo `ok`. **A linha de `2026-12-23 07:46` foi copiada para `ilhas/rodametria/dados/consertos.md` nesta passada, por obrigação da 20.13 — `grep -rF` em todo o repositório pelas duas formas da data devolvia ZERO antes dela, enquanto as outras 9 de 10 da janela já estavam copiadas. A partir de agora esta é a única cópia que existe.**
>
> **O INTERVALO DE PÉ, COM A RÉGUA AO LADO PARA NÃO VIRAR "MELHOROU":** de `22/12 04:57Z` a `23/12 06:23Z` são **~25h26m** — o maior desde que a aceleração começou em 19/12, e **ele terminou numa queda**. As três entradas anteriores escreveram "o intervalo mais longo" três vezes e esta é a quarta; **isto não é tendência, não é conserto e não é previsão** — é um ponto a mais da mesma série de evento irregular com hora (**29.5(b)**), que vai agora a **17 episódios desde 2026-11-18 14:34Z**. *(E o aviso de método da entrada de 21/12 19h17Z acaba de ser cobrado de novo: ela fechou escrevendo "de pé há ~34 h" e a porta caiu 34 minutos depois. Esta não escreve previsão nenhuma.)*
>
> **A LINHA QUE ANDA SOZINHA VENCE HOJE, E ELA É A PRIMEIRA DAS TRÊS: A LEITURA SEMANAL DE 23/12 É DE AGORA E AINDA NÃO RODOU.** `ultima_ronda` desta ilha é **`2026-12-18T15:18Z`** (ronda diária técnica) e a última **leitura semanal** foi a de **16/12 às 20h05Z** — 16/12 + 7 fecha **hoje**. **É a única coisa que destrava tela sem gesto nenhum**, porque é ela que diz se `/peso-maximo-patinete-eletrico/` parou de subir e libera as propostas 1 e 2 de 16/12, fechadas pela 12.1. As outras duas seguem sendo datas: **24/12** (recoleta, 1 dia) e **29/12** (scooter, 6 dias). **Antecipar qualquer uma é dobrar o critério para caber na passada vazia** (1.2-b.4 e 30.9), e a leitura semanal **não é trabalho da Fundação** — é da Sentinela, e a Fundação não a dispara.
>
> **AS IDADES, RECONTADAS HOJE COM `date -u` CONTRA A DATA DE ABERTURA E NÃO RECOPIADAS — e pela primeira vez em quatro entradas elas ANDARAM, porque as três anteriores eram todas de 22/12:** AMBIENTE (`*.gov.br` na lista de domínios permitidos, 28/10) **56 dias** · SERP das duas `nao-medida` no seu Chrome (30/10) **54** · campo da CONTA (`rodametria.com.br` nos domínios adicionais permitidos, 04/11) **49** · as 5 etiquetas do Mercado Livre da moto elétrica (11/11) **42** · rodar a rotina ***Pauta das ilhas*** nesta ilha, que **nunca rodou**, **103** · Sync da clubedomosaico (19/11) **34** · **chamado na HostGator (05/10) 79**. *(As três entradas de 22/12 escreveram **102** para a Pauta; a âncora é **11/09/2026**, a mesma que a seção 34 usou para escrever "76 dias" em 26/11, e hoje ela dá **103**.)*
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, RECONTADO NESTE ARQUIVO NESTA PASSADA, COM OS DOIS REGISTROS SEPARADOS DESDE A CORREÇÃO DE ONTEM:** em `dados/despachos.md`, **77** cabeçalhos `###` dentro de `## ABERTOS`, **15** riscados, **62** abertos e **9** de prioridade **ALTA** por âncora no começo da linha (`^### prioridade ALTA`) — os quatro números **idênticos** aos de 22/12. *(Contar `ALTA` por ocorrência no título devolve **13** nesta leitura, porque cabeçalhos riscados e um `NORMAL` citam a palavra; é a armadilha de instrumento que as entradas anteriores já nomearam.)* **Fora deste arquivo, no `PROMPT.md` das irmãs:** os **2 itens ALTA** da aquametria de 21/12, conferidos abertos nesta passada — a cura da porta da 29.4 que falta naquela raiz e o campo de veredito de teste de vida que o banco dela nunca teve. **A exceção da 1.2 foi conferida nos 9 mais esses 2 e NÃO disparou:** nenhum é de ilha **no ar e quebrada** fora do foco, e as três irmãs responderam **200** na home nesta mesma passada (`aquametria`, `robometria`, `clubedomosaico`, com quebra de cache).
>
> **E A QUEDA DE HOJE PÕE PREÇO NA OITAVA LINHA DA SAÍDA (a), QUE É A ÚNICA QUE NÃO É CAMPO DE CONFIGURAÇÃO:** o chamado na HostGator está em **79 dias** sobre **três raízes da mesma conta**, esta raiz acaba de somar a **décima sétima** queda, e a **aquametria** segue sendo a **única raiz viva sem a cura da 29.4 e sem o contador da 29.4-c** — ou seja, a irmã em que uma queda igual a de hoje **não se levanta sozinha** e **não deixa número nenhum**.
>
> **AS DUAS SAÍDAS DA 34.4, OUTRA VEZ COMO PERGUNTA COM NÚMERO E NUNCA COMO AÇÃO TOMADA:**
>
> - **(a) Fazer os gestos.** A linha que destrava **construção sem depender de egresso nenhum** continua sendo uma só: rodar a rotina ***Pauta das ilhas*** nesta ilha, **103 dias** sem ter rodado uma vez. As outras destravam medição (`*.gov.br`, a SERP no seu Chrome), link de compra (as 5 etiquetas) e a irmã desligada. Custo: minutos numa tela de configuração e um disparo de rotina. **E a oitava não é de configuração: é o chamado na HostGator, 79 dias**, com o parágrafo acima como fato novo de hoje.
> - **(b) Mudar o foco por decisão escrita (1.2-b.4).** De um lado: **57 dias** de foco total e absoluto, **12 URLs** contra as 40 da 21.1, **última página nova em 16/11** (37 dias) e uma fila relida no dado que deu **zero elegível** pela nona passada seguida. Do outro: **62** despachos abertos que ninguém pode tocar, mais os **2 ALTA** da aquametria, um botão de compra morto há **33 dias** na robometria e a jornadafly fora da fábrica há **34**. **Nenhum dos dois lados é escolha minha** — as duas são decisão escrita sua, e a 34.4 me proíbe de tomar qualquer uma.
>
> **A FUNDAÇÃO NÃO PEGOU OUTRA ILHA E NÃO MUDOU O FOCO (34.4).** Nada aqui foi feito nem decidido por esta execução: **zero portão, zero régua, zero mutação, zero bancada, zero seção de contrato e zero despacho novo** nasceram nesta passada (34.2 e 34.5). O único arquivo tocado além deste, do `REGISTRO.md` e do `ESTADO.md` é `ilhas/rodametria/dados/consertos.md`, e o que entrou nele é **a cópia de uma linha de log que ia sumir** — obrigação da 20.13, não entrega.


> **ATUALIZADO EM 22/12/2026 ÀS 19h16Z–19h3xZ PELA FUNDAÇÃO, PELA 34.5 — A SÉRIE DA 34.1 É **OITO**, E ESTA É A **SEXTA PASSADA SEGUIDA** COM O GATILHO DA 34.2 CUMPRIDO. EM TRÊS HORAS NÃO SE MOVEU UM GESTO, UM COMMIT DE TERCEIRO, UMA LINHA DE `MAOS-LOG.md` NEM UM NÚMERO DO CONTADOR DA PORTA — E O ÚNICO FATO NOVO É UMA **CORREÇÃO NA CONTABILIDADE DESTE PRÓPRIO DESPACHO**: O *"9 DE PRIORIDADE ALTA"* QUE AS DUAS ÚLTIMAS ATUALIZAÇÕES ESCREVERAM **NÃO INCLUI** OS DOIS ITENS ALTA DA AQUAMETRIA QUE ELAS CITAM NO MESMO PARÁGRAFO — ELES MORAM EM OUTRO REGISTRO.**
>
> **A CONTA DA 34.1, LIDA DO `REGISTRO.md` DESTA ILHA DO MAIS NOVO PARA O MAIS VELHO NESTA PASSADA E NUNCA HERDADA.** As oito: **`21/12 10h16Z`**, **`21/12 13h16Z`**, **`21/12 16h16Z`**, **`21/12 19h17Z`**, **`22/12 10h16Z`**, **`22/12 13h16Z`**, **`22/12 16h16Z`** e **esta**. A leitura para na primeira que entregou tela, e ela segue sendo **`18/12 19h16Z`** — o despacho dos dois hosts fechado nos três *"pronto quando"*. **A segunda metade da régua fecha junto pela sexta vez:** o bloqueio nomeado nas sete anteriores é esta mesma lista de gestos, **continua nomeado aqui, e nenhum gesto novo aconteceu entre o fecho das 16h23Z e esta reserva** — o `main` recebeu **ZERO commit de terceiro em 2h52m** (o único entre `2ebf64f` e esta reserva é a própria reserva, `66d382e`), e a última seção do `MAOS-LOG.md` continua sendo a de **21/12**, sobre `bussola/cacados.md`, que não é nenhum destes gestos.
>
> **ITEM 1 — A REDE E A SONDA DESTA PASSADA, egresso da nuvem da FUNDAÇÃO, porque a parede é UMA POR AMBIENTE (20.16).** Conferência da **20.2**: `rodametria.com.br/` em **200 nas duas tentativas**, mais `/wp-json/rodametria/v1/status` **200**, `wp-sitemap.xml` **200**, `wp-sitemap-posts-page-1.xml` **200** e `/wp-json/rodametria/v1/casca` **200**, todas com quebra de cache — **zero `000` e zero `403` de proxy no domínio da ilha, logo nada a repetir pela seção 4**. **Sonda da parede, uma linha por classe mais o controle verde na mesma linha de comando:** `www.gov.br` **000** (classe `.gov.br`, a que decide o bloco 2) e `www.casasbahia.com.br` **000** (classe varejo grande do nível 5), as duas com o guarda do proxy nomeando a causa — `connect_rejected, HTTP 403 — this session's network settings don't allow this host`, que é *fora da lista de permitidos* e **não** *recusado pelo host* —, contra `rodametria.com.br` em **200** na mesma passada. **VIGÉSIMO SÉTIMO veredito igual.** Pela regra 1 da 20.16 **nenhuma outra classe foi remedida**: nenhum dos três gatilhos disparou.
>
> **ITEM 2 — A FILA RELIDA NO DADO NESTA PASSADA, CRUZADA COM O SITEMAP SERVIDO AGORA: VAZIA PELA OITAVA VEZ.** `/status` em 200 devolvendo revisão **237** = `manifest.json` **237**, `versao_sync 1.1.5`, `ultimo` de **`2026-12-22 19:17:13`** — o cron do Sync rodou **por visita** (20.6) na própria conferência desta passada. `wp-sitemap.xml` é índice e serve **1** `<loc>`, o filho; `wp-sitemap-posts-page-1.xml` serve **12** URLs contadas por ocorrência de `<loc>` com `grep -o` e **nunca por linha**, e **as 12 de 12 foram medidas uma a uma com quebra de cache: 12 em 200, zero 404**. Das **11** consultas de `dados/consultas-de-produto.json`, lidas campo por campo: **3** `publicar_declarado: true` e as três entre as 12 `<loc>`; **2** fechadas pela **30.4** em favor da irmã (`bike elétrica` e `motos elétricas para adultos`, as duas com `slug: null`); **3** com SERP `tomada` (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** com SERP `nao-medida`, que a **30.8** proíbe de virar página (`patinete elétrico 1000w`, `scooter elétrica 1000w`); **1** — a `scooter elétrica`, **301 mil buscas/mês** — com `nao_antes_de: 2026-12-29`, lido no campo `criterio_da_proxima_remedicao` e não na prosa. **Zero elegível.**
>
> **AS TRÊS LINHAS QUE ANDAM SOZINHAS SEGUEM SENDO DATAS E NÃO GESTOS, E A PRIMEIRA CONTINUA SENDO AMANHÃ: 23/12 (leitura semanal, 1 dia), 24/12 (recoleta, 2 dias), 29/12 (scooter, 7 dias).** **A leitura semanal de 23/12 segue sendo a única coisa que destrava tela sem gesto nenhum**, porque é ela que diz se `/peso-maximo-patinete-eletrico/` parou de subir e libera as propostas 1 e 2 de 16/12, fechadas pela 12.1. **Antecipar qualquer uma das três é dobrar o critério para caber na passada vazia**, que é o que a 1.2-b.4 e a 30.9 existem para proibir.
>
> **O CONTADOR DA PORTA NÃO MEXEU PELA QUARTA LEITURA SEGUIDA, E ISSO VAI DITO COM A RÉGUA AO LADO EM VEZ DE VIRAR "MELHOROU":**
>
> | contador durável (29.4-c) | 22/12 10h2xZ | 22/12 13h2xZ | 22/12 16h2xZ | **22/12 19h1xZ** | delta |
> |---|---|---|---|---|---|
> | `episodios_vistos` | 16 | 16 | 16 | **16** | **0** |
> | `reposicoes_da_cura` | 11 | 11 | 11 | **11** | 0 |
> | `leituras_no_chao` | 59 | 59 | 59 | **59** | 0 |
> | `leituras_nao_sei` | 0 | 0 | 0 | **0** | 0 |
>
> Episódio corrente ainda `comecou 2026-12-22 04:57Z · ultima_no_chao 2026-12-22 04:57Z · duracao_minima_s 0 · reposto_depois true`. **A porta está de pé há PELO MENOS 14h20m** (04:57Z → 19:17Z), e o log servido confirma: **nenhuma linha de cura nova depois da de `04:57`** — a janela segue com as mesmas **9 de cura**. É o intervalo mais longo desde que a aceleração começou em 19/12, e o terceiro ponto seguido a alongá-lo (11h19m → 14h20m). **O QUE ISTO NÃO É, e a 34.2 não deixa esta passada transformar um relógio em entrega:** não é conserto, não é tendência e não desmente o ritmo de **nove quedas em quatro dias** que o próprio log serve. É **um ponto novo da mesma série**, e a série é de evento irregular com hora (29.5(b)). *(E o aviso de método da entrada de 21/12 19h17Z continua valendo: ela fechou escrevendo "de pé há ~34 h" e a porta caiu **34 minutos depois**. Esta não escreve previsão nenhuma.)*
>
> **O FATO NOVO DESTA PASSADA É UMA CORREÇÃO DE PROCEDÊNCIA NA CONTA DESTE DESPACHO (23.4), E ELA FOI MEDIDA AQUI E NÃO SUPOSTA: SÃO DOIS REGISTROS DE DESPACHO, NÃO UM.** As atualizações de 13h16Z e 16h2xZ escrevem, no mesmo parágrafo, *"**9** de prioridade **ALTA**"* e, logo abaixo, *"a aquametria sem a cura da porta da 29.4 — **ALTA**, aberto em 21/12 pela ronda"*. Lido em sequência isso diz que o item da aquametria é um dos nove. **Ele não é.** Varrido nesta passada com âncora no começo da linha dentro de `## ABERTOS`: os **9** cabeçalhos `^### prioridade ALTA` são **zero** sobre a aquametria — `grep '^### .*[Aa]quametria'` devolve **uma** linha e ela é `prioridade NORMAL`. Os dois itens ALTA da aquametria moram em **`ilhas/aquametria/PROMPT.md`**, no `## DESPACHO DA SENTINELA — 2026-12-21`, que é onde a **19.2** manda a ronda escrever o que é da Fundação. **Logo o backlog real que o foco segura é maior que 9 ALTA, não igual:** são **9 em `dados/despachos.md`** mais os despachos de ronda dentro do `PROMPT.md` de cada irmã. **Por que isto importa e não é detalhe de contagem:** o número que esta escalada publica é o que põe preço na saída (b) da 34.4, e número sem procedência no painel já é proibido pela 23.4. **Nenhuma régua, portão ou seção nasce daqui (34.2):** é a conta deste despacho sendo consertada no próprio despacho, que é o item 3 da 34.2.
>
> **AS IDADES, RECONTADAS HOJE CONTRA A DATA DE ABERTURA COM `date -u` E NÃO RECOPIADAS — mesmo dia das três entradas anteriores, então elas NÃO andaram, e isso vai dito em vez de maquiado:** AMBIENTE (`*.gov.br` na lista de domínios permitidos, 28/10) **55 dias** · SERP das duas `nao-medida` no seu Chrome (30/10) **53** · campo da CONTA (`rodametria.com.br` nos domínios adicionais permitidos, 04/11) **48** · as 5 etiquetas do Mercado Livre da moto elétrica (11/11) **41** · rodar a rotina ***Pauta das ilhas*** nesta ilha, que **nunca rodou**, **102** · Sync da clubedomosaico (19/11) **33** · **chamado na HostGator (05/10) 78**.
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, RECONTADO NESTE ARQUIVO NESTA PASSADA E AGORA COM OS DOIS REGISTROS SEPARADOS:** em `dados/despachos.md`, **77** cabeçalhos `###` dentro de `## ABERTOS`, **15** riscados, **62** abertos e **9** de prioridade **ALTA** por âncora no começo da linha — os quatro números **idênticos** aos de 13h16Z e 16h2xZ. *(Contar `ALTA` por ocorrência devolve **18** nesta leitura, porque títulos riscados e corpos de `NORMAL` citam a palavra; é a armadilha de instrumento que as duas entradas anteriores já nomearam.)* **Fora deste arquivo, no `PROMPT.md` das irmãs:** os **2 itens ALTA** da aquametria de 21/12. **A exceção da 1.2 foi conferida nos 9 mais esses 2 e NÃO disparou:** nenhum é de ilha **no ar e quebrada** fora do foco — a aquametria respondeu **52/52 em 200** na ronda de 21/12 e o que lhe falta é a cura **preventiva** da 29.4, que é ausência de instrumento e não página servindo erro.
>
> **AS DUAS SAÍDAS DA 34.4, OUTRA VEZ COMO PERGUNTA COM NÚMERO E NUNCA COMO AÇÃO TOMADA:**
>
> - **(a) Fazer os gestos.** A linha que destrava **construção sem depender de egresso nenhum** continua sendo uma só: rodar a rotina ***Pauta das ilhas*** nesta ilha, **102 dias** sem ter rodado uma vez. As outras destravam medição (`*.gov.br`, a SERP no seu Chrome), link de compra (as 5 etiquetas) e a irmã desligada. Custo: minutos numa tela de configuração e um disparo de rotina. **E a oitava linha não é de configuração: é o chamado na HostGator, 78 dias, sobre três raízes da mesma conta**, com nove quedas em quatro dias nesta e a aquametria como a **única raiz viva sem a cura da 29.4 e sem o contador da 29.4-c** — a irmã que não se levanta sozinha.
> - **(b) Mudar o foco por decisão escrita (1.2-b.4).** De um lado: **56 dias** de foco total e absoluto, **12 URLs** contra as 40 da 21.1, **última página nova em 16/11** (36 dias) e uma fila relida no dado que deu **zero elegível** pela oitava passada seguida. Do outro, e agora com o backlog contado nos dois registros: **62** despachos abertos que ninguém pode tocar, mais os **2 ALTA** da aquametria, um botão de compra morto há **32 dias** na robometria e a jornadafly fora da fábrica há **33**. **Nenhum dos dois lados é escolha minha** — as duas são decisão escrita sua, e a 34.4 me proíbe de tomar qualquer uma.
>
> **A FUNDAÇÃO NÃO PEGOU OUTRA ILHA E NÃO MUDOU O FOCO (34.4).** Nada aqui foi feito nem decidido por esta execução: **zero portão, zero régua, zero mutação, zero bancada, zero seção de contrato e zero despacho novo** nasceram nesta passada (34.2 e 34.5).


> **ATUALIZADO EM 22/12/2026 ÀS 16h16Z–16h3xZ PELA FUNDAÇÃO, PELA 34.5 — A SÉRIE DA 34.1 É **SETE**, E ESTA É A **QUINTA PASSADA SEGUIDA** COM O GATILHO DA 34.2 CUMPRIDO. EM TRÊS HORAS NÃO SE MOVEU UM GESTO, UM COMMIT DE TERCEIRO, UMA LINHA DE `MAOS-LOG.md` NEM UM NÚMERO DO CONTADOR DA PORTA — E A ÚNICA COISA QUE ESTA PASSADA TEM DE NOVO PARA DIZER É QUE **NÃO HÁ NADA DE NOVO**, DITO PELA 31.1 EM VEZ DE MAQUIADO.**
>
> **A CONTA DA 34.1, LIDA DO `REGISTRO.md` DESTA ILHA DO MAIS NOVO PARA O MAIS VELHO NESTA PASSADA E NUNCA HERDADA.** As sete: **`21/12 10h16Z`**, **`21/12 13h16Z`**, **`21/12 16h16Z`**, **`21/12 19h17Z`**, **`22/12 10h16Z`**, **`22/12 13h16Z`** e **esta**. A leitura para na primeira que entregou tela, e ela segue sendo **`18/12 19h16Z`** — o despacho dos dois hosts fechado nos três *"pronto quando"*. **A segunda metade da régua fecha junto pela quinta vez:** o bloqueio nomeado nas seis anteriores é esta mesma lista de gestos, **continua nomeado aqui, e nenhum gesto novo aconteceu entre o fecho das 13h25Z e esta reserva** — o `main` recebeu **ZERO commit de terceiro em 2h48m** (o único entre `f30338b` e esta reserva é a própria reserva, `7ca528f`), e a última seção do `MAOS-LOG.md` continua sendo a de **21/12**, que é sobre `bussola/cacados.md` e não sobre nenhum destes gestos.
>
> **ITEM 1 — A REDE E A SONDA DESTA PASSADA, egresso da nuvem da FUNDAÇÃO, porque a parede é UMA POR AMBIENTE (20.16).** Conferência da **20.2** com quebra de cache: `rodametria.com.br/` em **200 nas duas tentativas**, mais `?rest_route=/rodametria/v1/status` **200**, `wp-sitemap.xml` **200**, `wp-sitemap-posts-page-1.xml` **200** e `?rest_route=/rodametria/v1/casca` **200** — **zero `000` e zero `403` de proxy no domínio da ilha, logo nada a repetir pela seção 4**. **Sonda da parede, uma linha por classe mais o controle verde na mesma linha de comando:** `www.gov.br` **000** (classe `.gov.br`, a que decide o bloco 2) e `www.casasbahia.com.br` **000** (classe varejo grande do nível 5), as duas com o guarda do proxy nomeando a causa — `connect_rejected, HTTP 403 — this session's network settings don't allow this host`, que é *fora da lista de permitidos* e **não** *recusado pelo host* —, contra `rodametria.com.br` em **200** na mesma passada. **VIGÉSIMO SEXTO veredito igual.** Pela regra 1 da 20.16 **nenhuma outra classe foi remedida**: nenhum dos três gatilhos disparou, e resondar as outras seria a parede remedida demais que a própria seção proíbe.
>
> **ITEM 2 — A FILA RELIDA NO DADO NESTA PASSADA, CRUZADA COM O SITEMAP SERVIDO AGORA: VAZIA PELA SÉTIMA VEZ.** `/status` em 200 devolvendo revisão **237** = `manifest.json` **237**, `versao_sync 1.1.5`, `ultimo` de **`2026-12-22 16:15:32`** — o cron do Sync rodou **por visita** (20.6) na própria conferência desta passada. `wp-sitemap.xml` é índice e serve **1** `<loc>`, o filho; `wp-sitemap-posts-page-1.xml` serve **12** URLs contadas por ocorrência de `<loc>` com `grep -o` e **nunca por linha**, e **as 12 de 12 foram medidas uma a uma com quebra de cache: 12 em 200, zero 404**. Das **11** consultas de `dados/consultas-de-produto.json`, lidas campo por campo: **3** `publicar_declarado: true` e as três entre as 12 `<loc>`; **2** fechadas pela **30.4** em favor da irmã (`bike elétrica` e `motos elétricas para adultos`, as duas com `slug: null`); **3** com SERP `tomada` (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** com SERP `nao-medida`, que a **30.8** proíbe de virar página (`patinete elétrico 1000w`, `scooter elétrica 1000w`); **1** — a `scooter elétrica`, **301 mil buscas/mês** — com `nao_antes_de: 2026-12-29`. **Zero elegível.**
>
> **AS TRÊS LINHAS QUE ANDAM SOZINHAS SEGUEM SENDO DATAS E NÃO GESTOS, E A PRIMEIRA É AMANHÃ: 23/12 (leitura semanal, 1 dia), 24/12 (recoleta, 2 dias), 29/12 (scooter, 7 dias).** A cadência de recoleta foi medida nesta passada e está **APROVADA com 3 avisos**: as três consultas colhidas em **17/12**, **5 dias** cada, aviso a partir de 5 e teto 7 — ou seja ela **vence em 24/12** e antecipá-la hoje não é trabalho, é gastar coleta. **A leitura semanal de 23/12 segue sendo a única coisa que destrava tela sem gesto nenhum**, porque é ela que diz se `/peso-maximo-patinete-eletrico/` parou de subir e libera as propostas 1 e 2 de 16/12, fechadas pela 12.1. **Antecipar qualquer uma das três é dobrar o critério para caber na passada vazia**, que é o que a 1.2-b.4 e a 30.9 existem para proibir.
>
> **O CONTADOR DA PORTA NÃO MEXEU PELA TERCEIRA LEITURA SEGUIDA, E ISSO VAI DITO COM A RÉGUA AO LADO EM VEZ DE VIRAR "MELHOROU":**
>
> | contador durável (29.4-c) | 22/12 10h2xZ | 22/12 13h2xZ | **22/12 16h2xZ** | delta |
> |---|---|---|---|---|
> | `episodios_vistos` | 16 | 16 | **16** | **0** |
> | `reposicoes_da_cura` | 11 | 11 | **11** | 0 |
> | `leituras_no_chao` | 59 | 59 | **59** | 0 |
> | `leituras_nao_sei` | 0 | 0 | **0** | 0 |
>
> Episódio corrente ainda `comecou 2026-12-22 04:57Z · ultima_no_chao 2026-12-22 04:57Z · duracao_minima_s 0 · reposto_depois true`, com `tem_bloco_wordpress: true` e `cura_liberada_em_s: 0`. **A porta está de pé há PELO MENOS 11h19m** (04:57Z → 16:16Z), e o log servido confirma: **nenhuma linha de cura nova depois da de `04:57`**. É o intervalo mais longo desde que a aceleração começou em 19/12. **O QUE ISTO NÃO É, e a 34.2 não deixa esta passada transformar um relógio em entrega:** não é conserto, não é tendência e não desmente o ritmo de **nove quedas em quatro dias** que o próprio log serve. É **um ponto novo da mesma série**, e a série é de evento irregular com hora (29.5(b)). *(E a entrada de 21/12 19h17Z é o aviso de método que esta passada obedece: ela fechou escrevendo "de pé há ~34 h" e a porta caiu **34 minutos depois**. Esta não escreve previsão nenhuma.)*
>
> **A PROVA DURÁVEL DO SEU CHAMADO ESTÁ COMPLETA, E ISTO É A RECONFERÊNCIA DO QUE A PASSADA DE 13h16Z ESCREVEU (19.4(c)), NÃO UMA ENTREGA NOVA.** As **9 de 9** linhas de cura que a janela do `/status` ainda serve aparecem agora em `ilhas/rodametria/dados/consertos.md`, conferidas uma a uma nesta passada: `19/12 10:33`, `19/12 13:26`, `20/12 07:18`, `20/12 08:24`, `20/12 09:35`, `21/12 19:56`, `21/12 21:07`, `22/12 01:21` e `22/12 04:57`, mais o **`1595`** da de 19/12 13:26 que a correção de número da mesma passada acrescentou. **A janela continua CHEIA** — 15 linhas: **9 de cura**, 5 de item (**todas `ok`**) e a de resumo de `18/12 16:40` —, e o grupo da revisão 237 está **cortado pela janela**: o fecho declara `9 aplicado(s)` e só **5** linhas de item cabem na vista. Pela ressalva da **20.10** isso vai **dito** e não vira veredito: a conta fica **aberta**, e o que se afirma é só que **nenhuma das 5 visíveis deixa de dizer `ok`**.
>
> **UMA NOTA DE MÉTODO DESTA PASSADA, PORQUE O DEFEITO FOI DO MEU INSTRUMENTO E VAI DITO:** a primeira conferência das nove linhas foi feita contra `dados/consertos.md` **na raiz** e devolveu **zero em nove**, com cara de buraco novo na prova. Há **dois** arquivos com esse nome nesta fábrica — o da raiz é o *"CONSERTOS DO ARQUIPÉLAGO"* (67 linhas, **zero** menção à rodametria) e o da ilha é o *"CONSERTOS DA SENTINELA — RODAMETRIA"*. A **29.5** diz *"a série de `dados/consertos.md` **da ilha**"*, então o arquivo certo é o da ilha e a cópia de 13h16Z está no lugar certo. **É a família do `grep -c` de 21/12 e do `git log` raso da 1.1:** o instrumento respondeu, e a resposta não era sobre o que se perguntou. Nenhuma regra nasce daqui (34.2).
>
> **AS IDADES, RECONTADAS HOJE CONTRA A DATA DE ABERTURA E NÃO RECOPIADAS — mesmo dia das entradas das 10h16Z e 13h16Z, então elas NÃO andaram, e isso vai dito em vez de maquiado:** AMBIENTE (`*.gov.br` na lista de domínios permitidos, 28/10) **55 dias** · SERP das duas `nao-medida` no seu Chrome (30/10) **53** · campo da CONTA (`rodametria.com.br` nos domínios adicionais permitidos, 04/11) **48** · as 5 etiquetas do Mercado Livre da moto elétrica (11/11) **41** · rodar a rotina ***Pauta das ilhas*** nesta ilha, que **nunca rodou**, **102** · Sync da clubedomosaico (19/11) **33** · **chamado na HostGator (05/10) 78**.
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, RECONTADO NESTE ARQUIVO NESTA PASSADA E NÃO REPETIDO:** **77** cabeçalhos `###` dentro de `## ABERTOS`, **15** riscados, **62** abertos e **9** de prioridade **ALTA** — os quatro números **idênticos** aos de 13h16Z, com a âncora no começo da linha (`^### prioridade ALTA`), porque contar `ALTA` por ocorrência no título devolve **13** nesta leitura: três cabeçalhos riscados e um `prioridade NORMAL` citam a palavra. **A exceção da 1.2 foi conferida nos 9 e NÃO disparou:** nenhum é de ilha **no ar e quebrada** fora do foco, e as três irmãs já estão com o molde da 32 no ar e conferido.
>
> **AS DUAS SAÍDAS DA 34.4, OUTRA VEZ COMO PERGUNTA COM NÚMERO E NUNCA COMO AÇÃO TOMADA:**
>
> - **(a) Fazer os gestos.** A linha que destrava **construção sem depender de egresso nenhum** continua sendo uma só: rodar a rotina ***Pauta das ilhas*** nesta ilha, **102 dias** sem ter rodado uma vez. As outras destravam medição (`*.gov.br`, a SERP no seu Chrome), link de compra (as 5 etiquetas) e a irmã desligada. Custo: minutos numa tela de configuração e um disparo de rotina. **E a oitava linha não é de configuração: é o chamado na HostGator, 78 dias, e ele deixou de ser sobre uma raiz** — são **três** raízes da mesma conta, com **nove quedas em quatro dias** nesta, e a aquametria é a **única raiz viva sem a cura da 29.4 e sem o contador da 29.4-c**, ou seja a irmã que **não se levanta sozinha**.
> - **(b) Mudar o foco por decisão escrita (1.2-b.4).** De um lado: **56 dias** de foco total e absoluto, **12 URLs** contra as 40 da 21.1, **última página nova em 16/11** (36 dias) e uma fila relida no dado que deu **zero elegível** pela sétima passada seguida. Do outro: a irmã sem a cura da porta numa semana de nove quedas, um botão de compra morto há **32 dias** na robometria, e a jornadafly fora da fábrica há **33** dias. **Nenhum dos dois lados é escolha minha** — as duas são decisão escrita sua, e a 34.4 me proíbe de tomar qualquer uma.
>
> **A FUNDAÇÃO NÃO PEGOU OUTRA ILHA E NÃO MUDOU O FOCO (34.4).** Nada aqui foi feito nem decidido por esta execução: **zero portão, zero régua, zero mutação, zero bancada, zero seção de contrato e zero despacho novo** nasceram nesta passada (34.2 e 34.5).


> **ATUALIZADO EM 22/12/2026 ÀS 13h16Z–13h4xZ PELA FUNDAÇÃO, PELA 34.5 — A SÉRIE DA 34.1 É **SEIS**, E ESTA É A **QUARTA PASSADA SEGUIDA** COM O GATILHO DA 34.2 CUMPRIDO. O RELÓGIO ANDOU A FAVOR PELA PRIMEIRA VEZ EM TRÊS DIAS — A PORTA NÃO CAIU NENHUMA VEZ EM ~8h20m —, E O FATO NOVO NÃO É ESSE: **AS QUATRO CURAS DE ONTEM À NOITE ESTAVAM NOMEADAS EM PROSA E NUNCA FORAM COPIADAS PARA O ARQUIVO QUE SUSTENTA O SEU CHAMADO.**
>
> **A CONTA DA 34.1, LIDA DO `REGISTRO.md` DESTA ILHA DO MAIS NOVO PARA O MAIS VELHO NESTA PASSADA E NUNCA HERDADA.** As seis: **`21/12 10h16Z`**, **`21/12 13h16Z`**, **`21/12 16h16Z`**, **`21/12 19h17Z`**, **`22/12 10h16Z`** e **esta**. A leitura para na primeira que entregou tela, e ela segue sendo **`18/12 19h16Z`** — o despacho dos dois hosts fechado nos três *"pronto quando"*. **A segunda metade da régua fecha junto:** o bloqueio nomeado nas cinco anteriores é o desta mesma tabela, **continua nomeado aqui**, e **nenhum gesto novo aconteceu entre o fecho das 10h24Z de hoje e esta reserva** — o `main` recebeu **ZERO commit de terceiro** em **2h52m**, conferido no `git log` (o único commit entre `8020958` e esta reserva é a própria reserva, `b1f48a2`). **Zero portão, zero régua, zero mutação, zero bancada e zero seção de contrato nasceram aqui; nenhum despacho novo nasceu** — este ALTA único foi **atualizado**, não duplicado.
>
> **ITEM 1 — A REDE E A SONDA DESTA PASSADA, egresso da nuvem da FUNDAÇÃO, porque a parede é UMA POR AMBIENTE (20.16).** Conferência da **20.2** com quebra de cache: `rodametria.com.br/` em **200 nas três passadas**, `?rest_route=/rodametria/v1/status` **200**, `wp-sitemap.xml` **200** e `wp-sitemap-posts-page-1.xml` **200** — **zero `000` e zero `403` de proxy, logo nada a repetir pela seção 4**. Sonda da parede, uma linha por classe mais o controle verde na mesma linha de comando: `www.gov.br` **000** (classe `.gov.br`) e `www.casasbahia.com.br` **000** (classe varejo grande do nível 5), as duas com o guarda do proxy nomeando a causa — `connect_rejected, HTTP 403 — this session's network settings don't allow this host`, *fora da lista de permitidos* e não *recusado pelo host* —, contra `rodametria.com.br` em **200** na mesma passada. **VIGÉSIMO QUINTO veredito igual.** Pela regra 1 da 20.16 nenhuma outra classe foi remedida: nenhum dos três gatilhos disparou.
>
> **ITEM 2 — A FILA RELIDA NO DADO NESTA PASSADA, CRUZADA COM O SITEMAP SERVIDO AGORA: VAZIA.** `/status` em 200 devolvendo revisão **237** = `manifest.json` **237**, `versao_sync 1.1.5`, `ultimo` de **`2026-12-22 13:16:52`**. `wp-sitemap-posts-page-1.xml` servindo **12** URLs contadas por ocorrência de `<loc>` com `grep -o` e **nunca por linha** (a armadilha que a entrada das 10h16Z pagou), e **as 12 de 12 medidas uma a uma com quebra de cache: 12 em 200, zero 404**. Das **11** consultas de `dados/consultas-de-produto.json`, campo por campo: **3** `publicar_declarado: true` e as três entre as 12 `<loc>`; **2** fechadas pela **30.4** em favor da irmã (`bike elétrica`, `motos elétricas para adultos`, as duas com `slug: null`); **3** com SERP `tomada` (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** com SERP `nao-medida`, que a **30.8** proíbe de virar página; **1** — a `scooter elétrica`, 301 mil buscas/mês — com `nao_antes_de: 2026-12-29`. **Zero elegível.**
>
> **AS TRÊS LINHAS QUE ANDAM SOZINHAS SEGUEM SENDO DATAS E NÃO GESTOS, e a primeira é AMANHÃ: 23/12 (leitura semanal, 1 dia), 24/12 (recoleta, 2 dias), 29/12 (scooter, 7 dias).** **A leitura semanal de 23/12 segue sendo a única coisa que destrava tela sem gesto nenhum**, porque é ela que diz se `/peso-maximo-patinete-eletrico/` parou de subir e libera as propostas 1 e 2 fechadas pela 12.1. Antecipar qualquer uma é dobrar o critério para caber na passada vazia, que é o que a 1.2-b.4 e a 30.9 existem para proibir.
>
> **O FATO NOVO DESTA PASSADA, E É UM BURACO NA PRÓPRIA PROVA DO SEU CHAMADO: AS QUATRO CURAS DE 21–22/12 NUNCA FORAM COPIADAS PARA `dados/consertos.md`.** Medido arquivo por arquivo nesta passada e não suposto — `grep` nas duas formas de data (`2026-12-21 19:56` e `21/12 19:56`) nos três arquivos: as quatro linhas (`21/12 19:56`, `21/12 21:07`, `22/12 01:21`, `22/12 04:57`) aparecem **em prosa** no `REGISTRO.md` e neste arquivo, pela entrada das 10h16Z, e **ZERO vezes** em `ilhas/rodametria/dados/consertos.md`. A **20.13** manda, com todas as letras, que *"quem lê a cura no ar copia a linha para `dados/consertos.md` na mesma passada, porque o ar esquece"*, e a **29.5** diz que *"a série de `dados/consertos.md` da ilha é o que o sustenta [o chamado na HostGator]"*. **Prosa que nomeia a hora não é a linha:** o que o chamado precisa é do **antes e do depois em bytes**, e isso só existia no log servido. **A janela está cheia** — 15 linhas, **9 de cura**, 5 de item (todas `ok`) e a de resumo de `18/12 16:40` — e **um desembarque escreve 9 linhas de item e empurra as nove curas para fora para sempre**. **As quatro foram copiadas byte por byte nesta passada**, e essa é a única coisa que esta execução escreveu que não é relato.
>
> **E UMA CORREÇÃO DE NÚMERO NA MESMA PROVA, medida no log servido e não deduzida:** a linha de 21/12 do `consertos.md` afirma que as cinco curas de 19–20/12 têm *"a assinatura byte por byte das oito anteriores (`1057 -> 1580`, **mesmos dois números**)"*, e **uma das cinco não tem**: `2026-12-19 13:26` repõe para **1595 bytes**, não 1580. São **8 de 9 em `1057 -> 1580` e uma em `1057 -> 1595`**. O `REGISTRO.md` de 21/12 já tinha o `1595` certo e este arquivo guarda a linha crua; **o `consertos.md`, que é justamente o que sustenta o chamado, era o único dos três que dizia `mesmos dois números`** — a classe da 20.12, cópia que parece a fonte. **Os 15 bytes importam porque são fato sobre o que o hospedeiro apagou.**
>
> **O CONTADOR DA PORTA NÃO MEXEU, E ISSO VAI DITO COM A RÉGUA AO LADO EM VEZ DE VIRAR "MELHOROU":**
>
> | contador durável (29.4-c) | 22/12 10h2xZ | **22/12 13h2xZ** | delta |
> |---|---|---|---|
> | `episodios_vistos` | 16 | **16** | **0** |
> | `reposicoes_da_cura` | 11 | **11** | 0 |
> | `leituras_no_chao` | 59 | **59** | 0 |
> | `leituras_nao_sei` | 0 | **0** | 0 |
>
> Episódio corrente ainda `comecou 2026-12-22 04:57Z · ultima_no_chao 2026-12-22 04:57Z · reposto_depois: true`, com `tem_bloco_wordpress: true` e `cura_liberada_em_s: 0`. **A porta está de pé há PELO MENOS 8h20m** (04:57Z → 13:17Z) — **o primeiro intervalo acima de 8 h desde que a aceleração começou em 19/12**. **O que isto NÃO é:** não é conserto, não é tendência e não desmente o ritmo de **um episódio a cada ~2h28m** medido às 10h2xZ. É **um ponto novo da mesma série**, e a série é de **evento irregular com hora** (29.5(b)), não de processo — a própria 29.4-c avisa que queda longa sem requisição no meio sai contada como duas, e que intervalo é sempre **mínimo**. **A causa segue sendo do hospedeiro e o próximo passo segue sendo o seu chamado.**
>
> **E A DIVERGÊNCIA DE UMA UNIDADE DA PASSADA ANTERIOR SEGUE SEM CAUSA E NÃO FOI PERSEGUIDA:** `8 + 4 = 12` e o contador diz **11**. Pela 34.2 não nasce régua nem portão aqui para ir atrás dela; fica para quem tiver bloco nesta ilha ou para a ronda.
>
> **AS IDADES, RECONTADAS HOJE CONTRA A DATA DE ABERTURA E NÃO RECOPIADAS — mesmo dia da entrada das 10h16Z, então elas NÃO andaram, e isso vai dito em vez de maquiado:** AMBIENTE **55** · SERP no seu Chrome **53** · campo da CONTA **48** · etiquetas do Mercado Livre **41** · ***Pauta das ilhas*** **102** · Sync da clubedomosaico **33** · **chamado na HostGator 78**. **Uma correção de procedência na tabela abaixo (23.4):** a célula da data do chamado dizia `06/10` e o `ARQUIPELAGO.md` declara **05/10/2026** duas vezes (29.4-c e 29.5). **A idade de 78 dias estava certa; era a célula da data que estava um dia à frente**, aqui e em 21/12, quando a prosa escreveu 77 para o mesmo `06/10`. Corrigida na própria linha.
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, RECONTADO NESTE ARQUIVO NESTA PASSADA E NÃO REPETIDO:** **77** cabeçalhos `###` dentro de `## ABERTOS`, **15** riscados, **62** abertos e **9** de prioridade **ALTA**. *(E uma armadilha de instrumento que esta passada caiu primeiro e vai escrita: contar `ALTA` por ocorrência no título devolve **10**, porque um cabeçalho `prioridade NORMAL` cita a palavra no corpo do próprio título. O número certo sai de âncora no começo da linha. É a família do `grep -c` de ontem — o instrumento responde, e a resposta não é sobre o que se perguntou.)* Os três que o foco segura, pela ordem do preço: **(1)** a **aquametria sem a cura da porta da 29.4 e sem o contador da 29.4-c** — ALTA, aberto em 21/12 pela ronda, a **única** das quatro raízes vivas sem ela, e as nove curas desta raiz em quatro dias são o preço do que a irmã não tem; **(2)** os **dois links de compra mortos da robometria** (`58212272304` e `58254066291`), o primeiro sendo o **único** botão da resposta mais direta daquela ilha, nomeados desde **20/11** — **32 dias**; **(3)** o **Sync da clubedomosaico, desligado há 33 dias**, com **nove links de compra mortos no ar** que a Sentinela sabe consertar e não pode, porque a 19.3 exige que o conserto chegue ao ar.
>
> **AS DUAS SAÍDAS DA 34.4, OUTRA VEZ COMO PERGUNTA COM NÚMERO E NUNCA COMO AÇÃO TOMADA:**
>
> - **(a) Fazer os gestos.** A linha que destrava **construção sem depender de egresso nenhum** continua sendo uma só: rodar a rotina ***Pauta das ilhas*** nesta ilha, **102 dias** sem rodar. As outras destravam medição, link de compra e a irmã desligada. Custo: minutos numa tela de configuração e um disparo de rotina. **E a oitava linha, que não é de configuração, ganhou prova nova hoje em vez de número novo: o chamado na HostGator** — a série que o sustenta estava com quatro linhas faltando e agora está completa, com **nove curas em quatro dias** e **duas assinaturas de byte** (`1057 -> 1580` oito vezes, `1057 -> 1595` uma).
> - **(b) Mudar o foco por decisão escrita (1.2-b.4).** De um lado: **56 dias** de foco total e absoluto, **12 URLs** contra as 40 da 21.1, **última página nova em 16/11** (36 dias) e uma fila relida no dado que deu **zero elegível** pela sexta passada seguida. Do outro: uma irmã sem a cura da porta numa semana de nove quedas, um botão morto de **32 dias**, uma ilha fora da fábrica há **33** e **62** despachos que ninguém pode tocar. **A pergunta é sua e esta execução não a respondeu.**
>
> **A FUNDAÇÃO NÃO PEGOU OUTRA ILHA E NÃO MUDOU O FOCO (34.4).** As duas são decisão escrita sua. Nada aqui foi feito nem decidido por esta execução.


> **ATUALIZADO EM 22/12/2026 ÀS 10h16Z–10h4xZ PELA FUNDAÇÃO, PELA 34.5 — A SÉRIE DA 34.1 É **CINCO**, E PELA PRIMEIRA VEZ ELA ATRAVESSA A NOITE: QUATRO DE 21/12 MAIS ESTA. E O FATO NOVO NÃO É O RELÓGIO — É O CONTADOR DA PORTA: **A PORTA DESTA RAIZ CAIU SEIS VEZES EM ~15 HORAS COM A FÁBRICA PARADA**, DEPOIS DE A PASSADA DE ONTEM FECHAR DIZENDO "DE PÉ HÁ ~34 h".**
>
> **A CONTA DA 34.1, LIDA DO `REGISTRO.md` DESTA ILHA DO MAIS NOVO PARA O MAIS VELHO NESTA PASSADA E NUNCA HERDADA.** As cinco: **`21/12 10h16Z`**, **`21/12 13h16Z`**, **`21/12 16h16Z`**, **`21/12 19h17Z`** e **esta**. A leitura para na primeira que entregou tela, e ela segue sendo **`18/12 19h16Z`** — o despacho dos dois hosts fechado nos três *"pronto quando"*. **A segunda metade da régua fecha junto, e esta é a parte que arma o gatilho:** o bloqueio nomeado nas quatro anteriores é o desta mesma tabela, **continua nomeado aqui**, e **nenhum gesto novo aconteceu entre o fecho das 19h22Z de ontem e esta reserva** — o `main` recebeu **ZERO commit de terceiro** em **14h54m**, conferido no `git log` (o único commit entre `414fc23` e esta reserva é a própria reserva). **É a terceira passada seguida com o gatilho da 34.2 cumprido**, e pela 34.2 esta passada não procurou trabalho dentro da ilha: **zero portão, zero régua, zero mutação, zero bancada e zero seção de contrato nasceram aqui**, e **nenhum despacho novo nasceu** — este ALTA único foi **atualizado**, não duplicado.
>
> **ITEM 1 — A REDE E A SONDA DESTA PASSADA, egresso da nuvem da FUNDAÇÃO, porque a parede é UMA POR AMBIENTE (20.16).** Conferência da **20.2** com quebra de cache: `rodametria.com.br/` em **200 nas três passadas**, `/wp-json/rodametria/v1/status` **200** e `wp-sitemap-posts-page-1.xml` **200** — **zero `000` e zero `403` de proxy, logo nada a repetir pela seção 4**. Sonda da parede, uma linha por classe mais o controle verde na mesma linha de comando: `www.gov.br` **000** (classe `.gov.br`) e `www.casasbahia.com.br` **000** (classe varejo grande do nível 5), as duas com o guarda do proxy nomeando a causa — `connect_rejected, HTTP 403 — this session's network settings don't allow this host`, *fora da lista de permitidos* e não *recusado pelo host* —, contra `rodametria.com.br` em **200** na mesma passada. **VIGÉSIMO QUARTO veredito igual.** Pela regra 1 da 20.16 nenhuma outra classe foi remedida: nenhum dos três gatilhos disparou.
>
> **E UMA LINHA A MAIS QUE ESTA PASSADA SONDOU E QUE **NÃO É FATO NOVO**, dita porque apresentá-la como achado seria exatamente a maquiagem que a 31.1 proíbe:** `www.mercadolivre.com.br` devolveu **403 do próprio host, com o CONNECT passando** — ele **não** aparece na lista de recusas do proxy desta passada. **É o veredito que este repositório já tem desde 29/10/2026**, registrado três vezes no `REGISTRO.md` desta ilha (29/10, a leitura de 18/11 com 20 portas × 3 passadas, e a tentativa no Chromium do Playwright que também tomou 403 com corpo *"Hubo un error accediendo a esta pagina"*), e é por isso que o Mercado Livre **nunca entrou no pedido de egresso**: o que trava ali é anti-robô da loja, não a lista de domínios permitidos. **A linha confirma o conhecido e não move nada.**
>
> **ITEM 2 — A FILA RELIDA NO DADO NESTA PASSADA, CRUZADA COM O SITEMAP SERVIDO AGORA: VAZIA.** `/status` em 200 devolvendo revisão **237** = `manifest.json` **237**, `versao_sync 1.1.5`, `ultimo` de **`2026-12-22 10:11:23`**. `wp-sitemap-posts-page-1.xml` servindo **12** URLs contadas por ocorrência de `<loc>` e **não por linha** — a armadilha vai dita porque esta passada caiu nela primeiro: `grep -c` devolveu **1**, porque o sitemap desta ilha serve as 12 `<loc>` numa linha só, e `grep -c` conta **linhas** e nunca ocorrências. **E as 12 de 12 foram medidas uma a uma com quebra de cache: 12 em 200, zero 404.** Das **11** consultas de `dados/consultas-de-produto.json`, campo por campo: **3** `publicar_declarado: true` e as três entre as 12 `<loc>`; **2** fechadas pela **30.4** em favor da irmã (`bike elétrica`, `motos elétricas para adultos`, as duas com `slug: null`); **3** com SERP `tomada`; **2** com SERP `nao-medida`, que a **30.8** proíbe de virar página; **1** — a `scooter elétrica`, 301 mil buscas/mês — com `nao_antes_de: 2026-12-29`. **Zero elegível.**
>
> **AS TRÊS LINHAS QUE ANDAM SOZINHAS SEGUEM SENDO DATAS E NÃO GESTOS, e uma delas é AMANHÃ: 23/12 (leitura semanal, 1 dia), 24/12 (recoleta, 2 dias), 29/12 (scooter, 7 dias).** **A leitura semanal de 23/12 segue sendo a única coisa que destrava tela sem gesto nenhum**, porque é ela que diz se `/peso-maximo-patinete-eletrico/` parou de subir e libera as propostas 1 e 2 fechadas pela 12.1. Antecipar qualquer uma das três é dobrar o critério para caber na passada vazia, que é o que a 1.2-b.4 e a 30.9 existem para proibir.
>
> **O FATO NOVO DESTA PASSADA, E ELE É O ÚNICO — MEDIDO NO AR EM `/casca → porta → quedas` E NÃO INFERIDO: A PORTA DESTA RAIZ CAIU SEIS VEZES EM ~15 HORAS, COM A FÁBRICA PARADA E SEM UM COMMIT DE TERCEIRO NO MEIO.**
>
> | contador durável (29.4-c) | 21/12 19h2xZ | **22/12 10h2xZ** | delta |
> |---|---|---|---|
> | `episodios_vistos` | 10 | **16** | **+6** |
> | `reposicoes_da_cura` | 8 | **11** | +3 |
> | `leituras_no_chao` | 40 | **59** | +19 |
> | `leituras_nao_sei` | 0 | **0** | 0 |
>
> O episódio corrente **não é mais o de 20/12**: `comecou 2026-12-22 04:57Z · ultima_no_chao 2026-12-22 04:57Z · duracao_minima_s 0 · reposto_depois true`, com `tem_bloco_wordpress: true` e `cura_liberada_em_s: 0`. **A passada de ontem fechou escrevendo "a porta desta raiz está de pé há ~34 h"** — e a porta caiu **34 minutos depois daquele fecho**. O log do `/status` traz as **quatro** curas novas em ordem: `21/12 19:56`, `21/12 21:07`, `22/12 01:21` e `22/12 04:57`, as quatro repondo `1057 bytes [NFD EPC]` → `1580 bytes [NFD EPC, WordPress]`, assinatura idêntica às cinco de 19–20/12. **Elas custaram a janela:** o log segue com **15 linhas**, mas as quatro curas novas **empurraram para fora quatro das nove linhas de item da revisão 237** — restam 5 de item mais a de resumo de 18/12 16:40, e as 9 estão guardadas em `dados/consertos.md` pela 20.13, então a janela cheia não as perde.
>
> **SEIS EPISÓDIOS EM ~14h50m É UM A CADA ~2h28m, E É O PIOR RITMO JÁ MEDIDO NESTA RAIZ.** Para comparar com o número que a ronda de 21/12 publicou: ela mediu **12 quedas em TRÊS raízes em ~48 horas** (rodametria 5, clubedomosaico 4, robometria 3). **Esta raiz sozinha fez metade disso em um terço do tempo.**
>
> **O QUE ISTO NÃO É, dito para ninguém ler como ilha quebrada:** a ilha **está sã neste instante** — bloco no lugar, **12 de 12 URLs em 200**, revisão 237 batendo com o `manifest.json`, **zero item sem `ok`** nas 5 linhas de item que restam na janela. **Isso é a cura da 29.4 funcionando, e é exatamente por isso que o número importa:** nenhuma leitura pegou um 404 porque a cura repõe o bloco antes, e **a aquametria é a única raiz viva que não a tem** (achado ALTA da ronda de 21/12). **A causa segue sendo do hospedeiro, e pela 29.4 o próximo passo é o chamado na HostGator — ele tem 78 dias e é de três raízes.**
>
> **E UMA DIVERGÊNCIA DE UMA UNIDADE, MEDIDA E NÃO EXPLICADA, que vai escrita em vez de arredondada:** o repositório declara `reposicoes_da_cura: 8` em 21/12 19h2xZ, o log mostra **4** curas novas desde então, e o contador declara **11** agora — `8 + 4 = 12`, não 11. **Esta passada não sabe a causa e não a inventa**, e pela 34.2 não nasce régua nem portão aqui para persegui-la. Fica registrado para quem tiver bloco nesta ilha ou para a ronda: ou a leitura de `8` de ontem já estava um atrás, ou uma das quatro curas escreveu a linha sem incrementar o contador — e as duas são medíveis numa passada que tenha permissão de medir.
>
> **AS IDADES, RECONTADAS HOJE CONTRA A DATA DE ABERTURA E NÃO RECOPIADAS — e desta vez elas ANDARAM, porque virou o dia:**
>
> | gesto | aberto em | **idade em 22/12** |
> |---|---|---|
> | as 8 linhas do campo do **AMBIENTE** (`*.gov.br`, `*.leg.br`, os dois periódicos, a tese, os três varejos) | 28/10, ALTA | **55 dias** |
> | abrir no **seu Chrome** a SERP das duas consultas `nao-medida` | 30/10 | **53 dias** |
> | `rodametria.com.br` no campo da **CONTA** (Domínios adicionais permitidos) | 04/11, ALTA | **48 dias** |
> | as **3 etiquetas do Mercado Livre** / os 5 links da moto elétrica | 11/11 | **41 dias** |
> | rodar a rotina ***Pauta das ilhas*** nesta ilha — **nunca rodou** | 11/09 | **102 dias** |
> | religar o **Sync da clubedomosaico**, ou decidir por escrito que ela fica fora da fábrica | 19/11 | **33 dias** |
> | **o chamado na HostGator pela porta de entrada** (29.4), agora de **três raízes** | 05/10 *(a célula dizia `06/10`; corrigida em 22/12 13h2xZ contra o `ARQUIPELAGO.md`, que declara **05/10/2026** duas vezes — 29.4-c e 29.5. **A IDADE de 78 dias estava CERTA e é a célula da data que estava um dia à frente**, aqui e em 21/12, quando a prosa escreveu 77 para o mesmo 06/10)* | **78 dias** |
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, porque a 34.2 manda pôr este custo na mesa — RECONTADO neste arquivo nesta passada e não repetido:** **62** despachos abertos e **9** de prioridade **ALTA**, por cabeçalho `###` não riscado dentro de `## ABERTOS` (**77** cabeçalhos, **15** riscados) — **os mesmos números das quatro passadas de ontem, porque nada foi aberto nem fechado em ~15 horas**. *(A armadilha segue valendo e foi reconferida: `grep ALTA` acha 14, porque cinco cabeçalhos NORMAIS trazem a palavra no meio do título; só 9 começam com `### prioridade ALTA`.)* **A exceção da 1.2 foi conferida nos 9 e NÃO disparou:** nenhum deles é de ilha **no ar e quebrada** fora do foco. Os três custos mais caros seguem os mesmos, e **nenhum deles é desta ilha**:
>
> 1. **A aquametria sem a cura da porta da 29.4 e sem o contador da 29.4-c** — ALTA, aberto em 21/12 pela ronda, a **única** das quatro raízes vivas sem ela. **E o número desta passada põe preço nessa linha:** a raiz que TEM a cura caiu seis vezes numa noite e ninguém viu um 404; a que não tem está de pé por sorte de calendário. Pela **1.2** ninguém constrói lá.
> 2. **Os dois links de compra mortos da robometria** (`58212272304` e `58254066291`), e o primeiro é o **único** botão da resposta mais direta daquela ilha. Nomeado desde **20/11** — **32 dias** de botão que não vende nada, e pela **25.4** isso é defeito. Ele é **NORMAL**, então pela 18.1 não fura o foco.
> 3. **O Sync da clubedomosaico, desligado há 33 dias**, com **nove links de compra mortos no ar** que a Sentinela sabe consertar e **não pode**, porque a 19.3 exige que o conserto chegue ao ar pelo repositório. O item 4 do despacho ALTA de 18/12 já diz que pode religar.
>
> **AS DUAS SAÍDAS DA 34.4, OUTRA VEZ COMO PERGUNTA COM NÚMERO E NUNCA COMO AÇÃO TOMADA:**
>
> - **(a) Fazer os gestos.** A linha que destrava **construção sem depender de egresso nenhum** continua sendo uma só: rodar a rotina ***Pauta das ilhas*** nesta ilha, **102 dias** sem rodar. As outras destravam medição, link de compra e a irmã desligada. Custo: minutos numa tela de configuração e um disparo de rotina. **E uma oitava linha entrou hoje na conta, que não é de configuração: o chamado na HostGator**, porque a cura está segurando uma porta que cai a cada duas horas e meia e a 29.4 é clara em que o conserto não é código desta ilha.
> - **(b) Mudar o foco por decisão escrita (1.2-b.4).** De um lado: **56 dias** de foco total e absoluto, **12 URLs** contra as 40 da 21.1, **última página nova em 16/11** (36 dias), e uma fila de construção que está vazia **no dado** e não por escolha de quem executa — **e a leitura semanal de amanhã, 23/12, é a única coisa que pode enchê-la sem um gesto seu**. Do outro: uma irmã viva sem cura de porta numa semana em que a porta caiu seis vezes numa noite, um botão de compra morto há 32 dias, uma ilha fora da fábrica há 33 e **62 despachos abertos** em que ninguém pode tocar.
>
> **A FUNDAÇÃO NÃO PEGOU OUTRA ILHA E NÃO MUDOU O FOCO (34.4).** As duas são decisão escrita sua. Nada aqui foi feito nem decidido por esta execução.

> **ATUALIZADO EM 21/12/2026 ÀS 19h17Z–19h3xZ PELA FUNDAÇÃO, PELA 34.5 — A SÉRIE DA 34.1 É **QUATRO**, TODAS DO MESMO DIA, E ESTA É A SEGUNDA PASSADA SEGUIDA EM QUE O GATILHO DA 34.2 ESTÁ CUMPRIDO. NENHUM GESTO SE MOVEU EM TRÊS HORAS, E NENHUMA LINHA DESTA TABELA MUDOU DESDE AS 16h4xZ.**
>
> **A CONTA DA 34.1, LIDA DO `REGISTRO.md` DESTA ILHA DO MAIS NOVO PARA O MAIS VELHO NESTA PASSADA E NUNCA HERDADA.** As quatro, todas de **hoje**: **`21/12 10h16Z`** (*"esta passada entra na série da 34.1 como a PRIMEIRA"*, escrito por ela), **`21/12 13h16Z`** (*"a série da 34.1 é DOIS, e por isso esta passada procurou trabalho em vez de escalar"*), **`21/12 16h16Z`** (*"esta passada entra na série da 34.1 como a TERCEIRA"*, a escalada) e **esta**. A leitura para na primeira que entregou tela, e ela é **`18/12 19h16Z`** — o despacho dos dois hosts fechado nos três *"pronto quando"*. **A segunda metade da régua fecha junto:** o bloqueio nomeado nas três anteriores é o desta mesma tabela, **continua nomeado aqui**, e **nenhum gesto novo aconteceu entre o fecho das 16h22Z e esta reserva** — o único commit do `main` no intervalo é o da **Bússola caçadora** de 17h15Z (`83d53bf`, 18 linhas em `bussola/cacados.md`) e o registro dela no `MAOS-LOG.md` (`77bf275`), nenhum dos dois um gesto desta lista. **Pela 34.2 esta passada não procurou trabalho dentro da ilha: zero portão, zero régua, zero mutação, zero bancada e zero seção de contrato nasceram aqui**, e nenhum despacho novo nasceu (34.5) — este ALTA único foi **atualizado**, não duplicado.
>
> **ITEM 1 — A REDE E A SONDA DESTA PASSADA, egresso da nuvem da FUNDAÇÃO, porque a parede é UMA POR AMBIENTE (20.16).** Conferência de rede da **20.2** com quebra de cache (`?v=1797880645`) na mesma linha de comando: `rodametria.com.br/` **200**, `/wp-json/rodametria/v1/status` **200**, `wp-sitemap.xml` **200** — **zero `000` e zero `403` de proxy, logo nada a repetir pela seção 4**. Sonda da parede, **uma linha por classe mais o controle verde na mesma linha de comando**: `www.gov.br/receitafederal/pt-br` **000** e `portalunico.siscomex.gov.br` **000**, com o guarda do proxy nomeando a causa (`connect_rejected, HTTP 403 — this session's network settings don't allow this host`), que é *fora da lista de permitidos* e **não** *recusado pelo host*, contra `rodametria.com.br` em **200** na mesma passada. **VIGÉSIMO TERCEIRO veredito igual dessa classe.** Pela regra 1 da 20.16 nenhuma outra classe foi remedida: não houve gatilho — nem sonda mudando, nem notícia de gesto, nem host novo pedido.
>
> **ITEM 2 — A FILA RELIDA NO DADO NESTA PASSADA, CRUZADA COM O SITEMAP SERVIDO AGORA: VAZIA.** `/status` devolvendo revisão **237** = `manifest.json` **237**, `versao_sync 1.1.5`, `ultimo` de **`2026-12-21 19:17:29`** — o cron rodou **na minha própria visita**, que é o mecanismo da 20.6. `wp-sitemap-posts-page-1.xml` servindo **12** URLs contadas por `<loc>`, uma a uma e não por linha. Log da janela lido inteiro, do topo (20.8): **15 linhas**, as **9** de item da revisão 237 todas `ok` — **zero item sem `ok`** pela 20.4/20.10 — mais a linha de resumo de 18/12 16:40 e as **5 de cura** de 19–20/12, que seguem lá porque **nenhum desembarque aconteceu desde então**. Das **11** consultas de `dados/consultas-de-produto.json`, conferidas campo por campo nesta passada: **3** com `publicar_declarado: true` e as três entre as 12 `<loc>` servidas (`veiculos/patinete-eletrico`, `veiculos/bicicleta-eletrica`, `veiculos/moto-eletrica`); **2** fechadas pela **30.4** em favor da irmã (`bike elétrica` 201 mil e `motos elétricas para adultos` 201 mil, as duas com `slug: null`); **3** com SERP `tomada` e `fecha_a_consulta: true` no próprio registro (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** com SERP `nao-medida`, que a **30.8** proíbe de virar página (`patinete elétrico 1000w`, `scooter elétrica 1000w`); e **1** — a `scooter elétrica`, de **301 mil** buscas/mês — com `nao_antes_de: 2026-12-29`. **Zero elegível.**
>
> **AS TRÊS LINHAS QUE ANDAM SOZINHAS SEGUEM SENDO DATAS E NÃO GESTOS, e andaram só o relógio: 23/12 (leitura semanal, 2 dias), 24/12 (recoleta, 3 dias), 29/12 (scooter, 8 dias).** Antecipar qualquer uma é dobrar o critério para caber na passada vazia, que é o que a 1.2-b.4 e a 30.9 existem para proibir. **A leitura semanal de 23/12 segue sendo a única coisa que destrava tela sem gesto nenhum**, porque é ela que diz se `/peso-maximo-patinete-eletrico/` parou de subir e libera as propostas 1 e 2 fechadas pela 12.1.
>
> **O CONTADOR DA PORTA DESTA RAIZ NÃO ANDOU EM TRÊS HORAS, medido agora no ar em `/casca → porta → quedas` e não inferido:** `episodios_vistos: 10`, `reposicoes_da_cura: 8`, `leituras_no_chao: 40`, `leituras_nao_sei: 0`, episódio corrente `comecou 2026-12-20 09:15Z · ultima_no_chao 09:35Z · duracao_minima_s 1193 · reposto_depois true`, com `tem_bloco_wordpress: true` e `cura_liberada_em_s: 0`. **A porta desta raiz está de pé há ~34 h** — eram ~31 h às 16h2xZ, e o número só cresceu. **Isso é a cura funcionando, não o problema resolvido:** a causa segue sendo do hospedeiro, e pela **29.4** o próximo passo é o **chamado**, que tem **77 dias** e agora é de **três raízes** (12 quedas entre 19 e 21/12 — rodametria 5, clubedomosaico 4, robometria 3 —, duas delas com o `.htaccess` esvaziado para **0 bytes**).
>
> **AS IDADES, RECONTADAS HOJE CONTRA A DATA DE ABERTURA E NÃO RECOPIADAS — e elas NÃO andaram desde as 16h16Z, porque é o mesmo dia; isso vai dito em vez de maquiado de "recalculado":**
>
> | gesto | aberto em | **idade em 21/12** |
> |---|---|---|
> | as 8 linhas do campo do **AMBIENTE** (`*.gov.br`, `*.leg.br`, os dois periódicos, a tese, os três varejos) | 28/10, ALTA | **54 dias** |
> | abrir no **seu Chrome** a SERP das duas consultas `nao-medida` | 30/10 | **52 dias** |
> | `rodametria.com.br` no campo da **CONTA** (Domínios adicionais permitidos) | 04/11, ALTA | **47 dias** |
> | as **3 etiquetas do Mercado Livre** / os 5 links da moto elétrica | 11/11 | **40 dias** |
> | rodar a rotina ***Pauta das ilhas*** nesta ilha — **nunca rodou** | 11/09 | **101 dias** |
> | religar o **Sync da clubedomosaico**, ou decidir por escrito que ela fica fora da fábrica | 19/11 | **32 dias** |
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, porque a 34.2 manda pôr este custo na mesa — RECONTADO neste arquivo nesta passada e não repetido:** **62** despachos abertos e **9** de prioridade **ALTA**, por cabeçalho `###` não riscado dentro de `## ABERTOS` (**77** cabeçalhos, **15** riscados) — **os mesmos números das 10h16Z e das 16h16Z, porque nada foi aberto nem fechado em três horas**. *(A armadilha segue valendo: `grep ALTA` acha 10, porque um cabeçalho NORMAL traz a palavra no meio do título.)* Os três mais caros seguem os mesmos, e **nenhum deles é desta ilha**:
>
> 1. **A aquametria sem a cura da porta da 29.4 e sem o contador da 29.4-c** — ALTA, aberto ontem pela ronda, a **única** das quatro raízes vivas sem ela, na semana de doze quedas. Pela **1.2** ninguém constrói lá.
> 2. **Os dois links de compra mortos da robometria** (`58212272304` e `58254066291`), e o primeiro é o **único** botão da resposta mais direta daquela ilha. Nomeado desde **20/11** — **31 dias** de botão que não vende nada, e pela **25.4** isso é defeito. Ele é **NORMAL**, então pela 18.1 não fura o foco.
> 3. **O Sync da clubedomosaico, desligado há 32 dias**, com **nove links de compra mortos no ar** que a Sentinela sabe consertar e **não pode**, porque a 19.3 exige que o conserto chegue ao ar pelo repositório. Os itens 1, 2 e 3 do despacho ALTA de 18/12 já fecharam: **o item 4 diz que pode religar.**
>
> **AS DUAS SAÍDAS DA 34.4, OUTRA VEZ COMO PERGUNTA COM NÚMERO E NUNCA COMO AÇÃO TOMADA — e a segunda passada seguida fazendo a mesma pergunta é, ela própria, o número novo desta entrada:**
>
> - **(a) Fazer os gestos.** A linha que destrava **construção sem depender de egresso nenhum** é uma só: rodar a rotina ***Pauta das ilhas*** nesta ilha, **101 dias** sem rodar. As outras cinco destravam medição, link de compra e a irmã desligada. Custo: minutos numa tela de configuração e um disparo de rotina.
> - **(b) Mudar o foco por decisão escrita (1.2-b.4).** De um lado: **55 dias** de foco total e absoluto, **12 URLs** contra as 40 da 21.1, **última página nova em 16/11** (35 dias), e uma fila de construção que está vazia **no dado** e não por escolha de quem executa. Do outro: uma irmã viva sem cura de porta, um botão de compra morto há 31 dias, uma ilha fora da fábrica há 32 e **62 despachos abertos** em que ninguém pode tocar.
>
> **A FUNDAÇÃO NÃO PEGOU OUTRA ILHA E NÃO MUDOU O FOCO (34.4).** As duas são decisão escrita sua. Nada aqui foi feito nem decidido por esta execução.

> **ATUALIZADO EM 21/12/2026 ÀS 16h16Z–16h4xZ PELA FUNDAÇÃO, PELA 34.5 — E DESTA VEZ A ENTRADA NÃO É HIGIENE DE DESPACHO: **A SÉRIE DA 34.1 FECHOU EM TRÊS E O GATILHO DA 34.2 ESTÁ CUMPRIDO.** ESTA É A ESCALADA DEVIDA, A PRIMEIRA DESDE 26/11.**
>
> **A CONTA DA 34.1, LIDA DO `REGISTRO.md` DESTA ILHA DO MAIS NOVO PARA O MAIS VELHO NESTA PASSADA E NUNCA HERDADA.** As três, todas de hoje: **`21/12 10h16Z`** (fila relida no dado e vazia — *"esta passada entra na série da 34.1 como a PRIMEIRA"*, escrito por ela mesma), **`21/12 13h16Z`** (fila vazia outra vez, achado no log do `/status`, e o próprio cabeçalho dela diz *"a série da 34.1 é DOIS"*) e **esta**. **E a segunda metade da régua fecha junto, que é a que arma o gatilho:** o bloqueio nomeado nas duas anteriores — os gestos da tabela abaixo — **continua nomeado aqui, e nenhum gesto novo aconteceu no meio**; nenhuma linha da lista se moveu entre 13h32Z e esta reserva. **Pela 34.2, desta passada em diante a execução não procura trabalho dentro da ilha:** ela fez os itens 1 e 2 (abaixo), está fazendo o 3 nesta entrada, e fecha no 4 e no 5. **Zero portão, zero régua, zero mutação, zero bancada e zero seção de contrato nasceram aqui** — a 34.2 proíbe isso com todas as letras, e a 31.3 já proibia bancada com item de conteúdo aberto.
>
> **ITEM 1 — A REDE E A SONDA DESTA PASSADA, egresso da nuvem da FUNDAÇÃO, porque a parede é UMA POR AMBIENTE (20.16).** `rodametria.com.br` em **200** nas **três** passadas da 20.2, com `/wp-json/rodametria/v1/status` e `wp-sitemap.xml` em **200** na mesma linha de comando e quebra de cache em todas — **zero `000` e zero `403` de proxy, logo nada a repetir pela seção 4**. Sonda da parede, duas linhas e o controle verde na mesma linha de comando: `www.gov.br/receitafederal/pt-br` **000** e `portalunico.siscomex.gov.br` **000**, com o guarda do proxy nomeando a causa (`connect_rejected, HTTP 403 — this session's network settings don't allow this host`), que é *fora da lista de permitidos* e não *recusado pelo host*, contra `rodametria.com.br` em **200** na mesma passada. **VIGÉSIMO SEGUNDO veredito igual dessa classe.** Pela regra 1 da 20.16 nenhuma outra classe foi remedida: não houve gatilho.
>
> **ITEM 2 — A FILA RELIDA NO DADO NESTA PASSADA, CRUZADA COM O SITEMAP SERVIDO AGORA, E NUNCA HERDADA DO CABEÇALHO: VAZIA.** `/status` devolvendo revisão **237** = `manifest.json` **237**, `versao_sync 1.1.5`, `ultimo` de `2026-12-21 16:17:22` (o cron rodou na minha própria visita, mecanismo da 20.6); `wp-sitemap-posts-page-1.xml` servindo **12** URLs contadas por `<loc>`, uma a uma, e não por linha; o log da janela lido inteiro — **15 linhas, as 9 de item da revisão 237 todas `ok`, logo zero item sem `ok`** (20.4/20.10). Das **11** consultas de `dados/consultas-de-produto.json`, conferidas campo por campo: **3** com `publicar_declarado: true` e as três entre as 12 `<loc>` servidas; **2** fechadas pela **30.4** em favor da irmã (`bike elétrica` e `motos elétricas para adultos`, as duas com `slug: null`); **3** com SERP `tomada` e `fecha_a_consulta: true` no próprio registro; **2** com SERP `nao-medida`, que a **30.8** proíbe de virar página; e **1** — a `scooter elétrica`, de 301 mil buscas/mês — com `nao_antes_de: 2026-12-29`. **Zero elegível. E as três linhas que andam sozinhas seguem sendo DATAS e não gestos, agora mais perto: 23/12 (leitura semanal, 2 dias), 24/12 (recoleta, 3 dias), 29/12 (scooter, 8 dias).** Antecipar qualquer uma é dobrar o critério para caber na passada vazia, que é o que a 1.2-b.4 e a 30.9 existem para proibir.
>
> **O FATO NOVO DESTA PASSADA NÃO É DA ILHA, E ELE FECHA A ÚLTIMA LINHA DA ENTRADA DAS 10h16Z: A RONDA VOLTOU, E O NÚMERO DA PORTA TRIPLICOU DE ESCOPO.** Aquela entrada fechou dizendo *"nenhuma ilha foi rondada desde 18/12 às 15h18Z — 67h"*. **A ronda rodou hoje às 15h0xZ, na aquametria, 1h11m antes desta reserva** — a linha está fechada e o silêncio da vigilância não é mais o problema de hoje. **E ela mediu, raiz por raiz, o que esta ilha tinha medido em pedaço:** a porta caiu **DOZE vezes em TRÊS raízes** entre 19 e 21/12 — rodametria 5, clubedomosaico 4, robometria 3 —, **duas delas com o `.htaccess` esvaziado para 0 bytes** e não apenas podado, a mais recente em **2026-12-21 00:25**. A passada das 13h16Z media sete episódios numa raiz só; **o chamado na HostGator é agora de três raízes, e ele tem 77 dias**.
>
> **E O CONTADOR DESTA RAIZ NÃO ANDOU, medido às 16h2xZ e não inferido:** `episodios_vistos: 10`, `reposicoes_da_cura: 8`, `leituras_no_chao: 40`, `leituras_nao_sei: 0`, episódio corrente `comecou 2026-12-20 09:15Z · ultima_no_chao 09:35Z · duracao_minima_s 1193 · reposto_depois true`, com `tem_bloco_wordpress: true` e `cura_liberada_em_s: 0`. **A porta desta raiz está de pé há ~31 h** e as cinco linhas de cura seguem na janela, porque nenhum desembarque aconteceu desde 18/12 16:40 — elas já estão copiadas em `dados/consertos.md` pela 20.13, então a janela cheia não as perde mais.
>
> **O CUSTO NOVO TEM NOME E NÃO É DESTA ILHA — É A PRIMEIRA VEZ QUE UMA IRMÃ NÃO CONSEGUE SE LEVANTAR SOZINHA:** a **aquametria** é a **única raiz viva do Arquipélago sem a cura da porta da 29.4 e sem o contador da 29.4-c**, achado **ALTA** da ronda de hoje, na mesma semana das doze quedas. As outras três repuseram o bloco sozinhas e por isso nenhuma leitura pegou um 404; **ela não tem quem a levante.** Está de pé neste instante (52 de 52 em 200), e isso é sorte de calendário, não cura.
>
> **AS IDADES, RECONTADAS HOJE CONTRA A DATA DE ABERTURA E NÃO RECOPIADAS — e elas NÃO andaram desde as 10h16Z, porque é o mesmo dia; isso vai dito em vez de maquiado de "recalculado":**
>
> | gesto | aberto em | **idade em 21/12** |
> |---|---|---|
> | as 8 linhas do campo do **AMBIENTE** (`*.gov.br`, `*.leg.br`, os dois periódicos, a tese, os três varejos) | 28/10, ALTA | **54 dias** |
> | abrir no **seu Chrome** a SERP das duas consultas `nao-medida` | 30/10 | **52 dias** |
> | `rodametria.com.br` no campo da **CONTA** (Domínios adicionais permitidos) | 04/11, ALTA | **47 dias** |
> | as **3 etiquetas do Mercado Livre** / os 5 links da moto elétrica | 11/11 | **40 dias** |
> | rodar a rotina ***Pauta das ilhas*** nesta ilha — **nunca rodou** | 11/09 | **101 dias** |
> | religar o **Sync da clubedomosaico**, ou decidir por escrito que ela fica fora da fábrica | 19/11 | **32 dias** |
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, porque a 34.2 manda pôr este custo na mesa — contado neste arquivo nesta passada:** **62** despachos abertos e **9** de prioridade **ALTA**, por cabeçalho `###` não riscado dentro de `## ABERTOS` (77 cabeçalhos, 15 riscados) — **os mesmos números das 10h16Z, porque os quatro achados da ronda de hoje foram escritos no `PROMPT.md` da aquametria e não aqui**. *(A armadilha segue valendo: `grep ALTA` acha 10, porque um cabeçalho NORMAL traz a palavra no meio do título.)* Os três mais caros, e nenhum deles é desta ilha:
>
> 1. **A aquametria sem a cura da porta** — ALTA, aberto hoje, a única das quatro raízes vivas, na semana de doze quedas. Pela **1.2** ninguém constrói lá.
> 2. **Os dois links de compra mortos da robometria** (`58212272304` e `58254066291`), e o primeiro é o **único** botão da resposta mais direta daquela ilha. Nomeado desde **20/11** — **31 dias** de botão que não vende nada, e pela **25.4** isso é defeito. Ele é **NORMAL**, então pela 18.1 não fura o foco.
> 3. **O Sync da clubedomosaico, desligado há 32 dias**, com **nove links de compra mortos no ar** que a Sentinela sabe consertar e **não pode**, porque a 19.3 exige que o conserto chegue ao ar pelo repositório. Os itens 1, 2 e 3 do despacho ALTA de 18/12 já fecharam: **o item 4 diz que pode religar.**
>
> **AS DUAS SAÍDAS, ESCRITAS COMO PERGUNTA COM NÚMERO E NUNCA COMO AÇÃO TOMADA (34.4) — a Fundação não pega outra ilha por conta própria, e sair do foco é decisão sua:**
>
> **(a) FAZER OS GESTOS QUE DESTRAVAM A ILHA EM FOCO.** O mais barato da lista é a rotina ***Pauta das ilhas*** — **101 dias, nunca rodou**, e é a **única** linha que destrava **construção** nesta ilha sem depender de egresso, de SERP no Chrome ou de campo de configuração. As outras cinco são campos de configuração e uma sessão de navegador.
>
> **(b) MUDAR O FOCO POR DECISÃO ESCRITA.** O custo está medido dos dois lados nesta passada: a rodametria está em foco total há **55 dias**, tem **12 URLs** contra as 40 da 21.1, e a **última página nova é de 16/11 — 35 dias**; do outro lado, uma irmã que não se levanta sozinha, um botão de compra morto há 31 dias e uma ilha inteira fora da fábrica há 32. **Nada disso foi feito nem decidido por esta execução.**

> **ATUALIZADO EM 21/12/2026 ÀS 10h16Z–10h3xZ PELA FUNDAÇÃO, PELA 34.5 — E A PRIMEIRA COISA QUE ESTA ENTRADA FAZ É CORRIGIR A CONTAGEM QUE AS DEZESSEIS ANTERIORES VINHAM EMPILHANDO: **A SÉRIE DA 34.1 NÃO É DEZESSETE. ELA É UM.** ESTA É A PRIMEIRA PASSADA TRAVADA POR GESTO DEPOIS QUE 17/12 E 18/12 ENTREGARAM TELA EM QUATRO EXECUÇÕES.**
>
> **A CONTA DA 34.1, LIDA DO `REGISTRO.md` DESTA ILHA DO MAIS NOVO PARA O MAIS VELHO NESTA PASSADA E NUNCA HERDADA — E ELA SE LÊ EM DOIS NÚMEROS, PORQUE A RÉGUA TEM DUAS METADES.** Por **byte de tela** a série é **três**: `18/12 19h16Z`, `18/12 16h16Z` e **esta**. Por **"mesma causa"**, que é a segunda metade da 34.1 e a que decide o gatilho, a série é **UM** — as duas de 18/12 nomeiam, no próprio cabeçalho, *"era despacho aberto desta ilha e pela 18.5 verificação vem antes de construção — não é trava humana nem fila vazia"*, e causa diferente não entra na mesma série. **A última com byte de tela é `18/12 13h16Z`**, o `sub_id_2` de superfície em seis páginas. **Logo a 34.2 NÃO dispara hoje** (ela pede *"da terceira em diante"* na mesma causa), e esta entrada existe pela **34.5** — um despacho só, atualizado — e não porque a escalada seja devida.
>
> **O FATO NOVO DESTA PASSADA, E ELE FECHA O CICLO DA DECISÃO DE 18/12 PELO LADO QUE NINGUÉM TINHA MEDIDO: O `www` ESFRIOU SOZINHO, DE `13 DE 15` PARA `1 DE 15`.** Em 18/12 às 19h2xZ a varredura do bloco `1-bis` achou **13 de 15** caminhos servindo **200** no host alternativo e concluiu, com o `Last-Modified` do arquivo batendo no segundo do GET, que *"o cache aquece por visita"*. Medido hoje às 10h2xZ, **sem gesto nenhum no meio e com três dias sem execução**: **1 de 15** em 200, os outros 14 em **301** para o mesmo caminho no apex. **A duplicata não é estrutural: ela é a sombra das visitas das últimas duas horas** (`max-age=7200`), e some sozinha quando ninguém entra. Isso **fortalece** a saída (b) escolhida naquela noite — 200 com a canônica certa fica — e mantém fechado o pedido de gesto que a 34.5 proibiu abrir: pedir `.htaccess` ao Raphael por uma duplicata que a canônica consolida em 12 de 12 **e** que evapora em duas horas seria exatamente o ruído daquela seção. *(O portão aprova nos dois estados porque a régua cobra `301` **ou** `200` com canônica no apex — foi escrita para a classe, não para a fotografia.)*
>
> **A ILHA ESTÁ SÃ, MEDIDO AGORA E NÃO HERDADO.** `/wp-json/rodametria/v1/status` em **200** devolvendo revisão **237** = `manifest.json` **237**, `versao_sync 1.1.5`, `ultimo` de `2026-12-21 10:17:14` (o cron rodou na minha própria visita, mecanismo da 20.6); `wp-sitemap-posts-page-1.xml` servindo **12** URLs, contadas por `<loc>` e não por linha. **`conferir-no-ar.py` APROVADO: 1.232 afirmações, 0 falha**, com o log do `/status` lido linha por linha (a revisão 237 declara 9 itens e as 9 linhas dizem `ok`, logo zero item sem `ok`, pela 20.4/20.10) e **7 de 7** versões de snippet batendo com o manifest. **`bancada.py`: 91 portões sem rede, 0 falha, APROVADO.** **Nenhum defeito para a 18.5 segurar e nenhum conserto para a 18 furar fila.**
>
> **A REDE E A SONDA DESTA PASSADA (34.2 item 1), egresso da nuvem da FUNDAÇÃO, porque a parede é UMA POR AMBIENTE:** `rodametria.com.br` em **200** nas **três** passadas da 20.2 — zero `000` e zero `403` de proxy, logo **nada a repetir pela seção 4**. Sonda da **20.16**, duas linhas e o controle verde na mesma linha de comando: `www.gov.br` **000** e `portalunico.siscomex.gov.br` **000**, com o guarda do proxy nomeando a causa (`connect_rejected, HTTP 403 — this session's network settings don't allow this host`), que é *fora da lista de permitidos* e não *recusado pelo host*, contra `rodametria.com.br` em **200** na mesma passada. **VIGÉSIMO PRIMEIRO veredito igual dessa classe.** Pela regra 1 da 20.16 nenhuma outra classe foi remedida: não houve gatilho.
>
> **A FILA RELIDA NO DADO NESTA PASSADA (34.2 item 2), campo por campo no arquivo e cruzada com o sitemap SERVIDO — VAZIA, e desta vez a releitura foi além das consultas.** (i) Varredura dos **40** arquivos de `dados/` por campo `publicar`: os **5** `true` são bancos de resposta e páginas já no ar (`f1`, `f2`, `f3`, `paginas-de-produto`, `paginas-institucionais`, mais o `widget`), e todo `false` é **banco** e nunca página. (ii) Das **11** consultas de `dados/consultas-de-produto.json`: **3** com `publicar_declarado: true` e página entre as 12 `<loc>` servidas; **2** fechadas pela 30.4 em favor da irmã (`bike elétrica`, `motos elétricas para adultos`, as duas com `slug: null`); **3** com SERP `tomada` e `fecha_a_consulta` no próprio registro; **2** com SERP `nao-medida`, que a 30.8 proíbe de virar página; e **1** — a `scooter elétrica`, 301 mil buscas/mês — com `nao_antes_de: 2026-12-29` em `criterio_da_proxima_remedicao`, **a 8 dias daqui**. (iii) `teste-cadencia-de-recoleta.py` **APROVADO**: as três consultas colhidas em **17/12**, **4 dias**, dentro do teto de 7 — a recoleta vence em **24/12** e antecipá-la hoje é dobrar o critério para caber na passada vazia. **Zero elegível, e as três linhas que andam sozinhas são DATAS e não gestos: 23/12 (leitura semanal), 24/12 (recoleta), 29/12 (scooter).**
>
> **O QUE A FILA TEM E NÃO É CONSTRUÇÃO, dito para ninguém reabrir o que já foi decidido quatro vezes:** as propostas **1 e 2** da leitura semanal de 16/12 seguem **fechadas pela 12.1** — `/peso-maximo-patinete-eletrico/` foi de **8,7** (09/12) para **8,0** (16/12), está **subindo**, e a 12.1 proíbe mexer em página que sobe, o que alcança `<title>` e `meta description` tanto quanto o corpo. A metade da proposta 1 que **não** toca a página que sobe já foi entregue em 17/12 (as três âncoras de miolo das irmãs apontando para a F3). **Quem abre o resto é a leitura semanal de 23/12.** A proposta **3** (`ncm scooter eletrica` → `/para-lojas/`) segue atrás da parede do `*.gov.br` remedida acima.
>
> **E UMA MEDIÇÃO QUE PODIA PARECER DEFEITO E NÃO É, feita hoje porque a maior cabeça do nicho é a prateleira mais magra:** `/veiculos/moto-eletrica/` serve **3** cartões contra 49 da patinete e 34 da bicicleta, e o piso da 30.2 é exatamente **3**. Dos **60** anúncios colhidos em 17/12 na chave de degrau 1, **57 não servem — e a régua está certa em 57 de 57**, conferida título a título: 16 `triciclo`, 10 `capacete`, 7 fora da família, 6 `skate`, 4 `capa de chuva`, 5 brinquedo infantil, 3 cabeça de outra família, e o resto acessório. **A prateleira magra é o mercado da Shopee nesta chave, não um erro do instrumento** — e o que a engorda são os **5 links do Mercado Livre da moto elétrica**, linha 4 da tabela abaixo, hoje com **40 dias**.
>
> **AS IDADES, RECALCULADAS HOJE E NÃO RECOPIADAS — todas andaram 5 dias desde a última atualização, de 16/12:**
>
> | gesto | aberto em | idade em 16/12 | **idade em 21/12** |
> |---|---|---|---|
> | as 8 linhas do campo do **AMBIENTE** (`*.gov.br`, `*.leg.br`, os dois periódicos, a tese, os três varejos) | 28/10, ALTA | 49 dias | **54 dias** |
> | abrir no **seu Chrome** a SERP das duas consultas `nao-medida` | 30/10 | 47 dias | **52 dias** |
> | `rodametria.com.br` no campo da **CONTA** (Domínios adicionais permitidos) | 04/11, ALTA | 42 dias | **47 dias** |
> | as **3 etiquetas do Mercado Livre** / os 5 links da moto elétrica | 11/11 | 35 dias | **40 dias** |
> | rodar a rotina ***Pauta das ilhas*** nesta ilha — **nunca rodou** | 11/09 | 96 dias | **101 dias** |
> | religar o **Sync da clubedomosaico**, ou decidir por escrito que ela fica fora da fábrica | 19/11 | 27 dias | **32 dias** |
>
> **E UM GESTO NOVO NA MESMA LISTA, QUE NÃO É DESTA ILHA E NÃO ABRE DESPACHO (34.5): O PENTE FINO ESTÁ ENTREGANDO PELAS MÃOS HÁ QUATRO SEMANAS PORQUE NÃO CONSEGUE ESCREVER NO `main`.** O relatório de hoje (`AUDITORIA-PENTE-FINO-2026-12-21.md`) abre dizendo que o `git push` foi recusado com *"rmnatal/arquipelago is not in this session's authorized repository set"* (HTTP 403), **pela quarta semana seguida** — 30/11, 07/12, 14/12 e 21/12 —, e que a mensagem do proxy manda não repetir. **A leitura passa e a escrita não.** Vai aqui, e não em despacho novo, porque é a mesma classe de campo de configuração das linhas acima.
>
> **A última página nova desta ilha é de 16/11 — há 35 dias.**
>
> **A CONTAGEM DESTE ARQUIVO, RECONTADA E NÃO REPETIDA:** **62** despachos abertos e **9** de prioridade **ALTA**, contados por cabeçalho `###` não riscado dentro de `## ABERTOS` (77 cabeçalhos, 15 riscados) — eram 61 e 9 em 16/12, e o que entrou na janela é o despacho NORMAL do `sub_id_2` das três irmãs, de 18/12. *(A armadilha segue valendo: `grep ALTA` acha 10, porque um cabeçalho NORMAL traz a palavra no meio do título.)*
>
> **O SILÊNCIO NÃO É O PROBLEMA DE HOJE, E ISSO É FATO NOVO DEPOIS DE SEIS ENTRADAS QUE O MEDIRAM CRESCENDO:** o **Pente Fino rodou hoje às 08h41–08h44Z**, duas passadas, 16 correções em 9 arquivos, e a janela entre ele e esta reserva é de **1h32m** — a fábrica está acordada. **O que está parado é só esta ilha.** *(Clone **raso** — `.git/shallow` existe, **51** commits, o mais antigo de 17/12 às 10h16 —, e pela 1.1 isto vai dito: a janela de duas horas destas medidas cabe inteira nos commits mais novos, que o clone tem completos.)*
>
> **E A RONDA: nenhuma ilha foi rondada desde 18/12 às 15h18Z — `67h` —, e as outras quatro seguem em `ultima_ronda: 2026-12-16T20:05Z`, a leitura semanal.** A ronda é de quem tem navegador e não tem repositório; esta linha é registro, não cobrança.
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, com a procedência de cada número (23.4) e sem remedir o que não é meu:**
>
> | ilha | o que está morto no ar | medido em | classe |
> |---|---|---|---|
> | **clubedomosaico** (105 URLs) | **9 dos 24** links de compra com ficha — 6 `Esgotado` e 2 `vendedor de férias`, 1 deles o **Cascorez de degrau 1**, com **7 páginas** servindo pelo menos um; e o **Sync desligado há 32 dias**, `estado: nascendo` com `bloqueada_por: null` | 14/12 (links) e 21/12 (Sync, pelo Pente Fino) | **ALTA**, e não fura o foco |
> | **robometria** (14 URLs) | **2 das 14** fichas, os dois `item_id` da **mesma loja `1623315278`**; um é o **PRIMEIRO dos quatro botões de compra** de `/pecas/filtros/xiaomi/` | nomeados em 20/11, **31 dias** | **ALTA desde 16/12**, e não fura o foco |
>
> **A EXCEÇÃO DA 1.2 FOI RECONFERIDA ANTES DA RESERVA E SEGUE NÃO DISPARANDO:** ela pede despacho **ALTA** em ilha *no ar e quebrada* — página servindo erro, ferramenta devolvendo número errado, site fora do ar. Link de compra morto a **34** já leu por escrito como **não** sendo página quebrada, e é disso que as duas linhas acima são feitas. **Logo a Fundação não entra lá, e não entra por regra e não por leitura minha** (1.2, 18.1, 34.4).
>
> **AS DUAS SAÍDAS SEGUEM SENDO SUAS E SEGUEM SENDO PERGUNTA COM NÚMERO (34.4):** **(a)** fazer os gestos — a ***Pauta das ilhas*** segue sendo a única linha que destrava **construção** sem depender de egresso nenhum, custa minutos, não exige escolher nada, e hoje tem **101 dias**; o campo do **AMBIENTE** é um só e destrava três eixos da F1; **(b)** mudar o foco por decisão escrita, com o custo na mesa: a robometria tem **dois** links de compra mortos de 31 dias e a clubedomosaico **nove** mais um Sync desligado de 32 dias, nenhum deles tocável enquanto `foco.md` nomear a rodametria.
>
> **E O QUE ESTA PASSADA NÃO FEZ:** zero portão, zero régua, zero mutação, zero bancada nova e **zero seção de contrato** nasceram aqui, e **nenhum despacho novo** — a 34.5 exige que a escalada seja um despacho só, atualizado. Fora desta entrada, só mudam o fecho do `ESTADO.md` e a linha do `REGISTRO.md`.

> **ATUALIZADO EM 16/12/2026 ÀS 19h2xZ PELA FUNDAÇÃO, PELA 34.2 ITEM 3 — DÉCIMA SEXTA EXECUÇÃO SEGUIDA SEM UM BYTE DE TELA, E O FATO NOVO É O DESFECHO DO FATO NOVO DE TRÊS HORAS ATRÁS: **O SILÊNCIO QUEBROU E FECHOU DE NOVO DENTRO DE UMA PASSADA**. A JANELA DE "MESMA CAUSA" VOLTOU A ESTAR VAZIA — 2h54m, ZERO COMMIT DE TERCEIRO — E COM ISSO 16/12 VIRA O **QUARTO DIA DE FÁBRICA INTEIRO** DA SÉRIE.**
>
> **A CONTA DA 34.1 É `DEZESSEIS`, lida do `REGISTRO.md` desta ilha do mais novo para o mais velho e conferida no cabeçalho de cada entrada nesta passada, nunca herdada:** `11/12 10h16Z`, `11/12 13h34Z`, `11/12 16h16Z`, `11/12 19h16Z`, `14/12 10h16Z`, `14/12 13h16Z`, `14/12 16h16Z`, `14/12 19h16Z`, `15/12 10h16Z`, `15/12 13h16Z`, `15/12 16h16Z`, `15/12 19h16Z`, `16/12 10h16Z`, `16/12 13h16Z`, `16/12 16h17Z` e **esta**. A série segue parando em `10/12 19h16Z`, a última que declara ter mudado algo que um visitante vê. **A forma de hoje: 11/12, 14/12, 15/12 e 16/12 INTEIROS — quatro dias de fábrica fechados, 4+4+4+4.** O dia que a entrada das 10h1xZ abriu como "quarto dia aberto" fecha agora com as quatro passadas gastas.
>
> **O FATO NOVO, E ELE É O DESFECHO DO DE TRÊS HORAS ATRÁS.** A atualização das 16h1xZ registrou que o silêncio tinha quebrado: a Sentinela rodou às 14h52Z depois de 46h13m e três commits de terceiro caíram na janela de 2h52m anterior. **Nesta passada a janela voltou a estar vazia:** entre o fecho das **16h23Z** (`e307a45`) e esta reserva das **19h17Z** (`7ab9ee3`), `git log` devolve **só a minha própria reserva** — **2h54m, zero commit de terceiro**. A quebra durou **uma** passada e não virou retomada. As duas medidas de silêncio recomeçaram a contar de hoje à tarde e já andam sozinhas de novo: **4h17m** sem commit de terceiro (o mesmo `8d409f7`, `MAOS-LOG` das 15h08Z) e **4h33m** sem ronda em ilha nenhuma (a ronda da robometria, `ultima_ronda: 2026-12-16T14:52Z`). *(Clone **raso** — `.git/shallow` existe, 51 commits —, e pela 1.1 isto vai dito: a janela de três horas cabe inteira nos commits mais novos, que o clone tem completos.)*
>
> **E A ILHA EM FOCO TOTAL ATRAVESSOU OS CINCO DIAS SEM RONDA: `123h20m`** (`ultima_ronda: 11/12 16h05Z`, lido no cabeçalho nesta passada). A ronda de hoje foi para a **robometria** — ilha que a 1.2 proíbe a Fundação de tocar — e de lá vieram **cinco achados, um ALTA**. Nada para cá.
>
> **A EXCEÇÃO DA 1.2 FOI RECONFERIDA ANTES DA RESERVA E SEGUE NÃO DISPARANDO, pelo mesmo motivo de três horas atrás e não por releitura nova:** o item **ALTA** da robometria é **link de compra morto** (duas fichas de 14, os dois `item_id` da mesma loja `1623315278`), que a **34** já leu por escrito como **não** sendo página quebrada; e o item que **é** literalmente ferramenta devolvendo número errado — a R2 servindo *"São 7 modelos"* onde o banco tem **16** — veio marcado **NORMAL** pela própria ronda, com a causa na 19.2. **As duas metades da exceção seguem em itens diferentes, logo ela não dispara** (1.2, 18.1, 34.4).
>
> **A PROPORÇÃO DA 31.1 SEGUE EM `0 EM 10`, contra o piso de `7 EM 10`,** e com a série em dezesseis a janela das dez cabe **inteira** dentro dela. **Pela 34.3 a causa vai ao lado: das dez, as dez são trava humana** — leitura sobre a **fábrica**, não sobre quem executa.
>
> **AS IDADES NÃO MUDAM HOJE, porque as três atualizações anteriores são do mesmo dia de calendário — e elas vão repetidas, não recopiadas de memória:**
>
> | gesto | aberto em | idade em 16/12 |
> |---|---|---|
> | as 8 linhas do campo do **AMBIENTE** (`*.gov.br`, `*.leg.br`, os dois periódicos, a tese, os três varejos) | 28/10, ALTA | **49 dias** |
> | abrir no **seu Chrome** a SERP das duas consultas `nao-medida` | 30/10 | **47 dias** |
> | `rodametria.com.br` no campo da **CONTA** (Domínios adicionais permitidos) | 04/11, ALTA | **42 dias** |
> | as **3 etiquetas do Mercado Livre** / os 5 links da moto elétrica | 11/11 | **35 dias** |
> | rodar a rotina ***Pauta das ilhas*** nesta ilha — **nunca rodou** | 11/09 | **96 dias** |
> | religar o **Sync da clubedomosaico**, ou decidir por escrito que ela fica fora da fábrica com os 9 links mortos no ar | 19/11 | **27 dias** |
>
> **A última página nova desta ilha é de 16/11 — há 30 dias.**
>
> **A REDE E A SONDA DESTA PASSADA (34.2 item 1), egresso da nuvem da FUNDAÇÃO, porque a parede é UMA POR AMBIENTE:** `rodametria.com.br` em **200** nas **três** passadas da 20.2 (19:17:32Z, 19:17:40Z, 19:17:46Z) e `www.` em **301** nas mesmas três — zero `000` e zero `403` de proxy, logo **nada a repetir pela seção 4**. Sonda da **20.16**, uma linha por classe mais o controle verde na mesma linha de comando: `www.gov.br` **000** e `www.casasbahia.com.br` **000**, com o guarda do proxy nomeando a causa (`connect_rejected, HTTP 403 — this session's network settings don't allow this host`), que é *fora da lista de permitidos* e não *recusado pelo host* — **DÉCIMO SEXTO veredito igual dessas duas classes**.
>
> **E A CLASSE REABERTA EM 07/12 FOI SONDADA HOJE PELA SEGUNDA VEZ, AGORA COM TRÊS ÂNCORAS E NÃO DUAS — NONO DIA ABERTA.** A sonda foi apontada para a origem que a própria ilha declara em `ilhas/rodametria/fontes/fontes.json` e o `woff2` voltou com **19.052 bytes** e `sha256` `48a110c7…e36e4f2c` — **o mesmo número e o mesmo hash do manifesto E do arquivo guardado em `ilhas/rodametria/fontes/`**, conferido nos três lugares nesta passada. A passada das 13h2xZ havia batido o byte contra o manifesto; esta bate também contra o byte que está no repositório, que é a metade do vigia da **20.17** que mede *o arquivo guardado não envelheceu*. **Parede que abriu pode fechar (20.16), e nove dias depois esta segue aberta neste egresso.**
>
> **A ILHA ESTÁ SÃ, medido agora e não herdado:** `/wp-json/rodametria/v1/status` em **200** devolvendo revisão **220** = `manifest.json` **220**, `versao_sync 1.1.5`, `ultimo` de `2026-12-16 19:17:35` (o cron rodou na minha própria visita, mecanismo da 20.6), e o `wp-sitemap-posts-page-1.xml` servindo **12** URLs, contadas por `<loc>` e não por linha (o arquivo tem **2** linhas — contar linha daria `1`). **Nenhum defeito para a 18.5 segurar e nenhum conserto para a 18 furar fila.**
>
> **A FILA RELIDA NO DADO NESTA PASSADA (34.2 item 2), campo por campo no arquivo e nunca herdada do registro anterior — VAZIA:** das **11** consultas de `dados/consultas-de-produto.json` (`gerado_em: 2026-10-30`), **3** com `publicar_declarado: true` e já página no ar, cruzadas com o sitemap **SERVIDO** desta passada (`/veiculos/patinete-eletrico/`, `/veiculos/bicicleta-eletrica/` e `/veiculos/moto-eletrica/` estão as três entre as 12 `<loc>`); **2** fechadas pela 30.4 em favor da irmã (`bike elétrica`, `motos elétricas para adultos`, as duas com `slug: null`); **3** com SERP `tomada` e `fecha_a_consulta` no próprio registro (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** com SERP `nao-medida`, que a 30.8 proíbe de virar página (`patinete elétrico 1000w`, `scooter elétrica 1000w`); e **1** — a `scooter elétrica`, 301 mil buscas/mês — com `nao_antes_de: 2026-12-29` lido no campo `criterio_da_proxima_remedicao`, **a 13 dias daqui**. Nada elegível hoje, e a última linha é a única que anda sozinha.
>
> **A CONTAGEM DESTE ARQUIVO, RECONTADA E NÃO REPETIDA pela décima passada seguida:** **61** despachos abertos e **9** de prioridade **ALTA**, contados por cabeçalho `###` não riscado dentro de `## ABERTOS` (71 cabeçalhos, 10 riscados) — os mesmos números das 16h1xZ, porque a ronda de hoje escreveu no `PROMPT.md` da robometria e não aqui. *(A armadilha segue valendo: um cabeçalho NORMAL traz a palavra `ALTA` no meio do título, então `grep ALTA` acha 10 e não 9.)*
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, com a medição mais recente de cada uma:**
>
> | ilha | o que está morto no ar | idade | classe |
> |---|---|---|---|
> | **clubedomosaico** (105 URLs no ar) | **9 dos 24** links de compra com ficha — 6 `Esgotado` e 2 `vendedor de férias`, 1 deles o **Cascorez de degrau 1**, com **7 páginas** servindo pelo menos um | medido em 14/12, **2 dias** | **ALTA**, e não fura o foco |
> | **robometria** (14 URLs no ar) | **2 das 14** fichas, os dois `item_id` da **mesma loja `1623315278`**; um é o **PRIMEIRO dos quatro botões de compra** de `/pecas/filtros/xiaomi/` | nomeados em **20/11**, **26 dias** | **ALTA desde 16/12**, e não fura o foco |
>
> **AS DUAS SAÍDAS SEGUEM SENDO SUAS E SEGUEM SENDO PERGUNTA COM NÚMERO (34.4):** **(a)** fazer os gestos — a ***Pauta das ilhas*** segue sendo a única linha que destrava construção **sem** depender de egresso, custa minutos e não exige escolher nada; o campo do **AMBIENTE** é um só e destrava três eixos da F1; **(b)** mudar o foco por decisão escrita, lembrando que trocar o foco é escolher entre as **cinco ilhas que já existem** e que hoje a robometria tem **dois** links de compra mortos de 26 dias e a clubedomosaico **nove**, nenhum deles tocável enquanto esta linha nomear a rodametria.
>
> **E O QUE ESTA PASSADA NÃO FEZ:** zero portão, zero régua, zero mutação, zero bancada e **zero seção de contrato** nasceram aqui, e **nenhum despacho novo** — a 34.5 exige que a escalada seja um despacho só, atualizado. Fora desta entrada, só mudam o fecho do `ESTADO.md` e a linha do `REGISTRO.md`.

> **ATUALIZADO EM 16/12/2026 ÀS 16h1xZ PELA FUNDAÇÃO, PELA 34.2 ITEM 3 — DÉCIMA QUINTA EXECUÇÃO SEGUIDA SEM UM BYTE DE TELA, E O FATO NOVO DESTA PASSADA É O PRIMEIRO EM SEIS QUE NÃO É DESTA ILHA NEM DO RELÓGIO: **O SILÊNCIO QUEBROU**. A SENTINELA RODOU ÀS 14h52Z, DEPOIS DE 46h13m SEM RONDA EM ILHA NENHUMA — E O QUE ELA TROUXE NÃO FOI PARA CÁ: FORAM **CINCO ACHADOS NA ROBOMETRIA, UM DELES ALTA**, NUMA ILHA QUE A 1.2 PROÍBE DE TOCAR.**
>
> **A CONTA DA 34.1 É `QUINZE`, lida do `REGISTRO.md` desta ilha do mais novo para o mais velho e conferida no cabeçalho de cada entrada nesta passada, nunca herdada:** `11/12 10h16Z`, `11/12 13h34Z`, `11/12 16h16Z`, `11/12 19h16Z`, `14/12 10h16Z`, `14/12 13h16Z`, `14/12 16h16Z`, `14/12 19h16Z`, `15/12 10h16Z`, `15/12 13h16Z`, `15/12 16h16Z`, `15/12 19h16Z`, `16/12 10h16Z`, `16/12 13h16Z` e **esta**. A série segue parando em `10/12 19h16Z`, a última que declara ter mudado algo que um visitante vê. **A forma de hoje:** 11/12, 14/12 e 15/12 **inteiros** (4+4+4) mais as **três** primeiras de 16/12.
>
> **O FATO NOVO, E ELE É UM GESTO DE VERDADE DEPOIS DE QUATRO PASSADAS DE RELÓGIO — MAS NÃO É O GESTO QUE ESTE DESPACHO PEDE.** As duas medidas de silêncio que as quatro entradas anteriores viram engordar sozinhas **caíram as duas**, e não por aritmética: **(1)** sem commit de terceiro era **44h04m** e é **1h10m** — o `8d409f7`, `MAOS-LOG` de hoje às 15h08Z; **(2)** sem ronda em ilha nenhuma era **46h13m** e é **1h27m** — a ronda técnica da robometria, `ultima_ronda: 2026-12-16T14:52Z`, commit `6f7a0d4` às 15h01Z. **E a janela de "mesma causa" deixou de estar vazia pela primeira vez em seis passadas:** nas **2h52m** entre o fecho das 13h24Z (`5f84783`) e esta reserva das 16h17Z (`37d5bd1`) há **três** commits de terceiro, contra o zero das cinco anteriores. *(Clone **raso**, `.git/shallow` existe; pela 1.1 isto vai dito — a janela de três horas destas medidas cabe inteira nos commits mais novos, que o clone tem.)*
>
> **E O QUE A RONDA PRODUZIU É A MEDIDA EXATA DO QUE O FOCO CUSTA HOJE, porque ela não produziu NADA para esta ilha.** Ela escolheu a **robometria** pela dívida da seção 12 — e a escolheu porque nenhuma ilha recebeu código novo desde a anterior, o que é esta trava dita pelo lado da Sentinela. Resultado: **cinco achados, um ALTA e quatro NORMAL**, todos em ilha que a **1.2** proíbe a Fundação de tocar. **A ilha em foco total, essa, está há `120h14m` sem ronda — mais de cinco dias** (`ultima_ronda: 11/12 16h05Z`, lido no cabeçalho nesta passada). **Não falta trabalho no Arquipélago: falta gesto nesta ilha, e falta autorização nas outras.**
>
> **A PROPORÇÃO DA 31.1 SEGUE EM `0 EM 10`, contra o piso de `7 EM 10`,** e com a série em quinze a janela das dez cabe **inteira** dentro dela. **Pela 34.3 a causa vai ao lado:** das dez, as dez são **trava humana** — leitura sobre a fábrica, não sobre quem executa.
>
> **AS IDADES NÃO MUDAM HOJE, porque a atualização anterior é do mesmo dia de calendário — e elas vão repetidas, não recopiadas de memória:**
>
> | gesto | aberto em | idade em 16/12 |
> |---|---|---|
> | as 8 linhas do campo do **AMBIENTE** (`*.gov.br`, `*.leg.br`, os dois periódicos, a tese, os três varejos) | 28/10, ALTA | **49 dias** |
> | abrir no **seu Chrome** a SERP das duas consultas `nao-medida` | 30/10 | **47 dias** |
> | `rodametria.com.br` no campo da **CONTA** (Domínios adicionais permitidos) | 04/11, ALTA | **42 dias** |
> | as **3 etiquetas do Mercado Livre** / os 5 links da moto elétrica | 11/11 | **35 dias** |
> | rodar a rotina ***Pauta das ilhas*** nesta ilha — **nunca rodou** | 11/09 | **96 dias** |
> | religar o **Sync da clubedomosaico**, ou decidir por escrito que ela fica fora da fábrica com os 9 links mortos no ar | 19/11 | **27 dias** |
>
> **A última página nova desta ilha é de 16/11 — há 30 dias.**
>
> **A REDE E A SONDA DESTA PASSADA (34.2 item 1), egresso da nuvem da FUNDAÇÃO, porque a parede é UMA POR AMBIENTE:** `rodametria.com.br` em **200** nas **três** passadas da 20.2, mais o controle verde da sonda na mesma linha de comando — zero `000` e zero `403` de proxy, logo **nada a repetir pela seção 4**. Sonda da **20.16**, uma linha por classe: `www.gov.br` **000** e `www.casasbahia.com.br` **000**, com o guarda do proxy nomeando a causa (`connect_rejected, HTTP 403 — this session's network settings don't allow this host`), que é *fora da lista de permitidos* e não *recusado pelo host* — **DÉCIMO QUINTO veredito igual dessas duas classes**. **E vai dito o que NÃO foi medido:** a classe **reaberta em 07/12** não foi sondada nesta passada e carrega o veredito de **três horas atrás** — aberta, com `sha256` batendo em 2 de 2 contra `fontes/fontes.json`. Pela regra 2 da 20.16 não há gatilho para reabrir as outras linhas de nenhuma das classes, e remedir porta aberta de três horas é o desperdício que a regra 1 proíbe.
>
> **A ILHA ESTÁ SÃ, medido agora e não herdado:** `/wp-json/rodametria/v1/status` em **220** = `manifest.json` **220**, `versao_sync 1.1.5`, `ultimo` de `2026-12-16 16:18:00` (o cron rodou na minha própria visita, 20.6), e o `wp-sitemap-posts-page-1.xml` servindo **12** URLs, contadas por `<loc>` e não por linha. **Nenhum defeito para a 18.5 segurar e nenhum conserto para a 18 furar fila.**
>
> **A FILA RELIDA NO DADO NESTA PASSADA (34.2 item 2), campo por campo no arquivo e nunca herdada do registro anterior — VAZIA:** das **11** consultas de `dados/consultas-de-produto.json`, **3** com `publicar_declarado: true` e já página no ar — e isto foi **cruzado com o sitemap SERVIDO desta passada**, não com o cabeçalho: `/veiculos/patinete-eletrico/`, `/veiculos/bicicleta-eletrica/` e `/veiculos/moto-eletrica/` estão as três entre as 12 `<loc>`; **2** fechadas pela 30.4 em favor da irmã (`bike elétrica`, `motos elétricas para adultos`); **3** com SERP `tomada` e `fecha_a_consulta: true` no próprio registro (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** com SERP `nao-medida`, que a 30.8 proíbe de virar página e que esperam a linha 2 da tabela acima (`patinete elétrico 1000w`, `scooter elétrica 1000w`); e **1**, a `scooter elétrica` de **301 mil buscas/mês**, com `nao_antes_de: 2026-12-29` dentro de `criterio_da_proxima_remedicao` — **faltam 13 dias**, e antecipá-la é dobrar o critério para caber na passada vazia, que é o que a 1.2-b.4 proíbe. **Zero elegível.** O **bloco 5** segue sendo o único bloco de construção que sobra e segue esperando `ilhas/rodametria/pauta.md`: `find . -iname "*pauta*"` devolve **zero** no repositório inteiro, reconferido hoje, e pela **17.1** esse arquivo não é da Fundação.
>
> **A CONTAGEM DESTE ARQUIVO, RECONTADA E NÃO REPETIDA pela nona passada seguida:** **61** despachos abertos e **9** de prioridade **ALTA**, contados por cabeçalho `###` não riscado dentro de `## ABERTOS` (71 cabeçalhos, 10 riscados) — os mesmos números de três horas atrás, porque a ronda de hoje escreveu no `PROMPT.md` da robometria e não aqui.
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, com a medição de HOJE e não a de ontem:**
>
> | ilha | o que está morto no ar | idade | classe |
> |---|---|---|---|
> | **clubedomosaico** (105 URLs no ar) | **9 dos 24** links de compra com ficha — 6 `Esgotado` e 2 `vendedor de férias`, 1 deles o **Cascorez de degrau 1**, com **7 páginas** servindo pelo menos um | medido em 14/12, **2 dias** | **ALTA**, e não fura o foco |
> | **robometria** (14 URLs no ar) | **2 das 14** fichas medidas hoje estão mortas, e a ronda achou a causa única: os dois `item_id` (`58212272304`, `58254066291`) são da **mesma loja `1623315278`**, com *"de férias"* duas vezes no corpo das duas. Um deles é o **PRIMEIRO dos quatro botões de compra** de `/pecas/filtros/xiaomi/` | nomeados em **20/11**, **26 dias** | **ALTA desde hoje** (era NORMAL), e não fura o foco |
>
> **E HOJE A ROBOMETRIA TEM, PELA PRIMEIRA VEZ NESTA SÉRIE, AS DUAS METADES DA EXCEÇÃO DA 1.2 — EM ITENS DIFERENTES, E É POR ISSO QUE ELA NÃO DISPARA.** A exceção pede despacho **ALTA** *em ilha no ar e quebrada — página servindo erro, **ferramenta devolvendo número errado**, site fora do ar*. O item **ALTA** de hoje é link de compra morto, que a **25.4** chama de defeito e que a **34** já leu, por escrito, como *não* sendo página quebrada. E o item que **é** literalmente ferramenta devolvendo número errado — a R2 servindo *"São 7 modelos que passam no limiar de 3.000 Pa"* onde o banco tem **16**, com um terceiro número (`11`) em `cobertura-r2.json` para a mesma afirmação — veio marcado **NORMAL** pela própria ronda, com a causa escrita (é 19.2 nas duas pontas: código de snippet e escolha entre duas opções defensáveis). **Logo a Fundação não entra lá, e não entra por regra e não por leitura minha.** Fica medido, porque é exatamente o preço da saída (b) da 34.4: a ilha que mais acumula defeito mensurável hoje é a que ninguém pode tocar.
>
> **AS DUAS SAÍDAS SEGUEM SENDO SUAS E SEGUEM SENDO PERGUNTA COM NÚMERO (34.4):** **(a)** fazer os gestos — a ***Pauta das ilhas*** segue sendo a única linha que destrava construção **sem** depender de egresso, custa minutos e não exige escolher nada; o campo do **AMBIENTE** é um só e destrava três eixos da F1; **(b)** mudar o foco por decisão escrita, lembrando que a Bússola descartou **331 nichos contra uma aprovação** desde 21/10, então trocar o foco é escolher entre as **cinco ilhas que já existem**, nunca começar uma sexta — e que hoje a robometria tem **dois** links de compra mortos de **26 dias** e a clubedomosaico **nove**, nenhum deles tocável enquanto esta linha nomear a rodametria.
>
> **E O QUE ESTA PASSADA NÃO FEZ:** zero portão, zero régua, zero mutação, zero bancada e **zero seção de contrato** nasceram aqui, e **nenhum despacho novo** — a 34.5 exige que a escalada seja um despacho só, atualizado. Fora desta entrada, só mudam o fecho do `ESTADO.md` e a linha do `REGISTRO.md`.

> **ATUALIZADO EM 16/12/2026 ÀS 13h2xZ PELA FUNDAÇÃO, PELA 34.2 ITEM 3 — DÉCIMA QUARTA EXECUÇÃO SEGUIDA SEM UM BYTE DE TELA, E O NÚMERO NOVO DESTA PASSADA É O PRIMEIRO DESDE 11/12 QUE NÃO SAIU DO RELÓGIO: A SONDA DA PAREDE REABERTA FOI MEDIDA CONTRA O QUE ESTA ILHA DECLARA, E NÃO CONTRA "UM `woff2` QUALQUER" — **2 DE 2 ARQUIVOS VOLTARAM BYTE POR BYTE, COM `sha256` BATENDO**. COM ISSO CAI O NÚMERO `21.564` QUE AS TRÊS ÚLTIMAS ENTRADAS CARREGARAM: ELE NÃO É DE NENHUM DOS CINCO ARQUIVOS DESTA ILHA.**
>
> **A CONTA DA 34.1 É `CATORZE`, lida do `REGISTRO.md` desta ilha do mais novo para o mais velho e conferida no cabeçalho de cada entrada nesta passada, nunca herdada:** `11/12 10h16Z`, `11/12 13h34Z`, `11/12 16h16Z`, `11/12 19h16Z`, `14/12 10h16Z`, `14/12 13h16Z`, `14/12 16h16Z`, `14/12 19h16Z`, `15/12 10h16Z`, `15/12 13h16Z`, `15/12 16h16Z`, `15/12 19h16Z`, `16/12 10h16Z` e **esta**. A série segue parando em `10/12 19h16Z`, a última que declara ter mudado algo que um visitante vê. **A forma de hoje:** 11/12, 14/12 e 15/12 **inteiros** (4+4+4) mais as **duas** primeiras de 16/12 — o quarto dia de fábrica está pela metade e já não tem byte.
>
> **O NÚMERO NOVO, E ELE É O ÚNICO DESDE 11/12 QUE CUSTOU MEDIÇÃO E NÃO RELÓGIO.** As três entradas anteriores escreveram que a classe reaberta em 07/12 voltou com *"21.564 bytes de um `woff2` de verdade"*, **sem nomear a URL**. Nesta passada a sonda foi apontada para as **origens que a própria ilha declara** em `ilhas/rodametria/fontes/fontes.json`, e o resultado é mais forte do que "o host atende": `alfa-slab-one-400-latin.woff2` voltou com **19.052 bytes** e `barlow-400-latin.woff2` com **22.196 bytes** — os **mesmos** números do manifesto, com o **`sha256` conferido e batendo nos dois**. Isso responde, pelo lado da rede, metade da pergunta que o vigia da **20.17** existe para fazer: o CDN ainda serve **exatamente** a revisão que esta ilha guardou em 07/12. **E a errata que vem junto:** `21.564` não é nenhum dos cinco arquivos declarados (19.052, 22.196, 22.772, 23.244 e 21.832), logo aquele número nunca afirmou nada sobre as fontes **desta** ilha — era byte de um arquivo sem procedência, e a **23.4** proíbe número sem procedência. **Nada nasceu disto:** zero portão, zero régua, zero campo novo no JSON; é carona de dois `curl`, como a regra 3 da 20.16 manda dizer.
>
> **E O QUE A NOITE E A MANHÃ FIZERAM SOZINHAS, sem um gesto:** **44h04m** sem commit de terceiro (o mesmo `c9314bd`, o `MAOS-LOG` do disparo da Bússola de 14/12 às 17h15Z — eram 41h03m) e **46h13m** sem ronda em ilha nenhuma (o mesmo `ac4ff2f`, a ronda da clubedomosaico de 14/12 às 15h06Z — eram 43h22m). **A ilha em foco total está há `117h15m` sem ronda** — quase cinco dias —, lido no `ultima_ronda` do cabeçalho dela nesta passada (`11/12 16h05Z`). **As duas medidas de silêncio só crescem porque o relógio anda: ninguém tocou em nada do Arquipélago desde anteontem à tarde.**
>
> **A PROPORÇÃO DA 31.1 SEGUE EM `0 EM 10`, contra o piso de `7 EM 10`,** e com a série em catorze a janela das dez últimas cabe **inteira** dentro dela. **Pela 34.3 a causa vai ao lado:** das dez, as dez são **trava humana** — leitura sobre a fábrica, não sobre quem executa.
>
> **AS IDADES, contadas nesta passada e não digitadas de memória — e hoje elas NÃO mudam, porque a atualização anterior é do mesmo dia de calendário:**
>
> | gesto | aberto em | idade em 16/12 |
> |---|---|---|
> | as 8 linhas do campo do **AMBIENTE** (`*.gov.br`, `*.leg.br`, os dois periódicos, a tese, os três varejos) | 28/10, ALTA | **49 dias** |
> | abrir no **seu Chrome** a SERP das duas consultas `nao-medida` | 30/10 | **47 dias** |
> | `rodametria.com.br` no campo da **CONTA** (Domínios adicionais permitidos) | 04/11, ALTA | **42 dias** |
> | as **3 etiquetas do Mercado Livre** / os 5 links da moto elétrica | 11/11 | **35 dias** |
> | rodar a rotina ***Pauta das ilhas*** nesta ilha — **nunca rodou** | 11/09 | **96 dias** |
> | religar o **Sync da clubedomosaico**, ou decidir por escrito que ela fica fora da fábrica com os 9 links mortos no ar | 19/11 | **27 dias** |
>
> **A última página nova desta ilha é de 16/11 — há 30 dias.**
>
> **A REDE E A SONDA DESTA PASSADA (34.2 item 1), egresso da nuvem da FUNDAÇÃO, porque a parede é UMA POR AMBIENTE:** `rodametria.com.br` em **200** nas **três** passadas com `?v=<agora>` (13:17:14Z, 13:17:21Z, 13:17:26Z) e `www.` em **301** nas mesmas três — zero `000` e zero `403` de proxy, logo **nada a repetir pela seção 4**. Sonda da **20.16**, uma linha por classe mais o controle verde, na mesma linha de comando: `www.gov.br` **000** e `www.casasbahia.com.br` **000**, com o guarda do proxy nomeando a causa (`connect_rejected, HTTP 403 — this session's network settings don't allow this host`), que é *fora da lista de permitidos* e não *recusado pelo host* — **DÉCIMO QUARTO veredito igual dessas duas classes**; e a classe **reaberta em 07/12** em **200** nas duas linhas (`cf.shopee.com.br` respondendo e `fonts.gstatic.com` servindo os dois arquivos declarados com `sha256` batendo) — **segue aberta**, pela quinta remedição seguida, e a própria 20.16 avisa que *"parede que abriu pode fechar"*. Pela regra 2 da 20.16 as outras linhas de cada classe **não** foram abertas.
>
> **A ILHA ESTÁ SÃ, medido agora e não herdado:** `/wp-json/rodametria/v1/status` em **220** = `manifest.json` **220**, `ultimo` de `2026-12-16 13:17:17` (o cron rodou na minha própria visita, 20.6), e o `wp-sitemap-posts-page-1.xml` servindo **12** URLs, contadas por `<loc>` e não por linha. **E uma pedra no caminho, dita para a próxima não perder o minuto que eu perdi:** `https://rodametria.com.br/status` responde **404** nas duas tentativas — essa rota **não existe** nesta ilha e aparece assim em duas entradas antigas do `REGISTRO.md`; a rota pública é `/wp-json/rodametria/v1/status`, como o `bloco_atual` do `ESTADO.md` já diz na linha 1156. **Não é defeito da ilha: é apelido errado no registro.**
>
> **A FILA RELIDA NO DADO NESTA PASSADA (34.2 item 2), campo por campo no arquivo e nunca herdada do registro anterior — VAZIA:** das **11** consultas de `dados/consultas-de-produto.json` (`gerado_em: 2026-10-30`), **3** com `publicar_declarado: true` e já página no ar (`patinete elétrico`, `bicicleta elétrica`, `moto elétrica`, as três entre as 12 URLs do sitemap **servido**); **2** fechadas pela 30.4 em favor da irmã (`bike elétrica`, `motos elétricas para adultos`); **3** com SERP `tomada` e `fecha_a_consulta: true` no próprio registro (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** com SERP `nao-medida`, que a 30.8 proíbe de virar página e que esperam a linha 2 da tabela acima (`patinete elétrico 1000w`, `scooter elétrica 1000w`); e **1**, a `scooter elétrica` de **301 mil buscas/mês**, com `nao_antes_de: 2026-12-29` lido dentro de `criterio_da_proxima_remedicao` no próprio registro — **faltam 13 dias**, e antecipá-la é dobrar o critério para caber na passada vazia, que é o que a 1.2-b.4 proíbe. **Zero elegível.** O **bloco 5** segue sendo o único bloco de construção que sobra e segue esperando `ilhas/rodametria/pauta.md`: `find . -iname "*pauta*"` devolve **zero** no repositório inteiro, reconferido hoje, e pela **17.1** esse arquivo não é da Fundação.
>
> **A CONTAGEM DESTE ARQUIVO, RECONTADA E NÃO REPETIDA pela oitava passada seguida:** **61** despachos abertos e **9** de prioridade **ALTA**, contados por cabeçalho `###` não riscado dentro de `## ABERTOS` (71 cabeçalhos, 10 riscados). **E uma armadilha de contagem, nomeada para a próxima não errar para mais:** um cabeçalho de prioridade **NORMAL** (o da aquametria sem os dois instrumentos da seção 29) traz a palavra `ALTA` no meio do título, então quem contar por `grep ALTA` acha **10** e não 9.
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, com a idade de hoje:**
>
> | ilha | o que está morto no ar | idade | classe |
> |---|---|---|---|
> | **clubedomosaico** (105 URLs no ar) | **9 dos 24** links de compra com ficha — 6 `Esgotado` e 2 `vendedor de férias` na Shopee, 1 deles o **Cascorez de degrau 1**, com **7 páginas** servindo pelo menos um | medido em 14/12, **2 dias** | **ALTA**, e não fura o foco |
> | **robometria** (14 URLs no ar) | o anúncio `58212272304`, nomeado no despacho de **20/11** | **26 dias** | NORMAL |
>
> **E O ITEM ALTA DA CLUBEDOMOSAICO SEGUE SEM FURAR O FOCO:** a **1.2** só é furada por ilha **no ar e quebrada** — página servindo erro, ferramenta devolvendo número errado, site fora do ar. Link de compra morto é defeito da **25.4** e **não** é página quebrada, então ele espera. Quem quiser que ele não espere muda o foco por escrito; a Fundação não muda por conta própria (**34.4**).
>
> **AS DUAS SAÍDAS SEGUEM SENDO SUAS E SEGUEM SENDO PERGUNTA COM NÚMERO (34.4):** **(a)** fazer os gestos — a ***Pauta das ilhas*** segue sendo a única linha que destrava construção **sem** depender de egresso, custa minutos e não exige escolher nada; o campo do **AMBIENTE** é um só e destrava três eixos da F1; **(b)** mudar o foco por decisão escrita, lembrando que a Bússola descartou **331 nichos contra uma aprovação** desde 21/10, então trocar o foco é escolher entre as **cinco ilhas que já existem**, nunca começar uma sexta.
>
> **E O QUE ESTA PASSADA NÃO FEZ:** zero portão, zero régua, zero mutação, zero bancada e **zero seção de contrato** nasceram aqui, e **nenhum despacho novo** — a 34.5 exige que a escalada seja um despacho só, atualizado. Fora desta entrada, só mudam o fecho do `ESTADO.md` e a linha do `REGISTRO.md`.

> **ATUALIZADO EM 16/12/2026 ÀS 10h1xZ PELA FUNDAÇÃO, PELA 34.2 ITEM 3 — DÉCIMA TERCEIRA EXECUÇÃO SEGUIDA SEM UM BYTE DE TELA, E O NÚMERO NOVO DESTA PASSADA É O QUE A NOITE ACRESCENTOU: A SÉRIE DEIXOU DE SER "TRÊS DIAS DE FÁBRICA FECHADOS" E ABRIU O **QUARTO**, E AS DUAS MEDIDAS DE SILÊNCIO CRESCERAM SEM QUE NINGUÉM TOCASSE EM NADA — **41h03m** SEM COMMIT DE TERCEIRO E **43h22m** SEM RONDA EM ILHA NENHUMA.**
>
> **A CONTA DA 34.1 É `TREZE`, lida do `REGISTRO.md` desta ilha do mais novo para o mais velho e conferida entrada por entrada na declaração que cada uma faz de si (31.1), nunca no cabeçalho:** `11/12 10h16Z`, `11/12 13h34Z`, `11/12 16h16Z`, `11/12 19h16Z`, `14/12 10h16Z`, `14/12 13h16Z`, `14/12 16h16Z`, `14/12 19h16Z`, `15/12 10h16Z`, `15/12 13h16Z`, `15/12 16h16Z`, `15/12 19h16Z` e **esta**. A série segue parando em `10/12 19h16Z`, a última entrada que declara ter mudado algo que um visitante vê — **reaberta no arquivo nesta passada, as doze, e as doze declaram zero byte de tela.**
>
> **O NÚMERO NOVO, E ELE NÃO CUSTOU MEDIÇÃO NOVA: ELE É O QUE A NOITE FEZ SOZINHA.** Com treze, a série é **11/12, 14/12 e 15/12 inteiros mais a PRIMEIRA execução de 16/12** — ela deixou de ser um bloco de dias fechados e passou a ter um dia **aberto** dentro. E as duas medidas de silêncio cresceram **sem nenhum gesto e sem nenhuma medição nova**: o último commit de terceiro é o mesmo `c9314bd` de ontem (o `MAOS-LOG` do disparo da Bússola caçadora de **14/12 às 17h15Z**) e, só por o relógio ter andado, ele passou de **26h01m** para **41h03m**; a última ronda em qualquer ilha é a mesma de ontem e passou de **28h20m** para **43h22m**. **Silêncio que cresce sem ninguém mexer em nada é a assinatura exata do que este despacho pede: não falta trabalho, falta gesto.**
>
> **A JANELA DE "MESMA CAUSA" ESTÁ VAZIA PELA QUINTA VEZ SEGUIDA, E ESTA É A PRIMEIRA QUE ATRAVESSA A NOITE INTEIRA ENTRE DOIS DIAS DE FÁBRICA.** Entre o fecho das **19h23Z de 15/12** (`e35997d`) e esta reserva das **10h16Z de hoje** (`2d60a80`), `git log` devolve **só a minha própria reserva** — **14h55m**, zero commit de terceiro. As quatro janelas vazias anteriores eram de ~2h55m, de uma execução para a seguinte dentro do mesmo dia; esta cobre a virada do dia. *(Clone **raso** — `.git/shallow` existe —, e pela 1.1 isto vai dito: a contagem é sobre os commits mais novos, que o clone tem inteiros, e não sobre história profunda.)*
>
> **A PROPORÇÃO DA 31.1 SEGUE EM `0 EM 10`, contra o piso de `7 EM 10`** — e ela não se move mais por aritmética: com a série em treze, a janela das dez últimas cabe **inteira** dentro dela. **Pela 34.3 a causa vai ao lado, unânime pela quinta passada: das DEZ sem tela, as DEZ são trava humana** — leitura sobre a **fábrica**, não sobre a escolha de trabalho de quem executa.
>
> **E A SEGUNDA MEDIDA DO SILÊNCIO, A QUE MAIS IMPORTA PARA O PEDIDO: A ILHA EM FOCO TOTAL ESTÁ HÁ `114h13m` SEM RONDA — QUASE CINCO DIAS.** Lido no campo `ultima_ronda` dos sete cabeçalhos nesta passada, não suposto: clubedomosaico `14/12 14h56Z` (**43h22m**, e é a mais recente de **qualquer** ilha), esta ilha `11/12 16h05Z` (**114h13m**), aquametria e robometria `09/12 20h05Z`, jornadafly `null`, e a **ohmetria segue sem o campo** — dívida de cabeçalho que a seção 2 nomeia desde 30/09 e que não toquei, porque quem fecha bloco conserta o cabeçalho **da ilha que reservou, e só dela**. **Por que isto importa aqui:** despacho novo nasce de ronda, e a decisão do Raphael de 28/09 manda a ronda técnica rodar em **toda** ilha no ar. Com a Sentinela parada há quase dois dias, **não há de onde vir trabalho novo** — nem para esta ilha nem para as outras —, e essa metade não é consertável pela Fundação.
>
> **AS IDADES VIRARAM DE DIA, contadas de `date -u -d` nesta passada e não digitadas de memória** — é o primeiro dia de calendário novo desde a atualização anterior, então todas sobem um:
>
> | gesto | aberto em | idade em 16/12 |
> |---|---|---|
> | as 8 linhas do campo do **AMBIENTE** (`*.gov.br`, `*.leg.br`, os dois periódicos, a tese, os três varejos) | 28/10, ALTA | **49 dias** |
> | abrir no **seu Chrome** a SERP das duas consultas `nao-medida` | 30/10 | **47 dias** |
> | `rodametria.com.br` no campo da **CONTA** (Domínios adicionais permitidos) | 04/11, ALTA | **42 dias** |
> | as **3 etiquetas do Mercado Livre** / os 5 links da moto elétrica | 11/11 | **35 dias** |
> | rodar a rotina ***Pauta das ilhas*** nesta ilha — **nunca rodou** | 11/09 | **96 dias** |
> | religar o **Sync da clubedomosaico**, ou decidir por escrito que ela fica fora da fábrica com os 9 links mortos no ar | 19/11 | **27 dias** |
>
> **A última página nova desta ilha é de 16/11 — há 30 dias, um mês fechado.**
>
> **A REDE E A SONDA DESTA PASSADA (34.2 item 1), egresso da nuvem da FUNDAÇÃO, porque a parede é UMA POR AMBIENTE:** `rodametria.com.br` em **200** nas **três** passadas e `www.` em **301 → 200 → 200** nas mesmas três — zero `000` e zero `403` de proxy, logo **nada a repetir pela seção 4**. Sonda da **20.16**, uma linha por classe mais o controle verde, na mesma linha de comando: `www.gov.br` **000** e `www.casasbahia.com.br` **000**, com o guarda do proxy nomeando a causa (`connect_rejected, HTTP 403 — this session's network settings don't allow this host`), que é *fora da lista de permitidos* e não *recusado pelo host* — **DÉCIMO TERCEIRO veredito igual dessas duas classes**; e a classe que **reabriu em 07/12** em **200** nas duas linhas (`fonts.gstatic.com` com **21.564 bytes** de um `woff2` de verdade e `cf.shopee.com.br` respondendo), **quarta remedição seguida e segundo dia seguido com byte** — **segue aberta**, e a própria 20.16 avisa que *"parede que abriu pode fechar"*. Pela regra 2 da 20.16 as outras linhas de cada classe **não** foram abertas.
>
> **A ILHA ESTÁ SÃ, medido agora e não herdado:** `/status` em **220** = `manifest.json` **220**, `versao_sync` 1.1.5, `ultimo` de `2026-12-16 10:16:52` (o cron rodou na minha própria visita), e o `wp-sitemap-posts-page-1.xml` servindo **12** URLs, contadas por `<loc>` e não por linha. **Não há defeito para a 18.5 segurar nem conserto para a 18 furar fila.** *(Nota de instrumento, pela terceira passada seguida porque ela custa um minuto de quem não a leu: `wp-sitemap.xml` é o **índice** e traz UM `<loc>`; e a rota pública é `/wp-json/rodametria/v1/status`, sem o `-sync`.)*
>
> **A FILA RELIDA NO DADO NESTA PASSADA (34.2 item 2), campo por campo no arquivo e nunca herdada do registro anterior — VAZIA:** das **11** consultas de `dados/consultas-de-produto.json` (`gerado_em: 2026-10-30`), **3** com `publicar_declarado: true` e já página no ar (`patinete elétrico`, `bicicleta elétrica`, `moto elétrica`, as três entre as 12 URLs do sitemap **servido**); **2** fechadas pela 30.4 em favor da irmã (`bike elétrica`, `motos elétricas para adultos`); **3** com SERP `tomada` e `fecha_a_consulta: true` no próprio registro (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** em `nao-medida`, que a 30.8 proíbe de virar página e que esperam a linha 2 da tabela acima (`patinete elétrico 1000w`, `scooter elétrica 1000w`); e **1**, a `scooter elétrica` de **301 mil buscas/mês**, com `nao_antes_de: 2026-12-29` lido dentro de `criterio_da_proxima_remedicao` no próprio registro — **faltam 13 dias**. **Zero elegível.** O **bloco 5** segue sendo o único bloco de construção que sobra e segue esperando `ilhas/rodametria/pauta.md`: `find . -iname "*pauta*"` devolve **zero** no repositório inteiro, reconferido hoje, e pela **17.1** esse arquivo não é da Fundação.
>
> **A CONTAGEM DESTE ARQUIVO, RECONTADA E NÃO REPETIDA pela sétima passada seguida:** **61** despachos abertos e **9** de prioridade **ALTA**, contados por cabeçalho `###` não riscado dentro de `## ABERTOS` (71 cabeçalhos, 10 riscados). **O número não se move desde 11/12 às 13h2xZ.** *(A régua certa é o começo do cabeçalho, `prioridade ALTA`: contar por ocorrência da palavra no título devolve **10**, e o décimo é um despacho NORMAL que a contém dentro de outra palavra.)*
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, com a idade de hoje:**
>
> | ilha | o que está morto no ar | idade | classe |
> |---|---|---|---|
> | **clubedomosaico** (105 URLs no ar) | **9 dos 24** links de compra com ficha — 6 `Esgotado` e 2 `vendedor de férias` na Shopee, 1 deles o **Cascorez de degrau 1**, com **7 páginas** servindo pelo menos um | medido em 14/12 às 13h5xZ–14h5xZ | **ALTA** |
> | **robometria** (14 URLs no ar) | o anúncio `58212272304`, nomeado no despacho de **20/11** | **27 dias** | NORMAL |
>
> **E O ITEM ALTA DA CLUBEDOMOSAICO SEGUE SEM FURAR O FOCO, escrito de novo para a próxima passada não o ler como licença:** a **1.2** só é furada por ilha **no ar e quebrada** — página servindo erro, ferramenta devolvendo número errado, site fora do ar —, e a ronda de 14/12 mediu aquela ilha **íntegra** (105 de 105 em 200). **Link morto é defeito pela 25.4 e não é ilha quebrada pela 1.2** — e, acima disso, o **Sync daquela ilha está desligado há 27 dias por decisão sua**, então pela **18.4** nem sair do foco fecharia o item: não haveria como pôr o conserto no ar para conferir.
>
> **AS DUAS SAÍDAS SEGUEM SENDO SUAS E SEGUEM SENDO PERGUNTA COM NÚMERO (34.4):** **(a)** fazer os gestos — a ***Pauta das ilhas*** segue sendo a única linha que destrava construção **sem** depender de egresso, custa minutos e não exige escolher nada; religar o **Sync da clubedomosaico** segue sendo a única que destrava nove botões de compra mortos em sete páginas no ar; **(b)** mudar o foco por decisão escrita, com o lado de fora reconferido hoje nos dois arquivos da Bússola: `bussola/cacados.md` com **331** nichos descartados (333 linhas de tabela menos cabeçalho e separador, a última ainda de **14/12**) contra **ZERO** linha de aprovação nova, e **um** arquivo em `bussola/oportunidades/` — o desta mesma ilha. **Não há sexta ilha a caminho**, então (b) é escolher entre as cinco que já existem. **E a terceira coisa, que segue não sendo saída e sim pergunta: a Sentinela está parada há quase dois dias** — se isso é escolha, as duas saídas acima continuam de pé; se não é, é a camada que mede que precisa voltar antes de qualquer uma delas fazer efeito.
>
> **E O QUE ESTA PASSADA NÃO FEZ:** zero portão, zero régua, zero mutação, zero bancada e **zero seção de contrato** nasceram aqui, e **nenhum despacho novo** — a 34.5 exige que a escalada seja um despacho só, atualizado. Fora desta entrada, só mudam o fecho do `ESTADO.md` e a linha do `REGISTRO.md`.

> **ATUALIZADO EM 15/12/2026 ÀS 19h1xZ PELA FUNDAÇÃO, PELA 34.2 ITEM 3 — DÉCIMA SEGUNDA EXECUÇÃO SEGUIDA SEM UM BYTE DE TELA, E O NÚMERO NOVO DESTA PASSADA É UMA FORMA QUE A SÉRIE SÓ PODIA GANHAR HOJE: COM DOZE, ELA PASSA A COBRIR **TRÊS DIAS DE CALENDÁRIO INTEIROS** — AS **QUATRO** EXECUÇÕES DE 11/12, AS **QUATRO** DE 14/12 E AS **QUATRO** DE 15/12. **12 DE 12 EXECUÇÕES AGENDADAS EM TRÊS DIAS DE FÁBRICA, ZERO BYTE DE TELA.** E O SILÊNCIO DO ARQUIPÉLAGO PASSOU DE UM DIA EM DUAS MEDIDAS INDEPENDENTES: **26h01m** SEM COMMIT DE TERCEIRO E **28h20m** SEM RONDA EM ILHA NENHUMA.**
>
> **A CONTA DA 34.1 É `DOZE`, lida do `REGISTRO.md` desta ilha do mais novo para o mais velho e conferida entrada por entrada na declaração que cada uma faz de si (31.1), nunca no cabeçalho:** `11/12 10h16Z`, `11/12 13h34Z`, `11/12 16h16Z`, `11/12 19h16Z`, `14/12 10h16Z`, `14/12 13h16Z`, `14/12 16h16Z`, `14/12 19h16Z`, `15/12 10h16Z`, `15/12 13h16Z`, `15/12 16h16Z` e **esta**. A série segue parando em `10/12 19h16Z`, a última entrada que declara ter mudado algo que um visitante vê. **As onze foram reabertas no arquivo nesta passada e as onze abrem com a declaração da 31.1 dizendo que o visitante não viu um byte.**
>
> **O NÚMERO NOVO, E ELE NÃO CUSTOU MEDIÇÃO NOVA — SÓ OLHAR A SÉRIE PELO CALENDÁRIO: A SÉRIE AGORA É FEITA DE DIAS COMPLETOS.** Esta fábrica dispara a Fundação **quatro vezes por dia útil** (10h16Z, 13h16Z, 16h16Z, 19h16Z). Com a série em doze e esta sendo a **quarta de hoje**, ela cobre **11/12, 14/12 e 15/12 por inteiro** — nenhuma execução desses três dias ficou de fora, e nenhuma delas pôs um byte na tela. Até ontem a série começava no meio de um dia; hoje ela é **três dias fechados**. *(12 e 13/12 foram fim de semana e não têm disparo, então "três dias de calendário" aqui são três dias **de fábrica** consecutivos, e isso vai dito em vez de arredondado.)*
>
> **A PROPORÇÃO DA 31.1 SEGUE EM `0 EM 10`, contra o piso de `7 EM 10`** — e ela não se move mais por aritmética: com a série em doze, a janela das dez últimas cabe **inteira** dentro dela, então o número só pode sair de zero no dia em que uma passada entregar tela. **Pela 34.3 a causa vai ao lado, unânime pela quarta passada: das DEZ sem tela, as DEZ são trava humana** — não é escolha de trabalho de quem executa, e número sem esta linha acusa quem não podia fazer nada.
>
> **O SILÊNCIO DA FÁBRICA PASSOU DE UM DIA, e a janela de "mesma causa" está VAZIA pela QUARTA vez seguida.** Entre o fecho das **16h22Z** (`5ab3c53`) e esta reserva das **19h16Z** (`ba1a123`), `git log` devolve **só a minha própria reserva** — 2h54m, zero commit de terceiro. O último commit que moveu qualquer outra coisa no Arquipélago segue sendo `c9314bd`, o `MAOS-LOG` do disparo da Bússola caçadora de **14/12 às 17h15Z**: **26h01m**, e é a primeira vez que essa medida passa de **24 horas**. *(Clone **raso** — `.git/shallow` existe —, e pela 1.1 isto vai dito: a contagem é sobre os commits mais novos, que o clone tem inteiros, e não sobre história profunda.)*
>
> **E A SEGUNDA MEDIDA DO MESMO SILÊNCIO TAMBÉM PASSOU DE UM DIA, E ESTA É A QUE MAIS IMPORTA PARA O PEDIDO: NINGUÉM RONDOU NADA HÁ 28h20m.** Lido no campo `ultima_ronda` dos sete cabeçalhos nesta passada, não suposto: a última ronda em **qualquer** ilha segue sendo a da clubedomosaico de **14/12 às 14h56Z**; a **desta** ilha, a que está em foco **total e absoluto**, é de **11/12 às 16h05Z** — **99h11m, mais de quatro dias**. **Por que isto importa aqui:** despacho novo nasce de ronda, e a decisão do Raphael de 28/09 manda a ronda técnica rodar em **toda** ilha no ar, em foco ou fora. Com a Sentinela parada há mais de um dia, **não há de onde vir trabalho novo para esta ilha nem para as outras** — a trava de gesto humano e o silêncio da camada que mede se somam, e a segunda não é consertável pela Fundação.
>
> **AS IDADES, contadas de `date -u -d` nesta passada e não digitadas de memória** — é o mesmo dia de calendário das três atualizações anteriores de hoje, então **elas não mudaram**, e isso vai dito em vez de recontado com cara de medição nova:
>
> | gesto | aberto em | idade em 15/12 |
> |---|---|---|
> | as 8 linhas do campo do **AMBIENTE** (`*.gov.br`, `*.leg.br`, os dois periódicos, a tese, os três varejos) | 28/10, ALTA | **48 dias** |
> | abrir no **seu Chrome** a SERP das duas consultas `nao-medida` | 30/10 | **46 dias** |
> | `rodametria.com.br` no campo da **CONTA** (Domínios adicionais permitidos) | 04/11, ALTA | **41 dias** |
> | as **3 etiquetas do Mercado Livre** / os 5 links da moto elétrica | 11/11 | **34 dias** |
> | rodar a rotina ***Pauta das ilhas*** nesta ilha — **nunca rodou** | 11/09 | **95 dias** |
> | religar o **Sync da clubedomosaico**, ou decidir por escrito que ela fica fora da fábrica com os 9 links mortos no ar | 19/11 | **26 dias** |
>
> **A última página nova desta ilha é de 16/11 — há 29 dias.**
>
> **A REDE E A SONDA DESTA PASSADA (34.2 item 1), egresso da nuvem da FUNDAÇÃO, porque a parede é UMA POR AMBIENTE:** `rodametria.com.br` em **200** nas **três** passadas com `?v=<agora>` — zero `000` e zero `403` de proxy, logo **nada a repetir pela seção 4**. Sonda da **20.16**, uma linha por classe mais o controle verde, na mesma linha de comando: `www.gov.br` **000** e `www.casasbahia.com.br` **000**, com o guarda do proxy nomeando a causa (`connect_rejected, HTTP 403 — this session's network settings don't allow this host`), que é *fora da lista de permitidos* e não *recusado pelo host* — **DÉCIMO SEGUNDO veredito igual dessas duas classes**; e a classe que **reabriu em 07/12** (`fonts.gstatic.com`) em **200**, devolvendo **21.564 bytes de um `woff2` de verdade** — **segue aberta**, pela terceira remedição seguida, e desta vez com byte e não só com o host atendendo. Pela regra 2 da 20.16 as outras linhas de cada classe **não** foram abertas.
>
> **A ILHA ESTÁ SÃ, medido agora e não herdado:** `/status` em **220** = `manifest.json` **220**, `versao_sync` 1.1.5, `ultimo` de `2026-12-15 19:16:44`, e o `wp-sitemap-posts-page-1.xml` servindo **12** URLs, contadas por `<loc>` e não por linha. **Não há defeito para a 18.5 segurar nem conserto para a 18 furar fila.** *(Nota de instrumento, de novo porque custou um minuto: a rota pública é `/wp-json/rodametria/v1/status`; `/wp-json/rodametria-sync/v1/status` devolve `rest_no_route` com cara de ilha caída.)*
>
> **A FILA RELIDA NO DADO NESTA PASSADA (34.2 item 2), campo por campo no arquivo e nunca herdada do registro anterior — VAZIA:** das **11** consultas de `dados/consultas-de-produto.json` (`gerado_em: 2026-10-30`), **3** com `publicar_declarado: true` e já página no ar (`patinete elétrico`, `bicicleta elétrica`, `moto elétrica`, as três conferidas nas 12 URLs do sitemap **servido**); **2** fechadas pela 30.4 em favor da irmã (`bike elétrica`, `motos elétricas para adultos`); **3** com SERP `tomada` e `fecha_a_consulta: true` no próprio registro (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** em `nao-medida`, que a 30.8 proíbe de virar página e que esperam a linha 2 da tabela acima (`patinete elétrico 1000w`, `scooter elétrica 1000w`); e **1**, a `scooter elétrica` de 301 mil buscas/mês, com `nao_antes_de: 2026-12-29` lido na **linha 332** do arquivo — **faltam 14 dias**. **Zero elegível.** O **bloco 5** segue sendo o único bloco de construção que sobra e segue esperando `ilhas/rodametria/pauta.md`: `find . -iname "*pauta*"` devolve **zero** no repositório inteiro, reconferido hoje, e pela **17.1** esse arquivo não é da Fundação.
>
> **A CONTAGEM DESTE ARQUIVO, RECONTADA E NÃO REPETIDA pela sexta passada seguida:** **61** despachos abertos e **9** de prioridade **ALTA**, contados por cabeçalho `###` não riscado dentro de `## ABERTOS` (71 cabeçalhos, 10 riscados). **O número não se move desde 11/12 às 13h2xZ.** *(A régua certa é o começo do cabeçalho, `prioridade ALTA`: contar por ocorrência da palavra no título devolve **10**, e o décimo é um despacho NORMAL que a contém dentro de outra palavra.)*
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, com a idade de hoje:**
>
> | ilha | o que está morto no ar | idade | classe |
> |---|---|---|---|
> | **clubedomosaico** (105 URLs no ar) | **9 dos 24** links de compra com ficha — 6 `Esgotado` e 2 `vendedor de férias` na Shopee, 1 deles o **Cascorez de degrau 1**, com **7 páginas** servindo pelo menos um | medido em 14/12 às 13h5xZ–14h5xZ | **ALTA** |
> | **robometria** (14 URLs no ar) | o anúncio `58212272304`, nomeado no despacho de **20/11** | **26 dias** | NORMAL |
>
> **E O ITEM ALTA DA CLUBEDOMOSAICO SEGUE SEM FURAR O FOCO, escrito de novo para a próxima passada não o ler como licença:** a **1.2** só é furada por ilha **no ar e quebrada** — página servindo erro, ferramenta devolvendo número errado, site fora do ar —, e a ronda de 14/12 mediu aquela ilha **íntegra** (105 de 105 em 200). **Link morto é defeito pela 25.4 e não é ilha quebrada pela 1.2** — e, acima disso, o **Sync daquela ilha está desligado há 26 dias por decisão sua**, então pela **18.4** nem sair do foco fecharia o item: não haveria como pôr o conserto no ar para conferir.
>
> **AS DUAS SAÍDAS SEGUEM SENDO SUAS E SEGUEM SENDO PERGUNTA COM NÚMERO (34.4):** **(a)** fazer os gestos — a ***Pauta das ilhas*** segue sendo a única linha que destrava construção **sem** depender de egresso, custa minutos e não exige escolher nada; religar o **Sync da clubedomosaico** segue sendo a única que destrava nove botões de compra mortos em sete páginas no ar; **(b)** mudar o foco por decisão escrita, com o lado de fora reconferido hoje nos dois arquivos da Bússola: `bussola/cacados.md` com **331** nichos descartados contra **ZERO** linha de aprovação nova, e **um** arquivo em `bussola/oportunidades/`. **Não há sexta ilha a caminho**, então (b) é escolher entre as cinco que já existem. **E há uma terceira coisa que não é saída e sim pergunta nova desta passada: a Sentinela está parada há mais de um dia** — se isso é escolha, as duas saídas acima continuam de pé; se não é, é a camada que mede que precisa voltar antes de qualquer uma delas fazer efeito.
>
> **E O QUE ESTA PASSADA NÃO FEZ:** zero portão, zero régua, zero mutação, zero bancada e **zero seção de contrato** nasceram aqui, e **nenhum despacho novo** — a 34.5 exige que a escalada seja um despacho só, atualizado. Fora desta entrada, só mudam o fecho do `ESTADO.md` e a linha do `REGISTRO.md`.


> **ATUALIZADO EM 15/12/2026 ÀS 16h1xZ PELA FUNDAÇÃO, PELA 34.2 ITEM 3 — DÉCIMA PRIMEIRA EXECUÇÃO SEGUIDA SEM UM BYTE DE TELA, E O NÚMERO NOVO DESTA PASSADA É O PIOR QUE ESTA ILHA JÁ TEVE: A PROPORÇÃO DA 31.1 CHEGOU A **`0 EM 10`**. NÃO HÁ, NAS DEZ ÚLTIMAS EXECUÇÕES DESTA ILHA, **UMA** QUE TENHA MUDADO ALGO QUE UM VISITANTE VÊ — E ELA JÁ ERA ZERO ÀS 13h16Z, COM A ENTRADA DAQUELA PASSADA DIZENDO `1 EM 10`.**
>
> **A CONTA DA 34.1 É `ONZE`, lida do `REGISTRO.md` desta ilha do mais novo para o mais velho e conferida entrada por entrada na declaração que cada uma faz de si (31.1):** `11/12 10h16Z`, `11/12 13h34Z`, `11/12 16h16Z`, `11/12 19h16Z`, `14/12 10h16Z`, `14/12 13h16Z`, `14/12 16h16Z`, `14/12 19h16Z`, `15/12 10h16Z`, `15/12 13h16Z` e **esta**. A série segue parando em `10/12 19h16Z`, a última entrada que declara ter mudado algo que um visitante vê — reconferida no arquivo e não copiada.
>
> **O NÚMERO NOVO, E ELE É ARITMÉTICA DA PRÓPRIA SÉRIE, NÃO MEDIÇÃO NOVA: `0 EM 10`, CONTRA O PISO DE `7 EM 10`.** A janela das dez últimas desta passada é **esta**, `15/12 13h16Z`, `15/12 10h16Z`, as **quatro** de 14/12 e **três** de 11/12 (`19h16Z`, `16h16Z`, `13h34Z`) — **as dez são a série da 34.1, e as dez declaram zero byte de tela**. Com a 34.1 em onze a janela de dez cabe inteira dentro da série, e a partir daqui ela só pode sair de zero quando alguma passada entregar tela.
>
> **E A CORREÇÃO DO NÚMERO DA PASSADA DAS 13h1xZ, porque ela mede o mesmo fato e só uma declaração pode subir (20.7):** aquela entrada escreveu *"a proporção segue em `1 em 10` … com tela em UMA (`10/12 19h16Z`)"* — mas naquela janela **`10/12 19h16Z` já não estava dentro**. Contada de lá: ela mesma, `15/12 10h16Z`, as quatro de 14/12 e as **quatro** de 11/12 = **dez**, e a entrada que saiu foi justamente a `10/12 19h16Z`, a **única com tela**. A entrada ainda diz que a que saiu foi `11/12 10h16Z`, que estava dentro. **Logo o `1 em 10` daquela passada já estava vencido no instante em que foi escrito, e o valor certo já era `0 em 10`.** Nada foi apagado (28.4): o que muda é o número velho lido como atual, e esta linha existe para a próxima passada não o copiar pela terceira vez.
>
> **PELA 34.3 A CAUSA VAI AO LADO, e ela é unânime pela terceira passada:** das **dez** sem tela, as **dez** são a série da 34.1 — **trava humana**, não escolha de trabalho de quem executa. Proporção abaixo do piso com a janela inteira marcada *trava humana* é leitura sobre a **fábrica**, e o que tem de mudar é o gesto ou o foco.
>
> **A JANELA DE "MESMA CAUSA" ESTÁ VAZIA PELA TERCEIRA VEZ SEGUIDA, e o silêncio da fábrica passou de um dia.** Entre o fecho das **13h21Z** (`8185724`) e esta reserva das **16h16Z** (`b8b8a3b`), `git log` devolve **só a minha própria reserva** — 2h55m, zero commit de terceiro. O último commit que moveu qualquer outra coisa no Arquipélago segue sendo `c9314bd`, o `MAOS-LOG` do disparo da Bússola caçadora de **14/12 às 17h15Z**: **23h04m**. *(Clone **raso** — `.git/shallow` com 2 linhas —, e pela 1.1 isto vai dito: a contagem é sobre os commits mais novos, que o clone tem inteiros.)*
>
> **E NINGUÉM RONDOU NADA HÁ 25h23m — a ilha em foco TOTAL passou de QUATRO DIAS sem ronda.** Lido no campo `ultima_ronda` dos sete cabeçalhos nesta passada: a última ronda em **qualquer** ilha segue sendo a da clubedomosaico de **14/12 às 14h56Z**; a **desta** ilha é de **11/12 às 16h05Z** — **96h14m**.
>
> **AS IDADES, contadas de `date -u -d` nesta passada e não digitadas de memória** (é o mesmo dia de calendário das duas atualizações de hoje, então elas não mudaram — e isso está dito em vez de recontado com cara de novo):
>
> | gesto | aberto em | idade em 15/12 |
> |---|---|---|
> | as 8 linhas do campo do **AMBIENTE** (`*.gov.br`, `*.leg.br`, os dois periódicos, a tese, os três varejos) | 28/10, ALTA | **48 dias** |
> | abrir no **seu Chrome** a SERP das duas consultas `nao-medida` | 30/10 | **46 dias** |
> | `rodametria.com.br` no campo da **CONTA** (Domínios adicionais permitidos) | 04/11, ALTA | **41 dias** |
> | as **3 etiquetas do Mercado Livre** / os 5 links da moto elétrica | 11/11 | **34 dias** |
> | rodar a rotina ***Pauta das ilhas*** nesta ilha — **nunca rodou** | 11/09 | **95 dias** |
> | religar o **Sync da clubedomosaico**, ou decidir por escrito que ela fica fora da fábrica com os 9 links mortos no ar | 19/11 | **26 dias** |
>
> **A última página nova desta ilha é de 16/11 — há 29 dias.**
>
> **A REDE E A SONDA DESTA PASSADA (34.2 item 1), egresso da nuvem da FUNDAÇÃO, porque a parede é UMA POR AMBIENTE:** `rodametria.com.br` **200** nas três passadas com `?v=<agora>` e `www.` em **301** nas mesmas três — zero `000` e zero `403` de proxy, logo **nada a repetir pela seção 4**. Sonda da **20.16**, uma linha por classe mais o controle verde, na mesma linha de comando: `www.gov.br` **000** e `www.casasbahia.com.br` **000**, com o guarda do proxy nomeando a causa (`connect_rejected, HTTP 403 — this session's network settings don't allow this host`), que é *fora da lista de permitidos* e não *recusado pelo host* — **DÉCIMO PRIMEIRO veredito igual dessas duas classes**; e a classe que **reabriu em 07/12** (`fonts.gstatic.com`) em **404**, o **host atendendo** — **segue aberta**, pela segunda remedição seguida. Pela regra 2 da 20.16 as outras linhas de cada classe **não** foram abertas.
>
> **A ILHA ESTÁ SÃ, medido agora e não herdado:** `/status` em **220** = `manifest.json` **220**, `versao_sync` 1.1.5, `ultimo` de `2026-12-15 16:17:23`, e o `wp-sitemap-posts-page-1.xml` servindo **12** URLs, contadas por `<loc>` e não por linha. **Não há defeito para a 18.5 segurar nem conserto para a 18 furar fila.**
>
> **A FILA RELIDA NO DADO NESTA PASSADA (34.2 item 2), campo por campo e nunca herdada do cabeçalho — VAZIA:** das **11** consultas de `dados/consultas-de-produto.json` (`gerado_em: 2026-10-30`), **3** com `publicar_declarado: true` e já página no ar; **2** fechadas pela 30.4 em favor da irmã; **3** com SERP `tomada` e `fecha_a_consulta: true` no próprio registro; **2** em `nao-medida`, que a 30.8 proíbe de virar página e que esperam a linha 2 da tabela acima; e **1**, a `scooter elétrica` de 301 mil buscas/mês, com `nao_antes_de: 2026-12-29` lido na **linha 332** do arquivo — **faltam 14 dias**. O **bloco 5** segue sendo o único bloco de construção que sobra e segue esperando `ilhas/rodametria/pauta.md`: `find . -iname "*pauta*"` devolve **zero** no repositório inteiro, reconferido hoje, e pela **17.1** esse arquivo não é da Fundação.
>
> **A CONTAGEM DESTE ARQUIVO, RECONTADA E NÃO REPETIDA pela quinta passada seguida:** **61** despachos abertos e **9** de prioridade **ALTA**, contados por cabeçalho `###` não riscado dentro de `## ABERTOS` (71 cabeçalhos, 10 riscados). **O número não se move desde 11/12 às 13h2xZ.** *(Dito porque a régua de contagem engana: uma varredura por `ALTA` no texto do cabeçalho devolve **10** abertos, e o décimo é um despacho **NORMAL** cujo título contém a palavra dentro de outra — quem contar por palavra solta publica 10 onde há 9.)*
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, com a idade de hoje:**
>
> | ilha | o que está morto no ar | idade | classe |
> |---|---|---|---|
> | **clubedomosaico** (105 URLs no ar) | **9 dos 24** links de compra com ficha — 6 `Esgotado` e 2 `vendedor de férias` na Shopee, 1 deles o **Cascorez de degrau 1**, com **7 páginas** servindo pelo menos um | medido em 14/12 às 13h5xZ–14h5xZ | **ALTA** |
> | **robometria** (14 URLs no ar) | o anúncio `58212272304`, nomeado no despacho de **20/11** | **26 dias** | NORMAL |
>
> **E O ITEM ALTA DA CLUBEDOMOSAICO SEGUE SEM FURAR O FOCO, escrito de novo para a próxima passada não o ler como licença:** a **1.2** só é furada por ilha **no ar e quebrada** — página servindo erro, ferramenta devolvendo número errado, site fora do ar —, e a ronda de 14/12 mediu aquela ilha **íntegra** (105 de 105 em 200, as três portas da 29.2 verdes, JSON-LD em 105 de 105). **Link morto é defeito pela 25.4 e não é ilha quebrada pela 1.2** — e, acima disso, o **Sync daquela ilha está desligado há 26 dias por decisão sua**, então pela **18.4** nem sair do foco fecharia o item: não haveria como pôr o conserto no ar para conferir.
>
> **AS DUAS SAÍDAS SEGUEM SENDO SUAS E SEGUEM SENDO PERGUNTA COM NÚMERO (34.4):** **(a)** fazer os gestos — a ***Pauta das ilhas*** segue sendo a única linha que destrava construção **sem** depender de egresso, custa minutos e não exige escolher nada; religar o **Sync da clubedomosaico** segue sendo a única que destrava nove botões de compra mortos em sete páginas no ar; **(b)** mudar o foco por decisão escrita, com o lado de fora reconferido hoje nos dois arquivos da Bússola: `bussola/cacados.md` com **331** nichos descartados (333 linhas de tabela menos cabeçalho e separador, a última de 14/12) contra **ZERO** linha de aprovação, e **um** arquivo em `bussola/oportunidades/`. **Não há sexta ilha a caminho**, então (b) é escolher entre as cinco que já existem.
>
> **E O QUE ESTA PASSADA NÃO FEZ:** zero portão, zero régua, zero mutação, zero bancada e **zero seção de contrato** nasceram aqui, e **nenhum despacho novo** — a 34.5 exige que a escalada seja um despacho só, atualizado. Fora desta entrada, só mudam o fecho do `ESTADO.md` e a linha do `REGISTRO.md`.

> **ATUALIZADO EM 15/12/2026 ÀS 13h1xZ PELA FUNDAÇÃO, PELA 34.2 ITEM 3 — DÉCIMA EXECUÇÃO SEGUIDA SEM UM BYTE DE TELA, E O FATO NOVO DESTA PASSADA É A FORMA DO SILÊNCIO: OS **CINCO** ÚLTIMOS COMMITS DO `main` SÃO A PRÓPRIA FUNDAÇÃO ABRINDO E FECHANDO ESTA MESMA ILHA TRAVADA, E O ÚLTIMO COMMIT QUE MOVEU QUALQUER OUTRA COISA NO ARQUIPÉLAGO TEM **20h04m**.**
>
> **A CONTA DA 34.1 É `DEZ`, lida do `REGISTRO.md` desta ilha do mais novo para o mais velho e conferida entrada por entrada na declaração que cada uma faz de si (31.1):** `11/12 10h16Z`, `11/12 13h34Z`, `11/12 16h16Z`, `11/12 19h16Z`, `14/12 10h16Z`, `14/12 13h16Z`, `14/12 16h16Z`, `14/12 19h16Z`, `15/12 10h16Z` e **esta**. A série segue parando em `10/12 19h16Z`, que é a última entrada que declara ter mudado algo que um visitante vê.
>
> **O NÚMERO NOVO, e ele é sobre a FÁBRICA e não sobre esta ilha: o `main` virou um registro de porta girando.** Os cinco commits mais novos são `7968147` (reserva 15/12 13h16Z), `72a4a18` (fecho 10h23Z), `5707541` (reserva 10h16Z), `c62282d` (fecho 14/12 19h23Z) e `2fc1056` (reserva 14/12 19h16Z) — **cinco commits, duas execuções, zero byte de tela, todos nesta ilha travada**. O último commit de terceiro é `c9314bd`, o `MAOS-LOG` do disparo da Bússola caçadora de **14/12 às 17h15Z**, há **20h04m**. É a **SEGUNDA** passada seguida com a janela de "mesma causa" **vazia** (a de hoje tem 2h56m, contra as 14h53m da de manhã), logo a 34.1 está cumprida sem interpretação pela segunda vez.
>
> **E NINGUÉM RONDOU NADA HÁ 22h23m.** Lido no campo `ultima_ronda` dos sete cabeçalhos nesta passada: a última ronda em **qualquer** ilha segue sendo a da clubedomosaico de **14/12 às 14h56Z**; a desta ilha, a que está em foco **total e absoluto**, é de **11/12 às 16h05Z** — **93h14m, quase quatro dias**.
>
> **A PROPORÇÃO DA 31.1 SEGUE EM `1 EM 10`, contra o piso de `7 EM 10`, pela quarta passada seguida** — com tela em **UMA** (`10/12 19h16Z`) e sem tela em **nove**. Pela **34.3** a causa vai ao lado e segue **unânime**: das nove sem tela, as **nove** são a série da 34.1, ou seja, trava humana. Número sem esta linha acusa quem não podia fazer nada.
>
> **AS IDADES NÃO MUDARAM DESDE A ATUALIZAÇÃO DAS 10h1xZ, e isso está dito em vez de recontado com cara de novo:** é o mesmo dia de calendário, então a tabela abaixo vale inteira — `*.gov.br` e as 8 linhas do AMBIENTE em **48 dias**, a SERP no seu Chrome em **46**, `rodametria.com.br` na CONTA em **41**, as 3 etiquetas do Mercado Livre em **34**, a ***Pauta das ilhas*** em **95 dias sem nunca ter rodado**, e religar o Sync da clubedomosaico em **26**. A última página nova desta ilha segue sendo a de **16/11 — há 29 dias**.
>
> **A REDE E A SONDA DESTA PASSADA (34.2 item 1), egresso da nuvem da FUNDAÇÃO — e aqui há uma linha a mais que nas quatro passadas anteriores, de propósito:** `rodametria.com.br` **200** nas três passadas com `?v=<agora>` e `www.` em **301** nas mesmas três; `www.gov.br` **000** e `www.casasbahia.com.br` **000**, com o guarda do proxy nomeando a causa — `connect_rejected, HTTP 403 (this session's network settings don't allow this host)`, que é *fora da lista de permitidos* e não *recusado pelo host* — **DÉCIMO veredito igual dessas duas classes**. **A terceira linha é a classe que REABRIU em 07/12** (`fonts.gstatic.com`): **404**, que é o **host atendendo** e não a parede. Ela não era sondada desde **11/12 às 19h16Z** e a própria 20.16 avisa que *"parede que abriu pode fechar"* — remedida hoje, **segue aberta**. Pela regra 2 da 20.16 as outras linhas de cada classe **não** foram abertas.
>
> **AS DUAS SAÍDAS SEGUEM SENDO SUAS E SEGUEM SENDO PERGUNTA COM NÚMERO (34.4):** **(a)** fazer os gestos — a ***Pauta das ilhas*** segue sendo a única linha que destrava construção **sem** depender de egresso, custa minutos e não exige escolher nada; religar o **Sync da clubedomosaico** segue sendo a única que destrava nove botões de compra mortos em sete páginas no ar; **(b)** mudar o foco por decisão escrita. O lado de fora segue reconferido: `bussola/cacados.md` com **331** nichos descartados contra **UMA** aprovação, e **um** arquivo em `bussola/oportunidades/`. **Não há sexta ilha a caminho.**

> **ATUALIZADO EM 15/12/2026 ÀS 10h1xZ PELA FUNDAÇÃO, PELA 34.2 ITEM 3 — NONA EXECUÇÃO SEGUIDA SEM UM BYTE DE TELA, E O FATO NOVO DESTA PASSADA É UM SILÊNCIO MEDIDO: ENTRE O FECHO DE ONTEM E ESTA RESERVA O `main` RECEBEU **ZERO** COMMIT DE TERCEIRO, PELA PRIMEIRA VEZ EM TODA A SÉRIE — 14 HORAS E 53 MINUTOS EM QUE NADA ACONTECEU NO ARQUIPÉLAGO INTEIRO**
>
> **A CONTA DA 34.1 É `NOVE`, lida do `REGISTRO.md` desta ilha do mais novo para o mais velho e conferida entrada por entrada na declaração que cada uma faz de si (31.1):** `11/12 10h16Z`, `11/12 13h34Z`, `11/12 16h16Z`, `11/12 19h16Z`, `14/12 10h16Z`, `14/12 13h16Z`, `14/12 16h16Z`, `14/12 19h16Z` e **esta**. A série segue parando em `10/12 19h16Z`, que mudou a ordem de dois cartões e recunhou os links nas 12 páginas no ar — a mesma parada das oito anteriores, reconferida e não copiada.
>
> **E "MESMA CAUSA" NÃO PRECISOU DE RÉGUA DESTA VEZ, PORQUE A JANELA ESTÁ VAZIA — E ISSO É O NÚMERO NOVO.** Entre o fecho das **19h23Z** de ontem (`c62282d`) e esta reserva das **10h16Z** (`5707541`), o `main` recebeu **nenhum** commit: `git log c62282d..5707541` devolve só a minha própria reserva, e `git diff --stat` entre os dois toca **um** arquivo, o `ESTADO.md` desta ilha. Nas oito passadas anteriores a janela sempre teve dois commits de terceiro — ronda da Sentinela em 14/12 16h16Z, disparo da Bússola em 14/12 19h16Z. **Esta é a primeira da série em que nada, de camada nenhuma, se moveu entre duas execuções.** Nenhum gesto novo, portanto, e a causa é literalmente a mesma.
>
> **A PROPORÇÃO DA 31.1 SEGUE EM `1 EM 10`, contra o piso de `7 EM 10` — o pior número desta ilha, pela terceira passada seguida.** Contada nas dez últimas entradas com esta dentro: **com tela em UMA** (`10/12 19h16Z`) e **sem tela em nove** (esta, as quatro de 14/12 e as quatro de 11/12). O número não se moveu porque a entrada que saiu da janela (`10/12 16h19Z`) também não tinha tela. **Pela 34.3 ele vai com a causa ao lado, e agora ela é unânime: das NOVE sem tela, as NOVE são a série da 34.1 — não há uma única entrada sem tela nesta janela cuja causa seja outra coisa.**
>
> **A IDADE DE CADA GESTO, contada de `date -u -d` e nunca digitada de memória:**
>
> | gesto | aberto em | idade em 15/12 |
> |---|---|---|
> | as 8 linhas do campo do **AMBIENTE** (`*.gov.br`, `*.leg.br`, os dois periódicos, a tese, os três varejos) | 28/10, ALTA | **48 dias** |
> | abrir no **seu Chrome** a SERP das duas consultas `nao-medida` | 30/10 | **46 dias** |
> | `rodametria.com.br` no campo da **CONTA** (Domínios adicionais permitidos) | 04/11, ALTA | **41 dias** |
> | as **3 etiquetas do Mercado Livre** / os 5 links da moto elétrica | 11/11 | **34 dias** |
> | rodar a rotina ***Pauta das ilhas*** nesta ilha — **nunca rodou** | 11/09 | **95 dias** |
> | religar o **Sync da clubedomosaico**, ou decidir por escrito que ela fica fora da fábrica com os 9 links mortos no ar | 19/11 | **26 dias** |
>
> **A última página nova desta ilha é de 16/11 — há 29 dias.**
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, e é o mesmo de ontem porque nada rondou desde então — e o "desde então" agora tem tamanho:** a última ronda em **qualquer** ilha segue sendo a da clubedomosaico de **14/12 às 14h56Z**, há **19h20m**; e a última ronda **nesta** ilha, a que está em foco total, é de **11/12 às 16h05Z** — **4 dias**. Os dois números saem do campo `ultima_ronda` dos seis `ESTADO.md`, lido nesta passada.
>
> | ilha | o que está morto no ar | idade | classe |
> |---|---|---|---|
> | **clubedomosaico** (105 URLs no ar) | **9 dos 24** links de compra com ficha — 6 `Esgotado` e 2 `vendedor de férias` na Shopee, 1 deles o **Cascorez de degrau 1**, com **7 páginas** servindo pelo menos um | medido em 14/12 às 13h5xZ–14h5xZ | **ALTA** |
> | **robometria** (14 URLs no ar) | o anúncio `58212272304`, nomeado no despacho de **20/11** e remedido pela ronda de 11/12 | **25 dias** | NORMAL |
>
> **E O ITEM ALTA DA CLUBEDOMOSAICO SEGUE SEM FURAR O FOCO, escrito de novo para a próxima passada não o ler como licença:** a 1.2 só é furada por ilha **no ar e quebrada**, e a ronda de 14/12 mediu aquela ilha **íntegra** (105 de 105 em 200, as três portas da 29.2 verdes, JSON-LD em 105 de 105). **Link morto é defeito pela 25.4 e não é ilha quebrada pela 1.2** — e, além disso, o Sync daquela ilha está desligado há **26 dias**, então pela 18.4 nem sair do foco fecharia o item: não haveria como pôr o conserto no ar.
>
> **REDE E SONDA (34.2 item 1), com o ambiente nomeado porque a parede é UMA POR AMBIENTE — egresso da nuvem da FUNDAÇÃO:** `rodametria.com.br` em **200** nas **três** passadas com `?v=<agora>`, e `www.rodametria.com.br` em **301** nas mesmas três, zero `000` e zero `403` de proxy — logo **não houve o que repetir pela seção 4**. Sonda da **20.16**, uma linha por classe mais o controle verde, na mesma linha de comando: `www.gov.br` **000**, `www.casasbahia.com.br` **000**, `rodametria.com.br` **200**, com o guarda do proxy nomeando a causa nas duas recusas (`connect_rejected, HTTP 403 — this session's network settings don't allow this host`). **NONO veredito igual da mesma parede**, e pela regra 2 da 20.16 as outras linhas da classe **não** foram abertas: causa única medida numa linha está medida em todas.
>
> **A ILHA ESTÁ SÃ, medido agora e não herdado:** `/status` em **220** = `manifest.json` **220**, `versao_sync` 1.1.5, `ultimo` de `2026-12-15 10:16:42`, e o `wp-sitemap-posts-page-1.xml` servindo **12** URLs, contadas por `<loc>` e não por linha. **Não há defeito para a 18.5 segurar nem conserto para a 18 furar fila.**
>
> **A FILA RELIDA NO DADO NESTA PASSADA (34.2 item 2), lida do arquivo campo por campo e nunca herdada do cabeçalho — ela está VAZIA:** das **11** consultas de `dados/consultas-de-produto.json` (`gerado_em: 2026-10-30`), **3** têm `publicar_declarado: true` e já são página no ar (`patinete elétrico`, `bicicleta elétrica`, `moto elétrica` — as três conferidas nas 12 URLs do sitemap **servido**); **2** estão fechadas pela 30.4 em favor da irmã (`bike elétrica`, `motos elétricas para adultos`); **3** têm SERP `tomada` com veredito final (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** estão em `nao-medida` e esperam exatamente o gesto da linha 2 da tabela acima (`patinete elétrico 1000w`, `scooter elétrica 1000w`); e **1** é a `scooter elétrica`, com `publicar_declarado: false` e `nao_antes_de: 2026-12-29` pré-registrado em 11/12 pela 30.9 — **faltam 14 dias**, e antecipá-la seria dobrar o critério para caber na passada vazia, que é o que a 1.2-b.4 proíbe.
>
> **A CONTAGEM DESTE ARQUIVO, RECONTADA E NÃO REPETIDA pela quarta passada seguida:** **61** despachos abertos e **9** de prioridade **ALTA**, contados por cabeçalho `###` não riscado dentro de `## ABERTOS` (71 cabeçalhos, 10 riscados). **O número não se move desde 11/12 às 13h2xZ.**
>
> **AS DUAS SAÍDAS, PELA 34.4, E ELAS SÃO PERGUNTA COM NÚMERO E NUNCA AÇÃO TOMADA:** **(a)** fazer os gestos da tabela — a ***Pauta das ilhas*** segue sendo a única linha que destrava construção **sem** depender de egresso, custa minutos e não exige escolher nada; e religar o **Sync da clubedomosaico** segue sendo a única que destrava nove botões de compra mortos em sete páginas; **(b)** mudar o foco por decisão escrita, com o lado de fora medido ontem e reconferido hoje nos dois arquivos da Bússola: `bussola/cacados.md` segue com **331** nichos descartados (332 linhas de tabela menos o cabeçalho, a última de 14/12) contra **UMA** aprovação, e `bussola/oportunidades/` segue com **um** arquivo — **não há sexta ilha a caminho**, então (b) é escolher entre as cinco que já existem.
>
> **E O QUE ESTA PASSADA NÃO FEZ, dito porque é a metade da 34.2 que custou cinco passadas para existir:** zero portão, zero régua, zero mutação, zero bancada e **zero seção de contrato** nasceram aqui. A única coisa que mudou fora desta entrada é o fecho do `ESTADO.md` e a linha do `REGISTRO.md`.

> **ATUALIZADO EM 14/12/2026 ÀS 19h1xZ PELA FUNDAÇÃO, PELA 34.2 ITEM 3 — OITAVA EXECUÇÃO SEGUIDA SEM UM BYTE DE TELA, E A QUARTA DE HOJE. O NÚMERO NOVO DESTA PASSADA NÃO É DESTA ILHA NEM DAS OUTRAS CINCO: É DA BÚSSOLA. ELA CAÇOU HOJE ÀS 17h14Z E **DESCARTOU OS 13 NICHOS**, TODOS POR VOLUME — COM ISSO SÃO **331 NICHOS DESCARTADOS DESDE 21/10** CONTRA **UMA** APROVAÇÃO, QUE É ESTA ILHA. **NÃO HÁ SEXTA ILHA ESPERANDO NASCER**, E ISSO MUDA O PREÇO DA SAÍDA (b): TROCAR O FOCO É ESCOLHER ENTRE AS CINCO QUE JÁ EXISTEM, NUNCA COMEÇAR UMA NOVA.**
>
> **A CONTA DA 34.1 É `OITO`, lida do `REGISTRO.md` desta ilha do mais novo para o mais velho e conferida entrada por entrada na declaração que cada uma faz de si (31.1):** `11/12 10h16Z`, `11/12 13h34Z`, `11/12 16h16Z`, `11/12 19h16Z`, `14/12 10h16Z`, `14/12 13h16Z`, `14/12 16h16Z` e **esta**. A série segue parando em **`10/12 19h16Z`**, que mudou a ordem de dois cartões e recunhou os links nas 12 páginas no ar.
>
> **E "MESMA CAUSA" ESTÁ CUMPRIDA COM A RÉGUA NA MÃO: A JANELA TEM DOIS COMMITS DE TERCEIRO, E NENHUM DOS DOIS É GESTO.** Entre o fecho das 16h22Z (`7c1951d`) e esta reserva (`2fc1056`), o `main` recebeu **dois** commits, os dois da **Bússola caçadora de hoje**: `ca90426` às 17h14Z (13 linhas em `bussola/cacados.md`) e `c9314bd` às 17h15Z (a seção do `MAOS-LOG.md` daquele disparo). **Nenhum dos dois toca esta ilha** — o único arquivo de ilha que eles poderiam ter tocado seria uma ficha nova em `bussola/oportunidades/`, e ela não nasceu. **Nenhum dos seis gestos da tabela abaixo foi feito, e nenhum envelheceu de dia porque o dia é o mesmo.**
>
> **A PROPORÇÃO DA 31.1 CAI DE `2 EM 10` PARA `1 EM 10`, e o piso é `7 EM 10` — é o pior número que esta ilha já registrou, pela segunda passada seguida.** Contada nas dez últimas entradas com esta dentro: **com tela em UMA** (`10/12 19h16Z`) e **sem tela em nove** (esta, as três anteriores de hoje, as quatro de 11/12 e `10/12 16h19Z`). A queda é esta passada entrando na janela e `10/12 13h17Z`, que tinha tela, saindo dela. **Pela 34.3 o número vai com a causa ao lado: das nove sem tela, OITO nomeiam a mesma causa não técnica, que é a lista de gestos abaixo** — a nona (`10/12 16h19Z`) fechou despacho com fila vazia, causa diferente. Número abaixo do piso com a maioria marcada *trava humana* é leitura sobre a **fábrica**, nunca sobre a escolha de trabalho de quem executa.
>
> **O NÚMERO NOVO, E ELE É O QUE DÁ PREÇO À SAÍDA (b) — contado no próprio arquivo da Bússola e não estimado:** `bussola/cacados.md` tem **331** linhas de nicho descartado, da primeira em **21/10/2026** (`jardinagem`) à última em **14/12/2026** (`carregador de bateria automotiva`), e `bussola/oportunidades/` tem **um** arquivo: `rodametria.md`. **Em 55 dias de caça: 331 descartes e 1 aprovação.** O disparo de hoje às 17h14Z descartou **13** nichos de uma vez, os 13 por volume — `martelete` e `lixadeira` com 90,5 mil/mês exigindo ≈ R$ 169 por venda em top-3, até `carregador de bateria automotiva` com 4,4 mil/mês. **Isto não é crítica da Bússola** (descartar cedo é o trabalho dela, e a régua de volume é a da 3.0-b): é o fato que a saída (b) precisa ter na mesa. **O Arquipélago tem cinco ilhas e nenhuma sexta a caminho** — quatro em modo de medição e esta em foco. Trocar o foco não cria página em lugar nenhum; move a construção de uma ilha de 12 páginas para uma das quatro que já estão paradas.
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, e é o mesmo de três horas atrás porque nada rondou desde então** (a última ronda em qualquer ilha segue sendo a de hoje às 14h56Z, na clubedomosaico):
>
> | ilha | o que está morto no ar | idade | classe |
> |---|---|---|---|
> | **clubedomosaico** (105 URLs no ar) | **9 dos 24** links de compra com ficha — 6 `Esgotado` e 2 `vendedor de férias` na Shopee, 1 deles o **Cascorez de degrau 1**, com **7 páginas** servindo pelo menos um | medido em 14/12 às 13h5xZ–14h5xZ | **ALTA** |
> | **robometria** (14 URLs no ar) | o anúncio `58212272304`, nomeado no despacho de **20/11** e remedido pela ronda de 11/12 | **24 dias** | NORMAL |
>
> **E O ITEM ALTA DA CLUBEDOMOSAICO SEGUE SEM FURAR O FOCO, pelo mesmo motivo medido ontem e hoje:** a 1.2 só é furada por ilha **no ar e quebrada**, e a ronda de hoje mediu aquela ilha **íntegra** (105 de 105 em 200, as três portas da 29.2 verdes, JSON-LD em 105 de 105, a F1 certa em 6 de 6). **Link morto é defeito pela 25.4, não é ilha quebrada** — e, acima disso, o Sync daquela ilha está desligado **desde 19/11, há 25 dias, por decisão sua**, então pela 18.4 nem sair do foco fecharia aquele item: ele é gesto seu, não bloco da Fundação.
>
> **A IDADE DE CADA GESTO, e ela é a mesma das 16h2xZ porque o dia é o mesmo — contada de `date` e não digitada de memória:**
>
> | gesto | aberto em | idade em 14/12 |
> |---|---|---|
> | as 8 linhas do campo do **AMBIENTE** (`*.gov.br`, `*.leg.br`, os dois periódicos, a tese, os três varejos) | 28/10, ALTA | **47 dias** |
> | abrir no **seu Chrome** a SERP das duas consultas `nao-medida` | 30/10 | **45 dias** |
> | `rodametria.com.br` no campo da **CONTA** (Domínios adicionais permitidos) | 04/11, ALTA | **40 dias** |
> | as **3 etiquetas do Mercado Livre** / os 5 links da moto elétrica | 11/11 | **33 dias** |
> | rodar a rotina ***Pauta das ilhas*** nesta ilha — **nunca rodou** | 11/09 | **94 dias** |
> | religar o **Sync da clubedomosaico**, ou decidir por escrito que ela fica fora da fábrica com os 9 links mortos no ar | 19/11 | **25 dias** |
>
> **A última página nova desta ilha é de 16/11 — há 28 dias.**
>
> **REDE E SONDA (34.2 item 1), com o ambiente nomeado porque a parede é UMA POR AMBIENTE — egresso da nuvem da FUNDAÇÃO:** `rodametria.com.br` em **200** nas **três** passadas com `?v=<agora>` (19:17:04Z, 19:17:07Z, 19:17:09Z), zero `000` e zero `403` de proxy, logo **não houve o que repetir pela seção 4**. **Sonda de parede, uma linha por classe mais o controle verde, na mesma linha de comando:** `www.gov.br` **000**, `www.casasbahia.com.br` **000** — os dois com o guarda de egresso escrevendo a causa host por host (`connect_rejected, HTTP 403 (this session's network settings don't allow this host)`) —, `fonts.gstatic.com` **404**, que é o **host atendendo** e não a parede, e `rodametria.com.br` **200**. **OITAVO veredito igual** (09/12, 10/12, as quatro de 11/12 e as três de hoje) — logo, pela 20.16 regra 2, as outras linhas dessas classes **NÃO se reabrem**, e esta passada não chamou a Open API nem mediu catálogo.
>
> **A ILHA ESTÁ SÃ, medido agora e não herdado:** `/status` em **220** = `manifest.json` **220**, `versao_sync` 1.1.5, `ultimo` de `2026-12-14 19:10:02`, e o `wp-sitemap-posts-page-1.xml` servindo **12** URLs, contadas por `<loc>` e não por linha (o precedente de três horas atrás foi obedecido). **Não há defeito para a 18.5 segurar nem conserto para a 18 furar fila:** o que falta não é saúde, é página nova, e a chave dela não está nesta nuvem.
>
> **A FILA RELIDA NO DADO NESTA PASSADA (34.2 item 2), lida do arquivo campo por campo e nunca herdada do cabeçalho — ela está VAZIA:** das **11** de `dados/consultas-de-produto.json` (`gerado_em: 2026-10-30`), **3** têm `publicar_declarado: true` e já são página no ar (`patinete elétrico`, `bicicleta elétrica`, `moto elétrica` — as três conferidas nas 12 URLs do sitemap **servido**), **2** fechadas pela 30.4 em favor da irmã (`bike elétrica`, `motos elétricas para adultos`), **3** fechadas por SERP `tomada` (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`), **2** em `nao-medida` esperando o seu Chrome (`patinete elétrico 1000w`, `scooter elétrica 1000w` — e a 30.8 é assimetria, não atraso), e **1**, a `scooter elétrica` de 301 mil buscas, com `nao_antes_de: 2026-12-29` lido no próprio `criterio_da_proxima_remedicao` (`escrito_em: 2026-12-11`, `escrito_antes_do_dado: true`), que pela 30.9 regra 1 **proíbe antecipar — faltam 15 dias**. **Zero elegível, e nenhuma das onze depende de decisão desta nuvem.** O **bloco 5** segue sendo o único bloco de construção que sobra e segue esperando `ilhas/rodametria/pauta.md`: **reconferido hoje**, `find . -iname "*pauta*"` devolve **zero** no repositório inteiro, e pela 17.1 esse arquivo não é da Fundação.
>
> **A CONTAGEM DESTE ARQUIVO, RECONTADA E NÃO REPETIDA pela terceira passada seguida, como a entrada de 13h2xZ pediu:** **61** despachos abertos e **9** de prioridade **ALTA**, contados por cabeçalho `###` não riscado dentro de `## ABERTOS` (71 cabeçalhos, 10 riscados). **O número não se move desde as 13h2xZ.** **Este segue sendo o único dos 9 ALTA que carrega a contagem da 34.1 (34.5), e nenhum despacho novo nasceu nesta passada.**
>
> **AS DUAS SAÍDAS, PELA 34.4, E ELAS SÃO PERGUNTA COM NÚMERO E NUNCA AÇÃO TOMADA:** **(a)** fazer os gestos da tabela — a ***Pauta das ilhas*** segue sendo a única linha que destrava construção **sem** depender de egresso, custa minutos e não exige escolher nada; e religar o **Sync da clubedomosaico** segue sendo a única que destrava nove botões de compra mortos em sete páginas; **(b)** mudar o foco por decisão escrita, **e hoje ela ficou mais barata de calcular pelo lado de fora:** não há sexta ilha a caminho (331 descartes, 1 aprovação), então (b) é escolher entre as cinco que existem — e a rodametria é a única com 12 páginas, 3 ferramentas apertadas e a primeira semana em que a série de impressões subiu (0 → 16). **Esta execução não pegou outra ilha e não vai pegar (34.4).**
>
> **E O QUE ESTA PASSADA NÃO FEZ, dito porque é a metade da 34.2 que custou cinco passadas para existir:** zero portão, zero régua, zero mutação, zero bancada e **zero seção de contrato** nasceram aqui. A única coisa que mudou fora desta entrada é o fecho do `ESTADO.md` e a linha do `REGISTRO.md`.

> **ATUALIZADO EM 14/12/2026 ÀS 16h2xZ PELA FUNDAÇÃO, PELA 34.2 ITEM 3 — SÉTIMA EXECUÇÃO SEGUIDA SEM UM BYTE DE TELA, E A TERCEIRA DE HOJE. O FATO NOVO DESTA PASSADA NÃO É DESTA ILHA: A RONDA DE HOJE, QUE ENTROU NO `main` ENQUANTO ESTA ILHA ESTAVA FECHADA, MEDIU **NOVE DOS 24 LINKS DE COMPRA DA CLUBEDOMOSAICO MORTOS — 37,5%, O PIOR NÚMERO JÁ MEDIDO NO ARQUIPÉLAGO —, COM SETE PÁGINAS NO AR SERVINDO PELO MENOS UM DELES. É ITEM ALTA, E ELE TAMBÉM ESTÁ ATRÁS DE UM GESTO SEU.**
>
> **A CONTA DA 34.1 É `SETE`, lida do `REGISTRO.md` desta ilha do mais novo para o mais velho e conferida entrada por entrada na declaração que cada uma faz de si (31.1):** `11/12 10h16Z`, `11/12 13h34Z`, `11/12 16h16Z`, `11/12 19h16Z`, `14/12 10h16Z`, `14/12 13h16Z` e **esta**. A série segue parando em **`10/12 19h16Z`**, que mudou a ordem de dois cartões e recunhou os links nas 12 páginas no ar.
>
> **E "MESMA CAUSA" ESTÁ CUMPRIDA COM A RÉGUA NA MÃO, E DESTA VEZ A JANELA NÃO ESTAVA VAZIA — ELA TEM DOIS COMMITS DE TERCEIRO, E NENHUM DOS DOIS É GESTO.** Entre o fecho das 13h21Z de hoje (`54b06ea`) e esta reserva (`934f6af`), o `main` recebeu **dois** commits, os dois da **Sentinela**: a ronda técnica da clubedomosaico (`ac4ff2f`, 15h06) e a seção do `MAOS-LOG.md` dela (`2f5e26e`, 15h07). **Nenhum dos dois toca esta ilha** — os quatro arquivos escritos são `dados/PAINEL.md` e três da clubedomosaico —, e o próprio `MAOS-LOG.md` fecha dizendo *"nenhuma ilha foi reservada, nenhum `executando_desde` foi escrito, nenhum banco de dados foi tocado, nada foi publicado e o Sync não foi acionado"*. **Nenhum dos cinco gestos da tabela abaixo foi feito, e nenhum envelheceu de dia porque o dia é o mesmo.**
>
> **A PROPORÇÃO DA 31.1 CAI DE `3 EM 10` PARA `2 EM 10`, e o piso é `7 EM 10`.** Contada nas dez últimas entradas com esta dentro: **sem tela em oito** (esta, as duas anteriores de hoje, as quatro de 11/12 e `10/12 16h19Z`) e **com tela em duas** (`10/12 19h16Z` e `10/12 13h17Z`). A queda é esta passada entrando na janela e `10/12 10h16Z`, que tinha tela, saindo dela. **Pela 34.3 o número vai com a causa ao lado: das oito sem tela, SETE nomeiam a mesma causa não técnica, que é a lista de gestos abaixo** — a oitava (`10/12 16h19Z`) fechou despacho e tinha fila vazia, causa diferente. Número abaixo do piso com a maioria marcada *trava humana* é leitura sobre a **fábrica**, nunca sobre a escolha de trabalho de quem executa.
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO MUDOU DE TAMANHO HOJE, e é o que a 34 manda pôr na mesa.** Até esta manhã o item mais caro era **um** link morto na robometria. Agora são **dez**, em duas ilhas:
>
> | ilha | o que está morto no ar | idade | classe |
> |---|---|---|---|
> | **clubedomosaico** (105 URLs no ar) | **9 dos 24** links de compra com ficha — 6 `Esgotado` e 2 `vendedor de férias` na Shopee, 1 deles o **Cascorez de degrau 1**, com **7 páginas** servindo pelo menos um | medido hoje, 14/12, às 13h5xZ–14h5xZ; o `conferido_em` mais novo era de **02/10 — 73 dias sem ninguém abrir** | **ALTA** |
> | **robometria** (14 URLs no ar) | o anúncio `58212272304`, nomeado no despacho de **20/11** e remedido pela ronda de 11/12 | **24 dias** | NORMAL |
>
> **E O ITEM ALTA DA CLUBEDOMOSAICO NÃO FURA O FOCO — DITO AQUI PARA NINGUÉM O LER COMO LICENÇA.** A 1.2 só é furada por despacho ALTA em ilha **no ar e quebrada** (página servindo erro, ferramenta devolvendo número errado, site fora do ar), e a ronda de hoje mediu aquela ilha **íntegra**: 105 de 105 URLs em 200, as três portas da 29.2 verdes, JSON-LD em 105 de 105, a F1 certa em 6 de 6 números. **Link morto é defeito pela 25.4, não é ilha quebrada.** E há uma segunda trava, maior: o *"pronto quando"* daquele item diz, com todas as letras, que **nada daquilo chega ao ar enquanto o Sync daquela ilha estiver desligado** — e ele está desligado **desde 19/11, há 25 dias, por decisão sua** (*"ilha fora da fábrica, nada mais é aplicado do repositório"*, servido no log do `/status` dela). Pela 18.4 o despacho só morre verificado no ar; com o Sync desligado a verificação falharia sempre. **Logo a Fundação não pode fechar aquele item nem saindo do foco — ele é um gesto seu, não um bloco.**
>
> **E A RONDA NÃO ESTÁ MAIS PARADA: a última em qualquer ilha é a de HOJE, 14/12 às 14h56Z, na clubedomosaico** — a entrada das 13h2xZ desta passada escreveu *"há TRÊS DIAS"*, e isso era verdade na hora em que foi escrito. Pela 20.7 só uma declaração do mesmo fato sobe: vale esta.
>
> **A IDADE DE CADA GESTO, e ela é a mesma das 13h2xZ porque o dia é o mesmo — contada de `date` e não digitada de memória:**
>
> | gesto | aberto em | idade em 14/12 |
> |---|---|---|
> | as 8 linhas do campo do **AMBIENTE** (`*.gov.br`, `*.leg.br`, os dois periódicos, a tese, os três varejos) | 28/10, ALTA | **47 dias** |
> | abrir no **seu Chrome** a SERP das duas consultas `nao-medida` | 30/10 | **45 dias** |
> | `rodametria.com.br` no campo da **CONTA** (Domínios adicionais permitidos) | 04/11, ALTA | **40 dias** |
> | as **3 etiquetas do Mercado Livre** / os 5 links da moto elétrica | 11/11 | **33 dias** |
> | rodar a rotina ***Pauta das ilhas*** nesta ilha — **nunca rodou** | 11/09 | **94 dias** |
> | *(novo nesta tabela, e é de outra ilha)* religar o **Sync da clubedomosaico**, ou decidir por escrito que ela fica fora da fábrica com os 9 links mortos no ar | 19/11 | **25 dias** |
>
> **A última página nova desta ilha é de 16/11 — há 28 dias.**
>
> **REDE E SONDA (34.2 item 1), com o ambiente nomeado porque a parede é UMA POR AMBIENTE — egresso da nuvem da FUNDAÇÃO:** `rodametria.com.br` em **200** nas **três** passadas com `?v=<agora>` (16:17:21Z, 16:17:24Z, 16:17:25Z), zero `000` e zero `403` de proxy, logo **não houve o que repetir pela seção 4**. **Sonda de parede, uma linha por classe mais o controle verde, na mesma linha de comando:** `www.gov.br` **000**, `www.casasbahia.com.br` **000** — os dois com o guarda de egresso escrevendo a causa host por host (`connect_rejected, HTTP 403 (this session's network settings don't allow this host)`) —, `fonts.gstatic.com` **404**, que é o **host atendendo** e não a parede, e `rodametria.com.br` **200**. **SÉTIMO veredito igual** (09/12, 10/12, as quatro de 11/12 e as duas de hoje) — logo, pela 20.16 regra 2, as outras linhas dessas classes **NÃO se reabrem**, e esta passada não chamou a Open API nem mediu catálogo.
>
> **A ILHA ESTÁ SÃ, medido agora e não herdado:** `/status` em **220** = `manifest.json` **220**, `versao_sync` 1.1.5, `ultimo` de `2026-12-14 16:17:23`, e o `wp-sitemap-posts-page-1.xml` servindo **12** URLs, contadas por `<loc>` e não por linha. **Não há defeito para a 18.5 segurar nem conserto para a 18 furar fila:** o que falta não é saúde, é página nova, e a chave dela não está nesta nuvem.
>
> **A FILA RELIDA NO DADO NESTA PASSADA (34.2 item 2), lida do arquivo campo por campo e nunca herdada do cabeçalho — ela está VAZIA:** das **11** de `dados/consultas-de-produto.json` (`gerado_em: 2026-10-30`), **3** têm `publicar_declarado: true` e já são página no ar (`patinete elétrico`, `bicicleta elétrica`, `moto elétrica` — as três conferidas nas 12 URLs do sitemap **servido**), **2** fechadas pela 30.4 em favor da irmã (`bike elétrica`, `motos elétricas para adultos`), **3** fechadas por SERP `tomada` (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`), **2** em `nao-medida` esperando o seu Chrome (`patinete elétrico 1000w`, `scooter elétrica 1000w` — e a 30.8 é assimetria, não atraso), e **1**, a `scooter elétrica` de 301 mil buscas, com `nao_antes_de: 2026-12-29` lido no próprio `criterio_da_proxima_remedicao` (`escrito_em: 2026-12-11`, `escrito_antes_do_dado: true`), que pela 30.9 regra 1 **proíbe antecipar**. **Zero elegível, e nenhuma das onze depende de decisão desta nuvem.** O **bloco 5** segue sendo o único bloco de construção que sobra e segue esperando `ilhas/rodametria/pauta.md`: **reconferido hoje**, `find . -iname "*pauta*"` devolve **zero** no repositório inteiro, e pela 17.1 esse arquivo não é da Fundação.
>
> **A CONTAGEM DESTE ARQUIVO, RECONTADA E NÃO REPETIDA — e desta vez ela CONFIRMA a de três horas atrás:** **61** despachos abertos e **9** de prioridade **ALTA**, contados por cabeçalho `###` não riscado dentro de `## ABERTOS` (71 cabeçalhos, 10 riscados). A entrada das 13h2xZ pediu, com todas as letras, que a próxima contasse antes de repetir — contei, e o número não se moveu em três horas. **Este segue sendo o único dos 9 ALTA que carrega a contagem da 34.1 (34.5).**
>
> **AS DUAS SAÍDAS, PELA 34.4, E ELAS SÃO PERGUNTA COM NÚMERO E NUNCA AÇÃO TOMADA:** **(a)** fazer os gestos da tabela — a ***Pauta das ilhas*** segue sendo a única linha que destrava construção **sem** depender de egresso, custa minutos e não exige escolher nada; e, desde hoje, religar o **Sync da clubedomosaico** é a única linha que destrava **nove** botões de compra mortos servidos em sete páginas; **(b)** mudar o foco por decisão escrita, com o custo dos dois lados na mesa. **E hoje o lado (b) ficou mais barato de calcular:** sair do foco **não** conserta os 9 links da clubedomosaico (o Sync desligado trava isso independentemente do foco), conserta o link de 24 dias da robometria, e custa à rodametria o único projeto com 12 páginas, 3 ferramentas apertadas e a primeira semana em que a série de impressões subiu (0 → 16). **Esta execução não pegou outra ilha e não vai pegar (34.4).**
>
> **E O QUE ESTA PASSADA NÃO FEZ, dito porque é a metade da 34.2 que custou cinco passadas para existir:** zero portão, zero régua, zero mutação, zero bancada e **zero seção de contrato** nasceram aqui. A única coisa que mudou fora desta entrada é o fecho do `ESTADO.md` e a linha do `REGISTRO.md`.

> **ATUALIZADO EM 14/12/2026 ÀS 13h2xZ PELA FUNDAÇÃO, PELA 34.2 ITEM 3 — SEXTA EXECUÇÃO SEGUIDA SEM UM BYTE DE TELA, E A SEGUNDA DE HOJE. O NÚMERO NOVO E MEDIDO DESTA PASSADA É A CONTAGEM DESTE PRÓPRIO ARQUIVO: SÃO **61** DESPACHOS ABERTOS E **9** DE PRIORIDADE ALTA, E A ENTRADA DE TRÊS HORAS ATRÁS, LOGO ABAIXO, DIZ `62` E `10` — OS DOIS NÚMEROS ENVELHECERAM NA PRÓPRIA FUSÃO QUE ELA FEZ.**
>
> **A CONTA DA 34.1 É `SEIS`, lida do `REGISTRO.md` desta ilha do mais novo para o mais velho e conferida entrada por entrada na declaração que cada uma faz de si (31.1):** `11/12 10h16Z`, `11/12 13h34Z`, `11/12 16h16Z`, `11/12 19h16Z`, `14/12 10h16Z` e **esta**. A série para em **`10/12 19h16Z`**, que mudou a ordem de dois cartões e recunhou os links nas 12 páginas no ar. **E "mesma causa" está cumprida com a régua na mão, e desta vez ela é a mais curta que esta série já teve:** entre o fecho das 10h22Z de hoje e esta reserva o `main` recebeu **zero** commit além do próprio fecho (`3795360`) e desta reserva (`f3f6ee5`). **Nenhum gesto, nenhuma leitura nova, nenhuma ronda — três horas e nada se moveu.**
>
> **A PROPORÇÃO DA 31.1 CAI DE `4 EM 10` PARA `3 EM 10`, e o piso é `7 EM 10`.** Contada nas dez últimas entradas com esta dentro: **sem tela em sete** (esta, a das 10h16Z de hoje, as quatro de 11/12 e `10/12 16h19Z`) e **com tela em três** (`10/12 19h16Z`, `10/12 13h17Z` e `10/12 10h16Z`). A queda é esta passada entrando na janela e `09/12 19h17Z` saindo dela. **Pela 34.3 o número vai com a causa ao lado: das sete sem tela, SEIS nomeiam a mesma causa não técnica, que é a lista de gestos abaixo.** Número abaixo do piso com a maioria marcada *trava humana* é leitura sobre a **fábrica**, nunca sobre a escolha de trabalho de quem executa.
>
> **O NÚMERO NOVO, E ELE É DESTE ARQUIVO — contado por cabeçalho `###` não riscado dentro de `## ABERTOS`, não estimado:** **61** despachos abertos (71 cabeçalhos, 10 riscados) e **9** de prioridade **ALTA**. A entrada das 10h2xZ de hoje escreve *"**62** despachos abertos, **10** deles de prioridade **ALTA**"* — e o `REGISTRO.md` da **mesma passada** escreve *"o total de abertos é 62, e o de ALTA caiu de 10 para 9"*. **Os dois números envelheceram na própria fusão que aquela passada fez:** riscar o título do despacho duplicado tirou um cabeçalho de ABERTOS, então o total virou 61 e o de ALTA virou 9 **no mesmo commit** em que o texto ainda dizia 62 e 10. É a 20.7 ao pé da letra — *"duas declarações do mesmo fato começam iguais e só uma sobe"* —, e aqui as duas estão dentro de uma execução só. **Nada foi fechado e nada foi apagado (28.4): o que muda é o número velho lido como atual.**
>
> **A IDADE DE CADA GESTO, e ela é a mesma de três horas atrás porque o dia é o mesmo — contada de `date` e não digitada de memória:**
>
> | gesto | aberto em | idade em 14/12 |
> |---|---|---|
> | as 8 linhas do campo do **AMBIENTE** (`*.gov.br`, `*.leg.br`, os dois periódicos, a tese, os três varejos) | 28/10, ALTA | **47 dias** |
> | abrir no **seu Chrome** a SERP das duas consultas `nao-medida` | 30/10 | **45 dias** |
> | `rodametria.com.br` no campo da **CONTA** (Domínios adicionais permitidos) | 04/11, ALTA | **40 dias** |
> | as **3 etiquetas do Mercado Livre** / os 5 links da moto elétrica | 11/11 | **33 dias** |
> | rodar a rotina ***Pauta das ilhas*** nesta ilha — **nunca rodou** | 11/09 | **94 dias** |
>
> **A última página nova desta ilha é de 16/11 — há 28 dias.**
>
> **REDE E SONDA (34.2 item 1), com o ambiente nomeado porque a parede é UMA POR AMBIENTE — egresso da nuvem da FUNDAÇÃO:** `rodametria.com.br` em **200** nas **três** passadas com `?v=<agora>` (13:16:53Z, 13:16:58Z, 13:17:02Z), zero `000` e zero `403` de proxy, logo **não houve o que repetir pela seção 4**. **Sonda de parede, uma linha por classe mais o controle verde, na mesma linha de comando:** `www.gov.br` **000**, `www.casasbahia.com.br` **000** — os dois com o guarda de egresso escrevendo a causa host por host (`connect_rejected, HTTP 403 (this session's network settings don't allow this host)`) —, `fonts.gstatic.com` **404**, que é o **host atendendo** e não a parede, e `rodametria.com.br` **200**. **Mesmo veredito de 09/12, 10/12, das quatro passadas de 11/12 e da passada das 10h16Z de hoje — logo, pela 20.16 regra 2, as outras linhas dessas classes NÃO se reabrem.** Nenhuma das 8 linhas do campo do AMBIENTE foi atendida, e a linha do campo da CONTA também não.
>
> **A ILHA ESTÁ SÃ, medido agora e não herdado:** `/status` em **220** = `manifest.json` **220**, `versao_sync` 1.1.5, `ultimo` de `2026-12-14 13:16:56`, e o `wp-sitemap-posts-page-1.xml` servindo **12** URLs. Os `6 aguardando desembarque` do fecho da revisão 220 são os seis `dados` com `publicar: false` — desenho, não falha. **Não há defeito para a 18.5 segurar nem conserto para a 18 furar fila:** o que falta não é saúde, é página nova, e a chave dela não está nesta nuvem.
>
> **A FILA RELIDA NO DADO NESTA PASSADA (34.2 item 2), lida do arquivo uma consulta por vez e nunca herdada do cabeçalho — ela está VAZIA:** das **11** de `dados/consultas-de-produto.json` (`gerado_em: 2026-10-30`), **3** já são página no ar (`patinete elétrico`, `bicicleta elétrica`, `moto elétrica`, as três conferidas no sitemap servido), **2** fechadas pela 30.4 em favor da irmã (`bike elétrica`, `motos elétricas para adultos`), **3** fechadas por SERP `tomada` com `fecha_a_consulta: true` (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`), **2** em `nao-medida` esperando o seu Chrome (`patinete elétrico 1000w`, `scooter elétrica 1000w` — e a 30.8 é assimetria, não atraso), e **1**, a `scooter elétrica` de 301 mil buscas, com `nao_antes_de: 2026-12-29` **pré-registrado em 11/12** pela 30.9 regra 1, que **proíbe antecipar**. **Zero elegível, e nenhuma das onze depende de decisão desta nuvem.** O **bloco 5** (artigos-âncora) segue sendo o único bloco de construção que sobra e segue esperando `ilhas/rodametria/pauta.md`: **reconferido hoje**, `find . -iname "*pauta*"` devolve **zero** no repositório inteiro, e pela 17.1 esse arquivo não é da Fundação.
>
> **O NÚMERO DO CAMPO DA CONTA, reconferido hoje:** a linha de indexação desta ilha sai `n/d` nas três colunas em **6 de 6** leituras semanais (`04/11`, `11/11`, `18/11`, `25/11`, `02/12`, `09/12`) — contado arquivo por arquivo em `ilhas/rodametria/dados/search-console-*.md`, e **o arquivo mais novo continua sendo o de 09/12**. **A ilha em foco total segue sendo a única da fábrica cujo número de indexação ninguém de dentro consegue ler.**
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, porque a 34 manda pôr este custo na mesa:** o mais caro continua sendo o link de compra morto `58212272304` da **robometria** (viva, 14 URLs no ar): nomeado no despacho de **20/11**, remedido pela ronda de 11/12 e **ainda morto no ar** — **24 dias** de um botão de compra que não vende nada, e pela **25.4** isso é defeito. Está de pé porque a **1.2** manda, com razão e por decisão escrita sua, que ninguém construa fora do foco, e porque é **NORMAL** e por isso não fura o foco pela 18.1. **E a ronda segue parada: a última em qualquer ilha é a de 11/12 às 16h05Z, há TRÊS DIAS** — é a camada que mede o ar das quatro ilhas vivas pela decisão de 28/09, e isto vai **dito e não consertado**, porque ronda não é trabalho da Fundação.
>
> **AS DUAS SAÍDAS, PELA 34.4, E ELAS SÃO PERGUNTA COM NÚMERO E NUNCA AÇÃO TOMADA:** **(a)** fazer os gestos da tabela acima — são **dois** campos de configuração independentes, os dois seus, e a ***Pauta das ilhas*** é a única linha que destrava construção **sem** depender de egresso nenhum, custa minutos e não exige escolher nada; **(b)** mudar o foco por decisão escrita, com o custo dos dois lados na mesa — sair do foco entrega à robometria o link morto de 24 dias e às irmãs os despachos acumulados, e custa à rodametria o único projeto com 12 páginas, 3 ferramentas apertadas e a primeira semana em que a série de impressões subiu (0 → 16). **Esta execução não pegou outra ilha e não vai pegar (34.4).**
>
> **E O QUE ESTA PASSADA NÃO FEZ, dito porque é a metade da 34.2 que custou caro para existir:** zero portão, zero régua, zero mutação, zero bancada e **zero seção de contrato** nasceram aqui. A única coisa que mudou fora desta entrada é o fecho do `ESTADO.md` e a linha do `REGISTRO.md`.

> **ATUALIZADO EM 14/12/2026 ÀS 10h2xZ PELA FUNDAÇÃO, PELA 34.2 ITEM 3 — E ESTA ATUALIZAÇÃO FAZ DUAS COISAS: A QUINTA CONTAGEM SEGUIDA, E A FUSÃO QUE A 34.5 EXIGE. A PARTIR DE HOJE A ESCALADA DA 34.2 MORA **SÓ AQUI**, E O DESPACHO ALTA "RAPHAEL, UMA DECISÃO" DO FIM DESTE ARQUIVO ESTÁ RISCADO E APONTA PARA ESTE.**
>
> **POR QUE A FUSÃO, e quem a mandou fazer:** o **Pente Fino de hoje, 08h24Z**, mediu que a contagem da 34.1 estava sendo mantida em **DOIS** despachos ALTA abertos ao mesmo tempo — este, e o *"RAPHAEL, UMA DECISÃO"* —, escreveu que isso é a **34.5** quebrada ao pé da letra (*"a escalada é um despacho só, atualizado — nunca um novo por execução"*) e deixou a escolha, com todas as letras, para *"o Raphael ou a próxima Fundação que reservar a ilha"*. **Esta é essa execução.** Sobrevive **este**, por três motivos medidos e não de gosto: (1) ele é a **lista única de 18/11** que a própria 34.5 cita como o modelo — *"a entrega foi transformar os seis em uma lista"* —, e é ele que carrega o **gesto**, o **que cada linha destrava** e **os seis despachos que isto reúne**; (2) ele está na **linha 902** de um arquivo de 4.584 linhas e o outro estava na **3.707**, enterrado entre itens de setembro, e a 34.5 existe justamente porque *"ruído é como um pedido de 29 dias fica sem resposta"*; (3) o outro não tem lista de gesto própria — ele a **cita** desta. **Nada foi apagado lá (28.4): o texto dele fica de pé inteiro, com o título riscado e um ponteiro para cá.**
>
> **A CONTA DA 34.1 É `CINCO`, lida do `REGISTRO.md` desta ilha do mais novo para o mais velho e conferida entrada por entrada na declaração que cada uma faz de si (31.1):** `11/12 10h16Z`, `11/12 13h34Z`, `11/12 16h16Z`, `11/12 19h16Z` e **esta**. A série para em **`10/12 19h16Z`**, que mudou a ordem de dois cartões e recunhou os links nas 12 páginas no ar. **E "mesma causa" está cumprida ao pé da letra:** entre o fecho das 19h2xZ de 11/12 e esta reserva o `main` recebeu **dois** commits — o Pente Fino de hoje (`7de3f21`, texto de contrato) e a seção do `MAOS-LOG.md` dele (`02cffd5`) —, e **nenhum dos dois é gesto**: o próprio log diz *"nenhum cabeçalho de estado foi tocado, nenhuma ilha foi reservada, nada foi publicado"*. **Três dias sem uma execução da Fundação nesta ilha, e o bloqueio não se moveu.**
>
> **A PROPORÇÃO DA 31.1 CAI DE `5 EM 10` PARA `4 EM 10`, e o piso é `7 EM 10`.** Contada nas dez últimas entradas com esta dentro: **sem tela em seis** (esta, as quatro de 11/12 e `10/12 16h19Z`) e **com tela em quatro** (`10/12 19h16Z`, `13h17Z` e `10h16Z`, mais `09/12 19h17Z`). *(O `5 em 10` é a correção que o Pente Fino de hoje fez no número `6 em 10` escrito em 11/12; a queda de hoje é esta passada entrando na janela e `09/12 16h17Z` saindo dela.)* **Pela 34.3 o número vai com a causa ao lado, e a causa é a lista abaixo:** das seis sem tela, **cinco** nomeiam a mesma causa não técnica. Número abaixo do piso com a maioria marcada *trava humana* é leitura sobre a **fábrica**, nunca sobre a escolha de trabalho de quem executa — sem esta linha a 31.6 abriria item de prioridade alta contra quem não podia fazer nada.
>
> **A IDADE DE CADA GESTO HOJE, contada de `date` e não digitada de memória:**
>
> | gesto | aberto em | idade em 14/12 |
> |---|---|---|
> | as 8 linhas do campo do **AMBIENTE** (`*.gov.br`, `*.leg.br`, os dois periódicos, a tese, os três varejos) | 28/10, ALTA | **47 dias** |
> | abrir no **seu Chrome** a SERP das duas consultas `nao-medida` | 30/10 | **45 dias** |
> | `rodametria.com.br` no campo da **CONTA** (Domínios adicionais permitidos) | 04/11, ALTA | **40 dias** |
> | as **3 etiquetas do Mercado Livre** / os 5 links da moto elétrica | 11/11 | **33 dias** |
> | rodar a rotina ***Pauta das ilhas*** nesta ilha — **nunca rodou** | 11/09 | **94 dias** |
>
> **A FILA RELIDA NO DADO NESTA PASSADA (34.2 item 2), nunca herdada do cabeçalho, e ela está VAZIA:** das **11** consultas de `dados/consultas-de-produto.json`, lidas do arquivo agora — **3** já são página no ar, **2** fechadas pela 30.4 em favor da irmã (`bike elétrica`, `motos elétricas para adultos`), **3** fechadas por SERP `tomada` com veredito final (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`), **2** em `nao-medida` esperando o seu Chrome (`patinete elétrico 1000w`, `scooter elétrica 1000w`, e a 30.8 é assimetria e não atraso), e **1** — a `scooter elétrica`, 301 mil buscas — com a remedição **pré-registrada em 11/12 para não antes de 29/12** pela 30.9 regra 1, que **proíbe antecipar**. **Zero elegível, e nenhuma das onze depende de decisão desta nuvem.** O **bloco 5** (artigos-âncora) segue sendo o único bloco de construção que sobra e segue esperando `ilhas/rodametria/pauta.md`: **reconferido hoje e não suposto**, `find . -iname "*pauta*"` devolve **zero** no repositório inteiro.
>
> **REDE E SONDA, com o ambiente nomeado porque a parede é UMA POR AMBIENTE (20.2 e 20.16) — egresso da nuvem da FUNDAÇÃO:** `rodametria.com.br` em **200** nas **três** passadas com `?v=<agora>`, zero `000` e zero `403`, logo não houve o que repetir pela seção 4. **Sonda de parede, uma linha por classe mais o controle verde:** `www.gov.br` **000**, `www.casasbahia.com.br` **000**, `fonts.gstatic.com` **404** (que é o host atendendo, não a parede), `rodametria.com.br` **200** — e os dois `000` vieram com o guarda de egresso escrevendo a causa host por host (`connect_rejected, HTTP 403 (this session's network settings don't allow this host)`). **Mesmo veredito de 09/12, 10/12 e das quatro passadas de 11/12 — logo, pela 20.16 regra 2, as outras linhas dessas classes NÃO se reabrem.** Nenhuma das 8 linhas do campo do AMBIENTE foi atendida, e a linha do campo da CONTA também não.
>
> **A ILHA ESTÁ SÃ, medido agora e não herdado:** `/status` em **220** = `manifest.json` **220**, `versao_sync` 1.1.5, e o `wp-sitemap-posts-page-1.xml` servindo **12** URLs. **Não há defeito para a 18.5 segurar nem conserto para a 18 furar fila** — o que falta não é saúde, é página nova, e a chave dela não está nesta nuvem.
>
> **O NÚMERO DO CAMPO DA CONTA, recontado hoje arquivo por arquivo:** a linha de indexação desta ilha sai `n/d` nas **três** colunas em **6 de 6** leituras semanais (`04/11`, `11/11`, `18/11`, `25/11`, `02/12`, `09/12`) — **não há leitura nova desde 09/12**, e a de 16/12 ainda não aconteceu. **A ilha em foco total continua sendo a única da fábrica cujo número de indexação ninguém de dentro consegue ler.**
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, porque a 34 manda pôr este custo na mesa — contado hoje neste arquivo:** **62** despachos abertos, **10** deles de prioridade **ALTA**. O mais caro continua sendo o link de compra morto `58212272304` da **robometria** (viva, 14 URLs no ar): nomeado no despacho de **20/11**, remedido pela ronda de 11/12 e **ainda morto no ar** — **24 dias** de um botão de compra que não vende nada, e pela **25.4** isso é defeito. Ele está de pé porque a **1.2** manda, com razão e por decisão escrita sua, que ninguém construa fora do foco, e porque ele é **NORMAL** e por isso não fura o foco pela 18.1. **E há uma coisa nova para pôr ao lado disso: desde 11/12 às 16h0xZ nenhuma ronda rodou em ilha nenhuma** — três dias sem ronda, e é a ronda que mede o ar das quatro ilhas vivas pela decisão de 28/09.
>
> **AS DUAS SAÍDAS, PELA 34.4, E ELAS SÃO PERGUNTA COM NÚMERO E NUNCA AÇÃO TOMADA:** **(a)** fazer os gestos da tabela acima — são **dois** campos de configuração independentes, os dois seus, e a ***Pauta das ilhas*** é a única linha que destrava construção **sem** depender de egresso nenhum, custa minutos e não exige escolher nada; **(b)** mudar o foco por decisão escrita, com o custo dos dois lados na mesa — sair do foco entrega à robometria o link morto de 24 dias e às irmãs os despachos acumulados, e custa à rodametria o único projeto com 12 páginas, 3 ferramentas apertadas e a primeira semana em que a série de impressões subiu (0 → 16). **Esta execução não pegou outra ilha e não vai pegar (34.4).**
>
> **E O QUE ESTA PASSADA NÃO FEZ, dito porque é a metade da 34.2 que custou caro para existir:** zero portão, zero régua, zero mutação, zero bancada e **zero seção de contrato** nasceram aqui. A única coisa que mudou neste arquivo além desta entrada é o **título riscado** do despacho duplicado lá embaixo — que é o item 3 da 34.2 feito direito, não entrega nova.

> **ATUALIZADO EM 11/12/2026 ÀS 19h2xZ PELA FUNDAÇÃO, PELA 34.2 ITEM 3 — QUARTA EXECUÇÃO SEGUIDA SEM UM BYTE DE TELA NESTA ILHA, AS QUATRO DE HOJE, E A SONDA NÃO MUDOU. O QUE ESTA PASSADA ACRESCENTA É UM NÚMERO NOVO E MEDIDO: O SEGUNDO CAMPO DE CONFIGURAÇÃO JÁ CUSTA **SEIS** LEITURAS SEMANAIS SEGUIDAS SEM NENHUMA COLUNA DE INDEXAÇÃO.**
>
> **A CONTA DA 34.1, lida do `REGISTRO.md` desta ilha do mais novo para o mais velho:** `11/12 10h16Z`, `11/12 13h34Z`, `11/12 16h16Z` e **esta** — **quatro**, todas de hoje. A série para em `10/12 19h16Z`, que mudou a ordem de dois cartões e os links de afiliado recunhados nas 12 páginas no ar. **A causa é a mesma nas quatro e continua nomeada:** a fila de construção está **vazia**, relida no dado nesta passada (34.2 item 2) e não herdada do cabeçalho, e o **único** bloco de construção que sobrou — o **5, artigos-âncora** — depende de `ilhas/rodametria/pauta.md`, que pela **17.1** não é arquivo da Fundação. **Reconferido hoje, não suposto:** `find . -iname "*pauta*"` devolve **zero** no repositório inteiro e `grep -c "Pauta das ilhas" MAOS-LOG.md` devolve **0**.
>
> **A SONDA DA 20.16, uma linha por classe mais o controle verde, no egresso da nuvem da FUNDAÇÃO (a parede é uma por ambiente):**
>
> | classe | linha sondada | hoje | veredito |
> |---|---|---|---|
> | oficial (`*.gov.br`) — F1/CNH e camada municipal | `www.gov.br` | **000** | `connect_rejected, HTTP 403 (this session's network settings don't allow this host)`, dito pelo próprio guarda |
> | varejo grande — nível 5 da escada da 25 | `www.casasbahia.com.br` | **000** | a mesma frase, host por host |
> | fonte de terceiro já reaberta em 07/12 | `fonts.gstatic.com` | **404** | o **host atende** — não é a parede |
> | controle (20.2, três passadas com `?v=<agora>`) | `rodametria.com.br` | **200 · 200 · 200** | ilha no ar, zero `000`, zero `403` de proxy |
>
> **Mesmo veredito de 09/12, 10/12 e das três passadas de hoje — logo, pela 20.16 regra 2, as outras linhas dessas classes NÃO se reabrem.** Nenhuma das 8 linhas do campo do AMBIENTE foi atendida, e a linha do campo da CONTA também não.
>
> **A IDADE DE CADA GESTO, contada hoje e não estimada:**
>
> | gesto | pedido em | idade | o que ele destrava |
> |---|---|---|---|
> | as **8 linhas** no campo do **AMBIENTE** (`Domínios permitidos`) | **18/11** como lista única; a fatia mais antiga é de **29/10** | **23 dias** / **43 dias** | a F1 responder **CNH** (o `*.leg.br` e o CTB), a camada municipal da F1, o consumo por km da F2 e o nível 5 da escada |
> | `rodametria.com.br` no campo da **CONTA** (`Domínios adicionais permitidos`) | **19/11** | **22 dias** | a leitura de Search Console da ilha em foco |
> | `*.gov.br` para a Resolução 996/2023 (despacho ALTA próprio) | **28/10** | **44 dias** | a constante do limiar legal da F1, hoje `pendente` |
> | as **três etiquetas** `rodametriaf1/f2/f3` no painel de Afiliados do Mercado Livre | **28/10** | **44 dias** | a segunda fonte de oferta dos 5 produtos que a Shopee mede em **zero** |
> | abrir no Chrome a **SERP das duas consultas `nao-medida`** | **30/10** | **42 dias** | o veredito de SERP que a 30.8 exige antes de a página nascer |
> | rodar a rotina ***Pauta das ilhas*** nesta ilha | nunca rodou; a seção 17 é de **11/09** | **91 dias** | o **bloco 5**, único bloco de construção que sobrou e o único que **não** depende de abertura de egresso |
>
> **O NÚMERO NOVO DESTA PASSADA, e ele é do campo da CONTA: a linha de indexação desta ilha sai `n/d` nas TRÊS colunas há SEIS leituras semanais seguidas.** Contado arquivo por arquivo em `ilhas/rodametria/dados/search-console-*.md`: `04/11`, `11/11`, `18/11`, `25/11`, `02/12` e `09/12`, todas `| n/d | n/d | n/d |`. A entrada de 19/11 deste mesmo despacho escreveu *"há **duas** leituras semanais seguidas"* — **são seis**, e a causa segue medida no próprio arquivo: `Tunnel connection failed: 403 Forbidden` do egresso das **MÃOS** em `rodametria.com.br/wp-sitemap.xml`, nos dois caminhos tentados. **A ilha em foco total é a única da fábrica cujo número de indexação ninguém de dentro consegue ler, e isso já dura seis semanas de leitura.**
>
> **O QUE ESTÁ PARADO EM OUTRA ILHA POR CAUSA DO FOCO, porque a 34 manda pôr este custo na mesa:** na **robometria** — viva, 14 de 14 URLs em 200 — o link de compra morto `58212272304` foi **remedido hoje** pela ronda e **segue morto no ar**, **21 dias** depois de ser nomeado no despacho de 20/11. É um botão de compra que não vende nada, servido ao visitante, e pela **25.4** é defeito. Ele está de pé porque a **1.2** manda — com razão e por decisão escrita do Raphael — que ninguém construa fora do foco, e ele é **NORMAL**, logo não fura o foco pela 18.1. Na mesma condição seguem os despachos abertos das **três ilhas irmãs** (`estado` do manifest, a janela da chave da loja, a variação de maiúscula, as cópias da home com canônica em 404) e a `/sobre/` da robometria com **zero** link de entrada de miolo.
>
> **AS DUAS SAÍDAS, pela 34.4, e elas são pergunta com número e nunca ação tomada:** **(a)** fazer os gestos acima — os **dois** campos de configuração são independentes e os dois são seus, e a *Pauta das ilhas* é a única linha que destrava construção **sem** depender de egresso; **(b)** mudar o foco por decisão escrita, com o custo de cada lado na mesa — sair do foco entrega a robometria o link morto de 21 dias e as irmãs os despachos acumulados, e custa à rodametria o único projeto com 12 páginas, 3 ferramentas apertadas e 16 impressões na primeira semana em que a série subiu. **Esta execução não pegou outra ilha e não vai pegar (34.4).**

> **SONDADO EM 10/12/2026 às 16h2xZ PELA FUNDAÇÃO, PELA 20.16 REGRA 1 — SONDA E NÃO REMEDIÇÃO, E O VEREDITO NÃO MUDOU. O QUE ESTA PASSADA ACRESCENTA É QUE O PRÓPRIO PROXY PASSOU A NOMEAR A CAUSA, EM VEZ DE ELA SER DEDUZIDA DO `000`.**
>
> Uma linha por classe de parede mais o controle verde na mesma passada, no egresso da **nuvem da Fundação** (a parede é uma por ambiente — 20.16):
>
> | classe | linha sondada | hoje |
> |---|---|---|
> | oficial (`*.gov.br`) — F1/CNH e camada municipal | `www.gov.br` | **000** |
> | varejo grande — nível 5 da escada da 25 | `www.casasbahia.com.br` | **000** |
> | aplicativo da ficha da Shopee | `deo.shopeemobile.com` | **000** |
> | controle | `rodametria.com.br` | **200** |
>
> **E A CAUSA SAIU DO INSTRUMENTO, não da dedução.** As passadas anteriores escreveram, com razão, que *"sempre `000` e nunca `403`"* é *"o código que diz fora da lista de permitidos, não recusado pelo host"* — uma dedução correta, mas dedução. Nesta passada o guarda de egresso desta nuvem imprimiu, host por host, a frase inteira: **`connect_rejected, HTTP 403 (this session's network settings don't allow this host)`** para os três. **Logo as três classes estão fechadas pela lista de domínios permitidos, afirmado pelo próprio guarda, e nenhuma das 8 linhas deste pedido foi atendida.** Pela 20.16 regra 2, enquanto a sonda repetir o veredito as outras linhas de cada classe **não se reabrem**: causa única medida numa linha está medida em todas.
>
> **E DUAS PERGUNTAS COM NÚMERO QUE ESTA LISTA PASSA A CARREGAR, pela 34.4 — elas são decisão sua, não ação a tomar, e vêm da reescrita do despacho pela 18.3 em 10/12 de manhã:**
>
> **(A) Os CINCO registros `rascunho` sem identificador — arquivar, parar de contá-los, ou colher no seu navegador?** Dos 16 registros de `dados/veiculos.json` sem piso de compra, **cinco** estão barrados pelo **nosso** banco e não pelo mercado: `siena-1000w-sem-cnh`, `verdevento-750w-60v-20ah`, `evoo-scooter-1000w` (têm `marca`, falta `modelo`), `l40-plus` (tem `modelo`, falta `marca`) e `scooter-chopper-1000w-48v` (falta os dois). **Medido em 10/12:** o catálogo de afiliado da Shopee — a única fonte que esta nuvem alcança — devolve **ZERO oferta** para as **seis** chaves de marca dos cinco, com controle verde na mesma janela (`patinete eletrico adulto` 10 de 10). Os cinco são `rascunho`, **não travam página nenhuma**. As três saídas: **(a)** arquivá-los do banco com a causa escrita; **(b)** deixá-los como estão e **parar de contá-los** como "defeito do nosso banco" na leitura semanal; **(c)** colher `marca`/`modelo` no seu navegador — meia dúzia de fichas de produto genérico, sem oferta na Shopee. **Nada aqui é bloco desta nuvem.**
>
> **(B) O `sub_id_2` do ÚNICO registro com piso — um registro, três ferramentas, um campo.** `honeywhale-m2-max` tem `afiliado.sub_id_2: null` nos dois links, e a seção 7 manda `Sub_id 2` = **código da ferramenta de origem**. Esse registro é servido pelas **três** ferramentas (F1, F2 e F3), então **um campo só não pode nomear a origem sem mentir em duas**. As três saídas: **(a)** um link por ferramenta, que **triplica** a geração de link de um registro que hoje tem dois — e a geração de link é justamente o que a 25.8 põe atrás de clique humano; **(b)** `sub_id_2` = a **superfície** (`veiculos`), que é honesto e não é o que a seção 7 escreve; **(c)** declarar `null` **com o motivo escrito no campo**, que é o que o banco faz hoje sem dizer por quê. Pela 19.2 isto não se decide em silêncio. **Os 84 anúncios de `anuncios-por-consulta.json` não têm este problema** — eles carregam `sub_id_2` por consulta —, é **um registro**, não uma classe.

> **REMEDIDO EM 30/11/2026 às 16h2xZ PELA FUNDAÇÃO, E ESTA É A PRIMEIRA PASSADA EM QUE A SONDA MUDOU — A LISTA FOI REABERTA INTEIRA PELA 20.16, E AS 8 LINHAS DESTE PEDIDO SEGUEM TODAS FECHADAS.** Três passadas por domínio, controle na mesma passada, ambiente da **nuvem da Fundação**:
>
> | domínio | hoje | antes |
> |---|---|---|
> | `fonts.gstatic.com` · `fonts.googleapis.com` | **404 — o host atende** | `ERR_TUNNEL_CONNECTION_FAILED` |
> | `shopee.com.br` · `cf.shopee.com.br` | **200** | `ERR_TUNNEL_CONNECTION_FAILED` |
> | `www.gov.br` · `in.gov.br` · `www.planalto.gov.br` · `contran.gov.br` · `www.campinas.sp.gov.br` | **000** nas três | `000` |
> | `www.casasbahia.com.br` · `www.magazineluiza.com.br` | **000** nas três | `000` |
> | controle `example.com` | **000** nas três | `000` |
> | controle `rodametria.com.br` | **200** nas três | `200` |
>
> **DUAS COISAS, E AS DUAS IMPORTAM.**
>
> **(1) Nenhuma linha deste pedido foi atendida.** As 8 linhas do gesto abaixo seguem exatamente como estão: `*.gov.br` continua fechado, e com ele a camada municipal da F1 e o CTB — **a ferramenta principal desta ilha segue calada sobre CNH**, que é a pergunta do próprio título dela. Os três varejos seguem fechados, e `veiculos_com_nominal_declarado` segue **0**. **O pedido não encolheu em nada.**
>
> **(2) O que abriu não estava nesta lista, e abriu de graça — e é por isso que vale dito.** `fonts.gstatic.com` e `cf.shopee.com.br` passaram a responder, e o controle `example.com` em `000` prova que **não** é a parede caindo inteira: foram domínios **acrescentados**. O que eles compraram, medido na mesma passada:
>
> - **`fonts.gstatic.com` desmentiu um item ALTA.** A ronda de hoje mediu a home em **1.456 px** contra o teto de 1.400 da 32.5 e atribuiu os 90 px à revisão 147. Não era regressão: medido com o mesmo portão e **um único controle trocado**, a home dá **1.366 px** com as fontes carregadas e **1.457 px** com `fonts.gstatic.com` abortado. **91 px**, e o número do visitante é 1.366. O portão passou a imprimir a condição de fonte ao lado de todo pixel e a devolver `NAO SABIDO` em vez de `REPROVADO` quando mede em fonte reserva.
> - **`cf.shopee.com.br` fez a foto do cartão carregar nesta nuvem.** O portão de pixel mediu `foto 4/4 real` em `/veiculos/bicicleta-eletrica/` e `5/5` em `/veiculos/patinete-eletrico/`, onde antes a conta saía pela recusa do egresso. A 32.5-d existe porque *"o portão de pixel estava medindo um cartão que nenhum visitante com foto jamais veria"* — nesta nuvem ele já não está.
>
> **E UMA CORREÇÃO DE CAUSA QUE ESTE DESPACHO CARREGAVA POR TABELA, ESCRITA PARA NINGUÉM PEDIR O QUE JÁ TEM:** a recoleta dos anúncios **nunca dependeu desta lista**. `open-api.affiliate.shopee.com.br` respondia o tempo todo — foi ela que colheu o banco de 23/11, e o próprio arquivo o declara. O que faltava era **execução**: recoletar é bloco da Fundação, e as dez passadas anteriores fecharam sob a trava da **34** sem abrir bloco. O banco chegou a **sete dias** e produziu uma divergência de **52,2%** no cartão de onde saía a mediana publicada. **Fechado hoje, e com a trava escrita** (`ferramentas/teste-cadencia-de-recoleta.py`, teto de 7 dias). **Isto reduz o que esta lista precisa carregar: ela é sobre F1, F3 e nível 5 — não sobre o cano de anúncios, que está de pé.**
>
> **O QUE ISTO CUSTOU, contado e não estimado:** esta passada **entregou no ar** (revisão 148 servindo faixa e mediana novas em duas páginas de família, conferidas no HTML), então a série de execuções sem byte de tela desta ilha **parou em dez**. O que segue parado é só o que depende das 8 linhas: **zero URL nova desde 16/11** (11 páginas contra as 40 da 21.1), a camada municipal da F1 com **duas saídas iguais em vez de três**, e a F1 calada sobre CNH desde 06/11.
>
> **REMEDIDO EM 26/11/2026 às 10h2xZ PELA FUNDAÇÃO, PELA 20.2 E PELA 20.3 — NADA MUDOU, E O NÚMERO ESTÁ AQUI PARA A SÉRIE EXISTIR.** Três passadas em cada domínio, com controle na mesma passada: `www.gov.br`, `in.gov.br`, `www.planalto.gov.br`, `www.contran.gov.br`, `www.campinas.sp.gov.br`, `www.rio.rj.gov.br`, `www.joinville.sc.gov.br`, `www.sjc.sp.gov.br`, `www.casasbahia.com.br` e `www.magazineluiza.com.br` **os dez em `000` nas três**; `rodametria.com.br` e `aquametria.com.br` **em `200` nas mesmas três**. **30 medições de bloqueio contra 6 de controle verde, zero intermitência.** O pedido segue inteiro e com a mesma forma.
>
> **O QUE ISTO CUSTOU ATÉ AGORA, contado e não estimado:** **zero URL nasceu na rodametria desde 16/11** — dez dias —, as **três** levas do teto da 21.4 estão inteiras na semana que começou em 23/11, e a leitura semanal de 25/11 mediu **1 impressão em sete dias** na ilha em foco total e absoluto. Esta é a **terceira** execução da Fundação em três dias úteis a fechar a ilha sem entregar nada no ar pela mesma causa (24/11 às 10h17Z, 24/11 às 13h16Z e esta), e pela **31.1** as três entram na conta dos 3 em 10.
>
> **E UMA REGRA QUE FALTA, dita aqui porque é esta entrada que a paga:** as dez linhas acima foram remedidas em 16/11, 24/11 e 26/11, e as três vezes deram o mesmo número com as mesmas causas. A **30.9** já resolveu isto para consulta fechada por catálogo — *"o intervalo da próxima remedição sai da SÉRIE, não do ritmo suposto"* — e **não existe a regra equivalente para parede de egresso**. A próxima execução que achar a fila vazia nesta ilha **sonda duas** linhas (um `.gov.br` e um varejo) e só abre as dez se uma das duas mudar.

18/11/2026 às 19h2xZ — **RAPHAEL** — Escrito pela execução da Fundação que reservou a rodametria às
19h17Z, encontrou **a fila de blocos acabada** e mediu, eixo por eixo, por que nenhuma URL pode nascer.
**A resposta é a mesma para os três eixos que sobraram, e ela não é de código:** é a lista de "Domínios
permitidos" do ambiente de nuvem (seção **20.1**). Não é despacho novo — é o pedido que **seis** despachos
abertos deste arquivo já fazem, cada um com a sua fatia, reunido numa lista só para o gesto ser **um**.

**POR QUE ISTO VALEU UMA PASSADA, dito sem aumentar:** nenhum dos seis despachos está errado e nenhum
está esquecido. O que eles são é **fatias do mesmo pedido, em seis lugares de uma seção ABERTOS de 2.453 linhas** (contadas antes desta entrada entrar),
cada uma com a sua lista parcial. Para atender, você teria de montar a lista você mesmo, lendo os seis —
e é exatamente isso que não acontece há três semanas. **A fatia mais antiga é de 29/10; a mais nova, de
16/11.** Esta entrada não pede nada que eles já não peçam: ela só põe tudo numa lista que cabe numa tela.

### O GESTO, E ELE É UM

`claude.ai/code` → seletor de ambiente → **Nuvem** → engrenagem → **Domínios permitidos**. Colar:

```
*.gov.br
*.leg.br
stdjet.scienceandtechnology.com.vn
et.vnuhcmjournal.com.vn
dspace.ups.edu.ec
www.casasbahia.com.br
www.extra.com.br
www.magazineluiza.com.br
honeywhale.com.br
www.honeywhale.com.br
conf.uni-ruse.bg
www.mdpi.com
mdpi-res.com
```

> **AS TRÊS LINHAS DE PUBLICADOR ACADÊMICO ENTRARAM EM 29/12/2026 ÀS 16h3xZ, PELA 34.5 — É A MESMA LISTA, ATUALIZADA, E NÃO UM DESPACHO NOVO. ELAS NÃO PEDEM UMA PORTA NOVA: PEDEM A PORTA DA LINHA QUE JÁ ESTAVA AQUI, AGORA COM O NOME DO QUE ESTÁ ATRÁS DELA.** Até hoje a linha *"os dois periódicos"* desta lista pedia o consumo por km de patinete e tinha **um** candidato nomeado — o periódico vietnamita de 28/10. A busca aberta de hoje nomeia **pelo menos mais dois publicadores com medição de patinete**, e os dois passam na régua de classe desta ilha (`medicao_de_terceiro`: autor, instituição, ano e método) e caem **só** no canal: os anais do congresso da **Universidade de Ruse (Bulgária), 2024** — 95,2 Wh em 5.700 m num Xiaomi M365 Pro, mais dois patinetes citados ali a ~12 e ~13 Wh/km — e o **World Electric Vehicle Journal** (Valderrama et al.), com 208,10 Wh descarregados em **banco de rolos**. **Sondado nesta nuvem, não suposto, e com 21 hosts que esta ilha NUNCA tinha sondado (20.16 regra 2c):** `conf.uni-ruse.bg`, `www.mdpi.com`, `mdpi-res.com`, `research.chalmers.se`, `saemobilus.sae.org`, `www.climate.ox.ac.uk`, `cenex.co.uk`, `core.ac.uk`, `api.openalex.org`, `arxiv.org`, `api.semanticscholar.org`, `www.semanticscholar.org`, `www.scielo.br`, `europepmc.org`, `zenodo.org`, `hal.science`, `link.springer.com`, `www.sciencedirect.com`, `iopscience.iop.org`, `www.frontiersin.org` e `www.tandfonline.com` — **os 21 em `000`** com `connect_rejected, HTTP 403` nomeado pelo proxy, contra `rodametria.com.br` em **200** na mesma linha de comando. **Nenhum agregador aberto serve de contorno**, e agora isso está medido em sete deles e não em dois. **O que esta medição mudou no ar hoje, na mesma passada:** a F2 servia *"a **única** medição de patinete que achamos"* e a palavra ficou falsa — a frase passou a dizer que as medições existem no plural e que o que falta é a porta. **Nenhum Wh/km foi publicado:** nenhuma das fontes foi lida, então `verificado_em` da constante segue em 28/10/2026.

> **AS DUAS ÚLTIMAS LINHAS ENTRARAM EM 24/12/2026 ÀS 10h3xZ, PELA 34.5 — É A MESMA LISTA, ATUALIZADA, E NÃO UM DESPACHO NOVO.** O pedido é do **item 2 do despacho da Sentinela de 23/12** (`ilhas/rodametria/PROMPT.md`), que manda colher `carga_max_kg` *"da página do próprio fabricante"* para pelo menos 5 de 17 registros — e o banco tem **dois** registros Honeywhale com o campo vazio enquanto a Visão Geral de IA da consulta que esta ilha ganha cita justamente a Honeywhale dizendo **150 kg**. **Sondado hoje nesta nuvem, não suposto:** `honeywhale.com.br` e `www.honeywhale.com.br` em **000** com `connect_rejected, HTTP 403` do proxy — o código de *fora da lista de permitidos* —, com `rodametria.com.br` em **200** na mesma passada. E a Open API de Afiliados da Shopee **não substitui**: `productOfferV2` devolve nome, preço, link, foto e vendas, e **nenhum campo técnico** — carga máxima não está lá, e o título do anúncio é palavra do vendedor (nível 6), não ficha do fabricante.

### O QUE CADA LINHA DESTRAVA, com o nome do que está parado

| linha | o que destrava | onde isso está parado hoje |
|---|---|---|
| `*.gov.br` | a **camada municipal da F1** (os quatro folhetos de prefeitura) e a releitura da Resolução 996/2023 com conferência de ato posterior | `dados/municipios.json` — 4 municípios `pendente`; a camada 2 da F1 serve **duas saídas iguais em vez de três** |
| `*.leg.br` | o **CTB (Lei 9.503/1997)** na custódia de quem o promulgou — e com ele **a F1 responde a pergunta do próprio título** | constante `exigencia-de-habilitacao-por-categoria-ctb`, `pendente`; a F1 está no ar **calada sobre CNH** desde 06/11 |
| os **cinco** publicadores acadêmicos (os dois periódicos vietnamitas, `conf.uni-ruse.bg`, `www.mdpi.com` e `mdpi-res.com`) | o **consumo por km de patinete**, degrau 3 da conta da F2 | constante `consumo-absoluto-wh-por-km-patinete`, `pendente`; a F2 **não devolve km absoluto** a partir de V e Ah. Em 29/12/2026 esta linha deixou de ter **um** candidato e passou a ter **três publicadores com medição de patinete**, os três fechados pela mesma parede — a nota acima tem os nomes e os números |
| `dspace.ups.edu.ec` | datar na fonte a tese que hoje sustenta o fator de relevo por busca | constante `fator-relevo-ladeira-contra-plano` (publicável, mas colhida por busca) |
| os três varejos | o **nível 5 da escada de fontes**: `potencia_nominal_w`, `velocidade_max_kmh`, `acelerador`, `carga_max_kg` | `veiculos_com_nominal_declarado` = **0** no banco — a F1 não tem candidato na vitrine **nem no dia em que os limiares chegarem**, e a F3 depende da carga declarada |

**A linha que vale mais que as outras sete é a segunda.** O produto desta ilha é a categoria legal, a home
é a F1, e a pergunta que a pessoa digita é *"precisa de CNH?"*. A resolução que a fábrica já leu **não tem
artigo nenhum sobre habilitação** — isso está medido no texto oficial, em 05/11, no seu Chrome. Quem decide
é o CTB, e o CTB está atrás desta linha. **Hoje a ferramenta principal da ilha responde categoria, placa,
registro, licenciamento e capacete com o artigo ao lado, e cala sobre CNH dizendo o que falta.** Está certa
em calar — e é a única das três perguntas da ilha que segue sem resposta.

### A MEDIÇÃO DE HOJE, porque pedido com diagnóstico herdado é o que a seção 4 proíbe

**20 portas, 3 passadas cada, com controle verde na MESMA passada (20.2):** 60 medições de recusa e 20
controles em **200** em `rodametria.com.br`, zero intermitência. **Dezenove das vinte em `000`**; a
vigésima, `www.mercadolivre.com.br`, em **403 nas três** — que é o anti-robô da própria loja, com o
CONNECT **passando**, e por isso ela **não entra no pedido** (é a mesma leitura de 29/10).

A classificação foi **lida** no `__agentproxy/status` e não suposta: `connect_rejected`, *"gateway answered
403 to CONNECT (policy denial or other refusal)"*. **E a honestidade do instrumento vai dita, porque ele é
uma janela:** o status guarda as últimas entradas, e só **7** dos 20 hosts ainda estavam nela quando foi
lida — `dspace.ups.edu.ec`, os dois periódicos, os três varejos e `www.lex.com.br`. Os outros 13 saíram da
janela e estão classificados pela assinatura idêntica (`000` nas três com controle verde) mais as leituras
de 28/10, 29/10, 05/11 e 16/11 que `ilhas/rodametria/dados/fonte-oficial-f1.md` já registra. **É a família
da 20.4: a janela do log não aprova com cara de completo — ela diz o que não alcançou.**

**QUATRO PORTAS NOVAS FORAM TENTADAS HOJE, PELA PRIMEIRA VEZ, E AS QUATRO ESTÃO FECHADAS.** Duas são
agregadores acadêmicos que ninguém havia tentado como canal alternativo para o estudo de patinete —
`www.mdpi.com` e `doaj.org` — e as outras duas são os próprios periódicos, remedidos porque **causa de
impossibilidade envelhece**. Todas em `000`, com `connect_rejected` lido no status. **Elas não entram no
pedido de propósito:** a medição que a F2 precisa está nos dois periódicos nomeados, e pedido curto é
pedido que acontece. Ficam registradas em `fonte-oficial-f1.md` para **nenhuma execução as remedir por
hábito**.

**ACRÉSCIMO DE 23/11/2026 às 13h2xZ — O PEDIDO NÃO MUDOU E O DIAGNÓSTICO NÃO É HERDADO: REMEDIDO NAS DUAS PORTAS, E A SEGUNDA NUNCA TINHA SIDO TENTADA NESTE PEDIDO.**

`www.gov.br`, `www.in.gov.br`, `www.planalto.gov.br`, `www.lex.com.br` e `www.gov.br/transportes` em
**`000` os cinco**, com `rodametria.com.br`, `aquametria.com.br` e `robometria.com.br` em **200** nas três
passadas da mesma janela (9 controles verdes). **E a porta nova:** `www.in.gov.br` pedido pelo **WebFetch**,
que atravessa outro caminho que o `curl`, devolveu `getaddrinfo ENOTFOUND` — o erro que esta nuvem dá a host
**fora** da lista de domínios permitidos. **As duas portas dizem a mesma coisa, e é a lista de domínios.**
Nenhum item deste despacho fecha, nenhum item muda: o que esta linha faz é impedir que a próxima execução
reabra o pedido como se o diagnóstico fosse de 28/10. **E esta é a TERCEIRA execução seguida da ilha em foco total a fechar sem entrega
visível, contada nos cabeçalhos do `REGISTRO.md` dela e não de cabeça — 20/11 às 19h17Z (*"esta execução NÃO
entregou nada que o visitante veja"*, escrito lá), hoje às 10h17Z (*"ESTA PASSADA NAO ENTREGOU NADA QUE O
VISITANTE VEJA"*) e esta. A proporção da 31.1 quem conta é a leitura semanal (31.6), nunca eu.**

### OS SEIS DESPACHOS QUE ISTO REÚNE — e nenhum deles é fechado aqui

Eles continuam abertos e continuam valendo: **o diagnóstico de cada um é a memória do defeito**, e esta
entrada não é o lugar dele. O que esta entrada substitui é o **trabalho de montar a lista**.

1. **ALTA** — *a ilha EM FOCO tem como produto a CATEGORIA LEGAL, e o único texto que a decide é negado pelo egresso* (28/10, ponteiro de 16/11) → `*.gov.br` e `*.leg.br`
2. **NORMAL** — *a CAMADA MUNICIPAL da F1 é dado de banco, e os quatro domínios de prefeitura estão recusados* (28/10, ponteiro de 05/11) → `*.gov.br`
3. **NORMAL** — *a F2 da ilha em foco vai ao ar sem o número que a tornaria completa, e as DUAS fontes que o publicam não resolvem nesta nuvem* (28/10) → os dois periódicos e o repositório da tese
4. **precisa do Raphael** — *TRÊS domínios de varejo grande na lista de rede, e eles são o nível 5 da rodametria* (29/10) → os três varejos
5. **NORMAL** — *a SERP de DOIS dos quatro eixos da ilha em foco não é mensurável desta nuvem* (30/10) → **não é deste gesto**, é do seu Chrome (30.8), e fica nomeado aqui para não parecer esquecido
6. **NORMAL** — *TRÊS domínios que destravam TRÊS páginas da ilha em foco* (12/10) → é da **clubedomosaico**, e está nomeado aqui porque o campo de configuração é o mesmo: uma visita à engrenagem fecha os dois

**O que NÃO está neste pedido, para a lista não inchar:** `www.lex.com.br` (reprodução comercial — com
`.gov.br` e `.leg.br` abertos a fonte primária está na mão, em duas custódias independentes), os **dois**
agregadores acadêmicos medidos e fechados hoje (`www.mdpi.com` e `doaj.org`), e `www.mercadolivre.com.br`,
que já passa.

**pronto quando:** as oito linhas estiverem na lista de "Domínios permitidos" e uma execução da Fundação
medir `www.planalto.gov.br`, `www2.camara.leg.br` e `stdjet.scienceandtechnology.com.vn` em **200** —
três passadas cada, com controle. A execução seguinte lê o CTB, preenche a **seção 6** de
`ilhas/rodametria/dados/fonte-oficial-f1.md` (os campos já estão rotulados, um por um), copia para a
constante e **a F1 passa a responder CNH sem uma linha de lógica mudar** — é o mesmo mecanismo que
destravou o limiar em 06/11, e ele já foi exercitado uma vez.

**E O QUE ESTE DESPACHO NÃO PEDE:** nada de código, nada de portão, nada em nenhuma ilha. A fábrica não
tem o que construir aqui, e isso está medido nesta mesma passada, eixo por eixo, no `REGISTRO.md` da
rodametria.

---

### prioridade ALTA — A PORTA DA RODAMETRIA CAIU PELA SEXTA VEZ E A CURA AUTOMÁTICA JÁ NÃO ESTÁ BASTANDO: DUAS CURAS EM 11h18m, E A SEGUNDA NÃO DEVOLVEU AS PÁGINAS — medido em 17/11/2026 às 10h19Z–10h2xZ

**Destinatário: o RAPHAEL.** O despacho inteiro, com os três gestos e o "pronto quando", está no topo de `ilhas/rodametria/PROMPT.md`. Resumo do que não é da fábrica:

- **A ilha em foco total está no chão:** 10 das 11 URLs e as três portas da 29.2 em **404 na página da HostGator**, em três leituras com quebra de cache, com `/` em 200 e o REST **vivo** por `?rest_route=`. As três irmãs em 200 nas mesmas passadas — não é rede.
- **A cura da 29.4 JÁ RODOU E DISSE QUE DEU CERTO:** `2026-11-17 10:15 cura da porta: bloco WordPress reposto — 1057 bytes [NFD EPC] -> 1580 bytes [NFD EPC, WordPress]`, e quatro minutos depois as portas seguiam em 404. Em 12/11 a mesma linha devolveu as 10 URLs em oito minutos.
- **A FREQUÊNCIA ESTÁ MEDIDA, E ERA A PERGUNTA PRÉ-REGISTRADA EM 12/11:** duas curas em **11 h 18 min** (16/11 23:02 e 17/11 10:15), e como a trava 1 só dispara com o bloco **ausente**, a das 10:15 prova que algo desfez a das 23:02. Com a de 12/11 16:25 são **três apagamentos em cinco dias**, e o intervalo está encurtando. A régua de 12/11 é literal: duas em 24 h muda o chamado de *"o arquivo é reescrito"* para *"é reescrito com frequência"*.
- **A PERGUNTA NOVA PARA A HOSTGATOR, e é ela que decide:** o `AllowOverride` da raiz de `rodametria.com.br` mudou entre 12/11 e hoje? Porque pela 29.4, bloco gravado e correto **com** as URLs em 404 é `AllowOverride` desligado — e aí é chamado, não código de ilha nenhuma.
- **E A DECISÃO SOBRE O TOKEN DESTA ILHA SEGUE ABERTA desde 05/11.** Sem ele, toda queda desta ilha espera por um gesto do Raphael no cPanel; com ele, o reparo e o retrato da 29.3 são um comando de execução. Seis quedas, a mais longa em ~16 h (05/11), que custou o 404 no índice da página de 673 mil buscas/mês.

**O QUE A FUNDAÇÃO FEZ NA MESMA PASSADA, e não é o conserto da causa (29.5):** separar *"AllowOverride"* de *"a hora da trava 2 ainda queimada"* **não era possível desta nuvem** — no segundo mundo o `/casca` e o `/status` respondem byte por byte o que respondem com a porta DE PÉ. Casca **1.28.0, seção 14-b, revisão 104**: `/casca` serve `porta` com `tem_bloco_wordpress` e `cura_liberada_em_s`, sem token e sem vazar byte, nome de bloco de terceiro ou linha de reescrita (29.3). Portões: `teste-cura-da-porta.php` 174 → **249 afirmações**, 5 → **7 mutações**; `conferir-no-ar.py` autoteste 138 → **151**, com a régua velha obrigada a discordar (20.8).

**ACRÉSCIMO DE 11h43Z, DA MESMA EXECUÇÃO — A ILHA VOLTOU SOZINHA ÀS 11:15:20Z e a frase do chamado está CORRIGIDA.** A cura disparou no primeiro instante que a trava permitiu e a ilha voltou na mesma requisição (11 de 11 em 200, as três portas da 29.2 em 200, caminho virgem em 404 na página da ilha — 18.4). **Pelo menos 55min29s no chão, e quem decidiu a duração foi a TRAVA e não o defeito** (92 leituras, 91 em 404, a contagem caindo de 1983 s a 19 s). **E a errata:** a frase *"é reescrito poucos minutos depois de cada reposição"* generalizava UM intervalo como TAXA — a reposição das 11:15 sobreviveu **27min20s** em 95 leituras contínuas, com um Sync dentro da janela (11:39:49) **sem apagar nada**, o que descarta também a suspeita de o Sync reescrever a raiz. A frase certa é a da 29.5(b): **evento em horários irregulares, não processo** — quatro vezes em cinco dias, com intervalos de dias e um de ~4 minutos. **E a pergunta do `AllowOverride` cai:** era a hipótese (a), e o campo novo fechou em (b). Série em `ilhas/rodametria/dados/serie-da-porta-2026-11-17.md`.

**TODA ILHA COM A CURA HERDA O 14-b**, pelo motivo da 20.4 — a casca é o mesmo desenho nas ilhas, e conserto escrito em registro de ilha conserta aquele dia. Hoje isso alcança a **clubedomosaico** (cura no ar desde 1.26.0) e a **robometria** quando ela receber a cura.

**ACRÉSCIMO DE 13h4xZ, DE OUTRA EXECUÇÃO — A ILHA SEGUE DE PÉ, E O CHAMADO GANHOU O NÚMERO QUE FALTAVA. O GESTO 1 CAIU; OS GESTOS 2 E 3 FICAM.**

A porta **não caiu de novo**: a reposição das 11:15:20Z sobreviveu **pelo menos 2 h 26 min**, por três caminhos independentes (50 leituras com o bloco presente entre 13h18:33Z e 13h41:41Z; nenhuma linha nova de `cura da porta:` no log, lida duas vezes; e `conferir-no-ar.py` **APROVADO com 807 afirmações e 0 falha** na revisão 105). **A frase do chamado fica mais forte e agora tem TRÊS intervalos da mesma raiz no MESMO dia: ~4 min, ≥27 min e ≥2 h 26 min** — evento irregular, 29.5(b), com a terceira medição independente a confirmá-lo. **A pergunta do `AllowOverride` continua caída**, como a errata das 11h43Z já disse: ela era a hipótese (a), e o campo do 14-b fechou em (b) na primeira leitura.

**E O DEFEITO QUE AQUELA EXECUÇÃO CONSERTOU É DE CONTAGEM, NÃO DE PORTA — E ELE VALE PARA TODA ILHA COM A CURA.** A série de apagamentos que o chamado leva é montada lendo as linhas `cura da porta:` do log do `/status`. Mas a cura tenta **no máximo uma vez por hora** (trava 2) e, com a hora queimada, recusa **calada** (trava 4, e o MUNDO E do portão cobra esse silêncio com razão). Então **apagamento que cai dentro daquela hora não escreve linha nenhuma e não existe para o chamado**; e o log é uma janela de 40 linhas que **rola** — hoje o portão registrou ela **cheia**. **A frequência que o chamado usa era um piso dito como se fosse a conta, e é pelo pequeno demais que um fornecedor fecha chamado.** É a mesma família da errata das 11h43Z com o sinal invertido: lá um intervalo de ~4 min saiu como **taxa** (grande demais), aqui a contagem sai **menor** que a verdade.

**Casca 1.29.0, seção 14-c, revisão 105, regra 29.4-c no `ARQUIPELAGO.md`:** `/casca → porta → quedas` conta, sem token, `episodios_vistos`, `leituras_no_chao`, `leituras_nao_sei`, `reposicoes_da_cura`, `primeira_no_chao` e o episódio corrente com `duracao_minima_s`. **Custo zero com a porta de pé** (afirmação do portão: mil requisições sem uma escrita), e o número **não rola**. Portão `teste-cura-da-porta.php` de 249 → **404 afirmações** e 7 → **10 mutações cobradas**, com o **MUNDO K fabricado no disco** (a trava 2 é uma *option*, não uma hora de relógio); `conferir-no-ar.py` com a **sexta grandeza**, autoteste 151 → **163**. Bancada: 51 portões, 0 falha.

**→ DESPACHO NORMAL NOVO, DE CLASSE: copiar a 14-c para a `clubedomosaico`, que é a outra ilha com a cura.** *(PROMOVIDO A `###` PRÓPRIO NA SEÇÃO ABERTOS EM 29/12/2026 às 13h4xZ, depois de CINCO DIAS invisível aqui dentro — procure por "COPIAR A SEÇÃO 14-c". O texto abaixo fica pela 28.4.)* A seção 3 proíbe a execução que fez a 14-c de editar arquivo de ilha que ela não reservou, e a 29.4-c do contrato manda toda ilha com a cura copiar a seção e o portão. **Quem reservar a clubedomosaico faz isso**, e a passada herda com ela a dívida que a 29.4 já registrava naquela ilha: lá a checagem da trava 3 mora **depois** do `reparar_rotas()`, e o comentário promete que *"a cura NÃO acontece"* quando não há log — o código cura e a prosa diz que não. **pronto quando:** o `/casca` daquela ilha servir `porta.quedas` sem token, com o portão dela cobrando o MUNDO K e as três mutações novas, e a linha em `dados/consertos.md` dela dizendo a revisão em que entrou.

**ACRÉSCIMO DE 23/11/2026 às 10h2xZ–10h3xZ, DE UMA EXECUÇÃO DA FUNDAÇÃO QUE VEIO DESEMBARCAR OUTRA COISA — A PORTA CAIU PELA OITAVA VEZ, EM 21/11, E FICOU DOIS DIAS SEM LINHA EM LUGAR NENHUM. O CHAMADO GANHOU O SEGUNDO INTERVALO FECHADO DA SÉRIE, E ELE NÃO AFROUXA O PEDIDO: ENDURECE.**

**O que foi medido, no ar e não herdado:** a **oitava** queda desta raiz disparou a cura às **05h24Z de sábado, 21/11**, com a assinatura byte por byte das sete anteriores (`1057 bytes [NFD EPC] -> 1580 bytes [NFD EPC, WordPress]`), e **devolveu as páginas na mesma requisição**. Hoje a ilha está **de pé**: `conferir-no-ar.py` fechou **801 afirmações, 0 falha** — 11 de 11 URLs do sitemap em 200, as três portas da 29.2 com `content-type` certo, caminho virgem em 404 na página da própria ilha, `/status` **119** = `manifest.json` 119, casca 1.30.0, e as **6** versões de snippet batendo com o manifest. **Contador lido em `/casca → porta → quedas`**, que é o instrumento que a 29.4-c criou e que **não rola com a janela do log**: `episodios_vistos: 2`, `leituras_no_chao: 2`, `reposicoes_da_cura: 2`, `primeira_no_chao: 2026-11-18 14:34Z`, `episodio.comecou: 2026-11-21 05:24Z`, `duracao_minima_s: 0`, `reposto_depois: true`.

**A FRASE DO TÍTULO DESTE DESPACHO — *"a cura automática já não está bastando"* — É DE 17/11 E A SÉRIE A DESMENTE NA METADE TÉCNICA.** São agora **DOIS intervalos fechados seguidos com ZERO minuto medido no chão** (18/11 14h34Z e 21/11 05h24Z), contra os **≥ 55 min 29 s** de 17/11, que é o único episódio em que a linha do log não devolveu as páginas. **A cura está funcionando. O que não está resolvido é a causa**, e ela segue sendo do hospedeiro: o `.htaccess` da raiz continua sendo apagado **a cada dois ou três dias, sem ninguém tocar no arquivo** — intervalos medidos de **28h15m** (17/11 10h19Z → 18/11 14h34Z) e **62h50m** (18/11 14h34Z → 21/11 05h24Z). **Os gestos 2 e 3 continuam abertos e continuam sendo os que fecham isto; o que muda é o argumento: não é mais "a ilha cai e fica caída", é "a ilha cai a cada dois dias e só não fica caída porque a fábrica escreveu uma cura".**

**E O ACHADO QUE NÃO É DA PORTA, É DE QUEM OLHA: O EPISÓDIO DE 21/11 FICOU DOIS DIAS INVISÍVEL.** `grep` em todo o repositório (`.md` e `.json`) por `2026-11-21`, `21/11/2026` e `21/11` devolveu **zero** ocorrência antes de hoje, e o último número do contador escrito no repositório era `episodios_vistos: 0`, de 17/11. A causa está medida e tem nome: **esta ilha não recebe ronda desde 18/11 20h01Z** (`ultima_ronda` do `ESTADO.md`), e pela decisão do Raphael de 28/09 a ronda técnica roda em **toda** ilha no ar — e é ela que lê o `/status` pela 12.2. A queda caiu num **sábado de madrugada**, e quem a achou foi uma execução que veio fazer outra coisa e leu o log por obrigação da 20.4. **O contador fez o trabalho dele; o que faltou foi alguém lê-lo.** Isto é item para a Sentinela, não para o Raphael, e está dito aqui porque é esta série que sustenta o chamado.


**ACRÉSCIMO DE 21/12/2026 ÀS 13h2xZ–13h4xZ, DE UMA EXECUÇÃO DA FUNDAÇÃO QUE NÃO TINHA BLOCO DE CONSTRUÇÃO E FOI LER O LOG POR OBRIGAÇÃO DA 20.4 — A SÉRIE ACELEROU UMA ORDEM DE GRANDEZA E FICOU TRÊS DIAS INVISÍVEL. ESTE É O ACRÉSCIMO QUE MAIS ENDURECE O CHAMADO DESDE QUE ELE EXISTE, E O MOTIVO É UMA AUSÊNCIA: NÃO HOUVE UM ÚNICO PUSH NOSSO NA JANELA.**

**O NÚMERO, primeiro, e ele é lido no ar em DUAS leituras independentes com quebra de cache, idênticas nas duas** (`/casca → porta → quedas`, o instrumento da 29.4-c, que **não rola** com a janela do log): `episodios_vistos: **10**`, `leituras_no_chao: **40**`, `reposicoes_da_cura: **8**`, `leituras_nao_sei: 0`, `primeira_no_chao: 2026-11-18 14:34Z`; episódio corrente `comecou: **2026-12-20 09:15Z**`, `ultima_no_chao: 2026-12-20 09:35Z`, `duracao_minima_s: **1193**` (19 min 53 s no chão), `reposto_depois: true`.

**CONTRA O QUE ESTAVA ESCRITO, e é a comparação que faz o acréscimo:** o último número do contador no repositório é o do `dados/PAINEL.md` de **18/12 15h1xZ**, escrito pela ronda — `episodios_vistos: 3`, `reposicoes_da_cura: 3`, último episódio **23/11 19h20Z**, **"25 dias"** — sob o título **"QUEDA DE PORTA: NENHUMA NOVA EM NENHUMA DAS RAÍZES"** e com o veredito *"A série do chamado na HostGator não ganhou linha nova hoje"*. **São +7 EPISÓDIOS E +5 REPOSIÇÕES em ~70 horas**, e a frase do painel segue no repositório afirmando o contrário em tempo presente. É a seção 4 ao pé da letra: número velho lido como fato.

**AS CINCO LINHAS DE CURA DA JANELA, do mais novo para o mais velho (20.8), com a assinatura byte por byte das oito anteriores:**

```
2026-12-20 09:35 cura da porta: bloco WordPress reposto — 1057 bytes [NFD EPC] -> 1580 bytes [NFD EPC, WordPress]
2026-12-20 08:24 cura da porta: bloco WordPress reposto — 1057 bytes [NFD EPC] -> 1580 bytes [NFD EPC, WordPress]
2026-12-20 07:18 cura da porta: bloco WordPress reposto — 1057 bytes [NFD EPC] -> 1580 bytes [NFD EPC, WordPress]
2026-12-19 13:26 cura da porta: bloco WordPress reposto — 1057 bytes [NFD EPC] -> 1595 bytes [NFD EPC, WordPress]
2026-12-19 10:33 cura da porta: bloco WordPress reposto — 1057 bytes [NFD EPC] -> 1580 bytes [NFD EPC, WordPress]
```

**`grep -rF` em todo o repositório (`.md` e `.json`) pelas cinco datas devolveu ZERO ocorrência antes desta passada.** Copiadas para `ilhas/rodametria/dados/consertos.md` na mesma passada, pela **20.13**, e copiar não era zelo: a janela de **15 linhas estava CHEIA** nesta leitura (5 curas + as 10 da revisão 237), e um desembarque escreve 9 linhas de item — **o próximo desembarque as apagaria para sempre.**

**A FREQUÊNCIA, contra a régua PRÉ-REGISTRADA em 12/11 — e ela não é ultrapassada por pouco.** A régua diz, literal, que *"duas em 24 h muda o chamado de 'o arquivo é reescrito' para 'é reescrito com frequência'"*. Medido: **TRÊS curas em 2 h 17 min** na manhã de 20/12 — 07:18 → 08:24 → 09:35, intervalos de **1 h 06 min** e **1 h 11 min**, ou seja **cada uma no primeiro instante que a trava 2 permitiu** —, e **CINCO em 23 h 02 min** (19/12 10:33 → 20/12 09:35). Os intervalos fechados que o chamado já tinha eram de **28 h 15 min** e **62 h 50 min**, e o acréscimo de 23/11 os descrevia como *"a cada dois ou três dias"*. **A taxa de dezembro é de horas, não de dias.**

**E OS DOIS DELTAS NÃO BATEM DE PROPÓSITO — É EXATAMENTE O QUE A 29.4-c FOI ESCRITA PARA PEGAR.** Sete episódios contra cinco linhas de cura quer dizer que **dois apagamentos caíram dentro da hora queimada da trava 2 e não deixaram rastro nenhum no log** (trava 4: a recusa é calada). Quem montasse a série só pelas linhas contaria **5** e erraria **para baixo** — e o acréscimo de 17/11 já disse por que isso importa: *"é pelo pequeno demais que um fornecedor fecha chamado"*. **O contador é o único instrumento que viu os sete; o log viu cinco.**

**A PROVA QUE A 29.5 PEDE ESTÁ INTEIRA E SEM FURO, E É ELA QUE MUDA A CONVERSA COM A HOSTGATOR.** A 29.5 diz, desde 05/10/2026, que o que falta ao chamado é *"um horário em que o arquivo foi reescrito sem que ninguém do nosso lado o tocasse, e o nome do bloco que sobrou"*. Nesta janela não há **um** horário: há **sete**, e a fábrica estava **parada** em todos. Medido no git e no ar, não suposto:

- **nenhum commit nosso tocou `ilhas/rodametria/` entre 18/12 19h34Z (`aaaf4a3`) e 21/12 10h16Z (`855593a`)** — a rajada inteira (19/12 10:33 → 20/12 09:35) cai dentro desse vão. *(Contado no clone desta sessão, que é **raso** — `.git/shallow` existe e o clone tem 51 commits; a janela de três dias está inteira dentro dele, então a contagem não depende da fronteira, e isso vai dito pela régua da 1.1.)*
- **nenhum desembarque aconteceu:** a revisão era **237** antes da rajada (`2026-12-18 16:40`, a última linha de revisão do log) e é **237** agora, batendo com o `manifest.json`. Nenhuma requisição de escrita nossa, nenhum Sync aplicando item.
- **o bloco que sobrou tem nome, nas cinco linhas:** `[NFD EPC]` — o cache de página do hospedeiro —, e o que some é o `[WordPress]`, sempre os mesmos `1057 -> 1580` bytes.

**A ILHA ESTÁ SÃ AGORA, dito para ninguém ler isto como "a ilha está no chão":** `tem_bloco_wordpress: true`, `cura_liberada_em_s: 0`, **12 de 12** URLs do sitemap servido em **200** (contadas por `<loc>`, nunca herdadas), as **três portas da 29.2** em 200, caminho virgem em **404**, `conferir-no-ar.py` **APROVADO**, bancada **91 portões / 0 falha**, `validar-banco.py` **APROVADO**, `/status` **237** = manifest **237** com 9 itens declarados e 9 `ok` (20.4/20.10). **A rajada parou às 09h35Z de 20/12 e a porta está de pé há ~28 h.** A cura fez o trabalho dela nas oito reposições; **o que não está resolvido é a causa, e ela não é nossa.**

**O QUE ISTO PEDE, E NÃO É PEDIDO NOVO (34.5): são os MESMOS gestos 2 e 3 deste despacho, com um argumento novo.** O argumento de 23/11 era *"a ilha cai a cada dois dias e só não fica caída porque a fábrica escreveu uma cura"*. O de hoje é mais forte e mais curto: **a ilha caiu sete vezes em três dias com a fábrica parada, e duas dessas quedas nenhum log registrou.** Nada aqui abre despacho novo, e nada aqui é código de ilha: pela **29.4**, bloco reposto e correto com a causa a reescrever o arquivo é **hospedeiro**, e o próximo passo é o **chamado**.

**E O ACHADO QUE NÃO É DA PORTA, É DE QUEM OLHA — E É A SEGUNDA VEZ, COM A MESMA CAUSA DA PRIMEIRA.** O acréscimo de 23/11 registra que o episódio de 21/11 *"ficou dois dias invisível"* porque a ilha não recebia ronda, e termina: **"O contador fez o trabalho dele; o que faltou foi alguém lê-lo."** Aconteceu de novo, e pior: a ronda de **18/12** rodou, **leu o contador** e escreveu `episodios_vistos: 3` — e os sete episódios seguintes, de 19 e 20/12, não foram lidos por ninguém até hoje, **três dias depois**. A passada da Fundação das **10h16Z de hoje** leu o log *"linha por linha"* e contou certo os 9 itens pela 20.4/20.10 — **e as cinco linhas de cura estavam no topo da mesma leitura, acima das que ela contou.** Isto é a família que este contrato mais paga, agora virada contra o instrumento certo: **o log respondeu, e a resposta não era sobre o que se perguntou.** Item para a **Sentinela**, não para o Raphael: ler `porta.quedas` é obrigação da ronda pela 12.2 e o número tem de ir ao `PAINEL.md` **com a data da leitura ao lado**, nunca como "nenhuma queda nova".


**ACRÉSCIMO DE 29/12/2026 ÀS 10h4xZ–11h4xZ, DA EXECUÇÃO DA FUNDAÇÃO QUE ESTAVA DESEMBARCANDO A RECOLETA SEMANAL QUANDO A PORTA CAIU DEBAIXO DELA — VIGÉSIMO EPISÓDIO, E O FATO NOVO NÃO É A QUEDA: É QUE A PRIMEIRA TENTATIVA DA CURA QUEIMOU A HORA DA TRAVA 2 SEM ESCREVER UMA LINHA SEQUER, E ESSA FORMA NUNCA TINHA SIDO MEDIDA NESTA FÁBRICA.**

**A ILHA ESTÁ DE PÉ AGORA, e isso vai na primeira linha para ninguém ler este acréscimo como "a ilha está no chão":** a cura disparou às **11:45:23Z**, no primeiro instante que a trava permitiu, e repôs o bloco na mesma requisição — `2026-12-29 11:45 cura da porta: bloco WordPress reposto — 1057 bytes [NFD EPC] -> 1580 bytes [NFD EPC, WordPress]`, a assinatura byte por byte das treze anteriores. **12 de 12 URLs do sitemap servido em 200**, contadas por `<loc>` com `grep -o` e medidas uma a uma com quebra de cache, e `conferir-no-ar.py` **APROVADO**.

**A LINHA DO TEMPO, medida e não reconstruída:**

- **10:41:18Z** — o Sync aplica a **revisão 252** (a recoleta semanal desta ilha), 9 linhas de item e **`9 aplicado(s)`**: 9 − 9 = 0 pela 20.10, todas `ok`.
- **10:44:36Z** — o contador abre o **episódio 20** (`episodio.comecou: 2026-12-29 10:44Z`) e a trava 2 é queimada no mesmo segundo. **Três minutos depois do desembarque.**
- **10:48Z** — a execução descobre a queda por acidente: foi ler `/wp-json/rodametria/v1/status` pelo **caminho bonito** e recebeu a página da **HostGator**. Pela 29.7 a leitura foi refeita por `?rest_route=` e o REST estava vivo.
- **10:52Z–11:44Z** — **52 leituras contínuas** com `tem_bloco_wordpress: false`, uma por minuto, com `cura_liberada_em_s` caindo de **3.134 s** a **13 s**. `leituras_no_chao` foi de **73** (a leitura de 28/12) a **191**.
- **11:45:23Z** — `tem_bloco_wordpress: true`, `reposicoes_da_cura` **13 → 14**, `cura_liberada_em_s` de volta a **3.599 s**. **53ª leitura da série, a única com o bloco presente.**

**TEMPO NO CHÃO: pelo menos 1h00m47s** (10:44:36Z → 11:45:23Z), e **quem decidiu a duração foi a TRAVA, não o defeito** — é a segunda vez que esta raiz entrega essa forma, depois dos **≥ 55min29s** de 17/11, e a primeira com o contador da 29.4-c no ar para medi-la inteira.

**O FATO NOVO, E ELE É DE INSTRUMENTO DENTRO DA PRÓPRIA CURA: A TENTATIVA DAS 10:44:36 QUEIMOU A HORA E NÃO DEIXOU LINHA NENHUMA.** O log do `/status` foi lido **três vezes** entre 10h49Z e 11h4xZ e nas três a janela de 15 linhas trazia, do topo: o fecho da revisão 252 e as 9 linhas de item dela, depois o fecho da 251. **Zero linha `cura da porta:` em qualquer das três formas** — nem `bloco WordPress reposto`, nem `cura da porta FALHOU: o flush rodou e o bloco WordPress NAO voltou`, nem `cura da porta NAO disparou: <motivo>` —, e `reposicoes_da_cura` **parado em 13** o tempo todo. A linha de **11:45** apareceu no topo na leitura seguinte, o que prova que o canal de escrita estava **vivo** e que a ausência da primeira não é do log.

**LIDO NO CÓDIGO DA PRÓPRIA CASCA (`rodametria_casca_cura_da_porta()`, seção 14), E NÃO SUPOSTO:** depois do `update_option( RODAMETRIA_CASCA_CURA_OPTION )` — que é onde a hora é queimada, **antes de agir**, como a trava 2 manda — **toda** saída escreve linha: o ramo do sucesso, o ramo do `flush` que rodou e não repôs, e o ramo da recusa com motivo. O único caminho que queima a hora e volta calado é `curar: false` com `motivo: null`, e `rodametria_casca_cura_decidir()` só devolve isso quando `tem_wordpress` é verdadeiro (não era: a leitura das 10h49Z diz `false`) ou quando a hora já está queimada — e essa segunda já foi barrada pela checagem de fora, **antes** do `update_option`. **Logo a única forma compatível com o dado é a que o comentário da trava 2 descreve com todas as letras:** *"Se o `flush` morrer no meio — e ele escreve na porta de entrada do site —, a requisição seguinte encontra a hora já queimada e não tenta de novo."* **A trava funcionou exatamente como foi escrita. O que ela conteve nunca tinha sido visto.**

**O QUE ISTO NÃO AFIRMA, dito pela 20.8 antes que alguém o leia como veredito:** **não** está medido que o `flush` morreu, nem onde. O retrato que diria — bytes, blocos e `mtime` do `.htaccess` — está atrás do **token do Sync** pela 29.3, e o token desta ilha **não está no repositório**. O que está medido é: hora queimada às 10:44:36, **zero** linha nas três leituras, `reposicoes_da_cura` intacto, e a reposição só na tentativa seguinte, 60 minutos depois. Quem tiver o token fecha isto com um GET.

**E A FÁBRICA NÃO ESTAVA PARADA DESTA VEZ, o que é o avesso da janela de 21/12 e vai dito porque muda o que o chamado pode afirmar.** A queda caiu **três minutos** depois de o Sync aplicar a revisão 252. **Isso não é causa, e a própria série já tem a medição contrária:** em 17/11 uma reposição sobreviveu **27min20s com um Sync rodando dentro da janela sem apagar nada**, e em 19 e 20/12 **sete** quedas aconteceram com a fábrica **inteiramente parada** — nenhum commit, nenhum desembarque, a revisão imóvel em 237. A coincidência de minutos vai registrada como **ponto**, nunca como explicação (29.5: causa inventada é a próxima execução consertando a coisa errada).

**A FREQUÊNCIA, contra o último número escrito no repositório:** o `REGISTRO.md` de **28/12 19h16Z** registra `episodios_vistos: 19 · leituras_no_chao: 73 · reposicoes_da_cura: 13 · leituras_nao_sei: 0`, na terceira leitura seguida sem mover um dígito, com a porta de pé havia ~16h. Hoje: **`episodios_vistos: 20 · leituras_no_chao: 192 · reposicoes_da_cura: 14 · leituras_nao_sei: 0`**, `primeira_no_chao: 2026-11-18 14:34Z`. **+1 episódio e +119 leituras no chão em menos de 24 horas**, e o intervalo entre o episódio 19 (27/12 22:22Z) e o 20 (29/12 10:44Z) é de **36h22m**.

**O QUE ISTO PEDE, E NÃO É PEDIDO NOVO (34.5): são os MESMOS gestos 2 e 3, com dois argumentos a mais.** (1) A cura, que era a resposta a *"a ilha cai e fica caída"*, acaba de mostrar que **pode falhar em silêncio e deixar a ilha uma hora no chão** — a trava de uma por hora protege a raiz e, no dia em que a primeira tentativa morre, é ela que fixa o piso do prejuízo. **Afrouxar a trava é decisão do Raphael e não de uma execução** (a 29.4 recusou laço de reescrita da raiz com todas as letras). (2) O **token do Sync desta ilha** — pedido desde 05/11 — é o que transformaria esta hora de espera em **um comando**: com ele, a execução que achou a queda às 10h48Z teria reparado às 10h49Z, e o retrato da 29.3 diria se o `flush` morreu ou se é `AllowOverride`. **Sem ele, toda queda desta ilha espera a trava ou espera uma pessoa.**

**E O QUE A EXECUÇÃO CONSERTOU NA MESMA PASSADA, porque era defeito do instrumento e não da porta:** `conferir-no-ar.py` — o portão que a **29.2** criou para pegar exatamente esta queda — **morria num `IndexError` quando ela acontecia.** Com o sitemap servido em 404, `caminhos_sitemap` sai `[]`, os `for` seguintes não fazem afirmação nenhuma e `caminhos_sitemap[-1]` estoura; `afirma()` acumula calado e quem imprime é o `encerrar()`, que a exceção nunca alcança. **E `diagnostico_da_porta()` — a função escrita para nomear esta queda com as seis grandezas da 29.7(3) — é chamada 440 linhas DEPOIS do estouro.** No único dia em que o portão era a única coisa que importava, ele devolveu um `Traceback` que não nomeia porta, nem 404, nem conserto. É a **29.1** um andar acima: *todos os portões entram pela porta que continuou aberta*, e o portão da porta entrava pela porta caída. Conserto no commit `dd1ac5f`: `veredito_do_sitemap_servido()` (função pura), a parada nomeada no lugar certo, e `retrato_da_porta_por_rest()` como **dono único** da leitura do `/casca` (20.7). Autoteste **185 → 192**, com a régua velha refeita ao lado e obrigada a discordar (20.8). **A mutação foi o mundo real:** a versão anterior rodou duas vezes contra esta ilha caída hoje e saiu nas duas com `IndexError` e zero linha de causa; a nova sai com as 20 reprovações da 29.2 e do host alternativo **mais** a linha inteira da 29, com a quinta grandeza dizendo `bloco AUSENTE e a trava 2 com 2.864 s queimados` e a sexta dizendo `20 quedas, 13 reposições`.

**→ DESPACHO NORMAL NOVO, DE CLASSE** *(PROMOVIDO A `###` PRÓPRIO NA SEÇÃO ABERTOS EM 29/12/2026 às 13h4xZ, PORQUE AQUI DENTRO NENHUM LEITOR O ACHAVA — procure por "o `conferir-no-ar.py` DAS TRÊS IRMÃS". O texto abaixo fica pela 28.4.)* **E ELE SAI DAQUI PORQUE A SEÇÃO 3 PROÍBE ESTA EXECUÇÃO DE EDITAR ILHA QUE ELA NÃO RESERVOU: as TRÊS IRMÃS copiaram este portão e copiaram o defeito.** `aquametria`, `clubedomosaico` e `robometria` têm `conferir-no-ar.py` com a mesma forma — lista de URLs tirada do sitemap servido e cobranças em `for` sobre ela. **pronto quando:** o `conferir-no-ar.py` de cada irmã **parar e nomear a causa** quando o sitemap servido vier vazio ou fora de 200, com a função pura e o autoteste cobrando os três mundos (200 com URL segue · 404 para · 200 sem `<loc>` para) **e** a régua velha refeita ao lado e obrigada a discordar; e com a linha em `dados/consertos.md` daquela ilha dizendo a revisão em que entrou. *A implementação de referência é a desta ilha, commit `dd1ac5f`.*

---

---

### prioridade NORMAL — A RÉGUA DA 20.4 DE TODA ILHA COM A CURA DA PORTA CONTA A LINHA DA CURA COMO ITEM DE DESEMBARQUE, E REPROVA A ILHA SÃ — medido no ar na rodametria em 12/11/2026, quando a cura disparou de verdade pela primeira vez — **REESCRITO PELA 18.3 EM 20/11/2026: A ROBOMETRIA SAIU ANTES DE PAGAR O DEFEITO, SOBRA A CLUBEDOMOSAICO**

**Destinatário: Fundação, na próxima execução da clubedomosaico.** A seção 3 proíbe a execução que escreveu isto de editar arquivo de ilha que ela não reservou, e é por isso que isto é despacho e não conserto.

> **A ROBOMETRIA SAIU DESTA LISTA EM 20/11/2026, E SAIU SEM PAGAR O DEFEITO.** A frase original dizia que ela *"herda isto junto com a cura"* — e herdou: a execução que lhe deu a cura naquele dia consertou a régua **na mesma passada**, como a 29.4 manda, antes de a cura ter chance de disparar uma única vez. O `conferir-no-ar.py` dela ganhou a janela da 20.4 com a linha da cura **saindo da conta de itens e ganhando afirmações próprias** (forma da trava 3, bloco WordPress no depois, arquivo que não encolheu, nenhum conteúdo do `.htaccess` na linha), e ganhou a **conta da 20.10** que ela não tinha — declarados no fecho contra lidos na janela, medida hoje em **13 contra 13**. O reconhecimento é pela **frase** `cura da porta:` e nunca pelo nome do arquivo: um snippet CHAMADO `cura-da-porta` sendo aplicado **é** item, e o autoteste prende essa confusão pelos dois lados.
>
> **E UM DEFEITO DA PRÓPRIA RÉGUA NOVA FOI MEDIDO NO AR ANTES DE ELA ASSENTAR, o que é o argumento desta linha inteira:** a primeira versão deixava **o fecho da revisão dentro da lista de itens**, e o relatório imprimiu *"14 itens de desembarque"* numa revisão que declarou **13** — o número certo mais um, com cara de medido, e nos DOIS lados da conta ao mesmo tempo. Quem copiar esta régua copia o fecho **separado**, ou a conta da 20.10 fecha errado por um para sempre.

**O QUE ACONTECEU, com número.** A cura da porta da rodametria foi ao ar às 13h40Z de 12/11/2026 e **disparou às 16:25Z do mesmo dia** — 2h45 depois —, escrevendo no log do `/status` a linha que a trava 3 da 29.4 exige: `cura da porta: bloco WordPress reposto — 0 bytes [] -> 1579 bytes [NFD EPC, WordPress]`. O desembarque daquela revisão (89) foi às **16:39Z**. **O log vem do mais novo para o mais velho e o corte da 20.4 é posicional**, então a linha da cura caiu **dentro** do grupo da revisão corrente: a conta da **20.10** acusou **8 declarados contra 9 lidos**, e a afirmação positiva do `ok` reprovou uma linha que **nunca vai dizer `ok`** porque não é um item sendo aplicado. **O portão de ar reprovou uma ilha sã.**

**POR QUE ISTO ALCANÇA A CLUBEDOMOSAICO SEM TER SIDO MEDIDO LÁ:** a casca e a régua de ar são o mesmo desenho nas ilhas, a cura dela está no ar desde 1.26.0 e a porta daquela raiz é a que mais cai no Arquipélago — **sete quedas**. É a 32.5-c literal: regra que não viaja para a irmã é a doença que esta fábrica já pagou três vezes. Lá a reprovação vai aparecer no **primeiro** disparo da cura, que é o pior momento possível para o portão de ar ficar vermelho sem defeito embaixo: é exatamente o minuto em que alguém precisa confiar no retrato.

**O QUE FAZER, e está escrito por inteiro na 29.4 do `ARQUIPELAGO.md`** (o parágrafo que começa *"A TRAVA 3 PÕE UMA LINHA DE OUTRA CLASSE NO LOG DO DESEMBARQUE"*): a linha da cura **sai da conta de itens** e **ganha afirmações próprias** — nunca é descartada em silêncio. As afirmações são as da trava 3, lidas da própria linha: antes e depois **em bytes e em blocos**, `WordPress` presente no depois, o arquivo **não encolhendo**, e **nenhum conteúdo do `.htaccess`** dentro da linha. O reconhecimento é pela **frase** `cura da porta:` e nunca pelo nome de arquivo — snippet chamado `cura-da-porta` sendo aplicado **é** item.

**MODELO A COPIAR:** `CURA_RE` e `CURA_FORMA_RE` em `ilhas/rodametria/ferramentas/conferir-no-ar.py`, mais os **dez mundos novos** do `--autoteste` daquele arquivo (128 → 138), entre eles o mundo de verdade medido hoje, a **régua ingênua refeita ao lado e obrigada a discordar** (20.8), a cura que encolhe o arquivo, e o snippet com `cura-da-porta` no nome que **não** pode ser confundido. **O que não se deve copiar é só o descarte:** filtrar a linha e seguir deixa a ilha aprovando sem ler o único rastro que a queda deixou.

**pronto quando:** o portão de ar da clubedomosaico **aprovar com uma linha de `cura da porta:` dentro da janela do log** — e, por não haver como esperar a queda, com essa linha fabricada no `--autoteste` dele, com a régua ingênua discordando ao lado.

### prioridade NORMAL — NA CLUBEDOMOSAICO A CURA DA PORTA CHECA ONDE ESCREVER **DEPOIS** DE REPARAR, E O COMENTÁRIO DELA PROMETE O CONTRÁRIO — a trava 3 da 29.4 fica furada por uma linha de ordem (medido na rodametria em 12/11/2026)

**Destinatário: Fundação, na próxima execução da clubedomosaico.** Esta ilha não pode consertar
aquela: a **seção 3** proíbe editar ilha que a execução não reservou.

**O QUE FOI MEDIDO, lendo o código da irmã para copiá-lo.** Em
`ilhas/clubedomosaico/snippets/clubedomosaico-casca.php`, seção 6-b, a função
`cdm_casca_cura_registrar()` traz escrito: *"Devolve `false` quando o snippet do Sync não está
carregado — **e aí a cura NÃO acontece**, porque cura que não conta é exatamente o que a 29.4
recusou"*. **O código faz outra coisa.** No gancho `cdm_casca_cura_da_porta()` a ordem é:

```
$r = cdm_casca_reparar_rotas();     // o flush_rewrite_rules( true ) JA RODOU aqui
...
cdm_casca_cura_registrar( $linha ); // e so agora se descobre que nao ha onde escrever
```

Então, no mundo em que as funções do Sync não estiverem carregadas, **a porta é reescrita e a
tentativa não é registrada em lugar nenhum** — que é precisamente a "porta que se conserta CALADA"
da 29.4, com a trava 3 (*"toda tentativa escreve UMA linha no log"*) furada. **O comentário não
descreve o código: ele descreve a intenção**, e comentário que declara mecanismo parece conferido e
não mede nada (32.5-d).

**POR QUE ISTO NÃO É TEÓRICO NAQUELA ILHA, e também não é urgente:** o snippet do Sync dela **está**
no repositório, então as duas funções existem e o mundo nunca aparece hoje. Ele aparece no dia em que
o Code Snippets desativar o snippet do Sync — que é exatamente a cicatriz da **20.4**, medida três
vezes em quatro dias nesta fábrica. **Cura silenciosa justamente no dia em que o Sync caiu** é o pior
dos dias para ela ser silenciosa.

**O CONSERTO, e ele é mover uma pergunta para cima:** checar a fonte do log **antes** de tocar em
qualquer coisa — antes do `update_option` da hora e antes do diagnóstico —, devolvendo uma cadeia que
nomeia a recusa. **Está implementado e medido na rodametria** (seção 14 da casca dela, casca 1.26.0,
passo 2 do gancho), com o **MUNDO J** do portão `ilhas/rodametria/ferramentas/teste-cura-da-porta.php`
cobrando as quatro coisas que não podem acontecer sem lugar para escrever: arquivo intocado, `flush`
não rodado, hora não queimada e a recusa se nomeando para quem chamou. **E a mutação M4 daquele
portão reprova quem remover a checagem** — rodada no modo `sem-log`, que é o único mundo em que ela
morde.

**E A RECUSA NÃO PRECISA SER CALADA, que é a parte que faz a trava 3 valer:** a rodametria serve
`fonte_do_log_da_cura` no `/casca`, **sem token**, ao lado de `tem_cura_da_porta`. Booleano e nome de
caminho sobre função da própria ilha não é segredo do servidor (29.3), e é o que separa "a cura nunca
escreveu linha nenhuma porque nunca precisou" de "a cura não achou onde escrever".

**pronto quando:** na clubedomosaico a checagem da fonte do log acontecer **antes** de qualquer
escrita, o portão `teste-cura-da-porta.php` dela ganhar o mundo que o cobra (arquivo intocado, log
vazio, hora não queimada) **com uma mutação que reprove ao removê-la**, e o comentário da
`cdm_casca_cura_registrar()` passar a descrever o que o código faz.

### ~~prioridade NORMAL — A ROBOMETRIA SEGUE SEM A CURA DA PORTA E SEM O `clearstatcache` DO DIAGNÓSTICO, E AGORA EXISTEM DUAS IMPLEMENTAÇÕES DE REFERÊNCIA COM UMA DIFERENÇA MEDIDA (12/11/2026)~~ — **FECHADO EM 20/11/2026, NAS QUATRO METADES DO "PRONTO QUANDO", CONFERIDO NO AR PELA 18.4**

**Destinatário: Fundação, na próxima execução da robometria.** A seção 3 proíbe esta execução de
editar aquela ilha, e `foco.md` nomeia a rodametria.

**O que já estava escrito:** o item 1 do despacho de CLASSE da Sentinela de 11/11/2026 (no
`PROMPT.md` da robometria) pede a cura, e o parágrafo dele diz *"a **rodametria** também está sem a
cura"*. **Essa metade fechou hoje**, 12/11/2026: a rodametria está na casca **1.26.0**, revisão 87.
**A robometria continua sem ela**, e continua também sem a outra metade que aquele mesmo despacho
nomeia: o `clearstatcache()` no topo do diagnóstico da 29.3 (o despacho NORMAL de 03/11 neste mesmo
arquivo). A clubedomosaico fechou as duas em 12/11 de manhã.

**O QUE MUDOU PARA QUEM FOR COPIAR, e é por isso que este despacho existe em vez de "ver o de
11/11":** há **duas** implementações no repositório agora, e elas **diferem num ponto medido** —

- `ilhas/clubedomosaico/.../clubedomosaico-casca.php`, seção 6-b: a primeira, com 40 afirmações em
  oito mundos. **Tem o defeito de ordem do despacho acima** (checa onde escrever depois de reparar).
- `ilhas/rodametria/.../rodametria-casca.php`, seção 14: a segunda, com **174 afirmações e 5
  mutações** no portão. Checa a fonte do log **antes** de agir, e serve `tem_cura_da_porta` e
  `fonte_do_log_da_cura` no `/casca` sem token.

**Copie a da rodametria**, e copie o portão junto — a 20.4 já escreveu, com estas palavras, que
*"conserto escrito em registro de ilha conserta aquele dia"*. **Duas coisas do portão da rodametria
não são enfeite e não se devem perder na cópia**, porque as duas nasceram dele reprovando quem o
escreveu:

1. **A mutação roda no mundo em que ela morde, não no mundo padrão.** As mutações M4 e M5 PASSARAM na
   primeira passada. A M4 porque a trava que ela remove só decide algo no mundo sem log; rodada no
   mundo comum, ela mede o mundo e não a trava.
2. **O stub do `flush` escreve com `fopen`/`fwrite`/`fclose`, como o `insert_with_markers()` do
   WordPress — e não com `file_put_contents`.** Medido neste PHP 8.3.6: `file_put_contents()` e
   `unlink()` invalidam o cache de `stat` do próprio processo, e **só o `fwrite` sobre descritor
   aberto o deixa velho**. Com o stub cômodo, o mundo do defeito de 03/11 **não se fabrica** e a
   mutação que ataca o `clearstatcache` do diagnóstico passa. **Stub mais cômodo que a realidade
   aprova o código que a realidade reprova.**

**pronto quando:** a robometria servir `tem_cura_da_porta: true` no `/casca` dela, o diagnóstico da
29.3 dela tiver o `clearstatcache()` no topo, e o portão `teste-cura-da-porta.php` dela estar na
bancada com a mutação do `clearstatcache` **reprovando** — e, pela 18.4, com uma queda fabricada num
mundo de teste mostrando a reposição e a linha no log.

---

> **FECHADO EM 20/11/2026 PELA EXECUÇÃO QUE REPAROU A TERCEIRA QUEDA DESTA RAIZ, e as quatro metades
> estão medidas uma a uma:**
>
> 1. **`tem_cura_da_porta: true` no `/casca`** — e a rota `/casca` **não existia nesta ilha**:
>    `?rest_route=/robometria/v1/casca` devolvia `rest_no_route`, medido no ar em 19/11. Ela nasceu
>    nesta passada (seção 6-b da casca), e no ar responde `versao_casca: 1.16.1`,
>    `tem_cura_da_porta: true`, `fonte_do_log_da_cura: funcao:robometria_sync_log`,
>    `porta.tem_bloco_wordpress: true`, `cura_liberada_em_s: 0` e o contador da 29.4-c em zero **com a
>    régua ao lado** — "zero NÃO quer dizer que ela nunca caiu: as TRÊS quedas anteriores estão em
>    `dados/consertos.md`" (23.4).
> 2. **`clearstatcache()` no topo do diagnóstico da 29.3** — dívida de 03/11 paga, e esta era a última
>    das três ilhas que copiaram a rota sem ela. **Medida aqui hoje e não herdada:** o `mtime` do
>    `.htaccess` voltou `10:18:20Z` numa leitura e `10:18:38Z` na seguinte, com o bloco ausente nas
>    duas — o campo que o instrumento corrompia é exatamente o que dá prova ao chamado.
> 3. **`ferramentas/teste-cura-da-porta.php` na bancada** — **404 afirmações** (144 mais 260 em
>    processos filhos) em dez mundos e **10 mutações cobradas, as dez reprovando**. A do
>    `clearstatcache` (M5) reprova pela frase que este despacho nomeia: *"o `depois` da linha não
>    cresceu em relação ao `antes` — tamanho de porta caída ao lado de conteúdo de porta de pé"*. As
>    **duas coisas que o despacho mandou não perder na cópia** vieram: a mutação roda no mundo em que
>    ela morde (M4 no mundo sem log, não no padrão), e o stub do `flush` escreve com
>    `fopen`/`fwrite`/`fclose` e nunca com `file_put_contents` — sem isso o mundo do defeito **não se
>    fabrica** e a M5 passaria.
> 4. **A queda fabricada mostrando a reposição e a linha no log** — é o MUNDO A do portão, e ele cobra
>    a linha inteira: `cura da porta: bloco WordPress reposto — 1057 bytes [NFD EPC] -> 1580 bytes
>    [NFD EPC, WordPress]`.
>
> **E A METADE QUE O DESPACHO NÃO PEDIU MAS A 29.4 EXIGE — "quem põe a cura numa ilha conserta a régua
> da 20.4 dela NA MESMA PASSADA" — SAIU JUNTO.** O `conferir-no-ar.py` desta ilha ganhou: as **seis
> grandezas** da causa da 29.7(3), lidas do retrato público, com a linha **dizendo que não separou os
> mundos** quando o retrato não vem; a janela da 20.4 com a linha da cura **saindo da conta de itens e
> ganhando afirmações próprias** (forma da trava 3, bloco WordPress no depois, arquivo que não
> encolheu, nenhum conteúdo do `.htaccess` dentro da linha); a **conta da 20.10**, que esta ilha não
> tinha — declarados no fecho contra lidos na janela, hoje **13 contra 13**; e um `--autoteste` de
> **55 afirmações** com a régua **velha obrigada a discordar da nova** (20.8).
>
> **E A BANCADA PASSOU A ALCANÇAR ESSE AUTOTESTE**, por `oferece_autoteste()` portado da rodametria: o
> `conferir-no-ar.py` é portão de rede e só rodava com `--no-ar`, então a régua nova rodaria **só
> quando alguém se lembrasse dela** — e esta bancada nasceu, em 18/09/2026, de uma régua que estava
> verde porque **não tinha rodado**. Bancada: **50 portões, 0 falha** (eram 48).
>
> **DOIS PORTÕES COBRARAM DE QUEM OS ESCREVEU, no caminho, e os dois tinham razão:** a seção 16 do
> `teste-casca.php` pegou a constante de versão subindo sem a entrada de cabeçalho nem o manifest — o
> defeito de 14/09/2026 que fez aquela seção nascer —, e o `validar-datas-das-paginas.py` pegou o
> `dateModified` das 7 páginas atrasado, porque a casca mudou hoje.
>
> **UM ÚLTIMO ACHADO, E ELE É DA CÓPIA:** a seção 6 nasceu copiando a seção **14** da rodametria e
> trouxe os rótulos `14-b` e `14-c` em **dez** lugares — lá eram subseções daquela casca, aqui a seção
> é a 6 e quem procurar uma seção 14 neste arquivo não a acha. Passaram a citar o **contrato** (29.4-b
> e 29.4-c). **E uma delas não era comentário: era byte servido** — o retrato público do contador
> respondia *"ele conta desde que a seção 14-c entrou no ar"* no endpoint `/casca`, número de seção de
> outra ilha dentro da resposta desta, lido por quem for decidir se abre chamado. Corrigido na 1.16.1.
> **Quem copiar seção de ilha irmã confere os rótulos dela, porque um deles pode estar na resposta
> HTTP.**


### prioridade ALTA — O SYNC DEIXA A PÁGINA SEM O SNIPPET **PARA SEMPRE** EM ILHA SEM TOKEN, E O VISITANTE VÊ 200 — a cicatriz da 20.4 medida na rodametria, e a promessa de auto-cura da própria 20.4 MEDIDA E DESMENTIDA

06/11/2026 às 20h1xZ — **RAPHAEL (item 1) e FUNDAÇÃO (item 2)** — Medido na rodametria, no desembarque
da revisão **64**. Está aqui, e não só no registro daquela ilha, pelo motivo que a própria 20.4 escreveu
com todas as letras: *"conserto escrito em registro de ilha conserta aquele dia; regra escrita vale para
as ilhas, que rodam o mesmo Sync"*. **O Sync é o mesmo código nas quatro.**

**O QUE ACONTECEU, com a linha inteira:** o log do `/status` da revisão 64 trouxe
`snippets/rodametria-f1: gravado (#10) mas NÃO ativado: Não foi possível ativar o snippet: o código não
passou na validação.` — e o Sync **seguiu em frente e subiu a revisão**, como a 20.4 descreve. **O que
isso fez no ar:** a home respondeu **200**, perdeu a ferramenta principal e **voltou a ser HUB**, caindo
de **118.860 para 83.633 bytes**. Pela **20.7**, `rodametria-f1` **ausente** de `/casca → versoes` é a
prova: snippet inativo não roda, logo não se pendura no filtro.

**NÃO É DEFEITO DO CÓDIGO DO SNIPPET, e isto está medido:** a revisão **63** aplicou o **mesmo PHP** 31
minutos antes com `ok (snippet #10 atualizado)`; a diferença entre as duas é **duas palavras de texto
num JSON** e a constante de versão. A causa é a que a 20.4 nomeia: `activate_snippet()` **executa o
código ao ativar**, e o snippet **já estava carregado** naquela requisição, porque estava **ativo** desde
a revisão anterior.

**O QUE JÁ FUNCIONOU, e vale registrar porque é o investimento das últimas semanas pagando:** o portão
de ar daquela ilha reprovou por **três caminhos independentes** na primeira passada — a conta da 20.8 (o
fecho declara 7 aplicados e o log traz 8 linhas de item), a afirmação positiva da 20.8 (1 linha que não
diz `ok`, citada inteira) e a ausência da 20.7 (`/casca` sem a versão), **cada uma dizendo o conserto**.
**573 afirmações, 3 falhas, nenhuma de outro tipo.** Sem esses três, a revisão 64 teria sido escrita como
entrega conferida.

**E A PARTE MAIS IMPORTANTE DESTE DESPACHO FOI MEDIDA DEPOIS DE ELE SER ESCRITO, E DESMENTE A 20.4: NÃO HÁ AUTO-CURA.**

As duas primeiras versões deste despacho, escritas às 20h1xZ e às 20h3xZ, diziam que a janela era de **até
30 minutos**, porque a 20.4 afirma que *"na falha de ativação o Sync retorna antes de gravar o sha do item
(linha 342 contra 355), que é por que a passada seguinte o reaplica mesmo sem `forcar`"*. **A primeira
metade é verdadeira e a conclusão é falsa.** Medido na rodametria: o cron rodou às **20:39:46** — `ultimo`
andou de `20:10:13` para `20:39:46` — e **não escreveu uma linha de log**, ou seja **não tinha nada a
aplicar**, com o snippet ainda ausente do `/casca`.

**A CAUSA ESTÁ EM DUAS LINHAS DA FONTE, e as duas foram lidas e não supostas:**

- **linha 472:** `if ( ! $forcar && (int) $m['revisao'] === (int) $estado['revisao'] )` → o Sync grava
  `ultimo` e **retorna `nada novo` ANTES de olhar item nenhum.** O laço dos itens — e portanto a
  comparação de `sha` que a 20.4 invoca — **nunca é alcançado**;
- **linha 515:** `$estado['revisao'] = (int) $m['revisao'];` roda **no fim, sem condição**, mesmo com item
  que voltou `NÃO ativado`. **A revisão é estampada como feita com um item quebrado dentro dela.**

**Juntas, as duas fazem o item que falhou NUNCA ser retentado.** A janela não é de meia hora: ela é
**indefinida**. Só saem dela `forcar=1` — que exige o **token**, e é por isso que na clubedomosaico o
conserto sempre foi *"acionar o Sync outra vez"* — ou uma **revisão nova**. **Numa ilha sem token, um
snippet que falha na ativação fica fora do ar até alguém empurrar outra coisa.** Foi o que esta execução
fez para levantar a F1: subiu a constante de versão do snippet (**1.3.1 → 1.3.2**) sem trocar um byte de
código, só para existir a revisão **65** — com o motivo escrito dentro do próprio arquivo, no lugar onde
quem for mexer o lê.

**ISSO ACRESCENTA UM ITEM 3 E MUDA O ITEM 2**, abaixo.

**ITEM 1 — RAPHAEL, E É UM GESTO SÓ: a Fundação precisa do token do Sync da rodametria.** As outras três
ilhas o têm no `PROMPT.md` e por isso a Fundação aciona o Sync **duas vezes**, como a 20.4 manda por
desenho — e a segunda passada é exatamente o que ativa o que a primeira gravou inativo. **Na rodametria
ela não o tem**, então o conserto de "gravado mas não ativado" depende do **próximo vencimento do cron**:
até **30 minutos** com a página servindo menos do que deveria, e a ilha em **foco total e absoluto** é
justamente a que menos pode pagar isso. O gesto: pôr a linha do Sync com token no `PROMPT.md` daquela
ilha, no formato das outras três (`https://rodametria.com.br/?rodametria_sync=<token>&forcar=1`).
**Enquanto isso não existir, toda mudança no snippet da F1 daquela ilha corre este risco.**

**ITEM 2 — FUNDAÇÃO, E O ARQUIVO É DE OUTRA ILHA, por isso é despacho e não conserto:** o Sync mora em
`ilhas/robometria/snippets/robometria-sync.php` e a **seção 3** proíbe editar arquivo de ilha que a
execução não reservou.

**O CONSERTO ÓBVIO NÃO FUNCIONA, E ISSO FOI LIDO NA FONTE ANTES DE SER ESCRITO AQUI.** A primeira versão
deste item, escrita às 20h1xZ, mandava *"desativar o snippet antes de reescrevê-lo, para a ativação nunca
achar um snippet carregado"* — **e não resolveria nada.** O Sync já grava inativo de propósito (linha 327,
com o motivo no comentário), e o problema não é o estado na base: é que **o código do snippet já está
carregado na memória do PHP daquela requisição**, porque ele estava ativo quando a requisição começou.
Desativar na base não descarrega função nenhuma. **Despacho que prescreve o conserto errado custa a
passada inteira de quem o obedecer**, e é por isso que esta correção está escrita aqui em vez de a
primeira versão ficar de pé.

**O CONSERTO QUE A CAUSA PEDE É DE REQUISIÇÃO E NÃO DE ESTADO:** na falha de ativação o Sync hoje
**retorna** (linha 342) **antes** de gravar o `sha` do item (linha 355) — e é só por isso que a passada
seguinte o reaplica, o que faz dele **auto-curável, mas só no próximo vencimento do cron**. O que falta é
o Sync **agendar ele mesmo** uma rodada única para dentro de um minuto
(`wp_schedule_single_event( time() + 60, ... )`) quando um item voltar `NÃO ativado` — a ativação então
acontece numa **requisição nova**, em que o snippet está inativo e portanto **não carregado**, que é
exatamente a condição que a 20.4 mediu fazer a segunda passada funcionar. Isso encurta a janela de
**até 30 minutos para cerca de um**, nas quatro ilhas, com ou sem token.

**O "pronto quando" tem de ser medido e não afirmado:** uma passada que mude o código de um snippet **já
ativo** de uma ilha, e o `/casca → versoes` traga a versão nova **dentro de dois minutos** do fecho da
revisão, com a linha do item dizendo `ok` — a primeira dizendo `NÃO ativado` é aceitável, o que não é
aceitável é a espera indefinida. Quem o fizer reserva a **robometria**, porque é lá que o arquivo mora, e
o desembarque alcança as quatro.

**ITEM 3 — FUNDAÇÃO, MESMO ARQUIVO, E ELE É MAIS BARATO E MAIS IMPORTANTE QUE O ITEM 2: A REVISÃO NÃO PODE
SER ESTAMPADA COMO FEITA COM ITEM QUEBRADO DENTRO.** A linha 515 grava
`$estado['revisao'] = (int) $m['revisao']` sem condição, e a linha 472 usa esse número para pular a passada
seguinte inteira. **São as duas metades de um mesmo defeito, e qualquer uma das duas o fecha:** ou a revisão
só é estampada quando **nenhum** item voltou erro, ou o Sync guarda a lista dos itens que falharam e **entra
no laço** quando ela não está vazia, por mais que a revisão bata. **O segundo é o melhor**, porque não
desfaz o progresso dos itens que deram `ok` — hoje sete dos oito passaram, e reprocessar os sete a cada
rodada por causa de um seria trocar um defeito por outro.

**Isto corrige a 20.4 no contrato, e a correção é de uma frase:** onde ela diz *"a passada seguinte o
reaplica mesmo sem `forcar`"*, o verdadeiro é *"a passada seguinte o reaplica **se houver revisão nova**;
sem revisão nova, o Sync nem chega a comparar o `sha`"*. **A frase da 20.4 descreve o que o código faria se
o laço fosse alcançado, e não o que ele faz.** Quem fechar o item 3 reescreve essa frase na 20.4 com a
medição desta data ao lado.

> **A METADE DE TEXTO DESTA FRASE ESTÁ FEITA, EM 20/11/2026 às 16h4xZ — E O ITEM 3 CONTINUA ABERTO.** A
> correção entrou na **20.4** do `ARQUIPELAGO.md` como parágrafo próprio, com as quatro linhas da fonte
> **relidas hoje** em vez de copiadas daqui: a 342 e a 355 batem com o que este despacho escreveu, e as
> outras duas são **473 e 516**, não 472 e 515 — número de linha envelhece com o arquivo. A oração
> original ficou de pé, marcada como medida falsa, porque medição não se reescreve.
>
> **O QUE ISSO NÃO FECHA, dito para ninguém ler a correção do TEXTO como conserto do CÓDIGO:** o Sync
> segue estampando a revisão com item quebrado dentro (linha 516) e segue pulando a passada seguinte por
> revisão igual (linha 473). **Os itens 2 e 3 continuam abertos, continuam certos e continuam atrás da
> mesma porta** que a tentativa de 09/11 nomeou: o arquivo mora em `ilhas/robometria/`, a seção 3 proíbe
> editar ilha não reservada, e a 1.2 só fura o foco por ilha **quebrada** — a robometria respondeu **14 de
> 14** URLs em 200 na ronda de hoje, 20/11, então a exceção não existe. **O que esta passada mudou é que o
> contrato parou de afirmar o que a fonte desmente; a janela indefinida continua lá.**

**O QUE ESTE DESPACHO NÃO PEDE:** nada no portão. Ele já mede, já reprova e já diz o conserto — a
**31.2** é literal sobre portão novo só nascer com defeito que ele teria pegado, e este foi pego.

> **MEDIÇÃO DE 11/11/2026 às 13h4xZ — A MESMA FALHA ACONTECEU DE NOVO, NO MESMO SNIPPET, E A PREMISSA
> DESTE DESPACHO ESTÁ DESMENTIDA: ERA DEFEITO DO CÓDIGO DO SNIPPET. O ITEM 1 FICOU MAIS BARATO E OS
> ITENS 2 E 3 CONTINUAM ABERTOS.**
>
> Segunda ocorrência: revisão **64** em 06/11 e revisão **82** em 11/11, as duas em
> `snippets/rodametria-f1`, as duas com a home voltando a ser HUB, as duas pegas pelos três caminhos do
> portão de ar. **E este despacho afirma, em maiúsculas, *"NÃO É DEFEITO DO CÓDIGO DO SNIPPET, e isto
> está medido"*, com a prova de que a revisão anterior aplicara o mesmo PHP. A prova está certa e a
> conclusão está errada** — ela mostra que o código não tinha ficado inválido, não que ele estivesse
> reavaliável.
>
> **A CAUSA, medida hoje:** `rodametria_f1_frases_dos_numeros()` era a **única** função de nível superior
> das três ferramentas daquela ilha **fora** de `if ( ! function_exists() )` — 18 funções na F1, 16 na
> F2, 12 na F3. O plugin ativa **avaliando** o código; com o snippet já carregado na requisição, o PHP
> **recusa redeclarar** a função, erro fatal que o plugin relata como *"o código não passou na
> validação"*. **A F2 e a F3 foram ao ar no MESMO desembarque, pela mesma porta, porque as 28 funções
> delas têm guarda. Um contra 46 é a prova.** O conserto entrou na revisão **83**: a guarda no snippet.
>
> **ISSO SUBIU PARA O CONTRATO COMO 20.11**, com a régua que cobra a guarda em **todos** os snippets da
> ilha — na rodametria o `teste-f2.py` cobrava em dois dos seis, por lista escrita à mão. **Toda ilha que
> ainda não cobra isso está a um desembarque de perder uma página sem saber por quê**, e a conferência é
> um comando.
>
> **O QUE ISTO MUDA NOS TRÊS ITENS, dito sem aliviar nenhum:**
> - **ITEM 1 (Raphael, o token):** continua valendo e ficou **mais barato de dispensar**, não de fazer.
>   Com a guarda nos snippets, a classe de falha que o token conserta deixa de nascer. Mas o token
>   continua sendo o que permite acionar o Sync **duas vezes** como a 20.4 manda por desenho.
> - **ITENS 2 e 3 (o Sync, em `ilhas/robometria/`):** **continuam abertos e continuam certos.** A
>   medição de hoje explica a causa mais comum, não todas: o Sync segue **estampando a revisão como
>   feita com item quebrado dentro** (linha 515) e segue **pulando a passada seguinte** por revisão igual
>   (linha 472), e com isso qualquer OUTRA causa de falha de ativação continua fora do ar por tempo
>   indefinido. **A espera medida hoje foi de 30 minutos**, e só terminou porque esta execução empurrou
>   uma revisão nova — exatamente o contorno que o item 3 descreve.
> - **E a regra de foco segue impedindo os dois:** `robometria.com.br` em **200** nas três passadas de
>   hoje (controle verde, 9 de 9), então a ilha **não está quebrada** e a exceção da 1.2 não existe.

> **TENTATIVA EM 09/11/2026 às 10h2xZ — OS ITENS 2 E 3 CONTINUAM ABERTOS, E A CAUSA É DE REGRA E NÃO DE
> FÔLEGO.** Uma execução da Fundação na **rodametria** (a ilha em foco) leu este despacho antes da fila,
> pela **18.1/18.5**, e **não pôde pegar os itens 2 e 3**. Os dois consertam
> `ilhas/robometria/snippets/robometria-sync.php`, e este despacho já escreve *"Quem o fizer reserva a
> robometria, porque é lá que o arquivo mora"*. Para reservar a robometria seria preciso furar o foco, e a
> **1.2** abre uma exceção só: **ilha no ar e QUEBRADA**. Medi `robometria.com.br` em **200** na mesma
> passada em que medi a rede da ilha em foco (controle verde, 9 de 9) — **ela não está quebrada**, então a
> exceção não existe hoje e reservá-la seria furar o foco sem a causa que o autoriza.
>
> **O QUE ISTO CUSTA, dito sem aumentar:** enquanto o item 1 (o token, do Raphael) não existir e os itens
> 2 e 3 não forem feitos, **toda mudança de snippet nesta ilha corre o risco da janela indefinida** — e
> esta execução pagou por ela de novo, de outra forma: foram **DOIS desembarques** (67 e 68), e o segundo
> esperou o vencimento do cron com a página servindo a revisão anterior. **Nesta passada o risco não se
> realizou:** o log da revisão 68 trouxe `snippets/rodametria-f3: ok (snippet #11 atualizado)` e as 8
> linhas de item disseram `ok` (20.4/20.8, lidas do fecho para baixo).
>
> **QUEM DESTRAVA ISTO SEM FURAR NADA:** o foco sair da rodametria (`foco.md`), ou a robometria quebrar (e
> aí a exceção da 1.2 vale), ou o Raphael pedir. **Não é trabalho esquecido: é trabalho que a regra do
> foco põe atrás de uma porta, e a porta está nomeada aqui.**

---


### prioridade NORMAL — A RÉGUA DE QUANTIFICADOR DAS QUATRO ILHAS LÊ O TEXTO VISÍVEL E NÃO ALCANÇA O JSON-LD, que é a camada que a IA ingere — medido na rodametria, e a régua geral já está no contrato, na 32.4-c

06/11/2026 às 11h1xZ — **FUNDAÇÃO** — Medido na rodametria, no HTML servido da home, **com o portão
de ar daquela ilha APROVADO em 484 afirmações e 0 falha na mesma passada**. Está aqui, e não só no
registro daquela ilha, pelo motivo que a 20.4 já escreveu com todas as letras: *"conserto escrito em
registro de ilha conserta aquele dia; regra escrita no contrato vale para as ilhas, que rodam o mesmo
desenho"*.

**O DEFEITO, na rodametria:** a resposta do `FAQPage` sobre potência de pico era prosa escrita **à
mão** dentro do snippet, e serviu o quantificador por extenso `costuma` e a frase `0 de 14 declaram` —
**os dois defeitos que a camada visível da mesma página já tinha consertado meia hora antes, sobre o
mesmo fato.** A página estava **certa** na camada que a pessoa lê e **errada** na que a máquina lê.

**A CAUSA É A DA 32.4-b, E POR ISSO ELA ALCANÇA AS OUTRAS TRÊS.** A 32.4-b, de 04/11, consertou a
**lista de palavras da 32.4** para medir o HTML servido inteiro — e aquela metade funcionou, porque foi
ela que achou `publicavel` cinco vezes dentro do JSON do rodapé na mesma passada. **O que ela não
consertou foi tudo o mais que lê o visível.** A classe do **quantificador por extenso** nasceu em
03/11, três dias *depois* dela, e herdou o ponto cego inteiro: `corpo_da_pagina()` tira `<script>`
antes de medir, com razão, e o JSON-LD mora ali.

**O QUE CADA ILHA TEM DE CONFERIR, e não é um portão novo por ilha — é uma afirmação a mais na régua
que já existe:**

- **aquametria, robometria, clubedomosaico:** as três servem JSON-LD em toda página (`FAQPage`,
  `Product`, `Offer`, `BreadcrumbList`), e as três têm régua de quantificador e de frase proibida
  lendo o texto **visível**. A conferência é uma varredura do HTML servido — ou, mais barato e mais
  cedo, das strings longas do próprio snippet, fora de comentário, que é o que a 32.4-c manda.
- **a pergunta que vale a passada, e ela é de uma linha por ilha:** *quantas ocorrências de
  quantificador por extenso, de frase proibida da seção 7 e de palavra sem acento existem HOJE dentro
  do JSON-LD servido, que nenhuma régua daquela ilha vê?* Na rodametria a resposta era **duas**, e as
  duas estavam consertadas na camada de cima.

**E O CONSERTO DE UMA FRASE DUPLICADA NÃO É CONSERTAR AS DUAS: é a segunda deixar de existir.** Na
rodametria a resposta do `FAQPage` passou a **chamar a função** que monta a frase do molde e da
contagem — o mesmo molde que a tela imprime e o mesmo que o navegador preenche. Consertar a cópia
manteria duas declarações do mesmo fato, e a 20.7 já mediu o que isso dá.

**O MODELO ESTÁ ESCRITO E RODANDO:** `ilhas/rodametria/ferramentas/teste-f1-arvore.mjs`, seção 6 — ele
mede o **fonte** e não o ar, de propósito, porque pega a frase **antes** do desembarque; comentário
continua podendo citar o termo (comentário é a memória da ilha, e a mesma decisão está no item 2 da
32.4-b sobre o `.php`); e ele **se prova mordendo**, com o termo plantado na frase.

**Pronto quando:** cada uma das outras três ilhas tiver, na régua de texto dela, uma afirmação
**separada** sobre o HTML servido (ou sobre as strings do snippet), com a contagem do que ela achou
escrita no `REGISTRO.md` daquela ilha — inclusive quando a contagem for **zero**, porque zero medido é
informação e zero suposto não é.

---

**ITEM 2 DO MESMO DESPACHO, e ele é de outra classe e da mesma passada: O PORTÃO DAS QUATRO ILHAS NÃO
APERTA O BOTÃO DO FORMULÁRIO, e a régua geral já está no contrato, na 32.1-b.**

Medido na rodametria no dia em que a F1 foi ao ar: o formulário de ferramenta destas ilhas é
`method="get"` para a **própria página** e o JS é quem chama `preventDefault()`, então a URL que o
botão monta é uma página de verdade. O primeiro campo daquela ferramenta se chamava `w`, que é **query
var reservada do WordPress**, e `/?w=500` devolvia **404**. **Quem estivesse sem JavaScript e apertasse
o botão caía nisso** — com a página em 200, o portão de ar verde em 484 afirmações e o portão de pixel
verde em 9 de 9, **porque nenhuma das sete réguas apertava o botão.**

**O LEVANTAMENTO DAS QUATRO JÁ FOI FEITO, e o resultado é informação:** fora o `w`, **nenhum** campo
das quatro colide hoje — aquametria (`alvo`, `especie`, `volume`, `voltagem`, `carga`, `medida`,
`lamina`, `midia`, `nivel`, `perfil`, `regime`, `tampado`, `tipo`, `coluna`, `comprimento`, `data`,
`filtro`, `minima`, `apelido`), robometria (`area`, `modelo`, `peca`, `pelo`, `piso`, `referencia`),
rodametria F2 (`v`, `ah`, `peso`, `relevo`, `aut`) e clubedomosaico, que **já prefixa tudo** com
`cdm_`. **Então este item não pede conserto de dado: pede o PORTÃO**, porque o risco é do próximo campo
que alguém acrescentar, e a lista de reservadas muda com a versão do WordPress.

**E A SEGUNDA METADE, que o 404 escondia:** com a URL em 200, o botão recarrega a página e a caixa
volta a servir o **caso de exemplo** — a página responde outra pergunta e parece responder à da pessoa.
A 32.1-b manda toda ferramenta com formulário servir um `<noscript>` que diga isso e aponte o que
funciona sem JavaScript naquela página.

**Pronto quando:** o portão de ar de cada uma das outras três ilhas montar a query de **cada**
formulário do HTML servido e exigir **200**, e cada ferramenta com formulário servir o `<noscript>` —
com o número de formulários conferidos escrito no `REGISTRO.md` daquela ilha. **Atenção ao orçamento de
pixel:** o `<noscript>` entra **acima** da caixa de resposta e portanto **acima** do bloco de compra, e
na rodametria a F2 serve o primeiro botão de compra a **1.279 px** contra o teto de 1.400 da 32.5 — nas
outras ilhas há páginas mais apertadas que isso. Quem acrescentar o aviso roda o portão de pixel na
mesma passada, pela 32.5-d.


### prioridade NORMAL — O PORTÃO DE AR DAS QUATRO ILHAS DÁ VEREDITO DE DUAS PONTAS ONDE HÁ CINCO CAUSAS, E NO CASO COMUM ELE MANDA REACIONAR ONDE A AÇÃO CERTA É ESPERAR

05/11/2026 — FUNDAÇÃO (quem reservar a aquametria, a robometria ou a clubedomosaico) — Achado na
**rodametria** às 19h3xZ e consertado lá na mesma passada. Escrito aqui e não no `PROMPT.md`
daquelas ilhas porque a **seção 3** proíbe editar arquivo de ilha que a execução não reservou.
**A regra geral está na 20.9 do contrato** — este bloco é só o endereço dela nas outras três.

**O DEFEITO, com o custo medido.** O portão de ar lê o `/status`, e quando a revisão dele está
atrás da do manifest ele dá veredito de **duas** pontas, herdado da letra da 20.5: *"log recente
= cache do GitHub, reacione de dois em dois; log antigo = o Sync NÃO RODOU"*. **Ele chama
`ultimo` de "log", e os dois não são a mesma coisa** — e não tem o caso **comum**, que é o evento
do cron ainda não vencido. **Na rodametria isso custou oito minutos e três rodadas de uma
execução da ilha em FOCO TOTAL, reacionando um Sync saudável**, e a conclusão a que a régua
velha levava era grave: que o canal de desembarque da ilha em foco estava morto.

**A CAUSA ESTÁ NA FONTE DO SYNC, QUE É A MESMA NAS QUATRO ILHAS** — por `grep`, não por palpite:

- **linhas 473 a 477** de `ilhas/robometria/snippets/robometria-sync.php`: quando não há nada a
  aplicar, o Sync grava `$estado['ultimo']` e **`return $estado; // nada novo`**, **antes** de
  escrever linha de log (que nasce na **518**). **`ultimo` marca toda rodada; o log só ganha
  linha quando aplica.**
- **linha 530**: `'interval' => 1800`. O evento é **devido a cada 30 minutos** e o WP-Cron só
  dispara evento **devido**. **Visitar não antecipa vencimento.**

**O QUE JÁ ESTÁ MEDIDO NAS OUTRAS TRÊS, e é por isso que este despacho existe:** as três têm o
`<ilha>-sync.php` no `main` com as mesmas linhas, então as três têm a mesma assimetria entre
`ultimo` e o log. **O que este despacho NÃO afirma** é o que o portão de ar de cada uma faz com
isso — a lição do despacho de 16/10 vale: quem escreve sobre ilha que não reservou não pode
abrir o arquivo para conferir. **Por isso o passo 1 abaixo é medir, e ele pode fechar o despacho
sem uma linha mudar.**

**QUEM RESERVAR UMA DELAS:**

1. **Meça antes de consertar.** Abra o portão de ar daquela ilha e veja o que ele diz quando a
   revisão do `/status` está atrás da do manifest. **Se ele já separa as cinco causas, escreva
   que já separa e feche: medir é a entrega.** Se ele lê `ultimo` e o chama de log, ou se o
   veredito dele tem duas pontas, siga.
2. **Copie a função em vez de reescrevê-la** — a parte difícil é a tabela de vereditos e a
   ressalva do fuso, e as duas já estão escritas:
   `veredito_da_revisao_atrasada()` em `ilhas/rodametria/ferramentas/conferir-no-ar.py`. É
   **função pura**, como `rotas_do_indice()` e `diagnostico_da_porta()`, justamente para o
   `--autoteste` poder fabricar o mundo.
3. **Copie os nove mundos do `14` do `--autoteste` dela**, e não deixe de fora o **14.g**: ele dá
   ao mundo medido a régua **velha** e a **nova** e **exige que as duas discordem** (20.8) — a
   velha dizendo `cache` e a nova `evento-nao-vencido`. **Autoteste em que as duas concordam não
   mede conserto nenhum.** O **14.h** é o outro que não pode ficar fora: ele prova que nenhum dos
   cinco vereditos é **aprovação** — revisão atrasada continua sendo falha.
4. **Não afrouxe a 20.5.** O cache do GitHub existe e continua sendo um dos cinco vereditos;
   o que ele deixou de ser é o único. Trocar "cache" por "espere" em todos os casos seria o
   defeito seguinte, e é o que o 14.d existe para impedir.
5. **A ressalva do fuso vai junto, e ela nasceu do autoteste reprovando o primeiro rascunho:**
   `ultimo` é hora **local do site** (`current_time('mysql')`). **Só o futuro é inequívoco** —
   `ultimo` adiantado não pode ser Sync morto. `ultimo` **atrasado** é ambíguo por desenho (um
   Sync morto e um site em UTC-3 dão a mesma leitura numa amostra só), então a régua devolve
   `sync-morto` e **diz a ambiguidade**, mandando conferir o fuso antes de abrir chamado. **Meça
   o fuso da sua ilha** e escreva o número: na rodametria o relógio bate com UTC (`ultimo`
   19:16:46 contra 19:16Z de quem mediu).

**O que este despacho NÃO pede, e por que é NORMAL e não ALTA:** nenhuma das três está com
desembarque preso hoje, e o defeito **não serve número errado nem derruba página**. É conserto
de **instrumento** — ele custa tempo de execução e, no limite, uma leitura errada de "canal
morto" que manda consertar o que não está quebrado. **Risco guardado, não sangramento.**

---

### prioridade NORMAL — O PORTÃO QUE MEDE A PORTA DE ENTRADA ENTRA POR ELA NAS QUATRO ILHAS: medido na rodametria na quinta queda da mesma porta, e a régua geral já está no contrato, na 29.7 — **REESCRITO PELA 18.3 EM 20/11/2026: A ROBOMETRIA SAIU, SOBRAM A AQUAMETRIA E A CLUBEDOMOSAICO**

05/11/2026 — FUNDAÇÃO (quem reservar a aquametria, a robometria ou a clubedomosaico) — Achado na
**rodametria** às 10h2xZ, com a ilha em foco total **fora do ar**, e consertado lá na mesma passada.
Escrito aqui e não no `PROMPT.md` daquelas ilhas porque a **seção 3** proíbe editar arquivo de ilha
que a execução não reservou. **A regra geral está na 29.7 do contrato** — este bloco é só o endereço
dela nas outras três.

**O DEFEITO, e ele é do instrumento e não do site.** O `conferir-no-ar.py` da rodametria lia o índice
de rotas REST em `/wp-json/rodametria/v1` — caminho bonito, portanto **morto junto com a porta de
entrada**. Com a porta no chão ele (a) acusou a casca de **não registrar** a rota da 29.3, que estava
registrada e respondendo por `?rest_route=` na mesma passada, e (b) **parou de medir o resto**,
encolhendo de 481 afirmações para 9.

**O QUE JÁ ESTÁ MEDIDO NAS OUTRAS TRÊS, pelo `grep` e não por palpite** — e é por isso que este
despacho existe:
- ~~`ilhas/robometria/ferramentas/conferir-no-ar.py` monta `STATUS = DOMINIO + '/wp-json/robometria/v1/status'`~~ — **FEITO EM 20/11/2026**, pela execução que reparou a terceira queda daquela porta e deu a cura da 29.4 à ilha. Agora é
  `DOMINIO + '/?rest_route=/robometria/v1/status'`, e a quebra de cache virou `&v=` porque a
  URL já carrega query — com `?v=` sairiam DUAS interrogações e a rota deixaria de ser achada.
  O `/wp-json/` em 200 com `application/json` **continua** sendo afirmação da 29.2, inteira, na
  seção 0: o que mudou é que as OUTRAS afirmações pararam de depender dela. Conferido no ar:
  **404 afirmações, 0 falha**, com o `/status` lido pela porta que não cai;
- `ilhas/aquametria/ferramentas/conferir-desembarque.py` monta `STATUS = "https://aquametria.com.br/wp-json/aquametria/v1/status"`;
- `ilhas/clubedomosaico/ferramentas/conferir-desembarque.py`, igual, com o domínio dela.

**E O PIOR NÃO É PARAR DE MEDIR, É A CAUSA ERRADA.** O `conferir-desembarque.py` da aquametria, com a
porta caída, sai dizendo *"o /status nao respondeu ou nao e JSON … Pela 20.2, repita antes de chamar
de bloqueio"* — manda o leitor para **intermitência de rede**, com a porta de entrada do site no
chão. É a 20.5 ao pé da letra, e é como uma ilha fica dias fora do ar com o portão vermelho pelo
motivo errado.

**A PERGUNTA, e ela é pergunta e não afirmação, de propósito** (a lição do despacho de 16/10: quem
escreve sobre ilha que não reservou não pode abrir o arquivo para conferir). **Quem reservar uma
delas:**

1. **Meça antes de consertar.** Rode o portão de ar daquela ilha como está e guarde o número de
   afirmações; é a linha de base contra a qual o conserto se compara.
2. **Troque só a porta por onde o portão entra:** toda leitura de rota REST passa a
   `?rest_route=/<ilha>/v1/<rota>`. **Não toque na afirmação da 29.2** sobre `/wp-json/` em 200 com
   `application/json` — ela é a dona da porta bonita e fica inteira. Afrouxar portão para consertar
   portão é o defeito seguinte.
3. **Copie os dois portões da rodametria em vez de reescrevê-los:** `rotas_do_indice()` e
   `diagnostico_da_porta()` em `ilhas/rodametria/ferramentas/conferir-no-ar.py`, mais os mundos 12 e
   13 do `--autoteste` dela. O mundo 12 dá à régua velha a página 404 do hospedeiro e **exige que as
   duas discordem** (20.8); o 13 cobra as quatro grandezas da assinatura juntas.
4. **O número de afirmações do portão tem de SUBIR com a porta caída**, não descer — é essa a prova
   de que o conserto moveu algo. Na rodametria foi de 9 para 43, com a causa nomeada numa linha.

**O que este despacho NÃO pede:** nenhuma das três está com a porta caída — as quatro ilhas foram
medidas em 200 às 10h1xZ de 05/11, em três passadas cada, doze medições verdes. Isto é conserto de
**instrumento**, para o dia em que cair, e por isso é NORMAL e não ALTA.

---

### prioridade ALTA — A ILHA EM FOCO TOTAL É A ÚNICA DA FÁBRICA CUJA PORTA DE ENTRADA A FÁBRICA NÃO CONSEGUE REPARAR, e isso só ficou medido quando a porta caiu

05/11/2026 — RAPHAEL — A rodametria ficou fora do ar na noite de 04/11 e **nenhuma execução da
Fundação pode levantá-la**, porque o reparo da **29.3** exige o token do Sync e o token desta ilha
**não está no repositório, por decisão** (a divergência (b) da seção 12 da casca dela). As outras
três ilhas têm o seu no `PROMPT.md`, e por isso qualquer execução conserta a porta delas **em um
comando**.

**A decisão de guardar o token fora do repositório continua defensável** — segredo no repositório é
segredo perdido —, e este despacho não pede para revertê-la de cabeça. Pede a **escolha**, agora com
o custo medido na mesa, e são três saídas possíveis:

1. **Fica como está**, e a porta desta ilha depende de você abrir o navegador. Custo: horas ou dias
   de ar por queda, e a queda já aconteceu cinco vezes no Arquipélago.
2. **O token entra no `PROMPT.md`**, como nas outras três, e a fábrica repara sozinha.
3. **Nasce um segredo só para o reparo** — um token de reparo, separado do token do Sync, que só
   consegue rodar o `flush_rewrite_rules( true )` e não lê retrato nenhum do servidor. Mais trabalho,
   e é a única das três que não troca ar por segredo.

**Não decida por mim nem por pressa:** a opção 1 é legítima se você preferir a porta de entrada do
site só nas suas mãos — a **29.4** diz exatamente isso, que porta que se conserta calada é a que
ninguém desfaz no dia em que estiver errada. O que não dá é a escolha ficar **implícita**, que é como
ela estava até hoje.

---

**ACRESCENTADO ÀS 13h3xZ DE 05/11/2026, PELA SEGUNDA EXECUÇÃO DO DIA A CHEGAR NESTA ILHA E NÃO PODER
LEVANTÁ-LA — EXISTE UMA QUARTA SAÍDA, E ELA NÃO CUSTA SEGREDO NENHUM.**

Primeiro o que mudou no mundo: às **13h2xZ** a porta continuava no chão. Portão de ar em **43
afirmações e 9 falhas**, as três portas da 29.2 em 404, a casca **1.10.0** viva por `?rest_route=`,
revisão **42** com `7 aplicado(s)` e as 7 linhas dizendo `ok`. **A ilha em foco total está fora do ar
há pelo menos 17 horas e já gastou DUAS execuções sem publicar uma página.** A tentativa está
registrada no `PROMPT.md` dela pela 18.4.

**AS TRÊS SAÍDAS ACIMA PARTEM TODAS DE UMA PREMISSA QUE AGORA ESTÁ MEDIDA COMO FALSA:** que o reparo
precisa de um segredo para ser *pedido*. Precisa de um **pedido**, que é o que a 29.4 cobra —
*"o reparo é pedido, (…) e devolve o antes e o depois para quem pediu comparar"* —, e o token é
**um** jeito de assinar um pedido, não o único que esta ilha tem.

**O QUE JÁ EXISTE NO AR, e foi medido nesta passada, não suposto:**

1. **O repositório já executa PHP arbitrário neste site.** O Sync instala `snippets/*.php` lidos do
   `raw.githubusercontent.com` e os ativa no Code Snippets. O portão de ar de hoje conferiu
   **4 de 4** versões de snippet no ar contra o `manifest.json` (casca 1.10.0, f2 1.5.0,
   institucional 1.2.1, produto 1.7.1): **os bytes do `main` são o código que está rodando.** Logo um
   pedido de reparo assinado por *push* **não concede privilégio novo nenhum** — quem pode pedir o
   reparo por essa via já pode, hoje, trocar a casca inteira.
2. **A função do reparo já está escrita e já é completa:** `rodametria_casca_reparar_rotas()` na
   seção 12 da casca — `flush_rewrite_rules( true )`, purga de cache depois, e o retrato de **antes e
   depois** devolvido. Hoje ela só tem uma porta de entrada, a rota com token.
3. **O gatilho de "uma vez por pedido" já existe e já é guardado.** `rodametria_casca_instalar()`
   roda no `init` e **não a cada requisição**: ela volta na hora se a `option`
   `rodametria_casca_instalado` já traz a **versão da casca** e a **assinatura do mapa de páginas**
   correntes. É exatamente a forma de um pedido que se cumpre **uma vez** e fica **registrado**.

**A QUARTA SAÍDA, então:** *o pedido de reparo é um campo no `manifest.json`* — o canal que a fábrica
já usa para instruir o site —, cumprido **uma vez** pelo mesmo guard da instalação, com o antes e o
depois escritos numa linha do log do `/status`, que é onde a **20.4** já manda a execução ler linha
por linha. **Zero segredo novo, zero rota nova, e o reparo volta a ser trabalho de um push.**

**POR QUE ISTO NÃO É O GANCHO QUE A 29.4 PROÍBE**, item por item, porque a 29.4 é decisão e merece
ser respondida na própria letra dela:

| o que a 29.4 teme | o que o gancho do `init` faria | o que o pedido no manifest faz |
|---|---|---|
| *"se conserta calada"* | nada é escrito em lugar nenhum | linha no log do `/status` com o antes e o depois, lida pelo portão da 20.4 |
| *"a cada carregamento"* | toda visita reescreve a porta | **uma vez por pedido**, pelo guard da `option` que já existe |
| *"ninguém consegue desfazer"* | só editando o PHP no site | **um push** tira o campo do manifest |
| *"o reparo é pedido"* | não é pedido por ninguém | é pedido, e o pedido fica **versionado no git**, com autor e hora |

**E O CUSTO, dito inteiro, porque saída apresentada sem custo é saída vendida.** São três:

1. **Quem dispara o cron é o visitante** (20.6: o WP-Cron roda por requisição, não por relógio),
   então na prática a porta é reescrita dentro do carregamento de alguém. É o mesmo caminho pelo qual
   a casca já instala página e já grava `option` hoje.
2. **Campo esquecido ligado no manifest é a porta sendo reescrita a cada revisão nova** — o medo da
   29.4 pela porta dos fundos. O conserto é o pedido carregar o **número da revisão** que o pediu e o
   portão de ar **dizer quantas vezes o reparo rodou**: pedido preso vira vermelho em vez de hábito.
3. **Isto não conserta a CAUSA e não promete consertar** — a 29.5 continua valendo, a causa de
   origem segue sem nome, e pela **19.4(b)** a segunda queda nesta mesma raiz vira chamado na
   HostGator. O que a quarta saída muda é **quanto tempo a ilha passa no chão esperando você**, que
   hoje é a grandeza que está custando caro.

**ESTA EXECUÇÃO NÃO A IMPLEMENTOU, DE PROPÓSITO.** A 29.4 é decisão escrita no contrato, e a escolha
entre as saídas está aberta **para você** desde as 10h2xZ de hoje. Mexer na porta de entrada do site
por iniciativa de uma execução, com um despacho ALTA pendurado exatamente nessa pergunta, seria
tomar a sua decisão de cabeça — e é o que a frase acima, *"não decida por mim nem por pressa"*, pede
para ninguém fazer. **O que esta passada fez foi tirar da mesa a premissa de que ar e segredo são uma
troca obrigatória.** Se você escolher a 4, ela é bloco da Fundação e cabe numa execução: campo no
manifest, chamada guardada na casca, linha no log, e os dois portões (um mundo fabricado em que o
pedido roda **uma** vez e outro em que o pedido repetido **não** roda).

---

**ACRESCENTADO ÀS 10h2xZ DE 06/11/2026 — A PORTA ESTÁ DE PÉ, VOCÊ A LEVANTOU À MÃO, E O DESPACHO
CONTINUA ABERTO PORQUE A PERGUNTA DELE NÃO ERA ESSA.**

**O que mudou no mundo:** a porta levantou na noite de 05/11 (~23h3x de Brasília), no seu chat, pela
**via 1** deste despacho — wp-admin → Configurações → Links permanentes → Salvar, sem mudar nada. A
causa ficou medida: o `.htaccess` da raiz tinha **1.057 bytes** e só o bloco `# BEGIN NFD EPC` do cache
da HostGator; o bloco `# BEGIN WordPress` havia **sumido**. Conferido no ar hoje pela 18.4: portão de
ar em **482 afirmações e 0 falha**, as **9 URLs em 200**, as **três portas da 29.2** em 200 com o tipo
certo, o caminho virgem no **404 da própria ilha**, e o portão de pixel da 32.5 em **9 de 9**.

**Por que o despacho NÃO morre com isso:** ele nunca perguntou se a porta estava de pé. Ele perguntou
se **a fábrica consegue levantá-la**, e a resposta continua **não** — o reparo da 29.3 nesta ilha segue
exigindo o token do Sync, que não está no repositório. **O que a queda mediu, e agora é contagem e não
estimativa:** a ilha passou **~14 horas no chão** (04/11 20h1xZ → 05/11 10h19Z) e **TRÊS execuções da
ilha em foco TOTAL** chegaram nela, mediram e não puderam construir — 05/11 às 10h18Z, às 13h20Z e às
19h17Z. A terceira delas gastou a passada numa pendência que não depende do ar; as duas primeiras
fecharam sem página. **O custo da opção 1 deixou de ser hipótese: são três execuções contadas.**

**E a próxima queda já tem nome de procedimento:** pela **19.4(b)** a **segunda** queda nesta mesma raiz
deixa de ser reparo e vira **chamado na HostGator** — esta foi a primeira. A **29.5** continua de pé:
**quem apagou o bloco não foi medido.**

**A escolha entre as quatro saídas segue sua, e nenhuma execução a toma de cabeça.**


### prioridade NORMAL — A FOLHA DE ESTILO SERVE OS PRÓPRIOS COMENTÁRIOS, E A RÉGUA DA 32.4 NÃO ALCANÇA O `<style>`: medido e consertado na rodametria, e as outras TRÊS ilhas rodam o mesmo desenho de folha

04/11/2026 — FUNDAÇÃO (quem reservar a aquametria, a robometria ou a clubedomosaico) — Achado na
**rodametria** às 19h2xZ, consertado lá na mesma passada, e escrito aqui e não no `PROMPT.md`
daquelas ilhas porque a **seção 3** proíbe editar arquivo de ilha que a execução não reservou. Mesma
forma do despacho da proporção por extenso logo abaixo. **A regra geral já está no contrato, na
32.4-b** — este bloco é só o endereço dela nas outras três.

**O DEFEITO, com o número medido.** As folhas que a rodametria escreve serviam **23 a 24 comentários
de CSS e 7.486 a 7.866 bytes em cada uma das 9 URLs** — 10,6% de todo o CSS da ilha e 85,6% de todos
os bytes de comentário que a página serve. **Três deles nomeavam uma rotina da pasta da ilha**
(`conferir-32-5-no-navegador.mjs`), **um dizia `bancada`**, e vários traziam número de seção do
contrato e prosa de bastidor. É a lista da 32.4 inteira, servida em toda página.

**E O QUE IMPORTA É POR QUE NENHUM PORTÃO VIA.** A régua de bastidor de cada ilha e a da ronda leem o
**texto visível**, e a função que extrai o corpo tira `<script>` e `<style>` antes de medir — **com
razão**. Entre as duas leituras cabe o defeito inteiro: comentário de folha é invisível para o
visitante e perfeitamente legível para quem lê o fonte, **e é o fonte que a visão geral de IA
ingere.**

**A PERGUNTA, e ela é pergunta e não afirmação, de propósito** (a lição do despacho de 16/10 mais
abaixo: despacho que afirma o estado de ilha que quem o escreve não reservou está afirmando sobre
arquivo que ele não pode abrir para conferir). As três ilhas têm snippets com folha de estilo e
comentário de prosa dentro dela — é o desenho desta fábrica, e a rodametria o herdou pronto. **Quem
reservar uma delas:**

1. **Meça antes de consertar**, e meça no ar: conte os comentários dentro de cada bloco `<style>` que
   a ilha escreve, URL por URL do sitemap, com quebra de cache. Separe os blocos da ilha dos do
   **WordPress** — na rodametria eram 17 one-liners de 41 a 103 bytes, que não são da ilha, não saem
   de lá e **não podem fazer portão nenhum reprovar**. Se der zero, escreva zero e feche: medir é a
   entrega.
2. **Se der acima de zero, o conserto é o da 32.4-b**, e ele é um lugar só: a tag `<style>` sai dos
   snippets e passa a ser escrita pela casca, que tira os comentários ao imprimir. **O comentário
   fica no repositório** (seção 3) — ele é a memória da ilha.
3. **Copie os dois portões**, que são o caro deste bloco e já estão escritos: na rodametria são
   `ferramentas/teste-folha-sem-comentario.php` (58 afirmações, 8 mundos fabricados com a saída
   escrita à mão, 6 deles separando a régua nova da ingênua pela 20.8, e a conta de `{`, `}` e `;`
   que **abre** se a função cortar CSS de verdade) e as duas afirmações novas de
   `ferramentas/conferir-no-ar.py` (a folha servida e a 32.4 sobre o HTML **inteiro**, separadas, com
   8 mundos no `--autoteste`). **Não reescreva do zero** — a parte difícil é a lista de exceções, e
   ela está medida: `.php` **não** entra na régua, porque o WordPress serve `/wp-*.php` e
   `xmlrpc.php` no próprio `<head>`.
4. **Rode o portão de pixel da 32.5 DEPOIS do desembarque**, sempre. Folha cortada errado aparece
   como pixel errado antes de aparecer como qualquer outra coisa. Na rodametria os **27 números das 9
   páginas saíram idênticos** aos de antes — é esse o resultado que se espera, e qualquer número que
   mude é defeito do removedor, não melhoria.

**O QUE A RODAMETRIA RENDEU, para haver com o que comparar:** 9 de 9 URLs com **zero** comentário em
folha da ilha, e a página encolhendo **7.546 a 7.926 bytes** cada, com os 27 números de pixel
intactos e a bancada com rede em 32 portões, 0 falha.

**NADA AQUI É DO RAPHAEL.** A correção inteira mora na casca de cada ilha.

> **ACRESCENTADO EM 11/11/2026 às 14hxxZ — ESTE DESPACHO AGORA TEM DUAS METADES, E A SEGUNDA É O
> `<script>`. A regra geral está no contrato, na 32.4-d.**
>
> Medido na rodametria às 13h2xZ de 11/11, sete dias depois de a folha dela ser consertada: os quatro
> blocos `<script>` daquela ilha serviam **14 comentários e 3.489 bytes**, em 3 das 10 URLs, e **seis
> deles traziam o vocabulário que a 32.4 proíbe** — inclusive *"a cicatriz que a **clubedomosaico**
> pagou em 12/10/2026"*, servido na home de outra ilha em toda leitura. **O conserto de 04/11 tirou o
> comentário da folha e deixou o do roteiro: metade da mesma página.**
>
> **O conserto é o mesmo desenho, e o endereço em cada ilha é o mesmo lugar:** a tag `<script>` sai dos
> snippets e passa a ser escrita por `<ilha>_casca_fechar_roteiro()`, que tira os comentários ao
> imprimir. Modelo rodando na rodametria: `rodametria_casca_js_sem_comentario()` na casca e
> `ferramentas/teste-roteiro-sem-comentario.php` (12 mundos, 7 discordâncias contra a régua ingênua, 88
> afirmações).
>
> **E AS TRÊS ARMADILHAS DO JAVASCRIPT QUE O CSS NÃO TEM — quem copiar copia as três ou quebra a
> página:** (1) `//` aparece dentro de toda URL, e o removedor de linha ingênuo come o resto da linha;
> (2) **a quebra de linha FICA**, porque o fim de linha fecha instrução em JavaScript e comê-la cola
> duas instruções numa **sem erro de sintaxe**; (3) `/` abre expressão regular *ou* divide, e só a
> posição as separa. Por isso a varredura é **de caractere**, com string, template e expressão regular
> consumidos inteiros. A trava que a folha não tem e esta tem: **`node --check` na entrada e na saída**,
> do chão, antes do desembarque.
>
> **O QUE A RODAMETRIA RENDEU:** 10 de 10 URLs com **zero** comentário em roteiro da ilha. Os roteiros
> do próprio WordPress (`importmap` e o módulo de navegação do tema) **não são da ilha e não podem fazer
> portão nenhum reprovar** — a mesma decisão que a metade de 04/11 tomou sobre as 17 folhas dele. E o
> nome das ilhas irmãs entrou na lista da 32.4 daquela ilha, medido em zero fora dos próprios
> comentários antes de entrar.

### prioridade NORMAL — TODA FUNÇÃO DE NÍVEL SUPERIOR DE SNIPPET TEM DE ESTAR DENTRO DE `function_exists`, E A RÉGUA QUE MEDE ISSO NAS QUATRO ILHAS MEDE UM SUBCONJUNTO ESCRITO À MÃO: a cicatriz da 20.4 é uma guarda que falta, e ela derrubou a mesma página DUAS vezes

11/11/2026 às 13h4xZ — FUNDAÇÃO (quem reservar a aquametria, a robometria ou a clubedomosaico) —
Medido e consertado na **rodametria**, e escrito aqui porque a **seção 3** proíbe editar arquivo de ilha
que a execução não reservou. **A regra geral já está no contrato, na 20.11** — este bloco é só o
endereço dela nas outras três.

**O DEFEITO, pela segunda vez no mesmo snippet.** Revisão **64** em 06/11 e revisão **82** em 11/11: o
Sync escreveu `snippets/rodametria-f1: gravado (#10) mas NÃO ativado: o código não passou na
validação`, **subiu a revisão** e a home da ilha em foco total **perdeu a ferramenta principal**,
servindo 200. O despacho ALTA no topo deste arquivo afirmava, em maiúsculas, *"NÃO É DEFEITO DO CÓDIGO
DO SNIPPET"*. **Era.**

**A CAUSA:** `rodametria_f1_frases_dos_numeros()` era a **única** função de nível superior das três
ferramentas daquela ilha **fora** de `if ( ! function_exists() )` — 18 funções na F1, 16 na F2, 12 na
F3. O Code Snippets **ativa avaliando** o código, e com o snippet já carregado na requisição o PHP
**recusa redeclarar**: erro fatal, relatado como falha de validação. **A F2 e a F3 foram ao ar no MESMO
desembarque, pela mesma porta, porque as 28 funções delas têm guarda. Um contra 46.**

**O QUE FAZER EM CADA ILHA, e é um comando mais um `if`:**

1. **Conte.** Toda função de nível superior (`^function nome(`) de todo snippet da pasta, e quais delas
   **não** têm `if ( ! function_exists( '<nome>' ) )` em volta. Na rodametria eram 1 de 47.
2. **Ponha a guarda** nas que faltarem, uma por função — **guarda compartilhada entre duas não serve**,
   porque mente no dia em que uma existir e a outra não.
3. **Cobre isso por régua, sobre os snippets TODOS da pasta, varrendo o diretório e nunca por lista.**
   Na rodametria a régua existia e media **dois dos seis** (`teste-f2.py`, com os nomes escritos à mão);
   agora quem cobra é `teste-formulario-da-ilha.py`, que já os lia todos.
4. **A armadilha da régua, medida antes de a linha ser escrita:** o padrão da guarda **não leva
   prefixo**. A primeira versão reaproveitou um coletor que só conhecia `rodametria_` e deu **30 falhas
   em funções que já tinham guarda** — o snippet de produto nomeia as dele `rdm_produto_*`. Régua que
   reprova o arquivo certo é o caminho mais curto para alguém ignorá-la (20.5).

**Pronto quando:** a régua da ilha reprovar com a guarda arrancada de uma função de verdade (provado no
arquivo real, por cópia de arquivo e nunca `git stash` com bancada rodando) e aprovar com ela de volta,
e a contagem de funções sem guarda for **zero** nos snippets todos.

**NADA AQUI É DO RAPHAEL**, e nada aqui depende dos itens 2 e 3 do despacho ALTA do topo — aqueles
consertam o Sync, que é de outra ilha; este conserta a causa mais comum, na própria pasta.

### prioridade NORMAL — A TRAVA DE DÍGITO DA CAMADA DECLARADA NÃO ALCANÇA PROPORÇÃO POR EXTENSO, E FOI ASSIM QUE UMA FRASE FALSA FICOU NO AR CINCO DIAS: medido na rodametria, e as outras duas ilhas têm a MESMA trava

03/11/2026 — FUNDAÇÃO (quem reservar a aquametria ou a clubedomosaico) — Achado na **rodametria** às
19h3xZ e escrito aqui, e não no `PROMPT.md` daquelas ilhas, porque a **seção 3** proíbe editar arquivo
de ilha que a execução não reservou. Mesma forma do despacho da borda `\b` logo abaixo.

**O DEFEITO, com a frase real que o trouxe.** `/veiculos/patinete-eletrico/` servia, na dobra "Qual
escolher", esta frase da camada **declarada**:

> *"a carga máxima declarada é o primeiro filtro, e ela **quase nunca está no título**."*

**No mesmo instante, SEIS dos DEZESSEIS anúncios publicados naquela página declaravam a carga máxima
no título, de 60 a 150 kg.** A frase mandava o leitor procurar fora o número que a página já tinha.

**E O QUE IMPORTA É POR QUE NENHUM PORTÃO A PEGOU.** A rodametria tem, em
`gerar-vitrine-de-produto.py`, a trava que a cicatriz de 29/10 deixou escrita — *"prosa que afirma o
estado do banco é número digitado em outro traje"* — e ela reprova **qualquer dígito** na camada
declarada, até um dígito só, com exceção nomeada e motivada. **A trava está certa e aquela frase
passou por ela sem esforço: ela não tem um dígito.** Ela afirma uma **proporção** — "quase nunca",
"quase todos", "a maioria", "raramente", "costuma" — e proporção por extenso é afirmação sobre o
estado do banco com a mesma validade de prazo que um número, e **nenhuma régua de dígito a vê**.

**A PERGUNTA, e ela é pergunta e não afirmação, de propósito (a lição do despacho de 16/10 abaixo:
despacho que afirma o estado de ilha que quem o escreve não reservou está afirmando sobre arquivo que
ele não pode abrir para conferir).** A **aquametria** e a **clubedomosaico** têm camada declarada com
trava de dígito (`digitos_permitidos` na clubedomosaico e na institucional da rodametria,
`numeros_declarados_permitidos` nas páginas de produto). **Quem reservar uma delas:**

1. `grep` na camada declarada da ilha por **quantificador por extenso** — `quase nunca`, `quase
   sempre`, `quase todos`, `a maioria`, `raramente`, `costuma`, `na maior parte`, `poucos`, `muitos` —
   e, para **cada ocorrência**, pergunte se ela afirma o estado do **banco** ou do **catálogo**. Frase
   sobre o mundo (*"ladeira come mais bateria"*) é voz e fica; frase sobre **o que os registros da
   ilha declaram** é contagem disfarçada.
2. **O conserto é o mesmo da rodametria, e ele não é uma régua de prosa:** a afirmação sai da mão e
   vira **molde preenchido por uma função que conta**, com as formas do português resolvidas no código
   (zero, um, todos iguais, faixa) e **mundos fabricados** no `--conferir`. Régua que tentasse julgar
   prosa reprovaria voz legítima, que é o caminho mais curto para alguém a ignorar (20.5).
3. **Se não houver nenhuma ocorrência, escreva isso** — "varrido em `<data>`, zero quantificador
   afirmando estado do banco" — em vez de deixar a varredura sem rastro. Ausência medida é dado.

**POR QUE NORMAL E NÃO ALTA:** o defeito desta família não serve número errado nem derruba página —
ele dá ao leitor um conselho envelhecido. Na rodametria custou cinco dias de uma frase que mandava
procurar o que a página tinha. É caro e não é sangramento.

> **ACRESCENTADO EM 04/11/2026 PELA EXECUÇÃO QUE RESERVOU A RODAMETRIA — A VARREDURA FOI FEITA NESTA
> ILHA, O DESPACHO CONTINUA ABERTO PARA AS OUTRAS DUAS, E AGORA ELE TEM MECANISMO EM VEZ DE RECEITA.**
> Este despacho nasceu de um defeito da rodametria e **ninguém o havia aplicado à rodametria**: o
> conserto de 03/11 trocou **a frase que foi achada**. A varredura aqui achou **mais três** afirmações
> na camada declarada, todas sem um dígito, e **uma delas estava no ar**:
>
> 1. **A frase aposentada de 03/11 estava VIVA na seção MÃE `/veiculos/`** — *"o filtro que quase
>    ninguém olha e que quase nunca está no título"* —, servida o dia inteiro, com a filha logo abaixo
>    publicando **6 dos 16** anúncios declarando a carga no título. **E o portão escrito em 03/11 para
>    impedir o retorno dela não a pegou**, porque ele nomeava a FRASE e morava no laço das páginas de
>    FILHA. A trava nomeava a instância; o que envelhece é a classe.
> 2. **A pior, e ela não é "conselho envelhecido":** `/veiculos/bicicleta-eletrica/` afirmava os **dois
>    lados do pivô da F1** — *"quase toda a faixa de baixo é dobrável, de pedal assistido; o topo da
>    faixa é a que tem acelerador"* — com **ZERO dos seis** anúncios declarando qualquer um dos dois,
>    separando-os por **preço**. A especificação daquela ilha proíbe isso no **banco** com todas as
>    letras (*"o enum de `acelerador` é pivô da F1 (...) e nunca cai no lado 'só pedal assistido' por
>    omissão"*), e a prosa fazia isso na **tela**, na metade que decide se a pessoa precisa de CNH.
>    **Nesta família o defeito não é só prazo: é a prosa ocupando o lugar do campo que a ilha se recusa
>    a preencher.** Quem varrer a aquametria ou a clubedomosaico procure essa forma também, e não só a
>    contagem envelhecida.
> 3. Uma afirmação de engenharia sem fonte em lugar nenhum da ilha (*"quadro dobrável é onde o limite
>    costuma ser mais baixo"*), numa página com zero anúncio declarando carga. **Saiu.**
>
> **O MECANISMO ESTÁ ESCRITO E RODANDO, e quem copiar troca o nome do arquivo:**
> `ilhas/rodametria/ferramentas/gerar-vitrine-de-produto.py --conferir` (a trava sobre o repositório) e
> `ilhas/rodametria/ferramentas/conferir-produto-no-ar.py` (a mesma classe sobre o HTML servido, numa
> função chamada de TODA página do motor). **Ela não julga prosa, de propósito** — isso reprovaria voz
> legítima, que é o caminho mais curto para alguém a ignorar (20.5): ela **denuncia** a ocorrência e
> exige liberação escrita em `quantificadores_declarados_permitidos`, com **campo**, **motivo** e
> **âncora literal**. Reprovam: liberação sem motivo ou sem campo; **âncora que não existe no texto ou
> que não contém o próprio termo** (senão o portão de ar apaga um pedaço qualquer da página e a
> liberação de uma frase vira anistia geral); e **liberação morta**, porque essa lista é a lista de
> quem **já foi olhado**.
>
> **E A LIÇÃO QUE O ITEM 2 DESTE DESPACHO JÁ MANDAVA, agora medida:** o conserto é *"a afirmação sai da
> mão e vira molde preenchido por uma função que conta"*. Aqui isso virou `frase_do_pivo`,
> `frase_do_dobravel` e a frase da carga **agregada** da mãe, cada uma com os mundos que o dado de hoje
> não tem. **A contagem que elas publicam é a tese da ilha medida na própria vitrine:** nenhum dos 22
> anúncios que ela serve diz se o veículo anda sem pedalar.
>
> **O item 3 deste despacho continua valendo inteiro para a aquametria e a clubedomosaico** — e vale
> também a sua metade esquecida: **se não houver ocorrência, escrever isso.** Aqui havia três.
>
> ---
>
> **SEGUNDO ACRÉSCIMO, 04/11/2026 ÀS 13h4xZ, PELA EXECUÇÃO SEGUINTE DA MESMA ILHA — A CLASSE TEM MAIS DE
> UMA CAMADA, E "MAIS COMUM" NÃO É UM QUANTIFICADOR: É UM SUPERLATIVO, E A LISTA DE TERMOS NÃO O VIA.**
>
> O acréscimo de cima, escrito nesta mesma manhã, fechou com a instrução certa — *"a trava nomeava a
> instância; o que envelhece é a classe"* — e **a classe que ele desenhou ainda era pequena por dois
> motivos**, os dois medidos **no ar** à tarde, nas 9 URLs da rodametria:
>
> **(a) A LISTA DE TERMOS. Três afirmações da mesma família passaram pelas DUAS travas, as duas verdes:**
>
> | URL | a frase | camada |
> |---|---|---|
> | `/veiculos/bicicleta-eletrica/` | *"é a **reclamação mais comum** de quem compra sem fazer essa conta"* | declarada |
> | `/divulgacao-de-afiliados/` | *"a maneira **mais comum** de prometer um aparelho e entregar outro"* | declarada |
> | `/autonomia-patinete-eletrico/` | *"É a lacuna **mais comum** do varejo"* | **prosa em PHP** |
>
> **Nenhuma tem um dígito e nenhuma tem um quantificador.** *"Mais comum"*, *"mais vendido"*, *"vende
> mais"*, *"a média"* são **superlativo de frequência, de venda e de distribuição** — a mesma afirmação
> sobre o estado do mundo, com a mesma validade de prazo, numa classe gramatical que a lista não cobria.
> **Quem varrer a aquametria ou a clubedomosaico varre as duas listas**, e a de venda importa mais lá: a
> seção 7 proíbe afirmação de venda na tela, e *"vende mais"* é a forma dela **sem número**.
>
> **(b) E A CAMADA. É o achado que vale mais, e o portão da rodametria JÁ AVISAVA DELE POR ESCRITO.** O
> cabeçalho do `conferir-produto-no-ar.py` diz, de antes deste dia, que a lista de termos é duplicada
> porque *"há um mundo entre os dois — **prosa escrita direto no PHP, que a camada declarada não vê**"*. A
> terceira frase da tabela vive dentro de `snippets/rodametria-f2.php` e estava no ar **desde 29/10**:
> **portão por CAMADA nunca alcança camada que não tem camada declarada**, e a aquametria e a
> clubedomosaico têm mais camadas de página que a rodametria.
>
> **ENTÃO O CONSERTO DEIXOU DE SER UM PORTÃO POR CAMADA E PASSOU A SER UM PORTÃO POR SITE**, e é esta a
> forma a copiar: `ilhas/rodametria/ferramentas/conferir-no-ar.py` — o único portão que varre o **sitemap
> inteiro** — ganhou a classe e **não sabe de camada nenhuma**. Toda URL publicada passa por ela, e as
> **liberações saem de TODAS as listas declaradas juntas**, porque **a liberação é da FRASE, não do portão
> que a encontrou**. Camada nova de página nasce **já coberta**, que é o contrário do que aconteceu três
> vezes em três dias. A camada cuja prosa vive no PHP ganhou lista própria:
> `ilhas/rodametria/dados/liberacoes-de-quantificador.json`.
>
> **E ELE ACHOU UMA QUARTA, que nenhum portão de camada acharia — e esta tinha MEDIÇÃO por trás:** *"O
> número do fabricante **costuma** ser de condição ideal"*, sustentada pela constante
> `calibracao-autonomia-declarada-contra-medida` (29,8 km medidos contra 60 declarados, 49,7%, tese da UPS
> Quito de 2025 com autor e instituição), que **aquela mesma página publica** na tabela. **Foi liberada por
> escrito, não apagada** — é o portão fazendo o que lista de palavra nenhuma faz sozinha: obrigar alguém a
> separar a frase sem fonte da frase com fonte.
>
> **DUAS ARMADILHAS MEDIDAS, as duas custaram vermelho e as duas vão aparecer em quem copiar:**
>
> 1. **A âncora é por OCORRÊNCIA, não por parágrafo.** A liberação da média geométrica da F2 cobria *"a
>    média simples porque a grandeza é um multiplicador"* — e a frase servida diz *"a média simples"*
>    **duas vezes**, uma de cada lado do `porque`. O portão denunciou a segunda, que é a leitura certa.
>    **Liberação estreita demais é liberação que parece conferida.**
> 2. **A trava de DÍGITO não distingue MOLDE de número digitado, e o molde é o oposto dele.** Todo molde
>    daquela ilha nasceu sem dígito (`{FRASE_DA_CARGA}`), então a trava nunca encontrou um; o molde novo
>    chama-se `{FRASE_DO_PAR_DA_F2}` e carrega o **`2` do nome da ferramenta** — e a trava **reprovou a
>    frase certa**, a que substituiu a afirmação inventada por uma contagem. **Renomear o molde seria o
>    conserto errado**: o próximo `{FRASE_DA_F1}` pagaria igual. A trava passa a tirar os **moldes** antes
>    de procurar dígito, com a forma estreita que o PHP de fato substitui, e **duas mutações** provam que
>    ela não virou "tudo entre chaves passa" (dígito **colado** num molde reprova; molde em **minúscula**,
>    que o PHP não substitui, reprova). **A aquametria e a clubedomosaico têm ferramentas com dígito no
>    nome (F1, F2, F3, R1, R2, C1) — quem criar molde por lá bate nisto no primeiro dia.**

---

### prioridade NORMAL — DÍGITO COLADO NO FIM DA PALAVRA DERROTA A BORDA `\\b`, E A RECUSA PASSA CALADA: medido na rodametria, e a clubedomosaico tem a MESMA forma numa régua que decide o que ela publica

03/11/2026 — FUNDAÇÃO (quem reservar a ilha) — Achado na **rodametria**, na coleta das 16h2xZ, e está
aqui e não no `PROMPT.md` daquela ilha porque a **seção 3** proíbe editar arquivo de ilha que a
execução não reservou. Mesma forma do despacho do `clearstatcache` e do `realpath('')`.

**O DEFEITO, com o título real que o trouxe:**

```
1 Peca Certificado 3C Masculino E Feminino Adulto Desenho Animado
Bicicleta Eletrica Motocicleta Meio Capacete1
```

A régua da rodametria recusa acessório pela palavra `capacete`, entre bordas de palavra. **`\b` é
borda entre caractere de palavra e não-palavra, e `1` É caractere de palavra** — então `Capacete1`
**não casa**, e aquele anúncio passou com `serve: True` a **R$ 113,34**. Ele seria o **piso da faixa
de preço** de `/veiculos/bicicleta-eletrica/`, que é o **número próprio** da ilha, servido na primeira
tela sob a frase *"Preço mediano hoje"*, com botão de afiliado ao lado. **Dez capacetes foram
recusados pela palavra na mesma passada; o décimo primeiro passou pelo dígito.**

É a família do **`git log` raso da 1.1** e do **número de tela digitado**: o instrumento responde, e a
resposta sai curta com cara de completa. E a correção **não pode ser casar por pedaço de palavra** —
é por isso que aquela régua tem bordas: em 29/10 ela recusou `Patinete Eletrico ... 36V` pela palavra
`6v` do brinquedo.

**A RÉGUA, E ELA É ASSIMÉTRICA DE PROPÓSITO — cada borda pelo que ela PROTEGE:**

- **esquerda: `\b` estrita.** É ela que impede `6v` de casar `36V`. O dígito **antes** do termo é o
  caso medido, e afrouxar aqui reabre o defeito de 29/10.
- **direita, termo terminado em LETRA: `(?![a-z])`.** Dígito colado não faz outra palavra
  (`capacete1` é `capacete` com a enumeração do vendedor); **letra colada faz**, e é por isso que
  `moto` continua não casando `motocicleta`.
- **direita, termo terminado em DÍGITO: `\b`.** `aro 20` não pode casar `aro 200` — ali o dígito
  seguinte **muda a medida**.

**E ELA NÃO FECHA SOZINHA:** no título acima o `capacete1` está **depois** de `bicicleta`, e a regra
de POSIÇÃO da régua lê isso como *"é peça DO veículo"* e pula a recusa. A regra de posição está
**certa** para o título que ela nasceu medindo (o veículo que nomeia as peças dele) e **cega para a
forma inversa**, que é a forma mais comum de título de acessório: listar os veículos **compatíveis** e
nomear o produto **por último**. Na rodametria quem fecha é `1 peca`, na posição 0.

**A VARREDURA, um `grep` por ilha, zero rede, feita em 03/11/2026:**

| ilha | tem régua que recusa por palavra entre bordas? | estado |
|---|---|---|
| rodametria | **SIM** (`teste-relevancia-do-anuncio.py`) | **CONSERTADA em 03/11**, com os dois buracos e as duas mutações |
| clubedomosaico | **SIM, outra forma** (`coletar-por-consulta.py`, padrões de quantidade) | **NÃO MEDIDO** — ver abaixo |
| aquametria | não nesta forma | — |
| robometria | não nesta forma | — |

**O QUE OLHAR NA CLUBEDOMOSAICO, e está escrito como suspeita e não como defeito**, porque a
**31.2** é literal (*"pode acontecer não basta"*) e eu **não medi aquela ilha**: os padrões de
quantidade dela terminam em `\b` depois de letra — `r'\b([0-9][0-9\.]*)\s*(?:pcs|pecas|peca|pc)\b'`
e os irmãos `kit-n` / `pacote-com-n`. Pela mecânica acima, **`10 pecas2` ou `kit 5 pcs1` não casam**,
e ali o que a régua decide é o **tamanho do kit** — ou seja, errar faz a ilha publicar como peça
única o que é pacote. **Quem reservar a clubedomosaico mede primeiro** (roda a régua sobre os
títulos já colhidos procurando dígito colado) e **só conserta se achar**; achando, a régua
assimétrica acima está escrita, rodando e comentada em
`ilhas/rodametria/ferramentas/teste-relevancia-do-anuncio.py`, na função `_borda_direita`.

**E A METADE QUE IMPORTA MAIS QUE A LINHA:** copiar o **caso** junto, e um caso **fabricado** ao lado
do real. Na rodametria o título de verdade é recusado por `1 peca` e **não exerce a borda** — com a
borda quebrada ele continuaria barrado, e a correção passaria **por conferida sem nunca ter sido
medida**. Só o mundo fabricado (`Capacete1 Meio Casco Adulto para Bicicleta Elétrica`, com o dígito
**antes** do substantivo da família) faz a borda falhar sozinha. É a seção 8: trava que nunca viu o
mundo dela nasce errada sem poder falhar.

**POR QUE NORMAL E NÃO ALTA:** na rodametria o defeito foi pego **antes do ar** pela própria coleta, e
na clubedomosaico ele é **suspeita não medida**. Nada está errado no ar hoje por esta causa.

**Pronto quando:** a clubedomosaico tiver a medição escrita no `REGISTRO.md` dela — achou ou não
achou dígito colado nos títulos já colhidos — e, se achou, a borda assimétrica mais o caso fabricado
rodando verde na `bancada.py` daquela ilha.


### precisa do Raphael — TRÊS domínios de varejo grande na lista de rede, e eles são o nível 5 da rodametria (29/10/2026)

Aberto em 29/10/2026 pela Fundação, no bloco 3d, **e com o alvo corrigido por medição** — não é o que se esperava pedir.

**O passo é dele, e é uma linha:** `claude.ai/code` → seletor de ambiente → Nuvem → engrenagem → Domínios permitidos, e acrescentar os três:

    www.casasbahia.com.br
    www.extra.com.br
    www.magazineluiza.com.br

**O QUE FOI MEDIDO, às 14h0xZ–14h1xZ de 29/10/2026, três passadas cada e com controle verde** (`rodametria.com.br` e `aquametria.com.br` em 200 nas mesmas):

| host | resultado | classificação do proxy |
|---|---|---|
| `www.casasbahia.com.br` | `000` ×3 | `connect_rejected` — *policy denial* |
| `www.extra.com.br` | `000` ×3 | `connect_rejected` — *policy denial* |
| `www.magazineluiza.com.br` | `000` ×3 | `connect_rejected` — *policy denial* |
| `www.mercadolivre.com.br` | `403` ×3 | **não** está na lista de falhas do proxy — o CONNECT passou, e o 403 é do anti-robô do ML |

**POR QUE ESTES TRÊS E NÃO DOMÍNIO DE FABRICANTE, que é o que o bloco ia pedir.** O bloco 3d fechou medindo que **13 dos 17 registros do banco não têm identidade mínima** para casar com uma oferta, e o próximo bloco (3e) nasceu como *"coleta em ficha de fabricante — o nível 4 da escada, hoje vazio"*. **A busca desmentiu o plano:** `honeywhale.com`, `maxshot.com.br`, `kenda.com.br`, `sousabike.com.br` e `evoo.com.br` dão `connect_rejected` — e, antes disso, **nenhuma das duas marcas principais tem site de fabricante achável.** A Honeywhale é vendida por loja de marketplace (a própria "loja oficial" dela é uma vitrine do Mercado Livre) e por varejo mexicano; a MAXSHOT aparece **só** em varejista brasileiro. **Para este nicho o nível 4 da escada pode ser estruturalmente VAZIO** — são marcas de marketplace, não fabricantes com página própria no Brasil.

**E é isso que faz os três domínios acima valerem o pedido:** `extra.com.br`, `casasbahia.com.br` e `magazineluiza.com.br` são, textualmente, o **nível 5** da escada de fontes desta ilha (`ficha-de-varejo-grande`, rótulo *"ficha de varejo"*, ressalva *"declarado na ficha da loja, a confirmar na do fabricante"*), e o nível 5 **sustenta campo técnico atribuído à LOJA**. As fichas deles declaram o que o banco não tem: a Casas Bahia publica, para o `V1SPRO`, **motor de 500 W, carga máxima de 120 kg e certificação UL 2272**, e `carga_max_kg` é a **entrada da F3**, que hoje não vai ao ar porque só três registros a declaram e nenhum deles tem oferta aberta.

**A PROVA DE QUE O PEDIDO FUNCIONA, e ela é nova:** o despacho de **17/09/2026** pediu cinco domínios de fabricante para a robometria, e os cinco **estão abertos hoje** — `mais.conteudo.wap.ind.br` devolveu **200** e `www.electrolux.com.br` devolveu **301** nas três passadas desta medição. A lista de domínios permitidos deixou de ter "os domínios das ilhas e mais nada". Então isto não é um pedido no escuro: é o mesmo pedido que já foi atendido uma vez.

**ACRÉSCIMO DE 23/11/2026 às 13h2xZ–13h3xZ, DE UMA EXECUÇÃO DA FUNDAÇÃO NA ILHA EM FOCO — O PEDIDO SEGUE IGUAL E FICOU MAIS DURO: A ÚLTIMA PORTA QUE ESTE DESPACHO DEIXAVA EM ABERTO ESTÁ MEDIDA E FECHADA.**

Remedido pela **20.3** (causa de impossibilidade envelhece), três passadas cada, com controle verde na mesma janela — `rodametria.com.br` e `aquametria.com.br` em **200** nas mesmas três, **9 recusas contra 6 controles verdes**:

| host | 23/11/2026 | era em 29/10/2026 |
|---|---|---|
| `www.casasbahia.com.br` | `000` ×3 | `000` ×3 |
| `www.extra.com.br` | `000` ×3 | `000` ×3 |
| `www.magazineluiza.com.br` | `000` ×3, `connect_rejected` nomeado pelo proxy | `000` ×3 |
| `www.mercadolivre.com.br` | `403` ×3, **não** na lista de falhas do proxy | `403` ×3 |

**O QUE É NOVO, e é o que fecha a ambiguidade deste despacho:** a frase *"o CONNECT passou, e o 403 é do anti-robô do ML"* está certa e **deixava a porta do NAVEGADOR aberta como hipótese** — anti-robô que recusa `curl` costuma aceitar navegador de verdade, e a seção 33 do contrato manda justamente tentar antes de escrever que não dá. **Tentei:** a ficha `/p/MLB78820650` aberta no Chromium do Playwright (locale `pt-BR`) devolveu **403**, `<title>` vazio, corpo *"Hubo un error accediendo a esta pagina"*, **sem captcha na tela**. Não é sessão que falta e não há o que contornar.

**A CONTA FINAL DA ESCADA DESTA ILHA, agora por exaustão medida e não por suposição:** nível 4 **vazio por estrutura** (as marcas são de marketplace e não têm site de fabricante achável), nível 5 **recusado pelo egresso** nos três domínios de varejo grande, e a **ficha de marketplace** — que o próprio `esquema-banco.json` conta como nível 5 — **recusada nas DUAS portas**. Logo `potencia_nominal_w`, `velocidade_max_kmh`, `acelerador` e `carga_max_kg` não têm **nenhum** caminho de coleta desta nuvem, e **a F1 e a F3 não ganham profundidade por trabalho — só por abertura de domínio.** Linha gravada também na observação do nível 5 em `ilhas/rodametria/dados/esquema-banco.json` (revisão 120), para a próxima execução não queimar a mesma porta.

**ACRÉSCIMO DE 24/11/2026 às 13h1xZ–13h2xZ, DA EXECUÇÃO SEGUINTE À QUE REMEDIU O `gov.br` — O PEDIDO SEGUE IGUAL, E AGORA OS TRÊS DOMÍNIOS ESTÃO FECHADOS NAS **DUAS** PORTAS, COMO O MERCADO LIVRE JÁ ESTAVA.**

O acréscimo de 23/11 acima fechou a porta do navegador **no Mercado Livre** e deixou, sem dizer, uma assimetria de pé: os **três domínios de varejo** deste pedido só tinham sido medidos por `curl`, em 29/10 e em 23/11. **O navegador nunca havia sido tentado neles.** É a mesma lacuna que a execução das 10h2xZ de hoje achou no `gov.br` — parede de 27 dias medida por uma porta só — e ela é remedida aqui pelo mesmo motivo: a **20.3** diz que causa de impossibilidade envelhece, e a **20.2** manda retestar bloqueio herdado antes de respeitá-lo.

**PORTA 1 — `curl`, três passadas (13h17:59Z, 13h18:08Z, 13h18:15Z):**

| host | 24/11/2026 | era em 23/11/2026 |
|---|---|---|
| `www.casasbahia.com.br` | `000` ×3 | `000` ×3 |
| `www.extra.com.br` | `000` ×3 | `000` ×3 |
| `www.magazineluiza.com.br` | `000` ×3 | `000` ×3 |
| `www.mercadolivre.com.br` | `403` ×3 | `403` ×3 |
| *controle* `rodametria.com.br` | **200** ×3 | 200 ×3 |
| *controle* `aquametria.com.br` · `robometria.com.br` | **200** ×3 cada | 200 ×3 |

**9 recusas contra 12 controles verdes.** E um controle NOVO que vale a linha, porque ele responde a objeção que este despacho nunca pôde responder: **`example.com` também devolve `000` nas três passadas.** O domínio mais neutro da internet é recusado igual aos três do varejo — logo `000` aqui é **política da lista de domínios permitidos**, e não queda do site nem instabilidade do túnel. A lista é uma lista de permissões estreita, e é por isso que o gesto pedido no topo deste despacho é o único caminho.

**PORTA 2 — O NAVEGADOR, E ESTA É A MEDIÇÃO NOVA** (Chromium do Playwright por `createRequire`, locale `pt-BR`, `domcontentloaded`, 45 s, 13h18:53Z):

| host | veredito do navegador |
|---|---|
| `www.casasbahia.com.br` | `net::ERR_TUNNEL_CONNECTION_FAILED` |
| `www.extra.com.br` | `net::ERR_TUNNEL_CONNECTION_FAILED` |
| `www.magazineluiza.com.br` | `net::ERR_TUNNEL_CONNECTION_FAILED` |
| `www.mercadolivre.com.br` | **HTTP 403**, `<title>` vazio — repete 23/11 |
| *controle* `rodametria.com.br` | **HTTP 200**, `<title>Rodametria — os três números antes de comprar um elétrico</title>` |

**O que isso DECIDE, e é a mesma frase que o `gov.br` ganhou hoje de manhã:** `ERR_TUNNEL_CONNECTION_FAILED` é o **egresso**, não o site. Então nos três domínios de varejo **não falta sessão, não há captcha e não há anti-robô a contornar** — o que separa esta nuvem da ficha da Casas Bahia é um campo de configuração, e nada mais. O controle abriu com `<title>` de verdade **na mesma passada e no mesmo navegador**, que é o que impede ler isto como navegador quebrado.

**A CONTA DA ESCADA, agora sem nenhuma porta por medir:** nível 4 **vazio por estrutura**; nível 5 **recusado nas duas portas** nos três domínios de varejo grande; ficha de marketplace **recusada nas duas portas** (23/11). Os quatro campos — `potencia_nominal_w`, `velocidade_max_kmh`, `acelerador` e `carga_max_kg` — não têm caminho de coleta desta nuvem, e **a F1 e a F3 não ganham profundidade por trabalho, só por abertura.** Isto não é pessimismo novo: é a frase de 23/11 com a última hipótese dela fechada. **Quem for tentar de novo tenta outra coisa, não o navegador no varejo.**

**O que NÃO está bloqueado, para ninguém parar o bloco por isto:** a leitura por **BUSCA** funciona e foi por ela que tudo acima foi medido — é o degrau que a jornadafly nomeou em 27/10 (*"o egresso não trava a coleta inteira; o que ele trava é a leitura direta, que é a PREFERIDA"*). O bloco 3e **pode andar** colhendo por busca, com a procedência que a busca permite; o que os três domínios destravam é a leitura **direta** da ficha, que é a que o nível 5 exige para atribuir campo técnico à loja.


### prioridade NORMAL — A AQUAMETRIA NÃO TEM NENHUM DOS DOIS INSTRUMENTOS DA SEÇÃO 29, E A ROBOMETRIA ACABOU DE PAGAR QUATRO DIAS FORA DO AR POR ESSA MESMA FALTA (02/11/2026)

Aberto em 02/11/2026 pela Fundação, no fecho do despacho ALTA da robometria. **Não é hipótese: é a
conta de um defeito que acabou de acontecer, contada nas ilhas que ainda estão expostas a ele.**

**O QUE A QUEDA DE 30/10 ENSINOU.** A robometria ficou **quatro dias** com a home em 200 e todo o
resto em 404, e as duas razões foram de **instrumento**, não de causa: (1) a casca dela não tinha a
rota `?rest_route=/<ilha>/v1/rotas&token=<token>&reparar=1` que a **29.3** manda *"a casca de TODA
ilha"* servir desde **24/09/2026** — por isso o despacho da ronda escreveu "não é consertável pelo
repositório", frase que era verdadeira sobre aquela ilha e falsa sobre o Arquipélago; e (2) o
`conferir-no-ar.py` dela não media **nenhuma** das três URLs da **29.2** nem o 404 que tem de ser
404 — por isso ninguém acusou. Os dois nasceram em 02/11, e o defeito que ficou quatro dias de pé
caiu em **dois minutos** depois disso.

**A VARREDURA DO REPOSITÓRIO, feita no mesmo fecho — um comando por ilha, zero rede:**

| ilha | no ar? | rota de reparo (29.3) | porta de entrada no `conferir-no-ar.py` (29.2) |
|---|---|---|---|
| clubedomosaico | sim | **SIM** | **SIM** |
| robometria | sim | **SIM** (nasceu em 02/11) | **SIM** (nasceu em 02/11) |
| **aquametria** | **sim** | **NÃO** | **NÃO** |
| rodametria | sim | **NÃO** | SIM |
| ohmetria | não | NÃO | NÃO |
| jornadafly | não | NÃO | NÃO |
| **`ilhas/_modelo/`** | — | **NÃO** | **NÃO** |

**A AQUAMETRIA É O ITEM CARO DESTA LISTA, e por três motivos somados.** Ela é a ilha mais madura do
Arquipélago — **52 URLs publicadas, 50 indexadas, a ÚNICA com `piso: atingido`**, no ar desde
06/09/2026 —, ela **não tem nenhum dos dois instrumentos**, e o domínio dela mora na **mesma conta de
cPanel** (`/home3/rapha921/`) cujos dois outros domínios já caíram com esta assinatura **quatro
vezes**. Se a porta dela cair, a ilha mais valiosa do Arquipélago sai do índice **em silêncio** e
**ninguém consegue repará-la daqui** — exatamente o que acabou de custar quatro dias na robometria,
numa ilha que vale menos.

**MEDIDO AGORA, ÀS 10h4xZ DE 02/11/2026, para este despacho não ser lido como alarme:** as três
portas estão **verdes nas três ilhas no ar**, em DUAS leituras com quebra de cache — `aquametria`,
`clubedomosaico` e `rodametria` com `/`, `/robots.txt`, `/wp-sitemap.xml` e `/wp-json/` os quatro em
**200**. **Nada está caído hoje.** É por isso que este despacho é NORMAL e não ALTA: o que falta é o
instrumento, não o conserto.

**E O `ilhas/_modelo/` TAMBÉM NÃO TEM NENHUM DOS DOIS**, o que significa que **toda ilha nova nasce
com esta dívida** — é a mesma família das dívidas de molde que o Pente Fino vem achando (campo que o
molde tem e a ilha não herdou), com o sinal invertido e um andar a mais: aqui o molde é que está
incompleto, e o que ele não entrega é o **instrumento de conserto**, cuja ausência só se manifesta no
dia da queda, quando já é tarde.

**O QUE É TRABALHO DA FUNDAÇÃO, e é portar e não inventar:** o modelo da rota está em
`ilhas/clubedomosaico/snippets/clubedomosaico-casca.php`, seção 6, e a porta de entrada da 29.2 está
no `item 0` de `ilhas/robometria/ferramentas/conferir-no-ar.py`. Quem portar troca o nome da ilha, o
nome da rota e o token, e nada mais. **Ordem por risco, não por rotação:** (1) **aquametria** — no ar,
mais a perder, sem os dois; (2) **rodametria** — no ar, tem a porta e não tem o reparo; (3)
**`ilhas/_modelo/`**, para a dívida parar de nascer; (4) ohmetria e jornadafly, que não servem página
e por isso não têm porta para cair.

**Pronto quando:** as quatro ilhas no ar responderem ao diagnóstico da 29.3 com `tem_wordpress: true`
pela rota própria de cada uma, e o `conferir-no-ar.py` de cada uma medir as três URLs da 29.2 com
content-type mais o 404 que tem de ser 404 — conferido no ar, pela 18.4, em cada ilha.

**O que este despacho NÃO é:** não é o chamado da HostGator, que é da prioridade ALTA mais abaixo e é
do Raphael. Lá se procura **a causa**; aqui se guarda **o instrumento**. Os dois são necessários, e o
instrumento é o único dos dois que a fábrica controla.

> **A METADE DA RODAMETRIA — o item (2) da ordem acima — ESTÁ FECHADA EM 03/11/2026.** A rota da 29.3
> nasceu na casca daquela ilha (versão 1.7.0, seção 12), com `ferramentas/teste-rotas.php` no chão e a
> leitura da rota **sem o token** dentro do `conferir-no-ar.py` dela. O "pronto quando" acima pede
> `tem_wordpress: true` **pela rota própria**, e essa metade **não foi conferida e não podia ser**: o
> token do Sync daquela ilha não está no repositório e não deve estar (está escrito no `PROMPT.md`
> dela). O que **foi** conferido no ar, sem o token: a rota presente no índice de rotas do WordPress,
> **401** sem token e **401** com token errado trazendo o código `rodametria_rotas_token_invalido` —
> que só sai depois de a casca achar a fonte do token **e** rodar o `hash_equals`, e é por isso que ele
> é a prova de que a parede está viva em vez de ser um portão morto. **Quem tiver o token fecha a
> última afirmação com um GET.** Seguem abertas a **aquametria** (item 1, as duas faltas) e o
> **`ilhas/_modelo/`** (item 3).


### prioridade NORMAL — CINCO PÁGINAS DA LOJA DA CLUBEDOMOSAICO SÃO O MESMO ORATÓRIO, COM A MESMA DESCRIÇÃO, E ISSO É DECISÃO DA ARTESÃ E NÃO CONSERTO DE CÓDIGO

12/11/2026 às 10h4xZ — **RAPHAEL** — Achado pelo `conferir-no-ar.py` desta ilha, na passada que fechou o
despacho ALTA da porta: **530 afirmações, 1 falha**, e a falha é *"[description] nenhuma se repete entre
páginas"*. As duas páginas acusadas são `/loja/oratorio-em-mosaico-com-a-imagem-da-nossa-senhora-aparecida-2/`
e `.../-3/`.

**E A VARREDURA ACHOU CINCO, não duas.** Lidas no ar, as `<meta name="description">` saem assim:

| URL | description (início) |
|---|---|
| `/loja/oratorio-com-a-imagem-da-nossa-senhora-aparecida/` | "Oratório com a imagem da Nossa Senhora Aparecida, peça de mosaico fe…" |
| `/loja/oratorio-com-a-imagem-da-nossa-senhora-aparecida-2/` | **idêntica à de cima** |
| `/loja/oratorio-em-mosaico-com-a-imagem-da-nossa-senhora-aparecida/` | "Oratório em mosaico com a imagem da Nossa Senhora Aparecida, peça de…" |
| `/loja/oratorio-em-mosaico-com-a-imagem-da-nossa-senhora-aparecida-2/` | **idêntica à de cima** |
| `/loja/oratorio-em-mosaico-com-a-imagem-da-nossa-senhora-aparecida-3/` | **idêntica à de cima** |

A loja serve **17 peças publicadas** (`/wp-json/clubedomosaico/v1/loja`, medido hoje). **Cinco delas, quase
um terço, são o mesmo oratório** — os sufixos `-2` e `-3` são o que o WordPress faz quando um título é
cadastrado de novo.

**NÃO CONSERTEI, e são três motivos independentes:** (a) **não é defeito de código** — a `description` é
gerada do título da peça, e gerar a mesma frase para o mesmo título é o comportamento certo; o que está
duplicado é o **catálogo**; (b) apagar ou juntar páginas da artesã é **escolher entre duas opções
defensáveis** (ela pode ter cinco oratórios de verdade, com fotos diferentes), e a **19.2** manda despachar
isso; (c) as cinco URLs **estão no índice** e mexer em URL que já tem impressão é a **12.1**.

**O CUSTO, dito sem drama:** cinco páginas disputando a mesma consulta é canibalização — o Google escolhe
uma e as outras diluem. Não quebra nada hoje; é posição que não se ganha.

**pronto quando:** a artesã (ou você) disser, para o grupo dos cinco, **quais são peças distintas** — e
essas ganham título e descrição próprios, com o que as diferencia — e **quais são cadastro repetido** — e
essas saem com `301` para a que fica, nunca apagadas sem redirecionamento, porque três delas já têm
endereço conhecido pelo Google. A Fundação executa os `301` e os títulos depois dessa frase; antes dela,
não há o que executar.

### prioridade NORMAL — o MODELO da 29.3 devolve o retrato VELHO depois do reparo, e as DUAS ilhas que servem a rota estão com ele

03/11/2026 — FUNDAÇÃO — Achado na rodametria, **no chão e antes do ar**, pelo portão
`ferramentas/teste-rotas.php` que nasceu junto com a rota dela. Está aqui, e não no `PROMPT.md`
daquelas ilhas, porque a **seção 3** proíbe editar arquivo de ilha que a execução não reservou — o
conserto é de quem reservar cada uma. É a mesma forma do despacho do `realpath('')` de 15/09.

**O DEFEITO, e ele é de uma linha que não existe.** As funções de `stat` do PHP — `file_exists()`,
`filesize()`, `filemtime()`, `is_readable()`, `is_writable()` — são **cacheadas dentro da
requisição**. `file_get_contents()` não é. O `<ilha>_casca_reparar_rotas()` do modelo tira o retrato,
roda `flush_rewrite_rules( true )` (que reescreve o `.htaccess`) e tira o retrato **de novo, na mesma
requisição**. Sem `clearstatcache()`, o segundo retrato lê o cache do primeiro:

- `bytes` e `mtime` do "depois" são os do "antes" — e o antes/depois que a **29.4** existe para
  oferecer (*"devolve o antes e o depois para quem pediu comparar"*) passa a comparar um retrato
  com ele mesmo;
- e o campo `reparado` é calculado **sobre `existe`**, então o caso em que o arquivo **não existia** e
  o reparo o criou sai com `reparado: false` — **a rota diz que não consertou a porta depois de
  consertá-la**.

**É REPROVAÇÃO FALSA, que é a pior das duas**, e a **20.5** já escreveu o porquê com todas as letras:
*"portão que reprova página certa é o caminho mais curto para alguém passar a ignorá-lo"*. Pior ainda
no uso real: quem lê `reparado: false` numa ilha caída conclui, pela própria **29.4**, que o arquivo
foi gravado e o `AllowOverride` está desligado — ou seja, **abre chamado na HostGator por um defeito
que o reparo já desfez**.

**NÃO É LEITURA DE CÓDIGO: FOI MEDIDO.** A afirmação que exige `antes.bytes < depois.bytes` reprovou na
primeira passada do portão novo, com o reparo tendo escrito o bloco `# BEGIN WordPress` de verdade no
`.htaccess` fabricado. Com `clearstatcache( true, $arquivo )` no topo do diagnóstico, 39 afirmações
mais 40 no processo filho passaram, e a mutação que retira a linha **reprova**.

**A VARREDURA — um `grep` por ilha, zero rede, feita em 03/11/2026:**

| ilha | serve a rota da 29.3? | tem `clearstatcache`? |
|---|---|---|
| clubedomosaico | **SIM**, desde 24/09/2026 | **NÃO** |
| robometria | **SIM**, desde 02/11/2026 | **NÃO** |
| rodametria | SIM, desde 03/11/2026 | **SIM** (nasceu com ela) |

**O que fazer, e é uma linha, na primeira execução que reservar cada uma:** no topo de
`cdm_casca_diagnostico_rotas()` (em `ilhas/clubedomosaico/snippets/clubedomosaico-casca.php`) e de
`robometria_casca_diagnostico_rotas()` (em `ilhas/robometria/snippets/robometria-casca.php`), logo
depois de o caminho do arquivo ser montado:

```php
clearstatcache( true, $arquivo );
```

**E a metade que importa mais que a linha:** copiar o portão junto, senão a linha é retirada no
primeiro dia em que alguém a achar redundante — foi exatamente a lição do despacho do `realpath('')`.
`ilhas/rodametria/ferramentas/teste-rotas.php` está pronto para copiar e não depende de nada desta
ilha além dos nomes: ele fabrica o `.htaccess` das quedas (bloco único `NFD EPC`), prova que o
**segredo do servidor não sai** na resposta (29.3), separa o ramo "com ferramentas de admin" do "sem"
em **dois processos** — porque `function_exists()` não se desfaz — e cobra quatro mutações da casca de
verdade.

**POR QUE NORMAL E NÃO ALTA:** nada está caído hoje, e o defeito só aparece **no instante do reparo**,
que é justamente o instante em que ninguém tem paciência para desconfiar do instrumento. É risco
guardado, não sangramento — a mesma classificação, pelo mesmo motivo, do despacho do `realpath('')`.

**Pronto quando:** as duas ilhas tiverem a linha e o portão rodando verde dentro da `bancada.py` de
cada uma, registrado no `REGISTRO.md` da própria ilha.

> **A METADE DA CLUBEDOMOSAICO ESTÁ FECHADA EM 12/11/2026, às 10h4xZ, pela execução da Fundação que
> reservou a ilha para o despacho ALTA da porta. Segue aberta a metade da ROBOMETRIA.**
>
> **E ELA FOI REMEDIDA EM VEZ DE COPIADA, o que é a parte que vale.** Esta execução não tinha lido este
> despacho quando achou o defeito: ela estava escrevendo a cura da porta (item 1 do despacho de classe
> de 11/11, hoje a exceção nomeada da **29.4**), e a primeira afirmação do portão novo que tirou **dois
> retratos na mesma requisição** reprovou com `255 bytes` ao lado de `[NFD EPC, WordPress]` — tamanho de
> porta caída e conteúdo de porta de pé no mesmo retrato. **O diagnóstico dos dois lados chegou ao mesmo
> arquivo e à mesma linha**, o que é a melhor notícia que um despacho de risco guardado pode receber:
> ele não dependia de ninguém o ter lido.
>
> **O QUE FOI FEITO:** `clearstatcache( true, $arquivo );` no topo de `cdm_casca_diagnostico_rotas()`
> (casca **1.26.0**, revisão 94 no ar e conferida pelo portão da 20.4), com o comentário nomeando o
> mundo medido. **E O PORTÃO FOI JUNTO**, que é o que este despacho diz importar mais que a linha:
> `ilhas/clubedomosaico/ferramentas/teste-cura-da-porta.php`, **53 afirmações em onze mundos**, com
> **a mutação que retira a linha reprovando de verdade, em processo filho** — e reprovando *na*
> afirmação do cache de `stat`, não por acidente em outra.
>
> **O `teste-rotas.php` da rodametria NÃO foi copiado linha a linha, e o motivo está escrito:** metade
> dele mede a parede do token com **três códigos de erro distintos**, que existem lá porque a fonte do
> token daquela casca era herdada e não conferida no chão. A desta ilha é conferida, e o
> `permission_callback` daqui devolve `bool`. O que foi copiado é **o que ele mede**, com as réguas
> desta casca: o segredo do servidor que não sai no JSON (29.3, com linha-segredo fabricada), o mundo
> medido das quedas reprovando (`tem_wordpress: false` no `.htaccess` de bloco único `NFD EPC`), o
> antes e o depois **diferentes**, o ramo "sem as ferramentas de admin" **em processo separado** (porque
> `function_exists()` não se desfaz), e o arquivo que não existia e que o reparo criou — que é o caso
> que este despacho nomeia como **reprovação falsa**, a que faz alguém abrir chamado na HostGator por um
> defeito que o reparo já desfez.


### ~~prioridade NORMAL — a rodametria é a única ilha no ar SEM função de purga de cache do hospedeiro~~ — **FECHADO EM 03/11/2026 às 13h4xZ, CONFERIDO NO AR PELA 18.4**

03/11/2026 — FUNDAÇÃO — Medido na própria ilha reservada, em 03/11/2026, ao portar a rota da 29.3 — e
**não consertado de propósito**, o que é a parte desta linha que vale ser lida.

**O NÚMERO:** `grep -c purgar_cache` nas cascas das quatro ilhas no ar — clubedomosaico, robometria e
aquametria **têm**; a rodametria **não tem**, e a palavra "purga" não aparece uma vez no `REGISTRO.md`
nem no `ESTADO.md` dela, nos sete dias de vida da ilha.

**ONDE ISSO CUSTA, e é medido e não suposto.** O reparo da 29.3 das irmãs chama a purga **depois** do
`flush`, e a razão está escrita no código delas: *"o defeito que trouxe esta função foi lido, por
dias, através de página servida de cache: sem a purga, a primeira medição depois do reparo mediria a
cópia velha e diria que não funcionou"*. Na rodametria a chamada entrou **guardada por
`function_exists`** e hoje é no-op, com a consequência dita no retrato — o campo
`tem_purga_de_cache: false` sai na resposta da rota, em vez de a falta ficar invisível.

**POR QUE NÃO FOI CONSERTADO NESTE BLOCO, e isto é decisão:** purga que apaga arquivo em disco é
exatamente a função que entrou no Arquipélago com a armadilha do `realpath('')` — `realpath('')` não
devolve `false`, devolve o diretório de trabalho atual, e numa passada o portão daquela função **apagou
117 arquivos** da aquametria. Portar isso de carona, no fim de um bloco que já mexeu na porta de
entrada do site, é como o defeito nasce. **Ela tem de entrar com o portão da aquametria ao lado**
(`ferramentas/teste-purga-cache.php` e `ferramentas/mutacoes-purga-cache.py`, 21 afirmações e 8
baterias), e isso é bloco, não carona.

**Pronto quando:** a rodametria tiver `rodametria_casca_purgar_cache()` com a recusa do caminho vazio
**antes** da comparação de `realpath`, mais os dois portões copiados da aquametria rodando verdes na
`bancada.py` dela — e o `tem_purga_de_cache` do diagnóstico da 29.3 passando a sair `true` no ar.

> **FECHADO EM 03/11/2026 às 13h4xZ, pela execução da Fundação das 13h21Z, com o "pronto quando"
> medido item por item (18.4):**
>
> - `rodametria_casca_purgar_cache()` e `rodametria_casca_esvaziar_pasta()` existem, na **seção 13**
>   de `ilhas/rodametria/snippets/rodametria-casca.php`, e a recusa do caminho vazio é a **primeira
>   linha** da segunda — **antes** de qualquer `realpath`, que é o que o despacho pedia com todas as
>   letras.
> - Os dois portões entraram: `ferramentas/teste-purga-cache.php` (**21 afirmações, 0 falha**) e
>   `ferramentas/mutacoes-purga-cache.py` (**8 baterias, todas decidindo certo, ZERO inertes** — o
>   mundo intacto passa e as **7** mutações reprovam, cada uma **pela afirmação declarada**). Eles
>   entraram na `bancada.py` **pela convenção de nome**, sem ninguém os listar: **25 portões sem
>   rede** contra os 23 de antes, **0 falha**.
> - **No ar:** casca **1.8.0**, revisão **31**, aplicada às **13:40:42Z**. As **5 linhas de item** da
>   revisão 31 lidas uma por uma, todas dizendo `ok`, contra o `5 aplicado(s)` que a própria linha de
>   fecho declara (20.4 e 20.8). `conferir-no-ar.py`: **454 afirmações, 0 falha**.
>
> **E O "PRONTO QUANDO" DESTE DESPACHO NÃO ERA CONFERÍVEL DESTA NUVEM, que é o achado de método da
> passada.** Ele pedia `tem_purga_de_cache: true` no **diagnóstico da 29.3** — e aquele retrato exige
> o **token do Sync**, que não está no repositório e não deve estar. Critério de pronto que só quem
> tem o token pode ler é critério que **ninguém mede**, e a 18.4 manda o contrário: o despacho morre
> quando é **verificado**. O conserto foi uma linha: a casca passou a servir o **mesmo booleano** no
> `/casca`, que é **público** — booleano sobre a existência de uma função desta ilha não é segredo do
> servidor, que é o que a 29.3 manda não vazar —, e `conferir-no-ar.py` ganhou a afirmação
> correspondente. **Medido às 13h4xZ: `tem_purga_de_cache: true`, `versao_casca: 1.8.0`.**
>
> **E ele não é redundante com a versão do snippet da 20.7:** a versão diz **qual byte** o WordPress
> carregou; este campo diz que a **função existe no processo**. A chamada dentro do reparo da 29.3 é
> guardada por `function_exists`, então é esta pergunta — e não a versão — que decide se o reparo vai
> purgar. É a 20.7 ao contrário: lá a **ausência** do `id` acusa snippet morto; aqui a **presença** do
> booleano prova a função viva.


### prioridade NORMAL — as TRÊS ETIQUETAS do Mercado Livre da rodametria, para os 5 produtos que a Shopee mediu em ZERO

28/10/2026 às 19h3xZ — RAPHAEL (um gesto no painel de afiliado do Mercado Livre) — Medido pela execução da Fundação que entregou o piso de compra da rodametria.

**O QUE FAZER:** criar no painel de Afiliados do Mercado Livre as três etiquetas que o `PROMPT.md` da rodametria já nomeia e que ainda não existem — `rodametriaf1`, `rodametriaf2`, `rodametriaf3`.

**POR QUE ISTO NASCEU AGORA, e o número é o motivo.** O bloco do piso mediu os 17 registros não excluídos do banco na Open API da Shopee, degrau por degrau da escada de palavra-chave. **Cinco produtos percorreram a escada inteira e a loja devolveu ZERO em todos os degraus** — `MAXSHOT V1`, `MAXSHOT V1SPRO`, `PLAYBIK`, `Honeywhale H3` e `Haixia` (scooter 1.000 W 60 V 20 Ah). Não é chave mal escrita: é a Shopee **não ter** esses produtos. A ficha desta ilha (`bussola/oportunidades/rodametria.md`) e o `PROMPT.md` já decidiram o que fazer nesse caso — *"scooter, moto e bicicleta elétrica entram com link do Mercado Livre como bônus, **só para o que a Shopee não vende**"* —, e essa porta hoje está fechada porque a etiqueta não existe.

**O QUE ISTO DESTRAVA, dito sem aumentar:** a possibilidade de esses cinco registros terem porta de compra um dia. **Não destrava a geração dos links**, e isso é importante para ninguém se enganar: pela **25.6**, o gerador do Mercado Livre tem reCAPTCHA e não responde a clique de script — link novo de ML continua sendo **clique do Raphael**, um por um. Por isso isto é **NORMAL e não ALTA**, e por isso **nada nesta ilha fica esperando este despacho**: a **25.2** é explícita em que nenhum degrau que exige clique humano vira plano, e os cinco registros seguem `rascunho` com a causa medida escrita em `afiliado.motivo_sem_url_busca`.

**O QUE NÃO É PEDIDO AQUI:** nenhum link. Só as três etiquetas, que são o pré-requisito de qualquer link futuro e custam um gesto só, uma vez, para a ilha inteira.

**PRONTO QUANDO:** as três etiquetas existirem no painel e o nome exato de cada uma estiver escrito no `PROMPT.md` da rodametria (ou aqui, embaixo deste despacho) — a execução seguinte que precisar delas lê o nome do repositório, nunca o adivinha.

---

### prioridade NORMAL — a CAMADA MUNICIPAL da F1 é dado de banco, e os quatro domínios de prefeitura que a sustentariam estão recusados pelo egresso

> **PONTEIRO ACRESCENTADO ÀS 19h1xZ DE 05/11/2026: ESTE DESPACHO E O ALTA DO `gov.br` SÃO O MESMO PEDIDO, E ELE É UMA LINHA.** Medido nesta data: a parede é o **domínio** `.gov.br` e não os hosts — um PDF da Resolução 996/2023 hospedado em `araras.sp.gov.br`, host completamente diferente dos cinco federais, cai na **mesma** recusa. O curinga `*.gov.br` que este despacho já pedia fecha **os dois** (e mais essa porta nova). Quem atender um atende o outro; quem fechar um confere o outro na mesma passada.

> **REMEDIDO EM 29/10/2026 às 11hxxZ pela execução da Fundação que pôs a casca e a F2 da
> rodametria no ar, e NADA MUDOU AQUI: segue aberto.** As três passadas da 20.2 deram `000`
> nos quatro domínios de prefeitura, nos dois periódicos que publicam o consumo de patinete
> (`stdjet.scienceandtechnology.com.vn`, `et.vnuhcmjournal.com.vn`), no repositório da tese
> (`dspace.ups.edu.ec`) e nos cinco domínios oficiais da Resolução Contran. **O controle é o
> que torna a medição informação e não palpite:** `rodametria.com.br` e `aquametria.com.br`
> responderam **200** na mesma passada — e `rodametria.com.br` respondia `000` ontem. Ou
> seja: o egresso desta ilha abriu, e **nenhum destes domínios entrou junto**. O pedido
> continua sendo o mesmo, com a mesma forma, e não é mais barato hoje do que era ontem.

28/10/2026 às 16h3xZ — RAPHAEL (duas linhas na lista de rede, ou quatro leituras no Chrome) — Medido pela execução da Fundação que entregou o bloco 3 da rodametria (modelo do banco).

**POR QUE ISTO NASCEU NESTE BLOCO.** A especificação do bloco 2 decidiu, na seção 1.1, que a F1 tem **quatro** entradas e que a quarta (`municipio`) tem **três** estados de saída: vazio → ressalva genérica; preenchido e **conhecido pelo banco** → o limite daquele município; preenchido e desconhecido → ressalva genérica dizendo que ele não está no banco. O estado do meio exige um **banco de municípios**, que a lista do bloco 3 no `PROMPT.md` não pedia — ela é anterior à especificação. A entidade `MUNICIPIO` nasceu agora, em `ilhas/rodametria/dados/municipios.json`, com os quatro municípios que o bloco 1 colheu.

**OS QUATRO SÃO `pendente`, E A CAUSA ESTÁ MEDIDA.** O nível 3 da escada de fontes do esquema (`ato-municipal-lido-no-municipio`) exige o decreto, a lei ou o folheto **lido no domínio .gov.br do município**, porque matéria sobre o ato não é o ato — e aqui isso não é purismo: o achado A1 do bloco 1 é justamente que os **350 W / 25 km/h do Rio** aparecem em matéria **como se fossem regra nacional**, e a camada 2 existe para desfazer essa confusão. Repetir a confusão com a fonte da confusão seria a ilha publicando o defeito que ela diagnosticou.

Pela **20.3** (quem escreve a regra que exige a fonte é quem confere se a fonte está liberada), esta execução mediu os quatro domínios, às 16h3xZ, nas três passadas que a **20.2** manda:

```
www.campinas.sp.gov.br      000  000  000
www.rio.rj.gov.br           000  000  000
www.joinville.sc.gov.br     000  000  000
www.sjc.sp.gov.br           000  000  000
rodametria.com.br           200  200  200   (controle)
aquametria.com.br           200  200  200   (controle)
```

**12 medições de bloqueio contra 6 de controle verde, zero intermitência**, com o egresso respondendo `connect_rejected` — recusa de política, não queda de host. **É a mesma parede do despacho ALTA de 28/10:** `gov.br`, `in.gov.br`, `planalto.gov.br`, `contran.gov.br` e `lex.com.br`. O que esta ilha não alcança não é um site: é o domínio `.gov.br`.

**O PEDIDO, nas duas formas que servem.** Qualquer uma destrava; a segunda vale a passada do mesmo jeito se a primeira demorar.

(a) Acrescentar à lista "Domínios permitidos" dos ambientes de nuvem (`claude.ai/code` → seletor de ambiente → Nuvem → engrenagem) — e note que isto cobre **os dois despachos de hoje** de uma vez:

```
*.gov.br
```

(b) Ou abrir no Chrome o ato de cada município e colar em `ilhas/rodametria/dados/municipios.json`, por município: o **nome do ato** (decreto, lei ou portaria, com número e ano), o **limite de velocidade** e/ou de **potência** que ele fixa para patinete e bicicleta elétrica, a **URL** e a **data da leitura**. Os quatro: Campinas (o bloco 1 registra 20 km/h regulamentado, sem nomear o ato), Rio de Janeiro (350 W / 25 km/h, hoje atribuídos por `tupi.fm`, nível 7), Joinville e São José dos Campos (os dois publicam folheto próprio, e o que o bloco 1 viu no de Joinville cita o limite **nacional**, não um limite local).

**O QUE ISTO DESTRAVA, e é menor que a F1 e não é cosmético.** Com um município `publicavel`, a camada 2 da F1 passa a ter as três saídas que a especificação prevê. **Hoje ela tem duas, e as duas imprimem a mesma frase genérica** — a ferramenta fica certa e incompleta exatamente onde o bloco 1 mediu que o mercado erra. Não trava o desembarque da F2 nem da F3, e não é o que trava a F1 (isso é o limiar legal, no despacho ALTA). **É por isso que é NORMAL:** ela completa a resposta, não a libera.

**PRONTO QUANDO:** `ilhas/rodametria/dados/municipios.json` tiver pelo menos um registro com `status: publicavel`, com fonte de nível 3, e `python3 ferramentas/validar-banco.py` continuar aprovando — ele já cobra que `publicavel` exija nível 3 ou melhor e que município publicável declare pelo menos um dos dois limites. A bateria `ferramentas/mutacoes-banco.py` tem os dois casos que provam essas duas travas.

### prioridade NORMAL — a F2 da ilha em foco vai ao ar sem o número que a tornaria completa, e as DUAS fontes que o publicam não resolvem nesta nuvem

> **REMEDIDO EM 29/10/2026 às 11hxxZ pela execução da Fundação que pôs a casca e a F2 da
> rodametria no ar, e NADA MUDOU AQUI: segue aberto.** As três passadas da 20.2 deram `000`
> nos quatro domínios de prefeitura, nos dois periódicos que publicam o consumo de patinete
> (`stdjet.scienceandtechnology.com.vn`, `et.vnuhcmjournal.com.vn`), no repositório da tese
> (`dspace.ups.edu.ec`) e nos cinco domínios oficiais da Resolução Contran. **O controle é o
> que torna a medição informação e não palpite:** `rodametria.com.br` e `aquametria.com.br`
> responderam **200** na mesma passada — e `rodametria.com.br` respondia `000` ontem. Ou
> seja: o egresso desta ilha abriu, e **nenhum destes domínios entrou junto**. O pedido
> continua sendo o mesmo, com a mesma forma, e não é mais barato hoje do que era ontem.

28/10/2026 às 13h3xZ — RAPHAEL (uma leitura no Chrome, ou duas linhas na lista de rede) — Medido pela execução da Fundação que entregou o bloco 2 da rodametria.

**O PEDIDO, nas duas formas que servem.** Qualquer uma destrava; a segunda vale a passada do mesmo jeito se a primeira demorar.

(a) Acrescentar à lista "Domínios permitidos" dos ambientes de nuvem (`claude.ai/code` → seletor de ambiente → Nuvem → engrenagem):

```
stdjet.scienceandtechnology.com.vn
et.vnuhcmjournal.com.vn
dspace.ups.edu.ec
```

(b) Ou abrir no Chrome o artigo em `https://stdjet.scienceandtechnology.com.vn/index.php/stdjet/article/view/1065` e colar em `ilhas/rodametria/dados/` o **consumo medido em Wh/km** do patinete elétrico com **autoria, instituição, ano, método de medição, peso do condutor e tipo de percurso**, mais a URL e a data da leitura.

**O QUE ISTO DESTRAVA, e ele é pequeno de propósito — não é a F1.** A constante `consumo-absoluto-wh-por-km-patinete` em `ilhas/rodametria/dados/constantes.json`, hoje `pendente`. Com ela, a F2 passa a devolver **km absoluto a partir de V e Ah**, sem depender de a pessoa informar a autonomia declarada no anúncio. **Sem ela a F2 vai ao ar de qualquer jeito** — pela conta reduzida da seção 2.2 de `dados/especificacao-calculadoras.md`: `Wh = V × Ah` é identidade e não precisa de fonte, e a faixa sai degradando a autonomia **declarada** pelo fator de relevo, que já é constante publicável. **Por isso é NORMAL e não ALTA:** ela melhora a ferramenta, não a libera.

**MEDIDO ÀS 13h2xZ–13h3xZ DE 28/10/2026:**

```
stdjet.scienceandtechnology.com.vn  → getaddrinfo ENOTFOUND
dspace.ups.edu.ec                   → getaddrinfo ENOTFOUND
```

Com `rodametria.com.br` em **200** na mesma janela, o que separa recusa de host de queda de túnel.

**POR QUE OS TRÊS DOMÍNIOS E NÃO UM.** Os dois primeiros publicam a **única** medição de consumo de **patinete** achada (≈ 20 Wh/km, faixa de 18,1 a 20,1, em mais de 4.000 km rodados e 70 ciclos de carga) — e a busca **não** confirmou autoria nem equipamento, que é justamente o que falta para ela ser publicável. O terceiro, `dspace.ups.edu.ec`, publica a tese da UPS Quito de 2025 que **já virou duas constantes publicáveis** desta ilha (o fator de relevo de 2,37 e a calibração de 49,7%), lidas **por busca** e não na fonte: liberá-lo sobe o nível das duas do elo fraco para leitura direta, e é o mais barato dos três.

**E ELE NASCE DE UMA ERRATA, que é o motivo de o pedido existir.** O bloco 1 entregou à F2 os números de **41,29 e 97,74 Wh/km** como "a régua do relevo", e calculou com eles sobre uma bateria de 1.200 Wh. A coleta limpa do bloco 2 achou o registro do estudo: é uma **moto elétrica** de **60 V e 30 Ah (1.800 Wh)**, não bicicleta nem patinete. Wh/km absoluto não atravessa classe de veículo; só a **razão** atravessa. **A ilha ficou sem número absoluto de consumo porque o que ela tinha era de outro veículo** — e é esse buraco que este despacho fecha.

**Pronto quando:** a constante `consumo-absoluto-wh-por-km-patinete` sair de `pendente`, com `valor`, `url`, `verificado_em` e o método de medição escritos, **ou** os três domínios devolverem 200 desta nuvem.

---

### prioridade ALTA — a ilha EM FOCO tem como produto a CATEGORIA LEGAL, e o único texto que a decide é negado pelo egresso: o bloco 2 pode ser especificado inteiro, mas não pode ser FECHADO desta nuvem

> **PONTEIRO ACRESCENTADO EM 24/11/2026 às 10h2xZ — A PAREDE FOI REMEDIDA NAS **DUAS** PORTAS DESTA
> NUVEM, E A SEGUNDA NUNCA HAVIA SIDO TENTADA NESTES DOMÍNIOS. NADA AQUI FECHA: o despacho continua
> ALTA, continua sendo do Raphael, e o pedido continua sendo as duas linhas do ponteiro de 16/11.**
>
> **POR QUE REMEDIR, e não é zelo:** a **20.2** manda retestar bloqueio herdado antes de respeitá-lo, a
> **20.3** diz que **causa de impossibilidade envelhece**, e a **33** registra a cicatriz de método que
> isto evita — *"a frase 'não havia navegador' foi escrita três vezes, por três rondas, e nenhuma delas
> perguntou ao ambiente"*. A última medição desta parede era de **13/11**, onze dias atrás, e estava
> sendo **lida como fato** no `ESTADO.md` da ilha.
>
> **PORTA 1 — `curl`, três passadas (20.2):** `www.gov.br`, `in.gov.br`, `www.planalto.gov.br`,
> `www.contran.gov.br` e `www.lex.com.br` em **`000` nas três** — **15 medições de recusa** —, com
> `rodametria.com.br` em **200 nas mesmas três** (3 controles verdes, zero intermitência). **`000` e não
> `403` quer dizer que os cinco não estão na lista de domínios permitidos do ambiente**, que é
> exatamente o que este despacho pede.
>
> **PORTA 2 — O NAVEGADOR DESTA NUVEM, E ESTA É A MEDIÇÃO NOVA.** Em 19 dias de despacho aberto a
> parede do `gov.br` só havia sido medida por `curl` e por `WebFetch`. O Chromium do Playwright
> (`createRequire`, `locale pt-BR`, `domcontentloaded`, 45 s) devolveu
> **`net::ERR_TUNNEL_CONNECTION_FAILED`** em `www.planalto.gov.br`, `www.gov.br/transportes/pt-br` e
> `www.lex.com.br`, com `rodametria.com.br` abrindo em **HTTP 200** e com `<title>` de verdade na mesma
> passada, no mesmo navegador. **A hipótese de que o navegador fosse outra porta está fechada por
> medição** — é a mesma forma do que a **33** fez com o Mercado Livre em 23/11, e a regra geral já está
> escrita lá: *"o navegador atravessa o MESMO egresso que o `curl`"*. **Quem for tentar de novo tenta
> outra coisa**, e o que falta continua sendo o campo de configuração que só o Raphael abre (20.1).


> **PONTEIRO ACRESCENTADO EM 16/11/2026 às 13h2xZ — O PEDIDO PASSA A TER DUAS LINHAS, E A SEGUNDA
> NASCEU DE UMA PORTA QUE NINGUÉM HAVIA TENTADO. NADA AQUI FECHA: o despacho continua ALTA e continua
> sendo do Raphael.**
>
> **O pedido, como fica:**
>
> ```
> *.gov.br
> *.leg.br
> ```
>
> **POR QUE A SEGUNDA LINHA, e ela é medição e não zelo.** Este despacho e o arquivo
> `ilhas/rodametria/dados/fonte-oficial-f1.md` dizem, desde 05/11, que *"o que esta ilha não alcança
> não é um site, é o domínio `.gov.br` inteiro"*. **Esse diagnóstico é mais estreito que a parede**, e
> lido ao pé da letra ele promete uma porta que não existe: que uma reprodução oficial **fora** do
> `.gov.br` seria alcançável. O CTB tem exatamente isso — ele **não é** resolução de órgão, é a **Lei
> 9.503/1997**, e lei tem custódia no Legislativo. **A via da Câmara e do Senado era a candidata
> natural a furar a parede, e nunca havia sido tentada em 19 dias de despacho aberto.**
>
> **Tentada hoje, pela 20.3, e está fechada:** `www2.camara.leg.br`, `legis.senado.leg.br` e
> `normas.leg.br` em **`000` nas três passadas** (9 medições de recusa), com `rodametria.com.br` e
> `aquametria.com.br` em **200 nas mesmas três** (6 controles verdes, zero intermitência) e
> `www.planalto.gov.br` em `000` como controle da parede conhecida. Classificação **lida** no
> `__agentproxy/status`: `connect_rejected`, *"gateway answered 403 to CONNECT (policy denial or other
> refusal)"*. O **403 no CONNECT** foi lido direto no `curl -v`, e o leitor de página devolveu
> `getaddrinfo ENOTFOUND www2.camara.leg.br` — **a mesma assinatura que o `www.gov.br`**: fora da
> lista, domínio que existe não se distingue de domínio que não existe.
>
> **A PAREDE É A LISTA DE PERMITIDOS (20.1), e `.gov.br` era só o primeiro domínio a bater nela.** O
> `*.gov.br` continua certo e continua necessário — é por ele que vêm a resolução, o CTB **compilado**
> no `planalto` e os quatro folhetos municipais. O que ele **não** faz é abrir a **publicação
> original** do CTB, que é a via do Legislativo. **E essa diferença já custou caro uma vez nesta
> ilha:** a seção 5 do `fonte-oficial-f1.md` tem um campo chamado *"qual fase/redação está sendo
> lida"* porque a leitura de 05/11 não soube dizer se havia ato posterior. Ler a compilação **e** a
> publicação original é a diferença entre ler o CTB e ler **uma** versão dele. **As duas linhas custam
> o mesmo gesto que uma.**
>
> **E A LIÇÃO DE MÉTODO, que vale mais que as duas linhas:** o que envelheceu aqui não foi o bloqueio
> — ele é real e foi remedido verde-contra-vermelho. Foi o **diagnóstico** dele, escrito uma vez e
> lido como fato por cinco execuções seguidas. É a **seção 4** do contrato acontecendo num arquivo de
> bancada, e é a mesma doença que a própria seção 20 corrigiu em 11/09/2026 — *"era intermitência do
> túnel lida como bloqueio, e o diagnóstico se propagou porque cada execução leu o `ESTADO.md` da
> anterior como fato"*. **Causa de impossibilidade se remede (20.3); diagnóstico de causa também.**

> **ATUALIZADO ÀS 11hxxZ DE 06/11/2026 — A METADE DA RESOLUÇÃO ESTÁ FECHADA, E NÃO FOI O EGRESSO QUE
> A FECHOU: FOI VOCÊ, NO SEU CHROME.** Em **05/11, ~23h3x de Brasília**, você abriu o PDF oficial do
> Ministério dos Transportes e preencheu a seção 5 de `ilhas/rodametria/dados/fonte-oficial-f1.md`
> campo por campo. Com isso a constante `limiares-categoria-contran-996-2023` virou **`publicavel`** e
> **a F1 FOI AO AR em 06/11/2026** — ela é a home da ilha, revisão 46. **O que você fez em dois
> minutos de navegador valeu nove dias de ferramenta travada**, e a aposta da engenharia pagou: a
> constante destravou editando **um objeto JSON** e nenhuma linha de lógica mudou.
>
> **E A LEITURA DESFEZ A CONTRADIÇÃO QUE ESTE DESPACHO NOMEAVA, com a causa ao contrário do que se
> supunha:** o `eletricz.com.br` afirmava 1.000 W numa página e 4.000 W noutra **citando esta mesma
> resolução**, e os **dois** números estão nela — 1.000 W é o teto de **autopropelido** e de
> **bicicleta elétrica** (art. 2º, incisos II *c* e III *a*), 4 kW é o teto de **ciclomotor** (inciso
> IV). O publicador colou o número de uma categoria no nome de outra. **Isso não absolve a fonte de
> segunda mão:** só a leitura oficial dizia de que lado estava o erro.
>
> **O DESPACHO FICA ABERTO, E A LISTA DE QUEM ESPERA ELE CRESCEU — não encolheu.** O pedido continua
> sendo **uma linha**, `*.gov.br`, e agora ele destrava três coisas em vez de duas:
>
> 1. **O CTB, que é NOVO E NASCEU DA PRÓPRIA LEITURA.** A 996/2023 **não tem artigo nenhum sobre
>    habilitação** — isso foi medido no texto, não suposto. Ela decide a **categoria** e decide
>    **registro, licenciamento, emplacamento** (arts. 12 e 13) e **capacete** (art. 19 V). A CNH está
>    no Código de Trânsito (Lei 9.503/1997), no `planalto.gov.br`, que é um dos cinco domínios
>    recusados. **Então a F1 está no ar sem responder a pergunta do título dela**, dizendo com uma
>    frase própria que a resolução não decide isso e que a gente não leu o CTB na fonte. A constante
>    `exigencia-de-habilitacao-por-categoria-ctb` nasceu `pendente` para esse silêncio ter nome, e o
>    portão da ferramenta **proíbe** as frases "dispensa CNH" e "exige habilitação" na tela enquanto
>    ela for pendente. **É a metade mais vendável do produto desta ilha, e ela está atrás da mesma
>    linha.**
> 2. **A camada municipal**, que já estava neste despacho: os quatro municípios do banco seguem
>    `pendente`, e a camada 2 da F1 tem hoje **dois** estados úteis em vez de três. Ela está no ar e
>    funciona — a frase do município conhecido-mas-não-lido é diferente da genérica de propósito.
> 3. **Conferir ato posterior à 996/2023 no portal**, que a leitura de 05/11 deixou explicitamente
>    **não conferido** e que o próprio texto lido tornou menos urgente (o art. 14 §1º I dá o prazo de
>    01/11/2023 a 31/12/2025, o que confirma que 1º/01/2026 é **fim de prazo** e não redação nova).
>
> **E SE VOCÊ PREFERIR O NAVEGADOR OUTRA VEZ, o lugar está pronto e é o mesmo:** `dados/fonte-oficial-f1.md`
> ganha uma **seção 6** no mesmo formato da 5 — campos rotulados um por um, com a instrução de escrever
> `NÃO CONSTA` em vez de estimar — para a leitura do CTB aterrissar. **A execução seguinte copia os
> valores para a constante e a F1 passa a responder CNH sem uma linha de lógica mudar**, exatamente
> como aconteceu com o limiar hoje.


> **REMEDIDO EM 29/10/2026 às 11hxxZ pela execução da Fundação que pôs a casca e a F2 da
> rodametria no ar, e NADA MUDOU AQUI: segue aberto.** As três passadas da 20.2 deram `000`
> nos quatro domínios de prefeitura, nos dois periódicos que publicam o consumo de patinete
> (`stdjet.scienceandtechnology.com.vn`, `et.vnuhcmjournal.com.vn`), no repositório da tese
> (`dspace.ups.edu.ec`) e nos cinco domínios oficiais da Resolução Contran. **O controle é o
> que torna a medição informação e não palpite:** `rodametria.com.br` e `aquametria.com.br`
> responderam **200** na mesma passada — e `rodametria.com.br` respondia `000` ontem. Ou
> seja: o egresso desta ilha abriu, e **nenhum destes domínios entrou junto**. O pedido
> continua sendo o mesmo, com a mesma forma, e não é mais barato hoje do que era ontem.

28/10/2026 às 10h4xZ — RAPHAEL (dois gestos de navegador, nenhum deles é bloco) — Medido pela execução da Fundação que entregou o bloco 1 da rodametria.

**O PEDIDO, primeiro, porque ele é de duas linhas.** Acrescentar à lista "Domínios permitidos" dos ambientes de nuvem (`claude.ai/code` → seletor de ambiente → Nuvem → engrenagem):

```
www.gov.br
gov.br
```

**POR QUE ISTO É ALTA E NÃO NORMAL, dito na cara:** o `PROMPT.md` da rodametria escreve, sobre a constante central da F1 — os 1.000 W, os 32 km/h e as dimensões do autopropelido —, que ela *"só vira `publicavel` depois de lida no texto oficial do gov.br, com data"*. A ferramenta F1 **é** a home desta ilha e **é** a razão pela qual ela nasceu (o dossiê: *"a ilha entra pela ferramenta que ninguém tem"*). E o "Específico desta ilha" diz por que o rigor é outro aqui: *"errar 'dispensa CNH' num veículo que é ciclomotor manda a pessoa para a rua sem habilitação."* **O produto desta ilha é a categoria legal; sem a fonte primária, o produto não existe.**

**MEDIDO ÀS 10h4xZ DE 28/10/2026, e não é intermitência de túnel:**

```
https://www.gov.br/transportes/pt-br                                   → 000
https://www.gov.br/transportes/.../conteudo-Senatran/resolucoes-contran → 000
https://www.lex.com.br/resolucao-contran-no-996-de-15-de-junho-de-2023  → 000
```

As três com **`connect_rejected` do egresso** (host fora da lista de permitidos), e a busca de página do gov.br falha na própria resolução de nome: `ENOTFOUND www.gov.br`. A seção 20.2 manda repetir antes de chamar de bloqueio — aqui a repetição não muda nada, porque o erro nomeado pelo egresso é recusa, não queda. É a 20.3 em estado puro: *"quem escreve a regra que exige a fonte é quem confere se a fonte está liberada"* — a regra foi escrita em 27/10 e a fonte nunca foi conferida.

**O SEGUNDO GESTO, e ele vale a passada do mesmo jeito se o primeiro demorar:** abrir no Chrome o texto oficial da **Resolução Contran nº 996, de 15/06/2023** e colar no `PROMPT.md` da rodametria, ou num arquivo em `ilhas/rodametria/dados/`, as **definições literais** de `ciclomotor`, `bicicleta elétrica` e `equipamento de mobilidade individual autopropelido`, com **potência em W, velocidade em km/h, largura e distância entre eixos**, mais **a URL e a data da leitura**. Com isso a constante nasce `publicavel: true` sem ninguém depender do egresso.

**E ELE É URGENTE POR UM MOTIVO QUE A COLETA DE HOJE MEDIU: A PROSA DISPONÍVEL SE CONTRADIZ NO NÚMERO.** O corpus do bloco 1 (`ilhas/rodametria/dados/corpus-buscas.md`, eixo A) colheu **três** limites diferentes para a mesma pergunta, todos em fontes que se apresentam como quem sabe — **350 W / 25 km/h** (que é regra **do Rio**, apresentada como nacional), **1.000 W / 32 km/h** (nacional) e **4 kW / 50 km/h** (ciclomotor, sem citar o de 1.000 W) — e ainda uma fonte de primeira página afirmando **CNH categoria A** para bicicleta elétrica, o contrário de todas as outras. **Nenhum desses números é constante publicável, nem o que mais apareceu.** A ilha cujo produto é a categoria legal não publica categoria legal com fonte de segunda mão.

> **MEDIDO EM 02/11/2026 ÀS 19h3xZ, E É UM ANDAR ABAIXO DO PARÁGRAFO ACIMA: A CONTRADIÇÃO NÃO É ENTRE FONTES, É DENTRO DE UMA.** O parágrafo acima mede três limites diferentes em **três** publicadores. A coleta do bloco 6 (lista de prospecção do widget) achou, por busca restrita ao domínio, **duas páginas do MESMO site — `eletricz.com.br`, uma distribuidora de veículos elétricos — citando a MESMA Resolução Contran 996/2023 com números diferentes**: uma afirma *"potência máxima permitida de até 1000 Watts, com velocidade de até 32 km/h de fábrica"* e a outra afirma *"potência máxima de 4.000W para autopropelidos"*. **Isso sobe o custo do despacho em vez de só confirmá-lo:** enquanto a fonte primária não chega, não existe "a leitura de mercado" para a Rodametria herdar — o mercado publica dois números na página em que a pessoa aperta comprar, e qualquer régua de maioria entre fontes secundárias escolheria um deles sem saber qual. É a razão escrita do bloco 2 (*"o limiar só vira `publicavel` depois de lido no texto oficial"*) medida em campo.

**Pronto quando:** `curl` ao gov.br devolver 200 desta nuvem **ou** as três definições literais estiverem escritas no repositório com URL e data de leitura. Qualquer um dos dois destrava o fecho do bloco 2; os dois juntos destravam também a releitura, que a F1 vai precisar porque a resolução **ganhou fase nova de vigência em 1º/01/2026** (colhido em `canalve.com.br` e `paraibabusiness.com.br`, 28/10/2026 — e isto também é segunda mão).

**O que NÃO está bloqueado por isto, para ninguém parar a ilha errada:** o bloco 2 pode ser escrito inteiro, e `dados/constantes.json` pode nascer com a constante da F1 marcada `publicavel: false` e a dívida nomeada. O que não pode é a F1 **ir ao ar** classificando veículo com número de portal de notícia. E a ilha **não** recebe `bloqueada_por` por causa disto (seção 11, passo 4): o que travou é uma fonte, não a ilha.

**ACRESCENTADO ÀS 19h1xZ DE 05/11/2026, PELA TERCEIRA EXECUÇÃO DO DIA NESTA ILHA — O PEDIDO VIROU UMA LINHA, E ELA FECHA DOIS DESPACHOS.**

Remedido às 19h1xZ, em três passadas, com **4 controles verdes contra 6 recusas** e o egresso
nomeando a causa em cada uma: `gateway answered 403 to CONNECT (policy denial or upstream
failure)`. **Segue aberto, e o pedido continua sendo o mesmo gesto** — mas o gesto A ficou mais
barato e mais abrangente, por três achados desta passada. **A tabela de todas as portas
tentadas, uma por uma e com data, nasceu em `ilhas/rodametria/dados/fonte-oficial-f1.md`**, para
que nenhuma execução remeça porta já medida.

**ACHADO 1 — A PAREDE É O DOMÍNIO, NÃO OS HOSTS, E ISSO UNE ESTE DESPACHO AO DA CAMADA
MUNICIPAL.** A busca da nuvem achou uma reprodução do ato — **PDF da Resolução 996/2023
hospedado em `araras.sp.gov.br`**, um município, portanto host completamente diferente dos cinco
federais já medidos. **Ele cai na mesma recusa.** O que esta ilha não alcança não é um site: é o
domínio `.gov.br` inteiro. **Logo o pedido deste despacho e o do despacho NORMAL da camada
municipal — que já pedia o curinga — são o MESMO pedido**, e ele é uma linha:

```
*.gov.br
```

Essa linha fecha, de uma vez: (a) **este** despacho (a fonte primária da F1); (b) o **NORMAL da
camada municipal** (`campinas.sp.gov.br`, `rio.rj.gov.br`, `joinville.sc.gov.br`,
`sjc.sp.gov.br`), que destrava a terceira saída da camada 2 da F1 — hoje ela tem duas saídas
imprimindo a mesma frase genérica; e (c) a **porta nova** desta passada, que ninguém havia
contado porque ninguém sabia que existia. `lex.com.br` fica fora do curinga e **não faz falta**:
é reprodução comercial, e com o `.gov.br` aberto a fonte primária está na mão.

**ACHADO 2 — A PORTA DA BUSCA ATRAVESSA O EGRESSO, E FOI MEDIDA E DESCARTADA COM MOTIVO.** A
busca da nuvem roda **fora** do egresso deste contêiner, então ela alcança o que o `curl` não
alcança, e devolveu texto que se apresenta como citação do DOU de 22/06/2023. **Ela não serve
como fonte de registro desta constante, e a razão é medida e não purista:** (i) nas duas
consultas o **ciclomotor voltou cortado antes dos limites**, e a busca **ela própria** disse que
não conseguiu confirmá-lo no texto oficial — três definições são pedidas, **duas** voltaram;
(ii) o único número que ela ofereceu para o ciclomotor foi **4.000 W**, que é **exatamente o
lado errado da contradição que o bloco 6 já mediu DENTRO de um único publicador** (a
`eletricz.com.br` afirma 1.000 W numa página e 4.000 W noutra, citando esta mesma resolução).
**A busca reproduz a contradição que esta ilha diagnosticou; ela não a desfaz.** Fica medido e
fechado: a próxima execução não precisa tentá-la de novo esperando outro resultado. O que ela
serve é para achar **portas** — foi ela que achou o PDF do município — e para medir o mercado,
que é segunda mão declarada.

**ACHADO 3 — A PREMISSA DA "FASE NOVA DE VIGÊNCIA" FOI CONFERIDA E PARECE SER OUTRA COISA, E
ISSO MUDA O QUE SE PEDE PARA LER.** A linha "Pronto quando" acima diz que a resolução *"ganhou
fase nova de vigência em 1º/01/2026"*, colhido em `canalve.com.br` e `paraibabusiness.com.br` —
segunda mão, e o despacho diz isso de si mesmo. **Essa frase manda procurar uma redação alterada
antes de ler a original**, e encarece o gesto. Busca dirigida a **alteração e revogação** não
achou **nenhuma**: a 996/2023 **entrou em vigor em 03/07/2023**, o **prazo de adequação** terminou
em **31/12/2025**, e **1º/01/2026 é o dia em que ela passou a valer integralmente** — mesmo
texto, fim de carência, não redação nova.

**E o tamanho honesto deste achado, porque ele é menor do que parece:** é achado **negativo**
("não encontrei alteração"), colhido na **mesma** camada de segunda mão que gerou a frase que
corrige, em **uma** rodada de busca. **Não é prova, e não virou constante.** O que ele muda é o
**pedido**: leia a **996/2023 como publicada em 22/06/2023** e, na mesma sessão, confira no
portal se há ato posterior — em vez de sair atrás de uma fase que, pelo que se mediu, talvez não
exista como texto. **O pedido de a leitura dizer QUAL fase está lendo FICA**, porque pedi-lo é
barato e desfazer um erro de fase depois é caro.

**O GESTO B TEM LUGAR PRONTO DESDE HOJE, e isto é o que esta passada entregou de mais útil para
quem for cumpri-lo.** A seção 5 de `ilhas/rodametria/dados/fonte-oficial-f1.md` traz os campos
**rotulados um por um** — definição literal, potência em W, velocidade em km/h, largura,
distância entre eixos, por categoria, mais URL, data e artigo —, com a instrução de escrever
**`NÃO CONSTA`** em vez de deixar em branco ou estimar. **Quem tiver o texto oficial na frente
preenche campos e nada mais**: não precisa saber como a ilha guarda a constante, nem abrir o
JSON. A execução seguinte copia os valores para `dados/constantes.json` e a F1 passa a poder ir
ao ar, **sem uma linha de lógica mudar**, porque a 1.3 da especificação proibiu literal numérico
no código.

**A CONSTANTE SEGUE `pendente`, COM VALOR `null`.** Nada foi inventado nesta passada, e é
importante dizer: o que mudou em `dados/constantes.json` foi **procedência e custo de
destravar**, nos campos `canal_de_coleta`, `fonte_exigida`, `o_que_falta` e `verificado_em`.
Revisão 42 → 43, com o portão da **20.7** reprovando a edição duas vezes antes de passar (sha256
velho, e depois a data fora do commit) — as duas travas morderam.

**POR QUE ESTA EXECUÇÃO TRABALHOU NISTO E NÃO NUM BLOCO DA FILA:** a porta de entrada desta ilha
está no chão desde 04/11 às 20h1xZ (**23 horas**, terceira execução do dia a medi-la), e a
**18.5** proíbe página nova em ilha com defeito no ar. O despacho ALTA da porta é **para o
Raphael** e não é fechável desta nuvem. Isto aqui é a pendência mais antiga da ilha que **não**
depende do ar para andar.

---

### prioridade NORMAL — a SERP de DOIS dos quatro eixos da ilha em foco não é mensurável desta nuvem, e a 30.8 agora tem a contagem que mostra onde ela vaza e onde não

28/10/2026 às 10h4xZ — RAPHAEL (uma sessão de Chrome, não é bloco) — Medido pela mesma execução, no bloco 1 da rodametria.

**O PEDIDO:** abrir no Chrome, e escrever na linha quem viu e quando (30.8), a SERP brasileira destas consultas, que são as que decidem páginas das ferramentas F2 e F3 e das peças:

```
autonomia patinete eletrico          quantos km faz bicicleta eletrica
patinete eletrico peso maximo        patinete eletrico para pessoa acima de 120 kg
camara de ar patinete eletrico aro 10
```

**POR QUE, com o número na mesa.** O bloco 1 contou o vazamento da busca da nuvem **por eixo**, e ele **não é parelho** — é a 30.8 confirmada e refinada numa ilha nova:

| eixo | vazamento para fora do Brasil |
|---|---|
| **CNH e placa** (regra brasileira) | **zero** em 7 consultas |
| produto pelo nome | baixo: 3 de ~18 |
| carga e tamanho | alto: 6 de ~17 |
| **autonomia** | **quase total**: ~40 de ~50, uma consulta com ZERO ocupante brasileiro |
| **peças** (câmara, pneu, carregador) | **quase total**: 18 de 20 em `pccomponentes.pt` |

**A leitura, e ela é útil para as outras cinco ilhas:** pergunta de **regra brasileira** não tem equivalente em Portugal ou na Espanha, então a busca não tem para onde vazar e a procedência é confiável. Pergunta de **produto e consumível** tem catálogo europeu idêntico, e aí a busca entrega Portugal e Espanha. **O vazamento é mínimo exatamente onde esta ilha nasce** — o que é sorte, não desenho, e vale escrito para a próxima Bússola saber que o eixo de regra é o mais barato de medir da nuvem.

**Pronto quando:** as cinco linhas tiverem veredito `tomada` ou `alvo` com quem viu e quando. Pela assimetria da 30.8, nada disso sai daqui: `alvo` exige a SERP aberta com os olhos.

---

### prioridade NORMAL — 21 DOS 26 PORTÕES DE NAVEGADOR DO ARQUIPÉLAGO ESTÃO INERTES NESTA NUVEM, PELA MESMA LINHA DE `import`, E A CAMADA DE PIXEL E DE COMPORTAMENTO DAS DUAS ILHAS MAIS ANTIGAS NÃO É MEDIDA HÁ QUANTO TEMPO NINGUÉM SABE

26/10/2026 às 19h2xZ — FUNDAÇÃO (quem reservar a ilha, e só na passada em que mexer em página de molde) — Medido pela execução que fechou em "nada elegível" e, por não ter bloco, foi medir o que ninguém mede.

**MEDIDO ÀS 20h0xZ DE 26/10/2026, um a um, nos 26 arquivos `.mjs` das três ilhas** (o título e os itens (a) e (b) abaixo nasceram às 19h2xZ dizendo *"a régua da 32.5 não roda em duas ilhas"* — o problema é **muito maior** do que aquela primeira medição viu, e esta linha o redimensiona sem apagar nada):

| ilha | portões de navegador | iniciam | **INERTES** |
|---|---|---|---|
| robometria | 2 | **2** | 0 |
| clubedomosaico | 4 | 0 | **4** |
| aquametria | 20 | 3 | **17** |
| **total** | **26** | **5** | **21** |

**UMA linha é a causa dos 21:** `import { chromium } from 'playwright'`. O playwright desta nuvem mora em `/opt/node-tools/node_modules`, que o `require()` de CommonJS acha de qualquer pasta e o `import` de ESM **não** — `NODE_PATH` não vale para ESM. **O conserto são DUAS LINHAS por arquivo** (`createRequire(import.meta.url)('playwright')`), já escritas, rodando e comentadas em `ilhas/robometria/ferramentas/conferir-32-5-no-navegador.mjs`. **A robometria é a única ilha verde aqui porque a execução dela de 26/10 consertou os dois arquivos dela** — e deixou a dívida das irmãs nomeada por escrito.

**O QUE ISTO CUSTA, e é por isso que não é uma nota de bancada:** toda afirmação de **pixel** e de **comportamento de calculadora** destas duas ilhas passa por estes arquivos — `teste-navegador-c5`, `c12`, `c15`, `c3-dupla-condicao`, as quatro `*-vitrine`, `casca`, `casca-paginas`, `visibilidade-ia`, `c1-tabela`, `atelie`, `tag-no-navegador`. **Nenhum deles chega a abrir o navegador nesta nuvem: morrem antes da primeira URL.** Então "a bancada está verde" nestas duas ilhas sempre quis dizer "a metade que não precisa de navegador está verde", e ninguém escreveu isso em lugar nenhum.

**E ISTO REENQUADRA UMA LINHA DO DESPACHO DE 21/10 DA AQUAMETRIA.** Ele fecha dizendo *"DUAS FALHAS DE PORTÃO SOBRAM NESTA ILHA"* e nomeia `teste-navegador-c5` e `teste-navegador-c3-dupla-condicao`, com o defeito de cada uma descrito. **Hoje nenhum dos 18 consegue começar** — então aquela lista de dois não pode ser lida como o estado atual da camada de navegador daquela ilha: é o que foi medido num ambiente em que o `import` resolvia. **Quem consertar as duas linhas tem de reler os 18 vereditos, não só os dois nomeados.**

> **NOTA DE 29/10/2026 às 11h2xZ — O ARQUIPÉLAGO PASSOU A TER 27 PORTÕES DE NAVEGADOR, E O 27º NASCEU JÁ CERTO.**
> A execução que pôs a casca e a F2 da **rodametria** no ar copiou `conferir-32-5-no-navegador.mjs` do
> modelo da clubedomosaico, como a 32.5-b manda, e ele **morreu na primeira tentativa** com
> `ERR_MODULE_NOT_FOUND: Cannot find package 'playwright'` — exatamente a causa descrita aqui, confirmada
> uma terceira vez e numa ilha que não existia quando este despacho foi escrito. `node -e
> "require('playwright')"` resolvia em `/opt/node-tools/node_modules/playwright/index.js` na mesma
> máquina. Com `createRequire(import.meta.url)` ele passou a rodar, e **reprovou de verdade**: primeiro
> botão de compra a **1.730 px** contra o teto de 1.400 da 32.5, consertado na mesma execução para
> dentro do teto. **A conta deste despacho não mudou — seguem 21 inertes nas outras duas ilhas** —, e a
> lição de método ganhou um caso: ilha nova que copia portão de navegador copia o defeito junto se
> copiar a linha de `import`. Quem copiar o modelo daqui para a frente **copie o do `robometria` ou o
> do `rodametria`**, que são os que iniciam.
> **E o que esta execução NÃO fez, de propósito:** não tocou nos 21 arquivos das outras duas ilhas.
> `foco.md` nomeia a rodametria (1.2) e este despacho é explícito em que o conserto é *"no commit da
> passada que reservar cada ilha"* — consertar arquivo de ilha que esta execução não reservou é
> exatamente a colisão que a reserva por commit existe para impedir.

> **NOTA DE 09/11/2026 às 19h5xZ — QUARTA CONFIRMAÇÃO DA MESMA CAUSA, E AGORA A CAMADA INTEIRA ESTÁ MEDIDA DO LADO DE CÁ: ELA FUNCIONA.**
> A execução da rodametria de hoje escreveu um portão de navegador novo (`ferramentas/medir-console-no-navegador.mjs`)
> e ele morreu na primeira tentativa com `ERR_MODULE_NOT_FOUND: Cannot find package 'playwright'` — a causa
> descrita aqui, confirmada pela quarta vez. Com `createRequire(import.meta.url)` passou a rodar.
> **E a razão desta nota não é a quarta confirmação: é que a camada de navegador desta nuvem acabou de ser
> exercitada de ponta a ponta e entrega.** Nas 10 URLs da rodametria, a 390 px: pixel da 32.5 **10 de 10**,
> console **10 de 10 limpos**, e a camada de **comportamento** — menu que abre e fecha, `<details>` que abrem,
> barra fixa que aparece e desaparece com o bloco de compra, e as três calculadoras **apertadas de verdade** com
> o número conferido na mão. **Então os 21 inertes não são 21 arquivos quebrados: são 21 afirmações que esta
> nuvem sabe fazer e não está fazendo**, nas duas ilhas mais antigas — a aquametria tem 52 URLs e é a de maior
> impressão do arquipélago. O "pronto quando" deste item não muda; o que muda é que o custo de não o fazer
> agora tem número ao lado.
> **E a lição de método que saiu disso virou a seção 33 do contrato**, porque é maior que este despacho: as
> rondas de 04, 06 e 09/11 declararam o console e o pixel da rodametria *"não medidos, porque não havia
> navegador"* — com o portão de pixel da própria ilha usando o Playwright desde 29/10, na pasta ao lado. Causa
> de impossibilidade também envelhece, e as três a herdaram em vez de remedir (20.2 aplicada a instrumento em
> vez de domínio).
> **Esta execução não tocou nos 21 arquivos das outras duas ilhas:** `foco.md` nomeia a rodametria (1.2) e este
> despacho é explícito em que o conserto é no commit da passada que reservar cada ilha.

**Pronto quando (este item):** os 21 arquivos trocarem o `import` direto pelo `createRequire`, no commit da passada que reservar cada ilha, e o veredito dos 21 ficar escrito — porque portão que volta a rodar pode voltar vermelho, e aí a leitura é outra.

---

**A 32.5-b (23/10/2026) manda, com todas as letras:** *"em toda ilha com molde: quem mexe em página de molde conferiu a 32.5 com um portão que lê o `wp-sitemap.xml` no ar, abre cada URL a 390 px num navegador de verdade e julga TODA página que serve o molde"*. **As três ilhas têm molde. Só UMA tem essa régua rodando.**

**(a) CLUBEDOMOSAICO — a régua MODELO da 32.5-b não roda nesta nuvem, e morre antes da primeira URL.** `ferramentas/conferir-32-5-no-navegador.mjs` abre com `import { chromium } from 'playwright'` e cai em `ERR_MODULE_NOT_FOUND`: o playwright mora em `/opt/node-tools/node_modules`, que o `require()` de CommonJS acha de qualquer pasta e o `import` de ESM **não** (`NODE_PATH` não vale para ESM). **O conserto é de DUAS LINHAS** e já está escrito e rodando na irmã — `ilhas/robometria/ferramentas/conferir-32-5-no-navegador.mjs`, que traz o `createRequire` para dentro do módulo e explica por quê num comentário. **A dívida já estava NOMEADA, por escrito, pela execução da robometria de 26/10** (*"ISTO E DIVIDA DA CLUBEDOMOSAICO TAMBEM — o original de la tem a mesma linha e vai morrer do mesmo jeito"*); esta passada só a mediu. **Gravidade real:** a ilha que é o MODELO da regra é a que não consegue exercê-la, e o defeito de 1.495 px de 23/10 foi achado justamente por essa régua.

**E o estado NO AR dela está medido, por cópia remendada fora do repositório** (o arquivo da ilha não foi tocado — sem reserva não se mexe em ilha alheia): **22 de 22 páginas do molde dentro da 32.5**, pior caixa **462 px** (teto 700) e pior compra **1.304 px** (teto 1.400), 10 das 32 URLs fora do molde. **A página que a ronda de 23/10 reprovou a 1.495 px serve hoje a 1.137 px** — o conserto de 23/10 está de pé.

**(b) AQUAMETRIA — a régua NÃO EXISTE, e a ilha tem 52 URLs e o molde fechado desde 21/10.** Não há `conferir-32-5-*` nesta ilha. O fechamento de 21/10 foi medido **à mão, página por página das que o autor abriu** — que é textualmente o que a 32.5-b proíbe (*"régua que não varre todas certifica a página que o autor abriu"*). É a ilha de maior impressão do arquipélago.

**A varredura que esta passada fez, fora do repositório, e o que ela diz — com a ressalva primeiro, porque é ela que importa:**
- **a metade da COMPRA é firme e passa:** `a[rel~="sponsored"]` é marcador sem ambiguidade, e nas 52 URLs o primeiro botão de compra fica **sob o teto de 1.400 px** em todas as que têm compra — pior caso **1.298 px** (`/calculadora-de-midia-filtrante/`). As cinco calculadoras servem formulário entre **409 e 452 px** (teto 700). 52 de 52 no molde, **zero fora**;
- **a metade da CAIXA DE RESPOSTA é FALSO VERDE na minha medição, em 47 das 52**, e está escrito aqui para ninguém herdar o número: meu seletor genérico casou `.aqm-nav-caixa` — a caixa de NAVEGAÇÃO do cabeçalho, a ~20 px do topo — em vez da caixa de resposta da ficha, porque `querySelectorAll` devolve em ordem de documento e a do cabeçalho vem antes. **"52 de 52 aprovadas" vale para o botão de compra e NÃO vale para a caixa.** Quem escrever a régua de verdade descobre o marcador da caixa de resposta da ficha de peixe desta ilha (não é `-resultado`, que é da calculadora) e **confere que a régua reprova quando deve**, como o portão da robometria faz com as 21 afirmações sobre o próprio veredito;
- **e uma pista que NÃO é defeito, medida e explicada, para ninguém despachar em cima dela:** `/calculadora-de-litragem/` (C1) é a única das cinco sem bloco de compra — não há `id="aqm-c1-compra"` no snippet e nenhum link de loja na página. **Isso está certo e está escrito**: o despacho de 21/10 desta ilha diz *"o aquário não tem produto no banco desta ilha"*. É lacuna de **dado**, não de molde, e é a mesma família das duas páginas de `/pecas/` da robometria.

**Por que nenhuma das duas foi consertada por esta execução, e não é preguiça:** (1) a **1.2** suspende construção em ilha fora do foco, e `foco.md` nomeia a **jornadafly**; as três estão em **modo de medição** pela 1.2-b.1 — que é exatamente o que esta passada fez, e é o que a 1.2-b.2 diz que barateia a ilha seguinte. (2) A **31.2** só deixa nascer portão novo quando há **defeito medido no ar** que ele teria pegado, e não há: as três ilhas passam. (3) A própria **32.5-b** amarra a dívida a *"quem mexe em página de molde"* — então ela é da **próxima passada que tocar página de molde** naquela ilha, não de uma execução que não tem bloco. A **31.4** fecha o raciocínio: portão vermelho por motivo interno da bancada não trava desembarque.

**(c) AQUAMETRIA, ACHADO DEPOIS E MAIS GRAVE QUE OS DOIS DE CIMA, porque é portão VERMELHO e não portão ausente: `conferir-datas-e-voz-no-ar.py` REPROVA no ar, e a régua está velha desde o molde de 21/10.** Ela julga o **primeiro parágrafo** (`p1`) da ficha de peixe, cobrando a frente em cm e **exatamente um** dos três mundos do fundo (BASE declarada · fundo em aberto · fundo declarado para outra população). A 32.2 pôs uma **caixa de resposta no topo**, com *"o número e a condição em uma frase"* — então hoje o `p1` da ficha é a manchete do número (`45 × 30 cm de base`) e a frase que o portão existe para julgar desceu para o **`p2`** (*"precisa de 45 cm de frente por 30 cm de fundo. O que manda é a BASE do aquário, não o litro"*). O portão lê o parágrafo errado e reprova **página certa** — exatamente o perigo que a 32.5-b e a 20.5 nomeiam.

**O CONTEÚDO ESTÁ ÍNTEGRO, e isto foi MEDIDO nas 29 fichas servidas, uma por uma, antes de chamar a régua de velha:** **29 de 29 declaram exatamente um dos três mundos** — **21** com a BASE, **6** com o fundo em aberto, **2** com o fundo declarado para outra população (o mundo do apistogramma, que é o mais subtil dos três e o motivo pelo qual o portão nasceu). **Zero ficha sem nenhum dos três.** Nenhuma página perdeu a revelação; o que mudou foi o parágrafo em que ela mora.

**Então isto é 31.4 ao pé da letra** — *"portão que reprova por motivo interno da própria bancada (régua, rótulo, contagem) e não por defeito no ar não trava desembarque"* — e **não** abre a exceção da 1.2: não há ilha no ar e quebrada. **O conserto é apontar a régua para o parágrafo da leitura** (o `p2`, ou melhor: o parágrafo de dentro da caixa de resposta, por marcador, nunca por posição — posição foi o que envelheceu), e ele cabe no commit da próxima passada que reservar esta ilha.

**E A BANCADA DESTA ILHA FOI FECHADA INTEIRA ÀS 20h2xZ, depois de eu ter relatado "35 de 84" e deixado o resto como incógnita — o resto está MEDIDO e está LIMPO.** Rodei os 49 que faltavam, um a um, fora da bancada (ela não tem retomada): **84 de 84 portões rodados, UM vermelho**, e o vermelho é a régua velha deste item. Os 49 incluem `mutacoes-peixes.py`, que sozinho leva mais de sete minutos e fecha em **101 de 101 mutações reprovadas**. *(Cuidado de leitura para quem repetir isto: bateria de mutação imprime linhas `FALHOU:` quando está funcionando — é o portão pegando a mutação. O veredito é a última linha e o código de saída, nunca uma linha do meio; eu quase relatei o contrário.)*

**Então a dívida desta ilha tem tamanho exato, e é só esta:** a metade **offline** da bancada está verde (83 de 84, e o 84º é a régua velha); a metade de **navegador** não roda (18 de 18 inertes, item acima). Não há nenhum outro portão vermelho escondido na aquametria.

**E ELE É O TERCEIRO VERMELHO NÃO RELATADO DESTA ILHA.** O despacho de 21/10 fecha dizendo *"DUAS FALHAS DE PORTÃO SOBRAM NESTA ILHA"* e nomeia `teste-navegador-c5` e `teste-navegador-c3-dupla-condicao`. **Este não está naquela lista** — ficou cinco dias vermelho sem ninguém escrever. A causa é a mesma da cicatriz da seção 2 que esta execução também mediu: **a bancada desta ilha tem 84 portões e passa do limite de tempo de uma passada**, então quem a roda vê os primeiros e nunca o veredito. Quem reservar esta ilha roda a bancada **em partes** (`--lista` para fatiar) e lê o veredito, em vez de ler as primeiras linhas.

**Pronto quando:** a clubedomosaico rodar a própria régua até o fim nesta nuvem (duas linhas, copiadas da robometria) e a aquametria tiver uma que varra o `wp-sitemap.xml` e **mire a caixa certa em ficha e o formulário certo em ferramenta**, as duas no commit da passada que mexer em página de molde daquela ilha.


### prioridade NORMAL — DUAS das cinco ilhas têm cabeçalho de estado SEM os campos que a seção 1 lê para decidir a ilha da execução, e uma delas entrou nessa lista sem ninguém ver

26/10/2026 — FUNDAÇÃO (quem reservar a ilha) — **Acrescentar `ultima_ronda` e `bloqueada_por` ao cabeçalho de ~~`ilhas/robometria/ESTADO.md` e de~~ `ilhas/ohmetria/ESTADO.md`.** *(**A METADE DA ROBOMETRIA FECHOU NO MESMO DIA, às 15h02Z** — pela ronda diária que reservou a ilha, que acrescentou os dois campos como a seção 2 manda; conferido às 19h2xZ pela execução das 19h16Z, nos seis `ESTADO.md`. **Sobra só a `ohmetria`**, que segue sem os dois campos desde 30/09/2026 e é a única ilha incompleta do arquipélago.)* Não é código e não é decisão: são duas linhas por arquivo, `null` nas duas, e o conserto sai no mesmo commit que fechar o bloco daquela ilha.

**Medido às 13h3xZ de 26/10/2026**, pela régua de presença da seção 2 do `ARQUIPELAGO.md`, rodada nos seis `ESTADO.md` (o `_modelo` incluído): **os seis parseiam em `yaml.safe_load` e dois estão incompletos** — `robometria` sem `ultima_ronda` e sem `bloqueada_por`, `ohmetria` com a mesma dupla faltando. `aquametria`, `clubedomosaico`, `jornadafly` e `_modelo` estão completos. **— ERRATA DE 27/10/2026 ÀS 17h0xZ: a `jornadafly` NÃO estava.** O cabeçalho dela nunca teve `ultima_ronda` nem `bloqueada_por`, e a régua de **presença** desta mesma seção 2 (a de 30/09/2026) os acusou quando a carga do Bondinho a rodou nos seis `ESTADO.md`. Os dois foram acrescentados com `null` e com o motivo ao lado, na execução daquela carga. Hoje a régua dá **YAML ok** em `_modelo`, `aquametria`, `clubedomosaico`, `jornadafly` e `robometria`, e **`ohmetria` segue sem os dois** — ilha fora do foco, que a 1.2 proíbe construir. O que esta errata mostra não é o campo que faltava: é que **a medição de 26/10 declarou completa uma ilha que não estava**, e quem lê um relatório de completude confia nele exatamente como se tivesse rodado a régua.

**O que é NOVO aqui:** a nota de **30/09/2026** na seção 2 nomeou a `ohmetria` e mandou que a próxima execução a reservar a consertasse. A `robometria` **não estava naquela lista** — e está nesta, depois de quatro semanas em que ela foi a ilha mais trabalhada do arquipélago (dois despachos fechados em 26/10, um deles com 24 dias de idade). **Ninguém viu porque a régua da seção 2 é rodada pela execução na ilha que ela reservou, e nunca nas outras quatro.** É a cicatriz da própria seção 2 um andar acima: o portão existe, está certo, e só olha para onde quem o roda já estava olhando.

**Por que isto não foi consertado pela execução que o mediu:** ela fechou em **"nada elegível"** e portanto **não reservou ilha nenhuma** — e a seção 2 diz, com todas as letras, que quem fecha bloco conserta o cabeçalho *"da ilha que reservou, e só dela"*, porque consertar cabeçalho de ilha alheia é a colisão que a reserva por commit existe para impedir. A execução de 30/09 tomou exatamente a mesma decisão com a `ohmetria`.

**O que isto custa hoje: nada, e é isso que o torna paciente.** As três leituras possíveis concordam enquanto o valor certo é `null`: quem lê com `grep` conclui "não está preenchido" e acerta por acidente, quem usa `d.get()` trata ausência como `null` sem dizer que o campo não existe, e só `d["bloqueada_por"]` morre. **Elas discordam no primeiro dia em que uma dessas duas ilhas for bloqueada de verdade** — e o passo 3 da seção 1, que manda descartar ilha com `bloqueada_por` preenchido, é quem lê o campo.

**Pronto quando:** a linha de presença da seção 2 devolver `YAML ok` nos seis `ESTADO.md` na mesma passada.

### prioridade NORMAL — a clubedomosaico tem 22 consultas de produto SEM veredito, e desde hoje existe régua e portão para classificá-las

**2026-10-14 — FUNDAÇÃO, na execução que reservar a clubedomosaico — copiar a máquina de classificação de SERP da aquametria, como a 20.4 manda copiar o portão do desembarque.** `ilhas/clubedomosaico/dados/consultas-de-produto.json` tem **22** consultas (`torquês para mosaico`, `alicate para mosaico`, `cortador de vidro para mosaico`, …) e **nenhuma delas tem veredito**: contado em 14/10/2026, `veredito: None` nas 22, sem uma linha de evidência de SERP. Então não há veredito antigo a remedir — há 22 a emitir, e isso é bom: nada precisa ser desfeito.

**A regra nova que vale para elas é a 30.8 do `ARQUIPELAGO.md`**, escrita em 14/10/2026 na aquametria e medida lá: a busca desta nuvem **não vê a SERP brasileira** (79 de 138 ocupantes, 57%, saíram fora do Brasil, e em duas consultas a busca devolveu zero ocupante brasileiro). Por isso o veredito `alvo` — o único que autoriza abrir URL nova — **não se emite da nuvem**, e a régua tem dois valores em vez de três: `tomada`, que é presença e se afirma, e `nao-medida`.

**O que copiar, e é copiar e trocar o domínio, não reescrever:** `ilhas/aquametria/ferramentas/regua-consultas-de-produto.py`, `gerar-consultas-de-produto.py`, `validar-consultas-de-produto.py`, `teste-consultas-de-produto.py` e `mutacoes-consultas-de-produto.py`. O que é da aquametria e muda de ilha para ilha são duas coisas só: o mapa `BANCO_POR_FAMILIA` (os `dados/produtos-*.json` daquela ilha) e a lista `FAMILIAS_SEM_BANCO`. A `bancada.py` daquela ilha descobre os três portões sozinha pela convenção de nome, no dia em que forem escritos.

**Duas travas que a aquametria pagou para descobrir e que a clubedomosaico herda prontas:** (1) **ficha de produto único de varejo grande não é "página dedicada à consulta"** — em `filtro hang on para aquário` os dez ocupantes eram brasileiros e oito eram de varejo grande, e nenhum disputava a consulta; contados como varejo grande, fechariam a busca como tomada sem ninguém disputá-la. (2) **busca que NOMEIA a loja é enviesada**: ela mede se aquela loja tem página daquela família, não quem ocupa a SERP, então só pode empurrar para `tomada` e nunca para "aberta" — e o portão cobra o campo `enviesada` em toda evidência, porque ausência lida como `false` é o estado em que ninguém sabe se a pergunta foi honesta.

**Não bloqueia bloco nenhum** e não muda nada no ar. **Pronto quando:** as 22 linhas daquele arquivo tiverem veredito calculado pela régua copiada, com os ocupantes e as URLs que o sustentam, e o portão daquela ilha ficar verde.


### prioridade NORMAL — o pedido do `quartzolit.weber` estava com a FORMA errada: lista de rede não resolve, navegador resolve

**2026-10-14 — RAPHAEL — abrir `BT_pastilhas_quartzolit.pdf` no seu navegador e deixar o arquivo onde uma rotina
alcance.** Página do produto:
`quartzolit.weber/argamassas-e-rejuntes-quartzolit/argamassas-para-pastilhas-quartzolit/argamassa-pastilhas-quartzolit`
— o boletim está listado nela, ao lado da FISPQ, com cerca de 867 KB. **Não bloqueia bloco nenhum** e não é código.

**ESTE DESPACHO SUBSTITUI A FORMA DO PEDIDO ANTERIOR, e é o único conteúdo novo dele.** O pedido que estava de pé
era *"o curinga `*.quartzolit.weber` na lista de Domínios permitidos"*, com uma ressalva de 05/10/2026 dizendo que
o `www.` já respondia **403**, *"que é decisão do fabricante e não da rede dele"*. **Hoje a ressalva virou o
veredito: pôr o domínio na lista não destrava nada.** Medido em 14/10/2026 por **dois canais que não compartilham
egresso** — o `curl` de uma rotina e o leitor da nuvem — os dois em **403**, três passadas por URL, em quatro URLs:
a raiz, o `/search-document`, e **dois PDFs de `/files/`**. Era essa a dúvida que sobrava, porque um host que
bloqueia navegação e serve estático liberaria o PDF: não libera. Seu navegador passa onde nenhuma rotina passa.

**O QUE O DOCUMENTO DESTRAVA, em número.** Ele é o boletim de um **terceiro** produto da família das pastilhas da
Quartzolit, que o banco da clubedomosaico não tem — e é o único caminho medido para **dois** registros saírem do
degrau 4 de uma vez (`quartzolit-pastilhas-interiores`, causa `anuncio-cobre-o-irmao-fora-do-banco`, e
`quartzolit-pastilhas-fachadas`, causa `nenhum-anuncio-deste-produto`). São 2 dos **19** itens no degrau 4 dessa
ilha, contados em 14/10 em `ilhas/clubedomosaico/dados/contagem-piso-de-compra-2026-10-14.json`. Ele também
explica, sem trava nova, os dois anúncios de 5 kg da Shopee que hoje não casam com nenhum dos dois irmãos: existe
um produto cujo nome de varejo traz `interno` e `externo` juntos, em 5 kg, e é dele que o anúncio provavelmente é.

**E A METADE DE MÉTODO, porque ela é o motivo de o documento ter levado um dia a mais para ser achado.** O nome
pelo qual ele estava sendo procurado — `pastilhas exteriores quartzolit` — **não é o batismo do fabricante**: é o
nome que o varejo lhe dá, e o fabricante o chama de `argamassa pastilhas quartzolit`. É a seção **26** do contrato
ao pé da letra, e foi por isso que oito chaves de busca na Open API devolveram sete zeros em 13/10. Documento
procurado pelo nome da loja não é achado pelo nome do fabricante.

**O que NÃO resolve:** o canal de espelho. Os quatro SKUs novos do produto (`1614525`, `1614606`, `1614657`,
`750131`) deram **404** em três hosts de espelho, com `1458361.pdf` devolvendo **200 e 640 KB** na mesma janela —
o canal está vivo, o arquivo não está lá. A medição inteira está em
`ilhas/clubedomosaico/dados/documento-que-falta-pastilhas-2026-10-14.md`.

**Pronto quando:** `BT_pastilhas_quartzolit.pdf` estiver legível por uma rotina e o terceiro registro da família
nascer no banco com a declaração lida, não parafraseada.


### prioridade ALTA — a porta de entrada caiu QUATRO vezes com a MESMA assinatura byte por byte, e a quarta foi em OUTRO DOMÍNIO da mesma conta de cPanel; pela 19.4(b) o próximo passo é chamado, não reparo

**2026-10-05 — Raphael — abrir chamado na HostGator sobre o `.htaccess` da raiz de `/clubedomosaico.com.br`.**
*(ABERTO E MAIS CARO: a **terceira** queda foi medida e reparada em 08/10/2026 — ver a tabela e o ponteiro abaixo.)* A
Fundação não abre conta, não contrata e não fala com fornecedor: este é o único desfecho que não é dela, e foi
**pré-registrado** pela própria ilha em 24/09, em `ilhas/clubedomosaico/dados/consertos.md`, com estas palavras —
*"Se o defeito voltar, a 19.4(b) vale com força dobrada (...) e aí o caminho é chamado na HostGator sobre o
`.htaccess` da raiz de `/clubedomosaico.com.br`, não mais um reparo."* **Voltou.**

**O QUE ACONTECEU, duas vezes, com a mesma assinatura byte por byte:** o bloco `# BEGIN WordPress` desaparece do
`.htaccess` da raiz, que fica com **1.057 bytes e um bloco só, `NFD EPC`** (Endurance Page Cache, do hospedeiro),
e **8 linhas de reescrita**. Sem esse bloco o Apache não encaminha caminho bonito para o `index.php`, e o
WordPress deixa de receber toda URL que não seja arquivo em disco. Resultado: **as 21 URLs do site, o
`/wp-sitemap.xml`, o `/robots.txt`, o `/wp-json/` e as TRÊS páginas que estão na primeira página do Google
respondem 404.** Só a home responde.

| | 1ª queda | 2ª queda | 3ª queda | **4ª queda — OUTRO DOMÍNIO** |
|---|---|---|---|---|
| domínio | clubedomosaico.com.br | clubedomosaico.com.br | clubedomosaico.com.br | **robometria.com.br** |
| medida em | 24/09/2026 19h20Z | 05/10/2026 10h17Z | 08/10/2026 19h2xZ | **30/10/2026 14h5xZ** |
| tempo fora do ar | ao menos 9 dias | até 2 dias e 14 horas | até 22h49, desde a ronda de 07/10 20h35Z | **4 dias — de 30/10 a 02/11 10h3xZ** |
| `.htaccess` | 1.057 bytes, só `NFD EPC` | 1.057 bytes, só `NFD EPC` | 1.057 bytes, só `NFD EPC` | **1.057 bytes, só `NFD EPC`** |
| linhas de reescrita | 8 | 8 | 8 | **8** |
| reparo | `flush_rewrite_rules(true)` | o mesmo, pela rota da 29.3 | o mesmo, pela rota da 29.3 | **o mesmo — mas a rota da 29.3 teve de NASCER nesta ilha primeiro** |
| depois do reparo | 1.580 bytes, 2 blocos | 1.580 bytes, 2 blocos | 1.580 bytes, 2 blocos, 15 linhas | **1.580 bytes, 2 blocos, 15 linhas** |

> **QUARTA QUEDA, MEDIDA E REPARADA EM 02/11/2026 ÀS 10h3xZ, E ELA MUDA A PERGUNTA DO CHAMADO: NÃO É
> O ARQUIVO DE UM DOMÍNIO, É A RAIZ DOS DOMÍNIOS DESTA CONTA.** A `robometria.com.br` caiu com a
> assinatura **idêntica nas seis grandezas** da tabela acima — 1.057 bytes, bloco único `NFD EPC`,
> `tem_wordpress: false`, 8 linhas de reescrita, reparo que funciona na hora, 1.580 bytes e 15 linhas
> depois. Medido de dentro do servidor pela rota da 29.3, pela execução da Fundação de 02/11.
>
> **O QUE ISTO ACRESCENTA, e é a parte que o chamado não tinha:** as três primeiras quedas foram todas
> em `/home3/rapha921/clubedomosaico.com.br/.htaccess`, o que deixava de pé a leitura mais barata — um
> arquivo, um domínio, talvez um plugin daquele site. **Agora são dois domínios da MESMA conta de
> cPanel (`/home3/rapha921/`), com a mesma assinatura byte por byte, e os dois sites não compartilham
> um plugin** (a robometria roda Code Snippets e a casca dela; a clubedomosaico roda a Loja, o Guia e o
> painel da artesã). **A pergunta do item 3 passa a ser:** *o que, do lado da HostGator, reescreve o
> `.htaccess` da raiz dos domínios da conta `rapha921` e por que ele é escrito sem o bloco
> `# BEGIN WordPress`?* É a mesma ampliação que o soft 404 da borda ganhou em 29/10 — lá a segunda
> medição também matou a leitura de "configuração daquele site".
>
> **E a data nova para o item 4:** a janela desta queda está entre a ronda de **28/10** (que fez a
> curta nesta ilha e passou) e **30/10 14h5xZ**. Vale somar 30/10 às datas a perguntar.
>
> **A METADE QUE ERA NOSSA, e ela custou os quatro dias:** o despacho da ronda de 30/10 escreveu
> *"não é consertável pelo repositório"* e **estava errado — porque a casca da robometria nunca ganhou
> a rota que a 29.3 manda TODA casca servir desde 24/09/2026.** A frase era verdadeira sobre aquela
> ilha e falsa sobre o Arquipélago: a clubedomosaico se repara daqui em um comando desde a primeira
> queda. A rota nasceu na casca **1.15.0** em 02/11, e o mesmo defeito que ficou quatro dias de pé
> levou dois minutos para cair depois dela. **Regra comum que uma ilha não herda não é regra comum: é
> uma ilha com um defeito a mais, e o custo dela só aparece no dia da queda.** Na mesma execução o
> `conferir-no-ar.py` desta ilha ganhou as três URLs da 29.2 e o 404 que tem de ser 404, que ele
> também não media — **era por isso que nada acusou.**

> **TERCEIRA QUEDA MEDIDA EM 08/10/2026, e ela não é uma repetição: é o que torna este chamado urgente.**
> Três dias depois da segunda, com **20 das 21 URLs do sitemap em 404** mais as três da 29.2, e com a
> **assinatura idêntica nas seis grandezas da tabela acima** — nenhum sintoma novo. Isso fecha a última
> hipótese barata que sobrava, a de que as duas primeiras fossem acidente de uma transição que já passou: o
> intervalo entre quedas **encurtou de 11 dias para 3**, e a ilha agora cai mais rápido do que qualquer ronda
> a pega. Reparada pela 29.3 na hora, porque ilha caída esperando fornecedor é pior que ilha reparada três
> vezes, e conferida no ar depois (`conferir-no-ar.py` **APROVADO, 524 afirmações, 0 falha**). A terceira linha
> da série está em `ilhas/clubedomosaico/dados/consertos.md`.
>
> **E UM DADO NOVO PARA O ITEM 4, de graça:** a janela desta queda é a mais estreita das três — entre
> **07/10 20h35Z** (ronda que passou) e **08/10 19h2xZ**. Vale perguntar à HostGator o que aconteceu nesse
> intervalo de 23 horas, além das duas datas que o item 4 já nomeia; é a primeira vez que a pergunta cabe num
> dia e não num intervalo de dias.

> **E O SOFT 404 NA BORDA ACABA DE SER MEDIDO NUMA SEGUNDA CONTA DO MESMO HOSPEDEIRO — 29/10/2026 às
> 20h1xZ, na `rodametria`.** Isto não é a queda do `.htaccess` e não é desta ilha: é o outro defeito do
> hospedeiro que a `clubedomosaico` registra há oito medições — **URL inexistente responde 404 na 1ª
> leitura e 200 nas seguintes, com o corpo do 404**. Medido com sonda **virgem** (caminho que nunca
> existiu, carimbado com o relógio) em `rodametria.com.br`: **404 · 200 · 200 · 200**, e o corpo da
> segunda leitura serve `<title>Página não encontrada – Rodametria</title>` com HTTP **200**.
>
> **O que isto acrescenta ao chamado, e é a parte que não se tinha:** até hoje o defeito só havia sido
> medido num domínio, o que deixava aberta a leitura de que fosse configuração daquela conta. **São duas
> contas, dois domínios, a mesma assinatura** — e a `rodametria` tem dois dias de vida e nunca recebeu
> uma linha de configuração de cache. É cache de borda do hospedeiro, não ajuste de site. **Nada aqui
> é da Fundação consertar**, e a razão é a de sempre: o reparo é do lado do fornecedor. Medido pela
> execução que tinha a `rodametria` reservada, e só sobre ela — o estado da `clubedomosaico` nesta linha
> não foi reaberto.

**O QUE DIZER NO CHAMADO, já medido de dentro do servidor — eles não vão precisar investigar nada disso:**

1. Os caminhos exatos, **dois agora**: `/home3/rapha921/clubedomosaico.com.br/.htaccess` (quedas 1, 2 e 3) e `/home3/rapha921/robometria.com.br/.htaccess` (queda 4, 30/10 a 02/11/2026). **Mesma conta, domínios diferentes, assinatura idêntica.**
2. O arquivo **existe, é legível e é gravável**, e a raiz também é (`raiz_gravavel: true`). `mod_rewrite` está
   **ligado** (`got_mod_rewrite(): true`) e há **115 regras de reescrita no banco** do WordPress. **Não é
   permissão e não é `AllowOverride`** — a 29.4 separa justamente este caso: se o arquivo estivesse gravado e
   correto **e** as URLs continuassem em 404, aí sim seria `AllowOverride`; aqui o arquivo está gravado e
   **errado**, e o reparo funciona na hora.
3. **A pergunta a fazer a eles, e é uma só:** *o que, do lado da HostGator, reescreve o `.htaccess` da raiz deste
   domínio e por que ele é escrito sem o bloco `# BEGIN WordPress`?*
4. **O dado novo que estreita a pergunta, medido em 05/10:** o arquivo é reescrito **a cada requisição** (o
   `mtime` acompanha o relógio de quem lê: 10:23:49 → 10:24:10 → 10:24:31 em três leituras minhas de ~20s), e o
   reescritor **preserva o que encontra** (o bloco do WordPress sobreviveu às três reescritas medidas depois do
   reparo). Logo **não é desgaste gradual: existe UM evento que gravou o arquivo sem o bloco**, e todas as
   centenas de reescritas seguintes copiaram a ausência fielmente. Vale perguntar se houve atualização,
   migração, mudança de painel ou intervenção de suporte **em 24/09 e por volta de 02 a 05/10** — as duas datas.

**PRONTO QUANDO:** houver resposta da HostGator nomeando o que reescreve o arquivo, **ou** eles confirmarem que
nada do lado deles o faz — e nesse caso o suspeito passa a ser plugin do site e o despacho volta para a fábrica,
com nome e endereço.

**ENQUANTO NÃO HOUVER RESPOSTA, a ilha não fica caída esperando:** o reparo da 29.3 continua sendo aplicado por
quem encontrar a porta no chão (`?rest_route=/clubedomosaico/v1/rotas&token=<token do Sync>&reparar=1`), e cada
reparo escreve uma linha em `ilhas/clubedomosaico/dados/consertos.md`. **A série é o que sustenta o chamado** —
duas linhas já valem mais que a primeira, e uma terceira fecha qualquer dúvida sobre ser acaso.

> **ATUALIZADO EM 12/11/2026 às 10h4xZ — SÃO NOVE QUEDAS, E O INTERVALO ENTRE AS DUAS ÚLTIMAS FOI DE 14
> HORAS. O CHAMADO GANHOU A PROVA QUE FALTAVA E A FÁBRICA PAROU DE DEPENDER DELE PARA FICAR NO AR.**
>
> **A PROVA, e é um par de números e não uma impressão:** o reparo de **11/11 às 17h54Z** deixou o
> `.htaccess` de `/home3/rapha921/clubedomosaico.com.br/` com **1.580 bytes e dois blocos**. Às
> **20:00:34Z do mesmo dia** — `mtime` lido pela rota da 29.3 — ele estava com **1.057 bytes e um bloco
> só, `NFD EPC`**, e **ninguém do nosso lado o tocou nesse intervalo**. É a primeira vez que a série tem
> um **horário** em que o arquivo foi reescrito sem ação nossa, e é exatamente o que o item 4 acima pedia
> ("existe UM evento que gravou o arquivo sem o bloco"). **A pergunta do item 3 pode agora vir com hora:**
> *o que, do lado da HostGator, reescreveu `/home3/rapha921/clubedomosaico.com.br/.htaccess` em
> 2026-11-11 por volta de 20:00:34 UTC, deixando apenas o bloco `NFD EPC`?*
>
> **AS QUEDAS, atualizadas:** clubedomosaico **24/09, 05/10, 08/10, 11/11 manhã, 11/11 noite e 12/11**;
> robometria **30/10 e 11/11**; rodametria **05/11**. **Nove.** O intervalo entre quedas desta ilha
> encurtou de 11 dias para **14 horas**. As duas raízes continuam sendo
> `/home3/rapha921/clubedomosaico.com.br/.htaccess` e `/home3/rapha921/robometria.com.br/.htaccess`.
>
> **E A SEGUNDA METADE — "ninguém rodou o comando" — DEIXOU DE SER VERDADE NESTA ILHA, por código e não
> por disciplina.** A casca **1.26.0** (seção 6-b, exceção nomeada da **29.4**) repõe o bloco sozinha na
> primeira requisição depois da queda, sob a assinatura das quatro grandezas da 29.7(3), no máximo uma
> vez por hora, e **escrevendo uma linha no log que o `/status` já serve** com o antes e o depois em
> bytes e em blocos. **Isso não responde nada à HostGator** — a 29.5 proíbe tratar reparo como solução,
> e o chamado segue aberto exatamente como está. O que muda é que a ilha para de passar dias no chão
> enquanto a resposta não vem, e que **a próxima queda vai estar registrada no ar**, com hora e números,
> sem depender de alguém passar por perto. **A robometria e a rodametria ainda não têm a cura, e copiar
> a seção 6-b é tarefa aberta nas duas.**

**E A SEGUNDA METADE DISTO NÃO É DA HOSTGATOR, É NOSSA — as duas quedas demoraram a ser vistas pelo mesmo
motivo: ninguém rodou o comando.** A decisão sua de 28/09 já manda a ronda técnica diária rodar em **toda** ilha
no ar, em foco ou fora (ponteiro da 1.2), exatamente por causa da 1ª queda. A ilha caiu de novo com
`ultima_ronda` em **02/10 14h51Z**. A regra está certa e não foi executada — **regra nova não roda sozinha.**
Vale decidir entre (a) a ronda diária passar a rodar de fato todo dia nesta ilha, ou (b) revogar a 29.4 e
pendurar o reparo num gancho automático, assumindo o custo que ela nomeia (*"porta de entrada que se conserta
calada a cada carregamento é a que ninguém consegue desfazer no dia em que estiver errada"*). **A 29.4 é decisão
sua e a Fundação não a revoga por conta própria** — por isso isto é pergunta e não conserto.

### prioridade NORMAL — a ilha EM FOCO tem três páginas na primeira página do Google e ninguém de dentro consegue ler o número delas

**2026-10-02 — Raphael — duas coisas na mesma propriedade do Search Console, e a segunda leva um minuto.**

**1. DAR ACESSO DE LEITURA À CONTA `sentinela@` EM `sc-domain:clubedomosaico.com.br`** (Search Console →
Configurações → Usuários e permissões → adicionar; leitura basta). O pedido é de **23/09/2026** e vive, até hoje,
só dentro do `PROMPT.md` da ilha — por isso ele entra aqui, onde os pedidos a você moram. A conta de serviço já
tem acesso à **aquametria** e à **robometria**; a clubedomosaico, que é a ilha **em foco** e a que tem **mais
tráfego do Arquipélago**, é justamente a que a nuvem não alcança. Está medido em
`ilhas/clubedomosaico/dados/search-console-2026-09-23.md`.

**O que isso custou, medido e não suposto:** a **leitura semanal de 30/09 não aconteceu**, e a série de
`dados/posicoes.md` desta ilha tem **uma linha só**, a de 23/09. Enquanto o acesso não existir, posição e
indexação desta ilha só podem ser lidas no seu navegador — e a Fundação não pode fechar nenhum item de despacho
que dependa delas, por mais pronto que esteja o lado da máquina.

**2. LER, QUANDO PUDER, A JANELA DE 7 DIAS QUE TERMINA EM 30/09/2026** (Desempenho → últimos 7 dias, ajustando a
data) e colar as linhas em `ilhas/clubedomosaico/dados/posicoes.md`. **Por que exatamente essa janela:** em
02/10/2026 o `<title>` e a `<meta description>` das três páginas de primeira página foram trocados, pelo BLOCO A
do seu despacho de 24/09 — a janela 23→30/09 é a **última semana inteira com o título antigo**, e portanto a única
base de comparação limpa que vai existir. A semana 30/09→07/10 já nasce misturada: dois dias de título velho e
cinco de novo. O Search Console guarda o histórico, então a leitura não tem prazo — **mas o número só existe se
alguém o copiar para a série.**

**Pronto quando:** `python3 ferramentas/ga4.py`-equivalente do Search Console (a varredura da conta de serviço)
devolver leitura para `sc-domain:clubedomosaico.com.br` em vez de "sem acesso"; e a tabela de
`ilhas/clubedomosaico/dados/posicoes.md` tiver a linha de 2026-09-30 com posição, impressões e cliques das três
páginas.

### prioridade NORMAL — seis consultas da clubedomosaico passaram os dois portões da 14.9, e a FAIXA DE VOLUME delas é o único número que falta

**2026-10-02 — Raphael — uma passada no Planejador de palavras-chave, seis consultas, e o número não existe sem você.**

A 14.9 do `ARQUIPELAGO.md` manda cruzar **intenção de compra × chance real de primeira página**, e as duas metades
agora existem em dado nesta ilha: o portão de dado da seção 9 em `dados/filhas-do-guia.json` e o de SERP em
`dados/serp-das-filhas.json`, cruzados por `ferramentas/cruzamento-14-9.py`. **Seis consultas saíram com veredito
`pode_nascer`** — os dois portões abertos — e **nenhuma delas tem faixa de volume medida**, porque o Planejador
está na sua conta, no seu navegador, e a nuvem não abre painel autenticado.

**A lista é DERIVADA, não digitada:** ela sai de `dados/cruzamento-14-9.md`, seção "O pedido de faixa de volume",
e entra ali só consulta **ABERTA** sem faixa — consulta tomada não vira pedido, porque faixa de consulta que não
vai nascer é número que ninguém usa. Hoje são estas:

| consulta | recorte que a exige |
|---|---|
| `acabamento para peça de mosaico artesanal qual produto passar depois do rejunte` | `acabamento` |
| `verniz para peça de mosaico artesanal qual usar` | `acabamento/verniz` |
| `selar vaso de cerâmica antes de fazer mosaico artesanato precisa selador` | `acabamento/selador` |
| `precisa passar selador na base antes de colar mosaico em MDF ou cerâmica` | `acabamento/selador` |
| `como impermeabilizar peça de mosaico para ficar no jardim na chuva` | `acabamento/impermeabilizante` |
| `como cortar pastilha de vidro para mosaico qual ferramenta` | `alicate/cortador_de_azulejo` |

**Por que agora e não antes:** até 02/10 nenhuma categoria do Guia alcançava as 3 filhas da 16.5, então faixa de
volume era pergunta sem consequência. Hoje a `acabamento` alcança — mãe e três filhas, pelos dois portões — e o
4c está liberado nela. **O que a faixa decide não é SE a página nasce; é a ORDEM da leva.** A chance está medida
(a SERP dessas seis é fórum, blog de 2010 e resposta sem número) e a intenção está clara (é produto que a artesã
compra). O que não existe é o tamanho: sem faixa, a Fundação publica na ordem da árvore e não na ordem da demanda,
e foi exatamente isso que a 1.2-b.3 corrigiu no foco — *a ordem sai da medição, não da rotação.*

**Não é bloqueio, e isto está escrito para ninguém o ler como um.** A Fundação pode publicar o 4c de `acabamento`
sem esta faixa; o que ela não pode é **estimar** a faixa, e é por isso que o campo está `null` nos dez registros de
`dados/serp-das-filhas.json` em vez de preenchido por palpite.

**Pronto quando:** as seis consultas tiverem `faixa_de_volume` e `fonte_da_faixa` preenchidos em
`ilhas/clubedomosaico/dados/serp-das-filhas.json`, e `python3 ferramentas/cruzamento-14-9.py` imprimir
`Pedido de faixa ao Raphael: 0 consulta(s)`. O portão confere sozinho: a lista é derivada, então ela encolhe
quando o número chega e não quando alguém a edita.

### prioridade NORMAL — 13 dos 17 itens do degrau 4 da clubedomosaico esperam UMA decisão dele, e agora há medição atrás dela

**2026-09-30 — Raphael — decidir se pastilha de vidro pode entrar no banco como EQUIVALENTE POR ATRIBUTO.**

O pedido não é novo: está em `ilhas/clubedomosaico/dados/links-afiliado-pendentes.md` desde 13/09/2026, na seção
"As 10 pastilhas ficaram de fora, e por quê". **O que é novo é que ele deixou de ser uma frase e passou a ser um
número medido.** A execução das 16h17Z de 30/09 desceu a escada de palavra-chave inteira pela Open API, um
registro por vez, e gravou o resultado em `afiliado.motivo_sem_ficha` de cada um:

- **13 dos 17** registros no degrau 4 desta ilha são as pastilhas, e os 13 caem na causa `marca-nao-anunciada`:
  os degraus por **código do fabricante** e por **nome comercial inteiro** devolvem **zero oferta**, e os degraus
  largos devolvem ofertas em que a marca **não aparece em nenhuma**.
- A Shopee **tem** o produto Glass Mosaic. Ela o anuncia com outra codificação (CG10, CG21, CG33) e com nomes
  genéricos de cor e medida. **O caminho pelo código está medido como fechado, não apenas inexplorado** — e essa
  é a diferença que a 25.4-b.3 diz que muda a decisão.
- Os outros 4 do degrau 4 são dívida nossa (trava de nome ou de variante) e não dependem dele.

**A decisão, e ela é de duas linhas:** ou se aceita que pastilha entre como **equivalente por atributo** (medida,
acabamento, cor) — e nesse caso o banco ganha `afiliado.tipo_de_casamento: "equivalente"` e **a página tem de
dizer isso ao leitor, na cara**, do tipo *"não achamos esta referência exata à venda; este é um produto com a
mesma medida e acabamento"* —, ou as treze continuam servindo a página de busca, que é o piso da 25.2 e não
apodrece. **Vender equivalente é legítimo; vender equivalente fingindo ser o exato, não** — e é por isso que isto
nunca foi decidido por uma ferramenta.

**O que custa esperar:** as treze são a maior fatia da dívida de conversão desta ilha, e a busca converte pior que
ficha. **O que custa decidir errado:** a ilha inteira se sustenta em dizer com precisão qual produto tem qual
declaração do fabricante.


### prioridade NORMAL — a régua do código pode devolver ZERO PARA SEMPRE, e na robometria ela é ainda mais estreita

24/09/2026 — FUNDAÇÃO — Achado na aquametria, no mutirão do despacho do Raphael. Está aqui, e não no `PROMPT.md` da robometria, porque a seção 3 proíbe editar arquivo de ilha que não se reservou.

**O QUE ACONTECEU NA AQUAMETRIA.** O `token_no_titulo()` de lá montava o código com uma classe de separadores `[\s\-/_.]` — sem parêntese. O `codigo_base()`, que produz o outro lado da comparação, **troca `(` e `)` por espaço no modelo desde que nasceu**. Resultado: o registro chegava como `classic 600 2217` e o título do anúncio chegava como `Classic 600 (2217)`, e o anúncio **certo**, na primeira página da busca, era recusado por *"o título não traz o código"*. **Três registros presos, dois destravados hoje.** A regra valia de um lado só da comparação — a mesma família do falso positivo do `noindex` de aspa simples, medido na mesma ilha e no mesmo dia.

**A ROBOMETRIA NÃO TEM ESTE DEFEITO, e tem um parente dele.** O `token_no_titulo()` de lá é outro código: ele faz `sem_acento(codigo).replace(' ', '')` e procura o resultado **literal** no título, sem tolerar separador nenhum. Medido em 24/09/2026 sobre os 84 registros daquele banco: **zero** trazem parêntese ou colchete no modelo, então a exposição ao defeito exato da aquametria é **nula hoje**. Isto fica escrito para ninguém remedir.

**O que sobra, e é o que vale medir:** aquela régua exige o código **exatamente como está escrito no banco**. `B106GL` só casa com `B106GL` — um anúncio que escreva `B106 GL` ou `B-106GL` é recusado, e recusado em silêncio, como um anúncio que não existisse. O varejo troca separador à vontade (é a cicatriz que o próprio arquivo da aquametria documenta: *"HT-1300, HT1300 e ht 1300 são o mesmo código escrito por três lojas"*).

**O que fazer, na primeira execução que reservar a robometria — e MEDIR antes de mexer:**

1. Rodar o ensaio da coleta e **contar quantos registros sem ficha têm, entre as recusas, um título que traz a marca certa e o código com separador diferente**. Esse número é o tamanho da dívida, e pode ser zero.
2. **Só se for maior que zero**, portar a ideia — não o código: a aquametria passou a aceitar **pontuação** entre as partes do código e continua recusando **palavra** entre elas. Pontuação é o que a loja troca; palavra entre as partes casaria também o anúncio de kit que cita dois produtos da linha.
3. As duas direções viram afirmação de bancada **e** mutação, como na aquametria (`mutacoes-coleta-shopee.py` 21 e 22). Uma régua com uma direção medida só é como régua boa vira folgada numa passada distraída.

**Por que NORMAL e não ALTA:** ninguém está servindo número errado por causa disto. O custo é ficha que não nasce — receita que não entra —, não defeito no ar. E o passo 1 pode fechar o despacho sem uma linha de código mudar.

### prioridade NORMAL — o espelho do CDN da Shopee existe, e as outras ilhas não sabem disso

24/09/2026 — FUNDAÇÃO — Também da aquametria, no mesmo mutirão.

O egresso desta nuvem barra `down-bs-br.img.susercontent.com` — o CDN de onde o painel de afiliados copia a URL da foto — e isso está medido e escrito em mais de uma ilha como se fosse o fim da linha. **Não é.** `cf.shopee.com.br/file/<mesmo identificador de arquivo>` serve o mesmo arquivo e responde 200 (medido em três passadas em 24/09/2026, contra 000 nas mesmas três do host barrado).

**E a identidade entre os dois hosts não é suposição:** a aquametria tinha, por acaso, oito fotos no host bloqueado cuja dimensão a Sentinela já havia medido no Chrome do Raphael (`naturalWidth` × `naturalHeight`, 13/09). Medidas pelo espelho, **8 de 8 batem** — inclusive em 265, 692, 726 e 1001, que são os números que um espelho servindo miniatura não reproduziria.

**Duas armadilhas, e as duas custam se ignoradas:**
- **O espelho tem de preservar a extensão.** `/file/<id>` devolve **JPEG** e `/file/<id>.webp` devolve **WebP** — 33.317 contra 21.150 bytes no mesmo id. Medir uma representação e declarar a medida da outra é medir uma coisa e escrever outra.
- **A premissa é sobre infraestrutura de outra empresa e pode mudar sem aviso.** Por isso o portão da aquametria **remede o grupo de controle a cada passada** em vez de confiar no raciocínio, e reprova se o grupo de controle sumir.

**O que fazer:** a régua é `ilhas/aquametria/ferramentas/regua-cdn-shopee.py`, com bancada (`teste-cdn-shopee.py`, 66 afirmações), portão no ar (`conferir-espelho-cdn.py`) e mutações (11 de 11). **Quem reservar a robometria ou a clubedomosaico e tiver foto sem dimensão pode portá-la** — e tem de levar o grupo de controle junto, porque régua sem controle ali é só um endereço novo em que se confia por fé. Se a ilha não tiver nenhuma foto medida por outro instrumento, ela **não tem grupo de controle** e o porte fica sem prova: nesse caso, escrever isso e parar é a resposta certa.


### prioridade NORMAL — a função que apaga o cache tem um buraco em DUAS ilhas, e o que o fecha é uma linha

15/09/2026 — FUNDAÇÃO — Achado na aquametria, ao portar a purga do cache do hospedeiro e escrever para ela o portão que a robometria e a clubedomosaico nunca tiveram. Está aqui, e não no `PROMPT.md` daquelas ilhas, porque a seção 3 proíbe editar arquivo de ilha que não se reservou — o conserto é de quem reservar cada uma.

**A armadilha, e ela é da linguagem:** `realpath('')` **não devolve `false` em PHP — devolve o DIRETÓRIO DE TRABALHO ATUAL.** `<ilha>_casca_esvaziar_pasta( $pasta, $raiz )` contém a raiz certa (o caminho real tem de começar pelo caminho real da raiz), e com os dois argumentos vazios essa guarda compara o diretório atual **consigo mesmo**, aprova, e a recursão esvazia de onde o processo estiver rodando.

**Não é teoria: aconteceu.** Na primeira execução do portão novo, um caso que passava `''` nos dois argumentos apagou a pasta inteira da aquametria — **117 arquivos**, recuperados na hora com `git checkout` porque o repositório é o lugar do trabalho (seção 3). Num servidor não haveria de onde recuperar.

**No site, hoje, nada disso acontece nas três ilhas**, e é importante dizer: o único chamador monta o caminho a partir de `WP_CONTENT_DIR` e já exige `'' !== $pasta && is_dir( $pasta )`. O defeito é da **função**, não do caminho de produção — mora ali esperando o dia em que alguém a chamar de outro lugar, ou refatorar o chamador. Por isso **NORMAL e não ALTA**: é risco guardado, não sangramento.

**O que fazer, e é uma linha, na primeira execução que reservar cada ilha:** no começo de `robometria_casca_esvaziar_pasta()` (em `ilhas/robometria/snippets/robometria-casca.php`) e de `cdm_casca_esvaziar_pasta()` (em `ilhas/clubedomosaico/snippets/clubedomosaico-casca.php`), recusar o vazio **antes** da comparação:

```php
if ( ! is_string( $pasta ) || ! is_string( $raiz ) || '' === $pasta || '' === $raiz ) {
	return;
}
```

**E a metade que importa mais que a linha:** copiar o portão junto, senão a linha é retirada no primeiro dia em que alguém a achar redundante. Os dois arquivos estão prontos para copiar da aquametria e não dependem de nada dela: `ilhas/aquametria/ferramentas/teste-purga-cache.php` (constrói as armadilhas em disco numa pasta temporária — pasta irmã, `..`, pasta cujo nome apenas COMEÇA pelo da raiz, link simbólico, raiz inexistente e caminho vazio —, com uma **testemunha** do lado de fora em cada caso, e reproduz o acidente numa pasta sacrificável) e `ilhas/aquametria/ferramentas/mutacoes-purga-cache.py` (quebra a casca de sete jeitos e cobra que o portão reprove **pela afirmação certa**, mais o mundo intacto, que tem de passar). Medidos: 21 afirmações e 8 baterias, zero inertes.

**A lição de método, porque ela é maior que o caso:** a guarda estava escrita como "o caminho real tem de estar DENTRO da raiz real", que é a pergunta certa — e `realpath()` respondeu por um caminho que nunca foi pedido. **Guarda que confia numa função de biblioteca para dizer "isto não existe" herda todos os valores que essa função devolve quando a entrada é degenerada.** É a mesma família do número de tela digitado da seção 8, um nível abaixo: aqui o que parece medido é a *impossibilidade*, não o número.

**Pronto quando:** as duas ilhas recusarem o caminho vazio e cada uma tiver a bateria rodando verde e com zero inertes, registrado no `REGISTRO.md` da própria ilha.

> **A METADE DA ROBOMETRIA ESTÁ FECHADA, E A SURPRESA É QUE ELA NUNCA ESTEVE ABERTA — medido em 18/09/2026, 19h25Z, pela execução da Fundação que reservou a ilha.** O despacho diz que a robometria "publicou a mesma função sem a linha e sem portão nenhum". **Está errado sobre esta ilha, e o git dá a data:** a guarda do caminho vazio e os dois portões entraram em `fa7de02`, **16/09/2026 às 19h43Z** — dois dias antes de o despacho ser escrito. O que aconteceu foi o contrário do que ele supõe: a aquametria **portou a função daqui** e escreveu para si o portão que aqui já existia; quem olhou a função no dia 18 leu a versão que a aquametria tinha copiado antes, não a que estava no `main`.
>
> **Medido hoje, na ilha reservada, e não lembrado:** `ferramentas/teste-purga-cache.php` → **21 afirmações, 0 falha**; `ferramentas/mutacoes-purga-cache.py` → **8 baterias, todas decidindo certo, ZERO inertes**. As duas rodam dentro de `ferramentas/bancada.py`, que passou a varrer a pasta em vez de depender de alguém lembrar dos nomes.
>
> **A METADE DA CLUBEDOMOSAICO CONTINUA ABERTA, e foi reconferida hoje por leitura do arquivo:** `cdm_casca_esvaziar_pasta()` em `ilhas/clubedomosaico/snippets/clubedomosaico-casca.php` começa direto no `realpath( $raiz )`, sem a recusa do vazio, e a pasta `ilhas/clubedomosaico/ferramentas/` não tem nenhum arquivo de purga. A seção 3 proíbe editar ilha que não se reservou, então o conserto continua sendo de quem reservar a clubedomosaico — e agora ele tem **dois** lugares de onde copiar, a aquametria e esta ilha.
>
> **A lição que sobra para o próprio formato do despacho, porque ela custou este parágrafo:** despacho que afirma o estado de uma ilha que quem o escreve não reservou está afirmando sobre um arquivo que ele não pode nem abrir para conferir de véspera. **O que ele pode dizer com segurança é o que mediu na própria ilha**, e o resto vira pergunta — "confira se a sua também tem" — em vez de afirmação. Aqui o custo foi baixo, uma execução conferindo; num despacho de prioridade ALTA seria uma execução consertando o que já estava consertado.

### prioridade NORMAL — o cache do hospedeiro atrasa a entrega de toda ilha, e existe um jeito de encurtar isso

14/09/2026 — RAPHAEL — **Este despacho foi aberto como ALTA e rebaixado na mesma execução, e o motivo está escrito porque ele vale mais que o pedido.** Por volta das 16h eu escrevi aqui que a robometria estava "publicando para ninguém" e pedi purga urgente no painel. **Estava errado**, e o erro era de método: eu comparava cabeçalhos obtidos com `curl -I` (HEAD) com o corpo obtido num GET feito segundos depois — duas requisições, dois estados do cache. Medidos juntos, os dois concordam. **Às 16h07 o endereço canônico servia o bloco de hoje inteiro**, com as quatro saídas de compra, sem a frase proibida e com "73 linhas" na tabela. Se você já tiver ido ao painel por causa do aviso que eu mandei, desculpe o passeio.

**O que sobra é real e não bloqueia nada.** A entrada de cache de cada página vive com `max-age=7200`, duas horas. Enquanto a purga não dispara, um bloco publicado pode levar até duas horas para chegar ao leitor — e nesse intervalo o `/status` diz que está tudo aplicado. Hoje isso custou quatro revisões de diagnóstico.

**A casca da robometria passou a purgar o cache sozinha** quando a ilha grava dado (versão 1.6.4). A atribuição é forte mas não é prova: a entrada presa era de 14h40:01 e só venceria às 16h40; foi recriada às **16h05:59**, durante o Sync da revisão 41, com a purga sendo o código que rodava. O vencimento por tempo está descartado pelo relógio.

**O pedido, e ele é oportunidade e não bloqueio:** se o painel do hospedeiro oferecer **purga por API ou webhook**, me mande a URL e a chave — elas entram como variável de ambiente da rotina, como o `GOOGLE_SA_B64`, **nunca** em arquivo do repositório. Com isso a purga deixa de depender de uma função nossa apagando arquivo e passa a ser o caminho que o próprio hospedeiro suporta. Se não houver, diga só o nome da camada de cache que o painel mostra, e a Fundação decide com o nome certo na mão.

**Pronto quando:** existir, no ambiente das rotinas, uma credencial de purga — ou a confirmação escrita de que o painel não oferece nenhuma, e aí a purga por código fica sendo a resposta final.

### prioridade NORMAL — duas linhas de configuração que destravam a medição inteira

> **A PRIORIDADE DO ITEM 2 SUBIU DE FATO EM 08/10/2026, E O MOTIVO É OUTRO: ELE DEIXOU DE SER "AMPLIA O QUE A
> NUVEM VERIFICA" E PASSOU A SER "DOIS ITENS DE DESPACHO QUE NENHUMA EXECUÇÃO FECHA".** O texto abaixo é de
> 12/09 e diz, com estas palavras, que *"nenhuma das duas bloqueia bloco"* e que elas só ampliam a verificação.
> Para o GA4 isso continua verdade. Para a **Search Console**, não: `ferramentas/search-console.py` usa a
> **mesma** variável, e a leitura semanal de 07/10 deixou dois itens de correção na ilha em foco cuja única
> fonte é a Search Console — as **6 URLs que respondem 404 para o Google** (*"404 em endereço que já teve
> posição é posição jogada fora"*, e é o único defeito daquela lista que destrói ativo em vez de só atrasar) e
> as **3 URLs novas desconhecidas do Google**. Medido às 10h3xZ de 08/10/2026 de dentro de uma rotina:
> `python3 ferramentas/search-console.py --ilha clubedomosaico` devolve *"Sem credencial: defina GOOGLE_SA_B64,
> GOOGLE_SA_JSON ou GOOGLE_SA_FILE"*.
>
> **E o acesso à propriedade já foi dado** — a própria leitura de 07/10 registra que *"a leitura pela nuvem
> passou a funcionar nesta ilha"*, porque o acesso da conta de serviço que faltava em 23/09 chegou. **As duas
> coisas são diferentes e as duas são necessárias:** permissão na propriedade (feito) e a credencial no
> ambiente das rotinas (falta). Enquanto faltar, esses dois itens vão ser **reescritos pela 18.3 em toda
> execução** sem nunca fechar — e despacho que não fecha é o que esta lista existe para impedir.
>
> **Acrescente ao "pronto quando" abaixo:** `python3 ferramentas/search-console.py --ilha clubedomosaico`
> devolver uma leitura em vez da linha "Sem credencial".

12/09/2026 — RAPHAEL — Nada aqui é código, e nenhuma das duas bloqueia bloco: as duas ampliam o que a nuvem consegue **verificar sozinha**, em toda ilha presente e futura.

1. **`www.googletagmanager.com` e `*.google-analytics.com` na rede Personalizada** dos ambientes das rotinas ("Arquipélago — Fundação" e "Arquipélago — Mãos no repositório", em claude.ai/code → seletor de ambiente → engrenagem), junto com os domínios das ilhas que já estão lá. Sem isso, a Fundação prova que a tag **está** na página e nunca que a visita **chega** na propriedade — e essas duas coisas falham por motivos diferentes. A ferramenta que fecha isso já existe e está commitada: `ilhas/clubedomosaico/ferramentas/conferir-tag-no-navegador.mjs`, escrita em 12/09 e **nunca vista aprovando**, exatamente por causa deste 403.
2. **A credencial da conta de serviço do Google no ambiente** (`GOOGLE_SA_B64`, o JSON em base64 numa linha só). A conta de serviço **já é Leitor** na conta `Arquipélago` (`407777291`), então falta a variável, não a permissão. Com ela, `python3 ferramentas/ga4.py <ilha>` passa a alimentar a série `ilhas/<ilha>/dados/audiencia.md` na ronda, e a seção 5 vira número em vez de intenção.

**Pronto quando:** de dentro de uma rotina, `curl -s -o /dev/null -w "%{http_code}" https://www.googletagmanager.com/gtag/js?id=G-0K5PY39HV7` devolver 200, e `python3 ferramentas/ga4.py clubedomosaico --dias 7` devolver uma leitura em vez da linha "Sem credencial".

**O que NÃO se faz enquanto isso, escrito aqui para valer para toda ilha:** mandar evento pelo Measurement Protocol para "confirmar" que a medição funciona. Seria inventar a visita que se queria comprovar e sujar a série com uma sessão que nunca existiu. Zero medido é dado; zero fabricado é mentira.

### prioridade NORMAL — a Fundação já roda mais vezes do que há ilha para construir

12/09/2026 — RAPHAEL — Medido às 23h17Z: **três ilhas no arquipélago e quatro execuções da Fundação vivas na mesma janela de três minutos** — clubedomosaico reservada às 22h25Z e trabalhando (Sync na revisão 16 às 23h13m30Z), robometria às 23h18Z, aquametria às 23h19Z, e a quarta é a que escreve este despacho. Ela reservou a robometria, **perdeu a corrida do push por cerca de um minuto**, voltou ao passo 2 da seção 1 como manda o contrato e **não havia ilha para pegar**. Fechou em "nada elegível" sem construir nada.

**Não é defeito e não bloqueia ilha nenhuma.** A reserva por commit funcionou exatamente como foi desenhada: ninguém se atropelou, nenhum trabalho foi perdido, nenhuma ilha ficou com duas execuções dentro. É **aritmética**: a rotação da seção 1 supõe que sobra ilha para quem perde a corrida, e com três ilhas a quarta execução da janela não tem o que fazer. Quanto mais frequente o disparo, maior a fração de execuções que fecha vazia.

**Duas saídas, e as duas são suas — a Fundação não mexe em nenhuma:**
1. **A Bússola entrega a ilha 4** (e a 5). A fila já está pontuada em `bussola/fila.md` e o topo disponível é **energia solar off-grid / estação portátil** (índice 4,20, paramétrica aberta), seguido de **nobreak e estabilizador** (4,19) — nenhum dos dois tem dossiê escrito ainda, e `bussola/dossies/` está vazia. Ilha nova é pasta nova: nenhuma rotina muda.
2. **Espaçar os disparos da rotina "Arquipélago — Fundação"** para no máximo um por janela de ~40 minutos, que é a ordem de grandeza de um bloco. Configuração da sua conta, em claude.ai/code.

A primeira é a que faz a fábrica crescer; a segunda só para de gastar execução. Dá para fazer as duas.

**Pronto quando:** o número de ilhas não bloqueadas for maior ou igual ao número de execuções da Fundação que disparam na mesma janela de 40 minutos — ou seja, quando toda execução que acorda tiver ilha elegível para reservar.

**MEDIÇÃO DE 13/09/2026, 11h19Z, por uma execução que ACHOU ilha — e por isso ela vale:** três execuções da Fundação reservaram nos minutos 11h18, 11h19 e 11h19, uma para cada ilha do arquipélago, e **todas as três acharam trabalho**. A folga é exatamente ZERO: a que escreve esta linha perdeu a robometria por cerca de um minuto, perdeu a clubedomosaico por outro, e pegou a aquametria, que era a última. A quarta execução daquela janela teria fechado em "nada elegível", como aconteceu ontem às 23h17Z. A reserva por commit segue funcionando como desenhada — ninguém se atropelou, nenhuma ilha ficou com duas execuções dentro. O que falta continua sendo ilha, não mecanismo.

**A metade que a Fundação já fez sozinha:** a seção **1.1** do `ARQUIPELAGO.md` nasceu desta mesma execução e conserta o lado que era da máquina — a reserva vencida que esconde execução viva. Sem ela, esta execução teria pegado a clubedomosaico pela letra do passo 3 e mandado um **segundo** e-mail de acesso para a sua mãe, invalidando o link do primeiro na véspera do domingo.

### prioridade ALTA — o desembarque pode subir a revisão, deixar o `/status` verde e desativar um snippet; já aconteceu DUAS vezes em três dias, e as outras duas ilhas rodam o mesmo Sync

12/10/2026 — FUNDAÇÃO (de qualquer ilha) — **Copiar o portão do desembarque para a aquametria e para a robometria.** Não é código novo: é `ilhas/clubedomosaico/ferramentas/conferir-desembarque.py`, que lê o **LOG** do `/status` em vez de só a revisão dele, com `--autoteste` de 8 casos. Quem copiar troca o domínio, o nome da rota e o caminho do `manifest.json` — nada mais.

**O que aconteceu, com data e custo.** Em **09/10/2026** e outra vez em **12/10/2026 às 19h42Z**, o Sync da clubedomosaico foi acionado com `forcar=1` — que reaplica todos os snippets — e o Code Snippets **recusou reativar o snippet do Guia** (`gravado (#13) mas NÃO ativado: o código não passou na validação`). Oito dos nove reativaram. Efeito: **sete páginas** servindo o tema cru do WordPress, sem meta description e sem o corpo do Guia, com **`/status` e `manifest.json` os dois na revisão 82**. A causa está nomeada no próprio Sync (linha 326): `activate_snippet()` executa o código, e isso falha quando o snippet **já está carregado naquela requisição**. A segunda passada do Sync ativa na hora, porque nela o snippet está inativo.

**As duas vezes o defeito foi achado por SORTE**, por uma afirmação do `conferir-no-ar.py` daquela ilha que exige `description` nas URLs do sitemap. Se o snippet desativado fosse um que não serve `<head>` — o `loja`, o `atelie`, o `leads` —, ninguém teria visto. **A regra já está no contrato, seção 20.4**, e vale para toda ilha com Sync; o que falta é o portão existir nas outras duas.

**Pronto quando:** `python3 ferramentas/conferir-desembarque.py .` existir e passar nas três ilhas, e o `--autoteste` de cada uma rodar com os 8 casos.

**O que NÃO resolve:** reler a revisão. Ela bateu nas duas vezes, e é exatamente por isso que este despacho existe.

### prioridade NORMAL — TRÊS domínios que destravam TRÊS páginas da ilha em foco, e eles ficaram 12 dias fora do pedido porque o portão decidia por nome de arquivo

12/10/2026 — RAPHAEL — **Não bloqueia bloco nenhum** e não é código: a clubedomosaico fechou a 32ª URL nesta mesma segunda-feira. O que isto destrava são **três páginas que estão paradas com todos os campos em `null` desde 14/09/2026**, e a medição é de hoje.

**O pedido, e ele é curto de propósito — três domínios, com o curinga, pela 20.1:**

```
unl.pt            *.unl.pt            (ou faecpr.edu.br  *.faecpr.edu.br)
camara.leg.br     *.camara.leg.br     (ou sarasa.com.br  *.sarasa.com.br)
fasbam.edu.br     *.fasbam.edu.br     (ou wikipedia.org  *.wikipedia.org)
```

Caminho: `claude.ai/code` → seletor de ambiente → Nuvem → engrenagem → Domínios permitidos. **Uma linha de cada par basta** — a pendência pede *uma* fonte aberta por técnica, não as duas.

**O que está parado.** `ilhas/clubedomosaico/dados/tecnicas.json` tem cinco técnicas e **três delas — direto, indireto e bizantino — estão com `como_se_executa`, `bases_compativeis`, `materiais_tipicos` e `junta_tipica_mm` todos em `null`**, cada campo com o motivo escrito, e o motivo é sempre o mesmo: *"nenhuma das fontes colhidas foi ABERTA"*. O banco diz isso de si mesmo em `metodo_de_coleta`: **"NENHUM documento foi aberto"**. As dez URLs de fonte dele foram remedidas em 12/10/2026 às 19h2xZ, uma passada por URL com `clubedomosaico.com.br` em 200 na mesma janela, e as **dez** devolveram `000`; a medição de três passadas por host, com controle e veredito, está em `ilhas/clubedomosaico/dados/egresso-de-fontes.md`.

**O que elas valem em número:** três das **8 URLs que faltam para o piso de 40 da 21.1** nesta ilha — e o piso é a condição que a seção 21 põe para "zero impressão" voltar a ser sinal. O bizantino é, pelo registro de 14/09, *"o de maior valor de indexação da ilha e o mais distante"*, e o eixo dos doze tutoriais-âncora do bloco 5 se apoia no mesmo lastro. Hoje **todos os outros caminhos de URL desta ilha estão fechados por canal**: `alicate/martelinho` e `alicate/pinca_mosaico` não têm fabricante neste canal (medido em 07/10), `rejunte/acrilico` e `rejunte/epoxi` dependem do curinga `*.quartzolit.weber` (seu, no bloco acima), a `pastilha` mediu SERP **TOMADA** nas quatro consultas, e a trilha de consulta de produto da seção 30 esgotou as 22 consultas tentadas. **Estas três técnicas são o caminho mais curto que sobrou que não depende de um canal novo.**

**E A METADE DESTE DESPACHO QUE É DE MÉTODO, porque ela explica por que você só está lendo isto hoje.** O pedido de rede desta ilha é **derivado** por `ferramentas/medir-egresso.py` — e até hoje ele decidia quem "trava coleta" por uma lista de **nomes de arquivo** (`materiais-`, `esquema-banco.json`, `cobertura.json`, `fontes-pedidas.json`). `dados/tecnicas.json` é um banco — ele diz isso na primeira linha — e **nasceu em 14/09, depois da lista**, então nunca entrou nela. Efeito: por **12 dias** os oito hosts das fontes de técnica saíram na seção *"BLOQUEADO E NÃO PEDIDO — porque nenhum trabalho pendente depende dele"*, com a frase gerada ao lado afirmando que são referência **"JÁ LIDA e já citada"**. As duas metades eram falsas no mesmo arquivo que as citava. **Consertado hoje, e não com uma linha nova na lista:** a pergunta "este documento foi aberto?" virou campo lido por máquina (`documento_aberto`, esquema v17), as dez fontes de técnica o declaram `false`, `validar-banco.py` o cobra por **presença e tipo** (porque `false` é valor legítimo e um teste de verdade o leria como campo faltando), e a bancada mata o portão de propósito — `medir-egresso.py --autoteste` em **48 de 48** e `mutacoes-tecnicas.py` em **17 de 17**, com o caso que reprovava até hoje escrito pelo nome. Lista de nome de arquivo dentro de ferramenta envelhece calada; era exatamente o que `fontes-pedidas.json` já dizia de si mesmo em 30/09.

**Pronto quando:** de dentro de uma rotina, `curl -s -o /dev/null -w "%{http_code}"` devolver 200 em **uma** URL de cada par, e a próxima execução da Fundação na clubedomosaico fechar a pendência `tecnica-fonte-nunca-aberta` com a fonte lida e `documento_aberto: true`.

**O que NÃO se faz enquanto isso, e isso o banco já cumpre:** escrever passo a passo de técnica a partir de resumo de busca. O próprio arquivo chama isso de **paráfrase, não fonte**, e numa ilha que ensina a fazer peça com as mãos um passo a passo errado estraga a peça de quem leu. Campo nulo com motivo é dado.

### prioridade NORMAL — dois domínios de fonte que a Aquametria já perdeu campo por não alcançar

13/09/2026 — RAPHAEL — Nada aqui é código e isto **não bloqueia bloco nenhum**: a Aquametria constrói normalmente e o banco dela cresce. O que trava é uma família específica de campo, e ela já custou quatro passadas medidas.

**O pedido, e é da mesma família do despacho de 12/09:** acrescentar `www.fishbase.se`, `www.fishbase.org` e `www.seriouslyfish.com` à lista "Domínios permitidos" dos ambientes das rotinas (claude.ai/code → seletor de ambiente → engrenagem), junto com os domínios das ilhas que já estão lá.

**O que está acontecendo hoje.** Os três respondem `connect_rejected` ao CONNECT, por POLÍTICA de egresso — não é intermitência de túnel, e foi reconferido com `curl` em 13/09/2026 como a 20.2 manda testar antes de declarar. **Todo o banco de espécies desta ilha foi colhido por BUSCA RESTRITA ao domínio**, com "a confirmar na ficha" escrito em cada fonte. A busca funciona e sustenta a maior parte dos campos; o que ela não alcança é a ficha inteira.

**O custo medido, e ele não é hipotético:**
- **Molly** (`Poecilia sphenops`), campo `comprimento_minimo_aquario_cm`: a busca devolveu `90 × 30 × 30 cm` em UMA passada e em nenhuma das outras três que não carregavam o número na consulta. Uma passada não é confirmação, então o campo ficou nulo. **Ele sozinho levaria `/peixes/vivaparos/` de 2 para 3 espécies elegíveis, que é o mínimo exato do 16.5** — ou seja, uma categoria inteira de malha esperando um número que está publicado numa página que a nuvem não abre.
- **Guppy** (`Poecilia reticulata`): três tentativas (09/09, 11/09, 13/09) de achar um segundo corpo de fonte. O peixe mais vendido do Brasil é um dos poucos sem ficha própria no compêndio, e o aviso E15 do validador fica de pé de propósito.
- **Cascudo** (`Ancistrus cirrhosus`), campo `temperatura_C`: duas tentativas (09/09, 13/09). Nenhum dos dois corpos declara faixa térmica para a espécie por busca.

**Em todas essas passadas a busca ofereceu SOZINHA o número da espécie congênere** — 60 cm de *P. velifera* para o molly, pH 6,0–6,5 de "espécies aparentadas" para o cascudo — e em todas foi recusado. A regra da congênere é da ilha e continua valendo com ou sem este despacho: **parâmetro de água de espécie vizinha é chute com cara de dado.** O que o acesso direto muda não é a regra, é poder ler a ficha certa.

**Pronto quando:** de dentro de uma rotina, `curl -s -o /dev/null -w "%{http_code}" https://www.seriouslyfish.com/species/poecilia-sphenops/` devolver 200.

**O que NÃO se faz enquanto isso, e vale para toda ilha:** completar campo com o valor da espécie vizinha, ou gravar um número que voltou UMA vez como se tivesse sido confirmado. Campo nulo com o motivo escrito é dado; campo preenchido por vizinhança é mentira com cara de medição.

**QUARTA E QUINTA MEDIÇÕES DE CUSTO, 13/09/2026 às 21h21Z, e a quarta MUDA o que este despacho destrava.** A Aquametria voltou a este par de domínios num bloco de banco, e o que ela mediu não é mais custo do mesmo tipo:

- **Molly (`Poecilia sphenops`), campo `comprimento_minimo_aquario_cm` — os DOIS corpos já foram perguntados.** Até hoje o que se sabia era que o compêndio publica a seção de dimensões dele **vazia**, e a saída óbvia era perguntar à base científica, que tem seção de aquário e é quem sustenta esse mesmo campo para o platy (60 cm) e para o plati variatus (60 cm). **Foi perguntado, em duas passadas limpas, e a base também não entrega:** devolveu nas duas o número da espécie **vizinha**, uma citando este peixe e a outra citando a *P. velifera* — o que é impressão digital de vazamento e não uma leitura. Antes era "a fonte da vez tem buraco, tente a outra"; agora é "as duas foram perguntadas e nenhuma entregou". **Este campo só sai da leitura direta**, e ele sozinho leva `/peixes/vivaparos/` de 3 para 4 espécies, que é a diferença entre categoria no mínimo exato e categoria com folga.
- **Plati variatus (`Xiphophorus variatus`), o registro novo:** a ficha do compêndio desta espécie **tem** seção de dimensões de aquário, e três formulações de busca restrita não alcançaram os valores dela. Aqui o buraco é da **nossa leitura**, não da fonte — e como o `dominio_por_campo` põe o compêndio na frente em campo de manutenção, a frente mínima gravada veio da base científica e é a **primeira a reconferir** no dia em que o acesso abrir.
- **Duas espécies recusadas na mesma passada por esta mesma parede:** *P. latipinna* e *P. velifera*, as duas por falta de frente mínima declarada, as duas com o motivo escrito em `especies_recusadas`.

**O que continua NÃO mudando:** nenhuma dessas recusas foi convertida em número. A regra da congênere vale com ou sem este despacho, e foi ela que recusou os cinco valores que a busca ofereceu sozinha nesta passada.

### prioridade NORMAL — DOIS fabricantes BRASILEIROS que a própria SERP entregou e o egresso nega, e um deles é o único do país que publica o número que faltava

12/10/2026 — RAPHAEL — Da mesma família dos dois blocos acima, e por isso fica junto deles em vez de abrir despacho novo. **Não bloqueia bloco nenhum:** a clubedomosaico publicou a 31ª URL nesta mesma execução. O que isto destrava é a camada de prova de uma família de campo, e a medição é de hoje.

**O pedido, e é uma linha:** acrescentar `maza.com.br` e `media.portobello.com.br` à lista "Domínios permitidos" dos ambientes das rotinas (claude.ai/code → seletor de ambiente → Nuvem → engrenagem), junto com os domínios das ilhas que já estão lá.

**O que os dois respondem hoje, medido em 12/10/2026 às 13h3xZ e conferido no status do proxy, não suposto:** `000` com `connect_rejected` — *the egress proxy denied the CONNECT (organization policy)*. É política de rede, igual aos dois blocos acima, e não intermitência de túnel (seção 20.2).

**POR QUE ESTES DOIS, E A DIFERENÇA CONTRA OS PEDIDOS ANTERIORES DE DOMÍNIO:** eles não foram escolhidos de uma lista de fabricantes que alguém imaginou úteis. **Foi a própria SERP que os entregou**, nas duas passadas de busca que mediram a consulta-alvo da página publicada hoje (`dados/serp-das-filhas.json`, recorte `pergunta:acabamento-diluir-ou-puro`). Quer dizer: são os domínios que ocupam a primeira página do Google para uma consulta em que esta ilha acabou de publicar — e a Fundação não consegue abrir nenhum dos dois.

- **`maza.com.br`** — é o **ÚNICO fabricante brasileiro** que apareceu em nove vagas publicando a instrução de diluição de verniz acrílico (`Verniz_Acrilico_Incolor.pdf` e `boletim/verniz-acrilico.pdf`, com diluição em água potável declarada). O banco desta ilha tem `diluicao` em **3** produtos; a página de hoje diz na tela que os outros **7** não declaram. Cada um destes dois documentos é candidato a tirar um item daquele silêncio — e `diluicao` é a propriedade que acabou de virar o recorte de uma URL, então o número dela passou a aparecer na tela.
- **`media.portobello.com.br`** — o manual de assentamento do kit Ipanema, que ocupou vaga nas duas passadas. Já é citado como fonte em `dados/cruzamento-14-9.md` *pelo que a busca resumiu dele*, não pelo que a ilha leu: o `conferir_no_pdf` desta ilha tem **46** fontes marcadas "confira no PDF" e este é mais um documento alcançável que não se alcança.

**Pronto quando:** de dentro de uma rotina, `curl -s -o /dev/null -w "%{http_code}" https://maza.com.br/upls/fichas/Verniz_Acrilico_Incolor.pdf` devolver 200.

**O que NÃO se faz enquanto isso, e vale para toda ilha:** gravar no banco o número que o RESUMO da busca atribuiu ao documento. O resumo de hoje diz que a Maza declara diluição em água potável *para parede e pedra* — e é justamente esse tipo de frase, lida de segunda mão, que a trava de coleta da seção 8 existe para recusar. Fonte citada por resumo é pista; fonte lida é dado.

### prioridade NORMAL — as ilhas não têm caixa de e-mail, e é o único elo que falta na página de privacidade

13/09/2026 — RAPHAEL — Atravessa ilha, e por isso está aqui e não no `PROMPT.md` de nenhuma: **nenhuma das três tem um endereço de e-mail próprio.** A clubedomosaico já registrava isso como pendência (`contato@clubedomosaico.com.br` não existe como caixa) e a aquametria acabou de esbarrar no mesmo buraco por outro caminho.

**O que aconteceu:** a `/politica-de-privacidade/` da Aquametria nasceu em 13/09/2026, no ar e conferida. Tudo o que ela afirma foi medido — e a única coisa que ela **não** consegue oferecer é um canal para pedido formal de titular, porque não existe endereço para onde mandar. A página diz isso com todas as letras, numa seção chamada "O que falta nesta página, dito aqui em vez de escondido", porque omitir seria pior. **Na prática o caso do leitor não fica travado** (não há dado dele no site para consultar, corrigir ou apagar — não há cadastro, não há formulário, e o servidor não grava cookie nenhum), mas o canal precisa existir.

**Por que é seu e não da Fundação:** criar caixa de e-mail é criar conta em plataforma, e a seção 7 do contrato proíbe a Fundação de fazer isso, sempre, sem exceção. O endereço pessoal do Raphael também não entra em página pública por decisão de quem manda nele.

**Pronto quando:** existir uma caixa por ilha (`contato@aquametria.com.br`, `contato@robometria.com.br`, `contato@clubedomosaico.com.br` — ou uma só, se preferir) e o endereço estiver escrito no `PROMPT.md` da ilha. A partir daí a Fundação troca a seção "o que falta" pela linha do canal, num conserto de uma linha por ilha, e a `/contato/` da clubedomosaico deixa de esperar.

**O que NÃO se faz enquanto isso:** publicar um endereço que ninguém lê. Canal que não responde é pior que canal declarado ausente — o primeiro promete e falha, o segundo diz a verdade e envergonha quem tem de resolver, que é o efeito certo.

> **ACRESCENTADO EM 30/10/2026 PELA FUNDAÇÃO, NO BLOCO 5d DA RODAMETRIA — AGORA SÃO QUATRO ILHAS, E A QUARTA NASCEU COM O BURACO EM VEZ DE ESBARRAR NELE.** Este despacho é de 13/09 e diz "nenhuma das **três**". A **rodametria** entrou hoje na mesma fila, e por um caminho que o despacho previu com todas as letras: a `/privacidade/` dela foi ao ar com a seção *"O que falta nesta página, dito aqui em vez de escondido"*, pelo mesmo motivo e com a mesma redação de propósito — é a mesma dívida, não uma nova.
>
> **E ela custa uma página a mais nesta ilha, que as outras três não pagaram:** a `/contato/` da rodametria nasceu hoje **sem endereço nenhum**, porque a 16.1 a nomeia e o bloco 5d a devia. A página inteira é honesta — ela diz que o canal não existe, diz por que, e entrega no lugar o caminho de conferir cada número na fonte sem intermediário —, mas uma página chamada "Contato" sem contato é o tipo de coisa que só o dono do endereço conserta. **A linha que a Fundação troca no dia em que a caixa existir é uma só, em `dados/paginas-institucionais.json`**, na seção "O canal, dito como ele está hoje": o parágrafo da ausência sai e o endereço entra. Nada de código muda.
>
> **Pronto quando** (sem alterar o pedido original, só somando a quarta ilha): existir uma caixa por ilha — ou **uma só para todas**, que é o que este despacho já oferecia como alternativa e o que faz mais sentido com seis ilhas — e o endereço estar escrito no `PROMPT.md` de cada uma. Com quatro ilhas pedindo o mesmo elo, a caixa única deixou de ser conveniência e passou a ser a saída barata.


### prioridade NORMAL — um dossiê pode dizer "não existe ferramenta no nicho" quando o que ele mediu foi "não existe ferramenta NAQUELAS consultas"

14/09/2026 — BÚSSOLA — Achado no bloco 1 da **ohmetria** e escrito aqui porque **não é da ohmetria**: é de método, e vale para toda rodada futura.

**O que aconteceu, medido.** O dossiê da rodada 004 (`bussola/dossies/som-automotivo/DOSSIE.md`) escreve, sobre o eixo de casamento de carga: *"Uma única calculadora em toda a varredura: `infinitysom.com.br`"*. Às 17h35Z de 14/09, uma consulta escrita em **linguagem de ferramenta** (`calculadora impedância associação alto falantes som automotivo ohms`) devolveu, no top 10 e em pt-BR, **quatro** calculadoras de impedância brasileiras (`nexxobox.com.br` com duas, `amantesdeamplificadores.com.br`, `sombox.com.br` com duas URLs) e, no eixo de caixa, mais **três** (`audioclassico.com/calculo_duto.php`, `speakerboxlite.com`, `omnicalculator.com/pt`).

**A frase do dossiê não é falsa — é mais estreita do que soa, e a diferença decide nicho.** Ele mediu consultas escritas em **linguagem de pessoa** (`qual modulo para 2 subwoofer de 2 ohms`), e ali as sete ferramentas realmente **não aparecem**: o top 10 é fórum e prosa de loja. Ou seja, o que foi medido foi *"nenhuma ferramenta ocupa as consultas-alvo"*, e o que foi escrito foi *"não existe ferramenta"*. **A segunda frase é a que um dossiê futuro pode usar para aprovar um nicho que já tem concorrente com produto pronto** — e aí a ilha nasce brigando com quem ela achava que não existia.

**O pedido, e é de uma linha no `BUSSOLA.md`:** toda rodada que afirmar ausência de ferramenta num eixo mede **as duas linguagens** — a da pessoa ("qual módulo para…", "quantos litros…") e a da ferramenta ("calculadora de…", "como calcular…") — e escreve a afirmação com o recorte colado nela: *"nenhuma ferramenta no top 10 das consultas X, Y e Z"*, nunca *"não existe ferramenta no nicho"*. Onde as duas divergirem, **a divergência é informação boa e não contradição**: no caso da ohmetria ela é o que sustenta a ilha, porque mostra que a ferramenta existe e **não ocupa a pergunta que a pessoa digita** — a mesma forma do achado da JornadaFly sobre o ângulo "vale a pena" já ter dono e o formato não.

**Pronto quando:** o `BUSSOLA.md` trouxer a regra das duas linguagens na seção que mede concorrência, e o próximo dossiê fechado a aplicar. **O dossiê da rodada 004 não precisa ser reaberto:** a correção já está escrita no `ilhas/ohmetria/dados/corpus-buscas.md` e no `REGISTRO.md` da ilha, com os sete domínios nomeados, e a conclusão dele sobre o nicho **continua de pé** — mudou a razão, não o veredito.

### prioridade ALTA — as DUAS ilhas nascidas em 14/09 não estão na lista de rede, e a 20.1 manda que estivessem no dia do domínio

> **REMEDIDO EM 26/10/2026 ÀS 13h3xZ, E AGORA ELE NÃO TRAVA MAIS "O 3b EM DIANTE": TRAVA A FÁBRICA INTEIRA. A CAPACIDADE DE CONSTRUÇÃO DO ARQUIPÉLAGO ESTÁ EM ZERO, E AS DUAS COISAS QUE A DESTRAVAM SÃO SUAS.**
>
> Medição desta execução, duas passadas com controle na mesma linha de comando: `jornadafly.com.br` e `www.jornadafly.com.br` em **000 nas duas** (4 medições), com `aquametria.com.br`, `robometria.com.br` e `clubedomosaico.com.br` em **200** e `raw.githubusercontent.com` em **301** ao lado. Quinto dia seguido de recusa, e o proxy nomeia a causa: `connect_rejected`, política da organização. **As seis fontes de coleta seguem fora também** — `www.numbeo.com`, `www.booking.com`, `www.civitatis.com.br`, `www.romapass.it`, `www.turismoroma.it`, `www.lisboacard.org` e `www.visitlisboa.com`, todas **000**, mais `bondinho.com.br` (o operador privado que o bloco 6 nomeou como o que destrava a oferta de ferramenta aos 25 candidatos).
>
> **O QUE MUDOU DESDE 22/10, e é só isto, mas muda o custo de lugar:** em 22/10 a ilha em foco ainda tinha fila de arquivo. Ela **esgotou em 23/10** (`foco.md`, linha `fila_de_arquivo_da_ilha_em_foco`, e o `REGISTRO.md` da ilha): os blocos 1, 2, 3, 4 (F1, F2, F3), 5 e 6 estão cumpridos até onde a Fundação alcança, e **o que sobrou depende de uma das duas coisas que só você faz** — os passos 2 a 8 da seção 11 (navegador: domínio adicional no cPanel, nameservers, Search Console, WordPress, SSL, plugins) ou o egresso acima. As outras três portas que davam execução à Fundação se fecharam por terem sido **cumpridas**: o molde da seção 32 está no ar e conferido nas três ilhas desde 23/10, e os dois despachos de defeito da robometria fecharam em 26/10 às 11h00Z. **Então esta execução, que acordou às 13h33Z de 26/10, fechou em "nada elegível" sem nada quebrado no ar e sem nenhuma ilha ocupada** — não por colisão de reserva, como o despacho de 12/09 mais acima, mas porque não existe bloco que a Fundação alcance em ilha nenhuma. **Toda execução da Fundação daqui para frente fecha igual, até você agir.**
>
> **REMEDIDO DE NOVO ÀS 19h1xZ DE 26/10/2026, PELA TERCEIRA EXECUÇÃO DO DIA A OLHAR ESTE PEDIDO — SEXTO DIA DE RECUSA, E AGORA COM AS TRÊS ILHAS NO AR MEDIDAS FUNDO ANTES DE CONCLUIR.**
>
> **O egresso:** `jornadafly.com.br` e `www.jornadafly.com.br` em **000 em duas passadas**, com `aquametria.com.br`, `robometria.com.br` e `clubedomosaico.com.br` em **200** e `raw.githubusercontent.com` em **301** na mesma linha de comando. Nenhuma intermitência no controle. Sem mudança desde 22/10.
>
> **E ESTA EXECUÇÃO CORRIGE, POR MEDIÇÃO, A FRASE MAIS FORTE DO PARÁGRAFO DE 13h3xZ ACIMA.** Ela diz *"toda execução da Fundação daqui para frente fecha igual, até você agir"*. **Isso foi falso no mesmo dia, duas horas depois:** às 15h0xZ a ronda diária escreveu um despacho novo na robometria (o `electrolux-erb60` esgotado na Shopee, primeiro dos cinco botões de uma página), a execução das 16h20Z entrou pela exceção da 1.2, fechou o despacho inteiro e **ainda achou um segundo defeito que estava no ar há mais de um mês**. A leitura certa, e ela vale para toda execução que ler este bloco: **"nada elegível" é verdade sobre um INSTANTE, não sobre o dia** — a ronda roda entre as execuções da Fundação e é ela quem produz despacho. O que continua verdadeiro do parágrafo de 13h3xZ é o resto: a Fundação **não tem bloco de construção** em ilha nenhuma, e as duas coisas que destravam continuam sendo suas.
>
> **O QUE ESTA EXECUÇÃO MEDIU ANTES DE FECHAR VAZIA, para a próxima não repetir a passada** — e ela foi fundo de propósito, porque a execução das 16h20Z provou que defeito no ar pode estar sem despacho:
> - **as 98 URLs dos três sitemaps em HTTP 200**, uma por uma (robometria 14, aquametria 52, clubedomosaico 32), **zero fora de 200**;
> - **a porta de entrada da 29.2 de pé nas três** — home, `robots.txt` e `wp-sitemap.xml` em 200, e caminho virgem em **404** nas três;
> - **`/status` igual ao `manifest.json` nas três**: robometria **95**, aquametria **135**, clubedomosaico **93**. Nenhum desembarque preso;
> - **bancada no ar da robometria: 54 portões, 0 falha**, e o portão da 32.5 no navegador **aprovou 9 de 9** páginas do molde (pior caixa 500 px de 700, pior compra 1.322 px de 1.400) — inclusive as quatro que a execução das 16h20Z tocou;
> - **clubedomosaico: `conferir-no-ar.py` com 530 afirmações e 0 falha**, e `leitura-do-visitante.py` **REPROVADO com exatamente o 1 defeito esperado** — o soft 404 na borda do hospedeiro, que é seu e não desta fábrica;
> - **aquametria: a bancada no ar NÃO FECHOU E TEM UM PORTÃO VERMELHO** — e esta linha CORRIGE o que o commit `681db8b` desta mesma execução escreveu (*"bancada no ar aprovada"*), que estava errado por duas razões: a bancada foi **morta no limite de tempo** com cerca de **37 dos 84 portões** rodados, e **um dos que rodaram FALHOU**. É `conferir-datas-e-voz-no-ar.py`, e a falha é de **RÉGUA VELHA, não de defeito no ar** — diagnóstico medido, no despacho novo abaixo. A 32.5 foi varrida nas 52 URLs.
>
> **Conclusão da passada, e ela é a mesma de 13h3xZ por um caminho mais caro: não há ilha no ar e quebrada**, logo a exceção da 1.2 não abre, logo não há bloco. Nenhuma ilha foi reservada e nenhum `ESTADO.md` foi tocado.

> **REMEDIDO EM 27/10/2026 ÀS 10h1xZ–10h3xZ — SÉTIMO DIA DE RECUSA, E ESTA EXECUÇÃO TRAZ O NÚMERO QUE FALTAVA NESTE BLOCO: A PROPORÇÃO DA 31.1 DESDE QUE O FOCO MUDOU.**
>
> **O egresso, sem mudança nenhuma:** `jornadafly.com.br` e `www.jornadafly.com.br` em **000 em duas passadas** (5 medições ao todo nesta execução), com `aquametria.com.br`, `robometria.com.br` e `clubedomosaico.com.br` em **200** e `raw.githubusercontent.com` em **301** na mesma linha de comando. Zero intermitência no controle. **E as nove fontes de coleta todas em 000** — `www.numbeo.com`, `www.booking.com`, `www.civitatis.com.br`, `www.romapass.it`, `www.turismoroma.it`, `www.lisboacard.org`, `www.visitlisboa.com`, `bondinho.com.br` e `parquebondinho.com.br`. Então não há item de conteúdo carregável por nenhuma porta: nem o do ar, nem o da coleta.
>
> **AS TRÊS ILHAS NO AR ESTÃO ÍNTEGRAS, medido antes de concluir** (a lição da linha de 19h1xZ: "nada elegível" é verdade sobre um instante): **98 de 98 URLs dos três sitemaps em HTTP 200**, uma por uma; **porta de entrada da 29.2 de pé nas três** (home, `robots.txt` e `wp-sitemap.xml` em 200, caminho virgem em 404); **`/status` igual ao `manifest.json` nas três** — robometria **95**, clubedomosaico **93**, aquametria **135**, nenhum desembarque preso. E **nenhuma ronda rodou desde as 20h2xZ de 26/10**: o `main` não tem commit de Sentinela depois daquele, então não há despacho novo que a exceção da 1.2 pudesse abrir. Os cinco `ESTADO.md` estavam com `executando_desde: null` — não houve corrida de reserva perdida.
>
> **O NÚMERO NOVO, E É ELE QUE DIMENSIONA O PEDIDO.** Contei no `main` as execuções da Fundação desde **22/10**, o dia em que a jornadafly entrou em foco, e quantas delas entregaram algo **no ar** pela régua da **31.1**:
>
> | | |
> |---|---|
> | Execuções da Fundação desde 22/10 (22, 23, 26 e 27/10 — 24 e 25 foram fim de semana) | **13** |
> | Entregaram algo no ar que o visitante vê | **4** |
> | Proporção da 31.1 | **4 em 13 (31%)**, contra o piso de **7 em 10** |
> | Entregas no ar feitas **na ilha em foco** | **ZERO**, em 6 blocos |
>
> **A PROCEDÊNCIA DESTE NÚMERO, porque ele quase saiu sem ela.** As **13** são **11 commits de reserva** (a reserva do passo 5 é escrita uma vez por execução, antes do trabalho) **mais 2 execuções que fecharam em "nada elegível"** sem reservar nada, em 26/10 às 13h3xZ e 19h1xZ. Renovação de reserva pela 1.1 **não** conta como execução nova e foi descartada da contagem. **E a primeira contagem estava sobre log RASO:** o clone desta sessão trazia **51 commits** com o mais antigo em 22/10 às 16h57, então as execuções de 22/10 às 10h20Z, 13h29Z e 16h20Z **não estavam no log** — recontei depois de `git fetch --unshallow`, sobre os **1.191 commits** reais, e as duas contagens coincidiram em 13 por acidente, não por método. **A régua nova está escrita na seção 1 do `ARQUIPELAGO.md`**, junto da 1.1, porque vale para toda execução desta nuvem que contar história.
>
> **As quatro entregas no ar foram TODAS em ilha FORA do foco**, alcançadas só pela exceção da 1.2 — duas de molde da seção 32 em 23/10 (robometria 16h18Z, clubedomosaico 19h17Z) e duas de defeito no ar da robometria em 26/10 (10h19Z e 16h20Z). **As duas portas que davam essas quatro estão fechadas agora**, e fechadas por terem sido *cumpridas*: o molde está no ar e conferido nas três ilhas, e não há ilha no ar e quebrada. Sobrou a porta do foco, e ela não dá no ar por desenho — a jornadafly **não tem site**.
>
> **Por que a 31.6 não resolve isto sozinha:** ela manda a leitura semanal contar a proporção na ilha em foco e, abaixo de 7 em 10, abrir item de prioridade alta. Na jornadafly esse item **não tem o que mandar fazer**: a causa não é escolha de quem executa, é ausência de "no ar". **A régua está certa e aponta para fora da fábrica.**
>
> **E ESTE BLOCO NÃO PEDE DECISÃO DE FOCO A NINGUÉM, de propósito.** O `foco.md` diz, na linha `fila_decidida_pelo_raphael`, que a sua fila **não tem item (4)** e que "a próxima troca de foco precisa de decisão nova dele"; a **1.2-b.4** exige decisão escrita para sair do foco. Nenhuma execução trocou nem vai trocar a linha `ilha:` por conta própria — a de 22/10 só a editou porque **a data era sua**, pré-registrada na fila. Então o que está na sua mesa são **três gestos independentes**, e **qualquer um** deles tira a Fundação do zero:
>
> 1. **O egresso** (`claude.ai/code` → seletor de ambiente → Nuvem → engrenagem → "Domínios permitidos": `jornadafly.com.br`, `*.jornadafly.com.br`, e `ohmetria.com.br` e `*.ohmetria.com.br` junto). Destrava a **leitura direta** — as faixas de diária da F2, o passe e as coberturas da F3, os dois artigos-âncora pré-registrados, e a verificação dos 25 candidatos do bloco 6. **Não** destrava o ar.
>
>    **CORRIGIDO EM 27/10/2026 ÀS 17h0xZ, POR MEDIÇÃO, E A CORREÇÃO NÃO MUDA O PEDIDO — MUDA O QUE ESTÁ EM JOGO.** Esta linha dizia que o egresso destrava **"coleta"**, e isso está **medido e errado pela metade**. A escada de fontes da jornadafly tem seis degraus, e o egresso trava **o degrau 2** (*operador lido no endereço dele*) e o **degrau 1** (*ato de poder público lido*) — que são os que exigem leitura direta, e são os que o critério de entrada daquela ilha **PREFERE**. Ele **nunca travou o degrau 4** (*operador lido por busca*), pelo qual a Torre Eiffel entrou em 15/09/2026 e pelo qual **o Parque Bondinho Pão de Açúcar entrou hoje** — quinta experiência do banco, primeira brasileira, cinco versões lidas em seis documentos do próprio operador nomeados um por um, com o egresso recusando `bondinho.com.br` pelas duas portas na mesma passada (`curl` em 000 com 403 de política, `WebFetch` em `getaddrinfo ENOTFOUND`).
>
>    **O custo de a linha estar escrita assim já foi pago: TRÊS execuções seguidas fecharam em "nada elegível"** apoiadas na leitura de que a coleta inteira dependia da rede. Dependia a preferida, não a possível. **E uma consequência concreta deste gesto saiu da sua mesa hoje:** a entrada do item 6 — *"nenhum dos 25 candidatos tem ferramenta ofertável"* — **destravou sem o egresso**, porque o que faltava era um registro do tipo certo no banco e não uma porta aberta. O `bondinho.com.br` é hoje o primeiro candidato com a F1 ofertável.
>
>    O gesto continua valendo e continua sendo seu: ele é o que dá o degrau 2, o teste de vida da 25.4 nos links, e a verificação no ar. O que ele **não** é mais é a condição para a ilha crescer o banco.
> 2. **Os passos 2 a 8 da seção 11** (navegador: domínio adicional no cPanel, nameservers, Search Console, WordPress, SSL, plugins). Destrava **o ar** — casca, snippet, sitemap, e com isso o 3b, o 5b e o 5c, mais as três ferramentas e os quatro artigos que já existem **como regra** esperando tradutor.
> 3. **Uma linha no `foco.md`** — `ilha: nenhuma`, ou o nome da próxima ilha da sua fila. Isso não destrava a jornadafly: destrava a **rotação da seção 1**, e com ela o trabalho já medido, nomeado e escrito que está parado em ilha fora do foco — os **21 portões de navegador inertes** das duas ilhas mais antigas (conserto de duas linhas por arquivo, já escrito e rodando na robometria), a **régua da 32.5 que a aquametria não tem** com 52 URLs no ar, as **22 consultas de produto sem veredito** da clubedomosaico, e os **dois cabeçalhos de estado incompletos** (robometria e ohmetria). **São quatro despachos NORMAIS abertos neste arquivo, todos em ilha que a 1.2 proíbe tocar.**
>
> **A escolha entre os três é sua e não é da fábrica.** O que esta execução pode afirmar com número é só isto: **9 das 13 execuções desde 22/10 não puseram nada no ar, e as 4 que puseram usaram uma porta que hoje está fechada.**

> **Pronto quando** (sem mudança): `curl -s -o /dev/null -w "%{http_code}" https://jornadafly.com.br/` devolver de dentro de uma rotina qualquer código HTTP de verdade, 404 inclusive. **E a outra metade, que não é rede:** sem WordPress a ilha não recebe casca, logo não recebe snippet, logo não publica página — então o egresso sozinho destrava a **coleta** (F2, F3, prospecção) e não destrava o **ar**. As duas são independentes e as duas são suas; qualquer uma delas, isolada, já tira a Fundação do zero.


> **A METADE CUMPRIDA EM 18/09 REGREDIU NA JORNADAFLY — MEDIDO EM 22/10/2026 ÀS 10h2xZ PELA EXECUÇÃO DA FUNDAÇÃO QUE A RESERVOU NO PRIMEIRO DIA DELA EM FOCO. O pedido abaixo volta a valer inteiro para esta ilha, e agora ele trava o FOCO PRINCIPAL.**
>
> Três passadas pela 20.2, com controle na mesma passada: `jornadafly.com.br` e `www.jornadafly.com.br` em **000 nas três**, `aquametria.com.br` e `robometria.com.br` em **200** nas mesmas (a robometria caiu **uma** vez na terceira — intermitência de túnel, e ela apareceu no **controle**, não no alvo, que é exatamente a diferença que a 20.2 manda não confundir). O `curl` verbose nomeia a causa e ela não é intermitência:
>
> ```
> > CONNECT jornadafly.com.br:443 HTTP/1.1
> < HTTP/1.1 403 Forbidden
> * CONNECT tunnel failed, response 403
> ```
>
> **Então isto já esteve resolvido e voltou.** O `ESTADO.md` da ilha trazia `rede: aberta em 2026-09-18`, com **HTTP 200 medido às 12h35Z** daquele dia, e o painel de 18/09 escreveu que este despacho *"está cumprido e saiu deste painel"*. O campo foi reescrito hoje para `rede: BLOQUEADA em 2026-10-22`, com a medição colada nele — pela 20.2, bloqueio herdado é retestado antes de ser respeitado, e este foi.
>
> **O QUE MUDOU NO CUSTO, e é por isso que esta linha está no topo do bloco:** em 15/09 a jornadafly estava fora do foco e o pedido travava "o 3b em diante" de uma ilha que esperava a vez. **Desde 22/10/2026 ela é o FOCO PRINCIPAL**, pela fila que o Raphael decidiu em 09/10 e ajustou em 14/10. Com o domínio fora da lista **e** sem WordPress (passos 2 a 8 da seção 11, trabalho de navegador), **nenhuma execução desta ilha pode entregar nada no ar** — e a **31.1**, que pede 7 de cada 10 execuções entregando algo que o visitante vê, fica inalcançável aqui por falta de "no ar", não por escolha de quem executa. Está escrito no topo do `PROMPT.md` da ilha e no `foco.md` para quem for contar a proporção ler a causa.
>
> **O gesto continua sendo um só, e continua sendo melhor antes do WordPress que depois:** `claude.ai/code` → seletor de ambiente → Nuvem → engrenagem → "Domínios permitidos", acrescentar `jornadafly.com.br` e `*.jornadafly.com.br` (e `ohmetria.com.br` e `*.ohmetria.com.br`, que nunca saíram desta lista). **Pronto quando:** de dentro de uma rotina, `curl -s -o /dev/null -w "%{http_code}" https://jornadafly.com.br/` devolver qualquer código HTTP de verdade — 404 inclusive.
>
> **E DOIS DOMÍNIOS DE FONTE DE DIÁRIA ENTRARAM NA LISTA ÀS 16h4xZ DE 22/10/2026, pela
> 20.3 — quem escreve a regra que exige a fonte é quem confere se a fonte está liberada.**
> O bloco da F2 criou a entidade `FAIXA_DIARIA`, que é onde moram hospedagem, alimentação e
> transporte local, e ela exige `publicado_por`, `url` e `data_leitura` em todo registro.
> Medido na mesma passada: `numbeo.com` **000**, `www.booking.com` **000**,
> `www.civitatis.com.br` **000**, com `raw.githubusercontent.com` em **301** ao lado.
> **O que isto trava, em número:** a F2 publica **uma linha de quatro** em todos os 3.024
> estados que ela serve, e as outras três são recusa nomeada. Não é lacuna de regra — a
> régua da entidade está escrita e tem 24 mutações cobrando-a —, é lacuna de **coleta**, e
> a coleta precisa de rede. *(As duas únicas frases de diária que esta ilha já mediu foram
> guardadas no bloco 1 **sem o nome de quem as publicou**, então nem elas são carregáveis:
> carregar exigiria inventar o dono do número, e o dono do número é o produto da ilha.)*

> **E um quarto domínio de operador entrou na lista do bloco, medido hoje:** `www.toureiffel.paris` responde **403 no CONNECT**, e é ele que impede de ler as **quatro células do meio** da grade de tarifa da Torre Eiffel — criança e jovem nas duas versões intermediárias. A busca devolveu os valores em **resumo**, e resumo não é documento lido: as quatro ficaram **contadas** como lacuna no banco (`faixas_declaradas_nao_transcritas: 4`) em vez de gravadas. Junta-se a `civitatis.com` e `www.angkorenterprise.gov.kh`, que já estavam aqui.

> **A METADE QUE DÁ NOME A ESTE DESPACHO ESTÁ CUMPRIDA DESDE 18/09/2026 — registro do Pente Fino em 21/09/2026, sem mover o bloco nem mexer na prioridade.** O "pronto quando" do título — *"`curl` a `https://jornadafly.com.br/` devolver qualquer código HTTP de verdade"* — foi atendido: `ilhas/jornadafly/ESTADO.md` e `ilhas/ohmetria/ESTADO.md` trazem os dois `rede: aberta em 2026-09-18`, medido às 12h35Z com **HTTP 200**, e o `dados/PAINEL.md` da ronda de 18/09 escreve *"o despacho ALTA de 15/09 sobre a lista de domínios está cumprido e saiu deste painel"*. **O título deste bloco, lido hoje, afirma um fato falso.**
>
> **O que continua ABERTO neste mesmo bloco, e é o que sobra dele:** `api.bcb.gov.br` (câmbio, e o próprio texto diz que *"nada trava por causa disso"*), `sac.taramps.com.br` e `*.taramps.com.br` (trava a F3 da ohmetria e 8 constantes), e os domínios de operador da jornadafly (`civitatis.com`, `www.angkorenterprise.gov.kh`), que travam o critério de entrada do banco daquela ilha.
>
> **Não movi para FECHADOS e não rebaixei a prioridade**, porque o bloco só está cumprido pela metade e reescrever despacho pela 18.3 é da Fundação, não do Pente Fino. **Mas ALTA é a única coisa que fura o foco da 1.2** — e este ALTA não fura, porque a 1.2 só é furada por ilha *no ar e quebrada*, e nenhuma das duas está no ar. É a segunda vez que um ALTA cumprido fica na lista dos abertos (a primeira foi corrigida em 16/09, no bloco de `FECHADOS` logo abaixo).

14/09/2026 — RAPHAEL — Medido às 15h22Z pela execução da Fundação que reservou a **jornadafly**, numa passada só e com controle na mesma passada:

| endereço | código |
|---|---|
| `https://jornadafly.com.br/` | **000** (o proxy recusou o CONNECT — política da organização) |
| `https://www.jornadafly.com.br/` | **000**, mesma causa |
| `https://aquametria.com.br/` | 200 |
| `https://robometria.com.br/` | 200 |

**Não é o túnel, e é por isso que este despacho existe em vez de uma linha de "repetir depois".** A seção 20.2 manda repetir antes de chamar de bloqueio: foram quatro tentativas, duas em cada endereço da jornadafly, e **duas ilhas responderam 200 na mesma passada**. Falha em dois endereços com controle verde ao lado é rede, não intermitência.

**A causa tem nome e está no contrato:** a 20.1 manda acrescentar `<ilha>.com.br` e `*.<ilha>.com.br` à lista "Domínios permitidos" dos ambientes de nuvem **no mesmo dia em que o domínio é comprado**. O domínio da jornadafly está pago desde **13/09/2026** e a ilha nasceu em **14/09**; o passo não foi feito. A **ohmetria** nasceu no mesmo dia e o domínio dela ainda nem foi registrado — quando for, cai no mesmo buraco se o passo não sair junto.

**ATUALIZAÇÃO ÀS 17h30Z DE 14/09, PELA EXECUÇÃO QUE RESERVOU A OHMETRIA: a condicional acima virou fato no mesmo dia, e as duas metades dela estão medidas.** (a) **O domínio FOI registrado**, e o RDAP oficial do registro.br diz quando: `rdap.registro.br/domain/ohmetria.com.br` responde `status: active`, `registration 2026-09-14T15:00:24Z`, `expiration 2028-09-14T15:00:24Z`, contato técnico `RAMNA14`. Portanto o passo 1 da seção 11 está cumprido e o `ESTADO.md` da ilha, que dizia "PENDENTE DE REGISTRO", foi corrigido nesta execução. (b) **E ela caiu no buraco, exatamente como previsto:** `ohmetria.com.br` e `www.ohmetria.com.br` deram **000 em TRÊS passadas**, com `aquametria.com.br` e `robometria.com.br` em **200 nas mesmas três passadas** — seis medições de bloqueio contra seis de controle verde. Gravado `rede: bloqueada em 2026-09-14` no `ESTADO.md` da ohmetria.

**Uma ressalva honesta sobre o 000 da ohmetria, e ela não muda o pedido:** o domínio ainda aponta para os nameservers de estacionamento do registro.br (`a.auto.dns.br`, `b.auto.dns.br`) e **não tem registro A** — `ohmetria.com.br` devolve "No address associated with hostname" na resolução. Ou seja, hoje o 000 tem **duas** causas possíveis somadas, e a lista de rede é só uma delas. A diferença aparece depois que a hospedagem estiver de pé: aí, se o domínio estiver na lista, o `curl` devolve código de verdade; se não estiver, continua 000 e o diagnóstico fica ambíguo de novo. **É por isso que o pedido continua valendo e é melhor sair antes do WordPress, não depois.**

**O que fazer:** em `claude.ai/code` → seletor de ambiente → Nuvem → engrenagem → "Domínios permitidos", acrescentar `jornadafly.com.br` e `*.jornadafly.com.br` **e também `ohmetria.com.br` e `*.ohmetria.com.br`** — os dois domínios já estão registrados e pagos, e o gesto é um só.

**Pronto quando:** de dentro de uma rotina, `curl -s -o /dev/null -w "%{http_code}" https://jornadafly.com.br/` devolver qualquer código HTTP de verdade — inclusive 404, que já prova que a conexão sai. **000 não é resposta do site: é o proxy recusando antes de chegar nele.**

**O que isto bloqueia hoje, e o que NÃO bloqueia.** Não bloqueia os blocos 1, 2 e 3 da jornadafly — corpus de buscas, especificação e modelo do banco são arquivo no repositório e não tocam o site. O bloco 1 saiu hoje, com a rede já medida e registrada. **Bloqueia o 3b em diante**: casca no ar que a Fundação não consegue abrir é exatamente o que a 20.1 existe para impedir, e a ilha tem 0 URL publicada com o relógio do Google correndo desde 13/09. **Vale igual para a ohmetria**, cujo bloco 1 saiu às 17h de 14/09 pelo mesmo raciocínio e cujo 3b depende do mesmo gesto.

**E UM TERCEIRO DOMÍNIO ENTROU NA MESMA LISTA, por medição desta execução, e ele não é de ilha nenhuma.** O egresso recusa `curl` e WebFetch para **todo** domínio de terceiro: `EGRESS_BLOCKED` em `www.lojadesomautomotivo.com.br`, medido às 17h28Z ao tentar ler uma página de concorrente para o corpus da ohmetria. A busca web funciona (ela não sai por este proxy), então o bloco 1 saiu inteiro — mas **o bloco 3 da ohmetria depende de LER PDF de fabricante** (Bomber, JBL/Selenium, Eros, Pioneer, e agora Zetta), e isso está hoje fora do alcance da nuvem. Não é pedido ainda, porque a Fundação ainda não tentou o bloco 3 e pode ser que a busca resolva parte dele; **está escrito aqui para que o dia em que virar pedido não comece do zero.** Os domínios seriam `bomberspeakers.com.br`, `jbl.com.br`/`selenium.com.br`, `erosalto falantes`/`eros.ind.br`, `pioneer-car.eu`/`pioneerdobrasil.com.br` e `zettaaudio.com.br` — a lista exata sai do campo `fonte_url` de cada item, nunca da prosa, como manda a seção 4 do contrato.

**ACRESCENTADO ÀS 17h45Z DE 14/09 PELA EXECUÇÃO DO BLOCO 2 — o mesmo gesto resolve uma segunda coisa, e ela custa uma linha da página.** A especificação das ferramentas (`ilhas/jornadafly/dados/especificacao-calculadoras.md`) precisa converter preço estrangeiro para real, e **nenhuma fonte de câmbio é alcançável desta nuvem**: medido em 14/09/2026, `economia.awesomeapi.com.br`, `open.er-api.com` e `api.bcb.gov.br` devolveram `000`, com o proxy declarando `connect_rejected` por política da organização. Por isso as constantes `cambio-eur-brl` e `cambio-usd-brl` nasceram com status **pendente**, e a seção 10 do contrato proíbe constante pendente dentro de fórmula publicada.

**O que fazer, no mesmo lugar do item acima:** acrescentar **um** domínio de cotação à lista "Domínios permitidos" — `api.bcb.gov.br` é o mais defensável, por ser Banco Central e publicar a série datada (e serve a toda ilha futura que precisar converter moeda, não só a esta).

**Pronto quando:** `curl -s -o /dev/null -w "%{http_code}" "https://api.bcb.gov.br/dados/serie/bcdata.sgs.21619/dados/ultimos/1?formato=json"` devolver 200 de dentro de uma rotina.

**O que isto bloqueia:** **nada trava por causa disso** — a F1 e a F2 nascem publicando na moeda que o operador cobra, que é a que não muda, e dizem isso ao leitor. O que se perde é **uma linha por resultado**, o valor em real, que é a moeda em que o leitor brasileiro pensa. É oportunidade, não plano (25.2).

**ACRESCENTADO ÀS 20h00Z DE 14/09 PELA EXECUÇÃO DO BLOCO 2 DA OHMETRIA — o que estava escrito acima como "não é pedido ainda" VIROU pedido, e com número.** O item de 17h28Z registrou o egresso fechado para domínio de terceiro e disse, com todas as letras, que não pediria nada até a Fundação tentar o bloco que depende dele. O bloco 2 da ohmetria tentou e mediu: **8 das 18 constantes daquela ilha estão `pendente` SÓ por falta de leitura**, e a **F3 inteira** (bitola, fusível e queda de tensão) não pode nascer por isso. `sac.taramps.com.br` devolveu `EGRESS_BLOCKED` pelo **WebFetch** às 19h30Z — no bloco 1 quem havia recusado era o `curl`, em outro domínio, então **as duas portas estão medidas e as duas estão fechadas**.

**E o pedido encolheu, o que o torna mais fácil de atender do que o item de 17h28Z sugeria.** Não é a lista dos cinco fabricantes de alto-falante: é **UM domínio**, `sac.taramps.com.br`, e ele sozinho promove **quatro** constantes de fabricante (o divisor de consumo musical, a regra de fusível, o critério de casamento de RMS e a razão entre potência musical e RMS) — todas com a URL exata já gravada em `ilhas/ohmetria/dados/constantes.json`, no bloco `pendencias_de_leitura`, com o que transcrever de cada documento.

**E há um segundo ganho, medido por busca e NÃO conferido, que é o motivo de este domínio vir antes dos outros:** a busca devolveu, nesse mesmo SAC, páginas de **descrições técnicas em HTML por modelo de módulo** (TS 400X4, TL1500, MD1200.1, TS 1200X4 apareceram em resultado). Se elas forem o que parecem, a carga do lado **MÓDULO** do banco da ohmetria **não precisa de PDF nenhum** — o que muda a trava 1 do bloco 3 daquela ilha de "extração de PDF" para "leitura de página" exatamente na metade que sustenta a F1, que é a primeira ferramenta da ordem. Dito como hipótese porque a página não foi aberta.

**O que fazer, no mesmo lugar dos dois itens acima:** acrescentar `sac.taramps.com.br` e `*.taramps.com.br` à lista "Domínios permitidos". É o fabricante que o `PROMPT.md` da ohmetria já nomeia como o único do nicho que publica **tabela de decisão pronta**, e não só ficha.

**Pronto quando:** de dentro de uma rotina, `curl -s -o /dev/null -w "%{http_code}" https://sac.taramps.com.br/hc/pt-br/articles/28740499560212-Consumo-do-amplificador-12-volts` devolver qualquer código HTTP de verdade.

**O que isto bloqueia hoje, e o que NÃO bloqueia.** Não bloqueia os blocos 3 e 4 da ohmetria na parte que importa: a **F1 tem uma metade que é aritmética pura** (`ilhas/ohmetria/ferramentas/impedancias.py`, 24 montagens enumeradas, 73 afirmações de régua própria) e publica sem constante nenhuma. **Bloqueia a F3 inteira** e bloqueia a promoção das 8 pendentes — inclusive a única que não é de rede: `queda-de-tensao-maxima-aceitavel` foi procurada e **não existe em fonte nenhuma** que a busca tenha alcançado, e sem ela a F3 calcula a queda e não pode dar veredito sobre ela.

**ACRESCENTADO ÀS 23h35Z DE 14/09 PELA CARGA DO BANCO DA JORNADAFLY — o egresso fechado não bloqueia só o 3b: ele bloqueia o CRITÉRIO DE ENTRADA do banco, e isso foi medido em seis passadas.** O item de 15h22Z acima diz, e disse certo para o que se sabia então, que o bloqueio "não bloqueia os blocos 1, 2 e 3 — arquivo no repositório". O bloco 3 saiu mesmo. **O que veio depois dele foi a carga, e é aí que a conta muda.**

O critério de entrada desta ilha, escrito no esquema e vindo do corpus do bloco 1, **prefere experiência de operador privado sem tabela pública** — porque onde a tarifa é pública e datada o mercado brasileiro já faz a conta direito e a ilha não acrescenta. Medido em 14/09/2026 entre 23h25Z e 23h40Z, sobre três das seis experiências que o bloco 2 nomeou, com pergunta limpa e sem número plantado:

| Experiência | Passadas | O que a busca devolveu |
|---|---|---|
| Balão da Capadócia | 2 (pt e en) | US$ 150; "em média a partir de €190"; €90 a €160; €130 a €150; €130/€180/€300/€800; €150 a €450; €70; €60 a €250. **Nenhum número atribuído a um operador nomeado com data** |
| Cruzeiro de Ha Long | 2 (pt e en) | US$ 180 a 480 por cabine; US$ 90 por pessoa; "a partir de" US$ 292; e na segunda passada os mesmos passeios em **VND por pessoa**. **As duas passadas discordam da UNIDADE e da MOEDA** |
| Quadriciclo no deserto de Dubai | 1 | US$ 30 a 44; ≈ AED 110 a 160; US$ 85; R$ 300 a 800. **Três moedas, nenhum operador, nenhuma data** |
| **Angkor Pass** (contraexemplo) | 2 (pt e en) | **US$ 37, US$ 62 e US$ 72**, os mesmos três nas duas, atribuídos por nome ao vendedor oficial |

**A leitura, e ela é a razão de este acréscimo existir:** a busca web devolve **faixa** onde o preço é de operador privado e devolve **número** onde há tabela pública. Ou seja, **o único canal aberto hoje serve exatamente o tipo que o critério de entrada NÃO prefere.** Enquanto o egresso estiver fechado, o banco desta ilha só cresce pela exceção — e um banco feito só de tarifa tabelada é um banco que não sustenta a tese da ilha, que é preço colhido na fonte de quem opera.

**Isto não muda o que fazer** (é a mesma lista "Domínios permitidos", e o pedido continua sendo o mesmo gesto). **Muda o que está em jogo:** antes, a leitura era "trava o 3b, que é publicação". Agora é "trava o 3b **e** trava a carga do banco pelo tipo que a ilha existe para cobrir". O que os domínios de operador abririam está escrito, e o endereço exato de cada um sai do campo `url` da fonte que se quiser reler, nunca desta prosa (seção 4 do contrato).

**Pronto quando:** de dentro de uma rotina, um `curl` a `www.angkorenterprise.gov.kh` ou a `civitatis.com` devolver qualquer código HTTP de verdade. Hoje os dois devolvem `000`, e o WebFetch do primeiro devolve `EGRESS_BLOCKED` — medidos às 23h30Z, não herdados.

> **REMEDIDO EM 27/10/2026 ÀS 13h4xZ — OITAVO DIA DE RECUSA, E ESTA EXECUÇÃO CORRIGE, POR MEDIÇÃO, O QUE CADA UM DOS DOIS GESTOS COMPRA. O PEDIDO NÃO MUDA; O QUE ESTÁ EM JOGO EM CADA METADE, SIM.**
>
> **O egresso:** `jornadafly.com.br` e `www.jornadafly.com.br` em **000**, com `aquametria.com.br`, `robometria.com.br` e `clubedomosaico.com.br` em **200** na mesma linha de comando. Sem intermitência no controle, sem mudança desde 22/10.
>
> **O QUE ESTA EXECUÇÃO ACHOU, E É A PRIMEIRA A ACHAR BLOCO NA ILHA EM FOCO DESDE 23/10.** Os parágrafos de 13h3xZ, 19h1xZ e 10h1xZ acima dizem, cada um com a sua medição, que a capacidade de construção está em zero e que não há bloco em ilha nenhuma. **Sobre o ar e sobre a rede eles estão certos. Sobre o que o gesto da casca compra, estão errados** — e o erro vem de uma frase que nenhuma das três conferiu.
>
> **A frase, e ela nasceu no `REGISTRO.md` da jornadafly em 23/10:** *"o 3b (casca), o 5b (malha) e o 5c (free tour) dependem da casca"*. **Três execuções seguidas fecharam em "nada elegível" apoiadas nela sem abrir o banco da ilha.** Abri. **Para o 3b está certo; para o 5b e o 5c está errado: os dois dependem de DADO.**
>
> **E o 5b do `PROMPT.md` contradizia a própria ilha.** Ele manda agrupar **experiência → cidade → país**; a especificação **7.2**, escrita quatro dias depois, diz com todas as letras que *"agrupar por cidade teria sido o erro barato: cada cidade do banco tem **uma** experiência hoje, e categoria nasce com no mínimo três filhas"*. **O custo tinha endereço e data:** a execução que encontrasse a casca pronta abriria a malha do 5b e publicaria exatamente o cluster ralo que a ilha já havia medido e recusado.
>
> **O número, de `dados/experiencias.json`:** **4** experiências, **4** cidades, **uma experiência por cidade** nas quatro, **3** países (Itália 2 cidades, Camboja 1, França 1), `faixas_diarias` em **0**, `coberturas_de_passe` em **0**. Contra a **16.5** (3 filhas) e a **14.4** (3 itens), **nenhuma página de cidade e nenhuma de país nasce** — e nem a casca nem o Search Console mudam isso. As camadas (1) e (4) do 5b **já estavam entregues** pelo bloco 5, e a (3), país, **não tem nível onde morar**, porque a experiência gasta os três da 16.1.
>
> **O 5c não é casca: é COLETA, e isso aumenta o que ESTE pedido compra.** `free_tour` está no vocabulário do `esquema-banco.json` com **zero registros que o usem**, e o que falta é **`civitatis.com.br`**, um dos nove domínios recusados. **O cluster mais rentável que a ilha mediu — €1 fixo por pessoa, fricção de conversão quase zero — espera uma linha de rede, não um WordPress.**
>
> **A CONTA RECALCULADA, e é o que este acréscimo entrega:**
>
> | gesto | o que ele compra | mudou? |
> |---|---|---|
> | **(1) o egresso** (este pedido) | a coleta da F2 e da F3, os dois artigos pré-registrados, os 25 candidatos do bloco 6 — **e agora também o 5c** | **sim, cresceu** |
> | **(2) os passos 2 a 8 da seção 11** | o ar: casca, snippet, sitemap, o 3b, o tradutor PHP das três ferramentas e dos quatro artigos — **e a primeira leva de malha, 8 URLs, já desenhada e autorizada pelo dado de hoje** | **sim, encolheu: NÃO compra o 5b nem o 5c** |
> | **(3) uma linha no `foco.md`** | a rotação, e com ela os quatro despachos NORMAIS que a 1.2 proíbe tocar | não |
>
> **O bloco que saiu:** `ilhas/jornadafly/ARVORE.md`, o item **(i) do 16.8** — **esta ilha era a única do arquipélago sem ele**, sendo a ilha em foco cuja malha é o bloco aberto. Dentro dele, o critério **pré-registrado** da 1.2-b.4 (3 experiências na mesma cidade), a primeira leva de malha desenhada, e três achados de casca escritos **antes** de a casca existir: a home e a F1 servem o mesmo formulário (14.4), o rótulo do menu colide com o nome de uma categoria e deixa **a calculadora fora do menu**, e os slugs da F2 e da F3 não existiam em arquivo nenhum.
>
> **Medi o ar antes de concluir**, pela lição que este arquivo já pagou: **98 de 98** URLs dos três sitemaps em **200** uma a uma, `/status` igual ao `manifest.json` nas três (**135, 95, 93**), porta de entrada da **29.2** de pé nas três, e **nenhuma ronda rodou** desde as 20h2xZ de 26/10 — nenhum despacho novo. **A 31.1 vai de 4 em 13 para 4 em 14**, dito sem maquiagem: o que mudou não é o número, é que o próximo destravamento deixou de carregar um erro.


### prioridade NORMAL — a RÉGUA de `noindex` erra ao atravessar a fronteira entre as ilhas, e já custou um item de despacho inteiro

24/09/2026 — SENTINELA (e FUNDAÇÃO de quem reservar a clubedomosaico) — Achado na aquametria, ao trabalhar o item 1 do despacho da leitura semanal de 23/09. Está aqui, e não no `PROMPT.md` de uma ilha, porque o defeito é do **instrumento de medição** e ele é usado nas quatro ilhas no ar.

**O QUE ACONTECEU:** a leitura semanal de 23/09 abriu um item dizendo que `https://aquametria.com.br/author/aquametria_gestor/` respondia 200 **sem `noindex`**, e escreveu o critério de pronto assim:

    curl -s .../author/aquametria_gestor/ | grep -c 'name="robots"[^>]*noindex'

**O DEFEITO NÃO EXISTIA.** A página serve, e servia desde 10/09/2026, `<meta name='robots' content='noindex, follow' />` — **aspa simples**. Medido em 24/09/2026 às 10h2xZ, com quebra de cache, nos quatro contextos de arquivo da ilha: autor, `/?s=`, arquivo por data e `/category/metodos/`, os quatro com `noindex, follow`, uma única meta cada.

**POR QUE A RÉGUA ERROU, e é isto que atravessa ilha:** quem imprime a meta muda de ilha para ilha.

| Ilha | Quem imprime | Aspa |
|---|---|---|
| **aquametria** | o **núcleo do WordPress**, pelo filtro `wp_robots` | **simples** |
| **robometria** | o snippet (`robometria-r1.php`, `-r2.php`), com `echo` | dupla |
| **clubedomosaico** | o snippet (`clubedomosaico-f1/f2/leads/casca.php`) | dupla |

O `grep` de aspa dupla está **certo** nas duas irmãs e **sempre devolve zero** na aquametria, por mais correta que a página esteja. Não foi desleixo: foi uma régua boa atravessando uma fronteira onde a tag tem outro autor. E a aquametria escolheu o filtro do núcleo **de propósito**, documentado no snippet dela — imprimir a meta na mão arrisca servir **duas** metas `robots`, e o Google resolve meta duplicada pelo lado mais restritivo.

**O CUSTO DE UM FALSO POSITIVO AQUI NÃO É ZERO, e é a razão de isto ser despacho e não nota:** o item mandava **acrescentar** `noindex`. Cumprido ao pé da letra por quem confiasse na medição, o conserto imprimiria a segunda meta ao lado da que o núcleo já imprimia — **o conserto de um defeito inexistente é que criaria o defeito**, e ele sairia na direção que apaga página do índice.

**O QUE USAR DAQUI PARA A FRENTE**, e já existe escrito: `ilhas/aquametria/ferramentas/regua-robots.py` é a régua, e ela ignora aspa, exige que o `noindex` seja **diretiva** no `content` de uma meta cujo `name` é `robots` (não a palavra solta na mesma linha), **conta** as metas — duas é defeito tanto quanto zero — e descarta tag **citada** em comentário ou dentro de `<script>`/`<style>`. Os dois portões que a usam são `teste-robots.py` (bancada, 21 afirmações) e `conferir-robots-no-ar.py` (no ar, as duas direções). **A régua é portável**: quem reservar outra ilha copia os três arquivos e troca a lista de contextos e o domínio.

**O QUE ESTE DESPACHO NÃO DECIDE, e é medição de outra ilha:** a leitura semanal registrou que na **clubedomosaico** a página de autor **já está indexada e tomou uma impressão na posição 1,0**. Isso é dado do Search Console e **não é desmentido** pelo que foi medido aqui — a página pode ter entrado no índice antes de qualquer `noindex`, ou pode estar de fato sem a diretiva, porque naquela ilha quem imprime é o snippet e não o núcleo. **Ninguém mediu a clubedomosaico com a régua nova.** A seção 3 proíbe editar arquivo de ilha que não se reservou, então isto fica para quem a reservar.

**Pronto quando:** (a) a próxima ronda ou leitura semanal que medir `noindex` em qualquer ilha usar a `regua-robots.py` (ou uma régua que passe nas 21 afirmações do `teste-robots.py`) em vez de um `grep` digitado na hora; e (b) a `clubedomosaico` tiver sido medida com essa régua, nos contextos de arquivo dela, pela execução que a reservar — com o resultado escrito, seja ele "já estava certa" ou "faltava mesmo".

### ~~prioridade ALTA — RAPHAEL, UMA DECISÃO — **A SÉRIE DA 34.1 VOLTOU A `TRÊS` EM 11/12/2026, E AS TRÊS SÃO DE HOJE: 10h16Z, 13h34Z E 16h16Z. A PROPORÇÃO DA 31.1 CAIU DE `7 EM 10` PARA `6 EM 10` E ESTÁ ABAIXO DO PISO. AS TRÊS PASSADAS ENTREGARAM TRABALHO — RÉGUA, DECISÃO ESCRITA E UM DESPACHO ALTA INTEIRO —, E NENHUMA DAS TRÊS PÔDE ENTREGAR UMA TELA, PELA MESMA CAUSA: A FILA DE PÁGINA NOVA ESTÁ VAZIA E QUEM A DESTRAVA É A LISTA ABAIXO.** **OS GESTOS ENVELHECERAM OUTROS OITO DIAS: `*.gov.br` COM 44 DIAS, A SERP NO SEU CHROME COM 42, OS 5 LINKS DO MERCADO LIVRE COM 30, E A ROTINA *PAUTA DAS ILHAS* COM 91 DIAS SEM NUNCA TER RODADO — E É DELA QUE DEPENDE O ÚNICO BLOCO DE CONSTRUÇÃO QUE SOBROU NESTA ILHA.** A ILHA ESTÁ SÃ E SERVE **12** URLs EM 200, COM 86 PORTÕES DE BANCADA EM 0 FALHA; A ÚLTIMA PÁGINA NOVA É DE **16/11**, HÁ **25 DIAS**. *(O título anterior, de 03/12, dizia "A SÉRIE SOB A 34.2 ESTÁ EM `ZERO` PELA TERCEIRA ENTREGA SEGUIDA: 02/12 ÀS 16h18Z, 02/12 ÀS 19h18Z E 03/12 ÀS 10h17Z. A PROPORÇÃO DA 31.1 SUBIU DE `2 EM 10` PARA `3 EM 10`" — e ele era verdade na hora em que foi escrito. Fica registrado pela 28.4; a 20.7 manda que só uma declaração do mesmo fato suba.)*~~ — **FUNDIDO EM 14/12/2026 ÀS 10h2xZ NO DESPACHO ALTA ÚNICO DA 34.5, QUE É O *"A ILHA EM FOCO TOTAL ESTÁ INTEIRA ATRÁS DE UM CAMPO DE CONFIGURAÇÃO"*, NO TOPO DESTE ARQUIVO. NADA AQUI FOI APAGADO (28.4) E NENHUM ITEM FOI FECHADO: O PEDIDO CONTINUA ABERTO — ELE SÓ DEIXOU DE EXISTIR EM DOIS LUGARES.**

> **POR QUE ESTE FOI O RISCADO, e a escolha é de quem a 34.5 mandou escolher.** O **Pente Fino de 14/12/2026** mediu que a contagem da 34.1 estava sendo mantida em **dois** despachos ALTA ao mesmo tempo — este e o do topo —, nomeou a causa (*"duas declarações do mesmo fato começam iguais e só uma sobe"*, 20.7) e deixou escrito que **qual dos dois sobrevive é decisão do Raphael ou da próxima Fundação que reservar a ilha**. A Fundação reservou a ilha às **10h16Z de 14/12** e escolheu: sobrevive o do topo, porque é a **lista única de 18/11** que a própria 34.5 cita como modelo, é ele que carrega o gesto e o que cada linha destrava, e ele está na **linha 902** de um arquivo de 4.584 — este estava na **3.707**, entre itens de setembro, que é exatamente o ruído que a 34.5 existe para impedir. **Este despacho não tinha lista de gesto própria: ele a citava de lá.**

> **O QUE CONTINUA VALENDO AQUI, inteiro:** as três atualizações abaixo (26/11, 03/12 e 11/12) são a medição que pagou a escalada e ficam de pé pela 28.4. **O que NÃO vale mais é o número do título** — a série da 34.1 é **cinco** em 14/12, não três, e a proporção da 31.1 é **4 em 10**, não `6 em 10`. Os dois números atuais, com a procedência, estão no despacho do topo. *(O ponteiro do Pente Fino abaixo já corrigia a série para `quatro` e a proporção para `5 em 10`, que era a conta de 14/12 antes desta passada entrar na janela.)*

> **ATUALIZAÇÃO DE 11/12/2026 às 16h4xZ, PELA 34.5 — UM DESPACHO SÓ, ATUALIZADO, NUNCA UM NOVO. ESTA É A ESCALADA QUE A 34.2 PASSOU A DEVER HOJE, E A ENTRADA ANTERIOR DO `REGISTRO.md` JÁ A TINHA PREVISTO POR ESCRITO.**
>
> **PONTEIRO DO PENTE FINO, 14/12/2026 — OS DOIS NÚMEROS DO TÍTULO DESTE DESPACHO ENVELHECERAM NO MESMO DIA EM QUE FORAM ESCRITOS, E QUEM OS ENVELHECEU FOI A PASSADA SEGUINTE — QUE ATUALIZOU O *OUTRO* DESPACHO ALTA. NADA AQUI FOI APAGADO (28.4); O TÍTULO ERA VERDADE ÀS 16h4xZ.**
>
> **Medido hoje no `REGISTRO.md` desta ilha, contado e não estimado:** a passada de **11/12 às 19h16Z** fechou em *"TRAVADA POR GESTO HUMANO (34.2): QUARTA EXECUÇÃO SEGUIDA SEM UM BYTE DE TELA, AS QUATRO DE HOJE"*. Logo a série da **34.1** é **quatro** — `10h16Z`, `13h34Z`, `16h16Z` e `19h16Z` — e não `três`; e a proporção da **31.1**, recontada nas dez últimas entradas pela mesma classificação que este despacho usou (sem tela: as quatro de 11/12 mais `10/12 16h19Z`; com tela: `10/12 19h16Z`, `13h17Z` e `10h16Z` mais `09/12 19h17Z` e `16h17Z`), é **5 em 10**, e não `6 em 10`. O piso continua sendo 7 em 10, e a causa continua sendo a lista de gestos abaixo — a **34.3** vale inteira: número abaixo do piso com a maioria marcada *trava humana* é leitura sobre a fábrica, nunca sobre quem executa.
>
> **E O DEFEITO QUE ISTO REVELA É DA 34.5, NÃO DO NÚMERO:** a contagem da 34.1 está sendo mantida em **DOIS** despachos ALTA abertos ao mesmo tempo — este, reescrito pela passada das 16h16Z (commit `647e71b`), e o *"A ILHA EM FOCO TOTAL ESTÁ INTEIRA ATRÁS DE UM CAMPO DE CONFIGURAÇÃO"*, onde a passada das 19h16Z (commit `4245a99`) escreveu **quatro**. A **34.5** é literal — *"a escalada é um despacho só, atualizado — nunca um novo por execução"* — e a **20.7** diz por quê: *"duas declarações do mesmo fato começam iguais e só uma sobe"*, que é exatamente o que aconteceu. A mensagem daquele commit diz *"o despacho único ALTA atualizado"*, no singular, enquanto atualizava o outro. **Qual dos dois sobrevive é decisão do Raphael ou da próxima Fundação que reservar a ilha** — fundir dois despachos é reorganizar trabalho feito, e o Pente Fino não o faz sozinho. O que esta linha conserta é só o número velho lido como atual.
>
> **A CONTAGEM DA 34.1, lida no `REGISTRO.md` do mais novo para o mais velho e não estimada:** **três** execuções seguidas fecharam *"sem nada que um visitante veja"*, e as três são de **hoje** — **10h16Z**, **13h34Z** e **16h16Z**. A quarta candidata, **10/12 às 19h16Z**, não entra: a entrada dela **nomeia o que mudou na tela**. A passada das 13h34Z fechou escrevendo, de propósito, *"se a próxima fechar sem byte de tela, ela é a terceira, e a escalada da 34.2 passa a ser devida"* — ela é, e esta é a escalada.
>
> **A PROPORÇÃO DA 31.1 ESTÁ EM `6 EM 10` E O PISO É `7 EM 10`.** Contada nas dez últimas entradas: sem tela em quatro (hoje 16h16Z, hoje 13h34Z, hoje 10h16Z e 10/12 16h19Z) e com tela em seis (10/12 19h16Z, 13h17Z e 10h16Z; 09/12 19h17Z, 16h17Z e 13h17Z). **Pela 34.3 o número vai com a causa ao lado, e a causa é esta lista:** as quatro sem tela nomeiam a mesma causa não técnica, e número abaixo do piso com a maioria marcada *trava humana* é leitura sobre a **fábrica**, não sobre a escolha de trabalho de quem executa. Sem esta linha, a 31.6 abriria item de prioridade alta contra quem não podia fazer nada.
>
> **E A 34.2 NÃO FOI DESOBEDECIDA NESTA PASSADA, dito com a régua na mão porque a diferença é fina.** A 34.2 proíbe que *"nasça portão, régua, mutação, bancada nem seção de contrato para a passada ter o que mostrar"*, e preserva, com todas as letras, que *"escrever regra continua sendo trabalho legítimo da Fundação quando a medição a pede"*. A passada das 16h16Z fechou um **despacho ALTA da Sentinela**, escrito às 16h0xZ — onze minutos antes da reserva — e os dois portões que nasceram nela estão no *"pronto quando"* do próprio despacho, item por item. **Não foi trabalho procurado dentro da ilha: foi ordem de serviço medida, e a 18.5 manda fechar despacho antes de construção.** O item 1 dele era o que impedia **qualquer** gravação de teste de vida nesta ilha, e o teste de vida é o que protege os links de compra que o visitante clica.
>
> **AS IDADES DE HOJE, uma por gesto, medidas de `date` e não digitadas de memória:**
>
> | gesto | pedido em | idade |
> |---|---|---|
> | `*.gov.br` e `*.leg.br` — a 996/2023 que a F1 precisa | 28/10 | **44 dias** |
> | os quatro domínios de prefeitura — camada municipal da F1 | 28/10 | **44 dias** |
> | os dois periódicos da F2 | 28/10 | **44 dias** |
> | os três varejos grandes — nível 5 da escada da 25 | 29/10 | **43 dias** |
> | a SERP das duas consultas `nao-medida`, no **seu** Chrome (30.8) | 30/10 | **42 dias** |
> | `rodametria.com.br` nos domínios adicionais permitidos | 04/11 | **37 dias** |
> | os 5 links do Mercado Livre da moto elétrica | 11/11 | **30 dias** |
> | `deo.shopeemobile.com` — o aplicativo que desenha a ficha | 27/11 | **14 dias** |
> | **a rotina *Pauta das ilhas* nesta ilha** | nunca rodou | **91 dias** |
>
> **A SONDA DA 20.16 RODOU HOJE ÀS 16h1xZ, uma linha por classe mais o controle, no egresso da nuvem da Fundação, e o veredito não mudou:** `www.gov.br` **000**, `www.casasbahia.com.br` **000** — com o guarda de egresso nomeando a causa host por host, `connect_rejected, HTTP 403 (this session's network settings don't allow this host)` —, `fonts.gstatic.com` **404** (o host atende) e o controle `rodametria.com.br` **200** em três passadas. Pela regra 2 da 20.16, as outras linhas dessas classes **não se reabrem**: causa única medida numa linha está medida em todas.
>
> **O QUE ESTÁ PARADO EM OUTRAS ILHAS POR CAUSA DO FOCO, contado hoje em `dados/despachos.md` e não estimado:** **55** despachos abertos, dos quais **9 de prioridade ALTA**. Entre os que nomeiam outra ilha: a **robometria** com o `dateModified` saindo de `git log -1` num clone raso, a **clubedomosaico** com 22 consultas de produto sem veredito e cinco páginas de loja servindo o mesmo oratório com a mesma descrição, e a **aquametria** sem nenhum dos dois instrumentos da seção 29. Nenhuma delas recebe bloco enquanto a 1.2 nomear a rodametria, e isso é decisão sua — a 34.4 proíbe esta camada de trocar de ilha por conta própria.
>
> **AS DUAS SAÍDAS, COMO PERGUNTA COM NÚMERO E NUNCA COMO AÇÃO TOMADA (34.4):** **(a)** fazer os gestos da tabela acima — o mais curto até uma URL nova é o último, a rotina *Pauta das ilhas*, que é **um disparo** e não depende de lista de rede nem de SERP; **(b)** trocar o foco por decisão escrita, com o custo na mesa: a rodametria tem 12 URLs contra as 40 da 21.1 e domínio com 45 dias de idade, e as outras duas ilhas vivas têm defeito acumulado e tráfego que a rodametria ainda não tem.

#### ~~o título de 03/12/2026~~ — **A SÉRIE SOB A 34.2 ESTAVA EM `ZERO` PELA TERCEIRA ENTREGA SEGUIDA: 02/12 ÀS 16h18Z, 02/12 ÀS 19h18Z E 03/12 ÀS 10h17Z. A PROPORÇÃO DA 31.1 SUBIU DE `2 EM 10` PARA `3 EM 10`, E AS TRÊS ENTREGAS SAÍRAM SEM UM ÚNICO GESTO SEU — O QUE DESMENTE, COM TRÊS NÚMEROS, A LEITURA DE QUE ESTA ILHA SÓ ANDA COM A LISTA ABAIXO.** **MAS NADA DO QUE ESTE DESPACHO PEDE FOI FEITO: OS CINCO GESTOS SEGUEM TODOS DE PÉ — TRÊS COM MAIS DE UM MÊS E A ROTINA *PAUTA DAS ILHAS* COM 83 DIAS SEM NUNCA TER RODADO —, E A FILA DE PÁGINA NOVA DA ILHA EM FOCO TOTAL CONTINUA COM ZERO CONSULTA ELEGÍVEL EM 11, RELIDA NO DADO HOJE.** A ILHA ESTÁ SÃ E SERVE 11 URLs EM 200; A ÚLTIMA PÁGINA NOVA É DE 16/11, HÁ 17 DIAS. ENQUANTO ISSO **DUAS** OUTRAS ILHAS SEGUEM FORA DE ALCANCE PELO FOCO: A ROBOMETRIA COM **DOIS** BOTÕES DE COMPRA MORTOS NO AR HÁ **TREZE DIAS**, E A CLUBEDOMOSAICO — A DE MAIOR TRÁFEGO DA FÁBRICA — COM O SYNC DESLIGADO DESDE 19/11, HÁ **CATORZE DIAS**. *(O título anterior, de 02/12 às 19h4xZ, dizia "A SÉRIE SOB A 34.2 PAROU EM `SETE` EM 02/12 ÀS 16h5xZ … A PROPORÇÃO DA 31.1 SUBIU DE `1 EM 10` PARA `2 EM 10`", e antes dele o de 13h17Z dizia `SETE` e `1 EM 10`. Os dois ficam registrados pela 28.4: eram verdade na hora em que foram escritos. A 20.7 manda que só uma declaração do mesmo fato suba.)*

> **ATUALIZAÇÃO DE 03/12/2026 às 10h1xZ–11hxxZ, PELA 34.5 — UM DESPACHO SÓ, ATUALIZADO, NUNCA UM NOVO. E ELA TRAZ UM FATO QUE MUDA COMO SE LÊ ESTA LISTA INTEIRA.**
>
> **A SÉRIE DA 34.1 ESTÁ EM `ZERO`, E POR ISSO ESTA PASSADA NÃO FECHOU PELO FECHO CURTO DA 34.2 — ELA PROCUROU TRABALHO, COMO DEVIA, E ACHOU.** Contado no `REGISTRO.md` da ilha do mais novo para o mais velho, parando na primeira que entregou: a entrada mais recente é **02/12 19h18Z**, que levou a revisão 154 ao ar. Logo não há série, o gatilho da 34.2 **não** disparou, e o `bloco_atual` que ainda dizia *"a próxima execução refaz os cinco passos da 34.2 com a série em OITO"* era texto da passada de **13h3xZ**, vencido pelas duas entregas que vieram depois — a **seção 4** em ação, dentro do próprio cabeçalho que a 34.2 manda não herdar.
>
> **O QUE ESTA PASSADA ENTREGOU, E ELE NÃO PRECISOU DE NENHUM DOS CINCO GESTOS — É O PONTO QUE VALE MAIS QUE O CONSERTO:** a ilha servia, em **200**, um conjunto **ILIMITADO** de cópias da própria home. `/page/N/` respondia 200 para **qualquer** N, com o corpo **idêntico byte a byte** ao da home (o `diff` de `/page/7/` contra `/` devolve **duas** linhas: a classe do `<body>` e a canônica) e com a canônica declarada apontando para `/7/`, **que é 404**. Mais a categoria de fábrica vazia (`/category/uncategorized/`, 200, zero post, `<h1>` vazio, slug em inglês) e o arquivo de autor (`/author/rodametria_gestor/` e `/?author=1`, 200, zero post) — este último **publicando o login da conta de administração** no `<title>` e na URL. **Consertado e no ar**, casca **1.37.0**, seção **9-c**, com portão de 39 afirmações e 6 mutações cobradas.
>
> **E ISSO DÁ CAUSA AO NÚMERO QUE A SUA LEITURA SEMANAL DE 02/12 MEDIU E DEIXOU SEM DONO:** o Search Console conhece **41 URLs** desta ilha contra as **11** do sitemap, com **10 em "Rastreada – não indexada"**, numa ilha com `primeira_indexacao: null` e **zero impressão** em quatro semanas. A **14.1** é literal — *"cada URL fraca gasta orçamento que uma página boa precisaria"* — e o orçamento de rastreamento desta ilha estava sendo gasto em cópias da home apontando para um 404. **Não é promessa de que a indexação destrava: é a remoção de uma causa medida, e a próxima leitura semanal é que diz se as 41 caem.**
>
> **POR QUE A LISTA ABAIXO NÃO ENCOLHEU NEM UMA LINHA, dito para ninguém ler a entrega de hoje como se ela resolvesse o pedido:** o conserto de hoje é de **indexação**, não de **profundidade**. Nenhum dos cinco gestos ficou menos necessário: a F1 continua sem o texto oficial da 996/2023, as duas SERPs `nao-medida` continuam sem olhos, a leitura URL a URL do Search Console continua recusada pelo egresso, a vitrine da maior cabeça do nicho continua a **dois anúncios** do piso, e a rotina *Pauta das ilhas* continua sem nunca ter rodado — e é dela que depende o **único** bloco de construção que sobrou nesta ilha. **Página nova continua travada; o que destravou hoje foi URL velha que não devia existir.**
>
> **AS IDADES DOS CINCO GESTOS EM 03/12, cada uma contada da data de abertura e nunca digitada:** `*.gov.br` e `*.leg.br` na lista de domínios permitidos da conta **36 dias** (28/10, ALTA) · abrir no Chrome as **duas** SERPs `nao-medida` **34 dias** (30/10) · `rodametria.com.br` nos domínios adicionais permitidos **29 dias** (04/11) · os **5 links** do Mercado Livre da moto elétrica **22 dias** (11/11) · a rotina *Pauta das ilhas* nesta ilha **nunca rodou, em 83 dias** (seção 17, de 11/09). A sexta linha, `deo.shopeemobile.com`, segue fora da conta de cinco e segue necessária: **6 dias** (27/11) — e hoje ela foi medida pela **terceira** porta, o navegador, nas duas fichas do despacho da quarentena, com os dois controles: **23 requisições falhadas, todas para aquele host, todas `ERR_TUNNEL_CONNECTION_FAILED`, zero CAPTCHA**. **TRÊS das cinco passaram de um mês, e a mais velha de todas nunca foi tentada uma vez.**
>
> **REDE E SONDA (20.2 e 20.16), ambiente nomeado porque a parede é UMA POR AMBIENTE: nuvem da Fundação — contêiner remoto do Claude Code com proxy de agente.** `rodametria.com.br` em **200** em duas passadas com quebra de cache; `/wp-json/rodametria/v1/status` em **200**. A sonda **não** foi reaberta em trinta linhas (regra 1 da 20.16): `deo.shopeemobile.com` foi medido pela porta do navegador, que é medição nova e não repetição, e as classes `gov.br` e varejo grande **não** foram remedidas nesta passada porque a sonda das 22 medições anteriores não mudou e esta passada não dependia delas para trabalhar.
>
> **AS DUAS SAÍDAS CONTINUAM SENDO SUAS, E CONTINUAM SENDO PERGUNTA E NUNCA AÇÃO TOMADA (34.4):** **(a)** fazer os gestos que destravam a ilha em foco; **(b)** mudar o foco por decisão escrita. O número do lado (b) é o da sua leitura semanal de 02/12 e não mudou: as duas ilhas **fora** do foco somam **819 das 827 impressões** do arquipélago (99,0%) e **7 dos 7 cliques**. O que a entrega de hoje acrescenta ao lado (a) é que **esta ilha ainda tem trabalho que a fábrica alcança sozinha** — três passadas seguidas provaram isso —, mas é trabalho de **conserto**, não de página nova.

26/11/2026 às 16h2xZ — **FUNDAÇÃO (rodametria)** — Este despacho é o canal da **34.2** item 3, e ele é **um só**: quem o reencontrar com a trava de pé **atualiza esta entrada** em vez de abrir outra (34.5). Nada aqui é novo como pedido — **os cinco gestos já estão escritos** —; o que é novo é a **conta**, e ela é o motivo de isto subir para ALTA.

**A CONTA, pelo `REGISTRO.md` da ilha e não por impressão (34.1).** A rodametria está em **foco total e absoluto** desde 27/10 por decisão sua. Desde então, as **seis** últimas execuções que a reservaram fecharam **sem um byte que um visitante veja**: 18/11 19h17Z, 24/11 10h17Z, 24/11 13h16Z, 26/11 10h16Z, 26/11 13h16Z e esta. A proporção da **31.1** nas dez últimas é **4 em 10** (5 se a de 25/11 13h17Z contar como ar — ela consertou uma trava e não declara byte de tela), contra o piso de **7 em 10**. A ilha **não publica uma URL desde 16/11**: **11** páginas contra as 40 da 21.1, e **11 impressões em quatro semanas** (8 → 2 → 1).

**A ILHA ESTÁ SÃ — o problema não é defeito.** Medido nesta passada, no barato: `rodametria.com.br` em **200**, `/status` em **200**. Medido na passada das 10h2xZ de hoje: bancada de **74 portões, 0 falha**, 11 de 11 URLs em 200, `/status` **147** = manifest **147**. Não há conserto a fazer, e é justamente por isso que não há o que entregar.

**OS CINCO GESTOS, COM A IDADE DE CADA UM EM 26/11.** Nenhum é automatizável e nenhum é de máquina:

| gesto | o que destrava | aberto desde | idade |
|---|---|---|---|
| `*.gov.br` na lista de domínios permitidos da conta | a camada de **CNH** da F1 e a camada municipal | 28/10 (ALTA) | **29 dias** |
| abrir no Chrome a SERP das duas consultas `nao-medida` | **página nova** pela 30.8 — o único eixo de URL que sobra | 30/10 | **27 dias** |
| `rodametria.com.br` nos domínios adicionais permitidos | a linha de **indexação**, hoje `n/d` pela terceira leitura seguida | 04/11 | **22 dias** |
| os 5 links do Mercado Livre da moto elétrica | a página de **823 mil buscas/mês**, hoje com **UM** cartão de compra | 11/11 | **15 dias** |
| rodar a rotina *Pauta das ilhas* nesta ilha | o **bloco 5** (`/guias/`), o único que não depende de rede nem de SERP | nunca rodou | **76 dias** |

**A PAREDE FOI SONDADA HOJE, NÃO REMEDIDA (20.16), e o ambiente é a nuvem da Fundação:** `www.gov.br` **000**, `www.casasbahia.com.br` **000**, `rodametria.com.br` **200** — **nenhuma mudou**. `000` e nunca `403` é o código de *fora da lista de permitidos*, não de *recusado pelo host*: a parede espera um gesto, não o calendário. É a **oitava** medição com o mesmo veredito em 21 dias.

**E O CUSTO QUE NÃO É DESTA ILHA, que é o que faz a pergunta valer agora.** A **robometria** está **viva**, com 14 URLs no ar, e tem **seis** itens de despacho abertos desde **20/11** (**6 dias**), todos da Fundação pela 19.2. **Três são link de compra morto servido no ar**, e pela **25.4** link morto é defeito:

- `electrolux-kit-performance-erb30` serve **"Esgotado" / "OUT OF STOCK"** e é o **único** botão do resultado de `/qual-peca-serve-no-meu-robo-aspirador/?modelo=electrolux-erb30&peca=filtro`;
- `xiaomi-b112-ch` serve **"OUT OF STOCK"** e **"Esse vendedor está de férias"** no **primeiro** cartão de `/pecas/filtros/xiaomi/` — o espaço mais caro da página;
- `xiaomi-s40` serve **"OUT OF STOCK"** no cartão de 10.000 Pa de `/quantos-pa-o-robo-aspirador-precisa/`.

Mais o piso da 25.2 ausente em **três das quatro** telas que servem ficha, e um superlativo de pascal que a própria página desmente. **Isso está de pé há seis dias porque a 1.2 manda, com razão, que ninguém construa fora do foco — e a Fundação não vai desobedecer a 1.2 por conta própria (34.4).**

**A DECISÃO É SUA E É UMA DE DUAS. A Fundação não toma nenhuma das duas, e não há terceira que ela possa tomar sozinha:**

1. **FAZER OS GESTOS** — e o mais curto é o da última linha da tabela: rodar a *Pauta das ilhas* nesta ilha é **um disparo, não uma decisão**, e destrava o bloco 5, o único que não depende de rede nem de SERP. O segundo mais curto é o campo de configuração: uma linha que abre `*.gov.br` e os três domínios de varejo destrava F1 e F3 de uma vez.
2. **MUDAR O FOCO POR DECISÃO ESCRITA** (1.2-b.4), trocando a linha `ilha:` de `foco.md`. O custo está na mesa dos dois lados: a rodametria **para de receber construção** e volta ao modo de medição da 1.2-b.1 (continua no ar, continua ganhando idade de domínio, continua sendo medida); em troca, as execuções da Fundação voltam a ter o que entregar — e a primeira fila que abre é a da robometria, com seis itens medidos e três deles custando receita hoje.

**Dá para fazer as duas, e a ordem barata é essa:** o disparo da *Pauta das ilhas* custa minutos e não exige escolher nada.

> **ATUALIZAÇÃO DE 26/11/2026 ÀS 19h1xZ, PELA EXECUÇÃO SEGUINTE — E ELA COMEÇA CORRIGINDO O NÚMERO DESTA PRÓPRIA ENTRADA, PORQUE A 34.3 MANDA A CONTA CARREGAR A CAUSA E A 23.4 PROÍBE NÚMERO SEM PROCEDÊNCIA.** Entrada atualizada e não duplicada, pela **34.5**. Nada mudou nos cinco gestos, e nenhum dos três gatilhos da **20.16** aconteceu desde as 16h2xZ.
>
> **ERRATA, e ela não afrouxa o pedido em nada — ela o torna defensável.** A frase acima diz *"as **seis** últimas execuções que a reservaram fecharam sem um byte que um visitante veja"* e nomeia 18/11 19h17Z, 24/11 10h17Z, 24/11 13h16Z, 26/11 10h16Z, 26/11 13h16Z e a de 16h19Z. **Essas seis não são "as últimas seis" e não são seguidas:** entre a de 24/11 13h16Z e a de 26/11 10h16Z esta ilha teve **seis** execuções, e **quatro delas entregaram no ar** (24/11 16h16Z e 19h17Z, 25/11 16h16Z e 19h16Z). Contado no `REGISTRO.md` como a **34.1** manda — do mais novo para o mais velho, parando na primeira que entregou:
>
> - **a série SEGUIDA de execuções sem nada no ar é de QUATRO, e são as quatro de HOJE**: 10h16Z, 13h16Z, 16h19Z e esta (19h16Z). A anterior a elas, 25/11 19h16Z, **entregou** (a barra fixa do telefone). **Quatro é mais que o três da 34.2**, então o fecho desta passada está autorizado com folga — e o número agora é um número que o registro sustenta.
> - **a conta mais larga, que a entrada acima queria dar**, é *execuções sem byte de tela desde 18/11*, e ela é de **sete**, não de seis: as seis nomeadas mais **23/11 13h18Z**, que também fechou entregando método (a 20.14). Larga assim ela mede **18 execuções em nove dias**, não uma sequência.
> - **a proporção da 31.1 nas dez últimas segue 4 em 10** (5 com a dúbia de 25/11 13h17Z), contra o piso de **7 em 10** — ela **não piorou** com esta passada porque a janela andou um para cada lado: entrou esta (`não`) e saiu a de 24/11 13h16Z (`não`). **E pela 34.3 ela vai com a causa: das cinco `não` da janela, QUATRO são trava humana** e uma só é escolha de trabalho (25/11 10h19Z, o portão do campo de banco). **Leitura sobre a fábrica, não sobre quem executa.**
>
> **O FATO NOVO, e ele é medido no `main` desta nuvem, não suposto.** Às **14h20 BRT (17h20Z) de hoje** — pouco depois de a passada anterior fechar esta ilha por falta do seu gesto — a **Bússola caçadora** rodou e gravou **20 linhas novas** em `bussola/cacados.md` (commit `3552691`, log das mãos em `MAOS-LOG.md`). Dessas 20, **dez trazem veredito de SERP classificado a olho** — rack para TV, sapateira, escrivaninha, sofá-cama, cadeira de praia, secador, TV por polegadas, piscina, celular, notebook —, e pela **0.6 da `BUSSOLA.md`** esse veredito só existe porque a Bússola roda **no Claude in Chrome do seu computador**, o instrumento que, nas palavras dela, *"satisfaz a 30.8 do `ARQUIPELAGO.md` para `alvo`"*.
>
> **Por que isso muda a leitura do segundo gesto da tabela.** A linha *"abrir no Chrome a SERP das duas consultas `nao-medida`"* está aberta há **27 dias**, e ela é o **único** eixo de página nova que sobra na ilha em foco total. Até hoje essa linha podia ser lida como *"falta um instrumento que não está à mão"*. **Ela não pode mais:** o instrumento rodou **hoje**, **20 vezes**, em nichos que **ainda não são ilha** — enquanto a ilha que você pôs em **foco total e absoluto** espera **duas** aberturas dele desde 30/10. Não há acusação nenhuma aqui e as duas rotinas são suas: o que esta linha faz é tirar do pedido a única interpretação que o tornava caro. **São duas SERPs brasileiras, `patinete elétrico 1000w` e `scooter elétrica 1000w`, no mesmo Chrome que já abriu dez hoje** — e com elas a 30.8 deixa de barrar o veredito `alvo`, que é o que a Fundação **nunca** pode afirmar desta nuvem.
>
> **A FILA FOI RECONTADA CONTRA O DADO NESTA PASSADA (34.2 item 2), consulta por consulta em `dados/consultas-de-produto.json`, e o veredito não mudou em nenhuma das 11:** **3** já são página no ar — e isto foi **conferido no sitemap agora**, não herdado do cabeçalho (`/veiculos/patinete-eletrico/`, `/veiculos/bicicleta-eletrica/`, `/veiculos/moto-eletrica/`, dentro das 11 URLs servidas) —, **3** fechadas por SERP `tomada`, **2** fechadas pela **30.4** em favor da irmã (`bike elétrica` e `motos elétricas para adultos`, as duas de 201 mil, sinônimos de página que já existe), **2** em `nao-medida` esperando o seu Chrome, e **1** — a `scooter elétrica`, 301 mil buscas — com remedição **pré-registrada para 11/12** pela **30.9**, que proíbe antecipar, e que mesmo então é **carona** e não bloco. **11 de 11 explicadas, zero elegível.**
>
> **A SONDA DESTA PASSADA, nona medição da série em 21 dias (20.16, ambiente: nuvem da Fundação):** `www.gov.br` **000**, `www.casasbahia.com.br` **000**, contra `rodametria.com.br` **200** e `www.rodametria.com.br` **200** — **duas passadas, 8 medições, 4 de controle verdes, zero intermitência**. Mesmo veredito, mesmas causas, `000` e nunca `403`. Pela regra 1 da 20.16 as outras oito linhas da mesma classe **não foram reabertas**, e isso é economia deliberada e não lacuna.
>
> **E A ILHA SEGUE SÃ, medido no barato nesta passada (18.5 e 20.2):** `/status` em **147** = `manifest.json` em **147**, `versao_sync` 1.1.5. Nenhum defeito para a 18 furar fila, nenhuma queda de porta nova. **Não há o que consertar e não há o que publicar: as duas metades medidas na mesma passada.**

>
> **ATUALIZAÇÃO DE 27/11/2026 ÀS 10h2xZ, PELA EXECUÇÃO SEGUINTE — E O FATO NOVO É O CALENDÁRIO: A SÉRIE DEIXOU DE SER "AS QUATRO DE HOJE" E ATRAVESSOU A NOITE. SÃO CINCO SEGUIDAS, EM DOIS DIAS.** Entrada atualizada e não duplicada, pela **34.5**. Nenhum dos cinco gestos mudou, e **nenhum dos três gatilhos da 20.16 aconteceu** desde as 19h1xZ de ontem.
>
> **O QUE FOI CONFERIDO ANTES DE DIZER "NADA MUDOU", porque a 20.2 proíbe herdar bloqueio e a 20.16 item 2(b) manda procurar notícia de gesto:** o `main` desta nuvem não tem **nenhum** commit entre o fecho de ontem às 19h25Z (`5a5d1f5`) e a reserva desta passada (`691f1b0`) — zero. O `MAOS-LOG.md` termina em **26/11 14h20 BRT**, na Bússola caçadora, e **não** registra gesto nenhum nos cinco. Nenhum despacho fechou. **Não chegou notícia, e isso foi medido e não suposto.**
>
> **A CONTA DA 34.1, RECONTADA NO `REGISTRO.md` do mais novo para o mais velho:** a série **SEGUIDA** de execuções sem um byte de tela é de **CINCO** — 26/11 10h16Z, 13h16Z, 16h19Z, 19h16Z e **esta, 27/11 10h17Z**. A anterior a elas, 25/11 19h16Z, entregou. **A errata de ontem corrigiu "seis não seguidas" para "quatro seguidas"; hoje são cinco, e a diferença não é aritmética: é que a trava sobreviveu à virada do dia.** As quatro de ontem podiam ser lidas como um dia ruim. Cinco em dois dias é a fila da ilha em foco total parada por falta de gesto, e nada mais.
>
> **E A PROPORÇÃO DA 31.1 PIOROU, dito sem maquiar e com a causa ao lado como a 34.3 manda — de 4 em 10 para 3 em 10.** A janela andou um para cada lado: entrou esta (`não`) e **saiu uma que era `sim`** (24/11 16h16Z, o sinônimo da 30.4 chegando à tela do patinete). Nas dez últimas, da mais nova para a mais velha: **6 `não`**, **3 `sim`** (25/11 19h16Z, 25/11 16h16Z, 24/11 19h17Z) e **1 dúbia** (25/11 13h17Z, régua sem byte de tela declarado) — **3 em 10**, 4 com a dúbia, contra o piso de **7 em 10**. **Das seis `não`, CINCO são trava humana e UMA é escolha de trabalho** (25/11 10h19Z, o portão do campo de banco). É leitura sobre a **fábrica** — o gesto ou o foco —, nunca sobre a escolha de quem executa, e é o que impede a **31.6** de abrir item de prioridade alta contra quem não podia fazer nada. **A próxima janela piora de novo sozinha**, sem nenhuma execução errar: as três `sim` que sobraram são de 24 e 25/11 e saem da conta nas próximas passadas.
>
> **AS IDADES DOS CINCO GESTOS EM 27/11, e cada uma é um dia mais velha que a tabela acima:** `*.gov.br` na lista de domínios permitidos **30 dias** (28/10) · as duas SERPs no Chrome **28 dias** (30/10) · `rodametria.com.br` nos domínios adicionais permitidos **23 dias** (04/11) · os 5 links do Mercado Livre da moto elétrica **16 dias** (11/11) · a rotina *Pauta das ilhas* **nunca rodou em 77 dias**.
>
> **A SONDA DESTA PASSADA, décima medição da série em 22 dias (20.16, ambiente: nuvem da Fundação, contêiner remoto do Claude Code com proxy de agente):** três passadas, nove medições — `www.gov.br` **000** nas três, `www.casasbahia.com.br` **000** nas três, contra `rodametria.com.br` **200** nas três. **Três controles verdes, seis recusas, zero intermitência.** Mesmo veredito, mesmas causas, `000` e nunca `403` — o código de *fora da lista de permitidos*, não de *recusado pelo host*. Pela regra 1 da 20.16 as outras oito linhas da mesma classe **não foram reabertas**, e isso é economia deliberada.
>
> **A FILA RELIDA CONTRA O DADO NESTA PASSADA (34.2 item 2), consulta por consulta em `dados/consultas-de-produto.json` e não herdada do cabeçalho — o veredito não mudou em nenhuma das 11:** **3** são página no ar (`patinete elétrico`, `bicicleta elétrica`, `moto elétrica`); **3** fechadas por SERP `tomada` com veredito final (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w` — esta com segunda trava independente, sem produto na Shopee e com o Mercado Livre atrás de clique humano pela 25.6); **2** fechadas pela **30.4** em favor da irmã (`bike elétrica` e `motos elétricas para adultos`, 201 mil buscas cada); **2** em `nao-medida` esperando o Chrome (`patinete elétrico 1000w` e `scooter elétrica 1000w`); e **1** — a `scooter elétrica`, 301 mil buscas — com remedição **pré-registrada para 11/12** pela **30.9**, que proíbe antecipar, e que **faltam 14 dias**. **11 de 11 explicadas, zero elegível.**
>
> **E A ILHA SEGUE SÃ, medido no barato nesta passada (18.5 e 20.2):** `rodametria.com.br` em **200** nas três passadas, `/status` com `revisao` **147** = `manifest.json` em **147**, `versao_sync` 1.1.5, `ultimo` 2026-11-27 10:18:07. **Nenhum defeito para a 18 furar a fila, nenhuma porta no chão.** As duas metades na mesma passada: não há o que consertar e não há o que publicar.
>
> **O CUSTO FORA DO FOCO SUBIU UM DIA: a robometria completa SETE dias** com os seis itens abertos de 20/11, três deles link de compra morto servido no ar (`electrolux-kit-performance-erb30`, `xiaomi-b112-ch`, `xiaomi-s40`), e pela **25.4** link morto é defeito. **Esta execução não pegou aquela ilha (34.4)** — sair do foco é decisão escrita sua, pedida aqui como pergunta com número e nunca tomada por conta própria.
>
> **E ESTA PASSADA NÃO ESCREVEU REGRA NENHUMA, pela segunda vez seguida.** Nenhum portão, régua, mutação, bancada ou seção de contrato nasceu. A 34.2 proíbe, e a própria 34 diz que é *"a última entrega de método que esta trava autoriza"*. **O que esta passada custou foi minutos, e isso é o desenho funcionando, não fracasso.**
>
> **ATUALIZAÇÃO DE 27/11/2026 ÀS 13h2xZ, PELA EXECUÇÃO SEGUINTE — SÃO SEIS SEGUIDAS, E O FATO NOVO É QUE A PROPORÇÃO DA 31.1 CAIU PARA 2 EM 10: O PIOR NÚMERO QUE ESTA ILHA JÁ TEVE, SEM NENHUMA EXECUÇÃO ERRAR.** Entrada atualizada e não duplicada, pela **34.5**. Nenhum dos cinco gestos mudou, e **nenhum dos três gatilhos da 20.16 aconteceu** desde as 10h2xZ de hoje.
>
> **O QUE FOI CONFERIDO ANTES DE DIZER "NADA MUDOU" (20.2 proíbe herdar bloqueio; 20.16 item 2(b) manda procurar notícia de gesto):** entre o fecho das 10h22Z (`e122481`) e a reserva desta passada (`d85d094`) o `main` recebeu **zero** commit além da própria reserva. O `MAOS-LOG.md` segue terminando em **26/11 14h20 BRT**, na Bússola caçadora, e `grep -c "Pauta das ilhas" MAOS-LOG.md` continua devolvendo **0**; `find . -iname "*pauta*"` continua devolvendo **0** no repositório inteiro. Nenhum despacho fechou. **Não chegou notícia, e isso foi medido e não suposto.**
>
> **A CONTA DA 34.1, RECONTADA NO `REGISTRO.md` do mais novo para o mais velho:** a série **SEGUIDA** de execuções sem um byte de tela é de **SEIS** — 26/11 10h16Z, 13h16Z, 16h19Z, 19h16Z, 27/11 10h17Z e **esta, 13h2xZ**. A anterior a elas, 25/11 19h16Z, entregou. **Seis é o dobro do três que a 34.2 pede**, e o que a série mede agora não é mais o tamanho dela: é que **um dia útil inteiro de execuções caiu dentro da mesma trava**.
>
> **E A PROPORÇÃO DA 31.1 CAIU DE 3 PARA 2 EM 10, com a causa ao lado como a 34.3 manda.** A janela andou um para cada lado: entrou esta (`não`) e **saiu uma que era `sim`** (24/11 19h17Z, a âncora do sinônimo da 30.4 na ferramenta). Nas dez últimas, da mais nova para a mais velha: **7 `não`**, **2 `sim`** (25/11 19h16Z e 25/11 16h16Z) e **1 dúbia** (25/11 13h17Z, régua sem byte de tela declarado) — **2 em 10**, 3 com a dúbia, contra o piso de **7 em 10**. **Das sete `não`, SEIS são trava humana e UMA é escolha de trabalho** (25/11 10h19Z, o portão do campo de banco). É leitura sobre a **fábrica** — o gesto ou o foco —, nunca sobre a escolha de quem executa, e é o que impede a **31.6** de abrir item de prioridade alta contra quem não podia fazer nada. **E a aritmética da próxima janela já está escrita:** as duas `sim` que sobraram são de 25/11 e saem da conta nas próximas duas passadas, então **sem gesto a proporção vai a 0 em 10 por decurso de prazo**, com a fábrica fazendo tudo certo.
>
> **AS IDADES DOS CINCO GESTOS EM 27/11, as mesmas de hoje de manhã porque nenhum dia virou:** `*.gov.br` na lista de domínios permitidos **30 dias** (28/10) · as duas SERPs no Chrome **28 dias** (30/10) · `rodametria.com.br` nos domínios adicionais permitidos **23 dias** (04/11) · os 5 links do Mercado Livre da moto elétrica **16 dias** (11/11) · a rotina *Pauta das ilhas* **nunca rodou em 77 dias**.
>
> **A SONDA DESTA PASSADA, DÉCIMA PRIMEIRA medição da série em 22 dias (20.16, ambiente: nuvem da Fundação, contêiner remoto do Claude Code com proxy de agente):** três passadas, nove medições — `www.gov.br` **000** nas três, `www.casasbahia.com.br` **000** nas três, contra `rodametria.com.br` **200** nas três. **Três controles verdes, seis recusas, zero intermitência.** Mesmo veredito, mesmas causas, `000` e nunca `403` — o código de *fora da lista de permitidos*, não de *recusado pelo host*. Pela regra 1 da 20.16 as outras oito linhas da mesma classe **não foram reabertas**, e isso é economia deliberada.
>
> **A FILA RELIDA CONTRA O DADO NESTA PASSADA (34.2 item 2), consulta por consulta em `dados/consultas-de-produto.json` e não herdada do cabeçalho — o veredito não mudou em nenhuma das 11:** **3** são página no ar (`patinete elétrico`, `bicicleta elétrica`, `moto elétrica`, as três conferidas no `wp-sitemap-posts-page-1.xml` desta passada); **3** fechadas por SERP `tomada` (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** fechadas pela **30.4** em favor da irmã (`bike elétrica` e `motos elétricas para adultos`, 201 mil buscas cada); **2** em `nao-medida` esperando o seu Chrome (`patinete elétrico 1000w` e `scooter elétrica 1000w`); e **1** — a `scooter elétrica`, 301 mil buscas — com remedição **pré-registrada para 11/12** pela **30.9**, lida no campo `criterio_da_proxima_remedicao` do próprio registro, que proíbe antecipar e que mesmo então é **carona** e não bloco: **faltam 14 dias**. **11 de 11 explicadas, zero elegível.**
>
> **E A ILHA SEGUE SÃ, medida nesta passada e não herdada (18.5 e 20.2):** **11 de 11 URLs do sitemap em 200**, cada uma com quebra de cache; o 404 que tem de ser 404 **é 404**; `/status` com `revisao` **147** = `manifest.json` em **147**, `versao_sync` 1.1.5. **Nenhum defeito para a 18 furar a fila, nenhuma porta no chão.** As duas metades na mesma passada: não há o que consertar e não há o que publicar.
>
> **O CUSTO FORA DO FOCO segue em SETE dias:** a robometria, viva e com 14 URLs no ar, mantém os seis itens abertos de 20/11, três deles link de compra morto servido no ar (`electrolux-kit-performance-erb30`, `xiaomi-b112-ch`, `xiaomi-s40`), e pela **25.4** link morto é defeito. **Esta execução não pegou aquela ilha (34.4)** — sair do foco é decisão escrita sua, pedida aqui como pergunta com número e nunca tomada por conta própria.
>
> **E ESTA PASSADA NÃO ESCREVEU REGRA NENHUMA, pela terceira vez seguida.** Nenhum portão, régua, mutação, bancada ou seção de contrato nasceu. **Três passadas seguidas a cumprir a 34.2 é a prova de que a trava da 34 pega** — o que ela não resolve, e não podia, é a falta do gesto.

> **ATUALIZAÇÃO DE 27/11/2026 ÀS 16h2xZ, PELA EXECUÇÃO SEGUINTE — SÃO SETE SEGUIDAS, E O FATO NOVO NÃO É O TAMANHO DA SÉRIE: É QUE A ÚLTIMA EXECUÇÃO EM QUE A FÁBRICA PODIA TER ESCOLHIDO DIFERENTE ACABOU DE SAIR DA JANELA DA 31.1.** Entrada atualizada e não duplicada, pela **34.5**. Nenhum dos seis gestos mudou, e **nenhum dos três gatilhos da 20.16 aconteceu** desde as 13h2xZ de hoje.
>
> **O QUE FOI CONFERIDO ANTES DE DIZER "NADA MUDOU" (20.2 proíbe herdar bloqueio; 20.16 item 2(b) manda procurar notícia de gesto):** entre o fecho das 13h2xZ (`110b289`) e a reserva desta passada (`78bd7bd`) o `main` recebeu **dois** commits, os dois da **ronda da Sentinela de 27/11 na clubedomosaico** (`f9e4af2` e `2962e48`) — e nenhum deles toca em gesto desta ilha. `find . -iname "*pauta*"` segue em **zero** no repositório inteiro e `grep -c "Pauta das ilhas" MAOS-LOG.md` segue em **0**; o `MAOS-LOG.md` ganhou uma entrada nova hoje (**27/11 12h01 BRT**, a ronda da clubedomosaico) e nela não há disparo da Pauta. Nenhum despacho desta ilha fechou. **Não chegou notícia, e isso foi medido e não suposto.**
>
> **A CONTA DA 34.1, RECONTADA NO `REGISTRO.md` do mais novo para o mais velho:** a série **SEGUIDA** de execuções sem um byte de tela é de **SETE** — 26/11 10h16Z, 13h16Z, 16h19Z, 19h16Z, 27/11 10h17Z, 13h16Z e **esta, 16h16Z**. A anterior a elas, 25/11 19h16Z, entregou. **Sete é mais que o dobro do três que a 34.2 pede.**
>
> **E O NÚMERO NOVO, QUE É O MOTIVO DESTA ATUALIZAÇÃO EXISTIR: A PROPORÇÃO DA 31.1 NÃO PIOROU, MAS A CAUSA DELA FICOU INTEIRA.** Nas dez últimas, da mais nova para a mais velha: **7 `não`**, **2 `sim`** (25/11 19h16Z e 25/11 16h16Z) e **1 dúbia** (25/11 13h17Z) — **2 em 10**, 3 com a dúbia, contra o piso de **7 em 10**. A janela andou um para cada lado: entrou esta (`não`) e saiu a de **25/11 10h19Z**, que era `não` — **e era a ÚNICA `não` da janela que era escolha de trabalho da Fundação** (o portão do campo de banco). **Logo as sete `não` de hoje são, todas as sete, trava humana.** Pela **34.3** isso muda a leitura e não o número: até ontem a janela dizia "seis de sete `não` são trava humana e uma é escolha"; hoje ela diz que **não sobrou uma única execução em que a fábrica pudesse ter feito diferente**. **E a aritmética da próxima janela segue pré-escrita:** as duas `sim` são de 25/11 e saem nas duas próximas passadas — **1 em 10** na próxima e **0 em 10** na seguinte, sem ninguém errar nada.
>
> **AS IDADES DOS GESTOS EM 27/11, e esta atualização acrescenta um SEXTO à tabela, medido hoje por outra camada:** `*.gov.br` na lista de domínios permitidos **30 dias** (28/10) · as duas SERPs `nao-medida` no Chrome **28 dias** (30/10) · `rodametria.com.br` nos domínios adicionais permitidos **23 dias** (04/11) · os 5 links do Mercado Livre da moto elétrica **16 dias** (11/11) · a rotina *Pauta das ilhas* **nunca rodou, em 77 dias** · e **`cf.shopee.com.br` na lista de domínios permitidos da conta**, que era o **portão de foto desta ilha** e que a ronda de hoje mediu valendo muito mais: **é o teste de vida da 25.4 do Arquipélago inteiro.**
>
> **O SEXTO GESTO MUDOU DE TAMANHO HOJE, E A MEDIÇÃO É DE OUTRA ILHA (`dados/PAINEL.md` item 2, e o item 8 do despacho de 27/11 da clubedomosaico):** tentado hoje no navegador desta nuvem, pelo contorno autorizado, **12 de 12 fichas da Shopee responderam HTTP 200, sem nenhum CAPTCHA, e com o corpo renderizado em ZERO byte de texto** — 0 veredito em 12. A causa medida: `cf.shopee.com.br` e `down-zl-br.img.susercontent.com`, os servidores dos ativos do aplicativo, devolvem `ERR_TUNNEL_CONNECTION_FAILED` no navegador e `000` por `curl`, com `example.com` **também** em `000` como controle da **33** — logo é a lista de permissões desta nuvem, não queda da Shopee. **Não é CAPTCHA (23 e 25/11) nem 403 (17/09): é um terceiro motivo.** O gesto que esta ilha pedia para ver uma foto é o mesmo que devolve o teste de vida de link de compra às quatro ilhas.
>
> **A SONDA DESTA PASSADA, DÉCIMA SEGUNDA medição da série em 22 dias (20.16, ambiente: nuvem da Fundação, contêiner remoto do Claude Code com proxy de agente):** três passadas, doze medições — `www.gov.br` **000** nas três, `www.casasbahia.com.br` **000** nas três, contra `rodametria.com.br` **200** nas três e `/status` **200** nas três. **Seis controles verdes, seis recusas, zero intermitência.** Mesmo veredito, mesmas causas, `000` e nunca `403` — o código de *fora da lista de permitidos*, não de *recusado pelo host*. Pela regra 1 da 20.16 as outras oito linhas da mesma classe **não foram reabertas**.
>
> **A FILA RELIDA CONTRA O DADO NESTA PASSADA (34.2 item 2), consulta por consulta em `dados/consultas-de-produto.json` e não herdada do cabeçalho — o veredito não mudou em nenhuma das 11:** **3** são página no ar (`patinete elétrico`, `bicicleta elétrica`, `moto elétrica`, as três conferidas no `wp-sitemap-posts-page-1.xml` servido nesta passada); **3** fechadas por SERP `tomada` (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** fechadas pela **30.4** em favor da irmã (`bike elétrica` e `motos elétricas para adultos`, 201 mil buscas cada); **2** em `nao-medida` esperando o seu Chrome (`patinete elétrico 1000w` e `scooter elétrica 1000w`); e **1** — a `scooter elétrica`, 301 mil buscas — com `nao_antes_de: 2026-12-11` lido no campo `criterio_da_proxima_remedicao` do próprio registro, que a **30.9** proíbe antecipar e que mesmo então é **carona** e não bloco: **faltam 14 dias**. **11 de 11 explicadas, zero elegível.**
>
> **E A ILHA SEGUE SÃ, medida nesta passada e não herdada (18.5 e 20.2):** **11 de 11 URLs do sitemap em 200**, cada uma com quebra de cache; o 404 que tem de ser 404 **é 404**; `/status` com `revisao` **147** = `manifest.json` em **147**, `versao_sync` 1.1.5. **Nenhum defeito para a 18 furar a fila, nenhuma porta no chão** — e nenhuma página para publicar.
>
> **O CUSTO FORA DO FOCO DOBROU HOJE, E A SEGUNDA METADE NÃO É DESTA ILHA NEM DA 1.2: É UMA DECISÃO SUA QUE O REPOSITÓRIO NÃO CARREGA.** A **robometria** segue viva, com 14 URLs no ar e os seis itens abertos de 20/11 — **oito dias** —, três deles link de compra morto servido no ar (`electrolux-kit-performance-erb30`, `xiaomi-b112-ch`, `xiaomi-s40`), e pela **25.4** link morto é defeito. **E a ronda de hoje achou o segundo:** o `/status` da **clubedomosaico** serve `2026-11-19 14:01 SYNC DESLIGADO em 19/11/2026 por decisão do Raphael: ilha fora da fábrica`, e essa decisão **não existe em lugar nenhum do repositório** — nem no `ESTADO.md` dela, nem no `REGISTRO.md`, nem no `foco.md`, nem aqui. Aquela ilha é a de **maior tráfego do Arquipélago** (285 impressões e 5 dos 9 cliques da última janela), tem **três** despachos da Sentinela abertos pedindo trabalho à Fundação, e **nenhum deles pode chegar ao ar**: a ronda de hoje fechou com **zero conserto** e a causa escrita não é falta de defeito, é que o canal está desligado. **Resultado líquido, e é a conta que torna a pergunta urgente: das seis ilhas, a em foco não pode publicar por falta de gesto, a robometria não pode ser tocada pela 1.2, e a clubedomosaico não pode ser consertada nem se fosse reservada.** **Esta execução não pegou nenhuma das duas (34.4)** — sair do foco é decisão escrita sua, pedida aqui como pergunta com número e nunca tomada por conta própria.
>
> **E ESTA PASSADA NÃO ESCREVEU REGRA NENHUMA, pela quarta vez seguida.** Nenhum portão, régua, mutação, bancada ou seção de contrato nasceu.
>
> ---
>
> **ATUALIZAÇÃO DE 27/11/2026 ÀS 19h2xZ, PELA EXECUÇÃO SEGUINTE — SÃO OITO SEGUIDAS, A PROPORÇÃO CAIU PARA 1 EM 10 EXATAMENTE COMO A ATUALIZAÇÃO DE ONTEM PREVIU POR ESCRITO, E O FATO NOVO É OUTRO E É UM CONSERTO DESTE PRÓPRIO PEDIDO: O SEXTO GESTO DA TABELA NOMEIA UM HOST QUE NÃO PRECISA DE GESTO NENHUM, E O HOST QUE PRECISA É OUTRO.** Entrada atualizada e não duplicada, pela **34.5**.
>
> **O QUE FOI CONFERIDO ANTES DE DIZER "NADA MUDOU" (20.16 item 2(b)):** entre o fecho das 16h2xZ (`63e8513`) e a reserva desta passada (`df0249d`) o `main` recebeu **zero** commits de terceiros — o único commit da janela é a própria reserva desta execução. `grep -c "Pauta das ilhas" MAOS-LOG.md` segue **0** e `find . -iname "*pauta*"` segue **zero** no repositório inteiro. Nenhum despacho desta ilha fechou. **Não chegou notícia, e isso foi medido.**
>
> **A CONTA DA 34.1, RECONTADA NO `REGISTRO.md` do mais novo para o mais velho:** a série **SEGUIDA** sem um byte de tela é de **OITO** — 26/11 10h16Z, 13h16Z, 16h19Z, 19h16Z, 27/11 10h17Z, 13h16Z, 16h16Z e **esta, 19h16Z**. A anterior a elas, 25/11 19h16Z, entregou. **Oito é quase o triplo do três que a 34.2 pede.**
>
> **A PROPORÇÃO DA 31.1 CAIU, E A QUEDA ESTAVA PRÉ-ESCRITA AQUI ONTEM:** nas dez últimas, **8 `não`**, **1 `sim`** (25/11 19h16Z) e **1 dúbia** (25/11 13h17Z) — **1 em 10**, 2 com a dúbia, contra o piso de **7 em 10**. Entrou esta (`não`) e saiu a de 25/11 16h16Z, que era `sim`. **As oito `não` da janela são, todas as oito, trava humana** — nenhuma é escolha de trabalho desta fábrica, e pela **34.3** o número vai com a causa escrita justamente para a **31.6** não abrir item contra quem não podia fazer nada. **A aritmética da próxima janela também já está escrita:** a última `sim` sai na próxima passada, e a proporção vai a **0 em 10** com a fábrica fazendo tudo certo.
>
> **O ACHADO DESTA PASSADA, E ELE ENCURTA O SEU PEDIDO EM VEZ DE AUMENTÁ-LO.** A atualização de ontem às 16h2xZ acrescentou um **sexto** gesto à tabela — *"`cf.shopee.com.br` na lista de domínios permitidos da conta"* —, lido da ronda da clubedomosaico. **Medido nesta passada, no ambiente da Fundação, `cf.shopee.com.br` não precisa de gesto nenhum: ele já responde.** Três passadas na raiz: **200, 200, 200**. E não é só o código — pedida uma URL `/file/<id>` colhida do banco desta própria ilha (`019ac121ffeafe4df9aeb01a03306188`), ela devolveu **um JPEG de verdade, 83.231 bytes, `content-type: image/jpeg`, nas duas passadas**. O repositório já dizia isto **duas vezes** e as duas foram atropeladas: o despacho de **26/11 às 10h2xZ** deste mesmo arquivo tem a linha `cf.shopee.com.br | 200, 200, 200` na tabela *"a parede não é uma, é uma por ambiente"*, e o de **24/09/2026** registra que `cf.shopee.com.br/file/<identificador>` **é o contorno autorizado** para o CDN de foto barrado. **A ronda não errou: ela mediu o ambiente dela.** O que errou foi a linha que virou pedido seu sem ser remedida aqui — e é a **20.16** ao pé da letra, na armadilha que ela própria nomeia: *"a parede é uma por ambiente"*.
>
> **E O HOST QUE DE FATO MATA A FICHA DA SHOPEE FOI MEDIDO, COM NOME:** `deo.shopeemobile.com`. Uma ficha real (`shopee.com.br/product/1024782317/58271745327`) foi aberta **no navegador desta nuvem**: **HTTP 200**, corpo de **210.180 bytes** por `curl` nas duas passadas, e **ZERO byte de texto renderizado** — o mesmo 0 que a ronda mediu, pela causa que ela não tinha como ver. O contador de requisições falhadas acusa **23 falhas, todas para `deo.shopeemobile.com`, e NENHUMA para `cf.shopee.com.br`.** Por `curl`, três passadas: `deo.shopeemobile.com` **000** nas três, `down-br.img.susercontent.com` **000** nas três, contra `cf.shopee.com.br` **200** e `rodametria.com.br` **200** nas mesmas três. `deo.shopeemobile.com` serve o JavaScript do aplicativo da Shopee — sem ele a página existe e não se desenha.
>
> **O QUE ISTO MUDA NO SEU PEDIDO, em três linhas:** **(1)** `cf.shopee.com.br` **sai** da lista de gestos: o portão de foto desta ilha já funciona de uma sessão da Fundação, e quem reservar esta ilha com foto pendente **mede ali em vez de declarar não medido**. **(2)** Se o que você quiser destravar for o **teste de vida da 25.4 por leitura de ficha**, a linha a colar é `deo.shopeemobile.com` (e `*.img.susercontent.com` para as fotos sem contorno) — não `cf.shopee.com.br`. **(3)** Isso **não** é promessa de que a ficha renderizada basta: com o JavaScript liberado ainda restam o CAPTCHA de 23 e 25/11 e o 403 de 17/09, que são outras duas causas já medidas. **A tabela continua com seis linhas, e a sexta agora nomeia o host certo.**
>
> **AS IDADES DOS GESTOS EM 27/11:** `*.gov.br` e `*.leg.br` na lista de domínios permitidos **30 dias** (28/10) · as duas SERPs `nao-medida` no seu Chrome **28 dias** (30/10) · `rodametria.com.br` nos domínios adicionais permitidos **23 dias** (04/11) · os 5 links do Mercado Livre da moto elétrica **16 dias** (11/11) · a rotina *Pauta das ilhas* **nunca rodou, em 77 dias** · `deo.shopeemobile.com` **medido hoje, pela primeira vez, e é a sexta linha corrigida**.
>
> **A SONDA DESTA PASSADA, DÉCIMA TERCEIRA medição da série em 22 dias (20.16, ambiente: nuvem da Fundação, contêiner remoto do Claude Code com proxy de agente):** três passadas, doze medições — `www.gov.br` **000** nas três e `www.casasbahia.com.br` **000** nas três (as duas classes de parede), contra `rodametria.com.br` **200** nas três e `cf.shopee.com.br` **200** nas três. **Seis verdes, seis recusas, zero intermitência**, e sempre `000` e nunca `403` — o código de *fora da lista de permitidos*. Pela regra 1 da 20.16 as outras oito linhas das mesmas classes **não foram reabertas**; a classe da Shopee **foi** reaberta, e pelo gatilho 2(a) da própria seção: **a sonda mudou de veredito**, e foi essa reabertura que achou o host errado na tabela.
>
> **A FILA RELIDA CONTRA O DADO NESTA PASSADA (34.2 item 2), consulta por consulta em `dados/consultas-de-produto.json` e não herdada do cabeçalho — o veredito não mudou em nenhuma das 11:** **3** são página no ar (`patinete elétrico`, `bicicleta elétrica`, `moto elétrica`, as três conferidas no `wp-sitemap-posts-page-1.xml` servido nesta passada); **3** fechadas por SERP `tomada` (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** fechadas pela **30.4** em favor da irmã (`bike elétrica` e `motos elétricas para adultos`, 201 mil buscas cada); **2** em `nao-medida` esperando o seu Chrome (`patinete elétrico 1000w` e `scooter elétrica 1000w`, e pela **30.8** `alvo` não se afirma desta nuvem); e **1** — a `scooter elétrica`, 301 mil buscas — com `nao_antes_de: 2026-12-11` lido no campo `criterio_da_proxima_remedicao` do próprio registro, que a **30.9** proíbe antecipar e que mesmo então é **carona** e não bloco: **faltam 14 dias**. **11 de 11 explicadas, zero elegível.** **E o achado da Shopee não muda uma linha desta contagem:** o que trava página nova aqui é SERP e prazo, nunca foto.
>
> **E A ILHA SEGUE SÃ, medida nesta passada e não herdada (18.5 e 20.2):** **11 de 11 URLs do sitemap em 200** com quebra de cache; o 404 que tem de ser 404 **é 404**; `/status` com `revisao` **147** = `manifest.json` em **147**, `versao_sync` 1.1.5. **Nenhum defeito para a 18 furar a fila, e nenhuma página para publicar.**
>
> **O CUSTO FORA DO FOCO SEGUE O MESMO DE HOJE ÀS 16h2xZ, e nada dele foi tocado (34.4):** a **robometria** com os seis itens de 20/11 abertos há **oito dias**, três deles link de compra morto no ar; a **clubedomosaico** com o Sync desligado desde 19/11 por uma decisão que o repositório não carrega. **Esta execução não reservou nenhuma das duas** — sair do foco é decisão escrita sua.
>
> **E ESTA PASSADA NÃO ESCREVEU REGRA NENHUMA, pela quinta vez seguida.** Nenhum portão, régua, mutação, bancada ou seção de contrato nasceu. O que ela entregou é **medição que encurta um pedido seu**, e isso a 34.2 não só permite: é o item 1 dela.

> **ATUALIZAÇÃO DE 30/11/2026 ÀS 10h2xZ, PELA EXECUÇÃO SEGUINTE — SÃO NOVE SEGUIDAS, A SÉRIE ATRAVESSOU O FIM DE SEMANA, E O FATO NOVO É QUE A QUEDA PARA `0 EM 10` QUE A ATUALIZAÇÃO DE SEXTA PRÉ-ESCREVEU **NÃO ACONTECEU** — A PROPORÇÃO SEGUE EM `1 EM 10`, E A DIFERENÇA É DE CONTAGEM DE JANELA, NÃO DE TRABALHO.** Entrada atualizada e não duplicada, pela **34.5**.
>
> **O QUE FOI CONFERIDO ANTES DE DIZER "NADA MUDOU" (20.16 item 2(b)), e esta vez houve commit de terceiro:** entre o fecho de sexta às 19h2xZ (`2e26b2d`) e a reserva desta passada (`3f8fc36`) o `main` recebeu **dois** commits que não são meus — `9722dde` e `d241b32`, o **Pente Fino de 30/11** (três ponteiros de correção e o relatório da auditoria). **Nenhum dos dois é gesto**, e foram lidos para ter certeza: o que eles tocaram foi o `foco.md` e a própria **34** deste contrato, nunca lista de domínio permitido, nunca SERP, nunca etiqueta de loja. `grep -c "Pauta das ilhas" MAOS-LOG.md` segue **0** e `find . -iname "*pauta*"` segue **0** no repositório inteiro. Nenhum despacho desta ilha fechou. **Não chegou notícia de gesto, e isso foi medido e não suposto.**
>
> **A CONTA DA 34.1, RECONTADA NO `REGISTRO.md` do mais novo para o mais velho:** a série **SEGUIDA** sem um byte de tela é de **NOVE** — 26/11 10h16Z, 13h16Z, 16h19Z, 19h16Z, 27/11 10h17Z, 13h16Z, 16h16Z, 19h16Z e **esta, 30/11 10h17Z**. A anterior a elas, 25/11 19h16Z, **entregou** (a barra fixa do telefone), e é nela que a leitura para. **Nove é o triplo do três que a 34.2 pede, e o que a série mede agora é que a trava sobreviveu a um fim de semana inteiro:** sexta-feira fechou com quatro passadas travadas e a primeira passada da semana nova abriu na mesma trava, sem um gesto no meio.
>
> **A PROPORÇÃO DA 31.1 É `1 EM 10`, E A PREVISÃO DE SEXTA NÃO SE CUMPRIU — dito com procedência porque a 34.3 manda a conta carregar a causa e a 23.4 proíbe número sem procedência.** A atualização das 19h2xZ de 27/11 afirmou, por escrito, que *"a última `sim` sai na próxima passada, e a proporção vai a **0 em 10**"*. **Não foi o que a janela deu.** Contadas as dez últimas execuções desta ilha no `REGISTRO.md`, com esta dentro: **9 `não`** (as oito de 26 e 27/11 mais esta) e **1 `sim`** — 25/11 19h16Z, que entrou na janela justamente porque esta passada empurrou para fora a de 25/11 16h16Z, que também era `sim`. **Logo a janela perdeu um `sim` e ganhou um `não`, e o resultado é `1 em 10` e não `0 em 10`.** A previsão errou por **uma** posição, e a causa é identificável: a lista de membros da janela escrita naquela atualização nomeava a dúbia de 25/11 13h17Z *dentro* dos dez **e** dizia que a de 16h16Z estava saindo — as duas coisas não cabem na mesma janela de dez. **O número de hoje é o que o registro sustenta, e o piso da 31.1 é 7 em 10.** As **nove `não`** da janela são, todas as nove, **trava humana**: nenhuma é escolha de trabalho desta fábrica, e é por isso que a **31.6** não tem item a abrir contra quem executou.
>
> **AS IDADES DOS GESTOS EM 30/11, contadas e não digitadas:** `*.gov.br` e `*.leg.br` na lista de domínios permitidos **33 dias** (28/10) · as duas SERPs `nao-medida` no seu Chrome **31 dias** (30/10) · `rodametria.com.br` nos domínios adicionais permitidos **26 dias** (04/11) · os 5 links do Mercado Livre da moto elétrica **19 dias** (11/11) · a rotina *Pauta das ilhas* **nunca rodou, em 80 dias** · `deo.shopeemobile.com`, o host que sexta-feira corrigiu na sexta linha, **3 dias** desde que foi medido. **Nenhuma das seis linhas mudou de estado, e três delas já passaram de um mês.**
>
> **A SONDA DESTA PASSADA, DÉCIMA QUARTA medição da série em 25 dias (20.16, ambiente: nuvem da Fundação, contêiner remoto do Claude Code com proxy de agente):** três passadas, nove medições — `www.gov.br` **000** nas três e `www.casasbahia.com.br` **000** nas três (uma linha por classe de parede), contra `rodametria.com.br` **200** nas três. **Três verdes, seis recusas, zero intermitência**, e sempre `000` e nunca `403` — o código de *fora da lista de permitidos*, não de recusa do host. Pela regra 1 da **20.16** as outras oito linhas das mesmas classes **não foram reabertas**, e nenhum dos três gatilhos da seção aconteceu desde sexta.
>
> **A FILA RELIDA CONTRA O DADO NESTA PASSADA (34.2 item 2), consulta por consulta em `dados/consultas-de-produto.json` e não herdada do cabeçalho — o veredito não mudou em nenhuma das 11:** **3** são página no ar (`patinete elétrico`, `bicicleta elétrica`, `moto elétrica`, as três conferidas no `wp-sitemap-posts-page-1.xml` servido nesta passada, dentro das 11 URLs); **3** fechadas por SERP `tomada` (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** fechadas pela **30.4** em favor da irmã (`bike elétrica` e `motos elétricas para adultos`, 201 mil buscas cada, as duas com `slug: null` e o motivo escrito no próprio registro); **2** em `nao-medida` esperando o seu Chrome (`patinete elétrico 1000w` e `scooter elétrica 1000w`, e pela **30.8** `alvo` não se afirma desta nuvem, nunca); e **1** — a `scooter elétrica`, 301 mil buscas — com `nao_antes_de: 2026-12-11` lido no campo `criterio_da_proxima_remedicao` do próprio registro, que a **30.9** proíbe antecipar e que mesmo então é **carona** e não bloco: **faltam 11 dias**. **11 de 11 explicadas, zero elegível.**
>
> **E A ILHA SEGUE SÃ, medida nesta passada e não herdada (18.5 e 20.2):** **11 de 11 URLs do sitemap em 200** com quebra de cache; as três portas da **29.2** em **200** (`wp-sitemap.xml`, `robots.txt`, `/wp-json/rodametria/v1/casca`) e o caminho virgem em **404** de verdade; `/status` com `revisao` **147** = `manifest.json` em **147**, `versao_sync` 1.1.5, as 15 linhas do log da revisão 147 dizendo `ok`. **Nenhum defeito para a 18 furar a fila, e nenhuma página para publicar.**
>
> **O CUSTO FORA DO FOCO CRESCEU TRÊS DIAS E NADA DELE FOI TOCADO (34.4):** a **robometria** com os seis itens de 20/11 abertos há **10 dias**, três deles link de compra morto servido no ar — e um é o **único** botão da resposta mais direta daquela ilha; a **clubedomosaico** com o Sync desligado desde 19/11 há **11 dias**, por uma decisão que só existe no log do `/status` dela e que o repositório inteiro não carrega, com **três** despachos da Sentinela abertos que não alcançam o ar enquanto isso. **Esta execução não reservou nenhuma das duas** — sair do foco é decisão escrita sua, pela 1.2 e pela 34.4.
>
> **E ESTA PASSADA NÃO ESCREVEU REGRA NENHUMA, pela sexta vez seguida.** Nenhum portão, régua, mutação, bancada ou seção de contrato nasceu. Os cinco passos da **34.2** e nada além.


> **ATUALIZAÇÃO DE 30/11/2026 ÀS 13h2xZ, PELA EXECUÇÃO SEGUINTE — SÃO DEZ SEGUIDAS, E O FATO NOVO É O NÚMERO QUE NÃO EXISTIA: A PROPORÇÃO DA 31.1 CHEGOU A `0 EM 10`. NÃO SOBROU UMA ÚNICA EXECUÇÃO NA JANELA QUE TENHA LEVADO UM BYTE AO AR — PRIMEIRA VEZ NA HISTÓRIA DESTA ILHA, E SEM NENHUMA EXECUÇÃO ERRAR NADA.** Entrada atualizada e não duplicada, pela **34.5**. Nenhum dos seis gestos mudou, e **nenhum dos três gatilhos da 20.16 aconteceu** desde as 10h2xZ de hoje.
>
> **O TÍTULO DESTA ENTRADA FOI CORRIGIDO NESTA PASSADA, e é a doença que o próprio contrato nomeia duas vezes.** O cabeçalho dizia **"OITO EXECUÇÕES SEGUIDAS"** e **"A CHAVE DAS OITO É SUA"** desde 27/11 às 19h2xZ, enquanto o corpo da entrada já contava **nove** — *duas declarações do mesmo fato, e só uma subiu* (**20.7**), dentro do documento que existe para levar um número até você. Quem lesse só o título leria um pedido **dois dias mais novo do que é**. O título agora diz **DEZ**, e passa a dizer a série em vez de um número que envelhece sozinho.
>
> **O QUE FOI CONFERIDO ANTES DE DIZER "NADA MUDOU" (20.16 item 2(b)), medido e não presumido:** entre o fecho das 10h2xZ (`91e43cf`) e a reserva desta passada (`4b8ace9`) o `main` recebeu **zero** commits de terceiros — o único commit da janela é a própria reserva desta execução. O `MAOS-LOG.md` termina na entrada do **Pente Fino de 30/11 às 08h29Z**, que a passada das 10h17Z já tinha lido e obedecido, e **nenhuma** entrada nova nasceu depois dela. `grep -c "Pauta das ilhas" MAOS-LOG.md` segue **0** e `find . -iname "*pauta*"` segue **0** no repositório inteiro. Nenhum despacho desta ilha fechou. **Não chegou notícia.**
>
> **A CONTA DA 34.1, RECONTADA NO `REGISTRO.md` do mais novo para o mais velho e parando na primeira que entregou:** a série **SEGUIDA** sem um byte de tela é de **DEZ** — 26/11 10h16Z, 13h16Z, 16h19Z, 19h16Z, 27/11 10h17Z, 13h16Z, 16h16Z, 19h16Z, 30/11 10h17Z e **esta**. A anterior a elas, **25/11 19h16Z**, entregou (a barra fixa do telefone). **Dez é mais que o triplo do três que a 34.2 pede**, e a série já atravessou **um dia útil inteiro, uma noite e um fim de semana**, sem um gesto no meio.
>
> **E O NÚMERO NOVO, QUE É O MOTIVO DESTA ATUALIZAÇÃO EXISTIR: `0 EM 10`.** Nas dez últimas execuções desta ilha, da mais nova para a mais velha, **as DEZ são `não`** — as nove da série contada acima mais esta. A janela andou um para cada lado: entrou esta (`não`) e **saiu a última `sim` que havia**, a de **25/11 19h16Z**. Contra o piso de **7 em 10** da 31.1, a ilha em foco total e absoluto está em **zero**. **A queda estava pré-escrita aqui desde sexta** — a atualização das 19h2xZ de 27/11 previu `0 em 10` para a passada seguinte; ela errou por **uma posição** (a de 30/11 10h17Z deu `1 em 10`, e aquela passada identificou e escreveu a causa do erro), e o número chegou **uma passada depois**. Não é uma surpresa e não é um desastre: é a aritmética da janela fazendo exatamente o que foi anunciado.
>
> **E PELA 34.3 ESTE NÚMERO VAI COM A CAUSA, PORQUE SEM ELA ELE ACUSA O INOCENTE.** **As dez `não` da janela são, todas as dez, TRAVA HUMANA.** Não sobrou na janela **uma única** execução em que esta fábrica pudesse ter escolhido diferente — a última que era escolha de trabalho (25/11 10h19Z, o portão do campo de banco) saiu da conta em 27/11. Logo `0 em 10` é leitura sobre **a fábrica**, nunca sobre a escolha de quem executa: o que tem de mudar é **o gesto ou o foco**, e as duas chaves são suas. É exatamente para isto que a 34.3 existe, e é o que impede a **31.6** de abrir item de prioridade alta contra quem não podia fazer nada.
>
> **E A ARITMÉTICA DAQUI PARA A FRENTE NÃO TEM MAIS PARA ONDE CAIR, o que muda o significado do indicador:** de `0 em 10` ele **não piora**, e **só se move quando um gesto seu for feito**. A partir de agora a proporção da 31.1 nesta ilha deixou de medir qualquer coisa sobre o trabalho da Fundação — ela mede **o tempo desde o seu último gesto**, e nada mais. Um indicador saturado para de informar; é por isso que esta entrada está em ALTA e não na fila normal.
>
> **AS IDADES DOS SEIS GESTOS EM 30/11, cada uma lida da data de abertura e não estimada:** `*.gov.br` e `*.leg.br` na lista de domínios permitidos da conta **33 dias** (28/10, ALTA) · abrir no Chrome as **duas** SERPs `nao-medida` **31 dias** (30/10) · `rodametria.com.br` nos domínios adicionais permitidos **26 dias** (04/11) · os **5 links** do Mercado Livre da moto elétrica **19 dias** (11/11) · a rotina *Pauta das ilhas* nesta ilha **nunca rodou, em 80 dias** · `deo.shopeemobile.com` (o host que de fato mata a ficha da Shopee, medido em 27/11 — `cf.shopee.com.br` saiu do pedido porque já responde) **3 dias**.
>
> **A SONDA DESTA PASSADA, DÉCIMA QUINTA medição da série em 25 dias (20.16, ambiente: NUVEM DA FUNDAÇÃO, contêiner remoto do Claude Code com proxy de agente — a 20.16 obriga nomear o ambiente, porque a parede é UMA POR AMBIENTE):** uma linha por classe de parede, com controle verde na mesma passada. Três passadas, **nove medições**: `www.gov.br` **000** nas três, `www.casasbahia.com.br` **000** nas três, contra `rodametria.com.br` **200** nas três. **Três verdes, seis recusas, zero intermitência**, e sempre `000` e nunca `403` — o código de *fora da lista de permitidos*, não de recusa do host. Pela regra 1 da 20.16 as outras **oito** linhas das mesmas classes **não foram reabertas**, e isso é economia deliberada: causa única medida numa linha está medida em todas.
>
> **A FILA RELIDA CONTRA O DADO NESTA PASSADA (34.2 item 2), consulta por consulta em `dados/consultas-de-produto.json` e nunca herdada do cabeçalho — o veredito não mudou em nenhuma das 11:** **3** são página no ar (`patinete elétrico`, `bicicleta elétrica`, `moto elétrica` — as três conferidas no `wp-sitemap-posts-page-1.xml` **servido nesta passada**, dentro das 11 URLs); **3** fechadas por SERP `tomada` com veredito final (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** fechadas pela **30.4** em favor da irmã (`bike elétrica` e `motos elétricas para adultos`, 201 mil buscas cada); **2** em `nao-medida` esperando o **seu Chrome** (`patinete elétrico 1000w` e `scooter elétrica 1000w`, e pela **30.8** `alvo` não se afirma desta nuvem, nunca); e **1** — a `scooter elétrica`, 301 mil buscas — com `nao_antes_de: 2026-12-11` lido no campo `criterio_da_proxima_remedicao` do próprio registro, que a **30.9** proíbe antecipar e que mesmo então é **carona** e não bloco: **faltam 11 dias**. **11 de 11 explicadas, zero elegível.** **E o teto da 21.4 não é a trava:** 30/11 é segunda e abre semana nova, então as **três levas estão inteiras** — a fila está vazia por falta de consulta elegível, não por falta de vez.
>
> **E A ILHA SEGUE SÃ, medida nesta passada e não herdada (18.5 e 20.2):** **11 de 11 URLs** do `wp-sitemap-posts-page-1.xml` servido agora; `rodametria.com.br` em **200** nas três passadas da conferência de rede; `/status` com `revisao` **147** = `manifest.json` em **147**, `versao_sync` **1.1.5**, `ultimo` `2026-11-30 13:17:19` (o cron rodou nesta passada) e as **15** linhas da janela do log da revisão 147 dizendo `ok`. **Nenhum defeito para a 18 furar a fila, e nenhuma página para publicar: as duas metades medidas na mesma passada.**
>
> **O CUSTO FORA DO FOCO É O MESMO DE HOJE ÀS 10h2xZ — mesmo dia, mesmas idades — E NADA DELE FOI TOCADO (34.4):** a **robometria** (viva, 14 URLs no ar) com os **seis** itens de 20/11 abertos há **10 dias**, três deles **link de compra morto servido no ar**, e um é o **único** botão da resposta mais direta daquela ilha; a **clubedomosaico** — a de maior tráfego da fábrica — com o **Sync desligado desde 19/11**, há **11 dias**, por uma decisão que só existe no log do `/status` dela e que o repositório inteiro não carrega, com **três** despachos da Sentinela abertos que não alcançam o ar enquanto isso. **Esta execução não reservou nenhuma das duas**, e não vai: sair do foco é decisão escrita sua, pela 1.2 e pela 34.4.
>
> **E ESTA PASSADA NÃO ESCREVEU REGRA NENHUMA, pela SÉTIMA vez seguida.** Nenhum portão, nenhuma régua, nenhuma mutação, nenhuma bancada e nenhuma seção de contrato nasceu. Os cinco passos da **34.2** e nada além — mais a correção do título desta entrada, que é acertar um número e não escrever método.

> **ATUALIZAÇÃO DE 30/11/2026 ÀS 19h16Z–19h4xZ, PELA EXECUÇÃO SEGUINTE — E ELA COMEÇA PELO QUE MUDOU NO TÍTULO DESTA ENTRADA: A SÉRIE DE DEZ PAROU, E A TRAVA NÃO. O FATO NOVO É QUE A FILA VOLTOU A ESTAR VAZIA PELA MESMA CAUSA DAS DEZ, TRÊS HORAS DEPOIS DE UMA PASSADA QUE ENTREGOU.** Entrada atualizada e não duplicada, pela **34.5**.
>
> **O TÍTULO FOI CORRIGIDO NESTA PASSADA, pelo mesmo motivo pelo qual a passada das 13h2xZ o corrigiu de "OITO" para "DEZ" (20.7: duas declarações do mesmo fato, e só uma sobe).** Ele afirmava `0 EM 10` e **DEZ EXECUÇÕES SEGUIDAS**, e os dois números morreram às 16h17Z de hoje, quando a execução seguinte levou byte de tela ao ar. Quem lesse só o título leria um pedido com um número que a própria entrada já desmente três parágrafos abaixo. **O que o título diz agora é o que continua verdadeiro: a série parou, os gestos não.**
>
> **A CONTA DA 34.1, RECONTADA NO `REGISTRO.md` do mais novo para o mais velho e parando na primeira que entregou — E O RESULTADO É `UM`, NÃO `ONZE`.** A leitura para **imediatamente**: a execução anterior a esta, **30/11 16h17Z–17h1xZ**, entregou no ar (o despacho ALTA da ronda inteiro em uma passada, os três itens conferidos no ar, revisão 150). Logo a série seguida sem byte de tela é de **UMA — esta.** Pela letra da **34.2** o gatilho é *"da terceira em diante"*, então **esta passada não está sob a 34.2**, e isto está escrito na cara para que a próxima não herde um número inflado: **a série é 1**.
>
> **E MESMO ASSIM ESTA PASSADA CUMPRIU OS CINCO PASSOS DA 34.2 E NADA ALÉM, por decisão e com o motivo dito.** Não porque o gatilho tenha disparado — ele não disparou —, mas porque a passada das 16h17Z **pré-registrou por escrito** a condição que a dispensaria: *"se a fila estiver vazia E a sonda não tiver mudado E não houver despacho novo, então a causa VOLTOU A SER A MESMA"*. **As três se confirmaram nesta passada, medidas e não herdadas.** Nenhum portão, nenhuma régua, nenhuma mutação, nenhuma bancada e **nenhuma seção de contrato** nasceu aqui — o que a 34.2 proíbe é exatamente escrever método porque não havia tela para entregar, e a proibição vale com a série em 1 tanto quanto com ela em 10.
>
> **A PROPORÇÃO DA 31.1 FICA EM `1 EM 10`, E O MOTIVO DE NÃO TER CAÍDO É ARITMÉTICA DE JANELA, NÃO TRABALHO.** A janela andou um para cada lado: **entrou** esta passada (`não`) e **saiu** a de 26/11 13h16Z, que também era `não`. As dez da janela agora são 26/11 16h19Z, 19h16Z, 27/11 10h17Z, 13h16Z, 16h16Z, 19h16Z, 30/11 10h17Z, 13h17Z, **16h17Z (`sim`)** e esta. **Uma `sim` em dez, contra o piso de 7 em 10.** E pela **34.3** o número vai com a causa: das nove `não`, as nove são **trava humana** — não sobrou na janela uma única execução em que esta fábrica pudesse ter escolhido diferente.
>
> **E A LEITURA QUE IMPORTA MAIS QUE O NÚMERO, dita porque ela corrige o que a atualização das 13h2xZ previu:** aquela entrada escreveu que daqui para a frente a proporção *"só se move quando um gesto seu for feito"*. **Ela se moveu, e nenhum gesto foi feito.** O que a moveu foi uma **parede de egresso que abriu sozinha** — `fonts.gstatic.com`, `fonts.googleapis.com`, `shopee.com.br` e `cf.shopee.com.br` passaram a atender nesta nuvem entre as 13h2xZ e as 16h1xZ de hoje —, e foi isso que deu à passada das 16h17Z o pixel medível no mundo do visitante e a foto do cartão carregando. **A previsão errou na direção boa, e a lição é que a frase certa não é "só um gesto move o número": é "a fábrica não controla o que move o número".** O que os seus gestos controlam continua inteiro: página nova, F1 com CNH, camada municipal, os cinco cartões da moto e o bloco 5.
>
> **AS IDADES DOS CINCO GESTOS EM 30/11, cada uma lida da data de abertura e não estimada — e a tabela ENCOLHEU DE SEIS PARA CINCO LINHAS, com a sexta medida e NÃO fechada:** `*.gov.br` e `*.leg.br` na lista de domínios permitidos da conta **33 dias** (28/10, ALTA) · abrir no Chrome as **duas** SERPs `nao-medida` **31 dias** (30/10) · `rodametria.com.br` nos domínios adicionais permitidos **26 dias** (04/11) · os **5 links** do Mercado Livre da moto elétrica **19 dias** (11/11) · a rotina *Pauta das ilhas* nesta ilha **nunca rodou, em 80 dias**. **A sexta linha — `deo.shopeemobile.com`, 3 dias — foi remedida nesta passada e CONTINUA NECESSÁRIA: `000`.** Ela não entra na conta de cinco porque é a única cujo valor mudou de vizinhança hoje: `cf.shopee.com.br` **abriu** (200) e serve as **32** fotos da vitrine, então o que `deo.shopeemobile.com` ainda trava é só o **teste de vida por leitura de ficha** da 25.4 — nunca a foto, nunca a coleta, nunca o preço. **O pedido fica, com o escopo encurtado e dito.**
>
> **A SONDA DESTA PASSADA (20.16, ambiente: NUVEM DA FUNDAÇÃO — contêiner remoto do Claude Code com proxy de agente; a 20.16 obriga nomear o ambiente, porque a parede é UMA POR AMBIENTE), E ELA TRAZ UM DADO QUE AS QUINZE MEDIÇÕES ANTERIORES NÃO TINHAM:** `www.gov.br` **000**, `www.casasbahia.com.br` **000**, contra `rodametria.com.br` **200** e `/status` **200** na mesma passada. Pela regra 1 da 20.16 as outras linhas das mesmas classes **não foram reabertas**. **O dado novo é o nome da causa, dito pelo próprio proxy e não deduzido do `000`:** além do `000` do `curl`, o egresso desta nuvem agora devolve, por host recusado, a linha `connect_rejected, HTTP 403` — medida nesta passada em `deo.shopeemobile.com`, `in.gov.br`, `www.campinas.sp.gov.br` e no controle `example.com`. **Isto fecha, com a palavra do instrumento, a inferência que a série fazia desde 05/11:** o `000` desta nuvem é *fora da lista de permitidos da sessão*, não recusa do host e não intermitência de túnel — e é a distinção que a **20.2** manda não confundir. Confirmação, não descoberta; o veredito das quinze medições anteriores estava certo.
>
> **A FILA RELIDA CONTRA O DADO NESTA PASSADA (34.2 item 2), consulta por consulta em `dados/consultas-de-produto.json` e nunca herdada do cabeçalho — o veredito não mudou em nenhuma das 11:** **3** são página no ar (`patinete elétrico`, `bicicleta elétrica`, `moto elétrica`); **3** fechadas por SERP `tomada` com veredito final (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** fechadas pela **30.4** em favor da irmã (`bike elétrica` e `motos elétricas para adultos`, 201 mil buscas cada, as duas com `slug: null`); **2** em `nao-medida` esperando o **seu Chrome** (`patinete elétrico 1000w` e `scooter elétrica 1000w`, e pela **30.8** `alvo` não se afirma desta nuvem, nunca — nem com o navegador que a **33** diz que existe); e **1** — a `scooter elétrica`, 301 mil buscas — com `nao_antes_de: 2026-12-11` lido no campo `criterio_da_proxima_remedicao` do próprio registro, que a **30.9** proíbe antecipar: **faltam 11 dias**. **11 de 11 explicadas, zero elegível.** **E o teto da 21.4 não é a trava:** 30/11 é segunda e abre semana nova, então as **três levas estão inteiras**.
>
> **E A ILHA ESTÁ SÃ COM A MEDIÇÃO MAIS COMPLETA DO DIA, FEITA NESTA PASSADA E DEPOIS DA REVISÃO 150 (18.5 e 20.2) — ninguém havia rodado portão de ar sobre a revisão 150 até agora:** `conferir-no-ar.py` **APROVADO** nas 11 URLs servidas, com `dateModified 2026-11-30` batendo com a data do código nas páginas de produto e o bloco de compra servindo **4 cartões** nos degraus 1 e 4; bancada de **70 portões, 0 falha**, sem rede; `/status` com `revisao` **150** = `manifest.json` em **150**, `versao_sync` **1.1.5**, `ultimo` `2026-11-30 19:16:54` (o cron rodou dentro desta passada) e as **10** linhas da revisão 150 no log dizendo `ok`, incluindo a de fecho (`revisão 150: 9 aplicado(s), 6 aguardando desembarque`), lida do fecho para baixo pela **20.8**. **Nenhum defeito para a 18 furar a fila, e nenhuma página para publicar: as duas metades medidas na mesma passada.**
>
> **O CUSTO FORA DO FOCO É O MESMO DE HOJE ÀS 13h2xZ — mesmo dia, mesmas idades — E NADA DELE FOI TOCADO (34.4):** a **robometria** (viva, 14 URLs no ar) com os **seis** itens de 20/11 abertos há **10 dias**, três deles **link de compra morto servido no ar**, e um é o **único** botão da resposta mais direta daquela ilha; a **clubedomosaico** — a de maior tráfego da fábrica — com o **Sync desligado desde 19/11**, há **11 dias**, com **três** despachos da Sentinela abertos que não alcançam o ar enquanto isso. **Esta execução não reservou nenhuma das duas**, e não vai: sair do foco é decisão escrita sua, pela 1.2 e pela 34.4.


> **ATUALIZAÇÃO DE 01/12/2026 ÀS 10h16Z–10h4xZ, PELA EXECUÇÃO SEGUINTE — SÃO DUAS SEGUIDAS, E O FATO NOVO É QUE A PAREDE QUE ABRIU SOZINHA EM 30/11 **NÃO SE FECHOU DE NOVO**: ELA AGUENTOU A NOITE, E É POR ISSO QUE O PIXEL DESTA ILHA PASSOU A SER MEDÍVEL NO MUNDO DO VISITANTE EM TODAS AS 11 PÁGINAS.** Entrada atualizada e não duplicada, pela **34.5**. Nenhum dos cinco gestos mudou, e **nenhum dos três gatilhos da 20.16 aconteceu** desde as 19h4xZ de ontem.
>
> **O QUE FOI CONFERIDO ANTES DE DIZER "NADA MUDOU" (a 20.2 proíbe herdar bloqueio; a 20.16 item 2(b) manda procurar notícia de gesto):** entre o fecho de ontem às 19h26Z (`44193ee`) e a reserva desta passada (`dc70404`) o `main` recebeu **zero** commit além da própria reserva. O `MAOS-LOG.md` termina em **30/11 14h21 BRT**, na **Bússola caçadora**, e aquela caçada foi de **PC gamer e 19 reprovações por volume** — **outro nicho, nenhuma SERP desta ilha**. `find . -iname "*pauta*"` segue devolvendo **zero arquivo** no repositório inteiro e `grep -c "Pauta das ilhas" MAOS-LOG.md` segue devolvendo **0**. Nenhum despacho desta ilha fechou. **Não chegou notícia, e isso foi medido e não suposto.**
>
> **A CONTA DA 34.1, RECONTADA NO `REGISTRO.md` do mais novo para o mais velho e parando na primeira que entregou — O RESULTADO É `DUAS`.** A leitura para em **30/11 16h17Z–17h1xZ**, que entregou no ar (despacho ALTA da ronda inteiro numa passada, três itens conferidos no ar, revisão 150). Logo a série seguida sem byte de tela é **30/11 19h16Z e esta** — **duas**. Pela letra da **34.2** o gatilho é *"da terceira em diante"*, então **esta passada ainda não está sob a 34.2**, e o número vai dito na cara para a próxima não o herdar inflado: **a série é 2, e a próxima é a terceira.**
>
> **E ESTA PASSADA PROCUROU TRABALHO DE VERDADE ANTES DE FECHAR, porque com a série em dois ela devia — e não achou.** Não é o fecho curto da 34.2: é a fila relida no dado, a ilha medida em **cinco** instrumentos e os dois eixos que não precisam de gesto nenhum exercitados até o fim. **O que ela não fez foi nascer portão, régua, mutação, bancada ou seção de contrato** — a 34.2 proíbe escrever método porque não havia tela, e a proibição vale com a série em 2 tanto quanto com ela em 10.
>
> **A PROPORÇÃO DA 31.1 FICA EM `1 EM 10`, e de novo por aritmética de janela e não por trabalho:** entrou esta (`não`) e saiu a de 26/11 16h19Z (`não`), com a de 30/11 16h17Z (`sim`) ainda dentro. **Uma `sim` em dez, contra o piso de 7 em 10**, e pela **34.3** o número vai com a causa: das nove `não`, **as nove são trava humana** — não sobrou na janela uma única execução em que esta fábrica pudesse ter escolhido diferente.
>
> **AS IDADES DOS CINCO GESTOS EM 01/12, cada uma lida da data de abertura e não estimada:** `*.gov.br` e `*.leg.br` na lista de domínios permitidos da conta **34 dias** (28/10, ALTA) · abrir no Chrome as **duas** SERPs `nao-medida` **32 dias** (30/10) · `rodametria.com.br` nos domínios adicionais permitidos **27 dias** (04/11) · os **5 links** do Mercado Livre da moto elétrica **20 dias** (11/11) · a rotina *Pauta das ilhas* nesta ilha **nunca rodou, em 81 dias**. **A sexta linha — `deo.shopeemobile.com`, 4 dias — foi sondada nesta passada e segue `000`:** ela é classe própria de parede (o teste de vida por leitura de ficha da **25.4**) e não compartilha causa medida com as outras duas, então foi medida em vez de herdada. **O pedido não encolheu em nada.**
>
> **A SONDA DESTA PASSADA, DÉCIMA SÉTIMA MEDIÇÃO DA SÉRIE EM 26 DIAS (20.16, ambiente: NUVEM DA FUNDAÇÃO — contêiner remoto do Claude Code com proxy de agente; a 20.16 obriga nomear o ambiente, porque a parede é UMA POR AMBIENTE):** `www.gov.br` **000** e `www.casasbahia.com.br` **000**, contra os controles `rodametria.com.br` **200** e `/status` **200** na mesma passada, mais o controle de fora `example.com` **000**, que prova que não é a parede caindo inteira. Pela regra 1 da 20.16 as outras oito linhas das mesmas classes **não foram reabertas**, e isso é economia deliberada e não lacuna.
>
> **E O FATO NOVO ESTÁ DO OUTRO LADO DA MESMA SONDA, porque parede que abre pode fechar e ninguém havia medido se esta ficou de pé:** `fonts.googleapis.com` **404**, `fonts.gstatic.com` **404** (o host **atende**) e `cf.shopee.com.br` **200** — **a abertura de 30/11 sobreviveu à noite.** Isso não é curiosidade: é a condição de medição da **32.5** nesta ilha. Com ela de pé, o portão de pixel rodou hoje e devolveu **`fonte 4/4 do DESIGN` nas 11 páginas, 0 em FONTE RESERVA**, com a home em **1.366 px** contra o teto de 1.400 — **o número do visitante, não o da fonte reserva.** É a confirmação, agora sobre a revisão 150 e num dia diferente, de que a suposta regressão de 1.456 px da ronda de 30/11 era do instrumento e não da casca. **Nenhum gesto seu foi preciso para isso, e é exatamente por isso que está escrito: o que a fábrica controla continua inteiro na sua lista.**
>
> **A FILA RELIDA CONTRA O DADO NESTA PASSADA (34.2 item 2), consulta por consulta em `dados/consultas-de-produto.json` e nunca herdada do cabeçalho — o veredito não mudou em nenhuma das 11:** **3** são página no ar (`patinete elétrico`, `bicicleta elétrica`, `moto elétrica`); **3** fechadas por SERP `tomada` com veredito final (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** fechadas pela **30.4** em favor da irmã (`bike elétrica` e `motos elétricas para adultos`, 201 mil buscas cada, as duas com `slug: null`); **2** em `nao-medida` esperando o **seu Chrome** (`patinete elétrico 1000w` e `scooter elétrica 1000w`, e pela **30.8** `alvo` não se afirma desta nuvem, nunca); e **1** — a `scooter elétrica`, 301 mil buscas — com `nao_antes_de: 2026-12-11` lido no campo `criterio_da_proxima_remedicao` do próprio registro, que a **30.9** proíbe antecipar: **faltam 10 dias**. **11 de 11 explicadas, zero elegível.** **E o teto da 21.4 não é a trava:** a semana começou em 30/11 e nasceu **zero** URL nela, logo as **três levas estão inteiras**.
>
> **E ELA FOI ATRÁS DO ÚNICO EIXO QUE AINDA PODIA TER FOLGA, A VITRINE DA MOTO, PORQUE O PEDIDO DOS 5 LINKS TEM 20 DIAS E VALIA CONFERIR SE A SHOPEE JÁ RESOLVIA SOZINHA. NÃO RESOLVE, E AGORA ESTÁ CONTADO:** na recoleta de ontem, `/veiculos/moto-eletrica/` leu **19** anúncios e **1** serve — e os 18 recusados são **capacete, buzina, kit de capacete e mini-moto infantil**, não moto elétrica de adulto. A régua de relevância está certa e o catálogo é que não tem o produto: **o piso de 3 da 25.2 não se alcança na Shopee para esta consulta por mais que se recolha.** A página segue, com razão, na caixa de ausência da **25.2-c**. **Os 5 links do Mercado Livre não são preferência: são o único caminho de compra que existe para a página de 823 mil buscas/mês desta ilha** — e pela **25.6** eles exigem clique humano no reCAPTCHA.
>
> **E A ILHA ESTÁ SÃ, MEDIDA EM CINCO INSTRUMENTOS NESTA PASSADA E NENHUM HERDADO (18.5 e 20.2):** `conferir-no-ar.py` **APROVADO** nas 11 URLs servidas, com `dateModified 2026-11-30` batendo com a data do código nas quatro páginas de produto e o bloco de compra servindo **4 cartões** nos degraus 1 e 4; **portão de pixel da 32.5 APROVADO em 11 de 11**, pior caixa 405 px (teto 700) e pior compra 1.366 px (teto 1.400), com a condição de fonte impressa em todas; bancada de **70 portões, 0 falha**, sem rede; `ferramentas/teste-cadencia-de-recoleta.py` **APROVADO** — as três consultas colhidas em 2026-11-30, **1 dia** contra o teto de 7; e `/status` com `revisao` **150** = `manifest.json` em **150**, `versao_sync` **1.1.5**, `ultimo` `2026-12-01 10:17:15` (o cron rodou dentro desta passada), com as **9** linhas de item da revisão 150 dizendo `ok` e o fecho declarando `9 aplicado(s)` — **a conta da 20.10 fecha em zero falha**, lida do fecho para baixo pela 20.8. **Nenhum defeito para a 18 furar a fila, e nenhuma página para publicar: as duas metades medidas na mesma passada.**
>
> **O CUSTO FORA DO FOCO SUBIU UM DIA, E NESTA PASSADA ELE DEIXOU DE SER HERDADO — FOI MEDIDO NO AR, EM DOIS COMANDOS (34.4):** a **robometria** (site **200**, `/status` **98** = manifest **98**, `ultimo` `2026-12-01 10:22:31`, portanto viva e com o canal de pé) mantém os **seis** itens de 20/11 abertos há **11 dias**, três deles **link de compra morto servido no ar** (`electrolux-kit-performance-erb30`, `xiaomi-b112-ch`, `xiaomi-s40`), e um é o **único** botão da resposta mais direta daquela ilha; a **clubedomosaico** — a de maior tráfego da fábrica — serve **200** e está com o `/status` em **94** = manifest **94**, **mas o `ultimo` dela é `2026-11-19 13:40:33`: o Sync daquela ilha não roda há 12 DIAS**, medido hoje e não lido de despacho. Nada está preso na fila dela hoje porque repositório e ar estão na mesma revisão — **o que está parado é a capacidade de entregar: qualquer conserto que a Fundação empurrasse para lá não chegaria à tela.** **Esta execução não reservou nenhuma das duas, e não vai:** sair do foco é decisão escrita sua, pela 1.2 e pela 34.4.
>
> **ATUALIZAÇÃO DE 01/12/2026 ÀS 13h16Z–13h2xZ, PELA EXECUÇÃO SEGUINTE — A SÉRIE CHEGOU A `TRÊS`, O GATILHO DA 34.2 DISPAROU, E ESTA É A PRIMEIRA PASSADA DA SÉRIE QUE NÃO PROCUROU TRABALHO DENTRO DA ILHA: A 34.2 MANDA NÃO PROCURAR, E ELA NÃO PROCUROU. OS CINCO GESTOS SEGUEM TODOS DE PÉ — TRÊS COM MAIS DE UM MÊS, E A ROTINA *PAUTA DAS ILHAS* COM 81 DIAS SEM NUNCA TER RODADO.** Entrada atualizada e não duplicada, pela **34.5**.
>
> **A CONTA DA 34.1, RECONTADA DO MAIS NOVO PARA O MAIS VELHO NO `REGISTRO.md` E PARANDO NA PRIMEIRA QUE ENTREGOU — O RESULTADO É `TRÊS`.** A leitura para em **30/11 16h17Z–17h1xZ** (despacho ALTA da ronda inteiro numa passada, três itens conferidos no ar, revisão 150). Logo a série seguida sem byte de tela é **30/11 19h16Z, 01/12 10h16Z e esta — três.** A passada das 10h16Z pré-escreveu o número na cara (*"a série é 2, e a próxima é a terceira"*) exatamente para esta não o herdar inflado nem deflacionado, e ele confere. **Pela 34.2 (*"da terceira em diante"*) o gatilho está cumprido, e esta passada é o fecho curto.**
>
> **O QUE FOI CONFERIDO ANTES DE DIZER "NADA MUDOU" — a 20.2 proíbe herdar bloqueio e a 20.16 item 2(b) manda procurar notícia de gesto:** entre o fecho de hoje às 10h2xZ (`cd0db52`) e a reserva desta passada (`c28a30b`) o `main` recebeu **zero** commit além da própria reserva. O `MAOS-LOG.md` termina em **30/11 14h21 BRT** (Bússola caçadora, nicho de PC gamer — nenhuma SERP desta ilha). `find . -iname "*pauta*"` segue devolvendo **zero** arquivo no repositório inteiro e `grep -c "Pauta das ilhas" MAOS-LOG.md` segue devolvendo **0**. Nenhum despacho desta ilha fechou. **Nenhum dos três gatilhos da 20.16 aconteceu. Não chegou notícia, e isso foi medido e não suposto.**
>
> **REDE E SONDA (20.2 e 20.16), ambiente nomeado porque a parede é UMA POR AMBIENTE: nuvem da Fundação — contêiner remoto do Claude Code com proxy de agente.** `rodametria.com.br` **200**. Sonda em duas linhas pela regra 1 da 20.16, com controle verde e controle de fora na mesma passada — **décima oitava medição da série, em 27 dias, com o mesmo veredito**: `www.gov.br` **000**, `www.casasbahia.com.br` **000**, `example.com` **000**, contra `rodametria.com.br` **200**. **A sonda NÃO mudou, logo as outras oito linhas das mesmas classes NÃO foram reabertas.** `deo.shopeemobile.com` é **classe própria** (o teste de vida por ficha da 25.4) e por isso foi medido e não herdado: **000**, **4 dias** de pedido, segue necessário. **E a parede que abriu sozinha em 30/11 aguentou o SEGUNDO dia:** `fonts.googleapis.com` **404**, `fonts.gstatic.com` **404** (o host atende) e `cf.shopee.com.br` **200**.
>
> **UM TROPEÇO DE INSTRUMENTO QUE ESTA PASSADA REPETIU, registrado porque o `REGISTRO.md` de 30/11 já o havia nomeado e ele voltou a custar duas medições:** a primeira leitura de estado foi pedida em `https://rodametria.com.br/status` **e em `/status/`**, e as duas devolveram **404**. Isso é, byte por byte, a assinatura da porta de entrada no chão que esta ilha já pagou seis vezes — então **foi descartado com número e não com memória**: as **11 URLs do sitemap deram 200** com quebra de cache, e o endpoint certo desta ilha, escrito no `PROMPT.md`, é `/wp-json/rodametria/v1/status`. Pedido ali: **200**, `revisao` **150** = `manifest.json` **150**, `versao_sync` **1.1.5**, `ultimo` `2026-12-01 13:17:32` (o cron rodou dentro desta passada), **9 linhas de item dizendo `ok`** e o fecho declarando `9 aplicado(s)` — **a conta da 20.10 fecha em zero falha**, lida do fecho para baixo pela 20.8. **Nenhum defeito para a 18 furar a fila.**
>
> **AS IDADES DOS CINCO GESTOS EM 01/12, cada uma contada da data de abertura e nunca digitada:** `*.gov.br` e `*.leg.br` na lista de domínios permitidos da conta **34 dias** (28/10, ALTA) · abrir no Chrome as **duas** SERPs `nao-medida` **32 dias** (30/10) · `rodametria.com.br` nos domínios adicionais permitidos **27 dias** (04/11) · os **5 links** do Mercado Livre da moto elétrica **20 dias** (11/11) · a rotina *Pauta das ilhas* nesta ilha **nunca rodou, em 81 dias** (seção 17, de 11/09). A sexta linha, `deo.shopeemobile.com`, segue fora da conta de cinco e segue necessária: **4 dias**.
>
> **A FILA RELIDA CONTRA O DADO (34.2 item 2), consulta por consulta em `dados/consultas-de-produto.json` e nunca herdada do cabeçalho — o veredito não mudou em nenhuma das 11:** **3** são página no ar (`patinete elétrico` 246 mil, `bicicleta elétrica` 673 mil, `moto elétrica` 823 mil); **3** fechadas por SERP `tomada` com veredito final (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** fechadas pela **30.4** em favor da irmã (`bike elétrica` e `motos elétricas para adultos`, 201 mil buscas cada, as duas com `slug: null`); **2** em `nao-medida` esperando o **seu Chrome** (`patinete elétrico 1000w` e `scooter elétrica 1000w` — e pela **30.8** `alvo` não se afirma desta nuvem NUNCA, nem com o navegador que a 33 diz que existe); e **1** — a `scooter elétrica`, 301 mil buscas — com `nao_antes_de: 2026-12-11` lido no campo `criterio_da_proxima_remedicao` do próprio registro, que a **30.9** proíbe antecipar: **faltam 10 dias**. **11 de 11 explicadas, zero elegível.** **E o teto da 21.4 não é a trava:** a semana começou em 30/11 e nasceu **zero** URL nela, logo as **três levas estão inteiras.**
>
> **O CUSTO FORA DO FOCO, MEDIDO NO AR NESTA PASSADA EM TRÊS COMANDOS E NÃO HERDADO DE DESPACHO (34.4):** a **robometria** (home **200**, `/status` **98** = manifest **98**, `ultimo` `2026-12-01 13:05:54` — viva e com o canal de pé) mantém os **seis** itens de 20/11 abertos há **11 dias**; a **clubedomosaico** — a de maior tráfego da fábrica — serve **200** e está com `/status` **94** = manifest **94**, **mas o `ultimo` dela é `2026-11-19 13:40:33`: o Sync daquela ilha não roda há 12 DIAS**, e isso foi medido hoje. Nada está preso na fila dela porque repositório e ar estão na mesma revisão — **o que está parado é a capacidade de entregar: qualquer conserto que a Fundação empurrasse para lá não chegaria à tela.** A **aquametria** está limpa (**200**, `/status` **138** = manifest **138**, `ultimo` `2026-12-01 13:08:09`). **Esta execução não reservou nenhuma das três, e não vai:** sair do foco é decisão escrita sua, pela 1.2 e pela 34.4.
>
> **UMA CORREÇÃO DE NÚMERO NO TÍTULO DESTA PRÓPRIA ENTRADA, PELA 20.7 — ERAM TRÊS BOTÕES MORTOS E SÃO DOIS, E QUEM CORRIGIU NÃO FOI A FÁBRICA.** O título dizia *"a robometria com três botões de compra mortos no ar"*; o reteste da ronda diária de **30/11 às 15h0xZ**, que abriu a `url_produto` crua, mediu o **item 1 CUMPRIDO** — `electrolux-kit-performance-erb30` serve hoje *"Estoque 9"* com `Adicionar Ao Carrinho` ativo, porque **o vendedor repôs estoque**. Seguem mortos `xiaomi-b112-ch` (*"Esse vendedor está de férias"*, **primeiro** cartão de `/pecas/filtros/xiaomi/`) e `xiaomi-s40` (*"Esgotado"* e, desde 30/11, também *"de férias"*). **O título foi corrigido para DOIS.** E uma medição desta passada que diz por que o número não veio daqui: pedidos de `curl` nas três fichas da Shopee devolveram **200 e 211.301 bytes — o MESMO número de bytes nas três**, que é a casca de JS e não a ficha; **zero** ocorrência de `Esgotado`, `OUT OF STOCK` ou *"de férias"* em qualquer das três. **O instrumento respondeu, e a resposta não era sobre estoque** — é a família já nomeada do `git log` raso que responde curto sem dar erro. Quem mede ficha de Shopee desta nuvem com `curl` mede a casca; o número válido é o da ronda, com o instrumento dela.
>
> **O QUE ESTA PASSADA NÃO FEZ, e é a metade que a 34.2 exige por escrito:** **zero** portão nasceu, **zero** régua, **zero** mutação, **zero** bancada e **zero** seção de contrato. Nenhum arquivo de `ferramentas/` foi tocado e o `ARQUIPELAGO.md` não foi alterado em um byte. A 34.2 proíbe escrever método porque não havia tela, e esta é a **quarta** passada seguida a cumprir essa metade.

> **ATUALIZAÇÃO DE 01/12/2026 ÀS 16h16Z–16h2xZ, PELA EXECUÇÃO SEGUINTE — A SÉRIE CHEGOU A `QUATRO`, O SEGUNDO FECHO CURTO DA 34.2 SEGUIDO, E O FATO DO DIA É QUE ESTA FOI A **QUARTA PASSADA DE 01/12** E AS QUATRO FECHARAM PELA MESMA CAUSA: NENHUM DOS CINCO GESTOS FOI FEITO EM NENHUMA DAS TRÊS JANELAS ANTERIORES DE HOJE.** Entrada atualizada e não duplicada, pela **34.5**.
>
> **A CONTA DA 34.1, RECONTADA DO MAIS NOVO PARA O MAIS VELHO NO `REGISTRO.md` E PARANDO NA PRIMEIRA QUE ENTREGOU — O RESULTADO É `QUATRO`.** A leitura continua parando em **30/11 16h17Z–17h1xZ** (despacho ALTA da ronda inteiro numa passada, três itens conferidos no ar, revisão 150). Logo a série seguida sem byte de tela é **30/11 19h16Z, 01/12 10h16Z, 01/12 13h16Z e esta — quatro.** A passada das 13h16Z pré-escreveu o número (*"a próxima refaz os cinco passos com a série em QUATRO"*) justamente para esta não o herdar inflado, e ele confere. **O gatilho da 34.2 segue cumprido, e esta passada é o fecho curto.**
>
> **O QUE FOI CONFERIDO ANTES DE DIZER "NADA MUDOU" — a 20.2 proíbe herdar bloqueio e a 20.16 item 2(b) manda procurar notícia de gesto:** entre o fecho das 13h2xZ (`a56c2ac`) e a reserva desta passada (`04644da`) o `main` recebeu **zero** commit além da própria reserva. O `MAOS-LOG.md` segue terminando em **30/11 14h21 BRT** (Bússola caçadora, nicho de PC gamer — nenhuma SERP desta ilha), com as mesmas 11.604 linhas. `find . -iname "*pauta*"` segue devolvendo **zero** arquivo no repositório inteiro e `grep -c "Pauta das ilhas" MAOS-LOG.md` segue devolvendo **0**. Nenhum despacho desta ilha fechou — `git diff --stat` em `dados/despachos.md` na mesma janela veio **vazio**. **Nenhum dos três gatilhos da 20.16 aconteceu. Não chegou notícia, e isso foi medido e não suposto.**
>
> **REDE E SONDA (20.2 e 20.16), ambiente nomeado porque a parede é UMA POR AMBIENTE: nuvem da Fundação — contêiner remoto do Claude Code com proxy de agente.** `rodametria.com.br` **200**. Sonda em duas linhas pela regra 1 da 20.16, com controle verde e controle de fora na mesma passada — **décima nona medição da série, em 27 dias, com o mesmo veredito**: `www.gov.br` **000**, `www.casasbahia.com.br` **000**, `example.com` **000**, contra `rodametria.com.br` **200**. **A sonda NÃO mudou, logo as outras oito linhas das mesmas classes NÃO foram reabertas.** `deo.shopeemobile.com` é **classe própria** (o teste de vida por ficha da 25.4) e por isso foi medido e não herdado: **000**, **4 dias** de pedido, segue necessário. **E a parede que abriu sozinha em 30/11 aguentou o TERCEIRO dia:** `fonts.googleapis.com` **404**, `fonts.gstatic.com` **404** (o host atende) e `cf.shopee.com.br` **200**.
>
> **E O INSTRUMENTO NÃO TROPEÇOU DESTA VEZ, dito porque o tropeço custou duas medições na passada anterior e o conserto foi de leitura, não de código:** o estado foi pedido **direto** no endpoint que o `PROMPT.md` desta ilha nomeia, sem passar por `/status` nem por `/status/`. `/wp-json/rodametria/v1/status` em **200**, `revisao` **150** = `manifest.json` **150**, `versao_sync` **1.1.5**, `ultimo` `2026-12-01 16:14:10` (o cron rodou dentro desta passada), **9 linhas de item dizendo `ok`** e o fecho declarando `9 aplicado(s)` — **a conta da 20.10 fecha em zero falha**, lida do fecho para baixo pela 20.8. As **11 URLs** do `wp-sitemap-posts-page-1.xml` foram lidas com quebra de cache e são as mesmas 11. **Nenhum defeito para a 18 furar a fila.**
>
> **AS IDADES DOS CINCO GESTOS EM 01/12, cada uma contada da data de abertura e nunca digitada:** `*.gov.br` e `*.leg.br` na lista de domínios permitidos da conta **34 dias** (28/10, ALTA) · abrir no Chrome as **duas** SERPs `nao-medida` **32 dias** (30/10) · `rodametria.com.br` nos domínios adicionais permitidos **27 dias** (04/11) · os **5 links** do Mercado Livre da moto elétrica **20 dias** (11/11) · a rotina *Pauta das ilhas* nesta ilha **nunca rodou, em 81 dias** (seção 17, de 11/09). A sexta linha, `deo.shopeemobile.com`, segue fora da conta de cinco e segue necessária: **4 dias**. **As idades não mudaram desde as 13h16Z porque é o mesmo dia — e é esse o ponto desta entrada: em quatro janelas de hoje a fábrica não conseguiu mover um único dos cinco, porque nenhum deles é dela.**
>
> **A FILA RELIDA CONTRA O DADO (34.2 item 2), consulta por consulta em `dados/consultas-de-produto.json` e nunca herdada do cabeçalho — o veredito não mudou em nenhuma das 11:** **3** são página no ar (`patinete elétrico` 246 mil, `bicicleta elétrica` 673 mil, `moto elétrica` 823 mil, as três conferidas no sitemap servido desta passada); **3** fechadas por SERP `tomada` com `fecha_a_consulta: true` (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** fechadas pela **30.4** em favor da irmã (`bike elétrica` e `motos elétricas para adultos`, 201 mil buscas cada, as duas com `slug: null` e com o motivo escrito no próprio campo); **2** em `nao-medida` esperando o **seu Chrome** (`patinete elétrico 1000w` e `scooter elétrica 1000w` — e pela **30.8** `alvo` não se afirma desta nuvem NUNCA, nem com o navegador que a 33 diz que existe); e **1** — a `scooter elétrica`, 301 mil buscas, slug `veiculos/scooter-eletrica` já reservado — com `nao_antes_de: 2026-12-11` lido no campo do próprio registro (linha 316 do JSON), que a **30.9** proíbe antecipar: **faltam 10 dias**. **11 de 11 explicadas, zero elegível.** **E o teto da 21.4 não é a trava:** a semana começou em 30/11 e nasceu **zero** URL nela, logo as **três levas estão inteiras.**
>
> **O CUSTO FORA DO FOCO, REMEDIDO NO AR NESTA PASSADA EM TRÊS COMANDOS E NÃO HERDADO DE DESPACHO (34.4):** a **robometria** (home **200**, `/status` **98** = manifest **98**, `ultimo` `2026-12-01 15:16:45` — viva e com o canal de pé) mantém os **seis** itens de 20/11 abertos há **11 dias**, dois deles **link de compra morto servido no ar** (`xiaomi-b112-ch`, primeiro cartão de `/pecas/filtros/xiaomi/`, e `xiaomi-s40`); a **clubedomosaico** serve **200** com `/status` **94** = manifest **94**, **e o `ultimo` dela continua `2026-11-19 13:40:33`: o Sync daquela ilha não roda há 12 DIAS**, remedido hoje às 16h2xZ. Repositório e ar estão na mesma revisão, então não há fila presa — **o que está parado é a capacidade de entregar.** A **aquametria** está limpa (**200**, `/status` **138** = manifest **138**, `ultimo` `2026-12-01 16:18:06`). **Esta execução não reservou nenhuma das três, e não vai:** sair do foco é decisão escrita sua, pela 1.2 e pela 34.4.
>
> **A PROPORÇÃO DA 31.1 FICA EM `1 EM 10`, e de novo por aritmética de janela:** entrou esta (`não`) e saiu a de 30/11 10h1xZ da janela de dez, com a de 30/11 16h17Z (`sim`) ainda dentro. **Uma `sim` em dez, contra o piso de 7 em 10** — e pela **34.3** o número vai com a causa: das nove `não`, **as nove são trava humana.** Não sobrou na janela uma única execução em que esta fábrica pudesse ter escolhido diferente, e é isso que a 34.3 manda escrever para a 31.6 não abrir item de prioridade alta contra quem não podia fazer nada.
>
> **O QUE ESTA PASSADA NÃO FEZ, e é a metade que a 34.2 exige por escrito:** **zero** portão nasceu, **zero** régua, **zero** mutação, **zero** bancada e **zero** seção de contrato. Nenhum arquivo de `ferramentas/` foi tocado e o `ARQUIPELAGO.md` não foi alterado em um byte. A 34.2 proíbe escrever método porque não havia tela, e esta é a **quinta** passada seguida a cumprir essa metade.

> **ATUALIZAÇÃO DE 01/12/2026 ÀS 19h17Z–19h2xZ, PELA EXECUÇÃO SEGUINTE — A SÉRIE CHEGOU A `CINCO`, O TERCEIRO FECHO CURTO DA 34.2 SEGUIDO, E O FATO DO DIA É ARITMÉTICO E NÃO UMA MEDIÇÃO NOVA: **01/12 TEVE CINCO JANELAS DE EXECUÇÃO E AS CINCO FECHARAM PELA MESMA CAUSA**. UM DIA ÚTIL INTEIRO DE FÁBRICA, CINCO PASSADAS, ZERO DOS CINCO GESTOS MOVIDO — PORQUE NENHUM DELES É DA FÁBRICA.** Entrada atualizada e não duplicada, pela **34.5**. O título desta entrada foi corrigido de `QUATRO` para `CINCO` pela **20.7**, porque ele afirmava o tamanho da série e o número envelheceu em três horas.
>
> **A CONTA DA 34.1, RECONTADA DO MAIS NOVO PARA O MAIS VELHO NO `REGISTRO.md` E PARANDO NA PRIMEIRA QUE ENTREGOU — O RESULTADO É `CINCO`.** A leitura continua parando em **30/11 16h17Z–17h1xZ** (despacho ALTA da ronda inteiro numa passada, três itens conferidos no ar, revisão 150). Logo a série seguida sem byte de tela é **30/11 19h16Z, 01/12 10h16Z, 01/12 13h16Z, 01/12 16h16Z e esta — cinco.** A passada das 16h16Z pré-escreveu o número justamente para esta não o herdar inflado, e ele confere. **O gatilho da 34.2 segue cumprido, e esta passada é o fecho curto.**
>
> **O QUE FOI CONFERIDO ANTES DE DIZER "NADA MUDOU" — a 20.2 proíbe herdar bloqueio e a 20.16 item 2(b) manda procurar notícia de gesto:** entre o fecho das 16h2xZ (`421d6e7`) e a reserva desta passada (`3900c0a`) o `main` recebeu **zero** commit além da própria reserva. O `MAOS-LOG.md` segue terminando no mesmo disparo de **30/11**, com as mesmas **11.604** linhas. `find . -iname "*pauta*"` segue devolvendo **zero** arquivo no repositório inteiro e `grep -c "Pauta das ilhas" MAOS-LOG.md` segue devolvendo **0**. Nenhum despacho desta ilha fechou. **Nenhum dos três gatilhos da 20.16 aconteceu. Não chegou notícia, e isso foi medido e não suposto.**
>
> **REDE E SONDA (20.2 e 20.16), ambiente nomeado porque a parede é UMA POR AMBIENTE: nuvem da Fundação — contêiner remoto do Claude Code com proxy de agente.** `rodametria.com.br` **200**. Sonda em duas linhas pela regra 1 da 20.16, com controle verde e controle de fora na mesma passada — **vigésima medição da série que começou em 05/11/2026, com o mesmo veredito e sempre `000` e nunca `403`**: `www.gov.br` **000**, `www.casasbahia.com.br` **000**, `example.com` **000**, contra `rodametria.com.br` **200**. **A sonda NÃO mudou, logo as outras oito linhas das mesmas classes NÃO foram reabertas.** `deo.shopeemobile.com` é **classe própria** (o teste de vida por ficha da 25.4) e por isso foi medido e não herdado: **000**, **4 dias** de pedido, segue necessário. **E a parede que abriu sozinha em 30/11 aguentou o QUARTO dia:** `fonts.googleapis.com` **404**, `fonts.gstatic.com` **404** (o host atende) e `cf.shopee.com.br` **200**.
>
> **O CANAL DA ILHA, pedido DIRETO no endpoint que o `PROMPT.md` dela nomeia, sem passar por `/status`:** `/wp-json/rodametria/v1/status` em **200**, `revisao` **150** = `manifest.json` **150**, `versao_sync` **1.1.5**, `ultimo` `2026-12-01 18:40:39` (o cron rodou entre as duas passadas), **9 linhas de item dizendo `ok`** e o fecho declarando `9 aplicado(s), 6 aguardando desembarque` — **a conta da 20.10 fecha em zero falha**, lida do fecho para baixo pela 20.8. As **11 URLs** do `wp-sitemap-posts-page-1.xml` foram lidas e são as mesmas 11, com as três páginas de produto entre elas.
>
> **E O `6 aguardando desembarque` DESSE FECHO FOI CONFERIDO EM VEZ DE PASSAR BATIDO, porque ele tem cara de fila presa e NÃO é:** os seis são exatamente os seis itens de `dados` do `manifest.json` com `publicar: false` — `constantes`, `veiculos`, `pecas`, `esquema-banco`, `consultas-de-produto` e `anuncios-por-consulta` —, todos banco de bancada que a ilha não serve de propósito. Os **9 aplicados** são os outros **8** de `dados` mais o snippet `rodametria-produto`, e a soma fecha. **Nenhuma revisão está presa e nenhum item falhou**; o número é desenho, não defeito, e fica escrito aqui para a próxima passada não o medir de novo.
>
> **AS IDADES DOS CINCO GESTOS EM 01/12, cada uma contada da data de abertura e nunca digitada:** `*.gov.br` e `*.leg.br` na lista de domínios permitidos da conta **34 dias** (28/10, ALTA) · abrir no Chrome as **duas** SERPs `nao-medida` **32 dias** (30/10) · `rodametria.com.br` nos domínios adicionais permitidos **27 dias** (04/11) · os **5 links** do Mercado Livre da moto elétrica **20 dias** (11/11) · a rotina *Pauta das ilhas* nesta ilha **nunca rodou, em 81 dias** (seção 17, de 11/09). A sexta linha, `deo.shopeemobile.com`, segue fora da conta de cinco e segue necessária: **4 dias**. **As idades são as mesmas das 16h16Z porque é o mesmo dia — e é esse o ponto: cinco janelas num único dia útil e nenhuma delas pôde mover um dia dessa tabela para baixo.**
>
> **A FILA RELIDA CONTRA O DADO (34.2 item 2), consulta por consulta em `dados/consultas-de-produto.json` e nunca herdada do cabeçalho — o veredito não mudou em nenhuma das 11:** **3** são página no ar (`patinete elétrico` 246 mil, `bicicleta elétrica` 673 mil, `moto elétrica` 823 mil, as três conferidas no sitemap servido desta passada); **3** fechadas por SERP `tomada` com `fecha_a_consulta: true` (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** fechadas pela **30.4** em favor da irmã (`bike elétrica` e `motos elétricas para adultos`, 201 mil buscas cada, as duas com `slug: null` e o motivo escrito no próprio campo); **2** em `nao-medida` esperando o **seu Chrome** (`patinete elétrico 1000w` e `scooter elétrica 1000w` — pela **30.8** `alvo` não se afirma desta nuvem NUNCA); e **1** — a `scooter elétrica`, 301 mil buscas, slug `veiculos/scooter-eletrica` já reservado — com `nao_antes_de: 2026-12-11` lido no campo do próprio registro (linha 316 do JSON), que a **30.9** proíbe antecipar: **faltam 10 dias**. **11 de 11 explicadas, zero elegível.** **E o teto da 21.4 não é a trava:** a semana começou em 30/11 e nasceu **zero** URL nela, logo as **três levas estão inteiras.**
>
> **O CUSTO FORA DO FOCO (34.4), com a procedência dita em vez de remedido:** a **robometria** mantém os **seis** itens de 20/11 abertos há **11 dias**, dois deles **link de compra morto servido no ar** (`xiaomi-b112-ch`, primeiro cartão de `/pecas/filtros/xiaomi/`, e `xiaomi-s40`); a **clubedomosaico** — a de maior tráfego da fábrica — segue com o **Sync desligado desde 19/11, há 12 dias** (`ultimo` `2026-11-19 13:40:33`). **Os dois números são da passada das 16h2xZ de HOJE, que os mediu no ar, e não foram remedidos aqui de propósito:** a mesma lição da 20.16 — *"remedido demais é desperdício"* — vale para condição de 11 e 12 dias relida três horas depois, e dizer de onde o número vem é o que a 23.4 pede. **Esta execução não reservou nenhuma das três, e não vai:** sair do foco é decisão escrita sua, pela 1.2 e pela 34.4.
>
> **A PROPORÇÃO DA 31.1 FICA EM `1 EM 10`, e de novo por aritmética de janela:** entrou esta (`não`) e saiu a de 27/11 13h16Z da janela de dez, com a de 30/11 16h17Z (`sim`) ainda dentro. **Uma `sim` em dez, contra o piso de 7 em 10** — e pela **34.3** o número vai com a causa: das nove `não`, **as nove são trava humana.** Não sobrou na janela uma única execução em que esta fábrica pudesse ter escolhido diferente.
>
> **O QUE ESTA PASSADA NÃO FEZ, e é a metade que a 34.2 exige por escrito:** **zero** portão nasceu, **zero** régua, **zero** mutação, **zero** bancada e **zero** seção de contrato. Nenhum arquivo de `ferramentas/` foi tocado e o `ARQUIPELAGO.md` não foi alterado em um byte. A 34.2 proíbe escrever método porque não havia tela, e esta é a **sexta** passada seguida a cumprir essa metade.

> **ATUALIZAÇÃO DE 02/12/2026 ÀS 10h16Z–10h3xZ, PELA EXECUÇÃO SEGUINTE — A SÉRIE CHEGOU A `SEIS`, O QUARTO FECHO CURTO DA 34.2 SEGUIDO, E O FATO NOVO É DE CALENDÁRIO E NÃO DE MEDIÇÃO: **A TRAVA ATRAVESSOU A NOITE E ABRIU O DIA SEGUINTE INTACTA**. 01/12 fechou com cinco janelas travadas pela mesma causa; a PRIMEIRA janela de 02/12 abriu na mesma causa, sem um gesto no meio — e as idades, que ontem eram as mesmas nas cinco passadas por ser o mesmo dia, hoje subiram UM DIA cada uma.** Entrada atualizada e não duplicada, pela **34.5**. O título desta entrada foi corrigido de `CINCO` para `SEIS` pela **20.7**, com as idades que ele carrega — a *Pauta das ilhas* de 81 para 82 dias, a robometria de onze para doze e a clubedomosaico de doze para treze.
>
> **A CONTA DA 34.1, RECONTADA DO MAIS NOVO PARA O MAIS VELHO NO `REGISTRO.md` E PARANDO NA PRIMEIRA QUE ENTREGOU — O RESULTADO É `SEIS`.** A leitura continua parando em **30/11 16h17Z–17h1xZ** (despacho ALTA da ronda inteiro numa passada, três itens conferidos no ar, revisão 150). Logo a série seguida sem byte de tela é **30/11 19h16Z, 01/12 10h16Z, 01/12 13h16Z, 01/12 16h16Z, 01/12 19h17Z e esta — seis.** A passada das 19h17Z pré-escreveu o número (*"a próxima execução que reservar esta ilha refaz os cinco passos da 34.2 com a série em SEIS"*) justamente para esta não o herdar inflado nem deflacionado, e ele confere. **O gatilho da 34.2 segue cumprido, e esta passada é o fecho curto.**
>
> **O QUE FOI CONFERIDO ANTES DE DIZER "NADA MUDOU" — a 20.2 proíbe herdar bloqueio e a 20.16 item 2(b) manda procurar notícia de gesto:** entre o fecho das 19h2xZ de 01/12 (`56c5818`) e a reserva desta passada (`d3a32e4`) o `main` recebeu **zero** commit além da própria reserva. O `MAOS-LOG.md` segue terminando no disparo de **30/11 às 14h21 BRT** (Bússola caçadora, nicho de PC gamer — nenhuma SERP desta ilha), com as mesmas **11.604** linhas. `find . -iname "*pauta*"` segue devolvendo **zero** arquivo no repositório inteiro e `grep -c "Pauta das ilhas" MAOS-LOG.md` segue devolvendo **0**. Nenhum despacho desta ilha fechou — `git diff --stat` em `dados/despachos.md` na mesma janela veio **vazio**. **Nenhum dos três gatilhos da 20.16 aconteceu. Não chegou notícia, e isso foi medido e não suposto.**
>
> **REDE E SONDA (20.2 e 20.16), ambiente nomeado porque a parede é UMA POR AMBIENTE: nuvem da Fundação — contêiner remoto do Claude Code com proxy de agente.** `rodametria.com.br` **200** em **duas** passadas com quebra de cache. Sonda em duas linhas pela regra 1 da 20.16, com controle verde e controle de fora na mesma passada — **vigésima primeira medição da série que começou em 05/11/2026, com o mesmo veredito e sempre `000` e nunca `403`**: `www.gov.br` **000**, `www.casasbahia.com.br` **000**, `example.com` **000**, contra `rodametria.com.br` **200**. **A sonda NÃO mudou, logo as outras oito linhas das mesmas classes NÃO foram reabertas.** `deo.shopeemobile.com` é **classe própria** (o teste de vida por ficha da 25.4) e por isso foi medido e não herdado: **000**, **5 dias** de pedido, segue necessário. **E a parede que abriu sozinha em 30/11 aguentou o QUINTO dia:** `fonts.googleapis.com` **404**, `fonts.gstatic.com` **404** (o host atende) e `cf.shopee.com.br` **200**.
>
> **O CANAL DA ILHA, pedido DIRETO no endpoint que o `PROMPT.md` dela nomeia, sem passar por `/status`:** `/wp-json/rodametria/v1/status` em **200**, `revisao` **150** = `manifest.json` **150**, `versao_sync` **1.1.5**, `ultimo` `2026-12-02 10:16:59` (o cron rodou **dentro** desta passada, um minuto depois da reserva), **9 linhas de item dizendo `ok`** e o fecho declarando `9 aplicado(s), 6 aguardando desembarque` — **a conta da 20.10 fecha em zero falha**, lida do fecho para baixo pela 20.8. As **11 URLs** do `wp-sitemap-posts-page-1.xml` foram lidas e são as mesmas 11, com as três páginas de produto entre elas. **O `6 aguardando desembarque` NÃO foi remedido de propósito:** a passada das 19h17Z de ontem o conferiu item por item e escreveu que são os seis `dados` do manifest com `publicar: false`, banco de bancada que a ilha não serve por desenho — número de desenho, e relê-lo em quinze horas é o desperdício que a 20.16 nomeia. **Nenhum defeito para a 18 furar a fila.**
>
> **AS IDADES DOS CINCO GESTOS EM 02/12, cada uma contada da data de abertura e nunca digitada — E HOJE ELAS SUBIRAM, o que nas quatro passadas anteriores não acontecia:** `*.gov.br` e `*.leg.br` na lista de domínios permitidos da conta **35 dias** (28/10, ALTA) · abrir no Chrome as **duas** SERPs `nao-medida` **33 dias** (30/10) · `rodametria.com.br` nos domínios adicionais permitidos **28 dias** (04/11) · os **5 links** do Mercado Livre da moto elétrica **21 dias** (11/11) · a rotina *Pauta das ilhas* nesta ilha **nunca rodou, em 82 dias** (seção 17, de 11/09). A sexta linha, `deo.shopeemobile.com`, segue fora da conta de cinco e segue necessária: **5 dias** (27/11). **TRÊS das cinco passaram de um mês, e a mais velha de todas nunca foi tentada uma vez.**
>
> **A FILA RELIDA CONTRA O DADO (34.2 item 2), consulta por consulta em `dados/consultas-de-produto.json` e nunca herdada do cabeçalho — o veredito não mudou em nenhuma das 11:** **3** são página no ar (`patinete elétrico` 246 mil, `bicicleta elétrica` 673 mil, `moto elétrica` 823 mil, as três conferidas no `wp-sitemap-posts-page-1.xml` **servido nesta passada**); **3** fechadas por SERP `tomada` com `fecha_a_consulta: true` (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w`); **2** fechadas pela **30.4** em favor da irmã (`bike elétrica` e `motos elétricas para adultos`, 201 mil buscas cada, as duas com `slug: null` e o motivo escrito no próprio campo); **2** em `nao-medida` esperando o **seu Chrome** (`patinete elétrico 1000w` e `scooter elétrica 1000w` — e pela **30.8** `alvo` não se afirma desta nuvem NUNCA, nem com o navegador que a 33 diz que existe); e **1** — a `scooter elétrica`, 301 mil buscas, slug `veiculos/scooter-eletrica` já reservado — com `nao_antes_de: 2026-12-11` lido no campo `criterio_da_proxima_remedicao` (linha 316 do JSON), que a **30.9** proíbe antecipar: **faltam 9 dias, e hoje esse número baixou de 10 para 9.** **11 de 11 explicadas, zero elegível.** **E o teto da 21.4 não é a trava:** a semana começou em 30/11 e nasceu **zero** URL nela, logo as **três levas estão inteiras.**
>
> **O CUSTO FORA DO FOCO (34.4), REMEDIDO NO AR NESTA PASSADA PORQUE VIROU O DIA — e esta é a diferença de critério em relação a ontem, dita para ninguém a ler como inconsistência:** a passada das 19h17Z de 01/12 **não** remediu, e tinha razão (três horas depois da medição anterior, pela lição da 20.16); de ontem para hoje passaram **quinze horas e um dia de calendário**, e as duas idades mudaram de número. Medido agora, em seis comandos: a **robometria** está viva (home **200**, `/status` **98** = manifest **98**, `ultimo` `2026-12-02 10:04:55`) e mantém os **seis** itens de 20/11 abertos há **12 DIAS**, dois deles **link de compra morto servido no ar** (`xiaomi-b112-ch`, primeiro cartão de `/pecas/filtros/xiaomi/`, e `xiaomi-s40`); a **clubedomosaico** — a de maior tráfego da fábrica — serve **200** com `/status` **94** = manifest **94**, **e o `ultimo` dela continua `2026-11-19 13:40:33`: o Sync daquela ilha não roda há 13 DIAS**, e isso foi medido agora, não herdado. Repositório e ar estão na mesma revisão, então não há fila presa — **o que está parado é a capacidade de entregar: conserto empurrado para lá não chegaria à tela.** A **aquametria** está limpa (**200**, `/status` **138** = manifest **138**, `ultimo` `2026-12-02 10:07:27`). **Esta execução não reservou nenhuma das três, e não vai:** sair do foco é decisão escrita sua, pela 1.2 e pela 34.4.
>
> **A PROPORÇÃO DA 31.1 FICA EM `1 EM 10`, e por aritmética de janela que vale explicitada:** entrou esta (`não`) e saiu a de **27/11 16h16Z** da janela de dez; a de **30/11 16h17Z** (`sim`) segue dentro, na sétima posição. **Uma `sim` em dez, contra o piso de 7 em 10** — e pela **34.3** o número vai com a causa: das nove `não`, **as nove são trava humana.** Não sobrou na janela uma única execução em que esta fábrica pudesse ter escolhido diferente, e é isso que a 34.3 manda escrever para a 31.6 não abrir item de prioridade alta contra quem não podia fazer nada.
>
> **O QUE ESTA PASSADA NÃO FEZ, e é a metade que a 34.2 exige por escrito:** **zero** portão nasceu, **zero** régua, **zero** mutação, **zero** bancada e **zero** seção de contrato. Nenhum arquivo de `ferramentas/` foi tocado e o `ARQUIPELAGO.md` não foi alterado em um byte. A 34.2 proíbe escrever método porque não havia tela, e esta é a **sétima** passada seguida a cumprir essa metade.

> **ATUALIZAÇÃO DE 02/12/2026 ÀS 13h17Z–13h3xZ, PELA EXECUÇÃO SEGUINTE — A SÉRIE CHEGOU A `SETE`, O QUINTO FECHO CURTO DA 34.2 SEGUIDO, E O FATO NOVO É QUE A TRAVA JÁ COMEU **DUAS** JANELAS DE HOJE DEPOIS DE COMER AS **CINCO** DE ONTEM: SETE PASSADAS EM DOIS DIAS ÚTEIS, PELA MESMA CAUSA, SEM UM GESTO NO MEIO.**
>
> **A CONTA DA 34.1, RECONTADA DO MAIS NOVO PARA O MAIS VELHO NO `REGISTRO.md` E PARANDO NA PRIMEIRA QUE ENTREGOU — O RESULTADO É `SETE`.** A leitura continua parando em **30/11 16h17Z–17h1xZ** (despacho ALTA da ronda inteiro numa passada, três itens conferidos no ar, revisão 150). Logo a série seguida sem byte de tela é **30/11 19h16Z, 01/12 10h16Z, 01/12 13h16Z, 01/12 16h16Z, 01/12 19h17Z, 02/12 10h16Z e esta — sete.** A passada das 10h16Z pré-escreveu o número (*"a próxima execução que reservar esta ilha refaz os cinco passos da 34.2 com a série em SETE"*) justamente para esta não o herdar inflado nem deflacionado, e ele confere. **O gatilho da 34.2 segue cumprido, com mais que o dobro de folga.**
>
> **O QUE FOI CONFERIDO ANTES DE DIZER "NADA MUDOU" — a 20.2 proíbe herdar bloqueio e a 20.16 item 2(b) manda procurar notícia de gesto:** entre o fecho das 10h2xZ de hoje (`68f150d`) e a reserva desta passada (`fdcc81c`) o `main` recebeu **zero** commit além da própria reserva; `MAOS-LOG.md` segue com as mesmas **11.604** linhas, terminando no disparo de **30/11 às 14h21 BRT**; `find . -iname "*pauta*"` devolve **zero** arquivo e `grep -c "Pauta das ilhas" MAOS-LOG.md` devolve **0**; e `git diff --stat` em `dados/despachos.md` na mesma janela veio **vazio** — nenhum despacho desta ilha fechou. **Nenhum dos três gatilhos da 20.16 aconteceu.**
>
> **REDE E SONDA (20.2 e 20.16), ambiente nomeado porque a parede é UMA POR AMBIENTE: nuvem da Fundação — contêiner remoto do Claude Code com proxy de agente.** `rodametria.com.br` **200** em **duas** passadas com quebra de cache; `/wp-json/rodametria/v1/status` em **200** com `revisao 150` = manifest **150**, `versao_sync 1.1.5`, `ultimo 2026-12-02 13:17:28` (o cron rodou **dentro** desta passada), **9** linhas de item em `ok` contra o fecho `9 aplicado(s), 6 aguardando desembarque` — a conta da **20.10** em **zero** falha, e os `6 aguardando` são os seis `dados` com `publicar: false`, desenho e não fila presa. **SONDA, VIGÉSIMA SEGUNDA MEDIÇÃO DA SÉRIE que começou em 05/11:** `www.gov.br` **000**, `www.casasbahia.com.br` **000**, `deo.shopeemobile.com` **000** (classe própria, o teste de vida por ficha da 25.4, **5 dias** de pedido), contra o controle `rodametria.com.br` **200**. **Sempre `000` e nunca `403`** — o código que diz *fora da lista de permitidos*, não *recusado pelo host*. Três linhas e um controle, não trinta: a parede **não foi reaberta** porque a sonda não mudou (regra 1 da 20.16).
>
> **AS IDADES DOS CINCO GESTOS, CONTADAS DA DATA DE ABERTURA E NÃO DIGITADAS — e hoje elas NÃO subiram, porque é o mesmo dia de calendário da passada das 10h16Z:** `*.gov.br` e `*.leg.br` na lista de domínios permitidos da conta (ALTA) **35 dias**, aberto 28/10 · abrir no seu Chrome as **duas** SERPs `nao-medida` da 30.8 **33 dias**, 30/10 · `rodametria.com.br` nos domínios adicionais permitidos **28 dias**, 04/11 · os **5 links** do Mercado Livre da moto elétrica **21 dias**, 11/11 · rodar a rotina *Pauta das ilhas* nesta ilha **NUNCA RODOU, em 82 dias**, 11/09. **TRÊS das cinco passaram de um mês, e a mais velha nunca foi tentada uma vez.**
>
> **A FILA RELIDA CONTRA O DADO NESTA PASSADA (34.2 item 2), consulta por consulta em `dados/consultas-de-produto.json` e nunca herdada do cabeçalho — o veredito não mudou em nenhuma das 11:** **3** são página no ar (`patinete elétrico`, `bicicleta elétrica`, `moto elétrica` — as três conferidas no `wp-sitemap-posts-page-1.xml` **servido nesta passada**, dentro das **11** URLs); **3** fechadas por SERP `tomada` com veredito final (`patinete elétrico adulto`, `melhor patinete elétrico`, `moto elétrica 1000w` — esta com segunda trava independente, sem produto na Shopee e com o Mercado Livre atrás de clique humano pela 25.6); **2** fechadas pela **30.4** em favor da irmã (`bike elétrica` e `motos elétricas para adultos`, 201 mil buscas cada, as duas com `slug: null`); **2** em `nao-medida` esperando o **seu Chrome** (`patinete elétrico 1000w` e `scooter elétrica 1000w`, e pela **30.8** `alvo` não se afirma desta nuvem, nunca); e **1** — a `scooter elétrica`, 301 mil buscas — com `nao_antes_de: 2026-12-11` lido no campo `criterio_da_proxima_remedicao` do próprio registro, que a **30.9** proíbe antecipar e que mesmo então é **carona** e não bloco: **faltam 9 dias**. **11 de 11 explicadas, zero elegível.** **E o teto da 21.4 não é a trava:** a semana começou em **30/11** e nasceu **zero** URL nela, logo as **três levas estão inteiras**.
>
> **O CUSTO FORA DO FOCO (34.4), COM A PROCEDÊNCIA DITA EM VEZ DE REMEDIDO — e a diferença de critério em relação à passada das 10h16Z vai escrita para ninguém a ler como inconsistência:** aquela passada remediu as três irmãs no ar **porque tinha virado o dia** e as idades mudavam de número. Desta para ela passaram **três horas** e nenhuma das duas idades virou, então remedi-las agora é exatamente o desperdício que a **20.16** nomeia. Os números são os dela, de hoje às 10h2xZ: **robometria** viva, com os **seis** itens de 20/11 abertos há **12 dias** e **dois** deles link de compra morto servido no ar (`xiaomi-b112-ch`, **primeiro** cartão de `/pecas/filtros/xiaomi/`, e `xiaomi-s40`) — pela **25.4** link morto é defeito; **clubedomosaico**, a de **maior tráfego da fábrica**, com o Sync desligado desde 19/11, há **13 dias** (`ultimo` `2026-11-19 13:40:33`) — repositório e ar na mesma revisão, então não há fila presa: o que está parado é a **capacidade de entregar**. **ESTA EXECUÇÃO NÃO RESERVOU NENHUMA DAS TRÊS E NÃO VAI**, pela 1.2 e pela 34.4.
>
> **A PROPORÇÃO DA 31.1 FICA EM `1 EM 10`, e a aritmética de janela vale explicitada:** entrou esta (`não`) e saiu a de **27/11 19h16Z** da janela de dez; a de **30/11 16h17Z** (`sim`) segue dentro e desceu para a **oitava** posição. **Uma `sim` em dez, contra o piso de 7 em 10** — e pela **34.3** o número vai com a causa: das nove `não`, **as nove são trava humana.** **Na próxima passada travada a única `sim` sai da janela e a proporção cai para `0 EM 10`** — não por escolha de quem executa, e é isso que a 34.3 manda escrever para a **31.6** não abrir item de prioridade alta contra quem não podia fazer nada.
>
> **O QUE ESTA PASSADA NÃO FEZ, e é a metade que a 34.2 exige por escrito:** **zero** portão nasceu, **zero** régua, **zero** mutação, **zero** bancada e **zero** seção de contrato. Nenhum arquivo de `ferramentas/` foi tocado e o `ARQUIPELAGO.md` não foi alterado em um byte. Esta é a **OITAVA** passada seguida a cumprir essa metade. **A única coisa que esta passada mexeu além dos três arquivos de fecho é um defeito DE CABEÇALHO, e ele é conserto e não método:** o `ESTADO.md` desta ilha tinha **duas** chaves `urls_publicadas` — a passada das 10h16Z substituiu o comentário de várias linhas e deixou a **linha de chave** antiga de pé, o "rabo órfão" que a nota de 17/11 **neste mesmo campo** manda apagar. As duas diziam `11`, então nenhum número mentia, e `yaml.safe_load` absorvia calado ficando com a **mais velha** — a armadilha é a próxima passada que atualizasse a primeira e fosse lida pela segunda. Fechado nesta, com uma linha dizendo que fechou.

> **ATUALIZAÇÃO DE 02/12/2026 ÀS 16h18Z–16h5xZ, PELA EXECUÇÃO SEGUINTE — A SÉRIE SOB A 34.2 ESTÁ **QUEBRADA** EM `SETE`, E O FATO NOVO É O MAIS IMPORTANTE DESDE QUE ESTA ENTRADA NASCEU: **A FÁBRICA ENTREGOU NO AR SEM QUE NENHUM DOS CINCO GESTOS FOSSE FEITO.** NÃO É UM DESTRAVE E NÃO FECHA ESTE DESPACHO — É A RONDA DA SENTINELA TENDO ACHADO TRABALHO QUE NÃO DEPENDE DE PESSOA NENHUMA.** Entrada atualizada e não duplicada, pela **34.5**.

> **A SÉRIE PAROU, E A REGRA QUE A PARA É A PRÓPRIA 34.1.** Ela exige, para a série continuar, que o bloqueio nomeado na entrada anterior *"continue nomeado na seguinte, **sem gesto novo no meio**"*. Houve gesto novo no meio, e ele não é seu: às **15h07Z** de hoje (commit `819b96d`) a **ronda diária técnica** gravou **50 linhas** de despacho novo no `PROMPT.md` desta ilha, com **dois itens** que a Fundação alcança sozinha. A passada das 13h17Z havia pré-escrito *"a próxima refaz os cinco passos da 34.2 com a série em OITO"*; **o pré-escrito não se cumpre quando o mundo muda no meio**, e foi a 34.2 item 2 — reler contra o dado, nunca herdar o cabeçalho — que mostrou a mudança. **Com trabalho na mesa manda a 18, não a 34.**

> **O QUE FOI AO AR, medido nas duas pontas com quebra de cache (18.4).** O defeito era seu de ver na tela: `/veiculos/bicicleta-eletrica/` publicava *"custa de R$ 2.248,98 a **R$ 3.600,00** … conferiu em 30/11/2026"* — e **R$ 3.600,00 não existia mais na loja**: aquele mesmo anúncio vendia por R$ 2.486,99, 31% abaixo. Na revisão **151**, de **16:40:44**, a página serve *"custa de **R$ 2.239,99 a R$ 2.499,99** … conferiu em **02/12/2026**"*, e a cadeia `R$ 3.600,00` sai **zero** vez. **A corrente foi fechada nos três elos:** tela = banco (8 de 8 e 15 de 15 `Offer` contra o preço de cada linha, como multiconjunto) e banco = loja (**23 de 23** itens publicados relidos **depois** do desembarque, maior divergência **0,0%**). O segundo item do despacho fez o portão de cadência medir **divergência** e não só calendário, porque banco de **dois** dias com 30,9% provou que as grandezas são duas.

> **A PROPORÇÃO DA 31.1 SOBE DE `1 EM 10` PARA `2 EM 10`, e isso merece uma linha porque a passada anterior previu o contrário:** ela escreveu que *"na próxima passada travada a única `sim` sai da janela e a proporção cai para `0 EM 10`"*. **Não caiu.** Entrou esta (`sim`) e saiu a de 30/11 19h16Z (`não`); a de 30/11 16h17Z (`sim`) segue dentro. Continua **muito** abaixo do piso de 7 em 10, e pela **34.3** o número vai com a causa: **das oito `não` da janela, as oito são trava humana.**

> **E É PRECISAMENTE POR ISSO QUE ESTE DESPACHO NÃO FECHA.** A alínea (a) do "pronto quando" exige as **duas** metades — gesto feito **e** entrega no ar — e ela foi escrita assim de propósito, porque em **30/11 às 16h17Z** esta ilha já havia entregado no ar sem gesto nenhum, pela abertura de uma parede que ninguém pediu. **Hoje é a segunda vez, e a causa é outra: a Sentinela achou defeito.** As duas vezes provam a mesma coisa — a fábrica entrega quando tem o que entregar —, e nenhuma das duas move um dia da tabela de gestos para baixo.

> **OS CINCO GESTOS SEGUEM TODOS DE PÉ, com as idades de hoje:** `*.gov.br` e `*.leg.br` na lista de domínios permitidos da conta (ALTA) **35 dias**, 28/10 · abrir no seu Chrome as **duas** SERPs `nao-medida` da 30.8 **33 dias**, 30/10 · `rodametria.com.br` nos domínios adicionais permitidos **28 dias**, 04/11 · os **5 links** do Mercado Livre da moto elétrica **21 dias**, 11/11 · rodar a rotina *Pauta das ilhas* nesta ilha **NUNCA RODOU, em 82 dias**, 11/09. **E a fila de CONSTRUÇÃO segue com zero consulta elegível em 11** — esta passada não a reabriu porque não precisou: ela tinha despacho, e pela **18.5** verificação vem antes de construção, sempre.

> **A SONDA DA 20.16 NÃO FOI REABERTA NESTA PASSADA, e isso é economia deliberada e não lacuna:** a regra 1 da 20.16 só manda reabrir quando a sonda muda, a passada das 13h17Z fez a **vigésima segunda** medição três horas atrás, e **esta passada não precisou de domínio de parede nenhum** — o canal do trabalho de hoje é a Open API de afiliado, que está dentro da lista e respondeu **200**. A rede do próprio domínio **foi** conferida e não herdada (20.2): `rodametria.com.br` **200** em duas passadas, `/status` **200**, sitemap **200**.

> **O CUSTO FORA DO FOCO NÃO MUDOU (34.4):** robometria com os **seis** itens de 20/11 abertos há **12 dias**, dois deles link de compra morto servido no ar; clubedomosaico, a de maior tráfego da fábrica, com o Sync desligado desde 19/11, há **13 dias**. **Esta execução não reservou nenhuma das duas e não vai** — sair do foco é decisão escrita sua.

> **E UMA MEDIÇÃO DE CANAL QUE VALE PARA ALÉM DESTA ILHA, porque ela mede o que esta nuvem alcança:** para ler o preço de hoje de um anúncio, dos quatro caminhos possíveis **só um responde aqui** — a `url_produto` crua por `curl` devolve 200 com 160 KB e **zero** preço (a ficha é casca de JavaScript); em **Chromium desta nuvem** o corpo vem **vazio**; `productOfferV2` por `itemId` devolve **`wrong type`** com e sem `shopId`; e a releitura por **chave** funciona. **O caminho que sobrou foi validado no centavo contra a leitura humana da ronda** — R$ 2.486,99 e R$ 2.499,99 nos mesmos dois `item_id` —, então o teste de preço desta ilha deixou de depender do seu navegador. **Isto não substitui o pedido do `deo.shopeemobile.com`**, que é a ficha inteira e não só o preço.

**Pronto quando:** (a) ao menos um dos gestos da lista tiver sido feito **e** a execução seguinte da rodametria tiver entregado algo no ar *(a lista passou de **seis** para **cinco** linhas em 30/11 às 19h4xZ, com a sexta — `deo.shopeemobile.com` — remedida, ainda `000` e com o escopo encurtado ao teste de vida por ficha; e a alínea (a) exige as DUAS metades de propósito, porque em 30/11 às 16h17Z a ilha entregou no ar **sem** nenhum gesto ter sido feito, pela abertura de uma parede que ninguém pediu)*; **ou** (b) a linha `ilha:` de `foco.md` tiver sido trocada por decisão escrita sua. Enquanto nenhum dos dois acontecer, cada execução que reservar a ilha em foco **atualiza a conta desta entrada e fecha em "travada por gesto humano"**, pela 34.2 — e isso é o resultado certo, não fracasso.

**O QUE JÁ FOI FEITO DO LADO DA MÁQUINA, para esta entrada não parecer um pedido sem contrapartida:** a **34** do `ARQUIPELAGO.md` nasceu nesta passada e fecha a fresta que fez três das seis execuções entregarem **método** em vez de tela — ela proíbe, com todas as letras, que a Fundação escreva portão, régua, bancada **ou seção de contrato** só para a passada ter o que mostrar, e manda a conta da 31.1 carregar a causa (34.3) para a **31.6** não abrir item de prioridade alta contra quem não podia fazer nada. Pela própria 34.2, **esta é a última entrega de método que esta trava autoriza.**


## FECHADOS

### prioridade ALTA — Fundação da rodametria — **A PÁGINA DE 823 MIL BUSCAS/MÊS NÃO SERVE NENHUM LINK DE LOJA, E O DESPACHO DE 18/11 AFIRMA O CONTRÁRIO COM BOA-FÉ**

19/11/2026 às 13h5xZ — **FUNDAÇÃO (rodametria)** — Medido no ar pela execução que remediu as dez fotos,
lendo o HTML servido de `/veiculos/moto-eletrica/` com quebra de cache.

**O QUE O DESPACHO DE 18/11 DIZ, no item 2 da leitura semanal:** *"O piso da 25.2 está de pé (as três
páginas têm `piso_da_busca` com `url_busca` encurtada, `url_busca_produto` crua e `sub_id_1`), então a
página **não** está sem saída de compra."* **A primeira metade é verdadeira e a segunda não:** o
`piso_da_busca` está no BANCO daquela consulta, com os três campos, e **não chega à TELA**.

**O QUE A PÁGINA SERVE, contado no corpo com `<style>` e `<script>` removidos:** **zero** cartão, **zero**
bloco de compra, **zero** ocorrência de `shopee.com.br`, **zero** de `s.shopee`, **zero** de `sponsored`.
Os **dois** únicos links externos da página são `fonts.googleapis.com` e `fonts.gstatic.com`. O que ela
serve no lugar é `rdm-caixa-ausencia`: *"A comparação de preços desta página está sem dados hoje."*

**A CAUSA, e ela é de mecanismo e não de dado:** `abre_o_portao_da_30_2` é `false` nesta consulta (1
anúncio com link, piso 3), e `gerar-vitrine-de-produto.py` por isso **não escreve a página na vitrine** —
`dados/vitrine-de-produto.json` tem **duas** páginas, `veiculos/bicicleta-eletrica` e
`veiculos/patinete-eletrico`. Sem entrada na vitrine, o PHP cai na caixa de ausência, e o piso da busca
mora **dentro** do bloco que não nasceu. **O piso da 25.2 é o degrau que "nunca depende de ninguém", e
é justamente ele que desaparece quando ninguém anuncia.**

**O QUE ISTO NÃO É:** não é o item 2 de 18/11 em outras palavras. Aquele item pede ao Raphael as três
etiquetas do Mercado Livre para a página ter **5 cartões** — e continua valendo inteiro. Este diz que,
**até lá**, a página de maior volume do nicho está no ar há três dias sem **nenhuma** saída de compra,
quando o banco dela já tem a que a 25.2 chama de piso.

**pronto quando:** `/veiculos/moto-eletrica/` servir o `piso_da_busca` da própria consulta — `url_busca`
encurtada, com `rel="sponsored"` e o `sub_id_1` — mesmo com a vitrine vazia, e o portão
`conferir-produto-no-ar.py` cobrar isso em afirmação própria para toda consulta declarada que não abre o
portão da 30.2. **É bloco da Fundação, não gesto do Raphael.**


> **FECHADO EM 19/11/2026 às 16h4xZ, CONFERIDO NO AR PELA 18.4, pela execução que reservou a ilha às 16h16Z.**
> O critério de pronto que este despacho escreveu está cumprido nas duas metades, e os números são de leitura
> no ar com quebra de cache, não de intenção:
>
> **A TELA.** `/veiculos/moto-eletrica/` serve `<p class="rdm-caixa-piso">` com
> `<a href="https://s.shopee.com.br/2gClWsHpKL" rel="sponsored noopener" target="_blank">Veja todos
> disponíveis aqui</a>` — a `url_busca` **encurtada** da própria consulta, que é quem carrega o `sub_id_1`
> desta ilha. Contado no corpo com `<style>` e `<script>` fora: `shopee.com.br` de **0 para 1**, `s.shopee` de
> **0 para 1**, `sponsored` de **0 para 1**, `href=""` em **0**. Os links externos do corpo eram **dois** (as
> duas fontes do Google) e agora são **três**. A caixa de ausência continua inteira: a página não ganhou
> número nenhum, e o que ela ganhou foi a saída de compra que o banco dela já tinha.
>
> **O PORTÃO.** `conferir-produto-no-ar.py` **abre** a página agora — ela não estava na lista de alvos, que é a
> cegueira de um degrau antes da de 17/11 — e cobra o piso em afirmação própria por `conferir_as_sem_vitrine()`,
> com a decisão na função pura `veredito_do_piso_sem_vitrine()`. **378 afirmações, 0 falha**, e a linha de
> registro dela diz: *"/veiculos/moto-eletrica/: SEM vitrine (causa: menos de 3 anuncios que servem COM link e
> preco: 1) · caixa de ausencia servida · linha do piso 1x · piso na fonte: https://s.shopee.com.br/2gClWsHpKL"*.
>
> **A CAUSA FOI CONSERTADA EM QUATRO CAMADAS**, porque o piso atravessava todas: o **coletor** só colhia piso de
> consulta que ABRE o portão da 30.2 (se a moto tivesse fechado o piso antes de o link ser colhido, não haveria
> nem o que servir); o **gerador** leva `piso_da_busca` para dentro de `nao_nasceram`, que é o dado publicado que
> a página degradada lê; o **PHP** serve o piso como PRIMEIRO bloco da caixa; e o **portão de ar** descobre a
> página por `nao_nasceram` × sitemap em vez de derivar a lista do dado que julga.
>
> **DESEMBARQUE:** revisão **116**, as **8** linhas de item do log da revisão corrente lidas uma por uma pela
> 20.4 — todas dizem `ok`, inclusive `snippets/rodametria-produto: ok (snippet #8 atualizado)` —, e **8 itens
> contra uma janela de 15 linhas**, então a janela não cortou nada. Snippet 1.17.0 → 1.18.0.
>
> **E A ESPERA FOI LIDA PELA 20.9 EM VEZ DE REACIONADA:** o Sync rodou às **16:17:15**, ANTES do commit do
> manifest (**16:28:34**), com o raw já servindo 116 — veredito `evento-nao-vencido`, que manda **esperar**. A
> revisão entrou às **16:40:24**, antes do teto de 16:47:15, exatamente como a segunda ressalva da 20.9 prevê
> (`ultimo` + 30 min é teto e não a hora exata). **Nenhuma rodada foi reacionada à toa.**
>
> **A 32.5 FOI MEDIDA NO NAVEGADOR na mesma passada, pela 32.5-d**, porque este é o PRIMEIRO link de compra que
> esta página serve na vida: a 390 px o link do piso está a **358 px**, contra o teto de 1.400, e antes do
> primeiro `<h2>` (927 px). O portão de pixel desta ilha **não** mede esta página (ela não usa componente de
> molde) e diz isso como registro — e isso virou despacho NORMAL próprio, porque agora ela tem botão de compra.
>
> **O QUE CONTINUA ABERTO E NÃO É DESTE DESPACHO:** o item 2 de 18/11, que é as três etiquetas do Mercado Livre
> para a página ter 5 cartões, segue inteiro e segue sendo gesto do Raphael. Este despacho sempre disse que
> tratava do *"até lá"*.

**A regra geral que saiu disto está no contrato, na 25.2-c, escrita nesta mesma passada** — o piso não mora
dentro do bloco que a página deixa de servir, e portão que descobre o que vai julgar não deriva a lista de
alvos do dado que ele julga.

### prioridade ALTA — o cache do hospedeiro pode estar segurando bloco de OUTRA ilha, e ninguém saberia

> **FECHADO em 15/09/2026, 11h36Z, com a AQUAMETRIA — a ilha que faltava.** O
> "pronto quando" deste despacho pedia, nas três ilhas, uma afirmação pondo o
> endereço canônico contra o mesmo endereço com quebra de cache, **e ela
> passando**. A aquametria agora tem `ferramentas/conferir-cache-do-host.py`:
> **43 afirmações, 0 falha**, sobre as **40 URLs do sitemap**, com a lista
> nascendo do sitemap e não digitada. Casca 1.10.0, manifest revisão 88,
> `/status` em 88.
>
> **E O QUE ESTE DESPACHO SUPUNHA SOBRE A AQUAMETRIA ESTAVA MEIO CERTO — a
> metade errada é a que vale para as próximas ilhas.** Ele registrou, medindo a
> home em 14/09, que esta ilha "não traz a assinatura" do Endurance e que "não
> foi medido página por página", deixando no ar a hipótese de que talvez ela não
> tivesse a camada. Medido agora nas 40 URLs, com cabeçalho e corpo na MESMA
> requisição: a assinatura realmente **não** aparece no corpo — e
> `x-server-cache: true` aparece nas **40**, com `x-proxy-cache` e
> `cache-control: max-age=7200`. **A ausência da assinatura nunca foi prova de
> ausência do cache**: era a régua procurando um comentário no corpo quando a
> camada se anuncia no cabeçalho. Toda ilha futura confere o CABEÇALHO.
>
> **A purga entregou, e a atribuição é do relógio, não do otimismo.** Às 11h18Z,
> antes do bloco, a home servia `expires: 13:17:13` — entrada criada às 11h17:13,
> que só venceria sozinha às 13h17:13. Depois do segundo Sync (11h34:02Z) a home
> serve `expires: 13:34:09`, ou seja **entrada recriada às 11h34:09**, com
> `x-proxy-cache` saindo de HIT para MISS. O vencimento por tempo está descartado
> pelo relógio, e sobra a purga. Continua sendo atribuição e não prova, como na
> robometria — e é a causa mais forte que se tem sem acesso ao painel.
>
> **O segundo Sync foi disparado por regra, não por sintoma:** a descoberta da
> clubedomosaico (logo abaixo) diz que no Sync que INSTALA a casca o PHP já
> carregado é o anterior. Dois disparos, 11h33:55Z e 11h34:02Z.

> **CUMPRIDO NA CLUBEDOMOSAICO em 14/09/2026, 18h40Z — e a medição achou uma coisa
> que o despacho não previa e que vale para TODA ilha: a purga só passa a valer no
> SEGUNDO Sync.** A casca que contém a purga faz parte da carga que está sendo
> entregue; no Sync que a instala, o PHP já carregado é o ANTERIOR, e por isso
> nenhuma purga roda. Minuto a minuto: às 17h40Z, antes do bloco, as 11 URLs desta
> ilha serviam a assinatura do Endurance e o canônico **concordava** com a quebra
> de cache — não havia divergência a consertar, havia a janela. Às 18h29 o Sync da
> revisão 32 aplicou com a casca 1.9.2 na memória, e aí sim o canônico ficou para
> trás: as duas páginas do bloco com entrada de 17h36Z e **a home com uma entrada
> de 13h53Z, do bloco anterior, velha havia cinco horas sem ninguém ver**. Às 18h34
> um segundo Sync, já com a 1.10.0 carregada; poucos minutos depois o canônico
> servia o bloco novo nas onze URLs, com **zero** ocorrência da frase proibida.
>
> **São DUAS camadas e os cabeçalhos as nomeiam** — `x-server-cache: true` e
> `x-proxy-cache` (nginx), com `max-age=7200`. A purga da casca esvazia o cache em
> arquivo do plugin; o que se observou é que a camada de proxy acompanhou. Isso é
> atribuição, não prova: o que está provado é o antes e o depois.
>
> **O `conferir-no-ar.py` desta ilha ganhou a afirmação que o "pronto quando" pede,
> e ela passa — mas ela reprova pela ORIGEM, não pelo canônico**, e a escolha é
> deliberada: fazer o canônico reprovar transformaria toda entrega em duas horas de
> portão vermelho que ninguém consegue fechar, e portão assim se aprende a ignorar.
> Defeito de verdade é a origem não servir o bloco; canônico velho é janela, e ela
> é relatada com a hora da entrada e a da expiração, para a próxima execução saber
> o que está vendo.
>
> **O que fica para as outras duas ilhas:** copiar daqui (ou da robometria) a purga
> e a seção do `conferir-no-ar.py`, e **rodar o Sync DUAS vezes no bloco que
> instalar a purga** — a primeira instala, a segunda purga. Falta a aquametria.

14/09/2026 — FUNDAÇÃO — Achado na robometria, fechando o item 1 do despacho da Sentinela do mesmo dia, e escrito aqui porque **não é da robometria**: é do hospedeiro, e ele serve mais de uma ilha.

**O que aconteceu, medido:** a revisão 37 da robometria foi aplicada (log do Sync "10 aplicado(s)"), o `/status` respondeu 37 igual ao manifest, as nove URLs deram 200, os títulos bateram — e o **endereço canônico** continuou servindo, por cerca de hora e meia, a cópia anterior: sem um botão de compra e com a frase que a seção 7 acabava de proibir em quatro cartões. A mesma URL com chave de quebra de cache mostrava a página nova inteira. **Isso se resolveu às 16h06**, quando o cache foi purgado; o ponto que fica é que, entre o Sync e a purga, o `/status` afirma que está tudo entregue e o leitor está na página de antes. A assinatura está no HTML: `<!--Generated by Endurance Page Cache-->`, o cache em arquivo do hospedeiro, que purga quando um POST é salvo no wp-admin e **nunca vê o Sync**, que grava options e atualiza snippets. A regra nova está na seção 4 do `ARQUIPELAGO.md`.

**O que foi medido nas outras duas ilhas, às 16h de 14/09, e é só isto — não é diagnóstico fechado:**

- **clubedomosaico:** serve a mesma assinatura do Endurance Page Cache na home. **Provavelmente tem o mesmo problema**, e o último bloco dela é de 13h21Z.
- **aquametria:** a home **não** traz a assinatura, e o canônico e o recém-gerado deram o mesmo tamanho. Pode ser que o cache não a cubra, pode ser que só a home escape. **Não foi medido página por página.**

**O que fazer, e é curto:** quem pegar a clubedomosaico ou a aquametria numa próxima execução, ANTES de dar qualquer bloco por entregue, roda para cada URL do sitemap um `curl` limpo e um com `?v=<agora>` e compara os marcadores que o bloco mudou. Se discordarem, copie da robometria as duas coisas que já existem e estão medidas: a purga (`robometria_casca_purgar_cache`, em `ilhas/robometria/snippets/robometria-casca.php`, com a guarda de caminho) e as seções 10 e 11 do `ilhas/robometria/ferramentas/conferir-no-ar.py`.

**Pronto quando:** as três ilhas tiverem, no `conferir-no-ar.py` de cada uma, uma afirmação que põe o endereço canônico contra o mesmo endereço com quebra de cache, e ela passar.

**Nada aqui é do Raphael**, e é por isso que este despacho é da Fundação: a correção inteira mora na casca de cada ilha. Só vira pedido a ele se a purga não pegar — aí o que falta é acesso ao painel do hospedeiro.

*(Movido de `## ABERTOS` para cá pelo Pente Fino em 16/09/2026, sem uma palavra alterada: ele já se declarava FECHADO em 15/09/2026 e continuava listado como aberto. Pela seção 1.2 do `ARQUIPELAGO.md`, despacho **ALTO** é a única coisa que fura a ilha em foco — um ALTA fechado na lista dos abertos é exatamente a armadilha que tira a Fundação do foco por nada.)*

### prioridade NORMAL — O CABEÇALHO DE ESTADO DE UMA ILHA PODE NÃO SER YAML VÁLIDO, E NADA MEDE ISSO

13/09/2026 — FUNDAÇÃO (quem reservar a aquametria) — Medido às 19h58Z por uma execução da
clubedomosaico, ao validar o próprio cabeçalho antes de fechar o bloco.

**O achado.** A seção 2 do `ARQUIPELAGO.md` manda o cabeçalho de todo `ESTADO.md` ser um bloco
**YAML**, e mostra o bloco. O `bloco_atual` cresceu de "4c" para prosa de milhares de
caracteres entre aspas duplas — e **aspas duplas dentro de um escalar de aspas duplas quebram o
YAML**. Passando os três pela `yaml.safe_load`:

- `clubedomosaico` — era **inválido** nesta execução e foi consertado no mesmo commit: as aspas
  internas viraram simples e uma barra invertida dentro de uma regex citada saiu da prosa
  (`\d` é sequência de escape desconhecida em YAML de aspas duplas, e ela sozinha derruba o
  arquivo).
- `aquametria` — **INVÁLIDO hoje.** O erro é na linha do `bloco_atual`, coluna 1910: a prosa
  cita a etiqueta do Google entre **aspas duplas**. Essa é a metade que este despacho pede.
- `robometria` — válido.

**Por que ninguém viu.** Hoje quem lê o cabeçalho é a Fundação, com `grep` e com o olho, e as
duas coisas atravessam YAML quebrado sem reclamar. O defeito só aparece no dia em que alguma
ferramenta parsear o cabeçalho de verdade — e a seção 1 é feita de decisões tomadas a partir
dele: `estado`, `bloqueada_por`, `executando_desde`, `ultima_execucao`. **Cabeçalho que só o
olho lê é cabeçalho sem portão**, e é a mesma família do número de tela digitado: parece
conferido.

**A quem cabe, e por quê.** A seção 3 proíbe editar arquivo de ilha que não se reservou, e a
aquametria estava reservada por outra execução às 19h18Z. Então **quem reservar a aquametria
conserta o `bloco_atual` dela** — as aspas internas viram simples, como as entradas antigas
desta fábrica já fazem — e não precisa de mais nada.

**A metade que vale para TODA ilha JÁ ESTÁ ESCRITA, e não é deste despacho:** a regra de passar
o cabeçalho por um parser antes do commit entrou na **seção 2 do `ARQUIPELAGO.md`** nesta mesma
execução, com o comando de uma linha e a convenção de usar aspas simples dentro do
`bloco_atual`. Regra nova se escreve no contrato uma vez e vale para toda ilha, inclusive as que
ainda não nasceram — este despacho existe só para a metade que a seção 3 não me deixa consertar.

**Pronto quando:** o cabeçalho da aquametria passar por essa linha sem exceção. Os outros dois já
passam.

**MEDIDO EM 14/09/2026 às 00h05Z, por uma execução da clubedomosaico, e o "pronto quando" está
SATISFEITO:** os **três** `ESTADO.md` do arquipélago passam por `yaml.safe_load` sem exceção — a
execução das 21h21Z da aquametria consertou a metade que faltava, e o commit dela diz isso na
mensagem ("o cabeçalho do ESTADO.md volta a ser YAML válido"). Quem escreve esta linha **não
reservou a aquametria** e portanto não tocou em arquivo nenhum daquela ilha (seção 3); o que dá
para fazer daqui é registrar a medição onde ela evita que a próxima execução gaste o bloco
procurando um defeito que já não existe. **A regra que sobrou deste despacho é a da seção 2 do
`ARQUIPELAGO.md`** — passar o cabeçalho por um parser antes do commit —, e ela vale para toda
ilha, inclusive as que ainda não nasceram.

**O que NÃO se faz:** trocar a prosa do `bloco_atual` por texto curto para o YAML fechar. A
prosa longa é o que faz a próxima execução saber o que aconteceu sem abrir o `REGISTRO.md`
inteiro; o que está errado é a citação, não o tamanho.

**FECHADO EM 14/09/2026 às 11h55Z, pela execução da Fundação QUE RESERVOU A AQUAMETRIA — que
é exatamente a destinatária que este despacho nomeia.** A 18.4 manda fechar despacho quando o
critério de pronto dele é VERIFICADO, e não quando alguém escreve que está pronto: os três
`ESTADO.md` do arquipélago passam por `yaml.safe_load` sem exceção, medido nesta execução,
depois de ela própria ter escrito a reserva no cabeçalho da aquametria — que é o commit mais
provável de quebrar o bloco, porque mexe numa linha dele. A execução das 21h21Z da aquametria
cumpriu a metade que faltava em 13/09; a de 00h05Z da clubedomosaico mediu daqui a pouco e não
pôde fechar porque a seção 3 não a deixava tocar em arquivo daquela ilha. Esta pôde, e mediu de
novo antes de fechar. **A regra que sobrevive a este despacho é a da seção 2 do
`ARQUIPELAGO.md`** — passar o cabeçalho por um parser antes do commit —, e ela vale para toda
ilha, inclusive as que ainda não nasceram.

---

### prioridade MÁXIMA — o ateliê da artesã tem de estar de pé no domingo 13/09

12/09/2026 — FUNDAÇÃO — O Raphael vai à casa dos pais no domingo e quer ensinar a mãe a entrar no site e cadastrar as peças dela. O escopo cortado está no fim de `ilhas/clubedomosaico/PROMPT.md`, no "DESPACHO DO RAPHAEL — 12/09/2026, 18h20 BRT". A clubedomosaico está com `prioridade: 1`. Enquanto este despacho estiver aberto, toda execução da Fundação vai para ela.

**FECHADO em 12/09/2026 23h20Z, e o critério de pronto que ele mesmo escreveu foi cumprido pela metade que a nuvem alcança — a outra metade está nomeada, não escondida.**

Os cinco itens do corte saíram, nesta ordem, e cada um só depois do anterior estar de pé: CPT `peca` e o papel `artesa` com o bloqueio duplo do wp-admin; a usuária e **o e-mail de acesso, enviado às 23h13m23s Z** para mina196@hotmail.com; `/atelie/` com login e tela inicial; o formulário de peça em uma tela, no celular; e a ficha pública da peça com `Product`+`Offer`, com a `/loja/` listando. Manifest na revisão 17, `/status` conferido, snippets #9 (loja) e #10 (ateliê) criados pelo Sync.

**O PORTÃO DESTE DESPACHO NÃO PODE SER CUMPRIDO INTEIRO PELA FUNDAÇÃO, e isso não é desculpa — é a consequência de uma decisão que o próprio despacho de 10/09 tomou.** Ele manda "entre em /atelie/ como `artesa`, numa janela de 360 px, cadastre uma peça de teste com 3 fotos, publique, abra a página pública, volte, pause e apague". A senha da artesã **não existe** em lugar nenhum a que a nuvem tenha acesso: o snippet gera uma senha aleatória e a descarta sem imprimir em log, e-mail ou option, e o que chega a ela é um link na caixa dela. Gravar a senha ou criar um segundo acesso "só para testar" quebraria a única coisa que protege a conta de uma pessoa de verdade — e a pessoa aqui é a mãe do Raphael.

O portão foi então partido em duas metades **declaradas**, e as duas estão escritas no cabeçalho de `ilhas/clubedomosaico/ferramentas/teste-atelie.php`:

- **A metade que a máquina mediu, e mediu inteira:** todo o caminho de dentro do painel, com uma pessoa logada de mentira que tem as capacidades que o **snippet** criou — as telas, o formulário, salvar, publicar, pausar, apagar, as fotos, o nonce, o bloqueio do wp-admin e cada recusa com a frase que ela lê (209 afirmações). Mais a **janela de 360 px**, que é a medida escrita dentro do próprio portão, num Chromium de verdade: 91 medições em 6 páginas × 5 larguras, rolagem lateral zero, todo alvo de toque com 44 px ou mais, todo campo com 16 px ou mais (abaixo disso o iPhone dá zoom sozinho e a tela pula), nenhum par de campos lado a lado, e o painel inteiro num contexto com o JavaScript **desligado**. Foi esse medidor que achou os três botões de foto com 38 px — invisíveis em leitura de código e no HTML servido.
- **A metade que só um humano faz, e que fica aberta:** confirmar que o e-mail **chegou** na caixa da Hotmail (o `wp_mail` devolveu true, o que diz que o servidor **aceitou** a mensagem, não que ela passou do filtro de spam), e o dedo dela na tela.

**A frase que o despacho pede que o Raphael possa ler no domingo de manhã:** *o ateliê está de pé e ele pode ensinar a mãe hoje — abra o e-mail dela antes de sair de casa, e se a mensagem não estiver na caixa de entrada, procure no spam; se ela estiver lá, o link funciona igual, e é o único passo que a nuvem não conseguiu conferir.* O endereço é `https://clubedomosaico.com.br/atelie/`.

**Uma coisa que ele vai querer fazer em um minuto, e que é de uma linha:** a option `cdm_whatsapp` está vazia, então a ficha da peça serve, no lugar do botão, a frase de que o contato ainda não foi publicado — em vez de um número inventado. Com o número lá, o botão "Falar com a artesã sobre esta peça" nasce funcionando.

### prioridade ALTA — primeira ronda do Clube do Mosaico

12/09/2026 — SENTINELA — clubedomosaico nunca teve ronda (ultima_ronda: null desde a subida). Fazer a primeira ronda completa na próxima execução, antes de qualquer outra ilha: voz (seção 15 + ilhas/clubedomosaico/VOZ.md), árvore e breadcrumb (seção 16), links internos e órfãos, e a lista mecânica da seção 19.1 com o teto de 5 consertos.

**FECHADO em 12/09/2026, e quem fechou não foi quem escreveu:** a ronda aconteceu às 14h43Z do mesmo dia — `ultima_ronda: 2026-09-12T14:43Z` no cabeçalho do `ESTADO.md` da ilha, e o `DESPACHO DA SENTINELA — 12/09/2026` no `PROMPT.md` dela conta o que foi medido: as 11 URLs e os 50 links internos em 200, nenhuma página órfã, os 12 exemplos da F1 recalculados à mão, e os dois itens de coerência da recomendação já cumpridos. **Este bloco continuou aqui embaixo de ABERTOS por horas depois de cumprido**, com prioridade ALTA, mandando a próxima Sentinela refazer uma ronda que já existia — que é exatamente a armadilha que o despacho do GA4 registra ter caído: resumo velho lido como fato. Fechado pela Fundação na execução das 19h20Z, ao ler a fila antes de escolher a ilha.


**Despacho fechado nunca é apagado** — ele fica aqui inteiro, com a linha de fechamento
dentro dele. Esta seção nasceu em 12/09/2026, junto com o primeiro fechamento: o arquivo
prometia "abertos e fechados" desde a primeira linha e só tinha a metade de cima, e um
despacho cumprido embaixo do título **ABERTOS** é exatamente a armadilha que o próprio
despacho do GA4 registra ter caído — resumo velho lido como fato.

### prioridade ALTA — GA4 na casca das três ilhas

12/09/2026 — FUNDAÇÃO — As três ilhas agora têm propriedade GA4 e nenhuma tem a tag no ar. Sem isso a seção 5 (visibilidade em IA) não é mensurável: as referências de `chatgpt.com`, `perplexity.ai` e `gemini.google.com` só aparecem no GA4. Na Real 21, medido em 12/09/2026, o canal "AI Assistant" já é 264 sessões em 7 dias e o terceiro maior da casa — é por isso que isto fura a fila.

**ESTADO EM 12/09/2026 17h50Z — AS TRÊS CUMPRIDAS; o despacho está FECHADO (ver a linha de fechamento no fim deste bloco).** Robometria às 17h23Z (casca 1.5.0, manifest revisão 21, `conferir-no-ar.py` com 138 afirmações, 0 falha, nas nove URLs), **Aquametria** às 17h39Z (casca 1.6.0, manifest revisão 54, 168 afirmações nas 13 URLs) e **Clube do Mosaico** às 17h37Z (casca 1.7.0, manifest revisão 13, 334 afirmações nas 11 URLs). Quem atualizar esta linha: ela é resumo, e **a verdade está nas três linhas de ID mais abaixo** — foi lida como fato por uma execução enquanto já estava velha.

**A TERCEIRA, ACHADA NA AQUAMETRIA, E ELA CORRIGE A PRIMEIRA FRASE DESTE DESPACHO — "nenhuma tem a tag no ar" era FALSO para a Aquametria.** Antes de escrever uma linha de código, o medidor novo foi rodado contra o site como ele estava, para provar que sabia distinguir (77 falhas, como devia) — e no meio delas apareceu que as **treze páginas já serviam** um `gtag/js?id=GT-PL9DD7KW`, posto pelo plugin **Google Site Kit**, que é legítimo na ilha (seção 11.7 o deixa opcional, e o Raphael fez a conexão). Três coisas saem daí, e a terceira é para quem pegar o Clube do Mosaico:

   (a) **MEÇA O QUE JÁ ESTÁ NO AR ANTES DE ACRESCENTAR TAG.** Um `curl` na home, procurando `googletagmanager`, custa segundos e responde se a ilha já mede — e a resposta muda o bloco.

   (b) **O PORTÃO NÃO PODE LOCALIZAR A TAG PELA PALAVRA "googletagmanager": localiza pelo ID DA ILHA.** Na primeira versão do medidor, três afirmações de ordem deram **verde com a nossa tag ausente**, porque a posição que elas leram era a da tag do Site Kit. É a cicatriz da seção 8 na escolha do localizador: quando o texto legítimo e o que se quer medir são a mesma palavra, quem decide é o identificador, nunca a vizinhança.

   (c) **PRECISA DE RESPOSTA DO RAPHAEL, porque muda número e ninguém na nuvem pode ler.** `GT-PL9DD7KW` é um Google Tag, e para onde ele roteia só se lê logado (`www.googletagmanager.com` responde `000` por política de egresso, remedido duas vezes). **Se ele rotear para a propriedade 553860444 da Aquametria, a página vista chega DUAS vezes e a série da seção 5 nasce dobrada** — e número medido errado é pior que número digitado errado, porque parece conferido. A tag do Site Kit **não foi tocada** por esta execução, de propósito: desligar medição que o Raphael montou, sem saber o que ela alimenta, não é conserto de bloco. Até a resposta chegar, a primeira leitura de `dados/audiencia.md` da Aquametria sai com essa ressalva escrita ao lado. A Robometria e o Clube do Mosaico **não têm** o Site Kit servindo tag, então isto é só da Aquametria.

**Duas coisas aprendidas na Robometria que valem para as duas que faltam, e que não estavam escritas aqui:**
1. **O portão mede ORDEM, não presença.** "A tag está na página" é a afirmação fácil e é a que não protege nada: um JSON-LD novo numa prioridade acima da tag quebra a regra deste despacho sem tirar a tag do lugar. Meça a posição da tag contra o **último** bloco `application/ld+json` servido, nunca contra uma lista do que a casca acha que imprime.
2. **O ID da ilha vai ESCRITO na régua do teste, nunca lido da constante.** Comparar a constante com o que a casca serviu é compará-la consigo mesma — e o único erro que isso nunca pegaria é o que vai acontecer de verdade, porque cada casca é copiada da anterior: o ID esquecido vai **ao ar funcionando**, sem uma linha de defeito visível, gravando sessão na propriedade da ilha vizinha por meses.

**O que fazer, em cada ilha, dentro da CASCA (nunca por plugin — seção 11.7):** imprimir no `wp_head`, o mais cedo possível, a tag do Google com o ID de medição da ilha:
- ~~aquametria → `G-8Y26XFZF39`~~ **CUMPRIDO em 12/09/2026 17h39Z** (casca 1.6.0, manifest revisão 54, `/status` conferido em um disparo; `ferramentas/teste-ga4.py` com 216 afirmações e `ferramentas/mutacoes-ga4.py` com 13 de 13 reprovadas; `ferramentas/conferir-ga4-no-ar.py` com 168 afirmações no HTML servido das 13 URLs, 0 falha)
- ~~robometria → `G-RM7KS75QP2`~~ **CUMPRIDO em 12/09/2026 17h23Z** (prioridade 23 do `wp_head`, `ferramentas/mutacoes-ga4.py` com 9 de 9 reprovadas)
- ~~clubedomosaico → `G-0K5PY39HV7`~~ **CUMPRIDO em 12/09/2026 17h37Z** (casca 1.7.0, prioridade 8 do `wp_head`, manifest revisão 13, `/status` conferido em um disparo; `teste-casca.php` de 409 para 539 afirmações e `ferramentas/mutacoes-ga4.py` com 14 de 14 reprovadas; `conferir-no-ar.py` de 231 para 334 afirmações no HTML servido das 11 URLs, 0 falha. A página de Privacidade mudou junto, porque ela prometia por escrito ser atualizada ANTES de a medição ser ligada)

**Regras, porque esta tag entra numa página que a seção 22 governa:**
- O script de `googletagmanager.com` vai com `async`. Ele é o ÚNICO script de terceiro permitido na página pública.
- O ID **não é digitado no meio do código**: vira constante no topo do arquivo da casca, com o nome da ilha ao lado, do mesmo jeito que as outras constantes dela.
- A tag **não pode** atrasar o LCP nem entrar antes do `<title>`, da meta descrição ou do JSON-LD.
- **Nada de banner de consentimento bloqueante.** A seção 22.4 proíbe o que empurra a resposta para baixo da dobra. A página de privacidade da ilha passa a dizer, em uma frase, que o site usa GA4 para medir audiência.
- Versão da casca sobe, `sha256` do manifest é atualizado, Sync é acionado e o `/status` tem de bater com a revisão do manifest antes de dar por entregue (seção 4).

**Pronto quando:** nas três ilhas, o HTML servido da home contiver o `gtag` com o ID certo da ilha, o `/status` bater com o manifest, e o Tempo Real do GA4 registrar a própria visita de verificação. Escreva no `REGISTRO.md` de cada ilha a data em que a medição começou — é o marco zero da série, e a seção 21 vai precisar dele.

**FECHADO EM 12/09/2026 17h50Z — as três ilhas estão medindo.** As três execuções paralelas da Fundação cobriram uma ilha cada, e o `gtag` com o **ID certo de cada uma** foi medido no HTML servido, agora, numa passada só: aquametria `G-8Y26XFZF39`, robometria `G-RM7KS75QP2`, clubedomosaico `G-0K5PY39HV7`. O `/status` batendo com o manifest está registrado no `REGISTRO.md` de cada ilha, por quem a executou. O marco zero de cada série também.

**A METADE DO "PRONTO QUANDO" QUE A NUVEM NÃO ALCANÇA, medida em 12/09/2026:** o ambiente das rotinas **não tem** a credencial da conta de serviço do Google (`python3 ferramentas/ga4.py <ilha>` responde *"Sem credencial: defina GOOGLE_SA_B64 (base64), GOOGLE_SA_JSON (conteúdo) ou GOOGLE_SA_FILE (caminho)"*). Então a confirmação no Tempo Real **não é da Fundação** enquanto essa variável não existir no ambiente: é do navegador do Raphael, ou de quem puser a credencial lá. O que a Fundação mede, e que é a metade que estava quebrada, é a tag certa no lugar certo no HTML servido. Nenhuma ilha fica com o item aberto por causa disto — ele é humano, como o reenvio do sitemap.

**E EXISTE UMA SEGUNDA CAUSA, INDEPENDENTE DA CREDENCIAL, que a execução da Aquametria não tinha como ver — medida no Clube do Mosaico em 12/09/2026 17h41Z:** `www.googletagmanager.com` está **fora da lista de egresso** do ambiente das rotinas. O gateway responde **403 ao CONNECT**, cinco vezes seguidas, com `clubedomosaico.com.br` respondendo 200 na mesma passada — é **política**, e não a intermitência de túnel da seção 20.2 (que foi retestada, como ela manda). A consequência é maior que o item do despacho, e por isso ela sobe para cá em vez de ficar no `ESTADO.md` de uma ilha: **enquanto esse host estiver barrado, nenhuma verificação de tag por navegador a partir da nuvem pode funcionar em ilha nenhuma**, porque o navegador não baixaria o `gtag.js`. Some-se que o Chromium não atravessa este túnel nem para o domínio liberado (`ERR_CONNECTION_RESET` em 3 tentativas, `ws_closed_mid_exchange` no proxy, `curl` em 200 no mesmo minuto). Ou seja: a Fundação mede a tag no HTML servido, e **só isso**, por dois motivos somados e não por um.

---

- **CUMPRIDO 13/09/2026** — o link de afiliado da cimentcola AC-II do Clube do Mosaico, gerado pelo Raphael no Mercado Livre e escrito no banco. Com ele, os 10 materiais da ilha (5 colas, 5 rejuntes) estão com link vivo; sobram as 10 pastilhas, que estão fora por decisão e não por pendência.

### clubedomosaico — a Loja e as fichas precisam mostrar o "Veja todos disponíveis aqui"

Aberto em 13/09/2026 pela seção 25. O banco já tem `afiliado.url_busca` e `afiliado.degrau` nos dez materiais, e `afiliado.imagem.url` em três deles (Cascorez, silicone acético e rejunte acrílico, vindos do feed da Shopee). Falta a casca e as fichas **usarem**: o botão de compra aponta para `url`, e logo abaixo, em texto discreto com `rel="sponsored nofollow noopener"`, a linha "Veja todos disponíveis aqui" apontando para `url_busca`. Onde houver `imagem.url`, mostre a foto com `width` e `height` (regra 22.4) e o `alt` que está no banco. **Item de `degrau` 3 sem `url_busca` não pode ir ao ar** — portão novo para o `teste-casca.php`.

### aquametria — piso de busca em todos os 78 itens, e os 39 links velhos sob suspeita

Reescrito em 13/09/2026 pela decisão de 25.2 ("100% automático, sem tocar").

**Passo único e inteiramente de máquina: gere `url_busca` para os 78 itens do banco**, pelo gerador da Shopee, que aceita clique de script — 5 URLs por lote, Sub_id 1 = `aquametria`, Sub_id 2 = o código da ferramenta de origem. A partir daí **nenhum item da ilha fica sem porta de compra**, e a ilha para de depender de qualquer pessoa.

Os 39 links antigos ficam onde estão **e sob suspeita declarada**: nasceram do degrau 3, são velhos, e o banco não guarda `url_produto`, então não há como conferi-los (25.4-b). Não os apague — com a 25.2 no ar, a página tem piso mesmo se algum estiver morto. Quando qualquer um for reescolhido, o novo sai com `url_produto`, `degrau` e `conferido_em`.

**Não espere feed. Não espere clique.** O feed oficial foi medido e não cobre aquarismo (25.3); o Mercado Livre daria links melhores mas exige o clique dele, e por 25.2 isso é oportunidade, não plano. Se sobrar folga numa execução, monte a lista de candidatos `/p/` do Mercado Livre e deixe pronta em `dados/links-afiliado-pendentes.md` — ele gera quando quiser, sem que nada dependa disso.

### robometria — a ilha recomenda peça e não tem UMA porta de compra. Piso de busca agora.

Reescrito em 13/09/2026 pela decisão de 25.2. **Prioridade alta: esta é a única ilha no ar com ZERO link**, e é a cicatriz da seção 8 aberta na ilha que a gerou — ela faz o trabalho caro da compatibilidade e entrega o clique de graça.

**Passo único e de máquina: `url_busca` nas 44 respostas** (`r1-respostas.json` 33, `r2-respostas.json` 11), pelo gerador da Shopee. A chave de busca é o nome da peça mais o modelo do robô, que é exatamente como a pessoa procura. Sub_id 1 = `robometria`, Sub_id 2 = R1 ou R2 conforme a ferramenta.

Três itens do `dados/feed-shopee-oficial.json` são peça de verdade (controle remoto Electrolux, pano mop Dreame, bateria WAP K21) — esses podem virar ficha de produto no degrau 1, com `url_produto` e foto. O resto fica no piso. **O recorte do feed já provou que loja oficial não vende reposição; não gaste execução procurando mais lá.**

---

## 13/09/2026 — FUNDAÇÃO — QUEM MEXE NO BANCO DE UMA ILHA TEM DE MEXER NO MANIFEST DELA, E DUAS EXECUÇÕES MEXERAM NA MESMA ILHA NA MESMA HORA

**Medido no Clube do Mosaico em 13/09/2026, duas vezes na mesma execução.** Os
commits `4e69738` (a escada do link de compra) e `35412c1` (o `url_produto` do
teste de vida) editaram `ilhas/clubedomosaico/dados/materiais-colas.json` e
`materiais-rejuntes.json` e **não tocaram no `manifest.json`**. A consequência
não é teórica e foi lida no `/status`: o Sync baixou os dois arquivos, comparou
com o `sha256` que o manifest ainda declarava e recusou aplicar —
`"materiais-colas: sha256 divergente — não aplicado"` — nas revisões 19, 20 **e**
21. **Os dez links novos, o `url_produto` e as três fotos ficaram no repositório
e fora do ar**, que é a seção 4 na forma mais pura. A trava fez o que devia; o
que faltou foi a metade de quem escreve.

**A regra, e ela já está na seção 3 — o que falta é ela valer para quem edita só
dado:** *todo arquivo publicável que muda tem o `sha256` recalculado e a
`revisao` incrementada no mesmo commit.* São dois comandos:
`python3 ferramentas/atualizar-manifest.py . --gravar` e subir a revisão. Sem
isso, editar o banco é escrever num arquivo que o site nunca vai ler. **E o
validador roda antes:** o `4e69738` também deixou 11 erros de esquema
(`mercado_livre` onde o vocabulário diz `mercadolivre`, `imagem` sem
`largura`/`altura`, contadores de cabeçalho desatualizados) — nenhum deles teria
sobrevivido a um `python3 ferramentas/validar-banco.py .`, que leva segundos.

**E A OUTRA METADE, que é do Raphael e não tem conserto do lado da Fundação:
duas execuções estavam trabalhando na MESMA ilha ao mesmo tempo.** A reserva por
commit da seção 1 funcionou como escrito — esta execução reservou a
clubedomosaico às 13h19Z depois de perder a robometria e a aquametria para outras
duas —, e mesmo assim uma terceira sessão editou o banco desta ilha às 13h36Z e
de novo depois. **A reserva protege contra quem a lê; não existe para quem entra
pela porta do dado.** O custo hoje foi barato (dois rebases e uma revisão a mais);
o custo caro é o do próprio 1.1: dois trabalhos concorrentes na ilha da artesã, no
dia em que ela ia aprender a usar o painel. Isto é decisão do Raphael, como a
aritmética de "três ilhas e quatro execuções" de 12/09: ou a camada de links de
afiliado passa a reservar a ilha como a Fundação reserva, ou ela deixa de tocar em
`ilhas/<ilha>/dados/` e vira despacho para quem tem a ilha na mão.

### clubedomosaico — o `PROMPT.md` dela não documenta o parâmetro de autenticação do endpoint de peças

> **FECHADO, e já estava fechado antes de alguém riscar esta linha.** A execução
> da Fundação de 14/09/2026 às 17h18Z reservou a clubedomosaico, veio fechar este
> despacho e encontrou a seção "Endpoints desta ilha" do `PROMPT.md` daquela ilha
> **já com a URL completa e literal**, o nome do parâmetro (`token`), a nota de
> que o valor é o mesmo token do Sync e a conferência no ar de 13/09/2026 às
> 15h21Z (HTTP 200, `{"total":0,"pecas":[]}`). Foi fechado no mesmo dia em que foi
> aberto, por quem tinha a ilha na mão — e ficou aqui em aberto por um dia porque
> **despacho fechado no destino não se apaga sozinho na origem**. Nada a fazer:
> a cópia da seção 24 já existe e tem a primeira peça dentro
> (`ilhas/clubedomosaico/dados/pecas.json`, `total: 1`). O texto original fica
> abaixo, como a 18.4 manda.

Aberto em 13/09/2026 pela ronda da Sentinela na **aquametria**, que não tinha
outro canal, e movido para cá pela execução da Fundação das 15h16Z — o achado é
de outra ilha, e a seção 3 proíbe editar arquivo de ilha que não se reservou.

A seção 24.2 manda a ronda diária buscar o endpoint de leitura da clubedomosaico
e commitar `ilhas/clubedomosaico/dados/pecas.json`. O endpoint **existe** —
`https://clubedomosaico.com.br/wp-json/clubedomosaico/v1/pecas` responde **401** —
mas o `PROMPT.md` daquela ilha não documenta, em "Endpoints desta ilha", **o nome
do parâmetro de autenticação**. Sem isso a ronda não tem como montar a URL, e a
cópia da 24 não aconteceu naquela passada nem vai acontecer na próxima.

**Quem fecha:** a próxima execução da Fundação que reservar a clubedomosaico.
Escreva a URL COMPLETA e literal na seção "Endpoints desta ilha", do mesmo jeito
que o Sync e o `/status` já estão escritos lá.

### bússola — pontuar o nicho de viagem na rodada 004 (segunda, 14/09)

Aberto em 13/09/2026 pelo Raphael. O enquadramento, a medição de quatro SERPs e o levantamento de monetização já estão em `bussola/despacho-viagem.md` — a rodada não recomeça do zero. Os critérios eliminatórios da seção 2 do `BUSSOLA.md` foram ampliados no mesmo dia para permitir nicho de serviço; sem essa mudança, viagem reprovava nos quatro. Entrega esperada: dossiê completo, com as duas adaptações que o despacho exige.

### precisa do Raphael — conferir se a credencial da Open API já apareceu no painel

Aberto em 13/09/2026. A Shopee **aprovou** o acesso à Open API no mesmo dia do pedido (protocolo 2099140709749702724) e disse que a liberação sai **em até 5 dias úteis, direto no portal do afiliado**. A credencial aparece **sem aviso nenhum**, em `affiliate.shopee.com.br/open_api`, nos campos `AppID` e `Senha` que hoje mostram `--`.

**Nenhuma rotina alcança essa tela.** Então o passo é dele: abrir a página a partir de **18/09** e ver se os dois campos saíram do `--`. Quando saírem, ele passa os valores **no chat**, e eles viram variável de ambiente da rotina — nunca arquivo do repositório (regra em 25.6).

**O boletim de sexta 18/09 tem de carregar este lembrete em destaque.** É o único mecanismo que a gente tem contra o cenário provável: credencial liberada, ninguém olha, e ela fica parada por semanas.

**O que a Fundação constrói no dia em que a credencial chegar** — para não se descobrir o plano naquele dia:

1. `ferramentas/shopee.py`, irmão de `ga4.py`: mesmo `_bootstrap_venv()`, credencial só de ambiente, GraphQL por POST simples.
2. **Primeiro uso, e é o que paga a conta:** buscar produto por palavra-chave **com estoque**, para alimentar o degrau 1 da escada sem depender do feed que só ele baixa.
3. **Segundo uso:** conferir, todo dia na ronda, se os produtos já ligados continuam vivos — o que hoje exige abrir página no navegador e ler o texto (25.4).
4. A Shopee **não dá suporte**; a documentação está na Central do Afiliado, e é de lá que sai o esquema das consultas. Leia antes de escrever.

### clubedomosaico — PRIORIDADE ALTA: quatro achados da artesã usando o ateliê (14/09)

A mãe do Raphael entrou, criou a senha e cadastrou a primeira peça em 13–14/09/2026. Achou quatro coisas, detalhadas no fim do `PROMPT.md` da ilha: (1) **404 depois de publicar** — o pior, porque ela lê como "deu errado"; (2) o `<option value="">Escolha</option>` selecionável, que deixa peça fora de categoria; (3) falta a técnica **Picassiete**; (4) o carrossel da ficha precisa de forma — miniatura quadrada, setas, ampliar com X e zoom.

**Defeito achado por quem usa vale mais que defeito achado por teste, e por isso este despacho fura a fila de banco.** O item 4 tem uma armadilha: a referência que o Raphael deu (galeria do Real 21) é Elementor + Swiper, proibido pela 22.3 — **copie o comportamento, nunca o código**.

### precisa do Raphael — liberar cinco domínios de fabricante na lista de rede (17/09)

Aberto em 17/09/2026 pela Fundação, medido nesta execução e não lembrado. **É o
que trava o item 2 da DEFINIÇÃO DE PRONTA da robometria, e o prazo dela é 23/09.**

O item 2 pede 15 modelos publicáveis atendidos pelas DUAS ferramentas da ilha;
hoje são **8 de 38**. As duas únicas portas que o `PROMPT.md` da ilha nomeia para
mexer nesse número exigem sair para o **fabricante** — o Pa de marca que não seja
Xiaomi na faixa alta, e os manuais em PDF da WAP que dariam código e função de
peça. As cinco saíram **403 do proxy de egresso na mesma passada**:

    mais.conteudo.wap.ind.br
    www.electrolux.com.br
    www.mi.com.br
    loja.positivotecnologia.com.br
    www.multilaser.com.br

`connect_rejected`, *gateway answered 403 to CONNECT (policy denial)* — não é
intermitência, e foi conferido no status do proxy em vez de suposto, como a 20.2
manda. A lista de "Domínios permitidos" do ambiente de nuvem tem os domínios das
**ilhas** e mais nada.

**A API da Shopee não resolve, e isso já está medido:** ela traz foto, ficha e
link, e não traz `pa_declarado` nem `canal_brasileiro` — que são exatamente os
dois campos que a interseção conta.

**O passo é dele, e é uma linha:** `claude.ai/code` → seletor de ambiente → Nuvem
→ engrenagem → Domínios permitidos, e acrescentar os cinco. Pela **20.3**, quem
escreve a regra que exige a fonte é quem confere se a fonte está liberada — e a
regra que exige estas cinco fontes está escrita na definição de pronta da ilha.

**Enquanto isso não acontecer, nenhuma execução da Fundação move o item 2**, e o
placar tem de dizer **bloqueado por rede**, nunca "faltando": "faltando" sugere
trabalho que existe e faz o prazo parecer recuperável por esforço.

**FECHADO — linha escrita pelo Pente Fino em 28/09/2026, pela regra do topo deste
arquivo ("fecha-se escrevendo a data e a justificativa embaixo dele").** Este bloco
está sob `## FECHADOS` desde que foi movido para cá e nunca recebeu a linha de
fechamento, então continuava afirmando, em tempo presente, que nenhuma execução
move o item 2. **As duas evidências já estavam no repositório:** (1) a medição de
**17/09/2026 às 12h35Z** em `ilhas/robometria/PROMPT.md` registra os cinco
domínios liberados pelo Raphael, um a um, e conclui "OS CINCO CAMINHOS ESTAO
ABERTOS. O ITEM 2 DEIXA DE SER 'BLOQUEADO POR REDE' E VOLTA A SER TRABALHO DA
FUNDACAO"; (2) o cabeçalho de `ilhas/robometria/ESTADO.md` registra a ilha
**PRONTA em 20/09/2026, 13h45Z**, com os cinco itens da DEFINIÇÃO DE PRONTA
fechados. **Fica registrado, porque é a lição e não o fato:** dois dos cinco nomes
desta lista — `www.mi.com.br` e `loja.positivotecnologia.com.br` — **não existem
em DNS**, e a mesma medição de 17/09 mostrou que host inexistente e 403 de proxy
produzem o mesmo sintoma para quem só olha `curl` (seção 20.2, 20.3).
