# Série de posição por consulta — Rodametria

Uma linha por leitura semanal, por consulta ou por página. **Nunca sobrescrever linha antiga**: a série só vale porque cresce. Fonte: Search Console, propriedade `sc-domain:rodametria.com.br`. Regra e bandas na seção 12.1 do `ARQUIPELAGO.md`. **Posição é média, não é um lugar** — sempre com uma casa decimal.

## Leitura semanal de 2026-11-04 — janela 27/10→02/11 (7 dias)

**AINDA SEM DADO, e isto não é fracasso.** A propriedade existe e responde; a janela devolveu **0 impressão e 0 clique**, e a dimensão `page` não devolveu página nenhuma. A ilha subiu em 30/10 e o sitemap só foi enviado em 04/11 — **não há posição a medir porque a ilha ainda não entrou na disputa**. A série começa a valer na primeira leitura que trouxer impressão. Não escrever bloco de CTR, de título ou de malha em cima deste zero: ele é de indexação, nunca de ranqueamento (12.1).

---

## Leitura semanal de 2026-11-11 — janela 03→09/11 (7 dias), medida no navegador do Raphael

**A PRIMEIRA LINHA DE VERDADE DESTA SÉRIE.** Em 04/11 a resposta honesta era "ainda sem dado"; hoje existe dado, e ele é pouco e é claro.

| consulta | página | posição hoje | impressões | cliques | banda |
|---|---|---|---|---|---|
| mobilidade elétrica | (não atribuída na aba de consultas) | — | 4 | 0 | — |
| electric scooter vehicle price | (não atribuída) | — | 2 | 0 | — |
| mobilidade elatrica | (não atribuída) | — | 1 | 0 | — |

| página | posição 7d | impressões 7d | cliques 7d | banda |
|---|---|---|---|---|
| /veiculos/ | 59,0 | 8 | 0 | 21+ |

### O que esta leitura decide

- **AS TRÊS CONSULTAS NOMEADAS SÃO DE ASSINATURA, NÃO DE COMPRA.** `mobilidade elétrica` é literalmente o que a assinatura da marca diz (`MOBILIDADE ELÉTRICA`, `PROMPT.md`, Identidade), `mobilidade elatrica` é a mesma com erro de digitação, e `electric scooter vehicle price` é estrangeira. **Nenhuma das seis cabeças de compra do nicho gerou uma impressão sequer.** Isto não é problema de ranqueamento: pela 12.1, consulta sem impressão volta para a seção 14, e a 12.1 é literal — "não mexa no texto de uma página que o Google ainda não viu".
- **AS 8 IMPRESSÕES FORAM TODAS PARA `/veiculos/`, A MÃE DE CATEGORIA — E ZERO PARA AS DUAS PÁGINAS QUE TÊM BOTÃO DE COMPRA** (`/veiculos/patinete-eletrico/` e `/veiculos/bicicleta-eletrica/`). Metade da explicação está medida: **`/veiculos/bicicleta-eletrica/` NÃO ESTÁ NO ÍNDICE** (ver o despacho). A outra metade, a do patinete, é idade: ela está no índice e ainda não recebeu impressão, e três semanas é cedo.
- **POSIÇÃO 59,0 É UM NÚMERO HONESTO E NÃO É SINAL.** A 12.1 manda anotar com uma casa decimal e nunca tratar média como lugar; a 21.1 manda não ler zero (ou quase zero) como informação abaixo do piso. A ilha tem 10 URLs de 40.
- **A BANDA 11-20 DESTA ILHA NÃO EXISTE AINDA**, e a série só começa a valer quando houver duas semanas comparáveis (12.1). A próxima leitura é a primeira que pode comparar.
- Não abri a SERP nesta leitura: **não verifiquei**. A 30.8 continua inteira.

---

### ERRATA E COMPLEMENTO DA LEITURA DE 2026-11-11 — e um DEFEITO do instrumento, que vale para duas ilhas

**ERRATA.** O bloco acima diz que a leitura pela nuvem falhou nos dois disparos. **É falso.** O commit `2169969db46983d48e6b669b59cd473a12c73fb5` gravou `dados/search-console-2026-11-11.md` às 19h51Z; o `raw.githubusercontent.com` serviu 404 em cache por mais de 20 minutos mesmo com `?v=`. **Lição de método, irmã da 20.5: cache de CDN também serve 404, e 404 em cache é indistinguível de arquivo que não existe — confira pelo `MAOS-LOG.md` antes de concluir que um disparo não gravou.**

