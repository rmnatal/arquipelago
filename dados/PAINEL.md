# PAINEL DO ARQUIPÉLAGO

**Instantâneo de 2026-12-16, 14h5xZ**, reescrito pela RONDA DIÁRIA TÉCNICA da **robometria** (seção 23.1: quem escreve é a ronda, e ninguém mais). Pela 23.4, todo número aqui sai de arquivo do repositório ou de medição desta ronda; o que não foi medido hoje diz `não medido hoje` em vez de repetir número velho com cara de novo.

## Ilhas

| ilha | estado | prio | URLs / 40 | dias de índice (de 21) | ultima_execucao | ultima_ronda | piso | congelamento |
|---|---|---|---|---|---|---|---|---|
| clubedomosaico | nascendo | 1 | **105** no sitemap (medido hoje: **105 de 105 em 200**) — o cabeçalho diz `urls_publicadas: 44`, divergência aberta desde 28/10 | `primeira_indexacao: desconhecida` no cabeçalho | 2026-11-12T10:46Z | 2026-12-14T14:56Z | atingido | **FORA DA FÁBRICA: Sync desligado desde 19/11, 27 dias** |
| rodametria | viva | 1 | 12 / 40 (medido hoje: 12 de 12 em 200) | 35 (desde 2026-11-11) | 2026-12-16T13:24Z | 2026-12-11T16:05Z | abaixo | nenhum — **ILHA EM FOCO TOTAL** desde 27/10 |
| **robometria** | viva | 1 | 14 / 40 (medido hoje: 14 de 14 em 200) | 96 (desde 2026-09-11) | 2026-11-20T11:09Z | **2026-12-16T14:52Z** (ronda técnica) | abaixo | modo de medição (1.2-b.1) |
| aquametria | viva | 2 | 52 / 40 (medido hoje: 52 de 52 em 200) | 98 (desde 2026-09-09) | 2026-10-21T21:48Z | 2026-12-09T20:05Z | atingido | modo de medição (1.2-b.1) |
| ohmetria | nascendo | 1 | 0 / 40 | — | 2026-09-15T11:17Z | campo AUSENTE no cabeçalho | abaixo | sem site: não há o que rondar |
| jornadafly | nascendo | 1 | 0 / 40 | — | 2026-10-27T19:53Z | null (correto: sem site) | abaixo | sem site; egresso RECUSADO desde 19/10 |

**POR QUE A ROBOMETRIA É A ILHA DESTA RONDA, e é a regra de dívida da seção 12 e não o foco:** **nenhuma ilha recebeu código novo desde a ronda anterior** — a execução da Fundação de hoje na rodametria (13h16Z–13h24Z) fechou pela 34.2 em "travada por gesto humano", a **décima quarta** seguida, com zero URL, zero revisão (manifest segue em **220**) e zero byte de visitante. Sem publicação, a dívida cai na `ultima_ronda` mais antiga: **robometria e aquametria empatavam em 2026-12-09T20:05Z**, e o desempate da seção 1 (prioridade, depois ordem alfabética) deu **robometria** (prio 1) sobre aquametria (prio 2).

**AS QUATRO ILHAS NO AR RESPONDERAM HOJE, MEDIDO E NÃO SUPOSTO:** **183 URLs de sitemap, 183 em 200** com quebra de cache e `Accept-Encoding: identity` — clubedomosaico 105/105, rodametria 12/12, robometria 14/14, aquametria 52/52. **AS TRÊS PORTAS DA 29.2 ESTÃO VERDES NAS QUATRO** (`/wp-sitemap.xml` em `application/xml`, `/robots.txt` em `text/plain`, `/wp-json/` em `application/json`), com caminho virgem em **404 na página da própria ilha** nas quatro e **zero byte de HostGator** nas quatro leituras de 404.

