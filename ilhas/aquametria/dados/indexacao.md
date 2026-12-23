# Série de indexação — Aquametria

Uma linha por leitura semanal. **Nunca sobrescrever linha antiga**: a série só vale porque cresce. Fonte: Search Console (propriedade de prefixo `https://aquametria.com.br/`) e `site:` quando o relatório de Páginas não abrir. Regra da rampa na seção 9 e na seção 14.6 do `ARQUIPELAGO.md`.

| data | URLs no sitemap | indexadas | % | impressões 28d | cliques 28d | posição média | decisão da rampa | observação |
|---|---|---|---|---|---|---|---|---|
| 2026-09-09 | 14 (12 vivas + 2 resíduos 404) | 7 | 54% | 0 | 0 | — | **SEGURA até 16/09** | Primeira medição. Série de Desempenho tem só 05 e 06/09 (propriedade nasceu 06/09). Relatório de Páginas em "dados em processamento"; indexação medida por `site:`. Das 7 indexadas, 5 não vendem (home, /calculadoras/, /metodologia/, /sobre/, /divulgacao-de-afiliados/); as 6 fora do índice são as que vendem (C5, C12, C15 e as 3 respostas paramétricas de 08/09). Sitemap processado, lido em 09/09 — descoberta não é o problema. Sub_id provado: 2 cliques Shopee com `aquametria-C5` e `aquametria-C3`. Vendas: 0. |
| 2026-09-23 | 48 | 46 | 96% | 4 (janela 15→21/09, 7 dias) | 0 | 16,3 | **MANTÉM o ritmo normal — a série NÃO decide nada aqui: `piso: abaixo` (seção 21.8).** 48 URLs já passam das 40, mas faltam 21 dias desde a primeira indexação (09/09) — o piso se atinge em **30/09/2026**. Até lá quem manda é o teto da 21.4 (10 URLs por leva, 3 levas por semana) e os portões da 21.3. | SEGUNDA MEDIÇÃO DA SÉRIE, 14 DIAS DEPOIS DA PRIMEIRA — e a leitura semanal não escreveu linha nenhuma entre 09/09 e hoje, com oito levas publicadas no intervalo. Fonte: `ferramentas/search-console.py` pela nuvem (conta de serviço), saída crua em `dados/search-console-2026-09-23.md`. Indexação: de 7/14 (54%) para **46/48 (96%)**. As 2 fora do índice são **`/peixes/acaras/`** e **`/peixes/tetras/`**, as duas em "Discovered - currently not indexed" — a dos acarás nasceu em 22/09 e é normal; a dos tetras está no ar desde **12/09 e são 11 dias**, e é a única que merece leitura. Sitemap conferido no Search Console: enviado 06/09, **última leitura 22/09, 48 páginas encontradas, Processado** — descoberta NÃO é o problema. Impressões: **4 em 7 dias**, todas de UMA página, `/peixes/ciclideos-anoes/`, em quatro grafias da mesma consulta. **As 26 fichas de peixe tiveram ZERO impressão.** Cliques: 0. Shopee Afiliados, janela 16→22/09: **zero clique com sub_id da aquametria** (o relatório de cliques da conta tem 4 cliques no período e nenhum é desta ilha). Venda: 0.
| 2026-10-07 | 52 | 50 | 96% | 371 (janela 28/09→04/10, 7 dias) | 3 | 6,7 | **A RAMPA DOBRA.** | PRIMEIRA SEMANA COM CLIQUE NA HISTÓRIA DO ARQUIPÉLAGO. Impressões de 4 (janela 15→21/09) para **371**; cliques de 0 para **3**; posição média 6,7. 32 páginas distintas receberam impressão. O gatilho "indexou E apareceu" está cumprido com folga: 50 de 52 no índice (96%) e 371 impressões. As 8 não indexadas na Search Console são 3 "Página com redirecionamento", 1 "Excluída pela tag noindex", 2 "Detectada, mas não indexada" e 2 "Rastreada, mas não indexada" — nenhuma delas é página de ferramenta. A URL Inspection da leitura pela nuvem nomeia duas: `/peixes/acaras/` ("URL is unknown to Google") e `/peixes/tetras/` ("Discovered - currently not indexed", 25 dias no ar). O teto da 21.4 continua valendo por cima desta decisão — a rampa dobra DENTRO do teto, não contra ele. MEDIÇÃO: indexação e a linha de consulta vieram de `ferramentas/search-console.py` (commit f5efafd); impressões, cliques, posição média e a tabela por página vieram da Search Console aberta no Chrome do Raphael, porque o script só emite a dimensão CONSULTA e perdeu 370 das 371 impressões (ver o DEFEITO DE INSTRUMENTO no despacho desta data). Vendas NÃO foram medidas nesta semana: a sessão do Shopee Afiliados está deslogada no Chrome do Raphael. |
| 2026-10-14 | 52 | **49** (URL Inspection pela nuvem, URL a URL) | **94%** | 580 na tela (janela 05→11/10) · 509 pela nuvem (janela 06→12/10) | 4 | 6,5 na tela · 6,4 pela nuvem | **A SÉRIE AUTORIZA DOBRAR, e não é a rampa que limita esta ilha.** `piso: atingido`, 52 URLs, 580 impressões, 40 páginas distintas com impressão e posição média 6,5 — a 14.6 pede "indexou E apareceu" e as duas metades estão medidas. O teto da 21.4 está zerado (nenhuma leva desde a 9, de 23/09). **O que trava não é a rampa: é a seção 30** — as 15 consultas de produto estão `nao-medida` ou `tomada` e nenhuma nasce sem SERP brasileira vista com os olhos. | **A MELHOR SEMANA DO ARQUIPÉLAGO ATÉ HOJE: 371 → 580 impressões (+56%) e 3 → 4 cliques.** CTR 0,8% → 0,7%: o tráfego cresceu mais que o clique. **AS 40 PÁGINAS FORAM LIDAS, as 40, fechando a ressalva de 07/10 que leu 10 de 32.** **A CONSULTA ANONIMIZOU 100%:** a aba CONSULTAS devolve "Nenhum dado" nas 580 impressões (em 07/10 eram 370 de 371) — a leitura por PÁGINA é a única que existe nesta ilha, e isso confirma, medido, o conserto de instrumento de 14/10. **O CONTROLE DA MEDIÇÃO DE CTR DISPAROU SOZINHO:** a `/calculadora-de-litragem/`, que ficou PARADA de propósito, foi de 27 para 82 impressões (3×) sem nenhuma mudança — logo o crescimento desta semana NÃO é efeito das promessas de `<title>`, que só subiram em 14/10, fora desta janela. **A RESSALVA DAS INDEXADAS FOI RESOLVIDA PELA NUVEM, QUE MEDE URL A URL: são 49 de 52 (94%), e não 52.** As fora do índice estão NOMEADAS em `dados/search-console-2026-10-14.md`: `/peixes/acaras/` e `/peixes/tetras/` em **"Discovered - currently not indexed"** — e a terceira é a própria **home `/`, com status `?`**. **A home está indexada:** a tela dá a ela 4 impressões na posição 2,3 nesta mesma janela. O `?` é **defeito do instrumento**, não da ilha — a URL Inspection não devolveu veredito para a raiz do domínio e o script imprimiu `?` em vez de dizer que não soube. **Isso é item para a Fundação consertar no `ferramentas/search-console.py`: status desconhecido tem de sair escrito como desconhecido, nunca entrar na conta de não indexada.** Com a home fora da conta, o número honesto é **50 de 52**. O relatório da tela ("Indexados 52 / Não indexadas 8") conta a propriedade inteira e não o sitemap: os dois números medem conjuntos diferentes e não se contradizem. **MEDIDA NAS DUAS FONTES — tela do Chrome do Raphael e leitura pela nuvem, que FUNCIONOU (commit `af889ba`, 19h57Z).** As duas janelas diferem em um dia (05→11/10 na tela, 06→12/10 na nuvem), e é isso que explica 580 contra 509. |
| 2026-10-21 | 52 | 50 | 96% | 625 (janela 13→19/10, 7 dias, pela nuvem) | 1 | 6,9 | **A SÉRIE AUTORIZA DOBRAR, e não é a rampa que limita esta ilha — igual a 14/10.** 50 de 52 no índice (96%), **0 sem veredito** (o conserto do instrumento de 15/10 FECHOU: nenhum `— ?` na lista de não indexadas), 625 impressões e 47 páginas distintas com impressão. O gatilho "indexou E apareceu" da 14.6 está cumprido com folga. **O que trava URL nova aqui continua sendo a seção 30** — SERP brasileira não vista com os olhos —, nunca a 14.6. | **A SEMANA EM QUE A IMPRESSÃO SUBIU E O CLIQUE CAIU: 509 → 625 impressões (+23%) e 4 → 1 clique**, CTR 0,8% → **0,2%**, posição 6,4 → 6,9 (comparação nuvem contra nuvem, 06→12/10 contra 13→19/10). As 2 fora do índice são as duas mães de sempre, `/peixes/acaras/` e `/peixes/tetras/`, as duas em "Discovered - currently not indexed". Fonte: `dados/search-console-2026-10-21.md`. |
| 2026-10-28 | 52 | 50 | 96% | 641 (janela 20→26/10, 7 dias, pela nuvem) | 4 | 6,4 | **A SÉRIE AUTORIZA DOBRAR, e não é a rampa que limita esta ilha — terceira leitura seguida dizendo isso.** `piso: atingido`, 50 de 52 no índice (96%), **0 sem veredito**, 641 impressões e 4 cliques: o gatilho "indexou E apareceu" da 14.6 está cumprido com folga. **O que trava é o FOCO (1.2): a rodametria é foco total e absoluto desde 27/10 e esta ilha está em modo de medição (1.2-b.1).** | **MELHOR SEMANA DE CLIQUE DA HISTÓRIA DESTA ILHA: 1 → 4**, com impressões de 625 → **641** e posição de 6,9 → **6,4**. **AS DUAS ÚNICAS NÃO INDEXADAS SÃO AS DUAS MÃES DE CATEGORIA** — `/peixes/acaras/` e `/peixes/tetras/`, as duas em "Discovered - currently not indexed" — e as filhas delas são as páginas de maior impressão da ilha nesta janela (tetra-neon 78, acará-bandeira 70). Mãe fora do índice com filha dentro é sinal de rastreamento, não de qualidade. **NA JANELA DE 28 DIAS, lida no Chrome do Raphael: 2.220 impressões, 13 cliques, CTR 0,6%, posição média 6,6, 54 páginas com impressão e 64 URLs no índice** — as 12 a mais que o sitemap são as `/peixes-2__trashed/…`, que foram medidas hoje da nuvem e respondem **301**: é comportamento certo, não é defeito e não pede conserto. Fonte: `dados/search-console-2026-10-28.md` (nuvem) e Search Console no navegador. **ERRATA DA PRÓPRIA SENTINELA, E É A MESMA DE 14/10/2026, PELA SEGUNDA VEZ.** Esta linha nasceu dizendo que o disparo das 19h41Z "não produziu commit em 10 minutos" e que o das 19h51Z produziu. **Falso, e o `MAOS-LOG.md` prova:** o PRIMEIRO disparo funcionou e gravou os três arquivos no commit `14cacfc`; o SEGUNDO não gravou nada — ele achou os três destinos ausentes, rodou o script de novo, levou push recusado, viu conflito `AA` nos três arquivos no rebase e abortou, obedecendo à própria instrução de não reescrever arquivo que já existe. **A leitura pela nuvem funcionou em UM disparo; o que faltou foi paciência da Sentinela.** A lição de 14/10 estava escrita e não foi obedecida: *"'não apareceu ainda' não é 'falhou', e o tempo de espera tem de ser maior que o tempo de execução do que se espera — o disparo de Search Console leva ~15 min"*. Hoje a Sentinela esperou 10 e disparou de novo aos 10. **O segundo disparo não causou dano porque a instrução dele trazia a trava "se o arquivo já existir com conteúdo, não reescreva" — a trava foi o que salvou, não o julgamento.**
| 2026-11-04 | 52 | 50 | 96% | 601 (janela 27/10→02/11, 7 dias, pela nuvem) | 2 | 6,2 | **MANTÉM — a série AUTORIZA dobrar (96% indexada, 601 impressões, apareceu), mas o foco total e absoluto na rodametria (1.2) impede construção nesta ilha. Nenhuma leva nova.** | Indexação **50 de 52 (96%)** pela terceira leitura seguida, 2 não indexadas e **0 sem veredito**. As duas fora do índice são as MESMAS de 28/10 e são as duas mães de categoria: `/peixes/acaras/` e `/peixes/tetras/`, as duas em "Discovered - currently not indexed", com as filhas delas entre as páginas de maior impressão da ilha. Impressão 641 → **601 (−6%)**, clique 4 → **2**, CTR 0,6% → 0,3%, posição 6,4 → **6,2**. Fonte: `dados/search-console-2026-11-04.md`, conferida contra a tela do Chrome do Raphael — **as duas fontes bateram EXATAMENTE** (601/2/6,2). |
| 2026-11-11 | 52 | 52 | 100% | 523 (janela 03→09/11, 7 dias, no navegador) | 5 | 6,5 | **MANTÉM — a série AUTORIZA dobrar (523 impressões, 5 cliques, posição 6,5), mas o foco total e absoluto na rodametria (1.2) impede construção nesta ilha. Nenhuma leva nova.** | **O MELHOR NÚMERO DE CLIQUE DA HISTÓRIA DESTA ILHA: 2 → 5**, com impressões de 601 → **523 (−13%)**, CTR de 0,3% → **1,0%** e posição de 6,2 → 6,5. **A ILHA FECHOU 100% DE INDEXAÇÃO PELA PRIMEIRA VEZ: 50 de 52 em 21/10, 28/10 e 04/11, e hoje 52 DE 52, com 0 não indexadas e 0 sem veredito**, medido URL por URL pela URL Inspection em `dados/search-console-2026-11-11.md`. **As duas que faltavam eram as duas mães de categoria, `/peixes/acaras/` e `/peixes/tetras/`, presas em "Discovered - currently not indexed" desde 21/10 — e as duas ENTRARAM, com impressão medida na mesma janela** (`/peixes/acaras/` 5 impressões em 6,2 e `/peixes/tetras/` 4 em 18,0). Mãe de categoria no índice é a condição que a 16.4 pede para a malha funcionar, e ela está cumprida. *(ERRATA: a primeira gravação desta linha dizia "61 na PROPRIEDADE", "—" de percentual e "a leitura pela nuvem FALHOU nesta data". A nuvem NÃO falhou — o commit `2169969` gravou os quatro arquivos às 19h51Z e o `raw.githubusercontent.com` serviu 404 em cache por mais de 20 minutos mesmo com `?v=`. Os 61 do relatório de Páginas são da PROPRIEDADE e incluem as `/peixes-2__trashed/…`; o número da série é o do sitemap, e ele é 52 de 52.)* **Sitemap `https://aquametria.com.br/wp-sitemap.xml`: Processado, 52 páginas encontradas, última leitura do Google em 08/11 — sem defeito.** Fonte: Search Console no Chrome do Raphael, 11/11 19h5xZ. |
| 2026-11-18 | 52 | 51 | 98% | 477 (janela 10→16/11, 7 dias; nuvem e tela bateram exatamente) | 3 | 6,3 | **MANTÉM** — `piso: atingido` e a série autoriza dobrar (98% indexada, 477 impressões, 3 cliques); o que impede leva nova é o foco total e absoluto na rodametria (1.2), nunca a 14.6 | A ÚNICA NÃO INDEXADA TEM 13 IMPRESSÕES, E ISSO NÃO É DEFEITO DE SITE: `/peixes/tetras/quantos-litros-para-tetra-neon/` deu "Crawled - currently not indexed" na URL Inspection e mediu 13 impressões na posição 6,7 na MESMA janela — o próprio `ferramentas/search-console.py` imprime a contradição na seção "DIVERGÊNCIA DO INSTRUMENTO". Era 52 de 52 (100%) em 11/11. A página está servindo; não se escreve bloco em cima deste sintoma. 0 sem veredito. Fonte: `dados/search-console-2026-11-18.md` (nuvem) + Search Console no Chrome do Raphael, 18/11 19h5xZ. |
| 2026-11-25 | 52 | 51 | 98% | 427 (janela 17→23/11, 7 dias; nuvem e tela bateram exatamente) | 4 | 5,1 | **MANTÉM** — a série autoriza dobrar (98% indexada, 427 impressões, 4 cliques); o foco total na rodametria impede construção | A DIVERGÊNCIA DO INSTRUMENTO DE 18/11 SE RESOLVEU PARA O LADO RUIM. A única URL fora do índice é `/peixes/tetras/quantos-litros-para-tetra-neon/`, em "Crawled - currently not indexed" pela SEGUNDA leitura seguida — e nesta janela ela tomou ZERO impressão (tinha 13 em 6,7 em 18/11 e 211 em 28 dias em outubro). Em 18/11 o veredito negativo convivia com impressão medida e isso foi lido como veredito instável; hoje não há mais o que conciliar. 0 sem veredito. Sitemap Processado, lido pelo Google em 19/11. Posição média 5,1 é a melhor da história desta ilha. |
| 2026-12-02 | 52 | 56 indexadas na PROPRIEDADE pela tela (n/d URL a URL: a nuvem falhou) | — | 344 (janela 24→30/11, 7 dias, Chrome do Raphael) | 1 | 6,3 | **MANTÉM** — `piso: atingido` e a série continua autorizando dobrar (344 impressões, 1 clique, 38 páginas com impressão); o que impede leva nova é o foco total e absoluto na rodametria (1.2), nunca a 14.6 | **A IMPRESSÃO CAIU 19% E O CLIQUE CAIU DE 4 PARA 1: 427 → 344, cliques 4 → 1, posição 5,1 → 6,3.** Três números piorando juntos, e nenhum deles é defeito de site medido: a ilha está em modo de medição, nada foi publicado e nada foi tocado. **A LEITURA PELA NUVEM FALHOU NOS DOIS DISPAROS** (19h41:45Z e 19h46:23Z de 02/12; `MAOS-LOG.md` nas mesmas 11.671 linhas e 404 nas quatro ilhas doze minutos depois, com o log aberto ANTES de declarar a falha), então não há atribuição URL a URL nesta linha e o número de indexadas é o da PROPRIEDADE: **56 indexadas e 35 não indexadas**, com **18 em "Página com redirecionamento"**, 7 em "Rastreada, mas não indexada", 4 em 404, 4 em canônica alternativa, 1 noindex e 1 bloqueada por robots.txt. **O ACHADO DE MALHA QUE ESSES 18 REDIRECIONAMENTOS APONTAM, e ele é de receita indireta:** duas URLs com **data no caminho** aparecem servindo impressão nesta janela — `/2026/09/08/quanta-midia-biologica-o-aquario-precisa/` com **13 impressões na posição 5,1** e `/2026/09/08/quantos-lumens-por-litro-aquario-plantado/` — e a 14.4 manda que arquivo por data do CMS fique **fora do sitemap e de preferência com `noindex`**. Elas não estão nas 52 do sitemap e estão no índice tomando impressão: é a cauda do dono anterior do padrão de permalink, não da malha desta ilha, e está despachada. |
| **ERRATA de 2026-12-02, 20h3xZ — A LINHA ACIMA ESTA ERRADA NA INDEXACAO, E O NUMERO CERTO E MELHOR: 51 DE 52 (98%), NAO "56 NA PROPRIEDADE".** | 52 | 51 | 98% | 344 | 1 | 6,3 | **MANTEM** — inalterado: a serie autoriza dobrar e o que impede e o foco (1.2), nunca a 14.6 | **Duas correcoes, e as duas vem do mesmo fato: a leitura pela nuvem NAO falhou.** O commit `171dda9` gravou os quatro arquivos as **19h58Z**, quatro minutos depois da ultima conferencia da Sentinela — quarta ocorrencia do mesmo erro nesta fabrica (07/10, 14/10, 11/11, hoje), e a regra nova e de calendario: **a leitura leva ~17 minutos e nao se declara falha antes de 20 minutos do PRIMEIRO disparo.** **(1) A INDEXACAO: a nuvem mediu URL A URL e a linha pronta dela e `\| 2026-12-02 \| 52 \| 51 \| 98% \| 344 \| 1 \|` — 51 indexadas, 1 nao indexada, 0 sem veredito.** Os "56 indexadas" da linha acima sao da PROPRIEDADE, que conhece mais URLs que o sitemap: numero certo de propriedade e errado de ilha. **A UNICA FORA DO INDICE, NOMEADA COM O MOTIVO DO GOOGLE: `/peixes/tetras/quantos-litros-para-tetra-neon/`, em "Crawled - currently not indexed" pela TERCEIRA leitura seguida**, e com zero impressao pela segunda janela — era a pagina de maior volume que esta ilha ja teve (211 impressoes em 28 dias em outubro). A aposta de 18/11 caiu para o lado ruim e ficou la. **(2) Os 18 "Pagina com redirecionamento" e os 7 "Rastreada mas nao indexada" citados acima continuam valendo e continuam sendo numero de PROPRIEDADE** — nao ha nenhuma URL do sitemap nesses estados. Impressao (344), clique (1) e posicao (6,3) bateram exatamente entre tela e nuvem. |
| 2026-12-09 | 52 | 51 | 98% | 384 (janela 01→07/12, 7 dias; nuvem e tela bateram exatamente) | 2 | 8,6 | **MANTÉM** — `piso: atingido` e a série continua autorizando dobrar (384 impressões, 2 cliques, 98% indexada); o que impede leva nova é o foco total e absoluto na rodametria (1.2), nunca a 14.6 | **A IMPRESSÃO E O CLIQUE VOLTARAM A SUBIR E A POSIÇÃO PIOROU: 344 → 384 impressões (+12%), 1 → 2 cliques, posição 6,3 → 8,6.** Leitura pela nuvem FUNCIONOU e mediu URL A URL: 51 indexadas, 1 não indexada, 0 sem veredito em 52 URLs do sitemap. **A ÚNICA FORA DO ÍNDICE É A MESMA, PELA QUARTA LEITURA SEGUIDA: `/peixes/tetras/quantos-litros-para-tetra-neon/`, em "Crawled - currently not indexed"**, com zero impressão pela terceira janela — era a página de maior volume que esta ilha já teve (211 impressões em 28 dias em outubro). **ACHADO NOVO, E É DE CANIBALIZAÇÃO MEDIDA: um caminho `__trashed` está no índice tomando impressão e disputando a MESMA consulta com a página viva.** `/peixes-2__trashed/ciclideos-anoes/quantos-litros-para-ramirezi/` aparece com **9 impressões em 5,8** e `/peixes-2__trashed/acaras/` com 2 em 4,5; e na consulta `peixe eletric blue` as DUAS versões aparecem na MESMA posição 5,0 — a `__trashed` e a viva `/peixes/ciclideos-anoes/quantos-litros-para-ramirezi/`. Não estão nas 52 do sitemap. É a mesma família dos 18 "Página com redirecionamento" da leitura de 02/12: cauda de URL antiga que o índice guarda. **Fica REGISTRADO e não despachado**, porque esta ilha está em modo de medição (1.2-b.1) e o foco é da rodametria; a próxima execução que a reservar tem o número na mão. Relatório de Páginas da PROPRIEDADE (número de propriedade, não de sitemap): 53 indexadas e 38 não — 21 em "Página com redirecionamento", 7 em "Rastreada mas não indexada", 4 em 404, 4 em canônica alternativa, 1 noindex e 1 robots.txt. As páginas de maior tração: `/calculadora-de-midia-filtrante/` com 140 impressões em 4,8 e 1 clique, e `/calculadora-de-vazao-do-filtro/` com 25 em 5,9 e 1 clique. |
| 2026-12-16 | 52 | 51 | 98% | 304 (janela 08→14/12, 7 dias, leitura pela nuvem) | 3 | 8,1 | **MANTÉM** — `piso: atingido` e a série continua autorizando dobrar (304 impressões, 3 cliques, 98% indexada); o que impede leva nova é o foco total e absoluto na rodametria (1.2), nunca a 14.6 | **A IMPRESSÃO CAIU 21% E O CLIQUE SUBIU: 384 → 304 impressões, 2 → 3 cliques, posição 8,6 → 8,1.** Dois números melhorando e um piorando, e nenhum deles é defeito de site medido: 51 de 52 indexadas (98%) pela segunda leitura seguida, 0 sem veredito, e a única fora segue sendo `/peixes/tetras/quantos-litros-para-tetra-neon/`, **quinta leitura em "Crawled - currently not indexed"**, com zero impressão pela quarta janela. **O CLIQUE É O MELHOR NÚMERO DA ILHA DESDE 25/11 e os três saíram da mesma página:** `/calculadora-de-midia-filtrante/`, 118 impressões em 4,8. **A CANIBALIZAÇÃO POR CAMINHO `__trashed` CRESCEU, de 11 para 16 impressões:** `/peixes-2__trashed/ciclideos-anoes/quantos-litros-para-ramirezi/` com 14 em 5,2 e `/peixes-2__trashed/acaras/` com 2 em 8,0 — as duas fora das 52 URLs do sitemap. **E UMA PÁGINA DESABOU DEZ CASAS SEM NINGUÉM TOCAR NELA:** `/calculadora-de-iluminacao/` foi de 8,9 para **18,5**, saindo da primeira página e entrando na banda 11-20. Fonte: `dados/search-console-2026-12-16.md`. |
| 2026-12-23 | 52 | 52 | 100% | 249 (janela 15→21/12, 7 dias; nuvem e tela bateram exatamente) | 2 | 10,2 | **MANTÉM** — `piso: atingido` e a série continua autorizando dobrar (100% indexada, 249 impressões, 2 cliques); o que impede leva nova é o foco total e absoluto na rodametria (1.2), nunca a 14.6 | **A ILHA FECHOU 100% DE INDEXAÇÃO PELA SEGUNDA VEZ NA HISTÓRIA, E QUEM ENTROU FOI A PÁGINA QUE ESTAVA FORA HÁ CINCO LEITURAS:** 52 de 52, 0 não indexada e 0 sem veredito, medido URL a URL em `dados/search-console-2026-12-23.md`. `/peixes/tetras/quantos-litros-para-tetra-neon/`, presa em "Crawled - currently not indexed" desde 18/11 e com ZERO impressão por quatro janelas seguidas, **entrou no índice e mediu 10 impressões na posição 3,8** — era a página de maior volume que esta ilha já teve (211 impressões em 28 dias em outubro). **A impressão caiu 18% e o clique caiu de 3 para 2: 304 → 249, posição 8,1 → 10,2.** **A CANIBALIZAÇÃO POR CAMINHO `__trashed` DESABOU DE 16 PARA 2 IMPRESSÕES**: `/peixes-2__trashed/ciclideos-anoes/quantos-litros-para-ramirezi/` de 14 para 1 e `/peixes-2__trashed/acaras/` de 2 para 1. A tendência que crescia havia duas leituras se inverteu **sozinha**, sem ninguém tocar em nada, e é a terceira leitura seguida em que este achado fica REGISTRADO e não despachado (1.2-b.1). **E UMA PÁGINA DESABOU QUARENTA E OITO CASAS SOZINHA:** `/calculadora-de-potencia-do-aquecedor/` foi de 4,7 para **52,9** com 12 impressões — é exatamente a página que havia SUBIDO vinte e três casas sozinha na leitura de 16/12. `/calculadora-de-iluminacao/` fez o caminho contrário, de 18,5 para **7,8**, e voltou à primeira página. Duas páginas, dois movimentos grandes em sentidos opostos, nenhum byte tocado nas duas: é oscilação do índice, não efeito de trabalho. Fonte: `dados/search-console-2026-12-23.md` (nuvem) e Search Console no Chrome do Raphael, que bateram EXATAMENTE em impressão, clique e posição.

