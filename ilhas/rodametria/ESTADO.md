---
ilha: rodametria
estado: viva              # `nascendo` -> `viva` em 29/10/2026 as 12h1xZ: a ilha SERVE PAGINA. Duas URLs no wp-sitemap.xml, as duas em 200, com a casca e a F2 desembarcadas na revisao 9 e os dois portoes de ar APROVADOS. Antes deste dia a ilha tinha banco e nenhum byte que um visitante visse.
prioridade: 1
piso: abaixo              # PENTE FINO 28/12/2026: a oracao `e primeira_indexacao null` E A PONTA VELHA — a linha `primeira_indexacao:` deste mesmo cabecalho traz `2026-11-11`, PREENCHIDA PELA LEITURA SEMANAL DE 09/12/2026, e o comentario dela ja escreve a consequencia (os 21 dias da 21.1 fecharam em 02/12 e o que falta para o piso e so volume). A correcao de 04/12 abaixo mexeu SO no numero de URLs e deixou esta oracao descrevendo o mundo anterior a 09/12 — que e a familia que o proprio comentario nomeia duas oracoes adiante. O resto da linha continua certo: 12 URLs contra as 40 da 21.1.
                          # 12 URLs publicadas contra as 40 da 21.1, e primeira_indexacao null. O NUMERO DESTE COMENTARIO ESTAVA VENCIDO OUTRA VEZ, em 04/12/2026: dizia 10, de 06/11, e a ilha chegou a 11 em 16/11 e a 12 em 04/12 — a mesma correcao que a oracao seguinte ja registra ter feito uma vez, pela mesma causa. Contado no wp-sitemap SERVIDO, nunca deste campo. O NUMERO DESTE COMENTARIO ESTAVA VENCIDO: dizia 5, de 30/10, e a ilha passou por 9 e chegou a 10 em 06/11 — numero velho lido como fato e o defeito que a secao 4 nomeia. O VALOR do campo nao mudou e nao e meu de mudar. Quem decide este campo e a leitura semanal (21.6), nunca a Fundacao de cabeca. A CONTA DA LEVA SAIU DAQUI em 18/11/2026 as 13h4xZ: esta oracao dizia "nesta semana saiu UMA leva, de 3 URLs" e a linha VIVA de `urls_publicadas`, no mesmo cabecalho, diz "UMA leva, de 1 URL" — dois numeros para o mesmo fato, um deles de uma semana que passou. Quem conta leva le `urls_publicadas`, que e o campo que a mede; este campo e sobre o PISO. E a mesma familia do rabo orfao que a nota de 17/11 removeu oito linhas abaixo.
urls_publicadas: 12      # SEGUE 12, E NENHUMA PAGINA NOVA — dito pela 31.1 em vez de
                         # maquiado. MAS NAO E ZERO BYTE DE TELA: em 30/12/2026 QUATRO paginas
                         # trocaram o que publicam, e o que trocou foi a DATA delas. O encanamento
                         # desta casca (rotas REST, purga de cache, cura da porta, contador de
                         # quedas) saiu do balde `compartilhado` para a fatia de nome reservado
                         # `nenhuma`, e com isso as 12 de 12 paginas sairam de 2026-12-29 para a
                         # data que tem. No HTML servido, com e sem quebra de cache: /sobre/,
                         # /privacidade/, /contato/ e /divulgacao-de-afiliados/ publicam
                         # `dateModified 2026-12-08` onde publicavam 2026-12-29 — e nenhum byte de
                         # dado nem de desenho delas havia mudado. Revisao 261, casca 1.46.1.
                         # O comentario anterior, de 29/12/2026 as 19h5xZ:
                         # O QUE ENTROU NO AR e CONSERTO DE DEFEITO MEDIDO NO AR, que a
                         # 31.1 conta, e nao pagina nem texto: a CURA DA PORTA queimava a hora da
                         # trava 2 por uma leitura que NAO era queda, e saia CALADA.
                         # MEDIDO as 19h06Z-19h22Z no contador da 14-c: episodios_vistos 20->21,
                         # leituras_no_chao 192->193, reposicoes_da_cura PARADO em 14,
                         # leituras_nao_sei 0 (logo o arquivo FOI lido: `false`, nunca `null`),
                         # reposto_depois false, cura_liberada_em_s 2657 (a hora queimada as 19h06,
                         # conferida contra o relogio: 20h06 menos 19h22 = 44 min) — e o /status SEM
                         # uma linha de cura naquele minuto, com tem_bloco_wordpress true e as 12 de
                         # 12 em 200. A PORTA NUNCA CAIU.
                         # CAUSA: o pre-filtro do gancho e o diagnostico_rotas() leem o MESMO
                         # arquivo com o MESMO regex e discordaram DENTRO DA MESMA REQUISICAO —
                         # nesta hospedagem o .htaccess da raiz e reescrito a cada requisicao
                         # (medido na clubedomosaico em 05/10/2026, e o comentario do mtime do
                         # proprio diagnostico ja o registra), entao ha uma janela em que o marcador
                         # ainda nao voltou. CUSTO: ate 60 minutos de mordaca contra a queda de
                         # VERDADE seguinte, janela que a 20.4 ja mede como INDEFINIDA sem token.
                         # CONSERTO (20.7, num lugar so): o retrato completo passa a ser lido ANTES
                         # da conta (ele JA era lido nove linhas abaixo na mesma requisicao, entao
                         # nao ha leitura nova e a porta DE PE nao encarece); a leitura desmentida
                         # sai antes do relogio SEM queimar a hora; e entra em `leituras_desmentidas`,
                         # campo proprio no /casca sem token — o argumento do `leituras_nao_sei` com
                         # as mesmas palavras: tambem e um fato, e e um fato diferente.
                         # AS 12 FORAM CONTADAS no sitemap SERVIDO desta passada, por ocorrencia de
                         # <loc> com `grep -o` e nunca por linha (o wp-sitemap.xml e INDICE e serve
                         # UM <loc>; as 12 estao no wp-sitemap-posts-page-1.xml), e as 12 de 12
                         # medidas uma a uma com quebra de cache: 12 em 200, zero 404. As tres portas
                         # da 29.2 em 200 com o content-type certo e caminho virgem em 404 na pagina
                         # da propria ilha (75.279 bytes, zero byte de HostGator).
                         # PAGINA NOVA NAO NASCEU E NAO PODIA: a fila foi relida no dado, consulta
                         # por consulta, e deu ZERO elegivel (scooter eletrica em 2027-01-16 pelo
                         # `nao_antes_de`, recoleta em 2027-01-05).
                         # A PROPORCAO DA 31.1 SOBE PARA 5 EM 10, e pela 34.3 a causa vai ao lado:
                         # fila de construcao vazia, e o que a reabriria e gesto humano.
                         # O comentario anterior segue abaixo pela 28.4:
                         # urls_publicadas: 12      # SEGUE 12, E HOUVE BYTE DE TELA — as duas coisas na mesma linha
                         # porque a 31.1 obriga. REVISAO 253 no ar, /status 253 = manifest 253,
                         # versao_sync 1.1.5, `ultimo` de 2026-12-29 16:44:19, com as 9 linhas de
                         # item da revisao corrente dizendo `ok` (9 aplicado(s) contra 9 linhas de
                         # item, 9-9=0 pela 20.10; a decima linha da janela e a da CURA DA PORTA,
                         # que nao e item, e a regua CURA_RE nao precisou intervir).
                         # O QUE MUDOU NO AR e CORRECAO DE DEFEITO MEDIDO NO AR, nao pagina nova:
                         # a F2 servia `A UNICA medicao de patinete que achamos esta em periodico
                         # que nao abre por aqui`, e a palavra UNICA virou FALSA nesta passada. A
                         # busca aberta nomeia pelo menos TRES publicadores com medicao de patinete
                         # por km — o periodico vietnamita de 28/10, os anais de Ruse (2024, Xiaomi
                         # M365 Pro) e o WEVJ (Valderrama et al., banco de rolos) — e os 21 hosts
                         # sondados hoje pela PRIMEIRA vez estao TODOS em 000 pela mesma parede. A
                         # frase servida passou a dizer que as medicoes existem no plural e que o
                         # que falta e a PORTA, nao o numero. ZERO Wh/km foi publicado e
                         # `verificado_em` da constante SEGUE em 28/10/2026, pela armadilha que o
                         # proprio campo NAO_SUBA_verificado_em_AO_REMEDIR_O_CANAL registra.
                         # PAGINA NOVA NAO NASCEU E NAO PODIA: a fila foi relida no dado, consulta
                         # por consulta, e deu ZERO elegivel (scooter eletrica em 2027-01-16 pelo
                         # `nao_antes_de`, recoleta em 2027-01-05).
                         # AS 12 FORAM CONTADAS no sitemap SERVIDO desta passada, por ocorrencia de
                         # <loc> com `grep -o` e nunca por linha (o wp-sitemap.xml e INDICE e serve
                         # UM <loc>; as 12 estao no wp-sitemap-posts-page-1.xml), e as 12 de 12
                         # medidas uma a uma com quebra de cache: 12 em 200, zero 404. As tres
                         # portas da 29.2 em 200 e caminho virgem em 404.
                         # A PROPORCAO DA 31.1 SOBE PARA 4 EM 10, e pela 34.3 a causa vai ao lado:
                         # conserto de defeito medido no ar, nao pagina nova.
                         # O comentario anterior segue abaixo pela 28.4:
                         # urls_publicadas: 12      # SEGUE 12, E A OUTRA METADE VAI NA MESMA LINHA PORQUE A 31.1
                         # OBRIGA: ZERO URL NOVA, MAS **BYTE DE TELA SIM** - revisao 252 no ar,
                         # /status 252 = manifest 252, versao_sync 1.1.5, `ultimo` de
                         # 2026-12-29 10:41:18, com as 9 linhas da revisao corrente dizendo `ok`
                         # (9 aplicado(s) contra 9 linhas de item, 9-9=0 pela 20.10).
                         # O QUE MUDOU NO AR e a RECOLETA SEMANAL das tres consultas: bicicleta
                         # de 35 para 37 linhas, com o teto caindo de R$ 13.999,00 para
                         # R$ 11.999,00 e o piso de R$ 2.269,89 para R$ 2.199,99; patinete de 51
                         # para 50 linhas, com a mediana de R$ 2.349,00 para R$ 2.399,00 e a
                         # frase da palavra da loja indo de `8 de 52` para `11 de 50` anuncios
                         # que declaram carga (faixa 60 a 150 kg nas duas); moto em 3 e 3, com a
                         # mediana de R$ 14.699,00 intacta. Divergencia de preco reconferida na
                         # loja: 90 publicados, 90 relidos, maior divergencia 0,0%.
                         # PAGINA NOVA NAO NASCEU, E A FILA FOI RELIDA NO DADO: a `scooter
                         # eletrica` abriu hoje pelo `nao_antes_de` e a SEXTA remedicao dela
                         # voltou a ZERO que entram nos dois degraus - a pagina nao nasce, e a
                         # proxima medicao esta pre-registrada para 2027-01-16.
                         # AS 12 FORAM CONTADAS no sitemap SERVIDO desta passada, por ocorrencia
                         # de <loc> com `grep -o` e nunca por linha, e as 12 de 12 medidas uma a
                         # uma com quebra de cache DEPOIS de a porta voltar: 12 em 200, zero 404.
                         # E A PORTA CAIU NO MEIO DESTA PASSADA, tres minutos depois do
                         # desembarque: entre 10:44:36Z e 11:45:23Z esta ilha serviu 404 na
                         # pagina da HostGator em 11 das 12 URLs e nas tres portas da 29.2 - so a
                         # home, servida do cache estatico, respondia 200. A conta das 12 acima
                         # NAO vale para aquela hora e vai dita aqui para ninguem ler este campo
                         # como se a ilha tivesse estado de pe o dia inteiro.
                         # A PROPORCAO DA 31.1 SOBE PARA 3 EM 10, e pela 34.3 a causa vai ao lado:
                         # entrega de dado no ar, nao pagina nova.
                         # O comentario anterior segue abaixo pela 28.4:
                         # urls_publicadas: 12      # SEGUE 12, E ZERO BYTE DE TELA — as duas coisas na mesma linha
                         #                          # porque a 31.1 obriga. NAO HOUVE DESEMBARQUE e nao havia o que
                         #                          # desembarcar: revisao 251 = manifest 251, versao_sync 1.1.5,
                         #                          # `ultimo` de 2026-12-28 19:16:51 (o cron rodou no primeiro GET
                         #                          # desta passada, 20.6). Nenhum arquivo de publicacao foi tocado.
                         #                          # As 12 foram CONTADAS no sitemap SERVIDO desta passada, por
                         #                          # ocorrencia de <loc> com `grep -o` e nunca por linha (o
                         #                          # wp-sitemap.xml e INDICE e serve UM <loc>), e as 12 de 12 medidas
                         #                          # uma a uma com quebra de cache: 12 em 200, zero 404.
                         #                          # PAGINA NOVA NAO NASCEU E NAO PODIA: a fila foi relida no dado e
                         #                          # abre AMANHA, 29/12 (nao_antes_de da scooter eletrica).
                         #                          # A SERIE DA 34.1 E **UM** — a leitura PARA na entrada das 16h16Z
                         #                          # de hoje, que entregou tela nas revisoes 250 e 251 —, entao o
                         #                          # gatilho da 34.2 NAO disparou e esta passada PROCUROU trabalho.
                         #                          # Procurou e nao achou: zero item aberto para a Fundacao desta ilha
                         #                          # em dados/despachos.md, item 1 do despacho e GESTO, recoleta
                         #                          # dentro da cadencia (4 dias de 7, cai em 31/12) e bloco 5 preso a
                         #                          # pauta.md. O QUE ESTA PASSADA ENTREGOU E CONFERENCIA, nao tela: a
                         #                          # primeira leitura independente da revisao 251 nas 12 paginas (a que
                         #                          # desembarcou conferiu fundo UMA, a da F3), com bancada 93/0,
                         #                          # conferir-no-ar.py APROVADO e conferir-produto-no-ar.py APROVADO
                         #                          # em 1.308 afirmacoes — e a 20.14 medida em 12 paginas em vez de 3,
                         #                          # com a diferenca entre o corpo com e sem quebra de cache sendo as
                         #                          # MESMAS duas linhas nas doze (a vazia e o marcador do Endurance
                         #                          # Page Cache) e mais nada.
                         #                          # A PROPORCAO DA 31.1 FICA EM 2 EM 10, e pela 34.3 a causa vai ao
                         #                          # lado: fila vazia por criterio PRE-REGISTRADO, nao escolha de
                         #                          # trabalho. O comentario anterior segue abaixo pela 28.4:
                         # urls_publicadas: 12      # SEGUE 12, E A OUTRA METADE VAI NA MESMA LINHA PORQUE A 31.1 OBRIGA:
                         #                          # ZERO URL NOVA, MAS **BYTE DE TELA SIM**. HOUVE DESEMBARQUE —
                         #                          # revisoes 250 e 251, /status 251 = manifest 251, versao_sync 1.1.5,
                         #                          # `ultimo` de 2026-12-28 16:40:09, com as 10 linhas da revisao
                         #                          # corrente dizendo `ok` (10 aplicado(s) contra 10 linhas de item,
                         #                          # 10-10=0 pela 20.10), entre elas `snippets/rodametria-f3: ok
                         #                          # (snippet #11 atualizado)`.
                         #                          # O QUE MUDOU NO AR e a frase do minimo da F3 em
                         #                          # /peso-maximo-patinete-eletrico/: ela passou a mostrar o valor
                         #                          # EXATO da conta e a direcao do arredondamento, e os CINCO casos do
                         #                          # despacho foram apertados num Chromium de verdade — 5 de 5 com o
                         #                          # numero refeito na mao a partir dos numeros da propria frase
                         #                          # (132+100 -> 256 de 255,2 e 101+100 -> 222 de 221,1, os dois que o
                         #                          # despacho nomeou). A frase velha tem ZERO ocorrencia no HTML
                         #                          # servido, medido com quebra de cache E sem ela.
                         #                          # PAGINA NOVA NAO NASCEU E NAO PODIA: a fila foi relida no dado e
                         #                          # abre AMANHA, 29/12 (nao_antes_de da scooter eletrica).
                         #                          # A SERIE DA 34.1 QUEBROU POR TRABALHO QUE CHEGOU, nao por gesto: a
                         #                          # ronda das 14h2xZ-14h5xZ deixou despacho NOVO no topo do PROMPT.md,
                         #                          # e a propria entrada de 13h16Z pre-registrou essa condicao (34.1:
                         #                          # causa diferente e fila dificil, nao trava). Esta passada PROCUROU
                         #                          # trabalho e achou.
                         #                          # As 12 foram CONTADAS no sitemap SERVIDO por ocorrencia de <loc>
                         #                          # com `grep -o` e nunca por linha (o wp-sitemap.xml e INDICE e serve
                         #                          # UM <loc>), e as 12 de 12 medidas uma a uma: 12 em 200, zero 404.
                         #                          # O comentario anterior segue abaixo pela 28.4:
                         #                          # urls_publicadas: 12      # SEGUE 12, E ZERO BYTE DE TELA — as duas coisas na mesma linha
                         #                          # porque a 31.1 obriga. As 12 foram CONTADAS no sitemap SERVIDO desta
                         #                          # passada, por ocorrencia de <loc> com `grep -o` e nunca por linha (o
                         #                          # wp-sitemap.xml e INDICE e serve UM <loc>), e as 12 de 12 medidas uma a
                         #                          # uma com quebra de cache: 12 em 200, zero 404. NAO HOUVE DESEMBARQUE:
                         #                          # revisao 249 = manifest 249, versao_sync 1.1.5, `ultimo` de
                         #                          # 2026-12-28 10:17:25 (o cron rodou na propria visita, 20.6, no segundo
                         #                          # exato do primeiro GET). Pagina nova nao nasceu e nao podia: a fila foi
                         #                          # relida no dado e abre AMANHA, 29/12 (nao_antes_de da scooter eletrica,
                         #                          # lido no campo criterio_da_proxima_remedicao).
                         #                          # O QUE ESTA PASSADA ENTREGOU E COPIA DURAVEL, nao tela: a linha de cura
                         #                          # de 2026-12-27 20:22 gravada em dados/consertos.md antes de rolar, com
                         #                          # o contador da 29.4-c e a leitura do episodio sem cura.
                         #                          # A PROPORCAO DA 31.1 SEGUE EM 3 EM 10, e pela 34.3 a causa vai ao lado:
                         #                          # fila vazia por criterio PRE-REGISTRADO, nao gesto humano. Serie 34.1 =
                         #                          # DOIS, entao o gatilho da 34.2 nao disparou e esta passada PROCUROU
                         #                          # trabalho, que e o que a 34.1 manda quando a causa e fila dificil.
                         #                          # O comentario anterior segue abaixo pela 28.4:
                         #                          # urls_publicadas: 12      # SEGUE 12, E ZERO BYTE DE TELA — as duas coisas na mesma linha
                         #                          # porque a 31.1 obriga. As 12 foram CONTADAS no sitemap SERVIDO desta
                         #                          # passada, por ocorrencia de <loc> com `grep -o` e nunca por linha, e
                         #                          # as 12 de 12 medidas uma a uma com quebra de cache: 12 em 200, zero
                         #                          # 404. CICATRIZ DE INSTRUMENTO DESTA PASSADA: `wp-sitemap.xml` e
                         #                          # INDICE e serve UM `<loc>`, o do `wp-sitemap-posts-page-1.xml` — a
                         #                          # primeira contagem deu 1 e estava certa sobre o arquivo errado. Quem
                         #                          # ler 1 como queda de 12 para 1 vai consertar defeito que nao existe.
                         #                          # NAO HOUVE DESEMBARQUE: revisao segue 249 = manifest 249,
                         #                          # versao_sync 1.1.5, `ultimo` de 2026-12-25 19:17:19 (o cron rodou na
                         #                          # propria visita, 20.6). Pagina nova nao nasceu e nao podia: a fila foi
                         #                          # relida no dado e esta vazia ate 29/12 (nao_antes_de da scooter
                         #                          # eletrica, lido no campo criterio_da_proxima_remedicao).
                         #                          # O que esta passada entregou e PORTAO, nao tela: o despacho NORMAL de
                         #                          # 24/12 fechado, e com ele a bancada inteira verde (92 portoes).
                         #                          # O comentario anterior segue abaixo pela 28.4:
                         #                          # urls_publicadas: 12      # SEGUE 12, E A CONTA VAI COM A OUTRA METADE NA MESMA LINHA PORQUE A
                         #                          # 31.1 OBRIGA: ZERO URL NOVA, MAS **BYTE DE TELA SIM**, pela primeira
                         #                          # vez em quatro passadas. As 12 foram CONTADAS no sitemap SERVIDO desta
                         #                          # passada, por ocorrencia de <loc> com `grep -o` e nunca por linha, e
                         #                          # as 12 de 12 medidas uma a uma com quebra de cache: 12 em 200, zero
                         #                          # 404. HOUVE DESEMBARQUE: revisoes 248 e 249, /status 249 = manifest
                         #                          # 249, versao_sync 1.1.5, `ultimo` de 2026-12-25 16:40:21 (o cron rodou
                         #                          # na propria visita, 20.6). O que mudou no ar e UMA FRASE em DUAS
                         #                          # ocorrencias de /veiculos/moto-eletrica/ — o cartao e a linha de
                         #                          # tabela do item 58270189618 —, e o que ela deixou de dizer era falso:
                         #                          # que o nominal "nao aparece", numa pagina que imprime 4000W ao lado de
                         #                          # 7500W Pico. A frase antiga tem ZERO ocorrencia no HTML servido.
                         #                          # Pagina nova nao nasceu e nao podia: a fila foi relida no dado e esta
                         #                          # vazia ate 29/12 (nao_antes_de da scooter eletrica, lido no campo).
                         #                          # A SERIE DA 34.1 ACABOU EM QUATRO e esta passada NAO escalou: a ronda
                         #                          # das 15h0xZ trouxe despacho com dois itens sem gesto, e pela regua da
                         #                          # propria 34.1 isso e fila dificil, nao trava.
                         #                          # O comentario anterior segue abaixo pela 28.4:
                         #                          # urls_publicadas: 12      # SEGUE 12, E ESTA PASSADA ENTREGOU ZERO URL NOVA E ZERO BYTE DE
                         #                          # TELA PELA QUARTA VEZ SEGUIDA — as duas coisas na mesma linha porque
                         #                          # a 31.1 obriga. NAO HOUVE DESEMBARQUE: a revisao segue 247 = manifest
                         #                          # 247, versao_sync 1.1.5, `ultimo` de 2026-12-25 13:16:55 (o cron rodou
                         #                          # na propria visita, 20.6), e o fecho da 247 no log traz `9
                         #                          # aplicado(s)` com 9 linhas de item e 9 `ok` — 9-9=0 pela 20.10, lidas
                         #                          # do topo da janela pela 20.8. As 12 foram CONTADAS no sitemap SERVIDO
                         #                          # desta passada, por ocorrencia de <loc> com `grep -o` e nunca por
                         #                          # linha, e as 12 de 12 medidas uma a uma com quebra de cache: 12 em 200,
                         #                          # zero 404. As tres portas da 29.2 em 200 com o content-type certo
                         #                          # (application/xml, text/plain, application/json) e caminho virgem
                         #                          # sorteado em 404, na pagina da propria ilha. conferir-no-ar.py
                         #                          # APROVADO, codigo de saida 0.
                         #                          # A CAUSA VAI AO LADO DA CONTA PELA 34.3: e TRAVA POR GESTO HUMANO,
                         #                          # SERIE QUATRO — 24/12 16h16Z, 24/12 19h16Z, 25/12 10h16Z e esta —, e
                         #                          # como o gatilho da 34.2 e "da terceira em diante", esta execucao NAO
                         #                          # PROCUROU TRABALHO dentro da ilha: fez os cinco passos e nada alem.
                         #                          # A PROPORCAO DA 31.1 SEGUE EM 2 EM 10, contra o piso de 7 em 10, e o
                         #                          # numero nao se move porque a janela andou sobre entradas iguais: a que
                         #                          # saiu (22/12 19h16Z) tambem era trava. Nas dez mais novas do
                         #                          # REGISTRO.md, esta incluida, entregaram tela 24/12 10h16Z e 24/12
                         #                          # 13h16Z; as outras OITO nao, e as OITO dizem TRAVA POR GESTO HUMANO na
                         #                          # propria entrada. Pela 34.3 isso e leitura sobre a FABRICA.
                         #                          # A FILA FOI RELIDA NO DADO (34.2 item 2) E ESTA VAZIA: das 11
                         #                          # consultas, 3 publicaveis e no ar, 2 com slug null pela 30.4, 3 com
                         #                          # SERP `tomada`, 2 `nao-medida` que a 30.8 proibe virar pagina, e 1
                         #                          # (scooter eletrica, 301 mil buscas/mes) com nao_antes_de 2026-12-29.
                         #                          # A SEGUNDA METADE DA REGUA DA 34.1 FECHOU POR SILENCIO PELA SEGUNDA
                         #                          # PASSADA SEGUIDA: zero commit de terceiro no main entre f33144e (fecho
                         #                          # das 10h28Z) e 1bfb76e (esta reserva), ~2h46m, e o MAOS-LOG.md parado
                         #                          # em 24/12 17:15Z. Hoje e 25 de dezembro: isso explica o silencio e nao
                         #                          # muda idade nenhuma.
                         #                          # SONDA (20.16): www.gov.br 000 e www.casasbahia.com.br 000, as duas
                         #                          # com a causa nomeada pelo proxy, contra rodametria.com.br 200 e
                         #                          # shopee.com.br 200 — 35o veredito igual, no egresso da nuvem do Claude
                         #                          # Code. Nenhum host novo sondado (34.2).
                         #                          # A PORTA DESTA RAIZ NAO CAIU DE NOVO: contador 17 / 65 / 0 / 12, lido
                         #                          # duas vezes e identico nas duas, e os quatro iguais aos das cinco
                         #                          # passadas anteriores, de pe ha ~53h36m (29.5(b): um ponto de serie
                         #                          # irregular, nunca tendencia).
                         #                          # A excecao da 1.2 foi reconferida e NAO dispara: as tres irmas em 200
                         #                          # na home e as 14 de 14 URLs da robometria em 200, medidas uma a uma.
                         #                          # O ACRESCIMO DESTA PASSADA E DE INSTRUMENTO, nao de fato novo: o
                         #                          # apelido `/status` NAO EXISTE nesta ilha (devolveu 404 do WordPress) e
                         #                          # o aviso ja estava escrito no REGISTRO.md desta ilha. A rota e
                         #                          # /wp-json/rodametria/v1/status. Nenhuma regua nasceu daqui (34.2).
                         #                          # Nenhuma regua, portao, mutacao, bancada nem secao nasceu (34.2).
                         #                          # O comentario anterior segue abaixo pela 28.4:
                         #                          # urls_publicadas: 12      # SEGUE 12, E ESTA PASSADA ENTREGOU ZERO URL NOVA E ZERO BYTE DE
                         #                          # TELA PELA TERCEIRA VEZ SEGUIDA — as duas coisas na mesma linha porque
                         #                          # a 31.1 obriga. NAO HOUVE DESEMBARQUE: a revisao segue 247 = manifest
                         #                          # 247, versao_sync 1.1.5, `ultimo` de 2026-12-25 10:17:13 (o cron rodou
                         #                          # na propria visita, 20.6). As 12 foram CONTADAS no sitemap SERVIDO
                         #                          # desta passada, por ocorrencia de <loc> com `grep -o` e nunca por
                         #                          # linha, e as 12 de 12 medidas uma a uma com quebra de cache: 12 em 200,
                         #                          # zero 404. As tres portas da 29.2 em 200 com o content-type certo
                         #                          # (application/xml, text/plain, application/json) e caminho virgem
                         #                          # sorteado em 404. conferir-no-ar.py APROVADO, 1.231 afirmacoes, 0 falha.
                         #                          # A CAUSA VAI AO LADO DA CONTA PELA 34.3: e TRAVA POR GESTO HUMANO,
                         #                          # SERIE TRES — 24/12 16h16Z, 24/12 19h16Z e esta —, e como o gatilho da
                         #                          # 34.2 e "da terceira em diante", esta execucao NAO PROCUROU TRABALHO
                         #                          # dentro da ilha: ela fez os cinco passos da 34.2 e nada alem.
                         #                          # O QUE A PASSADA ENTREGOU, e e um numero so: A PROPORCAO DA 31.1 ESTA
                         #                          # EM 2 EM 10, contra o piso de 7 em 10. Contada nas dez entradas mais
                         #                          # novas do REGISTRO.md, esta incluida: entregaram tela 24/12 10h16Z e
                         #                          # 24/12 13h16Z; as outras OITO nao, e as OITO dizem TRAVA POR GESTO
                         #                          # HUMANO na propria entrada. Pela 34.3 isso e leitura sobre a FABRICA.
                         #                          # A FILA FOI RELIDA NO DADO (34.2 item 2) E ESTA VAZIA: das 11
                         #                          # consultas, 3 publicaveis e no ar, 2 com slug null pela 30.4, 3 com
                         #                          # SERP `tomada`, 2 `nao-medida` que a 30.8 proibe virar pagina, e 1
                         #                          # (scooter eletrica, 301 mil buscas/mes) com nao_antes_de 2026-12-29.
                         #                          # A SEGUNDA METADE DA REGUA DA 34.1 FECHOU POR SILENCIO: zero commit de
                         #                          # terceiro no main entre 7fa480b (fecho de 24/12) e 1aff638 (esta
                         #                          # reserva), ~14h45m, e o MAOS-LOG.md parado em 24/12 17:15Z. Hoje e 25
                         #                          # de dezembro: isso explica o silencio e nao muda idade nenhuma.
                         #                          # SONDA (20.16): www.gov.br 000 e www.casasbahia.com.br 000, as duas
                         #                          # com a causa nomeada pelo proxy, contra rodametria.com.br 200 e
                         #                          # shopee.com.br 200 — 34o veredito igual. Nenhum host novo sondado,
                         #                          # porque pela 34.2 esta passada nao procura trabalho.
                         #                          # A PORTA DESTA RAIZ NAO CAIU DE NOVO: contador 17 / 65 / 0 / 12, os
                         #                          # quatro identicos aos das quatro passadas anteriores, de pe ha ~50h39m.
                         #                          # A excecao da 1.2 foi reconferida na robometria e NAO dispara: 14 de 14
                         #                          # URLs daquela ilha em 200, medidas por mim uma a uma.
                         #                          # Nenhuma regua, portao, mutacao, bancada nem secao nasceu (34.2).
                         #                          # O comentario anterior segue abaixo pela 28.4:
                         #                          # urls_publicadas: 12      # SEGUE 12, E ESTA PASSADA ENTREGOU ZERO URL NOVA E ZERO BYTE DE TELA
                         #                          # PELA SEGUNDA VEZ SEGUIDA — as duas coisas na mesma linha porque a
                         #                          # 31.1 obriga. As 12 foram CONTADAS no sitemap SERVIDO desta passada,
                         #                          # por ocorrencia de <loc> com `grep -o` e nunca por linha, e as 12 de 12
                         #                          # medidas uma a uma com quebra de cache: 12 em 200, zero 404. Na entrada
                         #                          # a revisao era 246 = manifest 246; esta passada DESEMBARCOU a 247, e o
                         #                          # que subiu e `dados/esquema-banco.json`, que tem `publicar: false` e
                         #                          # NAO desenha pixel nenhum — por isso 247 nao e byte de tela e vai dito
                         #                          # assim em vez de contado como entrega. A 247 ESTA NO AR E FOI
                         #                          # CONFERIDA: cron na propria visita as 19:40:18Z (as seis leituras
                         #                          # anteriores devolveram 246, que e a janela de 30 min da 20.9 e nao
                         #                          # defeito), fecho do log `revisao 247: 9 aplicado(s)` com 9 linhas de
                         #                          # item e 9 `ok` (20.10: 9-9=0), e `conferir-no-ar.py` rodado DE NOVO
                         #                          # depois do desembarque: APROVADO, 1.231 afirmacoes, 0 falha.
                         #                          # A CAUSA VAI AO LADO DA CONTA PELA 34.3: e TRAVA POR GESTO HUMANO,
                         #                          # SERIE DOIS — a de 16h16Z foi a primeira, e como o gatilho da 34.2 e
                         #                          # "da terceira em diante", esta execucao PROCUROU trabalho antes de
                         #                          # fechar, e o que ela achou foi o FIM DA PROCURA.
                         #                          # O QUE A PASSADA ENTREGOU: a prova de que o item 2 do despacho de 23/12
                         #                          # NAO E FECHAVEL PELA FUNDACAO DESTA NUVEM POR PORTA NENHUMA — e ela ja
                         #                          # estava escrita em `dados/esquema-banco.json` desde 29/10, 56 dias antes
                         #                          # de o item ser pedido. O nivel 4 da escada (ficha do fabricante) nasceu
                         #                          # `existe_hoje: false` com a causa "marcas DE marketplace, nao fabricantes
                         #                          # com pagina propria no Brasil ... abrir o egresso dos cinco dominios nao
                         #                          # o encheria", e o bloco de 29/10 ja tinha ACHADO E RECUSADO os mesmos
                         #                          # 120 kg para o M2 MAX, por serem de nivel 8.
                         #                          # A PORTA QUE FALTAVA FOI TENTADA (20.3) E ABRE PARA O NIVEL ERRADO: a
                         #                          # busca aberta devolve `Honey Whale Scooter H3, Hasta 55km/h, 1000W,
                         #                          # max. 120kg` (abasteo.mx) — casa com o titulo colhido do registro e
                         #                          # mesmo assim e nivel 8, que `niveis_proibidos_em_qualquer_campo` recusa
                         #                          # em campo NENHUM. Par Honeywhale fechado: M2 MAX em 29/10, H3 hoje.
                         #                          # E os 150 kg do item sao de G4 Max, H4 e C1 — nenhum dos dois registros.
                         #                          # PORTAS NOVAS MEDIDAS: `manuals.plus` (manual do fabricante, nivel 4)
                         #                          # em ENOTFOUND no WebFetch, e OITO hosts de fabricante em 000 por curl
                         #                          # pela regra 2(c) da 20.16. Sonda: 33o veredito igual.
                         #                          # A SEGUNDA METADE DA REGUA DA 34.1 NAO FECHOU POR SILENCIO: dois
                         #                          # commits de terceiro no main as 17h15Z (`e0e0499`, `2490ae7`, Bussola
                         #                          # cacadora, 20 linhas em bussola/cacados.md) — nenhum e um dos oito
                         #                          # gestos, nenhum toca esta ilha e nenhum traz fila.
                         #                          # A PORTA DESTA RAIZ NAO CAIU DE NOVO: contador 17 / 65 / 0 / 12, os
                         #                          # quatro identicos aos das tres passadas anteriores, de pe ha ~35h30m.
                         #                          # A excecao da 1.2 foi reconferida na robometria e NAO dispara: 14 de 14
                         #                          # URLs daquela ilha em 200, medidas por mim uma a uma.
                         #                          # Nenhuma regua, portao ou secao nasceu nesta passada.
                         #                          # O comentario anterior segue abaixo pela 28.4:
                         #                          # urls_publicadas: 12      # SEGUE 12, E ESTA PASSADA ENTREGOU ZERO URL NOVA E ZERO BYTE DE TELA
                         #                          # — as duas coisas ditas na mesma linha porque a 31.1 obriga. As 12
                         #                          # foram CONTADAS no sitemap SERVIDO desta passada, por ocorrencia de
                         #                          # <loc> com `grep -o` e nunca por linha, e as 12 de 12 medidas uma a uma
                         #                          # com quebra de cache: 12 em 200, zero 404. Revisao 246 = manifest 246,
                         #                          # versao_sync 1.1.5, `ultimo` de 2026-12-24 16:18:02 (o cron rodou na
                         #                          # propria visita, 20.6). `conferir-no-ar.py` APROVADO.
                         #                          # E A CAUSA VAI AO LADO DA CONTA PELA 34.3: e TRAVA POR GESTO HUMANO,
                         #                          # SERIE UM — as duas passadas anteriores de hoje entregaram, entao a
                         #                          # 34.2 nao se aplica e esta execucao procurou trabalho antes de fechar.
                         #                          # A fila foi RELIDA NO DADO e esta VAZIA: das 11 consultas, 3
                         #                          # publicaveis e no ar, 2 fechadas pela 30.4, 3 com SERP `tomada`, 2
                         #                          # `nao-medida` que a 30.8 proibe virar pagina, e 1 (scooter eletrica,
                         #                          # 301 mil buscas/mes) com nao_antes_de 2026-12-29.
                         #                          # O QUE A PASSADA ENTREGOU FOI MEDICAO, E ELA CORRIGE O PEDIDO: NENHUM
                         #                          # DOS 17 REGISTROS GUARDA A URL DE UMA FICHA — as seis fontes do banco
                         #                          # sao raiz de catalogo ou painel —, logo abrir `extra` e `casasbahia`
                         #                          # devolve catalogo para BUSCAR, nao pagina para RELER, e os 3 que
                         #                          # declaram carga a tiraram de ficha de VAREJISTA, nao de fabricante.
                         #                          # E os dois registros Honeywhale sao M2 MAX e H3, nenhum dos quatro
                         #                          # modelos (G3 Pro, H2, H2-Dual, G4 Max) que o trecho citado declara.
                         #                          # A SEGUNDA METADE DA REGUA FECHOU POR SILENCIO: zero commit de
                         #                          # terceiro no main entre 0f31184 (fecho das 14h46Z) e d3f229a (esta
                         #                          # reserva), e o MAOS-LOG.md parado na secao de 23/12 17h20 BRT.
                         #                          # A PORTA DESTA RAIZ NAO CAIU DE NOVO: contador 17 / 65 / 0 / 12, os
                         #                          # quatro identicos aos das duas passadas anteriores, de pe ha ~32h30m.
                         #                          # A excecao da 1.2 foi reconferida na robometria e NAO dispara: 14 de
                         #                          # 14 URLs daquela ilha em 200, medidas por mim uma a uma.
                         #                          # Nenhuma regua, portao ou secao nasceu nesta passada.
                         #                          # O comentario anterior segue abaixo pela 28.4:
                         #                          # urls_publicadas: 12      # SEGUE 12: esta passada entregou BYTE DE TELA e ZERO URL NOVA pela
                         #                          # SEGUNDA vez seguida, e as duas coisas sao verdade ao mesmo tempo. O
                         #                          # trabalho e texto e dado em pagina que JA EXISTE — a prestacao de
                         #                          # contas e a resposta do FAQPage de /peso-maximo-patinete-eletrico/ —,
                         #                          # e a 12.1 proibe trocar a URL de pagina posicionada. Inventar numero
                         #                          # aqui seria a cicatriz do numero de tela digitado. O piso da 21.1
                         #                          # segue pedindo 40 — faltam 28.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # urls_publicadas: 12      # SEGUE 12: esta passada entregou BYTE DE TELA e ZERO URL NOVA, e as duas
                         #                          # coisas sao verdade ao mesmo tempo. O item 1 do despacho de 23/12 troca o
                         #                          # <title> de uma pagina que JA EXISTE, e a 12.1 proibe trocar a URL de pagina
                         #                          # posicionada; o conserto da revisao 241 troca um preco da vitrine. Nenhum dos
                         #                          # dois cria pagina, e inventar numero aqui seria a cicatriz do numero de tela
                         #                          # digitado. O piso da 21.1 segue pedindo 40 — faltam 28.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # urls_publicadas: 12      # ZERO URL NOVA E ZERO BYTE DE TELA NA PASSADA DAS 19h16Z DE 23/12, e este
                         #                          # e o campo que mede leva. As 12 foram CONTADAS no sitemap SERVIDO desta passada,
                         #                          # por ocorrencia de <loc> com `grep -o` e nunca por linha, e as 12 de 12 medidas
                         #                          # uma a uma com quebra de cache: 12 em 200, zero 404. A revisao segue 237 =
                         #                          # manifest 237, versao_sync 1.1.5, `ultimo` de 2026-12-23 19:17:16 (o cron rodou
                         #                          # na propria visita, 20.6).
                         #                          # E A CAUSA VAI AO LADO DA CONTA PELA 34.3: e TRAVA POR GESTO HUMANO pela DECIMA
                         #                          # passada seguida, com a serie da 34.1 em DOZE. A fila foi RELIDA NO DADO e esta
                         #                          # VAZIA pela decima segunda vez: das 11 consultas, 3 publicaveis e no ar, 2
                         #                          # fechadas pela 30.4, 3 com SERP `tomada`, 2 `nao-medida` que a 30.8 proibe virar
                         #                          # pagina, e 1 (scooter eletrica, 301 mil buscas/mes) com nao_antes_de 2026-12-29.
                         #                          # A SEGUNDA METADE DA REGUA VOLTOU A FECHAR POR SILENCIO: zero commit de terceiro
                         #                          # no main entre d46de44 (fecho das 16h25Z) e 356b7aa (esta reserva), e o MAOS-LOG.md
                         #                          # parado na secao de 23/12 12h12 BRT, que nao e nenhum dos oito gestos.
                         #                          # O FATO NOVO E DE RASTRO, NAO DE QUEDA: O EPISODIO DA PORTA DA ROBOMETRIA DESTA
                         #                          # MANHA (comecou 06:48Z) NAO TEM UMA LINHA DE CURA NO LOG DAQUELA RAIZ — a mais nova
                         #                          # e de 2026-12-22 04:44 — enquanto o desta raiz (comecou 06:23Z) TEM a sua, de
                         #                          # 07:46, a mais nova das 15. `reposto_depois: false` ali e a semantica certa do
                         #                          # campo (robometria-casca.php:4525) e nao defeito, e o custo e do chamado: ha
                         #                          # episodio naquela raiz que o log NAO VE, e a prova em bytes so existe deste lado.
                         #                          # A PORTA DESTA RAIZ NAO CAIU DE NOVO: contador 17 / 65 / 0 / 12, os quatro
                         #                          # identicos aos de 10h2xZ, 13h2xZ e 16h2xZ, de pe ha ~11h31m. A excecao da 1.2 foi
                         #                          # reconferida nos TRES itens ALTA da robometria e NENHUM dispara: 14 de 14 URLs
                         #                          # daquela ilha em 200, medidas por mim uma a uma.
                         #                          # Nenhuma regua, portao ou secao nasceu nesta passada.
                         #                          # O comentario anterior segue abaixo pela 28.4:
                         #                          # urls_publicadas: 12      # ZERO URL NOVA E ZERO BYTE DE TELA NA PASSADA DAS 16h16Z DE 23/12, e este
                         #                          # e o campo que mede leva. As 12 foram CONTADAS no sitemap SERVIDO desta passada,
                         #                          # por ocorrencia de <loc> com `grep -o` e nunca por linha, e as 12 de 12 medidas
                         #                          # uma a uma com quebra de cache: 12 em 200, zero 404. A revisao segue 237 =
                         #                          # manifest 237, versao_sync 1.1.5, `ultimo` de 2026-12-23 16:17:17 (o cron rodou
                         #                          # na propria visita, 20.6).
                         #                          # E A CAUSA VAI AO LADO DA CONTA PELA 34.3: e TRAVA POR GESTO HUMANO pela NONA
                         #                          # passada seguida, com a serie da 34.1 em ONZE. A fila foi RELIDA NO DADO e esta
                         #                          # VAZIA pela decima primeira vez: das 11 consultas, 3 publicaveis e no ar, 2
                         #                          # fechadas pela 30.4, 3 com SERP `tomada`, 2 `nao-medida` que a 30.8 proibe virar
                         #                          # pagina, e 1 (scooter eletrica, 301 mil buscas/mes) com nao_antes_de 2026-12-29.
                         #                          # A SEGUNDA METADE DA REGUA NAO FECHOU POR SILENCIO PELA PRIMEIRA VEZ EM NOVE
                         #                          # PASSADAS: o main recebeu 26acb93 (15h11:59Z, ronda da robometria) e 0b0e720
                         #                          # (15h12:52Z), e o MAOS-LOG.md ganhou a secao de 23/12 12h12 BRT. Nenhum dos dois
                         #                          # e nenhum dos oito gestos, logo a trava e a mesma — mas a causa vai nomeada.
                         #                          # O FATO NOVO E DO CHAMADO: AS DUAS UNICAS RAIZES COM CONTADOR DE PORTA TIVERAM A
                         #                          # PORTA NO CHAO NA MESMA MANHA, A 25 MINUTOS UMA DA OUTRA — rodametria as 06h23Z
                         #                          # (17/65/0/12, reposto true) e robometria as 06h48Z (13/19/0/8, reposto FALSE).
                         #                          # Sao TRES raizes da mesma conta de cPanel com a assinatura, e ate hoje so havia
                         #                          # ocorrencias em dias diferentes. As duas em 200 neste minuto. E o que isso NAO
                         #                          # mede, pela 20.8: clubedomosaico e aquametria respondem /casca SEM contador.
                         #                          # A PORTA DESTA RAIZ NAO CAIU DE NOVO: contador identico ao de 10h2xZ e 13h2xZ nos
                         #                          # quatro campos, de pe ha ~8h33m. A excecao da 1.2 foi conferida nos TRES itens
                         #                          # ALTA que a ronda abriu na robometria e NENHUM dispara: aquela ilha esta sa no
                         #                          # encanamento e as paginas dos links mortos servem 200.
                         #                          # Nenhuma regua, portao ou secao nasceu nesta passada.
                         #                          # urls_publicadas: 12      # ZERO URL NOVA E ZERO BYTE DE TELA NA PASSADA DAS 13h16Z DE 23/12, e este
                         #                          # e o campo que mede leva. As 12 foram CONTADAS no sitemap SERVIDO desta passada,
                         #                          # por ocorrencia de <loc> com `grep -o` e nunca por linha, e as 12 de 12 medidas
                         #                          # uma a uma com quebra de cache: 12 em 200, zero 404. A revisao segue 237 =
                         #                          # manifest 237, versao_sync 1.1.5, `ultimo` de 2026-12-23 13:17:13 (o cron rodou
                         #                          # na propria visita, 20.6).
                         #                          # E A CAUSA VAI AO LADO DA CONTA PELA 34.3: e TRAVA POR GESTO HUMANO pela OITAVA
                         #                          # passada seguida, com a serie da 34.1 em DEZ. A fila foi RELIDA NO DADO e esta
                         #                          # VAZIA pela decima vez: das 11 consultas, 3 publicaveis e no ar, 2 fechadas pela
                         #                          # 30.4, 3 com SERP `tomada`, 2 `nao-medida` que a 30.8 proibe virar pagina, e 1
                         #                          # (scooter eletrica, 301 mil buscas/mes) com nao_antes_de 2026-12-29.
                         #                          # EM 2h52m NAO SE MOVEU UM GESTO: zero commit de terceiro no main, MAOS-LOG.md
                         #                          # parado em 21/12, e as sete idades identicas as das 10h16Z (mesmo dia).
                         #                          # A PORTA NAO CAIU DE NOVO: contador em 17 / 65 / 12 / 0, os quatro identicos aos
                         #                          # de 10h2xZ, e a linha de 07:46 ainda na janela do log. De pe ha ~5h34m.
                         #                          # O FATO NOVO E DA ESCALADA E SAIU DA EXCECAO DA 1.2 MEDIDA EM CINCO IRMAS: tres
                         #                          # das oito linhas sao a MESMA tela e o MESMO campo ("Dominios permitidos") — o
                         #                          # *.gov.br de 56 dias e a ohmetria e a jornadafly de 100, as duas em 000 desta
                         #                          # nuvem e as duas `nascendo`, logo sem excecao da 1.2 a disparar.
                         #                          # Nenhuma regua, portao ou secao nasceu nesta passada.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # urls_publicadas: 12      # ZERO URL NOVA E ZERO BYTE DE TELA NA PASSADA DAS 10h16Z DE 23/12, e este
                         #                          # e o campo que mede leva. As 12 foram CONTADAS no sitemap SERVIDO desta passada,
                         #                          # por ocorrencia de <loc> com `grep -o` e nunca por linha, e as 12 de 12 medidas
                         #                          # uma a uma com quebra de cache: 12 em 200, zero 404. A revisao segue 237 =
                         #                          # manifest 237, versao_sync 1.1.5, `ultimo` de 2026-12-23 10:03:12.
                         #                          # E A CAUSA VAI AO LADO DA CONTA PELA 34.3: e TRAVA POR GESTO HUMANO pela SETIMA
                         #                          # passada seguida, com a serie da 34.1 em NOVE. A fila foi RELIDA NO DADO e esta
                         #                          # VAZIA pela nona vez: das 11 consultas, 3 publicaveis e no ar, 2 fechadas pela
                         #                          # 30.4, 3 com SERP `tomada`, 2 `nao-medida` que a 30.8 proibe virar pagina, e 1
                         #                          # (scooter eletrica, 301 mil buscas/mes) com nao_antes_de 2026-12-29.
                         #                          # EM 14h48m NAO SE MOVEU UM GESTO: zero commit de terceiro no main, MAOS-LOG.md
                         #                          # parado em 21/12, e as sete idades andaram UM dia cada (as tres entradas
                         #                          # anteriores eram todas de 22/12).
                         #                          # O FATO NOVO DESTA PASSADA E DA PORTA, E O CONTADOR ANDOU PELA PRIMEIRA VEZ EM
                         #                          # CINCO LEITURAS: decima setima queda desta raiz, as 06h23Z de hoje, depois do
                         #                          # maior intervalo de pe desde 19/12 (~25h26m) — e o log so registra 1 das 6
                         #                          # leituras no chao daquele episodio. A linha de 2026-12-23 07:46 foi copiada
                         #                          # para dados/consertos.md (20.13), e a janela do log JA ROLOU por causa dela.
                         #                          # Nenhuma regua, portao ou secao nasceu nesta passada.
                         #                          # O comentario anterior segue abaixo pela 28.4:
                         #                          # urls_publicadas: 12      # ZERO URL NOVA E ZERO BYTE DE TELA NA PASSADA DAS 19h16Z DE 22/12, e este
                         #                          # e o campo que mede leva. As 12 foram CONTADAS no sitemap SERVIDO desta passada,
                         #                          # por ocorrencia de <loc> com `grep -o` e nunca por linha, e as 12 de 12 medidas
                         #                          # uma a uma com quebra de cache: 12 em 200, zero 404. A revisao segue 237 =
                         #                          # manifest 237, versao_sync 1.1.5, `ultimo` de 2026-12-22 19:17:13 (o cron rodou na
                         #                          # propria visita, 20.6).
                         #                          # E A CAUSA VAI AO LADO DA CONTA PELA 34.3: e TRAVA POR GESTO HUMANO pela SEXTA
                         #                          # passada seguida, com a serie da 34.1 em OITO. A fila foi RELIDA NO DADO e esta
                         #                          # VAZIA pela oitava vez: das 11 consultas, 3 publicaveis e no ar, 2 fechadas pela
                         #                          # 30.4, 3 com SERP `tomada`, 2 `nao-medida` que a 30.8 proibe virar pagina, e 1
                         #                          # (scooter eletrica, 301 mil buscas/mes) com nao_antes_de 2026-12-29.
                         #                          # EM OUTRAS TRES HORAS NAO SE MOVEU NADA, medido em quatro fontes: zero commit de
                         #                          # terceiro no main em 2h52m; MAOS-LOG.md parado em 21/12; as sete idades identicas
                         #                          # as de 13h16Z e 16h16Z; e o contador da porta em 16/11/59 pela QUARTA leitura
                         #                          # seguida, episodio ainda de 04:57Z — a porta de pe ha >=14h20m, o intervalo mais
                         #                          # longo desde 19/12 e o terceiro ponto seguido a alonga-lo. Isso NAO e conserto nem
                         #                          # tendencia: e um ponto da mesma serie de evento irregular (29.5(b)). Nenhuma
                         #                          # previsao e escrita aqui.
                         #                          # O FATO NOVO DESTA PASSADA NAO ESTA NA ILHA: esta na CONTA que a escalada publica.
                         #                          # O "9 de prioridade ALTA" NAO inclui os 2 itens ALTA da aquametria citados no
                         #                          # mesmo paragrafo — sao DOIS registros de despacho e nao um (dados/despachos.md e
                         #                          # o PROMPT.md de cada irma, pela 19.2). Consertado no proprio despacho (34.2 item
                         #                          # 3). Nenhuma regua, portao ou secao nasceu nesta passada.
                         #                          # A JANELA DO LOG SEGUE CORTANDO O GRUPO DA REVISAO 237: o fecho declara 9
                         #                          # aplicado(s) e so 5 linhas de item cabem na vista, as 5 dizendo `ok`. Pela 20.10 a
                         #                          # conta fica ABERTA e vai DITA, em vez de virar veredito.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # urls_publicadas: 12      # ZERO URL NOVA E ZERO BYTE DE TELA NA PASSADA DAS 16h16Z DE 22/12, e este
                         #                          # e o campo que mede leva. As 12 foram CONTADAS no sitemap SERVIDO desta
                         #                          # passada, por ocorrencia de <loc> com `grep -o` e nunca por linha, e as
                         #                          # 12 de 12 medidas uma a uma com quebra de cache: 12 em 200, zero 404.
                         #                          # A revisao segue 237 = manifest 237, versao_sync 1.1.5, `ultimo` de
                         #                          # 2026-12-22 16:15:32 (o cron rodou na propria visita, 20.6).
                         #                          # E A CAUSA VAI AO LADO DA CONTA PELA 34.3: e TRAVA POR GESTO HUMANO pela
                         #                          # QUINTA passada seguida, com a serie da 34.1 em SETE. A fila foi RELIDA NO
                         #                          # DADO e esta VAZIA pela setima vez: das 11 consultas, 3 publicaveis e no
                         #                          # ar, 2 fechadas pela 30.4, 3 com SERP `tomada`, 2 `nao-medida` que a 30.8
                         #                          # proibe virar pagina, e 1 (scooter eletrica, 301 mil buscas/mes) com
                         #                          # nao_antes_de 2026-12-29.
                         #                          # EM TRES HORAS NAO SE MOVEU NADA, E ISSO ESTA MEDIDO EM QUATRO FONTES:
                         #                          # zero commit de terceiro no main em 2h48m; MAOS-LOG.md parado em 21/12; as
                         #                          # sete idades identicas as de 13h16Z; e o contador da porta em 16/11/59
                         #                          # pela TERCEIRA leitura seguida, episodio ainda de 04:57Z — a porta de pe
                         #                          # ha >=11h19m, o intervalo mais longo desde 19/12. Isso NAO e conserto nem
                         #                          # tendencia: e um ponto da mesma serie de evento irregular (29.5(b)), e a
                         #                          # entrada de 21/12 19h17Z e o aviso — ela escreveu `de pe ha ~34 h` e a
                         #                          # porta caiu 34 minutos depois. Nenhuma previsao e escrita aqui.
                         #                          # A JANELA DO LOG CORTOU O GRUPO DA REVISAO 237: o fecho declara 9
                         #                          # aplicado(s) e so 5 linhas de item cabem na vista, as 5 dizendo `ok`.
                         #                          # Pela 20.10 a conta fica ABERTA e vai DITA, em vez de virar veredito.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # urls_publicadas: 12      # ZERO URL NOVA E ZERO BYTE DE TELA NA PASSADA DAS 19h22Z DE 21/12, e este
                         #                          # e o campo que mede leva. As 12 foram CONTADAS no sitemap SERVIDO desta
                         #                          # passada, por <loc>, uma a uma, e nunca herdadas deste campo. A revisao
                         #                          # segue 237 = manifest 237, versao_sync 1.1.5, `ultimo` de 2026-12-21
                         #                          # 19:17:29 (o cron rodou na propria visita, 20.6), e as 9 linhas de item da
                         #                          # revisao 237 dizem `ok` — zero item sem `ok` pela 20.4/20.10.
                         #                          # E A CAUSA VAI AO LADO DA CONTA PELA 34.3: e TRAVA POR GESTO HUMANO pela
                         #                          # SEGUNDA passada seguida, com a serie da 34.1 em QUATRO — as quatro de
                         #                          # hoje — e nenhum gesto novo entre o fecho das 16h22Z e esta reserva. A fila
                         #                          # foi RELIDA NO DADO desta passada e esta VAZIA pela quarta vez hoje: das 11
                         #                          # consultas, 3 publicaveis e no ar, 2 fechadas pela 30.4, 3 com SERP `tomada`
                         #                          # e fecha_a_consulta, 2 `nao-medida` que a 30.8 proibe virar pagina, e 1
                         #                          # (scooter eletrica, 301 mil buscas/mes) com nao_antes_de 2026-12-29.
                         #                          # A UNICA COISA QUE ANDOU EM TRES HORAS FOI O RELOGIO: o contador da porta
                         #                          # esta identico numero por numero (episodios_vistos 10, reposicoes_da_cura
                         #                          # 8, leituras_no_chao 40) e a porta desta raiz passou de ~31 h para ~34 h de
                         #                          # pe. Isso e a cura funcionando, NAO o problema resolvido — a causa e do
                         #                          # hospedeiro e o proximo passo e o CHAMADO, de 77 dias e agora de TRES
                         #                          # raizes. Nenhuma das quatro medicoes desta passada e fato novo, e isso vai
                         #                          # DITO em vez de apresentado como entrega (31.1).
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # urls_publicadas: 12      # ZERO URL NOVA E ZERO BYTE DE TELA NA PASSADA DAS 16h16Z DE 21/12, e este
                         #                          # e o campo que mede leva. As 12 foram CONTADAS no sitemap SERVIDO desta
                         #                          # passada, por <loc>, uma a uma, e nunca herdadas deste campo. A revisao segue
                         #                          # 237 = manifest 237, versao_sync 1.1.5, `ultimo` de 2026-12-21 16:17:22 (o
                         #                          # cron rodou na propria visita, 20.6), e as 9 linhas de item da revisao 237
                         #                          # dizem `ok` — zero item sem `ok` pela 20.4/20.10.
                         #                          # E A CAUSA VAI AO LADO DA CONTA PELA 34.3, e desta vez ela nao e "achou um
                         #                          # defeito": e TRAVA, com o gatilho da 34.2 cumprido na terceira passada
                         #                          # seguida pela mesma causa. A fila foi RELIDA NO DADO desta passada e esta
                         #                          # VAZIA: das 11 consultas, 3 publicaveis e no ar, 2 fechadas pela 30.4, 3 com
                         #                          # SERP `tomada` e fecha_a_consulta, 2 `nao-medida` que a 30.8 proibe virar
                         #                          # pagina, e 1 (scooter eletrica, 301 mil buscas/mes) com nao_antes_de
                         #                          # 2026-12-29. As tres linhas que andam sozinhas sao DATAS e nao gestos, e
                         #                          # agora estao perto: 23/12 (leitura semanal, 2 dias), 24/12 (recoleta, 3) e
                         #                          # 29/12 (scooter, 8). Antecipar qualquer uma e dobrar o criterio para caber
                         #                          # na passada vazia, que e o que a 1.2-b.4 e a 30.9 proibem.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # urls_publicadas: 12      # ZERO URL NOVA E ZERO BYTE DE TELA NA PASSADA DAS 13h16Z DE 21/12, e este
                         #                          # e o campo que mede leva. As 12 foram CONTADAS no sitemap SERVIDO desta
                         #                          # passada, por <loc>, uma a uma em 200, e nunca herdadas deste campo. A
                         #                          # revisao segue 237 e nenhum arquivo de visitante mudou.
                         #                          # E A CAUSA VAI AO LADO DA CONTA PELA 34.3 — mas ela nao e a mesma da
                         #                          # passada das 10h16Z, e a diferenca importa: la a passada fechou SEM ACHAR
                         #                          # NADA; aqui ela achou um DEFEITO VIVO que nenhum arquivo do repositorio
                         #                          # registrava. A PORTA DESTA RAIZ CAIU SETE VEZES EM ~70 HORAS, COM A
                         #                          # FABRICA PARADA: contador da 29.4-c lido DUAS vezes no ar,
                         #                          # `episodios_vistos` 3 -> 10 e `reposicoes_da_cura` 3 -> 8 desde o
                         #                          # PAINEL.md de 18/12, que segue dizendo em tempo presente NENHUMA QUEDA
                         #                          # NOVA EM NENHUMA DAS RAIZES. As cinco linhas de cura de 19-20/12 estavam
                         #                          # em ZERO arquivo e foram copiadas pela 20.13 antes que a janela CHEIA de
                         #                          # 15 linhas as apagasse no proximo desembarque. Pela 29.4 a causa e do
                         #                          # hospedeiro e o proximo passo e o CHAMADO, que e gesto do Raphael — entao
                         #                          # a passada nao tinha como virar tela, e isso vai dito em vez de maquiado.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # urls_publicadas: 12      # ZERO URL NOVA E ZERO BYTE DE TELA NA PASSADA DAS 10h16Z DE 21/12, e este
                         #                          # e o campo que mede leva. As 12 foram CONTADAS no sitemap SERVIDO desta
                         #                          # passada, por <loc>, e nunca herdadas deste campo. A revisao segue 237 e
                         #                          # nenhum arquivo de visitante mudou: o que esta passada escreveu e o despacho
                         #                          # ALTA unico (34.5), este cabecalho e o REGISTRO.md.
                         #                          # E A CAUSA VAI AO LADO DA CONTA PELA 34.3, porque sem ela a 31.6 acusa quem
                         #                          # nao podia fazer nada: a fila de construcao esta VAZIA, relida no dado desta
                         #                          # passada (40 arquivos de `dados/` por campo `publicar` e as 11 consultas
                         #                          # cruzadas com o sitemap servido), e as tres linhas que andam sozinhas sao
                         #                          # DATAS e nao gestos — 23/12 (leitura semanal, que abre as propostas 1 e 2 da
                         #                          # 12.1), 24/12 (recoleta, teto de 7 dias sobre a colheita de 17/12) e 29/12
                         #                          # (`scooter eletrica`, `nao_antes_de` pre-registrado pela 30.9). Antecipar
                         #                          # qualquer uma delas e dobrar o criterio para caber na passada vazia.
                         #                          # O texto anterior, do fecho das 19h34Z de 18/12, segue abaixo pela 28.4:
                         #                          # urls_publicadas: 12      # ZERO URL NOVA E ZERO BYTE DE TELA NA PASSADA DAS 19h16Z DE 18/12, e este
                         #                          # e o campo que mede leva. As 12 foram CONTADAS no sitemap SERVIDO desta
                         #                          # passada, por <loc>, e nunca herdadas deste campo — e nesta passada elas
                         #                          # foram contadas DUAS vezes, porque o portao novo le as mesmas 12 no host
                         #                          # alternativo. O que mudou foi um PORTAO DE BANCADA, nao uma pagina: a
                         #                          # revisao segue 237 e `ferramentas/` nao e item do manifest, entao nao
                         #                          # houve desembarque. A PASSADA NAO FOI VAZIA E NAO FOI TRAVA HUMANA: ela
                         #                          # fechou o despacho NORMAL aberto as 16h2xZ de hoje, e pela 18.5 isso vem
                         #                          # antes de construcao. A causa vai ao lado da conta pela 34.3.
                         #                          # O texto anterior, do fecho das 16h47Z de 18/12, segue abaixo pela 28.4:
                         #                          # ZERO URL NOVA E ZERO BYTE DE TELA NA PASSADA DAS 16h16Z DE 18/12, e este
                         #                          # e o campo que mede leva. As 12 foram CONTADAS no sitemap SERVIDO desta
                         #                          # passada, por <loc>, e nunca herdadas deste campo. A revisao andou de 236
                         #                          # para 237 e os 9 itens dela deram `ok`, mas o que mudou foi ESCRITURACAO
                         #                          # do banco: o campo `vereditos_perdidos_na_recoleta`, que NENHUMA pagina
                         #                          # imprime — e por isso `gerar-datas-de-codigo.py` respondeu "ja estava em
                         #                          # dia", que e o certo: datar pagina por causa dele seria frescor falso.
                         #                          # A PASSADA NAO FOI VAZIA E NAO FOI TRAVA HUMANA: ela fechou o despacho
                         #                          # ALTA da ronda de hoje inteiro (18.2), e pela 18.5 isso vem antes de
                         #                          # construcao. A causa vai ao lado da conta pela 34.3.
                         #                          # O texto anterior, do fecho das 13h52Z de 18/12, segue abaixo pela 28.4:
                         #                          # ZERO URL NOVA E SEIS PAGINAS MUDADAS NO AR NA PASSADA DAS 13h16Z DE
                         #                          # 18/12. As 12 foram CONTADAS no sitemap SERVIDO desta passada, por <loc>
                         #                          # (`wp-sitemap.xml` -> `wp-sitemap-posts-page-1.xml`, 12 linhas), e nunca
                         #                          # herdadas deste campo. Nenhuma URL nasceu; o que mudou foi O LINK DE
                         #                          # COMPRA de SEIS paginas — a home (F1), as duas outras ferramentas e as
                         #                          # TRES paginas de produto —, cada uma passando a servir um encurtamento
                         #                          # que diz de qual tela a venda veio. E isso e byte que um visitante
                         #                          # clica, que e o que a 31.1 mede.
                         #                          # O texto anterior, do fecho das 10h55Z de 18/12, segue abaixo pela 28.4:
                         #                          # ZERO URL NOVA E TRES PAGINAS MUDADAS NO AR NA PASSADA DAS 10h16Z DE
                         #                          # 17/12 — E A SERIE DE DEZESSEIS FECHOS EM "TRAVADA POR GESTO HUMANO"
                         #                          # TERMINOU AQUI. Nenhuma URL nasceu (seguem 12, CONTADAS no sitemap
                         #                          # SERVIDO por <loc> nesta passada, nunca herdadas deste campo), mas a
                         #                          # revisao andou de 220 para 223 e as TRES paginas de familia trocaram
                         #                          # a ancora de miolo que aponta para a F3 — o que um visitante le muda,
                         #                          # e e isso que a 31.1 mede.
                         #                          # O QUE QUEBROU A SERIE NAO FOI UM GESTO DO RAPHAEL: foi a leitura
                         #                          # semanal de 16/12 as 20h05Z, que escreveu TRES propostas de aceleracao
                         #                          # no PROMPT.md. A fila foi relida NO DADO, como a 34.2 item 2 manda, e
                         #                          # pela primeira vez em dezesseis passadas ela NAO estava vazia: a
                         #                          # consulta `patinete eletrico suporta quantos kg` em posicao 11,0 e a
                         #                          # PRIMEIRA linha de banda 11-20 da historia desta ilha, e a 12.1 manda
                         #                          # prioriza-la antes de qualquer outra linha. Nenhum dos nove gestos
                         #                          # humanos foi feito; o que mudou e que existe trabalho que nao depende
                         #                          # deles.
                         #                          # O texto anterior, do fecho das 19h17Z de 16/12, segue abaixo pela 28.4:
                         #                          # ZERO LEVA NA PASSADA DAS 16h17Z DE 16/12 (a TERCEIRA de hoje), e este e o
                         #                          # campo que mede leva: nenhuma URL nasceu, nenhuma revisao entrou (o manifest
                         #                          # segue em 220), zero byte de visitante. As 12 foram CONTADAS no sitemap
                         #                          # SERVIDO nesta passada, por <loc>, e nao herdadas deste campo. O texto
                         #                          # anterior, do fecho das 13h16Z, segue abaixo pela 28.4:
                         #                          # ZERO LEVA NA PASSADA DAS 13h16Z DE 16/12, e este e o
                         #                          # campo que mede leva: nenhuma URL nasceu, nenhuma revisao entrou (o manifest
                         #                          # segue em 220, igual ao fecho de 11/12), zero byte de visitante. E ISSO NAO E
                         #                          # FILA PERDIDA: a passada fechou pela 34.2 em "travada por gesto humano",
                         #                          # DECIMA QUARTA seguida sem um byte de tela, a SEGUNDA de hoje.
                         #                          # O que ela entregou foi o que a 34.2 autoriza e nada alem: a rede da 20.2
                         #                          # (3x 200 no apex, 3x 301 no www), a sonda da 20.16 em tres classes, a
                         #                          # releitura da fila NO DADO (vazia) e o item 3 — UM despacho ALTA atualizado.
                         #                          # ZERO portao, ZERO regua, ZERO mutacao, ZERO bancada e ZERO secao de contrato
                         #                          # nasceram nesta passada.
                         #                          # O NUMERO NOVO E O PRIMEIRO DESDE 11/12 QUE NAO SAIU DO RELOGIO, e custou dois
                         #                          # curl: a classe de parede reaberta em 07/12 foi sondada contra as ORIGENS QUE
                         #                          # ESTA ILHA DECLARA em fontes/fontes.json, e nao contra "um woff2 qualquer" —
                         #                          # alfa-slab-one-400 voltou com 19.052 bytes e barlow-400 com 22.196, os MESMOS
                         #                          # numeros do manifesto, com sha256 CONFERIDO E BATENDO nos dois. Isso responde
                         #                          # pelo lado da rede metade da pergunta do vigia da 20.17: o CDN ainda serve
                         #                          # exatamente a revisao guardada em 07/12. E a errata que vem junto: o 21.564
                         #                          # que as TRES entradas anteriores carregaram nao e nenhum dos cinco arquivos
                         #                          # declarados (19.052, 22.196, 22.772, 23.244, 21.832) — era byte sem
                         #                          # procedencia, e a 23.4 a proibe.
                         #                          # E o silencio cresceu outras tres horas sem ninguem tocar em nada: 44h04m sem
                         #                          # commit de terceiro (eram 41h03m) e 46h13m sem ronda em ilha nenhuma (eram
                         #                          # 43h22m), com a ilha em foco ha 117h15m sem ronda.
                         #                          # O comentario anterior, do fecho de 16/12 10h2xZ: ZERO LEVA NA PASSADA DAS 10h16Z DE 16/12, e este e o
                         #                          # campo que mede leva: nenhuma URL nasceu, nenhuma revisao
                         #                          # entrou (o manifest segue em 220, igual ao fecho de 11/12),
                         #                          # zero byte de visitante. E ISSO NAO E FILA PERDIDA: a passada
                         #                          # fechou pela 34.2 em "travada por gesto humano", DECIMA
                         #                          # TERCEIRA seguida sem um byte de tela, a PRIMEIRA de hoje.
                         #                          # O que ela entregou foi o que a 34.2 autoriza e nada alem: a
                         #                          # rede da 20.2 (3x 200), a sonda da 20.16 em tres classes
                         #                          # (DECIMO TERCEIRO veredito igual das duas fechadas; a reaberta
                         #                          # em 07/12 SEGUE ABERTA, hoje com 200 nas DUAS linhas e 21.564
                         #                          # bytes de woff2), a releitura da fila NO DADO (vazia, as 11
                         #                          # consultas lidas campo por campo) e o item 3 — UM despacho
                         #                          # ALTA atualizado.
                         #                          # ZERO portao, ZERO regua, ZERO mutacao, ZERO bancada e ZERO
                         #                          # secao de contrato nasceram nesta passada.
                         #                          # O NUMERO NOVO E O QUE A NOITE FEZ SOZINHA: a serie ABRIU O
                         #                          # QUARTO dia de fabrica (11/12, 14/12 e 15/12 inteiros mais a
                         #                          # primeira de hoje) e as DUAS medidas de silencio cresceram SEM
                         #                          # nenhum gesto e sem medicao nova — 41h03m sem commit de
                         #                          # terceiro (eram 26h01m) e 43h22m sem ronda em ilha nenhuma
                         #                          # (eram 28h20m), com a ilha em foco ha 114h13m sem ronda.
                         #                          # E a janela de "mesma causa" esta VAZIA pela QUINTA vez e e a
                         #                          # PRIMEIRA que atravessa a noite entre dois dias de fabrica:
                         #                          # 14h55m entre o fecho de ontem (e35997d) e a reserva de hoje
                         #                          # (2d60a80), so com a minha propria reserva dentro.
                         #                          # O comentario anterior, do fecho de 15/12 19h2xZ: ZERO LEVA NA PASSADA DAS 19h16Z DE 15/12, e este e o
                         #                          # campo que mede leva: nenhuma URL nasceu, nenhuma revisao
                         #                          # entrou (o manifest segue em 220, igual ao fecho de 11/12),
                         #                          # zero byte de visitante. E ISSO NAO E FILA PERDIDA: a passada
                         #                          # fechou pela 34.2 em "travada por gesto humano", DECIMA
                         #                          # SEGUNDA seguida sem um byte de tela, a QUARTA de hoje.
                         #                          # O que ela entregou foi o que a 34.2 autoriza e nada alem: a
                         #                          # rede da 20.2 (3x 200), a sonda da 20.16 em tres classes
                         #                          # (DECIMO SEGUNDO veredito igual das duas fechadas; a reaberta
                         #                          # em 07/12 SEGUE ABERTA, hoje com 21.564 BYTES de woff2 e nao
                         #                          # so com o host atendendo), a releitura da fila NO DADO
                         #                          # (vazia, as 11 consultas lidas campo por campo) e o item 3 —
                         #                          # UM despacho ALTA atualizado.
                         #                          # ZERO portao, ZERO regua, ZERO mutacao, ZERO bancada e ZERO
                         #                          # secao de contrato nasceram nesta passada.
                         #                          # O NUMERO NOVO E A FORMA DA SERIE, e ele nao custou medicao
                         #                          # nova: COM DOZE, ELA COBRE TRES DIAS DE FABRICA INTEIROS —
                         #                          # as quatro execucoes de 11/12, as quatro de 14/12 e as quatro
                         #                          # de 15/12. 12 DE 12 DISPAROS, ZERO BYTE DE TELA.
                         #                          # E o silencio do Arquipelago passou de UM DIA em duas medidas
                         #                          # independentes: 26h01m sem commit de terceiro (a primeira vez
                         #                          # que passa de 24h) e 28h20m sem ronda em ilha nenhuma.
                         #                          # A PROPORCAO DA 31.1 SEGUE EM `0 EM 10` (piso 7 em 10) e nao
                         #                          # se move mais por aritmetica: com a serie em doze, a janela
                         #                          # das dez cabe inteira dentro dela. Pela 34.3 a causa vai ao
                         #                          # lado: das DEZ sem tela, as DEZ sao trava humana.
                         #                          # O comentario anterior, da passada das 16h16Z de 15/12:
                         #                          # campo que mede leva: nenhuma URL nasceu, nenhuma revisao
                         #                          # entrou (o manifest segue em 220, igual ao fecho de 11/12),
                         #                          # zero byte de visitante. E ISSO NAO E FILA PERDIDA: a passada
                         #                          # fechou pela 34.2 em "travada por gesto humano", DECIMA
                         #                          # PRIMEIRA seguida sem um byte de tela, a terceira de hoje.
                         #                          # O que ela entregou foi o que a 34.2 autoriza e nada alem: a
                         #                          # rede da 20.2 (3x 200), a sonda da 20.16 em tres classes
                         #                          # (DECIMO PRIMEIRO veredito igual das duas fechadas; a
                         #                          # reaberta em 07/12 SEGUE ABERTA), a releitura da fila NO DADO
                         #                          # (vazia) e o item 3 — UM despacho ALTA atualizado.
                         #                          # ZERO portao, ZERO regua, ZERO mutacao, ZERO bancada e ZERO
                         #                          # secao de contrato nasceram nesta passada.
                         #                          # A PROPORCAO DA 31.1 CHEGOU A `0 EM 10` (piso 7 em 10), o
                         #                          # pior desta ilha, e ja era zero as 13h16Z — a entrada daquela
                         #                          # passada diz `1 em 10` e nomeia como "saiu da janela" uma
                         #                          # entrada que estava dentro. Pela 34.3 a causa vai ao lado:
                         #                          # das DEZ sem tela, as DEZ sao trava humana.
                         #                          # O comentario anterior, da passada das 13h16Z de 15/12:
                         #                          # ZERO LEVA NA PASSADA DAS 10h16Z DE 15/12, e este e o
                         #                          # campo que mede leva: nenhuma URL nasceu, nenhuma revisao
                         #                          # entrou (o manifest segue em 220, igual ao fecho de 11/12),
                         #                          # zero byte de visitante. E ISSO NAO E FILA PERDIDA: a passada
                         #                          # fechou pela 34.2 em "travada por gesto humano", NONA seguida
                         #                          # sem um byte de tela.
                         #                          # O que ela entregou foi o que a 34.2 autoriza e nada alem: a
                         #                          # rede da 20.2 (3x 200), a sonda da 20.16 (NONO veredito igual),
                         #                          # a releitura da fila NO DADO (vazia, as 11 consultas lidas do
                         #                          # arquivo uma por uma) e o item 3 — UM despacho ALTA atualizado.
                         #                          # ZERO portao, ZERO regua, ZERO mutacao, ZERO bancada e ZERO
                         #                          # secao de contrato nasceram nesta passada.
                         #                          # A PROPORCAO DA 31.1 SEGUE EM 1 EM 10 (piso 7 em 10), pela
                         #                          # TERCEIRA passada seguida, e pela 34.3 ela vai com a causa ao
                         #                          # lado: das NOVE sem tela da janela, as NOVE sao trava humana.
                         #                          # O NUMERO NOVO DESTA PASSADA E UM SILENCIO: entre o fecho de
                         #                          # ontem e a reserva de hoje o `main` recebeu ZERO commit de
                         #                          # terceiro, 14h53m, o PRIMEIRO da serie com a janela vazia.
                         #                          # O comentario anterior, da passada das 19h16Z de 14/12:
                         #                          # campo que mede leva: nenhuma URL nasceu, nenhuma revisao
                         #                          # entrou (o manifest segue em 220, igual ao fecho de 11/12),
                         #                          # zero byte de visitante. E ISSO NAO E FILA PERDIDA: a passada
                         #                          # fechou pela 34.2 em "travada por gesto humano", OITAVA seguida
                         #                          # sem um byte de tela e a QUARTA de hoje.
                         #                          # O que ela entregou foi o que a 34.2 autoriza e nada alem: a
                         #                          # rede da 20.2 (3x 200), a sonda da 20.16 (OITAVO veredito igual),
                         #                          # a releitura da fila NO DADO (vazia, as 11 consultas lidas do
                         #                          # arquivo uma por uma) e o item 3 — UM despacho ALTA atualizado.
                         #                          # ZERO portao, ZERO regua, ZERO mutacao, ZERO bancada e ZERO
                         #                          # secao de contrato nasceram nesta passada.
                         #                          # A PROPORCAO DA 31.1 CAIU PARA 1 EM 10 (piso 7 em 10), o pior
                         #                          # numero que esta ilha ja registrou, e pela 34.3 ela vai com a
                         #                          # causa ao lado: das NOVE sem tela da janela, OITO sao trava humana.
                         #                          # O NUMERO NOVO DESTA PASSADA NAO E DE ILHA NENHUMA: e da BUSSOLA.
                         #                          # O disparo dela de hoje as 17h14Z descartou os 13 nichos, todos
                         #                          # por volume, e com isso bussola/cacados.md chega a 331 descartes
                         #                          # desde 21/10 contra UMA aprovacao, que e esta ilha —
                         #                          # bussola/oportunidades/ tem um arquivo so. NAO HA SEXTA ILHA A
                         #                          # CAMINHO, e isso poe preco na saida (b) da 34.4 pelo lado de fora:
                         #                          # trocar o foco e escolher entre as CINCO que existem.
                         #                          # O comentario anterior, da passada das 16h16Z de 14/12:
                         #                          # ZERO LEVA NA PASSADA DAS 13h16Z DE 14/12, e este e o
                         #                          # campo que mede leva: nenhuma URL nasceu, nenhuma revisao
                         #                          # entrou (o manifest segue em 220, igual ao fecho de 11/12),
                         #                          # zero byte de visitante. E ISSO NAO E FILA PERDIDA: a passada
                         #                          # fechou pela 34.2 em "travada por gesto humano", SEXTA seguida
                         #                          # sem um byte de tela e a SEGUNDA de hoje — e a janela de "mesma
                         #                          # causa" e a mais CURTA que esta serie ja teve: entre o fecho
                         #                          # das 10h22Z e esta reserva o `main` recebeu ZERO commit alem
                         #                          # do proprio fecho (`3795360`) e desta reserva (`f3f6ee5`).
                         #                          # O que ela entregou foi o que a 34.2 autoriza e nada alem: a
                         #                          # rede da 20.2 (3x 200), a sonda da 20.16 (mesmo veredito), a
                         #                          # releitura da fila NO DADO (vazia, as 11 consultas lidas do
                         #                          # arquivo uma por uma) e o item 3 — UM despacho ALTA atualizado.
                         #                          # ZERO portao, ZERO regua, ZERO mutacao, ZERO bancada e ZERO
                         #                          # secao de contrato nasceram nesta passada.
                         #                          # A PROPORCAO DA 31.1 CAIU PARA 3 EM 10 (piso 7 em 10), e pela
                         #                          # 34.3 ela vai com a causa ao lado: das SETE sem tela da janela,
                         #                          # SEIS sao trava humana.
                         #                          # O UNICO NUMERO NOVO DESTA PASSADA e a contagem de
                         #                          # `dados/despachos.md`: 61 abertos e 9 ALTA, contados por
                         #                          # cabecalho ### nao riscado dentro de ## ABERTOS. A entrada das
                         #                          # 10h2xZ de hoje diz 62 e 10 — os dois envelheceram na propria
                         #                          # fusao que aquela passada fez, no mesmo commit (20.7).
                         #                          # O comentario anterior, da passada das 10h16Z de 14/12:
                         #                          # ZERO LEVA NA PASSADA DAS 10h16Z DE 14/12, e este e o campo
                         #                          # que mede leva: nenhuma URL nasceu, nenhuma revisao
                         #                          # entrou (o manifest segue em 220, igual ao fecho de
                         #                          # 11/12), zero byte de visitante. E ISSO NAO E FILA
                         #                          # PERDIDA: a passada fechou pela 34.2 em "travada por
                         #                          # gesto humano", QUINTA seguida sem um byte de tela e a
                         #                          # PRIMEIRA que nao e do mesmo dia das outras — tres dias
                         #                          # de calendario sem passada da Fundacao aqui.
                         #                          # O que ela entregou foi o que a 34.2 autoriza e nada
                         #                          # alem: a conferencia de rede da 20.2, a sonda da 20.16,
                         #                          # a releitura da fila NO DADO (vazia, as 11 consultas
                         #                          # lidas do arquivo uma por uma) e o item 3 — UM despacho
                         #                          # ALTA, que exigiu FUNDIR OS DOIS que o Pente Fino de
                         #                          # hoje mediu abertos ao mesmo tempo com a contagem da
                         #                          # 34.1, e que ele deixou nominalmente para "a proxima
                         #                          # Fundacao que reservar a ilha". ZERO portao, ZERO
                         #                          # regua, ZERO mutacao, ZERO bancada e ZERO secao de
                         #                          # contrato nasceram nesta passada.
                         #                          # A PROPORCAO DA 31.1 CAIU PARA 4 EM 10 (piso 7 em 10),
                         #                          # e pela 34.3 ela vai com a causa ao lado: das seis sem
                         #                          # tela da janela, CINCO sao trava humana.
                         #                          # O comentario anterior, da passada das 19h16Z de 11/12:
                         #                          # ZERO LEVA NA PASSADA DAS 19h16Z DE 11/12, e este e o campo
                         #                          # que mede leva: nenhuma URL nasceu, nenhuma revisao
                         #                          # entrou, zero byte de visitante. E ISSO NAO E FILA
                         #                          # PERDIDA: a passada fechou pela 34.2 em "travada por
                         #                          # gesto humano", QUARTA seguida sem um byte de tela, as
                         #                          # quatro de hoje. O que ela entregou foi o que a 34.2
                         #                          # autoriza e nada alem: a conferencia de rede da 20.2, a
                         #                          # sonda da 20.16, a releitura da fila NO DADO (vazia — o
                         #                          # unico bloco de construcao que sobra e o 5, que depende
                         #                          # da `pauta.md` da 17.1) e a atualizacao do despacho
                         #                          # unico ALTA de `dados/despachos.md` (34.5), com a
                         #                          # contagem da 34.1, a idade de cada gesto e o custo nas
                         #                          # outras ilhas. ZERO portao, ZERO regua, ZERO mutacao,
                         #                          # ZERO bancada e ZERO secao de contrato nasceram nesta
                         #                          # passada, que e a metade da 34.2 que custou as cinco
                         #                          # passadas anteriores a ela existir.
                         #                          # O NUMERO NOVO E MEDIDO DESTA PASSADA: a linha de
                         #                          # indexacao desta ilha sai `n/d` nas TRES colunas ha SEIS
                         #                          # leituras semanais seguidas (04/11, 11/11, 18/11, 25/11,
                         #                          # 02/12 e 09/12), contado arquivo por arquivo em
                         #                          # `dados/search-console-*.md`. O despacho de 19/11 dizia
                         #                          # "duas leituras seguidas".
                         #                          # O comentario anterior, da passada das 16h16Z de 11/12:
                         #                          # ZERO LEVA NA PASSADA DAS 16h16Z DE 11/12, e este e o campo
                         #                          # que mede leva: nenhuma URL nasceu. A revisao 220 publica ZERO
                         #                          # byte de visitante — o unico arquivo de dado que mudou e
                         #                          # `dados/anuncios-por-consulta.json`, e o que mudou nele sao
                         #                          # `vida_lida_em` e `vida_veredito` de 20 anuncios, que NENHUMA
                         #                          # pagina imprime. Preco, faixa, mediana, ordem de cartao e
                         #                          # contagem seguem identicos, conferido com
                         #                          # `gerar-vitrine-de-produto.py --conferir` em 1.831 afirmacoes e
                         #                          # 0 falha sobre a vitrine INALTERADA. Os outros seis arquivos
                         #                          # tocados sao ferramentas, que nao entram no manifest. A entrega
                         #                          # desta passada e de CONSERTO DE INSTRUMENTO — e o instrumento
                         #                          # consertado e o que impedia a ilha de pagar a divida de 47
                         #                          # fichas sem veredito da 25.4, que protege os links de compra
                         #                          # que o visitante clica. A fila de construcao segue vazia,
                         #                          # relida no dado nesta passada e nao herdada deste cabecalho.
                         #                          # O comentario anterior, da passada das 13h34Z de 11/12:
                         #                          # ZERO LEVA NA PASSADA DAS 13h34Z DE 11/12, e este e o campo que
                         #                          # mede leva: nenhuma URL nasceu. A revisao 219 publica ZERO byte de
                         #                          # visitante — o unico arquivo dela e `dados/consultas-de-produto.json`,
                         #                          # que e `publicar: false` por decisao escrita, e os outros dois
                         #                          # arquivos tocados sao ferramentas, que nao entram no manifest. A
                         #                          # entrega desta passada e de REGUA e de DECISAO ESCRITA, e isso vai
                         #                          # dito pela 31.1 em vez de maquiado. A fila de construcao segue vazia,
                         #                          # relida no dado nesta passada e nao herdada deste cabecalho.
                         #                          # O comentario anterior, da passada das 10h16Z de 11/12:
                         #                          # ZERO LEVA NA PASSADA DAS 10h16Z DE 11/12, e este e o campo que
                         #                          # mede leva: nenhuma URL nasceu, e o que esta passada entregou nao
                         #                          # e tela nenhuma — a revisao 218 publica ZERO byte de visitante,
                         #                          # porque o unico arquivo que mudou e `publicar: false` no manifest.
                         #                          # A fila de construcao segue vazia, relida no dado e nao herdada
                         #                          # deste cabecalho, e o detalhe esta no `bloco_atual`.
                         #                          # O comentario anterior, da passada das 19h16Z de 10/12:
                         #                          # ZERO LEVA NESTA PASSADA DAS 19h16Z, e este e o campo que mede
                         #                          # leva: nenhuma URL nasceu e a fila de construcao segue vazia,
                         #                          # relida no dado e nao herdada deste cabecalho. O que mudou para o
                         #                          # visitante nas 12 paginas que ja existiam e so a ORDEM de dois
                         #                          # cartoes de preco identico no carrossel do patinete e os links de
                         #                          # afiliado recunhados pela recoleta — zero anuncio entrando, zero
                         #                          # saindo, zero preco mudando, faixa e mediana iguais (R$ 1.297,13 a
                         #                          # R$ 7.788,99, mediana R$ 2.299,00 sobre 49). A entrega desta
                         #                          # passada e de DADO e de RECUSA, nao de leva, e isso vai dito pela
                         #                          # 31.1 em vez de maquiado.
                         #                          # O comentario anterior, da passada das 16h19Z de 10/12:
                         #                          # construcao segue vazia, relida NO DADO e nao herdada deste cabecalho
                         #                          # (34.2 item 2). O que mudou para o visitante foram TRES das 12 paginas
                         #                          # que ja existiam, e esta linha e a que mede LEVA: zero leva nesta
                         #                          # passada.
                         #                          # E O NUMERO COMERCIAL DESTA PAGINA ENVELHECEU PARA O LADO BOM: a
                         #                          # oracao anterior dizia que /veiculos/moto-eletrica/ serve ZERO cartao
                         #                          # de compra, com UMA oferta de 60 lidas. Hoje ela serve TRES, porque as
                         #                          # duas fichas em quarentena estavam vivas e voltaram pela ferramenta
                         #                          # inversa da 25.11. A RESSALVA QUE A PROXIMA PASSADA PRECISA TER, e ela
                         #                          # esta medida: o TERCEIRO cartao (58215666648) CAI na proxima recoleta —
                         #                          # o anuncio esta vivo e no catalogo de afiliado, lido por item id, e a
                         #                          # CHAVE desta pagina nao o devolve mais (65 ofertas lidas ate o fim do
                         #                          # catalogo, e nenhuma das cinco chaves sondadas da familia alcanca o
                         #                          # piso de 3). Quando isso acontecer sera o catalogo da loja se movendo,
                         #                          # nao defeito desta passada, e o coletor imprime FORA DO CATALOGO DA
                         #                          # CHAVE em vez de deixar a saida calada.
                         #                          # ESSA RESSALVA ESTA MEDIDA E DESMENTIDA as 13h2xZ-13h4xZ de 10/12/2026,
                         #                          # UMA HORA E MEIA DEPOIS DE ESCRITA, e a RECOLETA e quem a desmente: a
                         #                          # chave devolve 58215666648 na PAGINA 1, POSICAO 9 de 66 ofertas, igual
                         #                          # nas TRES leituras seguidas da janela do coletor, e o `--gravar` de
                         #                          # hoje fechou `lidas=60 servem=3 entram=3 piso=SIM` com 3 links de
                         #                          # afiliado e o portao da 30.2 em true. NAO HA QUEDA PREVISTA: 2 cartoes
                         #                          # naquela pagina passam a ser DEFEITO ate medicao em contrario. O texto
                         #                          # acima fica pela 28.4 — ele e a previsao que esta linha corrige.
                         #                          # E A PASSADA DAS 16h19Z DE 10/12 NAO MOVEU ESTE NUMERO NEM
                         #                          # NENHUMA REVISAO: ZERO LEVA, ZERO BYTE DE TELA, e isso vai dito
                         #                          # em vez de maquiado (31.1). O que ela entregou foi a METADE GERAL
                         #                          # do despacho de 02/12 — a quarentena passou a aparecer na fila que
                         #                          # a ronda de fato roda. A VITRINE DA MOTO SEGUE EM TRES CARTOES,
                         #                          # reconferida no ar as 16h3xZ na revisao 216: 1.253 afirmacoes do
                         #                          # portao de produto, 0 falha, 3 Offer datadas, 12 de 12 URLs em 200.
ultima_ronda: 2026-12-30T14:54Z   # RONDA DIARIA TECNICA de 30/12/2026, 14h3xZ-14h5xZ (secao 12.2, item 3). SUBSTITUI o valor 2026-12-28T14:52Z. ILHA ESCOLHIDA PELA PRIMEIRA METADE DA REGRA DE DIVIDA DA SECAO 12 e nao pela segunda: as tres irmas seguem em 2026-12-23T20:09Z, mais antigo que esta, mas so esta PUBLICOU desde a ultima ronda — manifest 249 -> 261 (revisoes 250 a 261, com as execucoes de 29/12 e de 30/12 as 10h42Z), contra robometria 98, aquametria 138 e clubedomosaico 94, as tres paradas e as tres iguais ao seu manifest, medido hoje. ZERO consertos pela 19a ronda tecnica seguida: nenhum dos tres achados e da lista 19.1. VERDE hoje nas 12 paginas da revisao 261 (/status 261 = manifest 261): 12 de 12 URLs em 200 contadas por <loc> com grep -o; as tres portas da 29.2 em 200 com os content-types certos e caminho virgem em 404 na pagina da propria ilha, zero byte de HostGator; zero &#038; dentro de <script>; 48 blocos de JSON-LD e os 48 parseiam; zero noindex; favicon, aria-expanded e aria-controls nas 12; zero <img> sem alt e zero sem dimensao; breadcrumb nas 11 internas e ausente na home (16.3); zero pagina orfa e /para-lojas/ com os 2 links de entrada de miolo pela 9a reconferencia; 25.8 com 99 encurtadores distintos servidos (218 ocorrencias) e os 99 conhecidos do banco, zero desconhecido, e zero link cru de loja no miolo; piso da 25.2 completo (3 de 3 consultas com piso de busca, 178 de 178 anuncios com url_produto, zero intestavel, encurtamento tentado nas tres) e a 25.2-b inteira (91 de 91 que servem com url_afiliado e sub_id_2, zero cru); console das 12 com zero mensagem da ilha e zero excecao de JavaScript (as 74 mensagens sao fonts.gstatic.com e cf.shopee.com.br recusados pela lista de dominios desta nuvem, inexistentes para o visitante); rolagem horizontal zero nas 12; menu abre e fecha nas 12 com a ferramenta principal dentro; 35 <details> e os 35 fechados por padrao; e AS TRES FERRAMENTAS APERTADAS COM ENTRADA REAL, 19 CONTAS REFEITAS NA MAO, 19 CERTAS (F1 em 7 casos contra os limites da 996/2023; F2 em 6 contra Wh = V x Ah e os fatores 1,00/1,54/2,37; F3 em 6 contra total x 1,10 arredondado para cima). O TESTE DE VIDA DA 25.4 VOLTOU A EXISTIR E MORREU NA MESMA PASSADA, e a causa MUDOU: a sessao da Shopee no Chrome do Raphael esta LOGADA (raphaeln975 no cabecalho), o que derruba a causa das quatro passadas anteriores; a PRIMEIRA leitura de ficha crua serviu a pagina de verdade e o item 23899314572 esta VIVO; e a rota api/v4/pdp/get_pc que a 25.4 prescreve devolveu error 90309999 em 14 de 14 chamadas de dentro da aba logada, e a rajada acionou o verify/captcha com scene=crawler_item, que passou a barrar tambem a leitura renderizada (2 tentativas depois, uma delas em aba nova e mais de 2 minutos depois). CAPTCHA NAO TOCADO (a Sentinela nao resolve CAPTCHA) e ZERO clique de afiliado em todas as leituras. Cobertura de vida gravada no banco: 30 de 91 que servem, e 4 de 51 na consulta do patinete. Hora dada pela Sentinela, que nao tem repositorio.
primeira_indexacao: 2026-11-11  # PREENCHIDO PELA LEITURA SEMANAL DE 09/12/2026, que e quem decide este campo pela 21.6. Estava `null` desde 29/10 com o comentario "as duas primeiras URLs foram ao ar hoje", e a propria serie desta ilha o desmentia desde 11/11, quando dados/indexacao.md registrou 9 de 10 indexadas. A data exata da PRIMEIRA nao esta registrada — 2026-11-11 e a primeira medicao que achou URL indexada, e isso vai dito em vez de ser arredondado. CONSEQUENCIA: os 21 dias da 21.1 fecharam em 02/12, e o que falta para o piso e so volume — 12 URLs contra 40. `piso` continua `abaixo`.
ultima_execucao: 2026-12-30T10:42Z   # BYTE DE TELA EM QUATRO PAGINAS, e ele nao e
                         # texto novo: e a data que elas publicam. O ENCANAMENTO DESTA
                         # CASCA DEIXOU DE DATAR PAGINA — a fatia de nome reservado
                         # `nenhuma` (rotas REST, purga de cache, cura da porta,
                         # contador de quedas) saiu do balde `compartilhado`, e com ela
                         # as 12 de 12 paginas sairam de 2026-12-29 para a data que tem.
                         # Nas quatro institucionais isso chegou ao HTML servido:
                         # /sobre/, /privacidade/, /contato/ e /divulgacao-de-afiliados/
                         # publicam dateModified 2026-12-08, com e sem quebra de cache.
                         # Despacho NORMAL de 29/12 FECHADO na saida (a), conferido no ar
                         # pela 18.4 na revisao 261, casca 1.46.1.
                         # E O CONSERTO QUASE PUBLICOU A MENTIRA UMA ULTIMA VEZ: marcar
                         # uma fatia move o sha do balde `compartilhado` sem mover uma
                         # linha de codigo, e a regra dava `hoje()` a toda parte cujo sha
                         # trocasse. Agora, quando a PARTICAO muda e o CODIGO do arquivo
                         # e identico ao do HEAD, a arqueologia do git redata cada parte
                         # — compartilhado 12-29 -> 12-08, `nenhuma` (nova) -> 12-29,
                         # `inicio` intacta em 12-17.
                         # ACHADO NOVO, FORA DA FILA, da reconferencia da 19.4(c): a cura
                         # REPOS o bloco as 20h14Z de 29/12 (linha no log) e o contador
                         # NAO VIU — `reposicoes_da_cura` parado em 14 e o episodio aberto
                         # com `reposto_depois: false`. Causa NAO medida; despacho NORMAL
                         # aberto pela 31.3 em vez de conserto em cima de hipotese.
                         # A HORA DESTE CAMPO SAI DO `date -u` NA MESMA LINHA DE COMANDO
                         # QUE O GRAVA, nunca digitada.
                         # 31.1 conta "correcao de defeito medido no ar" com todas as letras, e
                         # vai dito assim em vez de maquiado. A CURA DA PORTA queimava a hora da
                         # trava 2 por uma leitura que NAO era queda e saia CALADA. Casca 1.46.0,
                         # revisao 257 no ar, /status 257 = manifest 257, 10 aplicado(s) contra
                         # 10 linhas de item e as 10 `ok` (10-10=0 pela 20.10).
                         # O comentario anterior segue abaixo pela 28.4:
                         # ultima_execucao: 2026-12-29T16:54Z   # PASSADA COM BYTE DE TELA, E ISSO VAI NA PRIMEIRA
                         # ORACAO PORQUE A 31.1 OBRIGA: revisao 253 no ar, conferida no HTML
                         # servido COM e SEM quebra de cache (18.4) — a frase velha tem ZERO
                         # ocorrencia nas duas leituras e a nova tem 3 (caixa pre-renderizada,
                         # molde que o JS le e `frase_porque_da_recusa`) mais 1 na prestacao de
                         # contas da constante. Bancada 93 portoes 0 falha, conferir-no-ar
                         # APROVADO e PIXEL da 32.5 APROVADO 12 de 12 na revisao 253 — este
                         # ultimo rodado DE PROPOSITO, porque o texto novo mora dentro da caixa
                         # de resultado e a compra da pior pagina estava a 1.367 px de 1.400: a
                         # F2 mediu 1.333 px e nenhuma pagina moveu um pixel de compra.
                         # Serie da 34.1: a passada das 13h16Z fechou sem tela e era UM; esta
                         # entregou, entao a serie ZEROU e o gatilho da 34.2 fica mais longe.
                         # O comentario anterior segue abaixo pela 28.4:
                         # ultima_execucao: 2026-12-29T13:33Z   # PASSADA SEM BYTE DE TELA, E ISSO VAI NA PRIMEIRA
                         # ORACAO PORQUE A 31.1 OBRIGA: nenhum arquivo de publicacao foi tocado,
                         # o /status segue na revisao 252 = manifest 252, versao_sync 1.1.5,
                         # `ultimo` de 2026-12-29 13:17:36 (o cron rodou na propria visita, 20.6).
                         # Serie da 34.1 = UM: a passada das 10h16Z entregou a revisao 252, entao
                         # o gatilho da 34.2 NAO disparou e esta passada PROCUROU trabalho, que e
                         # o que a 34.1 manda quando a causa e fila dificil e nao trava.
                         # O QUE ELA ENTREGOU NAO ESTA NA ILHA, ESTA NO CANAL: dados/despachos.md
                         # tinha 93 cabecalhos ### e NENHUM deles era os DOIS despachos de classe
                         # abertos por acrescimo DENTRO do corpo do despacho ALTA de 17/11 — o da
                         # clubedomosaico (secao 14-c) enterrado ha CINCO dias, e o das tres irmas
                         # (o IndexError do conferir-no-ar.py) desde ontem. Os dois sao para a
                         # Fundacao de OUTRA ilha e a secao 3 proibe quem os mediu de editar ilha
                         # que nao reservou — logo o canal e aquele arquivo, e so existe se for
                         # achavel. Promovidos a ### proprios: 93 -> 95. Commit 1f0534c.
                         # A ILHA ESTA SA, MEDIDO AGORA: rede 200 nas tres passadas nos dois
                         # hosts; bancada 93 portoes 0 falha; conferir-no-ar APROVADO (primeira
                         # vez depois do conserto dd1ac5f com a ilha DE PE); produto 1.321
                         # afirmacoes 0 falha; institucional 261 0 falha; conta-no-ar 27 0 falha.
                         # AS TRES LACUNAS QUE A PASSADA ANTERIOR NOMEOU ESTAO FECHADAS: pixel da
                         # 32.5 APROVADO 12 de 12 (pior caixa 405 de 700, pior compra 1.367 de
                         # 1.400, 4/4 fontes do DESIGN servidas de fontes/); console APROVADO 12
                         # de 12 com ZERO mensagem (eram 74 recusas de terceiro em 28/12); e a
                         # 20.14 VERDE em 5 paginas — a diferenca entre a leitura com e sem quebra
                         # de cache e de 41 bytes e de nada mais, o marcador do Endurance.
                         # NAO-REGRESSAO QUE VALE MAIS QUE O VERDE: a prestacao de contas fecha em
                         # 3 de 3 com numeros NOVOS depois da recoleta de ontem (37, 3 e 50), e o
                         # conserto de 28/12 nasceu sobre 60-7-1-1=51.
                         # PORTA: contador 20/192/0/14 INTACTO, nenhuma queda nova, episodio 20
                         # fechado com reposto_depois true e duracao_minima_s 3.648 — de pe ha
                         # ~1h45m. A pergunta nova da passada anterior (cura que queima a hora sem
                         # escrever linha) NAO se repetiu: segue sendo UM caso, nao classe.
                         # A HORA SAIU DO `date -u` NA MESMA LINHA DE COMANDO QUE A GRAVA.
                         # O comentario anterior segue abaixo pela 28.4:
                         # ultima_execucao: 2026-12-29T11:5xZ   # PASSADA COM BYTE DE TELA — revisao 252 no ar — E COM A
                         # PORTA CAINDO DEBAIXO DELA TRES MINUTOS DEPOIS DO DESEMBARQUE. O que
                         # subiu: a recoleta semanal das TRES consultas (90 anuncios, divergencia
                         # de preco maxima 0,0% em 90 de 90 relidos na loja), com a bicicleta indo
                         # de 35 para 37 linhas e o teto dela caindo de R$ 13.999,00 para
                         # R$ 11.999,00, e o patinete de 51 para 50 com a mediana de R$ 2.349,00
                         # para R$ 2.399,00. A SEXTA REMEDICAO DA `scooter eletrica` pegou carona
                         # (30.9 regra 2) e voltou a ZERO que entram nos dois degraus: a pagina
                         # NAO nasce, e a proxima medicao esta pre-registrada para 2027-01-16.
                         # A PORTA: vigesimo episodio desta raiz, 10:44:36Z a 11:45:23Z, pelo
                         # menos 1h00m47s no chao, com a cura repondo o bloco no primeiro instante
                         # que a trava 2 permitiu. O FATO NOVO e que a PRIMEIRA tentativa queimou
                         # a hora e nao escreveu linha nenhuma — forma nunca medida nesta fabrica.
                         # Contador 20/192/0/14 contra 19/73/0/13 de ontem.
                         # O comentario anterior segue abaixo pela 28.4:
                         # ultima_execucao: 2026-12-28T19:2xZ   # PASSADA SEM BYTE DE TELA, E A SERIE DA 34.1 E UM: a
                         #                          # anterior entregou nas revisoes 250 e 251, entao a leitura da 34.1
                         #                          # PARA nela e o gatilho da 34.2 nao disparou. Esta passada PROCUROU
                         #                          # trabalho (fila dificil, nao trava) e nao achou: fila relida no dado
                         #                          # deu 3+2+3+2+1 = 11 consultas e ZERO elegivel, e a fila abre AMANHA.
                         #                          # A ILHA ESTA SA, medida agora: 12 de 12 URLs em 200, tres portas da
                         #                          # 29.2 em 200 com o content-type certo, caminho virgem em 404 na
                         #                          # pagina da propria ilha, 12 canonicas auto-referentes, robots.txt
                         #                          # servindo o Sitemap do apex e www em 301 (a duplicata de host nao
                         #                          # voltou). As TRES reconferencias pre-registradas (19.4(c)) voltaram
                         #                          # as tres NEGATIVAS: contador em 19/73/13/0 pela QUINTA leitura igual,
                         #                          # a linha de cura de 27/12 20:22 ainda na janela do /status (posicao
                         #                          # 12 de 15) e o episodio de 27/12 22:22Z ainda ABERTO com
                         #                          # reposto_depois false — porta de pe ha ~21h, ponto novo da serie de
                         #                          # evento irregular da 29.5(b) e nunca tendencia.
                         #                          # O comentario anterior segue abaixo pela 28.4:
                         # ultima_execucao: 2026-12-28T16:55Z   # ITENS 2 E 3 DO DESPACHO DE 28/12 FECHADOS, NUMA
                         #                          # PASSADA SO (18.2), COM BYTE DE TELA — revisao 251 no ar = manifest
                         #                          # 251, conferida pela 18.4. O item 2 e conserto: a frase do minimo da
                         #                          # F3 passou a mostrar a conta que o leitor refaz, com a clausula do
                         #                          # arredondamento declarada num lugar so e espelhada LITERAL no
                         #                          # description do JSON-LD (32.4-c). O item 3 foi MEDIDO e a premissa
                         #                          # dele e FALSA — a conta da prestacao FECHA, e fecha nas TRES
                         #                          # (60-7-1-1 = 51 contra 51 linhas de dado, e 35/35 e 3/3 nas irmas):
                         #                          # o despacho leu a frase cortada na primeira oracao, e o paragrafo
                         #                          # serve QUATRO. O que FOI entregue e a segunda metade do `pronto
                         #                          # quando`, que estava mesmo faltando: a regua no AR, nas tres paginas
                         #                          # de uma vez (32.5-b). So o item 1 fica aberto, e ele e GESTO.
                         #                          # A bancada da ilha fecha VERDE: 93 portoes, 0 falha.
                         #                          # O comentario anterior segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-28T13:24Z   # TRAVADA POR GESTO HUMANO, SERIE TRES (34.1):
                         #                          # o gatilho da 34.2 DISPAROU, exatamente como a passada das 10h16Z
                         #                          # pre-registrou no REGISTRO.md. ZERO BYTE DE TELA e revisao 249 =
                         #                          # manifest 249. A serie: 25/12 19h17Z (um), 28/12 10h16Z (dois),
                         #                          # esta (tres); a leitura para em 25/12 16h16Z, que entregou tela.
                         #                          # `sem gesto novo no meio` fecha por SILENCIO: zero commit de
                         #                          # terceiro no main em ~2h45m e o MAOS-LOG parado no Pente Fino das
                         #                          # 09h02Z de hoje, que nao e nenhum dos nove gestos.
                         #                          # O ACRESCIMO DESTA PASSADA E UM NUMERO DA PROPRIA ESCALADA: sao
                         #                          # 16 itens ALTA parados pelo foco e nao 14 — a CLUBEDOMOSAICO
                         #                          # nunca foi contada nas sete escaladas anteriores, e ela tem DOIS
                         #                          # (o item 1 de 14/12, nove links de compra mortos de 24 medidos com
                         #                          # sete paginas no ar servindo pelo menos um, e o despacho de 18/12,
                         #                          # cujo titulo e (ALTA) e que trava religar o Sync daquela ilha).
                         #                          # A HORA SAIU DO `date -u` NA MESMA LINHA DE COMANDO QUE A GRAVA,
                         #                          # nunca digitada.
                         #                          # O comentario anterior segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-28T10:30Z   # A PORTA CAIU DUAS VEZES NOS 2 DIAS E 15
                         #                          # HORAS EM QUE NINGUEM OLHOU ESTA ILHA, e a SEGUNDA e a primeira queda
                         #                          # DESTA raiz que o log dela NAO VE — assinatura que ate hoje so a
                         #                          # robometria tinha. Contador da 29.4-c, lido DUAS vezes com quebra de
                         #                          # cache e identico nas duas: 17/65/0/12 -> 19/73/0/13. Episodio corrente
                         #                          # `comecou 2026-12-27 22:22Z · ultima_no_chao 22:22Z · duracao_minima_s 0
                         #                          # · reposto_depois FALSE`, com tem_bloco_wordpress TRUE ~11h55m depois.
                         #                          # A CURA DAS 20:22Z FOI COPIADA A TEMPO para dados/consertos.md, e as
                         #                          # NOVE anteriores ja tinham rolado para fora da janela de 15 (10 de cura
                         #                          # em 23/12 -> 1 hoje): `2026-12-23 07:46` NAO esta mais la, o que responde
                         #                          # a pergunta (b) que aquela linha deixou. ZERO BYTE DE TELA e revisao
                         #                          # 249 = manifest 249. A HORA SAIU DO `date -u` NA MESMA LINHA DE COMANDO
                         #                          # QUE A GRAVA, nunca digitada.
                         #                          # O comentario anterior segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-25T19:33Z   # A BANCADA INTEIRA DESTA ILHA FECHA VERDE PELA
                         #                          # PRIMEIRA VEZ DESDE 24/12: 92 portoes, 0 falha. O unico vermelho
                         #                          # era `teste-afirmacao-de-tela.py`, e o despacho NORMAL de 24/12 que
                         #                          # o explicava esta FECHADO nas duas metades do `pronto quando`.
                         #                          # A leitora de citacao lia UM SO dos dois lugares onde a colheita
                         #                          # grava titulo de anuncio, entao palavra da LOJA era julgada como
                         #                          # afirmacao da ILHA. Agora ela desce o arquivo inteiro e colhe de
                         #                          # TODA lista `anuncios`, em qualquer profundidade, sem nomear o bloco.
                         #                          # AS DUAS CONTAGENS: 5.141 afirmacoes / 1 falha -> 5.135 / 0 falha;
                         #                          # autoteste 114 mundos / 1 falha -> 119 / 0. As 6 que sumiram eram as
                         #                          # medicoes de tela dos 3 titulos que agora sao citacao (20.13), e a
                         #                          # leitora foi de 132 para 135 titulos COLHIDOS, zero perdido.
                         #                          # DUAS MUTACOES provaram que a bateria morde, a segunda sendo o
                         #                          # conserto que ENVELHECE (nomear o bloco): ele passa no portao do
                         #                          # repositorio com o mesmo numero e so o 14-d o reprova.
                         #                          # A HIPOTESE DAS TRES IRMAS, que o despacho deixou escrita, foi
                         #                          # MEDIDA e e falsa hoje: a leitora so existe nesta ilha, e a unica
                         #                          # irma com o banco (clubedomosaico) nao tem o bloco perdido.
                         #                          # NADA FOI AO AR: revisao segue 249 = manifest 249, conserto de
                         #                          # portao. A hora saiu do `date -u` na mesma linha que a grava.
                         #                          # O valor anterior segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-25T16:48Z   # A SERIE DA 34.1 ACABOU EM QUATRO, E NAO FUI EU QUE A
                         #                          # ACABEI: as 15h0xZ a ronda diaria tecnica escreveu um despacho de TRES
                         #                          # itens no PROMPT.md desta ilha e DOIS deles nao dependiam de gesto
                         #                          # nenhum. Pela regua da propria 34.1 — "causa diferente a cada passada
                         #                          # nao e trava: e fila dificil, e ai valem a 18 e a fila de sempre" — o
                         #                          # gatilho da 34.2 NAO disparou nesta passada, e ela fechou despacho em
                         #                          # vez de escalar. Precedente desta ilha: 02/12/2026.
                         #                          # ESTA PASSADA ENTREGOU BYTE DE TELA. Revisoes 248 e 249 no ar,
                         #                          # /status 249 = manifest 249, ultimo 2026-12-25 16:40:21. O cartao e a
                         #                          # linha de tabela do VYRON em /veiculos/moto-eletrica/ deixaram de
                         #                          # afirmar que o nominal "nao aparece": a frase antiga tem ZERO
                         #                          # ocorrencia no HTML servido e a nova tem DUAS, lidas com quebra de
                         #                          # cache E sem ela. ITEM 3 fechado e conferido pela 18.4; ITEM 2 fechado
                         #                          # (as duas escadas com um nome cada, 31 de 90 no degrau 1 da 25.1 onde
                         #                          # o banco dizia 179 de 179 no degrau 1); ITEM 1 fica, e e gesto.
                         #                          # A PROPORCAO DA 31.1 SOBE DE 2 EM 10 PARA 3 EM 10, contra o piso de
                         #                          # 7 em 10: nas dez entradas mais novas do REGISTRO.md entregaram tela
                         #                          # 3 (esta, 24/12 13h16Z e 24/12 10h16Z) e 7 nao; a que saiu da janela
                         #                          # (23/12 10h16Z) era trava. Pela 34.3 a causa vai ao lado de cada uma.
                         #                          # PORTOES: conferir-no-ar.py APROVADO, codigo de saida 0, 1.231
                         #                          # afirmacoes; 12 de 12 URLs do sitemap servido em 200, contadas por
                         #                          # ocorrencia de <loc>; as tres portas da 29.2 em 200 com o
                         #                          # content-type certo e caminho virgem em 404 na pagina da propria ilha
                         #                          # (26 mencoes da Rodametria, zero do hospedeiro); bancada sem rede 92
                         #                          # portoes. teste-afirmacao-de-tela.py segue REPROVADO pela MESMA unica
                         #                          # falha de antes (5.141 afirmacoes contra 4.783), que e o despacho
                         #                          # NORMAL aberto da leitora de citacao e nao trava desembarque (31.4).
                         #                          # SONDA (20.16): www.gov.br 000 e www.casasbahia.com.br 000 com a causa
                         #                          # nomeada pelo proxy, contra rodametria.com.br 200 e shopee.com.br 200
                         #                          # — 36o veredito igual, no egresso da nuvem do Claude Code.
                         #                          # E UM VEREDITO NOVO, da porta que eu tentei antes de escrever que nao
                         #                          # dava (20.3): a ficha crua da Shopee responde 200 com 203.658 bytes
                         #                          # deste egresso, e os bytes NAO sao do produto — tres fichas de tres
                         #                          # produtos diferentes devolveram o MESMO md5 (c6bfe0e0a7f4...), com
                         #                          # zero og:url e zero <title>, e uma quarta devolveu 200 com 0 byte.
                         #                          # A casca do aplicativo tem 203 mil caracteres e o criterio do teste de
                         #                          # vida e "acima de 1.200": um teste de vida por curl daqui aprovaria
                         #                          # qualquer ficha, inclusive a de um produto morto (20.8).
                         #                          # A PORTA DESTA RAIZ NAO CAIU DE NOVO: contador 17 / 65 / 0 / 12, os
                         #                          # quatro iguais aos das seis passadas anteriores, de pe ha ~56h53m
                         #                          # (29.5(b): um ponto de serie irregular, nunca tendencia).
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-25T13:25Z   # TRAVADA POR GESTO HUMANO, SERIE QUATRO pela 34.1, e o
                         #                          # GATILHO DA 34.2 SEGUE CUMPRIDO ("da terceira em diante"): a passada
                         #                          # NAO PROCUROU trabalho dentro da ilha — mediu, escalou e fechou. Zero
                         #                          # byte de tela, zero URL nova, zero desembarque: a revisao segue 247 =
                         #                          # manifest 247. Portao de ar rodado mesmo assim: conferir-no-ar.py
                         #                          # APROVADO, codigo de saida 0. (A contagem total de afirmacoes nao vai
                         #                          # aqui porque eu a perdi num `tail` meu, e nao se recopia numero de
                         #                          # ontem; pela 20.13 ela nao e regua de regressao de todo jeito.)
                         #                          # A PROPORCAO DA 31.1 SEGUE EM 2 EM 10 contra o piso de 7 em 10, com
                         #                          # 8 das 10 marcadas TRAVA HUMANA pela 34.3 — e o numero nao se move
                         #                          # porque a janela andou sobre entradas iguais: a que saiu (22/12
                         #                          # 19h16Z) tambem era trava. Leitura sobre a FABRICA, nao sobre a
                         #                          # Fundacao. Nenhuma regua, portao, mutacao, bancada nem secao nasceu
                         #                          # (34.2). O texto anterior segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-25T10:28Z   # TRAVADA POR GESTO HUMANO, SERIE TRES pela 34.1, e desta
                         #                          # vez o GATILHO DA 34.2 ESTA CUMPRIDO ("da terceira em diante"): a
                         #                          # passada NAO PROCUROU trabalho dentro da ilha — mediu, escalou e
                         #                          # fechou. Zero byte de tela, zero URL nova, zero desembarque: a revisao
                         #                          # segue 247 = manifest 247. Portao de ar rodado mesmo assim:
                         #                          # conferir-no-ar.py APROVADO, 1.231 afirmacoes, 0 falha.
                         #                          # O NUMERO NOVO DA PASSADA, e e o unico: a proporcao da 31.1 esta em
                         #                          # 2 EM 10 contra o piso de 7 em 10, com 8 das 10 marcadas TRAVA HUMANA
                         #                          # pela 34.3 — leitura sobre a FABRICA, nao sobre a Fundacao.
                         #                          # Nenhuma regua, portao, mutacao, bancada nem secao nasceu (34.2).
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-24T19:31Z   # TRAVADA POR GESTO HUMANO, SERIE DOIS pela 34.1 — e a
                         #                          # passada PROCUROU trabalho, porque o gatilho da 34.2 e "da terceira em
                         #                          # diante". O que ela entregou nao e tela: e o FIM DA PROCURA do item 2 do
                         #                          # despacho de 23/12, medido em tres portas e gravado no esquema do banco.
                         #                          # Desembarque da revisao 247 (so `dados/esquema-banco.json`, que tem
                         #                          # `publicar: false`), portoes de dado reconferidos: validar-banco APROVADO,
                         #                          # teste-datas-de-codigo APROVADO, atualizar-manifest --conferir APROVADO,
                         #                          # conferir-no-ar APROVADO. A unica falha da bancada e a ja nomeada no
                         #                          # despacho NORMAL aberto (leitora de citacao), que a 31.4 nao deixa travar
                         #                          # desembarque e a 31.3 nao deixa consertar enquanto houver item de conteudo.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-24T16:31Z   # TRAVADA POR GESTO HUMANO, SERIE UM pela 34.1: as
                         #                          # duas passadas anteriores de hoje entregaram no ar, logo o gatilho da
                         #                          # 34.2 (da terceira em diante) NAO esta cumprido, e esta execucao
                         #                          # PROCUROU trabalho dentro da ilha antes de fechar. Nao achou: fila
                         #                          # relida no dado deu zero elegivel ate 29/12, `conferir-no-ar.py`
                         #                          # APROVADO (nenhum defeito no ar para consertar) e o unico despacho
                         #                          # NORMAL desta ilha e bancada, fechado pela 31.3. O que a passada
                         #                          # ENTREGOU foi medicao que corrige o pedido da lista ALTA: NENHUM dos
                         #                          # 17 registros guarda a URL de uma ficha, entao abrir `extra` e
                         #                          # `casasbahia` devolve catalogo para buscar, nao pagina para reler.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-24T14:46Z   # SEGUNDA PASSADA SEGUIDA COM BYTE DE TELA, EM TRES
                         #                          # REVISOES — E A TERCEIRA CONSERTA UM DEFEITO QUE ESTA PASSADA PUBLICOU
                         #                          # E O PORTAO DELA MESMA PEGOU NO AR. (246) a oracao nova do FAQPage
                         #                          # dizia `chegam a 150 kg, colhidos em 24/12/2026`, e
                         #                          # `contagens_de_colheita` ancora no PARTICIPIO: leu `150 ... colhidos`
                         #                          # como uma SEGUNDA colheita, e a pagina passou a responder duas coisas
                         #                          # a "quantos voces colheram" (52 na tela, 150 no JSON-LD). Cada frase,
                         #                          # sozinha, estava certa; a PAGINA e que estava errada — a classe que
                         #                          # aquela regua nasceu para ver em 09/11. O conserto e de ORDEM e nao de
                         #                          # numero: `dos 52 anuncios ... colhidos em <data>, 8 escrevem ... e
                         #                          # chegam a 150 kg`, com o 52 antes do participio. A 2a redacao testada
                         #                          # (`8 dos 52 ... colhidos`) teria reprovado igual, porque o 8 vem antes
                         #                          # do 52, e as TRES estao no comentario do codigo. Snippet 1.15.0 ->
                         #                          # 1.15.1. Nao e portao novo: a regua e de 09/11.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-24T14hxxZ   # SEGUNDA PASSADA SEGUIDA COM BYTE DE TELA, EM DUAS
                         #                          # REVISOES, E ELA FECHA A METADE DE TELA DO ITEM 2 DO DESPACHO DE 23/12
                         #                          # COM UM NUMERO QUE A ILHA JA TINHA E NUNCA PUBLICOU. (243) a prestacao
                         #                          # de contas de /peso-maximo-patinete-eletrico/ passa a FECHAR com a
                         #                          # faixa que a LOJA declara no proprio titulo do anuncio: 8 dos 52
                         #                          # anuncios da prateleira que a regua de relevancia desta ilha aceita,
                         #                          # de 60 kg a 150 kg, colhidos em 24/12 — com o VENDEDOR nomeado como
                         #                          # quem declara e com a frase dizendo, nela mesma, que isso nao e ficha,
                         #                          # nao entra na conta dos 17 nem na tabela, e que o 150 kg da loja nao e
                         #                          # o mesmo tipo de dado que os 120 kg das nossas fichas. (244) a mesma
                         #                          # oracao entra na resposta do FAQPage — a metade que as ferramentas de
                         #                          # IA leem sem abrir formulario (secao 5 e 14.9) —, que era justamente a
                         #                          # metade calada sobre o teto que o mercado anuncia e a que disputa com
                         #                          # a Visao Geral de IA medida naquela SERP em 23/12.
                         #                          # A CAUSA DO TRABALHO: a leitura semanal mediu a Visao Geral de IA
                         #                          # respondendo com 150 kg, e o 150 kg estava no NOSSO banco de anuncios,
                         #                          # recolhido toda semana desde que a ilha nasceu, sem nunca ir a tela.
                         #                          # ONDE A DECISAO MORA: `carga_na_palavra_da_loja()` em regras/f3.py
                         #                          # CONTA a faixa a cada geracao e publica os 8 item_id com o trecho exato
                         #                          # do titulo; o PHP nao digita numero nenhum. O padrao exige a palavra do
                         #                          # eixo e recusa `NNN kg` solto — frouxo achava 10 titulos, estrito acha
                         #                          # 8. Familia e relevancia nao sao julgadas ali: quem julga e o `serve`
                         #                          # que a coleta ja gravou (20.7).
                         #                          # E A CONSTANTE QUE ESTAVA VENCIDA HA 57 DIAS:
                         #                          # `teto-de-carga-do-mercado-brasileiro` trazia a faixa DIGITADA de
                         #                          # 28/10 (115/120/140 kg) e predizia que "so o de 140 kg o acolhe com
                         #                          # folga", enquanto o banco que a sustenta e recolhido toda semana e ja
                         #                          # trazia 150. Familia da 26.2 — lista digitada dentro da regua
                         #                          # envelhece calada. A faixa deixou de ser digitada e passou a ser
                         #                          # CONTADA; o `valor` (120) NAO mudou, porque ele e teto de FICHA
                         #                          # (nivel 5) e os 150 kg sao titulo de anuncio (nivel 6).
                         #                          # ZERO PORTAO, REGUA, MUTACAO OU SECAO DE CONTRATO NASCEU: a 31.3
                         #                          # proibe ampliar portao que ja existe enquanto a ilha tiver item de
                         #                          # conteudo aberto, e por isso o despacho NORMAL da leitora de citacao,
                         #                          # aberto hoje de manha, CONTINUA ABERTO de proposito. O portao segue
                         #                          # reprovando pelo mesmo motivo interno e unico (4.769 -> 4.783
                         #                          # afirmacoes, a MESMA 1 falha), e pela 31.4 isso nao trava desembarque.
                         #                          # A 34.2 NAO SE APLICA: a serie fechou na passada das 10h16Z, que
                         #                          # entregou, logo nao ha "mesma causa continuando nomeada".
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-24T11:19Z   # A SERIE DA 34.1 ACABOU EM DOZE: ESTA PASSADA ENTREGOU
                         #                          # BYTE DE TELA, EM DUAS REVISOES. (240) o <title> e o og:title de
                         #                          # /peso-maximo-patinete-eletrico/ passaram a dizer `peso maximo`, as palavras
                         #                          # da consulta medida em 1,0 na janela 15->21/12, e deixaram de dizer
                         #                          # `quantos quilos ... aguenta`, as palavras pelas quais esta pagina de PATINETE
                         #                          # foi servida a `moto eletrica aguenta quantos quilos` em 53,0 — item 1 do
                         #                          # despacho da leitura semanal de 23/12. O <h1> NAO mudou (e ele que ganha em
                         #                          # 1,0), a URL NAO mudou e nenhuma palavra saiu do corpo. (241) conserto de
                         #                          # DEFEITO NO AR achado pelo proprio portao no meio da passada: o item
                         #                          # 58262228137 era servido a R$ 1.278,98 e a loja pedia R$ 2.798,98, mais de
                         #                          # cem por cento acima, contra o teto de dez — e as 10h4xZ o mesmo portao media
                         #                          # zero, entao o preco mudou na loja DENTRO DA HORA. Reconferido: 0 reprovado.
                         #                          # O QUE DESTRAVOU A FILA foi o que a passada anterior pre-registrou: a leitura
                         #                          # semanal entrou no main as 20h20Z (d314e0f), 56 min depois daquele fecho.
                         #                          # PORTAO NOVO pelo defeito medido no ar (31.2): teste-titulo-da-f3.php, 76
                         #                          # afirmacoes sobre 9 mundos, 0 falha, 4 mutacoes cobradas — e a terceira pariu
                         #                          # o teto de 70 caracteres do titulo, regua que nao existia.
                         #                          # BANCADA: 92 portoes sem rede e 102 com rede, 1 falha ao fim, e ela e FALSO
                         #                          # POSITIVO INTERNO pela 31.4 (teste-afirmacao-de-tela.py le um so dos dois
                         #                          # lugares onde a colheita grava titulo de anuncio) — despacho NORMAL aberto.
                         #                          # A HORA DESTE CAMPO SAI DO `date -u` NA MESMA LINHA QUE O GRAVA.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-23T19:24Z   # TRAVADA POR GESTO HUMANO (34.2) PELA DECIMA PASSADA SEGUIDA:
                         #                          # A SERIE DA 34.1 E DOZE. Os cinco itens da 34.2 feitos e nada alem; zero portao,
                         #                          # regua, mutacao, bancada, secao de contrato e despacho novo.
                         #                          # A SEGUNDA METADE DA REGUA VOLTOU A FECHAR POR SILENCIO: entre o fecho das 16h25Z
                         #                          # (d46de44) e a reserva desta passada (356b7aa) o main recebeu ZERO commit de
                         #                          # terceiro, e o MAOS-LOG.md continua na secao de 23/12 12h12 BRT (a ronda da
                         #                          # robometria), que nao e nenhum dos oito gestos. Nada se moveu em 2h51m.
                         #                          # O FATO NOVO SAIU DA PROPRIA RECONFERENCIA PRE-REGISTRADA PELA 19.4(c): O EPISODIO
                         #                          # DA PORTA DA ROBOMETRIA DESTA MANHA NAO TEM UMA LINHA DE CURA NO LOG DAQUELA RAIZ,
                         #                          # E O DA RODAMETRIA TEM. Rodametria: episodio comecou 06:23Z, ultima_no_chao 07:46Z,
                         #                          # e a linha `2026-12-23 07:46 cura da porta: 1057 -> 1580 bytes` e a mais nova das 15.
                         #                          # Robometria: episodio comecou 06:48Z, ultima_no_chao 06:48Z, duracao_minima_s 0, e a
                         #                          # linha mais nova do log daquela raiz e de 2026-12-22 04:44 — NENHUMA cura para este
                         #                          # episodio. E `reposto_depois: false` ali NAO e defeito do contador: e a semantica
                         #                          # certa dele, lida em robometria-casca.php:4525 (`ultima_reposicao >= ultima_no_chao`).
                         #                          # Com tem_bloco_wordpress true e 14 de 14 URLs daquela ilha em 200 medidas por mim, o
                         #                          # bloco voltou ao lugar SEM a cura precisar repo-lo — ou a leitura das 06:48Z se
                         #                          # desfez antes da proxima visita.
                         #                          # O CUSTO, e e por isso que ele entra na linha do chamado em vez de virar despacho
                         #                          # novo (34.5): a prova que se manda ao fornecedor sao os bytes do log, e aquela raiz
                         #                          # registrou um episodio que no log NAO EXISTE. Familia da 20.8 — o instrumento
                         #                          # responde e a resposta nao e sobre o que se perguntou —, aqui com dois instrumentos
                         #                          # discordando de proposito, porque medem coisas diferentes.
                         #                          # E O QUE NAO MEDE: nao ha leitura no chao depois das 06:48Z naquela raiz, logo NAO ha
                         #                          # evidencia de que a cura tenha sido chamada e nao tenha agido. Esta medida a ausencia
                         #                          # de linha, nao a falha de uma acao. Nada foi consertado nem aberto na robometria.
                         #                          # A EXCECAO DA 1.2 FOI RECONFERIDA NOS TRES ITENS ALTA daquela ilha: nenhum dispara.
                         #                          # 14 de 14 em 200, tres portas da 29.2 em 200, /status 98 = manifest 98 — no ar e NAO
                         #                          # quebrada. O item 1 e link morto com pagina em 200, o 2 e regua, o 9 e o chamado; o
                         #                          # item 4 tem numero errado de verdade mas a ronda o marcou NORMAL, e repriorizar
                         #                          # despacho de ilha que nao reservei e o que a 34.4 proibe.
                         #                          # A HORA SAIU DO `date -u` NA MESMA LINHA DE COMANDO QUE A GRAVA, nunca digitada.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-23T16:25Z   # TRAVADA POR GESTO HUMANO (34.2) PELA NONA PASSADA SEGUIDA:
                         #                          # A SERIE DA 34.1 E ONZE. Os cinco itens da 34.2 feitos e nada alem; zero
                         #                          # portao, regua, mutacao, bancada, secao de contrato e despacho novo.
                         #                          # E PELA PRIMEIRA VEZ EM NOVE PASSADAS A SEGUNDA METADE DA REGUA NAO FECHA
                         #                          # POR SILENCIO: um terceiro escreveu no main nesta janela de 2h51m — 26acb93
                         #                          # as 15h11:59Z (ronda da robometria) e 0b0e720 as 15h12:52Z —, e o MAOS-LOG.md
                         #                          # DEIXOU de estar parado em 21/12: ganhou a secao de 23/12 12h12 BRT. Nenhum
                         #                          # dos dois e nenhum dos oito gestos, logo a trava e a mesma; o que muda e que
                         #                          # a causa vai nomeada no lugar da palavra `nada`.
                         #                          # O FATO NOVO E DO CHAMADO, medido por mim nos DOIS contadores e nao herdado
                         #                          # do relatorio da ronda: AS DUAS UNICAS RAIZES COM CONTADOR DE PORTA TIVERAM
                         #                          # A PORTA NO CHAO NA MESMA MANHA, A 25 MINUTOS UMA DA OUTRA — rodametria
                         #                          # comecou 06:23Z (17/65/0/12, reposto_depois true) e robometria comecou 06:48Z
                         #                          # (13/19/0/8, reposto_depois FALSE, episodio aberto). Sao TRES raizes da mesma
                         #                          # conta de cPanel com a assinatura (clubedomosaico desde 05/10), e duas no chao
                         #                          # no mesmo amanhecer. As duas em 200 neste minuto. Isso reforca a linha do
                         #                          # chamado (79 dias) e NAO abre despacho novo (34.5).
                         #                          # E O QUE NAO MEDE (20.8): clubedomosaico e aquametria respondem /casca SEM
                         #                          # porta.quedas — ausencia de queda la e ausencia de INSTRUMENTO, nao de queda.
                         #                          # A RONDA ABRIU TRES ITENS ALTA NA ROBOMETRIA as 15h11Z e a EXCECAO DA 1.2 FOI
                         #                          # CONFERIDA NOS TRES: nenhum dispara. Aquela ilha esta SA no encanamento (14 de
                         #                          # 14 em 200, tres portas verdes reconferidas por mim, /status 98 = manifest 98);
                         #                          # o item 1 e link morto com pagina em 200, o 2 e regua, e o 9 e o chamado. A
                         #                          # ferramenta com numero errado existe la (item 4) mas a ronda a marcou NORMAL, e
                         #                          # repriorizar despacho de ilha que nao reservei e o que a 34.4 proibe.
                         #                          # A HORA SAIU DO `date -u` NA MESMA LINHA DE COMANDO QUE A GRAVA, nunca digitada.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-23T13:25Z   # TRAVADA POR GESTO HUMANO (34.2) PELA OITAVA PASSADA SEGUIDA:
                         #                          # A SERIE DA 34.1 E DEZ. Os cinco itens da 34.2 feitos e nada alem; zero
                         #                          # portao, regua, mutacao, bancada, secao de contrato e despacho novo.
                         #                          # AS DUAS RECONFERENCIAS PRE-REGISTRADAS PELA PASSADA DAS 10h16Z (19.4(c))
                         #                          # VOLTARAM AS DUAS NEGATIVAS: o contador da porta NAO andou nos quatro campos
                         #                          # (17 / 65 / 12 / 0, identicos) e a linha de 2026-12-23 07:46 AINDA esta na
                         #                          # janela do /status, a mais nova das 15, composicao intacta. Porta de pe ha
                         #                          # ~5h34m. O FATO NOVO saiu da conferencia da excecao da 1.2 feita em CINCO
                         #                          # irmas em vez de tres: ohmetria.com.br e jornadafly.com.br em 000 pelo proxy
                         #                          # (as duas `nascendo`, logo a excecao NAO dispara) — e o gesto que falta a elas
                         #                          # e o MESMO campo da MESMA tela do *.gov.br, pedido desde 14/09, hoje com 100
                         #                          # dias. TRES das oito linhas da escalada fecham numa visita so. Nenhuma regua,
                         #                          # portao ou secao nasceu disso.
                         #                          # A HORA SAIU DO `date -u` NA MESMA LINHA DE COMANDO QUE A GRAVA, nunca digitada.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-23T10:24Z   # TRAVADA POR GESTO HUMANO (34.2) PELA SETIMA PASSADA SEGUIDA:
                         #                          # A SERIE DA 34.1 E NOVE. Os cinco itens da 34.2 feitos e nada alem; zero
                         #                          # portao, regua, mutacao, bancada, secao de contrato e despacho novo.
                         #                          # E PELA PRIMEIRA VEZ EM CINCO LEITURAS O FATO NOVO NAO E "NADA SE MOVEU":
                         #                          # A PORTA DESTA RAIZ CAIU PELA DECIMA SETIMA VEZ, as 06h23Z de hoje, depois
                         #                          # do maior intervalo de pe desde 19/12 (~25h26m, de 22/12 04:57Z a 23/12
                         #                          # 06:23Z) — e ele terminou NUMA QUEDA. O contador durável da 29.4-c andou:
                         #                          # episodios_vistos 16 -> 17, reposicoes_da_cura 11 -> 12, leituras_no_chao
                         #                          # 59 -> 65, leituras_nao_sei 0. O LOG SO REGISTRA 1 DAS 6 LEITURAS NO CHAO
                         #                          # daquele episodio: ele comecou as 06:23Z e a unica linha e a de 07:46Z, logo
                         #                          # 1h23m (4.967 s) de porta no chao com 5 leituras caindo dentro da hora
                         #                          # queimada da trava 2, sem rastro — que e exatamente o que a 29.4-c existe
                         #                          # para pegar. A linha de 2026-12-23 07:46 foi COPIADA para
                         #                          # dados/consertos.md nesta passada (20.13): `grep -rF` no repositorio inteiro
                         #                          # devolvia ZERO antes dela, e a janela do log JA ROLOU por causa dela — de
                         #                          # 9 cura + 5 item + 1 resumo para 10 cura + 4 item + 1 resumo, com uma linha
                         #                          # de item da revisao 237 fora para sempre (a conta da 20.10 fica mais aberta).
                         #                          # NAO e tendencia, NAO e conserto e NAO ha previsao aqui: e um ponto a mais
                         #                          # da serie de evento irregular com hora (29.5(b)), 17 episodios desde
                         #                          # 2026-11-18 14:34Z, e o reparo e CHAMADO e nao codigo (29.4).
                         #                          # A HORA SAIU DO `date -u` NA MESMA LINHA DE COMANDO QUE A GRAVA.
                         #                          # O comentario anterior segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-22T19:28Z   # TRAVADA POR GESTO HUMANO (34.2) PELA SEXTA PASSADA SEGUIDA:
                         #                          # A SERIE DA 34.1 E OITO. Outras tres horas sem um gesto, um commit de terceiro,
                         #                          # uma linha de MAOS-LOG.md nem um numero do contador da porta. Os cinco itens da
                         #                          # 34.2 feitos e nada alem; zero portao, regua, mutacao, bancada, secao de contrato
                         #                          # e despacho novo. O FATO NOVO E UM DEFEITO NA CONTA DA PROPRIA ESCALADA, e ele
                         #                          # nao e detalhe: o "9 de prioridade ALTA" que as duas atualizacoes anteriores
                         #                          # publicaram NAO inclui os 2 itens ALTA da aquametria que elas citam no mesmo
                         #                          # paragrafo — sao DOIS registros de despacho e nao um. Os 9 estao em
                         #                          # dados/despachos.md (ancora ^### dentro de ## ABERTOS, zero sobre a aquametria);
                         #                          # os 2 da aquametria moram em ilhas/aquametria/PROMPT.md, no DESPACHO DA SENTINELA
                         #                          # de 21/12, que e onde a 19.2 manda a ronda escrever o que e da Fundacao. Logo o
                         #                          # backlog que o foco segura e MAIOR que 9 ALTA, e e esse numero que poe preco na
                         #                          # saida (b) da 34.4 — numero sem procedencia que a 23.4 ja proibe. Consertado no
                         #                          # proprio despacho (item 3 da 34.2); nenhuma regua nasceu daqui.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-22T16:23Z   # TRAVADA POR GESTO HUMANO (34.2) PELA QUINTA PASSADA SEGUIDA:
                         #                          # A SERIE DA 34.1 E SETE. Em tres horas nao se moveu um gesto, um commit
                         #                          # de terceiro, uma linha de MAOS-LOG.md nem um numero do contador da
                         #                          # porta — e o que esta passada tem de novo para dizer e que NAO HA NADA
                         #                          # DE NOVO, dito pela 31.1 em vez de maquiado. Os cinco itens da 34.2
                         #                          # feitos e nada alem; zero portao, regua, mutacao, bancada, secao de
                         #                          # contrato ou despacho novo. A unica coisa escrita que nao e relato e a
                         #                          # reconferencia da 19.4(c): as 9 de 9 linhas de cura que o /status ainda
                         #                          # serve estao em ilhas/rodametria/dados/consertos.md, com o 1595 da de
                         #                          # 19/12 13:26 — a copia duravel da passada de 13h16Z esta completa.
                         #                          # Gravada mesmo com o bloco travado, pela secao 2. Hora do `date -u` na
                         #                          # mesma linha de comando que a grava, nunca digitada.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-22T13:25Z   # TRAVADA POR GESTO HUMANO (34.2) PELA QUARTA PASSADA SEGUIDA:
                         #                          # A SERIE DA 34.1 E SEIS. O relogio andou a favor pela primeira vez em
                         #                          # tres dias (a porta nao caiu em ~8h20m) e o FATO NOVO nao e esse: as
                         #                          # quatro curas de 21-22/12 estavam nomeadas em prosa e NUNCA foram
                         #                          # copiadas para dados/consertos.md, que e o arquivo que sustenta o
                         #                          # chamado (20.13 + 29.5). Copiadas byte por byte nesta passada.
                         #                          # Os cinco itens da 34.2 feitos e nada alem. Gravada mesmo com o bloco
                         #                          # travado, pela secao 2. Hora do `date -u` na mesma linha de comando
                         #                          # que a grava, nunca digitada.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-22T10:24Z   # TRAVADA POR GESTO HUMANO (34.2) PELA TERCEIRA PASSADA SEGUIDA:
                         #                          # A SERIE DA 34.1 E CINCO, E PELA PRIMEIRA VEZ ELA ATRAVESSA A NOITE.
                         #                          # Os cinco itens da 34.2 feitos e nada alem. Hora do `date -u` na mesma
                         #                          # linha de comando que a grava, nunca digitada.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-21T19:22Z   # TRAVADA POR GESTO HUMANO (34.2) PELA SEGUNDA PASSADA SEGUIDA:
                         #                          # A SERIE DA 34.1 E QUATRO, AS QUATRO DE HOJE. Os cinco itens da 34.2
                         #                          # feitos e nada alem. Hora do `date -u` na mesma linha de comando que a
                         #                          # grava, nunca digitada.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-21T16:22Z   # TRAVADA POR GESTO HUMANO (34.2): A SERIE DA 34.1 FECHOU EM TRES
                         #                          # E O GATILHO DISPAROU. As tres sao todas de hoje — 10h16Z, 13h16Z e esta — e a
                         #                          # segunda metade da regua fecha junto: os gestos nomeados nas duas anteriores
                         #                          # seguem nomeados aqui e NENHUM gesto novo aconteceu entre 13h32Z e a reserva.
                         #                          # Pela 34.2 esta passada NAO procurou trabalho dentro da ilha: rede e sonda (item
                         #                          # 1), fila relida no dado (item 2), o despacho ALTA unico atualizado (item 3),
                         #                          # este fecho (item 4) e o sinal ao Raphael (item 5). ZERO portao, regua, mutacao,
                         #                          # bancada ou secao de contrato nasceu aqui, e nenhum despacho novo (34.5).
                         #                          # O FATO NOVO NAO E DAQUI: a RONDA VOLTOU as 15h0xZ, depois de 67 h, e o numero
                         #                          # da porta TRIPLICOU DE ESCOPO — 12 quedas em TRES raizes entre 19 e 21/12 (duas
                         #                          # com o .htaccess esvaziado para 0 bytes, a mais nova em 21/12 00:25), contra as
                         #                          # 7 de uma raiz so que esta ilha media as 13h16Z. O chamado na HostGator tem 77
                         #                          # dias e deixou de ser sobre uma raiz. E a aquametria e a UNICA raiz viva sem a
                         #                          # cura da porta da 29.4 e sem o contador da 29.4-c: a primeira irma que nao se
                         #                          # levanta sozinha, e por isso o primeiro dos tres custos do foco no despacho.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-21T13:32Z   # A FILA ESTAVA VAZIA E O ACHADO NAO ESTAVA NA FILA: ESTAVA NO LOG.
                         #                          # Segunda passada seguida sem byte de tela pela mesma causa (a primeira foi a de
                         #                          # hoje as 10h16Z), entao a serie da 34.1 e DOIS e a 34.2 NAO dispara — ela pede da
                         #                          # terceira em diante. Por isso esta passada PROCUROU trabalho em vez de escalar, e
                         #                          # achou: a porta caiu 7 vezes em ~70 h com zero commit nosso e zero desembarque na
                         #                          # janela (revisao 237 antes e depois), e o repositorio nao tinha uma linha disso.
                         #                          # O QUE FOI MEDIDO: rede em 200 nas tres passadas da 20.2; /status 237 = manifest
                         #                          # 237 com 9 itens e 9 `ok` (20.4/20.10); 12 de 12 URLs do sitemap servido em 200;
                         #                          # as tres portas da 29.2 em 200 e caminho virgem em 404; `conferir-no-ar.py`
                         #                          # APROVADO; `bancada.py` 91 portoes e 0 falha; `validar-banco.py` APROVADO;
                         #                          # cadencia de recoleta APROVADA (colheita de 17/12, 4 dias de 7, cai em 24/12);
                         #                          # sonda do gov.br em 000 nos 2 enderecos com controle verde (21o veredito igual) e
                         #                          # a porta do WebFetch REMEDIDA 46 dias depois pela 20.3/33: `getaddrinfo
                         #                          # ENOTFOUND`, mesmo veredito de 05/11 — as tres portas daquela parede estao
                         #                          # fechadas. `coletar-oferta.py` em seco: nada a gravar.
                         #                          # O QUE FOI ESCRITO: a copia das cinco curas em dados/consertos.md (20.13), o
                         #                          # acrescimo no despacho ALTA da porta (34.5: nenhum despacho novo) e a releitura
                         #                          # no topo do PROMPT.md. O PAINEL.md NAO foi corrigido de proposito: a 23.1 diz que
                         #                          # quem escreve o painel e a ronda, e ninguem mais — virou item para a Sentinela.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-21T10:28Z   # NADA CONSTRUIVEL E A ILHA SA — A PRIMEIRA PASSADA TRAVADA POR GESTO
                         #                          # desde que 17/12 e 18/12 entregaram tela em QUATRO execucoes. A serie da 34.1 se le
                         #                          # em dois numeros e os dois vao ditos: por BYTE DE TELA e TRES (18/12 19h16Z, 18/12
                         #                          # 16h16Z e esta); por MESMA CAUSA, que e a metade que arma o gatilho, e UM — as duas
                         #                          # de 18/12 nomeiam despacho aberto no proprio cabecalho, e causa diferente nao entra
                         #                          # na mesma serie. LOGO A 34.2 NAO DISPARA (ela pede da terceira em diante na mesma
                         #                          # causa): o despacho ALTA unico foi atualizado pela 34.5, nao pela escalada.
                         #                          # O QUE FOI MEDIDO: rede em 200 nas tres passadas da 20.2; /status 237 = manifest 237;
                         #                          # `conferir-no-ar.py` APROVADO 1.232 afirmacoes e 0 falha; `bancada.py` 91 portoes e 0
                         #                          # falha; cadencia de recoleta APROVADA (colheita de 17/12, 4 dias de 7); sonda do
                         #                          # `*.gov.br` no 21o veredito igual, 403 de politica em 2 de 2 com controle verde.
                         #                          # O FATO NOVO: o `www` ESFRIOU SOZINHO, de 13 de 15 caminhos em 200 (18/12) para 1 de
                         #                          # 15 hoje, sem gesto no meio — a duplicata e sombra de visita (`max-age=7200`) e nao
                         #                          # estrutura, o que FORTALECE a saida (b) daquela noite e mantem fechado o pedido de
                         #                          # gesto que a 34.5 proibiu abrir.
                         #                          # O texto do fecho anterior segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-18T19:34Z   # O DESPACHO NORMAL DOS DOIS HOSTS FECHADO NOS TRES "PRONTO QUANDO", E A
                         #                          # MEDICAO ACHOU A CLASSE MAIOR DO QUE ELA SE DESCREVIA: nao e "so a raiz", sao as
                         #                          # 12 de 12 URLs do sitemap servindo 200 no `www`, e o cache AQUECE POR VISITA —
                         #                          # `/sobre/` respondeu 301 no `www` as 19h18:30Z e 200 as 19h21:5xZ, com o
                         #                          # `Last-Modified` do arquivo no segundo exato do GET que este portao fez no apex.
                         #                          # A camada tem nome lido no HTML servido (Endurance Page Cache) e quem manda o
                         #                          # `www` para o apex e o PHP: o arquivo de cache casa por CAMINHO e e servido
                         #                          # antes dele. ZERO BYTE DE TELA, e a causa vai ao lado pela 34.3: era despacho
                         #                          # aberto desta ilha, e pela 18.5 verificacao vem antes de construcao — nao e
                         #                          # trava humana. Revisao segue 237 (`ferramentas/` nao e item do manifest).
                         #                          # `conferir-no-ar.py` 1.232 afirmacoes e 0 falha, com o bloco `1-bis` novo;
                         #                          # `--autoteste` 185 e 0; bancada 91 portoes e 0 falha.
                         #                          # A HORA SAIU DO `date -u` NA MESMA LINHA DE COMANDO QUE A GRAVA, nunca digitada.
                         #                          # O comentario anterior, do fecho das 16h47Z, segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-18T16:47Z   # O DESPACHO **ALTA** DA RONDA DE HOJE FECHADO INTEIRO (18.2), E A MEDICAO
                         #                          # DESMENTIU A CAUSA QUE ELE SUPUNHA: o veredito de teste de vida nao era reescrito
                         #                          # na recoleta — ele ia embora COM O ANUNCIO que a chave deixou de devolver. O que
                         #                          # se consertou foi o SILENCIO da perda. SEM BYTE DE TELA NOVO, e a causa vai ao lado
                         #                          # pela 34.3: despacho ALTA fura a fila por desenho (18.5), nao e trava humana nem
                         #                          # fila vazia. Revisao 236 -> 237, aplicada as 16:40:42Z, log lido linha por linha:
                         #                          # 9 linhas de item e 9 `ok`, logo ZERO item sem `ok` (20.4/20.10); `/status` 237 =
                         #                          # manifest 237; `conferir-no-ar.py` APROVADO depois da revisao.
                         #                          # A HORA SAIU DO `date -u` NA MESMA LINHA DE COMANDO QUE A GRAVA, nunca digitada.
                         #                          # O comentario anterior, do fecho das 13h52Z, segue abaixo pela 28.4:
                         #                          # ultima_execucao: 2026-12-18T13:52Z   # SEXTA EXECUCAO SEGUIDA COM BYTE DE TELA, e esta e de RECEITA: todo link de compra
                         #                          # que uma FERRAMENTA desta ilha serve passou a carregar o `sub_id_2` DELA (secao 7).
                         #                          # A HORA SAIU DO `date -u` NA MESMA LINHA DE COMANDO QUE A GRAVA, nunca digitada.
                         #                          # O texto anterior, do fecho das 10h55Z de 18/12, segue pela 28.4: QUINTA EXECUCAO SEGUIDA COM BYTE DE TELA, e esta e de
                         #                          # SINAL: a data do CODIGO de uma pagina deixou de sair do
                         #                          # ARQUIVO inteiro do snippet e passa a sair da FATIA que
                         #                          # desenha aquela pagina. CINCO paginas voltaram a publicar
                         #                          # no ar a data que elas TEM — /sobre/, /contato/,
                         #                          # /privacidade/ e /divulgacao-de-afiliados/ em 2026-12-08 e
                         #                          # /peso-maximo-patinete-eletrico/ em 2026-12-10, todas vindas
                         #                          # de 2026-12-17 —, lidas COM e SEM quebra de cache (20.14).
                         #                          # Revisao 229 -> 233, log lido linha por linha: 10 linhas de
                         #                          # item e 10 `ok`, logo ZERO item sem `ok` (20.10); /casca
                         #                          # serve 1.45.3 (20.7). BANCADA 88 portoes, 0 falha; ar
                         #                          # APROVADO; pixel da 32.5 remedido no navegador, 12 de 12.
                         #                          # Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # TERCEIRA EXECUCAO SEGUIDA COM BYTE DE TELA, e esta entrega uma FORMA: a data de `/para-lojas/` deixou de sair do selo de um banco INTEIRO e passou a sair da FATIA de que aquela pagina e feita (`tabela_regra` e `constantes_usadas`, e mais nada da F1). O despacho NORMAL das 14h0xZ FECHADO numa TERCEIRA saida, que nao era nenhuma das duas que ele oferecia: (a) furava a 20.15 pelo outro lado e (b) nao consertava nada. Medido nas duas pontas com quebra de cache: a pagina servia `dateModified: 2026-12-08` as 16h2xZ e serve `2026-12-17` as 16h4xZ, e a mudanca e VERDADEIRA — o codigo que a desenha mudou hoje (selo 1.1.0 -> 1.2.0). Revisao 225 -> 227, aplicada as 16h40Z, log lido linha por linha: 10 linhas de item e 10 aplicado(s), logo ZERO item sem `ok` (20.10); `/casca` serve `rodametria-selo 1.2.0` (20.7). BANCADA: 87 portoes, 0 falhas. E O ACHADO ESTA NUM ARQUIVO QUE JURAVA NAO TER COPIA: o `--conferir` do `gerar-f1.py` tinha a sua propria `sem_selo()` enquanto o docstring da regra afirmava que as duas a chamavam de la — ela teria reprovado este banco AMANHA, pelo campo que nasceu hoje. Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # || ANTERIOR 2026-12-17T10:47Z   # EXECUCAO QUE ENTREGOU NO AR, e a primeira em DEZESSETE passadas: a serie de dezesseis fechos em TRAVADA POR GESTO HUMANO (34.2) terminou aqui, e nao por gesto nenhum — terminou porque a leitura semanal de 16/12 as 20h05Z escreveu tres propostas de aceleracao no PROMPT.md, e a releitura da fila NO DADO achou trabalho que nao depende de gesto humano. BLOCO: item 1 do despacho daquela leitura, banda 11-20 da 12.1 (`patinete eletrico suporta quantos kg`, posicao 11,0). O QUE FOI AO AR: as TRES paginas de familia passaram a servir ancora de miolo PROPRIA para a F3, cada uma nomeando a sua familia, contra a MESMA string generica que as tres serviam ate hoje — medido no ar antes e depois, link de miolo por link de miolo nas 12 URLs. O QUE NAO FOI TOCADO, de proposito: o <title>, a description, o H1 e o corpo da propria F3, que esta em 8,0 com 47 impressoes e a 12.1 proibe mexer em pagina que sobe — 47 impressoes protegidas para nao perseguir 3. Revisao 220 -> 223, conferida no ar as 10h41Z. BANCADA DEPOIS DE CONSTRUIR (secao 8): 86 portoes, 2 falhas, as DUAS pre-existentes e medidas na arvore limpa ANTES desta passada (idade de coleta acima do teto de 7 dias). Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # O valor anterior: 2026-12-16T19:25Z   # DECIMA SEXTA execucao seguida fechada em TRAVADA POR GESTO HUMANO (34.2). Zero byte de tela, de proposito: fila relida NO DADO e VAZIA, ilha SA (/wp-json/rodametria/v1/status 220 = manifest 220, 12 URLs no sitemap servido contadas por <loc>), zero portao, zero regua, zero bancada e zero secao de contrato. O FATO NOVO E O DESFECHO DO DE TRES HORAS ATRAS: o silencio QUEBROU E FECHOU DE NOVO dentro de uma passada — a janela de mesma causa voltou a estar VAZIA (2h54m entre o fecho das 16h23Z e esta reserva, zero commit de terceiro), e com isso 16/12 vira o QUARTO DIA DE FABRICA INTEIRO da serie (4+4+4+4).
                         #                          # O valor anterior, do fecho das 16h17Z de hoje: 2026-12-16T16:22Z
                         #                          # O comentario anterior: DECIMA QUINTA execucao seguida fechada em TRAVADA POR GESTO HUMANO (34.2), na passada em que o silencio quebrou e a ronda da robometria trouxe cinco achados para ilha que a 1.2 proibe de tocar.
                         #                          # O valor anterior, do fecho das 13h16Z de hoje: 2026-12-16T13:24Z
                         #                          # O comentario anterior: DECIMA QUARTA execucao seguida fechada em TRAVADA POR GESTO HUMANO (34.2), com a sonda da parede reaberta medida contra fontes/fontes.json e sha256 batendo em 2 de 2.
                         #                          # O valor anterior, do fecho de 15/12: 2026-12-15T19:22Z
                         #                          # O comentario anterior: DECIMA PRIMEIRA execucao seguida fechada em TRAVADA POR GESTO HUMANO (34.2), com a proporcao da 31.1 chegando a `0 EM 10`.
                         #                          # ultima_execucao: 2026-12-15T13:21Z   # DECIMA execucao seguida fechada em TRAVADA POR GESTO HUMANO (34.2). Zero byte de tela, de proposito e nao por falta de tentativa: a fila de construcao foi relida NO DADO e esta vazia, a ilha esta sa (/status 220 = manifest 220, 12 URLs no sitemap servido) e as duas paredes de egresso deram o DECIMO veredito igual. A hora saiu do `date -u` na mesma linha de comando que a grava.
                         #                          # NONA execucao seguida sem um byte de tela, e a PRIMEIRA
                         #                          # da serie cuja janela de "mesma causa" esta VAZIA: entre o
                         #                          # fecho de ontem (`c62282d`, 19h23Z) e a reserva de hoje
                         #                          # (`5707541`, 10h16Z) o `main` recebeu ZERO commit de
                         #                          # terceiro — 14h53m em que nada se moveu no Arquipelago.
                         #                          # A HORA SAIU DO `date -u` NA MESMA LINHA DE COMANDO QUE A
                         #                          # GRAVA, nunca digitada.
                         #                          # O comentario anterior, do fecho de 14/12 19h21Z:
                         #                          # OITAVA execucao seguida sem um byte de tela, a QUARTA de
                         #                          # hoje, pela mesma causa: a fila de construcao esta vazia,
                         #                          # relida NO DADO nesta passada, e o unico bloco que sobra
                         #                          # (o 5) espera um arquivo que a 17.1 nao deixa a Fundacao
                         #                          # escrever. A hora saiu do `date -u` na mesma linha de
                         #                          # comando que a grava, nunca digitada.
                         #                          # O comentario anterior, do fecho das 16h2xZ:
                         #                          # TRAVADA POR GESTO HUMANO (34.2 item 4).
                         #                          # SETIMA execucao seguida sem um byte de tela, a TERCEIRA
                         #                          # de hoje, pela mesma causa: a fila de construcao esta
                         #                          # vazia, relida NO DADO nesta passada, e o unico bloco que
                         #                          # sobra e o 5, que depende da `pauta.md` que a 17.1 poe fora
                         #                          # da Fundacao. A serie, do mais novo para o mais velho:
                         #                          # 11/12 10h16Z, 13h34Z, 16h16Z, 19h16Z, 14/12 10h16Z,
                         #                          # 13h16Z e esta; ela para em 10/12 19h16Z.
                         #                          # A JANELA DESTA VEZ NAO ESTAVA VAZIA, e por isso a regua
                         #                          # foi aplicada e nao suposta: entre o fecho das 13h21Z
                         #                          # (`54b06ea`) e a reserva das 16h16Z (`934f6af`) o `main`
                         #                          # recebeu DOIS commits, os dois da Sentinela — a ronda
                         #                          # tecnica da clubedomosaico (`ac4ff2f`) e a secao do
                         #                          # MAOS-LOG.md dela (`2f5e26e`) —, e NENHUM DOS DOIS E GESTO:
                         #                          # nao tocam esta ilha, e o proprio log fecha dizendo que
                         #                          # nada foi publicado e nenhuma ilha foi reservada.
                         #                          # Esta passada NAO procurou trabalho dentro da ilha e NAO
                         #                          # pegou outra ilha (34.4): fez a rede da 20.2, a sonda da
                         #                          # 20.16, a releitura da fila no dado e UM despacho ALTA
                         #                          # atualizado. ZERO portao, ZERO regua, ZERO mutacao, ZERO
                         #                          # bancada e ZERO secao de contrato nasceram aqui.
                         #                          # O comentario anterior, do fecho das 13h21Z:
                         #                          # ultima_execucao: 2026-12-14T13:21Z   # TRAVADA POR GESTO HUMANO (34.2 item 4).
                         #                          # SEXTA execucao seguida sem um byte de tela, a SEGUNDA
                         #                          # de hoje, pela mesma causa: a fila de construcao esta
                         #                          # vazia, relida NO DADO nesta passada, e o unico bloco
                         #                          # que sobra e o 5, que depende da `pauta.md` que a 17.1
                         #                          # poe fora da Fundacao. A serie, do mais novo para o mais
                         #                          # velho: 11/12 10h16Z, 13h34Z, 16h16Z, 19h16Z, 14/12
                         #                          # 10h16Z e esta; ela para em 10/12 19h16Z.
                         #                          # Esta passada NAO procurou trabalho dentro da ilha e NAO
                         #                          # pegou outra ilha (34.4): fez a rede da 20.2, a sonda da
                         #                          # 20.16, a releitura da fila e a atualizacao do DESPACHO
                         #                          # UNICO ALTA de `dados/despachos.md` (34.5). ZERO portao,
                         #                          # regua, mutacao, bancada ou secao de contrato nasceram.
                         #                          # O numero novo: 61 despachos abertos e 9 ALTA, contra o
                         #                          # 62 e 10 que a entrada de tres horas atras afirma.
                         #                          # E O COMENTARIO QUE ESTE SUBSTITUI ESTAVA VENCIDO, dito
                         #                          # porque e a cicatriz da secao 4 no proprio cabecalho: ele
                         #                          # dizia "QUARTA execucao seguida ... as quatro de hoje
                         #                          # (10h16Z, 13h34Z, 16h16Z e esta)", que e a serie de 11/12,
                         #                          # com o VALOR ja trocado para 2026-12-14T10:22Z. A passada
                         #                          # das 10h16Z atualizou o numero e deixou a prosa de tres
                         #                          # dias atras descrevendo-o. O texto dele segue abaixo (28.4).
                         #                          # A HORA SAIU DO `date -u` NA MESMA LINHA DE COMANDO QUE A
                         #                          # GRAVA, nunca digitada.
                         #                          # O valor anterior, da passada das 10h16Z de 14/12:
                         #                          # ultima_execucao: 2026-12-14T10:22Z   # TRAVADA POR GESTO HUMANO (34.2 item 4).
                         #                          # QUARTA execucao seguida sem um byte de tela, as quatro
                         #                          # de hoje (10h16Z, 13h34Z, 16h16Z e esta), pela mesma
                         #                          # causa: a fila de construcao esta vazia, relida NO DADO
                         #                          # nesta passada, e o unico bloco que sobra e o 5, que
                         #                          # depende da `pauta.md` que a 17.1 poe fora da Fundacao.
                         #                          # Esta passada NAO procurou trabalho dentro da ilha e NAO
                         #                          # pegou outra ilha (34.4): fez a rede da 20.2, a sonda da
                         #                          # 20.16, a releitura da fila e a atualizacao do DESPACHO
                         #                          # UNICO ALTA de `dados/despachos.md` (34.5). ZERO portao,
                         #                          # regua, mutacao, bancada ou secao de contrato nasceram.
                         #                          # O numero novo: `n/d` nas tres colunas de indexacao ha
                         #                          # SEIS leituras semanais seguidas.
                         #                          # A HORA SAIU DO `date -u` NA MESMA LINHA DE COMANDO QUE A
                         #                          # GRAVA, nunca digitada.
                         #                          # O valor anterior, da passada das 16h16Z:
                         #                          # 2026-12-11T16:47Z — O DESPACHO DA RONDA DE 11/12 INTEIRO
                         #                          # NUMA PASSADA SO (18.2): quatro itens, um ALTA. O item 1
                         #                          # era o que travava TODA gravacao de teste de vida nesta
                         #                          # ilha — fixture que contava com um anuncio REAL continuar
                         #                          # vazio —, e as 20 leituras da ronda entraram num comando:
                         #                          # 19 -> 39 com veredito sobre 86 publicados. Bancada em 86
                         #                          # portoes e 0 falha, revisao 220. ZERO BYTE DE TELA, dito
                         #                          # pela 31.1 em vez de maquiado, e a serie da 34.1 chegou a
                         #                          # TRES com a escalada FEITA no despacho unico da 34.5. O
                         #                          # detalhe inteiro esta no `bloco_atual` e no REGISTRO.md.
                         #                          # A HORA SAIU DO `date -u` NA MESMA LINHA DE COMANDO QUE A
                         #                          # GRAVA, nunca digitada.
executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 2026-12-30T10:42Z. A reserva foi escrita as 10h16Z e RENOVADA pela 1.1 as 10h38Z: o bloco mexeu em regra de fatia, gerador de data, espelho do manifest, snippet e dois portoes, e a bancada desta ilha passa de 40 minutos sozinha. A HORA SAIU DO `date -u` NA MESMA LINHA DE COMANDO QUE A GRAVA, nunca digitada.
                         # A reserva foi escrita as 19h16Z, PRIMEIRA acao da passada e com zero
                         # trabalho de ilha antes dela, e RENOVADA as 19h38Z pela 1.1, porque o
                         # bloco passou de 40 minutos. A HORA SAIU DO `date -u` NA MESMA LINHA DE
                         # COMANDO QUE A GRAVA, nunca digitada.
                         # (o campo abaixo e o comentario da reserva, mantido pela 28.4)
                         # executando_desde: 2026-12-29T19:38Z   # RESERVA DESTA EXECUCAO (passo 5 da secao 1), PRIMEIRA acao da
                         # passada e com zero trabalho de ilha antes dela. A HORA SAIU DO
                         # `date -u` NA MESMA LINHA DE COMANDO QUE A GRAVA, nunca digitada.
                         # Pela 1.1, se o bloco passar de 40 minutos este campo e reescrito no
                         # proximo commit. O comentario anterior segue abaixo pela 28.4:
                         # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 2026-12-29T16:54Z.
                         # A reserva foi escrita as 16h16Z, PRIMEIRA acao da passada e com zero
                         # trabalho de ilha antes dela, e RENOVADA as 16:38Z pela 1.1, porque o
                         # bloco passou de 40 minutos. A HORA SAIU DO `date -u` NA MESMA LINHA DE
                         # COMANDO QUE A GRAVA, nunca digitada.
                         # PELA 1.1 (bloco que passa de 40 minutos reescreve o campo). Passo 5 da
                         # secao 1), PRIMEIRA acao desta passada e com zero trabalho de ilha
                         # antes dela. A HORA SAIU DO `date -u` NA MESMA LINHA DE COMANDO QUE A
                         # GRAVA, nunca digitada. O comentario anterior segue abaixo pela 28.4:
                         # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 2026-12-29T13:33Z.
                         # A reserva foi escrita as 13h16Z, PRIMEIRA acao da passada e com zero
                         # trabalho de ilha antes dela. A passada NAO cruzou 40 minutos, entao a
                         # 1.1 nao pediu renovacao: reserva as 13h16Z, commit do canal as 13h29Z
                         # e este fecho. A HORA SAIU DO `date -u` NA MESMA LINHA DE COMANDO QUE A
                         # GRAVA, nunca digitada.
                         # O comentario anterior segue abaixo pela 28.4:
                         # executando_desde: 2026-12-29T13:16Z   # RESERVA desta execucao (passo 5 da secao 1, via 1.2 passo 2),
                         # escrita como PRIMEIRA acao da passada e com zero trabalho de ilha antes
                         # dela. A hora saiu do `date -u` na mesma linha de comando que a grava,
                         # nunca digitada. Se a passada cruzar 40 minutos ela e RENOVADA pela 1.1
                         # no commit do meio, e nao por relogio parado.
                         # O comentario anterior segue abaixo pela 28.4:
                         # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as
                         # 2026-12-29T11:5xZ. A reserva foi escrita as 10h16Z, PRIMEIRA acao da
                         # passada e com zero trabalho antes dela, e a passada passou de 40
                         # minutos: ela foi RENOVADA pela 1.1 nos commits do meio (a recoleta,
                         # o conserto do portao e este fecho), e nao por relogio parado. O que
                         # alongou a passada NAO foi o bloco — foi ESPERAR a trava 2 da cura da
                         # porta vencer, uma hora inteira, porque a ilha caiu debaixo do
                         # desembarque e a unica alavanca que esta nuvem tem sem o token do Sync
                         # e estar la no primeiro instante em que a cura pode tentar de novo.
                         # O comentario anterior segue abaixo pela 28.4:
                         # executando_desde: 2026-12-29T10:16Z   # RESERVA desta execucao (passo 5 da secao 1, via 1.2 passo 2),
                         #                          # escrita como PRIMEIRA acao e com zero trabalho antes dela. A hora
                         #                          # saiu do `date -u` na mesma linha de comando que a grava.
                         # O comentario anterior segue abaixo pela 28.4:
                         # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as
                         #                          # 2026-12-28T19:2xZ. A reserva foi escrita as 19h16Z, PRIMEIRA acao
                         # da passada e com zero trabalho antes dela, e NAO precisou ser
                         # renovada: o bloco coube em menos de 40 minutos.
                         # O comentario anterior segue abaixo pela 28.4:
                         # executando_desde: 2026-12-28T19:16Z   # RESERVA desta execucao (passo 5 da secao 1, via 1.2 passo 2),
                         #                          # escrita como PRIMEIRA acao e com zero trabalho antes dela. A hora
                         #                          # saiu do `date -u` na mesma linha de comando que a grava.
                         #                          # O comentario anterior segue abaixo pela 28.4:
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as
                         #                          # 2026-12-28T16:55Z. A reserva foi escrita as 16h16Z, PRIMEIRA acao da
                         #                          # passada, e o bloco cabe em menos de 40 minutos de trabalho — o que
                         #                          # alongou a passada foi ESPERAR o cron vencer (20.6: ele roda por
                         #                          # visita E quando devido, e o anterior fora as 16:17:18, logo o
                         #                          # proximo so venceu as 16:40:09, com 13 GET na home entre os dois).
                         #                          # O comentario anterior segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-28T16:16Z   # RESERVA desta execucao (passo 5 da secao 1, via 1.2
                         #                          # passo 2), escrita como PRIMEIRA acao e com zero trabalho antes dela.
                         #                          # A hora saiu do `date -u` na mesma linha de comando que a grava.
                         #                          # O comentario anterior segue abaixo pela 28.4:
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 2026-12-28T13:24Z.
                         #                          # A reserva foi escrita as 2026-12-28T13:16Z e NAO precisou ser
                         #                          # renovada pela 1.1: a passada inteira cabe em menos de 40 minutos,
                         #                          # porque pela 34.2 ela nao procura trabalho dentro da ilha.
                         #                          # A reserva era de 2026-12-28T10:16Z (commit b74ec88), PRIMEIRA acao da
                         #                          # passada e zero trabalho antes dela. O BLOCO NAO PASSOU DE 40 MINUTOS,
                         #                          # entao nao houve renovacao pela 1.1 — a hora saiu do `date -u` na mesma
                         #                          # linha de comando que a grava, e os minutos foram CONTADOS contra a
                         #                          # reserva, nunca estimados.
                         #                          # O valor anterior segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-28T10:16Z   # RESERVA DESTA EXECUCAO (passo 5 da secao 1), PRIMEIRA acao
                         #                          # da passada e zero trabalho antes dela.
                         #                          # O valor anterior segue abaixo pela 28.4:
                         #                          # executando_desde: null   # LIMPO no fecho da execucao anterior (passo 7 da secao 1), as
                         #                          # 2026-12-25T19:33Z. A reserva era de 2026-12-25T19:17Z (commit
                         #                          # 3bff59f), PRIMEIRA acao da passada e zero trabalho antes dela.
                         #                          # (O ASSUNTO DAQUELE COMMIT DIZ `19h16Z` e o campo diz `19:17Z`: o
                         #                          # assunto foi escrito antes de o `date -u` responder, e quem vale e o
                         #                          # campo, que saiu do comando. Vai dito para ninguem ler dois minutos
                         #                          # como duas reservas.)
                         #                          # O BLOCO DUROU 15 MINUTOS, entao NAO passou dos 40 e nao houve
                         #                          # renovacao pela 1.1 — a hora saiu do `date -u` na mesma linha de
                         #                          # comando que a grava, e os minutos foram CONTADOS contra a reserva.
                         #                          # O valor anterior segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-25T19:17Z   # RESERVA DESTA EXECUCAO (passo 5 da secao 1), PRIMEIRA acao da
                         #                          # passada e zero trabalho antes dela. A hora saiu do `date -u` na mesma
                         #                          # linha de comando que a grava, nunca digitada.
                         #                          # O valor anterior segue abaixo pela 28.4:
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as
                         #                          # 2026-12-25T16:48Z. A reserva era de 2026-12-25T16:16Z (commit
                         #                          # e6e3ac2), PRIMEIRA acao da passada e zero trabalho antes dela.
                         #                          # O BLOCO DUROU 32 MINUTOS, entao NAO passou dos 40 e nao houve
                         #                          # renovacao pela 1.1 — a hora saiu do `date -u` na mesma linha de
                         #                          # comando que a grava, e os minutos foram CONTADOS contra a reserva,
                         #                          # nunca estimados.
                         #                          # O valor anterior segue abaixo pela 28.4:
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 2026-12-25T13:25Z.
                         #                          # A reserva era de 2026-12-25T13:16Z (commit 1bfb76e), PRIMEIRA acao da
                         #                          # passada e zero trabalho antes dela. O bloco NAO passou de 40 minutos
                         #                          # (13h16Z -> 13h4xZ), entao nao houve renovacao pela 1.1.
                         #                          # A hora saiu do `date -u` na mesma linha de comando que a grava.
                         #                          # O comentario anterior segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-25T13:16Z   # RESERVA desta execucao (passo 5 da secao 1), PRIMEIRA acao
                         #                          # da passada e zero trabalho antes dela. A hora saiu do `date -u` na
                         #                          # mesma linha de comando que a grava. A ilha estava LIVRE: campo em
                         #                          # `null` desde o fecho de 10h28Z e ultimo commit na pasta da ilha em
                         #                          # 2026-12-25 10:30Z (f33144e), ~2h46m atras — fora da janela de 40
                         #                          # minutos da 1.1, que nem precisou ser consultada porque `null` ja
                         #                          # prova que nenhum bloco da Fundacao estava em andamento.
                         #                          # O comentario anterior segue abaixo pela 28.4:
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 2026-12-25T10:28Z.
                         #                          # A reserva era de 2026-12-25T10:16Z (commit 1aff638), PRIMEIRA acao da
                         #                          # passada e zero trabalho antes dela. O bloco NAO passou de 40 minutos
                         #                          # (10h16Z -> 10h4xZ), entao nao houve renovacao pela 1.1.
                         #                          # A hora saiu do `date -u` na mesma linha de comando que a grava.
                         #                          # O comentario anterior segue abaixo pela 28.4:
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 2026-12-24T19:31Z.
                         #                          # A reserva era de 2026-12-24T19:16Z (commit f54a0eb), PRIMEIRA
                         #                          # acao da passada e zero trabalho antes dela. O bloco NAO passou de 40
                         #                          # minutos (19h16Z -> 19h3xZ), entao nao houve renovacao pela 1.1.
                         #                          # A hora saiu do `date -u` na mesma linha de comando que a grava.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-24T19:16Z   # RESERVA desta execucao (passo 5 da secao 1), PRIMEIRA acao da
                         #                          # passada e zero trabalho antes dela. A ilha estava com
                         #                          # `executando_desde: null` e o ultimo commit da pasta era de 16h32Z,
                         #                          # ~2h44m atras: sem execucao viva pela 1.1. Hora do `date -u` na mesma
                         #                          # linha de comando que a grava, nunca digitada.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 2026-12-24T16:31Z.
                         #                          # A reserva era de 2026-12-24T16:16Z (commit d3f229a), PRIMEIRA acao da
                         #                          # passada e zero trabalho antes dela. O bloco NAO passou de 40 minutos,
                         #                          # entao nao houve renovacao pela 1.1. A hora saiu do `date -u` na mesma
                         #                          # linha de comando que a grava, nunca digitada.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-24T16:16Z   # RESERVA desta execucao (passo 5 da secao 1), PRIMEIRA acao da
                         #                          # passada e zero trabalho antes dela. A ilha estava com
                         #                          # `executando_desde: null` e o ultimo commit da pasta era de 14h47Z,
                         #                          # ~89 minutos atras: sem execucao viva pela 1.1. Hora do `date -u` na
                         #                          # mesma linha de comando que a grava, nunca digitada.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 2026-12-24T14:46Z.
                         #                          # A reserva era de 2026-12-24T13:16Z (commit daeb3af), PRIMEIRA acao da
                         #                          # passada e zero trabalho antes, e foi RENOVADA as 13h37Z pela 1.1 porque
                         #                          # o bloco passou de 40 minutos: TRES desembarques e tres esperas do cron
                         #                          # de 30 minutos (243 as 13h40, 244 as 14h09, 246 as 14h40).
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-24T13:37Z   # RESERVA RENOVADA pela 1.1, porque este bloco PASSOU DE 40
                         #                          # MINUTOS: a reserva original e de 2026-12-24T13:16Z (commit daeb3af) e o
                         #                          # bloco mexeu em referencia, gerador, snippet, constante, datas de codigo e
                         #                          # manifest, e espera o cron de 30 minutos da revisao 243 (`ultimo` de
                         #                          # 13:21:53, logo o proximo vencimento e ~13:51:53 pela 20.9). Hora do
                         #                          # `date -u` na mesma linha que a grava.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-24T13:16Z   # RESERVA desta execucao (passo 5 da secao 1 / 1.2 item 2), PRIMEIRA
                         #                          # acao da passada e zero trabalho antes dela. Hora do `date -u` na mesma
                         #                          # linha que a grava. A anterior foi LIMPA no fecho das 11h19Z de hoje.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 2026-12-24T11:19Z.
                         #                          # A reserva era de 2026-12-24T10:16Z (commit c03ebaa), PRIMEIRA acao da passada
                         #                          # e zero trabalho antes, e foi RENOVADA as 11h08Z pela 1.1 porque o bloco passou
                         #                          # de 40 minutos — dois desembarques e a espera do cron de 30 minutos.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-24T11:08Z   # RESERVA RENOVADA pela 1.1, porque este bloco PASSOU DE 40
                         #                          # MINUTOS: a reserva original e de 2026-12-24T10:16Z (commit c03ebaa) e o
                         #                          # bloco mexeu em snippet, portao novo, quatro mutacoes, DUAS recoletas da
                         #                          # loja, vitrine, manifest e DOIS desembarques — mais a espera do cron de 30
                         #                          # minutos da revisao 241. Hora do `date -u` na mesma linha que a grava.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-24T10:16Z   # RESERVA desta execucao (passo 5 da secao 1 / 1.2 item 2), PRIMEIRA
                         #                          # acao da passada e zero trabalho antes. Hora do `date -u` na mesma linha
                         #                          # de comando que a grava, nunca digitada. A cauda do fecho anterior NAO
                         #                          # fica pendurada sob esta linha: vai inteira para a cadeia da 28.4 abaixo.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 2026-12-23T19:24Z. A
                         #                          # reserva era de 2026-12-23T19:16Z (commit 356b7aa), PRIMEIRA acao da
                         #                          # passada e zero trabalho antes; NAO foi renovada, porque o bloco NAO
                         #                          # passou de 40 minutos — a 34.2 faz cinco itens e nada alem.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-23T19:16Z   # RESERVA desta execucao (passo 5 da secao 1 / 1.2 item 2), PRIMEIRA
                         #                          # acao da passada e zero trabalho antes. Hora do `date -u` na mesma linha
                         #                          # de comando que a grava, nunca digitada. A cauda do fecho anterior NAO
                         #                          # fica pendurada sob esta linha: vai inteira para a cadeia da 28.4 abaixo.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 2026-12-23T16:25Z. A
                         #                          # reserva era de 2026-12-23T16:16Z (commit e89f640), PRIMEIRA acao da
                         #                          # passada e zero trabalho antes; NAO foi renovada, porque o bloco NAO
                         #                          # passou de 40 minutos — a 34.2 faz cinco itens e nada alem.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-23T16:16Z   # RESERVA desta execucao (passo 5 da secao 1 / 1.2 item 2), PRIMEIRA
                         #                          # acao da passada e zero trabalho antes. Hora do `date -u` na mesma linha
                         #                          # de comando que a grava, nunca digitada. A cauda do fecho anterior NAO
                         #                          # fica pendurada sob esta linha: vai inteira para a cadeia da 28.4 abaixo.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 2026-12-23T13:25Z. A
                         #                          # reserva era de 2026-12-23T13:16Z (commit 7ece410), PRIMEIRA acao da
                         #                          # passada e zero trabalho antes; NAO foi renovada, porque o bloco NAO
                         #                          # passou de 40 minutos — a 34.2 faz cinco itens e nada alem.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-23T13:16Z   # RESERVA desta execucao (passo 5 da secao 1 / 1.2 item 2), PRIMEIRA
                         #                          # acao da passada e zero trabalho antes. Hora do `date -u` na mesma linha
                         #                          # de comando que a grava, nunca digitada. A cauda do fecho anterior NAO
                         #                          # fica pendurada sob esta linha: vai inteira para a cadeia da 28.4 abaixo.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 2026-12-23T10:24Z. A
                         #                          # reserva era de 2026-12-23T10:16Z (commit de5a677), PRIMEIRA acao da
                         #                          # passada e zero trabalho antes; NAO foi renovada, porque o bloco NAO
                         #                          # passou de 40 minutos — a 34.2 faz cinco itens e nada alem.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-23T10:16Z   # RESERVA desta execucao (passo 5 da secao 1 / 1.2 item 2), PRIMEIRA
                         #                          # acao da passada e zero trabalho antes. Hora do `date -u` na mesma linha
                         #                          # de comando que a grava, nunca digitada. A cauda do fecho anterior NAO
                         #                          # fica pendurada sob esta linha: vai inteira para a cadeia da 28.4 abaixo.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 2026-12-22T19:28Z.
                         #                          # A reserva era de 2026-12-22T19:16Z (commit 66d382e), PRIMEIRA acao da passada e
                         #                          # zero trabalho antes; NAO foi renovada, porque o bloco NAO passou de 40 minutos
                         #                          # — a 34.2 faz cinco itens e nada alem. A cadeia da 28.4 foi mantida inteira no
                         #                          # proprio commit da reserva, e nenhuma cauda ficou pendurada sob a linha.
                         #                          # Hora do `date -u` na mesma linha de comando que a grava, nunca digitada.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-22T19:16Z   # RESERVA desta execucao (passo 5 da secao 1 / 1.2 item 2), PRIMEIRA
                         #                          # acao da passada e zero trabalho antes. Hora do `date -u` na mesma linha
                         #                          # de comando que a grava, nunca digitada. A cauda do fecho anterior NAO
                         #                          # fica pendurada sob esta linha: vai inteira para a cadeia da 28.4 abaixo,
                         #                          # que e o defeito que a nota de 13h25Z deste mesmo campo registra.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 2026-12-22T16:23Z. A
                         #                          # reserva era de 2026-12-22T16:16Z (commit 7ca528f), PRIMEIRA acao da
                         #                          # passada e zero trabalho antes; NAO foi renovada, porque o bloco NAO
                         #                          # passou de 40 minutos — a 34.2 faz cinco itens e nada alem. A cauda do
                         #                          # fecho anterior NAO ficou pendurada sob a reserva desta vez: a cadeia da
                         #                          # 28.4 foi mantida inteira no proprio commit da reserva, que e o defeito
                         #                          # que a nota de 13h25Z registra ter cometido em b1f48a2.
                         #                          # Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # O texto da reserva segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-22T16:16Z   # RESERVA desta execucao (passo 5 da secao 1 / 1.2 item 2), PRIMEIRA
                         #                          # acao da passada e zero trabalho antes. Hora do `date -u` na mesma
                         #                          # linha de comando que a grava, nunca digitada. A cauda do fecho
                         #                          # anterior NAO fica pendurada sob esta linha: ela vai inteira para a
                         #                          # cadeia da 28.4 abaixo, que e o defeito que a nota de 13h25Z deste
                         #                          # mesmo campo registra ter cometido na reserva de b1f48a2.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # executando_desde: null   # LIMPO no fecho da execucao de 13h16Z (passo 7 da secao 1), as 2026-12-22T13:25Z. A
                         #                          # reserva era de 2026-12-22T13:16Z (commit b1f48a2), PRIMEIRA acao da
                         #                          # passada e zero trabalho antes; NAO foi renovada, porque o bloco NAO
                         #                          # passou de 40 minutos — a 34.2 faz cinco itens e nada alem. Hora do
                         #                          # `date -u` na mesma linha de comando que a grava, nunca digitada.
                         #                          # NOTA DE METODO DESTA PASSADA, porque o defeito foi meu e vai dito: o
                         #                          # commit da reserva (b1f48a2) trocou SO A PRIMEIRA LINHA deste campo e
                         #                          # deixou a cauda do fecho anterior pendurada sob ela — o mesmo rabo
                         #                          # orfao que o comentario de `piso` ja registra ter sido removido uma
                         #                          # vez. A cadeia da 28.4 foi remontada aqui no fecho, com a linha de
                         #                          # 10h24Z recuperada do commit 8020958 e nao reescrita de cabeca.
                         #                          # O texto da reserva segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-22T13:16Z   # reserva desta execucao (passo 5 da secao 1 / 1.2 item 2), hora do `date -u` na mesma linha de comando que a grava
                         #                          # O texto anterior a ela segue abaixo pela 28.4:
                         #                          # executando_desde: null   # LIMPO no fecho da execucao de 10h16Z (passo 7 da secao 1), as 2026-12-22T10:24Z. A
                         #                          # reserva era de 2026-12-22T10:16Z (commit 40bcaa1), PRIMEIRA acao da
                         #                          # passada e zero trabalho antes; NAO foi renovada, porque o bloco NAO
                         #                          # passou de 40 minutos — a 34.2 faz cinco itens e nada alem, e isso cabe
                         #                          # em minutos. Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # O texto da reserva segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-22T10:16Z   # RESERVA desta execucao (passo 5 da secao 1), hora do `date -u` na mesma linha de comando que a grava. O comentario original deste campo: LIMPO no fecho da execucao anterior (passo 7 da secao 1), as 2026-12-21T19:22Z. A
                         #                          # reserva era de 2026-12-21T19:17Z (commit fb42b3e), PRIMEIRA acao da
                         #                          # passada e zero trabalho antes; NAO foi renovada, porque o bloco NAO
                         #                          # passou de 40 minutos — a 34.2 faz cinco itens e nada alem, e isso cabe
                         #                          # em minutos. Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # O texto da reserva segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-21T19:17Z   # RESERVA da execucao das 19h17Z de 21/12 (passo 5 da secao 1),
                         #                          # PRIMEIRA acao desta passada e zero trabalho antes dela. Hora do `date -u` na
                         #                          # mesma linha de comando que a grava, nunca digitada. A passada anterior fechou
                         #                          # as 16h22Z em TRAVADA POR GESTO HUMANO com a serie da 34.1 em TRES; se esta
                         #                          # fechar sem tela pela mesma causa, ela e a QUARTA e faz os cinco itens da 34.2
                         #                          # e nada alem.
                         #                          # O texto do fecho anterior segue abaixo pela 28.4:
                         #                          # executando_desde: null   # LIMPO no fecho daquela execucao (passo 7 da secao 1), as 2026-12-21T16:22Z. A reserva era de
                         #                          # 2026-12-21T16:16Z (commit 7211231), PRIMEIRA acao da passada e zero trabalho
                         #                          # antes; NAO foi renovada, porque o bloco NAO passou de 40 minutos — a 34.2
                         #                          # faz cinco itens e nada alem, e isso cabe em minutos. Hora do `date -u` na
                         #                          # mesma linha de comando que a grava.
                         #                          # O texto da reserva segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-21T16:16Z   # RESERVA da execucao das 16h16Z (passo 5 da secao 1), PRIMEIRA acao desta
                         #                          # passada e zero trabalho antes dela. Ilha em FOCO pela 1.2 (`foco.md` nomeia a
                         #                          # rodametria), achada com `executando_desde: null` — e com null a 1.1 diz que nao ha
                         #                          # bloco da Fundacao vivo, entao nao houve reserva vencida para o git desempatar.
                         #                          # Conferido antes (passo 1): `git fetch origin main` feito, zero branch `claude/*` a
                         #                          # frente do main e zero PR aberto. Nenhum dos 9 despachos ALTA abertos e de ilha no ar
                         #                          # e QUEBRADA fora do foco, entao a excecao da 1.2 nao dispara e o foco manda sozinho.
                         #                          # Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # executando_desde: null   # LIMPO no fecho daquela execucao (passo 7 da secao 1), as 2026-12-21T13:32Z. A reserva era de
                         #                          # 2026-12-21T13:16Z (commit 129898a), PRIMEIRA acao e zero trabalho antes, e foi
                         #                          # RENOVADA uma vez as 13h31Z pela 1.1, quando o bloco se aproximou dos 40 minutos.
                         #                          # Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # O texto anterior segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-21T13:31Z   # RENOVADA pela 1.1 (o bloco passou de 40 minutos): a reserva desta execucao
                         #                          # e de 2026-12-21T13:16Z (commit 129898a), PRIMEIRA acao e zero trabalho antes.
                         #                          # Renovar e uma linha, e e o que faz a proxima execucao nao precisar do git para saber.
                         #                          # Ilha em FOCO pela 1.2 (`foco.md` nomeia a rodametria), achada com `executando_desde: null`
                         #                          # — e com null a 1.1 diz que nao ha bloco da Fundacao vivo, entao nao houve reserva vencida
                         #                          # para o git desempatar. Conferido antes: zero branch `claude/*` a frente do main e zero PR
                         #                          # aberto (passo 1). Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # O comentario do fecho anterior segue abaixo pela 28.4:
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 2026-12-21T10:28Z. A reserva
                         #                          # era de 2026-12-21T10:16Z (commit 855593a), PRIMEIRA acao da passada e zero trabalho antes;
                         #                          # e NAO foi renovada, porque o bloco NAO passou de 40 minutos: 12 minutos de relogio
                         #                          # entre a reserva e este fecho, medidos com `date -u`, apesar de o portao de ar ter
                         #                          # rodado inteiro dentro deles. A 1.1 so manda renovar quando passa, e nao passou.
                         #                          # Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # O comentario da reserva segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-21T10:16Z   # RESERVA DESTA EXECUCAO (passo 5 da secao 1), PRIMEIRA acao e zero trabalho antes.
                         #                          # Ilha em FOCO pela 1.2 (`foco.md` nomeia a rodametria), achada com `executando_desde: null`
                         #                          # — e com null a 1.1 diz que nao ha bloco da Fundacao vivo, entao nao houve reserva vencida
                         #                          # para o git desempatar. Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # O comentario do fecho anterior segue abaixo pela 28.4:
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 2026-12-18T19:34Z. A reserva
                         #                          # era de 2026-12-18T19:16Z (commit 38735eb) e foi RENOVADA uma vez pela 1.1, as
                         #                          # 19h31Z, no commit do portao. Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # O comentario da renovacao segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-18T19:31Z   # RESERVA RENOVADA PELA 1.1 as 2026-12-18T19:31Z, porque o bloco passou de 40 minutos:
                         #                          # o portao de ar desta ilha sozinho leva mais de 20 minutos (1.232 afirmacoes, 15
                         #                          # caminhos lidos tambem no host alternativo) e a bancada roda depois dele. Renovar e
                         #                          # uma linha, e e o que faz a proxima execucao nao precisar do git para saber que ha
                         #                          # bloco vivo. Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # O comentario da reserva original segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-18T19:16Z   # RESERVA DESTA EXECUCAO (passo 5 da secao 1), PRIMEIRA acao e zero trabalho antes.
                         #                          # Ilha em FOCO pela 1.2 (`foco.md` nomeia a rodametria), achada com `executando_desde: null`
                         #                          # — e com null a 1.1 diz que nao ha bloco da Fundacao vivo, entao nao houve reserva vencida
                         #                          # para o git desempatar. Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # O comentario do fecho das 16h47Z de 18/12 segue abaixo pela 28.4:
                         #                          # executando_desde: null   # LIMPO no fecho daquela execucao (passo 7 da secao 1), as 2026-12-18T16:47Z. A reserva
                         #                          # era de 2026-12-18T16:16Z (commit 83df5ba) e foi RENOVADA uma vez pela 1.1, as
                         #                          # 16h32Z, porque o bloco passou de 40 minutos esperando o evento do cron do Sync.
                         #                          # Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # O comentario da renovacao segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-18T16:32Z   # RESERVA RENOVADA PELA 1.1 as 2026-12-18T16:32Z, porque o bloco passou de 40 minutos:
                         #                          # o fecho espera o evento do cron do Sync, que `ultimo` dizia vencer so as ~16h54Z
                         #                          # (20.9 — visitar nao antecipa evento que nao venceu). Renovar e uma linha, e e o
                         #                          # que faz a proxima execucao nao precisar do git para saber que ha bloco vivo.
                         #                          # O comentario da reserva original segue abaixo pela 28.4:
                         #                          # executando_desde: 2026-12-18T16:16Z   # RESERVA DESTA EXECUCAO (passo 5 da secao 1), PRIMEIRA acao e zero trabalho antes.
                         #                          # Ilha em FOCO pela 1.2 (`foco.md` nomeia a rodametria), achada com `executando_desde: null`
                         #                          # — e com null a 1.1 diz que nao ha bloco da Fundacao vivo, entao nao houve reserva vencida
                         #                          # para o git desempatar. Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # O comentario anterior, do fecho das 13h52Z de 18/12, segue abaixo pela 28.4:
                         #                          # executando_desde: null   # LIMPO no fecho daquela execucao (passo 7 da secao 1), as 2026-12-18T13:52Z. A reserva era de 2026-12-18T13:16Z (commit a6f86b6) e foi RENOVADA uma vez pela 1.1, as 13h40Z, no commit do desembarque. Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # RESERVA RENOVADA pela 1.1 no commit do desembarque: o bloco passou de 40 minutos (a reserva era de 2026-12-17T19:16Z, commit a753505) e renovar e uma linha, para a proxima execucao nao precisar do git para saber que esta viva. Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # RESERVA DESTA EXECUCAO (passo 5 da secao 1), PRIMEIRA acao e zero trabalho antes. Ilha em FOCO pela 1.2 (`foco.md` nomeia a rodametria), achada com `executando_desde: null` — e com null a 1.1 diz que nao ha bloco da Fundacao vivo, entao nao houve reserva vencida para o git desempatar. Hora do `date -u` na mesma linha de comando que a grava. O comentario anterior, do fecho das 16h51Z de 17/12, segue abaixo pela 28.4:
                         #                          # LIMPO no fecho desta execucao (passo 7 da secao 1), as 16:51Z. A reserva era de 2026-12-17T16:16Z (commit 88e6830) e NAO precisou ser renovada pela 1.1: o commit do desembarque (5d95359, as 16h29Z) ja provava a execucao viva na pasta da ilha dentro da janela de 40 minutos. Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # executando_desde: null   # LIMPO no fecho da execucao anterior (passo 7 da secao 1), as 14:47Z. A reserva era de 2026-12-17T13:16Z (commit 898f3aa) e foi RENOVADA uma vez pela 1.1 as 14h21Z: o bloco passou de 40 minutos porque a recoleta custou SEIS passadas de Open API (tres recusadas inteiras por janela incompleta) e porque a bancada de DEPOIS achou dois defeitos no ar, consertados na mesma passada. Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # executando_desde: 2026-12-17T14:21Z   # (reserva renovada desta passada)
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 10:47Z. A reserva era de 2026-12-17T10:16Z, commit 135f731; o bloco passou de 40 minutos e a renovacao da 1.1 nao chegou a fazer falta, porque o commit do desembarque (e3a13aa, dentro da janela) ja provava a execucao viva na pasta da ilha. Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # executando_desde: 2026-12-17T10:16Z   # RESERVA da execucao da Fundacao de 2026-12-17T10:16Z (passo 5 da secao 1 / 1.2 item 2). PRIMEIRA acao desta passada: zero arquivo de dado aberto, zero medicao, zero linha escrita antes deste commit. Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 19:25Z. A reserva era de 2026-12-16T19:17Z, commit 7ab9ee3, e durou menos de 40 minutos, logo nao houve renovacao a fazer pela 1.1. Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # executando_desde: 2026-12-16T19:17Z   # RESERVA desta passada, PRIMEIRA acao (passo 5 da secao 1): zero arquivo de dado aberto, zero medicao, zero linha escrita antes do commit.
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 16:22Z. A reserva era de 2026-12-16T16:17Z, commit 37d5bd1, e durou menos de 40 minutos, logo nao houve renovacao a fazer pela 1.1. Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # executando_desde: 2026-12-16T16:17Z   # RESERVA desta passada, PRIMEIRA acao (passo 5 da secao 1): zero arquivo de dado aberto, zero medicao, zero linha escrita antes do commit.
                         #                          # executando_desde: null   # LIMPO no fecho da execucao anterior (passo 7 da secao 1), as 13:24Z. A reserva era de 2026-12-16T13:16Z, commit 086a7e7, e durou menos de 40 minutos, logo nao houve renovacao a fazer pela 1.1. Hora do date -u na mesma linha de comando que a grava.
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 10:22Z. A reserva era de 2026-12-16T10:16Z, commit `2d60a80`, e durou menos de 40 minutos, logo nao houve renovacao a fazer pela 1.1. Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # executando_desde: 2026-12-16T10:16Z   # RESERVA desta passada, PRIMEIRA acao (passo 5 da secao 1): zero arquivo de dado aberto, zero medicao, zero linha escrita antes do commit.
                         #                          # PRIMEIRA acao desta passada: zero arquivo de dado aberto, zero medicao,
                         #                          # zero linha escrita antes deste commit. Hora do `date -u` na mesma linha
                         #                          # de comando que a grava, nunca digitada. O valor anterior era `null`
                         #                          # e o comentario dele segue abaixo.
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 19:22Z. A reserva era de 2026-12-15T19:16Z, commit `ba1a123`, e durou menos de 40 minutos, logo nao houve renovacao a fazer pela 1.1. Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 16:22Z. A reserva era de 16h16Z (2026-12-15), commit b8b8a3b, e durou menos de 40 minutos, logo nao houve renovacao a fazer pela 1.1. Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # executando_desde: 2026-12-15T16:16Z   # RESERVA da execucao da Fundacao de 2026-12-15T16:16Z (passo 5 da secao 1). PRIMEIRA acao desta passada: zero arquivo de dado aberto, zero medicao, zero linha escrita antes deste commit. Hora do `date -u` na mesma linha de comando que a grava. O valor anterior era `null` e o comentario dele segue abaixo.
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as 13h21Z. A reserva era de 13h16Z (2026-12-15), commit 7968147, e durou menos de 40 minutos, logo nao houve renovacao a fazer pela 1.1. Hora do `date -u` na mesma linha de comando que a grava.
                         #                          # 2026-12-15T10:20Z. A reserva foi aberta as 10h16Z (`5707541`) e ela
                         #                          # foi a PRIMEIRA acao desta passada: zero arquivo de dado
                         #                          # tocado, zero medicao feita antes do commit. ESTA EXECUCAO
                         #                          # FECHA EM "TRAVADA POR GESTO HUMANO" (34.2 item 4) e NAO
                         #                          # procurou trabalho dentro da ilha: NONA seguida sem um byte
                         #                          # de tela. A HORA SAIU DO `date -u` NA MESMA LINHA DE COMANDO
                         #                          # QUE A GRAVA, nunca digitada.
                         #                          # O comentario anterior, da reserva desta mesma passada:
                         #                          # PRIMEIRA acao (passo 5 da secao 1), antes de qualquer medicao e
                         #                          # de qualquer arquivo de dado tocado. A HORA SAIU DO `date -u` NA
                         #                          # MESMA LINHA DE COMANDO QUE A GRAVA, nunca digitada.
                         #                          # O comentario anterior, do fecho de 14/12 19h21Z:
                         #                          # 2026-12-14T19:21Z. A reserva foi aberta as 19h16Z (`2fc1056`) e ela
                         #                          # foi a PRIMEIRA acao desta passada: zero arquivo de dado
                         #                          # tocado, zero medicao feita antes do commit. ESTA EXECUCAO
                         #                          # FECHA EM "TRAVADA POR GESTO HUMANO" (34.2 item 4) e NAO
                         #                          # procurou trabalho dentro da ilha: OITAVA seguida sem um
                         #                          # byte de tela, a QUARTA de hoje.
                         #                          # O comentario anterior, da reserva desta mesma passada:
                         #                          # RESERVA DESTA EXECUCAO (passo 5 da secao 1),
                         #                          # PRIMEIRA acao da passada: zero arquivo de dado tocado,
                         #                          # zero medicao feita antes deste commit. O horario saiu do
                         #                          # `date -u` na mesma linha de comando que o grava, nunca
                         #                          # digitado. A ilha estava com `executando_desde: null`, que
                         #                          # pela 1.1 ja significa que nao ha bloco da Fundacao vivo —
                         #                          # com `null` nao ha reserva vencida para o git desempatar.
                         #                          # `foco.md` nomeia a rodametria desde 27/10: nao houve ilha a
                         #                          # escolher (1.2), e esta execucao nao pegou outra (34.4).
                         #                          # O comentario anterior, do fecho da passada das 16h16Z:
                         #                          # executando_desde: null   # LIMPO no fecho desta execucao (passo 7 da secao 1), as
                         #                          # 2026-12-14T16:20Z. A reserva foi aberta as 16h16Z (`934f6af`) e ela
                         #                          # foi a PRIMEIRA acao desta passada: zero arquivo de dado
                         #                          # tocado, zero medicao feita antes do commit. ESTA EXECUCAO
                         #                          # FECHA EM "TRAVADA POR GESTO HUMANO" (34.2 item 4) e NAO
                         #                          # procurou trabalho dentro da ilha: SETIMA seguida sem um
                         #                          # byte de tela, a TERCEIRA de hoje.
                         #                          # O comentario anterior, da reserva desta mesma passada:
                         #                          # executando_desde: 2026-12-14T16:16Z   # RESERVA DESTA EXECUCAO (passo 5 da secao 1),
                         #                          # PRIMEIRA acao da passada: zero arquivo de dado tocado,
                         #                          # zero medicao feita antes deste commit. O horario saiu do
                         #                          # `date -u` na mesma linha de comando que o grava, nunca
                         #                          # digitado. A ilha estava com `executando_desde: null`, que
                         #                          # pela 1.1 ja significa que nao ha bloco da Fundacao vivo —
                         #                          # nao houve reserva vencida para o git desempatar.
                         #                          # O comentario anterior, do fecho das 13h21Z de 14/12:
                         #                          # LIMPO no fecho daquela execucao (passo 7 da secao 1), as
                         #                          # 2026-12-14T13:21Z. A reserva foi aberta as 13h16Z (`f3f6ee5`) e
                         #                          # ela foi a PRIMEIRA acao desta passada: zero arquivo de
                         #                          # dado tocado, zero medicao feita antes do commit. ESTA
                         #                          # EXECUCAO FECHA EM "TRAVADA POR GESTO HUMANO" (34.2 item
                         #                          # 4) e NAO procurou trabalho dentro da ilha: SEXTA seguida
                         #                          # sem um byte de tela, a segunda de hoje.
                         #                          # O comentario anterior, da reserva desta mesma passada:
                         #                          # executando_desde: 2026-12-14T13:16Z   # RESERVA DESTA EXECUCAO (passo 5 da secao 1),
                         #                          # PRIMEIRA acao da passada: zero arquivo de dado
                         #                          # tocado e zero medicao feita antes deste commit.
                         #                          # O horario saiu do `date -u` na mesma linha de
                         #                          # comando que o grava, nunca digitado.
                         #                          # O comentario anterior, do fecho das 10h22Z de 14/12:
                         #                          # LIMPO no fecho daquela execucao, que reservou as
                         #                          # 10h16Z (`1abedac`) e fechou em "TRAVADA POR GESTO
                         #                          # HUMANO" (34.2 item 4) — QUINTA seguida sem um byte
                         #                          # de tela, e a PRIMEIRA que nao e do mesmo dia das outras.
rede: aberta em 2026-12-25   # 20.2, RECONFERIDA as 16h1xZ–16h2xZ DESTA PASSADA e NAO herdada
                         # deste campo: rodametria.com.br/ em 200 nas TRES leituras com quebra
                         # de cache, logo nada a repetir pela secao 4. A SONDA DA 20.16 saiu na
                         # mesma linha de comando (36o veredito igual, egresso da nuvem do
                         # Claude Code): www.gov.br 000 e www.casasbahia.com.br 000 com o proxy
                         # nomeando a causa host por host, contra shopee.com.br 200 de controle.
                         # E UM HOST MUDOU DE VEREDITO SEM MUDAR DE PORTA (20.3): a FICHA crua
                         # da Shopee responde 200 com 203.658 bytes daqui, e os bytes sao a
                         # casca do aplicativo — tres produtos diferentes, o MESMO md5, zero
                         # og:url. Egresso aberto e caminho vazio, que e pior que fechado:
                         # mede-se 200 e nao se le produto nenhum.
                         # O texto anterior desta linha segue abaixo pela 28.4:
                         # rede: aberta em 2026-12-25   # 20.2, RECONFERIDA as 10h1xZ–10h2xZ DESTA PASSADA e NAO herdada
                         # deste campo: rodametria.com.br/ em 200 nas TRES leituras com quebra
                         # de cache, logo nada a repetir pela secao 4. SONDA DA PAREDE (20.16),
                         # no egresso da nuvem da FUNDACAO porque a parede e UMA POR AMBIENTE:
                         # www.gov.br 000 e www.casasbahia.com.br 000, as duas com
                         # `connect_rejected, HTTP 403` nomeado pelo proxy, contra
                         # rodametria.com.br 200 e shopee.com.br 200 na MESMA linha de comando —
                         # TRIGESIMO QUARTO veredito igual. Nenhum host novo sondado: pela 34.2
                         # esta passada nao procura trabalho, e o gatilho 2(c) da 20.16 pede
                         # host de que a ilha PRECISE.
                         # O comentario anterior segue abaixo pela 28.4:
                         # rede: aberta em 2026-12-24   # 20.2, RECONFERIDA as 19h1xZ DESTA PASSADA e NAO herdada deste
                         # campo: rodametria.com.br/ em 200 nas TRES leituras com quebra de
                         # cache, logo nada a repetir pela secao 4. SONDA DA PAREDE (20.16),
                         # no egresso da nuvem da FUNDACAO porque a parede e UMA POR AMBIENTE:
                         # www.gov.br 000 e www.casasbahia.com.br 000, as duas com
                         # `connect_rejected, HTTP 403` nomeado pelo proxy, contra
                         # rodametria.com.br 200 e shopee.com.br 200 na mesma linha de
                         # comando — TRIGESIMO TERCEIRO veredito igual, nenhum dos tres
                         # gatilhos da regra 2 disparou.
                         # HOSTS NOVOS PELA REGRA 2(c), e eles saem do que o item 2 do
                         # despacho PEDE, nao de uma lista bonita: honeywhale.com,
                         # www.honeywhale.com, honeywhale.com.br, www.honeywhale.com.br,
                         # sousabike.com.br, www.sousabike.com.br, foston.com.br e
                         # www.foston.com.br — os OITO em 000 pela lista de permitidos. E a
                         # PORTA DO MANUAL, nunca tentada nesta ilha: manuals.plus devolveu
                         # `getaddrinfo ENOTFOUND` no WebFetch. A BUSCA ABERTA e a unica
                         # porta que responde, e ela alcanca so os niveis 7 e 8.
                         # O comentario anterior segue abaixo pela 28.4:
                         # rede: aberta em 2026-12-24   # 20.2, RECONFERIDA as 13h1xZ DESTA PASSADA e NAO herdada deste
                         # campo: rodametria.com.br/ em 200 na PRIMEIRA leitura, logo nada a
                         # repetir pela secao 4. A SONDA DA PAREDE (20.16), no egresso da nuvem
                         # da FUNDACAO porque a parede e UMA POR AMBIENTE: www.gov.br 000 e
                         # www.casasbahia.com.br 000 contra rodametria.com.br 200 na mesma linha
                         # de comando. A sonda NAO mudou de veredito, entao a parede nao se
                         # reabre inteira (regra 2).
                         # E A PAREDE FOI AMPLIADA EM NOVE HOSTS QUE NUNCA TINHAM SIDO SONDADOS
                         # (regra 2(c): host novo NAO herda veredito): www.efacil.com.br,
                         # www.americanas.com.br, www.foston.com.br, foston.com.br,
                         # www.havan.com.br, www.fastshop.com.br, www.madeiramadeira.com.br,
                         # www.carrefour.com.br e www.amazon.com.br. OITO dos nove em 000 com
                         # `connect_rejected, HTTP 403` nomeado pelo proxy, contra
                         # rodametria.com.br 200 e shopee.com.br 200. eFacil e Amazon sao duas
                         # das fontes que a Visao Geral de IA daquela SERP cita, e Foston e o
                         # fabricante do X13/X15, que e registro deste banco.
                         # O FATO NOVO, E E O PRIMEIRO DESTA ILHA: www.amazon.com.br NAO e
                         # recusada pelo proxy. Ela responde 503 nas TRES passadas, do proprio
                         # site, e o proxy nomeia os oito recusados e nao a nomeia. Primeiro
                         # varejo grande desta ilha com EGRESSO ABERTO e CAMINHO FECHADO. As
                         # duas portas foram tentadas: WebFetch 503 tambem, e o NAVEGADOR foi
                         # RECUSADO pelo guarda deste proprio ambiente — a recusa que a 33 ja
                         # registra para a ficha protegida da Shopee e diz que nao se contorna.
                         # Nao insisti por outro caminho. Ela entrou na lista ALTA da 34.5 como
                         # a UNICA linha que nao espera campo de configuracao.
                         # O texto anterior segue abaixo pela 28.4:
                         # rede: aberta em 2026-12-24   # 20.2, RECONFERIDA as 10h1xZ DESTA PASSADA e NAO herdada deste
                         # campo: rodametria.com.br/, /peso-maximo-patinete-eletrico/ e /wp-sitemap.xml
                         # em 200 nas TRES passadas com quebra de cache — NOVE medicoes, zero 000 e zero
                         # 403 de proxy, logo nada a repetir pela secao 4. A SONDA DA PAREDE (20.16),
                         # no egresso da nuvem da FUNDACAO porque a parede e UMA POR AMBIENTE:
                         # honeywhale.com.br, www.honeywhale.com.br, www.gov.br, www.extra.com.br,
                         # www.casasbahia.com.br e www.magazineluiza.com.br em 000, todas com
                         # `connect_rejected, HTTP 403` nomeado pelo proprio proxy — o codigo de FORA DA
                         # LISTA DE PERMITIDOS, nao de recusa do host —, contra os controles verdes
                         # rodametria.com.br 200 e shopee.com.br 200 na mesma passada. A sonda NAO mudou
                         # de veredito, entao a parede nao se reabre inteira (20.16, regra 2).
                         # O texto anterior segue abaixo pela 28.4:
                         # rede: aberta em 2026-12-23   # 20.2, RECONFERIDA AS 10h1xZ DESTA PASSADA e NAO herdada deste
                         # campo: rodametria.com.br/ em 200 nas TRES passadas e www.rodametria.com.br/
                         # em 200 nas TRES, mais /status, /casca, wp-sitemap.xml e o filho em 200 — todos
                         # com quebra de cache. ZERO 000 e ZERO 403 de proxy no dominio da ilha, logo
                         # nada a repetir pela secao 4. SONDA DA PAREDE (20.16), uma linha por classe
                         # mais o controle verde na MESMA linha de comando: www.gov.br 000 e
                         # www.casasbahia.com.br 000, as duas com o proxy nomeando `connect_rejected,
                         # HTTP 403 — this session's network settings don't allow this host`, que e fora
                         # da lista de permitidos e NAO recusa do host, contra rodametria.com.br 200.
                         # VIGESIMO OITAVO veredito igual. Pela regra 1 da 20.16 nenhuma outra classe
                         # foi remedida: nenhum dos tres gatilhos disparou. A parede e UMA POR AMBIENTE,
                         # e este veredito e do egresso da nuvem da FUNDACAO — nao afirma nada sobre o
                         # da Sentinela nem o das Maos.
                         # O comentario anterior segue abaixo pela 28.4:
                         # rede: aberta em 2026-12-22   # 20.2, RECONFERIDA AS 19h1xZ DESTA PASSADA e NAO herdada deste
                         # campo: rodametria.com.br/ em 200 nas DUAS tentativas, mais /status, os dois
                         # sitemaps e /casca em 200 — cinco enderecos, todos com quebra de cache e na mesma
                         # linha de comando. ZERO 000 e ZERO 403 de proxy no dominio da ilha, logo nada a
                         # repetir pela secao 4. SONDA DA PAREDE (20.16), uma linha por classe mais o
                         # controle verde: www.gov.br 000 e www.casasbahia.com.br 000, as duas com o proxy
                         # nomeando `connect_rejected, HTTP 403` — fora da lista de permitidos e NAO
                         # recusado pelo host — contra rodametria.com.br 200. VIGESIMO SETIMO veredito
                         # igual; nenhuma outra classe foi remedida, porque nenhum dos tres gatilhos
                         # da 20.16 disparou. Ambiente nomeado: nuvem da FUNDACAO (a parede e uma por
                         # ambiente), egresso pelo proxy do agente.
                         # O texto anterior segue abaixo pela 28.4:
                         # rede: aberta em 2026-12-22   # 20.2, RECONFERIDA AS 10h1xZ DESTA PASSADA e NAO herdada deste
                         # campo: rodametria.com.br/ em 200 nas TRES passadas, mais /status e o
                         # sitemap em 200, as tres com quebra de cache e na mesma linha de comando.
                         # ZERO 000 e ZERO 403 de proxy, logo nada a repetir pela secao 4.
                         # O texto anterior segue abaixo pela 28.4:
                         # rede: aberta em 2026-12-22   # 20.2, RECONFERIDA AS 16h1xZ DESTA PASSADA e NAO herdada deste campo:
                         # rodametria.com.br em 200 nas TRES passadas, com /wp-json/rodametria/v1/status
                         # e wp-sitemap.xml em 200 na MESMA linha de comando e quebra de cache em todas.
                         # Zero 000 e zero 403 de proxy, logo nada a repetir pela secao 4. E a sonda da
                         # parede (20.16): www.gov.br/receitafederal/pt-br 000 e portalunico.siscomex.gov.br
                         # 000, com o guarda do proxy nomeando a causa (connect_rejected, HTTP 403 — fora
                         # da lista de permitidos, NAO recusado pelo host), contra o controle verde na
                         # mesma passada. VIGESIMO SEGUNDO veredito igual; pela regra 1 da 20.16 nenhuma
                         # outra classe foi remedida, porque nao houve gatilho.
                         # O comentario anterior segue abaixo pela 28.4:
                         # rede: aberta em 2026-12-21   # 20.2, RECONFERIDA AS 10h1xZ DAQUELA PASSADA e NAO herdada deste campo:
                         # TRES passadas com quebra de cache, `rodametria.com.br` em 200 nas tres, mais
                         # `/status` em 200 e `wp-sitemap.xml` em 200 na mesma linha de comando. Zero `000`
                         # e zero `403` de proxy, logo NADA a repetir pela secao 4. A sonda da 20.16 rodou
                         # junto e deu o controle verde contra os dois enderecos `*.gov.br` em 403.
                         # O comentario anterior segue abaixo pela 28.4:
                         # rede: aberta em 2026-12-16   # 20.2, RECONFERIDA AS 19h1xZ DA PASSADA DAS 19h16Z DE 18/12 e NAO
                         # herdada deste campo: TRES passadas, `rodametria.com.br` em 200 nas
                         # tres, com `aquametria.com.br` e `robometria.com.br` em 200 nas MESMAS
                         # tres — seis controles verdes, zero `000` e zero `403` de proxy.
                         # O `www` seguiu em 200 nas tres, e nesta passada isso DEIXOU DE SER
                         # ACHADO SOLTO: virou afirmacao do portao de ar (bloco `1-bis`, 29.2/www),
                         # com a causa medida e o despacho fechado. A varredura de rede nao e mais
                         # o unico instrumento que olha o host alternativo.
                         # O comentario anterior, da passada das 16h16Z, segue abaixo pela 28.4:
                         # 20.2, RECONFERIDA AS 16h1xZ DA PASSADA DAS 16h16Z DE 18/12 e NAO
                         # herdada deste campo: TRES passadas no apex e TRES no www,
                         # `rodametria.com.br` em 200 nas tres, zero `000` e zero `403`
                         # de proxy — nada a repetir pela secao 4.
                         # E O ACHADO DESTA LEITURA NAO E DE REDE, E DE SUPERFICIE DE URL:
                         # `www.rodametria.com.br/` voltou **200** nas tres, onde a passada
                         # das 13h16Z do mesmo dia media **301** nas tres. Os dois hosts
                         # servem o MESMO arquivo (Content-Length 128244 e Last-Modified
                         # 15:18:44Z nos dois) com a CANONICA das duas apontando para o apex,
                         # e so a RAIZ: www…/veiculos/patinete-eletrico/ e www…/wp-sitemap.xml
                         # seguem em 301, e http:// em 301 nos dois. Assinatura de cache
                         # estatico casado por CAMINHO e nao por HOST, alcancado antes da regra
                         # que redireciona — logo sem conserto de casca, porque PHP nao roda
                         # para arquivo que o Apache serve. Aberto como NORMAL em
                         # dados/despachos.md.
                         # O comentario anterior, da passada das 19h17Z de 16/12, segue abaixo
                         # pela 28.4:
                         # rede: aberta em 2026-12-16   # 20.2, RECONFERIDA AS 19h17Z DESTA PASSADA e NAO
                         # herdada deste campo: TRES passadas com quebra de
                         # cache (19:17:32Z, 19:17:40Z, 19:17:46Z),
                         # rodametria.com.br em 200 nas tres e www. em 301 nas
                         # tres, zero `000` e zero `403` de proxy — nada a
                         # repetir pela secao 4. SONDA DA 20.16 na mesma linha
                         # de comando, uma linha por classe mais o controle
                         # verde: www.gov.br 000 e www.casasbahia.com.br 000,
                         # as duas com `connect_rejected, HTTP 403` do guarda
                         # do proxy, que e FORA DA LISTA DE PERMITIDOS e nao
                         # recusa do host — DECIMO SEXTO veredito igual.
                         # A CLASSE REABERTA EM 07/12 foi sondada pela segunda
                         # vez hoje, nono dia aberta, agora com TRES ancoras:
                         # a origem declarada em fontes/fontes.json devolveu
                         # 19.052 bytes e sha256 48a110c7..., batendo com o
                         # manifesto E com o arquivo guardado em fontes/.
                         # ===== o que estava escrito aqui as 16h17Z =====
                         # rede: aberta em 2026-12-16   # 20.2, RECONFERIDA NESTA PASSADA e NAO herdada
                         # deste campo: TRES passadas, rodametria.com.br em 200
                         # nas tres e www.rodametria.com.br em 301 -> 200 -> 200,
                         # zero `000` e zero `403` de proxy — nada a repetir pela
                         # secao 4. SONDA DA 20.16 na mesma linha de comando, uma
                         # linha por classe mais o controle verde: www.gov.br 000,
                         # www.casasbahia.com.br 000 (as duas com
                         # `connect_rejected, HTTP 403` do guarda do proxy, que e
                         # FORA DA LISTA DE PERMITIDOS e nao recusa do host) —
                         # DECIMO TERCEIRO veredito igual; a classe reaberta em
                         # 07/12 com 200 nas DUAS linhas (fonts.gstatic.com com
                         # 21.564 bytes de woff2 e cf.shopee.com.br respondendo),
                         # QUARTA remedicao seguida e SEGUNDO dia seguido com byte
                         # — SEGUE ABERTA; e o controle rodametria.com.br em 200
                         # com 128.246 bytes. Ambiente nomeado porque a parede e
                         # UMA POR AMBIENTE (20.16): egresso da nuvem da FUNDACAO.
                         # O comentario anterior: 20.2, RECONFERIDA NESTA PASSADA e NAO herdada
                         # deste campo: TRES passadas com `?v=<agora>`,
                         # rodametria.com.br em 200 nas tres e
                         # www.rodametria.com.br em 301 nas tres, zero `000`
                         # e zero `403` de proxy — nada a repetir pela secao 4.
                         # SONDA DA 20.16 na mesma linha de comando, uma linha
                         # por classe mais o controle verde: www.gov.br 000,
                         # www.casasbahia.com.br 000, rodametria.com.br 200 —
                         # NONO veredito igual, com o guarda do proxy nomeando
                         # a causa (`connect_rejected, HTTP 403`). Ambiente:
                         # egresso da nuvem da FUNDACAO (a parede e UMA POR
                         # AMBIENTE). As outras linhas da classe NAO foram
                         # abertas, pela regra 2 da 20.16.
                         # O comentario anterior, de 14/12:
                         # deste campo: TRES passadas com `?v=<agora>` as
                         # 13:16:53Z, 13:16:58Z e 13:17:02Z, rodametria.com.br
                         # em 200 nas tres. Zero 000 e zero 403 de proxy, logo
                         # nao houve o que repetir pela secao 4. E a ilha esta
                         # SA: `/status` 220 = manifest 220, versao_sync 1.1.5,
                         # `ultimo` de 2026-12-14 13:16:56, e o
                         # wp-sitemap-posts-page-1.xml servindo 12 URLs. Os 6
                         # "aguardando desembarque" do fecho da revisao 220 sao
                         # os seis `dados` com publicar: false — desenho.
                         # A SONDA DA 20.16 RODOU NA MESMA LINHA DE COMANDO,
                         # uma por classe mais o controle, no egresso da NUVEM
                         # DA FUNDACAO (a parede e uma por ambiente):
                         # www.gov.br 000 e www.casasbahia.com.br 000, os dois
                         # com o guarda de egresso escrevendo a causa host por
                         # host (`connect_rejected, HTTP 403 (this session's
                         # network settings don't allow this host)`);
                         # fonts.gstatic.com 404, que e o HOST atendendo e nao
                         # a parede. MESMO VEREDITO de 09/12, 10/12, das QUATRO
                         # passadas de 11/12 e da passada das 10h16Z de hoje,
                         # logo pela 20.16 regra 2 as outras linhas dessas
                         # classes NAO se reabrem. ESTA PASSADA NAO CHAMOU A
                         # OPEN API DA SHOPEE e nao mediu catalogo: pela 34.2
                         # ela nao procura trabalho dentro da ilha.
                         # O comentario anterior, da passada das 10h16Z de 14/12:
                         # rede: aberta em 2026-12-14   # 20.2, RECONFERIDA NESTA PASSADA e NAO herdada
                         # deste campo: TRES passadas com `?v=<agora>`,
                         # rodametria.com.br em 200 nas tres. Zero 000 e zero
                         # 403 de proxy, logo nao houve o que repetir pela
                         # secao 4. E a ilha esta SA: `/status` 220 =
                         # manifest 220, versao_sync 1.1.5, e o
                         # wp-sitemap-posts-page-1.xml servindo 12 URLs.
                         # A SONDA DA 20.16 RODOU NA MESMA LINHA DE COMANDO,
                         # uma por classe mais o controle, no egresso da
                         # NUVEM DA FUNDACAO (a parede e uma por ambiente):
                         # www.gov.br 000 e www.casasbahia.com.br 000, os
                         # dois com o guarda de egresso escrevendo a causa
                         # host por host (`connect_rejected, HTTP 403 (this
                         # session's network settings don't allow this
                         # host)`); fonts.gstatic.com 404, que e o HOST
                         # atendendo e nao a parede. MESMO VEREDITO de 09/12,
                         # 10/12 e das QUATRO passadas de 11/12, logo pela
                         # 20.16 regra 2 as outras linhas dessas classes NAO
                         # se reabrem. ESTA PASSADA NAO CHAMOU A OPEN API DA
                         # SHOPEE e nao mediu catalogo: pela 34.2 ela nao
                         # procura trabalho dentro da ilha.
bloqueada_por: null      # obrigatorio pela secao 2. `null` DE PROPOSITO: o que falta (gov.br
                         # para a F1, as prefeituras para a camada municipal, as tres etiquetas do
                         # Mercado Livre, e agora o 4xx fora do cache de pagina) trava a FABRICA e
                         # nao a ILHA, e isso se escreve no despacho, que e o canal da 12.2.
                         # Preenche-lo congelaria tambem os blocos que nao dependem de gesto.
bloco_atual: |
  O ENCANAMENTO DESTA CASCA DEIXOU DE DATAR PAGINA. O despacho NORMAL de 29/12
  esta FECHADO na saida (a) — a fatia de nome reservado `nenhuma` — e conferido no
  ar pela 18.4 na revisao 261, casca 1.46.1, /status 261 = manifest 261, com as 10
  linhas de item da revisao corrente dizendo `ok` (10 - 10 = 0).
  O NUMERO, DUAS VEZES: no dado, as 12 de 12 paginas sairam de 2026-12-29 para a
  data que tem (12-08, 12-17, 12-18 e 12-28) e ZERO carrega a data do encanamento;
  na tela, /sobre/, /privacidade/, /contato/ e /divulgacao-de-afiliados/ publicam
  `dateModified 2026-12-08` onde publicavam 2026-12-29, medido COM e SEM quebra de
  cache. Censo das 12: 4 em 12-08, 1 em 12-17, 1 em 12-18, 6 em 12-29 pelo lado do
  DADO (a recoleta de 29/12, que mudou mesmo) e NENHUMA em 12-30.
  A ESCOLHA ENTRE AS TRES SAIDAS, com a causa: a (b) — so data pagina o codigo
  dentro de fatia nomeada por slug — troca o padrao seguro pelo arriscado, porque
  esquecer de marcar passaria a publicar data VELHA, e a 20.15 diz qual ponta custa
  caro; a (c) — derivar o alcance do HTML servido — e a unica que nao envelhece e a
  unica sem instrumento nesta ilha, e a 31.2 nao a autoriza havendo saida mais
  barata que fecha o mesmo `pronto quando`.
  O CUSTO DA (a) GANHOU UMA GUARDA, NAO UMA PROMESSA: a regra do vazamento AO
  CONTRARIO — identificador definido FORA de toda fatia e citado SO dentro da
  `nenhuma` REPROVA, com nome e linha. Medido antes de virar codigo: dos 72
  identificadores definidos fora da regiao do encanamento, ZERO cai na regra nova;
  dos 29 definidos dentro dela, ZERO vaza pela regra antiga. Ela nasce verde no
  arquivo de verdade e so fala quando alguem puser encanamento no balde errado.
  A UNICA EXCECAO DA `nenhuma` E O GANCHO SEM GUARDA DE SLUG, e a causa e o que ela
  afirma: gancho de encanamento nao tem pagina para guardar. Medida nos dois lados e
  nao prometida — o MESMO gancho passa como `nenhuma` e REPROVA como `inicio`.
  O SEGUNDO DEFEITO, PEGO ANTES DO AR NO DIA EM QUE SAIRIA: marcar uma fatia move o
  sha do balde `compartilhado` sem mover uma linha de codigo, e a regra dava
  `mudou_em = hoje()` a toda parte conhecida cujo sha trocasse — o conserto
  publicaria 2026-12-30 nas 12 de 12. Nao apareceu em 18/12 porque ali `partes` NAO
  EXISTIA e toda parte era nova. Agora, quando a PARTICAO muda e o CODIGO do arquivo
  e identico ao do HEAD (comentario e `*_VERSAO` fora), a arqueologia do git redata
  cada parte: compartilhado 12-29 -> 12-08, `nenhuma` (nova) -> 12-29, `inicio`
  intacta em 12-17. O erro que essa regra pode cometer e do lado seguro: marcar
  fatia E mexer no codigo no mesmo commit cai no `hoje()`, que e data mais nova.
  BANCADA: 93 portoes, 0 falha, APROVADO. teste-fatias-de-codigo.py de 27 para 42
  afirmacoes (mundo do encanamento fabricado, os quatro lados da regra);
  teste-datas-de-codigo.py de 47 para 58, com o MUNDO DE 29/12 fabricado — a forma
  de ontem move 3 de 3 paginas, a de hoje move 0 de 3 — a regua velha refeita ao
  lado e obrigada a discordar (20.8), e os dois espelhos que tem de continuar
  passando (fatia de pagina move so a dela, compartilhado que desenha move todas).
  AR: 12 de 12 URLs em 200 uma a uma com quebra de cache, as tres portas da 29.2 com
  o content-type certo, caminho virgem em 404 na pagina da propria ilha com zero
  byte de HostGator. Tres portoes de ar APROVADOS: conferir-no-ar.py,
  conferir-institucional-no-ar.py 261/0 e conferir-produto-no-ar.py 1321/0.
  PIXEL REMEDIDO E NAO DEDUZIDO, e quem o exigiu foi o portao (os bytes da casca
  mudaram, e comentario e byte): APROVADO 12 de 12 a 390 px, pior caixa 405 de 700,
  pior compra 1.367 de 1.400, 12 de 12 com as 4 fontes do DESIGN. NENHUMA pagina
  moveu um pixel — que e o que mudanca so de comentario tem de produzir.
  O ACHADO FORA DA FILA, da reconferencia da 19.4(c): das tres perguntas
  pre-registradas, duas voltaram negativas (`leituras_desmentidas` segue em 0, logo
  a leitura rasgada nao voltou desde a revisao 257; `leituras_nao_sei` idem) e a
  terceira achou DEFEITO. A cura REPOS o bloco as 20h14Z de 29/12 — a linha esta no
  log do /status, com a assinatura 1057 -> 1580 bytes — e o contador NAO VIU:
  `reposicoes_da_cura` parado em 14 e o episodio de 20h14Z aberto com
  `reposto_depois: false`. No codigo, o ramo que escreve aquela linha e o MESMO que
  chama `porta_marcar_reposicao()` tres linhas acima. Sao 22 episodios para 14
  reposicoes. A CAUSA NAO ESTA MEDIDA e nao foi consertada: a hipotese de perda de
  escrita por concorrencia esta escrita COMO hipotese, e o dado de hoje nao a separa
  da alternativa. Despacho NORMAL aberto em dados/despachos.md pela 31.3.
  PROXIMO PASSO DESBLOQUEADO: a fila de construcao segue vazia com as duas datas
  pre-registradas (`scooter eletrica` em 2027-01-16, recoleta em 2027-01-05). O
  trabalho sem gesto que existe e o despacho NORMAL do contador aberto hoje, e quem
  o pegar comeca medindo se `reposicoes_da_cura` passou de 14 e se o episodio de
  20h14Z fechou — episodio novo curado e contado mataria a premissa dele.

  CONSERTO DE DEFEITO MEDIDO NO AR, E O DEFEITO ESTAVA ACONTECENDO DEZ MINUTOS
  ANTES DE EU RESERVAR A ILHA: A CURA DA PORTA QUEIMAVA A HORA DA TRAVA 2 POR UMA
  LEITURA QUE NAO ERA QUEDA, E SAIA CALADA. CASCA 1.46.0, REVISAO 257 NO AR.
  POR QUE PROCUROU TRABALHO: a passada das 16h16Z entregou a revisao 253, entao a
  serie da 34.1 era ZERO e o gatilho da 34.2 (`da terceira em diante`) nao
  disparou. A fila foi relida no dado e segue vazia.
  O ACHADO, e ele veio da RECONFERENCIA DA 19.4(c) que a passada anterior
  pre-registrou, nao da fila: `/casca -> porta.quedas` trazia episodio 21 aberto
  (`comecou 2026-12-29 19:06Z`, `reposto_depois: false`), episodios_vistos 20->21,
  leituras_no_chao 192->193, reposicoes_da_cura PARADO em 14, leituras_nao_sei 0 e
  `cura_liberada_em_s: 2657` - a hora queimada as 19h06, conferida contra o
  relogio (20h06 menos 19h22 = 44 min). E o /status SEM linha de cura naquele
  minuto, com tem_bloco_wordpress true, 12 de 12 em 200 e conferir-no-ar APROVADO.
  A PORTA NUNCA CAIU.
  A CAUSA, POR ELIMINACAO NO CODIGO: o gancho so sai calado se `cura_decidir`
  devolver `motivo: null`, e isso exige ou `tem_wordpress` verdadeiro ou a hora nao
  vencida - a hora ESTAVA vencida (ultima cura 11:45, sete horas antes), logo o
  retrato dizia que o bloco estava la. E `leituras_nao_sei` em 0 prova que o
  pre-filtro nao devolveu `null`: ele LEU o arquivo e nao achou o marcador. Os dois
  leitores - mesmo caminho, mesmo regex, MESMA requisicao - discordaram. Nesta
  hospedagem o .htaccess da raiz e reescrito a cada requisicao (clubedomosaico,
  05/10/2026, e o comentario do mtime do diagnostico ja o registra): ha uma janela
  em que o marcador ainda nao voltou. LEITURA RASGADA, e nenhum visitante a viu.
  O CUSTO: ate 60 minutos de mordaca contra a queda de VERDADE seguinte, janela que
  a 20.4 ja mede como INDEFINIDA em ilha sem token. Mais o custo de prova: episodio
  aberto com `reposto_depois: false` para sempre, porque nenhuma cura fecha episodio
  que nenhuma queda abriu - e o chamado na HostGator passava a carregar um
  apagamento que nao houve.
  O CONSERTO, NUM LUGAR SO (20.7): (1) o retrato completo e lido ANTES da conta
  (passo 1-a) - ele JA era lido nove linhas abaixo na mesma requisicao, entao nao ha
  leitura nova, e a porta DE PE nao encarece porque o ponto so e alcancado depois de
  o passo 1 dizer que o bloco nao esta la; (2) a leitura desmentida sai antes do
  relogio e NAO queima a hora, porque nada foi tentado e a trava 2 existe para nao
  repetir um flush que morreu no meio; (3) ela entra em `leituras_desmentidas`,
  campo proprio no /casca sem token. O silencio no log continua CERTO e agora tem
  dono: quem registra e o contador, nunca a janela de 40 linhas da 20.4.
  A BANCADA MORDE: teste-cura-da-porta de 144 para 155 afirmacoes e de 10 para 12
  mutacoes cobradas (M11 desfaz a saida antes do relogio, M12 desfaz o contador
  proprio). MUNDO L: a hora INTACTA, o numero no campo proprio, o silencio, o
  arquivo nao tocado, zero flush; L-b prova que a mordaca caiu (rasgada, depois
  queda de verdade, e a cura REPOE); L-c poe a regua velha ao lado e OBRIGA as duas
  a discordar (20.8); L-d e o ESPELHO que tem de passar - queda com o retrato
  CONCORDANDO segue contando queda e curando.
  DESEMBARQUE (20.4/20.10): /status 257 = manifest 257, versao_sync 1.1.5, ultimo
  2026-12-29 19:39:55, 10 aplicado(s) contra 10 linhas de item e as 10 `ok` (10-10=0),
  com `snippets/rodametria-casca: ok (snippet #6 atualizado)`. Entrou em UM minuto
  depois dos GETs na home (20.6). E A PERGUNTA PRE-REGISTRADA PELA PASSADA ANTERIOR
  ESTA RESPONDIDA COM SIM: a linha `2026-12-29 11:45 cura da porta:` SAIU da janela
  de 15 com este desembarque, exatamente como ela previu, e a copia de
  dados/consertos.md e agora a UNICA que existe daquela cura.
  PIXEL REMEDIDO DUAS VEZES, E A PRIMEIRA FOI RECUSADA PELO PROPRIO PORTAO: ele disse
  que o rastro media a tela da revisao 253 com o manifest na 257. Depois do
  desembarque: APROVADO 12 de 12 a 390 px, pior caixa 405 de 700, pior compra 1.367
  de 1.400, 12 de 12 com as 4 fontes do DESIGN. NENHUMA pagina moveu um pixel de
  compra - medicao, nao deducao.
  VERDE, MEDIDO AGORA: bancada 93 portoes 0 falha; os TRES portoes de ar aprovados
  (produto 1.321/0, institucional 261/0); 12 de 12 URLs do sitemap SERVIDO em 200,
  uma a uma com quebra de cache; as tres portas da 29.2 em 200 com o content-type
  certo; caminho virgem em 404 na pagina da PROPRIA ilha (75.279 bytes, 26
  ocorrencias de Rodametria, ZERO byte de HostGator); /casca em 1.46.0 com
  `leituras_desmentidas: 0`, que e o valor certo para campo que nasce hoje em cima
  de uma option que ja existia.
  A SONDA DOS 21 HOSTS NAO FOI REFEITA, de proposito: a passada anterior os mediu
  hoje, e pela 20.16 regra 1 reler a mesma recusa nao e medicao.
  O DESPACHO NOVO E UM DEFEITO QUE EU MESMA CAUSEI E MEDI: o conserto mexeu em
  encanamento puro e MOVEU A DATA DE CODIGO DAS 12 DE 12 PAGINAS. E chegou a tela em
  pelo menos QUATRO - /sobre/, /privacidade/, /contato/ e /divulgacao-de-afiliados/
  publicavam 2026-12-08 (o banco institucional e de 23/11) e publicam 2026-12-29
  desde a revisao 257, medido no HTML servido, SEM um byte de dado ou de desenho ter
  mudado. E a frase do despacho de 17/12 com o dobro do tamanho e outra causa: o grao
  fino resolveu a divergencia ENTRE paginas e nao tem categoria para CODIGO QUE NAO
  DESENHA PAGINA NENHUMA (a fatia e nomeada por slug servido; o padrao do nao marcado
  e `compartilhado`, que data tudo). NAO consertei: construir categoria nova no
  sistema de datacao e a SEGUNDA obra do dia, e a 31.3 existe para impedir a deriva
  de consertar o defeito e sair ampliando a bancada em cima. Despacho NORMAL aberto
  em dados/despachos.md com as tres saidas, o custo de cada uma, e o mundo de hoje
  pre-registrado (a forma de hoje move 12 de 12, a nova tem de mover 0 de 12) mais o
  espelho que tem de continuar passando.
  FILA RELIDA NO DADO POR ESTA PASSADA, nunca herdada do cabecalho: VAZIA. Mesmas
  duas datas - scooter eletrica em 2027-01-16 pelo `nao_antes_de`, recoleta em
  2027-01-05. O unico bloco de construcao que sobra e o 5 (artigos-ancora), preso a
  pauta.md, que e gesto do Raphael ha 74+ dias.
  31.1 EM `5 em 10` com a causa ao lado pela 34.3: entregaram tela ou conserto no ar
  5 (esta, 29/12 16h16Z, 29/12 10h16Z, 28/12 16h16Z e 25/12 16h16Z). Segue abaixo do
  piso de 7, e a causa das cinco que nao entregaram e a mesma: fila vazia e o que a
  reabriria e gesto humano.
  PROXIMO PASSO: a reconferencia da 19.4(c) ganha TRES perguntas novas, e elas sao o
  `pronto quando` do conserto de hoje - (1) `leituras_desmentidas` saiu de 0? se
  saiu, a leitura rasgada voltou e agora tem nome, e e a prova de que o conserto
  media algo real; (2) `leituras_no_chao` so andou em passada com 404 de verdade
  medido? (3) o episodio 21, aberto por uma leitura que nao foi queda, ganhou
  companhia? episodio novo sem 404 medido significa que o conserto nao alcancou a
  causa. E a linha de cura das 11:45 NAO esta mais no /status: quem for conferi-la le
  a copia de dados/consertos.md, que e a unica que sobrou.
  ----- o bloco anterior segue abaixo pela 28.4 -----
  PASSADA COM BYTE DE TELA, E O QUE ELA CONSERTOU A ILHA DIZIA DE SI MESMA NO AR: A
  F2 AFIRMAVA `A UNICA MEDICAO DE PATINETE QUE ACHAMOS`, E A MEDICAO DESTA PASSADA
  DESMENTIU A PALAVRA. REVISAO 253, CONFERIDA COM E SEM QUEBRA DE CACHE.
  POR QUE PROCUROU TRABALHO: a passada das 13h16Z fechou sem tela e a serie da 34.1
  era UM; o gatilho da 34.2 dispara `da terceira em diante`, entao nao disparou. Com
  esta entrega a serie ZEROU.
  O ACHADO, E ELE VEIO DE TENTAR A PORTA (20.3 e 33, `tente antes de escrever que nao
  da`): sondados VINTE E UM hosts que esta ilha NUNCA tinha sondado (20.16 regra 2c) -
  core.ac.uk, api.openalex.org, arxiv.org, api.semanticscholar.org,
  www.semanticscholar.org, www.scielo.br, europepmc.org, zenodo.org, hal.science,
  link.springer.com, www.sciencedirect.com, iopscience.iop.org, www.frontiersin.org,
  www.tandfonline.com, mdpi-res.com, conf.uni-ruse.bg, research.chalmers.se,
  saemobilus.sae.org, www.climate.ox.ac.uk, cenex.co.uk e www.mdpi.com -, os 21 em 000
  com `connect_rejected, HTTP 403` nomeado pelo proxy e rodametria.com.br em 200 na
  MESMA linha de comando. O WebFetch no artigo do WEVJ devolveu `getaddrinfo
  ENOTFOUND`, que e o que a lista de permitidos devolve. A parede NAO mudou de veredito.
  O QUE MUDOU FOI O TAMANHO DO QUE ELA SEGURA, e e isso que virou tela: a busca aberta
  nomeia pelo menos TRES publicadores com medicao de patinete por km - o periodico
  vietnamita de 28/10 (ja registrado), os anais da Universidade de Ruse de 2024 (95,2 Wh
  em 5.700 m num Xiaomi M365 Pro, mais dois patinetes citados ali) e o World Electric
  Vehicle Journal (Valderrama et al., 208,10 Wh em BANCO DE ROLOS) - e os dois novos
  passam na regua de classe desta ilha (`medicao_de_terceiro`: autor, instituicao, ano e
  metodo). Caem SO no canal. Logo a palavra `UNICA` que a pagina servia ficou falsa.
  O CONSERTO, NUM LUGAR SO (20.7): `MOLDES["km_recusa_porque"]` em regras/f2.py e a
  entrada de `FONTE_NA_TELA` em ferramentas/gerar-f2.py. As duas frases passam a dizer
  que as medicoes existem NO PLURAL e que o que falta e a PORTA, nao o numero. O PHP le
  `D.moldes.km_recusa_porque`, entao a caixa pre-renderizada e a recomputacao do
  navegador leem o MESMO molde - nao ha duas metades dizendo coisas diferentes.
  O QUE NAO FOI FEITO, de proposito: NENHUM Wh/km foi publicado. Nenhuma das fontes foi
  LIDA, e `verificado_em` da constante SEGUE em 2026-10-28 - pela armadilha que o proprio
  campo `NAO_SUBA_verificado_em_AO_REMEDIR_O_CANAL` registra desde 18/11: bater na porta
  e receber 403 nao e ter lido a fonte, e esse campo ATRAVESSA para a tela.
  REGISTRO: os tres candidatos novos entraram em
  `candidatos_colhidos_e_por_que_NENHUM_serve` e os 21 hosts em `canal_de_coleta` de
  dados/constantes.json (secao 8: a proxima passada nao paga a mesma busca). A conta de
  portas fechadas desta constante vai de 4 para 25. E a lista ALTA unica da 34.5 em
  dados/despachos.md ganhou tres linhas de publicador - MESMA lista, atualizada, nunca
  despacho novo -, e a linha do consumo por km deixou de ter UM candidato e passou a ter
  TRES publicadores nomeados.
  VERDE, MEDIDO AGORA E NAO HERDADO: rede 200 nas TRES passadas em rodametria.com.br e
  301 nas tres em www (o redirecionamento para o apice, que e o que ele tem de fazer);
  sonda de parede com os controles na mesma linha (gov.br 000, casasbahia 000, ilha 200,
  shopee 200, open-api 200) - 35o veredito igual nessas duas classes; bancada 93 portoes
  0 falha; conferir-no-ar APROVADO na revisao 253; PIXEL da 32.5 APROVADO 12 de 12 a
  390 px na revisao 253 (pior caixa 405 de 700, pior compra 1.367 de 1.400, 12 de 12 com
  as 4 fontes do DESIGN servidas de fontes/); 12 de 12 URLs do sitemap SERVIDO em 200,
  as tres portas da 29.2 em 200 e caminho virgem em 404.
  POR QUE O PORTAO DE PIXEL FOI RODADO E NAO HERDADO: o texto novo mora DENTRO da caixa
  de resultado, e a compra da pior pagina estava a 1.367 px de um teto de 1.400. A F2
  mediu 1.333 px e nenhuma pagina moveu um pixel de compra - mas isso e medicao, nao
  deducao, e sem ela o conserto seria aposta.
  PORTA, AS QUATRO PERGUNTAS DA 19.4(c) RESPONDIDAS: contador 20 / 192 / 0 / 14 byte por
  byte o do fecho das 13h32Z, logo ZERO queda nova; a linha `2026-12-29 11:45 cura da
  porta:` AINDA esta na janela de 15 do /status, agora na posicao 11 de 15 porque a
  revisao 253 escreveu 10 linhas acima dela - o proximo desembarque com 5 ou mais linhas
  de item a empurra para fora, e ai a copia de dados/consertos.md vira a unica; o
  episodio 20 segue fechado com `reposto_depois: true`, porta de pe ha ~5h10m; e a cura
  NAO voltou a queimar a hora da trava 2 sem escrever linha, porque nao houve queda -
  segue sendo UM caso e nao classe (31.2).
  FILA RELIDA NO DADO POR ESTA PASSADA, nunca herdada do cabecalho: VAZIA. As 11
  consultas de dados/consultas-de-produto.json, uma a uma - 3 publicadas e servidas, 1
  com endereco reservado e sem pagina (scooter-eletrica, `nao_antes_de` 2027-01-16), 2
  fechadas pela 30.4 com slug null, 3 com SERP `tomada`, 2 `nao-medida` que a 30.8 proibe
  virar pagina. Recoleta seguinte em 2027-01-05. O unico bloco de construcao que sobra e
  o 5 (artigos-ancora), preso a pauta.md, que e gesto do Raphael ha 74+ dias.
  31.1 EM `4 em 10` com a causa ao lado pela 34.3: entregaram tela 4 (esta, 29/12 10h16Z,
  28/12 16h16Z e 25/12 16h16Z) nas dez entradas mais novas. Segue abaixo do piso de 7.
  PROXIMO PASSO: a fila de construcao segue vazia com as duas datas acima, e a serie da
  34.1 zerou. Da porta fica RECONFERENCIA e nao conserto, nas mesmas quatro perguntas,
  mais uma nova: ver se a linha da cura saiu da janela de 15 e, se saiu, ler a copia de
  dados/consertos.md em vez do /status. E a porta que ninguem desta fabrica tinha tentado
  foi tentada hoje e esta medida - nao a tente de novo pela regra 1 da 20.16: os 21 hosts
  so se reabrem quando a sonda mudar ou chegar noticia do gesto.
  ----- o bloco anterior segue abaixo pela 28.4 -----
  PASSADA SEM BYTE DE TELA, SERIE DA 34.1 = UM, E O QUE ELA CONSERTOU NAO ESTA NA
  ILHA: ESTA NO CANAL. A ILHA ESTA SA EM TUDO QUE SE MEDE DAQUI, INCLUSIVE NAS TRES
  LACUNAS QUE A PASSADA ANTERIOR NOMEOU COMO NAO MEDIDAS.
  POR QUE PROCUROU TRABALHO: a passada das 10h16Z entregou a revisao 252, entao pela
  34.1 a serie e UM e o gatilho da 34.2 (da terceira em diante) nao disparou. A propria
  34.1 diz o que fazer quando a causa muda a cada passada - "nao e trava: e fila
  dificil, e ai valem a 18 e a fila de sempre".
  O ACHADO, MEDIDO NO CANAL E NAO NA ILHA: `dados/despachos.md` tinha 93 cabecalhos
  `###` e NENHUM deles era os DOIS despachos de classe abertos por ACRESCIMO dentro do
  CORPO do despacho ALTA de 17/11, que e sobre a porta desta ilha. Quem le a secao
  ABERTOS varrendo `^### ` nao achava nem um nem outro: (1) 24/12 11h00Z, CINCO dias
  enterrado - copiar a secao 14-c (contador de quedas da porta) para a clubedomosaico,
  com a divida da trava 3 que a 29.4 ja registrava la (o codigo cura e o comentario
  promete que nao); (2) 29/12 11h58Z - o `conferir-no-ar.py` das TRES irmas morre num
  IndexError exatamente no dia em que a porta cai, que e o unico dia em que esse portao
  importa. Os dois sao para a Fundacao de OUTRA ilha, e a secao 3 proibe quem os mediu
  de editar ilha que nao reservou - logo aquele arquivo E o canal, e canal so existe se
  for achavel. A 34.5 esta certa e nao se toca (a escalada e um despacho so, atualizado);
  o que esta passada conserta e o efeito colateral: esse despacho unico virou o lugar
  onde despacho de OUTRA ilha fica enterrado. Promovidos a `###` proprios, com o
  `pronto quando` inteiro: 93 -> 95. O texto original fica de pe nos dois lugares pela
  28.4, cada um com um ponteiro. Commit 1f0534c.
  VERDE, MEDIDO AGORA E NAO HERDADO: rede 200 nas TRES passadas nos dois hosts; sonda
  de parede com os controles na mesma linha (gov.br 000, casasbahia 000, ilha 200,
  shopee 200, open-api 200) - 34o veredito igual nessas duas classes; bancada 93
  portoes 0 falha; conferir-no-ar APROVADO, primeira vez depois do conserto dd1ac5f com
  a ilha DE PE (ontem a mutacao foi a ilha caida); conferir-produto-no-ar 1.321
  afirmacoes 0 falha; conferir-institucional-no-ar 261 0 falha; teste-conta-no-ar 27 0
  falha.
  AS TRES LACUNAS DA PASSADA ANTERIOR, FECHADAS: PIXEL da 32.5 APROVADO 12 de 12 a 390
  px na revisao 252 (pior caixa 405 de 700, pior compra 1.367 de 1.400, 0 fora do molde,
  12 de 12 com as 4 fontes do DESIGN servidas de `fontes/` - a medicao NAO dependeu da
  lista de dominios desta nuvem, que e o ponto da 20.17); CONSOLE APROVADO 12 de 12 com
  ZERO mensagem, contra 74 recusas de terceiro em 28/12; e a 20.14 VERDE em 5 paginas (a
  ronda de 28/12 mediu 3) - a diferenca entre a leitura com e sem quebra de cache e de
  exatamente 41 bytes e de NADA MAIS, o marcador do Endurance, logo a copia que o Google
  le e byte por byte a da origem na revisao 252.
  A NAO-REGRESSAO QUE VALE MAIS QUE O VERDE: a prestacao de contas fecha na tela em
  3 de 3 com numeros NOVOS depois da recoleta de ontem - bicicleta 60-23-0-0=37 e serve
  37, moto 59-56-0-0=3 e serve 3, patinete 60-8-1-1=50 e serve 50. O item 3 do despacho
  de 28/12 foi fechado sobre 60-7-1-1=51; a recoleta mexeu nos quatro termos das tres
  paginas e a conta continua fechando.
  UMA CLASSE DE PAREDE MUDOU DE LADO PELA TERCEIRA VEZ, e vai dita pela regra 3 da
  20.16: `cf.shopee.com.br` 200 e `fonts.gstatic.com` servindo um woff2 de VERDADE
  (21.144 bytes em 200; a raiz `/` dos hosts de fonte responde 404, que e o certo para
  CDN sem pagina de raiz, entao o numero de raiz nao e a medicao). Aberta em 07/12,
  fechada em 28/12, aberta hoje. NENHUM item de fila se abre com isso: quem trava a fila
  e o `*.gov.br` e o varejo do nivel 5, e os dois seguem fechados.
  PORTA, AS QUATRO PERGUNTAS DA 19.4(c) RESPONDIDAS: contador 20 / 192 / 0 / 14 byte por
  byte o do fecho de ontem, logo ZERO queda nova; a linha `2026-12-29 11:45 cura da
  porta:` ainda e a do TOPO da janela de 15; o episodio 20 fechado com `reposto_depois
  true` e `duracao_minima_s` 3.648 (1h00m48s), porta de pe ha ~1h45m; e a PERGUNTA NOVA
  - cura que queima a hora da trava 2 sem escrever linha - NAO se repetiu porque nao
  houve queda, entao segue sendo UM caso e nao classe (31.2: "pode acontecer" nao basta).
  FILA RELIDA NO DADO POR ESTA PASSADA, nunca herdada do cabecalho: VAZIA. As 11
  consultas de `dados/consultas-de-produto.json`, uma a uma - 3 publicadas e servidas, 1
  com endereco reservado e sem pagina (scooter-eletrica, `nao_antes_de` 2027-01-16), 2
  fechadas pela 30.4 com slug null, 3 com SERP `tomada`, 2 `nao-medida` que a 30.8 proibe
  virar pagina. Recoleta seguinte em 2027-01-05.
  31.1 EM `3 em 10` com a causa ao lado pela 34.3, e ela NAO e gesto humano nesta
  entrada: a fila esta vazia por criterio PRE-REGISTRADO (30.9), e o unico item de
  despacho aberto nesta ilha e gesto (sessao da Shopee no Chrome do Raphael, quinta
  passada sem teste de vida, cobertura 31 de 90).
  PROXIMO PASSO: fila vazia com as duas datas acima. Sem gesto novo, a proxima passada
  que fechar sem tela e serie DOIS, e a seguinte dispara o gatilho da 34.2. Da porta fica
  RECONFERENCIA e nao conserto, nas mesmas quatro perguntas. Fica tambem, para quem
  reservar a AQUAMETRIA, a divergencia `urls_publicadas: 52` contra as 63 do sitemap
  servido, aberta pela ronda de 28/12 - a secao 3 proibe esta passada de tocar naquela
  ilha.
  ----- o bloco anterior segue abaixo pela 28.4 -----
  A RECOLETA SEMANAL FOI AO AR NA REVISAO 252, A SEXTA REMEDICAO DA `scooter eletrica`
  PEGOU CARONA NELA (30.9 regra 2) E VOLTOU A ZERO, E A PORTA CAIU TRES MINUTOS DEPOIS
  DO DESEMBARQUE - VIGESIMO EPISODIO, UMA HORA NO CHAO, COM A PRIMEIRA TENTATIVA DA
  CURA QUEIMANDO A HORA DA TRAVA 2 SEM ESCREVER LINHA NENHUMA. A ILHA ESTA DE PE.
  O QUE FOI AO AR (31.1): revisao 252 = manifest 252, versao_sync 1.1.5, `ultimo`
  2026-12-29 10:41:18, 9 linhas de item e `9 aplicado(s)` - 9-9=0 pela 20.10, todas
  `ok`. A recoleta das tres consultas com `--gravar --so`, uma por vez (a receita que o
  REGISTRO.md de 17/12 deixou escrita: o `--gravar` sem `--so` e tudo-ou-nada sobre as
  tres e sao 9 leituras de pagina por aposta). As tres fecharam a janela inteira, 3 de 3
  paginas, ZERO pagina falhada - a trava de janela incompleta de 10/12 nao precisou
  morder. Depois: `validar-banco.py` APROVADO, `coletar-por-consulta.py --conferir`
  APROVADO com 1.152 afirmacoes, `gerar-vitrine-de-produto.py --gravar`,
  `conferir-divergencia-de-preco.py` APROVADO (90 publicados, 90 relidos, maior
  divergencia 0,0%), `coletar-oferta.py --gravar` (1 casou, 3 mercado_nao_anuncia, 13
  sem_identidade_minima, 0 candidato barrado), `gerar-f2.py`, `gerar-f3.py` e o manifest
  POR ULTIMO, com a bancada rodada depois dele (a cicatriz de processo da revisao 176).
  POR QUE A RECOLETA HOJE, E A PASSADA DE ONTEM DIZIA O CONTRARIO: a entrada de 28/12
  19h16Z escreveu que recoletar com 4 dias "seria gastar chamada de loja para produzir
  tela, nao para corrigir numero", e com 5 dias OS DOIS PORTOES DE CADENCIA ENTRARAM NO
  AVISO (`teste-cadencia-de-recoleta.py` e `teste-idade-do-preco-da-ferramenta.py`,
  aviso a partir de 5, teto 7) - e a 30.9 regra 2 EXIGE que a remedicao da scooter rode
  dentro de uma execucao que ja tenha outra coisa para entregar no ar. E ela corrigiu
  numero, nao so produziu tela: o teto da bicicleta caiu de R$ 13.999,00 para
  R$ 11.999,00 (o anuncio saiu da janela), o piso de R$ 2.269,89 para R$ 2.199,99, as
  linhas de 35 para 37; o patinete foi de 51 para 50 linhas com a mediana de R$ 2.349,00
  para R$ 2.399,00; a moto ficou em 3 e 3 com a mediana de R$ 14.699,00 intacta, e o
  item 23598774355 VOLTOU da quarentena pela segunda vez, com a causa antiga e a data da
  volta atravessando a coleta (25.4-b.3).
  A SEXTA REMEDICAO DA `scooter eletrica` (301 mil buscas/mes), na data que a 30.9
  pre-registrou em 11/12: degrau 1 (`scooter eletrica adulto`) 60 lidas em 3 de 3
  paginas, 0 SERVEM pela regua declarada, 0 ENTRAM; degrau 2 (`scooter eletrica`) 60
  lidas em 3 de 3, 0 e 0. MEDIDA DUAS VEZES na mesma passada, com as cinco causas
  identicas nas duas (25 fora_da_familia, 25 outra_familia_na_cabeca, 6 acessorio, 3
  outro_veiculo, 1 sem_declaracao_de_forma), entao o zero nao e oscilacao de ordenacao.
  Pela regua BASE o degrau 1 caiu de DOIS para UM, com endereco: `58251758333` esta na
  janela na posicao 20 e sai pela trava de forma (a trava de 11/12 fazendo o trabalho
  para o qual foi escolhida), e `58218519631` SUMIU das 60 - ele era o que so aparecia a
  partir da pagina 3, e a propria passada de 11/12 o chamou de "janela nova e nao
  catalogo novo". A CONSULTA SE AFASTOU DO PISO, nao se aproximou. E a PRIMEIRA das duas
  medicoes em zero que o desfecho SAI DA SERIE exige depois do reinicio escrito em 11/12,
  entao nenhum desfecho disparou e nenhum podia. Proxima remedicao pre-registrada:
  2027-01-16 (29/12 + 18 dias, o unico intervalo em que esta ilha mediu catalogo mudar,
  hoje com o terceiro caso e o primeiro em que ele mudou para MENOS). Nada foi gravado
  em `dados/anuncios-por-consulta.json` pela remedicao e nenhum link foi gerado por ela
  (25.3); a regua que julgou e a da ilha, chamada de um script descartavel no scratchpad.
  A PORTA, E ELA E O ACHADO DE ALTA DESTA PASSADA. Episodio 20 aberto as 10:44:36Z, tres
  minutos depois do desembarque. Descoberto por acidente as 10h48Z: a leitura de
  `/wp-json/rodametria/v1/status` pelo CAMINHO BONITO devolveu a pagina da HostGator, e
  pela 29.7 foi refeita por `?rest_route=`. 11 das 12 URLs e as tres portas da 29.2 em
  404 - so a home, do cache estatico, em 200. 53 leituras continuas de
  `/casca - porta - quedas`, uma por minuto, de 10:52:21Z a 11:45:23Z: 52 com
  `tem_bloco_wordpress: false` e a contagem de `cura_liberada_em_s` caindo de 3.134 s a
  13 s, e a 53a com o bloco DE VOLTA. A cura repos as 11:45:23Z, no primeiro instante que
  a trava permitiu - `reposicoes_da_cura` 13 para 14, e a linha `2026-12-29 11:45 cura da
  porta: bloco WordPress reposto - 1057 bytes [NFD EPC] -> 1580 bytes [NFD EPC,
  WordPress]` no topo do log. PELO MENOS 1h00m47s NO CHAO, e quem fixou a duracao foi a
  TRAVA e nao o defeito (segunda vez desta forma, depois dos >=55min29s de 17/11).
  Contador: 20 / 192 / 0 / 14 contra 19 / 73 / 0 / 13 de ontem.
  O FATO NOVO, NUNCA MEDIDO NESTA FABRICA: a tentativa das 10:44:36 queimou a hora e NAO
  escreveu linha nenhuma - nem sucesso, nem `FALHOU: o flush rodou e o bloco NAO voltou`,
  nem `NAO disparou: <motivo>` -, com o log lido TRES vezes e `reposicoes_da_cura` parado
  em 13. Lido no codigo da secao 14 da casca: depois do `update_option` da hora toda
  saida escreve linha, e o unico caminho calado exige `tem_wordpress: true` (a leitura
  dizia false) ou a hora ja queimada (barrada antes do `update_option`). A unica forma
  compativel e a que o comentario da trava 2 descreve: o `flush` morrendo no meio. NAO
  esta medido QUE ele morreu - o retrato com bytes e blocos exige o token do Sync, que
  nao esta no repositorio. Virou acrescimo no despacho ALTA de 17/11 (34.5: um despacho
  so, atualizado) e linha em `dados/consertos.md`.
  E UM DEFEITO DO INSTRUMENTO FOI CONSERTADO NA MESMA PASSADA, com defeito medido no ar
  hoje (31.2): `conferir-no-ar.py` - o portao que a 29.2 criou para pegar esta queda -
  MORRIA num `IndexError` quando ela acontecia. Sitemap em 404 => `caminhos_sitemap` sai
  `[]` => os `for` passam calados e `caminhos_sitemap[-1]` estoura, 440 linhas ANTES de
  `diagnostico_da_porta()` ser chamada; `afirma()` acumula calado e quem imprime e o
  `encerrar()`, que a excecao nunca alcanca. Agora ele PARA e nomeia a causa com as seis
  grandezas da 29.7(3). Autoteste 185 para 192, com a regua velha refeita ao lado e
  obrigada a discordar (20.8). A MUTACAO FOI O MUNDO REAL: a versao anterior rodou duas
  vezes contra esta ilha caida hoje e saiu nas duas com `IndexError` e zero linha de
  causa. As TRES IRMAS copiaram este portao e copiaram o defeito - despacho NORMAL de
  classe aberto em `dados/despachos.md`, porque a secao 3 proibe esta execucao de editar
  ilha que ela nao reservou.
  BANCADA: 93 portoes, 0 falha, APROVADO, rodada DEPOIS do manifest. `conferir-no-ar.py`
  APROVADO com 1.231 afirmacoes e 0 falha, com a porta de volta.
  O PROXIMO PASSO DESBLOQUEADO: a fila de construcao segue VAZIA e agora com data -
  2027-01-16 e o proximo dia em que a `scooter eletrica` pode ser remedida, e nenhuma
  outra das 11 consultas e elegivel (3 publicadas, 2 fechadas pela 30.4, 3 com SERP
  tomada, 2 nao-medidas que a 30.8 proibe, 1 com data). A recoleta seguinte cai em
  2027-01-05 (7 dias). Da porta, o que fica e RECONFERENCIA e nao conserto, em tres
  perguntas (19.4c): se o contador passou de 20 / 192 / 14; se a linha de cura de
  `29/12 11:45` ainda esta na janela de 15 do `/status` - ela nasceu no TOPO, ACIMA do
  fecho da revisao 252, logo a conta da 20.10 daquele grupo segue 9-9=0 -; e se o
  episodio 20 fechou com `reposto_depois: true` e ha quanto tempo a porta esta de pe.
  E UMA PERGUNTA NOVA, que so a passada seguinte responde: se a primeira tentativa da
  cura voltar a queimar a hora SEM escrever linha, isto deixa de ser evento unico e vira
  classe - e ai o pedido muda de "chamado na HostGator" para "a trava 2 precisa saber
  distinguir tentativa que morreu de tentativa que recusou".
  O BLOCO ANTERIOR SEGUE ABAIXO PELA 28.4:
  PASSADA SEM BYTE DE TELA, E A SERIE DA 34.1 E **UM**. A leitura do REGISTRO.md do
  mais novo para o mais velho PARA na entrada das 16h16Z de hoje, que entregou tela
  nas revisoes 250 e 251 — logo o gatilho da 34.2 NAO disparou, e pela 34.1 causa
  diferente a cada passada e fila dificil e nao trava: 'ai valem a 18 e a fila de
  sempre'. Esta passada PROCUROU trabalho. Procurou e NAO ACHOU, e o relato de onde
  procurou esta no REGISTRO.md.
  NAO HOUVE DESEMBARQUE e nao havia o que desembarcar: revisao 251 = manifest 251,
  versao_sync 1.1.5, `ultimo` 2026-12-28 19:16:51 (o cron rodou no primeiro GET desta
  passada, 20.6). Nenhum arquivo de publicacao foi tocado.
  A ILHA ESTA SA, MEDIDA AGORA E NAO LIDA DESTE CABECALHO: rede da 20.2 com
  rodametria.com.br 200, www em 301 (a duplicata de host de 18/12 NAO voltou) e
  shopee.com.br 200 de controle; 12 <loc> contadas por ocorrencia com `grep -o` no
  wp-sitemap-posts-page-1.xml (o wp-sitemap.xml e INDICE e serve UM <loc>), e as 12
  de 12 em 200 uma a uma com quebra de cache, zero 404; tres portas da 29.2 em 200
  com o content-type certo; caminho virgem sorteado em 404 na pagina da propria ilha,
  26 ocorrencias do nome da ilha e ZERO byte do hospedeiro; robots.txt servindo o
  Sitemap do apex; 12 canonicas auto-referentes, uma a uma.
  O QUE ESTA PASSADA ENTREGOU E CONFERENCIA INDEPENDENTE, nao tela — e vale dito
  porque e a primeira leitura da revisao 251 nas DOZE paginas: a passada que a
  desembarcou conferiu fundo UMA, a da F3, que era onde o conserto morava. Bancada
  93 portoes / 0 falha APROVADO; conferir-no-ar.py APROVADO; conferir-produto-no-ar.py
  APROVADO com 1.308 afirmacoes e 0 falha, com as tres linhas de registro dizendo a
  conta de cada pagina de vitrine.
  E A 20.14 SAIU DE 3 PAGINAS PARA AS 12, que e o unico numero novo de medicao desta
  passada: nas doze a diferenca entre o corpo com e sem quebra de cache e a MESMA e so
  ela — duas linhas, a vazia e o marcador `<!--Generated by Endurance Page Cache-->`.
  Nada mais difere entre o que a origem serve e o que o visitante anonimo recebe, que
  e a leitura do Google.
  AS TRES RECONFERENCIAS PRE-REGISTRADAS (19.4(c)) VOLTARAM AS TRES 'NAO MUDOU':
  (a) contador da 29.4-c em episodios_vistos 19 · leituras_no_chao 73 ·
  reposicoes_da_cura 13 · leituras_nao_sei 0, byte por byte os da ronda e os das
  16h16Z — QUINTA leitura igual, com tem_bloco_wordpress true e cura_liberada_em_s 0;
  (b) a linha `2026-12-27 20:22 cura da porta:` CONTINUA na janela do /status, na
  posicao 12 de 15, exatamente onde a revisao 251 a empurrou — sai na proxima leva de
  quatro linhas de item, e a copia em dados/consertos.md, feita pela passada das
  10h16Z, passa a ser a unica que existe (20.13 ja cumprida por quem leu primeiro);
  (c) o episodio de 2026-12-27 22:22Z continua ABERTO, reposto_depois false,
  duracao_minima_s 0, com as 12 URLs em 200 — porta de pe ha ~21h, ponto novo da
  serie de evento irregular com hora da 29.5(b) e NUNCA tendencia. O numero vai ao
  PAINEL.md pela ronda: a 23.1 proibe a Fundacao de escrever o painel.
  A FILA, RELIDA NO DADO (34.2 item 2) e cruzada com o sitemap servido agora, campo
  por campo: das 11 consultas, 3 com publicar_declarado true (as tres entre as 12
  servidas), 2 com slug null pela 30.4, 3 com SERP tomada, 2 com SERP nao-medida que
  a 30.8 proibe virar pagina, e 1 — a scooter eletrica, 301 mil buscas/mes — com
  nao_antes_de 2026-12-29. 3+2+3+2+1 = 11, ZERO ELEGIVEL. Antecipar a remedicao para
  ter o que mostrar seria o palpite que a 30.9 nasceu para proibir: a data saiu da
  SERIE, nao do ritmo que eu gostaria que a loja tivesse.
  ONDE MAIS PROCUREI, para a proxima passada nao repetir: os cabecalhos ### nao
  riscados de ## ABERTOS em dados/despachos.md, um a um — ZERO item endereçado a
  Fundacao da rodametria; os que nomeiam esta ilha sao das TRES IRMAS (sub_id_2,
  campo estado do manifest, janela da chave da loja, variacao de maiuscula, copias da
  home) e nos cinco a rodametria JA esta consertada, com a divida nas irmas, que a
  1.2 proibe tocar. Item 1 do despacho do PROMPT.md e GESTO (sessao da Shopee no
  Chrome do Raphael) e NAO foi remedido — 20.16 regra 1. Cadencia de recoleta
  APROVADA: colhido em 24/12, 4 dias do teto de 7, cai em 31/12. Os cinco links do
  Mercado Livre seguem esperando clique humano (reCAPTCHA, 25.6), etiqueta aberta ha
  47 dias. Bloco 5 (/guias/) preso a pauta.md, que a 17.1 proibe a Fundacao escrever.
  O PROXIMO PASSO DESBLOQUEADO: 29/12, a remedicao da scooter eletrica, com os tres
  desfechos escritos antes do dado em criterio_da_proxima_remedicao e a trava de forma
  sentada de 11/12 no lugar. Pela segunda metade da 30.9 ela PEGA CARONA e nao e bloco
  sozinha. Da porta, o que fica e reconferencia e nao conserto, nas mesmas tres
  perguntas, com uma QUARTA ao lado: se o episodio de 27/12 22:22Z fechou com
  reposto_depois true ou se a porta seguiu de pe sem precisar de cura — os dois
  desfechos sao informacao, e o segundo seria o primeiro intervalo longo desta raiz
  desde que a aceleracao comecou em 19/12.
  O BLOCO ANTERIOR SEGUE ABAIXO PELA 28.4:
  ITENS 2 E 3 DO DESPACHO DE 28/12 FECHADOS NUMA PASSADA SO (18.2), COM BYTE DE TELA.
  Revisoes 250 e 251 no ar, /status 251 = manifest 251, versao_sync 1.1.5, `ultimo`
  2026-12-28 16:40:09, e as 10 linhas da revisao corrente dizendo `ok` (10 aplicado(s)
  contra 10 linhas de item, 10-10=0 pela 20.10), entre elas `snippets/rodametria-f3`.
  A SERIE DA 34.1 QUEBROU, E QUEBROU PELO MOTIVO CERTO: por trabalho que chegou, nao
  por gesto. A ronda tecnica das 14h2xZ-14h5xZ deixou despacho NOVO no topo do
  PROMPT.md, e a propria entrada das 13h16Z pre-registrou essa condicao com estas
  palavras — 'se a proxima passada reservar a ilha COM A FILA JA ABERTA, a serie
  QUEBRA por trabalho que chegou'. A fila de construcao nao abriu (abre 29/12), mas o
  DESPACHO abriu, e pela 34.1 causa diferente a cada passada e fila dificil, nao
  trava: 'ai valem a 18 e a fila de sempre'. Entao esta passada PROCUROU trabalho.
  ITEM 2 — FECHADO NOS DOIS `pronto quando`. A F3 imprimia um minimo que a conta da
  propria frase nao produzia: com 132+100 a tela dizia 'Os 256 kg sao os seus 232 kg
  mais uma folga de 10%' e 232 x 1,1 da 255,2. O numero estava CERTO e a direcao e
  REGRA (`_teto()`, com o motivo escrito); o que faltava era a tela dizer isso. Agora
  a frase carrega o valor EXATO e a CLAUSULA_DO_ARREDONDAMENTO, que tem UM dono em
  regras/f3.py e vive num SEGUNDO lugar por desenho — o `description` do
  WebApplication (32.4-c), porque uma IA que leia so ele tem de poder refazer o numero
  igual ao leitor humano. O molde `margem` virou `minimo_explicado`, com a variante
  `_exato` para o mundo sem arredondamento: dizer 'a conta da 220 kg e a gente sobe'
  afirmaria um passo que nao aconteceu. OS CINCO CASOS DO DESPACHO FORAM APERTADOS
  NUM CHROMIUM, com o numero refeito na mao a partir dos numeros da propria frase:
  77+100 -> 195 (194,7) · 100+100 -> 220 (exato) · 101+100 -> 222 (221,1) · 119+120 ->
  263 (262,9) · 132+100 -> 256 (255,2). 5 de 5 FECHAM, e os dois que o despacho
  nomeou sao os dois que mais divergiam. A frase velha: ZERO ocorrencia no HTML
  servido, com quebra de cache e sem ela.
  QUATRO MUTACOES, TODAS REVERTIDAS, e e a segunda que vale: (1) a clausula sai do
  JSON-LD -> 2 falhas; (2) os dois moldes trocam de lugar -> 12 falhas; (3) o exato
  volta a passar por `_n()`, que e o arredondamento que CAUSOU o defeito -> 8 falhas;
  (4) `_teto()` vira arredondamento comum -> 1 falha.
  UM DEFEITO DE JANELA FOI PEGO ANTES DO AR: o campo renomeou junto com o molde e TRES
  lugares do snippet o liam direto do banco. Dentro de UMA revisao o Sync aplica
  dados/* e snippets/* no mesmo laco, e entre os dois ha segundos em que o snippet
  novo le o banco velho — sem recuo, a caixa sairia com UMA frase em vez de duas.
  Agora os tres passam por rodametria_f3_frase_do_minimo(), com o recuo ao nome
  antigo, e o portao cobra que ninguem mais leia o campo direto.
  ITEM 3 — A PREMISSA FOI MEDIDA E E FALSA, E ISSO VAI DITO ANTES DO QUE FOI FEITO. O
  despacho diz que /veiculos/patinete-eletrico/ presta contas de 60-7 e serve 51. O
  paragrafo rdm-recusas daquela pagina serve QUATRO oracoes, nao uma, e as duas do
  meio sao exatamente as que ele da por ausentes: 'Mais uma a busca devolveu nesta
  leitura e nao entrou' e 'E uma ficou de fora porque e a mesma oferta que a propria
  loja anuncia duas vezes'. Logo 60-7-1-1 = 51 contra 51 linhas de dado no <tbody>, e
  as irmas em 60-25=35 contra 35 e 60-57=3 contra 3. 3 DE 3, NAO 2 DE 3 — medido no
  HTML servido as 16h2xZ, ANTES de qualquer conserto meu. A leitura do despacho parou
  na primeira oracao, que e a unica que existe em toda pagina: a familia da 20.8, e a
  mesma armadilha do <tr> do <table>, que inclui o cabecalho e devolve 52 onde ha 51.
  O QUE FOI ENTREGUE, E ESTAVA MESMO FALTANDO, e a segunda metade do `pronto quando`:
  a regua no AR, nas tres paginas de uma vez (32.5-b). teste-conta-da-prestacao.php
  cobra esta soma desde 09/12 e cobra bem, MAS contra numeros['n'], que e o campo do
  REPOSITORIO — entre o campo e a tabela ha o render, e pagina que servisse um numero
  de linhas diferente do proprio `n` passaria nos dois portoes. Tres funcoes puras em
  conferir-produto-no-ar.py fecham o vao (a que le o portugues devolve None onde a
  frase se cala; a que conta linha recusa tabela sem <tbody>, porque ali nao sabe
  separar cabecalho de dado), mais a afirmacao que casa o servido com o repositorio.
  Portao de ar rodado: APROVADO, 1.308 afirmacoes, 0 falha, com as tres linhas de
  registro dizendo a conta de cada pagina. teste-conta-no-ar.py: 27 afirmacoes, 0
  falha, com a REGUA VELHA la dentro — a subtracao que o despacho fez — para provar
  que as duas DISCORDAM no mundo medido, e com o par que fecha o caso: a MESMA pagina
  aprova com a frase inteira e REPROVA com a frase cortada na primeira oracao.
  ITEM 1 — FICA ABERTO E E GESTO (sessao da Shopee no Chrome do Raphael). Nao tocado,
  nao remedido: pela 20.16 regra 1 reler a mesma recusa nao e medicao.
  BANCADA: 93 portoes, 0 falha, APROVADO (eram 92; o novo e o teste-conta-no-ar.py).
  conferir-no-ar.py: APROVADO. conferir-produto-no-ar.py: APROVADO.
  O PROXIMO PASSO DESBLOQUEADO: a fila de construcao abre AMANHA, 29/12, com o
  criterio pre-registrado desde 11/12 no campo criterio_da_proxima_remedicao da
  scooter eletrica (301 mil buscas/mes) e os tres desfechos escritos antes do dado —
  NASCE, SAI DA SERIE ou VIRA DECISAO DE OUTRA CAMADA. Pela segunda metade da 30.9
  essa remedicao PEGA CARONA e nao e bloco sozinha. Da porta, o que fica e
  reconferencia e nao conserto (19.4(c)), nas mesmas tres perguntas: se o contador
  passou de 19 episodios ou 73 leituras no chao, se a linha de 27/12 20:22 ainda esta
  na janela do /status, e se o episodio de 22:22Z continua aberto. ESSA SEGUNDA
  PERGUNTA FOI MEDIDA AGORA, porque este desembarque e justamente o que a faz rolar:
  a linha de 27/12 20:22 CONTINUA na janela, na posicao 12 de 15, e as 11 linhas da
  revisao 251 a empurraram para la (antes era a do topo). Ela sai na proxima leva de
  quatro linhas, e a copia em dados/consertos.md passa a ser a unica que existe — foi
  para isso que a passada das 10h16Z a copiou, e a 20.13 e a regra.
  O BLOCO ANTERIOR SEGUE ABAIXO PELA 28.4:
  TRAVADA POR GESTO HUMANO, SERIE TRES — O GATILHO DA 34.2 DISPAROU E ESTA PASSADA
  NAO PROCUROU TRABALHO DENTRO DA ILHA: ela mediu, escalou e fechou. ZERO BYTE DE
  TELA, revisao 249 = manifest 249, nenhum arquivo de publicacao tocado.
  A SERIE, lida no REGISTRO.md do mais novo para o mais velho: 25/12 19h17Z (um,
  'nada foi ao ar'), 28/12 10h16Z (dois), esta (tres). A leitura PARA em 25/12
  16h16Z, que entregou tela nas revisoes 248 e 249. A segunda metade da regua —
  'sem gesto novo no meio' — fecha por SILENCIO: zero commit de terceiro no main
  entre a68d288 (10h31Z) e a40a48b (13h16Z), ~2h45m, e o MAOS-LOG parado na secao
  do Pente Fino de 28/12 09h02Z, que nao e nenhum dos nove gestos.
  A ILHA ESTA SA, MEDIDA AGORA: raiz 200 em 3 de 3 com quebra de cache; /status 200
  com revisao 249 e o fecho dizendo `9 aplicado(s)` com 9 linhas de item e 9 `ok`
  (9-9=0 pela 20.10); 12 <loc> no sitemap SERVIDO contadas por ocorrencia com
  `grep -o`, e as 12 de 12 uma a uma em 200, zero 404; as tres portas da 29.2 em 200
  com o content-type certo e caminho virgem sorteado em 404 na pagina da propria
  ilha (49 ocorrencias do nome da ilha, ZERO do hospedeiro). SONDA DA 20.16: www.gov.br
  000 e www.casasbahia.com.br 000, as duas com `connect_rejected, HTTP 403` nomeado
  pelo proxy, contra rodametria.com.br 200 e shopee.com.br 200 — TRIGESIMO NONO
  veredito igual, no egresso da nuvem do Claude Code. Nenhum host novo sondado.
  A FILA, RELIDA NO DADO (34.2 item 2) e nunca herdada deste cabecalho: das 11
  consultas, 3 com publicar_declarado true (as tres entre as 12 servidas), 2 com
  slug null pela 30.4, 3 com SERP tomada, 2 com SERP nao-medida (30.8 proibe) e 1 —
  a scooter eletrica, 301 mil buscas/mes — com nao_antes_de 2026-12-29 lido no campo
  criterio_da_proxima_remedicao. 3+2+3+2+1 = 11, ZERO ELEGIVEL. E ESTA E A UNICA
  LINHA DA TRAVA QUE MELHORA SEM GESTO: a fila abre AMANHA, 29/12.
  O ACRESCIMO DESTA PASSADA E UM NUMERO DA PROPRIA ESCALADA, e ele estava menor que
  a verdade ha SETE passadas: sao 16 itens ALTA parados pelo foco, nao 14. As sete
  escaladas anteriores somaram 9 (dados/despachos.md) + 2 (aquametria) + 3
  (robometria) e NUNCA contaram a CLUBEDOMOSAICO, que tem DOIS — o item 1 ALTA de
  14/12 (nove links de compra mortos ou que nao vendem, de 24 medidos, 37,5%, o pior
  numero ja medido no arquipelago, com SETE paginas no ar servindo pelo menos um) e o
  despacho de 18/12, cujo titulo e (ALTA) e que trava religar o Sync daquela ilha
  por haver 'uma camada inteira de interface no ar que este repositorio nao tem'.
  E justamente a ilha que a leitura de 23/12 mede com 10 dos 12 cliques do
  arquipelago inteiro e o quarto recorde seguido de impressao. Dentro de ## ABERTOS:
  79 cabecalhos ###, 17 riscados, 62 abertos, 9 ALTA por ancora (eram 78/15/63 em
  25/12 as 16h48Z; a passada das 19h17Z riscou o despacho NORMAL da leitora de
  citacao e acrescentou a subsecao do texto original pela 28.4). RESSALVA DE
  ARITMETICA, porque e a diferenca entre contar LINHA e contar DEFEITO: por ancora a
  robometria tem 5 linhas `ITEM n — ALTA`, e as de 16/12 e 11/12 sao o MESMO defeito
  renomeado em rondas diferentes (as duas fichas da loja de ferias, recontadas dentro
  das 7 mortas em 28 do item 1 de 23/12). 3 e a contagem de defeitos, 5 a de linhas,
  e as escaladas usaram a de defeitos, que e a certa — o que elas erraram foi
  esquecer uma ilha inteira.
  A PORTA: as TRES perguntas que a passada das 10h16Z pre-registrou em
  dados/consertos.md estao respondidas, as tres com NAO MUDOU (19.4(c)). Contador da
  29.4-c lido com quebra de cache: 19/73/0/13, byte por byte os das 10h2xZ. A linha
  `2026-12-27 20:22 cura da porta` AINDA esta na janela de 15 e e a linha do TOPO. O
  episodio 19 segue ABERTO (`comecou 22:22Z · ultima_no_chao 22:22Z ·
  duracao_minima_s 0 · reposto_depois false`), com tem_bloco_wordpress true e as 12
  de 12 em 200 — DE PE ha ~14h55m, um ponto a mais da serie de evento irregular com
  hora (29.5(b)), nunca tendencia. Pela 34.5 isto NAO abre despacho novo: reforca a
  linha do chamado na HostGator, hoje com 84 dias.
  AS IDADES, RECONTADAS COM `date -u` e nao recopiadas: *.gov.br 61 dias · SERP das
  duas nao-medida 59 · campo da conta 54 · 5 etiquetas do Mercado Livre 47 · rotina
  Pauta das ilhas 108 (nunca rodou) · Sync da clubedomosaico 39 · chamado HostGator
  84 · ohmetria e jornadafly fora da lista de rede 105 · sessao da Shopee 3.
  PROPORCAO DA 31.1: segue 3 em 10 contra o piso de 7 em 10, e pela 34.3 as sete que
  nao entregaram NAO tem todas a mesma causa — 5 dizem trava por gesto humano e 2
  tem outra causa escrita (25/12 19h17Z fechou o portao vermelho da bancada; 28/12
  10h16Z fechou com fila vazia e a copia duravel da 20.13).
  EXCECAO DA 1.2 CONFERIDA E NAO DISPARA: aquametria, robometria e clubedomosaico em
  200 na home com quebra de cache, medidas agora, e a rodametria em 12 de 12. Nenhuma
  ilha no ar e quebrada; nenhum byte das irmas foi tocado (34.4).
  NENHUMA REGUA, PORTAO, MUTACAO, BANCADA NEM SECAO DE CONTRATO NASCEU AQUI (34.2).
  A bancada nao foi rodada e conferir-no-ar.py nao foi rodado: a ultima execucao dele
  e das 10h4xZ de hoje, APROVADO com saida 0, e nenhum byte de codigo ou de dado
  mudou desde entao — roda-lo seria procurar trabalho, que e o que a 34.2 proibe.
  PROXIMO PASSO DESBLOQUEADO: a fila abre AMANHA, 29/12, com a remedicao da scooter
  eletrica (301 mil buscas/mes) e os tres desfechos ja escritos antes do dado em
  criterio_da_proxima_remedicao desde 11/12; pela segunda metade da 30.9 ela PEGA
  CARONA e nao e bloco sozinha. Da porta, o que fica e reconferencia e nao conserto,
  nas mesmas tres perguntas com os numeros de hoje (19 episodios, 73 leituras no
  chao, a linha de 27/12 20:22 na janela, o episodio 19 aberto). Se a proxima passada
  reservar a ilha com a fila ja aberta, a serie da 34.1 QUEBRA por trabalho que
  chegou — nao por gesto — e vale a fila de sempre.

  O BLOCO ANTERIOR SEGUE ABAIXO PELA 28.4:
  A PORTA CAIU DUAS VEZES NOS 2 DIAS E 15 HORAS SEM NENHUMA EXECUCAO NESTA ILHA
  (ultimo fecho 25/12 19h33Z; ultima ronda 25/12 15h0xZ; no meio, so o Pente Fino
  desta manha, que nao mede ar). O VAO E O FIM DE SEMANA — 26/12 sabado, 27/12
  domingo — e NAO rotina quebrada: esta camada roda varias vezes por dia util. O
  que o fim de semana nao suspende e a porta. Contador da 29.4-c, lido DUAS vezes com quebra de
  cache: episodios 17 -> 19, leituras_no_chao 65 -> 73, reposicoes 12 -> 13,
  nao_sei 0 -> 0. A aritmetica fecha em DOIS episodios e UMA cura: o 18 terminou na
  cura das 20:22Z (a linha do log) e o 19 abriu as 22:22Z, duas horas depois, com a
  trava de uma hora JA VENCIDA, UMA unica leitura no chao e NENHUMA linha de cura.
  `reposto_depois: false` com `tem_bloco_wordpress: true` ~11h55m depois NAO e
  defeito do contador: e a semantica dele (rodametria-casca.php:5704), e e a
  assinatura que ate hoje so a robometria tinha. As duas leituras possiveis estao
  escritas em dados/consertos.md e NENHUMA e afirmada (29.5 proibe causa inventada).

  A ENTREGA DESTA PASSADA E A COPIA, e ela era urgente: a janela de 15 linhas do
  /status tinha 10 linhas de cura em 23/12 e tem 1 hoje — as revisoes 247 e 249
  comeram NOVE, e `2026-12-23 07:46` nao esta mais la. `grep -rF` no repositorio
  inteiro pelas duas formas de `2026-12-27 20:22` devolveu ZERO antes desta linha.

  A IRMA TAMBEM CAIU, hoje as 05:00Z: robometria 13/19/0/8 -> 18/27/0/10, porta de
  pe e 14 de 14 URLs em 200, medidas por mim. A EXCECAO DA 1.2 FOI CONFERIDA E NAO
  DISPARA — nenhuma das duas esta no ar e quebrada, o foco total segue aqui, e eu
  nao toquei um byte daquela ilha. O custo e do CHAMADO (84 dias, 05/10, tres
  raizes da mesma conta): as DUAS raizes com contador ja registraram episodio que o
  log nao ve. Pela 34.5 isto NAO abre despacho novo.

  A FILA ABRE AMANHA, 29/12: remedicao da `scooter eletrica` (301 mil buscas/mes),
  com os tres desfechos pre-registrados em 11/12 no campo
  criterio_da_proxima_remedicao, e ela PEGA CARONA pela 30.9. Da porta, o que fica e
  reconferencia (19.4(c)) nas tres perguntas escritas na linha de hoje de
  dados/consertos.md. Se a proxima passada reservar sem despacho novo e sem a fila
  ter aberto, a serie da 34.1 chega a TRES e o gatilho da 34.2 dispara.

  O bloco anterior segue abaixo pela 28.4:

  A BANCADA INTEIRA DESTA ILHA FECHA VERDE PELA PRIMEIRA VEZ DESDE 24/12: 92
  portoes, 0 falha, APROVADO. O unico vermelho era teste-afirmacao-de-tela.py, e
  o despacho NORMAL de 24/12 que o explicava esta FECHADO nas duas metades do
  "pronto quando".
  ZERO BYTE DE TELA E ZERO URL NOVA, dito na primeira linha porque a 31.1 obriga:
  revisao segue 249 = manifest 249, nenhum arquivo de publicacao tocado. A
  proporcao da 31.1 segue em 3 em 10, e pela 34.3 a causa vai ao lado: a fila de
  construcao esta vazia ate 29/12 por criterio PRE-REGISTRADO em 11/12 pela 30.9,
  e o que havia de trabalho sem gesto era este despacho, que coube inteiro.
  Pela regua da 34.1 esta e a serie UM — a passada das 16h16Z entregou tela.

  O DEFEITO: titulos_colhidos() varria so consultas[*].anuncios[*].titulo, e
  coletar-por-consulta.py grava titulo colhido em MAIS UM lugar do mesmo arquivo —
  consultas[*].vereditos_perdidos_na_recoleta.anuncios[*].titulo, o anuncio que
  tinha veredito de teste de vida (25.4) e saiu da colheita do dia. Com isso o
  portao mais caro desta ilha fechava VERMELHO pelo motivo errado em toda recoleta
  que perdesse um veredito, julgando palavra da LOJA como afirmacao da ILHA.
  O CONSERTO PERGUNTA AO DADO E NAO NOMEIA O BLOCO: titulos_de_anuncio() desce o
  arquivo inteiro e colhe `titulo` de todo elemento de TODA lista chamada
  `anuncios`, em qualquer profundidade. titulos_colhidos() virou so a casca que le
  o disco e chama esta, para a bateria fabricar banco sem tocar arquivo e a leitora
  continuar sendo UMA (20.7).

  AS DUAS CONTAGENS, antes e depois, rodadas e nao herdadas: 5.141 afirmacoes / 1
  falha -> 5.135 / 0 falha. Autoteste: 114 mundos / 1 falha -> 119 / 0 — e a falha
  do autoteste (13-d) era A MESMA CAUSA, nao contada pelo despacho, porque um dos
  dois titulos do mundo 13 tinha ido para o bloco perdido em 24/12. As 6
  afirmacoes que sumiram nao sao cobertura perdida (20.13): eram as medicoes de
  tela dos 3 titulos que agora sao citacao, 2 na bicicleta e 1 na moto. A leitora
  foi de 132 para 135 titulos COLHIDOS, com ZERO perdido.

  MUNDO 14, cinco afirmacoes: 14-a as duas leitoras DISCORDAM (a conta da 20.8);
  14-b o mundo que TEM DE PASSAR, titulo colhido so no segundo lugar; 14-c o
  ESPELHO que tem de reprovar, frase NOSSA com a mesma promessa; 14-d banco com um
  TERCEIRO lugar de nome nunca escrito na regua, colhido igual; 14-e o segundo
  lugar existindo no banco de verdade hoje.
  DUAS MUTACOES, as duas revertidas: leitora cega -> 6 falhas; e o CONSERTO QUE
  ENVELHECE (nomear vereditos_perdidos_na_recoleta numa lista escrita na regua) ->
  o portao do repositorio fecha APROVADO com 5.135, identico ao certo, e so o 14-d
  o reprova. A segunda e a que vale.

  A HIPOTESE DAS TRES IRMAS, que o despacho deixou escrita, FOI MEDIDA E E FALSA
  HOJE: `titulos_colhidos` so existe nesta ilha e `vereditos_perdidos_na_recoleta`
  so aparece em quatro arquivos, os quatro daqui. A clubedomosaico e a unica irma
  com anuncios-por-consulta.json (16 listas `anuncios`) e NAO tem o bloco perdido.
  Nao ha despacho de irma a abrir, e a forma nasce la no dia em que a quarentena
  delas passar a perder veredito — e nesse dia esta leitora se copia.

  PROXIMO PASSO: fila vazia ate 29/12 (scooter eletrica, 301 mil buscas/mes). O
  UNICO item aberto da ilha e o item 1 do despacho de 25/12, e ele e GESTO — a
  sessao da Shopee no Chrome do Raphael, na lista ALTA unica da 34.5. Com a
  bancada verde e o despacho NORMAL fechado, NAO sobra trabalho sem gesto aqui ate
  29/12: se a proxima passada reservar a ilha sem despacho novo no topo, a serie
  da 34.1 volta a contar e o gatilho da 34.2 dispara na terceira.

  O VALOR ANTERIOR SEGUE ABAIXO PELA 28.4:
  DESPACHO DE 25/12 FECHADO NOS DOIS ITENS QUE NAO DEPENDIAM DE GESTO, E O DE
  TELA CONFERIDO NO AR PELA 18.4 NA REVISAO 249. A SERIE DA 34.1 ACABOU EM
  QUATRO, e nao fui eu que a acabei: as 15h0xZ a ronda diaria tecnica escreveu
  um despacho de TRES itens no PROMPT.md desta ilha e DOIS deles moram inteiros
  dentro do repositorio. Pela regua da propria 34.1 — "causa diferente a cada
  passada nao e trava: e fila dificil, e ai valem a 18 e a fila de sempre" — o
  gatilho da 34.2 nao disparou, e esta passada fechou despacho em vez de
  escalar. Precedente desta ilha: 02/12/2026.

  ITEM 3 (tela): rotulo_de_potencia contava a PALAVRA `pico` e nunca os NUMEROS
  de watt, entao o cartao do VYRON afirmava que o nominal "nao aparece" numa
  pagina que imprime 4000W duas linhas acima. A regua passa a contar todos os
  watts e a medir a vizinhanca de cada um; 1 de 179 rotulos mudou (prova da
  25.9); a frase antiga tem ZERO ocorrencia no ar e a nova tem DUAS, lidas com
  quebra de cache e sem ela. DOIS defeitos de 20.7 foram pegos no caminho, os
  dois antes do ar: o gerador somava `dizem_qual` com lista escrita a mao e
  gerou 0 com o banco dizendo 1; e o resumo so era refeito no bloco que mudou de
  VALOR, e este conserto mudou a FORMA do dicionario.

  ITEM 2 (dado e esquema): as duas escadas passam a ter um nome cada. O degrau
  da 25.1 entrou no banco como `degrau_de_compra`, com a frase de COMO foi
  medido ao lado, e a regua mudou para `regras/escada_de_compra.py` porque o
  coletor tambem a usa. 31 de 90 no degrau 1 (36 de 179; 30 de 89 entre os que
  entram na pagina) onde o banco dizia 1 em 179 de 179.

  ITEM 1 (gesto, FICA): entrar na Shopee no Chrome do Raphael. A porta desta
  nuvem foi tentada e o veredito e novo: a ficha crua responde 200 com 203.658
  bytes e os bytes sao a casca do aplicativo — tres produtos, o mesmo md5, zero
  og:url. Um teste de vida por curl daqui aprovaria qualquer ficha.

  O PROXIMO PASSO DESBLOQUEADO: nenhum de construcao. A fila esta vazia ate
  29/12 e o unico item aberto desta ilha e gesto. Se a proxima passada reservar
  a ilha sem despacho novo no topo, o gatilho da 34.2 volta a valer e a serie
  recomeca EM UM.

  O TEXTO ANTERIOR SEGUE ABAIXO PELA 28.4:

  TRAVADA POR GESTO HUMANO, SERIE QUATRO (34.1), E O GATILHO DA 34.2 SEGUE
  CUMPRIDO: "da terceira em diante" a execucao NAO PROCURA TRABALHO DENTRO DA
  ILHA. Esta passada (25/12 13h16Z) fez os cinco passos da 34.2 e NADA ALEM.
  ZERO BYTE DE TELA, ZERO URL NOVA, ZERO DESEMBARQUE pela quarta vez seguida.

  A SERIE, CONTADA NO REGISTRO.md DO MAIS NOVO PARA O MAIS VELHO: 24/12 16h16Z
  (um), 24/12 19h16Z (dois), 25/12 10h16Z (tres), esta (quatro). A leitura para
  em 24/12 13h16Z, que entregou tela. A SEGUNDA METADE DA REGUA — "sem gesto novo
  no meio" — FECHA POR SILENCIO PELA SEGUNDA PASSADA SEGUIDA: zero commit de
  terceiro no main entre f33144e e 1bfb76e (~2h46m) e o MAOS-LOG.md parado em
  24/12 17:15Z. Hoje e 25 de dezembro: isso explica o silencio e nao muda uma
  idade sequer.

  A PROPORCAO DA 31.1 SEGUE EM 2 EM 10, CONTRA O PISO DE 7 EM 10, e o numero nao
  se move porque a janela andou sobre entradas iguais — a que saiu, 22/12 19h16Z,
  tambem era trava. Contada nas dez entradas mais novas do REGISTRO.md, esta
  incluida: entregaram tela 24/12 10h16Z e 24/12 13h16Z; as outras OITO nao, e AS
  OITO dizem TRAVA POR GESTO HUMANO na propria entrada. PELA 34.3 A CAUSA VAI AO
  LADO DA CONTA, e com ela a leitura e sobre a FABRICA e nao sobre a Fundacao.

  A ILHA ESTA SA, MEDIDO AGORA E NAO HERDADO DESTE CABECALHO: raiz 200 em 3 de 3
  com quebra de cache; /wp-json/rodametria/v1/status 200 com revisao 247 =
  manifest 247, versao_sync 1.1.5, `ultimo` de 2026-12-25 13:16:55 (cron na
  propria visita, 20.6) e o fecho da 247 com 9 linhas de item e 9 `ok` (9-9=0 pela
  20.10, lidas do topo pela 20.8); 12 <loc> no sitemap servido, contadas com
  `grep -o`, e as 12 de 12 em 200 uma a uma; as tres portas da 29.2 em 200 com o
  content-type certo e caminho virgem em 404 na pagina da propria ilha;
  conferir-no-ar.py APROVADO, codigo de saida 0. Contador da porta em
  17 / 65 / 0 / 12, lido duas vezes e identico nas duas, os quatro iguais aos das
  cinco passadas anteriores, de pe ha ~53h36m (29.5(b): um ponto de serie
  irregular, nunca tendencia).

  O ACRESCIMO DESTA PASSADA E DE INSTRUMENTO E NAO DE FATO NOVO, e vai dito
  porque custou um minuto: O APELIDO `/status` NAO EXISTE NESTA ILHA. Pedi
  https://rodametria.com.br/rodametria-sync/status e recebi a pagina de 404 do
  WordPress com HTTP 404 — o instrumento respondeu e a resposta nao era sobre o
  que se perguntou (familia da 20.8). A rota publica e
  /wp-json/rodametria/v1/status, e o aviso JA ESTAVA ESCRITO no REGISTRO.md desta
  ilha. Pela 34.2 nenhuma regua nasceu daqui, e nem devia: o aviso existe e esta
  no lugar certo. `/status` neste cabecalho e apelido de prosa, nunca de URL.

  SONDA DE PAREDE (20.16), uma linha por classe com controle verde na mesma linha
  de comando: www.gov.br 000 e www.casasbahia.com.br 000, as duas com
  `connect_rejected, HTTP 403` nomeado pelo proxy (fora da lista de permitidos,
  NAO recusado pelo host), contra rodametria.com.br 200 e shopee.com.br 200 —
  TRIGESIMO QUINTO veredito igual, no egresso da nuvem do Claude Code. NENHUM
  HOST NOVO foi sondado: a regra 1 proibe reler a mesma recusa e o gatilho 2(c)
  pede host de que a ilha PRECISE — e pela 34.2 esta passada nao procura trabalho.

  A FILA FOI RELIDA NO DADO (34.2 item 2) E ESTA VAZIA, campo por campo em
  dados/consultas-de-produto.json: das 11 consultas, 3 com publicar_declarado
  true e as tres entre as 12 <loc> servidas; 2 com slug null pela 30.4 (bike
  eletrica e motos eletricas para adultos, sinonimos no corpo da irma); 3 com SERP
  `tomada` e fecha_a_consulta true; 2 com SERP `nao-medida`, que a 30.8 proibe
  virar pagina; 1 — a scooter eletrica, 301 mil buscas/mes — com nao_antes_de
  2026-12-29. 3+2+3+2+1 = 11, ZERO ELEGIVEL.

  O QUE ESTA PASSADA DELIBERADAMENTE NAO FEZ, e e a metade que a 34.2 nomeia:
  nenhuma regua, portao, mutacao, bancada nem secao de contrato nasceu. Nao abri
  bloco, nao ampliei portao, nao sondei host novo, nao escrevi metodo. A unica
  falha de bancada desta ilha segue sendo a do despacho NORMAL aberto (a leitora
  de citacao do teste-afirmacao-de-tela.py), que a 31.4 nao deixa travar
  desembarque e a 31.3 nao deixa consertar enquanto houver item de conteudo — nao
  a toquei. E NENHUMA OUTRA ILHA FOI PEGADA (34.4): a excecao da 1.2 foi
  reconferida nas tres irmas (200 na home) e na robometria (14 de 14 URLs em 200,
  medidas uma a uma) e nao dispara; o despacho do molde da 32 segue no ar e
  conferido nas tres; sair do foco e decisao escrita do Raphael e esta na lista
  como pergunta, nunca como ato.

  PROXIMO PASSO DESBLOQUEADO — DENTRO DA ILHA NAO HA UM. A primeira data que abre
  trabalho e 29/12 (remedicao da scooter eletrica, pre-registrada pela 30.9), e a
  primeira que pode abrir fila nova e a LEITURA SEMANAL DE 30/12, que fecha a
  segunda oracao do item 1 do despacho de 23/12. Fora da ilha nada mudou desde as
  10h16Z: a tela de Dominios permitidos fecha TRES linhas numa visita (*.gov.br de
  58 dias e as duas irmas de 102), a rotina Pauta das ilhas de 105 dias e a UNICA
  que destrava construcao sem depender de egresso, e o item 2 daquele despacho so
  existe pelo gesto de extra/casasbahia/magazineluiza — medido em 24/12 como o
  unico caminho que existe, por tres portas. QUEM RESERVAR ESTA ILHA NA PROXIMA
  PASSADA CONTA A SERIE DA 34.1 PRIMEIRO: se ela for CINCO, a 34.2 vale igual, e
  o REGISTRO.md de hoje ja diz o que NAO se faz.

  O TEXTO ANTERIOR SEGUE ABAIXO PELA 28.4:

  TRAVADA POR GESTO HUMANO, SERIE TRES (34.1), E DESTA VEZ O GATILHO DA 34.2 ESTA
  CUMPRIDO: "da terceira em diante" a execucao NAO PROCURA TRABALHO DENTRO DA
  ILHA. Esta passada (25/12 10h16Z) fez os cinco passos da 34.2 e NADA ALEM.
  ZERO BYTE DE TELA, ZERO URL NOVA, ZERO DESEMBARQUE pela terceira vez seguida.

  A SERIE, CONTADA NO REGISTRO.md DO MAIS NOVO PARA O MAIS VELHO: 24/12 16h16Z
  (um), 24/12 19h16Z (dois), esta (tres). A leitura para em 24/12 13h16Z, que
  entregou tela. A SEGUNDA METADE DA REGUA — "sem gesto novo no meio" — FECHA POR
  SILENCIO: zero commit de terceiro no main entre 7fa480b e 1aff638 (~14h45m) e o
  MAOS-LOG.md parado em 24/12 17:15Z. Hoje e 25 de dezembro: isso explica o
  silencio e nao muda uma idade sequer.

  O QUE A PASSADA ENTREGOU, E E UM NUMERO SO — A PROPORCAO DA 31.1 ESTA EM 2 EM
  10, CONTRA O PISO DE 7 EM 10. Contada nas dez entradas mais novas do
  REGISTRO.md, esta incluida: entregaram tela 24/12 10h16Z (o <title> da pagina
  do dinheiro e o cartao de preco) e 24/12 13h16Z (a faixa da loja na prestacao
  de contas e no FAQPage). As outras OITO nao entregaram, e AS OITO dizem TRAVA
  POR GESTO HUMANO na propria entrada. PELA 34.3 A CAUSA VAI AO LADO DA CONTA, e
  com ela a leitura e sobre a FABRICA e nao sobre a Fundacao: "o que tem de mudar
  e o gesto ou o foco, nunca a escolha de trabalho de quem executa". Sem essa
  causa ao lado, a 31.6 abriria item ALTA contra quem nao podia fazer nada — e e
  por isso que o numero entrou hoje na lista ALTA unica da 34.5.

  A ILHA ESTA SA, MEDIDO AGORA E NAO HERDADO DESTE CABECALHO: raiz 200 em 3 de 3
  com quebra de cache; /status 200 com revisao 247 = manifest 247, versao_sync
  1.1.5, `ultimo` de 2026-12-25 10:17:13 (cron na propria visita, 20.6); 12 <loc>
  no sitemap servido, contadas com `grep -o`, e as 12 de 12 em 200 uma a uma;
  as tres portas da 29.2 em 200 com o content-type certo e caminho virgem em 404;
  conferir-no-ar.py APROVADO, 1.231 afirmacoes, 0 falha. Contador da porta em
  17 / 65 / 0 / 12, os quatro identicos aos das quatro passadas anteriores, de pe
  ha ~50h39m (29.5(b): um ponto de serie irregular, nunca tendencia).

  SONDA DE PAREDE (20.16), uma linha por classe com controle verde na mesma linha
  de comando: www.gov.br 000 e www.casasbahia.com.br 000, as duas com
  `connect_rejected, HTTP 403` nomeado pelo proxy (fora da lista de permitidos,
  NAO recusado pelo host), contra rodametria.com.br 200 e shopee.com.br 200 —
  TRIGESIMO QUARTO veredito igual, no egresso da nuvem do Claude Code. NENHUM
  HOST NOVO foi sondado: a regra 1 proibe reler a mesma recusa e o gatilho 2(c)
  pede host de que a ilha PRECISE — e pela 34.2 esta passada nao procura trabalho.

  A FILA FOI RELIDA NO DADO (34.2 item 2) E ESTA VAZIA, campo por campo em
  dados/consultas-de-produto.json: das 11 consultas, 3 com publicar_declarado
  true e as tres entre as 12 <loc> servidas; 2 com slug null pela 30.4 (bike
  eletrica e sinonimo de bicicleta eletrica, motos eletricas para adultos da moto
  eletrica, e as duas viram sinonimo no corpo da irma); 3 com SERP `tomada` e
  fecha_a_consulta true; 2 com SERP `nao-medida`, que a 30.8 proibe virar pagina;
  1 — a scooter eletrica, 301 mil buscas/mes — com nao_antes_de 2026-12-29.
  3+2+3+2+1 = 11, ZERO ELEGIVEL.

  O QUE ESTA PASSADA DELIBERADAMENTE NAO FEZ, e e a metade que a 34.2 nomeia:
  nenhuma regua, portao, mutacao, bancada nem secao de contrato nasceu. Nao abri
  bloco, nao ampliei portao, nao sondei host novo, nao escrevi metodo. A unica
  falha de bancada desta ilha segue sendo a do despacho NORMAL aberto (a leitora
  de citacao do teste-afirmacao-de-tela.py), que a 31.4 nao deixa travar
  desembarque e a 31.3 nao deixa consertar enquanto houver item de conteudo — nao
  a toquei. E NENHUMA OUTRA ILHA FOI PEGADA (34.4): a excecao da 1.2 foi
  reconferida na robometria (14 de 14 URLs em 200, medidas uma a uma) e nao
  dispara; sair do foco e decisao escrita do Raphael e esta na lista como
  pergunta, nunca como ato.

  PROXIMO PASSO DESBLOQUEADO — DENTRO DA ILHA NAO HA UM. A primeira data que abre
  trabalho e 29/12 (remedicao da scooter eletrica, pre-registrada pela 30.9), e a
  primeira que pode abrir fila nova e a LEITURA SEMANAL DE 30/12, que fecha a
  segunda oracao do item 1 do despacho de 23/12. Fora da ilha nada mudou desde
  ontem: a tela de Dominios permitidos fecha TRES linhas numa visita (*.gov.br de
  58 dias e as duas irmas de 102), a rotina Pauta das ilhas de 105 dias e a UNICA
  que destrava construcao sem depender de egresso, e o item 2 daquele despacho so
  existe pelo gesto de extra/casasbahia/magazineluiza — medido em 24/12 como o
  unico caminho que existe, por tres portas. QUEM RESERVAR ESTA ILHA NA PROXIMA
  PASSADA CONTA A SERIE DA 34.1 PRIMEIRO: se ela for QUATRO, a 34.2 vale igual, e
  o REGISTRO.md de hoje ja diz o que NAO se faz.

  O TEXTO ANTERIOR SEGUE ABAIXO PELA 28.4:

  TRAVADA POR GESTO HUMANO, SERIE DOIS (34.1). ZERO BYTE DE TELA E ZERO URL NOVA
  PELA SEGUNDA VEZ SEGUIDA, E A PASSADA PROCUROU TRABALHO ANTES DE FECHAR, PORQUE
  O GATILHO DA 34.2 E "DA TERCEIRA EM DIANTE".

  O QUE ESTA PASSADA (24/12 19h16Z) ENTREGOU, e nao e byte de tela: O FIM DA
  PROCURA DO ITEM 2 DO DESPACHO DE 23/12. Ele pede `carga_max_kg` para 5 de 17
  registros, colhida "da pagina do proprio fabricante", e a resposta JA ESTAVA
  NESTE REPOSITORIO 56 DIAS ANTES de o item ser pedido, em
  `dados/esquema-banco.json`:

  - o NIVEL 4 da `escada_de_fontes` (ficha-do-fabricante-lida) nasceu
    `existe_hoje: false` em 29/10/2026 com a causa escrita — "as duas marcas
    principais do banco NAO TEM site de fabricante achavel ... para este nicho —
    marcas DE marketplace, nao fabricantes com pagina propria no Brasil — este
    nivel pode nunca ter conteudo, E ABRIR O EGRESSO DOS CINCO DOMINIOS NAO O
    ENCHERIA". Nao e parede: e VAZIO POR ESTRUTURA, e campo de configuracao
    nenhum o preenche;
  - o bloco `o_que_a_leitura_por_busca_mediu_e_RECUSOU_em_2026-10-29` ja tinha
    ACHADO E RECUSADO o proprio numero que o item persegue, na linha
    `velocidade_de_25_kmh_e_carga_de_120_kg`: "Guia de compra (nivel 8) publica
    25 km/h e 'max 120kg' para o M2 MAX".

  A PORTA QUE FALTAVA FOI TENTADA HOJE (20.3) E ELA ABRE — PARA O NIVEL ERRADO.
  A BUSCA ABERTA nunca tinha sido tentada nesta ilha para o H3, o segundo
  registro Honeywhale, e ela devolve o numero no proprio titulo da pagina:
  `Honey Whale Scooter H3, Hasta 55km/h, 1000W, max. 120kg` (abasteo.mx), com a
  mesma linha de catalogo em cyberpuerta.mx. Os 1.000 W e os 55 km/h CASAM com o
  `titulo_colhido` do registro — nao e outro aparelho — e mesmo assim o numero
  fica de fora: loja estrangeira de catalogo e NIVEL 8, e
  `niveis_proibidos_em_qualquer_campo` recusa o nivel 8 em campo NENHUM. COM ISSO
  O PAR HONEYWHALE ESTA FECHADO: M2 MAX recusado em 29/10, H3 hoje. E os 150 kg
  que o item cita aparecem na busca para G4 Max, H4 e C1 — nenhum dos dois
  registros deste banco, que e a mesma conclusao da passada das 16h16Z por outro
  caminho.

  MANUAL DE FABRICANTE: PORTA NOVA, TENTADA UMA VEZ E FECHADA. A busca achou o
  manual do HONEYWHALE H3 em manuals.plus (ASIN B0CYP178FM) — canal do
  fabricante, logo nivel 4 — e manuals.plus responde `getaddrinfo ENOTFOUND` no
  WebFetch desta nuvem. Mais OITO hosts de fabricante sondados por curl pela
  regra 2(c) da 20.16, os oito em 000 com `connect_rejected, HTTP 403`.

  O QUE FOI GRAVADO, para a proxima passada nao gastar a mesma busca (secao 8):
  o bloco novo `o_que_a_leitura_por_busca_mediu_e_RECUSOU_em_2026-12-24` em
  `dados/esquema-banco.json`, com as cinco medicoes acima. O desembarque dele e a
  REVISAO 247 — e ele tem `publicar: false`, entao 247 NAO e byte de tela e isso
  vai dito em vez de contado como entrega. O item 2 foi RELIDO PELA 18.3 no
  `PROMPT.md` (quarta releitura) e NAO SE RISCA pela 18.4: ele deixa de ser
  divida da Fundacao e passa a morar, inteiro, na linha de Dominios permitidos da
  lista ALTA unica da 34.5.

  A LICAO DE METODO, porque ela custou tres passadas: a resposta estava NESTE
  repositorio, num bloco cujo nome diz o que ele e. As passadas de 10h2xZ, 13h16Z
  e 16h16Z de hoje mediram, cada uma, um pedaco dela — a parede dos hosts, a
  ausencia de URL de ficha, a premissa da Honeywhale — e NENHUMA DAS TRES ABRIU A
  ESCADA DE FONTES DO PROPRIO BANCO. Quem reservar esta ilha para mexer em campo
  tecnico le `escada_de_fontes` e `niveis_minimos_por_campo` ANTES de sondar host
  nenhum.

  A FILA, RELIDA NO DADO E NAO HERDADA DO CABECALHO (34.2 item 2): VAZIA. Das 11
  consultas de `dados/consultas-de-produto.json`, 3 publicaveis e no ar, 2
  fechadas pela 30.4, 3 com SERP `tomada`, 2 `nao-medida` que a 30.8 proibe virar
  pagina, e 1 (scooter eletrica, 301 mil buscas/mes) com `nao_antes_de`
  2026-12-29. A recoleta desta semana JA FOI FEITA hoje de manha:
  `teste-cadencia-de-recoleta.py` APROVADO com as tres consultas em 0 dia.

  O PROXIMO PASSO DESBLOQUEADO: dentro da ilha nao ha um ate 29/12 (a `scooter
  eletrica`) ou ate a leitura semanal de 30/12, que e quem fecha a segunda oracao
  do item 1 e quem pode abrir trabalho novo. O despacho NORMAL da leitora de
  citacao SEGUE FECHADO PELA 31.3 — nao o toquei, e reinterpretar a 31.3 porque
  o item 2 virou dependente de gesto e exatamente a fresta que a 34.2 nomeia.
  QUEM FOR TENTAR O CAMPO `carga_max_kg` DE NOVO NAO TENTA fabricante, manual
  espelhado nem catalogo estrangeiro: as tres estao medidas e fechadas, e o unico
  caminho que resta e o gesto dos tres varejos.

  O TEXTO ANTERIOR SEGUE ABAIXO PELA 28.4.

  TRAVADA POR GESTO HUMANO, SERIE UM (34.1). ZERO BYTE DE TELA E ZERO URL NOVA,
  E A PASSADA PROCUROU TRABALHO ANTES DE FECHAR, PORQUE A 34.2 NAO SE APLICA
  QUANDO AS DUAS ENTRADAS ANTERIORES ENTREGARAM.

  O QUE ESTA PASSADA (24/12 16h16Z) ENTREGOU, e nao e byte de tela: UMA MEDICAO
  QUE CORRIGE O QUE O GESTO COMPRA. Medido registro por registro em
  dados/veiculos.json: NENHUM DOS 17 REGISTROS GUARDA A URL DE UMA FICHA. As
  SEIS fontes que o banco inteiro declara sao raiz de catalogo ou painel —
  `https://www.extra.com.br/ (fichas de patinete e bicicleta eletrica)`,
  `https://www.casasbahia.com.br/ (duas fichas, uma PLAYBIK)`,
  `https://www.mercadolivre.com.br/afiliados/ (painel ... logado)`,
  `https://affiliate.shopee.com.br/ (painel ... logado)`,
  `https://open-api.affiliate.shopee.com.br/graphql (productOfferV2)` e
  `https://www.guiadosperifericos.com.br/`. Dos 14 sem `carga_max_kg`, os que
  trazem alguma URL de ficha sao ZERO.

  POR QUE ISSO IMPORTA E NAO E A MESMA FRASE DA PAREDE: abrir `extra` ou
  `casasbahia` na lista de permitidos NAO devolve pagina para reler — devolve
  CATALOGO PARA BUSCAR DE NOVO, modelo por modelo —, porque o endereco da ficha
  que deu os tres valores que o banco ja tem nunca foi guardado. E os 3 que
  declaram carga a tiraram de ficha de VAREJISTA (ficha-extra, ficha-casasbahia),
  nao de fabricante: a classe de fonte que ja provou dar este numero nesta ilha
  e exatamente a que esta atras da lista. Quem prometer que o gesto fecha o item
  2 sozinho esta prometendo a mais, e a lista ALTA foi corrigida nisso hoje.

  E A PREMISSA DA HONEYWHALE CAI NO PROPRIO TRECHO QUE O ITEM CITA: o resultado
  organico nomeia G3 Pro, H2, H2-Dual e G4 Max, e os dois registros deste banco
  sao M2 MAX e H3 — nenhum dos dois entre os quatro. O item nao fecha nem cai
  com isso (a Honeywhale pode publicar a ficha do H3 em outra pagina), mas a
  ponte entre aquele trecho e este banco, do jeito que o item a escreveu, nao
  existe.

  PORTAS TENTADAS HOJE E FECHADAS, pela 20.3 e pela 33: `lista.mercadolivre.com.br`
  no WebFetch devolveu 403, e a porta do NAVEGADOR foi RECUSADA pelo guarda deste
  proprio ambiente antes de abrir — mesma classe da recusa que a 33 registra para
  a ficha da Shopee e que a passada das 13h16Z mediu na Amazon. NAO insisti por
  outro caminho. E o 403 do `www.mercadolivre.com.br` com o CONNECT passando NAO
  E ACHADO: e o veredito que este repositorio tem desde 29/10/2026.

  O PROXIMO PASSO DESBLOQUEADO: dentro da ilha nao ha um ate 29/12 (a `scooter
  eletrica`, 301 mil buscas/mes) ou ate a leitura semanal de 30/12, que e quem
  fecha a segunda oracao do item 1 e quem pode abrir trabalho novo. O despacho
  NORMAL da leitora de citacao SEGUE FECHADO PELA 31.3 enquanto os itens 1 e 2
  estiverem abertos — nao o toquei, e reinterpretar a 31.3 para a passada ter o
  que mostrar e a fresta que a 34.2 nomeia. O candidato legitimo de conserto sem
  gesto nenhum, para quando houver coleta que o grave, e passar a guardar a URL
  da ficha em todo registro novo: e trabalho de DADO, nao de portao, e hoje nao
  nasce porque a unica fonte alcancavel e a Open API, que nao devolve ficha.

  O TEXTO ANTERIOR SEGUE ABAIXO PELA 28.4.

  O ITEM 2 DO DESPACHO DE 23/12 PERDEU A METADE DE TELA: ELA ESTA NO AR NAS
  REVISOES 243 E 244, E O ITEM FICA ABERTO SO PELA METADE DE BANCO.

  O QUE ESTA PASSADA (24/12 13h16Z) ENTREGOU, em duas revisoes:
  (243) a prestacao de contas de /peso-maximo-patinete-eletrico/ passa a FECHAR
  com a faixa que a LOJA declara no proprio titulo do anuncio — 8 dos 52 anuncios
  da prateleira `patinete eletrico` que a regua de relevancia desta ilha aceita,
  de 60 kg a 150 kg, colhidos em 24/12 —, sob o titulo "O que a loja declara, e
  quem declara". (244) a MESMA oracao entra na resposta do FAQPage de "Quantos
  quilos o patinete eletrico aguenta?", que e a metade que o Google e as
  ferramentas de IA leem sem abrir formulario (secao 5 e 14.9).

  POR QUE ISSO FOI O TRABALHO: a leitura semanal de 23/12 mediu, na SERP aberta
  no Chrome do Raphael, a Visao Geral de IA respondendo a mesma pergunta com
  150 kg — e o 150 kg estava no NOSSO banco de anuncios desde sempre, recolhido
  toda semana, sem nunca ir a tela. A pagina respondia so com os 120 kg das tres
  fichas.

  ONDE A DECISAO MORA, e e para la que vai quem for mexer nisto:
  `carga_na_palavra_da_loja()` em regras/f3.py CONTA a faixa do banco de anuncios
  a cada geracao e publica os 8 item_id com o trecho exato do titulo que sustenta
  cada quilo. gerar-f3.py grava em f3-respostas.json, em
  `compra.carga_na_palavra_da_loja`; o molde da frase e
  `frases_molde.carga_na_palavra_da_loja`; o PHP nao digita numero nenhum. O
  padrao exige a palavra do eixo (`ate`, `suporta`, `capacidade de carga`) e
  recusa `NNN kg` solto, porque no banco o quilo tambem aparece como peso do
  veiculo. Familia e relevancia NAO sao julgadas ali: quem julga e o `serve` que
  a coleta ja gravou (20.7 — a mesma regra nao se declara duas vezes).
  A oracao do FAQPage so nasce quando `maximo_kg` da loja e MAIOR que
  `teto_do_banco_kg`: iguais, repetir o numero com outro leitor seria barulho.

  O PROXIMO PASSO DESBLOQUEADO, e ele NAO e dentro desta ilha:
  a metade que falta do item 2 e `carga_max_kg` em 5 de 17 registros, e ela exige
  ficha de nivel 5 ou 4. Hoje foram sondados NOVE hosts que nunca tinham sido
  sondados (20.16 regra 2(c)) e oito deram 000 de proxy. O UNICO achado que muda
  o plano: `www.amazon.com.br` NAO e recusada pelo proxy — responde 503 do
  proprio site. Egresso ABERTO, caminho FECHADO. As duas portas desta nuvem estao
  medidas e fechadas nela: WebFetch 503, e o NAVEGADOR recusado pelo guarda deste
  proprio ambiente (a recusa que a 33 ja registra para a ficha da Shopee e diz que
  nao se contorna). QUEM VIER DEPOIS NAO TENTE `curl` com cabecalho de navegador
  NEM O CHROMIUM nesse host: tente outra coisa, ou peca o gesto. Ela esta na
  lista ALTA da 34.5 como a unica linha que nao espera campo de configuracao.

  O QUE CONTINUA ABERTO DE PROPOSITO: o despacho NORMAL da leitora de citacao do
  portao de afirmacao de tela (aberto hoje as 10h4xZ). A 31.3 proibe ampliar
  portao que ja existe enquanto a ilha tiver item de conteudo aberto — e o item 2
  estava aberto quando esta passada comecou. ELE SO SE DESTRAVA QUANDO O ITEM 2
  FECHAR INTEIRO, ou quando a leitura semanal o substituir por outro conteudo.
  Enquanto isso o portao fecha vermelho por motivo interno unico, e a 31.4 diz
  que isso nao trava desembarque.

  A FILA DE CONSTRUCAO SEGUE VAZIA ate 29/12: das 11 consultas, 3 publicaveis e
  no ar, 2 fechadas pela 30.4, 3 com SERP `tomada`, 2 `nao-medida` que a 30.8
  proibe virar pagina, e 1 (scooter eletrica, 301 mil buscas/mes) com
  nao_antes_de 2026-12-29 — essa e a primeira pagina nova possivel desta ilha.

  O TEXTO ANTERIOR SEGUE ABAIXO PELA 28.4.

  A FILA VOLTOU A EXISTIR, E O QUE A TROUXE FOI A LEITURA SEMANAL DE 23/12, QUE
  ENTROU NO `main` AS 20h20Z — 56 MINUTOS DEPOIS DO FECHO DA PASSADA ANTERIOR, E
  ELA JA TINHA PRE-REGISTRADO ESSA LEITURA COMO "A UNICA COISA QUE DESTRAVA".
  A serie de 12 passadas sem byte de tela fechou em 12, e esta, a 13a, entregou
  DUAS coisas no ar. A 34.2 nao se aplica porque a 34.1 exige "sem gesto novo no
  meio", e houve gesto novo: o despacho daquela leitura, com DOIS itens de
  trabalho da Fundacao.
  (a) REVISAO 240 — O <title> DA UNICA PAGINA DESTA ILHA QUE RANQUEIA. Item 1 do
  despacho. As duas consultas nomeadas da janela 15->21/12 sao as duas provas, uma
  de cada lado: `patinete eletrico peso maximo` em 1,0, a melhor posicao da
  historia desta ilha, sao as palavras do <h1>, que o <title> NAO tinha; e
  `moto eletrica aguenta quantos quilos` em 53,0, servida por uma pagina de
  PATINETE, sao as palavras do <title> de entao. O titulo anunciava a pagina para
  a familia ERRADA de veiculo. Agora ele e "Peso maximo de patinete eletrico:
  120 kg nas fichas que declaram", nas DUAS formas que a funcao produz (com banco
  e sem). O <h1> NAO mudou um byte, porque e ele que esta ganhando (12.1, "nao
  mexer em pagina que esta subindo"); a URL NAO mudou; nenhuma palavra saiu do
  corpo — `aguenta` e `quantos quilos` seguem no <h2>, na tabela e no VOZ.md.
  O NUMERO CONTINUA NO TITULO e mudou de LUGAR: do caractere 63 para o 34, de 79
  para 64 caracteres, porque titulo de 79 e cortado na SERP justamente no fim, que
  era onde a promessa morava. E o plural passou a concordar com quantos declaram
  (32.8): `nas fichas que declaram` com dois ou mais, `na unica ficha que declara`
  com um. MEDIDO NO AR em tres leituras: duas com quebra de cache e UMA SEM, que e
  o que o visitante anonimo recebe.
  (b) REVISAO 241 — CONSERTO DE DEFEITO NO AR QUE NAO ESTAVA NA FILA DE NINGUEM:
  estava na loja, e quem o viu foi o portao, no meio desta passada. O item
  58262228137 era servido na vitrine de patinete a R$ 1.278,98 e a loja pedia
  R$ 2.798,98 — mais de cem por cento acima, contra o teto de dez. E as 10h4xZ o
  mesmo portao media zero nas tres consultas: o preco mudou na loja DENTRO DA HORA,
  que e o argumento inteiro de conferir por releitura em vez de por cadencia.
  Conserto pela receita do proprio portao, reconferido no mesmo instrumento: 89
  publicados, 70 relidos, 19 nao relidos (sairam das 60 primeiras da chave, causa
  escrita), 0 reprovado. E a cadeia `1.278,98` nao aparece em nenhuma das quatro
  URLs que servem vitrine.
  (c) PORTAO NOVO PELO DEFEITO MEDIDO NO AR, NAO POR "PODE ACONTECER" (31.2):
  ferramentas/teste-titulo-da-f3.php, 76 afirmacoes sobre 9 mundos fabricados, 0
  falha. E PHP porque o titulo e decidido em PHP, entao CHAMA a funcao (secao 8), e
  se prova antes de julgar: o primeiro caso da bateria e o titulo que estava no ar
  hoje de manha, e as duas reguas TEM de reprova-lo. A funcao que decide este campo
  nao tinha uma afirmacao sobre si desde que nasceu em 10/12. QUATRO mutacoes
  cobradas, todas reprovadas, e A TERCEIRA PARIU UMA REGUA QUE NAO EXISTIA: numero
  no comeco de um titulo de 103 caracteres passava pelas tres reguas anteriores,
  porque nenhuma media o TAMANHO — e o tamanho era o motivo inteiro de o numero ter
  mudado de lugar. Nasceu o teto de 70 (as quatro formas de hoje medem 64, 64, 66 e
  67), e a mutacao voltou com 7 falhas.
  (d) A RECOLETA DA SEMANA, QUE VENCEU POR CALENDARIO E NAO POR ESCOLHA. Dois
  portoes de cadencia abriram vermelhos no primeiro giro, os dois por IDADE (7 dias
  desde 17/12, no teto de 7) e nenhum por codigo. Rodada a receita de cada um:
  coletar-oferta.py --gravar (1 casou no degrau 1, com 7 candidatos barrados pelas
  travas 4 e 5 da 25.7 — sufixo -B de modelo e anuncio que ENUMERA a serie),
  coletar-por-consulta.py --gravar (3 consultas, 89 itens), gerar-f2.py,
  gerar-vitrine-de-produto.py e conferir-divergencia-de-preco.py. Os dois fecharam
  APROVADO. UM NUMERO QUE INTERESSA AO ITEM 2: carga declarada em 8 de 51 anuncios
  de patinete, faixa de 60 a 150 kg — o 150 que a Visao Geral de IA cita existe no
  mercado. MAS NAO E `carga_max_kg` DE REGISTRO: e titulo de anuncio, palavra do
  vendedor, nivel 6, e o item 2 pede ficha do FABRICANTE.
  (e) O DESPACHO DE 23/12 RELIDO PELA 18.3 E 18.4, E ELE NAO SE RISCA. Item 1: a
  metade da fabrica esta no ar e medida; a outra oracao do `pronto quando` — a
  leitura de 30/12 nao medir consulta de MOTO nesta pagina — nao e mensuravel hoje
  por ninguem, entao o item fica aberto reduzido a ela. Item 2: fica INTEIRO, com a
  causa medida e nao suposta — honeywhale.com.br e www.honeywhale.com.br em 000 com
  `connect_rejected, HTTP 403` do proxy, e extra/casasbahia/magazineluiza nos mesmos
  000 pela mesma causa, contra rodametria.com.br e shopee.com.br em 200 na mesma
  passada. A Open API de Afiliados NAO substitui: productOfferV2 devolve nome,
  preco, link, foto e vendas e NENHUM campo tecnico. Os dois hosts da Honeywhale
  entraram na lista ALTA UNICA da 34.5 — a mesma lista, atualizada, nunca um
  despacho novo.
  (f) A UNICA FALHA QUE SOBROU NA BANCADA E FALSO POSITIVO DELA MESMA (31.4), e
  isso esta medido no codigo e no dado: teste-afirmacao-de-tela.py reprovou 1 de
  4.761 afirmacoes, e o texto reprovado e um TITULO DE ANUNCIO com `SEM CNH` —
  palavra da LOJA. `titulos_colhidos()` varre so consultas[*].anuncios[*].titulo, e
  o coletor grava titulo colhido tambem em
  consultas[*].vereditos_perdidos_na_recoleta.anuncios[*].titulo, que a recoleta de
  hoje preencheu nas TRES consultas. A regua esta certa; a leitora que a alimenta le
  menos do que o arquivo tem. NAO foi consertado aqui por REGRA: a 31.3 proibe
  ampliar portao existente com item de conteudo aberto, e o item 2 esta aberto.
  Despacho NORMAL aberto, com o `pronto quando` escrito para nao envelhecer.
  AS IDADES DOS CINCO GESTOS, recontadas com `date -u` contra a data de abertura:
  *.gov.br (28/10) 57 dias · SERP das duas nao-medida (30/10) 55 ·
  rodametria.com.br nos dominios adicionais (04/11) 50 · 5 etiquetas do Mercado
  Livre (11/11) 43 · rotina Pauta das ilhas, que nunca rodou, 77. NENHUM foi feito.
  O trabalho voltou a existir e para no mesmo lugar de sempre.
  PROXIMO PASSO: a leitura semanal de 30/12 fecha a segunda oracao do item 1 e diz
  se a troca do titulo tirou a consulta de moto desta pagina. Quem reservar esta
  ilha olha PRIMEIRO se o item 2 destravou — e se nao, nao abre o despacho da
  leitora de citacao, porque a 31.3 o mantem fechado enquanto o item 2 estiver la.
  O texto anterior segue abaixo pela 28.4:
  TRAVADA POR GESTO HUMANO PELA DECIMA PASSADA SEGUIDA — A SERIE DA 34.1 E DOZE.
  Revisao segue 237, ZERO byte de tela, e a causa vai ao lado pela 34.3.
  (a) A PRIMEIRA METADE DA REGUA DA 34.1 FECHA PELA DECIMA VEZ. Por byte de tela:
  21/12 10h16Z, 13h16Z, 16h16Z, 19h17Z, 22/12 10h16Z, 13h16Z, 16h16Z, 19h16Z,
  23/12 10h16Z, 13h16Z, 16h16Z e esta — doze; a leitura para em 18/12 19h16Z, a
  primeira que entregou tela.
  (b) A SEGUNDA METADE — `mesma causa, sem gesto novo no meio` — VOLTOU A FECHAR POR
  SILENCIO, depois de uma passada em que nao fechou assim. Entre o fecho das 16h25Z
  (d46de44) e a reserva desta passada (356b7aa) o main recebeu ZERO commit de
  terceiro, e o MAOS-LOG.md continua na secao de 23/12 12h12 BRT, a ronda da
  robometria, que nao e nenhum dos oito gestos. Nada se moveu em 2h51m.
  (c) ITEM 1 DA 34.2 — REDE E SONDA, no egresso da nuvem da FUNDACAO. Apex em 200
  nas tres com quebra de cache, mais /status, /casca, robots.txt e os dois sitemaps
  em 200: zero 000 e zero 403 no dominio da ilha, e caminho virgem em 404. O `www`
  segue em 301 em 3 de 3, e pela regua do veredito_do_host_alternativo isso PASSA no
  desfecho mais limpo dos dois: nao ha defeito a abrir. Sonda: www.gov.br 000
  (repetido tres vezes pela secao 4) e www.casasbahia.com.br 000, as duas com o proxy
  nomeando connect_rejected/403 — fora da lista de permitidos, nao recusa do host —,
  contra rodametria.com.br 200 na mesma linha de comando. TRIGESIMO PRIMEIRO veredito
  igual; nenhum dos tres gatilhos da 20.16 disparou.
  (d) ITEM 2 DA 34.2 — A FILA RELIDA NO DADO, VAZIA PELA DECIMA SEGUNDA VEZ.
  /status 237 = manifest 237, versao_sync 1.1.5, `ultimo` 2026-12-23 19:17:16 (o cron
  rodou na propria visita, 20.6). Indice serve 1 <loc>; posts-page-1 serve 12,
  contadas por ocorrencia com `grep -o` e nunca por linha, e as 12 de 12 medidas uma
  a uma com quebra de cache: 12 em 200, zero 404. Das 11 consultas: 3 publicaveis e
  no ar, 2 fechadas pela 30.4, 3 com SERP `tomada`, 2 `nao-medida` que a 30.8 proibe
  virar pagina, e 1 (scooter eletrica, 301 mil buscas/mes) com nao_antes_de
  2026-12-29. 11, zero elegivel. O portao de cadencia rodou: APROVADO, 15 afirmacoes
  e 0 falha, tres consultas em 6 dias — ja no aviso e dentro do teto de 7. A recoleta
  vence AMANHA, 24/12; antecipa-la para a passada ter o que mostrar e o que a 30.9
  proibe.
  (e) AS RECONFERENCIAS DA 19.4(c), AGORA NOS DOIS CONTADORES COMO A PASSADA
  ANTERIOR MANDOU, E AS QUATRO NEGATIVAS. Rodametria 17 / 65 / 0 / 12, os quatro
  identicos; episodio identico (comecou 06:23Z, ultima_no_chao 07:46Z,
  duracao_minima_s 4967, reposto_depois true); linha de 07:46 AINDA a mais nova das
  15. De pe ha ~11h31m — ponto de serie irregular pela 29.5(b), nao tendencia e nao
  conserto. Robometria 13 / 19 / 0 / 8, os quatro identicos, e reposto_depois SEGUE
  false: o episodio de 06:48Z nao fechou.
  (f) O FATO NOVO SAIU DESSA ULTIMA LINHA: O EPISODIO DA ROBOMETRIA DESTA MANHA NAO
  TEM UMA LINHA DE CURA, E O DA RODAMETRIA TEM — a mesma assinatura, na mesma manha,
  deixa rastro em uma raiz e nenhum na outra. Nesta raiz a linha
  `2026-12-23 07:46 cura da porta: bloco WordPress reposto — 1057 -> 1580 bytes` e a
  mais nova das 15; na robometria a mais nova e de 2026-12-22 04:44, e o episodio de
  06:48Z (duracao_minima_s 0) nao tem nenhuma. E `reposto_depois: false` ali NAO e
  defeito do contador: e a semantica certa dele, lida no codigo e nao suposta —
  robometria-casca.php:4525 calcula `ultima_reposicao >= ultima_no_chao`, logo o
  campo so vira true quando a CURA confirma. Com tem_bloco_wordpress true e 14 de 14
  URLs daquela ilha em 200 medidas por mim, o bloco voltou ao lugar SEM a cura
  precisar repo-lo — ou a leitura das 06:48Z se desfez antes da proxima visita.
  O CUSTO, e por isso ele entra na linha do chamado em vez de virar despacho novo
  (34.5): a prova que se manda ao fornecedor sao os bytes do log, e aquela raiz
  registrou um episodio que no log NAO EXISTE — quem contar a evidencia do chamado
  pelas linhas de cura nao o encontra. Familia da 20.8, aqui com dois instrumentos
  discordando DE PROPOSITO, porque medem coisas diferentes.
  E O QUE NAO MEDE: nao ha leitura no chao depois das 06:48Z naquela raiz, logo NAO
  ha evidencia de que a cura tenha sido chamada e nao tenha agido. Esta medida a
  ausencia de linha, nao a falha de uma acao. Nada foi consertado nem aberto la.
  (g) A EXCECAO DA 1.2 RECONFERIDA NOS TRES ITENS ALTA DAQUELA ILHA, COM A MEDICAO
  ANTES DA CONCLUSAO: NENHUM DISPARA. 14 de 14 URLs em 200, tres portas da 29.2 em
  200, /status 98 = manifest 98 — no ar e NAO quebrada. O item 1 e link de compra
  morto (7 de 28 fichas, 25%) com as paginas em 200, o caso que o texto da 34 ja pos
  na mesa; o item 2 e regua de teste de vida; o item 9 e a porta daquela raiz, cujo
  `pronto quando` e resposta do fornecedor. O item 4 tem numero errado de verdade
  (`Sao 7 modelos` contra 16 no banco) mas a ronda o marcou NORMAL, e repriorizar
  despacho de ilha que nao reservei e o que a 34.4 proibe. NADA foi feito la.
  (h) ITEM 3 DA 34.2 — O DESPACHO ALTA UNICO ATUALIZADO, nunca um novo (34.5), com
  as oito idades recontadas por `date -u` (56, 54, 49, 42, 103, 34, 79, 100 — mesmo
  dia das 16h16Z, logo NAO andaram) e o que esta parado fora do foco: 77 cabecalhos
  ### em ABERTOS, 15 riscados, 62 abertos, 9 ALTA por ancora — os quatro identicos
  aos das tres passadas de hoje —, mais os 2 ALTA da aquametria e os 3 ALTA da
  robometria. Total intocavel enquanto o foco for total: 14 itens ALTA.
  (i) A LEITURA SEMANAL AINDA NAO VENCEU: indexacao.md e posicoes.md terminam as duas
  em 2026-12-16, ultima_ronda segue 2026-12-18T15:18Z, e a de 16/12 rodou as 20h05Z —
  faltam ~48 minutos. Nao esta atrasada, e e da Sentinela: a Fundacao nao a dispara.
  PROXIMO PASSO DESBLOQUEADO: nenhum de construcao sem gesto. O que chega sozinho, em
  ordem de data: a LEITURA SEMANAL DE 23/12 (vence ~20h05Z), unica coisa que destrava
  tela sem gesto nenhum e que e da Sentinela; a RECOLETA de 24/12, pelo teto de 7 dias
  da cadencia; e a REMEDICAO DA `scooter eletrica` em 29/12, pre-registrada pela 30.9.
  Do lado dos gestos, a rotina *Pauta das ilhas* segue a unica que destrava construcao
  sem depender de egresso nenhum (103 dias), e a tela de `Dominios permitidos` fecha
  tres linhas numa visita.
  PRE-REGISTRADO PARA A PROXIMA PASSADA (19.4(c)): (1) os dois contadores de porta —
  acima de 17 na rodametria ou acima de 13 na robometria e queda nova; (2) SE A CURA
  DA ROBOMETRIA REGISTROU LINHA DEPOIS DE 2026-12-22 04:44 — se registrou, o episodio
  de 06:48Z fecha e a lacuna de rastro desta passada vira um ponto so em vez de um
  padrao; se nao registrou e o contador andou de novo, ha episodio naquela raiz que o
  log NAO VE, e e isso que se escreve na linha do chamado; e (3) se o MAOS-LOG.md
  ganhou secao depois da de 23/12 12h12 BRT, que e o sinal de gesto de terceiro.
  NENHUMA REGUA, PORTAO, MUTACAO, BANCADA OU SECAO DE CONTRATO NASCEU NESTA PASSADA,
  e os unicos arquivos tocados sao dados/despachos.md, o REGISTRO.md e este.
  O texto anterior segue abaixo pela 28.4:
  # TRAVADA POR GESTO HUMANO PELA NONA PASSADA SEGUIDA — A SERIE DA 34.1 E ONZE.
  # Revisao segue 237, ZERO byte de tela, e a causa vai ao lado pela 34.3.
  # (a) A PRIMEIRA METADE DA REGUA DA 34.1 FECHA PELA NONA VEZ. Por byte de tela:
  # 21/12 10h16Z, 13h16Z, 16h16Z, 19h17Z, 22/12 10h16Z, 13h16Z, 16h16Z, 19h16Z,
  # 23/12 10h16Z, 13h16Z e esta — onze; a leitura para em 18/12 19h16Z, a primeira
  # que entregou tela.
  # (b) A SEGUNDA METADE — `mesma causa, sem gesto novo no meio` — FECHA TAMBEM, MAS
  # PELA PRIMEIRA VEZ EM NOVE PASSADAS ELA NAO FECHA POR SILENCIO. Nesta janela de
  # 2h51m o main recebeu DOIS commits de terceiro: 26acb93 as 15h11:59Z (ronda diaria
  # da Sentinela na robometria) e 0b0e720 as 15h12:52Z (o registro dela). O
  # MAOS-LOG.md DEIXOU de estar parado em 21/12 — ganhou a secao de 23/12 12h12 BRT.
  # Nenhum dos dois e nenhum dos oito gestos desta lista, logo a trava e a mesma; o
  # que muda e que a causa vai nomeada no lugar da palavra `nada`.
  # (c) ITEM 1 DA 34.2 — REDE E SONDA, no egresso da nuvem da FUNDACAO. Apex em 200
  # nas tres com quebra de cache, mais /status, /casca e os dois sitemaps em 200:
  # zero 000 e zero 403 no dominio da ilha. O `www` voltou a 301 em 3 de 3, onde o
  # fecho de 18/12 o mediu em 200 — o cache esfriou de novo, o mesmo movimento de
  # 21/12 10h16Z (13 de 15 -> 1 de 15), e pela regua do veredito_do_host_alternativo
  # isso PASSA no desfecho mais limpo dos dois: nao ha defeito a abrir. Sonda:
  # www.gov.br 000 (repetido tres vezes pela secao 4) e www.casasbahia.com.br 000,
  # as duas com o proxy nomeando connect_rejected/403 — fora da lista de permitidos,
  # nao recusa do host —, contra rodametria.com.br 200 na mesma linha de comando.
  # TRIGESIMO veredito igual; nenhum dos tres gatilhos da 20.16 disparou.
  # (d) ITEM 2 DA 34.2 — A FILA RELIDA NO DADO, VAZIA PELA DECIMA PRIMEIRA VEZ.
  # /status 237 = manifest 237, versao_sync 1.1.5, `ultimo` 2026-12-23 16:17:17 (o
  # cron rodou na propria visita, 20.6). Indice serve 1 <loc>; posts-page-1 serve 12,
  # contadas por ocorrencia com `grep -o` e nunca por linha, e as 12 de 12 medidas
  # uma a uma com quebra de cache: 12 em 200, zero 404. Tres portas da 29.2 em 200 e
  # caminho virgem em 404. Das 11 consultas: 3 publicaveis e no ar, 2 fechadas pela
  # 30.4, 3 com SERP `tomada`, 2 `nao-medida` que a 30.8 proibe virar pagina, e 1
  # (scooter eletrica, 301 mil buscas/mes) com nao_antes_de 2026-12-29. 11, zero
  # elegivel. O portao de cadencia rodou: APROVADO, 15 afirmacoes e 0 falha, tres
  # consultas colhidas em 17/12 — 6 dias, ja no aviso e dentro do teto de 7. A
  # recoleta vence AMANHA, 24/12; antecipa-la para a passada ter o que mostrar e
  # exatamente o que a 30.9 proibe.
  # (e) AS RECONFERENCIAS DA 19.4(c), NEGATIVAS PELA TERCEIRA LEITURA DO DIA. Porta
  # em 17 / 65 / 0 / 12, os quatro identicos aos de 10h2xZ e 13h2xZ; episodio
  # identico (comecou 06:23Z, ultima_no_chao 07:46Z, duracao_minima_s 4967,
  # reposto_depois true); a linha de 2026-12-23 07:46 AINDA a mais nova das 15, e a
  # janela nao rolou. De pe ha ~8h33m — ponto de serie irregular pela 29.5(b), nao
  # tendencia e nao conserto.
  # (f) O FATO NOVO, MEDIDO POR MIM NOS DOIS CONTADORES: AS DUAS UNICAS RAIZES DESTA
  # FABRICA COM CONTADOR DE PORTA TIVERAM A PORTA NO CHAO NA MESMA MANHA, A 25
  # MINUTOS UMA DA OUTRA. rodametria comecou 06:23Z (17/65/0/12, reposto true);
  # robometria comecou 06:48Z (13/19/0/8, reposto_depois FALSE — a cura ainda nao
  # confirmou —, primeira_no_chao 2026-12-01 04:51Z, contador de 6->13 episodios e
  # 4->8 reposicoes em dois dias). As duas em 200 neste minuto, com as tres portas da
  # robometria conferidas por mim e nao herdadas. Sao TRES raizes da mesma conta de
  # cPanel com a assinatura — a clubedomosaico desde 05/10, que e o proprio despacho
  # do chamado — e ate hoje so havia ocorrencias em DIAS DIFERENTES. Reforca a linha
  # do chamado (79 dias) e NAO abre despacho novo (34.5).
  # E O QUE NAO MEDE, pela 20.8: clubedomosaico e aquametria respondem /casca em 200
  # SEM porta.quedas nenhum. Ausencia de queda registrada la e ausencia de
  # INSTRUMENTO, nao de queda — e a aquametria segue a unica raiz viva sem a cura da
  # 29.4 e sem o contador da 29.4-c.
  # (g) A EXCECAO DA 1.2 FOI CONFERIDA NOS TRES ITENS ALTA QUE A RONDA ABRIU, UM A
  # UM, E NENHUM DISPARA. A excecao exige ilha no ar E QUEBRADA (pagina servindo
  # erro, ferramenta com numero errado, site fora do ar). A propria ronda mediu a
  # robometria SA no encanamento e eu reconferi as tres portas em 200: o item 1 e
  # link de compra morto (7 de 28 fichas, 25%) e foto quebrada, com as paginas em
  # 200 — o caso que o texto da 34 ja pos na mesa dizendo que nao afrouxa a 1.2 em um
  # milimetro; o item 2 e regua de teste de vida; o item 9 e a porta daquela raiz,
  # cujo `pronto quando` e resposta do fornecedor. A ferramenta com numero errado
  # existe la (item 4, `Sao 7 modelos` contra 16 no banco) mas a ronda a marcou
  # NORMAL, e repriorizar despacho de ilha que nao reservei e o que a 34.4 proibe.
  # NADA foi feito na robometria.
  # (h) ITEM 3 DA 34.2 — O DESPACHO ALTA UNICO ATUALIZADO, nunca um novo (34.5), com
  # as oito idades recontadas por `date -u` (56, 54, 49, 42, 103, 34, 79, 100 — mesmo
  # dia das 13h16Z, logo NAO andaram) e o que esta parado fora do foco: 77 cabecalhos
  # ### em ABERTOS, 15 riscados, 62 abertos, 9 ALTA por ancora — os quatro identicos,
  # porque a ronda NAO tocou dados/despachos.md —, mais os 2 ALTA da aquametria e os
  # 3 ALTA NOVOS da robometria. O numero intocavel subiu de 11 para 14 em 65 minutos.
  # (i) A LEITURA SEMANAL VENCE HOJE E AINDA NAO VENCEU: indexacao.md e posicoes.md
  # terminam as duas em 2026-12-16, ultima_ronda segue 2026-12-18T15:18Z, e a de
  # 16/12 rodou as 20h05Z. Nao esta atrasada, e e da Sentinela — a Fundacao nao a
  # dispara.
  # NENHUMA REGUA, PORTAO, MUTACAO, BANCADA OU SECAO DE CONTRATO NASCEU NESTA
  # PASSADA, e os unicos arquivos tocados sao dados/despachos.md, o REGISTRO.md e
  # este. O texto anterior segue abaixo pela 28.4:
  # TRAVADA POR GESTO HUMANO PELA OITAVA PASSADA SEGUIDA — A SERIE DA 34.1 E DEZ.
  # Revisao segue 237, ZERO byte de tela, e a causa vai ao lado pela 34.3.
  # (a) AS DUAS METADES DA REGUA DA 34.1 FECHAM JUNTAS PELA OITAVA VEZ. Por byte de
  # tela: 21/12 10h16Z, 13h16Z, 16h16Z, 19h17Z, 22/12 10h16Z, 13h16Z, 16h16Z, 19h16Z,
  # 23/12 10h16Z e esta — dez; a leitura para em 18/12 19h16Z, a primeira que entregou
  # tela. Por `mesma causa`: os gestos nomeados nas nove anteriores seguem nomeados
  # aqui e NENHUM gesto novo aconteceu em 2h52m — zero commit de terceiro no main
  # entre 19577f7 (o fecho das 10h24Z) e a reserva 7ece410, e o MAOS-LOG.md parado na
  # secao de 21/12, sobre bussola/cacados.md, que nao e nenhum destes gestos.
  # (b) ITEM 1 DA 34.2 — REDE E SONDA, ambiente nomeado (nuvem da FUNDACAO, egresso
  # pelo proxy do agente): rodametria.com.br em 200 nas TRES leituras com quebra de
  # cache, mais /status, /casca, wp-sitemap.xml e o filho em 200; zero 000 e zero 403
  # no dominio da ilha, logo nada a repetir pela secao 4. Sonda da 20.16, uma linha
  # por classe mais o controle verde na mesma linha de comando — www.gov.br 000,
  # www.casasbahia.com.br 000, rodametria.com.br 200, com o guarda do proxy nomeando
  # `connect_rejected, HTTP 403` (fora da lista de permitidos, NAO recusa do host).
  # VIGESIMO NONO veredito igual, e nenhuma outra classe foi remedida porque nenhum
  # dos tres gatilhos disparou.
  # (c) ITEM 2 DA 34.2 — FILA RELIDA NO DADO, VAZIA PELA DECIMA VEZ. /status em 200
  # com revisao 237 = manifest 237, versao_sync 1.1.5, `ultimo` de 2026-12-23
  # 13:17:13 (o cron rodou na propria visita, 20.6). Sitemap indice serve 1 <loc>; o
  # filho serve 12, contadas por ocorrencia com `grep -o` e nunca por linha, e as 12
  # de 12 medidas uma a uma com quebra de cache: 12 em 200, zero 404. As tres portas
  # da 29.2 em 200 com text/plain, application/xml e application/json, e caminho
  # virgem em 404. Das 11 consultas: 3 publicaveis e no ar, 2 fechadas pela 30.4, 3
  # com SERP `tomada`, 2 `nao-medida` que a 30.8 proibe virar pagina, e 1 (scooter
  # eletrica, 301 mil buscas/mes) com nao_antes_de 2026-12-29. 3+2+3+2+1 = 11, zero
  # elegivel.
  # (d) AS DUAS RECONFERENCIAS QUE A PASSADA DAS 10h16Z PRE-REGISTROU PELA 19.4(c)
  # VOLTARAM AS DUAS NEGATIVAS. O contador durável da 29.4-c nao andou em nenhum dos
  # quatro campos: episodios_vistos 17, leituras_no_chao 65, reposicoes_da_cura 12,
  # leituras_nao_sei 0 — identicos aos de 10h2xZ, e o gatilho escrito por ela
  # (episodios_vistos acima de 17 ou leituras_no_chao acima de 65) NAO disparou.
  # Episodio corrente o mesmo: comecou 2026-12-23 06:23Z, ultima_no_chao 07:46Z,
  # duracao_minima_s 4967, reposto_depois true. E a linha de 2026-12-23 07:46 AINDA
  # esta na janela do /status, segue sendo a mais nova das 15, com a composicao
  # intacta em 10 de cura + 4 de item + 1 de resumo: nada entrou e nada mais saiu em
  # tres horas. PORTA DE PE HA ~5h34m (07:46Z -> 13:20Z). Nao e tendencia, nao e
  # conserto e nao e previsao: e um ponto de serie de evento irregular com hora
  # (29.5(b)), 17 episodios desde 2026-11-18 14:34Z.
  # (e) O FATO NOVO SAIU DA CONFERENCIA DA EXCECAO DA 1.2, FEITA EM CINCO IRMAS EM
  # VEZ DE TRES: TRES DAS OITO LINHAS DA ESCALADA SAO A MESMA TELA E O MESMO CAMPO.
  # aquametria, clubedomosaico e robometria em 200; ohmetria.com.br e jornadafly.com.br
  # em 000, as duas com `connect_rejected, HTTP 403` do proxy. A EXCECAO NAO DISPARA:
  # as duas estao `nascendo`, logo nao ha pagina servida para estar quebrada, e o 000
  # e a parede do egresso desta nuvem. O que ele e, com data de hoje, e a
  # reconfirmacao do despacho ALTA de 14/09 (as duas ilhas fora da lista de rede),
  # hoje com 100 dias — e o gesto dele e o MESMO campo da MESMA tela do `*.gov.br`
  # ("Dominios permitidos"). Uma visita fecha tres linhas: o *.gov.br de 56 dias e as
  # duas irmas de 100. Isso nao afrouxa nada e nao decide nada: poe o preco certo na
  # saida (a) da 34.4. Nenhuma regua, portao ou secao nasceu disso — o que mudou foi
  # uma conta dentro do despacho que ja existia.
  # (f) RESSALVA DE PROCEDENCIA QUE NAO FOI CONSERTADA, pelo motivo da secao 1:
  # ilhas/ohmetria/ESTADO.md traz na linha 10 `rede: aberta em 2026-09-18 ... MEDIDO
  # em 18/09 as 12h35Z: HTTP 200`, e a linha 14 do mesmo arquivo ja registra tres
  # passadas em 000 depois disso. A medicao de hoje concorda com a linha 14 e
  # desmente a linha 10. Nao toquei: consertar cabecalho de ilha que nao se reservou
  # e a colisao que a secao 1 existe para impedir, e a secao 2 manda consertar so o
  # da ilha reservada. Quem reservar a ohmetria acerta esse campo junto com
  # ultima_ronda e bloqueada_por, que seguem ausentes la.
  # (g) A LINHA QUE ANDA SOZINHA VENCE HOJE E AINDA NAO RODOU, E NAO ESTA ATRASADA.
  # As series da leitura semanal — dados/indexacao.md e dados/posicoes.md desta ilha —
  # terminam as duas em 2026-12-16, e ultima_ronda segue 2026-12-18T15:18Z, que e
  # ronda diaria tecnica e nao leitura semanal. A de 16/12 rodou as 20h05Z, entao o
  # dia nao fechou. Ela e a UNICA coisa que destrava tela sem gesto nenhum (libera as
  # propostas 1 e 2 de 16/12, fechadas pela 12.1) e NAO e trabalho da Fundacao: e da
  # Sentinela, e a Fundacao nao a dispara. Depois dela, recoleta em 24/12 e remedicao
  # da scooter em 29/12.
  # (h) IDADES RECONTADAS COM `date -u` E NAO RECOPIADAS, mesmo dia das 10h16Z e
  # portanto SEM ANDAR: *.gov.br 56, SERP no Chrome 54, dominio adicional 49, 5
  # etiquetas 42, Pauta das ilhas 103, Sync da clubedomosaico 34, chamado HostGator
  # 79, e a oitava linha que esta passada acrescentou por medicao: ohmetria e
  # jornadafly fora da lista de rede, 100.
  # (i) BACKLOG RECONTADO E PROVA DE QUE NENHUM DESPACHO NOVO NASCEU (34.5): 77
  # cabecalhos ### em `## ABERTOS`, 15 riscados, 62 abertos, 9 ALTA por ancora
  # `^### prioridade ALTA` — os quatro contados ANTES e DEPOIS da edicao e identicos
  # nas duas, com git diff --stat de 40 insercoes e 0 remocoes. Mais os 2 ALTA da
  # aquametria no PROMPT.md dela. Nenhum deles e de ilha no ar e quebrada.
  # (j) Zero portao, regua, mutacao, bancada, secao de contrato e despacho novo. Nao
  # pegou outra ilha e nao mudou o foco (34.4). A memoria externa (/areas) nao existe
  # nesta sessao de nuvem, entao o proximo passo fica aqui, no REGISTRO.md e no
  # despacho unico, que e onde a proxima execucao o le.
  # O texto anterior segue abaixo pela 28.4:
  # # TRAVADA POR GESTO HUMANO PELA SETIMA PASSADA SEGUIDA — A SERIE DA 34.1 E NOVE.
  # Revisao segue 237, ZERO byte de tela, e a causa vai ao lado pela 34.3.
  # (a) AS DUAS METADES DA REGUA DA 34.1 FECHAM JUNTAS PELA SETIMA VEZ. Por byte de
  # tela: 21/12 10h16Z, 13h16Z, 16h16Z, 19h17Z, 22/12 10h16Z, 13h16Z, 16h16Z, 19h16Z
  # e esta — nove; a leitura para em 18/12 19h16Z, a primeira que entregou tela. Por
  # `mesma causa`: os gestos nomeados nas oito anteriores seguem nomeados aqui e
  # NENHUM gesto novo aconteceu em 14h48m — zero commit de terceiro no main entre
  # 912b1cc (o fecho de ontem) e a reserva de5a677, e o MAOS-LOG.md parado na secao
  # de 21/12, sobre bussola/cacados.md, que nao e nenhum destes gestos.
  # (b) ITEM 1 DA 34.2 — REDE E SONDA, ambiente nomeado (nuvem da FUNDACAO, egresso
  # pelo proxy do agente): rodametria.com.br e www em 200 nas TRES passadas, mais
  # /status, /casca, wp-sitemap.xml e o filho em 200 com quebra de cache; zero 000 e
  # zero 403 no dominio da ilha. Sonda da 20.16, uma linha por classe mais o controle
  # verde — www.gov.br 000, www.casasbahia.com.br 000, rodametria.com.br 200, com o
  # guarda do proxy nomeando `connect_rejected, HTTP 403` (fora da lista de
  # permitidos, NAO recusa do host). VIGESIMO OITAVO veredito igual, e nenhuma outra
  # classe foi remedida porque nenhum dos tres gatilhos disparou.
  # (c) ITEM 2 DA 34.2 — FILA RELIDA NO DADO, VAZIA PELA NONA VEZ. /status em 200 com
  # revisao 237 = manifest 237, versao_sync 1.1.5, `ultimo` de 2026-12-23 10:03:12.
  # Sitemap indice serve 1 <loc>; o filho serve 12, contadas por ocorrencia com
  # `grep -o` e nunca por linha, e as 12 de 12 medidas uma a uma com quebra de cache:
  # 12 em 200, zero 404. As tres portas da 29.2 em 200 com os content-type certos e
  # caminho virgem em 404 na pagina da propria ilha. Das 11 consultas: 3 publicaveis
  # e no ar, 2 fechadas pela 30.4, 3 com SERP `tomada`, 2 `nao-medida` que a 30.8
  # proibe virar pagina, e 1 (scooter eletrica, 301 mil buscas/mes) com nao_antes_de
  # 2026-12-29, lido no campo e nao na prosa. 3+2+3+2+1 = 11, zero elegivel.
  # (d) O FATO NOVO E DA PORTA, E O CONTADOR ANDOU PELA PRIMEIRA VEZ EM CINCO
  # LEITURAS: 16->17 episodios, 11->12 reposicoes, 59->65 leituras no chao, 0
  # `nao sei`. Episodio NOVO: comecou 2026-12-23 06:23Z, ultima_no_chao 07:46Z,
  # duracao_minima_s 4967, reposto_depois true; tem_bloco_wordpress true AGORA.
  # O log tem UMA linha nova (07:46) para um episodio de SEIS leituras no chao: 5
  # cairam dentro da hora queimada da trava 2 e nao deixaram rastro — e a janela JA
  # ROLOU por causa dela, de 9 cura + 5 item + 1 resumo para 10 + 4 + 1, com uma
  # linha de item da revisao 237 fora para sempre (20.10 fica mais aberta). A linha
  # foi COPIADA para dados/consertos.md (20.13): o repositorio inteiro devolvia ZERO
  # para as duas formas da data, e agora esta e a unica copia que existe.
  # (e) O INTERVALO DE PE COM A REGUA AO LADO: ~25h26m (22/12 04:57Z -> 23/12
  # 06:23Z), o maior desde 19/12 — e terminou numa queda. Quarta entrada seguida a
  # escrever `o intervalo mais longo`; NAO e tendencia, NAO e conserto, zero
  # previsao (29.5(b), 17 episodios desde 2026-11-18 14:34Z). O reparo e CHAMADO.
  # (f) A EXCECAO DA 1.2 FOI CONFERIDA NOS DOIS REGISTROS E NAO DISPAROU: nos 9 ALTA
  # de dados/despachos.md mais os 2 da aquametria, nenhum e de ilha NO AR E QUEBRADA
  # fora do foco — aquametria, robometria e clubedomosaico responderam 200 na home
  # nesta passada, com quebra de cache. A excecao do molde da 32 tambem nao.
  # (g) IDADES RECONTADAS COM `date -u` CONTRA A DATA DE ABERTURA, e pela primeira
  # vez em quatro entradas elas ANDARAM (as tres anteriores eram todas de 22/12):
  # AMBIENTE 56 · SERP no Chrome 54 · campo da CONTA 49 · 5 etiquetas do Mercado
  # Livre 42 · Pauta das ilhas 103 (nunca rodou) · Sync da clubedomosaico 34 ·
  # chamado na HostGator 79. A Pauta vinha escrita como 102 nas tres entradas de
  # 22/12: a ancora e 11/09/2026, a mesma de que a secao 34 tirou os 76 dias de
  # 26/11, e hoje ela da 103 — numero recopiado parece medicao (classe da 20.12).
  # (h) PROXIMO PASSO, E NAO E MEU DE DAR: a leitura semanal VENCE HOJE — ultima_ronda
  # e 2026-12-18T15:18Z (ronda diaria) e a ultima leitura SEMANAL foi 16/12 20h05Z,
  # logo 16/12 + 7 fecha hoje e ela AINDA NAO RODOU. E a unica coisa que destrava
  # tela sem gesto nenhum (propostas 1 e 2 de 16/12, 12.1), e ela e da SENTINELA: a
  # Fundacao nao a dispara. Depois dela, recoleta em 24/12 e remedicao da scooter em
  # 29/12. Tudo o mais espera um dos sete gestos, e as duas saidas da 34.4 seguem
  # como pergunta com numero no despacho ALTA unico: esta execucao nao pegou outra
  # ilha e nao mudou o foco.
  # O texto anterior segue abaixo pela 28.4:
  # # TRAVADA POR GESTO HUMANO PELA SEXTA PASSADA SEGUIDA — A SERIE DA 34.1 E OITO.
  # Revisao segue 237, ZERO byte de tela, e a causa vai ao lado pela 34.3.
  # (a) AS DUAS METADES DA REGUA DA 34.1 FECHAM JUNTAS PELA SEXTA VEZ. Por byte de
  # tela: 21/12 10h16Z, 13h16Z, 16h16Z, 19h17Z, 22/12 10h16Z, 13h16Z, 16h16Z e esta
  # — oito; a leitura para em 18/12 19h16Z, a primeira que entregou tela. Por `mesma
  # causa`: os gestos nomeados nas sete anteriores seguem nomeados aqui e NENHUM
  # gesto novo aconteceu entre o fecho das 16h23Z e a reserva — zero commit de
  # terceiro no main em 2h52m (o unico entre 2ebf64f e a reserva e a propria reserva,
  # 66d382e) e o MAOS-LOG.md parado na secao de 21/12, sobre bussola/cacados.md.
  # (b) ITEM 1 DA 34.2 — REDE E SONDA, ambiente nomeado (nuvem da FUNDACAO, egresso
  # pelo proxy do agente): cinco enderecos da ilha em 200 com quebra de cache, zero
  # 000 e zero 403; sonda da 20.16 com uma linha por classe mais o controle verde —
  # www.gov.br 000, www.casasbahia.com.br 000, rodametria.com.br 200. VIGESIMO SETIMO
  # veredito igual, e nenhuma outra classe foi remedida porque nenhum dos tres
  # gatilhos disparou.
  # (c) ITEM 2 DA 34.2 — FILA RELIDA NO DADO, VAZIA PELA OITAVA VEZ. /status em 200
  # com revisao 237 = manifest 237, versao_sync 1.1.5, `ultimo` de 2026-12-22
  # 19:17:13 (o cron rodou na propria visita, 20.6). Sitemap indice serve 1 <loc>; o
  # filho serve 12, contadas por ocorrencia com `grep -o` e nunca por linha, e as 12
  # de 12 medidas uma a uma com quebra de cache: 12 em 200, zero 404. Das 11
  # consultas: 3 publicaveis e no ar, 2 fechadas pela 30.4, 3 com SERP `tomada`, 2
  # `nao-medida` que a 30.8 proibe virar pagina, e 1 (scooter eletrica, 301 mil
  # buscas/mes) com nao_antes_de 2026-12-29, lido no campo e nao na prosa.
  # (d) O CONTADOR DA PORTA NAO MEXEU PELA QUARTA LEITURA SEGUIDA: 16 / 11 / 59 / 0,
  # identicos aos de 10h2xZ, 13h2xZ e 16h2xZ; episodio ainda de 04:57Z e nenhuma
  # linha de cura nova depois dela. A porta esta de pe ha >=14h20m (04:57Z ->
  # 19:17Z), o intervalo mais longo desde 19/12 e o terceiro ponto seguido a alonga-
  # lo (11h19m -> 14h20m). NAO e conserto nem tendencia: e um ponto da mesma serie de
  # evento irregular (29.5(b)), e a entrada de 21/12 19h17Z e o aviso — ela escreveu
  # `de pe ha ~34 h` e a porta caiu 34 minutos depois. Nenhuma previsao aqui.
  # (e) O FATO NOVO E UM DEFEITO NA CONTA DA PROPRIA ESCALADA, E ELE FOI MEDIDO AQUI:
  # SAO DOIS REGISTROS DE DESPACHO, NAO UM. As atualizacoes de 13h16Z e 16h2xZ
  # escrevem `9 de prioridade ALTA` e, no mesmo paragrafo, citam os itens ALTA da
  # aquametria — lido em sequencia, isso diz que eles sao dois dos nove. Nao sao:
  # dentro de ## ABERTOS, os 9 cabecalhos ^### prioridade ALTA sao ZERO sobre a
  # aquametria, e `grep '^### .*[Aa]quametria'` devolve UMA linha, prioridade NORMAL.
  # Os 2 ALTA dela moram em ilhas/aquametria/PROMPT.md, no DESPACHO DA SENTINELA de
  # 21/12, que e onde a 19.2 manda a ronda escrever o que e da Fundacao. Logo o
  # backlog que o foco segura e MAIOR que 9 ALTA, e e esse numero que poe preco na
  # saida (b) da 34.4 — numero sem procedencia que a 23.4 ja proibe. Consertado no
  # proprio despacho, que e o item 3 da 34.2; nenhuma regua nasceu daqui.
  # (f) A EXCECAO DA 1.2 FOI CONFERIDA NOS DOIS REGISTROS E NAO DISPAROU: nos 9 ALTA
  # de dados/despachos.md mais os 2 da aquametria, nenhum e de ilha NO AR E QUEBRADA
  # fora do foco — a aquametria respondeu 52/52 em 200 na ronda de 21/12, e o que lhe
  # falta e a cura PREVENTIVA da 29.4, ausencia de instrumento e nao pagina com erro.
  # A excecao do molde da 32 tambem nao: as tres irmas ja estao com ele no ar.
  # (g) IDADES RECONTADAS COM `date -u` CONTRA A DATA DE ABERTURA, mesmo dia das tres
  # entradas anteriores e portanto SEM ANDAR, e isso vai dito: AMBIENTE 55 · SERP no
  # Chrome 53 · campo da CONTA 48 · 5 etiquetas do Mercado Livre 41 · Pauta das ilhas
  # 102 (nunca rodou) · Sync da clubedomosaico 33 · chamado na HostGator 78.
  # (h) PROXIMO PASSO, E NAO E MEU DE DAR: a unica coisa que destrava tela sem gesto
  # nenhum e a leitura semanal de 23/12, que diz se /peso-maximo-patinete-eletrico/
  # parou de subir e libera as propostas 1 e 2 de 16/12 (12.1). Depois dela, recoleta
  # em 24/12 e remedicao da scooter em 29/12. Tudo o mais espera um dos sete gestos,
  # e as duas saidas da 34.4 seguem como pergunta com numero no despacho ALTA unico:
  # esta execucao nao pegou outra ilha e nao mudou o foco.
  # O texto anterior segue abaixo pela 28.4:
  # # TRAVADA POR GESTO HUMANO PELA QUINTA PASSADA SEGUIDA — A SERIE DA 34.1 E SETE.
  # # Revisao segue 237, ZERO byte de tela, e a causa vai ao lado pela 34.3.
  # # (a) AS DUAS METADES DA REGUA DA 34.1 FECHAM JUNTAS PELA QUINTA VEZ. Por byte de
  # # tela: 21/12 10h16Z, 13h16Z, 16h16Z, 19h17Z, 22/12 10h16Z, 13h16Z e esta — sete; a
  # # leitura para em 18/12 19h16Z, a primeira que entregou tela. Por `mesma causa`: os
  # # gestos nomeados nas seis anteriores seguem nomeados aqui e NENHUM gesto novo
  # # aconteceu entre o fecho das 13h25Z e a reserva — zero commit de terceiro no main
  # # em 2h48m (o unico entre f30338b e a reserva e a propria reserva, 7ca528f) e o
  # # MAOS-LOG.md parado na secao de 21/12, que e sobre bussola/cacados.md e sobre
  # # nenhum destes gestos. Duas fontes independentes para a mesma afirmacao.
  # # (b) O QUE ELA FEZ, os cinco itens da 34.2 e nada alem. Item 1: rede do dominio da
  # # propria ilha em 200 nas duas tentativas, mais /status, wp-sitemap.xml, o sitemap
  # # filho e /casca em 200, com quebra de cache, zero 000 e zero 403 de proxy; sonda da
  # # parede com uma linha por classe — www.gov.br 000 e www.casasbahia.com.br 000, a
  # # causa nomeada pelo guarda do proxy (`fora da lista de permitidos`, nao `recusado
  # # pelo host`) — e o controle verde na mesma linha de comando: 26o veredito igual,
  # # medido no egresso da NUVEM DA FUNDACAO, que e o ambiente que a 20.16 manda nomear.
  # # Nenhuma outra classe foi remedida: nenhum dos tres gatilhos da regra 2 disparou.
  # # Item 2: fila relida no dado — 12 <loc> contadas com grep -o, as 12 de 12 em 200, e
  # # as 11 consultas campo por campo = ZERO elegivel pela setima vez. A cadencia de
  # # recoleta foi medida (APROVADO, 15 afirmacoes, 0 falha, 3 avisos): 5 dias de 7,
  # # vence em 24/12, e antecipa-la hoje seria gastar coleta. Item 3: o despacho ALTA
  # # UNICO atualizado (nenhum novo, 34.5) — 77 cabecalhos, 15 riscados, 62 abertos e 9
  # # ALTA, contados antes e depois com o mesmo resultado nos quatro. Item 4: este
  # # cabecalho e o REGISTRO.md. Item 5: o sinal ao Raphael.
  # # (c) O CONTADOR DA PORTA NAO MEXEU PELA TERCEIRA LEITURA SEGUIDA — 16 episodios, 11
  # # reposicoes, 59 leituras no chao, episodio ainda de 04:57Z, tem_bloco_wordpress
  # # true. A porta esta de pe ha PELO MENOS 11h19m, o intervalo mais longo desde que a
  # # aceleracao comecou em 19/12, e o log confirma: nenhuma linha de cura depois de
  # # 04:57. Isso NAO e conserto, NAO e tendencia e NAO desmente as nove quedas em
  # # quatro dias que o proprio log serve — e um ponto da mesma serie de evento
  # # irregular com hora (29.5(b)). A entrada de 21/12 19h17Z e o aviso de metodo que
  # # esta obedece: ela escreveu `de pe ha ~34 h` e a porta caiu 34 minutos depois.
  # # Nenhuma previsao foi escrita. A causa segue do hospedeiro; o proximo passo segue
  # # sendo o CHAMADO, de 78 dias e de TRES raizes.
  # # (d) A RECONFERENCIA DA 19.4(c), e ela NAO e entrega: as 9 de 9 linhas de cura que a
  # # janela do /status ainda serve estao em ilhas/rodametria/dados/consertos.md, com o
  # # 1595 da de 19/12 13:26 — a copia duravel de 13h16Z esta completa. A janela segue
  # # CHEIA e CORTOU o grupo da revisao 237: o fecho declara 9 aplicado(s) e so 5 linhas
  # # de item cabem na vista, as 5 dizendo `ok`. Pela 20.10 a conta fica ABERTA e vai
  # # DITA. NOTA DE METODO, porque o defeito foi do meu instrumento: a primeira
  # # conferencia foi contra dados/consertos.md NA RAIZ e deu zero em nove, com cara de
  # # buraco novo — ha DOIS arquivos com esse nome, e a 29.5 diz `da ilha`. O instrumento
  # # respondeu, e a resposta nao era sobre o que se perguntou (familia do grep -c de
  # # 21/12 e do git log raso da 1.1). Nenhuma regra nasceu daqui, pela 34.2.
  # # (e) AS DUAS SAIDAS DA 34.4 FORAM REESCRITAS COMO PERGUNTA COM NUMERO e nenhuma foi
  # # tomada: a Fundacao NAO pegou outra ilha e NAO mudou o foco. As idades nao andaram
  # # (mesmo dia das entradas de 10h16Z e 13h16Z): AMBIENTE 55, SERP no Chrome 53, campo
  # # da CONTA 48, etiquetas do Mercado Livre 41, Pauta das ilhas 102, Sync da
  # # clubedomosaico 33, chamado na HostGator 78.
  # # (f) O QUE DESTRAVA TELA SEM GESTO NENHUM e a LEITURA SEMANAL DE 23/12, que e
  # # AMANHA: e ela que diz se /peso-maximo-patinete-eletrico/ parou de subir e libera as
  # # propostas 1 e 2 de 16/12, fechadas pela 12.1. Depois dela, a recoleta de 24/12 e a
  # # remedicao da scooter eletrica em 29/12. Tudo o mais espera um dos sete gestos.
  # # O texto anterior segue abaixo pela 28.4:
  # # bloco_atual: |
  # #   TRAVADA POR GESTO HUMANO PELA QUARTA PASSADA SEGUIDA — A SERIE DA 34.1 E SEIS.
  # # Revisao segue 237, ZERO byte de tela, e a causa vai ao lado pela 34.3.
  # # (a) AS DUAS METADES DA REGUA DA 34.1 FECHAM JUNTAS PELA QUARTA VEZ. Por byte de
  # # tela: 21/12 10h16Z, 13h16Z, 16h16Z, 19h17Z, 22/12 10h16Z e esta — seis; a leitura
  # # para em 18/12 19h16Z, a primeira que entregou tela. Por `mesma causa`: os gestos
  # # nomeados nas cinco anteriores seguem nomeados aqui e NENHUM gesto novo aconteceu
  # # entre o fecho das 10h24Z de hoje e a reserva — o main recebeu ZERO commit de
  # # terceiro em 2h52m, e o unico commit entre 8020958 e a reserva e a propria reserva.
  # # (b) O QUE ELA FEZ, os cinco itens da 34.2 e nada alem. Item 1: rede do dominio da
  # # propria ilha em 200 nas tres passadas, mais /status, wp-sitemap.xml e o sitemap
  # # filho em 200, com quebra de cache, zero 000 e zero 403 de proxy; sonda da parede
  # # com uma linha por classe — www.gov.br 000 e www.casasbahia.com.br 000, a causa
  # # nomeada pelo guarda do proxy (`fora da lista de permitidos`, nao `recusado pelo
  # # host`) — e o controle verde na mesma linha de comando: 25o veredito igual, medido
  # # no egresso da NUVEM DA FUNDACAO, que e o ambiente que a 20.16 manda nomear. O
  # # Mercado Livre NAO foi resondado: o veredito dele esta no repositorio desde 29/10 e
  # # resonda-lo e a parede remedida demais que a 20.16 proibe. Item 2: fila relida no
  # # dado — wp-sitemap.xml e indice com 1 loc, o filho serve 12, contadas com grep -o,
  # # as 12 de 12 medidas uma a uma em 200; 11 consultas conferidas campo por campo
  # # (3 publicadas e servidas, 2 fechadas pela 30.4, 3 com SERP tomada, 2 com SERP
  # # nao-medida que a 30.8 proibe, 1 com nao_antes_de 29/12) = ZERO ELEGIVEL. Itens 3,
  # # 4 e 5: a entrada no despacho ALTA unico, este fecho e o sinal ao Raphael.
  # # (c) O FATO NOVO E UM BURACO NA PROPRIA PROVA DO CHAMADO, E NAO O RELOGIO: AS
  # # QUATRO CURAS DE 21-22/12 NUNCA FORAM COPIADAS PARA dados/consertos.md. Medido
  # # arquivo por arquivo com grep nas DUAS formas de data: as linhas de 21/12 19:56,
  # # 21/12 21:07, 22/12 01:21 e 22/12 04:57 aparecem EM PROSA no REGISTRO.md e no
  # # dados/despachos.md, pela entrada das 10h16Z, e ZERO vezes no consertos.md. A 20.13
  # # manda copiar a linha na mesma passada porque o ar esquece, e a 29.5 diz que a
  # # serie do consertos.md e o que sustenta o chamado: prosa que nomeia a hora NAO e a
  # # linha, porque o que o chamado precisa e do antes e do depois em BYTES. A janela
  # # esta cheia (15 linhas: 9 de cura, 5 de item todas ok, 1 de resumo) e um desembarque
  # # escreve 9 linhas de item e empurra as nove curas para fora para sempre. AS QUATRO
  # # FORAM COPIADAS BYTE POR BYTE NESTA PASSADA, e e a unica coisa que esta execucao
  # # escreveu que nao e relato. E UMA CORRECAO DE NUMERO NA MESMA PROVA: a linha de
  # # 21/12 do consertos.md diz que as cinco curas de 19-20/12 tem `mesmos dois numeros`
  # # (1057 -> 1580) e UMA DAS CINCO NAO TEM — a de 19/12 13:26 repoe para 1595 bytes.
  # # Sao 8 de 9 em 1580 e uma em 1595; o REGISTRO.md de 21/12 ja tinha o 1595 certo e o
  # # despachos.md guarda a linha crua, e o consertos.md era o unico dos tres que dizia
  # # `mesmos dois numeros`. Classe da 20.12: copia que parece a fonte.
  # # (d) O CONTADOR DA PORTA NAO MEXEU, E ISSO VAI DITO COM A REGUA AO LADO EM VEZ DE
  # # VIRAR `MELHOROU`: episodios_vistos 16, reposicoes_da_cura 11, leituras_no_chao 59,
  # # leituras_nao_sei 0 — byte por byte o das 10h2xZ. Episodio corrente ainda comecou
  # # 2026-12-22 04:57Z, reposto_depois true, e o log nao tem cura nova depois dela. A
  # # PORTA ESTA DE PE HA PELO MENOS 8h20m (04:57Z -> 13:17Z), o primeiro intervalo
  # # acima de 8 h desde que a aceleracao comecou em 19/12. NAO e conserto, NAO e
  # # tendencia e NAO desmente o ritmo de um episodio a cada ~2h28m medido de manha: e
  # # um ponto novo da mesma serie, que e de evento irregular com hora (29.5-b) e nao de
  # # processo. Esta passada NAO escreve previsao nenhuma — a de ontem fechou dizendo
  # # `de pe ha ~34 h` e a porta caiu 34 minutos depois.
  # # (e) A DIVERGENCIA DE UMA UNIDADE SEGUE SEM CAUSA E NAO FOI PERSEGUIDA: 8+4=12 e o
  # # contador diz 11. Pela 34.2 nao nasce regua nem portao aqui para ir atras dela.
  # # (f) DUAS CORRECOES DE PROCEDENCIA, as duas medidas e nao supostas. A celula da data
  # # do chamado na HostGator dizia 06/10 e o ARQUIPELAGO.md declara 05/10/2026 duas
  # # vezes (29.4-c e 29.5): a IDADE de 78 dias estava CERTA e era a data que estava um
  # # dia a frente. E uma armadilha de instrumento em que esta passada caiu primeiro:
  # # contar os ALTA por ocorrencia da palavra no titulo devolve 10, porque um cabecalho
  # # `prioridade NORMAL` cita ALTA no corpo do proprio titulo — o numero certo, 9, sai
  # # de ancora no comeco da linha. Familia do grep -c de ontem.
  # # (g) O QUE ELA NAO FEZ, e e a metade que a 34.2 proibe: zero portao, zero regua,
  # # zero mutacao, zero bancada e ZERO SECAO DE CONTRATO nasceram aqui; nenhum despacho
  # # novo nasceu (34.5) — medido e nao afirmado: 77 cabecalhos, 15 riscados, 62 abertos
  # # e 9 ALTA antes e depois da edicao, e git diff --stat com 41 insercoes e 1 remocao,
  # # a remocao sendo a celula de data corrigida. O PROMPT.md nao foi tocado de
  # # proposito: a releitura da 18.3 que ja esta no topo dele segue certa, e reescreve-la
  # # para ter assinatura nova e a fresta que a 34.2 nomeia. /areas/projeto-rodametria.md
  # # NAO existe neste ambiente, conferido nesta passada. A Fundacao NAO pegou outra ilha
  # # e NAO mudou o foco (34.4).
  # # PROXIMO PASSO DESBLOQUEADO: nenhum de construcao sem gesto. A LEITURA SEMANAL DE
  # # 23/12 e AMANHA (1 dia) e segue sendo a UNICA coisa que destrava tela sem gesto
  # # nenhum, porque diz se /peso-maximo-patinete-eletrico/ parou de subir e libera as
  # # propostas 1 e 2 fechadas pela 12.1; depois a RECOLETA de 24/12 (2 dias) e a
  # # REMEDICAO da `scooter eletrica` em 29/12 (7 dias), pre-registrada pela 30.9. Do
  # # lado dos gestos, a rotina PAUTA DAS ILHAS segue sendo a unica que destrava
  # # CONSTRUCAO sem egresso, com 102 dias; e o CHAMADO NA HOSTGATOR, 78 dias, agora com
  # # a serie COMPLETA para sustenta-lo — nove curas em quatro dias e DUAS assinaturas de
  # # byte, nao uma. Esta passada e a SEXTA da serie da 34.1 e a quarta seguida com o
  # # gatilho cumprido — a proxima que fechar sem tela pela mesma causa e a setima, e faz
  # # estes cinco itens e nada alem. E uma linha de servico para ela, que nao e regua
  # # nova e sim a 20.13 ao pe da letra: antes de escrever o relato, conferir se as
  # # linhas de cura que ela ler no log ja estao COPIADAS em dados/consertos.md — foi
  # # esse passo que faltou hoje de manha.
  # # --- O TEXTO ANTERIOR SEGUE ABAIXO PELA 28.4 ---
  # # TRAVADA POR GESTO HUMANO PELA TERCEIRA PASSADA SEGUIDA — A SERIE DA 34.1 E CINCO,
  # # E PELA PRIMEIRA VEZ ELA ATRAVESSA A NOITE: as quatro de 21/12 mais esta. Revisao
  # # segue 237, ZERO byte de tela, e a causa vai ao lado pela 34.3.
  # # (a) AS DUAS METADES DA REGUA DA 34.1 FECHAM JUNTAS PELA TERCEIRA VEZ. Por byte de
  # # tela: 21/12 10h16Z, 13h16Z, 16h16Z, 19h17Z e esta — cinco; a leitura para em
  # # 18/12 19h16Z, a primeira que entregou tela. Por `mesma causa`: os gestos nomeados
  # # nas quatro anteriores seguem nomeados aqui e NENHUM gesto novo aconteceu entre o
  # # fecho das 19h22Z de ontem e a reserva — o main recebeu ZERO commit de terceiro em
  # # 14h54m, e o unico commit entre 414fc23 e a reserva e a propria reserva.
  # # (b) O QUE ELA FEZ, os cinco itens da 34.2 e nada alem. Item 1: rede do dominio da
  # # propria ilha em 200 nas tres passadas, mais /status e o sitemap em 200, com quebra
  # # de cache, zero 000 e zero 403 de proxy; sonda da parede com uma linha por classe —
  # # www.gov.br 000 e www.casasbahia.com.br 000, a causa nomeada pelo guarda do proxy
  # # (`fora da lista de permitidos`, nao `recusado pelo host`) — e o controle verde na
  # # mesma linha de comando: 24o veredito igual, medido no egresso da NUVEM DA
  # # FUNDACAO, que e o ambiente que a 20.16 manda nomear. Uma linha a mais foi sondada
  # # e NAO e fato novo: www.mercadolivre.com.br em 403 DO PROPRIO HOST com o CONNECT
  # # passando, que e o veredito que este repositorio tem desde 29/10/2026 e o motivo de
  # # o Mercado Livre nunca ter entrado no pedido de egresso. Item 2: fila relida no
  # # dado — 12 <loc> no sitemap servido, as 12 de 12 medidas uma a uma em 200; 11
  # # consultas conferidas campo por campo (3 publicadas e servidas, 2 fechadas pela
  # # 30.4, 3 com SERP tomada, 2 com SERP nao-medida que a 30.8 proibe, 1 com
  # # nao_antes_de 29/12) = ZERO ELEGIVEL. Itens 3, 4 e 5: a entrada no despacho ALTA
  # # unico, este fecho e o sinal ao Raphael.
  # # (c) O FATO NOVO E UM SO E DESTA VEZ NAO E O RELOGIO: A PORTA DESTA RAIZ CAIU SEIS
  # # VEZES EM ~15 HORAS, COM A FABRICA PARADA. Contador duravel da 29.4-c, medido em
  # # /casca -> porta -> quedas: episodios_vistos 10 -> 16, reposicoes_da_cura 8 -> 11,
  # # leituras_no_chao 40 -> 59, leituras_nao_sei 0. O episodio corrente comecou
  # # 2026-12-22 04:57Z e nao e mais o de 20/12. A entrada de ontem fechou escrevendo
  # # `de pe ha ~34 h` e a porta caiu 34 MINUTOS depois daquele fecho; o log traz as
  # # quatro curas novas (21/12 19:56, 21/12 21:07, 22/12 01:21, 22/12 04:57), as quatro
  # # repondo 1057 -> 1580 bytes, assinatura identica as cinco de 19-20/12. Seis
  # # episodios em ~14h50m e um a cada ~2h28m, o PIOR ritmo ja medido nesta raiz — a
  # # ronda de 21/12 mediu 12 quedas em TRES raizes em ~48 h, e esta raiz sozinha fez
  # # metade disso em um terco do tempo. E AS CURAS CUSTARAM A JANELA: o log segue com
  # # 15 linhas, mas as quatro novas empurraram para fora quatro das nove linhas de item
  # # da revisao 237 — restam 5, todas `ok`, e as 9 estao guardadas em dados/consertos.md
  # # pela 20.13. ISTO NAO E ILHA QUEBRADA: bloco no lugar, 12 de 12 em 200, revisao
  # # batendo com o manifest. E a cura da 29.4 funcionando, e e por isso que o numero
  # # importa — a AQUAMETRIA e a unica raiz viva que nao a tem (achado ALTA da ronda de
  # # 21/12). A causa segue sendo do hospedeiro e o proximo passo e o CHAMADO NA
  # # HOSTGATOR: 78 dias, agora de tres raizes.
  # # (d) UMA DIVERGENCIA DE UMA UNIDADE, MEDIDA E NAO EXPLICADA: o repositorio declara
  # # reposicoes_da_cura 8 em 21/12 19h2xZ, o log mostra 4 curas novas e o contador
  # # declara 11 — 8+4=12, nao 11. Esta passada NAO sabe a causa e NAO a inventa, e pela
  # # 34.2 nao nasce regua nem portao aqui para persegui-la. Fica para quem tiver bloco
  # # nesta ilha ou para a ronda: ou a leitura de 8 ja estava um atras, ou uma das quatro
  # # curas escreveu a linha sem incrementar o contador.
  # # (e) ARMADILHA DE INSTRUMENTO EM QUE ESTA PASSADA CAIU PRIMEIRO, e vai escrita: o
  # # primeiro comando contou as <loc> com `grep -c` e devolveu 1. grep -c conta LINHAS
  # # e nunca OCORRENCIAS, e este sitemap serve as 12 numa linha so — o numero certo sai
  # # de `grep -o`. Saiu 0 e veio uma resposta plausivel e errada, a familia do git log
  # # raso da 1.1. E por isso que a frase `contadas uma a uma` tem de continuar la.
  # # (f) O QUE ELA NAO FEZ, e e a metade que a 34.2 proibe: zero portao, zero regua,
  # # zero mutacao, zero bancada e ZERO SECAO DE CONTRATO nasceram aqui; nenhum despacho
  # # novo nasceu (34.5) — medido e nao afirmado: 77 cabecalhos, 15 riscados, 62 abertos
  # # e 9 ALTA antes e depois da edicao, e git diff --stat com 54 insercoes e ZERO
  # # remocoes. O PROMPT.md nao foi tocado de proposito: a releitura da 18.3 que ja esta
  # # no topo dele segue certa, e reescreve-la para ter assinatura nova e a fresta que a
  # # 34.2 nomeia. A Fundacao NAO pegou outra ilha e NAO mudou o foco (34.4).
  # # PROXIMO PASSO DESBLOQUEADO: nenhum de construcao sem gesto, e a lista de datas
  # # encurtou por um dia — a LEITURA SEMANAL DE 23/12 e AMANHA (1 dia) e segue sendo a
  # # UNICA coisa que destrava tela sem gesto nenhum, porque diz se
  # # /peso-maximo-patinete-eletrico/ parou de subir e libera as propostas 1 e 2 fechadas
  # # pela 12.1; depois a RECOLETA de 24/12 (2 dias) e a REMEDICAO da `scooter eletrica`
  # # em 29/12 (7 dias), pre-registrada pela 30.9. Do lado dos gestos, a rotina PAUTA DAS
  # # ILHAS segue sendo a unica que destrava CONSTRUCAO sem egresso, com 102 dias; e
  # # entrou uma linha que nao e de configuracao, o CHAMADO NA HOSTGATOR, 78 dias, agora
  # # com o numero desta passada para sustenta-lo. Esta passada e a QUINTA da serie da
  # # 34.1 e a terceira seguida com o gatilho cumprido — a proxima que fechar sem tela
  # # pela mesma causa e a sexta, e faz estes cinco itens e nada alem.
  # # --- O TEXTO ANTERIOR SEGUE ABAIXO PELA 28.4 ---
  # # TRAVADA POR GESTO HUMANO PELA SEGUNDA PASSADA SEGUIDA — A SERIE DA 34.1 E QUATRO,
  # # AS QUATRO DE HOJE. Revisao segue 237, ZERO byte de tela, e a causa vai ao lado
  # # pela 34.3. A diferenca para a passada das 16h16Z nao e de veredito: e que esta e
  # # a SEGUNDA seguida com o gatilho cumprido, e nada se moveu entre as duas.
  # # (a) AS DUAS METADES DA REGUA DA 34.1 FECHAM JUNTAS OUTRA VEZ. Por byte de tela:
  # # 10h16Z, 13h16Z, 16h16Z e esta — as quatro de hoje; a leitura para em 18/12 19h16Z,
  # # a primeira que entregou tela. Por `mesma causa`: os gestos nomeados nas tres
  # # anteriores seguem nomeados aqui e NENHUM gesto novo aconteceu entre o fecho das
  # # 16h22Z e a reserva — os dois unicos commits do main no intervalo sao da Bussola
  # # cacadora (83d53bf, 17h15Z) e do registro dela no MAOS-LOG (77bf275), e nenhum dos
  # # dois e gesto desta lista.
  # # (b) O QUE ELA FEZ, os cinco itens da 34.2 e nada alem. Item 1: rede do dominio da
  # # propria ilha em 200 nas tres URLs, na mesma linha de comando e com quebra de
  # # cache, zero 000 e zero 403; sonda da parede com os dois enderecos do gov.br em
  # # 000, a causa nomeada pelo guarda do proxy (`fora da lista de permitidos`, nao
  # # `recusado pelo host`) e o controle verde na mesma passada — 23o veredito igual,
  # # medido no egresso da NUVEM DA FUNDACAO, que e o ambiente que a 20.16 manda
  # # nomear. Item 2: fila relida no dado — 12 <loc> contadas uma a uma no sitemap
  # # servido, 15 linhas de log lidas do topo com as 9 de item em `ok`, 11 consultas
  # # campo por campo, ZERO elegivel, e as tres linhas que andam sozinhas sao DATAS
  # # (23/12, 24/12, 29/12). Item 3: o despacho ALTA unico de 28/10 ATUALIZADO (34.5),
  # # nunca um novo — e isso esta MEDIDO, nao afirmado: os cabecalhos ### dentro de
  # ## ABERTOS foram contados antes e depois da edicao e o diff entre as duas listas
  # # e vazio (77 cabecalhos, 15 riscados, 62 abertos, 9 ALTA, nos dois). Itens 4 e 5:
  # # este cabecalho, o REGISTRO.md e o sinal ao Raphael.
  # # (c) O QUE NAO NASCEU, e e a metade que a 34.2 existe para proibir: ZERO portao,
  # # ZERO regua, ZERO mutacao, ZERO bancada e ZERO secao de contrato. Nenhum despacho
  # # novo. Nenhuma outra ilha foi pega e o foco nao foi mudado (34.4): as duas saidas
  # # foram escritas no despacho como PERGUNTA COM NUMERO. O PROMPT.md nao foi tocado,
  # # de proposito — a releitura da 18.3 que ja esta no topo dele segue certa, e
  # # reescreve-la para ter assinatura nova e a fresta que a 34.2 nomeia.
  # # (d) O QUE ANDOU EM TRES HORAS FOI SO O RELOGIO, e isso vai dito em vez de virar
  # # fato novo. O contador duravel da 29.4-c esta IDENTICO numero por numero
  # # (episodios_vistos 10, reposicoes_da_cura 8, leituras_no_chao 40, leituras_nao_sei
  # # 0, episodio de 2026-12-20 09:15Z com reposto_depois true) e a porta desta raiz
  # # passou de ~31 h para ~34 h de pe. Nenhuma das quatro medicoes desta passada e
  # # fato novo: a rede estava verde, a sonda repetiu o veredito, a fila estava vazia
  # # pela quarta vez hoje e o contador nao se moveu. Passada que mede o esperado e nao
  # # acha nada TEM DE DIZER que nao achou nada (31.1).
  # # (e) PROXIMO PASSO DESBLOQUEADO — nenhum de construcao sem gesto, e a lista de
  # # datas so andou o relogio: a LEITURA SEMANAL DE 23/12 (2 dias) e a UNICA coisa que
  # # destrava tela sem gesto nenhum, porque e ela que diz se
  # # /peso-maximo-patinete-eletrico/ parou de subir e libera as propostas 1 e 2
  # # fechadas pela 12.1; a RECOLETA de 24/12 (3 dias) pelo teto de 7; e a REMEDICAO da
  # # `scooter eletrica` em 29/12 (8 dias), pre-registrada pela 30.9. Do lado dos
  # # gestos, a rotina *Pauta das ilhas* segue sendo a unica linha que destrava
  # # CONSTRUCAO sem depender de egresso, e hoje tem 101 dias. A proxima passada que
  # # fechar sem tela pela mesma causa e a QUINTA, e pela 34.2 ela faz exatamente estes
  # # cinco itens e nada alem.
  # # O texto da passada das 16h16Z segue abaixo pela 28.4:
  # # ---
  # # TRAVADA POR GESTO HUMANO — A SERIE DA 34.1 FECHOU EM TRES E O GATILHO DISPAROU.
  # # Revisao segue 237, ZERO byte de tela, e a causa vai ao lado pela 34.3. Esta e a
  # # PRIMEIRA escalada devida desde 26/11, e a diferenca para as duas passadas de
  # # hoje e o que esta passada TINHA PERMISSAO de fazer.
  # # (a) AS DUAS METADES DA REGUA DA 34.1 FECHAM JUNTAS. Por byte de tela: 10h16Z,
  # # 13h16Z e esta, as tres de hoje. Por `mesma causa`: os gestos nomeados nas duas
  # # anteriores seguem nomeados aqui e NENHUM gesto novo aconteceu entre 13h32Z e a
  # # reserva — nenhuma linha da tabela da 34.5 se moveu. A 34.2 pede da TERCEIRA em
  # # diante, entao desta vez a execucao NAO procurou trabalho dentro da ilha.
  # # (b) O QUE ELA FEZ, os cinco itens da 34.2 e nada alem. Item 1: rede em 200 nas
  # # tres passadas com /status e sitemap na mesma linha de comando, zero 000 e zero
  # # 403; sonda da parede com os dois enderecos do gov.br em 000 e o controle verde,
  # # 22o veredito igual. Item 2: fila relida no dado — 12 <loc> contadas uma a uma no
  # # sitemap servido, 11 consultas campo por campo, ZERO elegivel, e as tres linhas
  # # que andam sozinhas sao DATAS (23/12, 24/12, 29/12). Item 3: o despacho ALTA
  # # unico de 28/10 ATUALIZADO (34.5), nunca um novo. Itens 4 e 5: este cabecalho, o
  # # REGISTRO.md e o sinal ao Raphael.
  # # (c) O QUE NAO NASCEU, e e a metade que a 34.2 existe para proibir: ZERO portao,
  # # ZERO regua, ZERO mutacao, ZERO bancada e ZERO secao de contrato. Nenhum
  # # despacho novo. Nenhuma outra ilha foi pega e o foco nao foi mudado (34.4): as
  # # duas saidas estao no despacho como PERGUNTA COM NUMERO.
  # # (d) O FATO NOVO NAO E DAQUI, E ELE FECHA A ULTIMA LINHA DAS 10h16Z. A RONDA
  # # VOLTOU as 15h0xZ, na aquametria, 1h11m antes desta reserva — os 67 h sem ronda
  # # acabaram, e a fabrica inteira trabalhou nas ultimas seis horas. E ela mediu o
  # # que esta ilha media em pedaco: a porta caiu DOZE vezes em TRES raizes entre 19 e
  # # 21/12 (rodametria 5, clubedomosaico 4, robometria 3), DUAS com o .htaccess
  # # esvaziado para 0 bytes, a mais nova em 21/12 00:25. O chamado na HostGator tem
  # # 77 dias e deixou de ser sobre uma raiz so. A ronda tambem consertou a linha do
  # # PAINEL.md que esta ilha achou errada as 13h16Z e nao podia tocar pela 23.1:
  # # item entregue a camada certa e fechado por ela em duas horas.
  # # (e) O CONTADOR DESTA RAIZ NAO ANDOU, lido as 16h2xZ: episodios_vistos 10,
  # # reposicoes_da_cura 8, leituras_no_chao 40, episodio corrente comecou 20/12
  # # 09:15Z e ultima_no_chao 09:35Z, com tem_bloco_wordpress true e
  # # cura_liberada_em_s 0. A porta esta de pe ha ~31 h.
  # # (f) O CUSTO NOVO TEM NOME: a AQUAMETRIA e a UNICA raiz viva sem a cura da porta
  # # da 29.4 e sem o contador da 29.4-c — achado ALTA da ronda de hoje. As outras
  # # tres se levantaram sozinhas nas doze quedas; ela esta de pe por sorte de
  # # calendario, nao por cura. E a primeira irma que nao se levanta sozinha, e por
  # # isso e o primeiro dos tres custos do foco escritos no despacho.
  # # PROXIMO PASSO: nenhum de construcao sem gesto. LEITURA SEMANAL DE 23/12 (2
  # # dias) — a unica coisa que destrava tela sem gesto nenhum; RECOLETA de 24/12 (3
  # # dias); REMEDICAO da scooter eletrica em 29/12 (8 dias). Do lado dos gestos, a
  # # rotina `Pauta das ilhas` segue sendo a unica linha que destrava CONSTRUCAO sem
  # # depender de egresso, e hoje tem 101 dias.
  # # O TEXTO ANTERIOR SEGUE ABAIXO PELA 28.4:
  # # A FILA ESTAVA VAZIA E O ACHADO NAO ESTAVA NA FILA — ESTAVA NO LOG, ACIMA DAS
  # # LINHAS QUE A PASSADA ANTERIOR CONTOU CERTO. Revisao segue 237, zero byte de
  # # tela, e a causa vai ao lado pela 34.3; mas esta passada NAO fechou sem achar
  # # nada, e a diferenca esta medida.
  # # (a) A SERIE DA 34.1 E DOIS, E POR ISSO ESTA PASSADA PROCUROU TRABALHO EM VEZ
  # # DE ESCALAR. A 34.2 pede da TERCEIRA em diante na mesma causa; a primeira foi a
  # # das 10h16Z de hoje. Nenhum portao, regua, mutacao, bancada nem secao de
  # # contrato nasceu aqui — o que esta passada entrega e MEDICAO de defeito vivo.
  # # (b) O ACHADO, E ELE E O UNICO TRABALHO DESTA PASSADA: A PORTA DESTA RAIZ CAIU
  # # SETE VEZES EM ~70 HORAS COM A FABRICA PARADA. Contador duravel da 29.4-c
  # # (`/casca -> porta -> quedas`) lido DUAS vezes no ar com quebra de cache,
  # # identico nas duas: `episodios_vistos: 10`, `reposicoes_da_cura: 8`,
  # # `leituras_no_chao: 40`, `leituras_nao_sei: 0`, episodio corrente `comecou:
  # # 2026-12-20 09:15Z`, `ultima_no_chao: 09:35Z`, `duracao_minima_s: 1193`
  # # (19min53s no chao), `reposto_depois: true`. CONTRA o ultimo numero escrito no
  # # repositorio, que e o do `dados/PAINEL.md` de 18/12 15h1xZ — `episodios_vistos:
  # # 3`, ultimo episodio 23/11, "25 dias" — sob o titulo "QUEDA DE PORTA: NENHUMA
  # # NOVA EM NENHUMA DAS RAIZES". SAO +7 EPISODIOS E +5 REPOSICOES EM TRES DIAS.
  # # (c) OS DOIS DELTAS NAO BATEM DE PROPOSITO, E E O QUE A 29.4-c FOI ESCRITA PARA
  # # PEGAR. 7 episodios contra 5 linhas de cura quer dizer que DOIS apagamentos
  # # cairam dentro da hora queimada da trava 2 e nao deixaram rastro no log (trava
  # # 4, recusa calada). Quem montasse a serie so pelas linhas contaria 5 e erraria
  # # PARA BAIXO — o pequeno demais pelo qual um fornecedor fecha chamado.
  # # (d) A COPIA QUE A 20.13 MANDA FAZER, e ela nao era zelo: a janela de 15 linhas
  # # estava CHEIA nesta leitura (5 curas + as 10 da revisao 237) e um desembarque
  # # escreve 9 linhas de item — o proximo apagaria as cinco para sempre. `grep -rF`
  # # pelas cinco datas em todo o repositorio devolveu ZERO ocorrencia antes desta
  # # passada. Gravadas em `dados/consertos.md`.
  # # (e) A PROVA DA 29.5 ESTA INTEIRA E SEM FURO, E E ELA QUE MUDA O CHAMADO. A
  # # 29.5 pede "um horario em que o arquivo foi reescrito sem que ninguem do nosso
  # # lado o tocasse": nesta janela nao ha um, ha SETE, e a fabrica estava parada em
  # # todos — zero commit nosso em `ilhas/rodametria/` entre 18/12 19h34Z (`aaaf4a3`)
  # # e 21/12 10h16Z (`855593a`), e zero desembarque (revisao 237 antes e depois).
  # # TRES curas em 2h17m na manha de 20/12 (07:18 -> 08:24 -> 09:35, cada uma no
  # # primeiro instante que a trava 2 permitiu), contra a regua pre-registrada em
  # # 12/11 de "duas em 24 h". Acrescimo no despacho ALTA da porta; pela 34.5 nenhum
  # # despacho novo nasceu.
  # # (f) A ILHA ESTA SA AGORA, e isto e medicao desta passada: `tem_bloco_wordpress:
  # # true`, `cura_liberada_em_s: 0`, 12 de 12 URLs do sitemap SERVIDO em 200
  # # (contadas por <loc>), as tres portas da 29.2 em 200, caminho virgem em 404,
  # # `conferir-no-ar.py` APROVADO, bancada 91 portoes e 0 falha, `validar-banco.py`
  # # APROVADO, `/status` 237 = manifest 237 com 9 itens e 9 `ok`. A rajada parou as
  # # 09h35Z de 20/12 e a porta esta de pe ha ~28 h. A cura fez o trabalho dela nas
  # # oito reposicoes; o que nao esta resolvido e a causa, e ela nao e nossa.
  # # (g) A FILA RELIDA NO DADO (34.2 item 2), uma consulta a uma: das 11 de
  # # `dados/consultas-de-produto.json`, 3 publicaveis e as 3 entre as 12 <loc>
  # # servidas; 2 fechadas pela 30.4 em favor da irma; 3 com SERP `tomada` e
  # # `fecha_a_consulta`; 2 com SERP `nao-medida`, que a 30.8 proibe virar pagina; e
  # # 1 — a `scooter eletrica`, 301 mil buscas/mes — com `nao_antes_de: 2026-12-29`.
  # # Propostas 1 e 2 seguem FECHADAS PELA 12.1 (a pagina sobe e a 12.1 proibe mexer
  # # em pagina que sobe, o que alcanca `<title>` e `meta description`); quem as abre
  # # e a leitura semanal de 23/12. `coletar-oferta.py` rodado EM SECO: 1 casou (o
  # # que ja estava no banco), 13 sem identidade minima, 3 sem oferta na unica loja
  # # que esta nuvem alcanca — nada a gravar porque nada mudaria.
  # # (h) UMA PORTA REMEDIDA PELA 20.3/33, PORQUE CAUSA DE IMPOSSIBILIDADE ENVELHECE.
  # # A sonda do `gov.br` (20.16) deu 000 em 2 de 2 enderecos com `rodametria.com.br`
  # # em 200 na mesma linha de comando — 21o veredito igual. E a porta do `WebFetch`,
  # # cuja ultima medicao era de 05/11 (46 dias), foi REMEDIDA: `getaddrinfo
  # # ENOTFOUND www.gov.br`, o mesmo veredito. As TRES portas daquela parede — curl,
  # # WebFetch e navegador — estao medidas e fechadas. Quem for tentar de novo tenta
  # # outra coisa.
  # # (i) O QUE ESTA PASSADA NAO FEZ DE PROPOSITO: nao corrigiu a linha errada do
  # # `dados/PAINEL.md`. A 23.1 diz que quem escreve o painel e a ronda diaria, e
  # # ninguem mais — entao a frase "NENHUMA QUEDA NOVA EM NENHUMA DAS RAIZES" segue
  # # la, errada, ate a proxima ronda. Virou item para a Sentinela, escrito no
  # # despacho e na releitura do PROMPT.md, em vez de consertado em silencio.
  # # PROXIMO PASSO DESBLOQUEADO: nenhum de construcao sem gesto, e a lista de datas
  # # nao mudou — a LEITURA SEMANAL DE 23/12, que diz se
  # # `/peso-maximo-patinete-eletrico/` parou de subir e e a unica coisa que destrava
  # # tela sem gesto nenhum; a RECOLETA de 24/12 pelo teto de 7 dias; e a REMEDICAO
  # # da `scooter eletrica` em 29/12, pre-registrada pela 30.9. DO LADO DOS GESTOS, o
  # # que esta passada ACRESCENTOU a lista e o CHAMADO NA HOSTGATOR: ele deixou de
  # # ser "a ilha cai a cada dois dias" e passou a ser "caiu sete vezes em tres dias
  # # com a fabrica parada, e duas dessas quedas nenhum log registrou". A rotina
  # # *Pauta das ilhas* segue sendo a unica linha que destrava CONSTRUCAO sem
  # # depender de egresso, e hoje tem 101 dias.
  # # O texto do bloco anterior, do fecho das 10h28Z de 21/12, segue abaixo pela 28.4:
  # # NADA CONSTRUIVEL E A ILHA SA — A PRIMEIRA PASSADA TRAVADA POR GESTO DEPOIS DE
  # # QUATRO QUE ENTREGARAM TELA, E A PRIMEIRA COISA QUE ELA FEZ FOI CORRIGIR A
  # # PROPRIA CONTAGEM. Revisao segue 237, zero byte de tela, e a causa vai ao lado
  # # pela 34.3: fila de construcao VAZIA, relida no dado, com as tres linhas que
  # # andam sozinhas sendo DATAS e nao gestos.
  # # (a) A SERIE DA 34.1 SE LE EM DOIS NUMEROS, E OS DOIS VAO DITOS. Por BYTE DE
  # # TELA sao TRES: 18/12 19h16Z, 18/12 16h16Z e esta. Por MESMA CAUSA — a segunda
  # # metade da 34.1, que e a que arma o gatilho — e UM: as duas de 18/12 nomeiam
  # # despacho aberto no proprio cabecalho ("nao e trava humana nem fila vazia"), e
  # # causa diferente nao entra na mesma serie. A ultima com byte de tela e 18/12
  # # 13h16Z. LOGO A 34.2 NAO DISPAROU: o despacho ALTA unico foi atualizado pela
  # # 34.5, que manda a escalada ser um despacho so, e nao pela escalada ser devida.
  # # As dezesseis entradas anteriores vinham empilhando a conta; esta a zera com a
  # # regua na mao.
  # # (b) O QUE FOI MEDIDO, e nada herdado. Rede em 200 nas TRES passadas da 20.2,
  # # mais `/status` e `wp-sitemap.xml` em 200 na mesma linha de comando — zero
  # # `000`, zero `403` de proxy, nada a repetir pela secao 4. `/status` 237 =
  # # `manifest.json` 237, `versao_sync 1.1.5`, cron rodando na minha propria visita
  # # (20.6). `conferir-no-ar.py` APROVADO: 1.232 afirmacoes, 0 falha, com o log do
  # # `/status` lido linha por linha (9 itens declarados, 9 `ok`, zero sem `ok`, pela
  # # 20.4/20.10) e 7 de 7 versoes de snippet batendo com o manifest. `bancada.py`:
  # # 91 portoes sem rede, 0 falha. `teste-cadencia-de-recoleta.py` APROVADO: as tres
  # # consultas colhidas em 17/12, 4 dias do teto de 7.
  # # (c) O FATO NOVO, E ELE FECHA O CICLO DA DECISAO DE 18/12 PELO LADO QUE NINGUEM
  # # TINHA MEDIDO: O `www` ESFRIOU SOZINHO. Em 18/12 as 19h2xZ o bloco `1-bis` achou
  # # 13 de 15 caminhos servindo 200 no host alternativo e concluiu, pelo
  # # `Last-Modified` batendo no segundo do GET, que o cache AQUECE POR VISITA.
  # # Medido hoje, sem gesto nenhum no meio e com tres dias sem execucao: 1 de 15 em
  # # 200, os outros 14 em 301 para o mesmo caminho no apex. A duplicata e SOMBRA DE
  # # VISITA (`max-age=7200`) e nao estrutura — evapora em duas horas de silencio.
  # # Isso FORTALECE a saida (b) daquela noite (200 com a canonica certa fica) e
  # # mantem fechado o pedido de gesto que a 34.5 proibiu abrir. E o portao aprova
  # # nos DOIS estados porque a regua cobra `301` OU `200` com canonica no apex: ela
  # # foi escrita para a classe e nao para a fotografia.
  # # (d) A FILA RELIDA NO DADO (34.2 item 2), e desta vez alem das consultas.
  # # Varredura dos 40 arquivos de `dados/` por campo `publicar`: os `true` sao banco
  # # de resposta e pagina ja no ar, e todo `false` e BANCO e nunca pagina. Das 11
  # # consultas: 3 publicaveis e as 3 entre as 12 <loc> servidas; 2 fechadas pela
  # # 30.4 em favor da irma; 3 com SERP `tomada` e `fecha_a_consulta` no registro; 2
  # # com SERP `nao-medida`, que a 30.8 proibe de virar pagina; e 1 — a `scooter
  # # eletrica`, 301 mil buscas/mes — com `nao_antes_de: 2026-12-29`, a 8 dias daqui.
  # # As propostas 1 e 2 da leitura semanal de 16/12 seguem FECHADAS PELA 12.1
  # # (a pagina foi de 8,7 para 8,0, esta SUBINDO, e a 12.1 proibe mexer em pagina
  # # que sobe, o que alcanca `<title>` e `meta description` tanto quanto o corpo); a
  # # metade delas que nao toca a pagina que sobe ja saiu em 17/12. A proposta 3
  # # segue atras da parede do `*.gov.br`, sondada hoje: 403 de politica em 2 de 2
  # # enderecos com `rodametria.com.br` em 200 na mesma linha de comando, 21o
  # # veredito igual.
  # # (e) UMA MEDICAO QUE PODIA PARECER DEFEITO E NAO E. `/veiculos/moto-eletrica/`
  # # serve 3 cartoes contra 49 da patinete e 34 da bicicleta, e o piso da 30.2 e
  # # exatamente 3. Dos 60 anuncios colhidos em 17/12 na chave de degrau 1, 57 nao
  # # servem — e a regua esta CERTA em 57 de 57, conferida titulo a titulo: 16
  # # triciclo, 10 capacete, 7 fora da familia, 6 skate, 4 capa de chuva, 5 brinquedo
  # # infantil, 3 cabeca de outra familia, resto acessorio. A prateleira magra da
  # # maior cabeca do nicho e o mercado da Shopee nessa chave, nao um erro do
  # # instrumento — e o que a engorda sao os 5 links do Mercado Livre, gesto de 40
  # # dias. Esta medicao foi feita ANTES de concluir trava, justamente para nao
  # # declarar gesto o que podia ser defeito meu.
  # # PROXIMO PASSO DESBLOQUEADO: nenhum de construcao sem gesto. O que chega sozinho
  # # e, em ordem de data: a LEITURA SEMANAL DE 23/12, que diz se
  # # `/peso-maximo-patinete-eletrico/` parou de subir e com isso libera as propostas
  # # 1 e 2 da 12.1 — e ela e a unica coisa que destrava tela sem gesto nenhum; a
  # # RECOLETA de 24/12, pelo teto de 7 dias da cadencia; e a REMEDICAO DA `scooter
  # # eletrica` em 29/12, pre-registrada pela 30.9. Do lado dos gestos, a rotina
  # # *Pauta das ilhas* segue sendo a unica linha que destrava CONSTRUCAO sem
  # # depender de egresso, e hoje tem 101 dias. ESTA PASSADA ENTRA NA SERIE DA 34.1
  # # como a PRIMEIRA, e a proxima que fechar sem tela pela mesma causa e a segunda.
  # # O texto do bloco anterior, do fecho das 19h34Z de 18/12, segue abaixo pela 28.4:
  # # O DESPACHO NORMAL DOS DOIS HOSTS, FECHADO NOS TRES "PRONTO QUANDO" (18.4) — E A
  # # MEDICAO ACHOU A CLASSE MAIOR DO QUE ELA SE DESCREVIA. Revisao segue 237, porque
  # # `ferramentas/` nao e item do manifest e nao houve desembarque. ZERO BYTE DE TELA,
  # # e a causa vai ao lado pela 34.3: era despacho aberto desta ilha e pela 18.5
  # # verificacao vem antes de construcao — nao e trava humana nem fila vazia.
  # # (a) A CAUSA SE NOMEIA NO PROPRIO HTML QUE A ILHA SERVE: `<!--Generated by
  # # Endurance Page Cache-->` nos dois hosts, com `wp-content/endurance-page-cache/`
  # # em 403 (existe) contra 404 de `wp-content/cache/` (controle). E QUEM MANDA O
  # # `www` PARA O APEX E O PHP, nao o `.htaccess`: pagina interna vinha com o
  # # cabecalho `Link:` e `no-store` e respondia 301 no `www`; a home vinha com
  # # `max-age=7200`, `Accept-Ranges`, `Last-Modified` e SEM `Link:` — arquivo
  # # estatico servido pelo Apache ANTES do PHP. A regra casa por CAMINHO e nao por
  # # host (nao ha `%{HTTP_HOST}` nela), provado tres vezes: md5 identico nos dois
  # # hosts (fffea73f..., Content-Length 128244), `www/?v=<agora>` em 301 contra
  # # `www/` em 200 (query com `=` nao casa a regra), e `www/robots.txt` e
  # # `www/wp-sitemap.xml` em 301 por nao terem arquivo de cache.
  # # O ACHADO QUE MUDA O TAMANHO DO ITEM, e ele chegou pelo rastro do proprio
  # # portao: `/sobre/` respondeu 301 no `www` as 19h18:30Z e 200 as 19h21:5xZ, e o
  # # `Last-Modified` do arquivo e 19:21:51Z — O SEGUNDO EXATO DO GET QUE ESTA
  # # EXECUCAO FEZ NO APEX. O CACHE AQUECE POR VISITA, e a visita de qualquer um
  # # serve, o rastreador inclusive. Logo nao e "so a raiz": sao 12 de 12 URLs do
  # # sitemap em 200 no `www`. A frase do despacho era a fotografia de um minuto.
  # # (b) A DECISAO, COM NUMERO, e e a segunda saida que o proprio despacho oferecia:
  # # 200 com a canonica certa FICA. Das 12, 12 declaram canonica para o apex, 12 tem
  # # `og:url` e todos os `@id` do JSON-LD no apex, e ZERO nomeiam o `www` no corpo
  # # (grep -c, 0 em 12); o `www` nao esta em sitemap nenhum e nenhuma pagina liga
  # # para ele. E O 301 NAO E REPONIVEL DO REPOSITORIO: o PHP nao roda na requisicao
  # # que serve o cache, entao nenhuma linha de snippet alcanca essa resposta —
  # # restam `.htaccess` acima do bloco do cache e o nivel do cache no painel, os
  # # dois gesto fora desta nuvem. PELA 34.5 ISTO NAO FOI PARA A LISTA ALTA: pedir
  # # gesto por duplicata que a canonica consolida em 12 de 12 e o ruido que aquela
  # # secao existe para impedir. REABRE se a leitura semanal achar URL de `www`
  # # indexada no Search Console, ou se o portao da (c) reprovar. Ninguem tocou
  # # `.htaccess`, como o despacho mandava.
  # # (c) O `www` VIROU AFIRMACAO, no bloco `1-bis` de `conferir-no-ar.py`, com
  # # `veredito_do_host_alternativo()` — funcao PURA, como `veredito_do_botao`. Ele le
  # # as tres portas da 29.2 mais TODAS as URLs do sitemap servido (lista tirada do
  # # sitemap, nunca escrita a mao) e cobra: ou 301 para o MESMO caminho no apex, ou
  # # 200 com a canonica no apex e sem um byte que nomeie o `www`.
  # # E O MIOLO DO PORTAO E UMA LINHA QUE PARECE DETALHE: a leitura e SEM quebra de
  # # cache. `buscar()` poe `?v=<agora>` por padrao, e com a query o `www` responde
  # # 301 SEMPRE — portao que medisse o host alternativo com quebra de cache veria o
  # # desfecho certo todo dia e aprovaria um site duplicado sem nunca o ver. E a 29.1
  # # com outra roupa: o instrumento entrando pela porta que nao mostra o defeito.
  # # OS NUMEROS DESTA PASSADA: `conferir-no-ar.py` no ar 1.232 afirmacoes e 0 falha
  # # (eram 1.216 na ronda das 14h3xZ; as 16 novas sao a do sitemap mais os 15
  # # caminhos), com o registro novo imprimindo 13 de 15 caminhos em 200 no host
  # # alternativo — `/wp-json/` e as 12 paginas —, os outros dois em 301 para o apex.
  # # `--autoteste` 185 e 0 (eram 175), com NOVE mundos fabricados, tres deles
  # # desfechos que o ar NAO entrega hoje: 200 com a canonica apontando para o
  # # proprio `www`, 200 com HTML e sem canonica, e 200 com canonica certa e o `www`
  # # nomeado no corpo. Bancada 91 portoes e 0 falha. `DOMINIO_WWW` e DERIVADO de
  # # `DOMINIO` e nunca escrito de novo (20.7).
  # # O QUE NAO FOI MEDIDO, pela 20.8: o conteudo do `.htaccess` — o token nao esta no
  # # repositorio, a rota `/rotas` o exige, e o despacho proibia palpite ali; tudo o
  # # que esta escrito sobre a regra de reescrita e inferido DA RESPOSTA HTTP. E
  # # `/wp-json/` responde 200 no `www` por OUTRA causa, medida: REST nao faz
  # # canonicalizacao de host, e ele declara `X-Robots-Tag: noindex` com `url` e
  # # `home` no apex — nao e pagina e nao disputa indice.
  # # A PAREDE DO `*.gov.br`, REMEDIDA E NAO HERDADA: 403 de politica em 2 de 2
  # # enderecos as 19h2xZ, com `rodametria.com.br` em 200 na mesma linha de comando.
  # # 21o veredito igual. A `scooter eletrica` NAO foi remedida: a 30.9 pre-registrou
  # # `nao_antes_de: 2026-12-29`.
  # # PROXIMO PASSO DESBLOQUEADO: nao ha bloco de construcao sem gesto, e a fila foi
  # # relida NO DADO (34.2 item 2) varrendo os 40 arquivos de `dados/` por campo
  # # `publicar` — os `false` sao BANCO e nunca pagina, e os sete publicaveis ja estao
  # # no ar. O que existe de trabalho aberto e a LEITURA SEMANAL DE 23/12, que diz se
  # # `/peso-maximo-patinete-eletrico/` parou de subir e libera as propostas 1 e 2 da
  # # 12.1; e o despacho NORMAL do `sub_id_2` das TRES IRMAS, que e construcao fora do
  # # foco e espera pela 1.2. ESTA PASSADA NAO ENTRA NA SERIE DA 34.1: a causa de nao
  # # haver tela hoje foi despacho aberto e fechado, nao trava humana.
  # # O texto do bloco anterior, do fecho das 16h47Z de 18/12, segue abaixo pela 28.4:
  # # O DESPACHO **ALTA** DA RONDA DE HOJE, FECHADO INTEIRO (18.2) — E A MEDICAO DESMENTIU
  # # A CAUSA QUE ELE SUPUNHA ANTES DE UMA LINHA SER CONSERTADA. Revisao 236 -> 237,
  # # aplicada as 16:40:42Z, log lido linha por linha: 9 linhas de item e 9 `ok`, logo
  # # ZERO item sem `ok` (20.4/20.10); `/status` 237 = manifest 237; `conferir-no-ar.py`
  # # APROVADO depois da revisao. BANCADA 91 portoes; as DUAS falhas que apareceram
  # # tinham a MESMA causa (manifest sem espelhar o banco) e sumiram com
  # # `atualizar-manifest.py`. **SEM BYTE DE TELA NOVO**, e a causa vai ao lado pela 34.3:
  # # despacho ALTA fura a fila por desenho (18.5).
  # # O QUE O DESPACHO PEDIA: que o coletor "preservasse os campos `vida_` do registro de
  # # mesmo `item_id` ao recoletar". ELE JA PRESERVAVA, desde 10/12, E PRESERVOU. Os tres
  # # vereditos de 17/12 sumiram por outra porta: os anuncios 22994639601, 40580407306 e
  # # 58259744161 NAO ESTAVAM no bloco novo para receber nada — a chave deixou de os
  # # devolver (15 saidas e 15 entradas na patinete, 6 e 6 na bicicleta). Contado em
  # # 255e683 (39 vereditos) contra 658b0d6 (36), registro a registro, com o clone
  # # aprofundado por `--shallow-since` porque a 1.1 proibe contar historia em clone raso.
  # # E CARREGAR O VEREDITO SERIA ERRADO: anuncio que a chave nao devolve nao e servido
  # # por pagina nenhuma. O DEFEITO ERA O SILENCIO — `--pendentes` conta a FILA, e fila
  # # que cresce porque o banco cresceu e fila que cresce porque um veredito foi APAGADO
  # # eram a mesma linha (20.8 por omissao), sobre a janela mais cara desta ilha.
  # # AS PECAS: `vereditos_que_sumiram()` rodando DEPOIS da quarentena (as duas portas de
  # # saida custam a mesma leitura paga); o campo `vereditos_perdidos_na_recoleta` por
  # # bloco, com `em`, `quantos` e a LISTA (numero diz quantos e nunca quem); as linhas
  # # `VEREDITO PERDIDO NA RECOLETA` no stdout; o campo SEMEADO por arqueologia para a
  # # recoleta de 17/12 (1 bicicleta, 0 moto, 2 patinete — bate com os tres nomeados);
  # # `idade_dos_vereditos()` e `perdas_da_ultima_recoleta()` na fila; e o portao
  # # `teste-vida-na-recoleta.py` — 19 afirmacoes, 0 falha, quatro mundos fabricados e
  # # TRES mutacoes mordidas (vida sem atravessar, perda nao contada, `quantos` como
  # # constante). Ausencia do campo e NAO SABIDO e `quantos: 0` e medicao.
  # # A CONTA NOVA JA RESPONDEU A PERGUNTA DA RONDA, E A RESPOSTA E DURA: 36 de 36
  # # vereditos sao MAIS VELHOS que a coleta do proprio anuncio — NENHUM dos 36 responde
  # # ao banco de hoje. A leitura mais velha que ainda conta e de 2026-12-09.
  # # O ITEM 1(c) FECHOU POR MEDICAO E NAO PELA PAREDE: os tres `item_id` nao existem mais
  # # no banco, e gravar veredito neles exigiria inventar registro de anuncio que a chave
  # # nao devolve. Se ela os devolver, eles voltam a fila como `nunca lido`.
  # # O ITEM 3 NAO FOI TOCADO e isso nao e esquecimento: ele depende de ficha com `R$`, e
  # # a ronda de hoje abriu quatro sem nenhuma.
  # # O ACHADO QUE NAO ESTAVA EM DESPACHO NENHUM: `www.rodametria.com.br/` voltou 200 nas
  # # tres passadas da 20.2, onde as 13h16Z media 301. Mesmo arquivo nos dois hosts,
  # # canonica das duas no apex, e SO a raiz. Cache estatico casado por caminho e nao por
  # # host — sem conserto de casca, porque PHP nao roda para arquivo que o Apache serve.
  # # Aberto como NORMAL em dados/despachos.md.
  # # PROXIMO PASSO DESBLOQUEADO — a fila de construcao DESTA ilha segue VAZIA, relida no
  # # dado (34.2 item 2). As propostas 1 e 2 da leitura de 16/12 seguem FECHADAS PELA 12.1
  # # ate a leitura de 23/12 dizer se /peso-maximo-patinete-eletrico/ parou de subir; a 3
  # # segue atras do `*.gov.br`. O trabalho sem gesto que existe e o despacho NORMAL do
  # # `www` acima; o das irmas (341 links sem `sub_id_2`) espera construcao delas (1.2).
  # # O texto anterior, do fecho das 13h52Z de 18/12, segue abaixo pela 28.4:
  # # TODO LINK DE COMPRA QUE UMA **FERRAMENTA** DESTA ILHA SERVE PASSOU A CARREGAR O
  # # `sub_id_2` DELA (secao 7). Revisao 233 -> 236, aplicada as 13h41Z, log lido
  # # linha por linha: 11 linhas de item e 11 `ok`, logo ZERO item sem `ok` (20.10);
  # # `/casca` serve f1 1.14.0 e f3 1.13.0 (20.7). BANCADA 100 portoes, 0 falha; ar
  # # APROVADO; pixel da 32.5 REMEDIDO no navegador porque dois snippets mudaram:
  # # 12 de 12, pior compra 1367 de 1400. SEXTA EXECUCAO SEGUIDA COM BYTE DE TELA.
  # # A MEDICAO QUE PAGOU TUDO NAO E DO CAMPO, E DO 301: os sub-ids da Shopee viajam
  # # no `utm_content` do redirecionamento, em cinco casas. Abrindo as 12 paginas e
  # # resolvendo cada `s.shopee.com.br/...` servido, o piso do patinete e a ficha do
  # # honeywhale voltavam `rodametria----` — casa da ferramenta VAZIA — enquanto o
  # # cartao da pagina de produto voltava `rodametria-patineteeletrico---`.
  # # E O SEGUNDO DEFEITO UM ROTULO NAO CONSERTA: `5VWwu572a8` era O MESMO LINK em
  # # TRES telas — home (F1), F3 e /veiculos/patinete-eletrico/. Preencher a casa com
  # # um valor so deixaria as tres indistinguiveis. A saida e UM LINK POR SUPERFICIE.
  # # O QUE ISTO FECHA e o item aberto no PROMPT.md desde 10/12 ("UM REGISTRO, TRES
  # # FERRAMENTAS, UM CAMPO"), na OPCAO (a) — e a medicao o achou MAIOR do que ele se
  # # descrevia: nao era um registro, eram as tres ferramentas, 10 links em 6 paginas.
  # # DEZ LINKS GERADOS E OS DEZ CONFERIDOS NO 301: f1 em tres prateleiras, f3 em uma,
  # # f2 em tres campos de ficha, e as TRES bases das paginas de produto, que tambem
  # # nao tinham sub-id e agora carregam o codigo da consulta. Nenhum e igual ao que
  # # substituiu — dois sub-ids nunca devolvem o mesmo encurtamento, e o portao cobra
  # # essa desigualdade como prova de geracao e nao de copia (25.8).
  # # AS PECAS: `regras/superficies.py` (vocabulario, mapa de prateleira por
  # # ferramenta como SEGUNDA escrita da decisao, e o resolvedor que nunca cai para o
  # # base em silencio); `piso_da_busca.por_superficie` no banco de ofertas, escrito
  # # pelo dono do piso, que JA atravessa a recoleta; `aplicar-sub-id-de-superficie.py`,
  # # que reencurta o destino ja guardado sem refazer casamento nem tocar preco ou
  # # foto; e a TERCEIRA METADE da condicao de reaproveitamento de link — link com a
  # # casa vazia nao e reaproveitavel, porque e ele o defeito.
  # # O PORTAO `teste-sub-id-da-superficie.py`: 55 afirmacoes. Ele alimenta as TRES
  # # escritas da mesma decisao com o MESMO piso fabricado em 7 mundos, cruza o mapa
  # # com quem toma a decisao, e varre os 97 encurtamentos do repositorio cobrando que
  # # nenhum apareca com dois sub-ids nem sem nenhum. MORDE EM TRES MUTACOES: queda
  # # silenciosa para o base (17 falhas), a colisao de 18/12 restaurada (3 falhas, mais
  # # 3 no conferir do coletor e 2 no portao em PHP) e o sub_id_2 de volta a None na F2.
  # # O PORTAO EM PHP DO PISO EXIGIA O DEFEITO: ele comparava o piso da F1 e da F3 com
  # # o link BASE, ou seja cobrava que as tres telas servissem o mesmo link. Estava
  # # VERDE sobre o defeito porque media a igualdade errada.
  # # 12.1 — O QUE ESTA PASSADA FEZ NA PAGINA QUE SOBE, relido no ar DEPOIS do
  # # desembarque: titulo, meta, H1, primeiro paragrafo e canonica de
  # # /peso-maximo-patinete-eletrico/ INTOCADOS. O unico byte dela que muda e o `href`
  # # do seu unico <a rel="sponsored">, mais o `dateModified` (2026-12-10 ->
  # # 2026-12-18). `href` de link patrocinado e sinal que o Google e instruido a
  # # ignorar; o que a 12.1 protege nao foi tocado.
  # # O QUE NAO FOI FEITO: a `scooter eletrica` NAO foi remedida — a 30.9 pre-registrou
  # # `nao_antes_de: 2026-12-29`, e encurtar porque "falta so um anuncio" e o palpite
  # # que ela nasceu para proibir. A parede do `*.gov.br` foi REMEDIDA as 13h5xZ: 403
  # # de politica em 2 de 2, com o dominio da ilha em 200 na mesma linha de comando,
  # # 20o veredito igual, e pela 34.5 nao abre despacho novo.
  # # PROXIMO PASSO DESBLOQUEADO — a fila de construcao DESTA ilha segue VAZIA, relida
  # # no dado (34.2 item 2). O trabalho que nasceu e DAS IRMAS: 341 de 677 links de
  # # afiliado delas estao sem `sub_id_2` (clubedomosaico 211, robometria 99,
  # # aquametria 31), contados nos bancos e com a regua de medicao pelo 301 escrita —
  # # despacho NORMAL em dados/despachos.md. Elas estao FORA DO FOCO (1.2), entao
  # # aquilo espera construcao delas e nao fura nada. Quem abre trabalho novo nesta
  # # ilha e a leitura semanal de 23/12: as propostas 1 e 2 estao fechadas pela 12.1
  # # ate ela dizer se a pagina parou de subir.
  # # O texto anterior, do fecho das 10h55Z de 18/12, segue abaixo pela 28.4:
  # # A DATA DO CODIGO DE UMA PAGINA PASSOU A SAIR DA **FATIA** DO SNIPPET QUE A
  # # DESENHA, E NAO DO ARQUIVO INTEIRO — e CINCO paginas voltaram a publicar no ar a
  # # data que elas TEM. Revisao 229 -> 233, aplicada as 10h45Z, log lido linha por
  # # linha: 10 linhas de item e 10 `ok`, logo ZERO item sem `ok` (20.10); `/casca`
  # # serve 1.45.3 (20.7). BANCADA 88 portoes, 0 falha; ar APROVADO; pixel da 32.5
  # # REMEDIDO no navegador porque a casca mudou: 12 de 12, pior compra 1367 de 1400.
  # # QUINTA EXECUCAO SEGUIDA COM BYTE DE TELA.
  # # O QUE MUDOU NO AR: /sobre/, /contato/, /privacidade/ e /divulgacao-de-afiliados/
  # # de 2026-12-17 para 2026-12-08, e /peso-maximo-patinete-eletrico/ para
  # # 2026-12-10. As cinco lidas COM e SEM quebra de cache, que e a copia que o Google
  # # le (20.14).
  # # O DESPACHO QUE ISTO FECHA e o NORMAL de 17/12: uma mudanca inteiramente da home
  # # moveu a data de 7 das 12 paginas, e em SEIS delas o unico byte alterado foi o
  # # `dateModified` que diz isso. A ESCOLHA FOI A (a), grao fino, e a causa esta
  # # escrita no cabecalho de `ferramentas/gerar-datas-de-codigo.py` como o "pronto
  # # quando" mandava: a (b) faria o sinal degenerar para uma CONSTANTE, porque a
  # # casca muda quase toda execucao, numa ilha cujo produto E o frescor do preco.
  # # A MEDICAO QUE PAGOU TUDO, feita ANTES de qualquer edicao, com o clone
  # # aprofundado ate 15/11 por `git fetch --shallow-since` (a 1.1 proibe contar
  # # historia em clone raso — eram 2 commits da casca na janela, viraram 30):
  # # recortando os TRES trechos que so a home usa, o codigo que sobra e IDENTICO byte
  # # a byte entre 08/12 (4594f891) e 17/12 (b81f2cc) — b5db1b6b17daed55 nas duas.
  # # AS PECAS: `regras/fatias_de_codigo.py` (modulo, nao portao — a bancada o
  # # DENUNCIOU em ferramentas/ no minuto em que nasceu, igual ao f2-referencia.py de
  # # 29/10); `partes` por snippet no manifest, com `codigo_sha256` e `mudou_em` de
  # # cada parte SEMEADOS pela arqueologia e nunca digitados (casca: compartilhado
  # # 2026-12-08, fatia `inicio` 2026-12-17); o gerador compondo o MAXIMO entre o
  # # compartilhado e a fatia DAQUELA pagina, com o campo `grao` dizendo de onde veio;
  # # e DOIS portoes — `teste-fatias-de-codigo.py` (32 afirmacoes, 0 falha, MORDE em
  # # tres mutacoes) e o mundo de 17/12 fabricado no `teste-datas-de-codigo.py`, que
  # # imprime os dois lados: A FORMA VELHA MOVE 3 DE 3 PAGINAS, A NOVA MOVE 1 DE 3.
  # # TRES DECISOES QUE A MEDICAO TOMOU NO LUGAR DO PALPITE: (1) COMENTARIO NAO DATA
  # # PAGINA — a marca da fatia E comentario, entao se comentario datasse, marcar ja
  # # publicaria frescor falso, o proprio defeito na primeira linha do conserto;
  # # (2) A VERSAO TAMBEM NAO, medido no ar em tres URLs (ela nao aparece no HTML de
  # # pagina nenhuma, so em /casca) — se contasse, todo desembarque dataria toda
  # # pagina pelo gesto de subir a versao e a (a) viraria a (b) pela porta dos fundos;
  # # (3) A ANCORA DA ARQUEOLOGIA TEM TRES DESFECHOS — ausente e "a fatia nao existia
  # # nesta versao", AMBIGUA e `nao sabido`, unica e medicao. A primeira escrita tinha
  # # dois e datou tudo em 17/12: o portao do grao fino teria nascido concordando com
  # # o grao velho.
  # # A SEXTA PAGINA NAO FOI CORRIGIDA PORQUE NAO HAVIA O QUE CORRIGIR NELA:
  # # /autonomia-patinete-eletrico/ segue em 2026-12-17 com o codigo dela em
  # # 2026-12-08, porque quem vence ali e o BANCO da F2, recoletado em 17/12 as
  # # 13h16Z — e aquela pagina IMPRIME PRECO, ao contrario da home. E dado, nao
  # # codigo.
  # # 12.1 — O QUE ESTA PASSADA FEZ NA PAGINA QUE SOBE: corpo, titulo e meta de
  # # /peso-maximo-patinete-eletrico/ NAO foram tocados. So o `dateModified` voltou
  # # para 2026-12-10, que e a data verdadeira do codigo dela — o despacho de 17/12
  # # registrava que essa data tinha sido movida "sem querer, por tabela", e esta
  # # passada desfez a tabela.
  # # PROXIMO PASSO DESBLOQUEADO — A FILA DE TRABALHO SEM GESTO ESTA VAZIA OUTRA VEZ,
  # # relida no dado (34.2 item 2). As propostas 1 e 2 da leitura de 16/12 seguem
  # # FECHADAS PELA 12.1 ate a leitura de 23/12 dizer se a pagina parou de subir; a
  # # proposta 3 (`ncm scooter eletrica` -> /para-lojas/) segue atras do `*.gov.br`,
  # # sondado as 10h53Z desta passada — 403 de politica em 2 de 2 enderecos, com o
  # # dominio da ilha em 200 na mesma passada, 19o veredito igual —, e pela 34.5 ele
  # # NAO abre despacho novo: e a linha mais velha da lista ALTA unica.
---

# Estado da ilha RODAMETRIA

Espelho legível do estado do projeto, pela seção 2 do `ARQUIPELAGO.md`. **Nunca
guarde credencial aqui** — nem o token do Sync, que se lê logado.

*(Esta metade do arquivo NASCEU EM 12/11/2026, e a ilha é de 27/10: o cabeçalho
não tinha `---` de fecho e o arquivo acabava dentro do `bloco_atual`. As cinco
irmãs e o `ilhas/_modelo/ESTADO.md` sempre tiveram as duas metades.)*

## Infraestrutura
- Domínio: `rodametria.com.br` — registrado e pago pelo Raphael em 27/10/2026.
- Hospedagem: domínio adicional no mesmo plano da HostGator (Plano M, br604).
- WordPress: instalado. **Rodametria Sync** no ar, `versao_sync` 1.1.5.
- Status público: `/wp-json/rodametria/v1/status` (revisão e log das aplicações).
- Rota de diagnóstico e reparo da porta de entrada (29.3): `/wp-json/rodametria/v1/rotas`,
  com `&reparar=1`. **Exige o token do Sync, que não está no repositório.**
- A porta se repõe sozinha desde 12/11/2026 (casca 1.26.0, a exceção da 29.4),
  e ela **disparou de verdade** às 16:25Z do mesmo dia, com o `.htaccess` da raiz
  em ZERO byte.
- Search Console: `sc-domain:rodametria.com.br`, sitemap `/wp-sitemap.xml`
  **Processado**, enviado pela leitura semanal de 04/11.

## O que já foi entregue
Uma linha por marco; o detalhe fica no `REGISTRO.md`, que é append-only.
- **29/10/2026** — a ilha vai ao ar: casca e F2 desembarcadas.
- **06/11/2026** — as três ferramentas no ar (F1 na home, F2 e F3).
- **30/10 a 03/11** — as páginas de produto `/veiculos/` e as duas filhas.
- **30/10/2026** — as quatro páginas institucionais (bloco 5d).
- **11/11/2026** — as primeiras 8 impressões da vida da ilha no Search Console.
- **12/11/2026** — a camada da máquina: `Offer` datada nas 21 fichas da vitrine,
  e o `ItemList` da F2, com oferta só onde o preço e a saída são da mesma loja.

## O que está travando
Nada que trave a **ilha** — o campo `bloqueada_por` segue `null` de propósito,
pela seção 2 (ele é para dependência humana que trava a ILHA). O que falta trava
a **fábrica**, e isso se escreve no despacho, que é o canal da 12.2:
- **A SERP brasileira não se lê desta nuvem** (30.8): o veredito que autoriza
  gastar rastreamento em página nova de produto é do Chrome do Raphael.
- **O Mercado Livre exige gesto humano** (reCAPTCHA no gerador, seções 7 e 25.6):
  a etiqueta `rodametriamotoeletrica` e os 5 links da consulta de 823 mil
  buscas/mês estão em `dados/links-afiliado-pendentes.md`, esperando o Raphael.
- **O chamado na HostGator** sobre o `.htaccess` apagado continua aberto em
  `dados/despachos.md` — é lá, e só lá, que a causa da seção 29 se resolve.
- **A fonte oficial da F1 não passa pelo egresso desta nuvem**, remedido em
  13/11/2026 às 13h3xZ pela 20.3: `gov.br`, `in.gov.br`, `planalto.gov.br`,
  `gov.br/transportes` e `lex.com.br` respondem **000** os cinco — nem 403, o
  que quer dizer que não estão na lista de domínios permitidos do ambiente. A F1
  segue no ar sem veredito de **CNH**, dizendo com frase própria o que falta.
  Despacho ALTA de 28/10 em `dados/despachos.md`, e ele é do Raphael: quem
  acrescenta domínio à lista é quem abre o ambiente (20.1).
  *(ESTA ORAÇÃO ESTAVA ERRADA DUAS VEZES E FOI CORRIGIDA EM 25/11/2026: ela
  dizia "os dois limiares legais seguem `pendente` em `dados/constantes.json`".
  Nenhum limiar legal da resolução está `pendente` — a constante
  `limiares-categoria-contran-996-2023` está `publicavel` desde 06/11/2026 —, e
  as duas constantes que de fato seguem `pendente` **não são limiares legais**:
  `exigencia-de-habilitacao-por-categoria-ctb` é do Código de Trânsito, não da
  996/2023, e `consumo-absoluto-wh-por-km-patinete` é da F2 e não tem nada de
  legal. O que a parede do `gov.br` ainda trava, de verdade, é a habilitação e
  a camada municipal — nunca mais o limiar. Achada na mesma varredura que achou
  a frase morta em quatro arquivos desta ilha.)*

## A série da cura da porta só existe aqui, e isso foi medido
A linha `cura da porta:` que o `/status` serve vive numa janela de **15
linhas** que rola a cada desembarque. ~~A única cura que já disparou escreveu
**uma** linha, às 16:25Z de 12/11/2026, e em **21 horas** ela já não estava no
log — medido em 13/11/2026.~~

**PENTE FINO, 28/12/2026 — "A ÚNICA CURA QUE JÁ DISPAROU" É AFIRMAÇÃO UNIVERSAL EM TEMPO PRESENTE, E O
CABEÇALHO DESTE MESMO ARQUIVO A DESMENTE.** Os quatro campos do contador trazem `episodios_vistos` **17** e
`reposicoes_da_cura` **12** (linhas 1028 e 2613 deste arquivo, e `REGISTRO.md:19`), e `dados/consertos.md` tem
**13** linhas de cura da porta. A data *"medido em 13/11/2026"* data a medição das 21 horas, **não** a
universalidade da oração — e por isso ela não é errata deste ponto. **O que a frase ainda acerta, e é o motivo de
a seção existir:** a janela de 15 linhas do `/status` rola a cada desembarque, então a série só existe aqui. O
texto original fica de pé pela 28.4. A cópia foi feita a tempo e está em
`dados/consertos.md`, com o antes e o depois em bytes, que é o que sustenta o
chamado na HostGator (29.4 e 29.5). **Quem ler uma cura no ar copia a linha na
mesma passada: o ar esquece** (a regra é a 20.13).
