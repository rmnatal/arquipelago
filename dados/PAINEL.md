# PAINEL DO ARQUIPÉLAGO

**Instantâneo de 2026-12-04, 15h4xZ**, reescrito pela RONDA DIÁRIA TÉCNICA da **rodametria** (seção 23.1: quem escreve é a ronda, e ninguém mais). Pela 23.4, todo número aqui sai de arquivo do repositório ou de medição desta ronda; o que não foi medido hoje diz `não medido hoje` em vez de repetir número velho com cara de novo.

## Ilhas

| ilha | estado | prio | URLs / 40 | dias de índice (de 21) | ultima_execucao | ultima_ronda | piso | congelamento |
|---|---|---|---|---|---|---|---|---|
| **rodametria** | viva | 1 | **12** / 40 (medido FUNDO hoje: 12 de 12 em 200) | sem `primeira_indexacao` | 2026-12-04T14:17Z | **2026-12-04T15:42Z** (ronda técnica) | abaixo | nenhum — **ILHA EM FOCO TOTAL** desde 27/10 |
| robometria | viva | 1 | 14 / 40 (medido hoje: 14 de 14 em 200) | 84 (desde 2026-09-11) | 2026-11-20T11:09Z | 2026-12-02T20:05Z | abaixo | modo de medição (1.2-b.1) |
| aquametria | viva | 2 | 52 / 40 (medido hoje: 52 de 52 em 200) | 86 (desde 2026-09-09) | 2026-10-21T21:48Z | 2026-12-02T20:05Z | atingido | modo de medição (1.2-b.1) |
| clubedomosaico | nascendo | 1 | **105** no sitemap (medido hoje: **105 de 105 em 200**) — o cabeçalho dela diz `urls_publicadas: 44`, divergência aberta desde 28/10 | não medido hoje | 2026-11-12T10:46Z | 2026-12-02T20:05Z | atingido | **FORA DA FÁBRICA: Sync desligado desde 19/11, 15 dias** |
| ohmetria | nascendo | 1 | 0 / 40 | — | 2026-09-15T11:17Z | campo AUSENTE no cabeçalho | abaixo | sem site: não há o que rondar |
| jornadafly | nascendo | 1 | 0 / 40 | — | 2026-10-27T19:53Z | null (correto: sem site) | abaixo | sem site; egresso RECUSADO desde 19/10 |

**POR QUE A RODAMETRIA É A ILHA DESTA RONDA, e é a regra de dívida da seção 12 funcionando e não o foco:** ela foi a **única** que recebeu código novo desde a ronda anterior — revisão **177** hoje às 14h09Z, com a página `/para-lojas/` nascendo (snippet `rodametria-selo.php` 1.1.0) — e código novo é onde mora defeito. As outras três no ar receberam hoje a varredura de HTTP e de portas que está nas linhas abaixo, e nada além; `ultima_ronda` delas fica em 02/12 para a dívida escolher uma delas na próxima.

**AS QUATRO ILHAS NO AR RESPONDERAM HOJE, MEDIDO E NÃO SUPOSTO:** **183 URLs de sitemap, 183 em 200** com quebra de cache — rodametria 12/12, robometria 14/14, aquametria 52/52, clubedomosaico 105/105. **AS TRÊS PORTAS DA 29.2 ESTÃO VERDES NAS QUATRO** (`/wp-sitemap.xml` em `application/xml`, `/robots.txt` em `text/plain`, `/wp-json/` em `application/json`), com caminho virgem em **404 na página da própria ilha** nas quatro e zero byte de HostGator.

**REVISÕES, as quatro casando com o `manifest.json`:** rodametria `/status` **178** = manifest **178** (subiu de 177 nesta ronda, pelo conserto); robometria **98** = **98**; aquametria **138** = **138**; clubedomosaico **94** = **94** — e a da clubedomosaico casa porque o repositório dela também não anda: o último Sync dela é de **19/11 13h40Z**.

