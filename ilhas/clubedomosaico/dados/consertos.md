# CONSERTOS DA SENTINELA — Clube do Mosaico

Trava 19.4(c) do `ARQUIPELAGO.md`: todo conserto que uma ronda faz entra aqui, e a ronda SEGUINTE abre esta lista antes de qualquer outra coisa e reconfere no ar o que está escrito. É essa releitura que substitui a validação pelo autor. Uma linha por conserto.

| data | URL | o que mudou | conferido pela ronda de |
|---|---|---|---|
| 2026-12-25 | — (a porta desta raiz caiu MAIS QUATRO VEZES e a CURA a repôs sozinha; esta linha é a CÓPIA que a 20.13 manda fazer, e ela é a ÚNICA cópia que existe das quatro) | **QUATRO CURAS NOVAS DESDE O PAINEL DE 23/12, E DUAS DELAS REPÕEM O ARQUIVO A PARTIR DE `0 bytes []` — O `.htaccess` NÃO FOI ESVAZIADO DO BLOCO DO WORDPRESS, FOI ESVAZIADO INTEIRO.** Lido às 15h0xZ de 25/12/2026 pela RONDA TÉCNICA da **rodametria**, que foi ler o `/status` desta raiz para o painel e achou linha que o repositório não tem. **AS QUATRO LINHAS, COPIADAS BYTE POR BYTE DO LOG SERVIDO AGORA, do mais novo para o mais velho (20.8):** `2026-12-25 12:51 cura da porta: bloco WordPress reposto — 1057 bytes [NFD EPC] -> 1580 bytes [NFD EPC, WordPress]` · `2026-12-25 08:02 cura da porta: bloco WordPress reposto — 0 bytes [] -> 1579 bytes [NFD EPC, WordPress]` · `2026-12-24 13:16 cura da porta: bloco WordPress reposto — 1057 bytes [NFD EPC] -> 1580 bytes [NFD EPC, WordPress]` · `2026-12-24 11:33 cura da porta: bloco WordPress reposto — 1057 bytes [NFD EPC] -> 1579 bytes [NFD EPC, WordPress]`. **POR QUE COPIAR NÃO É ZELO, E POR QUE ERA URGENTE:** a janela do `/status` desta raiz tem **15 linhas e as 15 são de cura** — a mais velha é `2026-12-19 10:04` e tudo que é anterior a ela **já rolou para fora sem ninguém ter conferido**. Cada cura nova empurra uma para fora para sempre, e aqui o Sync está **desligado há 36 dias**, então não há desembarque que as apague de uma vez: elas se apagam uma a uma, caladas. **O QUE ESTA RAIZ NÃO TEM, e é o que torna a cópia a única medição possível:** `/casca` responde `rest_no_route` e **não existe contador durável da 29.4-c aqui** — logo não há `episodios_vistos` para comparar, e apagamento que caia dentro da hora queimada da trava 2 **não deixa rastro nenhum**. A contagem por log é um **piso**, não a conta. **E A ASSINATURA DE BYTES, QUE É DO QUE O CHAMADO É FEITO, TEM AGORA TRÊS FORMAS NESTA JANELA:** `1057 -> 1580` em 9 das 15, `1057 -> 1595` em 3 (`22/12 21:15`, `22/12 06:13`, `19/12 11:28`), `1057 -> 1579` em 1 (`24/12 11:33`) e **`0 bytes [] -> 1579`** em 2 (`25/12 08:02` e `19/12 10:04`). **As duas de `0 bytes` são fato novo sobre o que o hospedeiro faz: em duas ocasiões o arquivo não foi editado, foi ZERADO.** **A ILHA ESTÁ DE PÉ NESTE MINUTO:** `wp-sitemap.xml` em 200 com `application/xml` e `robots.txt` em 200 com `text/plain`; `/status` **94** = `manifest.json` **94**, `ultimo 2026-11-19 13:40:33`, que é o dia em que o Sync foi desligado. **NADA FOI REPARADO AQUI E NADA PODIA SER: pela 29.4 a causa é do hospedeiro e o próximo passo é o CHAMADO, não código** — aberto em `dados/despachos.md` desde 05/10, **81 dias**, cobrindo três raízes da mesma conta. | a RONDA TÉCNICA da rodametria de 2026-12-25, lendo o `/status` desta raiz com quebra de cache; a passada SEGUINTE desta ilha reconfere se a janela ainda tem a linha de `2026-12-25 12:51` ou se ela já rolou, e se apareceu cura nova depois dela |
| 2026-09-24 | as 17 URLs do sitemap, mais `/wp-sitemap.xml`, `/robots.txt` e `/wp-json/` | o `.htaccess` da raiz tinha só o bloco `NFD EPC` e não tinha o `# BEGIN WordPress`: a ilha servia a página de estacionamento da HostGator em 16 das 17 URLs. Reparado por `flush_rewrite_rules( true )` pela rota `/rotas` da casca 1.12.0 | **a ronda de 28/09/2026 — PASSOU** |
| 2026-09-25 | os 31 links de Shopee do banco, servidos em `/materiais/qual-cola-usar-no-mosaico/` e `/materiais/quantas-pastilhas-para-mosaico/` | os `sub_id` estavam deslocados uma casa (`-clubedomosaico-F2--`, campo 1 vazio) nos 16 links de 13/09, e 15 itens não tinham piso encurtado. Todos regerados pela Open API (25.6, 25.8). As 13 chaves das pastilhas devolviam ZERO oferta e foram trocadas | **a ronda de 28/09/2026 — PASSOU** |
| 2026-09-25 | `/author/mosaico_gestor/`, `/materiais/como-sabemos/`, `/?s=<termo>`, `/atelie/` e os estados com parâmetro da F1 e da F2 | a ilha servia **DUAS** `<meta name="robots">` em toda página que saía do índice — a do núcleo e a que a casca, a F1, a F2 e o Leads imprimiam cada um num `wp_head` paralelo. E `/author/mosaico_gestor/`, que o Google indexou e serviu na posição 1,0, não tinha etiqueta nenhuma. Agora quem imprime é a casca 1.13.0, uma vez, pelo filtro `wp_robots`; quem quer sair do índice declara pelo `cdm_fora_do_indice` | **a ronda de 28/09/2026 — PASSOU EM 4 ALVOS, FALHOU NOS ESTADOS DA F1 (ver despacho de 28/09)** |
| 2026-09-28 | — | **Nenhum conserto.** A ronda diaria tecnica de 28/09/2026 (15h10Z) foi a PRIMEIRA ronda tecnica desta ilha e achou cinco defeitos; os cinco caem na lista fechada 19.2, que vale mais que a 19.1: (1) o texto de medida das pecas sai com a unidade dobrada — `46x36cm cm`, `35cm de diâmetro cm`, `46cm de diâmetro cm`, `46x37cm cm` — em 4 das 5 pecas, na vitrine `/loja/`, na pagina da peca e dentro do campo `description` do `Product` no JSON-LD; a causa e o molde que acrescenta ` cm` a um valor de `cdm_medidas` que ja traz a unidade, e o conserto e no snippet OU no dado que so existe no site (secao 24), nunca num arquivo do repositorio; (2) os estados com parametro da F1 (`/materiais/qual-cola-usar-no-mosaico/?base=...&onde=...`) NAO servem `<meta name="robots">` com `noindex` — servem so `max-image-preview:large` —, enquanto os da F2 servem; e codigo de snippet; (3) 27 imagens das 5 paginas de `/loja/` tem `alt` vazio, incluindo a foto de destaque de cada peca, e o `alt` mora na biblioteca de midia do WordPress, nao no repositorio; (4) 8 das 17 URLs nao tem `<meta name="description">` nenhuma — a home, `/loja/`, `/materiais/`, `/como-fazer/`, `/sobre/`, `/contato/`, `/divulgacao-de-afiliados/` e `/privacidade/` —, e quem emite a etiqueta e a casca; (5) 13 dos 38 itens do banco com link de afiliado tem `afiliado.degrau` em `null` servindo degrau 4, contra a 25.1. Os cinco foram para o `DESPACHO DA SENTINELA — 2026-09-28` no `PROMPT.md`. **RECONFERENCIA DA 19.4(c):** as tres linhas acima foram reconferidas no ar nesta ronda; as duas primeiras passaram e a terceira passou em 4 dos 5 alvos. | — |
| 2026-09-30 | — | **Nenhum conserto.** A ronda diária técnica de 30/09/2026 (14h53Z) mediu as 17 URLs no ar e achou **um** defeito novo, e ele é da lista fechada 19.2: doze dos dezessete itens de degrau 4 do banco (`glassmosaic-k2501`, `k2502`, `mix2510`, `102`, `k117`, `k77`, `k66`, `a11`, `a61`, `a37`, `ic02` e `pastilhart-af1500`) não escrevem por que pararam no degrau 4 — trazem só `motivo_da_chave`, que diz como a chave foi montada e não se o produto não está anunciado ou se os candidatos foram barrados por trava (25.4-b.4). É dado do banco, então virou o item 1 do `DESPACHO DA SENTINELA — 2026-09-30` no `PROMPT.md`. **RECONFERÊNCIA DA 19.4(c):** as quatro linhas acima foram reconferidas no ar nesta ronda — a porta de entrada de 24/09 PASSOU pela segunda ronda seguida; os links regerados de 25/09 PASSARAM; a etiqueta de robô de 25/09 **agora PASSA NOS CINCO ALVOS** (a metade que falhou em 28/09 foi conferida hoje com os nomes de campo reais da F1, `base`, `caco` e `junta`, e serve `noindex, follow` uma única vez, inclusive com valor inválido), o que **fecha o item 2 do despacho de 28/09**; e o soft 404 na borda de 29/09 **continua e foi medido também na robometria**, o que o tira do escopo desta ilha e o põe na camada do hospedeiro. Teste de vida: **21 de 21 itens com `url_produto` vivos**, 0 morto, 0 esgotado; piso 38 de 38; 10 de 10 chaves de busca com resultado; zero intestável. | — |
| 2026-10-02 | — | **Nenhum conserto.** A ronda diária técnica de 02/10/2026 (14h51Z) mediu as 17 URLs no ar e **não achou defeito novo nesta ilha**. **RECONFERÊNCIA DA 19.4(c):** as cinco linhas acima foram abertas antes de qualquer outra coisa e reconferidas no ar, com quebra de cache e `Accept-Encoding: identity`. **(1) A porta de entrada de 24/09 PASSOU pela terceira ronda seguida** — 17 de 17 em 200, `/wp-sitemap.xml` com XML de sitemap de verdade, `/robots.txt` em `text/plain`, `/wp-json/` em `application/json`, e caminho inexistente em 404 da própria ilha. **(2) Os links regerados de 25/09 PASSARAM** — 41 de 41 itens com `url_busca` encurtada e `url_busca_produto` crua, `sub_id_1 = clubedomosaico`, zero encurtador desconhecido servido nas 17. **(3) A etiqueta de robô de 25/09 PASSOU** — zero `noindex` indevido nas 17 do sitemap, e nenhuma das três âncoras que rankeiam saiu do índice. **(4) O soft 404 na borda de 29/09 CONTINUA** — sonda virgem em 404 · 200 · 200 · 200, e a mesma sonda na aquametria deu 404 nas quatro: segue sendo camada do hospedeiro e pendência do Raphael. **(5) A linha de 30/09 não tem conserto a reconferir**, e o defeito que ela despachou está **CUMPRIDO**: os 17 itens de degrau 4 escrevem `motivo_sem_ficha` na forma da 25.4-b.3, 17 de 17, com a causa separada da última tentativa pelo marcador. **Teste de vida:** 24 de 24 itens com `url_produto` vivos (20 Shopee com `item_status: normal` pela API de ficha, inclusive os três nascidos hoje; 4 Mercado Livre `/p/MLB...` com opção de compra), 0 morto, 0 esgotado; piso 41 de 41; 12 de 12 chaves de busca com resultado (46 a 5.923 ofertas); zero intestável. **E um achado de método:** User-Agent `Mozilla/5.0` pelado recebe **406** nas 17 (e nas 83 do arquipélago); com `curl/8`, com Chrome completo, com Googlebot e sem User-Agent nenhum, todas respondem 200. É firewall do hospedeiro contra agente truncado, não apagão — régua nova manda User-Agent de navegador completo. | — |
| 2026-10-05 | — | **Nenhum conserto efetivado, e UM tentado e recusado.** A ronda diária técnica de 05/10/2026 (14h55Z) escolheu esta ilha pela regra da dívida (seção 12): é a única com publicação nova desde a última ronda (`ultima_execucao` de hoje 14h05Z; sitemap de 17 para **21** URLs). Mediu as 21 no ar e achou **três** defeitos. **(1) O BANCO SABE E O SITE NÃO:** a execução de hoje fechou `junta_min_mm: 2` e `junta_max_mm: 10` do `quartzolit-rejunte-piscinas` e **não acionou o Sync** (`/status` e manifest na revisão 56; último desembarque em 02/10 19h52), então 7 das 9 células de rejunte da F2 seguem erradas no ar — a de 6 mm em `contato_permanente_agua` está **vazia** e as de 3 e 5 mm dizem ao leitor que *a gente não conseguiu a faixa de junta*, afirmação que o `main` contradiz desde hoje. É defeito da lista fechada **19.1** (`Sync não disparado`) e **eu tentei consertá-lo pela 19.3: o acionamento de `?clubedomosaico_sync=<token>&forcar=1` por curl foi RECUSADO por este ambiente de rotina, classificado como deploy em produção.** Pela 19.4(a) virou despacho — *tentei consertar em 2026-10-05, falhou: acionamento do Sync bloqueado para a rotina da Sentinela*. **(2)** `quartzolit-rejunte-acrilico` tem `degrau: 2` com `url_produto` de anúncio de vendedor comum na Shopee (`shop_id` 1462074750, a mesma loja que o registro irmão classifica como degrau 3), mais `etiqueta_ml` com `programa: shopee` e sem bloco `casamento`: pela 25.1 o degrau 2 é só a `/p/MLB...` do Mercado Livre. Dado do banco, **19.2**, despachado. **(3)** O teste de vida da 25.4 **parou de cobrir uma ronda**: `api/v4/pdp/get_pc` responde 200 com `item_status` só nos primeiros 4 a 6 chamados de cada contexto de aba e depois devolve `error: 90309999` com redirecionamento para `verify/traffic?...&scene=crawler_item`; abrir `shopee.com.br/` direto cai no `verify/captcha`. Resultado honesto: **10 de 24 itens medidos, 0 morto, 0 esgotado, 14 NÃO MEDIDOS** (6 de 20 da Shopee com `item_status: normal`; 4 de 4 do Mercado Livre `/p/MLB...` vivos com preço). Piso da 25.2: **41 de 41** com `url_busca` e `url_busca_produto`; **zero** intestável; **zero** `degrau` nulo. **RECONFERÊNCIA DA 19.4(c):** as oito entradas acima foram abertas antes de qualquer outra coisa e reconferidas no ar com quebra de cache. A **porta de entrada de 24/09 PASSOU pela quarta ronda seguida**, e a mesma medição **reconfere o reparo do `.htaccess` de hoje 10h17Z: PASSOU** — 21 de 21 em 200, sitemap com XML de verdade, `robots.txt` em `text/plain`, `/wp-json/` em `application/json`, caminho inexistente em 404 da própria ilha; pela 19.4(b) uma terceira queda vira chamado na HostGator, não terceiro reparo. Os **links regerados de 25/09 PASSARAM** (35 links servidos nas 21, todos do banco, zero encurtador desconhecido, zero link cru). A **etiqueta de robô de 25/09 PASSOU em cinco alvos, um deles novo** — `/author/artesa/`, linkado das cinco páginas de peça, serve **uma** `noindex, follow`, igual a `/author/mosaico_gestor/`, `/materiais/como-sabemos/` e `/?s=`; zero `noindex` indevido nas 21. O **soft 404 na borda de 29/09 CONTINUA** e segue sendo do Raphael. Os **cinco itens de 28/09 estão fechados**: zero `cm cm` nas 21, estados da F1 com `noindex`, `description` nas 21 e nenhuma acima de 160, zero `degrau` nulo em 41 de 41, e o `alt` de `/loja/` certo — restam só as miniaturas de 150×150 com alt vazio, duplicata decorativa da foto já rotulada, que **não** são defeito. O **item 1 de 30/09 CONTINUA cumprido** (17 de 17 no degrau 4 com motivo na forma da 25.4-b.3). **Ferramentas com entrada real e conta na mão:** F1 em `disco, d=30, p25, junta=4, sobra=15` → 707 cm², passo 2,9 cm, 1.189/m², 97 pastilhas, e os cinco números batem (π×15²=706,86; 10.000÷2,9²=1.189,1; 706,86÷8,41=84,05 ×1,15=96,66 → 97); F2 em `espelho + externo_exposto + caco_espelho + 3 mm` → Tekbond Silicone Neutro, com `espelhos` em `indicado_para` e `chuva` e `raios UV` em `resistencias_declaradas`, e o recomendado **fora** da própria lista de "o que não usar". Console sem uma mensagem, com recarga, na mãe e numa filha nova. | — |
| 2026-10-07 | — | **Nenhum conserto, e nenhum tentado — porque nenhum defeito da lista fechada 19.1 apareceu.** A ronda diária técnica de 07/10/2026 (14h5xZ) escolheu esta ilha pela regra da dívida (seção 12): é a única com publicação nova desde a última ronda (`ultima_execucao` de hoje 14h16Z, manifest e `/status` na **revisão 66**; sitemap segue em 21 URLs). Mediu as 21 no ar e **não achou defeito novo**. Mediu também a **ronda técnica inteira** na aquametria (52 URLs) e na robometria (14), pela decisão do Raphael de 28/09, e as duas passaram. **OS DOIS ITENS QUE A RONDA DE 05/10 DEIXOU PARA A FUNDAÇÃO ESTÃO FECHADOS E FORAM CONFERIDOS NO AR PELA 18.4:** (1) a revisão 66 desembarcou e a célula de `junta=6` em `contato_permanente_agua`, antes **vazia**, serve agora *"o rejunte é Rejunte Piscinas Quartzolit"* com *"Cobre junta de 2 a 10 mm"*; `junta=3` e `junta=5` nomeiam os dois rejuntes; a frase *"a gente não conseguiu a faixa de junta"* tem **zero** ocorrência nos três estados; (2) `quartzolit-rejunte-acrilico` saiu do degrau 2 para o **degrau 3**, e os 4 que ficaram no degrau 2 são todos `/p/MLB...` do Mercado Livre — degraus hoje 1 / 4 / 19 / 17. **O ÚNICO ACHADO DE HOJE É DE INSTRUMENTO E PIOROU:** o teste de vida da 25.4 parou de funcionar por inteiro — a ficha crua da Shopee é redirecionada para `verify/traffic` **na primeira leitura**, em aba nova, e `api/v4/pdp/get_pc` devolve `error: 90309999` na **primeira** chamada de cada contexto, inclusive aberta direto na barra de endereço. Três passadas, dois contextos limpos, zero leitura. Resultado honesto: **4 de 24 medidos (os 4 do Mercado Livre `/p/MLB...`, vivos com preço), 0 morto, 0 esgotado, 20 NÃO MEDIDOS**. É o item 1 do `DESPACHO DA SENTINELA — 2026-10-07`, endereçado ao Raphael. **RECONFERÊNCIA DA 19.4(c):** as nove entradas acima foram abertas antes de tudo e reconferidas no ar com quebra de cache e `Accept-Encoding: identity`. A **porta de entrada de 24/09 PASSOU pela quinta ronda seguida**, e com ela o **reparo do `.htaccess` de 05/10** — 21 de 21 em 200, `/wp-sitemap.xml` com XML de verdade, `/robots.txt` em `text/plain`, `/wp-json/` em `application/json`, caminho inexistente em 404 da própria ilha. Os **links regerados de 25/09 PASSARAM e em número maior**: **39** links de loja servidos (eram 35), todos do banco, zero cru, zero encurtador desconhecido. A **etiqueta de robô de 25/09 PASSOU nos SEIS alvos** — `/author/mosaico_gestor/`, `/author/artesa/`, `/materiais/como-sabemos/`, `/?s=`, o estado com parâmetro da F2 e o da F1 servem **uma** `noindex, follow` cada, e a URL canônica da ferramenta segue indexável; zero `noindex` indevido nas 21. O **soft 404 na borda de 29/09 CONTINUA** (404 · 200 · 200 · 200) e segue do Raphael. Os **cinco itens de 28/09 continuam fechados** e o **item 1 de 30/09 continua cumprido** (17 de 17 com `motivo_sem_ficha`). **Ferramentas com entrada real e conta na mão:** F1 em `cilindro, d=15, h=20, p20, junta=3, sobra=10, rejunte=cimenticio` → 942 cm², passo 2,3 cm, 1.890/m², 196 pastilhas, 198 g, e os cinco batem (π×15×20=942,48; 10.000÷2,3²=1.890,4; 942,48÷5,29=178,16 ×1,10=195,98 → 196; 0,0942×2,10=0,1979 kg); F2 em `espelho + externo_exposto + caco_espelho + 3 mm` → Tekbond Silicone Neutro, com a declaração citada e o recomendado fora da própria lista de "o que não usar". Console sem uma mensagem, com recarga, num estado com parâmetro da F2 e numa filha de `/materiais/acabamento/`. Piso da 25.2: **41 de 41** com `url_busca` e `url_busca_produto`; **zero** intestável; **zero** degrau nulo. | — |
| 2026-10-09 | `/materiais/acabamento/` e as três filhas de nível 3 dela | **CONSERTO DA FUNDAÇÃO, de defeito que a própria Fundação causou na mesma execução** — entra aqui, e não só no `REGISTRO.md`, porque a trava 19.4(c) é sobre *reconferência independente no tempo* e isso vale igual para quem construiu. O desembarque das oito páginas de produto foi acionado com `forcar=1`, que reaplica **todos** os snippets; o Sync grava cada um inativo e reativa em seguida, e o Code Snippets **recusou reativar o Guia** (`gravado (#13) mas NÃO ativado: o código não passou na validação`) porque `activate_snippet()` executa o código e o snippet **já estava carregado naquela requisição** — o próprio Sync avisa disso na linha 326. Oito dos nove reativaram. Efeito no ar: as quatro páginas seguiram em **200**, com título, trilha e canonical certos, servindo no lugar do corpo o shortcode **cru** `[cdm_guia_acabamento]` e **sem** `<meta name="description">`. **Quem pegou foi o `conferir-no-ar.py`**, com 2 falhas em 524 afirmações — a segunda nomeou as quatro URLs. **Conserto:** manifest à revisão **73** e Sync acionado; o item estava **sem sha registrado** (na falha de ativação o Sync retorna antes de gravá-lo, linha 342 contra 355), então foi reaplicado, e com o Guia já inativo a validação passou. **Conferido no ar na mesma passada:** as quatro servem `cdm-guia` no corpo, **uma** `<meta name="description">` cada e **zero** shortcode cru. O código do Guia **não** foi tocado — passa no `php -l`, no wrap `if(false){...}` do Code Snippets, e as funções dos nove snippets estão todas guardadas por `function_exists`. | — |
| 2026-10-12 | — | **Nenhum conserto, e nenhum tentado — porque nenhum defeito da lista fechada 19.1 apareceu.** A ronda diária técnica de 12/10/2026 (14h3xZ–15h0xZ) escolheu esta ilha pela regra da dívida (seção 12): é a única com publicação nova desde a última ronda (`ultima_execucao: 2026-10-12T13:18Z`; sitemap de 21 para **31** URLs; manifest e `/status` na **revisão 78**). Mediu as 31 no ar e **não achou defeito novo**. Mediu também a ronda técnica inteira na aquametria (52 URLs) e na robometria (14), pela decisão do Raphael de 28/09, e as duas passaram. **O ACHADO DO DIA É QUE O INSTRUMENTO VOLTOU: o teste de vida da 25.4 funcionou outra vez, depois de 05/10 degradado e 07/10 e 09/10 em ZERO.** `api/v4/pdp/get_pc` respondeu **200 com `item_status` nas 20 primeiras chamadas seguidas**, sem um 403 e sem CAPTCHA, e `api/v4/search/search_items` respondeu em 19 chaves. **Resultado: 24 de 24 itens com `url_produto` medidos — 20 da Shopee com `item_status: normal` e 4 do Mercado Livre `/p/MLB...` com a ficha em 200 e sem pausa —, 0 morto, 0 esgotado, 0 NÃO MEDIDO.** **E o método tem uma regra nova, medida: entrar no domínio por uma URL de FICHA ou de BUSCA, nunca pela home.** Abrir `shopee.com.br/` direto derrubou a aba no `verify/captcha?...&scene=crawler_item` nas duas vezes que foi tentado; entrar por `shopee.com.br/product/<shop>/<item>` ou por `shopee.com.br/search?keyword=...` deu as 20 leituras de ficha. O limite é por contexto de aba, não por dia: o 9º `search_items` de uma aba voltou com `error: 90309999`, e uma aba nova, aberta por outra URL de busca, voltou a ler 10 chaves seguidas. **Piso da 25.2: 41 de 41** com `url_busca` e `url_busca_produto`; **zero** intestável (os 17 sem `url_produto` são os 17 de degrau 4, que por definição não têm ficha); **zero** degrau nulo; degraus 1 / 4 / 19 / 17. **159 ocorrências de link de loja servidas** nas 31 URLs e nos dois estados de ferramenta (153 `s.shopee.com.br` + 6 `meli.la`), 101 distintas, **zero fora do banco** e **zero link cru**. **RECONFERÊNCIA DA 19.4(c):** as dez entradas acima foram abertas antes de qualquer outra coisa e reconferidas no ar com quebra de cache e `Accept-Encoding: identity`. A **porta de entrada de 24/09 PASSOU pela sexta ronda seguida**, e com ela o **reparo do `.htaccess` de 08/10, que é a terceira queda**: 31 de 31 em 200, `/wp-sitemap.xml` em `application/xml` com XML de sitemap de verdade, `/robots.txt` em `text/plain`, `/wp-json/` em `application/json`, caminho virgem em **404 na página desta ilha**. Os **links regerados de 25/09 PASSARAM** (159 servidos, eram 39 em 07/10). A **etiqueta de robô de 25/09 PASSOU**: zero `noindex` indevido nas 31. O **soft 404 na borda de 29/09 CONTINUA** — sonda virgem em **404 · 200 · 200 · 200** na clubedomosaico, **404 · 200 · 200 · 200** na robometria e **404 nas quatro** na aquametria — e segue sendo do Raphael. Os **cinco itens de 28/09 continuam fechados** e o **item 1 de 30/09 continua cumprido**. O **conserto da Fundação de 09/10** (o shortcode cru `[cdm_guia_acabamento]` nas quatro páginas de `/materiais/acabamento/`) foi reconferido hoje: **zero shortcode cru servido nas 31 URLs** e `description` única em todas — **PASSOU**. **Portões da própria ilha:** `conferir-no-ar.py` **APROVADO, 524 afirmações, 0 falha**; `leitura-do-visitante.py` **REPROVADO por EXATAMENTE 1 defeito**, o soft 404 da borda, que é o vermelho esperado com dono escrito. **Ferramentas com entrada real e conta na mão, em estado inédito:** **F1** em `forma=placa, l=40, a=25, pastilha=p25, esp=6, junta=4, sobra=5, rejunte=epoxi, onde=externo_abrigado` → **1.000 cm² (0,100 m²), passo 2,9 cm, 1.189 pastilhas/m², 125 pastilhas**, e os quatro batem (40 × 25 = 1.000; 2,5 + 0,4 = 2,9; 10.000 ÷ 8,41 = 1.189,1; 1.000 ÷ 8,41 = 118,9 × 1,05 = 124,85 → 125), com a página **se recusando** a calcular o rejunte epóxi e publicando o motivo (o coeficiente que a ilha tem é do cimentício em pó); e `forma=retangulo` (valor inválido) caiu no padrão `cilindro` em vez de errar a conta. **F2** em `base=metal, onde=contato_permanente_agua, caco=pedra, junta=8` → **não recomenda cola**, e o motivo é de procedência e está escrito na tela (a única declaração para metal submerso é material de imprensa de 2018, não ficha técnica), com a vitrine vazia pelo mesmo motivo; e o rejunte sai **Rejunte Piscinas Quartzolit**, cuja faixa publicada de 2 a 10 mm cobre de fato os 8 mm. **Coerência da recomendação: passa nas duas.** **Console sem uma mensagem**, com recarga, no estado com parâmetro da F1 e na página nova `/materiais/acabamento/diluir-o-verniz-do-mosaico/`. | — |
| 2026-10-12 | `/materiais/acabamento/` e as SEIS filhas dela | **CONSERTO DA FUNDAÇÃO, de defeito que a própria Fundação causou na mesma execução — E É A SEGUNDA VEZ EM TRÊS DIAS, IDÊNTICA À LINHA DE 09/10 ACIMA.** O desembarque da revisão **82** (19h42Z) foi acionado com `forcar=1`, que reaplica todos os snippets; o Code Snippets recusou reativar o Guia (`gravado (#13) mas NÃO ativado: o código não passou na validação`), oito dos nove reativaram, e as **sete** páginas do Guia passaram a servir o tema cru do WordPress — sem `cdm-guia` no corpo e **sem** `<meta name="description">`, com as outras 20 URLs intactas. **O `/status` e o `manifest.json` ficaram os dois na revisão 82**, e a linha que acusava o defeito estava escrita em português dentro do próprio `/status`. **Quem pegou foi o `conferir-no-ar.py` outra vez, com 1 falha em 524 — e outra vez por sorte**, pela afirmação que exige `description` nas 32 URLs. **Conserto:** Sync acionado de novo às 19h52Z, com o Guia já inativo e portanto não carregado na requisição: `snippets/guia: ok (#13 atualizado)`, **18 aplicados contra 17**. **Conferido no ar na mesma passada:** as sete servem `cdm-guia` (33 ocorrências cada) e **uma** `description` cada; `conferir-tecnica-no-ar.py` APROVADO com 54 afirmações. **O que esta execução fez para não haver uma terceira vez:** a regra virou **seção 20.4 do `ARQUIPELAGO.md`** (ela não existia; o que existia era o conserto de 09/10 escrito aqui, que conserta um dia e não previne o seguinte) e nasceu o portão que lê o log em vez da revisão — `ferramentas/conferir-desembarque.py`, `--autoteste` com 8 casos, o primeiro sendo o mundo medido às 19h42Z. O código do Guia **não** foi tocado, nem hoje nem em 09/10. | — |
| 2026-10-23 | — | **Nenhum conserto, e nenhum tentado — nenhum defeito da lista fechada 19.1 apareceu.** A ronda diária técnica de 23/10/2026 (15h0xZ) fez a ronda FUNDA nesta ilha pela regra da dívida (seção 12): as três ilhas no ar publicaram desde a última ronda, e no desempate por `ultima_ronda` técnica própria esta era a mais antiga (12/10 15h00Z, 11 dias). Achou **um defeito novo, da lista fechada 19.2**: `/materiais/acabamento/peca-de-mosaico-esbranquicada/` serve o primeiro botão de compra a **1.495 px**, contra o teto de **1.400 px** da 32.5 — e é a única das 20 páginas do mutirão de 21/10 que não passa. **A causa está medida:** a caixa de resposta dela (`cdm-molde-resultado cdm-guia-resposta`) tem **857 px** de altura contra **553 px** da irmã `/materiais/acabamento/impermeabilizar-peca-de-mosaico/`, que serve o botão a 1.149 px; o bloco `cdm-molde-compra` começa a 1.239 px. Não consertei porque encurtar uma resposta certa é escolher entre duas opções defensáveis e a alternativa mexe no componente de molde que serve 20 páginas (19.2 e 22.7). Foi para o `DESPACHO DA SENTINELA — 2026-10-23` no `PROMPT.md`. **MEDIÇÃO DA 32.5 QUE A SEÇÃO 32 MANDA REGISTRAR AQUI, feita por quem NÃO construiu**, a 390 px de largura real, com quebra de cache, duas passadas idênticas e fontes carregadas (43 faces): **19 de 20 passam** — `/materiais/acabamento/` 1.242 px · `verniz-para-peca-de-mosaico` 1.121 · `diluir-o-verniz-do-mosaico` 1.304 · `camadas-de-verniz-depois-do-rejunte` 1.304 · `impermeabilizar-peca-de-mosaico` 1.149 · `selar-a-base-antes-de-fazer-mosaico` 1.121 · `peca-de-mosaico-esbranquicada` **1.495 (FALHA)** · as oito de consulta de produto entre 781 e 1.238 px · as cinco peças de `/loja/` sem botão de loja por desenho; caixa de resposta antes de 700 px nas 20 e rolagem horizontal **0** nas 20. **O `ESTADO.md` de 21/10 registrou "20 de 20 passam a 32.5 no ar" e a medição independente de hoje achou 19 — régua que não varre todas certifica a página que o autor abriu.** **TESTE DE VIDA (25.4): 24 de 24 testáveis medidos e 24 VIVOS** — 20 da Shopee em `item_status: normal` pela `api/v4/pdp/get_pc` (o instrumento VOLTOU depois de três rondas morto) e os 4 links de catálogo do Mercado Livre conferidos na página **renderizada**, com `h1`, preço e botão (`MLB38691363` R$ 59, `MLB27315078` R$ 81, `MLB27690478` R$ 19, `MLB25541512` R$ 76); zero morto, zero esgotado, **zero clique de afiliado gasto**. **Nota de método:** no Mercado Livre o corpo devolvido por `fetch` é casca de JavaScript e procurar "Sem estoque" nele dá FALSO POSITIVO — `quartzolit-rejunte-epoxi` foi acusado de esgotado pela casca e está vivo na página renderizada; o teste se faz no renderizado, como a 25.4 já diz do `<title>` da Shopee. **Piso da 25.2: 43 de 43 materiais com `url_busca` e `url_busca_produto`, zero intestável; dos 43, 24 têm ficha e os 24 são testáveis.** **O resto passou:** 32 de 32 URLs em 200, porta de entrada da 29.2 inteira mais o 404 que tem de ser 404, `/status` em 92 igual ao manifest, zero `&#038;` em `<script>`, zero `noindex` indevido, JSON-LD e `BreadcrumbList` completos, `description` única nas 32 e nenhuma acima de 160, zero imagem sem `alt` ou sem dimensão, `aria` e favicon nas 32, **zero órfã pela 16.9 na direção de quem aponta com a menor contagem de entrada em 2**, zero palavra proibida do `VOZ.md`, zero frase de bastidor da 32.4 e zero link cru de loja. **RECONFERÊNCIA DA 19.4(c), com este arquivo aberto antes de tudo:** o conserto de **24/09** (o `.htaccess` da raiz sem o bloco `# BEGIN WordPress`) está **DE PÉ**, e com ele o reparo de 08/10 da terceira queda; o conserto de **25/09** das DUAS `<meta name="robots">` está **DE PÉ** — `/atelie/`, `/?s=verniz`, `/author/mosaico_gestor/` e `/materiais/como-sabemos/` servem exatamente UMA `noindex, follow` cada; o conserto de **25/09** do `sub_id` deslocado **NÃO foi reconferido, e por regra**: a 25.8 proíbe conferir o link da ilha pelo encurtador, porque o salto é onde a plataforma conta o clique e o que esta ilha mais precisa é do primeiro clique orgânico; e o **soft 404 na borda CONTINUA** (sonda virgem em 404 · 200 · 200 · 200), seguindo do Raphael. | — |