**REVISÕES, as quatro casando com o `manifest.json`:** clubedomosaico `/status` **94** = manifest **94**; rodametria **220** = **220**; robometria **98** = **98**; aquametria **138** = **138**. **Esta ronda não publicou revisão nova e não tinha o que publicar: zero conserto, porque nenhum dos cinco achados é da lista 19.1.**

**QUEDA DE PORTA: NENHUMA NOVA EM NENHUMA DAS RAÍZES.** Lido hoje: **clubedomosaico** — última linha de cura do log do `/status` em **2026-11-27 02:02**, **19 dias** sem 10ª ocorrência, contra intervalos que vinham encurtando (7d15h → 4d13h → 2d11h); **rodametria** (`/casca → porta → quedas`) — `episodios_vistos: 3`, `reposicoes_da_cura: 3`, `leituras_nao_sei: 0`, último episódio **23/11 19h20Z**, **23 dias**; **robometria** — `episodios_vistos: 1`, `reposicoes_da_cura: 1`, `leituras_nao_sei: 0`, único em **01/12 04h51Z**, **15 dias**. As duas com `tem_bloco_wordpress: true` e `cura_liberada_em_s: 0`. **A aquametria E a clubedomosaico não servem a rota `/casca`: as duas devolvem `rest_no_route` (404)**, remedido hoje — então nelas "não caiu" segue sendo inferência das URLs em 200, nunca medição. **A série do chamado na HostGator não ganhou linha nova hoje.**

**O TESTE DE VIDA DA 25.4 NA ILHA DESTA RONDA: 14 DE 28 FICHAS TESTÁVEIS MEDIDAS, 12 VIVAS E 2 MORTAS (14,3%).** As 14 de `dados/pecas.json` foram lidas no Chrome do Raphael abrindo a `url_produto` crua e **nunca** o link de afiliado, com a leitura só aceita depois que o `innerText` estabiliza E a `meta og:url` casa com o `item_id`. **As duas mortas servem "de férias" duas vezes no corpo e são da MESMA loja `1623315278`** — `xiaomi-b112-ch` (`58212272304`), que é o **primeiro** dos quatro botões de compra de `/pecas/filtros/xiaomi/`, e `xiaomi-b112-zs` (`58254066291`), que não é servido em nenhuma das 14 páginas. **As duas já tinham sido nomeadas em 20/11 e estão abertas há 26 dias**, e o que esta ronda acrescenta é a causa única: é **um vendedor** de férias, não dois anúncios perecíveis. **Uma ficha RESSUSCITOU:** `electrolux-kit-performance-erb30` (`21797973368`), esgotada em 20/11, está viva hoje. **Os 14 modelos testáveis NÃO foram medidos**, e é instrumento e não esquecimento — ver a lista do Raphael.

**O PISO DA 25.2 NA ILHA DESTA RONDA, CONTADO E NÃO ESTIMADO:** **54 de 54** peças publicáveis com `url_busca` — **zero sem piso**. Dos 54, **14 têm `url_produto`** e **40 não têm — e as 40 são todas `degrau: 4`, com `motivo_sem_ficha` escrito registro a registro**. Pela 25.4-b.4 isso é dívida de mercado com causa escrita, **não** item intestável. Os três registros sem `url_busca` (`multi-pr684`, `multi-pr550`, `xiaomi-s20-acessorios`) são `excluido_do_banco` — falso positivo anulado por medição em 16/10 e remedido hoje.

**O PORTÃO DA 25.8 PASSOU NESTA ILHA, e vale dito porque a irmã reprovou nele há dois dias:** os **29 encurtadores `s.shopee.com.br` servidos no miolo** das 14 páginas existem **todos** nos 19 arquivos `.json` do banco, conferidos contra o inventário do próprio `manifest.json` e não contra lista digitada — **zero desconhecido**, contra os **112 em 62 páginas** da clubedomosaico em 14/12.