**NENHUMA QUEDA DE PORTA NOVA EM DOIS DIAS, e isto é medição e não ausência de notícia.** Lido hoje em `/casca → porta → quedas`: rodametria `episodios_vistos: 3`, `reposicoes_da_cura: 3`, `leituras_nao_sei: 0`, último episódio **23/11 19h20Z**; robometria `episodios_vistos: 1`, `reposicoes_da_cura: 1`, último episódio **01/12 04h51Z** — a queda que o painel de 02/12 já registrou, e a cura a levantou sozinha no mesmo minuto. As duas com `tem_bloco_wordpress: true` e `cura_liberada_em_s: 0`. A clubedomosaico não ganhou linha de cura depois de **27/11 02h02Z**; a aquametria não tem a cura carregada (`/casca` dela não serve o retrato). **A série do chamado na HostGator não ganhou linha nova hoje** — e a 29.5 continua proibindo tratar reparo como solução.

**O TESTE DE VIDA DA 25.4 NA ILHA DESTA RONDA: 13 LEITURAS NUMA PASSADA, 13 COM VEREDITO, E UMA MORTA.** Feito no Chrome do Raphael, abrindo a `url_produto` crua e **nunca** o link de afiliado; a rota do contrato (`api/v4/pdp/get_pc`) segue recusada pelo classificador, pela sexta ronda seguida. **10 fichas e 3 buscas: 1 MORTA, 0 "produto não existe", 0 "Não Listado", 0 "de férias", 0 intestável, 0 CAPTCHA.** A morta é `23399661765` — serve **"Esgotado" junto ao título**, a assinatura exata da 25.4 — e está **no ar como quarto cartão de `/veiculos/patinete-eletrico/`, com botão ativo**; é 19.2 (dado do banco, e tirá-la reconta a faixa publicada) e está no item 1, ALTA, do despacho de hoje. As três buscas do piso responderam com 18, 19 e 14 cartões com preço. **E o preço: 1 divergência em 9 fichas medíveis** — `22294726082`, banco R$ 1.584,02 × loja R$ 1.661,92, **+4,9%** — com as outras **oito casando no centavo**, o que **fecha por medição** o item 1 do despacho de 02/12: o teto de R$ 3.600,00 não existe mais em lugar nenhum.

**O PISO DA 25.2 NA ILHA EM FOCO, CONTADO E NÃO ESTIMADO:** nos **10 cartões servidos** de `ilhas/rodametria/dados/vitrine-de-produto.json`, **10 de 10** têm `url`, `url_produto`, `url_busca`, `url_busca_produto`, `shop_id` e `item_id` — **zero intestável e zero sem piso** —, e todo cartão serve a busca como linha discreta ("Veja todos disponíveis aqui") ao lado do botão. `/veiculos/moto-eletrica/`, a página de 823 mil buscas/mês, segue com 1 anúncio que serve contra o piso de 3 da 30.2, na caixa de ausência honesta **e servindo o link de busca** a 385 px: a **25.2-c está cumprida**, e esta é a terceira reconferência do conserto de 19/11.

**O QUE MAIS FOI MEDIDO NA ILHA DESTA RONDA E ESTÁ VERDE:** zero `&#038;` dentro de `<script>` nas 12; **33 blocos de JSON-LD parseando**, zero quebrado; breadcrumb em toda página interna e ausente só na home, como a 16.3 manda; favicon próprio e `aria-expanded`/`aria-controls` nas 12; corpo sem metadado YAML; **zero imagem sem `alt`** e **10 de 10 fotos de cartão carregando** (`naturalWidth` de 727 a 1024, lidas no DOM do Chrome do Raphael, porque a nuvem recusa `cf.shopee.com.br`); rolagem horizontal **zero** nas 12 a 390 px; menu de celular abrindo e fechando em **12 de 12**; **zero exceção de JavaScript e zero recurso de primeira parte caído** nas 12; **VOZ sem palavra proibida** em título, `h1` nem primeiro parágrafo nas 12; **16 de 16 contas das três ferramentas certas na mão** (F1 em 7 casos, F2 em 4, F3 em 5); **zero página órfã nas 12** depois do conserto de hoje, contado na direção que a 16.9(b) exige, a de quem aponta.