## Levas publicadas — o que cada uma mira, para a leitura ter o que medir

A seção 14.9 manda cada página nascer com duas promessas escritas: a consulta que ela mira e por que ela consegue chegar às dez primeiras. Elas moram no registro do snippet que serve a página; esta tabela é o índice delas, para a leitura semanal não precisar abrir código.

| leva | data | URLs | consulta-alvo de cada uma | classificação da SERP na véspera | posição medida |
|---|---|---|---|---|---|
| malha 1 — eixo `/peixes/` | 2026-09-12 | `/peixes/` · `/peixes/tetras/` · 3 fichas de tetra | "quantos litros por peixe aquário" · "quantos litros para tetras" · "quantos litros para tetra neon" · "quantos litros para neon cardinal" (desde 05/11/2026 "quantos litros para tetra cardinal") · "quantos litros para mato grosso peixe" | **ALVO nas três fichas** (12/09/2026): top 7 a 9 de blog de nicho, loja e portal; nenhum domínio forte, nenhum número atribuído a fonte nomeada, e eles se contradizem entre si (40 L para 8 a 10 neons contra 20 L para 6 a 8; cardume de 3 contra cardume de 6 no mato-grosso) | ainda não — nasceram hoje |
| malha 2 e 3 — `/peixes/tetras/` e `/peixes/corydoras/` | 2026-09-12 | 4 fichas de tetra · a categoria coridoras + 4 fichas | "quantos litros para tetra ember" · "quantos litros para tetra brilhante" · "quantos litros para rodostomo" · "quantos litros para tetra negro" · "quantos litros para coridoras" · "quantos litros para coridora bronze" · "quantos litros para coridora pimenta" · "quantos litros para coridora panda" · "quantos litros para coridora sterbai" | **ALVO**, classificadas na MESMA data da leva 1 (12/09/2026) — a constante `AQUAMETRIA_PEIXES_SERP_EM` do snippet, e o `porque` de cada ficha traz a leitura dela. A do rodóstomo é a única do eixo em que alguém do top publica a base (80 × 30 × 40 cm), e publica sem dizer de onde tirou | ainda não |
| **malha 4 — `/peixes/bettas/`** | classificada em **2026-09-13**, **publicada em 2026-09-14** | `/peixes/bettas/` + 3 fichas: betta · colisa-anão · gurami mel | "quantos litros para gourami" (categoria) · "quantos litros para um betta" · "quantos litros para colisa anão" · "quantos litros para gurami mel" | **ALVO nas quatro.** Ver a leitura inteira embaixo desta tabela | a medir |
| **malha 5 — `/peixes/vivaparos/`** | fichas classificadas em **2026-09-13**, mãe em **2026-09-14**, publicada em **2026-09-14** | `/peixes/vivaparos/` + 3 fichas: platy · peixe-espada · plati variatus | "quantos litros para peixes vivíparos" (categoria) · "quantos litros para platy" · "quantos litros para peixe espada" · "quantos litros para plati variatus" | **ALVO nas quatro.** A da mãe é a mais limpa do eixo: nenhuma das sete primeiras respostas fala de vivíparo — a consulta devolve as páginas genéricas de "quantos peixes cabem", com a regra por centímetro em três versões que discordam entre si. A do peixe-espada é a de maior distância entre fonte e mercado: a SERP recomenda 60 L para o peixe que o compêndio declara com 120 cm de frente | a medir |
| **malha 6 — `/peixes/ciclideos-anoes/`** | classificada e publicada em **2026-09-14** | `/peixes/ciclideos-anoes/` + 3 fichas: ramirezi · apistogramma agassizi · papilocromis | "quantos litros para ciclídeo anão" (categoria) · "quantos litros para ramirezi" · "quantos litros para apistogramma agassizi" · "quantos litros para papilocromis" | **ALVO nas quatro.** Na do apistogramma OITO dos nove primeiros são páginas de produto, que vendem o peixe e não respondem à pergunta. Na do papilocromis, ninguém publica os 120 cm de frente que o compêndio declara para o grupo de 6 a 8, que é o arranjo que a própria fonte recomenda | a medir |
| **malha 7 — `/peixes/danios-e-rasboras/`** | classificada e publicada em **2026-09-22** | `/peixes/danios-e-rasboras/` + 3 fichas: paulistinha · rasbora arlequim · tanictis | "quantos litros para danios e rasboras" (categoria) · "quantos litros para paulistinha" · "quantos litros para rasbora arlequim" · "quantos litros para tanictis" | **ALVO nas quatro.** Ver a leitura inteira embaixo desta tabela | a medir |
| **malha 8 — `/peixes/acaras/`** | classificada e publicada em **2026-09-22** | `/peixes/acaras/` + 3 fichas: acará-bandeira · oscar · acará-disco | "quantos litros para acará" (categoria) · "quantos litros para acará bandeira" · "quantos litros para oscar" · "quantos litros para acará disco" | **ALVO nas quatro.** O defeito das quatro SERPs não é o número errado, é o SUJEITO trocado: a consulta da categoria responde por três espécies diferentes na mesma tela sem dizer de qual é cada número. Ver a leitura inteira embaixo desta tabela | a medir |
| **malha 9 — `/peixes/barbos/`** | classificada e publicada em **2026-09-23** | `/peixes/barbos/` + 3 fichas: barbo sumatra · barbo rosado · barbo cereja | "quantos litros para barbo" (categoria) · "quantos litros para barbo sumatra" · "quantos litros para barbo rosado" · "quantos litros para barbo cereja" | **ALVO nas quatro.** O defeito da consulta da categoria é o mesmo SUJEITO TROCADO da leva 8, em dose maior: as nove respostas falam de barbos DIFERENTES — ouro, tinfoil, nigrofasciatus, titéia — e devolvem de 30 L a 300 L sem dizer de qual peixe cada número fala. Nas três fichas ninguém publica a base declarada (80 × 30, 100 × 30 e 60 × 30 cm), e na do cereja uma das páginas manda manter "ao menos três indivíduos", metade do grupo mínimo que o compêndio declara. Ver a leitura inteira embaixo desta tabela | a medir |