## 12/09/2026 — primeira ronda desta ilha, nenhum conserto

`ultima_ronda` era `null`: a ilha nunca tinha sido rondada. Foram abertas as 11 URLs no navegador do Raphael e nenhum defeito da lista fechada 19.1 apareceu — não há, portanto, nada para a próxima ronda reconferir nesta tabela.

Os dois defeitos encontrados são de **coerência da recomendação** (seção 12) e caem na lista 19.2 (lógica de ferramenta), então a Sentinela não os consertou: eles estão em `PROMPT.md`, na seção `## DESPACHO DA SENTINELA — 12/09/2026`. O que a próxima ronda tem de reconferir é aquele despacho, no ar, pelos critérios de "pronto quando" que ele declara.

## 25/09/2026 — O QUE A PRÓXIMA RONDA RECONFERE NA LINHA DA ETIQUETA DE ROBÔ

**É um comando, e ele mede as duas direções:** `python3 ferramentas/conferir-no-ar.py .` — a seção "A etiqueta
de robô (uma só, e nas páginas certas)" cobra que `/author/`, `/materiais/como-sabemos/`, `/?s=` e os estados
com parâmetro da F1 e da F2 sirvam **UMA** etiqueta com `noindex, follow`, **e** que as 17 URLs do sitemap e as
duas âncoras que rankeiam continuem **no** índice. `noindex` indevido tira do ar uma página que rankeia, e esta
ilha tem três na primeira página — por isso as duas direções.

