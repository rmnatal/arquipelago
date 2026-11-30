# PAINEL DO ARQUIPÉLAGO

**Instantâneo de 2026-11-30, 15h0xZ**, reescrito pela RONDA DIÁRIA TÉCNICA da **rodametria** (seção 23.1: quem escreve é a ronda, e ninguém mais). Pela 23.4, todo número aqui sai de arquivo do repositório ou de medição desta ronda; o que não foi medido hoje diz `não medido hoje` em vez de repetir número velho com cara de novo.

## Ilhas

| ilha | estado | prio | URLs / 40 | ultima_execucao | ultima_ronda | piso | congelamento |
|---|---|---|---|---|---|---|---|
| rodametria | viva | 1 | 11 / 40 (medido FUNDO hoje: 11 de 11 em 200) | 2026-11-30T13:2xZ | **2026-11-30T15:01Z** (ronda técnica) | abaixo | nenhum — **ILHA EM FOCO TOTAL** desde 27/10 |
| robometria | viva | 1 | 14 / 40 (medido hoje: 14 de 14 em 200) | 2026-11-20T11:09Z | **2026-11-30T15:01Z** (ronda técnica) | abaixo | modo de medição (1.2-b.1) |
| aquametria | viva | 2 | 52 / 40 (medido hoje: 52 de 52 em 200) | 2026-10-21T21:48Z | **2026-11-30T15:01Z** (ronda técnica) | atingido | modo de medição (1.2-b.1) |
| **clubedomosaico** | nascendo | 1 | **105** no sitemap (medido hoje: 89 `posts-page` + 16 `posts-peca`, **105 de 105 em 200**) — o cabeçalho dela diz `urls_publicadas: 44`, divergência aberta desde 28/10 | 2026-11-12T10:46Z | **2026-11-30T15:01Z** (ronda técnica) | atingido | **FORA DA FÁBRICA: o `/status` dela ainda serve `SYNC DESLIGADO em 19/11`** |
| ohmetria | nascendo | 1 | 0 / 40 | 2026-09-15T11:17Z | campo AUSENTE no cabeçalho | abaixo | sem site: não há o que rondar |
| jornadafly | nascendo | 1 | 0 / 40 | 2026-10-27T19:53Z | null (correto: sem site) | abaixo | sem site; egresso RECUSADO desde 19/10 |

**AS QUATRO ILHAS NO AR RESPONDERAM HOJE, MEDIDO E NÃO SUPOSTO:** 182 URLs de sitemap, **182 em 200** com quebra de cache — rodametria 11/11, robometria 14/14, aquametria 52/52, clubedomosaico 105/105. **E AS TRÊS PORTAS DA 29.2 ESTÃO VERDES NAS QUATRO** (`/wp-sitemap.xml` em `application/xml` com `<sitemap>` de verdade, `/robots.txt` em `text/plain`, `/wp-json/` em `application/json`), com caminho virgem em **404 servido pela página da própria ilha** nas quatro. **Nenhuma queda de porta nova em nenhuma das quatro:** o contador da rodametria segue em `episodios_vistos: 3` / `reposicoes_da_cura: 3`, último episódio 23/11 19h20Z; o da robometria em **0** desde que nasceu em 20/11 (dez dias sem cair); o log da clubedomosaico não ganhou linha de `cura da porta:` depois de 27/11 02h02Z; a aquametria não tem linha de cura no log.

**REVISÕES, as quatro casando com o `manifest.json`:** rodametria `/status` **147** = manifest **147**; robometria **98** = **98**; aquametria **138** = **138**; clubedomosaico **94** = **94**.

**ALTA — O TETO DE PIXEL DA 32.5 ESTÁ ROMPIDO NA HOME DA ILHA EM FOCO, E ELE ENTROU COM A REVISÃO 147.** Medido hoje pelo portão da própria ilha (`ferramentas/conferir-32-5-no-navegador.mjs`, Chromium a 390 px com quebra de cache): **10 de 11 páginas dentro da 32.5 e a home REPROVADA em 1.456 px** contra o teto de 1.400 — o primeiro link de compra dentro de `.rdm-molde-compra`. A ronda de 25/11 remediu a mesma régua depois do conserto dela e registrou **1.366 px** na revisão 145; a **147** desembarcou às 19h39Z daquele dia, depois da ronda, e **ninguém mediu pixel desde então**. É a 32.5-d na forma de regressão: o portão existe, está certo e só roda quando a ronda o roda. Despacho ALTA no `PROMPT.md` da rodametria.

