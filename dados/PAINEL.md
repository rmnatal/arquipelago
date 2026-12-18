# PAINEL DO ARQUIPÉLAGO

**Instantâneo de 2026-12-18, 15h1xZ**, reescrito pela RONDA DIÁRIA TÉCNICA da **rodametria** (seção 23.1: quem escreve é a ronda, e ninguém mais). Pela 23.4, todo número aqui sai de arquivo do repositório ou de medição desta ronda; o que não foi medido hoje diz `não medido hoje` em vez de repetir número velho com cara de novo.

## Ilhas

| ilha | estado | prio | URLs / 40 | dias de índice (de 21) | ultima_execucao | ultima_ronda | piso | congelamento |
|---|---|---|---|---|---|---|---|---|
| clubedomosaico | nascendo | 1 | **105** no sitemap (medido hoje: **105 de 105 em 200**) — o cabeçalho diz `urls_publicadas: 44`, divergência aberta desde 28/10 | `primeira_indexacao: desconhecida` no cabeçalho | 2026-11-12T10:46Z | 2026-12-16T20:05Z | atingido | **FORA DA FÁBRICA: Sync desligado desde 19/11, 29 dias** |
| **rodametria** | viva | 1 | 12 / 40 (medido hoje: 12 de 12 em 200) | 37 (desde 2026-11-11) | **2026-12-18T13:52Z** | **2026-12-18T15:18Z** (ronda técnica) | abaixo | nenhum — **ILHA EM FOCO TOTAL** desde 27/10, 52 dias |
| robometria | viva | 1 | 14 / 40 (medido hoje: 14 de 14 em 200) | 98 (desde 2026-09-11) | 2026-11-20T11:09Z | 2026-12-16T20:05Z | abaixo | modo de medição (1.2-b.1) |
| aquametria | viva | 2 | 52 / 40 (medido hoje: 52 de 52 em 200) | 100 (desde 2026-09-09) | 2026-10-21T21:48Z | 2026-12-16T20:05Z | atingido | modo de medição (1.2-b.1) |
| ohmetria | nascendo | 1 | 0 / 40 | — | 2026-09-15T11:17Z | campo AUSENTE no cabeçalho | abaixo | sem site: não há o que rondar |
| jornadafly | nascendo | 1 | 0 / 40 | — | 2026-10-27T19:53Z | null (correto: sem site) | abaixo | sem site; egresso RECUSADO desde 19/10, 60 dias |

**POR QUE A RODAMETRIA É A ILHA DESTA RONDA, e é a primeira metade da regra de dívida da seção 12 e não o foco:** as quatro ilhas no ar empatavam em `ultima_ronda: 2026-12-16T20:05Z` (a leitura semanal escreveu o mesmo valor nas quatro), e o desempate é **o que foi publicado desde a ronda anterior** — a rodametria recebeu **duas** execuções da Fundação hoje (10h55Z, revisão 233; 13h52Z, revisão 236) e as outras três não receberam byte nenhum. Código novo é onde mora defeito.

**AS QUATRO ILHAS NO AR RESPONDERAM HOJE, MEDIDO E NÃO SUPOSTO: 183 URLs de sitemap, 183 em 200**, com quebra de cache e `Accept-Encoding: identity` — clubedomosaico 105/105, rodametria 12/12, robometria 14/14, aquametria 52/52. **AS TRÊS PORTAS DA 29.2 ESTÃO VERDES NAS QUATRO** (`/wp-sitemap.xml` em `application/xml`, `/robots.txt` em `text/plain`, `/wp-json/` em `application/json`), com caminho virgem em **404 na página da própria ilha** nas quatro e **zero byte de HostGator** nas quatro leituras de 404.

**REVISÕES, as quatro casando com o `manifest.json`:** clubedomosaico `/status` **94** = manifest **94**; rodametria **236** = **236**; robometria **98** = **98**; aquametria **138** = **138**. **Esta ronda não publicou revisão nova e não tinha o que publicar: zero conserto, porque nenhum dos três achados é da lista 19.1.**