**O QUE NÃO FOI MEDIDO HOJE, dito para ninguém ler verde como completo:** (a) **o pixel da 32.5 a 390 px no Chrome do Raphael** — a janela do Chrome conectado não aceitou redimensionar para largura de telefone (`innerWidth` ficou em 1536 com `outerWidth` em 160), então aquele número é **não medido hoje**; o que está medido é que a nuvem leu **1.456 px** na home em FONTE RESERVA, **o mesmo número da ronda de 02/12**, que o Chrome dele mediu em 1.365 px — mesmo instrumento, mesmo número, logo **não houve regressão**, e as outras 11 páginas estão dentro do teto até no número inflado da fonte reserva (pior caixa 428 px contra o teto de 700; pior compra das outras 1.378 px contra 1.400); (b) nas três ilhas fora do foco, só HTTP e portas — a observação de 30/11 sobre as **cinco páginas institucionais com menos de 2 links de entrada de miolo** (`/sobre/` na robometria, `/sobre/` e `/politica-de-privacidade/` na aquametria, `/sobre/` e `/contato/` na clubedomosaico) **não foi remedida hoje**, e ela ganhou peso: na rodametria essa mesma classe de defeito nasceu outra vez hoje, na página `/para-lojas/`; (c) o contador `episodios_vistos` da rodametria é arquivo da ilha e **foi** reaberto nesta ronda, mas a pergunta do `AllowOverride` do hospedeiro continua caída, porque exige o painel dele.

**O CAMPO AUSENTE DA SEÇÃO 2 QUE AINDA ESPERA:** a `ohmetria` segue sem `ultima_ronda` e sem `bloqueada_por` no cabeçalho, e é a única — conferido hoje nos seis cabeçalhos.

## Despachos abertos

| ilha | onde | o que é | aberto há |
|---|---|---|---|
| **rodametria** | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-12-04** (3 itens; o 1 é **ALTA**: link de compra morto servido no ar, `23399661765`, "Esgotado" junto ao título, quarto cartão de `/veiculos/patinete-eletrico/` com botão ativo. O 2 é 1 divergência de preço de +4,9%. O 3 é o portão de cluster que não varre página fora da vitrine) | 0 dia |
| rodametria | `PROMPT.md` | **SENTINELA 2026-12-02 (RONDA TÉCNICA)** — os dois itens **FECHADOS** pela Fundação em 02/12, e o item 1 **reconferido por medição hoje**: as oito outras fichas casam no centavo e o teto de R$ 3.600,00 não existe mais | — |
| rodametria | `PROMPT.md` | **SENTINELA 2026-12-02 (leitura semanal)**: zero impressão em sete dias, quarta semana em queda monotônica, e uma pergunta de foco com número para o Raphael | 2 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-25 (leitura semanal)**: 1 impressão em sete dias, nenhuma URL nova | 9 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-23**: itens 1 a 3 fechados; fica o item 4, gesto do Raphael | 11 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-18 (ronda técnica)**: itens 1 a 4 fechados; fica o item 5, gesto do Raphael | 16 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-18 (leitura semanal)**: ficam o item 2 (os 5 links do Mercado Livre) e o 3-b (egresso de `rodametria.com.br` no ambiente das MÃOS) | 16 dias |
| rodametria | `PROMPT.md` | **FUNDAÇÃO PARA O RAPHAEL — 2026-11-17, ALTA**: o `.htaccess` da raiz e a decisão sobre o token | 17 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-11 (leitura semanal)** | 23 dias |
| rodametria | `dados/despachos.md` | **ALTA de 28/10** — a lista única da 34.5 dos gestos que travam a ilha em foco | 37 dias |
| robometria | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-11-20** (6 itens): o **item 2 segue sendo link de compra morto servido no ar** (`58212272304`, "Não Listado" + "de férias", medido em 02/12 e **não remedido hoje**), o 3 é o par perdido de `22995152053` e o 5 é o piso da 25.2 ausente em 3 das 4 telas | 14 dias |
| robometria | `PROMPT.md` | **SENTINELA 2026-11-18 (leitura semanal)**: item 1 fechado; o item 2 (URL Inspection em `/pecas/`) é pedido ao Raphael | 16 dias |
| clubedomosaico | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-11-27** (8 itens, 4 deles ALTA) — **nenhum deles pode chegar ao ar enquanto o Sync estiver desligado** | 7 dias |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-11-25 (leitura semanal)**: 10 itens, 2 ALTA | 9 dias |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-11-18 (leitura semanal)** | 16 dias |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-11-11, ALTA** — itens 1 e 2 fechados em 12/11; ficam 3, 4 e 5 | 23 dias |
| clubedomosaico | `dados/despachos.md` (raiz) | peças repetidas na loja | 23 dias |
| aquametria | `PROMPT.md` | **SENTINELA 2026-11-11 (leitura semanal)**: fila de ROI para quando a ilha sair do modo de medição | 23 dias |
| ohmetria / jornadafly | `PROMPT.md` | despachos de NASCIMENTO (carregam a fila inteira; pela 18.2 não cabem como despacho) | — |