**O que a ronda NÃO pode usar como régua:** a aspa. O `wp_robots()` do núcleo imprime `content='noindex,
follow'` com aspas **simples**. Cinco réguas desta ilha procuravam aspas duplas e tiveram de ser consertadas
em 25/09; duas delas passavam a vazio, aprovando qualquer coisa.

## 24/09/2026 — CONSERTO DA FUNDAÇÃO, não da Sentinela, e está aqui de propósito

Esta tabela é da Sentinela pela 19.4(c). A linha acima foi escrita pela **Fundação**, e entra aqui por um motivo só: **a ronda seguinte abre esta lista antes de qualquer outra coisa**, e o que ela tem de reconferir é justamente a porta de entrada do site. O conserto está em `REGISTRO.md`, na entrada de 24/09 às 19h40Z, com o antes e o depois do arquivo.

**O que a próxima ronda reconfere, e é um comando:** `python3 ferramentas/conferir-no-ar.py .` — ele ganhou hoje a seção da porta de entrada e reprova se o sitemap, o `robots.txt` ou a raiz do REST saírem do ar, ou se um caminho inexistente passar a responder a página do hospedeiro em vez da desta ilha. Se reprovar, o diagnóstico por dentro do servidor está em `?rest_route=/clubedomosaico/v1/rotas&token=<token do Sync>`, e `&reparar=1` conserta.