**O QUE SÓ A NUVEM TEM: a consulta ATRIBUÍDA À PÁGINA, com a posição de cada uma.**

| consulta | página | posição hoje | impressões | cliques | banda |
|---|---|---|---|---|---|
| electric scooter vehicle price | /veiculos/ | 40,5 | 2 | 0 | 21+ |
| mobilidade elatrica | /veiculos/ | 50,0 | 1 | 0 | 21+ |
| mobilidade elétrica | /veiculos/ | 68,8 | 4 | 0 | 21+ |

**As três caem na MESMA página, `/veiculos/`, e as três estão na banda 21+.** A consulta de marca da ilha (`mobilidade elétrica`) é a de pior posição das três, em 68,8. Isso confirma, com a atribuição na mão, o que o bloco acima concluiu sem ela: **a ilha ainda não disputa nada de compra, e pela 12.1 o caminho é a seção 14, não o texto das páginas.**

**DEFEITO DO INSTRUMENTO, e ele é novo: `ferramentas/search-console.py` busca o sitemap em `https://<ilha>.com.br/sitemap.xml`, e as ilhas servem `wp-sitemap.xml`.** Nesta ilha a linha de indexação saiu `| 2026-11-11 | n/d | n/d | n/d | 8 | 0 |` com o erro gravado: `ProxyError … Tunnel connection failed: 403 Forbidden` em `https://rodametria.com.br/sitemap.xml`. **E há uma segunda metade nesse mesmo erro: o egresso do ambiente das MÃOS continua recusando `rodametria.com.br`, enquanto o egresso do ambiente da Sentinela JÁ o alcança** — as três portas da 29.2 desta ilha foram medidas em 200 da nuvem da Sentinela em 11/11 20h0xZ, na mesma hora em que as MÃOS tomavam 403. **São dois ambientes com listas de domínio diferentes, e isso nunca tinha sido separado por escrito.** O número bom desta linha (10 URLs, 9 indexadas, 90%) veio do navegador, não da nuvem.

## Leitura semanal de 2026-11-18 — janela 10→16/11 (7 dias), Chrome do Raphael; a nuvem bateu exatamente

**2 impressões, 0 clique, CTR 0%, posição média 16,0** — era 8/0 e **59,0** em 11/11. **Impressão −75% e posição 43 casas melhor.** A ilha trocou volume por proximidade, e isso é progresso, não regressão: 59,0 é página 6, 16,0 é a borda da página dois.

**Consulta: `Nenhum dado` — 100% anonimizada.** As três consultas de assinatura nomeadas em 11/11 (`mobilidade elétrica`, `electric scooter vehicle price`, `mobilidade elatrica`) não voltaram. Nenhuma linha de consulta entra na tabela desta semana.

| página | posição hoje | posição semana passada | impressões | cliques | banda |
|---|---|---|---|---|---|
| /veiculos/bicicleta-eletrica/ | 11,0 | fora do índice (404) | 1 | 0 | 11-20 |
| /veiculos/ | 21,0 | 59,0 (as 8 impressões eram todas dela) | 1 | 0 | 21+ |

### O que esta leitura decide

- **O ACHADO DE ALTA DE 11/11 ESTÁ FECHADO POR MEDIÇÃO, E A ALAVANCA DA 14.7 PAGOU EM SETE DIAS.** `/veiculos/bicicleta-eletrica/` estava fora do índice como "Não encontrado (404)" sobre uma página que responde 200; a indexação foi solicitada em 11/11; hoje a página **tem impressão e posição 11,0**, e o balde "Não encontrado (404)" da propriedade caiu de 9 para 8. Quem pediu foi a leitura de 11/11, quem aprova é esta (trava 2 da seção 12). **E ela entrou direto na banda do dinheiro, com uma das duas únicas páginas de produto da ilha.**
- **A MÃE DE CATEGORIA SUBIU 38 CASAS SEM NINGUÉM A TOCAR:** `/veiculos/` de 59,0 para 21,0.
- **A PROPOSTA 3 DE 11/11 ("não tocar `patinete elétrico` e medir em 18/11") ESTÁ MEDIDA E A RESPOSTA É AUSÊNCIA DE DADO:** `/veiculos/patinete-eletrico/` **não tomou impressão nenhuma** nesta janela. Sem impressão não há banda (12.1), e a proibição de trabalhar texto de página que o Google ainda não viu continua valendo.
- **A PÁGINA NOVA `/veiculos/moto-eletrica/` (16/11) NÃO TOMOU IMPRESSÃO**, o que é esperado em dois dias. O problema dela não é posição, é **saída de compra**: ver o despacho desta data.
- Rampa: **MANTÉM O RITMO NORMAL** — `piso: abaixo` (11 de 40) e pela 21.1 impressão baixa não trava, adia nem reduz leva nenhuma. 2 das 3 levas da semana continuam livres (21.4).
- **Defeito do instrumento, segunda leitura seguida:** `ferramentas/search-console.py` lê `/sitemap.xml` (404/ProxyError) e a ilha serve `/wp-sitemap.xml`; o egresso do ambiente das MÃOS não alcança `rodametria.com.br`. A indexação desta ilha é a única do arquipélago que não foi medida URL a URL.