**O QUE MAIS FOI MEDIDO NA ILHA DESTA RONDA E ESTÁ VERDE, nas 14 páginas:** zero `&#038;` dentro de `<script>`; **36 blocos de JSON-LD e os 36 parseiam**; breadcrumb nas 13 internas e ausente na home (16.3); **zero imagem sem `alt`** e **zero sem `width`/`height`**; **VOZ (15.4): zero frase da lista Proibidas** em `title`, `h1` e primeiro parágrafo das 14, medido pela frase inteira e nunca pela palavra solta; e no Chrome do Raphael, em **condição de visitante de verdade**, **console sem uma mensagem** com recarga, rolagem horizontal **zero**, **zero `<details>` aberto por padrão**, menu com `aria-expanded`/`aria-controls` e **1 de 1 imagem carregada, zero quebrada**. **A R1 APERTADA DE VERDADE, com entrada real e o número conferido na mão: 3 casos, 3 números, 3 certos** — `electrolux-erb60` → 4 peças cobrindo filtro, escova lateral, mop e escova principal; `wap-w300` → 5 peças cobrindo escova lateral, reservatório e filtro; e **91 pares peça × modelo** nas páginas, igual ao banco. **A R2 NÃO FECHOU** e virou o item 2 do despacho.

**O ACHADO DE PORTÃO DESTA RONDA, E É A TERCEIRA OCORRÊNCIA DA MESMA FAMÍLIA NESTA ILHA:** a R2 publica *"São 7 modelos que passam no limiar de 3.000 Pa"* sob o título **"Modelos do banco que atendem"**, e o banco tem **16** publicáveis com `pa_declarado >= 3000`; os 7 só se reproduzem somando `canal_brasileiro` não nulo, condição que a frase **não declara**. Reproduzido em segundo caso (5 na tela contra 11 no banco acima de 4.000), e com um **terceiro** número para a mesma afirmação em `cobertura-r2.json` (`elegiveis: 11`, `banco_gerado_em: 2026-09-17`). **O item 1 de 02/10 (91 contra 92 pares) e o item 1 de 23/10 (o rótulo "ou mais") foram os dois fechados pondo a definição *naquela* frase, e nenhum dos dois virou portão de toda contagem publicada.**

**O QUE NÃO FOI MEDIDO HOJE, dito para ninguém ler verde como completo:** (a) as **14 fichas de modelo** da robometria, pela janela de CAPTCHA; (b) o console em condição de visitante nas **outras três** ilhas; (c) a indexação e a posição, que são da leitura semanal; (d) a leitura **sem** quebra de cache (como o Google lê); (e) a rota `/casca` da aquametria e da clubedomosaico, que não existe.

**O CAMPO AUSENTE DA SEÇÃO 2 QUE AINDA ESPERA:** a `ohmetria` segue sem `ultima_ronda` e sem `bloqueada_por` no cabeçalho, e é a única.

## Despachos abertos