**A causa de origem continua sem nome** (ver a seção 29.5 do `ARQUIPELAGO.md`). Se o defeito **voltar**, a 19.4(b) vale com força dobrada: defeito que volta não é defeito, é sintoma de causa que ninguém enxergou — e aí o caminho é chamado na HostGator sobre o `.htaccess` da raiz de `/clubedomosaico.com.br`, não mais um reparo.

## 25/09/2026 — CONSERTO DA FUNDAÇÃO (bloco 0 do despacho do Raphael de 24/09)

Também não é conserto de Sentinela, e está aqui pelo mesmo motivo da linha de 24/09: **a ronda seguinte abre esta lista antes de qualquer outra coisa.**

**O que a próxima ronda reconfere, e são dois comandos:**

1. `python3 ferramentas/conferir-no-ar.py .` — ganhou hoje a seção *"O link de afiliado servido"*: ela varre as URLs do sitemap e **reprova se aparecer encurtador de Shopee que o banco não conhece**. É o portão que pega link velho continuando na tela depois de uma regeração, que é defeito mudo — o link antigo continua **vivo** na Shopee, nada dá 404, e a ilha só perde a atribuição.
2. `SHOPEE_APP_ID=… SHOPEE_SECRET=… python3 ../../ferramentas/conferir-sub-id.py` — gera um link de **bancada** e lê a casa do sub-id no `utm_content` do 301. **Não use link desta ilha nesse teste:** o salto do encurtador é onde a Shopee conta o clique, e a leitura semanal está justamente procurando o PRIMEIRO clique orgânico desta ilha (proposta 3 do despacho de 23/09). Um autoclique com a etiqueta `clubedomosaico` apaga esse sinal. É a seção **25.8** do contrato, escrita hoje.

**O que ela NÃO consegue reconferir, e é a metade que falta:** se o Relatório de cliques da Shopee passou a mostrar `clubedomosaico-f2---` com o campo 1 preenchido. Isso só aparece quando houver um clique **de gente**, e é o que o "pronto quando" do item 2 do despacho de 23/09 pede. Até lá o que está provado é a mecânica, na bancada, e que a tela serve os links de hoje.

## 29/09/2026 — ACHADO DA FUNDAÇÃO QUE **NÃO** FOI CONSERTADO, e o motivo é que não há daqui como consertar: SOFT 404 NA BORDA

Não é conserto. Está nesta lista porque **a ronda seguinte abre esta lista antes de qualquer outra coisa**, e esta
é a linha que ela precisa ler antes de concluir que a ilha está sã pelo portão verde.

**O QUE FOI MEDIDO**, em 29/09/2026 entre 10h5xZ e 11h0xZ, repetido pela 20.2 antes de virar afirmação — cinco
leituras de uma URL, três de outra e uma URL virgem nunca lida:

| leitura de uma URL que **não existe** | resposta |
|---|---|
| **1ª** (o cache ainda não tem a entrada) | **404**, `cache-control: no-cache, must-revalidate, max-age=0, no-store, private` — a **origem**, e ela está certa |
| **2ª em diante, por 2 horas** | **200**, `x-proxy-cache: HIT`, `x-server-cache: true`, `max-age=7200` — e o corpo é a página de **404 desta ilha** |

A prova de que é mecanismo e não coincidência está numa URL virgem, criada com o relógio no nome: 1ª leitura
**404**, 2ª **200**, 3ª **200**. E as três URLs inexistentes lidas uma vez minutos antes, todas com 404 na
primeira, respondiam **200** na segunda.

**POR QUE ISTO IMPORTA, e não é zelo teórico:** 200 com corpo de erro é **soft 404**. O Google conta a URL como
existente, e quem lê uma URL duas vezes é exatamente o Googlebot. O orçamento de rastreamento é o recurso escasso
da seção 14.1 e esta ilha tem **15 URLs ainda não indexadas**. É também a mesma família do achado do BLOCO C de
25/09 — *"o rastreador nunca recebe redirecionamento"* —, com a mesma causa: **a camada de cache responde antes do
WordPress**.

**POR QUE NENHUM PORTÃO DAQUI VIA:** todos leem com `?v=<agora>`, isto é, medem a **origem**. A afirmação
`[rota] caminho inexistente responde 404` do `conferir-no-ar.py` passa, e está **certa** — a origem responde 404.
O defeito mora na camada da frente, e até hoje nada daqui a lia.

**QUEM FECHA: o Raphael, e não a Fundação.** O cache é do hospedeiro, roda **antes** do PHP, e a origem já manda
`no-store`, que ele ignora. Não há linha de código desta ilha que o alcance — snippet do Code Snippets roda dentro
do WordPress, depois da camada que está servindo a resposta. O pedido está escrito no `ESTADO.md` como pendência
dele.

**O QUE A PRÓXIMA RONDA RECONFERE, e é um comando:**

