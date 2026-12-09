# PAINEL DO ARQUIPÉLAGO

**Instantâneo de 2026-12-09, 15h0xZ**, reescrito pela RONDA DIÁRIA TÉCNICA da **rodametria** (seção 23.1: quem escreve é a ronda, e ninguém mais). Pela 23.4, todo número aqui sai de arquivo do repositório ou de medição desta ronda; o que não foi medido hoje diz `não medido hoje` em vez de repetir número velho com cara de novo.

## Ilhas

| ilha | estado | prio | URLs / 40 | dias de índice (de 21) | ultima_execucao | ultima_ronda | piso | congelamento |
|---|---|---|---|---|---|---|---|---|
| **rodametria** | viva | 1 | **12** / 40 (medido hoje: 12 de 12 em 200) | sem `primeira_indexacao` | **2026-12-09T13:17Z** | **2026-12-09T15:07Z** (ronda técnica) | abaixo | nenhum — **ILHA EM FOCO TOTAL** desde 27/10 |
| robometria | viva | 1 | 14 / 40 (medido hoje: 14 de 14 em 200) | 89 (desde 2026-09-11) | 2026-11-20T11:09Z | 2026-12-02T20:05Z | abaixo | modo de medição (1.2-b.1) |
| aquametria | viva | 2 | 52 / 40 (medido hoje: 52 de 52 em 200) | 91 (desde 2026-09-09) | 2026-10-21T21:48Z | 2026-12-02T20:05Z | atingido | modo de medição (1.2-b.1) |
| clubedomosaico | nascendo | 1 | **105** no sitemap (medido hoje: **105 de 105 em 200**) — o cabeçalho dela diz `urls_publicadas: 44`, divergência aberta desde 28/10 | não medido hoje | 2026-11-12T10:46Z | 2026-12-02T20:05Z | atingido | **FORA DA FÁBRICA: Sync desligado desde 19/11, 20 dias** |
| ohmetria | nascendo | 1 | 0 / 40 | — | 2026-09-15T11:17Z | campo AUSENTE no cabeçalho | abaixo | sem site: não há o que rondar |
| jornadafly | nascendo | 1 | 0 / 40 | — | 2026-10-27T19:53Z | null (correto: sem site) | abaixo | sem site; egresso RECUSADO desde 19/10 |

**POR QUE A RODAMETRIA É A ILHA DESTA RONDA, e é a regra de dívida da seção 12 e não o foco:** ela foi a **única** que recebeu código novo desde a ronda anterior — **quatro execuções da Fundação** entre 08/12 16h24Z e 09/12 13h17Z, levando a revisão de **184 a 206**. As outras três no ar receberam hoje a varredura de HTTP, de portas, de `/status` e de `&#038;` dentro de `<script>`; `ultima_ronda` delas fica em 02/12 para a dívida escolher uma delas na próxima.

**AS QUATRO ILHAS NO AR RESPONDERAM HOJE, MEDIDO E NÃO SUPOSTO:** **183 URLs de sitemap, 183 em 200** com quebra de cache — rodametria 12/12, robometria 14/14, aquametria 52/52, clubedomosaico 105/105. **AS TRÊS PORTAS DA 29.2 ESTÃO VERDES NAS QUATRO** (`/wp-sitemap.xml` em `application/xml`, `/robots.txt` em `text/plain`, `/wp-json/` em `application/json`), com caminho virgem em **404 na página da própria ilha** nas quatro e **zero byte de HostGator**. **E zero `&#038;` dentro de `<script>` nas 183.**

**REVISÕES, as quatro casando com o `manifest.json`:** rodametria `/status` **206** = manifest **206**; robometria **98** = **98**; aquametria **138** = **138**; clubedomosaico **94** = **94** — e a da clubedomosaico casa porque o repositório dela também não anda: o último Sync dela é de **19/11**.