## Leitura semanal de 2026-11-25 — janela 17→23/11 (7 dias), nuvem e tela bateram exatamente

**1 impressão, 0 clique, posição média 11,0** — era 2/0 em 16,0 em 18/11 e 8/0 em 59,0 em 11/11. Consulta 100% anonimizada pela terceira leitura.

| página | posição hoje | posição semana passada | impressões | cliques | banda |
|---|---|---|---|---|---|
| /veiculos/bicicleta-eletrica/ | 11,0 | 11,0 | 1 | 0 | 11-20 |
| /veiculos/ | sem impressão | 21,0 | 0 | 0 | sem impressão |
| /veiculos/patinete-eletrico/ | sem impressão | sem impressão | 0 | 0 | sem impressão |
| /veiculos/moto-eletrica/ | sem impressão | sem impressão | 0 | 0 | sem impressão |

### O que esta leitura decide

- **O NÚMERO QUE DECIDE A SEMANA NÃO É A POSIÇÃO, É O TAMANHO DA DISPUTA: a ilha em foco TOTAL e ABSOLUTO desde 27/10 soma 11 impressões em quatro semanas** (8 → 2 → 1), enquanto a clubedomosaico, **fora do foco desde 14/10**, fez 285 numa só e dobrou de tamanho. Isso não é veredito sobre o nicho e não é bloco para a Fundação — é dado para a decisão de foco do Raphael, e a leitura só o registra.
- **E A CAUSA MEDIDA NÃO É RANQUEAMENTO: a ilha não publicou uma URL desde 16/11.** O sitemap está Processado com 11 páginas e a última leitura do Google é de 16/11 (nove dias); o `REGISTRO.md` conta ZERO URL nascida em 23, 24 e 25/11, com as três levas do teto da 21.4 inteiras.
- **ZERO PROPOSTA DE ACELERAÇÃO, de propósito:** a única linha é banda 11-20 com **1 impressão e nenhuma consulta nomeada**, e proposta sem consulta nomeada é opinião (12.1). `/veiculos/moto-eletrica/` (823 mil buscas/mês) e `/veiculos/patinete-eletrico/` seguem **sem impressão nenhuma**, e pela 12.1 é proibido trabalhar texto de página que o Google ainda não viu.
- `/veiculos/bicicleta-eletrica/` ficou **parada em 11,0** por sete dias. Não subiu e não caiu: não há o que aprovar nem o que consertar.
- Rampa: **MANTÉM O RITMO NORMAL** — `piso: abaixo` (11 de 40) e pela 21.1 impressão baixa não trava leva nenhuma.

---

## Leitura semanal de 2026-12-02 — janela 24→30/11 (7 dias), medida no Chrome do Raphael porque a nuvem falhou nos dois disparos

**SEM IMPRESSÃO NENHUMA NA ILHA INTEIRA, E PELA 12.1 ISTO NÃO É RANQUEAMENTO.** Zero impressão e zero clique nas 11 URLs. A banda é "sem impressão": a página não entrou na disputa, e a 12.1 é explícita — **não se mexe no texto de uma página que o Google ainda não viu.** Nenhuma linha de posição a registrar, nenhuma proposta de aceleração possível, e isso não é falta de trabalho: é a resposta honesta.

| página | posição hoje | posição semana passada | impressões | cliques | banda |
|---|---|---|---|---|---|
| /veiculos/bicicleta-eletrica/ | sem impressão | 11,0 | 0 | 0 | sem impressão |
| /veiculos/ | sem impressão | sem impressão | 0 | 0 | sem impressão |
| /veiculos/patinete-eletrico/ | sem impressão | sem impressão | 0 | 0 | sem impressão |
| /veiculos/moto-eletrica/ | sem impressão | sem impressão | 0 | 0 | sem impressão |
| as outras 7 URLs do sitemap | sem impressão | sem impressão | 0 | 0 | sem impressão |

