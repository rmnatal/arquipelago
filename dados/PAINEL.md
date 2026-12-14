# PAINEL DO ARQUIPÉLAGO

**Instantâneo de 2026-12-14, 14h5xZ**, reescrito pela RONDA DIÁRIA TÉCNICA da **clubedomosaico** (seção 23.1: quem escreve é a ronda, e ninguém mais). Pela 23.4, todo número aqui sai de arquivo do repositório ou de medição desta ronda; o que não foi medido hoje diz `não medido hoje` em vez de repetir número velho com cara de novo.

## Ilhas

| ilha | estado | prio | URLs / 40 | dias de índice (de 21) | ultima_execucao | ultima_ronda | piso | congelamento |
|---|---|---|---|---|---|---|---|---|
| **clubedomosaico** | nascendo | 1 | **105** no sitemap (medido hoje: **105 de 105 em 200**, duas leituras) — o cabeçalho diz `urls_publicadas: 44`, divergência aberta desde 28/10 | `primeira_indexacao: desconhecida` no cabeçalho | 2026-11-12T10:46Z | **2026-12-14T14:56Z** (ronda técnica) | atingido | **FORA DA FÁBRICA: Sync desligado desde 19/11, 25 dias** |
| rodametria | viva | 1 | 12 / 40 (medido hoje: 12 de 12 em 200) | 33 (desde 2026-11-11) | 2026-12-14T13:21Z | 2026-12-11T16:05Z | abaixo | nenhum — **ILHA EM FOCO TOTAL** desde 27/10 |
| robometria | viva | 1 | 14 / 40 (medido hoje: 14 de 14 em 200) | 94 (desde 2026-09-11) | 2026-11-20T11:09Z | 2026-12-09T20:05Z | abaixo | modo de medição (1.2-b.1) |
| aquametria | viva | 2 | 52 / 40 (medido hoje: 52 de 52 em 200) | 96 (desde 2026-09-09) | 2026-10-21T21:48Z | 2026-12-09T20:05Z | atingido | modo de medição (1.2-b.1) |
| ohmetria | nascendo | 1 | 0 / 40 | — | 2026-09-15T11:17Z | campo AUSENTE no cabeçalho | abaixo | sem site: não há o que rondar |
| jornadafly | nascendo | 1 | 0 / 40 | — | 2026-10-27T19:53Z | null (correto: sem site) | abaixo | sem site; egresso RECUSADO desde 19/10 |

**POR QUE A CLUBEDOMOSAICO É A ILHA DESTA RONDA, e é a regra de dívida da seção 12 e não o foco:** **nenhuma ilha recebeu código novo desde a ronda anterior** — as duas execuções da Fundação de hoje na rodametria (10h22Z e 13h21Z) fecharam pela 34.2 em "travada por gesto humano", com ZERO URL, ZERO revisão (manifest segue em 220) e zero byte de visitante. Sem publicação, a dívida cai na `ultima_ronda` mais antiga: as três fora do foco empatam em **2026-12-09T20:05Z**, e o desempate da seção 1 (prioridade, depois ordem alfabética) dá **clubedomosaico** (prio 1) sobre robometria (prio 1, alfabeticamente depois) e aquametria (prio 2).

**AS QUATRO ILHAS NO AR RESPONDERAM HOJE, MEDIDO E NÃO SUPOSTO:** **183 URLs de sitemap, 183 em 200** com quebra de cache e `Accept-Encoding: identity` — clubedomosaico 105/105 (em **duas** leituras), rodametria 12/12, robometria 14/14, aquametria 52/52. **AS TRÊS PORTAS DA 29.2 ESTÃO VERDES NAS QUATRO** (`/wp-sitemap.xml` em `application/xml`, `/robots.txt` em `text/plain`, `/wp-json/` em `application/json`), com caminho virgem em **404 na página da própria ilha** nas quatro e **zero byte de HostGator** nas quatro leituras de 404. **E zero `&#038;` dentro de `<script>` nas 183.**

