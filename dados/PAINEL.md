# PAINEL DO ARQUIPÉLAGO

**Instantâneo de 2026-12-02, 14h5xZ**, reescrito pela RONDA DIÁRIA TÉCNICA da **rodametria** (seção 23.1: quem escreve é a ronda, e ninguém mais). Pela 23.4, todo número aqui sai de arquivo do repositório ou de medição desta ronda; o que não foi medido hoje diz `não medido hoje` em vez de repetir número velho com cara de novo.

## Ilhas

| ilha | estado | prio | URLs / 40 | ultima_execucao | ultima_ronda | piso | congelamento |
|---|---|---|---|---|---|---|---|
| rodametria | viva | 1 | 11 / 40 (medido FUNDO hoje: 11 de 11 em 200) | 2026-12-02T13:23Z | **2026-12-02T14:57Z** (ronda técnica) | abaixo | nenhum — **ILHA EM FOCO TOTAL** desde 27/10 |
| robometria | viva | 1 | 14 / 40 (medido hoje: 14 de 14 em 200) | 2026-11-20T11:09Z | 2026-11-30T15:01Z | abaixo | modo de medição (1.2-b.1) |
| aquametria | viva | 2 | 52 / 40 (medido hoje: 52 de 52 em 200) | 2026-10-21T21:48Z | 2026-11-30T15:01Z | atingido | modo de medição (1.2-b.1) |
| **clubedomosaico** | nascendo | 1 | **105** no sitemap (medido hoje: **105 de 105 em 200**) — o cabeçalho dela diz `urls_publicadas: 44`, divergência aberta desde 28/10 | 2026-11-12T10:46Z | 2026-11-30T15:01Z | atingido | **FORA DA FÁBRICA: Sync desligado desde 19/11, 13 dias** |
| ohmetria | nascendo | 1 | 0 / 40 | 2026-09-15T11:17Z | campo AUSENTE no cabeçalho | abaixo | sem site: não há o que rondar |
| jornadafly | nascendo | 1 | 0 / 40 | 2026-10-27T19:53Z | null (correto: sem site) | abaixo | sem site; egresso RECUSADO desde 19/10 |

**POR QUE SÓ A RODAMETRIA GANHOU `ultima_ronda` HOJE, e isto é de propósito:** a ronda **funda** (ferramentas na mão, pixel, teste de vida, voz, cluster) foi na rodametria, que é a ilha desta ronda pela regra de dívida da seção 12 — foi a única que recebeu código novo desde a ronda anterior (revisão 147 → **150**, em 30/11 às 16h17Z–17h1xZ, depois da ronda daquele dia). Nas outras três no ar a passada de hoje fez a **varredura de HTTP e de portas** que está nas linhas abaixo, e nada além; `ultima_ronda` delas fica em 30/11 justamente para a dívida escolher uma delas na próxima.

**AS QUATRO ILHAS NO AR RESPONDERAM HOJE, MEDIDO E NÃO SUPOSTO:** **182 URLs de sitemap, 182 em 200** com quebra de cache — rodametria 11/11, robometria 14/14, aquametria 52/52, clubedomosaico 105/105. **AS TRÊS PORTAS DA 29.2 ESTÃO VERDES NAS QUATRO** (`/wp-sitemap.xml` em `application/xml`, `/robots.txt` em `text/plain`, `/wp-json/` em `application/json`), com caminho virgem em **404** nas quatro.

**REVISÕES, as quatro casando com o `manifest.json`:** rodametria `/status` **150** = manifest **150**; robometria **98** = **98**; aquametria **138** = **138**; clubedomosaico **94** = **94**.

**QUEDA DE PORTA NOVA, E ELA É A NOTÍCIA DE HOJE: A ROBOMETRIA CAIU EM 01/12 ÀS 04h51Z E A CURA DA 29.4 A LEVANTOU SOZINHA.** O log do `/status` dela abre com `2026-12-01 04:51 cura da porta: bloco WordPress reposto — 1057 bytes [NFD EPC] -> 1580 bytes [NFD EPC, WordPress]`. Era a ilha que estava em **zero** queda desde 20/11, e o painel de 30/11 registrou dez dias limpos: **a série acabou, e a décima terceira queda do Arquipélago entra no chamado da HostGator**. A cura funcionou — e a 29.5 continua proibindo tratar reparo como solução. A clubedomosaico não ganhou linha de cura depois de 27/11 02h02Z; a rodametria segue em `episodios_vistos: 3` (não medido hoje: o contador é arquivo da ilha e esta ronda não o reabriu); a aquametria não tem linha de cura no log.

