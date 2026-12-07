# PAINEL DO ARQUIPÉLAGO

**Instantâneo de 2026-12-07, 15h2xZ**, reescrito pela RONDA DIÁRIA TÉCNICA da **rodametria** (seção 23.1: quem escreve é a ronda, e ninguém mais). Pela 23.4, todo número aqui sai de arquivo do repositório ou de medição desta ronda; o que não foi medido hoje diz `não medido hoje` em vez de repetir número velho com cara de novo.

## Ilhas

| ilha | estado | prio | URLs / 40 | dias de índice (de 21) | ultima_execucao | ultima_ronda | piso | congelamento |
|---|---|---|---|---|---|---|---|---|
| **rodametria** | viva | 1 | **12** / 40 (medido FUNDO hoje: 12 de 12 em 200) | sem `primeira_indexacao` | 2026-12-07T13:17Z | **2026-12-07T15:19Z** (ronda técnica) | abaixo | nenhum — **ILHA EM FOCO TOTAL** desde 27/10 |
| robometria | viva | 1 | 14 / 40 (medido hoje: 14 de 14 em 200) | 87 (desde 2026-09-11) | 2026-11-20T11:09Z | 2026-12-02T20:05Z | abaixo | modo de medição (1.2-b.1) |
| aquametria | viva | 2 | 52 / 40 (medido hoje: 52 de 52 em 200) | 89 (desde 2026-09-09) | 2026-10-21T21:48Z | 2026-12-02T20:05Z | atingido | modo de medição (1.2-b.1) |
| clubedomosaico | nascendo | 1 | **105** no sitemap (medido hoje: **105 de 105 em 200**) — o cabeçalho dela diz `urls_publicadas: 44`, divergência aberta desde 28/10 | não medido hoje | 2026-11-12T10:46Z | 2026-12-02T20:05Z | atingido | **FORA DA FÁBRICA: Sync desligado desde 19/11, 18 dias** |
| ohmetria | nascendo | 1 | 0 / 40 | — | 2026-09-15T11:17Z | campo AUSENTE no cabeçalho | abaixo | sem site: não há o que rondar |
| jornadafly | nascendo | 1 | 0 / 40 | — | 2026-10-27T19:53Z | null (correto: sem site) | abaixo | sem site; egresso RECUSADO desde 19/10 |

**POR QUE A RODAMETRIA É A ILHA DESTA RONDA, e é a regra de dívida da seção 12 e não o foco:** ela foi a **única** que recebeu código novo desde a ronda anterior — a Fundação executou hoje às **13h17Z** e a revisão **184** desembarcou às **13h44Z**, com as 9 linhas da revisão dizendo `ok` uma por uma. As outras três no ar receberam hoje a varredura de HTTP, de portas, de `/status` e de `&#038;` dentro de `<script>`, mais a recontagem de link de entrada de miolo que estava aberta desde 30/11; `ultima_ronda` delas fica em 02/12 para a dívida escolher uma delas na próxima.

**AS QUATRO ILHAS NO AR RESPONDERAM HOJE, MEDIDO E NÃO SUPOSTO:** **183 URLs de sitemap, 183 em 200** com quebra de cache — rodametria 12/12, robometria 14/14, aquametria 52/52, clubedomosaico 105/105. **AS TRÊS PORTAS DA 29.2 ESTÃO VERDES NAS QUATRO** (`/wp-sitemap.xml` em `application/xml`, `/robots.txt` em `text/plain`, `/wp-json/` em `application/json`), com caminho virgem em **404 na página da própria ilha** nas quatro e **zero byte de HostGator**. **E zero `&#038;` dentro de `<script>` nas 183.**

**REVISÕES, as quatro casando com o `manifest.json`:** rodametria `/status` **184** = manifest **184**; robometria **98** = **98**; aquametria **138** = **138**; clubedomosaico **94** = **94** — e a da clubedomosaico casa porque o repositório dela também não anda: o último Sync dela é de **19/11 13h40Z**.

**NENHUMA QUEDA DE PORTA NOVA EM TRÊS DIAS, e isto é medição e não ausência de notícia.** Lido hoje em `/casca → porta → quedas`: rodametria `episodios_vistos: 3`, `reposicoes_da_cura: 3`, `leituras_nao_sei: 0`, último episódio **23/11 19h20Z**; robometria `episodios_vistos: 1`, `reposicoes_da_cura: 1`, `leituras_nao_sei: 0`, último episódio **01/12 04h51Z**. As duas com `tem_bloco_wordpress: true` e `cura_liberada_em_s: 0`. A clubedomosaico não ganhou linha de cura depois de **27/11 02h02Z**; **a aquametria não tem a cura carregada** e o `/casca` dela não serve o retrato, então "não caiu" nela segue sendo inferência das 52 URLs em 200, e virou item de despacho hoje. **A série do chamado na HostGator não ganhou linha nova hoje** — e a 29.5 continua proibindo tratar reparo como solução.