- **A LINHA QUE ESTAVA NA BANDA DO DINHEIRO SAIU DELA PARA BAIXO, NÃO PARA CIMA:** `/veiculos/bicicleta-eletrica/` esteve em **11,0 por duas leituras seguidas** (18/11 e 25/11) e hoje não tomou impressão nenhuma. Pela 12.1 isso volta a ser assunto de indexação, não de conteúdo — e **continua proibido mexer no texto dela**.
- **A SÉRIE DE QUATRO SEMANAS DA ILHA EM FOCO TOTAL: 8 → 2 → 1 → 0 impressões.** Nenhuma URL nasceu desde 16/11. A causa não é ranqueamento e não é a rampa: a ilha está travada por gesto humano pela seção 34, e a conta da 31.1 nas dez últimas execuções é **3 em 10** contra o piso de 7 em 10, com **7 das 10 fechadas em "travada por gesto humano"** pela 34.2. Pela **34.3**, essa proporção carrega a causa e portanto **não** abre item de prioridade alta contra a Fundação: é leitura sobre a fábrica.
- **O QUE FOI RECONFERIDO NO AR E FECHOU, pela 19.4(c) e por uma passada que não é a que consertou:** o item 1 do despacho da ronda técnica de hoje. O teto publicado de **R$ 3.600,00 não existe mais** em `/veiculos/bicicleta-eletrica/` — zero ocorrência de "3.600" no HTML servido —, e a página serve hoje **de R$ 2.239,99 até R$ 2.499,99, mediana R$ 2.299,99**, com `colhido_em: 2026-12-02` no `dados/vitrine-de-produto.json` e `/status` na revisão **154** (desembarque de hoje às 19h39:46Z). A divergência de −30,9% que a ronda achou às 14h5xZ estava fora do ar antes das 20h.
- **PISO DA 25.2 NESTA ILHA, contado e não estimado:** 10 cartões servidos em 2 páginas, **10 de 10 com `url_produto`, `url_busca` e `url_busca_produto` — zero sem piso**. `/veiculos/moto-eletrica/`, a página de 823 mil buscas/mês, segue em `nao_nasceram` por 1 anúncio contra o piso de 3 da 30.2, **e o piso da busca dela está gravado com os três campos** (`moto eletrica adulto`), que é a 25.2-c cumprida.
- Rampa: **MANTÉM O RITMO NORMAL** — `piso: abaixo` (11 de 40), 21.1 e 21.8.

### ERRATA da leitura de 2026-12-02, escrita as 20h3xZ do mesmo dia

**A SECAO ACIMA DIZ QUE A NUVEM FALHOU NOS DOIS DISPAROS. ISSO E FALSO, E A CORRECAO NAO MUDA UM NUMERO DESTA ILHA.** O commit `171dda9` gravou os quatro arquivos de Search Console as **19h58Z**; a Sentinela conferiu o `MAOS-LOG.md` cinco vezes entre 19h43Z e 19h54Z e parou **quatro minutos antes**. **A quarta ocorrencia do mesmo erro nesta fabrica** (07/10, 14/10, 11/11 e hoje), e a regra que faltava e de calendario: **a leitura pela nuvem leva ~17 minutos; nao se declara falha dela antes de 20 minutos do PRIMEIRO disparo.**

**O que a nuvem mediu aqui, e ela CONFIRMA a tela:** 0 impressao, 0 clique, nenhuma pagina devolvida pela dimensao `page`. **A banda "sem impressao" de todas as 11 URLs esta confirmada por dois instrumentos independentes**, e com ela a decisao de nao tocar em texto nenhum (12.1). O sitemap seguiu sem ser lido pela nuvem — `403 Forbidden` do proxy do ambiente das MAOS nos dois caminhos —, pela **quinta** leitura seguida, e isso continua sendo um gesto do Raphael: `rodametria.com.br` nos Dominios adicionais permitidos da conta, aberto desde 04/11.

## Leitura semanal de 2026-12-09 — janela 01→07/12 (7 dias), medida pelos DOIS instrumentos (nuvem e Chrome do Raphael), que bateram exatamente