> **AS LINHAS DAS LEVAS 5 E 6 FORAM ESCRITAS EM 22/09/2026, pela leva 7, e não no dia delas.** As duas levas saíram em 14/09/2026, com a SERP classificada e registrada no `porque` de cada página do snippet — o dado nunca se perdeu —, e esta tabela ficou em quatro linhas por oito dias. Ela existe para a leitura semanal **não precisar abrir código**, então tabela incompleta aqui é a leitura semanal lendo um eixo de 12 URLs como se fosse de 20. O conteúdo destas duas linhas foi copiado do registro do snippet e do `REGISTRO.md`, não remedido: é índice, e o índice não reclassifica SERP. **É a mesma família do que a leva 7 achou no portão da voz no mesmo dia** — lista escrita à mão que a leva seguinte tem de lembrar de alimentar, e que não avisa quando alguém esquece.

> **ESTA TABELA ESTAVA PARTIDA EM TRÊS, E FOI REMONTADA EM 22/09/2026 — nenhuma palavra de linha nenhuma foi mudada, e as sete reticências foram abertas.** As linhas das levas 5, 6 e 7 estavam separadas do cabeçalho por linha em branco: em Markdown isso são três tabelas, e as duas de baixo, sem cabeçalho, saem da tela como texto solto. Quem lê o arquivo renderizado via quatro levas e mais um parágrafo torto. Junto com a remontagem, as sete consultas escritas como `"...tetra brilhante"` passaram a trazer a consulta inteira: a abreviação era do olho, e o índice agora tem portão — `ferramentas/conferir-indice-de-levas.py` cobra que TODA página do eixo `/peixes/` apareça aqui, pelo endereço ou pela consulta-alvo declarada no próprio snippet que a publica. Era a segunda das duas listas escritas à mão que a leva 7 nomeou em 22/09/2026 e deixou em aberto; a primeira, a do portão da voz, foi fechada no mesmo dia.