**QUEDA DE PORTA: NENHUMA NOVA, E O CONTADOR SÓ EXISTE EM DUAS DAS QUATRO.** Lido hoje em `/casca → porta → quedas`: rodametria `episodios_vistos: 3`, `reposicoes_da_cura: 3`, `leituras_nao_sei: 0`, último episódio **23/11 19h20Z** — **16 dias**; robometria `episodios_vistos: 1`, `reposicoes_da_cura: 1`, `leituras_nao_sei: 0`, último episódio **01/12 04h51Z**. As duas com `tem_bloco_wordpress: true` e `cura_liberada_em_s: 0`. **A aquametria E a clubedomosaico não servem a rota `/casca`: as duas devolvem `rest_no_route` (404)** — então nelas "não caiu" segue sendo inferência das URLs em 200, nunca medição. A clubedomosaico **tem** a cura (o log do `/status` traz a linha de 27/11 02h02Z); o que falta nas duas é o retrato público da 29.4-c, e isso virou item de despacho hoje nas duas. **A série do chamado na HostGator não ganhou linha nova hoje.**

**O TESTE DE VIDA DA 25.4 NA ILHA DESTA RONDA: 17 FICHAS, 17 COM VEREDITO, AS 17 VIVAS, E ZERO CAPTCHA PELA PRIMEIRA VEZ EM SETE RONDAS.** Feito no Chrome do Raphael, abrindo a `url_produto` crua e **nunca** o link de afiliado. **0 morta, 0 `Esgotado`, 0 `O produto não existe`, 0 `Não Listado`, 0 `de férias`, 0 intestável, 0 sem veredito.** **E a conta que o item 3 do despacho de 07/12 manda medir sobe de 0 de 84 para 17 de 84** — a cauda deixou de ser desconhecida inteira: faltam **67**, e eles estão nomeados pela própria ferramenta (`aplicar-vida-de-anuncio.py --pendentes`). **PREÇO:** 11 das 17 casam no centavo, **1 diverge de verdade** (`22994639601`, banco R$ 1.799,00 × loja R$ 1.783,95, −0,84%) e **5 diferem por exatamente um centavo, nos dois sentidos** — os dois achados viraram itens 1 e 2 do despacho de hoje.

**O PISO DA 25.2 NA ILHA EM FOCO, CONTADO E NÃO ESTIMADO:** **84 itens publicados** no banco (33 em `bicicleta elétrica`, 50 em `patinete elétrico`, 1 em `moto elétrica`), **zero** sem `url_produto`, **zero** sem `url_afiliado`, e as três consultas com `url_busca` e `url_busca_produto` — **zero intestável e zero sem piso**. O ar serve **87 links de afiliado únicos**, que são os 84 do banco **mais os 3** do piso da busca; a reconciliação item a item diz que **82 dos 84 estão no ar**, e as duas ausências têm causa escrita (um `repetido_por` da mesma loja, e o único anúncio da moto contra o piso de 3 da 30.2) — é o item 3 do despacho de hoje. `/veiculos/moto-eletrica/`, a página de 823 mil buscas/mês, segue na caixa de ausência honesta **servindo o link de busca** com `rel="sponsored"`: a **25.2-c está cumprida pela quinta reconferência**.

**OS TRÊS ITENS DO DESPACHO DE 07/12 ESTÃO FECHADOS E RECONFERIDOS NO AR (18.4) — E DOIS DELES FORAM EXERCITADOS PELO MUNDO REAL, NÃO PELO FABRICADO.** A parede de egresso que 07/12 mediu **aberta** **fechou de novo**: `fonts.gstatic.com` e `cf.shopee.com.br` em `connect_rejected, HTTP 403` hoje às 14h3xZ (103 conexões recusadas numa passada), com `rodametria.com.br` em **200** na mesma janela. Nesse mundo, o portão de console novo devolveu **`NAO SABIDO` em 12 de 12, nomeando os dois domínios, com ZERO achado de primeira parte e código de saída 2** — onde a régua de 06/12 reprovaria as 12. E o portão de pixel saiu **APROVADO 12 de 12** servindo as quatro famílias do `DESIGN.md` de `fontes/` por interceptação de rota, com **zero requisição a `fonts.gstatic.com`**, `12 páginas com as fontes do DESIGN e 0 em FONTE RESERVA`, **home a 1.366 px** e pior compra **1.367 px** contra o teto de 1.400. **É a primeira ronda em três que mede o pixel da 32.5 com as fontes de verdade — e por isso o pedido da janela de Chrome com largura de telefone SAIU da lista "Precisa do Raphael".**