**A ILHA ENTROU NA DISPUTA OUTRA VEZ, E POR UMA PÁGINA SÓ.** 16 impressões, 0 clique, posição média 8,7 — contra 0 e 0 em 02/12. A série de cinco leituras: 8 → 2 → 1 → 0 → **16**.

| consulta | página | posição hoje | posição semana passada | impressões | cliques | banda |
|---|---|---|---|---|---|---|
| quantos quilos um patinete elétrico aguenta | /peso-maximo-patinete-eletrico/ | 8,0 | não existia (página nasceu em 04/12) | 1 | 0 | **4-10** |

| página | posição hoje | posição semana passada | impressões | cliques | banda |
|---|---|---|---|---|---|
| /peso-maximo-patinete-eletrico/ | 8,7 | não existia (página nasceu em 04/12) | 16 | 0 | **4-10** |
| /veiculos/bicicleta-eletrica/ | sem impressão | sem impressão | 0 | 0 | sem impressão |
| /veiculos/patinete-eletrico/ | sem impressão | sem impressão | 0 | 0 | sem impressão |
| /veiculos/moto-eletrica/ | sem impressão | sem impressão | 0 | 0 | sem impressão |
| as outras 8 URLs do sitemap | sem impressão | sem impressão | 0 | 0 | sem impressão |

- **A PRIMEIRA CONSULTA NOMEADA DA HISTÓRIA DESTA ILHA, e ela é do eixo que a ilha existe para responder:** `quantos quilos um patinete elétrico aguenta` é a pergunta da **carga máxima**, o terceiro dos três números da identidade da ilha, e está em **8,0 — primeira página**. Pela 12.1 a banda 4-10 é trabalho de **CTR**, não de conteúdo: título que prometa o número, meta que prometa a faixa e a fonte.
- **A PÁGINA QUE TROUXE AS 16 IMPRESSÕES É A ÚNICA QUE NASCEU DESDE 16/11.** Isso é a 31.1 medida pelo lado do Google: as execuções que entregaram no ar nos últimos dias entregaram correção e preço, e a única URL nova do período é a que entrou na disputa. **Não se conclui que publicar resolve tudo** — conclui-se que esta ilha nunca teve problema de ranqueamento, e sim de não ter página na disputa.
- **NÃO SE MEXE EM `/veiculos/bicicleta-eletrica/`:** ela saiu da banda 11-20 para "sem impressão" e pela 12.1 isso volta a ser assunto de indexação, não de conteúdo.
- **PISO DA 25.2 NESTA ILHA, contado no banco e não estimado:** `dados/anuncios-por-consulta.json` tem **84 anúncios com link de afiliado**, **0 sem `url_produto`** e **0 sem piso**; as três consultas têm `url_busca` e `url_busca_produto`. Sub_id_1 = `rodametria` em 84 de 84; Sub_id_2 = `bicicletaeletrica` 33, `patineteeletrico` 50, `motoeletrica` 1. `dados/veiculos.json` tem 17 registros, **1 com piso** (`honeywhale-m2-max`, degrau 1) e **16 sem**, cada um com a causa escrita — 5 porque o mercado não anuncia, 5 por falta de identificador no NOSSO banco, 3 barrados pelas travas e 3 sem piso por causa herdada.
- **ZERO LINK DE AFILIADO GERADO NESTA PASSADA, pela 5ª semana, e a causa é nomeada:** a 25.8 proíbe gerar link à mão; a geração automática é a Open API da Shopee, que é ferramenta de coleta da Fundação; e **não existe item publicável sem piso para gerar link**. O cano está cheio para tudo que o mercado anuncia.
- **VENDAS: ainda sem dado, e medido nos dois programas hoje.** Shopee Afiliados — Relatório de cliques: `Total de 0`; Relatório de vendas: `Sem Dados`; Relatório mensal: `Sem Dados`; painel do dia 08/12 com 0 clique, 0 pedido, R$ 0 de comissão. Mercado Livre Afiliados (perfil RMNATAL), últimos 7 dias: **0 cliques, 0 pedidos, R$ 0**. Com 906 impressões e 10 cliques no arquipélago inteiro na semana, "ainda sem dado" é a resposta honesta e não é fracasso.
- **INTERLINKAGEM ENTRE ILHAS: ZERO, medido hoje nas QUATRO homes** (`curl` com quebra de cache, procurando o domínio das outras cinco ilhas no HTML servido). Nenhuma ilha aponta para nenhuma outra. **E isto fica como está, de propósito:** os quatro nichos não se tocam (aquarismo, robô aspirador, mosaico, mobilidade elétrica), então link cruzado aqui seria link sem razão editorial — exatamente o padrão de troca de link que a 12.1 proíbe. A linha existe para a próxima leitura não remedir por hábito.
- **BACKLINK e MARCA: ainda sem dado.** O selo da 14.7 está no ar desde 04/12 e a metade que o transforma em link é a conversa com as dez lojas, que é gesto do Raphael e está em `dados/despachos.md`.
- Rampa: **MANTÉM O RITMO NORMAL** — `piso: abaixo` (12 de 40), 21.1 e 21.8.