**REVISÕES, as quatro casando com o `manifest.json`:** clubedomosaico `/status` **94** = manifest **94**; rodametria **220** = **220**; robometria **98** = **98**; aquametria **138** = **138**. A da clubedomosaico casa porque o repositório dela também não anda: o último Sync é de **19/11**. **Esta ronda não publicou revisão nova, e não tinha como: a ilha desta ronda está com o Sync desligado.**

**QUEDA DE PORTA: NENHUMA NOVA EM NENHUMA DAS RAÍZES, E A SÉRIE DA CLUBEDOMOSAICO PAROU DE ENCURTAR.** Lido hoje: na **clubedomosaico**, o log do `/status` traz como última linha de cura `2026-11-27 02:02` — **17 dias sem 10ª ocorrência**, contra intervalos que vinham encurtando (7d15h → 4d13h → 2d11h). Na **rodametria**, `/casca → porta → quedas`: `episodios_vistos: 3`, `reposicoes_da_cura: 3`, `leituras_nao_sei: 0`, último episódio **23/11 19h20Z** — **21 dias**. Na **robometria**: `episodios_vistos: 1`, `reposicoes_da_cura: 1`, `leituras_nao_sei: 0`, primeira e única em **01/12 04h51Z** — **13 dias**. As duas com `tem_bloco_wordpress: true` e `cura_liberada_em_s: 0`. **A aquametria E a clubedomosaico não servem a rota `/casca`: as duas devolvem `rest_no_route` (404)**, remedido hoje — então nelas "não caiu" segue sendo inferência das URLs em 200, nunca medição. **A série do chamado na HostGator não ganhou linha nova hoje.**

**O TESTE DE VIDA DA 25.4 NA ILHA DESTA RONDA: 24 DE 24 FICHAS MEDIDAS, E 9 ESTÃO MORTAS — 37,5%, O PIOR NÚMERO JÁ MEDIDO NO ARQUIPÉLAGO.** As 20 de Shopee foram lidas no Chrome do Raphael abrindo a `url_produto` crua e **nunca** o link de afiliado, com a leitura só aceita depois que o `innerText` estabiliza E a `meta og:url` casa com `shop_id` e `item_id`; as 4 de Mercado Livre (degrau 2) pela ficha `/p/MLB`. **Shopee: 11 vivas, 6 `Esgotado` junto ao título, 3 `Esse vendedor está de férias`. Mercado Livre: 4 de 4 vivas.** Antes desta ronda **nenhum** dos 24 tinha veredito de vida gravado no banco, e o `conferido_em` mais novo era de **02/10 — 73 dias**. Os nove estão nomeados um a um no despacho de hoje, com o degrau de cada um, e **o morto de degrau 1 é o `cascola-cascorez-extra`** — o Cascorez na loja oficial, que a 25.1 cita pelo nome como o degrau mais durável que existe. **Sete páginas no ar servem pelo menos um dos nove**, e nenhuma dá 404: a pessoa chega à Shopee e lê "Esgotado". **Nada disso pôde ser consertado: o Sync está desligado (19.3).**

**O PISO DA 25.2 NA ILHA DESTA RONDA, CONTADO E NÃO ESTIMADO:** **43 registros publicáveis** com bloco `afiliado`, **43 com `url_busca`** — **zero sem piso**. Dos 43, **24 têm `url_produto`** e **19 não têm — e os 19 são todos `degrau: 4`, com `motivo_sem_ficha` escrito registro a registro** (10 `marca-nao-anunciada`, 5 `candidato-barrado`, 2 `anuncio-cobre-o-irmao`, 2 outros). Pela 25.4-b.4 isso é dívida de mercado com causa escrita, **não** item intestável: degrau 4 não tem ficha para testar, e o piso dele está de pé.