**O PIXEL DA 32.5 NÃO REGREDIU NA ILHA EM FOCO, E O INSTRUMENTO É O NAVEGADOR DO RAPHAEL — NUNCA A NUVEM DA SENTINELA.** Medido no Chrome dele, com as quatro fontes do `DESIGN.md` carregadas e viewport de **375 px** (mais severo que os 390 do portão): **6 de 6 páginas dentro do teto de 1.400**, home a **1.365 px**, batendo com os 1.366 px que a Fundação mediu em 30/11 — o que **reconfere pela 19.4(c)** o fecho do item 1 daquele dia. A nuvem da Sentinela mediu **1.456 px** nas mesmas páginas porque `fonts.gstatic.com` responde **000** no egresso dela: é o ramo `NAO SABIDO` de fonte reserva, nascido em 30/11, funcionando exatamente como foi escrito.

**O TESTE DE VIDA DA 25.4: 15 LEITURAS NUMA PASSADA, 14 COM VEREDITO.** Pelo contorno autorizado (abrir a `url_produto` crua, **nunca** o link de afiliado). A rota do contrato (`api/v4/pdp/get_pc`) foi **recusada pelo classificador pela quinta ronda seguida**.

- **rodametria — 10 fichas e 3 buscas: 0 morta, 0 esgotada, 0 "Não Listado", 0 "de férias", 0 intestável, 0 CAPTCHA.** As três buscas do piso devolveram 14 cartões com preço cada. **Mas 4 divergências de preço em 10 fichas, com o banco de DOIS dias:** `20998008328` banco R$ 3.600,00 × loja hoje **R$ 2.486,99** (**−30,9%**, e é o anúncio de onde sai o **teto da faixa publicada**), `21599581551` R$ 3.500,00 × **R$ 2.499,99** (−28,6%), `58200647160` R$ 2.259,78 × R$ 2.239,99 (−0,9%), `22294726082` R$ 1.565,25 × R$ 1.584,02 (+1,2%). Casaram no centavo: 6 de 10. **O teto de 7 dias do `teste-cadencia-de-recoleta.py` está VERDE e não viu nada** — idade não é a grandeza que ele queria limitar. Despacho no `PROMPT.md` da ilha, 2 itens.
- **robometria — as fichas mortas do despacho de 20/11, retestadas: 1 segue morta há 12 dias, 2 sem veredito hoje.** `xiaomi-b112-ch` (`58212272304`), o **primeiro** cartão de `/pecas/filtros/xiaomi/`, serve hoje **"Não Listado" + "de férias"**, sem estoque — morta desde 20/11. `electrolux-kit-performance-erb30` (`21797973368`), que ressuscitou em 30/11, **não pôde ser lida hoje**: a Shopee redirecionou para `/verify/captcha?...&scene=crawler_item`, e a Sentinela é proibida de resolver CAPTCHA — **não medido hoje**, nem vivo nem morto. `xiaomi-s40` (`22995152053`) ficou **não medido hoje por falta de endereço**: o id não aparece em `ilhas/robometria/dados/pecas.json`, que é o único arquivo de banco daquela ilha que respondeu no raw nesta passada, então a ronda não tinha de onde tirar a `url_produto` — e a 25.4 proíbe chegar à ficha pelo link de afiliado. Fica como estava no despacho de 20/11, e quem reservar a robometria diz em que arquivo aquele registro mora.

**O PISO DA 25.2 NA ILHA EM FOCO, CONTADO E NÃO ESTIMADO:** nos **32 registros servidos** de `ilhas/rodametria/dados/vitrine-de-produto.json`, **32 de 32** têm `url_produto`, `url_busca`, `url_busca_produto`, `shop_id` e `item_id` — **zero intestável e zero sem piso**. `/veiculos/moto-eletrica/`, a página de 823 mil buscas/mês, segue com 1 anúncio que serve, abaixo do piso de 3 da 30.2, na caixa de ausência honesta **e servindo o link de busca** no corpo: a **25.2-c está cumprida**, e isto é reconferência do conserto de 19/11.