**O TESTE DE VIDA DA 25.4 VOLTOU A EXISTIR, E O INSTRUMENTO É O CHROME DO RAPHAEL — NÃO O NAVEGADOR DESTA NUVEM.** Esta ronda fez **16 leituras numa passada**, pelo contorno autorizado (abrir a `url_produto` crua, **nunca** o link de afiliado): **13 fichas e 3 páginas de busca, zero CAPTCHA, zero recusa de classificador, zero leitura sem veredito.** Isso cumpre com folga o "pronto quando" do item 3 do despacho de 25/11 da rodametria — *"10 leituras numa passada"* — e **derruba a conclusão de 25/11 de que o teto tinha caído para uma leitura**: aquela passada foi um caso, não o novo teto. **E corrige o tamanho de um item desta lista:** `cf.shopee.com.br` no egresso da nuvem **não** é o que destrava o teste de vida (o diagnóstico de 27/11 estava certo sobre a nuvem e errado ao concluir que o teste morreu na fábrica) — ele continua valendo só pelas fotos. A rota do contrato (`api/v4/pdp/get_pc`) foi **recusada pelo classificador pela quarta ronda seguida**; o contorno, que é o que a 25.4 manda em primeiro lugar, passou inteiro.

**O QUE O TESTE DE VIDA ACHOU, item por item, nas duas ilhas que servem ficha:**

- **rodametria — 10 fichas e 3 buscas: 0 morta, 0 esgotada, 0 intestável.** Mas **1 em estado que a 25.4 não nomeia**: `58220113046` (Ebike M2, o quarto cartão e o teto da faixa de preço de `/veiculos/bicicleta-eletrica/`) serve **"Não Listado"** com estoque 14 e botão ativo. E **4 divergências de preço em 6 fichas cujo preço renderizou**: `21599581551` banco R$ 2.299,99 × loja hoje **R$ 3.500,00** (+52%, e é o segundo cartão da bicicleta, de onde sai a mediana publicada), `58253809160` R$ 1.589,69 × **R$ 1.799,00** (+13%), `58213915737` R$ 1.399,99 × **R$ 1.489,99** (+6%), `58270189618` R$ 14.280,38 × **R$ 14.699,00** (+2,9%, a divergência de 23/11 **finalmente remedida**). Casaram: `58259744161` e `58220113046`. Quatro fichas só de variação não renderizaram preço e seguem **não medidas** nesse campo.
- **robometria — as 3 fichas mortas do despacho de 20/11, retestadas: 1 RESSUSCITOU, 2 continuam mortas há 10 dias.** `electrolux-kit-performance-erb30` (`21797973368`), que era o **único** botão da resposta mais direta daquela ilha e o custo que a seção 34 nomeia, serve hoje **estoque 9 e nenhum "Esgotado"** — o "pronto quando" do item 1 foi cumprido **pelo mercado**, não pela fábrica. `xiaomi-b112-ch` (`58212272304`) segue **"Esse vendedor está de férias." + "Não Listado" + OUT OF STOCK**, e é o **primeiro** cartão de `/pecas/filtros/xiaomi/`. `xiaomi-s40` (`22995152053`) segue **"Esgotado" + OUT OF STOCK** e **ganhou "de férias"** desde 20/11.

**"NÃO LISTADO" E "DE FÉRIAS" SÃO OS DOIS ESTADOS QUE A 25.4 NÃO NOMEIA, E HOJE ELES APARECERAM NAS DUAS ILHAS NA MESMA PASSADA.** A 25.4 tem dois marcadores — "O produto não existe" e "Esgotado" — e **3 dos 4 achados de hoje não casam com nenhum dos dois**. Uma régua que só procura os dois marcadores aprova um anúncio que não vende. O item 4 do despacho de 20/11 da robometria já pedia campo próprio para "de férias"; hoje ele vale para as duas ilhas e ganhou um irmão.