## A classificação de SERP da leva 9 — `/peixes/barbos/`, medida em 23/09/2026

Quatro consultas, medidas nesta execução pela 14.9, **antes** de a categoria e as
três fichas serem escritas. O método e o limite dele são os das levas 7 e 8: busca
em português, leitura do top 9 ou 10, classificação de quem ocupa e do que eles
publicam como número — e nenhuma das páginas foi aberta, então o que está medido é
o que a SERP mostra, que é o que o leitor compara com a nossa.

**`quantos litros para barbo` (a mãe).** Top 9: dois artigos do mesmo blog de
nicho (Aquarismo Paulista), quatro páginas de produto de loja (Pró-Aquarista duas
vezes, Jack Fish, Kauar), um portal de bicho de estimação, um blog de aquarismo e
uma loja estrangeira. Nenhum marketplace grande, nenhum domínio forte. **O defeito
é o SUJEITO trocado, e é o mesmo da leva 8 em dose maior:** a pergunta é sobre
"barbo" e as nove respostas falam de barbos DIFERENTES — barbo ouro, barbo
tinfoil, barbo nigrofasciatus, barbo titéia —, devolvendo 30 L, 80 L, 96 L e 300 L
sem que dê para saber de qual peixe cada número fala. O tinfoil pede dez vezes o
do cereja e os dois saem na mesma tela como "barbo". **ALVO** do tipo que esta
tabela resolve por desenho: uma linha por espécie, com a faixa de temperatura ao
lado do espaço.