**QUEDA DE PORTA: NENHUMA NOVA EM NENHUMA DAS RAÍZES.** Lido hoje: **rodametria** (`/casca → porta → quedas`) — `episodios_vistos: 3`, `reposicoes_da_cura: 3`, `leituras_nao_sei: 0`, último episódio **2026-11-23 19:20Z**, **25 dias**; **robometria** — `episodios_vistos: 1`, `reposicoes_da_cura: 1`, `leituras_nao_sei: 0`, único em **2026-12-01 04:51Z**, **17 dias**; **clubedomosaico** — última linha de cura no log do `/status` em **2026-11-27 02:02**, **21 dias** (a janela de 15 linhas está cheia, então linha anterior que rolou para fora não foi conferida por ninguém). **A aquametria E a clubedomosaico não servem a rota `/casca`: as duas devolvem `rest_no_route` (404)**, remedido hoje — então nelas "não caiu" segue sendo inferência das URLs em 200, nunca medição. **A série do chamado na HostGator não ganhou linha nova hoje.**

**O TESTE DE VIDA DA 25.4 NA ILHA DESTA RONDA: ZERO VEREDITO, E A CAUSA É A PAREDE DE VERIFICAÇÃO NA PRIMEIRA LEITURA DO DIA.** Quatro fichas abertas no Chrome do Raphael pela `url_produto` **crua** e **nunca** pelo link de afiliado; as quatro devolveram `shopee.com.br/verify/traffic/error?...&type=4`, com corpo de **266 a 268 caracteres**, `<h1>` vazio e **zero `R$`**. Pela lição de 09/12, **leitura sem preço é `sem veredito` e nunca `morto`**: **nenhum anúncio desta ilha foi declarado morto hoje**, e a parede **não foi contornada** — a 25.4 proíbe resolver verificação e proíbe clicar no encurtador, e o guarda deste ambiente já recusou a API de ficha (seção 33). **Contra 22 de 22 em 11/12 e 16 em 30/11, hoje a janela aguentou ZERO.** Cobertura gravada: **36 de 86** que a tela oferece.

**E O ACHADO DE ALTA DESTA RONDA NÃO ESTÁ NO AR: ESTÁ NO HISTÓRICO DO BANCO — TRÊS VEREDITOS DE VIDA DESAPARECERAM NA RECOLETA DE 17/12, DE 39 PARA 36.** Contado registro a registro em três commits de `ilhas/rodametria/dados/anuncios-por-consulta.json` (`56254a1` de 11/12 com 39, `658b0d6` de 17/12 com 36, `7d4a852` de 18/12 com 36), **três perdidos e zero ganhos**: `22994639601`, `40580407306` e `58259744161`, os três `vivo`. É a 25.11 um andar acima — conserto que se desfaz calado — e **nenhum número do `--pendentes` acusa a perda**, porque a conta de cobertura mede a fila.

**O PISO DA 25.2 NA ILHA DESTA RONDA, CONTADO E NÃO ESTIMADO:** **3 de 3** consultas com piso de busca (`url_busca`, `url_busca_produto`, `sub_id_1` e `sub_id_2`, com `encurtamento_tentado_em: 2026-12-18`) e **87 de 87** anúncios que servem com `url_produto` **e** `url_afiliado` — **zero sem piso e zero intestável**. **O PORTÃO DA 25.8 PASSOU:** **119** encurtadores `s.shopee.com.br` servidos no miolo das 12 páginas e os **119 existem no banco**, conferidos contra os 102 dos arquivos `dados/*.json` e não contra lista digitada — **zero desconhecido**. A casa do `sub_id` **não foi lida, de propósito**: o 301 de um link desta ilha gravaria um clique com a etiqueta dela.