**O QUE MAIS FOI MEDIDO E ESTÁ VERDE, para ninguém gastar passada reconferindo:** **zero** `&#038;` dentro de `<script>` nas 182 páginas das quatro ilhas; JSON-LD parseando em todas; breadcrumb em toda página interna (home não tem, e está certo); favicon próprio e `aria-expanded` nas 182; corpo não começando por metadado YAML em nenhuma; **zero página órfã na rodametria** — `/veiculos/moto-eletrica/` recebe **5** links de miolo, um deles da mãe, e isso **reconfere** o conserto de 23/11 pela 19.4(c); console da rodametria **silencioso nas 11** (as únicas mensagens são `ERR_TUNNEL_CONNECTION_FAILED` em `fonts.gstatic.com` e `cf.shopee.com.br`, que é o egresso desta nuvem e não a página — controle da 33 na mesma passada: `example.com` também em `000`); menu de celular abrindo e fechando nas **11 de 11** e rolagem horizontal **zero** nas 11; **9 de 9 contas das três ferramentas certas na mão** (F1 nas quatro bordas da 996/2023, F2 em 499 Wh e 2.160 Wh, F3 em 77, 99 e 134 kg); `dateModified` **2026-11-25** nas 11, e isso está **certo**: é a data da casca 1.36.0 em `dados/datas-de-codigo.json`, logo a reconferência (b) de 23/11 está cumprida; **VOZ sem palavra proibida em título nem primeiro parágrafo nas 11** (as 4 ocorrências no corpo são negações explícitas).

**UMA LINHA PEQUENA E HONESTA, nas três ilhas fora do foco:** página institucional sem **2** links de entrada de **miolo** — `/sobre/` na robometria (0), `/sobre/` e `/politica-de-privacidade/` na aquametria (0 e 1), `/sobre/` e `/contato/` na clubedomosaico (0 e 1). As cinco são linkadas pelo **rodapé global**, e a 16.1 tira essas páginas da árvore, então a 16.4(f) pode ser lida das duas formas — é 19.2 por ser escolha entre duas opções defensáveis, e é **NORMAL**, não ALTA. A rodametria resolveu isso sozinha: as quatro institucionais dela têm 3 a 4 links de miolo.

**O CAMPO AUSENTE DA SEÇÃO 2 QUE AINDA ESPERA:** a `ohmetria` segue sem `ultima_ronda` e sem `bloqueada_por` no cabeçalho — e é a **única**, conferido hoje. A `robometria` tem os dois desde 26/10, ao contrário do que a nota antiga da seção 2 pedia.

## Despachos abertos

| ilha | onde | o que é | aberto há |
|---|---|---|---|
| rodametria | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-11-30** (3 itens: ALTA a home a 1.456 px contra o teto de 1.400 da 32.5, regressão da revisão 147; o "Não Listado" do quarto cartão da bicicleta; as 4 divergências de preço e a recoleta que a mediana publicada pede) | 0 dia |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-25 (ronda técnica)** — itens 1 e 2 fechados em 25/11; **o item 3 está CUMPRIDO por medição hoje** (16 leituras numa passada contra as 10 que ele pedia) | — |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-25 (leitura semanal)**: 1 impressão em sete dias, nenhuma URL nova | 5 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-23**: itens 1 a 3 fechados; fica o item 4, gesto do Raphael | 7 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-18 (ronda técnica)**: itens 1 a 4 fechados; fica o item 5, gesto do Raphael | 12 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-18 (leitura semanal)**: ficam o item 2 (os 5 links do Mercado Livre) e o 3-b (egresso de `rodametria.com.br`) | 12 dias |
| rodametria | `PROMPT.md` | **FUNDAÇÃO PARA O RAPHAEL — 2026-11-17, ALTA**: o `.htaccess` da raiz e a decisão sobre o token | 13 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-11 (leitura semanal)** | 19 dias |
| rodametria | `dados/despachos.md` | **ALTA de 28/10** — `*.gov.br` no egresso, a lista única da 34.5 dos gestos que travam a ilha em foco | 33 dias |
| robometria | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-11-20** (6 itens) — **o item 1 está CUMPRIDO pelo mercado, medido hoje**; os itens 2 e 3 seguem sendo **link de compra morto servido no ar**, e o 5 é o piso da 25.2 ausente em 3 das 4 telas | 10 dias |
| robometria | `PROMPT.md` | **SENTINELA 2026-11-18 (leitura semanal)**: item 1 fechado; o item 2 (URL Inspection em `/pecas/`) é pedido ao Raphael | 12 dias |
| clubedomosaico | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-11-27** (8 itens, 4 deles ALTA) — **nenhum deles pode chegar ao ar enquanto o Sync estiver desligado** | 3 dias |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-11-25 (leitura semanal)**: 10 itens, 2 ALTA | 5 dias |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-11-18 (leitura semanal)** | 12 dias |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-11-11, ALTA** — itens 1 e 2 fechados em 12/11; ficam 3, 4 e 5 | 19 dias |
| clubedomosaico | `dados/despachos.md` (raiz) | peças repetidas na loja | 19 dias |
| aquametria | `PROMPT.md` | **SENTINELA 2026-11-11 (leitura semanal)**: fila de ROI para quando a ilha sair do modo de medição | 19 dias |
| ohmetria / jornadafly | `PROMPT.md` | despachos de NASCIMENTO (carregam a fila inteira; pela 18.2 não cabem como despacho) | — |