**Uma coisa que a SERP desta categoria ensinou e que não virou página:** duas das
lojas do top organizam a prateleira como **"barbos e danios"** no próprio endereço
(`/barbos-e-danios/`, `/barbus-e-danios/`). O varejo junta o que este eixo separa
em duas categorias — e as duas continuam separadas, porque o critério de cada uma
é verificável no banco e nenhuma espécie cai nas duas: nenhum dos três barbos traz
`danio`, `rasbora` ou `paulistinha` entre os nomes populares. Fica registrado
porque é o tipo de coisa que a próxima categoria deste eixo vai encontrar de novo.

**`quantos litros para barbo sumatra`.** Top 9: dois blogs de loja, duas páginas
de produto (RS Discus, Aquafam), um blog de nicho, um portal de bicho de
estimação, um site de conteúdo genérico, um fórum e uma loja com lote de dez.
Nenhum domínio forte. Os números vão de 60 L a 100 L sem atribuição, e o cardume
mínimo aparece como 5 e como 8 a 10 **na mesma tela** — que é o mesmo par que as
nossas duas fontes declaram, com a diferença de que a nossa página diz de quem é
cada número. Ninguém publica a base de 80 × 30 cm. **ALVO**, e a prova de que a
pergunta existe está no próprio top 9, em forma de fórum: *"pode quantos barbo
sumatra num aquário de 70 litros"*.