**O TESTE DE VIDA DA 25.4 NA ILHA DESTA RONDA: 14 FICHAS ABERTAS, 11 COM VEREDITO, AS 11 VIVAS, E O CAPTCHA FECHOU A JANELA DO DIA NA 14ª.** Feito no Chrome do Raphael, abrindo a `url_produto` crua e **nunca** o link de afiliado; a rota do contrato (`api/v4/pdp/get_pc`) segue recusada pelo classificador, pela sétima ronda seguida. **0 morta, 0 `Esgotado`, 0 `O produto não existe`, 0 `Não Listado`, 0 `de férias`, 0 intestável** — e **3 fichas SEM VEREDITO**, escritas como tal e não como aprovação, porque CAPTCHA é fim da medição do dia e não se resolve. As três buscas do piso responderam com **24, 34 e 29** cartões com preço. **E o preço: 11 de 11 fichas medidas casam com o banco NO CENTAVO**, com o banco regerado hoje — o que fecha, por medição, as quatro divergências que vinham de 30/11 e 02/12.

**O PISO DA 25.2 NA ILHA EM FOCO, CONTADO E NÃO ESTIMADO:** **84 itens publicados** no banco (33 em `bicicleta elétrica`, 50 em `patinete elétrico`, 1 em `moto elétrica`), **zero** sem `url_produto`, **zero** sem `url_afiliado`, e as três consultas com `url_busca` e `url_busca_produto` — **zero intestável e zero sem piso**. A conta do banco bate com a do ar, que serve **84 links de afiliado únicos** (50 na patinete, 33 na bicicleta, 1 na moto). `/veiculos/moto-eletrica/`, a página de 823 mil buscas/mês, segue com 1 anúncio que serve contra o piso de 3 da 30.2, na caixa de ausência honesta **e servindo o link de busca** com `rel="sponsored"` e nomeando as duas aposentadorias do dia: a **25.2-c está cumprida**, e esta é a quarta reconferência do conserto de 19/11.

**O QUE MAIS FOI MEDIDO NA ILHA DESTA RONDA E ESTÁ VERDE:** `conferir-no-ar.py` **APROVADO**; `conferir-institucional-no-ar.py` **261** afirmações, 0 falha; `conferir-produto-no-ar.py` **1.196** afirmações, 0 falha; `conferir-piso-no-navegador.mjs` **4 de 4** categorias com piso visível; `teste-afirmacao-de-tela.py` **4.397** afirmações, 0 falha (**VOZ sem palavra proibida** em título, `h1` nem primeiro parágrafo nas 12); `teste-cluster-de-entrada.py` **71**, `teste-f1-arvore.mjs` **64** e `teste-passagem-de-peso.mjs` **50**, 0 falha nos três. **33 blocos de JSON-LD**, breadcrumb nas 11 internas e ausente na home (16.3); **zero imagem sem `alt`**; menu de celular abrindo e fechando em **12 de 12** a 390 px; rolagem horizontal **zero** nas 12; **zero** `<details>` aberto por padrão; **zero página órfã nas 12**, contado na direção que a 16.9(b) exige, a de quem aponta — com a `/para-lojas/` mantendo os **2** links de entrada de miolo do conserto de 04/12, que é a reconferência da 19.4(c). **E as três ferramentas apertadas de verdade, com o botão clicado e o número conferido na mão: 11 de 11 certas** (F1 em 5 casos, F2 em 3, F3 em 3).