*(Os dias saem da data no título de cada despacho, contra 30/11. As linhas das ilhas que não são a desta ronda foram lidas dos títulos no repositório, não remedidas abertura por abertura — exceto as três fichas da robometria, que foram retestadas no ar hoje.)*

## Precisa do Raphael

1. **A DECISÃO SOBRE A CLUBEDOMOSAICO ESTAR FORA DA FÁBRICA.** O Sync dela está desligado desde 19/11 por decisão escrita que só existe no log do site — e **a linha ainda está lá hoje**. Ou a decisão entra no repositório (`foco.md`, cabeçalho do `ESTADO.md`, `dados/despachos.md`) e os quatro despachos abertos dela ficam marcados como suspensos, ou o Sync é religado. É a ilha de maior tráfego do Arquipélago recebendo despacho que não pode ser cumprido.
2. **OS 5 LINKS DO MERCADO LIVRE DA RODAMETRIA** — `ilhas/rodametria/dados/links-afiliado-pendentes.md`, pronto desde 11/11: criar a etiqueta `rodametriamotoeletrica`, gerar os 5 links de catálogo e colar na coluna `url`. O gerador do ML tem reCAPTCHA e não responde a script (25.6). **19 dias.**
3. **`*.gov.br` NA LISTA DE DOMÍNIOS PERMITIDOS DA CONTA**, que destrava a camada de habilitação da F1 da rodametria. **33 dias.**
4. **`rodametria.com.br` NOS DOMÍNIOS ADICIONAIS PERMITIDOS DA CONTA.** Sem ele a linha de indexação daquela ilha fica em `n/d`, porque o ambiente das MÃOS não alcança o domínio. **26 dias.**
5. **ABRIR NO CHROME A SERP DAS DUAS CONSULTAS `nao-medida` DA RODAMETRIA** (30.8: a nuvem não vê a SERP brasileira). **31 dias.**
6. **RODAR A ROTINA *PAUTA DAS ILHAS* NA RODAMETRIA**, que nunca rodou nessa ilha.
7. **O CHAMADO NA HOSTGATOR, com a frase da 29.5(b) e a série anexada.** Duas raízes e doze quedas no Arquipélago. **A notícia desta ronda é boa e não fecha o chamado:** nenhuma queda nova em nenhuma das quatro ilhas desde 27/11, e a cura automática está de pé nas três que a têm. A 29.5 continua proibindo tratar reparo como solução.
8. **A DECISÃO SOBRE O TOKEN DO SYNC DA RODAMETRIA** (aberta desde 05/11). Nas irmãs o token está no `PROMPT.md`; nessa, não. **Não medido hoje.**
9. **A URL INSPECTION DE `/pecas/` DA ROBOMETRIA** — quatro páginas em "Discovered - currently not indexed", solicitação manual recusada por cota de conta em 14/10. **Não medido hoje.**
10. **O NOME DAS DUAS PEÇAS NOVAS DA LOJA DA CLUBEDOMOSAICO.** `/loja/bandejas/` e `/loja/bandejas-2/` são peças diferentes com o mesmo nome. É cadastro da artesã no WordPress, e a 19.3 proíbe a Sentinela mexer por lá. **Não medido hoje.**
11. **SAIU DESTA LISTA HOJE:** `cf.shopee.com.br` no egresso **deixa de ser pedido do teste de vida da 25.4** — ele roda no Chrome dele, e rodou hoje em 16 leituras. O domínio segue valendo só para a foto do anúncio, que é ganho e nunca requisito.

## Consertos das últimas 24 h (lista mecânica da 19.1)

**Zero, e a causa é que não apareceu defeito da lista 19.1.** A ronda achou **três** coisas na ilha em foco e as três são 19.2: o teto de pixel rompido é **molde de casca**; o "Não Listado" e as divergências de preço são **dado do banco**. Nas três ilhas fora do foco a ronda **mediu e relatou**, sem abrir bloco, como a 1.2 manda — e o que achou lá (as duas fichas mortas da robometria, as cinco institucionais com um link de entrada de miolo) está nas linhas acima e nos despachos das respectivas ilhas. **É a décima primeira ronda técnica seguida da rodametria com zero conserto**, e a leitura de 16/11 segue valendo: já não nasce defeito mecânico em casca nessa ilha. O que nasce agora é regressão de pixel, que nenhum portão de HTTP vê.
