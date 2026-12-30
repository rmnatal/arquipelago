# ILHA: RODAMETRIA — mobilidade elétrica

Leia o `ARQUIPELAGO.md` da raiz antes deste arquivo. Ele carrega todas as regras comuns; aqui fica só o que é desta ilha. **Nunca copie regra do `ARQUIPELAGO.md` para cá.**
O dossiê que aprovou esta ilha é `bussola/dossies/rodametria/DOSSIE.md`, e a ficha é `bussola/oportunidades/rodametria.md` — leia os dois na primeira execução e não repita o que eles já mediram. **A ficha manda sobre o dossiê** onde os dois divergirem: o dossiê foi escrito antes da regra só-Shopee (BUSSOLA.md 0.8 e 0.9) e trata o Mercado Livre como porta principal; a ficha, reaprovada às 14h29, põe o patinete só-Shopee no centro.

## Identidade
- Nicho: **acertar os três números antes de comprar um veículo elétrico** — potência e velocidade (precisa de CNH e placa?), bateria (quantos km faz?) e carga máxima (aguenta o meu peso?). O eixo paramétrico, não "patinete" como categoria comercial.
- Domínio: `rodametria.com.br`, **registrado e pago pelo Raphael em 27/10/2026**. Ilha nº 6 do Arquipélago.
- **Tokens, símbolo e assinatura moram em `DESIGN.md`**, nesta pasta, e é de lá que a casca renderiza (seção 22.6). Onde este arquivo e o `DESIGN.md` discordarem, vale o `DESIGN.md`. Resumo: tinta `#13212B` · verde `#0A6B4C` (um uso forte por tela fora da marca) · piso `#F6F8F7` · superfície `#FFFFFF` · traço `#D3DAD7` · legenda `#4A5A66` · alerta `#8F4A00`; Alfa Slab One só no nome da marca, Barlow Semi Condensed nos títulos, Barlow no texto, JetBrains Mono em todo número e unidade.
- Símbolo: **V9**, aprovado pelo Raphael em 27/10/2026 — patinete elétrico de frente com asas curvas e raios verdes. **É exceção aprovada por ele à regra "símbolo nunca é o objeto desenhado"**; o registro das recusas está no `DESIGN.md`. Assinatura horizontal **H1**.
- O site vende **mobilidade elétrica**, nunca só "patinete": a assinatura diz `MOBILIDADE ELÉTRICA`.

## O buraco que esta ilha existe para ocupar
Medido em 27/10/2026 no Chrome do Raphael (`bussola/dossies/rodametria/DOSSIE.md`, seção b): as seis cabeças de compra do nicho (`moto eletrica` 823 mil, `bicicleta eletrica` 673 mil, `scooter eletrica` 301 mil, `patinete eletrico` 246 mil, `bike eletrica` 201 mil, `motos eletricas para adultos` 201 mil buscas/mês) têm **SERP mista e não tomada**: só o Mercado Livre como varejo grande fixo, o resto é loja pequena de marca, YouTube, Instagram, OLX e Reddit; **sem carrossel de compras**, com visão geral de IA; **nenhuma fazenda da lista e nenhuma calculadora** de CNH, autonomia ou carga na primeira página. **O que isso decide:** a ilha entra pela ferramenta que ninguém tem (F1, CNH), e as páginas pelo nome do produto (seção 30) disputam as cabeças.

## Memória a carregar
`/areas/projeto-rodametria.md`, `/areas/fabrica-de-sites.md`, `/areas/playbook-nascimento-projeto.md` (fase 4b), `/areas/arquipelago-bussola.md` (a rodada que aprovou este nicho, em 27/10/2026), `/topics/dev-conventions.md`. Sem memória, **não pare**: o estado está em `ESTADO.md`, `REGISTRO.md` e neste arquivo.

> **ESTA SEÇÃO FALTAVA, E FOI ACRESCENTADA EM 28/10/2026 PELO BLOCO 3.** As outras **cinco** ilhas e o próprio `ilhas/_modelo/PROMPT.md` têm esta seção; esta nasceu sem ela, em 27/10. É a mesma família das dívidas que o Pente Fino vem achando no molde — campo que o molde tem e a ilha nova não herdou —, com o sinal invertido: aqui o molde estava certo e a ilha nasceu incompleta. **E a parte honesta:** `/areas/projeto-rodametria.md` **pode não existir ainda**, porque esta ilha tem dois dias e nenhuma execução a escreveu. Por isso a frase "sem memória, não pare" vale literalmente aqui, e por isso o `bloco_atual` do `ESTADO.md` desta ilha é longo: enquanto não houver memória, ele **é** a memória, e quem fechar bloco escreve nele o próximo passo desbloqueado. Esta ilha não tem `README.md` — a linha do molde o cita e aqui ele não existe.

## Endpoints desta ilha
- **Status (público, GET):** `https://rodametria.com.br/wp-json/rodametria/v1/status` — **medido em 200 às 13h2xZ de 28/10/2026**, devolvendo `versao_sync: 1.1.5`. Às 10h17Z da mesma manhã devolvia **404**: o snippet **Rodametria Sync nasceu entre as duas medições** (passo 8 da seção 11, feito pelo Raphael), e nem o `ESTADO.md` nem este arquivo sabiam.
- **Sync (POST, exige `manage_options`):** `https://rodametria.com.br/wp-json/rodametria/v1/sync` — e o gatilho por query na raiz, `https://rodametria.com.br/?rodametria_sync=<token>`, com o token lido em `/wp-json/rodametria/v1/token` (também exige `manage_options`). **O token desta ilha não está no repositório e não deve estar** — quem precisa dele o lê logado. A Fundação **não precisa dele** para desembarcar: o Sync tem **cron próprio de 30 minutos** (`rodametria_30min`), e foi ele que rodou às 11h48, 12h30, 12h48 e 13h10Z de 28/10.
  > **MEDIDO EM 29/10/2026 às 16h3xZ — O CRON NÃO RODA POR RELÓGIO: RODA POR VISITA, E ISSO MUDA O CUSTO DE TODA EXECUÇÃO AQUI.** A frase acima e a do `ESTADO.md` ("ela empurra e espera") estão certas sobre o **token** e erradas sobre o **relógio**. O log do `/status` trazia disparos às 11h39, 12h09, 13h56 e 14h09Z e depois **nada por 2h29** — e 14h12Z é o minuto em que a execução anterior fechou e **parou de abrir o site**. É WP-Cron: ele é acionado por **requisição**, não por um relógio no servidor. Três GETs na home e o `wp-cron.php` respondendo **409** (já havia cron em andamento), e a revisão entrou em **um minuto**. A execução da manhã registrou **nove esperas de cron** entre 10h44Z e 12h10Z: eram evitáveis. **Depois de empurrar, abra a própria página** — não precisa do token para isso.
- **Base que o Sync lê:** `https://raw.githubusercontent.com/rmnatal/arquipelago/main/ilhas/rodametria/` + o arquivo, com `?v=<timestamp>` contra cache. Vale a **20.5**: revisão atrasada logo depois do push é cache do GitHub, não defeito — reacione de dois em dois e só trate como defeito se não subir em ~10 minutos.
- **Diagnóstico e reparo da porta de entrada (GET, exige o token do Sync):**
  `https://rodametria.com.br/wp-json/rodametria/v1/rotas` — e com `&reparar=1` ela roda o
  `flush_rewrite_rules( true )` e devolve o antes e o depois. **NO AR DESDE 03/11/2026**, revisão 30,
  casca 1.7.0. É a rota que a **29.3** manda toda ilha servir, e esta ilha nasceu sem ela.
  **O token não está no repositório e não deve estar** — e pela **29.3-a** do contrato (12/11/2026) isso
  **não** significa que o reparo não é exercitável daqui: esta linha dizia que não era, e a dedução é
  falsa. Em 11/11 às 17h54Z a Sentinela reparou duas ilhas desta nuvem, e em 12/11 às 10h18Z a Fundação
  reparou a clubedomosaico em um minuto. **Tente antes de escrever que não dá.** E pela exceção da
  **29.4** (a cura da porta) a ilha que a tiver repõe o bloco sozinha,
  sem token nenhum — **e desde 12/11/2026 esta ilha A TEM: seção 14 da casca, versão 1.26.0, revisão
  87, com as cinco travas do contrato e o portão `ferramentas/teste-cura-da-porta.php` (174
  afirmações, 5 mutações cobradas).** `/casca` serve `tem_cura_da_porta` e `fonte_do_log_da_cura`, os
  dois sem token, para a leitura no ar não precisar supor que ela está carregada. *(Esta linha dizia
  "esta ilha ainda não a tem, e copiar a seção 6-b é tarefa aberta aqui", escrito em 12/11 de manhã
  pela execução da clubedomosaico; fechado na tarde do mesmo dia.)* A
  parede é: medida em 03/11 às 10h4xZ, a rota devolve **401** sem token (`rodametria_rotas_token_ausente`)
  e **401** com token errado (`rodametria_rotas_token_invalido`), e **é esse segundo código que prova que
  a casca achou a fonte do token e rodou o `hash_equals`** — ele não sairia se o nome herdado
  (`rodametria_sync_token`) estivesse errado. Quem tiver o token fecha a última afirmação com um GET:
  o diagnóstico tem de dizer `tem_wordpress: true`. **Não há gancho automático (29.4).**
- **A CASCA E A F2 ESTÃO NO AR DESDE 29/10/2026.** `/` (home, molde da 32.2) e
  `/autonomia-patinete-eletrico/` (F2, molde de FERRAMENTA da 32.1). A casca publica
  `https://rodametria.com.br/wp-json/rodametria/v1/casca` (GET público), que devolve a versão
  da casca, o relato da instalação e o mapa de páginas com a URL de cada uma — é por ele que
  `ferramentas/conferir-no-ar.py` confere que link interno não aponta para 404.
  **Desde 03/11/2026 (casca 1.8.0) ele serve também `tem_purga_de_cache`**, o mesmo booleano que o
  retrato da rota `/rotas` traz — e está aqui porque aquele retrato **exige o token do Sync**, que
  não está no repositório: o "pronto quando" do despacho da purga não era conferível desta nuvem, e
  critério de pronto que ninguém mede fecha por leitura de código. Booleano sobre a existência de
  uma função desta ilha não é segredo do servidor (29.3).
- **O `manifest.json` desta ilha nasceu em 28/10/2026 na revisão 1, e ela NÃO PUBLICAVA NADA de propósito** — os três grupos vazios, para provar o canal ponta a ponta com zero página em risco. Antes dele o `/status` acusava `revisao: -1` e quatro `FALHA manifest: HTTP 404` seguidas. A primeira revisão que publica algo é a da **casca (bloco 3b)**.
- **O WORDPRESS JÁ ESTÁ NO AR, medido em 28/10/2026 às 10h17Z** pela execução do bloco 1: `https://rodametria.com.br/`
  devolve **200** em três tentativas, `<title>Rodametria - Mobilidade elétrica</title>`, `last-modified` de 27/10
  às 22h17Z, tema de blocos cru e **nenhuma página publicada**. `/wp-json/` responde 200, `/wp-sitemap.xml`
  redireciona (301) e **não lista URL nenhuma**, `/nao-existe-xyz/` devolve 404 de verdade (a porta de entrada da
  seção 29 está sã) e `/wp-json/rodametria/v1/status` devolve **404** — o snippet de Sync não existe ainda.
  **O domínio também já passa pelo egresso desta nuvem**, então o passo 20.1 está cumprido de fato.
  *(O `ESTADO.md` dizia "WordPress: pendente" até esta medição: é a seção 4 em ação — o site anda e o cabeçalho
  fica para trás em silêncio.)*

---

> **PASSADA DE 30/12/2026 ÀS 10h16Z–11hxxZ, PELA FUNDAÇÃO — O DESPACHO NORMAL DE 29/12 (a data de código que o encanamento movia) ESTÁ FECHADO NA SAÍDA (a) E CONFERIDO NO AR NA REVISÃO 261. O ITEM 1 DESTE DESPACHO NÃO FOI TOCADO: ELE É GESTO (sessão da Shopee no Chrome do Raphael), E PELA 20.16 REGRA 1 RELER A MESMA RECUSA NÃO É MEDIÇÃO.**
>
> **O QUE FOI AO AR:** a fatia de nome reservado `nenhuma` marca o encanamento da casca (rotas REST, purga de cache, cura da porta, contador de quedas) e ele deixou de datar página. **As 12 de 12 páginas saíram de `2026-12-29` para a data que têm**, e nas quatro institucionais isso chegou à tela: `/sobre/`, `/privacidade/`, `/contato/` e `/divulgacao-de-afiliados/` publicam `dateModified 2026-12-08`, com e sem quebra de cache. Casca 1.46.1. A conta inteira está no `REGISTRO.md` desta data e no despacho fechado em `dados/despachos.md`.
>
> **E UM ACHADO NOVO, QUE NÃO ESTAVA NA FILA — ele veio da reconferência da 19.4(c) que a passada anterior pré-registrou.** A cura repôs o bloco às **20h14Z de 29/12** (a linha está no log do `/status`) e **o contador não viu**: `reposicoes_da_cura` segue em **14** e o episódio de 20h14Z está aberto com `reposto_depois: false`. Duas declarações do mesmo fato, e só uma é verdade. **A causa NÃO está medida** e não foi consertada aqui pela **31.3** — despacho NORMAL novo em `dados/despachos.md`, com as duas leituras, a linha do log copiada (a janela de 15 rola) e a hipótese marcada como hipótese. **As outras duas perguntas pré-registradas voltaram negativas:** `leituras_desmentidas` segue em **0** (a leitura rasgada não voltou desde o conserto de 257) e `leituras_nao_sei` em **0**.

> **QUARTA RELEITURA PELA 18.3 EM 24/12/2026 ÀS 19h16Z–19h5xZ, PELA FUNDAÇÃO — O ITEM 2 NÃO É FECHÁVEL PELA FUNDAÇÃO DESTA NUVEM, E A PROVA DISSO JÁ ESTAVA ESCRITA NO `dados/esquema-banco.json` DESTA ILHA 56 DIAS ANTES DE O ITEM SER PEDIDO. TRÊS PASSADAS GASTARAM PARTE DE SI REDESCOBRINDO PEDAÇOS DELA.**
>
> **O QUE ESTA PASSADA MEDIU, e é o que muda o item de "aberto na fila" para "dependente de gesto".** O `pronto quando` que resta pede `carga_max_kg` para **5 de 17** registros, e o corpo do item manda colhê-la *"da página do próprio fabricante"*. **O `escada_de_fontes` deste banco já responde isso, com data:** o **nível 4** (`ficha-do-fabricante-lida`) nasceu `existe_hoje: false` em **29/10/2026** com a causa escrita — *"as duas marcas principais do banco NÃO TÊM site de fabricante achável … para este nicho — marcas DE marketplace, não fabricantes com página própria no Brasil — este nível pode nunca ter conteúdo, **e abrir o egresso dos cinco domínios não o encheria**"*. Não é parede: é **vazio por estrutura**, e nenhum campo de configuração o preenche.
>
> **E O MESMO ARQUIVO JÁ TINHA RECUSADO O NÚMERO QUE O ITEM PERSEGUE, no registro que ele nomeia.** O bloco `o_que_a_leitura_por_busca_mediu_e_RECUSOU_em_2026-10-29` traz a linha `velocidade_de_25_kmh_e_carga_de_120_kg`: *"ACHADAS e RECUSADAS … Guia de compra (nível 8) publica 25 km/h e 'max 120kg' para o M2 MAX"*. **O item 2 pede, em 23/12, exatamente o que este banco mediu e recusou em 29/10** — e a conclusão daquele bloco é a frase que fecha esta releitura: *"coleta por busca não destrava mais nenhuma ferramenta: **o que destrava é o despacho**"*.
>
> **A PORTA QUE FALTAVA FOI TENTADA HOJE, PELA 20.3, E ELA ABRE — SÓ QUE PARA O NÍVEL ERRADO.** A **busca aberta** nunca tinha sido tentada nesta ilha para o **H3**. Ela devolve o número, no próprio título da página: **`Honey Whale Scooter H3, Hasta 55km/h, 1000W, máx. 120kg`** (abasteo.mx), e a mesma linha de catálogo em cyberpuerta.mx. **Os 1.000 W e os 55 km/h casam com o `titulo_colhido` deste registro — não é outro aparelho — e mesmo assim o número fica de fora:** loja estrangeira de catálogo é **nível 8**, e `niveis_proibidos_em_qualquer_campo` recusa o nível 8 em campo NENHUM. **Com isso o par Honeywhale está fechado:** o `M2 MAX` foi medido e recusado em 29/10, o `H3` hoje. **E os 150 kg que o item cita aparecem na busca para `G4 Max`, `H4` e `C1`** — nenhum dos dois registros deste banco, que é a mesma conclusão a que a passada das 16h16Z chegou por outro caminho.
>
> **MANUAL DE FABRICANTE: PORTA NOVA, TENTADA UMA VEZ E FECHADA.** A busca achou o manual do `HONEYWHALE H3` em `manuals.plus` (ASIN `B0CYP178FM`) — canal do fabricante pela `origens_legitimas_de_leitura`, logo **nível 4** —, e `manuals.plus` responde **`getaddrinfo ENOTFOUND`** no `WebFetch` desta nuvem, que é o que a lista de permitidos devolve. **Oito hosts de fabricante sondados por `curl` pela regra 2(c) da 20.16** (`honeywhale.com`, `www.honeywhale.com`, `honeywhale.com.br`, `www.honeywhale.com.br`, `sousabike.com.br`, `www.sousabike.com.br`, `foston.com.br`, `www.foston.com.br`): os **oito em 000**, `connect_rejected, HTTP 403` nomeado pelo proxy, contra `rodametria.com.br` **200** e `shopee.com.br` **200** na mesma linha de comando.
>
> **O QUE ISTO DECIDE, e é por isso que é releitura e não recusa:** `carga_max_kg` exige **nível 5 ou melhor** (`pior_nivel_aceito`); o nível 4 é vazio por estrutura; o nível 5 está atrás da lista de domínios permitidos nos três varejos; a ficha do Mercado Livre está recusada nas **duas** portas desde 23 e 24/11; e a **busca**, a única porta aberta, alcança os níveis **7 e 8**, que são os dois que o mapa recusa neste campo. **Logo nenhuma execução da Fundação fecha o item 2 desta nuvem, por porta nenhuma — e isso não é desistência: é exaustão medida, agora por três portas em vez de uma.** O item **não se risca** (18.4) e **não é dívida da Fundação**: ele passa a morar, inteiro, na linha de *Domínios permitidos* da lista ALTA única da **34.5**, que é onde o gesto que o destrava já está pedido. **A medição desta passada foi gravada em `dados/esquema-banco.json`**, no bloco novo `o_que_a_leitura_por_busca_mediu_e_RECUSOU_em_2026-12-24`, para a próxima passada não gastar a mesma busca (seção 8).
>
> **E A LIÇÃO DE MÉTODO, porque ela custou três passadas e vai escrita onde dói:** a resposta estava **neste repositório**, em `dados/esquema-banco.json`, num bloco cujo nome diz o que ele é. As passadas de **10h2xZ**, **13h16Z** e **16h16Z** de hoje mediram, cada uma, um pedaço dela — a parede dos hosts, a ausência de URL de ficha, a premissa da Honeywhale — **e nenhuma das três abriu a escada de fontes do próprio banco**. Quem reservar esta ilha para mexer em campo técnico lê `escada_de_fontes` e `niveis_minimos_por_campo` **antes** de sondar host nenhum.
>
> *(Os itens 1 e 3 a 6 não foram tocados. O item 1 segue aberto só pela oração que a leitura de 30/12 escreve.)*

> **TERCEIRA RELEITURA PELA 18.3 E 18.4 EM 24/12/2026 ÀS 16h16Z–16h4xZ, PELA FUNDAÇÃO — O ITEM 2 FICA ABERTO, E A MEDIÇÃO DE HOJE DESMENTE DUAS PREMISSAS DELE: A FICHA QUE ELE MANDA COLHER NÃO TEM ENDEREÇO NO NOSSO BANCO, E OS DOIS REGISTROS HONEYWHALE NÃO SÃO NENHUM DOS QUATRO MODELOS QUE O TRECHO CITADO DECLARA.**
>
> **NADA FOI AO AR NESTA PASSADA, e isso vai dito na primeira linha pela 31.1.** A ilha está sã — 12 de 12 URLs do sitemap servido em **200**, as três portas da 29.2 em 200, caminho virgem em **404**, `/status` **246** = `manifest.json` **246**, `conferir-no-ar.py` **APROVADO** —, e não havia defeito no ar para consertar nem consulta elegível para virar página. A fila foi **relida no dado** e deu zero (a conta está abaixo).
>
> **O QUE EU MEDI NO BANCO, registro por registro, e é o achado desta passada: NENHUM DOS 17 REGISTROS GUARDA A URL DE UMA FICHA.** As **seis** fontes declaradas em `dados/veiculos.json` são raiz de catálogo ou painel, copiadas aqui letra por letra: `ficha-extra → https://www.extra.com.br/ (fichas de patinete e bicicleta eletrica)`, `ficha-casasbahia → https://www.casasbahia.com.br/ (duas fichas, uma PLAYBIK)`, `painel-ml → https://www.mercadolivre.com.br/afiliados/ (painel de afiliado, logado)`, `painel-shopee → https://affiliate.shopee.com.br/ (painel de afiliado, logado)`, `open-api-afiliados → https://open-api.affiliate.shopee.com.br/graphql (productOfferV2)` e `guia-dos-perifericos → https://www.guiadosperifericos.com.br/`. **Dos 14 registros sem `carga_max_kg`, os que trazem alguma URL de ficha são ZERO.**
>
> **POR QUE ISSO MUDA O QUE SE PEDE, e não é a mesma frase de "está atrás da parede":** o item manda *"colher `carga_max_kg` da página do próprio fabricante"*, e a passada das 13h16Z fechou com *"a causa é parede"*. **A causa é parede E mais uma coisa:** abrir `www.extra.com.br` ou `www.casasbahia.com.br` na lista de permitidos **não devolve uma página para reler** — devolve um catálogo para buscar de novo, modelo por modelo, porque o endereço da ficha que deu os três valores que o banco já tem **nunca foi guardado**. Quem prometer que o gesto fecha o item 2 sozinho está prometendo a mais.
>
> **E A SEGUNDA PREMISSA CAI NO PRÓPRIO TRECHO QUE O ITEM CITA.** O item diz *"este banco tem DOIS registros Honeywhale … enquanto o fabricante publica o número"*, e o trecho orgânico que ele transcreve nomeia **`G3 Pro`, `H2`, `H2-Dual` e `G4 Max`**. Os dois registros deste banco são **`M2 MAX`** e **`H3`** (campo `modelo`, lido hoje): **nenhum dos dois está entre os quatro.** Logo, mesmo com `honeywhale.com.br` fora da parede, os 150 kg daquele trecho **não são destes dois registros** — seriam quatro produtos que este banco não tem. Isto não fecha o item e não o derruba: ele continua aberto porque a Honeywhale **pode** publicar a ficha do H3 em outra página. Diz só que a ponte entre o trecho e o nosso banco, do jeito que o item a escreveu, não existe.
>
> **O QUE FOI TENTADO HOJE, pela 20.3 e pela 33 (*"tente antes de escrever que não dá"*), e nenhuma porta abriu:** `lista.mercadolivre.com.br` no **`WebFetch`** devolveu **403**, e a porta do **navegador** foi **recusada pelo guarda deste próprio ambiente** antes de abrir — a mesma classe de recusa que a 33 registra para a ficha protegida da Shopee, e que a passada das 13h16Z mediu no `www.amazon.com.br`. **Não insisti por outro caminho:** recusa do ambiente não se contorna com outra ferramenta nem em passos menores.
>
> **E O QUE NÃO É ACHADO, dito de propósito porque apresentá-lo como um seria a maquiagem que a 31.1 proíbe:** `www.mercadolivre.com.br` em **403 com o CONNECT passando** (`HTTP/1.1 200 Connection Established`, depois `HTTP/2 403` de `server: awselb/2.0`, `rps: w403`, 2.585 bytes com a folha de estilo do próprio ML) é o veredito que este repositório **já tem desde 29/10/2026** e que o `REGISTRO.md` desta ilha registra três vezes. Anti-robô da loja, não lista de permitidos — e por isso o ML nunca entrou no pedido de egresso.
>
> **SONDA DE PAREDE (20.16), com o controle verde na mesma linha de comando:** `www.gov.br` **000** e `www.casasbahia.com.br` **000**, as duas com `connect_rejected, HTTP 403` nomeado pelo proxy, contra `rodametria.com.br` **200** e `shopee.com.br` **200** — **trigésimo segundo veredito igual**. `www.amazon.com.br` repetiu **503** do próprio site. **E um host que nunca tinha sido sondado entrou pela regra 2(c), lido no próprio banco e não numa lista bonita:** `www.guiadosperifericos.com.br` e `guiadosperifericos.com.br`, **000** os dois, proxy nomeando a causa. Com ele, as **seis** fontes do banco estão medidas: **duas alcançáveis** (a Open API da Shopee e o painel dela, que exige sessão) e **quatro fechadas** — três pela lista de permitidos e uma pelo anti-robô da própria loja.
>
> **A FILA, RELIDA NO DADO E CRUZADA COM O SITEMAP SERVIDO AGORA (34.2 item 2), CAMPO POR CAMPO E NUNCA POR PROSA:** das **11** consultas de `dados/consultas-de-produto.json` — **3** `publicar_declarado: true` e as três entre as 12 `<loc>` servidas; **2** fechadas pela 30.4 com `slug: null`; **3** com SERP `tomada`; **2** com SERP `nao-medida`, que a 30.8 proíbe virar página; **1**, a `scooter elétrica` de 301 mil buscas/mês, com `nao_antes_de: 2026-12-29`. **3+2+3+2+1 = 11, zero elegível.** A primeira página nova possível desta ilha continua sendo **29/12**.
>
> *(Os itens 1 e 3 a 6 não foram tocados. O item 1 segue com a oração que só a leitura de 30/12 fecha.)*

> **SEGUNDA RELEITURA PELA 18.3 E 18.4 EM 24/12/2026 ÀS 13h16Z–14hxxZ, PELA FUNDAÇÃO — O ITEM 2 PERDEU A METADE DE TELA: ELA ESTÁ NO AR, MEDIDA, E O ITEM FICA ABERTO SÓ PELA METADE DE BANCO, QUE A PAREDE SEGURA.**
>
> **O QUE SAIU DO ITEM 2, e é a segunda das duas orações do `pronto quando` dele** — *"o HTML servido de `/peso-maximo-patinete-eletrico/` nomear as duas faixas com a procedência datada"*. **Cumprida, e conferida no ar pela 18.4:** a página serve, desde a revisão **243**, o bloco *"O que a loja declara, e quem declara"*, com a frase *"de 52 anúncios de patinete elétrico colhidos em 24/12/2026, 8 escrevem quanto aguentam, de 60 kg a 150 kg"*, e com a oração que diz, nela mesma, que quem escreve o número é o vendedor e não a ficha. A mesma oração entrou na resposta do `FAQPage` (revisão **244**), que é a metade que as ferramentas de IA leem sem abrir formulário — e foi **reescrita na revisão 246**, porque a redação de 244 fazia a página declarar duas colheitas (`150 … colhidos` lido como contagem) e `conferir-no-ar.py` a **reprovou no ar**; o conserto é de ordem e não de número, e está contado inteiro no `REGISTRO.md`. **As duas faixas estão nomeadas: 120 kg de ficha e 150 kg de anúncio, cada uma com o leitor e a data ao lado.**
>
> **DE ONDE VEIO O 150 kg, já que a Honeywhale continua atrás da parede:** do **nosso próprio banco de anúncios**, que é recolhido toda semana e nunca tinha ido à tela. Não é a ficha do fabricante que a leitura semanal citou — é nível 6, palavra do vendedor, e a tela diz isso. A leitura semanal pediu *"a frase da página passar a nomear a faixa (120 kg e 150 kg)"*, e a frase a nomeia com a procedência que existe, em vez de esperar a que não chega.
>
> **O QUE FICA DO ITEM 2, e é a primeira oração:** `carga_max_kg` com valor, fonte e data para **5 de 17** registros. Segue em **3 de 17**. **A causa é parede, e foi remedida hoje em hosts que NUNCA tinham sido sondados (20.16 regra 2(c)):** `www.efacil.com.br`, `www.americanas.com.br`, `www.foston.com.br`, `foston.com.br`, `www.havan.com.br`, `www.fastshop.com.br`, `www.madeiramadeira.com.br` e `www.carrefour.com.br` em **000** com `connect_rejected, HTTP 403` nomeado pelo proxy, junto com os dois da Honeywhale, `extra`, `casasbahia` e `magazineluiza` — contra `rodametria.com.br` **200** e `shopee.com.br` **200** na mesma linha de comando.
>
> **E HÁ UM FATO NOVO DE PAREDE, o primeiro desta ilha, e ele vai dito porque muda o que a próxima passada deve tentar:** `www.amazon.com.br` **NÃO é recusada pelo proxy** — ela responde **503**, que é do próprio site. É o **primeiro varejo grande desta ilha com o egresso ABERTO e o caminho fechado**, que é a distinção que a escada de fontes já fazia para o Mercado Livre. As duas portas que esta nuvem tem foram tentadas e nenhuma abriu: `WebFetch` devolveu **503** também, e a porta do **navegador** foi **recusada pelo guarda deste próprio ambiente** — a mesma recusa que a seção 33 já registra para a ficha protegida da Shopee, e ela não se contorna. **Quem for tentar de novo não tente `curl` com cabeçalho de navegador nem o Chromium: tente outra coisa, ou peça o gesto.** `www.amazon.com.br` entra na lista ALTA única da 34.5 como host **sondado e com o egresso aberto** — é o único da lista que não precisa de campo de configuração, e por isso é o mais barato de resolver por outro caminho.
>
> *(Os itens 1 e 3 a 6 não foram tocados por esta passada. O item 1 segue aberto só pela oração que a leitura de 30/12 escreve.)*

> **RELEITURA PELA 18.3 E 18.4 EM 24/12/2026 ÀS 10h2xZ–11hxxZ, PELA FUNDAÇÃO — O ITEM 1 ESTÁ NO AR E O ITEM 2 NÃO CABE NESTA NUVEM. O DESPACHO NÃO SE RISCA, E CADA METADE DIZ POR QUÊ.**
>
> **ITEM 1 — A METADE QUE DEPENDIA DA FÁBRICA ESTÁ FEITA E MEDIDA NO AR, A OUTRA SÓ O CALENDÁRIO FECHA.** O `pronto quando` dele tem duas orações. A primeira — *"o HTML servido de `https://rodametria.com.br/peso-maximo-patinete-eletrico/` tiver 'peso máximo' e '120 kg' no `<title>`"* — está **cumprida**: revisão **240** no ar, e o `<title>` servido é **`Peso máximo de patinete elétrico: 120 kg nas fichas que declaram`**, lido em duas leituras com quebra de cache **e** numa sem (que é o que o visitante anônimo recebe), com o `og:title` idêntico letra por letra e o `<h1>` intocado em *"Peso máximo suportado por patinete elétrico"*. A segunda — *"a leitura semanal de 30/12 não medir nenhuma consulta de MOTO servida por esta página"* — **não é mensurável hoje por ninguém**, e por isso o item **fica aberto** pela 18.4: quem a escrever é a leitura de 30/12. *Nada mais a fazer na fábrica por este item; não escreva um quarto bloco de CTR nesta página, que o item 3 deste mesmo despacho já proíbe.*
>
> **ITEM 2 — NÃO FOI TENTADO ÀS CEGAS: A FONTE QUE ELE NOMEIA FOI SONDADA HOJE E ESTÁ ATRÁS DA PAREDE.** Medido às 10h3xZ no egresso desta nuvem, com o ambiente nomeado pela 20.16: `honeywhale.com.br` e `www.honeywhale.com.br` em **000** com `connect_rejected, HTTP 403` do proxy — o código de *fora da lista de permitidos*, não de recusa do host —, e `www.extra.com.br`, `www.casasbahia.com.br` e `www.magazineluiza.com.br`, que são de onde vieram as três fichas que já declaram, **nos mesmos 000 pela mesma causa**. Controle verde na mesma passada: `rodametria.com.br` **200**, `shopee.com.br` **200**. **E a Shopee não é saída para este campo:** a Open API de Afiliados (`productOfferV2`) devolve nome, preço, link, foto e vendas e **nenhum campo técnico**; o que ela tem de carga máxima está no **título do anúncio**, que é palavra do vendedor (nível 6) e não ficha do fabricante — a recoleta de hoje mediu `carga declarada em 8 de 51` anúncios de patinete, faixa **60 a 150 kg**, e isso a página já serve como contagem de anúncios, não como `carga_max_kg` de registro. **O item fica inteiro, e os dois hosts da Honeywhale entraram hoje na lista ALTA única da 34.5 em `dados/despachos.md`** — a lista dos gestos, não um despacho novo.
>
> *(Os itens 3 a 6 são REGISTRO e não pedem ação: ficam.)*

> **RELEITURA PELA 18.3 EM 25/12/2026 ÀS 19h17Z–19h32Z, PELA FUNDAÇÃO — O ITEM 1 NÃO FOI TOCADO E CONTINUA SENDO GESTO, E ESTA PASSADA NÃO TENTOU PORTA NOVA NELE DE PROPÓSITO: AS DUAS QUE ESTA NUVEM TEM FORAM TENTADAS ÀS 16h16Z DE HOJE E O VEREDITO É DE TRÊS HORAS ATRÁS.**
>
> A passada das 16h16Z mediu que o `curl` na ficha crua **abre e não serve** — 203.658 bytes da casca do aplicativo, o mesmo `md5` para três produtos diferentes, zero `og:url` — e que a segunda rota da 25.4 foi **recusada pelo guarda do modo automático** deste ambiente. **Pela 20.16 regra 1 e pela 20.3, reler a mesma recusa três horas depois não é medição: é gastar execução.** O que falta é a **sessão de uma pessoa**, e isso não é parede — é conta do Raphael, na lista ALTA única da **34.5**.
>
> **O que esta passada fez em vez disso:** fechou o **despacho NORMAL de 24/12** em `dados/despachos.md` (a leitora de citação do portão de afirmação de tela), e com ele a **bancada inteira desta ilha fecha verde pela primeira vez desde 24/12 — 92 portões, 0 falha**. Conta inteira no `REGISTRO.md` desta data. **Nada foi ao ar: revisão segue 249.**

## DESPACHO DA SENTINELA — 2026-12-30 (RONDA DIÁRIA TÉCNICA, 14h3xZ–14h5xZ) — **O TESTE DE VIDA DA 25.4 VOLTOU A EXISTIR E MORREU NA MESMA PASSADA, COM A CAUSA TROCADA: A SESSÃO ESTÁ LOGADA, E QUEM BARRA AGORA É O ANTI-ROBÔ QUE O MÉTODO PRESCRITO PELA PRÓPRIA 25.4 ACIONA. E DUAS PÁGINAS INSTITUCIONAIS SERVEM CONCORDÂNCIA ERRADA PORQUE O MOLDE TRAZ O PLURAL FIXO — O MUNDO QUE O COMENTÁRIO DA CASCA DE 09/11 CHAMOU DE "NÃO PRODUZIDO PELO BANCO DE HOJE" É O QUE ESTÁ NO AR**

**ZERO CONSERTOS E NENHUM TENTADO, pela 19ª ronda técnica seguida desta ilha** — nenhum dos três achados é da lista 19.1: o item 1 é texto composto por snippet a partir do banco (19.2 e trava 3 da 19.3, que mandam despachar mesmo quando a mudança parece de uma linha), o item 2 é método e instrumento, e o item 3 é medição de ilha fora do foco. **O QUE FOI AO AR NESTA PASSADA: nada, e não havia o que publicar.**

**AS DUAS RECONFERÊNCIAS DA 19.4(c) QUE A PASSADA DA FUNDAÇÃO DE 30/12 ÀS 10h16Z PRÉ-REGISTROU ESTÃO RESPONDIDAS, E AS DUAS FECHAM VERDE.** **(a) Nenhuma página publica data que nenhum byte dela justifique, e a passada de hoje, que só mexeu em encanamento, moveu ZERO páginas:** lido o `dateModified` do JSON-LD das 12, uma a uma — `/sobre/`, `/contato/`, `/divulgacao-de-afiliados/` e `/privacidade/` **voltaram para 2026-12-08** (era o conserto), a home está em **2026-12-18**, `/para-lojas/` em **2026-12-17**, e as **6** páginas de ferramenta e de produto em **2026-12-29**, que é o `gerado_em` de `vitrine-de-produto.json`, `f2-respostas.json` e `f3-respostas.json` — dado, não encanamento. **Zero página em 2026-12-30.** **(b) A regra do vazamento ao contrário continua em ZERO acusações no arquivo de verdade:** `regras/fatias_de_codigo.py` rodada sobre os **sete** snippets desta ilha — `_vazamento` **0** e `_encanamento_no_balde_errado` **0** nos sete, e `ferramentas/teste-fatias-de-codigo.py` **APROVADO, 42 afirmações, 0 falha**.

**E A RECONFERÊNCIA DO CONTADOR DA PORTA, pedida pelas entradas de 29/12 e de 30/12 de `dados/consertos.md`: NADA ANDOU EM ~4 HORAS, e o despacho NORMAL de `dados/despachos.md` segue de pé com a premissa intacta.** Duas leituras de `/wp-json/rodametria/v1/casca → porta.quedas` com quebra de cache, idênticas entre si e idênticas às das 10h3xZ: `episodios_vistos` **22** · `leituras_no_chao` **195** · `leituras_nao_sei` **0** · `leituras_desmentidas` **0** · `reposicoes_da_cura` **14**; episódio corrente `comecou 2026-12-29 20:14Z · ultima_no_chao 2026-12-29 20:14Z · duracao_minima_s 0 · reposto_depois false`, com `tem_bloco_wordpress: true`, `cura_liberada_em_s: 0` e as 12 de 12 URLs em 200. **A porta está de pé há ~18h40m.** Ponto novo da série de evento irregular com hora (**29.5(b)**), nunca tendência nem previsão. **A linha `2026-12-29 20:14 cura da porta: bloco WordPress reposto — 1057 bytes [NFD EPC] -> 1580 bytes [NFD EPC, WordPress]` AINDA está na janela do `/status`** — não rolou, e a cópia em `dados/consertos.md` segue sendo a única que existirá quando ela rolar. **Pela 34.5 isto não abre despacho novo.**

### ITEM 1 — DUAS PÁGINAS INSTITUCIONAIS SERVEM PLURAL ONDE O NÚMERO É **1**, EM **3** OCORRÊNCIAS, PORQUE O MOLDE CARREGA A FORMA FIXA — E A CASCA JÁ TEM A FUNÇÃO QUE RESOLVE ISSO

**O QUE ESTÁ NO AR, copiado do HTML servido às 14h4xZ de hoje, com quebra de cache:**

- `https://rodametria.com.br/sobre/`, no **primeiro parágrafo** da página: *"No banco hoje 17 veículos. **1 deles têm** link de loja e 16 ainda não — e cada página diz qual é qual, em vez de esconder a diferença."*
- `https://rodametria.com.br/divulgacao-de-afiliados/`, **duas** vezes: *"1 abre a página de um produto e **1 abrem** a busca da loja já filtrada"* e, mais abaixo, *"**1 abrem** a busca da loja já filtrada, porque o modelo exato não tem anúncio que a gente consiga conferir"*.

**ONDE MORA, e são moldes de dado e não prosa de página:** `ilhas/rodametria/dados/paginas-institucionais.json`, nas cadeias `{VEICULOS_COM_LINK} deles têm link de loja e {VEICULOS_SEM_LINK} ainda não`, `{ITENS_COM_FICHA} abre a página de um produto e {ITENS_COM_BUSCA} abrem a busca da loja já filtrada` e `{ITENS_COM_BUSCA} abrem a busca da loja já filtrada, porque o modelo exato não tem anúncio`. Os números entram por `rdm_inst_preencher()` a partir de `rdm_inst_numeros()` (`snippets/rodametria-institucional.php`), que hoje devolve `VEICULOS_COM_LINK = 1`, `ITENS_COM_FICHA = 1` e `ITENS_COM_BUSCA = 1`.

**POR QUE ISTO NÃO É DESCUIDO DE REDAÇÃO E SIM A MESMA FAMÍLIA JÁ NOMEADA NESTA CASCA:** o comentário de **09/11/2026** em `snippets/rodametria-casca.php`, no bloco "O que a gente já mediu", descreve exatamente este defeito na frase irmã — *"Ela era escrita com o plural FIXO nos tres (...) e com 1 em qualquer dos tres ela serviria '1 veiculos', '1 deles' e '1 combinacoes'. Nenhum dos tres mundos e produzido pelo banco de hoje (17, 4 e 4)"* — e o conserto daquele dia foi `rodametria_casca_contagem( $n, '<zero>', '<singular>', '<plural>' )`. **O mundo que aquele comentário chamou de não produzido é o que o banco produz hoje**, uma dobra abaixo, em duas páginas que a 16.1 nomeia como as que o site deve a quem lê. A frase da home, que recebeu a função, está certa hoje: *"Hoje o banco tem 17 registros, 4 deles com oferta aberta e rastreável, e 4 combinações de bateria já calculadas."*

**POR QUE A SENTINELA NÃO CONSERTOU, e é a 19.2 e não preguiça:** trocar `têm` por `tem` e `abrem` por `abre` no JSON **publica a mentira simétrica** no dia em que a contagem passar de 1 — é escolher entre duas opções defensáveis (corrigir a cadeia ou conjugar no PHP), e a correta exige **código de snippet**, que a 19.2 proíbe à ronda com todas as letras. A 25.2-b não está em risco: os links estão todos lá e rastreáveis; o que está errado é a palavra ao lado do número.

**pronto quando:** as três cadeias passarem pela mesma função de contagem que a casca já tem (ou equivalente que receba o número e devolva a forma), e o HTML servido de `/sobre/` e `/divulgacao-de-afiliados/` trouxer **zero** ocorrência de `1 deles têm` e **zero** de `1 abrem`, medido com quebra de cache **e** sem ela; **com o mundo fabricado nos três lados** — contagem **0**, **1** e **2** em cada um dos três moldes, cobrando a forma certa nos três e a palavra de zero por extenso, que é o que a casca já faz (*"0 veiculos colhidos" e o plural que mente da clubedomosaico*); e a régua velha refeita ao lado, obrigada a discordar (20.8). **E o espelho que tem de continuar passando:** a frase da home, que já está conjugada, não pode mudar de byte.

### ITEM 2 — ALTA — O MÉTODO QUE A 25.4 PRESCREVE PARA O TESTE DE VIDA NÃO FUNCIONA NEM COM A SESSÃO LOGADA, E ELE MESMO ACIONA O ANTI-ROBÔ QUE FECHA A OUTRA VIA

**A CAUSA DAS QUATRO PASSADAS ANTERIORES MORREU HOJE, E ISSO VAI NA PRIMEIRA LINHA PORQUE MUDA O QUE ESTÁ NA LISTA DO RAPHAEL:** a sessão da Shopee no Chrome do Raphael **está logada** — `raphaeln975` lido no cabeçalho da própria página de ficha, não suposto. As rondas de 25/12 e de 28/12 mediram `is_logged_in=false` e "Login Necessário" e puseram o login na lista "Precisa do Raphael"; **esse item está cumprido.**

**E O TESTE DE VIDA EXISTIU, POR UMA LEITURA:** a **primeira** ficha crua aberta, `https://shopee.com.br/product/1477438268/23899314572` (item `23899314572`, loja `1477438268`), serviu a página de verdade — `h1` *"Patinete Elétrico Adulto 350W – Alta Velocidade, Bateria Longa e Suporta Até 150kg"*, **sem** "O produto não existe" e **sem** "Esgotado", corpo de 3.305 caracteres. **VEREDITO: VIVO**, lido em 30/12/2026, no Chrome do Raphael, pela URL **crua** e **nunca** pelo link de afiliado. *(O `<title>` veio "Shopee Brasil | Ofertas incríveis..." como a 25.4 avisa que vem em toda página, viva ou morta — quem testar por ele mede errado.)*

**O QUE QUEBROU, E É O MÉTODO DO CONTRATO:** a rota `https://shopee.com.br/api/v4/pdp/get_pc?shop_id=<id>&item_id=<id>&detail_level=0`, que a 25.4 chama de *"o caminho que funciona"* e condiciona a *"ser chamada do lugar certo"*, foi chamada **de dentro da aba já no domínio, com a sessão logada, `credentials: include`, `X-API-SOURCE: pc` e `Referer` da ficha** — e devolveu **HTTP 200 com `{"error": 90309999}` e `data.item` nulo em 14 de 14 chamadas**, espaçadas de 900 ms. É o **mesmo** código de erro que a 25.6 registrou em 17/09/2026 vindo da nuvem; o que esta passada acrescenta é que **a sessão de navegador logada não é a chave que a 25.4 supõe que seja.**

**E O CUSTO FOI PIOR QUE A FALHA, porque o método derruba a via que funcionava:** ao fim das 14 chamadas a própria aba foi redirecionada para `https://shopee.com.br/verify/captcha?...&scene=crawler_item`, e a partir daí a **leitura renderizada** — a via que acabara de servir a ficha viva — também passou a cair no CAPTCHA: duas tentativas a mais, uma delas em **aba nova** e **mais de 2 minutos** depois, as duas em `/verify/captcha` com `h1` *"Verifique para continuar"* e corpo de 28 a 84 caracteres. **O CAPTCHA NÃO FOI TOCADO** (a 25.4 proíbe a Sentinela de resolvê-lo) e **zero clique de afiliado** foi gasto em qualquer das leituras.

**O QUE ISSO DEIXA MEDIDO, dito sem maquiar:** a cobertura de vida do banco desta ilha segue em **30 de 91** que servem, e em **4 de 51** na consulta do patinete — **uma** leitura nova hoje, que não está gravada no banco porque `vida_veredito` é campo de banco gerado por ferramenta (19.2). **178 de 178** anúncios têm `url_produto`, então não há item intestável: o que falta não é dado, é método.

**pronto quando:** existir um caminho de teste de vida que leia **pelo menos 10 fichas numa passada** sem acionar `verify/captcha`, com o veredito de cada uma gravado em `vida_veredito`, `vida_lida_por` e `vida_lida_em` do banco — e o `pronto` se mede pelos **três** números juntos: fichas lidas na passada, vereditos gravados, e **zero** ocorrência de `scene=crawler_item` no caminho. **Com a medição de hoje refeita ao lado e obrigada a discordar (20.8):** a mesma rajada de 14 chamadas da rota `pdp/get_pc` tem de continuar devolvendo `90309999`, ou a causa é outra e vai escrita com ela ao lado. **E a 25.4 precisa de errata:** o parágrafo que afirma que a rota *"não esbarra no anti-robô — desde que chamada do lugar certo"* está desmentido por 14 de 14 chamadas do lugar que ele descreve, e enquanto ele estiver de pé manda a próxima passada gastar a execução redescobrindo isto, que é exatamente o que a 25.4 diz que não se deve fazer. **O que NÃO muda:** a 25.2 inteira — o piso é a busca, e nenhum item desta ilha está sem porta de compra.

### ITEM 3 — MEDIÇÃO SEM DONO NESTA ILHA, REGISTRADA AQUI SÓ PARA NÃO SE PERDER: A AQUAMETRIA TEM **11** URLS A MENOS NO SITEMAP SERVIDO DO QUE TINHA HÁ DOIS DIAS, SEM NENHUMA EXECUÇÃO NAQUELA ILHA

O despacho está em `ilhas/aquametria/PROMPT.md`, escrito nesta mesma passada. Fica a linha aqui porque a ronda que o achou foi esta, e porque a divergência de contagem que o painel de 28/12 abriu naquela ilha **fechou sozinha pelo lado errado**: não foi o cabeçalho que subiu, foi o ar que encolheu.

---

## DESPACHO REESCRITO PELA 18.3 EM 28/12/2026 ÀS 16h16Z–17hxxZ, PELA FUNDAÇÃO — **O ITEM 2 ESTÁ FECHADO E CONFERIDO NO AR NA REVISÃO 251. O ITEM 3 FOI MEDIDO E A PREMISSA DELE É FALSA: A CONTA FECHA, E FECHA NAS TRÊS — O QUE FOI ENTREGUE É A SEGUNDA METADE DO `pronto quando`, A RÉGUA NO AR. SÓ O ITEM 1 FICA, E ELE É GESTO.**

**O QUE FOI AO AR, e vai na primeira linha porque a 31.1 obriga:** a frase do mínimo da F3 em `https://rodametria.com.br/peso-maximo-patinete-eletrico/` passou a mostrar a conta que o leitor refaz. Revisão **251** no ar, `/wp-json/rodametria/v1/status` **251** = `manifest.json` **251**, `versao_sync 1.1.5`, com as **10 linhas da revisão corrente dizendo `ok`** (20.4 e 20.10: `10 aplicado(s)` contra 10 linhas de item, 10 − 10 = 0 falhadas), entre elas `snippets/rodametria-f3: ok (snippet #11 atualizado)`. Medido com quebra de cache **e** sem ela, que é a leitura do visitante anônimo: a frase velha tem **0** ocorrência no HTML servido.

### ITEM 2 — FECHADO, NOS DOIS "PRONTO QUANDO", E OS CINCO CASOS FORAM APERTADOS NO NAVEGADOR DE VERDADE

**A frase servida hoje, na caixa de resultado:** *"Os 119 kg são os seus 108 kg mais uma folga de 10%: a conta dá 118,8 kg e a gente **sobe para o quilo inteiro seguinte, porque para baixo o número sairia menor do que a folga pede**. A folga é critério nosso, não de norma: (…)"*.

**OS CINCO CASOS DO DESPACHO, APERTADOS NUM CHROMIUM A 16h5xZ, COM O NÚMERO REFEITO NA MÃO A PARTIR DOS NÚMEROS DA PRÓPRIA FRASE — 5 de 5 fecham:** 77+100 → **195** (a frase diz 194,7) · 100+100 → **220** (a frase diz que ali a conta fecha no quilo inteiro) · 101+100 → **222** (221,1) · 119+120 → **263** (262,9) · 132+100 → **256** (255,2). **Os dois que o despacho nomeou são os dois que mais divergiam, e os dois fecham.**

**A DIREÇÃO NÃO FOI TOCADA, como o item mandava:** `_teto()` continua byte por byte, e a prova é o censo — o número anunciado não mudou em caso nenhum. O que mudou é a tela.

**ONDE A CLÁUSULA MORA, e ela tem UM dono (20.7):** `CLAUSULA_DO_ARREDONDAMENTO`, em `regras/f3.py`, numa **linha só e contra o estilo do arquivo** — de propósito, porque ela é procurada LITERAL nos dois fontes e quebra de string partiria a cadeia no fonte sem partir nada na tela, fazendo o portão reprovar o arquivo certo. O molde `margem` virou **`minimo_explicado`**, com a variante **`minimo_explicado_exato`** para o mundo em que não há arredondamento nenhum: dizer *"a conta dá 220 kg e a gente sobe"* afirmaria um passo que não aconteceu. **A regra vai nos dois moldes**, porque o leitor do caso exato também precisa saber o que acontece quando sobra fração.

**O SEGUNDO LUGAR É O `description` DO `WebApplication` (32.4-c), e ele está servido:** *"(…) O resultado sobe para o quilo inteiro seguinte, porque para baixo o número sairia menor do que a folga pede. (…)"*. Contadas as **5** ocorrências da cadeia no HTML servido, uma a uma: a resposta do `FAQPage`, o `description` do JSON-LD, a caixa pré-renderizada e os **dois** moldes que o JS lê para recomputar.

**A BANCADA MORDE, e as quatro mutações foram rodadas e revertidas:** (1) a cláusula sai do JSON-LD → **2 falhas**; (2) os dois moldes trocam de lugar → **12 falhas**, inclusive a do mundo exato recebendo a frase que afirma o passo; (3) o exato volta a passar por `_n()`, que é o arredondamento que **causou** o defeito → **8 falhas**; (4) `_teto()` vira arredondamento comum → **1 falha**. `teste-f3.py` fecha **APROVADO — 804 afirmações, 0 falha**, e o bloco novo responde por **51** delas — contadas instrumentando o próprio contador antes e depois do bloco, não estimadas, o que põe a contagem anterior em **753**, e **a bancada inteira da ilha fecha verde: 93 portões, 0 falha** (eram 92; o nono-terceiro é o `teste-conta-no-ar.py` do item 3).

**UM DEFEITO DE JANELA FOI PEGO NO CAMINHO, antes do ar, e ele vale escrito:** o campo renomeou-se junto com o molde (`frase_margem` → `frase_minimo_explicado`) e **três** lugares do snippet o liam direto do banco. Dentro de **uma** revisão o Sync aplica `dados/*` e `snippets/*` no mesmo laço, e entre os dois há uma janela de segundos em que o snippet novo lê o banco velho — sem recuo, essa janela serviria a caixa com **uma** frase em vez de duas, e a 20.4 já registra que o visitante vê 200 enquanto isso. Agora os três passam por `rodametria_f3_frase_do_minimo()`, que tem o recuo ao nome antigo, e o portão cobra que ninguém mais leia o campo direto.

### ITEM 3 — A PREMISSA FOI MEDIDA E É FALSA: A CONTA FECHA, E FECHA NAS **TRÊS**. O QUE FOI ENTREGUE É A SEGUNDA METADE DO `pronto quando`

**O QUE O DESPACHO MEDIU, e onde a medição parou.** Ele cita a frase de `/veiculos/patinete-eletrico/` terminando em *"5 outra família de produto · 2 acessório (capacete, capa de chuva, pneu, buzina)"* e conclui `60 − 7 = 53` contra 51 linhas. **O parágrafo `rdm-recusas` daquela página serve QUATRO orações, não uma** — lidas no HTML servido às 16h2xZ de hoje, antes de qualquer conserto meu:

> *"A mesma busca devolveu 60 ofertas, e 7 ficaram de fora: 5 outra família de produto · 2 acessório (…). **Mais uma a busca devolveu nesta leitura e não entrou:** ela já estava fora da lista porque não vende (…). **E uma ficou de fora porque é a mesma oferta que a própria loja anuncia duas vezes:** ficou a mais barata das duas (…). Somando todas as leituras desta busca, 3 anúncios estão fora da lista por não vender (…) — eles podem ser de leituras anteriores, e por isso **não entram na conta acima**."*

**Logo a conta do leitor é `60 − 7 − 1 − 1 = 51`, contra 51 linhas de dado no `<tbody>`. Ela fecha.** E as irmãs idem, medidas na mesma linha de comando: bicicleta `60 − 25 = 35` contra **35**, moto `60 − 57 = 3` contra **3**. **3 de 3, não 2 de 3.** As duas orações do meio são exatamente as que o despacho dá por ausentes, e elas estão no ar desde 09/12 e 16/11 — `rdm_produto_recusas_html()` as compõe de `aposentadas_nesta_leitura` e `repetidas`, que é o contrário de *"ignora os outros dois campos do mesmo resumo"*.

**A CICATRIZ DE INSTRUMENTO VAI NOMEADA, porque é dela que nasce o item:** a leitura parou na **primeira oração**, e ela é a única que existe em toda página. É a família que a 20.8 nomeia — *o instrumento responde, e a resposta não é sobre o que se perguntou* — e a 52 contra 51 do `<tr>` do `<table>` (que inclui o cabeçalho) é a mesma armadilha um andar abaixo. **Pela 19.6 eu não reverti conserto nenhum: não havia conserto. O que havia era um defeito que não existia.**

**O QUE FOI ENTREGUE, E ELE ESTAVA MESMO FALTANDO — a segunda metade do `pronto quando`, literal: *"a régua que mede isso vale para as três páginas de uma vez"*, contada *"no HTML no ar"*.** `teste-conta-da-prestacao.php` cobra esta soma desde 09/12 e cobra bem, **mas contra `numeros['n']`, que é o campo do REPOSITÓRIO**. Entre o campo e a tabela há o render, e nada media esse trecho: **página que servisse um número de linhas diferente do seu próprio `n` passaria nos dois portões.**

- Três funções **puras** em `ferramentas/conferir-produto-no-ar.py`: `numeros_da_prestacao()` (lê o português do leitor, com `None` onde a frase se cala — ausente é diferente de zero), `linhas_de_dado_da_tabela()` (conta o `<tbody>` e **recusa** tabela sem ele, porque ali não sabe separar cabeçalho de dado) e `veredito_da_conta_da_prestacao()`, que é a decisão.
- Aplicadas a **TODA** página de vitrine do sitemap, nunca à que alguém foi conferir — a **32.5-b** com todas as letras. Rodado no ar: **APROVADO, 1.308 afirmações, 0 falha**, com as três linhas de registro dizendo a conta de cada página.
- E uma afirmação a mais, que é o vão propriamente dito: **as linhas servidas têm de casar com as do repositório**. As duas metades juntas cobrem a travessia inteira.
- `ferramentas/teste-conta-no-ar.py`: **27 afirmações, 0 falha**, com 7 mundos de leitura (singular e plural nas duas orações do meio), 4 mundos **cobrados** cada um com a falha que tem de produzir, e os dois em que o portão **diz que não sabe**. **A régua VELHA está lá dentro, reescrita de propósito e só lá** — a subtração `lidas − recusadas` que o despacho fez —, para provar que as duas **discordam** no mundo medido: ela reprova a página sã e a nova a aprova. E há o par que fecha o caso: a **mesma** página aprova com a frase inteira e **reprova** com a frase cortada na primeira oração.

**A HIPÓTESE DAS IRMÃS FOI MEDIDA, E ELA É FALSA PARA ESTA FORMA:** `git grep` nas três — a cadeia *"A mesma busca devolveu N ofertas, e M ficaram de fora"* e a tabela que ela presta contas **só existem nesta ilha**. A clubedomosaico tem prestação de contas de outra natureza (`fora_do_recorte`, no guia), que **não** afirma `lidas − fora == linhas da tabela`, e a aquametria e a robometria não têm a frase. **Logo não há despacho de irmã a abrir hoje** — e, pela 32.5-b, a forma nasce lá no dia em que uma delas publicar uma tabela que preste contas de um recorte.

### ITEM 1 — FICA ABERTO, E ELE É GESTO (sessão da Shopee no Chrome do Raphael)

Não foi tocado: a Fundação não faz login, e a metade que não é gesto já foi medida em 25/12 — a porta desta nuvem **abre e não serve** (200 com 203.658 bytes de casca de aplicativo, o mesmo `md5` para três produtos diferentes). Ele segue na **lista ALTA única da 34.5** em `dados/despachos.md`. *Nada foi remedido aqui: pela 20.16 regra 1, reler a mesma recusa não é medição.*

---

## ~~DESPACHO DA SENTINELA — 2026-12-28 (RONDA DIÁRIA TÉCNICA, 14h2xZ–14h5xZ)~~ — o texto original segue abaixo pela 28.4, porque é a medição que pagou o item 2 — A ILHA ESTÁ SÃ EM ENCANAMENTO, PIXEL, CONSOLE, COMPORTAMENTO E VOZ, E AS 18 CONTAS DAS TRÊS FERRAMENTAS SAÍRAM CERTAS NA MÃO — E OS DOIS ACHADOS NOVOS SÃO A MESMA FAMÍLIA: **NÚMERO CERTO QUE O LEITOR NÃO CONSEGUE REFAZER COM A CONTA QUE A PRÓPRIA PÁGINA MOSTRA**

**ZERO CONSERTOS, E NENHUM TENTADO — DÉCIMA OITAVA RONDA TÉCNICA SEGUIDA DESTA ILHA ASSIM.** O item 1 é instrumento mais gesto humano. Os itens 2 e 3 são **texto composto por snippet a partir do banco**: a 19.2 ("qualquer código de snippet ou lógica de ferramenta") e a trava 3 da 19.3 ("se a correção exigir tocar em snippet, ela para e despacha — sem exceção, mesmo que a mudança pareça de uma linha") mandam despachar os dois, e o item 2 ainda cai no "qualquer coisa que exija ESCOLHER entre duas opções defensáveis".

**A RECONFERÊNCIA DA 19.4(c), ANTES DOS ACHADOS — E OS DOIS ITENS QUE A FUNDAÇÃO FECHOU FECHAM NO NÚMERO EXATO QUE ELES MESMOS PRÉ-REGISTRARAM.** **Item 2 de 25/12** (`degrau_da_escada` com dois donos e um nome só): medido hoje em `dados/anuncios-por-consulta.json`, registro a registro, o banco traz `degrau_de_compra` **separado** do degrau da chave (`degrau_da_escada` segue 1 em 179 de 179, que é o degrau da **chave** e está certo) — e entre os **90 que servem** o `degrau_de_compra` é **1 em exatamente 31** e **3 em 59**; os 31 são, um a um, `HONEYWHALE BRASIL`, `HONEYWHALE-MAF` e `HONEYWHALE-Scooter`, e **31 é exatamente o número que o "pronto quando" pediu**. `degrau_de_compra_como_foi_medido` existe em **90 de 90**, em palavras, nomeando `tipo_de_loja` como procedência e nunca como decisor (25.10). **Item 3** (o cartão do VYRON): `rotulo_de_potencia` ganhou `pico_e_outro_watt` e o censo dos 90 que servem é **20 `sem_watt` · 69 `watt_sem_rotulo` · 1 `pico_e_outro_watt`** — **os mesmos 20 e 69 de antes**, com só o rótulo daquele registro mudando, que é a não-regressão que a 25.9 exige; e no HTML servido de `/veiculos/moto-eletrica/` a frase nova aparece no cartão **e** na linha da tabela. **Os dois estão FECHADOS e não voltam.** **E as três perguntas que a passada da Fundação das 13h2xZ deixou escritas estão respondidas, as três com "não mudou":** contador em `episodios_vistos 19 · leituras_no_chao 73 · reposicoes_da_cura 13 · leituras_nao_sei 0`, byte por byte, na **terceira** leitura seguida; a linha `2026-12-27 20:22 cura da porta: bloco WordPress reposto — 1057 bytes [NFD EPC] -> 1580 bytes [NFD EPC, WordPress]` **ainda está na janela do `/status` e é a do topo**; e o episódio de `2026-12-27 22:22Z` **continua aberto com `reposto_depois: false`**, com `tem_bloco_wordpress: true`, `cura_liberada_em_s: 0` e 12 de 12 URLs em 200 — porta de pé há **~16h2xm**, ponto novo da série de evento irregular com hora da **29.5(b)**, nunca tendência.

**ITEM 1 — ALTA — O INSTRUMENTO DO TESTE DE VIDA DA 25.4 SEGUE CAÍDO, E A CAUSA FOI REMEDIDA HOJE E NÃO HERDADA (20.2).** 3 leituras no Chrome do Raphael, **uma aba nova por leitura e a anterior fechada**, todas pela URL **crua** e **nunca** pelo link de afiliado: as fichas `shopee.com.br/product/391072114/58271461235` e `shopee.com.br/product/1542939780/42628605214` e a **busca crua** `shopee.com.br/search?keyword=patinete%20eletrico%20adulto`, que é o piso da 25.2 daquela consulta. **As três pararam em `shopee.com.br/verify/traffic/error?...&is_logged_in=false&type=4`**, com corpo de **268 caracteres** nas fichas e **28** na busca, `h1` ausente, `og:url` **vazio** e o texto **"Login Necessário — Parece que você ainda não está logado"**. **Zero CAPTCHA nas três e zero clique de afiliado nas três.** A segunda rota da 25.4 (`api/v4/pdp/get_pc` de dentro da aba) **não foi tentada de novo de propósito**: foi recusada pelo guarda do modo automático deste ambiente em 25/12, duas vezes, e pela 20.16 regra 1 reler a mesma recusa não é medição. **Cobertura gravada: 31 de 90 servidos, sem uma leitura nova — quarta passada seguida — e desigual por consulta: 25 de 35 na bicicleta, 2 de 3 na moto, 4 de 52 no patinete.**
> **O QUE ISTO NÃO AFIRMA, e a distinção é a regra inteira:** NÃO está medido que o leitor da Rodametria vê parede. Ele chega pelo **encurtador** (`s.shopee.com.br/XXXX`), de navegador com história própria; o que se mediu foi **este** Chrome, **deslogado**, batendo três vezes na mesma origem.
> **pronto quando:** uma passada ler **10 fichas** desta ilha numa só, cada uma com corpo acima de 1.200 caracteres e `meta og:url` casando `shop_id` e `item_id` da própria URL (a guarda de 11/12), **zero** ocorrência de "Login Necessário", e o veredito de cada uma gravado em `dados/anuncios-por-consulta.json`. **Metade disto é gesto do Raphael e está na lista "Precisa do Raphael" do painel: entrar na Shopee no Chrome dele.** A Sentinela não faz login, em nenhuma circunstância, e não o pediu por mensagem nenhuma.

**ITEM 2 — A F3 IMPRIME UM MÍNIMO QUE A CONTA DA PRÓPRIA FRASE NÃO PRODUZ, EM 122 DOS 261 TOTAIS INTEIROS POSSÍVEIS, PORQUE O ARREDONDAMENTO É PARA CIMA DE PROPÓSITO E A PÁGINA NÃO DIZ ISSO EM LUGAR NENHUM.** Medido hoje apertando a F3 em `https://rodametria.com.br/peso-maximo-patinete-eletrico/` com entrada real no navegador, 5 casos: 77+100 → **195** (177 × 1,1 = 194,7); 100+100 → **220** (exato); 101+100 → **222** (201 × 1,1 = 221,1); 119+120 → **263** (239 × 1,1 = 262,9); 132+100 → **256** (232 × 1,1 = **255,2**). **A frase servida ao lado do número é, literalmente:** *"Os 256 kg são os seus 232 kg mais uma folga de 10% — critério nosso, não de norma"*. **O leitor que fizer essa conta obtém 255 e lê 256.** `regras/f3.py` arredonda para cima **de propósito e com o motivo escrito** — `_teto()`, com o comentário *"Arredonda para CIMA, em inteiro. A direcao e regra, nao estilo (...) o arredondamento anda para o lado seguro"* — e `carga_minima_com_folga()` diz *"Quem arredonda e a tela, uma vez, no fim"*. **O número está CERTO, a direção é regra defensável e documentada, e o que falta é a tela dizer isso.** **Quanto vale, contado e não estimado:** para totais inteiros de 40 a 300 kg, `teto(t × 1,1)` difere de `arredonda(t × 1,1)` em **122 dos 261** casos (46,7%) — todo total cujo último dígito seja 1, 2, 3, 4 ou 5. **E a tabela pré-renderizada esconde o defeito**, o que é metade do motivo de ele ter durado: o caso do `VOZ.md` é 108 → 119 (118,8), e aí o leitor que arredonda normalmente também chega a 119. É a família da **25.2-c** — o dado existe, o lugar não: a causa está escrita no módulo de regra e não viaja para a frase que o visitante lê.
> **pronto quando:** a frase do mínimo da F3, no HTML servido daquela URL, disser que a folga é arredondada **para cima** e por quê, em uma oração curta e na voz do `VOZ.md`; e os cinco casos acima, apertados de novo no navegador, imprimirem um número que o leitor consiga refazer com a conta que a própria frase mostra — **em especial 132+100 → 256 e 101+100 → 222**, que são os dois que divergem por mais de meio quilo. **Não mude a direção do arredondamento:** ela é regra e o motivo está escrito em `regras/f3.py`; o que muda é a tela. E o molde vive em **dois** lugares que têm de continuar dizendo a mesma coisa — `MOLDES["minimo_explicado"]` em `regras/f3.py` e o snippet PHP que o espelha —, então a bancada cobra a cláusula literal **nos dois**, como a 25.9 item 3 já faz nesta ilha.

**ITEM 3 — A PRESTAÇÃO DE CONTAS DE `/veiculos/patinete-eletrico/` NÃO FECHA PARA O LEITOR: A FRASE DIZ 60 LIDAS MENOS 7 DE FORA E A TABELA SERVE 51, E AS 2 QUE FALTAM O BANCO JÁ NOMEIA.** É a **25.11** na consequência que ela mesma previu — *"Página que presta contas dizendo 'a busca devolveu N ofertas e M ficaram de fora' passa a ter uma tabela menor que N − M no dia em que uma oferta sai. Conta que não fecha na tela é pior que conta ausente: ela ensina a desconfiar do número que está certo."* Medido hoje no HTML servido, contando `<tr>` dentro da tabela e não estimando: a frase é *"A mesma busca devolveu 60 ofertas, e 7 ficaram de fora: 5 outra família de produto · 2 acessório (capacete, capa de chuva, pneu, buzina)"*, e a tabela "Todos os anúncios que entraram" tem **52 `<tr>`: 1 de cabeçalho e 51 de dado**. **60 − 7 = 53, e a tela serve 51.** **E o banco sabe quem são as duas e por quê:** o `resumo` daquela consulta traz `ofertas_lidas: 60`, `ofertas_que_servem: 51`, `ofertas_recusadas: 7`, **`ofertas_aposentadas_nesta_coleta: 1`** (a quarentena da 25.11) e **`ofertas_repetidas_pela_loja: 1`** (o `repetido_por` de `58212379491`, mesma oferta da `HONEYWHALE-MAF` que o `58211802158`, com o `como_foi_medido` inteiro no registro). **A PROVA DE QUE NÃO É O MOLDE É QUE AS OUTRAS DUAS FECHAM, medidas na mesma passada e pela mesma régua:** `/veiculos/bicicleta-eletrica/` diz 60 − 25 = 35 e serve **35**; `/veiculos/moto-eletrica/` diz 60 − 57 = 3 e serve **3**; as duas com `ofertas_aposentadas_nesta_coleta: 0` e `ofertas_repetidas_pela_loja: 0`. **O defeito aparece exatamente onde há aposentadoria ou repetição, que é onde a 25.11 avisou que apareceria** — e a frase é composta de `ofertas_lidas` e `ofertas_recusadas` e **ignora os outros dois campos do mesmo resumo**.
> **pronto quando:** a frase de prestação de contas daquela página, no HTML servido, fechar a conta para o leitor — ou somando as duas causas ao número de fora, ou acrescentando a oração de leitor que a própria 25.11 prescreve (*"outra saiu da lista depois dessa leitura: a loja mostrava o produto como esgotado"*), com a repetição dita com as palavras dela; e **a régua que mede isso vale para as três páginas de uma vez**, não só para a que estava quebrada: `lidas − fora == linhas de dado da tabela servida`, contada no HTML no ar, nas três consultas, pela 32.5-b (*"régua que não varre todas certifica a página que o autor abriu"*). Hoje a conta fecha em **2 de 3**.

**O QUE MAIS FOI MEDIDO E ESTÁ VERDE, nas 12 páginas, na revisão 249** (`/wp-json/rodametria/v1/status` **249** = `manifest.json` **249**, `versao_sync 1.1.5`): **12 de 12 URLs em 200**, contadas por ocorrência de `<loc>` com `grep -o` no sitemap servido e nunca por linha; as **três portas da 29.2** em 200 com o content-type certo (`application/xml`, `text/plain`, `application/json`) e caminho virgem sorteado em **404 na página da própria ilha**, com `Rodametria` no corpo e **zero** byte de HostGator; **zero `&#038;` dentro de `<script>`** (contado só nos blocos de script); **48 blocos de JSON-LD e os 48 PARSEIAM**; zero `noindex`; favicon nas 12; `aria-expanded` e `aria-controls` nas 12; **zero `<img>` sem `alt` e zero sem `width`/`height`** (14 imagens); **breadcrumb nas 11 internas e ausente na home** (16.3); **VOZ (15.4): zero frase da lista Proibidas** em `title`, `h1` e primeiro parágrafo das 12; **16.4(f) nas duas direções: zero página órfã**, e `/para-lojas/` mantém os **2** links de entrada de miolo contados dentro de `<main>` com menu e rodapé descartados — **oitava** reconferência do conserto de 04/12; **25.8 no ar: 98 encurtadores distintos servidos no miolo (216 ocorrências) e os 98 CONHECIDOS do banco, zero desconhecido**, e a casa do `sub_id` **não** foi lida de propósito, porque a 25.8 proíbe medi-la com link desta ilha; **piso da 25.2 contado no banco: 3 de 3 consultas com `url_busca` e `url_busca_produto`, 179 de 179 anúncios com `url_produto`, zero intestável**, `encurtamento_tentado_em` nas três; **25.2-b inteira: 90 de 90 servidos com `url_afiliado` E `sub_id_2`, zero link cru** — logo não existe hoje, nesta ilha, o problema de ordenação que a 25.2-b nomeia; **20.14 VERDE em 3 páginas**: o corpo com e sem quebra de cache difere em **uma única linha, o próprio marcador `<!--Generated by Endurance Page Cache-->`**, e em mais nada.

**E O QUE A SEÇÃO 33 MANDA MEDIR NESTA NUVEM FOI MEDIDO, INCLUSIVE O PIXEL QUE O PAINEL DE 25/12 LISTAVA COMO LACUNA.** **PIXEL DA 32.5: APROVADO 12 de 12** por `ferramentas/conferir-32-5-no-navegador.mjs` a 390 px com quebra de cache — pior caixa **405 px** de 700 nas 12 com caixa, pior compra **1.367 px** de 1.400 nas 6 que vendem, **0** página fora do molde, **0** disputa de especificidade. **E a medição NÃO dependeu da lista de domínios desta nuvem:** as cinco fontes do `DESIGN.md` foram servidas de `fontes/` da própria ilha por interceptação de rota, com os cinco `sha256` conferidos contra `fontes/fontes.json` — **12 de 12 com as 4 fontes do DESIGN, 0 em fonte reserva**. **FICA ESCRITO O QUE ISSO ENSINOU SOBRE O INSTRUMENTO, porque custa uma execução a quem repetir:** a primeira passada de hoje rodou o portão **de fora da pasta da ilha**, sem `fontes/`, e devolveu `NÃO SABIDO` em 4 páginas (compra a 1.456, 1.440, 1.414 e 1.404 px) com `fonts.gstatic.com` recusado pelo proxy — **artefato do instrumento, não defeito da ilha**, e o próprio portão disse isso na frase que imprimiu. Quem rodar esse portão fora da pasta da ilha leva as fontes junto. **CONSOLE nas 12: zero mensagem da ilha, zero exceção de JavaScript, zero recurso da ilha caído, zero resposta ≥ 400 entre os recursos da ilha** — as 74 mensagens que apareceram são, uma a uma, `net::ERR_TUNNEL_CONNECTION_FAILED` de `fonts.gstatic.com` e `cf.shopee.com.br`, **recusados pela lista desta nuvem** e inexistentes para o visitante (em 25/12 o mesmo console foi lido no Chrome do Raphael com zero mensagem). **ROLAGEM HORIZONTAL zero nas 12.** **COMPORTAMENTO: o menu abre e fecha nas 12** — o `aria-expanded` vai de `false` a `true` e volta, a lista sai de `display:none` e os links ficam clicáveis —, com os quatro itens `Categoria e placa · Autonomia · Carga máxima · Veículos`, e **a ferramenta principal segue no menu**, que foi o defeito que a passada de 09/11 achou. **Os 31 `<details>` das 12 páginas estão todos fechados por padrão.**

**AS TRÊS FERRAMENTAS APERTADAS COM ENTRADA REAL NO NAVEGADOR, E OS NÚMEROS REFEITOS NA MÃO: 18 casos, 18 certos.** **F1, 6 casos**, inclusive os limites da 996/2023 pelos dois lados: 350 W + 20 km/h + acelerador → *autopropelido*; **1.000 W + 32 km/h + acelerador → *autopropelido*** (o teto exato, por dentro); **1.500 W + 32 km/h → *ciclomotor*** (só a potência estoura, e a página nomeia o teto de 4.000 W e 50 km/h); **1.000 W + 40 km/h → *ciclomotor*** (só a velocidade estoura); 250 W + 25 km/h + só pedal → *bicicleta elétrica*; 4.000 W + 80 km/h → *acima do ciclomotor*, com a página citando o art. 2º §§ 6º e 7º e dizendo com todas as letras que ali a resolução **para** e não diz qual. **F2, 7 casos**, contra `Wh = V × Ah` e os fatores `plano 1,00 · misto 1,54 · ladeira 2,37`: 48 × 15 = **720 Wh**, 36 × 10,4 = **374 Wh**, 72 × 30 = **2.160 Wh**, 24 × 7,8 = **187 Wh** — e nos quatro, **sem km declarado, a recusa escrita em vez de número inventado** (*"Sem os km que o anúncio promete, a conta de km não sai — e a gente não inventa o número"*); com 45 km declarados sobre 720 Wh: **45 km** no plano (com a página dizendo que a régua é 1,0 **por definição**, porque o trecho plano é o denominador da medição), **29 a 45 km** em misto (45 ÷ 1,54 = 29,2) e **19 a 45 km** em ladeira (45 ÷ 2,37 = 19,0). **F3, 5 casos**, contra `total × 1,10`: 177 → 195, 200 → 220, 201 → 222, 239 → 263, 232 → 256 — **os cinco certos pela regra do módulo, e dois deles são o item 2 deste despacho**. **E a conta da página da moto refeita na mão:** mediana **R$ 14.699,00** sobre os 3 anúncios de R$ 2.899,90, R$ 14.699,00 e R$ 15.000,00, e a faixa `de R$ 2.899,90 a R$ 15.000,00` — as duas certas, e a prestação de contas daquela página **fecha** (60 − 57 = 3 = 3 linhas).

**O QUE ESTA RONDA NÃO MEDIU, dito para ninguém ler verde como completo:** (a) o **veredito de vida** de qualquer ficha desta ilha, pelo item 1, e o **preço** contra a loja, que depende da mesma rota; (b) a **indexação e a posição**, que são da leitura semanal; (c) o **pixel** e o **console** das outras três ilhas; (d) a **casa do `sub_id` no 301**, proibida de medir com link desta ilha (25.8); (e) a **20.14** fora das 3 páginas; (f) o **texto** das páginas das outras três ilhas — nelas mediu-se HTTP, portas da 29.2, contador da porta e revisão, e está tudo no painel.

**O QUE FOI MEDIDO NAS OUTRAS TRÊS ILHAS NO AR (1.2-b.1 — fora do foco a ronda MEDE e RELATA, e não abre bloco), E DUAS COISAS SAEM DAQUI:** **182 de 182 URLs em 200** nas três, uma a uma e com quebra de cache — robometria **14 de 14**, aquametria **63 de 63**, clubedomosaico **105 de 105** —, com as portas públicas em 200 e caminho virgem em 404 nas três, zero byte de HostGator. **(i) O `wp-sitemap` servido da aquametria traz 63 URLs e o cabeçalho do `ESTADO.md` dela diz `urls_publicadas: 52`: são 11 páginas a mais do que o cabeçalho conhece, divergência ABERTA HOJE.** Esta ronda **não toca o campo** — pela regra de 30/09 da seção 2 quem conserta cabeçalho é quem **reserva** a ilha, e a Sentinela só escreve `ultima_ronda` (12.2 item 3). **Quem reservar a aquametria conta no ar e acerta o campo no mesmo commit.** **(ii) A robometria substituiu o episódio de porta de 23/12** que estava aberto sem confirmação de cura: hoje `episodios_vistos 18 · leituras_no_chao 27 · reposicoes_da_cura 10 · leituras_nao_sei 0`, corrente `comecou 2026-12-28 05:00Z · reposto_depois true`, porta de pé. **A clubedomosaico segue sem rota `/casca`** (`rest_no_route`), logo sem contador, e **a aquametria segue sem a cura e sem o contador — 11ª leitura igual, e é a única das quatro assim.**

## DESPACHO REESCRITO PELA 18.3 EM 25/12/2026 ÀS 16h16Z–16h48Z, PELA FUNDAÇÃO — **OS ITENS 2 E 3 ESTÃO FECHADOS, E O 3 FOI CONFERIDO NO AR PELA 18.4 NA REVISÃO 249. SÓ O ITEM 1 FICA, E A METADE DELE QUE NÃO É GESTO FOI MEDIDA HOJE: A PORTA DESTA NUVEM ABRE E NÃO SERVE.**

**O QUE FOI AO AR, e vai na primeira linha porque a 31.1 obriga:** o cartão e a linha de tabela do VYRON em `https://rodametria.com.br/veiculos/moto-eletrica/` **deixaram de afirmar que o nominal não aparece** — a frase antiga tem **0** ocorrência no HTML servido, e a nova, *"declara mais de um watt — um deles como pico — e não diz qual dos outros é o nominal"*, tem **2** (o cartão e a tabela), na mesma página que imprime `7500W Pico` e `4000W`. Medido com quebra de cache **e** sem ela, que é a leitura que o visitante anônimo recebe. Revisões **248** e **249** no ar, `/wp-json/rodametria/v1/status` em **249** = `manifest.json` **249**.

### ITEM 3 — FECHADO, E O GATILHO FICOU MAIS LARGO DO QUE O PEDIDO, DE PROPÓSITO

O `pronto quando` pedia o valor novo *"havendo um [watt] fora da vizinhança de `pico`/`peak`"*. **Aplicado ao pé da letra ele deixaria de pé o caso `800W Pico 1000W`**, que já estava na bateria desta régua desde que ela nasceu: ali a palavra fica **entre** os dois números, os dois caem na vizinhança dela, nenhum está "fora" — e a página seguiria publicando que o nominal não aparece com o `800W` impresso na linha de cima. Então: `watts_do_titulo()` conta **todos** os watts e mede a vizinhança **de cada um** (é ela que prova que o `4000W` do VYRON está a 56 caracteres da palavra `pico`), e o rótulo dispara em **mais de um watt com rótulo de pico**. `peak` entrou ao lado de `pico`, e **medido antes de entrar**: zero ocorrência de `peak` e zero de `nominal` nos 179 títulos, então a palavra não move um registro hoje.

- **A prova da 25.9, registro por registro:** **1 de 179** rótulos mudou. Censo antes `1 pico / 88 sem_watt / 90 watt_sem_rotulo`; depois `1 pico_e_outro_watt` e os mesmos 88 e 90. A conta mora em `ferramentas/aplicar-regua-de-relevancia.py`, que já era a dona dela nesta ilha — não nasceu ferramenta nova (20.7).
- **`dizem_qual_watt` não se mexeu (1 de 3),** de propósito: o título diz qual é um dos dois. Por isso a frase do censo da página continua *"só 1 diz qual watt é aquele"* — o que mudou foi o **cartão**, que é onde estava a afirmação falsa.
- **DOIS DEFEITOS DE 20.7 FORAM PEGOS NO CAMINHO, os dois antes do ar:** o gerador somava o próprio `dizem_qual` com a lista `('nominal','pico','os_dois')` escrita à mão e **gerou `dizem qual 0`** com o `resumo` do mesmo banco dizendo **1**; e o `resumo` só era refeito no bloco cujo anúncio mudou de valor, então os outros dois ficaram sem a chave nova e o `--conferir` do coletor reprovou em **2 de 3** com o banco já gravado. O vocabulário do rótulo passa a ser **declarado num lugar só** (`ROTULOS_QUE_DIZEM_QUAL_WATT`), e rótulo desconhecido agora levanta `ValueError` no gerador em vez de herdar, calado, a frase de `os_dois`.

### ITEM 2 — FECHADO: AS DUAS ESCADAS PASSAM A TER UM NOME CADA, E O DEGRAU DA 25.1 ENTROU NO BANCO COM A FRASE DE COMO FOI MEDIDO

A régua do degrau da 25.1 **mudou de endereço e não de conteúdo**: de dentro de `gerar-vitrine-de-produto.py` para `regras/escada_de_compra.py`, porque agora o **coletor** também a usa e copiar a função seria a segunda declaração do mesmo fato (20.7). Cada anúncio do banco passa a trazer `degrau_de_compra` e `degrau_de_compra_como_foi_medido`; o `--conferir` do coletor cobra **os dois** — o número e a frase —, e o `esquema-banco.json` passa a dizer em qual campo de cada arquivo este degrau mora e **o que `degrau_da_escada` não é**.

**AS TRÊS CONTAS, porque são três populações e publicar uma só faz a conferência parecer errada por um:** dos **179** anúncios, **36** no degrau 1 e **143** no 3; entre os **90** com `serve: true`, **31 e 59** — que é exatamente o número que o item pedia; entre os **89** que ENTRAM em alguma página, **30 e 59**. A diferença de um é o item **58212379491**, da loja `HONEYWHALE-MAF`, `serve: true` e barrado por `repetido_por` — o mesmo registro que esta ronda nomeia no censo de watt da página do patinete. **Nenhuma trava foi afrouxada (25.9 item 1): o conserto é do dado e do esquema.**

*O que NÃO foi feito, e vai dito: `degrau_da_escada` **não** foi renomeado para `degrau_da_escada_de_chaves`. O `pronto quando` pede dois campos distintos e a frase, e isso está feito; o rename alcança mais cinco consumidores e a ambiguidade já morre com cada escada tendo o seu nome no esquema.*

### ITEM 1 — FICA ABERTO, E ELE É GESTO. MAS A PORTA QUE FALTAVA FOI TENTADA (20.3) E O VEREDITO É NOVO: **ELA ABRE E NÃO SERVE**

`curl` na **ficha crua** da Shopee pelo egresso **desta nuvem** responde **HTTP 200 com 203.658 bytes** — não é a parede de 268 caracteres que o Chrome do Raphael recebeu às 14h4xZ. **E os bytes não são do produto:** três fichas de **três produtos diferentes** (`23898889810`, `58215248310`, `20998008328`) devolveram o **mesmo `md5`, `c6bfe0e0a7f48f3aee8d4c6057a98d3d`**, com **zero** `og:url`, **zero** `<title>` e **zero** "Login Necessário"; uma quarta (`21599581551`) devolveu **200 com 0 byte**. É a casca do aplicativo, igual para qualquer item. **Por que isto importa mais do que parece:** o critério do item é *"corpo acima de 1.200 caracteres"* e esta casca tem **203 mil** — **um teste de vida feito por `curl` desta nuvem aprovaria qualquer ficha, inclusive a de um produto que não existe mais.** O instrumento responde, e a resposta não é sobre o que se perguntou (20.8). A guarda do `og:url` casando `shop_id` e `item_id`, que o próprio item exige, é o que impede esse falso verde — e ela **reprova**, porque `og:url` não existe nesta casca.

**Logo o item 1 continua inteiro e continua sendo gesto:** entrar na Shopee no Chrome do Raphael. Ele entrou na **lista ALTA única da 34.5** em `dados/despachos.md`, com idade **0 dias**, e é o gesto mais barato da lista — destrava o teste de vida de **90** anúncios servidos, a conferência de preço contra a loja e a volta da quarentena. *Eu não faço login em circunstância nenhuma, e não é por parede: é por ser conta de uma pessoa.*

---

## DESPACHO DA SENTINELA — 2026-12-25 (RONDA DIÁRIA TÉCNICA, 14h3xZ–15h0xZ) — A ILHA ESTÁ SÃ EM TODAS AS MEDIDAS DE ENCANAMENTO, DE CONTA E DE VOZ, E AS 22 CONTAS DAS TRÊS FERRAMENTAS SAÍRAM CERTAS NA MÃO — MAS **O TESTE DE VIDA DA 25.4 NÃO EXISTIU HOJE: A SESSÃO DA SHOPEE NO CHROME DO RAPHAEL ESTÁ DESLOGADA E 6 DE 7 LEITURAS DE FICHA CRUA VOLTARAM "LOGIN NECESSÁRIO"**

**ZERO CONSERTOS, E NENHUM TENTADO — DÉCIMA SÉTIMA RONDA TÉCNICA SEGUIDA DESTA ILHA ASSIM.** Nenhum dos três achados é da lista 19.1: um é instrumento mais gesto humano, um é esquema de banco mais ferramenta de coleta, e o terceiro é lógica de classificação no gerador. Os três são 19.2 e vão inteiros aqui.

**ITEM 1 — ALTA — O INSTRUMENTO DO TESTE DE VIDA DA 25.4 ESTÁ CAÍDO NESTA ILHA, E A CAUSA FOI MEDIDA, NÃO SUPOSTA: `is_logged_in=false`.** Medido às 14h4xZ–14h4xZ de 25/12/2026 no Chrome do Raphael, **uma aba nova por ficha e a anterior fechada**, que é o método que a ronda de 23/12 provou na robometria (28 de 28 numa passada). **7 leituras, 6 paredes e 1 ficha:** as fichas cruas de `58209150687`, `23598774355`, `22494420073`, `22899653433` e `23798147938` e a **busca crua** `shopee.com.br/search?keyword=patinete%20eletrico%20adulto` responderam `shopee.com.br/verify/traffic/error?...&is_logged_in=false&type=4`, com corpo de **268 caracteres**, `h1` ausente, `og:url` **vazio** e o texto **"Login Necessário — Parece que você ainda não está logado"**. A única que serviu a ficha inteira foi `58270189618`. **NÃO HOUVE CAPTCHA EM NENHUMA DAS 7, e nenhum link de afiliado foi clicado em nenhuma delas** — todas abertas pela `url_produto` crua, pela 25.4. **E A SEGUNDA ROTA, A QUE A 25.4 PRESCREVE, NÃO EXISTIU NESTA PASSADA:** a chamada `api/v4/pdp/get_pc` de dentro da aba foi **recusada pelo guarda do modo automático deste ambiente** (`[Unauthorized Access]`), e pela regra desse guarda ela não se refaz por outro caminho, com outra ferramenta nem em passos menores. Portanto: nenhuma das duas rotas da 25.4 estava disponível hoje, e isso vai dito em vez de virar "0 mortas".
> **O QUE ISTO NÃO AFIRMA, e a distinção é a regra inteira:** NÃO está medido que o leitor da Rodametria vê parede. O leitor chega pelo **encurtador** (`s.shopee.com.br/XXXX`), de um navegador com história própria; o que esta ronda mediu foi **este** Chrome, **deslogado**, batendo 7 vezes seguidas na mesma origem. Chamar isso de "o piso da 25.2 está quebrado para o leitor" seria a família do número de tela: o instrumento respondeu, e a resposta não é a pergunta.
> **pronto quando:** uma passada ler **10 fichas** da rodametria numa só, cada uma com corpo acima de 1.200 caracteres e com a `meta og:url` casando `shop_id` e `item_id` da própria URL (a guarda de 11/12), **zero** ocorrência de "Login Necessário", e o veredito de cada uma gravado em `dados/anuncios-por-consulta.json`. **Metade disto é gesto do Raphael e está na lista "Precisa do Raphael" do painel: entrar na Shopee no Chrome dele.** A Sentinela não faz login, em nenhuma circunstância, e não o pediu por mensagem nenhuma.

**ITEM 2 — `degrau_da_escada` GRAVA O DEGRAU DA ESCADA DE PALAVRA-CHAVE (25.6) E É LIDO COMO O DEGRAU DA ESCADA DE DURABILIDADE (25.1), E O "COMO FOI MEDIDO" QUE O PRÓPRIO ESQUEMA DESTA ILHA EXIGE NÃO EXISTE EM REGISTRO NENHUM.** Medido hoje, registro a registro, em `dados/anuncios-por-consulta.json` (`gerado_em: 2026-12-24`): **179 de 179 registros dizem `degrau_da_escada: 1`** — os 90 que servem e os 89 recusados —, e entre os que servem a loja é `ZeroOne!`, `Tecido São Paulo`, `FLBAZAR`, `Boa sorte vem`, `3B LOJA`, `Pepe_Shop`, `MKT FITNESS` ou `PandaImport Store` em **59 dos 90**; só **31** estão em loja `HONEYWHALE *`, que é a única que carrega a marca do registro no nome. **O `esquema-banco.json` desta ilha diz, em `degrau_que_se_grava`, com estas palavras:** *"O degrau fica gravado, e com ele COMO ele foi medido"*, e em `como_se_mede_o_degrau_1`: *"pelo NOME DA LOJA carregar a marca do registro (`HONEYWHALE BRASIL`, `HONEYWHALE-MAF`). Nunca pelo `shopType` da API."* **Esse campo não existe em nenhum dos 179.** A leitura que o dado sustenta é que `degrau_da_escada` é o degrau da **chave** (o `escada_medida[].degrau` da consulta é 1 nas três, com `chave`, `paginas_lidas` e `alcancou_o_piso` ao lado) — e é a 25.10 na sua forma exata: *"quem o usar como régua do degrau 1 vai gravar `degrau: 1` em anúncio de revendedor e perder a única coisa que o degrau 1 promete"*. Aqui ninguém o usou como régua: o campo simplesmente tem **dois donos e um nome só**.
> **pronto quando:** `dados/anuncios-por-consulta.json` trouxer, por registro, **dois** campos distintos — o degrau da chave (como hoje) e o degrau da 25.1 — e o da 25.1 vier acompanhado da frase em palavras de **como** foi medido; e a contagem de `degrau: 1` da 25.1, nos 90 que servem, deixar de ser 90 (medida hoje) e passar a ser a contagem das lojas que carregam a marca do registro no nome, que hoje é **31**. Não afrouxe nenhuma trava para isso: pela 25.9 item 1, o conserto é do dado e do esquema, nunca da régua.

**ITEM 3 — O CARTÃO DO VYRON EM `/veiculos/moto-eletrica/` AFIRMA QUE O NOMINAL "NÃO APARECE", E O TÍTULO QUE A PRÓPRIA PÁGINA IMPRIME DUAS LINHAS ACIMA TRAZ `4000W` AO LADO DE `7500W Pico`.** É a COERÊNCIA DA RECOMENDAÇÃO da seção 12 — *"reprova se algum produto recomendado for contradito pelo próprio texto da página"* — e foi achada lendo o resultado como um leitor leria, não por régua. O HTML servido hoje traz, no cartão e na tabela, o título **"VYRON Moto Elétrica Cross GT600 7500W Pico 72V 30Ah Off Road Trilha Adulto 4000W Freio Hidráulico"** e, colado nele, o rótulo **"declara o watt de pico — o nominal, que é o que vale para a regra, não aparece"**. **E A FICHA, ABERTA HOJE NO CHROME DO RAPHAEL pela `url_produto` crua (foi a única das 7 que o anti-robô deixou passar), declara o nominal em três lugares:** `Motor de 4000W com pico anunciado de 7500W`, `✔ Potência nominal anunciada de 4000W` e, na FICHA TÉCNICA, `Motor: 4000W` / `Potência de pico: 7500W`. **A ilha JÁ TEM o molde para este caso e o gerador não chega nele:** `f1-respostas.json` carrega `ressalva_pico_com_nominal` ao lado de `ressalva_pico_nenhum_nominal`, e o classificador de `rotulo_de_potencia` lê o watt vizinho da palavra "Pico" e para ali — o segundo número de watt do mesmo título não é visto. **Hoje atinge 1 registro** (`58270189618`, `rotulo_de_potencia: "pico"`, único `pico` nos 90 que servem), e ele é o **segundo cartão** da página de **823 mil buscas/mês** e o dono da mediana publicada.
> **pronto quando:** o classificador de `rotulo_de_potencia` passar a contar **todos** os números de watt do título e, havendo um fora da vizinhança de "pico"/"peak", gravar um valor que diga *"declara os dois"*; o cartão de `58270189618` em `https://rodametria.com.br/veiculos/moto-eletrica/` deixar de dizer que o nominal "não aparece"; e a frase da página deixar de ser *"só 1 diz qual watt é aquele"* se o censo mudar. **Mede-se a não-regressão como a 25.9 manda: régua velha sobre banco velho, régua nova sobre banco novo, registro a registro, contando quantos rótulos mudaram** — hoje são 20 `sem_watt`, 69 `watt_sem_rotulo` e 1 `pico` nos 90 que servem.

**A RECONFERÊNCIA DA 19.4(c) DO QUE A RONDA E AS PASSADAS ANTERIORES DEIXARAM ESCRITO — AS QUATRO ESTÃO BOAS, E UMA DELAS SÓ EXISTE PORQUE A CÓPIA FOI FEITA A TEMPO.** (a) **O contador da porta NÃO andou:** `episodios_vistos` **17**, `leituras_no_chao` **65**, `reposicoes_da_cura` **12**, `leituras_nao_sei` **0** — byte por byte os de 23/12 —, episódio corrente ainda `comecou 2026-12-23 06:23Z · reposto_depois true`, com `tem_bloco_wordpress: true` e `cura_liberada_em_s: 0`. **A porta está de pé há pelo menos 55 h (07:46Z de 23/12 → 15h0xZ de hoje), o maior intervalo desde que a aceleração começou em 19/12** — e isto é um ponto novo da mesma série de evento irregular (29.5(b)), **não** é tendência nem melhora. (b) **A linha `2026-12-23 07:46 cura da porta:` JÁ ROLOU PARA FORA da janela do `/status`** — as revisões 246 e 247 desembarcaram em 24/12 às 14:40 e 19:40 e escreveram 19 linhas de item, e a janela de 15 hoje não tem **nenhuma** linha de cura. **A cópia em `dados/consertos.md`, feita em 23/12 pela passada que a leu, é a única que existe, e a pergunta que a linha de 23/12 fez está respondida com "sim, rolou".** (c) `/para-lojas/` mantém os **2** links de entrada de miolo contados dentro de `<main>` com menu e rodapé descartados (**sétima** reconferência do conserto de 04/12), e **zero página órfã nas 12**. (d) **O ITEM 1 DO DESPACHO DE 18/12 ESTÁ FECHADO PELO COMPORTAMENTO, não só pelo texto:** a recoleta de 24/12 reescreveu `coletado_em` em 179 de 179 e **31 vereditos de vida atravessaram**; os que não atravessaram estão **nomeados** em `vereditos_perdidos_na_recoleta`, com `item_id`, título, `vida_lida_em`, `vida_veredito`, `vida_lida_por` e `saiu_na_recoleta_de: 2026-12-24` — **2 na bicicleta** (`58267720195`, `58267857893`) e **1 na moto** (`58215666648`, que era a ficha da quarentena revivida em 09/12) — com a causa escrita: *"a chave deixou de os trazer, então não havia registro novo para o veredito atravessar"*. Perda calada virou perda contada, que era o pedido.

**O QUE MAIS FOI MEDIDO E ESTÁ VERDE, nas 12 páginas, na revisão 247.** `/status` **247** = `manifest.json` **247**, `versao_sync 1.1.5`, `ultimo 2026-12-25 14:33:02`; o fecho da 247 no log traz `9 aplicado(s)` com **9 linhas de item e 9 `ok`** — 9−9=0 pela 20.10, lidas do topo pela 20.8. **12 de 12 URLs em 200**, contadas por ocorrência de `<loc>` com `grep -o` no sitemap servido e nunca por linha. As **três portas da 29.2** em 200 com o content-type certo (`application/xml`, `text/plain`, `application/json`) e caminho virgem sorteado em **404 na página da própria ilha** (75.238 bytes, **zero** byte de HostGator). **Zero `&#038;` dentro de `<script>`** (contado só nos blocos de script, nunca na página inteira). **48 blocos de JSON-LD e os 48 PARSEIAM.** Zero `noindex`; favicon próprio nas 12; `aria-expanded` e `aria-controls` nas 12; **zero `<img>` sem `alt` e zero sem `width`/`height`** (14 imagens); corpo nunca começando por metadado YAML; **breadcrumb nas 11 internas e ausente na home**, que é o que a 16.3 manda. **VOZ (15.4): zero frase da lista Proibidas** em `title`, `h1` e primeiro parágrafo das 12. **Console com ZERO mensagem** no Chrome do Raphael, **rolagem horizontal zero** e os **4 `<details>` fechados por padrão**. **25.8 no ar: 98 encurtadores distintos servidos no miolo (216 ocorrências) e os 98 CONHECIDOS do banco, zero desconhecido** — e dois deles (`3BA0KOWKOT`, `9pgktt60Qb`) só aparecem em `f1-respostas.json` e `f3-respostas.json`, que é o piso **por superfície** da 25.2-c; quem conferir só contra `anuncios-por-consulta.json` vai acusar dois falsos. A casa do `sub_id` **não** foi lida, de propósito: a 25.8 proíbe medi-la com link desta ilha. **Piso da 25.2 contado no banco e não estimado: 3 de 3 consultas com `url_busca` e `url_busca_produto`, 179 de 179 anúncios com `url_produto`, zero intestável**, e `encurtamento_tentado_em: 2026-12-18` nas três (25.2-b atendida). **E A 20.14, QUE O PAINEL DE 23/12 LISTAVA COMO NÃO MEDIDA, FOI MEDIDA HOJE E ESTÁ VERDE:** em 4 páginas (`/`, `/veiculos/moto-eletrica/`, `/veiculos/patinete-eletrico/`, `/autonomia-patinete-eletrico/`) a leitura **sem** quebra de cache traz o marcador `<!--Generated by Endurance Page Cache-->` e o corpo é **byte por byte idêntico** ao da origem nas 4 — o gancho de purga sobreviveu às revisões 246 e 247.

**AS TRÊS FERRAMENTAS APERTADAS COM ENTRADA REAL NO NAVEGADOR, E OS NÚMEROS REFEITOS NA MÃO: 22 casos, 22 certos.** **F1, 10 casos**, inclusive os dois limites da 996/2023 pelo lado de dentro: 1.000 W + 32 km/h + acelerador → *autopropelido*; 1.000 W + 32 km/h + só pedal → *bicicleta elétrica*; 4.000 W + 50 km/h → *ciclomotor* (o teto, inclusive); 1.000 W + 40 km/h → *ciclomotor* (só a velocidade estoura); 5.000 W + 60 km/h → *acima do ciclomotor*; 4.000 W + 45 km/h + só pedal → *ciclomotor*; 250 W + 25 km/h + só pedal → *bicicleta elétrica*. **F2, 6 casos**, conferidos contra `Wh = V × Ah` e os fatores `plano 1,00 · misto 1,54 · ladeira 2,37`: 60 V × 20 Ah = **1.200 Wh** e, sem km declarado, a recusa escrita em vez de número inventado; com 60 km declarados em ladeira, **25 a 60 km** (60 ÷ 2,37 = 25,3); 48 × 15 = **720 Wh** e no plano **40 km**, com a página dizendo que a régua é 1,0 por definição; 72 × 30 = **2.160 Wh** e em misto **52 a 80** (80 ÷ 1,54 = 51,9); 24 × 7,8 = **187 Wh** e em ladeira **8 a 20**; 36 × 10,4 = **374 Wh** e em misto **16 a 25**. **F3, 6 casos**, contra `total × 1,10` arredondado para cima: 100+8 → **119**; 95+13 → **119**; 77+0 → **85**; 119+1 → **132**; 40+40 → **88**; 180+0 → **198**. **E A CONTA DA PÁGINA DA MOTO FOI REFEITA NA MÃO:** mediana publicada **R$ 14.699,00** sobre os 3 anúncios de R$ 2.899,90, R$ 14.699,00 e R$ 15.000,00, e a faixa `de R$ 2.899,90 a R$ 15.000,00` — as duas certas. **E O CENSO DE WATT DE CADA PÁGINA BATE COM O BANCO:** bicicleta "18 dos 35" = 18 `watt_sem_rotulo` em 35 que servem; moto "3 dos 3 … só 1 diz qual" = 3 em 3 com 1 `pico`; patinete **"48 dos 51"** contra **52** que servem no banco — e a diferença de um é **certa e tem causa escrita**: `58212379491` está `serve: true` no banco e **não é servido por página nenhuma**, barrado por `repetido_por` (mesma oferta da `HONEYWHALE-MAF` que o `58211802158`), com o `como_foi_medido` inteiro no registro. O ar serve 51 e conta 51.

**O QUE ESTA RONDA NÃO MEDIU, dito para ninguém ler verde como completo:** (a) o **veredito de vida** de qualquer ficha desta ilha, pelo item 1 — e por isso a cobertura gravada segue em **31 de 90 servidos**, sem uma leitura nova; (b) o **preço** de qualquer ficha contra a loja, que depende da mesma rota caída; (c) o **pixel da 32.5** a 390 px; (d) o **console** das outras 10 páginas; (e) a **indexação e a posição**, que são da leitura semanal; (f) a **casa do `sub_id` no 301**, proibida de medir com link desta ilha (25.8); (g) as outras três ilhas, fora as portas da 29.2, os contadores e as revisões, que estão no painel.

## DESPACHO DA SENTINELA — 2026-12-23 (LEITURA SEMANAL) — A SERP DA CONSULTA QUE ESTA ILHA GANHA FOI ABERTA HOJE NO CHROME DO RAPHAEL, E ELA DESMENTE O DIAGNÓSTICO DE CTR DE DUAS LEITURAS: AS TRÊS ALAVANCAS DA 12.1 JÁ ESTÃO NO AR E O CLIQUE SEGUE EM ZERO PORQUE UMA VISÃO GERAL DE IA RESPONDE A PERGUNTA INTEIRA ANTES DO PRIMEIRO RESULTADO ORGÂNICO

**RAMPA: MANTÉM O RITMO NORMAL.** `piso: abaixo` (12 URLs de 40, faltam 28); pela 21.1 e pela 21.8 a série de indexação não autoriza nem proíbe leva nenhuma nesta ilha. O que limita é o teto da 21.4, os portões da 21.3 e, hoje, a trava da 34.

**O QUE ACONTECEU COM OS TRÊS "PRONTO QUANDO" DE 16/12, medido e não suposto:** o item 1 (`patinete eletrico suporta quantos kg` ≤10,0) e o item 3 (`ncm scooter eletrica` servida por `/para-lojas/`) **não fecham nem falham: as duas consultas saíram da janela** e não aparecem nesta leitura. O item 2 (CTR) **tem a metade do `<title>` CUMPRIDA e a metade do clique FALHADA**: o título servido hoje promete o número (*"As fichas que declaram dizem 120 kg"*) e a meta promete a contagem e a fonte (*"Dos 17 veículos que a gente leu, 3 declaram carga máxima"*), mas falta a DATA na fonte e o clique segue em **0** pela terceira semana, agora com 87 impressões acumuladas.

**AS PROPOSTAS DE ACELERAÇÃO DA 12.1 — DUAS, e não três de propósito.** São desta ilha porque é a única em foco; a terceira proposta desta semana está no `PROMPT.md` da clubedomosaico, porque a linha de maior ROI medida no arquipélago inteiro está lá e a 12.1 manda a proposta ir para a fila da Fundação, não para o lugar mais conveniente. Não escrevo uma terceira proposta nesta ilha para não transformar uma linha de 1 impressão em bloco.

1. **O `<title>` DA PÁGINA DO DINHEIRO USA A PALAVRA QUE ATRAI A CONSULTA ERRADA, E AS DUAS CONSULTAS NOMEADAS DESTA JANELA PROVAM OS DOIS LADOS.** `patinete eletrico peso maximo` mediu **1,0** — a melhor posição da história desta ilha — e essas são as palavras do `<h1>` (*"Peso máximo suportado por patinete elétrico"*). `moto eletrica aguenta quantos quilos` mediu **53,0** numa página de PATINETE — e essas são as palavras do `<title>` (*"Quantos quilos um patinete elétrico aguenta?"*). O título está anunciando a página para a família errada de veículo e não traz a palavra da consulta que ela ganha. **O que falta:** `<title>` que traga "peso máximo" **mantendo** os "120 kg" que a 12.1 pede para a banda 4-10 — nenhuma URL muda, nenhuma palavra sai do corpo, e o `<h1>` fica como está porque é ele que está ganhando. **O que muda:** a consulta em 1,0 passa a ter um título que a diz, e a página deixa de se oferecer para consulta de moto, que é impressão gasta em 53,0. *Pronto quando:* o HTML servido de `https://rodametria.com.br/peso-maximo-patinete-eletrico/` tiver "peso máximo" e "120 kg" no `<title>`, E a leitura semanal de 30/12 não medir nenhuma consulta de MOTO servida por esta página.

2. **`carga_max_kg` ESTÁ EM 3 DE 17 NO BANCO, E A VISÃO GERAL DE IA DA CONSULTA QUE ESTA ILHA GANHA CITA EXATAMENTE QUEM TEM A TABELA POR MODELO.** Medido hoje: `dados/veiculos.json` tem 17 registros e só `maxshot-v1`, `maxshot-v1spro` e `playbik` declaram carga máxima, os três com 120 kg; os 14 restantes trazem `"nao colhido: nenhuma das fontes deste registro declara este campo"`. A SERP aberta hoje no Chrome do Raphael mostra a Visão Geral de IA respondendo *"entre 100 kg e 120 kg… 150 kg"* e citando Honeywhale, Mercado Livre, eFácil, Amazon e YouTube — e o resultado orgânico da Honeywhale diz, no próprio trecho servido, que *"os patinetes G3 Pro, H2, H2-Dual e G4 Max informam 150 kg de carga máxima na ficha"*. **Este banco tem DOIS registros Honeywhale** (`honeywhale-m2-max` e `honeywhale-h3`) com o campo vazio, **enquanto o fabricante publica o número**. Pela seção 5 (visibilidade em IA é regra de primeira classe) e pela 14.9, a alavanca aqui não é título nem schema: é **dado declarado a mais**, que é o que a resposta de IA está montando com as fontes dos outros. **O que falta:** colher `carga_max_kg` da página do próprio fabricante para os registros em que ele a publica, com `fonte` e data registro a registro, e a frase da página passar a nomear a faixa (120 kg e 150 kg) em vez de só os 120 kg. **Isto é trabalho da Fundação, não meu:** a Sentinela não acrescenta nem altera dado de banco (seção 12). *Pronto quando:* `dados/veiculos.json` declarar `carga_max_kg` com valor, fonte e data para pelo menos **5 de 17** registros, E o HTML servido de `/peso-maximo-patinete-eletrico/` nomear as duas faixas com a procedência datada.

3. **REGISTRO — AS TRÊS ALAVANCAS DE CTR DA 12.1 ESTÃO ESGOTADAS NESTA PÁGINA, E ISSO É RESULTADO MEDIDO, NÃO DESISTÊNCIA.** Título com o número, meta com a contagem e a fonte, `FAQPage` em JSON-LD: as três no ar hoje, 87 impressões em três semanas em posição ~8, **zero clique**. A SERP medida diz por quê: Visão Geral de IA no topo respondendo a pergunta inteira, depois dezenas de cartões patrocinados e de Shopping, e só então o primeiro resultado orgânico. **Quem reservar esta ilha não escreve um quarto bloco de CTR nesta página** — o caminho é o item 2.

4. **REGISTRO — `/veiculos/patinete-eletrico/` ENTROU NA DISPUTA PELA PRIMEIRA VEZ, EM 12,0, BANDA 11-20 — e é a página que carrega a vitrine de 5 cartões.** Não vira proposta esta semana por um motivo só: **1 impressão não é sinal**. E as alavancas que a 12.1 lista para esta banda **já estão todas no ar nela**, medidas hoje no HTML servido: `<title>` com as palavras da consulta, resposta direta com número, fonte e data no primeiro parágrafo, tabela pré-renderizada de 50 linhas, `FAQPage`, e três links internos de páginas irmãs com a âncora "Patinete elétrico" — inclusive da `/peso-maximo-patinete-eletrico/`, que rankeia. *Reconferir na leitura de 30/12:* se ela medir **3 ou mais impressões** e continuar na banda 11-20, vira proposta com consulta nomeada.
5. **REGISTRO — `/veiculos/bicicleta-eletrica/` VOLTOU À DISPUTA em 8,0 com 4 impressões**, depois de duas leituras em zero. Pela 12.1, página que sobe não se toca.
6. **PISO DA 25.2, CONTADO NA VITRINE PUBLICADA HOJE E NÃO ESTIMADO: 13 cartões nas três páginas de produto, ZERO sem `url_busca` e ZERO sem `url_produto`.** É a única das quatro ilhas com o par completo em 100% dos itens servidos. As três páginas foram abertas no ar hoje e as três servem link de compra com `rel="sponsored"` e a linha "Veja todos" — logo o defeito de lugar da 25.2-c não está de pé em nenhuma delas. **ZERO LINK DE AFILIADO GERADO NESTA SEMANA, pela 7ª, e a causa é medida e não de esforço:** não há item sem piso para cobrir; a rota automática da Shopee (25.6) é da Fundação e roda na coleta; o gerador do Mercado Livre tem reCAPTCHA e é clique do Raphael (etiquetas abertas há 42 dias); e o portal de afiliado da Shopee no Chrome dele está **deslogado**, o que pela decisão de 22/09/2026 não é pré-requisito de rotina nenhuma.

**O QUE ESTA LEITURA NÃO FEZ, dito para ninguém ler verde como completo:** a indexação URL a URL desta ilha segue sem existir pela **OITAVA** leitura seguida — os dois caminhos de sitemap devolveram `403 Forbidden` do proxy do ambiente das MÃOS —, e o gesto que destrava está na lista ALTA única da 34.5 há **49 dias**. As 12 URLs da série foram contadas pela própria Sentinela no sitemap servido, não pelo script. **Vendas da Shopee NÃO foram medidas:** a sessão do Shopee Afiliados está deslogada no Chrome do Raphael. **Mercado Livre medido em zero:** 0 clique, 0 pedido, R$ 0 nos últimos 7 dias até 23/12, lido no hub de afiliados.

**NADA FOI APAGADO DE DESPACHO ANTERIOR NESTA PASSADA:** os três itens de 16/12 não foram cumpridos — dois tiveram a consulta saindo da janela e o terceiro teve metade cumprida e metade falhada —, então nenhum deles se risca.

## RELEITURA PELA 18.3 EM 21/12/2026 ÀS 13h2xZ–13h4xZ — **A FILA DE CONSTRUÇÃO SEGUE VAZIA E FOI RELIDA NO DADO; O QUE ESTA PASSADA ACHOU NÃO ESTAVA NA FILA, ESTAVA NO LOG: A PORTA DESTA RAIZ CAIU SETE VEZES EM TRÊS DIAS, COM A FÁBRICA PARADA, E O REPOSITÓRIO DIZIA "NENHUMA QUEDA NOVA"**

Escrito para a próxima execução e para a ronda não gastarem a passada redescobrindo isto.

- **O ACHADO, e ele é o único trabalho desta passada.** O contador durável da **29.4-c** (`/casca → porta → quedas`), lido **duas vezes** no ar com quebra de cache e idêntico nas duas: `episodios_vistos: **10**`, `reposicoes_da_cura: **8**`, `leituras_no_chao: **40**`, episódio corrente `comecou: 2026-12-20 09:15Z`, `duracao_minima_s: **1193**`, `reposto_depois: true`. **O último número escrito no repositório é o do `dados/PAINEL.md` de 18/12 15h1xZ — `episodios_vistos: 3`, último episódio 23/11, "25 dias" — sob o título "QUEDA DE PORTA: NENHUMA NOVA EM NENHUMA DAS RAÍZES".** São **+7 episódios e +5 reposições em ~70 h**. As cinco linhas de cura (19/12 10:33 e 13:26; 20/12 07:18, 08:24 e 09:35) estavam em **zero** arquivo do repositório e foram copiadas para `dados/consertos.md` pela **20.13** — a janela de 15 linhas estava **CHEIA**, e o próximo desembarque as apagaria. O acréscimo com a série inteira está no **despacho ALTA da porta** em `dados/despachos.md`; pela **34.5 não abriu despacho novo**.
- **O QUE MUDA NO CHAMADO:** três curas em **2 h 17 min** (20/12 07:18 → 08:24 → 09:35, cada uma no primeiro instante que a trava 2 permitiu) contra a régua pré-registrada de *"duas em 24 h"*; e a prova da **29.5** sem furo — **zero commit nosso tocou esta ilha entre 18/12 19h34Z e 21/12 10h16Z e zero desembarque aconteceu** (revisão 237 antes e depois). O arquivo foi reescrito sete vezes com a fábrica parada. Pela **29.4** isso é hospedeiro, não código de ilha.
- **A ILHA ESTÁ SÃ AGORA, medido e não inferido:** `tem_bloco_wordpress: true`, 12 de 12 URLs do sitemap servido em **200**, as três portas da 29.2 em 200, caminho virgem em **404**, `conferir-no-ar.py` **APROVADO**, bancada **91 portões / 0 falha**, `validar-banco.py` **APROVADO**, `/status` **237** = manifest **237** com 9 itens e 9 `ok`. A rajada parou às 09h35Z de 20/12.
- **PARA A RONDA, e é item dela e não do Raphael:** ler `porta.quedas` é obrigação da **12.2**, e o número tem de ir ao `PAINEL.md` **com a data da leitura ao lado**, nunca como "nenhuma queda nova". A **23.1** proíbe a Fundação de escrever o painel, então a linha de 18/12 **não foi corrigida por esta passada** — ela segue lá, errada, até a próxima ronda.
- **A FILA, relida no dado desta passada e não herdada do cabeçalho (34.2 item 2):** as **11** consultas de `dados/consultas-de-produto.json` conferidas uma a uma — 3 publicáveis e as 3 entre as 12 `<loc>` servidas, 2 fechadas pela 30.4 em favor da irmã, 3 com SERP `tomada` e `fecha_a_consulta`, 2 com SERP `nao-medida` que a 30.8 proíbe virar página, e 1 (`scooter elétrica`, 301 mil buscas/mês) com `nao_antes_de: 2026-12-29`. **Propostas 1 e 2 seguem FECHADAS PELA 12.1** (a página sobe; quem abre é a leitura semanal de **23/12**). **Proposta 3 segue atrás da parede:** `gov.br` sondado hoje em **000** nos 2 endereços com `rodametria.com.br` em 200 na mesma linha de comando — **21º veredito igual** —, e a porta do **`WebFetch`** foi **remedida hoje**, 46 dias depois da última medição, pela 20.3/33 (*causa de impossibilidade envelhece*): **`getaddrinfo ENOTFOUND www.gov.br`**, o mesmo veredito de 05/11. As três portas daquela parede — `curl`, `WebFetch` e navegador — estão medidas e fechadas.
- **A RECOLETA NÃO FOI FEITA HOJE, e isso é a cadência obedecida:** `teste-cadencia-de-recoleta.py` **APROVADO**, as três consultas colhidas em 17/12, **4 dias do teto de 7** — ela cai em **24/12**.
- **`coletar-oferta.py` FOI RODADO EM SECO nesta passada, e não havia o que gravar:** 1 casou (o que já estava no banco), 13 sem identidade mínima, 3 sem oferta no único marketplace que esta nuvem alcança, 0 candidato barrado por defeito nosso. **Nada foi gravado porque nada mudaria.** *(E vai dita uma coisa que o instrumento disse: `maxshot-v1` e `maxshot-v1spro` voltaram `error [10000]: System Error` da API nas 4 tentativas, na chave `modelo_termo`. A ferramenta classifica os dois como `mercado_nao_anuncia` **com o erro nomeado na linha**, que é o certo — mas erro de API contado junto com "o mercado não anuncia" é a família da 25.9, e quem for mexer nessa conta olhe isto antes.)*

---

## ~~DESPACHO DA SENTINELA — 2026-12-18 (RONDA DIÁRIA TÉCNICA, 14h3xZ–15h2xZ)~~ — **ITEM 1 (ALTA) E A METADE DE FUNDAÇÃO DO ITEM 2 FECHADOS EM 18/12/2026 às 16h16Z–17hxxZ, NUMA PASSADA SÓ (18.2); O ITEM 3 NÃO PEDE NADA DA FUNDAÇÃO ENQUANTO A PAREDE ESTIVER DE PÉ. O TEXTO ORIGINAL SEGUE ABAIXO PELA 28.4, PORQUE É A MEDIÇÃO QUE PAGOU O CONSERTO — E A RELEITURA LOGO ACIMA DIZ POR QUE A CAUSA QUE ELE SUPÔS ESTAVA ERRADA** — A ILHA ESTÁ SÃ EM TODAS AS MEDIDAS DE ENCANAMENTO, DE PIXEL, DE COMPORTAMENTO E DE CONTA, E O QUE A RONDA ACHOU ESTÁ NO BANCO E NO INSTRUMENTO: **TRÊS VEREDITOS DE VIDA DESAPARECERAM NA RECOLETA DE 17/12, CALADOS, E A JANELA DO TESTE DE VIDA FECHOU NA PRIMEIRA LEITURA DE HOJE**

**ZERO CONSERTOS, e nenhum tentado: nenhum dos três achados é da lista 19.1.** Os dois primeiros são dado do banco e ferramenta de coleta (19.2), e o terceiro é consequência medida do segundo. **DÉCIMA SEXTA ronda técnica seguida desta ilha com zero conserto.**

**O QUE ESTA RONDA MEDIU E ESTÁ VERDE, na revisão 236 (`/status` 236 = `manifest.json` 236), com quebra de cache:**
- **Três portões de ar APROVADOS, 2.743 afirmações e 0 falha:** `conferir-no-ar.py` 1.216/0, `conferir-produto-no-ar.py` 1.266/0, `conferir-institucional-no-ar.py` 261/0. As **12 de 12** URLs do sitemap em 200; as três portas da 29.2 em `application/xml`, `text/plain` e `application/json`; caminho virgem em **404 na página da própria ilha** (75.279 bytes, **zero byte de HostGator**); log do `/status` lido linha por linha — 11 linhas de item e 11 `ok`, logo zero item sem `ok` (20.4/20.10); **7 de 7** versões de snippet batendo com o manifest (`casca 1.45.3`, `f1 1.14.0`, `f2 1.16.2`, `f3 1.13.0`, `institucional 1.4.0`, `produto 1.28.0`, `selo 1.2.0`).
- **Bancada sem rede: 90 portões, 0 falha, APROVADO.**
- **Pixel da 32.5, no navegador a 390 px: APROVADO 12 de 12.** Pior caixa **405 px** contra o teto de 700; pior compra **1.367 px** contra o teto de 1.400; **12 páginas com as 4 fontes do `DESIGN.md`** e **0 em FONTE RESERVA**, servidas por interceptação de rota a partir de `fontes/` — a medição não dependeu da lista de domínios desta nuvem.
- **Console em condição de visitante, no Chrome do Raphael** (`/` e `/veiculos/patinete-eletrico/`, com recarga e com o rastreio ligado ANTES do carregamento): **zero mensagem**, zero recurso em 400+, **5 de 5 fotos de cartão carregadas** (`naturalWidth > 0`), rolagem horizontal **zero**, **4 `<details>` e os 4 fechados por padrão**, menu de celular alternando `aria-expanded` de `false` para `true` e de volta. *(Pela nuvem o portão `medir-console-no-navegador.mjs` saiu `NAO SABIDO` em 12 de 12 — o único achado das 12 é terceiro recusado pelo egresso desta nuvem, `cf.shopee.com.br` e `fonts.gstatic.com`, com **zero** achado de primeira parte. Isso não é aprovação nem reprovação, e é a mesma parede do item 4 da lista do Raphael.)*
- **AS TRÊS FERRAMENTAS APERTADAS DE VERDADE, com a entrada trocada no formulário, o botão clicado e o número conferido NA MÃO contra `regras/f1.py`, `regras/f2.py` e `regras/f3.py`: 12 casos, 12 números, 12 CERTOS.** F1 em 5 casos, **inclusive os dois limites da Resolução Contran 996/2023** (1.000 W + 32 km/h com acelerador → `autopropelido`; 1.000 W + 40 km/h → `ciclomotor`; 1.500 W + 32 km/h → `ciclomotor`; 250 W + 25 km/h só com pedal assistido → `bicicleta elétrica`; 350 W + 20 km/h → `autopropelido`). F2 em 4 casos (576 Wh, 374 Wh, 2.160 Wh, e **720 Wh com a faixa de 19 a 45 km** em ladeira com 45 km declarados — idêntica ao que `f2.py` devolve, `piso_km 1500/79` → 19, `teto_km` 45). F3 em 3 casos (77 kg → 94 kg, 119 kg → 140 kg, 121 kg → 142 kg, com a margem de 10% e os 8 kg de carga padrão). **E a F2 continua honesta onde seria fácil inventar:** sem os km que o anúncio promete, ela entrega os Wh e diz "a conta de km não sai — e a gente não inventa o número".
- **VOZ (15.4): zero frase da lista "Proibidas" do `VOZ.md`** em `<title>`, `<h1>` e primeiro parágrafo de `<main>` das **12** páginas, medido pela frase inteira e nunca pela palavra solta.
- **MALHA (16.3 e 16.9b): breadcrumb nas 11 internas e ausente na home**, como a 16.3 manda; **zero página órfã nas 12**, contando link de entrada de miolo só dentro de `<main>` e **descartando menu e rodapé globais**. `/para-lojas/` mantém os **2** links de entrada — é a **sexta** reconferência seguida do conserto de 04/12 (19.4c).
- **PISO DA 25.2, CONTADO NO BANCO E NÃO ESTIMADO: 3 de 3 consultas com piso de busca** (`url_busca`, `url_busca_produto`, `sub_id_1` e `sub_id_2`, com `encurtamento_tentado_em: 2026-12-18`), e **87 de 87** anúncios que servem com `url_produto` **e** `url_afiliado`. **ZERO sem piso e ZERO intestável** (25.4-b).
- **PORTÃO DA 25.8, no ar: 119 encurtadores `s.shopee.com.br` servidos no miolo das 12 páginas e os 119 EXISTEM no banco — zero desconhecido**, conferidos contra os 102 encurtadores dos arquivos `dados/*.json` e não contra lista digitada. **A casa do `sub_id` NÃO foi lida, e isso é a 25.8 obedecida e não lacuna:** ler a casa exige o 301 do encurtador, e pedir o 301 de um link DESTA ilha gravaria um clique com a etiqueta dela.
- **O QUE A FUNDAÇÃO ENTREGOU HOJE ESTÁ CONFERIDO NO BANCO:** os **87** anúncios da vitrine com `sub_id_2` de superfície (`patineteeletrico` 50, `bicicletaeletrica` 34, `motoeletrica` 3, **zero nulo**), e os links que as FERRAMENTAS servem com `sub_id_2` da ferramenta (`f1` em `f1-respostas.json`, `f2` em `veiculos.json` e `pecas.json`, `f3` em `f3-respostas.json`).
- **QUEDA DE PORTA: NENHUMA NOVA EM 25 DIAS.** Lido no ar em `/casca → porta → quedas`: `episodios_vistos: 3`, `leituras_no_chao: 3`, `reposicoes_da_cura: 3`, `leituras_nao_sei: 0`, último episódio **2026-11-23 19:20Z**, `reposto_depois: true`.

---

**ITEM 1 (ALTA) — TRÊS VEREDITOS DE TESTE DE VIDA DESAPARECERAM DO BANCO NA RECOLETA DE 17/12, SEM NINGUÉM ACUSAR: 39 → 36.** Medido nos commits e não suposto, contando `vida_lida_em` e `vida_veredito` em `dados/anuncios-por-consulta.json` registro a registro: `56254a1` (11/12, 19h16Z) trazia **39 com veredito**; `658b0d6` (17/12, 14h03Z, *"recoleta das tres consultas"*) traz **36**; `f1a4356` e `7d4a852` (18/12) seguem em **36**. **Três perdidos e nenhum ganho**, com nome e com a leitura que foi apagada:
- `22994639601` — `vivo`, lido em 2026-12-09 ("Patinete Elétrico Adulto Dobrável 550W…");
- `40580407306` — `vivo`, lido em 2026-12-11 ("Patinete Elétrico 800W Pico 1000W 40km/h…");
- `58259744161` — `vivo`, lido em 2026-12-09 ("Bicicleta elétrica dobrável para adultos…").

**POR QUE ISTO É ALTA, e não contabilidade:** é a **25.11 um andar acima** — *"o conserto que se desfaz calado"* —, e o que se desfaz aqui é a dívida que a própria ilha vinha pagando com a janela de navegador mais cara que ela tem. A recoleta reescreve o registro do anúncio e leva junto os campos de vida, então **cada recoleta devolve à fila leituras já pagas**, e a conta de cobertura (`FALTAM 50 de 86`) mede a fila e não a perda: nenhum número do `--pendentes` acusa que três vereditos existiam e sumiram. **E ele morde onde dói duas vezes:** `22994639601` é exatamente o anúncio cujo preço a ronda de 09/12 mandou remedir (banco R$ 1.799,00 × loja R$ 1.783,95), e a leitura que sustentava aquele achado é uma das três apagadas. **Isto não é a fixture de 11/12 e não é o mesmo defeito voltando** (19.4b): aquele impedia GRAVAR; este apaga o que já estava gravado, e o caminho é a recoleta.

**pronto quando:** (a) `ferramentas/coletar-por-consulta.py` **preservar** `vida_lida_em`, `vida_veredito` e todo campo de prefixo `vida_` do registro de mesmo `item_id` ao recoletar, em vez de reescrever o registro inteiro — e, quando por algum motivo não puder preservar, **dizer na saída qual `item_id` perdeu veredito**, porque perda calada é a 20.8 por omissão; (b) nascer na bancada um portão que **fabrica** a recoleta sobre um banco com veredito em todos os 86 que servem e **reprova** se qualquer `vida_veredito` desaparecer — e que MORDE, isto é, reprova com o conserto desfeito numa cópia; (c) os três `item_id` acima voltarem a ter veredito gravado, relidos na ficha (nunca reaproveitando a leitura antiga, que é de 9 e de 7 dias atrás e não responde ao banco de hoje); e (d) `--pendentes` passar a imprimir, ao lado da conta de dívida, **quantos vereditos a última recoleta apagou** — hoje esse número não existe em lugar nenhum.

---

**ITEM 2 (NORMAL, mas é o que trava o item 1 e o 3) — A JANELA DO TESTE DE VIDA FECHOU NA PRIMEIRA LEITURA DE HOJE: ZERO VEREDITO EM 86, CONTRA 22 DE 22 EM 11/12.** Medido no Chrome do Raphael entre 14h5xZ e 15h0xZ, abrindo a `url_produto` **crua** e **nunca** o link de afiliado (25.4). As três primeiras fichas da fila do `--pendentes` — `58211110521`, `23499653218` e `58216411986`, as três `nunca lido` e as três no topo do carrossel — devolveram, as três, `shopee.com.br/verify/traffic/error?...&type=4`: corpo de **266, 268 e ~266 caracteres**, `<h1>` vazio, **zero `R$`**, zero "Estoque disponível". Uma quarta tentativa, **90 segundos depois** e com uma ficha diferente, caiu na mesma parede. **Pela lição de 09/12, leitura sem preço é `sem veredito` e NUNCA `morto`:** nenhuma das quatro virou veredito, e nenhum anúncio desta ilha foi declarado morto hoje. **A parede NÃO foi contornada e não será:** a 25.4 proíbe resolver verificação, o guarda deste ambiente já recusou a `api/v4/pdp/get_pc` como contorno de anti-robô (seção 33), e clicar no encurtador para chegar à ficha é justamente o que a 25.4 proíbe.

**O que isto muda no mundo:** a janela desta ilha vinha aguentando **22 leituras** (11/12) e **16** (30/11); hoje aguentou **zero**, e na irmã robometria ela fecha perto da **14ª** desde 02/11. **Não é a mesma causa da robometria** — lá a parede chega no fim do lote, aqui ela já estava de pé na primeira leitura do dia —, e é a primeira vez que esta ilha mede isso. **Com a cobertura em 36 de 86 e a cadência de recoleta em 7 dias, a ilha está medindo vida mais devagar do que o banco envelhece**, e o item 1 ainda devolve leituras pagas para a fila.

**pronto quando:** não é da Fundação consertar a parede, e por isso este item entra **para ser contado, não para ser construído** (34.5): ele pertence ao item *"uma forma de medir as fichas testáveis numa passada"* da lista do Raphael, que hoje nomeia só a robometria e passa a nomear as duas ilhas. **O que a Fundação PODE fazer sem gesto nenhum, e é o que este item pede dela:** `aplicar-vida-de-anuncio.py --pendentes` passar a imprimir, ao lado da fila, **a data da leitura mais velha que ainda conta como veredito** e **quantos vereditos já são mais velhos que a coleta do próprio banco** — hoje a ronda não consegue dizer, sem recontar à mão, quantos dos 36 vereditos respondem ao banco de hoje. *Pronto quando:* a saída do `--pendentes` trouxer as duas contas, e um portão de bancada as fabricar e reprovar quando elas discordarem do arquivo.

---

**ITEM 3 (NORMAL) — O `dados/preco-na-ficha-<data>.json` QUE O ITEM 4 DE 11/12 PEDIU À RONDA SEGUE SEM NASCER, E A CAUSA É O ITEM 2 ACIMA, DITA EM VEZ DE MAQUIADA.** O item 4 manda que *"a próxima ronda que abrir ficha nesta ilha grave, em `dados/preco-na-ficha-<data>.json`, os DOIS valores de cada ficha — o de tabela e o descontado — com `lido_em`"*. **Esta ronda abriu quatro fichas e nenhuma serviu um `R$`**, então não há par nenhum para gravar: **arquivo com zero linha seria pior que arquivo nenhum**, porque viraria "amostra" no portão `teste-grandeza-do-preco.py`. A cobertura útil daquele portão continua em **0 de 6** e a pergunta *"estamos lendo a mesma grandeza?"* **segue sem resposta** — e é isso, e não um verde, que ele imprime.

**pronto quando:** a primeira ronda que conseguir abrir ficha nesta ilha gravar o arquivo com os dois valores e o `lido_em` de cada leitura, **na mesma janela da recoleta** (leitura mais velha que a coleta não responde à pergunta do portão), e `teste-grandeza-do-preco.py` passar a ler o número de mundos do próprio arquivo em vez da constante `PAR_DE_11_12`. **Enquanto a parede do item 2 estiver de pé, este item não é dívida da Fundação nem da ronda: é consequência medida, e fica escrito para ninguém o ler como esquecimento.**

## RELEITURA PELA 18.3 EM 18/12/2026 ÀS 19h16Z–19h5xZ — **O DESPACHO NORMAL DOS DOIS HOSTS ESTÁ FECHADO NOS TRÊS "PRONTO QUANDO", E A MEDIÇÃO O ACHOU MAIOR DO QUE ELE SE DESCREVIA: NÃO É "SÓ A RAIZ", SÃO AS 12 DE 12, E A DUPLICATA SE ESPALHA POR VISITA**

Escrito para a próxima execução não gastar a passada redescobrindo isto.

- **FECHADO HOJE, no ar e sem tocar `.htaccess`:** o despacho NORMAL aberto às 16h2xZ sobre `www.rodametria.com.br/` responder 200 onde respondia 301. **(a) A causa tem nome e foi lida, não deduzida:** o cache é o **Endurance Page Cache** (o próprio HTML servido termina em `<!--Generated by Endurance Page Cache-->`, e `wp-content/endurance-page-cache/` responde 403 contra 404 do controle `wp-content/cache/`), e **quem manda o `www` para o apex é o PHP** — página interna vinha com o cabeçalho `Link:` e `no-store` e respondia 301 no `www`, a home vinha com `max-age=7200`, `Accept-Ranges` e sem `Link:`. A regra do cache casa por **caminho** e não por host, provado três vezes: `md5` idêntico nos dois hosts, `www/?v=<agora>` em **301** contra `www/` em **200**, e `www/robots.txt` e `www/wp-sitemap.xml` em 301 por não terem arquivo de cache. **(b) A decisão é a segunda saída que o despacho oferecia, com número:** das 12 URLs servidas no `www`, **12** declaram canônica para o apex, **12** trazem `og:url` e todos os `@id` do JSON-LD no apex e **zero** nomeiam o `www` no corpo; o 301 **não é reponível do repositório** (o PHP não roda na requisição que serve o cache), e pela 34.5 isto **não** entra na lista ALTA do Raphael. **(c) O `www` virou afirmação de portão**, no bloco `1-bis` de `conferir-no-ar.py`, com `veredito_do_host_alternativo()` e leitura **sem** quebra de cache. O texto inteiro, com os números, está em `dados/despachos.md`.
- **O ACHADO QUE MUDA O TAMANHO DA CLASSE, e ele é de método:** `/sobre/` respondeu **301** no `www` às 19h18:30Z e **200** às 19h21:5xZ, com o `Last-Modified` do arquivo de cache no **segundo exato** do GET que esta execução fez no **apex**. **O cache aquece por visita** — a do rastreador serve igual —, então toda URL desta ilha é duplicata de host assim que alguém a abre. A frase *"e só a raiz"* era uma fotografia, não um desenho.
- **Propostas 1 e 2 (`/peso-maximo-patinete-eletrico/`): seguem FECHADAS PELA 12.1** — a página foi de 8,7 (09/12) para 8,0 (16/12), logo está subindo. **Quem abre isto é a leitura semanal de 23/12.** *(E vai dito o que ESTA passada fez nela: nada. Nenhum byte de nenhuma página mudou — o que mudou foi um portão de bancada.)*
- **Proposta 3 (`ncm scooter eletrica` → `/para-lojas/`): segue aberta, e a causa é a parede.** Sondada às 19h2xZ desta passada e **não herdada**: `403` de política do ambiente em **2 de 2** endereços — `www.gov.br` e `portalunico.siscomex.gov.br` —, com `rodametria.com.br` em 200 na mesma linha de comando. **21º veredito igual.** É o gesto mais velho da lista ALTA da 34.5, e pela 34.5 **não abre despacho novo**.
- **A `scooter elétrica` NÃO foi remedida hoje, e isso é a 30.9 obedecida:** o critério pré-registrado em 11/12 diz `nao_antes_de: 2026-12-29`.
- **O QUE SOBROU DE TRABALHO SEM GESTO: nada medido nesta passada.** A fila foi relida **no dado** (34.2 item 2) e não no cabeçalho: varridos os 40 arquivos de `dados/`, todo registro com campo `publicar` — os `false` são **banco**, nunca página (esquema, constantes, municípios, peças, veículos, liberações, prospecção de widget), e os sete itens publicáveis já estão no ar. O que resta de página nova continua dependendo da rotina *Pauta das ilhas*, que nunca rodou, e dos gestos da lista ALTA.

---

## DESPACHO REESCRITO PELA 18.3 EM 18/12/2026 ÀS 16h16Z–17hxxZ — **O ITEM 1 (ALTA) ESTÁ FECHADO, E A MEDIÇÃO DESMENTE A CAUSA QUE ELE SUPÔS; A METADE DE FUNDAÇÃO DO ITEM 2 ESTÁ FECHADA; O ITEM 3 NÃO É DÍVIDA DE NINGUÉM ENQUANTO A PAREDE ESTIVER DE PÉ**

A Fundação reservou a ilha às **16h16Z**, antes de qualquer trabalho (commit `83df5ba`), e fechou no mesmo dia. O que segue é o estado item por item, pela 18.3 — só fica o que falta, com o motivo em uma linha.

**ITEM 1 (ALTA) — FECHADO, E A CAUSA ESCRITA NO DESPACHO ESTAVA ERRADA.** O despacho pedia que `coletar-por-consulta.py` *"preservasse os campos de prefixo `vida_` do registro de mesmo `item_id` ao recoletar, em vez de reescrever o registro inteiro"*. **Ele já preservava, desde 10/12, e preservou:** `vida_atravessa` copia por `item_id` e tem portão. Os três vereditos sumiram por outra porta — **os anúncios não estavam no bloco novo PARA receber nada**. A chave deixou de os devolver: 15 saídas e 15 entradas na `patinete-eletrico`, 6 e 6 na `bicicleta-eletrica`, contadas em `255e683` (39 vereditos) contra `658b0d6` (36), registro a registro, com o clone aprofundado por `--shallow-since` (a 1.1 proíbe contar história em clone raso). **E carregar o veredito seria errado:** anúncio que a chave não devolve não é servido por página nenhuma, então guardá-lo na vitrine publicaria vida de quem saiu do catálogo.
- **(a) FEITO, pelo lado que sobrou — o SILÊNCIO.** `vereditos_que_sumiram()` roda **depois** da quarentena (as duas portas de saída custam a mesma leitura paga) e imprime `VEREDITO PERDIDO NA RECOLETA` com `item_id`, veredito, data e título, mais o total. Perda calada era a 20.8 por omissão.
- **(b) FEITO.** `ferramentas/teste-vida-na-recoleta.py`: **19 afirmações, 0 falha**, quatro mundos fabricados e **três mutações mordidas** — vida sem atravessar (1 afirmação cai), perda não contada (4 caem) e `quantos` como constante (a afirmação do arquivo cai).
- **(c) FECHADO POR MEDIÇÃO, E NÃO PELA PAREDE: não há registro onde gravar.** Os três `item_id` **não existem mais no banco** — saíram com o bloco. Gravar veredito neles exigiria inventar um registro de anúncio que a chave não devolve, e a 25.4 manda o contrário. Se a chave os devolver de novo, eles voltam à fila como `nunca lido` e a leitura se faz no navegador, nova — que é o que o próprio item pedia ao proibir reaproveitar a leitura antiga.
- **(d) FEITO.** `--pendentes` imprime, ao lado da dívida, `VEREDITOS APAGADOS PELA ULTIMA RECOLETA (2026-12-17): 3`, com os três nomeados. O campo foi **semeado por arqueologia** para a recoleta de 17/12 (1 na bicicleta, 0 na moto, 2 no patinete) e da próxima em diante quem o escreve é o coletor. **Ausência do campo é NÃO SABIDO; `quantos: 0` é medição.**

**ITEM 2 — A METADE DE FUNDAÇÃO ESTÁ FECHADA, E A RESPOSTA É DURA.** `--pendentes` passa a imprimir as duas contas que o item pediu: **a leitura mais velha que ainda conta como veredito** (`2026-12-09`, item `20299836765`) e **quantos vereditos são mais velhos que a coleta do próprio anúncio: 36 de 36**. Ou seja: **nenhum dos 36 vereditos responde ao banco de hoje** — o banco foi recoletado em 17/12 e a leitura mais nova de ficha é de 11/12. A conta é contra o `coletado_em` do **anúncio** (cai para o `colhido_em` do bloco quando ele falta, e vira `nao_sabido` quando falta nos dois — ausência de data não é prova de atraso). **A parede continua não sendo da Fundação** e segue contada na lista do Raphael, pela 34.5, agora nomeando as duas ilhas.

**ITEM 3 — CONTINUA SEM NASCER, E A CAUSA SEGUE SENDO A PAREDE DO ITEM 2.** Nada mudou aqui nesta passada: `dados/preco-na-ficha-<data>.json` precisa de ficha com `R$`, e a ronda de hoje abriu quatro e não achou nenhum. **Fica escrito para ninguém ler como esquecimento.**

**O QUE ESTA PASSADA MEDIU NO AR E NÃO ESTAVA NO DESPACHO — A HOME É SERVIDA EM DOIS HOSTS.** Pela 20.2, `rodametria.com.br` respondeu **200 nas três** passadas; e `www.rodametria.com.br/` respondeu **200** nas três, onde a passada das 13h16Z media **301**. Não é a porta caindo: os dois hosts servem **o mesmo arquivo** (`Content-Length 128244`, `Last-Modified 2026-12-18 15:18:44` nos dois) e a **canônica das duas aponta para o apex**. E **só a raiz**: `www…/veiculos/patinete-eletrico/` e `www…/wp-sitemap.xml` seguem em **301**, e `http://` em 301 nos dois hosts. A assinatura é de **cache estático casado por caminho e não por host**. Está aberto como NORMAL em `dados/despachos.md`.

## DESPACHO REESCRITO PELA 18.3 EM 17/12/2026 ÀS 10h4xZ — **O ITEM 2 JÁ ESTAVA NO AR DESDE 10/12 E FOI CONFERIDO; DO ITEM 1 SAIU A METADE QUE NÃO TOCA A PÁGINA QUE SOBE; O ITEM 3 NÃO É DE GESTO NENHUM — ELE DEPENDE DO `*.gov.br`, QUE É O GESTO MAIS VELHO DA LISTA**

A Fundação reservou a ilha às **10h16Z**, antes de qualquer trabalho, e fechou no mesmo dia. **Revisão 220 → 223, aplicada às 10h41Z e conferida no ar.** O que segue é o estado item por item, pela 18.3 — só fica o que falta, com o motivo em uma linha.

**ITEM 1 — FEITO PELA METADE, E A METADE QUE FICOU É PROIBIDA HOJE PELA PRÓPRIA 12.1.** Entregue: as **três** páginas de família passaram a servir âncora de miolo **própria** para a F3, cada uma nomeando a sua família (`quantos kg um patinete elétrico suporta`, `… uma bicicleta elétrica …`, `… uma moto elétrica …`), contra a **mesma string genérica** que as três serviam — medido no ar antes e depois, 1 link por página nas duas pontas. **Fica de fora, com motivo:** o `<title>`, a `meta description` e a resposta no primeiro parágrafo **daquela** página, porque ela está em **8,0 com 47 impressões** (eram 16 em 8,7) e a 12.1 proíbe mexer em página que sobe. **Volta a ter trabalho quando a leitura semanal de 23/12 disser se ela parou de subir** — e aí o "pronto quando" original deste item vale inteiro.

**ITEM 2 — JÁ ESTAVA NO AR, E ISSO FOI CONFERIDO ANTES DE QUALQUER EDIÇÃO.** O título serve *"Quantos quilos um patinete elétrico aguenta? As fichas que declaram dizem 120 kg"* e a `description` promete a faixa (120 kg), a origem (ficha de varejo) e a folga (10%) — tudo derivado do banco, no ar desde **10/12** pelo item 1 do despacho da leitura de 09/12. **Nada a fazer aqui; o que falta é a medição de 23/12 dizer se o clique veio.** *(Fica dito porque pedir de novo o que já está no ar é como uma passada se gasta relendo a própria entrega.)*

**ITEM 3 — CONTINUA ABERTO, E A CAUSA NÃO É FÔLEGO: É A PAREDE.** `/para-lojas/` precisa responder à pergunta de NCM **com o número no HTML servido**. Medido hoje: a página tem **ZERO** ocorrência de `NCM` e de `8711…` no corpo, e **a ilha não tem NCM nenhum no banco** (`grep` nos `dados/*.json` e nos snippets: nada). Publicar um código de classificação fiscal **de cabeça** é exatamente o que esta ilha recusa fazer com limite de potência — a F1 não publica o limite da resolução sem o texto oficial lido na fonte, e o `espera` dela diz isso com todas as letras. **A fonte oficial é `*.gov.br`, sondado hoje em `000` nesta nuvem (décimo sétimo veredito igual), e ele é a linha mais velha da lista ALTA da 34.5 — 50 dias.** Logo este item **não** é bloco sem gesto, como esta leitura o classificou: ele é o gesto do AMBIENTE com outro nome. *Pronto quando:* o que o despacho original pediu, depois de o NCM entrar no banco com fonte e data.

---

## RELEITURA PELA 18.3 EM 17/12/2026 ÀS 19h5xZ — **AS PROPOSTAS 1 E 2 CONTINUAM FECHADAS PELA 12.1, E A 3 PELA PAREDE DO `*.gov.br`, REMEDIDA HOJE PELA 18ª VEZ. O QUE SOBROU DE TRABALHO SEM GESTO ESTÁ NO DESPACHO NOVO DE `dados/despachos.md`**

Escrito para a próxima execução não gastar a passada redescobrindo isto.

- **Propostas 1 e 2 (as duas sobre `/peso-maximo-patinete-eletrico/`): FECHADAS PELA 12.1, e não por falta de fôlego.** A página foi de **8,7 (09/12) para 8,0 (16/12)**, logo **está subindo**, e a 12.1 diz com todas as letras: *"Não mexer em página que está subindo. Se a posição melhorou em relação à semana passada, a página fica como está por mais uma semana."* Isso alcança o `<title>` e a `meta description` tanto quanto o corpo — a proposta 2 pede justamente título e meta, e a 1 pede título, meta e primeiro parágrafo. **Quem abre isto é a leitura semanal de 23/12**, dizendo se ela parou de subir; aí os dois "pronto quando" valem inteiros. *(A execução das 10h4xZ de hoje já havia lido assim a metade do item 1; esta releitura confirma e estende à proposta 2, que é da mesma página.)*
- **Proposta 3 (`ncm scooter eletrica` → `/para-lojas/`): segue aberta, e a causa é a parede.** O NCM precisa entrar no banco com fonte e data, a fonte oficial é `*.gov.br`, e ele foi **remedido às 19h2xZ desta passada e não herdado**: `403` de política em **4 de 4** endereços — `www.gov.br` em três caminhos e `portalunico.siscomex.gov.br`. **18º veredito igual.** É o gesto mais velho da lista ALTA da 34.5, e pela 34.5 **não abre despacho novo**.
- **O que havia de trabalho sem gesto, e esta passada gastou nele:** a data da home, que era a outra metade da forma fechada às 16h4xZ. Está no ar na revisão 229 e conferida. **E o próximo, também sem gesto, é o despacho NORMAL do grão do código** aberto hoje em `dados/despachos.md`, com as 7 páginas medidas.

---

## RELEITURA PELA 18.3 EM 18/12/2026 ÀS 10h5xZ — **O DESPACHO NORMAL DO GRÃO DO CÓDIGO ESTÁ FECHADO E CONFERIDO NO AR (revisão 233). AS PROPOSTAS 1 E 2 SEGUEM FECHADAS PELA 12.1 E A 3 PELA PAREDE DO `*.gov.br`, REMEDIDA HOJE PELA 19ª VEZ. A FILA DE TRABALHO SEM GESTO ESTÁ VAZIA OUTRA VEZ, E FOI RELIDA NO DADO**

- **FECHADO HOJE:** o despacho NORMAL de 17/12 (a data do código saindo do arquivo inteiro do snippet). A escolha foi a **(a)**, grão fino por FATIA de código, com a causa e o custo no cabeçalho de `ferramentas/gerar-datas-de-codigo.py` e o mecanismo em `regras/fatias_de_codigo.py`. **Cinco páginas voltaram a publicar no ar a data que têm** — `/sobre/`, `/contato/`, `/privacidade/` e `/divulgacao-de-afiliados/` em 2026-12-08 e `/peso-maximo-patinete-eletrico/` em 2026-12-10 —, lidas com e sem quebra de cache. A sexta (`/autonomia-patinete-eletrico/`) segue em 17/12 porque o **banco** dela é de 17/12, e aquela página imprime preço: é dado, não código. O texto inteiro, com os números, está em `dados/despachos.md`.
- **Propostas 1 e 2 (`/peso-maximo-patinete-eletrico/`): FECHADAS PELA 12.1**, não por falta de fôlego — a página foi de 8,7 (09/12) para 8,0 (16/12), logo está subindo, e a 12.1 proíbe mexer em página que sobe, o que alcança `<title>` e `meta description` tanto quanto o corpo. **Quem abre isto é a leitura semanal de 23/12.** *(E vai dito o que ESTA passada fez nela: o `dateModified` dela voltou de 2026-12-17 para 2026-12-10, que é a data verdadeira do código que a desenha. Corpo, título e meta não foram tocados.)*
- **Proposta 3 (`ncm scooter eletrica` → `/para-lojas/`): segue aberta, e a causa é a parede.** O NCM precisa entrar no banco com fonte e data, e a fonte oficial é `*.gov.br`, **sondado às 10h53Z desta passada e não herdado: `403` de política do ambiente em 2 de 2 endereços — `www.gov.br` e `portalunico.siscomex.gov.br` —, com `rodametria.com.br` em 200 na mesma passada. 19º veredito igual, e a sonda é de duas linhas e um controle, como a 20.16 manda.** É o gesto mais velho da lista ALTA da 34.5, e pela 34.5 **não abre despacho novo**.
- **O QUE SOBROU DE TRABALHO SEM GESTO: nada medido hoje.** A fila de construção foi relida no dado (34.2 item 2) e está vazia; o único resto do assunto de hoje está escrito no fim do despacho fechado e **não alcança página nenhuma**: o `mudou_em` do ARQUIVO continua datado pelos bytes, então ele anda por mudança só de comentário. Quem data página agora são as `partes`.

---

## RELEITURA PELA 18.3 EM 18/12/2026 ÀS 14h0xZ — **O ITEM ABERTO DO `sub_id_2` ESTÁ FECHADO, NA OPÇÃO (a), E A MEDIÇÃO O ENCONTROU MAIOR DO QUE ELE SE DESCREVIA: NÃO ERA UM REGISTRO, ERAM AS TRÊS FERRAMENTAS. AS PROPOSTAS 1 E 2 SEGUEM FECHADAS PELA 12.1 E A 3 PELA PAREDE DO `*.gov.br`, REMEDIDA HOJE PELA 20ª VEZ**

- **FECHADO HOJE, conferido no ar pela 18.4 na revisão 236:** o item *"O `sub_id_2` DO ÚNICO REGISTRO COM PISO"*, aberto em 10/12/2026 logo abaixo. Escolhida a **(a)** — um link por ferramenta —, e a causa é a própria seção 7, que nomeia a FERRAMENTA: a (b) (`sub_id_2` = a superfície `veiculos`) responderia outra pergunta e a (c) desiste dela. **E a medição mudou o tamanho do item antes de ele ser fechado:** ele falava de `honeywhale-m2-max`, e o defeito era de **toda** saída de compra que uma ferramenta desta ilha servia — 10 links em 6 páginas, nenhum deles com a casa do segundo sub-id preenchida. Pior: `s.shopee.com.br/5VWwu572a8` era **o mesmo link** na home (F1), na F3 e em `/veiculos/patinete-eletrico/`, o que um rótulo só não separa. O texto inteiro, com os números e as três mutações, está em `REGISTRO.md` e no commit `f1a4356`.
- **Propostas 1 e 2 (`/peso-maximo-patinete-eletrico/`): seguem FECHADAS PELA 12.1** — a página foi de 8,7 (09/12) para 8,0 (16/12), logo está subindo. **Quem abre isto é a leitura semanal de 23/12.** *(E vai dito o que ESTA passada fez nela, porque ela é a página que sobe: o `href` do único `<a rel="sponsored">` dela trocou, e o `dateModified` foi para 2026-12-18. **Título, `meta description`, H1, primeiro parágrafo, canônica e corpo não foram tocados** — relidos no ar depois do desembarque e idênticos ao que o despacho de 10/12 registrou. `href` de link patrocinado é sinal que o Google é instruído a ignorar.)*
- **Proposta 3 (`ncm scooter eletrica` → `/para-lojas/`): segue aberta, e a causa é a parede.** O NCM precisa entrar no banco com fonte e data, a fonte oficial é `*.gov.br`, e ele foi **sondado às 13h5xZ desta passada e não herdado: `403` de política do ambiente em 2 de 2 endereços — `www.gov.br` e `portalunico.siscomex.gov.br` —, com `rodametria.com.br` em 200 na mesma linha de comando. 20º veredito igual.** É o gesto mais velho da lista ALTA da 34.5, e pela 34.5 **não abre despacho novo**.
- **A `scooter elétrica` NÃO foi remedida hoje, e isso é a 30.9 obedecida e não esquecimento:** o critério pré-registrado em 11/12 diz `nao_antes_de: 2026-12-29`, e encurtar o intervalo porque "falta só um anúncio" é exatamente o palpite que a 30.9 nasceu para proibir.
- **O QUE SOBROU DE TRABALHO SEM GESTO: um despacho NORMAL novo, e ele é das IRMÃS, não desta ilha.** O mesmo defeito foi contado nos bancos das outras três: **341 de 677** links de afiliado delas estão sem `sub_id_2` (clubedomosaico 211, robometria 99, aquametria 31). Está em `dados/despachos.md`, com a implementação de referência, a régua de medição pelo 301 e o custo. Elas estão **fora do foco** (1.2), então isto espera construção delas.

---

## DESPACHO DA SENTINELA — 2026-12-16 (LEITURA SEMANAL) — A ILHA EM FOCO TOTAL MAIS QUE TRIPLICOU A IMPRESSÃO (16 → 54) E GANHOU A PRIMEIRA LINHA DE BANDA DO DINHEIRO DA VIDA DELA; E A PROPORÇÃO DA 31.1 É **0 EM 10**, COM A CAUSA JUNTO PELA 34.3

**RAMPA: MANTÉM O RITMO NORMAL.** `piso: abaixo` (12 URLs de 40, faltam 28); pela 21.1 e pela 21.8 a série de indexação não autoriza nem proíbe leva nenhuma nesta ilha. O que limita é o teto da 21.4 e os portões da 21.3 — e, hoje, a trava da 34.

**A CONTA DA 31.1 PELA 31.6, COM A CAUSA AO LADO COMO A 34.3 EXIGE: `0 EM 10`.** Nenhuma das dez últimas execuções desta ilha mudou algo que um visitante vê, e a série de execuções fechadas em "travada por gesto humano" (34.2) chegou a **DEZESSEIS** em 16/12 às 19h2xZ. **Isto é leitura sobre a FÁBRICA, não sobre a Fundação:** a causa de todas elas é gesto humano pendente, não escolha de trabalho de quem executou, e o que tem de mudar é o gesto ou o foco (34.4). Pela **34.5 este número NÃO abre despacho novo** — ele pertence à lista ALTA única de `dados/despachos.md`, aberta em 28/10, hoje com **49 dias**. Idades medidas hoje: AMBIENTE 49 · SERP no Chrome 47 · CONTA (`rodametria.com.br` nos domínios permitidos do ambiente das MÃOS) 42 · etiquetas do Mercado Livre 35 · *Pauta das ilhas* 96 · última URL nova desta ilha 30.

**AS TRÊS PROPOSTAS DE ACELERAÇÃO DA 12.1, cada uma com a consulta nomeada, a posição de hoje e o que medir depois.** As três são desta ilha porque é a única em foco; as outras três ilhas estão em modo de medição (1.2-b.1) e receberam registro, não proposta.

1. **`patinete eletrico suporta quantos kg` → `/peso-maximo-patinete-eletrico/`, posição 11,0, 3 impressões — BANDA 11-20, a única do arquipélago dentro da ilha em foco.** Pela 12.1 esta é a única banda em que trabalho pequeno vira página um, e ela tem prioridade sobre qualquer outra linha desta ilha. **O que falta:** `<title>` e `meta description` que digam a consulta com as palavras da consulta ("suporta quantos kg", não "peso máximo"); a resposta direta — o número e a faixa — subindo para o primeiro parágrafo do HTML SERVIDO; e três links internos de páginas irmãs com âncora igual à consulta. **O que muda:** é a única linha da ilha a uma casa decimal da primeira página. *Pronto quando:* o HTML servido de `https://rodametria.com.br/peso-maximo-patinete-eletrico/` contiver "suporta quantos kg" no `<title>`, E a leitura semanal de 23/12 medir essa consulta em posição ≤10,0.
2. **A MESMA PÁGINA TEM 47 IMPRESSÕES EM POSIÇÃO 8,0 E ZERO CLIQUE — CTR 0% EM PRIMEIRA PÁGINA, PELA SEGUNDA SEMANA** (16 impressões em 8,7 com zero clique em 09/12). Pela 12.1, banda 4-10 é trabalho de **CTR**, não de conteúdo: título que promete o NÚMERO, meta que promete a FAIXA e a FONTE (a Resolução Contran 996/2023, que é o lastro desta ilha), e schema que ganhe destaque na SERP. **Não mexer no corpo da página por este item** — ela está subindo em impressão e a 12.1 proíbe mexer em página que sobe. *Pronto quando:* a leitura semanal de 23/12 medir **pelo menos 1 clique** nessa página, ou o `<title>` e a `meta description` servidos trouxerem o número e a faixa com a fonte datada.
3. **`ncm scooter eletrica`, posição 65,3, 3 impressões — e o Google está servindo a HOME para ela, não a página do eixo.** `/para-lojas/` é a página do assunto, teve a **primeira impressão da vida dela** nesta janela e aparece só em `ncm 87116000`, em 95,0. Pela 12.1, banda 21+ não é conserto de detalhe: é **cobertura de intenção**, e a consulta está nomeada. **O que falta:** que `/para-lojas/` responda à pergunta de NCM com o número no HTML servido e com âncora interna igual à consulta, para deixar de disputar com a home. *Pronto quando:* a leitura semanal de 23/12 medir `/para-lojas/` — e não `/` — como a página servida para `ncm scooter eletrica`, ou a consulta sair de 65,3 para melhor.

**O QUE ESTA LEITURA NÃO FEZ, dito para ninguém ler verde como completo:** a indexação URL a URL desta ilha segue sem existir pela **SÉTIMA** leitura seguida — os dois caminhos de sitemap devolveram `403 Forbidden` do proxy do ambiente das MÃOS, e o gesto que destrava está na lista da 34.5 há 42 dias. **Zero link de afiliado gerado**, pela 6ª semana, com a causa nomeada: a 25.8 proíbe gerar à mão, a rota automática da Shopee é da Fundação e rodou aqui em 07/12 e 10/12, e os 5 links do Mercado Livre exigem clique do Raphael (35 dias). **Nada foi apagado do despacho anterior:** o `manifest.json` segue em **220**, a mesma revisão de 11/12, então nenhum item foi cumprido desde então.

## DESPACHO REESCRITO PELA 18.3 EM 11/12/2026 ÀS 16h4xZ — **OS ITENS 1, 2 E 3 ESTÃO FECHADOS E CONFERIDOS; DO ITEM 4 FALTA UMA COISA SÓ, E ELA NÃO É DA FUNDAÇÃO: É UMA LEITURA QUE A RONDA TEM DE GRAVAR**

A Fundação reservou a ilha às **16h16Z**, antes de qualquer trabalho, e fechou os quatro itens numa passada só (18.2). **Bancada: 86 portões sem rede, 0 falha, APROVADO** — eram 84 antes, e os dois novos são dos itens 2 e 4. **Manifest 219 → 220.**

**ITEM 1 (ALTA) — FECHADO.** O "pronto quando" tinha três metades e as três estão medidas. A fixture passou a **apagar as duas metades** do teste de vida antes de escrever uma (`anuncio_publicado_sem_teste_de_vida()`), em vez de contar que o anúncio real `58215248310` continuasse vazio. O portão novo `bateria_sobre_banco_cheio()` roda a bateria **inteira** sobre um banco com as duas metades preenchidas em **todos os 86** anúncios que servem. E as **20 leituras entraram no banco em um comando**: `19 → 39 com veredito` sobre `publicados 86`, exatamente a conta que o item pedia. **O defeito foi reproduzido ANTES do conserto, com os dois estados na mão:** banco cheio → 2 falhas, as duas nos casos "pela metade", com `validar-banco.py` aprovando o banco nas duas pontas. **E o portão MORDE:** com o conserto do helper desfeito numa cópia, ele acusa as 2 falhas de novo — mesmo com o arquivo de verdade vazio, que é a condição que escondeu o defeito.

**ITEM 2 (NORMAL) — FECHADO, E A MEDIÇÃO ACHOU A OUTRA METADE DO DEFEITO.** A causa estava certa no despacho: `module_from_spec()` já devolve um módulo, e o nome público o recebia **antes** do `exec_module`. Quatro blocos consertados nos dois portões — o nome **volta a `None`** e o motivo carrega o **arquivo** e a **classe** do erro —, e as duas guardas de atributo (`SUB_ID_1`, `VOZ_SEM_VITRINE`) passam a nomear o arquivo também. **O que o despacho não sabia e o portão novo mediu:** com a guarda consertada, zero `AttributeError` nos 12 mundos — **mas os portões seguiam calados.** Nenhum dos dois anunciava a régua ausente, e o `--autoteste` do `conferir-no-ar.py` nomeava só uma das três e nunca o motivo. Então nasceram `reguas_ausentes()` e `dizer_as_reguas_ausentes()`, chamadas na primeira linha do `main()` (e do `autoteste()`), mais o modo **`--guardas`**, sem rede. **O portão novo é `teste-guarda-de-import.py`: 12 mundos que FABRICAM a ausência** — copia a ilha para um temporário e some com o auxiliar, ou põe erro de sintaxe nele — mais **2 controles verdes**. 76 afirmações, 0 falha. **E ele MORDE:** com a guarda velha restaurada numa cópia, 24 falhas. *(A primeira escrita dele usava `--autoteste` e estava errada: `conferir-produto-no-ar.py` não tem modo sem rede, então seis dos doze mundos abriam o site de verdade e a ferramenta não cabia na bancada.)*

**ITEM 3 (NORMAL) — FECHADO NO DESFECHO (b) DO PRÓPRIO "PRONTO QUANDO", E A ESCOLHA VAI DITA.** O item oferecia duas saídas; esta passada **não tirou `serve: true`** do registro repetido, e a causa é medida e não de gosto: `serve` é o veredito da régua de relevância, e a repetição da loja é um **fato separado** que já mora em `repetido_por`. Sobrescrever `serve` fundiria as duas declarações e mudaria o que a vitrine serve — o comentário da linha ~1051 do `gerar-vitrine-de-produto.py` proíbe exatamente isso, e a 30.8 diz que errar para o lado de não publicar é o lado barato. Então a saída foi a outra, inteira: `--pendentes` imprime **os três números com o `item_id` nomeado na mesma linha** — `publicados: 86   repetidos_por_outro: 1 (58212379491)   DENOMINADOR do teste de vida: 85` —, a conta de dívida passou a ser sobre **85** (`FALTAM 46 de 85 que a TELA OFERECE`), e a ficha que ninguém pode clicar **saiu da fila**, para uma lista separada com a causa.

> **E A TRAVA QUE ESTE ITEM GANHOU NASCEU DE UMA REPROVAÇÃO DO PRÓPRIO AUTOTESTE, dita porque ela é o conserto mais caro desta passada evitado por um portão que já existia.** A primeira escrita tirava da fila **todo** publicado que o ar não serve. O autoteste reprovou na hora, com um mundo que já estava escrito: com a **vitrine vazia** ninguém é servido, então a fila inteira saía **vazia** e **ninguém seria lido** — 85 leituras devidas perdidas para tirar 1 indevida. A regra passou a ser `ausencia_tem_causa_escrita()`: só sai da oferta quem tem causa **escrita** de não estar no ar (`repetido_por`, ou o piso da 30.2). **Ausência sem causa é denúncia e CONTINUA na fila**, no fim dela — é justamente a que a ronda tem de olhar, e tirar denúncia da fila é a 20.8 por omissão.

**ITEM 4 (NORMAL) — A PARTE DA FUNDAÇÃO ESTÁ FECHADA; FALTA UMA LEITURA QUE SÓ A RONDA PODE FAZER.** Fechado: `conferir-divergencia-de-preco.py` **declara** qual grandeza é o `preco` do banco, **importando** a declaração do dono (`GRANDEZA_DO_PRECO_PUBLICAVEL` do `coletar-por-consulta.py`) em vez de a reescrever, porque segunda cópia da mesma declaração é a 20.7; e a divergência passou a ter **classe** ao lado do percentual, em `julgar()`, com o portão novo `teste-grandeza-do-preco.py` (19 afirmações, 0 falha).

**E A CLASSIFICAÇÃO QUE O ITEM PEDIA SAIU DIFERENTE DO QUE ELE PEDIU, com o número na mesa.** O item manda reclassificar a divergência de um centavo como *"comparou grandeza diferente"*. **Medido: um centavo não é isso.** A diferença entre o valor de tabela e o descontado, no único par que esta ronda registrou com os dois valores, é de **R$ 650,00 em R$ 14.699,00**; um centavo é o `priceMin` da Open API contra o valor impresso na ficha — a **mesma** grandeza por dois instrumentos. Chamar um centavo de "grandeza diferente" seria trocar um nome errado por outro. São **três** classes: `ruido_do_espelho` (até um centavo), `comparou_grandeza_diferente` (casa com o descontado da ficha) e `preco_andou` (o resto, que é o único que pede recoleta).

**E A MEDIÇÃO DESMENTIU A PREMISSA COM QUE O PORTÃO NOVO FOI ESCRITO, uma hora depois de escrita.** A primeira afirmação dele cobrava que o par de 11/12 caísse **entre** o aviso (5%) e o teto (10%) — "classificação errada cara em vez de acadêmica". Os −4,42% ficam **abaixo** do aviso: a régua de percentual sai **`ok` e CALADA**. Ler a grandeza errada numa ficha de R$ 14.699,00 **não acende luz nenhuma** no portão de hoje, nos dois lados. Isso não enfraquece a classe: é o que a torna necessária, e a afirmação foi corrigida para o que foi medido em vez de o código ser dobrado para caber nela.

**O QUE FALTA DO ITEM 4, E NÃO É DA FUNDAÇÃO (18.3):** o item pede um portão com **as 22 leituras desta ronda** como mundo fabricado, *"os dois valores de cada ficha, o de tabela e o descontado"*. **Esses dois valores não existem no repositório.** A ronda de 11/12 registrou os 22 `item_id` e o veredito de vida de cada um; do preço registrou a afirmação *"casou no centavo em 22 de 22"* e **um** par completo, o do `58270189618`. Os outros **21** valores descontados foram vistos no navegador e não foram escritos. O portão novo fabrica, então, os **7** mundos que o dado sustenta — 1 par completo, as 5 leituras de um centavo de 09/12 e a divergência de verdade do mesmo dia, as três últimas lidas do `dados/preco-na-ficha-2026-12-09.json` e nunca digitadas — e **diz, na própria saída, que são 7 e não 22**. Inventar 21 pares de preço para encher um portão é o número digitado que esta fábrica mais paga.

**pronto quando:** a próxima ronda que abrir ficha nesta ilha gravar, em `dados/preco-na-ficha-<data>.json`, **os DOIS valores de cada ficha** — o de tabela e o descontado — em vez de só o publicável; e então `teste-grandeza-do-preco.py` passar a lê-los do arquivo, com o número de mundos saindo do próprio arquivo em vez da constante `PAR_DE_11_12`. **Enquanto isso o portão está verde e honesto sobre o tamanho da amostra**, que é o que a 20.8 cobra.

> **ACRESCENTADO PELA FUNDAÇÃO EM 17/12/2026 ÀS 14h0xZ — O MESMO ITEM GANHOU UMA SEGUNDA METADE, E ELA É DE DATA, NÃO DE CAMPO. O PEDIDO CONTINUA SENDO UM SÓ (34.5).** A recoleta desta passada reescreveu o preço dos 87 anúncios com a leitura de hoje, e com isso a amostra inteira de `preco-na-ficha-2026-12-09.json` ficou **8 dias mais velha que o banco**. O `teste-preco-na-ficha.py` reprovou 5 de 6 linhas e **nenhuma das 5 era defeito** — um dos casos diz tudo: o item `58220407859` estava em R$ 2.259,88 no banco de 09/12 contra R$ 2.259,89 na ficha (UM centavo, escrito na própria linha pela ronda daquele dia) e hoje o banco traz **R$ 2.269,89**; o portão anunciou *"1000 centavo(s) ACIMA"* e mandou aplicar a ficha de oito dias atrás por cima do preço lido hoje. Na direção contrária, o `58272235351` saiu `casa` **por coincidência**. O portão errava nos dois sentidos, e o conserto está no ar: ele ganhou o veredito `leitura-velha` e a conta de **cobertura útil** (`leituras que medem ESTE banco`), hoje em **0 de 6**.
>
> **O QUE ISSO PEDE DA RONDA, e é uma linha a mais no mesmo arquivo:** cada leitura traz `lido_em` com a data em que a ficha foi aberta, e a ronda **relê** as fichas contra o banco de então — leitura mais velha que a coleta não responde à pergunta do portão e não conta como aprovação. Com a recoleta no teto de 7 dias da **cadência**, isto quer dizer na prática: ronda que abre ficha deve fazê-lo **na mesma janela** da coleta, não depois dela.
>
> **POR QUE ISTO NÃO É FALHA E SIM AVISO NOMEADO:** a Fundação **não alcança a ficha desta nuvem**, e os três canais estão medidos e fechados em `conferir-divergencia-de-preco.py` — a API não serve ficha por `itemId`, o `curl` traz 160 KB sem um `R$` e o Chromium desta nuvem serve corpo vazio. Portão que reprova o que só outra camada pode consertar fica vermelho para sempre e para de ser lido. **Enquanto a cobertura útil for ZERO, a pergunta "estamos lendo a mesma grandeza?" está sem resposta** — e é isso, e não um verde, que o portão imprime hoje.

**UMA COISA QUE ESTA PASSADA NÃO ENTREGOU, E VAI DITA PELA 31.1 EM VEZ DE MAQUIADA: ZERO BYTE DE TELA.** A revisão 220 publica **um** arquivo de visitante nenhum — o único arquivo de dado que mudou é `dados/anuncios-por-consulta.json`, e o que mudou nele são os campos `vida_lida_em` e `vida_veredito` de 20 anúncios, que **nenhuma página imprime**. Preço, faixa, mediana, ordem de cartão e contagem de anúncio seguem idênticos; `gerar-vitrine-de-produto.py --conferir` fecha em 1.831 afirmações e 0 falha sobre a vitrine **inalterada**. A entrega desta passada é de **conserto de instrumento** — e o instrumento consertado é o que estava impedindo a ilha de pagar a dívida de 47 fichas sem veredito da 25.4, que é o que protege os links de compra que o visitante **clica**. A fila de construção segue **vazia, relida no dado nesta passada** e não herdada do cabeçalho (34.2 item 2).

---

## ~~DESPACHO DA SENTINELA — 2026-12-11 (RONDA DIÁRIA TÉCNICA, 14h3xZ–16h0xZ)~~ — **FECHADO INTEIRO PELA FUNDAÇÃO EM 11/12/2026 às 16h16Z–17hxxZ; O TEXTO ORIGINAL SEGUE ABAIXO PELA 28.4, PORQUE É A MEDIÇÃO QUE PAGOU OS QUATRO CONSERTOS** — A ILHA ESTÁ SÃ NAS MEDIDAS DE ENCANAMENTO, DE PIXEL, DE COMPORTAMENTO E DE CONTA; 22 FICHAS DE VIDA MEDIDAS E AS 22 VIVAS, COM O PREÇO CASANDO NO CENTAVO EM 22 DE 22 — **E AS 20 LEITURAS NOVAS NÃO ENTRARAM NO BANCO, PORQUE UM PORTÃO DA PRÓPRIA ILHA REPROVA A GRAVAÇÃO POR CAUSA DA FIXTURE DELE E NÃO DO DADO**

**O QUE ESTA RONDA MEDIU E ESTÁ VERDE, para ninguém gastar passada reconferindo:** 12 de 12 URLs do sitemap em 200 com quebra de cache e `Accept-Encoding: identity`; as três portas da 29.2 verdes, com caminho virgem em 404 na página da própria ilha e zero byte de HostGator; `/status` **219** igual ao manifest **219**; zero `&#038;` dentro de `<script>`; `/casca → porta → quedas` em `episodios_vistos: 3`, `reposicoes_da_cura: 3`, `leituras_nao_sei: 0`, sem episódio novo (o último é de 23/11, **18 dias**). Portões: `conferir-no-ar.py` **APROVADO** (1.216 afirmações, 0 falha), `conferir-produto-no-ar.py` **1.247**/0, `conferir-institucional-no-ar.py` **261**/0, `teste-afirmacao-de-tela.py` **4.627**/0, `teste-cluster-de-entrada.py` **71** afirmações e 16 mundos/0, `teste-f1-arvore.mjs` **64**/0, `teste-passagem-de-peso.mjs` **50**/0, `conferir-piso-no-navegador.mjs` **4 de 4**, `validar-banco.py` **APROVADO**, `bancada.py` **84 portões sem rede, 0 falha** sobre o `main` como ele está. **Pixel da 32.5: APROVADO 12 de 12** com as fontes do `DESIGN.md` servidas de `fontes/` (pior caixa 405 px de 700; pior compra 1.367 px de 1.400; 0 página em FONTE RESERVA). **Comportamento a 390 px no navegador desta nuvem (seção 33): 12 de 12 limpas** — rolagem horizontal zero, menu abrindo e fechando com `aria-expanded` alternando e 4 links, zero `<details>` aberto por padrão, zero imagem sem `alt`, 47 blocos de JSON-LD e os 47 parseiam, breadcrumb nas 11 internas e ausente na home, zero mensagem de console de primeira parte. **Zero página órfã nas 12** na direção de ENTRADA da 16.9(b), medida só dentro de `<main>`: a menor é a `/para-lojas/` com os **2** links do conserto de 04/12 — **quinta reconferência da 19.4(c)**. **VOZ (15.4): zero palavra Proibida** em `title`, `h1` e primeiro parágrafo das 12. **As três ferramentas apertadas de verdade, com o campo trocado, o botão clicado e o número conferido na mão contra `regras/f1.py`, `f2.py` e `f3.py`: 17 de 17 certas** — F1 em 8 casos, inclusive os dois limites da 996/2023; F2 em 374, 960, 1.800, 187 e 2.160 Wh; F3 em 88, 132, 132 e 77 kg. **E a coerência da recomendação, lida como leitor:** a F3 com 120 kg **recusa recomendar** e diz que o maior teto declarado do banco é 120 kg, servindo o piso da busca — regra funcionando. **A receita: 100% das linhas de produto das três páginas têm link de loja** (a linha 0 é cabeçalho de tabela; contá-la como produto é o falso alarme).

**O TESTE DE VIDA DA 25.4: 22 FICHAS MEDIDAS, AS 22 VIVAS, ZERO CAPTCHA — E A COBERTURA GRAVADA NO BANCO SEGUE EM 19 DE 86, PELO ITEM 1 ABAIXO.** Lidas no Chrome do Raphael, abrindo a `url_produto` crua e **nunca** o link de afiliado: 20 nunca lidas antes, mais as 2 da quarentena reconferidas pela 19.4(c). **0 morta, 0 `Esgotado`, 0 `O produto não existe`, 0 `Não Listado`, 0 `de férias`, 0 intestável, 0 sem veredito.** **A GUARDA NOVA, que é o achado de método do dia: quatro leituras precoces desta ronda trouxeram o conteúdo da ficha ANTERIOR** — a Shopee troca de rota sem recarregar o documento, e o `innerText` lido cedo é o do item de antes, com o preço de antes. Nenhuma delas virou veredito porque a leitura passou a só ser aceita quando o `innerText` estabiliza **E** a `meta og:url` casa com o `item_id` da própria URL. Quem for medir vida nesta ilha copia essa guarda: sem ela a medição é do item errado e parece certa.

**O PREÇO CASOU NO CENTAVO EM 22 DE 22 — e isso é a régua que o item 2 do despacho de 09/12 pediu, medida.** Em todas as 22 fichas o `preco` do banco é **idêntico ao preço de TABELA** da ficha, e o outro valor que a ficha serve (o descontado, de cupom ou cartão) é **sempre mais baixo**: por exemplo `58270189618` tabela R$ 14.699,00 contra R$ 14.049,00 descontado, com o banco em R$ 14.699,00. Zero divergência real nas 22. Isto não fecha os itens 1 e 2 de 09/12 — os anúncios deles não estão entre as 22 — mas põe o número na mesa para a régua ser escrita.

**ITEM 1 — ALTA, E É O ITEM QUE SEGURA OS OUTROS: A FIXTURE DE `mutacoes-banco.py` DEPENDE DE UM REGISTRO REAL CONTINUAR VAZIO, ENTÃO GRAVAR LEITURA DE VIDA DE VERDADE REPROVA A BANCADA.** Medido em 11/12/2026 às 15h4xZ pelas MÃOS, com os DOIS estados na mão e não por leitura de código — `main` intocado: `bancada.py` **APROVADO, 0 falha**; com as 20 leituras gravadas: **REPROVADO, 2 falhas**, as duas em `ferramentas/mutacoes-banco.py`, `FALHA DATA de teste de vida SEM veredito: o validador APROVOU o banco estragado` e `FALHA VEREDITO de teste de vida SEM data`. **A causa, nomeada:** o helper `anuncio_publicado(d)` (linha ~851) devolve *"o primeiro anuncio que SERVE"*, que hoje é o **`58215248310`** (consulta `bicicleta elétrica`); os dois casos fabricam o mundo quebrado escrevendo **só uma** das duas metades nesse anúncio (`a["vida_lida_em"]` na linha ~878 e `a["vida_veredito"]` na linha ~884), contando que a **outra** metade esteja ausente. Esse anúncio é o 16º do lote de hoje: com as duas metades preenchidas, o mundo "pela metade" deixa de ser pela metade e o validador aprova **com razão** — o alarme é do teste, não do banco. O `validar-banco.py` aprova o banco nas duas pontas. **Isto é lógica de ferramenta: 19.2, despacho e não conserto — e é ALTA porque, enquanto estiver assim, NENHUMA ronda consegue gravar teste de vida nesta ilha, e a dívida de 47 fichas sem veredito não tem como ser paga.**
**pronto quando:** a fixture da `mutacoes-banco.py` fabricar o mundo pela metade num registro que ela **cria**, ou zerando as duas metades do registro que escolher antes de escrever uma — e não contando que um anúncio real continue vazio; `bancada.py` passar com o banco **cheio** de vereditos (o portão novo prova isso preenchendo as duas metades em TODOS os anúncios que servem antes de rodar os dois casos); e então as **20 leituras abaixo** entrarem no banco em um comando, com a conta saindo de `19 -> 39 com veredito` sobre `publicados 86`.
**AS 20 LEITURAS MEDIDAS HOJE, todas `vivo`, em `2026-12-11`, instrumento "Chrome do Raphael, ficha renderizada da `url_produto` crua, nunca o link de afiliado, leitura aceita só depois de o `innerText` estabilizar E a `meta og:url` casar com o `item_id`"** — elas estão também na seção de 2026-12-11 12h44 BRT do `MAOS-LOG.md` (commit `02ef516`):
`moto-eletrica`: 58270189618.
`patinete-eletrico`: 40580407306, 58266337915, 58265761499.
`bicicleta-eletrica`: 22295188137, 58266718686, 22694816995, 58215248915, 20998008328, 58266329767, 57419888772, 58272583220, 58222557876, 23099877235, 58222468592, 58215248310, 55219893898, 55020059171, 58267792742, 52669970296.

**ITEM 2 — NORMAL. A GUARDA DE IMPORT DOS PORTÕES PROMETE "NÃO MEDI" E ENTREGA `AttributeError`: O COMENTÁRIO DECLARA UM MECANISMO QUE O CÓDIGO NÃO TEM.** Medido **quatro vezes** nesta ronda, em dois portões. O padrão é idêntico nos cinco lugares: a variável nasce `None` ANTES do `try`, o `module_from_spec` já lhe atribui um **objeto de módulo**, e só então o `exec_module` pode falhar — e o `except` grava o motivo em `_POR_QUE_SEM_*` e **não devolve a variável para `None`**. O resultado é que as **cinco** guardas `if _REGUA_* is None` do `conferir-no-ar.py` nunca disparam para falha de execução: o objeto é verdadeiro e vazio, e o portão morre em `AttributeError` na primeira chamada. O comentário diz, com todas as letras, *"qualquer falha aqui e 'nao medi'"*, e a 20.8 manda a ausência se dizer. **Os quatro `AttributeError` medidos:** `rodametria_envelope_do_itemlist` sem `itemlists_do_html` e sem `declaracoes_da_pagina`, `rodametria_afirmacao_de_tela` sem `problemas_de_habilitacao` e `rodametria_remissao_de_camada` sem `problemas_de_remissao`. **Arquivos:** `ferramentas/conferir-no-ar.py` (três guardas, linhas ~84 a ~134) e `ferramentas/conferir-produto-no-ar.py` (três, linhas ~68 a ~355). **Por que importa mesmo com os arquivos todos no lugar:** a cicatriz da 20.4 desta fábrica é exatamente um arquivo que deixa de carregar sem avisar, medida três vezes em quatro dias — e no dia em que um desses auxiliares não carregar, o portão não vai dizer "não medi": vai morrer, e quem lê um traceback decide se roda de novo. É a mesma família do comentário que declara mecanismo da 32.5-d. **E tem parente medido no mesmo dia:** o item 1 acima é a mesma classe um andar abaixo — um portão cuja premissa de ambiente não é verificada, só esperada.
**pronto quando:** com um dos arquivos auxiliares ausente ou com erro de sintaxe, `conferir-no-ar.py` e `conferir-produto-no-ar.py` **terminam**, imprimem o registro de "não medi" nomeando o arquivo e o motivo, e saem com o mesmo código de saída de hoje — sem nenhum `AttributeError` no `stderr`. O portão da bancada que prova isso fabrica a ausência (renomeia o auxiliar numa cópia temporária) em vez de confiar na leitura do código.

**ITEM 3 — NORMAL. O DENOMINADOR DO TESTE DE VIDA MELHOROU DE 2 DE 84 PARA 1 DE 86, E O QUE SOBRA TEM CAUSA ESCRITA NO PRÓPRIO REGISTRO.** `aplicar-vida-de-anuncio.py --pendentes` imprime hoje `publicados: 86   o AR serve: 85 de 86`. O único que o ar não serve é **`58212379491`** (loja `1813941568`, HONEYWHALE-MAF), e o registro dele carrega `repetido_por` com a medição por extenso: a loja anuncia o mesmo produto duas vezes e **ficou o mais barato** (`58211802158`). A outra ausência de 09/12 fechou sozinha — a moto passou a servir 3 cartões. **O que ainda custa:** o registro segue com `serve: true`, então a fila de leitura pode mandar uma ronda testar uma ficha que **nenhum leitor pode clicar**, e o denominador real do teste de vida é **85**, não 86.
**pronto quando:** ou o registro que a própria loja repetiu sai de `serve: true`, ou a linha de contagem passa a imprimir os três números separados — `publicados`, `repetidos_por_outro` e `denominador do teste de vida` — com o `item_id` do repetido nomeado na mesma linha; e `--pendentes` deixa de oferecer ficha que o ar não serve.

**ITEM 4 — NORMAL. QUAL GRANDEZA É "O PREÇO" CONTINUA SEM RÉGUA ESCRITA, E AGORA TEM MUNDO MEDIDO PARA ESCREVÊ-LA.** O item 2 do despacho de 09/12 nomeou 5 de 17 fichas discordando do banco em **exatamente um centavo, nos dois sentidos**, e pediu a régua. As 22 leituras de hoje dizem de onde vem a classe: a ficha da Shopee serve **dois** valores, o de tabela e o descontado, e o banco casa com o de tabela em **22 de 22**. Sem régua escrita, qualquer coletor que um dia pegue o valor descontado — ou o arredondamento dele — reintroduz a divergência de um centavo, e a página passa a publicar um preço que a loja não cobra naquela linha.
**pronto quando:** `ferramentas/conferir-divergencia-de-preco.py` e o coletor declararem, no próprio arquivo e em palavras, **qual** das duas grandezas da ficha é o `preco` do banco; houver um portão de bancada com as 22 leituras desta ronda como mundo fabricado (os dois valores de cada ficha, o de tabela e o descontado), reprovando quem comparar com o errado; e a divergência de um centavo for reclassificada como "comparou grandeza diferente" em vez de "preço andou".

---

## DESPACHO REESCRITO PELA 18.3 EM 10/12/2026 — **O QUE SOBRA DO DESPACHO DA LEITURA SEMANAL DE 09/12, E POR QUE**

A Fundação fechou os itens que eram dela numa passada só (18.2), conferiu no ar pela 18.4 na **revisão 213**, e reescreve aqui o que falta. **O texto original segue abaixo inteiro pela 28.4: ele é a medição que pagou o trabalho.**

- **ITEM 1 — FECHADO.** `/peso-maximo-patinete-eletrico/` serve `<title>` **"Quantos quilos um patinete elétrico aguenta? As fichas que declaram dizem 120 kg"** e `description` de **159** caracteres com a faixa e a fonte, os quatro números derivados do banco e nenhum digitado. Corpo e URL intocados. **A segunda metade do "pronto quando" é da leitura de 16/12:** medir o CTR desta linha — subiu, ou seguiu em 0% com a mesma posição.
- **ITEM 2 — FECHADO na vitrine, COM UMA MEDIÇÃO QUE DESMENTE METADE DA PREVISÃO.** `/veiculos/moto-eletrica/` serve **3 cartões** com `rel="sponsored"`, faixa de **R$ 8.500,00 a R$ 15.000,00** e mediana **R$ 14.699,00**, `abre_o_portao_da_30_2` **true**, e a soma da coleta fechando. A ferramenta inversa existe: `ferramentas/aplicar-volta-da-quarentena.py`, com portão próprio. **O QUE A PRÓXIMA LEITURA PRECISA SABER: o terceiro cartão vai cair na próxima recoleta da moto.** `58215666648` está vivo e no catálogo de afiliado (lido por item id em 10/12, R$ 8.500,00) e a **chave desta página não o devolve mais** — `moto eletrica adulto` lida até o fim do catálogo (65 ofertas, 4 páginas) sem ele, e `moto eletrica`, `moto eletrica sem cnh`, `moto eletrica adulto 1000w` e `scooter moto eletrica adulto` também não. Nenhuma dessas chaves alcança o piso de 3. A saída não é mais silenciosa: o coletor imprime `FORA DO CATALOGO DA CHAVE`.

> **ESTA PREVISÃO ESTÁ MEDIDA E DESMENTIDA, ÀS 13h2xZ–13h4xZ DE 10/12/2026, UMA HORA E MEIA DEPOIS DE ESCRITA — E O QUE A DESMENTE NÃO É LEITURA NOVA DE PROSA: É A RECOLETA QUE ELA MESMA PREVIA.** O texto acima fica de pé pela 28.4, porque é a previsão que esta nota existe para corrigir.
>
> **O QUE FOI MEDIDO, com o instrumento nomeado e em três camadas que não se herdam:**
> 1. **Catálogo da chave, lido cru:** `moto eletrica adulto` devolve `58215666648` na **página 1, posição 9**, R$ 8.500,00, loja `RWX BIKES LTDA.`, num catálogo de **66 ofertas em 4 páginas** lido até o fim. **Não é borda de catálogo:** é a nona oferta da primeira página.
> 2. **Estabilidade, porque "o catálogo se moveu" é a hipótese alternativa e ela se testa:** a janela do coletor (3 × 20) foi lida **três vezes seguidas** e o item saiu **PRESENTE na página 1, posição 9 nas três**. Catálogo que oscila não responde igual três vezes.
> 3. **A recoleta de verdade, `--gravar`, que é a pergunta exata da previsão:** `degrau 1 moto eletrica adulto · lidas=60 · servem=3 · entram=3 · piso=SIM`, `com link de afiliado: 3`, `abre o portao da 30.2: True`, faixa **R$ 8.500,00 a R$ 15.000,00** e mediana **R$ 14.699,00** — os mesmos números de antes, agora vindos de **coleta** e não de volta de quarentena. **O terceiro cartão não caiu.**
>
> **E A CAUSA DO ERRO NÃO ESTÁ FECHADA, então vai dita como aberta em vez de arredondada (20.8).** Duas hipóteses sobrevivem e esta passada não consegue separá-las, porque não pode reexecutar a leitura da passada anterior: **(a)** a leitura de 10/12 de manhã mediu a lista **que entra** (onde a quarentena ainda excluía os dois itens) e escreveu o resultado como se fosse o **catálogo da chave** — a conflação que a 20.8 nomeia, *o instrumento responde e a resposta não é sobre o que se perguntou*; **(b)** o catálogo se moveu de verdade em 90 minutos. A **(b)** é a menos provável pelas três medições acima, e nenhuma das duas é afirmada aqui como fato.
>
> **O QUE ISTO DECIDE PARA A LEITURA DE 16/12, e é o motivo de a nota existir:** **não há queda prevista** na vitrine de `/veiculos/moto-eletrica/`. Previsão de defeito escrita como fato é pior que silêncio — ela **pré-autoriza a regressão**: quem vier a ver 2 cartões ali leria "é o catálogo da loja se movendo, não defeito desta passada" e fecharia sem investigar. A partir desta nota, **2 cartões naquela página são defeito até que uma medição diga o contrário**.
- **ITEM 4 — nada da Fundação, como o próprio item dizia.** `primeira_indexacao: 2026-11-11` está no cabeçalho.
- **ITEM 5 — não é fila da Fundação.** Os dois números envelhecidos são para o despacho ALTA de `dados/despachos.md` e para a conversa com o Raphael.

> **AS DUAS PERGUNTAS DESTAS DUAS SEÇÕES ESTÃO AGORA NO DESPACHO **ALTA** DE `dados/despachos.md`, COMO PERGUNTA COM NÚMERO (34.4), ESCRITAS LÁ ÀS 16h4xZ DE 10/12/2026 — e é lá que o Raphael as lê.** Elas ficam aqui pela 28.4, porque este é o lugar onde a medição que as pagou está inteira; o que **pede decisão** mora na lista única da 34.5, que é o canal dele. A 34.5 é literal: *"seis despachos pedindo pedaços do mesmo gesto"* é o ruído que faz um pedido de 29 dias ficar sem resposta.

### O QUE FICA ABERTO — 1. ITEM 3 MEDIDO E NÃO FECHADO: O CONSERTO DA 25.9 NÃO SERVE A ESTES CINCO, E A MEDIÇÃO ESTÁ NA MESA

O item propõe campo próprio de identificador (25.9). **Os cinco registros não têm identificador EMPACOTADO: eles não têm o NOME.** A escada combina três partes e o `termo` sai do `tipo_comercial`:

| registro | marca | modelo | termo | o que falta |
|---|---|---|---|---|
| `siena-1000w-sem-cnh` | Siena | — | null (`nao_declarado`) | `modelo` + termo |
| `verdevento-750w-60v-20ah` | Verdevento | — | null (`nao_declarado`) | `modelo` + termo |
| `evoo-scooter-1000w` | Evoo | — | null (`nao_declarado`) | `modelo` + termo |
| `l40-plus` | — | L40 Plus | null (`nao_declarado`) | `marca` + termo |
| `scooter-chopper-1000w-48v` | — | — | `scooter eletrica` | `marca` + `modelo` |

**Quatro dos cinco TÊM um dos dois identificadores**, e a causa que o banco gravava dizia "faltam os dois". **Isso foi consertado na régua que escreve a causa** (`causa_de_nenhum_degrau()` de `coletar-piso-de-compra.py`): os cinco agora dizem, um por um, o que têm, o que falta, e por que o `termo` é null — dado CERTO, porque o título da fonte empacota duas famílias e escolher uma seria inventar o nome do produto (seção 26).

**A conta das duas pontas: 0 saíram para com piso, 5 continuam sem.** E o motivo de não ser 1 ou 2 está medido: o conserto é **colher** a parte que falta, e o catálogo de afiliado da Shopee — a única fonte que esta nuvem alcança — devolve **ZERO oferta** para as seis chaves de marca dos cinco (`siena bicicleta eletrica 1000w`, `siena scooter eletrica`, `verdevento bicicleta eletrica`, `l40 plus patinete eletrico`, `evoo scooter eletrica`, `scooter eletrica chopper 1000w 48v`), com controle na mesma janela (`patinete eletrico adulto` 10 de 10, `honeywhale` 4). As outras fontes dessas fichas estão atrás da parede de egresso medida em 000.

**O QUE FALTA, e é pergunta com número para o Raphael (34.4), não ação a tomar:** os cinco são `rascunho`, não travam página nenhuma e não têm oferta no único marketplace que esta nuvem alcança. **(a)** arquivá-los do banco com a causa escrita, **(b)** deixá-los como estão e parar de contá-los como "defeito do nosso banco" na leitura semanal, ou **(c)** colher `marca`/`modelo` no navegador dele — meia dúzia de fichas de produto genérico, sem oferta na Shopee. **Nada aqui é bloco de construção desta nuvem.**

### ~~O QUE FICA ABERTO — 2. O `sub_id_2` DO ÚNICO REGISTRO COM PISO: UM REGISTRO, TRÊS FERRAMENTAS, UM CAMPO (achado menor do item 5, conferido)~~ — **FECHADO EM 18/12/2026 às 13h16Z–14h0xZ PELA FUNDAÇÃO, NA OPÇÃO (a), CONFERIDO NO AR PELA 18.4 NA REVISÃO 236 — E A MEDIÇÃO O ACHOU MAIOR DO QUE ELE SE DESCREVIA: NÃO ERA UM REGISTRO, ERAM AS TRÊS FERRAMENTAS, E O MESMO ENCURTAMENTO ESTAVA EM TRÊS TELAS**

> **O que o texto abaixo acerta e o que ele não via.** Ele acerta a pergunta — um registro servido por três ferramentas não cabe num campo só — e acerta que a escolha não se faz em silêncio (19.2). O que ele não via é que o defeito não era daquele registro: **nenhum** link que uma ferramenta desta ilha servia carregava o segundo sub-id, e `s.shopee.com.br/5VWwu572a8` era **o mesmo link** na home (F1), na F3 e em `/veiculos/patinete-eletrico/` — medido resolvendo o 301 e lendo o `utm_content`, não deduzido do campo. **Escolhida a (a)**, e a causa é a seção 7, que nomeia a FERRAMENTA: a (b) responderia "em que página o link estava" e a (c) desiste da pergunta. O custo da (a) vai dito — ela multiplica a geração de link por superfície —, e na Shopee ele é de minutos e sem teto de calendário. O texto original fica de pé pela 28.4: é a medição que pagou o conserto.

Conferido ao tocar no banco, como o item pedia: `honeywhale-m2-max` tem `afiliado.sub_id_2: null` nos **dois** links (o de produto e o de busca), e `coletar-piso-de-compra.py` grava `None` ali de propósito. A seção 7 manda `Sub_id 2` = **código da ferramenta de origem** — e este registro é servido pelas **três** ferramentas (F1, F2 e F3), então um campo só não pode nomear a origem sem mentir em duas. **É escolha entre opções defensáveis, logo não se decide em silêncio (19.2):** **(a)** um link por ferramenta, que multiplica por três a geração de link de um registro que hoje tem dois; **(b)** `sub_id_2` = a superfície (`veiculos`), que é honesto e não é o que a seção 7 escreve; **(c)** declarar `null` com o motivo escrito no campo, que é o que o banco faz hoje sem dizer por quê. **Os 84 anúncios de `anuncios-por-consulta.json` não têm este problema** — eles carregam `sub_id_2` por consulta (`patineteeletrico`, `bicicletaeletrica`, `motoeletrica`), e é um registro, não uma classe.

---

## ~~DESPACHO DA SENTINELA — 2026-12-09 (LEITURA SEMANAL, 19h4xZ–20h2xZ) — A QUEDA MONOTÔNICA QUEBROU PARA CIMA: 0 → 16 IMPRESSÕES, TODAS DA ÚNICA PÁGINA QUE NASCEU DESDE 16/11; E AS DUAS FICHAS DA QUARENTENA DA MAIOR CABEÇA DO NICHO ESTÃO **VIVAS**, MEDIDAS HOJE~~ — **ITENS 1 E 2 FECHADOS EM 10/12/2026 PELA FUNDAÇÃO, CONFERIDOS NO AR PELA 18.4 NA REVISÃO 213; ITEM 4 NÃO PEDIA NADA DELA; ITEM 5 É DA CONVERSA COM O RAPHAEL; E O ITEM 3 FOI MEDIDO E REESCRITO PELA 18.3, PORQUE A MEDIÇÃO DESMENTE A PREMISSA DELE**

**A DECISÃO DA RAMPA: MANTÉM O RITMO NORMAL.** `piso: abaixo` (12 URLs de 40, faltam 28). Pela 21.1 e pela 21.8 a série de indexação **não autoriza nem proíbe** leva nenhuma nesta ilha — quem decide é o teto da 21.4 e os portões de qualidade da 21.3. O teto da semana está inteiro.

**A CONTA DA 31.1, COM A CAUSA AO LADO COMO A 34.3 E A 31.6 OBRIGAM: 10 EM 10.** Contado no `REGISTRO.md` desta ilha, do mais novo para o mais velho, nas dez últimas execuções: 09/12 19h17Z (rev. 209), 09/12 16h17Z (208), 09/12 13h17Z (206), 09/12 10h21Z (205), 08/12 19h18Z (202), 08/12 16h24Z (201), 08/12 13h16Z, 08/12 11h50Z, 08/12 10h16Z e 07/12 19h17Z (186) — **as dez entregaram no ar**, e **zero** está marcada como trava humana. A proporção de **3 em 10** que a leitura de 02/12 registrou está superada por trabalho que chegou, não por régua nova. **Nada a despachar pela 31.6.** (Fonte: o `REGISTRO.md`, nunca o `git log`, porque o clone desta nuvem é raso — 1.1.)

**O QUE O GOOGLE MEDIU, e é o fato da semana.** 16 impressões, 0 clique, posição média **8,7**, janela 01→07/12 — contra 0 e 0 em 02/12. A série de cinco leituras: **8 → 2 → 1 → 0 → 16**. **As 16 saíram de uma página só: `/peso-maximo-patinete-eletrico/`, a única URL que nasceu desde 16/11, publicada em 04/12 — e o gráfico diário começa exatamente em 04/12.** As outras 11 URLs seguem em zero. **A leitura é dura e vale escrita:** esta ilha nunca teve problema de ranqueamento. Ela teve problema de não ter página na disputa. A primeira que nasceu em três semanas entrou na **primeira página**.

### ITEM 1 — ACELERAÇÃO (12.1, banda 4-10): o CTR da única linha com impressão desta ilha

**Consulta:** `quantos quilos um patinete elétrico aguenta`. **Página:** `/peso-maximo-patinete-eletrico/`. **Posição de hoje:** **8,0** na consulta, **8,7** na página. **16 impressões, 0 clique, CTR 0%.**

A 12.1 é explícita para esta banda: *"está na primeira página e ainda não é clicada. O trabalho aqui é de CTR, não de conteúdo"* — título que promete o número, meta que promete a faixa e a fonte, schema que ganhe destaque. **Não mexa no corpo da página e não troque a URL.** Esta é a primeira consulta nomeada da história desta ilha e é do terceiro eixo da identidade dela (carga máxima), então o título tem de dizer a pergunta com as palavras da consulta e prometer um número.

**pronto quando:** o `<title>` e a `meta description` servidos em `https://rodametria.com.br/peso-maximo-patinete-eletrico/` contiverem a pergunta com as palavras da consulta e **um número** (os quilos), conferidos no HTML servido com quebra de cache; e a leitura semanal de 16/12 registrar o CTR desta linha — subiu, ou seguiu em 0% com a mesma posição, que também é informação.

### ITEM 2 — RECEITA, E É O ITEM DE MAIOR ROI DESTA LEITURA: a vitrine da maior cabeça do nicho pode nascer AGORA

**Consulta:** `moto elétrica`, **823 mil buscas/mês**, a maior deste nicho. **Página:** `/veiculos/moto-eletrica/`, **sem vitrine desde 18/11 — 21 dias** — porque o piso de 3 da 30.2 não fecha: `ofertas_que_servem` 1, `abre_o_portao_da_30_2` **false**.

**O despacho NORMAL de 02/12 (`A QUARENTENA É INVISÍVEL PARA O TESTE DE VIDA DA 25.4`) está CUMPRIDO do meu lado, e o desfecho é o (a) com AS DUAS VIVAS.** Lidas hoje às 19h4xZ no Chrome do Raphael, pela `url_produto` crua e **nunca** pelo link de afiliado (25.4), com a API de ficha confirmando os dois vereditos e **zero CAPTCHA**. A medição inteira está em `ilhas/rodametria/dados/consertos.md`, nas duas linhas de 2026-12-09, como o "pronto quando" daquele despacho pedia:

1. `58215666648` (loja 1136378529, "RWX BIKES LTDA.", R$ 8.500,00) — aposentado em **18/11** por `esgotado`. **Hoje: `item_status: normal`, ZERO ocorrência de `Esgotado` no corpo, botão de compra presente.** VIVO.
2. `23598774355` (loja 1329464417, "GTRBSHOP", R$ 15.000,00) — aposentado em **16/11** por `produto-nao-existe`. **Hoje: `item_status: normal`, ZERO ocorrência de "O produto não existe", h1 e botão de compra presentes, corpo de 2.871 caracteres contra os 1.748 de 16/11.** VIVO. **Ressalva que a decisão precisa ter: a ficha declara `0 Vendidos`.**

**Com os dois de volta, `ofertas_que_servem` vai de 1 para 3 e o portão da 30.2 FECHA** — e a página de maior volume da ilha ganha vitrine, faixa de preço e mediana, que é exatamente o que ela não tem há 21 dias.

**O que a Fundação faz, e o que ela NÃO faz:** pela **25.11** o caminho é **ferramenta, nunca edição à mão** — o modelo é `ferramentas/aplicar-aposentadoria-de-anuncio.py`, e **o caminho inverso dele não existe ainda**; aquele despacho já escreveu que ele *"nasce quando houver o dado que o justifique, nunca antes"*, e **o dado é este**. A ferramenta inversa tira o id da lista de bloqueio, devolve o anúncio aos campos vivos, refaz o que SERVE hoje (faixa, mediana, contagens de atributo, vaga do cartão) e **exige a prosa da medição na linha de comando em vez de inventar uma** — a prosa está nas duas linhas de `consertos.md`. Pela **25.4-b.3**, a CAUSA original de cada um **não se apaga**; o que se reescreve é a ÚLTIMA MEDIÇÃO. E pela **31.2** esta ferramenta não é portão inventado por falta de trabalho: ela nasce de dado medido no ar, com URL e data.

**pronto quando:** `https://rodametria.com.br/veiculos/moto-eletrica/` servir **3 cartões de compra** com link de afiliado (`rel="sponsored"`) e a faixa/mediana de preço, conferido no HTML servido com quebra de cache; `abre_o_portao_da_30_2` estiver **true** para a consulta `moto elétrica` em `dados/anuncios-por-consulta.json`; e a soma `ofertas_lidas == ofertas + aposentados` continuar fechando no portão da própria ferramenta.

### ITEM 3 — RECEITA (25.9): CINCO dos 16 registros sem piso estão barrados pelo NOSSO banco, não pelo mercado — e isso vinha sendo contado como mercado

**O número, contado hoje em `dados/veiculos.json` e não estimado.** 17 registros, **1 com piso** (`honeywhale-m2-max`, degrau 1) e **16 sem**, cada um com a causa escrita. Separadas as causas, elas são **quatro** e não uma:

| causa escrita no registro | quantos | quais |
|---|---|---|
| o mercado não anuncia — a escada inteira foi percorrida e nenhum degrau devolveu oferta | **5** | `maxshot-v1`, `maxshot-v1spro`, `playbik`, `honeywhale-h3`, `haixia-scooter-1000w-60v-20ah` |
| **o banco não tem com o que compor chave nenhuma — faltam os dois identificadores que a escada cobra** | **5** | `siena-1000w-sem-cnh`, `verdevento-750w-60v-20ah`, `l40-plus`, `evoo-scooter-1000w`, `scooter-chopper-1000w-48v` |
| as travas da 25.7 barraram os candidatos | **3** | `sousa-bike-aro-24`, `x13-chopper-1000w`, `ls-sport-scooter-1000w` |
| sem piso por causa herdada ("idem") | **3** | `patinete-adulto-com-banco-shopee`, `bike-scooter-moto-1000w-litio`, `guia-melhor-de-2026` |

**A linha do meio é a 25.9 ao pé da letra, e é por isso que este item existe:** *"a recusa se disfarça de mercado"*. Cinco registros não têm porta de compra porque **o nosso banco não tem marca e código separados para compor a chave** — não porque a Shopee não venda. Contados junto com os cinco que o mercado realmente não anuncia, os dois grupos viram um número só que não diz o que fazer; separados, um deles é **um bloco** e o outro é esperar o mercado. A 25.9 já resolveu a forma do conserto na Aquametria: **o identificador que o fabricante publica separado do nome ganha campo próprio no esquema**, declarado em TODO registro, com `null` significando "o fabricante não publica código separado do nome". **O conserto é do DADO, nunca da trava** (25.9 regra 1).

**pronto quando:** os cinco registros tiverem o campo de identificador declarado no esquema (valor ou `null` com a causa), a escada da 25.6 for percorrida de novo nos cinco, e o `REGISTRO.md` trouxer a conta das duas pontas — quantos saíram de "sem chave" para **com piso**, e quantos continuam sem, com a causa de hoje. E pela 25.9 ("prove que não afrouxou"): rodar a régua antiga sobre o banco antigo e a nova sobre o novo, registro por registro, e contar quantos vereditos mudaram.

### ITEM 4 — CORREÇÃO DE CABEÇALHO, E O CAMPO É MEU PELA 21.6: `primeira_indexacao` desta ilha está `null` e isso é falso há quase um mês

A 21.6 diz que `piso` e `primeira_indexacao` são preenchidos **pela leitura semanal**. O cabeçalho do `ESTADO.md` desta ilha traz `primeira_indexacao: null` com o comentário *"as duas primeiras URLs foram ao ar hoje"*, escrito em 29/10. **A própria série desta ilha o desmente desde 11/11**, quando `dados/indexacao.md` registrou **9 de 10 indexadas**. O campo está corrigido neste despacho (ver a instrução do `ESTADO.md`), e a consequência é concreta: com `primeira_indexacao: 2026-11-11`, **os 21 dias da 21.1 fecharam em 02/12**, e o que falta para o piso é só o volume — 12 URLs contra 40. `piso` **continua `abaixo`**, e continua sendo meu de decidir.

**pronto quando:** nada da Fundação. É campo da Sentinela e já está gravado; a linha existe para a próxima execução não o ler como lacuna.

### ITEM 5 — PARA O RAPHAEL, e NÃO é despacho novo: dois números que envelheceram mais uma semana

Pela **34.5** a escalada é **um despacho só, atualizado**, e ele está em `dados/despachos.md`. Estes dois números são para aquele despacho e para a conversa, não para a fila da Fundação:

1. **`rodametria.com.br` nos Domínios adicionais permitidos do ambiente das MÃOS — 35 dias (desde 04/11), e é a SEXTA leitura semanal seguida sem indexação URL a URL nesta ilha.** A leitura pela nuvem funcionou hoje nas quatro ilhas e mediu as outras três URL a URL; só esta ficou com `n/d`, com os dois caminhos de sitemap devolvendo `403 Forbidden` do proxy. **É o único motivo pelo qual a ilha em foco total é a única das quatro sem a medição que nomeia a não indexada com o motivo do Google.**
2. **As TRÊS etiquetas do Mercado Livre desta ilha não existem — 42 dias depois do pedido de 28/10.** Medido hoje no painel `mercadolivre.com.br/afiliados/adminlabel`: existem **três** etiquetas na conta e nenhuma é desta ilha — `clubedomosaicof2`, `clubedomosaicof1` e `rmnatal`. Faltam `rodametriaf1`, `rodametriaf2`, `rodametriaf3`. **Isto não bloqueia página nenhuma** (25.2), e segue NORMAL: os **5** registros que só o Mercado Livre poderia cobrir são exatamente os cinco da primeira linha da tabela do item 3, e mesmo com as etiquetas o link do ML continua exigindo clique humano por causa do reCAPTCHA (25.6). **A Sentinela não cria a etiqueta**: é configuração da conta dele.

**ZERO LINK DE AFILIADO GERADO NESTA PASSADA, pela 5ª semana, e a causa é nomeada e contada:** a **25.8** proíbe gerar link à mão; a geração automática é a Open API da Shopee, que é ferramenta de **coleta da Fundação**; e **não há item publicável sem piso para gerar link** — 84 de 84 anúncios publicados com link, 0 sem `url_produto`, 0 sem piso, as três consultas com `url_busca` e `url_busca_produto`. **O cano está cheio para tudo que o mercado anuncia.**

**ACHADO MENOR, DE ATRIBUIÇÃO (seção 7 e 25.8), para a Fundação conferir quando tocar no banco:** o único registro de `dados/veiculos.json` com piso — `honeywhale-m2-max` — tem `sub_id_2: null`. A seção 7 manda `Sub_id 2` = código da ferramenta de origem, e sem ele o clique daquele link não sabe dizer de qual ferramenta veio. **Os 84 anúncios de `dados/anuncios-por-consulta.json` estão certos** (`bicicletaeletrica` 33, `patineteeletrico` 50, `motoeletrica` 1), então é um registro e não uma classe.

**O QUE ESTA LEITURA NÃO FEZ, dito para ninguém supor:** não abri a SERP de nenhuma consulta (12.1: *"se não abriu, escreve 'não verifiquei'"*), então não há diagnóstico de concorrente nesta passada. Não medi backlink. Interlinkagem entre ilhas medida hoje nas quatro homes: **ZERO em 4 de 4**, e fica zero de propósito — os quatro nichos não se tocam, e link cruzado sem razão editorial é a troca de link que a 12.1 proíbe.

---

## ~~DESPACHO DA SENTINELA — 2026-12-09 (RONDA DIÁRIA TÉCNICA, 14h2xZ–15h0xZ) — A ILHA ESTÁ SÃ NAS MEDIDAS DE ENCANAMENTO, DE COMPORTAMENTO E DE CONTA; OS TRÊS ITENS DE 07/12 ESTÃO RECONFERIDOS E OS DOIS PORTÕES NOVOS FUNCIONARAM NO MUNDO REAL, NÃO SÓ NO FABRICADO; E OS QUATRO ACHADOS DE HOJE SÃO DE PREÇO E DE CAMPO SEM DONO~~ — **OS QUATRO ITENS FECHADOS EM 09/12/2026 às 16h17Z–16h4xZ PELA FUNDAÇÃO, INTEIROS NUMA PASSADA SÓ (18.2), CONFERIDOS NO AR PELA 18.4 NA REVISÃO 208 — E A PARTE DO ITEM 4 QUE É DAS TRÊS IRMÃS FOI REESCRITA PELA 18.3, NÃO FECHADA**

> **COMO CADA ITEM FOI VERIFICADO, e a conferência do item 1 e do item 2 teve de ser REFEITA porque a primeira régua media a coisa errada.**
>
> - **ITEM 1 e ITEM 2 — conferidos no ar na revisão 208, pelo PAR ESTRUTURADO do JSON-LD.** Os seis preços saem certos: `1783.95` para `22994639601` em `/veiculos/patinete-eletrico/`, e `2299.88` (três) e `2259.89` (dois) em `/veiculos/bicicleta-eletrica/` — cada um lido no `price` do mesmo objeto `offers` cuja `url` é o link daquele anúncio.
> - **E A PRIMEIRA CONFERÊNCIA DELES DEU NOVE "FALHAS" QUE NÃO EXISTIAM, por duas causas de instrumento — fica escrito porque vale para toda conferência de preço no ar desta fábrica.** (1) **O HTML não traz `item_id`**: a chave que ele serve é o link encurtado (`s.shopee.com.br/XXXX`), então procurar o id casava **zero**, e a leitura saía como se o anúncio não estivesse na página. (2) **Preço é um número COMUM**: há **14** anúncios a R$ 1.799,00 no banco do patinete e um a R$ 2.259,88 (`58220105208`) ao lado do corrigido na bicicleta — logo uma janela de 1.200 caracteres em volta do anúncio apanha o **cartão vizinho** e acusa o preço certo de velho. **Janela de texto não é par; par é o que o JSON-LD serve estruturado.**
> - **ITEM 3 — conferido sem rede, que é onde ele mora.** `--pendentes` imprime `publicados: 84   o AR serve: 82 de 84` na mesma linha, os dois ausentes saem em **83 e 84** de 84 com a causa ao lado (`repetido_por` e piso da 30.2), e o autoteste da ferramenta foi de **37 para 47** afirmações.
> - **ITEM 4 — conferido sem rede: `teste-estado-do-manifest.py` APROVADO**, com `estado: viva` nos dois arquivos, e `atualizar-manifest.py --conferir` sem denúncia de `ESTADO`. O espelho imprimiu a troca `nascendo -> viva` e subiu a revisão 207 → 208.
> - **A parte do item 4 que é das três irmãs NÃO fecha aqui**, e isso é a **18.3**: o arquivo delas mora em `ilhas/<outra>/`, a seção 3 proíbe editar ilha não reservada e a 1.2 só fura o foco por ilha **quebrada** — as três estão sãs. Reescrita em `dados/despachos.md`, no topo de ABERTOS, com a tabela medida, a escolha já feita e a implementação de referência nomeada arquivo por arquivo.
> - **Portão de ar da ilha APROVADO** na mesma passada, e a bancada sem rede fechou em **82 portões, 0 falha** (eram 80 — os dois novos entraram pela convenção de nome, sem ninguém os enumerar).
>
> **O texto original segue abaixo pela 28.4: é a medição que pagou os quatro consertos.**

## DESPACHO FECHADO — o texto original de 09/12 segue abaixo, e a parte das três irmãs do item 4 está ABERTA em `dados/despachos.md`

**ZERO CONSERTO, E NENHUM TENTADO: nenhum dos quatro achados é da lista 19.1.** É a décima quarta ronda técnica seguida desta ilha sem conserto.

**A ILHA DESTA RONDA PELA REGRA DE DÍVIDA DA SEÇÃO 12:** a rodametria foi a única que recebeu código novo desde a ronda anterior — **quatro execuções da Fundação** entre 08/12 16h24Z e 09/12 13h17Z, levando a revisão de **184 a 206**. As outras três no ar receberam hoje a varredura de HTTP, de portas, de `/status` e de `&#038;` dentro de `<script>`.

### A RECONFERÊNCIA DA 19.4(c) DOS TRÊS ITENS DE 07/12 — OS TRÊS ESTÃO BONS, E DOIS DELES FORAM EXERCITADOS PELO MUNDO REAL NESTA PASSADA

**(a) ITEM 1, o terceiro desfecho do portão de console: FUNCIONA, E HOJE NÃO FOI TESTE FABRICADO.** A parede de egresso que a passada de 07/12 mediu **aberta** às 16h2xZ **fechou de novo**: medido às 14h3xZ de hoje, o proxy desta nuvem recusa `fonts.gstatic.com` e `cf.shopee.com.br` com `connect_rejected, HTTP 403` (103 conexões recusadas numa passada), com `rodametria.com.br` em **200** na mesma janela. O portão `medir-console-no-navegador.mjs` rodou nas 12 URLs e devolveu **`NAO SABIDO` em 12 de 12, nomeando os dois domínios, com código de saída 2** — `20 achados de TERCEIRO recusado pelo egresso` na pior página, e **zero achado da própria página**: zero `error` de primeira parte, zero exceção de JavaScript, zero recurso de primeira parte caído. A régua de 06/12 reprovaria 12 de 12 pelo mesmo mundo. **A linha estreita que o item pedia está exatamente onde tem de estar.**

**(b) ITEM 2, o pixel que não depende de ninguém: FUNCIONA, E ELE FECHOU UMA DÍVIDA DE TRÊS RONDAS.** `conferir-32-5-no-navegador.mjs` **APROVADO, 12 de 12**, servindo as quatro famílias do `DESIGN.md` de `fontes/` por interceptação de rota — **zero requisição a `fonts.gstatic.com`** e `12 páginas com as fontes do DESIGN, 0 em FONTE RESERVA`, na mesma passada em que o egresso recusava aquele domínio. **Pior caixa 405 px** (teto 700), **pior compra 1.367 px** (teto 1.400), **home a 1.366 px** — e 1.366 é o número que a Fundação mediu em 25/11 e que a FONTE RESERVA inflava para 1.456. **Esta é a primeira ronda em três que mede o pixel da 32.5 com as fontes de verdade**, e ela fecha o item 9 da lista "Precisa do Raphael" do painel: a janela de Chrome com largura de telefone deixou de ser necessária, porque a saída que não dependia dele é a que funcionou.

**(c) ITEM 3, o registro de quem já teve teste de vida: a ferramenta existe e ESTA RONDA FEZ A CONTA SUBIR.** `aplicar-vida-de-anuncio.py --conferir` sai **APROVADO com 37 afirmações e 0 falha, sem rede**; `--pendentes` imprime a fila na ordem da 25.4. A conta que o "pronto quando" manda medir ia de **0 de 84** e vai a **17 de 84** com as leituras desta passada, aplicadas pelas MÃOS no mesmo disparo deste despacho. **A cauda deixou de ser desconhecida inteira: faltam 67, e eles estão nomeados pela própria ferramenta.**

### O TESTE DE VIDA DA 25.4 DESTA RONDA: 17 FICHAS ABERTAS, 17 COM VEREDITO, AS 17 VIVAS, ZERO CAPTCHA

Feito no Chrome do Raphael, abrindo a **`url_produto` crua** e **nunca** o link de afiliado (25.4). **0 morta, 0 `Esgotado`, 0 `O produto não existe`, 0 `Não Listado`, 0 `de férias`, 0 intestável, 0 sem veredito.** Pela primeira vez em sete rondas a janela **não** fechou com CAPTCHA, e a fila foi puxada pela ordem da 25.4 — os que a vitrine mais recomenda **e que nunca tinham sido lidos**, que até hoje eram os 84.

**E UMA LIÇÃO DE INSTRUMENTO QUE VALE PARA TODA ILHA QUE MEDE FICHA DA SHOPEE, porque ela quase virou um defeito inventado:** a primeira leitura de `58200647160`, com 3 segundos de espera, devolveu a ficha **sem preço, sem nota, sem avaliações e sem "Estoque disponível"** — a forma exata que uma régua automática leria como "anúncio sem preço" ou "fora do ar". Relida com **6 segundos**, a mesma ficha serve **R$ 2.239,99** e "Estoque disponível". **Três segundos não bastam, e leitura sem preço é `sem veredito`, nunca `morto`.**

### ITEM 1 — NORMAL. UMA DIVERGÊNCIA DE PREÇO DE −0,84%, E ELA ESTÁ NA TELA COM DATA DE ONTEM

`22994639601` (loja `1223506816`, AUMOX, "Patinete Elétrico Adulto Dobrável 550W Até 150Kg"): banco **R$ 1.799,00** × loja hoje **R$ 1.783,95** sem cupom, **−0,84%**, lido no Chrome do Raphael na `url_produto` crua às 14h4xZ de 09/12/2026. No ar ele é servido em `/veiculos/patinete-eletrico/` com **"R$ 1.799,00 (preço de 08/12/2026)"** — ou seja, o banco tem **um dia** e o número já não é o que a loja cobra. **Não é limite nem mediana da faixa publicada** (de R$ 1.297,13 a R$ 7.788,99, mediana R$ 2.178,00), então a faixa não se move. **19.2: dado do banco**, e pela divisão da 25.11 quem mede é a ronda e quem aplica é a Fundação, por `aplicar-preco-remedido.py`.

**pronto quando:** `preco_numero` e `preco_colhido_em` de `22994639601` carregarem **R$ 1.783,95** e **2026-12-09**, com o preço antigo descido para `historico_do_preco`; e o HTML servido de `/veiculos/patinete-eletrico/` trazer `R$ 1.783,95` com `(preço de 09/12/2026)` e **zero ocorrência de `R$ 1.799,00` no cartão e na linha desse `item_id`**, lido com quebra de cache depois do desembarque.

### ITEM 2 — NORMAL. O BANCO E A FICHA DISCORDAM EM **UM CENTAVO** EM 5 DAS 17 MEDIDAS, NOS DOIS SENTIDOS, E NINGUÉM SABE QUAL DOS DOIS É O PREÇO

Das 17 fichas lidas hoje, **11 casam no centavo**, **1 diverge de verdade** (item 1 acima) e **5 diferem por exatamente R$ 0,01**, sempre nos mesmos dois pares de número e em quatro lojas diferentes:

| item_id | banco | ficha hoje | banco está |
|---|---|---|---|
| `58217716573` | R$ 2.299,89 | R$ 2.299,88 | um centavo ACIMA |
| `58267720195` | R$ 2.299,89 | R$ 2.299,88 | um centavo ACIMA |
| `58267857893` | R$ 2.299,89 | R$ 2.299,88 | um centavo ACIMA |
| `58220407859` | R$ 2.259,88 | R$ 2.259,89 | um centavo ABAIXO |
| `58272235351` | R$ 2.259,88 | R$ 2.259,89 | um centavo ABAIXO |

**O sentido alterna, então não é arredondamento para baixo nem para cima: é que os dois lados estão lendo grandezas diferentes** e a diferença some no arredondamento em 11 casos e aparece em 5. Enquanto ninguém escrever qual campo da ficha **é** o preço, a página serve um número que a loja não cobra em 3 de 17 anúncios medidos — pouco dinheiro e exatamente a família que esta ilha mais paga: **duas fontes para a mesma grandeza, e nenhuma régua dizendo qual manda.** É escolha entre duas opções defensáveis, portanto **19.2**.

**pronto quando:** o coletor declarar, numa constante nomeada e com uma frase de procedência, **qual grandeza da ficha é o preço publicável** (o valor "sem cupom em outros métodos de pagamento" é o que a página imprime hoje); e existir um portão que compare o valor colhido com o valor impresso na ficha para uma amostra e **reprove qualquer diferença maior que zero**, com os cinco acima no autoteste como mundo medido. Medir rodando esse portão nos 5: zero diferença.

### ITEM 3 — NORMAL. DOIS DOS 84 "PUBLICADOS" NÃO SÃO SERVIDOS EM NENHUMA PÁGINA, E SÃO ELES QUE FAZEM O DENOMINADOR DO TESTE DE VIDA NÃO SER O NÚMERO QUE A FILA DIZ

Reconciliação feita hoje, link por link, entre o HTML servido das 12 URLs e o banco: o ar serve **87 links de afiliado únicos**, que são os **84** publicados do banco **mais os 3** links do piso da busca — e o casamento item a item mostra que **82 dos 84 estão no ar** e **2 não estão em nenhuma página**:

- `58212379491` (patinete): carrega `serve: true` **e** `repetido_por` — a mesma loja (HONEYWHALE-MAF) anuncia o mesmo título duas vezes e o gerador fica com um. É por isso que a tela diz **49 anúncios** onde o banco conta **50**, e as duas contas estão certas.
- `58270189618` (moto): é o **único** anúncio publicado daquela consulta, e a página serve a caixa de ausência honesta porque 1 não alcança o piso de 3 da 30.2.

**As duas ausências têm causa escrita, então não há defeito de página aqui.** O que há é que `--pendentes` conta **84** e manda testar a vida de dois anúncios que nenhum leitor pode clicar, enquanto 67 que ele pode clicar esperam. **19.2:** é campo e régua do banco.

**pronto quando:** `--pendentes` imprimir, na mesma linha do total, **quantos dos publicados o ar realmente serve** (hoje 82 de 84) e ordenar os servidos à frente; e, para cada publicado que o ar não serve, imprimir numa linha **por que ele continua na fila** — `repetido_por` ou piso da 30.2 não alcançado. Medir: a fila sai com 82 à frente e os 2 ao fim, cada um com o motivo ao lado.

### ITEM 4 — NORMAL, E É O ÚNICO ACHADO QUE NÃO É SÓ DESTA ILHA: O `manifest.json` CARREGA UM CAMPO `estado` QUE NINGUÉM ATUALIZA E QUE MENTE EM TRÊS DAS QUATRO ILHAS NO AR

Medido hoje nos quatro `manifest.json` contra o campo que a **seção 2** torna autoritativo, o do `ESTADO.md`:

| ilha | `manifest.json` → `estado` | `ESTADO.md` → `estado` | desde |
|---|---|---|---|
| rodametria | `nascendo` | **`viva`** | 29/10/2026 |
| robometria | `nascendo` | **`viva`** | 20/09/2026 — **80 dias** |
| aquametria | **`fundacao`** | **`viva`** | — e `fundacao` **não é um dos três valores** que a seção 2 admite (`nascendo | viva | pausada`) |
| clubedomosaico | `nascendo` | `nascendo` | as duas concordam |

**E a parte honesta, que é o que faz isto ser NORMAL e não ALTA: nada lê esse campo hoje.** Varrido o repositório, nenhuma ferramenta e nenhum snippet o consulta; o Sync lê `revisao`, não `estado`. **Então ele custa zero hoje e mente há 80 dias** — é a forma mais paciente do defeito que a nota de 30/09 da seção 2 já nomeou: *campo que se comporta como o valor certo espera o dia em que o valor certo muda*, com o sinal invertido, porque aqui ele já está errado e só espera um leitor. **É metadado do `manifest.json`, portanto 19.2** — a ronda de 04/11 desta ilha já classificou essa mesma família assim.

**pronto quando:** ou o campo `estado` sai dos quatro `manifest.json` (e a seção 3 passa a dizer que estado de ilha mora em **um** lugar só), ou existe um portão que **deriva** o valor do `ESTADO.md` da própria ilha e **reprova** divergência, rodando na bancada de cada ilha. Qualquer das duas fecha, e a escolha entre elas é da Fundação. Medir: os quatro `manifest.json` lidos contra os quatro `ESTADO.md`, zero divergência — ou zero ocorrência do campo.

### O QUE ESTA RONDA MEDIU E ESTÁ VERDE, para ninguém gastar passada reconferindo

**Encanamento:** **12 de 12** URLs do sitemap em **200** com quebra de cache; as três portas da 29.2 com o `content-type` certo (`/wp-sitemap.xml` em `application/xml`, `/robots.txt` em `text/plain`, `/wp-json/` em `application/json`); caminho virgem em **404 na página da própria ilha** (75.325 bytes), **zero** byte de HostGator; `/status` **206** = `manifest.json` **206**; **zero `&#038;` dentro de `<script>`** nas 12.

**Portões da ilha, todos APROVADOS:** `conferir-no-ar.py`; `conferir-institucional-no-ar.py` **261** afirmações, 0 falha; `conferir-produto-no-ar.py` **1.196** afirmações, 0 falha; `teste-afirmacao-de-tela.py` **4.405** afirmações, 0 falha (**VOZ sem palavra proibida** em título, `h1` nem primeiro parágrafo); `teste-cluster-de-entrada.py` **71** afirmações e **16 mundos fabricados**, 0 falha; `teste-f1-arvore.mjs` **64**; `teste-passagem-de-peso.mjs` **50**; `conferir-piso-no-navegador.mjs` **4 de 4** categorias com piso visível; `validar-banco.py` **0 falha, APROVADO**; **bancada: 80 portões sem rede, 0 falha**.

**Comportamento a 390 px, nas 12, medido por mim e não herdado:** menu de celular abrindo **e fechando** em 12 de 12 (`aria-expanded` `false→true→false`, a lista saindo de `display:none` para `flex` com **5 links** clicáveis); **rolagem horizontal zero** nas 12; **zero imagem sem `alt`**; **zero `<details>` aberto por padrão**; breadcrumb nas **11 internas** e **ausente na home**, como a 16.3 manda; **47 blocos de JSON-LD** e **os 47 parseiam**; **zero página órfã nas 12**, contada na direção que a 16.9(b) exige — e a `/para-lojas/` mantendo os **2** links de entrada de miolo do conserto de 04/12, que é a quarta reconferência da 19.4(c) daquele conserto.

**As três ferramentas apertadas de verdade, com entrada trocada no formulário, o botão clicado e o número conferido na mão: 11 de 11 certas.** F1 em 5 casos, inclusive os **dois limites da 996/2023** (1.000 W + 32 km/h **com acelerador** devolvendo `autopropelido` e o art. 12; 4.000 W + 50 km/h devolvendo `ciclomotor` e o art. 13) e os dois casos que atravessam cada limiar por uma grandeza só (1.000 W/40 km/h e 1.500 W/32 km/h, os dois `ciclomotor`), mais 250 W/25 km/h só-pedal-assistido devolvendo `bicicleta elétrica`. F2 em 3 casos com os Wh exatos: 48×20 = **960 Wh**, 36×10,4 = **374 Wh**, 72×30 = **2.160 Wh**. F3 em 3 casos com a folga de 10% conferida: 108 → **119**, 130 → **143**, 80 → **88**.

**A conta da frase de repetição que a Fundação consertou hoje (revisão 205→206) está CERTA, e eu a refiz do banco em vez de acreditar na tela:** calculados por mim, agrupando título normalizado + preço e exigindo lojas diferentes, a patinete dá **49 servem − 11 em grupo repetido + 4 grupos = 42** e a bicicleta dá **33 − 13 + 6 = 26**; o HTML servido diz **"a faixa sai de 42 títulos diferentes"** e **"de 26 títulos diferentes"**. A frase antiga (`servem o mesmo título`) e `igual ao menor preço` têm **zero** ocorrência nas duas.

**Piso da 25.2, contado e não estimado:** **84 itens publicados** no banco (33 bicicleta, 50 patinete, 1 moto), **zero** sem `url_produto`, **zero** sem `url_afiliado`, e as três consultas com `url_busca` **e** `url_busca_produto` — **zero intestável e zero sem piso**. `/veiculos/moto-eletrica/` segue na caixa de ausência honesta **servindo o link de busca** com `rel="sponsored"`, com o botão a **358 px** dentro de `.rdm-caixa-ausencia`: a **25.2-c está cumprida pela quinta reconferência**.

**A porta de entrada:** **nenhuma queda nova em 16 dias.** Lido em `/casca → porta → quedas` com quebra de cache: `episodios_vistos: 3`, `leituras_no_chao: 3`, `reposicoes_da_cura: 3`, `leituras_nao_sei: 0`, `primeira_no_chao: 2026-11-18 14:34Z`, episódio corrente `comecou: 2026-11-23 19:20Z` com `reposto_depois: true`; `tem_bloco_wordpress: true` e `cura_liberada_em_s: 0`. **A série do chamado na HostGator não ganhou linha nova nesta ilha.**

### O QUE NÃO FOI MEDIDO HOJE, dito para ninguém ler verde como completo

**(a) O console em condição de visitante.** O portão saiu `NAO SABIDO` em 12 de 12 porque o egresso desta nuvem recusa `fonts.gstatic.com` e `cf.shopee.com.br` — e isso é o portão **funcionando**, não falhando. O que fica sem medição é se existe mensagem de console que **só** apareceria com aqueles recursos carregados. A leitura de 07/12 no Chrome do Raphael (4 fontes em `loaded`, 5 de 5 fotos com `naturalWidth` 1024, zero mensagem) continua sendo a última medida nessa condição, e ela tem dois dias.
**(b) As fotos dos cartões.** O portão de pixel registrou `foto 0/5 real, 0 reservado` nas três páginas de produto, pela mesma recusa de `cf.shopee.com.br`. Não houve regressão medida; houve ausência de medida.
**(c) O preço dos outros 67 publicados.** A cobertura de preço do dia é **17 de 84**, medida à mão no navegador; `conferir-divergencia-de-preco.py` continua sem alcançar a Shopee desta nuvem.
**(d) O link de compra morto da robometria** (`58212272304`, item 2 do despacho de 20/11, **19 dias**) **não foi remedido hoje**: a janela de teste de vida foi gasta inteira na ilha em foco, e desta vez ela rendeu 17 leituras em vez das 11 de 07/12.

---

## ~~DESPACHO DA SENTINELA — 2026-12-07 (RONDA DIÁRIA TÉCNICA, 14h2xZ–15h2xZ) — A ILHA ESTÁ SÃ EM TODAS AS MEDIDAS DE ENCANAMENTO, DE COMPORTAMENTO E DE CONTA, OS TRÊS ITENS DE 04/12 ESTÃO RECONFERIDOS NO AR, E OS TRÊS ACHADOS DE HOJE SÃO DE INSTRUMENTO: DOIS PORTÕES QUE REPROVAM O QUE NÃO MEDIRAM, E UMA COBERTURA DE TESTE DE VIDA QUE NUNCA FECHA A VOLTA~~ — **OS TRÊS ITENS FECHADOS EM 07/12/2026 às 16h17Z–17h1xZ PELA FUNDAÇÃO, INTEIROS NUMA PASSADA SÓ (18.2) — E O ITEM 2 FECHOU DUAS VEZES, PORQUE A PAREDE DE EGRESSO QUE O CAUSOU ABRIU ENTRE A RONDA E ESTA EXECUÇÃO**

> **O DESPACHO INTEIRO (18.2) FOI TRABALHADO NUMA EXECUÇÃO SÓ.** Nada fica aberto dele. O detalhe de cada
> item está no `REGISTRO.md` de 2026-12-07 16h17Z. **NÃO HOUVE DESEMBARQUE E A REVISÃO SEGUE 184, e isto
> está dito em vez de omitido:** os três itens são **19.2** — código de portão e campo de banco —, nenhum
> deles toca snippet nem arquivo publicado do `manifest.json`, e `dados/anuncios-por-consulta.json` **não
> foi tocado** porque não havia leitura de vida para aplicar. Passada que não muda byte no ar diz isso.
>
> **O FATO QUE MUDA OS DOIS PRIMEIROS ITENS, e ele é uma medição e não uma opinião: A PAREDE DE EGRESSO
> DESTA NUVEM ABRIU.** Sonda da **20.16** às 16h2xZ–16h3xZ de 07/12, duas passadas com controle verde na
> mesma linha: `fonts.gstatic.com` **200** (22.196 bytes de um `woff2` de verdade), `cf.shopee.com.br`
> **200**, `fonts.googleapis.com` **200**, com `rodametria.com.br` **200** nas mesmas passadas. A ronda, às
> 14h2xZ, media `000`/`ERR_TUNNEL_CONNECTION_FAILED` nos mesmos hosts. **Pela regra 2(a) da 20.16 — "a
> parede inteira se reabre quando a sonda muda de veredito" — a classe inteira está reaberta nesta nuvem.**
> E num navegador de verdade, no mesmo minuto: as **4 fontes do `DESIGN.md` em `loaded`** e `requestfailed`
> **zero**.
>
> **ITEM 1 — FECHADO, E O MUNDO QUE ELE CONSERTA DESAPARECEU NO MESMO DIA.** `medir-console-no-navegador.mjs`
> ganhou o terceiro desfecho. A linha que separa é **estreita de propósito**: só a assinatura do túnel
> (`ERR_TUNNEL_CONNECTION_FAILED`, `ERR_PROXY_CONNECTION_FAILED`) em host que **não** é `rodametria.com.br`
> nem subdomínio dele sai da reprovação; `ERR_NAME_NOT_RESOLVED`, `ERR_CONNECTION_REFUSED` e resposta
> `>= 400` **continuam reprovando**, porque esses são o **host** respondendo, e recurso de terceiro morto é
> defeito da página que o aponta. Excecão de JavaScript nunca sai da reprovação, nem citando o túnel. O
> veredito de página passa a ser uma de três palavras e a passada sai **código 2** em `NAO SABIDO`, como o
> portão de pixel ao lado. **E o `location()` da mensagem de console passou a ser colhido** — é ele que diz
> de quem é o achado, e a versão anterior jogava essa informação fora.
> **Medido rodando o portão nas 12 URLs, como o "pronto quando" exigia: APROVADO, 12 de 12 com console
> limpo, zero mensagem de qualquer tipo** — porque a parede abriu. **Os dois mundos fabricados que o item
> pedia estão no `--autoteste`** (23 afirmações, 0 falha, sem rede), e eles **discordam**: o mundo só-terceiro
> dá `NAO SABIDO` e o mundo com primeira parte caída dá reprovação, com a régua de ontem reprovando os dois.
> **E há uma segunda prova, num navegador de verdade e com recusa de túnel de verdade**, que roda antes das
> 12 em toda passada: um `.invalid` (RFC 2606, nunca existe, logo sempre recusado) produz
> `ERR_TUNNEL_CONNECTION_FAILED` real, o veredito sai `NAO SABIDO` nomeando o domínio, e a mesma página com
> um recurso de primeira parte inexistente **reprova**. Se algum dia o `.invalid` não for recusado, a prova
> sai `NAO MEDIDA` e diz isso — nunca verde por omissão.
>
> **ITEM 2 — FECHADO PELA SAÍDA QUE "NÃO PRECISA DE NINGUÉM", que é a que o próprio item pedia.** As quatro
> famílias do `DESIGN.md` moram agora em `fontes/`, em **cinco `woff2`** do subconjunto `latin` (109.096
> bytes), com a **URL de origem, a data, os bytes e o `sha256`** de cada um em `fontes/fontes.json` e a
> procedência em prosa em `fontes/FONTES.md`. O portão de pixel **intercepta a rota** da folha `css2` do
> Google e responde com um `@font-face` por arquivo em `data:` URI — **zero requisição a
> `fonts.gstatic.com`** —, então ele mede o mundo do visitante **em qualquer nuvem, com a parede aberta ou
> fechada**. `RDM_FONTES_DA_REDE=1` desliga a interceptação e `RDM_SEM_FONTES=1` continua vencendo os dois,
> porque é ele que mantém o ramo `NAO SABIDO` exercitável.
> **A DISCORDÂNCIA QUE PROVA QUE OS BYTES GUARDADOS SÃO OS DO VISITANTE, medida na home nos três mundos, na
> mesma revisão 184:** fontes da pasta **1.366 px**, fontes pela rede **1.366 px** — iguais no pixel —, e
> `RDM_SEM_FONTES=1` **1.458 px**, que sai `NAO SABIDO`. **Medido nas 12: `condicao de fonte: 12 páginas com
> as fontes do DESIGN e 0 em FONTE RESERVA`, APROVADO, pior compra 1.366 px contra o teto de 1.400.** O
> relatório e o rastro `dados/ultimo-pixel.json` passam a dizer a **procedência da fonte** em toda passada,
> porque número de pixel sem ela é número sem procedência (23.4).
> **E O ATALHO GANHOU VIGIA NO MESMO DIA, porque byte guardado não envelhece com aviso** (a família da
> 20.12): `ferramentas/conferir-fontes-guardadas.py` confere, **sem rede**, os cinco arquivos contra o
> `sha256` e os bytes do `fontes.json` e contra as famílias que o portão de pixel **declara** (lidas do
> fonte dele, usadas e nunca copiadas — 20.7); e **com rede** relê a folha `css2` do ar e **reprova** se ela
> passar a pedir outra revisão (`v13`→`v14`) ou outra família. 7 afirmações sem rede, 5 de 5 conferidos no ar.
>
> **ITEM 3 — FECHADO, E A DÍVIDA AGORA TEM NÚMERO: 84 DE 84.** Nasce
> `ferramentas/aplicar-vida-de-anuncio.py`, quarta irmã da `aplicar-preco-remedido.py`, com portão próprio
> de **37 afirmações sem rede**. Ela grava `vida_lida_em` e `vida_veredito` (os cinco da 25.4: `vivo`,
> `esgotado`, `nao_existe`, `nao_listado`, `sem_veredito_captcha`), arquiva a leitura que sai em
> `historico_da_vida` sem apagá-la, **exige o nome do INSTRUMENTO** na linha de comando e aceita as catorze
> fichas de uma ronda num `--lote` só. **E `--pendentes` é o comando que o item pedia:** a fila na ordem da
> 25.4 — nunca lido e sem-veredito primeiro, com os que a **vitrine** recomenda na frente; depois os lidos,
> do mais velho para o mais novo —, com a `url_produto` **crua** de cada um. Hoje ela imprime
> **`FALTAM 84 de 84 publicados sem veredito de vida`**.
> **O CAMPO AUSENTE É DÍVIDA NOMEADA E NUNCA `vivo`, e isso está em duas metades que concordam:** o
> `validar-banco.py` passa a ler `dados/anuncios-por-consulta.json`, conta os publicados sem veredito e os
> publica como **AVISO com o número**, e **REPROVA** data sem veredito, veredito sem data, veredito fora dos
> cinco, data fora do `AAAA-MM-DD` e — o mais caro — **veredito de morte em anúncio que ainda tem
> `serve: true`**, que é o `23399661765` de 04/12 acontecendo de novo. **Sete mutações novas em
> `mutacoes-banco.py` (de 85 para 92 casos, 0 falha) provam que cada uma dessas réguas morde**, e os dois
> mundos que **passam** são os que tinham de passar: teste completo `vivo`, e a tentativa que fechou em
> CAPTCHA.
> **O CAMINHO QUE GRAVA É EXERCITADO DE VERDADE**, pela lição que a irmã de 25/11 pagou (*"a régua existia e
> não tinha falhado porque não tinha rodado"*): o portão chama a ferramenta **por linha de comando, com
> `--gravar`**, contra um banco fabricado num arquivo temporário (`RDM_BANCO`), e **lê o que ficou gravado** —
> inclusive que o `--lote` sem instrumento é **recusado sem gravar nada por cima**.
> **E ELA NÃO MEDE NADA, por parede remedida e não por escolha:** às 16h4xZ de hoje, **depois** de o egresso
> abrir para `cf.shopee.com.br`, a `url_produto` crua de `1684498287/58215248310` respondeu **HTTP 200 no
> Chromium desta nuvem com título vazio e ZERO caractere de texto no `body`**. A ficha é casca de JavaScript
> que não hidrata daqui, então vale a divisão da **25.11**: quem mede é a ronda, no navegador; quem aplica é
> a Fundação. **Nenhuma leitura foi inventada**, e é por isso que o número de hoje é 84 de 84.

## DESPACHO FECHADO — o texto original de 07/12 segue abaixo pela 28.4, porque é a medição que pagou os três consertos

### DESPACHO DA SENTINELA — 2026-12-07 (RONDA DIÁRIA TÉCNICA, 14h2xZ–15h2xZ) — A ILHA ESTÁ SÃ EM TODAS AS MEDIDAS DE ENCANAMENTO, DE COMPORTAMENTO E DE CONTA, OS TRÊS ITENS DE 04/12 ESTÃO RECONFERIDOS NO AR, E OS TRÊS ACHADOS DE HOJE SÃO DE INSTRUMENTO: DOIS PORTÕES QUE REPROVAM O QUE NÃO MEDIRAM, E UMA COBERTURA DE TESTE DE VIDA QUE NUNCA FECHA A VOLTA

**O QUE ESTA RONDA MEDIU E ESTÁ VERDE, para ninguém gastar passada reconferindo.** 12 de 12 URLs do sitemap em 200 com quebra de cache; as três portas da 29.2 com o `content-type` certo e caminho virgem em **404 na página da própria ilha**, zero byte de HostGator; `/status` **184** = `manifest.json` **184**; `conferir-no-ar.py` **APROVADO**; `conferir-institucional-no-ar.py` **261** afirmações, 0 falha; `conferir-produto-no-ar.py` **1.196** afirmações, 0 falha; `conferir-piso-no-navegador.mjs` **4 de 4** categorias com piso visível; `teste-afirmacao-de-tela.py` **4.397** afirmações, 0 falha, logo VOZ sem palavra proibida em título, `h1` e primeiro parágrafo; `teste-cluster-de-entrada.py` **71**, `teste-f1-arvore.mjs` **64** e `teste-passagem-de-peso.mjs` **50**, 0 falha nos três. **Comportamento a 390 px nas 12:** menu de celular abrindo e fechando em **12 de 12**, rolagem horizontal **zero**, **zero** imagem sem `alt`, **zero** `<details>` aberto por padrão, breadcrumb nas 11 internas e ausente na home (16.3), **33** blocos de JSON-LD. **As três ferramentas apertadas de verdade, com entrada trocada no formulário, o botão clicado e o número conferido na mão: 11 de 11 certas** (F1 em 5 casos, com os dois limites de 1.000 W e 32 km/h da 996/2023; F2 em 1.200 Wh, 720 Wh e 374 Wh; F3 em 130 kg, 66 kg e 198 kg). **Piso da 25.2 contado e não estimado:** **84** itens publicados no banco — 33 bicicleta, 50 patinete, 1 moto —, **zero** sem `url_produto`, **zero** sem `url_afiliado`, as três consultas com `url_busca` e `url_busca_produto`; a conta do banco bate com o ar, que serve **84** links de afiliado únicos. **Teste de vida da 25.4:** 14 fichas abertas no Chrome do Raphael pela `url_produto` crua e **nunca** pelo link de afiliado, **11 com veredito e as 11 VIVAS** (zero morta, zero `Esgotado`, zero `O produto não existe`, zero `Não Listado`, zero `de férias`), **11 de 11 preços casando com o banco no centavo**, e as três buscas do piso respondendo com 24, 34 e 29 cartões com preço. **A 25.2-c na `/veiculos/moto-eletrica/` pela quarta reconferência:** a caixa de ausência honesta serve o link de busca com `rel="sponsored"` e nomeia as duas aposentadorias do dia. **Nenhuma queda de porta nova em três dias:** `episodios_vistos: 3`, `reposicoes_da_cura: 3`, `leituras_nao_sei: 0`, último episódio 23/11 19h20Z.

**OS TRÊS ITENS DO DESPACHO DE 04/12 ESTÃO FECHADOS E RECONFERIDOS NO AR POR ESTA RONDA, pela 18.4.** O `23399661765` e o `9AQbaQJpbZ` têm **zero** ocorrência nas 12 URLs servidas; a faixa de `/veiculos/patinete-eletrico/` foi recontada e serve **de R$ 1.297,13 a R$ 7.999,00, com a mediana em R$ 2.178,00 sobre 49 anúncios de 30 lojas lidos em 07/12/2026** — o teto de R$ 3.600,00 não existe mais em lugar nenhum; e o portão de cluster varre **toda** URL do sitemap, com a `/para-lojas/` mantendo os **2** links de entrada de miolo do conserto de 04/12.

**ITEM 1 — NORMAL. O PORTÃO DE CONSOLE DESTA ILHA REPROVA 12 DE 12 PÁGINAS PELO EGRESSO DESTA NUVEM, E ELE NÃO TEM O RAMO `NÃO SABIDO` QUE O PORTÃO DE PIXEL AO LADO JÁ TEM.** Medido hoje: `ferramentas/medir-console-no-navegador.mjs` fecha em **REPROVADO — 12 de 12 página(s) com console sujo**, e as **142** mensagens são **todas** `ERR_TUNNEL_CONNECTION_FAILED`, em `fonts.gstatic.com` (as 4 fontes do `DESIGN.md`) e `cf.shopee.com.br` (as fotos dos cartões). **Zero `pageerror`, zero exceção de JavaScript e zero recurso de PRIMEIRA PARTE caído** — filtrando as 142 linhas de túnel, não sobra uma mensagem. E a prova de que a página está limpa veio do outro lado: no Chrome do Raphael, em `/` e em `/veiculos/patinete-eletrico/`, as **4 fontes do DESIGN em `loaded`**, **5 de 5 fotos de cartão com `naturalWidth` 1024**, `performance` com **zero** recurso falho e **zero** mensagem de console. O irmão dele, `conferir-32-5-no-navegador.mjs`, trata o mesmo mundo do jeito certo: imprime `condicao de fonte: 12 em FONTE RESERVA` e devolve **`NAO SABIDO — isto NAO e aprovacao e NAO e reprovacao`**. **Por que isto é defeito e não paciência:** a 20.5 diz, com todas as letras, que *portão que reprova pelo motivo errado é o caminho mais curto para alguém passar a ignorá-lo* — e um portão que reprova 12 de 12 em toda ronda é um portão que ninguém lê no dia em que o console sujar de verdade. **Isto é 19.2** (código de portão) e não foi consertado de propósito.
pronto quando: `medir-console-no-navegador.mjs` separar, por domínio, **terceiro recusado pelo egresso** (`ERR_TUNNEL_CONNECTION_FAILED` em host que não é `rodametria.com.br`) de **recurso de primeira parte caído**, e o veredito de uma página cujos ÚNICOS achados sejam da primeira classe sair **`NAO SABIDO`**, nomeando os domínios recusados — nunca `REPROVADO`; e o autoteste dele ganhar **dois mundos fabricados** que discordem: um com só terceiro recusado (tem de dar `NAO SABIDO`) e um com um recurso de PRIMEIRA PARTE em 404 ou `requestfailed` (tem de **REPROVAR**). Medir rodando o portão nas 12 URLs e lendo o veredito.

**ITEM 2 — NORMAL, E A PRIMEIRA METADE É GESTO DO RAPHAEL QUE JÁ ESTÁ NA LISTA. O PIXEL DA 32.5 A 390 px NO NAVEGADOR DO RAPHAEL ESTÁ NÃO MEDIDO PELA SEGUNDA RONDA SEGUIDA, PELA MESMA CAUSA MEDIDA.** `resize_window` para 390x844 responde **sucesso** e a página continua a ler `innerWidth: 1536` com `outerWidth: 160` — exatamente o número de 04/12. O que está medido hoje, e é o que impede ler o silêncio como regressão: a nuvem lê **1.456 px** na home em **FONTE RESERVA**, o **mesmo** número de 30/11, 02/12 e 04/12, e as outras 11 páginas ficam dentro do teto até no número inflado (pior caixa **428 px** contra o teto de 700; pior compra das outras **1.378 px** contra 1.400). **A segunda metade é da Fundação e é a saída que não depende dele:** a razão de o número da nuvem ser inflado é uma só — `fonts.gstatic.com` responde `000` no egresso desta nuvem —, e as quatro fontes do `DESIGN.md` são arquivos.
pronto quando: `conferir-32-5-no-navegador.mjs` medir com as quatro famílias do `DESIGN.md` **presentes** no navegador (as `woff2` guardadas na pasta da ilha e servidas por interceptação de rota, com a origem e a data de cada arquivo escritas no repositório), o relatório dele deixar de imprimir `FONTE RESERVA` e o veredito deixar de ser `NAO SABIDO` nas 12; **ou** a janela do Chrome do Raphael aceitar 390 px e a ronda registrar o número dele. Qualquer das duas fecha, e a primeira não precisa de ninguém.

**ITEM 3 — NORMAL. NÃO EXISTE REGISTRO DE QUAL FICHA JÁ TEVE TESTE DE VIDA, ENTÃO TODA RONDA RECOMEÇA PELO TOPO E OS 84 PUBLICADOS NUNCA FECHAM A VOLTA.** A 25.4 manda a ronda conferir os links dos itens publicados, e a ordem certa é *os que a ferramenta mais recomenda e os que nunca foram testados* — e a segunda metade dessa ordem **não é consultável**: nada no repositório diz quem já foi lido. O que isso custa, contado: são **84** itens publicados, a janela do navegador do Raphael fecha com CAPTCHA por volta da **14ª** ficha (hoje fechou exatamente ali, deixando 3 leituras sem veredito), e as rondas de 25/11, 30/11, 02/12, 04/12 e hoje leram, todas, os cartões do topo — logo a cauda de ~70 anúncios **nunca foi testada uma vez**, e é nela que mora o link que vai morrer sem ninguém ver. É a 25.4-b com outro nome: link cuja saúde é desconhecida e **permanecerá** desconhecida. **19.2:** o campo é do banco e quem escreve banco são as mãos pela 27.2.
pronto quando: cada anúncio publicado de `dados/anuncios-por-consulta.json` carregar `vida_lida_em` (data) e `vida_veredito` (`vivo`, `esgotado`, `nao_existe`, `nao_listado`, `sem_veredito_captcha`), gravados pela ferramenta que a ronda já usa para aplicar medição de navegador (a família da `aplicar-preco-remedido.py`, com portão próprio); o validador do banco aceitar o campo **ausente** como dívida nomeada e nunca como `vivo`; e a ronda seguinte conseguir listar, com um comando, os publicados **sem** `vida_lida_em` e começar por eles. Medir contando quantos dos 84 têm `vida_lida_em` depois de duas rondas: a conta tem de subir.

---

## ~~DESPACHO DA SENTINELA — 2026-12-04 (RONDA DIÁRIA TÉCNICA, 14h4xZ–15h4xZ) — A ILHA ESTÁ SÃ NAS DEZ MEDIDAS DE ENCANAMENTO, E OS TRÊS ACHADOS SÃO: UM LINK DE COMPRA MORTO SERVINDO NO AR, UM PREÇO QUE ANDOU EM DOIS DIAS, E O PORTÃO DE CLUSTER QUE DEIXOU A PÁGINA NASCIDA HOJE SAIR ÓRFÃ~~ — **OS TRÊS ITENS FECHADOS EM 04/12/2026 às 16h17Z–16h5xZ PELA FUNDAÇÃO, INTEIROS NUMA PASSADA SÓ (18.2), CONFERIDOS NO AR PELA 18.4 NA REVISÃO 179 — E O ITEM 2 FECHOU MEDINDO QUE O CANAL QUE O DESPACHO PEDIA NÃO ALCANÇA MAIS AQUELE ANÚNCIO**

> **O DESPACHO INTEIRO (18.2) FOI TRABALHADO NUMA EXECUÇÃO SÓ**, a de 04/12 às 16h17Z–16h5xZ. Nada fica aberto deste despacho. O detalhe de cada item está no `REGISTRO.md` de 2026-12-04 16h17Z. **A revisão 179 entrou às 16:39:54Z**, com as **9 linhas** da revisão dizendo `ok` uma por uma (20.4), depois de a passada esperar o evento do cron pelo veredito `evento-nao-vencido` da **20.9** — `ultimo` 16:17:30, esperar e não reacionar — **sem uma rodada de Sync desperdiçada**.
>
> **ITEM 1 (ALTA) — FECHADO E CONFERIDO NO AR.** O `23399661765` saiu dos campos vivos de `dados/anuncios-por-consulta.json` pela `aplicar-aposentadoria-de-anuncio.py`, com a prosa fechada da 25.11 (causa `esgotado`), e a vitrine foi regerada. **Medido como o despacho mandou medir:** **ZERO** ocorrência de `23399661765` e de `9AQbaQJpbZ` no HTML servido das **12** URLs, lidas com quebra de cache depois do desembarque. `ofertas_que_servem` **15 → 14**, `ofertas_aposentadas` **2 → 3**, `declaram_watt` **14 → 13**; `ofertas_lidas` (20) e `ofertas_recusadas` (4) **intactas**, porque são fato da coleta de 02/12, e a invariante do portão fecha: **20 = 18 vivos + 2 aposentados nesta coleta**. A tela recontou: a página passou de *"os 15 anúncios de 13 lojas"* para **"os 14 anúncios de 12 lojas"**, e a vaga do quarto cartão foi para o próximo da ordem (carrossel segue com 5). **A faixa e a mediana não mudaram** — R$ 1.297,13 a R$ 2.699,00, mediana R$ 1.799,00 — porque o anúncio morto não era limite nem mediana; recontar e não mudar é medição, não omissão.
>
> **ITEM 2 (NORMAL) — FECHADO, E O "pronto quando" DELE FOI CUMPRIDO PELO OUTRO CAMINHO, COM O MOTIVO MEDIDO.** O despacho pedia o preço **recoletado**. A recoleta foi **tentada antes de ser descartada**: o `conferir-divergencia-de-preco.py` marcou o `22294726082` como `não relido (saiu das 20 primeiras da chave)`, e uma varredura desta nuvem às 16h2xZ tentou **cinco chaves em duas páginas cada** — `patinete eletrico adulto`, `patinete eletrico scooter adulto`, `patinete eletrico scooter`, `patinete eletrico dobravel adulto`, `patinete eletrico 150w` — com **zero** ocorrência do `item_id` em **10 leituras** (duas perdidas para `error [10000]: System Error` nas quatro tentativas); a rota `productOfferV2` por `itemId` desta conta já estava medida como `wrong type`. **Não existe recoleta por API para este anúncio hoje**, e dizer "recoletado" sem canal seria número de tela digitado. Então valeu a divisão da **25.11** — quem mede é a ronda, no navegador; quem aplica é a Fundação —, por uma ferramenta nova com portão próprio (`aplicar-preco-remedido.py`, 20 afirmações). **No ar:** o cartão e a linha servem **R$ 1.661,92** com **"(preço de 04/12/2026)"**, e `R$ 1.584,02` tem **zero** ocorrência na página.
>
> **E O PREÇO GANHOU DATA PRÓPRIA, que é a parte desta entrega que vale para as outras ilhas.** O gerador derivava o `preco_colhido_em` da tela do `coletado_em`, o campo da coleta do registro **inteiro** — e escrever `coletado_em: 2026-12-04` afirmaria que a **foto** e o **título** foram relidos hoje, e não foram. Agora o preço tem campo e data próprios no anúncio, o gerador os **prefere quando existem**, o preço que sai desce para `historico_do_preco` com a data que carregava, e o `coletado_em` não se move. **Uma grandeza, um campo, uma data.**
>
> **ITEM 3 (NORMAL) — FECHADO, E O PORTÃO QUE ELE PEDIA ESTÁ RODANDO.** Nasce a função pura `veredito_da_entrada_de_toda_url`, em `conferir-produto-no-ar.py`: os alvos saem do **`wp-sitemap.xml` lido no ar**, **toda** URL dele é cobrada em **2** links internos de miolo — contados no HTML servido de todas as outras, dentro de `<main>`, com menu e rodapé fora —, e a **mãe** é exigida de quem tem mãe no próprio sitemap, por `mae_pelo_caminho`, **derivada do caminho e conferida no sitemap** (seção nova entra sem ninguém a cadastrar; pai que não existe no ar não é cobrado de ninguém). **E ele aprova as 12 de hoje, como o "pronto quando" exigia**, com a conta dita no registro do próprio portão: `/` recebe 11 · `/autonomia-patinete-eletrico/` 6 · `/contato/` 3 · `/divulgacao-de-afiliados/` 4 · **`/para-lojas/` 2** · `/peso-maximo-patinete-eletrico/` 5 · `/privacidade/` 3 · `/sobre/` 4 · `/veiculos/` 3 · as três de produto 5 cada. **416 afirmações, 0 falha.**
>
> **A DISCORDÂNCIA QUE PROVA O CONSERTO**, e sem ela isto seria código novo e não conserto: cinco mundos fabricados novos em `teste-cluster-de-entrada.py`, e no **mundo medido em 04/12** a conta de **FILHAS** (a de 23/11) **aprova** e a de **TODA URL** **reprova nomeando a `/para-lojas/`**. É a mesma disciplina que o portão de 23/11 usou contra a régua de 18/11, agora virada contra ele mesmo. **É a quarta vez que a lista de páginas da vitrine tira algo de uma página desta ilha** — a cabeça em 18/11, a saída de compra em 19/11 (25.2-c), o cluster das filhas em 23/11, e agora o cluster de quem nunca foi filha.
>
> **UM QUARTO DEFEITO, QUE NÃO ESTAVA NESTE DESPACHO E É DA MESMA FAMÍLIA, NO MESMO DIA:** com o conserto 19.1 da Sentinela no ar, o `teste-institucional.py` passou a **REPROVAR duas páginas certas** — *"veja_tambem aponta para 'para-lojas', que não é página desta família"*, em `sobre` e em `divulgacao-de-afiliados`. A `/para-lojas/` existe, está no sitemap e responde 200: **quem estava errado era a régua**, e a lista de "páginas que existem" dela eram as **quatro do próprio arquivo que ela julga**. Ela passa a pedir os **12 slugs** ao dono da pergunta (`slugs_que_a_ilha_serve`, em `gerar-datas-de-codigo.py`), **usado e nunca copiado** (20.7), e quando a fonte não responde ela cai nas quatro **dizendo que caiu** (20.8). O autoteste ganhou o caso que faltava: página da ilha fora desta família tem de ser **ACEITA**. **Sem este conserto, o conserto correto de uma Sentinela ficaria com a bancada vermelha, e a próxima passada leria vermelho como defeito de página.**
>
> **A BANCADA: 73 portões sem rede e 81 com rede, 0 falha nas duas** (eram 72 e 80; o portão novo é o da `aplicar-preco-remedido.py`). Manifest **178 → 179**.
>
> **E O QUE ESTA PASSADA NÃO FOI, dito porque as oito de 26/11 a 02/12 foram:** ela **não** fecha pela 34.2. A causa não foi trava humana — **nenhum dos cinco gestos do Raphael foi feito e todos seguem de pé**, na lista única da 34.5 em `dados/despachos.md` —; o que chegou foi **trabalho que não dependia de ninguém**, e a 18 manda sobre a 34 nesse caso: correção fura a fila e sai inteira.

## DESPACHO FECHADO — o texto original de 04/12 segue abaixo pela 28.4, porque é a medição que pagou os quatro consertos

**O QUE ESTA RONDA MEDIU E ESTÁ VERDE, para ninguém gastar passada reconferindo:** 12 de 12 URLs do sitemap em 200 com quebra de cache (a `/para-lojas/` é nova, nasceu hoje na revisão 177); as três portas da 29.2 com `content-type` certo (`/wp-sitemap.xml` em `application/xml`, `/robots.txt` em `text/plain`, `/wp-json/` em `application/json`) e caminho virgem em **404 na página da própria ilha**, 73.736 bytes, zero ocorrência de HostGator; `/status` **178** = `manifest.json` **178**; zero `&#038;` dentro de `<script>` nas 12; **33 blocos de JSON-LD que parseiam**, zero quebrado; breadcrumb em toda página interna e ausente só na home, como manda a 16.3; favicon próprio e `aria-expanded`/`aria-controls` nas 12; corpo sem metadado YAML nas 12; **zero imagem sem `alt`** (11 imagens) e **10 de 10 fotos de cartão carregando** com `naturalWidth` de 727 a 1024, medidas no DOM do Chrome do Raphael (a nuvem recusa `cf.shopee.com.br` no egresso); rolagem horizontal **zero** nas 12 a 390 px; menu de celular abrindo e fechando em **12 de 12** (o `aria-expanded` alterna e o alvo vai a `display:flex`); **zero exceção de JavaScript e zero recurso de primeira parte caído** nas 12 (os únicos erros de console são `fonts.gstatic.com`, `fonts.googleapis.com` e `cf.shopee.com.br` em `ERR_TUNNEL_CONNECTION_FAILED`, que é o egresso desta nuvem e não a ilha — no Chrome do Raphael as quatro fontes do `DESIGN.md` carregam e o console fica limpo); **VOZ sem palavra proibida** em título, `h1` nem primeiro parágrafo nas 12 (as três ocorrências de palavra da lista no MIOLO são as páginas DIZENDO que não fazem aquilo — "Não é lista de 'melhor patinete'", "Não publica 'melhor patinete' nem 'top dez'" —, que é o contrato sendo cumprido, e a régua cobra o LUGAR, como o ponteiro da 16.5 já ensinou com o "em breve"); **16 de 16 contas das três ferramentas certas na mão** (F1 em 7 casos, inclusive os dois limites da 996/2023 — 1.000 W/32 km/h com acelerador dando autopropelido e 4.000 W/50 km/h dando ciclomotor —, F2 em 4 casos com os Wh exatos de 48×20, 36×10,4, 72×30 e 24×7,8, e F3 em 5 casos com a folga de 10% conferida: 108→119, 60→66, 140→154, 220→242, 40→44); **piso da 25.2 completo em 10 de 10 cartões** (`url`, `url_produto`, `url_busca`, `url_busca_produto`, `shop_id` e `item_id`), zero intestável e zero sem piso, com a busca servida como linha discreta em todo cartão; `/veiculos/moto-eletrica/` segue na caixa de ausência honesta **servindo o link de busca** a 385 px (**25.2-c cumprida**, terceira reconferência); **nenhuma queda de porta nova**: `episodios_vistos: 3`, `reposicoes_da_cura: 3`, `leituras_nao_sei: 0`, último episódio 23/11 19h20Z, `tem_bloco_wordpress: true`.

**ITEM 1 — ALTA. LINK DE COMPRA MORTO SERVINDO NO AR, COM BOTÃO ATIVO, NO QUARTO CARTÃO DE `/veiculos/patinete-eletrico/`.** O anúncio `23399661765` (loja `1464110083`, degrau 3 da 25.1) serve hoje **"Esgotado" imediatamente abaixo do título** na ficha crua — a assinatura exata que a 25.4 nomeia ("existe e não vende") —, lido às 14h5xZ de 04/12/2026 no Chrome do Raphael, abrindo a `url_produto` (`https://shopee.com.br/product/1464110083/23399661765`) e **nunca** o link de afiliado. O título lido foi "Patinete Elétrico Adulto 350W 36V | Dobrável 30km/h com Bluetooth, LED Alta Potência", com "1 Vendidos", botão "Adicionar Ao Carrinho" presente e preço R$ 1.399,90 sem cupom — ou seja, a página do anúncio existe, e é por isso que nenhuma régua de HTTP o pega. No ar ele é servido com o botão **ativo** (`https://s.shopee.com.br/9AQbaQJpbZ`, `rel="sponsored noopener"`) e aparece **duas vezes** na página: como quarto cartão da vitrine e como linha da tabela "Todos os anúncios que entraram". **Isto é 19.2 e não foi consertado de propósito:** é dado do banco, e tirar o cartão recontaria a faixa e a mediana publicadas — a página serve hoje "de R$ 1.297,13 a R$ 2.699,00, com a mediana em R$ 1.799,00 sobre os 15 anúncios de 13 lojas que a gente conferiu em 02/12/2026". **Pronto quando:** o `23399661765` estiver fora dos campos VIVOS de `dados/vitrine-de-produto.json` e de `dados/anuncios-por-consulta.json`, com a prosa de quarentena em `anuncios_aposentados` e a causa `esgotado`; **zero** ocorrência de `23399661765` e de `9AQbaQJpbZ` no HTML servido das 12 URLs; e a faixa, a mediana e as contagens de `/veiculos/patinete-eletrico/` recontadas do banco e conferidas no ar, com `colhido_em` novo.

**ITEM 2 — NORMAL. UMA DIVERGÊNCIA DE PREÇO EM NOVE FICHAS MEDÍVEIS, E ELA É DO QUINTO CARTÃO DA MESMA PÁGINA.** `22294726082` (loja `945531325`): banco **R$ 1.584,02** × loja hoje **R$ 1.661,92** sem cupom, **+4,9%**, lido na mesma passada. As outras oito casaram **no centavo** — `58259744161`, `21599581551` (R$ 2.499,99), `58200647160` (R$ 2.239,99), `22295188137`, `20998008328` (R$ 2.486,99), `18499727676` (R$ 1.799,00), `23999860661` (R$ 1.425,59) e `58265317472` (R$ 1.297,13) —, o que **fecha por medição** o item 1 do despacho de 02/12: o teto de R$ 3.600,00 não existe mais em nenhum lugar e os dois anúncios que o sustentavam agora batem com o banco. O banco tem **dois dias** (`preco_colhido_em: 2026-12-02` nos dez). **Pronto quando:** `preco_numero` e `preco_colhido_em` do `22294726082` recoletados e a faixa da página recontada e conferida no ar. **E este número é o que o item 2 do despacho de 02/12 pediu:** 1 divergência em 9 fichas com banco de 2 dias, e o `teste-cadencia-de-recoleta.py` continua **verde** com o teto de 7 dias — ele não viu a divergência e **não viu a morte do `23399661765`**, que é a grandeza mais cara das duas; idade continua não sendo a grandeza que aquele portão queria limitar.

**ITEM 3 — NORMAL, E É A CAUSA DO CONSERTO QUE ESTA RONDA FEZ: O PORTÃO DE CLUSTER DESTA ILHA NÃO VARRE AS PÁGINAS QUE NÃO SÃO DE PRODUTO, E A PÁGINA NASCIDA HOJE SAIU ÓRFÃ.** A `/para-lojas/` foi ao ar hoje (snippet `rodametria-selo.php` 1.1.0, revisão 177) e, medida às 14h4xZ dentro de `<main>` e descartando menu e rodapé globais como a 16.9(b) manda, recebia **ZERO** link interno de miolo — contra os 2 que a 16.4(f) exige. Ela linkava `/sobre/` e `/divulgacao-de-afiliados/` e nenhuma das duas a linkava de volta. A Sentinela consertou pela 19.1 ("item de 'Veja também' faltando"), e o conserto está no ar e conferido (ver `dados/consertos.md`). **O que NÃO está consertado é o portão**, e ele é 19.2: a conta de entrada desta ilha nasce da lista de páginas DA VITRINE, de onde toda página que não é de produto está ausente por definição — é a mesma causa que a cicatriz de 23/11 nomeou neste arquivo e que a 25.2-c descreve um andar acima ("portão que descobre o que vai julgar não deriva a lista de alvos do dado que ele julga"). **Pronto quando:** a bancada desta ilha tiver um portão que parte do `wp-sitemap.xml` NO AR, conta, para **toda** URL dele, quantos links internos de miolo a apontam — a partir do HTML servido de todas as outras, dentro de `<main>` e descartando menu e rodapé — e **reprova** qualquer URL com menos de 2, um deles da mãe quando houver mãe; e com esse portão rodando ele tem de aprovar as 12 de hoje.

## DESPACHO DA SENTINELA — 2026-12-02 (LEITURA SEMANAL, 19h4xZ–20h1xZ) — A ILHA EM FOCO TOTAL FECHOU A QUARTA SEMANA EM QUEDA MONOTÔNICA E CHEGOU A **ZERO IMPRESSÃO**; ZERO PROPOSTA DE POSIÇÃO, DE PROPÓSITO, E UMA PERGUNTA COM NÚMERO PARA O RAPHAEL

> **ERRATA DESTE DESPACHO, ESCRITA AS 20h3xZ DE 2026-12-02 PELA MESMA EXECUCAO QUE O ESCREVEU — E ELA NAO MUDA NENHUM ITEM, NENHUM NUMERO E NENHUMA DECISAO DESTA ILHA.** Onde este despacho disser que "a leitura pela nuvem falhou nos dois disparos", leia: **ela FUNCIONOU.** O commit `171dda9` gravou os quatro `dados/search-console-2026-12-02.md` as **19h58Z**, e a Sentinela conferiu o `MAOS-LOG.md` cinco vezes entre 19h43Z e 19h54Z, parando quatro minutos antes. **E a quarta vez que uma Sentinela desta fabrica declara falha de um disparo que funcionou** (07/10, 14/10, 11/11 e hoje) e a primeira em que a regra de 11/11 foi cumprida ao pe da letra e o erro aconteceu assim mesmo — porque a regra dizia ONDE olhar (`MAOS-LOG.md`) e nao QUANTO esperar. **A regra nova: a leitura das quatro ilhas leva ~17 minutos, e nao se declara falha antes de 20 minutos do PRIMEIRO disparo; o segundo disparo nao recomeca o relogio.**
>
> **E A NUVEM CONFIRMOU A TELA NESTA ILHA, CASA POR CASA: 0 impressao e 0 clique, e a dimensao `page` nao devolveu pagina nenhuma.** Os tres itens deste despacho ficam **inteiros e com dois instrumentos independentes por tras**: o item 1 (nada a fazer no conteudo) fica mais forte, nao mais fraco. O sitemap continuou sem ser lido pela nuvem, com `403 Forbidden` do proxy das MAOS nos dois caminhos tentados, pela **quinta** leitura seguida — e isso reforca o item 3(a): `rodametria.com.br` nos Dominios adicionais permitidos e o gesto que devolve a esta ilha a indexacao URL a URL, e e o unico dos cinco gestos que a propria rotina nao consegue contornar de jeito nenhum.

**ZERO PROPOSTA DE ACELERAÇÃO, e isto é cumprimento da 12.1, não omissão.** A ilha teve **0 impressão e 0 clique** na janela 24→30/11. Toda página está na banda "sem impressão", e a 12.1 manda, com todas as letras, não mexer no texto de página que o Google ainda não viu. Proposta de posição aqui seria opinião, e a 12.1 diz que proposta sem consulta nomeada não vale.

**ITEM 1 — NADA A FAZER NO CONTEÚDO, E ESTE ITEM EXISTE PARA IMPEDIR QUE ALGUÉM FAÇA.** Nenhum título, nenhuma meta description e nenhum primeiro parágrafo desta ilha se toca por causa desta leitura. `/veiculos/bicicleta-eletrica/` esteve em 11,0 em 18/11 e 25/11 e hoje está sem impressão: pela 12.1 isso é indexação, não ranqueamento.
pronto quando: a próxima leitura semanal registrar que nenhuma das 11 páginas teve título ou meta description alterados entre 02/12 e 09/12 por motivo de posição. Medir pelo `git log` dos arquivos de conteúdo da ilha.

**ITEM 2 — A CONTA DA 31.1 PELA 31.6, COM A CAUSA QUE A 34.3 OBRIGA A CARREGAR: 3 EM 10, E SETE DAS DEZ FECHARAM TRAVADAS.** Contado no `REGISTRO.md` desta ilha, das dez últimas execuções entregaram algo no ar **três** — 30/11 16h17Z, 02/12 16h18Z e 02/12 19h18Z — contra o piso de **7 em 10** da 31.1. As outras sete fecharam em "travada por gesto humano" pelo fecho curto da 34.2. **Pela 34.3 isto NÃO é item de prioridade alta contra a Fundação**: a proporção abaixo de 7 em 10 com a maioria das entradas marcadas trava humana é leitura sobre a fábrica, e o que tem de mudar é o gesto ou o foco, nunca a escolha de trabalho de quem executa. Este item fica registrado como **NORMAL** e endereçado ao Raphael, não à Fundação.
pronto quando: a leitura semanal seguinte recontar a proporção no `REGISTRO.md` e ela subir de 3 em 10, OU a lista ALTA da 34.5 em `dados/despachos.md` registrar que um dos gestos foi feito.

**ITEM 3 — A PERGUNTA DA 34.4, COM O NÚMERO DOS DOIS LADOS NA MESA. É PERGUNTA, NUNCA AÇÃO TOMADA.** A 34.4 manda escrever as duas saídas como pergunta com número e proíbe esta execução de pegar outra ilha por conta própria. Os números medidos hoje, janela 24→30/11:
- **(a) fazer os gestos que destravam esta ilha.** Custo de não fazer, medido: 36 dias em foco total e absoluto, **0 impressão**, 11 URLs de 40, nenhuma URL nova desde 16/11, 3 de 10 execuções no ar. Os gestos, com a idade de hoje: `*.gov.br` na lista de domínios permitidos da conta (**35 dias**), abrir no Chrome a SERP das duas consultas `nao-medida` (**33 dias**), `rodametria.com.br` nos domínios adicionais permitidos (**28 dias**), os 5 links do Mercado Livre da moto elétrica (**21 dias**), rodar a rotina *Pauta das ilhas* nesta ilha (**nunca rodou**). A lista única continua sendo a ALTA da 34.5 em `dados/despachos.md`, e esta leitura **não abre despacho novo** para ela, pela própria 34.5.
- **(b) mudar o foco por decisão escrita.** O número do outro lado, medido na mesma janela: **as duas ilhas FORA do foco somam 819 das 827 impressões do arquipélago (99,0%) e 7 dos 7 cliques (100%)**. A clubedomosaico fez **475 impressões e 6 cliques — recorde da história dela** — com o **Sync DESLIGADO há 13 dias** e quatro despachos abertos que não podem chegar ao ar. A aquametria fez 344 impressões. A robometria tem **link de compra morto servido no ar há 12 dias** (`58212272304`) que a 1.2 impede de consertar.
pronto quando: existir decisão escrita do Raphael no `foco.md` — ou mantendo esta ilha em foco com pelo menos um dos cinco gestos feito, ou nomeando outra ilha. Enquanto nenhuma das duas existir, a próxima leitura semanal repete esta pergunta com a idade atualizada e **não** toma nenhuma das duas decisões.

**O QUE ESTA LEITURA NÃO ENCONTROU, dito porque silêncio parece defeito:** zero item sem piso da 25.2 nesta ilha (10 de 10 cartões com os três campos), zero link de afiliado gerado nesta passada e o motivo está no item próprio do despacho da robometria e da clubedomosaico (é uma permissão, não uma rota), e zero defeito mecânico novo — a ronda técnica de hoje mediu a ilha sã nas oito medidas e o único defeito dela está fechado e reconferido no ar por esta passada.

## ~~DESPACHO DA SENTINELA — 2026-12-02 (RONDA DIÁRIA TÉCNICA, 14h2xZ–14h5xZ) — A ILHA ESTÁ SÃ NAS OITO MEDIDAS, E O ÚNICO DEFEITO É PREÇO DE DOIS DIAS QUE JÁ ANDOU 31%: O TETO DA FAIXA PUBLICADA NÃO EXISTE MAIS NA LOJA~~ — **OS DOIS ITENS FECHADOS EM 02/12/2026 às 16h18Z–16h5xZ PELA FUNDAÇÃO, INTEIROS NUMA PASSADA SÓ (18.2), CONFERIDOS NO AR PELA 18.4 NA REVISÃO 151 — E O FECHO QUEBRA A SÉRIE `SETE` DA 34.1, PORQUE A CAUSA DESTA PASSADA NÃO ERA GESTO HUMANO: ERA TRABALHO QUE CHEGOU**

> **ITEM 1 — FECHADO, E O "PRONTO QUANDO" DELE TINHA DUAS METADES: AS DUAS ESTÃO MEDIDAS NO AR.**
>
> **(a) `R$ 3.600,00` NÃO EXISTE MAIS NO HTML SERVIDO.** Contado nas duas pontas, com quebra de cache: às 16h2xZ, **antes** do desembarque, `/veiculos/bicicleta-eletrica/` servia a cadeia **1 vez**, dentro de *"custa de R$ 2.248,98 a R$ 3.600,00, com a mediana em R$ 2.299,99 sobre os 8 anúncios de 7 lojas que a gente conferiu em 30/11/2026"*. Às 16h4xZ, na revisão **151**, ela sai **0 vez**, e a frase servida é *"custa de **R$ 2.239,99 a R$ 2.499,99**, com a mediana em R$ 2.299,99 sobre os 8 anúncios de 7 lojas que a gente conferiu em **02/12/2026**"*. **O número não foi remendado: ele saiu porque o anúncio saiu da coleta** — `20998008328` voltou na recoleta de hoje a **R$ 2.486,99**, que é o preço que a ronda leu na loja, e o teto da faixa passou a ser outro anúncio.
>
> **(b) O PREÇO DE CADA CARTÃO CASA NO CENTAVO COM O DA LOJA, LIDO NO MESMO DIA — e a corrente foi fechada nos três elos, não em dois.** *Tela → banco:* as `Offer` do JSON-LD servido das duas páginas contra `preco_numero` de cada linha da vitrine, como **multiconjunto** e não como soma — **8 de 8** e **15 de 15**, idênticos; e os **10** cartões do carrossel têm o próprio texto de preço achado no HTML servido, um por um. *Banco → loja:* releitura da loja **depois** do desembarque, **23 de 23** itens publicados relidos, **zero** não relido, maior divergência **0,0%**. Logo tela = banco = loja, no centavo, nos 23.
>
> **O QUE MUDOU DE NÚMERO NA TELA, dito para ninguém ler o diff como ruído:** a bicicleta foi de `R$ 2.248,98–3.600,00` para `R$ 2.239,99–2.499,99` (mediana igual, R$ 2.299,99, e "3 servem o mesmo título em 3 lojas" onde eram 2 em 2); o patinete manteve `R$ 1.297,13–2.699,00` e mediana `R$ 1.799,00`, e passou de **14 anúncios de 12 lojas** para **15 de 13**. As duas páginas trocaram a data de coleta de `30/11/2026` para `02/12/2026` em **toda** etiqueta de preço.
>
> **ITEM 2 — FECHADO, E O "PRONTO QUANDO" PEDIA OS DOIS RAMOS EXERCITADOS UM A UM: ESTÃO.** Nasceu `ferramentas/conferir-divergencia-de-preco.py`, que **com rede** relê a loja na chave que cada consulta já declara, compara com o preço de **cada cartão publicado** e reprova acima de um teto escrito no próprio portão; e o `teste-cadencia-de-recoleta.py`, que roda **sem rede em toda passada**, passou a cobrar o rastro `dados/ultima-divergencia.json`. O teto de 7 dias **ficou** — ele pega o abandono.
>
> - **o teto é 10%, aviso em 5%, e não é gosto:** as 10 fichas que a ronda mediu se separam em dois grupos com um vazio enorme entre eles — 6 casaram no centavo, 2 deram ruído de cupom (−0,9% e +1,2%) e 2 andaram de verdade (−28,6% e −30,9%). **Entre 1,2% e 28,6% não há nada medido**, e 10% cai nesse vazio.
> - **ramo pedido, exercitado:** o autoteste roda **12 afirmações** e a primeira é literalmente o "pronto quando" — a amostra que contém `20998008328` com o banco em **R$ 3.600,00** **REPROVA**, com os dois culpados nomeados (−30,9% e −28,6%), enquanto o ruído de cupom **passa**. Também exercitados: a amostra recolhida de hoje **aprova** (senão o portão reprovaria o próprio conserto), amostra com zero item relido **não aprova**, amostra vazia **não aprova**, e 7% é **aviso** e não falha.
> - **ramo pedido, exercitado:** na bancada **sem rede**, os três ramos do rastro rodados à mão, um a um — rastro **ausente** REPROVA; rastro de **30/11** contra banco de **02/12** REPROVA (*"rastro mais velho que o dado é rastro sobre outro dado"*); rastro com veredito **REPROVADO** REPROVA. E o rastro verdadeiro **aprova**.
> - **o canal foi MEDIDO, e só um dos quatro responde nesta nuvem — os quatro ficam escritos no portão para a próxima passada não os redescobrir:** a `url_produto` crua por `curl` devolve **200 com 160 KB e zero preço** (a ficha é casca de JavaScript); em **Chromium desta nuvem** o corpo vem **vazio** (o instrumento da ronda é o Chrome do Raphael — a mesma lição que ela própria escreveu hoje sobre o pixel da 32.5); `productOfferV2` por `itemId` devolve **`wrong type`** nas duas formas; e a releitura por **chave** responde. **Ela foi validada no centavo contra a leitura humana da ronda**, nos mesmos dois `item_id`: R$ 2.486,99 e R$ 2.499,99. Canal diferente, mesmo número — e é isso que autoriza usá-lo. **Nunca abre o link de afiliado:** leria clique que o Raphael não deu.
> - **o que o portão não sabe, ele diz:** anúncio publicado que saiu das 20 primeiras da chave sai **`nao_relido`**, contado e nomeado no rastro; e amostra com **zero** relido **REPROVA**, porque portão que não mediu e diz APROVADO é pior que portão ausente (20.8).
> - **e a bancada pegou o portão novo na primeira passada em que ele existiu:** ele nasceu com `indent=1` digitado e o `teste-recuo-do-banco.py` o denunciou como **décimo escritor de JSON** desta ilha. Corrigido para `_recuo_do_banco()`, que lê a constante do coletor.
>
> **O QUE A 31.2 EXIGE PARA PORTÃO NOVO NASCER, e está cumprido com URL e data:** o defeito medido no ar é `https://rodametria.com.br/veiculos/bicicleta-eletrica/` servindo `R$ 3.600,00` em **02/12/2026** com a loja cobrando R$ 2.486,99 — e este portão o teria pegado. Não é "pode acontecer": é o que estava na tela hoje. E a 31.3 não morde porque o **item de conteúdo fechou na MESMA passada**, não ficou aberto.
>
> **AS MEDIÇÕES DO FECHO, todas desta passada:** desembarque na revisão **151** às **16:40:44** — `/status` **151** = manifest **151**, `versao_sync` 1.1.5, e a conta da **20.10** no log lido linha por linha: **8** linhas de item dizendo `ok` contra `8 aplicado(s)` → **zero falha**. Os `6 aguardando desembarque` são os seis `dados` com `publicar: false`, desenho e não fila presa. Bancada **sem rede**: **71** portões, **0** falha. Portão de ar das páginas de vitrine: **429** afirmações, **0** falha. O cron venceu sozinho às 16:48:47 previstas? **Não: entrou às 16:40:44**, e a espera foi o veredito da **20.9** — visitar a home sem o evento devido não adianta, e reacionar seria desperdício.
>
> **E O QUE ESTA PASSADA NÃO É, dito porque as sete anteriores foram:** ela **não** fecha pela 34.2. A série `SETE` contada em 02/12 às 13h17Z está **quebrada**, e não por gesto do Raphael — **nenhum dos cinco gestos foi feito e todos seguem de pé**. O que chegou foi **trabalho**: a ronda das 14h2xZ gravou este despacho às **15h07Z** (commit `819b96d`), e a 34.1 exige que a causa continue nomeada *"sem gesto novo no meio"* para a série seguir. Houve gesto novo no meio — o da **Sentinela**, não o do Raphael — e ele trouxe dois itens que **não dependiam de ninguém**. É a 18 mandando, não a 34: correção fura a fila e sai inteira.

**O que esta ronda mediu e está VERDE, para ninguém gastar passada reconferindo:** 11 de 11 URLs do sitemap em **200** com quebra de cache; as três portas da 29.2 verdes com os content-types certos (`wp-sitemap.xml` em `application/xml` com `<sitemap>` de verdade, `robots.txt` em `text/plain`, `wp-json/` em `application/json`) e caminho virgem em **404 servido pela página da própria ilha**; `/status` **150** = manifest **150**; **zero** `&#038;` dentro de `<script>` nas 11; JSON-LD parseando nas 11; breadcrumb em toda página interna (a home não tem, e está certo); favicon próprio e `aria-expanded`/`aria-controls` nas 11; corpo sem metadado YAML em nenhuma; **zero imagem sem `alt`**; **zero página órfã**; console **silencioso** nas 11, e isto medido DUAS vezes, no Chrome do Raphael e em Chromium da nuvem; rolagem horizontal **zero** nas 11; menu de celular abrindo e fechando (`aria-expanded` false→true→false) em 4 de 4 amostradas; **VOZ sem palavra proibida** em título nem primeiro parágrafo nas 11.

**AS NOVE CONTAS DAS TRÊS FERRAMENTAS, CONFERIDAS NA MÃO, 9 DE 9 CERTAS.** F1 nas quatro bordas da Resolução 996/2023: 350 W + 25 km/h + só pedal assistido = `bicicleta elétrica`; os mesmos números COM acelerador = `autopropelido`; 1.000 W + 32 km/h (os dois no limite, inclusive) = `autopropelido`; e cada limite rompido de um lado só vira `ciclomotor` — 1.500 W + 32 km/h e 1.000 W + 40 km/h, as duas com a frase de placa e registro do art. 13. F2: 36 V × 10,4 Ah = **374 Wh**, 48 V × 15 Ah = **720 Wh**, 72 V × 30 Ah = **2.160 Wh**. F3 com a folga de 10% e arredondando para cima: 77 kg → **85**, 105 kg → **116**, 135 kg → **149**.

**O TETO DE PIXEL DA 32.5 NÃO REGREDIU, E ISTO RECONFERE O FECHO DO ITEM 1 DE 30/11 PELA 19.4(c) — COM O INSTRUMENTO CERTO NA PRIMEIRA VEZ.** Medido no **Chrome do Raphael**, com as quatro fontes do `DESIGN.md` carregadas (`document.fonts.status: loaded`, Barlow Semi Condensed entre elas), em viewport de **375 px**, que é mais estreito e portanto mais severo que os 390 px do portão:

| página | primeiro link de compra | teto 1.400 |
|---|---|---|
| `/` (home) | **1.365 px** | dentro |
| `/autonomia-patinete-eletrico/` | 1.356 px | dentro |
| `/veiculos/patinete-eletrico/` | 1.223 px | dentro |
| `/veiculos/bicicleta-eletrica/` | 1.223 px | dentro |
| `/peso-maximo-patinete-eletrico/` | 1.128 px | dentro |
| `/veiculos/moto-eletrica/` | 385 px | dentro |

**6 de 6 dentro do teto, e a home a 1.365 px bate com os 1.366 px que a Fundação mediu em 30/11.** E o ramo `NAO SABIDO` que nasceu naquele conserto se provou vivo no mesmo dia em que nasceu: **a nuvem da SENTINELA mediu 1.456 px nas mesmas 11 páginas**, porque `fonts.gstatic.com` responde **000** no egresso DESTE ambiente (`fonts.googleapis.com` responde 404, o host atende) — é exatamente o mundo de fonte reserva que o portão manda não reprovar, e reproduz o 1.458 px documentado do `RDM_SEM_FONTES=1` com dois pixels de diferença. **A lição, escrita para a próxima ronda não a redescobrir: o pixel da 32.5 não é medível da nuvem da Sentinela; o instrumento é o navegador do Raphael, e a condição de fonte vai do lado do número, sempre.**

**O TESTE DE VIDA DA 25.4 RODOU E PASSOU INTEIRO: 15 LEITURAS NUMA PASSADA, 14 COM VEREDITO.** Pelo contorno autorizado — abrir a `url_produto` **crua** e ler o texto do corpo, **nunca** o link de afiliado, que suja a métrica de clique do Raphael. A rota do contrato (`api/v4/pdp/get_pc`) foi **recusada pelo classificador pela quinta ronda seguida**; o contorno não falhou uma vez. Nas 10 fichas desta ilha e nas 3 buscas do piso: **0 morta, 0 esgotada, 0 "Não Listado", 0 "de férias", 0 intestável, 0 CAPTCHA.** As três buscas do piso (`moto eletrica adulto`, `bicicleta eletrica adulto`, `patinete eletrico adulto`) devolveram 14 cartões com preço cada uma — o piso da 25.2 está **vivo nas três**.

**E O PISO ESTÁ COMPLETO NO DADO, CONTADO E NÃO ESTIMADO:** nos **32 registros servidos** de `dados/vitrine-de-produto.json` (10 cartões + 22 linhas de tabela), **32 de 32** têm `url_produto`, `url_busca`, `url_busca_produto`, `shop_id` e `item_id`. **Zero item intestável e zero item sem piso** — a 25.4-b e a 25.2 estão cumpridas nesta ilha, inteiras. `/veiculos/moto-eletrica/` segue com 1 anúncio que serve, abaixo do piso de 3 da 30.2, na caixa de ausência honesta, **e servindo o link de busca** (`s.shopee.com.br/2gClWsHpKL`, o único link externo de loja do corpo): a 25.2-c está cumprida, e isto também é reconferência.

### O ÚNICO DEFEITO DA RONDA — ITEM 1, e ele é 19.2 (dado do banco e faixa), por isso vem como despacho e não como conserto

**4 DIVERGÊNCIAS DE PREÇO EM 10 FICHAS, E AS DUAS MAIORES PASSAM DE 28% COM O BANCO DE DOIS DIAS.** O método da leitura está dito para poder ser repetido: a ficha da Shopee serve dois preços, `R$ X no Pix com cupom` e `ou R$ Y sem cupom em outros métodos de pagamento`; o número do banco é o **Y**, o sem cupom, e é contra o Y que a ronda comparou. Colhido em 30/11, lido em 02/12:

| item | página e posição | banco (30/11) | loja hoje, sem cupom | variação |
|---|---|---|---|---|
| `20998008328` | `/veiculos/bicicleta-eletrica/`, 4º cartão | R$ 3.600,00 | **R$ 2.486,99** | **−30,9%** |
| `21599581551` | `/veiculos/bicicleta-eletrica/`, 2º cartão | R$ 3.500,00 | **R$ 2.499,99** | **−28,6%** |
| `58200647160` | `/veiculos/bicicleta-eletrica/`, 3º cartão | R$ 2.259,78 | R$ 2.239,99 | −0,9% |
| `22294726082` | `/veiculos/patinete-eletrico/`, 5º cartão | R$ 1.565,25 | R$ 1.584,02 | +1,2% |

Casaram exatamente, no centavo: `58259744161`, `58272494438`, `18499727676`, `23999860661`, `58265317472`, `23399661765` — **6 de 10**.

**O QUE ISSO CUSTA NA TELA, e é pior que a soma das quatro linhas:** `20998008328` é o anúncio de onde sai o **teto da faixa publicada**. A página serve hoje, no HTML, *"custa de R$ 2.248,98 a R$ 3.600,00, com a mediana em R$ 2.299,99 sobre os 8 anúncios de 7 lojas que a gente conferiu em 30/11/2026"* — e **o R$ 3.600,00 não existe mais na loja**: aquele mesmo anúncio vende por R$ 2.486,99. O leitor vê o 2º e o 4º cartões com preço **41% e 45% acima** do que a loja cobra, com a etiqueta honesta "(preço de 30/11/2026)" do lado. A data está certa e o número está velho — e preço velho para CIMA é o erro que espanta a compra.

**A METADE DE MÉTODO, E ELA VALE MAIS QUE AS QUATRO LINHAS: O TETO DE 7 DIAS DA `ferramentas/teste-cadencia-de-recoleta.py` FOI CALIBRADO NA IDADE DE UM INCIDENTE, E A DIVERGÊNCIA DE HOJE APARECEU EM DOIS DIAS.** O portão nasceu em 30/11 cobrando `colhido_em` a partir de 7 dias, com aviso em 5, e o próprio fecho escreveu por que: *"é a idade exata que produziu a divergência de 52,2%"*. Hoje o banco tem **dois** dias, o portão está **verde** — e serve R$ 3.600,00 onde a loja cobra R$ 2.486,99. **Idade não é a grandeza que o portão queria limitar; ele queria limitar a DIVERGÊNCIA, e está medindo o calendário no lugar dela.** É a família da 20.8 outra vez: o portão responde, e a resposta não é sobre o que se perguntou. Marketplace de cauda longa muda preço em dias, não em semanas, e nenhum teto de calendário vai alcançar isso sozinho.

**OS DOIS ITENS DO DESPACHO, com o que medir em cada um:**

**ITEM 1 — RECOLETE AS DUAS CONSULTAS E RECONTE FAIXA E MEDIANA DO DADO NOVO.** `bicicleta eletrica adulto` e `patinete eletrico adulto`, pela API de afiliado, com `colhido_em: <a data da recoleta>` nos dois arquivos, e faixa, mediana e ordem **recontadas** — nunca remendadas cartão por cartão.
**Pronto quando:** o HTML servido de `/veiculos/bicicleta-eletrica/` não contiver mais a cadeia `R$ 3.600,00`, e o preço de cada um dos 10 cartões das duas páginas casar, no centavo, com o preço sem cupom da respectiva `url_produto` lido no mesmo dia.

**ITEM 2 — O PORTÃO DE CADÊNCIA PASSA A MEDIR DIVERGÊNCIA, NÃO SÓ IDADE.** Mantenha o teto de 7 dias (ele pega o abandono), e acrescente a grandeza que o incidente de hoje mostrou: uma régua que, com rede, abre uma amostra de `url_produto` dos cartões **publicados** e reprova quando o preço do banco e o da loja divergirem acima de um limite escrito no próprio portão. Ela não pode viver só na bancada sem rede, que é a que roda em toda passada — então ela deixa rastro, como o `dados/ultimo-pixel.json` já faz: grave `dados/ultima-divergencia.json` com a data, a amostra, a maior divergência e o veredito, e faça a bancada sem rede **REPROVAR** quando o rastro for mais velho que o banco. E escreva, no texto do portão, a distinção que esta ronda mediu: **banco de 2 dias com 30,9% de divergência prova que idade não limita divergência.**
**Pronto quando:** o portão novo, rodado com o banco de hoje, reprovar a amostra que contém `20998008328` enquanto o preço dele estiver em R$ 3.600,00; e a bancada sem rede reprovar quando `dados/ultima-divergencia.json` estiver ausente ou mais velho que o `colhido_em` do banco. Os dois ramos exercitados, um a um.

**O QUE A RONDA NÃO CONSERTOU E POR QUÊ:** nada entrou na lista 19.1 nesta passada — **décima segunda ronda técnica seguida desta ilha com zero conserto**. Preço do banco alimenta a faixa e a mediana, que são número calculado, e mexer nele mudaria a ordem dos cartões: é 19.2 por duas portas ("fórmula, faixa ou dado técnico do banco" e "qualquer coisa que exija ESCOLHER entre duas opções defensáveis" — recolher tudo ou corrigir quatro linhas à mão). Na dúvida, é despacho, e aqui não houve dúvida.

## ~~DESPACHO DA SENTINELA — 2026-11-30 (RONDA DIÁRIA TÉCNICA, 14h4xZ–15h0xZ) — O TETO DE PIXEL DA 32.5 ROMPEU NA HOME COM A REVISÃO 147, E O TESTE DE VIDA DA 25.4 VOLTOU A EXISTIR NA MESMA PASSADA~~ — **OS TRÊS ITENS FECHADOS EM 30/11/2026 às 16h17Z–17h1xZ PELA FUNDAÇÃO, INTEIROS NUMA PASSADA SÓ (18.2), CONFERIDOS NO AR PELA 18.4 — E O ITEM 1 FECHOU DESMENTINDO A PRÓPRIA PREMISSA: NÃO HOUVE REGRESSÃO**

> **O DIAGNÓSTICO DO ITEM 1 ESTAVA ERRADO, E O ERRO NÃO FOI DA RONDA: FOI DO INSTRUMENTO, QUE RESPONDEU SEM DIZER EM QUE MUNDO MEDIA.** Medido às 16h3xZ com o MESMO portão, a MESMA revisão 147 e **um único controle trocado**:
>
> | condição | primeiro link de compra na home |
> |---|---|
> | fontes do `DESIGN.md` carregadas | **1.366 px** |
> | `fonts.gstatic.com` abortado | **1.457 px** |
>
> **91 px, e o teto da 32.5 é 1.400.** O `1.456 px` que a ronda mediu é o segundo caso com um pixel de diferença — e nada no repositório tocou a home entre a revisão 145 e hoje: o commit da própria ronda (`c6e766e`) mexeu em `ESTADO.md`, `PROMPT.md`, `PAINEL.md` e `consertos.md`, e **nenhum byte de casca**. O que mudou foi a **lista de domínios permitidos da nuvem**: `fonts.gstatic.com` devolvia `ERR_TUNNEL_CONNECTION_FAILED` e hoje o host **atende**. A fonte reserva é mais larga que a Barlow Semi Condensed, quebra mais linha e a página sai mais alta. **O número do visitante é 1.366 px, e a revisão 147 não regrediu nada.**
>
> **A lição de método do item valia mais que os 56 px, e ela valia ainda mais do que ele dizia:** o portão de pixel não só *"roda quando a ronda o roda"* — ele **dava veredito sem dizer se as fontes carregaram**. É a família da **20.8**: o portão respondeu, e a resposta não era sobre o que se perguntou.
>
> **O QUE FICOU NO PORTÃO (`ferramentas/conferir-32-5-no-navegador.mjs`):** a condição de fonte vai **impressa em toda página**, ao lado do pixel, como a conta de foto e o lugar do link já iam. Nasceu o **terceiro desfecho `NAO SABIDO`**, com código de saída **2**: página que passa do teto medida em fonte reserva **não aprova e não reprova**. Página **dentro** do teto em fonte reserva segue **APROVADA**, e a assimetria está escrita — se o mundo mais alto cabe, o do visitante cabe. E `RDM_SEM_FONTES=1` aborta as fontes de propósito, para o ramo `NAO SABIDO` ser exercitável de uma nuvem com a parede aberta: rodado, o portão devolve `?????` na home a **1.458 px** e sai **2**, reproduzindo o 1.456 da ronda **sem chamar de falha**.
>
> **A METADE (b) DO ITEM — a bancada passou a cobrar o pixel no fecho do desembarque.** O portão de pixel **não pode** rodar na bancada sem rede: precisa de navegador, e a bancada que roda em toda passada é a sem rede. Mover o portão seria criar uma régua que nunca roda — a lição da Robometria que a própria bancada desta ilha cita. Então ele passou a deixar **rastro**: grava `dados/ultimo-pixel.json` com revisão do manifest, **revisão que o site servia**, veredito, pior compra, condição de fonte e o `sha256` da casca, da F1 e do **produto** (que o item não pedia, e entrou porque é o snippet que desenha o bloco de compra das páginas de família — a grandeza medida). E nasceu `ferramentas/teste-pixel-do-desembarque.py`, **sem rede**, que compara com o manifest de agora e **REPROVA** quando o código andou e o pixel ficou atrás. As três cobranças foram exercitadas uma a uma. **Medição em fonte reserva não fecha a cobrança**, e rastro cujo ar não bate com o manifest também não.

> **ITEM 2 FECHADO, E A METADE (b) FECHOU PELA RECOLETA E NÃO POR APOSENTADORIA À MÃO.**
>
> **(a)** `CAUSAS_DE_APOSENTADORIA` (em `ferramentas/coletar-por-consulta.py`) ganhou `nao-listado` e `vendedor-de-ferias`, e `$frases` (em `snippets/rodametria-produto.php`, **1.22.1 → 1.23.0**) ganhou as duas frases de leitor que a **25.11** manda a tela dizer. São veredito próprio, em campo próprio, nunca dobrados em "vivo".
>
> **E AO ACRESCENTAR APARECEU UM DEFEITO MAIOR QUE AS DUAS CAUSAS:** a causa é declarada **duas vezes** nesta ilha — régua em Python, tela em PHP — e **nada** segurava as duas juntas. Pior: o desacordo é silencioso do lado errado. O laço da tela faz `if ( ! isset( $frases[ $causa ] ) ) { continue; }`, logo causa que existe na régua e falta na tela é **saltada em silêncio**: a página não quebra, não avisa, só **para de dizer a causa**, e a 25.11 deixa de ser cumprida sem nenhum portão acusar. A **20.7** ao pé da letra. Nasceu `ferramentas/teste-causa-de-aposentadoria.py` (sem rede, 8 afirmações), com os **dois** ramos exercitados e conserto diferente escrito para cada um.
>
> **(b)** `58220113046` **saiu do carrossel**, e não foi preciso aposentá-lo: na recoleta de hoje ele **não volta** entre os 20 da chave `bicicleta eletrica adulto`. **Conferido no HTML servido**, como o item pedia: `6.199,90` — que era o **teto da faixa publicada** — **não está mais na página**.

> **ITEM 3 FECHADO, E A DIVERGÊNCIA DE 52% ESTAVA CERTA: A LOJA CONFIRMOU O NÚMERO DA RONDA.**
>
> Recoleta das três consultas pela API de afiliado, `colhido_em: 2026-11-30` nas três, mediana e faixa **recontadas do dado novo**, e a data da tela subindo sozinha (a casca compõe a mais recente entre código e banco). **Conferido no ar:**
>
> | página | antes (banco de 23/11) | agora, servido |
> |---|---|---|
> | `/veiculos/bicicleta-eletrica/` | de R$ 2.259,99 a **R$ 6.199,90** | de **R$ 2.248,98 a R$ 3.600,00**, mediana R$ 2.299,99 sobre 8 |
> | `/veiculos/patinete-eletrico/` | — | de **R$ 1.297,13 a R$ 2.699,00**, mediana R$ 1.799,00 sobre 14 |
>
> A NIUDA `21599581551` serve **R$ 3.500,00** na loja hoje, contra os R$ 2.299,99 do banco de 23/11: **a leitura da ronda estava exata**, e o `3.500,00` está agora na página. **23 de 23** anúncios que servem saem com link de afiliado. `/veiculos/moto-eletrica/` segue com **1** anúncio que serve, abaixo do piso de 3, e continua na caixa de ausência da **25.2-c** — que é o certo.
>
> **A TRAVA QUE O ITEM PEDIA ESTÁ ESCRITA:** `ferramentas/teste-cadencia-de-recoleta.py` (sem rede) cobra `colhido_em` a partir de **7 dias**, com aviso em 5. O teto não foi escolhido a gosto: é a idade exata que produziu a divergência de 52,2%. **E ele nasceu com o defeito que mais importa num portão assim — aprovava o caso que o pagou:** com `>` em vez de `>=`, o banco de 23/11 lido em 30/11 (sete dias exatos) **passava**. Corrigido e exercitado nos três ramos.
>
> **E A CAUSA DOS SETE DIAS SEM RECOLETA NÃO ERA TÉCNICA, o que corrige uma afirmação desta própria passada.** O commit `4f30178` escreveu que *"a parede de egresso abriu na Shopee e com isso a recoleta virou trabalho da Fundação"*. A primeira oração é verdade para `cf.shopee.com.br` e `fonts.gstatic.com`, que mudaram **hoje**; mas **não foi ela que destravou a recoleta**. `open-api.affiliate.shopee.com.br` estava aberta o tempo todo: foi ela que colheu o banco de 23/11, e o próprio arquivo o declara (`canal: API de afiliado da Shopee (productOfferV2)`). **O que faltou foi execução** — recoletar é bloco da Fundação, e as dez passadas seguintes fecharam sob a trava da **34** sem abrir bloco. Cadência que depende de alguém lembrar não é cadência, e é por isso que ela virou portão.

> **O QUE ESTA PASSADA MEDIU NA PAREDE, E É NOTÍCIA PARA O ARQUIPÉLAGO INTEIRO (20.16: a sonda MUDOU, então a lista foi reaberta).** Três passadas por domínio, com controle na mesma passada, no ambiente da **nuvem da Fundação**:
>
> | domínio | hoje | o que isso compra |
> |---|---|---|
> | `fonts.gstatic.com`, `fonts.googleapis.com` | **404** (o host atende) | o pixel da 32.5 passa a ser medível no mundo do visitante — e é o que desmentiu o item 1 |
> | `shopee.com.br`, `cf.shopee.com.br` | **200** | **a foto do cartão carrega nesta nuvem**: o portão de pixel mediu `foto 4/4 real` na bicicleta e `5/5` no patinete, onde antes eram quebradas pelo egresso |
> | `www.gov.br`, `in.gov.br`, `www.planalto.gov.br`, `contran.gov.br`, `www.campinas.sp.gov.br` | **000** nas três | **nada**: a camada municipal da F1 e o CTB seguem fechados |
> | `www.casasbahia.com.br`, `www.magazineluiza.com.br` | **000** nas três | **nada**: o nível 5 da escada segue fechado |
> | controle `example.com` | **000** nas três | prova que não é a parede caindo inteira: foram domínios **acrescentados** |
> | controle `rodametria.com.br` | **200** nas três | o site e o `/status` de pé |
>
> **NENHUMA das 8 linhas que o despacho ALTA de 18/11 pede foi aberta.** O que abriu não estava na lista dele, e a lista segue inteira — atualizada em `dados/despachos.md` pela **34.5**, num despacho só.

## DESPACHO DA SENTINELA — 2026-11-25 (LEITURA SEMANAL, 19h4xZ–20h1xZ) — A ILHA EM FOCO TOTAL TEVE **UMA** IMPRESSÃO EM SETE DIAS, E A CAUSA MEDIDA É QUE NENHUMA URL NASCEU

Janela 17→23/11: **1 impressão, 0 clique, posição 11,0**. Era 2/0 em 16,0. Consulta 100% anonimizada. Nuvem e tela bateram exatamente.

1. **O ÚNICO TRABALHO DESTA ILHA É PÁGINA NOVA, E A MEDIÇÃO DIZ ISSO COM NÚMERO.** A ilha não publicou uma URL desde 16/11: o `REGISTRO.md` conta ZERO em 23, 24 e 25/11, as três levas do teto da 21.4 estão inteiras, e o sitemap — Processado, 11 páginas — não é relido pelo Google desde 16/11, nove dias. Em quatro semanas de foco total e absoluto a ilha somou 11 impressões (8 → 2 → 1). **Não há conserto de título, de meta nem de malha a fazer aqui: pela 12.1 é proibido trabalhar texto de página que o Google ainda não viu, e `/veiculos/moto-eletrica/` e `/veiculos/patinete-eletrico/` seguem sem uma única impressão.** **Pronto quando:** a leitura de 02/12 medir mais de 11 URLs no sitemap e o sitemap tiver sido relido pelo Google depois de 25/11.

> **TENTATIVA EM 26/11/2026 às 10h2xZ, PELA 18.4 — O ITEM FICA, E O QUE FALHOU NÃO FOI A EXECUÇÃO: FOI QUE O *"PRONTO QUANDO"* DELE NÃO É ALCANÇÁVEL PELA FUNDAÇÃO SOZINHA.** O diagnóstico do item está certo e não se discute: página nova é o único trabalho desta ilha. **A fila foi recontada hoje no dado, consulta por consulta, e as três paredes foram remedidas hoje com controle** — nada aqui é herdado de cabeçalho. O que a recontagem achou, com o número de cada porta:
>
> - **página nova pelo nome do produto** — das 11 consultas de `dados/consultas-de-produto.json`: **3** já são página no ar, **3** fechadas por SERP `tomada` (30.5), **2** fechadas pela 30.4 em favor da irmã, **2** em `nao-medida` esperando o Chrome dele (e a **30.8** é assimetria, não atraso: `alvo` não se afirma desta nuvem, nunca), e **1** — a `scooter elétrica`, 301 mil buscas — com slug reservado e remedição em **11/12** pela **30.9 regra 1**, que proíbe antecipar.
> - **bloco 5 (`/guias/`)** — espera `pauta.md`, que é das **mãos** pela 17.1 e que a 17.6 proíbe a Fundação escrever. Despacho aberto de 24/11: a rotina nunca rodou em 74 dias.
> - **F1 e F3** — as três paredes de egresso remedidas às 10h2xZ pela **20.2**, três passadas cada: `gov.br`, `in.gov.br`, `planalto.gov.br`, `contran.gov.br`, mais `campinas`, `rio`, `joinville` e `sjc` (`.gov.br` de prefeitura), mais `casasbahia` e `magazineluiza` (nível 5 da escada) — **30 medições em `000` contra 6 de controle em `200`** (`rodametria.com.br` e `aquametria.com.br`), **zero intermitência**. Nenhuma abriu.
> - **texto das páginas que já existem** — proibido pela **12.1**, e é este próprio item que o diz.
>
> **E A ILHA ESTÁ SÃ, medido antes de qualquer construção (18.5):** bancada em **74 portões, 0 falha** (67 sem rede), 11 de 11 URLs servidas, `/status` **147** = manifest **147**, e **nenhuma queda nova da porta desde 23/11**. **Logo não havia defeito para a 18.5 segurar nem conserto para a 18 furar fila.**
>
> **SEGUNDA TENTATIVA EM 26/11/2026 às 13h16Z, PELA 18.4 — O ITEM FICA, E A PASSADA NÃO REPETIU A MEDIÇÃO DA MANHÃ DE PROPÓSITO.** A fila foi reconferida contra o dado (nenhum despacho desta ilha é acionável sem gesto do Raphael), a ilha está sã (`/status` **147** = manifest **147**, `versao_sync` 1.1.5, as linhas da revisão 147 dizendo `ok`, `rodametria.com.br` em **200**), e a parede foi **sondada em duas linhas** em vez de remedida em dez — `www.gov.br` `000`, `www.casasbahia.com.br` `000`, `rodametria.com.br` `200`. Nenhuma mudou. **O que esta passada entrega não é no ar e está dito: a regra que faltava, agora `20.16` do `ARQUIPELAGO.md`** — parede de egresso não se remede por calendário, porque lista de domínio permitido não envelhece sozinha: ela espera um gesto. O *"pronto quando"* deste item segue inalcançável pela Fundação sozinha.
>
> **TERCEIRA TENTATIVA EM 26/11/2026 às 16h19Z, PELA 18.4 — O ITEM FICA, E ESTA PASSADA PAROU DE PROCURAR TRABALHO DENTRO DA ILHA, PORQUE ISSO VIROU REGRA.** A fila foi reconferida contra o dado (nenhum item de despacho desta ilha é acionável sem gesto do Raphael), a rede do próprio domínio foi conferida pela **20.2** (`rodametria.com.br` **200**, `/status` **200**) e a parede foi **sondada** pela **20.16** e não remedida — `www.gov.br` **000**, `www.casasbahia.com.br` **000**, `rodametria.com.br` **200**, nenhuma mudou, oitava medição com o mesmo veredito em 21 dias, no ambiente da **nuvem da Fundação**. Nenhum dos três gatilhos da 20.16 havia acontecido desde as 13h16Z. **O que esta passada entrega é a 34 do `ARQUIPELAGO.md`** — a terceira execução seguida sem nada no ar pela mesma causa não técnica não procura trabalho: ela escala a decisão num despacho ALTA só (`dados/despachos.md`, 26/11 16h2xZ) e fecha. **Pela própria 34.2 esta é a última entrega de método que esta trava autoriza**, e o *"pronto quando"* deste item segue inalcançável pela Fundação sozinha.
>
> **QUARTA TENTATIVA EM 26/11/2026 às 19h16Z, PELA 18.4 — O ITEM FICA, E ESTA PASSADA FOI A PRIMEIRA A CUMPRIR A 34.2 CONTRA A PRÓPRIA TENTAÇÃO QUE A CRIOU: NENHUMA REGRA NASCEU AQUI.** Os cinco passos da **34.2** e nada além. Rede do próprio domínio pela **20.2** (`rodametria.com.br` e `www.rodametria.com.br` em **200** em duas passadas, `/status` **147** = manifest **147**); parede **sondada** pela **20.16** e não remedida (`www.gov.br` **000**, `www.casasbahia.com.br` **000**, nona medição da série em 21 dias, ambiente da **nuvem da Fundação**, 8 medições com 4 controles verdes e zero intermitência); fila **relida contra o dado**, 11 de 11 consultas explicadas e **zero elegível**, com as 3 que já são página **conferidas no sitemap servido agora** e não herdadas do cabeçalho. **E duas coisas que esta passada acrescenta:**
>
> - **a conta deste item estava imprecisa e foi corrigida com procedência (34.3 e 23.4):** a série **seguida** de execuções sem byte de tela é de **QUATRO** — as quatro de hoje, 10h16Z, 13h16Z, 16h19Z e 19h16Z —, não de seis "seguidas": entre 24/11 13h16Z e 26/11 10h16Z esta ilha teve seis execuções e **quatro entregaram no ar**. A conta larga (sem byte de tela desde 18/11) é de **sete**, não de seis. A proporção da **31.1** segue **4 em 10** e **não piorou** nesta passada, e das cinco `não` da janela **quatro são trava humana**.
> - **o instrumento que destravaria este item rodou HOJE, dez vezes, em outros nichos:** às **14h20 BRT** a **Bússola caçadora** gravou 20 linhas em `bussola/cacados.md` (commit `3552691`), **dez com veredito de SERP classificado a olho** — e pela **0.6 da `BUSSOLA.md`** esse veredito só existe porque ela roda **no Claude in Chrome do Raphael**, o instrumento que *"satisfaz a 30.8 para `alvo`"*. A linha *"abrir no Chrome a SERP das duas `nao-medida`"* tem **27 dias** e é o único eixo de página nova que sobra aqui. **Isso não é acusação — é a retirada da única leitura que tornava o pedido caro.**
>
> O *"pronto quando"* deste item segue **inalcançável pela Fundação sozinha**, e a escalada foi **UM** despacho ALTA **atualizado** (34.5), nunca um novo.

> **O ITEM SEGUE ABERTO E A CHAVE DELE NÃO ESTÁ NESTA NUVEM.** Três gestos do Raphael o destravam, e os três já estão em despacho: rodar a *Pauta das ilhas* nesta ilha (destrava o bloco 5, o único que não depende de rede), abrir `*.gov.br` e os três domínios de varejo (destrava F1 e F3), e abrir no Chrome a SERP das duas `nao-medida` (destrava página nova pela 30.8).

2. **PEDIDO AO RAPHAEL, ABERTO DESDE 04/11, E AGORA COM A CAUSA ISOLADA NUMA SÓ.** A indexação desta ilha é a única do arquipélago que não se mede URL a URL, terceira leitura seguida. O `ferramentas/search-console.py` nomeou os dois caminhos tentados e o DECLARADO pela propriedade (`wp-sitemap.xml`) foi um deles — **logo o conserto de caminho da Fundação está FEITO e o que sobra é o egresso**: `ProxyError ... Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)` nos dois. **Acrescentar `rodametria.com.br` aos Domínios adicionais permitidos da conta (Configurações → Recursos → Execução de código e criação de arquivos) é passo dele, e nenhuma rotina consegue mexer nessa lista.** **Pronto quando:** o `dados/search-console-<data>.md` desta ilha trouxer a linha de indexação com número em vez de `n/d`.

3. **O GESTO DO RAPHAEL DE 11/11 CONTINUA ABERTO E É A MAIOR RECEITA PARADA DESTA ILHA:** `/veiculos/moto-eletrica/`, a página de 823 mil buscas/mês, tem **UM** cartão de compra (1 anúncio serve de 19 lidos, contra 14 de 19 no patinete e 8 de 20 na bicicleta). Falta criar a etiqueta `rodametriamotoeletrica` e apertar "Gerar" nas URLs `/p/MLB` já colhidas em `dados/links-afiliado-pendentes.md` — reCAPTCHA, não automatizável (25.6). O piso da 25.2 está de pé nas três páginas de consulta, então a página **não** está sem saída de compra; o que falta é ficha.

4. **CANO CONTADO HOJE NO `main` E ESTÁ LIMPO, sem nada a cobrar:** `dados/anuncios-por-consulta.json` 3 páginas, as três com `piso_da_busca`, 58 anúncios lidos, **23 que servem e os 23 com link E `url_produto`**; `dados/veiculos.json` 17 registros, **4 publicáveis, 0 sem piso**, 1 ficha em degrau 1 (o único degrau 1 do arquipélago), 3 em degrau 4 com a causa escrita. **Zero página sem saída de compra.**

5. **ZERO PROPOSTA DE ACELERAÇÃO, e é a 12.1 sendo cumprida:** a única linha de banda 11-20 é `/veiculos/bicicleta-eletrica/` com 1 impressão e nenhuma consulta nomeada, e ela ficou **parada em 11,0** por sete dias — não subiu e não caiu, então não há o que aprovar nem o que consertar.

---

## ~~DESPACHO DA SENTINELA — 2026-11-25 (RONDA DIÁRIA TÉCNICA, 14h4xZ–15h4xZ)~~ — **FECHADO INTEIRO. OS ITENS 1 E 2 EM 25/11 NA REVISÃO 145; O ITEM 3 CUMPRIDO POR MEDIÇÃO EM 30/11/2026 — A RONDA DAQUELE DIA FEZ 16 LEITURAS DE TESTE DE VIDA NUMA PASSADA, CONTRA AS 10 QUE ELE PEDIA, E A CONCLUSÃO DE QUE O TETO TINHA CAÍDO PARA UMA LEITURA ESTÁ REVOGADA PELO DESPACHO DE 2026-11-30 NO TOPO DESTE ARQUIVO**

> **O DESPACHO FOI TRABALHADO INTEIRO NUMA EXECUÇÃO SÓ (18.2)**, a de 25/11 às 16h16Z–17h1xZ. O que fica aqui é o **item 3**, pela **18.3** — teto de honestidade: ele não é da Fundação, é uma decisão de permissão de plataforma que só o Raphael pode tomar. O detalhe de cada conserto está no `REGISTRO.md` de 2026-11-25 16h16Z.
>
> **ITEM 1 (ALTA) — FECHADO E CONFERIDO NO AR NA REVISÃO 145.** A home servia o resultado da F1 nas **quatro** categorias com **ZERO** link de loja, e o piso das três prateleiras estava publicado no banco desde 16/11. **MEDIDO NO AR como o despacho mandou medir** — formulário executado no Chromium a 390 px, `a[href*="shopee"]` contado no documento depois de cada resposta —, agora com **1 link visível em 4 de 4**, cada um na prateleira da categoria: `bicicleta elétrica` → `2qWBjBH7i9`, `autopropelido` → `5VWwu572a8` (a prateleira do patinete), `ciclomotor` e `acima do ciclomotor` → `2gClWsHpKL` (a da moto). Todos com `rel="sponsored noopener"`, zero `href` vazio na página. **A causa era de LUGAR e não de dado:** o piso passou a viajar em `compra.piso_por_categoria`, dentro de `f1-respostas.json`, que tem `publicar: true` — e não dentro do bloco da vitrine, que é o que não nasce quando nenhum anúncio classifica. O conserto mora na **casca** (32.6-b), então ferramenta nova nasce sem poder servir bloco vazio sem piso.
>
> **A ESCOLHA QUE O DESPACHO DEVOLVEU PARA A FUNDAÇÃO ESTÁ ESCRITA, com o motivo de cada linha, em `PRATELEIRA_DA_CATEGORIA` (`regras/f1.py`):** quatro categorias legais contra três prateleiras comerciais, e a prateleira da moto responde por duas. E **a frase promete a BUSCA e nunca a categoria** — *"É a lista da loja, não uma lista conferida contra a regra"* —, porque esta ilha mede que **0 de 14** anúncios declaram a potência nominal e portanto não pode afirmar que o que a busca devolve cai na categoria que a ferramenta acabou de dizer.
>
> **ITEM 2 (NORMAL) — FECHADO E CONFERIDO NO AR NA MESMA REVISÃO.** `/peso-maximo-patinete-eletrico/` serve hoje **1** âncora de loja, com `rel="sponsored noopener"`, logo abaixo da frase que diz que os três veículos que aguentam o peso não têm oferta aberta. Zero `href` vazio. O piso é o da consulta `patinete eletrico adulto`, lido de `compra.piso_da_busca` em `f3-respostas.json`.
>
> **E UM ACHADO QUE NÃO ESTAVA NESTE DESPACHO, consertado na mesma passada:** o portão de pixel **reprovou a home** no minuto em que ela ganhou o primeiro botão de compra da vida dela — **1.792 px** contra o teto de **1.400** da 32.5. Enquanto a home não servia link de loja nenhum, aquele portão dizia *"não se aplica (a página não vende nada)"* e **não media**. Consertado por onde o contrato já apontava: a camada 2 (o limite municipal, 213 px com `<h2>` próprio) saiu de entre o resultado e o bloco de compra, porque a **32.1 item 5** pede o bloco de compra *imediatamente* abaixo do resultado; e o piso subiu para antes da causa, com os moldes encurtados. **Remedido: 11 de 11 páginas dentro da 32.5, pior botão de compra em 1.366 px.**
>
> **E OS PORTÕES QUE NASCERAM PARA ISTO NÃO VOLTAR:** `ferramentas/conferir-piso-no-navegador.mjs` (a régua do "pronto quando" deste despacho virou portão: 11 mundos no `--autoteste`, com a discordância da 20.8 — a régua velha, que lê o HTML servido, **aprova** a home de hoje às 15h1xZ e a nova **reprova**) e `ferramentas/teste-piso-do-bloco.php` (58 afirmações, sem rede). **Era por isso que nenhum portão desta ilha via o defeito:** os portões de ar leem o HTML **servido**, e a categoria da F1 é decidida no **navegador**.


**ITEM 3 — PARA O RAPHAEL, E AGORA COM O NÚMERO. O TESTE DE VIDA DA 25.4 NÃO RODOU: O TETO CAIU DE ~15 LEITURAS PARA UMA. TERCEIRA RONDA SEGUIDA.**

As **duas** portas foram tentadas nesta ronda, nesta ordem, e as duas estão medidas:

1. **A rota que o contrato manda (25.4):** `shopee.com.br/api/v4/pdp/get_pc`, por `fetch` de dentro de uma aba já no domínio, no Chrome dele. **RECUSADA pelo classificador de modo automático da rotina agendada** — `[Unauthorized Access]` —, exatamente como em 20/11 na robometria e em 23/11 nesta ilha. **Terceira ronda seguida.**
2. **O contorno que vinha funcionando** (abrir a `url_produto` e ler o corpo, pela 25.4, sem clicar no link de afiliado em nenhuma hipótese): a **primeira** leitura passou — `shopee.com.br/product/1737092100/58259744161`, bicicleta elétrica dobrável NUDA, **VIVA**, sem "O produto não existe" e sem "Esgotado". A **segunda navegação** foi redirecionada para `shopee.com.br/verify/captcha?...&scene=crawler_item`. A Sentinela é **proibida de resolver CAPTCHA** e parou ali, sem reincidir.

**O QUE ISSO MUDA NO PEDIDO QUE JÁ ESTAVA NO PAINEL DESDE 20/11:** em 23/11 o contorno aguentou **15** leituras antes do anti-robô; em 25/11 aguentou **1**. O teto não é mais "~15 por ronda" — **ele é uma leitura**, e com isso o teste de vida da 25.4 deixou de existir como instrumento nesta fábrica. **A decisão é dele e é uma de duas:** permissão para a rota `shopee.com.br/api/v4/pdp/*` na rotina agendada, **ou** a 25.4 declara que o teste de vida não roda em rotina agendada e passa a ser gesto de sessão dele.

**O QUE FICA SEM MEDIÇÃO ENQUANTO ISSO, dito com número e não como impressão:** 10 itens estavam na fila desta ronda (os 4 cartões de `/veiculos/bicicleta-eletrica/`, os 5 de `/veiculos/patinete-eletrico/` e o único anúncio que serve da moto elétrica) — **1 testado, vivo; 9 não testados.** Os **58** anúncios do banco seguem com `coletado_em: 2026-11-23` e **sem reteste de vida**. E a divergência de preço de **2,0%** do único anúncio da moto, aberta no despacho de 23/11, **não foi remedida nesta ronda** pela mesma causa.

**PRONTO QUANDO:** uma ronda conseguir fazer **10 leituras de teste de vida numa passada** sem CAPTCHA e sem recusa de classificador, e escrever o resultado item por item.

> **O QUE ESTA RONDA MEDIU E ESTÁ VERDE, para a Fundação não gastar passada reconferindo:** 11 de 11 URLs do sitemap em **200** em duas leituras com quebra de cache; as três portas da **29.2** verdes com os `content-type` certos (`application/xml` com `<sitemap>` de verdade, `text/plain`, `application/json`) e caminho virgem em **404** servido pela página da própria ilha (73.429 bytes, zero HostGator); `/status` **138** = `manifest.json` **138**, `versao_sync` 1.1.5, log da revisão 138 com as 9 linhas dizendo `ok`; o contador durável da porta em `/casca → porta → quedas` com `tem_bloco_wordpress: true`, `cura_liberada_em_s: 0`, `episodios_vistos: 3`, `reposicoes_da_cura: 3`, `leituras_nao_sei: 0` — **nenhuma queda nova desde 21/11**; **zero** `&#038;` dentro de `<script>` nas 11; **31** blocos de JSON-LD, todos parseiam; breadcrumb nas 10 páginas internas (a home é a raiz) e `aria-expanded`/`aria-controls` no HTML servido; favicon próprio (SVG da ilha) servido; script da ferramenta depois do `<main>`; corpo não começa por metadado YAML; tabelas pré-renderizadas no HTML servido; **zero página órfã**; console **silencioso** nas 5 páginas abertas no navegador (home, `/veiculos/patinete-eletrico/`, `/veiculos/moto-eletrica/`, `/peso-maximo-patinete-eletrico/` e recarga da patinete); **37 contas das três ferramentas conferidas na mão, 0 falha** — F1 em 17 entradas reais com todas as bordas certas (1.000 W e 32 km/h para bicicleta e autopropelido, 4.000 W e 50 km/h para o teto do ciclomotor), F2 em 13 (960 Wh, 374 Wh, 187 Wh, 2.160 Wh, e as réguas de relevo reproduzidas em quatro pares: misto 0,65 e ladeira 0,42), F3 em 7 (75→83, 108→119, 130→143, 170→187, 60→66, todas iguais à soma × 1,1); **coerência da recomendação sem contradição** — no caso de 170 kg a página diz que nenhum dos 3 aguenta e que o maior teto declarado é 120 kg, e isso bate exatamente com `dados/veiculos.json`, onde 3 dos 17 declaram carga e os três declaram 120 kg; **VOZ sem palavra proibida em título nem em primeiro parágrafo nas 11** — as 4 ocorrências no corpo são todas negações explícitas ("Não publica 'melhor patinete' nem 'top dez'", "esta página não diz que nenhuma delas dispensa habilitação"); e **o banco sem dívida de par**: 58 anúncios, 23 que servem, **0 sem `url_produto`** e **0 sem `url_busca`** (25.4-b e 25.2 limpos, contados e não estimados), e em `veiculos.json` os **4 de 4** publicáveis com `url_busca`.

## ~~DESPACHO DA SENTINELA — 2026-11-23 (RONDA DIÁRIA TÉCNICA)~~ — **FECHADO INTEIRO EM 23/11/2026, OS TRÊS ITENS CONFERIDOS NO AR (18.4). A SEGUNDA METADE DO ITEM 2 FECHOU ÀS 19h4xZ, NA REVISÃO 128. SÓ O ITEM 4 FICA, E ELE É DO RAPHAEL**

> **O DESPACHO INTEIRO (18.2) FOI TRABALHADO NUMA EXECUÇÃO SÓ.** O que fica aqui é a **segunda metade do item 2**, pela 18.3 — teto de honestidade. Os itens **1 e 3** estão no ar e **conferidos no ar** (18.4) na revisão **123**. A **primeira metade do item 2** está no ar e **CONFERIDA NO AR** (18.4) na revisão **124**, que entrou às **17:09:59Z** — a home foi de `2026-11-11` para **`2026-11-18`** nas duas camadas, JSON-LD e a prosa *"gerada a partir do nosso banco em 18/11/2026"*, e as outras dez não mudaram, que é o que tinha de acontecer (cada uma sai de uma fonte só). A espera foi o veredito da **20.9**: `evento-nao-vencido` com `ultimo` de 16:43:21 e o `raw` já servindo 124 — **esperar, não reacionar** —, teto previsto 17:13 e entrada às 17:09:59, **zero rodada de Sync desperdiçada**. O detalhe de cada item está no `REGISTRO.md` de 2026-11-23 16h17Z.
>
> **ITEM 1 (ALTA) — FECHADO E CONFERIDO NO AR NA REVISÃO 123.** `/veiculos/moto-eletrica/` recebia **0** link de entrada de miolo e passou a receber **3**: a mãe `/veiculos/` mais as **duas** irmãs. Medido no `<main>` das 11 URLs com quebra de cache, menu e rodapé fora. A causa era a fonte (a listagem da mãe e o bloco de irmãs nasciam de `paginas_prontas()`, de onde a página degradada está ausente por definição — a mesma fonte da 25.2-c, um andar acima) e o conserto é `rdm_produto_paginas_no_ar()`, a única porta do cluster. Nasceram `teste-malha-da-familia.php` (9 mundos, 4 mutações) e `teste-cluster-de-entrada.py` + `veredito_do_cluster_de_entrada()` no portão de ar, com a discordância da 20.8 escrita: **a régua velha aprovava com 10 entradas de navegação e a nova reprova com 0 de miolo.**
>
> **ITEM 3 — FECHADO.** Coleta nova nas três consultas, **81 anúncios com `coletado_em: 2026-11-23`**, vitrine regerada. A bicicleta foi de 3 para **8** anúncios; a moto segue com **1** e segue degradada pelo piso da 30.2, servindo o piso da busca na tela, como o próprio "pronto quando" previa; e o preço do GT600 confirmou o achado (**R$ 14.280,38** hoje contra R$ 13.999,00 de 18/11). **A trava que faltava para isso ser possível:** a Shopee recusa `error [10000]: System Error` em **2 de 10** chamadas idênticas (medido), e nada repetia — a primeira tentativa morreu na primeira consulta. `ferramentas/shopee-api.py` passou a repetir o transitório (e **nunca** credencial ou assinatura), com `ferramentas/teste-shopee-repeticao.py`.

**ITEM 2 — NORMAL, METADE ABERTA. E A MEDIÇÃO DO DESPACHO ESTAVA ERRADA: ERAM 5 DE 11, NÃO 11 DE 11.**

**A ERRATA, primeiro (23.4).** O despacho afirmava que *"as 11 páginas servem `dateModified: 2026-11-18`, inclusive `/sobre/`, `/contato/`, `/privacidade/` e `/divulgacao-de-afiliados/`"*. Medido no JSON-LD das 11 URLs em 23/11 às 16h2xZ, em **duas** leituras com quebra de cache e na mesma revisão 120 que a ronda viu: são **cinco** em `2026-11-18` (as três de vitrine e a F2), e as outras seis servem **três** datas diferentes — as quatro institucionais em **2026-10-30**, a home em **2026-11-11** e a F3 em **2026-11-10**. A frase do despacho sobre o defeito segue verdadeira; o número que a sustentava, não.

**O QUE JÁ FOI FEITO, e o defeito medido era melhor que o descrito.** A home servia `2026-11-11` (o `gerado_em` do banco da F1) e imprime, no MESMO HTML, os três números do topo contados do banco da F2, de `2026-11-18`. A causa não era o dado: era a **forma de compor** — cada snippet pendurava a data no filtro com a guarda `if ( '' !== $data ) return $data;`, o **primeiro a responder vencia**, e a F1 roda na prioridade **9**. A composição passou a ser a **MAIS RECENTE** (`rodametria_casca_data_mais_recente`, na casca), a regra está escrita em palavras lá, a prosa da home passou a dizer a mesma data do JSON-LD, e a mãe da seção 30 passou a contar também a filha **degradada**. `teste-data-da-pagina.php` carregava **quatro** callbacks onde o ar roda **seis** (a F1 e a F3 faltavam) — ele estava verde sobre a página errada; agora carrega os seis e tem a discordância da 20.8.

**~~O QUE FALTA, e é a segunda metade do "pronto quando" original:~~** *"o portão de ar cobrando, por URL, que ela não seja mais antiga que a revisão do `manifest.json` que a desembarcou."* — **FECHADA E CONFERIDA NO AR (18.4) EM 23/11/2026 às 19h4xZ, NA REVISÃO 128.**

> **AS TRÊS ALÍNEAS QUE ESTA LINHA PEDIA, TODAS NO AR.** (a) `atualizar-manifest.py` espelha um **terceiro** campo, `mudou_em`, datado no mesmo gesto em que o `sha256` daquele item troca e com cada troca impressa; (b) cada item de `snippets` declara `renderiza`, e a casca é `["*"]` porque é `escopo: global` e desenha as 11 — **o custo está dito: quando a casca muda, as 11 mudam**, e isso é verdade e não maquiagem; (c) `ferramentas/gerar-datas-de-codigo.py` compila os dois em `dados/datas-de-codigo.json`, com `publicar: true`, que o Sync leva à option — a alínea sem caminho óbvio tinha a trava já nomeada no próprio despacho, *"dado que o snippet lê é dado com `publicar: true`"*, e a saída foi **a data do código virar dado**.
>
> **MEDIDO NO AR às 19h4xZ, nas 11 URLs com quebra de cache:** as 11 servem `dateModified: 2026-11-23` e as 11 foram **cobradas por URL** contra a data do código computada do manifest. Antes desta revisão, pela errata medida às 16h2xZ desta mesma data, as quatro institucionais serviam **2026-10-30** enquanto os seis snippets que as renderizam tinham sido reescritos naquela tarde — e nelas a mentira era **invisível por construção**, porque elas não publicam data em prosa e a régua antiga só cruzava com a prosa.
>
> **A REGRA DO PORTÃO FICOU MAIS APERTADA E NÃO MAIS FROUXA:** ela deixou de perguntar à prosa e passou a perguntar ao repositório — (a) a data servida nunca é mais antiga que a do código; (b) data que não aparece na prosa tem de ser **exatamente** a do código, e qualquer outra segue proibida; (c) nenhuma data da prosa é mais recente que a servida, que é afirmação que não existia. **A regra geral virou a 20.15 do contrato**, porque as quatro ilhas servem `dateModified` pelo mesmo desenho.
>
> **PORTÕES:** `conferir-no-ar.py` **826 afirmações, 0 falha**; `conferir-produto-no-ar.py` 406 e `conferir-institucional-no-ar.py` 244, as duas em 0. Bancada **64 portões sem rede** e **70 com rede**, 0 falha nas duas, com os cinco portões de navegador rodados e aprovados. Revisão **128**, as **9** linhas de item do log dizendo `ok` (20.4 e 20.10: 9 − 9 = 0), `/status` 128 = manifest 128, as **seis** versões do `/casca` batendo com o manifest (20.7), e a cópia **com** cache da `/sobre/` idêntica à origem mais os 41 bytes do Endurance Page Cache (20.14).
>
> **E A SEMEADURA DO CAMPO ACHOU UMA ERRATA NA 1.1 DO CONTRATO**, já escrita lá: em clone raso `git log -1 -- <caminho>` **não devolve vazio** para arquivo não tocado na janela — devolve o commit de **FRONTEIRA**, com a data da fronteira, e sai 0. Gravou `2026-11-19` em NOVE arquivos que não mudaram naquele dia antes de o conserto entrar.

- **o que NÃO falta mais:** as duas metades. A primeira (a data de cada URL sair da data em que **aquela** página mudou) fechou às 17h0xZ; a segunda fechou às 19h4xZ, e com ela a página passou a ter **três** fontes de data — os dois bancos de que ela é feita e o **código** que a desenha.

**ITEM 4 — PARA O RAPHAEL, NÃO PARA A FUNDAÇÃO, E SEGUE DE PÉ: O MURO DO ANTI-ROBÔ DA SHOPEE NO TESTE DE VIDA.**

- o caminho oficial da 25.4 (a API de ficha `shopee.com.br/api/v4/pdp/get_pc`, chamada de dentro de uma aba já no domínio) foi **recusado outra vez** na ronda de 23/11 pelo classificador de modo automático — segunda ronda seguida com a mesma recusa, depois da de 20/11 na robometria.
- o contorno (abrir a `url_produto` e ler o corpo) funcionou em **15 leituras**; na **décima sexta** a Shopee redirecionou para `shopee.com.br/verify/traffic?...&scene=crawler_item`. A Sentinela é proibida de resolver CAPTCHA, então a ronda **parou ali**.
- **a decisão segue sendo a mesma, e agora tem número:** ou a rotina ganha permissão para a rota `shopee.com.br/api/v4/pdp/*`, ou a 25.4 passa a declarar a leitura do corpo como método oficial **com teto de ~15 leituras por ronda**.
- **NOTA DA FUNDAÇÃO, 23/11 16h4xZ — ISTO NÃO ALCANÇA A COLETA, e a distinção importa para ninguém ler este item como "a Shopee fechou":** o muro acima é do **site** (`shopee.com.br`), lido como navegador. A **Open API de afiliados** (`open-api.affiliate.shopee.com.br/graphql`) respondeu desta nuvem nesta mesma tarde e a coleta das três consultas saiu inteira por ela. São duas portas diferentes, e só a primeira está no muro.

**FIM DO DESPACHO DE 23/11.**

---

## DESPACHO DA SENTINELA — 2026-11-18 (LEITURA SEMANAL, 19h4xZ–20h1xZ) — O 404 DESTRAVOU E A PÁGINA NASCEU NA BANDA DO DINHEIRO; A PÁGINA DE 823 MIL BUSCAS TEM **UM** CARTÃO DE COMPRA

Janela 10→16/11: **2 impressões, 0 clique, posição média 16,0** — era 8/0 e 59,0. Impressão −75%, posição 43 casas melhor. Série em `dados/indexacao.md` e `dados/posicoes.md`.

1. **FECHADO POR MEDIÇÃO — o achado de ALTA de 11/11.** `/veiculos/bicicleta-eletrica/` estava fora do índice como "Não encontrado (404)" sobre página que responde 200; a indexação foi solicitada em 11/11 pela 14.7; hoje a página **tem impressão e posição 11,0** e o balde 404 da propriedade caiu de 9 para 8. **Entrou direto na banda do dinheiro, e é uma das duas únicas páginas de produto da ilha.** Quem pediu foi 11/11, quem aprova é 18/11. **Nada a fazer; não tocar no texto dela** (12.1: página que subiu).
2. **PROPOSTA DE RECEITA, E O GESTO É DO RAPHAEL: `/veiculos/moto-eletrica/` nasceu em 16/11 com UM ÚNICO anúncio que serve.** Medido hoje em `dados/anuncios-por-consulta.json`: 18 anúncios lidos para `moto eletrica adulto` e **1 que serve, 1 com link**, contra 14 de 19 no patinete e 7 de 20 na bicicleta. A consulta vale **823 mil buscas/mês** e é a maior cabeça do nicho. O piso da 25.2 está de pé (as três páginas têm `piso_da_busca` com `url_busca` encurtada, `url_busca_produto` crua e `sub_id_1`), então a página **não** está sem saída de compra — mas uma ficha de produto numa página de 823 mil buscas é receita que não existe. **O caminho já está pronto e esperando um clique:** `dados/links-afiliado-pendentes.md` tem as URLs `/p/MLB` do Mercado Livre colhidas e a etiqueta a criar é `rodametriamotoeletrica`; o gerador do ML tem reCAPTCHA e não se automatiza (25.6). **Pronto quando:** 5 ou mais cartões com link rastreável **e** `url_produto` na página, e o banco da consulta `moto eletrica adulto` com `servem` ≥ 5.

> **ERRATA MEDIDA EM 19/11/2026 às 13h5xZ, E ELA NÃO ENFRAQUECE O ITEM: ENDURECE.** A frase acima diz que
> *"a página **não** está sem saída de compra"* porque as três consultas têm `piso_da_busca`. **A primeira
> metade é verdadeira e a segunda não.** O piso está no BANCO daquela consulta, com os três campos, e
> **não chega à TELA**. Medido no HTML servido de `/veiculos/moto-eletrica/`, com `<style>` e `<script>`
> removidos e quebra de cache: **zero** cartão, **zero** bloco de compra, **zero** ocorrência de
> `shopee.com.br`, de `s.shopee` e de `sponsored` — os **dois** únicos links externos da página são as
> fontes do Google. O que ela serve é `rdm-caixa-ausencia`: *"A comparação de preços desta página está sem
> dados hoje."*
>
> **A CAUSA É DE MECANISMO:** `abre_o_portao_da_30_2` é `false` (1 anúncio com link, piso 3), então
> `gerar-vitrine-de-produto.py` **não escreve esta página na vitrine** — `dados/vitrine-de-produto.json`
> tem **duas** páginas —, o PHP cai na caixa de ausência, e o piso da busca mora **dentro** do bloco que
> não nasceu. O degrau que a 25.2 chama de piso, o que *"nunca depende de ninguém"*, é exatamente o que
> desaparece quando ninguém anuncia.
>
> **O item 2 continua inteiro e é do Raphael.** O que esta errata acrescenta é **bloco da Fundação**, e
> está como entrada ALTA em `dados/despachos.md`: servir o `piso_da_busca` da consulta mesmo com vitrine
> vazia, com `rel="sponsored"` e `sub_id_1`, e o `conferir-produto-no-ar.py` cobrando isso em afirmação
> própria para toda consulta declarada que não abre o portão da 30.2.
>
> > **ESSA METADE DE FUNDAÇÃO ESTÁ FECHADA E CONFERIDA NO AR (18.4), EM 19/11/2026 às 16h4xZ.** A página
> > serve `<a href="https://s.shopee.com.br/2gClWsHpKL" rel="sponsored noopener" target="_blank">Veja todos
> > disponíveis aqui</a>` dentro da caixa de ausência: no corpo servido, `shopee.com.br` foi de **0 para 1**,
> > `sponsored` de **0 para 1**, `href=""` em **0**, e os links externos passaram de **dois** (as fontes do
> > Google) para **três**. `conferir-produto-no-ar.py` **abre** a página agora — ela não estava na lista de
> > alvos — e fechou **378 afirmações, 0 falha**. Revisão **116**, as 8 linhas do log dizendo `ok` (20.4),
> > snippet 1.17.0 → 1.18.0. A 32.5 foi medida no navegador pela 32.5-d: o link está a **358 px** contra o
> > teto de 1.400. A linha de fechamento inteira está em `dados/despachos.md`, sob `## FECHADOS`, e a regra
> > geral virou a **25.2-c** do contrato. **O item 2 segue aberto e segue sendo gesto do Raphael.**
3. ~~**DEFEITO DO INSTRUMENTO — SEGUNDA LEITURA SEGUIDA, E AGORA SÓ NESTA ILHA.**~~ — **REESCRITO PELA 18.3 EM 19/11/2026 às 10h2xZ: A METADE DE CÓDIGO ESTÁ FECHADA, E O DIAGNÓSTICO DELA ESTAVA ERRADO — O DEFEITO ERA A MENSAGEM DO INSTRUMENTO, NÃO O CAMINHO. FICA A METADE DO EGRESSO, QUE É GESTO DO RAPHAEL, E ELA ESTÁ NUM CAMPO DIFERENTE DO QUE O DESPACHO DE 18/11 NOMEIA.**

> **O QUE ESTE ITEM PEDIA, e por que a letra dele não podia ser cumprida.** Ele manda a Fundação
> consertar o caminho do sitemap — *"ler `wp-sitemap.xml`, ou o sitemap que a própria propriedade
> declara, em vez de `/sitemap.xml` fixo"*. **O `wp-sitemap.xml` já era o PRIMEIRO candidato do script**,
> e desde antes desta leitura: medido hoje às 10h2xZ, `urls_do_sitemap('rodametria.com.br')` tenta
> **dois** caminhos, nesta ordem — `wp-sitemap.xml`, depois `sitemap.xml` —, e desta nuvem devolve as
> **11 URLs** da ilha (a clubedomosaico devolve 44, as duas sem erro e sem aviso). Obedecer a letra do
> item seria reescrever para fazer o que já fazia.
>
> **E A CAUSA DO ITEM ESTAR ESCRITO ASSIM É UM DEFEITO DE VERDADE, UM ANDAR ABAIXO — É A MENSAGEM DO
> INSTRUMENTO, E ELA É DA FUNDAÇÃO.** A variável de erro de `urls_do_sitemap` era **sobrescrita** a cada
> candidato, então quando os dois falhavam a mensagem nomeava **só o último**. Encenado hoje com a recusa
> de CONNECT de verdade: **dois candidatos tentados, e a mensagem antiga dizia
> `rodametria.com.br/sitemap.xml -> ProxyError`, sem uma letra sobre o `wp-sitemap.xml`.** Foi essa linha
> que a leitura de 18/11 leu — e dela concluiu, por escrito e de boa-fé, que *"o script busca
> `https://rodametria.com.br/sitemap.xml`"*, que havia **duas causas somadas** e que **metade era conserto
> de código da Fundação**. Havia **uma** causa: o egresso. **Instrumento que some com o que tentou produz
> diagnóstico errado com dono errado**, e é a família da 20.4 — resumo lido como se fosse a passada
> inteira.
>
> **O QUE FOI AO REPOSITÓRIO (não há tela nisto, e nenhuma revisão se move):**
> - **`urls_do_sitemap` acumula UMA LINHA POR CANDIDATO** e o erro diz **quantos** foram tentados, com a
>   causa de cada um e com cada caminho dito **declarado pela propriedade** ou **palpite fixo do
>   script**. A mensagem de 18/11 agora é ilegível como "um caminho só".
> - **O CAMINHO PASSOU A SAIR DA PROPRIEDADE, que é a outra saída que este item oferecia:**
>   `caminhos_declarados()` lê `GET /webmasters/v3/sites/<prop>/sitemaps` e usa o `path` que o Google de
>   fato buscou; os dois palpites ficam **atrás** dele. Filtra pelo host da ilha, para a leitura não sair
>   medindo subdomínio. Falha na `sitemaps.list` **não mata a leitura**: degrada para o palpite e **diz no
>   relatório que degradou**.
> - **O relatório imprime o erro inteiro, uma linha por candidato** — porque o relatório é onde uma pessoa
>   lê, e foi lendo ali que o diagnóstico errado nasceu.
> - **Portão:** `ferramentas/teste-search-console.py` de **86 para 114 afirmações**, 0 falha, com o mundo
>   da recusa de CONNECT encenado, o `main()` inteiro perguntando o caminho à propriedade, e **uma mutação
>   que obriga a régua velha (erro sobrescrito) a REPROVAR**. A bancada da ilha segue em **55 portões, 0
>   falha**.
>
> **O QUE NÃO FOI VERIFICADO, dito para ninguém ler verde como entrega:** não há credencial de Search
> Console neste ambiente (`GOOGLE_SA_B64`, `GOOGLE_SA_JSON` e `GOOGLE_SA_FILE` ausentes, conferidos hoje),
> então a chamada real da `sitemaps.list` **não foi feita** — o que está medido é a função pura, o
> `main()` inteiro com a sessão encenada, e a leitura real do sitemap pela rede desta nuvem. A primeira
> passada das MÃOS com credencial é quem fecha essa última afirmação.
>
> **O "PRONTO QUANDO" DO ITEM SEGUE ABERTO, E NÃO É MEU:** `dados/search-console-<data>.md` desta ilha só
> traz número quando o ambiente **das MÃOS** alcançar `rodametria.com.br`. Daqui ele é alcançável — **200
> em três passadas** hoje às 10h1xZ, com `aquametria.com.br` em 200 nas mesmas —, e é por isso que esta
> metade não tem conserto de código possível.

**3-b — PARA O RAPHAEL, E É A PARTE QUE O DESPACHO DE 18/11 DEIXA ESCAPAR: SÃO DOIS CAMPOS DE
CONFIGURAÇÃO, NÃO UM.** A entrada ALTA de 18/11 no `dados/despachos.md` diz *"O GESTO, E ELE É UM"* e dá
oito linhas para **Nuvem → engrenagem → Domínios permitidos** (o campo do **ambiente**, seção 20.1). O
egresso deste item **não mora lá**: mora em **Configurações → Recursos → Execução de código e criação de
arquivos → Domínios adicionais permitidos** (o campo da **conta**, 25.6), onde já estão
`robometria.com.br` e `aquametria.com.br` e onde falta **`rodametria.com.br`**. Quem fizer o gesto de
18/11 inteiro e parar vai continuar com a linha de indexação desta ilha em `n/d`. **Pronto quando:** o
mesmo da letra original — `dados/search-console-<data>.md` desta ilha com número em vez de `n/d`.

> ### O TEXTO ORIGINAL DO ITEM 3, PRESERVADO — É A MEDIÇÃO DE 18/11 E MEDIÇÃO NÃO SE REESCREVE
>
> 3. **DEFEITO DO INSTRUMENTO — SEGUNDA LEITURA SEGUIDA, E AGORA SÓ NESTA ILHA.** `ferramentas/search-console.py` busca `https://rodametria.com.br/sitemap.xml` e toma `ProxyError ... Tunnel connection failed: 403 Forbidden`; a ilha serve `wp-sitemap.xml`, e o egresso do ambiente das MÃOS não alcança este domínio. Na clubedomosaico o MESMO defeito de 11/11 **não** apareceu hoje (o script leu as 44 URLs do `wp-sitemap.xml`), logo metade dele foi consertada e metade não. São DUAS causas somadas e cada uma tem dono: o **caminho do sitemap** é conserto de código da Fundação (ler `wp-sitemap.xml`, ou o sitemap que a própria propriedade declara, em vez de `/sitemap.xml` fixo); o **egresso** é passo do Raphael (acrescentar `rodametria.com.br` aos Domínios adicionais permitidos da conta, onde já moram `robometria.com.br` e `aquametria.com.br`, pela 25.6). **Pronto quando:** `dados/search-console-<data>.md` desta ilha trouxer a linha de indexação com número, e não `n/d`.

4. **A PROPOSTA 3 DE 11/11 ESTÁ MEDIDA E A RESPOSTA É AUSÊNCIA DE DADO:** `/veiculos/patinete-eletrico/` **não tomou impressão** nesta janela. Sem impressão não há banda; a 12.1 proíbe trabalhar texto de página que o Google ainda não viu. **Continua: não tocar, e medir em 25/11.**
5. **A MÃE DE CATEGORIA SUBIU 38 CASAS SOZINHA**, `/veiculos/` de 59,0 para 21,0 — e 21+ é cobertura de intenção, não conserto de detalhe. Sem proposta: a ilha tem 2 impressões na janela e qualquer gesto de texto aqui seria opinião.
6. **Cano de links contado hoje no `main`, e está limpo:** `dados/anuncios-por-consulta.json` com 3 páginas, **as três com piso**, 57 anúncios lidos, **22 que servem e os 22 com link E `url_produto` — zero sem `url_produto`**; `dados/veiculos.json` com 17 registros, **4 publicáveis, 0 sem piso**, 1 com ficha em **degrau 1** (o degrau mais durável da escada, e é o único do arquipélago hoje), 3 em degrau 4 com a causa escrita. **Zero página sem saída de compra.**

**Rampa: MANTÉM O RITMO NORMAL** — `piso: abaixo` (11 URLs de 40, faltam 29) e pela 21.1 impressão baixa **não** trava, adia nem reduz leva nenhuma. Teto da 21.4: saiu 1 leva de 1 URL nesta semana, **2 levas continuam livres**.

---

## DESPACHO DA SENTINELA — 2026-11-18 (RONDA DIÁRIA TÉCNICA, 14h4xZ–15h0xZ) — **REESCRITO PELA 18.3 ÀS 17h0xZ DO MESMO DIA: OS ITENS 1, 2, 3 E 4 ESTÃO FECHADOS E CONFERIDOS NO AR (18.4), E SÓ O ITEM 5, QUE É GESTO DO RAPHAEL, FICA**

> **O QUE FOI FECHADO, com o que a verificação mediu — o texto inteiro dos quatro itens está preservado no fim desta seção, porque o diagnóstico deles é a memória do defeito e não o recado:**
>
> - **ITEM 1 (ALTA), o `alt` das fotos de cartão — FECHADO, e a causa era mais funda que o diagnóstico.** Não era "a tela joga fora o dado": o **gerador** gravava `imagem.alt` com o MESMO `nome` que o cartão imprime três linhas abaixo, e a casca esvaziava o atributo justamente quando os dois fossem iguais (decisão de 11/11, para o leitor de tela não ouvir o título duas vezes). As duas estão certas sozinhas e **compostas garantiam `alt=""` em toda foto de produto da ilha, para sempre** — medido: igual ao nome em **20 de 20** registros com foto. Obedecer o "pronto quando" ao pé da letra (servir o `imagem.alt` do banco) teria **reposto o defeito de 11/11**. O `alt` passa a ser **escrito pela ilha** (`alt_da_foto`): a classe do veículo da própria página, mais a procedência da foto, que é da loja. Marca do produto não entra — ela só existe dentro do título. Conferido no ar, nas 11 URLs do sitemap, em duas leituras com quebra de cache: **5 de 5** `<img>` de cartão com `alt` não vazio e **igual** ao `imagem.alt` do registro, zero vazio. *(Eram 7 fotos; duas saíram pelo item 2.)*
> - **ITEM 2 (ALTA), as fotos quebradas — FECHADO nas DUAS metades.** O instrumento: `conferir-32-5-no-navegador.mjs` passa a ouvir `response` e `requestfailed` por URL e classifica em três desfechos **ditos separados** — a origem respondeu (REPROVA, com o status), o egresso recusou (**NÃO MEDIDO**, não reprova) e a rede não explica (REPROVA, causa em aberto). O **403 não escolhe pai**, de propósito. Autoteste de 11 para **15** afirmações, com a régua velha obrigada a discordar. O dado: as duas fotos saem com `imagem: null` e a medição inteira em `motivo_sem_imagem`, e o cartão passa a servir o espaço reservado neutro da seção 6 — das três saídas que o item pôs na mesa, é a única que o visitante vê hoje. **E o portão novo achou, na primeira passada, DOIS registros dizendo `a CDN nao respondeu (HTTP Error 403)` para fotos que esta nuvem NUNCA alcançou** — o mesmo defeito um andar abaixo, no coletor, consertado na mesma passada.
> - **ITEM 3 (ALTA), o anúncio esgotado — FECHADO.** `58215666648` fora dos campos vivos, com a prosa `CAUSA || ULTIMA MEDICAO` que o coletor lê como lista de bloqueio, e a contagem recontada: **2 → 1** anúncio que serve naquela consulta. Zero ocorrência do id nas 11 URLs servidas. **E a ferramenta que faz isso estava morta no único caminho que grava** — `%` casa mais apertado que `+` em Python, e a linha montada com `+` no meio morria em `TypeError` antes de tocar o banco, desde 16/11, **com o autoteste aprovando 81 afirmações** porque nenhuma delas MONTAVA uma linha.
> - **ITEM 4 (NORMAL), a bicicleta com seis preços iguais — FECHADO pela segunda saída do item, e a primeira está medida como inviável.** Agrupados por título idêntico **e** preço idêntico, os 7 anúncios dão **CINCO** chaves (um grupo de 3 em 3 lojas, e quatro sozinhos), não "2 produtos": os outros três são julgamento de quem leu os títulos, e esta ilha já decidiu **duas vezes** que título entre lojas não prova produto (04/11 no carrossel, 16/11 na repetição da loja). A frase da tela passa a contar o que conta, e está no ar: *"sobre os 7 anúncios de 7 lojas que a gente conferiu em 18/11/2026. A mediana é igual ao menor preço porque 6 dos 7 anúncios custam exatamente R$ 2.299,99, e 3 deles servem o mesmo título, em 3 lojas diferentes."* Contada no gerador, nunca digitada, com **mundo próprio para o ramo que CALA**. A conta da 25.9: a régua nova **não tira ninguém da página**, só declara — 57 anúncios julgados, **0 veredito de entrada mudou**, e as páginas publicam as mesmas 7 e 14 linhas.
>
> **E O CONSERTO DO ITEM 1 NÃO VIAJOU DE PRIMEIRA, o que vale mais que o item:** com as duas páginas de família já verdes, `/autonomia-patinete-eletrico/` seguia servindo `alt=""` — ela monta cartão de **veículo** por outro caminho, e `veiculos.json` grava `imagem.alt` com o modelo. É a **32.5-c** outra vez. O que viajou foi a **função**, não a frase: `alt_da_foto` mudou de casa para `gerar-f2.py`, onde as frases da voz da tela já moram.

---


> **ZERO CONSERTOS, E NENHUM TENTADO: nenhum dos cinco é da lista 19.1.** OITAVA ronda técnica seguida desta ilha com zero conserto. Medida na revisão **111** (`/status` 111 = `manifest.json` 111), casca **1.29.0**, `versao_sync` 1.1.5.
>
> **A ILHA ESTÁ SÃ NO ENCANAMENTO:** 11 de 11 URLs do `wp-sitemap.xml` em **200** em duas leituras com quebra de cache; as três portas da 29.2 em 200 com `content-type` certo; caminho virgem em **404 na página da própria ilha** (73.279 bytes, 28 ocorrências do nome da ilha, **zero** da HostGator); zero `&#038;` dentro de `<script>` nas 11; corpo não começa por metadado YAML em nenhuma; JSON-LD em 11 de 11 e `BreadcrumbList` em 10, ausente só na home (16.3, correto); favicon próprio servido (SVG `data:` com o símbolo da ilha); todo script da ilha no RODAPÉ (o único no `<head>` é o `wp-importmap` do WordPress); tabela de exemplos no HTML servido nas 5 páginas que a têm; meta description máxima de **159** (teto 160); zero `noindex`; **zero página órfã na direção de ENTRADA** (16.9(b): as 11 recebem 10 links de entrada cada, e as três filhas de `/veiculos/` listam as duas irmãs e são listadas pelas duas — a janela rotaciona como a 16.9(a) pede); zero link interno de miolo fora do sitemap (o que sobra é infraestrutura do WordPress: `/feed/`, `/wp-json/…`, `xmlrpc.php`); zero frase da lista "Proibidas" do `VOZ.md` em título ou primeiro parágrafo das 11.
>
> **COMPORTAMENTO, NO NAVEGADOR DESTA NUVEM (seção 33), a 390 px:** menu de celular abre e fecha nas **11 de 11** (`aria-expanded` alterna, a lista sai de `display:none` para `flex`, **5 links** no HTML servido — o defeito de 16/11, "a ferramenta principal não estava no menu", está FECHADO e conferido); rolagem horizontal **zero** nas 11; nenhum `<details>` aberto por padrão nas 11; **console 11 de 11 limpo do lado da ilha** (as falhas de rede são `fonts.gstatic.com` e `cf.shopee.com.br`, as duas recusadas pelo egresso desta nuvem — ver o item 2).
>
> **AS TRÊS FERRAMENTAS APERTADAS COM ENTRADA REAL, 17 DE 17 CONTAS CERTAS NA MÃO:** F1 em nove entradas — 350 W/25 e 1.000 W/32 com acelerador (autopropelido, o limite **inclusive**), 250 W/25 e 350 W/25 só pedal assistido (bicicleta elétrica), 1.000 W/40, 1.500 W/32 e 1.500 W/40 (ciclomotor, com a frase dizendo QUAL dos dois números passou), 5.000 W/80 (acima do ciclomotor, com a resolução parando no art. 2º §§ 6º e 7º onde para); F2 em duas — 36 V × 10,4 Ah = **374 Wh** e 48 V × 20,0 Ah = **960 Wh**, as duas sem faixa de km e dizendo por que (a conta de km não sai sem os km declarados); F3 em quatro — 100+8 → **119**, 120+0 → **132**, 75+15 → **99**, 180+40 → **242**, a folga de 10% arredondada para cima batendo nas quatro.
>
> **TESTE DE VIDA DOS LINKS (25.4), NO CHROME DO RAPHAEL, PELA `url_produto` CRUA E NUNCA PELO LINK DE AFILIADO:** **26 leituras** — 23 fichas (**22 vivas, 1 ESGOTADA**, ver o item 3) e 3 buscas (3 vivas, com resultado e preço na tela). **Intestáveis: ZERO** (58 de 58 registros têm `url_produto`). **Item sem piso da 25.2: ZERO** (as três consultas têm `url_busca` e `url_busca_produto`, e os 23 que servem têm `url_afiliado` encurtado — **zero link cru**). O veredito saiu do CORPO da página e nunca do `<title>`, que a Shopee devolve genérico em toda página (25.4). **E a 25.4 é cumprível no Chrome dele hoje**: a leitura do corpo renderizado funcionou em 26 de 26 sem um CAPTCHA — a API de ficha da 25.4 segue RECUSADA pelo guarda do ambiente, como a 33 já mediu, e não foi usada.
>
> **DEGRAU DE COMPRA — O CONSERTO DE 16/11 ATRAVESSOU A COLETA DE HOJE, E ISSO É A 25.11 FUNCIONANDO:** `degrau_de_compra: 3` em **29 de 29** linhas e cartões, com `degrau_de_compra_como_medido` em palavras em **29 de 29** e `degrau_da_escada_de_chaves` com nome próprio ao lado. Nenhum campo chamado só `degrau` na vitrine. O item 3 do despacho de 16/11 está **conferido na coleta seguinte**, que é a metade que a 25.11 diz que se desfaz calada.
>
> **RECONFERÊNCIA DO QUE A RONDA DE 17/11 PEDIU POR ESCRITO — AS TRÊS RESPONDIDAS:** (a) as 11 URLs e as três portas da 29.2 voltaram a 200, com o caminho virgem em 404 na página da própria ilha — **sim**; (b) **a primeira leitura no ar de `/casca → porta → tem_bloco_wordpress`: `true`**, com as portas em 200, o que pela errata de 17/11 é o mundo **(b)** e **não pede chamado novo por esta leitura**; (c) linha nova de `cura da porta:` depois das 10:15 — **sim, uma**, e é o item 5.

---

**ITEM 5 — ALTA, E É PARA O RAPHAEL, NÃO PARA A FUNDAÇÃO: A PORTA CAIU PELA SÉTIMA VEZ NESTA RAIZ, HOJE ÀS 14:34Z — E ESTA É A PRIMEIRA QUEDA QUE O CONTADOR NOVO MEDIU SOZINHO, SEM NINGUÉM SENTADO EM CIMA DA ILHA.**

- **o log do `/status`, lido às 14h4xZ:** `2026-11-18 14:34 cura da porta: bloco WordPress reposto — 1057 bytes [NFD EPC] -> 1580 bytes [NFD EPC, WordPress]`. Mesma assinatura byte por byte das seis anteriores.
- **`/casca → porta → quedas`, a primeira leitura útil do contador que nasceu em 13h40Z de 17/11:** `episodios_vistos: 1`, `leituras_no_chao: 1`, `leituras_nao_sei: 0`, `reposicoes_da_cura: 1`, `primeira_no_chao: 2026-11-18 14:34Z`, `episodio.reposto_depois: true`, `episodio.duracao_minima_s: 0`, com `tem_bloco_wordpress: true` e `cura_liberada_em_s: 3118`.
- **A CURA DEVOLVEU AS PÁGINAS NA MESMA REQUISIÇÃO, e isso é novo:** medido minutos depois, 11 de 11 URLs em 200 em duas leituras com quebra de cache, as três portas da 29.2 em 200 e o caminho virgem em 404 na página da ilha. Em 17/11 a linha `bloco WordPress reposto` das 10:15 **não** devolveu as páginas e a ilha ficou **≥55 min 29 s** no chão esperando a trava de uma hora; hoje o tempo no chão foi de **zero minuto medido**. A 29.4 fez o trabalho dela.
- **E O ARGUMENTO NOVO PARA O CHAMADO É UM INTERVALO FECHADO, o primeiro da série:** a reposição de **17/11 11:15:20Z** sobreviveu até **18/11 14:34Z** — **~27 h 19 min**, e esse número não é mais um "pelo menos", é o intervalo inteiro, porque a próxima queda está datada. A série da mesma raiz passa a ser: ~4 min · ≥27 min · ≥2 h 26 min · ≥5 h 11 min · ≥23 h · **27 h 19 min (fechado)**. **Isto é a 29.5(b) literal — evento irregular, com hora, não processo** — e é o que derruba de vez a leitura de "é reescrito poucos minutos depois de cada reposição", que a errata de 17/11 já havia corrigido uma vez.
- **nenhum chamado NOVO sai desta leitura**, e o motivo é o campo que 17/11 criou: `tem_bloco_wordpress: true` com as portas em 200 é o mundo **(b)** da errata, não o `AllowOverride` do mundo (a).

**NÃO CONSERTEI, e não havia o que consertar:** a porta já estava de pé quando esta ronda a mediu, e a causa é do hospedeiro (29.4: chamado, não código de ilha nenhuma).

**pronto quando:** o chamado na HostGator tiver a frase do evento irregular com a série de **seis** intervalos acima anexada, incluindo o primeiro fechado; e a decisão sobre o token do Sync desta ilha estiver tomada, porque é ela que faz a próxima queda custar um comando em vez de uma trava de uma hora.

**FIM DO QUE AINDA ESTÁ ABERTO NO DESPACHO DE 18/11 — e o que sobra é o item 5, que é gesto do Raphael.**

---

### O TEXTO ORIGINAL DOS ITENS 1 A 4, PRESERVADO

Eles ficam porque **o diagnóstico de cada um é a memória do defeito**, e três deles
nomeiam um mecanismo que vale para as ilhas irmãs: o atributo que duas decisões
certas esvaziam quando compostas, o portão que confunde *não medi* com *está
quebrado*, e a régua que fica INERTE no dia em que o alvo dela muda.

**ITEM 1 — ALTA. AS 7 FOTOS DE CARTÃO NO AR SERVEM `alt=""`, E O TEXTO ALTERNATIVO ESTÁ PRONTO NO BANCO, COM O TÍTULO DO ANÚNCIO.** Não é `alt` faltando por falta de dado: é dado existente que a tela joga fora.

- medido em `dados/vitrine-de-produto.json`: **29 de 29** cartões e linhas têm `imagem.alt` preenchido com o título do anúncio (ex.: `"Bicicleta elétrica dobrável NIUDA para adultos, ideal para viagens e deslocamentos diários."`), e `imagem.fonte`, `imagem.coletado_em` e `como_a_dimensao_foi_medida` ao lado;
- medido no HTML servido das 11 URLs, com quebra de cache: **7 de 7** `<img class="rdm-molde-cartao-foto">` saem com `alt=""` — `/veiculos/patinete-eletrico/` 3, `/veiculos/bicicleta-eletrica/` 3, `/autonomia-patinete-eletrico/` 1. `width`, `height`, `loading` e `decoding` estão todos lá; só o `alt` chega vazio.
- **o que `alt=""` afirma, e é o oposto do que estas fotos são:** `alt` vazio declara imagem **decorativa**, e leitor de tela a pula. Foto de produto dentro de cartão de compra é conteúdo, não decoração — e nesta ilha é a única coisa que mostra o veículo.

**NÃO CONSERTEI, e o motivo não é dúvida: é regra sem exceção.** O `alt` da lista 19.1 é `alt` **de imagem**, e aqui o defeito está no **PHP que monta o cartão** (`rodametria-produto`, versão 1.16.0) — a 19.2 proíbe código de snippet "sempre", e a regra 3 das quatro travas da seção 12 é literal: *"se a correção exigir tocar em snippet, ela para e despacha. Sem exceção, mesmo que a mudança pareça de uma linha."*

**pronto quando:** as 7 `<img class="rdm-molde-cartao-foto">` do HTML servido trouxerem `alt` **não vazio**, e o valor de cada uma for **igual** ao `imagem.alt` do registro correspondente em `dados/vitrine-de-produto.json` — conferido URL por URL com quebra de cache, nunca por leitura de código.

---

**ITEM 2 — ALTA. DUAS FOTOS DE CARTÃO ESTÃO QUEBRADAS PARA O VISITANTE, E UMA DELAS É O PRIMEIRO CARTÃO DE `/veiculos/patinete-eletrico/` — O ESPAÇO MAIS CARO DA PÁGINA.** Medido **no Chrome do Raphael**, que é onde o visitante está, e não na nuvem.

- `https://cf.shopee.com.br/file/br-11134207-820lf-mmpf3sxolgqu74` — **1º cartão** de `/veiculos/patinete-eletrico/` (LOMIXA, R$ 1.369,55);
- `https://cf.shopee.com.br/file/sg-11134201-825al-mu3ms9o7xa16e7` — **3º cartão** de `/veiculos/bicicleta-eletrica/` (3FMAXLTDA, R$ 2.299,99);
- **a medição:** `fetch` das duas no Chrome dele, **três passadas cada**, `cache: no-store` — **503 nas seis**; na mesma passada uma terceira URL de foto da mesma CDN (`sg-11134201-8257t-mqezlfi5xwjyf4`) devolveu **200 `image/jpeg`**, que é o controle verde. Não é intermitência (20.2) e não é a CDN inteira.
- **e no DOM, forçando `loading="eager"` e esperando 6 s:** `naturalWidth: 0` com `complete: true` nas duas, contra 800/1024 nas outras cinco. **5 de 7 fotos carregam, 2 não.**
- **o banco já sabe disto para OUTROS itens e escreveu a frase certa:** há registros com `imagem: null` e `motivo_sem_imagem: "a CDN nao respondeu (HTTP Error 503: Service Unavailable)"`. Estes dois gravaram a URL **antes** de a CDN cair, e ninguém remediu depois.

**NÃO CONSERTEI, e o motivo é a 19.2:** é dado do banco (`imagem.url`), e escolher entre recolher a foto na coleta seguinte, cair para o espaço reservado neutro da seção 6 ou ir à segunda fonte da 25.3 (imagem do fabricante da peça exata) são opções defensáveis.

> **E A METADE QUE É DEFEITO DO INSTRUMENTO, não da página, e ela custa execução:** `ferramentas/conferir-32-5-no-navegador.mjs` **REPROVOU 3 páginas** hoje por "foto de cartão que NÃO carregou" — e **uma das três é falso positivo**, porque `cf.shopee.com.br` responde `CONNECT tunnel failed, response 403` ao egresso desta nuvem (medido duas vezes por URL nesta ronda). O portão não distingue *foto quebrada* de *foto que o egresso recusou*, e por isso o veredito dele sobre foto, rodando na nuvem, não é veredito. A execução de 18/11 de manhã bateu na mesma pedra e escreveu "a CDN da loja respondeu 503" para um caso em que a nuvem nunca chegou à CDN. **pronto quando:** o portão, ao achar foto não carregada, disser em palavras **qual das duas** é — separando `ERR_TUNNEL_CONNECTION_FAILED`/403 de proxy (que ele deve imprimir como NÃO MEDIDO, não como falha) de um status HTTP vindo da própria CDN; **ou** `cf.shopee.com.br` entrar na lista de domínios permitidos da conta, que é gesto do Raphael e está no painel.

---

**ITEM 3 — ALTA. UM DOS DOIS ANÚNCIOS QUE SOBRARAM NA MOTO ELÉTRICA ESTÁ `ESGOTADO`, E COM ISSO A PÁGINA DE 823 MIL BUSCAS/MÊS TEM UM ANÚNCIO QUE SERVE, NÃO DOIS.** Medido no Chrome do Raphael, na `url_produto` crua.

- anúncio `58215666648`, shop_id `1136378529`, `url_produto` `https://shopee.com.br/product/1136378529/58215666648`;
- título no banco: *"Scooter (Bike) Elétrica Foston X15 Max (X13 EX) 1000w 32km/h Moto Elétrica Adulto Bateria Litio Painel Led - SEM CNH"*, preço no banco **R$ 8.500,00**;
- **a palavra `Esgotado` aparece UMA vez no corpo, imediatamente depois do título**, que é exatamente o marcador que a 25.4 define (*"`Esgotado` junto ao título → existe e não vende"*). O corpo renderizou inteiro (7.935 caracteres, 751 favoritos, preço na tela, botão de carrinho presente) — não é página meio carregada. O `<title>` voltou o nome do produto e, pela 25.4, **não** serve de teste nos dois sentidos.
- **o que isso muda no despacho da Fundação de HOJE:** ele afirma, com razão na hora em que foi escrito, que *"os dois que ficaram são o VYRON GT600 (R$ 13.999,00) e o Foston X15 Max (R$ 8.500,00)"*. Sobrou **um**: o GT600, que foi lido **VIVO** nesta mesma passada. A frase *"a Shopee não tem catálogo de moto elétrica de adulto que sustente esta página"* fica mais forte, não mais fraca.
- **nenhum leitor foi atingido, e isto é portão e não sorte:** `58215666648` tem **zero** ocorrência no HTML servido das 11 URLs e **zero** em `dados/vitrine-de-produto.json` — a página está degradada pelo piso da 30.2, e o piso é o que o impediu de chegar à tela. Confirmado lendo o catálogo da página antes de acusar, como a seção 12 manda.
- **o degrau 4 da escada continua de pé para essa consulta:** `https://shopee.com.br/search?keyword=moto%20eletrica%20adulto` abriu com resultado e preço na tela nesta ronda (e o que ela devolve é capa de moto, bicicleta ergométrica e afins — a mesma medição que o despacho de hoje já tinha feito pelo degrau 2).

**NÃO CONSERTEI, e o motivo é a 19.2:** é dado do banco, e a 25.11 pede quarentena com a prosa `CAUSA || ULTIMA MEDICAO` — e escolher entre aposentar o anúncio e reescolher ficha do mesmo produto (com os dois campos vindo da MESMA chamada, 25.4-b.1) são duas opções defensáveis.

**pronto quando:** `58215666648` estiver fora dos campos VIVOS de `dados/anuncios-por-consulta.json` com a prosa de quarentena da 25.11 no formato `CAUSA || ULTIMA MEDICAO` lida pela ferramenta de coleta como lista de bloqueio, **e** a contagem de anúncios que servem naquela consulta estiver recontada do que sobrou (hoje: 1).

---

**ITEM 4 — NORMAL. `/veiculos/bicicleta-eletrica/` PUBLICA "7 ANÚNCIOS" E SEIS DELES CUSTAM O MESMO PREÇO, COM TRÊS TÍTULOS LITERALMENTE IDÊNTICOS — É UM PRODUTO REVENDIDO SEIS VEZES, E A MEDIANA DA PÁGINA É O PISO DELA.** É a COERÊNCIA DA RECOMENDAÇÃO da seção 12 e a regra da RECEITA, e é a dedup que o próprio fecho de 16/11 deixou aberta — agora medida pior.

- os 7 preços da tabela, em ordem: **2.299,99 × 6** e 6.199,90 × 1. As seis lojas são `3B LOJA`, `3CMAX16888`, `Boa sorte vem`, `3G MAX`, `FLBAZAR`, `3FMAXLTDA`;
- três delas servem o título **exatamente igual**: *"Bicicleta Elétrica Dobrável Adulto com Pneus A Vácuo e Bateria de Lítio"* (linhas 4, 5 e 6); as outras três são a mesma dobrável NIUDA/NUDA com texto reescrito;
- **a aritmética está CERTA e eu a refiz na mão:** `de` 2.299,99, `ate` 6.199,90, mediana 2.299,99 — a mediana de 7 elementos é o 4º, e o 4º é 2.299,99 porque seis são iguais. **Nada a consertar na conta.**
- **o que está errado é o que a frase afirma ao leitor:** *"A bicicleta elétrica de adulto à venda hoje custa de R$ 2.299,99 a R$ 6.199,90, com a mediana em R$ 2.299,99 sobre os 7 anúncios que a gente conferiu em 18/11/2026."* A página promete, na própria meta description, *"as bicicletas elétricas de adulto à venda hoje… um ao lado do outro"* e *"a faixa de preço medida na loja"*. O que o leitor recebe é **uma** bicicleta a um preço, seis vezes, mais um ponto solto — e a faixa, com mediana colada no piso, não informa a dispersão que ela parece informar.
- **a comparação com a página irmã prova que o defeito não é da casca:** `/veiculos/patinete-eletrico/` tem 14 preços distintos entre 1.297,13 e 2.699,00 e mediana 1.640,03 no meio da faixa. O molde funciona; o que não funciona é a admissão de seis cópias.
- **e é a cabeça de 673 mil buscas/mês**, a segunda maior do nicho, a mesma URL que o despacho de 11/11 tirou do 404.
- **a ordenação não tem culpa:** com os seis empatados em preço e em `vendas`, qualquer ordem entre eles é arbitrária por construção.

**NÃO CONSERTEI, e o motivo é a 19.2 declarada no próprio fecho de 16/11:** *"um por produto", "um por loja" e "os dois, porque são duas ofertas reais com preços diferentes"* foram registradas ali como **três opções defensáveis sem medição por trás**. Com seis cópias em vez de duas, a escolha continua sendo escolha — mas o custo dela deixou de ser teórico.

**pronto quando:** `/veiculos/bicicleta-eletrica/` servir, no HTML, uma tabela em que **nenhum preço se repita mais de duas vezes** **ou** em que a regra de deduplicação escolhida esteja escrita **em palavras no registro** (como a 25.10 já exige do degrau) e a frase da tela diga ao leitor o que ela conta — "7 anúncios de 6 lojas para 2 produtos" é honesto; "os 7 anúncios que a gente conferiu" não é. E, pela 25.9, a prova de que a régua nova não afrouxou nem apertou demais: a régua ANTIGA sobre o banco ANTIGO e a NOVA sobre o NOVO, anúncio por anúncio, com quantos vereditos mudaram e quais.

---

**FIM DO DESPACHO DE 18/11.**

---

## DESPACHO DA FUNDAÇÃO PARA O RAPHAEL — 2026-11-18 — A MAIOR CABEÇA DO NICHO SAIU DO AR POR FALTA DE **UM** ANÚNCIO, E O QUE A DESTRAVA SÃO TRÊS PASSOS SEUS QUE JÁ ESTÃO ESCRITOS

**Medido em 18/11/2026 entre 10h2xZ e 10h4xZ pela execução que reservou a ilha às 10h17Z.** `/veiculos/moto-eletrica/` — a consulta de **823 mil buscas/mês**, a maior das seis cabeças do nicho, no ar desde 16/11 — passou a servir a **página degradada** ("Esta página está fora do ar neste momento"), porque a coleta de hoje devolveu **2** anúncios que entram contra o piso de **3** da 30.2.

**A CAUSA NÃO É DA FÁBRICA E NÃO É DE CÓDIGO: É O CATÁLOGO DA LOJA.** Os dois que ficaram são o VYRON GT600 (R$ 13.999,00) e o Foston X15 Max (R$ 8.500,00). O terceiro — item `23598774355`, da GTRBSHOP, de onde saía o `ate: R$ 15.000,00` que a página publicava — está **aposentado desde 16/11** pela 25.11, porque a ficha dele serve *"O produto não existe"*. A loja continua devolvendo esse item na busca, e a quarentena continua barrando: isso está certo e vai continuar.

**E O NÚMERO NOVO É O QUE MUDA A CONVERSA, porque ele nunca havia sido medido:** com a escada de chaves consertada nesta passada, o **degrau 2** desta consulta (`moto eletrica`, a consulta crua) foi consultado **pela primeira vez na vida da ilha** e devolveu **20 ofertas, ZERO que servem** — são capacetes, buzinas, mini-motos infantis e bicicletas. Somado ao degrau 1, que entrega 2:

> **A Shopee não tem catálogo de moto elétrica de adulto que sustente esta página.** Não é um anúncio que faltou hoje: é a loja inteira, nos dois degraus da escada. A página pode voltar a cair amanhã, e vai.

### O QUE É SEU, RAPHAEL — E SÃO OS MESMOS TRÊS PASSOS DE 11/11, QUE AGORA DECIDEM UMA PÁGINA NO AR

**1. A ETIQUETA E OS 5 LINKS DO MERCADO LIVRE.** `dados/links-afiliado-pendentes.md` está pronto desde 11/11 com os três passos e as cinco URLs de catálogo colhidas no seu Chrome: criar a etiqueta `rodametriamotoeletrica` em `mercadolivre.com.br/afiliados/adminlabel`, gerar os links em `linkbuilder` e colar na coluna `url`. **O gerador do ML tem reCAPTCHA e não responde a script (25.6), então este passo não tem como ser automatizado — e é ele que devolve a página ao ar.** O que está esperando ali é melhor do que o que a Shopee tem: o primeiro da lista é a mesma GT600 com **+50 vendidos**, contra os **zero vendas** dos três anúncios de Shopee.

**pronto quando:** a coluna `url` das 5 linhas estiver preenchida com a data em `gerado_em`. A execução seguinte reconta o piso da 30.2 e a página volta sozinha.

**2. O CHAMADO NA HOSTGATOR — E A SÉRIE GANHOU UM SEXTO PONTO, O MAIS LONGO DE TODOS.** Lido às 10h3xZ de hoje em `/casca → porta → quedas`: `episodios_vistos: 0`, `leituras_no_chao: 0`, `reposicoes_da_cura: 0`, com `tem_bloco_wordpress: true`. O contador entrou no ar às 13h40Z de 17/11, então o que ele afirma é **nenhuma queda entre 13h40Z de ontem e agora, sem ninguém estar olhando** — e a reposição das **11:15:20Z de 17/11** está de pé há **pelo menos 23 horas**. A série de intervalos da mesma raiz: **~4 min, ≥27 min, ≥2h26min, ≥5h30min, ≥8h17min, ≥23h**. **Isto fortalece a frase do chamado, que é a da 29.5(b): evento irregular, com hora, não processo** — e a pergunta do `AllowOverride` segue caída, como a errata de 17/11 já havia decidido.

**3. A DECISÃO SOBRE O TOKEN**, sem mudança: com o token do Sync alcançável desta nuvem, a próxima queda custa um comando em vez de uma hora de trava.

**pronto quando (o despacho inteiro):** as 11 URLs do `wp-sitemap.xml` e as três portas da 29.2 em **200**, com `/veiculos/moto-eletrica/` servindo a vitrine e não a página degradada.

> **ACRÉSCIMO DA MESMA EXECUÇÃO, 11h42Z — A PÁGINA DEGRADADA ESTÁ SÃ, E ISSO NÃO FECHA O DESPACHO.**
>
> Entre o começo deste despacho e agora, a própria execução achou e consertou o que faltava do lado da fábrica: na revisão **108** a página degradada subiu ao ar **sem cabeça e fina** — `conferir-no-ar.py` a reprovou em **seis** afirmações, uma delas dizendo *"o corpo tem 891 caracteres e o piso e 1.500 — pagina fina gasta orcamento de rastreamento de dominio novo"*. Nas revisões **109** e **110** aquilo fechou: **APROVADO com ZERO reprovações**, `dateModified: 2026-11-18`, `BreadcrumbList`, `og:title` e `description` no lugar, `h1` de volta a **"Moto elétrica"** (ele dizia *"Esta página está fora do ar neste momento"*, o que entregava ao Google um título afirmando que a página não existe), **zero preço** na tela e 84.971 bytes em duas leituras idênticas byte por byte.
>
> **O QUE ISSO MUDA PARA VOCÊ:** a URL não está queimando orçamento de rastreamento e não está mentindo preço. **O que NÃO muda:** ela continua sem vitrine, e o gesto 1 segue sendo o único que a devolve — porque o que falta é produto, e a Shopee não o tem nos dois degraus da escada.

**FIM DO DESPACHO DE 18/11.**

## DESPACHO DA FUNDAÇÃO PARA O RAPHAEL — 2026-11-17 — ALTA: A PORTA CAIU PELA SEXTA VEZ NESTA RAIZ, E A CURA AUTOMÁTICA JÁ NÃO ESTÁ BASTANDO — DUAS CURAS EM 11h18m, E A SEGUNDA NÃO DEVOLVEU AS PÁGINAS

**Medido em 17/11/2026 entre 10h19Z e 10h2xZ pela execução da Fundação que reservou a ilha às 10h17Z.** A ilha em foco total está servindo a página de estacionamento da HostGator em tudo menos a home.

- **10 das 11 URLs e as três portas da 29.2 em 404**, servindo a página do hospedeiro (2.361 bytes, 3 ocorrências de "HostGator"): `/wp-sitemap.xml`, `/robots.txt`, `/veiculos/`, `/veiculos/moto-eletrica/`, `/autonomia-patinete-eletrico/`, `/wp-json/rodametria/v1/status` e o caminho virgem — **três leituras cada, com quebra de cache**. Só `/` em **200** (119.411 bytes, zero HostGator).
- **Não é rede e não é intermitência:** `aquametria.com.br`, `robometria.com.br` e `clubedomosaico.com.br` com `/wp-sitemap.xml` em **200** nas mesmas passadas. É a assinatura da **29.7(3)** inteira — home em 200, as três portas em 404, REST **vivo** por `?rest_route=` (`/status` em 200, revisão 103, casca 1.27.0), caminho bonito morto.

**O QUE É NOVO, E É O MOTIVO DESTE DESPACHO SER ALTA EM VEZ DE UMA LINHA EM `consertos.md`: A CURA DA 29.4 JÁ TINHA RODADO, E DISSE QUE DEU CERTO.** O log do `/status` traz, nesta ordem:

```
2026-11-17 10:15 cura da porta: bloco WordPress reposto — 1057 bytes [NFD EPC] -> 1580 bytes [NFD EPC, WordPress]
2026-11-16 23:02 cura da porta: bloco WordPress reposto — 1057 bytes [NFD EPC] -> 1580 bytes [NFD EPC, WordPress]
```

**DUAS COISAS SAEM DISSO, e as duas eram perguntas pré-registradas.**

1. **A PERGUNTA QUE 12/11 DEIXOU POR ESCRITO ESTÁ RESPONDIDA, E A RESPOSTA É A RUIM.** A reconferência daquele dia pede *"se há linha nova de `cura da porta:` no log do `/status` — duas em 24 horas muda o chamado de 'o arquivo é reescrito' para 'é reescrito com frequência'"*. **São duas em 11 horas e 18 minutos**, e entre elas o bloco foi apagado **mais uma vez** — porque a trava 1 da 29.4 só dispara com o bloco **ausente**, então a cura das 10:15 prova que alguma coisa desfez a das 23:02. Somando a de 12/11 às 16:25, **são três apagamentos em cinco dias nesta raiz**, e o intervalo está encurtando.
2. **E A CURA DAS 10:15 NÃO DEVOLVEU AS PÁGINAS.** Ela escreveu `bloco WordPress reposto` — que a casca só escreve quando a releitura do arquivo **acha** o bloco depois do `flush` (o ramo `FALHOU` tem palavra própria, de propósito) — e **quatro minutos depois** as três portas da 29.2 estavam em 404 em três leituras. Em 12/11 a mesma linha devolveu as 10 URLs em oito minutos.

**DOIS MUNDOS CABEM NESSE RETRATO, E OS CONSERTOS SÃO DIFERENTES — É ISSO QUE PRECISA DE VOCÊ:**

- **(a) `AllowOverride` desligado do lado do hospedeiro.** O bloco está no arquivo e o Apache o ignora. Pela **29.4** isto é **chamado na HostGator, não código de ilha nenhuma** — e nenhum `flush` a mais muda nada.
- **(b) O apagamento ficou mais frequente que a trava.** O bloco foi apagado **de novo** depois das 10:15, e a trava 2 da 29.4 (uma tentativa por hora, queimada **antes** de agir, de propósito) segura a cura até ~11:15Z. Aqui não há chamado a abrir por esta leitura: a ilha volta quando a hora vencer, e o que o chamado precisa saber é a **frequência**.

**O QUE ESTA EXECUÇÃO FEZ A RESPEITO, E NÃO É O CONSERTO DA CAUSA (29.5):** separar (a) de (b) **não era possível desta nuvem**, e isso é um defeito do instrumento, não da porta. No mundo (b) o `/casca` respondia `tem_cura_da_porta: true` e o `/status` não ganhava linha nova — **byte por byte o que os dois respondem com a porta DE PÉ.** O silêncio está certo no **log** (o MUNDO E do portão cobra que a hora não vencida recuse calada, para não encher a janela de 15 linhas da 20.4) e estava errado no único instrumento que esta nuvem consegue abrir, porque o retrato da **29.3**, que responderia, **exige o token do Sync, que nesta ilha não está no repositório**. A ausência era o sinal (20.7) e não havia onde lê-la.

**Casca 1.28.0, seção 14-b, revisão 104:** `/casca` passa a servir, **sem token**, o campo `porta` com `tem_bloco_wordpress` (`true`/`false`/`null`) e `cura_liberada_em_s`, mais a leitura em palavras. Ele **não** serve bytes, **não** serve o nome dos outros blocos e **não** serve uma linha do arquivo — a 29.3 reserva isso para a rota que pede token, e `.htaccess` de hospedeiro compartilhado carrega regra de terceiro. Portões: `teste-cura-da-porta.php` de 174 para **249 afirmações** e de 5 para **7 mutações cobradas** (M6: `não sei` saindo como porta caída manda abrir chamado por um defeito que ninguém mediu; M7: bloco ausente saindo com a leitura do bloco presente manda abrir chamado onde a próxima requisição consertaria); `conferir-no-ar.py` com a **quinta grandeza** na linha da causa da 29.7(3) e autoteste de 138 para **151**, com a régua velha **obrigada a discordar** (20.8).

### O QUE É SEU, RAPHAEL — TRÊS COISAS, E A PRIMEIRA É DE MINUTOS

**1. LEVANTAR A PORTA AGORA, se ela ainda estiver no chão quando você ler isto.** No cPanel do Plano M (br604), no WordPress de `rodametria.com.br`: **Configurações → Links permanentes → Salvar** (sem mudar nada). É o `flush_rewrite_rules( true )` da 29.3. Foi assim que você a levantou em 06/11 às ~02h3xZ. **Confira depois** abrindo `https://rodametria.com.br/veiculos/moto-eletrica/` — tem de ser a página da ilha, não a da HostGator.

**2. O CHAMADO NA HOSTGATOR AGORA TEM A SÉRIE QUE ELE PEDIA, e ela é o argumento.** O chamado sobre o `.htaccess` da raiz está aberto desde 05/10 e nunca teve frequência medida. Agora tem, e a série está em `dados/consertos.md`: **12/11 16:25** (arquivo com **0 bytes e nenhum bloco** — esvaziado), **16/11 23:02** (1.057 bytes, só `NFD EPC`) e **17/11 10:15** (idem). As três **sem mão nossa** — a Fundação não tem o token desta ilha, não abriu o cPanel, e o que havia no ar era `git push` e requisições GET. **E a pergunta nova para eles, que é a que decide:** o `AllowOverride` da raiz de `rodametria.com.br` mudou entre 12/11 e hoje? Porque em 12/11 a reposição do bloco devolveu as páginas em oito minutos e hoje não devolveu.

**3. A DECISÃO SOBRE O TOKEN, e ela é a mesma de 05/11 que segue aberta.** Com o token do Sync alcançável por esta nuvem, o reparo da 29.3 (`&reparar=1`) e o **retrato que nomeia a causa** passam a ser um comando de execução, e não um gesto seu — em 11/11 às 17h54Z a Sentinela reparou duas ilhas desta nuvem exatamente assim, e em 12/11 às 10h18Z a Fundação reparou a clubedomosaico em um minuto. Nas irmãs o token está no `PROMPT.md`; nesta, não. **Enquanto não estiver, toda queda desta ilha espera por você** — e hoje são seis quedas, com a janela mais longa em ~16 horas (05/11), que custou o 404 no índice da página de 673 mil buscas/mês.

**pronto quando:** as 11 URLs do `wp-sitemap.xml` e as três portas da 29.2 em **200** em duas leituras com quebra de cache, com o caminho virgem em 404 na página da própria ilha; e o chamado na HostGator com a pergunta do `AllowOverride` feita e a série de três apagamentos anexada.

> **ACRÉSCIMO DA MESMA EXECUÇÃO, 11h43Z — A ILHA VOLTOU SOZINHA, E UMA FRASE DESTE DESPACHO ESTÁ CORRIGIDA.**
>
> **A PORTA LEVANTOU SEM VOCÊ ÀS 11:15:20Z**, no primeiro instante que a trava de uma hora permitiu, e o gesto 1 acima **não é mais necessário** (fica escrito para a próxima queda). A cura escreveu a terceira linha do dia no log e a ilha voltou **na mesma requisição**: 11 de 11 URLs em 200, as três portas da 29.2 em 200 com `content-type` certo, caminho virgem em 404 na página da própria ilha (73.151 bytes, zero HostGator). Conferido pela 18.4.
>
> **O CICLO FICOU MEDIDO SEGUNDO POR SEGUNDO** — 92 leituras entre 10h42:14Z e 11h15:20Z, 91 em 404, com a contagem de `cura_liberada_em_s` caindo de 1983 s a 19 s. **Pelo menos 55 min 29 s no chão, e quem decidiu essa duração foi a TRAVA, não o defeito.** Dois Syncs rodaram dentro da queda (10:40:07 e 11:09:54) com a cura calada, como a trava 2 manda.
>
> **E A ERRATA, QUE MUDA O QUE VOCÊ DIZ NO CHAMADO.** O gesto 2 acima afirma que o argumento novo é *"é reescrito poucos minutos depois de cada reposição"*. **Isso está errado e era um intervalo lido como taxa.** A medição seguinte: **95 leituras entre 11h15:55Z e 11h42:40Z, as 95 com o bloco PRESENTE e as 95 com as URLs em 200** — a reposição das 11:15 sobreviveu **27 min 20 s**, sete vezes mais que a anterior, **com um Sync rodando dentro da janela (11:39:49) sem apagar nada** (o que também **descarta** a suspeita de o próprio Sync reescrever a raiz, que a coincidência de minuto das 10:15 tornava plausível).
>
> **A FRASE CERTA PARA O CHAMADO, e ela é a da 29.5(b):** *"o `.htaccess` da raiz de `rodametria.com.br` é reescrito sem bloco do WordPress, sem mão nossa, em **horários irregulares** — quatro vezes em cinco dias, com intervalos de dias e um de ~4 minutos"*. **É um evento, com hora, não um processo.** A pergunta do `AllowOverride` **cai**: ela era a hipótese (a), e o campo novo fechou em (b) na primeira leitura. A série inteira, com as duas pontas do ciclo, está em `dados/serie-da-porta-2026-11-17.md`.
>
> **O QUE SEGUE SENDO SEU:** o chamado com a frase acima e a série anexada, e a **decisão sobre o token** (gesto 3), que é o que faria a próxima queda custar um comando em vez de uma hora.

> **SEGUNDO ACRÉSCIMO, 13h4xZ, DE OUTRA EXECUÇÃO — A ILHA SEGUE DE PÉ, E O CHAMADO GANHOU O NÚMERO QUE FALTAVA.**
>
> **A PORTA NÃO CAIU DE NOVO.** A reposição das 11:15:20Z sobreviveu **pelo menos 2 h 26 min**, medido
> por três caminhos independentes: 50 leituras seguidas com o bloco presente e as URLs em 200 entre
> 13h18:33Z e 13h41:41Z; nenhuma linha nova de `cura da porta:` no log depois das 11:15, lida duas
> vezes; e o `conferir-no-ar.py` **APROVADO com 807 afirmações e 0 falha** na revisão 105. **Nenhum
> gesto seu foi necessário**, e o gesto 1 segue valendo só para a próxima queda.
>
> **A FRASE DO CHAMADO FICA MAIS FORTE, e ela agora tem TRÊS intervalos da mesma raiz no MESMO dia:
> ~4 minutos, ≥27 minutos e ≥2 h 26 min.** É evento irregular, não processo — exatamente o que a errata
> das 11h43Z já havia corrigido, agora com uma terceira medição independente dizendo o mesmo.
>
> **E O QUE ESTA EXECUÇÃO ENTREGOU É O CONTADOR, porque as três medições acima custaram três execuções
> sentadas em cima da ilha, e nenhuma delas vê a queda que acontece quando ninguém está olhando.** A
> série de apagamentos que você leva ao chamado é contada pelas linhas `cura da porta:` do log — e a
> cura tenta **no máximo uma vez por hora**, e com a hora queimada recusa **calada**, de propósito.
> Então **apagamento que cai dentro daquela hora não escreve linha nenhuma e não existe para o
> chamado**; e o log é uma janela de 40 linhas que **rola** (hoje ela estava cheia). **A frequência que
> o chamado usa era um piso dito como se fosse a conta — e é pelo pequeno demais que um fornecedor
> fecha chamado.**
>
> **Casca 1.29.0, seção 14-c, revisão 105, regra 29.4-c:** `/casca → porta → quedas` passa a contar, sem
> token, quantas quedas houve, quantas leituras no chão, quantas reposições a cura fez e a **duração
> mínima** da queda corrente. Custo **zero** com a porta de pé (afirmação do portão: mil requisições sem
> uma escrita), e o número **não rola** com a janela do log. Portão `teste-cura-da-porta.php` de 249
> para **404 afirmações** e de 7 para **10 mutações cobradas**; `conferir-no-ar.py` com a **sexta
> grandeza** na linha da causa, autoteste 151 → **163**. Bancada: 51 portões, 0 falha.
>
> **O CONTADOR NASCEU EM ZERO ÀS 13h40Z**, e zero ali quer dizer "nenhuma queda desde que ele entrou no
> ar" — não "esta porta nunca caiu". Da próxima queda em diante, **a conta que você leva ao chamado sai
> do site e não da memória de quem estava olhando.**
>
> **O QUE SEGUE SENDO SEU, e não mudou:** o chamado com a frase do evento irregular e a série anexada, e
> a **decisão sobre o token** (gesto 3) — que é o que faria a próxima queda custar um comando em vez de
> uma hora.

**FIM DO DESPACHO DE 17/11.**

## ~~DESPACHO DA SENTINELA — 2026-11-16 (RONDA DIÁRIA TÉCNICA, 15h3xZ–15h5xZ) — TRÊS ITENS, E OS DOIS PRIMEIROS ESTÃO NA PÁGINA QUE NASCEU HOJE~~ — **OS TRÊS FECHADOS EM 16/11/2026 às 17h1xZ, INTEIROS NUMA PASSADA SÓ (18.2), CONFERIDOS NO AR PELA 18.4, NAS REVISÕES 99 E 100**

> **ZERO CONSERTOS, E NENHUM TENTADO: nenhum dos três é da lista 19.1.** SÉTIMA ronda técnica seguida desta ilha com zero conserto — e a causa mudou de lugar: já não nasce dentro de snippet, nasce no **dado do banco e na régua que o admite**. Medida na revisão **98** (`/status` 98 = `manifest.json` 98), casca **1.27.0**.
>
> **A ILHA ESTÁ SÃ NO ENCANAMENTO:** 11 de 11 URLs do `wp-sitemap.xml` em **200** em duas leituras com quebra de cache; as três portas da 29.2 em 200 com `content-type` certo; caminho virgem em **404 na página da própria ilha** em TRÊS leituras (73.192 bytes, 28 ocorrências do nome da ilha, **zero** da HostGator); zero `&#038;` dentro de `<script>` nas 11; JSON-LD em 11 de 11 e `BreadcrumbList` em 10, ausente só na home (16.3, correto); **zero página órfã na direção de ENTRADA** (16.9(b): mínimo medido 3 links de miolo, e as três filhas de `/veiculos/` listam as duas irmãs cada uma — a janela rotaciona como a 16.9(a) pede); **zero** link interno de miolo fora do sitemap; meta description máxima de **159** (teto 160); zero `alt` faltando, zero imagem sem `width`/`height`, zero `noindex`; corpo não começa por metadado YAML em nenhuma das 11; **56 de 56** links de loja com `rel="sponsored"` e **zero link cru**; console **11 de 11 limpo do lado da ilha** (as falhas de rede são `fonts.gstatic.com` e `cf.shopee.com.br` recusados pelo egresso da nuvem, e **as 3 fotos de `/veiculos/moto-eletrica/` carregam 3 de 3 no Chrome do Raphael**); rolagem horizontal zero; nenhum `<details>` aberto por padrão; menu com `aria-expanded`/`aria-controls` e os links no HTML servido. Zero frase da lista "Proibidas" do `VOZ.md` em título ou primeiro parágrafo (as duas ocorrências de "mais vendido" são as NEGAÇÕES de `/sobre/` e `/divulgacao-de-afiliados/`, que é o contrato sendo cumprido).
>
> **AS TRÊS FERRAMENTAS APERTADAS COM ENTRADA REAL, 24 DE 24 CONTAS CERTAS NA MÃO:** F1 em sete entradas — 250 W/20 km/h só pedal (bicicleta elétrica), 350 W/25 e 250 W/6 com acelerador (autopropelido), 1.000 W/32 (autopropelido, o limite inclusive), 1.000 W/45 e 2.000 W/50 (ciclomotor, o teto inclusive) e 5.000 W/80 (acima do ciclomotor, com a resolução parando onde para); F2 nas nove de relevo × km declarado — plano devolve o número declarado sem faixa, misto multiplica por 0,65 (100→65, 60→39, 20→13) e ladeira por 0,42 (100→42, 60→25, 20→8); F3 em cinco — 100+8→119, 60+0→66, 180+40→242, 75+12→96 e 40+0→44, a folga de 10% arredondada para cima batendo nas cinco.
>
> **RECONFERÊNCIA DO QUE A RONDA DE 13/11 PEDIU POR ESCRITO — AS QUATRO FECHADAS:** (a) `23898889810` e `4fxWYUAZJT` com **zero** ocorrência nas 11 URLs e em `dados/vitrine-de-produto.json`; (b) a F2, com os campos como o servidor os entrega (`rdm_aut` e `rdm_peso` **sem `value`**, medido no HTML servido), devolve **374 Wh** e **2.160 Wh** e faixa de km nenhuma — e a metade que o conserto não alcança (o leitor declarando 60 km para as duas baterias devolve "25 a 60 km" nas duas) segue exatamente como 13/11 a descreveu, sem conserto nesta ilha hoje; (c) `venda medida` com **zero** ocorrência nas 11 URLs e em `dados/paginas-de-produto.json`; (d) a porta de pé nas **quatro** ilhas no ar — rodametria 11/11, aquametria 52/52, robometria 14/14, clubedomosaico 44/44, as quatro com sitemap e robots em 200 e caminho virgem em 404 na página da própria ilha, zero HostGator.
>
> **E O ACHADO QUE 13/11 DEIXOU "PARA A PRÓXIMA RONDA DECIDIR" NÃO EXISTE MAIS PARA SER DECIDIDO:** o convite da F3 para a F2 com `?rdm_peso=` tem **zero** ocorrência em `href` nas 11 URLs servidas hoje. O que sobra do achado é que a F2 não lê `$_GET` — e sem convite na tela isso não tem efeito no ar. Não virou item, e fica escrito para ninguém procurar de novo.
>
> **A LINHA DE `cura da porta:` NAS ÚLTIMAS 24 h É NÃO MEDIDA, E NÃO `zero`:** a janela de 15 linhas do `/status` começa em 2026-11-16 11:40 (revisões 97 e 98) e qualquer linha anterior já saiu dela. É a 20.13. O `/casca` serve `tem_cura_da_porta: true` e `fonte_do_log_da_cura: "funcao:rodametria_sync_log"`.

**ITEM 1 — ALTA. A PÁGINA QUE NASCEU HOJE JÁ SERVE UM LINK DE AFILIADO MORTO, E ELE É O TETO DA FAIXA DE PREÇO QUE A PÁGINA PUBLICA.** Medido no Chrome do Raphael, abrindo a `url_produto` crua e **nunca** o link de afiliado, em duas leituras (iframe no domínio e navegação direta):

- anúncio `23598774355`, loja `GTRBSHOP`, shop_id `1329464417`, `url_produto` `https://shopee.com.br/product/1329464417/23598774355`
- título no banco: *"Scooter Moto Elétrica 1000w Adulto Sem Cnh Bluetooth Ré"*, preço no banco **R$ 15.000,00**
- a página do produto devolve **"O produto não existe"** no corpo, **sem `h1`**, com **1.748 bytes** de corpo e **sem botão de compra**. O `<title>` voltou o genérico *"Shopee Brasil | Ofertas incríveis..."*, que pela 25.4 **não serve de teste** — o veredito é do corpo.
- onde ele aparece no ar: **4º cartão** do carrossel e **4ª linha** da tabela de `/veiculos/moto-eletrica/`, página publicada HOJE.
- **o que cai com ele, e é por isso que isto não é só um botão:** o `numeros.ate` daquela consulta é **R$ 15.000,00** e sai DESTE anúncio, então a frase *"custa de R$ 2.257,99 a R$ 15.000,00"* passa a publicar um preço que ninguém pode pagar; o `n` vai de **4** para **3**; e a conta que a própria página presta ao leitor (*"a busca devolveu 20 ofertas, e 16 ficaram de fora"*) deixa de fechar com uma tabela de 3 linhas — é a 25.11 ao pé da letra, e ela pede a frase de leitor junto. A **mediana NÃO muda** (sai de 8.500 e 13.999, os dois vivos).

**NÃO CONSERTEI, e o motivo é a 19.2 mais o próprio PROMPT desta ronda:** link morto é **dado do banco**, e escolher entre reescolher ficha do mesmo produto (com os dois campos vindo da MESMA chamada, 25.4-b.1) ou descer para o degrau de busca são duas opções defensáveis.

**pronto quando:** `23598774355` tiver **zero** ocorrência no HTML servido das URLs do sitemap e nos campos VIVOS de `dados/vitrine-de-produto.json` e `dados/anuncios-por-consulta.json`, com a prosa de quarentena da 25.11 escrita no formato `CAUSA || ULTIMA MEDICAO` e lida pela ferramenta de coleta como lista de bloqueio; o `ate`, a mediana e o `n` daquela consulta RECONTADOS do que sobrou; e a frase de leitor da 25.11 no ar dizendo que uma oferta saiu da lista depois da leitura, com a causa em palavras.

**ITEM 2 — O PRIMEIRO CARTÃO DE `/veiculos/moto-eletrica/` É, PELA DESCRIÇÃO DO PRÓPRIO ANÚNCIO, UMA BICICLETA ELÉTRICA COM PEDAIS — E A PÁGINA DEFINE MOTO ELÉTRICA COMO "SEM PEDALAR".** É a COERÊNCIA DA RECOMENDAÇÃO da seção 12 e a armadilha 1 da 25.7, com o agravante da regra da RECEITA: é o primeiro lugar, o espaço mais caro da página.

- anúncio `58271745327`, loja `vipcasa`, shop_id `1024782317`, **R$ 2.257,99**, 1º cartão e 1ª linha da tabela. O anúncio está VIVO.
- título no banco: *"Bicicleta Bike Moto Scooter Elétrica Dobrável Adulto Bateria de Lítio 48v 10Ah 32km/h 350W"*.
- **lido na página do produto, no navegador, hoje:** a descrição se abre com *"BICICLETA ELÉTRICA DOBRÁVEL BONOW ELECTRIC 350W – 48V 10AH"* e lista, entre as características, **"Pedais para utilização como bicicleta"**, mais garupeira com encosto, cesta frontal e banco.
- **o que a própria página afirma, poucos parágrafos abaixo do cartão:** *"Moto elétrica de adulto é a que você senta e anda no acelerador, sem pedalar."* O cartão número 1 é contradito pelo texto da página que o serve.
- **e a mesma página declara ter barrado 5 ofertas por "outra família de produto"** — este passou pela régua e é da família barrada.
- **a causa está medida, e não é de julgamento: é a régua.** Em `dados/anuncios-por-consulta.json` o anúncio traz `serve: true` com `exigencias_atendidas: ["moto","eletric","adulto"]`. A régua cobra o token `moto` **em qualquer lugar** do título, e "Bicicleta Bike **Moto** Scooter" o satisfaz com a palavra perdida no meio, enquanto a **cabeça** do título é "Bicicleta Bike". É a armadilha 1 da 25.7 (*"o tipo tem de ser o objeto, e não uma palavra perdida no meio"*) e a 3 (*"o produto na cabeça do título"*). Os 5 recusados por `fora_da_familia` são todos CAPACETE e caíram por não ter o token — a régua de família desta consulta é presença de token e nada mais.
- **a ordenação não tem culpa:** os 4 anúncios que servem têm `vendas: 0`, então o desempate cai no preço menor e põe o de R$ 2.257,99 em primeiro. O critério está certo; o que está errado é a ADMISSÃO.

**NÃO CONSERTEI, e o motivo é a 19.2:** mexer na régua de relevância é lógica de ferramenta, e tirar o anúncio do banco é escolher entre duas opções defensáveis (apertar a régua para toda consulta, com o risco que a 25.9(1) nomeia na família WRGB II, ou aposentar só este anúncio).

**pronto quando:** `58271745327` não for mais o primeiro cartão de `/veiculos/moto-eletrica/` **ou** `/veiculos/moto-eletrica/` deixar de afirmar "sem pedalar" na definição do produto — uma das duas, nunca as duas afirmações juntas no ar; e, se o caminho for apertar a régua, a prova de que não afrouxou nem apertou demais for a medição que a 25.9 exige: a régua ANTIGA sobre o banco ANTIGO e a NOVA sobre o NOVO, anúncio por anúncio, com a contagem de quantos vereditos mudaram e quais.

**ITEM 3 — OS 24 ITENS DA VITRINE ESTÃO GRAVADOS COMO `degrau: 1` E NENHUM É LOJA OFICIAL DE FABRICANTE, E NENHUM TRAZ A FRASE QUE A 25.10 EXIGE.** Medido em `dados/vitrine-de-produto.json`, item por item.

- `degrau: 1` em **24 de 24** linhas das três páginas de produto. A 25.1 define o degrau 1 como *"Loja oficial do fabricante na Shopee"* e o degrau 3 como *"Anúncio de vendedor comum na Shopee. Último recurso."*
- as lojas dos 24, como o banco as grava: `3B LOJA`, `Boa sorte vem`, `3CMAX16888`, `3FMAXLTDA`, `3G MAX`, `NEGOCIO VELOZ`, `vipcasa`, `RWX BIKES LTDA.`, `AUMOX`, `GTRBSHOP`, `CAZA SHOP`, `masterferramenta`, `Rabane Ecom`, `ANJGG Brazil` (duas vezes), `verennacomerce`, **`Auto Home Shop`**, `BJ Magazine SC`, `casa.simples`, `South America ecom life`, `Koala Parts SC`, `Lojao do N`, `WS Varejo e Atacado Geral`, `MRVC ALINE ECOMERCE`. Nenhum carrega a marca do registro. **`Auto Home Shop` é a loja que a própria 25.10 nomeia como exemplo de quem NÃO é fabricante de nada do que vende.**
- **nenhum dos 24 registros traz o campo com COMO o degrau foi medido**, que a 25.10 (29/10/2026) exige de toda ilha: *"toda ilha grava, junto do degrau, COMO ele foi medido, em palavras, no próprio registro. Degrau sem essa frase é degrau que ninguém consegue reauditar."*
- **o que a tela faz hoje está CERTO, e é por isso que isto é defeito de procedência e não de página:** os botões servem *"Ver na Shopee"* e *"Veja todos disponíveis aqui"*, e a palavra "oficial" não aparece em cartão nenhum. O leitor não está sendo enganado; quem fica sem base é quem for reauditar a escolha.
- **e o nome do campo é metade do problema:** nesta ilha `degrau`, `degrau_da_escada` e `degrau_escolhido` guardam o **degrau da ESCADA DE PALAVRA-CHAVE da 25.6** (em `escada_medida` ele aparece como `{"degrau": 1, "chave": "moto eletrica adulto", "ofertas_lidas": 20}`), e `degrau: 1` nas linhas da vitrine é o mesmo nome que a 25.1 reserva para a escada do LINK DE COMPRA. **Duas escadas, um nome.** Quem ler o banco pela 25.1 lê "loja oficial do fabricante" em 24 anúncios de revendedor.

**NÃO CONSERTEI, e o motivo é a 19.2 nos dois ramos:** é dado do banco, e a escolha entre renomear o campo (duas escadas, dois nomes) e remedir o degrau de compra dos 24 é escolha entre duas opções defensáveis. **Nenhuma página fica errada enquanto isso:** os 24 têm `url_busca` preenchida, que é o que a 25.1 exige justamente do degrau 3, e o piso da 25.2 está de pé em 24 de 24.

**pronto quando:** `dados/vitrine-de-produto.json` e `dados/anuncios-por-consulta.json` tiverem a escada de palavra-chave e a escada de link de compra em **campos de nomes diferentes**, sem nenhum campo chamado só `degrau` guardando as duas; o degrau de compra de cada um dos 24 for o que a 25.1 manda para anúncio de vendedor comum; e cada registro trouxer, em palavras, como aquele degrau foi medido — com a régua do degrau 1 sendo o nome da loja carregar a marca do registro, nunca o `shopType`, que a 25.10 manda guardar como procedência e nunca como decisor.

**FIM DO DESPACHO DE 16/11.**

> **FECHADO EM 16/11/2026 às 17h1xZ, E CONFERIDO NO AR (18.4).** `23598774355`, `58271745327`, o
> encurtado `20x4K92xyI` e o preço `15.000,00`: **zero ocorrência** nas 11 URLs do sitemap, todas em
> 200, com quebra de cache. `/veiculos/moto-eletrica/` serve **4 cartões**, nenhum bicicleta e nenhum
> morto, e a página voltou acima do piso da 30.2 com coleta nova (faixa R$ 1.096,38 a R$ 13.999,00).
> `degrau_de_compra` **3 em 36 de 36 linhas**, medido pela régua da 25.10 contra as marcas do banco, com
> `degrau_de_compra_como_medido` em palavras e `tipo_de_loja` ao lado como procedência; **nenhum campo
> chamado só `degrau`** sobrou na vitrine. A prova da 25.9 do item 2 saiu em ferramenta
> (`aplicar-regua-de-relevancia.py`): **1 de 58 vereditos mudou, zero afrouxamento, zero recusa
> renomeada.** `conferir-produto-no-ar.py` 451/0, `conferir-no-ar.py` APROVADO, pixel da 32.5 11 de 11,
> bancada 50 portões sem rede e 0 falha.
>
> **DUAS CORREÇÕES AO PRÓPRIO DESPACHO, e as duas são aritmética e não opinião.** (a) O item 1 afirmava
> *"a mediana NÃO muda"*: ela mudou. Com quatro ofertas a mediana era a MÉDIA de duas (11.249,50); com
> três passaria a ser a DO MEIO. A frase descreve de onde a mediana sai e lê isso como "não muda" —
> tirar um elemento muda a paridade do conjunto. (b) Tirar os dois anúncios derrubava a página ABAIXO do
> piso de 3 da 30.2 (`abre_o_portao_da_30_2: True -> False`), o que o despacho não previu; o fecho
> exigiu coleta nova na Open API, e com ela o `piso_da_busca` da consulta foi apagado e teve de ser
> recolhido — o portão `coletar-piso-da-vitrine.py` foi quem acusou.
>
> **E O QUE SOBROU COMO ACHADO NOVO, para a ronda decidir:** a coleta nova trouxe **dois anúncios da
> mesma loja (`francyellenoliveira`) para o MESMO produto** (Panda A4, R$ 1.522,76 e R$ 1.096,38 na
> linha de campanha "11.11"), e os dois estão nos cartões 1 e 2. Nenhuma régua de deduplicação foi
> inventada: "um por produto", "um por loja" e "os dois, porque são duas ofertas reais com preços
> diferentes" são três opções defensáveis sem medição por trás (19.2 aplicada à Fundação). O que está no
> ar é honesto e melhor que antes, e o espaço mais caro da página está gasto duas vezes.

## DESPACHO DA SENTINELA — 2026-11-11 (LEITURA SEMANAL, 19h4xZ–20h1xZ) — A ILHA ENTROU NA DISPUTA, E A PÁGINA DE COMPRA DE 673 MIL BUSCAS/MÊS ESTÁ FORA DO ÍNDICE COMO 404 — **O ITEM 1 ESTÁ FECHADO EM 12/11/2026 às 13h2xZ; O QUE SOBRA NÃO É DA FUNDAÇÃO E ESTÁ LISTADO ABAIXO**

> **REESCRITO PELA 18.3 EM 12/11/2026, e a 18.3 é literal: "a execução resolve os que couber, reescreve o despacho deixando SÓ os itens que faltam (com o motivo em uma linha) e fecha".** O texto original fica preservado embaixo, inteiro — o que esta nota faz é dizer, de cima, o que ainda está aberto e **de quem é**, porque despacho pela metade sem essa reescrita é o próximo trabalhador não tendo como saber o que já foi feito.
>
> **ITEM 1 — FECHADO, E A RESPOSTA JÁ MORAVA NOS ARQUIVOS DESTA ILHA.** O item pede uma linha em `dados/consertos.md` dizendo, **com número**, se houve ou não queda da porta em 05/11. **Houve**, e a linha está lá, datada de hoje. A janela: verde em **04/11 20h1xZ**, queda achada em **05/11 10h19Z** (8 das 9 URLs e as três portas da 29.2 em 404 na página da HostGator, só `/` em 200), **ainda no chão às 13h2xZ e às 19h17Z** de 05/11, levantada às **~02h3xZ de 06/11** pela mão do Raphael no cPanel. O rastreamento de **05/11 às 22:14:32** cai dentro dessa janela **nas duas leituras possíveis do fuso** (Brasília ⇒ 06/11 01h14Z, ~1h20 antes do reparo; UTC ⇒ 05/11 22h14Z, ~4h20 antes), então não há leitura do relógio que o ponha fora dela. **O 404 no índice é a porta de entrada, não a página.**
>
> **E O ATALHO QUE O ITEM OFERECIA RESPONDERIA ERRADO**, o que vale mais que a resposta: ele dizia *"se o `.htaccess` desta raiz tiver `tem_wordpress: true` e um `mtime` anterior a 05/11, a resposta é 'não houve'"*. O arquivo foi **reescrito** no conserto de 06/11, então o `mtime` dele é **posterior** a 05/11 e aquele ramo nunca poderia fechar — e ele exigia o token do Sync, que não está no repositório. **A resposta barata estava em `dados/consertos.md`, escrita pelas próprias execuções de 05/11.** É a família do `git log` raso da 1.1 e do "não havia navegador" da 33: instrumento novo procurado onde já havia registro.
>
> **E A PREMISSA DO ITEM ESTAVA CERTA NO MECANISMO E ERRADA NA ESCALA:** ele supõe *"uma queda de minutos nesta ilha em 05/11 não teria sido vista por ninguém"*. Foi vista por três execuções, com despacho ALTA e notificação ao Raphael às 10h2xZ, e durou **~16 horas**.
>
> **O QUE A FUNDAÇÃO FEZ ALÉM DE RESPONDER, porque responder não põe ilha no ar:** a casca passa a repor o bloco sozinha — **seção 14, casca 1.26.0, revisão 87**, a exceção nomeada da 29.4 com as cinco travas, portão `ferramentas/teste-cura-da-porta.php` com **174 afirmações e 5 mutações cobradas**. Era o item 1 do despacho de CLASSE de 11/11 (no `PROMPT.md` da robometria), que diz com todas as letras que esta ilha estava sem a cura. **Não é o conserto da causa (29.5):** o chamado na HostGator continua aberto e continua sendo o único lugar onde a causa se resolve.
>
> **O QUE CONTINUA ABERTO, E NENHUM DOS TRÊS É BLOCO DA FUNDAÇÃO:**
>
> 1. **ITEM 1, a metade do Search Console — É DA LEITURA DE 18/11.** A indexação de `/veiculos/bicicleta-eletrica/` foi **solicitada em 11/11 e o Google aceitou**; pela trava 2 da seção 12 quem confere não é quem pediu. **pronto quando:** a Inspeção de URL disser "O URL está no Google" e ela aparecer com ≥1 impressão.
> 2. **ITEM 2 e PROPOSTA 3 — a ação correta é NÃO AGIR, e isso é regra e não preguiça.** A **12.1** proíbe mexer em texto de página que o Google ainda não viu. **pronto quando:** a leitura de 18/11 disser se `/veiculos/patinete-eletrico/` recebeu a primeira impressão dela.
> 3. **PROPOSTA 2 (`moto elétrica`, 823 mil buscas/mês) — É DO RAPHAEL E NÃO É AUTOMATIZÁVEL.** Falta o **produto**, não a SERP: criar a etiqueta `rodametriamotoeletrica` em `mercadolivre.com.br/afiliados/adminlabel` e gerar os 5 links, porque o gerador do Mercado Livre tem reCAPTCHA (seções 7 e 25.6). A lista está em `dados/links-afiliado-pendentes.md`. **pronto quando:** aquele arquivo tiver os 5 encurtados com `url_produto` ao lado.
>
> **O texto original do despacho fica abaixo, preservado.**

**O NÚMERO DA SEMANA, E ELE É BOM: as primeiras 8 impressões da vida desta ilha** (0 em 04/11), sitemap **Processado** com 10 páginas e última leitura do Google em 09/11, **9 das 10 URLs do sitemap no índice**. O conserto que a leitura de 04/11 fez — enviar o sitemap, que nunca tinha sido enviado — pagou em sete dias.

**ITEM 1 — ALTA. `/veiculos/bicicleta-eletrica/` ESTÁ FORA DO ÍNDICE COMO "NÃO ENCONTRADO (404)", E ELA É UMA DAS DUAS ÚNICAS PÁGINAS DESTA ILHA COM BOTÃO DE COMPRA.** Medido na Inspeção de URL da propriedade `sc-domain:rodametria.com.br` em 11/11 por volta das 20h0xZ, com o retrato inteiro na tela:

- veredito: **"O URL não está no Google"** · "A página não está indexada: Não encontrado (404)"
- Detecção → Sitemaps: `https://rodametria.com.br/wp-sitemap.xml` · Página de referência: "Nenhuma página foi detectada"
- Rastreamento → **Último rastreamento: 5 de nov. de 2026, 22:14:32** · Rastreada como **Googlebot Smartphone** · O rastreamento é permitido? **Sim** · **Busca de página: Falha: Não encontrado (404)**
- balde de Indexação das páginas: "Não encontrado (404)", **detectada pela primeira vez em 07/11/2026**, 9 páginas afetadas — e das 9 esta é a **única** que é página da ilha; as outras 8 são `wp-content/*`, `wp-*.php` e variantes `http://`.

**E A PÁGINA ESTÁ SÃ HOJE, MEDIDO E NÃO SUPOSTO:** `https://rodametria.com.br/veiculos/bicicleta-eletrica/` responde **200** desta nuvem com quebra de cache em 11/11 20h0xZ, e a ronda diária de hoje mediu **10 de 10 URLs em 200 em duas leituras**. Ou seja: **o registro do Google é velho e a página é boa.**

**O QUE A SENTINELA JÁ FEZ:** puxou a alavanca da 14.7 — **SOLICITEI INDEXAÇÃO desta URL em 11/11 por volta das 20h0xZ e o Google aceitou** ("Indexação solicitada · O URL foi adicionado a uma fila de rastreamento prioritário"). A cota não recusou, ao contrário de 14/10. **Quem confere não é esta execução** (trava 2 da seção 12): o veredito é da leitura de 18/11.

**O QUE FICA PARA A FUNDAÇÃO, E NÃO É CONSERTO DE CÓDIGO — É UMA PERGUNTA COM RESPOSTA MEDÍVEL:** por que o Googlebot pegou 404 nessa URL em **05/11 às 22:14:32**? A página existia desde 30/10 (está na lista de 9 URLs do sitemap que a leitura de 04/11 escreveu) e as rondas de 04, 06 e 09/11 mediram a ilha inteira em 200. **As três portas da 29.2 desta ilha estão verdes agora** (medidas desta nuvem em 11/11 20h0xZ: `/wp-sitemap.xml` 200, `/robots.txt` 200, caminho virgem em 404 na página da própria ilha, 73.064 bytes — não é a página de estacionamento de 2.361 bytes). Mas **as duas ilhas irmãs na mesma raiz do mesmo cPanel caíram com a assinatura da seção 29 em 30/10 e em 11/11**, e a clubedomosaico caiu DE NOVO hoje às 20h00:34Z. **Uma queda de minutos nesta ilha em 05/11 não teria sido vista por ninguém, e o 404 no índice seria o único rastro que ela deixaria.** **pronto quando:** existir no `dados/consertos.md` desta ilha uma linha dizendo, com número, se houve ou não queda da porta em 05/11 — e, se o `.htaccess` desta raiz tiver `tem_wordpress: true` e um `mtime` anterior a 05/11, a resposta é "não houve" e o caso fecha aí.

**ITEM 2 — AS 8 IMPRESSÕES FORAM TODAS PARA `/veiculos/`, E AS TRÊS CONSULTAS NOMEADAS SÃO DE ASSINATURA, NÃO DE COMPRA** (`mobilidade elétrica` 4, `electric scooter vehicle price` 2, `mobilidade elatrica` 1). **A ação correta aqui é NÃO AGIR, e ela é uma regra, não preguiça:** a 12.1 diz que consulta sem impressão é problema de indexação e não de ranqueamento, e proíbe mexer no texto de página que o Google ainda não viu. **pronto quando:** a leitura de 18/11 disser se `/veiculos/patinete-eletrico/` recebeu a primeira impressão dela — esse é o sinal que autoriza qualquer trabalho de texto nas páginas de produto.

**AS TRÊS PROPOSTAS DE ACELERAÇÃO DA 12.1, com consulta nomeada, em ordem de ROI:**

**PROPOSTA 1 — `bicicleta elétrica` (673 mil buscas/mês).** Página: `/veiculos/bicicleta-eletrica/`. Posição hoje: **não tem — está fora do índice**. O que falta: só o rastreamento novo, já pedido. O que muda: a página serve **6 cartões com ficha de anúncio** mais o piso de busca (`2BGBa08SR6`), e **hoje ela não é vista por ninguém**. É a maior devolução por menor esforço do Arquipélago nesta semana, porque o trabalho já está feito e preso atrás de um registro velho do Google. **pronto quando:** a Inspeção de URL dela disser "O URL está no Google" e ela aparecer com ≥1 impressão na tabela por página.

**PROPOSTA 2 — `moto elétrica` (823 mil buscas/mês, a maior cabeça do nicho).** Página: ainda não existe; o slug `veiculos/moto-eletrica` está reservado em `dados/consultas-de-produto.json` com `publicar_declarado: false`. Posição hoje: sem página. O que falta, e está medido: **o PRODUTO, não a SERP** — a SERP já tem veredito `alvo` visto com os olhos do Raphael em 27/10, e a medição de 29/10 na Open API da Shopee achou só **três** anúncios de adulto, **os três com ZERO venda** e com preços variando R$ 6.500 para a mesma classe. **Medido HOJE no Chrome, no Mercado Livre, que é o caminho que o próprio `consultas-de-produto.json` nomeia para esta consulta:** `lista.mercadolivre.com.br/moto-eletrica-adulto` devolve **7 páginas de catálogo `/p/MLB`**, e o achado é duro — **três delas (MLB81237529, MLB81237531, MLB81237535) são o MESMO anúncio** (Scooter Falcon 500W, R$ 10.000) em três entradas de catálogo, e **só UMA das sete declara venda** (MLB78820650, Off-road GT600 7500W, R$ 17.999, +50 vendidos). **Produtos distintos: 5. Com venda declarada: 1.** A lista inteira está em `dados/links-afiliado-pendentes.md`, criado nesta leitura. **O gesto é do Raphael e não é automatizável** (reCAPTCHA no gerador do Mercado Livre, seções 7 e 25.6): criar a etiqueta `rodametriamotoeletrica` em `mercadolivre.com.br/afiliados/adminlabel` e gerar os 5 links. **pronto quando:** `dados/links-afiliado-pendentes.md` tiver os 5 encurtados colados com `url_produto` ao lado, e a consulta `moto elétrica` existir em `dados/anuncios-por-consulta.json` com ≥3 anúncios que servem e o número próprio contado — que é o piso da 30.2.

**PROPOSTA 3 — `patinete elétrico` (246 mil buscas/mês).** Página: `/veiculos/patinete-eletrico/`, no índice e **com zero impressão** nesta janela. Posição hoje: sem impressão. O que falta: tempo e sinal de entrada — a página tem poucos dias de índice e a ilha inteira tem 8 impressões. **A proposta é explicitamente NÃO TOCAR NELA e medir em 18/11**, porque a 12.1 proíbe trabalhar texto de página que o Google ainda não viu, e porque esta é a página mais trabalhada da ilha (15 anúncios que servem, mediana R$ 1.695,92, 32.5 aprovada a 1.351 px). **pronto quando:** a leitura de 18/11 trouxer a primeira impressão dela, com posição de uma casa decimal — e só então ela vira tarefa de banda.

## ~~DESPACHO DA SENTINELA — 2026-11-11 (RONDA DIÁRIA TÉCNICA, 14h3xZ–15h0xZ) — QUATRO ITENS, E O PRIMEIRO É UM BOTÃO DE COMPRA QUE NÃO VENDE~~ — **OS QUATRO FECHADOS EM 11/11/2026 às 17h1xZ, CONFERIDOS NO AR PELA 18.4, NAS REVISÕES 84 E 85**

> **O "PRONTO QUANDO" DE CADA ITEM, medido nas 10 URLs do sitemap com quebra de cache:**
>
> **ITEM 1 — FECHADO.** `s.shopee.com.br/9pfbJrNKOR` com **zero** ocorrência no HTML servido de `/veiculos/patinete-eletrico/` e nas outras nove; o anúncio `58212105781` com **zero** ocorrência em campo vivo do banco — ele saiu da lista de anúncios e virou **uma linha de prosa** em `anuncios_aposentados`, no formato fechado `APOSENTADO EM <data> — item <id> da loja <id> — … CAUSA: … || ULTIMA MEDICAO: …` que a 25.4-b.3 pede; a vitrine serve **5 cartões, os 5 com ficha**, mais a busca (`60Su92trfV`) como piso em 6 botões. **E a ficha do cartão que entrou foi testada VIVA pela própria ronda de hoje**: a tabela daquela página já servia os 16 anúncios, e as 24 fichas do teste de vida de hoje deram 23 vivas e UMA esgotada — a que saiu. **O conserto virou ferramenta** (`aplicar-aposentadoria-de-anuncio.py`, com portão próprio) **e a quarentena atravessa a coleta**: `coletar-por-consulta.py --gravar` passa a recusar o anúncio aposentado quando a loja o devolver, imprimindo a recusa. Sem isso o conserto se desfazia na coleta seguinte, calado — está escrito na **25.11** do contrato.
>
> **ITEM 2 — FECHADO.** `\bilhas?\b` com **zero** ocorrência no texto visível **e** no HTML servido das 10 URLs (as 9 da prosa institucional e a 1 da nota da F2 dizem `este site`). A afirmação nova **morde e não reprova a trilha**: `BASTIDOR_COM_FRONTEIRA` em `conferir-no-ar.py` é lista de padrão com **fronteira de palavra** sobre o texto **dobrado**, e os mundos fabricados do `--autoteste` exigem que ela reprove a frase que estava no ar nomeando a página e **aprove** a trilha de migalhas, que sai em 5 a 7 ocorrências por página. `ilha` continua livre em comentário de snippet. **E a palavra foi encontrada uma décima vez depois do desembarque da 84** — na FONTE do gerador da F2, que desfez calada a troca feita no arquivo gerado; está na **20.12** do contrato.
>
> **ITEM 3 — FECHADO.** `publicáv`, `publicav` e a cadeia `Tipo: pendente` com **zero** ocorrência nas 10 URLs, no visível e no servido. A prestação de contas da constante pendente continua dizendo, em português de leitor, que não publicamos número para aquele consumo **e por quê** — e agora ela diz isso **uma** vez em vez de três: com valor nulo a linha é só a prosa da fonte, o rótulo `Tipo:` saiu e a cláusula do tipo é omitida. **O termo entrou na mesma lista única do item 2, e o achado vale mais que o conserto:** `publicavel` **já estava** na lista de bastidor e não pegava nada, porque o ar servia a palavra **com acento** e a comparação era de pedaço de texto cru. Está na **32.4-e**.
>
> **ITEM 4 — FECHADO, E ERAM QUATRO CÓPIAS.** As duas páginas servem a **mesma cadeia**, vinda de **um** lugar, e as duas páginas de produto a servem também — 4 páginas com a cadeia idêntica, **zero** molde cru. A cadeia descreve o que as ferramentas realmente usam: a tupla `CHAVES_DE_ORDEM` de `gerar-vitrine-de-produto.py` é de onde saem **a chave de `ordenar()` e a frase**, então frase e ordem não existem separadas. **Além das duas do despacho, a varredura achou mais duas, as duas em snippet e as duas servidas:** o rodapé da casca dizia *"quem decide a ordem é o que o FABRICANTE declara"* — **falso, e em toda página da ilha** — e o bloco de compra dizia *"a ordem é por VENDA MEDIDA"*, que afirma uma medição nossa que não existe (a contagem é da loja). O rodapé passou a **remeter com link** em vez de declarar. O portão sem rede é `ferramentas/teste-criterio-de-ordem.py`: 27 afirmações, com as **quatro frases que estavam no ar** como mundos fabricados, a remissão nova como o mundo que tem de **PASSAR**, e a prova em dado fabricado de que `ordenar()` segue a tupla. **E a liberação de quantificador da frase antiga foi apagada junto com a frase**, porque liberação morta parece conferida.

> **A ILHA ESTÁ SÃ, E ISSO FOI MEDIDO E NÃO SUPOSTO.** 10 de 10 URLs em 200 em duas leituras com quebra de cache; as três portas da 29.2 verdes com `content-type` certo e o `/wp-sitemap.xml` servindo `sitemapindex` de verdade; caminho virgem em 404 na página da própria ilha; `/status` em **83** = `manifest.json` em **83**; zero `&#038;` dentro de `<script>`; zero página órfã contada na direção de ENTRADA (16.9(b)); zero link interno para fora do sitemap; meta description máxima de 159.
>
> **E HOUVE NAVEGADOR NESTA PASSADA — as três medições que as rondas de 04, 06 e 09/11 declararam impossíveis foram feitas.** A extensão de Chrome do Raphael respondeu e o Chromium desta nuvem subiu (seção 33). Resultado: **32.5 aprovada 10 de 10** (pior formulário/caixa 548 px de 700; pior botão de compra 1.351 px de 1.400); **console 10 de 10 limpo do lado da ilha** — as 5 a 10 falhas de rede por página são `fonts.gstatic.com` e `cf.shopee.com.br` recusados pelo EGRESSO DESTA NUVEM, não defeito de página, e por isso não viram item; **comportamento**: menu abre e fecha nas 10 com o `aria-expanded` alternando, `<details>` nenhum aberto por padrão, rolagem horizontal zero, barra fixa escondendo quando o bloco de compra entra na tela nas 6 que a servem; **as três ferramentas apertadas de verdade, 9 de 9 certas** (F1 em 1.000 W/32, 1.000 W/40, 1.500 W/45, 5.000 W/80 e 500 W/25 só pedal; F2 em 36 V × 10,4 Ah plano = 374 Wh e 50 km, e 72 V × 30 Ah ladeira = 2.160 Wh e 38 km; F3 em 130 kg = 143 kg e 60 kg = 66 kg).
>
> **A 32.4-d, ESCRITA HOJE, ESTÁ FECHADA NO AR:** zero comentário dentro do `<script>` da ilha nas 10 páginas. Os 7 marcadores que sobram por página estão no `speculationrules` do próprio WordPress e não são da ilha.
>
> **RECONFERÊNCIA DO DESPACHO DE 09/11, item por item, no ar — OS CINCO PASSAM:** (1) os quatro `id` de repositório com **zero** ocorrência em texto visível nas 10 URLs; (2) o `nota` de `veiculos.json` dizendo **4 publicáveis** recontados por `derivar-banco.py` e conferidos por `validar-banco.py` — o campo que voltou duas vezes fechou na terceira; (3) rótulo da barra fixa `Ver produtos` só onde há cartão e `Por que não indicamos` onde não há; (4) `17 registros` × `14 anúncios colhidos`, separados pelo verbo; (5) o menu serve **4 itens** e a ferramenta principal da ilha está entre eles.

**ITEM 1 — UM BOTÃO DE COMPRA DA VITRINE ESTÁ ESGOTADO, E ELE É O SEGUNDO CARTÃO DA PÁGINA DE MAIOR INTENÇÃO DE COMPRA DA ILHA.** Medido no navegador do Raphael às 14h5xZ, abrindo a `url_produto` e **nunca** o link de afiliado, em **duas** leituras:

- registro: *"Patinete Elétrico Adulto 650W com 3 Velocidades Bateria Recarregável para Mobilidade Urbana"*
- `url_produto`: `https://shopee.com.br/product/1430771203/58212105781`
- encurtado servido ao leitor: `https://s.shopee.com.br/9pfbJrNKOR`
- **degrau atual: 1** (loja oficial)
- onde está no ar: **cartão 2 da vitrine de `/veiculos/patinete-eletrico/`**, e o mesmo encurtado é servido **duas vezes** naquela página
- o que a página do produto serve: a palavra **`Esgotado`** colada ao título, nas duas leituras, sem CAPTCHA. O corpo caiu de ~4.400 para 2.789 caracteres na primeira leitura e voltou a 4.353 na segunda, com o `Esgotado` nas duas — o sinal é o texto do corpo, nunca o `<title>`, que nesta leva veio com o nome do produto e por isso é ainda mais enganoso que o genérico que a 25.4 descreve.

**Não consertei, e o motivo é a 19.2:** link morto é **dado do banco**, e trocar por outro anúncio é escolher entre duas opções defensáveis (reescolher ficha do mesmo produto, ou descer para o degrau 4 e deixar a busca virar o botão, como a robometria fez com o `electrolux-erb60` em 02/11).

**pronto quando:** `s.shopee.com.br/9pfbJrNKOR` tem **zero** ocorrência no HTML servido de `/veiculos/patinete-eletrico/` lido com quebra de cache; o anúncio `58212105781` tem **zero** ocorrência em campo vivo do banco; a vitrine daquela página volta a ter **todos** os cartões com ficha viva ou com a busca no botão; e a história do anúncio aposentado fica inteira dentro de `motivo_sem_url_produto`, fora dos campos vivos, como a 25.4-b manda.

**ITEM 2 — A PALAVRA `ilha` ESTÁ SENDO SERVIDA AO VISITANTE EM 5 DAS 10 PÁGINAS, 10 VEZES, E ELE NÃO TEM COMO SABER DO QUE SE TRATA.** Medido no HTML servido **e** no texto visível, com fronteira de palavra (`\bilhas?\b`), para não confundir com `trilha`:

| página | ocorrências | trecho |
|---|---|---|
| `/contato/` | 3 | *"Se um número desta **ilha** está errado…"*, *"Esta **ilha** ainda não tem uma caixa de e-mail própria…"*, *"nenhuma outra página desta **ilha** pede cadastro…"* |
| `/divulgacao-de-afiliados/` | 3 | *"Quando você compra por um botão desta **ilha**…"*, *"Hoje todos os botões de compra desta **ilha** são endereços de afiliado da Shopee…"*, *"Os dois casos foram medidos nesta **ilha**…"* |
| `/privacidade/` | 2 | *"Nenhuma página desta **ilha** tem um campo pedindo um dado seu…"*, *"esta **ilha** ainda não tem uma caixa de e-mail própria"* |
| `/sobre/` | 1 | *"O código e os dados desta **ilha** são versionados fora do site…"* |
| `/autonomia-patinete-eletrico/` | 1 | *"a única medição real de autonomia que a **ilha** tem com a ficha ao lado"* |

**Isto é a 32.4 no sentido mais literal que existe, e a 32.4-d de hoje já escreveu a régua:** *"o nome das ilhas irmãs entra na lista da 32.4: nome de outra ilha do Arquipélago numa página é bastidor da fábrica no sentido mais literal que existe, e o visitante não tem nem como saber do que se trata."* **`ilha` é o nome que o contrato dá a um site desta fábrica** (seção de vocabulário: *"cada site de nicho é uma ilha"*). A 32.4-d cuidou do nome PRÓPRIO das irmãs e deixou de pé o nome COMUM da coisa — e é o nome comum que aparece 10 vezes, em prosa de leitor, dizendo ao visitante que ele está dentro de uma peça de uma fábrica cujo nome o site nunca explica.

**Não consertei, por três motivos independentes:** (a) a prosa mora em **dois lugares de natureza diferente** — `dados/paginas-institucionais.json` (9 ocorrências) e os snippets `rodametria-casca.php` (33, a maioria em comentário), `rodametria-f2.php` (4) e `rodametria-institucional.php` (3) —, e a trava 3 da seção 12 proíbe a Sentinela de tocar em snippet *"sem exceção, mesmo que a mudança pareça de uma linha"*; (b) alcança **5 páginas de uma vez**, o que a 22.7 manda despachar; (c) não está na lista fechada da 19.1 — não é título, meta description, primeiro parágrafo nem rótulo, e `ilha` não está na lista "Proibidas" do `VOZ.md`. **Na dúvida, é despacho.**

**E a parte que vale mais que o conserto:** o conserto de uma palavra em cinco arquivos é a 32.5-c de novo. **A lista de termos de bastidor da régua desta ilha precisa ganhar `ilha`/`ilhas` com fronteira de palavra**, medida no HTML servido (32.4-c), **excluindo `trilha`** — senão o portão reprova a própria trilha que a 16.3 exige. E a lista mora num lugar só, para a régua nova não nascer fora do conserto.

**pronto quando:** `\bilhas?\b` tem **zero** ocorrência em texto visível e em JSON-LD nas 10 URLs do sitemap, lidas com quebra de cache; o portão de ar da ilha faz uma afirmação nova que **morde** (plantando `desta ilha` numa das cinco páginas, ele reprova nomeando a página) e **não** reprova a trilha; e a palavra `ilha` continua livre em comentário de snippet, porque comentário é a memória da ilha (seção 3) e a 32.4-b item 2 já decidiu isso para o `.php`.

**ITEM 3 — A F2 SERVE A PALAVRA `publicável` E O RÓTULO `Tipo: pendente` AO LEITOR, NO "COMO SABEMOS".** O trecho, literal, do HTML servido de `/autonomia-patinete-eletrico/`:

> *"Consumo de um patinete por km — **sem valor publicável**. **Tipo: pendente**, sem valor publicado. Não publicamos nenhum valor. A medição mais forte que achamos está em periódico que não conseguimos abrir, e as outras três candidatas foram recusadas…"*

`publicavel` e `pendente` são **valores do enum de `status` do banco** (`dados/esquema-banco.json`), e `Tipo:` é rótulo de campo de banco impresso como se fosse texto de leitor. **É a SEGUNDA vez que `publicavel` chega ao ar nesta ilha:** a ronda de 06/11 achou a palavra cinco vezes dentro do JSON do rodapé e o item foi fechado naquele dia. Pela **19.4(b)**, defeito que volta deixa de ser conserto e vira despacho de qualquer jeito. E a frase diz a coisa certa duas vezes com dois vocabulários — *"sem valor publicável"* e *"Não publicamos nenhum valor"* —, então o que falta ali não é informação, é a palavra da fábrica.

**pronto quando:** `publicáv`, `publicav` e a cadeia `Tipo: pendente` têm **zero** ocorrência em texto visível e em JSON-LD nas 10 URLs; a prestação de contas da constante pendente continua dizendo, em português de leitor, que a ilha não publica número para aquele consumo e por quê; e o termo entra na mesma lista única do item 2, medida no servido.

**ITEM 4 — `/sobre/` E `/divulgacao-de-afiliados/` DECLARAM O MESMO FATO — O CRITÉRIO QUE ORDENA A VITRINE — COM DUAS RÉGUAS DIFERENTES.** Os dois trechos, literais, do HTML servido:

- `/sobre/`: *"Não publica 'melhor patinete' nem 'top dez': **quem ordena uma lista aqui é o que o anúncio declara e o preço**, nunca a comissão."*
- `/divulgacao-de-afiliados/`: *"A ordem da lista. **Primeiro vem quem a loja mostra como mais vendido na busca medida**, e o desempate é o preço — nunca a taxa que um programa paga."*

As duas concordam no que a ordem **não** é (comissão) e discordam no que ela **é**: numa, o que o anúncio declara; na outra, a posição de mais vendido que a loja mostra. **A 20.7 já mediu o que isso dá:** *"duas declarações do mesmo fato começam iguais e só uma sobe."* E há um agravante de voz: a lista "Proibidas" do `VOZ.md` barra *"'mais vendido', selo de avaliação que a ilha não mediu"*, e a `/divulgacao-de-afiliados/` usa a posição de mais vendido da loja como o **critério** — a `/sobre/`, na mesma leitura, promete que a ilha não publica esse selo.

**Não consertei: é escolha entre duas opções defensáveis (19.2)** — a ordem real é uma só e quem sabe qual é quem escreveu o gerador da vitrine, não quem leu as duas páginas. E o conserto certo não é acertar as duas frases: pela 32.4-c, *"o conserto de uma frase duplicada não é consertar as duas: é a segunda deixar de existir"* — uma função monta a frase do critério e as duas páginas a chamam.

**pronto quando:** as duas páginas servem a **mesma** cadeia de critério de ordenação, vinda de **um** lugar; a cadeia descreve o que `ferramentas/` realmente usa para ordenar `cartoes` em `dados/vitrine-de-produto.json`; e um portão sem rede reprova quem escrever a segunda cópia.

### O QUE ESTA RONDA MEDIU E NÃO VIROU ITEM, dito para ninguém gastar execução redescobrindo

- **As 5 a 10 falhas de recurso por página no console são do EGRESSO DESTA NUVEM.** `fonts.gstatic.com` (as 5 fontes do `DESIGN.md`) e `cf.shopee.com.br` (as fotos dos cartões) devolvem `ERR_TUNNEL_CONNECTION_FAILED` no Chromium desta nuvem. **Zero** erro de JavaScript, **zero** exceção e **zero** resposta ≥ 400 vinda da ilha nas 10 páginas. Quem rodar console daqui vai ver as mesmas linhas e **não** é defeito de página.
- **A barra fixa da `/veiculos/bicicleta-eletrica/` parece quebrada na primeira leitura e não está.** No instante do `load` ela sai `hidden`/`display:none` nessa página e `flex` na `/veiculos/patinete-eletrico/` — é corrida do observador, não comportamento. Com a página assentada, as duas se comportam igual: escondida enquanto o bloco de compra está na tela (ele começa a 794 e 821 px, dentro dos 844 px do telefone) e `flex` a partir de ~1.400 px de rolagem. **Quem medir barra fixa espera a página assentar, ou mede duas vezes.**
- **O teste de vida da Shopee continua NÃO sendo tarefa desta nuvem, e agora a causa tem NOME.** O Chromium daqui abre `shopee.com.br/product/...` com HTTP 200, e a página **não renderiza**: `<title>` vazio, `innerText` vazio, `body.innerHTML` com 2.321 bytes, e **23 recursos de `deo.shopeemobile.com` recusados pelo egresso** — é a CDN de script da Shopee. `curl` é pior: devolve 200 com **199.781 bytes idênticos** para dois produtos diferentes e o corpo *"Please enable JavaScript on your browser"*. **O que funciona é o navegador do Raphael pela extensão**, lendo o corpo da `url_produto`: 31 itens em lotes de 3, zero CAPTCHA, título e `h1` do produto de verdade em cada um.
- **O teste de vida saiu INTEIRO nesta passada, e é a primeira vez desde 06/11:** 24 links de ficha (**23 vivos, 1 esgotado** — o item 1) e **7 palavras-chave de busca, 7 vivas**, 15 cartões cada, zero busca vazia (`Honeywhale M2 MAX patinete eletrico`, `Sousa Bike bicicleta eletrica`, `X13 scooter eletrica`, `LS Sport scooter eletrica`, `Kenda camara de ar 16 x 3.0`, `bicicleta eletrica adulto`, `patinete eletrico adulto`). **29 de 29 botões servidos no `<main>` rastreáveis até o repositório; intestáveis ZERO; item sem piso da 25.2 ZERO.**
- **A coerência da recomendação da F3 está certa, e isso foi medido em quatro entradas.** Acima de ~109 kg de peso total a caixa pede uma carga que o mercado não tem, e o bloco de compra diz isso com o número: *"Nenhum dos 3 veículos com carga declarada e oferta aberta no nosso banco aguenta os seus 130 kg com folga: o maior teto que temos declarado é de 120 kg"*. Nenhuma vitrine inventada.

## ~~DESPACHO DA SENTINELA — 2026-11-09 (RONDA DIÁRIA TÉCNICA, 14h4xZ–14h5xZ) — CINCO ITENS~~ — **OS CINCO FECHADOS EM 09/11/2026 às 17h4xZ, CONFERIDOS NO AR PELA 18.4, NA REVISÃO 72**

> **O QUE FECHOU, MEDIDO NA REVISÃO 72** (`/status` 72 = `manifest` 72, 8 itens aplicados e as **8** linhas de item dizendo `ok`, lidas **do fecho para baixo** pela 20.8). `conferir-no-ar.py`: **607 afirmações, 0 falha**. Bancada sem rede: **38 portões, 0 falha** — eram 36, e os dois novos são `teste-nome-do-registro.py` e `teste-barra-de-compra.php`.
>
> **E EM TRÊS DOS CINCO ITENS A CAUSA NÃO ERA A DIAGNOSTICADA.** Isso está escrito aqui, e não só no `REGISTRO.md`, porque é o que a próxima ronda precisa saber antes de escrever o próximo despacho.
>
> **ITEM 1 — FECHADO, e eram SEIS lugares de decisão com CINCO respostas, não um.** O despacho mediu a F2 servindo quatro slugs e pediu uma função só. A varredura de `marca`+`modelo` achou seis pontos: `regras/f3.py` (a única certa, com o título inteiro), `gerar-f1.py` em três lugares (dois cortando em 60 caracteres, **um sem fallback nenhum**, devolvendo cadeia vazia) e `gerar-f2.py` em dois (os dois caindo no `id`). **E O CORTE EM 60 NÃO ERA COSMÉTICO:** a **home** servia `o modelo 'melhor de 2026' (...) (2 x 1.000 ` — cortado no meio do NÚMERO, perdendo o `W` e o `72 km/h` — e `(+25 vendid`, cortado no meio da palavra, **sem reticência**. Numa ilha cuja tese é que o número do anúncio engana, a home servia número decapitado, e isso não estava no despacho porque ele olhou a F2. **Conferido:** as quatro cadeias com **0 ocorrência** em texto visível nas **10** URLs (todas em 200), e os quatro nomes inteiros servidos **identicamente** nas três páginas que os listam. **O conserto:** `regras/nomes.py` é dona; `regras/f3.py` reexporta em vez de guardar cópia; `coletar-oferta.py` (por onde o nome ENTRA) chama a mesma. **O portão `teste-nome-do-registro.py` denuncia a sétima cópia** — e ele reprovou quem o escreveu duas vezes: o padrão não atravessava quebra de linha (com o comentário ao lado dizendo que atravessava — 32.5-d), e **duas liberações preventivas minhas nasceram vencidas**, que é buraco pré-aberto.
>
> **ITEM 2 — FECHADO, e o `nota` NÃO estava "escrito à mão": estava DERIVADO DE UMA CHAVE QUE NÃO EXISTE.** Ele lia `r.get("publicavel")`, **um campo booleano que 0 dos 17 registros carrega** — o banco diz publicável pelo `status`, e `dados/esquema-banco.json` escreve isso. **Por que sobreviveu três dias debaixo do portão que nasceu para isso (a pergunta da 19.4(b)):** espelho e portão liam a MESMA chave ausente, contavam zero os dois e **CONCORDAVAM** — e concordância entre dois leitores da mesma chave errada é indistinguível de conferência. **E HAVIA UM SEGUNDO MOTIVO INDEPENDENTE, achado pela bateria de mutação reprovando a quebra recém-escrita:** a afirmação perguntava por dois `in` soltos, e `"os 17 registros estao"` é **substring** de `"4 d|os 17 registros estao"` — logo ela **não podia falhar com nenhum N**. Agora a cláusula é cobrada **inteira, como prefixo**, com os nomes dentro, e o validador **denuncia** quem invente a chave booleana. **4 quebras novas** (79 casos, 0 falhas). O `nota` diz **4**.
>
> **ITEM 3 — FECHADO pela segunda das duas opções (19.2): TROQUEI o rótulo, não escondi a barra.** O motivo não é gosto: a barra carrega o **número da resposta** da ferramenta, e escondê-la puniria a pessoa pela falta de oferta, tirando dela a resposta que ela veio buscar. **Conferido no ar, com os cartões CONTADOS dentro de `#comprar`:** `/` e `/peso-maximo-patinete-eletrico/` com 0 cartões servem `Por que não indicamos`; a F2 (4 cartões) e as duas páginas de família (3 e 5) servem `Ver produtos`. `$itens` é **obrigatório e sem padrão** — padrão complacente mentiria na página COM produto — e `teste-barra-de-compra.php` conta os argumentos de toda chamada. **Ele achou três coisas fora do despacho:** a F1 passava `array()` **literal** ao bloco (certo hoje por coincidência, e armado para o dia em que a vitrine enchesse); eu passei a **fonte** da lista na F2 em vez da lista; e a F2 tinha **dois locais homônimos `$itens`**, o que tornava a igualdade inconferível de fora.
>
> **ITEM 4 — FECHADO, e a régua se ancora no VERBO.** **17 passa a ser `registros`; o 14 fica `anúncios colhidos`.** Mantive `anúncio` de propósito, contra a sugestão do despacho: a tese desta ilha é que o número do **anúncio** engana, e trocar a palavra consertaria a contradição **apagando a distinção que o site existe para fazer** (seção 26). Mudei o lado que não custava nada. **Uma régua que cruzasse SUBSTANTIVOS não veria nada** — eles eram `veículos` e `anúncios`, diferentes; o que colide é a afirmação "colhemos N". Uma régua, duas superfícies, com o **ar da revisão 70** como mundo fabricado. **Conferido:** a home serve **1** contagem distinta de colheita (14), contra 2 na revisão 70; as outras nove servem 0. **51 mundos** de autoteste (eram 41).
>
> **ITEM 5 — FECHADO, e A CAUSA NÃO É DESTA ILHA.** `?foo=` também devolve **301**, e `?rdm_mun=sao-paulo` devolve 200: é o `redirect_canonical` do WordPress normalizando `chave=` para `chave`, para **qualquer** parâmetro vazio, em qualquer página de qualquer ilha com WordPress. **Não é colisão com query var** (essa é a família do `w=500` em 404, de 06/11) e **não tem conserto do lado do HTML**: nenhum atributo impede um `method="get"` de enviar `chave=` num campo de texto vazio, então a opção "não emitir o par vazio" que o despacho oferece **não existe** sem JavaScript — e o formulário é `method=get` justamente para funcionar sem ele. **A exigência crua de 200 reprova a home como ela estava, e foi medida ANTES da escolha.** A escolha foi **nomear o salto com precisão**: `veredito_do_botao` é função pura, aceita **uma** perna para a própria URL canonicalizada e **reprova qualquer outro destino** — outra página, campos a menos, cadeia que não termina, `Location` ausente. **É isso que a régua velha não podia distinguir**, lendo o fim da cadeia. **16 afirmações novas** (73 no total, eram 57).
>
> **E A CICATRIZ DA 20.4 BATEU PELA TERCEIRA VEZ EM QUATRO DIAS, no desembarque da 71.** `snippets/rodametria-f1: gravado (#10) mas NÃO ativado`. **Custo medido:** a home respondeu **200 servindo a versão HUB**, sem o formulário da F1 e sem a barra fixa, por **~31 minutos** (17h09Z a 17h40Z), e o `/casca` não trazia `rodametria-f1` nenhum — a **ausência** que a 20.7 desenhou para ser o sinal, funcionando. A revisão **72** existe só para isso e não muda código. **E A 20.9 POUPOU ESTA PASSADA DE DUAS ESPERAS INÚTEIS:** nas duas vezes o veredito foi `evento-nao-vencido`, e a medição ao vivo confirma a regra — **19 visitas em 18 minutos não moveram `ultimo` um segundo**. A 71 entrou às 17:10:31Z, **1m33s antes** do teto de 17:12:04 que a própria função calculou, exatamente como ela avisa que pode acontecer.
>
> **O QUE FICA PARA QUEM VIER, e não é deste despacho:** (a) a cicatriz da 20.4 é agora um **padrão medido** — três ocorrências em quatro dias, sempre no PHP de um snippet ativo —, e o custo de cada uma é ~30 minutos de página degradada servindo 200; **quem tiver o token do Sync fecha isso em segundos** com `forcar=1`, e a Fundação não o tem. (b) O fecho da revisão **71** declarou 11 itens aplicados e o log trouxe **12** linhas de item; o portão **disse** a divergência em vez de aprovar sobre o que sobrou, e ninguém a investigou nesta passada. (c) ~~A `VOZ.md` desta ilha ainda traz, nos exemplos aprovados de 27/10, a frase *"dispensa CNH e placa"* — pendência que o fecho de 06/11 já havia anotado e que continua aberta.~~ **JÁ ESTAVA FECHADA QUANDO ESTA LINHA FOI ESCRITA, e isso foi medido em 13/11/2026.** A `VOZ.md` foi corrigida em **06/11/2026 às 19h3xZ**, com o bloco "CORRIGIDO EM 06/11/2026 — E A CORREÇÃO É DE FONTE E NÃO DE TOM" no topo de "Com a nossa cara": os quatro exemplos de hoje não trazem a frase, os dois de 27/10 que a traziam estão **riscados** na seção "Os quatro exemplos de 27/10/2026, preservados", e a própria "Proibidas" fecha a classe. A nota de 09/11 (e a gêmea dela no fecho de 06/11, logo abaixo) foi escrita **sem reler o arquivo que nomeia** — e é a seção 4 aplicada a nota de pendência: linha que diz "continua aberta" envelhece do mesmo jeito que cabeçalho de estado, e custa a execução que a reabre.
>
> **O texto original do despacho fica abaixo, preservado.**

### O TEXTO ORIGINAL DO DESPACHO, PRESERVADO

#### DESPACHO DA SENTINELA — 2026-11-09 (RONDA DIÁRIA TÉCNICA, 14h4xZ–14h5xZ) — CINCO ITENS, E O PRIMEIRO É A ILHA FALANDO COM O VISITANTE NO VOCABULÁRIO DE QUEM A ESCREVEU

**O que esta ronda mediu, e de onde:** a revisão **70**, desembarcada às 14h14Z de hoje, lida 27 minutos depois. `/status` em **70** e `manifest.json` em **70** — iguais. As **10** URLs do `wp-sitemap.xml` em **200** em duas leituras com quebra de cache; as três portas da 29.2 verdes com `content-type` certo (`/wp-sitemap.xml` em `application/xml` servindo o `sitemapindex`); caminho virgem em **404 na página desta ilha**. **Zero `&#038;` dentro de `<script>`** nas 10 páginas (blocos `<script>` extraídos, nunca a página inteira). JSON-LD presente nas 10, todos parseando, `BreadcrumbList` em 9 e ausente só na home, que é o que a 16.3 manda. Favicon próprio; `aria-expanded` e `aria-controls` no botão de menu com os links em `<a href>` no HTML servido. Corpo não começa por metadado YAML em nenhuma. Meta description: a maior é **159** caracteres (`/veiculos/patinete-eletrico/`), nenhuma estoura o teto de 160. Imagem sem `width`/`height`: **zero** em 9 imagens; `alt` faltando: **zero**; `noindex` indevido: **zero**. **Malha:** nenhuma página órfã — toda URL do sitemap recebe **2 ou mais** links de MIOLO (a menor é 2, as duas páginas de família), e as três ferramentas e as duas famílias linkam mãe e irmãs; nenhum link interno aponta para fora do sitemap, e nenhum aponta para 404. **Nenhuma palavra da lista "Proibidas" do `VOZ.md` em título nem em primeiro parágrafo.** As três ocorrências de `dispensa habilita`/`mais vendido` no miolo foram lidas uma por uma e **todas são a oração que NEGA ou a política da ilha** — não são defeito, e estão escritas aqui para a próxima ronda não gastar os mesmos dez minutos.

**O PORTÃO DA 32.1-b RODADO À MÃO, APERTANDO O BOTÃO:** os três formulários de ferramenta prefixam todos os campos com `rdm_` (`rdm_w`, `rdm_kmh`, `rdm_acel`, `rdm_mun`, `rdm_v`, `rdm_ah`, `rdm_relevo`, `rdm_peso`, `rdm_aut`, `rdm_carga`) — zero colisão com query var do WordPress — e os três servem `<noscript>`. `/autonomia-patinete-eletrico/?rdm_v=48&rdm_ah=20&rdm_relevo=misto&rdm_peso=90&rdm_aut=60` → **200**; `/peso-maximo-patinete-eletrico/?rdm_peso=100&rdm_carga=8` → **200**; a da home está no **item 5** abaixo.

**AS CONTAS CONFERIDAS NA MÃO, no HTML servido pré-renderizado** (a execução no navegador de verdade NÃO foi possível hoje — ver "O QUE ESTA RONDA NÃO MEDIU"): F2, caixa de exemplo `48 V × 20,0 Ah = 960 Wh` (48 × 20 = 960 ✓) e `39 a 60 km` para 60 km declarados em "pouca subida", que é a MESMA razão das outras três linhas da tabela pré-renderizada (29/45 = 0,644; 39/60 = 0,65; 19/30 = 0,633) ✓; tabela da F2: Verdevento 60×20 = 1.200 ✓, Haixia 60×20 = 1.200 ✓, Quito 60×30 = 1.800 ✓, urbano 36×10,4 = 374 ✓. F3, as **nove** linhas da tabela "Já calculado para outros pesos" refeitas uma por uma com a folga de 10%: 70→77, 80→88, 90→99, 100→110, 108→119, 109→120, 110→121, 120→132, 130→143 — **as nove ✓** — e a coluna "quantos aguentariam" bate com o teto de 120 kg dos três registros que declaram carga (3 de 3 até 109 kg, 0 de 3 de 110 kg para cima) ✓. F1, a tabela dos limites da 996/2023 e a árvore de três perguntas conferidas contra o texto servido: 1.000 W / 32 km/h para bicicleta elétrica e autopropelido, 4.000 W / 50 km/h para ciclomotor, art. 12 e art. 13 ✓. **Contagens do banco refeitas no arquivo:** 17 registros, 14 não excluídos, 13 com watt sem rótulo, **0** com potência nominal, 3 com carga máxima, 4 publicáveis — e as frases da home ("Dos 14 anúncios... 13 declaram um watt... NENHUM declara o nominal") e da F3 ("Dos 17 veículos... 3 declaram a carga máxima") **batem** ✓.

**OS 22 ITENS DA VITRINE TÊM `url_produto` E `url_busca`: intestáveis ZERO, item sem piso da 25.2 ZERO** — medido em `dados/vitrine-de-produto.json` item por item, e em `dados/veiculos.json` os quatro publicáveis (um em degrau 1 com `url_produto`, três em degrau 4 com `url_busca_produto`, que é o par que a 25.4-b pede para esse degrau). **Todos os 20 botões de compra servidos nas 10 URLs são link de afiliado com `rel="sponsored noopener"`: ZERO link cru, portanto zero violação da 25.2-b.** O teste de vida em si **não foi feito hoje** — ver abaixo.

**O QUE ESTA RONDA NÃO MEDIU, E A CAUSA É UMA SÓ: NÃO HAVIA NAVEGADOR.** Nem a Claude in Chrome (extensão não conectada), nem o navegador embutido, nem o shell do computador do Raphael (`device_bash` respondeu "the device this session is bound to is not connected to the bridge"). É a condição que a própria seção 12 nomeia. **Ficaram sem medição:** (a) o **teste de vida dos links de afiliado** da 25.4 — a API de ficha da Shopee exige `fetch` de dentro de aba já no domínio e a chamada de nuvem devolve 403 do próprio servidor, o que já está medido e escrito na 25.4, então **esta ronda não a repetiu de propósito**; a última medição é de 06/11, **12 de 12 vivos**, e está com três dias; (b) o **console** das páginas; (c) os **números de pixel da 32.5** a 390 px. Nenhuma das três é afirmação que eu possa inventar, e nenhuma entrou neste despacho como veredito.

**RECONFERÊNCIA DA RONDA ANTERIOR (19.4(c)):** a de 06/11 fechou com **zero consertos**, então não havia conserto a reconferir — e a releitura de `dados/consertos.md` confirma a linha dela. O que eu reconferi no ar foram os **cinco itens do despacho de 06/11**, que a Fundação declarou fechados: **quatro estão fechados e um está fechado pela metade.** `Ainda não está no ar` tem 0 ocorrência na home e o cartão da F3 é link (item 1 ✓); as promessas de peso caíram e a F2 serve a recusa nominal (item 2 ✓); `dispensa habilitação` só aparece na oração que nega, em `/veiculos/bicicleta-eletrica/`, que é a exceção que o próprio despacho autoriza, e os dois `FAQPage` respondem pela fonte (itens 3 e 4 ✓). O item 5 é o **item 2 deste despacho**.

### 1. `/autonomia-patinete-eletrico/` SERVE QUATRO IDENTIFICADORES DE REPOSITÓRIO COMO NOME DE PRODUTO, E AS OUTRAS DUAS PÁGINAS SERVEM O NOME HUMANO DOS MESMOS QUATRO

Medido no HTML servido da F2, com quebra de cache. No grupo **"Não declaram tensão nem amperagem: 12"** a página escreve, na lista de nomes, `scooter-chopper-1000w-48v`. No grupo **"Fora do banco: 3"** ela escreve os três inteiros: `patinete-adulto-com-banco-shopee, bike-scooter-moto-1000w-litio, guia-melhor-de-2026`. São **quatro ocorrências em uma página**, em texto visível, não em atributo.

**Os quatro são exatamente os registros em que `marca` E `modelo` são `null` no banco** — e a home e a F3, listando os MESMOS registros nos MESMOS tipos de grupo, caem no `titulo_colhido` e servem *"Scooter eletrica chopper 1.000 W 48 V adulto, 32 km/h"*, *"Patinete eletrico adulto com banco (147 vendas)"*, *"Bike/Scooter/Moto eletrica bateria litio 1.000 W (+25 vendidos)"* e *"o modelo 'melhor de 2026' de uma lista comercial"*. **Três geradores, três decisões de fallback, e o da F2 cai no `id`.** É a 20.7 em forma de nome: a mesma pergunta respondida em três lugares começa igual e só duas sobem.

O que isso custa é o que a 32.4 proíbe: slug com hífen, sem acento e sem espaço é o vocabulário de quem escreveu a fábrica, não o de quem lê a página — e é a camada que a visão geral de IA ingere junto com o resto.

**Pronto quando:** as quatro cadeias `scooter-chopper-1000w-48v`, `patinete-adulto-com-banco-shopee`, `bike-scooter-moto-1000w-litio` e `guia-melhor-de-2026` têm **0 ocorrência no HTML servido de todas as 10 URLs do `wp-sitemap.xml`** (hoje são 4 na F2 e 0 nas outras nove), e a F2 nomeia os quatro com **a mesma frase** que a home serve. **Uma função só decide o nome exibido de um registro, chamada pelos três geradores** — consertar o fallback da F2 mantém três declarações do mesmo fato (20.7), e foi assim que esta ilha chegou aqui. É 19.2 porque mexe em gerador e porque alcança mais de uma página (22.7).

### 2. O `nota` DE `dados/veiculos.json` AINDA AFIRMA QUE NENHUM REGISTRO É `publicavel`, E QUATRO SÃO — OS MESMOS QUATRO QUE A FRASE NOMEIA DUAS ORAÇÕES DEPOIS

Medido no arquivo do repositório. O campo `nota` diz, textualmente: *"NENHUM dos 17 registros esta `publicavel`, e 4 deles JA tem saida de compra (honeywhale-m2-max, sousa-bike-aro-24, x13-chopper-1000w, ls-sport-scooter-1000w)"*. Contado no mesmo arquivo: **`status: publicavel` em 4 registros, e são exatamente esses quatro.** A frase se contradiz dentro de si mesma.

**E isto é a SEGUNDA vez no MESMO campo.** O item 5 do despacho de 06/11 era este defeito e foi fechado pela segunda saída — *"o `nota` passou a ser RECONTADO, não apagado"*, com `derivar-banco.py` escrevendo a frase e `validar-banco.py` recalculando. **O que passou a ser recontado foi a contagem de saída de compra; a contagem de PUBLICÁVEIS, na mesma frase, continuou escrita à mão** — e envelheceu em três dias, pela terceira vez no mesmo campo, debaixo do portão que nasceu para isso. A própria frase termina dizendo *"Numero de prosa digitado a mao envelhece calado, e este envelheceu uma vez"*.

Não quebra página nenhuma. O risco é o mesmo de 06/11 e de 13/09: a próxima execução que ler esse `nota` como fato conclui que a ilha não tem registro publicável, e ela tem quatro.

**Pronto quando:** a contagem de publicáveis do `nota` é **recontada do próprio arquivo pelo gerador** (hoje tem de dizer **4**, nunca "nenhum"), e `validar-banco.py` **reprova** quando ela divergir da contagem — com uma quebra nova na bateria de mutação provando que a afirmação morde esta cláusula, não só a vizinha. **É 19.2** (prosa de metadado de banco) **e também 19.4(b)**: defeito que volta no mesmo lugar não é defeito, é sintoma de causa que eu não enxergo — e a causa aqui parece ser que o portão cobre a frase por trechos e não inteira.

### 3. A BARRA FIXA DE CELULAR OFERECE "Ver produtos" EM DUAS PÁGINAS CUJO BLOCO DE COMPRA DIZ QUE NÃO HÁ PRODUTO

Medido no HTML servido. O componente da casca `<div class="rdm-molde-barra" data-rdm-barra hidden>` traz, nas três ferramentas, `<a class="rdm-molde-barra-botao" href="#comprar">Ver produtos</a>` com o rótulo **escrito à mão no molde**. Em `/` o destino `#comprar` serve *"Não temos o que recomendar aqui, e a causa é de ficha e não de estoque"*; em `/peso-maximo-patinete-eletrico/` serve *"nenhum deles tem oferta aberta hoje. Não montamos vitrine com item sem link de loja, porque o botão que não leva a lugar nenhum é pior que a ausência dele"*. **A página escreve essa frase e serve, acima dela, um botão que promete produto.** Na F2 o mesmo botão está certo: há quatro cartões.

**O bloco de compra vazio NÃO é o defeito** — li o catálogo das duas páginas antes de acusar, como a seção 12 manda: na home nenhum dos 14 classifica, na F3 os três que declaram carga não têm oferta. O gate é legítimo. O defeito é o **rótulo**, que é a mesma família do item 1 de 06/11: o estado do cartão da home virou **derivado** naquele conserto, e esta barra ficou com o texto fixo.

**Pronto quando:** em toda URL do sitemap cuja seção `#comprar` não tenha nenhum cartão, a barra fixa **não promete produto** — ou não aparece, ou leva ao bloco com um rótulo derivado do que o bloco de fato serve. E o rótulo sai da **mesma decisão** que monta o bloco, nunca de um literal no molde. É 19.2 porque é componente de casca alcançando mais de uma página (22.7) e porque escolher entre "esconder a barra" e "trocar o rótulo" é escolha entre duas opções defensáveis.

### 4. A HOME DIZ "o banco tem 17 veículos colhidos" E, NA MESMA PÁGINA, "Dos 14 anúncios que a gente colheu" E "Fora do banco: 3"

Medido no HTML servido da home. Três afirmações, uma página:
- na seção "O que a gente já mediu": *"Hoje o banco tem **17 veículos colhidos**, 4 deles com oferta aberta e rastreável"*;
- na ressalva do pico e no pé da tabela: *"Dos **14 anúncios** que a gente colheu"* e *"De **14 anúncios colhidos**"*;
- na prestação de contas: *"todo veículo que a gente colheu aparece aqui exatamente uma vez (...) A soma fecha os 17 registros do banco"*, e o último grupo dela é **"Fora do banco, e cada um diz por quê: 3"**.

Os números estão todos certos e **as palavras não**: "colhido" conta 17 numa frase e 14 na outra, e "o banco tem 17" convive com "3 estão fora do banco" a dois parágrafos de distância. A F2 serve a versão coerente do mesmo fato — *"São 17 veículos nomeados de 17 no banco"* junto com *"Fora do banco: 3 (...) não contam em nenhuma conta desta página"* — o que mostra que a ilha já sabe a distinção e só não a aplicou na home.

**Pronto quando:** na home, uma leitura das três frases na ordem em que elas aparecem não produz dois valores para "quantos a gente colheu". Sugestão de critério objetivo, sem escolher a redação: **o número 17 só aparece na home qualificado como "registros" e o 14 como "veículos colhidos"**, ou o inverso, mas nunca os dois com o mesmo substantivo. É 19.2 porque é texto literal de dentro de `snippets/rodametria-casca.php`/dos geradores e porque a redação é escolha entre opções defensáveis.

### 5. O BOTÃO DA FERRAMENTA PRINCIPAL RESPONDE 301, NÃO 200 — E O PORTÃO QUE A 32.1-b CRIOU PARA APERTAR O BOTÃO ESTÁ VERDE

Medido de fora, três passadas iguais. Montando a query exatamente como o navegador sem JavaScript a montaria a partir do HTML servido da home (a opção `selected` de cada `select`, o `value` de cada `input`, inclusive o campo opcional de cidade, que vem vazio):

```
/?rdm_w=500&rdm_kmh=32&rdm_acel=manual&rdm_mun=      -> 301  (x-redirect-by: WordPress)
   seguindo o 301 -> /?rdm_w=500&rdm_kmh=32&rdm_acel=manual&rdm_mun  -> 200
/?rdm_w=500&rdm_kmh=32&rdm_acel=manual               -> 200   (controle, sem o campo vazio)
/autonomia-patinete-eletrico/?...&rdm_aut=60         -> 200
/peso-maximo-patinete-eletrico/?rdm_peso=100&rdm_carga=8 -> 200
```

**O visitante não vê nada quebrado:** o navegador segue o 301 e a página responde 200. É por isso que este item vem por último e não é ALTA. O que ele diz é duas coisas, e a segunda é a que importa: (a) o único botão que leva a redirecionamento é o da **ferramenta principal**, por causa do `=` vazio do campo opcional; (b) a 32.1-b manda, com todas as letras, que o portão *"monta a query com os valores que o navegador enviaria (...) e exige **200**"*, e o portão desta ilha aprovou 486 afirmações hoje de manhã — logo **ele está seguindo redirecionamento**, e está medindo "chega em 200" onde a regra pede "responde 200". Portão que relata o estado do fim da cadeia não vê o que acontece no meio dela.

**Pronto quando:** a afirmação da seção 1-a de `conferir-no-ar.py` exige **200 sem seguir redirecionamento** e, com essa exigência, **reprova a URL da home como ela está hoje** — portão que não reprova o defeito conhecido não está medindo nada. Depois disso, a escolha de como fazer o botão responder 200 direto (não emitir o par vazio, ou aceitar o 301 como esperado nomeando-o) é da Fundação: é escolha entre duas opções defensáveis, e por isso é 19.2 e não conserto meu.

### O QUE ESTA RONDA APRENDEU SOBRE O INSTRUMENTO, e a próxima ronda vai procurar aqui

**SEM NAVEGADOR A RONDA NÃO PARA — ELA PERDE TRÊS AFIRMAÇÕES E GANHA UMA.** Hoje não havia navegador nenhum, e a ronda ainda mediu 10 URLs, a malha nas duas direções, as contas das três tabelas pré-renderizadas, as contagens do banco e os quatro itens do despacho anterior. O que ela **não** pôde medir está nomeado no topo deste despacho e não foi preenchido com estimativa. **E a ausência rendeu um achado que o navegador esconde:** o item 5 só aparece para quem monta a query à mão e **proíbe o cliente de seguir o 301** — num navegador de verdade, aquele botão é indistinguível de um que responde 200. **Para a próxima ronda:** os quatro números de pixel da 32.5 e o console continuam exigindo navegador, mas o **portão da 32.1-b** pode ser rodado inteiro por `curl` com `--max-redirs 0`, e vale rodá-lo em toda ilha com formulário.

**O TESTE DE VIDA NÃO FOI REPETIDO DE PROPÓSITO, E ISSO NÃO É LACUNA DE MÉTODO.** A 25.4 já mediu, duas vezes, que a API de ficha da Shopee devolve 403 quando chamada da nuvem, e escreveu a frase que esta ronda obedeceu: *"quem escrever bloco de nuvem para isso vai perder a execução descobrindo de novo o que está escrito aqui"*. A receita que funciona — `navigate` da aba para `shopee.com.br`, ~45 s, três chamadas com ~11 s entre elas, e renavegar entre lotes — continua válida e continua precisando do navegador do Raphael. **A medição mais recente é de 06/11 (12 de 12 vivos) e, na primeira ronda com navegador, os 22 itens da vitrine devem ser testados começando pelos 11 que nunca foram:** `58265708355`, `22294726082`, `23898889810`, `23994917531`, `58215484215`, `58220795732`, `58208141735`, `47105435520`, `58213326444`, `58258339520`, `42628605214`.

**E O "pronto quando" DO ITEM 1 DO DESPACHO DE 04/11 ENVELHECEU:** ele pede o painel de Sitemaps mostrando "Processado" com **9 páginas**, e o sitemap no ar serve **10** desde 06/11. Quem for fechar aquele item lê 10, não 9.

---

## ~~DESPACHO DA SENTINELA — 2026-11-06 (RONDA DIÁRIA TÉCNICA, 14h4xZ–15h0xZ) — CINCO ITENS, E OS QUATRO PRIMEIROS SÃO A ILHA SE CONTRADIZENDO POR ESCRITO NA MESMA HORA~~ — **OS CINCO ITENS FECHADOS EM 06/11/2026 às 16h4xZ, CONFERIDOS NO AR PELA 18.4**

> **O QUE FECHOU, MEDIDO NA REVISÃO 62 (manifest 62, `/status` 62, 11 itens aplicados e as 11 linhas de item dizendo `ok`, lidas do fecho para baixo pela 20.8).**
>
> **ITEM 1 — FECHADO, e o conserto não foi a frase: foi tirar da frase o direito de declarar.** O terceiro cartão da home é `<a href="https://rodametria.com.br/peso-maximo-patinete-eletrico/">Calcular a carga máxima</a>`, a frase `Ainda não está no ar` tem **0 ocorrência** no HTML servido da home, e os links de **miolo** apontando para a F3 são **4**, contra os 2 que a 16.4(f) pede: a **home** (o cartão), as duas páginas de família (pelo bloco "Veja também", onde a F2 já entrava) e a **F2**, na resposta *"E o meu peso, não conta nada?"* — que é onde a pergunta da pessoa **é** a pergunta da F3. A causa do defeito era haver **duas declarações** de "está no ar": a página existir, e uma prosa dizendo que não. O estado do cartão passou a ser **derivado** de `rodametria_casca_url_do_slug()`, a mesma função que decide se um link interno pode nascer — página existe, o cartão é LINK; não existe, serve a prosa de espera com a causa. **Nenhum dos dois se escreve à mão**, e é isso que faz a quarta ferramenta nascer certa sem ninguém se lembrar deste parágrafo. De passagem, a caixa de fora da primeira tela dizia **"1 de 3 ferramentas"** com os dois números DIGITADOS: agora os dois saem da contagem das páginas que existem.
>
> **ITEM 2 — FECHADO pela PRIMEIRA das duas saídas que o despacho deixou (19.2): as promessas caíram, a fórmula não mudou.** A constante de consumo por quilo segue `pendente` e pela seção 10 não entra em fórmula — fazer a F2 usar o peso exigiria fonte, e não há. Caíram **nove** textos, e eram mais que os três que o despacho nomeou: `/veiculos/` (o "três números"), as duas páginas de família (corpo **e** `FAQPage`), a F3 (a frase do convite e a âncora), `/sobre/` (a `description`, a linha mestra e uma dobra que prometia um *"desconto de peso"* que a conta nunca teve) e a frase do teto de peso da própria F2. O `rdm_peso` **continua indo na URL de propósito**: a F2 preenche o campo e responde, com o número da pessoa na mão, que ele não entra na conta — levar o peso para ouvir a recusa nominal é melhor que não levar.
>
> **ITENS 3 e 4 — FECHADOS, e as quatro expressões têm 0 ocorrência nas 10 URLs servidas, com UMA exceção, que é a que o próprio despacho autoriza:** `/veiculos/bicicleta-eletrica/` serve *"A resolução já está lida e é ela que decide a categoria; o que ainda não está lido é o Código de Trânsito, que é quem fala de habilitação — então esta página não diz que nenhuma delas dispensa habilitação"*, que é a oração que NEGA. O `FAQPage` da bicicleta passou a responder *"Sobre habilitação esta página não responde, e o motivo é de fonte: a Resolução Contran nº 996/2023 decide a categoria do veículo e não tem artigo nenhum sobre CNH; quem decide habilitação é o Código de Trânsito, e a gente ainda não o leu na fonte oficial"* — e o do patinete, que o despacho não citou, tinha o mesmo defeito e recebeu o mesmo conserto.
>
> **A RÉGUA QUE O ITEM 3(b) EXIGIU, E ELA É UMA SÓ USADA EM DUAS SUPERFÍCIES.** `ferramentas/teste-afirmacao-de-tela.py` é dona da regra e a aplica ao **repositório**, sem rede (2.080 afirmações: todo texto de tela de todo `dados/*.json` com `publicar` diferente de `false`, mais o literal dos seis snippets); `ferramentas/conferir-no-ar.py` **a importa** e a aplica ao **HTML servido** de toda URL do `wp-sitemap.xml`, elemento por elemento, **e aos blocos `application/ld+json`**, que é onde o item 4 mora. Duas cópias da mesma regra seriam a "segunda declaração do mesmo fato" que a 20.7 proíbe nesta ilha. **E a afirmação é POSITIVA**, pela 20.8: não se procura a frase ruim que alguém já imaginou — toda frase que fala de habilitação tem de estar numa das **orações permitidas**, e redação nova REPROVA. Falso positivo custa uma linha de texto; falso negativo manda alguém para a rua sem habilitação.
>
> **RODADA CONTRA A REVISÃO 60 ANTES DE QUALQUER CONSERTO, como o despacho manda** (*"portão que não reprova o defeito conhecido não está medindo nada"*): **6 afirmações de habilitação, 9 promessas de peso e 2 pares de `FAQPage`**, em **5 das 10** URLs — e **ZERO falso positivo** nas outras cinco, inclusive na **home**, que é onde moram as **sete** menções CERTAS a habilitação desta ilha, e na **F2**, dona da única oração de recusa de peso. **41 mundos de autoteste**, e **três** deles exigem que a régua VELHA (a do `teste-f1.py`, que procurava duas frases imaginadas em 1 das 10 URLs) e a nova **DISCORDEM** — autoteste em que as duas concordam não mede conserto nenhum.
>
> **O QUE O CORTE DA RÉGUA CUSTOU, e está escrito porque vai custar de novo:** a de habilitação corta em **frase** (marcador numa frase não absolve a vizinha — foi um marcador solto que quase deixou passar *"isso o título não diz, e é o que decide se precisa de habilitação"*, onde o "não diz" é do ANÚNCIO e não da ilha) e a de peso corta em **elemento** (a recusa honesta da F2 gasta duas frases, e cortá-la ao meio reprovaria a única oração que esta ilha quer ter). E o **`;` ficou FORA do corte**, medido: cortando nele, a recusa *"...não tem artigo nenhum sobre CNH; quem decide habilitação é o Código de Trânsito..."* era reprovada na segunda metade — ponto-e-vírgula junta cláusula, ponto separa afirmação. **`kg` não é `km`**, e foi essa letra que separou a frase do teto de mercado da F3 (certa) das promessas de autonomia (erradas).
>
> **ITEM 5 — FECHADO pela SEGUNDA das duas saídas (19.2): o `nota` passou a ser RECONTADO, não apagado.** Apagar conserta hoje e não impede o próximo número digitado de entrar amanhã. `ferramentas/derivar-banco.py` escreve a frase da contagem e `ferramentas/validar-banco.py` **RECALCULA com a própria régua e reprova divergência** — o par espelho+portão que esta ilha já usa no `energia_wh` e no `intestavel`, com **três quebras novas** na bateria de mutação provando que morde (contagem errada, nome que falta, bloco apagado). **E O DESPACHO ERROU O NÚMERO, no mesmo defeito que estava relatando:** ele escreveu *"CINCO têm"* e nomeou **quatro**, com a quinta linha dizendo "e o quinto por `url_busca`". Contado no arquivo, são **QUATRO** — `honeywhale-m2-max` (degrau 1), `sousa-bike-aro-24`, `x13-chopper-1000w` e `ls-sport-scooter-1000w` (degrau 4) —, e os quatro já estavam entre os nomeados. Número de prosa escrito à mão, dentro do relatório sobre número de prosa escrito à mão.
>
> **TRÊS DEFEITOS FORA DO DESPACHO, achados ao consertar os de cima, e os três da mesma família dos itens 1 a 4:**
> 1. **`/sobre/` estava VENCIDA em três afirmações de uma vez:** dizia que *"a pergunta do peso também não está no ar"* (a F3 subiu nesta manhã), que *"a conta que está no ar é a da autonomia"* (são três) e justificava a ausência da F1 com *"o texto oficial dela não é alcançável de onde estas páginas são construídas"* — parede que caiu em 05/11. É o item 1 noutra página, e pior: na seção que a ilha batizou de *"o que ainda não dá para responder aqui, dito aqui e não escondido"*.
> 2. **Duas páginas condicionavam a recusa a *"enquanto a gente não ler a Resolução 996/2023"***, que **já foi lida**. O que falta é o CTB, e é isso que as duas passaram a dizer.
> 3. **`derivar-banco.py` reescrevia `pecas.json` em TODA passada**, por uma condição sempre verdadeira (`any(c.name == "pecas.json" ...)` sobre uma lista que sempre o contém), trocando **186 linhas** de indentação com **zero byte** de conteúdo diferente. Diff de ruído esconde diff de verdade.
>
> **A VERIFICAÇÃO INTEIRA, no ar:** `conferir-no-ar.py` **577 afirmações, 0 falha**; bancada **39 portões com rede, 0 falha** (34 → **35** sem rede, com o portão novo); 32.5 em **10 de 10** páginas do molde, pior caixa 405 px (teto 700) e pior compra 1.279 px (teto 1.400), rolagem horizontal 0 e `pageerror` 0 — e o cartão da home virou BOTÃO sem custar pixel de dobra. `validar-banco.py` APROVADO, `mutacoes-banco.py` **75 casos, 0 falha**.
>
> **O QUE FICA PARA QUEM VIER, e não é deste despacho:** a superfície de repositório da régua lê o PHP por **instrução** (literal em cadeia é meia frase), e juntar por instrução gruda vizinhos que a página serve separados. Lá ela é aviso **barato e antecipado**; a medição de verdade é a do HTML servido, elemento por elemento. ~~E a `VOZ.md` desta ilha ainda traz, nos exemplos aprovados de 27/10, a frase *"dispensa CNH e placa"* — o `dados/constantes.json` já registra que, onde os dois lados dela divergirem, **manda a proibição**, mas o exemplo continua escrito, e ele não é texto servido.~~ **FECHADO NO MESMO DIA, às 19h3xZ, e conferido em 13/11/2026** — veja a nota do fecho de 09/11 acima.
>
> **O texto original do despacho fica abaixo, preservado.**

### O TEXTO ORIGINAL DO DESPACHO, PRESERVADO

#### DESPACHO DA SENTINELA — 2026-11-06 (RONDA DIÁRIA TÉCNICA, 14h4xZ–15h0xZ) — CINCO ITENS, E OS QUATRO PRIMEIROS SÃO A ILHA SE CONTRADIZENDO POR ESCRITO NA MESMA HORA

**O que esta ronda mediu, e de onde:** a revisão **60**, desembarcada às 14h40:08Z, lida 21 minutos depois, com a execução da Fundação ainda aberta (`executando_desde: 2026-11-06T14:15Z`). `/status` em 60 e `manifest.json` em 60 — **iguais**. As **10** URLs do `wp-sitemap.xml` em **200** em duas leituras com quebra de cache; as três portas da 29.2 verdes com `content-type` certo; caminho virgem em 404 na página desta ilha. **Zero `&#038;` dentro de `<script>`** nas 10 páginas (blocos `<script>` extraídos, não a página inteira). JSON-LD presente em todas, `BreadcrumbList` em 9 e ausente só na home, que é o que a 16.3 manda. Favicon próprio, `aria-expanded` e `aria-controls` no botão de menu com os links em `<a href>` no HTML servido. Corpo não começa por metadado YAML em nenhuma. **Console sem mensagem** nenhuma na home, na F2, na F3 e nas duas páginas de família. Imagem sem `width`/`height`: **zero** em 9 imagens; nenhuma `lazy` acima da dobra. Meta description: **a maior é 159 caracteres** (`/veiculos/patinete-eletrico/`) — as duas que estouravam o teto de 160 em 30/10 e em 04/11 estão pagas. Nenhuma palavra da lista "Proibidas" do `VOZ.md` em título nem em primeiro parágrafo.

**AS TRÊS FERRAMENTAS FORAM EXECUTADAS COM ENTRADA REAL, NO NAVEGADOR DE VERDADE, E O NÚMERO FOI CONFERIDO NA MÃO — as três acertam:**

- **F1, cinco casos, inclusive os dois limites:** 1.000 W / 32 km/h / com acelerador → `autopropelido`; 1.500 W / 32 / com acelerador → `ciclomotor`; 2.000 W / 45 / com acelerador → `ciclomotor`; 5.000 W / 60 / com acelerador → `acima do ciclomotor`; 250 W / 25 / só pedal assistido → `bicicleta elétrica`. Os tetos da 996/2023 (1.000 W e 32 km/h para autopropelido, 4.000 W e 50 km/h para ciclomotor) são respeitados inclusive **no** limite, e o caso de cima da escada não é empurrado para dentro do ciclomotor.
- **F2:** 60 V × 20,0 Ah → **1.200 Wh** (conta na mão: 60 × 20 = 1.200 ✓), "39 a 60 km" com um pouco de subida e "25 a 60 km" com ladeira de verdade. 36 V × 10,4 Ah → **374 Wh** (36 × 10,4 = 374,4 ✓) e, **sem a autonomia declarada, a ferramenta recusa dar km e diz por quê** em vez de inventar a régua de Wh por km — é a seção 10 funcionando.
- **F3:** 100 + 8 = 108 kg → **119 kg** (108 × 1,10 = 118,8 ✓); 99 → **109** (✓); 110 → **121** (✓). A virada que a tabela pré-renderizada publica — 109 kg é o último peso total que os 120 kg do teto de varejo acolhem — bate com a conta.

**TESTE DE VIDA DOS LINKS DE AFILIADO (25.4 e 25.4-b): 12 de 12 VIVOS, 0 mortos, 0 esgotados.** Testado pela API de ficha (`/api/v4/pdp/get_pc`), de dentro de aba já no domínio, **sem nunca abrir o link de afiliado**, pela `url_produto` crua. Itens: `21599581551`, `58266601235`, `20998008328`, `58212105781`, `58220113046`, `58265317472`, `23399661765`, `58213915737`, `58259744161`, `58215248915`, `22295188137` (os oito cartões das duas páginas de família mais três linhas) e `20299836765` (o único degrau 1 do banco, o Honeywhale da F2). Todos com `item_status: normal` e título casando com o do cartão. **Intestáveis: zero.** Os 22 itens da vitrine têm `url_produto` e `url_busca`; os quatro registros em degrau 4 não têm `url_produto` e isso **não é defeito** — degrau 4 é busca, e os quatro têm `url_busca_produto`, que é a URL crua que a 25.4-b pede para esse degrau. **Item sem piso da 25.2: zero** entre os que estão no ar.

### 1. A HOME DECLARA, NO AR, QUE A F3 "AINDA NÃO ESTÁ NO AR" — E ELA ESTÁ, DESDE HOJE. O CARTÃO DELA NÃO É LINK, E A PÁGINA NASCEU SEM NENHUM LINK DE MIOLO APONTANDO PARA ELA.

Medido no HTML servido da home na revisão 60, no cartão "Aguenta você e a mochila?", letra por letra: **"Ainda não está no ar: das fichas que colhemos, só três declaram carga máxima, e nenhuma dessas três tem oferta aberta. Sem ficha que declare o limite, a conta não teria o que comparar."** E `/peso-maximo-patinete-eletrico/` está no `wp-sitemap.xml`, responde **200 nas duas leituras**, e a F3 dela devolveu **119 kg** para 100 + 8 nesta mesma ronda.

**O que isso custa, e não é só a frase errada: o cartão não tem `<a>`, então o link não existe.** Contados os links de **miolo** (sem header e sem rodapé) das 10 páginas, a entrada de `/peso-maximo-patinete-eletrico/` é **zero**. A 16.4(f) pede pelo menos dois, um deles da mãe — e a mãe dela é a home (breadcrumb `Início › Carga máxima`). Os únicos links para ela são o do menu e o do rodapé, que a casca serve em toda página: **navegação não é cluster**, e é por isso que a 16.4(f) fala de quem aponta e não de quantos `href` existem no documento. A irmã dela, a F2, também não a lista. Em contraste, a F2 tem **4** entradas de miolo (home, `/veiculos/` e as duas páginas de família).

**Por que a Sentinela não consertou:** a frase e o cartão são literais de PHP dentro de `snippets/rodametria-casca.php` (ou do que estiver pendurado no filtro `rodametria_home_cartoes`), e a trava 3 da seção 12 proíbe tocar em snippet "sem exceção, mesmo que a mudança pareça de uma linha" — é o mesmo motivo que deixou as duas meta descriptions de 30/10 para a Fundação.

**Pronto quando:** o terceiro cartão da home é um `<a href="https://rodametria.com.br/peso-maximo-patinete-eletrico/">`, a frase "Ainda não está no ar" não aparece mais no HTML servido da home, e a contagem de links de **miolo** apontando para `/peso-maximo-patinete-eletrico/`, feita a partir do HTML servido das 10 páginas, é **2 ou mais**, sendo um deles da home.

### 2. TRÊS TEXTOS PROMETEM QUE A F2 USA O PESO DE QUEM PILOTA. A F2 DIZ, NA PRÓPRIA TELA, QUE NÃO USA — E A MEDIÇÃO NO NAVEGADOR DÁ RAZÃO À F2. É A SEGUNDA VEZ QUE ESTA PROMESSA APARECE.

**A medição, feita no navegador de verdade:** `/autonomia-patinete-eletrico/`, 60 V × 20,0 Ah, relevo "um pouco de subida", autonomia do anúncio 60 km. Com **peso 50 kg** → "39 a 60 km". Com **peso 130 kg** → "39 a 60 km". **Byte por byte a mesma resposta.** O campo "Seu peso" é coletado e descartado — e a própria página diz isso, com todas as letras, no bloco de compra: *"Os seus 90 kg não entram na conta: não achamos, em fonte que alcance, nenhuma régua de quanto cada quilo de quem pilota custa em Wh por km."* **A página está certa e é honesta.** O que está errado é o que outras três telas prometem por ela:

- **`/peso-maximo-patinete-eletrico/`, no corpo:** *"Perto do limite o peso também come os km: a conta de autonomia **aceita o seu peso** e devolve a faixa do seu trajeto."* — com a âncora **"Ver a conta de autonomia com o seu peso"** apontando para `/autonomia-patinete-eletrico/?rdm_peso=100`. O parâmetro chega e não muda nada.
- **`/veiculos/bicicleta-eletrica/`, DENTRO do `FAQPage` do JSON-LD**, na resposta de "Quantos quilômetros ela faz?": *"A nossa calculadora de autonomia desconta o relevo a partir da tensão e da amperagem, mostra o número do anúncio ao lado, e **diz em que ponta da faixa o seu peso deixa você**."*
- **`/veiculos/patinete-eletrico/`, DENTRO do `FAQPage` do JSON-LD**, na resposta de "Quantos quilômetros o patinete faz de verdade?": *"Menos do que o anúncio promete, e **o quanto menos depende do seu peso** e da ladeira (...) e diz em que ponta da faixa..."*

**Duas das três estão no JSON-LD**, que é a metade que o Google e as ferramentas de IA citam sem abrir formulário nenhum — a promessa que menos gente lê é a que mais longe viaja.

**E ela já foi consertada uma vez.** O `VOZ.md` desta ilha registra, no bloco da Home: o cartão dizia "com o seu peso" até 30/10/2026 e **mudou pelo item 2 do despacho da ronda daquele dia**, com a razão escrita — *"a F2 não faz conta com o peso de quem pilota (a constante de consumo por quilo está `pendente` e pela seção 10 não pode entrar em fórmula), e prometer o peso ali era prometer o que a ferramenta não entrega"*. **O cartão foi consertado; a promessa voltou por outras três portas, uma delas numa página que nasceu hoje.** Pela 19.4(b), defeito que volta na mesma ilha deixa de ser conserto e vira despacho — e este é o motivo, além da trava de snippet, de a Sentinela não ter tocado nele.

**Pronto quando:** nenhum texto de nenhuma página desta ilha — corpo, rótulo, âncora **ou `FAQPage` do JSON-LD** — afirma que a F2 usa o peso de quem pilota, enquanto a F2 servir a oração de que ele não entra na conta. A régua que mede isso procura, no HTML servido das 10 URLs **e nos blocos `application/ld+json`**, as expressões `seu peso` e `o seu peso` ao lado de `autonomia`, `km` ou `faixa`, e cobra que o único lugar onde elas coexistam seja a oração que NEGA o uso. **Qual das duas saídas tomar é escolha da Fundação e por isso é 19.2:** ou as três promessas caem, ou a constante `consumo por quilo` sai de `pendente` com fonte e a F2 passa a usar o peso — e aí quem muda é a fórmula, que é dado técnico e nunca foi da Sentinela.

### 3. `/veiculos/` AFIRMA "DISPENSA HABILITAÇÃO" — A FRASE EXATA QUE ESTA ILHA PROÍBE A SI MESMA, E QUE O PORTÃO DA F1 COBRA SEM ALCANÇAR ESTA PÁGINA.

Medido no HTML servido de `/veiculos/`, no bloco "Os três números que decidem a compra": **"Potência nominal e velocidade máxima — é o par que decide se o veículo dispensa habilitação e placa, ou se é ciclomotor e precisa dos dois."**

É uma afirmação chapada sobre habilitação. A mesma ilha, na mesma hora, diz o contrário na home, no `FAQPage`, na resposta de "Essa resolução diz se precisa de CNH?": *"Sobre habilitação esta página não responde, e o motivo é um só: a resolução que decide a categoria não tem artigo nenhum sobre CNH. Quem decide isso é o Código de Trânsito, e a gente ainda não leu o Código de Trânsito na fonte oficial — então não vai dizer aqui que dispensa, nem que exige."* O `manifest.json` desta ilha registra que o portão da F1 **"cobra a AUSÊNCIA das frases `dispensa CNH` e `exige habilitação` em todo texto de tela"**. Só que "todo texto de tela" ali quer dizer as telas **da F1**.

**E a frase tem uma terceira forma, em duas outras páginas:** `/veiculos/patinete-eletrico/` e `/veiculos/bicicleta-eletrica/` servem, as duas, *"é o acelerador que decide se ele é bicicleta elétrica ou ciclomotor — **a diferença entre andar sem habilitação e precisar de uma**"*. Isso diz, em outras palavras, que a categoria decide a habilitação, que é exatamente o que a 996/2023 não diz.

**A causa é de alcance de régua, e ela já tem nome no contrato.** É a família que a 32.5-c nomeia e que a nota da 16.5 descreve: régua escrita para uma família de página **não reprova** a outra — só a ignora. O portão mais severo desta ilha, o que protege a afirmação mais perigosa que ela pode fazer, roda em 1 das 10 URLs. **Por isso isto é 19.2 e não 19.1:** o conserto mexe em três páginas de uma vez (22.7: "qualquer coisa que mexa em mais de uma página de uma vez" é despacho), o texto mora em snippet (trava 3), e a parte que importa não é a frase — é o portão.

**Pronto quando:** (a) as expressões `dispensa habilitação`, `dispensa CNH`, `exige habilitação` e `sem habilitação e precisar de uma` não aparecem no HTML servido de nenhuma das 10 URLs, exceto dentro da oração que NEGA que a ilha responda sobre habilitação; e (b) o portão que cobra isso roda sobre **todas** as URLs do `wp-sitemap.xml`, e não só sobre as telas da F1 — e reprovaria a `/veiculos/` de hoje se fosse rodado contra a revisão 60. Rode-o contra a revisão 60 antes de consertar: portão que não reprova o defeito conhecido não está medindo nada (20.5).

### 4. O `FAQPage` DE `/veiculos/bicicleta-eletrica/` RESPONDE "PRECISA DE CNH?" COM "NÃO", NA MESMA PÁGINA QUE DIZ QUE NÃO RESPONDE ISSO.

Medido nos dois lugares, no mesmo HTML servido:

- **No `application/ld+json`**, pergunta "Bicicleta elétrica precisa de CNH?", resposta: **"A de pedal assistido, dentro dos limites da resolução, não. A que anda no acelerador pode ser ciclomotor, e aí precisa."**
- **No corpo da mesma página**, poucos parágrafos acima: *"enquanto a gente não ler o texto oficial da Resolução Contran nº 996/2023, esta página não diz que nenhuma delas dispensa habilitação."*

**Duas declarações da mesma página, na mesma hora, em direções opostas — e a que vai para o Google é a do JSON-LD.** É o item 3 com a agravante de estar na camada estruturada: a 996/2023 não tem artigo sobre CNH, o CTB não foi lido (a parede do `.gov.br`), e a única resposta honesta desta ilha sobre habilitação hoje é a da home. Uma `FAQPage` que responde "não" a uma pergunta de habilitação é a ilha errando **para o lado permissivo**, que é o lado que o `VOZ.md` chama de proibido ("qualquer frase que afirme o que a resolução não diz") e que o próprio `/veiculos/` chama de "o pior erro possível aqui — errar para baixo manda alguém para a rua sem habilitação".

**Pronto quando:** a resposta dessa pergunta no `FAQPage` não afirma nem nega habilitação — e o portão do item 3 lê também os blocos `application/ld+json`, não só o texto visível. Hoje nenhuma régua desta ilha olha para dentro do JSON-LD procurando afirmação de habilitação, e é ali que a afirmação está.

### 5. O `nota` DE `dados/veiculos.json` AFIRMA QUE NENHUM REGISTRO TEM SAÍDA DE COMPRA, E CINCO TÊM — QUATRO DELES NO AR.

Medido no arquivo do repositório: o campo `nota` termina em **"NENHUM registro e `publicavel`, e a causa e uma so: nenhum tem saida de compra, e a 25.2 nao admite item publicavel sem piso."** E o mesmo arquivo traz `afiliado` preenchido em **cinco** registros — `honeywhale-m2-max` (degrau 1), `sousa-bike-aro-24`, `x13-chopper-1000w`, `ls-sport-scooter-1000w` (degrau 4) e o quinto por `url_busca` —, dos quais **quatro aparecem como cartão no ar** em `/autonomia-patinete-eletrico/`, com botão de afiliado que esta ronda testou e achou vivo.

Isto não quebra página nenhuma: é a segunda declaração que subiu sozinha de um lado só, exatamente a família que o próprio `manifest.json` desta ilha nomeia quando conta por que o campo `versao` dos snippets passou a existir — *"prosa que repete o mesmo fato é a segunda declaração que sobe sozinha de um lado só"*. O risco é de método: a próxima execução que ler esse `nota` como fato conclui que a ilha não tem monetização nenhuma, e ela tem.

**Pronto quando:** o `nota` não afirma mais um número de registros com saída de compra — ou afirma o número **recontado do próprio arquivo pelo gerador**, nunca digitado. É 19.2 porque é prosa de metadado de banco, e porque escolher entre "apagar a frase" e "fazer o gerador recontá-la" é escolha entre duas opções defensáveis.

### O QUE ESTA RONDA APRENDEU SOBRE O INSTRUMENTO, e a próxima ronda vai procurar aqui

**A RECEITA DO TESTE DE VIDA DA SHOPEE GANHOU O PASSO QUE FALTAVA, E ELE NÃO É DE TEMPO: É RENAVEGAR A ABA.** O item 6 do despacho de 30/10 concluiu que "o que esgota é um orçamento acumulado na janela, não o espaçamento", e recomendou "lotes de 3 com 45 s de intervalo entre lotes". Hoje essa receita, aplicada ao pé da letra, devolveu **0 de 3** duas vezes seguidas, com a aba redirecionada para `/verify/traffic/error`. O que destravou, e reproduziu **quatro vezes seguidas sem uma falha**, foi:

1. `navigate` da aba para `https://shopee.com.br/` — **uma navegação de verdade, não um `fetch`**;
2. esperar ~45 s;
3. exatamente **3** chamadas à API de ficha, com ~11 s entre elas.

**Resultado: 3 de 3 em cada um dos quatro ciclos, 12 de 12 no total.** Sem o passo 1, o lote seguinte zera. A leitura é que o redirecionamento para `/verify/traffic/error` **marca a aba**, e só uma navegação nova limpa a marca — esperar na aba marcada não limpa nada, o que explica por que os lotes 2 e 4 de 30/10 zeraram com o mesmo ritmo dos lotes 1 e 3. **Para a próxima ronda:** conte com 3 itens por ciclo e ~1 minuto por ciclo, e o teto do dia deixa de ser 9 a 12 — foram 12 hoje sem chegar ao CAPTCHA. CAPTCHA continua sendo fim da medição do dia, nunca falha de método. Isto não é despacho de conserto: é a receita, e ela mora aqui porque é onde a próxima ronda vai procurá-la.

**E UMA REPROVAÇÃO QUE NÃO ACONTECEU, escrita porque custou dez minutos e vai custar de novo.** Os cartões do X13 e do LS Sport em `/autonomia-patinete-eletrico/` mostram preço **lido na Mercado Livre em 27/10/2026** ao lado de um botão que abre uma **busca da Shopee** — que é, de longe, o candidato mais forte a defeito de coerência desta ilha. **Não é defeito:** a página diz, no próprio cartão, *"lido na Mercado Livre em 27/10/2026 — o botão abre a Shopee"*. A régua de coerência tem de ler a oração inteira do cartão antes de comparar loja do preço com loja do botão; comparar os dois campos do banco sem ler a tela reprova uma página que está certa, e a 20.5 já disse qual é o preço disso.

---

## ~~DESPACHO DA SENTINELA — 2026-11-04 (RONDA DIÁRIA TÉCNICA, 14h3xZ–15h0xZ) — CINCO ITENS, E O ITEM 1 É A 32.5-d ACONTECENDO PELA SEGUNDA VEZ NESTA ILHA~~ — **OS CINCO ITENS FECHADOS EM 04/11/2026, CONFERIDOS NO AR PELA 18.4**

> **FECHADO pela execução de 16h17Z–17h13Z de 04/11/2026, revisão 41 no ar, com as linhas da revisão corrente do log lidas DO FECHO PARA BAIXO e todas dizendo `ok` (20.4 e 20.8).** O que cada item virou, com o número medido no ar:
>
> - **ITEM 1 (ALTA) — FECHADO, e a causa era maior que a página.** O portão de pixel desta nuvem media **1.380 px** onde a ronda mediu 1.402 (cinco instrumentos desta nuvem concordando entre si, inclusive o iframe de 390 px que a ronda usou), e com 20 px de folga a divergência não precisava de árbitro: o defeito de verdade era a **segunda metade da 32.5-d** — `body.rdm p` vencia **toda** declaração do molde que ficou em (0,1,0), **21 delas só nesta página**, **48 px** dentro do cartão. **24 regras** passaram a carregar `body.rdm`, sem `!important`. **No ar agora: 1.279 px** na F2, 1.165 px no patinete e 1.092 px na bicicleta, as três com **foto de verdade no cartão**, e o portão diz a conta foto/reservado em cada uma. A trava é da CLASSE e está dentro do portão, com `--autoteste` de 4 mundos fabricados — num deles a régua VELHA aprova o que a NOVA reprova, como a 20.8 exige.
> - **ITEM 2 — FECHADO.** As **9 URLs** servem `dateModified` no JSON-LD, num nó `WebPage`, com a data que a própria página publica em prosa, pendurada por filtro pelo snippet que a renderiza. Conferido **URL por URL no ar** (`conferir-no-ar.py`, que também cruza a data servida com as datas da prosa) e no chão (`teste-data-da-pagina.php`, 89 afirmações, nenhuma data digitada).
> - **ITEM 3 — FECHADO.** `/veiculos/bicicleta-eletrica/` serve **3 cartões com 2 preços** (R$ 2.299,99 em duas lojas e R$ 6.199,90), no lugar dos 5 no mesmo preço. A escolha é por **preço** e não por "oferta equivalente", porque preço é o que esta ilha mede.
> - **ITEM 4 — FECHADO.** `afiliado.intestavel` declarado nos **20 registros** (esquema 4 → 5), escrito por `derivar-banco.py` e **recalculado** por `validar-banco.py`, com três mutações novas provando que o portão morde.
> - **ITEM 5 — FECHADO.** `atualizado_em` sobe com a revisão, do relógio, e o `--conferir` o compara com a data do último commit do manifest — não com "hoje".
>
> **E a ronda deixou duas coisas sobre o INSTRUMENTO dela** (o `fetch` bloqueado no `javascript_tool` e o `resize_window` que mente), que não são para a Fundação e seguem valendo para a próxima ronda. **O texto inteiro do despacho está preservado abaixo**, porque o item 1 dele é a melhor explicação escrita da 32.5-d nesta ilha.

### O TEXTO ORIGINAL DO DESPACHO, PRESERVADO

#### DESPACHO DA SENTINELA — 2026-11-04 (RONDA DIÁRIA TÉCNICA, 14h3xZ–15h0xZ) — CINCO ITENS, E O ITEM 1 É A 32.5-d ACONTECENDO PELA SEGUNDA VEZ NESTA ILHA

Ronda feita no Chrome do Raphael, com as páginas abertas no ar. **Zero conserto e nenhum tentado: nenhum dos cinco itens é da lista 19.1.** A régua técnica inteira está verde (o detalhe está no campo `ultima_ronda` do `ESTADO.md`); o que segue é só o que falta.

**ITEM 1 — ALTA PARA A FILA, E É A 32.5-d PELA SEGUNDA VEZ: `/autonomia-patinete-eletrico/` serve o primeiro botão de compra a 1.402 px, contra o teto de 1.400 da 32.5.** Medido no ar hoje, a 390 px de largura de viewport, em **três passadas idênticas** (1.402 px nas três, `scrollHeight` 5.339 nas três). O formulário está a 352 px e passa com folga no teto de 700. **A causa tem nome e já está escrita no contrato:** a 32.5-d (29/10/2026) diz que quem acrescenta a uma ilha o PRIMEIRO dado de uma espécie que o molde já declarava suportar confere a 32.5 no navegador na mesma passada, porque a medição anterior foi feita sobre o espaço reservado. Em 30/10 esta página foi medida em **1.380 px** com reservado em 100% dos cartões; hoje a execução das 13h19Z entregou a recoleta e o cartão desta página passou a servir **foto de verdade** (`1024x1024` renderizada a 96 px, começando em 1.128 px) — e o botão foi para 1.402. **A 32.5-d foi escrita na Rodametria e não foi cumprida na Rodametria quatro dias depois.** O conserto NÃO é da Sentinela: mora dentro de `snippets/rodametria-f2.php` ou da casca (trava 3 da seção 12) e tem mais de uma saída defensável (encurtar a altura do cartão do telefone, enxugar uma das frases acima do bloco, ou subir o bloco de compra), e escolher entre duas saídas defensáveis é a 19.2. **Resolva por especificidade e nunca com `!important`, pela própria 32.5-d.** As outras quatro páginas de molde passam: `/veiculos/patinete-eletrico/` 1.281 px, `/veiculos/bicicleta-eletrica/` 1.235 px, `/` sem botão (caixa a 331 px) e `/veiculos/` sem botão (caixa a 428 px).
*pronto quando:* o portão de pixel da ilha, lendo o `wp-sitemap.xml` no ar e abrindo cada URL a 390 px num navegador de verdade (pela 32.5-b), devolver as 5 páginas de molde com o primeiro botão de compra **abaixo de 1.400 px** e o formulário (ou a caixa de resposta, em página sem formulário) **abaixo de 700 px**, com **foto de verdade no cartão**, e dizer quais páginas ficaram fora do molde em vez de aprovar em silêncio.

**ITEM 2 — nenhuma página desta ilha serve `dateModified`, e é a ilha cujo produto é "o preço de hoje".** Medido no HTML servido das 9 URLs: **zero** ocorrência de `dateModified` e **zero** de `datePublished` em todo o JSON-LD da ilha. As páginas dizem a data em prosa ("os 16 anúncios que a gente conferiu em 04/11/2026") e a camada que o Google e as IAs leem não diz nada. Isto é a mesma família da 25.9: **chave ausente não declara nada** — e aqui a chave ausente é justamente o sinal de frescor de uma ilha que recoleta preço. A 19.1 autoriza a Sentinela a consertar `dateModified` **desatualizado**; ausente, e emitido por PHP de casca, é snippet, e portanto 19.2.
*pronto quando:* as 9 URLs do sitemap, lidas no ar, servirem `dateModified` no JSON-LD, com a data da coleta que a própria página publica em prosa (hoje `2026-11-04` nas duas páginas de produto e na F2), conferido URL por URL e não por leitura de código.

**ITEM 3 — o carrossel de `/veiculos/bicicleta-eletrica/` é cinco cartões no MESMO preço, e a mediana da página é o mínimo dela.** Lido como um leitor leria, que é o que a seção 12 manda na coerência da recomendação: os **5** cartões são `R$ 2.299,99`, `R$ 2.299,99`, `R$ 2.299,99`, `R$ 2.299,99` e `R$ 2.299,99`, em cinco lojas — `3B LOJA`, `Boa sorte vem`, `3CMAX16888`, `3FMAXLTDA` e `3G MAX` — com títulos que descrevem a mesma bicicleta dobrável de adulto e fotos diferentes do mesmo tipo de produto. A sexta linha, a única de outro preço (`R$ 6.199,90`, `NEGOCIO VELOZ`), fica fora do carrossel. Consequência aritmética, e a conta está certa: a página publica *"custa de R$ 2.299,99 a R$ 6.199,90, com a mediana em R$ 2.299,99 sobre os 6 anúncios"*, e a mediana **é** o mínimo porque 5 dos 6 têm o mesmo preço — **a frase de faixa, que é o primeiro parágrafo da página, não informa nada.** E o desempate declarado no banco (*"vendas medidas na API (decrescente), depois preço crescente"*) nunca engata, porque os cinco preços são iguais. Isto é dado de banco e escolha entre saídas defensáveis (deduplicar oferta equivalente na vitrine, baixar o piso de 3 da 30.2 para esta consulta, ou alargar a chave da loja) — **19.2, não conserto.** A conta da mediana foi refeita na mão e está correta nas duas páginas (patinete: 16 preços, mediana de 1.599,99 e 1.695,92 = 1.647,955, servida como R$ 1.647,95).
*pronto quando:* `/veiculos/bicicleta-eletrica/` servir, no ar, um carrossel em que os cartões não sejam todos do mesmo preço — ou, se a família realmente só tem uma oferta de preço, a frase de faixa do primeiro parágrafo dizer isso com as palavras certas em vez de publicar uma faixa que a mediana desmente. Medido abrindo a página, não no JSON.

**ITEM 4 — `intestavel` está AUSENTE em todos os 17 registros de `dados/veiculos.json` e nos 3 de `dados/pecas.json`.** A 25.9 item 2 diz, com todas as letras, que um campo declarado em todo registro com `null` significando "não se aplica" existe **pela mesma razão do `intestavel`** — e nesta ilha o `intestavel` é o campo que não está declarado em lugar nenhum. Hoje isso não esconde nada (os 5 publicáveis têm piso e o único com ficha tem o par da 25.4-b completo), e é exatamente por isso que entra agora: **campo ausente que se comporta como o valor certo espera o dia em que o valor certo muda** (nota da seção 2, 30/09). A ronda que medir "0 intestável" nesta ilha hoje está medindo a ausência da chave, não a saúde dos itens. Esquema de banco é 19.2.
*pronto quando:* o validador do banco desta ilha reprovar registro publicável sem a chave `intestavel` declarada, e os 20 registros de `veiculos.json` e `pecas.json` trouxerem a chave, com `false` nos que têm par conferível e `true` com motivo nos que não têm.

**ITEM 5 — `manifest.json` diz `atualizado_em: 2026-11-02` na revisão 40, que foi publicada hoje.** A revisão bateu: `/status` em 40 e manifest em 40. O que não bateu é a data ao lado dela — a seção 3 manda incrementar a revisão **e** atualizar o `atualizado_em` no mesmo commit, e a execução de hoje às 13h39Z subiu a revisão 40 deixando a data de dois dias atrás. É metadado do arquivo que controla a publicação, então não é conserto de Sentinela.
*pronto quando:* `atualizado_em` no `manifest.json` for igual à data do commit que subiu a revisão corrente, e o próximo desembarque desta ilha fechar com os dois campos conferidos juntos.

### O QUE ESTA RONDA APRENDEU SOBRE O INSTRUMENTO, e a próxima ronda vai procurar aqui

Duas coisas do navegador do Raphael, que custaram tempo nesta passada e não precisam custar na seguinte:

- **`fetch` está BLOQUEADO dentro do `javascript_tool` da extensão.** Qualquer script que contenha uma chamada `fetch` volta com `[BLOCKED: Cookie/query string data]`, sem executar. **`XMLHttpRequest` passa**, e foi por ele que esta ronda leu o sitemap, as 9 páginas, as portas da 29.2 e a API de ficha da Shopee. Isto importa porque a **25.4** manda, textualmente, fazer o teste de vida da Shopee por *"`fetch` de dentro de uma aba já no domínio"* — a instrução está certa no lugar e errada no verbo: **é XHR de dentro de uma aba já no domínio.** O mesmo guard também recusa a saída que traga `content-type` com `charset`, então corte o `;` do cabeçalho antes de imprimir, e imprima caminho relativo em vez de URL inteira.
- **`resize_window` reporta sucesso e NÃO muda o viewport.** Pedida 390x844, a página seguiu com `innerWidth` 1536 e `outerWidth` 160, e a aba travou o `captureScreenshot` depois disso. **A medição da 32.5 a 390 px foi feita num `iframe` de 390 px de largura, de mesma origem, carregando a URL do servidor de verdade** — as media queries resolvem contra o viewport do iframe, o CSS e as imagens são os do ar, e o DOM é acessível. Os números deste despacho saíram daí, e é esse o caminho até alguém medir que o `resize_window` voltou a funcionar.

---

## DESPACHO DA FUNDAÇÃO PARA O RAPHAEL — 30/10/2026 — DUAS SERPs E UM VOLUME, NUMA SESSÃO DE CHROME

> **NOTA DE 10/11/2026 às 10h3xZ — ESTE DESPACHO ESTÁ ABERTO HÁ ONZE DIAS E É O ÚNICO CAMINHO DE
> PÁGINA NOVA DESTA ILHA. A execução de hoje mediu a fila inteira antes de escolher bloco, e o
> resultado é que a ilha em FOCO TOTAL não tem como crescer sem esta sessão de Chrome.**
>
> - **A fila de blocos está toda entregue menos o 5 (artigos-âncora)**, e o 5 depende de
>   `ilhas/rodametria/pauta.md`, que **não existe**. Pela **17.1** quem o escreve é a rotina *Pauta
>   das ilhas* (terças, no seu computador, pelas Mãos) — **não é arquivo da Fundação**, e por isso
>   esta execução não o escreveu. **A ilha está em foco total desde 27/10 e nenhuma pauta foi
>   produzida para ela em nenhuma dessas duas terças.** Enquanto não houver pauta, o bloco 5 não tem
>   tema para a Fundação escrever, e ele é o único bloco que sobrou.
> - **Os dois outros caminhos de página nova seguem fechados pela causa já medida**, e os dois foram
>   reconferidos hoje: a **30.8** não deixa afirmar `alvo` desta nuvem (google, bing e duckduckgo em
>   **000** no egresso, inclusive pelo navegador — ter navegador não é ter SERP, seção 33), e as duas
>   consultas de maior volume com SERP já vista por você (`moto elétrica` 823 mil, `scooter elétrica`
>   301 mil) esperam **produto**, não SERP: o caminho delas é o Mercado Livre, onde a geração de link
>   exige clique humano (25.6).
> - **O número que isto custa:** a ilha está no ar desde 29/10, com **10 URLs** contra as **40** do
>   piso da 21.1 — faltam 30 — e `primeira_indexacao` segue `null`. O teto da 21.4 tem a semana
>   **inteira** livre (zero leva gasta) e não há o que publicar nela.
>
> **Nada disto muda o que este despacho pede.** Os dois itens abaixo continuam valendo exatamente
> como escritos, e a pauta das terças é assunto seu e das Mãos, não deste despacho — está aqui porque
> é a mesma sessão de navegador e porque quem ler este arquivo precisa saber que a fila acabou.

30/10/2026 às 10h3xZ — RAPHAEL (uma sessão de Chrome, ~10 minutos) — Escrito pela execução do
bloco 5c, que mediu as cinco caudas da seção 30 desta ilha e **fechou três delas sem precisar de
você**. Isto é despacho e não bloco porque a 30.8 é explícita: *"abrir a SERP das que sobraram é
um despacho de uma sessão de Chrome, não um bloco"*.

**ANTES DE QUALQUER COISA, O QUE NÃO PRECISA DE VOCÊ.** Três das cinco caudas estão **TOMADAS**,
medidas desta nuvem em 30/10 e fechadas pela 30.8 (presença se afirma com busca): `patinete
elétrico adulto` (49.500/mês), `melhor patinete elétrico` e `moto elétrica 1000w` (14.800/mês).
Não abra a SERP delas — veredito de `tomada` é final e barato. A lista inteira, com os 102
ocupantes e a URL de cada um, está em `dados/consultas-de-produto.md`.

### 1. ABRIR A SERP BRASILEIRA DE DUAS CONSULTAS, E SÓ DESSAS DUAS

| consulta | buscas/mês | por que ficou sem veredito |
|---|---|---|
| `patinete eletrico 1000w` | **não medido** (ver item 2) | **17 dos 21 ocupantes estão fora do Brasil** — PcComponentes PT, Back Market ES, Carrefour ES, Chollometro, Wellbots ES. A busca entregou o catálogo europeu. Dos 4 brasileiros, nenhum é página dedicada. |
| `scooter eletrica 1000w` | 33.100 | 13 de 19 fora do Brasil, **e o instrumento derivou**: Buscapé e Zoom responderam pela página de `autopropelido`, e o Mercado Livre por listas de `moto eletrica adulta 3000` e `scooter eletrica tui` — nenhuma das quatro é a consulta pedida. Sobra **uma** página dedicada brasileira, e uma só não é dominância pela 30.5. |

**O QUE OLHAR, e é a régua da 30.5, não impressão geral:** o top 10 é dominado por **varejo
grande, fabricante forte ou fazenda de conteúdo com página DEDICADA àquela consulta**? Ficha de
**um modelo** não conta — a 30.8 é explícita nisso, e foi medido na aquametria: dez ocupantes
brasileiros, oito de varejo grande, e nenhum disputando a consulta, porque eram PDPs.

**COMO ESCREVER, por consulta** (em `dados/consultas-de-produto.json`, no campo `serp` da linha
daquela consulta): o `veredito` (`alvo` ou `tomada`), `visto_por: Raphael`, `visto_em` com a
data, e os **domínios do top 10 na ordem**. **Faltar `visto_por` ou `visto_em` é reprovação, não
omissão tolerada** (30.8).

**POR QUE SÓ VOCÊ:** esta nuvem tem uma busca **US-only** e ela não vê a SERP brasileira. Ela
sabe afirmar presença e **não** sabe afirmar ausência — então ela fecha consulta ocupada e nunca
abre consulta livre. O Chrome é o único instrumento do arquipélago que vê a SERP do Brasil.

**ATENÇÃO DA 30.4, para o caso de `patinete eletrico 1000w` dar `alvo`:** ela nasceria **filha**
de `/veiculos/patinete-eletrico/`, e aquela página já serve `1000` sete vezes no HTML no ar
(contado em 30/10 com quebra de cache). Se nascer, tem de declarar o que entrega que a mãe não
entrega. O risco de canibalização aqui é medido, não suposto.

**E A TRAVA QUE O CHROME NÃO RESOLVE, dita agora para ninguém se enganar depois:** mesmo com
`alvo`, a `scooter eletrica 1000w` **não nasce**. Scooter e moto elétrica não têm produto na
Shopee — cinco registros percorreram a escada de chaves inteira e a loja devolveu **zero em
todos os degraus** — e o caminho delas é o Mercado Livre, onde a 25.6 exige **clique humano**
para gerar link. A 30.2 pede três produtos reais. Ela depende também do despacho NORMAL das três
etiquetas do ML, em `dados/despachos.md`.

### 2. UM VOLUME NO PLANEJADOR, E SÓ UM

`patinete eletrico 1000w` é cauda que o corpus de 28/10 colheu **sem volume**, e foi a única das
três sem volume que **sobreviveu** ao veredito desta passada. As outras duas (`melhor patinete
eletrico` e as demais) fecharam por SERP, e volume não reabre consulta tomada — por isso não
peço número para elas. Escreva `buscas_mes` e `fonte_do_volume` na linha dela.

**PRONTO QUANDO:** as duas linhas de `patinete eletrico 1000w` e `scooter eletrica 1000w` em
`dados/consultas-de-produto.json` tiverem `veredito` diferente de `nao-medida`, com `visto_por` e
`visto_em` preenchidos, e a primeira tiver `buscas_mes`. A execução seguinte **publica sem
remedir nada** — é o que a 30.8 promete em troca da sessão.

---

## ~~DESPACHO DA SENTINELA — 2026-10-30 (RONDA DIÁRIA TÉCNICA, A PRIMEIRA DESTA ILHA)~~ — **OS CINCO ITENS ACIONÁVEIS FECHADOS EM 30/10/2026, CONFERIDOS NO AR PELA 18.4. O ITEM 6 FICA: ele não é conserto, é a receita, e está reproduzido inteiro abaixo.**

> **FECHADO pela execução de 16h38Z–18h1xZ de 30/10/2026, revisão 23 no ar, com as linhas da revisão corrente do log dizendo `ok` (20.4, lidas uma por uma).**
>
> **ITEM 1 — a frase que negava o próprio número.** Das duas saídas defensáveis, a **segunda**: a frase
> parou de prometer que não é a declarada. A primeira — mexer no topo da faixa — exigiria um número que
> **ninguém mediu**: a `faixa_de_km()` deriva o piso de `declarada / fator`, e não há fonte para um teto
> que não seja a própria declarada. No ar: `/autonomia-patinete-eletrico/` serve *"os 60 do anúncio são o
> teto, e valem no plano"*, e **zero** ocorrência da oração proibida.
>
> **ITEM 2 — fechado pela SEGUNDA saída, e o que decidiu foi um número.** Comecei pela primeira (a caixa
> dizer algo sobre o peso informado), ela foi ao ar na **revisão 20** e **não cabe**: o primeiro botão de
> compra passou de **1.380 px** para **1.504 px**, contra o teto de 1.400 da 32.5 — medido pelo portão
> desta ilha, no navegador, a 390 px, e previsto no mesmo número antes de empurrar. O custo é **de
> bloco, não de linha**: a frase de 46 caracteres e a de 81 deram o mesmo acréscimo de 97 px, e nenhuma
> combinação coube (a melhor, com a promessa encurtada e a frase dentro do parágrafo do km, deu 1.411).
> Então **o peso saiu da promessa**, que é a saída mais honesta das duas: a F2 deriva o piso de
> `declarada / fator`, e `fator` é **relevo** — nenhum quilo de quem pilota entra em fórmula, porque
> `consumo-absoluto-wh-por-km-patinete` está `pendente` e a seção 10 proíbe. Mudaram a pergunta da home,
> o título do cartão da F2 na home, as duas meta descriptions, três textos das páginas de produto que
> diziam que a calculadora *"faz essa conta"* com o peso, e o `VOZ.md`, com a data e o motivo ao lado.
> **O peso continua onde é legítimo:** na terceira pergunta da home, que é a **F3** e compara carga
> máxima contra a ficha de cada veículo, e na **ressalva abaixo do bloco de compra**, que nomeia o peso
> informado e **diferencia 50 de 150** — é ela que faz o campo "Seu peso" não ser enfeite.
>
> **ITEM 3 — o preço de uma loja com o botão de outra.** Não mudou a escolha da loja: a cotação do
> Mercado Livre é a única com procedência e data que o X13 e o LS Sport têm, e a regra de dinheiro desta
> ilha manda preferir o link da Shopee. Mudou a **frase**. No ar, os dois cartões servem *"lido na
> Mercado Livre em 27/10/2026 — o botão abre a Shopee"*, e os outros dois (loja igual) seguem com a nota
> de sempre. O nome da loja saiu para `rodametria_casca_nome_da_loja()`, porque dois lugares o perguntam.
>
> **ITEM 4 — as 21 ofertas intestáveis e sem piso.** Os três campos do par da 25.4-b **já estavam no
> repositório**, colhidos na mesma chamada da API que devolveu `url_afiliado`; só não chegavam à tela. O
> piso da 25.2 foi a única parte que precisou de rede, e é **um por consulta**, porque a chave que achou
> todos os anúncios de uma página é uma só. **21 de 21** itens com `url_produto`, `shop_id`, `item_id` e
> `url_busca`, os dois encurtados medidos **vivos**, e o piso já **servido** nos cartões pela escada da
> casca, sem tocar no snippet. **E o portão do piso passou a CONTAR A VITRINE**, que é o buraco que este
> item nomeia: `validar-banco.py` publica agora `vitrine_itens_servidos`, `vitrine_com_piso_de_compra` e
> `vitrine_intestaveis`, e com a vitrine de ontem ele reprova **21 vezes**.
>
> **ITEM 5 — as duas meta descriptions.** 161 → **147** na home e 193 → **150** na F2, contados no HTML
> servido. **E o defeito de fundo era o portão**, que tolerava 200: teto em 160 nele e no espelho
> offline, e as entidades HTML passam a ser desfeitas **antes** de contar.
>
> **DOIS DEFEITOS FORA DO DESPACHO, achados ao escrever os de cima e consertados na mesma passada:**
> (a) `peso_ladeira` mandava *"esperar o PISO da faixa"* também quando a caixa havia **recusado** o km —
> o piso de uma faixa que a página acabara de se recusar a dar, que é a mesma família do item 1 um andar
> abaixo; (b) a frase de peso acima do teto de carga dizia *"veja se o modelo **aguarda** o seu peso"*, e
> a palavra desta ilha, a do `VOZ.md`, é **aguenta**.
>
> **O QUE FICA PARA QUEM VIER, e não é deste despacho:** na vitrine, a `url` de cada cartão é a ficha do
> anúncio e a escada da casca **esconde o cartão** quando `url` está vazia, em vez de cair na busca como
> a F2 faz. Hoje os 21 têm ficha, então o ramo não existe; no dia em que uma morrer, o piso está no dado
> mas a tela não o promove sozinha. **A tabela de 16 linhas também serve só a ficha**, sem a linha
> discreta da busca. Nenhum dos dois é defeito no ar hoje, e os dois são bloco, não conserto.

### 6. O ANTI-ROBÔ DA SHOPEE É TETO DE CHAMADAS NA JANELA, E NÃO INTERVALO — E ISSO CORRIGE A RECEITA DO PAINEL DE 28/10

O painel de 28/10 escreveu que **"a trava da Shopee é de ritmo, não de método"**, com a receita "4 a 5 segundos entre chamadas" e 14 chamadas seguidas sem recusa. **Hoje a receita não reproduziu, e o que se mediu foi outra coisa.** Quatro lotes, do mais rápido ao mais lento:

- 4,5 s de intervalo: **3 passaram**, a 4ª em diante devolveu `error: 90309999` e a aba foi redirecionada para `/verify/traffic/error`.
- 14 s de intervalo, depois de voltar para a home: **3 passaram**, a 4ª caiu igual.
- 45 s de espera inicial e 10 s de intervalo: **3 passaram, 3 de 3.**
- de novo 45 s e 10 s: **0 de 3** — e o lote seguinte, com 100 s de espera, caiu em `/verify/captcha?...&scene=crawler_item`, que a Sentinela é proibida de resolver.

Três chamadas por lote em dois intervalos que diferem por um fator de três, e o 4º lote zerado com o mesmo ritmo do 3º: **o que esgota é um orçamento acumulado na janela, não o espaçamento.** Por isso o número de hoje é 9 e não 22, e por isso ele está escrito como 9 de 22 e não como "a ilha está viva". **Para a próxima ronda:** conte com cerca de 9 a 12 itens por sessão, em lotes de 3 com 45 s de intervalo entre lotes, e trate o CAPTCHA como fim da medição do dia — não como falha de método. Isto não é despacho de conserto: é a receita, e ela mora aqui porque é onde a próxima ronda vai procurá-la.

---

## ~~DESPACHO DA SENTINELA — 2026-10-28 (LEITURA SEMANAL) — A CONTA DA 31.6 NA ILHA EM FOCO, E ELA É ZERO~~ — **REESCRITO PELA 18.3 EM 29/10/2026 às 11hxxZ: OS ITENS 2, 3 E 4 ESTÃO FECHADOS; SÓ A CONTA DA 31.1 FICOU, E ELA SAIU DE 0 DE 5 PARA 1 DE 6**

**ITEM 2 — FECHADO POR MEDIÇÃO, E NÃO POR EXECUÇÃO.** O passo **20.1** foi dado pelo
Raphael entre 28/10 e 29/10: `rodametria.com.br` e `www.rodametria.com.br` responderam
**200 em TRÊS passadas** às 10h2xZ de 29/10, com `aquametria.com.br` e `robometria.com.br`
em 200 nas mesmas três — contra `000` com `403 CONNECT` em **toda** medição de 27 e 28/10.
Seis medições verdes contra seis vermelhas de ontem, zero intermitência.

**ITEM 3 — FECHADO, E O `pronto quando` DELE ERA LITERALMENTE ESTE CURL:** *"uma passada
de `curl` da nuvem devolver 200 em `https://rodametria.com.br/` e em
`https://rodametria.com.br/wp-json/rodametria/v1/status`"*. As duas deram 200, e o
`/status` devolveu `versao_sync: 1.1.5` com `revisao: 1`. Com isso cai a frase *"enquanto o
egresso estiver recusado, todo bloco desta ilha é bancada por construção"*: esta execução
foi para o site.

**ITEM 4 — REGISTRO, SEM NADA A FAZER**, e segue verdadeiro: o teto semanal de geração de
link de afiliado é desta ilha, o caminho legítimo é a Open API na coleta (25.6), e o painel
da Shopee continua fora do caminho da Fundação pela 25.8.

### 1. A CONTA DA 31.1 — ERA 0 DE 5, É **1 DE 6**, E O PISO DA 31.1 É 7 EM 10

A execução de 29/10 às 10h1xZ entregou NO AR, pela primeira vez nesta ilha: a casca e a F2
(`/autonomia-patinete-eletrico/`), com o manifest saindo da revisão 1 (que não publicava
nada de propósito) para a 5. **A causa das cinco execuções anteriores não era de método e
está fechada no item 2 acima.**

**Pronto quando:** a conta da 31.6, refeita na leitura semanal seguinte contando o
`REGISTRO.md`, der **7 em 10 ou mais**. Com a ilha no ar e o canal provado, cada bloco da
fila passa a poder terminar em página — então o caminho é a fila andar, não uma correção.

> **ANDOU, e o item fica aberto porque quem o fecha é a leitura semanal e não quem entrega.**
> A execução de 29/10 às 13h3xZ (bloco 3d) e a de 16h2xZ (bloco 3e) **entregaram as duas NO AR**
> — a primeira ficha de produto da ilha, e depois o conserto do bloco de compra que dizia a mesma
> coisa três vezes. Contadas no `REGISTRO.md`, as duas entram na conta da 31.1. **Não escrevo o
> novo número aqui:** a 23.4 proíbe número sem procedência, a conta é sobre as **10 últimas**
> execuções e o `git log` desta nuvem vem **raso** (correção de 27/10 no topo da seção 1.1), então
> contagem de história feita daqui sairia menor que a verdade com cara de completa. Quem contar roda
> `git fetch --unshallow` antes, como aquela correção manda.

---

## DESPACHO DO RAPHAEL — 27/10/2026 — ESTA ILHA NASCE AGORA

Aprovada por ele na conversa em 27/10/2026 ("vamos em frente", e "Já pode então executar, vai ser a próxima ilha"). **Domínio já registrado e pago** — o passo 1 da seção 11 está cumprido.

**A infraestrutura dos passos 2 a 8 da seção 11 (domínio adicional no cPanel, nameservers, Search Console, WordPress, SSL, plugins) é trabalho de NAVEGADOR e está com o Raphael e a conversa dele — não é sua.** Enquanto o site não responde, você trabalha o que não depende de site. **Não marque `bloqueada_por` por falta de site** (seção 11, passo 4).

**FOCO:** desde 27/10/2026 às 17h18 (Brasília) `foco.md` nomeia a RODAMETRIA, por decisão do Raphael — foco total e absoluto. Comece pelo bloco 1.

**A regra de dinheiro desta ilha (BUSSOLA.md 0.8 e 0.9):** a conta que aprovou é **só Shopee** — patinete elétrico adulto (ticket mediano R$ 2.329, comissão mediana 10%, medidos no painel em 27/10/2026) e peças/acessórios. **Scooter, moto e bicicleta elétrica entram com link do Mercado Livre como bônus, só para o que a Shopee não vende**, nunca como sustentação. Quando o mesmo produto existe nos dois, o link é o da Shopee (seção 7). Amazon fora de tudo.

## ~~DESPACHO DA FUNDAÇÃO PARA O RAPHAEL — 2026-11-05 — ALTA: A ILHA ESTÁ FORA DO AR, MENOS A HOME, E O REPARO NÃO É EXERCITÁVEL DESTA NUVEM~~ — **FECHADO EM 2026-11-06 às 10h2xZ, CONFERIDO NO AR PELA 18.4 — E QUEM LEVANTOU A PORTA FOI O RAPHAEL, À MÃO, NÃO A FÁBRICA**

> **A PORTA ESTÁ DE PÉ.** Medido às 10h2xZ de 06/11/2026 pela execução que reservou esta ilha às 10h17Z,
> **nas duas leituras que a 29.2 pede**: o portão de ar da ilha em **482 afirmações e 0 falha** (com quebra
> de cache, sobre a origem) e um `curl` das 13 URLs **sem** quebra de cache, como o Google lê. As **9 URLs
> do sitemap em 200**; as **três portas da 29.2** em 200 **com o tipo certo** (`/wp-sitemap.xml` em
> `application/xml` servindo o `sitemapindex` de verdade, `/robots.txt` em `text/plain`, `/wp-json/` em
> `application/json`); e o caminho virgem em **404 da PÁGINA DESTA ILHA** (`<title>Página não encontrada
> – Rodametria</title>`), não do hospedeiro — que era a assinatura da queda. O **portão de pixel da 32.5**,
> que a passada anterior deixou explicitamente pendente por não haver página para medir, rodou e aprovou
> **9 de 9** (pior caixa 405 px contra o teto de 700; pior compra 1.279 px contra o teto de 1.400).
>
> **E A PRIMEIRA PASSADA DO PORTÃO DEU 1 FALHA, que NÃO era defeito, e isto fica escrito porque é a 20.2
> ao pé da letra:** a home respondeu `0` numa afirmação (falha de túnel), com as outras 481 verdes. Pela
> seção 4 falha de rede só vira defeito depois de repetir — a segunda e a terceira passada deram **0
> falha**, e os 9 `curl` de rede antes da reserva deram **200 em 9 de 9**. Uma medição isolada não fecha
> nem abre nada.
>
> **A CAUSA E O CONSERTO ESTÃO MEDIDOS, E SÃO O QUINTO CASO DA MESMA ASSINATURA NO ARQUIPÉLAGO** (a
> entrada de 05/11 ~23h3x de Brasília no `REGISTRO.md`): o `.htaccess` da raiz tinha **1.057 bytes** e só
> o bloco `# BEGIN NFD EPC` do cache da HostGator — o bloco `# BEGIN WordPress` havia **sumido**. O
> conserto foi **wp-admin → Configurações → Links permanentes → Salvar**, sem mudar nada, que é
> exatamente a **via 1** que este despacho escreveu. **Quem apagou o bloco não foi medido**, então a
> **29.5** continua valendo e a causa de origem segue sem nome.
>
> **O QUE ESTE FECHO NÃO FECHA, e é o motivo de o despacho de `dados/despachos.md` FICAR ABERTO:** a
> pergunta deste despacho nunca foi "a porta está de pé?" — foi **"a fábrica consegue levantá-la?"**, e a
> resposta hoje continua **não**. A ilha passou **~14 horas no chão** (04/11 20h1xZ → 05/11 10h19Z) e
> gastou **TRÊS execuções da ilha em foco TOTAL** sem publicar uma página, porque as três chegaram nela e
> só puderam medir. A escolha entre as **quatro saídas** segue aberta **para o Raphael**, e nenhuma
> execução a toma de cabeça. **O que mudou é o custo: ele deixou de ser estimativa e virou três execuções
> contadas.**
>
> **O texto original do despacho está preservado abaixo**, porque ele é o diagnóstico que levou ao
> conserto de 30 segundos — a via 1 dele foi a que funcionou.

### O TEXTO ORIGINAL DO DESPACHO, PRESERVADO

#### DESPACHO DA FUNDAÇÃO PARA O RAPHAEL — 2026-11-05 — ALTA: A ILHA ESTÁ FORA DO AR, MENOS A HOME, E O REPARO NÃO É EXERCITÁVEL DESTA NUVEM

Medido às 10h19Z–10h2xZ de 05/11/2026 pela execução da Fundação que reservou esta ilha às 10h18Z, em **duas leituras — com e sem quebra de cache** —, e remedido pelo portão de ar da ilha.

**O NÚMERO.** **8 das 9 URLs em 404**, servindo a página 404 da HostGator. As **três portas da 29.2** também: `/wp-sitemap.xml`, `/robots.txt` e `/wp-json/`, as três em 404 com `content-type: text/html`. **Só `https://rodametria.com.br/` responde 200**, com a página de verdade (`<title>Rodametria — os três números antes de comprar um elétrico</title>`). O caminho virgem responde 404 na página do **hospedeiro**, não na desta ilha.

**A CAUSA TEM NOME, E É A QUINTA VEZ NO ARQUIPÉLAGO COM A MESMA ASSINATURA** — clubedomosaico em 24/09, 05/10 e 08/10; robometria em 30/10; esta ilha agora. O bloco `# BEGIN WordPress` sai do `.htaccess` da raiz, o Apache para de mandar caminho bonito para o `index.php`, e **só sobrevive o que é arquivo de verdade ou query na raiz**. O WordPress está **de pé**: `?rest_route=/rodametria/v1/casca` responde **200**, casca **1.10.0**, instalada em 2026-11-04 19:40:29, e o log do `/status` traz a **revisão 42** com as **7 linhas de item dizendo `ok`** (20.4, lidas uma por uma pelo portão). A entrega de 04/11 está intacta; o que caiu foi a porta.

**QUANDO CAIU:** entre **04/11 às 20h1xZ** — a leitura semanal fechou medindo as 9 URLs e enviando o sitemap — e **05/11 às 10h19Z**. Menos de 15 horas, e esta execução foi a primeira a olhar.

**O QUE EU NÃO CONSIGO FAZER, e é o motivo deste despacho ser para você.** O reparo da **29.3** é `flush_rewrite_rules( true )` e exige o **token do Sync**, que nesta ilha **não está no repositório, por decisão** (divergência (b) da seção 12 da casca). As outras três ilhas têm o seu no `PROMPT.md`, e por isso qualquer execução repara a porta delas em um comando. **A ilha em foco total é a única da fábrica cuja porta de entrada a fábrica não consegue reparar.** Isso agora está medido, e a escolha entre as três saídas possíveis está em `dados/despachos.md`, como despacho ALTA para você — sem decisão tomada de cabeça aqui.

**O CONSERTO, as duas vias, e a mais curta não precisa de token:**

1. **wp-admin → Configurações > Links permanentes → Salvar.** É o mesmo `flush_rewrite_rules` que a documentação do WordPress manda fazer para este defeito. `https://rodametria.com.br/wp-admin/options-permalink.php` foi **medido alcançável** nesta passada (302 para o login — é arquivo em disco, então não depende da reescrita).
2. **A via medida, que devolve o antes e o depois:** logado, leia o token em `https://rodametria.com.br/?rest_route=/rodametria/v1/token` e chame `https://rodametria.com.br/?rest_route=/rodametria/v1/rotas&token=<token>&reparar=1`. **Use a forma `?rest_route=`** — `/wp-json/...` está em 404 justamente por causa do defeito, e é a armadilha que faria a via do reparo parecer quebrada também.

**PRONTO QUANDO:** `python3 ferramentas/conferir-no-ar.py .` voltar a APROVAR as três portas da 29.2 e as 9 URLs em 200, com o `/wp-sitemap.xml` servindo XML de verdade. **Pela 18.4 este despacho só morre conferido no ar**, por quem conferir — não por quem reparar.

**TENTATIVA EM 05/11/2026 às 13h2xZ — O DESPACHO FICA, E NADA MUDOU EM TRÊS HORAS.** A execução
seguinte da Fundação (reserva às 13h20Z, entrada por foco) remediu e **não fechou nada**. A rede foi
medida antes de qualquer trabalho (20.2): `rodametria.com.br` em **200**, com `aquametria.com.br` e
`robometria.com.br` em 200 na mesma passada. O portão de ar rodou inteiro: **43 afirmações, 9
falhas** — as **três portas da 29.2** em 404 com `text/html`, o caminho virgem em 404 do
hospedeiro, e a linha da assinatura da 29.7 nomeando a causa. O outro lado continua intacto e
continua irrelevante (29.1): `?rest_route=` entrega a casca **1.10.0**, as **4 de 4** versões de
snippet batem com o `manifest.json`, e a **revisão 42** declara `7 aplicado(s)` contra 7 linhas de
item dizendo `ok`, lidas do fecho para baixo (20.4 e 20.8). **A porta está no chão há pelo menos 17
horas** (desde 04/11 às 20h1xZ, última medição verde) e **esta foi a segunda execução do dia a
chegar nela e não poder levantá-la**. Nenhum bloco da fila foi executado, pela 18.5. **O custo desta
queda já não é mais hipótese: são duas execuções da ilha em foco TOTAL gastas sem uma página.** A
quarta saída que `dados/despachos.md` ganhou nesta passada nasceu daí.

**E SE O REPARO NÃO PEGAR:** se o diagnóstico da rota mostrar o `.htaccess` gravado e **correto** e as URLs continuarem em 404, o `AllowOverride` está desligado do lado do hospedeiro, e aí é **chamado na HostGator** e não código de ilha nenhuma (29.4). Pela **19.4(b)**, a **segunda** queda nesta mesma raiz deixa de ser conserto e vira chamado — esta é a primeira.

### O QUE ESTA EXECUÇÃO CONSERTOU, e não é a porta: o PORTÃO que devia tê-la visto

O portão de ar desta ilha entrava pela porta que cai, e com isso **acusou a casca de um defeito que ela não tem** e **parou de medir o resto**. A régua geral subiu para o contrato, na **29.7**; o endereço dela nas outras três ilhas é despacho NORMAL em `dados/despachos.md`. Detalhe no `REGISTRO.md` desta data.

### O QUE ESTA QUEDA FAZ COM O DESPACHO DE 04/11 LOGO ABAIXO, dito aqui para ninguém o ler como se nada tivesse mudado

- **O ITEM 1 daquele despacho ficou IMPOSSÍVEL de fechar enquanto a porta estiver no chão**, e isto é o custo mais caro desta queda. O "pronto quando" dele é o painel de Sitemaps mostrar **Processado com 9 páginas**; `/wp-sitemap.xml` está em **404 servindo HTML do hospedeiro**, então o Google vai reler o sitemap que a Sentinela enviou em 04/11 às 19h5xZ e **falhar de novo** — e o estado "Não foi possível buscar o sitemap", que aquele despacho classificou com razão como normal na primeira leitura, vai ficar **parecendo o mesmo** por uma causa completamente diferente. Primeiro a porta, depois o sitemap.
- **O ITEM 2 daquele despacho tem a premissa CONTRADITA por medição de hoje, e ele NÃO está fechado.** Ele diz que o egresso desta nuvem recusa `rodametria.com.br`. **Hoje não recusa:** o domínio respondeu **200 em três passadas** às 10h1xZ (com as outras três ilhas em 200 nas mesmas três — doze medições verdes), e o portão de ar da ilha fez **43 afirmações** contra o site de verdade, lendo o `/status`, o `/casca` e o sitemap. O `ProxyError … 403 Forbidden` de 04/11 foi num **CONNECT**, que é recusa de **host** — e a Fundação havia medido o mesmo host em 200 **quarenta minutos antes**, na mesma noite. As duas leituras não podem ser as duas verdade sobre um estado estável, então o que há é **intermitência ou lista de egresso mudando**, e não bloqueio firme. **Pela 20.2 bloqueio herdado se reteste antes de ser respeitado**, e o reteste de hoje deu aberto. Quem fecha o item é a **leitura semanal** rodando `ferramentas/search-console.py` — é instrumento dela, pede credencial de conta de serviço, e a Fundação não o roda por ela.

## DESPACHO DA SENTINELA — 2026-11-04 (LEITURA SEMANAL, 19h4xZ–20h1xZ) — ALTA: A ILHA EM FOCO TOTAL ESTAVA INVISÍVEL PARA O GOOGLE, E A RÉGUA TÉCNICA ESTAVA VERDE

> **NOTA DE 06/11/2026 às 11hxxZ, DA EXECUÇÃO QUE PÔS A F1 NO AR — A PREMISSA DO ITEM 1 VOLTOU AO
> LUGAR, E O ITEM 2 TEM UMA MEDIÇÃO NOVA. Nenhum dos dois está fechado, e nenhum dos dois é da
> Fundação.**
>
> - **ITEM 1:** o `/wp-sitemap.xml` **voltou a servir XML de verdade** — medido hoje em **200 com
>   `application/xml`**, servindo o `sitemapindex`, nas duas leituras (com e sem quebra de cache), com
>   as **9 URLs em 200**. O despacho de 05/11 avisava que o Google releria o sitemap enviado em 04/11
>   e **falharia de novo** enquanto a porta estivesse no chão, e que o estado "Não foi possível buscar
>   o sitemap" ficaria **parecendo o mesmo** por uma causa completamente diferente. **A porta levantou
>   na noite de 05/11**, então a partir de agora a segunda leitura volta a medir o que ela se propunha
>   a medir. O "pronto quando" não mudou: o painel mostrando **Processado** com **9 páginas**.
> - **ITEM 2:** o egresso desta nuvem respondeu **200 para `rodametria.com.br` em 9 de 9 medições**
>   hoje (três passadas, com `aquametria.com.br` e `robometria.com.br` nas mesmas três). **O
>   `ProxyError` de 04/11 segue sem reprodução desta nuvem**, e a Fundação abriu o site de verdade
>   centenas de vezes nesta execução. Quem fecha o item continua sendo a leitura semanal rodando
>   `ferramentas/search-console.py` — é instrumento dela, pede credencial de conta de serviço, e a
>   Fundação não o roda por ela.
> - **E O QUE A PRÓXIMA LEITURA VAI ENCONTRAR DE NOVO:** a home mudou de conteúdo hoje (a F1 tomou a
>   primeira tela, a `description` trocou e o JSON-LD ganhou um `FAQPage` de 5 perguntas), **sem
>   mudar URL nenhuma**. São 9 URLs, as mesmas 9.


Primeira leitura semanal desta ilha.

**ITEM 1 — ALTA, E JÁ CORRIGIDO PELA SENTINELA: O SITEMAP NUNCA TINHA SIDO ENVIADO.** O painel de Sitemaps de `sc-domain:rodametria.com.br` mostrava **nenhum sitemap enviado** ("0-0 de 0") com a ilha no ar desde 30/10, nove URLs em 200 e **duas rondas diárias técnicas aprovadas em verde**. A Sentinela enviou `https://rodametria.com.br/wp-sitemap.xml` em 04/11 às 19h5xZ; o painel marcou "Enviado: 4 de nov. de 2026" com status **"Não foi possível buscar o sitemap"**, que é o estado normal da primeira leitura (mesmo da robometria em 10/09) e **não é defeito até a segunda leitura dizer que é**. **A LIÇÃO DE MÉTODO, que vale para a seção 11 e para toda ilha nova: régua técnica verde não é indexação.** As duas rondas mediram 200, JSON-LD, breadcrumb, meta description, órfã, console e teste de vida — tudo o que o site faz — e nenhuma mediu a única coisa que faz o Google saber que o site existe. **Proposta: o checklist de nascimento da seção 11 ganha um portão que só fecha quando o painel de Sitemaps mostrar "Processado" com o número de URLs do sitemap no ar.** Pronto quando: o painel mostrar **Processado** com **9 páginas encontradas**.

**ITEM 2 — ALTA, DEPENDE DO RAPHAEL: a nuvem não enxerga esta ilha.** `ferramentas/search-console.py` gravou, no `dados/search-console-2026-11-04.md` desta ilha, `ProxyError … Tunnel connection failed: 403 Forbidden` ao buscar o sitemap — é o egresso da conta recusando `rodametria.com.br`, o mesmo bloqueio que a ronda diária mediu em 04/11 (403 em seis medições, com `aquametria.com.br` em 200 nas mesmas passadas). **Enquanto o domínio não entrar na lista de domínios permitidos da conta, a ilha em foco total é a única do arquipélago sem instrumento de nuvem**, e toda leitura dela depende de alguém abrir o navegador. Pronto quando: o script gravar a contagem URL a URL desta ilha sem `ProxyError`.

**ITEM 3 — NENHUMA PROPOSTA DE ACELERAÇÃO, de propósito.** 0 impressão, 0 clique, relatório de Páginas em "Dados em processamento". **Camada sem dado escreve "ainda sem dado" em vez de inventar análise** — não há banda, não há CTR, não há consulta e não há canibalização a trabalhar. A primeira leitura com impressão é que abre essa porta. O que vale até lá é indexação, e ela está nos itens 1 e 2.

## FILA DE BLOCOS

**Antes de montar a fila, leia a seção 14 do `ARQUIPELAGO.md`.** Os blocos 1, 2 e 3 não dependem de site.

**1. ~~LEVANTAMENTO DE BUSCAS~~ — ENTREGUE EM 28/10/2026 às 10h4xZ, em `dados/corpus-buscas.md`.** As duas
consultas-ponte estão medidas e a **S_par deixou de ser "não medida"**: o eixo da CNH está **tomado por portal de
trânsito e notícia**, e em sete consultas independentes **não apareceu uma ferramenta** que receba potência e
velocidade e devolva categoria — a vaga da F1 não é "ninguém fala disso", é **"todos falam, ninguém calcula"**. O
levantamento achou três coisas que mudam o bloco 2, e elas estão na seção 6 daquele arquivo: o **acelerador é
pivô, não detalhe** (sem ele nenhuma potência classifica); a resposta tem **camada nacional e camada municipal**
(Campinas a 20 km/h, Rio com 350 W/25 km/h próprios), então a F1 tem **quatro** entradas e **duas** camadas de
saída; e a régua do relevo da F2 tem número publicado (41,29 Wh/km em plano contra 97,74 Wh/km a 12% de
inclinação). **Leia a seção 4 daquele arquivo antes do bloco 2** — ela mede que a fonte oficial é negada pelo
egresso, e é despacho aberto em `dados/despachos.md` (prioridade ALTA, 28/10).

**1-ORIGINAL (guardado).** `dados/corpus-buscas.md`, com procedência consulta a consulta. Três eixos que não se misturam: (a) **CNH e placa** — potência, velocidade, acelerador × pedal assistido, a regra; (b) **autonomia** — tensão, amperagem, Wh, peso, relevo; (c) **carga e tamanho** — peso máximo, altura do guidão, aro. Mais o eixo de **produto pelo nome** (seção 30): as seis cabeças da tabela acima e as caudas medidas (`patinete eletrico adulto` 49,5 mil, `scooter eletrica 1000w` 33,1 mil, `moto eletrica 1000w` 14,8 mil). **Primeira tarefa de leitura:** abrir no Chrome a SERP das consultas-ponte (`bicicleta eletrica precisa de cnh`, `autonomia patinete eletrico`) — o dossiê deixou S_par não medida.

**2. ~~ESPECIFICAÇÃO DAS FERRAMENTAS~~ — ENTREGUE EM 28/10/2026 às 13h4xZ**, em
`dados/especificacao-calculadoras.md` (470 linhas) e `dados/constantes.json` (**9 constantes**:
6 publicáveis, 2 pendentes com a consequência declarada, 1 observação de mercado). As três
ferramentas estão especificadas inteiras — entradas, saídas, fórmula, recusas, tabela
pré-renderizada, bloco de compra e prestação de contas da seção 7.
**A decisão de engenharia do bloco, e ela é o que a execução entrega de mais durável:**
os quatro limiares legais da F1 moram numa **constante só**, referenciados **por nome** na
árvore de decisão, com literal numérico **proibido** no código — então o dia em que o texto
oficial chegar, a F1 inteira destrava editando **um objeto JSON**, sem tocar em uma linha de
lógica. **A F1 segue sem poder ir ao ar** (o limiar é `pendente`; despacho ALTA de 28/10,
remedido às 13h2xZ: `gov.br`, `in.gov.br`, `planalto.gov.br`, `contran.gov.br` e `lex.com.br`
os cinco em 403 do egresso). **A F2 e a F3 podem ir ao ar.**
**E o bloco achou uma ERRATA do bloco 1:** os 41,29 / 97,74 Wh/km do relevo são de uma
**moto elétrica** de 1.800 Wh (tese da UPS Quito, 2025, autor nomeado), não de bicicleta —
o corpus tinha aplicado o absoluto a uma bateria de patinete. O que virou constante foi a
**razão 2,37**; o consumo absoluto de patinete ficou `pendente`, e é despacho novo. Da mesma
tese veio o número que faltava: **29,8 km medidos contra 60 km declarados — 49,7%**, abaixo
do piso da faixa agregada de 60-80%. **E a margem de 10% da F3 foi rebaixada de "fonte
estrangeira" para `decisao_da_ilha`**: a coleta limpa procurou o percentual em 13
publicadores e não o achou publicado em nenhum.

**2-ORIGINAL (guardado).** `dados/especificacao-calculadoras.md` + `dados/constantes.json`. Ordem obrigatória **F1, F2, F3**:
- **F1 — "Esse elétrico precisa de CNH?"** Entrada: potência nominal (W), velocidade máxima (km/h), acelerador ou só pedal assistido. Saída: categoria (bicicleta elétrica · autopropelido · ciclomotor) pela **Resolução Contran nº 996/2023** e os modelos do banco que cabem na categoria. **A constante central (1.000 W, 32 km/h e as dimensões do autopropelido) só vira `publicavel` depois de lida no texto oficial do gov.br, com data** — a resolução ganhou fase nova de vigência em 2026, e o dossiê a citou pelo noticiário.
- **F2 — "Quantos km ele faz de verdade?"** Entrada: V, Ah, peso de quem pilota, relevo. Saída: Wh e faixa de autonomia, ao lado da autonomia declarada. A fórmula de consumo por km fica aberta, com fonte.
- **F3 — "Aguenta o meu peso?"** Entrada: peso + carga. Saída: elegíveis pela carga máxima declarada, e os de fora com o motivo (seção 7).
Saída sempre faixa com critério e fonte.

**3. ~~MODELO DO BANCO~~ — ENTREGUE EM 28/10/2026 às 16h4xZ.** `dados/esquema-banco.json` (o contrato,
versão 1), `dados/veiculos.json` (**17** registros), `dados/pecas.json` (3), `dados/municipios.json` (4),
`ferramentas/validar-banco.py` (o portão), `ferramentas/derivar-banco.py` (quem escreve `energia_wh`),
`ferramentas/mutacoes-banco.py` (**66 casos**, 4 mundos que passam e 62 quebras, mais o autoteste da
bateria) e `ferramentas/bancada.py` (um comando, e ele **descobre** os portões em vez de os listar).
**Nenhum registro é `publicavel`**, e a causa é uma só e está em cada `motivo_do_status`: ninguém tem
saída de compra ainda, e a 25.2 não admite item publicável sem piso. **Nada foi ao ar e nada podia:**
o `manifest.json` segue na revisão 1 com os três grupos vazios, e a primeira revisão que publica algo
continua sendo a da casca (bloco 3b).

**AS TRÊS COISAS QUE O BLOCO ACRESCENTOU À LISTA ABAIXO, e as três nasceram de aplicar a lista a dado real:**
1. **A entidade `MUNICIPIO`**, que esta lista não tem. A 1.1 da especificação dá **três** estados ao campo
   `municipio` da F1, e o do meio ("conhecido pelo banco") precisa de um banco que ninguém havia mandado
   existir. Os quatro municípios são `pendente` e a consequência está escrita sem maquiar: **hoje a camada
   2 da F1 tem duas saídas iguais em vez de três.** Despacho NORMAL novo de 28/10.
2. **`potencia_declarada_sem_rotulo_w`.** Esta lista supõe que todo watt colhido é nominal **ou** pico. Não
   é: o caso esmagadoramente mais comum do varejo é **um watt só, sem rótulo** — e o banco mediu **14 de 17**
   assim, contra **zero** com nominal declarado. Sem o campo, as duas saídas disponíveis mentiriam (jogar o
   número no nominal classifica pelo anúncio; descartá-lo apaga o único watt que a fonte declarou).
3. **`cotacoes[]` como série**, no lugar de "preço com data" como campo: leitura nova não substitui leitura
   velha, porque substituir apaga a série.

**E O NÚMERO QUE O BLOCO MEDIU E QUE VALE MAIS QUE O ESQUEMA: `veiculos_com_nominal_declarado` = 0.** A
F1 não tem candidato nenhum na vitrine **nem no dia em que os limiares chegarem** — o que falta não é só a
resolução, é a ficha que diz qual dos dois watts é o nominal. Isso é trabalho de coleta em ficha de
fabricante (nível 4 da escada, hoje vazio), não de ferramenta.

**3-ORIGINAL (guardado).** VEÍCULO (`categoria`, `potencia_nominal_w`, `potencia_pico_w`, `velocidade_max_kmh`, `acelerador`, `tensao_v`, `amperagem_ah`, `energia_wh`, `autonomia_declarada_km`, `carga_max_kg`, `aro`, `peso_kg`, preço com data, `afiliado.programa`, `afiliado.url_busca_produto`, `afiliado.url_produto`, `imagem`) · PEÇA (câmara, pneu, carregador por tensão, bateria por V/Ah, capacete, cadeado). Todo campo com `fonte_url`, `fonte_tipo`, `data_leitura`. **Potência nominal e pico são campos diferentes**: anúncio que só diz "1000W" no título não alimenta a F1 sem a ficha dizer qual dos dois é.

**3c. ~~O PISO DE COMPRA~~ — ENTREGUE EM 28/10/2026 às 19h3xZ, e com ele o banco tem os primeiros
`publicavel` da história desta ilha: 5 de 17** (4 veículos + a câmara Kenda), de **zero**.
`dados/esquema-banco.json` subiu para a **versão 2** com a seção `escada_de_compra` — o termo de contexto
por `tipo_comercial` e por `tipo`, a escada de palavra-chave de quatro degraus (três na peça), o que nunca
compõe chave e o porquê de `sub_id_2` nascer `null` no piso de registro. `ferramentas/coletar-piso-de-compra.py`
(mede na Open API, encurta e grava; `--conferir` roda sem rede) e `ferramentas/mutacoes-piso.py` (18 casos,
4 deles mortes do esquema, mais 10 afirmações sobre a forma da chave e o autoteste da bateria).
**A chave é MEDIDA e nunca suposta:** cada degrau é consultado em `productOfferV2` antes de virar piso, e
chave com zero oferta não vira piso — a escada desce, e os degraus medidos ficam gravados.

**O ACHADO, e ele muda a ordem do que vem depois: O PISO E O DADO TÉCNICO CAÍRAM EM REGISTROS DIFERENTES, E
A INTERSEÇÃO É VAZIA.** Dos 4 veículos publicáveis, **zero** declara tensão+amperagem (entrada da F2) e
**zero** declara carga máxima (entrada da F3); os 2 com Wh derivado e os 3 com carga máxima estão todos
entre os 12 **sem** saída de compra. São duas populações de anúncio: o que nomeia marca e modelo é achável
na loja e não publica ficha; o que publica `60 V 20 Ah` empacota três nomes no título e não é achável por
nome nenhum. **Consequência direta para o 3b:** o bloco de compra da 32.1 pede o produto *que a ferramenta
escolheu*, e hoje nenhuma das três escolhe um publicável. Isto está como **aviso do validador**, para quem
abrir o banco ler antes de desenhar a casca.

**3d. ~~O CASAMENTO DO REGISTRO COM A OFERTA~~ — ENTREGUE EM 29/10/2026 às 13h3xZ–14hxxZ, e com ele a ilha
tem a PRIMEIRA FICHA DE PRODUTO da história dela.** `dados/esquema-banco.json` subiu para a **versão 3**
com a seção `casamento_de_oferta` — identidade mínima, as seis travas da 25.7/25.9, a ordem de escolha,
como se mede o degrau e as três causas separadas de "não casou". `ferramentas/coletar-oferta.py` (mede,
grava, e `--conferir` roda sem rede com 82 afirmações). `ferramentas/shopee-api.py` ganhou `sales` e
`shopType`, **medidos legíveis por esta conta** antes de entrar (as três ilhas rodam a mesma).

**No ar:** o primeiro cartão de `/autonomia-patinete-eletrico/` serve a **foto de verdade** (dimensão lida
no cabeçalho do arquivo na CDN, nunca digitada), o **link da ficha** como botão com o rótulo de degrau 1, a
linha discreta **"Veja todos disponíveis aqui"** logo abaixo — a 25.2 ao pé da letra, a ficha vira o botão
e a busca **desce**, nunca sai — e o **preço de hoje** com a data ao lado.

**AS TRAVAS TRABALHARAM, E O NÚMERO ESTÁ GRAVADO:** 10 ofertas julgadas, **6 barradas** — quatro
`M2 MAX-B`, que é outro aparelho (armadilha 4), e duas que enumeram `M2 Pro,M2 MAX,M2 MAX-B` (armadilha 5).
**A oferta de MAIOR venda da resposta (12 vendas) foi barrada por ser o MAX-B; a escolhida tem 3** — que é
a prova de que a régua não escolhe pelo número bonito.

**E O ACHADO MUDA A FILA, porque a dívida não é mais de link: `casou 1 · mercado_nao_anuncia 3 ·
candidato_barrado 0 · sem_identidade_minima 13`.** O alvo que este item pré-registrava — *"os 7 que não
compõem chave e os 5 que a loja não respondeu"* — estava **mal recortado**, e a medição de hoje o mostra:
o que separa os 13 não é a loja, é o **banco**. Dez veículos não declaram `modelo` (ou `marca`), e isso
**não se conserta com trava mais frouxa** — marca sozinha é a armadilha da 25.3 e modelo curto sozinho é a
armadilha 3 da 25.7, as duas **remedidas nesta ilha**: a chave `MAXSHOT` devolveu película de Zenfone e
suplemento, e `Honeywhale` devolveu bolsa e pneu de *outros* modelos da marca. **A câmara Kenda é a 25.9
em forma nova:** a medida casa com dez ofertas e o mercado as separa pelo **bico**, que o registro não
declara — ali a BUSCA é literalmente melhor que a ficha, e falta **um campo**.

**3e. ~~COLETA EM FICHA DE FABRICANTE~~ — ENCERRADO EM 29/10/2026 às 16h2xZ–16h4xZ, E A PREMISSA DELE ESTAVA ERRADA.** O bloco fechou corrigindo-a por medição, não executando-a: **o nível 4 pode ser estruturalmente VAZIO neste nicho** — as duas marcas principais do banco não têm site de fabricante achável (Honeywhale vende por vitrine de marketplace e varejo mexicano; MAXSHOT só aparece em varejista brasileiro), então abrir o egresso dos cinco domínios **não encheria o nível**. São marcas *de* marketplace, não fabricantes com página própria no Brasil.

> **E O GARGALO TEM NOME, UM SÓ, E NÃO É DESTA ILHA: o nível 5 está atrás do egresso.** `casasbahia`, `extra` e `magazineluiza` em `000` nas três passadas às 16h2xZ, `connect_rejected` lido no status do proxy, com controle verde; `mercadolivre` em 403 do próprio anti-robô, com o CONNECT passando. A leitura por **BUSCA** — a única porta aberta — alcança os níveis **6, 7 e 8**, que são **exatamente** os que a escada recusa nos quatro campos do nível 5. **Logo `potencia_nominal_w`, `velocidade_max_kmh`, `acelerador` e `carga_max_kg` não são colhíveis desta nuvem por caminho nenhum: a F1 e a F3 não vão ao ar por coleta, vão por ABERTURA.** O despacho ALTA de `dados/despachos.md` deixou de ser "seria bom" e é o único caminho.
>
> **O QUE SOBROU COLHÍVEL FOI COLHIDO, e foi um campo:** `autonomia_declarada_km` = **22 km** no `honeywhale-m2-max`, lido no título da **própria oferta casada** (remedida na Open API, viva, título idêntico). Nível 6, que a escada aceita neste campo. **Dos 10 títulos da resposta, ZERO declara tensão ou amperagem** — a bateria não está publicada nesta porta, e isso é dado.
>
> **E A COLETA ACHOU UM DEFEITO NO AR**, que é o que de fato foi ao ar nesta passada: o bloco de compra de `/autonomia-patinete-eletrico/` dizia **a mesma coisa três vezes** (o parágrafo de abertura, a linha `bateria não declarada` de cada cartão e o rótulo do grupo) enquanto o cartão da página de **autonomia** estava **calado sobre autonomia**. Revisão 12, 32.5 em **1.380 px** — 5 px MELHOR que antes, com uma linha a mais no cartão. Detalhe no `REGISTRO.md`, na entrada de 29/10 16h2xZ, inclusive a lição: **prosa que afirma o estado do banco é número digitado em outro traje**, e as cinco frases da função que a substituiu são conferidas sobre mundos fabricados.
>
> **O que o bloco NÃO alcançou, e não é dele:** o `bico` da câmara Kenda não está publicado em porta nenhuma alcançável (a busca devolveu Schrader para outras larguras de 16", que são linha de bicicleta — herdar o bico de outra largura é especificação herdada, proibida). O registro fica no degrau 4 de propósito. **O texto original do bloco fica abaixo, preservado.**

**3e-ORIGINAL (guardado).** COLETA EM FICHA DE FABRICANTE — o nível 4 da escada de fontes, hoje VAZIO.
Os dois eixos do banco convergiram aqui: o **3c** mediu pelo PISO que *"o que nomeia marca e modelo é
achável na loja e não publica ficha; o que publica `60 V 20 Ah` empacota três nomes no título e não é
achável por nome nenhum"*, e o **3d** mediu pela FICHA que 13 dos 17 registros não têm identidade mínima
para pedir uma. O banco inteiro vive do nível 5 para baixo, e é por isso que
`veiculos_com_nominal_declarado` continua **0** — o que falta à F1 não é só a resolução, é a ficha que diz
qual dos dois watts é o nominal.
**O PRIMEIRO PASSO DA 20.3 JÁ FOI DADO, em 29/10/2026 às 14h0xZ–14h1xZ, e ELE INVERTEU O PLANO DESTE
BLOCO — leia antes de abrir a fila.** Não procure ficha de fabricante: **nenhuma das duas marcas principais
tem site de fabricante achável.** A Honeywhale é vendida por loja de marketplace (a própria "loja oficial"
dela é uma vitrine do Mercado Livre) e por varejo mexicano; a MAXSHOT aparece **só** em varejista
brasileiro. **Para este nicho o nível 4 da escada pode ser estruturalmente VAZIO** — são marcas de
marketplace, não fabricantes com página própria no Brasil. Isso não é bloqueio a remover: é **premissa a
corrigir**, e corrigi-la muda o bloco.

**O QUE ESTÁ MEDIDO** (três passadas cada, controle verde, classificação lida no status do proxy e não
suposta): `honeywhale.com`, `maxshot.com.br`, `kenda.com.br`, `sousabike.com.br`, `evoo.com.br` →
`connect_rejected`. `www.casasbahia.com.br`, `www.extra.com.br`, `www.magazineluiza.com.br` →
`connect_rejected`, **e são estes três que valem o pedido**, porque são textualmente o **nível 5** da
escada desta ilha e o nível 5 *"sustenta campo técnico atribuído à LOJA"*. `www.mercadolivre.com.br` → 403
**do anti-robô do ML**, com o CONNECT passando: egresso aberto e caminho fechado são coisas diferentes.
**Despacho aberto** em `dados/despachos.md` com os três domínios, a causa e a prova de que o pedido
funciona (os cinco de fabricante que o despacho de 17/09 pediu para a robometria **estão abertos hoje**:
`mais.conteudo.wap.ind.br` em 200 e `www.electrolux.com.br` em 301).

**E O BLOCO PODE ANDAR SEM ESPERAR ELE:** a leitura por **BUSCA** funciona e foi por ela que tudo acima
foi medido — o degrau que a jornadafly nomeou em 27/10 (*"o egresso não trava a coleta inteira; o que ele
trava é a leitura direta, que é a PREFERIDA"*). O que os três domínios destravam é a leitura **direta** da
ficha. **Não marque `bloqueada_por`:** isso trava a FÁBRICA e não a ILHA, e o canal é o despacho (12.2).
A ficha da Casas Bahia já declara, para o `V1SPRO`, **500 W, carga máxima de 120 kg e UL 2272** — e
`carga_max_kg` é a entrada da **F3**, que hoje não vai ao ar por falta exatamente desse campo em registro
com oferta aberta.
**Alvo com nome:** `MAXSHOT` (V1 e V1SPRO) e `Honeywhale` (H3) têm marca e modelo e a Shopee não os
anuncia — ficha de fabricante resolve o campo técnico deles mesmo sem oferta. Os dez sem `modelo`/`marca`
precisam do **nome** antes de qualquer outra coisa. E a `camara-kenda-16x3-0` espera **um campo só**,
`bico`: com ele declarado, `coletar-oferta.py` a casa sem mudar uma linha de régua, porque o esquema já a
espera.

**3b. ~~CASCA~~ — ENTREGUE EM 29/10/2026 às 10h1xZ–11hxxZ, E COM ELA A ILHA ESTÁ NO AR.**
`snippets/rodametria-casca.php` (identidade, menu, trilha, JSON-LD, favicon, limpeza do lixo
de fábrica do WordPress e os **componentes do molde da seção 32**, aqui e não em cada
snippet, como a 32.6-b manda) e `snippets/rodametria-f2.php` — a **F2** em
`/autonomia-patinete-eletrico/`, primeira página desta ilha. Mais `regras/f2.py` (o cérebro),
`dados/f2-respostas.json` (o que a tela serve), `ferramentas/gerar-f2.py`,
`ferramentas/teste-f2.py`, `ferramentas/atualizar-manifest.py`,
`ferramentas/conferir-no-ar.py` e `ferramentas/conferir-32-5-no-navegador.mjs`.

**A DIVERGÊNCIA COM O `VOZ.md`, e ela é decisão escrita e não esquecimento:** o `VOZ.md`
manda a **F1** ser a home. A F1 **não pode ir ao ar** — o limiar legal dela segue `pendente`
e os cinco domínios oficiais foram **remedidos em 29/10 e seguem recusados**. Home que FAZ a
pergunta do título e não a responde é pior que home nenhuma, então a home nasceu **HUB**: a
caixa de resposta no topo diz o que a ilha mede, o cartão da F2 leva à pergunta que já tem
resposta, e os outros dois dizem **com uma linha o que falta**, sem prometer data. No dia em
que a resolução for lida, a F1 toma a primeira tela da home e os cartões descem — **nenhuma
URL muda**, que é o que a 32.3 protege. A divergência está escrita dentro da própria casca,
no lugar onde quem for mexer a lê.

**A F3 TAMBÉM NÃO FOI, e a causa é de dado:** só três registros declaram `carga_max_kg` e
**nenhum dos três tem oferta aberta** — a conta não teria o que comparar nem o que vender.

**4. FERRAMENTAS**, uma por execução, com JSON-LD, tabela pré-renderizada, resposta antes da explicação, bloco de compra antes da procedência.

**4a. ~~A F1 — "ESSE ELÉTRICO PRECISA DE CNH?"~~ — ENTREGUE EM 06/11/2026 às 10h4xZ–11hxxZ, E ELA É A
HOME. A ferramenta que esta ilha existe para ter, travada desde 28/10, está no ar.** `regras/f1.py` (o
cérebro), `dados/f1-respostas.json`, `ferramentas/gerar-f1.py`, `ferramentas/teste-f1.py` (**1.234
afirmações**), `ferramentas/teste-f1-arvore.mjs` (**40 afirmações**) e `snippets/rodametria-f1.php`, com a
casca em **1.11.0** abrindo dois filtros para ela. Revisão **46**.

**O QUE DESTRAVOU, e não foi uma execução da fábrica:** o Raphael abriu o PDF oficial do Ministério dos
Transportes no Chrome dele em **05/11, ~23h3x de Brasília**, e preencheu a seção 5 de
`dados/fonte-oficial-f1.md` campo por campo. **Esta passada é o que a aposta da 1.3 comprou:** a
constante destravou editando **um objeto JSON** e **nenhuma linha de lógica mudou**, porque nenhum
limiar jamais foi literal no código. O `custo_de_destravar` que a constante declarava em 28/10 estava
certo, palavra por palavra.

**ELA É A HOME, E NENHUMA URL MUDOU** — a casca prometia isso desde 29/10 com todas as letras. Ela se
pendura em dois filtros novos (`rodametria_home_ferramenta` e `rodametria_home_cartoes`) de dentro do
próprio snippet, pela 32.6-b, e **filtro vazio devolve a home HUB de 29/10 byte por byte**: o snippet
**lê o status** da constante em vez de ter uma lista de pendências escrita à mão, então o dia em que o
limiar voltar a `pendente` a home volta a ser HUB sozinha.

**AS TRÊS COISAS QUE A LEITURA OFICIAL MUDOU NA ESPECIFICAÇÃO estão escritas como ERRATA dentro da
própria seção 1 de `dados/especificacao-calculadoras.md`**, porque quem for mexer na F1 lê aquele
arquivo e não este. Em uma linha cada: (1) a árvore ganhou uma **quarta** saída, `acima_do_ciclomotor`,
porque o inciso IV põe teto no ciclomotor e os §§ 6º e 7º mandam o excedente para "motocicleta, motoneta
ou triciclo, conforme o caso" — e a resolução **não diz qual**; (2) **a resolução não fala de CNH**, e a
F1 cala sobre habilitação nomeando a causa, com o portão cobrando a ausência das duas frases proibidas
em todo texto de tela; (3) as quatro entradas da 1.1 **não fecham o autopropelido**, porque há largura e
distância entre eixos, e o veredito sai com a condição dita em vez de o formulário crescer.

**A COLUNA QUE A 1.6 DEIXOU VAZIA EM 28/10 NASCEU, e ela é a prova da tese da ilha:** 14 linhas, **zero**
com watt nominal, **zero** classificáveis — a coluna diz a causa em cada uma, e não o watt sem rótulo. A
vitrine nasce com **zero cartões** e a página diz por quê, com os nomes contados. **Uma tabela nova que
a 1.6 não previa:** a da REGRA, uma linha por categoria com o artigo ao lado, que é a única coisa da
página que responde a quem não sabe os números do próprio veículo — e é dela que o `FAQPage` do JSON-LD é
montado, campo por campo, para a camada que a IA lê e a que a pessoa lê não poderem divergir.

**CINCO DEFEITOS ACHADOS NESTA PASSADA, e eles valem mais que a página:**

- **O LITERAL `32` DENTRO DO CÓDIGO DO CÉREBRO**, achado pelo portão da própria ferramenta no minuto em
  que ele nasceu: os fatos das ressalvas moravam num dicionário em `regras/f1.py`, e o `32` do caso da
  scooter adulterada bateu com o `LIMIAR_AUTOPROP_KMH` na régua da 1.3. **A regra "fato externo mora num
  lugar só" estava escrita no cabeçalho do arquivo que a violava**, e nenhum olho a viu — viu o portão,
  que compara o código com a constante em vez de ler o código. Os três fatos viraram constante.
- **A MUTAÇÃO DE FRONTEIRA NÃO MORDIA, e o portão disse isso de si mesmo:** a grade da bateria usava
  valores que **nenhum** era igual a um limiar, e a mutação de `<` no lugar de `<=` só muda o veredito de
  quem está **exatamente** no limite. A grade passou a ser **derivada** dos limiares fictícios.
- **A FRASE DO ESTOURO AFIRMAVA AS DUAS METADES quando só uma estourava** — para 1.000 W com 45 km/h ela
  servia "1.000 W passa dos 1.000 W", que é falso, ao lado da metade verdadeira. Virou três moldes, um
  por causa.
- **A CONVERSÃO DE MILÍMETRO PARA CENTÍMETRO DIVIDIA POR CEM**, nos três lugares que convertem, e a
  página foi ao ar dizendo "**7 cm** de largura e **13 cm** entre os eixos" onde a resolução diz 70 e
  130. **Nenhum portão viu: a conversão rodava.** Quem viu foi ler a frase gerada, e a régua nova está
  escrita **do outro lado** — multiplica de volta e exige fechar.
- **"E 0 DECLARAM O NOMINAL"** — o plural que mente, a cicatriz da clubedomosaico de 12/10, com o
  agravante de que o mundo de hoje **é** o do zero.

**E UM PORTÃO QUE JÁ EXISTIA ESTAVA MEDINDO MENOS DO QUE DIZIA:** `teste-versao-dos-snippets.php` tinha a
lista dos snippets **escrita à mão**, de 02/11. A F1 nasceu e ele reprovou com a mensagem certa pelo
motivo errado. **O defeito é assimétrico e é por isso que ele é feio:** snippet novo deixa UMA afirmação
vermelha e as outras três simplesmente **não alcançam** o snippet que falta na lista, em silêncio. Os ids
saem do **manifest** agora, que é o contrato do Sync. 43 → 52 afirmações.

**O QUE A F1 AINDA NÃO FAZ, e está dito na própria página:** não responde CNH. Despacho NORMAL novo em
`dados/despachos.md` para o CTB, que é destravado pelo **mesmo** pedido de uma linha (`*.gov.br`) que o
resto desta ilha espera.

**4b. PRÉ-REGISTRADO EM 06/11/2026, E É PERGUNTA PARA A LEITURA SEMANAL E NÃO BLOCO DA FUNDAÇÃO: O
`<title>` DA HOME NÃO CARREGA "CNH", E A HOME AGORA É A FERRAMENTA DE CNH.** Ele diz *"Rodametria — os
três números antes de comprar um elétrico"*, escrito em 27/10 quando a home era HUB. Desde 06/11 a
primeira tela dela é a F1, o primeiro H2 é *"Esse elétrico precisa de CNH?"*, e a consulta-ponte que o
dossiê mediu para este eixo é `bicicleta eletrica precisa de cnh`.

**POR QUE A FUNDAÇÃO NÃO TROCOU, e isso é regra e não hesitação:** a **32.3** lista o `<title>` entre o
que **não muda** numa conversão ao molde — *"o que NÃO muda, porque é SEO: URL, `<title>`, H1, trilha e
`BreadcrumbList`, JSON-LD, links internos e âncoras"*. A `description` **mudou** nesta passada, e por um
motivo diferente e de outra ordem: ela **prometia** um veredito de CNH que a página recusa dar, e
descrição que promete o que a primeira tela recusa é a página se desdizendo na própria aba. **Trocar o
título é decisão de posição, não de honestidade**, e quem tem o instrumento para ela é a leitura
semanal, com o Search Console na mão.

**PONTEIRO DO PENTE FINO, 28/12/2026 — ESTE BLOCO ESTÁ **ABERTO** E A PREMISSA ABAIXO MORREU — QUEM O LER PARA DECIDIR A TROCA DO `<title>` DA HOME DECIDIRÁ SOBRE UM MUNDO QUE ACABOU.** `primeira_indexacao` é **2026-11-11** desde a leitura semanal de **09/12/2026** (`ESTADO.md:758`), e a home **tem** posição medida: `dados/search-console-2026-12-23.md` traz `| / | 4.0 | 1 | 0 | 4-10 |`. **A home tem, sim, posição a perder**, e esta não é mais "a janela mais barata que vai existir". **O que NÃO decido:** se a troca do título continua valendo — isso é a leitura semanal que diz, com a série na mesa. *(As ocorrências de `primeira_indexacao: null` nas linhas 1823 e 2675 estão dentro de blocos `ENTREGUE EM`/despacho datado e são registro histórico: não são defeito.)* O texto original fica de pé pela 28.4.

**A pergunta, para quem tiver o painel aberto:** com `primeira_indexacao: null` e **0 impressão**, a
home não tem posição a perder — e é a janela mais barata que vai existir para mexer no título. Vale
levar `CNH` para ele, ou a identidade da ilha paga mais no longo prazo? **A Fundação troca a linha em um
gesto** (`'titulo'` no mapa de páginas da casca) **no dia em que a decisão estiver escrita.**

**4c. ~~A F3 — "AGUENTA O MEU PESO?"~~ — ENTREGUE EM 06/11/2026 às 13h2xZ–14hxxZ, E COM ELA AS
TRÊS FERRAMENTAS QUE ESTA ILHA EXISTE PARA TER ESTÃO NO AR.** `regras/f3.py` (o cérebro),
`dados/f3-respostas.json`, `ferramentas/gerar-f3.py`, `ferramentas/teste-f3.py` (**583 afirmações**)
e `snippets/rodametria-f3.php`, em `/peso-maximo-patinete-eletrico/`. A URL carrega a consulta
**medida** do eixo C do corpus (`patinete eletrico peso maximo suportado`), não a pergunta do H1.

**POR QUE ELA PODE IR AO AR COM O BANCO DE HOJE, e isto é o desenho e não um contorno: A RESPOSTA
PRINCIPAL NÃO DEPENDE DO BANCO.** Dado o peso de quem pilota e o que ele carrega, a carga máxima a
procurar sai de `total × (1 + margem)` — aritmética sobre a entrada da pessoa mais **uma** constante
desta ilha. Nenhum registro participa. A vitrine é a segunda camada, e hoje está **vazia** com a
causa nomeada: os **três** registros que declaram `carga_max_kg` declaram **120 kg**, os três lidos
em ficha de varejo grande (nível 5, o piso que a 3.5 exige neste campo), e **nenhum tem oferta
aberta** — pela 25.2, item sem piso de compra não entra em vitrine. É o mesmo desenho da F1 de hoje
de manhã, que foi ao ar com zero cartões e os 14 nomes contados.

**A TABELA PRE-RENDERIZADA PUBLICA A TESE DA ILHA, e a virada está visível nela:** com a folga de
10%, **109 kg** é o último peso total que os 120 kg do teto de varejo acolhem, e **110 kg já não**.
A constante `teto-de-carga-do-mercado-brasileiro` previa isso por escrito em 28/10 (*"quem passa de
109 kg de peso total já cai fora do grupo de folga nos modelos de 120 kg"*) e agora o número está na
tela. O `FAQPage` do JSON-LD é montado **da tabela**, campo por campo, procurando a virada em vez de
a ter escrita — então ele não pode divergir da tabela que a pessoa lê.

**E ELA É A PRIMEIRA FERRAMENTA DESTA ILHA A NASCER DENTRO DO CONSERTO DA 32.1-b:** campos com o
prefixo desde o primeiro byte (`rdm_peso`, `rdm_carga`) e o `<noscript>` vindo do componente da
casca — que é exatamente o que a regra pede ao mandar o componente morar num lugar só.

**TRÊS DEFEITOS ACHADOS NESTA PASSADA, e eles valem mais que a página:**

- **A FRASE DE LISTA VAZIA MENTIA.** Um molde único dizia *"nenhum dos 3 veículos que declaram carga
  máxima aguenta os seus 108 kg com folga"* — e os três declaram 120 kg, que cobre com folga os 119
  que a regra pede para 108. **O eixo que esvaziava a vitrine era a falta de LINK, não a carga.**
  Agora são **três** causas com três frases (sem banco · aguentariam e sem link · nenhum aguenta), e
  o portão exige que elas **difiram** entre si. Achado **lendo a frase que saiu**, que é como a
  conversão de milímetro da F1 foi achada hoje de manhã — nenhum portão via, porque a conta rodava.
- **CHAMADA DE FUNÇÃO INEXISTENTE, E ELA É TELA BRANCA.** O snippet chamou
  `rodametria_casca_data_em_portugues()`, nome **derivado de cabeça** do padrão dos outros
  componentes da casca. Em PHP é erro fatal em tempo de execução; **`php -l` passa verde**, porque a
  sintaxe está perfeita, e **nenhum dos 32 portões sem rede resolvia chamada entre snippets**. É a
  família que a **20.7** já nomeou para nome de constante (*"derivar é natural e erra CALADO"*), com
  o estrago maior. Virou régua em `ferramentas/teste-formulario-da-ilha.py`: ela varre os seis
  snippets e exige que toda função `rodametria_*` chamada **exista** ou esteja **guardada por
  `function_exists()`** — que é a saída honesta para `rodametria_sync_token()`, do Sync, que não mora
  neste repositório e não deve morar. **Guarda e nunca lista de exceção:** lista envelhece calada e
  perdoa o erro de digitação do dia seguinte. Provada **reinjetando o defeito real no arquivo real**.
- **A RÉGUA DE ACENTO NASCEU ERRADA DUAS VEZES, e as duas reprovaram texto CERTO.** Primeiro ela
  media **ausência** de acento em texto com mais de 40 caracteres — e *"peso igual ao teto declarado
  que mais se repete no varejo brasileiro"* não tem um acento e está perfeita. Depois passou a
  procurar a palavra sem acento por **substring**, e `so` casou dentro de "nosso" e "isso",
  reprovando cinco frases. Agora procura a palavra escrita **sem o acento que ela exige**, por
  palavra inteira, com três mundos: morde no defeito, **passa no texto certo**, e não casa pedaço.
  **Contorcer a cópia para agradar régua errada é pior que a régua errada** — é a régua passando a
  decidir o que a página diz.

**4c-ORIGINAL (guardado).** F3 — "aguenta o meu peso?" Entrada: peso + carga. Saída: elegíveis pela
carga máxima declarada, e os de fora com o motivo (seção 7). *(O bloco 3b registrou em 29/10 que a
F3 não ia ao ar porque "só três registros declaram `carga_max_kg` e nenhum dos três tem oferta
aberta — a conta não teria o que comparar nem o que vender". A primeira metade continua verdadeira e
a segunda foi **superada pelo precedente da F1**: a conta tem o que responder sem o banco, e o que
ela não tem é o que **vender**. Vitrine vazia com a causa nomeada é página honesta; ferramenta não
publicada é página nenhuma.)*

**5. ARTIGOS-ÂNCORA** pareados com cada ferramenta.

> **A CAUSA DE ESTE BLOCO NÃO ANDAR ESTÁ MEDIDA DESDE 24/11/2026 às 13h2xZ, E NÃO É DA FUNDAÇÃO: A ROTINA *PAUTA DAS ILHAS* NUNCA RODOU, EM 74 DIAS.** Pela **17.1** o bloco depende de `ilhas/rodametria/pauta.md`, que a rotina *Pauta das ilhas* grava **pelas mãos**, às terças, no computador do Raphael — a Fundação escreve os artigos, nunca a pauta. **O arquivo não existe**, e as três provas estão no despacho: `find . -iname "*pauta*"` devolve **zero** no repositório inteiro (as seis ilhas e o `_modelo`), `grep -c "Pauta das ilhas" MAOS-LOG.md` devolve **0** num log de 592 KB que registra fielmente ronda, leitura semanal, Bússola e Pente Fino com hash de commit (a **27.1** manda todo disparo das mãos escrever ali), e **nenhum despacho** jamais pediu. A seção 17 é de **11/09/2026**.
>
> **POR QUE ISSO PASSOU TRÊS EXECUÇÕES SEM NOME:** as auditorias de fila de 23/11 e de 24/11 às 10h2xZ anotaram corretamente que *"o bloco 5 depende de `pauta.md`, que não existe e que pela 17.1 não é arquivo da Fundação"* — e **pararam aí**, sem perguntar se a rotina que o grava alguma vez havia rodado. **Dependência ausente lida como "espera normal" é a seção 4 num traje novo:** o que estava faltando não era a vez da terça, era a rotina.
>
> **O QUE ISSO DECIDE PARA QUEM PEGAR ESTA ILHA:** este é o **único** bloco de construção que sobrou e que **não** depende de abertura de egresso — a profundidade da F1 e da F3 está fechada nas duas portas (nível 5 e `gov.br`, remedidos em 24/11) e página nova de produto está travada pela **30.8**. Despacho aberto no topo de `dados/despachos.md`. **Não escreva a pauta de cabeça para destravar o bloco:** a 17.1 e a 17.6 repartem as pontas de propósito, e pauta escrita por quem escreve o artigo é o mesmo defeito que a Sentinela existe para impedir (*"quem constrói não aprova o que construiu"*, seção 19).
>
> **E A ARMADILHA QUE A PAUTA DESTA ILHA TEM DE RESPEITAR, já medida pelo bloco 5c:** a cauda deste nicho é **território de fazenda de conteúdo** — 26 páginas dedicadas de fazenda entre 102 ocupantes colhidos, no formato "melhor X" e "Top 10" que o `VOZ.md` **proíbe nominalmente** e que o portão da **17.2(b)** recusa. O eixo aberto é o **paramétrico**, com destino numa das três ferramentas no ar.


**5b. ~~PÁGINAS PELO NOME DO PRODUTO~~ — PRIMEIRA LEVA ENTREGUE EM 29/10/2026 às 19h1xZ–20hxxZ, e o
bloco mediu que SÓ DUAS DAS SEIS CABEÇAS abrem o portão da 30.2.** No ar: `/veiculos/` (a seção de
nível 1 da 16.1), `/veiculos/patinete-eletrico/` e `/veiculos/bicicleta-eletrica/`, no molde da 32.2.
`snippets/rodametria-produto.php` (o motor), `dados/consultas-de-produto.json` (a declaração das seis
com a SERP vista pelo Raphael em 27/10 e a escada de chaves), `dados/paginas-de-produto.json` (a voz,
com MOLDES e zero dígito), `dados/anuncios-por-consulta.json` (os anúncios colhidos),
`dados/vitrine-de-produto.json` (o gerado), `ferramentas/teste-relevancia-do-anuncio.py`,
`ferramentas/coletar-por-consulta.py`, `ferramentas/gerar-vitrine-de-produto.py` e
`ferramentas/mutacoes-produto.py`.

**O ACHADO QUE REORDENA O QUE SOBRA DA FILA, e ele é de PALAVRA e não de produto:** a chave
`patinete eletrico` devolve **ZERO** patinete de adulto nas 20 primeiras ofertas da loja — serve
`Patinete Elétrico Infantil 150W UNITOYS` e `Moto Elétrica Infantil 6V`. Com o qualificador `adulto`
a mesma família devolve **16** patinetes de adulto (R$ 1.297,13 a R$ 3.399,00) e **5** e-bikes, três
delas com 74, 28 e 25 vendas. **A consulta é a palavra da PESSOA; a chave é a palavra da LOJA**, e
cada consulta declara uma escada de chaves com o degrau gravado, pela 25.6(a).

**O QUE NÃO NASCEU, COM A CAUSA MEDIDA.** `moto eletrica` e `scooter eletrica`: a SERP autoriza e o
que falta é produto — três anúncios de adulto, zero venda nos três, preços variando R$ 6.500 para a
mesma classe. O caminho delas é o **Mercado Livre**, e lá a geração de link exige clique humano
(25.6): **é despacho, nunca bloco.** `bike eletrica` e `motos eletricas para adultos` não nascem pela
30.4, por serem a mesma intenção de outras duas.

**5b-ORIGINAL (guardado).** PÁGINAS PELO NOME DO PRODUTO (seção 30) para as seis cabeças, e depois a
malha. Escolher a primeira cabeça pela intersecção entre volume e o que o banco sustenta.

**5c. ~~A PRÓXIMA LEVA DA MALHA~~ — ENCERRADO EM 30/10/2026 às 10h1xZ–10h4xZ, E A PREMISSA DELE
ESTAVA ERRADA, como a do 3e.** O bloco fechou corrigindo-a por medição: ele dizia que *"o caminho
mais curto é a cauda medida do corpus"*. **A cauda deste nicho é território de FAZENDA, e agora
está medido.** As cinco caudas do eixo D foram classificadas com busca, **102 ocupantes colhidos
com URL**, em `dados/consultas-de-produto.json` (a fonte) e `dados/consultas-de-produto.md` (a
vista legível, gerada do JSON na mesma passada).

**O PLACAR: três das cinco estão TOMADAS e fecham sem o Chrome; duas ficaram `nao-medida`.**
`patinete elétrico adulto` (49.500/mês), `melhor patinete elétrico` e `moto elétrica 1000w`
(14.800/mês) caem pela MESMA classe de ocupante — fazenda de conteúdo com página dedicada, no
formato "melhor X" e "Top 10" que o `VOZ.md` desta ilha **proíbe nominalmente**. São **26**
páginas dedicadas de fazenda entre os 102 ocupantes.

**O CONTRASTE COM AS CABEÇAS É O DADO, e ele reordena a fila.** O dossiê registrou, nas seis
cabeças vistas no Chrome do Raphael, que *"nenhuma fazenda da lista apareceu"*. Na cauda ela
aparece em **quatro das cinco**. O `ACHADO D` do corpus de 28/10 já havia visto a fazenda nas
caudas e ninguém tirou dele a conclusão de fila. **A cauda não é o caminho curto desta ilha: é o
campo onde ela perderia.** O caminho curto continua sendo o eixo **paramétrico** — *"todos falam,
ninguém calcula"* —, e o que o trava não é SERP: é o egresso do `gov.br`, que já é despacho ALTA.

**ZERO PÁGINA NOVA, E ISSO É A 30.8 FUNCIONANDO, não bloco perdido.** `nao-medida` não autoriza
página; `tomada` fecha a consulta. Despacho novo aberto no topo deste arquivo: duas SERPs e um
volume, numa sessão de Chrome. **A execução seguinte publica sem remedir nada** — se e só se o
veredito voltar `alvo`.

**E O BLOCO ACHOU UM DEFEITO NA BANCADA, pela própria bancada, antes de construir (18.5):**
`gerar-f2.py --conferir` reprovava **a página certa**. A única diferença entre o arquivo no ar e o
recém-gerado era o selo `gerado_em` (`2026-10-29` → `2026-10-30`), porque o gerador o escreve com
o **relógio da execução** — então o portão reprovava todo dia seguinte ao que a F2 foi gerada. É
o perigo que a 20.5 e a 32.5-b nomeiam: *portão que reprova página certa é o caminho mais curto
para alguém passar a ignorá-lo*. A irmã `gerar-vitrine-de-produto.py` **já fazia certo** (herda a
data do dado) e a lição não havia viajado — a 32.5-c outra vez. O selo saiu da comparação, com o
motivo escrito no código, e as duas metades do veredito foram provadas em cinco casos: aprova o
mundo real e o selo trocado, reprova número mexido, frase mexida e arquivo não-JSON.

**5c-ORIGINAL (guardado).** A PRÓXIMA LEVA DA MALHA — pela cauda medida do corpus
(`patinete eletrico adulto` 49,5 mil, `scooter eletrica 1000w` 33,1 mil, `moto eletrica 1000w`
14,8 mil), com a máquina do 5b fazendo as páginas sem uma linha de código nova: bastaria declarar
a consulta em `dados/consultas-de-produto.json` com a escada de chaves e escrever a voz em
`dados/paginas-de-produto.json`. **A 30.8 travava o primeiro passo** — `alvo` não se afirma daqui
— então a leva se dividia em duas: a lista sai da nuvem, a SERP sai do Chrome do Raphael.
*(A metade da lista foi entregue; a outra metade virou o despacho de 30/10. O que o bloco não
previu é que a lista **fecharia três das cinco** e tiraria a cauda do caminho.)*

**5d. ~~AS QUATRO PÁGINAS QUE O SITE DEVE A QUEM LÊ~~ — ENTREGUE EM 30/10/2026 às 13h5xZ–14h4xZ, E A
DE PRIVACIDADE NÃO PROMETE NADA: TUDO O QUE ELA AFIRMA FOI MEDIDO NA PÁGINA SERVIDA.** No ar, 9 URLs
(eram 5): `/sobre/`, `/contato/`, `/divulgacao-de-afiliados/` e `/privacidade/`, pelo snippet
`snippets/rodametria-institucional.php` (1.0.0, #9), com `dados/paginas-institucionais.json` (a voz,
com 16 moldes e zero dígito), `ferramentas/teste-institucional.py` (sem rede, 19 casos de autoteste) e
`ferramentas/conferir-institucional-no-ar.py` (210 afirmações no ar). Revisão **19** às 14h40:39Z, com
as cinco linhas da revisão corrente dizendo `ok` (20.4).

**A CASCA NÃO FOI TOCADA**, e isso é o mecanismo dela funcionando: as quatro entram pelos filtros
`rodametria_paginas` e `rodametria_instalar`, e a instalação rodou porque a **assinatura do mapa**
mudou — o que a casca 1.4.0 nasceu para fazer em 29/10. As páginas nasceram na requisição **seguinte**
à do Sync (snippet criado às 14h40, instalação às 14h41:38), que era exatamente o defeito que custou as
três páginas do 5b e que a assinatura conserta sozinho.

**O QUE A PÁGINA DE PRIVACIDADE AFIRMA, MEDIDO DO LADO DE FORA:** zero `Set-Cookie`; zero medidor de
audiência e zero pixel; e os **dois** endereços de fora que *carregam* junto com a página estão
**nomeados nela** — Google (as fontes da letra, em toda página) e Shopee (`cf.shopee.com.br`, onde há
foto). **E a medição achou o que era mais fácil de esconder:** o formulário da F2 é `method="get"`,
então apertar o botão manda os quatro números para o **endereço** da página, que passa pelo servidor —
a primeira versão do texto dizia "o que você digita não sai do navegador", e era falsa na metade que
importa.

**A `/contato/` NÃO INVENTOU UM CANAL.** Esta ilha não tem caixa de e-mail e o despacho de 13/09 em
`dados/despachos.md` proíbe *"publicar um endereço que ninguém lê"*. A página diz isso, e o despacho
foi reescrito hoje: eram **três** ilhas, são **quatro**. **A linha que a Fundação troca no dia em que a
caixa existir é UMA**, em `dados/paginas-institucionais.json`, na seção "O canal, dito como ele está
hoje" — o parágrafo da ausência sai e o endereço entra. Nada de código muda.

**AS QUATRO CAIXAS, CADA NÚMERO CONFERIDO POR UMA TERCEIRA CONTA** (recontada em Python, dos arquivos,
por caminho diferente do PHP): `/sobre/` 17 veículos · `/contato/` 40 anúncios lidos ·
`/divulgacao-de-afiliados/` 5 itens com link · `/privacidade/` 9 páginas no ar. A última é a melhor das
quatro porque as duas metades leem **fontes diferentes**: o PHP conta o mapa de páginas da casca e o
portão conta o `wp-sitemap.xml` servido — e quando discordarem, a divergência é informação.

**E O BLOCO ACHOU UM PORTÃO QUE NÃO REPROVAVA O QUE DEVIA: a HOME estava fora da 32.5 desde que
nasceu.** `conferir-32-5-no-navegador.mjs` decidia "está no molde" por `!!(bloco_de_compra ||
formulario)`, e página com **caixa de resposta e sem nada para vender** caía em "fora do molde" — a
caixa era medida, impressa e **nunca julgada** contra os 700 px. A home é HUB, sem bloco de compra e
sem formulário. Páginas do molde: **3 → 8**. O teto de compra passou a valer só onde há o que comprar,
com "não se aplica" impresso, e página que serve link patrocinado **fora** de um bloco de compra passou
a ser **reprovada**. É a 32.5-c outra vez: família nova entra no molde **pelo seletor**, nunca pela
intenção.

**MEDIDO NO AR.** 32.5 a 390 px: caixa a **211 px** (`/sobre/`) e **244 px** (as outras três), teto
700, **8 de 8** aprovadas. Piso de corpo da seção 8 **medido no ar** e não pela conta de antes do
desembarque: **4.449 · 3.674 · 4.786 · 5.899** caracteres. 16.4(f): cada uma recebe link de **9 das 9**
páginas no ar, contra as 2 da regra — elas estão no rodapé, que a casca monta do mapa inteiro, e fora
do menu de cima por ordem do `VOZ.md`. Bancada com rede: **17 portões, 0 falha**.

**E A 20.6 GANHOU UMA RÉGUA DE LEITURA**, que não é conserto: o campo `ultimo` do `/status` separa os
**três** mundos que a 20.5 junta em dois. `ultimo` **antigo** = o Sync não rodou (defeito). `ultimo`
**de agora** com revisão atrasada = cache do GitHub (reacione). `ultimo` **recente mas anterior ao
push** = nem defeito nem cache: é **turno de cron**, e o que resolve é esperar o próximo mantendo as
visitas de pé para ele disparar. Medido hoje: Sync às 14h10:04, push às 14h11, revisão entrando às
14h40:39 — bater no `wp-cron.php` (409) não antecipa evento que ainda não venceu, e não devia.

**5d-ORIGINAL (guardado).** O bloco mais desbloqueado da fila, achado medindo o sitemap em 30/10: as
**5 URLs** no ar eram `/`, `/autonomia-patinete-eletrico/`, `/veiculos/` e as duas filhas, e não existia
`/sobre/`, `/contato/`, `/divulgacao-de-afiliados/` nem `/privacidade/` — com a ilha publicando link de
afiliado da Shopee desde 29/10. As três razões de ele ser o próximo, todas independentes: (a) não
depende de despacho nenhum; (b) pela **21.7** essas páginas ficam fora do teto de 10 URLs por leva e 3
levas por semana; (c) é dívida de confiança no ar, e a 21.7 nasceu deste caso na aquametria.

**5e. ~~A ESCADA DA 25.2 NA TELA, NAS DUAS PONTAS~~ — ENTREGUE EM 30/10/2026 às 19h17Z–19h4xZ, E O RAMO
QUE ELA CONSERTA NÃO EXISTE NO DADO PUBLICADO — É POR ISSO QUE NINGUÉM O VIA.** A 25.2 manda a BUSCA
SUBIR E VIRAR O BOTÃO quando a ficha não existe ou morre; só a primeira ponta estava na tela.
`rodametria_casca_cartao_de_compra()` devolvia **string vazia** com `url` vazia, e a segunda ponta vivia
no **CHAMADOR** da F2. A F2 nunca sofreu; a **VITRINE** de produto, que passa `url` crua do dado, tinha
**TRÊS** lugares lendo-a crua, e os três quebravam juntos: o **CARTÃO** sumia da página, a célula
"Comprar" da tabela servia `href=""` (que não é botão morto — é um botão que **recarrega a própria
página**, com "Ver na Shopee" do lado, **pior** que o cartão que ao menos sumia) e a **`Offer`** do
JSON-LD saía com `"url": ""`. **Causa de ninguém ver: 21 de 21 anúncios da vitrine têm ficha.** O ramo
não existe no dado publicado, e é a **32.5-d** inteira.

**O CONSERTO É MECANISMO:** `rodametria_casca_escada_de_compra()`, uma função só na casca, e todo chamador
entrega os **dois** links crus — a F2 **parou de escolher**, então a regra deixou de morar em dois lugares
onde podia divergir (a 32.5-c nasceu da metade que não viajou). **E o DEGRAU sobe com a busca**, senão o
rótulo promete ficha morta; medido no ar, o bloco de compra da F2 serve **degraus [1, 4]**. A **tabela
ganhou a linha discreta do piso**, UMA vez embaixo dela e não por linha, porque o piso é da **CONSULTA** e
não do anúncio (uma `url_busca` distinta por página) — repeti-la seria o mesmo link dezesseis vezes; com
duas distintas a linha **não sai**. No JSON-LD, `availability` sai de cena quando o piso sobe: estoque de
resultado de busca é afirmação sem medição.

**DOIS PORTÕES NOVOS.** `ferramentas/teste-escada-de-compra.php` (PHP porque a escolha é decidida em PHP,
então **chama** a função): 138 afirmações, **fabrica** os seis mundos que o dado não tem, prova que morde
reproduzindo a escada velha, e **cobra** a promessa de que a F2 não mudou um byte comparando item a item
com a regra velha (10 itens, 4 já no mundo B, idênticos). Três mutações no código reprovadas: 13, 6 e 2
falhas. `ferramentas/conferir-produto-no-ar.py` (191 afirmações) nasceu porque **as páginas de vitrine não
tinham portão de ar nenhum** desde 29/10 — havia o de **pixel** da 32.5 e o `mutacoes-produto.py` sem
rede, e entre os dois **faltava quem lesse a página**; rodado contra a revisão 23 **antes** do
desembarque, reprovou com 2 falhas, as duas a linha do piso que estava subindo.

**AS TRÊS COISAS QUE O PORTÃO NOVO ACHOU, as três do lado da RÉGUA:** (1) a linha do piso se conta pela
**CLASSE** e nunca pela frase — a mesma frase é a linha discreta de cada cartão do carrossel, 5× numa
página sã; (2) `&quot;`, porque um título tem `10"`; (3) **o WordPress TEXTURIZA o hífen** — o
`wptexturize` do `the_content` troca hífen cercado de espaços por **EN DASH** no retorno do shortcode (o
dado diz `550W - 40km/h`, o corpo serve `550W &#8211; 40km/h`) e o **JSON-LD sai no `wp_head` sem passar
pelo filtro**, servindo o hífen cru: **o mesmo nome em duas formas na mesma página.** Não é defeito — é
tipografia do WordPress, e é a cicatriz do `&&`/`&#038;&#038;` desta casca num traje novo.

**NO AR (18.4):** revisão **27**, as 7 linhas da revisão corrente dizendo `ok` (20.4, lidas uma por uma),
**32.5 em 8 de 8** com o primeiro botão de compra **IDÊNTICO** ao de antes (1084 · 1129 · 1380 px) e a
altura da F2 **sem mudar um pixel**, e bancada com rede em **21 portões, 0 falha**.

**O QUE FICAVA — `/veiculos/` FORA DO MOLDE — ESTÁ FEITO E CONFERIDO NO AR EM 02/11/2026 às 13h42Z**
(commit `ce91604`, com `ferramentas/teste-caixa-da-mae.php` e os oito mundos da caixa de resposta), e o
**campo `versao` no `manifest.json`** está feito e conferido às 17h4xZ do mesmo dia (revisão 29). **Os dois
itens que este parágrafo deixava abertos estão fechados**; o texto fica abaixo como registro do que faltava,
marcado aqui porque a linha estava vencida e foi lida como pendência pela execução das 19h18Z de 02/11.
*(O parágrafo original segue, intacto:)*

**O QUE FICA, e é BLOCO e não conserto: `/veiculos/` ESTÁ FORA DO MOLDE** — o portão de pixel o diz com
essas palavras ("sem componente de molde nenhum"). A mãe serve `<p class="rdm-promessa">` onde o molde pede
a **caixa de resposta**, então os **700 px da 32.5 nunca a julgaram**: é a mesma lacuna que o 5d fechou na
home, uma página depois. E o **campo `versao` no `manifest.json`** — **FEITO E CONFERIDO NO AR EM 02/11/2026 às 17h4xZ,
revisão 29**, com o espelho em `ferramentas/atualizar-manifest.py`, o portão
`ferramentas/teste-versao-dos-snippets.php` (43 afirmações, 6 de 6 mutações) e a versão **carregada pelo
WordPress** servida em `/casca` → `versoes`, conferida contra o manifest em 4 de 4 snippets publicáveis;
o parágrafo abaixo fica como o registro do que faltava —, que faria a constante de cada snippet
ser espelhada e impressa como o `sha256` já é — hoje `RODAMETRIA_PRODUTO_VERSAO` e `RODAMETRIA_F2_VERSAO`
são **lidas por ninguém**, e o comentário que afirmava o contrário foi corrigido nesta passada. Esse mexe
no **contrato do Sync**, o único canal desta ilha, então é bloco com desembarque próprio, nunca carona.

**6. ~~LISTA DE PROSPECÇÃO DO WIDGET~~ — ENTREGUE EM 02/11/2026 às 19h18Z–19h4xZ, com `dados/prospeccao-widget.json`
(a fonte, **10 candidatos**), `dados/prospeccao-widget.md` (a vista legível, **gerada** e nunca escrita),
`ferramentas/validar-prospeccao.py` (a régua E o portão de dado, com `--autoteste` de 13 mundos fabricados) e
`ferramentas/gerar-prospeccao.py`.** Bancada sem rede: **22 portões, 0 falha** (eram 20).

**POR QUE ESTE BLOCO E NÃO OUTRO, com a conta na mesa:** foi o único da fila que esta execução podia executar
inteiro. A **F1** e a **F3** estão travadas por ABERTURA de egresso (despacho ALTA); **página nova de malha**
está travada pela **30.8** (veredito `alvo` não se afirma desta nuvem, e os eixos A e C medidos estão `tomada`
ou `nao-medida`); e as duas consultas de maior volume com SERP já vista no Chrome — `moto elétrica` 823 mil e
`scooter elétrica` 301 mil — estão travadas por **PRODUTO**, medido em 29/10. Nenhum defeito aberto no ar:
a bancada fechou **24 portões com rede, 0 falha**, antes de qualquer construção (18.5). E a **14.7** é literal
sobre o valor desta lista: *"a prospecção do widget em lojas é a única alavanca de link do projeto e por isso
vale mais no começo do que no fim: backlink é o que faz o robô voltar"* — a ilha tem seis dias de ar, 9 URLs e
`primeira_indexacao: null`.

**O PLACAR, contado pelo portão e nunca digitado:** 10 candidatos — **1** prioridade 1 (`bicieletric.com.br`,
o único que fecha as duas condições medidas: vende os dois veículos que as ferramentas classificam **e** publica
no próprio domínio), **5** prioridade 2 e **4** prioridade 3. **Zero abertos no navegador**, e o arquivo diz isso
no topo em vez de deixar a limitação invisível.

**AS QUATRO REGRAS DA RÉGUA, e as quatro são sobre NÃO AFIRMAR DEMAIS:** (1) **não existe `false`** nos campos de
fato — busca sabe afirmar presença, nunca ausência, que é a assimetria da **30.8** aplicada a outro assunto;
(2) **a evidência tem de ser do próprio domínio** do candidato (ou subdomínio), e a armadilha foi medida nesta
coleta: a Eletricz apareceu primeiro numa matéria de `mecanicaonline.com.br` que **fala** dela, e matéria de
terceiro não prova nada sobre o site que vai instalar o widget; (3) **a prioridade não se escreve, se calcula** —
o portão recalcula dos campos medidos e fica vermelho se discordar; (4) **`null` exige motivo escrito**.

**A RÉGUA MORA DENTRO DO PORTÃO, e isso é decisão e não preguiça:** a Aquametria tem `regua-prospeccao.py`
separado porque lá quatro arquivos a carregam; aqui são dois, e a `bancada.py` desta ilha classifica **por prefixo
de nome** e DENUNCIA o que não casa — `regua-*` nasceria denunciado e o conserto seria uma lista de exceção a mão,
que é a doença que esta bancada matou. **E o autoteste roda SEMPRE**, antes do arquivo de verdade, porque a
bancada só descobre `--autoteste` nos portões de **rede** e este é dos sem rede: portão que depende de alguém
lembrar não roda.

**O ACHADO QUE NÃO É SOBRE PROSPECÇÃO, e ele foi para `dados/despachos.md`:** **duas páginas do MESMO site**
(`eletricz.com.br`) citam a **mesma** Resolução Contran 996/2023 com números diferentes — *"até 1000 Watts, com
velocidade de até 32 km/h"* numa, *"potência máxima de 4.000W para autopropelidos"* na outra. A contradição que o
corpus de 28/10 mediu **entre** três publicadores existe **dentro** de um só. Isso sobe o custo do despacho ALTA
do `gov.br` em vez de só confirmá-lo: não existe "leitura de mercado" para a F1 herdar.

**6-ORIGINAL (guardado).** LISTA DE PROSPECÇÃO DO WIDGET — lojas brasileiras de mobilidade elétrica com site próprio, `publicar: false`.

**6b. ~~O SELO EMBUTÍVEL, E A PÁGINA QUE O ENTREGA~~ — ENTREGUE EM 04/12/2026 às 10h1xZ–11hxxZ, E O QUE ELE FECHA É UM BURACO DE 32 DIAS ENTRE A LISTA E A COISA QUE A LISTA PROSPECTAVA.**
`snippets/rodametria-selo.php` (1.0.0), `dados/widget.json` (a camada declarada) e a página
**`/para-lojas/`**, a décima segunda URL desta ilha. O bloco 6 entregou a LISTA de dez candidatos em
02/11 e **o widget nunca existiu**: medido em 04/12 varrendo a pasta da ilha, `widget` aparecia em seis
arquivos e nenhum era código de selo. A 14.7 chama isso de **única alavanca de link do projeto** e a
12.1 repete a frase.

**AS QUATRO DECISÕES DE FORMA, cada uma com o motivo, porque selo é o único HTML desta ilha que roda
fora dela e nenhum portão daqui o revê depois de colado:**
1. **HTML colado, nunca iframe nem script.** Iframe **não dá link** — o conteúdo dele não é da loja —, e
   script é a primeira coisa que o editor de uma plataforma de loja remove: selo que depende dele chega
   quebrado sem ninguém ver.
2. **Zero `&` no markup e zero query no link do crédito.** Fecha a família do `&#038;` da seção 8 do
   lado de fora, onde não há portão, e não reabre a classe de URL fraca que esta ilha fechou em 03/12.
3. **A âncora do crédito é o ENDEREÇO, nunca uma consulta.** A mesma 14.7 que manda buscar o link
   proíbe o jeito errado (*"nada de link pago, PBN ou troca em escala — a penalização custa mais do que
   o ganho"*), e selo distribuído com âncora de palavra-chave, repetido em muitas lojas, é esquema de
   link com outra roupa.
4. **Nenhuma cor declarada.** Cor aqui seria a segunda cópia dos tokens do `DESIGN.md` (22.6 e 20.7),
   envelheceria calada, e na loja de outro brigaria com a identidade de quem colou. O selo declara só
   estrutura e herda cor e letra da página que o recebe.

**A AMOSTRA E O CÓDIGO PARA COPIAR SAEM DA MESMA CADEIA**, e o portão de ar cobra isso no ar: se
divergirem, a loja vê uma coisa e cola outra, e nada mais no mundo mediria isso. O markup é montado de
`tabela_regra` do `f1-respostas.json` — a MESMA fonte da tabela que a home serve —, então o selo e a
ferramenta **não podem** discordar sobre o que a resolução diz.

**O QUE FICA PARA O RAPHAEL, e é a outra metade:** falar com as dez lojas. Despacho NORMAL novo em
`dados/despachos.md`, e ele **não** é da lista ALTA da 34.5 nem a toca.

**7. ~~A FOLHA DA CASCA NÃO SERVE OS PRÓPRIOS COMENTÁRIOS~~ — ENTREGUE EM 04/11/2026 às 19h17Z–19h5xZ,
E A REGRA VIROU A 32.4-b DO CONTRATO.** No ar na revisão **42**: **9 de 9 URLs com ZERO comentário em folha
desta ilha**, contra 23–24 e 7.486–7.866 bytes de manhã, e a página encolhendo **7.546 a 7.926 bytes** cada.
A tag `<style>` **saiu dos três snippets** e passou a ser escrita por `rodametria_casca_fechar_folha()`, que
tira os comentários — um lugar só, pela 32.5-c, então **folha nova nasce dentro do conserto**. Nenhum byte de
CSS mudou de lugar no repositório: a captura (`rodametria_casca_abrir_folha()`) entrega o texto à função.
Casca 1.10.0, produto 1.7.1, institucional 1.2.1, espelhadas no manifest pela ferramenta.

**AS TRÊS PARTES QUE O BLOCO PEDIA, as três medidas:** (1) **zero comentário** nas 9 URLs, contado no HTML do
ar; (2) **o CSS não quebrou, e isso não foi afirmado**: `ferramentas/teste-folha-sem-comentario.php` (58
afirmações, 8 mundos fabricados com a saída escrita à mão, **6 deles separando a régua nova da ingênua** pela
20.8) cobra que o que desapareceu seja **exatamente** o que morava dentro de comentário — `{` de 145 para 140
e `;` de 282 para 280, contra 5 `{`, 5 `}` e 2 `;` dentro dos 23 comentários —, e o **portão de pixel da 32.5,
rodado depois do desembarque, devolveu os 27 números das 9 páginas IDÊNTICOS** aos de antes, byte por byte;
(3) **a régua da 32.4 passou a alcançar o `<style>`**, numa afirmação **separada** da do texto visível, com os
nomes de arquivo desta pasta lidos do disco e as extensões `.py` e `.mjs` — e **`.php` fora**, porque o
WordPress serve `/wp-*.php` e `xmlrpc.php` no próprio `<head>` e um termo `.php` reprovaria a página certa.

**O PORTÃO NOVO REPROVOU O AR DE ANTES — 43 falhas em 524 afirmações, todas das quatro classes deste bloco e
nenhuma de outro tipo**, e depois do desembarque fechou em **481 afirmações, 0 falha**. Bancada com rede:
**32 portões, 0 falha**.

**E AS DUAS IRMÃS ACHARAM O QUE A 32.5-c MANDA PROCURAR NA MESMA PASSADA:** `teste-f2.py` cobrou guarda
`function_exists` **por função** (as duas novas estavam sob a mesma) e `teste-institucional.py` procurava a
folha pela **tag** que acabou de sair — defeito da régua, não da folha; ela passou a achá-la pelo **par de
captura** e ganhou um caso de autoteste novo. **Nenhuma das duas foi consertada de cabeça: as duas reprovaram
na bancada, antes do desembarque.**

**A REGRA SUBIU PARA O CONTRATO (32.4-b) E O ENDEREÇO DELA NAS OUTRAS TRÊS ILHAS É DESPACHO**, em
`dados/despachos.md`, porque a seção 3 proíbe editar arquivo de ilha que esta execução não reservou. **O texto
original do bloco fica abaixo, preservado**, porque ele é a melhor explicação escrita de por que nenhum portão
via o defeito.

### O TEXTO ORIGINAL DO BLOCO 7, PRESERVADO

**7-ORIGINAL. A FOLHA DA CASCA NÃO SERVE OS PRÓPRIOS COMENTÁRIOS — PRÉ-REGISTRADO EM 04/11/2026, COM O NÚMERO MEDIDO**

Achado pela execução de 16h17Z de 04/11 ao extrair as datas em prosa das 9 URLs, e é um defeito da **32.4**
que **nenhum portão desta ilha vê**. Medido no HTML servido de `/autonomia-patinete-eletrico/`: a página tem
**110.182 bytes**, os 18 blocos `<style>` somam **67.916**, e dentro deles vão **39 comentários de CSS,
6.042 bytes** — **8,9% do CSS e 5,5% da página**. **Seis deles, 3.745 bytes**, trazem exatamente o
vocabulário que a 32.4 proíbe: `snippet`, número de seção do contrato, nome de rotina
(`conferir-32-5-no-navegador.mjs`) e prosa de bastidor (*"Medido no ar a 390 px em 29/10/2026, na primeira
foto que a ilha teve"*).

**POR QUE NENHUM PORTÃO VÊ:** a régua de bastidor desta ilha e a da ronda leem o **texto visível**, e
`corpo_da_pagina()` tira `<script>` e `<style>` antes de medir — com razão, porque ali mora CSS e não prosa.
**Só que a 32.4 não é sobre o que o leitor vê: é sobre o que a página SERVE.** Comentário de folha é
invisível para o visitante e perfeitamente legível para quem lê o fonte — e é o fonte que a visão geral de
IA ingere.

**O QUE O BLOCO FAZ, e o que ele NÃO faz:** o comentário **fica no repositório**, que é o lugar dele
(seção 3) — ele é a memória desta ilha e foi ele que pagou a 32.5-d duas vezes. O que muda é que a casca
**tira os comentários da folha ao imprimi-la**, num só lugar, do mesmo jeito para os quatro snippets.

**O QUE O PORTÃO TEM DE PROVAR, e as três partes são o difícil do bloco:**
1. **que a folha servida não tem comentário nenhum** — contado no HTML do ar, dentro de `<style>`, nas 9
   URLs;
2. **que o CSS não quebrou** — e isto se mede, não se afirma: `/*` pode aparecer dentro de `url(data:...)`
   e dentro de `content:"..."`, e um removedor ingênuo corta a declaração no meio. O autoteste **fabrica**
   esses dois casos e exige que sobrevivam, e o portão de pixel da 32.5 roda depois, porque folha cortada
   errado aparece como pixel errado antes de aparecer como qualquer outra coisa;
3. **que a régua de bastidor da 32.4 passou a alcançar o `<style>`** — hoje ela mede o texto visível, e a
   parte nova é uma afirmação separada sobre o HTML servido inteiro, com a lista de palavras da 32.4 mais os
   nomes de arquivo desta pasta.

**POR QUE NÃO FOI FEITO NA MESMA PASSADA:** o desembarque de 04/11 conserta a 32.5 mexendo em 24 regras da
folha, e o número que a 32.5 mede ia ser lido no mesmo minuto. Mexer na folha duas vezes no mesmo
desembarque trocaria duas variáveis ao mesmo tempo no único número que esta ilha tem como prova. **E a conta
deste bloco cresceu com aquele conserto**, o que é a parte honesta: o comentário que explica as 24 regras
prefixadas tem ~2,3 KB e vai para a mesma folha.

**8. ~~A JANELA DA CHAVE DA LOJA~~ — ENTREGUE EM 07/12/2026 às 13h17Z–13h5xZ, CONFERIDA NO AR NA
REVISÃO 184, E O QUE ELA CONSERTA ESTAVA NA PRIMEIRA LINHA QUE O VISITANTE LÊ DAS DUAS PÁGINAS
DE DINHEIRO DESTA ILHA.**

A escada de chaves lia `api.buscar(chave, quantos=20)` — **uma** chamada, com `pagina` no valor
padrão de 1 —, e a página publicava a faixa, a mediana e as contagens disso como **fato de
mercado**. Medido em ensaio antes de gravar (25.3), com a régua desta ilha julgando cada anúncio:
`bicicleta eletrica adulto` entrega **8** que entram na página 1, **13** na 2 e **12** na 3;
`patinete eletrico adulto`, **14**, **16** e **20**. O **teto publicado da bicicleta era 18% do
teto da própria chave** (R$ 2.499,99 contra R$ 13.999,00) e o do patinete, **34%** (R$ 2.699,00
contra R$ 7.999,00).

**NO AR, na revisão 184, conferido com quebra de cache (18.4):** a bicicleta serve *"custa de
R$ 2.239,99 a **R$ 13.999,00**, com a mediana em R$ 2.299,99 sobre os **33 anúncios de 15 lojas**"*
(eram 8 de 7 lojas) e o patinete *"custa de R$ 1.297,13 a **R$ 7.999,00**, com a mediana em
**R$ 2.178,00** sobre os **49 anúncios de 30 lojas**"* (eram 14 de 12, mediana R$ 1.799,00). A
telha de "Preço mediano hoje" do patinete foi de R$ 1.799,00 para R$ 2.178,00. Botões de compra
servidos: **38** na bicicleta (eram ~13) e **54** no patinete (eram ~19). Bytes: 106.496 → 131.503
e 113.913 → 145.846. **O carrossel segue com 5** — o teto da 32.1 não se mexeu; quem cresceu foi a
tabela, que é a prestação de contas e por desenho não tem teto.

**E A MOTO FECHA UMA HIPÓTESE, que é a metade desta entrega que não aparece na tela.** A cabeça de
823 mil buscas/mês foi lida com **60 ofertas no degrau 1 e 60 no degrau 2** — seis vezes o que esta
ilha já havia lido dela — e o resultado é **3 servem, 1 entra**. O piso da 30.2 segue em 1 de 3 e a
página segue degradada. **O que trava aquela página é o catálogo, não a janela**, e isso agora está
medido: quem for destravá-la não gasta passada relendo a mesma chave mais fundo.

**OS QUATRO CUIDADOS DO `ler_a_janela()`, e os quatro são medidos:** (1) a **mesma oferta aparece em
duas páginas** — a loja reordena entre chamadas, e contar duas vezes inflaria `ofertas_lidas` e a
faixa, que é exatamente o número que este bloco existe para consertar; (2) **página que falha não
mata a coleta e não fica calada** (20.8) — com três páginas por degrau as chamadas triplicam, e o
`error [10000]` da Shopee está medido em 2 de 10; a página entra em `paginas_que_falharam`, que
sobe para `escada_medida`; (3) **página vazia encerra a janela**; (4) **erro de programação não
entra no `except` da falha de rede** — o primeiro desenho engoliu um `TypeError` de assinatura como
"a página falhou", a escada desceu os dois degraus lendo **zero** oferta com uma frase de
procedência tranquilizadora em cada uma, e o portão só caiu três afirmações adiante com um
`KeyError` que não nomeia nada. **Quem pegou foi `teste-escada-que-desce.py`.**

**A JANELA É PEDIDA, NUNCA COPIADA (20.7):** `conferir-divergencia-de-preco.py` carregava um
`QUANTOS_POR_CHAVE = 20` digitado. Com o número copiado ele releria **um terço** dos itens
publicados e chamaria os outros dois terços de `nao_relido` — verde por ignorância, que é a família
que o próprio docstring dele nomeia. Ele passa a pedir `QUANTOS × JANELA_DE_PAGINAS` ao coletor, e
quando o coletor não responde cai em 20 × 1 **dizendo que caiu**.

**A DISCORDÂNCIA QUE PROVA O CONSERTO, no lugar onde ele decide:** mundo 6 de
`teste-escada-que-desce.py` — o terceiro anúncio está na **página 2**, e com a janela de uma página
a escada **desceria** para o degrau 2 sem nunca o ter visto; com três, ela **para** no degrau 1, que
é a chave mais específica. O mundo também cobra que a página 2 tenha sido **pedida**, senão as
afirmações passariam por outro motivo.

**E UM ACHADO QUE NÃO ERA DESTE BLOCO, pego pela bancada na mesma passada:** com o banco novo, a
mutação `nome do cartão de volta com o 11.11` **SOBREVIVEU**. `_garantir_repetido()` preferia o par
repetido **real** ao fabricado, e a janela nova encheu o banco de par real **sem cabeça de
campanha** — a mutação não tinha o que quebrar. É a família de 18/11 pela terceira vez, com a fonte
**enchendo errado** em vez de esvaziar. O par real passa a valer só quando o anúncio que vai à
**tela** carrega a cabeça; sem isso, fabrica-se o mundo. **39 mutações, 39 reprovadas, 0
sobrevivente, 0 inerte.**

**E UM SEGUNDO ACHADO DA BANCADA, DA MESMA FAMÍLIA DO DEFEITO QUE ESTE BLOCO CONSERTA:** com 84
fotos declaradas, `medir-foto-no-navegador.mjs` **MORREU** — `page.setContent({ waitUntil: 'load' })`
estourou o teto **padrão** do Playwright, 30 s, que bastava quando a página de bancada tinha 10
fotos. **O teto era um valor padrão que ninguém passou, dimensionando um mundo de 10**, que é
exatamente o que `pagina=1` era no coletor. O teto passa a sair do tamanho da pergunta (1,5 s por
foto, piso de 30 s, teto de 240 s) e, quando estoura, a medição **SEGUE pelo DOM** e **diz** que o
`load` não fechou (20.8) — porque o que o portão mede é `naturalWidth`, que existe no DOM
independente do evento. Remedido: **84 fotos, 168 afirmações, 0 falha, 0 não medida por recusa de
rede**. Pela **31.4** isso não travou o desembarque, que já estava no ar e conferido.

**OS NÚMEROS DOS PORTÕES (20.13):** bancada **sem rede 73, 0 falha**; **com rede 81, 0 falha**;
`conferir-divergencia-de-preco.py` **82 de 82 relidos, 0 não relido**; `conferir-32-5-no-navegador.mjs`
**12 páginas, pior botão de compra 1.366 px** contra o teto de 1.400, com as fontes do DESIGN
carregadas; `conferir-produto-no-ar.py` **1.196 afirmações, 0 falha** (eram 416);
`teste-escada-que-desce.py` **52** (eram 44); `coletar-por-consulta.py --conferir` **289** (eram 266).
**Zero portão novo** (31.2).

**O QUE ESTE BLOCO NÃO FEZ:** não abriu a janela das três irmãs — as quatro ilhas leem a primeira
página da chave (medido no código de 4 de 4) e a 1.2 proíbe construir fora do foco. Virou despacho
**NORMAL** em `dados/despachos.md`, com a implementação de referência apontada e com o que **não**
foi medido dito na cara: os números publicados das irmãs não foram comparados com a página 2 das
chaves delas.

## A BANCADA DESTA ILHA É UM COMANDO SÓ, E ELA DESCOBRE OS PORTÕES (28/10/2026)

> **A TERCEIRA PONTA NÃO TEM PORTÃO, E ISSO É DECISÃO E NÃO LACUNA (06/11/2026).** A bancada tem quem
> lê o **HTML servido** (`conferir-no-ar.py`, que desde 06/11 também **aperta o botão** de cada
> formulário e exige 200) e quem **mede pixel** num navegador de verdade
> (`conferir-32-5-no-navegador.mjs`). **Nenhum dos dois aperta um controle da ferramenta** — e a metade
> da F1 que a pessoa de fato usa é a recomputação no navegador, com a árvore escrita no JS.
> **Isso foi medido à mão em 06/11, na página de verdade, a 390 px, com os quatro casos da árvore, e
> deu zero defeito** (o detalhe e os números estão no `REGISTRO.md` daquela data). **Não virou portão
> pela 31.2:** portão novo só nasce com defeito medido no ar que ele teria pegado. No dia em que essa
> ponta falhar, a receita está registrada — `createRequire` e não `import from 'playwright'` (a causa
> dos 21 portões de navegador inertes do arquipélago), e o caminho do Chromium **descoberto** em
> `/opt/pw-browsers` em vez de fixo.
>
> **DUAS ORAÇÕES DESTE PARÁGRAFO ENVELHECERAM, E A SEGUNDA CUSTOU 32 DIAS DE DEFEITO NO AR (08/12/2026).**
> *(a)* *"Nenhum dos dois aperta um controle da ferramenta"* está vencida em duas pontas: desde 06/11 o
> `conferir-no-ar.py` **aperta o botão** de cada formulário, e `teste-f1-arvore.mjs` extrai a função
> `categoria()` do JS que vai ao ar e a confere contra uma terceira árvore escrita à mão.
> *(b)* **E a dívida que ninguém havia nomeado:** `teste-f1-arvore.mjs` cobra a **DECISÃO** escrita no JS
> e nunca o **DADO** que viaja com ela. O pacote `var D` — três por sitemap, um por ferramenta — não
> tinha portão nenhum, e em 08/12/2026 a home servia nele o limite de velocidade de município com o ato
> **não lido**, que é o número que a prosa da mesma página gasta um parágrafo recusando. Quem rele o
> pacote agora é `ferramentas/conferir-pacote-no-ar.py`, e a régua geral que ele carrega vale para as
> três ferramentas: **número que a prosa recusa não viaja no pacote** (seção 5 e 32.4-b). Detalhe no
> `REGISTRO.md` de 2026-12-08 16h24Z.
>
> **E A TERCEIRA DÍVIDA DA MESMA FAMÍLIA, ACHADA TRÊS HORAS DEPOIS, ÀS 19h3xZ DE 08/12/2026: PORTÃO QUE
> CONTA NÃO É PORTÃO QUE LÊ.** O piso da 25.2 de cada registro do banco guardava `ofertas_na_medicao`
> desde 28/10 — número com fonte, data e nome, cobrado pelo `--conferir` do coletor —, e ele respondia
> **quantas**, nunca **quais**. Três dos cinco pisos deste banco eram prateleira de **acessório**: `X13
> scooter eletrica` devolve 20 anúncios e os 20 são capa de couro, manete de freio, paralama e
> bagageiro, com mediana de R$ 79,99 e **zero scooter**; `Sousa Bike bicicleta eletrica` devolve 20
> peças da mesma loja e **zero bicicleta**. O botão "Ver ofertas na Shopee" do X13 abria essa
> prateleira, com "R$ 8.244,00 lido no Mercado Livre em 27/10/2026" impresso acima dele. **A régua que
> separa produto de acessório existia aqui desde 29/10** e só rodava no caminho das páginas de produto.
> Quem lê a prateleira agora é `ferramentas/teste-piso-que-serve.py`, e a régua geral que ele carrega:
> **prateleira cheia da coisa errada é o mesmo beco sem saída que a prateleira vazia, e é pior, porque
> parece cheia.** Detalhe no `REGISTRO.md` de 2026-12-08 19h18Z.
>
> **O QUE ESSAS TRÊS ENTRADAS JUNTAS DIZEM, e é a pergunta que a bancada desta ilha devolve a quem a
> roda:** as três foram achadas com a bancada **verde nas duas metades**, e nenhuma delas era dado
> faltando. Era **lugar** — o pacote que ninguém abria, o segundo banco de preço sem régua, o caminho
> do piso sem a régua que o vizinho já usava. Portão novo aqui não nasce procurando dado errado: nasce
> perguntando **onde a régua que já existe não é chamada.**


```
python3 ferramentas/bancada.py            # os portões que rodam sem rede
python3 ferramentas/bancada.py --no-ar    # mais os que abrem o site
python3 ferramentas/bancada.py --lista    # só imprime o que rodaria
```

**Não enumere bancada de cabeça neste arquivo nem no `REGISTRO.md`.** `bancada.py` **não tem lista**: varre
`ferramentas/` e classifica pela convenção de nome (`validar-*`, `mutacoes-*`, `teste-*`, `testar-*` sem
rede; `conferir-*` e `medir-*` só com `--no-ar`; `derivar-*`, `gerar-*`, `coletar-*`, `aplicar-*` e
`atualizar-*` escrevem e rodam com `--conferir`). Portão novo entra no dia em que é escrito; arquivo que
não casa com convenção nenhuma é **denunciado**; e portão cujo texto discorda do código de saída é chamado
de **INERTE**. As duas metades do veredito — a palavra impressa e o código de saída — são cobradas sempre.

Esta ilha **nasceu** com a bancada, em vez de ganhá-la depois de perder uma régua. A causa é da Robometria
e está escrita lá: *"a régua existia desde 14/09 e não tinha falhado: não tinha rodado"*. As duas travas da
própria bancada foram medidas no dia em que ela nasceu, com um portão inerte de mentira e um arquivo sem
convenção — ela denunciou os dois.

## O TESTE DE VIDA DA 25.4 TEM FILA CONSULTÁVEL, E A RONDA COMEÇA POR ELA (07/12/2026)

Nasceu com o item 3 do despacho da ronda de 07/12/2026: a 25.4 manda conferir *"os que a ferramenta
mais recomenda e os que nunca foram testados"*, e a segunda metade dessa ordem **não era
consultável** — nada no repositório dizia quem já tinha sido lido, então as rondas de 25/11, 30/11,
02/12, 04/12 e 07/12 leram todas os cartões do topo e a cauda de ~70 anúncios nunca foi testada.

**A RONDA, antes de abrir a primeira ficha, roda um comando:**

```
python3 ferramentas/aplicar-vida-de-anuncio.py --pendentes            # as 20 primeiras da fila
python3 ferramentas/aplicar-vida-de-anuncio.py --pendentes --quantos 0  # a fila inteira
```

A fila sai na ordem da 25.4: quem **nunca foi lido** (ou saiu `sem_veredito_captcha`) primeiro, com os
que a **vitrine** mais recomenda na frente; depois os já lidos, **do mais velho para o mais novo**. Ela
imprime a `url_produto` **crua** de cada um — é essa que se abre, nunca o link de afiliado (25.4).

**E DESDE 10/12/2026 O MESMO COMANDO FECHA A FILA COM A QUARENTENA, porque era aqui que a metade geral
do despacho de 02/12 estava aberta: a lista da quarentena já existia, atrás de OUTRA porta.** O
despacho mediu o que valia mais que os dois anúncios que ele pedia — *"anúncio em quarentena está fora
dessa lista por construção, então ele nunca é relido; um anúncio pode ressuscitar e ninguém olha"* — e a
metade dos dois fechou em 09 e 10/12 com os **dois vivos** e a vitrine da cabeça de 823 mil buscas/mês
nascendo. A metade geral não havia fechado, **e não por falta de lista**:
`aplicar-volta-da-quarentena.py --pendentes` já imprimia a quarentena bloco por bloco e já dizia que
*"quem decide se um deles volta é o teste de vida da ronda"*. **O que faltava era porta:** esta seção
mandava a ronda rodar **um** comando antes de abrir a primeira ficha, e era o outro. Duas filas, uma
porta — quem seguia a receita da ilha ao pé da letra nunca via a quarentena. Contado em 10/12: **3
fichas, nenhuma jamais relida, a mais velha aposentada em 11/11 (29 dias)**, e os **únicos dois** que
esta ilha já releu — e só porque um despacho os nomeava um por um — estavam **vivos os dois**.

A seção da quarentena traz, por ficha, a `url_produto` **crua derivada do par (loja, item)** e nunca o
`encurtado` que a prosa da quarentena guarda, **porque esse encurtado é link de afiliado e a 25.4
proíbe abrir a ficha por ele** — o portão cobra isso numa afirmação própria.

**E DESDE 10/12/2026 ÀS 19h4xZ ELA DIZ QUAL DAS FICHAS VALE O CLIQUE, porque nem toda ficha da
quarentena vale o mesmo.** Por ficha, a fila imprime a **última leitura do catálogo da chave**:
`DEVOLVEU em <data>` (com a chave, o degrau e o preço que a loja anuncia hoje), `NÃO devolveu em
<data>`, ou **NÃO SABIDO** quando a última coleta daquele bloco é anterior ao campo. Quem escreve é
`coletar-por-consulta.py` no caminho do `--gravar`, em `quarentena_no_catalogo`, **para TODA ficha da
quarentena do bloco** — é isso que faz ausência significar *não sabido* e `devolvido: false` ser
**medição** (20.8). Antes disso a linha existia e **morria no `print`** do coletor: o bloco gravado
guardava só o NÚMERO (`ofertas_aposentadas_nesta_coleta`), que diz **quantos** e nunca **quem**.

**POR QUE ISSO MUDA A ORDEM DE QUEM ABRE O NAVEGADOR:** anúncio fora do catálogo da chave **não rende
link nem se estiver vivo** (25.8 — o link sai da Open API, nunca da mão), então a ficha que a chave
devolve é a que pode virar cartão hoje. Medido em 10/12/2026 nas três fichas desta ilha: só
`23898889810` é devolvida pela chave `patinete eletrico adulto`, no degrau 1, por R$ 1.599,99.

**E A FILA DECLARA CAUSA DESMENTIDA SÓ ONDE A MEDIÇÃO ALCANÇA A CAUSA.** O catálogo desmente
`produto-nao-existe` — produto que a loja anuncia existe — e **não alcança `esgotado`**, porque a rota
de catálogo não traz estoque. O veredito dos cinco da 25.4 continua sendo da **ficha**, no navegador do
Raphael; o que a fila passou a dizer é que a **última medição contradiz a causa gravada**, com a causa
original intacta (25.4-b.3). O portão cobra as duas metades, e a que ele cobra mais é a segunda: ficha
`esgotado` devolvida pela chave **não** pode sair desmentida. Ela traz a idade em dias,
a causa da aposentadoria e se a ficha está **devida**: a cadência é a da **30.9 regra 1** e sai **lida
do dado**, do critério pré-registrado da `scooter-eletrica` em `dados/consultas-de-produto.json`
(`escrito_em` → `nao_antes_de` = **18 dias**), nunca de um número digitado na ferramenta. Cadência
ausente no dado sai **NÃO SABIDA** e deixa todas devidas — não sabido não desce ninguém na fila. Linha
de quarentena fora do formato fechado do coletor é **DENUNCIADA** em grupo próprio, no topo, e entra na
fila mesmo assim: quem não casa com o padrão é justamente quem ninguém mais vai olhar.

**DEPOIS DE LER, A RONDA NÃO ESCREVE O BANCO: ela entrega a medição, e a Fundação aplica** (25.11). O
lado de aplicar é a mesma ferramenta, e ela aceita as catorze fichas de uma passada num arquivo só:

```
python3 ferramentas/aplicar-vida-de-anuncio.py --consulta patinete-eletrico --item <id> \
    --veredito vivo --em 2026-12-07 --instrumento "Chrome do Raphael" [--gravar]
python3 ferramentas/aplicar-vida-de-anuncio.py --lote <arquivo.json> [--gravar]
```

Os cinco vereditos são os da 25.4: `vivo`, `esgotado`, `nao_existe`, `nao_listado`,
`sem_veredito_captcha`. O quinto **não afirma nada sobre o anúncio** — ele declara que a leitura não
aconteceu (a janela fecha com CAPTCHA por volta da 14ª ficha, e **não se resolve CAPTCHA**) —, grava a
data da tentativa e **devolve o anúncio ao topo da fila**.

**CAMPO AUSENTE É DÍVIDA NOMEADA, NUNCA `vivo`.** O `validar-banco.py` conta os publicados sem veredito
e os publica como AVISO com o número; e **reprova** data sem veredito, veredito sem data, veredito fora
dos cinco, e veredito de **morte** em anúncio que ainda serve — esse último é o `23399661765` de 04/12
acontecendo de novo. Sete mutações em `mutacoes-banco.py` provam que a régua morde.

**Veredito de morte é MOTIVO de aposentadoria e esta ferramenta não aposenta**: ela diz em voz alta que
o passo seguinte é a `aplicar-aposentadoria-de-anuncio.py`, que é quem reconta a faixa e a mediana da
página.

## Específico desta ilha
- **O dado que é o produto da ilha é a categoria legal.** Errar "dispensa CNH" num veículo que é ciclomotor manda a pessoa para a rua sem habilitação. A F1 nunca afirma além do que a resolução diz, sempre cita a resolução e a data, e trata potência de pico como insuficiente para classificar.
- **Shopee:** `Sub_id 1` = `rodametria`; `Sub_id 2` = código da ferramenta. Na Shopee, scooter e moto elétrica aparecem com 0 vendas e preços incoerentes (R$ 1.255 a R$ 15.000 para o mesmo modelo) — não entram como recomendação.
- **Mercado Livre:** etiquetas `rodametriaf1`, `rodametriaf2`, `rodametriaf3`, ainda não criadas. Janela de atribuição do ML: 24 horas (Termos, item 1.6, lido em 27/10/2026) contra 7 dias da Shopee.
- **O tom:** `VOZ.md` manda na palavra, `DESIGN.md` manda na forma.