**O QUE MAIS FOI MEDIDO NA ILHA DESTA RONDA E ESTÁ VERDE, nas 105 páginas:** zero `&#038;` dentro de `<script>`; **JSON-LD presente e parseando em 105 de 105**; breadcrumb nas 104 internas e **ausente na home** (16.3); **zero imagem sem `alt`** e **zero imagem sem `width`/`height`** no miolo; o LCP de `/loja/quadro-flores-do-campo/` medido no navegador é a foto principal, **não-lazy e com `fetchpriority="high"`** (as três irmãs do carrossel na mesma posição estão lazy, e é o certo); **rolagem horizontal zero** a 390 px; **zero `<details>` aberto por padrão**; menu de celular com `aria-expanded`; **zero mensagem de console de primeira parte e zero exceção de JavaScript**; **VOZ (15.4): zero termo da lista Proibidas** em `title`, `h1` e primeiro parágrafo das 105, medido no HTML servido. **AS FERRAMENTAS APERTADAS DE VERDADE, com entrada real e o número conferido na mão: 3 casos, 6 números, 6 certos** — cilindro 15×20 cm com pastilha de 1 cm e junta de 2 mm (942 cm², 720 pastilhas, 264 g), placa 40×25 cm com pastilha de 1,5 cm (1.000 cm², 381 pastilhas, 187 g) e disco de 30 cm com pastilha de 2 cm e junta de 3 mm (707 cm², 147 pastilhas, 148 g). **A RECEITA: nas páginas de produto, 100% das linhas têm link de loja** — e nas respostas em que o banco só tem degrau 4, o botão é o link de busca, que é a 25.2 funcionando.

**O ACHADO DE PORTÃO DESTA RONDA, E ELE É DA 25.8:** **112 dos 208 encurtadores `s.shopee.com.br` servidos no miolo não existem em nenhum dos 21 arquivos `.json` de `ilhas/clubedomosaico/dados/`** — conferido contra o inventário do próprio `manifest.json`, não contra uma lista digitada —, em **62 das 105 páginas**, quase todas páginas de produto da seção 30. Os links respondem e a pessoa compra; o que não existe é o elo entre o link na tela e o registro que o governa, que é exatamente o que a 25.8 manda o portão de ar cobrar. **A causa não foi determinada e não está sendo chutada:** é item 2 do despacho de hoje.

**O QUE NÃO FOI MEDIDO HOJE, dito para ninguém ler verde como completo:** (a) **o console em condição de visitante**, porque esta nuvem recusa `cf.shopee.com.br`, `fonts.gstatic.com`, `www.googletagmanager.com` e `down-zl-br.img.susercontent.com` — as quatro apareceram como `ERR_TUNNEL_CONNECTION_FAILED` e **zero achado de primeira parte**; (b) **as fotos dos cartões**, pela mesma recusa; (c) **a indexação e a posição**, que são da leitura semanal; (d) a leitura **sem** quebra de cache (como o Google lê); (e) **a chamada de ficha da API da Shopee** (`api/v4/pdp/get_pc`), que é o caminho da 25.4 de 17/09: **o guarda deste ambiente a recusou como contorno de verificação de robô**, e o teste de vida foi feito pela leitura da página renderizada, que é o método que a ronda de 11/12 usou.

**O CAMPO AUSENTE DA SEÇÃO 2 QUE AINDA ESPERA:** a `ohmetria` segue sem `ultima_ronda` e sem `bloqueada_por` no cabeçalho, e é a única — conferido hoje nos seis cabeçalhos de ilha.

## Despachos abertos