## Leitura semanal de 2026-12-16 — janela 08→14/12 (7 dias), medida pela nuvem (`dados/search-console-2026-12-16.md`)

**A ILHA EM FOCO TOTAL MAIS QUE TRIPLICOU A IMPRESSÃO: 54, contra 16 em 09/12.** 0 clique, posição média 12,7. A série de seis leituras: 8 → 2 → 1 → 0 → 16 → **54**.

| consulta | página | posição hoje | posição semana passada | impressões | cliques | banda |
|---|---|---|---|---|---|---|
| patinete eletrico suporta quantos kg | /peso-maximo-patinete-eletrico/ | 11,0 | não existia na tabela | 3 | 0 | **11-20** |
| ncm scooter eletrica | / | 65,3 | não existia na tabela | 3 | 0 | 21+ |
| ncm 87116000 | /para-lojas/ | 95,0 | não existia na tabela | 1 | 0 | 21+ |
| quantos quilos um patinete elétrico aguenta | /peso-maximo-patinete-eletrico/ | não apareceu nesta janela | 8,0 | 0 | 0 | — |

| página | posição hoje | posição semana passada | impressões | cliques | banda |
|---|---|---|---|---|---|
| /peso-maximo-patinete-eletrico/ | 8,0 | 8,7 | 47 | 0 | 4-10 |
| / | 35,5 | sem impressão | 6 | 0 | 21+ |
| /para-lojas/ | 95,0 | sem impressão | 1 | 0 | 21+ |
| as outras 9 URLs do sitemap | sem impressão | sem impressão | 0 | 0 | sem impressão |

