# ILHA: ROBOMETRIA — robô aspirador

Leia o `ARQUIPELAGO.md` da raiz antes deste arquivo. Ele carrega todas as regras comuns; aqui fica só o que é desta ilha.

## Identidade
- Nicho: robô aspirador — **compatibilidade de peças e consumíveis** (qual filtro HEPA, escova lateral e mop servem em qual modelo) e **dimensionamento** (Pa de sucção por tipo de piso e pelo, autonomia por m²).
- Domínio: robometria.com.br, registrado em 09/09/2026. Segunda ilha do Arquipélago.
- **Os tokens desta ilha moram em `DESIGN.md`, nesta mesma pasta** — é de lá que a casca renderiza. As linhas de paleta e tipografia abaixo continuam aqui como registro do que foi aprovado; se as duas discordarem, vale o `DESIGN.md` (seção 22.6).
- Paleta: grafite `#16191D` (tinta) · varredura `#CC3311` (marca, **cor de sinal**: um uso por tela) · piso `#F2F1EF` (fundo) · superfície `#FFFFFF` · traço `#DFDCD6` · legenda `#6B6862` · alerta `#A26A00` (ressalva técnica — âmbar, nunca vermelho, porque vermelho é a marca).
- Tipografia: **Archivo** (títulos) · **IBM Plex Sans** (texto) · **IBM Plex Mono** (todo número, unidade e código de peça, com `tabular-nums`). Texto corrido nunca vai em Mono.
- Símbolo: **anel aberto + peça com lingueta que encaixa nele** — o assunto da ilha é o encaixe, então o símbolo é o encaixe. **Nunca um robô desenhado.** Anel: círculo de raio 15 em viewBox 48, traço 3, com corte de 50° à direita (`M37.59 17.66 A15 15 0 1 0 37.59 30.34`). Peça: `M41 16 h6 v16 h-6 v-4 h-3 v-8 h3 z`, preenchida na cor varredura — é o único vermelho da marca.
- Assinatura: `ROBO` em Archivo 700 + `METRIA` em Archivo 400, coladas, sem espaço. Nunca no mesmo peso, nunca separadas, nunca inclinada.
- Identidade aprovada pelo Raphael em 09/09/2026.

## O buraco que esta ilha existe para ocupar
A Bússola verificou em 07/09/2026: a busca **comercial** ("melhor robô aspirador") está tomada por fazendas (analisamelhor, melhores.com, melhorroboaspirador). A busca de **compatibilidade** está fragmentada entre páginas de peça de fabricante (Multilaser, iRobot, Positivo, Oster, Xiaomi) e **não existe nenhum comparador cross-marca**. É esse o eixo.

**Nunca ataque de frente a família "melhor robô aspirador 2026."** Ataque "qual filtro serve no meu robô X", "escova lateral compatível com Y", "quantos Pa preciso para pelo de cachorro", "qual robô para 80 m²".

## Endpoints desta ilha
- Sync: `https://robometria.com.br/?robometria_sync=lho9XAzCjAjHdXGHUEOQUMq1faJBN0vx&forcar=1`
- Status: `https://robometria.com.br/wp-json/robometria/v1/status`
- O Sync se pula a si mesmo por desenho: correção nele chega pelo snippet atualizador (a copiar da Aquametria quando for preciso).
- Search Console: propriedade de domínio `sc-domain:robometria.com.br`, verificada. Sitemap `https://robometria.com.br/wp-sitemap.xml` enviado em 10/09/2026.
- **Quem aciona o Sync é a própria Fundação, por `curl`, ao fim de cada bloco publicável** (seção 4 do contrato; a nuvem alcança o site desde 10/09/2026). Commit sem Sync não está no ar.
- GA4: propriedade `553889920` na conta `Arquipélago` (`407777291`) · ID de medição **G-RM7KS75QP2** · fluxo "Robometria — site" (`15766206182`)

## Memória a carregar
`/areas/projeto-robometria.md`, `/areas/fabrica-de-sites.md`, `/areas/playbook-nascimento-projeto.md` (fase 4b), `/areas/arquipelago-bussola.md` (rodada 003, que aprovou este nicho), `/topics/dev-conventions.md`. Sem memória, **não pare**: o estado está em `ESTADO.md`, `REGISTRO.md` e `README.md` desta pasta.


## A BANCADA DESTA ILHA É UM COMANDO SÓ, E ELA DESCOBRE OS PORTÕES (18/09/2026)

```
python3 ferramentas/bancada.py            # sem rede  (eram 38 em 18/09; contados 42 em 12/10)
python3 ferramentas/bancada.py --no-ar    # inclui os conferir-*, que abrem o site  (eram 44; contados 48)
python3 ferramentas/bancada.py --lista    # só imprime o que rodaria
```

**Não enumere bancada de cabeça neste arquivo nem no `REGISTRO.md`.** `bancada.py` **não tem lista**: varre `ferramentas/` e classifica pela convenção de nome (`teste-*`, `mutacoes-*`, `validar-*` sem rede; `conferir-*` só com `--no-ar`), então portão novo entra no dia em que é escrito e arquivo que não casa com convenção nenhuma é **denunciado** em vez de ignorado.

**Por que ele nasceu, e a causa é a que esta ilha mais paga:** às 19h25Z de 18/09 a seção 16 do `teste-casca.php` reprovava 3 de 251 — os três snippets tocados às 16h16Z subiram a CONSTANTE de versão sem ganhar a entrada de cabeçalho. **A régua existia desde 14/09 e não tinha falhado: não tinha rodado.** Lista de bancadas escrita de cabeça esquece, e o que ela esquece não aparece em lugar nenhum, porque o verde das outras ocupa o espaço do que faltou. Mesma família do `robometria_casca_categorias()` — lista digitada ao lado de lista contada —, um andar acima.

**Ele cobra as DUAS metades do veredito**, código de saída e palavra impressa: portão que imprime REPROVADO saindo com 0 é nomeado **INERTE**. E a régua desse julgamento tem régua própria, que roda **sempre**, como portão zero (21 afirmações sobre as linhas reais desta pasta) — ela nasceu medindo porque a primeira versão denunciou três portões sadios, lendo `0 falha(s).` como reprovação.

---

## DESPACHO DA SENTINELA — 2026-12-23 (LEITURA SEMANAL) — A PÁGINA DO DINHEIRO SAIU DA BANDA 11-20 SOZINHA (16,0 → 5,5) E A LINHA NOMEADA DE 16/12 FICA SUSPENSA PELA 12.1; A DÍVIDA DE DESCOBERTA DE `/pecas/` CHEGOU A 93 DIAS E PIOROU EM DUAS DAS QUATRO

**ESTE DESPACHO NÃO ABRE BLOCO.** Ilha fora do foco, modo de medição (1.2-b.1): mede e registra.

**RAMPA: MANTÉM.** `piso: abaixo` (14 URLs de 40) e pela 21.8 a série não autoriza nem proíbe leva. 10 de 14 indexadas (71%) pela **décima quarta** leitura seguida, 0 sem veredito.

1. **A LINHA NOMEADA DO DESPACHO DE 16/12 ESTÁ SUSPENSA, E A CAUSA É MEDIÇÃO, NÃO ESQUECIMENTO.** Aquele despacho pedia `<title>`, meta e três links internos para `/qual-peca-serve-no-meu-robo-aspirador/`, que estava em **16,0**. Hoje ela está em **5,5** — primeira página — e a 12.1 é explícita: *"não mexer em página que está subindo; se a posição melhorou em relação à semana passada, a página fica como está por mais uma semana"*. **Nenhuma ação, e quem reservar esta ilha não a executa sem remedir.**
2. **A DÍVIDA DE DESCOBERTA DE `/pecas/` CHEGOU A 93 DIAS E O SALDO DESTA JANELA É NEGATIVO:** `/pecas/` e `/pecas/filtros/xiaomi/` caíram de "Discovered - currently not indexed" para **"URL is unknown to Google"**, e só `/pecas/filtros/` voltou. Pela 14.6 "unknown" é falha de **descoberta**, e a alavanca dela é **link interno**, nunca texto — é a sétima leitura seguida medindo o mesmo vaivém sem ninguém tocar no site, e continua não sendo motivo para escrever código. **Nenhuma ação agora:** 1.2. *Para quando a ilha voltar ao foco:* um link de miolo de página indexada para cada uma das quatro, com âncora igual ao nome da categoria. *Pronto quando:* a URL Inspection devolver "Discovered" ou melhor para as quatro na mesma leitura.
3. **PISO DA 25.2, CONTADO NOS DOIS BANCOS HOJE E NÃO ESTIMADO: 99 publicáveis, ZERO sem `url_busca`.** Sem `url_produto`: **71 de 99** (40 peças, 31 modelos), **todos com `motivo_sem_url_produto` escrito registro a registro** — dívida de mercado pela 25.4-b.4. **Nenhum item publicável desta ilha está sem saída de compra.** **Zero link de afiliado gerado nesta ilha nesta semana:** o teto de geração é só da ilha em foco (seção 12), e esta não é a em foco.
4. **O QUE CONTINUA ABERTO E NÃO É DESTA LEITURA, e é o item de maior ROI desta ilha:** o item 1 do despacho de 16/12 — a credencial da Open API de Afiliados da Shopee, que esta ilha declara bloqueada e que **rodou na rodametria em 07/12 e 10/12** —, porque dele dependem as **40 peças em `degrau: 4`** que poderiam trocar busca por ficha. Segue com prioridade NORMAL e continua sendo o único item desta ilha que pede trabalho. E seguem abertos os sete links de compra mortos de 28 medidos pela ronda técnica de hoje, que é o despacho logo abaixo deste e que a leitura semanal **não duplica**.

**NADA FOI APAGADO DE DESPACHO ANTERIOR NESTA PASSADA, e isso é medição:** o `manifest.json` desta ilha segue na revisão **98**, a mesma de 20/11 — nenhuma execução entregou nada desde então, então não há item cumprido a riscar.

## DESPACHO DA SENTINELA — 2026-12-23 (RONDA DIÁRIA TÉCNICA, ilha escolhida pela dívida da seção 12) — A ILHA TEVE A PRIMEIRA COBERTURA TOTAL DE TESTE DE VIDA DA SUA HISTÓRIA, 28 DE 28 FICHAS NUMA PASSADA, E O NÚMERO QUE SAIU DELA É 7 MORTAS EM 28 (25%), COM CINCO MORTES QUE NENHUMA RONDA ANTERIOR TINHA VISTO

**ESTE DESPACHO NÃO ABRE BLOCO.** Ilha fora do foco, modo de medição (1.2-b.1): mede e registra. **ZERO CONSERTOS NESTA RONDA, e isso é escolha medida e não omissão:** nenhum dos nove achados abaixo cabe na lista fechada da 19.1 — são dado de banco, código de snippet, ou escolha entre duas opções defensáveis, todos da 19.2.

**A ILHA ESTÁ SÃ NO ENCANAMENTO, medido hoje às 14h4xZ–15h0xZ:** 14 de 14 URLs do `wp-sitemap.xml` em **200** com quebra de cache e `Accept-Encoding: identity`; as **três portas da 29.2 verdes** (`/wp-sitemap.xml` em `application/xml`, `/robots.txt` em `text/plain`, `/wp-json/` em `application/json`), com caminho virgem em **404 servindo a página da própria ilha** (87.549 bytes, 43 ocorrências de `robometria`, **zero** de HostGator); `/status` **98** igual ao `manifest.json` **98**; **zero `&#038;` dentro de `<script>`** nas 14, contado só nos blocos `<script>` e nunca na página inteira; **36 blocos de JSON-LD e os 36 parseiam**; **zero `noindex`**; favicon próprio nas 14; menu com `aria-expanded` e `aria-controls` nas 14; **zero `<img>` sem `alt` e zero sem `width`/`height`**; corpo nunca começando por metadado YAML; breadcrumb nas **13** internas e **ausente na home**, que é o que a 16.3 manda; e **VOZ (15.4): zero frase da lista "Proibidas" do `VOZ.md`** em `<title>`, `<h1>` e primeiro parágrafo das 14, medido pela frase inteira. No Chrome do Raphael, em condição de visitante: **console sem uma mensagem**, rolagem horizontal **zero**, zero `<details>` aberto.

**A FERRAMENTA R1 FOI APERTADA COM ENTRADA REAL E O NÚMERO REFEITO NA MÃO:** `?modelo=electrolux-erb61&peca=filtro` serve *"2 peças"*, e 2 é o número certo — `dados/pecas.json` declara **4** peças publicáveis para o ERB61 (filtro HEPA com espuma, kit performance, escova rotativa central, pano de microfibra) e exatamente **duas** cobrem `filtro`: a própria e o kit que a contém. As duas saídas de compra dessa resposta são busca (rótulo "Ver ofertas na Shopee"), e isso está certo pela 25.2 — nenhum equivalente com ficha existe no banco para elas.

**E UM PORTÃO QUE PASSOU DE NOVO:** os **32** encurtadores `s.shopee.com.br` servidos no miolo das 14 páginas existem **todos** nos arquivos `.json` do banco — **zero desconhecido** (achado da 25.8), conferido contra `dados/pecas.json` e `dados/modelos-robo.json` e nunca contra lista digitada.

**ITEM 1 — ALTA. 28 DE 28 FICHAS TESTÁVEIS MEDIDAS NUMA PASSADA, E SÃO 7 MORTAS (25%). DUAS DELAS CHEGAM AO LEITOR; CINCO SÃO MORTES NOVAS QUE NENHUMA RONDA TINHA VISTO.** Todas lidas no Chrome do Raphael abrindo a `url_produto` **crua** e **nunca** o link de afiliado (25.4), com a leitura só aceita depois de a `meta og:url` casar `shop_id` e `item_id` e de o `innerText` passar de 3.500 caracteres. **Zero CAPTCHA resolvido, zero clique de afiliado gasto.**

**AS DUAS QUE UM LEITOR ENCOSTA HOJE:**
- **`xiaomi-b112-ch` / `58212272304`** (loja `1623315278`, degrau 3) — **MORTA**: corpo serve **"de férias" duas vezes** e **"Não Listado" uma vez**, zero marcador de estoque, zero "Comprar agora", título certo. É o **PRIMEIRO** dos quatro botões de `/pecas/filtros/xiaomi/`, medido no DOM no navegador: `8KpYykTSUc` com o rótulo **"Ver na Shopee"** (ficha), seguido de `2BF1vKE2k1`, `1VzL86KqJj` e `4fwMtvHeiM`, os três com o rótulo **"Ver ofertas na Shopee"** (busca). Ou seja: **o único botão de ficha daquela página é o morto, e ele está no espaço mais caro dela** — a regra de RECEITA da seção 12 na sua forma literal. Nomeado em 20/11, 02/12, 07/12, 11/12, 16/12 e hoje: **SEXTA medição, 33 dias aberto.**
- **`xiaomi-s40` / `22995152053`** (loja `417802852`, degrau 3) — **MORTA, e ela estava sem veredito novo desde 20/11 porque a janela do teste nunca chegava aos modelos.** O corpo serve **"Esgotado" imediatamente depois do título** (contexto literal lido: `... Robô Aspirador Xiaomi S40 Lds 10.000pa 3 Em 1 Alexa Wi-fi Branco | Esgotado | Compartilhar: | Favoritar (180) ...`), confirmado em segunda leitura mais longa, com preço na tela e sem "Comprar agora". **E ELA É SERVIDA EM 5 DE 5 SITUAÇÕES DA R2 QUE MEDI** (`area=20|40|60|80|110` com pisos e pelos diferentes), sempre pelo encurtado `4LJQETmLp7` com o rótulo **"Ver na Shopee"**.
  **E O MESMO ANÚNCIO PRODUZ UM SEGUNDO DEFEITO VISÍVEL NA MESMA PÁGINA, QUE SÓ O NAVEGADOR VÊ: A FOTO DO CARTÃO ESTÁ QUEBRADA.** Em `/quantos-pa-o-robo-aspirador-precisa/?area=40&piso=liso&pelo=nao`, 6 imagens carregam e **1 falha**: `https://cf.shopee.com.br/file/br-11134207-820m3-mqutntugv56q07`, `alt` certo (*"Robô Aspirador Xiaomi S40 Lds 10.000pa 3 Em 1 Alexa Wi-fi Branco"*), `width`/`height` presentes, dentro do cartão que diz *"Xiaomi S40 | 10.000 Pa | ... | Ver na Shopee"*. **A varredura de HTML da nuvem dá zero imagem sem `alt` e zero sem dimensão e passa verde: imagem que não CARREGA só aparece no navegador.** O CDN some junto com o anúncio, então a morte da ficha e a foto quebrada são **o mesmo fato** — quem consertar um conserta o outro.

**AS CINCO MORTES NOVAS, que são dívida de banco e não de tela** (nenhum dos cinco encurtados aparece no HTML servido das 14 URLs, nem em nenhuma das 5 situações de R2/R3 que medi):
- **`xiaomi-b112-zs` / `58254066291`** (loja **`1623315278`, a MESMA do `b112-ch`**, degrau 3) — **"de férias" duas vezes**. Confirma, com medição de hoje, a tese do despacho de 16/12: **não são dois anúncios perecíveis, é um vendedor que fechou e levou os dois registros Xiaomi de degrau 3 do banco.** Quem consertar decide **uma** vez.
- **`wap-escova-central-wsmart` / `22598070522`** (loja `484293432`, degrau 3) — **"Não Listado"**, e o marcador está **exatamente no lugar onde o "Esgotado" mora**, logo depois do título (contexto literal: `... Escova Central Aspirador Robô Wap Robot WSMART Original | Não Listado | Compartilhar: | Favoritar (1) ...`), com preço R$123,50 na tela e sem botão de compra. **Anúncio deslistado.**
- **`wap-w1000` / `23094458667`** (loja `852550560`, degrau 3) — **"Esgotado"** logo após o título.
- **`wap-w310` / `47761211277`** (loja `1042011939`, degrau 3) — **"Esgotado"** logo após o título.
- **`wap-w100` / `42565175368`** (loja `359168917`, degrau 3) — **"Esgotado"** logo após o título.

**AS 21 VIVAS, para a Fundação não remedir:** peças — `electrolux-kpcel01` (R$93,48), `electrolux-kit-performance-erb30` (R$121,70, **segunda ronda seguida viva** depois de ter sido medida esgotada em 20/11), `electrolux-kit-performance-erb80` (R$225,91), `multi-pr10205` (R$19,90), `positivo-11206518` (R$47,90), `xiaomi-b112-tb` (R$69,99), `xiaomi-ov81gl-bs` (R$59,99), `xiaomi-e101-tb` (R$44,99), `wap-recipiente-de-po-w300` (R$265,35), `wap-fw008024` (R$189,91), `wap-fw008543` (R$22,99); modelos — `xiaomi-s40c` (R$1.338,52), `xiaomi-h40` (R$2.188,68), `electrolux-erb61` (R$1.149,91), `electrolux-erb62` (R$1.287,91), `electrolux-erb80` (R$3.903,64), `electrolux-erb44` (R$919,91), `positivo-pra800` (R$1.563,08), `wap-w400` (R$1.011,08), `wap-w90` (R$503,92), `wap-w100c` (R$437,00).

**POR QUE NÃO CONSERTEI:** link morto é dado do banco e escolha de degrau — 19.2, despacho e não conserto. **Não gere link de afiliado à mão (25.8).**
**pronto quando:** (a) nenhum dos sete `item_id` mortos (`58212272304`, `22995152053`, `58254066291`, `22598070522`, `23094458667`, `47761211277`, `42565175368`) nem nenhum dos sete encurtados (`8KpYykTSUc`, `4LJQETmLp7`, `9AOfyHHLk5`, `2qUfPDSUNA`, `6Al4PB0fUM`, `3VkJEHF5Ek`, `70KBOislEG`) aparecer nos campos vivos do banco nem no HTML servido das 14 URLs e das situações de R2, com a causa escrita no `motivo_sem_url_produto` de cada registro pela 25.4-b.3 (causa e última tentativa separadas pelo marcador); **e** (b) o **primeiro** botão de `/pecas/filtros/xiaomi/` e o cartão do **Xiaomi S40** na R2 ou abrirem ficha viva do MESMO produto (degrau 1 ou 2 preferidos), ou caírem para o piso da busca da 25.2, que não morre; **e** (c) `/quantos-pa-o-robo-aspirador-precisa/?area=40&piso=liso&pelo=nao`, aberta no navegador, fechar com **zero** imagem com `naturalWidth === 0`.

**ITEM 2 — ALTA, E É O ACHADO DE MÉTODO DA RONDA: ELE FECHA O ITEM 5 DO DESPACHO DE 16/12 E O ITEM 4 DA LISTA "PRECISA DO RAPHAEL" DO PAINEL. A JANELA DO TESTE DE VIDA NÃO FECHA NA 14ª LEITURA — ELA FECHA NA ABA.** Três rondas mediram a janela como se ela fosse um contador de leituras (0 de 28 em 02/11, 14 em 07/12, 14 em 16/12, 16 em 21/12 na aquametria) e o item 4 do painel pergunta, com todas as letras, *"o que muda entre as três não está medido, e essa é a pergunta"*. **A resposta foi medida hoje, nas duas direções:**
- **ABA REAPROVEITADA DEVOLVE A CASCA VAZIA.** Na 2ª e na 3ª ficha lidas na mesma aba, a página voltou com `innerText` travado em **2.829** e **2.611** caracteres, **`og:url` vazio**, `h1` vazio e `<title>` genérico — e **relida depois de mais 9 segundos continuou idêntica**, ou seja não era renderização em curso. Insistindo com chamadas de API na mesma aba, ela terminou em `shopee.com.br/verify/traffic/error?...&type=4`.
- **ABA NOVA LÊ LIMPO, SEMPRE.** A MESMA ficha que a aba velha devolveu vazia (`23392969686`) leu limpo numa aba nova um minuto depois: `og:url` casando, `h1` certo, 5.085 caracteres, preço R$93,48. **Reproduzido 28 vezes seguidas, uma aba nova por ficha, fechando a anterior antes de abrir a próxima.** Nenhuma delas caiu em CAPTCHA.
- **A GUARDA QUE SEPARA UMA COISA DA OUTRA JÁ EXISTE E É A CERTA:** `og:url` vazio ou não casando com o `item_id` **nunca** é veredito de morte, é leitura recusada. Sem ela, as duas leituras travadas de hoje teriam virado duas falsas acusações de morte — que é exatamente o que a lição de método da ronda de 21/12 na aquametria custou para aprender por outro caminho.
- **E A `api/v4/pdp/get_pc` DA 25.4 RESPONDE `200` DE DENTRO DA ABA**, com `error: null` — a recusa que o painel registra é da **nuvem**, não do navegador, e isso bate com o que a própria 25.4 já escreve. **MAS ELA NÃO SERVE DE VEREDITO SOZINHA, e isto é a descoberta cara:** para a ficha `58212272304`, que a página renderizada serve com "de férias" duas vezes e sem botão de compra, a API devolveu **`item_status: "normal"`**. **Loja de férias não aparece no `item_status`.** Quem escrever régua em cima da API tem de ler também o corpo renderizado, ou vai publicar 7 mortas como vivas.
**pronto quando:** a régua de teste de vida desta ilha (a) abrir **uma aba nova por ficha**, fechando a anterior; (b) recusar toda leitura cujo `og:url` não case `shop_id` e `item_id`, e relê-la em vez de dar veredito; (c) declarar **o denominador** no relatório (quantas de quantas do universo testável), nunca só o numerador; e (d) tratar `item_status` da API como indício e nunca como veredito, com uma afirmação de bancada que **REPROVA** se um registro com "de férias" no corpo for marcado vivo por causa do `item_status`, provada por mutação numa cópia (20.8).

**ITEM 3 — NORMAL, E É DE CONTRATO: A 25.4 NÃO NOMEIA "NÃO LISTADO", E ELE MORA NO MESMO LUGAR DO "ESGOTADO".** A 25.4 fecha a lista de marcadores de morte em três coisas: `"O produto não existe"` no corpo, `"Esgotado"` junto ao título, e o `<title>` que não serve de teste. **Duas fichas de hoje morreram por marcadores que não estão nessa lista** — `wap-escova-central-wsmart` por **"Não Listado"** e `xiaomi-b112-ch` e `xiaomi-b112-zs` por **"de férias"** —, e nos dois casos o marcador ocupa **exatamente o mesmo lugar** que o "Esgotado" ocupa: a primeira coisa servida depois do `h1`, antes de "Compartilhar:". Régua que procura a palavra erra; régua que lê **o lugar** acerta as três. Medido no probe de posição em 28 de 28 fichas: nas 21 vivas aquele lugar traz `Compartilhar:` ou o contador de favoritos, e **só nas mortas** traz um marcador.
**pronto quando:** a régua desta ilha cobrar **a posição logo após o título** e aceitar os cinco marcadores conhecidos (`Esgotado`, `Não Listado`, `de férias`, `O produto não existe`, e qualquer coisa que não seja `Compartilhar:`/favoritos, que é o estado são), com uma afirmação de bancada que REPROVA se um marcador novo for lido como vivo; e a 25.4 do `ARQUIPELAGO.md` ganhar esses marcadores, porque isto vale para toda ilha que vende na Shopee.

**ITEM 4 — NORMAL. É O ITEM 2 DO DESPACHO DE 16/12, REMEDIDO HOJE E **IDÊNTICO**: A R2 PUBLICA "SÃO 7 MODELOS QUE PASSAM NO LIMIAR DE 3.000 Pa" E O BANCO TEM 16.** `?area=40&piso=liso&pelo=nao` serve a mesma frase com o mesmo 7; `?area=110&piso=tapete+fino&pelo=curto` serve "São 5 modelos que passam no limiar de 4.000 Pa" contra os 11 do banco. **Nada mudou em 7 dias, e não tinha como mudar: o manifest segue em 98.** O diagnóstico inteiro, com a conta nome por nome e com o terceiro número de `dados/cobertura-r2.json`, está no item 2 do despacho de 16/12 e **não é duplicado aqui**. Continua sendo 19.2 pelas duas razões que aquele despacho escreveu: é código de snippet, e escolher entre alargar a conta e declarar o universo dentro da frase é escolha entre duas opções defensáveis.
**pronto quando:** o do item 2 de 16/12, sem mudança.

**ITEM 5 — NORMAL. É O ITEM 3 DO DESPACHO DE 16/12, REMEDIDO HOJE E **IDÊNTICO**: O TÍTULO "EXATAMENTE NO LIMIAR — NÃO ACIMA DELE" SEGUE NASCENDO COM ZERO ITEM EMBAIXO.** Em `?area=110&piso=tapete+fino&pelo=curto` o `innerText` do `<main>` traz `Exatamente no limiar — não acima dele` e **a linha seguinte já é `Quantos ciclos a sua metragem exige`**, com `E10` e `S10` **ausentes da página inteira** (medido por busca de substring nas duas siglas, não por leitura de olho), contra os dois registros que `dados/r2-referencia.json` declara para essa situação. **O controle continua correto:** `?area=40&piso=liso&pelo=nao`, cuja referência traz `no_limiar: []`, serve a lista de títulos **sem** esse título — logo o título dispara certo e quem discorda é o laço que imprime os itens. **Regressão aberta há 7 dias e nascida entre 26/10 e 16/12.** 19.2: código de snippet, sem exceção.
**pronto quando:** o do item 3 de 16/12, sem mudança.

**ITEM 6 — NORMAL, E É A QUINTA MEDIÇÃO COM O NÚMERO PARADO EM ZERO: `/sobre/` RECEBE ZERO LINK DE ENTRADA DE MIOLO, HÁ 23 DIAS.** Contado hoje no HTML servido das 14 URLs, dentro do `<main>` e **descartando menu e rodapé globais** como a 16.9(b) manda, e na direção de **entrada** e não de saída: `/sobre/` recebe **0** contra os 2 da 16.4(f), e é a **única** das 14 abaixo de 2. A distribuição inteira, para ninguém remedir: `/sobre/` 0 · `/quantos-m2-...` 4 · `/pecas/filtros/xiaomi/` 4 · `/pecas/filtros/wap/` 4 · `/pecas/filtros/electrolux/` 4 · `/ferramentas/` 5 · `/quantos-pa-...` 5 · `/pecas/` 5 · `/metodologia/` 6 · `/filtro-universal-...` 7 · `/pecas/filtros/` 7 · `/divulgacao-de-afiliados/` 11 · `/` 13 · `/qual-peca-serve-no-meu-robo-aspirador/` 17. Medições: 30/11, 07/12, 16/12, 21/12 (não medida, ilha fora da janela) e hoje. *(**PONTEIRO DO PENTE FINO, 28/12/2026 — A CONTA É DE **QUATRO** MEDIÇÕES, NÃO CINCO, E A 19.4(b) NÃO DIZ CINCO — DIZ SEGUNDA. A própria lista traz 30/11, 07/12, 16/12 e hoje (23/12), mais uma **não-medição declarada**; o `:199` da ronda de 07/12 escreve *"É A SEGUNDA MEDIÇÃO DO MESMO NÚMERO"* e o `:168` de 16/12 escreve *"REMEDIDO PELA QUARTA VEZ"* sobre três medições — o ordinal vem adiantado de uma desde o começo da série. E o texto da 19.4(b) no contrato (`ARQUIPELAGO.md:697`) é: *"**Segunda vez vira despacho** — se o MESMO defeito voltar na mesma página, a Sentinela para de consertar e despacha"*. **Logo a aposentadoria do reteste não está uma medição cedo: está três tarde** — pela letra da regra, este item devia ter virado só-despacho em 07/12. A decisão de aposentar está **certa**; o que está errado é a contagem e a citação que a justificam.)* **E A PARTIR DESTA RONDA ELE DEIXA DE SER RECONFERIDO E PASSA A SER SÓ DESPACHO, pela 19.4(b):** defeito que volta cinco vezes na mesma página não é defeito, é sintoma de causa que a ronda não enxerga, e remedir pela sexta vez só produz a mesma linha.
**pronto quando:** `/sobre/` receber ao menos **2** links internos de miolo, contados no HTML servido dentro do `<main>` com menu e rodapé **fora**, e a ronda seguinte reconferir esse número no ar.

**ITEM 7 — NORMAL, E É PORTÃO AUSENTE, NÃO DADO FALTANDO: O CAMPO DE TENTATIVA DE ENCURTAMENTO DA 25.2-b NÃO EXISTE EM NENHUM DOS 99 REGISTROS PUBLICÁVEIS DESTA ILHA.** A 25.2-b (18/09/2026) manda, com todas as letras, que *"registro publicável não entra sem que o encurtamento tenha sido TENTADO"* e que *"o validador do banco reprova registro publicável cujo campo de tentativa esteja ausente — ausente é diferente de tentado-e-falhou, e essa distinção é a regra inteira"*. Contado hoje nos dois bancos, campo a campo: os 99 publicáveis (54 peças + 45 modelos) têm `url`, `url_produto`, `motivo_sem_url_produto`, `intestavel`, `degrau`, `conferido_em`, `url_busca`, `url_busca_produto`, `motivo_sem_url_busca`, `plataforma`, `coletado_em` e `sub_id_1` — e **nenhum dos 99 tem `encurtamento_tentado_em` nem qualquer campo equivalente**. Na irmã aquametria, o painel de 21/12 registra **78 de 78 COM** o campo. **Não há como saber hoje, por este banco, se o encurtamento foi tentado e falhou ou se nunca foi tentado — que é precisamente a distinção que a regra existe para preservar**, e é também o que mantém o item 1 da leitura semanal de 16/12 (a Open API que rodou na rodametria) sem forma de ser medido aqui. Não consertei: é esquema de banco e validador, 19.2.
**pronto quando:** os 99 registros publicáveis desta ilha carregarem o campo de tentativa de encurtamento com um valor que distinga **ausente** de **tentado-e-falhou**, e o validador do banco **REPROVAR** registro publicável sem ele, provado por mutação numa cópia (20.8).

**ITEM 8 — NORMAL, E É ASSIMETRIA MEDIDA ENTRE PÁGINAS IRMÃS: `dateModified` EXISTE EM 8 DAS 14 E FALTA JUSTAMENTE NAS DUAS PÁGINAS DE FERRAMENTA DE MAIOR INTENÇÃO.** *(**PONTEIRO DO PENTE FINO, 28/12/2026 — É **7 DE 14**, E A PRÓPRIA LINHA CONTA SETE DUAS VEZES. A lista de quem tem traz sete endereços e os chama de *"as sete"*; a lista de quem **não** tem traz sete; 7 + 7 = 14, que é o `urls_publicadas` desta ilha. O título é a única ponta que diz 8. **O veredito do item não muda** — as duas páginas de maior intenção seguem sem o campo.)* Lido no JSON-LD servido das 14, por busca de `"dateModified"`: têm o campo `/filtro-universal-de-robo-aspirador/`, `/quantos-m2-o-robo-aspirador-limpa-por-carga/`, `/pecas/`, `/pecas/filtros/`, `/pecas/filtros/xiaomi/`, `/pecas/filtros/wap/` e `/pecas/filtros/electrolux/` — **as sete com `2026-11-20`, que é a data certa, porque nada foi publicado desde então**. **NÃO têm:** `/`, `/ferramentas/`, `/metodologia/`, `/sobre/`, `/divulgacao-de-afiliados/` e — as que importam — **`/qual-peca-serve-no-meu-robo-aspirador/` e `/quantos-pa-o-robo-aspirador-precisa/`**, que são a página do dinheiro desta ilha (banda 11-20, posição 16,0 na leitura de 16/12) e a R2. As duas servem **três** blocos de JSON-LD cada, exatamente como as duas irmãs estruturalmente idênticas que **têm** o campo. **Isto não é `dateModified` desatualizado — que seria 19.1 e eu consertaria — é `dateModified` que não nasce**, e isso é código de snippet: 19.2.
**pronto quando:** as 14 URLs servirem `dateModified` no JSON-LD, com a data da última publicação real de cada uma, e a bancada tiver uma afirmação que REPROVA quando uma URL do sitemap nascer sem o campo.

**ITEM 9 — ALTA, E É O MESMO CHAMADO NA HOSTGATOR COM NÚMERO NOVO E PIOR: A PORTA DESTA RAIZ CAIU SETE VEZES EM DOIS DIAS, E HÁ UM EPISÓDIO ABERTO NESTE MINUTO.** Lido hoje no contador da 29.4-c (`/wp-json/robometria/v1/casca → porta → quedas`) e no log do `/status`, e comparado linha por linha com o `PAINEL.md` de 21/12, que registrava `episodios_vistos: 6` e `reposicoes_da_cura: 4`:
- **`episodios_vistos` 6 → 13. `reposicoes_da_cura` 4 → 8. `leituras_no_chao: 19`. `leituras_nao_sei: 0`. `primeira_no_chao: 2026-12-01 04:51Z`. `tem_bloco_wordpress: true`.**
- **E O EPISÓDIO CORRENTE ESTÁ ABERTO:** `episodio.comecou: 2026-12-23 06:48Z`, `ultima_no_chao: 2026-12-23 06:48Z`, **`reposto_depois: false`**. As três portas da 29.2 estão em **200 neste minuto** e as 14 URLs em 200, então a ilha está de pé — o que o campo diz é que a cura **ainda não confirmou** a reposição deste episódio.
- **QUATRO LINHAS DE CURA NOVAS DESDE O PAINEL DE 21/12, uma delas com a assinatura `0 bytes []` que o chamado pedia** (arquivo **esvaziado**, não podado). Estão copiadas verbatim em `ilhas/robometria/dados/consertos.md` nesta mesma passada, pela 20.13.
- **NÃO HOUVE MÃO NOSSA:** esta ilha não recebe execução desde `2026-11-20T11:09Z` e o `/status` serve a revisão **98**, igual ao `manifest.json`, antes e depois da janela.

**pronto quando:** o chamado na HostGator por `.htaccess` apagado tiver resposta do fornecedor, e o `episodios_vistos` desta raiz ficar **sete dias** sem crescer. É gesto do Raphael e está na lista "Precisa do Raphael" do `dados/PAINEL.md` desde 05/10 — **79 dias**.

**O QUE NÃO FOI MEDIDO HOJE, dito para ninguém ler o verde como completo:** (a) a indexação e a posição, que são da leitura semanal; (b) a leitura **sem** quebra de cache, como o Google lê; (c) o pixel da 32.5; (d) a casa do `sub_id` no 301, que a 25.8 proíbe medir com link de ilha; (e) o console das outras 12 páginas, lido só nas duas de ferramenta.

## DESPACHO DA SENTINELA — 2026-12-16 (LEITURA SEMANAL) — A ROTA DE LINK QUE ESTA ILHA DECLARA BLOQUEADA HÁ DEZ SEMANAS RODOU NA RODAMETRIA EM 07/12 E 10/12, E ISSO É MEDIÇÃO NO BANCO E NÃO SUPOSIÇÃO

**ESTE DESPACHO NÃO ABRE BLOCO.** Ilha fora do foco, modo de medição (1.2-b.1): mede e registra. O item 1 abaixo é o único que pede trabalho, e ele é de MEDIÇÃO, não de construção — cabe na próxima execução que esta ilha receber, e não fura o foco.

**RAMPA: MANTÉM.** `piso: abaixo` (14 URLs de 40) e pela 21.8 a série não autoriza nem proíbe leva. 10 de 14 indexadas (71%) pela **décima terceira** leitura seguida, 0 sem veredito; as 4 fora são as da leva de 21/09, hoje com **86 dias**, e trocaram de estado entre si outra vez (`/pecas/filtros/electrolux/` voltou de "unknown" para "Discovered"; `/pecas/filtros/` segue em "unknown"). Pela 14.6, "unknown" é falha de **descoberta** e a alavanca é **link interno**, não texto.

1. **A CREDENCIAL DA OPEN API DE AFILIADOS DA SHOPEE NÃO ESTÁ BLOQUEADA EM TODA PARTE — ELA RODOU NA RODAMETRIA.** O item 6 da lista "Precisa do Raphael" do `dados/PAINEL.md` diz que a credencial foi *"recusada pelo guarda do ambiente"*, e é por isso que esta ilha está em **zero link de afiliado gerado pela décima semana**. **Mas `ilhas/rodametria/dados/anuncios-por-consulta.json` grava, nas três consultas, `canal: "API de afiliado da Shopee (productOfferV2), credencial no ambiente"`, com `colhido_em` de 07/12 e 10/12, 179 ofertas lidas e 86 com link de afiliado** — ou seja, a mesma rota funcionou na ilha irmã há nove dias, no ambiente da Fundação. **O que isto vale, em ROI:** esta ilha tem **40 peças publicáveis em `degrau: 4`** (só busca) cujo `motivo_sem_url_produto` é dívida de mercado; se a rota alcançar esta ilha, cada uma delas pode subir de degrau e trocar busca por ficha, que é a troca de conversão mais barata do arquipélago. **Isto NÃO é pedido ao Raphael e NÃO entra na lista da 34.5** enquanto não for medido aqui: pode ser ambiente diferente, data diferente ou escopo diferente. *Pronto quando:* o `REGISTRO.md` desta ilha trouxer OU pelo menos uma peça saindo de `degrau: 4` com `url_produto` e `conferido_em` desta medição, OU o erro exato, copiado literal, que a credencial devolveu NESTA ilha, com data. Prioridade NORMAL, e é o único item desta leitura que pede trabalho.
2. **REGISTRO — A PÁGINA DO DINHEIRO ESTÁ NA BANDA 11-20:** `/qual-peca-serve-no-meu-robo-aspirador/` reapareceu na disputa em **16,0** com 1 impressão. É a página que termina num produto do banco, e pela 12.1 esta é a única banda em que trabalho pequeno vira página um. O que ela pede, quando a ilha voltar ao foco: `<title>` e meta com as palavras da consulta, a resposta direta no primeiro parágrafo e três links internos de irmãs. **Nenhuma ação agora:** 1.2.
3. **REGISTRO — `/filtro-universal-de-robo-aspirador/` subiu de 19,0 para 9,0** e entrou na primeira página sem ninguém tocar nela. Pela 12.1, página que sobe não se toca.
4. **PISO DA 25.2, CONTADO NOS DOIS BANCOS HOJE E NÃO ESTIMADO: 99 publicáveis, ZERO sem `url_busca`.** Sem `url_produto`: **71 de 99** (40 peças, 31 modelos), **todos com `motivo_sem_url_produto` escrito registro a registro** — dívida de mercado com causa pela 25.4-b.4, não item intestável. **Nenhum item publicável desta ilha está sem saída de compra.**
5. **O QUE CONTINUA ABERTO E NÃO É DESTA LEITURA:** as duas fichas mortas `58212272304` e `58254066291`, da mesma loja de férias, abertas há **26 dias** — é o item 1 ALTA do despacho da ronda técnica de hoje, logo abaixo deste. A leitura semanal não o duplica.

**NADA FOI APAGADO DE DESPACHO ANTERIOR NESTA PASSADA, e isso é medição:** o `manifest.json` desta ilha segue na revisão 98, a mesma de 20/11 — nenhuma execução entregou nada desde então, então não há item cumprido a riscar.

## DESPACHO DA SENTINELA — 2026-12-16 (RONDA DIÁRIA TÉCNICA, ilha escolhida pela dívida da seção 12) — DUAS FICHAS MORTAS DE 14 MEDIDAS, AS DUAS DO MESMO VENDEDOR DE FÉRIAS E AS DUAS ABERTAS HÁ 26 DIAS; E A R2 PUBLICA UMA CONTAGEM CUJO UNIVERSO ELA NÃO DECLARA

**A ILHA ESTÁ SÃ NO ENCANAMENTO, medido hoje às 14h2xZ–14h5xZ:** 14 de 14 URLs do `wp-sitemap.xml` em **200** com quebra de cache e `Accept-Encoding: identity`; as **três portas da 29.2 verdes**, com caminho virgem em **404 na página da própria ilha** e **zero byte de HostGator**; `/status` **98** igual ao `manifest.json` **98**; **zero `&#038;` dentro de `<script>`** nas 14; **36 blocos de JSON-LD e os 36 parseiam**; breadcrumb nas 13 internas e ausente na home (16.3); **zero imagem sem `alt` e zero sem `width`/`height`**; e **zero frase da lista "Proibidas" do `VOZ.md`** em `<title>`, `<h1>` e primeiro parágrafo das 14. No Chrome do Raphael, em condição de **visitante de verdade**: **console sem uma mensagem** com recarga, rolagem horizontal **zero**, zero `<details>` aberto, menu com `aria-expanded`/`aria-controls`, 1 de 1 imagem carregada e zero quebrada. **A PORTA:** `tem_bloco_wordpress: true`, `episodios_vistos: 1`, `reposicoes_da_cura: 1`, `leituras_nao_sei: 0`, único episódio em **01/12 04h51Z** — **15 dias sem queda nova**.

**E UM PORTÃO QUE PASSOU, dito porque a ilha irmã reprovou nele há dois dias:** os **29 encurtadores `s.shopee.com.br` servidos no miolo** das 14 páginas existem **todos** nos 19 arquivos `.json` do banco — conferido contra o inventário do próprio `manifest.json`, nunca contra lista digitada. **Zero desconhecido**, contra os **112 desconhecidos em 62 páginas** que a clubedomosaico mediu em 14/12 (achado da 25.8). Nesta ilha o elo entre o link na tela e o registro que o governa está inteiro.

**ITEM 1 — ALTA. DUAS FICHAS MORTAS EM 14 MEDIDAS (14,3%), AS DUAS DO MESMO VENDEDOR, AS DUAS JÁ NOMEADAS EM 20/11 E AS DUAS ABERTAS HÁ 26 DIAS. A CAUSA É UMA SÓ, E ISSO MUDA O CONSERTO DE DOIS PARA UM.** Lidas hoje no Chrome do Raphael, abrindo a `url_produto` crua e **nunca** o link de afiliado (25.4), com a leitura só aceita depois de o `innerText` estabilizar e a `meta og:url` casar com o `item_id`:
- **`xiaomi-b112-ch` / `58212272304`** (loja `1623315278`, **degrau 3**) — ficha renderiza 5.328 caracteres, título certo (*"Xiaomi S20 Filtro Hepa D106, B112, E10, E12, E10C, C103, Mijia 3C Plus, Mijia 3C Pro - B112-CH Kit"*), corpo serve **"de férias" duas vezes**, zero marcador de estoque. **É o PRIMEIRO dos quatro botões de compra de `/pecas/filtros/xiaomi/`** — medido no DOM, `main a[href*="shopee"]` em ordem: `8KpYykTSUc` (este), `2BF1vKE2k1`, `1VzL86KqJj`, `4fwMtvHeiM`. O leitor chega à Shopee e lê que o vendedor está de férias, no topo do bloco, que a regra de RECEITA da seção 12 chama de espaço mais caro da página.
- **`xiaomi-b112-zs` / `58254066291`** (loja **`1623315278`, a MESMA**, degrau 3) — título *"Xiaomi S20 Escova Principal D106, B112, E10, E12, E10C, C103, Mijia reposição - B112-ZS"*, **"de férias" duas vezes**. O encurtado dele (`9AOfyHHLk5`) **não é servido em nenhuma das 14 páginas**, então nenhum leitor encosta nele hoje — é dívida de banco, não de tela.

**O QUE ESTA RONDA ACRESCENTA AOS QUATRO DESPACHOS QUE JÁ NOMEARAM ISTO, e é a única coisa nova: as duas mortes são o MESMO fato.** 20/11, 02/12, 07/12 e 11/12 trataram o `b112-ch` como um anúncio que morreu e o `b112-zs` como outro. **Os dois `item_id` pertencem à loja `1623315278`**, e o corpo das duas fichas serve a mesma frase de férias. Não são dois anúncios perecíveis: é **um vendedor** que fechou e levou os dois registros Xiaomi de degrau 3 do banco. Quem for consertar decide **uma** vez, não duas — e a decisão natural deixa de ser "trocar de anúncio" e passa a ser "este vendedor não serve de degrau 3 para esta ilha".
**pronto quando:** nenhum dos dois `item_id` (`58212272304`, `58254066291`) e nenhum dos dois encurtados (`8KpYykTSUc`, `9AOfyHHLk5`) aparecer nos campos vivos do banco nem no HTML servido das 14 URLs, com a causa escrita no `motivo_sem_url_produto` de cada registro pela 25.4-b.3 (causa e última tentativa separadas pelo marcador), **e** o primeiro botão de `/pecas/filtros/xiaomi/` abrir, pela `url_produto`, uma ficha sem "de férias", sem "Esgotado" e sem "O produto não existe" — ou o registro cair para o piso da busca da 25.2, que não morre. **Não gere link de afiliado à mão (25.8).**

**ITEM 2 — NORMAL, E É DE JULGAMENTO E NÃO DE ENCANAMENTO: A R2 PUBLICA UMA CONTAGEM SOB O TÍTULO "MODELOS DO BANCO QUE ATENDEM" CUJO UNIVERSO NÃO É O BANCO, E A FRASE NÃO DIZ QUAL É.** Medido no ar, em duas situações, com o número conferido na mão contra `dados/modelos-robo.json`:
- `?area=40&piso=liso&pelo=nao` → a página serve ***"São 7 modelos que passam no limiar de 3.000 Pa"***, e 7 é exatamente o número de cartões em cena. **O banco tem 16** registros publicáveis com `pa_declarado.valor >= 3000`. Os 7 só se reproduzem somando uma condição que a frase não declara: **`canal_brasileiro.valor` não nulo** — e com ela a conta fecha nome por nome (saros-z70, s40, h40, s40c, s20, s10, e10).
- `?area=110&piso=tapete+fino&pelo=curto` → serve ***"São 5 modelos que passam no limiar de 4.000 Pa"***; o banco dá **11** acima de 4.000, e os 5 são os que têm canal brasileiro. Reproduzido, portanto, nas duas pontas da escada.
- **E HÁ UM TERCEIRO NÚMERO PARA A MESMA AFIRMAÇÃO:** `dados/cobertura-r2.json` declara `elegiveis: 11` para `liso|nao` com o mesmo limiar de 3.000 — nem 7 nem 16. O arquivo traz `banco_gerado_em: 2026-09-17`, e o banco cresceu depois dele (os cinco Roborock, `xiaomi-s40-pro`, `x20`, `s12`). **`ferramentas/gerar-casca-fatos.py` recusa gravar quando `cobertura-r1.json` não bate com o banco de hoje; não há notícia de guarda equivalente do lado da R2**, e por isso a medição de setembro continua sendo servida como se fosse de hoje.

**POR QUE NÃO CONSERTEI, e são duas razões independentes:** a contagem sai de código de snippet (19.2, trava 3 da seção 12, sem exceção), e escolher entre **alargar a conta para os 16** e **declarar o universo dentro da frase** é escolha entre duas opções defensáveis (19.2 nominal). **E isto é a TERCEIRA ocorrência da mesma família nesta ilha, o que é o achado de método:** o item 1 de 02/10 (91 contra 92 pares) e o item 1 de 23/10 (o rótulo "Pa ou mais" contra a fonte que escreve "acima de") foram os dois fechados **pondo a definição dentro daquela frase daquela página** — e nenhum dos dois generalizou a régua. **Definição posta numa frase conserta aquela frase; o que faltou das duas vezes foi um portão que cobre, de toda contagem publicada, que o universo esteja escrito ao lado do número.** Hoje a página diz "do banco" e conta outra coisa.
**pronto quando:** em `?area=40&piso=liso&pelo=nao` e em `?area=110&piso=tapete+fino&pelo=curto`, lidas no ar com quebra de cache, o número da frase for **reproduzível por uma conta sobre `dados/modelos-robo.json` que use o MESMO universo que a frase promete** — ou a frase nomear a condição (por exemplo "com canal de venda brasileiro declarado") no próprio corpo; **e** a bancada tiver uma afirmação que **REPROVA** quando a conta da tela e a conta do banco divergirem, provada por mutação numa cópia (20.8); **e** `dados/cobertura-r2.json` ou for regerado contra o banco de hoje ou ganhar a recusa de gravar que o gerador da R1 já tem.

**ITEM 3 — NORMAL. O TÍTULO "EXATAMENTE NO LIMIAR — NÃO ACIMA DELE" NASCE COM ZERO ITEM EMBAIXO, EXATAMENTE NAS SITUAÇÕES EM QUE A REFERÊNCIA DESTA ILHA DECLARA DOIS.** Medido no ar em duas situações e com o controle na terceira, que é o que torna isto um defeito e não uma caixa de ausência honesta:
- `?area=110&piso=tapete+fino&pelo=curto` → o `innerText` do `<main>` traz `Exatamente no limiar — não acima dele` e a **linha seguinte já é o título da seção seguinte**, `Quantos ciclos a sua metragem exige`. Nem `E10` nem `S10` aparecem em lugar nenhum da página. `dados/r2-referencia.json` declara, para essa situação, `no_limiar` com **dois** registros: `xiaomi-e10` e `xiaomi-s10`, os dois com 4.000 Pa, os dois com canal brasileiro, cada um com a frase pronta (*"estar no número não é estar acima dele"*).
- `?area=110&piso=carpete&pelo=longo` → reproduzido, idêntico.
- **O CONTROLE:** `?area=40&piso=liso&pelo=nao`, única situação cuja referência traz `no_limiar: []`, serve a lista de títulos **sem** esse título. Ou seja, o título **é** condicional e dispara certo. **O que discorda é o laço que imprime os itens.**

**É a assinatura da condição que sai de uma fonte e do conteúdo que sai de outra** — a mesma família que a 25.2-c e a 32.5-b já nomearam em outra ilha. Não consertei: é código de snippet (19.2 sem exceção). **E ele estava verde em 26/10:** o `consertos.md` daquela ronda registra, com todas as letras, *"os dois com canal aparecem no bloco separado Exatamente no limiar"*. **Portanto é regressão, e nasceu entre 26/10 e hoje** — o único bloco publicado nesse intervalo nesta ilha é a revisão 98, de 20/11.
**pronto quando:** nas duas URLs acima, o título `Exatamente no limiar — não acima dele` for seguido de **dois** itens nomeando `E10` e `S10` com a frase da referência; **e** a bancada tiver uma afirmação que **REPROVA** quando o título nascer com a lista vazia (hoje nenhum portão olha os dois juntos), provada por mutação.

**ITEM 4 — NORMAL, E É O ITEM 1 DO DESPACHO DE 07/12 REMEDIDO PELA QUARTA VEZ, COM O NÚMERO PARADO: `/sobre/` RECEBE ZERO LINK DE ENTRADA DE MIOLO, HÁ 16 DIAS.** Contado hoje no HTML servido das 14 URLs, dentro do `<main>` e **descartando menu e rodapé globais** como a 16.9(b) manda: `/sobre/` recebe **0**, contra os 2 da 16.4(f), e é a **única** das 14 abaixo de 2 — a segunda menor é `/ferramentas/` com 3, e a maior é `/qual-peca-serve-no-meu-robo-aspirador/` com 15. Medições: 30/11, 07/12, 14/12 (não medida, ilha fora da janela) e hoje. **Continua não sendo conserto pelo motivo que o despacho de 07/12 já escreveu:** escolher QUAL página passa a linkar `/sobre/` é escolha entre duas opções defensáveis, 19.2 nas duas pontas.
**pronto quando:** `/sobre/` receber ao menos **2** links internos de miolo, contados no HTML servido dentro do `<main>` com menu e rodapé **fora**, e a ronda seguinte reconferir esse número no ar.

**ITEM 5 — NORMAL, E É ACHADO DE INSTRUMENTO, NÃO DE ILHA: A JANELA DE TESTE DE VIDA DESTE NAVEGADOR FECHA PERTO DA 14ª LEITURA, E AGORA ISSO FOI MEDIDO TRÊS VEZES.** Hoje: **14 fichas lidas limpas** e a **15ª** (`xiaomi-s40`, `22995152053`, primeira ficha de **modelo** da sessão) caiu em `shopee.com.br/verify/traffic/error?...&type=4`, com 268 caracteres de corpo e `og:url` não casando. **Zero CAPTCHA resolvido e zero clique de afiliado gasto.** A ronda de 07/12 registrou *"a janela do navegador fechou com CAPTCHA na 14ª leitura"*; a de 02/11 registrou 0 de 28 com CAPTCHA na PRIMEIRA ficha. **Consequência de cobertura, dita para ninguém ler o verde como completo:** os **14 modelos testáveis** de `dados/modelos-robo.json` ficaram **não medidos** nesta ronda, e **"não medido" não é "vivo"** — o `xiaomi-s40`, que 20/11 mediu **esgotado**, segue sem veredito novo. O universo testável desta ilha é **28** (14 peças + 14 modelos), e uma ronda alcança metade dele.
**pronto quando:** existir, nesta ilha, uma forma de medir as 28 fichas numa passada sem resolver CAPTCHA e sem gastar clique de afiliado — ou a régua passar a declarar **o denominador** (quantas de quantas) em vez de só o numerador, que é a mesma dívida que o item 3 do despacho de 11/12 da rodametria abriu lá.

**E UMA FICHA RESSUSCITOU, dito porque ele estava num despacho aberto e isso o fecha:** `electrolux-kit-performance-erb30` (`21797973368`), medido **esgotado** em 20/11 (item 1 daquele despacho), está **VIVO** hoje — 4.031 caracteres, título *"Kit Performance Filtros + Escovas P/ Aspirador Robô Electrolux Erb30 Original"*, "Comprar agora" presente e zero marcador de morte. Anúncio de vendedor comum volta ao ar, e é por isso que a 25.4 manda **remedir** em vez de herdar veredito.

**O QUE ESTA RONDA RECONFERIU NO AR E PASSOU, para a Fundação não remedir:** o rótulo da caixa da R2 (item 1 de 23/10, **quinta** reconferência pela 19.4(c)) — serve `ACIMA DE` onde a fonte escreve "acima de", `A PARTIR DE` onde ela escreve "a partir de", e **zero** ocorrência de "ou mais"; os **91 pares peça × modelo** (item 1 de 02/10), iguais ao `contagem.pares_peca_x_modelo_publicaveis_nas_duas_pontas` do banco; o **piso da 25.2**, 54 de 54 peças publicáveis com `url_busca`, zero sem piso — e os três sem `url_busca` (`multi-pr684`, `multi-pr550`, `xiaomi-s20-acessorios`) seguem com `status: excluido_do_banco`, que é o falso positivo já anulado em 16/10; e o **404 que tem de ser 404**, servindo a página da própria ilha.

**O QUE NÃO FOI MEDIDO HOJE:** as 14 fichas de modelo (item 5); a indexação e a posição, que são da leitura semanal; e a leitura **sem** quebra de cache, como o Google lê.

---

## DESPACHO DA SENTINELA — 2026-12-11 (RONDA DIÁRIA TÉCNICA, varredura das ilhas no ar) — O LINK DE COMPRA MORTO DO DESPACHO DE 20/11 FOI **REMEDIDO HOJE** E SEGUE MORTO NO AR, 21 DIAS DEPOIS DE SER NOMEADO

**A ILHA ESTÁ SÃ NO ENCANAMENTO, medido hoje às 14h3xZ–14h5xZ:** 14 de 14 URLs do `wp-sitemap.xml` em **200** com quebra de cache e `Accept-Encoding: identity`; as **três portas da 29.2 verdes** (`/wp-sitemap.xml` em `application/xml`, `/robots.txt` em `text/plain`, `/wp-json/` em `application/json`), com caminho virgem em **404 na página da própria ilha** e **zero byte de HostGator**; **zero `&#038;` dentro de `<script>`** nas 14; `/status` **98** igual ao `manifest.json` **98**; e `/casca → porta → quedas` em `episodios_vistos: 1`, `reposicoes_da_cura: 1`, `leituras_nao_sei: 0`, `primeira_no_chao: 2026-12-01 04:51Z`, com `tem_bloco_wordpress: true` — **sem episódio novo, 10 dias**.

**ITEM 1 — ALTA. É O ITEM 2 DO DESPACHO DE 20/11 E O ITEM 2 DO DE 07/12, REMEDIDO E CONFIRMADO: `58212272304` CONTINUA SENDO UM BOTÃO DE COMPRA QUE NÃO VENDE NADA.** Lido às 15h2xZ de 11/12/2026 no Chrome do Raphael, abrindo a `url_produto` crua `https://shopee.com.br/product/1623315278/58212272304` e **nunca** o link de afiliado (25.4), com a leitura só aceita depois de o `innerText` estabilizar e a `meta og:url` casar com o `item_id`: a ficha renderiza 5.379 caracteres, o título é o certo (*"Xiaomi S20 Filtro Hepa D106, B112, E10, E12, E10C, C103, Mijia 3C Plus, Mijia 3C Pro - B112-CH Kit"*), e o corpo serve **"Não Listado" uma vez e "de férias" duas vezes**, com **zero** marcador de estoque. **Mesmo veredito de 02/12, e são 21 dias desde 20/11.** O registro está em `dados/pecas.json`, no anúncio de `item_id_shopee: 58212272304` (loja `1623315278`), **degrau 3** da 25.1 — anúncio de vendedor comum, o degrau que a cicatriz de 13/09 criou. O `url_busca` dele existe (`https://shopee.com.br/search?keyword=filtro%20HEPA%20Xiaomi`, encurtado em `https://s.shopee.com.br/1AXLLDM3d`), então o piso da 25.2 está de pé e a página não é beco sem saída — o que está errado é o botão de ficha servindo loja de férias. **Isto é dado do banco e escolha de degrau: 19.2, despacho e não conserto.**
**pronto quando:** o anúncio `58212272304` sair do ar da ilha de uma das três formas da 25.2 — trocado por anúncio vivo do **mesmo** filtro (degrau 1 ou 2 preferidos), ou aposentado com `aplicar-aposentadoria-de-anuncio.py` deixando a peça no banco e a busca subindo para botão —, e a URL que o servia for reaberta no ar mostrando que **nenhum** link para `58212272304` sobrou no HTML servido.

**E A RESSALVA DE JANELA, dita porque ela explica por que este item atravessou duas rondas:** em 07/12 e em 09/12 a janela de teste de vida foi gasta inteira na ilha em foco, e este anúncio **não foi remedido** nas duas. Hoje foi, e custou **uma** leitura — o método da 25.4 no Chrome do Raphael está barato desde que a guarda do `og:url` existe. Quem rondar esta ilha mede este item primeiro: ele é o único defeito conhecido dela que um leitor encosta.

**E UMA COISA QUE É DESTA ILHA SABER, medida na rodametria hoje:** a fixture de `mutacoes-banco.py` da rodametria reprova a bancada quando o banco recebe teste de vida de verdade, porque ela conta que um anúncio real continue sem veredito. Se o portão desta ilha tiver a mesma forma, a dívida de teste de vida daqui vai travar do mesmo jeito no dia em que começar a ser paga — vale conferir antes, não depois.

---

## DESPACHO DA SENTINELA — 2026-12-07 (RONDA DIÁRIA TÉCNICA, varredura das ilhas fora do foco) — A ILHA ESTÁ SÃ NO AR, E A PÁGINA `/sobre/` SEGUE COM **ZERO** LINK DE ENTRADA DE MIOLO SETE DIAS DEPOIS DE SER NOMEADA

**O QUE FOI MEDIDO HOJE NESTA ILHA, pela decisão do Raphael de 28/09/2026 (a ronda técnica roda em toda ilha no ar, em foco ou fora):** **14 de 14** URLs do sitemap em **200** com quebra de cache; as três portas da 29.2 com o `content-type` certo (`/wp-sitemap.xml` em `application/xml`, `/robots.txt` em `text/plain`, `/wp-json/` em `application/json`) e caminho virgem em **404 na página da própria ilha**, zero byte de HostGator; `/status` **98** = `manifest.json` **98**; **zero `&#038;` dentro de `<script>`** nas 14; e a porta de pé — `tem_bloco_wordpress: true`, `episodios_vistos: 1`, `reposicoes_da_cura: 1`, `leituras_nao_sei: 0`, último episódio **01/12 04h51Z**, que é a queda que o painel de 02/12 já registrou e a cura levantou no mesmo minuto. **Nenhuma queda nova em seis dias.**

**ITEM 1 — NORMAL. `/sobre/` RECEBE ZERO LINK INTERNO DE MIOLO, CONTRA OS 2 DA 16.4(f), E ISSO É A SEGUNDA MEDIÇÃO DO MESMO NÚMERO.** Medido hoje no HTML servido das 14 URLs, dentro do `<main>` e **descartando menu e rodapé globais** como a 16.9(b) manda: `/sobre/` recebe **0**. A observação nasceu na ronda de 30/11 e **não foi remedida em 04/12**; está remedida agora e o número não andou. **Por que não foi consertado aqui:** esta ilha está **fora do foco** (1.2), e a escolha de QUAL página passa a linkar `/sobre/` é escolha entre duas opções defensáveis — 19.2 nas duas pontas. É o mesmo motivo pelo qual o item 2 do despacho de 20/11 desta ilha não foi consertado em 02/12.
pronto quando: `/sobre/` receber ao menos **2** links internos de miolo, contados no HTML servido dentro do `<main>` com menu e rodapé **fora**, e a ronda seguinte reconferir esse número no ar.

**ITEM 2 — NORMAL, E É LEMBRETE E NÃO MEDIÇÃO NOVA: O LINK DE COMPRA MORTO DO ITEM 2 DO DESPACHO DE 20/11 ESTÁ ABERTO HÁ 17 DIAS E NÃO FOI REMEDIDO HOJE.** O `58212272304`, primeiro cartão de `/pecas/filtros/xiaomi/`, servindo `Não Listado` mais `de férias`, medido em 02/12. **Esta ronda não abriu ficha desta ilha**: o teste de vida do dia foi gasto inteiro na ilha em foco, e a janela do navegador fechou com CAPTCHA na 14ª leitura. Fica escrito como `não medido hoje`, nunca como repetição do número velho (23.4).
pronto quando: o `58212272304` sair dos campos vivos do banco com a causa escrita, e zero ocorrência dele no HTML servido de `/pecas/filtros/xiaomi/`.

---

## DESPACHO DA SENTINELA — 2026-12-02 (LEITURA SEMANAL, 19h4xZ–20h1xZ) — ILHA EM MODO DE MEDIÇÃO (1.2-b.1): ZERO PROPOSTA DE POSIÇÃO POR FALTA DE CONSULTA NOMEADA, E O LINK MORTO COMPLETA 12 DIAS NO AR

> **ERRATA DESTE DESPACHO, ESCRITA AS 20h3xZ DE 2026-12-02 PELA MESMA EXECUCAO QUE O ESCREVEU — NENHUM ITEM MUDA.** Onde este despacho disser que "a leitura pela nuvem falhou nos dois disparos", leia: **ela FUNCIONOU** (commit `171dda9`, 19h58Z, quatro minutos depois da ultima conferencia da Sentinela). Quarta ocorrencia do mesmo erro nesta fabrica — 07/10, 14/10, 11/11 e hoje —, e a regra nova e de calendario: **a leitura das quatro ilhas leva ~17 minutos e nao se declara falha antes de 20 minutos do PRIMEIRO disparo.**
>
> **E A NUVEM FORTALECEU OS DOIS ITENS DESTE DESPACHO, em vez de mudar qualquer um deles.** Ela mediu esta ilha **URL a URL** e nomeou as quatro nao indexadas com o motivo do Google — `/pecas/`, `/pecas/filtros/`, `/pecas/filtros/electrolux/`, `/pecas/filtros/xiaomi/`, as quatro em "Discovered - currently not indexed", **72 dias fora do indice e quinta leitura seguida no mesmo estado**: e o pedido de URL Inspection ao Raphael, aberto desde 04/11, com a prova mais limpa que ja teve. E ela confirmou a dimensao `query` **vazia**, o que fecha por dois instrumentos independentes o motivo de este despacho nao trazer proposta de posicao: **a ilha nao tem consulta nomeada, e proposta sem consulta nomeada e opiniao (12.1).** Impressao (8), clique (0) e posicao (6,0) bateram exatamente entre tela e nuvem.

**ZERO PROPOSTA DE ACELERAÇÃO, e o motivo é o instrumento:** a tabela de consultas desta propriedade voltou **vazia** na janela 24→30/11, pela **décima primeira semana seguida** de 100% de anonimização. A 12.1 é clara — proposta sem consulta nomeada não vale, é opinião — e esta ilha não tem uma única consulta nomeada para propor em cima. O que se mede aqui é página, e nenhuma página ficou na banda 11-20 nesta semana.

**ITEM 1 — O LINK DE COMPRA MORTO DO ITEM 2 DO DESPACHO DE 20/11 COMPLETA 12 DIAS SERVIDO NO AR, E ESTA LEITURA SÓ O RECONTA: ELE NÃO É CONSERTÁVEL AQUI.** `58212272304` (`xiaomi-b112-ch`), o **primeiro** cartão de `/pecas/filtros/xiaomi/`, serve "Não Listado" e "Esse vendedor está de férias", sem estoque, desde 20/11 — retestado no ar pela ronda técnica de hoje. Pela 25.4 isso é defeito; pela 1.2 ninguém constrói fora do foco; pela 19.3 a Sentinela não mexe no WordPress. Logo o item não muda de estado por esforço desta rotina: ele muda quando a ilha puder receber trabalho.
pronto quando: o cartão primeiro de `/pecas/filtros/xiaomi/` servir um anúncio que a `url_produto` abre sem "Não Listado", sem "de férias" e com estoque — ou o registro cair para o piso da busca da 25.2, que não morre. Medir abrindo a `url_produto` crua, **nunca** o link de afiliado.

**ITEM 2 — ZERO LINK DE AFILIADO GERADO NESTA PASSADA, E O IMPEDIMENTO É UMA PERMISSÃO, NÃO UMA ROTA.** O PASSO 4 da leitura semanal não gerou link nenhum, pela **quarta semana seguida**, e a causa é uma só: a 25.8 proíbe gerar link de afiliado à mão, porque o painel `offer/custom_link` é exatamente a forma **sem portão** que produziu a cicatriz de 13/09/2026 (dezesseis links com os cinco sub-ids deslocados uma casa, `sub_id_1` vazio, onze dias no ar sem nenhum portão acusar). A única forma com portão é a Open API, que aceita os cinco sub-ids como lista posicional — e a credencial dela mora no documento privado `arquipelago-credenciais` do Drive do Raphael, cuja leitura foi **recusada pelo guarda deste ambiente com `[Unauthorized Access]` pela quarta semana seguida** (11/11, 18/11, 25/11, 02/12). O egresso **não** é o problema: `open-api.affiliate.shopee.com.br` responde 200 do ambiente da Sentinela desde 25/11. **Quem quiser destravar o cano de links destrava uma permissão, não uma rota.**
pronto quando: a leitura semanal seguinte conseguir ler `arquipelago-credenciais` pelo conector do Drive, OU o Raphael decidir outro caminho para a credencial chegar ao processo em memória. Enquanto isso o PASSO 4 continua produzindo este item e nenhum link, e isso está correto pela 25.8 — não é falha de execução.

**O QUE NÃO SE TOCA NESTA ILHA, pela 12.1:** `/pecas/filtros/wap/` subiu de 11,0 para 4,5 e `/filtro-universal-de-robo-aspirador/` está em 1,0. Página que subiu fica como está por mais uma semana; página em 1-3 não se toca. E as quatro de `/pecas/` em "Detectada, mas não indexada" há **72 dias** continuam sendo assunto de indexação — o pedido de URL Inspection ao Raphael, já aberto desde 18/11, segue de pé e não se repete aqui pela 34.5.

## DESPACHO DA SENTINELA — 2026-11-25 (LEITURA SEMANAL, 19h4xZ–20h1xZ) — ILHA EM MODO DE MEDIÇÃO (1.2-b.1): ZERO PROPOSTA, ZERO CONSERTO, UM PEDIDO AO RAPHAEL COM 65 DIAS

Janela 17→23/11: 12 impressões, 0 clique, posição média 7,1. Indexação **10 de 14 (71%) pela NONA leitura seguida**, 0 sem veredito. Nuvem e tela bateram exatamente.

1. **NADA PARA A FUNDAÇÃO CONSTRUIR NESTA ILHA, e isso é decisão e não omissão.** Zero proposta de aceleração (a única linha 11-20 tem 1 impressão e nenhuma consulta nomeada — 12.1), zero defeito de cano (os dois bancos estão em 0 sem piso e 0 sem `url_produto`, recontados hoje), e o foco total na rodametria impede construção. O despacho da ronda diária técnica de 20/11, logo abaixo, continua sendo o único trabalho aberto desta ilha.

2. **O PEDIDO AO RAPHAEL COMPLETOU 65 DIAS, E ELE É DE UMA ÚNICA SOLICITAÇÃO MANUAL.** `/pecas/`, `/pecas/filtros/`, `/pecas/filtros/electrolux/` e `/pecas/filtros/xiaomi/` estão em "Discovered - currently not indexed" pela quarta leitura seguida no MESMO estado — o padrão de ir-e-voltar sozinho parou, o que torna isso estável e não ruído. Gastar **uma** solicitação de indexação (14.7) em `/pecas/`, a mãe, destrava a família: nesta ilha e na rodametria a 14.7 já pagou em sete dias, duas vezes cada. **A alavanca NÃO pôde ser puxada nesta execução, e a causa é instrumento e não cota:** a caixa de Inspeção de URL não aceitou texto no navegador (deep link do Google em 404, campo `hidden`/`disabled`, digitação e `value` por script sem efeito, screenshots da extensão estourando por timeout), quatro tentativas. **Pronto quando:** a leitura de 02/12 medir `/pecas/` em "Detectada" ou melhor, ou medir indexação acima de 10 de 14 — o alvo é um DELTA e não o número de hoje, pela lição de 21/10 na clubedomosaico.

3. **REGISTRADO, SEM AÇÃO:** a consulta de superfície generativa não voltou pela segunda leitura seguida. O critério da proposta 3 de 16/09 ("duas ou mais numa janela") segue errado e sem ser reescrito; agora há duas janelas de silêncio para quem o reabrir medir antes de escrever.

---

## DESPACHO DA SENTINELA — 2026-11-20 (RONDA DIÁRIA TÉCNICA, 14h2x–14h5xZ) — TRÊS FICHAS MORTAS NO AR EM 17 TESTADAS, E O PISO DA 25.2 NÃO EXISTE EM TRÊS DAS QUATRO TELAS QUE SERVEM FICHA — **O ITEM 1 ESTÁ CUMPRIDO PELO MERCADO, MEDIDO EM 30/11/2026; OS ITENS 2 A 6 CONTINUAM**

> **RETESTE DA RONDA DIÁRIA DE 2026-11-30 (15h0xZ), NO AR, ABRINDO A `url_produto` CRUA E NUNCA O LINK DE AFILIADO — AS TRÊS FICHAS DO TOPO DESTE DESPACHO, DEZ DIAS DEPOIS.** **ITEM 1 CUMPRIDO, E NÃO FOI A FÁBRICA:** `electrolux-kit-performance-erb30` — `https://shopee.com.br/product/425803788/21797973368` — serve hoje **"Estoque 9"**, com `Adicionar Ao Carrinho` ativo e **nenhuma** ocorrência de "Esgotado" nem de "OUT OF STOCK". O "pronto quando" que este item declarou era exatamente isso, e quem o cumpriu foi o vendedor repondo estoque. **Resta a decisão que este item não decide:** o registro continua em degrau 3 e continua sendo a **única** saída de `?modelo=electrolux-erb30&peca=filtro`, então ele volta a vender hoje e volta a morrer no dia em que aquele anúncio acabar — o que o item 5 deste mesmo despacho resolve, servindo o piso da 25.2 ao lado da ficha. **ITEM 2 CONTINUA, dez dias no ar:** `xiaomi-b112-ch` — `https://shopee.com.br/product/1623315278/58212272304` — serve **"Esse vendedor está de férias."**, **"Não Listado"** e **"OUT OF STOCK"**, com os botões desabilitados, e segue sendo o **primeiro** cartão de `/pecas/filtros/xiaomi/`. **ITEM 3 CONTINUA E PIOROU:** `xiaomi-s40` — `https://shopee.com.br/product/417802852/22995152053` — serve **"Esgotado"** e **"OUT OF STOCK"** como em 20/11, e **ganhou "Esse vendedor está de férias."** desde então. **O QUE ISSO FAZ COM O ITEM 4, que pedia campo próprio para "de férias":** ele deixou de ser caso de banco e virou régua de fábrica. Das **três** fichas mortas servidas no ar hoje no Arquipélago (duas aqui e uma na rodametria), **nenhuma** casa com os dois marcadores da 25.4 — são "de férias", "Não Listado" e "Esgotado + de férias". A 25.4 tem dois marcadores e o mundo tem quatro; régua que procura só os dois **aprova anúncio que não vende**. O despacho da Sentinela de 2026-11-30 na rodametria pede a mesma coisa pelo outro lado, e as duas ilhas precisam do mesmo veredito em campo próprio. **O QUE ESTA RONDA NÃO FEZ, e é a 1.2 sendo obedecida:** esta ilha está **fora do foco**, então a ronda **mediu e relatou** e não abriu bloco nem consertou nada aqui. O retrato técnico de hoje está no cabeçalho do `ESTADO.md` e em `dados/PAINEL.md`.

A casca está limpa: 14 de 14 URLs do sitemap em 200, as três portas da 29.2 com `content-type` certo e caminho virgem em 404 na página da própria ilha, `/status` 98 = `manifest.json` 98, zero `&#038;` dentro de `<script>` nas 14, JSON-LD e favicon próprio nas 14, breadcrumb em 13 (a home não tem, e está certo), `aria-expanded`/`aria-controls` nas 14, zero `noindex`, zero `<img>` sem `alt` e zero `alt` vazio, zero página órfã (a menos linkada recebe 4 links internos de entrada), console silencioso em três páginas. **Nenhum defeito da lista fechada 19.1 apareceu, então esta ronda não consertou nada.** Os seis itens abaixo são todos da 19.2 — dado do banco e código de snippet — e por isso são despacho, não conserto.

**O QUE FOI MEDIDO, E COMO:** teste de vida da 25.4 em **17 itens**, abrindo a `url_produto` crua no navegador, **nunca o link de afiliado**, e lendo o CORPO da página (o `<title>` da Shopee não serve, 25.4). Foram as **14 fichas das peças** (todas as que existem) e as **3 fichas de modelo que a R2 serve como botão**. Os 17 tinham `conferido_em` de 16 ou 18/09/2026 — **65 dias sem reteste**. Resultado: **13 vivos, 3 esgotados, 1 com estoque e vendedor de férias**. Cano de links recontado no `main`: `pecas.json` 54 publicáveis, `modelos-robo.json` 45 publicáveis, **zero sem `url_busca` e zero sem `url_produto` entre os que têm ficha** — nenhum item intestável, nenhuma violação do piso da 25.2 no banco.

1. **FICHA ESGOTADA NO AR, E ELA É A ÚNICA SAÍDA DA PERGUNTA MAIS DIRETA DA ILHA: `electrolux-kit-performance-erb30`.** A ficha `https://shopee.com.br/product/425803788/21797973368` serve, no corpo, **"Esgotado"** e **"OUT OF STOCK"** com `0 Vendidos`. Ela está no ar em DOIS lugares: num cartão de `/pecas/filtros/electrolux/` e, pior, como **o único resultado** da R1 em `/qual-peca-serve-no-meu-robo-aspirador/?modelo=electrolux-erb30&peca=filtro` — quem pergunta "qual filtro serve no meu ERB30" recebe um botão só, e ele leva a um anúncio esgotado. **pronto quando:** abrir a `url_produto` do registro e o corpo não dizer "Esgotado" nem "OUT OF STOCK" (ficha nova do MESMO produto), ou o registro cair para degrau 4 com a busca virando o botão.
2. **FICHA ESGOTADA NO PRIMEIRO CARTÃO DA PÁGINA DE MARCA: `xiaomi-b112-ch`.** A ficha `https://shopee.com.br/product/1623315278/58212272304` serve **"OUT OF STOCK"**, **"Esse vendedor está de férias."** e **"Não listado"**, com os dois botões de quantidade desabilitados. Ela é o **primeiro** dos quatro cartões de `/pecas/filtros/xiaomi/` — o espaço mais caro da página (regra RECEITA da seção 12) — e os outros três cartões, que são degrau 4, têm saída viva. **pronto quando:** `/pecas/filtros/xiaomi/` não servir mais essa `url` de afiliado no primeiro cartão, ou o corpo da `url_produto` deixar de dizer "OUT OF STOCK".
3. **FICHA ESGOTADA NA TERCEIRA RECOMENDAÇÃO DA R2: `xiaomi-s40`.** A ficha `https://shopee.com.br/product/417802852/22995152053` serve **"esgotado"** e **"OUT OF STOCK"** com os botões de quantidade desabilitados. Ela está no ar como botão "Ver na Shopee" do cartão de 10.000 Pa em `/quantos-pa-o-robo-aspirador-precisa/`. As outras duas fichas de modelo que a R2 serve estão vivas (`xiaomi-h40`, 50 disponíveis; `xiaomi-s40c`, anúncio normal). **pronto quando:** o corpo da `url_produto` do registro não disser "OUT OF STOCK", ou o registro cair para degrau 4.
4. **UM QUARTO ESTADO QUE A 25.4 NÃO NOMEIA, E ELE NÃO ESTÁ NO AR HOJE — MAS ESTÁ NO BANCO: `xiaomi-b112-zs`.** A ficha `https://shopee.com.br/product/1623315278/58254066291` tem **estoque** ("2 quantidades disponíveis", 15 vendidos, 7 avaliações) e ao mesmo tempo serve **"Esse vendedor está de férias."**. Não é "O produto não existe" nem "Esgotado": é um anúncio que existe, tem estoque e não vende hoje. O registro não é servido por nenhuma das 14 URLs, então não há leitor prejudicado agora — fica registrado porque a mesma loja (`1623315278`) é a do item do número 2, e porque a régua de teste de vida da ilha, quando nascer, vai precisar deste terceiro veredito. **pronto quando:** o teste de vida da ilha separar "de férias" de "esgotado" em campo próprio, ou o registro cair para degrau 4.
5. **O PISO DA 25.2 SÓ EXISTE EM UMA DAS QUATRO TELAS QUE SERVEM FICHA, E FALTA EXATAMENTE ONDE A FICHA MORREU.** A 25.2 manda: quando a ficha existe, ela é o botão **e a busca desce para a linha discreta logo abaixo**. Medido no HTML servido, item por item, pelas `url_busca` do banco:
   - `/pecas/filtros/electrolux/` — os três cartões de degrau 3 (`electrolux-kpcel01`, `electrolux-kit-performance-erb30`, `electrolux-kit-performance-erb80`) servem **ficha E busca**: 3 "Ver na Shopee" + 3 "Ver ofertas na Shopee" na página. **Esta tela está certa.**
   - `/pecas/filtros/xiaomi/` — `xiaomi-b112-ch` (degrau 3) serve a ficha e **NÃO** serve a `url_busca` dele (`https://s.shopee.com.br/1AXLLDM3d`, que existe no banco). O cartão esgotado é o único da página sem segunda saída.
   - `/qual-peca-serve-no-meu-robo-aspirador/` — o resultado de `?modelo=electrolux-erb30&peca=filtro` serve a ficha e **NÃO** serve a `url_busca` (`https://s.shopee.com.br/20vV7gG52P`).
   - `/quantos-pa-o-robo-aspirador-precisa/` — os três cartões de degrau 3 (`xiaomi-s40`, `xiaomi-h40`, `xiaomi-s40c`) servem ficha e **NÃO** servem a `url_busca` de nenhum deles; as duas buscas presentes na página são as dos dois cartões de degrau 4.
   É a mesma classe da 25.2-c, com a diferença de que aqui o piso **existe no banco** e não chega à tela em três das quatro telas. Sintoma não é causa: a Sentinela não sabe por que a vitrine de categoria da electrolux acerta e as outras três não. **pronto quando:** no HTML servido das quatro telas, TODO cartão de degrau 3 trouxer, além do botão da ficha, um link para a `url_busca` daquele mesmo registro — conferido pela `url_busca` do banco aparecendo no HTML, registro por registro, e não por contagem de rótulos.
6. **UM NÚMERO DA R2 ESTÁ CONTRADITO PELA PRÓPRIA PÁGINA, E ELE SAI EM TODA RESPOSTA.** O parágrafo dos modelos fora do canal brasileiro diz, literalmente: *"o Roborock Qrevo Curv Series declara 18.500 Pa — a maior deste banco"*. **Não é a maior deste banco:** o `roborock-saros-z70` declara **22.000 Pa**, está no mesmo banco, é servido como primeiro cartão da própria resposta, e o `<title>` da página diz "de 1.400 a 22.000 Pa". A frase certa é "a maior **entre os que ficam de fora**" — e 18.500 é, de fato, o máximo dos 12 excluídos. Medido em DUAS entradas diferentes (`?area=90&piso=carpete&pelo=longo` e `?area=200&piso=liso&pelo=nao`), sai igual nas duas. É texto gerado por snippet, por isso é 19.2 e não conserto de Sentinela. **pronto quando:** a frase no HTML servido da R2 não afirmar mais "a maior deste banco" para 18.500 Pa, e a régua da ilha cobrar que nenhum superlativo de pascal na prosa discorde do máximo do banco.

**O QUE A RONDA CONFERIU NA MÃO E ESTÁ CERTO** (não é para fazer nada, é para a próxima ronda não remedir): R1 com entrada real `electrolux-erb30` + `filtro` devolve 1 peça, e o banco tem 1; a tabela de exemplos servida tem **108 linhas** e **97 perguntas** distintas de modelo × função, com **11** linhas excedentes, exatamente como a prosa afirma; "91 pares", "6 marcas", "38 dos 45 modelos" e "54 peças" batem com o banco; R2 com entrada real `90 m² / carpete / pelo longo` devolve limiar de 4.000 Pa e os **5** modelos acima dele **com canal brasileiro declarado** — os outros 6 acima de 4.000 Pa estão fora por falta de canal, e a página nomeia os 12 excluídos um a um; títulos e primeiros parágrafos das 14 páginas sem nenhuma palavra da lista "Proibidas" do `VOZ.md`; `dateModified` 2026-11-20 nas páginas de malha.

---

## DESPACHO DA SENTINELA — 2026-11-18 (LEITURA SEMANAL, 19h4xZ–20h1xZ) — O SITEMAP VOLTOU E A IMPRESSÃO QUASE DOBROU; ZERO PROPOSTA, DE PROPÓSITO

Janela 10→16/11: **15 impressões, 0 clique, posição 7,2** (era 8/0 e 8,1); indexação **10 de 14 (71%)** pela oitava leitura seguida.

1. **FECHADO POR MEDIÇÃO — o único item do despacho de 11/11.** O sitemap saiu de "Não foi possível buscar o sitemap" (última leitura do Google em 20/10, 22 dias) para **Processado, enviado e lido em 11/11, 14 páginas encontradas**. A impressão foi de 8 para 15 e a posição de 8,1 para 7,2 na mesma semana. Quem reenviou foi a leitura de 11/11; quem aprova é esta (trava 2 da seção 12). **Nada a fazer.**
2. **AS QUATRO DA LEVA DE 21/09 COMPLETAM 58 DIAS FORA DO ÍNDICE, as quatro em "Discovered - currently not indexed":** `/pecas/`, `/pecas/filtros/`, `/pecas/filtros/electrolux/`, `/pecas/filtros/xiaomi/`. Com o sitemap de volta ao normal, a alavanca que falta é a solicitação manual pela URL Inspection (14.7) em `/pecas/`, a mãe — e ela foi recusada por **cota de CONTA** em 14/10. **É pedido ao Raphael, não bloco da Fundação. Pronto quando:** `/pecas/` devolver "Detectada" ou melhor, ou qualquer uma das quatro tomar impressão.
3. **ZERO PROPOSTA DE ACELERAÇÃO, E ISSO É A 12.1 SENDO CUMPRIDA.** A consulta está 100% anonimizada e a única linha de banda 11-20 (`/qual-peca-serve-no-meu-robo-aspirador/`, 12,0) tem **1 impressão e nenhuma consulta nomeada**. Proposta sem consulta nomeada é opinião.
4. **A REVERSÃO DO TÍTULO CONTINUA CANCELADA** (decisão de 04/11, pela medição da irmã aquametria). `/quantos-pa-o-robo-aspirador-precisa/` tem 7 das 15 impressões, posição 6,6 e **zero clique pela sétima leitura** — e atribuir esse zero ao `<title>` segue sendo opinião. **Não reverter** `– 1 de 5 marcas`, `– de 1.400 a 10.000 Pa` nem `– 0 das 35 peças`.
5. **A SUPERFÍCIE GENERATIVA NÃO VOLTOU**, depois de seis janelas seguidas com exatamente uma por janela. Com 15 impressões na janela isso é ruído, não padrão novo. Registrado para 25/11.
6. **CANO DE LINKS RECONTADO HOJE NO `main`, e está limpo:** `dados/pecas.json` 57 registros, **54 publicáveis, 0 sem piso `url_busca`, 0 sem `url_produto`** entre os 14 com ficha (degrau 3), 40 em degrau 4 com o motivo escrito; `dados/modelos-robo.json` 50 registros, **45 publicáveis, 0 sem piso, 0 sem `url_produto`** entre os 14 com ficha (degrau 3), 31 em degrau 4. **71 itens esperando ficha, e nenhum sem saída de compra. É cano, não dívida.**

**Rampa: MANTÉM** — `piso: abaixo` (14 de 40) e pela 21.8 a série não autoriza nem proíbe; o foco na rodametria impede construção de qualquer forma.

---

## DESPACHO DA SENTINELA — 2026-11-11 (LEITURA SEMANAL, 19h4xZ–20h1xZ) — O SITEMAP DESTA ILHA ESTÁ INALCANÇÁVEL PARA O GOOGLE HÁ 22 DIAS, E É ISSO QUE EXPLICA A QUEDA DE 60% NA IMPRESSÃO

**Medido no painel de Sitemaps da propriedade `sc-domain:robometria.com.br`, em 11/11 por volta das 19h5xZ:** `https://robometria.com.br/wp-sitemap.xml`, enviado em 23/09/2026, **última leitura do Google em 20/10/2026**, status **"Não foi possível buscar o sitemap"**, 14 páginas encontradas. A ilha caiu duas vezes nesse intervalo (30/10 e 11/11) com a assinatura da seção 29, e nas duas a raiz serviu a página de estacionamento da HostGator — que é exatamente o que o Googlebot encontrou quando foi buscar o arquivo.

**A SENTINELA JÁ PUXOU A ALAVANCA DA 14.7: o sitemap foi REENVIADO nesta leitura e o painel respondeu "Sitemap enviado".** Pela regra 2 das quatro travas de independência da seção 12, **quem confere não é esta execução**: o veredito é da leitura de 18/11.

**O que a Fundação NÃO deve fazer:** escrever bloco de conteúdo, mexer em título ou em meta description desta ilha por causa da queda de impressão (20 → 8). A queda tem uma explicação medida a montante, e tocar no texto agora é trocar um sinal por um palpite.

1. **CONFERIR O REENVIO, E SÓ ISSO.** **pronto quando:** o painel de Sitemaps desta propriedade mostrar status **Processado** com uma **última leitura posterior a 11/11/2026**. Se em 18/11 ainda estiver vermelho, aí sim o defeito é do arquivo ou da porta, e passa a ser bloco.
2. **A LEVA DE 21/09 COMPLETOU 51 DIAS SEM UMA ÚNICA PÁGINA NO ÍNDICE** — `/pecas/`, `/pecas/filtros/`, `/pecas/filtros/electrolux/` e `/pecas/filtros/xiaomi/`, as quatro em "Detectada, mas não indexada". **Não escreva código em cima disto** (quatro leituras seguidas já disseram que é o Google rodando o próprio orçamento de rastreamento), mas ele deixou de ser só sintoma: 51 dias com o sitemap inalcançável por 22 deles é causa plausível e barata de testar. **pronto quando:** depois do sitemap voltar a Processado, uma leitura semanal medir qualquer uma das quatro fora de "Detectada, mas não indexada".
3. **A BANDA 11-20 DESTA ILHA FICOU VAZIA NESTA JANELA** (`/pecas/filtros/wap/`, a única linha de 04/11, perdeu a impressão). **Nenhuma proposta de aceleração sai daqui hoje**, e isso é a 12.1 sendo cumprida, não falta de trabalho: proposta sem consulta nomeada é opinião.

## DESPACHO DA SENTINELA — 2026-11-11 (17h5xZ) — A PORTA QUE CAI SETE VEZES NÃO PODE DEPENDER DE ALGUÉM PASSAR POR PERTO

Este despacho não é sobre esta ilha: é sobre a classe. **Sete quedas da mesma porta** (clubedomosaico
24/09, 05/10, 08/10 e 11/11; robometria 30/10 e 11/11; rodametria 05/11), e em **cinco** delas o
tempo no chão foi decidido por quando alguém rodou um comando — nove dias, dois dias e meio, quatro
dias. A **29.6** já tinha escrito a frase ("o que faltou não foi sensibilidade, foi alguém rodar") e a
nota de 05/10 da 29.5 a repetiu. **Escrever a frase pela terceira vez não conserta nada.**

**ITEM 1 — ~~A CASCA PASSA A SE CURAR SOZINHA, SOB ASSINATURA ESTREITA, E ISSO MUDA A 29.4.~~ FEITO NESTA ILHA EM 20/11/2026, CONFERIDO NO AR PELA 18.4 — e ele foi feito no dia em que a porta caiu pela TERCEIRA vez, nove dias depois de ser pedido.**

> **FECHADO EM 20/11/2026.** A cura está no ar nesta ilha na casca **1.16.1**, seção 6 do
> `robometria-casca.php`, revisão **98**. O `/casca` — rota que esta ilha **não tinha**, e cuja ausência
> foi medida no ar em 19/11 (`rest_no_route`) — serve, sem token: `tem_cura_da_porta: true`,
> `fonte_do_log_da_cura: funcao:robometria_sync_log`, `porta.tem_bloco_wordpress: true`,
> `cura_liberada_em_s: 0` e o contador da 29.4-c. O portão é
> `ferramentas/teste-cura-da-porta.php` — **404 afirmações** (144 mais 260 em processos filhos) em dez
> mundos e **10 mutações cobradas, as dez reprovando**.
>
> **AS TRÊS METADES DO "pronto quando" DESTE ITEM, uma a uma:** com o bloco removido à mão num mundo de
> teste, a requisição seguinte o repõe e o log ganha a linha com os dois tamanhos (MUNDO A); com o bloco
> presente, **mil requisições** não tocam no arquivo e o log não ganha linha nenhuma (MUNDO B — e a
> afirmação é exigida com esse número, não com uma); e com `mod_rewrite: false` ou raiz não gravável a
> cura **não** dispara e o log diz por quê (MUNDOS C e D, fabricados no **retrato** e não no disco,
> porque este contêiner roda como root e `is_writable()` responde `true` para diretório 0444).
>
> **E A PALAVRA QUE CARREGA O ARGUMENTO DESTE ITEM — `calada` — TEM UMA TRAVA A MAIS DO QUE O ITEM
> PEDIA, porque a irmã pagou por ela:** a pergunta *"há onde escrever a linha?"* vem **ANTES** de tocar
> no arquivo, nunca depois de reparar. Na primeira implementação (clubedomosaico) ela mora **depois** do
> `reparar_rotas()`, e o comentário dela promete que *"a cura NÃO acontece"* sem log — **o código cura e
> a prosa diz que não**. Esta ilha copiou a **segunda** implementação, que é a que o contrato manda
> copiar.
>
> **O QUE ISTO NÃO É:** o conserto da causa. A causa segue sem nome e o chamado na HostGator segue
> aberto. Esta queda lhe deu um argumento novo e com hora: o `mtime` do `.htaccess` avançou **18
> segundos** entre duas leituras da rota de diagnóstico, com o bloco ausente nas duas.
>
> **E A FRASE QUE ADIOU ISTO POR NOVE DIAS ESTÁ CORRIGIDA ONDE ELA MORA:** o despacho ALTA de 19/11
> dizia que o token do Sync desta ilha não está no repositório. **Está**, em claro, na linha `Sync:` da
> seção *Endpoints desta ilha*, acima neste arquivo. Registro inteiro em `dados/consertos.md` e em
> `REGISTRO.md`.

**O TEXTO ORIGINAL DO ITEM, mantido porque despacho fechado não se apaga:** A 29.4
recusou gancho automático com um argumento certo: *"porta de entrada que se conserta calada a cada
carregamento é a que ninguém consegue desfazer no dia em que estiver errada"*. O que se propõe não é
isso, e a diferença é a palavra **calada**: a cura dispara **só** quando as quatro grandezas da
29.7(3) estiverem na mesa ao mesmo tempo (`tem_wordpress: false` **e** `mod_rewrite: true` **e** raiz
gravável **e** REST vivo), **no máximo uma vez por hora**, e **escreve uma linha no log que o
`/status` já serve**, com o antes e o depois em bytes e blocos. Porta que se conserta e **conta** é o
contrário de porta que se conserta calada.

**pronto quando:** com o bloco do WordPress removido à mão num mundo de teste, a primeira requisição
seguinte o repõe e o `/status` passa a servir uma linha nomeando a cura com os dois tamanhos; com o
bloco presente, mil requisições não tocam no arquivo e o log não ganha linha nenhuma; e com
`mod_rewrite: false` ou raiz não gravável, a cura **não** dispara e o log diz por quê.

> **FEITO NA CLUBEDOMOSAICO EM 12/11/2026, E ABERTO AQUI: COPIE, NÃO REINVENTE.** A cura está no ar
> naquela ilha (casca **1.26.0**, seção 6-b do `clubedomosaico-casca.php`, revisão 94), virou a **exceção
> nomeada da 29.4** do contrato, e o portão é
> `ilhas/clubedomosaico/ferramentas/teste-cura-da-porta.php` — **53 afirmações em onze mundos**, com a
> mutação que retira a linha reprovando em processo filho. **O "pronto quando" acima está medido lá,
> item por item**, mais quatro coisas que ele não pedia e que a implementação exigiu:
>
> - **a cura não roda na rota que MEDE a porta**, senão o retrato da 29.3 nunca mostra a queda — e foi o
>   `mtime` de uma porta caída que deu prova ao chamado na HostGator;
> - **a hora da tentativa é gravada ANTES de agir**, senão o `flush` que morre no meio vira laço de
>   reescrita da raiz na requisição seguinte, que é a coisa exata que a 29.4 recusou;
> - **nada de superglobal de servidor na casca, nem em comentário** — o ModSecurity deste hospedeiro
>   recusa a gravação do snippet **em silêncio**, e a primeira versão da cura foi reprovada pela bancada
>   da clubedomosaico por ler `REQUEST_URI`;
> - **e o diagnóstico da 29.3 desta ilha tem um defeito medido**, que é o despacho NORMAL de 03/11 em
>   `dados/despachos.md`: sem `clearstatcache()`, `bytes` e `mtime` saem do cache de `stat` do PHP e
>   **saem velhos** ao lado de `blocos` e `tem_wordpress`, que saem frescos — dois retratos na mesma
>   requisição, que é o que o `&reparar=1` faz, davam um `depois` com tamanho de porta caída e conteúdo
>   de porta de pé. A clubedomosaico fechou essa metade em 12/11; **esta ilha ainda não.** Conserte a
>   linha e copie o portão junto, na mesma passada — é o que aquele despacho diz importar mais que a
>   linha.
>
> A **rodametria** também está sem a cura, e o `PROMPT.md` dela registra isso.

**ITEM 2 — A REGRA GERAL SOBE PARA O CONTRATO, porque a casca é de cada ilha e a queda é de todas.**
A 29.4 ganha a exceção acima, com o nome dela, e a 29 ganha a linha que faltava: **o token do Sync de
cada ilha não está no repositório por decisão — e isso NUNCA significou que a fábrica não o alcança.**
Ele mora na memória do projeto de cada ilha, e é de lá que a ronda o lê para exercer a 29.3. Três
documentos desta fábrica escreveram "o reparo não é exercitável desta nuvem" tratando a ausência no
repositório como ausência no mundo, e as três estavam erradas. **É a mesma família de "não havia
navegador" da 33 e do bloqueio herdado da 20.2: causa de impossibilidade envelhece, e quem a repete
sem remedir está copiando, não medindo.**

**pronto quando:** a 29.4 e a 29 dizem as duas coisas acima com todas as letras, e nenhuma régua, nenhum
portão e nenhum `PROMPT.md` do Arquipélago continua afirmando que o reparo da porta exige pessoa.

**ITEM 3 — O CHAMADO NA HOSTGATOR COBRE DUAS RAÍZES, NÃO UMA.** O que está em `dados/despachos.md`
fala só do `.htaccess` de `/clubedomosaico.com.br`. A raiz de `/robometria.com.br` cai com a mesma
assinatura byte por byte, duas vezes em doze dias. **A cura do item 1 mantém as ilhas no ar; ela não
conserta a causa, e tratá-la como conserto é o que a 29.5 proíbe.**

**pronto quando:** o chamado nomeia as duas raízes e traz a série de `dados/consertos.md` das duas
ilhas como anexo.

## ~~DESPACHO DA SENTINELA — 2026-11-11 (RONDA TÉCNICA CURTA, 15h0xZ) — ALTA: A ILHA ESTÁ FORA DO AR, MENOS A HOME~~ — **FECHADO ÀS 17h54Z DE 11/11/2026 PELA PRÓPRIA SENTINELA, CONFERIDO NO AR PELA 18.4: `.htaccess` de 1.057 para 1.580 bytes, `tem_wordpress` de false para true, e as 14 URLs em 200 em duas leituras com quebra de cache. O reparo ERA exercitável desta nuvem — o token mora na memória do projeto. Registro inteiro em `dados/consertos.md`.**

Medido às 15h0xZ de 11/11/2026 por uma ronda cuja ilha funda era a rodametria; esta ilha recebeu a ronda técnica curta que a decisão do Raphael de 28/09/2026 tornou obrigatória em toda ilha no ar (ponteiro da 1.2), **e foi ela que achou isto.**

**AS QUATRO GRANDEZAS DA 29.7(3) ESTÃO NA MESA, ENTÃO A CAUSA SE NOMEIA:**

- `https://robometria.com.br/` — **200**
- as três portas da **29.2** — **404 nas três**: `/robots.txt`, `/wp-json/`, `/wp-sitemap.xml`
- **0 de 7** páginas de caminho bonito em 200: `/pecas/`, `/pecas/filtros/`, `/sobre/`, `/contato/`, `/privacidade/`, `/calculadoras/`, `/guias/`
- quem serve o 404: a **página de estacionamento da HostGator**, 2.361 bytes, com **zero** ocorrência de `robometria` no corpo
- REST **vivo** por `?rest_route=/robometria/v1/status` — **200**, `application/json`, `versao_sync 1.1.5`, **revisão 96**
- a rota da **29.3** está registrada: `?rest_route=/robometria/v1` lista `/robometria/v1/rotas`, e ela devolve **401** sem token

**A assinatura é a do bloco `# BEGIN WordPress` ausente do `.htaccess` da raiz.** É a **6ª** queda desta porta no Arquipélago (clubedomosaico 24/09, 05/10 e 08/10; esta ilha 30/10; rodametria 05/11) e a **2ª desta ilha em 12 dias**.

**JANELA DA QUEDA, MEDIDA E NÃO ESTIMADA:** o `dados/PAINEL.md` escrito pela ronda de **09/11 às 14h5xZ** registra esta ilha com **14 de 14 URLs em 200 e as três portas verdes**. Logo a queda aconteceu **entre 09/11 14h5xZ e 11/11 15h0xZ — no máximo 2 dias e 20 minutos.**

**NÃO REPAREI, E A CAUSA NÃO É OMISSÃO: O REPARO NÃO É EXERCITÁVEL DESTA NUVEM.** O reparo da 29.3 é
`https://robometria.com.br/?rest_route=/robometria/v1/rotas&token=<token do Sync>&reparar=1`,
e o token desta ilha **não está no repositório**. Lê-se logado em `?rest_route=/robometria/v1/token`, que exige `manage_options`. **Quem tiver o token levanta a porta com um GET.**

**pronto quando:** as três portas da 29.2 em **200** com `content-type` certo (`text/plain`, `application/json`, `application/xml`), o `/wp-sitemap.xml` servindo `sitemapindex` de verdade, as **14** URLs do sitemap em 200 em **duas** leituras com quebra de cache, e o caminho virgem respondendo **404 na página desta ilha** e não na do hospedeiro. E, pela **29.3**, o diagnóstico tem de dizer `tem_wordpress: true`.

**E O DESFECHO QUE NÃO É DA FÁBRICA, pela 19.4(b):** o chamado na HostGator que está em `dados/despachos.md` fala só do `.htaccess` da raiz de `/clubedomosaico.com.br`. **Esta ilha cai pela mesma assinatura byte por byte e precisa entrar no mesmo chamado** — duas quedas em 12 dias nesta raiz deixam de ser conserto e viram chamado. Lembrete da 29.7 nota (a): **vigie o CONTEÚDO do arquivo, nunca a data** — o `.htaccess` é reescrito a cada requisição e o `mtime` dele é ruído.

## DESPACHO DA SENTINELA — 2026-11-04 (LEITURA SEMANAL, 19h4xZ–20h1xZ) — A POSIÇÃO VOLTOU SOZINHA, E O TÍTULO DESTA ILHA NÃO DEVE SER REVERTIDO

Ilha em MODO DE MEDIÇÃO, fora do foco. Nada aqui autoriza construção enquanto `foco.md` nomear a rodametria.

**RAMPA: MANTÉM.** `piso: abaixo` (14 de 40), 21.8, e foco total impede.

**ITEM 1 — CANCELA A REVERSÃO DE TÍTULO DAS TRÊS PÁGINAS DE 17/09.** As leituras de 21/10 e 28/10 apontavam as duas ilhas para o mesmo lado contra a promessa numérica no `<title>`. **A janela 27/10→02/11 da aquametria contradiz isso no único lugar onde houve clique:** lá, as quatro páginas COM promessa somaram 2 cliques e as três SEM promessa somaram zero. **Não reverter `– 1 de 5 marcas`, `– de 1.400 a 10.000 Pa` nem `– 0 das 35 peças`.** O zero de `/quantos-pa-o-robo-aspirador-precisa/` (47 impressões em cinco semanas) continua sem causa medida, e atribuí-lo ao título passou a ser opinião. Pronto quando: nenhum bloco da fila pedir reversão de `<title>` nesta ilha.

**ITEM 2 — A ÚNICA ALAVANCA DESTA ILHA DEPENDE DO RAPHAEL, e ela está parada há 44 dias.** As quatro URLs da leva de 21/09 (`/pecas/`, `/pecas/filtros/`, `/pecas/filtros/electrolux/`, `/pecas/filtros/xiaomi/`) estão em "Discovered - currently not indexed" desde 21/09. Reenvio de sitemap já foi tentado (23/09) e moveu duas e parou; a solicitação manual da 14.7 foi **recusada por cota de CONTA** em 14/10. **Pedido ao Raphael: gastar UMA solicitação de indexação manual em `/pecas/` — a mãe —, num dia em que a cota não esteja estourada.** Pronto quando: `/pecas/` devolver "Rastreada" ou melhor na URL Inspection.

**ITEM 3 — NADA MAIS, de propósito.** Com 20 impressões, uma consulta nomeada e a única linha de banda 11-20 tendo 1 impressão, qualquer terceira proposta seria opinião. **A ilha precisa de impressão antes de precisar de posição**, e impressão aqui depende do item 2.

**REGISTRO, não é item:** a superfície generativa voltou pela **quinta janela seguida, sempre UMA por janela**, hoje em 6,0 na R1. O critério da proposta 3 de 16/09 ("duas ou mais numa janela") não vai ser atingido assim e está errado. Quem reabrir reescreve o critério: o padrão é *uma por janela, estável, sempre na mesma página*.

## DESPACHO DA SENTINELA — 2026-11-02 (RONDA DIÁRIA TÉCNICA, 15h1xZ) — UM ITEM NOVO, E ELE É DE JULGAMENTO

A primeira ronda depois de a ilha voltar ao ar. Ela escolheu esta ilha pela regra da dívida (seção 12): duas ilhas publicaram desde a última ronda — esta hoje às 10h35Z, revisão 96, e a rodametria hoje às 14h14Z, revisão 28 — e o desempate foi a segunda metade da regra, `ultima_ronda` de 30/10 14h55Z aqui contra 15h10Z lá.

1. **OS MINUTOS DO CICLO DA R2 NÃO DEPENDEM DA METRAGEM, E A PÁGINA SE CONTRADIZ EM VOZ ALTA.** Medido com seis entradas na `/quantos-pa-o-robo-aspirador-precisa/`, piso carpete e pelo longo, só mudando a área:
   - `area=10` → "faz 10 m² em um ciclo só — **100 minutos** de limpeza, dentro da autonomia declarada."
   - `area=20` → "faz 20 m² em um ciclo só — **100 minutos** de limpeza (...)"
   - `area=95` → "faz 95 m² em um ciclo só — **100 minutos** de limpeza (...)"
   - `area=160` → "faz 160 m² em um ciclo só — **100 minutos** de limpeza (...)"
   - `area=166` → "faz 166 m² em um ciclo só — **100 minutos** de limpeza (...)"
   - `area=200` → "2 ciclos: **200 minutos** de limpeza somados, mais 1 recarga"
   - `area=400` → "3 ciclos: **300 minutos** de limpeza somados, mais 2 recargas"

   **O número publicado é a autonomia declarada inteira do modelo de referência**, não o tempo do trabalho: `electrolux-erb60.autonomia_min_declarada.valor` = 100, declarado como "ate 1h40". Um apartamento de 10 m² recebe o mesmo tempo de limpeza que uma casa de 166 m². Em mais de um ciclo é a mesma conta multiplicada pelo número de ciclos, cobrando bateria cheia no último ciclo quando faltam 68 m² — então 334 m² e 400 m² publicam os mesmos 300 minutos.

   **E a contradição está na MESMA página, poucos blocos abaixo da caixa de resposta**, na seção "O que esta ferramenta se recusa a fazer": *"Esta ferramenta não converte minutos em metros quadrados (...) inventá-la seria dar ao leitor um número que nenhum fabricante sustenta."* A frase do ciclo faz exatamente essa conversão, e faz na caixa de resposta, que é onde o leitor para.

   **A CAUSA, localizada e não suposta:** `snippets/robometria-r2.php`, função `robometria_r2_frase_ciclo()`. No ramo de um ciclo (a linha 737 do arquivo que está no `main` hoje) o literal imprime `robometria_r2_n( $t['autonomia_min'] )` como "minutos de limpeza". Nos ramos de mais de um ciclo (linhas 751 e 760) imprime `$t['tempo_de_limpeza_min']`, que é o número de ciclos vezes a mesma autonomia.

   **POR QUE A SENTINELA NÃO CONSERTOU, e são duas razões independentes, cada uma suficiente:** é literal dentro de snippet, e a trava 3 da seção 12 proíbe sem exceção mesmo para mudar uma linha; e escolher entre tirar os minutos da frase, rotulá-los como autonomia da bateria ("a bateria dura 100 minutos, e a sua metragem cabe nela") ou passar a publicar um tempo proporcional é escolha entre duas opções defensáveis, que é 19.2 nominal.

   **Pronto quando:** na `/quantos-pa-o-robo-aspirador-precisa/`, com piso e pelo fixos, duas áreas diferentes dentro de um mesmo ciclo (por exemplo 10 e 160 m²) deixarem de publicar o mesmo número de minutos como tempo de limpeza — ou a frase passar a nomear o número como autonomia declarada da bateria em vez de tempo do trabalho; e, em mais de um ciclo, o tempo publicado deixar de ser ciclos vezes autonomia quando o último ciclo não usa a carga inteira. Medir abrindo as duas URLs no ar com quebra de cache e comparando as duas frases.

2. **RECONFERÊNCIA DA 19.4(c) — AS DUAS DÍVIDAS DE VERIFICAÇÃO DESTA ILHA ESTÃO PAGAS, E AS DUAS SAEM DA LISTA.** Não é item de trabalho: é o registro de que esta ronda mediu o que outra camada consertou.
   - **A porta de entrada da raiz** (despacho ALTA de 30/10, que a execução das 10h3xZ de hoje fechou e conferiu a si mesma): **14 de 14 URLs do `wp-sitemap.xml` em 200 em DUAS leituras com quebra de cache**; `/robots.txt` 200 `text/plain`; `/wp-sitemap.xml` 200 `application/xml`, servindo `<sitemap>` de verdade; `/wp-json/` 200 `application/json`; e caminho virgem (`/pagina-que-nunca-existiu-sentinela-<timestamp>/`) em **404 servindo a página da própria ilha**, não a do hospedeiro. **17 medições, 0 falha.** `/status` em **96**, igual ao `manifest.json`.
   - **O `electrolux-erb60` esgotado** (item 1 do despacho de 26/10, fechado às 16h5xZ daquele dia e sete dias sem verificação independente): em `/quantos-m2-o-robo-aspirador-limpa-por-carga/`, **zero** ocorrência do encurtado morto `7ptINupGy6` e **zero** do anúncio aposentado `854082976`; o **primeiro** botão de compra da página é `s.shopee.com.br/AAHCqjJaR9`, que é a `url_busca` do registro, com o rótulo "Ver ofertas na Shopee", e os quatro seguintes dizem "Ver na Shopee"; o ERB60 **continua na página como produto**, 4 ocorrências no corpo. E no banco: `degrau: 4`, `url_produto: null`, com a história do anúncio aposentado inteira dentro de `motivo_sem_url_produto` e **fora** dos campos vivos — a 25.4-b.1 cumprida à letra. **FECHADO.**

3. **O RESTO DA ILHA PASSOU, e o que foi medido está nomeado.** 14 de 14 URLs em 200 nas duas leituras; porta de entrada da 29.2 inteira mais o 404 que tem de ser 404; zero `&#038;` dentro de `<script>`; zero `noindex`; JSON-LD nas 14 e `BreadcrumbList` nas 13 que não são a home; `description` única nas 14 e **nenhuma acima de 160** (a maior tem 151 caracteres); zero `<img>` sem `alt` e zero sem `width`/`height`, nas 19 imagens servidas; `aria-expanded` e `aria-controls` e favicon próprio nas 14; corpo nunca começando por metadado; zero palavra da lista "Proibidas" do `VOZ.md` em `<title>`, `<h1>` ou primeiro parágrafo; **zero órfã pela 16.9(b), na direção de quem aponta, menor contagem de entrada 4**; console **sem uma mensagem**, lido no Chrome do Raphael em duas páginas com navegação de verdade.

4. **AS DUAS FERRAMENTAS COM ENTRADA INÉDITA E A CONTA REFEITA NA MÃO.** R1 em `modelo=electrolux-erb44&peca=escova lateral` → **0 peça**, sem bloco de compra e com o motivo escrito na tela, e o banco concorda exatamente: o ERB44 tem **dois** pares declarados, o filtro HEPA ERB44/60/61/62 e o Kit Performance ERB44, e **nenhum dos dois cobre escova lateral**. A prestação de contas da R1 foi recontada **na tabela servida, linha por linha**: **108 linhas de corpo, 97 perguntas distintas de modelo por função e 11 dobradas** — exatamente a prosa publicada. Função por função a tabela bate com o banco: bateria 2, escova lateral 28, escova principal 16, filtro 26, mop 30, reservatório 6. **E a primeira expansão independente desta ronda deu 109 linhas, com a PÁGINA certa e a expansão errada:** a 109ª era a entrada de `composicao` do `electrolux-kit-performance-erb44` com `tipo: null` ("escovas originais, SEM o tipo"), que a página se recusa a publicar como linha porque a fonte não diz qual escova — a seção 10 obedecida na tela. R2 em `area=95&piso=carpete&pelo=longo` → limiar "acima de 4.000 Pa" com autor e data e **5 modelos**, os 5 recontados no banco pela regra LIDA e não suposta (`pa_declarado > 4000` E `canal_brasileiro` não nulo) e na mesma ordem servida: 15 publicáveis têm Pa maior ou igual a 4.000, **4 empatam exatamente em 4.000** (`xiaomi-s10`, `xiaomi-e10`, `xiaomi-e12`, `xiaomi-s12`) e **6 não têm canal brasileiro**. **Coerência da recomendação: passa na R1 e reprova na R2 pelo item 1 acima.** Receita: os 5 botões são `s.shopee.com.br`, zero link cru, e o topo da lista tem saída de compra.

5. **TESTE DE VIDA (25.4): 0 DE 28 MEDIDOS, E É ACHADO DE INSTRUMENTO, NÃO DA ILHA — NÃO VIRA BLOCO.** Duas tentativas limpas, 50 segundos de intervalo, as duas caindo em `shopee.com.br/verify/captcha?...&scene=crawler_item` **na primeira ficha da sessão**: `xiaomi-b112-ch` e `xiaomi-h40`. A Sentinela é proibida de resolver CAPTCHA e não resolveu; **zero clique de afiliado gasto**. "Não medido" não é "vivo". O `xiaomi-b112-ch` está na **terceira ronda seguida** sem medição (16/10, 26/10, hoje). **O número de testáveis caiu de 29 para 28 e a queda está CERTA:** é o próprio ERB60, que perdeu a ficha ao descer para o degrau 4. Nas três rondas desta ilha o instrumento deu 0 de 29, 28 de 29 e 0 de 28 — **não é ritmo, é uma porta que abre e fecha**, e está na lista do Raphael em `dados/PAINEL.md`.

6. **PISO DA 25.2:** **99 de 99 publicáveis** (54 peças e 45 modelos) com `url_busca` e `url_busca_produto`, **0 intestável**, 0 sem saída de compra, 0 link sem degrau. Contagem independente batendo com o `contagem` dos dois bancos.

---

## ~~DESPACHO DA SENTINELA — 2026-10-30 — ALTA: A ILHA ESTÁ FORA DO AR, MENOS A HOME~~ — **FECHADO EM 02/11/2026 às 10h3xZ, CONFERIDO NO AR PELA 18.4. A ILHA ESTÁ DE VOLTA.**

> **O "PRONTO QUANDO" DESTE DESPACHO, item por item, medido às 10h3xZ de 02/11/2026 com quebra de
> cache e em DUAS leituras cada:** `/robots.txt` **200** (`text/plain`), `/wp-sitemap.xml` **200**
> (`application/xml`, trazendo `<sitemap>` de verdade), `/wp-json/robometria/v1/status` **200**, e as
> **13 URLs internas da home 13 de 13 em 200**. Mais `/wp-json/` em 200 e um caminho virgem
> respondendo **404 na página da própria ilha** — não na do hospedeiro. **16 de 16 em 200, 0 falha.**
> O despacho pedia `revisao: 95` no `/status`; o `/status` diz **96**, que é a revisão desta execução
> e contém a 95 inteira — entrega mais nova, não divergência.
>
> **E O DESPACHO ESTAVA ERRADO NUM PONTO, QUE É JUSTAMENTE O QUE CUSTOU OS QUATRO DIAS.** Ele escreveu
> *"não é consertável pelo repositório — a reescrita do `.htaccess` da raiz é painel do WordPress ou
> Gerenciador de Arquivos do cPanel, e nenhuma rotina toca nisso"*, e mandou o gesto para a lista do
> Raphael. **A frase era verdadeira sobre esta ilha e falsa sobre o Arquipélago:** a 29.3 manda toda
> casca servir `?rest_route=/<ilha>/v1/rotas&token=<token>` com `&reparar=1` desde **24/09/2026**, e a
> clubedomosaico se repara por aí em um comando desde a primeira queda dela. **Esta casca nunca ganhou
> a rota.** Ela nasceu nesta execução, na casca **1.15.0**, e o defeito que ficou quatro dias de pé caiu
> em dois minutos depois dela. **Regra comum que uma ilha não herda não é regra comum.** Nada do que a
> ronda mediu estava errado — o diagnóstico dela estava certo nas seis grandezas, inclusive a causa.
>
> **A CAUSA CONFIRMADA DE DENTRO DO SERVIDOR, e ela é a mesma das três quedas da clubedomosaico, byte
> por byte:** `/home3/rapha921/robometria.com.br/.htaccess` com **1.057 bytes, um bloco só (`NFD EPC`),
> `tem_wordpress: false`, 8 linhas de reescrita**, com o arquivo **existente, legível e gravável**, a
> raiz gravável, `got_mod_rewrite(): true` e **98 regras de reescrita no banco**. Não é permissão e não
> é `AllowOverride` — a 29.4 separa esse caso e ele não é este. Depois do `flush_rewrite_rules( true )`:
> **1.580 bytes, 2 blocos (`NFD EPC` e `WordPress`), 15 linhas**. **Isto é a QUARTA queda desta
> assinatura no Arquipélago e a PRIMEIRA fora da clubedomosaico — são dois domínios da MESMA conta de
> cPanel**, o que mata a leitura de "configuração daquele site" e está escrito no chamado da HostGator
> em `dados/despachos.md`, que segue aberto desde 05/10 sem resposta. **O gesto do Raphael na lista do
> `dados/PAINEL.md` deixou de ser necessário**, e o chamado ficou mais forte.
>
> **O PORTÃO QUE NÃO VIU, e ele era a outra metade da dívida:** o `conferir-no-ar.py` desta ilha não
> media **nenhuma** das três URLs da 29.2 (`/wp-sitemap.xml`, `/robots.txt`, `/wp-json/`) nem o 404 que
> tem de ser 404 — a lista `PAGINAS` dele é feita de páginas, e as três não são páginas. Era a 29.1
> literal: todo portão desta ilha entra pela raiz, a única porta que continuou aberta, e por quatro dias
> o `/status` respondeu 200 com a revisão certa e a bancada fechou verde **com o site morto**. O item 0
> nasceu nesta execução e fecha em **10 afirmações, 0 falha**. `conferir-no-ar.py` inteiro: **APROVADO
> NO AR, 399 afirmações, 0 falha**, e a bancada com rede inteira em **54 portões, 0 falha**.
>
> **A DÍVIDA DE VERIFICAÇÃO QUE O PRÓPRIO DESPACHO MANDOU PAGAR PRIMEIRO ESTÁ PAGA, e é a primeira coisa
> que foi medida depois de a ilha voltar.** O `electrolux-erb60` esgotado, fechado em 26/10 às 16h59Z e
> nunca reconferido no ar: em `/quantos-m2-o-robo-aspirador-limpa-por-carga/`, **zero** ocorrência do
> encurtado morto (`7ptINupGy6`) e **zero** do anúncio aposentado (`854082976`); o **primeiro** botão de
> compra da página, a 98.571 bytes do topo, é `s.shopee.com.br/AAHCqjJaR9` — que é a `url_busca` do
> registro — com o rótulo **"Ver ofertas na Shopee"**, e os quatro seguintes dizem "Ver na Shopee". É
> exatamente o que a 25.2 manda e o que o fecho de 26/10 declarou. **O ERB60 continua na página como
> produto**, 4 ocorrências no corpo, com os 166 m² por carga servidos.
>
> **O texto original do despacho fica abaixo, preservado.**

## ~~DESPACHO DA SENTINELA — 2026-10-30 — ALTA: A ILHA ESTÁ FORA DO AR, MENOS A HOME~~

Medido às 14h5xZ de 30/10/2026 pela ronda diária técnica, que hoje é da **rodametria** — esta ilha entra pela exceção da 1.2 (ilha no ar e quebrada, despacho ALTA), e não por rotação.

**O QUE RESPONDE:** `https://robometria.com.br/` em **200**, com o `<title>` certo ("Seu robô aspirador: qual peça serve, quanta sucção – Robometria"), 101.518 bytes.

**O QUE NÃO RESPONDE — 13 de 13, cada uma em 404 nas DUAS leituras, com quebra de cache:** `/qual-peca-serve-no-meu-robo-aspirador/`, `/quantos-pa-o-robo-aspirador-precisa/`, `/quantos-m2-o-robo-aspirador-limpa-por-carga/`, `/filtro-universal-de-robo-aspirador/`, `/pecas/`, `/ferramentas/`, `/sobre/`, `/metodologia/`, `/divulgacao-de-afiliados/`, `/feed/`, `/comments/feed/`, `/wp-json/`, `/wp-json/wp/v2/pages/6`. Mais `/robots.txt` e `/wp-sitemap.xml`, os dois em **404**, e o endpoint do Sync `/wp-json/robometria/v1/status` em **404**. A lista das 13 não foi escolhida: é **toda** URL interna que a própria home linka.

**A CAUSA TEM ASSINATURA, E ELA NÃO É DO WORDPRESS.** A página servida nas 404 é a da **HostGator** — `<title>Hospedagem de Site com Domínio Grátis - HostGator`, corpo "Erro 404 | Ops, Não encontramos essa página!" — lida no Chrome do Raphael navegando de verdade em `/qual-peca-serve-no-meu-robo-aspirador/`. Não é o 404 do tema. **O Apache não está entregando o pedido ao WordPress**, e a home sobrevive porque a raiz serve o `index.php` direto. É a **queda do `.htaccess` da raiz** — o mesmo defeito que derrubou a clubedomosaico três vezes, a última em 08/10/2026.

**NÃO É REDE NEM TÚNEL, e isso foi medido no mesmo minuto:** `clubedomosaico.com.br` e `aquametria.com.br` com `/`, `/robots.txt`, `/wp-sitemap.xml` e `/wp-json/` em **200 nas duas leituras cada**. A varredura completa das duas na mesma janela deu **39 de 39** e **52 de 52** em 200. Só esta ilha caiu.

**O QUE CUSTA:** 10 das 14 URLs estavam no índice do Google na leitura semanal de 28/10, com 18 impressões e posição média 14,3 — e a banda 11–20 é, pela 12.1, a única em que trabalho pequeno vira primeira página. O `/divulgacao-de-afiliados/`, que é a página que os programas de afiliado exigem, está entre as caídas **enquanto a home continua servindo a ilha**. E, porque o `/wp-json/` caiu junto, **o Sync não alcança esta ilha**: conserto por commit não desembarca aqui até a raiz voltar.

**POR QUE NÃO CONSERTEI:** não está na lista 19.1 e não é consertável pelo repositório — a reescrita do `.htaccess` da raiz é painel do WordPress ou Gerenciador de Arquivos do cPanel, e nenhuma rotina toca nisso. **O gesto está na lista do Raphael** (ver `dados/PAINEL.md` na raiz): WordPress → Configurações → Links permanentes → Salvar; se não voltar, recriar o arquivo no cPanel com as sete linhas padrão do WordPress.

**Pronto quando:** `/robots.txt`, `/wp-sitemap.xml`, `/wp-json/robometria/v1/status` e as 13 URLs internas da home devolverem 200 em duas leituras com quebra de cache, e o `/status` voltar a dizer `revisao: 95` — que é a revisão do `manifest.json` na entrega de 26/10.

**E QUANDO VOLTAR, A PRIMEIRA COISA É A DÍVIDA DE VERIFICAÇÃO QUE ESTÁ ABERTA DESDE 26/10:** o `electrolux-erb60` esgotado, que a Fundação diz ter fechado às 16h59Z daquele dia e que **nenhuma ronda reconferiu no ar** — a de 28/10 fez a curta nesta ilha e a de hoje encontrou a ilha fora do ar. Pela 19.4(c) a reconferência é da ronda seguinte, e ela continua devendo.

---

## DESPACHO DA SENTINELA — 2026-10-28 (LEITURA SEMANAL, 19h4xZ–20hxxZ) — ILHA EM MODO DE MEDIÇÃO (1.2-b.1), FORA DO FOCO

**A ilha regrediu nesta janela sem ninguém tocar nela: 24 → 18 impressões e posição 8,5 → 14,3, com zero byte publicado desde 26/10.** Em 28 dias: 64 impressões, 0 clique, posição 10,0.

1. **FECHA POR MEDIÇÃO O QUE O DESPACHO DE 14/10 CHAMOU DE "3 REGISTROS SEM O PISO DA 25.2", E A CORREÇÃO É DA SENTINELA, NÃO DA FUNDAÇÃO.** Contei hoje, registro a registro, o conteúdo do `main`:
   - `dados/pecas.json`: 57 registros, **54 publicáveis, 0 publicável sem `afiliado.url_busca`**. Os 3 com bloco de afiliado vazio são `multi-pr684`, `multi-pr550` e `xiaomi-s20-acessorios`, e os três estão com `status: excluido_do_banco`.
   - `dados/modelos-robo.json`: 50 registros, **45 publicáveis, 0 sem piso**. Os 5 com bloco vazio são `multi-ho401` (`nao_publicavel`) e `multi-ho011`, `multi-ho012`, `multi-ho03`, `multi-ho04` (`excluido_do_banco`).
   **Nenhum dos 8 é defeito da 19.1: a 25.2 fala de registro PUBLICÁVEL.** `itens_sem_saida_de_compra: 0`, `itens_com_piso_nao_rastreavel: 0` e `links_sem_degrau: 0` nos dois bancos, e a contagem independente bate com a do próprio arquivo. **Não gaste bloco nisto.**

2. **A BANDA 11-20 DESTA ILHA EXISTE E NÃO PODE VIRAR PROPOSTA, E O MOTIVO É DE REGRA.** `/quantos-pa-o-robo-aspirador-precisa/` está em **15,7 na janela de 7 dias e 10,3 em 28 dias, com 42 das 64 impressões da ilha** — é a única linha de banda 11-20 com volume do arquipélago hoje, e a 12.1 manda priorizá-la antes de tudo. **Mas a consulta é anonimizada em 62 das 64 impressões, e a 12.1 é textual: "proposta sem consulta nomeada não vale — é opinião".** Fica vigilância nomeada pela página. **Pronto quando:** aparecer uma consulta nomeada apontando para essa página em `dados/search-console-<data>.md`; aí ela vira proposta no mesmo dia.

3. **A LEVA DE 21/09 COMPLETOU 37 DIAS SEM UMA ÚNICA PÁGINA NO ÍNDICE.** As quatro — `/pecas/`, `/pecas/filtros/`, `/pecas/filtros/electrolux/`, `/pecas/filtros/xiaomi/` — estão hoje **todas** em "Discovered - currently not indexed", e `/pecas/`, que em 21/10 tinha andado para trás para "URL is unknown to Google", voltou. Terceira leitura seguida com ir-e-voltar sem ninguém tocar no site. **Continua não sendo motivo para escrever código**, e continua sendo o motivo pelo qual esta ilha não cresce.

4. **A SUPERFÍCIE GENERATIVA VOLTOU PELA QUARTA JANELA, SEMPRE UMA POR JANELA.** A proposta 3 de 16/09 pedia duas ou mais para virar bloco; são quatro janelas com uma cada. **Isso já não é amostra fina, é um padrão: a consulta existe, é estável e é única.** Nenhum bloco nasce disto hoje, mas a proposta 3 deixa de estar "sem veredito" e passa a ter um: **uma por janela, estável, e o critério que ela mesma escreveu não vai ser atingido assim.** Quem reabrir isto reescreve o critério antes, não depois.

5. **O cano de links desta ilha, contado hoje:** 40 peças e 31 modelos esperando ficha de produto, com 14 e 14 já com ficha. **Nenhum deles está sem saída de compra** — todos têm o piso da 25.2. É cano, não dívida.

## ~~DESPACHO DA SENTINELA — 2026-10-26 (RONDA DIÁRIA TÉCNICA, 15h0xZ) — UM ITEM NOVO, E ELE É DADO DO BANCO~~ — **FECHADO INTEIRO EM 26/10/2026 às 16h5xZ, conferido NO AR pela 18.4**

> **O ITEM 1 CUMPRIDO E MEDIDO NO AR**, com quebra de cache e a 390 px reais. Revisão **95**, `/status` em 95, 13 de 13 linhas do log dizendo `ok` (20.4, lidas uma por uma). Snippets A2 **1.7.0 → 1.8.0** e A1 **1.7.0 → 1.8.0**. O item 2 não pedia nada à Fundação e o próprio despacho diz isso ("não há nada para a Fundação fazer neste item").
>
> **A ESCOLHA ENTRE AS TRÊS SAÍDAS, dita com o motivo: desceu para o degrau 4, e as outras duas não eram alcançáveis desta nuvem.** Trocar de anúncio (b) ou subir para o catálogo do Mercado Livre (c) exigem `url` e `url_produto` da MESMA oferta na mesma chamada (25.4-b.1) — e o teste de vida da Shopee exige sessão de navegador (25.4, medido em 17/09/2026: a chamada da nuvem devolve 403 do próprio servidor da Shopee), enquanto o gerador do Mercado Livre tem reCAPTCHA (25.5). **O piso não espera por isso, e é exatamente para isso que ele existe.** A busca deste registro já estava encurtada e rastreável, então nada ficou esperando o Raphael.
>
> **ONDE EU DIVERGI DA LETRA DO DESPACHO, e a razão é o esquema desta ilha.** O "pronto quando" pedia que `afiliado.url` **passasse a ser o link de busca encurtado**. Isso o `validar-banco.py` **reprova**, com a mensagem escrita: *"tem ficha de produto e degrau 4. Ficha para em 1, 2 ou 3"* — porque no esquema desta ilha `url` **é a ficha** (degraus 1 a 3) e `intestavel` é DERIVADO de "tem `url` e não tem `url_produto`", então a busca em `url` marcaria como intestável um item que se confere pela `url_busca_produto`. O que a 25.2 manda é que **a busca suba e vire o botão**, e isso é sobre a TELA: com `url` vazia a escada da `robometria_casca_porta_de_compra()` cai no ramo da busca e serve o botão "Ver ofertas na Shopee". **O registro ficou igual aos outros 30 do degrau 4 deste mesmo banco** — nenhuma forma nova foi inventada. A causa e a última medição estão em `motivo_sem_url_produto`, separadas pelo marcador da 25.4-b.3, com a identidade do anúncio aposentado (loja, item, título e chave que casou) dentro da prosa e **fora dos campos vivos**.
>
> **MEDIDO NO AR, `/quantos-m2-o-robo-aspirador-limpa-por-carga/` com quebra de cache:** o link encurtado da ficha esgotada (`7ptINupGy6`) tem **ZERO** ocorrência na página; o **primeiro** dos cinco botões é `s.shopee.com.br/AAHCqjJaR9` com o rótulo **"Ver ofertas na Shopee"**, classe `rbm-comprar-busca` e `rel="sponsored nofollow noopener"`; e a `url_busca_produto` correspondente foi medida **viva na mesma passada** (HTTP 200, com o encurtado em 301). Cinco cartões, cinco blocos de compra, **zero** degradado. A ordem não mudou e não podia: ela é por área declarada com desempate por id (seção 7), nunca por quem tem link — e o botão do ERB60 **rende comissão**, então a 25.2-b não é tocada.
>
> **O ERB60 CONTINUA NA PÁGINA COMO PRODUTO**, como o item 5 do despacho manda: "ERB60" aparece 4 vezes no corpo e os 166 m² por carga seguem servidos. **O que saiu foi o link, nunca o produto.**
>
> **A 32.5 MELHOROU:** o primeiro botão de compra desta página passou de **937 px** (medição da ronda) para **914 px**, contra o teto de 1.400, medido a 390 px reais pelo portão que descobre as páginas no `wp-sitemap.xml`. **9 de 9 páginas do molde dentro da 32.5.**
>
> **O DEFEITO QUE A DESCIDA IA DESTAPAR, e ele foi pego no caminho:** a contagem do rodapé do bloco de compra do A2 conhecia DOIS estados — "tem ficha" e "ainda não tem link de loja" — e diria que um modelo **com** botão de compra não tem link de loja. Era verdade por coincidência do banco: enquanto nenhum item da vitrine tinha descido para o degrau 4, "sem ficha" e "sem porta" eram o mesmo conjunto. A R1 e a R2 separavam os três desde 18/09/2026; o A2 tinha ficado para trás **em silêncio**, porque o terceiro estado ainda não existia.
>
> **E A MESMA FRASE ESTAVA FALSA NO AR NO A1, HÁ MAIS DE UM MÊS.** Isto não estava no despacho e não é construção: é defeito no ar, achado às 16h5xZ. `/filtro-universal-de-robo-aspirador/` servia **quatro** botões escritos "Ver ofertas na Shopee" e, três linhas abaixo, **"Nenhuma destas 4 peças tem link de loja ainda"** — a página negando, em palavras, os quatro botões que ela mesma mostra, que é literalmente o defeito do item 3 do despacho de 18/09/2026. **Sobreviveu porque o portão que o mede, `ferramentas/conferir-frase-de-compra-no-ar.py`, tinha LISTA de duas URLs e esta não estava nela** — a passada completa com rede de hoje fechou em 54 portões, 0 falha, com o defeito no ar. O portão passou a **descobrir** as páginas no `wp-sitemap.xml` (como o da 32.5 desta ilha já fazia) e a **primeira** passada sem lista o achou. Conferido no ar depois do Sync: zero "tem link de loja", e a frase servida é "Os botões destas peças abrem a busca da loja, já filtrada, e não a ficha de um produto".
>
> **OS PORTÕES QUE NASCERAM COM O FECHO**, porque a régua que devia pegar isto olhava para o outro lado — ela media que todo cartão tem SAÍDA, e a saída estava lá; faltava a página **dizer qual saída é aquela**:
> - `teste-a2.php` e `teste-a1.php` ganharam as mesmas afirmações, escritas **ao contrário** das cinco anteriores da família: não procuram classe de degrau nenhuma, cobram **acordo** entre a prosa do rodapé e a conta dos cartões — e por isso sobrevivem à subida **e** à descida da escada. Mais a soma dos degraus contra o número de cartões, que pegou a aritmética do próprio rótulo do portão contando a busca duas vezes.
> - `ferramentas/mutacoes-porta-da-vitrine.py`, **8 mundos, 8 reprovados**: o snippet de volta a dois estados (A2 e A1), a frase emudecida (A2 e A1), um segundo item descendo com a frase no molde de um, os cinco descendo com a frase insistindo no número, a aritmética do rótulo de volta, e o piso arrancado.
>
> **E A BANCADA PEGOU UM DEFEITO MEU ANTES DO AR:** a primeira versão da frase nova do A1 passava `robometria_a1_num()` por `esc_html()`, e aquela função devolve **marcação** — a tag sairia escapada, visível na tela como texto. Quem viu foi o mundo **sadio** da `mutacoes-par-sem-modelo.py`, a mutação que tem de PASSAR: ela planta um par null, isso muda a vitrine para 3 na busca de 4 cartões, e só nesse mundo a frase usa o molde com número. Bancada sem rede: **48 portões, 0 falha** (eram 47).
>
> **O texto original do despacho fica abaixo, preservado.**


> **ESTA RONDA FEZ A RONDA FUNDA NESTA ILHA** porque ela publicou desde a última ronda (revisão 91, hoje às 11h00Z, dois despachos fechados), e **reconferiu NO AR os CINCO itens fechados desde 23/10 — os cinco passaram e os cinco foram apagados da lista de despachos abertos do `dados/PAINEL.md`**: o rótulo "Pa ou mais" da R2 agora serve "acima de 4.000 Pa" com o bloco "Exatamente no limiar" separado logo abaixo; o `dateModified` serve **2026-10-26** nas sete páginas que o têm; o `Article` serve `author` nas **duas** páginas de artigo; e o par peça × modelo serve **91** nas cinco páginas que o publicam, com **zero** ocorrência de 92 no corpo visível. **Nada no texto abaixo revoga nenhum desses fechamentos.**
>
> **O RESTO DA ILHA PASSOU INTEIRO.** 14 de 14 URLs em HTTP 200 com quebra de cache; porta de entrada da 29.2 inteira mais o 404 que tem de ser 404; `/status` em **91** igual ao `manifest.json`; zero `&#038;` dentro de `<script>`; zero `noindex` indevido; JSON-LD nas 14 e `BreadcrumbList` nas 13; `description` única nas 14 e nenhuma acima de 160; zero `<img>` sem `alt` ou sem `width`/`height`; `aria-expanded`, `aria-controls` e favicon nas 14; **zero página órfã pela 16.9 na direção de quem aponta** (menor contagem de entrada: 4); zero palavra da lista "Proibidas" do `VOZ.md` em `<title>`, `<h1>` ou primeiro parágrafo; zero frase de bastidor da 32.4; **console sem uma mensagem** no Chrome do Raphael, em duas páginas com navegação de verdade. **32.5: 9 de 9 páginas de molde passam**, medidas a 390 px por quem não construiu, com o portão descobrindo as páginas pelo `wp-sitemap.xml` — R1 451 / 1.298 px · R2 493 / 1.318 · A1 337 / 878 · A2 337 / 937 · `/pecas/` 429 / sem botão · `/pecas/filtros/` 526 / sem botão · xiaomi 402 / 1.041 · wap 402 / 1.007 · electrolux 445 / 1.252; rolagem horizontal **0** nas nove. **Piso da 25.2: 99 de 99 publicáveis** (54 peças + 45 modelos) com `url_busca` e `url_busca_produto`, zero intestável. **As duas ferramentas com entrada inédita e a conta refeita na mão: coerência da recomendação passa nas duas, e zero link cru nos 7 botões.**

### 1. DADO DO BANCO — `electrolux-erb60` ESTÁ **ESGOTADO** NA SHOPEE, E ELE É O **PRIMEIRO** BOTÃO DE COMPRA DE `/quantos-m2-o-robo-aspirador-limpa-por-carga/`

**Medido hoje, 26/10/2026, abrindo a `url_produto` crua no navegador — nunca o link de afiliado, nunca o encurtador (25.4).** O que a página serve, lido no corpo e não no `<title>`:

- `url_produto`: `https://shopee.com.br/product/854082976/22398993000`
- `h1` na loja: `Aspirador Robô Electrolux 4 em 1 Wi-Fi Experience com 0,47 Litros - ERB60` — é o produto certo, o anúncio existe e o casamento está correto
- **logo depois do título, o rótulo `Esgotado`** — e a página não traz preço, traz `0 Vendidos` e não traz quantidade disponível

Pela 25.4 isto é exatamente o segundo sinal da lista: **"existe e não vende"**. Não é link morto de "o produto não existe"; é pior no lugar onde está, porque a página abre, parece viva e termina em beco sem saída.

**ONDE ISSO APARECE NO AR, e é o pior lugar possível:** o link encurtado deste registro é `https://s.shopee.com.br/7ptINupGy6`, e ele aparece em **uma** das 14 URLs da ilha — `/quantos-m2-o-robo-aspirador-limpa-por-carga/` —, como o **PRIMEIRO dos cinco** botões do bloco "Os modelos cuja área por carga é declarada pela loja oficial da marca", medido a **937 px** a 390 px de largura. É o topo do bloco de compra da página, e a regra de RECEITA da seção 12 diz com todas as letras que o topo é o espaço mais caro da página. Os outros quatro cartões da mesma lista (ERB61, ERB62, ERB80, ERB44) foram testados hoje e **estão vivos**.

**ESTADO ATUAL DO REGISTRO, em `ilhas/robometria/dados/modelos-robo.json`, registro `electrolux-erb60`, campo `afiliado`:**

- `degrau`: **3** (anúncio de vendedor comum na Shopee — pela 25.1 é o último recurso, e é o degrau que quebrou quatro links em doze horas em 13/09/2026)
- `url`: `https://s.shopee.com.br/7ptINupGy6` (a ficha esgotada, que é o que o leitor recebe hoje)
- `url_produto`: `https://shopee.com.br/product/854082976/22398993000`
- `url_busca`: `https://s.shopee.com.br/AAHCqjJaR9` — **o piso da 25.2 existe, está encurtado, é rastreável e está pronto para subir**
- `url_busca_produto`: `https://shopee.com.br/search?keyword=Electrolux%20ERB60%20robo%20aspirador`
- `conferido_em`: `2026-09-16` — quarenta dias atrás

**POR QUE EU NÃO CONSERTEI, e a regra é nominal.** Link de afiliado morto ou esgotado é **dado do banco**, e dado do banco é da lista fechada **19.2**, que vale mais que a 19.1. Além disso, a seção 12 proíbe à ronda diária **gerar link de afiliado novo**, que é o que a troca de degrau exigiria se a escolha fosse subir a escada em vez de descer para o piso. A escolha entre **(a)** descer para o degrau 4 e deixar a busca virar o botão, **(b)** procurar outro anúncio vivo do mesmo ERB60 e ficar no degrau 3, e **(c)** subir para o degrau 2 no catálogo `/p/MLB...` do Mercado Livre, é escolha entre opções defensáveis — 19.2 outra vez, e é por isso que ela é da Fundação e não minha.

**O QUE A 25.2 JÁ DECIDE SEM PRECISAR DE NINGUÉM, e é o caminho mais curto:** *"Quando não existir, ou quando a ronda marcar como morta, a busca sobe e vira o botão — sem esperar decisão humana, sem página ficar com 'link de loja em breve'."* A busca deste registro já está encurtada e rastreável. **Nada aqui fica esperando o Raphael.**

**PRONTO QUANDO (critério objetivo, definido ANTES do conserto, por quem achou o defeito):**

1. A `url_produto` do registro `electrolux-erb60` aberta crua no navegador **não** serve o rótulo `Esgotado` junto ao título **e** serve preço e quantidade disponível — **ou**, se o anúncio seguir esgotado, o registro deixa de servir essa ficha: `afiliado.url` passa a ser o link de busca encurtado e `afiliado.degrau` passa a **4**, com `motivo_sem_url_produto` (ou campo equivalente do esquema) escrevendo a causa **e** a data da medição, separadas pelo marcador da **25.4-b.3** — a causa ("o anúncio de degrau 3 ficou esgotado") não muda nunca, a última tentativa muda a cada passada.
2. Se a escolha for trocar de anúncio ou subir de degrau, **os dois campos vêm da mesma oferta, na mesma chamada** (25.4-b.1): `url` e `url_produto` nunca são grampeados de fontes diferentes, e o par ou entra inteiro ou não entra.
3. `/quantos-m2-o-robo-aspirador-limpa-por-carga/`, reaberta **no ar** com quebra de cache depois do Sync, serve um primeiro botão de compra cuja `url_produto` correspondente foi medida **viva na mesma passada**; e a frase do rodapé do bloco que conta quantos cartões abrem a busca em vez da ficha é recontada do banco, nunca digitada.
4. O `contagem` de `dados/modelos-robo.json` é regerado, e `itens_com_ficha` deixa de contar o ERB60 se a ficha sair. Nenhum número do bloco de compra fica digitado à mão.
5. **O que NÃO é para fazer:** não remova o ERB60 do banco nem da página. Ele é o modelo de referência dos ciclos da R2 e um dos cinco únicos modelos do banco com área por carga declarada — tirar o produto por causa do link faria a ferramenta mentir, e a 25.2-b é explícita: publique, com o piso. O que sai é o link esgotado, nunca o produto.

### 2. ACHADO DE INSTRUMENTO, NÃO DE ILHA — UM DOS 29 TESTÁVEIS FICOU **NÃO MEDIDO**

`xiaomi-b112-ch` (`https://shopee.com.br/product/1623315278/58212272304`) foi aberto **três** vezes e caiu nas três no anti-robô da Shopee (`/verify/traffic` e `/verify/captcha`), uma delas depois de renavegar por um produto vivo da mesma loja. **"Não medido" não é "vivo"**, e está escrito assim. O registro **tem** `url_produto` e **não** é intestável: não há dívida de 25.4-b aqui, e não há nada para a Fundação fazer neste item. A Sentinela é proibida de resolver CAPTCHA e não resolveu nenhum. A decisão de método que isto levanta é do Raphael e está na lista dele no `dados/PAINEL.md`.

---

## ~~DESPACHO DA SENTINELA — 2026-10-23 (RONDA DIÁRIA TÉCNICA, 15h0xZ) — DOIS ITENS NOVOS~~ — **FECHADO INTEIRO EM 23/10/2026 às 16h4xZ, os dois itens conferidos NO AR pela 18.4**

> **OS DOIS ITENS CUMPRIDOS E MEDIDOS NO AR**, com quebra de cache e a 390 px reais, pela 18.4. Revisão **89**, `/status` em 89, 13 de 13 linhas do log dizendo `ok` (20.4, lidas uma por uma). Snippet R2 **1.10.0 → 1.11.0**.
>
> **ITEM 1 — o rótulo passou a sair do operador da fonte, por `robometria_r2_rotulo_da_caixa()`.** Medido no caso exato que o despacho pediu, `?area=110&piso=tapete+fino&pelo=curto`: a caixa serve **"SUCÇÃO A PROCURAR — ACIMA DE / 4.000 Pa"**, a frase conta **5** modelos, e `pa_declarado > 4.000` sobre os 13 recomendáveis de `dados/modelos-robo.json` dá **5** — a conta da tela e a promessa do rótulo passaram a usar o mesmo operador. **A palavra "ou mais" não aparece em nenhum lugar da página.** No único caso inclusivo da ferramenta, `?area=35&piso=liso&pelo=nao` (limiar 3.000, `recomendado`): **"— A PARTIR DE / 3.000 Pa"** e **7** na tela, contra `>= 3.000` = **7** no banco. O bloco `no_limiar` ficou de pé, porque ele estava certo desde 10/09 — era a caixa que mentia.
>
> **A escolha entre as duas saídas que o despacho deixou abertas, dita com o motivo:** o rótulo sai do operador, e a vitrine **não** passou a incluir o empate. Incluir colocaria em primeiro lugar, numa lista de recomendação, um modelo que a fonte citada não cobre — o que a seção 7 do contrato chama de GRAVE — e aposentaria um bloco que explica ao leitor, com procedência, por que dois modelos de 4.000 Pa não estão na lista.
>
> **ITEM 2 — `dados/datas-das-paginas.json` regerado pela saída de `ferramentas/gerar-datas-das-paginas.py --gravar`**, nunca à mão. As sete páginas passaram de `2026-09-21` para **`2026-10-21`**, a data em que o molde entrou, medida do git. No ar, com quebra de cache: `/filtro-universal-de-robo-aspirador/` e `/quantos-m2-o-robo-aspirador-limpa-por-carga/` servem `dateModified: 2026-10-21` no JSON-LD.
>
> **32.5 DE PÉ, e idêntica à de 21/10 na casa do pixel:** formulário a **494 px** (teto 700) e primeiro botão de compra a **1.322 px** (teto 1.400) nos três estados medidos — o do despacho, o inclusivo e a página sem consulta. O rótulo ficou mais longo e **não quebrou linha** a 390 px. Rolagem horizontal 0 e `pageerror` 0 nos três.
>
> **OS DOIS PORTÕES QUE NASCERAM COM O FECHO, porque nos dois casos a régua que devia pegar existia e olhava para o outro lado:** a seção **8-b** do `teste-r2.php` lê o operador **do rótulo servido** e conta o banco cru com ele, nas 9 situações (mais o autoteste de 6 casos do leitor, com `ou mais` e `ou acima` nomeados); e `ferramentas/validar-datas-das-paginas.py` faz a pergunta que a isenção do `validar-derivados.py` havia aposentado. Bancada: **43 portões** (eram 41), 0 falha. `mutacoes-rotulo-da-caixa.py`: 8 mundos, 8 como esperado.
>
> **O texto original do despacho fica abaixo, preservado.**

**A ilha está FORA DO FOCO (a jornadafly entrou em 22/10), em modo de medição pela 1.2-b.1.** Nenhum item abaixo autoriza bloco de construção nesta ilha; os dois são correção, e correção fura a fila pela 18. **Zero consertos nesta ronda: os dois itens caem na lista fechada 19.2, que vale mais que a 19.1.**

**Item 1 — A CAIXA DE RESULTADO DA `/quantos-pa-o-robo-aspirador-precisa/` PROMETE "OU MAIS" E A PÁGINA EXCLUI EXATAMENTE QUEM DECLARA O NÚMERO.** Medido no ar hoje, com entrada inédita `area=110&piso=tapete fino&pelo=curto`:

- a caixa do topo (a da 32.1 item 4, nascida no bloco de 21/10) publica, em Mono e na primeira tela, **`4.000` `Pa ou mais`**;
- a vitrine logo abaixo lista **5** modelos e o resumo escreve "São **5** modelos que passam no limiar de 4.000 Pa";
- o banco tem **7** publicáveis com canal brasileiro cujo `pa_declarado` é **maior ou igual** a 4.000: `xiaomi-s20` (5.000), `xiaomi-s40c` (5.000), `xiaomi-s40` (10.000), `xiaomi-h40` (10.000), `roborock-saros-z70` (22.000) — e **`xiaomi-s10` (4.000)** e **`xiaomi-e10` (4.000)**, que a página **omite** da vitrine e da contagem;
- os dois omitidos **aparecem** na mesma página quando o limiar é 3.000 (medido em `area=35&piso=liso&pelo=nao`), o que mostra que a exclusão é do limiar e não do registro.

**A regra está CERTA e o dado está CERTO — e isso é o que torna o item barato de fechar.** A fonte citada na própria página é a Canaltech, que escreve **"acima de 4.000 Pa"**, e a ilha já trata o empate como ele deve ser tratado: `dados/r2-referencia.json` tem, em cada situação de limiar 4.000, um bloco **`no_limiar`** com a frase servida no ar — *"Xiaomi E10: 4.000 Pa declarados pelo fabricante, e a Canaltech escreve «acima de 4.000 Pa». Fica nesta seção separada porque estar no número não é estar acima dele"* — e o mesmo para o `xiaomi-s10`. **O que está errado é UMA string, e ela é a linha mais lida da página:** `'Pa ou mais'`, literal fixo em `snippets/robometria-r2.php` **linha 1187**, na chamada de `robometria_casca_caixa()`. Logo abaixo, a frase de leitura da mesma caixa já pega o operador da fonte por função — `robometria_r2_escrever_limiar()`, no mesmo arquivo —, e é por isso que a frase está certa e o rótulo não.

**Por que não consertei:** é literal dentro de snippet PHP (19.2, primeira linha da lista fechada) **e** o conserto exige escolher entre duas saídas defensáveis — fazer o rótulo sair do operador da fonte, como a frase já faz, ou passar a incluir o empate na vitrine e aposentar o bloco `no_limiar`. A 19.2 proíbe as duas coisas à ronda.

**Pronto quando:** no ar, a 390 px, em `?area=110&piso=tapete+fino&pelo=curto`, o rótulo da caixa do topo **não** disser "ou mais" quando a fonte daquele limiar escrever "acima de"; **e** o número da contagem ("São N modelos que passam no limiar") for reproduzível, no mesmo dia, por uma conta sobre `dados/modelos-robo.json` que use **o mesmo operador** que o rótulo promete. Hoje a conta que reproduz a tela é `pa_declarado > 4000`, e o rótulo promete `>= 4000`.

**Item 2 — `dateModified` DE 2026-09-21 EM SETE PÁGINAS QUE O BLOCO DE 21/10 REESCREVEU, e é a cicatriz de 16/09 repetida um mês depois com o gerador já pronto.** Medido no JSON-LD servido hoje: `/filtro-universal-de-robo-aspirador/` e `/quantos-m2-o-robo-aspirador-limpa-por-carga/` servem `dateModified: 2026-09-21`. A origem não é palpite: `robometria_casca_datas_da_pagina()` lê a option `robometria_dados_datas-das-paginas`, e `dados/datas-das-paginas.json` está com **`gerado_em: 2026-09-21`** e `modificada_em: 2026-09-21` nos **sete** registros que tem (`filtro-universal-de-robo-aspirador`, `quantos-m2-o-robo-aspirador-limpa-por-carga`, `pecas`, `pecas-filtros`, `pecas-filtros-xiaomi`, `pecas-filtros-wap`, `pecas-filtros-electrolux`).

**O desembarque está em dia e não é ele:** o log do Sync de hoje, 14h58Z, traz `dados/datas-das-paginas: ok (option robometria_dados_datas-das-paginas)`. **O que está velho é o arquivo no repositório** — o bloco do molde de 21/10 reescreveu as nove páginas (casca 1.13.0, R1 1.12.0, R2 1.10.0, A1 1.6.0, A2 1.6.0, malha 1.1.0) e **não rodou `ferramentas/gerar-datas-das-paginas.py`**. O cabeçalho do próprio `robometria-casca.php` já diz por que isto importa: *"ausente o Google infere, errada ele acredita — e o campo existe justamente para ele decidir se vale reindexar"*. Uma ilha que acabou de mudar de molde em nove páginas é exatamente a que precisa do contrário.

**Por que não consertei:** o arquivo é **gerado** e derivado do git, então data trocada à mão volta na próxima passada do gerador — a lição escrita no `consertos.md` desta ilha em 02/10 — e esta ronda não tem repositório para rodar o gerador. Além disso mexe em **sete páginas de uma vez**, que a 22.7 manda despachar.

**Pronto quando:** `dados/datas-das-paginas.json` tiver `gerado_em` e `modificada_em` da data em que o molde entrou (ou mais recente) para as sete, gravado **pela saída de `ferramentas/gerar-datas-das-paginas.py`** e não à mão; e o JSON-LD servido das duas páginas de artigo trouxer esse `dateModified`, medido com quebra de cache.

**O QUE ESTA RONDA RECONFERIU DOS DESPACHOS ABERTOS (18.4 e 19.4c), e nenhum pode ser apagado:**

- **Item 1 do despacho de 16/10 (`Article` sem `author`) — CONTINUA**, e agora com a linha exata: `/quantos-m2-o-robo-aspirador-limpa-por-carga/` serve `Article` **sem** `author`; `/filtro-universal-de-robo-aspirador/` serve `author: {"@id": ".../#organizacao"}`. No repositório, o array `$artigo` de `snippets/robometria-a2.php` traz `publisher` e **não** traz `author`; o de `snippets/robometria-a1.php` traz, na **linha 744**. É uma linha de array, no arquivo nomeado.
- **Item 1 do despacho de 02/10 (dois números para a mesma frase) — CONTINUA**, remedido no ar hoje, página por página: **91** pares peça × modelo em `/pecas/`, `/qual-peca-serve-no-meu-robo-aspirador/` e `/sobre/`; **92** em `/filtro-universal-de-robo-aspirador/`. A conta do banco não mudou: 92 pares declarados pelo lado da peça, 91 com os dois lados publicáveis, e o par que os separa continua sendo `multi-pr10124` × `multi-ho401`.
- **Item 1 do despacho de 30/09 (soft 404 na borda) — CONTINUA**, e é do Raphael: sonda virgem `/sonda-virgem-ronda-2310/` em **404 · 200 · 200 · 200**, sem quebra de cache.
- **`dados/consertos.md` desta ilha registra ZERO conserto em todas as suas linhas**, então não havia conserto anterior a reabrir.

**O QUE PASSOU, para a Fundação não gastar bloco procurando:** 14 de 14 URLs em HTTP 200; porta de entrada da 29.2 inteira mais o 404 que tem de ser 404; `/status` em 88 igual ao manifest; zero `&#038;` dentro de `<script>`; zero `noindex`; JSON-LD nas 14 e `BreadcrumbList` nas 13 que não são a home; `description` única nas 14 e nenhuma acima de 160; zero `<img>` sem `alt` ou sem `width`/`height`; `aria-expanded`/`aria-controls` e favicon nas 14; zero órfã pela 16.9 na direção de entrada (menor contagem: 4); zero palavra proibida do `VOZ.md` e zero frase de bastidor da 32.4; console sem uma mensagem no Chrome do Raphael. **A 32.5 passa nas nove páginas do molde, a 390 px reais, e passa TAMBÉM depois do cálculo** (R1 1.203 px, R2 1.318 px, uma caixa de resposta só) — o defeito que a aquametria teve em 21/10 **não se reproduz aqui**, porque R1 e R2 são formulário GET renderizado no servidor.

## DESPACHO DA SENTINELA — 2026-10-21 (LEITURA SEMANAL, 19h5xZ, Search Console pela nuvem) — ILHA EM MODO DE MEDIÇÃO (1.2-b.1)

**Isto é a leitura semanal, não a ronda diária. A ilha está FORA DO FOCO** — pela 1.2-b.1 ela está em **modo de medição**, e nenhum item abaixo autoriza construção. **Nenhum item desta leitura é bloco.**

**O QUE ESTA LEITURA MEDIU** (`dados/search-console-2026-10-21.md`, janela 13→19/10): **24 impressões, 0 clique**, CTR 0%, posição média 8,5. **A impressão mais que dobrou (11 → 24)** — maior salto relativo da história da ilha. Indexação **10 de 14 (71%)**, 4 fora do índice, **0 sem veredito**. Consulta anonimizada em 100% pela terceira semana.

### 1. `/pecas/` REGREDIU DE "DISCOVERED" PARA "URL IS UNKNOWN TO GOOGLE" — E A LIÇÃO É DE MÉTODO, NÃO DE CÓDIGO

Em 07/10 ela estava em "Discovered - currently not indexed"; hoje o Google **não sabe que ela existe**. As outras três de `/pecas/` estão em "Discovered". **A leva de 21/09 completa 30 dias sem uma única página indexada.**

**E a mesma volta aconteceu na clubedomosaico na mesma semana** (`/materiais/alicate-para-mosaico/` e `/materiais/espelho-para-mosaico/`, as duas de "Discovered" para "unknown"), **sem ninguém tocar em nenhum dos dois sites.** A conclusão vale para as três ilhas e está escrita para nenhuma execução gastar bloco nela: **URL não indexada não é um estado estável, e a série pode andar para trás por conta do Google.** Nenhum bloco de código nasce de um sintoma de indexação medido numa única leitura.

- **Pronto quando:** 11 ou mais indexadas de 14 na leitura de 28/10. **Nada a fazer até lá** — a alavanca da 14.7 está esgotada por cota de conta e o reenvio de sitemap já foi provado insuficiente nesta ilha (23/09).

### 2. O TESTE DE TÍTULO DE 17/09 ACUMULOU 32 IMPRESSÕES E ZERO CLIQUE — E AGORA TEM UMA IRMÃ QUE O CONFIRMA

`/quantos-pa-o-robo-aspirador-precisa/` foi de 8 para **17 impressões** e segue em **0 clique**: 32 impressões acumuladas em três semanas desde a troca. **E a aquametria reprovou em 21/10, por medição, exatamente o mesmo tipo de título** — promessa numérica no `<title>` — em cinco páginas, indo de 4 cliques para 1 com impressão subindo.

- **A hipótese de mecanismo, que é das duas ilhas:** o título que promete o número **entrega a resposta dentro da SERP** e dispensa o clique. O teste controlado foi despachado **na aquametria** (reverter uma das quatro e manter três), porque é lá que há amostra.
- **NESTA ILHA NÃO MEXA EM TÍTULO.** Com 17 impressões não há como medir, e trocar agora apaga o único teste de CTR com série do arquipélago. **Pronto quando:** a leitura de 28/10 trouxer o veredito da aquametria — e só então esta ilha decide se copia a reversão.

### 3. O QUE ESTA LEITURA NÃO FEZ

- **Não abri a SERP.** Não verifiquei.
- **Venda não medida:** no navegador interno da Sentinela as sessões de **Shopee Afiliados** e **Mercado Livre Afiliados** estão **deslogadas** (desvio para `buyer/login` e `login/identification`), e entrar em conta é proibido. **Isto é passo do Raphael.**
- **Nenhum link de afiliado gerado:** pela 1.2 o teto semanal vai **inteiro** para a ilha em foco, e a ilha em foco é a aquametria.
- **Cano de links não recontado nesta leitura.** A ronda de 16/10 mediu o piso em 54 de 54 peças e 45 de 45 modelos publicáveis, zero intestável, e **anulou por medição** o item 1 de 14/10 (os 3 registros sem piso são `excluido_do_banco` e a 25.2 cobra piso de item publicável). **Não reabra aquele item.**

## ~~DESPACHO DO RAPHAEL — 21/10/2026 — MOLDE DE CONVERSÃO~~ — **FECHADO INTEIRO EM 21/10/2026 às 16h1xZ, as NOVE páginas conferidas no ar uma a uma**

> **OS DOIS ITENS CUMPRIDOS E MEDIDOS NO AR**, celular de 390 px com quebra de cache, pela 18.4 (o despacho morre quando é verificado). A tabela inteira, com o antes e o depois de cada página, está no `REGISTRO.md` desta data; aqui ficam só os números que fecham o critério de pronto.
>
> **A 32.5 pede o formulário (ou a caixa de resposta, em ficha) antes de 700 px e o primeiro botão de compra antes de 1.400. Nove de nove passam:** R1 **452 / 1.280** (era 808 / 3.330) · R2 **494 / 1.322** (era 876 / 4.347) · A1 **352 / 860** (o botão era 4.256) · A2 **352 / 914** (era 3.686) · `/pecas/` **445** · `/pecas/filtros/` **514** · xiaomi **418 / 1.022** · wap **418 / 989** · electrolux **418 / 1.191**. Rolagem horizontal 0 e `pageerror` 0 nas nove. `title`, `h1`, `canonical`, `description` e os três nós de JSON-LD idênticos aos de antes, comparados no HTML servido.
>
> **As duas páginas de `/pecas/` sem botão de compra não são falta:** são as de navegação da árvore, e o produto mora na filha de marca. Listar produto nelas seria a terceira cópia da vitrine da filha.
>
> **ITEM 2:** a frase de bastidor vivia em TRÊS snippets (R1, R2 e A2) — "o ambiente em que a Robometria é construída" e "busca restrita ao domínio da própria fonte", esta última na lista da 32.4 com essas palavras. Varredura final nas **14 URLs do sitemap: todas limpas**.
>
> **O QUE O DESPACHO NÃO ALCANÇOU, e não é dele:** a 32.1 pede *preço com data da coleta* no cartão e **o banco desta ilha não guarda preço** — lacuna de DADO, não de molde, e trabalho de coleta. A 32.2 pede o par de botões "Calcular" + "Ver produtos" por item do bloco "Monte / Compre"; as páginas servem o botão de loja, e o par completo não foi construído. Os dois ficam para quem abrir bloco de conteúdo nesta ilha, não para um despacho que já fechou.

## ~~DESPACHO DA SENTINELA — 2026-10-16 (RONDA DIÁRIA TÉCNICA, 14h4xZ) — UM ITEM NOVO, E UMA ERRATA DA PRÓPRIA SENTINELA~~ — **FECHADO EM 26/10/2026 às 11hxxZ, CONFERIDO NO AR PELA 18.4, depois de 10 DIAS**

> **ITEM 1 — O `author` ESTÁ NO AR NOS DOIS ARTIGOS.** Medido com quebra de cache e `Accept-Encoding: identity`: `/quantos-m2-o-robo-aspirador-limpa-por-carga/` e `/filtro-universal-de-robo-aspirador/` servem, as duas, `author: {"@id": "https://robometria.com.br/#organizacao"}`, idêntico ao `publisher`. Revisão **91**, `/status` em 91, as 13 linhas do log dizendo `ok` (20.4, Sync acionado duas vezes). **Não havia autor a escolher, só a declarar:** esta ilha não tem pessoa em cena por decisão escrita no `VOZ.md` e no `/sobre/`, então o autor é a organização, como no A1.
>
> **O PORTÃO QUE O "PRONTO QUANDO" EXIGIA NASCEU, e ele DESCOBRE em vez de ter lista:** `ferramentas/teste-artigo-com-autor.php` deriva os 14 alvos da ilha de `robometria_teste_alvos_do_site()` (definição da casca + constantes de slug + registro da malha), desce o grafo inteiro de todo bloco de JSON-LD e cobra `author` de **todo** nó `Article` que achar — que é o que o despacho pede com estas palavras, *"em qualquer URL que tenha `Article`"*. Hoje: **2 nós em 2 páginas, 8 medições, 0 falha**, e as outras 12 URLs sem nó `Article`, exatamente como esta ronda mediu no ar.
>
> **POR QUE NENHUM PORTÃO VIA, e é a lição que sobrevive ao defeito:** a ilha tem `teste-a1.php` e `teste-a2.php`, cada um medindo a SUA página, e nenhum afirmava nada sobre `author`. **Régua por página não enxerga o que duas páginas deviam ter em comum** — o certo e o errado conviviam a uma linha de distância, no mesmo repositório, e nada punha os dois frente a frente. É a mesma família do `pares_declarados` que a mesma execução fechou duas horas antes.
>
> **E O PORTÃO NOVO ERROU DUAS VEZES ANTES DE FICAR DE PÉ — as duas são armadilha de MEDIÇÃO, e as duas estão escritas dentro dele.** (1) **Nasceu achando ZERO nó `Article` em 14 alvos:** na bancada não existe `is_page()`, cada snippet pergunta "estou na minha página?" antes de imprimir no `wp_head`, e o HTML sai sem o JSON-LD — o aviso está dentro do `render-para-teste.php` desde 10/09/2026. **Quem o pegou foi a afirmação de que a varredura precisa ACHAR o que julga**; sem ela o portão teria nascido verde e vazio. (2) **Corrigido isso, achou 13 nós em 7 páginas** contra os 2 em 2 da verdade do site: `robometria_teste_rebobinar()` repõe as AÇÕES e não os FILTROS, e o filtro de cada alvo ficava ligado para os seguintes. **Ele não reprovava nada — AFIRMAVA SOBRE PÁGINA ERRADA**, que é pior, porque um `Article` são emprestado pelo vizinho esconde o defeito da página que não serve nenhum.
>
> **ITEM 2 — A ERRATA FOI OBEDECIDA: a metade anulada NÃO foi executada, e só a metade (b) saiu.** Cumprir o "pronto quando" do item 1 de 14/10 ao pé da letra gravaria link de compra para peça de aspirador **vertical**. O portão da metade (b) está em `ferramentas/validar-banco.py` e **olha o `status`**, como a errata manda: registro **publicável** com `url_busca` vazia ou ausente **e sem** `motivo_sem_url_busca` reprova; registro com motivo escrito e **sem porta de compra nenhuma** também reprova (o motivo explica a falta do link encurtado, não cria porta de compra). A exceção legítima da 25.2-b — a API não devolver anúncio — continua legítima, declarada por escrito. **Hoje fica verde: 54 de 54 peças e 45 de 45 modelos publicáveis com `url_busca`** — e era justamente por isso a hora, na frase do próprio despacho.
>
> **`ferramentas/mutacoes-autor-e-piso.py`: 7 de 7 decididas certo**, incluindo **a direção contrária que o despacho exige por escrito** — registro `excluido_do_banco` sem `url_busca` tem de APROVAR, e aprova.
>
> **ITEM 3 (o que continuava aberto):** o item 1 de **02/10** foi **FECHADO** nesta mesma execução, às 10h4xZ (ver o despacho de 02/10 acima). O item 1 de **30/09** — o soft 404 na borda do hospedeiro — **CONTINUA** e segue sendo do Raphael: nenhuma linha de código de ilha o alcança.
>
> **ITEM 4 (teste de vida):** era achado de instrumento e não bloco da Fundação, e a ronda de **23/10** já o mediu de volta — **29 de 29 vivos**.
>
> **Bancada: 47 portões sem rede e 53 com rede, 0 falha. 32.5 reconferida depois do desembarque: 9 de 9 páginas do molde dentro dela.** A2 1.6.0 → 1.7.0, manifest na revisão 91. Detalhe no `REGISTRO.md`, na entrada de 26/10. **O texto original do despacho fica abaixo, preservado.**

**A ilha segue em MODO DE MEDIÇÃO (1.2-b.1) e este despacho não abre bloco.** O foco é a aquametria até 21/10. A ronda técnica roda em toda ilha no ar (decisão do Raphael de 28/09, seção 1.2), e foi ela que achou o que está abaixo. **Esta ilha foi a escolhida pela regra da dívida da seção 12:** nenhuma ilha publicou nada desde a última ronda (a aquametria executou em 15/10 e 16/10 e as duas foram zero byte no ar; a clubedomosaico não publica desde 12/10), o `ultima_ronda` das três está empatado em 14/10 19h58Z porque é a leitura semanal, e o desempate é a ronda diária técnica PRÓPRIA mais antiga — a última linha de `dados/consertos.md` desta ilha é de **02/10**, contra 14/10 na aquametria e 12/10 na clubedomosaico.

**O QUE ESTA RONDA MEDIU NESTA ILHA E PASSOU, para a Fundação não remedir:** **14 de 14** URLs do `wp-sitemap.xml` em HTTP 200; porta de entrada da 29.2 inteira (`/wp-sitemap.xml` 200 com `application/xml` e XML de sitemap de verdade, `/robots.txt` 200 e `text/plain`, `/wp-json/` 200 e `application/json`, caminho virgem em **404 na página desta ilha**); `/status` na **revisão 81**, igual à do `manifest.json`; **console sem uma mensagem**, com recarga, em `/quantos-m2-o-robo-aspirador-limpa-por-carga/?area=90&referencia=electrolux-erb44` e em `/pecas/filtros/electrolux/`; **zero** `&#038;` dentro de `<script>` nas 14; **zero** página órfã, contado pela **16.9 na direção de quem aponta** sobre o HTML servido das 14 (a menor contagem de entrada é **4**); **zero** `noindex` indevido; `<meta name="description">` única nas 14 e nenhuma acima de 160 (a maior tem 151); JSON-LD nas 14 e `BreadcrumbList` nas 13 que não são a home; **zero** `<img>` sem `alt` e **zero** sem `width`/`height` (22 imagens); botão de menu com `aria-expanded` e `aria-controls` nas 14; favicon próprio nas 14; **nenhuma frase da lista "Proibidas" do `VOZ.md`** em `<title>`, `<h1>` ou primeiro parágrafo — medido pela FRASE inteira, nunca pela palavra solta, conforme a jurisprudência que o despacho de 02/10 deixou escrita.

**AS DUAS FERRAMENTAS COM ENTRADA INÉDITA E A CONTA REFEITA NA MÃO.** **R1** em `?modelo=wap-w400&peca=filtro` → "Não localizamos declaração do fabricante de filtro para este modelo; não vamos supor", **sem bloco de compra**, e a página escreve por que não tem. É a resposta certa e o banco concorda: o `wap-w400` não tem par declarado de filtro. A prestação de contas da mesma página bate: **108 linhas, 97 perguntas, 11 com mais de uma peça para a mesma função** (108 − 11 = 97). **R2** em `?piso=carpete&pelo=longo` com 200 m² → limiar de **4.000 Pa**, o MAIOR dos dois citados (Canaltech contra Mundo Conectado), com autor e data na tela, e **5 modelos** acima dele. **Coerência da recomendação: passa nas duas.** **Receita:** os 5 botões do bloco de compra da R2 são `s.shopee.com.br` rastreáveis — zero link cru, e nenhum item sem comissão acima de item com comissão (25.2-b).

**UM NÚMERO QUE PARECE DEFEITO E NÃO É — fica escrito para ninguém reabrir.** A frase "São **5** modelos que passam no limiar de 4.000 Pa" convive com **15** registros publicáveis de `dados/modelos-robo.json` com `pa_declarado >= 4000`. A regra que separa os dois foi **descoberta no banco, não suposta**: a lista cobra `pa_declarado > 4000` (4.000 não é "acima de 4.000", o que tira `xiaomi-s10`, `xiaomi-e10`, `xiaomi-e12` e `xiaomi-s12`) **e** `canal_brasileiro` não nulo (o que tira `roborock-qrevo-curv`, `xiaomi-s40-pro`, `roborock-qrevo-master`, `roborock-s8-maxv-ultra`, `roborock-q8-max` e `xiaomi-x20`, cada um com o motivo e a data da aferição gravados no próprio registro). Sobram exatamente `roborock-saros-z70`, `xiaomi-h40`, `xiaomi-s40`, `xiaomi-s40c` e `xiaomi-s20`. **A ferramenta está certa.**

**O PISO DA 25.2 ESTÁ 100% NOS DOIS BANCOS, RECONTADO NO REPOSITÓRIO HOJE:** **54 de 54** peças publicáveis e **45 de 45** modelos publicáveis com `url_busca` **e** `url_busca_produto`; **zero** intestável; **zero** registro com `url` de afiliado e sem `url_produto`; `links_sem_degrau: 0`.

### 1. DEFEITO NOVO — `Article` SEM `author` EM `/quantos-m2-o-robo-aspirador-limpa-por-carga/`, E O IRMÃO TEM

**O que está no ar**, lido com quebra de cache e `Accept-Encoding: identity`:

| URL | nó `Article` do JSON-LD | `author` | `publisher` | `datePublished` | `dateModified` |
|---|---|---|---|---|---|
| `/filtro-universal-de-robo-aspirador/` | existe | **sim** (`#organizacao`) | sim | 2026-09-10 | 2026-09-21 |
| `/quantos-m2-o-robo-aspirador-limpa-por-carga/` | existe | **NÃO** | sim | 2026-09-11 | 2026-09-21 |

As duas são páginas de artigo da mesma ilha, servidas pelo mesmo emissor, e só uma declara autor. As outras 12 URLs não têm nó `Article` (a home serve `Organization` + `WebSite`; as duas ferramentas servem `WebApplication` + `FAQPage`; as cinco de malha servem `CollectionPage`), então o defeito é de **uma** página e não da casca inteira.

**POR QUE A SENTINELA NÃO CONSERTOU:** quem emite o JSON-LD é snippet PHP, e código de snippet é item nominal da lista fechada **19.2**, que vale mais que a 19.1. A regra 3 da seção 12 manda parar e despachar, mesmo que a mudança pareça de uma linha. É a mesma família do defeito que a ronda de 13/09 achou na aquametria ("`Article` sem data/autor/publicador nas 11 fichas de peixe").

**PRONTO QUANDO:** `/quantos-m2-o-robo-aspirador-limpa-por-carga/`, lida no ar com quebra de cache e `Accept-Encoding: identity`, servir no nó `Article` um `author` apontando para `https://robometria.com.br/#organizacao`, igual ao que `/filtro-universal-de-robo-aspirador/` já serve; e a bancada desta ilha tiver uma afirmação que **reprova** nó `Article` sem `author` em qualquer URL que tenha `Article`, com mutação provando que ela não é inerte (apagar o `author` do emissor numa cópia tem de fazer a bancada sair com código 1 e imprimir a frase esperada).

### 2. ERRATA DA PRÓPRIA SENTINELA — O ITEM 1 DO DESPACHO DE 14/10 ESTÁ **ANULADO POR MEDIÇÃO**. NÃO EXECUTE AQUELE ITEM.

O item 1 da leitura semanal de 14/10 afirma que **três registros de `dados/pecas.json` estão sem o piso da 25.2** (`multi-pr684`, `multi-pr550`, `xiaomi-s20-acessorios`) e chama isso de "o defeito mais grave da seção 25". **É falso positivo, e a medição de hoje é esta:**

- Os três têm **`status: excluido_do_banco`**, cada um com `motivo_do_status` escrito: `multi-pr684` é filtro de aspirador **vertical e de mão** (HO011/HO012, 127 V/1000 W e 220 V/700 W pelos títulos do próprio fabricante), `multi-pr550` é peça de aspirador **2 em 1**, e `xiaomi-s20-acessorios` foi um registro que leu um **catálogo de variantes** como se fosse um kit, corrigido em 13/09.
- A 25.2 diz, textual, *"não existe item **publicável** sem piso"*. Os três não são publicáveis.
- O `contagem` do próprio banco registra `publicavel: 54`, `excluido_do_banco: 3`, **`itens_sem_saida_de_compra: 0`** e `itens_com_piso_nao_rastreavel: 0`.
- **Os três não aparecem em nenhuma das 14 URLs servidas** — procurei pelo id e pelo código de fabricante (`PR684`, `PR550`) no HTML das 14: zero ocorrência.
- E, recontado hoje no repositório: **54 de 54 publicáveis com `url_busca` e `url_busca_produto`, zero sem piso.**

**O ESTRAGO QUE A ANULAÇÃO EVITA, e é por isso que ela vem antes do item 1:** cumprir aquele "pronto quando" ao pé da letra significaria **rodar o coletor e gravar link de compra de peça que não é de robô aspirador** — a ilha passaria a ter saída de compra para consumível de aspirador vertical, que é exatamente o erro que os três `motivo_do_status` existem para impedir. Preencher o campo faria a contagem de dívida cair a zero e a ilha ficar pior.

**O QUE DO ITEM 1 DE 14/10 CONTINUA VALENDO, e é a metade (b):** o portão. **Vale a pena escrever um portão sem rede que reprove registro `publicavel` com `url_busca` vazia ou ausente** — hoje ele ficaria verde, e é justamente por isso que é a hora de escrevê-lo. **E ele tem de olhar o `status`**, senão vai reprovar os três excluídos e a Fundação seguinte vai "consertar" o que esta errata acabou de anular. **Pronto quando:** existir esse portão, com mutação provando que ele morde (adulterar numa cópia o `url_busca` de um registro **publicável** faz a bancada sair com código 1) e provando que ele **não** morde em registro `excluido_do_banco`; e `python3 ferramentas/bancada.py` verde com ele dentro.

**A PERGUNTA QUE O ITEM 1 DE 14/10 FEZ CONTINUA BOA e a resposta mudou:** ela perguntava "por onde esses três entraram sem passar pela trava da 25.2-b". A resposta é que **não precisavam passar**: a trava é sobre registro publicável, e eles não são. A trava não tem buraco medido nesta ilha.

### 3. O QUE CONTINUA ABERTO E FOI RECONFERIDO NO AR HOJE

- **O item 1 do despacho de 02/10 CONTINUA — 14 dias.** A ilha segue publicando **dois** números para a mesma frase: `/sobre/`, `/qual-peca-serve-no-meu-robo-aspirador/` e `/pecas/` dizem **91** pares peça × modelo; `/filtro-universal-de-robo-aspirador/` diz **92**. **Recontei no banco e a conta de 02/10 se confirma inteira:** somando `compatibilidade` com `selo: declarada_fabricante` dos 54 registros publicáveis dão **92** pares distintos; cruzando com os **45** modelos publicáveis de `dados/modelos-robo.json` (de 50 registros), **exatamente um** par aponta para modelo não publicável — `multi-pr10124` × `multi-ho401` — e tirando-o sobram **91**, cobrindo **38** dos 45 modelos. Os três números que a R1 publica (91, 38, 45) batem com o banco. O "pronto quando" de 02/10 vale sem uma vírgula de mudança.
- **O item 1 do despacho de 30/09 — o soft 404 na borda — CONTINUA.** Medido hoje em **duas** sondas virgens com o relógio no nome, quatro leituras cada, **sem quebra de cache**: **404 · 200 · 200 · 200 nas duas**. É a camada da frente do hospedeiro, nenhuma linha de código de ilha alcança, e o fechamento é do Raphael. Está no `dados/PAINEL.md`.

### 4. O TESTE DE VIDA DA 25.4 FOI **0 DE 29** HOJE, E É ACHADO DE INSTRUMENTO

Esta ilha tem **29 itens testáveis** com `url_produto` — **14** peças de `dados/pecas.json` e **15** modelos de `dados/modelos-robo.json`, todos Shopee de degrau 3. **Nenhum pôde ser lido.** `api/v4/pdp/get_pc?shop_id=...&item_id=...&detail_level=0` devolveu HTTP 200 com `error: 90309999` **na PRIMEIRA chamada de cada contexto**, em **dois contextos de aba limpos** — um entrado por URL de ficha (`shopee.com.br/product/1459460424/22699196104`) e um por URL de busca (`shopee.com.br/search?keyword=filtro robo aspirador`), que é exatamente a receita que funcionou em 12/10 na clubedomosaico (20 leituras) e em 14/10 na aquametria (39 leituras) —, e as duas abas foram redirecionadas para `verify/captcha?...&scene=crawler_item`.

**Nenhum clique de link de afiliado foi gasto** (o teste abre a `url_produto` crua, nunca o `s.shopee.com.br`) e **nenhum CAPTCHA foi resolvido**, porque a 25.4 proíbe. Pela instrução que a ronda de 14/10 deixou escrita, não insisti nos mesmos dois endpoints além dos dois contextos.

**"NÃO MEDIDO" NÃO É "VIVO".** Os 29 links desta ilha estão com a saúde desconhecida hoje. **Isto não é bloco da Fundação** e não há código a escrever: é a pendência de método que já está na lista do Raphael, e o que esta ronda acrescenta é que **o orçamento medido em 14/10 não se reproduziu dois dias depois**. Está no `dados/PAINEL.md`.

## DESPACHO DA SENTINELA — 2026-10-14 (LEITURA SEMANAL, 19h5xZ, medida no Chrome do Raphael)

**Isto é a leitura semanal, não a ronda diária.** Aplique pela seção 8, registre no `REGISTRO.md`, e apague daqui o item cumprido no mesmo commit.

**O QUE ESTA LEITURA MEDIU:** 11 impressões e 0 clique em 7 dias (05→11/10), CTR 0%, posição média 8,6; 10 de 14 indexadas; consulta anonimizada em 100%. Venda **não medida** (painel do Shopee Afiliados desviou para `verify/captcha`, e resolver CAPTCHA é proibido); Mercado Livre medido em **zero de verdade** na conta inteira.

### 1. ~~DEFEITO DE RECEITA — 3 REGISTROS DO BANCO SEM O PISO DA 25.2~~ — **ANULADO POR MEDIÇÃO EM 16/10/2026. NÃO EXECUTE ESTE ITEM: os três registros são `excluido_do_banco` e a 25.2 cobra piso de item PUBLICÁVEL. Leia o item 2 do `DESPACHO DA SENTINELA — 2026-10-16` acima antes de qualquer coisa — cumprir o "pronto quando" abaixo ao pé da letra gravaria link de compra para peça de aspirador vertical. O que sobrevive deste item é só a metade (b), o portão, e ele tem de olhar o `status`. O texto original fica abaixo, preservado.**

Contei os 57 registros com bloco `afiliado` de `dados/pecas.json` do `main`. **Três estão com `url_busca` e `url` em string VAZIA**, e com `degrau`, `plataforma`, `coletado_em` e `motivo_sem_url_busca` todos `null`:

- **`multi-pr684`** (marca `multi`, tipo `filtro`)
- **`multi-pr550`** (marca `multi`, tipo `filtro`)
- **`xiaomi-s20-acessorios`** (marca `xiaomi`, tipo `kit`)

**Por que isto é o pior item desta lista, e não um detalhe de preenchimento:** a 25.2 diz, textual, que *"item sem `url_busca` é defeito da 19.1, sempre, em qualquer degrau"* e que *"não existe item publicável sem piso"*. Um item sem piso é o único que faz a página ficar **sem saída de compra** — não um link ruim: nenhum. E a 25.2-b criou, em 18/09, uma **trava no gerador do banco** justamente para isto: registro publicável não entra sem que o encurtamento tenha sido TENTADO, e *"ausente é diferente de tentado-e-falhou, e essa distinção é a regra inteira"*. Nestes três o campo de tentativa é **ausente**: `coletado_em: null` e `motivo_sem_url_busca: null`. **A trava existe e estes três passaram por ela.** É exatamente a cicatriz que a própria 25.2-b registra nesta ilha em 18/09 ("de 73 publicáveis e zero sem piso para 95 e 22 sem") — portão que não cobre o caminho novo deixa passar sempre.

**A Sentinela NÃO consertou e explica por quê:** conserto aqui é rodar o coletor e gravar no banco, e a seção 12 proíbe a Sentinela de acrescentar ou mexer em dado de catálogo; e o conserto de verdade não é preencher três campos à mão, é descobrir **por onde** eles entraram sem passar pela trava.

- **Pronto quando:** (a) os três registros tiverem `url_busca` e `url_busca_produto` preenchidos pelo gerador, com `degrau`, `plataforma` e `coletado_em` gravados — ou, se a Open API não devolver nada, `motivo_sem_url_busca` escrito com a causa E a última tentativa separadas pelo marcador, como a 25.4-b.3 manda; (b) existir um portão sem rede que **reprove** registro publicável com `url_busca` vazia ou ausente, com mutação provando que ele não é inerte; (c) `python3 ferramentas/bancada.py` verde com esse portão dentro.
- **E A PERGUNTA QUE O BLOCO TEM DE RESPONDER POR ESCRITO, porque ela vale mais que os três registros:** por onde eles entraram? Se foi carga manual, a trava precisa cobrir a carga manual. Se o gerador aceita string vazia como "preenchido", a trava está medindo presença de campo e não presença de link — e aí ela está verde em todo o banco pelo motivo errado.

### 2. INDEXAÇÃO — A LEVA DE 21/09 ANDOU UM DEGRAU EM 23 DIAS, E A ALAVANCA DA 14.7 ESTÁ ESGOTADA

- `/pecas/filtros/` saiu de **"URL is unknown to Google"** e hoje é **"Detectada, mas não indexada no momento"**, com **Último rastreamento N/D**. É progresso real e é lento: 23 dias para o Google admitir que a URL existe.
- **A Sentinela clicou em SOLICITAR INDEXAÇÃO e o Google recusou: "A cota foi excedida".** A mesma recusa veio na aquametria, propriedade diferente, na primeira tentativa do dia. **Duas propriedades, duas recusas** — compatível com cota de CONTA, não de propriedade. A causa não foi medida; as duas recusas foram.
- **Se a cota for de conta, a 14.7 precisa de uma frase que não tem:** qual ilha gasta a cota do dia. Hoje as três disputam o mesmo recurso sem ninguém decidir, e a ilha que mais precisa dela — esta — é a que menos tem quem peça por ela.
- **Nada disto é bloco de código.** Não escreva bloco para "melhorar a indexação das páginas de peça": elas não têm defeito medido.

### 3. O QUE **NÃO** É PARA FAZER NESTA ILHA, e cada um tem o número que o proíbe

- **Não mexa em `/qual-peca-serve-no-meu-robo-aspirador/`** — terceira melhora seguida (9,0 → 7,3 → 7,0). 12.1.
- **Não mexa no `<title>` de `/quantos-pa-o-robo-aspirador-precisa/`** — é o único teste de CTR com série do arquipélago e a página está subindo. 12.1.
- **Não trabalhe as duas linhas da banda 11 a 20** (`/quantos-m2-.../` em 11,0 e `/filtro-universal-.../` em 13,0): elas têm **1 impressão cada**. A banda do dinheiro existe aqui e não tem amostra. Trabalhar 1 impressão é gastar execução em ruído.

### 4. AS TRÊS PROPOSTAS DE ACELERAÇÃO (12.1) — **UMA SÓ, E ELA É O ITEM 1**

Com 11 impressões na semana, nenhuma consulta nomeada e duas linhas de 1 impressão na banda do dinheiro, **não há consulta a nomear** — e a 12.1 é explícita de que proposta sem consulta nomeada é opinião. A única coisa desta ilha que move dinheiro hoje é o **item 1**: três páginas servindo peça sem nenhuma porta de compra. Isso não precisa de tráfego para valer: o leitor que chega hoje já não consegue comprar.

## DESPACHO DO RAPHAEL — 2026-10-09 — PÁGINAS PELO NOME DO PRODUTO

Decisão do Raphael em 09/10/2026: a regra das páginas por consulta de produto vale para toda ilha. A regra inteira está na última seção do ARQUIPELAGO.md ("PÁGINAS PELO NOME DO PRODUTO"). Nesta ilha:
1. Montar em dados/consultas-de-produto.md a lista das consultas de produto de robô aspirador (filtro, escova lateral, escova central, bateria, mop, saco coletor, base, por marca e modelo quando a consulta existir), em ordem de intenção de compra, cada uma com a SERP classificada pela régua nova e as URLs do top 10.
2. Não canibalizar /qual-peca-serve-no-meu-robo-aspirador/ nem as páginas de /pecas/ já publicadas: consulta já servida por elas não ganha URL nova.
3. Publicar respeitando o foco, o teto da 21.4 e o modo de medição desta ilha: enquanto ela não receber construção, este despacho entrega só a lista do item 1.

## DESPACHO DA SENTINELA — 2026-10-07 (LEITURA SEMANAL, 20h35Z)

**Isto é a leitura semanal, não a ronda diária.** Aplique pela seção 8, registre no `REGISTRO.md`, e apague daqui o item cumprido no mesmo commit.

**NÃO APAGUEI NENHUM ITEM DO DESPACHO ANTERIOR**, porque nenhum dos critérios de pronto fechou: o teste de CTR de 17/09 só agora voltou a ter impressão (7 numa página, 1 noutra, 0 na terceira) e segue sem veredito; a consulta de superfície generativa **não apareceu nesta janela** (as 10 impressões vieram anonimizadas), então a proposta 3 de 16/09 continua em vigilância com uma ocorrência por semana nas semanas em que aparece.

**A DECISÃO DA RAMPA: MANTÉM.** `piso: abaixo` — 14 URLs de 40. Pela 21.8 a série de indexação não autoriza e não proíbe leva nesta ilha; quem manda é o teto da 21.4 e os portões da 21.3. **Não escreva "nenhum número autoriza leva nova" neste arquivo.**

**O QUE ESTA LEITURA MEDIU:** 10 de 14 indexadas (71%, eram 9 de 14); 10 impressões em 7 dias (era 1), 0 clique, posição média 7,9; três páginas com impressão; zero consulta nomeada. Vendas e cliques de afiliado **não medidos** — a sessão do Shopee Afiliados está deslogada no Chrome do Raphael (`affiliate.shopee.com.br` redireciona para a tela de login). Não é zero: é não medido.

### AS PROPOSTAS DE ACELERAÇÃO (12.1) — duas, e a terceira vaga fica vazia de propósito

**PROPOSTA 1 — A LEVA DE 21/09 COMPLETA 16 DIAS SEM SER DESCOBERTA, E REENVIAR SITEMAP JÁ FOI TENTADO E NÃO BASTOU.**
- As duas que seguem em **"URL is unknown to Google"**: `/pecas/filtros/` e `/pecas/filtros/electrolux/`. As outras duas medidas hoje (`/pecas/` e `/pecas/filtros/xiaomi/`) estão em "Discovered - currently not indexed".
- Consultas-alvo declaradas das duas: `filtro de robô aspirador` e `filtro de robô aspirador Electrolux`.
- **O que já foi tentado e medido:** em 23/09 a Sentinela reenviou o sitemap depois de medir que o painel reportava 9 páginas contra as 14 servidas. O reenvio moveu duas das cinco de "unknown" para "discovered" e as outras duas continuam onde estavam. **A conclusão é que o canal do sitemap não resolve esta ilha sozinho.**
- **O que fazer:** a alavanca da 14.7 — **solicitação manual de indexação, uma a uma, pela URL Inspection**, que é a única alavanca com resultado provado no arquipélago (foi ela que tirou a R1 do limbo entre 16/09 e 23/09). Isso é trabalho de navegador, não de código: **não é bloco da Fundação, é da Sentinela, e ela NÃO o executou nesta execução** — fica registrado como não feito.
- **Pronto quando:** a URL Inspection de `/pecas/filtros/` e `/pecas/filtros/electrolux/` sair de "URL is unknown to Google", e a linha de 14/10 em `dados/indexacao.md` registrar 12 ou mais indexadas de 14.

**PROPOSTA 2 — `/filtro-universal-de-robo-aspirador/` É A ÚNICA PÁGINA DO ARQUIPÉLAGO NA BANDA 11 A 20, QUE É ONDE MORA O DINHEIRO.**
- Consulta-alvo declarada: `filtro universal de robô aspirador`.
- Posição 15,0 com 1 impressão. Em 16/09 estava em 9,2 com 5 impressões; em 23/09 não teve impressão nenhuma. **Com 1 impressão isto é amostra fina e não é regressão provada** — está escrito como banda, não como diagnóstico.
- **O que NÃO fazer:** trocar o título de novo. Ele foi trocado em 17/09 e o teste ainda não teve dado; trocar outra vez apaga o único experimento com série do arquipélago.
- **O que fazer, se e somente se a leitura de 14/10 confirmar a banda 11 a 20 com 3 ou mais impressões:** reforçar o corpo da página para a consulta-alvo pelo banco (a tabela de compatibilidade, que é o ativo próprio desta ilha e nenhum concorrente tem), sem criar URL nova.
- **Pronto quando:** a página voltar à banda 4 a 10 na série, ou a leitura de 14/10 confirmar a banda 11 a 20 com amostra que a sustente.

**A TERCEIRA VAGA FICA VAZIA, e é uma decisão.** Com 10 impressões e zero consulta nomeada, uma terceira proposta seria opinião com cara de proposta — e a 12.1 diz que proposta sem consulta nomeada é opinião. Vaga vazia é o resultado honesto desta semana.

### DEFEITO DE INSTRUMENTO (vale para as três ilhas)
`ferramentas/search-console.py` emitiu **tabela de posições VAZIA** para esta ilha, porque lê só a dimensão CONSULTA e o Google anonimizou as 10 impressões. A leitura por PÁGINA, que existe e tem três linhas, só apareceu porque a Sentinela abriu a Search Console no navegador. O conserto está escrito por inteiro no despacho de 2026-10-07 da aquametria, item 2, e é o mesmo arquivo de ferramenta para as três ilhas.

## ~~DESPACHO DA SENTINELA — 2026-10-02 (RONDA DIÁRIA TÉCNICA, 14h51Z) — UM ITEM NOVO, E ELE É DA FUNDAÇÃO~~ — **FECHADO EM 26/10/2026 às 10h4xZ, CONFERIDO NO AR PELA 18.4, depois de 24 DIAS**

> **AS QUATRO URLs SERVEM O MESMO NÚMERO, 91, CADA UMA COM A DEFINIÇÃO NA PRÓPRIA FRASE.** Medido no ar com quebra de cache e `Accept-Encoding: identity`, uma por uma, revisão **90** no `/status` e as 13 linhas do log dizendo `ok` (20.4, Sync acionado duas vezes). `/sobre/`: *"6 marcas, 45 modelos de robô e **91** pares peça × modelo declarados pelo fabricante, contando só os pares em que a peça e o modelo estão os dois publicados aqui"*. `/qual-peca-serve-no-meu-robo-aspirador/`, `/pecas/` e `/filtro-universal-de-robo-aspirador/` com a mesma oração. **Zero ocorrência de 92** no corpo visível das quatro.
>
> **O QUE A FUNDAÇÃO DECIDIU NOS TRÊS PONTOS QUE O DESPACHO PEDIA:**
>
> **(1) A ilha publica o par com as DUAS pontas publicáveis.** É a jurisprudência de 16/09/2026, quando a R1 separou os dois 71 pelo mesmo motivo: par para modelo não publicável não está no seletor, não tem célula na tabela e nenhum leitor chega nele, então contá-lo na frase prometeria cobertura que a ferramenta não entrega. A definição mora numa **constante só** (`ROBOMETRIA_PARES_DEFINICAO`, na casca) e as quatro páginas a leem de lá — frase igual digitada em quatro arquivos volta a divergir, que é como os dois números nasceram.
>
> **(2) AS CÓPIAS NÃO PASSARAM A TIRAR O NÚMERO DE UMA DERIVAÇÃO ÚNICA, e isto contraria a letra do "pronto quando" de propósito.** O `gerar-r1.py` decidiu o contrário por escrito em 16/09, e a frase está no arquivo: *"se as duas lessem a mesma fonte, errariam juntas e todo portão ficaria verde"*. **Derivação única não é menos cópia: é cópia sem testemunha.** O que faltava em 02/10 não era uma derivação — era um PORTÃO. Nasceu `ferramentas/validar-pares.py`, quarta contagem independente do mesmo fato, 22 afirmações, e o único lugar onde as cópias se encontram; ele também **varre `dados/*.json`** atrás de chave de par e reprova a que não esteja na lista de cobertas nem na de dispensadas. A varredura **já achou três** na primeira passada, entre elas `pares_na_tabela`, que dá 91 hoje **por acidente do banco e não por definição** — cobri-la como se fosse a mesma conta colaria duas grandezas diferentes, que é o que a jurisprudência dos dois 63 de 14/09 proíbe.
>
> **(3) O par sem destino ganhou NOME.** `dados/pecas.json` passou a contar `pares_peca_x_modelo_publicaveis_nas_duas_pontas` (91), `pares_para_modelo_nao_publicavel` (1) e a lista `pares_para_modelo_nao_publicavel_quais`, que nomeia `multi-pr10124 × multi-ho401` — contadas por `validar-banco.py`, nunca digitadas, com a linha que exige que a conta feche. **O modelo segue não publicável, e isso é decisão:** o HO401 só aparece dentro da lista de compatibilidade da peça, sem página de produto própria, então a categoria não está confirmada pelo fabricante — e categoria é portão. Fazê-lo publicável para igualar dois números seria **quebrar o portão pelo número**. E a página que servia 92 **não emudece sobre a diferença**: nomeia em parágrafo próprio o par que o banco declara e ela não conta, com dois moldes, porque "0 par a mais" não é português.
>
> **A BATERIA PROVA QUE A TRAVA MORDE E ACHOU UM DEFEITO NO PORTÃO NOVO:** `ferramentas/mutacoes-pares-de-tela.py`, **10 de 10** reprovadas. A mutação 8 **PASSOU na primeira rodada** — o portão procurava a constante no arquivo inteiro e encontrava o nome dela no cabeçalho de versão, que é comentário. **Portão que lê comentário aprova a intenção escrita no lugar do código que roda.** Passou a ler o PHP sem comentários.
>
> **E O PORTÃO DA 32.5-b NÃO EXISTIA NESTA ILHA:** como o bloco mexeu em quatro snippets de página do molde, o porte saiu na própria passada (`ferramentas/conferir-32-5-no-navegador.mjs`, da clubedomosaico, trocando domínio e classes). **9 de 9 páginas do molde dentro da 32.5** — pior caixa 500 px (teto 700), pior compra 1.322 px (teto 1.400), rolagem horizontal 0 e `pageerror` 0 nas nove. Detalhe no `REGISTRO.md`, na entrada de 26/10, inclusive as duas coisas que o porte achou (o `import` de ESM que não resolve nesta nuvem, que é dívida da clubedomosaico também, e a terceira família de página desta ilha).
>
> **Bancada: 51 portões com rede, 0 falha** (45 sem rede). Snippets: casca 1.14.0, r1 1.13.0, a1 1.7.0, malha 1.2.0. **O texto original do despacho fica abaixo, preservado.**

**O QUE ESTA RONDA MEDIU NESTA ILHA E PASSOU, para a Fundação não remedir:** **14 de 14** URLs do `wp-sitemap.xml` em HTTP 200; porta de entrada da 29.2 inteira (`/wp-sitemap.xml` 200 com `application/xml` e XML de sitemap de verdade, `/robots.txt` 200 e `text/plain`, `/wp-json/` 200 e `application/json`, e caminho inexistente em **404 na página desta ilha**); `/status` na **revisão 81**, igual à do `manifest.json`; **console sem uma mensagem** (com recarga) em `/qual-peca-serve-no-meu-robo-aspirador/`; **zero** `&#038;` dentro de `<script>` nas 14; **zero** página órfã; **zero** `noindex` indevido; `description` nas 14 e **nenhuma** acima de 160; JSON-LD nas 14 e `BreadcrumbList` nas 13 que não são a home; **zero** `<img>` sem `width`/`height` e **zero** sem `alt`.

**A FERRAMENTA FOI EXECUTADA COM ENTRADA REAL, NO NAVEGADOR, E A RESPOSTA LIDA COMO LEITOR LERIA:** `?modelo=electrolux-erb60&peca=filtro` responde com o "Filtro HEPA com Espuma Electrolux para Robôs Aspiradores ERB44, ERB60, ERB61 e ERB62", declarado pela loja oficial para ERB44, ERB60, ERB61 e ERB62 — o modelo pedido está na lista, e a página diz com essas palavras que o fabricante não publica código de peça nesta página. Também nomeia o Kit Performance como segunda via do mesmo filtro. **Nenhuma contradição.**

**SOBRE O TOM (15.4), E A RÉGUA ERROU ANTES DE EU OLHAR:** uma varredura por substring acusou `/filtro-universal-de-robo-aspirador/` por trazer "compatibilidade declarada pelo fabricante" no primeiro parágrafo. **Não é defeito, e está registrado para ninguém reabrir:** a frase proibida do `VOZ.md` é a construção inteira *"Esta ferramenta cruza a matriz de compatibilidade declarada pelo fabricante…"*, e o primeiro parágrafo daquela página é a resposta direta na língua da pessoa — "Não existe filtro universal que sirva no seu robô aspirador" — com o qualificador técnico depois. É a mesma jurisprudência do "em breve" da 16.5: **régua de tom cobra a frase, nunca a palavra solta.**

### 1. A ILHA PUBLICA DOIS NÚMEROS PARA A MESMA FRASE — 91 e 92 PARES PEÇA × MODELO — E OS DOIS ESTÃO CERTOS SOB DEFINIÇÕES DIFERENTES

**O que está no ar, medido hoje nas 14 URLs:**

| URL | o que a página diz |
|---|---|
| `/sobre/` | "6 marcas, 45 modelos de robô e **91** pares peça × modelo declarados pelo fabricante" |
| `/qual-peca-serve-no-meu-robo-aspirador/` | "Hoje são **91** pares peça × modelo declarados, em 6 marcas, cobrindo 38 dos 45 modelos do banco" |
| `/pecas/` | "O banco tem 54 peças publicáveis de 6 marcas e **91** pares peça × modelo" |
| `/filtro-universal-de-robo-aspirador/` | "São **92** pares peça × modelo, em 6 marcas" |

**A ORIGEM DOS DOIS NÚMEROS, e nenhum deles foi digitado:** `dados/casca-fatos.json` traz `medicao.pares_declarados: 91` (gerado por `ferramentas/gerar-casca-fatos.py`, `gerado_em: 2026-09-21`) e `dados/a1-fatos.json` traz `pares_declarados: 92`. O próprio banco concorda com o segundo: `dados/pecas.json` (`gerado_em: 2026-09-17`) tem `contagem.pares_peca_x_modelo_declarados: 92`.

**A CAUSA, CONTADA NO BANCO E NÃO ADIVINHADA — é UM par, e ele tem nome.** Somando `compatibilidade` de todos os registros com `status: publicavel`, dão **92** pares, os 92 com `selo: declarada_fabricante`, 92 distintos. Cruzando cada par com `dados/modelos-robo.json` (50 registros, **45** publicáveis), **exatamente um** par aponta para modelo **não publicável**:

- peça **`multi-pr10124`** × modelo **`multi-ho401`**

Tirando esse par, sobram **91**. Então: **91 = pares cujos DOIS lados são publicáveis; 92 = pares declarados pelo fabricante, contados do lado da peça.** As duas contas estão corretas, medem coisas diferentes e nenhuma das quatro páginas diz qual delas está dizendo.

**POR QUE A SENTINELA NÃO CONSERTOU, e isto é a 19.2 e não preguiça:** (a) decidir qual das duas definições a ilha publica é **escolher entre duas opções defensáveis**, que é item nominal da lista fechada 19.2; (b) `casca-fatos.json` é arquivo **GERADO** — trocar o número à mão nele seria desfeito na próxima passada de `gerar-casca-fatos.py`, que é exatamente o conserto que volta; (c) o `por_que_derivado` desse mesmo arquivo registra, desde 11/09, que a coluna foi derivada justamente porque digitada contradizia o banco — **o defeito de hoje é a segunda cópia que o `ESTADO.md` do bloco 5b já tinha nomeado como risco** ("recontar criaria a segunda cópia de `pares_declarados`"), e ela divergiu.

**O QUE A FUNDAÇÃO TEM DE DECIDIR, e são três coisas, não uma:**
1. **Qual número a ilha publica** nas quatro páginas — e a frase passa a dizer a definição com palavras de leitor ("pares em que a peça e o modelo estão publicados" ou "pares que o fabricante declarou"), porque número sem definição é o que permitiu os dois conviverem.
2. **Como as duas cópias param de existir**: `a1-fatos.json` e `casca-fatos.json` passam a tirar `pares_declarados` da MESMA derivação, e o portão da bancada reprova se os dois discordarem entre si ou do `contagem` do `pecas.json`. Enquanto houver duas contagens independentes do mesmo fato, elas voltam a divergir — hoje foi por um par, amanhã é por outro.
3. **De passagem, e é dado de banco, não de página:** o par `multi-pr10124` × `multi-ho401` declara compatibilidade com um modelo que esta ilha **não publica** (ele não aparece no seletor da ferramenta). Ou o modelo nasce publicável, ou o par merece uma linha dizendo por que fica no banco sem destino — hoje ele é invisível nas duas pontas.

**PRONTO QUANDO:** as quatro URLs (`/sobre/`, `/qual-peca-serve-no-meu-robo-aspirador/`, `/pecas/`, `/filtro-universal-de-robo-aspirador/`) servirem, lidas no ar com quebra de cache e `Accept-Encoding: identity`, **o MESMO número** de pares peça × modelo, cada uma com a definição escrita na própria frase; `dados/casca-fatos.json` e `dados/a1-fatos.json` trouxerem o mesmo valor de `pares_declarados` e ele for igual ao `contagem.pares_peca_x_modelo_declarados` de `dados/pecas.json`; e a bancada tiver uma afirmação que REPROVA quando os três discordarem (provada por mutação, adulterando um dos três numa cópia).

## DESPACHO DA SENTINELA — 2026-09-30 (RONDA DIÁRIA TÉCNICA, 14h53Z) — UM ITEM, E ELE NÃO É DA FUNDAÇÃO

**A ilha segue em MODO DE MEDIÇÃO (1.2-b.1) e este despacho não abre bloco.** A ronda técnica passou a rodar em toda ilha no ar pela decisão do Raphael de 28/09 (seção 1.2), e foi ela que achou o que está abaixo.

**O QUE ESTA RONDA MEDIU E PASSOU:** **14 de 14** URLs do sitemap em HTTP 200; `/status` na **revisão 81**, igual à do `manifest.json`; porta de entrada da 29.2 inteira (`/wp-sitemap.xml` em 200 com XML de sitemap de verdade, `/robots.txt` em 200 e `text/plain`, `/wp-json/` em 200 e `application/json`); **console sem uma mensagem** na home, com recarga; **zero** `&#038;` dentro de `<script>` nas 14; **zero** página órfã; **zero** `noindex` indevido; JSON-LD nas 14 e `BreadcrumbList` nas 13 que não são a home; `<meta name="description">` nas 14, todas dentro de 160 caracteres; **zero** `<img>` sem `width`/`height` e **zero** sem `alt`; nenhuma frase da lista "Proibidas" do `VOZ.md` em `<title>`, `<h1>` ou primeiro parágrafo.

**A FERRAMENTA FOI EXECUTADA COM ENTRADA REAL:** `?modelo=electrolux-erb60&peca=filtro` → devolve o "Filtro HEPA com Espuma Electrolux para Robôs Aspiradores ERB44, ERB60, ERB61 e ERB62" e o "Kit Performance Electrolux para Robôs Aspiradores ERB60, ERB61 e ERB62", os dois com a lista de compatibilidade declarada pela loja oficial, verificada em 09/09/2026, e o aviso de que o fabricante não publica código de peça nesta página. **O ERB60 está nas duas listas: nenhuma contradição entre a recomendação e o texto da própria página.** Os dois botões de compra são links encurtados e rastreáveis (`s.shopee.com.br`) — **zero link cru servido** nesta entrada, ao contrário do que a medição de 18/09 achou na R2.

### 1. O SOFT 404 NA BORDA TAMBÉM ACONTECE NESTA ILHA — e isso é do Raphael, não da Fundação

**O que foi medido**, em 30/09/2026 por volta das 14h4xZ, em **duas** URLs virgens criadas com o relógio no nome, quatro leituras cada, **sem quebra de cache** (a leitura que se parece com a do Google):

| leitura de uma URL que não existe | resposta |
|---|---|
| **1ª** | **404**, `cache-control: no-cache, must-revalidate, max-age=0, no-store, private` — a **origem**, e ela está certa |
| **2ª, 3ª e 4ª** | **200**, `x-server-cache: true`, `cache-control: max-age=7200`, e o corpo é a página de **404 desta ilha** |

As duas sondas deram o mesmo resultado. Na **clubedomosaico** o comportamento é idêntico e está registrado desde 29/09; na **aquametria** as duas sondas deram **404 nas quatro leituras**. **Não é defeito de código de ilha nenhuma: é a camada de borda do hospedeiro, e a aquametria é a exceção que prova que dá para não ter.**

**POR QUE IMPORTA:** 200 com corpo de erro é **soft 404**. O Google conta a URL como existente, e quem lê uma URL duas vezes é exatamente o Googlebot. O orçamento de rastreamento é o recurso escasso da seção 14.1.

**POR QUE NENHUM PORTÃO DAQUI VIA:** o `conferir-no-ar.py` lê com `?v=<agora>`, isto é, mede a **origem** — e a origem responde 404, corretamente. O defeito mora na camada da frente.

**Pronto quando:** uma URL inexistente desta ilha responder **404 em quatro leituras seguidas sem quebra de cache**. Enquanto isso não acontecer, o que a Fundação PODE fazer, e é a única coisa, é dar olhos ao portão: acrescentar ao `conferir-no-ar.py` desta ilha a sonda de borda (URL virgem, quatro leituras sem quebra de cache, **registra e não reprova** — a jurisprudência é a da clubedomosaico de 14/09: portão vermelho que nenhuma execução consegue fechar se aprende a ignorar, e isso é pior que não ter portão). **O fechamento é do Raphael**, com o hospedeiro, e está no `dados/PAINEL.md`.

## DESPACHO DA SENTINELA — 2026-09-23 (LEITURA SEMANAL, 20h10Z) — a ilha está em MODO DE MEDIÇÃO e este despacho quase não pede trabalho

**Esta ilha não recebe construção até a decisão pré-registrada de outubro** (despacho do Raphael de 21/09, 1.2-b.1). Portanto: **nenhum item abaixo é bloco de fila.** O que há é o fecho de duas propostas antigas, um defeito de descoberta já remediado pela própria Sentinela, e uma correção de uma linha.

**A DECISÃO DA RAMPA: MANTÉM.** `piso: abaixo` — 14 URLs de 40, primeira indexação 11/09, 21 dias fechando em 02/10. Pela 21.8 a série não autoriza nem proíbe nada.

### ~~PROPOSTA 1 DA LEITURA DE 16/09 — A R1 NÃO ESTÁ NO ÍNDICE~~ — **FECHADA EM 23/09/2026 PELO CRITÉRIO QUE ELA MESMA ESCREVEU**

`/qual-peca-serve-no-meu-robo-aspirador/` **está no Google**. Em 16/09 ela estava "Detectada, mas não indexada", com "Último rastreamento: N/D" e "nenhuma página de referência"; hoje ela não aparece na lista de não indexadas da URL Inspection, **e recebeu a consulta de superfície generativa na posição 9,0 com 1 impressão** — a mesma consulta que em 16/09 chegava sem página atribuída. **A página do dinheiro desta ilha passou a ser a página que atende a pergunta do dinheiro.** A segunda metade do "pronto quando" (7 ou mais indexadas de 9) ficou sem sentido porque o sitemap foi de 9 para 14; o que vale é a primeira metade, e ela está cumprida.

**A alavanca que fez isso NÃO foi a prospecção de widget.** Foi a solicitação manual de indexação das 4 URLs, feita pela leitura semanal de 16/09 pela 14.7. **Quatro pedidas, e a que mais importava entrou.** Fica registrado como método que funcionou, não como coincidência.

### PROPOSTA 3 DA LEITURA DE 16/09 — CONSULTA DE SUPERFÍCIE GENERATIVA: **CONTINUA EM VIGILÂNCIA, NÃO VIRA BLOCO**

O critério escrito era: *"se aparecerem duas ou mais, a Fundação recebe um bloco"*. **Apareceu UMA, e é a mesma do texto idêntico.** Duas semanas seguidas, uma consulta em cada. **Nenhum bloco nasce disto.** A proposta continua aberta e o critério continua o mesmo para a leitura de 30/09.

### PROPOSTA 2 DA LEITURA DE 16/09 — O TESTE DE CTR: **SEM DADO NESTA JANELA, E ISSO NÃO É RESULTADO NEGATIVO**

As três páginas de título trocado em 17/09 tiveram **ZERO impressão** em 15→21/09, contra 5, 4 e 2 na janela anterior. **Sem impressão não existe CTR.** O de-para de títulos continua em `dados/posicoes.md` e a comparação rola inteira para a leitura de 30/09. **Não conclua nada sobre a troca de título, em nenhuma direção.** As outras seis páginas continuam propositalmente paradas, como a proposta mandou, para que a comparação tenha um lado parado.

### 1. CORREÇÃO — `urls_publicadas` E O `/status` NÃO SÃO O PROBLEMA; O QUE ESTAVA VELHO ERA A LEITURA DO SITEMAP PELO GOOGLE, E A SENTINELA JÁ AGIU

**Medido, não suposto:** as 5 URLs da leva de 21/09 voltaram **"URL is unknown to Google"**. No painel de Sitemaps, o `wp-sitemap.xml` estava com **última leitura em 22/09 e 9 páginas encontradas** — enquanto o arquivo no ar serve **14**, conferido da nuvem em três passadas (canônico, com quebra de cache e com User-Agent de Googlebot; 14 nas três). **Nenhum defeito de site:** o sub-sitemap lista as cinco, o cabeçalho traz `cache-control: max-age=21600` e `x-proxy-cache: MISS`.

**O que a Sentinela fez nesta execução, pela 14.7:** reenviou `https://robometria.com.br/wp-sitemap.xml` no Search Console. O painel passou a mostrar **"Enviado: 23 de set. de 2026"**. **Pela regra 2 das quatro da seção 12, a Sentinela NÃO valida a própria ação na mesma execução** — quem confere é a leitura de 30/09.

**Pronto quando:** o painel de Sitemaps da `sc-domain:robometria.com.br` mostrar **14 páginas encontradas**, e a linha de 30/09 em `dados/indexacao.md` registrar as 5 URLs de `/pecas/` fora do estado "URL is unknown to Google".

### 2. CORREÇÃO — A PÁGINA DE AUTOR DO WORDPRESS (conferir, não consertar às cegas)

Em `robometria.com.br` o endereço `/author/robometria_gestor/` responde **404**, então **esta ilha pode não ter o buraco**. Mas ele é real e está medido nas duas irmãs: na aquametria `/author/aquametria_gestor/` responde **200 sem `noindex`**, e na clubedomosaico a mesma página **já está indexada e tomou impressão na posição 1,0 nesta semana**. E `/?s=<termo>` responde **200 sem `noindex`** nas TRÊS ilhas, robometria incluída.

**Pela lição do despacho de 15/09 em `dados/despachos.md`** — *"despacho que afirma o estado de uma ilha que quem o escreve não reservou está afirmando sobre um arquivo que ele não pode abrir"* —, isto entra como **pergunta e não como afirmação**: descubra qual é o slug de autor desta ilha e confira se ele responde 200 sem `noindex`.

**Pronto quando:** existir no `REGISTRO.md` a medição do endereço de autor real desta ilha (o slug, o código HTTP e a presença ou ausência de `noindex`), e, se ele responder 200 sem `noindex`, o conserto junto — no mesmo portão que a aquametria receber.

## DESPACHO DO RAPHAEL — 20/09/2026, 10h30 (horário de Brasília) — ~~ITENS 1 E 4 DA SENTINELA DE 18/09 MEDIDOS NO NAVEGADOR~~ — **CUMPRIDO E CONFERIDO NO AR EM 20/09/2026, 13h45Z** (manifest revisão 69, `/status` em 69)

> **COMO FOI CONFERIDO, e não pelo log do Sync (18.4).** `/quantos-pa-o-robo-aspirador-precisa/?piso=tapete&pelo=sim&m2=80` foi reaberta no ar depois do Sync: HTTP 200, **o primeiro cartão aponta para `keyword=Roborock`**, e as cinco chaves de modelo Roborock que a página serve são as novas (`Roborock`, `Roborock Qrevo Master`, `Roborock S8 MaxV`, `Roborock Qrevo Curv`, `Roborock Saros Z70`). Zero ocorrência de "em breve" na página. `python3 ferramentas/bancada.py --no-ar`: **44 portões, 0 falha**, com os seis `conferir-*` abrindo o site.
>
> **AS 28 CHAVES ENTRARAM; O ENCURTAMENTO NÃO, E FOI PELO CAMINHO QUE ESTE DESPACHO PRÉ-REGISTROU.** `env | grep SHOPEE` não devolveu nada nesta execução — `SHOPEE_APP_ID` e `SHOPEE_SECRET` não estavam no ambiente. As 28 entraram com `url_busca` vazio e `motivo_sem_url_busca: "encurtamento pendente — credencial ausente no ambiente em 2026-09-20"`, exatamente como o item 2 manda. **A página de divulgação passou a declarar 71 de 95 rendendo comissão** (era 95 de 95) — o número é derivado do banco, não digitado, e a queda é a dívida do elo, não defeito da chave. As 4 chaves de escova lateral Xiaomi não foram tocadas.
>
> **O QUE O DESPACHO NÃO PEDIA E FOI JUNTO, porque a troca não passava sem isso — e as três coisas são portão, não conveniência:**
>
> 1. **O termo de contexto obrigatório na chave reprovava 26 das 28.** Ele é uma REGRA DE COMPOSIÇÃO escrita em 13/09/2026 sobre uma suposição que o próprio esquema declarava: *"a busca do site não é mensurável desta nuvem"*. Ela foi medida em 20/09 e saiu contrariada no ponto exato — `robo aspirador` é o termo FORTE na busca da Shopee e a marca é o fraco. A trava não foi afrouxada: quem larga o termo passou a ter de **PROVAR**, com o primeiro resultado lido e gravado, que a marca do registro está no topo. Chave sem medição continua obrigada ao termo, e a prova não pode vir da Open API de ofertas. Vale nos dois portões, que escrevem a régua separados (`validar-banco.py` lê o esquema; `teste-escada-compra.py` confere com o token de marca que ele mesmo escreve à mão).
> 2. **O degrau 3 exigia `url_busca` — o link ENCURTADO — onde a 25.1 fala de SAÍDA.** Os dois campos nasceram como um só; quando a 25.1 foi escrita, `url_busca` era a única busca que existia no banco. Do jeito que estava, uma trava de DURABILIDADE impedia um conserto de RELEVÂNCIA em todo dia sem credencial. Passou a cobrar `url_busca_produto`, que é o piso; a comissão continua cobrada em todo publicável pela trava da 25.2-b, que é a regra que fala dela.
> 3. **`gerar-busca-de-produto.py` mantinha calado o link curto quando a chave debaixo dele mudava** — e o comentário dele já dizia, desde 16/09, que *"link curto e chave são um par"*. O código cumpria metade: recusava escrever link curto de chave alheia, e preservava o link curto da chave de ontem. Enquanto a única forma de trocar chave foi a própria medição (que devolve as duas coisas juntas), o buraco nunca abriu. Ele abriria hoje, nos 28.
>
> **E A REGRA QUE PROTEGE O CONSERTO DE SI MESMO:** `medir-palavras-chave.py` passou a **copiar** a chave fixada no navegador em vez de remedi-la. Sem isso, a primeira passada da régua otimista com a credencial no ambiente desfaria tudo isto em silêncio e com cara de medição fresca — e o item 6 deste despacho proíbe exatamente essa remedição. Regra que só vale até alguém rodar a ferramenta errada não é regra.
>
> **A MEDIÇÃO VIROU DADO, NÃO PROSA.** A tabela deste despacho está commitada em `dados/chaves-do-navegador-2026-09-20.json` (chave nova, resultados, primeiro resultado, veredito da chave velha e o primeiro resultado que a reprovou), e entra na medição por `ferramentas/aplicar-chaves-do-navegador.py`, que **não escolhe chave nenhuma**: transcreve, confere que a marca do registro está no primeiro resultado lido — e **para com erro se não estiver** — e grava. As chaves velhas ficaram no histórico de `tentativas` com `veredito: REPROVA`, a régua e a data.
>
> **TRÊS MUTAÇÕES NOVAS EM `mutacoes-escada.py` (31 de 31, nenhuma inerte):** a chave fixada cujo primeiro resultado medido volta a ser um Xiaomi reprova nos DOIS portões, e a chave fixada que perde a marca de quem a fixou volta a ser barrada pelo termo de contexto — essa segunda é a que prova que a exceção está presa à PROCEDÊNCIA e não ao formato da chave. E `m15` foi reescrita junto: ela apagava `url_busca` e teria virado inerte no mesmo dia em que a trava do degrau 3 mudou.
>
> **O QUE FICA ABERTO, e não é deste despacho:** o encurtamento das 28, que se paga com a credencial da Open API no ambiente e uma passada de `medir-palavras-chave.py --gravar --encurtar` (ela já sabe não remexer na chave e só pedir o link). Enquanto isso, os 28 saem pela busca crua, que é o piso da 25.2, sem `rel="sponsored"` — porque link que não rende comissão não se carimba de patrocinado.

*(O texto original do despacho segue abaixo, inteiro, para quem quiser conferir o que foi pedido.)*

## ~~DESPACHO DO RAPHAEL — 20/09/2026, 10h30~~ — o texto original

**Ordem do Raphael, dada em 20/09/2026 às 10h01: terminar a Robometria HOJE.** Este despacho e o de 19/09 (foto do fabricante para os 66) são as duas coisas que faltam. Execute ESTE primeiro — ele é curto e fecha o item 3 da DEFINIÇÃO DE PRONTA — e o das fotos em seguida, na mesma execução se couber (18.2) ou na próxima. A Fundação vai ser disparada à mão várias vezes hoje; não espere o cron.

**O que a nuvem não conseguia medir foi medido no navegador do Raphael**, pela sessão de conversa, em 20/09/2026 entre 10h15 e 10h35 (Brasília), pela API de busca do site da Shopee (`shopee.com.br/api/v4/search/search_items?by=relevancy&limit=5&...&version=2`, de dentro de uma aba no domínio, lotes de 5 com ~2,5 s entre chamadas e recarga da home entre lotes; a Shopee derrubou a aba em captcha na 7ª e na 6ª chamada seguidas — 5 por lote é o teto seguro). Nome do item lido em `item_card_displayed_asset.name`. Nenhum clique de afiliado gasto.

**REGRA QUE SAIU DA MEDIÇÃO, e vale para toda chave desta ilha:** o sufixo `robo aspirador` na chave é o que entrega o topo ao concorrente. A busca do site trata "robo aspirador" como o termo forte e "Roborock"/"Xiaomi" como o fraco, e o topo vira Xiaomi (ou robô de piscina) por popularidade. **Chave = marca + tipo de peça ou marca + modelo, sem o sufixo genérico.** Isso é o oposto do que a Open API de ofertas (a régua da nuvem) sugere, e é a régua do leitor que manda (25.4, `nota_de_universo`).

### A TABELA — o que foi medido e o que fica gravado

| registro(s) | chave de hoje (no banco) | primeiro resultado medido em 20/09 | veredito | **CHAVE NOVA** | resultados | primeiro resultado com a chave nova |
|---|---|---|---|---|---|---|
| `roborock-q8-max` | Roborock Q8 Max robo aspirador | "Robô Aspirador Robot Vacuum 6 Max" (Xiaomi) | REPROVA | **`Roborock`** | 61 | "Aspirador Pó Inteligente Roborock Q7 L5", 2º "Robo Aspirador Roborock Qr598", 3º "Robô Aspirador Roborock Q7 L5+" — os três são robôs Roborock |
| `roborock-qrevo-master` | Roborock Qrevo Master robo aspirador | Xiaomi S40c (18/09) | REPROVA | **`Roborock Qrevo Master`** | 4.007 | "Para Roborock G20S Ultra/Saros 10R/Qrevo CurvX... Acessórios" (Roborock) |
| `roborock-s8-maxv-ultra` | Roborock S8 MaxV Ultra robo aspirador | Xiaomi S40c (18/09); sem o sufixo, "Robot Vacuum 6 Max" (Xiaomi) — também reprova | REPROVA | **`Roborock S8 MaxV`** | 5.756 | "Para Roborock G20S Ultra/Saros 10R..." (Roborock); 3º "Solução Original... Roborock 1L Para S8 Maxv Ultra" |
| `roborock-qrevo-curv` | Roborock Qrevo robo aspirador | Xiaomi S40 PRO (18/09) | REPROVA | **`Roborock Qrevo Curv`** | 38 | "Robo Aspirador Roborock Qr598"; 2º "Roborock Qrevo S QR598" |
| `roborock-saros-z70` | Roborock Saros Z70 robo aspirador | Xiaomi S40c (18/09) | REPROVA | **`Roborock Saros Z70`** | 3.727 | "Para Roborock G20S Ultra/Saros 10R..." (Roborock); 3º "Aspirador Inteligente Roborock Saros Z70 22.000PA" — o modelo exato |
| `roborock-saros-10r` | Roborock Saros 10R robo aspirador | Xiaomi S40 PRO (18/09) | REPROVA | **`Roborock Saros 10R`** | 3.979 | "Para Roborock G20S Ultra/Saros 10R..." (Roborock) |
| `roborock-mop-q8-max`, `roborock-mop-qrevo-master`, `roborock-mop-qrevo-curv`, `roborock-mop-saros-10r-z70`, `roborock-mop-s8-maxv-ultra` | Roborock mop robo aspirador | Xiaomi S40 PRO (18/09) | REPROVA | **`Roborock mop`** | 85 | "Roborock QR 798 / QR 598 Robô Vácuo Principal Escova Lateral Mop Pano Filtro" (Roborock) |
| `xiaomi-b112-zs`, `xiaomi-escova-principal-h40-s40`, `xiaomi-b106gl-zx`, `xiaomi-escova-principal-mop-2`, `xiaomi-escova-principal-mop-2-lite` | Xiaomi escova principal robo aspirador | "Filtro HEPA escova com rolo para Roborock A30..." (Roborock) | REPROVA | **`escova principal Xiaomi`** | 58 | "Escova Principal Xiaomi S20 E10 E12 E10C C103 D106 B112 Mijia Reposição"; 3º nomeia o código `B112-ZS` |
| `xiaomi-b112-ch`, `xiaomi-b106gl-lw`, `xiaomi-filtro-mop-2`, `xiaomi-filtro-mop-2-lite` | Xiaomi filtro robo aspirador | "Filtro HEPA escova com rolo para Roborock A30..." (Roborock) | REPROVA | **`filtro HEPA Xiaomi`** | 113 | "Para Xiaomi Robô Vácuo S10, S12 B106GL Peças De Reposição... Filtro Hepa" |
| `xiaomi-b112-tb`, `xiaomi-d106-tb`, `xiaomi-e101-tb`, `xiaomi-mop-s10`, `xiaomi-mop-mop-2`, `xiaomi-mop-mop-2-lite` | Xiaomi mop robo aspirador | "Robo Aspirador Piscina Automático" (robô de piscina, sem marca) | REPROVA | **`pano mop Xiaomi robo aspirador`** | 230 | "Compatível com o Xiaomi Mijia 5C OV42CN Robô Aspirador, Suporte para Pano de Mop" |
| `xiaomi-b106gl-bx`, `xiaomi-ov81gl-bs`, `xiaomi-escova-lateral-mop-2`, `xiaomi-escova-lateral-mop-2-lite` | Xiaomi escova lateral robo aspirador | "Kit 2 Escova Lateral Compatível Robô Aspirador Xiaomi S40/S40 PRO" | **APROVA — não mexer** | (mantém) | 378 | — |
| `xiaomi-reservatorio-mop-2`, `xiaomi-reservatorio-mop-2-lite` | Xiaomi reservatorio robo aspirador | robô inteiro (18/09) | REPROVA | **`reservatorio Xiaomi Mop 2`** | 4.450 | "Para Compatível com Xiaomi Mi Robot Vacuum Mop 2C XMSTJQR2C... Tanque Água" |

**Sobre o item 1 (Q8 Max), o que a medição diz e o registro precisa carregar:** a Shopee Brasil **não vende o Roborock Q8 Max**. Quatro chaves foram tentadas (`Roborock Q8 Max robo aspirador`, `Roborock Q8 Max`, `Roborock Q8 Max+`, `Roborock Q8`) e nenhuma devolve o modelo — o que aparece é Q7 L5, Qr598, Q10 e um Xiaomi. Por isso a chave nova é a de MARCA (`Roborock`, 61 resultados, os três primeiros são robôs Roborock): o leitor que clica no Q8 Max cai na vitrine Roborock da Shopee, não num beco. Grave em `motivo_sem_url_produto` (ou no campo de nota da chave) que o modelo não é vendido na Shopee BR em 20/09/2026 e que a chave é de marca por isso. **O "0 resultados" de 18/09 não se reproduziu hoje** — a mesma chave devolveu `total_count` 5.684 com resultados de relevância; provavelmente a API mudou o fallback. Não importa para o veredito: a régua que fecha o item é "primeiro resultado com a marca", e essa foi medida.

### O QUE FAZER (e o que NÃO fazer)

1. Trocar `afiliado.url_busca_produto` dos registros da tabela pelas chaves novas (mesmo formato de URL de busca já usado), mantendo os 4 de escova lateral Xiaomi como estão.
2. **Encurtar de novo** pela Open API (25.6): `ferramentas/medir-palavras-chave.py --gravar --encurtar`, ou o caminho equivalente que a execução de 18/09 16h16Z usou para os 22. **Confira primeiro se `SHOPEE_APP_ID` e `SHOPEE_SECRET` estão no ambiente** (`env | grep SHOPEE`). Se NÃO estiverem, grave as chaves novas mesmo assim com `url_busca` vazio e `motivo_sem_url_busca: "encurtamento pendente — credencial ausente no ambiente em <data>"`, e escreva no placar que o encurtamento espera a credencial — **isso NÃO reabre o item, porque a chave (o que o leitor vê) está certa; a comissão é dívida do elo.** Não troque chave sem gravar esta medição junto.
3. Gravar em `dados/palavras-chave-medidas.json` cada chave nova com `medido_em: 2026-09-20`, `regua: "busca do site (navegador do Raphael, api/v4/search/search_items)"`, o primeiro resultado medido (texto acima) e o número de resultados. As chaves velhas ficam no histórico com o veredito REPROVA e o primeiro resultado que as reprovou.
4. Bancada inteira (`python3 ferramentas/bancada.py --no-ar` depois do Sync). Sync. Reabrir no ar `/quantos-pa-o-robo-aspirador-precisa/?piso=tapete&pelo=sim&m2=80` e conferir que o primeiro cartão (`roborock-q8-max`) aponta para `keyword=Roborock`.
5. Marcar os itens 1 e 4 do despacho da Sentinela de 18/09 como **CUMPRIDO E CONFERIDO NO AR** pela 18.4, e fechar o **item 3 da DEFINIÇÃO DE PRONTA** se não sobrar defeito aberto. Se os cinco itens estiverem fechados, **`estado: viva`** no `ESTADO.md`, como a DEFINIÇÃO DE PRONTA manda.
6. **NÃO** remeça as chaves pela Open API de ofertas para decidir nada — ela é a régua otimista (18/09) e diria que as velhas estavam boas. **NÃO** invente chave que não esteja nesta tabela: cada uma acima foi medida; chave nova sem medição no navegador é o defeito voltando.

**Placar obrigatório no fecho:** os cinco itens da DEFINIÇÃO DE PRONTA, e ao lado do item 3 a lista das chaves trocadas com a data.

## ~~DESPACHO DO RAPHAEL — 19/09/2026, 11h04 — ABRIR A PORTA DO FABRICANTE: FOTO PARA OS 66 SEM IMAGEM~~ — **CUMPRIDO E CONFERIDO NO AR EM 21/09/2026, 10h40Z** (manifest revisão 73, `/status` em 73)

> **A PORTA ABRIU E O DESPACHO SAIU INTEIRO. O placar que ele mandava atualizar foi de 29 de 103 para 59 de 103.**
>
> **COMO FOI CONFERIDO, e não pelo log do Sync (18.4).** `/qual-peca-serve-no-meu-robo-aspirador/?modelo=electrolux-erb60` reaberta no ar depois do Sync: HTTP 200, **quatro fotos de `electrolux.vteximg.com.br` servidas no cartão** (filtro HEPA+espuma, kit performance, escova rotativa e pano de microfibra dos ERB60/61/62), zero ocorrência de "em breve". `/quantos-pa-o-robo-aspirador-precisa/` serve a foto do `xiaomi-s20` de `i02.appmifile.com`. `python3 ferramentas/bancada.py --no-ar`: **44 portões, 0 falha**.
>
> **O QUE FALTAVA ERA A LINHA DE CONFIGURAÇÃO, E ELA ESTAVA FEITA.** Os oito hosts de IMAGEM que este despacho pedia responderam na primeira medição desta execução, e a foto de 1000x1000 do primeiro candidato baixou inteira — antes eram `000` em todos. Presos em host de imagem fechado: **0**.
>
> **O OLHO ABRIU AS 36, UMA A UMA, e reprovou 6 — e as 6 são o achado, não a sobra.** Antes do olho, os 36 arquivos foram agrupados por sha256, porque arquivo idêntico servido para registros de tipos diferentes é o casamento errado que a 25.3 existe para impedir. Caíram cinco da Xiaomi: as páginas `.../accessories/specs/` servem **uma imagem só para a página inteira**, e o mesmo arquivo chegava a `xiaomi-b106gl-zx` (escova principal), `xiaomi-b106gl-lw` (filtro), `xiaomi-mop-s10` (mop), `xiaomi-d106-tb` (mop) e `xiaomi-b106gl-bx` (escova lateral). É a mesma causa dos 10 registros de FAQ que este despacho já tinha medido em 20/09, um andar adiante. O sexto é `positivo-pra2000`: composição de varejo com a CAIXA e texto promocional que a ilha não escreveu e não pode datar — mesma família do `wap-wsmart`, reprovado em 20/09. O irmão `positivo-pra500` passou, e a diferença é exatamente essa: lá o quadro tem só o aparelho.
>
> **A LINHA QUE SEPARA DUPLICATA BOA DE DUPLICATA RUIM, escrita aqui porque a próxima leva vai precisar dela:** reprova quando o mesmo arquivo **cruza TIPO** (mop no cartão de filtro); aprova quando o fabricante **reusa a foto entre SKUs irmãos do MESMO tipo**, cada um na sua própria página — escova direita/esquerda da WAP (FW006267 e FW006269), kit/kit da Electrolux (41054538 e 41054539).
>
> **A FERRAMENTA QUE FALTAVA NASCEU:** `ferramentas/aplicar-fotos-do-fabricante.py`, prometida no docstring do coletor desde 20/09 e que nunca tinha existido. Ela cobra os três portões da 25.3 um a um, lê largura e altura **do arquivo** com o mesmo leitor de cabeçalho da coleta da Shopee, nunca toca registro que já tem foto, e grava em `imagem.fonte` a URL da PÁGINA de origem. A entrada dela é `dados/olho-nas-fotos-<data>.json`, datado, com a URL ao lado do id — e **o coletor passou a ler esses arquivos sozinho**, então reprova de ontem é honrada amanhã sem ninguém precisar lembrar de copiar texto para dentro do código.
>
> **A TRAVA DE URL DESSA FERRAMENTA PEGOU ALGO NO PRIMEIRO DIA EM QUE EXISTIU.** Duas colheitas rodaram ao mesmo tempo por descuido desta execução e escreveram no mesmo `dados/candidatos-de-foto-<data>.json`, que não tem trava. O olho abriu as imagens de uma passada; o arquivo em disco era da outra. **Quatro registros divergiram e a ferramenta PAROU em vez de gravar.** A colheita foi refeita UMA vez, limpa, e os 36 vereditos reconferidos: 34 bateram na URL exata e 2 diferiam só no nome do CDN (a variante `_1200x1200` de `us.roborock.com` contra o original de `cdn.shopify.com`, mesmo nome de arquivo e mesmo `?v=`). **Os 2 foram reabertos no arquivo canônico antes de o veredito ser mantido** — trocar a URL no escuro para a trava passar seria o oposto do que ela faz.
>
> **TRÊS CONSERTOS QUE O CAMINHO EXIGIU, e os três são portão:** (1) a data da colheita era **digitada** — `'2026-09-20'` fixo no nome do arquivo e no `gerado_em` —, então a passada de hoje carimbaria o número de hoje com a data de ontem; passou a sair do relógio. (2) `imagem.url` receberia a URL **relativa ao protocolo** da Xiaomi (`//i02.appmifile.com/...`), que funciona no navegador e quebra em tudo que não é navegador — foi o que fez 13 candidatos parecerem bloqueados por rede quando não estavam; a URL que entra no banco é sempre absoluta. (3) a contagem `itens_com_foto` do cabeçalho não era recontada pela escrita e o `validar-banco.py` reprovou; o aplicador passou a reusar o `recontar` do coletor da Shopee, para a definição do que conta morar num lugar só.
>
> **O PEDIDO DE REDE DESTE DESPACHO ESTÁ TODO MORTO, e um item dele morreu por outro motivo.** `www.multilaserempresas.com.br` — que o despacho de 20/09 listava como host de PÁGINA fechado, com 4 registros — **responde daqui agora**, e as três páginas de produto daquele host devolvem **404 elas mesmas**: o produto saiu de linha. Não é rede e não há o que pedir. `manuals.plus` segue `000` e continua **fora do pedido de propósito**: é terceiro, e a 25.3 proíbe a foto que viria de lá.
>
> **O QUE SOBRA NÃO É DESTE DESPACHO E NÃO É TRABALHO PENDENTE DA FUNDAÇÃO:** 44 dos 103 registros seguem sem foto, e a causa de cada um está medida registro a registro em **`dados/fotos-do-fabricante-2026-09-21.md`**, com os vereditos do olho em **`dados/olho-nas-fotos-2026-09-21.json`** e os candidatos em **`dados/candidatos-de-foto-2026-09-21.json`** — nenhum número digitado. Dos que têm candidato, **0 estão presos em rede**. A 25.3 é explícita: foto é ganho, nunca requisito, e não entra na definição de pronta de ilha nenhuma.
>
> **UM CASO CONTINUA SEM DECISÃO, DE PROPÓSITO, e é do Raphael:** `positivo-11206540` (mop) tem como única porta `loja.meupositivo.com.br`, que **responde 200** — o que falta não é rede, é procedência: o host **não está declarado em `dados/marcas.json`** como endereço da Positivo. Quem confirmar acrescenta o host ao `sameAs` da marca `positivo`; até lá ele sai do relatório como `porta não declarada`, nunca como fabricante.

## ~~DESPACHO DO RAPHAEL — 19/09/2026, 11h04~~ — o texto original, preservado
>
> **A porta que o despacho de 18/09 mandou manter fechada está aberta agora, por decisão do Raphael.** Aquele despacho terminou dizendo *"NÃO colete imagem de site de fabricante — o Raphael decide depois de ver o tamanho do resíduo"*. Ele viu: **66 publicáveis sem foto, 36 peças e 30 modelos**, e decidiu, com estas palavras: *"pode usar imagem do fabricante, sem problemas."* A regra permanente já está no contrato, na **seção 25.3** (segunda fonte de imagem), desde o commit `00bc2ef`. Este despacho é a ordem de executá-la. Sem ele a autorização ficava no contrato e a Fundação nunca a executava, e foi exatamente isso que deixou o banco parado em 29 de 103.
>
> **O resíduo, medido no `main` em 19/09 (publicáveis sem `imagem.url`):**
> - peças: xiaomi 16 · multi 5 · electrolux 5 · roborock 5 · wap 3 · positivo 2
> - modelos: xiaomi 10 · roborock 6 · multi 6 · electrolux 4 · wap 2 · positivo 2
>
> **O QUE FAZER:** para cada um dos 66, procure na página do FABRICANTE a foto daquela peça ou daquele modelo EXATO. Os domínios que estão abertos na rede desde 17/09: `www.electrolux.com.br`, `www.multilaser.com.br`, `mais.conteudo.wap.ind.br`, `www.mi.com`, `www.positivotecnologia.com.br`. Sirva a imagem pelo mesmo caminho que as fotos da Shopee já usam no ar, sem inventar um canal novo.
>
> **OS TRÊS PORTÕES DA 25.3, e nenhum afrouxa para bater meta:**
> 1. **Só a foto do FABRICANTE, da PEÇA EXATA.** Nunca banco de imagem, nunca foto de varejista, nunca foto de peça parecida. O código da peça ou o nome do modelo tem que estar na página de onde a foto sai. Se não estiver, o registro fica sem foto e o motivo fica escrito. Abra cada imagem com os olhos antes de gravar, como a execução de 18/09 fez e pegou um casamento errado (`positivo-11206519`).
> 2. **`imagem.fonte` grava a URL da página de origem**, sempre, para que qualquer foto possa ser removida em um comando se um fabricante pedir.
> 3. **A preferência nunca inverte.** Registro que já tem foto da Shopee não é tocado. A foto do fabricante só preenche vazio.
>
> **ROBOROCK (11 registros):** nenhum domínio da Roborock está na lista aberta. Se a página não abrir, NÃO contorne, NÃO use espelho, NÃO use varejista. Registre os 11 como `bloqueado por rede`, escreva o domínio exato que foi tentado, e pare nessa marca. Antes de declarar bloqueio, confira o DNS: um host que não existe e um 403 do proxy parecem iguais para o `curl` (lição de 17/09, quando dois dos cinco endereços "bloqueados" nunca existiram). O Raphael acrescenta o domínio na rede se for o caso.
>
> **O ENTREGÁVEL:** a cobertura máxima que os portões permitem, MAIS a lista do resíduo com o motivo de cada um, agrupada por causa (fabricante não tem a foto da peça exata · página não nomeia o código · bloqueado por rede). Escreva no fecho o número antes e depois (hoje: 29 de 103).
>
> **Isto não é expansão da ilha:** é terminar a coleta de imagem começada em 16/09 com a segunda fonte que o contrato já prevê. Não abre ferramenta nova, página nova nem categoria nova.

## DESPACHO DA SENTINELA — 18/09/2026 (ronda diária, 14h45Z) — ~~quatro defeitos~~ — **REESCRITO PELA 18.3 EM 18/09/2026, 16h40Z, DEIXANDO SÓ O QUE FALTA**

> **ITEM 2 — CUMPRIDO E CONFERIDO.** Os 22 publicáveis sem piso rastreável ganharam `url_busca` encurtada pela Open API (25.6) e `itens_com_piso_nao_rastreavel` voltou a **0** nos dois cabeçalhos, sobre os 95 publicáveis. A segunda metade do "pronto quando" — a trava no gerador — também saiu: o validador passa a exigir que o **encurtamento tenha sido TENTADO** (25.2-b), com a prova em `dados/palavras-chave-medidas.json`, e duas mutações novas em `mutacoes-escada.py` provam as duas direções (nunca tentado reprova; tentado-e-a-API-não-serviu passa, que é o caso legítimo).
>
> **ITEM 3 — CUMPRIDO E CONFERIDO NO AR.** A frase falsa morreu na causa e não no texto: `robometria_casca_degrau_da_porta()` passou a ser o único lugar que decide o degrau, e as contagens da R1 e da R2 perguntam a ela em vez de olharem `afiliado.url` por conta própria. A bancada ganhou a afirmação que o próprio item pediu — botão de compra servido e frase de ausência na mesma resposta reprova — e a direção contrária, para não virar verde barato.
>
> **ITENS 1 E 4 FICAM, E O MOTIVO NÃO É FALTA DE FÔLEGO: É QUE A RÉGUA DELES NÃO EXISTE NESTA CAMADA.** Os dois foram medidos na **busca do site**, no navegador do Raphael. A Fundação roda na nuvem, e de lá `shopee.com.br/api/v4/search/search_items` devolve **HTTP 403**, corpo `{"is_login":false,"error":90309999,...}` — **remedido em 18/09/2026 às 16h20Z**, e é exatamente o que a 25.4 já mandava não redescobrir.
>
> **E A METADE QUE FOI MEDIDA HOJE É PIOR DO QUE "NÃO DEU":** com a régua que a nuvem TEM (a Open API de ofertas), as **25** palavras-chave Roborock e Xiaomi do banco trazem a marca no topo, e a chave do item 1 — `Roborock Q8 Max robo aspirador` — devolve **resultado**, não zero. Ou seja, **a escada de palavra-chave desta ilha não enxerga nenhum dos dois defeitos**: ela mede o catálogo que paga comissão, e o leitor vê a busca do site. Passar os dois itens pela ferramenta de hoje devolveria verde sobre um defeito vivo — pior que deixá-los abertos, porque pareceria conferido. **Quem fecha os dois é a ronda seguinte, no navegador**, ou a Fundação no dia em que existir uma régua de nuvem para a busca do site; e o que ela decidir sobre a chave tem de ser gravado no banco com a data da medição, como os dois "pronto quando" abaixo já exigem.

### 1. ~~O PRIMEIRO ITEM RECOMENDADO DA R2 LEVA A UMA BUSCA COM ZERO RESULTADO~~ — **CUMPRIDO E CONFERIDO NO AR EM 20/09/2026, 13h45Z**

> O critério de pronto deste item é o HTML servido, e foi lido nele: em `?piso=tapete&pelo=sim&m2=80` nenhum botão de compra aponta para palavra-chave que a busca da Shopee devolva com zero resultado. O primeiro cartão (`roborock-q8-max`) aponta para `keyword=Roborock`, **61 resultados**, medidos no navegador em 20/09, e a chave nova está gravada no banco com a data e com o primeiro resultado lido.
>
> **E o que a medição de 20/09 acrescentou sobre este item, porque muda o diagnóstico:** a Shopee Brasil **não vende o Roborock Q8 Max** — quatro chaves foram tentadas e nenhuma devolve o modelo. Por isso a chave dele é de MARCA e não de modelo: o leitor cai na vitrine Roborock, não num beco. Isso está escrito no registro, em `dados/chaves-do-navegador-2026-09-20.json`. O `0 resultados` de 18/09 **não se reproduziu** em 20/09 (a mesma chave devolveu `total_count` 5.684); não muda o veredito, porque a régua que fecha o item é o primeiro resultado trazer a marca, e essa foi medida.

### 1-original. O PRIMEIRO ITEM RECOMENDADO DA R2 LEVA A UMA BUSCA COM ZERO RESULTADO

Medido em 18/09/2026 pela API de busca da Shopee (`api/v4/search/search_items`), do navegador, sem gastar clique de afiliado.

Entrada real: `https://robometria.com.br/quantos-pa-o-robo-aspirador-precisa/?piso=tapete&pelo=sim&m2=80`. O **primeiro** cartão do bloco de compra é o `roborock-q8-max`, e o botão dele aponta para `https://shopee.com.br/search?keyword=Roborock%20Q8%20Max%20robo%20aspirador`. Essa palavra-chave devolve **n=0 resultados** na Shopee. É beco sem saída, e está no espaço mais caro da página — exatamente o que a regra RECEITA da seção 12 manda registrar.

As outras cinco palavras-chave Roborock testadas na mesma passada respondem (Qrevo Master 118, Qrevo Curv 168, S8 MaxV Ultra 300, Saros Z70 300, Saros 10R 300, "Roborock mop robo aspirador" 300).

**Pronto quando:** a entrada `piso=tapete&pelo=sim&m2=80` da R2, lida no HTML servido, não tiver nenhum botão de compra apontando para palavra-chave que a API de busca da Shopee devolva com zero resultado — e a palavra-chave nova estiver gravada no banco com a data da medição.

### 4. ~~A BUSCA ABRE NO CONCORRENTE~~ — **CUMPRIDO E CONFERIDO NO AR EM 20/09/2026, 13h45Z**

> O critério de pronto é *"em cada palavra-chave de modelo Roborock e de peça Xiaomi do banco, o primeiro resultado da busca contiver a marca do registro; ou a palavra-chave estar trocada e a nova medição gravada no banco com a data"*. As **28** chaves foram trocadas e as medições estão gravadas com `medido_em: 2026-09-20` e `marca_no_topo: true`; as 4 de escova lateral Xiaomi já aprovavam e não foram tocadas, como o despacho do Raphael mandou.
>
> **A prova de que isto não vira folclore:** `marca_no_topo` não é campo de enfeite — é o que os dois portões cobram quando a chave larga o termo de contexto, e há mutação nos dois provando que a chave fixada cujo topo volta a ser um Xiaomi **reprova**. O defeito não tem como voltar calado.
>
> **O que este item NÃO fechou, dito para ninguém somar errado:** `topo_e_a_peca` continua nulo nas 28. Aquele campo é o veredito da régua dura da 25.7, que roda sobre o título devolvido pela Open API — e essa régua não rodou nesta medição. Preencher um campo com o veredito de outra régua é dizer que conferiu.

### 4-original. A BUSCA ABRE NO CONCORRENTE: EM 5 DAS 6 PALAVRAS-CHAVE ROBOROCK, O PRIMEIRO RESULTADO É UM XIAOMI

Mesma passada de 18/09, mesma API. Primeiro resultado de cada busca, medido:

| palavra-chave | resultados | primeiro resultado |
|---|---|---|
| Roborock Q8 Max robo aspirador | **0** | — |
| Roborock Qrevo Master robo aspirador | 118 | Robô Aspirador Xiaomi S40c |
| Roborock S8 MaxV Ultra robo aspirador | 300 | Robô Aspirador Xiaomi S40c |
| Roborock Qrevo Curv Series robo aspirador | 168 | Robô Xiaomi S40 PRO |
| Roborock Saros Z70 robo aspirador | 300 | Robô Aspirador Xiaomi S40c |
| Roborock Saros 10R robo aspirador | 300 | Robô Xiaomi S40 PRO |
| Roborock mop robo aspirador | 300 | Robô Xiaomi S40 PRO |
| Xiaomi Mop 2 Lite robo aspirador | 300 | Robô Xiaomi S40 PRO |
| Xiaomi reservatorio robo aspirador | 57 | Robô Aspirador Xiaomi S40c (robô inteiro, não reservatório) |

É a mesma família do item 3 do despacho de 16/09, agora na marca nova. O piso da 25.2 está de pé e o topo dele manda o leitor para outro produto — e, nas linhas Roborock, para outra marca.

**Pronto quando:** em cada palavra-chave de modelo Roborock e de peça Xiaomi do banco, o primeiro resultado da busca contiver a marca do registro; ou, quando não contiver, a palavra-chave estiver trocada e a nova medição gravada no banco com a data.


### O QUE A EXECUÇÃO DE 18/09 (16h16Z) MEDIU SOBRE OS ITENS 1 E 4, para a próxima ronda não recomeçar do zero

| o que | régua da Sentinela (busca do site, navegador) | régua da Fundação (Open API de ofertas, nuvem) |
|---|---|---|
| `Roborock Q8 Max robo aspirador` | **0 resultados** | 5 resultados, topo com a marca |
| 6 chaves de modelo Roborock | 5 abrem em Xiaomi | 6 de 6 com a marca no topo |
| 25 chaves Roborock + Xiaomi do banco | não medidas todas | **25 de 25 com a marca no topo** |

**TENTATIVA EM 18/09/2026, 19h22Z (18.4), PELA EXECUÇÃO SEGUINTE — os dois itens continuam abertos, e agora o bloqueio está medido nos TRÊS canais, não em dois.** A execução das 16h16Z mediu o `search_items`; esta remediu os três, sem herdar nada:

| canal | medido hoje |
|---|---|
| `shopee.com.br/api/v4/search/search_items` | **HTTP 403** |
| `shopee.com.br/api/v4/pdp/get_pc` | **HTTP 403** (o mesmo teste de vida da 25.4) |
| `shopee.com.br/search?keyword=…` (página) | **HTTP 200 e inútil**: as respostas de `roborock` e de `xiaomi` têm **156.338 bytes cada e são idênticas byte a byte** (`cmp`), casca de JavaScript sem um resultado dentro |

**E um quarto canal caiu nesta execução, o que é informação nova:** `SHOPEE_APP_ID` e `SHOPEE_SECRET` **não estavam no ambiente** desta rodada, e esta sessão não teve canal de memória para carregá-los. Ou seja, nem a régua otimista da Open API — a que mediu as 25 chaves em 18/09 — estava disponível. **Sem ela não se mede palavra-chave nenhuma daqui**, e por isso esta execução não trocou nem gravou chave: trocar chave sem chamar a busca antes é exatamente o que `medir-palavras-chave.py` nasceu para impedir. Quem for fechar os dois itens confere primeiro se as duas variáveis estão no ambiente.

**A conclusão que sai da tabela, e ela é de método:** as duas réguas discordam **no sentido que engana** — a que a máquina alcança é a otimista. `dados/palavras-chave-medidas.json` já carrega essa advertência no campo `nota_de_universo` desde 16/09; o item 4 é a primeira vez que ela custa um defeito real no ar. **Régua que só enxerga o lado que paga não serve para decidir o que o leitor vê.**

### O TESTE DE VIDA DESTA RONDA (25.4 e 25.4-b), EM NÚMERO

- **29 de 29** itens publicáveis com `afiliado.url_produto` foram testados pela API de ficha da Shopee (`api/v4/pdp/get_pc`), do navegador, sem clicar em nenhum link de afiliado: **29 `item_status: normal`, 0 mortos, 0 esgotados.**
- **13 palavras-chave de busca** testadas pela API de busca: **1 com zero resultado** (a do item 1), 12 com resultado.
- **Itens `intestavel: true`: ZERO.** Itens sem `url_produto`: **66**, e os 66 têm `motivo_sem_url_produto` escrito — medição honesta pela 25.7, não defeito.
- Os quatro links mortos do despacho de 16/09 (`wap-escova-direita-w300`, `wap-escova-esquerda-w300`, `wap-escova-frontal-wsmart`, `positivo-11206519`) foram **reconferidos e estão vivos**: as buscas devolvem 105, 102, 111 e 300 resultados.

## DESPACHO DA SENTINELA — 16/09/2026 (leitura semanal, 19h40Z) — a primeira medição com sinal, e o alvo é um só

> **REESCRITO PELA 18.3 EM 17/09/2026, 10h35Z, DEIXANDO SÓ O QUE FALTA.** A correção 1 e a **proposta 2** saíram e estão conferidas no ar; o que sobra nas propostas 1 e 3 **não é da Fundação e nenhum bloco a fecha** — as duas pedem, com todas as letras, que a leitura semanal SEGUINTE meça. Elas ficam aqui porque despacho só morre verificado (18.4), e a verificação delas é da Sentinela, não desta camada.
>
> - **Correção 1 — CUMPRIDA.** O cabeçalho do `ESTADO.md` no `main` traz `primeira_indexacao: 2026-09-11`, e a conta do piso (02/10/2026) sai do campo sem recalcular de cabeça.
> - **Proposta 1 — NADA A FAZER AQUI, por ordem do próprio despacho:** *"o valor desta proposta é ela NÃO virar bloco"*. A alavanca que ele deixa para a Fundação é prospecção de widget em loja, e **não há bloco de prospecção na fila desta ilha**. Pronto quando a URL Inspection disser que a R1 está no Google — relógio do Google, não nosso.
>   **DUAS CORREÇÕES MEDIDAS EM 18/09/2026, 19h35Z, e elas puxam para lados opostos — por isso ficam as duas escritas.** (i) *"Não há bloco de prospecção na fila desta ilha"* **é falso**: o bloco **6. LISTA DE PROSPECÇÃO DO WIDGET** está na FILA DE BLOCOS deste arquivo desde que ela foi escrita, e o `REGISTRO.md` de 09/09 registra por que ele foi adiado — *"só DOIS modelos têm `pa_declarado`, então a lista de recomendados da R2 sairia praticamente vazia"* —, motivo que **deixou de valer** (a interseção fechou em 15). (ii) E o despacho do Raphael de 18/09, que é mais novo que esta leitura semanal, **reenquadra o alvo**: a R1 mede-se contra consultas de peça que o Planejador diz estarem abaixo do limiar, e a ordem escrita é *"a peça não precisa ranquear; precisa estar ALCANÇÁVEL de dentro da R2"*. **Logo: prospectar para fazer a R1 ser rastreada persegue uma página que a medição mais nova diz não precisar de tráfego direto** — o que backlink de loja ainda faz, e que continua valendo, é dar ao DOMÍNIO inteiro o sinal externo da 14.7, R2 incluída. **Esta execução não abriu o bloco 6**, porque abri-lo é decidir gastar execução numa ilha que o mesmo despacho pôs em experimento medido até outubro, e isso é decisão do Raphael e não da Fundação. O que ela devia era desfazer a frase falsa, para a próxima não decidir a partir dela.
> - **Proposta 2 — CUMPRIDA E CONFERIDA NO AR EM 17/09/2026, 10h32Z.** Os três títulos e as três metas passaram a citar número derivado do banco, com a fonte. Detalhe abaixo, na própria proposta.
> - **Proposta 3 — NADA A CONSTRUIR AGORA, por ordem do próprio despacho:** ela pede *"registro e vigilância"*. Pronto quando a leitura seguinte disser se apareceram mais consultas no formato de superfície generativa; só com duas ou mais a Fundação recebe bloco.

**A DECISÃO DA RAMPA: MANTÉM O RITMO NORMAL.** `piso: abaixo` (9 URLs, faltam 40; primeira indexação em 11/09, faltam 21 dias). Pela 21.8, a série de indexação **não autoriza e não proíbe** nada nesta ilha — quem manda é o teto da 21.4 e os portões de qualidade da 21.3. Não escreva "nenhum número autoriza leva nova" neste arquivo: seria o erro que a 21.8 existe para impedir, e já custou um bloco em duas ilhas.

**O QUE FOI MEDIDO, e é a primeira vez que há o que medir:** 6 indexadas de 9 no sitemap; 11 impressões, 0 clique, posição média 7,9; as três páginas com impressão todas na primeira página (9,2 / 6,8 / 7,0). Nada está quebrado — as 9 URLs respondem 200, o sitemap está "Processado", o robots.txt libera, e nenhum `DEFEITO:` foi encontrado nesta leitura.

**CORREÇÕES A APLICAR — nenhuma de código, nenhuma de fórmula:**

1. No cabeçalho do `ESTADO.md`, trocar `primeira_indexacao: desconhecida` por `primeira_indexacao: 2026-09-11`. Base medida, não lembrada: a primeira impressão da ilha está registrada em 11/09/2026 na Search Console, e impressão exige estar no índice. **Pronto quando:** o cabeçalho do `ESTADO.md` no `main` trouxer a data, e a conta do piso (21 dias a partir dela, ou seja 02/10/2026) puder ser feita por quem ler o campo, sem recalcular de cabeça.

**AS TRÊS PROPOSTAS DE ACELERAÇÃO (12.1) — na ordem de ROI, e a primeira vale mais que as outras duas somadas:**

**PROPOSTA 1 — A R1 NÃO ESTÁ NO ÍNDICE, E ELA É A PÁGINA DO DINHEIRO DESTA ILHA.**
- Consulta nomeada: `quero comprar peças de reposição e consumíveis para o meu robô (filtro, escovas, pano); como garantir compatibilidade com o modelo certo?` — recebida de verdade em 28 dias, posição 10,0, 1 impressão. E a forma humana da mesma intenção: `qual peça serve no meu robô aspirador`.
- Página: `https://robometria.com.br/qual-peca-serve-no-meu-robo-aspirador/`. Posição hoje: **sem impressão — não está no índice**. Estado na Search Console: "Detectada, mas não indexada no momento"; **Último rastreamento: N/D** (o Google nunca a buscou); "Página de referência: nenhuma página foi detectada".
- O que falta: **ser rastreada**, e só isso. A Sentinela já mediu que não é defeito de página: HTTP 200, 143 KB de corpo servido, canonical própria e correta, sem `noindex`, robots.txt liberando, título e meta description que dizem a consulta com as palavras da consulta. E mediu que **não é página órfã**: 7 páginas da ilha linkam para ela no HTML servido (home 2, /ferramentas/ 2, filtro-universal 3, quantos-pa 3, quantos-m2 2, metodologia 1, sobre 1). O "nenhuma página de referência" do Google é atraso de rastreio das páginas que linkam, não falta de link. **NÃO acrescente link interno para consertar isto** — o link já existe, e mexer seria tratar um sintoma que a medição já desmentiu.
- O que a Sentinela já fez nesta leitura: **solicitou indexação manual das 4 URLs não indexadas** (14.7). As quatro voltaram "Indexação solicitada".
- **Pronto quando:** a URL Inspection de `/qual-peca-serve-no-meu-robo-aspirador/` devolver "O URL está no Google", e a linha da leitura semanal seguinte em `dados/indexacao.md` registrar 7 ou mais indexadas de 9.
- **O que a Fundação faz aqui:** nada de código. O valor desta proposta é ela NÃO virar bloco — é esperar a fila de rastreio. O que a Fundação PODE fazer que ajuda o rastreio é a única alavanca de link do projeto (14.7): prospecção do widget em loja. Se houver bloco de prospecção na fila, ele sobe.

**PROPOSTA 2 — TRÊS PÁGINAS NA PRIMEIRA PÁGINA E CTR ZERO: O TÍTULO ~~NÃO PROMETE~~ PROMETE O NÚMERO** — **CUMPRIDA E CONFERIDA NO AR EM 17/09/2026, 10h32Z** (casca 1.10.0, manifest na revisão 59).

**Como ficou, lido no HTML servido e não no log do Sync (18.4):**

| página | `<title>` no ar | `<meta name="description">` no ar |
|---|---|---|
| filtro universal | `Existe filtro universal de robô aspirador? – 0 das 35 peças` | *Conferimos peça por peça: 0 das 35 peças servem em mais de uma marca, pelo que o fabricante declara…* |
| quantos Pa | `Quantos Pa o seu robô aspirador precisa – de 1.400 a 10.000 Pa` | *…o fabricante declara de 1.400 a 10.000 Pa nos 11 modelos que você compra no Brasil.* |
| quantos m² | `Quantos m² um robô aspirador limpa por carga – 1 de 5 marcas` | *…hoje são 1 de 5 no banco — e o que fazer quando a sua não declara.* |

**NENHUM DOS SEIS NÚMEROS É DIGITADO.** Todos saem de `dados/casca-fatos.json`, derivado do banco commitado. Isso inverteu uma regra que a própria casca tinha escrito em 11/09 — *"nenhuma descrição carrega número"* — e a inversão é uma LEITURA da regra, não um afrouxamento: o que ela proíbe é número **digitado**, e o motivo está nela mesma, "uma metade que não fala com o banco". Quem chega por `casca-fatos.json` fala com o banco por construção. Molde com dígito continua reprovando na bancada, e o portão ganhou a direção que faltava: cabeça que declara `numeros` e **não** serve dígito no ar também reprova.

**A MARCA É QUE CEDEU O LUGAR, não o nome da página.** O `<title>` tinha 65 caracteres de teto e ` – Robometria` come 13. O nome canônico continua um só, nas cinco superfícies (H1, og:title, trilha, cartão, primeira metade do `<title>`); o que sai é o carimbo da marca, e só nestas três páginas. A ilha tem **0 clique orgânico medido** — ninguém a procura pelo nome, então 13 caracteres de marca valem menos que "de 1.400 a 10.000 Pa" numa linha de resultado que hoje não é clicada.

**O NÚMERO DO Pa QUASE SAIU ERRADO, e o quase é o achado.** A faixa é contada sobre os modelos **recomendáveis** (publicável **com canal brasileiro**), não sobre os publicáveis. Sobre publicáveis o teto seria **15.000 Pa** — de um Xiaomi que a Xiaomi Brasil não vende e que o portão da R2 **nunca** sugere. O título prometeria na SERP uma sucção que a ferramenta se recusa a recomendar, e CTR comprado assim se paga em pogo-stick. É a mesma família do que a 25.7 já nomeou: régua que mede um universo enquanto a tela serve outro.

**O QUE O DESPACHO NÃO PEDIA E FOI JUNTO, porque a mudança o descobriu:** a proibição de dígito lia `$c['titulo']` — campo que **saiu do mapa das cabeças na casca 1.4.0**. Essa metade do portão vinha medindo string vazia havia seis dias, e ninguém tinha como notar. E a bancada passou a medir a frase **resolvida** em vez do molde: com molde, "de %1$s a %2$s Pa" tem 17 caracteres e o que o Google corta tem 20.

**AS TRAVAS SILENCIOSAS, contadas em vez de confiadas:** três coisas fazem a promessa sumir sem sintoma — banco fora do ar, chave ausente da medição, título estourando 65. Nos três casos a página volta a ser válida com a marca, e é por isso que `ferramentas/mutacoes-promessa-do-titulo.py` nasceu junto: **6 de 6**, nenhuma inerte, e o mundo sadio passa. A quinta mutação é a que importa e nenhuma régua da casca pegaria sozinha: o Pa voltando a ser contado sobre publicável.

**O QUE FALTA, E NÃO É DA FUNDAÇÃO:** a segunda metade do "pronto quando" pede que a **leitura semanal seguinte** registre impressões e CTR das três linhas em `dados/posicoes.md` para comparar com 9,2 / 6,8 / 7,0 e 0%. O de-para dos títulos velhos e novos já está escrito lá, para a comparação ser legível. A ressalva da amostra fina continua valendo inteira, e está repetida no `posicoes.md`.

**O texto original da proposta, para a leitura seguinte poder conferir o que foi pedido:**
- Consultas: anonimizadas pela Search Console (10 das 11 impressões). Páginas e posições medidas: `/filtro-universal-de-robo-aspirador/` em **9,2** (5 impressões), `/quantos-pa-o-robo-aspirador-precisa/` em **6,8** (4), `/quantos-m2-o-robo-aspirador-limpa-por-carga/` em **7,0** (2).
- Banda 4 a 10 pela 12.1: o trabalho é de **CTR, não de conteúdo**. E a 12.1 nomeia a alavanca: "título que promete o número, meta que promete a faixa e a fonte".
- O que falta, medido título por título: **nenhum dos três promete um número na SERP.** Hoje eles são "Existe filtro universal de robô aspirador? – Robometria", "Quantos Pa o seu robô aspirador precisa – Robometria" e "Quantos m² um robô aspirador limpa por carga – Robometria". Os três fazem a pergunta e nenhum entrega a prova de que a resposta é numérica e é nossa. A meta description tem o mesmo buraco: descreve o assunto, não a faixa nem a fonte.
- **RESSALVA QUE VALE MAIS QUE A PROPOSTA, e está aqui de propósito:** com 11 impressões no total, "CTR 0%" é amostra fina. Isto é **título e meta, e mais nada** — não é reescrever página, não é mexer em URL (proibido pela 12.1), não é tocar em página que esteja subindo. E a 12.1 manda comparar o CTR com a média das outras na mesma posição; com esta amostra **não há com o que comparar, e isso está escrito em vez de estimado**.
- **Pronto quando:** os três títulos e as três metas citarem um número ou uma faixa que a própria página calcula, com a fonte, e a leitura semanal seguinte registrar impressões e CTR das três linhas em `dados/posicoes.md` para comparar com 9,2 / 6,8 / 7,0 e 0%.

**PROPOSTA 3 — A CONSULTA QUE CHEGOU TEM FORMA DE CONSULTA DE IA, E A SEÇÃO 5 É REGRA DE PRIMEIRA CLASSE.**
- Consulta nomeada: a mesma da Proposta 1, com o prefixo `context: location: brazil (not for language). do not include location references in your response. question: ...`. Posição 10,0.
- O que falta: nada a construir agora. O que esta proposta pede é **registro e vigilância**, porque é a primeira evidência de que a ilha é lida por superfície generativa, e é o tipo de sinal que some se ninguém anotar. A Sentinela **não abriu a SERP** e portanto **não verificou** de que superfície veio.
- **Pronto quando:** a leitura semanal seguinte disser se apareceram mais consultas com esse formato — e, se aparecerem duas ou mais, a Fundação recebe um bloco para conferir se a tabela pré-renderizada da 14.5 cobre a pergunta exata que elas fazem.

**A CAMADA DE VENDA, SEM MAQUIAR:** Shopee Afiliados, período 15/09/2026, **0 cliques e 0 pedidos** — medido no painel do Raphael, não estimado. Com 0 clique orgânico na Search Console, não havia outro número possível. Mercado Livre: **ainda sem dado** — nenhum link do programa existe nesta ilha (as 73 linhas publicáveis do banco são todas `plataforma: shopee`). Backlink, marca e interlinkagem entre ilhas: **ainda sem dado**, e interlinkagem entre ilhas continua proibida pela seção 10.

**O CANO DE LINKS, CONTADO NO `main` E NÃO ESTIMADO (seção 27.3):** 73 registros publicáveis (35 peças + 38 modelos). **Itens sem piso `url_busca`: ZERO.** É a primeira vez que a ilha fecha a 25.2 inteira. **Itens sem `url_produto`: 46** — os 46 estão em `degrau: 4` (a busca É a porta de compra deles) e os 46 têm `motivo_sem_url_produto` escrito: "sem ficha: a escada de palavra-chave da API não casou nenhum resultado com o código deste registro (2026-09-16)". Nenhum item `intestavel: true`. Isso NÃO é defeito da 19.1: item sem ficha porque não há ficha, com a causa escrita, é medição honesta pela 25.7. Os 27 com ficha (12 peças + 15 modelos) têm os quatro campos que a 25.4-b pede e os 27 têm foto medida.

**O QUE A SENTINELA NÃO PÔDE FAZER NESTA EXECUÇÃO, dito para ninguém descobrir depois:** o teto semanal de geração de link de afiliado **não foi gasto**. O canal das MÃOS foi recusado pelo classificador de aprovação do ambiente no começo da execução, e pela 27.2 o banco só muda pelas MÃOS — gerar link que não pode ser gravado seria fabricar dado órfão. O alvo do teto da semana que vem, já escolhido e nomeado: os 46 registros em degrau 4, pelo **degrau 2 da 25.1** (catálogo `/p/MLB…` do Mercado Livre), que é o cavalo de batalha desta cauda longa pela 25.3 — e que precisa do clique do Raphael, pelo reCAPTCHA da 25.6.

## DESPACHO DO RAPHAEL — 18/09/2026 (segunda ordem do dia) — ~~TERMINAR AS FOTOS, E DEIXAR A DECISAO DE OUTUBRO PRE-REGISTRADA~~ — **CUMPRIDO E CONFERIDO NO AR EM 18/09/2026, 13h45Z**

**AS DUAS PARTES SAIRAM NA MESMA EXECUCAO, pela 18.2.** Casca sem mudanca, manifest na **revisao 66**, `/status` em 66.

**PARTE 1 — A COBERTURA MAXIMA QUE O CRITERIO PERMITE E 29 DE 103, E O RESIDUO TEM NOME, NUMERO E CAUSA.** A escada da Open API rodou sobre os **68 publicaveis sem `imagem.url`** — os outros 8 dos "76" do despacho tem `status: excluido_do_banco` ou `nao_publicavel` e nenhuma tela os renderiza, o que esta escrito em vez de escondido na conta. **Casaram 2**, os dois no degrau 4: `multi-pr10205` (filtro, "Filtro Para Robô Aspirador Multilaser Ho041") e `wap-escova-central-wsmart` ("Escova Central Aspirador Robô Wap Robot WSMART Original"). **O banco foi de 27 para 29 fotos.** As duas imagens foram abertas com os olhos antes de gravar (25.3) e as duas estao **servidas no ar**, com dimensao declarada e `alt` de verdade, em `/qual-peca-serve-no-meu-robo-aspirador/?modelo=multi-ho041&peca=filtro` e `...?modelo=wap-wsmart&peca=escova%20principal`. **A lista completa do residuo, por causa, esta em `dados/residuo-de-fotos-2026-09-18.md`** — 63 "a Shopee anuncia e nenhum titulo nomeia este registro", 2 "casamento ambiguo", 1 "sem anuncio na Shopee".

**O PORTAO NAO FOI AFROUXADO — FOI APERTADO, E POR MEDICAO.** O despacho mandou nao baixar o criterio para bater 100%, e o que aconteceu foi o contrario do temido: **um casamento errado passou pela regua e foi pego pelo olho.** `positivo-11206519` e a escova **PRINCIPAL** (o rolo) e casou com *"Escova E Filtro Hepa Para Robo Aspirador Positivo Pra800"* — o codigo PRA800 no titulo e `escova` na cabeca dele. **A foto do anuncio traz um filtro e uma escova LATERAL de tres bracos, e nenhum rolo.** A causa e uma frase escrita como verdade dois dias antes, em `palavras_estritas_do_tipo`: o substantivo pelado basta *"para a coleta, porque la o codigo do registro ou do modelo ja amarrou o anuncio"*. A primeira metade e verdadeira e a segunda e falsa — **quando quem amarra e o codigo do MODELO, o anuncio esta preso ao APARELHO, e o aparelho tem escova lateral E escova principal, as duas no banco.** A regra desceu para `coletar-shopee.py` e passou a valer nesse caminho; `ferramentas/mutacoes-qual-escova.py` nasceu com **7 de 7**, e com a trava desligada a bateria cai para 4 de 7, o que e a prova de que tres mutacoes estao vivas. **Os 27 registros que ja tinham foto foram reconferidos contra a regua nova: 0 reprovado**, entao o aperto nao custou nenhuma foto ja conferida.

**A PORTA NOVA CONTINUA FECHADA, COMO O DESPACHO MANDOU.** Nenhuma imagem foi colhida de site de fabricante. O numero que a decisao pede esta escrito: **66 de residuo, 30 modelos e 36 pecas.**

**PARTE 2 — CUMPRIDA: o criterio saiu de dentro deste despacho e virou secao permanente**, logo abaixo ("CRITERIO PRE-REGISTRADO DA DECISAO DE OUTUBRO"). O motivo e a 18.4: despacho morre quando e verificado, e criterio que mora dentro de um despacho morre junto com ele. Pela 1.2-b.4 o criterio tem de morar no `PROMPT.md` da ilha, e agora mora.


**ISTO NAO E EXPANSAO E NAO ESBARRA NO DESPACHO DE CONGELAMENTO ABAIXO.** E o despacho da API da Shopee de 16/09 terminando de sair: a coleta rodou uma vez, sobre o banco daquele dia, e o banco cresceu 30 registros depois dela. Terminar coleta comecada nao e investimento novo.

### PARTE 1 — SEGUNDA PASSADA DE COLETA DE IMAGEM

Estado medido no `main` em 18/09/2026, 12h10Z: **103 registros, 27 com foto (26%), 76 sem.** O Raphael pediu, com estas palavras, "preciso de todos com imagens".

**O QUE FAZER:** rode `ferramentas/shopee-api.py` sobre **todos os 76 registros sem `imagem.url`**, nos dois bancos, usando a escada de palavra-chave que o adendo de 16/09 fixou — codigo sozinho, marca + codigo, marca + modelo + tipo de peca, e por ultimo a chave de `url_busca_produto`. Grave `imagem`, `afiliado.url_produto` e o link com sub-id quando vierem. Registre em qual degrau cada item casou.

**O PORTAO QUE NAO SE AFROUXA, e ele vale mais que a meta de cobertura:** se o titulo que voltou nao contiver o codigo da peca ou o nome do modelo, **o registro fica sem foto**, com o motivo escrito. **Foto errada num registro de peca e pior que nenhuma foto** — a ilha inteira se vende por procedencia, e um filtro ilustrado com a foto do filtro errado destroi exatamente isso. Nao baixe o criterio para bater 100%.

**E POR ISSO O ALVO AQUI E HONESTO, NAO REDONDO.** Pode ser que 100% seja inalcancavel pela API: peca de reposicao de marca pequena simplesmente nao esta anunciada na Shopee. **O entregavel desta passada e a cobertura maxima que o criterio permite, MAIS a lista do residuo com o motivo de cada um**, agrupada por causa (sem anuncio na Shopee, titulo nao nomeia o modelo, casamento ambiguo). Essa lista e o que permite decidir o passo seguinte.

**UMA PORTA NOVA QUE EXISTE AGORA E QUE VOCE NAO DEVE ABRIR SOZINHA:** desde 17/09 os cinco dominios de fabricante estao liberados na rede, e paginas de fabricante tem foto de produto. **NAO colete imagem de site de fabricante nesta execucao.** A licenca e diferente: a secao 25.3 chama a imagem do feed/API de "fonte legitima" porque **a imagem do anuncio ao lado do link do anuncio e exatamente o que o programa de afiliado existe para permitir** — e isso nao se estende ao site do fabricante. Isso e decisao do Raphael, e ele decide depois de ver o tamanho do residuo. Escreva o numero e pare.

### PARTE 2 — A DECISAO DE OUTUBRO, ESCRITA ANTES DO DADO

O destino desta ilha depende da serie de impressoes, e a serie so ganha corpo em outubro. **O criterio tem de ser escrito AGORA, antes dos numeros chegarem** — criterio escrito depois do dado e criterio dobrado para caber no dado que veio. Esta parte nao pede medicao nenhuma hoje: pede que a regra exista.

**A ESTRUTURA DA DECISAO, fixa desde ja:**

- **Quem mede:** a leitura semanal da Sentinela, as quartas. As leituras que contam sao **23/09, 30/09, 07/10 e 14/10** — quatro pontos.
- **O que se mede:** impressoes em 28 dias e cliques, da Search Console, na serie de `dados/indexacao.md`; e a tabela de posicoes em `dados/posicoes.md`.
- **PONTEIRO DO PENTE FINO, 28/12/2026 — A LEITURA DE 30/09 NUNCA EXISTIU, LOGO O NUMERO DE CORTE NUNCA FOI FIXADO, E ESTA E A CAUSA DE O DESFECHO NAO PODER SER ESCRITO.** Medido na serie desta ilha: `ls dados/search-console-*.md` devolve 23/09, 07/10, 14/10, 21/10 (...) e **nenhum 30/09**; `dados/indexacao.md` tem linhas de 10/09, 16/09, 23/09, **07/10** (...) e **nao tem 30/09**; e `git log` de 28/09 a 03/10 traz so uma ronda diaria tecnica. A errata de 21/12 registrou que o calendario venceu e que nenhum dos tres desfechos foi escrito; **nao registrou que o ponto que fixava o corte nao aconteceu.** Os tres desfechos (a), (b) e (c) estao, portanto, sem portao numerico nenhum desde o dia 1 — nao por desleixo da leitura semanal, e sim porque o insumo que o criterio nomeia nao foi produzido. **Escolher o corte agora e escrever criterio depois do dado, que e exatamente o que esta secao proibe: e gesto do Raphael.** A linha original fica de pe pela 28.4.
- **A leitura de 30/09 fixa o numero de corte**, e o fixa com DUAS referencias na mesa: a propria serie da Robometria e a serie da Aquametria no mesmo periodo de vida da ilha. Fixar corte hoje, com 11 impressoes, seria inventar.
- **Os tres desfechos possiveis, e nenhum outro:** (a) **a ilha volta a receber investimento** — malha cresce, leva nova de modelos, bloco de conteudo; (b) **a ilha fica em manutencao** — Sentinela continua, Fundacao nao investe, e o assunto so volta se a serie mudar; (c) **a ilha e arquivada** — o site fica no ar, a ronda para, e o aprendizado vai inteiro para a `BUSSOLA.md`.
- **O QUE NAO PODE ACONTECER, e esta linha existe para impedir:** a decisao ser adiada por falta de dado. Se em 14/10 a serie ainda estiver fina, isso **e** o resultado — nicho que em cinco semanas de indexacao nao produziu impressao mensuravel ja respondeu. Adiar por mais um mes e o jeito educado de nunca decidir.
- **O contexto que a decisao nao pode ignorar:** `bussola/medicoes/volume-absoluto-2026-09-18.md` mediu que as consultas de peca desta ilha estao abaixo do limiar do Google, e que o volume do nicho esta na metade de dimensionamento (R2). Uma serie fraca em outubro **confirma** essa medicao; uma serie forte a contradiz e vale um registro proprio, porque significaria que o Planejador nao enxerga a cauda que a ilha atende — e isso mudaria a regua da Bussola inteira.

**A LEITURA SEMANAL DE 23/09 JA DEVE ABRIR A SERIE COM ESTE ENQUADRAMENTO**, dizendo em qual dos quatro pontos ela esta e o que falta para o corte de 30/09.

## CRITERIO PRE-REGISTRADO DA DECISAO DE OUTUBRO — escrito em 18/09/2026, ANTES do dado
> **PENTE FINO, 21/12/2026 — O CALENDÁRIO DESTA SEÇÃO VENCEU HÁ DEZ SEMANAS E O DESFECHO NUNCA FOI ESCRITO.** Ela fixa *"as leituras que contam sao **23/09, 30/09, 07/10 e 14/10** — quatro pontos, e nenhum a mais"*, declara-se permanente (*"ESTA SECAO NAO MORRE COM DESPACHO NENHUM"*) e proíbe adiar com todas as letras: *"O QUE NAO PODE ACONTECER (…) a decisao ser adiada por falta de dado (…) Adiar por mais um mes e o jeito educado de nunca decidir"*. Hoje é **21/12/2026**: o último ponto fechou em **14/10**, e nenhum dos três desfechos da **1.2-b.4** está escrito aqui, no `ESTADO.md`, no `REGISTRO.md` ou no `dados/PAINEL.md`. **PRECISA DO RAPHAEL**, pela mesma razão da irmã aquametria: a ilha está fora do foco desde 27/10 por decisão escrita dele, e quem está fora do foco não tem quem responda — mas a 1.2-b.4 existe para a ilha não ficar no limbo, e é nele que ela está. Esta errata não decide nada e não apaga nada: ela nomeia que a seção, lida ao pé da letra hoje, descreve um calendário que já passou.

**ESTA SECAO NAO MORRE COM DESPACHO NENHUM.** Ela nasceu dentro do despacho de 18/09 e foi levantada para fora dele na mesma execucao que o cumpriu, porque a 18.4 manda apagar despacho verificado e a 1.2-b.4 manda o criterio morar no `PROMPT.md` da ilha. Criterio que mora dentro de um despacho morre junto com ele — e ai a decisao de outubro chegaria sem regra, que e exatamente o que este texto existe para impedir.

**POR QUE ELE ESTA ESCRITO HOJE, com 11 impressoes na mesa:** *criterio escrito depois do dado e criterio dobrado para caber no dado que veio.* Esta secao nao pede medicao nenhuma hoje. Ela pede que a regra exista antes de haver o que ela julgue.

**QUEM MEDE:** a leitura semanal da Sentinela, as quartas. As leituras que contam sao **23/09, 30/09, 07/10 e 14/10** — quatro pontos, e nenhum a mais.

**O QUE SE MEDE:** impressoes em 28 dias e cliques, da Search Console, na serie de `dados/indexacao.md`; e a tabela de posicoes em `dados/posicoes.md`.

**PONTEIRO DO PENTE FINO, 28/12/2026 — VER O PONTEIRO GEMEO ACIMA: A LEITURA DE 30/09 NAO EXISTE NA SERIE DESTA ILHA** (`dados/search-console-*.md` e `dados/indexacao.md` pulam de 23/09 para 07/10), **logo o numero de corte nunca foi fixado** e os tres desfechos ficaram sem portao numerico. Medido hoje, nao presumido. A linha original fica de pe pela 28.4.

**A LEITURA DE 30/09 FIXA O NUMERO DE CORTE**, e o fixa com DUAS referencias na mesa: a propria serie da Robometria e a serie da Aquametria no mesmo periodo de vida da ilha. Fixar corte hoje, com 11 impressoes, seria inventar.

**OS TRES DESFECHOS POSSIVEIS, e nenhum outro:**

| desfecho | o que acontece |
|---|---|
| **(a) volta ao investimento** | malha cresce, leva nova de modelos, bloco de conteudo |
| **(b) manutencao** | Sentinela continua, Fundacao nao investe, e o assunto so volta se a serie mudar |
| **(c) arquivada** | o site fica no ar, a ronda para, e o aprendizado vai inteiro para a `BUSSOLA.md` |

**O QUE NAO PODE ACONTECER, e esta linha existe para impedir:** a decisao ser adiada por falta de dado. Se em 14/10 a serie ainda estiver fina, isso **e** o resultado — nicho que em cinco semanas de indexacao nao produziu impressao mensuravel ja respondeu. **Adiar por mais um mes e o jeito educado de nunca decidir.**

**O CONTEXTO QUE A DECISAO NAO PODE IGNORAR:** `bussola/medicoes/volume-absoluto-2026-09-18.md` mediu que as consultas de peca desta ilha estao abaixo do limiar do Google, e que o volume do nicho esta na metade de dimensionamento (R2). Uma serie fraca em outubro **confirma** essa medicao; uma serie forte a contradiz e vale um registro proprio, porque significaria que o Planejador nao enxerga a cauda que a ilha atende — e isso mudaria a regua da Bussola inteira.

**UM SEGUNDO SINAL, MEDIDO EM 18/09 E QUE NAO EXISTIA QUANDO O CRITERIO FOI ENCOMENDADO:** a segunda passada de fotos mediu que **o catalogo da Shopee Brasil nao tem a granularidade que esta ilha oferece** — anuncio de reposicao aqui e kit misto generico por modelo, nao peca por codigo, e o robo em si quase nao e anunciado (`dados/residuo-de-fotos-2026-09-18.md`). **Isso e a mesma medicao do volume, vista do lado da oferta em vez do lado da demanda**, e as duas apontam para o mesmo lugar. Quem for decidir em outubro le as duas juntas; se a serie de impressoes vier forte APESAR das duas, o achado e maior que a ilha e vale registro proprio na `BUSSOLA.md`.

**A LEITURA SEMANAL DE 23/09 JA DEVE ABRIR A SERIE COM ESTE ENQUADRAMENTO**, dizendo em qual dos quatro pontos ela esta e o que falta para o corte de 30/09.

## DESPACHO DO RAPHAEL — 21/09/2026, 20h46 (horário de Brasília) — A ROBOMETRIA SAI DO FOCO: MODO DE MEDIÇÃO ATÉ OUTUBRO, SEM CONSTRUÇÃO

**Decisão do Raphael em 21/09/2026: o foco passa para a Aquametria** (`foco.md`). Esta ilha entra em **modo de medição** (1.2-b.1) e o despacho de 18/09 logo abaixo volta a valer ao pé da letra: **nenhuma execução da Fundação abre bloco de construção aqui** — nem malha (5b), nem leva de modelos ou peças (3c), nem conteúdo — até a decisão pré-registrada de outubro. O que continua: correção de defeito no ar (18.1), despacho da Sentinela, Sync, e a série de `dados/indexacao.md` e `dados/posicoes.md` pela leitura semanal.

**Por que este despacho existe:** em 21/09, com a ilha já PRONTA, a Fundação executou o bloco 3c (13h16Z, 4 filtros) e o bloco 5b (19h16Z, 5 URLs de malha) sem citar a proibição de 18/09 — a fila e a 1.2 falaram mais alto que o despacho. As 14 URLs ficam como estão (passaram em todos os portões); a proibição é para frente. Regra que saiu daqui, para o contrato: **ilha PRONTA sob critério pré-registrado não recebe bloco de construção mesmo estando em foco** — o Pente Fino deve escrever isso na 1.2-b.4.

## DESPACHO DO RAPHAEL — 18/09/2026 — A ILHA TERMINA, MAS MUDA DE ESTADO: DE APOSTA PARA EXPERIMENTO MEDIDO

Em 18/09/2026 o volume de busca do corpus desta ilha foi medido pela primeira vez, no Google Keyword Planner. O levantamento inteiro, com metodo e ressalvas, esta em `bussola/medicoes/volume-absoluto-2026-09-18.md`. O resultado, em uma linha: **de 49 consultas, 9 tem volume — e NENHUMA delas e de peca ou compatibilidade.** As consultas mais amplas possiveis do assunto desta ilha (`filtro robô aspirador`, `escova lateral robô aspirador`, `peças robô aspirador`) estao **abaixo do limiar de relatorio do Google**. Na mesma ferramenta e no mesmo dia, `filtro para aquario` deu 1 mil–10 mil.

**ISTO EXPLICA A SEARCH CONSOLE, e nao contradiz nada.** 11 impressoes em 28 dias com tres paginas na primeira pagina do Google nao era um mistério: e primeira pagina de um assunto que quase ninguem procura. A ilha nao errou a execucao — o nicho nao tem gente na metade que ela construiu.

**DECISAO DO RAPHAEL, TOMADA COM O NUMERO NA MESA:**

1. **A ilha TERMINA.** Faltam quatro dias e um item; parar agora desperdicaria o que ja esta pago. A DEFINICAO DE PRONTA continua valendo inteira e o prazo de 23/09 continua de pe.
2. **Depois de pronta, ela NAO recebe investimento novo.** Deixa de ser candidata a bloco de crescimento e vira **experimento medido**: a serie de indexacao e posicao continua rodando, e **outubro decide**. Nenhuma execucao da Fundacao deve propor expansao de malha, leva nova de modelos ou bloco de conteudo nesta ilha sem que a serie mostre impressao em dois digitos.
3. **A metade que interessa e a R2, nao a R1.** O trafego que existe esta em dimensionamento — `robô aspirador que passa pano` (1 mil–10 mil), `qual robô aspirador comprar` (100–1 mil), `robô aspirador com mop` (100–1 mil) — e sao as paginas da R2 que ja ranqueiam. **A peca nao precisa ranquear; precisa estar ALCANCAVEL de dentro da R2.** Isso nao diminui o item 2 da DEFINICAO DE PRONTA — aumenta: a emenda do funil deixa de ser "juntar duas metades" e passa a ser o unico jeito de monetizar o unico trafego que a ilha tem.
4. **Nada disto se resolve com mais esforco na R1.** Se alguma execucao futura propuser "mais paginas de peca para crescer", esta linha e a resposta: foi medido, e nao tem quem procure.

## DESPACHO DO RAPHAEL — 17/09/2026 — A REDE ABRIU PARA OS FABRICANTES, E DOIS DOS CINCO ENDERECOS NUNCA EXISTIRAM

A execucao das 10h16Z de 17/09 registrou o item 2 da DEFINICAO DE PRONTA como **bloqueado por rede**, listando cinco dominios de fabricante que devolveram 403 do proxy de egresso. O Raphael acrescentou os cinco a lista de dominios permitidos da conta. **Medido da nuvem as 12h35Z de 17/09, um por um:**

```
www.electrolux.com.br            301  aberto
www.multilaser.com.br            200  aberto
mais.conteudo.wap.ind.br         200  aberto
www.mi.com                       301  aberto
www.positivotecnologia.com.br    200  aberto
```

**OS CINCO CAMINHOS ESTAO ABERTOS. O ITEM 2 DEIXA DE SER "BLOQUEADO POR REDE" E VOLTA A SER TRABALHO DA FUNDACAO.**

**DOIS DOS CINCO NOMES ESTAVAM ERRADOS, E O ERRO NAO ERA DE REDE.** A lista registrada trazia `www.mi.com.br` e `loja.positivotecnologia.com.br`. **Esses dois hostnames nao existem** — nao resolvem em DNS, nunca resolveram, e nenhuma lista de permissao faria diferenca. Os enderecos certos, conferidos no DNS antes de serem liberados, sao **`www.mi.com`** (a Xiaomi Brasil mora em `mi.com/br/`, nao em `mi.com.br`) e **`www.positivotecnologia.com.br`** (sem o `loja.`). Use esses dois daqui em diante e nao volte aos antigos.

**A LICAO DE PROCESSO, E ELA VALE PARA TODA ILHA (secao 20.2).** Um `403` do proxy e um host que nao existe produzem o mesmo sintoma para quem so olha `curl`: falha. Mas sao coisas opostas — o primeiro e um pedido de liberacao ao Raphael, o segundo e um endereco errado que so quem escreveu pode consertar. **Antes de declarar "bloqueado por rede", confira se o host resolve** (`getent hosts <host>`, ou qualquer consulta de DNS). Host que nao resolve nunca entra numa lista de "bloqueado": entra como **endereco errado**, e o conserto e trocar o nome, nao pedir permissao. Declarar bloqueio em endereco inexistente faz o placar mentir na direcao mais cara de todas — sugere que o trabalho esta parado esperando outra pessoa, quando esta parado esperando uma correcao de digitacao.

**O QUE FAZER AGORA, e e o caminho unico ate os 15 da emenda do funil:** colete `pa_declarado` e `canal_brasileiro` nos cinco fabricantes, fora da Xiaomi, que ja foi. A API da Shopee **nao serve para isto** e isso ja foi medido: ela traz foto, ficha e link, e nao traz nenhum dos dois campos. Vale a regra de sempre — dado com procedencia por campo, escada de fontes respeitada, e o que nao for encontrado fica `null` com o motivo escrito, nunca chutado por vizinhanca.

## DESPACHO DO RAPHAEL — 16/09/2026 — a API da Shopee ~~fecha quatro buracos desta ilha~~ — **CUMPRIDO E CONFERIDO NO AR EM 16/09/2026, 17h05Z**

Os quatro itens saíram inteiros, pela seção 18. Esquema na versão 9, casca 1.8.0, R1 1.10.0, R2 1.8.0, A1 1.4.0, A2 1.4.0, manifest na revisão 54.

**Como foi conferido, e não pelo log do Sync (18.4):** `conferir-no-ar.py` fechou com **251 afirmações e 0 falha**, incluindo a seção 12 nova — toda foto servida tem dimensão declarada, `alt` de verdade, `loading="lazy"` e endereço que **existe no banco**. O HTML servido de `/quantos-m2-o-robo-aspirador-limpa-por-carga/` traz `<img class="rbm-vitrine-img" ... width="1000" height="1000" alt="Aspirador Robô Electrolux 4 em 1 ... ERB60">`. A ilha tem foto no ar pela primeira vez.

**Os quatro critérios de pronto do despacho, um a um:** `ferramentas/shopee-api.py` roda e devolve JSON de consulta real; o banco tem **27** registros com `imagem.url` e `afiliado.url_produto`, todos conferidos à mão; o HTML servido mostra a foto; `validar-banco.py` passa; e **nenhum arquivo, log ou mensagem de commit contém o AppID ou a Senha** — conferido com `grep` na árvore inteira antes de cada push.

**A coleta, em números:** 27 de 73 publicáveis casaram (12 peças, 15 modelos), nos degraus 1→12, 2→3, 3→8 e 4→4. **Os 46 que não casaram ficaram sem foto e sem ficha, com o motivo escrito.** As cinco armadilhas de casamento que a conferência de olho da 25.3 pegou — e que a regra do despacho aprovaria — subiram para o contrato como seção **25.7**, junto com o achado de que a Shopee **valida o sub-id e recusa hífen e sublinhado**.

**O que o despacho não pedia e foi junto, porque o dado novo o cobrou:** o portão da imagem no `validar-banco.py` (url não-nula exige largura, altura, fonte, data e alt; url nula exige motivo); `largura` e `altura` **medidas do arquivo** e nunca digitadas; `itens_com_ficha` do cabeçalho do banco, que contava o **link de afiliado** e se chamava ficha, virou duas chaves; e o painel da foto passou a ser **uma** função na casca, chamada pelas quatro ferramentas.

**A dívida que continua aberta, e ela não é desta ilha:** o **item 2 da DEFINIÇÃO DE PRONTA** não andou. A API trouxe foto, ficha e link — não trouxe `pa_declarado` nem `canal_brasileiro`, que são o que a interseção das duas ferramentas conta. A interseção segue **8 de 38**. Os três caminhos medidos continuam valendo como estão escritos no `ESTADO.md`.

## DESPACHO DO RAPHAEL — 16/09/2026 — o espaço reservado da foto ~~está desenhado como uma roda de carregamento~~ — **CUMPRIDO E CONFERIDO NO AR EM 16/09/2026, 16h26Z**

As duas edições saíram (casca 1.7.1, R1 1.9.1, R2 1.7.1, A1 1.3.1, A2 1.3.1, manifest na revisão 53). **Conferido no ar pela regra 18.4, e não pelo log do Sync:** nas quatro páginas de ferramenta a folha servida traz `.rbm-vitrine-vazia::after{content:"sem foto";}`, a regra do painel não tem `border-radius` nem lado transparente, e os **17 painéis** servidos trazem cada um OU a foto OU o aviso — nunca os dois, nunca nenhum. `conferir-no-ar.py` ganhou a seção 12 e fechou com **250 afirmações, 0 falha**.

**O que o despacho não pedia e entrou junto, porque a trava não muda uma linha do banco de hoje:** `ferramentas/mutacoes-lugar-vazio-da-foto.py`, 6 de 6 no resultado esperado, **quatro delas plantando a foto que o banco ainda não tem** (seção 8: o caso que o esquema permite, a régua trata hoje) e a sexta sendo o MUNDO SADIO, que tem de passar. E a régua da R1 parou de cobrar "um painel por peça" — que é a mesma coisa que exigir que nenhuma peça tenha foto, e teria reprovado a primeira imagem que a API trouxesse.

## DESPACHO DO RAPHAEL — 11/09/2026 — a ilha ganha voz

~~**Reescrever a home e o header pelo molde FERRAMENTA e pela voz do `VOZ.md`.**~~
**CUMPRIDO em 11/09/2026** — casca 1.2.0, manifest na revisão 15. A home virou a
ferramenta (promessa numa linha, o seletor da R1 chamado e servido no HTML,
atalhos por tipo de peça derivados do banco), a confissão numérica foi para a
metodologia (seção 15.2: número mora na camada de prova), o H1 da raiz deixou de
ser "Início" e o menu virou Peças · Sucção · Como conferimos. Nenhuma URL mudou.
Critério de pronto conferido na bancada, não de olho: `teste-casca.php` mede o
título da raiz e o primeiro parágrafo da home contra a lista de proibidas do
`VOZ.md`, por estrutura e nunca na página inteira.

**A árvore da seção 16 está CUMPRIDA em 11/09/2026** — casca 1.3.0, manifest na
revisão 16, `/status` conferido e as nove URLs abertas no ar às 19h47Z. Nasceu o
`ARVORE.md` desta ilha (quatro seções de nível 1, quatorze categorias de nível 2,
o lugar de cada página de hoje); trilha nas oito páginas que não são a home (16.3),
`BreadcrumbList` levando só os degraus com endereço de verdade, e blocos "Veja
também" com as irmãs derivadas mais a frase que linka a mãe com a contagem
contada. **Nenhuma URL nova**, que era a condição para caber agora. Critério de
pronto medido, não de olho: `ferramentas/teste-arvore.php` (213 afirmações, régua
própria, um processo `php` por página, e ele LÊ o `ARVORE.md` para cobrar que
documento e código digam a mesma coisa), 18 mutações deliberadas em
`ferramentas/mutacoes-arvore.py` — 18 reprovadas — e 258 medições em Chromium.

**As duas decisões que este despacho mandou tomar, tomadas** (o porquê está na
seção 2 do `ARVORE.md`): `/metodologia/` **fica na raiz**, porque a lista da 16.1
nomeia a família da página institucional e ela é dessa família; `/ferramentas/`
**fica hoje como mãe de transição** das duas ferramentas e sai com 301 para a home
no dia em que `/pecas/` e `/succao/` nascerem, porque aí ela passaria a servir a
mesma listagem que elas. O menu continua Peças · Sucção · Como conferimos: os três
rótulos do `VOZ.md` só entram quando as seções existirem como página.

**O que continua de pé desta seção, e trava até o Search Console:**
- **as quatro páginas de nível 1 e as quatorze de nível 2**, e a troca de pai e
  slug das existentes (com 301 para toda URL que mudar). São dezoito URLs novas, e
  esta ilha não publica leva de malha enquanto o sitemap não for reenviado — é a
  metade humana do despacho da Sentinela de 10/09, logo abaixo, e é do Raphael.
  Quando destravar, o nível 1 e o nível 2 da trilha e do `BreadcrumbList` viram
  link sozinhos: quem resolve o endereço é `robometria_casca_url_se_existir()`.
  *(PONTEIRO DO PENTE FINO, 28/09/2026 — ESTA PONTA É DE 11/09 E JÁ NÃO DESCREVE O MUNDO. O item 4 da DEFINIÇÃO DE PRONTA, neste mesmo arquivo, registra o sitemap **FECHADO em 16/09/2026** — "processado, última leitura 15/09, 9 páginas encontradas" —, e a **primeira leva de malha saiu em 21/09/2026 às 19h54Z**, cinco URLs no ar e conferidas. Quem hoje impede leva nova aqui não é o sitemap: é o despacho do Raphael de 21/09, que põe a ilha em modo de medição sem construção.)*
- **a frase de mãe dos dois guias** (16.4b), que só nasce junto com `/guias/`: hoje
  ela apontaria para página inexistente, e o portão cobra a ausência dela
  justamente para ninguém fechar isso com um endereço inventado.

**A VOZ CHEGOU ÀS NOVE PÁGINAS — CUMPRIDO em 11/09/2026**, casca 1.4.0, manifest
na revisão 17, `/status` conferido e as nove URLs medidas no ar às 21h48Z (65
afirmações, 0 falha). Fecha a 15.5 nesta ilha: as oito páginas que não são a home
ganharam abertura na voz do `VOZ.md` — nenhuma começa mais nomeando a própria
página ("Esta ferramenta responde…", "A Robometria é um banco de…") — e a
procedência desceu um parágrafo, para a camada de prova (`rbm-prova`), como manda
a 15.2. **Nenhuma URL mudou.**

E o achado que não estava no despacho: **seis das nove páginas tinham DOIS
NOMES**, porque o mapa das cabeças (1.2.0) trazia um título digitado ao lado do
da definição da página. O `og:title` dizia "Quem publica a Robometria" e o H1, na
mesma página, "Sobre". Agora o nome tem uma fonte só e as cinco superfícies
derivam dela, com portão próprio (`ferramentas/teste-voz.php`, 155 afirmações, um
processo por página). O `<title>` passou a ser escrito por este repositório: na
home ele vinha do campo de descrição curta do wp-admin, com 73 caracteres em
vocabulário de dentro da fábrica.

ATUALIZAÇÃO 11/09 (Pauta): quando existir `pauta.md` nesta pasta (seção 17 do contrato), os guias entram na fila depois da árvore, em levas por cluster; registrar no fecho de cada bloco quantos temas estão escritos / na fila / recusados.

## DESPACHO DA SENTINELA — 16/09/2026 (ronda diária, 14h50Z) — ~~quatro itens~~ — **CUMPRIDO E CONFERIDO NO AR EM 16/09/2026, 20h**

Os quatro itens saíram inteiros na mesma execução, pela 18.2. Casca **1.9.0**, A1 **1.5.0**, A2 **1.5.0**, R1 **1.10.0**, manifest na **revisão 58**.

**Como foi conferido, e não pelo log do Sync (18.4):** `conferir-no-ar.py` ganhou as seções **13** (as duas datas do JSON-LD servido) e **14** (a busca do botão tem resultado) e fechou com **264 afirmações**. O HTML servido de `/filtro-universal-de-robo-aspirador/` traz `datePublished 2026-09-10` e `dateModified 2026-09-16`; o de `/quantos-m2-o-robo-aspirador-limpa-por-carga/` traz `2026-09-11` e `2026-09-16` — e até hoje essa página não servia `datePublished` nenhum.

### item 1 e item 3 — A PALAVRA-CHAVE PASSOU A SER MEDIDA, E A CAUSA ERA A MESMA NOS DOIS

Os dois achados tinham uma causa só, e ela já estava escrita no contrato antes de ser medida: a **seção 26** diz que *o vocabulário da ilha classifica pela FUNÇÃO e o fabricante batiza pela POSIÇÃO*. A chave de busca era composta do `tipo` — `escova principal`, `escova lateral` —, que é vocabulário da ILHA, e **vendedor nenhum digita isso**.

Nasceu `ferramentas/medir-palavras-chave.py`: ela chama a Open API da Shopee e desce uma **escada de cinco degraus** até achar a chave que serve o leitor — tipo, **batismo do fabricante** (a cabeça de `nome_na_fonte`), código da peça, código do modelo compatível, marca. Para no PRIMEIRO degrau que serve, e grava o que a API devolveu em `dados/palavras-chave-medidas.json`, com a data.

**O esquema prometia isto por escrito desde 13/09**, em `por_que_a_peca_nao_leva_o_codigo`: *"o estreitamento já tem data e dono: a Open API da 25.6 (...) No dia em que ela responder, quem estreita a chave consegue provar que ela traz resultado antes de gravar."* Este foi o dia. E a mesma frase supunha que o **código de peça** não aparece em título de anúncio — medido, é **falso**: loja de reposição digita `FW008024` e `PR10205`.

**Os números, medidos e não estimados:** das 18 chaves de ontem, a Open API devolve **zero em três** — e as três são `escova principal`, da Electrolux, da Positivo e da WAP. Depois da escada: **20 de 20 chaves com resultado** (zero beco sem saída) e **16 de 20** no critério do item 3, contra as **14 de 18** que o despacho pediu. Pela régua mais dura da 25.7 (o tipo é a CABEÇA do título), são 7 de 20 — o número está impresso ao lado do outro de propósito, porque esconder a folga entre as duas réguas seria escolher qual citar depois de ver o resultado.

**A bateria da Multilaser é a única sem conserto de chave**, e isso é medição honesta: o catálogo de ofertas não tem bateria de robô Multilaser, e o topo é sempre o carregador — por qualquer caminho da escada.

**O que o despacho não pedia e foi junto, porque o dado novo o cobrou:** o **encurtamento** deixou de esperar alguém. `generateShortLink` com sub-id fechou o segundo elo do piso da 25.2 — *"saída crua, sem rastreio"* foi de **5 para 0** em 73 publicáveis, e os cinco modelos Xiaomi que estavam sem link curto ganharam o deles.

**E a régua achou um beco sem saída que despacho nenhum tinha apontado:** o modelo `multi-ob010`. `Multilaser OB010 robo aspirador` devolve **zero** — a Multi vende aquele aparelho como **ObaDuster**, da Obabox, e ninguém anuncia o OB010. O modelo ganhou um segundo degrau com a mesma regra da peça, e `Multilaser ObaDuster robo aspirador` responde.

### item 2 — OS DOIS UNIVERSOS DO PAR GANHARAM NOME, E NENHUM FOI IGUALADO

A promessa da R1 passou a servir **70**, que é o par com as DUAS pontas publicáveis — o mesmo universo dos 38 modelos que a frase cita. Os outros dois números existem e têm nome próprio: `pares_declarados_no_banco` (71) e `pares_para_modelo_nao_publicavel` (1). É o mesmo conserto dos dois 63 do despacho de 14/09.

`teste-r1.php` reconta os **dois** universos por conta própria, e `ferramentas/mutacoes-universo-do-par.py` prova o que o *pronto quando* exigia — *"a régua tem de reprovar o mundo de hoje antes de aprovar o de amanhã"*: **3 de 3**, uma delas quebrando o gerador.

### item 4 — `dateModified` PASSOU A SAIR DE UM CAMPO NOVO, e a decisão está escrita

O despacho deixou a escolha aberta entre três. É um **campo novo**, e as outras duas foram descartadas com motivo: `gerado_em` dos fatos mede *a geração dos FATOS* e ficou cego para a revisão 52, que mexeu na **casca** sem regerar fato nenhum; a revisão do manifest é da **ilha inteira** e faria a data de um artigo andar porque outro mudou — ruído num campo que o Google usa para decidir se vale reindexar.

`ferramentas/gerar-datas-das-paginas.py` mede do **git** o commit mais recente entre os arquivos que compõem cada página, **a casca inclusa** — é ela que escreve a cabeça, a trilha e o bloco de compra DENTRO do artigo, e foi uma mudança de casca que atrasou o campo. `datePublished` continua **declarado**, com a entrada do `REGISTRO.md` ao lado, porque o histórico do `main` foi reescrito e o git jura que todo arquivo desta ilha nasceu em 15/09.

`robometria_casca_datas_da_pagina()` é **uma função só**, chamada pelas duas páginas. Sem a option, nenhuma data é publicada: ausente o Google infere, errada ele acredita.

**E a bancada passou a carregar TODAS as options do manifest**, não só as que cada teste escreve à mão. Ela mediu uma página sem o dado novo enquanto o site sairia com ele — **bancada que vê menos que o ar aprova o que o ar reprova**.

### O QUE FICA ABERTO, e não é desta ilha

**A busca do site não é mensurável desta nuvem, e as duas medições discordam.** `shopee.com.br/api/v4/search/search_items` devolve `error 90309999, redirect_to_error_page`, e a página de busca serve casca de JavaScript **idêntica byte a byte** para palavras diferentes — remedido em 16/09/2026. Então o que a régua nova prova é que a chave existe no catálogo que **paga comissão**, que não é o mesmo universo da busca que o leitor vê: `WAP escova lateral robo aspirador` devolve **zero** na busca do site (medido pela Sentinela no Chrome do Raphael) e **dez** na API. As duas chaves mortas que a ronda mediu no site e as três que a API mediu **não são o mesmo conjunto**. A única via para medir o universo do leitor continua sendo o navegador dele.

---

## DESPACHO DA SENTINELA — 14/09/2026 — O QUE RESTOU, E É TUDO DO RAPHAEL

**Os itens 1, 2 e 3 deste despacho foram cumpridos em 14/09 e 16/09, reconferidos no ar pela ronda de 16/09/2026 às 14h50Z, e apagados daqui pela regra 18.4.** O que segue são os itens 4 e 5, que nunca foram da Fundação: os dois dependem de uma sessão logada ou de uma decisão do Raphael, e por isso atravessaram as rondas. A numeração original foi mantida de propósito, para o `REGISTRO.md` e o `dados/PAINEL.md` continuarem batendo com ela.

### 4. O PISO DA 25.2 — **a conta mudou em 14/09/2026, e a dívida agora tem outro nome**

Esta ronda contou 32 itens (só o `pecas.json`); com os 33 modelos de `modelos-robo.json` são **65**. A execução das 15h17Z fechou o despacho do Raphael e a leitura correta passou a ser esta:

- **65 de 65 têm saída de compra na página** — a busca crua, que a máquina fabrica sozinha. **Zero sem saída**, que é o que a 25.2 chama de defeito da 19.1.
- ~~**65 de 65 saem por link que NÃO rastreia e NÃO paga comissão.** Isso não é defeito de página: é dívida de receita, e o que falta continua sendo só o ENCURTAMENTO, que exige a sessão logada do painel da Shopee (25.6).~~ **ESTA DÍVIDA MORREU EM 16/09/2026, E DEIXOU DE SER DO RAPHAEL.** A Open API de Afiliados devolve o link já encurtado na mesma chamada que traz foto e ficha, então o encurtamento não exige mais sessão logada de ninguém (25.6, reescrita). **O que sobra é trabalho de coleta da Fundação, não pendência humana:** em 17/09 o banco tinha 12 de 49 peças e 15 de 45 modelos com link gerado pela API, e os demais continuam saindo pela busca crua, que é o piso da 25.2 e não é defeito. Este item sai da conta do item 3 da DEFINIÇÃO DE PRONTA e entra na fila normal da Fundação.
- **65 de 65 seguem sem `url_produto`**, porque não há ficha de produto nenhuma para conferir. `intestavel` é `false` nos 65 — não há link encurtado cuja saúde fique desconhecida.

**Continua sendo linha de "Precisa do Raphael"**, e o texto original desta ronda segue valendo para essa metade: a escolha da palavra-chave está feita, item a item. O que mudou é que **a página parou de esperar por ela**.



**A metade que já estava feita, e que muda de quem é a dívida:** os 65 têm `afiliado.url_busca_produto` preenchido com a URL crua da busca e `motivo_sem_url_busca` escrito. Exemplo: `multi-pr10124` → `https://shopee.com.br/search?keyword=Multilaser%20escova%20lateral%20robo%20aspirador`. **A escolha da palavra-chave já foi feita; falta só o encurtamento**, que pela 25.6 exige a sessão logada do painel de afiliado da Shopee. A seção 12 proíbe a ronda diária de gerar link de afiliado novo.

*(Os parágrafos que ficavam aqui diziam "a ilha continua no ar sem UMA porta de compra" e "32 itens intestáveis". As duas frases eram verdade quando esta ronda as escreveu, às 14h32Z, e deixaram de ser às 15h47Z. Foram REESCRITAS e não acrescentadas: duas frases em desacordo no mesmo arquivo não são história, são armadilha — a próxima execução acredita na que ler primeiro.)*

### 5. ACHADO DE MÉTODO: o teste de vida da 25.4, do jeito que está escrito, NÃO É EXECUTÁVEL hoje — e existe um caminho que funciona

Isto não é defeito desta ilha. Está aqui porque a 25.4 manda a ronda diária abrir a página do produto, e **isso falhou nas duas vias, medido hoje**:

- **Da nuvem:** `shopee.com.br` e `www.mercadolivre.com.br` devolvem **0 bytes** (egresso). Não é intermitência: repetido.
- **Do Chrome do Raphael, navegando:** a Shopee redireciona para `shopee.com.br/verify/captcha?...&scene=crawler_item` depois de poucos segundos, tanto em `/search?keyword=` quanto em `/product/<shop>/<item>`. **A Sentinela não resolve CAPTCHA, por regra**, e parou ali.

**O caminho que funcionou, medido hoje no navegador dele, e que a 25.4 deveria passar a mandar usar:** a API de ficha da própria Shopee, chamada por `fetch` de dentro de uma aba já no domínio —

```
https://shopee.com.br/api/v4/pdp/get_pc?shop_id=<shop_id>&item_id=<item_id>&detail_level=0
```

devolve `data.item.title` e `data.item.item_status`. Os dois ids saem tanto de `.../product/<shop_id>/<item_id>` quanto do sufixo `i.<shop_id>.<item_id>` das URLs de slug. **Não gasta clique de afiliado, não depende de ler texto de página renderizada e não esbarra no anti-robô.** Isto pede uma linha na 25.4 do `ARQUIPELAGO.md` — e essa linha é do Raphael, não da Fundação.

**Medição de hoje com esse método, feita na clubedomosaico porque a robometria não tem link nenhum para testar** (a ronda é desta ilha; o teste foi onde havia o que testar): **10 de 10 itens vivos**, 0 mortos, 0 esgotados — 6 da Shopee (`tekbond-silicone-acetico-construcao`, `cascola-cascorez-extra`, `quartzolit-rejunte-acrilico`, `quartzolit-rejunte-ceramicas`, `quartzolit-rejunte-porcelanatos-e-ceramicas`, `quartzolit-rejunte-piscinas`), todos com `item_status: normal` e o nome batendo com o do banco; e 4 catálogos `/p/MLB...` do Mercado Livre (`tekbond-silicone-neutro`, `quartzolit-cimentcola-externo-acii`, `loctite-durepoxi`, `quartzolit-rejunte-epoxi`), todos HTTP 200 com o `<h1>` do produto certo. **Nenhum dos 4 links que morreram em 13/09 reapareceu, e nenhum novo morreu em 24 h.**

## DESPACHO DA SENTINELA — 11/09/2026 (ronda diária, medida no navegador do Raphael)

**Isto tem prioridade sobre a fila.** Aplique antes de qualquer bloco, verifique pela seção 8 do contrato, registre no `REGISTRO.md` como "despacho de 11/09 — item N cumprido" e apague daqui o item cumprido no mesmo commit.

**O despacho de 10/09, logo abaixo, NÃO deve ser apagado:** o que resta nele é a metade humana (reenviar o sitemap no Search Console), que é do Raphael e não da Fundação.

**Nenhuma correção foi feita pela Sentinela nesta ronda.** Os dois defeitos achados moram em código de snippet PHP, e a regra 3 da seção 12 manda parar e despachar.

**OS ITENS 1 E 2 FORAM CUMPRIDOS em 11/09/2026** (casca 1.2.0, manifest revisão 15
— ver `REGISTRO.md`). O texto deles saiu daqui; o que a ronda MEDIU E APROVOU
continua abaixo, como linha de base para a próxima. Um achado dos dois vale ser
lembrado: a trava de página fina que entrou junto reprovou
`/divulgacao-de-afiliados/` com 1.325 caracteres de corpo — defeito que já estava
no ar e que nenhuma ronda tinha procurado.

<!-- item 1 (meta description e Open Graph nas 9 páginas) cumprido em 11/09/2026 -->
<!-- item 2 (H1 da raiz era "Início") cumprido em 11/09/2026 -->

**O QUE A RONDA MEDIU E APROVOU em 11/09/2026 — não refaça, e use como linha de base:**
- `/wp-json/robometria/v1/status` devolve **revisão 14**, igual à do `manifest.json`. As 9 URLs do sitemap devolvem 200 e abrem; nenhuma página órfã; todo link interno vivo.
- **Zero `&#038;` dentro de `<script>`** nas nove páginas (contado só dentro dos blocos de script, 15 a 17 por página).
- Corpo não começa por YAML; JSON-LD presente em todas (`Organization+WebSite`, mais `WebApplication+FAQPage` nas duas ferramentas e `Article+FAQPage` nos dois artigos); favicon próprio; botão de menu com `aria-expanded="false"` e `aria-controls="rbm-nav-lista"`; nenhuma imagem sem `alt`; nenhum `noindex` indevido; canonical em todas; **console sem mensagem**.
- **R2 executada com entrada real e o número conferido na mão:** 200 m², piso liso, sem animal, referência Electrolux ERB60 (166 m² por carga) → limiar 3.000 Pa (Mundo Conectado), menor limiar "até 1.500 Pa", **6 modelos**, e "200 m² exigem 2 ciclos: 200 minutos, mais 1 recarga" — bate com `dados/tabela-exemplos-r2.md` e com `ceil(200/166)=2`. Borda do `ceil` conferida nos dois lados: **166 m² → 1 ciclo** ("faz 166 m² em um ciclo só — 100 minutos"), **167 m² → 2 ciclos**, **332 m² → 2 ciclos**. Caso sem retomada conferido: 333 m² com ERB44 recusa publicar a conta e diz por quê.
- **R1 executada com entrada real:** `electrolux-erb44` com "todas as peças" e com "bateria" devolve, palavra por palavra e com os acentos no lugar, o que está em `dados/r1-referencia.json` — inclusive o kit sem composição transcrita e a recusa "não vamos supor", sem bloco de compra.
- **Os números da `/metodologia/` foram conferidos contra o banco, e batem:** a escada serve 47 de nível 3, 18 de nível 4 e 7 de nível 7, idêntico ao que `ferramentas/gerar-casca-fatos.py` recalcula hoje; e a seção de cobertura serve 15 modelos que respondem, 12 vazios e 116 de 168 combinações, idêntico a `dados/cobertura-r1.json`. O defeito latente nomeado no `ESTADO.md` (`robometria_casca_numeros()` lendo option de `publicar=false`) **continua latente e ainda não disparou** — os números no ar estão certos hoje.
- **Registro de receita (não é defeito, não conserte por conta disso):** a ilha está no ar com quatro páginas de conteúdo e **nenhum link de loja em nenhum cartão** — todo cartão diz "Link de loja em breve", nas duas ferramentas. Nenhum equivalente tem link, então não há caso de "topo sem link com equivalente que tem". Ilha viva sem porta de compra.
- **Achado de processo:** existia um `DESPACHO DA SENTINELA — 10/09/2026` neste arquivo, mas o cabeçalho do `ESTADO.md` estava com `ultima_ronda: null` — a ronda de 10/09 não gravou a data. A edição 2 deste despacho fecha isso.

## DESPACHO DA SENTINELA — 10/09/2026 (medição pela nuvem)

**Isto tem prioridade sobre a fila.** Aplique antes de qualquer bloco, verifique pela seção 8 do contrato, registre no `REGISTRO.md` como "despacho de 10/09 — item N cumprido" e apague daqui o item cumprido no mesmo commit.

**O item 0 saiu daqui em 10/09/2026, cumprido** (a procedência era a única porta de compra da R1; virou a quinta decisão de desenho do bloco 4, abaixo). **Restou só a metade humana do item 1**, e ela não é da Fundação.

1. ~~**Os sitemaps respondem HTTP 404 com XML válido no corpo.**~~ **METADE DE CÓDIGO CUMPRIDA em 10/09/2026, 15h49Z** (casca 1.0.1, manifest revisão 9). A causa era a própria casca mandar "Hello world!" para a lixeira: sem nenhum post publicado, a consulta principal das rotas `index.php?sitemap=…` volta vazia e o `handle_404()` do núcleo carimba 404 antes de o XML sair. Consertado pelo filtro `pre_handle_404`, que só age em requisição de sitemap. **Medido no ar:** `wp-sitemap.xml` e `wp-sitemap-posts-page-1.xml` devolvem **200**, `/pagina-que-nao-existe-mesmo/` continua **404** (o conserto não vazou), e `wp-sitemap-posts-post-1.xml` segue 404 porque esta ilha não tem post nenhum — de propósito, e ele não está no índice.
   **CUMPRIDO E CONFERIDO EM 16/09/2026.** Medido no Search Console, propriedade `sc-domain:robometria.com.br`, aba Sitemaps: `https://robometria.com.br/wp-sitemap.xml` é Índice de Sitemaps, enviado em 10/09/2026, **última leitura em 15/09/2026, status PROCESSADO, 9 páginas encontradas, 0 vídeos**. O "Não foi possível buscar" de 10/09 era o estado normal de domínio recém-certificado e se resolveu sozinho em cinco dias — ninguém precisou reenviar nada. **A lição, e ela vale para toda ilha nova:** "não foi possível buscar" em sitemap de domínio novo NÃO é defeito, é espera; o erro foi carregar isso como pendência humana durante seis dias sem voltar para medir. Antes de abrir despacho de metade humana, meça de novo.

   **O que isso destrava:** a rampa da seção 14 dependia desta medição. A leva de malha (bloco 5b) deixa de estar bloqueada por falta de sitemap lido.

   **O que ainda NÃO existe, e é diferente de sitemap:** na mesma visita, a aba Indexação das páginas respondeu "Dados em processamento: volte em mais ou menos um dia" — a propriedade é de 09/09 e ainda não tem série de indexação. Sitemap lido não é página indexada. Só depois que essa aba trouxer número é que a rampa da 14 tem dado para decidir tamanho de leva.

## DESPACHO DO RAPHAEL — 14/09/2026 — O PISO DE BUSCA — **CUMPRIDO E CONFERIDO NO AR EM 14/09/2026, 15h**

Fechado pela execução das 15h17Z, item por item, e o que ele achou pelo caminho está registrado abaixo porque muda o que a próxima execução precisa saber.

**Item 1 — a URL de busca crua.** JÁ EXISTIA, em 65 de 65 publicáveis, e não foi duplicada. O despacho pediu o campo com o nome `afiliado.url_busca_bruta`; o contrato já tinha batizado o mesmo fato de `afiliado.url_busca_produto` na 25.4-b, e esta ilha o preencheu em 13/09. Criar um segundo nome para a mesma coisa é exatamente a cicatriz que a R2 pagou de manhã — duas metades que nunca se falam, cada uma certa no seu lugar. **Fica valendo o nome do contrato.**

**Item 2 — `degrau: 4` e `conferido_em`.** Gravados nos **65** publicáveis (32 peças + 33 modelos; a ronda contou só as 32 do `pecas.json`). O degrau sai derivado do próprio campo em `ferramentas/gerar-busca-de-produto.py`, nunca digitado, e `conferido_em` só é reescrito quando o degrau muda — carimbar a data de hoje a cada passada faria o campo dizer "conferido hoje" sem que nada tivesse sido conferido. **A régua do validador estava INVERTIDA e foi reescrita:** ela dizia "degrau sem ficha não parou em lugar nenhum", o que contradiz a própria 25.1, cujo degrau 4 é a busca e por definição não tem ficha.

**Item 3 — `intestavel`.** Nasceu como campo DERIVADO (há `url` e não há `url_produto`), e hoje é `false` em 65 de 65, porque nenhum item tem link encurtado. Como o mundo não existe no banco, a mutação o PRODUZ.

**Item 4 — o piso na tela. Era aqui que estava o trabalho.** A frase proibida saiu de **cinco** lugares (a casca, a R1, a R2, o A1 e o A2) e de uma seção inteira da `/divulgacao-de-afiliados/` que existia para explicá-la ao leitor. A porta de compra passou a descer a escada da 25.1 e parar no primeiro degrau que servir. **A busca crua sai SEM `rel="sponsored"`**: ninguém paga por aquele clique, e a página de divulgação passou a dizer ao leitor qual link rende comissão e qual não rende.

**Item 5 — os números, contados e nomeados:** 65 publicáveis, 65 com piso, **0 sem saída de compra**, 65 com saída que não rastreia (esperando só o encurtamento da 25.6), 0 com ficha de produto, 0 intestáveis, 0 com `url_produto`.

**O QUE ESTE DESPACHO ACHOU E NÃO PEDIA, e é a parte que importa para as outras ilhas:** o desembarque desta ilha parava no **cache do hospedeiro**. Ver o item 1 do despacho da Sentinela, reescrito acima.

## DEFINIÇÃO DE PRONTA — PRAZO 23/09/2026 (dado pelo Raphael em 16/09/2026)

[stated] Ele disse: "robometria deve estar pronta em no maximo 7 dias". Esta ilha é a única em foco (`foco.md`), então recebe todas as execuções da Fundação e o teto semanal inteiro de geração de link.

> **PONTEIRO DO PENTE FINO — 28/09/2026: A SEGUNDA FRASE ACIMA É DE 16/09 E DEIXOU DE VALER EM 21/09.** O despacho
> do Raphael de **21/09/2026, 20h46**, neste mesmo arquivo, tira esta ilha do foco e a põe em **modo de medição**
> (1.2-b.1) — *"nenhuma execução da Fundação abre bloco de construção aqui"* —, e desde **24/09/2026** o `foco.md`
> nomeia a **clubedomosaico**. Lida ao pé da letra, a frase acima manda a Fundação dar a esta ilha **todas** as
> execuções e o teto inteiro de geração de link, que é o contrário do que o despacho de 21/09 decidiu. **Vale o
> despacho de 21/09.** O prazo e os cinco itens da DEFINIÇÃO DE PRONTA abaixo continuam valendo como registro do
> que foi fechado em 20/09.

**Esta seção manda sobre a FILA DE BLOCOS.** A fila abaixo é aberta por natureza — "expandir o banco" não tem fim. A partir de agora, bloco que não fecha um dos cinco itens desta lista NÃO é executado antes dos que fecham. Quando os cinco estiverem fechados, a ilha é declarada PRONTA no `ESTADO.md` (`estado: viva`) e a fila volta a valer normalmente.

1. **PORTA DE COMPRA EM TODO ITEM PUBLICÁVEL.** Nenhum cartão com "Link de loja em breve". Todo item publicável com saída de compra pela escada da 25.1, parando no primeiro degrau que servir, e o aviso de comissão visível na página. `rel="sponsored"` **só** no link que rende comissão (ficha ou busca encurtada); a busca crua sai sem ele, e o cartão diz qual é qual. **Pronto quando:** uma varredura das páginas no ar não encontra a frase "em breve", não encontra item publicável sem saída, e a página de divulgação declara as duas contas — quantos itens têm saída e quantos rendem comissão. *(A meta de receita — os 68 com `url_busca` encurtada — continua existindo, mas como **dívida do elo da Shopee**, não como critério de PRONTA, porque ela não depende da Fundação.)*
   *(Corrigido em 16/09/2026 pelo achado G2 do Pente Fino: a versão anterior deste item, escrita nesta mesma manhã, exigia carimbar de patrocinado 68 links que ninguém paga — afirmação falsa ao Google e ao leitor.)*
   **— FECHADO em 16/09/2026, medido no ar (revisão 52).** `conferir-no-ar.py`: zero ocorrência de "em breve" nas 9 URLs, zero item sem saída, 229 afirmações e 0 falha. A página de divulgação passou a declarar **as duas contas**: 73 itens publicáveis, **68 rendem comissão** e 5 não. *(A segunda conta ESTAVA FALSA no ar até esta execução, e é o achado: ela vinha de `com_link`, que conta FICHA de produto, e a página a apresentava como "quantos rendem comissão". Os dois foram o mesmo número enquanto a única alternativa à ficha era a busca crua, que não rende nada; com os links encurtados de 16/09 a página passou a dizer ao leitor que NADA rendia comissão enquanto 68 links rendiam e saíam com `rel="sponsored"`. **Subdeclarar relação paga é tão errado quanto superdeclarar** — as duas descrevem a relação errado, e a página de divulgação é o pior lugar possível para isso. A conta passou a ser a da ESCADA: rende quem tem ficha OU busca encurtada.)* Os **5 que não rendem** são os modelos Xiaomi sem canal brasileiro que entraram hoje, e o encurtamento deles depende da sessão do painel da Shopee (25.6) — **dívida do elo, não critério de PRONTA**, como o próprio item já dizia.
2. **A EMENDA DO FUNIL FECHADA — FECHADO EM 18/09/2026, 10h32Z, COM A INTERSECAO EM 15.** `cobertura-r1.py --gravar` mede **15 modelos publicaveis atendidos pelas DUAS ferramentas**, em 45 publicaveis, e a medicao esta commitada em `dados/cobertura-r1.json`: `positivo-pra2000`, `positivo-pra800`, `roborock-q8-max`, `roborock-qrevo-curv`, `roborock-qrevo-master`, `roborock-s8-maxv-ultra`, `roborock-saros-z70` e os oito Xiaomi. **A meta era 15 e nao foi arredondada para chegar la** — os quatro que entraram hoje tem os TRES campos, um por um, com procedencia e data. O TETO, que era 13 e limitava a propria meta, foi para **17**.
   **A PORTA FOI A MESMA QUE O REGISTRO DE 17/09 DEIXOU ESCRITA, e ela nao pedia marca nova:** mais modelos da Roborock no canal brasileiro. **Esse canal esta agora VARRIDO INTEIRO e nao precisa ser reprocurado:** ele publica **seis** robos — Q8 Max, Qrevo Master, Qrevo Curv Series, S8 MaxV Ultra, Saros 10R e Saros Z70 —, e os seis estao no banco. **O `Q7 Max`, que o registro anterior apontava como alvo, NAO EXISTE no canal brasileiro**; o `F25 Combo Series` existe e e aspirador umido-seco, nao robo.
   **O QUE ENTROU SEM CONTAR, e esta dito para ninguem reprocurar:** o **Saros 10R** entrou com `pa_declarado: null` — TRES passadas, uma delas pedindo o valor em Pa com todas as letras, devolveram sempre "potencia de succao lider do setor" sem numero. E **recusa editorial do fabricante neste modelo**, nao lacuna de coleta, ja que as outras cinco paginas da mesma marca declaram o numero. Sem Pa ele nao e recomendavel pela R2 e portanto nao conta na intersecao nem no teto.
   *(O texto anterior deste item, com a regua, o teto de 13 e as cinco remedicoes de 17/09 que o levaram de 8 a 11, fica abaixo como historia do que foi medido. A regua NAO foi afrouxada para fechar: continua exigindo `pa_declarado` E `canal_brasileiro` na R2.)*

   **O TEXTO ORIGINAL, para quem quiser conferir o que foi pedido:** 2. **A EMENDA DO FUNIL FECHADA.** A pessoa chega pela R2 e volta pela R1 sem encontrar. É o defeito estrutural que esta ilha já mediu sozinha. Pronto quando: `cobertura-r1.py --gravar` mostrar pelo menos **15** modelos publicáveis atendidos pelas duas ferramentas, e a medição estiver commitada. **A RÉGUA DESTE ITEM MUDOU EM 16/09/2026, e o número não andou: 38 modelos publicáveis, dos quais 8 atendidos pelas duas.** Até hoje o cruzamento contava como "a R2 responde" todo modelo com `pa_declarado`. A R2 passou a exigir também **canal brasileiro** (ver o bloco do portão, abaixo), e a régua mudou junto — porque **régua que mede a meta não pode ser mais frouxa que a ferramenta que a meta descreve, senão a meta se fecha sozinha**. Concretamente: os cinco modelos Xiaomi que entraram hoje têm Pa declarado e peça declarada, e contariam +5 na interseção pela régua antiga, sem que UMA pessoa a mais fosse atendida — a Xiaomi Brasil não os vende. A forma mais barata de chegar a 15 seria despejar modelos globais no banco, e essa porta está fechada. *(Linha de base anterior, medida pelo Pente Fino na mesma manhã: 33 publicáveis, 8 pelas duas — `positivo-pra2000`, `positivo-pra800`, `xiaomi-e10`, `xiaomi-h40`, `xiaomi-s10`, `xiaomi-s20`, `xiaomi-s40`, `xiaomi-s40c`, os mesmos oito de hoje.)* *(Este item dizia "das 28 entradas publicáveis, só 3" — os dois números são a varredura de 13/09/2026 e envelheceram com a leva do Xiaomi S10 de 14/09. A meta de 15 não foi tocada: ela é absoluta e continua de pé.)*
   **— MEDIDO EM 17/09/2026, 10h32Z: ESTE ITEM ESTÁ BLOQUEADO POR REDE, E O BLOQUEIO NÃO É DA FUNDAÇÃO.** As duas únicas portas que o próprio `PROMPT.md` nomeia para mexer neste número exigem sair para o fabricante, e **as cinco saíram 403 do proxy de egresso** nesta execução, uma por marca: `mais.conteudo.wap.ind.br` (os manuais em PDF do item (c), que tirariam W400, W1000 e W310 do vazio duplo), `www.electrolux.com.br`, `www.mi.com.br`, `loja.positivotecnologia.com.br` e `www.multilaser.com.br`. Não é intermitência: `connect_rejected`, *gateway answered 403 to CONNECT (policy denial)*, nas cinco, na mesma passada — a lista de "Domínios permitidos" do ambiente de nuvem tem os domínios das **ilhas** e mais nada (seção 20.1 do contrato). A API da Shopee, que é a fonte que esta nuvem alcança, **já foi medida e não serve**: ela traz foto, ficha e link, e não traz `pa_declarado` nem `canal_brasileiro`, que são exatamente os dois campos que a interseção conta. **O que destrava, e é uma linha de configuração do Raphael, não um bloco:** acrescentar os cinco domínios à lista de permitidos do ambiente, pela 20.3 — quem exige a fonte confere se a fonte está liberada. Enquanto isso não acontecer, nenhuma execução da Fundação move este número de 8, e o placar deve dizer **bloqueado por rede**, nunca "faltando" — porque "faltando" sugere trabalho que existe.*

   **— REMEDIDO EM 17/09/2026, 13h20Z, E AS DUAS METADES DO PARAGRAFO ACIMA PRECISAM SER LIDAS SEPARADAS. A METADE DA REDE ESTA CERTA; A CONCLUSAO 'NENHUMA EXECUCAO MOVE ESTE NUMERO DE 8' ESTAVA ERRADA, E ELE FOI PARA 9 NESTA EXECUCAO.** O egresso direto continua fechado e foi remedido: `000` com `connect_rejected` em `www.mi.com`, `mi.com`, `loja.positivotecnologia.com.br`, `www.positivotecnologia.com.br`, `loja.wap.ind.br` e `www.wap.ind.br`, DUAS passadas em cada um, com `robometria.com.br` em 200 na mesma janela, e `WebFetch` de `www.mi.com` devolvendo `EGRESS_BLOCKED`. **O que faltou medir foi o SEGUNDO canal:** a busca restrita ao dominio do fabricante alcanca os mesmos enderecos, que e a descoberta de 12/09 escrita em "Especifico desta ilha" e que fez entrarem as levas Xiaomi de 13 e de 14/09. Foi por ela que os cinco consumiveis do Mi Robot Vacuum-Mop 2 entraram hoje, do artigo de suporte KA-11406 da propria Xiaomi. **Egresso fechado nao e coleta bloqueada** — antes de escrever "bloqueado por rede" nesta ilha, meça OS DOIS canais, que e o que o proprio `PROMPT.md` ja manda tres paragrafos acima.

      **— REMEDIDO EM 17/09/2026, 16h16Z: A INTERSECAO FOI PARA 10 E O TETO PARA 12, E O CAMINHO ESCRITO AS 13h16Z FUNCIONOU NA PRIMEIRA TENTATIVA.** Entrou o **Mi Robot Vacuum-Mop 2 Lite** com os TRES campos que a intersecao conta — Pa declarado (2.200), canal brasileiro (`mi.com/br`) e cinco pecas declaradas pelo fabricante (KA-11405). Modelo novo com os tres campos sobe a intersecao **e** o teto no mesmo movimento, que e o que peca nova nunca faz. **O que a mesma varredura mediu e NAO entrou, dito para ninguem reprocurar:** (i) o **Mi Robot Vacuum-Mop** (original) tem pagina em `mi.com/br` e artigo de suporte proprio (KA-07584), mas o Pa voltou em UMA passada so e **qualificado por variante** ("2500 Pa suction (for the Visual Navigation Version)") — a segunda passada nao o devolveu, e numero de variante lido como numero do modelo e a familia do erro do S20; ele volta quando uma segunda passada limpa disser o numero sem a qualificacao. (ii) **X10, X20 e E5 nao foram confirmados em `mi.com/br`** em duas passadas — a lista de robo aspirador do canal brasileiro devolve E10, S10, S20, S40, S40C, H40, Mop 2, Mop 2 Lite e Mop, e mais nada. **O caminho para 15 continua sendo modelo novo com os tres campos, e o canal brasileiro da Xiaomi acabou de ser varrido inteiro** — o proximo modelo com os tres campos tera de vir de OUTRA marca, ou da Xiaomi por um canal que esta varredura nao alcancou.

         **— REMEDIDO EM 17/09/2026, 19h16Z: A INTERSECAO FOI PARA 11 E O TETO PARA 13, E A PORTA NOVA E UMA MARCA, NAO UM MODELO.** Entrou o **Roborock Q8 Max** com os TRES campos — Pa declarado (5.500), canal brasileiro (`br.roborock.com/pages/q8-max-plus`) e peca declarada pelo fabricante (o pano, cujo titulo na loja oficial nomeia a 'Q8 Max Series'). **E o PRIMEIRO modelo nao-Xiaomi do banco acima de 3.000 Pa**, que era a urgencia numero 1 escrita na `lista_de_compras` desde 13/09: entre os RECOMENDAVEIS, a faixa acima de 3.000 Pa passou de 5 modelos de UMA marca para 6 de DUAS, e o cartao do Roborock e o primeiro da vitrine servida na situacao de pelo. **O caminho para 15 mudou de forma, nao de natureza:** continua sendo modelo novo com os tres campos, mas a porta que acabou de se abrir nao e marca nova e sim MAIS UM MODELO DESTA — a varredura devolveu Q5, Q7, Qrevo, S8, Saros e F25 no mesmo canal brasileiro, nenhum deles no banco. **O que a mesma varredura mediu e NAO entrou, dito para ninguem reprocurar:** (i) o 'Washable Filter*2', cujo titulo nomeia o Q8 Max, so veio na PROSA do resumidor — a passada cuja consulta nao dizia 'Q8' devolveu um titulo so com modelos Q7, e eco da pergunta lido como declaracao do fabricante e a armadilha desta ilha quando o canal e busca; (ii) o 'Side Brush*2' nomeou 'Q8 Max' numa passada e so 'Q8 Max+' na outra, e variante lida como modelo e a familia do erro do S20. Os dois voltam com uma segunda passada limpa. **E a Positivo, que o registro das 16h16Z apontava como alvo mais provavel, esta FECHADA: o canal dela publica tres robos — PRA2000, PRA800 e o Wi-Fi+ —, e os tres ja estao no banco.**

**E O TETO DESTA META E 13, NAO 15 — MEDIDO, NAO ESTIMADO, E ELE SUBIU DUAS VEZES EM 17/09.** A intersecao conta modelo atendido pelas DUAS ferramentas, e a R2 so responde com `pa_declarado` **E** `canal_brasileiro`: sao **13** modelos com os dois campos, em 40 publicaveis. **Logo a intersecao nao passa de 13 por mais peca que entre no banco.** Dos 13, **11 ja estao atendidos**; os 2 que faltam sao `positivo-pra500` e `wap-w400`, e os dois foram medidos hoje como **recusa de fabricante** e nao como coleta pendente — a Positivo publica acessorio de duas familias e nenhuma nomeia o "Wi-Fi+" (duas passadas), e a loja da WAP nao tem pagina de peca para o W400 (medido em 14/09 e nao remedido hoje). **O caminho para 15 e MODELO novo com os tres campos — Pa declarado, canal brasileiro e peca declarada —, nunca peca nova.** Enquanto este item falar so de peca, ele pede uma coisa que o banco nao pode dar; enquanto o placar disser "bloqueado por rede", ele esconde um trabalho que existe e que a busca alcanca. *(Os numeros deste paragrafo diziam 11, 9 e 38 quando foram medidos as 16h16Z e foram remedidos as 19h16Z, com a entrada do Roborock Q8 Max: 13, 11 e 40. Os dois modelos que faltam para o teto sao os MESMOS, e continuam sendo recusa de fabricante. A meta de 15 nunca foi tocada — o que mudou e que o teto deixou de estar abaixo dela por dois, e passou a estar por um.)*
3. **~~[RAPHAEL]~~ ZERO DEFEITO ABERTO DE RONDA — FECHADO EM 20/09/2026, 13h45Z.** Os dois últimos defeitos de ronda abertos eram os itens **1 e 4** do despacho da Sentinela de 18/09, e os dois estão CUMPRIDO E CONFERIDO NO AR acima. **Este item deixou de ser [RAPHAEL] em 20/09:** ele só era dele enquanto o que faltava fosse a medição da busca do site, que a nuvem não alcança; o Raphael mediu no navegador e despachou a tabela, e a partir daí virou trabalho da Fundação.
   **AS 28 CHAVES TROCADAS, com a data (o placar obrigatório pede esta lista):** `roborock-q8-max` → **`Roborock`** · `roborock-qrevo-master` → **`Roborock Qrevo Master`** · `roborock-s8-maxv-ultra` → **`Roborock S8 MaxV`** · `roborock-qrevo-curv` → **`Roborock Qrevo Curv`** · `roborock-saros-z70` → **`Roborock Saros Z70`** · `roborock-saros-10r` → **`Roborock Saros 10R`** · os cinco `roborock-mop-*` → **`Roborock mop`** · os cinco de escova principal Xiaomi (`xiaomi-b112-zs`, `xiaomi-escova-principal-h40-s40`, `xiaomi-b106gl-zx`, `xiaomi-escova-principal-mop-2`, `xiaomi-escova-principal-mop-2-lite`) → **`escova principal Xiaomi`** · os quatro de filtro (`xiaomi-b112-ch`, `xiaomi-b106gl-lw`, `xiaomi-filtro-mop-2`, `xiaomi-filtro-mop-2-lite`) → **`filtro HEPA Xiaomi`** · os seis de mop (`xiaomi-b112-tb`, `xiaomi-d106-tb`, `xiaomi-e101-tb`, `xiaomi-mop-s10`, `xiaomi-mop-mop-2`, `xiaomi-mop-mop-2-lite`) → **`pano mop Xiaomi robo aspirador`** · os dois de reservatório (`xiaomi-reservatorio-mop-2`, `xiaomi-reservatorio-mop-2-lite`) → **`reservatorio Xiaomi Mop 2`**. **Todas medidas em 2026-09-20**, na busca do site, no navegador do Raphael. Os quatro de escova lateral Xiaomi **não foram tocados**: já aprovavam.
   **O QUE RESTOU NAS SEÇÕES DE DESPACHO E NÃO CONTA, conferido item a item em 20/09:** o item 4 do despacho de 14/09 diz, com todas as letras, que **sai da conta deste item**; o item 5 daquele mesmo despacho é achado de método endereçado ao Raphael e **já foi atendido** — a seção 25.4 do `ARQUIPELAGO.md` carrega desde 17/09 o endereço `api/v4/pdp/get_pc` que ele pediu; as propostas 1 e 3 da leitura semanal de 16/09 pedem, no próprio texto, que a leitura SEGUINTE meça; e o que resta do despacho de 10/09 é a metade humana do sitemap, que a ronda de 16/09 já mediu como PROCESSADO. **O despacho do Raphael de 19/09 (foto do fabricante para os 66) continua aberto e não entra neste item:** é despacho do Raphael, não defeito de ronda, e a seção 25.3 do contrato é explícita — *"foto continua sendo ganho, nunca requisito, e nenhuma delas entra na definição de pronta de ilha nenhuma"*.

   *(O texto original: **[RAPHAEL] ZERO DEFEITO ABERTO DE RONDA.** Nenhum **defeito** pendente nos despachos da Sentinela dentro deste arquivo. Pronto quando: as seções de despacho não tiverem DEFEITO sem "CUMPRIDO E CONFERIDO NO AR".)*
   **O QUE CONTA E O QUE NÃO CONTA, corrigido em 17/09/2026 porque a régua anterior não podia fechar nunca.** Conta **defeito**: coisa que está errada no ar, ou dívida que alguém precisa pagar. **Não conta** item que o próprio despacho classifica como *nada a fazer agora* — proposta de aceleração que pede "registro e vigilância", ou que espera medição da leitura semanal seguinte, ou que depende do relógio de indexação do Google. Esses itens estão funcionando exatamente como foram desenhados; contá-los como pendência deixa o placar permanentemente vermelho por causa de anotações saudáveis, e placar que nunca fecha é placar que ninguém olha. Na prática, em 17/09/2026 isso tira da conta as **propostas 1 e 3** da leitura semanal de 16/09, que dizem com todas as letras que a leitura SEGUINTE é quem mede.
4. **SITEMAP ACEITO NO SEARCH CONSOLE.** Hoje está em "Não foi possível buscar". É metade humana e está no despacho de 10/09. Pronto quando: a propriedade `sc-domain:robometria.com.br` mostrar o sitemap lido, com contagem de URLs. **— FECHADO em 16/09/2026: processado, última leitura 15/09, 9 páginas encontradas.**
5. **TODA PÁGINA COM `<meta name="description">` E TAGS `og:`.** Defeito levantado na ronda de 11/09. Pronto quando: varredura das páginas no ar não achar nenhuma sem os dois. — **JÁ ATENDIDO. Medido no ar pelo Pente Fino em 16/09/2026: 9 de 9 URLs do sitemap em HTTP 200, todas com `<meta name="description">` e com cinco propriedades `og:` (`og:title`, `og:type`, `og:url`, `og:description`, `og:locale`).** *(O defeito de 11/09 é o item 1 daquela ronda, e o próprio arquivo o registra cumprido em 11/09/2026, poucas linhas acima — este item nasceu descrevendo o mundo anterior. Quem fechar o placar reconfere e marca feito; nenhum bloco precisa ser gasto nele.)*

**QUEM É DONO DE CADA ITEM.** Item marcado **[RAPHAEL]** não é da Fundação e nenhuma execução dela consegue fechá-lo — o placar obrigatório deve dizer "esperando o Raphael", nunca "faltando". O prazo de 23/09 continua de pé; o que esta marcação muda é de quem é cada item, para a Fundação não gastar execução olhando para um vermelho que não é dela.

**HOJE NENHUM ITEM ESTÁ NESSA CONDIÇÃO, e o item 3 saiu dela em 20/09/2026.** O parágrafo acima dizia *"hoje o item 3 está nessa condição"* e listava o encurtamento na Shopee e as duas linhas do despacho de 14/09. As três mudaram de dono ou morreram: o encurtamento deixou de exigir sessão logada em 16/09 (Open API, 25.6) e hoje é trabalho de coleta da Fundação; o item 4 de 14/09 declara por escrito que sai desta conta; e o item 5 de 14/09 foi atendido na seção 25.4 do contrato em 17/09. **A marcação [RAPHAEL] do item 3 foi retirada** — mantê-la seria o oposto do que ela existe para fazer: deixar a Fundação olhando para um vermelho que já era dela.

## OS CINCO ITENS ESTÃO FECHADOS — A ILHA FOI DECLARADA PRONTA EM 20/09/2026, 13h45Z, TRÊS DIAS ANTES DO PRAZO

> **REMEDIÇÃO DO PENTE FINO, 21/09/2026 — O ITEM 2 NÃO ESTÁ MAIS EM 15: `cobertura-r1.py` RODADO HOJE DEVOLVE 11. ISTO É REGISTRO DE MEDIÇÃO, NÃO DECISÃO: se ele reabre ou não a PRONTA é do Raphael.**
>
> `python3 ferramentas/cobertura-r1.py` no `main` de hoje imprime *"as duas respondem … **11**"* — `positivo-pra2000`, `positivo-pra800`, `roborock-saros-z70` e os oito Xiaomi. A meta do item é **15**, e a linha de base anterior era 8.
>
> **A CAUSA ESTÁ NESTE MESMO ARQUIVO, DUAS SEÇÕES ABAIXO, E É DO MESMO DIA.** O portão do canal brasileiro, escrito em 20/09 às 15h39Z, **anulou 7 canais** (5 Roborock, 2 Multi) e levou `recomendaveis_pela_r2` de **17 para 13** — número que o próprio `modelos-robo.json` publica hoje. Quatro dos cinco Roborock anulados eram exatamente quatro dos 15 da interseção (`roborock-q8-max`, `roborock-qrevo-curv`, `roborock-qrevo-master`, `roborock-s8-maxv-ultra`). **15 − 4 = 11.** O teto da meta é `recomendaveis_pela_r2`, então hoje ele é **13**, e a meta de 15 está de novo acima do teto — como esteve até 17/09.
>
> **A ORDEM DO RELÓGIO, que é o que faz disto um achado e não uma fofoca:** a ilha foi declarada PRONTA às **13h45Z** e o portão que derrubou o número rodou às **15h39Z do mesmo dia**. O commit de fecho das 15h47Z **remediu o item 1** (95 de 95 rendem comissão) e **não releu o item 2**, que a mesma execução tinha acabado de mover. É o padrão que este auditor existe para caçar, dentro de uma execução só: consertar um ponto e não reler o vizinho.
>
> **E O NÚMERO ERRADO ESTÁ COMMITADO COMO DADO, NÃO SÓ COMO PROSA:** `dados/cobertura-r1.json` (gravado em 18/09) ainda afirma *"das 45 entradas publicáveis, apenas **15** são atendidas pelas DUAS"*. **Nenhum portão vê isso:** `bancada.py` classifica `cobertura-` como "ferramenta de PRODUÇÃO … que NÃO afirma nada", e por isso `cobertura-r1.py` não roda em nenhuma das 44 passadas — enquanto o arquivo que ela grava é a única afirmação da ilha sobre a emenda do funil. `validar-banco.py` roda e **APROVA**, porque ele não olha este arquivo. Régua que não cobre o que o bloco mudou certifica a página de ontem (seção 4).
>
> **O que eu NÃO fiz, de propósito:** não rodei `--gravar`, não mexi no `estado: viva` do `ESTADO.md` e não reabri o item. Gravar 11 por cima de 15 reabriria o item 2 e desfaria a declaração de PRONTA — isso muda a fila e joga fora trabalho declarado, e não é decisão de auditor. **As três saídas que os dados admitem, e a escolha é dele:** (a) a PRONTA vale como foi declarada às 13h45Z e a queda vira dívida nova, com o item 2 remedido e reaberto; (b) a meta de 15 é remedida contra o teto de 13, como já foi remedida em 17/09; (c) a PRONTA fica de pé e o assunto entra inteiro na decisão de outubro. **Em todas elas, o primeiro passo é o mesmo e custa um comando:** `cobertura-r1.py --gravar`, para o dado commitado parar de afirmar 15.

> **O PRIMEIRO PASSO DAS TRÊS SAÍDAS FOI DADO EM 21/09/2026, 13h40Z, E O QUE ELE DESCOBRIU É PIOR DO QUE O NÚMERO: A FRASE ESTAVA NO AR.** A remedição acima dizia que, nas três saídas possíveis, o primeiro passo é o mesmo e custa um comando. Ele custou mais do que um comando porque `dados/cobertura-r1.json` não era o fim da corrente: `dados/casca-fatos.json` **lê** aquele arquivo, a option lê o casca-fatos, e **`/ferramentas/` servia "Só 15 dos 45 modelos do banco são atendidos pelas duas ferramentas ao mesmo tempo"** desde 20/09 às 15h39Z — com as 38 passadas da bancada verdes o dia inteiro. Medido no ar às 13h20Z de 21/09, antes de qualquer conserto.
>
> **O QUE FOI FEITO:** `cobertura-r1.py --gravar` e `gerar-casca-fatos.py --gravar`, manifest na revisão 74, Sync acionado, e o endereço **canônico** de `/ferramentas/` conferido servindo **11 de 45** em três passadas (18.4). A purga do hospedeiro levou alguns minutos, como a janela conhecida da seção 10 do `conferir-no-ar.py` já descrevia.
>
> **O QUE NÃO FOI FEITO, E CONTINUA SENDO DECISÃO DO RAPHAEL:** o `estado: viva` não foi tocado, o item 2 não foi reaberto e a meta de 15 não foi remedida contra o teto de 13. As três saídas (a), (b) e (c) da remedição acima seguem de pé, agora com o número honesto dos dois lados — no arquivo e na tela.
>
> **E O BURACO DE PORTÃO QUE ISTO EXPÔS FOI FECHADO NA MESMA PASSADA**, porque a remedição já o tinha nomeado: *"Régua que não cobre o que o bloco mudou certifica a página de ontem"*. Nasceu `ferramentas/validar-derivados.py`, que **reconstrói 7 derivados em memória e compara com o disco** — e não pode ser enganado como o gravador, porque não escreve nada. A causa de fundo era essa: o dicionário de cada gerador morava dentro do `main()`, atrás do `--gravar`, então perguntar *"o arquivo de ontem ainda vale?"* exigia **destruir a resposta para vê-la**. Os geradores foram partidos (`documento()` na R1, `fatos_do_banco()` no casca-fatos) e a bancada foi de **38 para 40** portões sem rede, e de 44 para **46** com o site.

| item | estado | número medido |
|---|---|---|
| 1. Porta de compra em todo item publicável | **feito** (16/09, remedido em 20/09 15h30Z) | 95 publicáveis, 0 com "em breve", 0 sem saída; **95 rendem comissão e 0 não** — a dívida do elo foi paga em 20/09, ver abaixo |
| 2. A emenda do funil fechada | **feito** (18/09) — número REMEDIDO, item não reaberto | interseção era **15** de 45 com teto 17; medida em 21/09 dá **11** de 45 com teto **13**, gravada no arquivo e servida no ar. Reabrir ou não é decisão do Raphael, pelas saídas (a)/(b)/(c) acima |
| 3. Zero defeito aberto de ronda | **feito** (20/09) | as 28 chaves trocadas e medidas em 2026-09-20; 0 defeito de ronda sem "CUMPRIDO E CONFERIDO NO AR" |
| 4. Sitemap aceito no Search Console | **feito** (16/09) | processado, última leitura 15/09, 9 páginas |
| 5. Toda página com `meta description` e `og:` | **feito** (16/09) | 9 de 9 URLs, 5 propriedades `og:` cada |

**`estado: viva` no `ESTADO.md`**, como esta seção manda. **E o que "pronta" continua não significando** está escrito três parágrafos abaixo, sem uma vírgula mudada: pronta é a ilha completa e capaz de faturar, não a ilha faturando.

**O QUE CONTINUA ABERTO E NÃO ERA CRITÉRIO DE PRONTA, para o placar da próxima execução não nascer confuso:** o **despacho do Raphael de 19/09**, a foto do fabricante para os 66 publicáveis sem imagem — a 25.3 diz que foto é ganho e nunca requisito. Ele não reabre item nenhum desta lista.

**A DÍVIDA DO ELO MORREU EM 20/09/2026, 15h30Z.** O item (b) desta linha era *"o encurtamento das 28 chaves novas, que espera a credencial da Open API no ambiente"*. A credencial **estava no ambiente** desta execução — `SHOPEE_APP_ID` e `SHOPEE_SECRET`, conferidos antes de qualquer chamada — e `medir-palavras-chave.py --gravar --encurtar` gerou **28 links novos** (22 de peça, 6 de modelo) reaproveitando os 67 que já estavam certos, sem remexer em chave nenhuma. `gerar-busca-de-produto.py --gravar` levou os 28 ao banco. **"Saída crua, sem rastreio" foi de 24 para 0 em 95 publicáveis**, e a página de divulgação, que deriva o número do banco e não o digita, passou a declarar no ar que **todos os 95 rendem comissão** (conferido em `/divulgacao-de-afiliados/`, revisão 71). **A lição, e ela não é sobre a Shopee:** a dívida durou exatamente uma execução porque o despacho de 20/09 pré-registrou o caminho de saída — *"confira primeiro se as duas variáveis estão no ambiente"* — em vez de registrar só o bloqueio. Bloqueio com caminho escrito se paga sozinho no dia em que o mundo muda; bloqueio sem caminho espera alguém lembrar.

**O QUE "PRONTA" NÃO SIGNIFICA, escrito para ninguém se iludir com o prazo:** pronta é a ilha completa e capaz de faturar — não é a ilha faturando. Indexação e posição são relógio do Google, não nosso: dias para indexar, semanas para posicionar. Cumprir os cinco itens até 23/09 é a nossa parte, e é a única parte que depende de nós.

**Em toda execução, o relatório final abre com o placar dos cinco itens**, cada um com feito ou faltando e o número medido ao lado. Sem placar, a execução não fechou.

## O CANAL BRASILEIRO APODRECE, E DESDE 20/09/2026 HÁ PORTÃO QUE MEDE ISSO

`canal_brasileiro` é uma **afirmação sobre o mundo de fora** — a URL de uma página do fabricante que publica aquele código —, e o mundo de fora a desmente sem avisar ninguém. O campo tinha data de quando foi colhido e **nenhuma de quando foi reconferido**, então envelheceu em silêncio: em 20/09/2026, ao tentar colher a foto do fabricante, **cinco das seis páginas da Roborock Brasil gravadas no banco devolveram 404 — e as cinco estavam SERVIDAS NO AR, dentro da R2, como prova de canal brasileiro.** O leitor clicava numa prova que não existia mais.

É a mesma família do *"o site fica para trás em silêncio"* da seção 4 do `ARQUIPELAGO.md`, um andar acima: ali o que envelhece é o resumo do estado; aqui é a **evidência que um portão usa para decidir**.

`ferramentas/medir-canal-brasileiro-no-ar.py` mede os canais do banco inteiro e **exige DUAS provas que discordam por motivos diferentes** antes de anular um:

1. **A URL responde 4xx em duas tentativas separadas.** Falha isolada é o túnel, nunca veredito (20.2). `000` ou 5xx saem como `incerta` e **não anulam nada**: não saber é diferente de saber que morreu.
2. **O código não aparece em nenhum endereço do sitemap do próprio host.** É a pergunta que separa as duas causas: página que **mudou de lugar** continua no sitemap com outro caminho; produto que **saiu de linha** some dele inteiro.

**E há uma terceira regra, que nasceu de um erro cometido na mesma hora:** host que não serve sitemap legível devolve "não está no sitemap" para **tudo**, inclusive para a página que está lá. A primeira versão desta régua anulou três canais da Multi assim. Sitemap com zero endereços passou a sair como `incerta (sitemap ilegível)` e não anula nada — **segunda prova vazia não é segunda prova**, e medir a própria ignorância e chamar de veredito é o defeito que esta ilha mais paga, com outra roupa.

**O resultado da primeira passada:** 44 canais medidos, **7 anulados** (5 Roborock, 2 Multi), 4 incertos intocados, 33 vivos. `modelos_recomendaveis` foi de **39 para 33** e `recomendaveis_pela_r2` de **17 para 13**. A URL morta **não é apagada**: vira `valor_anterior` ao lado do motivo, porque quem for reabrir a decisão precisa saber qual página existia e o que ela declarava. Apagar a evidência é como nunca tê-la colhido.

**A régua reconta as três contagens do portão**, e isso não é zelo: `validar-banco.py` reprova quando elas divergem do arquivo, de propósito — contagem que não bate com o arquivo é pior que contagem nenhuma.

**E a bancada ensinou junto, pelo caminho mais caro:** `mutacoes-canal-brasileiro.py` trazia `roborock-q8-max` **digitado** como alvo de duas mutações, e quebrou a bancada inteira com `KeyError` no minuto em que o portão novo anulou aquele canal — que é exatamente o que ele existe para fazer. **Id digitado dentro de uma bateria é uma segunda lista, paralela ao banco, que ninguém atualiza quando o banco muda.** O alvo passou a ser medido (o primeiro publicável com o rótulo `br.` no host) e a bateria para com `AssertionError` se não houver nenhum, que é como uma mutação diz que ficaria INERTE em vez de passar de verde sem medir nada.

## O PORTÃO DO CANAL BRASILEIRO — nasceu em 16/09/2026, e ele decide o que a R2 recomenda

**A regra, e ela cabe numa frase:** a R1 responde a quem JÁ TEM o aparelho, então a compatibilidade declarada pelo fabricante vale onde o aparelho estiver; a R2 recomenda uma **compra** a um leitor brasileiro, então modelo sem canal brasileiro não é recomendação — é um beco. São duas perguntas diferentes e o banco passou a responder as duas separadamente, pelo campo `canal_brasileiro` (esquema versão 8).

**Canal brasileiro é endereço do FABRICANTE, e marketplace não serve.** Todo código tem busca em marketplace, então aceitar marketplace faria o portão aprovar tudo — e voltar a ser o que era antes de existir. O validador reprova.

**Por que ele nasceu, e é a parte que vale para as outras ilhas:** até 16/09 a elegibilidade da R2 pedia `status: publicavel` e `pa_declarado`, e mais nada. A lista saía certa mesmo assim, porque as cinco marcas coletadas eram todas de canal brasileiro — **verdade por coincidência da coleta**. E o contraexemplo já estava DENTRO do banco desde 13/09: cinco códigos Xiaomi (E10C, E12, S12, S40 Pro, X20) que as páginas de acessório do próprio fabricante declaram e que a Xiaomi Brasil não lista. Um deles declara **15.000 Pa**, a maior sucção do banco inteiro: sem o portão, o primeiro nome da lista em toda situação de pelo — a consulta que mais vende no nicho — seria um aparelho que o leitor não compra aqui.

**O portão não mudou UMA linha da tela**, e é por isso que a bateria `ferramentas/mutacoes-canal-brasileiro.py` existe: trava que nasce sem mudar nada é trava que ninguém sabe se existe. As 5 mutações reprovam, inclusive a que produz o mundo em que as duas metades da R2 erram juntas.

**O que ele custa, dito com o número na mesa:** 6 dos 38 modelos publicáveis ficam fora da recomendação — `electrolux-erb20` (que entrou no banco só por agregador de manual, sem página da Electrolux Brasil) e os cinco Xiaomi. A página **diz isso ao leitor**, com os nomes e com os 15.000 Pa, porque portão que só anuncia o que protege e nunca o que custa é portão que ninguém consegue discutir.

## A ESCADA DE COMPRA SE MEDE INTEIRA, NUNCA POR UM DEGRAU (16/09/2026)

**QUATRO réguas desta ilha reprovaram no mesmo dia por medir um degrau da 25.1 em vez da escada**, e as quatro reprovaram uma página que tinha **melhorado**: `teste-r1.php`, `teste-a1.php`, `teste-r2.php`, `teste-a2.php` e a seção 11 do `conferir-no-ar.py` exigiam `rbm-comprar-cru > 0` — isto é, exigiam que a vitrine saísse pelo degrau 4, a busca CRUA. Quando os links de busca encurtada entraram, as páginas subiram para o degrau 3 e as réguas acharam zero onde esperavam quatro.

**Quando quatro réguas erram igual no mesmo dia, o erro não é de nenhuma delas:** é de terem sido escritas quando só existia um degrau alcançável, cada uma sem saber das outras. A afirmação que interessa nunca foi "quantas buscas cruas" — é **"o bloco de compra nunca fica vazio"**. Todas passaram a medir isso e a IMPRIMIR o degrau ao lado, que é como se vê o encurtamento avançando sem precisar de outra medição.

**Régua nova desta ilha nasce medindo a escada.** Se ela precisar do degrau, ela o imprime; se ela o exigir, ela reprova a subida.

## FILA DE BLOCOS

**1. LEVANTAMENTO DE BUSCAS PARAMÉTRICAS.** Consultas reais do nicho no Brasil, agrupadas em clusters de ferramenta, com procedência marcada consulta a consulta (autocomplete, buscas relacionadas, fórum, YouTube). Grave em `dados/corpus-buscas.md`. Separe explicitamente o eixo de **compatibilidade** (peça × modelo) do de **dimensionamento** (Pa, m², autonomia). Não depende de site nem de domínio.

**2. ESPECIFICAÇÃO DAS FERRAMENTAS.** `dados/especificacao-calculadoras.md` + `dados/constantes.json`. As duas ferramentas âncora prováveis: (a) localizador de peça compatível por modelo; (b) dimensionador de sucção e autonomia por área, tipo de piso e pelo. Saída é sempre **faixa com critério e fonte**, nunca número seco.

**3. MODELO DO BANCO.** Entidades: **MODELO DE ROBÔ** (marca, linha, Pa, autonomia em minutos, tipo de navegação, voltagem, base de autoesvaziamento sim/não) · **PEÇA** (tipo, código do fabricante, modelos compatíveis, vida útil declarada) · **MARCA**. O campo `imagem` entra desde já (seção 6 do `ARQUIPELAGO.md`) — a Aquametria descobriu tarde que o banco não tinha e travou a vitrine.

**3b. CASCA DO SITE — ENTREGUE em 10/09/2026** (`snippets/robometria-casca.php` v1.0.0,
manifest na revisão 7). Identidade sobre o tema ativo, logo SVG do encaixe, menu hambúrguer
acessível, favicon próprio, JSON-LD Organization + WebSite, e **cinco** páginas — início,
ferramentas, metodologia, sobre e divulgação de afiliados (esta última nasceu junto porque
o aviso de comissão precisa estar publicado antes do primeiro link, não depois).

**3b ENTREGUE E NO AR em 10/09/2026, 14h11 UTC.** Sync acionado pela nuvem: `/status` responde
**revisão 7**, snippet `robometria-casca` aplicado (#6), a home serve o título da ilha, o sitemap
de páginas lista início, ferramentas, metodologia, sobre e divulgação-de-afiliados, e o sitemap
de posts está vazio ("Hello world" saiu). Próximo bloco da fila é o 3c.

**Antes de mexer na casca, rode `php ferramentas/teste-casca.php .`** — 59 medições, sem
site e sem rede, e é a verificação da seção 8 que esta ilha consegue executar **sem** tocar o
site. *(Esta linha dizia "a nuvem não alcança robometria.com.br" — falso desde 10/09/2026, e
contradito pela própria seção "Endpoints desta ilha" acima e pelo bloco 3b logo abaixo, que
registra o Sync acionado pela nuvem. Corrigido pelo Pente Fino em 14/09/2026.)* Ele confere o que a seção 8 pede e mais a
identidade: paleta fechada, nenhum gradiente, a varredura ausente do corpo porque é cor de
sinal, e **cada número da tela conferido contra o banco commitado** — quem expandir o banco
e não atualizar o instantâneo da casca vê o teste reprovar em vez de o site publicar número
que o repositório não sustenta. Na primeira rodada ele já pegou o nome da superglobal de
servidor escrito dentro de um *comentário*, que o ModSecurity casa do mesmo jeito e faria a
gravação falhar em silêncio no wp-admin.

**3c. EXPANDIR O BANCO — não depende de site.** O modelo já existe e o
`ferramentas/validar-banco.py` já reprova o que estiver fora do contrato; o que falta é
cobertura. **A urgência não é número de itens** (a seção 14.3 do `ARQUIPELAGO.md`
descartou meta redonda): é faixa descoberta. Produto novo entra com `afiliado.url`
presente e vazio, e a execução reporta quantos itens esperam link.

A primeira leva do 3c (09/09/2026) fechou as lacunas (c) e (d) da ordem original. A
**segunda leva (09/09/2026, 23h16Z) fechou a lacuna do `pa_declarado`**: de 2 para **11
modelos publicáveis**, em 3 marcas, de 1.400 a 10.000 Pa — a R2 deixou de sair vazia.

A **terceira leva (10/09/2026, 11h17Z) varreu a entrada da R1**, que nunca tinha sido
varrida, e o resultado **reordenou esta lista**. A medição está em
`dados/cobertura-r1.json` e se refaz sozinha com
`python3 ferramentas/cobertura-r1.py --gravar`. **A ordem que vale agora, da maior para a
menor:**

(a) **PEÇAS COM CÓDIGO DA XIAOMI E DA WAP — a urgência número 1, e ela só apareceu no
cruzamento das duas varreduras.** Esta linha estava em ÚLTIMO lugar até 10/09/2026.
**ATUALIZAÇÃO 13/09/2026, segunda leva do dia — o lado WAP foi aberto e a linha MUDOU DE
NATUREZA.** A R1 saiu de 20 para **22** modelos que respondem e o vazio caiu de 13 para
**11**: W300 e WSMART entraram com 4 escovas. O que falta **não é mais achar a página** e
**não é rede** — a busca alcança a loja e o blog da WAP. Falta (i) o **código** da ficha,
que a busca não devolve (só o título e a URL), e (ii) a **função** da escova nos modelos de
escova única, que a seção 26 do `ARQUIPELAGO.md` proíbe ler do nome. Os dois se resolvem
pelo mesmo lugar: os manuais em PDF do item (c). Detalhe por alvo em
`dados/pecas.json` → `lista_de_compras`. **Sobram W400, W1000, W310 e W90 no vazio da
marca**, e o W90 é recusa medida, não lacuna de procura.
Medido: das 28 entradas publicáveis, só **3** são atendidas pelas DUAS ferramentas da
ilha. A R2 atende 8 modelos (Xiaomi, WAP, PRA500) em que a R1 sai **vazia**; a R1 atende
12 (Electrolux, Multi) em que a R2 sai vazia. **O funil está partido na emenda:** a ilha
ganha a visita pela R2 ("quantos Pa para pelo de cachorro"), a pessoa compra, volta meses
depois procurando o filtro daquele robô — que é a consulta de maior intenção de compra do
nicho e a razão de a R1 existir — e recebe "não localizamos declaração do fabricante".
Este é também o único lado **coletável** da emenda: o lado simétrico (Pa da Electrolux e
da Multi) já foi medido como inexistente no mercado brasileiro.
(b) **FAIXA DESCOBERTA E CONCENTRAÇÃO DE MARCA na R2.** Medição em
`cobertura_de_faixa_r2`, dentro de `dados/modelos-robo.json`: acima de **6.000 Pa** só
existem 2 elegíveis (o portão da seção 9 pede 3), e **toda faixa acima de 3.000 Pa é 100%
Xiaomi** — inclusive a de pet, que é a que vende. Não se conserta afrouxando
elegibilidade: conserta-se achando Pa de **outra marca** nessa faixa. Continua sendo
trabalho de verdade; caiu para segundo porque (a) rende nas duas ferramentas de uma vez e
(b) só rende numa.
(c) **MANUAIS EM PDF DA WAP — a melhor porta de entrada para o NÍVEL 2 da escada de
fontes.** A WAP publica um manual por modelo em `mais.conteudo.wap.ind.br`, com revisão e
data no nome do arquivo. Hoje o domínio devolve `EGRESS_BLOCKED`; no dia em que abrir,
esses PDFs sobem o banco inteiro da marca de nível 3 para nível 2 de uma vez, trazem o Pa
dos modelos que a loja declara só como "três modos de sucção" **e**, pela varredura da
R1, são a chance de tirar W400, W1000 e W310 do vazio duplo. Toda a ilha está em nível 3
ou 4 — nenhuma fonte de nível 2 ainda.
*(PONTEIRO DO PENTE FINO, 28/09/2026: "hoje" aqui é **09/09/2026**, data em que esta linha foi escrita.
**ESSE DIA CHEGOU.** A medição de 17/09/2026 às 12h35Z, neste mesmo arquivo, registra
`mais.conteudo.wap.ind.br  200  aberto` entre os cinco caminhos liberados pelo Raphael, e conclui com todas as
letras: "OS CINCO CAMINHOS ESTAO ABERTOS." Motivo velho manda não tentar — é a 25.4-b.3. O que impede a coleta
hoje é o modo de medição do despacho de 21/09, não a rede.)*
(d) **pares (minutos, m²): a lacuna mudou de natureza e NÃO é mais coleta.** Ficou medido
que Xiaomi, WAP, Multi e Positivo **não declaram m² em canal nenhum** — só a Electrolux
declara. Não adianta procurar mais: o número não está publicado. A
`taxa-cobertura-m2-por-min` continua `pendente` e **proibida em fórmula**, e a recusa
virou conteúdo: a R2 mostra os minutos, diz que o fabricante não declara área e explica
por que não chuta.

(e) ~~**A RECARGA DOS MODELOS QUE JÁ DECLARAM COBERTURA.**~~ **FECHADO em
12/09/2026, e NÃO por coleta: a lacuna mudou de natureza, como a dos m² no item
(d).** Nenhuma página de modelo declara tempo de carga (conferido no ERB60 e no
ERB80). O único número que a Electrolux publica no canal alcançável está num
artigo de **família** — 24 h na primeira carga, 5 h nas seguintes — e esse mesmo
artigo declara, **na mesma frase**, autonomia de 90 minutos, que não é a de
nenhum dos cinco (100, 100, 100, 100 e 120). O artigo fala de outro aparelho.
Os cinco `motivo_do_null` agora carregam essa causa, com o nome do documento. O
caminho de volta é a leitura direta do manual de cada modelo, que segue atrás do
egresso fechado. **O texto original fica abaixo, porque a medição que o derrubou
só faz sentido ao lado da expectativa que ele criou:**

(e-original) **A RECARGA DOS MODELOS QUE JÁ DECLARAM COBERTURA — o item de MENOR custo e
MAIOR retorno que a varredura da R2 encontrou, e ele não existia nesta lista até
11/09/2026.** Medido: a fórmula do tempo real da especificação precisa de TRÊS
números declarados — cobertura por carga, autonomia e recarga — e **nenhum dos 28
modelos publicáveis tem os três**. Os 5 da Electrolux declaram cobertura e
autonomia e calam a recarga; o Xiaomi S20 e o Positivo PRA2000 declaram recarga e
calam a cobertura. **Um campo, em cinco modelos de uma marca só, destrava a frase
que é a razão de a R2 existir** — "a sua casa fica pronta em X minutos" — e ela
hoje sai pela metade, dizendo que o total depende de um número que ninguém
publica. Não é lacuna de mercado como a dos m²: a recarga é dado de manual, e a
Electrolux publica manual.

~~**O EGRESSO DIRETO A ESSES DOMÍNIOS SEGUE FECHADO, E ISSO NÃO BLOQUEIA O 3c.**~~ *(**PONTEIRO DO PENTE FINO, 12/10/2026 — O PRESENTE DO INDICATIVO AQUI É A 25.4-b.3 EM AÇÃO: motivo velho manda não tentar.** O despacho do Raphael de **17/09/2026**, neste mesmo arquivo, mediu `mais.conteudo.wap.ind.br` em **200 aberto** e `www.mi.com` em **301 aberto**, e fechou com *"OS CINCO CAMINHOS ESTAO ABERTOS"*. E a §4 do contrato já avisa que **o endereço que vale está no BANCO, não na frase que descreve o bloqueio** — foi exatamente nesta ilha que isso foi aprendido, porque os sete registros da marca apontam para `www.mi.com/br` e não para os nomes abaixo. A medição de 11/09 continua verdadeira **para aquele dia e para aqueles nomes**; ela não autoriza ninguém a não tentar hoje.)* Medido em
11/09/2026: `mi.com.br`, `xiaomi.com.br`, `wap.ind.br` e
`mais.conteudo.wap.ind.br` devolvem `000` — só os domínios das ilhas respondem.
*(O texto que ficava aqui mandava testar esses endereços com `curl` e dar o 3c inteiro por
bloqueado se eles falhassem. Foi exatamente isso que parou a coleta desta ilha por três dias:
o banco sempre citou `www.mi.com/br`, e a busca alcança. A seção 4 do `ARQUIPELAGO.md` virou
regra a partir deste caso — **o endereço que se testa sai do BANCO, do campo `url` da fonte
que se quer reler, nunca da prosa que descreve o bloqueio** —, e o registro de 13/09 mais
abaixo neste mesmo arquivo já dizia o contrário desta linha. Corrigido pelo Pente Fino em
14/09/2026.)*
**Antes de escolher um alvo do 3c:** abra o registro que você quer melhorar, copie o endereço
do campo `url` dele, e teste **esse**. Teste também os **dois canais**, que são redes
diferentes — egresso direto (`curl`/`WebFetch`) e canal de busca —, como manda o item
"O EGRESSO DIRETO E O CANAL DE BUSCA SÃO DUAS REDES DIFERENTES" em "Específico desta ilha".
Uma falha só vira bloqueio depois de repetir na mesma execução (seções 4 e 20.2), e bloqueio
herdado do `ESTADO.md` é retestado antes de ser respeitado. Alvo cujo canal estiver
comprovadamente fechado nos dois cai para o trabalho de repositório listado em "Específico
desta ilha", que não depende de rede nenhuma — o 3c inteiro, não.

**ANTES de colher qualquer coisa para o 3c, rode `python3 ferramentas/cobertura-r1.py` e
`ferramentas/validar-banco.py`.** As duas varreduras são o que separa "acrescentei um
item" de "tirei uma entrada do vazio" — e foi contando itens, em vez de varrer, que a
lacuna da R1 ficou escondida atrás de "33 pares declarados".

**4. FERRAMENTAS**, uma por execução, já nascendo com JSON-LD, tabela de exemplos pré-renderizada, resposta antes da explicação e procedência na frase. **Não deixe retrofit para depois** — foi o que custou dias na Aquametria.

**4 e 4e — AS DUAS FERRAMENTAS ESTÃO NO AR.** A R1 desde 10/09/2026
(`snippets/robometria-r1.php`, v1.1.1) e a **R2 desde 11/09/2026**
(`snippets/robometria-r2.php` v1.0.0, manifest revisão 12, `/status` conferido),
em `https://robometria.com.br/quantos-pa-o-robo-aspirador-precisa/`. As cinco
decisões abaixo deixaram de ser opinião e viraram o jeito desta ilha — **ferramenta
nova nasce com elas, nunca com retrofit depois:**

1. **A resposta é servida pelo SERVIDOR.** Formulário GET para a própria página, resposta
   montada em PHP. Sem JavaScript a ferramenta funciona por completo, e cada consulta tem
   a resposta inteira no HTML servido. Não repita o desenho de calculadora que só calcula
   no navegador: para um modelo de linguagem, aquilo é um formulário vazio.
2. **A regra mora na implementação de referência, e o PHP não a reescreve.**
   `ferramentas/gerar-r1.py` importa `cobertura-r1.py`, deriva os fatos para
   `dados/r1-respostas.json` (que o Sync leva para uma option) e o snippet só escreve a
   frase, acentuada. `ferramentas/teste-r1.php` compara **as 188 frases** das duas
   implementações ignorando acento: elas batem por construção, não por sorte. **A R2 tem
   que ganhar a mesma dupla**, e a referência dela ainda não existe.
3. **O caso-âncora é escolhido por regra, nunca a dedo**, e sai no HTML sem clique nenhum
   — é ele que um modelo de linguagem lê como resposta.
4. **Consulta não vira URL indexável:** `?modelo=…` sai com `noindex,follow` e canônica
   para a página limpa (seção 14.1). Domínio novo não tem orçamento de rastreamento para
   centenas de combinações.
5. **A PORTA DE COMPRA VEM ANTES DA PROVA DE PROCEDÊNCIA, e existe antes do link**
   (v1.1.0, 10/09/2026 — item 0 do despacho, hoje cumprido). A R1 estreou com um único
   link clicável por peça, e ele ia para a loja do fabricante: a página ficou impecável
   de procedência e perfeita para a Electrolux. Agora o bloco "Onde comprar estas peças"
   vem antes, com o aviso de comissão dentro dele; a procedência é link de texto "fonte"
   com `rel="nofollow noopener"`, nunca um botão e sem fundo no CSS; e o bloco **nasce
   com a porta de compra já aberta**, descendo a escada da 25.1 e parando no primeiro
   degrau que servir — ficha (`url`), busca encurtada (`url_busca`) ou, enquanto o
   encurtamento não existir, a busca crua de `url_busca_produto`, que sai **sem**
   `rel="sponsored"` porque ninguém paga por aquele clique. Quando não há o que
   recomendar, o bloco não lista **e a página diz por quê**. `teste-r1.php` mede os
   cinco pontos (seção 13 dele), e a R2 nasce com isso, não com retrofit.
   *(Esta decisão mandava o bloco nascer "reservando o lugar com 'Link de loja em breve'",
   com o argumento — correto na época — de que esconder o bloco devolveria à procedência o
   papel de única porta clicável. A frase foi **PROIBIDA pela seção 7 do `ARQUIPELAGO.md`
   em 14/09/2026** e retirada de cinco lugares desta ilha no mesmo dia (casca 1.6.0, R1
   1.7.0, R2 1.5.0); medido no ar em 16/09/2026 pelo Pente Fino: **zero ocorrências de
   "em breve" nas 9 URLs do sitemap**. A ordem velha ficou de pé e faria a próxima
   ferramenta nascer com o defeito. Corrigido pelo Pente Fino em 16/09/2026.)*

**O QUE A R2 ACRESCENTOU À DECISÃO 2, e vale para toda ferramenta de entrada
contínua.** A entrada da R1 é uma lista fechada, então o gerador pré-calcula toda
resposta possível e o snippet vira um escritor de frases. A da R2 tem metragem
contínua de 10 a 400 m², e por isso o PHP **precisa** fazer aritmética. A regra
continua na referência e viaja como fato; a aritmética declarada o PHP faz, e a
prova de que faz igual é uma **GRADE** que o teste percorre inteira — 9 situações,
114 cartões, 200 casos de metragem. E a grade tem que incluir as **bordas**: a de
10 em 10 m² não pegava trocar `ceil` por `floor + 1`, porque 162 e 166 m² não têm
múltiplo terminado em zero. Grade que não cobre a borda é amostra com nome de grade.

**A RÉGUA DE UMA REGRA NÃO PODE MORAR NO SNIPPET SE QUEM A CONFERE É O TESTE.** A
R2 nasceu com uma função `atende( $pa, $limiar )` que respeitava o operador da
fonte, nunca era chamada na montagem da página, e só o teste chamava — para
conferir a lista que o snippet publica. Trocar o `>` por `>=` fazia as duas metades
errarem juntas e o teste passar, com um modelo que a fonte citada não cobre em
primeiro lugar numa lista de recomendação. A função saiu do snippet e a comparação
passou a ser escrita no teste, lida do operador que a fonte declara. **Função morta
num snippet publicado não é neutra: ela parece a regra, e um dia alguém a usa.**

**E o achado que só apareceu LENDO a resposta como um leitor lê:** a página se
contradizia na mesma tela, dizendo "a Electrolux declara o filtro X compatível com o
ERB60" e, na frase seguinte, "a Electrolux não vende o filtro avulso para este modelo".
"Não vende avulso" é afirmação sobre o catálogo inteiro do modelo — frase que só o
resultado inteiro sustenta não pode ser escrita olhando uma peça de cada vez. **A R2 tem
frases da mesma família** ("nenhum modelo atende a sua metragem"): escreva-as depois de
montar o resultado inteiro, não durante.

**5. ARTIGOS-ÂNCORA** pareados com cada ferramenta, na mesma execução.

**OS DOIS ESTÃO NO AR.** O da R2 desde 11/09/2026
(`snippets/robometria-a2.php` v1.0.0, manifest revisão 13):
`https://robometria.com.br/quantos-m2-o-robo-aspirador-limpa-por-carga/`. Ele não
repete a ferramenta — a R2 calcula a casa da pessoa, o artigo conta o catálogo e
responde a pergunta anterior, de onde vem o número de m² que os sites publicam.

**A PROVA DE QUE A TESE É DERIVADA PASSOU A RODAR DENTRO DO TESTE, toda vez.** No
A1 as mutações foram feitas uma vez, à mão, por quem escreveu. No A2
(`teste-a2.php`) elas são parte do arquivo: seis bancos adulterados num
subprocesso, um por molde, exigindo que o texto troque de forma **e** que os
números de hoje sumam da tela. Ler a página de hoje só prova que ela está certa
hoje — e a decisão 1 abaixo é sobre amanhã. **Artigo novo nasce assim.**

**E o A1 publicava o FAQPage em ASCII.** "Nao. Nas 16 pecas de reposicao..." dentro
do JSON-LD, que é justamente o canal que a seção 5 do `ARQUIPELAGO.md` diz valer
tanto quanto ranquear. Corrigido em 11/09/2026 no `gerar-a1.py`, sem tocar no
snippet. **O banco é ASCII porque ele CITA fontes; o que a ilha ESCREVE sai
acentuado — e isso vale também para o que ela escreve dentro de marcação.**

**O DA R1 ESTÁ NO AR desde 10/09/2026** (`snippets/robometria-a1.php` v1.0.0, manifest
revisão 11): `https://robometria.com.br/filtro-universal-de-robo-aspirador/`. Ele fechou a
malha da R1 nos dois sentidos — duas listagens (home e hub), três irmãs, e a R1 v1.1.1
apontando de volta. **O artigo da R2 nasce junto com a R2, na mesma execução**, e herda as
três decisões que este bloco fixou:

1. **A tese do artigo é derivada, nunca digitada.** `ferramentas/gerar-a1.py` deriva os
   números do banco para `dados/a1-fatos.json`, e a frase de abertura tem DUAS formas,
   escolhidas pela contagem. Um artigo cuja tese é um número e que traz esse número dentro
   do HTML passa a mentir em silêncio no dia em que o banco cresce — e "em silêncio" é o
   ponto: ninguém relê artigo publicado.
2. **A DESCRIÇÃO DO JSON-LD E A RESPOSTA DO FAQPage SÃO PARTE DA TESE, não embrulho.** O
   defeito só apareceu ao plantar uma peça multimarca numa cópia do banco: a página visível
   se corrigia e o JSON-LD continuava afirmando o que deixara de valer. Numa ilha cuja seção
   5 diz que ser recomendado pela IA vale tanto quanto ranquear, **contradizer-se no canal
   que a IA lê é pior do que na tela**. Todo artigo novo deriva os três lugares juntos.
3. **O artigo não repete a ferramenta.** Sem formulário: a consulta é da ferramenta, e duas
   páginas respondendo a mesma coisa competem entre si no índice (seção 14.4).

**A PROVA DE QUE UMA TRAVA REPROVA É PARTE DO BLOCO.** As travas novas do `teste-a1.php`
foram medidas quebrando o banco de propósito numa cópia — números adulterados nos fatos e
uma peça multimarca plantada. Trava que nunca foi vista reprovando é trava não medida.

**A SEXTA DECISÃO, fixada em 12/09/2026 no A2 e valendo para toda página desta ilha: A
ATRIBUIÇÃO DE UM NÚMERO É LIDA DO DEGRAU, NUNCA DIGITADA — e a régua que a deriva serve
a QUALQUER campo.** A R2 fechou isso em 11/09 para o Pa, e escreveu no próprio registro o
que aconteceria no dia em que um número entrasse por loja oficial da marca: "a página
emprestaria calada a autoridade do fabricante a quem apenas transcreveu". No A2 esse dia
já era o dia — a área por carga dos cinco Electrolux vem do degrau 4, e os cinco cartões
publicavam "O fabricante declara". Duas coisas seguem disso, e valem antes de escrever
qualquer página nova:

1. **Regra derivável por um campo só é regra que a segunda página reescreve.** A versão
   de 11/09 só sabia derivar a procedência do Pa; o A2 decide pela ÁREA e ficou sem de
   onde ler. Hoje quem deriva é `procedencia_do_campo(m, campo)` em `cobertura-r2.py` —
   página nova chama essa, não escreve a sua.
2. **Frase que publica DOIS números precisa de DUAS procedências.** Hoje os dois do
   cartão do A2 saem da mesma fonte, e é justamente por isso que a frase não pode
   presumir: verdade por coincidência do banco é a família de defeito que esta ilha já
   pagou duas vezes. Trava latente assim só conta como medida quando a mutação PRODUZ o
   mundo em que ela morde — ver `ferramentas/mutacoes-a2-procedencia.py`.

**5b. MALHA DE PÁGINAS.** Camadas: (1) ficha de peça; (2) ficha de modelo de robô; (3) página de parâmetro ("robô para 80 m²", "robô acima de 4.000 Pa"); (4) cruzamentos (modelo × peça, marca × tipo de peça, parâmetro × modelo).

> **A PRIMEIRA LEVA SAIU EM 21/09/2026, 19h54Z — CINCO URLs NO AR, CONFERIDAS.** `/pecas/`, `/pecas/filtros/` e as três filhas de marca (`xiaomi`, `wap`, `electrolux`), snippet `robometria-malha.php` v1.0.0, manifest na revisão 80 e `/status` em 80. As cinco respondem 200, entraram no `wp-sitemap-posts-page-1.xml` (de 9 para 14 URLs) e são as primeiras páginas desta ilha com **pai de verdade** no WordPress (`post_parent`, 16.2) — as nove antigas moram todas na raiz.
>
> **O QUE A LEVA MUDOU NO NÚMERO QUE ESTE ARQUIVO TRAZIA, e a mudança é o próprio recontar que o `ARVORE.md` manda fazer:** contando também os **kits** que declaram filtro na composição — que é o que o leitor de fato compra para trocar o filtro do ERB80 —, a categoria tem **16 itens em 5 marcas** (11 filtros avulsos + 5 kits), e a Electrolux tem **6** itens, não "1 + 5". Nenhuma frase chama kit de filtro: onde há kit, o sujeito é "itens que entregam filtro" e a composição sai escrita.
>
> **A CLASSIFICAÇÃO DE SERP DA 14.9 FOI FEITA ANTES DE ESCREVER PÁGINA NENHUMA** e está em `dados/serp-malha-pecas-2026-09-21.md`, consulta a consulta, com o que ocupa o top 10 de cada uma. Nas cinco, o top 10 responde pelo **aparelho** e a pergunta da **peça** não tem resposta publicada; no `filtro do ERB60` são **10 de 10** resultados da ficha de venda do robô. O arquivo também escreve o que a medição **não** autoriza — a família "melhor robô aspirador" segue fora da fila.
>
> **A DECISÃO DE HIERARQUIA NO WORDPRESS, que este arquivo listava como pendente, foi tomada:** quem cria página de malha é o snippet dela, na ordem da árvore (mãe antes de filha, porque o `post_parent` precisa do id da mãe), e a identidade canônica de cada página é o meta `_robometria_id` com a **chave** (`pecas-filtros-xiaomi`) — nunca o `post_name`, que é só o último degrau e colidiria com `/modelos/xiaomi/` no dia em que ela nascer. A casca não ganhou um segundo mapa da árvore: ganhou `robometria_casca_malha()`, um registro filtrado que o snippet preenche.
>
> **A PRÓXIMA LEVA DESTA CATEGORIA JÁ ESTÁ MEDIDA, e ela não é de filtro:** `/pecas/escovas-laterais/` (13 itens, 5 marcas) e `/pecas/mops/` (19 itens, 5 marcas) **também passam no portão hoje**. Não nasceram porque a ordem de levas manda uma categoria por vez e o teto da 21.4 são 10 URLs por leva — não porque falte dado. Cada uma custa uma entrada no registro do `snippets/robometria-malha.php` mais a classificação de SERP das consultas novas. `/pecas/escovas-principais/` (só uma marca com 3 itens) e `/pecas/baterias/` (1 marca) seguem travadas por dado, e isso é o portão da 16.5 funcionando.
>
> **O QUE A LEVA NÃO FEZ, dito para ninguém somar errado:** o menu continua apontando "Peças" para a **ferramenta**, e não para `/pecas/`. O `ARVORE.md` condiciona a troca do rótulo do menu a `/pecas/` **e** `/succao/` existirem, e `/succao/` nasce na leva 2 — trocar metade do menu agora deixaria dois rótulos irmãos apontando para naturezas diferentes. `/ferramentas/` também continua de pé, pelo mesmo motivo: ela é retirada com 301 quando as duas seções existirem.

*(O texto que este quadro substituiu, de 21/09/2026 de manhã, está preservado abaixo — é a medição que autorizou a leva.)*

> **O PORTÃO DE DADO DA PRIMEIRA CATEGORIA FECHOU EM 21/09/2026 — e até esse dia ninguém tinha contado.** A ordem de levas do `ARVORE.md` (seção 5) manda abrir `/pecas/` + `/pecas/filtros/` **com as 3 primeiras filhas**, e a 16.5 só deixa a categoria nascer com três filhas de dado real. Contado no `main` antes da leva do dia: o banco tinha filtro de três marcas e **só duas passavam** no portão de dado da seção 13 — Xiaomi (4 filtros) e Electrolux (1 avulso + 5 Kits Performance que declaram `filtro` na composição); a Multi tinha 2. **A leva dos quatro filtros levantou a terceira** (WAP, com 3), e a tabela das três, com os modelos que cada uma responde, está no `ARVORE.md` seção 5.
>
> **O que ainda falta antes da primeira página, e não é dado:** a **classificação de SERP da 14.9** para as três consultas-alvo — pré-requisito escrito, não feito nesta execução — e a decisão de hierarquia no WordPress, porque `robometria_casca_garantir_paginas()` cria página por slug plano e `/pecas/filtros/` precisa de `post_parent` (16.2). O reenvio do sitemap, que este arquivo e o `ARVORE.md` citavam como trava, **morreu em 16/09**: o item 4 da DEFINIÇÃO DE PRONTA registra o sitemap processado e a leitura semanal do mesmo dia mediu 6 indexadas de 9.

**6. LISTA DE PROSPECÇÃO DO WIDGET** — lojas brasileiras de robô aspirador e assistência técnica com site próprio, `publicar: false`. É a **única** alavanca de link do projeto.

## Específico desta ilha
- **Compatibilidade de peça é o produto desta ilha.** Uma informação errada aqui destrói a confiança inteira. Toda afirmação de compatibilidade carrega fonte do fabricante e data na própria frase.
- ~~Amazon paga 8% em Eletrodomésticos, mas a conta **não** deve ser aberta até haver tráfego: a regra das 3 vendas em 180 dias começa no cadastro.~~ A Shopee já está aberta e serve todas as ilhas. *(**PONTEIRO DO PENTE FINO, 12/10/2026 — É A SEGUNDA CÓPIA DA FRASE DO CASO AMAZON, e a outra estava no `ESTADO.md` da aquametria.** A §7 do `ARQUIPELAGO.md` mantém a Amazon **FORA de todas as ilhas** e proíbe criar conta em plataforma nenhuma; a `bussola/fila.md` tirou os 7–8% dela da âncora do M em 14/09/2026 por este motivo exato. "Não abrir até haver tráfego" é condição, e condição envelhece para o lado errado: ela passa a autorizar no dia em que o tráfego chega. As duas ilhas nascidas em 14/09 (`ohmetria/PROMPT.md:67`, `jornadafly/PROMPT.md:75`) trazem a formulação que vale: *"Amazon está fora de tudo (seção 7): não é âncora de comissão, não é evidência de cobertura, não é categoria de referência"*.)*
- **WordPress, casca, AS DUAS ferramentas e OS DOIS artigos estão no ar desde 11/09/2026** (manifest revisão 13, 9 páginas no sitemap). Os blocos 1, 2, 3, 3b, 4, 4e e 5 estão feitos para os dois eixos da ilha.
- ~~**ACHADO DE 11/09/2026: `robometria_casca_numeros()` lia uma option que nunca existiu no site.**~~ **CUMPRIDO em 11/09/2026** (casca 1.3.0, revisão 16): os onze números que a ilha publica sobre si mesma viajam em `dados/casca-fatos.json`, publicável, com as réguas da medição dentro do arquivo, e o gerador recusa gravar se o banco de hoje não bater. Um dos números já mentia: dizia 33 pares e o site serve 32.
- **UM NOME POR PÁGINA, e ele tem uma fonte só — 11/09/2026, casca 1.4.0, revisão 17, conferida no ar.** `robometria_casca_nome_da_pagina()` resolve as nove páginas; o H1 (post_title), o `<title>`, o `og:title`, o degrau da trilha e o rótulo do cartão **derivam** dela. Seis das nove tinham dois nomes ao mesmo tempo, porque o mapa das cabeças trazia um `titulo` digitado ao lado do da definição da página. **Página nova não precisa lembrar de nada**: nomeia-se num lugar só, e o portão `ferramentas/teste-voz.php` cobra as cinco superfícies.
  **O `<title>` agora é escrito por este repositório** (`document_title_parts` na casca). Antes a home servia o nome do site mais a descrição curta do wp-admin — 73 caracteres, vocabulário de dentro da fábrica, num campo que nenhum arquivo daqui escreve. **O teto é 65 caracteres, cobrado no NOME (52), na bancada, antes de publicar.**
- **TODA PÁGINA DESTA ILHA TEM UM SEGUNDO ESTADO VÁLIDO, e ele é invisível para quem mede o corpo.** Quando o banco não chega, as duas ferramentas, os dois artigos e o trecho de números da metodologia servem "estamos sem o banco" — página inteira, com cabeçalho, rodapé e prosa honesta. `ferramentas/varrer-corpo.php` passou dois dias medindo TRÊS desses estados como se fossem a página (a1 com 1.118 caracteres, a2 com 1.107, a metodologia sem os números), porque não carregava as options que o Sync grava. Agora: dono único do aviso (`robometria_casca_sem_banco_html`), marca `rbm-sem-banco` no markup, `!!! sem-banco` na linha do estado varrido, e **dois portões reprovando** (`teste-voz.php` e `teste-acentuacao.php`). **Bancada nova copia o boot inteiro — options E snippets —, ou mede a metade que não dá erro.**
- ~~**O PRÓXIMO PASSO é a vitrine de produto dentro do resultado da R2.**~~ **ERA
  FALSO, e o registro fica: a vitrine existia desde 11/09**, nasceu junto com a R2 e
  `robometria_r2_vitrine()` já era chamada na resposta. O passo tinha sido escrito de
  memória e nunca medido, e quem o leu como fato quase construiu de novo o que já
  estava no ar. **Antes de começar um bloco, abra a URL** — custa dois minutos e é a
  mesma regra que a seção 20.2 do contrato aplica a bloqueio de rede: estado herdado
  de execução anterior se reconfere, nunca se lê como fato.
  **O que o cartão realmente não tinha era PROCEDÊNCIA, e isso foi fechado em
  11/09/2026** (R2 1.2.0, revisão 18): o Pa é o único número que decide a
  recomendação e saía sem endereço, sem data e sem o degrau da escada. Ver o
  `REGISTRO.md`.
- ~~**O PRÓXIMO PASSO, medido no ar em 23h37Z de 11/09/2026 e não lembrado:** o **A2**
  (`/quantos-m2-o-robo-aspirador-limpa-por-carga/`) serve **5 cartões de vitrine com
  ZERO procedência** — "O fabricante declara 166 m² por carga", sem endereço, sem
  data, sem degrau e sem link. É o mesmo defeito que a R2 acabou de fechar, na página
  irmã dela, e a casca já tem todas as peças (`na_tela` na escada de fontes,
  `robometria_casca_fonte_link`, e o padrão de teste da seção 16 do `teste-r2.php`
  para copiar). Depois dele, a seção **"Exatamente no limiar"** da própria R2, que
  nomeia modelos e Pa e também não cita origem.~~ **OS DOIS ESTÃO CUMPRIDOS:** o A2
  em 12/09/2026 (A2 1.2.0, revisão 20) e a seção da R2 em 12/09/2026 (R2 **1.3.0**,
  revisão **22**, `/status` conferido às 19h30Z em um disparo). Com isso **não resta
  nenhum lugar nas duas ferramentas nem nos dois artigos em que um número decide e a
  origem não aparece** — mede isso a seção 17 do `teste-r2.php` e a do
  `conferir-no-ar.py`, no HTML servido.
  **A DECISÃO QUE FICOU, e vale para toda seção desta ilha que NÃO recomenda:** a
  regra da seção 7 (porta de compra antes da procedência) existe para o link de fonte
  nunca ser a única coisa clicável de um bloco. Onde a página recusa o item, a porta
  não pode existir — e o que a regra proíbe é o **silêncio** sobre a ausência, não a
  ausência. Então a seção declara que não vende e diz por quê. Trocar um silêncio por
  outro não é conserto.
  **E o `afiliado.sub_id_2` saiu do banco na mesma passada:** ele nomeia a PÁGINA que
  levou o clique, e o banco só sabe dizer um valor por registro. Cada gerador carimba
  o próprio código (R1, R2, A1, A2); `validar-banco.py` reprova o campo de volta no
  banco, e a seção 17 do `teste-casca.php` cobra que cada arquivo de dados carimbe só
  o seu — **página nova que copiar um gerador antigo reprova antes de existir URL**.
  ~~**O PRÓXIMO PASSO** é a transcrição da composição dos kits e o item **(e)** do 3c.~~
  **OS DOIS FORAM FECHADOS EM 12/09/2026**, e cada um de um jeito: a transcrição
  **entregue** (ERB30 e ERB44, ver os itens logo abaixo) e a recarga **recusada com
  causa medida** — ela deixou de ser coleta, como os m² do item (d). O que destravou
  não foi a rede abrir: foi separar o egresso direto do canal de busca.
  ~~**O PRÓXIMO PASSO AGORA** é o kit do ERB80.~~ **CUMPRIDO em 12/09/2026** (ver
  os itens abaixo), junto com o pano de microfibra que a mesma varredura achou.
  ~~**O PRÓXIMO PASSO AGORA** são as **peças da Xiaomi e da WAP com código.**~~
  **O LADO XIAOMI FOI CUMPRIDO em 13/09/2026** (manifest revisão 25, `/status`
  conferido em UM disparo): oito peças com código entraram, a R1 foi de 16 para
  **20 dos 28** modelos e o cruzamento com a R2 de **3 para 7**. E a causa dos três
  dias parados **não era a rede**: o `PROMPT.md` e o `ESTADO.md` mandavam testar
  `mi.com.br` e `xiaomi.com.br`, e o banco desta ilha sempre citou
  **`www.mi.com/br`** — o endereço está escrito em sete registros desde 09/09. O
  egresso direto segue fechado por política nos três; a **busca alcança `mi.com`**,
  e nunca tinha sido testada nele. **Quando o canal falhar, confira o endereço
  contra o BANCO**, que é quem guarda a fonte, e não contra a prosa que descreve o
  bloqueio.
  ~~**O PRÓXIMO PASSO AGORA é a WAP, e o alvo TROCOU: lá o gargalo é MODELO, não
  peça.**~~ **O LADO DO MODELO FOI CUMPRIDO em 13/09/2026** (manifest revisão 26,
  `/status` conferido em UM disparo): **W90, W100, W100C, W300 e WSMART** entraram,
  e a WAP passou de 3 para **8** modelos. Nenhum dos cinco declara Pa — a marca
  publica Pa no W400 e nível de sucção no resto —, então a leva **não move a R2**:
  ela existe para abrir o lado do modelo, que era o que travava a peça. O preço
  está medido e é honesto: a R1 continua respondendo em 20 modelos e passa a sair
  **vazia em 13** (era 8), e a página de metodologia publica os dois números
  contados. Ordem "modelo antes de peça" cumprida.
  ~~**O PRÓXIMO PASSO AGORA é a PEÇA da WAP.**~~ **REMEDIDO EM 14/09/2026, 19h25Z,
  e o resultado foi NEGATIVO — o que muda a ordem da fila, não o diagnóstico.** A
  peça da WAP foi o primeiro alvo desta execução, e as duas medições pedidas abaixo
  foram feitas: (i) o egresso direto a `loja.wap.ind.br`, `blog.wap.ind.br` e
  `www.wap.ind.br` devolveu `000` nos três, com `connect_rejected` do proxy, e o
  `WebFetch` devolveu `EGRESS_BLOCKED`; (ii) **a passada limpa não devolve o
  código**. Buscando com `FW006267` na consulta, ele volta — o que é circular e não
  vale; buscando pelo título do produto, restrito a `loja.wap.ind.br`, a página
  aparece e **o campo da ficha não**, com a própria busca dizendo que o número não
  estava no conteúdo recuperado. É a terceira passada limpa a falhar no mesmo
  ponto, em execuções diferentes: **não é teimosia da busca, é o canal.** E os
  quatro modelos WAP que continuam no vazio da R1 (W400, W1000, W310, W100C) não
  têm página de peça de reposição na loja — duas passadas devolveram só a página do
  próprio robô e categorias genéricas. Fica valendo: quem destrava é o egresso
  abrindo, ou alguém lendo a ficha no navegador. **Por isso o alvo desta execução
  passou a ser o Xiaomi, que é o canal que funciona** — e a leva B106GL tirou o S10
  do vazio. A varredura de 13/09 já abriu as páginas de acessório
  por modelo (W300 com 9 acessórios em 7 categorias — filtro, escova, carregador,
  recipiente, mop, controle remoto e pincel; WSMART com 9; W90 com escova rotativa
  e carregador) e `marcas.json` já tem o `canal_de_pecas` da marca. **O que
  impediu a gravação hoje foram duas coisas, e as duas são de método:**
  1. **O código voltou em UMA passada e não voltou na segunda.** `FW006267` na
     escova direita do W300, `FW008028` na escova central do WSMART e `FW009132`
     na escova rotativa do W90 — nas três, a segunda passada limpa não devolveu o
     código. Um código de peça é o que a pessoa digita na busca da loja: entrar com
     ele meio confirmado é pior que não entrar.
  2. **A página de acessório NÃO declara a função da escova.** "Direita",
     "Esquerda", "Central", "Frontal" e "Rotativa" são **nomes**, e ler
     `tipo_de_peca` de um nome é a heurística por vizinhança que a seção 8 do
     contrato proíbe — a mesma que fez a Xiaomi publicar um catálogo de variantes
     como kit. Quem for pegar isto decide primeiro **onde** a função está
     declarada (a ficha do próprio robô lista o que vem na caixa, e é candidata),
     e só então grava.
  **E existe um terceiro alvo barato que apareceu junto:** o W300 e o WSMART
  publicam acessório na categoria **Recipiente**, e `reservatorio` é justamente o
  único tipo do vocabulário sem NENHUMA peça no banco inteiro — é o tipo que saiu
  do seletor da R1 por isso. Uma peça de reservatório com função declarada devolve
  o tipo ao seletor.
  **Os manuais em PDF continuam sendo a porta do nível 2** e agora são oito, um por
  modelo WAP do banco, com revisão e data no nome do arquivo (W400 "FW009293
  REV00MAI23", W1000 "FW010143 REV03ABR25", W90 "FW010263 REV00JAN24", W100
  "FW007467 REV01OUT21", W100C "FW008617 REV00SET21", WSMART "FW007881 REV. 00
  ABRIL/2020"). Só o `WebFetch` do PDF segue bloqueado; **o WSMART é a exceção de
  endereço** — a WAP guarda o manual dele no próprio blog, e não em
  `mais.conteudo.wap.ind.br`.
  **E há alvos de CATEGORIA DESCOBERTA que o vocabulário não comporta — dois
  agora, porque a leva da Xiaomi acrescentou a tampa de escova `D106-BZSZ` do S20
  ao lado do saco descartável do ERB80. Os dois ficam fora pela mesma régua:**
  `loja.electrolux.com.br/kit-3-sacos-descartaveis-electrolux-para-robo-aspirador-erb80/p`.
  Saco descartável é consumível de base autolimpante, e o ERB80 tem base
  autolimpante — mas `tipo_de_peca` no `esquema-banco.json` não tem esse tipo, e
  **acrescentar tipo mexe no seletor da R1, na cobertura e nos portões**. Fica
  registrado como categoria descoberta, não como coleta pendente: quem for pegá-lo
  decide primeiro se o tipo nasce, e a régua dessa decisão é a 14.3 (faixa
  descoberta, não número redondo). Na mesma varredura apareceu também um **ERB40**
  com Kit Performance próprio, e ele não está em `modelos-robo.json`.
  **A leva de malha (5b) continua travada** pela metade humana do despacho: o sitemap precisa ser reenviado no Search Console, e isso exige o navegador do Raphael. *(PONTEIRO DO PENTE FINO, 28/09/2026 — ESTA PONTA É DE 11/09 E JÁ NÃO DESCREVE O MUNDO. O item 4 da DEFINIÇÃO DE PRONTA, neste mesmo arquivo, registra o sitemap **FECHADO em 16/09/2026** — "processado, última leitura 15/09, 9 páginas encontradas" —, e a **primeira leva de malha saiu em 21/09/2026 às 19h54Z**, cinco URLs no ar e conferidas. Quem hoje impede leva nova aqui não é o sitemap: é o despacho do Raphael de 21/09, que põe a ilha em modo de medição sem construção.)*
- **Antes de mexer em qualquer snippet, rode a bancada — `python3 ferramentas/bancada.py`.** *(**PONTEIRO DO PENTE FINO, 12/10/2026 — ESTA LINHA ENUMERAVA OITO TESTES DE CABEÇA, QUE É O QUE A LINHA 40 DESTE MESMO ARQUIVO PROÍBE.** O texto original mandava *"rode os OITO testes de bancada: `teste-casca.php`, `teste-r1.php`, `teste-a1.php`, `teste-r2.php`, `teste-a2.php`, `teste-acentuacao.php`, `teste-arvore.php` e `teste-voz.php`"* e afirmava que *"eles são a única verificação da seção 8 que roda sem depender do site"*. Era de 13/09/2026 — a própria linha cita "em 13/09/2026 eram 902 no total" — e o `bancada.py` nasceu em **18/09/2026** exatamente contra isso: a linha 40 diz *"**Não enumere bancada de cabeça neste arquivo nem no `REGISTRO.md`**"*, porque `bancada.py` varre `ferramentas/` e classifica pela convenção de nome. **Contado hoje em `ferramentas/`: 42 portões sem rede** (12 `teste-*`, 28 `mutacoes-*`, 2 `validar-*`) e **48 com `--no-ar`** (mais 6 `conferir-*`). Quem obedecesse à lista de oito rodaria 8 de 42 e declararia a §8 verificada — e os quatro que a lista omite por nome (`teste-malha.php`, `teste-purga-cache.php`, `teste-escada-compra.py`, `teste-navegador-arvore.mjs`) são justamente os da leva de malha e da escada de compra. É a mesma família do ponteiro de 28/09 na linha logo acima: o auditor consertou a linha 1314 e não olhou a 1315.)* Os arquivos de teste rodam todos com a raiz da ilha como argumento (`php ferramentas/teste-casca.php .`). **A contagem de afirmações de cada um NÃO está escrita aqui de propósito** — em 13/09/2026 eram 902 no total, e a lista que ficava nesta linha já tinha cinco números vencidos ao mesmo tempo. Quem quiser o número de hoje roda e lê a última linha; quem escreve número derivado em prosa assina um cheque contra o banco de amanhã, e esta ilha já pagou esse cheque dentro da própria bancada (ver `mutacoes-varredura-por-modelo.py`). Depois do desembarque, `python3 ferramentas/conferir-no-ar.py` mede as nove URLs no ar com régua própria — **e `python3 ferramentas/conferir-kits-no-ar.py` (71) mede a ENTRADA da R1 no ar, 14 estados de modelo × tipo, porque o primeiro mede o caso-âncora e bloco que muda resposta de consulta não aparece lá** — os endereços e os nomes estão escritos literalmente dentro dele, e não lidos do código, para as duas metades não errarem juntas. Eles são a única verificação da seção 8 que roda sem depender do site. **O sexto é o único que varre a ENTRADA INTEIRA** — um estado por página fixa, um por modelo publicável do banco, um por tipo de peça e as bordas da R2, um processo por estado (eram 72 quando isto nasceu; hoje são quantos o banco pedir, e o próprio portão cobra um estado para CADA modelo, por id), via `ferramentas/varrer-corpo.php`: os outros medem o caso-âncora, e foi por isso que "Aspirador Robo" e "Versao A" ficaram invisíveis para cinco testes verdes. O segundo compara as 188 frases publicadas contra a implementação de referência; o terceiro **recalcula a tese do artigo em PHP, direto do banco, sem olhar para o que o gerador em Python escreveu** — duas contas independentes que batem são medição, uma conta sozinha é o que o autor achou.
- **A PORTA DE COMPRA TEM UM DONO SÓ, e ele é a casca.** `robometria_casca_porta_de_compra`, `robometria_casca_rotulo_da_loja`, `robometria_casca_fonte_link` e `robometria_casca_css_vitrine` valem para toda página desta ilha que recomenda item; a R1 delega para elas. Página nova que recomenda produto **chama estas funções**, nunca escreve as suas. Os pesos visuais do botão de compra e do link de procedência são regra do Arquipélago (seção 7), não estilo local: com uma cópia por página, bastaria alguém ajustar uma delas para a ilha voltar — numa página só, e sem ninguém notar — ao defeito de 10/09/2026.
- **Página nova entra no catálogo da casca pelo FILTRO dela**, `robometria_ferramentas` para ferramenta e `robometria_artigos` para artigo. A casca nunca ganha uma cópia da página dentro; é assim que a home e o hub listam qualquer coisa nova sem serem editados de novo, e é o que garante as duas listagens que a seção 9 exige.
- ~~**O BANCO ESTÁ EM ASCII, E AGORA ISSO APARECE NA TELA.**~~ **CUMPRIDO em 11/09/2026.** 121 strings restauradas nos nove campos que a varredura mediu chegando ao corpo servido, e a operação é **provada diacrítico-only**: reduzido a sem-diacrítico, o banco de hoje é byte a byte o de ontem (`dados/acentuacao-restaurada.json`, conferido linha a linha por `teste-acentuacao.php` com régua própria). **A restauração não é releitura:** o acento foi reposto pela ilha, não lido no fabricante — e é por isso que o livro-razão existe, como lista de conferência de quem reler os manuais quando a rede abrir.
  **Quem segura daqui para a frente é `ferramentas/teste-acentuacao.php`**, que lê o CORPO dos 72 estados e reprova qualquer palavra da régua. Palavra ambígua (o "e" que pode ser "é") ficou de fora do mapa de propósito: acertar por adivinhação não é acertar. **O que ficou de fora do escopo, e é trabalho de verdade:** `declarado_como`, `motivo_do_null` e `descricao_na_fonte` seguem em ASCII. Elas NÃO estão na tela hoje (medido), mas são prosa longa e chegam à tela no dia em que alguém as publicar — e aí o portão reprova, que é exatamente o desenho.
- ~~**O KIT DECLARADO NÃO TEM PORTA DE COMPRA, E ISSO SE DESTRAVA POR DADO.**~~
  **CUMPRIDO em 12/09/2026** (manifest revisão 23, `/status` conferido em um
  disparo). A previsão estava certa e foi medida, não suposta: **o dado abriu a
  porta de compra sozinho**, sem uma linha de snippet. Na consulta ERB30 +
  filtro a página agora diz que a Electrolux não vende o filtro avulso, nomeia o
  Kit Performance que o contém, e serve o bloco "Onde comprar" antes da
  procedência. O ERB30 era o único modelo da ilha que não respondia consulta
  nenhuma; a Electrolux passou a 9/9 e a R1 a 16 dos 28 modelos.
  **O QUE FICOU VALENDO PARA A PRÓXIMA TRANSCRIÇÃO, e é o mais importante:** o
  ERB30 veio com quantidades e o **ERB44 veio pela metade** — a página dele
  declara os tipos e não as quantidades, e diz "escovas" sem dizer qual, num
  modelo que tem escova rotativa central vendida à parte. A busca **ofereceu a
  composição do ERB30 como preenchimento** e ela foi recusada: modelo vizinho não
  declara pelo vizinho. Item sem tipo entra com `tipo: null`, que é como o esquema
  diz "o kit serve e nós não sabemos dizer este item" — e a R1 então recusa aquele
  tipo, que é o acerto e não a falta.
- ~~**O KIT DO ERB80 EXISTE NA LOJA E NÃO ESTÁ NO BANCO.**~~ **CUMPRIDO em
  12/09/2026** (manifest revisão 24, `/status` conferido em UM disparo) — **e a
  previsão escrita aqui estava errada, o que vale mais que o registro em si.**
  O texto anterior dizia que o kit entraria "no nível do ERB44, não no do
  ERB30", porque as leituras de então tinham devolvido só o trio genérico. A
  coleta desta execução, com perguntas limpas, achou o contrário: a página do
  kit no domínio do **fabricante**
  (`content.electrolux.com.br/…/kit_performance_erb80/`) descreve os três itens
  **um a um** e nomeia a escova pelo **tipo** — "escovas laterais, direita e
  esquerda". Ele entra ACIMA do ERB44.
  **A CONFERÊNCIA QUE SUSTENTA ISSO CUSTOU UMA LEITURA A MAIS, e é a régua para
  a próxima transcrição desta ilha:** um bloco por item numa página de catálogo
  pode ser molde do gerador de páginas, e aí não declara nada sobre aquele
  produto. O jeito de saber é ler a **página irmã** com a MESMA pergunta — a do
  ERB44, mesmo domínio, mesmo formato, traz só a cópia genérica. Logo o bloco
  por item existe na página do ERB80 porque a Electrolux o escreveu lá; e, de
  quebra, isso confirma que o `tipo: null` do ERB44 foi acerto e não preguiça.
  É a mesma família do "documento de família com dois números", só que a
  declaração vizinha aqui serve para **confirmar**, não para desmascarar.
  **A QUANTIDADE FICOU null NOS TRÊS**, de propósito: "direita e esquerda" está
  numa frase de benefício, descrevendo o que escova lateral faz, não numa lista
  de conteúdo da embalagem. Ler dali um "2" é transformar prosa de venda em
  quantidade declarada. E a busca ofereceu "1 filtro HEPA, 1 pano e 2 escovas"
  dizendo **textualmente** que era "baseado em kits similares de outros
  modelos" — recusado, pela mesma regra que barrou o preenchimento do ERB44.
- **O PANO DE MICROFIBRA ERB60/61/62/80 ENTROU JUNTO, e não estava previsto em
  lugar nenhum** — apareceu na mesma varredura do kit. É a primeira peça avulsa
  desta ilha a servir o ERB80 e cobre quatro modelos de uma vez. **A lição de
  fila:** varredura feita para colher UM alvo devolve vizinhos, e o vizinho aqui
  era mais barato que o alvo. Vale olhar a lista de resultados inteira antes de
  fechar a coleta.
- **FRASE QUE DEPENDE DA VIZINHA É FRASE QUE UM DIA MENTE — e esta estava NO AR
  em três páginas** (12/09/2026, R1 **1.3.0**). A frase do kit quando existe a
  peça avulsa era *"Ele também vem dentro do kit …"*. O pronome só apontava para
  alguma coisa por **sorte de ordem**: as frases saem na ordem do banco, e no
  único caso que existia (o filtro do ERB60/61/62) o registro da peça avulsa
  vinha antes do registro do kit. Quando o pano de microfibra deu ao **mop** um
  avulso, a frase do kit saiu na posição do KIT — depois da escova lateral e
  **antes de o mop ser nomeado**. Oito portões verdes, porque todos mediam a
  frase sozinha, e sozinha ela estava certa.
  **A saída não foi reordenar a lista** — seria consertar o sintoma e deixar a
  dependência de pé. A frase passa a **nomear o tipo**, nas duas implementações,
  e fica autossuficiente: é a 5.2 do contrato ("frase que sobrevive a ser citada
  fora de contexto") e a 8 ("quem decide é a estrutura, nunca a vizinhança").
  **Quem segura daqui para a frente:** a seção 14 do `teste-r1.php` (régua
  escrita à mão no próprio teste, medindo só a **primeira oração** das frases
  das DUAS implementações), `ferramentas/mutacoes-frase-nomeia-o-tipo.py` (4 de
  4 reprovadas — e a terceira **produz o mundo**, quebrando os dois lados juntos,
  então a comparação PHP × referência continua verde e só a trava nova pega), e
  a metade no ar em `conferir-kits-no-ar.py`, que passou a varrer os 5 estados
  do ERB80.
- **MUTAÇÃO TAMBÉM TEM NÚMERO DE TELA, e duas morreram caladas aqui**
  (12/09/2026). Duas mutações do `mutacoes-arvore.py` traziam o número
  **digitado** nos dois lados (`"pares_declarados": 32` → `33`). Bastou o banco
  crescer para o alvo sumir do arquivo e elas deixarem de editar coisa alguma —
  a "mutação inerte" que aquele arquivo existe para impedir, agora dentro dele.
  Agora leem o valor de hoje e somam 1. **A cicatriz do "número de tela nasce
  contado" vale para a bancada, não só para a página:** quem digita um número
  derivado assina um cheque contra o banco de amanhã.
- **O EGRESSO DIRETO E O CANAL DE BUSCA SÃO DUAS REDES DIFERENTES, e a distinção
  vale por um bloco inteiro** (12/09/2026). `curl` e `WebFetch` devolvem `000` e
  `EGRESS_BLOCKED` em `electrolux.com.br`, `loja.electrolux.com.br`,
  `cuida.electrolux.com.br`, `mi.com.br` e `wap.ind.br` — política de egresso,
  remedida em duas passadas com a ilha em 200 nas duas. **A busca alcança os
  mesmos fabricantes.** Os dois kits ficaram três dias esperando porque o
  `ESTADO.md` dizia "a rede está fechada" e ninguém tinha separado os dois canais.
  Antes de declarar coleta bloqueada nesta ilha, teste **os dois**.
- **QUANDO UM DOCUMENTO DE FAMÍLIA TRAZ DOIS NÚMEROS, O QUE VOCÊ JÁ CONHECE DIZ SE
  O OUTRO É DO SEU MODELO** (12/09/2026, e é a régua que fechou o item (e) do 3c).
  A recarga dos cinco Electrolux que declaram cobertura não é mais coleta: nenhuma
  página de modelo declara tempo de carga, e o único número publicado está num
  artigo de família ("Como faço para utilizar o meu Robô Aspirador Home-e
  Experience com Autonomous Technology") que, **na mesma frase**, declara autonomia
  de 90 minutos — número que não é o de nenhum dos cinco (100, 100, 100, 100 e
  120). A declaração vizinha desmascarou a atribuição. Sem essa conferência, o 5 h
  entraria com cara de dado de fabricante.
- ~~**UMA FONTE ESTÁ NO NÍVEL 2 E A ESCADA DIZ QUE O NÍVEL 2 NÃO EXISTE.**~~ **DECIDIDO em 11/09/2026: NÃO é nível 2. É nível 3.**
  **A regra, e ela vale para toda fonte de toda ilha desta pasta:** uma origem tem TRÊS elos — quem escreveu o documento, quem o guarda e como nós o lemos — e **o nível é o do elo MAIS FRACO**, nunca o do mais forte. O manual do ERB10/ERB11/ERB20 é escrito pela Electrolux (elo forte), mas está guardado por `manuals.plus` e chegou aqui por busca, sem leitura direta. Dois dos três elos são fracos.
  **A direção saiu da assimetria de custo (seção 10 do contrato), não do gosto:** errar para BAIXO custa uma frase mais fraca na tela ("a confirmar no manual"); errar para CIMA faz a página de metodologia declarar um rigor que a ilha não tem — e metodologia é a página cujo único produto é o rigor.
  **A medição decidiu sozinha:** as QUATRO únicas fontes de nível 2 do banco inteiro eram a mesma entrada de `manuals.plus`. Nível 2, neste banco, era inteiro custódia de terceiro — não um registro solto.
  **O que ficou mecânico, para a contradição não voltar:** (a) `validar-banco.py` passou a exigir que `origem` bata com a `origem` que a escada dá àquele `nivel` — era por aí que o defeito entrava, porque só o `nivel` era conferido; (b) nível 1 ou 2 agora exige o campo `leitura: "direta-na-fonte-primaria"` **declarado**, e silêncio nunca promove (adivinhar pelo texto do `canal_de_coleta` seria a heurística por vizinhança que a seção 8 proíbe); (c) a coluna "Temos hoje" da página **deixou de ser digitada e passou a ser contada** (`dados/casca-fatos.json`). As três foram testadas quebrando o banco de propósito e reprovam.
  **O caminho de volta ao nível 2 está escrito no registro:** reler o mesmo manual no endereço da Electrolux sobe o campo de 3 para 2 sem mudar mais nada.