**O QUE NÃO FOI MEDIDO HOJE, dito para ninguém ler verde como completo:** (a) **o pixel da 32.5 a 390 px no Chrome do Raphael**, pela **segunda ronda seguida** — `resize_window` responde sucesso e a página continua a ler `innerWidth: 1536` com `outerWidth: 160`; o que está medido é que a nuvem leu **1.456 px** na home em **FONTE RESERVA**, o **mesmo número** de 30/11, 02/12 e 04/12, logo **não houve regressão**, e as outras 11 ficam dentro do teto até no número inflado (pior caixa 428 px contra 700; pior compra das outras 1.378 px contra 1.400); (b) **o console das 12 páginas em condição de visitante**: o portão da nuvem REPROVA 12 de 12, e as **142** mensagens são **todas** `ERR_TUNNEL_CONNECTION_FAILED` em `fonts.gstatic.com` e `cf.shopee.com.br` — zero `pageerror` e zero recurso de primeira parte caído; no Chrome do Raphael, em duas páginas, as 4 fontes do DESIGN em `loaded`, 5 de 5 fotos com `naturalWidth` 1024 e **zero** mensagem de console. O portão não tem o ramo `NAO SABIDO` que o de pixel tem, e virou o item 1 do despacho de hoje; (c) **o preço dos outros 73 itens publicados**: `conferir-divergencia-de-preco.py` fechou em **82 publicados, 0 relidos, REPROVADO** pela própria regra honesta dele — a nuvem não alcança a Shopee —, então a cobertura de preço do dia é **11 de 84**, medida à mão; (d) **o link de compra morto da robometria** (`58212272304`, item 2 do despacho de 20/11, **17 dias**) **não foi remedido hoje**: o teste de vida do dia foi gasto na ilha em foco.

**O CAMPO AUSENTE DA SEÇÃO 2 QUE AINDA ESPERA:** a `ohmetria` segue sem `ultima_ronda` e sem `bloqueada_por` no cabeçalho, e é a única — conferido hoje nos seis cabeçalhos.

## Despachos abertos

| ilha | onde | o que é | aberto há |
|---|---|---|---|
| **rodametria** | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-12-07** (3 itens, todos NORMAL e de instrumento: o 1 é o portão de console que reprova 12 de 12 pelo egresso e não tem ramo `NAO SABIDO`; o 2 é o pixel da 32.5 a 390 px, com a saída que não depende do Raphael; o 3 é a falta de registro de qual ficha já teve teste de vida, com ~70 dos 84 nunca testados) | 0 dia |
| rodametria | `PROMPT.md` | **DESPACHO DA SENTINELA — 2026-12-04 (ronda técnica)** — os três itens **FECHADOS** pela Fundação em 04/12 e **reconferidos no ar** por esta ronda: zero ocorrência de `23399661765` e `9AQbaQJpbZ`, faixa da patinete recontada para de R$ 1.297,13 a R$ 7.999,00 com mediana R$ 2.178,00 sobre 49 anúncios de 30 lojas, e o portão de cluster varrendo toda URL do sitemap | — |
| rodametria | `PROMPT.md` | **SENTINELA 2026-12-02 (leitura semanal)**: zero impressão em sete dias, quarta semana em queda monotônica, e uma pergunta de foco com número para o Raphael | 5 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-25 (leitura semanal)**: 1 impressão em sete dias, nenhuma URL nova | 12 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-23**: itens 1 a 3 fechados; fica o item 4, gesto do Raphael | 14 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-18 (ronda técnica)**: itens 1 a 4 fechados; fica o item 5, gesto do Raphael | 19 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-18 (leitura semanal)**: ficam o item 2 (os 5 links do Mercado Livre) e o 3-b (egresso de `rodametria.com.br` no ambiente das MÃOS) | 19 dias |
| rodametria | `PROMPT.md` | **FUNDAÇÃO PARA O RAPHAEL — 2026-11-17, ALTA**: o `.htaccess` da raiz e a decisão sobre o token | 20 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-11 (leitura semanal)** | 26 dias |
| rodametria | `dados/despachos.md` | **ALTA de 28/10** — a lista única da 34.5 dos gestos que travam a ilha em foco | 40 dias |
| **robometria** | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-12-07** (2 itens): o 1 é `/sobre/` com **zero** link de entrada de miolo, remedido hoje sete dias depois de ser nomeado; o 2 é lembrete de que o link morto do despacho de 20/11 não foi remedido hoje | 0 dia |
| robometria | `PROMPT.md` | **DESPACHO DA SENTINELA — 2026-11-20** (6 itens): o **item 2 segue sendo link de compra morto servido no ar** (`58212272304`, "Não Listado" + "de férias", medido em 02/12 e **não remedido hoje**), o 3 é o par perdido de `22995152053` e o 5 é o piso da 25.2 ausente em 3 das 4 telas | 17 dias |
| robometria | `PROMPT.md` | **SENTINELA 2026-11-18 (leitura semanal)**: item 1 fechado; o item 2 (URL Inspection em `/pecas/`) é pedido ao Raphael | 19 dias |
| **aquametria** | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-12-07** (2 itens): o 1 é `/sobre/` com 0 e `/politica-de-privacidade/` com 1 link de entrada de miolo; o 2 é a ilha ser a única no ar sem o contador de quedas da porta da 29.4-c | 0 dia |
| aquametria | `PROMPT.md` | **SENTINELA 2026-12-02 (leitura semanal)**: a família litragem desabando com as consultas nomeadas | 5 dias |
| aquametria | `PROMPT.md` | **SENTINELA 2026-11-11 (leitura semanal)**: fila de ROI para quando a ilha sair do modo de medição | 26 dias |
| **clubedomosaico** | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-12-07** (1 item): `/contato/` com 0 e `/sobre/` com 1 link de entrada de miolo — e nenhum conserto chega ao ar enquanto o Sync estiver desligado | 0 dia |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-12-02 (leitura semanal)**: recorde de impressão e de clique na ilha que está fora da fábrica, três propostas | 5 dias |
| clubedomosaico | `PROMPT.md` | **DESPACHO DA SENTINELA — 2026-11-27** (8 itens, 4 deles ALTA) — **nenhum deles pode chegar ao ar enquanto o Sync estiver desligado** | 10 dias |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-11-25 (leitura semanal)**: 10 itens, 2 ALTA | 12 dias |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-11-18 (leitura semanal)** | 19 dias |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-11-11, ALTA** — itens 1 e 2 fechados em 12/11; ficam 3, 4 e 5 | 26 dias |
| clubedomosaico | `dados/despachos.md` (raiz) | peças repetidas na loja | 26 dias |
| ohmetria / jornadafly | `PROMPT.md` | despachos de NASCIMENTO (carregam a fila inteira; pela 18.2 não cabem como despacho) | — |