- **O FATO DA SEMANA, E ELE CONFIRMA O QUE A LEITURA DE 09/12 ESCREVEU:** as 54 impressões saem de TRÊS páginas, e as três são páginas que entraram na disputa recentemente. Esta ilha nunca teve problema de ranqueamento — teve problema de não ter página na disputa. **O custo da trava da seção 34 passou a ser mensurável em impressão:** a última URL nova é de 16/11, há 30 dias, e a curva de impressão responde exatamente às páginas que nasceram.
- **A PRIMEIRA LINHA DE BANDA DO DINHEIRO DA ILHA EM FOCO:** `patinete eletrico suporta quantos kg` em **11,0**. Pela 12.1 esta é a única banda em que trabalho pequeno vira página um, e ela tem prioridade sobre qualquer outra linha desta ilha. É a proposta 1 do despacho de hoje.
- **CTR ZERO EM PRIMEIRA PÁGINA, PELA SEGUNDA SEMANA:** `/peso-maximo-patinete-eletrico/` tem **47 impressões em posição 8,0 e ZERO clique** (eram 16 em 8,7 com zero em 09/12). Pela 12.1, banda 4-10 é trabalho de CTR e não de conteúdo. É a proposta 2.
- **UM EIXO NOVO APARECEU SOZINHO E ESTÁ SERVINDO A PÁGINA ERRADA:** `ncm scooter eletrica` (65,3) é servida pela HOME, enquanto `/para-lojas/` — que é a página do eixo NCM e teve a primeira impressão da vida dela hoje — aparece só em `ncm 87116000`, em 95,0. Pela 12.1, banda 21+ é cobertura de intenção, e a consulta está nomeada. É a proposta 3.
- **PISO DA 25.2 NESTA ILHA, contado no banco hoje e não estimado:** `dados/anuncios-por-consulta.json` tem **179 ofertas lidas em três consultas, 86 que servem, e as 86 com link de afiliado, `url_produto` e `sub_id_1 = rodametria`** — ZERO sem piso e ZERO sem `url_produto`. Sub_id_2: `patineteeletrico` 50, `bicicletaeletrica` 33, `motoeletrica` 3. As três consultas têm `piso_da_busca` preenchido. Em `dados/veiculos.json` há 1 publicável (com piso, degrau 1) e 16 fora do universo publicável (3 `excluido_do_banco`, 13 `rascunho`); em `dados/pecas.json`, 1 publicável com piso e 2 em rascunho. **Nenhum item publicável desta ilha está sem saída de compra.**
- **ZERO LINK DE AFILIADO GERADO NESTA PASSADA, pela 6ª semana, e a causa é nomeada e não é esforço:** a 25.8 proíbe gerar link à mão; a rota automática é a Open API da Shopee, que é ferramenta de COLETA da Fundação e **rodou nesta ilha em 07/12 e 10/12** (`canal: API de afiliado da Shopee (productOfferV2), credencial no ambiente`); e não existe item publicável sem piso para gerar link. O que falta é o degrau 2 da 25.1 — os **5 links do Mercado Livre da moto elétrica**, cujo gerador tem reCAPTCHA e exige clique do Raphael, abertos desde 11/11, hoje com **35 dias**. Pela 25.2 isso nunca bloqueia página: é oportunidade, não plano.
- **VENDAS: ainda sem dado, e medido hoje nos dois programas.** Mercado Livre Afiliados (perfil RMNATAL), últimos 7 dias até 16/dez: **0 clique, 0 pedido, R$ 0**, lido no painel. Shopee Afiliados: **NÃO MEDIDO** — o painel redirecionou para `shopee.com.br/buyer/login` nas DUAS tentativas (dashboard e Relatório de cliques), ou seja, a sessão está deslogada, e a Sentinela não faz login. É gesto do Raphael.
- **INTERLINKAGEM ENTRE ILHAS: ZERO, REMEDIDO HOJE nas QUATRO homes** (`curl` com quebra de cache, procurando o domínio das outras cinco ilhas no HTML servido: clubedomosaico 124.335 bytes, rodametria 128.204, robometria 103.587, aquametria 97.432 — nenhuma aponta para nenhuma). **E isto fica como está, de propósito:** os quatro nichos não se tocam, então link cruzado seria link sem razão editorial — o padrão de troca de link que a 12.1 proíbe. A linha existe para a próxima leitura não remedir por hábito.
- **BACKLINK e MARCA: ainda sem dado.** Nenhuma consulta de marca própria apareceu em nenhuma das quatro ilhas nesta janela.
- Rampa: **MANTÉM O RITMO NORMAL** — `piso: abaixo` (12 de 40), 21.1 e 21.8.

---

## Leitura semanal de 2026-12-23 — janela 15→21/12 (7 dias), medida pela nuvem (`dados/search-console-2026-12-23.md`) e conferida no Chrome do Raphael

**30 impressões, 0 clique, posição média 8,4** (contra 54, 0 e 12,7 em 16/12). Duas consultas nomeadas em 30 impressões — 28 anonimizadas.

| consulta | página | posição hoje | posição semana passada | impressões | cliques | banda |
|---|---|---|---|---|---|---|
| patinete eletrico peso maximo | /peso-maximo-patinete-eletrico/ | 1,0 | não estava na tabela | 1 | 0 | 1 a 3 — NÃO TOQUE |
| moto eletrica aguenta quantos quilos | /peso-maximo-patinete-eletrico/ | 53,0 | não estava na tabela | 1 | 0 | 21+ — e a página servida é de PATINETE |
| patinete eletrico suporta quantos kg | /peso-maximo-patinete-eletrico/ | fora da janela | 11,0 | 0 | 0 | saiu da tabela |
| ncm scooter eletrica | / | fora da janela | 65,3 | 0 | 0 | saiu da tabela |

| página | posição hoje | posição semana passada | impressões | cliques | banda |
|---|---|---|---|---|---|
| /peso-maximo-patinete-eletrico/ | 8,5 | 8,0 | 24 | 0 | 4-10 |
| /veiculos/bicicleta-eletrica/ | 8,0 | sem impressão | 4 | 0 | 4-10 |
| / | 4,0 | 35,5 | 1 | 0 | 4-10 |
| /veiculos/patinete-eletrico/ | 12,0 | sem impressão | 1 | 0 | **11-20** |
| /para-lojas/ | sem impressão | 95,0 | 0 | 0 | saiu da janela |
| as outras 8 URLs do sitemap | sem impressão | sem impressão | 0 | 0 | sem impressão |