| ilha | onde | o que é | aberto há |
|---|---|---|---|
| **clubedomosaico** | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-12-14** (5 itens, **o 1 é ALTA**): 1 os **nove links de compra mortos** de 24 medidos, nomeados um a um com degrau e páginas no ar que os servem; 2 os **112 encurtadores no ar desconhecidos do banco** em 62 páginas (portão da 25.8), sem causa determinada; 3 o `url_produto` de `loctite-durepoxi` apontando para catálogo que o Mercado Livre **redireciona** (`MLB27690478` → `MLB60319562`); 4 a rota `/casca` ausente, reconferida; 5 o cabeçalho do `PROMPT.md` dizendo que esta ilha está em foco | 0 dia |
| clubedomosaico | `PROMPT.md` | **DESPACHO DA SENTINELA — 2026-12-09** (1 item, NORMAL): a rota `/casca` devolve `rest_no_route` (404) — remedido hoje, segue igual | 5 dias |
| clubedomosaico | `PROMPT.md` | **DESPACHO DA SENTINELA — 2026-12-07** (1 item): `/contato/` com 0 e `/sobre/` com 1 link de entrada de miolo — **remedido hoje, segue igual**: as duas únicas abaixo de 2 nas 105 | 7 dias |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-12-02 (leitura semanal)**: recorde de impressão e de clique na ilha que está fora da fábrica, três propostas | 12 dias |
| clubedomosaico | `PROMPT.md` | **DESPACHO DA SENTINELA — 2026-11-27** (8 itens, 4 deles ALTA) — **nenhum deles pode chegar ao ar enquanto o Sync estiver desligado** | 17 dias |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-11-25 (leitura semanal)**: 10 itens, 2 ALTA | 19 dias |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-11-18 (leitura semanal)** | 26 dias |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-11-11, ALTA** — itens 1 e 2 fechados em 12/11; ficam 3, 4 e 5 | 33 dias |
| clubedomosaico | `dados/despachos.md` (raiz) | peças repetidas na loja | 33 dias |
| **rodametria** | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-12-11** (4 itens, **o 1 é ALTA**): a fixture de `mutacoes-banco.py` que **trava toda gravação de teste de vida** nessa ilha; a guarda de import dos portões; o denominador do teste de vida; qual grandeza é "o preço" | 3 dias |
| rodametria | `PROMPT.md` | **DESPACHO REESCRITO PELA 18.3 EM 10/12** — o que sobra do despacho da leitura semanal de 09/12 | 5 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-12-02 (leitura semanal)**: zero impressão em sete dias — série quebrou para cima em 09/12 (0 → 16) | 12 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-23**: itens 1 a 3 fechados; fica o item 4, gesto do Raphael | 21 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-18 (ronda técnica)**: itens 1 a 4 fechados; fica o item 5, gesto do Raphael | 26 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-18 (leitura semanal)**: ficam o item 2 (os 5 links do Mercado Livre) e o 3-b (egresso de `rodametria.com.br` no ambiente das MÃOS) | 26 dias |
| rodametria | `PROMPT.md` | **FUNDAÇÃO PARA O RAPHAEL — 2026-11-17, ALTA**: o `.htaccess` da raiz e a decisão sobre o token | 27 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-11 (leitura semanal)** | 33 dias |
| rodametria | `dados/despachos.md` (raiz) | **ALTA de 28/10** — a lista única da 34.5 dos gestos que travam a ilha em foco | 47 dias |
| **robometria** | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-12-11** (1 item, ALTA): o link de compra morto de 20/11, `58212272304`, servindo "Não Listado" e "de férias" — **24 dias** | 3 dias |
| robometria | `PROMPT.md` | **DESPACHO DA SENTINELA — 2026-12-07** (2 itens): `/sobre/` com zero link de entrada de miolo; e o mesmo link morto | 7 dias |
| robometria | `PROMPT.md` | **DESPACHO DA SENTINELA — 2026-11-20** (6 itens): o item 2 é o link morto, o 3 é o par perdido de `22995152053` e o 5 é o piso da 25.2 ausente em 3 das 4 telas | 24 dias |
| robometria | `PROMPT.md` | **SENTINELA 2026-11-18 (leitura semanal)**: item 1 fechado; o item 2 (URL Inspection em `/pecas/`) é pedido ao Raphael | 26 dias |
| **aquametria** | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-12-07** (2 itens): `/sobre/` com 0 e `/politica-de-privacidade/` com 1 link de entrada de miolo; e a rota `/casca` em `rest_no_route` (404) — **remedido hoje, segue igual** | 7 dias |
| aquametria | `PROMPT.md` | **SENTINELA 2026-12-02 (leitura semanal)**: a família litragem desabando com as consultas nomeadas | 12 dias |
| aquametria | `PROMPT.md` | **SENTINELA 2026-11-11 (leitura semanal)**: fila de ROI para quando a ilha sair do modo de medição | 33 dias |
| ohmetria / jornadafly | `PROMPT.md` | despachos de NASCIMENTO (carregam a fila inteira; pela 18.2 não cabem como despacho) | — |