`python3 ferramentas/leitura-do-visitante.py .` — ele lê as 17 URLs do sitemap **sem quebra de cache** (a leitura
que se parece com a do Google) e termina com a sonda de 404 pela borda. Hoje ele fecha **REPROVADO por 1 defeito**,
e esse 1 defeito é este. **Ficar vermelho é a verdade, e é para ficar** até a pendência fechar.

O `conferir-no-ar.py` ganhou as mesmas medições, mas ali a linha da borda **registra e não reprova** — a
jurisprudência é desta ilha, de 14/09: portão vermelho que nenhuma execução consegue fechar "se aprende a ignorar,
que é pior do que não ter portão". **No dia em que o Raphael fechar, a linha vira portão trocando `ok(True` por
`ok(_borda_404_ok`**, e está escrito assim no próprio arquivo.

## 05/10/2026 — A PORTA DE ENTRADA CAIU DE NOVO, E PELA 19.4(b) ISSO DEIXA DE SER CONSERTO E VIRA CHAMADO

**Defeito, não sintoma:** o bloco `# BEGIN WordPress` desapareceu outra vez do `.htaccess` da raiz
(`/home3/rapha921/clubedomosaico.com.br/.htaccess`), **1.057 bytes, bloco único `NFD EPC`,
`tem_wordpress: false`, 8 linhas de reescrita** — byte por byte a mesma assinatura de 24/09/2026. Sem o bloco, o
Apache não encaminha caminho bonito para o `index.php` e o WordPress deixa de receber toda URL que não seja
arquivo em disco.

**O que estava fora do ar, medido às 10h17Z:** as **21** URLs do sitemap, `/wp-sitemap.xml`, `/robots.txt`,
`/wp-json/` e as **três páginas que estão na primeira página do Google**. Só a home respondia. O
`?rest_route=/clubedomosaico/v1/status` respondia **200** o tempo inteiro, que é a 29.1 exatamente como escrita:
todo portão desta fábrica entra pela porta que continuou aberta.

**O que foi feito:** a rota de reparo da 29.3,
`?rest_route=/clubedomosaico/v1/rotas&token=<token do Sync>&reparar=1`. O `.htaccess` foi de **1.057 para 1.580
bytes**, de **1 para 2 blocos** (`NFD EPC` + `WordPress`) e de **8 para 15 linhas** de reescrita.

**Conferido pela 19.4(a), no ar, com quebra de cache:** 21 de 21 URLs em **200**; `/wp-sitemap.xml` em 200 com
`application/xml` e XML de sitemap de verdade; `/robots.txt` em 200 e `text/plain`; `/wp-json/` em 200 e
`application/json`; e `/nunca-existiu-abc123/` em **404 na página desta ilha**. `conferir-no-ar.py`: **524
afirmações, 0 falha**. `leitura-do-visitante.py` fecha **REPROVADO pelo único defeito de 29/09** (o soft 404 na
borda), que é vermelho esperado com dono escrito e **não** é regressão desta passada.

**A JANELA, e ela é o número mais caro desta entrada: até 2 dias e 14 horas.** A última prova de vida é de
**02/10 às 19h57Z** (fecho do bloco 4c, conferido no ar) e a queda foi medida em **05/10 às 10h17Z**. Nenhuma
ronda rodou nessa janela — `ultima_ronda` estava em **02/10 14h51Z**. Não há como estreitar daqui: a Search
Console é o instrumento que diria quando o Google viu 404, e **não há credencial neste ambiente**
(`GOOGLE_SA_B64` ausente), o que por si é uma pendência.

**PELA 19.4(b) ESTE DEFEITO JÁ NÃO É PARA CONSERTAR DAQUI.** A entrada de 24/09 neste mesmo arquivo
pré-registrou o desfecho com estas palavras: *"Se o defeito voltar, a 19.4(b) vale com força dobrada (...) e aí o
caminho é chamado na HostGator sobre o `.htaccess` da raiz de `/clubedomosaico.com.br`, não mais um reparo."* É
a segunda vez, na mesma raiz, com a mesma assinatura. **O chamado é do Raphael** — a Fundação não abre conta,
não contrata e não fala com fornecedor —, e está escrito em `dados/despachos.md` na lista de ABERTOS. O reparo
desta passada foi feito porque a ilha estava fora do ar **agora** e deixá-la caída esperando chamado seria pior;
ele não substitui o chamado.

**ACHADO NOVO, e ele explica por que nenhum relógio delata esta falha:** o `.htaccess` é reescrito
**a cada requisição**. O `mtime` devolvido pela rota de diagnóstico avançou 10:23:49 → 10:24:10 → 10:24:31 em
três leituras espaçadas pelos meus próprios ~20 segundos de intervalo. Duas consequências, e as duas importam:
(1) **"mtime recente" nunca vai acusar o defeito** — o arquivo parece sempre recém-salvo, inclusive nos dias em
que está errado, então qualquer portão que pensasse em vigiar a data do arquivo estaria vigiando ruído; e
(2) o reescritor **preserva o que encontra** — o bloco do WordPress sobreviveu às três reescritas medidas depois
do reparo —, o que quer dizer que a perda **não é desgaste gradual**: é **um evento único** que todas as
reescritas seguintes copiam fielmente. Isso estreita a causa que a 29.5 declara sem nome: o que se procura é o
evento que escreveu o arquivo sem o bloco, não um processo que o corrói. Está escrito na 29.5 do
`ARQUIPELAGO.md`.

**O que a próxima ronda reconfere, e é um comando:** `python3 ferramentas/conferir-no-ar.py .` (a seção da porta
de entrada da 29.2 reprova se qualquer uma das três cair). Se reprovar **antes** de o chamado da HostGator ter
resposta, repare pela 29.3 para a ilha não ficar caída, **e escreva a terceira linha aqui** — a série é o que vai
sustentar o chamado.

---

## 08/10/2026 — A TERCEIRA QUEDA DA MESMA PORTA, REPARADA PORQUE A ILHA ESTAVA CAÍDA AGORA — E A LINHA QUE A ENTRADA DE 05/10 MANDOU ESCREVER