**O QUE MAIS FOI MEDIDO NA ILHA DESTA RONDA E ESTÁ VERDE:** `conferir-no-ar.py` **APROVADO**; `conferir-institucional-no-ar.py` **261** afirmações, 0 falha; `conferir-produto-no-ar.py` **1.196** afirmações, 0 falha; `teste-afirmacao-de-tela.py` **4.405** afirmações, 0 falha (**VOZ sem palavra proibida** em título, `h1` nem primeiro parágrafo nas 12); `teste-cluster-de-entrada.py` **71** afirmações e 16 mundos fabricados; `teste-f1-arvore.mjs` **64**; `teste-passagem-de-peso.mjs` **50**; `conferir-piso-no-navegador.mjs` **4 de 4** categorias com piso visível; `validar-banco.py` **APROVADO**; **bancada: 80 portões sem rede, 0 falha**. **47 blocos de JSON-LD e os 47 parseiam**; breadcrumb nas 11 internas e ausente na home (16.3); **zero imagem sem `alt`**; menu de celular abrindo e fechando em **12 de 12** a 390 px; rolagem horizontal **zero** nas 12; **zero** `<details>` aberto por padrão; **zero página órfã nas 12**, contada na direção que a 16.9(b) exige, com a `/para-lojas/` mantendo os **2** links de entrada de miolo do conserto de 04/12 (quarta reconferência da 19.4(c)). **E as três ferramentas apertadas de verdade, com o botão clicado e o número conferido na mão: 11 de 11 certas** (F1 em 5 casos, inclusive os dois limites da 996/2023; F2 em 3, com 960, 374 e 2.160 Wh; F3 em 3, com 119, 143 e 88 kg). **A conta da frase de repetição que a Fundação consertou hoje foi refeita do banco e bate com a tela:** patinete 49−11+4=**42**, bicicleta 33−13+6=**26**.

**O QUE NÃO FOI MEDIDO HOJE, dito para ninguém ler verde como completo:** (a) **o console em condição de visitante**, porque o portão saiu `NAO SABIDO` pela recusa de egresso — e isso é o portão funcionando, não falhando; a última leitura nessa condição é a de 07/12 no Chrome do Raphael (4 fontes em `loaded`, 5 de 5 fotos com `naturalWidth` 1024, zero mensagem), e ela tem dois dias; (b) **as fotos dos cartões**, `0/5 real` nas três páginas de produto pela mesma recusa de `cf.shopee.com.br` — ausência de medida, não regressão medida; (c) **o preço dos outros 67 publicados**: a cobertura do dia é **17 de 84**, medida à mão, e `conferir-divergencia-de-preco.py` continua sem alcançar a Shopee desta nuvem; (d) **o link de compra morto da robometria** (`58212272304`, item 2 do despacho de 20/11, **19 dias**) **não foi remedido hoje**: a janela de teste de vida foi gasta inteira na ilha em foco.

**O CAMPO AUSENTE DA SEÇÃO 2 QUE AINDA ESPERA:** a `ohmetria` segue sem `ultima_ronda` e sem `bloqueada_por` no cabeçalho, e é a única — conferido hoje nos sete cabeçalhos (`_modelo` incluído), e os sete parseiam.

**UM CAMPO NOVO QUE NINGUÉM FECHA, achado hoje:** o `manifest.json` carrega um campo `estado` que **nenhuma ferramenta e nenhum snippet lê**, e que **discorda do `ESTADO.md` em três das quatro ilhas no ar** — rodametria e robometria dizendo `nascendo` com o `ESTADO.md` em `viva` desde 29/10 e **20/09 (80 dias)**, e a aquametria dizendo **`fundacao`**, que não é um dos três valores que a seção 2 admite. Custa zero hoje e mente desde setembro; é o item 4 do despacho da rodametria.

## Despachos abertos