- **A SERP DESTA CONSULTA FOI ABERTA HOJE NO CHROME DO RAPHAEL, e é a medição que explica o CTR 0%.** `patinete eletrico peso maximo`, `gl=br`, `hl=pt-BR, 23/12/2026 às 20h0xZ, vista pela Sentinela. O que ocupa a tela, de cima para baixo: (1) uma **Visão Geral de IA** que responde a pergunta inteira — *"entre 100 kg e 120 kg, enquanto modelos mais reforçados ou off-road costumam chegar a 150 kg"* —, citando Honeywhale, Mercado Livre, eFácil, Amazon e YouTube, e **a rodametria não está entre as fontes citadas**; (2) um bloco de produtos patrocinados e de Shopping com dezenas de cartões; (3) "As pessoas também perguntam"; (4) só então os resultados da web, começando por Amazon, Honeywhale (`/patinete-eletrico-150-kg`, 9/nov/2026), lista do Mercado Livre, G1, vmotosoco.com.br, andaeletrico.com.br, Shopee, Reddit e YouTube. **`rodametria.com.br` não apareceu na primeira página desta SERP**, enquanto a Search Console dá posição **1,0** com 1 impressão à mesma consulta — a SERP lida é de desktop e logada, e a divergência fica REGISTRADA e não resolvida, porque resolver exigiria medir a superfície de onde veio a impressão.
- **O QUE ESSA SERP MUDA DE DIAGNÓSTICO, e é o achado da leitura:** as três alavancas de CTR que a 12.1 nomeia para a banda 4-10 **já estão todas no ar** nesta página, medidas hoje no HTML servido — o `<title>` promete o número (*"As fichas que declaram dizem 120 kg"*), a `meta description` promete a contagem e a fonte (*"Dos 17 veículos que a gente leu, 3 declaram carga máxima"*), e há `FAQPage` em JSON-LD. Mesmo assim são **87 impressões em três semanas com ZERO clique**. Logo o CTR 0% desta página **não é defeito de título**, e uma quarta tentativa na mesma alavanca seria gastar execução no lugar errado. O que a SERP mostra é que entre o leitor e qualquer resultado orgânico há uma resposta de IA e um muro de anúncios — e a alavanca que sobra é a da **seção 5** (visibilidade em IA), não a da 12.1.
- **E A LACUNA DE DADO QUE SUSTENTA ESSA ALAVANCA ESTÁ MEDIDA NO BANCO:** `dados/veiculos.json` tem **17 registros e apenas 3 declaram `carga_max_kg`** (maxshot-v1, maxshot-v1spro e playbik, os três com 120 kg); os outros 14 trazem `"nao colhido: nenhuma das fontes deste registro declara este campo"`, que é causa escrita e honesta. **As fontes que a Visão Geral cita são exatamente as que têm tabela por modelo** — e duas delas são da Honeywhale, marca de dois registros deste banco (`honeywhale-m2-max` e `honeywhale-h3`), cujo próprio site declara 150 kg para quatro modelos, segundo o resultado lido na SERP de hoje.
- **BACKLINK e MARCA: ainda sem dado.** Nenhuma consulta de marca própria apareceu em nenhuma das quatro ilhas nesta janela.
- **INTERLINKAGEM ENTRE ILHAS: medida hoje e é ZERO.** As quatro home no ar não trazem uma ocorrência do domínio de nenhuma irmã (medido por `grep` nos quatro HTML servidos). Não vira item: os quatro nichos — aquarismo, robô aspirador, mosaico e mobilidade elétrica — não se tocam por assunto, e link entre eles seria sinal sem relevância tópica, que é o oposto do que a 14.7 chama de alavanca. Fica registrado para a leitura seguinte não remedir.
- **PISO DA 25.2 NESTA ILHA, contado na vitrine publicada hoje e não estimado: 13 cartões nas três páginas de produto, ZERO sem `url_busca` e ZERO sem `url_produto`** — a única das quatro ilhas com o par completo em 100% dos itens servidos. `dados/veiculos.json` e `dados/pecas.json` estão com `publicar: false` e por isso ficam fora do universo publicável. As três páginas foram abertas no ar hoje e **as três servem link de compra com `rel="sponsored"` e a linha "Veja todos"** — 50, 35 e 4 encurtadores distintos —, então o defeito de lugar da 25.2-c não está de pé em nenhuma delas hoje.
- Rampa: **MANTÉM O RITMO NORMAL** — `piso: abaixo` (12 de 40), 21.1 e 21.8.