**`quantos litros para barbo rosado`.** Top 9: cinco páginas de produto de loja
(Fazenda Submersa, Aquarium Crystal, AquaOrinoco, Pró-Aquarista duas vezes), um
blog de nicho, um portal de espécies, um WordPress de 2011 e um site de conteúdo.
Nenhum domínio forte. Os números vão de 75 L para quatro exemplares a 150 L como
mínimo recomendado, passando por 96 L de um 80 × 30 × 40 cm, e o grupo mínimo sai
como 4 e como 6 — **abaixo dos 8 que o compêndio declara**. Duas coisas que
nenhuma das nove diz: que este é o barbo de faixa subtropical, e a base de
100 × 30 cm. **ALVO**, e é a SERP em que o sujeito troca DENTRO de um resultado:
um dos nove serve o título do barbo rosado num endereço de barbo cereja.

**`quantos litros para barbo cereja`.** Top 9: duas páginas de produto de loja
brasileira (Pró-Aquarista), duas de loja portuguesa, dois artigos do mesmo blog de
pesca, um blog de nicho, um portal de bicho de estimação e duas páginas de um
WordPress de 2009. Nenhum domínio forte, e duas das nove são de outro mercado. Os
números vão de 30 L a 50 L sem atribuição, e o pior deles não é o litro: uma das
páginas manda manter **"ao menos três indivíduos"**, metade dos 6 a 10 que o
compêndio declara como compra mínima. Ninguém publica a base de 60 × 30 cm.
**ALVO.**

**O que as quatro têm em comum, e é o que a leva paga:** em nenhuma delas alguém
publica a **temperatura** como critério de convivência. A tabela desta categoria
publica as três faixas lado a lado — 18 a 22 °C, 20 a 26 °C e 23 a 27 °C —, e com
elas a informação que nenhuma das nove tem: o barbo rosado e o barbo cereja não
dividem a mesma água, e o sumatra é o único que alcança os dois.

## A classificação de SERP da leva 8 — `/peixes/acaras/`, medida em 22/09/2026

Quatro consultas, medidas nesta execução pela 14.9, **antes** de a categoria e as
três fichas serem escritas. O método e o limite dele são os da leva 7, escritos
logo acima e não repetidos aqui: a classificação sai da ferramenta de busca desta
nuvem, mede **quem publica** e **que número publica**, e não a ordem exata do top
10 para um usuário no Brasil.