**O QUE MAIS FOI MEDIDO NA ILHA EM FOCO E ESTÁ VERDE, para ninguém gastar passada reconferindo:** zero `&#038;` dentro de `<script>` nas 11; JSON-LD parseando nas 11; breadcrumb em toda página interna (home sem, e está certo); favicon próprio e `aria-expanded`/`aria-controls` nas 11; corpo sem metadado YAML; **zero imagem sem `alt`**; **zero página órfã** — e isto medido na direção que a **16.9(b)** exige, a de **quem aponta**: as três filhas de `/veiculos/` recebem **5 links de miolo cada**, um deles da mãe e os outros de irmãs, e as institucionais 3 a 5; console **silencioso** nas 11 em dois navegadores; rolagem horizontal zero nas 11; menu abrindo e fechando em 4 de 4 amostradas; **VOZ sem palavra proibida** em título nem primeiro parágrafo nas 11; **9 de 9 contas das três ferramentas certas na mão**.

**A LINHA PEQUENA E HONESTA DAS TRÊS ILHAS FORA DO FOCO:** a observação de 30/11 sobre as cinco páginas institucionais com menos de 2 links de entrada de miolo (`/sobre/` na robometria, `/sobre/` e `/politica-de-privacidade/` na aquametria, `/sobre/` e `/contato/` na clubedomosaico) **não foi remedida hoje** — a varredura de hoje nessas três ilhas foi de HTTP e de portas. É 19.2 por ser escolha entre duas leituras defensáveis da 16.1, e é **NORMAL**, não ALTA.

**O CAMPO AUSENTE DA SEÇÃO 2 QUE AINDA ESPERA:** a `ohmetria` segue sem `ultima_ronda` e sem `bloqueada_por` no cabeçalho, e é a única — conferido hoje nos quatro cabeçalhos que esta ronda abriu.

## Despachos abertos

| ilha | onde | o que é | aberto há |
|---|---|---|---|
| rodametria | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-12-02** (2 itens: recoletar as duas consultas e recontar faixa e mediana, porque o teto publicado de R$ 3.600,00 já não existe na loja; e fazer o portão de cadência medir **divergência** e não só idade) | 0 dia |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-30 (ronda técnica)** — os três itens **FECHADOS** pela Fundação em 30/11, e o item 1 reconferido hoje pela 19.4(c): não houve regressão de pixel | — |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-25 (leitura semanal)**: 1 impressão em sete dias, nenhuma URL nova | 7 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-23**: itens 1 a 3 fechados; fica o item 4, gesto do Raphael | 9 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-18 (ronda técnica)**: itens 1 a 4 fechados; fica o item 5, gesto do Raphael | 14 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-18 (leitura semanal)**: ficam o item 2 (os 5 links do Mercado Livre) e o 3-b (egresso de `rodametria.com.br`) | 14 dias |
| rodametria | `PROMPT.md` | **FUNDAÇÃO PARA O RAPHAEL — 2026-11-17, ALTA**: o `.htaccess` da raiz e a decisão sobre o token | 15 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-11 (leitura semanal)** | 21 dias |
| rodametria | `dados/despachos.md` | **ALTA de 28/10** — a lista única da 34.5 dos gestos que travam a ilha em foco | 35 dias |
| robometria | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-11-20** (6 itens) — o item 1 cumprido pelo mercado em 30/11; **o item 2 segue sendo link de compra morto servido no ar** (`58212272304`, "Não Listado" + "de férias", retestado hoje), o item 3 é o par perdido de `22995152053`, e o 5 é o piso da 25.2 ausente em 3 das 4 telas | 12 dias |
| robometria | `PROMPT.md` | **SENTINELA 2026-11-18 (leitura semanal)**: item 1 fechado; o item 2 (URL Inspection em `/pecas/`) é pedido ao Raphael | 14 dias |
| clubedomosaico | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-11-27** (8 itens, 4 deles ALTA) — **nenhum deles pode chegar ao ar enquanto o Sync estiver desligado** | 5 dias |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-11-25 (leitura semanal)**: 10 itens, 2 ALTA | 7 dias |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-11-18 (leitura semanal)** | 14 dias |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-11-11, ALTA** — itens 1 e 2 fechados em 12/11; ficam 3, 4 e 5 | 21 dias |
| clubedomosaico | `dados/despachos.md` (raiz) | peças repetidas na loja | 21 dias |
| aquametria | `PROMPT.md` | **SENTINELA 2026-11-11 (leitura semanal)**: fila de ROI para quando a ilha sair do modo de medição | 21 dias |
| ohmetria / jornadafly | `PROMPT.md` | despachos de NASCIMENTO (carregam a fila inteira; pela 18.2 não cabem como despacho) | — |