## Precisa do Raphael

Só o que depende mesmo dele. Nada que a máquina possa fazer sozinha entra nesta lista.

1. **A lista única da 34.5**, em `ilhas/rodametria/dados/despachos.md`, ALTA desde 28/10 — **37 dias**. É o que trava a ilha em foco total, e é gesto humano, não trabalho.
2. **`rodametria.com.br` nos "Domínios adicionais permitidos" da conta, no ambiente das MÃOS** — aberto desde 04/11, **30 dias**. Sem isso a leitura de indexação pela nuvem morre em `ProxyError 403` no sitemap da própria ilha, e já morreu cinco leituras seguidas.
3. **O chamado na HostGator pelo apagamento do `.htaccess`** — treze quedas contadas na série, a última na robometria em 01/12 às 04h51Z. A cura da 29.4 repõe sozinha e deixa número; a causa é do hospedeiro.
4. **O Sync da clubedomosaico, desligado desde 19/11 — 15 dias.** A ilha com mais URLs do Arquipélago (105, todas em 200) está fora da fábrica: os 8 itens do despacho de 27/11, 4 deles ALTA, não têm como chegar ao ar.
5. **A credencial da Open API de Afiliados** — recusada pelo guarda do ambiente, e por isso a robometria está em **zero link de afiliado gerado pela quinta semana**. A 25.8 proíbe gerar à mão: o impedimento é uma permissão, não uma rota.
6. **Os 5 links do Mercado Livre da rodametria** (degrau 2 da 25.1): o gerador tem reCAPTCHA e pela 25.2 isso nunca bloqueia página — é oportunidade, não plano.
7. **O egresso da jornadafly**, recusado desde 19/10.
8. **URL Inspection em `/pecas/` da robometria** — quatro URLs em *Discovered-currently-not-indexed* há 72 dias.
9. **Uma janela de Chrome que aceite largura de telefone**, quando der: a medição de pixel da 32.5 a 390 px só existe no navegador dele, e hoje a janela conectada ficou presa em 1.536 px de `innerWidth`.

## Consertos das últimas 24 h (lista mecânica da 19.1)

| ilha | o que foi consertado | conferido no ar |
|---|---|---|
| rodametria | **1 conserto** — `/para-lojas/` nasceu órfã hoje (ZERO link interno de miolo) e recebeu os 2 que a 16.4(f) exige, por `"para-lojas"` no `veja_tambem` de `/sobre/` e de `/divulgacao-de-afiliados/` em `dados/paginas-institucionais.json`. É o **primeiro conserto desta ilha em treze rondas técnicas**. Exigiu três disparos das mãos: o dado, o `sha256` do manifest e a `revisao`, porque dado corrigido sozinho não passa pelo Sync | **sim**, às 15h40Z, com quebra de cache: 2 links de entrada de miolo, zero página órfã nas 12, `/status` 178 = manifest 178, e nada regrediu |