**Quem ocupa o top das quatro, contado:** blogs e enciclopédias de aquarismo
(Aquarismo Paulista, Aquaristz, Aquario Vivo, Tô Aquariando, Aquários Sobrinho),
**dois fabricantes de ração** (Alcon, Grupo Sarlo), uma revista de aquicultura
(Panorama da Aquicultura), **um varejista de pet de domínio forte** (Petz), sites
de criador de disco (BeloDisco, peixeacaradisco.com.br), a revista de uma loja
estrangeira (zooplus.pt), páginas de produto (Pró-Aquarista, Fazenda Submersa),
um vídeo, um fórum, um Blogspot de 2011, um agregador de perguntas e um
marketplace estrangeiro. **Nenhuma fazenda de conteúdo ocupando quase tudo** — o
caso que a 14.9 classifica como ALVO, nas quatro.

**Isto é diferente das sete levas anteriores e fica dito:** é a primeira SERP do
eixo em que aparecem **fabricante** e **domínio forte** ao mesmo tempo. A 14.9 só
manda a página não nascer quando eles ocupam **quase tudo**, e não é o caso: são
três posições de nove ou dez, e nenhuma delas responde à pergunta com número
atribuído a fonte nomeada. O Alcon e o Sarlo vendem ração e publicam ficha de
espécie sem dimensionar o aquário em centímetros; a Petz publica um guia de
cuidados. **O que eles ocupam é a atenção, não a resposta.**

**Os números que eles publicam, e é aqui que a leva se justifica.** Nenhum dos
quatro conjuntos de resultados atribui um número a fonte nomeada, e os quatro se
contradizem dentro da própria página de resultados:

| consulta | o que o top publica | a distância entre o maior e o menor |
|---|---|---|
| quantos litros para acará bandeira | 200 L para um grupo de 6 · 200 L para 12 exemplares · 150 L para um casal · 60 L num cubo de 40 cm para o casal reprodutor | **contradição aritmética, não de opinião:** os mesmos 200 L para 6 e para 12 |
| quantos litros para oscar | 100 L (mínimo absoluto) · 150 L · 200 L (ideal para um) · "150 cm e mais de 300 L" para vários | **3 vezes** para um exemplar só |
| quantos litros para acará disco | 50 L por adulto · 60 L por peixe · 200 L para três · 250 L para 5 a 6 · 300 L para 4 a 5 | **três destas cinco não podem ser verdade juntas:** 200 L para três é mais por peixe do que 300 L para cinco |
| quantos litros para acará | 60 L · 200 L · 250 L · 300 L, para **três espécies diferentes** na mesma tela | não é distância de número: é **sujeito trocado** |

**A última linha é o achado desta classificação, e ele não tem irmão nas sete
levas anteriores.** Nas outras consultas de categoria o top respondia mal a
pergunta certa; aqui ele responde a **outra pergunta**. "Acará" é nome de
prateleira, não de espécie, e a página de resultados mistura acará-bandeira,
acará comum (*Geophagus brasiliensis*), acará severo, acará do congo e
acará-disco, devolvendo litragens de 60 a 300 L sem que dê para saber de qual
peixe cada número fala. **Quem lê sai com um número e sem saber se ele é o do seu
peixe** — e é exatamente por isso que a página de categoria vale mais aqui do que
em qualquer outra do eixo: ela é uma linha por espécie, com o arranjo ao lado do
espaço.

**O que a ilha publica contra isso, nas quatro páginas:** a base declarada em
centímetros, com o nome do corpo de fonte e a data ao lado de cada linha, e — na
página de categoria — a coluna que nenhuma das dez respostas publica: a **faixa
de temperatura**. O oscar vai de 22 a 25 °C e o acará-disco de 26 a 30 °C, as
duas faixas pela mesma base científica, **sem um grau de interseção**. Dois
peixes vendidos na mesma prateleira, respondidos na mesma página de resultados, e
que não podem dividir o mesmo aquário. Nenhuma conta de litragem responde isso.

**E uma coisa que a ficha do oscar publica e a SERP não:** o compêndio declara
que uma base de 150 × 60 cm é apenas grande o bastante para **UM adulto**, e o
top da consulta publica "150 cm de comprimento e mais de 300 L" como o aquário de
**vários** oscares. É o mesmo número para populações opostas — a mesma família do
que a leva 7 chamou de "número de medidas diferentes não se compara", com uma
diferença: aqui a régua é a mesma e o que muda é **de quem se fala**. A ficha
publica o número com o dono dele.

## A classificação de SERP da leva 7 — `/peixes/danios-e-rasboras/`, medida em 22/09/2026

Quatro consultas, medidas nesta execução pela 14.9, **antes** de a categoria e as
três fichas serem escritas. O método é o das levas 1 a 6, e o limite dele também:
a classificação sai da ferramenta de busca desta nuvem, que não é o Google
brasileiro visto de um IP brasileiro. Ela mede **quem publica** e **que número
publica** — que é o que a 14.9 pede para decidir —, não a ordem exata do top 10
para um usuário no Brasil. Fica dito aqui em vez de ficar subentendido.

**Quem ocupa o top das quatro, contado:** páginas de produto de loja (RSDiscus,
Pró-Aquarista, Kauar, Aqua Stuchi, Fazenda Submersa, Aquarium Crystal,
AquaOrinoco, Barretos), blogs de loja e de pesca (Hiperzoo, Pesca Gerais, Blog do
Pescador), portais genéricos de aquarismo (MyAquarium, Aquarismo Paulista, Meu
Peixinho, Estimação, Vida Aquarista) e dois Blogspots, um de 2008 e um de 2010.
**Nenhuma fazenda de conteúdo de domínio forte, nenhum fabricante, nenhum
marketplace** — o caso que a 14.9 classifica como ALVO, nas quatro.

**Os números que eles publicam, e é aqui que a leva se justifica.** Nenhum dos
quatro conjuntos de resultados atribui um número a fonte nomeada, e os quatro se
contradizem dentro da própria página de resultados:

| consulta | o que o top publica | a distância entre o maior e o menor |
|---|---|---|
| quantos litros para paulistinha | 40 L · 50 L · 60 a 80 L · "pelo menos 80 cm de comprimento" | **2 vezes** em litro, e um dos quatro nem responde em litro |
| quantos litros para rasbora arlequim | 80 L · "40 L para um pequeno grupo de 10" | **2 vezes**, para o mesmo peixe e o mesmo grupo |
| quantos litros para tanictis | 20 L · 30 L · 50 L para 6 · 54 L · 100 L para 20 | **5 vezes**, e o cardume mínimo sai como 3, 5 e 10 na mesma tela |
| quantos litros para danios e rasboras | "danios podem viver em aquários de apenas 10 litros" · 40 L de mínimo para o paulistinha, que é um danio | **4 vezes, na mesma página de resultados** |