| ilha | onde | o que é | aberto há |
|---|---|---|---|
| **rodametria** | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-12-09** (4 itens, todos NORMAL): 1 divergência de preço de −0,84% servida com data de ontem; 2 o banco e a ficha discordando em um centavo em 5 de 17, nos dois sentidos, sem régua dizendo qual grandeza é o preço; 3 dois dos 84 "publicados" que o ar não serve, o que faz o denominador do teste de vida ser 82; 4 o campo `estado` do `manifest.json`, que ninguém lê e que mente em três ilhas | 0 dia |
| rodametria | `PROMPT.md` | **DESPACHO DA SENTINELA — 2026-12-07** — os três itens **FECHADOS** pela Fundação em 07/12 e **reconferidos** por esta ronda, dois deles pelo mundo real: o portão de console devolvendo `NAO SABIDO` com o egresso fechado de novo, o pixel da 32.5 medido com as fontes de `fontes/` e a conta do teste de vida saindo de 0 para 17 de 84 | — |
| rodametria | `PROMPT.md` | **SENTINELA 2026-12-02 (leitura semanal)**: zero impressão em sete dias, quarta semana em queda monotônica, e uma pergunta de foco com número para o Raphael | 7 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-25 (leitura semanal)**: 1 impressão em sete dias, nenhuma URL nova | 14 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-23**: itens 1 a 3 fechados; fica o item 4, gesto do Raphael | 16 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-18 (ronda técnica)**: itens 1 a 4 fechados; fica o item 5, gesto do Raphael | 21 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-18 (leitura semanal)**: ficam o item 2 (os 5 links do Mercado Livre) e o 3-b (egresso de `rodametria.com.br` no ambiente das MÃOS) | 21 dias |
| rodametria | `PROMPT.md` | **FUNDAÇÃO PARA O RAPHAEL — 2026-11-17, ALTA**: o `.htaccess` da raiz e a decisão sobre o token | 22 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-11 (leitura semanal)** | 28 dias |
| rodametria | `dados/despachos.md` | **ALTA de 28/10** — a lista única da 34.5 dos gestos que travam a ilha em foco | 42 dias |
| **robometria** | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-12-07** (2 itens): o 1 é `/sobre/` com **zero** link de entrada de miolo; o 2 é o link morto do despacho de 20/11 | 2 dias |
| robometria | `PROMPT.md` | **DESPACHO DA SENTINELA — 2026-11-20** (6 itens): o **item 2 segue sendo link de compra morto servido no ar** (`58212272304`, "Não Listado" + "de férias", medido em 02/12 e **não remedido em 07/12 nem hoje**), o 3 é o par perdido de `22995152053` e o 5 é o piso da 25.2 ausente em 3 das 4 telas | 19 dias |
| robometria | `PROMPT.md` | **SENTINELA 2026-11-18 (leitura semanal)**: item 1 fechado; o item 2 (URL Inspection em `/pecas/`) é pedido ao Raphael | 21 dias |
| **aquametria** | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-12-07** (2 itens): o 1 é `/sobre/` com 0 e `/politica-de-privacidade/` com 1 link de entrada de miolo; o 2 é a ilha não servir o contador de quedas da porta da 29.4-c — **remedido hoje: a rota `/casca` devolve `rest_no_route` (404), ou seja, não é só o contador, é a rota inteira** | 2 dias |
| aquametria | `PROMPT.md` | **SENTINELA 2026-12-02 (leitura semanal)**: a família litragem desabando com as consultas nomeadas | 7 dias |
| aquametria | `PROMPT.md` | **SENTINELA 2026-11-11 (leitura semanal)**: fila de ROI para quando a ilha sair do modo de medição | 28 dias |
| **clubedomosaico** | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-12-09** (1 item, NORMAL): a rota `/casca` devolve `rest_no_route` (404), então o retrato de quedas da porta da 29.4-c não tem como ser lido na ilha de mais URLs do Arquipélago — e nada disto chega ao ar enquanto o Sync estiver desligado | 0 dia |
| clubedomosaico | `PROMPT.md` | **DESPACHO DA SENTINELA — 2026-12-07** (1 item): `/contato/` com 0 e `/sobre/` com 1 link de entrada de miolo | 2 dias |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-12-02 (leitura semanal)**: recorde de impressão e de clique na ilha que está fora da fábrica, três propostas | 7 dias |
| clubedomosaico | `PROMPT.md` | **DESPACHO DA SENTINELA — 2026-11-27** (8 itens, 4 deles ALTA) — **nenhum deles pode chegar ao ar enquanto o Sync estiver desligado** | 12 dias |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-11-25 (leitura semanal)**: 10 itens, 2 ALTA | 14 dias |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-11-18 (leitura semanal)** | 21 dias |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-11-11, ALTA** — itens 1 e 2 fechados em 12/11; ficam 3, 4 e 5 | 28 dias |
| clubedomosaico | `dados/despachos.md` (raiz) | peças repetidas na loja | 28 dias |
| ohmetria / jornadafly | `PROMPT.md` | despachos de NASCIMENTO (carregam a fila inteira; pela 18.2 não cabem como despacho) | — |