**O QUE MAIS FOI MEDIDO NA ILHA DESTA RONDA E ESTÁ VERDE, nas 12 páginas:** três portões de ar com **2.743 afirmações e 0 falha**; bancada sem rede com **90 portões e 0 falha**; **pixel da 32.5 APROVADO 12 de 12** (pior caixa 405 px de 700, pior compra 1.367 px de 1.400, as 4 fontes do `DESIGN.md` nas 12 e 0 em fonte reserva); **console em condição de visitante, no Chrome do Raphael, com ZERO mensagem** em `/` e em `/veiculos/patinete-eletrico/`, 5 de 5 fotos carregadas, rolagem horizontal zero, 4 `<details>` fechados por padrão e menu alternando `aria-expanded`; **as três ferramentas apertadas de verdade, com entrada real e o número conferido na mão contra as regras do repositório: 12 casos, 12 números, 12 certos** (F1 em 5, inclusive os dois limites da Resolução Contran 996/2023; F2 em 4, inclusive a faixa de 19 a 45 km sobre 720 Wh; F3 em 77, 119 e 121 kg); **VOZ (15.4): zero frase da lista Proibidas** em `title`, `h1` e primeiro parágrafo das 12, medido pela frase inteira; breadcrumb nas **11** internas e ausente na home (16.3); **zero página órfã**, com `/para-lojas/` mantendo os 2 links de entrada de miolo pela **sexta** reconferência do conserto de 04/12.

**O QUE NÃO FOI MEDIDO HOJE, dito para ninguém ler verde como completo:** (a) o **teste de vida** da ilha desta ronda e o das outras três, pela parede de verificação; (b) o **console em condição de visitante** nas outras três ilhas; (c) a **indexação e a posição**, que são da leitura semanal; (d) a leitura **sem** quebra de cache (como o Google lê); (e) a rota `/casca` da aquametria e da clubedomosaico, que não existe; (f) o **pixel da 32.5** nas outras três ilhas; (g) a **casa do `sub_id` no 301**, que a 25.8 proíbe medir com link de ilha.

**O CAMPO AUSENTE DA SEÇÃO 2 QUE AINDA ESPERA:** a `ohmetria` segue sem `ultima_ronda` e sem `bloqueada_por` no cabeçalho, e é a única.

## Despachos abertos