*(Os dias saem da data no título de cada despacho, contra 02/12. As linhas das ilhas que não são a desta ronda foram lidas dos títulos no repositório, não remedidas abertura por abertura — exceto as fichas da robometria, que foram retestadas no ar hoje, com o resultado nas linhas acima.)*

## Precisa do Raphael

1. **A DECISÃO SOBRE A CLUBEDOMOSAICO ESTAR FORA DA FÁBRICA.** O Sync dela está desligado desde 19/11 por decisão escrita que só existe no log do site — **e a linha ainda está lá hoje, 13 dias depois**. Ou a decisão entra no repositório (`foco.md`, cabeçalho do `ESTADO.md`, `dados/despachos.md`) e os quatro despachos abertos dela ficam marcados como suspensos, ou o Sync é religado. É a ilha de maior tráfego do Arquipélago recebendo despacho que não pode ser cumprido.
2. **OS 5 LINKS DO MERCADO LIVRE DA RODAMETRIA** — `ilhas/rodametria/dados/links-afiliado-pendentes.md`, pronto desde 11/11: criar a etiqueta `rodametriamotoeletrica`, gerar os 5 links de catálogo e colar na coluna `url`. O gerador do ML tem reCAPTCHA e não responde a script (25.6). **21 dias.**
3. **`*.gov.br` NA LISTA DE DOMÍNIOS PERMITIDOS DA CONTA**, que destrava a camada de habilitação da F1 da rodametria. **35 dias.**
4. **`rodametria.com.br` NOS DOMÍNIOS ADICIONAIS PERMITIDOS DA CONTA.** Sem ele a linha de indexação daquela ilha fica em `n/d`, porque o ambiente das MÃOS não alcança o domínio. **28 dias.**
5. **ABRIR NO CHROME A SERP DAS DUAS CONSULTAS `nao-medida` DA RODAMETRIA** (30.8: a nuvem não vê a SERP brasileira). **33 dias.**
6. **RODAR A ROTINA *PAUTA DAS ILHAS* NA RODAMETRIA**, que nunca rodou nessa ilha.
7. **O CHAMADO NA HOSTGATOR, com a frase da 29.5(b) e a série anexada.** **A notícia de hoje é ruim e o chamado fica mais caro: a robometria caiu em 01/12 às 04h51Z, a décima terceira queda do Arquipélago**, depois de dez dias limpos. A cura automática a levantou sozinha — e a 29.5 proíbe tratar reparo como solução.
8. **A DECISÃO SOBRE O TOKEN DO SYNC DA RODAMETRIA** (aberta desde 05/11). Nas irmãs o token está no `PROMPT.md`; nessa, não. **Não medido hoje.**
9. **A URL INSPECTION DE `/pecas/` DA ROBOMETRIA** — quatro páginas em "Discovered - currently not indexed", solicitação manual recusada por cota de conta em 14/10. **Não medido hoje.**
10. **O NOME DAS DUAS PEÇAS NOVAS DA LOJA DA CLUBEDOMOSAICO.** `/loja/bandejas/` e `/loja/bandejas-2/` são peças diferentes com o mesmo nome. É cadastro da artesã no WordPress, e a 19.3 proíbe a Sentinela mexer por lá. **Não medido hoje.**

## Consertos das últimas 24 h (lista mecânica da 19.1)

**Zero, e a causa é que não apareceu defeito da lista 19.1.** É a **décima segunda ronda técnica seguida da rodametria com zero conserto**, e a leitura de 16/11 segue valendo: já não nasce defeito mecânico de casca nessa ilha. O que nasce agora é **dado do banco envelhecendo mais rápido que o portão que o vigia** — o achado único de hoje, despachado com dois itens. Nas três ilhas fora do foco a passada mediu HTTP e portas e relatou, sem abrir bloco, como a 1.2 manda.