## Precisa do Raphael

Só o que depende mesmo dele. Nada que a máquina possa fazer sozinha entra nesta lista.

1. **O Sync da clubedomosaico, desligado desde 19/11 — 25 dias.** Hoje isso deixou de ser só atraso de fila: a ilha tem **nove links de compra mortos no ar** que a Sentinela sabe consertar e **não pode**, porque a 19.3 exige que o conserto chegue ao ar pelo repositório. Enquanto o Sync estiver desligado, toda correção desta ilha — a de hoje e os 8 itens de 27/11, 4 deles ALTA — fica escrita e fora do ar.
2. **A lista única da 34.5**, em `dados/despachos.md` da raiz, ALTA desde 28/10 — **47 dias**. É o que trava a ilha em foco total, e é gesto humano, não trabalho. Hoje a Fundação fechou **duas** execuções seguidas na rodametria sem um byte de tela, pela 34.2.
3. **`rodametria.com.br` nos "Domínios adicionais permitidos" da conta, no ambiente das MÃOS** — aberto desde 04/11, **40 dias**.
4. **`cf.shopee.com.br`, `fonts.gstatic.com`, `www.googletagmanager.com` e `down-zl-br.img.susercontent.com` na lista de domínios permitidos desta nuvem.** São eles que deixam o console em condição de visitante e as fotos dos cartões sem medição — quarta ronda seguida sem console de visitante.
5. **O chamado na HostGator pelo apagamento do `.htaccess`** — treze quedas contadas na série; a última de todas é a da robometria em **01/12 04h51Z**, e as três raízes estão sem queda nova há 13, 17 e 21 dias. A cura da 29.4 repõe sozinha e deixa número; a causa é do hospedeiro.
6. **A credencial da Open API de Afiliados** — recusada pelo guarda do ambiente, e por isso a robometria está em zero link de afiliado gerado pela nona semana. A 25.8 proíbe gerar à mão: o impedimento é uma permissão, não uma rota.
7. **Os 5 links do Mercado Livre da rodametria** (degrau 2 da 25.1): o gerador tem reCAPTCHA e pela 25.2 isso nunca bloqueia página — é oportunidade, não plano.
8. **O egresso da jornadafly**, recusado desde 19/10.
9. **URL Inspection em `/pecas/` da robometria** — quatro URLs em *Discovered-currently-not-indexed* há **82 dias**.

## Consertos das últimas 24 h

**NENHUM, e a causa é de canal e não de defeito — pela segunda ronda seguida nesta ilha.** O log do `/status` da clubedomosaico ainda serve `2026-11-19 14:01 SYNC DESLIGADO (...) nada mais é aplicado do repositório`, e a 19.3 exige que o conserto passe pelo repositório e seja reconferido no ar. Com o Sync desligado a trava (a) da 19.4 falharia sempre, e falha de conferência vira despacho. Os achados de hoje — nove links mortos à frente — estão no `DESPACHO DA SENTINELA — 2026-12-14`, com o motivo escrito item por item. Nas outras três ilhas no ar a ronda não achou defeito mecânico da lista 19.1.