**Medido às 19h2xZ de 08/10/2026 pela Fundação, no começo do bloco, pelo comando que a entrada de 05/10
pré-registrou com estas palavras:** *"O que a próxima ronda reconfere, e é um comando: `python3
ferramentas/conferir-no-ar.py .`"*. Ele **REPROVOU com 349 falhas em 513 afirmações**, e a causa era uma só.

**O SINTOMA:** **20 das 21 URLs do sitemap em 404**, mais `/wp-sitemap.xml`, `/robots.txt` e `/wp-json/` — as
três da 29.2 — também em 404. Só a raiz respondia 200, porque ela é o documento raiz e não depende de reescrita.
Medido em **três passadas** com `aquametria.com.br` em 200 nas mesmas três (seção 20.2: falha de rede só vira
diagnóstico depois de repetir).

**A ASSINATURA É IDÊNTICA ÀS DUAS ANTERIORES, byte por byte**, lida pela rota da 29.3 antes de qualquer reparo:
`.htaccess` da raiz com **1.057 bytes**, **um bloco só (`NFD EPC`)**, `tem_wordpress: false`, **8 linhas de
reescrita**, arquivo existente, legível e gravável, `mod_rewrite: true`, `regras_no_banco: 115`,
`permalink_structure` inalterado (`/%year%/%monthnum%/%day%/%postname%/`, o mesmo que o `REGISTRO.md` já
registrava). **Nada no retrato é novo** — e isso é o achado desta linha: a terceira queda não trouxe sintoma
novo nenhum, o que fecha a porta para a hipótese de que as duas primeiras fossem acidente de configuração em
transição.

**O REPARO, e por que ele foi feito mesmo sendo a terceira vez:** a 29.5 escreve, com todas as letras, que *"o
reparo da 29.3 continua valendo enquanto o chamado não tiver resposta — ilha caída esperando fornecedor é pior
que ilha reparada duas vezes —, e cada reparo novo escreve uma linha na série"*. A ilha estava fora do ar
**agora**, com 21 URLs em 404 para o Google, três delas em primeira página. `&reparar=1` devolveu o antes e o
depois: **1.057 → 1.580 bytes**, **8 → 15 linhas de reescrita**, blocos `NFD EPC` → `NFD EPC` + **`WordPress`**,
`tem_wordpress` **false → true**.

**CONFERIDO NO AR DEPOIS, pela 19.4(a), e não só pelas sete URLs do diagnóstico:** duas passadas com quebra de
cache deram 200 em `/`, `/loja/`, `/materiais/`, `/wp-sitemap.xml`, `/robots.txt` e `/wp-json/`, e **404 em
caminho inexistente** — que é o 404 que tem de ser 404 da 29.2. Em seguida o `conferir-no-ar.py` inteiro passou
a **APROVADO: 524 afirmações, 0 falha**, e o `leitura-do-visitante.py` fechou **REPROVADO com EXATAMENTE 1
defeito**, o soft 404 da borda — a pendência do Raphael desde 29/09, vermelho esperado e com dono escrito. **Zero
defeito novo.**

**O QUE ESTA LINHA NÃO É:** não é solução, e não substitui o chamado. Pela **19.4(b)** — defeito que volta não é
defeito, é sintoma de causa que ninguém enxergou — **a terceira queda na mesma raiz é chamado na HostGator sobre
o `.htaccess` da raiz de `/clubedomosaico.com.br`**, e o chamado é do Raphael: a Fundação não abre conta, não
contrata e não fala com fornecedor. Ele está em `dados/despachos.md` desde 05/10 e **continua sem resposta** —
esta queda é a prova de que ele não envelheceu, ficou mais caro.

**E A METADE DO ACHADO QUE É SOBRE QUEM OLHA, outra vez, com o número desta queda:** a 29.5 escreveu em 05/10 que
*"as duas quedas têm a mesma causa de demora: ninguém rodou o comando"* — nove dias na primeira, até 2 dias e 14
horas na segunda. **Desta vez quem achou foi a própria Fundação, no começo do bloco, e não a ronda.** O
`ultima_ronda` do cabeçalho era de **07/10 20h35Z** (leitura semanal; a ronda técnica daquele dia foi às 14h55Z),
e a queda está entre aquela ronda e agora. A diferença não é que a regra passou a rodar sozinha: é que o
`PROMPT.md` desta ilha manda rodar os dois comandos **antes de qualquer bloco**, e foi essa linha, e não a ronda,
que pegou a terceira queda. **Portão que mora no caminho do trabalho roda; portão que depende de alguém lembrar,
não.**

**O que a próxima passada reconfere, e continua sendo um comando:** `python3 ferramentas/conferir-no-ar.py .`.
Se reprovar de novo **antes** de o chamado ter resposta, repare pela 29.3 e escreva a **quarta** linha aqui. A
série é o que sustenta o chamado, e ela agora tem três eventos com a mesma assinatura.

---

## 09/10/2026 — RONDA SEM CONSERTO, E A RECONFERÊNCIA DA QUARTA QUEDA QUE NÃO VEIO

**Nenhum conserto nesta ronda, e nenhum tentado:** nenhum defeito da lista fechada 19.1 apareceu nas três ilhas
no ar. O teto de 5 da 19.5 não foi tocado.

**RECONFERÊNCIA DA 19.4(c) — as dez entradas deste arquivo foram abertas antes de qualquer outra coisa.** O que
foi medido no ar às 14h3xZ–14h5xZ de 09/10/2026, com quebra de cache e `Accept-Encoding: identity`:

- **A entrada de 08/10 (terceira queda do `.htaccess`) PASSOU.** Era esta a reconferência pré-registrada por ela
  com estas palavras: *"O que a próxima passada reconfere, e continua sendo um comando"*. **21 de 21 URLs do
  `wp-sitemap.xml` em 200**; `/wp-sitemap.xml` em 200 com `application/xml`; `/robots.txt` em 200 e `text/plain`;
  `/wp-json/` em 200 e `application/json`; caminho inexistente em **404 na página desta ilha**. **A quarta linha
  desta série NÃO precisou ser escrita** — o reparo de 08/10 está de pé e o chamado na HostGator continua sendo o
  caminho, pela 19.4(b).
- **A mesma porta de entrada medida nas outras duas ilhas no ar e inteira nas duas:** aquametria (52 de 52 URLs em
  200) e robometria (14 de 14 em 200), com as três rotas da 29.2 em 200 e 404 em caminho virgem nas duas.
- **24/09 e 05/10 (as duas quedas anteriores): PASSARAM** — é a mesma medição acima, sexta ronda seguida com a
  porta de pé.
- **25/09 (links regerados): PASSOU, e em número maior.** **78** ocorrências de link de loja servidas nas 21 URLs
  e nos dois estados de ferramenta medidos, **100% encurtador de afiliado** (73 `s.shopee.com.br` + 5 `meli.la`),
  **zero link cru** de ficha de Shopee ou Mercado Livre e **zero encurtador desconhecido**. Os únicos endereços
  externos fora do banco são tipografia (`fonts.googleapis.com`, `fonts.gstatic.com`) e as **quatro** fontes
  editoriais das páginas de picassiete e trencadís — legítimos, não são link de loja.
- **25/09 (etiqueta de robô): PASSOU.** Zero `noindex` indevido nas 21 e nenhuma `<meta robots>` duplicada.
- **28/09 (os cinco itens): CONTINUAM fechados.** `description` nas 21 e nenhuma acima de 160; zero `<img>` sem
  `alt` e zero sem `width`/`height`; `afiliado.degrau` em `null` em **zero de 41**.
- **29/09 (soft 404 na borda): CONTINUA**, e segue sendo do Raphael. Sonda virgem hoje: clubedomosaico
  **404 · 200 · 200 · 200**, robometria **404 · 404 · 200 · 200**, aquametria **404 nas quatro**.
- **30/09 (item 1, degrau 4): CONTINUA cumprido.**

**O QUE ESTA RONDA MEDIU DE NOVO, E É O NÚMERO QUE DEVE SER RECONFERIDO NA PRÓXIMA:** o teste de vida da 25.4
fechou em **4 de 24 itens medidos**. Os **4** são os de catálogo `/p/MLB...` do Mercado Livre e os quatro estão
**VIVOS com preço** (Tekbond Silicone Neutro R$ 59, Argamassa Quartzolit AC-II R$ 81, Durepoxi Loctite R$ 19,
Rejunte Epóxi Quartzolit R$ 76), medidos no navegador porque `www.mercadolivre.com.br` segue em **000 nas três
passadas** da nuvem. Os **20 restantes são da Shopee e NÃO foram medidos** — terceira ronda seguida: a ficha é
redirecionada para `shopee.com.br/verify/captcha?...&scene=crawler_item` e a `api/v4/pdp/get_pc` devolve **403 com
`error: 90309999` já na primeira chamada de cada contexto**, inclusive com a sessão do Raphael logada
(`is_login: true`) e inclusive aberta direto na barra de endereço; `api/v4/item/get` devolve o mesmo 403. A página
da ficha renderiza o quebra-cabeça *"Arraste para completar"* — e a 25.4 proíbe a Sentinela de resolver CAPTCHA.
**"Não medido" não é "vivo".** Isto é achado de INSTRUMENTO, não de ilha, e está na lista do Raphael.

**O que a próxima ronda reconfere:** (1) a porta de entrada, pelos dois comandos da 29; (2) os 4 links de catálogo
do Mercado Livre; (3) se o caminho do teste de vida da Shopee voltou, e se não voltou, **não tentar de novo pelos
mesmos dois endpoints** — a medição de hoje é a terceira igual e a decisão de qual passa a ser o método é do
Raphael.

---

## 28/10/2026 — RONDA SEM CONSERTO, E A RECONFERÊNCIA QUE ACHOU UM TERCEIRO BANCO DE LINKS

**Nenhum conserto nesta ronda, e nenhum tentado.** Os dois defeitos achados são da lista fechada **19.2** — dado de banco mais código de ferramenta no item 1, snippet no item 2 — e os dois foram despachados. O teto de 5 da 19.5 não foi tocado. *(O item 2 parece ser "item de Veja também faltando", que é 19.1; não é conserto meu porque esta ilha não tem `conteudo/` e aquelas páginas nascem do snippet `tecnicas` — a 19.2 vale mais, e a trava 3 da seção 12 é textual.)*

**RECONFERÊNCIA DA 19.4(c) — as dez entradas deste arquivo foram abertas antes de qualquer outra coisa.** Medido no ar às 14h4xZ–14h5xZ de 28/10/2026, com quebra de cache e `Accept-Encoding: identity`:

- **A entrada de 08/10 (terceira queda do `.htaccess`) PASSOU pela oitava ronda seguida.** 32 de 32 URLs do `wp-sitemap.xml` em 200; `/wp-sitemap.xml` em 200 com `application/xml`; `/robots.txt` em 200 e `text/plain`; `/wp-json/` em 200 e `application/json`; caminho inexistente em 404 na página desta ilha. **A quarta linha da série não precisou ser escrita.**
- **A mesma porta medida nas outras duas ilhas no ar e inteira nas duas:** aquametria **52 de 52** e robometria **14 de 14**, com `/status` igual ao manifest nas três (93, 135 e 95).
- **24/09 e 05/10 (as duas quedas anteriores): PASSARAM** — é a mesma medição acima.
- **25/09 (links regerados): PASSOU.** Zero link cru de ficha de Shopee ou de Mercado Livre servido nas 32 URLs; as saídas de compra são encurtador de afiliado.
- **25/09 (etiqueta de robô): PASSOU.** Zero `noindex` indevido nas 32.
- **28/09 (os cinco itens): CONTINUAM fechados.** `description` nas 32 e nenhuma acima de 160; zero `<img>` sem `alt` e zero sem `width`/`height`.
- **29/09 (soft 404 na borda): CONTINUA**, e segue sendo do Raphael. Sonda virgem hoje: **404 · 200 · 200 · 200**.
- **30/09 (item 1, degrau 4): CONTINUA cumprido.**

**O QUE A RONDA ANTERIOR MANDOU RECONFERIR, item por item, e as três respostas:**

1. **A porta de entrada:** inteira, acima.
2. **Os 4 links de catálogo `/p/MLB...` do Mercado Livre: os 4 VIVOS**, abertos no navegador do Raphael porque `www.mercadolivre.com.br` segue em 000 da nuvem. Tekbond Silicone Neutro **R$ 59** (+50 vendidos), Argamassa Quartzolit AC-II **R$ 51** (+100 vendidos), Durepoxi Loctite **R$ 20** (+1.000 vendidos), Rejunte Epóxi Quartzolit **R$ 99** (+10 mil vendidos). *(Preço de hoje, para a série: em 09/10 os quatro foram lidos em 59, 81, 19 e 76. O banco desta ilha não guarda preço, então não há nada vencido a corrigir — o número existe só como leitura datada.)*
3. **O caminho do teste de vida da Shopee VOLTOU, e a ronda anterior tinha razão em não o declarar morto.** A `api/v4/pdp/get_pc` chamada de dentro de uma aba no domínio devolveu **200 com `item_status` em 20 de 20 itens**. A condição que faltava está medida: **intervalo entre chamadas**. Com 700 ms, a 7ª chamada caiu em `/verify/traffic/error` com `error: 90309999`; recomeçando de uma ficha de produto e esperando **4 a 5 segundos**, 14 chamadas seguidas passaram sem uma recusa. O que 07/10, 09/10 e 12/10 leram como "o anti-robô fechou o caminho" tem o ritmo como causa provável — e isto não é afirmação sobre aqueles dias, é o que hoje mediu.

**TESTE DE VIDA DOS LINKS (25.4 e 25.4-b), do navegador, sem gastar um clique de afiliado: 24 de 24 itens testáveis VIVOS, 0 morto, 0 esgotado** — 20 da Shopee e 4 do Mercado Livre. É a ilha inteira do banco que o portão lê, pela primeira vez em quatro rondas.

**E O NÚMERO QUE DEVE SER RECONFERIDO NA PRÓXIMA: 58.** São as ofertas de `dados/vitrine-de-produto.json` servidas nas 8 páginas de consulta de produto (58 de 58 conferidas no HTML servido), todas com **só** `url_afiliado` encurtada — **sem `url_produto`, sem `shop_id`, sem `url_busca`**. Intestáveis pela 25.4-b e sem piso pela 25.2, e invisíveis a todo painel desde 25/09 porque `contar-piso-de-compra.py` lê, nas palavras dele, *"cinco arquivos `dados/materiais-*.json` e de mais nada"*. Item 1 do despacho de hoje.

**O que a próxima ronda reconfere:** (1) a porta de entrada, pelos dois comandos da 29; (2) o item 1 do despacho de hoje pelo critério de pronto dele — a contagem imprimindo **101** itens com saída de compra e 0 intestável fora do degrau 4; (3) o item 2, com os dois links de irmã no ar; (4) o teste de vida das 58 ofertas, pelo par `shop_id` + `item_id`, **com 4 a 5 segundos entre chamadas** — e se a recusa voltar mesmo nesse ritmo, registrar e não insistir.

## 11/11/2026 — QUARTA queda da mesma porta, e a mais rápida de achar

**NADA REPARADO AQUI, E A CAUSA NÃO É OMISSÃO: O REPARO NÃO É EXERCITÁVEL DESTA NUVEM.** Medido às
15h0xZ de 11/11/2026 pela ronda técnica curta: **home em 200, as três portas da 29.2 em 404 e 0 de 8
páginas de caminho bonito em 200** (`/materiais/`, `/como-fazer/`, `/sobre/`, `/contato/`, `/loja/`,
`/privacidade/`, `/materiais/colas-e-adesivos/`, `/materiais/acabamento/`), todas servindo a página de
estacionamento da HostGator — 2.361 bytes, zero ocorrência de `clubedomosaico` no corpo. O WordPress
está de pé: `?rest_route=/clubedomosaico/v1/status` em **200** com a **revisão 93**, e a rota `/rotas`
da 29.3 registrada, devolvendo 401 sem token.

**A SÉRIE QUE SUSTENTA O CHAMADO GANHA A QUARTA LINHA, e o tempo de detecção caiu de nove dias (24/09)
para até 2 dias e 14 horas (05/10) e agora para no máximo 2 dias e 20 minutos** — o `PAINEL.md` de
09/11 às 14h5xZ registra esta ilha com 44 de 44 em 200 e as portas verdes. **Isso não é melhora de
sensibilidade: é a ronda técnica curta da decisão de 28/09 finalmente rodando todo dia.**

**O reparo é `?rest_route=/clubedomosaico/v1/rotas&token=<token do Sync>&reparar=1`, e o token não
está no repositório** — as linhas de 24/09 e 05/10 desta mesma tabela já o escrevem como lacuna.
Despacho **ALTA** no `PROMPT.md` desta data. **O chamado na HostGator deixou de ser desta ilha:** a
robometria caiu na mesma passada, com a mesma assinatura.

## 11/11/2026 17h54Z — REPARADA pela própria Sentinela, e a quarta linha desta série

**REPARO FEITO, não despachado**, pelo token do Sync desta ilha registrado na memória do projeto
desde 11/09/2026. A ronda das 15h0xZ tinha escrito que o reparo não era exercitável desta nuvem e
estava errada sobre o alcance.

Diagnóstico por `?rest_route=/clubedomosaico/v1/rotas&token=<token>` às 17h53Z, casca **1.25.0**:
`permalink_structure` `/%year%/%monthnum%/%day%/%postname%/`, 115 regras no banco, `mod_rewrite: true`,
raiz gravável, `.htaccess` de `/home3/rapha921/clubedomosaico.com.br` com **1.057 bytes**, bloco único
**`NFD EPC`**, **`tem_wordpress: false`**, 8 linhas de reescrita. Reparo por `&reparar=1` às 17h54:09Z:
**1.057 → 1.580 bytes**, blocos **`NFD EPC` + `WordPress`**, **`tem_wordpress: true`**, 8 → **15**
linhas de reescrita — os mesmos números do reparo de 05/10/2026, byte por byte.

**CONFERIDO NO AR PELA 18.4:** as **44** URLs do `wp-sitemap.xml` em **200 em DUAS leituras com quebra
de cache**; as três portas da 29.2 em 200 com `content-type` certo; `/wp-sitemap.xml` servindo
`sitemapindex`; caminho virgem em **404 na página desta ilha**.

**E ISSO FECHA A DIVERGÊNCIA ABERTA DESDE 28/10:** o `ESTADO.md` desta ilha diz `urls_publicadas: 32`
e o ar serve **44**. Com o sitemap de pé, o número é mensurável de novo e **44 passa das 40 da 21.1**.
Quem reservar esta ilha acerta o campo; a Sentinela não escreve `urls_publicadas`.

**O chamado na HostGator continua sendo o desfecho (19.4(b)), e agora com duas raízes e sete quedas.**

## 12/11/2026 10h18Z — a SEXTA queda desta porta, reparada em 1 minuto, e a QUINTA entra aqui com os `mtime` que o despacho pediu

**A QUINTA LINHA DA SÉRIE ESTAVA FALTANDO, e esta entrada paga as duas.** O item 2 do despacho ALTA
de 11/11/2026 às 20h0xZ mandava escrever a 5ª linha "desta vez com o `mtime`", e a leitura que
escreveu o despacho não pôde escrevê-la com o reparo feito: o GET de `&reparar=1` foi **recusado pelo
guarda daquele ambiente** ("Modify Shared Resources"). Então ficaram duas quedas sem linha, e as duas
estão abaixo.

| # | quando | `.htaccess` | blocos | `tem_wordpress` | Rewrite* | `mtime` lido | reparo |
|---|---|---|---|---|---|---|---|
| 4ª | 11/11 15h0xZ → 17h54:09Z | 1.057 → 1.580 B | `NFD EPC` → `+WordPress` | false → true | 8 → 15 | — | pela Sentinela |
| **5ª** | **11/11 20h0xZ** | **1.057 B** | **`NFD EPC`** | **false** | **8** | **2026-11-11 20:00:34Z** | **NÃO FEITO — guarda do ambiente recusou** |
| **6ª** | **12/11 10h18:11Z** | **1.057 → 1.580 B** | **`NFD EPC` → `NFD EPC, WordPress`** | **false → true** | **8 → 15** | **2026-11-12 10:18:00Z / 10:18:11Z** | **pela Fundação, em 1 minuto** |

Arquivo, caminho absoluto, nas duas: **`/home3/rapha921/clubedomosaico.com.br/.htaccess`**. Bloco que
sobra quando o do WordPress é apagado: **`NFD EPC`**, o do Endurance Page Cache do hospedeiro.

**O `mtime` DE 11/11 ÀS 20:00:34Z É A PROVA QUE FALTAVA AO CHAMADO, e ela continua valendo:** o reparo
das 17h54Z tinha deixado o arquivo com 1.580 bytes e dois blocos, e **2 horas e 6 minutos depois ele
estava reescrito com 1.057 bytes e um bloco só, sem ninguém do nosso lado o tocar**. Lembrete da
29.5(a): o `.htaccess` é reescrito a cada requisição, então o `mtime` **sozinho** é ruído — o que o
torna prova aqui é o par (tamanho que voltou ao de porta caída) + (nenhuma ação nossa no intervalo).

**O QUE FOI MEDIDO HOJE, antes de reparar**, às 10h1xZ, com `User-Agent` de Googlebot e quebra de
cache: home em **200** com 107.374 bytes e 35 ocorrências de `mosaico`; `/wp-sitemap.xml` servindo a
**página de estacionamento da HostGator** (título "Hospedagem de Site com Domínio Grátis - HostGator",
com `noindex`); REST **vivo** por `?rest_route=`. É a assinatura das quatro grandezas da **29.7(3)**,
e ela tem nome e conserto escrito desde 24/09.

**CONFERIDO NO AR PELA 18.4, em DUAS leituras com quebra de cache**, logo depois do reparo:

| URL | código | `content-type` | bytes | `mosaico` no corpo |
|---|---|---|---|---|
| `/` | 200 | `text/html` | 107.374 | 35 |
| `/robots.txt` | 200 | `text/plain` | 122 | 1 |
| `/wp-sitemap.xml` | 200 | `application/xml` | 389 | 2 |
| `/wp-json/` | 200 | `application/json` | 278.806 | 1 |
| `/materiais/qual-cola-usar-no-mosaico/` (maior impressão da ilha) | 200 | `text/html` | 145.543 | 37 |
| `/loja/quadro-flores-do-campo/` | 200 | `text/html` | 117.536 | 59 |
| caminho virgem `/nao-existe-xyz-virgem-<agora>/` | **404** | `text/html` | 83.457 | **31** |

O 404 com 31 ocorrências de `mosaico` é o 404 **desta ilha**, não o do hospedeiro — que é a outra
metade da afirmação da 29.2, e a que um portão que só cobra 200 nunca mede.

**E O NÚMERO DE URLs, que o registro de 11/11 mandou quem reservasse a ilha acertar:** o sitemap serve
**44** — `wp-sitemap-posts-page-1.xml` com **27** e `wp-sitemap-posts-peca-1.xml` com **17** —, contra
`urls_publicadas: 32` no cabeçalho do `ESTADO.md`. Corrigido nesta execução, com a divisão escrita, e
**44 passa das 40 da 21.1**.

**O QUE ESTA EXECUÇÃO FEZ DE DIFERENTE DAS CINCO ANTERIORES: o reparo deixou de ser a entrega.** O
item 1 do despacho de CLASSE de 11/11 (no `PROMPT.md` da robometria, e válido para esta ilha) está
cumprido — a casca **1.26.0** repõe o bloco sozinha, sob a assinatura das quatro grandezas, no máximo
uma vez por hora, e **escrevendo uma linha no log que o `/status` já serve**. Portão:
`ferramentas/teste-cura-da-porta.php`, 40 afirmações em oito mundos. **Isso não conserta a causa** — a
29.5 proíbe tratar reparo como solução —, e o chamado na HostGator segue sendo o desfecho, agora com
**duas raízes e NOVE quedas** no Arquipélago.

**E O TOKEN NÃO É LACUNA, ao contrário do que as linhas de 24/09, 05/10 e 11/11 desta mesma tabela
escreveram.** Ele está **no repositório**, em claro, na linha "Sync:" da seção *Endpoints desta ilha*
do `PROMPT.md` — a mesma linha que a rota de cópia da seção 24 usa, e que diz com todas as letras que
`token` e o token do Sync são o mesmo valor. O despacho de 11/11 às 20h0xZ escreveu *"o token continua
fora do repositório, como deve"*, e o item 2 do despacho de classe escreveu que ele *"mora na memória
do projeto de cada ilha"*. **As duas afirmações são sobre o mundo e as duas erram o lugar**, e é a
mesma família que o próprio item 2 nomeia: causa de impossibilidade que envelhece e é copiada em vez
de remedida. Esta execução o leu do `PROMPT.md` e reparou em um minuto.

**RECONFERÊNCIA DA 19.4(c) — o que a passada seguinte reabre aqui:** (1) `?rest_route=/clubedomosaico/v1/rotas`
com `tem_wordpress: true` e `bytes` acima de 1.500; (2) as 44 URLs do sitemap em 200 em duas leituras;
(3) **se houver linha `cura da porta:` no log do `/status`, a porta caiu de novo e a casca a repôs
sozinha** — e essa linha é a primeira vez que uma queda desta porta vai estar registrada **no ar**,
com antes e depois em bytes e em blocos, sem depender de alguém passar por perto.

---

## A SÉRIE DA PORTA CHEGOU À NONA, E AS TRÊS ÚLTIMAS A CASCA REPÔS SOZINHA — lido no log do `/status` pela RONDA DA SENTINELA de 27/11/2026 às 14h5xZ

| ocorrência | quando | antes → depois | blocos | `tem_wordpress` | quem repôs |
|---|---|---|---|---|---|
| **7ª** | **20/11/2026 01:50Z** | **1.057 → 1.579 B** | **`NFD EPC` → `NFD EPC, WordPress`** | **false → true** | **a cura automática da casca 1.26.0, sozinha** |
| **8ª** | **24/11/2026 15:09Z** | **1.057 → 1.580 B** | **`NFD EPC` → `NFD EPC, WordPress`** | **false → true** | **a cura automática da casca 1.26.0, sozinha** |
| **9ª** | **27/11/2026 02:02Z** | **1.057 → 1.580 B** | **`NFD EPC` → `NFD EPC, WordPress`** | **false → true** | **a cura automática da casca 1.26.0, sozinha** |

Arquivo, caminho absoluto, nas três: **`/home3/rapha921/clubedomosaico.com.br/.htaccess`**. Nenhuma das três foi reparada por execução nossa — as três linhas são do próprio log que o `/status` serve, que é exatamente o que a casca 1.26.0 foi escrita para deixar registrado **no ar** sem depender de alguém passar por perto. **Intervalos da série inteira, da 6ª em diante:** 12/11 10h18Z → 20/11 01h50Z (**~7 d 15 h**) → 24/11 15h09Z (**~4 d 13 h**) → 27/11 02h02Z (**~2 d 11 h**). O intervalo está **encurtando outra vez**, pela terceira medição seguida, e isso é série para anexar ao chamado — evento irregular, não processo, e a 29.5 continua proibindo tratar reparo como solução.

**ESTADO DA PORTA NESTA RONDA, medido e não suposto, às 14h5xZ de 27/11:** `?rest_route=/clubedomosaico/v1/rotas` devolve `bytes: 1579`, `blocos: ["NFD EPC","WordPress"]`, `tem_wordpress: true`, `linhas_rewrite: 15`, `mtime: 2026-11-27 14:53:21Z`, `raiz_gravavel: true`, casca **1.26.0**. As **105** URLs do sitemap em **200** em duas leituras (uma com `?v=` e uma sem), e a porta da 29.2 verde nas quatro grandezas. **A reconferência da 19.4(c) do conserto de 12/11 está CUMPRIDA nos três itens que aquele registro pediu**, e o terceiro item — "se houver linha `cura da porta:`, a porta caiu de novo" — é o que trouxe esta tabela.

**NENHUM CONSERTO FOI FEITO NESTA RONDA, E A CAUSA É DE CANAL, NÃO DE DEFEITO.** O log do `/status` serve `2026-11-19 14:01 SYNC DESLIGADO em 19/11/2026 por decisão do Raphael: ilha fora da fábrica, nada mais é aplicado do repositório`, e a 19.3 exige que o conserto chegue ao ar pelo repositório e seja reconferido lá. Com o Sync desligado nenhuma escrita de repositório alcança esta ilha, então a trava (a) da 19.4 falharia sempre — e falha de conferência vira despacho. Os seis defeitos achados hoje, dois deles da lista 19.1, estão no `DESPACHO DA SENTINELA — 2026-11-27` do `PROMPT.md`, com o motivo escrito item por item.

**RECONFERÊNCIA DA 19.4(c) — o que a passada seguinte reabre aqui:** (1) a linha `cura da porta:` do log do `/status`, para ver se houve 10ª ocorrência e qual o intervalo; (2) as **105** URLs do sitemap em 200 em duas leituras, e o número de hoje contra `urls_publicadas: 44` do cabeçalho; (3) **se o log ainda serve a linha `SYNC DESLIGADO`** — é ela que decide se esta ilha volta a ter conserto de Sentinela ou continua só com despacho.

---

## RONDA DE 2026-12-14 — ZERO CONSERTO PELA SEGUNDA VEZ SEGUIDA, E PELA MESMA CAUSA DE CANAL — e a reconferência da 19.4(c) do registro de 27/11 está CUMPRIDA nos três itens

| data | URL | o que mudou | quem conferiu |
|---|---|---|---|
| 2026-12-14 | — | **nenhum conserto** | — |

**POR QUE NENHUM.** O log do `/status` serve, ainda hoje, `2026-11-19 14:01 SYNC DESLIGADO em 19/11/2026 por decisão do Raphael: ilha fora da fábrica, nada mais é aplicado do repositório` — **25 dias**. A 19.3 exige que o conserto chegue ao ar pelo repositório e seja reconferido lá; com o Sync desligado a trava (a) da 19.4 falharia sempre, e falha de conferência vira despacho. **E hoje isso deixou de ser atraso de fila:** dos cinco itens do `DESPACHO DA SENTINELA — 2026-12-14`, o item 1 são **nove links de compra mortos** — que é precisamente o defeito que a lista da seção 12 deixa a Sentinela trocar na hora.

**OS TRÊS ITENS QUE O REGISTRO DE 27/11 MANDOU REABRIR, RESPONDIDOS:**

1. **A linha `cura da porta:` do log, para ver se houve 10ª ocorrência e qual o intervalo.** **Não houve.** A última continua sendo `2026-11-27 02:02 cura da porta: bloco WordPress reposto — 1057 bytes [NFD EPC] -> 1580 bytes [NFD EPC, WordPress]` — **17 dias**. E isso responde a pergunta que a série de 27/11 tinha deixado aberta: os intervalos vinham **encurtando pela terceira medição seguida** (12/11 10h18Z → 20/11 01h50Z, ~7 d 15 h → 24/11 15h09Z, ~4 d 13 h → 27/11 02h02Z, ~2 d 11 h), e a leitura de hoje mostra que **encurtar não era tendência: era variação de um evento irregular**, que é o que a 29.5 já dizia procurar. Dezessete dias é o maior intervalo da série inteira desta raiz. **A 29.5 continua valendo: reparo não é solução, e o chamado na HostGator segue sendo o desfecho** — agora com um argumento a mais, que é a série ter um intervalo longo sem que nada do nosso lado tenha mudado.
2. **As 105 URLs em 200 em duas leituras, e o número de hoje contra `urls_publicadas: 44`.** **105 de 105 em 200**, em duas leituras com quebra de cache e `Accept-Encoding: identity` — `wp-sitemap-posts-page-1.xml` e `wp-sitemap-posts-peca-1.xml`, 80 em `/materiais/`, 17 em `/loja/`, 3 em `/como-fazer/`, a home e as quatro institucionais. **A divergência com `urls_publicadas: 44` do cabeçalho continua aberta, desde 28/10 — 47 dias**, e não foi acertada aqui porque o campo é da ilha reservada e esta ronda não reserva ilha.
3. **Se o log ainda serve a linha `SYNC DESLIGADO`.** **Serve.** Então esta ilha continua só com despacho, e é por isso que a primeira linha desta seção é um traço.

**E UMA PÁGINA NO AR QUE NÃO ESTÁ NO SITEMAP, medida e julgada antes de virar acusação:** `/materiais/como-sabemos/` responde **200**, é linkada do miolo de **7** páginas e **não está** em nenhum dos dois sub-sitemaps. Não é defeito: ela serve `noindex` e `rel="canonical"` para si mesma, então estar fora do sitemap é coerente. Fica escrito porque a próxima régua que cruzar "links internos" com "URLs do sitemap" vai tropeçar nela de novo, e porque se algum dia alguém decidir indexá-la, é aqui que está a medição de que hoje ela é `noindex` por escolha e não por acidente.

**RECONFERÊNCIA DA 19.4(c) — o que a passada seguinte reabre aqui:** (1) **os nove links mortos do item 1**: abrir a `url_produto` de cada um e ver se ainda está morto, e se o banco já ganhou `vida_lida_em` e `vida_veredito` — se continuarem mortos e sem veredito, o que a próxima ronda mede é **há quantos dias** a ilha vende "Esgotado", e esse número vai para o painel; (2) **as 15 vivas de hoje**, porque 73 dias sem olhar deram 37,5% de mortalidade e a taxa não é sobre as mortas, é sobre o intervalo; (3) **a linha `SYNC DESLIGADO`** outra vez — é ela que decide se esta ilha volta a ter conserto de Sentinela; (4) **a última linha `cura da porta:`**, para a série do chamado; (5) **a contagem de encurtadores desconhecidos do banco** (hoje 112 de 208, em 62 das 105 páginas), que é o item 2 do despacho.

---

## 2026-12-21 — CÓPIA DE MEDIÇÃO PELA 20.13, ESCRITA PELA RONDA DIÁRIA DA AQUAMETRIA, NÃO É CONSERTO DESTA ILHA

**QUATRO LINHAS DE CURA DA PORTA DESTA RAIZ, DE 19, 20 E 21/12/2026, NÃO EXISTIAM EM ARQUIVO NENHUM DO REPOSITÓRIO.** Lidas hoje no log do `/status` pela ronda da aquametria e copiadas aqui antes que a janela **cheia** de 15 linhas as apague — e nesta ilha o log é a única fonte, porque a rota `/casca` segue em `rest_no_route` (404), remedida hoje pela quarta vez. **Verbatim, do mais novo para o mais velho:**

```
2026-12-21 00:25 cura da porta: bloco WordPress reposto — 1057 bytes [NFD EPC] -> 1580 bytes [NFD EPC, WordPress]
2026-12-20 09:20 cura da porta: bloco WordPress reposto — 1057 bytes [NFD EPC] -> 1580 bytes [NFD EPC, WordPress]
2026-12-19 11:28 cura da porta: bloco WordPress reposto — 1057 bytes [NFD EPC] -> 1595 bytes [NFD EPC, WordPress]
2026-12-19 10:04 cura da porta: bloco WordPress reposto — 0 bytes [] -> 1579 bytes [NFD EPC, WordPress]
```

**A LINHA DE 19/12 ÀS 10:04 TRAZ A ASSINATURA `0 bytes []`** — o `.htaccess` **esvaziado**, não podado. **Não houve mão nossa, e nesta ilha isso é especialmente forte: o Sync está DESLIGADO desde 19/11**, o `/status` serve `ultimo: 2026-11-19 13:40:33` e a revisão **94**, igual ao `manifest.json`, e esta ilha não recebe execução desde **2026-11-12T10:46Z**. **Site parado, porta caindo quatro vezes em três dias.**

**O que isto quebra de leitura anterior:** o despacho de 14/12 desta ilha registrou "a última cura em `2026-11-27 02:02` — **17 dias sem 10ª ocorrência**, com os intervalos anteriores encurtando (7d15h → 4d13h → 2d11h)". **Os intervalos voltaram a encurtar e passaram a ser de HORAS**: 19/12 10:04 → 19/12 11:28 são **1h24**. A frase "17 dias sem ocorrência" morreu em 19/12 e ninguém a tinha remedido.

**E NÃO É SÓ AQUI:** entre 19 e 21/12 a porta caiu **doze vezes em três raízes** — rodametria 5 reposições (contador 3 → 10 / 3 → 8), robometria 3 (1 → 6 / 1 → 4) e **esta ilha** 4. **A aquametria é a única raiz viva sem a cura da 29.4**, e virou o item 1 ALTA do despacho dela hoje.

**O QUE ESTA PASSADA MEDIU NESTA ILHA E ESTÁ VERDE, e nada além disto:** **105 de 105** URLs do sitemap em **200** com quebra de cache e `Accept-Encoding: identity`; as três portas da 29.2 com os `content-type` certos; caminho virgem em **404 na página da própria ilha**, 95.762 bytes e **zero** de HostGator; `/status` **94** = manifest **94**, `versao_sync` **1.2.0** (a do interruptor, que o repositório agora tem em `camada-do-site/`). **Nada mais desta ilha foi rondado hoje: a ilha desta ronda é a aquametria**, e os despachos de 18/12 e 14/12 continuam abertos.