## Precisa do Raphael

Só o que depende mesmo dele. Nada que a máquina possa fazer sozinha entra nesta lista.

1. **A lista única da 34.5**, em `ilhas/rodametria/dados/despachos.md`, ALTA desde 28/10 — **40 dias**. É o que trava a ilha em foco total, e é gesto humano, não trabalho.
2. **`rodametria.com.br` nos "Domínios adicionais permitidos" da conta, no ambiente das MÃOS** — aberto desde 04/11, **33 dias**. Sem isso a leitura de indexação pela nuvem morre em `ProxyError 403` no sitemap da própria ilha.
3. **O chamado na HostGator pelo apagamento do `.htaccess`** — treze quedas contadas na série, a última na robometria em 01/12 às 04h51Z. A cura da 29.4 repõe sozinha e deixa número; a causa é do hospedeiro.
4. **O Sync da clubedomosaico, desligado desde 19/11 — 18 dias.** A ilha com mais URLs do Arquipélago (105, todas em 200) está fora da fábrica: os 8 itens do despacho de 27/11, 4 deles ALTA, mais o item de hoje, não têm como chegar ao ar.
5. **A credencial da Open API de Afiliados** — recusada pelo guarda do ambiente, e por isso a robometria está em **zero link de afiliado gerado pela sexta semana**. A 25.8 proíbe gerar à mão: o impedimento é uma permissão, não uma rota.
6. **Os 5 links do Mercado Livre da rodametria** (degrau 2 da 25.1): o gerador tem reCAPTCHA e pela 25.2 isso nunca bloqueia página — é oportunidade, não plano.
7. **O egresso da jornadafly**, recusado desde 19/10.
8. **URL Inspection em `/pecas/` da robometria** — quatro URLs em *Discovered-currently-not-indexed* há **75 dias**.
9. **Uma janela de Chrome que aceite largura de telefone** — **segunda ronda seguida** sem o pixel da 32.5 a 390 px: `resize_window` responde sucesso e a página lê `innerWidth: 1536` com `outerWidth: 160`. O item 2 do despacho de hoje traz a saída que **não** depende disto, e qualquer das duas fecha.

## Consertos das últimas 24 h (lista mecânica da 19.1)

| ilha | o que foi consertado | conferido no ar |
|---|---|---|
| — | **NENHUM, e nenhum tentado.** Os três achados da ilha desta ronda são 19.2 (código de portão, campo de banco) ou gesto do Raphael, e os cinco achados das três ilhas fora do foco não são conserváveis pela 1.2 e, na clubedomosaico, também pela 19.3 — conserto que não pode ser conferido no ar não é conserto. O último conserto do Arquipélago é o de 04/12 na rodametria, **reconferido hoje e de pé** | — |