**A última linha é o achado desta classificação, e é a maior contradição interna
que este eixo já mediu numa SERP só:** o mesmo conjunto de resultados diz que
danios vivem em 10 L e que o paulistinha — que é um danio, e o danio mais vendido
do Brasil — precisa de 40 L no mínimo. Quatro vezes de diferença, sobre o mesmo
peixe, sem que nenhum dos dois diga de onde tirou o número. É a justificativa da
página de CATEGORIA existir em vez de três fichas soltas: a pergunta no nível do
grupo é respondida hoje por quem não distingue as espécies dentro dele.

**O que a ilha publica contra isso, nas quatro páginas:** a base declarada em
centímetros, com o nome do corpo de fonte e a data ao lado de cada linha, e o
conflito publicado inteiro quando as duas fontes discordam — que é o caso das
três. No paulistinha são 60 e 90 cm de frente (base científica contra compêndio),
e a ilha publica os dois com o maior valendo; no tanictis são 5 e 10 exemplares de
cardume mínimo na MESMA frente de 60 cm, que é o dobro da densidade dependendo de
quem a página citasse.

**E uma advertência de medida que nasceu aqui e vale para toda ficha futura:** o
porte destes registros não está todo na mesma régua — o paulistinha declara 3,8 cm
SL (o corpo sem a cauda) e o tanictis 4,0 cm TL (com ela). A primeira escrita da
linha mestra da categoria dizia "o menor destes três é o que pede o maior
aquário", que é a frase mais forte que a página poderia publicar, e ela **não se
sustenta**: convertidos para a mesma régua os dois podem trocar de lugar. A
página publica o que a tabela paga com qualquer medida, e diz ao leitor que a
coluna de porte serve para ler cada linha e não para ordenar as linhas entre si.
**Comparar número de medidas diferentes é a mesma família da regra da congênere:
parece medição e é vizinhança.**

## A classificação de SERP da leva 4 — `/peixes/bettas/`, medida em 13/09/2026

> **A leva saiu em 14/09/2026**, com as quatro URLs e as quatro declarando
> `serp_em: 13/09/2026` no registro — quem não declarasse herdaria 12/09/2026,
> que seria mentira nestas quatro. Esta seção fica como foi escrita, um dia
> antes das páginas: é a prova de que a classificação veio antes, e não depois.

Escrita ANTES de a leva existir, que é o que a seção 14.9 manda e a 21.3 mantém
de pé abaixo do piso. **As quatro consultas são ALVO**, e nenhuma delas tem no
top uma fazenda de conteúdo com domínio forte fechando a página.

| consulta | quem ocupa o top | os números que eles publicam | veredito |
|---|---|---|---|
| "quantos litros para um betta" | 1 blog de loja grande (Cobasi) e 5 blogs de nicho/portais (peixeseaquarismo, aquariovivo, vigopeixe, manualdoagora, guiadoaquarismo) | **20 L**, **18 L**, **40 L** — e o mesmo texto que diz "mínimo 18" diz "recomendado 40" | **ALVO** |
| "quantos litros para colisa anão" | 3 fichas de aquarismo e 5 páginas de produto de loja (Pró-Aquarista, Fazenda Submersa, Solaqua) | **56 L**, **40 L**, **36 L**, e "40 a 44 L é o mínimo aceitável" | **ALVO** |
| "quantos litros para gurami mel" | 6 fichas de aquarismo e 3 páginas de produto de loja | **40 L**, **36 L** (sozinho), **56 L** (grupo de 3) — e um deles declara a BASE: 60 × 30 × 30 cm | **ALVO** |
| "quantos litros para gourami" (a da categoria) | quase só página de produto de loja, mais um agregador | 40, 54, 60 e **70 L**, cada um de uma espécie diferente, sem dizer de qual | **ALVO** |

**A medição que vale mais que as quatro linhas acima, e ela não é sobre uma
consulta: é sobre duas.** O *Trichogaster lalius* — a colisa-anão, uma espécie
só — aparece com **56 L** numa consulta e com **70 L** na outra, no mesmo dia,
além do 40 e do 36 que já discordavam entre si. **Quatro números para o mesmo
peixe, nenhum atribuído a fonte nomeada, dois deles na primeira página.** É a
tese desta ilha medida por fora dela, e é o parágrafo que a ficha da colisa tem
de ter.

**O que a ilha tem e eles não têm, e é o mesmo de sempre:** a base declarada por
compêndio com nome e data, ao lado das duas réguas brasileiras de lotação com a
atribuição de cada extremo. **O que ela tem A MAIS nesta categoria** — e é o que
justifica a categoria existir em vez de três fichas soltas — é o arranjo social:
sob o mesmo rótulo estão um peixe que vive **sozinho**, um que vive **em casal**
e um que vive **em grupo com hierarquia**, e nenhuma das quatro SERPs distingue
isso. Quem responde "quantos litros para gourami" com um número só está
respondendo a pergunta errada.

**O limite deste método, declarado e não escondido:** a classificação sai da
ferramenta de busca desta nuvem, que não é o Google brasileiro visto de um IP
brasileiro. Ela mede *quem publica* e *que número publica* — que é o que a 14.9
pede para decidir —, e não a ordem exata do top 10 para um usuário no Brasil. É
o mesmo método das levas 1 a 3, e fica dito aqui em vez de ficar subentendido.

**Consequência de código, já resolvida:** esta é a primeira classificação em
data diferente da das páginas no ar, e por isso a data deixou de ser só a
constante `AQUAMETRIA_PEIXES_SERP_EM` e virou o campo `serp_em` do registro
(snippet 1.3.0, 13/09/2026). A leva 4 nasce declarando `'serp_em' => '13/09/2026'`
em cada uma das quatro páginas; quem não declarar, herda 12/09/2026 — que seria
mentira nestas quatro.

## Leitura da série
- **Zero impressão em 2 dias de série NÃO prova palavra-chave errada** — é ausência de evidência. A leitura de 16/09 decide.
- A leva de 08/09 (6 páginas) não indexou nenhuma. **A trava que essa frase criava caiu em 12/09/2026**, pela seção 21 do `ARQUIPELAGO.md` (piso da rampa): com 18 URLs a ilha segue ABAIXO do piso de 40, e abaixo do piso zero impressão não é informação e não trava leva. O fato continua verdadeiro e continua sendo o que a leitura de 16/09 tem de explicar; ele só deixou de ser motivo de congelamento.
- **O que a leitura de 16/09 precisa responder sobre a leva de hoje**, e é diferente do que ela responde sobre a de 08/09: as cinco URLs novas são as primeiras desta ilha com **três níveis de URL, mãe publicada e `BreadcrumbList` com quatro degraus**. Se elas indexarem e a leva de 08/09 continuar fora, a hierarquia é uma hipótese a olhar — e se nenhuma das duas indexar, a causa é do domínio e não da página.