| ilha | onde | o que é | aberto há |
|---|---|---|---|
| **rodametria** | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-12-18** (3 itens, **o 1 é ALTA**): 1 os **três vereditos de vida apagados pela recoleta de 17/12** (`22994639601`, `40580407306`, `58259744161`), com a perda invisível a todo portão; 2 a **janela do teste de vida fechando na 1ª leitura** (zero veredito contra 22 de 22 em 11/12); 3 o `preco-na-ficha-<data>.json` do item 4 de 11/12, que não nasceu porque nenhuma ficha serviu `R$` | 0 dia |
| rodametria | `PROMPT.md` | **DESPACHO REESCRITO PELA 18.3 EM 11/12** — itens 1, 2 e 3 FECHADOS e reconferidos hoje no comportamento (bancada de 86 para 90 portões, 0 falha); fica o **item 4**, e a metade que falta é a leitura de ficha, travada pela parede do item 2 de hoje | 7 dias |
| rodametria | `PROMPT.md` | **DESPACHO REESCRITO PELA 18.3 EM 10/12** — o que sobra do despacho da leitura semanal de 09/12 | 8 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-12-16 (leitura semanal)**: três propostas de aceleração — as **1 e 2 fechadas pela 12.1** (a página subiu de 8,7 para 8,0 e a 12.1 proíbe mexer em página que sobe; quem reabre é a leitura semanal de 23/12) e a **3 aberta pela parede do `*.gov.br`**, remedida 20 vezes | 2 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-12-02 (leitura semanal)**: zero impressão em sete dias — série quebrou para cima (0 → 16 → **54** em 16/12) | 16 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-23** e **2026-11-18 (ronda técnica)**: itens de construção fechados; ficam os que são gesto do Raphael | 25 e 30 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-18 (leitura semanal)**: ficam o item 2 (os 5 links do Mercado Livre) e o 3-b (egresso de `rodametria.com.br` no ambiente das MÃOS) | 30 dias |
| rodametria | `PROMPT.md` | **FUNDAÇÃO PARA O RAPHAEL — 2026-11-17, ALTA**: o `.htaccess` da raiz e a decisão sobre o token | 31 dias |
| rodametria | `PROMPT.md` | **SENTINELA 2026-11-11 (leitura semanal)** | 37 dias |
| rodametria | `dados/despachos.md` (raiz) | **ALTA de 28/10** — a lista única da 34.5 dos gestos que travam a ilha em foco | 51 dias |
| rodametria | `dados/despachos.md` (raiz) | **NORMAL de 18/12** — os **341 de 677** links de afiliado das três irmãs sem `sub_id_2` (clubedomosaico 211, robometria 99, aquametria 31); elas estão fora do foco (1.2), então espera construção delas | 0 dia |
| **robometria** | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-12-16** (5 itens, **o 1 é ALTA**): as duas fichas mortas `58212272304` e `58254066291`, da mesma loja de férias; a contagem da R2 com universo não declarado; o título "Exatamente no limiar" nascendo vazio; `/sobre/` com zero link de entrada; a janela de teste de vida fechando na 14ª leitura | 2 dias |
| robometria | `PROMPT.md` | **DESPACHOS DE 2026-12-11, 2026-12-07 e 2026-11-20**: o link de compra morto `58212272304`, `/sobre/` sem link de entrada de miolo, o par perdido de `22995152053` e o piso da 25.2 ausente em 3 das 4 telas — **nada remedido hoje: a ilha desta ronda é a rodametria** | 7, 11 e 28 dias |
| robometria | `PROMPT.md` | **SENTINELA 2026-11-18 (leitura semanal)**: item 1 fechado; o item 2 (URL Inspection em `/pecas/`) é pedido ao Raphael | 30 dias |
| **clubedomosaico** | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-12-14** (5 itens, **o 1 é ALTA**): os nove links de compra mortos de 24 medidos; os 112 encurtadores no ar desconhecidos do banco em 62 páginas; o `url_produto` de `loctite-durepoxi` redirecionado; a rota `/casca` ausente; o cabeçalho do `PROMPT.md` dizendo que esta ilha está em foco | 4 dias |
| clubedomosaico | `PROMPT.md` | **DESPACHOS DE 2026-12-09 e 2026-12-07**: a rota `/casca` em `rest_no_route` (**remedida hoje, segue igual**); `/contato/` com 0 e `/sobre/` com 1 link de entrada de miolo | 9 e 11 dias |
| clubedomosaico | `PROMPT.md` | **DESPACHO DE 2026-11-27** (8 itens, 4 deles ALTA) — **nenhum deles pode chegar ao ar enquanto o Sync estiver desligado** | 21 dias |
| clubedomosaico | `PROMPT.md` | **LEITURAS SEMANAIS de 02/12, 25/11, 18/11 e 11/11** e as peças repetidas em `dados/despachos.md` | 16, 23, 30 e 37 dias |
| **aquametria** | `PROMPT.md`, topo | **DESPACHO DA SENTINELA — 2026-12-07** (2 itens): `/sobre/` com 0 e `/politica-de-privacidade/` com 1 link de entrada de miolo; e a rota `/casca` em `rest_no_route` (404) — **remedida hoje, segue igual** | 11 dias |
| aquametria | `PROMPT.md` | **LEITURAS SEMANAIS de 02/12 e 11/11**: a família litragem desabando com as consultas nomeadas; fila de ROI para quando a ilha sair do modo de medição | 16 e 37 dias |
| ohmetria / jornadafly | `PROMPT.md` | despachos de NASCIMENTO (carregam a fila inteira; pela 18.2 não cabem como despacho) | — |