## Precisa do Raphael

Só o que depende mesmo dele. Nada que a máquina possa fazer sozinha entra nesta lista.

1. **A lista única da 34.5**, em `ilhas/rodametria/dados/despachos.md`, ALTA desde 28/10 — **42 dias**. É o que trava a ilha em foco total, e é gesto humano, não trabalho.
2. **`rodametria.com.br` nos "Domínios adicionais permitidos" da conta, no ambiente das MÃOS** — aberto desde 04/11, **35 dias**. Sem isso a leitura de indexação pela nuvem morre em `ProxyError 403` no sitemap da própria ilha.
3. **O chamado na HostGator pelo apagamento do `.htaccess`** — treze quedas contadas na série, a última na robometria em 01/12 às 04h51Z; **16 dias sem queda nova na rodametria**. A cura da 29.4 repõe sozinha e deixa número; a causa é do hospedeiro.
4. **O Sync da clubedomosaico, desligado desde 19/11 — 20 dias.** A ilha com mais URLs do Arquipélago (105, todas em 200) está fora da fábrica: os 8 itens do despacho de 27/11, 4 deles ALTA, mais os de 07/12 e de hoje, não têm como chegar ao ar.
5. **A credencial da Open API de Afiliados** — recusada pelo guarda do ambiente, e por isso a robometria está em **zero link de afiliado gerado pela sétima semana**. A 25.8 proíbe gerar à mão: o impedimento é uma permissão, não uma rota.
6. **Os 5 links do Mercado Livre da rodametria** (degrau 2 da 25.1): o gerador tem reCAPTCHA e pela 25.2 isso nunca bloqueia página — é oportunidade, não plano.
7. **O egresso da jornadafly**, recusado desde 19/10.
8. **URL Inspection em `/pecas/` da robometria** — quatro URLs em *Discovered-currently-not-indexed* há **77 dias**.

**E UM PEDIDO SAIU DESTA LISTA HOJE, por medição e não por desistência:** a **janela de Chrome que aceitasse largura de telefone**, aberta desde 30/11 e repetida em 02/12, 04/12 e 07/12, **não é mais necessária** — o portão de pixel passou a servir as fontes do `DESIGN.md` da pasta da própria ilha por interceptação de rota, e mediu a 32.5 a 390 px nas 12 páginas sem depender do navegador dele nem da lista de domínios permitidos.

## Consertos das últimas 24 h (lista mecânica da 19.1)

| ilha | o que foi consertado | conferido no ar |
|---|---|---|
| rodametria | **nada, e nada tentado** — décima quarta ronda técnica seguida com zero conserto: nenhum dos quatro achados de hoje é da lista 19.1 (dois são preço, um é régua de fila, um é metadado do `manifest.json`) | — |
| robometria · aquametria · clubedomosaico | **nada** — a varredura de hoje nelas foi de medição (HTTP, portas, `/status`, `&#038;`), e a 1.2 continua não deixando a ronda abrir bloco fora do foco | — |

**O que a ronda ENTREGOU hoje em vez de conserto:** as **17 leituras de vida** da 25.4, gravadas no banco pela ferramenta da própria ilha, levando a cobertura de **0 para 17 de 84** publicados. Pela 19.4(c), quem reconfere isso é a ronda seguinte: ela abre `ilhas/rodametria/dados/consertos.md` e confere se os 17 `vida_lida_em` continuam lá depois de a Fundação regerar a vitrine, e se o preço do `22994639601` foi remedido.