| ilha | onde | o que é | aberto há |
|---|---|---|---|
| **robometria** | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-12-16** (5 itens, **o 1 é ALTA**): 1 as **duas fichas mortas** `58212272304` e `58254066291`, da **mesma loja de férias**, abertas há 26 dias; 2 a contagem da R2 com **universo não declarado** (7 na tela, 16 no banco, 11 na referência); 3 o título "Exatamente no limiar" nascendo **vazio** — regressão desde 26/10; 4 `/sobre/` com zero link de entrada, 4ª medição; 5 a janela de teste de vida fechando na 14ª leitura | 0 dia |
| robometria | `PROMPT.md` | **DESPACHO DA SENTINELA — 2026-12-11** (1 item, ALTA): o link de compra morto `58212272304` — **remedido hoje, segue morto, 26 dias** | 5 dias |
| robometria | `PROMPT.md` | **DESPACHO DA SENTINELA — 2026-12-07** (2 itens): `/sobre/` com zero link de entrada de miolo; e o mesmo link morto — **os dois remedidos hoje, os dois seguem iguais** | 9 dias |
| robometria | `PROMPT.md` | **DESPACHO DA SENTINELA — 2026-11-20** (6 itens): o item 2 é o link morto, o 3 é o par perdido de `22995152053` (**não medido hoje: CAPTCHA**) e o 5 é o piso da 25.2 ausente em 3 das 4 telas. O item 1 (3 fichas esgotadas) teve **uma ressuscitada hoje**, o `erb30` | 26 dias |
| robometria | `PROMPT.md` | **SENTINELA 2026-11-18 (leitura semanal)**: item 1 fechado; o item 2 (URL Inspection em `/pecas/`) é pedido ao Raphael | 28 dias |
| **clubedomosaico** | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-12-14** (5 itens, **o 1 é ALTA**): os nove links de compra mortos de 24 medidos; os 112 encurtadores no ar desconhecidos do banco em 62 páginas; o `url_produto` de `loctite-durepoxi` redirecionado; a rota `/casca` ausente; o cabeçalho do `PROMPT.md` dizendo que esta ilha está em foco | 2 dias |
| clubedomosaico | `PROMPT.md` | **DESPACHO DA SENTINELA — 2026-12-09** (1 item, NORMAL): a rota `/casca` devolve `rest_no_route` (404) — **remedido hoje, segue igual** | 7 dias |
| clubedomosaico | `PROMPT.md` | **DESPACHO DA SENTINELA — 2026-12-07** (1 item): `/contato/` com 0 e `/sobre/` com 1 link de entrada de miolo | 9 dias |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-12-02 (leitura semanal)**: recorde de impressão e de clique na ilha que está fora da fábrica, três propostas | 14 dias |
| clubedomosaico | `PROMPT.md` | **DESPACHO DA SENTINELA — 2026-11-27** (8 itens, 4 deles ALTA) — **nenhum deles pode chegar ao ar enquanto o Sync estiver desligado** | 19 dias |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-11-25 (leitura semanal)**: 10 itens, 2 ALTA | 21 dias |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-11-18 (leitura semanal)** | 28 dias |
| clubedomosaico | `PROMPT.md` | **SENTINELA 2026-11-11, ALTA** — itens 1 e 2 fechados em 12/11; ficam 3, 4 e 5 | 35 dias |
| clubedomosaico | `dados/despachos.md` (raiz) | peças repetidas na loja | 35 dias |
| **rodametria** | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-12-11** (4 itens, **o 1 é ALTA**): a fixture de `mutacoes-banco.py` que trava toda gravação de teste de vida; a guarda de import dos portões; o denominador do teste de vida; qual grandeza é "o preço" | 5 dias |
| rodametria | `PROMPT.md` | **DESPACHO REESCRITO PELA 18.3 EM 10/12** — o que sobra do despacho da leitura semanal de 09/12 | 7 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-12-02 (leitura semanal)**: zero impressão em sete dias — série quebrou para cima em 09/12 (0 → 16) | 14 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-23**: itens 1 a 3 fechados; fica o item 4, gesto do Raphael | 23 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-18 (ronda técnica)**: itens 1 a 4 fechados; fica o item 5, gesto do Raphael | 28 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-18 (leitura semanal)**: ficam o item 2 (os 5 links do Mercado Livre) e o 3-b (egresso de `rodametria.com.br` no ambiente das MÃOS) | 28 dias |
| rodametria | `PROMPT.md` | **FUNDAÇÃO PARA O RAPHAEL — 2026-11-17, ALTA**: o `.htaccess` da raiz e a decisão sobre o token | 29 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-11 (leitura semanal)** | 35 dias |
| rodametria | `dados/despachos.md` (raiz) | **ALTA de 28/10** — a lista única da 34.5 dos gestos que travam a ilha em foco | 49 dias |
| **aquametria** | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-12-07** (2 itens): `/sobre/` com 0 e `/politica-de-privacidade/` com 1 link de entrada de miolo; e a rota `/casca` em `rest_no_route` (404) — **remedido hoje, segue igual** | 9 dias |
| aquametria | `PROMPT.md` | **SENTINELA 2026-12-02 (leitura semanal)**: a família litragem desabando com as consultas nomeadas | 14 dias |
| aquametria | `PROMPT.md` | **SENTINELA 2026-11-11 (leitura semanal)**: fila de ROI para quando a ilha sair do modo de medição | 35 dias |
| ohmetria / jornadafly | `PROMPT.md` | despachos de NASCIMENTO (carregam a fila inteira; pela 18.2 não cabem como despacho) | — |