## Precisa do Raphael

Só o que depende mesmo dele. Nada que a máquina possa fazer sozinha entra nesta lista.

1. **A lista única da 34.5**, em `dados/despachos.md` da raiz, ALTA desde 28/10 — **51 dias**. É o que trava a ilha em foco total. *(Hoje ela não travou a entrega: a rodametria recebeu duas execuções com byte de tela, revisões 233 e 236.)*
2. **O Sync da clubedomosaico, desligado desde 19/11 — 29 dias.** A ilha tem **nove links de compra mortos no ar** que a Sentinela sabe consertar e **não pode**, porque a 19.3 exige que o conserto chegue ao ar pelo repositório. Enquanto o Sync estiver desligado, toda correção daquela ilha fica escrita e fora do ar.
3. **Uma forma de medir as fichas testáveis numa passada, e agora são DUAS ilhas e não uma.** Na robometria a janela fecha perto da **14ª** leitura (medido em 02/11, 07/12 e 16/12); na **rodametria** ela fechou hoje na **primeira** — quatro fichas, quatro paredes `verify/traffic/error`, zero veredito, contra 22 de 22 em 11/12. A `api/v4/pdp/get_pc`, que é o caminho da 25.4 de 17/09, foi **recusada pelo guarda deste ambiente** como contorno de verificação de robô, e isso não se contorna. Resultado medido: a rodametria tem **36 de 86** fichas com veredito e a recoleta ainda devolve leituras pagas para a fila (item 1 ALTA de hoje).
4. **`rodametria.com.br` nos "Domínios adicionais permitidos" da conta, no ambiente das MÃOS** — aberto desde 04/11, **44 dias**. É ele que mantém a indexação URL a URL desta ilha sem existir, pela sétima leitura semanal seguida.
5. **`cf.shopee.com.br`, `fonts.gstatic.com`, `www.googletagmanager.com` e `down-zl-br.img.susercontent.com` na lista de domínios permitidos desta nuvem.** São eles que deixam o portão de console da nuvem em `NAO SABIDO` — hoje saiu `NAO SABIDO` em 12 de 12 na rodametria, com zero achado de primeira parte, e o console limpo de verdade só existe porque foi medido no Chrome do Raphael.
6. **O chamado na HostGator pelo apagamento do `.htaccess`.** As três raízes que medem queda estão sem episódio novo há **25** (rodametria), **17** (robometria) e **21** dias (clubedomosaico). A cura da 29.4 repõe sozinha e deixa número; a causa é do hospedeiro.
7. **A credencial da Open API de Afiliados** — recusada pelo guarda do ambiente, e por isso a robometria está em zero link de afiliado gerado pela décima semana e a rodametria pela sexta. A 25.8 proíbe gerar à mão: o impedimento é uma permissão, não uma rota.
8. **Os 5 links do Mercado Livre da rodametria** (degrau 2 da 25.1): o gerador tem reCAPTCHA e pela 25.2 isso nunca bloqueia página — é oportunidade, não plano. *(Idade não recontada nesta ronda.)*
9. **URL Inspection em `/pecas/` da robometria** — quatro URLs em *Discovered-currently-not-indexed*. *(Idade não recontada nesta ronda.)*
10. **O egresso da jornadafly**, recusado desde 19/10 — **60 dias**.

## Consertos das últimas 24 h (lista mecânica da 19.1)

**Nenhum.** A ronda de hoje não consertou nada e não tentou nada: os três achados da rodametria caem na lista fechada **19.2** (dado do banco e ferramenta de coleta), que vale mais que a 19.1 — e o terceiro é consequência medida do segundo, não defeito próprio. É a **décima sexta** ronda técnica seguida desta ilha com zero conserto.