## Precisa do Raphael

Só o que depende mesmo dele. Nada que a máquina possa fazer sozinha entra nesta lista.

1. **O Sync da clubedomosaico, desligado desde 19/11 — 27 dias.** A ilha tem **nove links de compra mortos no ar** que a Sentinela sabe consertar e **não pode**, porque a 19.3 exige que o conserto chegue ao ar pelo repositório. Enquanto o Sync estiver desligado, toda correção daquela ilha — a de 14/12 e os 8 itens de 27/11, 4 deles ALTA — fica escrita e fora do ar.
2. **A lista única da 34.5**, em `dados/despachos.md` da raiz, ALTA desde 28/10 — **49 dias**. É o que trava a ilha em foco total: a Fundação fechou hoje a **décima quarta** execução seguida na rodametria sem um byte de tela, pela 34.2.
3. **`rodametria.com.br` nos "Domínios adicionais permitidos" da conta, no ambiente das MÃOS** — aberto desde 04/11, **42 dias**.
4. **`cf.shopee.com.br`, `fonts.gstatic.com`, `www.googletagmanager.com` e `down-zl-br.img.susercontent.com` na lista de domínios permitidos desta nuvem.** São eles que deixam o console em condição de visitante e as fotos dos cartões sem medição **pela nuvem** — nesta ronda o console foi medido no Chrome do Raphael e saiu limpo na robometria, mas só nela.
5. **O chamado na HostGator pelo apagamento do `.htaccess`** — treze quedas contadas na série; a última de todas é a da robometria em **01/12 04h51Z**, e as três raízes estão sem queda nova há 15, 19 e 23 dias. A cura da 29.4 repõe sozinha e deixa número; a causa é do hospedeiro.
6. **A credencial da Open API de Afiliados** — recusada pelo guarda do ambiente, e por isso a robometria está em zero link de afiliado gerado pela décima semana. A 25.8 proíbe gerar à mão: o impedimento é uma permissão, não uma rota. **Hoje isto deixou de ser só atraso de fila:** as duas fichas mortas da robometria precisam de anúncio novo ou de aposentadoria, e as duas saídas passam por essa credencial ou pelo piso da busca.
7. **Uma forma de medir as 28 fichas testáveis da robometria numa passada.** A janela do navegador fecha perto da **14ª** leitura — medido três vezes (02/11, 07/12, hoje) — e a `api/v4/pdp/get_pc`, que é o caminho da 25.4 de 17/09, foi **recusada pelo guarda deste ambiente** como contorno de verificação de robô. Resultado: uma ronda alcança metade do universo testável, e a metade que sobra fica com veredito de setembro.
8. **Os 5 links do Mercado Livre da rodametria** (degrau 2 da 25.1): o gerador tem reCAPTCHA e pela 25.2 isso nunca bloqueia página — é oportunidade, não plano.
9. **O egresso da jornadafly**, recusado desde 19/10.
10. **URL Inspection em `/pecas/` da robometria** — quatro URLs em *Discovered-currently-not-indexed* há **84 dias**.

## Consertos das últimas 24 h (lista mecânica da 19.1)

**Nenhum.** A ronda de hoje não consertou nada e não tentou nada: os cinco achados da robometria caem na lista fechada **19.2**, que vale mais que a 19.1. A ronda de 14/12 na clubedomosaico também fechou em zero, e lá a causa foi de **canal** e não de defeito — o Sync está desligado.
