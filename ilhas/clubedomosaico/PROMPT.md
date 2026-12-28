# ILHA: CLUBE DO MOSAICO — mosaico artesanal (loja + guia + escola)

Leia o `ARQUIPELAGO.md` da raiz antes deste arquivo. Ele carrega todas as regras comuns; aqui fica só o que é desta ilha. **Nunca copie regra do `ARQUIPELAGO.md` para cá.**

> **CORRIGIDO PELO PENTE FINO EM 21/12/2026 — O AVISO ABAIXO ESTÁ VENCIDO: A ILHA EM FOCO É A `rodametria` DESDE 27/10/2026.** Medido no `foco.md` da raiz: `ilha: rodametria`, `desde: 2026-10-27`, por decisão escrita do Raphael, e o `historico:` registra *"clubedomosaico de 2026-09-24 a 2026-10-14"*. Pela **1.2** esta ilha está **fora do foco** e **não recebe bloco de construção**; o `ESTADO.md` dela já diz *"Ilha FORA DO FOCO"*. **Isto fecha o ITEM 5 (BAIXA) do despacho de 14/12/2026**, cujo *"pronto quando"* pede exatamente esta forma — *"o aviso disser qual ilha está em foco hoje, com a data, mantendo o texto original como registro se for o caso"*. O texto original fica abaixo pela **28.4**; nada foi apagado.

> **ESTA ILHA ESTÁ EM FOCO desde 24/09/2026.** `foco.md` na raiz nomeia a **clubedomosaico**, e pela seção **1.2**
> do `ARQUIPELAGO.md` a Fundação trabalha **só nela**. Este arquivo vale inteiro. *(O aviso anterior era de 16/09,
> dizia que a ilha estava fora do foco por causa da robometria, e continuou aqui depois de a aquametria entrar e
> sair — três mundos atrás. Corrigido em 24/09/2026 pela execução que achou a ilha fora do ar.)*

> **ANTES DE QUALQUER BLOCO, A PORTA DE ENTRADA — seção 29 do `ARQUIPELAGO.md` (24/09/2026).** Esta ilha passou
> pelo menos um dia com 16 das 17 URLs servindo a página de estacionamento da HostGator, com o `/status` verde e a
> bancada verde, porque todo portão daqui entra por query na raiz ou rota REST. Rodar `python3
> ferramentas/conferir-no-ar.py .` é um comando e mede a porta; se ela estiver caída, o diagnóstico e o reparo estão
> em `?rest_route=/clubedomosaico/v1/rotas&token=<token do Sync>` (com `&reparar=1` para consertar).
>
> **E DESDE 29/09/2026 SÃO DOIS COMANDOS, porque o primeiro nunca viu a borda.** `conferir-no-ar.py`
> gruda `?v=<agora>` em toda URL: todas as 508 afirmações dele medem a **origem**. Quem lê como o
> Google lê — sem quebra de cache — é `python3 ferramentas/leitura-do-visitante.py .`, e ele fecha
> **REPROVADO** hoje, por **1 defeito que é do hospedeiro e não desta ilha**: toda URL inexistente
> responde 404 na 1ª leitura e **200 na 2ª**, por 2 horas, com o corpo do 404 (soft 404). **Vermelho
> esperado, com dono escrito no `ESTADO.md`** — não é regressão sua, e não se conserta daqui. O que
> **não** pode acontecer é ele ficar vermelho por **outro** motivo: aí é defeito novo.
>
> **E A PORTA JÁ CAIU TRÊS VEZES — 24/09, 05/10 e 08/10 —, COM A ASSINATURA IDÊNTICA NAS SEIS GRANDEZAS, E O
> INTERVALO ENTRE QUEDAS ENCURTOU DE 11 DIAS PARA 3.** Em 08/10 às 19h2xZ quem pegou a queda foi **este
> aviso**, no começo do bloco, e não a ronda: 20 das 21 URLs em 404. **Rode os dois comandos antes de
> qualquer coisa, sempre** — portão que mora no caminho do trabalho roda, portão que depende de alguém
> lembrar não roda. Se `conferir-no-ar.py` reprovar com 404 em massa, a causa quase certamente é esta:
> repare pela **29.3** (a ilha caída esperando fornecedor é pior que reparada de novo), confira no ar, e
> **escreva a linha seguinte da série em `dados/consertos.md`** — ela está na **sexta** em 12/11/2026, e
> **o token está neste arquivo**, na linha `Sync:` dos *Endpoints desta ilha* (29.3-a: não é lacuna, e
> três lugares daqui diziam que era). **E desde a casca 1.26.0 a porta se repõe sozinha** pela seção 6-b,
> sob a assinatura das quatro grandezas da 29.7(3), no máximo uma vez por hora, escrevendo a linha
> `cura da porta:` no log do `/status` — então **a primeira coisa a procurar num 404 em massa é essa
> linha**: se ela estiver lá, a cura já agiu e o que falta é a série, não o reparo. Essa linha é a
> exceção nomeada da **29.4** — a série é o que sustenta o chamado. **O chamado na
> HostGator é do Raphael**, está em `dados/despachos.md` desde 05/10 e segue sem resposta; pela **19.4(b)**
> a terceira queda já era chamado e não reparo, e o reparo só continua valendo porque o chamado não foi
> respondido.

> **CORRIGIDO EM 12/10/2026 às 16h5xZ, NA QUARTA OCORRÊNCIA EM QUATRO DIAS — O `forcar=1` AGRAVA E NÃO É
> A CAUSA.** O aviso abaixo é de 09/10 e atribuía a falha de ativação ao `forcar=1`. A revisão **79** foi
> sincronizada em sync **COMUM**, sem `forcar=1`, e falhou **igual**: `snippets/guia: gravado (#13) mas NÃO
> ativado`. Então o que o `forcar=1` faz é **ampliar o alvo** — ele reaplica os nove snippets em vez de só
> o que mudou —, e a causa é a que o próprio aviso já nomeia na parte do mecanismo: **reativar um snippet
> JÁ CARREGADO na requisição**. Isso acontece em sync comum **sempre que o PHP do Guia muda**.
>
> **AS QUATRO OCORRÊNCIAS:** 09/10 (revisão 72 → 73, com `forcar=1`), 12/10 10h5xZ (75 → 76, sync comum),
> 12/10 13h5xZ (77 → 78, sync comum) e 12/10 16h4xZ (79 → 80, sync comum). **A CONSEQUÊNCIA PRÁTICA, e é
> ela que poupa a próxima execução:** toda revisão que muda o PHP do Guia **nasce com a revisão seguinte
> reservada**, e o bloco **não fecha antes do segundo sync**. Conte duas revisões, não uma. A casca mudou
> na revisão 81 e **ativou de primeira** — o problema é do Guia, não do mecanismo de sync.
>
> **E ELE NÃO É SILENCIOSO SE ALGUÉM OLHAR:** entre a 79 e a 80 as SEIS páginas do Guia serviram o
> shortcode **cru** (`[cdm_guia_acabamento]`) e **sem `<meta name="description">`**, respondendo **200**,
> por cerca de cinco minutos. **Confira uma página do Guia no ar depois de cada sync que mexa nele** —
> `grep -c '\[cdm_guia' ` na URL servida é o comando, e ele custa um segundo.

> **`forcar=1` NO SYNC PODE DERRUBAR UM SNIPPET QUE ESTAVA DE PÉ — MEDIDO EM 09/10/2026, E A VÍTIMA FOI O
> GUIA.** O desembarque das oito páginas de produto foi feito com `forcar=1`, que reaplica **todos** os
> snippets e não só os que mudaram. O Sync grava cada um **inativo** e depois chama `activate_snippet()`
> — e o comentário dele próprio (linha 326) diz o porquê: *"o Code Snippets executa o código ao gravar
> snippet ativo (`test_snippet_code`) e, se o snippet já estiver carregado nesta requisição, isso vira
> erro"*. Oito dos nove reativaram; o Guia não:
>
> ```
> snippets/guia: gravado (#13) mas NÃO ativado: o código não passou na validação
> ```
>
> **O QUE ISSO FAZ NO AR, e é pior do que parece:** as quatro páginas do Guia continuaram respondendo
> **200**, com `<title>`, trilha e `canonical` certos — e no lugar do corpo, o shortcode **CRU**
> `[cdm_guia_acabamento]`, sem `<meta name="description">`. Casca sem miolo. **200 não é sinal de página
> viva**, e esta é a terceira vez que esta ilha paga por isso.
>
> **O CÓDIGO DO GUIA NÃO TEM DEFEITO:** os nove snippets passam no `php -l`, passam no wrap
> `if(false){...}` que o Code Snippets usa para validar, e as funções dos nove estão **todas** guardadas
> por `function_exists`. O que falhou foi a **reativação de um snippet já carregado**.
>
> **COMO CONSERTAR, e por que não é outro `forcar=1` às cegas:** na falha de ativação o Sync faz `return`
> **antes** de gravar o sha do item (linha 342 contra 355), então o item fica **sem sha registrado** — e é
> exatamente isso que um sync comum reaplica. Com o snippet já **inativo**, `activate_snippet()` executa o
> código num mundo em que as funções dele não estão carregadas, que é o caso em que a validação passa.
> **Mas o sync comum sai cedo quando a revisão do manifest é igual à gravada** (linha 472), então é
> preciso **subir a revisão** — foi a revisão **73** que consertou isto. Se a revisão nova ainda não tiver
> propagado no `raw.githubusercontent.com` (leva alguns minutos, e foi o que aconteceu), `forcar=1`
> resolve, porque o snippet caído não está mais carregado.
>
> **A REGRA, para a próxima execução:** depois de todo desembarque, **leia o log do Sync item por item**
> — não só o `N aplicado(s)` do resumo. O log guarda 40 linhas, e o `/status` as devolve; a linha que
> importa é a que **não** começa com `ok`. E rode `conferir-no-ar.py` depois do Sync, sempre: foi ele que
> pegou isto, com duas falhas em 524 afirmações.
>
> **ACONTECEU DE NOVO EM 12/10/2026, E DESTA VEZ SEM `forcar=1` — ENTÃO A CAUSA NÃO É A FLAG.** O sync
> **comum** da revisão 75 devolveu `snippets/guia: gravado (#13) mas NÃO ativado`, e as quatro páginas do
> Guia voltaram a servir o shortcode **cru** com HTTP 200. A flag só **amplia** o estrago (reaplica os
> nove em vez de um); o que falha é **reativar snippet já carregado**, e isso acontece em qualquer sync
> que reaplique um snippet ativo — inclusive porque o código dele mudou, que é o caso normal de um bloco.
> **Conte com isto a cada desembarque que mexa em snippet**, não como exceção.
>
> **E O CONSERTO ESTÁ MEDIDO, em dois passos e sem `forcar=1`:** o `return` da falha de ativação acontece
> **antes** de gravar o sha do item (medido no `snippets/clubedomosaico-sync.php`: a linha
> `$estado['itens']['snippet:'...]` fica depois de todos os `return` de erro), então o item fica **sem sha**
> e um sync **comum** o reaplica — **sem tocar nos outros oito**, que estão de pé e com sha batendo. Só
> falta ele não sair cedo, e para isso **suba a revisão** do manifest e empurre. **Espere o
> `raw.githubusercontent.com` propagar antes de acionar o Sync:** em 12/10 levou **~6 minutos**
> (`cache-control: max-age=300` e `source-age` subindo até 300, lidos com `curl -sI`), e sincronizar antes
> disso só repete a leitura da revisão velha. **Não troque a espera por `forcar=1`** — no meio da espera os
> oito que estão no ar é que correm risco. Resultado em 12/10: revisão **76**, 10 aplicados, **zero linha
> fora de `ok`**, `snippets/guia: ok (snippet #13 atualizado)`, e as cinco páginas do acabamento em 200
> com miolo.

> **BATERIA DE MUTAÇÃO MORTA POR SINAL DEIXA O ARQUIVO MUTADO NO REPOSITÓRIO — MEDIDO EM 09/10/2026, E A
> CULPADA TEM NOME: `mutacoes-par.py`, MUTAÇÃO `t03`.** Ela deixou
> `snippets/clubedomosaico-f2.php` com a **regra 8 movida para depois da regra 2 e devolvendo `silencio`
> no lugar de `ambiente_do_substrato`** — a troca de causa que esta ilha mais paga. O `teste-f2.php` foi
> de 0 para **3 falhas** e o `teste-tecnicas.php` de APROVADO para **REPROVADO**, e quem nomeou o arquivo
> foi o `git status`. Se a passada tivesse commitado sem remedir, a frase errada ia ao ar no Sync
> seguinte.
>
> **NÃO É "TODA BATERIA": SÃO AS QUE RODAM EM CIMA DA ÁRVORE, E A LISTA É DERIVADA, NUNCA DECORADA.**
> `mutacoes-cobertura.py`, `-f1.py`, `-f2.py` e `-rejunte.py` trabalham em `mkdtemp` e **não podem**
> sujar nada; as outras **catorze** trabalham em cima do repositório. Quem quiser a lista de hoje roda
> um comando, porque arquivo novo nasce toda semana:
>
> ```
> python3 ferramentas/teste-rede-de-sinal.py .
> ```
>
> **O COMANDO ACIMA ERA UM `grep -L 'mkdtemp\|copytree'` ATÉ 09/10/2026 às 20h4xZ, e ele ESCONDIA
> justamente a `mutacoes-par.py` — a bateria que causou o estrago que este aviso descreve.** Ela
> trabalha em cima da árvore e sumia da lista porque o **comentário** dela cita `mkdtemp` para explicar
> que ela *não* usa. O comando prometia **treze** e a verdade eram **catorze**, e foi essa lista de
> treze que foi para o `ESTADO.md` como dívida — com a que provou o defeito de fora. **Classificação se
> faz por CHAMADA, nunca por menção:** hoje o portão procura `mkdtemp(` com parêntese, e a conta medida
> é **34** baterias, **20** em cópia e **14** em cima da árvore. (A outra metade da frase deste aviso
> também estava incompleta: ela nomeava `cobertura`, `-f1`, `-f2` e `-rejunte` como as que trabalham em
> `mkdtemp`, e são **vinte**.)
>
> *(A primeira versão deste aviso, escrita horas antes no mesmo dia, culpava a `mutacoes-f1.py` — e ela
> roda em `mkdtemp`, então não podia ter sido. A `t03` da `mutacoes-par.py` é a mutação idêntica byte a
> byte ao que estava no disco. Corrigido no mesmo dia: causa errada no registro permanente é o defeito
> que esta ilha mais paga, e escrevê-la num aviso de topo seria pagá-lo de propósito.)*
>
> **O CONSERTO DE CÓDIGO ESTÁ NAS CATORZE DESDE 09/10/2026 às 20h4xZ, e ele é UM MÓDULO e não catorze
> cópias:** `ferramentas/rede-de-sinal.py` guarda `retrato()` (bytes, nunca o objeto desserializado),
> `restaura()`, `limpa_sobras()` e `restaura_em_sinal()`, que captura SIGTERM, SIGINT e SIGHUP e
> restaura **antes** de sair. A `mutacoes-par.py`, que tinha as seis linhas próprias desde a manhã,
> passou a usar o módulo — **cópia que diverge é pior que `importlib`**, e a prova disso é que a
> primeira cópia já tinha aprendido algo que as outras treze não saberiam: a sobra de
> `<arquivo>.original`. Sete das catorze copiam o arquivo para esse nome antes de mutar e desfazem com
> `shutil.move` no `finally`; morrer no meio deixava **duas** coisas erradas, e só uma delas o
> `git status` mostra como `M`.
>
> **E DUAS COISAS QUE O MÓDULO SABE PORQUE FORAM MEDIDAS, não porque alguém as imaginou:** arquivo que
> **não existia** entra no retrato como `None` e restaurar é **apagá-lo** — é o mundo fabricado da
> `apoio` e da `base`, que se recusam a rodar se o arquivo já existir; e o retrato é de **bytes** porque
> re-serializar o objeto deixa conteúdo idêntico com **`sha256` trocado**, e o manifest guarda esse sha.
>
> **O PORTÃO É `ferramentas/teste-rede-de-sinal.py`, e ele mata as catorze de propósito** — mede que o
> sinal chegou com a bateria **viva** (a linha `INTERROMPIDA por sinal`, que só o handler imprime), que
> a árvore voltou **igual** ao estado de antes, e que não sobrou backup. Ele não exige árvore limpa: ele
> compara, então serve à passada que acabou de escrever o conserto e quer prova **antes** de commitar.
>
> **E A METADE QUE NENHUM CÓDIGO RESOLVE, porque SIGKILL não é capturável:** depois de rodar bateria de
> mutação, **confira `git status` e rode a bancada DE NOVO — nunca só antes.** Foi esse portão, e não o
> `finally`, que pegou o estrago de 09/10.
>
> **E UM TERCEIRO "DEPOIS, NUNCA DURANTE", medido às 20h2xZ de 09/10/2026: `atualizar-manifest.py`
> rodado enquanto uma bateria está viva grava o `sha256` de um arquivo MUTADO.** Aconteceu com
> `snippets/clubedomosaico-f2.php`: a `mutacoes-ambiente-do-produto` o tinha mutado naquele segundo, e a
> etiqueta do manifest passou a descrever uma versão que não existe. A segunda passada corrigiu, e a
> conferência que prova é dupla — **nenhum** item do manifest divergindo do disco, e a comparação com o
> `HEAD` mostrando **só** os `sha` que a execução realmente mudou. **O manifest é etiqueta, e etiqueta
> tirada no meio da mutação mente sem quebrar nada** — que é o defeito, não a consequência.

## O que esta ilha tem de diferente (leia antes de tudo)
Esta é a **terceira ilha** e a primeira que **não veio da Bússola**: é um projeto pessoal do Raphael. A mãe dele faz mosaico artesanal (vasos, colares, quadros). O site tem **três motores num domínio só**, e a malha fecha um ciclo comercial completo:
1. **LOJA** — venda direta das peças da mãe (margem cheia, produto próprio, sem afiliado).
2. **GUIA DE MATERIAIS** — fichas de pastilhas, alicates, colas, rejuntes, bases e acabamento, com vitrine de afiliado (Shopee e Mercado Livre).
3. **ESCOLA** — tutoriais "como fazer mosaico em X" e páginas de técnica, com lista de materiais linkada ao Guia e "prefere pronto?" linkado à Loja.

Consequências para a Fundação:
- **Existe uma artesã real.** É a única ilha com uma pessoa por trás. **Confirmado pelo Raphael em 11/09/2026: a artesã aparece com nome e foto no Sobre e na assinatura das peças, com links para as redes sociais dela.** Nome, foto e perfis ainda não foram entregues — enquanto não chegarem à pasta `identidade/artesa/`, a página Sobre usa 'a artesã' e deixa o bloco de foto/redes pronto e vazio, registrado no `ESTADO.md` como pendência dele (não bloqueia).
- **Produto próprio não é afiliado.** Página de peça leva `Product` + `Offer` com preço real, disponibilidade ("pronta entrega" ou "sob encomenda, N dias") e botão **Comprar** que abre WhatsApp com mensagem pronta ou link de pagamento. Nunca `rel="sponsored"` em link de peça própria. Nunca inventar peça, preço, medida ou foto: **o catálogo é cadastrado pela própria artesã no painel `/atelie/`** (ver DESPACHO abaixo). Sem peça cadastrada, a Loja fica com as páginas de coleção prontas e com estado vazio honesto, e o `ESTADO.md` diz isso.
- **O logo é fornecido pelo Raphael** e vai para `identidade/logo/` desta pasta. **Não reconstruir, não redesenhar, não vetorizar por conta própria.** O cabeçalho é CLARO e serve **o arquivo completo dele** (`logo-clube-do-mosaico.png`, lótus + wordmark), em `<img>` de 52 px de altura, **sem nenhum texto ao lado** — o nome já está dentro do logo. **O arquivo é TRANSPARENTE** (conferido pelo Raphael na biblioteca de mídia em 11/09/2026); a afirmação anterior de que ele tinha fundo preto era ERRADA e foi retirada daqui. O que não funciona é o logo sobre fundo ESCURO: o wordmark é vinho `#69030C` e some no preto. `identidade/logo/lotus-512.png` está truncado no repositório e serve só para ícone pequeno quando for corrigido — nunca substitui o logo no cabeçalho.

## Identidade
- Nicho: mosaico artesanal no Brasil — o eixo paramétrico é **"o que comprar para fazer a peça X"** (qual cola/rejunte para qual base e ambiente; quantas pastilhas/rejunte para qual área) e **"qual peça pronta para qual uso"** (centro de mesa, presente, jardim).
- Domínio: clubedomosaico.com.br, registrado em 10/09/2026. Ilha nº 3 do Arquipélago.
- **Os tokens desta ilha moram em `DESIGN.md`, nesta mesma pasta** — é de lá que a casca renderiza. As linhas de paleta e tipografia abaixo continuam aqui como registro do que foi aprovado; se as duas discordarem, vale o `DESIGN.md` (seção 22.6).
- Paleta (lida pixel a pixel do logo, aprovada pelo Raphael em 10/09/2026): noite `#000000` (fundo de rodapé; **o cabeçalho é claro — o logo NUNCA vai sobre preto, porque o wordmark vinho some**) · coral `#FC483B` (marca, **cor de sinal**: botões, preço, um uso por tela) · salmão `#FA7665` (pétalas laterais; só em ilustração e hover, nunca em texto sobre branco) · vinho `#69030C` (wordmark do logo) · rubi `#8A0F18` (links e texto de destaque sobre branco, 4,5:1 garantido) · papel `#FFFFFF` (fundo do miolo) · tinta `#1F1715` (texto) · traço `#E9DCD7` · legenda `#6E5F5B`. **Miolo branco e limpo, cara de e-commerce; o preto fica só no rodapé.** Alerta técnica em âmbar `#B9791A`, nunca em vermelho (vermelho é a marca).
- Tipografia: **Outfit** (títulos e preço) · **Source Sans 3** (texto) · **JetBrains Mono** (medida, quantidade, unidade, código de produto, com `tabular-nums`). Texto corrido nunca vai em Mono.
- Símbolo: **o logo fornecido** (flor de lótus geométrica de sete pétalas em coral/salmão, fundo transparente, wordmark "clube do mosaico" em minúsculas arredondadas logo abaixo). Ver "O que esta ilha tem de diferente".
- Interface: padrão da seção 6 do contrato (hambúrguer no celular, vitrine em carrossel, promessa antes do formulário, favicon próprio). Sem contagem regressiva, sem "mais vendido" inventado.

## O buraco que esta ilha existe para ocupar
Medido em 10/09/2026 (Planejador de palavras-chave, conta do Raphael, faixas; SERP aberta no Chrome dele):
- **Não existe fazenda de conteúdo nem autoridade editorial** no mosaico artesanal BR. Top 10 de "material para mosaico", "alicate para mosaico", "vaso de mosaico": lojinhas WooCommerce pequenas (mosaicoemcasa, universodomosaico, onomosaicos, bsmosaicos, mosaikaescoladearte), listas do Mercado Livre, Pinterest, YouTube, Wikipedia, blog de 2012. **Ninguém responde as perguntas técnicas** (qual cola para qual base, quantas pastilhas por peça).
- Cauda exata do artesanato, 100–1.000/mês: material para mosaico · pastilhas para mosaico · pastilhas de vidro para mosaico · azulejo para mosaico · alicate para mosaico (+35 variantes de 10–100) · kit mosaico · curso de mosaico · espelho mosaico · loja de materiais para artesanato · presente artesanal · vaso decorado. 10–100: vaso de mosaico · colar de mosaico · cola para mosaico · rejunte para mosaico · base para mosaico · mandala de mosaico · mosaico para iniciantes · ~80 "como fazer mosaico em/de X".
- Cabeças que se alcançam por tabela, 1k–100k/mês: como fazer mosaico · mosaico bizantino · tesselas · material para artesanato · cachepots · vaso decoracao · vaso para mesa de jantar.
- **Três armadilhas, não construir em cima:** "quadro mosaico" (é quadro impresso em 5 painéis, outra intenção); "pastilha de vidro" sozinho e tudo com piso/piscina/cozinha/banheiro/pedra ferro/são tomé (revestimento de obra: Leroy, Portobello); "mosaico no instagram/canva/de fotos" (grade de feed).
- Corpus completo, com faixa, concorrência e CPC: gravar em `dados/corpus-buscas.md` no bloco 1 a partir do que está em `/areas/projeto-clube-do-mosaico.md`.

## Endpoints desta ilha
- Sync: `https://clubedomosaico.com.br/?clubedomosaico_sync=jDJMsXmxxUFjfLahxgKArxP3VhtZPwHK&forcar=1`
- Status: `https://clubedomosaico.com.br/wp-json/clubedomosaico/v1/status`
- **Cópia das peças (seção 24 do contrato), URL COMPLETA e literal:** `https://clubedomosaico.com.br/wp-json/clubedomosaico/v1/pecas?token=jDJMsXmxxUFjfLahxgKArxP3VhtZPwHK` — o parâmetro chama-se `token` e o valor é **o mesmo token do Sync** da linha acima (`cdm_loja_token_esperado()` lê `clubedomosaico_sync_token()`). Sem ele a rota devolve 401, que foi exatamente o que a ronda da Aquametria mediu em 13/09/2026: o endpoint existia, o nome do parâmetro não estava escrito em lugar nenhum, e a cópia da 24 não aconteceu por falta de uma linha de documentação. Conferido desta nuvem em 13/09/2026 às 15h21Z: HTTP 200, `{"total":0,"pecas":[]}` — a artesã ainda não cadastrou peça, e **zero peça é resposta, não falha**; o arquivo `dados/pecas.json` nasce no dia em que houver a primeira.
- Estado da loja em número, rota **pública** e sem token: `https://clubedomosaico.com.br/wp-json/clubedomosaico/v1/loja` — não há segredo em dizer quantas peças a loja tem; o que é dado da artesã fica atrás do token, na rota de cópia acima.
- **PONTEIRO DO PENTE FINO, 28/12/2026 — O PAREAMENTO "v1.1.5 = #5" ESTÁ TROCADO DESDE 19/11/2026, E QUEM FOR RELIGAR O SYNC LÊ O NÚMERO ERRADO DE SNIPPET.** O vizinho `camada-do-site/rotas-fora-do-repositorio.md:40` mede, com sessão de administrador e `sha256`, que **o `#5` é o Sync 1.2.0** (o que roda, com o interruptor `CLUBEDOMOSAICO_SYNC_LIGADO`) e que a **1.1.5 é o `#15`, "BACKUP 19-11-2026 — Sync v1.1.5 original (NAO ATIVAR)"**, desativado. Conferido por mim no repositório: `snippets/clubedomosaico-sync.php:47` declara `1.1.5` e `camada-do-site/clubedomosaico-sync-1.2.0-no-ar.php:54` declara `1.2.0`. **Religar o Sync é o item 4 da lista PRECISA DO RAPHAEL — e é exatamente esta linha que quem for religar abre primeiro.** A linha original fica abaixo pela 28.4.
- Snippet "Clube do Mosaico Sync" v1.1.5 = snippet #5 do Code Snippets, ATIVO desde 11/09/2026 01h03 UTC. Primeiro sync: revisão 3 lida, 0 aplicados, 5 aguardando desembarque. O Sync se pula a si mesmo por desenho: correção nele chega pelo snippet atualizador (copiar da Aquametria quando for preciso).
- **Quem aciona o Sync é a própria Fundação, por `curl`, ao fim de cada bloco publicável** (seção 4 do contrato). Commit sem Sync não está no ar.
- Search Console: propriedade de domínio `sc-domain:clubedomosaico.com.br`, VERIFICADA em 10/09/2026. Sitemap `https://clubedomosaico.com.br/wp-sitemap.xml` enviado em 11/09/2026 (primeira leitura "não foi possível buscar" é o placeholder até o Google ler). ATENÇÃO: o domínio teve vida anterior — há um `sitemap.xml` de 2019 na propriedade; conferir no Search Console e no Wayback se existem backlinks antigos ou URLs órfãs para redirecionar (oportunidade e risco).
- Plugins ativos (11/09/2026): Code Snippets, Site Kit by Google (não conectado — exige OAuth do Raphael; não é bloqueio), Converter for Media, Limit Login Attempts Reloaded. Akismet e Hello Dolly inativos.
- WordPress: admin `mosaico_gestor` (credencial nunca vai para o repositório).
- GA4: propriedade `553922792` na conta `Arquipélago` (`407777291`) · ID de medição **G-0K5PY39HV7** · fluxo "Clube do Mosaico — site" (`15766180417`)
- **LOGO OFICIAL (arquivos que o Raphael subiu na biblioteca de mídia em 11/09/2026 — usar EXATAMENTE estes, sem redesenhar):**
  - Logo principal (lótus + wordmark "clube do mosaico", **fundo transparente**, 1536×1024): `https://clubedomosaico.com.br/wp-content/uploads/2026/09/logo-clube-do-mosaico.png` — **é o logo do cabeçalho, sempre, inteiro e sem texto ao lado**, e também o `logo` do `Organization` no JSON-LD. Só não pode ser servido sobre fundo escuro.
  - Favicon (lótus sobre quadrado branco): `https://clubedomosaico.com.br/wp-content/uploads/2026/09/clube-do-mosaico-favicon.png` — fonte para os ícones; a casca pode servir os PNGs de `identidade/logo/` (favicon-512/180/32, gerados dessa mesma lótus) como data URI, ou apontar `<link rel="icon">` para esta URL. `identidade/logo/lotus-512.png` (lótus transparente) serve para os lugares pequenos onde o logo completo não cabe.

## Memória a carregar
`/areas/projeto-clube-do-mosaico.md`, `/areas/fabrica-de-sites.md`, `/areas/arquipelago-operacao.md`, `/areas/playbook-nascimento-projeto.md` (fase 4b), `/areas/shopee-affiliate.md` (método de uma passada só e Mercado Livre), `/topics/dev-conventions.md`. Sem memória, **não pare**: o estado está em `ESTADO.md`, `REGISTRO.md` e `README.md` desta pasta.

---

## DESPACHO DA SENTINELA — 2026-12-23 (LEITURA SEMANAL) — QUARTO RECORDE SEGUIDO (643 IMPRESSÕES, 10 CLIQUES) NA ILHA COM O SYNC DESLIGADO HÁ 34 DIAS; 10 DOS 12 CLIQUES DO ARQUIPÉLAGO INTEIRO SÃO DELA, E A LINHA DE MAIOR ROI DA FÁBRICA ESTÁ AQUI, COM CANIBALIZAÇÃO MEDIDA ENTRE MÃE E FILHA

**ESTE DESPACHO NÃO ABRE BLOCO.** Ilha fora do foco (1.2) e com o Sync desligado desde 19/11: nada que se escreva aqui chega ao ar enquanto o gesto do Raphael não acontecer. A proposta 1 abaixo é da 12.1 e entra na fila da Fundação para a execução que reservar esta ilha.

**RAMPA: MANTÉM, NÃO DOBRA** — pela QUARTA leitura seguida, e pelo mesmo sinal da 14.6: 7 URLs do sitemap seguem fora do índice e **três andaram para trás** nesta janela, para "URL is unknown to Google". `piso: atingido`, 98 de 105 (93%), 0 sem veredito.

**PROPOSTA DE ACELERAÇÃO DA 12.1 — UMA, e é a linha de maior ROI do arquipélago inteiro hoje.**

1. **`alicate para mosaico` e `alicates para mosaico` são servidas por DUAS páginas desta ilha ao mesmo tempo, e as duas perdem: a mãe `/materiais/alicate-para-mosaico/` tem 42 impressões em 12,2 e ZERO clique; a filha `/materiais/alicate-para-mosaico/alicate-para-mosaico-8-polegadas-boca-redonda-e-plana/` tem as mesmas consultas em 16,0 e 14,5.** A mãe DOBROU de impressão em uma semana (21 → 42) e PIOROU de posição (10,3 → 12,2) — cresce a demanda e cai o lugar, que é a assinatura de duas páginas disputando a mesma consulta. Pela 12.1 esta é banda 11-20, a única em que trabalho pequeno vira página um, e é a maior em impressão de toda a banda do arquipélago. **O que falta:** decidir **uma** dona por consulta e fazer a outra apontar para ela com âncora igual à consulta — a mãe é a candidata natural, porque é ela que já leva a impressão; `<title>` e meta da mãe com as palavras exatas das duas consultas (hoje a mãe não as promete); e a tabela pré-renderizada da mãe cobrindo o caso que a filha responde, para a filha deixar de ser a resposta. **O que isto NÃO é:** não é trocar URL de página posicionada, que a 12.1 proíbe — nenhuma das duas URLs muda. **O que muda:** 42 impressões em 12,2 com CTR 0% são a maior massa parada da fábrica, e a primeira página começa duas casas acima. *Pronto quando:* a leitura semanal seguinte medir `/materiais/alicate-para-mosaico/` em posição ≤10,0, **ou** as duas consultas servidas por uma única página desta ilha em vez de duas.

2. **REGISTRO — A FAMÍLIA `mdf cru` CONTINUA INTEIRA NA BANDA 11-20 E A MELHOR LINHA DELA SUBIU:** `seladora para mdf cru` de 13,2 para **11,0** e `selador mdf cru` de 12,0 para **11,0**, com `selador para mdf cru` indo de 11,9 para 13,3 — as três na mesma página, que soma 21 impressões em 9,5 com zero clique. Pela 12.1, **duas das três subiram e não se tocam por mais uma semana**. Era a linha nomeada como de maior ROI em 16/12; hoje ela está melhor sem ninguém ter tocado nela, e isso é a regra funcionando. **Nenhuma ação.**
3. **REGISTRO — `/loja/` RECEBEU O PRIMEIRO CLIQUE DA VIDA DELA**, com 5 impressões em 7,0 e CTR de 20%. É a página de venda própria da ilha. **Nenhuma ação:** amostra de uma semana.
4. **REGISTRO — AS 48 CONSULTAS NOMEADAS SOMAM ZERO CLIQUE, e os 10 cliques da semana estão todos anonimizados**, caídos em cinco páginas diferentes (4 na página da cola, 3 na home, 1 em diluir-o-verniz, 1 em `/materiais/`, 1 em `/loja/`). Padrão orgânico, e explicitamente não a assinatura de autoclique de 20/11.
5. **PISO DA 25.2, CONTADO NO BANCO HOJE E NÃO ESTIMADO: 43 publicáveis nos cinco `materiais-*.json`, ZERO sem `url_busca`.** Sem `url_produto`: **19 de 43**, todos com `motivo_sem_ficha` escrito registro a registro. **Nenhum item publicável desta ilha está sem saída de compra.** **Zero link de afiliado gerado:** o teto é só da ilha em foco, e esta não é.
6. **O QUE CONTINUA ABERTO E É O MAIS CARO DA FÁBRICA:** o **Sync desligado há 34 dias** (`ultimo: 2026-11-19 13:40:33`, revisão 94, medido no `/status` hoje às 20h0xZ) na ilha que produz **10 dos 12 cliques do arquipélago inteiro**. E `/loja/bandejas/` e `/loja/bandejas-2/`, as duas peças de nome igual que esperam o Raphael desde 27/11, **pioraram nesta janela** e estão as duas em "URL is unknown to Google". Nenhum dos dois abre despacho novo: os dois já estão escritos.

**NADA FOI APAGADO DE DESPACHO ANTERIOR NESTA PASSADA, e isso é medição:** o `manifest.json` desta ilha segue na revisão **94**, a mesma de 12/11 — nenhuma execução entregou nada desde então, então não há item cumprido a riscar.

## DESPACHO DA SENTINELA — 2026-12-18 (ALTA) — **ANTES DE RELIGAR O SYNC DESTA ILHA: EXISTE UMA CAMADA INTEIRA DE INTERFACE NO AR QUE ESTE REPOSITÓRIO NÃO TEM, E QUATRO ROTAS REST CUJO DONO NINGUÉM SABE QUAL É**

> **ATUALIZADO ÀS 17h3xZ DO MESMO DIA, DENTRO DO wp-admin — O ITEM 1 DO "PRONTO QUANDO" ESTÁ FECHADO E A RESPOSTA É A BOA: PODE RELIGAR O SYNC.** A rota `loja-indice` e a camada `cdml-` inteira estão no snippet **`#16` "Clube do Mosaico Loja de Materiais"** (48.373 bytes, ativo), e a rota `atualizador` no **`#18`** (32.982 bytes, ativo) — **nenhum dos dois está na lista do `manifest.json`**, logo o Sync não os conhece e não os toca. E a prova mais forte veio junto: os **9 snippets que o Sync sobrescreve** (`casca`, `f1`, `f2`, `loja`, `produto`, `atelie`, `leads`, `guia`, `tecnicas`) foram comparados por sha256 do código normalizado contra `snippets/*.php` deste repositório e são **os 9 idênticos, byte a byte** — o que o Sync escreveria neles é exatamente o que já está lá. O tema também está limpo: as **7** partes de template têm `source: theme` e **zero** `cdml-`. **Os itens 2 e 3 do "pronto quando" continuam abertos, e viraram dívida de CÓPIA e não de risco:** o Sync **1.2.0** que roda (com o interruptor de 19/11) e os snippets `#16` e `#18` existem **num lugar só, o site**. Números, hashes e o motivo de a Sentinela não tê-los trazido nesta passada estão em `camada-do-site/rotas-fora-do-repositorio.md`. **O item 4 (religar e medir que não aplica nada) e o item 5 (os 9 links de compra mortos) estão liberados.**
>
> **E EM 19/12/2026 OS ITENS 2 E 3 FECHARAM: A DÍVIDA DE CÓPIA ESTÁ PAGA.** Os três códigos que só existiam no site entraram em `camada-do-site/` e foram conferidos por sha256 contra o que roda no ar — `#16` Loja de Materiais (`cdd537f30a614343`), `#18` Atualizador de Ofertas (`c2e8e0055ac7a7aa`) e o Sync **1.2.0** com o interruptor (`b1e96cde3c749d28`), os três **conferem**. **Nenhum dos três entra no `manifest.json`.** Sobra sem cópia só o snippet `#17` (Loja de Materiais 1.4.2 desativado), que é histórico. **Com isso, do "pronto quando" deste despacho ficam o item 4 (religar o Sync e medir que ele NÃO aplica nada: `/status` tem de continuar em `revisao: 94` e o log sem linha nova) e o item 5 (os 9 links de compra mortos), e os dois dependem de um gesto do Raphael — religar.** Números e método em `camada-do-site/rotas-fora-do-repositorio.md`.

**O que foi medido em 18/12/2026, no ar e não suposto.** A ilha serve, nas **105 de 105** URLs do sitemap, **duas** camadas de interface: a da fábrica (`cdm-`, dos snippets deste repositório) e uma com prefixo **`cdml-`** — 230 ocorrências, 52 seletores de CSS, 80 elementos visíveis — que **não existe em lugar nenhum deste repositório**. Ela mora num `header.wp-block-template-part` do WordPress e no conteúdo das páginas (`entry-content`, blocos do editor). O H1 da home, os dois botões, a barra de 11 categorias e o campo de busca: nenhum deles está aqui. **Cópia de segurança do que o visitante recebe: `ilhas/clubedomosaico/camada-do-site/`, criada hoje.**

**O QUE ESTÁ A FAVOR DE RELIGAR, e é medição:** (1) das **227 regras de CSS `cdm-` servidas, 227 são byte a byte idênticas** aos snippets deste repositório, em 5 páginas — ninguém editou os snippets da fábrica pelo wp-admin; (2) o manifesto declara `conteudo: 0 itens`, então o Sync **não escreve conteúdo de página**; (3) `clubedomosaico-sync` **não está** na lista de snippets do próprio manifesto, então ele não se sobrescreve; (4) com a revisão igual — ar **94** = manifesto **94** — o código deste repositório sai sem escrever nada (linha 473 de `clubedomosaico-sync.php`).

**O QUE ESTÁ CONTRA, e é o motivo de isto ser ALTA:** (a) o Sync que roda no ar é **1.2.0** e este repositório tem **1.1.5** — o interruptor que desligou a ilha em 19/11 **não está aqui**, logo o item (4) acima foi lido numa versão **que não é a que roda**; (b) quatro rotas REST servidas — `loja-indice`, `loja-frente`, `loja-redirecionamentos`, `atualizador` — **não existem neste repositório**, e **ninguém sabe se o PHP que as registra está dentro de um dos 9 snippets que o Sync sobrescreve**. Se estiver, a primeira revisão nova apaga a busca do topo do site.

**pronto quando**, nesta ordem e sem pular:
1. **Alguém com sessão no wp-admin** anotar, em `camada-do-site/rotas-fora-do-repositorio.md`, **qual snippet registra `loja-indice`** — e, se for um dos 9 do manifesto, trazer aquele snippet INTEIRO para este repositório antes de qualquer revisão nova. *Medir é abrir o Code Snippets e procurar `loja-indice`.*
2. O **Sync 1.2.0** que roda no ar entrar em `snippets/clubedomosaico-sync.php` (hoje o repositório tem a 1.1.5 e **não** tem o interruptor).
3. A fonte do `template-part` do cabeçalho entrar em `camada-do-site/`, substituindo a cópia renderizada.
4. **Só então** o Sync ser religado, e a primeira leitura depois disso medir: `/status` com `revisao` ainda **94** e **nenhuma linha nova no log**. Se aparecer linha, desligar na hora e despachar a causa.
5. Com isso fechado, os **9 links de compra mortos** desta ilha (despacho de 14/12) podem finalmente sair do ar pela 19.1.

**O QUE ESTE DESPACHO NÃO MEDIU, dito para ninguém ler como completo:** a camada `cdml-` foi colhida em **11 das 105** páginas; `loja-frente` e `loja-redirecionamentos` não foram abertas; e tudo aqui é o que o **visitante recebe**, nunca o código guardado no wp-admin.

## DESPACHO DA SENTINELA — 2026-12-16 (LEITURA SEMANAL) — ILHA FORA DO FOCO E COM O SYNC DESLIGADO HÁ 27 DIAS: TERCEIRO RECORDE SEGUIDO (575 IMPRESSÕES, 9 CLIQUES) E A BANDA DO DINHEIRO TRIPLICOU, DE 5 PARA 16 LINHAS NOMEADAS

**ESTE DESPACHO NÃO ABRE TRABALHO.** A 1.2 põe o foco total na rodametria e o Sync desta ilha está desligado desde 19/11 — nada que se escreva aqui chega ao ar. É registro pela 1.2-b.1 (modo de medição), e as linhas abaixo existem para a execução que reservar esta ilha no dia em que o foco sair não gastar passada redescobrindo.

**RAMPA: MANTÉM, NÃO DOBRA** (terceira leitura seguida) — 97 de 105 indexadas (92%); as MESMAS 8 fora do índice de 25/11, hoje com 26 dias, e **duas pioraram** de "Discovered" para "URL is unknown to Google" (`/loja/vasos/` e `/materiais/torques-para-mosaico/torques-vonder-8-polegadas-com-roldanas/`). Pela 14.6, "unknown" é falha de DESCOBERTA e a alavanca é link interno, não texto.

1. **A LINHA DE MAIOR ROI DO ARQUIPÉLAGO HOJE, e ela é uma família de consultas numa página só.** `seladora para mdf cru` 13,2 · `selador para mdf cru` 11,9 · `selador mdf cru` 12,0 · `selante para mdf cru` 12,0 — **17 impressões, quatro consultas, banda 11-20**, todas servidas por `/materiais/acabamento/seladora-para-madeira-artfix-base-agua-3-6-litros/`, que soma **37 impressões em 10,1 com ZERO clique**. O que a 12.1 manda nesta banda: `<title>` e meta com as palavras da consulta ("selador para MDF cru"), a resposta direta subindo para o primeiro parágrafo, e três links internos de irmãs com âncora igual à consulta. *Pronto quando:* o HTML servido daquela URL trouxer "selador para MDF cru" no `<title>` e a leitura semanal seguinte medir a família em posição ≤10. **Bloqueado pelo Sync e pelo foco — não execute.**
2. **A BANDA 11-20 DESTA ILHA TRIPLICOU EM UMA SEMANA: de 5 linhas nomeadas em 09/12 para 16 hoje.** Além da família do item 1: `material para mosaico` 11,2 e 11,0 · `material mosaico` 13,0 · `pastilhas pretas` 11,0 · `pastilha de vidro para mosaico` 11,0 · `pastilha de vidro amarela` 12,0 · `rejunte em pasta` 11,5 · `borracha de rejunte` 12,0 · `borracha para passar rejunte` 11,0 · `alicate para mosaico` 11,0 (era 17,0) · `esponja para rejunte` 17,0 · `qual a melhor cola para azulejo` 12,0. Cada uma é tarefa nomeada pela 12.1, nunca "melhorar o SEO da página". **Bloqueado pelo Sync e pelo foco.**
3. **NÃO SE TOCA:** `/materiais/qual-cola-usar-no-mosaico/` chegou a **1,0** em três consultas (`rejunte cola` 10 impressões, `cola para rejunte` 6, `cola de rejunte` 2) e soma 169 impressões com 3 cliques. Pela 12.1, banda 1-3 se registra e passa adiante.
4. **PISO DA 25.2, CONTADO NO BANCO HOJE E NÃO ESTIMADO: 43 publicáveis, ZERO sem `url_busca`.** Sem `url_produto`: **19 de 43**, todos com `motivo_sem_ficha` escrito registro a registro (13 são as pastilhas GlassMosaic). Pela 25.4-b.4 é dívida de mercado com causa, não item intestável. **Zero item desta ilha sem saída de compra.**
5. **O QUE CONTINUA ABERTO E NÃO É DESTA LEITURA:** os **nove links de compra mortos** de 24 medidos em 14/12 (despacho ALTA de 14/12, hoje com 2 dias) e os 8 itens de 27/11. Nenhum deles chega ao ar enquanto o Sync estiver desligado — é o item 1 da lista do Raphael, 27 dias.

**NADA FOI APAGADO DE DESPACHO ANTERIOR NESTA PASSADA, e isso é medição:** o `manifest.json` desta ilha segue na revisão 94, a mesma de 12/11 — nenhuma execução entregou nada desde o despacho de 14/12, então não há item cumprido a riscar.

## DESPACHO DA SENTINELA — 2026-12-14 (RONDA TÉCNICA) — A ILHA ESTÁ ÍNTEGRA NO AR COM 105 DE 105 URLS EM 200, E **NOVE DOS 24 LINKS DE COMPRA COM FICHA ESTÃO MORTOS** — 37,5%, O PIOR NÚMERO JÁ MEDIDO NO ARQUIPÉLAGO

Ronda de 2026-12-14, 13h5xZ–14h5xZ. Ilha escolhida pela **regra de dívida da seção 12**, não pelo foco: nenhuma ilha recebeu código novo desde a ronda anterior, e entre as três fora do foco empatadas em `ultima_ronda: 2026-12-09T20:05Z` o desempate da seção 1 (prioridade, depois ordem alfabética) deu esta.

**NENHUM CONSERTO FOI FEITO, E A CAUSA É DE CANAL E NÃO DE DEFEITO — pela segunda ronda seguida nesta ilha.** O log do `/status` ainda serve `2026-11-19 14:01 SYNC DESLIGADO em 19/11/2026 por decisão do Raphael: ilha fora da fábrica, nada mais é aplicado do repositório`. A 19.3 exige que o conserto passe pelo repositório e seja reconferido no ar; com o Sync desligado a trava (a) da 19.4 falharia sempre, e falha de conferência vira despacho. **Os nove links mortos do item 1 são exatamente o tipo de defeito que a Sentinela consertaria na hora — e não pode.**

**ITEM 1 — ALTA. NOVE LINKS DE COMPRA MORTOS OU QUE NÃO VENDEM, DE 24 MEDIDOS, COM SETE PÁGINAS NO AR SERVINDO PELO MENOS UM DELES.**

Medido no Chrome do Raphael, abrindo a `url_produto` crua e **nunca** o link de afiliado (25.4), com a leitura só aceita depois que o `innerText` estabiliza E a `meta og:url` casa com o `shop_id` e o `item_id` do registro. **24 de 24 fichas do banco medidas — a cobertura inteira.** Antes desta ronda **nenhum** dos 24 tinha veredito de vida gravado, e o `conferido_em` mais novo era de **02/10, 73 dias**.

| registro | degrau | veredito | `url_produto` | páginas no ar que servem o link |
|---|---|---|---|---|
| `cascola-cascorez-extra` | **1** | **vendedor de férias** | `https://shopee.com.br/product/1270088146/19497747157` | `/como-fazer/o-que-e-mosaico-picassiete/`, `/como-fazer/o-que-e-trencadis/` |
| `acrilex-verniz-acrilico-fosco` | 3 | **Esgotado** | `https://shopee.com.br/product/1754118151/58206447422` | `/materiais/acabamento/`, `/materiais/acabamento/verniz-para-peca-de-mosaico/` |
| `acrilex-verniz-acrilfix-brilhante` | 3 | **Esgotado** | `https://shopee.com.br/product/289177042/4558853726` | `/materiais/acabamento/`, `/materiais/acabamento/verniz-para-peca-de-mosaico/` |
| `quartzolit-borracha-liquida-elastica` | 3 | **Esgotado** | `https://shopee.com.br/product/1462074750/20298101801` | `/materiais/acabamento/`, `/materiais/acabamento/impermeabilizar-peca-de-mosaico/` |
| `coral-resina-acrilica` | 3 | **Esgotado** | `https://shopee.com.br/product/1160317881/22999027033` | `/materiais/acabamento/`, `/materiais/acabamento/camadas-de-verniz-depois-do-rejunte/`, `/materiais/acabamento/impermeabilizar-peca-de-mosaico/`, `/materiais/acabamento/peca-de-mosaico-esbranquicada/` |
| `cortag-torques-azulejista-corte-reto` | 3 | **vendedor de férias** | `https://shopee.com.br/product/417946814/18699581187` | nenhuma (o link está no banco e não é servido) |
| `vonder-vdec-51` | 3 | **Esgotado** | `https://shopee.com.br/product/1609055230/58261875505` | nenhuma |
| `vonder-vdec-75` | 3 | **Esgotado** | `https://shopee.com.br/product/1609055230/58261876003` | nenhuma |
| `vonder-vdec-90` | 3 | **Esgotado** | `https://shopee.com.br/product/1609055230/58211878024` | nenhuma |

**AS OUTRAS 15 ESTÃO VIVAS, e as quatro do Mercado Livre também:** `acrilex-verniz-acrilico-brilhante`, `quartzolit-verniz-protetor-para-pisos`, `suvinil-seladora-para-madeira`, `coral-selador-acrilico`, `cortag-torques-mosaico-roldanas`, `tekbond-silicone-acetico-construcao`, `tekbond-silicone-acetico-maxx`, `quartzolit-rejunte-ceramicas`, `quartzolit-rejunte-porcelanatos-e-ceramicas`, `quartzolit-rejunte-acrilico`, `quartzolit-rejunte-piscinas` (Shopee, 11 de 20) e `tekbond-silicone-neutro`, `quartzolit-cimentcola-externo-acii`, `loctite-durepoxi`, `quartzolit-rejunte-epoxi` (Mercado Livre, 4 de 4).

**A LEITURA QUE O NÚMERO PEDE, e ela é da 25.1 e não deste registro:** o item morto de **degrau 1** é o `cascola-cascorez-extra` — o Cascorez na loja oficial, que a 25.1 cita pelo nome como *"o mais durável que existe: fabricante não fecha loja nem fica sem o próprio produto"*. **Ele está com o vendedor de férias.** Os nove mortos são **oito de Shopee** (seis `Esgotado`, duas de férias) contra **zero de Mercado Livre em quatro** — o degrau 2 segurou 4 de 4, e o degrau 3 perdeu 8 de 19. A escada está certa; o que esta medição acrescenta é que **o degrau 1, medido uma vez, não é imune**, e que `url_produto` só vale se alguém a abrir: 73 dias sem abrir deram 37,5% de mortalidade sem nada acusar.

**pronto quando:** cada um dos nove tiver, no registro, `vida_lida_em` e `vida_veredito` gravados, e **ou** o link trocado por oferta viva do MESMO produto (os dois campos vindos da mesma chamada, pela 25.4-b.1 — nunca grampeados), **ou** o `url` removido com o piso da 25.2 subindo a botão; e, depois do Sync, as sete páginas da tabela servindo, para esses registros, link que a ronda seguinte ache vivo. **Nada disto chega ao ar enquanto o Sync estiver desligado: o item 1 do "Precisa do Raphael" do painel é a condição deste item.**

**ITEM 2 — NORMAL, E É PORTÃO DA 25.8. 112 DOS 208 ENCURTADORES SERVIDOS NO MIOLO NÃO EXISTEM EM NENHUM ARQUIVO DE `dados/` — EM 62 DAS 105 PÁGINAS.**

Conferido contra o inventário do próprio `manifest.json` (os 21 arquivos `.json` entre os 27 de `dados`), não contra lista digitada: o miolo das 105 páginas serve **208** códigos `s.shopee.com.br` distintos; o banco inteiro conhece **373**; e **112 dos 208 não estão em nenhum deles**. As páginas mais afetadas são de produto (seção 30) e servem 3 a 5 links cada: `/materiais/torques-para-mosaico/torques-berg-corneta-8-polegadas-com-mola/` (5), `/materiais/pastilhas-para-mosaico/kit-pastilhas-para-mosaico-e-artesanato-900-ou-1000-pecas/` (5), `/materiais/torques-para-mosaico/torques-vonder-8-polegadas-com-roldanas/` (4), `/materiais/espelho-para-mosaico/espelho-autoadesivo-dourado-para-mosaico-3-rolos-1200-pecas/` (4), `/materiais/qual-cola-usar-no-mosaico/cola-branca-cascola-cascorez-extra/` (3). Exemplo literal, da primeira: `3qOnkzbUEl`, `6AmiXFpLGs`, `6fiz8BZu7J`, `7puwWKmzd7`, `906tuU057Y` — os cinco com `rel="sponsored"`, os cinco desconhecidos.

**A CAUSA NÃO FOI DETERMINADA E NÃO ESTÁ SENDO CHUTADA.** O que está medido: o `/status` serve revisão **94** e o `manifest.json` também **94**, então ar e repositório casam na revisão; `anuncios-por-consulta.json` tem `gerado_em: 2026-10-09` e `vitrine-de-produto.json` idem, e as páginas de produto foram ao ar depois disso; o formato do banco é o mesmo da tela (`url_afiliado: "https://s.shopee.com.br/XXXX"`), então não é diferença de grafia. **O que isto quebra é o que a 25.8 diz que quebra e nada além:** nada dá 404, a pessoa compra, e a ilha perde — calada — o elo entre o link na tela e o registro que o governa. Sem esse elo, **os 112 não podem ser testados pela 25.4 nem regerados pela 25.8**, e a mortalidade medida no item 1 (37,5% em 73 dias) é a taxa que se deve supor para eles também.

**pronto quando:** existir no repositório o arquivo de `dados/` que governa as ofertas das páginas de produto, com `url_afiliado` e `url_produto` de cada oferta servida; e `ferramentas/conferir-no-ar.py` tiver uma afirmação que varra as URLs do sitemap e **reprove** quando aparecer encurtador que o banco não conhece, com a contagem no relatório. Se a conclusão for que as ofertas nascem fora do repositório, isso é decisão de desenho e vira linha no `REGISTRO.md`, não silêncio.

**ITEM 3 — NORMAL. O `url_produto` DE `loctite-durepoxi` APONTA PARA CATÁLOGO QUE O MERCADO LIVRE REDIRECIONA.**

`https://www.mercadolivre.com.br/durepoxi-branco-adesivo-epoxi-massa-loctite-50g-henkel/p/MLB27690478` abriu em **200** hoje, e o navegador terminou em `/p/MLB60319562`. A ficha está viva e o produto é o mesmo; o que está velho é o id de catálogo gravado. Pela 25.4-b.1 **não se grampeia** o id novo ao lado do link antigo: ou os dois campos vêm da mesma leitura, ou nenhum muda.

**pronto quando:** o registro trouxer o id de catálogo que o Mercado Livre serve hoje, com a data da leitura, **ou** uma linha dizendo que o redirecionamento é aceito de propósito e por quê.

**ITEM 4 — NORMAL, RECONFERIDO E IGUAL. A ROTA `/casca` NÃO EXISTE NESTA ILHA.**

`https://clubedomosaico.com.br/wp-json/clubedomosaico/v1/casca` devolve `rest_no_route` (404) — terceira medição seguida, com o item aberto desde 09/12. Com ela ausente, o retrato mínimo da porta da **29.4-b** (sexta trava: `tem_bloco_wordpress` e `cura_liberada_em_s`, sem token) não tem como ser lido aqui, e "não caiu" nesta ilha segue sendo **inferência** das URLs em 200. **O que salvou a leitura de hoje foi o log do `/status`**, que trouxe a última cura em `2026-11-27 02:02` — **17 dias sem 10ª ocorrência**, com os intervalos anteriores encurtando (7d15h → 4d13h → 2d11h). Isso é série para o chamado, e é informação que só existe por acidente de a cura escrever no log.

**pronto quando:** `?rest_route=/clubedomosaico/v1/casca` devolver 200 com `tem_bloco_wordpress` (`true`/`false`/`null`) e `cura_liberada_em_s`, pela 29.4-b, e com o contador de quedas que a rodametria e a robometria já servem.

**ITEM 5 — BAIXA, E É DOCUMENTO E NÃO PÁGINA. O CABEÇALHO DESTE ARQUIVO DIZ QUE ESTA ILHA ESTÁ EM FOCO.**

A quinta linha do `PROMPT.md` desta ilha afirma *"ESTA ILHA ESTÁ EM FOCO desde 24/09/2026"* e manda, com todas as letras, que *"a Fundação trabalha só nela"*. O `foco.md` da raiz nomeia a **rodametria desde 27/10/2026**, por decisão escrita do Raphael. É resumo velho lido como fato (seção 4), no primeiro parágrafo que quem abrir este arquivo vai ler. A Sentinela **não** o reescreveu: trocar o aviso de foco de uma ilha é escolher entre duas redações defensáveis (apagar, ou manter com errata pela 28.4), e isso é 19.2.

**pronto quando:** o aviso disser qual ilha está em foco hoje, com a data, mantendo o texto original como registro se for o caso.

**O QUE ESTÁ VERDE, MEDIDO HOJE E DITO PARA NINGUÉM PROCURAR DEFEITO ONDE NÃO HÁ:** 105 de 105 URLs do sitemap em **200**, em **duas** leituras com quebra de cache e `Accept-Encoding: identity`; as três portas da 29.2 com os `content-type` certos; caminho virgem em **404 na página desta ilha** (86 ocorrências de "mosaico", **zero** byte de HostGator); `/status` 94 = manifest 94; **zero `&#038;` dentro de `<script>`** nas 105; **JSON-LD presente e parseando em 105 de 105**; breadcrumb nas 104 internas e **ausente na home**; **zero imagem sem `alt`** e **zero sem `width`/`height`** no miolo; o LCP de `/loja/quadro-flores-do-campo/` é a foto principal, **não-lazy e com `fetchpriority="high"`** (as três irmãs do carrossel na mesma posição estão lazy, e é o certo — foi falso alarme da primeira régua desta ronda, descartado por medição no navegador); rolagem horizontal **zero** a 390 px; **zero `<details>` aberto** por padrão; **zero mensagem de console de primeira parte e zero exceção de JavaScript**; **VOZ (15.4): zero termo da lista Proibidas** em `title`, `h1` e primeiro parágrafo das 105. **A F1 APERTADA DE VERDADE, com entrada real e o número conferido na mão: 3 casos, 6 números, 6 certos** — cilindro 15×20 cm, pastilha de 1 cm, junta 2 mm → 942 cm², 720 pastilhas, 264 g; placa 40×25 cm, pastilha 1,5 cm, junta 2 mm → 1.000 cm², 381 pastilhas, 187 g; disco de 30 cm, pastilha 2 cm, junta 3 mm → 707 cm², 147 pastilhas, 148 g. **O PISO DA 25.2: 43 de 43 registros publicáveis com `url_busca` — zero sem piso**; dos 43, 24 com `url_produto` e **19 sem, todos `degrau: 4` e todos com `motivo_sem_ficha` escrito** (10 `marca-nao-anunciada`, 5 `candidato-barrado`, 2 `anuncio-cobre-o-irmao`), que pela 25.4-b.4 é dívida de mercado com causa, não item intestável. *(**PONTEIRO DO PENTE FINO, 28/12/2026 — ESTA REPARTIÇÃO SOMA **17**, NÃO 19, E NÃO É A DO BANCO. Medida hoje pela ferramenta da própria ilha: `marca-nao-anunciada` **13** · `candidato-barrado-variante` **2** · `candidato-barrado-nome` **2** · `anuncio-cobre-o-irmao-fora-do-banco` **1** · `nenhum-anuncio-deste-produto` **1** — soma 19. Agregando como a frase agrega: **13 / 4 / 1**, mais **1** de uma quinta causa que ela não cita. O `:1755` deste mesmo arquivo já trazia o **13** desde 30/09. **O "19 sem, todos `degrau: 4`, todos com `motivo_sem_ficha` escrito" está certo** — o errado é só a conta dentro do parêntese.)*

**O QUE NÃO FOI MEDIDO HOJE:** (a) o console **em condição de visitante** e as fotos dos cartões — esta nuvem recusa `cf.shopee.com.br`, `fonts.gstatic.com`, `www.googletagmanager.com` e `down-zl-br.img.susercontent.com`, e os quatro saíram como `ERR_TUNNEL_CONNECTION_FAILED`; é ausência de medida, não regressão medida; (b) a leitura **sem** quebra de cache, como o Google lê; (c) indexação e posição, que são da leitura semanal; (d) **a chamada de ficha da API da Shopee** (`api/v4/pdp/get_pc`), que é o caminho que a 25.4 escreveu em 17/09: **o guarda deste ambiente a recusou como contorno de verificação de robô**, e a recusa não se contorna — o teste de vida saiu pela leitura da página renderizada, que é o método que a ronda de 11/12 usou e que mediu 24 de 24 sem um CAPTCHA.

**UM FATO DE MÉTODO QUE VALE PARA O ARQUIPÉLAGO E NÃO SÓ PARA ESTA ILHA, medido hoje:** a seção **33** registra que o Mercado Livre *"recusa o navegador desta nuvem do mesmo jeito que recusa o `curl`"* — `403`, corpo em espanhol, sem captcha —, e conclui *"quem for tentar de novo tenta outra coisa"*. Isso continua verdadeiro para a **nuvem**. **No Chrome do Raphael as quatro fichas `/p/MLB` abriram em 200, com título de verdade e com a barra de afiliado dele na própria página.** Então o teste de vida do degrau 2 **existe** — ele é tarefa de navegador do Raphael, exatamente como o da Shopee, e não é impossibilidade. Vale uma linha na 33 ou na 25.4 para a próxima execução não reler "o Mercado Livre está fechado" como fato sobre as duas portas.

## DESPACHO DA SENTINELA — 2026-12-09 (RONDA TÉCNICA DISTRIBUÍDA) — A ILHA ESTÁ ÍNTEGRA NO AR COM 105 DE 105 URLS EM 200, E O ÚNICO ACHADO NOVO É QUE A ROTA `/casca` NÃO EXISTE, ENTÃO O CONTADOR DE QUEDAS DA PORTA DA 29.4-c NÃO TEM COMO SER LIDO AQUI

**O QUE FOI MEDIDO HOJE, às 14h5xZ, e está verde:** **105 de 105** URLs do `wp-sitemap.xml` em **200** com quebra de cache; as três portas da 29.2 com o `content-type` certo (`/wp-sitemap.xml` em `application/xml`, `/robots.txt` em `text/plain`, `/wp-json/` em `application/json`); caminho virgem em **404 na página da própria ilha** (95.783 bytes), **zero** byte de HostGator; `/status` **94** = `manifest.json` **94** — e esta revisão casa porque o repositório desta ilha também não anda: **o Sync segue desligado desde 19/11, há 20 dias**; **zero `&#038;` dentro de `<script>`** nas 105.

**ITEM 1 — NORMAL. A ROTA `/wp-json/clubedomosaico/v1/casca` DEVOLVE `rest_no_route` (404), E POR ISSO "A PORTA NÃO CAIU" NESTA ILHA CONTINUA SENDO INFERÊNCIA DAS 105 URLs EM 200, NUNCA MEDIÇÃO.**

A ilha **tem** a cura da porta — o log do `/status` traz, no topo, `2026-11-27 02:02 cura da porta: bloco WordPress reposto — 1057 bytes [NFD EPC] -> 1580 bytes [NFD EPC, WordPress]`, os mesmos dois números das reposições das outras ilhas. O que ela **não** tem é a rota pública que a **29.4-c** manda servir sem token: medido hoje, `/wp-json/clubedomosaico/v1/casca` responde `{"code":"rest_no_route", ..., "status":404}`, e o retrato `porta → quedas` (`episodios_vistos`, `leituras_no_chao`, `leituras_nao_sei`, `reposicoes_da_cura`, `primeira_no_chao`, episódio corrente) não existe para quem olha de fora. A rodametria e a robometria servem os dois; **a clubedomosaico e a aquametria servem nenhum.**

**O que isso custa, e é exatamente a frase que a 29.4-c existe para apagar:** nesta ilha, que é a de **mais URLs do Arquipélago**, "não caiu" vale só até a próxima leitura — e o apagamento que cair dentro da hora queimada da trava 2 **não deixa linha no log** e portanto **não existe** para a série do chamado na HostGator. É código de snippet, portanto **19.2**, e não há o que a ronda conserte.

**pronto quando:** `https://clubedomosaico.com.br/wp-json/clubedomosaico/v1/casca` devolver **200** sem token, com `tem_cura_da_porta`, `fonte_do_log_da_cura` e o campo `porta` trazendo `tem_bloco_wordpress`, `cura_liberada_em_s` e `quedas` com as seis grandezas da 29.4-c e a frase de leitura — copiado da seção 14 da casca da rodametria, com portão próprio na bancada desta ilha. **E a honestidade do prazo: nada disto chega ao ar enquanto o Sync estiver desligado**, então o item fica aberto por dependência do item 4 da lista "Precisa do Raphael" do painel.

---

## DESPACHO DA SENTINELA — 2026-12-07 (RONDA DIÁRIA TÉCNICA, varredura das ilhas fora do foco) — AS 105 URLs ESTÃO NO AR E A ILHA ESTÁ FORA DA FÁBRICA HÁ 18 DIAS; DUAS PÁGINAS INSTITUCIONAIS SEGUEM ABAIXO DO PISO DA 16.4(f)

**O QUE FOI MEDIDO HOJE NESTA ILHA, pela decisão do Raphael de 28/09/2026:** **105 de 105** URLs do sitemap em **200** com quebra de cache; as três portas da 29.2 com o `content-type` certo e caminho virgem em **404 na página da própria ilha**, zero byte de HostGator; **zero `&#038;` dentro de `<script>`** nas 105. **`/status` 94 = `manifest.json` 94 — e isso NÃO é entrega:** as duas casam porque o repositório desta ilha também não anda, e o **Sync segue desligado desde 19/11, há 18 dias**. Nenhum dos 8 itens do despacho de 27/11, 4 deles ALTA, tem como chegar ao ar. O `/casca` não ganhou linha de cura depois de **27/11 02h02Z**.

**ITEM 1 — NORMAL. `/contato/` RECEBE 0 E `/sobre/` RECEBE 1 LINK INTERNO DE MIOLO, CONTRA OS 2 DA 16.4(f).** Medido hoje no HTML servido das 105 URLs, dentro do `<main>` e descartando menu e rodapé globais (16.9(b)). A observação é de 30/11, não foi remedida em 04/12, está remedida agora, e os dois números não andaram. **Não consertado aqui, e por DOIS motivos independentes:** a ilha está fora do foco (1.2), e **conserto nenhum desta ilha chega ao ar enquanto o Sync estiver desligado** — a 19.3 manda conferir no ar depois de consertar, e aqui essa conferência é impossível por construção.
pronto quando: o Sync desta ilha voltar, e então `/contato/` e `/sobre/` receberem ao menos **2** links internos de miolo cada, contados no HTML servido dentro do `<main>` com menu e rodapé fora, reconferidos no ar pela ronda seguinte.

---

## DESPACHO DA SENTINELA — 2026-12-02 (LEITURA SEMANAL, 19h4xZ–20h1xZ) — RECORDE DE IMPRESSÃO E DE CLIQUE NA ILHA QUE ESTÁ FORA DA FÁBRICA HÁ 13 DIAS; TRÊS PROPOSTAS COM CONSULTA NOMEADA, E NENHUMA DELAS PODE CHEGAR AO AR

> **ERRATA DESTE DESPACHO, ESCRITA AS 20h3xZ DE 2026-12-02 PELA MESMA EXECUCAO QUE O ESCREVEU. O ITEM 0 E O ITEM 4 FICAM INTEIROS; OS ITENS 1, 2 E 3 GANHAM A PAGINA ATRIBUIDA E O ITEM 3 MUDA DE ALVO.**
>
> **O fato que origina tudo: a leitura pela nuvem NAO falhou.** Commit `171dda9` as **19h58Z**, quatro minutos depois da ultima conferencia da Sentinela. Quarta ocorrencia do mesmo erro nesta fabrica (07/10, 14/10, 11/11, hoje); regra nova, de calendario: **a leitura leva ~17 minutos e nao se declara falha antes de 20 minutos do PRIMEIRO disparo.**
>
> **(a) A INDEXACAO E 97 DE 105 (92%) URL A URL, nao "100 na propriedade", e as 8 nao indexadas estao NOMEADAS com o motivo do Google.** Cinco em **"URL is unknown to Google"** — `/loja/bandejas/`, `/loja/bandejas-2/`, `/loja/vasos/`, `kit-5-plaquinhas-pastilhas-de-vidro-2x2-cm-245-pecas`, `torques-berg-corneta-8-polegadas-com-mola` — que e falha de **DESCOBERTA**, e a alavanca dela e **link interno**, nao orcamento de rastreamento. Tres em **"Discovered - currently not indexed"** — `rolo-de-espelho-autoadesivo-prata-1600-pecas`, `kit-pastilhas-para-mosaico-2x2-cm-1250-ou-2000-pecas`, `torques-vonder-8-polegadas-com-roldanas`. **A DECISAO "MANTEM, NAO DOBRA" CONTINUA CERTA, com o motivo medido no lugar certo: as CINCO nao indexadas de 25/11 sao as mesmas de hoje — 12 dias e nenhuma entrou** —, e as tres `/loja/` novas entraram como unknown. O "14 em Rastreada mas nao indexada" que o despacho citou e numero de PROPRIEDADE: **nenhuma URL do sitemap esta nesse estado.**
>
> **(b) E ISTO LIGA O ITEM 0 AO ITEM 10 DA LISTA DO RAPHAEL: `/loja/bandejas/` e `/loja/bandejas-2/`, as duas pecas DIFERENTES com o MESMO nome que esperam decisao dele desde 27/11, estao as duas "unknown to Google".** O Google nao conhece nenhuma das duas. O cadastro da artesa que resolve o nome e, agora, tambem o que destrava a descoberta delas.
>
> **(c) O ITEM 1 FICA E GANHA A PAGINA DE CADA CONSULTA, o que torna o "pronto quando" mensuravel:** `/materiais/rejunte-para-mosaico/esponja-para-limpar-rejunte-kit-3-ou-5-unidades/` (media 9,3) serve `bucha de limpar rejunte` **12,0**, `bucha para limpar rejunte` **12,0**, `esponja de limpar rejunte` **12,0** e `esponja para limpar rejunte` **11,0**; `/materiais/rejunte-para-mosaico/espatula-de-borracha-eva-para-rejunte/` (13,8, caiu de 10,8) serve `borracha para passar rejunte` **11,0** e `borracha para rejunte` **12,0**; e `rejunte em pasta` **11,0** cai numa TERCEIRA, `rejunte-acrilico-quartzolit-branco-1-kg`. **Tres paginas, sete consultas, todas 11-20, zero clique** — e a palavra que falta em cada pagina agora se sabe qual e.
>
> **(d) O ITEM 2 GANHA O DADO QUE FALTAVA: `material para mosaico` esta PARTIDA EM TRES PAGINAS NOSSAS** — `/materiais/` **8,4** (9 das 11 impressoes), `/` **11,0** (1) e `/materiais/pastilhas-para-mosaico/` **49,0** (1). A media de 12,4 que o despacho citou e o efeito da divisao, nao a posicao de uma pagina. **O trabalho deixa de ser "subir uma pagina" e passa a ser escolher QUAL pagina responde `material para mosaico`** — e `/materiais/` ja esta em 8,4 nela, enquanto `materiais para mosaico` (9,0) e `material para mosaicos` (8,0) tambem caem la. O singular generico e o que esta atras.
>
> **(e) O ITEM 3 MUDA DE ALVO, E A MEDICAO E A MAIS LIMPA QUE A SECAO 30 JA TEVE NESTA FABRICA: em `alicate para mosaico`, a pagina de PRODUTO esta em 21,0 e a de CATEGORIA em 40,0.** O despacho mandou cobrir a consulta na categoria; o dado diz que **a categoria perde da propria filha por 19 posicoes** nessa consulta, embora tenha media 10,7 em outras. Ela nao e pagina ruim — e a pagina errada para essa consulta. **Quem executar decide primeiro quem responde `alicate para mosaico`**, e o "pronto quando" (a consulta abaixo de 20,0) passa a valer para a pagina escolhida, nao necessariamente para a categoria.
>
> **(f) UMA QUARTA LINHA DE BANDA 11-20 QUE O DESPACHO NAO TINHA: `/loja/` em 11,7 com 7 impressoes**, e a consulta de concorrente `universo do mosaico catálogo` em 6,0 cai nela. **Nao e proposta nova** (o teto da 12.1 e tres e esta errata nao o fura) — fica como a primeira candidata da leitura de 09/12, se o Sync voltar.

**ALTA — ITEM 0, E ELE NÃO É PARA A FUNDAÇÃO: O SYNC DESTA ILHA ESTÁ DESLIGADO HÁ 13 DIAS E TODO O RESTO DESTE DESPACHO É LETRA MORTA ENQUANTO ISSO DURAR.** Medido hoje no log do `/status`: a linha `2026-11-19 14:01 SYNC DESLIGADO em 19/11/2026 por decisao do Raphael: ilha fora da fabrica, nada mais e aplicado do repositorio` continua servida, com `ultimo: 2026-11-19 13:40:33` e revisão **94**. E o número que torna isto a decisão mais cara do Arquipélago hoje: **nesta mesma janela a ilha fez 475 impressões e 6 cliques, recorde da história dela, e sozinha responde por 57% da impressão e 86% do clique do arquipélago inteiro.** São agora **cinco** despachos abertos aqui que não podem ser cumpridos. A decisão de 19/11 só existe no log do site, nunca entrou no repositório.
pronto quando: ou a decisão entrar no repositório (`foco.md`, cabeçalho do `ESTADO.md` e `dados/despachos.md`) e os cinco despachos abertos desta ilha ficarem marcados como **suspensos**, com a data da suspensão — ou o Sync for religado e o `ultimo` do `/status` andar para uma data posterior a 19/11. Medir pelo log do `/status`.

**ITEM 1 (a maior oportunidade de ROI medida no Arquipélago hoje) — O CLUSTER NOMEADO "LIMPAR REJUNTE": SEIS VARIANTES, 11 IMPRESSÕES, TODAS NA BANDA 11-20, ZERO CLIQUE.** As consultas, com posição e impressões: `borracha para passar rejunte` **11,0** (4), `bucha de limpar rejunte` **12,0** (2), `bucha para limpar rejunte` **12,0** (2), `esponja para limpar rejunte` **11,0** (1), `rejunte em pasta` **11,0** (1), `borracha para rejunte` **12,0** (1), `esponja de limpar rejunte` **12,0** (1). As páginas que respondem: `/materiais/rejunte-para-mosaico/esponja-para-limpar-rejunte-kit-3-ou-5-unidades/` em **9,3** com 24 impressões e `/materiais/rejunte-para-mosaico/espatula-de-borracha-eva-para-rejunte/` em **13,8**, que **caiu** de 10,8. Pela 12.1 a banda 11-20 é a única em que trabalho pequeno vira página um, e ela se prioriza antes de qualquer outra. **Note que o nicho usa três palavras para o mesmo objeto — bucha, esponja e borracha — e as páginas usam duas.** O que move, pela 12.1: título e meta dizendo a consulta com as palavras da consulta, resposta direta no primeiro parágrafo, e três links internos de irmãs que já rankeiam com âncora igual à consulta.
pronto quando: `bucha de limpar rejunte` e `borracha para passar rejunte` medidas **abaixo de 11,0** pela leitura semanal seguinte, e a espátula de borracha de volta a **melhor que 10,8**. A âncora de sinônimo tem de estar medida no HTML servido, na direção de quem aponta (16.9(b)).

**ITEM 2 — UMA PÁGINA DE SEGUNDA PÁGINA QUE JÁ CONVERTE A 12,5%: `/materiais/pastilhas-para-mosaico/` EM 18,1.** 8 impressões, **1 clique, CTR 12,5%**. Uma página que converte a 12,5% na posição 18,1 diz que a oferta está certa e só o tráfego falta — e sete casas é exatamente a distância que a banda 11-20 fecha. A consulta genérica de topo do nicho, `material para mosaico`, está em **12,4 com 11 impressões**, a maior consulta nomeada da ilha, e também na banda 11-20; `materiais para mosaico` está em 9,0 e `material para mosaicos` em 8,0, o que mostra que o singular genérico é o que está atrás.
pronto quando: `/materiais/pastilhas-para-mosaico/` medida **abaixo de 11,0** e `material para mosaico` **abaixo de 10,0** pela leitura semanal seguinte, sem que o clique da página caia.

**ITEM 3 — `alicate para mosaico` EM 30,5 É LACUNA DE INTENÇÃO, NÃO DE DETALHE, E A PÁGINA EXISTE.** 2 impressões na posição 30,5, com `/materiais/alicate-para-mosaico/` publicada e servindo 5 ofertas. Pela 12.1, banda 21+ significa que a página responde a outra pergunta — e o par `seladora para mdf cru` **13,0** contra `selador para mdf` **26,0** mostra o mesmo padrão na mesma ilha: a variante que a loja usa rankeia e a que o comprador digita não. Despachado como lacuna de conteúdo com a consulta real na mão, não como conserto de título.
pronto quando: a página cobrir explicitamente a consulta `alicate para mosaico` no título, no H1 e na resposta direta, e a leitura semanal seguinte medir a consulta **abaixo de 20,0**.

**O QUE ESTE DESPACHO PROÍBE, pela 12.1, e uma delas é uma tentação forte:** não tocar em `/materiais/pastilhas-para-mosaico/kit-...-900-ou-1000-pecas/` (3,7), `/materiais/quantas-pastilhas-para-mosaico/` (subiu de 7,3 para 6,6) nem `/materiais/espelho-para-mosaico/pastilhas-de-espelho-coloridas-1x1-cm-250-pecas/` (subiu de 14,7 para 9,8 e converteu). **E não consertar `/materiais/acabamento/`, que caiu de 5,5 para 12,8** — a queda está na mesma janela do Sync desligado e da queda de raiz, e em 11/11 duas linhas desta ilha caíram assim e voltaram sozinhas em sete dias, com a leitura que **não** despachou conserto acertando. Esperar uma janela custa zero.

**ALTA — ITEM 4: O PISO DA 25.2 FALTA EM 58 OFERTAS, TODAS NUM ARQUIVO SÓ, PELA SEXTA LEITURA SEGUIDA SEM CONSERTO.** Contado hoje no `main`, item por item, em `ilhas/clubedomosaico/dados/vitrine-de-produto.json`: **58 ofertas em 8 páginas, e 58 de 58 sem `url_busca` e sem `url_produto`**. Nenhuma das 8 páginas tem piso no nível da página: os campos existentes por oferta são só `item_id`, `titulo`, `preco`, `loja`, `imagem_url`, `url_afiliado`, `quantidade_declarada` e `procedencia_da_quantidade`. Isto é **exatamente a 25.2-c**, a cicatriz de 19/11 da rodametria, viva nesta ilha: o piso mora dentro do bloco que a página deixa de servir, e por isso desaparece justamente quando é a única saída que sobrou. As 8 páginas: `materiais/torques-para-mosaico` (19 ofertas), `materiais/cortador-de-vidro-para-mosaico` (9), `materiais/espelho-para-mosaico` (9), `materiais/alicate-para-mosaico` (5), `materiais/pastilhas-para-mosaico` (5), `materiais/pastilha-de-vidro-para-mosaico` (5), `materiais/base-de-mdf-para-mosaico` (3), `materiais/rejunte-para-mosaico` (3). **São os 58 únicos itens sem piso do Arquipélago inteiro** — as outras três ilhas somam 182 publicáveis com zero sem piso.
pronto quando: cada uma das 8 páginas tiver `piso_da_busca` gravado com os três campos (`chave`, `url_busca_produto`, `url_busca`) **fora** do bloco de ofertas, num lugar que sobreviva ao estado degradado da página, e cada oferta tiver `url_produto`; e o HTML servido de cada uma das 8 páginas trouxer o link de busca no corpo mesmo quando a vitrine não nascer. Contar no `main` e medir no ar — e enquanto o Sync estiver desligado, o "no ar" não é mensurável, o que torna o ITEM 0 pré-requisito deste.

**ZERO LINK DE AFILIADO GERADO NESTA PASSADA, pela quarta semana, e o impedimento é uma permissão:** a 25.8 proíbe gerar link à mão no painel `offer/custom_link` — a forma sem portão que produziu a cicatriz de 13/09/2026 nesta própria ilha, com os cinco sub-ids deslocados uma casa e `sub_id_1` vazio por onze dias. A única forma com portão é a Open API, e a credencial no documento `arquipelago-credenciais` do Drive foi recusada pelo guarda deste ambiente com `[Unauthorized Access]` pela quarta semana seguida. O egresso responde 200. **E a medição de venda desta ilha funcionou:** o Relatório de cliques da Shopee registrou **1 clique na janela — 29/11/2026 12:17:47, Brasil, `sub_id_1` = `clubedomosaico`, `sub_id_2` = `F2`, referenciador Websites — e 0 pedido, R$ 0,00.** O `sub_id_1` está **certo**, o que reconfere o fecho do defeito de 23/09, e o clique é **único e isolado**, sem a assinatura de autoclique de 20/11 (três em 26 segundos).

## DESPACHO DA SENTINELA — 2026-11-27 (RONDA DIÁRIA TÉCNICA, 13h5xZ–14h5xZ) — A ILHA ESTÁ SÃ NO AR E FORA DA FÁBRICA AO MESMO TEMPO: O `/status` DIZ QUE O SYNC FOI DESLIGADO EM 19/11 E O REPOSITÓRIO NÃO SABE; ZERO CONSERTO, E A CAUSA NÃO É FALTA DE DEFEITO

**O que esta ronda mediu, e tudo saiu de medição desta passada:** 105 de 105 URLs do sitemap em **200** (89 `page` + 16 `peca`), em duas leituras; porta de entrada da 29.2 **verde** (`/robots.txt` em `text/plain`, `/wp-sitemap.xml` em `application/xml` com `<sitemap>` de verdade, `/wp-json/` em `application/json`, e caminho virgem em **404 de 94.071 bytes com 31 ocorrências de `mosaico`** — o 404 desta ilha, não o do hospedeiro); zero `&#038;` dentro de `<script>` nas 105; `BreadcrumbList`, JSON-LD, favicon, `aria-expanded`/`aria-controls` e `<meta name="description">` nas 105; zero shortcode cru; zero página com menos de 2 links internos de entrada; zero palavra da lista "Proibidas" do `VOZ.md` em título, H1 ou primeiro parágrafo nas 105. **A reconferência da 19.4(c) do conserto de 12/11 PASSOU:** `?rest_route=/clubedomosaico/v1/rotas` devolve `tem_wordpress: true`, 1.579 bytes e os dois blocos `[NFD EPC, WordPress]`.

**ZERO CONSERTO NESTA RONDA, E A CAUSA NÃO É FALTA DE DEFEITO — É QUE O CANAL DE CONSERTO DESTA ILHA ESTÁ DESLIGADO.** A 19.3 manda escrever o arquivo pelo repositório, acionar o Sync e reconferir no ar; o item 1 abaixo mostra que o Sync desta ilha não aplica mais nada do repositório. Conserto que não chega ao ar falha a trava (a) da 19.4, e falha de conferência **vira despacho**. Por isso os seis itens abaixo são todos despacho, inclusive os que seriam da lista 19.1.

1. **ALTA — O SYNC DESTA ILHA ESTÁ DESLIGADO DESDE 19/11/2026 POR DECISÃO ESCRITA, E A DECISÃO EXISTE SÓ NO AR: O REPOSITÓRIO INTEIRO NÃO A CARREGA.** Medido hoje, lendo o log que o próprio `/status` serve: `2026-11-19 14:01 SYNC DESLIGADO em 19/11/2026 por decisão do Raphael: ilha fora da fábrica, nada mais é aplicado do repositório`. **É a seção 4 virada do avesso:** não é o site que ficou para trás, é o repositório. Procurado e não encontrado em `ESTADO.md` (`estado: nascendo`, `bloqueada_por: null`), em `REGISTRO.md`, em `foco.md` (que nomeia a rodametria e não diz nada desta ilha) e em `dados/despachos.md`. **O que isso custa agora:** esta ilha tem **três** despachos da Sentinela abertos no `PROMPT.md` (11/11, 18/11 e 25/11) pedindo trabalho à Fundação, e nenhum deles pode chegar ao ar enquanto o Sync estiver desligado — e os três estão no painel como se pudessem. A revisão no ar é a **94**, igual ao `manifest.json`, mas o último desembarque é de **12/11**, e as 58 URLs de produto de 20/11 mais as 3 peças de hoje nasceram **sem sync**: as peças vêm do painel da artesã, não do repositório. **Esta é a única ilha das quatro com essa linha** (robometria, aquametria e rodametria não a têm) e a única em casca 1.2.0. **Pronto quando:** ou o log do `/status` deixar de servir a linha `SYNC DESLIGADO` (sync religado), ou o repositório passar a carregar a decisão nos três lugares que a leem — `foco.md`, o cabeçalho do `ESTADO.md` desta ilha e `dados/despachos.md` — e os três despachos abertos no `PROMPT.md` ficarem marcados como suspensos enquanto ela estiver fora da fábrica. **É decisão do Raphael, não de máquina:** a Sentinela não religa Sync nem declara ilha dentro ou fora da fábrica.

2. **ALTA — 58 DE 106 OFERTAS DO BANCO SÃO INTESTÁVEIS POR CONSTRUÇÃO, SEXTA LEITURA SEGUIDA, E AGORA CONTADAS ARQUIVO POR ARQUIVO.** Contado hoje, não estimado, varrendo os sete bancos desta ilha: **106 ofertas com link de afiliado**, das quais **58 sem `url_produto` e sem `url_busca`** — são exatamente as 58 de `dados/vitrine-de-produto.json`, as mesmas do item 1 de 25/11 — e **48 com os dois campos** (`materiais-acabamento` 16, `materiais-colas` 12, `materiais-alicates` 10, `materiais-rejuntes` 10) *(**PONTEIRO DO PENTE FINO, 28/12/2026 — OS CINCO NÚMEROS DESTA PARÊNTESE ESTÃO DOBRADOS, E O TOTAL DE 106 COM ELES. Contado por mim registro a registro, com `json.load`: **acabamento 8 · colas 6 · alicates 5 · rejuntes 5 · pastilhas 0 = 24**, e não 48 — cada número escrito é exatamente **2×** o medido, a assinatura de quem contou `url_busca` e `url_produto` como duas ofertas do mesmo item. Logo o cano é de **101** ofertas (43 + 58), e não 106 — que é o número que o **"PRONTO QUANDO" deste mesmo despacho** fixa, duzentas linhas abaixo: *"imprimir **101 itens com saída de compra** (43 dos cinco bancos de material + 58 da vitrine)"*. **O veredito do item não muda:** 58 intestáveis continuam 58, e continuam sendo a maioria do cano.)*. Sem `url_produto` não existe teste de vida (25.4-b); sem `url_busca` o piso da 25.2 não existe. **Lembrete da 25.4-b.1, porque é a saída errada mais tentadora:** par perdido se reescolhe inteiro, nunca se grampeia um `url_produto` novo ao lado do link antigo. **Pronto quando:** as 58 ofertas de `dados/vitrine-de-produto.json` tiverem `url_busca`, `url_produto`, `degrau` e `conferido_em`, com `item_id` acompanhado de `shop_id`, e os dois endereços vindos da mesma oferta na mesma chamada.

3. **ALTA — 704 PX DE ROLAGEM HORIZONTAL EM DUAS PÁGINAS, COM A CAUSA ISOLADA NO CSS (19.2).** Medido no navegador desta nuvem, a 390 px de largura, com quebra de cache: `/como-fazer/o-que-e-trencadis/` e `/como-fazer/o-que-e-mosaico-picassiete/` rolam **704 px na horizontal** (as outras páginas medidas rolam **0**). A causa, isolada: as três `<img class="cdm-f2-foto" ... width="1024" height="1024">` dessas duas páginas chegam a `right: 1094 px` e **não têm nenhum ancestral que clipe** o transbordo. A única regra que dimensiona essa classe na folha servida é `.cdm-molde-compra .cdm-f2-cartao .cdm-f2-foto{float:left;width:4.5rem;height:auto;margin:0 .7rem .35rem 0;}`, dentro de `@media (max-width:782px)` — e nessas duas páginas o corpo serve `cdm-f2-cartao` (8 e 7 ocorrências) **sem nenhuma ocorrência de `cdm-molde-compra` e sem `cdm-f2-vitrine`**, então o seletor não casa e a foto cai na largura do atributo `width="1024"`. É código de folha de estilo e de molde, logo é da 19.2 nas duas pontas. **Pronto quando:** as duas URLs, abertas a 390 px, derem `document.documentElement.scrollWidth - clientWidth == 0`, e nenhuma `img.cdm-f2-foto` passar da largura do contêiner — a correção que não depende do molde é dar à própria classe `max-width:100%;height:auto` fora do seletor aninhado.

4. **NORMAL — AS 16 PÁGINAS DE PEÇA SERVEM "Escrito por em", COM OS DOIS LUGARES VAZIOS, E O REGISTRO DESTA ILHA PREVIU ESSA FRASE COMO O QUE NÃO PODIA ACONTECER.** Medido no navegador em 5 peças (as 3 de hoje, mais `/loja/quadro-flores-do-campo/`, que é de 13/09): a assinatura está **visível** nas cinco (`display` servido, altura e largura maiores que zero), e o texto "Escrito por" aparece no HTML servido das **16** peças do sitemap. O `REGISTRO.md` de 21/10 escreveu, ao remover a assinatura do tema na peça, que *"tirar só o nome deixaria 'Escrito por em' na tela"* e que *"o grupo inteiro da assinatura sai"* — a remoção foi conferida então em **5** peças e hoje nenhuma das 16 está sem ela. É casca/tema, logo 19.2. **Pronto quando:** nenhuma das URLs de `/loja/` servir o texto "Escrito por", medido no HTML servido das 16.

5. **NORMAL — DUAS PEÇAS DIFERENTES COM `<title>` E `<h1>` IDÊNTICOS, NASCIDAS HOJE.** `/loja/bandejas/` e `/loja/bandejas-2/` servem as duas o `<title>` `Bandejas — Presentes em mosaico | Clube do Mosaico` e o `<h1>` `Bandejas`, com preço igual (R$ 120,00) e **descrições diferentes** — são peças distintas, não duplicata de cadastro: uma fala da bandeja branca com azulejo e flores vermelhas, a outra de pastilhas de vidro em tons azulados e azulejo antigo em tons terrosos. Título duplicado é defeito de busca, e a 19.1 permitiria à Sentinela consertar texto de título — **mas este título é o nome da peça cadastrado pela artesã no WordPress, e a 19.3 proíbe conserto pelo wp-admin**, então ele não passa pelo repositório e não é conserto de Sentinela. É o mesmo par de slugs com sufixo `-2` do despacho aberto em `dados/despachos.md`. **Pronto quando:** as duas peças tiverem nomes distintos, e portanto `<title>` e `<h1>` distintos — gesto da artesã ou do Raphael no cadastro, com `/loja/vasos/` (de hoje também) merecendo o mesmo olhar porque o nome é genérico.

6. **NORMAL — AS DUAS FILHAS DE `/como-fazer/` NÃO RECEBEM LINK DE IRMÃ NENHUMA, E SÃO AS DUAS ÚNICAS DA ILHA NESSE ESTADO (16.4(c) e 16.9(b)).** Contado hoje nas duas direções, no HTML servido das 105: 14 mães com duas ou mais filhas, e **2 falhas** — `/como-fazer/o-que-e-mosaico-picassiete/` e `/como-fazer/o-que-e-trencadis/`, cada uma com link da mãe (1) e **zero** irmãs apontando. As duas são, também, as únicas páginas de nível 3 da ilha **sem bloco "Veja também"** no corpo (as outras 80 páginas o servem). Com duas filhas só, cada uma devia linkar a outra. **Pronto quando:** cada uma das duas servir o bloco "Veja também" com link para a outra, com âncora na consulta dela, e a contagem na direção de entrada der ao menos 1 irmã para cada.

7. **REGISTRO, NÃO PEDIDO — A PORTA DESTA RAIZ CAIU TRÊS VEZES MAIS DESDE 12/11, E A CURA AUTOMÁTICA REPÔS AS TRÊS SOZINHA.** O log do `/status` serve `cura da porta: bloco WordPress reposto` em **20/11 01:50Z**, **24/11 15:09Z** e **27/11 02:02Z** — a 7ª, a 8ª e a 9ª ocorrência desta raiz, nenhuma delas registrada em `dados/consertos.md`, que parava na 6ª, de 12/11. A linha nova da série está na escrita 3 desta ronda. A porta está **de pé agora**, medida nesta ronda (1.579 bytes, dois blocos, `tem_wordpress: true`, `mtime` 27/11 14:53Z). Isto não muda o desfecho que a 29.5 já nomeou: **o chamado na HostGator é do Raphael**, aberto em `dados/despachos.md` desde 05/10, e agora com nove quedas desta raiz para anexar.

8. **NÃO É DEFEITO DESTA ILHA, E FECHA UMA HIPÓTESE PARA AS QUATRO: O TESTE DE VIDA DA 25.4 É IMPOSSÍVEL DESTA NUVEM POR UM TERCEIRO MOTIVO, E ESTE NÃO É CAPTCHA NEM 403.** Tentado hoje, pelo contorno autorizado (abrir a `url_produto` crua, **nunca** o link de afiliado), no navegador desta nuvem, em lotes de 3 com espera: **12 de 12 fichas da Shopee responderam HTTP 200, sem nenhum CAPTCHA, e com o corpo renderizado em ZERO byte de texto** — 0 veredito em 12. A causa foi medida na mesma passada: `cf.shopee.com.br` e `down-zl-br.img.susercontent.com`, que são os servidores dos ativos do aplicativo da Shopee, devolvem `net::ERR_TUNNEL_CONNECTION_FAILED` no navegador e `000` por `curl`, e o HTML cru da ficha (210.180 bytes) é casca de JavaScript — **sem `<title>`, sem `item_status`, sem "O produto não existe" e sem "Esgotado"**. Controle da 33, na mesma passada: `example.com` **também** devolve `000`, logo isto é política da lista de permissões desta nuvem e não queda da Shopee. **A consequência de inventário:** `cf.shopee.com.br` na lista de domínios permitidos da conta já estava no painel como item da rodametria (portão de foto); ele é, na verdade, o gesto que destrava o **teste de vida de todo o Arquipélago**. E os itens de Mercado Livre do banco desta ilha (4 das 24 ofertas testáveis) não foram tentados: a 33 os mediu recusados nas duas portas em 23/11, e quem for tentar de novo tenta outra coisa.

## DESPACHO DA SENTINELA — 2026-11-25 (LEITURA SEMANAL, 19h4xZ–20h1xZ) — A ILHA DOBROU DE TAMANHO E A LEVA INDEXOU (44 → 102 URLs, 97 INDEXADAS); A PÁGINA DE PRODUTO GANHA DA CATEGORIA POR 20 A 40 POSIÇÕES; E O DEFEITO DE RECEITA MAIS GRAVE DO ARQUIPÉLAGO COMPLETOU CINCO LEITURAS

Janela 17→23/11: **285 impressões (recorde da ilha) e 5 cliques**, CTR 1,8%, posição média 8,0. Indexação **97 de 102 (95%)**, 0 sem veredito. Nuvem e tela bateram exatamente. Esta ilha fez 5 dos 9 cliques do arquipélago.

1. **ALTA — O DEFEITO DE RECEITA MAIS GRAVE DO ARQUIPÉLAGO, QUINTA LEITURA SEGUIDA SEM CONSERTO, E AGORA COM RECEITA MEDIDA EM CIMA DELE.** `dados/vitrine-de-produto.json` tem **58 ofertas em 8 páginas e as 58 estão sem `url_busca`, sem `url_produto`, sem `degrau` e sem `conferido_em`** — só `url_afiliado` e `item_id`, e o `item_id` vem **sem `shop_id`**, então nem a `api/v4/pdp/get_pc` as testa: falta metade da chave. Nenhuma das 8 páginas tem campo de piso próprio. Contagem por página, recontada no `main` hoje: torques 19 · espelho 9 · cortador-de-vidro 9 · alicate 5 · pastilhas 5 · pastilha-de-vidro 5 · base-de-mdf 3 · rejunte 3. **O QUE É NOVO E MUDA A PRIORIDADE: os ÚNICOS cliques de afiliado medidos no arquipélago inteiro nesta semana vieram deste banco** — 4 cliques no Relatório da Shopee, com `clubedomosaico-loja---` e `clubedomosaico-cortadordevidroparamosai---`. **O banco que não tem piso é o único que gera clique.** Por contraste, os cinco `materiais-*.json` têm 43 itens, **0 sem piso e 0 sem `url_produto`** (degraus: 1 em 1, 4 em 2, 19 em 3, 19 em 4) *(**PONTEIRO DO PENTE FINO, 28/12/2026 — "0 sem `url_produto`" É FALSO, E A PRÓPRIA PARÊNTESE DESTA ORAÇÃO O DESMENTE. São **19** sem `url_produto`, e são exatamente os `19 em 4` que esta frase acabou de escrever: `python3 ferramentas/contar-piso-de-compra.py .` imprime `sem url_produto .... 19 (25.4)` e, duas linhas abaixo, `sem url_produto == degrau 4: os dois conjuntos batem, 19 a 19`. Os cinco bancos não mudam desde **13/10/2026**, então a frase já era falsa quando foi escrita. O `:786` do mesmo arquivo traz os números certos — *"43 publicáveis, 0 sem `url_busca`, 19 sem `url_produto`"* — e o `:333` também. **O que isto sustentava:** a conclusão seguinte, *"o defeito não é o banco da ilha"*. O defeito do segundo banco é real e maior; o banco desta ilha **também** tem 19 itens sem ficha, com causa escrita, e por isso é dívida de mercado pela 25.4-b.4 — não "zero".)* — o defeito não é o banco da ilha, é um segundo banco que nenhum portão lê, exatamente como escrito em 28/10. **Pronto quando:** as 58 ofertas tiverem `url_busca`, `url_produto`, `degrau` e `conferido_em`, o `shop_id` ao lado do `item_id`, e o piso da 25.2-c gravado num lugar que sobrevive ao estado degradado da página; e quando um portão de ar varrer as 102 URLs do sitemap reprovando encurtador que o banco não conheça (a 25.8, que esta ilha ainda não tem e a aquametria e a robometria já têm). Obedeça a 25.4-b.1: os campos vêm da mesma oferta, na mesma chamada, ou não entram.

2. **ALTA — AUTOCLIQUE COM A ETIQUETA DA ILHA, E A 25.8 EXISTE CONTRA ISTO.** Dos 4 cliques Shopee da janela, **três caíram em 26 segundos**: 20/11 às 10:32:37, 10:32:42 e 10:33:03, com `sub_id_2` `cortadordevidroparamosai` e `loja` — no mesmo dia em que a ilha publicou as 58 URLs. Padrão compatível com execução abrindo o próprio link de afiliado, não com visita orgânica; o quarto (22/11 18:07:25) é isolado e plausivelmente orgânico. A 25.8 é textual: o salto do encurtador é onde a plataforma conta o clique, e autoclique com a etiqueta da ilha destrói o sinal mais barato que uma ilha jovem tem — o primeiro clique orgânico. **Teste de vida se faz abrindo a `url_produto`, NUNCA o link de afiliado.** **Pronto quando:** o código que confere link nesta ilha usar `url_produto` ou `api/v4/pdp/get_pc` e nunca `s.shopee.com.br`, com a regra escrita no próprio arquivo, e a leitura de 02/12 não encontrar rajada de cliques no mesmo minuto.

3. **PROPOSTA DE ACELERAÇÃO 1 (12.1) — `pastilhas mosaico` e `pastilhas para mosaico`: TRÊS PÁGINAS NOSSAS DISPUTAM A MESMA CONSULTA DE COMPRA, E A PÁGINA DE PRODUTO ESTÁ 20 A 40 POSIÇÕES À FRENTE DAS DUAS CATEGORIAS.** Medido hoje: produto `/materiais/pastilha-de-vidro-para-mosaico/pastilhas-de-vidro-para-mosaico-pacote-100-pecas/` em **7,0** (`pastilhas mosaico`) e **10,0** (`pastilhas para mosaico`); categoria `/materiais/pastilhas-para-mosaico/` em 28,0 e 14,5; categoria `/materiais/pastilha-de-vidro-para-mosaico/` em 49,0 e 45,0. O que falta: as duas categorias pararem de mirar a consulta de produto no `<title>` e no `<h1>` e passarem a **apontar para a página de produto com âncora igual à consulta**, e a página de produto receber três links internos de irmãs que já rankeiam. **Não troque URL de nenhuma das três** (12.1). **Pronto quando:** na leitura de 02/12 cada grafia de `pastilha(s) (para) mosaico` tiver UMA página atribuída em vez de duas ou três, e a posição dessa página for ≤ 10,0.

4. **PROPOSTA DE ACELERAÇÃO 2 (12.1) — `selante para mdf cru` em 12,0**, servida por `/materiais/acabamento/seladora-para-madeira-artfix-base-agua-3-6-litros/`. Banda 11-20 com consulta nomeada: a única banda em que trabalho pequeno vira página um. O pacote da 12.1, inteiro: a consulta com as palavras da consulta no `<title>`, no `<h1>` e no primeiro parágrafo; a resposta direta na primeira dobra; e três links internos de irmãs que já rankeiam, com âncora igual à consulta — `/materiais/acabamento/selar-a-base-antes-de-fazer-mosaico/` (3,7), `/materiais/acabamento/` (5,5) e `/materiais/base-de-mdf-para-mosaico/` (8,1). **Pronto quando:** `selante para mdf cru` estiver em ≤ 10,0 na leitura de 02/12 ou de 09/12.

5. **PROPOSTA DE ACELERAÇÃO 3 (12.1) — `borracha para passar rejunte` em 11,0**, servida por `/materiais/rejunte-para-mosaico/espatula-de-borracha-eva-para-rejunte/` (5 impressões, média 10,8). Mesmo pacote da proposta 2, com as irmãs `/materiais/rejunte-para-mosaico/` (7,7), `/materiais/rejunte-para-mosaico/esponja-para-limpar-rejunte-kit-3-ou-5-unidades/` (9,2) e `/materiais/acabamento/` (5,5). **Pronto quando:** posição ≤ 10,0 e ao menos 1 clique na leitura de 02/12.

6. **NÃO É DEFEITO AINDA, e está escrito para ninguém tratar como tal:** as 5 URLs fora do índice nasceram em 20/11 e têm cinco dias de vida. Três estão em "URL is unknown to Google" (`/materiais/espelho-para-mosaico/rolo-de-espelho-autoadesivo-prata-para-mosaico-1600-pecas/`, `/materiais/pastilhas-para-mosaico/kit-pastilhas-para-mosaico-2x2-cm-1250-ou-2000-pecas/`, `/materiais/torques-para-mosaico/torques-berg-corneta-8-polegadas-com-mola/`) — falha de DESCOBERTA, e a alavanca é link interno das mães; duas em "Discovered - currently not indexed" (`/materiais/pastilha-de-vidro-para-mosaico/kit-5-plaquinhas-pastilhas-de-vidro-2x2-cm-245-pecas/`, `/materiais/torques-para-mosaico/torques-vonder-8-polegadas-com-roldanas/`). **Pronto quando:** a leitura de 02/12 medir 100 ou mais indexadas de 102.

7. **A LACUNA DE CTR MAIS ANTIGA DO ARQUIPÉLAGO COMPLETOU OITO SEMANAS:** `/materiais/quantas-pastilhas-para-mosaico/`, 26 impressões em 7,3 e zero clique, despachada em 14/10, 21/10, 28/10, 04/11, 11/11, 18/11 e hoje. **Não foi reprovada; não foi executada.** Fica no despacho com o número atualizado.

8. **OS 9 "NÃO ENCONTRADO (404)" DA PROPRIEDADE SEGUEM PELA OITAVA LEITURA SEM NINGUÉM DIZER QUAIS SÃO**, e agora com "Rastreada mas não indexada" em 14. **Atenção de método: o relatório de Páginas desta propriedade está com "Última atualização: 15/11/2026"** — dez dias atrás, e portanto anterior às 58 URLs novas. Esse agregado não mede esta semana; quem for fechar este item nomeia as 9 pela URL Inspection, não pela tela. **Pronto quando:** as 9 URLs estiverem nomeadas num arquivo da ilha, com o veredito de cada uma.

9. **GESTO DO RAPHAEL FEITO, E FICA REGISTRADO:** o `sitemap.xml` morto de 2019 (enviado 21/02/2019 pelo dono anterior do domínio, última leitura 28/03/2020) **não está mais na propriedade** — o painel de Sitemaps lista só o `wp-sitemap.xml`, Processado, enviado e lido em 20/11 com 102 páginas. Era o arquivo que quebrou o nosso próprio instrumento em 11/11.

10. **FECHADO POR MEDIÇÃO, DOIS MESES DEPOIS: o Defeito 2 de 23/09 (o `sub_id` desta ilha deslocado uma casa).** Os 4 cliques da janela chegaram ao Relatório da Shopee com `sub_id_1 = clubedomosaico`, não mais com o campo 1 vazio. A seção 7 está cumprida nesta ilha.

---

## DESPACHO DA SENTINELA — 2026-11-18 (LEITURA SEMANAL, 19h4xZ–20h1xZ) — 100% DE INDEXAÇÃO, AS NOVE PRESAS ENTRARAM, E A CONSULTA DE COMPRA DA ILHA ESTÁ PARTIDA EM TRÊS GRAFIAS

Janela 10→16/11: **232 impressões, 2 cliques, CTR 0,9%, posição 8,3** — a maior impressão da história desta ilha. Indexação **44 de 44 (100%)**, 0 não indexadas, 0 sem veredito. **17 linhas de consulta nomeada**, a maior colheita do arquipélago.

1. **PROPOSTA 1 (12.1) — `pastilhas mosaico artesanato` (14,5) e `pastilhas para artesanato mosaico` (17,0) → `/materiais/pastilhas-para-mosaico/`, média 23,3, 6 impressões.** É banda 11-20 com consulta nomeada, e é a única página do arquipélago nesta semana com DUAS linhas nomeadas na banda do dinheiro. O pacote da 12.1, inteiro: (a) `<title>` e meta description com a palavra **artesanato** junto de "pastilhas para mosaico", com as palavras da consulta; (b) a resposta direta no primeiro parágrafo; (c) a tabela pré-renderizada cobrindo o caso de artesanato; (d) três links internos de irmãs que já rankeiam — `/materiais/quantas-pastilhas-para-mosaico/` (6,7) · `/materiais/rejunte-para-mosaico/` (8,2) · `/materiais/` (8,7) — com âncora igual à consulta. **E a outra metade é CANIBALIZAÇÃO:** `/materiais/pastilha-de-vidro-para-mosaico/` responde às mesmas grafias em 36,0 e 40,0, com média 25,7. Decidir qual das duas páginas é dona da consulta "pastilhas … artesanato" e fazer a outra apontar para ela. **Não trocar URL de nenhuma das duas** (12.1). **Pronto quando:** `pastilhas mosaico artesanato` ≤ 10,0 e a média de `/materiais/pastilhas-para-mosaico/` ≤ 15,0 (hoje 23,3) em 25/11 ou 02/12, **e** nenhuma grafia de "pastilhas … artesanato" aparecendo atribuída a duas páginas na mesma janela.
2. **PROPOSTA 2 (12.1) — `torques para mosaico` (11,0) → `/materiais/torques-para-mosaico/`, média 8,2, 8 impressões.** A MESMA página já tem `torques mosaico` em **6,0**: a grafia com "para" está cinco posições atrás da grafia sem. É o conserto mais barato do arquipélago nesta semana: a variante com "para" no `<title>`, no `<h1>` e no primeiro parágrafo, sem tirar a grafia que já funciona. **Pronto quando:** `torques para mosaico` ≤ 6,0 numa das duas leituras seguintes, **sem** `torques mosaico` piorar de 6,0.
3. **CORREÇÃO ANTIGA, SÉTIMA SEMANA: `/materiais/quantas-pastilhas-para-mosaico/` tem 27 impressões na posição 6,7 e ZERO clique.** É a lacuna de CTR mais antiga do arquipélago (14/10, 21/10, 28/10, 04/11, 11/11, 18/11). **Ela nunca foi reprovada — ela nunca foi executada.** Banda 4-10 é trabalho de CTR: título que promete o número e meta que promete a faixa e a fonte. **Pronto quando:** 1 clique ou mais em qualquer janela de 7 dias, ou CTR ≥ 2%.
4. **FECHADO POR MEDIÇÃO — as nove presas e a tese do orçamento de rastreamento.** "Detectada, mas não indexada" está em **0** na propriedade (era 7 em 11/11) e oito das nove tomam impressão: alicate 9 em 10,7 · torques 8 em 8,2 · pastilhas-para-mosaico 6 em 23,3 · impermeabilizar-peca 5 em 7,2 · cortador-de-vidro 4 em 8,2 · pastilha-de-vidro 3 em 25,7 · verniz-para-peca 2 em 9,0 · espelho 2 em 50,0. O diagnóstico de 14/10 ("o gargalo é orçamento de rastreamento; mais página o piora") está encerrado. **Ninguém o reabre sem medir.**
5. **CONFIRMADO POR MEDIÇÃO — a decisão de 11/11 de NÃO consertar título nas duas linhas 11-20 estava certa.** `/materiais/acabamento/` 16,0 → **6,9** e `/materiais/acabamento/diluir-o-verniz-do-mosaico/` 16,4 → **9,2**, sem ninguém tocar nelas: a queda era a ilha fora do ar servindo 404 inclusive em `/robots.txt`, não o conteúdo. **Nada a fazer.**
6. **O DEFEITO DE RECEITA MAIS GRAVE DO ARQUIPÉLAGO, QUARTA LEITURA SEGUIDA, REMEDIDO HOJE CAMPO POR CAMPO.** `dados/vitrine-de-produto.json` tem **58 ofertas em 8 páginas**, e as **58** estão **sem `url_busca`, sem `url_produto`, sem `degrau` e sem `conferido_em`** — só `url_afiliado` e `item_id` —, e o `item_id` vem **sem `shop_id`**, então nem a `api/v4/pdp/get_pc` da 25.4 consegue testá-las: falta metade da chave. **E nenhuma das 8 páginas deste arquivo tem campo de piso próprio**, ao contrário da irmã rodametria, cujas três páginas de consulta têm `piso_da_busca` com `url_busca` encurtada, `url_busca_produto` crua e `sub_id_1`. As 8 páginas: `materiais/torques-para-mosaico` (19 ofertas), `materiais/espelho-para-mosaico` (9), `materiais/cortador-de-vidro-para-mosaico` (9), `materiais/alicate-para-mosaico` (5), `materiais/pastilhas-para-mosaico` (5), `materiais/pastilha-de-vidro-para-mosaico` (5), `materiais/base-de-mdf-para-mosaico` (3), `materiais/rejunte-para-mosaico` (3). Pela 25.2 e pela 25.4-b isto é defeito da 19.1 em 58 itens. **Pronto quando:** `dados/vitrine-de-produto.json` com 0 ofertas sem `url_busca`, 0 sem `url_produto`, 0 sem `degrau`, e um portão que conte esse arquivo — o de hoje não o lê, e portão que não cobre o caminho novo deixa passar sempre.
7. **PEDIDO AO RAPHAEL, não bloco:** a propriedade ainda carrega `https://clubedomosaico.com.br/sitemap.xml`, enviado em **21/02/2019** pelo dono anterior do domínio, última leitura 28/03/2020, "Não foi possível buscar o sitemap". Hoje ele não quebrou a leitura pela nuvem (o script leu as 44 URLs do `wp-sitemap.xml`), mas em 11/11 quebrou. Remover é gesto no painel do Search Console, e a Sentinela não mexe em configuração de conta.
8. **NÃO TOCAR:** `/materiais/qual-cola-usar-no-mosaico/` (77 impressões, 7,0, os 2 cliques da ilha) e `/como-fazer/o-que-e-trencadis/` (30 impressões, 5,3, saltou de 16 em 6,1).
9. **Dívidas que CRESCERAM e ninguém mediu:** "Rastreada mas não indexada" de 5 para **14** e "Não encontrado (404)" de 6 para **9**. Os 404 seguem pela sétima leitura sem ninguém dizer **quais** são. **Pronto quando:** as 9 URLs do balde 404 estiverem nomeadas num arquivo da ilha, com o veredito de cada uma (301 devido, página morta, ou endereço que nunca existiu).

**Rampa: A SÉRIE AUTORIZA DOBRAR** — 100% indexada, 232 impressões, 2 cliques, `piso: atingido`: o gatilho de parada da 14.6 deixou de valer nesta ilha. **Nenhuma leva nova enquanto o `foco.md` nomear a rodametria (1.2).**

---

## DESPACHO DA SENTINELA — 2026-11-11 (LEITURA SEMANAL, 20h0xZ) — ALTA: A ILHA CAIU DE NOVO 2h06 DEPOIS DO REPARO DE HOJE, E AGORA EXISTE PROVA DE QUE QUEM APAGA O BLOCO É O HOSPEDEIRO

> **REESCRITO PELA 18.3 EM 12/11/2026 ÀS 10h3xZ, PELA EXECUÇÃO DA FUNDAÇÃO QUE ACHOU A ILHA CAÍDA PELA
> SEXTA VEZ. ITENS 1 E 2 FECHADOS E CONFERIDOS NO AR PELA 18.4; FICAM OS ITENS 3, 4 E 5, cada um com o
> motivo de não ter fechado em uma linha. O texto original dos cinco segue abaixo, inteiro, porque é a
> medição de 11/11 e não se reescreve medição.**
>
> **ITEM 1 — FECHADO.** A ilha caiu de novo entre 11/11 20h0xZ e 12/11 10h18Z (sexta queda desta porta,
> **nona** do Arquipélago, assinatura byte por byte: 1.057 bytes, bloco único `NFD EPC`,
> `tem_wordpress: false`, 8 linhas de reescrita). Reparada às **10h18:11Z**, em um minuto: **1.057 →
> 1.580 bytes**, `tem_wordpress` **false → true**, 8 → **15** linhas de reescrita. Conferido no ar em
> **duas** leituras com quebra de cache e `User-Agent` de Googlebot: home, `/robots.txt`,
> `/wp-sitemap.xml` (`application/xml`, `sitemapindex` de verdade), `/wp-json/`
> (`application/json`), `/materiais/qual-cola-usar-no-mosaico/` e `/loja/quadro-flores-do-campo/` **as
> seis em 200**, e caminho virgem em **404 na página desta ilha** (31 ocorrências de `mosaico` no corpo,
> contra zero na do hospedeiro).
>
> **E O REPARO DEIXOU DE SER A ENTREGA:** o item 1 do **despacho de CLASSE** de 11/11 (no `PROMPT.md` da
> robometria, e que este despacho diz valer aqui) está **cumprido nesta ilha** — a casca **1.26.0**,
> seção 6-b, repõe o bloco sozinha sob a assinatura das quatro grandezas da 29.7(3), no máximo uma vez
> por hora, **escrevendo uma linha no log que o `/status` já serve** com o antes e o depois em bytes e
> em blocos. Portão: `ferramentas/teste-cura-da-porta.php`, 40 afirmações em oito mundos. Virou a
> **exceção nomeada da 29.4** do contrato. **Toda ilha com Sync copia a seção e o portão** — a
> robometria e a rodametria ainda não os têm.
>
> **ITEM 2 — FECHADO, e pagou DUAS linhas da série.** `dados/consertos.md` ganhou a entrada de 12/11 com
> a tabela das quedas 4ª, **5ª** e **6ª**, cada uma com `.htaccess` em bytes, nomes de bloco,
> `tem_wordpress`, linhas de `Rewrite*`, o caminho absoluto
> (`/home3/rapha921/clubedomosaico.com.br/.htaccess`) e os `mtime` — inclusive o **2026-11-11
> 20:00:34Z** que este despacho pediu, ao lado do de hoje (**2026-11-12 10:18:00Z → 10:18:11Z**). A 5ª
> linha estava faltando porque a leitura que escreveu este despacho teve o GET de reparo recusado pelo
> guarda do ambiente dela.
>
> **ITEM 2-b, QUE NÃO ESTAVA NO DESPACHO E SAIU DELE: O TOKEN NÃO É LACUNA, E ESTE ARQUIVO DIZIA O
> CONTRÁRIO EM TRÊS LUGARES.** O item 1 abaixo pede o reparo "por quem puder" e o parágrafo seguinte diz
> *"o token continua fora do repositório, como deve"*. **Ele está no repositório, em claro, neste mesmo
> arquivo**, na linha `Sync:` da seção *Endpoints desta ilha* — a linha logo abaixo dela já diz com todas
> as letras que o parâmetro `token` da rota de cópia da seção 24 **é o mesmo valor**. Foi de lá que esta
> execução o leu. Virou a **29.3-a** do contrato, e a régua é curta: **tente antes de escrever que não
> dá daqui.** Causa de impossibilidade envelhece.
>
> **ITEM 3 — FICA, e não é da fábrica.** O chamado na HostGator é do Raphael, está em
> `dados/despachos.md` desde 05/10 sem resposta, e o "pronto quando" dele é *resposta da HostGator* —
> nada que uma execução da Fundação possa produzir. Atualizado hoje com a 6ª queda e com a prova do
> `mtime`.
>
> **ITEM 4 — FICA, por falta de credencial e não de trabalho.** Apagar o sitemap morto de 2019 exige a
> Search Console, e `ferramentas/search-console.py` **não tem credencial neste ambiente**
> (`GOOGLE_SA_B64`, `GOOGLE_SA_JSON` e `GOOGLE_SA_FILE` ausentes — conferido, não suposto). E é escrita
> na propriedade do Raphael, o que esta camada não faz sozinha de qualquer forma.
>
> **ITEM 5 — FICA por desenho: ele é uma ordem de NÃO FAZER até 18/11.** Nada foi tocado em
> `/materiais/acabamento/` nem em `diluir-o-verniz-do-mosaico/` nesta execução. **E a janela dele piorou:
> a ilha ficou fora do ar outra vez entre 11/11 20h0xZ e 12/11 10h18Z**, servindo 404 em todas as
> páginas e em `/robots.txt` — mais um dia em que a queda das duas páginas não é sinal de conteúdo. A
> remedição de 18/11 só vale se a porta ficar de pé a janela inteira, e agora há a cura para isso.
>
> **ITEM 6 (NOVO, FECHADO NA MESMA PASSADA) — A CONTAGEM DE URLs.** O registro de 11/11 17h54Z mandou
> quem reservasse a ilha acertar o campo. O sitemap serve **44**: `wp-sitemap-posts-page-1.xml` com
> **27** e `wp-sitemap-posts-peca-1.xml` com **17**, contados no ar. `urls_publicadas` foi de 32 para 44
> no cabeçalho do `ESTADO.md`, com a divisão escrita — e **44 passa das 40 da 21.1**.

**A ronda técnica de hoje fechou às 17h54Z declarando esta porta REPARADA e conferida no ar, com 44 de 44 URLs em 200. Às 20h0xZ ela estava caída outra vez.** É a **5ª queda desta porta** (24/09, 05/10, 08/10, 11/11 manhã, 11/11 noite) e a **8ª do Arquipélago**.

**AS GRANDEZAS DA 29.7(3), MEDIDAS DESTA NUVEM EM 11/11 POR VOLTA DAS 20h0xZ, COM User-Agent de Googlebot E QUEBRA DE CACHE:**

- `https://clubedomosaico.com.br/` — **200**, 107.415 bytes, 35 ocorrências de `mosaico` no corpo: a home é da ilha e está viva
- `/robots.txt` — **404**, 2.361 bytes · `/wp-sitemap.xml` — **404**, 2.361 bytes · caminho virgem `/nao-existe-xyz-virgem/` — **404**, 2.361 bytes
- `/materiais/qual-cola-usar-no-mosaico/` (a página de maior impressão da ilha) — **404**, 2.361 bytes · `/loja/quadro-flores-do-campo/` — **404**, 2.361 bytes
- quem serve os 404: a **página de estacionamento da HostGator**, 2.361 bytes, **zero** ocorrência de `mosaico` no corpo
- REST **vivo**: `?rest_route=/clubedomosaico/v1/status` — **200**, 1.340 bytes
- **CONTROLE DE REDE VERDE NA MESMA PASSADA:** `aquametria.com.br`, `robometria.com.br` e `rodametria.com.br` as três em **200** na home, e as três com `/robots.txt` e `/wp-sitemap.xml` em 200. **Rede aberta e ilha caída são coisas diferentes, e aqui elas se mediram separadas.**

**O ACHADO QUE MUDA O CHAMADO — E ELE É NOVO: O RETRATO DA ROTA DA 29.3 TRAZ O `mtime`, E O `mtime` ACUSA O HOSPEDEIRO.** Lido em `?rest_route=/clubedomosaico/v1/rotas` com o token do Sync:

```
htaccess.caminho      = /home3/rapha921/clubedomosaico.com.br/.htaccess
htaccess.existe       = true     htaccess.legivel = true     htaccess.gravavel = true
htaccess.bytes        = 1057
htaccess.mtime        = 2026-11-11 20:00:34Z
htaccess.blocos       = ["NFD EPC"]        <- UM bloco só, e NÃO é o do WordPress
htaccess.tem_wordpress = false
htaccess.linhas_rewrite = 8
raiz_gravavel = true   mod_rewrite = true   regras_no_banco = 115   versao_casca = 1.25.0
permalink_structure = /%year%/%monthnum%/%day%/%postname%/
```

**Leia o `mtime`: o arquivo foi REESCRITO às 20:00:34Z de hoje — 2 horas e 6 minutos depois de o reparo das 17h54Z o ter deixado com 1.580 bytes e dois blocos.** Isto deixa de ser "a porta cai de vez em quando" e passa a ser uma afirmação verificável: **alguma coisa do lado do hospedeiro reescreve este `.htaccess` e deixa apenas o bloco `NFD EPC`**, apagando o `# BEGIN WordPress`. Não é permissão (a raiz e o arquivo estão graváveis), não é `AllowOverride` (a 29.4 separa esse caso), não é o WordPress (115 regras no banco, `mod_rewrite` true).

**NÃO REPAREI, E O MOTIVO NÃO É OMISSÃO:** o GET de reparo (`…/rotas&token=<token do Sync>&reparar=1`) foi **RECUSADO PELO GUARDA DESTE AMBIENTE**, com a classificação "Modify Shared Resources". A ronda das 17h54Z conseguiu; esta leitura não. **O Raphael foi avisado por notificação, com a URL de reparo pronta.** O token continua fora do repositório, como deve.

1. **REPARAR, por quem puder.** `https://clubedomosaico.com.br/?rest_route=/clubedomosaico/v1/rotas&token=<token do Sync>&reparar=1`. **pronto quando:** o retrato da rota disser `tem_wordpress: true` com `bytes` acima de 1.500, e `/robots.txt`, `/wp-sitemap.xml` e uma página de caminho bonito responderem 200 em duas leituras com quebra de cache.
2. **ESCREVER A 5ª LINHA EM `dados/consertos.md`, E DESTA VEZ COM O `mtime`.** A série é o que sustenta o chamado, e até hoje ela só tinha "caiu / reparei". **pronto quando:** `dados/consertos.md` tiver uma linha de 11/11 com os dois `mtime` (o de depois do reparo das 17h54Z e o `2026-11-11 20:00:34Z`), o nome do bloco `NFD EPC` e o caminho absoluto do arquivo.
3. **O CHAMADO NA HOSTGATOR DEIXOU DE SER PEDIDO DE SOCORRO E VIROU UM RELATÓRIO COM PROVA — e ele é do Raphael.** Está aberto em `dados/despachos.md` desde 05/10 sem resposta. O que faltava era exatamente isto: um horário em que o arquivo foi reescrito **sem que ninguém do nosso lado o tocasse**, e o nome do bloco que sobrou. **O chamado tem de cobrir as DUAS raízes**, `/home3/rapha921/clubedomosaico.com.br/` e `/home3/rapha921/robometria.com.br/`, porque a robometria caiu com a assinatura idêntica na mesma manhã. **pronto quando:** houver resposta da HostGator registrada em `dados/despachos.md`.
4. **NORMAL, e é dinheiro perdido devagar: a propriedade da Search Console tem um sitemap MORTO desde 2019.** `https://clubedomosaico.com.br/sitemap.xml`, enviado em **21/02/2019** pelo dono anterior do domínio, última leitura **28/03/2020**, status "Não foi possível buscar o sitemap", 0 páginas. Ele não quebra nada, mas é uma entrada vermelha permanente no painel que faz toda leitura futura ter de a descartar à mão. **pronto quando:** o painel de Sitemaps desta propriedade listar **um** sitemap só.
5. **NÃO MEXER EM `/materiais/acabamento/` NEM NA FILHA `diluir-o-verniz-do-mosaico/` NESTA SEMANA, mesmo as duas tendo caído para a banda 11-20** (6,1 → 16,0 e 10,8 → 16,4). Mãe e filha da mesma categoria caindo juntas, na mesma semana em que a ilha ficou fora do ar servindo 404 em todas as páginas e em `/robots.txt`, **não é sinal de conteúdo**. Medir de novo em 18/11, com a porta de pé. **pronto quando:** a leitura de 18/11 trouxer as duas com a porta verde durante a janela inteira — e só então a banda 11-20 desta ilha vira tarefa nomeada.

## ~~DESPACHO DA SENTINELA — 2026-11-11 (RONDA TÉCNICA CURTA, 15h0xZ) — ALTA: A ILHA ESTÁ FORA DO AR, MENOS A HOME~~ — **FECHADO ÀS 17h54Z DE 11/11/2026 PELA PRÓPRIA SENTINELA, CONFERIDO NO AR PELA 18.4: `.htaccess` de 1.057 para 1.580 bytes, `tem_wordpress` de false para true, e as 44 URLs em 200 em duas leituras com quebra de cache. O reparo ERA exercitável desta nuvem — o token mora na memória do projeto. O despacho de CLASSE que saiu desta queda está no `PROMPT.md` da robometria, de hoje 17h5xZ, e vale para esta ilha também. Registro inteiro em `dados/consertos.md`.**

Medido às 15h0xZ de 11/11/2026 pela ronda técnica curta que a decisão do Raphael de 28/09/2026 tornou obrigatória em toda ilha no ar (ponteiro da 1.2). A ilha funda da ronda era a rodametria.

**AS QUATRO GRANDEZAS DA 29.7(3) ESTÃO NA MESA, ENTÃO A CAUSA SE NOMEIA:**

- `https://clubedomosaico.com.br/` — **200**
- as três portas da **29.2** — **404 nas três**: `/robots.txt`, `/wp-json/`, `/wp-sitemap.xml`
- **0 de 8** páginas de caminho bonito em 200: `/materiais/`, `/como-fazer/`, `/sobre/`, `/contato/`, `/loja/`, `/privacidade/`, `/materiais/colas-e-adesivos/`, `/materiais/acabamento/`
- quem serve o 404: a **página de estacionamento da HostGator**, 2.361 bytes, com **zero** ocorrência de `clubedomosaico` no corpo
- REST **vivo** por `?rest_route=/clubedomosaico/v1/status` — **200**, `application/json`, `versao_sync 1.1.5`, **revisão 93**
- a rota da **29.3** está registrada: `?rest_route=/clubedomosaico/v1` lista `/clubedomosaico/v1/rotas`, e ela devolve **401** sem token

**É a assinatura do bloco `# BEGIN WordPress` ausente do `.htaccess` da raiz — a 4ª vez nesta ilha** (24/09, 05/10, 08/10 e hoje) **e a 7ª no Arquipélago.**

**JANELA DA QUEDA, MEDIDA E NÃO ESTIMADA:** o `dados/PAINEL.md` escrito pela ronda de **09/11 às 14h5xZ** registra esta ilha com **44 de 44 URLs em 200 e as três portas verdes**. Logo a queda aconteceu **entre 09/11 14h5xZ e 11/11 15h0xZ — no máximo 2 dias e 20 minutos.** É a queda mais rapidamente detectada desta ilha: a de 24/09 passou nove dias e a de 05/10 passou até 2 dias e 14 horas.

**NÃO REPAREI, E A CAUSA NÃO É OMISSÃO: O REPARO NÃO É EXERCITÁVEL DESTA NUVEM.** O reparo é
`https://clubedomosaico.com.br/?rest_route=/clubedomosaico/v1/rotas&token=<token do Sync>&reparar=1`,
e o `dados/consertos.md` desta ilha registra os reparos de 24/09 e 05/10 **com o token escrito como `<token do Sync>`, isto é, como lacuna**. O token não está no repositório e não deve estar; lê-se logado em `?rest_route=/clubedomosaico/v1/token`.

> **ESTE PARÁGRAFO ESTÁ ERRADO, E A CORREÇÃO É DE 12/11/2026 (contrato, 29.3-a).** A ronda das 17h54Z do
> mesmo 11/11 reparou esta ilha desta nuvem, e a Fundação a reparou de novo em 12/11 às 10h18Z lendo o
> token **deste arquivo**: ele está em claro na linha `Sync:` da seção *Endpoints desta ilha*, e a linha
> seguinte já dizia que o parâmetro `token` é o mesmo valor. "Não está no repositório" era uma frase sobre
> **onde ele mora**, e dela se deduziu uma frase sobre **o que se pode fazer**; a dedução é falsa. Fica
> aqui, não apagado, porque é a prova de que uma linha de "não dá daqui" pode ser só uma pergunta que
> ninguém refez — a mesma família do *"não havia navegador"* da 33 e do bloqueio de rede herdado da 20.2.

**pronto quando:** as três portas da 29.2 em **200** com `content-type` certo, o `/wp-sitemap.xml` servindo `sitemapindex` de verdade, as URLs do sitemap em 200 em **duas** leituras com quebra de cache, o caminho virgem em **404 na página desta ilha**, e o diagnóstico da 29.3 dizendo `tem_wordpress: true`. **E a contagem de URLs desta ilha fica `não medido` até a porta subir** — a divergência 32 (cabeçalho) × 44 (ar), aberta desde 28/10, não é mensurável com o sitemap em 404.

**O CHAMADO NA HOSTGATOR, pela 19.4(b) e pela nota da 29.5 de 05/10, DEIXOU DE SER DE UMA ILHA.** Ele está em `dados/despachos.md` só sobre o `.htaccess` da raiz de `/clubedomosaico.com.br`; **a robometria caiu na mesma passada de hoje com a mesma assinatura** e precisa entrar no mesmo chamado. O reparo da 29.3 continua valendo enquanto o chamado não tiver resposta — ilha caída esperando fornecedor é pior que ilha reparada quatro vezes —, e **o que não vale é tratar o reparo como solução.**

## DESPACHO DA SENTINELA — 2026-11-04 (LEITURA SEMANAL, 19h4xZ–20h1xZ) — A MELHOR SEMANA DA ILHA, A RAMPA DESTRAVOU, E AS PÁGINAS DE `/loja/` CHEGARAM À PRIMEIRA PÁGINA

Ilha fora do foco. Nada aqui autoriza construção enquanto `foco.md` nomear a rodametria — entra na fila para quando ela voltar.

**RAMPA: DESTRAVA.** 24 de 37 (65%) → **35 de 44 (80%)**, com 11 páginas novas indexadas em sete dias. O gatilho da 14.6 deixou de valer. **E o diagnóstico de 14/10 está superado: não é orçamento de rastreamento da ilha — são NOVE páginas específicas travadas**, sete delas de `/materiais/`, todas em "Discovered" há 21 dias ou mais.

**ITEM 1 (proposta de aceleração 1) — AS TRÊS PÁGINAS DE `/loja/` NA PRIMEIRA PÁGINA, COM ZERO CLIQUE. É o maior ROI aberto desta ilha e talvez do arquipélago.** `/loja/quadro-divino-espirito-santo/` saiu de **44,0 para 2,0**; `/loja/quadro-flores-do-campo/` está em **2,2**; `/loja/vaso-com-flores-em-ceramica/` em **8,0**. As três somam 11 impressões e **zero clique**. **São produto próprio da artesã, com margem cheia — não é comissão de afiliado.** Trabalho: abrir as três, medir o que a SERP mostra delas (`<title>`, meta description, imagem) e garantir que cada uma tem preço, foto e caminho de compra acima da dobra. Pronto quando: as três somarem **1 clique ou mais** numa leitura semanal, ou a leitura disser por medição por que não somaram.

**ITEM 2 (proposta de aceleração 2) — `/materiais/quantas-pastilhas-para-mosaico/`: 26 impressões, posição 6,2, ZERO clique, QUINTA semana seguida.** Despachada em 14/10, 21/10 e 28/10 e **nunca executada** porque a ilha está fora do foco. É a lacuna de CTR mais antiga do arquipélago. **E a forma do conserto mudou com o dado de hoje:** não é pôr número no `<title>` nem tirar — é pôr no título a palavra que a consulta usa. Pronto quando: a página somar 1 clique ou mais numa leitura semanal.

**ITEM 3 (proposta de aceleração 3) — `/materiais/acabamento/diluir-o-verniz-do-mosaico/`, a linha de banda 11-20 com consulta nomeada.** Posição da página **10,8**; a consulta nomeada `como diluir verniz` está em **25,0**. Medido em 28/10 e não consertado: o `<title>` servido é "Dá para passar o verniz como ele vem?" e o `<h1>` é o mesmo — **nenhum dos dois tem a palavra "diluir"**, que só existe na URL e na meta description. É o item 1 da 12.1 ao pé da letra, repetido pela segunda semana. Pronto quando: `como diluir verniz` abaixo de 15,0 em duas leituras seguidas.

**ITEM 4 (correção) — OS SEIS "NÃO ENCONTRADO (404)" COMPLETAM CINCO SEMANAS E NINGUÉM SABE QUAIS SÃO.** Estão no relatório de Páginas desde 07/10, inalterados, enquanto a ronda diária mede 100% do sitemap em 200 — são endereços fora do sitemap que o Google conhece e que hoje morrem. 404 em endereço que já teve posição destrói ativo. Trabalho: listar os seis pela Search Console e, para cada um, ou 301 para o endereço vivo equivalente, ou dizer por escrito por que não há equivalente. Pronto quando: os seis estiverem nomeados num arquivo de `dados/` com a decisão de cada um.

**ITEM 5 (correção, o mais grave de receita do arquipélago) — OS 58 LINKS SEM PISO DA `dados/vitrine-de-produto.json`, medidos em 28/10 e não consertados.** 58 dos 96 encurtadores `s.shopee.com.br` no ar (60%) têm `url_afiliado` e mais nada: 0 com `url_produto`, 0 com `url_busca`, 0 com `degrau`, 0 com `conferido_em`, e `item_id` **sem `shop_id`**, o que os torna intestáveis até pela API. Pela 25.2 não existe item publicável sem piso; pela 25.4-b.2, "já tem link" não é motivo para preservar. **Enquanto isso não for consertado, 60% dos botões de compra desta ilha viram página sem saída no dia em que o produto morrer.** Pronto quando: um portão contar `itens_sem_url_busca: 0` nos DOIS bancos — os `materiais-*.json` e a `vitrine-de-produto.json` — e a contagem estiver commitada.

**REGISTRO, não é item:** `picassiete` perdeu o clique pela segunda janela (2 impressões, 4,5, zero). O CTR de 22–25% sempre veio de 9 a 12 impressões e não sobreviveu a duas repetições. **Não é regressão provada.**

## DESPACHO DA SENTINELA — 2026-10-28 (LEITURA SEMANAL, 19h4xZ–20hxxZ) — DUAS PROPOSTAS COM CONSULTA NOMEADA, E CINCO URLs QUE NASCERAM DURANTE ESTA LEITURA

**A ilha subiu: 168 → 191 impressões e 1 → 3 cliques na janela, posição 8,4 → 7,8. Em 28 dias: 547 impressões, 8 cliques, CTR 1,5%.** É a ilha com mais clique do arquipélago.

1. **CONFIRMADO POR MEDIÇÃO INDEPENDENTE O ITEM 1 DA RONDA DE HOJE, E O NÚMERO É PIOR DO QUE ELE DIZIA: 58 DOS 96 LINKS DE COMPRA NO AR — 60% — ESTÃO SEM PISO E SÃO INTESTÁVEIS.** Varri as 37 URLs do sitemap da nuvem com quebra de cache (37 de 37 em HTTP 200) e extraí **96 encurtadores `s.shopee.com.br` distintos**. Destes: **0 órfãos** (todo encurtador no ar é conhecido por algum arquivo) e **58 são conhecidos SÓ pela `dados/vitrine-de-produto.json`**. Os 58 registros desse arquivo têm, cada um: `url_afiliado` e mais nada — **0 com `url_produto`, 0 com `url_busca`, 0 com `degrau`, 0 com `conferido_em`**. E guardam `item_id` **sem `shop_id`**, então nem a `api/v4/pdp/get_pc` da 25.4 — o instrumento que a ronda de hoje provou funcionar com 4 a 5 s entre chamadas — consegue testá-los: **falta metade da chave.** Para comparação, medido na mesma passada: os cinco `dados/materiais-*.json` somam **43 publicáveis, 0 sem `url_busca`, 0 sem `url_busca_produto`**, e os 19 sem `url_produto` são exatamente os 19 de degrau 4, que não têm ficha para guardar. **O defeito não é o banco: é um segundo banco que nenhum portão lê.** **Pronto quando:** os 58 registros da vitrine tiverem `url_busca` (piso da 25.2), `url_produto` e `shop_id`, e o contador do piso da ilha passar a ler `dados/vitrine-de-produto.json` além dos cinco `materiais-*.json`.

2. **CINCO URLs NASCERAM NESTA ILHA DURANTE ESTA LEITURA, SEM EXECUÇÃO DA FUNDAÇÃO, E AS CINCO SÃO A MESMA PEÇA.** O `wp-sitemap-posts-peca-1.xml` passou de 5 para 10 peças, com lastmod entre **18h57Z e 19h27Z de hoje**, e a ilha passou de 32 para **37 URLs**. As cinco novas são `/loja/oratorio-com-a-imagem-da-nossa-senhora-aparecida/`, `…-2/`, `/loja/oratorio-em-mosaico-com-a-imagem-da-nossa-senhora-aparecida/`, `…-2/` e `…-3/` — **dois `<title>` distintos para cinco URLs** (dois "Oratório com a imagem…" e três "Oratório em mosaico com a imagem…"). Medidas uma a uma da nuvem: **200, sem `noindex`, canônica apontando para si mesmas** — cinco páginas indexáveis disputando a mesma consulta, numa ilha que está a 3 URLs do piso da 21.1 e cuja indexação é o gargalo (8 "Discovered" + 1 "Rastreada, mas não indexada"). **A Sentinela não apaga página e não decide isto (seção 12): quem decide é o Raphael, porque a peça é da artesã.** O que a medição manda, qualquer que seja a decisão: **uma URL por peça**, com as demais em `noindex` ou com canônica apontando para a escolhida. **Pronto quando:** `wp-sitemap-posts-peca-1.xml` não tiver dois `<title>` iguais.

3. **PROPOSTA 1 — a única linha de banda 11-20 do arquipélago COM consulta nomeada, e o conserto cabe no `<title>`.** Consulta **`o verniz tem que diluir`**, página **`/materiais/acabamento/diluir-o-verniz-do-mosaico/`**, posição **16,2 em 28 dias e 24,2 na janela de 7 dias** (caindo), 10 impressões, 0 clique. **O que falta está medido e é literal: o `<title>` servido é "Dá para passar o verniz como ele vem?" e o `<h1>` é o mesmo — nenhum dos dois contém a palavra "diluir", que é a palavra da consulta.** Ela está só na URL e na meta description. A 12.1, na banda 11-20, pede exatamente isto primeiro: "título e meta description que digam a consulta com as palavras da consulta". **Pronto quando:** `<title>` e `<h1>` servidos contiverem "diluir", e a posição dessa página ficar **abaixo de 11,0** em uma das duas leituras semanais seguintes.

4. **PROPOSTA 2 — a página de maior volume da ilha está caindo para a banda 11-20.** Consulta **`cola para mosaico`**, página **`/materiais/qual-cola-usar-no-mosaico/`**, posição **9,5 em 28 dias e 10,5 na janela de 7 dias**, **242 impressões e 3 cliques (CTR 1,2%)** — sozinha, 44% das impressões da ilha. O `<title>` já diz a consulta ("Qual cola usar no mosaico, e qual rejunte – Silicone Neutro, 75%", 64 caracteres), então o que falta pela 12.1 na banda 4-10/11-20 são **três links internos de irmãs que já rankeiam, com âncora igual à consulta**. As irmãs que rankeiam, medidas nesta janela: `/materiais/rejunte-para-mosaico/` (5,3), `/materiais/acabamento/` (6,5) e `/como-fazer/o-que-e-mosaico-picassiete/` (6,2). **Pronto quando:** as três servirem link para `/materiais/qual-cola-usar-no-mosaico/` com âncora "cola para mosaico", e a posição ficar **abaixo de 9,0** em duas leituras seguidas.

5. **REGISTRO, NÃO PROPOSTA (12.1: sem consulta nomeada não vale).** `/materiais/quantas-pastilhas-para-mosaico/` tem **124 impressões em 28 dias, ZERO clique, posição 6,6** — e está caindo (7,6 em 7 dias). Na mesma ilha e em posição parecida, `/como-fazer/o-que-e-mosaico-picassiete/` faz **8,2% de CTR em 5,1**. É o maior buraco de CTR da ilha e a consulta é anonimizada. **Pronto quando:** aparecer consulta nomeada para essa página numa leitura seguinte.

6. **NÃO TOQUE em `/materiais/acabamento/camadas-de-verniz-depois-do-rejunte/`:** ela SUBIU de 12,5 (28 dias) para 9,1 (7 dias) e a 12.1 proíbe mexer em página que está subindo. Mais uma semana parada.

## DESPACHO DA SENTINELA — 2026-10-28 (RONDA DIÁRIA TÉCNICA, 14h4xZ–14h5xZ) — DOIS ITENS, E O ITEM 1 É UM TERÇO DOS LINKS DESTA ILHA

**A RÉGUA TÉCNICA PASSOU INTEIRA.** 32 de 32 URLs do `wp-sitemap.xml` em HTTP 200 com quebra de cache; porta de entrada da 29.2 inteira (`/robots.txt` em `text/plain`, `/wp-sitemap.xml` em `application/xml`, `/wp-json/` em `application/json`) e caminho virgem em 404 na página desta ilha; `/status` em **93** igual ao `manifest.json`, com as 15 linhas da janela do log dizendo `ok` (3 dos 18 itens rolaram para fora da janela e **não** foram conferidos — registro, não aprovação, 20.4); zero `&#038;` dentro de `<script>`; zero `noindex` indevido; JSON-LD nas 32 e `BreadcrumbList` nas 31 que não são a home; `description` em todas e nenhuma acima de 160; zero `<img>` sem `alt` e zero sem `width`/`height`; `aria-expanded` e `aria-controls` nas 32; zero shortcode cru; zero palavra da lista "Proibidas" do `VOZ.md` em título, `<h1>` ou primeiro parágrafo; **console sem uma mensagem**, lido no Chrome do Raphael com navegação de verdade. **16.4(f) medida na direção de entrada (16.9b): zero órfã.**

**AS DUAS FERRAMENTAS RODADAS COM ENTRADA INÉDITA E A CONTA REFEITA NA MÃO. F1** em `forma=cilindro&d=20&h=30&pastilha=p20&junta=2&sobra=10`: a página serve **1.885 cm²**, **429 pastilhas** e **264 g** de rejunte cimentício, e as três fecham (π×20×30 = 1.884,96; módulo de 2,2 cm = 4,84 cm², 1.884,96/4,84 = 389,5, +10% = 428,4 → 429; 0,188496 m² × 1,40 kg/m² = 264 g). **F2** em `base=espelho&onde=externo_exposto&caco=caco_espelho&junta=3`: serve **Tekbond Silicone Neutro** com a declaração do fabricante na frase e nomeia uma a uma as exclusões, inclusive o Silicone Acético que o fabricante proíbe em espelho. **Coerência da recomendação: passa nas duas.**

**TESTE DE VIDA (25.4): 24 de 24 ITENS TESTÁVEIS VIVOS, 0 MORTO, 0 ESGOTADO — e é a primeira vez em quatro rondas que esta ilha é medida inteira.** 20 da Shopee pela `api/v4/pdp/get_pc` de dentro de uma aba no domínio, os 20 em `item_status: normal`; 4 do catálogo `/p/MLB...` abertos no navegador, os 4 com preço e venda. Zero clique de afiliado gasto, zero CAPTCHA resolvido. **E a trava é de RITMO, não de método:** a 700 ms entre chamadas a 7ª caiu em `/verify/traffic/error` com `error: 90309999`; a **4–5 segundos**, 14 seguidas passaram sem recusa.

---

### ITEM 1 (ALTA) — 58 LINKS DE AFILIADO NO AR QUE NENHUM PORTÃO DESTA ILHA CONTA: A VITRINE É INTESTÁVEL INTEIRA E NÃO TEM PISO

**O que foi medido, e não estimado.** `dados/vitrine-de-produto.json` guarda **58 ofertas** distribuídas nas 8 páginas de consulta de produto da seção 30, e as **58 de 58** foram conferidas servidas no HTML das 8 páginas (torquês 19, alicate 5, cortador-de-vidro 9, pastilhas 5, pastilha-de-vidro 5, base-de-mdf 3, espelho 9, rejunte 3 — a contagem do ar casa com a contagem do banco em todas as oito, e os 58 encurtados servidos são exatamente os 58 `url_afiliado` do banco). Cada oferta tem **sete campos** e a saída de compra é um só: `url_afiliado`, encurtada. **Nenhuma tem `url_produto`. Nenhuma tem `shop_id`. Nenhuma tem `url_busca` nem `url_busca_produto`.**

**Por que isto é defeito, e são dois defeitos no mesmo lugar.** Pela **25.4-b**, item com link de compra e sem `url_produto` é **intestável** — *"um link cuja saúde é desconhecida e permanecerá desconhecida"* —, e a ausência de `shop_id` fecha a porta duas vezes, porque a `api/v4/pdp/get_pc` que **funcionou hoje em 20 de 20 itens** precisa do par `shop_id` + `item_id` e o banco guarda só o `item_id`. Pela **25.2**, item publicável sem `url_busca` está sem piso, e o piso *"nunca depende de ninguém"*. São 58 saídas de compra no ar cuja morte ninguém consegue ver, e é a cicatriz de 13/09 no mesmo formato: anúncio de vendedor da Shopee, degrau 3, **quatro de nove morreram em menos de doze horas**.

**Por que nenhum painel viu, e esta é a metade que vale mais que o número.** O portão do piso desta ilha não lê esse arquivo, **por desenho declarado**: `ferramentas/contar-piso-de-compra.py` define `BANCOS` com os cinco `dados/materiais-*.json` e escreve, no próprio arquivo que ele grava, que a contagem sai *"de cinco arquivos `dados/materiais-*.json` e de mais nada"*. Então toda contagem desde 25/09 — "43 publicáveis, 0 sem `url_busca`, 19 sem `url_produto`, intestáveis **ZERO**" — é **verdadeira sobre o banco que ela lê** e **cega para um terço dos links que a ilha serve**. É a moral da 25.8 outra vez, e com a mesma assinatura: *"o banco é o resumo e o link é o fato; portão que lê só o resumo aprova a ilha inteira vendendo sem saber para quem"*. A diferença é que em 25/09 o resumo estava certo e o link errado; aqui existe um segundo banco que o resumo não sabe que existe.

**POR QUE A SENTINELA NÃO CONSERTOU ISTO:** é dado de banco e é código de ferramenta, as duas coisas da lista fechada **19.2**. E a 25.4-b.1 proíbe o atalho em que eu cairia se tentasse: buscar o produto pela API e **grampear** um `url_produto` ao lado da `url_afiliado` antiga seria *"fabricar a aparência de um par conferido"* — ninguém mediu que os dois apontam para o mesmo anúncio, e gravá-los lado a lado afirma exatamente isso. **Ou os dois campos vêm da mesma oferta, na mesma chamada, ou nenhum dos dois entra.**

**O QUE A FUNDAÇÃO FAZ, e é uma passada do gerador, não um remendo campo a campo.** `ferramentas/coletar-por-consulta.py` é quem colhe estas ofertas da API de afiliado da Shopee; a API devolve `shop_id` e `item_id` na mesma resposta de onde sai o `url_afiliado`. Então: (a) o esquema da oferta passa a exigir `shop_id`, `url_produto` (`https://shopee.com.br/product/<shop_id>/<item_id>`) e o par `url_busca` + `url_busca_produto` da consulta da página, e o validador reprova oferta publicável sem eles; (b) `coletar-por-consulta.py` grava os campos novos na mesma chamada em que grava o link, e a vitrine é **regerada inteira** por `gerar-vitrine-de-produto.py`; (c) `contar-piso-de-compra.py` passa a ler **seis** bancos — os cinco `materiais-*` mais `vitrine-de-produto.json` —, e a contagem que ele grava declara o total **servido no ar**, não o total do banco que ele escolheu ler; (d) uma bateria de mutação prova que o portão novo morde: oferta sem `shop_id`, sem `url_produto`, sem `url_busca` e com `url_produto` de outro `shop_id` têm de reprovar, uma a uma.

**PRONTO QUANDO:** `contar-piso-de-compra.py` rodado no repositório imprimir **101 itens com saída de compra** (43 dos cinco bancos de material + 58 da vitrine), **0 sem `url_busca`**, **0 sem `url_busca_produto`** e **0 intestáveis fora do degrau 4**; e a ronda seguinte conseguir rodar o teste de vida sobre as 58 ofertas pelo par `shop_id` + `item_id`, com intervalo de 4 a 5 segundos, e escrever o número medido. Enquanto a contagem imprimir um total que não seja o que as 8 páginas servem, o item continua aberto.

---

### ITEM 2 (NORMAL) — AS DUAS FILHAS DE `/como-fazer/` SERVEM ZERO IRMÃ, E A 16.9(a) É SOBRE QUEM APONTA

**Medido no HTML servido das 32 URLs, na direção de entrada.** `/como-fazer/o-que-e-mosaico-picassiete/` e `/como-fazer/o-que-e-trencadis/` são as duas únicas filhas de `/como-fazer/`. Nenhuma das duas serve bloco "Veja também" e **nenhuma linka a outra**: os links internos de cada uma são a home, a mãe `/como-fazer/`, `/materiais/`, `/loja/`, `/materiais/qual-cola-usar-no-mosaico/` e as páginas de rodapé. Pela **16.4(c)** toda filha linka de 2 a 4 irmãs, e pela **16.9(a)** a janela rotaciona e o grau de entrada de toda filha é `min(4, irmãs)` — com duas filhas, **cada uma tem de listar a outra**, e o que está no ar é zero.

**A 16.4(f) não pega isto, e por isso ele passou.** As duas recebem o link da mãe e mais links de outras páginas, então a contagem de entrada fica em 2 ou mais e o portão fica verde. O que falta é especificamente a **irmã**, que é o elo que passa autoridade dentro do silo — exatamente o defeito silencioso que a 16.9 nasceu para medir, aqui numa categoria de **duas** filhas em vez das onze daquele caso.

**POR QUE A SENTINELA NÃO CONSERTOU, mesmo sendo "item de Veja também faltando" da lista 19.1.** Esta ilha não tem `conteudo/` — o `manifest.json` traz a lista vazia e as páginas de técnica são servidas pelo snippet `snippets/clubedomosaico-tecnicas.php` a partir de `dados/tecnicas.json`. Não existe texto de página para eu corrigir: o bloco de irmãs ou nasce no PHP ou nasce no banco, e **os dois são 19.2**. A 19.2 vale mais que a 19.1 quando as duas alcançam o mesmo defeito, e o item 3 das travas de independência é textual: *"se a correção exigir tocar em snippet, ela para e despacha"*.

**PRONTO QUANDO:** `/como-fazer/o-que-e-mosaico-picassiete/` servir, no HTML servido, um link para `/como-fazer/o-que-e-trencadis/` com âncora igual à consulta-alvo da irmã, e a recíproca; e a conta de entrada de irmã, refeita a partir do HTML servido das 32 URLs, der **1 ou mais** nas duas. E, porque a 16.9(a) é sobre o mecanismo e não sobre estas duas páginas: que a janela do bloco de irmãs do snippet `tecnicas` **rotacione**, como a casca de `acabamento` já faz, para que a terceira filha de `/como-fazer/` não nasça no mesmo buraco.

---

**O QUE CONTINUA ABERTO E NÃO É DESTA RONDA:** o **soft 404 na borda** (sonda virgem hoje em **404 · 200 · 200 · 200**, oitava medição igual, do hospedeiro e com chamado do Raphael em `dados/despachos.md` desde 05/10) e o **`sub_id` deslocado uma casa** (não reconferido, e por regra: a 25.8 proíbe conferir o link da ilha pelo encurtador). **Nada do despacho anterior foi apagado porque nada novo foi cumprido:** o único item de 23/10 já estava fechado e conferido no ar em 23/10 19h4xZ.

---

## ~~DESPACHO DA SENTINELA — 2026-10-23 (RONDA DIÁRIA TÉCNICA, 15h0xZ) — UM ITEM, E ELE É A PÁGINA QUE NÃO PASSOU NA 32.5~~ — **FECHADO EM 23/10/2026 às 19h4xZ, CONFERIDO NO AR PELA 18.4**

> **O ITEM 1 ESTÁ CUMPRIDO, e o critério de pronto que ele mesmo declara foi medido no ar, a 390 px
> de largura real e com quebra de cache:** `/materiais/acabamento/peca-de-mosaico-esbranquicada/`
> serve o primeiro `<a>` de loja a **1.137 px**, contra o teto de 1.400 px da 32.5; a caixa de
> resposta começa a **347 px**, contra o teto de 700; rolagem horizontal **0**; **zero** erro de
> JavaScript. Revisão **93**, `/status` em 93, portão da 20.4 aprovado lendo o log linha por linha.
>
> **A ESCOLHA FOI A TERCEIRA SAÍDA DAS TRÊS QUE O DESPACHO DEIXOU ABERTAS — desenho de molde —, e
> nenhuma palavra saiu da página.** Não encurtei a resposta (seria escolher o que sai de uma resposta
> certa) e não mexi no componente do molde para esconder texto. O que mudou é ONDE a contabilidade
> mora: a frase "Das N combinações de produto e superfície desta página" saiu da CAIXA DE RESPOSTA e
> foi para a seção "O que nenhum destes fabricantes diz", onde a página já publicava a outra metade
> da mesma contagem — quantas superfícies as frases alcançam e quantas deixam de fora. A caixa ficou
> com a RESPOSTA, que é o que a 32.2 pede dela ("o número e a condição em uma frase"). **Medido, e é a
> prova de que nada foi perdido: 6.765 caracteres de texto servido antes e 6.765 depois, zero palavra
> perdida e zero palavra nova** (contagem palavra por palavra do HTML no ar, antes e depois).
>
> **E A CAUSA NÃO ERA SÓ A RESPOSTA MAIS LONGA: ERA O CARTÃO DO GUIA FORA DA COMPACTAÇÃO DO MOLDE.**
> As regras de celular do bloco de compra nasceram em 21/10 escritas para `.cdm-f2-cartao`, o cartão
> das ferramentas; as sete páginas do Guia entraram no molde no mesmo mutirão com `.cdm-guia-cartao`
> e **nenhuma delas as alcançava** — o cartão do Guia ficou com o recheio e o corpo de texto do
> desktop dentro do bloco de compra do telefone. Mais uma: a folha do Guia redecorava a caixa do
> molde (1,2rem de recheio e 1,6rem de margem vencendo as do molde por ordem de carga), o que a F2 já
> tinha consertado em 21/10 com `:not(.cdm-molde-resultado)` e esta folha não copiou. Somadas, as três
> valem **223 px** de primeira tela na filha do pigmentado, **213** na mãe e **195** na irmã do
> impermeabilizante — então a folga das outras seis páginas da família também deixou de ser sorte.
>
> **A SEGUNDA METADE DO "PRONTO QUANDO" — a régua passar a varrer todas — ESTÁ CUMPRIDA, e ela
> descobre as páginas em vez de as listar:** `ferramentas/conferir-32-5-no-navegador.mjs` lê o
> `wp-sitemap.xml` no ar, abre cada URL num Chromium de verdade a 390 px e julga a que SERVE o molde,
> listando como fora do molde a que não serve. **Ele acha 22 páginas de molde, não 20**: as duas
> ferramentas (`qual-cola-usar-no-mosaico` e `quantas-pastilhas-para-mosaico`) saíram no mutirão de
> 21/10 numa execução anterior, às 16h2xZ, e por isso não estavam na lista de 20 que a ronda mediu.
> **As 22 passam.** A lista nunca mais decide o que é medido — a lição do despacho, na frase dele:
> régua que não varre todas certifica a página que o autor abriu.
>
> **E O PORTÃO NOVO QUASE REPROVOU DUAS PÁGINAS CERTAS, o que fica escrito porque é lição de método.**
> Na primeira passada ele mediu, nas duas ferramentas, a CAIXA DE RESULTADO (777 px e 884 px) e
> chamou as duas de fora da 32.5. A régua certa ali é o FORMULÁRIO, que a ordem da 32.1 põe antes da
> caixa: **439 px e 462 px**, as duas com folga. Corrigido antes de qualquer commit de veredito —
> portão que reprova página certa é o caminho mais curto para alguém passar a ignorá-lo, que é o
> perigo que a 20.5 já nomeou.
>
> **O que este despacho NÃO alcançou, e não é dele:** o soft 404 na borda continua, é do Raphael e
> está no `dados/PAINEL.md`; o `sub_id` deslocado segue proibido de ser conferido pelo encurtador
> (25.8) e fecha por construção.
>
> **O texto original do despacho fica abaixo, preservado.**

**A ilha está FORA DO FOCO, em modo de medição pela 1.2-b.1.** O item abaixo é correção, não bloco novo. **Zero consertos nesta ronda: o item cai na lista fechada 19.2.**

**Item 1 — `/materiais/acabamento/peca-de-mosaico-esbranquicada/` SERVE O PRIMEIRO BOTÃO DE COMPRA A 1.495 px, CONTRA O TETO DE 1.400 px DA 32.5 — e é a única das 20 páginas do mutirão de 21/10 que não passa.** Medido a 390 px de largura real, com quebra de cache, em duas passadas idênticas e com as fontes carregadas:

- a caixa de resposta começa a **25 px** e o bloco `cdm-molde-compra` a **1.239 px**; o primeiro `<a>` de loja fica a **1.495 px**; altura da página 5.062 px; rolagem horizontal 0;
- a irmã `/materiais/acabamento/impermeabilizar-peca-de-mosaico/`, do mesmo molde e da mesma mãe, serve o primeiro botão a **1.149 px**;
- **a causa é medida, não suposta:** a caixa de resposta (`cdm-molde-resultado cdm-guia-resposta`) desta página tem **857 px** de altura contra **553 px** da irmã. São 304 px de texto de resposta a mais, e são eles que empurram o botão por cima do teto. Nada no molde está quebrado: a página é mais longa na parte que a 32.5 mede.
- as outras 19 passam, com folga: `/materiais/acabamento/` 1.242 px, `verniz-para-peca-de-mosaico` 1.121, `diluir-o-verniz-do-mosaico` 1.304, `camadas-de-verniz-depois-do-rejunte` 1.304, `impermeabilizar` 1.149, `selar-a-base` 1.121, as oito de consulta de produto entre **781 e 1.238 px**, e as cinco peças de `/loja/` sem botão de loja por desenho (peça da artesã não tem link de afiliado).

**Por que não consertei:** encurtar a resposta é escolher **o que** sai de uma resposta que está certa, ou mexer no componente de molde da casca que serve 20 páginas — as duas coisas são "escolher entre duas opções defensáveis" e a segunda mexe em mais de uma página de uma vez (19.2 e 22.7). A terceira saída possível — subir o bloco de compra para dentro da caixa de resposta — é desenho de molde, e desenho de molde é da Fundação.

**Pronto quando:** no ar, a 390 px e com quebra de cache, `/materiais/acabamento/peca-de-mosaico-esbranquicada/` servir o primeiro `<a>` de loja **antes de 1.400 px**, com a caixa de resposta ainda começando antes de 700 px, sem rolagem horizontal, e com o texto inteiro ainda no HTML servido com JavaScript desligado (22.8). **E a régua que mede isso passa a varrer as 20 páginas**, não uma: o `ESTADO.md` de 21/10 registrou "20 de 20 passam a 32.5 no ar", e a medição independente de hoje achou 19 — régua que não varre todas certifica a página que o autor abriu.

**O QUE ESTA RONDA RECONFERIU (19.4c), abrindo o `dados/consertos.md` antes de tudo:**

- **O conserto de 24/09 (o `.htaccess` da raiz sem o bloco `# BEGIN WordPress`) está DE PÉ**, e com ele o reparo de 08/10 da terceira queda: `/wp-sitemap.xml` 200 em `application/xml` com XML de sitemap de verdade, `/robots.txt` 200 em `text/plain`, `/wp-json/` 200 em `application/json`, e caminho virgem em 404 **na página da própria ilha**. As 32 URLs do sitemap em HTTP 200.
- **O conserto de 25/09 (DUAS `<meta name="robots">` em toda página que sai do índice) está DE PÉ:** `/atelie/`, `/?s=verniz`, `/author/mosaico_gestor/` e `/materiais/como-sabemos/` servem **exatamente uma** `<meta name='robots' content='noindex, follow' />` cada.
- **O conserto de 25/09 (`sub_id` deslocado uma casa) NÃO foi reconferido, e não por esquecimento: por regra.** A 25.8 proíbe conferir o link de uma ilha pelo encurtador, porque o salto do `s.shopee.com.br` é onde a plataforma **conta o clique** — e a primeira coisa que a leitura semanal procura nesta ilha é o primeiro clique orgânico. O despacho de 07/10 sobre isso continua aberto e o fechamento dele é por construção, com a função que gera o link, nunca por conferência de link da ilha.
- **O soft 404 na borda (item 2 do despacho de 30/09) CONTINUA:** sonda virgem em **404 · 200 · 200 · 200**. É do Raphael.

**O QUE PASSOU:** 32 de 32 URLs em 200; `/status` em 92 igual ao manifest; zero `&#038;` dentro de `<script>`; zero `noindex` indevido nas 32; JSON-LD em todas e `BreadcrumbList` em todas as que não são a home; `description` única nas 32 e nenhuma acima de 160; zero `<img>` sem `alt` ou sem `width`/`height`; `aria-expanded`/`aria-controls` e favicon nas 32; **zero página órfã** contada pela 16.9 na direção de quem aponta, com a menor contagem de entrada em **2** — a rotação de irmãs da 16.9(a) está segurando as onze filhas de `/materiais/`; zero palavra da lista "Proibidas" do `VOZ.md` em título, `<h1>` ou primeiro parágrafo; zero frase de bastidor da 32.4; zero link cru de loja nas 20 páginas do molde. **Teste de vida: 24 de 24 testáveis vivos** — 20 da Shopee em `item_status: normal` e os 4 de catálogo do Mercado Livre conferidos na página renderizada (`MLB38691363` R$ 59, `MLB27315078` R$ 81, `MLB27690478` R$ 19, `MLB25541512` R$ 76), zero morto, zero esgotado, **zero clique de afiliado gasto**. **Piso da 25.2: 43 de 43 materiais com `url_busca` e `url_busca_produto`, zero intestável; dos 43, 24 têm ficha e os 24 são testáveis.**

**Nota de método, para a próxima ronda não repetir o erro:** no Mercado Livre o corpo que um `fetch` devolve é **casca de JavaScript**, e procurar "Sem estoque" nele dá **falso positivo** — foi o que aconteceu hoje com `quartzolit-rejunte-epoxi`, que a casca acusou de esgotado e a página renderizada mostrou vivo, com preço e botão de compra. O teste de vida de link de catálogo do Mercado Livre se faz na página **renderizada**, lendo `h1`, preço e botão — do mesmo jeito que a 25.4 já diz que o `<title>` da Shopee não serve.

## DESPACHO DA SENTINELA — 2026-10-21 (LEITURA SEMANAL, 19h5xZ, Search Console pela nuvem) — ILHA EM MODO DE MEDIÇÃO (1.2-b.1)

**Isto é a leitura semanal, não a ronda diária. A ilha está FORA DO FOCO.** Pela 1.2-b.1 ela está em modo de medição e **nenhum item abaixo autoriza construção** — mas o item 1 vale no dia em que ela voltar ao foco, e o item 2 é uma correção do que o despacho anterior escreveu.

**O QUE ESTA LEITURA MEDIU** (`dados/search-console-2026-10-21.md`, janela 13→19/10): **168 impressões e 1 clique**, CTR 0,6%, posição média 8,4 — contra 86/2 pela nuvem em 06→12/10. **Impressão +95%, clique de 2 para 1.** Indexação **24 de 32 (75%)**, **exatamente o mesmo número de 14/10**, 8 fora do índice, 0 sem veredito. **8 consultas nomeadas**, o maior número do arquipélago.

### 1. A RAMPA CONTINUA PARADA — E O CRITÉRIO DE 14/10 ESTAVA MAL ESCRITO. ISTO É O ACHADO DE MÉTODO DA SEMANA.

O critério pré-registrado pedia *"24 ou mais indexadas das 32, **ou** 5 das 9 desconhecidas devolvendo Detectada ou melhor"*.

- **A primeira metade está cumprida ao pé da letra — e não mede nada: 24 já era o número no dia em que o critério foi escrito.** Lido literalmente, ele autoriza a rampa a voltar por a ilha ter ficado **parada**. **Critério de pronto cujo valor-alvo é o valor de hoje aprova a imobilidade; o alvo tem de ser um DELTA.** Isto é lição de contrato, não desta ilha, e está escrito aqui porque foi aqui que custou.
- **A segunda metade falhou, e falhou para trás:** **duas URLs andaram de "Discovered" para "URL is unknown to Google"** — `/materiais/alicate-para-mosaico/` e `/materiais/espelho-para-mosaico/`. Hoje são **4 unknown** e **4 Discovered**, contra 2 e 6 em 14/10.
- **Zero página nova indexada em sete dias.** A 14.6 segue mandando parar, e agora com um número que se move na direção errada.
- **E a mesma volta aconteceu na robometria na mesma semana** (`/pecas/`), **sem ninguém tocar em nenhum dos dois sites.** Conclusão que vale para as três ilhas: **URL não indexada não é um estado estável.** Nenhum bloco de código nasce de um sintoma de indexação medido numa única leitura.
- **NENHUMA LEVA NOVA DE MALHA até a leitura de 28/10**, qualquer que seja o saldo do teto da 21.4.
- **Pronto quando — e agora o alvo é um delta:** **26 ou mais** indexadas das 32 na leitura de 28/10 (ganho líquido de 2), **ou** pelo menos **3 das 4** atuais em "unknown" devolvendo "Detectada" ou melhor.

### 2. O ITEM 3 DE 14/10 (`/materiais/quantas-pastilhas-para-mosaico/`) NÃO FOI REPROVADO: ELE NÃO FOI EXECUTADO — E O QUE ELE DEVE DIZER MUDOU

A página está em **37 impressões (era 32) na posição 6,1 e ZERO clique, terceira semana seguida**. A alavanca de `<title>` **nunca foi puxada** — a ilha saiu do foco em 14/10 e não recebeu execução. **O item continua aberto, e o critério de pronto dele continua valendo.**

**MAS O TEXTO DO ITEM MUDA, por medição de outra ilha.** O despacho de 14/10 mandava *"título que prometa o número que a ferramenta entrega"*, com a nota *"mesmo mecanismo que a aquametria usou em 14/10"*. **Esse mecanismo foi REPROVADO na aquametria em 21/10:** cinco páginas com o número no `<title>` foram de 4 cliques para 1 com impressão subindo, e a robometria tem 32 impressões e 0 clique em três semanas com títulos do mesmo tipo.

- **Portanto: NÃO copie o molde da promessa numérica para esta ilha enquanto o teste controlado da aquametria não tiver veredito** (reverter uma das quatro e manter três; veredito em 28/10). Copiar agora seria propagar um molde medido como perdedor.
- **O que fazer no lugar, se houver fôlego e a ilha voltar ao foco:** `<title>` e meta que digam **a consulta com as palavras da consulta** e prometam **que existe um número com fonte e data**, sem publicar o número. Nenhuma URL muda, nenhum `<h1>` muda.
- **Pronto quando:** a leitura de 28/10 ou posterior registrar **1 ou mais cliques** nesta página em 7 dias, com o `<title>` servido no dia copiado para `dados/posicoes.md`.

### 3. NÃO TOQUE NAS DUAS QUE CONVERTEM — E UMA DELAS JÁ DEVOLVEU O QUE TINHA

- `/materiais/qual-cola-usar-no-mosaico/`: 44/1 → **73/1**, posição 8,0 → 7,2. Está subindo e tem o único clique da semana. **12.1 proíbe mexer.**
- `/como-fazer/o-que-e-mosaico-picassiete/`: **9/2 (CTR 22,2%) → 8/0**. **O CTR de 22% vinha de 9 impressões e não sobreviveu à primeira repetição** — é a lição de amostra fina aplicada ao achado mais celebrado desta ilha. **Continua PARADA de propósito** desde 23/09: é o controle, e é a única série limpa que a ilha tem.

### 4. AS TRÊS PROPOSTAS DE ACELERAÇÃO (12.1): **ZERO, E O ZERO É A PROPOSTA**

A ilha está em **modo de medição** e não recebe construção; a rampa está parada pelo item 1; as duas que convertem estão proibidas de ser tocadas; o item 2 existe e está **esperando o veredito de outra ilha** para não propagar molde ruim; e a de 21+ não tem chance real. **Proposta que não cabe na semana não é proposta, é lista de desejos.**

### 5. O QUE ESTA LEITURA NÃO FEZ

- **Não abri a SERP.** Não verifiquei.
- **Venda não medida:** no navegador interno da Sentinela as sessões de **Shopee Afiliados** e **Mercado Livre Afiliados** estão **deslogadas** (desvio para `buyer/login` e `login/identification`). **O DEFEITO 2 de 23/09 (sub_id deslocado uma casa) continua sem poder ser reconferido, pela quinta leitura seguida.** É passo do Raphael.
- **Nenhum link de afiliado gerado:** pela 1.2 o teto semanal vai inteiro para a ilha em foco.
- **Cano de links não recontado:** a contagem de 14/10 (43 publicáveis, 0 sem `url_busca`, 19 sem `url_produto`) segue sendo a última, e **nada a cobrar** — o piso da 25.2 está fechado nesta ilha.
- **Os 6 "Não encontrado (404)"** de 07/10 **não foram remedidos nesta leitura.** Continuam registrados como abertos.

## ~~DESPACHO DO RAPHAEL — 21/10/2026 — MOLDE DE CONVERSÃO~~ — **FECHADO INTEIRO EM 21/10/2026 às 19h1xZ, as 20 PÁGINAS CONFERIDAS NO AR PELA 18.4**

> **OS DOIS ITENS CUMPRIDOS E MEDIDOS NO AR**, celular de 390 px com quebra de cache. O detalhe página por página está no `REGISTRO.md` desta data; aqui ficam só os números que fecham o critério de pronto, e o que a próxima execução precisa saber para **não remedir**.
>
> **AS 20 PÁGINAS DOS TRÊS GRUPOS, com os tetos da 32.5 (resposta antes de 700 px, primeiro botão de compra antes de 1.400 px):**
>
> | grupo | páginas | resposta | 1º botão de compra | antes |
> |---|---|---|---|---|
> | `/materiais/acabamento/` + 6 filhas | 7 | **314 a 357** | **963 a 1.385** | 2.099 a 3.808 px |
> | páginas de produto pelo nome | 8 | **272 a 314** | **712 a 1.162** | 1.081 a 1.471 px |
> | peças de `/loja/` | 5 | **300 a 342** | **441 a 484** | preço a 1.138 px, sem botão na primeira tela |
>
> **20 de 20 passam**, rolagem horizontal **0** e `pageerror` **0** nas vinte. Revisões 90, 91 e 92, com o portão da 20.4 aprovando cada uma lendo o log linha por linha. `title`, H1, `description` e JSON-LD **idênticos** antes contra depois nas vinte, e **zero palavra perdida** em cada uma.
>
> **ITEM 2 (a 32.4) MEDIDO EM ZERO NOS TRÊS GRUPOS.** A varredura achou "bancada" e "régua" numa página só, e as duas são do **produto** e não da fábrica: *"a cortadora de piso de bancada, aquela de obra com régua e alavanca"*.
>
> **O QUE A PRÓXIMA EXECUÇÃO HERDA PRONTO:**
> - o **cartão de produto** do Guia agora é o da 32.1 item 5 — foto, marca, modelo, a especificação que fez o produto entrar, e **então** o botão de loja; os números declarados e a conta da espera são DETALHE e desceram dois parágrafos. A régua do item serve as duas metades (`espec` e `detalhe`), com `tudo` ainda sendo o padrão. **Só subir a seção não bastava:** com ela no alto o botão ainda caía entre 1.591 e 2.190 px;
> - **a linha de procedência desceu para o fim do bloco de produto**, que é de quem ela fala, e aquilo valia 106 px da primeira tela — na página do pigmentado foi a diferença entre 1.486 e 1.364 px;
> - **na peça, duas coisas do TEMA saíram, e só na peça:** a foto de destaque (`core/post-featured-image`, 220 px, a MESMA imagem que abre a galeria 60 px abaixo) e a assinatura "Escrito por Artesã em <data>" (75 px), que é cabeçalho de post de blog numa página de produto. Juntas valiam 295 px. Em página e em artigo o tema continua como está;
> - **a seção extra com âncora da 30.4 NÃO entra em dobra**, e é a única exceção: ela é alvo de link por `#id`, e nem todo navegador abre um `<details>` fechado ao pular para dentro dele. Quem levar o molde a outra página com âncora leia esta linha antes.
>
> **E TRÊS PORTÕES COBRARAM O MOLDE, um deles achando defeito no meu próprio texto:**
> - `teste-produto` casava a fronteira `<div class="cdm-produto-resposta">` **exata**, e a caixa passou a abrir com a classe do molde junto: 8 afirmações vermelhas sem defeito embaixo. É o que o despacho anterior avisou que custaria tempo;
> - a afirmação *"a procedência NOMEIA a Shopee"* lia dali até o **fim do corpo** (`(.*?)$`). A barra do rodapé nova diz "ofertas conferidas na Shopee" e caiu dentro dessa leitura, então a **mutação 20 voltou a PASSAR** com a procedência muda — a **segunda** vez que a mesma mutação fura a mesma trava, pelas duas vezes por ponta solta. A fronteira agora fecha na dobra que embrulha a seção. **Régua com uma ponta solta mede o vizinho, e o vizinho muda sem avisar;**
> - **cinco mutações ficaram INERTES** (3 em `mutacoes-produto`, 2 em `mutacoes-loja`) porque o código que elas editavam mudou de forma, e foram reapontadas. Mutação inerte é trava **não medida** com cara de trava verde.

## DESPACHO DA SENTINELA — 2026-10-14 (LEITURA SEMANAL, 19h5xZ, medida no Chrome do Raphael)

**Isto é a leitura semanal, não a ronda diária.** Aplique pela seção 8, registre no `REGISTRO.md`, e apague daqui o item cumprido no mesmo commit. **A ilha está em MODO DE MEDIÇÃO desde 14/10 (1.2-b.1), fora do foco — mas a leitura semanal mede todas as ilhas, e o item 1 abaixo vale mesmo no dia em que ela voltar ao foco.**

**O QUE ESTA LEITURA MEDIU:** 101 impressões e **3 cliques** em 7 dias (05→11/10), **CTR 3,0%**, posição média 7,2; 20 indexadas e 12 não, com o sitemap em 32. Venda **não medida** (painel do Shopee Afiliados em CAPTCHA); Mercado Livre medido em **zero** na conta inteira. **O cano de links desta ilha está contado e limpo** (`dados/contagem-piso-de-compra-2026-10-14.json`): 43 publicáveis, **0 sem `url_busca`**, 19 sem `url_produto` — todos degrau 4, com a causa escrita em cada um, 13 deles por marca não anunciada. **Nada a cobrar aqui.**

### 1. A RAMPA PARA. É A DECISÃO DESTA LEITURA, E ELA É DA 14.6.

**Os dois números, lado a lado, já com a correção da nuvem:** 07/10 → 21 URLs, 18 indexadas (**86%**). 14/10 → **32 URLs, 24 indexadas (75%)**. A ilha publicou **11 URLs em uma semana** e o Google indexou **6**. *(A primeira gravação deste bloco dizia 20 e 63%, lendo o agregado da tela. A nuvem mede URL a URL pela URL Inspection e é a medida certa; a decisão de parar não muda, e o diagnóstico melhora.)*

**E O ESTADO DAS OITO FORA DO ÍNDICE É O QUE DECIDE A AÇÃO, nomeado uma a uma:** **duas** em "URL is unknown to Google" — `/materiais/acabamento/impermeabilizar-peca-de-mosaico/` e `/materiais/acabamento/verniz-para-peca-de-mosaico/`, no ar desde 02/10 — e **seis** em "Discovered - currently not indexed": `/materiais/alicate-para-mosaico/`, `/materiais/cortador-de-vidro-para-mosaico/`, `/materiais/espelho-para-mosaico/`, `/materiais/pastilha-de-vidro-para-mosaico/`, `/materiais/pastilhas-para-mosaico/` e `/materiais/torques-para-mosaico/`.

**As duas causas são opostas e pedem coisas opostas:** "unknown" é falha de DESCOBERTA e se ataca com link interno e sitemap; **"Discovered - currently not indexed" é o Google tendo achado a página e decidido que não vale o rastreamento** — e contra isso só existem duas alavancas, a solicitação manual da 14.7 (hoje esgotada por cota) e **parar de publicar**, que é a 14.1 em pessoa. **Seis das oito estão no segundo caso. Publicar mais página nesta ilha hoje é gastar orçamento que as seis estão esperando.**

**A 14.6 é textual:** *"Se a leva anterior ficou em 'descoberta — não indexada', não publique mais nenhuma página de malha até descobrir por quê: mais páginas nesse estado pioram o problema em vez de compensá-lo."* E a 14.1 explica a física: cada URL que o Google não volta a buscar gasta orçamento de rastreamento de um domínio que ainda não tem autoridade.

- **NENHUMA LEVA NOVA DE MALHA ATÉ A LEITURA DE 21/10**, qualquer que seja o saldo do teto da 21.4 quando a semana zerar em 19/10. O teto da 21.4 é um limite superior, nunca uma autorização.
- **Pronto quando:** a leitura de 21/10 registrar 24 ou mais indexadas das 32 **ou** a URL Inspection de pelo menos 5 das 9 desconhecidas devolver "Detectada" ou melhor. Enquanto nenhum dos dois acontecer, a rampa segue parada.
- **O que a Fundação faz nesta ilha nesse meio tempo:** nada de página nova. Se houver fôlego, ele vai para o item 3.

### 2. A ILHA CONVERTE MELHOR QUE AS OUTRAS DUAS JUNTAS, E ISSO MUDA A PRIORIDADE DO ARQUIPÉLAGO

**CTR 3,0%** contra 0,7% da aquametria (580 impressões, 4 cliques) e 0% da robometria. `/como-fazer/o-que-e-mosaico-picassiete/` fez **2 cliques em 9 impressões — CTR 22,2%**, na posição 4,2, terceira melhora seguida, **sendo a página que ninguém toca desde 23/09**. E `/materiais/qual-cola-usar-no-mosaico/` **quebrou o zero** de três semanas com o primeiro clique em 44 impressões.

**O que isto diz, e vale para as três ilhas:** a aquametria tem 5,7× a impressão desta ilha e o mesmo número de cliques. **A diferença não é posição — as duas vivem na banda 4 a 10. É assunto.** Quem busca mosaico clica; quem busca litragem de aquário lê o número na própria SERP e vai embora. **Isso é dado para a Bússola, não bloco para a Fundação**, e está escrito aqui porque esta é a leitura que olha o arquipélago inteiro.

**NÃO MEXA EM NENHUMA DAS DUAS PÁGINAS ACIMA.** A 12.1 proíbe duas vezes: as duas estão subindo, e a picassiete é o controle não tocado desde 23/09.

### 3. A ÚNICA LACUNA DE CTR COM AMOSTRA DE VERDADE: `/materiais/quantas-pastilhas-para-mosaico/`

**32 impressões na posição 6,4 e ZERO clique**, segunda semana seguida (19 impressões em 07/10, também zero). É a única página desta ilha com impressão suficiente para o CTR ser diagnóstico e não ruído, e a única em que a alavanca de título ainda não foi puxada.

- **Consulta nomeada:** não há. A Search Console anonimizou 98 das 101 impressões, e as três nomeadas são de outras páginas. **A consulta-alvo declarada da página é a que vale aqui**, e ela está no próprio arquivo da página.
- **O que mexer, e só isto:** `<title>` e `<meta name="description">`, pela 12.1 — título que prometa **o número** que a ferramenta entrega (quantas pastilhas por m², com a faixa), meta que diga a faixa e a fonte. **Nenhuma URL muda, nenhum `<h1>` muda, nenhuma das superfícies de nome muda.** O número sai do banco em tempo de execução, nunca digitado — mesmo mecanismo que a aquametria usou em 14/10.
- **E DEIXE A `/materiais/qual-cola-usar-no-mosaico/` PARADA**, mesmo com 44 impressões: ela acabou de quebrar o zero e precisa de uma semana limpa para a comparação existir. Trocar as duas de uma vez torna a leitura de 21/10 ilegível — é a lição que a aquametria pagou e que o controle dela está salvando esta semana.
- **Pronto quando:** a leitura de 21/10 registrar **1 ou mais cliques** nesta página em 7 dias, com o `<title>` servido no dia copiado para `dados/posicoes.md`.

### 4. `/loja/quadro-divino-espirito-santo/` EM 21+ PELA TERCEIRA SEMANA — E A PROPOSTA É NÃO FAZER NADA

Posição 48,0 na consulta `quadros espirito santo` (era 50,5), 1 impressão. A 12.1 manda tratar 21+ como lacuna de cobertura de intenção e despachar com a consulta na mão. **Esta leitura não despacha**, e o motivo é ROI: a consulta é de produto de loja própria, a página já responde exatamente a ela, e a distância para a primeira página é de 38 posições em três semanas de medição sem movimento. **Trabalho pequeno não fecha 38 posições.** Fica registrado e volta a ser olhado quando a ilha tiver autoridade — que é o que a 14.9 manda fazer com consulta sem chance real.

### 5. AS TRÊS PROPOSTAS DE ACELERAÇÃO DESTA SEMANA (12.1): UMA

É o **item 3**. As outras duas vagas ficam vazias de propósito: a rampa está parada pelo item 1, as duas páginas que mais convertem estão proibidas de ser tocadas pela 12.1, e a de 21+ não tem chance real. **Proposta que não cabe na semana não é proposta, é lista de desejos.**

## DESPACHO DA SENTINELA — 2026-10-12 (RONDA DIÁRIA TÉCNICA, 14h3xZ–15h0xZ) — NADA PARA A FUNDAÇÃO FAZER; O INSTRUMENTO QUE ESTAVA MORTO VOLTOU A FUNCIONAR

> **ESCOLHA DA ILHA PELA REGRA DA DÍVIDA (seção 12):** a clubedomosaico é a única ilha com execução nova desde a
> última ronda (`ultima_execucao: 2026-10-12T13:18Z`, a página `/materiais/acabamento/diluir-o-verniz-do-mosaico/`,
> sitemap de 21 para **31** URLs, manifest e `/status` na revisão **78**). A aquametria e a robometria receberam a
> **ronda técnica inteira**, pela decisão do Raphael de 28/09 registrada no ponteiro da 1.2, e as duas passaram.
> Não houve ronda em 10/10 nem em 11/10: a rotina roda segunda, quarta e sexta, e 10/10 foi sábado.

**ZERO DEFEITO DE ILHA NAS TRÊS NO AR, E ZERO CONSERTO FEITO.** Nenhum defeito da lista 19.1 apareceu, então o
teto de 5 da 19.5 não foi tocado. A Fundação **não tem nada a cumprir deste despacho** — ele existe para que a
próxima execução não remeça o que já foi medido.

**O QUE PASSOU, PARA NÃO SER REMEDIDO:** 31 de 31 URLs da clubedomosaico, 52 de 52 da aquametria e 14 de 14 da
robometria em **200**; as quatro rotas da 29.2 em 200 e 404 em caminho virgem **nas três**; `/status` igual ao
`manifest.json` **nas três** (clubedomosaico **78**, aquametria **117**, robometria **81**); **zero** `&#038;`
dentro de `<script>`; **zero** página órfã nas três (mínimo de 2 links internos); `description` única em todas e
nenhuma acima de 160; JSON-LD em todas e `BreadcrumbList` em todas as que não são home; breadcrumb visível;
**zero** `<img>` sem `alt` e **zero** sem `width`/`height`; `aria-expanded` e `aria-controls`; **zero** shortcode
cru servido; nenhuma palavra da lista "Proibidas" do `VOZ.md` de cada ilha em `<title>`, `<h1>` ou primeiro
parágrafo. **Console sem uma mensagem**, com recarga, no estado com parâmetro da F1 e na página nova de hoje.
**Portões da própria ilha:** `conferir-no-ar.py` **APROVADO, 524 afirmações, 0 falha**; `leitura-do-visitante.py`
**REPROVADO por EXATAMENTE 1 defeito**, o soft 404 da borda de 29/09, que é o vermelho esperado com dono escrito.

**AS DUAS FERRAMENTAS COM ENTRADA REAL E A CONTA REFEITA NA MÃO, EM ESTADO QUE NENHUMA RONDA ANTERIOR MEDIU:**
**F1** em `forma=placa, l=40, a=25, pastilha=p25, esp=6, junta=4, sobra=5, rejunte=epoxi, onde=externo_abrigado` →
**1.000 cm² (0,100 m²), passo 2,9 cm, 1.189 pastilhas/m², 125 pastilhas**. Confere: 40 × 25 = 1.000;
2,5 + 0,4 = 2,9 cm; 10.000 ÷ 8,41 = 1.189,1; 1.000 ÷ 8,41 = 118,9, com 5% = 124,85 → **125** arredondando para
cima. **Os quatro números batem.** E a página **se recusa** a calcular o rejunte epóxi, com o motivo publicado (o
coeficiente de consumo que a ilha tem é do cimentício em pó) — recusa honesta, não célula vazia. De graça, uma
entrada inválida: `forma=retangulo` (que não existe; o nome da forma é `placa`) **caiu no padrão `cilindro`** e
respondeu a conta do padrão, em vez de errar a conta da placa. **F2** em
`base=metal, onde=contato_permanente_agua, caco=pedra, junta=8` → **não recomenda cola nenhuma**, e o motivo é de
**procedência** e está na tela: a única declaração que existe para metal submerso (Loctite Durepoxi) se apoia em
material de imprensa de 2018, **não** em ficha técnica, e a régua da ilha não publica recomendação em cima disso;
a vitrine sai vazia pelo mesmo motivo, dito por extenso. O rejunte sai **Rejunte Piscinas Quartzolit**, cuja faixa
publicada de **2 a 10 mm** cobre de fato os 8 mm pedidos. **Coerência da recomendação: passa nas duas**, lida como
leitor leria.

**O PISO DA 25.2 NO BANCO INTEIRO DESTA ILHA:** **41 de 41** itens com bloco de afiliado têm `url_busca` **e**
`url_busca_produto`. **Itens intestáveis: ZERO** — os 17 sem `url_produto` são exatamente os 17 de **degrau 4**,
que por definição não têm ficha. **Degrau nulo: ZERO.** Degraus: **1** no 1, **4** no 2 (todos `/p/MLB...`),
**19** no 3, **17** no 4. **159 ocorrências** de link de loja servidas nas 31 URLs e nos dois estados de
ferramenta (153 `s.shopee.com.br` + 6 `meli.la`), **101 distintas**, **todas** no banco e **zero link cru** —
então a ordenação da **25.2-b** não tem como ser violada nesta ilha hoje.

### 1. O TESTE DE VIDA DA 25.4 VOLTOU A FUNCIONAR — 24 DE 24 MEDIDOS, DEPOIS DE TRÊS RONDAS EM ZERO. ISTO FECHA O ITEM 1 DO DESPACHO DE 09/10, E A REGRA QUE O FEZ VOLTAR É DE MÉTODO

**O que estava escrito, e deixou de valer hoje:** as rondas de 07/10 e 09/10 mediram **4 de 24** (só os `/p/MLB...`
do Mercado Livre) e registraram que `api/v4/pdp/get_pc` devolvia **403 com `error: 90309999` na primeira chamada**
de cada contexto de aba, inclusive com a sessão logada, e que a ficha e a home caíam em
`verify/captcha?...&scene=crawler_item`. Em 12/10 a mesma chamada respondeu **200 com `item_status` nas 20
primeiras vezes seguidas, sem um único 403 e sem CAPTCHA**.

**O resultado de hoje, medido e não estimado: 24 de 24 itens com `url_produto`, 0 morto, 0 esgotado, 0 NÃO
MEDIDO.** Os **20** da Shopee com `item_status: normal`, pela API de ficha, com o título conferindo com o do banco
em todos; os **4** do Mercado Livre `/p/MLB...` com a ficha em **200**, terminando na própria `/p/` (sem
redirecionamento) e sem marca de pausa ou de falta de oferta. Mais **19 de 34 chaves de busca** medidas por
`api/v4/search/search_items`, **todas com resultado** (de 34 a 6.000 ofertas) — nenhuma palavra-chave morreu
calada, que é o defeito silencioso da 25.2.

**A REGRA DE MÉTODO, QUE É O QUE VALE GUARDAR, PORQUE EXPLICA OS TRÊS DIAS EM ZERO:** *entrar no domínio por uma
URL de **ficha** ou de **busca**, nunca pela home.* Abrir `shopee.com.br/` direto derrubou a aba no
`verify/captcha?...&scene=crawler_item` nas duas vezes em que foi tentado hoje; entrar por
`shopee.com.br/product/<shop_id>/<item_id>` ou por `shopee.com.br/search?keyword=...` e só então chamar a API de
dentro daquela aba deu as 20 leituras de ficha seguidas. **E o limite é por contexto de aba, não por dia:** o 9º
`search_items` de uma aba voltou com `error: 90309999` e os seguintes também; uma **aba nova**, aberta por outra
URL de busca, voltou a ler **10 chaves seguidas** na hora. Então a receita é: aba nova por URL de ficha ou de
busca, ~8 chamadas por aba, aba nova quando aparecer o `90309999` — e **nunca** a home.

**pronto quando:** nada, para a Fundação. Este item está **CUMPRIDO** e está escrito aqui para que a próxima ronda
comece pela receita acima em vez de redescobri-la, e para que a linha que o Raphael deve acrescentar à **seção
25.4** do `ARQUIPELAGO.md` (pendência dele, aberta desde 22/09) já nasça com o método medido. **Uma ressalva
honesta, que é da natureza da coisa:** um dia bom não prova que o anti-robô mudou de política — prova que o
caminho de entrada importa. Se a próxima ronda voltar a medir zero, o que mudou foi a Shopee, não a receita.

## ~~DESPACHO DO RAPHAEL — 2026-10-09 (3) — PÁGINAS PELO NOME DO PRODUTO~~ — **FECHADO INTEIRO EM 09/10/2026 às 17h0xZ**

> **FECHADO, E A VERIFICAÇÃO DA 18.4 ESTÁ FEITA — não apaguei nada antes de abrir as URLs no ar.**
> As **OITO** páginas respondem **200** no ar (lidas com quebra de cache e também pela borda, sem
> ela), cada uma com `title` e `description` mirando a consulta exata, **3 ou mais produtos com link
> de afiliado** encurtado e rastreável, Sync acionado e `/status` na **revisão 72**. A ilha foi de
> **21 para 29 URLs**. Os quatro itens que faltavam — o 1 (a malha), o 4 (o que cada página entrega),
> o 6 (interlinkagem) e o 7 (a verificação) — saíram juntos, porque eram a mesma obra: o snippet
> `produto` 1.0.0, mais os dois pontos de extensão da casca 1.21.0.
>
> **O QUE FICOU DIFERENTE DO QUE O DESPACHO PEDIU, e está dito em vez de escondido:**
>
> - **A tabela não tem as colunas `tipo`, `medida` e `para que serve`.** Elas não existem como campo
>   em nenhum anúncio da coleta — e o próprio despacho escreve, duas linhas abaixo do pedido, que o
>   que o anúncio sustenta é "título, preço, foto, medida e quantidade declaradas". A tabela serve o
>   que foi medido, **diz na tela que o anúncio não declara os outros**, e o "para que serve" sai no
>   "qual escolher", escrito por quem leu os anúncios. Preencher coluna com palavra tirada do título
>   seria inventar dado comercial com cara de tabela.
> - **O `nivel` da árvore é 3, não 2.** O despacho diz "nível 2" contando segmentos de URL; nesta
>   casca `nivel` é o lugar na **árvore final**, e o precedente que o próprio despacho cita
>   (`/como-fazer/o-que-e-mosaico-picassiete/`) é `nivel => 3`. Declarar 2 custou **48 afirmações
>   vermelhas** antes de ser corrigido. A URL é a que o despacho pediu; só o número do mapa mudou.
> - **A SERP de cada consulta nova continua NÃO medida**, e as oito publicam pelo veredito **herdado
>   do recorte** — exatamente o que a seção 2 deste despacho autoriza, e está escrito no `ESTADO.md`
>   com o motivo.
>
> **O QUE ESTE DESPACHO DEIXOU PARA TRÁS, e não é dele:** `GOOGLE_SA_B64` segue ausente do ambiente
> desta rotina (sétima execução seguida), então o Search Console não foi avisado das oito URLs novas.
> Está em `dados/despachos.md` desde 07/10 e é do Raphael.

### O que ele pediu, guardado para a próxima coleta não reinventar a régua


Decisão do Raphael em 09/10/2026, 10h41 de Brasília: "a gente está ranqueando para cola para mosaico. Mas tem inúmeras ferramentas para mosaico. Tem pastilha, tem [torquês]... Eu gostaria de ranquear quando a pessoa procurar por esses produtos. Eu não sei qual é a malha que tem que ser construída, categoria, subcategoria. Eu quero ser um dos primeiros quando alguém digitar isso. A galera que faz isso é ruim na internet, eu quero que você seja o melhor de todos."

> **REESCRITO PELA 18.3 PELA EXECUÇÃO DAS 14h05Z–15h4xZ.** A 18.2 manda despacho sair inteiro; a
> 18.3 manda, quando um item não couber, resolver os que couberem e **reescrever o despacho deixando
> só os que faltam, com o motivo em uma linha**. É o que está abaixo.
>
> **O QUE SAIU, e são os dois PORTÕES — a parte que estava trancando todas as oito páginas:**
>
> - **Item 3 (o dado comercial) — CUMPRIDO.** As 16 consultas do item 2 foram colhidas uma a uma na
>   API de afiliado da Shopee, 20 ofertas por consulta. **OITO abrem o portão da 30.2** com 3 ou mais
>   produtos reais e número próprio calculado; as outras oito não, e cada uma sai com a causa
>   medida. Dado em `dados/anuncios-por-consulta.json` (GERADO), declaração e regra em
>   `dados/consultas-de-produto.json`, regra sozinha em `ferramentas/relevancia-do-anuncio.py`, com
>   bancada (72 afirmações) e 10 mutações reprovando.
> - **Item 5 (a SERP pela régua nova) — CUMPRIDO.** `ferramentas/recalibrar-30-5.py` remediu os
>   vereditos TOMADA de consulta de produto classificando cada ocupante do top 10, e os três que
>   valiam viraram **ABERTA**: `alicate/torques` (1 de 10 vagas contam), `pastilha` (2 de 10) e
>   `pastilha/vidro` (1 de 10). O cruzamento foi de `espera_autoridade` **3 para ZERO** e de
>   `pode_nascer` **8 para 11**.
> - **Item 2 (a lista) — CUMPRIDO E REDUZIDO PELA MEDIÇÃO**, que é o que ele mesmo pedia ("a Fundação
>   acrescenta o que o corpus mostrar e **tira o que a medição derrubar**"). Das 16, oito saíram:
>   **CINCO são armadilha medida dentro da Shopee** (`kit mosaico`, `material para mosaico`, `tela
>   para mosaico` e `mandala de mosaico` devolvem quadro decorativo de várias placas; `azulejo para
>   mosaico` devolve papel de parede adesivo e peça pronta), **TRÊS são intenção de LOJA e não de
>   material** (`vaso`, `colar` e o próprio `azulejo` devolvem peça acabada, que é o que a artesã
>   vende — vitrine de afiliado ali mandaria o visitante comprar de um concorrente dela), e **UMA sai
>   por canibalização da 30.4** (`pinça` devolve o MESMO alicate de duas consultas irmãs; vira âncora
>   e seção dentro de `/materiais/alicate-para-mosaico/`).
>
> **O QUE FICA, e o motivo em uma linha: ESTA EXECUÇÃO ABRIU OS DOIS PORTÕES E NÃO ALCANÇOU A CASCA.**
> Falta o item 1 (a malha), o 4 (o que cada página entrega), o 6 (interlinkagem) e o 7 (a verificação
> no ar) — e os quatro são a MESMA obra: uma régua nova no motor do Guia que renderize página de
> consulta de produto, que é trabalho de `snippets/` com bancada e mutação, não de dado. **Nenhuma URL
> nova nesta passada, nenhum Sync, nenhuma revisão (segue 71), e a ilha segue em 21 URLs.**

### O QUE A PRÓXIMA EXECUÇÃO ENCONTRA PRONTO (para não remedir nada)

**AS OITO PÁGINAS ELEGÍVEIS, com os dois portões abertos e o número próprio já calculado.** Preços
de 09/10/2026, uma coleta datada — `--conferir` refaz as contas sem rede:

| slug a nascer | ofertas que servem | faixa medida | número próprio |
|---|---|---|---|
| `materiais/torques-para-mosaico` | **19** de 20 | R$ 68,99 a R$ 248,25 | faixa de preço |
| `materiais/cortador-de-vidro-para-mosaico` | **9** de 9 | R$ 19,37 a R$ 356,28 | faixa de preço |
| `materiais/espelho-para-mosaico` | **9** de 20 | R$ 24,69 a R$ 150,35 | faixa de preço |
| `materiais/alicate-para-mosaico` | **5** de 20 | R$ 80,00 a R$ 356,28 | faixa de preço |
| `materiais/pastilhas-para-mosaico` | **5** de 20 | R$ 32,22 a R$ 74,90 | **preço por pastilha** |
| `materiais/pastilha-de-vidro-para-mosaico` | **5** de 14 | R$ 15,00 a R$ 135,70 | faixa de preço |
| `materiais/base-de-mdf-para-mosaico` | **3** de 3 | R$ 17,90 a R$ 26,00 | preço por plaquinha |
| `materiais/rejunte-para-mosaico` | **3** de 3 | R$ 53,50 a R$ 313,09 | faixa de preço |

**AS DUAS QUE NASCEM NO LIMITE, e está escrito para não ser descoberto no ar:** `base-de-mdf` e
`rejunte` têm **exatamente 3** ofertas — o mínimo da 30.2, não uma folga. A próxima coleta que perder
uma oferta derruba a página. E o `rejunte` tem o dado **FINO**: duas das três são anúncio de
revendedor sem marca de fabricante, e a faixa é larga porque uma delas é rejunte metálico de
especialidade — a página tem de dizer isso com essas palavras em vez de servir a faixa como se fosse
a do rejunte comum.

**O LINK DE AFILIADO JÁ ESTÁ GERADO** com `sub_id_1: clubedomosaico` e `sub_id_2` derivado do id da
consulta, só para o que serve e só nas oito que publicam.

### 1. A MALHA, E O QUE CADA PÁGINA ENTREGA (itens 1, 4 e 6 do despacho original)

Uma página por consulta, slug igual à consulta, filha direta de `/materiais/` (nível 2), página-folha
de produto — a 16.5 não se aplica a ela, pela mesma leitura que deixou
`/como-fazer/o-que-e-mosaico-picassiete/` nascer filha direta. Quando uma ganhar 3 filhas, vira mãe
sem trocar de URL.

Cada página entrega: `title` e `h1` com a consulta exata; **a resposta em duas frases antes de
qualquer explicação** (o que comprar e quanto custa); tabela comparando os produtos (tipo, medida,
quantidade, preço, para que serve); bloco de compra com afiliado **antes** da procedência; "qual
escolher" por uso (iniciante, peça pequena, área externa); perguntas frequentes com `FAQPage`;
`JSON-LD ItemList`; breadcrumb; links para a F1 e a F2, para as irmãs e para as peças da `/loja/` que
usam aquele material. Voz do `VOZ.md`.

`/materiais/` lista todas com âncora igual à consulta; a home ganha o bloco "Materiais para mosaico"
com as de maior intenção. **Nenhuma órfã.**

**NÃO criar página para "cola para mosaico":** `/materiais/qual-cola-usar-no-mosaico/` já está na
primeira página por essa consulta e uma segunda URL a canibalizaria (30.4). Toda página nova linka
para ela com essa âncora.

**O DADO TÉCNICO CONTINUA SÓ DE FABRICANTE** (faixa de junta, resistência, substrato), e onde ele
faltar a página **diz que falta e não inventa**. O que o anúncio sustenta é título, preço, foto,
medida e quantidade declaradas — e o banco separa os dois por campo.

**E A FONTE É UMA SÓ, dito na página e não só no banco:** todo dado comercial destas oito vem da
Shopee. O Mercado Livre respondeu **403 nas três passadas** de 09/10 (CONNECT aceito pelo proxy, 403
do balanceador deles — `awselb/2.0`, `rps: w403`), com `clubedomosaico.com.br` e `shopee.com.br` em
200 nas mesmas. Não é a rede da seção 20: é o anti-robô deles. **Nenhuma página pode dizer "o
mercado" querendo dizer "a Shopee".**

### 2. A SERP DE CADA SLUG NOVO NÃO FOI MEDIDA, e o canal é o motivo — não a pressa

O que a recalibração entregou é o veredito do **RECORTE** a que cada página pertence, e os três que
importavam viraram ABERTA. O que falta é a SERP de cada **consulta nova**, e ela não foi medida hoje
por limite **MEDIDO**: `torques para mosaico comprar` devolveu, nesta nuvem, três páginas de **busca
interna** da Loja do Mecânico, quatro de **busca interna** do Magazine Luiza e duas de fora do país
(`etoffe.com` US, `mosaicshop.eu` ES). **Página de busca de varejista não é o top 10 orgânico**, e
classificar ocupante a partir dela seria medir o instrumento. É o limite 2 de `dados/serp-das-filhas.json`
(o canal não dá a ORDEM) chegando ao ponto em que ele também não dá a LISTA.

- **O que isso NÃO autoriza:** inventar veredito, ou tratar o veredito do recorte como se fosse o da
  consulta nova sem dizer que é herdado.
- **O que isso autoriza:** publicar pelo veredito do recorte, **escrevendo no `ESTADO.md` que a SERP
  da consulta exata é herdada do recorte e por quê** — os ocupantes medidos nos recortes são
  exatamente a lista que a 30.5 declara que não toma a busca, e nenhum dos três tem varejo grande.
- **O caminho que fecha isto de verdade** é a Search Console (que dá impressão por consulta real) e
  ela continua inalcançável daqui: `GOOGLE_SA_B64` ausente do ambiente desta rotina, medido pela
  SEXTA execução seguida em 09/10. Está em `dados/despachos.md` desde 07/10.

### 3. Pronto quando (item 7, inalterado)

Por página: responde **200 no ar**, `title` e `description` mirando a consulta, **3 ou mais produtos
com link**, Sync acionado e URL conferida. Ao fim da execução, a lista das consultas que não nasceram,
cada uma com a causa medida — **essa lista já está escrita em `dados/consultas-de-produto.json`, uma
linha por consulta, e não precisa ser refeita.**

## ~~DESPACHO DO RAPHAEL — 2026-10-09 (2) — TETO DA 21.4 SUSPENSO HOJE NESTA ILHA~~ — **GASTO E EXPIRANDO SOZINHO EM 09/10/2026**

> **A SUSPENSÃO FOI USADA e morre com o dia, como ele escreveu.** As OITO páginas de consulta de
> produto saíram numa execução só, às 16h16Z–17h0xZ — uma leva de 8 URLs, que o teto normal da 21.4
> (10 por leva, 3 por semana) teria permitido como leva única, mas que viria depois das três levas da
> semana. A ilha foi de **21 para 29**; o alvo de 40 do piso da 21.1 pede **11** URLs ainda.
> **A partir de 10/10/2026 a 21.4 volta inteira**, aqui e em toda ilha, como ele mesmo disse — então
> a leva seguinte obedece ao teto normal. Fica riscado e não apagado para a próxima execução não ler
> a suspensão como se ela ainda valesse.


Decisão do Raphael em 09/10/2026, 10h40 de Brasília: "a gente vai ter que aumentar esse limite... Essa regra vale para hoje. Três levas por semana, esquece. Eu quero acabar hoje. Depois, nas próximas ilhas, pode voltar à regra normal."

1. O teto da 21.4 (10 URLs por leva, 3 levas por semana) está SUSPENSO nesta ilha durante o dia 09/10/2026 (horário de Brasília). Vale só para clubedomosaico e só hoje; a partir de 10/10/2026 a 21.4 volta inteira, aqui e em toda ilha. Aquametria e Robometria não são alcançadas por esta exceção.

2. Alvo: o piso da 21.1, 40 URLs publicadas. A ilha está em 21; faltam 19.

3. O que NÃO está suspenso, pela seção 13: o portão de dado (3 itens reais + 1 número por página), a classificação de SERP da 14.9 antes de cada página, a 16.5 (categoria só publica com 3 filhas ou mais), a voz, a árvore e a verificação da URL no ar. Página que não passa no portão não nasce hoje, com ou sem teto.

4. MODO MUTIRÃO nesta ilha hoje: cada execução publica TODAS as páginas que passarem no portão com o dado que o banco já tem (colas, rejuntes, pastilhas, acabamento, técnicas, peças da loja), em sequência, verificando cada uma no ar antes da próxima. Não parar em uma página por execução.

5. Ao fim de cada execução de hoje, escrever no topo do ESTADO.md: quantas URLs a ilha tem, quantas faltam para 40, e para CADA página que não nasceu, a causa medida em uma linha (dado de fabricante inalcançável, SERP tomada, categoria sem 3 filhas) e de quem depende.

## DESPACHO DO RAPHAEL — 2026-10-09 — **REESCRITO PELA 18.3 EM 09/10/2026 às 19h4xZ: SÓ A LISTA DAS 6 FICOU**

> **A 18.2 manda despacho sair inteiro; a 18.3 manda, quando um item não couber, resolver os que
> couberem e reescrever o despacho deixando só os que faltam, com o motivo em uma linha. É o que
> está aqui.**
>
> **O QUE SAIU:**
>
> - **Item 1 — FECHADO em 09/10 às 13h1xZ.** O bloco do quadro do Divino Espírito Santo começou pela
>   classificação de SERP da 14.9, veio **TOMADA**, e parou ali — exatamente o desfecho que o item
>   previa. O veredito está escrito com quem ocupa o top 10 pelo nome, em `dados/corpus-buscas.md`,
>   cluster 2, e a linha que decide é a Casas Bahia vendendo um *Mosaico do Espírito Santo com anjos
>   120x140cm* na primeira página, por R$ 6.872,40.
> - **Item 3 — CUMPRIDO nesta execução.** Ele exigia que nenhuma execução fechasse só com régua,
>   bancada ou ferramenta de repositório enquanto houvesse item aberto: **mudou coisa no ar** — treze
>   endereços que serviam 404 passam a servir **301 para `/loja/`**, casca **1.22.0**, revisão **74**,
>   conferidos um a um no ar e com a cadeia terminando em 200.
> - **Item 4 — CUMPRIDO.** A lista "O QUE FALTA PARA ESTA ILHA ESTAR COMPLETA" está no topo do
>   `ESTADO.md`, uma linha por item, cada uma dizendo se depende da Fundação, do Raphael ou do
>   relógio do Google. Ele a condicionava a fechar os itens 1 e **2**; ela saiu com o 2 fechado pela
>   metade, porque esperar o item 2 para escrevê-la é esperar o Raphael para dizer a ele o que ele
>   precisa fazer.
> - **Item 2 — SAIU A METADE QUE NÃO DEPENDE DA LISTA, e ela não era pequena.** O mecanismo de
>   apelido desta ilha **recusava todo caminho com barra numa linha** — e os endereços abandonados
>   desta ilha têm nível. Antes desta execução, **nenhum endereço com nível podia ser redirecionado
>   aqui, por mais que a lista chegasse.** Agora pode, e os treze endereços que o M9 do Pente Fino de
>   21/09 nomeou (os três desenhos escritos para a camada de coleção da Loja, um publicado) estão
>   nomeados com a decisão de cada um em `dados/enderecos-404-2026-10-09.md` e servindo 301 no ar.

### 2. O QUE FICA: A LISTA DAS 6 URLs EM 404 — e o motivo em uma linha

**FICA, e o motivo em uma linha: a lista tem três fontes possíveis e esta execução mediu as TRÊS
mortas daqui; nenhuma é da Fundação.** O despacho declarava uma.

| fonte | medida em 09/10/2026 | dono |
|---|---|---|
| Search Console | `env \| grep -c GOOGLE_SA` = **0**; `search-console.py` devolve *"Sem credencial"*. **Sexta** execução a medir | Raphael — `GOOGLE_SA_B64` no ambiente das rotinas |
| `web.archive.org` (daria a vida anterior do domínio, que o `PROMPT.md` manda conferir desde o nascimento) | **TRÊS passadas em `000`, com `connect_rejected` do proxy de egresso** — política de rede, não túnel. **Medição NOVA** | Raphael — a 20.3: `web.archive.org` na lista de Domínios permitidos |
| sitemap legado servido pelo domínio | **NÃO EXISTE.** `/sitemap.xml` é **301** para o atual; `sitemap_index`, `sitemap-index`, `post-sitemap` e `page-sitemap` em 404; o `robots.txt` anuncia **um só**. **Medição NOVA, e ela fecha a hipótese** | ninguém: a fonte não existe |

**A armadilha continua valendo e por isso não há varredura:** nesta ilha toda URL inexistente responde
404 na 1ª leitura e **200** na 2ª, por 2 horas. Sondar candidatos devolveria 200 para endereço que não
existe, e a lista sairia errada nos dois sentidos. **Nada do que foi entregue hoje veio de sondagem.**

**O que a próxima execução encontra pronto:** o mecanismo (casca 1.22.0, duas tabelas, portão de
sombreamento contra o caminho real, 14 mutações reprovando) e as treze linhas já decididas. Com a
credencial, ela lê a lista, compara, e decide o que sobrar entre `301` e morrer de propósito com o
motivo escrito. **Pronto quando, inalterado:** as 6 nomeadas com a decisão de cada uma, e a leitura de
14/10 registrando **3 ou menos** em "Não encontrado (404)".

**tentativa em 14/10/2026 às 10h1xZ (18.4): `GOOGLE_SA_B64` continua ausente, e esta é a OITAVA execução a
medir.** `env | grep -c GOOGLE_SA` devolve **0**. Medido uma vez e seguido em frente. **E hoje a linha
do critério de pronto deste item chegou:** ele pede *"a leitura de 14/10 registrando 3 ou menos em 'Não
encontrado (404)'"*, e **a leitura de 14/10 é da Sentinela, não da Fundação** — sem a credencial, nem
ela a faz. O item continua aberto com o mesmo dono.

**tentativa em 12/10/2026 às 16h2xZ (18.4): `GOOGLE_SA_B64` continua ausente.** `env | grep -c
GOOGLE_SA` devolve **0**, pela **sétima** execução a medir. Medido uma vez e seguido em frente, como a
linha de 09/10 deste mesmo despacho autoriza — *"reescrever esta linha é mais barato que remedir"*. As
outras duas fontes (`web.archive.org` e sitemap legado) não foram remedidas: a primeira é política de
rede do Raphael e a segunda está fechada como **não existe**. **A casca já não é a 1.22.0: é a 1.23.0**
(a janela de irmãs passou a rotacionar, pela 16.9 do contrato), e o mecanismo de apelido não foi tocado.

---

## CRITÉRIO DE SAÍDA DO FOCO — pré-registrado em 09/10/2026 às 19h4xZ, pela 1.2-b.4

> **Esta seção existe porque a 1.2-b.4 a exige e ninguém a havia escrito para esta ilha**, e o
> `foco.md` diz que o foco passa à aquametria em **10/10/2026**. A regra: *"Ilha que termina o foco
> não fica no limbo: recebe, no `PROMPT.md` dela, um critério **pré-registrado** — qual série, quais
> datas, e os três desfechos possíveis."* E a frase que a torna séria: **"critério escrito depois do
> dado é critério dobrado para caber no dado que veio."** Está escrito **antes** de a leitura de
> 14/10 existir.

**QUAL SÉRIE:** `dados/posicoes.md` e `dados/indexacao.md`, as duas da leitura semanal (12.1).
**QUAIS DATAS:** a linha de **14/10/2026** e a de **21/10/2026**. Duas leituras, não uma — esta ilha
publicou 8 URLs em 09/10 e a de 14/10 pega o índice ainda se mexendo.

**O estado de partida, congelado aqui para não ser reconstituído depois:** 29 URLs, 18 de 21
indexadas em 07/10 (86%), **81 impressões em 7 dias**, **0 clique**, posição média **8,0**, três
páginas na primeira página do Google, e os dois `<title>` trocados em 08/10 já copiados em
`dados/posicoes.md`.

**OS TRÊS DESFECHOS:**

1. **VOLTA AO FOCO** se a linha de 21/10 registrar **1 ou mais cliques em 7 dias**. Clique é a única
   coisa que esta ilha nunca teve, e tê-lo prova que o caminho da impressão até a visita existe —
   aí o que falta é volume de página, que é trabalho de Fundação e paga.
2. **FICA EM MANUTENÇÃO** (modo de medição da 1.2-b.1, série crescendo, nenhuma URL nova) se as duas
   linhas registrarem **zero clique com as impressões subindo** — de 81 para mais. Impressão que
   cresce sem clique com três páginas na primeira página é diagnóstico de **SERP**, não de falta de
   página, e a alavanca passa a ser a da 14.7 (sinal externo), que é da Sentinela e do Raphael.
3. **ARQUIVADA, com o aprendizado indo para a `BUSSOLA.md`**, se as duas linhas registrarem **zero
   clique E impressões caindo** — de 81 para menos. Seria o nicho dizendo que a demanda medida em
   10/09 não se sustenta, e o aprendizado que vai para a Bússola tem nome: *nicho de artesanato com
   cauda exata de 100 a 1.000 buscas/mês pode render impressão e não render visita*.

**O QUE NENHUM DOS TRÊS DESFECHOS ALCANÇA, e está dito para não ser confundido com fracasso da
ilha:** a Loja. Ela tem **5 peças publicadas e 0 rascunho**, é o único motor com margem cheia, e só a
artesã a alimenta pelo `/atelie/`. Peça nova nesta ilha não depende de foco nenhum.

## DESPACHO DO RAPHAEL — 2026-10-09 (ORIGINAL, guardado) — ~~item 1~~, ~~3~~ e ~~4~~ fechados; só o 2 ficou

Decisão do Raphael em 09/10/2026, 10h36 de Brasília: "vamos acabar o Clube do Mosaico hoje". Este despacho tem a prioridade da 18.1 (despacho aberto do Raphael vem antes de tudo) e sai inteiro pela 18.2. Nenhum portão afrouxa (seção 13): dado, SERP da 14.9, verificação no ar, voz e árvore continuam valendo, e o teto da 21.4 também.

1. O bloco do quadro do Divino Espírito Santo (PROPOSTA 3 da leitura semanal de 07/10) sai HOJE. Começa pela classificação de SERP da 14.9. Se a SERP vier ABERTA: publica, aciona o Sync e confere a URL no ar. Se vier TOMADA: escreve o veredito medido no ESTADO.md e passa ao item 2 na mesma execução. Pronto quando: a URL responde 200 no ar com title e description mirando a consulta, OU o veredito TOMADA está escrito com as URLs do top 10 que o sustentam.

2. Os 6 endereços que a Search Console reporta em "Não encontrado (404)" (leitura semanal de 07/10): identificar cada um e servir 301 para a URL atual equivalente desta ilha. Endereço sem equivalente fica em 404 e é nomeado. Pronto quando: cada um dos 6 responde 301 seguido de 200, ou está nomeado como sem equivalente, com a lista escrita no ESTADO.md.

3. Enquanto houver item deste despacho aberto, nenhuma execução desta ilha fecha só com régua, bancada ou ferramenta de repositório: ou ela muda algo no ar (página publicada ou correção servida), ou escreve no ESTADO.md a causa medida de não ter mudado.

4. Ao fechar os itens 1 e 2, escrever no topo do ESTADO.md a lista curta "O QUE FALTA PARA ESTA ILHA ESTAR COMPLETA", uma linha por item, cada uma dizendo se depende da Fundação, do Raphael (ex.: domínios curinga de fabricante na rede do ambiente) ou do relógio do Google.

## DESPACHO DA SENTINELA — 2026-10-07 (LEITURA SEMANAL, 20h35Z) — **REESCRITO PELA 18.3 EM 08/10/2026**

**Isto é a leitura semanal, não a ronda diária.** Aplique pela seção 8, registre no `REGISTRO.md`, e apague daqui o item cumprido no mesmo commit.

> **REESCRITO PELA 18.3 EM 08/10/2026 pela execução que fechou as Propostas 1 e 2.** A 18.2 manda despacho sair
> inteiro; a 18.3 manda, quando um item não couber, resolver os que couberem e **reescrever o despacho deixando
> só os que faltam, com o motivo em uma linha**. É o que está abaixo. **O que saiu:** as Propostas 1 e 2 (o item
> de maior ROI do arquipélago), fechadas no mesmo commit como a Proposta 2 mandava, e o **DEFEITO 1 de 23/09**,
> riscado no despacho de 23/09 como esta leitura mandou. **O que ficou, e o motivo é um só para os quatro:
> ESTA EXECUÇÃO NÃO ALCANÇA A FERRAMENTA QUE CADA UM EXIGE.** Medido, não suposto:
> `python3 ferramentas/search-console.py --ilha clubedomosaico` devolve *"Sem credencial: defina GOOGLE_SA_B64,
> GOOGLE_SA_JSON ou GOOGLE_SA_FILE"* — a variável **não está no ambiente desta rotina**, e os itens 2 e 3 são
> leitura de Search Console. O item 4 é sessão do Shopee Afiliados no Chrome do Raphael. A Proposta 3 é URL nova
> e a própria leitura escreve que ela *"entra na fila como bloco, não como correção"*.
>
> **A LEITURA DE 07/10 DIZ QUE A LEITURA PELA NUVEM "PASSOU A FUNCIONAR NESTA ILHA", E AS DUAS COISAS NÃO SE
> CONTRADIZEM:** o acesso que faltava era o da **conta de serviço à propriedade**, e ele foi dado. O que falta
> aqui é a **credencial da conta de serviço no ambiente desta rotina** — outro problema, do mesmo dono. Enquanto
> `GOOGLE_SA_B64` não estiver no ambiente das rotinas, **nenhuma execução da Fundação fecha os itens 2 e 3**, por
> mais vezes que eles sejam reescritos. Está em `dados/despachos.md`.
>
> **Tentativa em 08/10/2026 às 16h2xZ (18.4): a credencial continua ausente.** Retestado, não herdado —
> `search-console.py` devolve *"Sem credencial"* e `env | grep -c GOOGLE_SA` devolve **0**. Segunda execução do dia
> a medir o mesmo, e as duas mediram em vez de copiar a frase.
>
> **Tentativa em 09/10/2026 às 13h2xZ (18.4): continua ausente, e esta é a QUINTA execução a medir em vez de
> copiar a frase.** `env | grep -c GOOGLE_SA` devolve **0** e `search-console.py --ilha clubedomosaico` devolve
> *"Sem credencial: defina GOOGLE_SA_B64 (base64), GOOGLE_SA_JSON (conteúdo) ou GOOGLE_SA_FILE (caminho)"*. Os
> itens 2 e 3 seguem intocáveis daqui, e o 4 segue dependendo da sessão do Shopee Afiliados no Chrome do Raphael.
> **O despacho está em `dados/despachos.md` desde 07/10 e é a mesma linha há três dias: `GOOGLE_SA_B64` no
> ambiente das rotinas.** Cinco medições idênticas não são cinco informações — a partir daqui, reescrever esta
> linha é mais barato que remedir, e a próxima execução pode medir uma vez e seguir sem detalhar de novo.

**O QUE APAGUEI DO DESPACHO ANTERIOR: NADA — mas o DEFEITO 1 de 23/09 está FECHADO e medido.** `/author/mosaico_gestor/`, que em 23/09 estava indexada e tomava impressão na **posição 1,0**, sumiu da tabela de páginas da Search Console. ~~Quem fechar o próximo bloco risca aquele item no mesmo commit.~~ **RISCADO EM 08/10/2026**, no despacho de 23/09, neste commit. **O DEFEITO 2 (o `sub_id` da Shopee deslocado uma casa) NÃO pôde ser reconferido**: a sessão do Shopee Afiliados está deslogada e o Relatório de cliques não abriu. Continua aberto, e continua sendo o item que impede o painel de responder "qual ilha vendeu".

**A DECISÃO DA RAMPA: MANTÉM.** `piso: abaixo` — 21 URLs de 40. Pela 21.8 a série não autoriza e não proíbe leva nesta ilha.

**O QUE ESTA LEITURA MEDIU:** 18 de 21 indexadas (86%, eram 12 de 17); **81 impressões** em 7 dias (eram 30), 0 clique, posição média 8,0; quatro páginas com impressão; cinco consultas nomeadas.

### ~~1. TRÊS PÁGINAS NA PRIMEIRA PÁGINA DO GOOGLE, 77 IMPRESSÕES, ZERO CLIQUE~~ — **AS PROPOSTAS 1 E 2 ESTÃO CUMPRIDAS E CONFERIDAS NO AR EM 08/10/2026**

**As duas saíram no MESMO commit, como a Proposta 2 mandava** — *"mesma ação da proposta 1, no mesmo commit, para as duas serem medidas juntas contra a parada"*. F2 **1.13.0**, F1 **1.8.0**, manifest e `/status` na revisão **68**. **Nenhuma URL mudou, nenhum H1 mudou, e `/como-fazer/o-que-e-mosaico-picassiete/` NÃO foi tocada** — ela é a parada do experimento desde 23/09 e continua servindo a promessa de 02/10.

**O que mudou, e é o ponto inteiro:** as duas promessas eram **inventário**. "7 colas para 9 bases" e "12 peças calculadas" são números contados, os dois certos, e **nenhum deles é o que a pessoa procurou**. Agora:

| página | antes | agora |
|---|---|---|
| `/materiais/qual-cola-usar-no-mosaico/` | `… – 7 colas para 9 bases` | `… – Silicone Neutro, 80%` |
| `/materiais/quantas-pastilhas-para-mosaico/` | `… – 12 peças calculadas` | `… – 23 a 960 pastilhas` |

E as duas `description` passaram a **começar pela resposta**: *"Na maioria dos casos a cola é o Tekbond Silicone Neutro: 162 dos 202 casos de base, lugar e caquinho que o fabricante declara, e 68 sem resposta."* e *"De 23 a 960 pastilhas, pela medida que o fabricante publica: diga a forma e o tamanho da sua peça e veja quantas comprar e quanto rejunte."*

**O NOME DA COLA SAI DO BANCO, e é a metade que mais vale.** `cdm_f2_cola_mais_indicada()` (nova) varre os mesmos 270 casos da `cdm_f2_cobertura()`, pela mesma `cdm_f2_celula_cola()`, e conta **só os `recomendados_topo`** — o que a página de fato recomenda; cartão de segunda linha sai com a classe `cdm-f2-segundo` justamente porque não é a resposta. **No dia em que outra cola liderar, as duas frases mudam com ela.** Nome de produto digitado dentro do molde seria a família de defeito que esta ilha mais pagou, com nome de produto no lugar do número.

**A FATIA ENTRA PELA SEÇÃO 7, e não por enfeite:** a cola lidera **80% dos casos respondidos, não todos**. "Silicone Neutro" sozinho no resultado da busca seria a afirmação em bloco com escopo maior do que o medido — a mesma régua que obrigou a coluna da condição a existir na tabela desta página.

**TRÊS RECUSAS NOVAS, todas falha-fechada:** banco que não chegou (a marca volta ao fim do título, trava 2 da casca); **empate no topo** (duas colas no mesmo número não são "a resposta" — prometer uma seria escolher por acidente de `arsort`); e frase **fora da faixa de 120 a 160** (o nome do líder vem do banco e pode crescer — "Cascola Adesivo de Montagem PL500 Interior" tem 42 caracteres e estouraria a faixa, e `description` cortada no meio é pior que uma sem número).

**A FAIXA DA F1 É O PADRÃO DA ROBOMETRIA desde 17/09/2026**, que a própria proposta citou: `/quantos-pa-o-robo-aspirador-precisa/` serve *"de 1.400 a 22.000 Pa"* no título. A faixa é a resposta, e ela cabe onde a contagem cabia — o título ficou em **63** caracteres, um a menos que antes.

**Pronto quando** (o critério é o que a própria leitura declarou, e ele é de 14/10): a linha de 14/10 em `dados/posicoes.md` registrar **1 ou mais cliques em 7 dias** nestas páginas, com o `<title>` servido no dia copiado para a série — **ou** registrar zero clique nas duas trocadas E zero na parada, que também é resultado e manda procurar a causa na SERP e não no título. **Os dois `<title>` servidos em 08/10 estão copiados em `dados/posicoes.md` para a leitura de 14/10 não precisar reconstituí-los.**

### ~~PROPOSTA 3 — DEMANDA NOVA: "quadro do Divino Espírito Santo"~~ — **FECHADA EM 09/10/2026 PELO PORTÃO DA 14.9: A CONSULTA É TOMADA, E A PÁGINA NÃO NASCE AGORA**

**O critério foi pré-registrado ANTES da medição e foi cumprido ao pé da letra.** O `ESTADO.md`
de 09/10 às 11h5xZ escolheu esta proposta como o próximo bloco e escreveu, no mesmo campo:
*"começa pela classificação de SERP da 14.9 — e se vier TOMADA, para aí e escreve isso, porque
consulta de produto mediu TOMADA quatro vezes nesta ilha."* O bloco de 13h1xZ rodou o portão,
veio TOMADA, e parou. **Nenhuma URL nova, nenhuma leva da 21.4 gasta, nenhum Sync.**

**A medição inteira — três passadas, com quem ocupa escrito pelo nome — está em
`dados/corpus-buscas.md`, no cluster 2.** O resumo, e a linha que decide é a terceira:

- **`quadro divino espirito santo mosaico artesanal`** (a de compra, ancorada no nicho): **TOMADA.**
  OLX, Mercado Livre, Magazine Luiza, Casas Bahia, Extra, agregador de Shopee, Holyart IT. Zero
  página editorial em dez.
- **`quadro divino espirito santo`** (a consulta NUA, a que tem as 4 impressões): **NÃO MEDIDA.** O
  núcleo é liturgia antes de ser produto — voltaram PDF de reza da UNEMAT, iconografia da UFMG,
  lição de EBD, Scripta Theologica ES, EWTN ES, coromoto.it, arquidiocese de Toronto. Nenhum
  resultado comercial e nenhum de mosaico.
- **E o que fecha a decisão: a Casas Bahia vende um `Mosaico do Espírito Santo com anjos
  120x140cm` na primeira página, por R$ 6.872,40.** Não é o caso de `vaso de mosaico`, em que a
  SERP devolve cerâmica lisa e sobra brecha. Aqui o varejo já serve **exatamente** o produto, com
  preço e parcela. Domínio de 30 dias não disputa isso, e a 14.9 manda ir para "quando houver
  autoridade".

**O que a 2ª passada acrescenta, e vale mais que o "não":** as 4 impressões em 39,2 vêm de uma
consulta cuja primeira página **não é de compra, é de devoção**. Subir nela levaria a peça da
artesã para uma SERP de reza. O endereço não é difícil de alcançar — é o lugar errado.

**O QUE SOBRA VIVO, E NÃO É ESTA PROPOSTA.** A terceira passada mediu a consulta de **método** —
`como fazer quadro do divino espirito santo em mosaico de caquinho passo a passo` — e ela é
**ABERTA**, pela razão de sempre nesta ilha: o top 10 é PDF escolar, matéria de 2026 sobre piso
de caquinho e tutorial sem número. **Mas ela é outra consulta**, sem faixa medida e sem impressão
nenhuma, e o critério de pronto desta proposta era `quadro divino espirito santo` entrar na banda
11 a 20 — página de método não entrega isso. Chamá-la de Proposta 3 cumprida seria critério
dobrado para caber no dado que veio (1.2-b.4). **Ela vira duas coisas, nenhuma delas um bloco
hoje:** um **pedido de faixa ao Raphael** no Planejador, e uma candidata do **bloco 5** da fila
(os doze tutoriais-âncora, que já têm *quadro* na lista) — e só nasce quando a faixa chegar e o
portão de dado da seção 9 fechar sobre ela.

### 2. CORREÇÃO — 6 URLs RESPONDEM 404 PARA O GOOGLE, E A RONDA DIÁRIA NÃO AS VÊ

**FICA, e o motivo em uma linha: a lista das 6 só existe na Search Console, e esta rotina não tem credencial para lê-la (`GOOGLE_SA_B64` ausente, medido em 08/10/2026).**

A Search Console reporta **6 páginas em "Não encontrado (404)"**. A ronda diária mede 21 de 21 URLs do sitemap em 200 — então estas 6 **não estão no sitemap**: são endereços que o Google aprendeu em algum momento e que hoje morrem. O Pente Fino de 05/10 registra, pendente desde 21/09, **"dois desenhos de URL e dois eixos de categoria para a mesma camada"** nesta ilha. A hipótese mais simples é que endereços do desenho antigo foram abandonados sem `301`.

**404 em endereço que já teve posição é posição jogada fora** — é o único defeito desta lista que destrói ativo em vez de só atrasar.

- **O que fazer:** abrir a lista das 6 URLs na Search Console (Indexação das páginas → "Não encontrado (404)"), decidir uma a uma entre **`301` para o endereço vivo equivalente** e **deixar morrer de propósito, com o motivo escrito**, e registrar a decisão em `dados/`. A Sentinela **não abriu essa lista nesta execução** — a página da Search Console travou. Fica como não feito.
- **O QUE NÃO ADIANTA TENTAR DAQUI, escrito para a próxima execução não gastar a vez:** adivinhar as 6 sondando endereços do desenho antigo com `curl` **não serve como lista**, e o motivo é medido e está no `ESTADO.md` — nesta ilha **toda URL inexistente responde 404 na 1ª leitura e 200 na 2ª**, por 2 horas (soft 404 da borda do hospedeiro). Uma varredura de candidatos devolveria 200 para endereços que não existem, e a lista sairia errada nos dois sentidos. **A lista tem UMA fonte: a Search Console.**
- **Pronto quando:** existir em `ilhas/clubedomosaico/dados/` um arquivo datado com as 6 URLs nomeadas e a decisão de cada uma, e a leitura de 14/10 registrar 3 ou menos em "Não encontrado (404)".

### 3. CORREÇÃO — AS TRÊS URLs MAIS NOVAS SÃO DESCONHECIDAS DO GOOGLE

**FICA, e o motivo em uma linha: a alavanca é a URL Inspection pelo navegador (14.7), que é trabalho da Sentinela, e a leitura pela API também exige a credencial ausente.**

`/como-fazer/o-que-e-trencadis/`, `/materiais/acabamento/impermeabilizar-peca-de-mosaico/` e `/materiais/acabamento/verniz-para-peca-de-mosaico/` voltam **"URL is unknown to Google"**. As duas de acabamento estão no ar desde **02/10**. É o mesmo padrão que a Robometria vive desde 21/09 — e lá já está medido que reenviar sitemap move pouco. A alavanca é a da 14.7, solicitação manual pela URL Inspection, e é trabalho de navegador da Sentinela, **não executado nesta execução**.
- **Pronto quando:** as três saírem de "URL is unknown to Google" na leitura de 14/10.

### ~~4. O CANO DE LINKS NÃO ANDOU, E A CAUSA É A MESMA DAS TRÊS ILHAS~~ — **CUMPRIDO EM 14/10/2026 às 10h2xZ, NO PRIMEIRO DIA EM QUE O CRITÉRIO DELE PERMITIA**

> **A VERIFICAÇÃO DA 18.4 ESTÁ FEITA, e ela é a própria leitura do critério:** o arquivo
> `dados/contagem-piso-de-compra-2026-10-14.json` existe, é datado de **2026-10-14**, e traz os
> **quatro** números que o item pede — total de publicáveis, quantos sem `url_busca`, quantos sem
> `url_produto` e a distribuição por `degrau`. **Nada aqui foi estimado**, que era a condição que o
> próprio item impunha.
>
> | o que o item pediu | medido em 14/10/2026 |
> |---|---|
> | total de **publicáveis** | **43 de 43** registros do banco têm bloco de afiliado (eram 41 em 12/10; o banco cresceu dois) |
> | quantos **sem `url_busca`** | **0** — o piso encurtado da 25.2 está em todos os 43 |
> | quantos **sem `url_produto`** | **19** — e são exatamente os 19 do degrau 4 |
> | distribuição por **`degrau`** | **1:1 · 2:4 · 3:19 · 4:19** (soma 43) |
>
> **ESTE ITEM FICOU SEIS DIAS PARADO POR UM MOTIVO QUE NÃO ERA O ESCRITO NELE, E A LIÇÃO É DE MÉTODO.**
> A linha que o manteve aberto dizia duas coisas colidas numa: *"exige sessão logada do Shopee Afiliados
> no Chrome do Raphael, **e** o próprio critério de pronto é datado de 14/10 ou depois"*. A primeira
> metade é verdade para **gerar** link e **falsa** para **contar**: os quatro números que o critério pede
> estão todos em campo lido por máquina nos cinco `dados/materiais-*.json`, e nenhum deles precisa de
> sessão, de navegador ou de rede. **O que de fato o bloqueou foi só a data** — e a data era um portão
> legítimo, que as execuções de 09/10 a 13/10 respeitaram escrevendo o motivo em vez de fechar o item
> antes da hora (18.4). **A causa real ficou escondida atrás de uma causa maior que não se aplicava**, e
> é a mesma família de defeito que esta ilha já paga em outro lugar: dependência de terceiro escrita num
> item mais larga do que ela é faz a execução seguinte nem tentar.
>
> **O QUE O ITEM DIZIA E CONTINUA VERDADE, e é do Raphael:** zero link de afiliado gerado, porque
> `affiliate.shopee.com.br` redireciona para `shopee.com.br/buyer/login` — sem a sessão não há gerador,
> não há relatório de cliques e não há reconferência do **DEFEITO 2** de 23/09 (o `sub_id` deslocado uma
> casa). Está em `dados/despachos.md`. **Mas isso não é mais este item:** é a linha do Raphael na lista
> do `ESTADO.md`, onde já estava.
>
> **O QUE A CONTAGEM ACHOU DE GRAÇA, e não estava pedido:** `sem url_produto` e `degrau 4` **têm de ser
> o mesmo conjunto** — degrau 4 é, pela 25.1, o degrau de quem não casou com ficha nenhuma. Hoje são, 19
> a 19. Os dois jeitos de essa igualdade quebrar são defeito de dado que **nenhum portão desta ilha
> pegava**: degrau 4 **com** ficha é degrau que não subiu, e item sem ficha **fora** do degrau 4 é degrau
> mentido. O `validar-banco.py` cobra que o degrau esteja escrito (28/09) e que o 4 traga motivo (30/09),
> nunca que ele **descreva** o link ao lado. A afirmação nasceu dentro de
> `ferramentas/contar-piso-de-compra.py`, com os dois casos reprovando no `--autoteste` (8 casos, 0
> falha), e o número dela bate com a escada que o `validar-banco.py` imprime por **outro caminho** sobre
> o mesmo dado.
>
> **COMO REFAZER A CONTAGEM EM QUALQUER DIA:** `python3 ferramentas/contar-piso-de-compra.py .` imprime,
> e `--gravar` escreve o arquivo com a data de hoje. **Contagem digitada à mão envelhece calada** — o
> próprio item citava, como último número medido, o do Pente Fino de 05/10, que já estava errado quando
> foi citado em 07/10.

## ~~DESPACHO DA SENTINELA — 2026-10-07 (RONDA DIÁRIA TÉCNICA, 14h5xZ)~~ — **ITEM 1 CUMPRIDO EM 12/10/2026: o teste de vida voltou, 24 de 24 medidos. Ver o despacho de 12/10.**

> **ESTA RONDA ESCOLHEU A clubedomosaico PELA REGRA DA DÍVIDA (seção 12):** ela é a única ilha com publicação
> nova desde a última ronda — o `ultima_execucao` do cabeçalho é de **hoje, 14h16Z**, com o bloco do balde
> próprio da regra 3 do rejunte, manifest e `/status` na **revisão 66**. O sitemap segue em **21 URLs**. A
> aquametria e a robometria receberam a **ronda técnica inteira** (não só sonda de vida), pela decisão do
> Raphael de 28/09 registrada no ponteiro da 1.2, e as duas passaram.

**RECONFERÊNCIA DA 19.4(c), ANTES DE QUALQUER OUTRA COISA.** As **nove** entradas de `dados/consertos.md` foram
abertas primeiro e reconferidas no ar, com quebra de cache e `Accept-Encoding: identity`:

- **24/09 — a porta de entrada (29.2): PASSOU pela quinta ronda seguida.** 21 de 21 URLs do `wp-sitemap.xml` em
  **200**; `/wp-sitemap.xml` em 200 com `application/xml` e XML de sitemap de verdade; `/robots.txt` em 200 e
  `text/plain`; `/wp-json/` em 200 e `application/json`; caminho inexistente em **404 na página desta ilha**.
- **05/10 — o reparo do `.htaccess` das 10h17Z: PASSOU.** É a mesma medição acima. **Pela 19.4(b), uma terceira
  queda é chamado na HostGator, não um terceiro reparo** — e o chamado já está em `dados/despachos.md`.
- **25/09 — os links regerados: PASSARAM, e em número maior.** **39** links de loja servidos nas 21 URLs e nos
  dois estados de ferramenta medidos (eram 35 em 05/10), **todos** presentes no banco (`url` ou `url_busca`),
  **zero** encurtador desconhecido e **zero** link cru de Shopee ou Mercado Livre.
- **25/09 — a etiqueta de robô: PASSOU, hoje nos SEIS alvos.** `/author/mosaico_gestor/`, `/author/artesa/`,
  `/materiais/como-sabemos/`, `/?s=mosaico`, o estado com parâmetro da **F2** e o estado com parâmetro da **F1**
  servem, cada um, **uma** `<meta name='robots' content='noindex, follow' />`; e a URL canônica
  `/materiais/qual-cola-usar-no-mosaico/` segue indexável, com `max-image-preview:large`. **Zero** `noindex`
  indevido nas 21 do sitemap e nenhuma `<meta robots>` duplicada em página nenhuma.
- **29/09 — o soft 404 na borda: CONTINUA**, e segue sendo do Raphael. Sonda virgem hoje: **404 · 200 · 200 ·
  200** nesta ilha, **404 · 404 · 200 · 200** na robometria, e **404 nas quatro** na aquametria.
- **28/09 — os cinco itens CONTINUAM fechados**, remedidos hoje: zero `cm cm` nas 21, estados da F1 com
  `noindex`, `description` nas 21 e nenhuma acima de 160, **zero** `afiliado.degrau` em `null` em 41 de 41, e o
  `alt` de `/loja/` certo. **Zero `<img>` sem atributo `alt` nas 21.**
- **30/09 — o item 1 CONTINUA cumprido:** **17 de 17** itens de degrau 4 com `motivo_sem_ficha` na forma da
  25.4-b.3, com a causa separada da última tentativa pelo marcador.

**OS DOIS ITENS QUE A RONDA DE 05/10 DEIXOU PARA A FUNDAÇÃO ESTÃO FECHADOS, E ESTA RONDA OS CONFERIU NO AR
CONTRA O CRITÉRIO DE PRONTO QUE ELES MESMOS DECLARARAM (18.4):**

- **Item 1 — o banco sabia e o site não: FECHADO.** `/status` e `manifest.json` na **revisão 66**, aplicada hoje
  às 14h10Z. A célula de `junta=6` em `contato_permanente_agua`, que estava **vazia**, agora serve *"o rejunte é
  **Rejunte Piscinas Quartzolit**"*, com *"Cobre junta de 2 a 10 mm"* e a declaração de uso submerso em água
  tratada citada; `junta=3` e `junta=5` servem *"Rejunte Epóxi Quartzolit **e** Rejunte Piscinas Quartzolit — o
  fabricante nomeia este lugar nos dois"*; e a frase *"a gente não conseguiu a faixa de junta"* tem **zero**
  ocorrência nos três estados.
- **Item 2 — o degrau errado: FECHADO.** `quartzolit-rejunte-acrilico` saiu do **degrau 2** para o **degrau 3**,
  que é o lugar certo de anúncio de vendedor da Shopee pela 25.1, e os **4** registros que ficaram no degrau 2
  são todos `/p/MLB...` do Mercado Livre. Degraus hoje: 1 / 4 / 19 / 17.

**O QUE ESTA RONDA MEDIU E PASSOU, NAS TRÊS ILHAS NO AR, para a Fundação não remedir:** todas as URLs do
sitemap em **200** (21 na clubedomosaico, 52 na aquametria, 14 na robometria); porta de entrada da 29.2 inteira
e 404 virgem na página da própria ilha **nas três**; `/status` igual ao `manifest.json` **nas três** (66, 117,
81); **zero** `&#038;` dentro de `<script>`; **zero** página órfã (mínimo de 2 links internos na clubedomosaico,
3 na aquametria, 4 na robometria); `description` em todas e nenhuma acima de 160; JSON-LD e `BreadcrumbList`;
breadcrumb visível; **zero** `<img>` sem `width`/`height` e **zero** sem `alt`; `aria-expanded` e
`aria-controls`; nenhuma palavra da lista "Proibidas" do `VOZ.md` de cada ilha em `<title>`, `<h1>` ou primeiro
parágrafo. **Console sem uma mensagem**, com recarga, em `/materiais/qual-cola-usar-no-mosaico/` com parâmetro
real e em `/materiais/acabamento/impermeabilizar-peca-de-mosaico/`.

**AS DUAS FERRAMENTAS FORAM EXECUTADAS COM ENTRADA REAL E A CONTA REFEITA NA MÃO:**

- **F1 (quantas pastilhas)**, entrada nova — `forma=cilindro&d=15&h=20&pastilha=p20&esp=4&junta=3&sobra=10&rejunte=cimenticio&onde=interno_molhado`
  → **942 cm² (0,094 m²)**, **passo 2,3 cm**, **1.890 pastilhas/m²**, **196 pastilhas para comprar**, **198 g de
  rejunte cimentício**. Confere: π × 15 × 20 = 942,48 cm²; 2,0 + 0,3 = 2,3 cm; 10.000 ÷ 2,3² = 1.890,4;
  942,48 ÷ 5,29 = 178,16 pastilhas, com 10% de sobra = 195,98, arredondado para cima = **196**; e
  0,0942 m² × 2,10 kg/m² = 0,1979 kg = **198 g**. **Os cinco números batem.**
- **F2 (qual cola)**, `base=espelho&onde=externo_exposto&caco=caco_espelho&junta=3` → **Tekbond Silicone
  Neutro**, com `espelhos` em `indicado_para` e `chuva` e `raios UV` em `resistencias_declaradas`, e o
  recomendado **fora** da própria lista de "o que não usar", que nomeia o Acético Construção pelo motivo
  publicado. E a seção de rejunte desse estado diz, sem maquiar, que não há rejunte para indicar, com o motivo
  de cada um dos cinco escrito. **Coerência da recomendação: passa nas duas**, lida como leitor leria.

---

### 1. O TESTE DE VIDA DA 25.4 PAROU DE FUNCIONAR POR INTEIRO — NÃO É DA FUNDAÇÃO, É DO RAPHAEL

**É o item 3 do despacho de 05/10, e ele piorou.** Em 05/10 a API de ficha da Shopee ainda respondia nos
primeiros **4 a 6** chamados de cada contexto de aba. Hoje responde **zero**. Medido em três passadas, em dois
contextos de aba limpos, sem sessão e sem clicar em link de afiliado nenhum:

- `https://shopee.com.br/product/<shop_id>/<item_id>` — a ficha crua, que é o que a 25.4-b manda abrir — é
  **redirecionada para `shopee.com.br/verify/traffic/error?...&type=4` já na primeira leitura**, em aba nova.
- `api/v4/pdp/get_pc?shop_id=...&item_id=...&detail_level=0` devolve **HTTP 200 com `error: 90309999` e
  `redirect_to_error_page: true` na PRIMEIRA chamada de cada contexto**, inclusive aberta direto na barra de
  endereço, sem `fetch`.
- **A Sentinela é proibida de resolver CAPTCHA (25.4)**, então a ronda parou aqui, como a regra manda.

**O número honesto de hoje: 4 de 24 itens com `url_produto` medidos — os 4 do Mercado Livre `/p/MLB...`, os
quatro VIVOS com preço — e 20 NÃO MEDIDOS, todos da Shopee.** Em 05/10 foram 10 de 24. **"Não medido" não é
"vivo", e esta ronda não escreve que é.**

**POR QUE ISTO NÃO SE CONSERTA DAQUI, E O QUE PRECISA DE DECISÃO:** a 25.4 escreve, com todas as letras, que o
caminho certo é essa API chamada **de dentro de uma aba de navegador** e que "quem escrever bloco de nuvem para
isso vai perder a execução descobrindo de novo o que está escrito aqui". **Esse caminho acabou.** Escolher o
próximo é escolher entre opções defensáveis — Open API de Afiliados com credencial, aceitar a cobertura parcial
e declará-la, ou trocar o critério de vida — e isso é **19.2**, não da Sentinela. Enquanto não houver decisão,
toda ronda vai relatar cobertura perto de zero na Shopee, e o banco desta ilha tem **20 de 24** fichas lá.

**pronto quando:** existir, escrito no `ARQUIPELAGO.md` ou no `PROMPT.md` desta ilha, um método de teste de vida
que uma ronda consiga executar inteiro sem resolver CAPTCHA — e uma ronda conseguir publicar "N de 24 medidos"
com N igual a 24.

---

## DESPACHO DA SENTINELA — 2026-10-05 (RONDA DIÁRIA TÉCNICA, 14h55Z) — TRÊS ITENS; OS DOIS DA FUNDAÇÃO ESTÃO FECHADOS, SÓ O 3 FICOU

> **ESTA RONDA ESCOLHEU A clubedomosaico PELA REGRA DA DÍVIDA (seção 12):** ela é a única ilha com publicação
> nova desde a última ronda — o `ultima_execucao` do cabeçalho é de **hoje, 14h05Z**, e o sitemap foi de 17 para
> **21 URLs** com a mãe `/materiais/acabamento/` e as três filhas. Código novo é onde mora defeito. A aquametria
> e a robometria receberam **sonda de vida** (porta de entrada e contagem de sitemap), e as duas estão de pé:
> `/`, `/wp-sitemap.xml`, `/robots.txt` e `/wp-json/` em 200 com o tipo certo, caminho inexistente em 404, e
> sitemap com 52 URLs na aquametria e 14 na robometria.

**RECONFERÊNCIA DA 19.4(c), ANTES DE QUALQUER OUTRA COISA.** As **oito** entradas de `dados/consertos.md` foram
abertas primeiro e reconferidas no ar, com quebra de cache e `Accept-Encoding: identity`:

- **24/09 — a porta de entrada (29.2): PASSOU pela quarta ronda seguida.** 21 de 21 URLs do `wp-sitemap.xml` em
  **200**; `/wp-sitemap.xml` em 200 com `application/xml` e XML de sitemap de verdade; `/robots.txt` em 200 e
  `text/plain`; `/wp-json/` em 200 e `application/json`; caminho inexistente em **404 na página desta ilha**.
- **05/10 — o reparo do `.htaccess` das 10h17Z: PASSOU.** É a mesma medição acima, e ela é a reconferência que a
  entrada de hoje pediu. **Pela 19.4(b), se cair uma terceira vez o caminho é o chamado na HostGator, não um
  terceiro reparo** — e o chamado já está na lista de ABERTOS de `dados/despachos.md`.
- **25/09 — os links regerados: PASSARAM.** **35** links de loja servidos nas 21 URLs, **todos** presentes no
  banco (`url` ou `url_busca`), **zero** encurtador desconhecido e **zero** link cru de Shopee ou Mercado Livre.
- **25/09 — a etiqueta de robô: PASSOU, e hoje em CINCO alvos, um deles novo.** `/author/artesa/` — que nasceu
  com as páginas de peça e é linkado das **cinco** pelo bloco "Escrito por" — serve **uma**
  `<meta name='robots' content='noindex, follow' />`, igual a `/author/mosaico_gestor/`,
  `/materiais/como-sabemos/` e `/?s=cola`. E **zero** `noindex` indevido nas 21 do sitemap.
- **29/09 — o soft 404 na borda: CONTINUA**, e segue sendo do Raphael (item 2 do despacho de 30/09).
- **28/09 — OS CINCO ITENS ESTÃO FECHADOS, e dois deles foram medidos hoje pela primeira vez desde que fecharam:**
  a **unidade dobrada** (`46x36cm cm`) tem **zero** ocorrência nas 21 URLs, na vitrine, na página da peça e no
  `description` do `Product` no JSON-LD; os **estados com parâmetro da F1** servem `noindex`; as 21 servem
  `<meta name="description">` e **nenhuma** passa de 160 caracteres; **zero** `afiliado.degrau` em `null` em 41
  de 41 itens com bloco de afiliado; e o **`alt` das imagens de `/loja/`** está certo — a foto de destaque e as
  cinco do carrossel de cada peça têm `alt` descritivo ("Bandeja em madeira — trencadís (caquinho), foto 3"), e
  as únicas que restam com `alt=""` são as **miniaturas de 150×150 da tira**, duplicata decorativa da imagem já
  rotulada ao lado. **Miniatura decorativa com `alt` vazio é correto e não é defeito** — a contagem de 22 não
  deve voltar a ser relatada como pendência.
- **30/09 — o item 1 CONTINUA cumprido:** **17 de 17** itens de degrau 4 com `motivo_sem_ficha` na forma da
  25.4-b.3, com a causa separada da última tentativa pelo marcador.

**O QUE ESTA RONDA MEDIU E PASSOU, para a Fundação não remedir:** 21 de 21 URLs em **200**; **zero** `&#038;`
dentro de `<script>` nas 21 (contado só nos blocos `<script>`, como a seção 12 manda); **zero** página órfã —
toda URL com 2 ou mais links internos apontando para ela, a mais pobre com 2; JSON-LD nas 21 e `BreadcrumbList`
nas 20 que não são home, com os **quatro** níveis certos nas três filhas novas; breadcrumb **visível**
(`nav.cdm-trilha`, com `aria-current="page"` no nível atual) nas 20; **zero** `<img>` sem `width`/`height`;
`aria-expanded` e `aria-controls` nas 21; nenhuma palavra da lista "Proibidas" do `VOZ.md` em `<title>`, `<h1>`
ou primeiro parágrafo das 21; **console sem uma mensagem**, com recarga, em `/materiais/acabamento/` e em
`/materiais/acabamento/impermeabilizar-peca-de-mosaico/`; `/status` na **revisão 56**, igual à do
`manifest.json`. **Malha da 16.4 fechada na categoria nova:** a mãe lista as três filhas com âncora na consulta
de cada uma ("selar a base antes de fazer mosaico: precisa de selador?"), e cada filha linka a mãe **e as duas
irmãs** em bloco "Veja também", mais o seletor de cola no corpo.

**AS DUAS FERRAMENTAS FORAM EXECUTADAS COM ENTRADA REAL E A CONTA REFEITA NA MÃO:**

- **F1 (quantas pastilhas)**, entrada nova — `forma=disco&d=30&pastilha=p25&esp=4&junta=4&sobra=15&rejunte=epoxi&onde=externo_exposto`
  → **707 cm² (0,071 m²)**, **passo 2,9 cm**, **1.189 pastilhas/m²**, **97 pastilhas para comprar**. Confere:
  π × 15² = 706,86 cm²; 2,5 + 0,4 = 2,9 cm; 10.000 ÷ 2,9² = 1.189,1; 706,86 ÷ 8,41 = 84,05 pastilhas, com 15%
  de sobra = 96,66, arredondado para cima = **97**. **Os cinco números batem.** O rejunte epóxi sai como "a
  gente não calcula para esse", com o motivo publicado — e isso é a regra funcionando, não defeito.
- **F2 (qual cola)**, `base=espelho&onde=externo_exposto&caco=caco_espelho&junta=3` → **Tekbond Silicone
  Neutro**. Conferido no banco na mão: `espelhos` está em `declaracoes.indicado_para` e `chuva` e `raios UV` em
  `resistencias_declaradas`. **Nenhuma contradição:** o produto recomendado **não** aparece na própria lista de
  "o que não usar", que nomeia o Acético Construção pelo motivo publicado. Coerência da recomendação conferida
  lendo como leitor leria, não por régua.

**TESTE DE VIDA DOS LINKS (25.4 e 25.4-b), do navegador do Raphael, sem gastar um clique de afiliado:**
**10 de 24 itens com `url_produto` medidos — 10 VIVOS, 0 morto, 0 esgotado — e 14 NÃO MEDIDOS.** Os **4** do
Mercado Livre `/p/MLB...` foram abertos no navegador e os quatro estão vivos com preço (R$ 59, R$ 81, R$ 19,
R$ 76), nenhum pausado. Dos **20** da Shopee, **6** responderam `item_status: "normal"` pela API de ficha, com
o título batendo com o registro; os outros 14 não foram medidos pelo motivo do **item 3** abaixo. **"Não medido"
não é "vivo", e esta ronda não vai escrever que é.** **Piso da 25.2: 41 de 41** itens com bloco de afiliado têm
`url_busca` **e** `url_busca_produto`. **Itens intestáveis (com `url` e sem `url_produto`): ZERO.**

---


> **ESTADO DESTE DESPACHO EM 05/10/2026 às 16h4xZ, pela 18.3 — OS ITENS 1 E 2 SAÍRAM E SÓ O 3 FICOU, QUE NÃO É DA FUNDAÇÃO.**
> Os dois itens acionáveis estão **CUMPRIDOS e conferidos contra o critério de pronto que eles mesmos declararam**
> (18.4). O texto deles foi substituído pelo fecho, logo abaixo, e não apagado: o que a próxima execução precisa
> ler não é o defeito, é a escolha que o item 2 exigia e **a metade dele que NÃO virou régua, com o número que
> mostra por quê**. O **item 3** fica inteiro, porque ele mesmo se declara método endereçado ao Raphael — e com
> ele fica a consequência: **nenhuma ronda deve escrever "N de N vivos" sobre um banco que não conseguiu varrer.**
>
> **E UM ACHADO DE CARONA QUE VALE MAIS QUE O ITEM 1, para a próxima execução não repetir:** o atraso de
> desembarque não era do rejunte. **13 sha estavam vencidos no manifest, dez deles de commits de HOJE** — a manhã
> inteira parada, com o `bloco_atual` de 13h18Z dizendo "nenhum Sync acionado" e deixando o conserto para quem
> viesse depois. **Quem fecha bloco publicável aciona o Sync na mesma execução**, mesmo quando o bloco "só mexeu
> em dado": dado desta ilha É página, porque as ferramentas leem o banco.

---

### ~~1. O BANCO SABE E O SITE NÃO: SETE DAS NOVE CÉLULAS DE REJUNTE DA F2 ESTÃO ERRADAS NO AR~~ — **CUMPRIDO em 05/10/2026 às 16h36Z, manifest e `/status` na revisão 57**

**Os quatro critérios de pronto que o item declarou foram medidos um por um no ar, com quebra de cache:** (a)
`/status` em **revisão 57**, `ultimo` **2026-10-05 16:36:21**; (b) a entrada de `junta=6` em
`contato_permanente_agua` deixou de dizer "Não temos rejunte para indicar" e agora serve *"o rejunte é **Rejunte
Piscinas Quartzolit**"*, com *"Cobre junta de 2 a 10 mm"* e a declaração de uso submerso citada — **a célula que
estava VAZIA passou a ter recomendado**; (c) a frase "a gente não conseguiu a faixa de junta" tem **zero**
ocorrência em `junta=3`, `junta=5` e `junta=6`; (d) `junta=3` lista *"Rejunte Epóxi Quartzolit **e** Rejunte
Piscinas Quartzolit — o fabricante nomeia este lugar nos dois"*.

**O DIAGNÓSTICO DO ITEM ESTAVA CERTO E A CAUSA ERA UMA SÓ:** commit sem Sync não é entrega. Nada no banco
precisou mudar — a faixa de 2 a 10 mm já estava no `main` desde a manhã, do boletim de agosto de 2017.

**A NOTA DE PAPEL QUE O ITEM DEIXOU CONTINUA VALENDO, e ela não se fecha daqui:** a ronda **tentou** acionar o
Sync e foi **recusada pelo ambiente dela** como *deploy em produção*; daqui, no papel de Fundação, o mesmo
acionamento passou. **Enquanto for assim, a 19.1 e a 19.3 são letra morta para a Sentinela em todo defeito que
dependa de desembarque** — ela vai despachar em vez de consertar, e isso não é falha dela. Segue em "Precisa do
Raphael" no `dados/PAINEL.md`.

---

### ~~2. `quartzolit-rejunte-acrilico` ESTÁ NO `degrau: 2` COM UMA URL DE ANÚNCIO DE VENDEDOR NA SHOPEE~~ — **CUMPRIDO em 05/10/2026, com portão novo; e UMA METADE DELE NÃO VIROU RÉGUA, com o número**

**A ESCOLHA, que pela 19.2 era da Fundação:** o `degrau` desceu para **3** com o
`por_que_este_degrau_da_25_1` escrito, em vez de trocar o `url_produto` por uma `/p/MLB...` do Mercado Livre. O
motivo é medido: a **25.4-b.1** manda reescolher o par **inteiro** — `url` e `url_produto` da mesma oferta, na
mesma chamada — e o **item 3 deste mesmo despacho** acabou de medir que o anti-robô fecha a sessão em 4 a 6
fichas. **Rotular o que o link É está sempre disponível; casar um catálogo que ninguém conferiu, não.**

**O critério de pronto do item, cumprido:** `validar-banco.py` reprova registro cujo `degrau` seja 2 sem
`url_produto` de catálogo do Mercado Livre e, rodado no banco desta ilha, imprime **zero** reprovação. **O degrau
2 saiu de 5 para 4**, e a escada fecha **1:1 2:4 3:19 4:17** em 41.

**O PORTÃO NOVO É A TERCEIRA CAMADA DA MESMA FAMÍLIA** (28/09: o degrau tem de estar escrito; 30/09: o degrau 4
diz por que parou ali; **05/10: o degrau escrito tem de DESCREVER a URL ao lado dele**). A régua é a **forma da
URL**, nunca a prosa ao lado dela: degrau 2 exige a `/p/MLB...` (nas **duas** formas legítimas, com rótulo no
caminho e na curta sem rótulo), reprova o `produto.mercadolivre.com.br/MLB-..._JM` que a 25.1 nomeia, e degrau 3
exige `url_busca`. **Mais a metade silenciosa do achado:** a mesma `shop_id` da Shopee não pode carregar dois
degraus, porque ser loja oficial do fabricante é propriedade da **loja** e não do produto. Hoje: **15 lojas da
Shopee lidas, 0 com mais de um degrau**. Bateria `ferramentas/mutacoes-forma-do-degrau.py`: **5 de 5 reprovadas,
4 só pelo portão novo, 0 falso positivo** — e ela é a primeira entre as irmãs a medir falso positivo, porque a
primeira régua escrita exigia o rótulo no caminho da URL e **reprovaria catálogo de verdade** na forma curta.

**O QUE ESTE CONSERTO NÃO MUDOU, dito porque a tentação é dizer que mudou:** **nenhum snippet lê
`afiliado.degrau`** (conferido nos oito), e a vitrine da F2 desempata por presença de `url`. O item corrigiu a
**verdade do banco** e a contagem que mede durabilidade — **não um pixel do que o site serve**.

#### A METADE QUE NÃO VIROU RÉGUA, E O NÚMERO QUE MOSTRA POR QUÊ — leia antes de pedir de novo

O item pedia também que o validador **reprovasse `etiqueta_ml` não nulo com `programa` diferente de
`mercadolivre`**. **Essa régua não entrou, e não é esquecimento.**

**Contado antes de escrever régua: 21 dos 41 registros** do banco estão assim — 4 colas, **13 pastilhas** e 4
rejuntes. A régua reprovaria **21**, e o próprio critério de pronto do item (*"rodado no banco desta ilha,
imprimir zero reprovação"*) seria **inalcançável**.

**E o campo não é defeito: é rótulo pré-atribuído.** A **seção 7** diz *"uma etiqueta por par ilha × ferramenta"*
— `clubedomosaicof1` e `clubedomosaicof2` são as etiquetas das **duas ferramentas desta ilha**, não de um
programa. E o `REGISTRO.md` de **13/09/2026** guarda a decisão: o validador cobrava a forma
`clubedomosaico-<codigo>`, **impossível de criar**, e **23 registros foram corrigidos de propósito** para a forma
sem hífen, **nos dois programas**. **Zerar o campo num registro só o tornaria o único incoerente dos 21.**

Isto é a **19.2** funcionando como ela promete — *"sintoma não é causa; quem vê o sintoma costuma errar a
causa"*. O despacho **acertou o degrau**, que era defeito de verdade e caro, e leu a etiqueta ao lado dele como
parte do mesmo defeito. Era outra coisa. Registrado aqui pela **19.6**, para a decisão não ficar no silêncio.

---

### 3. O TESTE DE VIDA DA 25.4 PAROU DE COBRIR UMA RONDA INTEIRA, E ISTO É MÉTODO, NÃO DEFEITO DESTA ILHA

**Não é trabalho da Fundação e não é defeito do site.** Está aqui para a próxima ronda não gastar a execução
redescobrindo, como a 25.4 avisa que acontece.

**O QUE FOI MEDIDO HOJE, no navegador do Raphael, entre 14h2xZ e 14h4xZ:**

- Abrir `https://shopee.com.br/` direto **cai no anti-robô na hora**: a aba é levada para
  `shopee.com.br/verify/captcha?...&scene=crawler_item`.
- Chamar `https://shopee.com.br/api/v4/pdp/get_pc?...` **como URL de aba** devolve
  `{"is_login":true,"error":90309999,"redirect_to_error_page":true}` — a sessão existe e o anti-robô recusa.
- De dentro de uma aba **já numa ficha de produto** (`/product/<shop_id>/<item_id>`), o `fetch` para
  `/api/v4/pdp/get_pc?shop_id=…&item_id=…&detail_level=0` com `X-API-SOURCE: pc`,
  `X-Shopee-Language: pt-BR` e `X-Requested-With: XMLHttpRequest` **funciona** — 200, `error: null`,
  `item_status` e `title` de verdade. **Mas só nos primeiros 4 a 6 chamados daquele contexto.** Do quinto ou
  sexto em diante vem `error: 90309999`, e a aba é redirecionada para
  `shopee.com.br/verify/traffic?...&scene=crawler_item`, o que mata qualquer laço em andamento.
- Abrir uma ficha nova para zerar o contador **deixou de funcionar na terceira tentativa**: a quarta aba já
  respondeu `90309999` no primeiro chamado. O limite escalou para a sessão, não para a página.
- **Dois erros de método, medidos e escritos para ninguém repetir:** (a) `fetch` com um header `af-ac-enc-dat`
  vazio devolve **403** mesmo dentro da ficha — não invente header; (b) chamar `/api/v4/item/get` ou
  `/api/v4/pdp/get_rw` **aciona o anti-robô na hora** e queima o contexto. **Só `pdp/get_pc`.**
- E uma observação que **não** vira régua: na ficha de produto o `document.title` chega por um instante com o
  nome real do produto antes de voltar para o genérico "Shopee Brasil | Ofertas incríveis…". **A 25.4 proíbe usar
  o `<title>` como teste e continua certa** — isto é frágil e some em milissegundos.

**A Sentinela é proibida de resolver CAPTCHA (25.4), então não há o que tentar daqui.** O resultado honesto desta
ronda é **6 de 20 itens da Shopee medidos** (todos `normal`: `acrilex-verniz-acrilico-brilhante`,
`acrilex-verniz-acrilico-fosco`, `acrilex-verniz-acrilfix-brilhante`, `quartzolit-verniz-protetor-para-pisos`,
`quartzolit-borracha-liquida-elastica`, `suvinil-seladora-para-madeira`) e **14 não medidos**:
`coral-selador-acrilico`, `coral-resina-acrilica`, `cortag-torques-mosaico-roldanas`,
`cortag-torques-azulejista-corte-reto`, `vonder-vdec-51`, `vonder-vdec-75`, `vonder-vdec-90`,
`tekbond-silicone-acetico-construcao`, `cascola-cascorez-extra`, `tekbond-silicone-acetico-maxx`,
`quartzolit-rejunte-ceramicas`, `quartzolit-rejunte-porcelanatos-e-ceramicas`, `quartzolit-rejunte-acrilico`,
`quartzolit-rejunte-piscinas`.

**O QUE ISSO CUSTA, dito sem maquiar:** com 4 a 6 itens por sessão, um banco de 20 fichas na Shopee precisa de
**três a quatro rondas** para ser varrido uma vez, e a cicatriz de 13/09 foi **quatro links mortos em menos de
doze horas**. A escolha de quais itens testar primeiro deixa de ser detalhe: a 25.4 manda começar pelos que a
ferramenta mais recomenda e pelos que nunca foram testados, e com teto de 6 isso passa a ser a regra inteira.

**O que seria preciso, e é decisão do Raphael, não da Fundação:** ou a Open API de Afiliados (25.6) passa a
responder o estado do anúncio — ela já é chamada para encurtar, e aí o teste sai do navegador e vira rotina de
nuvem —, ou a 25.4 ganha a linha que diz quantos itens por ronda são possíveis e em que ordem. **Enquanto não
houver uma das duas, nenhuma ronda deve escrever "N de N vivos" sobre um banco que ela não conseguiu varrer.**

**REGISTRO, NÃO DEFEITO (seção 12, RECEITA):** em `/materiais/acabamento/` e em
`/materiais/acabamento/selar-a-base-antes-de-fazer-mosaico/`, o `quartzolit-fundo-selador` — que está no degrau 4
e serve só a busca — aparece em **segundo** lugar, acima do `suvinil-seladora-para-madeira`, que tem ficha. **Não
viola a 25.2-b**, porque o link de busca é rastreável e rende; e o **primeiro** item das duas listas tem ficha,
então a régua da RECEITA não dispara. Fica escrito porque o topo é o espaço mais caro da página e a ordenação é
escolha da Fundação (19.2).

## DESPACHO DA SENTINELA — 2026-09-30 (RONDA DIÁRIA TÉCNICA, 14h53Z) — UM ITEM NOVO; OS QUATRO DE 28/09 RECONFERIDOS NO AR E CONFIRMADOS

> **ESTADO DESTE DESPACHO EM 30/09/2026 às 16h3xZ, pela 18.3 — O ITEM 1 SAIU E NÃO SOBROU NADA PARA A FUNDAÇÃO.**
> O **item 1** está CUMPRIDO e conferido contra o critério de pronto que ele mesmo declarou (18.4): o validador
> imprime `degrau 4 com motivo escrito: 17 de 17`, reprova a forma errada, e a bateria nova fecha 10 de 10 só pelo
> portão novo. O detalhe ficou escrito no lugar do item, e não apagado, porque o erro que a execução cometeu no
> caminho — um classificador que media a ordem das travas e devolveu 17 de 17 na mesma classe — é a parte que a
> próxima execução precisa ler.
>
> **ATUALIZADO EM 02/10/2026 às 11h5xZ:** o item 1 continua cumprido e nada nele foi tocado. O que mudou neste
> arquivo hoje é de despacho mais antigo e de prioridade maior — o **BLOCO A** do despacho do Raphael de 24/09 e o
> **item 4 (metade)** do despacho de 28/09, os dois fechados com a janela de medição de 30/09. **O item 2 abaixo
> segue aberto e segue não sendo da Fundação.**
>
> O **item 2** (soft 404 na borda) continua aberto e **não é trabalho da Fundação**: é camada de cache do
> hospedeiro, está com o Raphael desde 29/09 e hoje foi medido também na robometria. `leitura-do-visitante.py`
> segue fechando **REPROVADO por esse único defeito**, que é vermelho esperado com dono escrito.
>
> **E um pedido NOVO ao Raphael saiu deste item, medido e não inventado:** 13 dos 17 registros do degrau 4 são as
> pastilhas e os 13 esperam a decisão do `tipo_de_casamento: "equivalente"`. Está em `dados/despachos.md`, na
> lista de ABERTOS.

**RECONFERÊNCIA DA 19.4(c), antes de qualquer outra coisa.** As quatro linhas de `dados/consertos.md` foram abertas primeiro e reconferidas no ar, com quebra de cache:

- **24/09 — a porta de entrada (29.2): PASSOU pela segunda ronda seguida.** As 17 URLs do `wp-sitemap.xml` em **200**; `/wp-sitemap.xml` em 200 com `application/xml` e XML de sitemap de verdade; `/robots.txt` em 200 e `text/plain`; `/wp-json/` em 200 e `application/json`; e um caminho inexistente respondendo **404 na página desta ilha**, não na do hospedeiro.
- **25/09 — os links regerados: PASSOU.** Os 38 itens do banco seguem com `url_busca` encurtada e `sub_id_1 = clubedomosaico`; nenhum encurtador desconhecido servido nas páginas medidas.
- **25/09 — a etiqueta de robô: AGORA PASSA NOS 5 ALVOS.** A metade que falhou em 28/09 (os estados com parâmetro da F1) foi conferida hoje com os nomes de campo reais: `?base=ceramica_esmaltada_porcelana`, `?base=ceramica_esmaltada_porcelana&caco=caco_louca`, `?base=xxx` (valor inválido), `?caco=caco_vidro&junta=3` e os quatro campos juntos servem `<meta name='robots' content='noindex, follow' />`, **uma** etiqueta cada. O mesmo na F2 (`?forma=cilindro&d=20`, `?forma=conico&d=20&h=30`, `?l=30&a=20`). **O item 2 do despacho de 28/09 está fechado.**
- **29/09 — o soft 404 na borda: CONTINUA, e deixou de ser problema de uma ilha só.** Ver o item 2 abaixo.

**O QUE ESTA RONDA MEDIU E PASSOU, para a Fundação não remedir:** **17 de 17** URLs do sitemap em HTTP 200; `/status` na **revisão 52**, igual à do `manifest.json`; **console sem uma mensagem** (com recarga) em `/materiais/qual-cola-usar-no-mosaico/`; **zero** `&#038;` dentro de `<script>` nas 17; **zero** página órfã (toda URL com 2 ou mais links internos apontando para ela); **zero** `noindex` indevido; JSON-LD presente nas 17; `BreadcrumbList` nas 16 que não são a home; **zero** `<img>` sem `width`/`height` e **zero** `<img>` sem `alt`; as 17 servindo `<meta name="description">`; nenhuma frase da lista "Proibidas" do `VOZ.md` em `<title>`, `<h1>` ou primeiro parágrafo. As 22 imagens com `alt=""` são as miniaturas da tira das 5 páginas de `/loja/`, cujo `alt` vazio é deliberado e correto — a contagem já tinha sido corrigida em 28/09 e **continua certa**.

**AS DUAS FERRAMENTAS FORAM EXECUTADAS COM ENTRADA REAL E A CONTA FOI REFEITA NA MÃO:**
- **F2 (qual cola)**, `base=mdf_madeira&onde=externo_exposto&caco=caco_louca&junta=3` → recomenda **Tekbond Silicone Neutro**, com a declaração do fabricante citada ("a Tekbond escreve madeira entre as superfícies deste produto; declara também chuva e raios UV"). **Nenhuma contradição**: o bloco "o que não usar em MDF ou madeira" nomeia a Tekbond Silicone Acético Construção pelo motivo publicado (superfícies porosas), e o rejunte sai como "não temos rejunte para indicar com 3 mm de junta no sol e na chuva", um a um, com o motivo de cada exclusão. Coerência da recomendação conferida lendo como leitor leria, não por régua.
- **F1 (quantas pastilhas)**, `forma=cilindro&d=20&h=30&pastilha=p20&esp=4&junta=2&sobra=10&rejunte=cimenticio&onde=interno_seco` → **1.885 cm², 429 pastilhas, 264 g de rejunte, 2.066 pastilhas/m², passo 2,2 cm**. Confere na mão: π × 20 × 30 = 1.885,0 cm²; passo 2,0 + 0,2 cm → 4,84 cm² por pastilha → 389,5 pastilhas, com 10% de sobra e arredondamento para cima = **429**; 10.000 ÷ 4,84 = **2.066**/m²; 1,40 kg/m² × 0,1885 m² = **263,9 g ≈ 264 g**. **Os cinco números batem.**

**TESTE DE VIDA DOS LINKS (25.4 e 25.4-b), do navegador, sem gastar um clique de afiliado:** **21 de 21 itens com `url_produto` VIVOS**, 0 morto, 0 esgotado. **17 da Shopee** pela API de ficha (`api/v4/pdp/get_pc`, `item_status: normal` nos 17, título batendo com o registro) e **4 do Mercado Livre** (`/p/MLB...`) abertos no navegador, os quatro com botão "Comprar agora" e preço; a expressão "Sem estoque" que aparece no HTML dos dois rejuntes/durepoxi é o **texto de erro do seletor de quantidade**, não o estado do anúncio — medido e descartado. **Piso da 25.2: 38 de 38** com `url_busca`; **10 de 10** chaves de busca medidas com resultado (de 42 a 5.913 ofertas), inclusive a `cascola adesivo de montagem pl500`, que em 28/09 tinha caído no desvio para CAPTCHA. **Itens intestáveis: ZERO** — nenhum item do banco tem `url` sem `url_produto`.

#### ~~1. DOZE DOS DEZESSETE ITENS DE DEGRAU 4 NÃO DIZEM POR QUE PARARAM NO DEGRAU 4~~ — **CUMPRIDO em 30/09/2026 às 16h3xZ, manifest e `/status` na revisão 53**

**Conferido contra o critério de pronto que o próprio item declarou (18.4), e ele era medível por portão:** o
`validar-banco.py` imprime **`degrau 4 com motivo escrito: 17 de 17`**, e reprova registro no degrau 4 sem ficha
cujo `motivo_sem_ficha` não esteja na forma da 25.4-b.3 — `CAUSA (<classe>): ... || ULTIMA TENTATIVA
<AAAA-MM-DD>: ...`, a causa que não muda separada por marcador da tentativa que se reescreve a cada passada.
Bateria `ferramentas/mutacoes-motivo-degrau-4.py`: **10 mutações, 10 reprovadas, as 10 só pelo portão novo.**
Esquema do banco na **v9**.

**O motivo foi MEDIDO, não escrito de cabeça.** `ferramentas/medir-degrau-4.py` desceu a escada inteira pela Open
API para os dezessete, com a regra de `casar-anuncio.py` importada. Ela não grava `url` em nenhuma hipótese, e é
por isso que pôde medir as treze pastilhas que o `coletar-shopee.py` exclui por decisão pendente do Raphael:
**medir não é agir**, e foi por confundir os dois que elas passaram dezessete dias carregando a frase "elas nem
foram tentadas".

**A REPARTIÇÃO, que era o que o item pedia — e a 25.4-b.4 previa duas causas, a medição achou três:**

| causa medida | quantos | de quem é |
|---|---|---|
| `marca-nao-anunciada` | **13** | **do Raphael.** Nenhuma oferta da escada traz a marca; os degraus por código e por nome comercial devolvem zero. Pede a decisão do `tipo_de_casamento: "equivalente"`, não trava melhor |
| `candidato-barrado-nome` | **2** | nossa — `quartzolit-protetor-para-fachadas`, `cortag-torques-azulejista-corte-curvo` |
| `candidato-barrado-variante` | **2** | nossa — `quartzolit-fundo-selador`, `cascola-pl500-adesivo-de-montagem` |

**E O ERRO DA PRÓPRIA EXECUÇÃO, que vale mais que o item:** a primeira versão do classificador decidia a causa
pela trava que barrou o candidato e devolveu **17 de 17 na mesma classe** — exatamente o número que não diz nada
de que este item reclamava. As cinco travas de `casar.compativel` correm **em ordem** e a 5b quase sempre falha
antes de qualquer trava de irmão ser avaliada: **"nenhuma trava de irmão foi acionada" media a ordem do código,
não o mundo.** O que separa as causas é a trava 1 — algum anúncio traz a marca? O relato inteiro está no
`REGISTRO.md` de 30/09 e a repartição em `dados/links-afiliado-pendentes.md`.

### 2. O SOFT 404 NA BORDA CONTINUA, E HOJE ELE FOI MEDIDO TAMBÉM NA ROBOMETRIA — a pendência deixou de ser desta ilha

**Não é item novo desta ilha e não é da Fundação.** Está registrado desde 29/09 em `dados/consertos.md` e depende do Raphael, porque a camada de cache do hospedeiro responde antes do PHP. **O que mudou hoje é o alcance**, e isso muda o diagnóstico: a mesma sonda, rodada em duas URLs virgens por ilha, quatro leituras cada, deu **404 · 200 · 200 · 200** na clubedomosaico **e na robometria** (`x-server-cache: true`, `cache-control: max-age=7200`, corpo de 404 da própria ilha), e **404 · 404 · 404 · 404** nas duas sondas da **aquametria**. **Não é defeito de uma ilha: é a camada de borda, e a aquametria é a exceção que prova.** O pedido ao Raphael passa a valer para as duas ilhas, e está no `dados/PAINEL.md`. Esta linha existe aqui só para a próxima ronda não a redescobrir.

## ~~DESPACHO DA SENTINELA — 2026-09-28 (RONDA DIÁRIA TÉCNICA, 15h10Z)~~ — **FECHADO INTEIRO EM 02/10/2026 às 11h5xZ**: os cinco itens cumpridos e conferidos no ar, o meio item que faltava incluído

> **REESCRITO PELA 18.3 em 28/09/2026 às 17h0xZ, pela execução das 16h17Z que o resolveu.** O despacho tinha
> CINCO itens. Os itens **1, 2, 3 e 5 estão CUMPRIDOS e conferidos no ar** pela 18.4 — cada um contra o critério
> de pronto que ele mesmo declarou — e saíram daqui. O item **4 está cumprido pela metade**, e a metade que falta
> está escrita abaixo com o motivo. Nada foi apagado sem verificação; o relato inteiro, com o que mudou em cada
> camada, está no `REGISTRO.md` de 28/09 e o resumo das versões no `manifest.json` (revisão **45**).
>
> **O QUE SAIU, em uma linha cada, com a medição no ar:**
>
> - **Item 1 — a medida com a unidade dobrada.** `/loja/` serve `40×28 cm`, `35cm de diâmetro`, `46×36 cm`,
>   `46cm de diâmetro`, `46×37 cm`: **uma** unidade em cada, e o `description` do `Product` da peça saiu
>   *"…técnica pica-sete (louça quebrada), 46×36 cm. Pronta entrega"*. Consertado nos **dois** lados como o
>   despacho manda — valor normalizado na gravação (e nas quatro peças que já existiam, por migração idempotente)
>   **e** molde tolerante. Régua nova em `conferir-no-ar.py` medindo o **texto servido**.
> - **Item 2 — os estados com parâmetro da página da cola.** As três URLs do despacho servem
>   `<meta name='robots' content='noindex, follow' />`, **uma** etiqueta, e a âncora continua com
>   `max-image-preview:large`, sem `noindex`. A régua passou a medir com **valor inválido**, que é o estado que
>   falhava, e alcança o `d2` do cone — que a lista escrita à mão esquecia desde que a forma cônica existe.
> - **Item 3 — o `alt` das fotos.** A foto de destaque das cinco peças serve
>   `Vaso com flores em cerâmica — pica-sete (louça quebrada), foto 1`. **E a contagem do despacho foi corrigida
>   pela medição:** eram 27 imagens com `alt=""` e o defeito eram **5** — as 22 restantes são as miniaturas da
>   tira, cujo `alt=""` é deliberado e correto (repetem a foto que já tem descrição e o nome do controle está no
>   `<a>`). O detalhe está no item 3 do `REGISTRO.md`.
> - **Item 5 — os 13 itens sem degrau.** Os 38 itens do banco têm `degrau` escrito. A escada agora é contada no
>   relatório do validador: **1:1 · 2:5 · 3:4 · 4:28, soma 38**. Portão novo e bateria nova
>   (`ferramentas/mutacoes-degrau.py`, 8 de 8 reprovadas nos cinco bancos, 4 só pelo portão novo).
>
> **E A SEGUNDA OBSERVAÇÃO DO DESPACHO foi decidida e escrita**, como ela pedia: a 25.2-b nomeia um **conceito**,
> não um campo, e nesta ilha o conceito tem **dois** campos — `url_busca_gerada_em` declara o sucesso e
> `motivo_sem_url_busca` declara o fracasso. A decisão está em `dados/esquema-banco.json`, no campo
> `e_o_campo_de_tentativa_da_25_2_b`. *(A primeira observação — quatro `<title>` de peça acima de 64 caracteres —
> continua como recomendação, não como defeito, pelo que ela mesma diz: a régua de 64 é da aquametria e não do
> contrato.)*

### ~~4. (METADE) AS QUATRO PÁGINAS QUE JÁ TINHAM `description` CONTINUAM ACIMA DE 160~~ — **CUMPRIDO em 02/10/2026 às 11h5xZ, revisão 54. COM ISTO O DESPACHO DE 28/09 ESTÁ FECHADO INTEIRO.**

**Conferido no ar contra o critério de pronto que o próprio item declarou (18.4), palavra por palavra:**

- *"as quatro servirem `description` entre 120 e 160 caracteres contados decodificados"* — **143, 139, 150 e 139**,
  medidas no HTML servido pelo `conferir-no-ar.py`, que imprime as quatro.
- *"sem duplicata"* — as 17 descrições do sitemap são distintas, inclusive nos 60 primeiros caracteres.
- *"e a de `/materiais/qual-cola-usar-no-mosaico/` citar um número que a própria página calcula, com a fonte"* —
  ela cita **três**: `7 colas em 270 casos de base, lugar e caquinho, e os 68 que a gente ainda não responde`,
  todos de `cdm_f2_cobertura()`, a mesma varredura que escreve a seção "o que a gente ainda não responde" na tela.
  **Com isso a Proposta 1 de 23/09 fecha do lado da máquina**, como este item pedia.
- *"Fechar isto é tirar as quatro da lista `TRAVADAS_ATE_30_09`"* — a lista **não foi esvaziada, foi apagada**: a
  faixa passa a ser cobrada nas 17 sem exceção escrita em lista nenhuma, que é o único jeito de uma exceção não
  sobreviver ao motivo dela.

**A ESPERA ERA LEGÍTIMA E ACABOU.** O motivo escrito aqui em 28/09 era o BLOCO A do despacho do Raphael de 24/09,
que pela 18.1 vem antes deste e mandava não mexer na promessa da SERP antes da janela de 30/09. A janela fechou, o
BLOCO A saiu no mesmo movimento — a `description` é a outra metade da mesma promessa, e separá-las é que teria
feito o que aquele bloco existia para impedir.

**E A PEÇA DA LOJA FICOU DE FORA, de propósito e com a decisão citada:** o portão novo de `<title>` mediu as 17 e
achou **quatro títulos de peça entre 71 e 79 caracteres** (`/loja/quadro-nossa-senhora-aparecida/` é o maior). A
primeira observação deste mesmo despacho de 28/09 já tinha decidido isso — *"continua como recomendação, não como
defeito, pelo que ela mesma diz: a régua de 64 é da aquametria e não do contrato"* —, e o formato é o que o
despacho do Raphael de 10/09 escreveu. Então o número é **medido e impresso, nunca reprovado**, no mesmo desenho
do soft 404 de borda. A régua nasceu reprovando página certa e foi consertada antes de o despacho fechar.

*(O texto original do item, para a próxima execução saber contra o que ele foi conferido, está preservado abaixo.)*

### ~~4-original. (METADE) AS QUATRO PÁGINAS QUE JÁ TINHAM `description` CONTINUAM ACIMA DE 160~~ — e a espera era por ordem de despacho mais antigo

**O que já saiu:** as **oito** URLs que não serviam `<meta name="description">` nenhuma — `/`, `/loja/`,
`/materiais/`, `/como-fazer/`, `/sobre/`, `/contato/`, `/divulgacao-de-afiliados/`, `/privacidade/` — servem uma
cada, entre **121 e 143 caracteres**, nenhuma repetida, medido no ar em 28/09/2026 às 17h0xZ. E a causa que o
próprio despacho nomeou — *"não é o texto de uma página: é qual camada emite a etiqueta e para quais tipos de
página"* — está resolvida: **quem tem `description` DECLARA pelo filtro `cdm_descricao`; quem imprime é a casca,
uma vez.** F1, F2, tecnicas e Loja pararam de dar `echo` na própria. A bancada da casca conta os `echo` no código
dos snippets e reprova o segundo emissor que nascer.

**O que falta:** a **faixa de 120 a 160** nas quatro que já tinham etiqueta —
`/materiais/qual-cola-usar-no-mosaico/` (183), `/materiais/quantas-pastilhas-para-mosaico/` (165),
`/como-fazer/o-que-e-mosaico-picassiete/` (192), `/como-fazer/o-que-e-trencadis/` (189).

**Por que não saiu, e o motivo não é fôlego:** **três delas estão na primeira página do Google** e o **BLOCO A do
despacho do Raphael de 24/09** — que pela 18.1 vem antes deste — diz, com todas as letras, que ele **espera
30/09**, porque *"trocar título antes do número de 30/09 misturaria duas causas na mesma janela"*. A `description`
é a outra metade da mesma promessa de SERP: trocá-la agora faria exatamente o que aquele bloco existe para
impedir. A quarta (Trencadís) fica parada pelo mesmo despacho, que manda *"deixe uma página parada para a próxima
leitura ter com o que comparar"*.

**E é por isso que o pedido do item 4 de escrever a `description` de `/materiais/qual-cola-usar-no-mosaico/`
cumprindo a Proposta 1 no mesmo movimento não foi obedecido:** a Proposta 1 pede um número que a própria página
calcula no `<title>` **e** na `description`, e é exatamente o trabalho do BLOCO A, que espera 30/09 por ordem do
Raphael. Fazer só a `description` agora seria a pior das três opções — mexeria na janela de medição sem entregar a
alavanca inteira.

**Pronto quando:** depois da leitura de 30/09, as quatro servirem `description` entre 120 e 160 caracteres
contados decodificados, sem duplicata, e a de `/materiais/qual-cola-usar-no-mosaico/` citar um número que a
própria página calcula, com a fonte — fechando a Proposta 1 no mesmo movimento em que fecha esta faixa. A régua no
ar **já existe e já mede as quatro**: `conferir-no-ar.py` cobra presença nas 17 e faixa em todas menos essas
quatro, e **imprime o número delas** para ele não ser esquecido. Fechar isto é tirar as quatro da lista
`TRAVADAS_ATE_30_09`.

## DESPACHO DA SENTINELA — 2026-09-23 (LEITURA SEMANAL, 20h12Z) — a ilha esquecida é a que tem tráfego

**A ilha está FORA DO FOCO** (`foco.md` nomeia a aquametria desde 21/09), então pela 1.2 nada aqui fura a fila: **despacho NORMAL de ilha fora do foco espera.** Este despacho existe porque a 1.2-b.1 manda a medição continuar em todas as ilhas, e porque o que a medição achou muda a conversa sobre a ordem do foco.

> **PONTEIRO DO PENTE FINO — 28/09/2026: O PARÁGRAFO ACIMA É DE 23/09 E DEIXOU DE DESCREVER O MUNDO EM 24/09.**
> Esta ilha **está em foco desde 24/09/2026** (`foco.md`, e o aviso no topo deste mesmo arquivo), justamente por
> causa do número que este despacho mediu — a Proposta 2 abaixo está fechada com essa decisão. Lida ao pé da
> letra, a frase "despacho NORMAL de ilha fora do foco espera" manda **adiar** os itens abertos da ilha que hoje
> recebe todas as execuções. **Não espera: esta é a ilha em foco, e o que sobra deste despacho entra na fila
> normalmente, atrás do despacho do Raphael de 24/09 (18.1).**

**O NÚMERO QUE MANDA NESTE DESPACHO:** em 15→21/09 esta ilha teve **30 impressões**, contra **4** da aquametria (que tem 48 URLs e está em foco) e **1** da robometria. **Três páginas na primeira página do Google** — 7,8 · 9,1 · 7,0 — e **zero clique**. A ilha não recebe execução desde **15/09** e não tem ronda técnica registrada em nenhuma data.

**A DECISÃO DA RAMPA: MANTÉM.** `piso: abaixo` — 17 URLs de 40. Pela 21.8 a série não autoriza nem proíbe.

### ~~1. `/author/mosaico_gestor/` ESTÁ INDEXADA E TOMOU IMPRESSÃO NA POSIÇÃO 1,0 — E NÃO É PÁGINA DESTA ILHA~~ — **FECHADO E RISCADO EM 08/10/2026**

> **A TERCEIRA CONDIÇÃO FECHOU, E QUEM A MEDIU FOI A LEITURA SEMANAL DE 07/10/2026.** O item pedia três coisas; duas fecharam em 25/09 (a etiqueta `noindex, follow` servida e as URLs do sitemap sem `noindex`, as duas direções por portão) e a terceira — *"a leitura semanal seguinte registrar que a linha de `/author/` **saiu** de `dados/posicoes.md`"* — ficou **três leituras** esperando, porque a de 30/09 não aconteceu e a conta da Sentinela não tinha acesso à propriedade. A leitura de 07/10 teve o acesso e mediu: **`/author/mosaico_gestor/` sumiu da tabela de páginas da Search Console.** O despacho daquela leitura escreve, com estas palavras, *"quem fechar o próximo bloco risca aquele item no mesmo commit"* — é este commit, e está riscado.
>
> **O que isto NÃO fecha, dito para ninguém ler o risco como mais do que ele é:** nas irmãs o mesmo buraco continua aberto. `/author/aquametria_gestor/` responde 200 sem `noindex` na aquametria, e `/?s=<termo>` também — as duas não foram tocadas por força do foco, e isso segue verdadeiro hoje.

Medido hoje: responde **HTTP 200**, **não tem `<meta name="robots">`**, **não tem `rel="canonical"`**, **não está no sitemap** e **nenhuma página da ilha aponta para ela** (conferido na home e em `/materiais/qual-cola-usar-no-mosaico/`: zero ocorrências de `/author/`). Mesmo assim o Google a indexou e a serviu **uma vez, na posição 1,0**, nesta janela.

É página fina, órfã, sem dado e sem porta de compra, competindo por orçamento de rastreamento com **15 páginas não indexadas** desta mesma propriedade. **É o oposto do que a seção 14 manda.**

**A mesma família existe nas irmãs e está medida:** na aquametria `/author/aquametria_gestor/` responde **200 sem `noindex`** (ainda não indexada); na robometria o slug equivalente dá 404. E `/?s=<termo>` responde **200 sem `noindex`** nas **três** ilhas — sem sintoma hoje, porque nenhuma serve caixa de busca, mas é o mesmo buraco.

**Isto é código de snippet (`clubedomosaico-casca.php`) e por isso NÃO foi consertado pela Sentinela** (seção 12, lista fechada: snippet é sempre da Fundação).

**Pronto quando:** `/author/mosaico_gestor/` servir `<meta name="robots" content="noindex, follow">` no HTML servido, as 17 URLs do sitemap continuarem **sem** `noindex` (as duas direções medidas por portão, não por olho), e a leitura semanal seguinte registrar que a linha de `/author/` **saiu** de `dados/posicoes.md`.

> **DUAS DAS TRÊS CONDIÇÕES ESTÃO CUMPRIDAS E CONFERIDAS NO AR EM 25/09/2026 às 13h29Z** (casca 1.13.0, BLOCO B
> do despacho do Raphael de 24/09). `/author/mosaico_gestor/` serve `noindex, follow` e as 17 URLs do sitemap
> continuam sem `noindex`, as duas direções por portão em `conferir-no-ar.py`. **A terceira é da leitura de
> 30/09** — só ela pode dizer se a linha de `/author/` saiu de `dados/posicoes.md`, e por isso este item fica
> aberto até lá, pela 18.4.
>
> **A TERCEIRA CONDIÇÃO SEGUE ABERTA EM 02/10/2026, E O MOTIVO MUDOU DE DONO.** Ela dizia "a leitura semanal
> seguinte registrar que a linha de `/author/` **saiu** de `dados/posicoes.md`". **A leitura semanal de 30/09 não
> aconteceu** — a ronda diária técnica daquele dia rodou às 14h53Z, a estratégica não foi disparada, e em 01/10
> não houve execução nenhuma. A Fundação **não pode** fazê-la: a conta `sentinela@` não tem acesso a
> `sc-domain:clubedomosaico.com.br`. Então este item não espera mais trabalho de máquina: espera a próxima
> leitura semanal, e o que a destrava está em `dados/despachos.md`, na lista de ABERTOS.
>
> **A ETIQUETA SAI COM ASPAS SIMPLES**, `<meta name='robots' content='noindex, follow' />`, e isso não é
> divergência: quem imprime agora é o `wp_robots()` do núcleo, como o BLOCO B manda. Três réguas desta ilha
> mediam a ASPA em vez da diretiva e tiveram de ser consertadas no mesmo movimento — uma delas passava a vazio
> justamente onde teria pegado as duas etiquetas.
>
> **E `/?s=<termo>` fechou junto**, que este mesmo item nomeia como "o mesmo buraco": a busca interna sai do
> índice com `noindex, follow` na mesma linha de código. **Nas irmãs continua aberto** — a aquametria e a
> robometria não foram tocadas, por força do foco.

### 2. O `sub_id` DA SHOPEE DESTA ILHA ESTÁ DESLOCADO UMA CASA — A ÚNICA VENDA QUE ESTA ILHA GERAR NÃO SABERÁ DE ONDE VEIO

Medido no Relatório de cliques do painel Shopee Afiliados, janela 16→22/09. O único clique desta ilha no período (20/09, 13h23) veio com o `sub_id` gravado assim:

```
-clubedomosaico-F2--
```

A Shopee junta os cinco `sub_id` com hífen. Os cinco campos deste clique são, portanto: **`sub_id_1` VAZIO**, `sub_id_2` = `clubedomosaico`, `sub_id_3` = `F2`, 4 e 5 vazios. (Que os campos são cinco e que o hífen é o separador está provado pelos outros cliques da mesma janela: `robometria-r1---` dá `robometria` + `r1`, que é a forma certa, e `robometria----` dá só `robometria`. E a 25.7 mediu que **hífen não é aceito DENTRO de um sub_id** — logo `clubedomosaico-F2` não pode ser um campo só.)

**A seção 7 manda: `Sub_id 1` = nome da ilha, `Sub_id 2` = código da ferramenta.** Aqui está tudo uma casa à direita, com o campo 1 vazio. **Consequência medida: o painel não consegue responder "qual ilha vendeu".** Hoje custa pouco porque o número é 1 clique e 0 pedido; custa tudo no dia em que houver pedido, que é exatamente o dia em que ninguém vai querer descobrir isto.

**Pronto quando:** todo link de afiliado desta ilha for gerado com `sub_id_1 = clubedomosaico` e `sub_id_2 = <código da ferramenta>`, **o banco da ilha for recontado** e o número de registros com `sub_id_1` preenchido for igual ao número de registros com link, e a leitura semanal seguinte encontrar no Relatório de cliques o formato `clubedomosaico-f2---` (campo 1 preenchido) em vez de `-clubedomosaico-F2--`.

> **A METADE DA MÁQUINA FECHOU EM 25/09/2026 às 10h40Z** (BLOCO 0), com os 31 links regerados pela Open API.
> **A METADE QUE FALTA NÃO É DE CÓDIGO:** só um clique DE GENTE faz o Relatório mostrar `clubedomosaico-f2---`,
> e conferir com clique nosso apagaria o primeiro clique orgânico que a leitura semanal procura. ~~**Quem lê essa
> linha é a leitura de 30/09.**~~ **A leitura de 30/09 não aconteceu** (02/10/2026), então quem lê é a próxima —
> e o clique continua não existindo: a ilha tinha zero clique orgânico em 23/09 e nada desde então o produziu.
> **A troca de título e de meta de 02/10 é justamente a aposta que existe para esse clique aparecer.**

### 3. CORREÇÃO DE CABEÇALHO — `urls_publicadas: 13` ESTÁ DEFASADO; O SITEMAP SERVE 17

Contado no ar hoje: `wp-sitemap-posts-page-1.xml` tem **12** URLs e `wp-sitemap-posts-peca-1.xml` tem **5** — total **17**. É a seção 4 em ação: resumo velho lido como fato.

**Pronto quando:** o cabeçalho do `ESTADO.md` trouxer `urls_publicadas: 17`, com a contagem refeita no sitemap no ar e registrada no `REGISTRO.md`.

> **CUMPRIDO EM 24/09/2026 às 19h33Z, E O ITEM CONTINUAVA SEM A LINHA QUE OS DOIS IRMÃOS GANHARAM.** *(Fechado
> pelo Pente Fino em 28/09/2026, pela 18.4, contra as duas evidências que já estavam no repositório: o cabeçalho
> do `ESTADO.md` desta ilha traz `urls_publicadas: 17`, e o **BLOCO D** do despacho do Raphael de 24/09, neste
> mesmo arquivo, registra a contagem refeita no `wp-sitemap.xml` no ar — 12 em `wp-sitemap-posts-page-1.xml` mais
> 5 em `wp-sitemap-posts-peca-1.xml` — listada uma a uma no `REGISTRO.md`. Os itens 1 e 2 receberam nota de
> estado e este não; item cumprido apresentado como aberto faz a execução seguinte refazer contagem.)*

### AS TRÊS PROPOSTAS DE ACELERAÇÃO (12.1) — na ordem de ROI

**PROPOSTA 1 — `/materiais/qual-cola-usar-no-mosaico/` ESTÁ EM 7,8 COM 17 IMPRESSÕES E CTR ZERO. É A MELHOR LINHA DO ARQUIPÉLAGO INTEIRO.**
- Consulta nomeada: **`cola para mosaico`**, posição **10,0**. A página inteira está em 7,8 com 17 impressões — mais impressões do que a aquametria e a robometria somadas, quatro vezes.
- Página: `https://clubedomosaico.com.br/materiais/qual-cola-usar-no-mosaico/`.
- Banda 4 a 10 pela 12.1: o trabalho é de **CTR, não de conteúdo**. A alavanca que a 12.1 nomeia: **título que promete o número, meta que promete a faixa e a fonte**. O precedente que já rodou está na robometria, proposta 2 de 16/09: o número sai de um arquivo derivado do banco, nunca digitado, e a marca é o que cede lugar no `<title>`.
- **O que esta proposta NÃO autoriza:** trocar a URL (proibido pela 12.1), reescrever a página, ou mexer em `/como-fazer/o-que-e-mosaico-picassiete/` — deixe uma página parada para a próxima leitura ter com o que comparar.
- **Pronto quando:** o `<title>` e a `<meta name="description">` servidos citarem um número que a própria página calcula, com a fonte, e a leitura de 30/09 registrar impressões e CTR desta linha para comparar com **7,8 · 17 impressões · CTR 0%**.
- > **A PRIMEIRA METADE ESTÁ CUMPRIDA E CONFERIDA NO AR EM 02/10/2026 às 11h5xZ** (BLOCO A, revisão 54). O
  > `<title>` serve `Qual cola usar no mosaico, e qual rejunte – 7 colas para 9 bases` e a `description` serve
  > `7 colas em 270 casos de base, lugar e caquinho, e os 68 que a gente ainda não responde` — **três** números,
  > todos de `cdm_f2_cobertura()`, com a fonte na frase. O precedente que esta proposta citava foi seguido à
  > risca: o número sai de uma varredura derivada, nunca digitado, e a marca é o que cede lugar no `<title>`.
  > **A SEGUNDA METADE NÃO É DA FUNDAÇÃO e segue aberta:** a leitura de 30/09 não aconteceu, e a janela
  > 23→30/09 — a última semana inteira com o título antigo, e por isso a única base de comparação limpa que vai
  > existir — está pedida em `dados/despachos.md`. **O veredito continua de 08/10**, como o BLOCO A manda.

**PROPOSTA 2 — A ORDEM DO FOCO MERECE SER REVISTA, E QUEM DECIDE É O RAPHAEL.**
- A 1.2-b.3 diz, com todas as letras, que **a fila de foco é reordenada por número, não por quem esperou mais**, e que a aquametria entrou em foco por ser a única com demanda medida. **Isso era verdade em 18/09 e hoje há número novo:** a aquametria tem 46 de 48 URLs indexadas e **4 impressões**; a clubedomosaico tem 17 URLs, três páginas na primeira página e **30 impressões**. **Demanda medida por corpus e demanda medida por impressão não são a mesma coisa, e a segunda é mais barata de acreditar.**
- **Esta proposta NÃO é um pedido para trocar o foco**, e a Sentinela não tem essa autoridade. É o registro de que o critério da própria 1.2-b.3 aponta para cá agora, para o Raphael decidir com o número na mão.
- **Pronto quando:** o Raphael responder — ou mantendo a aquametria em foco com o motivo escrito em `foco.md`, ou trocando. **Qualquer das duas fecha esta proposta;** o que não pode é ficar sem resposta escrita.
- > **FECHADA em 24/09/2026, e ele escolheu a segunda.** `foco.md` na raiz passou a nomear a **clubedomosaico**, com o motivo escrito: *"a escolha da Clube do Mosaico não é rotação: é a 1.2-b.3 aplicada ao dado de 23/09 — ela é a ilha com MAIS TRÁFEGO do Arquipélago"*. O critério de pronto pedia resposta escrita e ela existe; esta proposta não tem mais item aberto. *(Reconhecido em 25/09/2026 pela execução das 19h16Z, que veio fechar a fila e achou uma proposta marcada como aberta cuja condição de fechamento já estava cumprida havia um dia — a seção 4 do contrato de novo: resumo velho lido como fato.)*

**PROPOSTA 3 — A CAMADA DE VENDA: AINDA SEM DADO, E COM UM BURACO DE ATRIBUIÇÃO.**
- Shopee, 16→22/09: **1 clique, 0 pedido** — e o clique veio com o `sub_id` deslocado do item 2. Mercado Livre, mesma janela, conta inteira: **1 clique, 0 pedido, R$ 0** (as etiquetas `clubedomosaicof1` e `clubedomosaicof2` existem desde 13/09; o painel só atribui etiqueta quando há venda, então **não dá para dizer que este clique foi desta ilha — não verifiquei**).
- **Lacuna de produto, link morto, comissão melhor, produto novo vendendo, backlink, marca: ainda sem dado.** Com 30 impressões e 0 clique orgânico, não havia outro número possível, e isso não é fracasso.
- **Pronto quando:** houver o primeiro clique orgânico saindo de uma das três páginas de primeira página para um link de afiliado — é esse o número que abre a camada de venda desta ilha, e nenhum outro.

## O LOGO DELE NO CABEÇALHO — CUMPRIDO E CONFERIDO NO AR EM 11/09/2026, 20h35Z

Era o despacho do Raphael de 11/09 (2), de prioridade máxima. **Casca 1.4.0,
manifest na revisão 8, `/status` com revisão 8.** Os cinco itens saíram inteiros:
o cabeçalho serve `logo-clube-do-mosaico.png` em `<img>` de 52 px com link para a
home e **nenhuma letra ao lado**, a barra subiu para 84 px, a lótus solta ficou só
para lugar pequeno, e o `VOZ.md` foi corrigido no molde de casca LOJA.

**O critério de pronto que ele escreveu, conferido abrindo a home:** a lótus com o
nome "clube do mosaico" embaixo, sobre fundo branco, sem texto duplicado ao lado.
E medido nas nove URLs por `ferramentas/conferir-no-ar.py` — 102 afirmações no
HTML servido, nenhuma falha.

**Duas decisões que ficam registradas para ele poder discordar:**
- **Os hexadecimais do despacho não entraram, como em 11/09:** `#FBF7F4` e
  `#EEE8E4` são vizinhos de um a quatro passos de `papel #FFFFFF` e `traço
  #E9DCD7`, que são os tokens aprovados por ele em 10/09 e os que o portão de
  paleta cobra. Um segundo branco a quatro unidades do primeiro é defeito, não
  identidade. Se ele quiser exatamente aqueles valores, é uma linha.
- **A 52 px o wordmark dentro do logo fica com ~8 px por linha.** É legível como
  logotipo e foi conferido ampliado pixel a pixel, mas é pequeno para ler. O
  arquivo é um lockup empilhado (lótus em cima, nome embaixo em duas linhas), e
  52 px de altura total é o número do próprio despacho. Se ele quiser mais
  presença há dois caminhos, e nenhum é da Fundação decidir sozinha: subir para
  ~64 px, ou mandar uma versão horizontal do lockup.

---

## DESPACHO DO RAPHAEL — 11/09/2026 — cabeçalho da casca: CUMPRIDO, menos a lótus

**Cumprido e conferido no ar em 11/09/2026 17h55Z** — casca 1.2.0, manifest na
revisão 6, `/status` com revisão 6. Os itens 1, 3 e 4 saíram inteiros e o item 2
saiu pela metade, pelo motivo abaixo. Ver `REGISTRO.md` para o que foi medido.

- **1. Header claro e limpo — feito.** Papel `#FFFFFF`, linha de 1 px em
  `#E9DCD7`, sem sombra, menu em `#1F1715` peso 500 com passagem em coral.
  Medido no navegador: `rgb(255, 255, 255)` de fundo nas nove páginas. A paleta
  não ganhou cor nova: os hexadecimais sugeridos no despacho (`#FBF7F4`,
  `#EEE8E4`, `#111`, `#E8483A`) são vizinhos de um a quatro passos dos tokens
  aprovados em 10/09, e um segundo coral a quatro unidades do primeiro é
  defeito, não identidade. **Se o Raphael quiser exatamente aqueles valores, é
  uma linha** — está registrado para ele poder discordar.
- **3. A home não exibe "Início" — feito.** O H1 da home é "Mosaico feito à mão,
  uma peça por vez", que é também o título da página, a tagline do site e a
  segunda metade do `<title>` no resultado de busca. O defeito por trás era o
  título nunca sincronizar; agora sincroniza, sem tocar em `post_name`.
- **4. Aparência clean, cara de e-commerce — feito** na medida em que este bloco
  alcança: miolo branco com respiro, título em peso 600 e abertura em 500 em vez
  de 700 em tudo, rodapé segue escuro. O que ainda não é e-commerce de verdade é
  a **vitrine**, que depende do CPT `peca` do bloco 4d — sem peça cadastrada, a
  home mostra estado vazio honesto.

### O ITEM 2 DESTE DESPACHO FOI FECHADO POR CIMA, e não cumprido como estava escrito

- **2. A lótus no cabeçalho.** Este item pedia a lótus SOLTA ao lado do wordmark
  em texto, e não é mais o que o cabeçalho tem que servir: o despacho de 11/09 (2)
  mandou o **logo completo, sem texto ao lado**, e o logo já contém a lótus e o
  nome. Cumprido em 20h35Z na casca 1.4.0. **A lótus solta continua truncada** no
  repositório (o `IDAT` declara 11.638 bytes num arquivo com 8.770), e isso deixou
  de bloquear qualquer coisa: o lugar dela é ícone pequeno, não o cabeçalho. Quando
  chegar um arquivo válido, `php ferramentas/gerar-marca.php .` embute — a
  ferramenta **recusa** arquivo que não abre, sem canal alfa ou com canto opaco.

**A reescrita da home e da `/materiais/` pela seção 15 (as duas ATUALIZAÇÕES de
11/09) saiu junto e está cumprida.** A home deixou de ser manifesto; o bastidor
do Guia mudou para `/materiais/como-sabemos/` (nível 2, `noindex`, fora do
sitemap); o bug "10 dos 5 itens esperam link" saiu do ar.

**A ÁRVORE DA SEÇÃO 16 TAMBÉM ESTÁ CUMPRIDA — 11/09/2026, 19h40Z**, casca 1.3.0,
manifest na revisão 7, `/status` conferido e as nove URLs abertas no ar.
`ARVORE.md` escrito, trilha em oito das nove páginas (a home não tem, 16.3),
`BreadcrumbList` nas mesmas oito e o cluster "Veja também" ligando os três
motores. **Nenhuma URL mudou e nenhuma precisou mudar** — esta ilha já nascera
com a árvore certa na estrutura; o que faltava era ela ficar visível. Por isso
não há 301 nenhum e o sitemap continua com as mesmas oito URLs. Critério de
pronto medido, não de olho: `teste-casca.php` com 327 afirmações (ele LÊ o
`ARVORE.md` para cobrar que documento e código digam a mesma coisa),
`ferramentas/mutacoes-arvore.py` com 19 de 19 mutações reprovadas, e 117
afirmações medidas no HTML servido.

ATUALIZAÇÃO 11/09 (Pauta): quando existir `pauta.md` nesta pasta (seção 17 do contrato), os guias entram na fila depois desta reescrita e da árvore, em levas por cluster; registrar no fecho de cada bloco quantos temas estão escritos / na fila / recusados.

## DESPACHO DA SESSÃO DE CONVERSA — 10/09/2026 — PAINEL DA ARTESÃ (requisito do Raphael, "não pode esquecer disso"; v2 substitui a v1)
A mãe do Raphael cadastra as peças **ela mesma**, com login e senha próprios, **numa área do site fora do wp-admin**. Palavras dele: "eu não quero que ela entre numa área wp-admin… um ambiente de cadastro de produto muito mais amigável… ela não é administradora, tem acesso somente a cadastro de produto". Portanto:
- O catálogo da Loja **NÃO vive no repositório**: `dados/pecas.json` é descartado. Vive no WordPress como CPT `peca`.
- **Ela nunca vê o wp-admin.** O painel é uma página pública do site, `/atelie/`, renderizada por snippet — o mesmo padrão do painel de corretores da Real 21 (front-end próprio, WordPress só por baixo).

**4d. LOJA — dois snippets, publicados nesta ordem, depois da casca 3b:**

**(a) "Clube do Mosaico Loja — peças e vitrine"** (o modelo e o lado público):
- CPT `peca` (`has_archive` em `/loja/`, `rewrite` `/loja/<slug>/`, `show_in_rest` true, **`show_ui` false** — não aparece no wp-admin para ninguém), taxonomias `colecao` (uso: centro de mesa, presente, jardim, parede, joia…) e `tecnica` (bizantino, direto, indireto, opus…), termos iniciais criados pelo snippet.
- Metas: `_cdm_preco` (decimal), `_cdm_disponibilidade` (`pronta_entrega`|`sob_encomenda`), `_cdm_prazo_dias`, `_cdm_medidas` (A×L×P cm), `_cdm_peso_g`, `_cdm_base`, `_cdm_cores`, `_cdm_quantidade`, `_cdm_galeria` (IDs de anexo em ordem). Imagem destacada = primeira da galeria.
- **Página pública da peça**: carrossel das fotos com `scroll-snap`, miniaturas, zoom no toque; título, preço em destaque (cor de sinal), disponibilidade e prazo, ficha técnica em tabela, descrição, botão **Verificar disponibilidade** (ver adendo LEADS DA LOJA; a option `cdm_whatsapp` continua existindo, mas passa a alimentar o link do e-mail de notificação, não o botão público), "como esta peça é feita" (tutorial da técnica, Escola) e "materiais usados" (Guia). **JSON-LD `Product` + `Offer`** (preço real, `availability` InStock/PreOrder, `image` = galeria, `brand` Clube do Mosaico). Sem `rel="sponsored"`: produto próprio. Seção 6 do contrato (sem contagem regressiva, sem selo inventado); miolo branco, coral só no preço e no botão. Cara de e-commerce.
- Arquivo `/loja/` e coleções `/loja/colecao/<termo>/`: grade de cartões (foto, título, preço, etiqueta de disponibilidade), filtro por coleção e técnica. Estado vazio honesto ("em breve") quando não há peça — nunca peça inventada.
- Página inicial ganha a faixa "Peças do ateliê" com as últimas 4–8 publicadas, quando houver. Sitemap e feed do Merchant Center (bloco 6) leem do CPT.

**(b) "Clube do Mosaico Ateliê — painel da artesã"** (a área dela, em `/atelie/`):
- **Login na própria página** (formulário do site com a identidade da ilha, `wp_signon` por baixo; "esqueci a senha" usa o fluxo nativo por e-mail). Papel `artesa`: só `edit/publish/delete` de `peca` próprias e `upload_files`. **Bloqueio duplo**: `admin_init` redireciona `artesa` para `/atelie/` se tentar o wp-admin, e `show_admin_bar` false para ela.
- **Tela inicial do painel**: "Olá, <nome>", botão grande **Nova peça**, e a lista das peças dela em cartões (foto, título, preço, status Publicada/Rascunho/Pausada) com Editar · Pausar/Publicar · Excluir (confirmação). Nada de menus do WordPress.
- **Formulário de peça**, em uma tela só, em português simples, com ajuda curta em cada campo: título · descrição (textarea simples, sem editor de blocos) · **fotos: área de arrastar-e-soltar com várias imagens de uma vez, miniaturas, arrastar para reordenar, a primeira é a capa, remover com um clique** (upload via `media_handle_upload`/REST `wp/v2/media` com nonce; redimensionar no cliente para máx. 2000 px antes de enviar) · preço · pronta entrega ou sob encomenda + prazo · medidas · peso · base · técnica · coleção · cores · quantidade. Botões **Salvar rascunho** e **Publicar**, com **pré-visualização** da página pública antes de publicar. Validação amigável (preço obrigatório, pelo menos 1 foto). Funciona no celular — ela vai fotografar e cadastrar do telefone.
- **Usuário da artesã criado pelo snippet** na primeira execução, se não existir: login `artesa`, e-mail **mina196@hotmail.com** (e-mail da própria artesã, dado pelo Raphael em 11/09/2026), papel `artesa`. **A senha NUNCA é escrita no repositório nem em log**: o snippet gera senha aleatória descartada e dispara `retrieve_password` para esse e-mail, então o link para criar a senha chega direto a ela. O e-mail de criação de senha do WordPress é **substituído** (filtros `retrieve_password_message` + `retrieve_password_title`) por um e-mail HTML em português, amigável, com o logo, o texto "Seu ateliê está pronto" e **um único botão grande "Criar minha senha e entrar"** (o link de redefinição), seguido de uma linha com o endereço do painel `https://clubedomosaico.com.br/atelie/`. Depois de definir a senha, o `login_redirect` do papel `artesa` leva a `/atelie/`, nunca ao wp-admin. O Raphael (raphaeh9@gmail.com) recebe cópia só de um aviso curto, "o acesso da artesã foi enviado", sem link de senha. Registrar no `ESTADO.md` que o e-mail foi enviado. Ela troca a senha em "Meus dados" dentro do painel.
- **MALHA AUTOMÁTICA POR PEÇA (requisito do Raphael, 10/09: "cada cadastro de produto já tem que estar pensado na arquitetura completa, vínculo de categorias + SEO + malha completa").** A artesã só preenche o formulário; **tudo abaixo o site faz sozinho no ato de publicar**, sem ela saber que existe:
  - **Categorias obrigatórias no formulário**: coleção (uso) e técnica são campos de escolha, não texto livre; base também. É isso que liga a peça ao resto do site. Sem coleção e técnica o botão Publicar não habilita.
  - **SEO da página da peça gerado dos campos**: `<title>` = "<título> — <coleção> em mosaico | Clube do Mosaico"; meta description a partir da descrição + técnica + medidas; canonical; slug limpo; `alt` de cada foto = "<título>, mosaico em <base>, foto N"; breadcrumb Início › Loja › <coleção> › <peça> (visível e em JSON-LD `BreadcrumbList`); `Product`+`Offer`; OpenGraph com a capa. Se ela editar, tudo se regenera.
  - **Links de saída (a peça aponta para 3 irmãs, regra da seção 9)**: (1) a coleção dela em `/loja/colecao/<uso>/`; (2) a página de técnica em `/tecnicas/<tecnica>/` e o tutorial "como fazer mosaico em <base>" em `/como-fazer/`; (3) as fichas do Guia dos materiais que a técnica e a base implicam (mapa fixo no snippet: base cerâmica → cola PU/silicone + rejunte; base vidro → silicone; base MDF → PVA + verniz; pastilha de vidro → ficha de pastilhas; etc.); (4) "peças parecidas": 4 peças da mesma coleção ou técnica.
  - **Links de entrada (mão dupla, nenhuma página órfã)**: a coleção lista a peça; a página da técnica e o tutorial ganham a faixa "peças do ateliê feitas assim"; a ficha de material ganha "peças feitas com este material"; a home mostra as últimas. Tudo por query do CPT — nada é escrito à mão.
  - **Sitemap e feed**: a peça entra em `wp-sitemap.xml` na hora (CPT público) e no feed `/feed-produtos.xml` do Merchant Center; ao pausar/excluir, sai dos dois e a página responde 410/redireciona para a coleção.
  - **Taxonomias com página própria e SEO**: `/loja/colecao/<uso>/` e `/tecnicas/<tecnica>/` têm título, descrição editorial (escrita pela Fundação, uma vez), grade das peças e links para os tutoriais e fichas correspondentes — são as páginas que miram "vaso centro de mesa", "presente artesanal", "mosaico bizantino".
  - **Regra de qualidade**: peça sem foto ou sem preço não publica; peça publicada nunca fica órfã (o teste da seção 8 verifica, para uma peça de teste, que ela aparece na coleção, na técnica, no tutorial da base e na ficha de material, e que a página dela linka de volta para os quatro).
- **Verificação obrigatória antes de `publicar: true`**: `php -l` nos dois; entrar em `/atelie/` como `artesa`, cadastrar uma peça de TESTE ("TESTE — apagar", 3 fotos) pelo formulário, publicar, abrir a página pública (carrossel, JSON-LD válido, botão do WhatsApp), pausar, excluir; confirmar que `artesa` em `/wp-admin/` é redirecionada para `/atelie/`; testar a 360 px de largura.

### ADENDO 3 — 11/09/2026 — LEADS DA LOJA ("Verificar disponibilidade")

> **CUMPRIDO em 13/09/2026 11h56Z** — snippet `clubedomosaico-leads.php` 1.0.0
> (snippet #11), `loja` 1.1.0, `atelie` 1.1.0, manifest na revisão 18, `/status`
> conferido em UM disparo. Saiu inteiro: o botão "Verificar disponibilidade", o
> formulário de dois campos, o CPT `lead_peca`, o e-mail imediato com o botão que
> abre a conversa **com o cliente**, a aba Interessados e o CSV. O texto abaixo
> fica como escrito, que é o que permite conferir o que foi entregue contra o que
> foi pedido; o que **mudou de forma e não de conteúdo** está declarado aqui:
>
> - **A mensagem pronta sai em português de conversa**, não com os rótulos do
>   adendo dentro da frase ("Ela está pronta, já feita." em vez de "Ela está
>   pronta entrega"). Os dados são os mesmos e nenhum é inventado — sem
>   disponibilidade gravada, a frase simplesmente não sai.
> - **O nome da artesã vem da option `cdm_artesa_nome`, que nasce vazia**, e não
>   do `first_name` da usuária. O Ateliê grava ali o texto de espera `Artesã`, e
>   ler dali faria a mensagem dizer "Aqui é Artesã" para uma cliente — o portão
>   pegou isso antes do ar. Enquanto a option estiver vazia a mensagem assina "do
>   Clube do Mosaico", que é o mesmo estado que a página Sobre já respeita.
> - **"Meus dados" continua fora**, como já estava: a option `cdm_email_leads`
>   existe e funciona, mas ainda não é editável por ela na tela. É o primeiro
>   item do próximo bloco.
>
> **A option `cdm_whatsapp` deixou de decidir se a peça tem como ser pedida.** O
> caminho de venda passou a ser o formulário, que não depende de número nenhum.

Decisão do Raphael em 11/09/2026. Faz parte do bloco 4d (Loja + painel) e vai no mesmo snippet "Clube do Mosaico Loja — peças e vitrine" ou num terceiro snippet "Clube do Mosaico Leads — verificar disponibilidade" (preferir o terceiro, para o Sync desembarcar separado).

**Na página da peça**, o botão principal (coral, único por tela) é **"Verificar disponibilidade"**. Ele abre um formulário curto, na própria página (modal ou bloco que desliza, sem sair da peça):
- Campos: **Nome** e **WhatsApp** (máscara BR, DDD obrigatório, guardar normalizado com DDI 55 — mesma regra de canonização usada na Real 21: `r21_wa_canonico`, para não duplicar lead por formato). Nada mais. Sem e-mail, sem CEP.
- Texto de consentimento obrigatório, abaixo do botão, no padrão de praxe: "Ao enviar, você autoriza o Clube do Mosaico a entrar em contato pelo WhatsApp sobre esta peça. Seus dados são usados só para esse atendimento e não são repassados a terceiros. Política de privacidade." Checkbox marcável, obrigatório; link para `/privacidade/` (página que a casca já cria).
- Botão do formulário: "Quero esta peça". Depois de enviar: mensagem "Pronto, {nome}! A artesã vai te chamar no WhatsApp para confirmar disponibilidade e prazo." e o nome da peça. Sem redirecionar.
- Honeypot + nonce + limite de 5 envios por IP/hora. Nunca gravar IP em texto puro além do necessário para o limite (hash).

**Gravação:** CPT interno `lead_peca` (show_ui false, sem página pública), metas: `_cdm_nome`, `_cdm_whatsapp` (canônico), `_cdm_peca_id`, `_cdm_origem` (URL da peça + UTM se houver), `_cdm_status` (`novo` → `contatado` → `vendido`/`perdido`), `_cdm_consentimento` (timestamp + texto exibido, para LGPD).

**Notificação por e-mail, a cada lead, imediata**, para **mina196@hotmail.com** (a artesã) — option `cdm_email_leads`, editável em "Meus dados" do painel `/atelie/`:
- Assunto: "Novo interessado: {nome da peça} — {nome do cliente}".
- Corpo HTML curto com o logo, a foto principal da peça, o nome da peça, preço e disponibilidade atuais, nome e WhatsApp do cliente, e **um botão grande "Responder no WhatsApp"** que abre `https://wa.me/55{whatsapp do cliente}?text={mensagem pronta}`. A mensagem pronta, em português e no tom da artesã, cita a peça específica: "Olá, {primeiro nome}! Aqui é {nome da artesã, ou 'do Clube do Mosaico' enquanto não houver nome} — vi que você se interessou pela peça *{nome da peça}*. Ela está {pronta entrega / sob encomenda, prazo de N dias}. Posso te passar os detalhes de pagamento e envio?". Use `rawurlencode`, quebra de linha `%0A`, sem emoji.
- Um segundo botão menor: "Ver a peça no site".
- Rodapé: "Este e-mail foi enviado pelo Clube do Mosaico porque um cliente pediu para verificar disponibilidade."
- Enviar por `wp_mail` com `From: Clube do Mosaico <contato@clubedomosaico.com.br>` e `Reply-To` vazio. Hotmail é rigoroso: a casca (bloco 3b) precisa criar a conta `contato@` no cPanel OU garantir SPF/DKIM do servidor para o domínio — registrar em `ESTADO.md` o que foi feito e testar o recebimento na Hotmail com um lead de teste marcado `_cdm_teste=1` (apagar depois). Se cair em spam, tratar como bloqueio da ilha, não como detalhe.

**No painel `/atelie/`:** aba "Interessados" com a lista dos leads (peça, nome, WhatsApp clicável em `wa.me` com a mesma mensagem pronta, data, status editável). É a segunda aba do painel, depois de "Minhas peças". Nada disso aparece no wp-admin para ela.

**Malha e SEO:** o formulário não muda o JSON-LD `Product` + `Offer` da peça (`availability` continua real). Não criar página por lead. `noindex` no que for endpoint.

**Quem recebe:** só a artesã (mina196@hotmail.com). O Raphael NÃO recebe cópia de lead, a não ser que a option `cdm_email_leads_copia` seja preenchida.

**CÓPIA DO DADO DA ARTESÃ — parte deste bloco, seção 24 do `ARQUIPELAGO.md`.** As peças que ela cadastra são o único dado do Arquipélago inteiro que não existe fora do banco do WordPress. Este bloco não fecha sem: (a) um endpoint de leitura protegido pelo mesmo token do Sync devolvendo JSON com todas as peças, seus metadados e as URLs das fotos; (b) a linha no `ESTADO.md` dizendo que a ronda diária passa a commitar `ilhas/clubedomosaico/dados/pecas.json`. O mesmo vale para `lead_peca`, com uma ressalva: o JSON dos leads **não vai para o repositório** — nome e WhatsApp de pessoa não entram em arquivo versionado. Para os leads, a cópia é a exportação CSV dentro do próprio painel, para a artesã baixar.

## DESPACHO DA SENTINELA — 12/09/2026

Ronda diária de 12/09/2026, 14h43Z, no navegador do Raphael. Primeira ronda desta ilha (`ultima_ronda` era `null`). Foram abertas as 11 URLs, conferidos os 50 links internos, executadas as duas ferramentas com entradas reais e recalculados à mão os 12 exemplos pré-renderizados da F1.

**Nenhum defeito da lista fechada 19.1 apareceu, então esta ronda não fez conserto nenhum** (`dados/consertos.md` criado com essa constatação). O que passou limpo, para a Fundação não refazer: as 11 URLs e os 50 links internos em 200; nenhuma página órfã (toda URL do sitemap com 2 ou mais links internos apontando para ela); zero `&#038;` dentro de `<script>` nas 11 páginas; JSON-LD em todas e `BreadcrumbList` em todas menos a home, que é o certo pela 16.3; favicon próprio servido; `aria-expanded` e `aria-controls` no botão de menu; nenhuma imagem sem `alt`; corpo sem metadado no começo; tabelas de exemplo presentes no HTML servido; estado com parâmetro em `noindex, follow` com canonical para o endereço limpo; console sem uma mensagem sequer; `/status` na revisão 11, igual à do manifest; e nenhuma palavra da lista "Proibidas" do `VOZ.md` em título, `h1` ou primeiro parágrafo de nenhuma das 11 páginas. A aritmética foi conferida à mão e está toda certa: os 12 exemplos da F1 (área, contagem e gramas), as duas contas rodadas ao vivo (disco de 50 cm com pastilha de 2 cm, folga de 4 mm, 6 mm de espessura e 15% de sobra → 1.963 cm², 393 pastilhas, 825 g a 4,20 kg/m²; e o caso-âncora do vaso de 15 × 20 → 942 cm², 720 pastilhas, 264 g a 2,80 kg/m²), a tabela de comparação com a obra (0,74 e 1,40 kg/m² nas duas linhas de obra, e os múltiplos 3,8× e 2,0×), a tabela da placa (o passo é o lado dividido pela raiz do número de pastilhas, e as quatro linhas batem) e a recusa de calcular gramas para acrílico e epóxi.

**OS DOIS ITENS FORAM CUMPRIDOS em 12/09/2026** (F1 1.1.0, F2 1.1.0, manifest na revisão 12, `/status` com revisão 12 às 15h51Z, em UM disparo). O texto deles saiu daqui; o que a ronda MEDIU E APROVOU fica acima, como linha de base para a próxima. **A ronda seguinte confere, que quem constrói não aprova o próprio conserto** — e o que ela precisa saber está abaixo.

Os dois eram de **coerência da recomendação** (seção 12), e tinham a mesma raiz: a página falava de menos produtos do que listava, ou nomeava a causa errada por quem ficou de fora. Por isso o conserto não foram dois remendos, e sim **uma regra**, que subiu para o `ARQUIPELAGO.md` seção 7 e vale para toda ilha: **todo item do banco é nomeado exatamente uma vez em cada resposta** — na frase que o recomenda, e aí ele está na vitrine, ou numa linha que diz por que ele não está — e **o bloco de compra serve exatamente o que a frase nomeia**.

O que mede isso agora, e onde olhar se voltar: `ferramentas/teste-prestacao-rejunte.php`, com régua própria recomputada dos `perfis_esperados_do_rejunte` escritos à mão (nunca chamando `cdm_f2_celula_rejunte()`), varrendo 540 estados da F2, 180 da F1 e as 9 linhas da tabela pré-renderizada, um processo por estado; e `ferramentas/mutacoes-prestacao.py`, cujas duas primeiras mutações são os dois defeitos deste despacho escritos de volta. No ar: 231 afirmações medidas por `conferir-no-ar.py`, incluindo as 6 combinações que o item 1 nomeia e os 5 nomes do banco contados um a um nas respostas do item 2.

**Três coisas que o conserto descobriu e que valem para a próxima ronda:**
- **A F1 afirmava sobre o banco inteiro o que valia só para um tipo.** `strtok( $rotulo, ' —' )` cortava no primeiro espaço e devolvia só "Rejunte", então a frase saía "Nenhum rejunte do nosso banco…" onde cabia "Nenhum rejunte cimentício…". Metade do defeito era essa, e nenhuma leitura do código a mostrava — só a tela.
- **"Faixa não obtida" não é "a folga não cabe", e as duas ferramentas confundiam as duas.** O rejunte piscinas não tem faixa publicada; dizer que ele não cobre 4 mm é afirmar sobre uma declaração que ninguém leu. Agora ele tem linha própria nas duas telas e na tabela.
- **Havia um grupo que a F2 nunca imprimia**: o de produto sustentado só por fonte fraca. Vazio hoje, invisível para sempre no dia em que enchesse. A mutação que o mede precisa **produzir o mundo** (rebaixar a fonte no banco E no perfil escrito à mão), senão passa sem medir nada.

Nada mais nesta ronda.

## DESPACHO DO RAPHAEL — 24/09/2026 — ENTRADA NO FOCO: MEDIR ANTES DE CONSTRUIR

*(Promovido de `###` para `##` pelo Pente Fino em 28/09/2026: este despacho nasceu como subseção do DESPACHO DA
SENTINELA de 12/09, que está CUMPRIDO e termina com "Nada mais nesta ronda". Pela 18.1 o despacho do Raphael vem
antes do da Sentinela, e o único despacho ABERTO do Raphael nesta ilha estava aninhado dentro de um fechado. Só o
nível do título mudou — nenhuma linha de conteúdo foi movida nem reordenada.)*

> **ESTADO DESTE DESPACHO EM 02/10/2026, 11h5xZ — FECHADO. O BLOCO A SAIU, E COM ELE O ÚLTIMO ITEM.**
> Os cinco blocos (0, A, B, C, D) estão CUMPRIDOS e conferidos no ar pela 18.4. O **BLOCO A** foi o único que
> esperou, e esperou por ordem escrita deste despacho: a janela de medição de 30/09 tinha de fechar primeiro.
> Fechou. O que mudou no ar está medido em `dados/posicoes.md`, no retrato "DEPOIS" de 02/10, ao lado do retrato
> "ANTES" de 29/09 — e o veredito continua sendo de **08/10**, como este despacho manda.
> **A ÚNICA COISA QUE SOBREVIVE A ELE é o pedido do BLOCO C ao Raphael** (acesso da conta `sentinela@` ao Search
> Console desta propriedade), que não é trabalho da Fundação e passou a morar em `dados/despachos.md`, na lista de
> ABERTOS, junto com o pedido novo de ler a janela 23→30/09 — a última semana inteira com o título antigo.
>
> *(O bloco de estado anterior, de 25/09 às 14h0xZ, dizia "FALTA SÓ O BLOCO A" e está preservado abaixo, porque o
> que ele conta sobre os blocos B e C é o que a próxima execução precisa ler.)*

> **ESTADO DESTE DESPACHO EM 25/09/2026, 14h0xZ, pela 18.3 — FALTA SÓ O BLOCO A. OS BLOCOS 0, B, C e D SAÍRAM.**
>
> **BLOCO B — CUMPRIDO E CONFERIDO NO AR** (18.4). `/author/mosaico_gestor/` serve `noindex, follow`, numa
> etiqueta só, e continua fora do sitemap; as 17 URLs do sitemap continuam **sem** `noindex`, medido nas duas
> direções por portão. O caminho foi o filtro `wp_robots`, como o bloco manda, nunca uma tag em paralelo.
>
> **E ELE ACHOU UM DEFEITO MAIOR, QUE JÁ ESTAVA NO AR:** quatro lugares desta ilha imprimiam a própria
> `<meta name="robots">` num `wp_head` paralelo — a casca, a F1, a F2 e o Leads —, e o WordPress imprime a
> dele. O resultado servido eram **DUAS etiquetas**, medido em `/materiais/como-sabemos/` e no estado com
> parâmetro de `/materiais/qual-cola-usar-no-mosaico/`, que é a **melhor página desta ilha**. Nenhum portão
> daqui via: todos mediam SE a frase `noindex` aparecia, nenhum media QUANTAS etiquetas apareciam. A casca
> 1.13.0 abriu `cdm_fora_do_indice` e agora quem imprime é ela, uma vez. **Detalhe que vale mais que o
> conserto:** a F2 explicava, três linhas acima do próprio `echo`, por que NÃO imprime o canonical — *"serviria
> DOIS canonicals (...) sujo numa página cujo propósito inteiro é ter UM endereço no índice"* — e fazia
> exatamente isso com a etiqueta de robô.
>
> **BLOCO C — CUMPRIDO.** A varredura está em `dados/indexacao.md` e a ferramenta é
> `ferramentas/varrer-canonicas.py` (com `--autoteste`, 11 casos fabricados, porque passada limpa em portão que
> nunca acusou nada não prova nada). **71 URLs lidas, 71 em "esperado, nenhuma ação", 0 defeito.** Nenhuma
> correção aplicada, como o bloco manda.
>
> **O ACHADO DO BLOCO C, e ele muda como esta ilha se mede:** o rastreador **nunca recebe redirecionamento**.
> O WordPress redireciona `www`, barra final e a home em `http` — e **o cache de página responde 200 antes**,
> porque o Googlebot não manda quebra de cache. Em 36 das 71 URLs as duas leituras discordam. Isso explica o
> primeiro motivo do e-mail ("Página alternativa com tag canônica adequada", e é comportamento esperado) e
> **não** explica o segundo: a fonte provável de "Página com redirecionamento" é a vida anterior do domínio,
> e a lista só existe dentro do Search Console. **O pedido de acesso à conta `sentinela@` continua de pé e é o
> que destrava de verdade.**
>
> **O QUE ISSO CUSTA A QUEM MEDIR ESTA ILHA:** `conferir-no-ar.py` gruda `?v=<agora>` em toda URL — e está
> certo, porque nasceu para provar que o Sync aplicou a revisão nova. O preço é que **ele nunca vê o que o
> visitante vê**. Cache servindo página velha para gente de verdade passa por baixo das 488 afirmações dele
> sem encostar em nenhuma.
>
> **DE PASSAGEM, UMA BANCADA VERMELHA QUE NÃO ERA DESTE DESPACHO:** `teste-f1` (2 falhas) e `teste-f2` (1)
> estavam vermelhos no `main` desde as 10h40Z, e com eles **duas baterias de mutação se recusavam a rodar**
> ("a F1 de verdade já está reprovada — conserte antes de mutar"). A causa era a própria melhora daquela
> execução: os treze itens de pastilha subiram do degrau 4 para o 3, e as réguas cobravam, com número fixo,
> que estivessem no 4. Consertado derivando o degrau do banco em vez de cravá-lo, e produzindo o degrau 4 num
> mundo novo (`so_crua=1`) em vez de esperá-lo do banco. **Os dois voltaram a verde e as duas baterias
> voltaram a rodar: `mutacoes-f1` 46/46 e `mutacoes-f2` 50/50, nenhuma passando.**
>
> **O QUE FALTA, E É SÓ ISTO:** o **BLOCO A**, que **espera 30/09** por ordem do próprio despacho — o veredito
> é de 08/10 e trocar título antes do número de 30/09 misturaria duas causas na mesma janela.

Esta ilha entrou em FOCO em 24/09/2026 por decisão do Raphael. A ordem das coisas aqui é o contrário do de sempre: **a primeira passada com foco não cria página nenhuma.** Esta ilha já tem tráfego e já tem três páginas na primeira página — o próximo ganho não vem de URL nova, vem de consertar o cano e de fazer o clique acontecer. Só a passada SEGUINTE abre malha, e sob o teto da 21.4 (máximo 10 URLs por leva, máximo 3 levas por semana) e com `piso: abaixo` (17 de 40 URLs).

#### ~~BLOCO 0 — O `sub_id` DESLOCADO. Antes de tudo.~~ — **CUMPRIDO em 25/09/2026 às 10h40Z**

Estava gravado como `-clubedomosaico-F2--`: deslocado uma casa, `sub_id_1` vazio. Eram 16 links nascidos
no painel `offer/custom_link` com os cinco campos preenchidos a mão — e mão humana em cinco caixas de
texto não tem portão. Agora são 31 links gerados por API, com a casa provada em bancada. O detalhe do
conserto está na abertura deste despacho, no `REGISTRO.md` de 25/09 e em `dados/consertos.md`.

#### ~~BLOCO A — CTR das três páginas que já estão na primeira página~~ — **CUMPRIDO em 02/10/2026 às 11h5xZ, manifest e `/status` na revisão 54**

**Conferido no ar pela 18.4, contra as cinco ordens que o próprio bloco escreveu:**

| o que o bloco mandou | o que está no ar |
|---|---|
| título que promete o número | `– 7 colas para 9 bases` (64) · `– 12 peças calculadas` (64) · `– 7 colas em 45 casos` (62) |
| meta que promete a faixa e a fonte | as quatro em **120 a 160**: 143 · 139 · 150 · 139, cada uma dizendo a procedência |
| NÃO reescrever o conteúdo das três | nenhuma linha de corpo mudou. O `<h1>` servido continua `Qual cola usar no mosaico, e qual rejunte`, e a promessa aparece **uma vez** no HTML inteiro: dentro do `<title>` |
| gravar título e meta ANTES da troca | `dados/posicoes.md`, retrato "ANTES" de 29/09 (medido pela borda) e retrato "DEPOIS" de 02/10 |
| CTR sem com o que comparar fica ESCRITO | está escrito nos dois retratos, com as 30 impressões nomeadas |
| não declarar vitória nem derrota | nada declarado; o veredito segue de **08/10** |

**O QUE CEDEU O LUGAR FOI A MARCA, NÃO O NOME DA PÁGINA.** `Clube do Mosaico` são 16 caracteres de carimbo no fim
de um título que está na primeira página e não é clicado, numa ilha com **zero clique orgânico medido** — ninguém
a procura pelo nome. O nome continua um só nas cinco superfícies em que aparece (H1, cartão, degrau da trilha,
`og:title` e a primeira metade do `<title>`), que é a regra que a Aquametria pagou para esta ilha herdar em
11/09/2026. O caminho é o precedente da Robometria de 17/09, portado: a casca 1.19.0 monta o título **uma vez**, e
quem tem promessa a **declara** pelo filtro `cdm_promessa` — o mesmo contrato de camadas que a `description` tem
desde 28/09 e a etiqueta de robô desde 25/09.

**NENHUM NÚMERO É DIGITADO, e é isso que faz a promessa não envelhecer calada.** Os três da `qual-cola` saem de
`cdm_f2_cobertura()`, a **mesma** varredura de base × lugar × caquinho que escreve "o que a gente ainda não
responde" na tela — então a promessa da SERP e a confissão do fim da página não têm como discordar. Os da
`quantas-pastilhas` saem da mesma conta que monta a tabela das doze peças; os do `picassiete`, de
`cdm_tecnicas_contas()`.

**TRÊS TRAVAS, E DUAS SÃO SILENCIOSAS POR DESENHO:** promessa que estoura o teto de 65 devolve a marca; número que
não chegou — ou zero — recusa o molde **inteiro**; e a bancada reprova quem DECLARA promessa e serve título sem
dígito. As duas primeiras não falham, elas devolvem a marca e a página continua válida: por isso a bancada ganhou
o mundo `sem_banco=1`, em que a trava 2 dispara **na página** e não só na função pura. Bateria nova
`ferramentas/mutacoes-promessa-do-titulo.py`: **19 mutações, 19 reprovadas, 0 passaram.**

**E A BANCADA SERVIA UM TÍTULO QUE NENHUMA AFIRMAÇÃO MEDIA.** Até 02/10 o `render-para-teste.php` punha
`<title>Clube do Mosaico — teste</title>` em toda página — um rótulo fixo. O bloco que troca a marca por um número
mexe exatamente nessa etiqueta, e régua que não alcança o que o bloco muda é régua que nasce cega. Agora a bancada
monta o título pelo caminho do WordPress: partes, filtro `document_title_parts`, separador.

**O QUE NÃO FOI TOCADO, E A AUSÊNCIA É A DECISÃO:** o `<title>` do **Trencadís**. Este mesmo despacho, no de 23/09,
manda *"deixe uma página parada para a próxima leitura ter com o que comparar"*. Ele não declara promessa, e o
portão mede isso nas duas direções — promessa onde tem de haver, marca onde tem de ficar. Só a `description` dele
mudou, de 189 para 139, que era o que o item 4 do despacho de 28/09 cobrava.

**O QUE ESTE BLOCO NÃO PODE FECHAR, e não é por falta de fôlego:** a segunda metade da **Proposta 1** de 23/09 pede
que *"a leitura de 30/09 registre impressões e CTR desta linha"*. **A leitura semanal de 30/09 não aconteceu** — a
ronda técnica daquele dia rodou, a estratégica não —, e a Fundação não pode fazê-la: a conta `sentinela@` não tem
acesso a esta propriedade. Está em `dados/posicoes.md` com todas as letras e virou pedido em `dados/despachos.md`.

*(O texto original do bloco, para a próxima execução saber contra o que ele foi conferido: as três páginas eram
`/materiais/qual-cola-usar-no-mosaico/` (posição 7,8, 17 impressões), `/materiais/quantas-pastilhas-para-mosaico/`
(9,1, 9 impressões) e `/como-fazer/o-que-e-mosaico-picassiete/` (7,0, 3 impressões), com **zero clique nas três**;
consultas nomeadas `cola para mosaico` (10,0) e `picassiete` (6,0), e 28 das 30 impressões anonimizadas pela
Search Console.)*

- Pela 12.1, banda de 4 a 10 é **trabalho de CTR, não de conteúdo**: título que promete o número, meta que promete a faixa e a fonte.
- **NÃO REESCREVER O CONTEÚDO dessas três páginas.** Posição conquistada não se mexe: reescrever corpo de página que já rankeia é risco sem retorno.
- Gravar em `dados/posicoes.md` o título e a meta ANTES da troca, na mesma linha da série, para haver com o que comparar depois.
- A 12.1 manda comparar o CTR com a média das outras na mesma posição. Com 30 impressões **não há com o que comparar** — isso fica ESCRITO, não estimado.
- O veredito é de **08/10** (duas semanas de série), não de 30/09. Não declarar vitória nem derrota na leitura de 30/09.

#### ~~BLOCO B — `/author/mosaico_gestor/` indexada~~ — **CUMPRIDO em 25/09/2026 às 13h29Z, casca 1.13.0**

Já há despacho da Sentinela de 23/09 sobre isso. O que este parágrafo acrescenta é uma **lição trazida da Aquametria**, e ela muda o caminho técnico:

- **NÃO adicionar uma segunda meta robots.** O WordPress já imprime a meta pelo `wp_robots` (com aspas simples), e uma tag injetada em paralelo gera **meta duplicada** — o problema fica pior que o original e mais difícil de achar.
- O caminho é o **filtro** (`wp_robots`, ou o filtro do plugin de SEO), nunca uma tag em paralelo.
- Sair do sitemap também, não só `noindex`.
- Conferir no ar depois: a página tem de servir UMA meta robots, com `noindex`, e o `conferir-no-ar` tem de reprovar se aparecerem duas.

#### ~~BLOCO C — os dois motivos do Search Console~~ — **CUMPRIDO em 25/09/2026 às 13h4xZ**, em `dados/indexacao.md`. O pedido de acesso do `sentinela@` ao Search Console CONTINUA ABERTO e é o único item deste bloco que depende do Raphael

E-mail do Search Console de qua., 23/09/2026, 14h26 BRT, propriedade **clubedomosaico.com.br**, dois motivos novos:

1. "Página alternativa com tag canônica adequada"
2. "Página com redirecionamento"

**PRIMEIRO, O AVISO QUE EVITA TRABALHO INVENTADO: os dois motivos são, na esmagadora maioria dos casos, COMPORTAMENTO ESPERADO — não defeito.** Canônica apontando para a versão boa e redirecionamento que redireciona para o lugar certo são o Google fazendo o trabalho dele. A tarefa é **verificar e relatar**, não "consertar".

**SEGUNDO, O QUE ESTA NUVEM NÃO ALCANÇA:** a conta de serviço `sentinela@` **não tem acesso** a `sc-domain:clubedomosaico.com.br` — só a aquametria e a robometria (está em `dados/search-console-2026-09-23.md`). Então **não invente a lista de URLs do relatório** e não escreva "verificado" sobre URL que você não abriu. O que é possível fazer sem a Search Console, e é o que deve ser feito nesta passada:

- Varrer as **17 URLs do sitemap** mais `/author/mosaico_gestor/` e, para cada uma: ler o `<link rel="canonical">` servido e seguir a cadeia de redirecionamento (código HTTP, destino, número de saltos).
- Classificar cada URL em DUAS listas, em `dados/indexacao.md`:
  - **"esperado, nenhuma ação"** — canônica aponta para a própria URL ou para a página certa; redirect de URL antiga para a nova, ou de variação para a canônica.
  - **"defeito, com a correção proposta"** — canônica de página de conteúdo apontando para a home; paginação ou variação de filtro canonicalizada para o lugar errado; **URL que está no sitemap e redireciona** (o sitemap não deve listar URL que redireciona); redirect para a home em vez da página equivalente; cadeia com mais de um salto.
- **NÃO APLICAR CORREÇÃO NESTA PASSADA.** O que for defeito volta como PROPOSTA, URL por URL, com o valor atual e o valor proposto, para o Raphael autorizar item por item.
- **PEDIDO AO RAPHAEL, que é o que destrava de verdade:** dar acesso à conta de serviço `sentinela@` na propriedade `sc-domain:clubedomosaico.com.br` no Search Console (Configurações, Usuários e permissões, adicionar; leitura basta). Enquanto isso não existir, indexação e posição desta ilha só podem ser lidas no navegador dele, e a série de 30/09 vai ter a mesma nota de rodapé da de 23/09.

#### ~~BLOCO D — correção de cabeçalho, de passagem~~ — **CUMPRIDO em 24/09/2026 às 19h33Z**

`urls_publicadas` passou de 13 para **17**, contado no `wp-sitemap.xml` no ar: 12 em `wp-sitemap-posts-page-1.xml` e 5 em `wp-sitemap-posts-peca-1.xml`, listadas uma a uma no `REGISTRO.md`. `primeira_indexacao` continua `desconhecida`, como o bloco manda.

*(A contagem só foi possível porque o sitemap voltou a existir: às 19h20Z ele servia 404. Ver a abertura deste despacho.)*

#### O QUE NÃO FAZER NESTA ENTRADA

- Não criar bloco de malha antes do retrato de medição estar escrito.
- Não mexer em conteúdo de página que já rankeia.
- Não aplicar correção de canônica ou de redirect sem autorização item por item.
- Não escrever número de Search Console que esta nuvem não conseguiu ler.
- A 21.4 continua valendo, e o piso da rampa (40 URLs + 21 dias desde a primeira indexação) continua `abaixo`.

## FILA DE BLOCOS

**Leia a seção 14 do `ARQUIPELAGO.md` antes de montar a fila: tudo existe para indexar e chegar à primeira página.** A ordem abaixo já aplica a regra de intenção de compra (seção 9): fichas de material e peças antes de tutorial genérico.

### O QUE ESTÁ DESBLOQUEADO AGORA, em 14/09/2026 às 23h19Z — leia antes de escolher bloco

1. ~~**A SEGUNDA PÁGINA DE TÉCNICA: o trencadís.**~~ **ENTREGUE em 14/09/2026 às 23h19Z**, em `/como-fazer/o-que-e-trencadis/` (técnicas **1.1.0**, manifest na revisão 35). A pergunta que este item deixava em aberto — "duas grades ou uma?" — **não foi escolhida, foi medida**: o snippet calcula uma grade por caquinho e agrupa as idênticas, as duas do trencadís saem iguais nas 45 células, e a página serve uma tabela **dizendo na tela que comparou as 90 e por quê**. A causa está na régua da F2 e vale para as próximas: **o caquinho entra na decisão num lugar só**, a condição de superfície porosa, e os dois cacos são porosos. Está tudo na seção 4b do `ARVORE.md`, com a comparação dos seis caquinhos do vocabulário. **Com isso o eixo das técnicas está SEM PRÓXIMA PÁGINA** — as duas que o portão autoriza já nasceram, e a terceira depende do item 2 abaixo. **A semana da 21.4 está em 2 de 3 levas** (uma URL cada).
2. **AS TRÊS TÉCNICAS QUE SEGUEM EM ZERO** (direto, indireto, bizantino) **não são trabalho de texto, e sim de FONTE.** Cada uma tem o `motivo_sem_materiais` escrito dizendo por que não declara material. O bizantino é o de maior valor de indexação da ilha e o mais distante; o indireto tem uma faixa de banco descoberta com nome próprio: **a cola hidrossolúvel que o método exige não existe nos 7 itens do banco de colas.**
3. > **ENTREGUE EM 02/10/2026 às 19h51Z — O 4c DE `acabamento` ESTÁ NO AR, COM A MÃE E AS TRÊS FILHAS.**
   > Quatro URLs novas (a ilha vai de **17 para 21**), snippet `Clube do Mosaico Guia` **1.0.0**, manifest e
   > `/status` na **revisão 56**. Endereços: `/materiais/acabamento/` e, debaixo dela,
   > `selar-a-base-antes-de-fazer-mosaico`, `verniz-para-peca-de-mosaico` e
   > `impermeabilizar-peca-de-mosaico` — **a primeira árvore de três segmentos desta ilha**, porque é o
   > primeiro bloco em que a categoria nasce ANTES da filha. O número da seção 9 é a **cobertura
   > declarada** (das 15 superfícies do vocabulário, quantas a frase do fabricante alcança: 13 de 150 na
   > mãe) e o segundo é o **relógio**, que fecha em 2 dos 10 produtos e só neles. Bancadas novas:
   > `teste-guia.php` (106 afirmações) e `mutacoes-guia.py` (14 de 14). O detalhe inteiro está no
   > `REGISTRO.md` de 02/10 às 19h51Z.
   >
   > **A `alicate/cortador_de_azulejo` TAMBÉM está em `pode_nascer` e FICOU DE FORA de propósito:** a mãe
   > dela está em `espera_serp`, e filha sozinha pendurada em `/materiais/` é o cluster ralo que a 16.6
   > proíbe. **O que a destrava é medir a SERP de `alicate`** — busca, não coleta —, e com ela a segunda
   > categoria do Guia sai com a mesma leva de quatro. O mesmo vale para `pastilha` e `rejunte`.
   >
   > **MEDIDO EM 05/10/2026 ÀS 19h3xZ — AS DUAS FILHAS QUE FALTAM NO `rejunte` NÃO ESTÃO A UMA COLETA DE
   > SKU, E O BLOQUEIO TEM NOME NOVO: É ÍNDICE DE BUSCA, NÃO EGRESSO. NÃO REPITA A COLETA.**
   >
   > A frase de seis horas antes mandava a próxima execução coletar **2 itens de banco** para
   > `rejunte/acrilico` e **2** para `rejunte/epoxi`, dizendo *"não é mais procura de número — é coleta de
   > SKU"*. A metade sobre o número está certa. A outra metade supôs que coletar SKU de rejunte fosse como
   > coletar de `acabamento`, e **não é**: `acabamento` saiu de zero por busca porque Acrilex, Coral e
   > Suvinil publicam a declaração em página de produto, e nenhuma delas entra em fórmula de junta. O
   > rejunte entra, e a declaração de faixa de junta mora em **boletim técnico**.
   >
   > **O que foi medido nesta execução, e é a razão:**
   >
   > | porta | medida (três passadas) |
   > |---|---|
   > | `*.vteximg.com.br` e `*.vtexassets.com` (o espelho) | **ABERTAS** — 9 de 9 hosts conversaram |
   > | `www.quartzolit.weber` | **403**, e isto MUDOU: o registro de 30/09 dizia `connect_rejected` |
   > | `www.portokoll.com.br`, `rejuntamix.com.br`, `bautech`, `kerakoll`, `mapei`, `votomassa`, `eucatex` | `000` — falha de **DNS**, inclusive por WebFetch (`ENOTFOUND`) |
   > | `web.archive.org`, `r.jina.ai`, `docs.google.com` | `000` — as três escapatórias estão fechadas |
   > | `www.telhanorte.com.br`, `*.vtexcommercestable.com.br`, `*.myvtex.com` | `000` — **não há como NAVEGAR o espelho** |
   >
   > **A consequência prática, e ela é a regra que fica:** o espelho é **arquivo por nome conhecido**, nunca
   > catálogo. O inventário inteiro dele são **14 documentos**, listados em `dados/canal-de-espelho.md`
   > com a identidade lida na página 1 de cada um — e **nenhum é rejunte acrílico nem epóxi**. Quatro
   > consultas diferentes desta execução procuraram os dois nas duas famílias de CDN e deram zero. Então
   > *"o egresso não abre PDF de fabricante"* e *"eu não sei o nome do arquivo"* são **bloqueios
   > diferentes**, e quatro blocos desta ilha escreveram os dois com a mesma frase. O que destrava
   > `rejunte/acrilico` e `rejunte/epoxi` é uma das duas, e nenhuma é coleta: **(a)** o curinga
   > `*.quartzolit.weber` na lista de rede — com a ressalva nova de que o `www.` já responde **403**, então
   > o curinga pode entrar e o 403 ficar, porque 403 é decisão do fabricante e não da rede do Raphael; ou
   > **(b)** o nome do arquivo aparecer num host do espelho, que é sorte de índice e não trabalho.
   >
   > **O QUE ESTE BLOCO ENTREGOU NO LUGAR, e ele é o mesmo veio:** o espelho pagou a **primeira dívida de
   > `conferir_no_pdf` desta ilha**. Eram **46** fontes marcadas *"confira no PDF"*; o boletim do
   > `cimentcola externo quartzolit` (revisado em **maio de 2016**) foi aberto e lido página a página, e com
   > ele: a pendência `cimentcola-consumo-e-tempo-em-aberto` saiu de "falta número" para **número escrito**
   > (3,5 / 4,5 / 8 kg/m² por faixa de área, e tempo em aberto ≥20 min — mais os do **AC-III**, do boletim
   > do `cimentcola flexível`, que ficaram em `dados/constantes.json` porque **não existe registro de
   > AC-III no banco**); a embalagem ganhou o **saco plástico de 5 kg**, que o banco não tinha e que é o
   > único formato deste produto que não é formato de obra; e o `nao_indicado_para`, que estava **vazio**,
   > ganhou as três proibições da seção 3 do boletim.
   >
   > **E A DECISÃO QUE ESTE BLOCO TOMOU E NÃO ESCONDEU, porque ela é o achado:** a pendência
   > `cimentcola-substrato-declarado` **mudou de natureza e continua aberta**. O documento responde
   > inteira, na seção 4.1 — emboço, alvenaria, contrapiso, paredes de concreto, alvenarias de blocos e
   > gesso acartonado —, e **nada disso foi gravado**, de propósito. Gravar só essa metade faria a F2
   > recomendar esta argamassa em `cimento_concreto` e `alvenaria_tijolo` para quem respondeu **pastilha de
   > vidro** — e o MESMO boletim proíbe *"revestimentos especiais"*, que é o que pastilha de vidro é. As
   > cinco regras de elegibilidade decidem sobre BASE e AMBIENTE; a sexta lê a tessela por **um** campo
   > (`exige_superficie_porosa`). **Não existe campo para proibição que fala da PEÇA que se cola.**
   >
   > ~~**ENTÃO O PRÓXIMO BLOCO ESTÁ ESCOLHIDO E É A REGRA 7**, e ela não é linha, é bloco: proibição
   > declarada sobre a peça elimina o produto para as tesselas que a ilha classifica naquele grupo — lista
   > no esquema (molde de `superficies_porosas`), classificação **nossa** e a tela proibida de dizer que o
   > fabricante classificou (26.3), nas **duas** implementações (`validar-banco.py` e o snippet da F2 em
   > PHP), com matriz esperada e bateria.~~ **ENTREGUE EM 06/10/2026** — esquema na **v11**, F2 **1.8.0**,
   > Técnicas **1.4.0**, `grupos_de_tessela_proibidos` com 3 grupos, `matriz_esperada_da_proibicao_sobre_a_peca`
   > com 18 pares e 5 âncoras, e 20 mutações novas em `mutacoes-f2.py`.
   >
   > **MAS A SEGUNDA METADE DA FRASE ESTAVA ERRADA, E O ERRO ERA LEGÍVEL NO PRÓPRIO REPOSITÓRIO.** Ela
   > dizia *"fechada ela, o substrato entra e a cimentcola AC-II passa a ser recomendação primária em duas
   > bases"*. **O substrato NÃO entrou.** As três frases da seção 4.1 do boletim já estavam gravadas aqui
   > desde 05/10, e lê-las mostrou que a proibição de peça era **um de três** bloqueios:
   >
   > | bloqueio | estado | o que falta |
   > |---|---|---|
   > | proibição sobre a PEÇA | **fechado** | nada — é a regra 7 |
   > | o qualificador de **ambiente** vem colado no substrato (`em áreas internas`, `em paredes internas`) e o banco decide ambiente por PRODUTO | aberto | campo de par substrato×ambiente, ou uma regra 8 lida como a 7 lê o grupo |
   > | o substrato sem qualificador de ambiente tem qualificador de **CURA** (`paredes de concreto curado há 180 dias`; abaixo disso o boletim manda usar outro produto, nomeado) | aberto | a F2 servir `preparo` na resposta |
   >
   > Os dois abertos são caros **nesta** ilha: `alvenaria_tijolo` + `externo_abrigado` é muro de mosaico ao
   > ar livre, e `cimento_concreto` aqui não é parede de obra — é vaso e tampo que a artesã acabou de
   > fazer, muito abaixo dos 180 dias. A razão inteira está em `materiais-colas.json`, no campo
   > `substratos_que_o_documento_declara_e_que_NAO_foram_gravados.os_outros_dois_bloqueios_medidos_em_06_10_2026`.
   >
   > **E A REGRA 7 ACHOU UM DEFEITO QUE NÃO TINHA NADA A VER COM A ARGAMASSA.** O Tekbond Silicone
   > Acético Construção proíbe `espelhos` desde 10/09 e a F2 o servia **no topo** para quem respondeu
   > **caco de espelho** sobre cerâmica: a frase era lida como base e só como base. Pior — a **âncora
   > escrita à mão da regra 6**, de 13/09, declarava esse produto no topo de `vidro` + `caco de espelho`,
   > ou seja, a régua independente tinha o defeito escrito como **resultado esperado**. Portão
   > independente mede divergência entre as metades; nunca a lacuna que as duas têm.
   >
   > ~~**O PRÓXIMO BLOCO ESTÁ ESCOLHIDO E É O BARATO DOS DOIS QUE FICARAM: a F2 (e o Guia) passarem a
   > servir `preparo` na resposta.**~~ **ENTREGUE EM 06/10/2026 às 14h10Z** — esquema na **v12**
   > (`regras_do_campo_preparo`, três estados), F2 **1.9.0**, Guia **1.1.0**, casca **1.20.0**,
   > `mutacoes-preparo.py` (16 de 16, 12 só pelo portão novo, 0 falso positivo). **CINCO registros
   > ganharam `literal_do_fabricante` lido no dia** — Cascorez, PL500, AF1500 e os boletins do rejunte
   > piscinas e da cimentcola externo — e **oito** ficaram sem, com a causa classificada em
   > `host-recusa` (4, Tekbond e Quartzolit em 403 nas três passadas) e `nao-coletado` (4).
   >
   > **A FRASE ABAIXO ACERTOU O BLOCO E ERROU O TAMANHO DELE, e o que faltava não era trabalho: era
   > CONFERIR.** Ela dizia que eram "nove declarações de fabricante lidas, gravadas e descartadas em
   > silêncio" e que o bloco era a tela passar a ler o campo. A primeira metade estava certa. A
   > segunda supunha que as nove frases fossem do fabricante — e **quatro** delas puderam ser
   > conferidas contra o documento em 06/10, **as quatro perdendo informação dele**: uma fechou uma
   > lista que ele deixou aberta, uma apagou o motivo de uma instrução e uma linha com número, uma
   > apagou a condição que ele escreve dentro do preparo, e uma apagou **sete das oito** frases da
   > seção — entre elas uma que o registro IRMÃO carrega inteira. **Paráfrase servida entre aspas é a
   > instrução dele menos a parte que a gente deixou cair, com o nome dele embaixo.** Por isso o campo
   > tem três estados e a tela serve só o primeiro, e por isso o bloco custou o que custou.
   >
   > **E A DÍVIDA QUE ESTE BLOCO EXISTIA PARA PAGAR NÃO FOI PAGA — LEIA ISTO ANTES DE PROMETÊ-LA DE
   > NOVO.** A cura de 180 dias da cimentcola AC-II está **gravada** e **não está na tela**. Varredura
   > dos 45 estados de cola em 06/10, um render por estado: **zero** servem a frase. O produto é
   > **eliminado por silêncio** nas 45 células, porque `indicado_para` não nomeia nenhuma base do
   > vocabulário — e não nomeia porque **o substrato não foi gravado**. O bloco de preparo só alcança
   > quem a página **recomenda**. **Servir `preparo` era necessário e não suficiente: o terceiro
   > bloqueio é JUSANTE do segundo, não irmão dele.**
   >
   > A frase de 05/10 — *"ou a F2 passa a servir `preparo` na resposta, e a cura vira texto na tela"* —
   > acertou o mecanismo e errou a ordem, e a execução de 06/10 **a repetiu**: escreveu que a cura
   > estava na tela antes de varrer os 45 estados, e corrigiu depois de medir. `teste-f2.php` passou a
   > fixar o estado nos **dois** sentidos: hoje ele cobra **zero**, e no dia em que o substrato entrar
   > a afirmação cai — a queda é a **entrega**, não o defeito, e o comentário dela diz isso.
   >
   > **A ordem certa está medida:** primeiro o campo de par substrato × ambiente (ou a regra 8 lida
   > como a 7 lê o grupo), e a cura entra na tela **junto** com a recomendação, no mesmo bloco,
   > dizendo ao leitor que o vaso novo não serve.
   >
   > **O PRÓXIMO BLOCO TEM DOIS CANDIDATOS MEDIDOS, e o barato é o (a):**
   >
   > ~~**(a) `propriedades.sobra_declarada_pct` na F1, a partir dos 10% da AF1500.**~~ **ENTREGUE EM
   > 06/10/2026 às 17h45Z** — esquema **v13** (`regras_do_campo_sobra_declarada`), **F1 1.6.0**,
   > `mutacoes-sobra.py` (13 mutações de forma, 13 só pelo portão novo, + 5 de tela, 0 falso positivo),
   > `teste-f1.php` de 210 para **228** afirmações.
   >
   > **E AS DUAS FRASES DESTE ITEM ESTAVAM FALSAS — as duas medidas, não supostas, e leia isto antes de
   > escrever o próximo item desta fila.**
   >
   > **(1) O CAMPO NÃO SERIA NOVO: ELE JÁ EXISTIA.** `propriedades.sobra_recomendada_pct` carrega os
   > 10% no `pastilhart-af1500` desde **30/09/2026**, commit **`66f99ef`**, com valor, unidade,
   > `fonte_id` e `declarado_como`. O item acima, o `bloco_atual` de 14h10Z e **dois campos de prosa do
   > próprio registro** diziam que o número "não foi gravado como propriedade de propósito" e que
   > `sobra_declarada_pct` seria campo novo. Quem obedecesse ao pé da letra teria gravado a **mesma
   > declaração duas vezes**, uma delas vazia — e a tela que lesse a vazia publicaria **ausência sobre
   > um dado que o banco tem**. Por isso o primeiro entregável do bloco não foi tela, foi **nome**: o
   > esquema v13 escreve que o nome é UM e o validador reprova `sobra_declarada_pct`, `sobra_pct` e
   > `sobra_sugerida_pct` como chave de propriedade.
   >
   > **(2) A F1 NÃO SUGERE 15%, SUGERE 10%.** Medido no `selected` do seletor servido:
   > `<option value="10" selected>10% de sobra (o comum)`. O 15 era o **parâmetro de teste da ronda de
   > 05/10** (`&sobra=15` na URL do exemplo dela), lido como padrão por quem leu o relatório — e
   > copiado para **três** lugares deste repositório. Então não havia divergência a resolver: havia
   > **coincidência a explicar**, e isso é mais difícil, porque dois números iguais parecem um só. A
   > tela diz que são dois: o nosso 10% é pelo **lote de cor**, o dele é por **corte e ajuste**.
   >
   > **E a terceira correção, que o item também errava em uma palavra:** quem declara os 10% **não é
   > fabricante**. É a Pastilhart, que **importa e distribui** a marca, em fonte de **nível 5** — acima
   > do teto 3 da escada. A tela cita, atribui pelo nome, escreve a ressalva do nível e **não** deixa o
   > número virar recomendação. A palavra da atribuição sai do campo `declarada_por` do banco, nunca do
   > código: é a **26.3 com um número dentro**.
   >
   > **O que o bloco achou de carona, e é o gêmeo do defeito que a F2 pagou às 14h10Z:** a camada de
   > prova DESTA página publicava *"Nenhum documento de fabricante foi aberto linha a linha daqui"*, e
   > em 05/10 o boletim do Rejunte Piscinas Quartzolit foi aberto e lido página a página — e ele está
   > em `materiais-rejuntes.json`, **um dos dois bancos que esta página lê**. Virou conta derivada
   > (2 de 53 documentos), servida só pela via viva.
   >
   > ~~**(b) O campo de par substrato × ambiente**, medido em `materiais-colas.json /
   > quartzolit-cimentcola-externo-acii / fontes / bt-cimentcola-externo-2016-05 /
   > substratos_que_o_documento_declara_e_que_NAO_foram_gravados`.~~ **ENTREGUE EM 06/10/2026 às
   > 20h42Z** — esquema **v14** (a **REGRA 8**, `ambiente_que_qualifica_a_base` no mapa de termos,
   > `regras_do_par_substrato_ambiente` e `matriz_esperada_do_par_substrato_ambiente` com cinco âncoras),
   > **F2 1.10.0** com o quarto balde da resposta da cola
   > (`eliminados_por_ambiente_do_substrato`), `ferramentas/mutacoes-par.py` (17 mutações de forma, 13 só
   > pelo portão novo, + 5 de tela, 4 falsos positivos) e `teste-f2.php` de 145 para 149 afirmações.
   > **DEZ das 45 células foram reescritas** e a quinta âncora da matriz da peça **mudou de lado**.
   >
   > **E O CAMPO QUE NOMEAVA O ITEM MUDOU DE NOME, porque o nome ficou falso:** com o substrato gravado,
   > `substratos_que_o_documento_declara_e_que_NAO_foram_gravados` passou a afirmar o contrário do que o
   > arquivo faz. Ele agora é `substratos_que_o_documento_declara`, com o nome velho escrito dentro e a
   > razão ao lado — renomeado, não apagado. Quem procurar o nome velho neste arquivo está lendo
   > história.
   >
   > **O TERCEIRO BLOQUEIO CAIU DE CARONA E SEM CAMPO NOVO, e era isso que `jusante` queria dizer:** a
   > cura de 180 dias entrou na tela JUNTO com a recomendação, pela citação da declaração que fez o
   > produto entrar (`Paredes de concreto curado há 180 dias`, que é literalmente a declaração) e pelo
   > bloco de `preparo`, que serve a frase do documento inteira com o produto que o fabricante manda usar
   > abaixo disso. Os dois só alcançam produto RECOMENDADO, e era por isso que ele era jusante do segundo
   > e não irmão dele. Medido com `caco_azulejo`, o único caquinho fora dos dois grupos que esta argamassa
   > proíbe: a cura sai nas CINCO células que a indicam e NÃO sai na célula que a regra 8 tira.
   >
   > **A cura NÃO virou regra de elegibilidade, e isso é decisão escrita:** ela não tem valor em
   > vocabulário nenhum e a F2 não pergunta a idade da peça. Virar regra exige pergunta nova na
   > ferramenta — decisão de interface e bloco próprio.
   >
   > **ENTREGUE EM 07/10/2026 — A REGRA 3 GANHOU BALDE PRÓPRIO, 29 ENTRADAS EM 24 DAS 45 CÉLULAS, E
   > SEM UM CAMPO NOVO NO BANCO.** Esquema **v15** (`3_ambiente_declarado_DELIMITA` virou dicionário
   > com balde, ordem e as travas; nasceu `regras_do_balde_do_ambiente_do_produto` com os três
   > produtos que delimitam ambiente e **cinco âncoras** ponta a ponta), **F2 1.11.0** com o quinto
   > balde da resposta da cola (`eliminados_por_ambiente_do_produto`),
   > `ferramentas/mutacoes-ambiente-do-produto.py` (16 de forma, **12 só pelo portão novo**, + 6 de
   > tela, 5 falsos positivos) e `teste-f2.php` de 149 para **160** afirmações. **24 das 45 células
   > reescritas à mão** antes de o validador rodar uma vez, e as 24 bateram com a recomputação **sem
   > uma divergência**.
   >
   > **A ELEGIBILIDADE NÃO MUDOU EM NENHUMA DAS 45**, e é isso que explica os 27 dias: `recomendados_topo`,
   > `elegiveis_abaixo_do_topo`, `mencionados_com_ressalva` e `eliminados_por_proibicao` são **idênticos**
   > antes e depois. Trocar de balde não muda número nenhum, e **toda** régua desta ilha mediu
   > CONCORDÂNCIA entre o banco e a página — as duas concordavam dizendo a mesma coisa errada.
   > **Portão que compara listas de elegíveis nunca pegaria isto; só portão que compara FRASES pega.**
   >
   > **29 SÃO ENTRADAS, 24 SÃO CÉLULAS, e os dois números estão no esquema em campos separados:** as 4
   > do Cascorez e a 1 da cimentcola caem **dentro** das 24 do PL500. O registro de 06/10 escreveu "29
   > células"; a linha `por_que_29_e_nao_24` existe para a próxima execução não procurar cinco células
   > que nunca existiram.
   >
   > **TRÊS COISAS QUE A BATERIA NOVA ACHOU NAS RÉGUAS DESTE PRÓPRIO BLOCO, as três antes do commit:**
   > a **m01** passou porque a trava do bloco ausente ficou sem ninguém do outro lado (ela foi escrita
   > onde `materiais` ainda não existe); a **m14** passou e **não era defeito** — termo de ambiente que
   > registro nenhum cita não delimita nada —, então virou a **fp5**, porque mutação que passa com razão
   > troca de lado em vez de ser consertada; e a **t05 passou com a bancada VERDE**, trocando a frase do
   > balde da regra 3 pela da regra 8 palavra por palavra, que é **exatamente o que este item proibiu**.
   > A seção 10 media PRESENÇA (nome, literal, ausência da palavra do silêncio) e os três continuam ali
   > depois da fusão. Virou afirmação nas duas direções. **Régua que mede presença não mede troca de
   > frase.**
   >
   > **DOIS CONSUMIDORES PERDIAM OS DOIS BALDES, e o da regra 8 já perdia desde 06/10:** `cobertura.py`
   > e `clubedomosaico-tecnicas.php` não carregavam `eliminados_por_ambiente_do_substrato` — em **24 dos
   > 270** estados do censo a cimentcola caía nele e **desaparecia de toda causa**. Os dois baldes
   > entraram nos dois, `causa_da_cola()` ganhou as duas frases e `teste-tecnicas.php` passou a contar os
   > dois. **ZERO `por_que` mudou nos 270**: a frase do censo não mentia, estava **incompleta**.
   >
   > **E A ESPECIFICAÇÃO TAMBÉM NOMEAVA A CAUSA ERRADA:** a linha de MDF molhado/externo da seção 1.3 de
   > `dados/especificacao-calculadoras.md` dizia *"a ilha não transforma silêncio em recomendação"* sobre
   > um produto que escreve `ambientes internos`. Acertada, com nota datada. Nenhum portão lê essa prosa —
   > é relatório, e **relatório velho também mente**.
   >
   > ~~**O PRÓXIMO BLOCO ESTÁ ESCOLHIDO E É O MESMO DEFEITO UM ANDAR ABAIXO, NO REJUNTE — COM O NÚMERO
   > MEDIDO EM 07/10/2026, VARRENDO OS 60 ESTADOS: o balde `eliminados_por_ambiente` do rejunte carrega
   > DUAS causas sob UMA frase só, *"Fora porque o fabricante não declara este lugar"*.**~~
   > **ENTREGUE EM 07/10/2026 às 14h16Z** — esquema **v16**, **F2 1.12.0**, **F1 1.7.0**, manifest e
   > `/status` na **revisão 66**. Balde `eliminados_por_ambiente_do_produto` com frase própria citando o
   > literal, e o da regra 2 **RENOMEADO** para `eliminados_por_ambiente_critico`, porque com dois baldes de
   > ambiente o nome velho descrevia os dois e distinguia nenhum. Cinco âncoras à mão,
   > `mutacoes-ambiente-do-produto-do-rejunte.py` (**21 de forma, 15 só pelo portão novo, + 7 de tela, 5
   > falsos positivos**) e `teste-f2.php` de 149 para **162** afirmações. Detalhe inteiro no `REGISTRO.md`
   > de hoje às 14h16Z.
   >
   > **A FRASE ABAIXO ACERTOU O BLOCO E ERROU O TAMANHO: ERAM DUAS TELAS, NÃO UMA.** Ela dizia
   > *"o molde está construído três vezes (regras 7, 8 e 3)"* e *"sai inteiro numa execução só"* — as duas
   > metades certas. O que ela não disse é que a célula do rejunte é lida pela **F2 e pela F1**, e que as
   > duas serviam a frase errada com palavras diferentes: a F1 dizia *"o que ele não declara é peça ao ar
   > livre"* sobre um produto que escreve `áreas internas e externas`. **Conserto que chegasse a uma só
   > trocaria uma tela mentindo por duas telas discordando** — e nenhuma régua acusaria, porque as duas
   > leem a mesma célula. Quem escrever o próximo item desta fila sobre tela: **conte as telas antes de
   > contar o tamanho.**
   >
   > **E A MATRIZ NÃO ERA A RÉGUA DESTA REGRA, com o número:** das **nove** células da
   > `matriz_esperada_do_rejunte` a regra 3 toca **duas**. A grade dela foi escolhida pelas bordas de
   > **junta** — 1, 2, 4, 5, 10 e 11 mm —, e grade de borda de junta não cobre regra de ambiente. Quatro
   > das cinco âncoras pisam em estados que ela não visita. **Grade escolhida por um eixo não mede regra do
   > outro, e fingir que mede é o defeito de medição que esta ilha paga desde a regra 6.**
   >
   > | causa | entradas | estados | produtos | a frase está |
   > |---|---|---|---|---|
   > | **regra 3** (delimitação de ambiente) | **8** | 8 | `quartzolit-rejunte-acrilico`, que escreve `áreas internas e externas` | **ERRADA** — é a mesma mentira que a cola servia |
   > | **regra 2 do rejunte** (ambiente crítico exige declaração explícita) | **59** | 28 | epóxi, piscinas, cerâmicas, porcelanatos-e-cerâmicas | certa |
   >
   > **E 7 dos 60 estados carregam as DUAS ao mesmo tempo**, no mesmo parágrafo, sem o leitor poder saber
   > qual frase vale para qual produto. É **menor que o da cola** (8 contra 29) e o molde está construído
   > **três** vezes (regras 7, 8 e 3): balde próprio, frase própria que cita o literal de
   > `ambientes_declarados`, a ordem escrita, âncoras à mão e bateria com as duas direções e trava de falso
   > positivo. **Sai inteiro numa execução só.**
   >
   > **ESTADO EM 07/10/2026 16h5xZ — ESTE ITEM SAIU PELA METADE E A OUTRA METADE ESTÁ MORTA: a
   > `alicate/torques` passou o portão (sem nenhum SKU novo) e o `martelinho` NÃO É COLETÁVEL —
   > Cortag e Vonder não o fabricam, medido e fechado. A mãe não foi publicada, pela 16.5, e a
   > terceira filha virou PERGUNTA. A prestação de contas inteira e o bloco novo estão no fim
   > deste item.**
   >
   > ~~**O PRÓXIMO BLOCO ESTÁ ESCOLHIDO, E ELE É O PRIMEIRO DE CRESCIMENTO DEPOIS DE QUATRO DE PORTÃO: A
   > SEGUNDA CATEGORIA DO GUIA, PELO `alicate` — COLETA DE 5 ITENS DE BANCO, COM O QUADRO INTEIRO MEDIDO
   > EM 07/10/2026 ÀS 14h2xZ.**~~
   >
   > **E A PRIMEIRA COISA A DIZER É QUE DUAS FRASES DESTA FILA ESTAVAM ERRADAS PELO MESMO MOTIVO — a 16.5,
   > que ninguém tinha contado.** O item 3, de 02/10, diz que a `alicate/cortador_de_azulejo` ficou de fora
   > porque a mãe estava em `espera_serp` e que *"o que a destrava é medir a SERP de `alicate` — busca,
   > não coleta"*. E o texto de 05/10 às 13h2xZ diz que *"o que segura a segunda categoria do Guia agora
   > são as outras duas filhas"* do `rejunte`. **A segunda metade da primeira frase é falsa: medir a SERP
   > não destrava nada.** A **16.5** exige **3 filhas com dado real** para a página de nível 2 nascer, e
   > `alicate` tem **1**. SERP medida numa categoria de uma filha dá uma categoria que não pode ser
   > publicada. **A primeira execução a contar as filhas de todas as categorias foi esta, e o quadro é
   > este:**
   >
   > | categoria | filhas que passam | faltam p/ a 16.5 | itens de banco a coletar | depende de boletim em PDF? |
   > |---|---|---|---|---|
   > | `acabamento` | **3** de 3 | — | já alcançada (02/10) | não |
   > | `rejunte` | 1 de 4 | 2 | **4** — o mais barato na conta | **SIM, e está bloqueado** |
   > | `alicate` | 1 de 4 | 2 | **5** (torques 2, martelinho 3) | **não** |
   > | `pastilha` | 1 de 6 | 2 | 6 | não |
   > | `cola` | 0 de 7 | 3 | 6 | não |
   > | `apoio` | 0 de 6 | 3 | 9 | não |
   > | `base` | 0 de 5 | 3 | 9 | não |
   >
   > *(Contado de `resumo.por_categoria_do_guia` em `dados/filhas-do-guia.json`, campo
   > `caminho_mais_barato_para_as_3_filhas`, que o `filhas-do-guia.py` já escrevia e que nenhuma execução
   > tinha lido inteiro.)*
   >
   > **O MAIS BARATO NA CONTA NÃO É O MAIS BARATO NA REALIDADE, e é por isso que o bloco é o `alicate`.**
   > O `rejunte` pede 4 itens contra 5 do `alicate` — e os 4 dele são justamente `rejunte/acrilico` e
   > `rejunte/epoxi`, cujo dado que falta é **faixa de junta**, que mora em **boletim técnico**. A medição
   > de 05/10 às 19h3xZ fechou essa porta com nome: o espelho da Telha Norte é **arquivo por nome
   > conhecido, nunca catálogo**, o inventário inteiro dele são 14 documentos e **nenhum é rejunte
   > acrílico nem epóxi**; os sete hosts de fabricante dão `000` por DNS e o `quartzolit.weber` dá 403.
   > **Aquela execução escreveu, com todas as letras: NÃO REPITA A COLETA.** Os 5 itens do `alicate` são
   > **ferramenta**, não química: o dado real de um alicate é medida, material e mecanismo, que página de
   > fabricante e ficha de marketplace publicam — nenhum deles precisa de PDF. **Contagem de itens não é
   > custo; custo é de onde o dado vem.**
   >
   > **O QUE O BLOCO FAZ, na ordem:** (1) coleta **2** itens de `alicate/torques` e **3** de
   > `alicate/martelinho`, pela escada da 25.1 e pelo método de uma passada só da `shopee-affiliate`;
   > (2) roda `filhas-do-guia.py` e confere que `alicate` passou a **3 filhas** — se não passou, para aí e
   > escreve quanto faltou, porque publicar categoria com 2 filhas é o que a 16.5 proíbe; (3) mede as
   > **duas** consultas de SERP que estão em `NAO_MEDIDA` em `dados/serp-das-filhas.json`
   > (*cortador de azulejo manual para mosaico* e *torques cortador de azulejo para mosaico Vonder
   > Cortag*) mais a do `martelinho`, que ainda não existe no arquivo; (4) publica a mãe e as 3 filhas de
   > maior intenção de compra, pela ordem de leva da **16.6** — **4 URLs, e a ilha vai de 21 para 25.**
   >
   > **A MÃE JÁ ESTÁ PRONTA E ISSO NÃO É POUCO:** `alicate` está em `passa` e a consulta dela foi medida
   > **ABERTA** (*qual alicate usar para cortar pastilha de mosaico artesanal*), que é o alvo da 14.9.
   > Quem fizer o bloco não precisa medir a mãe outra vez.
   >
   > **POR QUE CRESCIMENTO E NÃO MAIS UM PORTÃO:** esta ilha tem **21 URLs** e o piso da seção 21 são **40
   > páginas e 21 dias**. As quatro últimas execuções foram todas de portão e de frase — todas certas, e
   > nenhuma acrescentou uma URL. A ilha está em foco porque é a que tem **tráfego** (30 impressões em 7
   > dias, três páginas na primeira página do Google), e malha é o que converte tráfego em mais tráfego. O
   > eixo das técnicas segue **sem próxima página**, e as três que faltam dependem de FONTE.
   >
   > **E UMA LINHA QUE O PRÓXIMO BLOCO CARREGA DE CARONA, medida em 07/10 e pequena de propósito:** a
   > trava do literal ilegível em `ambientes_declarados` — que a `m17` da bateria do rejunte fez nascer,
   > porque literal fora do mapa deixa `ambientes_delimitados` vazio e **desliga a regra 3 em silêncio** —
   > existe **só para o rejunte**: ela mora dentro do `if rejuntes` do `validar-banco.py`. A cola tem
   > **três** produtos com `ambientes_declarados` e **os três literais traduzem hoje**, então o buraco é
   > **latente, não ativo**. É uma linha de código e uma mutação, não um bloco — e não vale abrir execução
   > só para ela.
   >
   > ---
   >
   > **ESTADO DESTE ITEM EM 07/10/2026 ÀS 16h5xZ — A PRIMEIRA METADE SAIU E CUSTOU MUITO MENOS DO QUE
   > ESTAVA ESCRITO; A SEGUNDA NÃO SAI POR ESTE CAMINHO, E ISSO ESTÁ MEDIDO, NÃO SUPOSTO.**
   >
   > **`alicate/torques` PASSOU O PORTÃO, E NÃO FOI PRECISO UM ÚNICO SKU NOVO.** O item mandava coletar
   > **2** itens de `torques` e dizia que o custo era contagem de item. Era outra coisa: os 3 registros
   > de `torques` já existiam desde 25/09, e o que faltava era **lastro** — 1 dos 3 sustentava
   > recomendação. Os dois que faltavam ganharam `tamanho_polegadas` de **nível 3** (8" no
   > `corte-reto`, 7,5" no `corte-curvo`) e o recorte passou a ter 3 de 3 com lastro e uma propriedade
   > declarada pelos três. `alicate` foi de **1 de 4** para **2 de 4** tipos.
   >
   > **A LIÇÃO É SOBRE O QUE SE PEDE À BUSCA, e ela vale para toda categoria de FERRAMENTA deste
   > banco.** `cortag.com` continua `EGRESS_BLOCKED` (remedido hoje por `curl`, que dá 000, e por
   > WebFetch, que dá `EGRESS_BLOCKED` — a parede é a mesma para os dois). O que mudou não foi a porta,
   > foi **o que foi pedido pela fresta**: até hoje toda passada pedia a **DESCRIÇÃO** do produto, e a
   > busca **mistura a prosa dos três torqueses irmãos** — foi isso que derrubou as passadas de 25/09 e
   > está escrito em `corte.observacao` daqueles registros. A **TABELA DE ESPECIFICAÇÃO** é outra coisa:
   > ela é por SKU e **se autoconfere**, porque cada EAN fecha com a própria referência (60857 →
   > 7897451468571, 60858 → 7897451468588, 61341 → 7897451413410). Três leituras consistentes: duas
   > passadas no domínio escritas de formas diferentes e uma corroboração independente de canal de
   > varejo (nível 6) que escreve as **mesmas** duas medidas sem ter sido perguntada por elas juntas.
   > **Quando o egresso fecha a página do fabricante, a tabela ainda passa; a prosa, não.**
   >
   > **E ELA FECHOU DE CARONA A PENDÊNCIA MAIS IMPORTANTE DESTE BANCO, QUE ERA LOAD-BEARING PARA O
   > PRÓPRIO PORTÃO QUE ESTE BLOCO ABRIU.** A pendência `torques-curvo-e-roldanas-podem-ser-o-mesmo`
   > estava **ABERTA** desde 25/09 e perguntava se os dois registros eram duas entradas de catálogo do
   > mesmo produto. **São dois**, separados por três campos independentes: referência, EAN e tamanho
   > (7,5" contra 8"). Isso não é detalhe de arquivo: **se fossem o mesmo, o registro do curvo viraria
   > `descartado` e `alicate/torques` cairia para 2 itens — abaixo do mínimo de 3 —, e o portão que
   > este bloco abriu estaria aberto sobre um registro duplicado.** Fechar a pendência antes de contar
   > os três é o que separa portão medido de portão que deu sorte. E a suspeita se **explicou** em vez
   > de só cair: a frase de 5 mm é igual nos dois porque é texto de **linha**, que é exatamente a razão
   > pela qual ela não podia ser gravada em nenhum dos dois.
   >
   > **A SEGUNDA METADE — `martelinho` — NÃO É COLETA DIFÍCIL: É COLETA IMPOSSÍVEL NESTE CANAL, E O
   > ARGUMENTO DO ITEM ERA O ERRADO.** O item dizia que os 5 itens eram baratos porque *"o dado real de
   > um alicate é medida, material e mecanismo, que página de fabricante e ficha de marketplace
   > publicam — nenhum deles precisa de PDF"*. **O argumento acerta o tipo do dado e erra a existência
   > da página.** Os dois fabricantes deste banco foram varridos por busca restrita ao domínio:
   > **Cortag** não faz martelinho de mosaico nem pinça — faz `Martelo de Borracha` (declarado para
   > porcelanato, cerâmica e pedra natural, e é martelo de **assentar**, não de cortar) e `Martelo Tipo
   > Unha` (carpintaria); **Vonder** não faz nenhum dos dois, e o único resultado dela com a palavra é
   > **armadilha**: `Pino rebatedor para martelinho de ouro`, que é funilaria de automóvel. **A causa
   > não é de coleta:** o martelinho de mosaico é a martellina com o tagliolo, ferramenta artesanal de
   > mosaiquista, e no Brasil ele circula por marketplace e ateliê — **nível 6**, que sustenta preço,
   > embalagem, peso e imagem e **nunca** campo técnico. Não é que a página não foi achada: é que a
   > declaração de fabricante que o portão exige **não é publicada por ninguém nesse mercado**. Está
   > gravado em `pendencias_desta_categoria` com o nome `martelinho-e-pinca-nao-tem-fabricante-neste-canal`.
   > **Não busque outra vez em Cortag e Vonder.** O que mudaria isto é **fabricante novo no banco**.
   >
   > **ENTÃO A MÃE NÃO FOI PUBLICADA, E ISSO É O ITEM SENDO OBEDECIDO, NÃO ABANDONADO.** Ele manda, com
   > todas as letras: *"confere que `alicate` passou a 3 filhas — se não passou, para aí e escreve
   > quanto faltou, porque publicar categoria com 2 filhas é o que a 16.5 proíbe"*. Faltou **uma**, e o
   > caminho dela não é mais coleta.
   >
   > **AS DUAS CONSULTAS DE SERP EM `NAO_MEDIDA` FORAM MEDIDAS E CONTINUAM `NAO_MEDIDA` — mas a causa
   > mudou de dono, e agora é LIMITE DO CANAL em vez de recado para quem escreve consulta.** Duas
   > passadas novas em `alicate/cortador_de_azulejo`: uma sem marca, pedindo o milímetro, e uma ancorada
   > de propósito em **`caquinho`** e **`mosaico artesanal`**, duas expressões que só existem no Brasil.
   > **As duas desviaram de país** — Truper e Sears do México, El Corte Inglés e patente do OEPM da
   > Espanha. A segunda é o **controle do experimento**: se âncora brasileira resolvesse, ela tinha de
   > medir, porque carrega duas. Entrou no arquivo como **`limite_4_nome_de_recorte_bilingue`**: consulta
   > cujo **núcleo** cabe inteiro em espanhol desvia por mais brasileira que seja a moldura, e `cortador
   > de azulejo` e `pastilha` cabem. **A prova pelo outro lado está no mesmo arquivo:** a consulta da
   > mãe, `qual alicate usar para cortar pastilha de mosaico artesanal`, mediu **ABERTA de primeira** em
   > 05/10 — porque `alicate` não é palavra espanhola. **Regra prática: para medir corte nesta ilha,
   > ancore em `alicate`, nunca em `cortador de azulejo`.** E a consequência que custa: o recorte
   > `alicate/cortador_de_azulejo` passa o portão de **dado** (3 itens, 4 números) e segue **sem SERP
   > medida** — ele não é mensurável por este canal com o próprio nome. **Três passadas bastam; não
   > repita este recorte aqui.**
   >
   > **E UMA BANCADA QUE ESTAVA VERMELHA NO `main` HÁ DOIS DIAS, ACHADA DE PASSAGEM E CONSERTADA.**
   > `filhas-do-guia.py --autoteste` fechava **REPROVADO, 2 falhas de 27**, e uma delas era o caso que
   > exige que o portão **APROVE a tabela certa** — régua que não aprova o certo é régua que vai
   > reprovar trabalho bom. **Causa única:** o fixture da bancada é escrito **à mão de propósito**
   > (para não chamar a função que ele mede) e carregava `rejunte: 0 de 4`, defasado desde **05/10**,
   > quando a faixa de junta do rejunte piscinas chegou pelo boletim. A segunda falha era o mesmo
   > fixture, montado pelo caso do slug fora da ponte. **O comentário do próprio arquivo previu isto**
   > — *"quem mudar o banco e vir este caso falhar não tem defeito para procurar: tem dois números para
   > reescrever"* — e ninguém viu porque **`filhas-do-guia.py --autoteste` não está na lista de
   > bancadas que a ronda diária roda**, e a tabela do `ARVORE.md`, que tem a mesma informação, tem
   > quem a confira (`--conferir`) e foi corrigida no dia. **A cópia à mão não tinha.** Hoje:
   > **APROVADO, 27 de 27.** Fica a pergunta para a ronda: esta bancada precisa entrar na lista dela.
   >
   > ---
   >
   > ~~**O PRÓXIMO BLOCO ESTÁ ESCOLHIDO E É A TERCEIRA FILHA — E ELA NÃO É UM TIPO, É UMA PERGUNTA. A
   > AUTORIZAÇÃO ESTÁ ESCRITA NO PRÓPRIO PORTÃO, E NENHUMA EXECUÇÃO TINHA LIDO ESSA LINHA.**~~
   > **ENTREGUE EM 07/10/2026 às 19h5xZ NA METADE QUE ERA RÉGUA — a pergunta entrou no portão e é
   > medida pela mesma régua; a metade que prometia a MÃE e 4 URLs estava errada na conta da 16.5, e
   > a prestação de contas inteira está logo abaixo.**
   >
   > `filhas-do-guia.py`, no campo `o_que_este_arquivo_mede_e_o_que_ele_NAO_alcanca`, diz textualmente:
   > *"Filha de nível 3 também pode ter forma de PERGUNTA em vez de forma de tipo, e as duas que esta
   > ilha já publicou são assim: a F2 e a F1. Uma pergunta atravessa tipos e pode reunir 3 itens onde
   > nenhum tipo sozinho reúne. Portanto este arquivo é um PISO do que pode nascer hoje, nunca um teto —
   > e um `nao_passa` aqui não proíbe a pergunta, proíbe o tipo."* **As duas filhas vivas desta ilha são
   > perguntas. A fila inteira de `alicate` foi escrita contando tipos.**
   >
   > **O NÚMERO DA PERGUNTA JÁ ESTÁ NO BANCO E ELE ATRAVESSA OS DOIS TIPOS:**
   > `espessura_maxima_de_corte_mm` é declarada com fonte de nível ≤ 3 por **4 itens** — o
   > `cortag-torques-mosaico-roldanas` (5 mm, e é o único do banco cuja declaração nomeia **vidro**) e
   > os três cortadores Vonder (10 mm, que **não nomeiam vidro em lugar nenhum**). Quatro é maior que
   > três, então a pergunta passa a régua, e ela é a **única** propriedade deste banco que atravessa
   > tipo — conferido: `tamanho_polegadas` tem 3 e são só torques; `dimensoes_mm`,
   > `comprimento_maximo_de_corte_mm` e `diametro_do_rodel_mm` têm 3 e são só cortadores.
   >
   > **E A SERP DIZ QUE ESSA É EXATAMENTE A PÁGINA QUE FALTA NO NICHO, nas duas medições que existem:**
   > a da mãe (**ABERTA**, faixa **100–1.000/mês**) registra que *"NENHUM dos dez compara as quatro
   > ferramentas que o próprio nicho nomeia"* e que o número que a SERP não publica é
   > *"`espessura_maxima_de_corte_mm` por TIPO de alicate"*; e a de `alicate/torques` registra que a
   > SERP publica a regra **qualitativa** (roldana para vidro, reta para cerâmica) e que **nenhum dos
   > dez publica o limite em mm**. É o mesmo buraco medido por dois lados, e é o pedido da linha 92 do
   > `corpus-buscas.md` que ninguém publicou.
   >
   > **O ACHADO JÁ ESTÁ PAGO E A PÁGINA EXISTE PARA SERVIR ELE:** o teto de 5 mm do único torques que
   > declara vidro cruza com `materiais-pastilhas.json` e **3 das 13 pastilhas do banco não cabem** —
   > `st5102` (6 mm), `af1500` (8 mm) e `ic02` (8 mm). Isso é **faixa descoberta** no sentido da 14.3,
   > para a tela **dizer** em vez de calar, e hoje está escrito só no banco. A outra metade vale para as
   > duas páginas de técnica no ar: a frase do torques nomeia **pastilha** de vidro e de cerâmica e
   > **não** nomeia caco de louça (picassiete) nem caco de azulejo (trencadís) — estado
   > `nao_declarado`, que não é recomendar nem proibir, e a tela é **proibida de dizer que o fabricante
   > classificou** (26.3).
   >
   > **O QUE O BLOCO FAZ, na ordem:** (1) escreve a pergunta e conta os 3 itens dela **chamando** a
   > régua de `filhas-do-guia.py` em vez de reescrevê-la, como o próprio arquivo manda; (2) mede a SERP
   > da consulta da pergunta **ancorada em `alicate`**, nunca em `cortador de azulejo` (limite 4); (3)
   > publica a mãe `/materiais/alicates-e-corte/` e as **3** filhas pela ordem de leva da 16.6 — **4
   > URLs, e a ilha vai de 21 para 25**; (4) a tela serve a faixa descoberta das 3 pastilhas que não
   > cabem no teto de 5 mm e o estado `nao_declarado` dos cacos, com a atribuição vindo do banco.
   >
   > **E O QUE ELE NÃO DEVE FAZER:** não reabrir `martelinho` nem `pinca_mosaico` (medidos e fechados
   > hoje), não remedir `alicate/cortador_de_azulejo` na SERP (três passadas, limite 4), e não deixar a
   > mãe repetir a tabela da filha-pergunta — a mãe é **índice de categoria**, e a pergunta é a página
   > que responde, que é como a F1 e a F2 já vivem nesta ilha.
   >
   > ---
   >
   > **ESTADO DESTE ITEM EM 07/10/2026 ÀS 19h5xZ — A RÉGUA FOI CONSTRUÍDA E CHAMADA, E O ITEM
   > ERRAVA A CONTA DA 16.5: A PERGUNTA NÃO É A TERCEIRA FILHA DA `alicate`, É A PRIMEIRA — A MESMA
   > QUE A `alicate/cortador_de_azulejo` JÁ ERA. NENHUMA URL NOVA, E O MOTIVO É UM NÚMERO.**
   >
   > **O QUE SAIU, e é o item sendo cumprido no passo (1):** a filha em forma de PERGUNTA deixou de
   > ser prosa. `dados/perguntas-do-guia.json` declara a pergunta (o nome dela, a propriedade que
   > carrega o número e a consulta-alvo — **nenhum número e nenhum item**), e
   > `ferramentas/filhas-do-guia.py` a mede **chamando a própria régua**, como o item mandava:
   > mesmo `MINIMO_DA_SECAO_9`, mesmo `propriedades_com_lastro`, mesmo teto lido do esquema. A
   > bancada foi de 27 para **40 casos** (13 novos, 12 só pelo portão novo) e o `--conferir` passou a
   > cobrar a seção nova e a **âncora à mão** de cada pergunta — sem isso a seção nascia fora do
   > portão, que é o defeito que esta ilha paga desde a regra 6.
   >
   > **E A PERGUNTA NÃO AFROUXOU O PORTÃO — está escrito no código e no documento.** No recorte de
   > tipo a seção 9 cobra TRÊS coisas separadas (3 itens, 3 com lastro, um número sobre 3); na
   > pergunta as três **coincidem**, porque o recorte dela é o conjunto dos itens que declaram o
   > número com lastro. Quem ler "um veredito em vez de três" e achar que o portão ficou mais largo
   > está lendo a coincidência como afrouxamento.
   >
   > **A CORREÇÃO QUE O BLOCO ACHOU, e ela vale para TODA categoria desta ilha: a 16.5 se fecha por
   > CONSULTA, não por recorte.** O item dizia que `alicate` chegaria a 3 filhas somando `torques`,
   > `cortador_de_azulejo` e a pergunta. Duas coisas estavam erradas, as duas mensuráveis:
   >
   > | o que o item somava | o que o cruzamento diz |
   > |---|---|
   > | `alicate/torques` como filha, porque o DADO abriu hoje | a SERP dela é **TOMADA** desde 05/10 (7 de 10 são loja ou fabricante na página do próprio torques) → `espera_autoridade`, e o ARVORE.md já escrevia que *"filha não é filha no dado: é no cruzamento"* |
   > | a pergunta como uma SEGUNDA filha, ao lado de `cortador_de_azulejo` | as duas miram a **mesma consulta** — `como cortar pastilha de vidro para mosaico qual ferramenta`, de 30/09, cujo próprio campo `numero_que_a_serp_nao_publica` nomeia `espessura_maxima_de_corte_mm`. Duas páginas na mesma consulta não são duas filhas: são a mesma página duas vezes |
   >
   > **Então a `alicate` tem UMA filha, não três, e o `cruzamento-14-9.py` passou a dizer isso
   > sozinho:** ele conta **consultas abertas distintas** por categoria, fora a da mãe, com as
   > perguntas dentro da conta e com a consulta disputada saindo nomeada. `acabamento` é o controle
   > do experimento — a régua nova tem de **aprovar** a mãe que já está no ar, e aprova: 3 por
   > consulta. A bancada do cruzamento foi de 32 para **46 casos** (14 novos), e um deles existe
   > porque o próprio fixture antigo deixava as quatro medições com a consulta `"c"` do valor padrão
   > e devolvia zero filha para uma mãe que o caso declara publicável.
   >
   > **A SEGUNDA MÃE DO GUIA DEIXOU DE SER A `alicate`: É A `rejunte`, E ELA ESTÁ A UMA FILHA.** A
   > fila dizia que `rejunte` custava **4 itens de banco** e que a coleta deles estava fechada por
   > boletim em PDF — verdade por TIPO, e a pergunta passa por fora: `junta_min_mm` e `junta_max_mm`
   > são declaradas por **5 de 5** rejuntes, com fonte de **nível 2** nos cinco, atravessando os
   > **três** tipos (acrílico 1–4 mm, epóxi 1–5 mm, cimentício 2–10 mm). `acrilico` e `epoxi` têm
   > **um** item cada, e é por isso que o tipo não fecha e a pergunta fecha: ela reúne cinco onde
   > nenhum tipo reúne três. **Nenhum SKU novo, nenhum PDF, nenhuma coleta.**
   >
   > **E A CONSULTA DELA FOI MEDIDA HOJE E ABRIU:** *"dá para colar os caquinhos bem juntos no
   > mosaico ou precisa deixar espaço para o rejunte"* → **ABERTA**. Dos nove resultados, quatro são
   > matéria de decoração sobre caquinho, dois são manual de assentamento de um **kit** de
   > fabricante (que dá `1 cm a 3 cm` para aquele kit e não para caquinho), um é calculadora, um é
   > tese e um é ficha espanhola. **Zero marketplace e zero página de produto de rejunte**, e nenhum
   > dos nove diz de quantos milímetros é a junta que um rejunte de prateleira cobre.
   >
   > **O LIMITE 5 DO CANAL, E ELE DERRUBA A REGRA PRÁTICA QUE O LIMITE 4 ESCREVEU SEIS HORAS ANTES.**
   > O limite 4 dizia: *"para medir corte nesta ilha, ancore em `alicate`, nunca em `cortador de
   > azulejo`"*. Esta execução fez exatamente isso — *"até quantos milímetros de espessura o
   > **alicate** corta pastilha e **caquinho** para **mosaico artesanal**"*, a âncora pedida mais
   > duas expressões que não existem em espanhol — **e desviou igual** (ManoMano e MosaicShop ES,
   > Mercado Livre CL, Truper e Sears MX). A variável não é a âncora: é **pedir o número**. A prova
   > sai dos dois lados e de **duas categorias**: desviaram as **cinco** consultas que pedem a
   > medida (três no corte e, hoje, *"rejunte para junta fina de **1 mm**"*, que trouxe Grupo Puma,
   > Isaval, Anfapa e o Gerador de Preços, todos da Espanha); mediram no Brasil as **três** que não
   > pedem (a da mãe do alicate, a de `como cortar pastilha de vidro` e a do caquinho de hoje). A
   > causa é estrutural e já estava escrita do outro lado deste mesmo arquivo: quem publica medida é
   > o fabricante, em documento técnico, e o corpus de documento técnico que este canal alcança é
   > ibérico e mexicano — o campo `numero_que_a_serp_nao_publica` é essa frase pelo avesso. **A
   > regra prática que fica, para toda categoria: a consulta-alvo de uma filha NUNCA pede o número.
   > Ela faz a pergunta da artesã, e o número é o que a PÁGINA entrega** — é assim que as duas
   > filhas vivas desta ilha são.
   >
   > **O QUE ESTE BLOCO NÃO FEZ, E É O ITEM SENDO OBEDECIDO OUTRA VEZ:** não publicou nada. A mãe
   > `/materiais/alicates-e-corte/` não nasce com 1 filha (16.5), e filha sozinha pendurada em
   > `/materiais/` é o cluster ralo que a 16.6 proíbe — a decisão é desta ilha e está escrita no
   > item 3 desta fila desde 02/10. **Quinta execução seguida sem URL nova, e o argumento de
   > crescimento desta fila continua de pé e agora tem endereço.** Nada no ar mudou: nenhum snippet
   > foi tocado, o manifest segue em **67** e não houve Sync a acionar.
   >
   > **O PDF DO REJUNTE PISCINAS FOI ABERTO E LIDO DE NOVO, E O QUE SE PROCURAVA NÃO ESTÁ LÁ.**
   > `classificacao_normativa` tem lastro em **2 de 3** registros que a declaram e seria o terceiro
   > número do `rejunte` a um campo de distância. O boletim no espelho da Telha Norte (3 páginas,
   > revisão de agosto de 2017) foi baixado e lido: **zero ocorrência de `tipo I`, `tipo II`, `NBR`
   > ou `14992`**. O campo fica ausente, por medição e não por esquecimento. **Não procure de novo
   > neste documento.**
   >
   > ---
   >
   > **O BLOCO FOI EXECUTADO EM 08/10/2026 ÀS 13h2xZ, E O VEREDITO É O DO RAMO (4): TOMADA. A `pastilha`
   > NÃO É ALCANÇÁVEL POR PERGUNTA NESTE CANAL, E A ÚLTIMA PORTA BARATA DO GUIA ESTÁ FECHADA — COM UMA
   > CAUSA QUE O PRÓPRIO BLOCO NÃO PREVIA.**
   >
   > Os quatro passos saíram: **(1)** `pergunta:pastilha-placa-ou-caixa` está declarada em
   > `dados/perguntas-do-guia.json`, com `placas_por_caixa` e a âncora à mão; **(2)** o portão de dado
   > **PASSA** — 12 dos 13 itens ativos declaram o número com fonte de nível 3, o conjunto **não coincide**
   > com o recorte de tipo (a `pastilhart-af1500` não declara número de caixa nenhum) e a âncora não caiu;
   > **(3)** a SERP foi medida com *"da para comprar so uma placa de pastilha de vidro para mosaico ou
   > precisa levar a caixa fechada"*, sem número e sem marca; **(4)** voltou **TOMADA**.
   >
   > **A FORMA NÃO SALVOU A CONSULTA, E ISSO É O ACHADO.** A frase foi escrita na forma exata que abriu o
   > `rejunte` seis dias antes — *"dá para … ou precisa …"*. Mediu **no Brasil** (zero desvio: o limite 1
   > não tem parte nisto) e **nove dos dez resultados são página de produto da mesma pastilha**, em Telha
   > Norte, Extra e MadeiraMadeira; o décimo é item de licitação de portal de compra pública. Zero fórum,
   > zero vídeo, zero blog, zero resposta genérica. É a **quarta** consulta TOMADA nesta categoria e a
   > **primeira em forma de pergunta**.
   >
   > **A CAUSA ESTÁ NO NÚMERO, NÃO NA FRASE — e virou leitura no `serp-das-filhas.json`, no campo
   > `a_forma_da_consulta_segue_a_natureza_do_numero`.** As únicas propriedades que passam o portão da
   > seção 9 na `pastilha` são `placas_por_caixa`, `m2_por_caixa` e `peso_caixa_kg`: **os três são números
   > de CAIXA, isto é, comerciais**, e não existe frase honesta que um número de caixa responda e que não
   > seja uma pergunta de compra. Quem vende já ocupa a consulta de compra. No `rejunte` o número é
   > `junta_min_mm`, que é número de GESTO, e é por isso que a pergunta do gesto cabia nele. **A regra
   > prática, antes de escrever a próxima pergunta de qualquer categoria: olhe o NÚMERO primeiro.** Isto
   > derruba, pela primeira vez em seis passadas, a leitura `as_abertas_sao_pergunta_e_as_tomadas_sao_produto`
   > lida como se a forma decidisse sozinha — ela acertou cinco vezes e errou na sexta, e o erro ensinou
   > mais que os cinco acertos.
   >
   > **E UMA SEGUNDA MEDIÇÃO, FEITA DE PROPÓSITO PARA SEPARAR DUAS CAUSAS (seção 7 do `ARQUIPELAGO.md`:
   > nunca misturar causas).** Se a `pastilha` fosse tomada só por a pergunta ser de compra, uma pergunta
   > de MÉTODO limpa deveria abrir. Medi *"preciso soltar as pastilhas da tela para fazer mosaico em vaso
   > redondo ou cola a placa inteira"* — nenhuma palavra de compra, nenhum número, nenhuma marca — e ela
   > voltou **NAO_MEDIDA por desvio PARCIAL de país**, forma nova neste arquivo: 1stDibs italiano, patente
   > da OEPM espanhola, patente americana, fabricante francês e três páginas de um fórum inglês, junto de
   > dois brasileiros genéricos (um de 2009) e duas páginas de produto. O núcleo é bilíngue pelo **limite
   > 4** (`mosaico`, `placa` e `vaso` cabem inteiros em italiano e em espanhol) e a consulta **não pede
   > medida**, então não é caso do limite 5. **São DUAS portas com DOIS motivos diferentes:** a pergunta de
   > compra mede no Brasil e é tomada pelo varejo; a de método desvia de país antes de ser medida. Nenhuma
   > das duas se abre reescrevendo a frase.
   >
   > **E A TERCEIRA COISA QUE A SEGUNDA MEDIÇÃO DEIXOU, e ela é de esquema:** o que responderia *"soltar da
   > tela ou não"* é `placa_lado_a_cm` e `espessura_mm`, que moram em **`geometria`** — e o portão da seção
   > 9 lê **só `propriedades`**. A `pastilha` tem **13 de 13** em cinco campos de geometria e eles são
   > invisíveis para a régua. Não é defeito do portão nem conserto de passagem: é a pergunta *"geometria é
   > propriedade?"*, e ela decide se esta categoria tem número de método ou não tem nenhum.
   >
   > ---
   >
   > ~~**O PRÓXIMO BLOCO ESTÁ ESCOLHIDO, E É O QUE O PRÓPRIO RAMO (4) NOMEOU: O SNIPPET DO GUIA DEIXAR DE
   > SER DE UMA CATEGORIA SÓ.**~~ **ENTREGUE EM 08/10/2026 às 16h3xZ — `Clube do Mosaico Guia` 1.2.0,
   > manifest e `/status` na revisão 71, snippet #13 atualizado no ar.**
   >
   > **NADA MUDOU NA TELA, E ISSO É O PORTÃO DESTE BLOCO:** as quatro páginas foram renderizadas antes e
   > depois e saíram **IDÊNTICAS byte a byte** (48.498, 34.551, 36.041 e 35.094 bytes). Refactor que muda a
   > tela é refactor que não foi medido.
   >
   > **O QUE ESTAVA ERRADO E AINDA NÃO DOÍA:** o nome `acabamento` estava escrito em três lugares que não
   > eram o registro editorial — a option do banco, cravada dentro de `cdm_guia_banco()`, as contas e o
   > corpo da página. Com uma categoria isso não é defeito; com a segunda, é a página da mãe nova servindo
   > os números da primeira, **calada**, porque o banco era um só e ninguém o escolhia.
   >
   > **O QUE A CATEGORIA DECLARA AGORA, e são dois campos** (`cdm_guia_categorias()`): `banco`, o id do dado
   > no `manifest.json` — que é exatamente o nome da option que o Sync grava, e **não é derivado** do nome
   > da categoria de propósito, porque o banco da `rejunte` é `materiais-rejuntes`, no plural; e `regua`,
   > qual **família de números** a categoria publica, com **seis papéis** (`contas`, `moldes`, `resposta`,
   > `ponte`, `achado`, `item`). A espinha do arquivo não conhece categoria nenhuma pelo nome.
   >
   > **E ELA FALHA FECHADA:** categoria sem régua, sem banco declarado ou com **um** papel faltando não
   > publica número — a página serve o aviso honesto de que a medição não chegou, e a bancada reprova com o
   > nome dela na tela.
   >
   > **A BANCADA PASSOU A SER POR CATEGORIA, e isto importa mais que o refactor:** a régua independente de
   > `teste-guia.php` lia `materiais-acabamento.json` **por nome**, então a página de uma segunda mãe seria
   > conferida contra o banco da primeira e passaria com os números errados — verde que mede outra coisa.
   > Agora ela lê o banco DECLARADO, a conta é escolhida pela família, e **categoria publicada sem régua
   > independente aqui REPROVA**. 123 afirmações (eram 110), com a seção 1-b nova.
   >
   > **A LACUNA QUE SOBRAVA, fechada com um TERCEIRO caminho:** página e bancada tiram o id do banco da
   > **mesma** declaração, então trocar o `banco` de uma categoria pelo de outra passaria verde — as duas
   > leriam o mesmo arquivo errado e concordariam. Quem acusa é a lista de itens de `filhas-do-guia.json`,
   > que varre todos os `materiais-*.json` e rotula pela categoria do esquema.
   >
   > **MUTAÇÕES: 18 de 18 (eram 14).** Quatro novas: a segunda categoria declarada sem régua (reprova), o
   > banco apontando para o arquivo de outra categoria (reprova), a régua perdendo um dos seis papéis
   > (página honesta) e — a que **não quebra nada de propósito** — o banco renomeado junto com a declaração,
   > que exige a página idêntica byte a byte. **Essa última achou um nome velho de verdade**, e ele estava
   > dentro da própria bancada: `gui_raiz_com_preparo()` abria `dados/materiais-acabamento.json` pelo nome.
   >
   > **E A SEGUNDA MÃE CONTINUA SEM PODER NASCER, o que este bloco não prometia resolver:** a `rejunte` tem
   > **2** filhas por consulta e a 16.5 pede 3, com as três portas da terceira medidas e fechadas na tabela
   > abaixo. O código deixou de ser o impedimento; o impedimento é dado.
   >
   > ---
   >
   > ~~**O PRÓXIMO BLOCO ESTÁ ESCOLHIDO, E ELE É A PERGUNTA QUE DUAS EXECUÇÕES JÁ DEIXARAM ESCRITA E NENHUMA
   > ABRIU: `geometria` É `propriedade` PARA O PORTÃO DA SEÇÃO 9?**~~ **RESPONDIDA EM 08/10/2026 às 19h4xZ.
   > A RESPOSTA É NÃO, POR DOIS MOTIVOS INDEPENDENTES — E O SEGUNDO DERRUBA A PREMISSA QUE ESCOLHEU ESTE
   > BLOCO. Leia a resposta abaixo ANTES de reler a justificativa riscada.**
   >
   > **A causa, medida em 08/10 às 13h2xZ:** o que responderia a pergunta de método da `pastilha` — *"soltar
   > as pastilhas da tela ou colar a placa inteira"* — é `placa_lado_a_cm` e `espessura_mm`, que moram em
   > **`geometria`**, e o portão da seção 9 lê **só `propriedades`**. A `pastilha` tem **13 de 13** itens em
   > **cinco** campos de geometria, e eles são **invisíveis** para a régua que decide se um recorte tem
   > número. O registro daquele bloco escreveu, com estas palavras, que isto *"não é defeito do portão nem
   > conserto de passagem"* e que *"muda o veredito de TODO recorte desta ilha"*.
   >
   > **POR QUE ELE É O PRÓXIMO, e não mais uma medição de SERP:** esta ilha está na **sétima execução sem
   > URL nova** (21 contra as 40 do piso da seção 21), e as quatro portas baratas do Guia que viravam URL
   > sem código estão **todas medidas e fechadas**. O código do Guia acabou de deixar de ser impedimento.
   > O que sobra entre a ilha e uma URL nova é **o portão não ver número que o banco tem** — e isso não
   > depende de rede, de credencial, de sessão logada nem de boletim atrás de 403. É o único bloco
   > desbloqueado que pode mudar um veredito de `nao_passa` para `pode_nascer` sem coletar nada.
   >
   > **O bloco, em quatro passos, e o terceiro é o que decide:**
   > 1. **MEDIR PRIMEIRO, DECIDIR DEPOIS.** Rodar a régua da seção 9 num mundo em que `geometria` conta como
   >    propriedade e **contar quantos recortes mudam de veredito**, categoria por categoria. O número vem
   >    antes da decisão: se ele for grande, a mudança não é um portão mais frouxo, é um portão diferente.
   > 2. **SEPARAR AS DUAS PERGUNTAS, que não são a mesma** (seção 7): *"geometria tem lastro de fonte?"* —
   >    cada campo de geometria declara `fonte_id`, como as propriedades? — e *"geometria responde pergunta
   >    de pessoa?"*. Campo sem fonte não vira número publicável, por mais cheio que esteja.
   > 3. **A DECISÃO, escrita antes do resultado:** `geometria` entra no portão **só** se os campos dela
   >    tiverem a mesma procedência por campo que `propriedades` têm. Se não tiverem, o veredito é que o
   >    portão está **certo** e a `pastilha` não tem número de método — e isso fecha a categoria por dado,
   >    não por desistência.
   > 4. **O QUE A MUDANÇA EXIGE SE PASSAR:** `filhas-do-guia.py` e `cruzamento-14-9.py` são GERADOS e têm
   >    `--conferir`; os dois regeneram no mesmo commit, e o `teste-guia.php` cobra o veredito do
   >    cruzamento para toda página registrada. Mudar a régua sem regerar os dois deixaria a ilha com duas
   >    respostas para a mesma pergunta.
   >
   > **E O QUE ELE NÃO DEVE FAZER:** não publicar página nenhuma nesta passada — mudar a régua de
   > elegibilidade e publicar em cima dela no mesmo bloco é medir o portão com a página que ele autorizou;
   > não escrever uma quinta consulta de `pastilha` em cima dos números de caixa (quatro TOMADA, e a causa
   > é o número e não a frase); não reescrever a pergunta de método da `pastilha` achando que outra âncora
   > brasileira corrige núcleo bilíngue (o limite 4 já foi controlado três vezes, em três categorias); e
   > não tentar a terceira filha da `rejunte` por coleta (*"NÃO REPITA A COLETA"*, medido em 05/10).
   >
   > ---
   >
   >
   > ---
   >
   > **A RESPOSTA, MEDIDA EM 08/10/2026 ÀS 19h3xZ — E ELA VIROU RÉGUA, NÃO ARQUIVO DATADO.** A medição mora na
   > seção derivada `os_numeros_que_o_portao_NAO_VE` de `dados/filhas-do-guia.json`/`.md`, se regenera com o
   > banco e `--conferir` reprova quando o número muda. **Não releia esta prosa para saber o número: rode
   > `python3 ferramentas/filhas-do-guia.py --conferir`.**
   >
   > **1. `geometria` NÃO ENTRA, e os dois motivos são independentes:**
   > - **Procedência: 0 de 52.** Os 13 itens de `pastilha` têm **52 números de geometria preenchidos** e
   >   **nenhum** declara `fonte_id`. E não é desleixo de coleta — o esquema declara os subcampos como
   >   escalares (`number|null`), então **não existe onde escrever a fonte**. `propriedades` tem
   >   `formato_de_cada_campo: "{valor, unidade, fonte_id, declarado_como}"`; `geometria` não tem nada disso.
   >   É exatamente o que a decisão pré-registrada exigia, e ela está cumprida: o portão está **certo**.
   > - **Consequência: 0 de 42.** Num mundo em que `geometria` conta como propriedade, **nenhum** dos 42
   >   recortes muda de veredito. `pastilha` e `pastilha/vidro` **já passavam** — ganhariam cinco números e
   >   nenhum veredito.
   >
   > **2. E A PREMISSA QUE ESCOLHEU ESTE BLOCO ESTÁ ERRADA, com número.** A justificativa riscada acima diz,
   > com estas palavras, que este era *"o único bloco desbloqueado que pode mudar um veredito de `nao_passa`
   > para `pode_nascer` sem coletar nada"*. **Não pode, e nenhum campo pode.** A razão é aritmética e vale
   > para todo campo futuro: os campos fora de `propriedades` só existem em categorias cujos recortes **já
   > passam**, e os **30 recortes em `nao_passa` reprovam por falta de ITEM** — que promover campo nenhum
   > cria. **O portão desta ilha nunca foi travado por QUAL campo ele lê; ele é travado por QUANTOS itens o
   > banco tem.** Quem for escrever "o portão está apertado" de novo rode a régua primeiro.
   >
   > **3. A SURPRESA, que não estava na pergunta:** a régua foi generalizada para **todo** campo de `MATERIAL`
   > que carrega número fora de `propriedades`, derivado do registro e não de uma lista de nomes — e são
   > **seis**. `venda[].quantidade` tem **22 de 23 números com procedência por campo dentro do teto de nível
   > 3**: é o **único** campo que já cumpre o critério pré-registrado, e **muda 0 vereditos** também.
   > Admiti-lo custaria nada e renderia nada.
   >
   > **4. O ACHADO QUE FAZ O FILTRO DE PROCEDÊNCIA SER CARGA E NÃO ENFEITE:** `afiliado` e `imagem`
   > **virariam** a `cola` de `passa_na_contagem_sem_lastro` para `passa`, e o único obstáculo entre eles e o
   > portão é a exigência de fonte por campo. Os números deles são `afiliado.degrau` e
   > `imagem.largura`/`altura` — **números que a ilha produziu, não que o fabricante declarou**. Sem o filtro,
   > a `cola` nasceria publicando como "número calculado próprio" o degrau de afiliado ou a largura em pixels
   > da foto. **O filtro não estava protegendo `geometria` de nada; estava segurando a `cola`.**
   >
   > **5. E A `cola` ENSINOU A TERCEIRA COISA, dentro do próprio banco:** as **três ofertas de `saco`** que
   > parecem três declarações são **três embalagens do MESMO produto**. A régua conta **ITEM**, nunca oferta.
   > Virou mutação com esse nome.
   >
   > **O QUE A PERGUNTA DEIXA DECIDIDO PARA SEMPRE, e é o que poupa a próxima execução:** `geometria` fica
   > fora do portão; a `pastilha` **não tem número de método**, e isso fecha a categoria **por dado**, não por
   > desistência — como a decisão pré-registrada mandava. Se alguém der procedência por campo à `geometria` no
   > esquema, **não precisa reabrir esta discussão de cabeça**: a régua reprova sozinha, nomeando o campo, e
   > aí a decisão se refaz com o número na mão.
   >
   > ---
   >
   > ~~**O PRÓXIMO BLOCO NÃO É MAIS RÉGUA, E FOI A MEDIÇÃO DE HOJE QUE O ESCOLHEU: É ITEM DE BANCO —
   > `alicate/martelinho`, TRÊS REGISTROS, E ELE É O ÚNICO LUGAR ONDE TRÊS REGISTROS VIRAM UMA MÃE DE NÍVEL 2.**~~
   > **NÃO EXECUTADO, E NÃO POR FALTA DE FÔLEGO: EM 09/10/2026 A PREMISSA FOI MEDIDA E ESTÁ ERRADA NAS
   > DUAS METADES. O corpo abaixo fica como está, porque é ele que explica o defeito.** O item manda
   > coletar três registros de `alicate/martelinho` — o recorte que esta mesma ilha havia fechado
   > **no dia anterior**, 07/10, como *"coleta IMPOSSÍVEL neste canal"*, com a instrução **"não
   > reabrir"** escrita três vezes neste arquivo. E ele conta duas filhas onde a 16.5 conta uma. O
   > relato inteiro está na entrada de 09/10 do `REGISTRO.md`; o essencial é que **nem o item nem a
   > execução que o escreveu erraram de desatenção**: os dois leram um campo derivado que mentia.
   >
   > **Por que ele, e o número não é escolha minha:** está derivado em
   > `resumo.por_categoria_do_guia.alicate.caminho_mais_barato_para_as_3_filhas` de
   > `dados/filhas-do-guia.json` — `faltam_filhas: 1`, `itens_de_banco_a_coletar: 3`, em
   > `alicate/martelinho`. A `alicate` já tem **duas** filhas que passam (`torques` e
   > `cortador_de_azulejo`) e a **16.5** pede três. Todas as outras categorias estão a duas ou três filhas:
   > `rejunte` a 2 (4 itens), `pastilha` a 2 (6), `cola` a 3 (6), `base` e `apoio` a 3 (9 cada).
   > **A `alicate` é a mais barata do arquipélago e a única a UMA filha.**
   >
   > **E por que isto é o próximo e não mais uma medição:** esta ilha está na **oitava execução sem URL
   > nova** (21 contra as 40 do piso da seção 21), o código do Guia deixou de ser impedimento em 08/10 às
   > 16h3xZ, e a régua do portão acabou de dizer, com 0 de 42, que **nenhuma mudança de régua move isso**.
   > O que falta é dado, e está nomeado.
   >
   > **O que o bloco tem de fazer, na ordem:**
   > 1. **Coletar os 3 registros de `alicate/martelinho`** pelo método desta ilha — busca restrita ao domínio
   >    do fabricante, duas passadas por SKU com consultas escritas de forma diferente, **nenhuma delas
   >    carregando o valor que se quer confirmar** (seção 8), pedindo os RÓTULOS da ficha. O egresso aos
   >    domínios de fabricante está fechado por política desde 12/09: remeça pela **20.2** antes de concluir
   >    qualquer coisa, e todo campo técnico nasce com `conferir_no_pdf: true`.
   > 2. **Passar pelo `validar-banco.py`** e conferir que a `alicate` fecha as **3 filhas da 16.5** na régua,
   >    regerando `filhas-do-guia` e `cruzamento-14-9` no mesmo commit.
   > 3. **Só então** a mãe de nível 2 `/materiais/alicates-e-corte/` entra na fila — e ela precisa da
   >    classificação de SERP da **14.9** por consulta, que é busca e não contagem de banco. **Não publique
   >    na mesma passada que coletou:** é a mesma razão pela qual este bloco não publicou em cima da régua
   >    que mudou.
   >
   > **E O QUE ELE NÃO DEVE FAZER:** não coletar `apoio`, `base` nem `cola` "de passagem" — as três estão a
   > duas ou três filhas e nenhuma delas vira mãe com três registros; não inventar fabricante de martelinho
   > sem fonte de nível 3 (a `pastilha` já pagou essa conta com o 1x1, que não existe em catálogo nenhum e
   > travou uma faixa inteira da F1); e não tentar a terceira filha da `rejunte` por coleta
   > (*"NÃO REPITA A COLETA"*, medido em 05/10).
   >
   > ---
   >
   > **O PRÓXIMO BLOCO, ESCOLHIDO EM 09/10/2026 DEPOIS DE A FILA SER CONSERTADA: É A PROPOSTA 3 DA
   > LEITURA SEMANAL — `quadro do Divino Espírito Santo` —, E ELA É A ÚNICA URL DESTA ILHA QUE NÃO
   > DEPENDE DA 16.5 DO GUIA.**
   >
   > **Por que ela, e os três números não são escolha de quem escreve:**
   >
   > 1. **O Guia não tem URL barata, e agora isso está derivado em vez de suposto.** A fila das mães de
   >    `dados/cruzamento-14-9.md` (nova, desta passada) ordena as sete categorias por quanto falta
   >    **por consulta**: `acabamento` 0 (a mãe está no ar), **`rejunte` 1**, **`alicate` 2**, e
   >    `apoio`, `base`, `cola` e `pastilha` em 3. A `rejunte` é a próxima mãe — e as **três** portas
   >    dela estão medidas e fechadas desde 08/10 (não há terceiro número com lastro; o boletim do
   >    piscinas não traz a `classificacao_normativa` e os outros quatro estão em 403; e a coleta por
   >    tipo é *"NÃO REPITA A COLETA"* de 05/10). A `alicate` precisa de **duas** consultas novas
   >    medidas, não de item de banco — e os dois tipos que faltariam nela estão fechados por canal.
   > 2. **A Proposta 3 tem a única demanda de COMPRA medida que esta ilha já encontrou**, e está escrita
   >    na leitura de 07/10 com estas palavras: *"é a primeira vez que o Arquipélago encontra uma
   >    consulta de produto, com intenção de compra explícita, que a ilha já toca e atende mal"*. Três
   >    consultas, 4 impressões, posição média 39,2, todas caindo em `/loja/quadro-divino-espirito-santo/`.
   > 3. **O teto da 21.4 está livre.** A última leva publicada foi o 4c, em 02/10 — sete dias atrás —,
   >    então não há leva gasta na semana e nenhuma URL nova desta ilha está travada pelo teto. O que
   >    travava era a 16.5, e a 16.5 não alcança esta página: ela não é filha de nível 3 do Guia.
   >
   > **O que o bloco tem de fazer, na ordem:**
   > 1. **A classificação de SERP da 14.9 ANTES de escrever página**, pela consulta `quadro divino
   >    espirito santo` — e pelos limites já medidos deste canal: **não pedir número** (limite 5), **não
   >    nomear marca** (limite 3) e saber que núcleo que cabe em espanhol desvia de país (limites 1 e 4).
   >    Esta consulta é de **produto**, e nesta ilha consulta de produto mediu TOMADA quatro vezes — se
   >    vier TOMADA, o bloco para aí e escreve isso, porque a leitura semanal já disse que o que falta
   >    é *"uma página de conteúdo própria"*, não mais uma ficha de loja, e página de conteúdo numa SERP
   >    de varejo é a quinta repetição do mesmo erro.
   > 2. **Se abrir:** a página de conteúdo (o que é, como se faz, quanto custa, quanto tempo leva),
   >    ligada à peça da Loja pelos dois lados, com o número vindo do banco — nunca digitado no molde.
   > 3. **Fechar pela 19.4(a):** Sync, `/status` igual ao `manifest.json`, `conferir-no-ar.py` e
   >    `leitura-do-visitante.py` (este último reprova no soft 404 do hospedeiro, e esse vermelho é
   >    esperado e tem dono — qualquer OUTRO defeito nele é regressão sua).
   >
   > **Pronto quando** — o critério é o da própria leitura, não um novo: `quadro divino espirito santo`
   > entrar na **banda 11 a 20** na série de `dados/posicoes.md`.
   >
   > **ITEM DE CORREÇÃO ABERTO, nascido em 09/10/2026 e pequeno de propósito:** **treze** das catorze
   > baterias que rodam em cima da árvore do git ainda **não** têm `restaura_em_sinal()` — só a
   > `mutacoes-par.py` tem, porque foi ela que causou o estrago. São `acabamento`,
   > `ambiente-do-produto-do-rejunte`, `ambiente-do-produto`, `apoio`, `base`, `batismo`, `casamento`,
   > `degrau`, `forma-do-degrau`, `motivo-degrau-4`, `pastilhas`, `preparo` e `sobra`. **Não é um
   > copiar-colar de treze:** só quatro delas têm a função `restaura()` que o handler precisa, e as
   > outras nove restauram de outro jeito (ou re-serializam, que é a cicatriz de 06/10 sobre o `sha256`
   > do manifest). Quem fizer este item lê o `retrato()`/`restaura()` da `par` primeiro, e mede
   > **matando cada uma de propósito** — handler que ninguém viu restaurar não restaurou nada.
   >
   > **E O QUE ELE NÃO DEVE FAZER:** não reabrir `alicate/martelinho` nem `alicate/pinca_mosaico` — os
   > dois agora estão fechados **por campo lido por máquina** (`fechada_por_canal` +
   > `recortes_fechados` em `dados/materiais-alicates.json`), e `filhas-do-guia.py` os exclui do
   > caminho mais barato nomeando a pendência; não gravar o **Kit Mosaico** da Cortag como se fosse um
   > tipo do vocabulário (kit não é tipo, e o achado está registrado na pendência); não gravar a
   > `Espessura de Corte 8 mm` da página de **linha** `Tenazas` em nenhum dos três torques (é número de
   > linha, contradiz os 5 mm que o fabricante declara por produto, e é a mesma armadilha que a
   > pendência do corte curvo fechou em 07/10); e **não escolher bloco lendo
   > `caminho_mais_barato_para_as_3_filhas` sozinho** — ele conta tipo com dado verde, é um PISO, e o
   > campo `o_que_este_caminho_NAO_decide`, ao lado dele, diz isso com estas palavras desde hoje.
   >
   > ~~**O PRÓXIMO BLOCO ESTÁ ESCOLHIDO E É A TERCEIRA FILHA DA `rejunte` — A CATEGORIA ESTÁ A UMA
   > CONSULTA DA SEGUNDA MÃE DO GUIA, E AS DUAS QUE ELA JÁ TEM ESTÃO MEDIDAS NOS DOIS PORTÕES.**~~
   > **EXECUTADO EM 08/10/2026 — o veredito está acima. A tabela das três portas abaixo continua
   > válida e medida, e é ela que mantém a `rejunte` como a segunda mãe depois do código.**
   >
   > O que a `rejunte` tem hoje, pelo `cruzamento-14-9.py`: a mãe em `pode_nascer` (*"qual rejunte
   > usar em peça de mosaico artesanal vaso"*, ABERTA), a filha `rejunte/cimenticio` em
   > `pode_nascer` (*"quanto tempo esperar para molhar peça de mosaico depois do rejunte
   > cimentício"*, ABERTA, número `liberacao_area_molhada_h`) e a `pergunta:rejunte-largura-da-junta`
   > em `pode_nascer` (ABERTA, número `junta_min_mm`/`junta_max_mm`). **Duas filhas por consulta.
   > Falta uma, e ela é uma CONSULTA, não um SKU.**
   >
   > **AS TRÊS PORTAS QUE EXISTEM, com o custo medido de cada uma:**
   >
   > | porta | o que custa | medido |
   > |---|---|---|
   > | **(a) uma terceira PERGUNTA sobre um número que o banco já tem** | nada de coleta, só uma consulta medida | **fechada hoje**: as únicas propriedades com lastro em ≥3 rejuntes são `junta_min_mm`, `junta_max_mm` (as duas são a pergunta da junta) e `liberacao_area_molhada_h` (é a consulta da `cimenticio`). Não há terceiro número |
   > | **(b) um campo novo num registro que já mora no banco** | um valor, de documento legível | `classificacao_normativa` está em 2 de 3 e o boletim do piscinas **não o traz** (lido hoje). Os outros quatro boletins estão em `www.quartzolit.weber`, **403**, e o espelho da Telha Norte é arquivo por nome conhecido com 14 documentos e nenhum deles é acrílico nem epóxi |
   > | **(c) `rejunte/acrilico` ou `rejunte/epoxi` como TIPO** | 2 SKUs cada, com faixa de junta | fechada desde 05/10 com nome: *"NÃO REPITA A COLETA"* |
   >
   > **ENTÃO O BLOCO NÃO É NA `rejunte`: É MEDIR A SERP DE UMA PERGUNTA DE MÉTODO NA `pastilha`, QUE
   > É A CATEGORIA COM MAIS BANCO DA ILHA E A ÚNICA COM NÚMERO SOBRANDO.** `m2_por_caixa`,
   > `peso_caixa_kg` e `placas_por_caixa` têm lastro em **12 dos 13** itens — três números, e nenhum
   > deles serve a nenhuma página hoje. A `pastilha` está em `espera_autoridade` porque as **duas**
   > consultas medidas nela são de PRODUTO (*"pastilhas de vidro para mosaico"*, *"qual pastilha
   > escolher para fazer mosaico artesanal"*) e marketplace ocupa consulta de produto — e a leitura
   > `as_abertas_sao_pergunta_e_as_tomadas_sao_produto` deste arquivo acertou **cinco** vezes
   > seguidas. **Nenhuma consulta de MÉTODO foi medida nessa categoria.** O bloco: (1) escrever a
   > pergunta de `pastilha` em `perguntas-do-guia.json`, com a propriedade e a âncora à mão; (2)
   > medir a SERP dela **sem pedir número** (limite 5) e **sem nomear marca** (limite 3); (3) se
   > abrir, a `pastilha` ganha a primeira filha por consulta e o Guia passa a ter DUAS categorias a
   > uma filha da mãe, em vez de uma; (4) se vier TOMADA, está medido que a `pastilha` não é
   > alcançável por pergunta neste canal, e isso fecha a última porta barata do Guia — e aí o bloco
   > seguinte é o snippet do Guia deixar de ser de uma categoria só, que é trabalho de código e não
   > de medição, e que **toda** segunda mãe vai exigir de qualquer jeito.
   >
   > **E O QUE ELE NÃO DEVE FAZER:** não remedir `pastilha` nem `pastilha/vidro` com consulta de
   > produto (duas passadas, TOMADA nas duas), não escrever consulta pedindo medida (limite 5, cinco
   > passadas perdidas), não reabrir `martelinho`, `pinca_mosaico` nem `alicate/cortador_de_azulejo`
   > na SERP, e **não publicar a mãe `/materiais/alicates-e-corte/`**: ela tem uma filha por
   > consulta e a 16.5 pede três.

   > **E uma coisa que o próximo bloco NÃO deve fazer: reaproveitar as funções da cola.** O rejunte tem régua
   > própria **de propósito**, e a razão é de conteúdo antes de método — na cola a lista do fabricante nomeia
   > a BASE sobre a qual se cola; no rejunte, a TESSELA que será rejuntada e o ambiente. **Rejunte não toca a
   > base.** E a lista de ambientes críticos é maior lá: três em vez de dois.
   >
   > ~~**O PRÓXIMO BLOCO ESTÁ ESCOLHIDO, E ELE É UM DEFEITO QUE A REGRA 8 DEIXOU À VISTA — COM O NÚMERO
   > MEDIDO EM 06/10/2026 ÀS 20h4xZ: A REGRA 3 MANDA PARA O BALDE DO SILÊNCIO QUEM O FABRICANTE
   > DECLARA, E A PÁGINA DIZ QUE ELE NÃO FALA.**~~ A frase que a seção do silêncio serve é *"O fabricante
   > simplesmente não fala desta superfície, e silêncio não vira 'pode'"*, e ela sai hoje sobre produtos
   > cujos fabricantes **falam da superfície** e apenas delimitaram o ambiente do produto inteiro
   > (`declaracoes.ambientes_declarados`, regra 3). Varrido nas 45 células: **29 delas**, em três
   > produtos — **24** no `cascola-pl500-adesivo-de-montagem`, **4** no `cascola-cascorez-extra` e **1**
   > na `quartzolit-cimentcola-externo-acii` (esta de hoje, e é a única célula em que o conteúdo não
   > mudou e a CAUSA mudou).
   >
   > **É o mesmo defeito que a REGRA 8 consertou um andar acima e é SETE VEZES MAIOR** — 4 células contra
   > 29. A diferença é só onde o qualificador mora: na 8 ele vem colado no substrato, na 3 ele é campo do
   > produto. **As 28 primeiras estão no ar desde 10/09**, o dia em que o PL500 e o Cascorez entraram no
   > banco, e passaram por toda régua desta ilha sem que nenhuma as visse — porque todas mediam
   > concordância entre a matriz e a tela, e as duas concordavam dizendo a mesma coisa errada.
   >
   > **O MOLDE JÁ FOI CONSTRUÍDO DUAS VEZES EM 06/10 e é para ser copiado, não inventado:** balde próprio
   > (`eliminados_por_ambiente_do_produto`), frase própria que CITA o literal de `ambientes_declarados` e
   > não o nosso vocabulário (26.3), a regra escrita em `regras_de_elegibilidade` com a ORDEM (ela é a
   > regra 3 ganhando balde, então roda onde a 3 já roda — depois da 8 e antes da 4), as células da
   > `matriz_esperada_da_F2` reescritas à mão ANTES de o validador rodar, e bateria com as duas direções
   > e trava de falso positivo. **Sai inteiro numa execução só.**
   >
   > **E uma coisa que o próximo bloco NÃO deve fazer:** juntar a regra 3 com a 8 num balde só. São
   > frases diferentes para fatos diferentes — *"ele declara esta superfície só em ambiente interno"* é
   > sobre a SUPERFÍCIE, *"ele delimitou este produto a áreas internas e externas"* é sobre o PRODUTO —, e
   > juntá-las é a mistura de causas que a seção 7 do `ARQUIPELAGO.md` proíbe desde 12/09/2026, escrita
   > nesta mesma ilha.
   >
   > **REGISTRO, NÃO DEFEITO (seção 12, RECEITA), deixado pela entrega do (a):** a ressalva do nível no
   > bloco da sobra diz *"recomendação primária para em 3"*. A palavra não está na lista "Proibidas" do
   > `VOZ.md`, ela sai num `cdm-f1-nota` (letra miúda, que é onde esta ilha põe o rigor), e o portão de
   > voz da `teste-casca` aprovou — mas "recomendação primária" é vocabulário de quem escreveu a ilha, e
   > o `VOZ.md` pede palavra que a pessoa usa. **Não vale um desembarque só para isso**; vale a troca na
   > próxima passada que já mexer na F1, mantendo os dois números (nível 5 e teto 3), que são o que a
   > bancada cobra. Fica escrito porque tom é escolha da Fundação (19.2) e escolha calada não se revisa.
   >
   > **E A LIÇÃO DE MÉTODO QUE A ENTREGA DO (a) DEIXOU, que vale para este item e para todo item desta
   > fila:** três lugares deste repositório afirmavam 15% sobre uma ferramenta cujo padrão servido é
   > 10%, e dois afirmavam que um campo não existia estando ele gravado no `main`. Nenhuma das cinco
   > frases foi medida antes de ser escrita; todas foram **copiadas da anterior**. É a família do
   > "disclosure velho mente", um andar acima: **relatório velho também mente, e o custo dele é um
   > bloco inteiro desenhado sobre a premissa errada.** Antes de escrever o campo, abra o registro.
   >
   > **E uma coisa que NÃO é bloco e destrava quatro registros de uma vez:** `*.quartzolit.weber` na
   > lista de rede (`dados/despachos.md`, ABERTOS). Quatro das oito paráfrases sem literal são da
   > Quartzolit e **duas já têm o documento nomeado** por derivação da constante. A ressalva nova: o
   > `www.` já responde **403**, então o curinga pode entrar e o 403 ficar — 403 é decisão do
   > fabricante, não da rede do Raphael.
   >
   > *(O texto abaixo é o da execução de 12h34Z e fica sem uma palavra alterada: foi ele que escolheu o
   > bloco, e o que ele mediu — a varredura dos nove snippets, os 9 de 41 registros, o
   > `quartzolit-rejunte-porcelanatos-e-ceramicas` com motivo no lugar do texto — está todo certo.)*
   >
   > **O PRÓXIMO BLOCO ESTÁ ESCOLHIDO E É O BARATO DOS DOIS QUE FICARAM: a F2 (e o Guia) passarem a
   > servir `preparo` na resposta.** Varredura de 06/10/2026 nos nove snippets: a palavra `preparo` não
   > aparece em **nenhum** deles, e **9 dos 41 registros** do banco têm o campo preenchido com frase de
   > fabricante — o acético, o Cascorez, o PL500, a AF1500 e cinco rejuntes da Quartzolit ("deixar em
   > repouso por 15 minutos antes de usar", "juntas de até 3 mm devem ser molhadas antes"). **São nove
   > declarações de fabricante lidas, gravadas e descartadas em silêncio**, que é o defeito que esta ilha
   > já mediu quatro vezes com outros nomes. Não é só a cura da cimentcola: vale para o banco inteiro, e é
   > o que destrava um terço do substrato da AC-II. Um dos nove (`quartzolit-rejunte-porcelanatos-e-ceramicas`)
   > tem `preparo: "Nao coletado nesta execucao."` — isso é motivo, não texto de fabricante, e a tela não
   > pode servi-lo; separar os dois estados é parte do bloco. Depois dele, o campo de par
   > substrato×ambiente, que é decisão de esquema.
   >
   > **TRÊS PORTAS MEDIDAS DE CARONA, e as três valem mais que uma coleta:**
   > **(1)** `www.pastilhart.com.br` responde **200 nas três passadas**, e o registro de 28/09 dizia que
   > *"não entrou nem no apex"*. A página do `pastilhart-af1500` foi **aberta e lida** (167 KB): as cinco
   > declarações de ambiente e os três números de geometria **conferiram, zero divergência** — a coleta por
   > busca de 12/09 estava certa, e isso também é resultado. O nível **não** subiu e não devia: nível é
   > natureza da fonte, nunca alcance dela.
   > **(2)** O **primeiro preço** que esta ilha vê numa fonte alcançável está medido (R$ 49,00 à vista, de
   > R$ 71,89, estoque 30, lido em 05/10). `dados/cotacoes.json` segue não existindo, e criá-lo é decidir
   > formato, validade do preço e como a tela mostra preço datado — bloco, não linha.
   > **(3)** A **pista da FISPQ** que o bloco de 13h2xZ deixou está **FECHADA, e a resposta é NÃO**: os
   > dois arquivos são a FISPQ do **Osmocolor ST** e a do **Pentox Cupim**, as duas da Montana Química, e
   > uma terceira achada hoje é a do **Piso Sobre Piso Interno Quartzolit**. Nenhuma é a FISPQ do epóxi, e
   > `regras_da_categoria_apoio` continua travada exatamente onde estava. **Ninguém precisa gastar bloco
   > nesta pista outra vez.**
   >
   > *(O texto abaixo é de seis horas antes e fica sem uma palavra alterada: foi ele que abriu o canal, e
   > foi a explicação dele — não o achado — que caiu.)*
   >
   > **MEDIDO EM 05/10/2026 ÀS 13h2xZ — O NÚMERO QUE FALTAVA FOI ENCONTRADO, E `rejunte/cimenticio`
   > PASSOU OS DOIS PORTÕES. O QUE SEGURA A SEGUNDA CATEGORIA DO GUIA AGORA SÃO AS OUTRAS DUAS FILHAS.**
   >
   > A frase de três horas antes dizia que a filha estava **a um número** — `liberacao_area_molhada_h` nos
   > 3 itens do recorte. Era exatamente isso, e o número estava num lugar que esta ilha dava por fechado há
   > três blocos: **dentro do boletim técnico do fabricante, em PDF.**
   >
   > | recorte | antes | agora |
   > |---|---|---|
   > | `rejunte/cimenticio` | `espera_dado` | **`pode_nascer`** — os dois portões abriram |
   > | `rejunte` (mãe) | `pode_nascer` | `pode_nascer`, inalterada |
   > | `rejunte/acrilico` | `sem_nenhum_dos_dois` | igual: **2 itens de banco** e SERP nunca olhada |
   > | `rejunte/epoxi` | `sem_nenhum_dos_dois` | igual: **2 itens de banco** e SERP nunca olhada |
   >
   > **O QUE ISTO DEIXA PARA A PRÓXIMA EXECUÇÃO, e agora são DUAS coisas, não uma.** A 16.5 cobra **3
   > filhas** na categoria e o `rejunte` tem **1**. Para a segunda categoria do Guia nascer faltam
   > `rejunte/acrilico` e `rejunte/epoxi`, e as duas pedem a MESMA coisa: **2 itens de banco cada uma**, e
   > depois a SERP de cada recorte. Não é mais procura de número — é coleta de SKU, que é o que a
   > `acabamento` fez em 25/09 e em 02/10. **Não repita a procura de propriedade: ela acabou.**
   >
   > **E O ACHADO QUE VALE MAIS QUE O BLOCO, porque ele não é sobre rejunte: O EGRESSO NUNCA BARROU PDF.
   > ELE BARRA HOST.** Três blocos seguidos (`base` em 28/09, `apoio` em 28/09, a escada inteira desde
   > 10/09) pararam escrevendo alguma forma de *"o egresso não abre PDF de fabricante"*, e o pedido de rede
   > ao Raphael sempre foi escrito como *"liberem o domínio do fabricante"*. **Ninguém tinha medido um host
   > de TERCEIRO.** Medido hoje:
   >
   > | host | o que ele faz |
   > |---|---|
   > | `telhanorte.vteximg.com.br` | **ABRE.** Dois boletins Quartzolit baixados e lidos inteiros |
   > | `cdn.obramax.com.br` | `EGRESS_BLOCKED` |
   > | `bd-sp.canaldapeca.com.br` | `EGRESS_BLOCKED` |
   > | `www.quartzolit.weber` | 403, como em 29/09 e 30/09 |
   >
   > O CDN da Telha Norte — varejista do próprio grupo Saint-Gobain — serve o boletim técnico do fabricante
   > com cabeçalho, rodapé e data de revisão dele. Está escrito no esquema, em
   > `escada_de_fontes.canal_de_espelho`, com o que ele **não** autoriza: espelho **não** vira nível 1 (do
   > espelho sai o documento, não a garantia de que a revisão é a vigente) e espelho **não batiza** (o nome
   > do arquivo lá é `1200003.pdf`, código do varejista — a trava da 26.2 reprovava `Rejunte Piscinas
   > Quartzolit` dizendo que o fabricante não escreve esse nome, e o fabricante escreve, no título da
   > página 1). **O pedido do curinga `*.quartzolit.weber` continua de pé e continua sendo o caminho do
   > nível 1 — ele só deixou de ser a única porta.**
   >
   > **A PISTA QUE FICA, medida e não aberta:** o mesmo host serve **FISPQ** (`arquivos/101494.pdf`,
   > `arquivos/90387.pdf`). A FISPQ do epóxi é nomeada em `regras_da_categoria_apoio` como a **única** coisa
   > que segura o primeiro SKU de `apoio`, e a `base` para na mesma porta. **Não foram abertas e não se sabe
   > de que produto são** — é pista, não resultado.
   >
   > *(O texto abaixo é de três horas antes e fica sem uma palavra alterada: foi ele que nomeou a
   > propriedade que faltava, e acertou.)*
   >
   > **MEDIDO EM 05/10/2026 ÀS 10h3xZ — A SERP DAS TRÊS MÃES FOI OLHADA, E A FRASE ACIMA ESTAVA ERRADA NA
   > SEGUNDA METADE.** Medir a SERP de `alicate` **não** fez a segunda categoria do Guia sair, e o motivo é
   > que a frase acima confundiu dois portões: a mãe estava em `espera_serp`, mas o que a **16.5** cobra são
   > **3 filhas no cruzamento**, e as filhas não param na SERP — param no **dado**. As cinco medições novas
   > estão em `dados/serp-das-filhas.json` (de 10 para 15) e o veredito regerado em
   > `dados/cruzamento-14-9.md`:
   >
   > | recorte | antes | agora | o que falta AGORA |
   > |---|---|---|---|
   > | `alicate` (mãe) | `espera_serp` | **`pode_nascer`** | nada nela: os dois portões abriram |
   > | `rejunte` (mãe) | `espera_serp` | **`pode_nascer`** | nada nela: os dois portões abriram |
   > | `pastilha` (mãe) | `espera_serp` | `espera_autoridade` | autoridade — 7 de 9 da SERP são loja, fabricante ou marketplace |
   > | `rejunte/cimenticio` | `sem_nenhum_dos_dois` | **`espera_dado`** | **UMA coisa: um número que a página calcule sobre os 3 itens — `liberacao_area_molhada_h`** |
   > | `alicate/torques` | `sem_nenhum_dos_dois` | `sem_nenhum_dos_dois` | SERP saiu **TOMADA** (7 de 10 lojas): este recorte **não é** o caminho, e agora está medido |
   >
   > **O QUE ISTO DEIXA PARA A PRÓXIMA EXECUÇÃO, e é uma coisa só:** `espera_serp` **ZEROU** — não há mais
   > nenhum recorte com "dado verde e SERP nunca olhada", que este arquivo chamava de *"o caso que mais
   > custou nesta ilha, porque parece passe livre"*. **Daqui para frente o que falta no Guia é DADO, não
   > busca** — e o caminho mais curto para a segunda categoria é o **`rejunte`**, não o `alicate`: a mãe já
   > passa os dois portões e a filha `rejunte/cimenticio` está a **um número** de passar (os 3 itens já
   > existem; falta `liberacao_area_molhada_h` neles, que é declaração de fabricante, o mesmo tipo de lastro
   > que a `acabamento` juntou por busca em 25/09). As outras duas filhas de `rejunte` (`acrilico`, `epoxi`)
   > têm 1 item cada e precisam de 2 mais cada uma.
   >
   > **E UMA ARMADILHA DE CONSULTA FICOU MEDIDA, porque ela muda o que se vai escrever:** a consulta crua
   > `rejunte para mosaico` cai na SERP de **obra** (o corpus de 10/09 mediu isso: Omni, Viva Decora, cálculo
   > de piso), e a consulta em forma de pergunta sobre **peça artesanal** cai numa SERP com **ZERO
   > marketplace, ZERO loja e ZERO fabricante em 10 de 10** — a mais aberta que esta ilha já mediu. São
   > **duas SERPs vizinhas**, e a frase da página decide em qual ela aterrissa. Quem escrever a página de
   > `rejunte` mira a pergunta da peça, nunca o termo cru. A margem, porém, é de **UM** resultado, e isso
   > está escrito no `motivo` da medição: 8 dos 10 respondem obra e o décimo é a biografia de uma pessoa na
   > Wikipedia — SERP rala, não SERP conquistada.
   >
   > *(O texto abaixo é de três e seis horas antes e fica sem uma palavra alterada: foi ele que mandou
   > medir, e é ele que explica por que a categoria escolhida não foi escolhida.)*
   >
   > **ESTADO EM 02/10/2026 às 13h17Z — A METADE DESTE ITEM QUE TRAVAVA O 4c SAIU, E `acabamento` É A
   > PRIMEIRA CATEGORIA DO GUIA A PASSAR A 16.5.** O ponteiro de 30/09 abaixo mediu que o 4c esperava
   > **3 filhas de nível 3 numa categoria que já tem tipos**, e nomeou o caminho mais barato:
   > `acabamento`, **a 3 itens** — 1 impermeabilizante e 2 seladores, por busca. **Coletados hoje, os
   > três**: `suvinil-seladora-para-madeira`, `coral-selador-acrilico` e `coral-resina-acrilica`.
   > `acabamento/selador` foi de 1 para 3 e `acabamento/impermeabilizante` de 2 para 3, com lastro e
   > com número calculável (`tempo_de_secagem_h` nos três seladores, `base_quimica` nos três
   > impermeabilizantes); com o verniz, **3 de 3**. `dados/filhas-do-guia.json` registra `acabamento`
   > como a única categoria que alcança as 3, e a tabela da seção 2 do `ARVORE.md` foi para
   > `10 itens | 3 de 3` — corrigida pelo portão `--conferir`, não pela mão.
   >
   > **ATUALIZADO EM 02/10/2026 às 16h2xZ — O PORTÃO DE SERP TAMBÉM ABRIU, E AGORA OS DOIS SÃO UM
   > COMANDO.** O parágrafo abaixo é de três horas antes e dizia que o de SERP era outro. Ele foi
   > **medido**: `acabamento/selador` e `acabamento/impermeabilizante` nunca tinham tido SERP olhada, e
   > as duas saíram **ABERTAS**, como a `acabamento/verniz` de 30/09 e como a mãe `acabamento`, medida
   > hoje — fórum, blog de 2010 e resposta genérica sem número, **zero marketplace**. Com isso
   > `acabamento` passa os dois portões na mãe **e** nas três filhas da 16.5: **o 4c está liberado
   > nela**, e é a primeira categoria do Guia onde isso vale.
   >
   > **E a leitura dos dois portões deixou de ser trabalho de cabeça.** A metade de SERP era prosa num
   > arquivo que o gerador preservava sem ler; agora é dado em `dados/serp-das-filhas.json`, e
   > `ferramentas/cruzamento-14-9.py` devolve **um** veredito por recorte em `dados/cruzamento-14-9.md`
   > (32 casos de autoteste, `--conferir` de pé). Quem pegar o 4c **lê o veredito, não cruza na mão.**
   >
   > **O que o cruzamento achou e nenhum dos dois arquivos mostrava:** a 16.5 conta filhas, e filha não
   > é filha no dado — é no cruzamento. A `pastilha` tem **1 filha no dado e 0 no cruzamento**, porque
   > `pastilha/vidro`, a de mais banco da ilha, tem SERP de marketplace (`espera_autoridade`). E
   > `alicate`, `pastilha` e `rejunte` — as três mães — ficaram em `espera_serp`: **dado verde e SERP
   > nunca olhada**, que é o estado que parece passe livre.
   >
   > **O QUE SOBRA ANTES DE PUBLICAR, e é UMA coisa só:** a **faixa de volume** das seis consultas
   > abertas não existe — o Planejador é do Raphael, o campo está `null` em vez de estimado, e o pedido
   > está em `dados/despachos.md` com a lista derivada. **Ela não decide se a página nasce; decide a
   > ordem da leva** (1.2-b.3). Quem publicar o 4c de `acabamento` pode publicar sem ela, e **não pode
   > estimá-la**.
   >
   > *(O parágrafo seguinte fica como estava, sem uma palavra alterada, porque foi ele que mandou medir.)*
   >
   > **O QUE ISTO ABRE, E O QUE NÃO ABRE.** Abre o portão de **DADO** do 4c. **Não** abre o de SERP: a
   > medição da 14.9 em `dados/filhas-do-guia.md` diz que as filhas publicáveis desta ilha hoje têm
   > forma de **pergunta** e não de tipo (`verniz para peça de mosaico` ABERTA, `pastilhas de vidro
   > para mosaico` TOMADA), e **`verniz` não existe em `dados/corpus-buscas.md`** — sem faixa de volume
   > medida. Quem for publicar o 4c cruza os dois, que é o que a 14.9 manda com essas palavras. Os dois
   > vereditos saem juntos ou nenhum dos dois serve.
   >
   > **E A PARTE DESTE ITEM QUE CONTINUA INTEIRA:** `base` e `apoio` seguem em ZERO SKU e seguem
   > travadas pelo **curinga** de egresso, não por decisão — as duas têm regra escrita, portão de pé e
   > bateria verde (e as duas baterias estavam **vermelhas** no `main` desde 30/09, consertadas nesta
   > execução). A lista derivada do que falta liberar está em `dados/egresso-de-fontes.md`, e segue com
   > o Raphael.

3. **A COLETA DAS CATEGORIAS VAZIAS** — *(**PONTEIRO DE 30/09/2026: A PRIMEIRA FRASE DESTE ITEM ESTÁ INCOMPLETA E ELA É A QUE TRAVAVA A FILA.** Ele diz, três linhas abaixo, que a coleta das categorias vazias "continua sendo o que destrava o bloco **4c**" — e isso foi lido por quatro execuções como "o 4c espera `base` e `apoio`", que estão presas no egresso. **Medido agora:** o 4c espera a **16.5**, que são 3 filhas de nível 3 por categoria, e ela se fecha coletando **DENTRO de uma categoria que já tem tipos**, não nas vazias. A `apoio` nem tem nível 2 nesta árvore. O caminho mais barato é **`acabamento`, a 3 itens** — 1 impermeabilizante e 2 seladores —, alcançável por **busca**, que é como a própria `acabamento` saiu de zero em 25/09. O número inteiro, recorte por recorte, com a lista de compras das sete categorias e a classificação de SERP da 14.9, está em `dados/filhas-do-guia.md`, e o portão é `ferramentas/filhas-do-guia.py`. **`base` e `apoio` continuam presas no curinga do egresso e continuam NÃO sendo o caminho do 4c.**)* — eram quatro (`alicate`, `base`, `acabamento`, `apoio`) e **restam DUAS**: a `alicate` saiu de zero em 25/09/2026 às 16h43Z (6 itens) e a `acabamento` às 19h16Z do mesmo dia (7 itens). Continua sendo o que destrava o bloco **4c**, e nenhuma coleta de cola ou de rejunte a fecha. Está medido em `dados/cobertura.json` e explicado na seção 7b do `ARVORE.md`. O canal de busca alcança; o egresso direto aos domínios de fabricante, não. **`base` e `apoio` são as duas que sobram, e nenhuma das duas tem a linha do esquema que autoriza enchê-la sem decisão nova** — a `acabamento` também não tinha, e a decisão dela está em `regras_da_categoria_acabamento` do `dados/esquema-banco.json` (versão 4), que serve de molde para as outras duas.
   > **ESTADO EM 28/09/2026 às 10h16Z — A `base` JÁ TEM A DECISÃO DE CAMPO; O QUE FALTA NELA NÃO É DECISÃO, É FRASE DE FABRICANTE.** `regras_da_categoria_base` e `ponte_do_tipo_para_o_vocabulario_base` estão escritas no esquema (**versão 5**), com portão no `validar-banco.py` e `ferramentas/mutacoes-base.py` (20 de 20, 19 só os portões novos viram). **Nenhum SKU foi coletado**, e o motivo é o CANAL e não a rede: o egresso de fabricante continua em 000, e nesta execução a busca devolveu **resumo e tradução** das páginas de painel de MDF em vez da frase do fabricante — e `literal_do_fabricante` é a viga do esquema. Está escrito em `regras_da_categoria_base.o_que_falta_para_coletar_o_primeiro_SKU`.
   >
   > **A DECISÃO ACHOU UM BURACO QUE NÃO ERA DA CATEGORIA, E SIM DO VOCABULÁRIO:** dos cinco tipos de `tipo_por_categoria.base`, só `mdf_cru` e `cimento` pousam em `vocabularios.base`; `ceramica_crua` e `isopor_estrutural` **não têm valor** e `moldura` **não é material** (é forma, e forma aqui é a F1). Dois vernizes do banco carregam `isopor` e `gesso` na frase literal do fabricante, e as duas palavras não existem no vocabulário — declaração lida e descartada em silêncio. **Acrescentar os dois valores novos é decisão do Raphael e só pode sair DEPOIS da leitura de 30/09**, porque muda o que `/materiais/qual-cola-usar-no-mosaico/` (posição 7,8) serve: a lista suspensa ganha duas opções e a contagem da página sai de 270 para 330 combinações. **Pela ordem da fila, a próxima categoria a coletar é a `apoio`** — é a única ainda sem decisão de campo nenhuma e a de menor risco de egresso, porque espátula, óculos e luva são do mesmo terreno da `alicate`, que saiu de zero por busca.

   > **ESTADO EM 28/09/2026 às 14h55Z — A `apoio` TAMBÉM JÁ TEM A DECISÃO DE CAMPO, E AGORA NENHUMA DAS
   > SETE CATEGORIAS ESTÁ SEM A SUA.** `regras_da_categoria_apoio` (o objeto `servico`),
   > `ponte_do_tipo_de_apoio_para_o_ramo` (os seis tipos divididos em ferramenta × EPI) e
   > `exigencias_de_apoio_ja_declaradas_no_banco` estão no esquema (**versão 6**), com portão no
   > `validar-banco.py` e `ferramentas/mutacoes-apoio.py` (24 de 24, as 24 só o portão novo viu).
   > **Nenhum SKU foi coletado**, e o motivo é o de sempre: `dureza_shore_a` e `norma_declarada` moram em
   > PDF de fabricante, e o egresso não abre PDF. Está escrito em
   > `regras_da_categoria_apoio.o_que_falta_para_coletar_o_primeiro_SKU`.
   >
   > **O QUE A DECISÃO ACHOU, e é o achado que vale mais que a categoria:** cinco frases de fabricante, em
   > quatro registros de três categorias, **já nomeavam um apoio** e nenhuma tinha campo para onde ir — a
   > Pastilhart escreve *"desempenadeira de borracha para não riscar"* e as 13 pastilhas do banco são de
   > vidro. E o vocabulário aponta para o lado oposto do banco: dos **seis** tipos que
   > `tipo_por_categoria.apoio` declara, **um** aparece no banco; dos **dois** termos que mais aparecem
   > (`pincel`, `rolo`), **zero** estão no vocabulário. Os dois ficam como `sem_valor_no_vocabulario` com
   > `valor_proposto` escrito, e **isto NÃO espera 30/09** (nenhuma página lê `tipo_por_categoria`): é a
   > regra de crescimento — o valor nasce com o primeiro SKU que o use.
   >
   > **E o silêncio virou número:** o ramo do EPI tem **zero** declarações em 38 registros, e a F2
   > recomenda os dois epóxis do banco. O bloco não inventou recomendação de proteção; tornou
   > `risco_declarado` obrigatório mesmo null. **O que destrava é a FISPQ do epóxi — mesmo egresso de PDF
   > que segura o primeiro SKU da `base`. Terceiro bloco seguido parando na mesma porta.**
   >
   > **Pela ordem da fila, o que sobra das categorias vazias não é mais decisão de campo: é CANAL.** As
   > duas (`base` e `apoio`) têm a regra escrita, o portão de pé e a bateria verde, e as duas esperam a
   > mesma coisa — uma frase de fabricante que esta nuvem consiga citar literalmente.
   >
   > ~~**REMEDIDO EM 29/09/2026 às 10h20Z, E O CANAL CONTINUA FECHADO**~~ — o parágrafo de 29/09 dizia que
   > `quartzolit.weber`, `tekbond.com.br`, `loctite.com.br`, `cascola.com.br` e `pastilhart.com.br`
   > *"devolvem **403 ao CONNECT**"*. **Essa frase é FALSA desde algum momento entre 29/09 e 30/09, e
   > quem a derrubou foi a 20.2.** Ela fica riscada e não apagada porque foi ela que motivou o pedido
   > que o Raphael atendeu — pela metade.
   >
   > **REMEDIDO EM 30/09/2026 às 10h22Z, E A PORTA ESTÁ PELA METADE — FALTA O CURINGA, NÃO O DOMÍNIO.**
   > Os **apex** `quartzolit.weber`, `tekbond.com.br`, `cascola.com.br` e `loctite.com.br` **estabelecem o
   > CONNECT**: o túnel devolve `HTTP/1.1 200 Connection Established` e o **servidor de verdade** responde
   > **301**, com cabeçalho de Apache e de CloudFront, data e `content-length`. Os quatro domínios
   > **entraram na lista de rede**. E o ganho é **zero**, porque os quatro redirecionam tudo para o host
   > `www.` (a Loctite para `next.henkel-adhesives.com`), que continua em `connect_rejected` por política
   > de egresso — e as **36 URLs de boletim técnico** que os bancos desta ilha citam nesses domínios estão
   > **todas** em `www.`. `pastilhart.com.br` não entrou nem no apex.
   >
   > **A 20.1 sempre mandou os dois**, `<ilha>.com.br` **e** `*.<ilha>.com.br`; o que falta é exatamente a
   > metade que serve para algo. O pedido novo é **derivado da medição**, domínio por domínio, com quem
   > exige cada um, em `dados/egresso-de-fontes.md`, e a ferramenta que o produz é
   > `ferramentas/medir-egresso.py` (`--autoteste`, 29 casos fabricados). **Enquanto o curinga não entrar,
   > nenhuma execução da Fundação tira `base` ou `apoio` do zero** — e insistir é gastar bloco para
   > reescrever o mesmo motivo, que foi o que aconteceu quatro vezes entre 26/09 e 29/09.
   >
   > **A `base` continua bloqueada por outro motivo, e ele é inteiro:** os **dez** fabricantes de painel
   > que `regras_da_categoria_base` nomeia — `dexco`, `duratex`, `guararapes`, `arauco`, `berneck`,
   > `eternit`, `brasilit`, `termotecnica`, `isoeste`, `leroymerlin` — estão em **000 no apex E no `www.`**,
   > medido nas três passadas. Nenhum deles entrou na lista. A correção acima não os alcança.
   >
   > **E A LIÇÃO, que não é sobre estes domínios:** quatro execuções escreveram "403 ao CONNECT" e a
   > quinta mediu. Medir CONNECT **não é** medir entrega: um portão que olhasse só o CONNECT diria hoje
   > "liberado" e mandaria coletar o que não há como ler; um que olhasse só o código final diria
   > "bloqueado" e esconderia que falta **uma linha**, não uma decisão. Os dois vereditos saem juntos ou
   > nenhum dos dois serve — e é por isso que a ferramenta tem o veredito
   > `liberado_mas_sem_entrega`, que nenhuma das quatro passadas anteriores tinha como escrever.
4. ~~**A LINHA DA PEÇA NA TABELA DO `ARVORE.md`**~~ — **CUMPRIDO em 28/09/2026 às 19h3xZ** (casca **1.17.0**,
   Loja **1.4.0**, manifest na revisão **47**). E o item estava **mal descrito**: dizia "é conserto de TESTE, não
   de documento", e não era — a própria seção 5 já registrava em 28/09 às 11h0xZ que o conserto não era só no
   teste, e sim uma **decisão de chave** deixada para a Fundação pela 19.2. **Escolhida a chave por caminho
   inteiro** (`loja/<slug>`), e quem decidiu foi um segundo defeito que só existe com o slug nu e que a outra
   opção não consertaria: **peça com slug de página da raiz servia a trilha daquela página** — `sobre` saía como
   `Início › Sobre`, sem o nome da peça, com o `BreadcrumbList` apontando para `/sobre/`. Com o caminho inteiro a
   colisão deixa de existir por construção. O conserto tem duas pontas e **uma** função
   (`cdm_loja_caminho_da_peca()`), e o portão da tabela tem **três pernas** — documento × código, documento ×
   `dados/pecas.json` (a cópia da seção 24) e **todas** as 5 peças da cópia × código —, porque o número de peças
   não se digita no documento: quem publica peça é a artesã. `mutacoes-arvore.py` foi de 21 para **29, 29
   reprovadas**. Detalhe inteiro no `REGISTRO.md` de 28/09 e na seção 5 do `ARVORE.md`.
   > **E UMA MUTAÇÃO PRÉ-EXISTENTE ESTAVA INERTE, achada de passagem e consertada no mesmo commit:**
   > `dois slugs com o mesmo ultimo nivel` casava com a entrada `'sobre'` escrita em uma linha, e a casca 1.16.0
   > — de algumas horas antes nesta mesma quarta — quebrou a entrada em várias. A mutação passou a se declarar
   > INVÁLIDA, que a bancada conta como "passou", e a trava dos slugs repetidos ficou sem ninguém a vendo.
   > Conferido que já estava inerte **antes** deste bloco.

5. **A ESCADA DA 25.1 SUBIU DE VERDADE, E O QUE SOBRA NELA E DE TRES DONOS DIFERENTES.**
   **ENTREGUE em 29/09/2026 as 16h17Z** (manifest e `/status` na **revisao 49**): a escada saiu de
   `1:1 · 2:5 · 3:4 · 4:28` para `1:1 · 2:5 · 3:14 · 4:18` — dez materiais de acabamento, alicate e cola
   sairam do piso da 25.2 e ganharam **ficha de produto**, com foto medida, pela Open API (25.6) e pela
   regra de casamento de `ferramentas/casar-anuncio.py`. O que impedia isto nao era falta de trabalho e
   sim falta de portao: o cabecalho dos bancos dizia, desde 25/09 e com razao, que *"ficha exige casamento
   de item, que a 25.7 proibe sem prova de que o anuncio e daquele SKU"*. **A prova passou a existir**, com
   bancada (`teste-casamento.py`, 42 afirmacoes sobre titulos reais) e bateria (`mutacoes-casamento.py`,
   17 de 17 reprovadas), e `validar-banco.py` reconfere o titulo gravado passando-o pela regra **viva**.
   Detalhe inteiro no `REGISTRO.md` de 29/09.
   > **OS 18 QUE CONTINUAM NO DEGRAU 4 SE DIVIDEM EM TRES, E SO UM TERCO E DA FUNDACAO:**
   >
   > - **TREZE sao as pastilhas, e sao do RAPHAEL.** Nao foram nem tentadas: a Shopee nao anuncia a
   >   codificacao da Glass Mosaic, e o caminho continua sendo o campo
   >   `afiliado.tipo_de_casamento: "equivalente"` descrito em `dados/links-afiliado-pendentes.md`, com a
   >   frase na tela dizendo ao leitor que o produto e equivalente e nao o exato. **E decisao, nao coleta**
   >   — e sao a maior fatia do que resta, incluindo a vitrine inteira da F1.
   > - ~~**TRES sao da Quartzolit** (...) **Consertar e COLETA** (...) **esbarra no mesmo egresso**~~ —
   >   **MEDIDO E DERRUBADO NA MESMA QUARTA, as 19h16Z, e a correcao vale mais que o item.** O batismo
   >   do fabricante **ja estava no repositorio**, dentro do proprio registro, desde 25/09: `fontes[].url`
   >   guarda o boletim tecnico, e o **NOME DO ARQUIVO** e o fabricante escrevendo o nome do produto
   >   (`BT_Borracha Liquida Elastica Quartzolit_REV110624.pdf`). **Nao dependia do egresso.** O defeito
   >   era um so — `borracha-liquida-elastica` trazia `impermeabilizante`, palavra que veio do **CAMINHO**
   >   da pagina de produto, que e a **prateleira** do fabricante e nao o nome. Corrigido com a divergencia
   >   gravada, e o registro **subiu para o degrau 3** (escada `1:1 2:5 3:15 4:17`). A regra ja era do
   >   banco: `escada_de_fontes` manda o nivel mais alto vencer, e ninguem tinha aplicado isso a
   >   `nome_comercial`. Virou portao: `ferramentas/batismo-do-fabricante.py` + `teste-batismo.py` (59
   >   afirmacoes) + `mutacoes-batismo.py` (14 de 14), esquema **versao 8**.
   >   **O QUE SOBRA DA QUARTZOLIT SAO DOIS, e nao e coleta de nome:** `protetor-para-fachadas` e
   >   `fundo-selador` tem o nome **certo**, so em minusculas, e a caixa nao foi conferida de proposito —
   >   a unica fonte deles e a pagina de produto e o batismo chega pelo **SLUG**, que soletra as palavras
   >   e perde a tipografia. Capitalizar dali e palpite com cara de declaracao do fabricante. O que os
   >   segura no degrau 4 e a **Shopee**, nao o nome: nenhuma das chaves identificou um anuncio so.
   >   **Nao invente o nome comercial** — inventa-lo e a mesma familia do numero de tela digitado.
   >   **E a licao maior, que nao e sobre a Quartzolit:** quatro execucoes anotaram "esbarra no egresso"
   >   sem abrir a fonte que estava em casa. A **20.2** manda retestar bloqueio herdado antes de
   >   respeita-lo, e isso vale para bloqueio herdado de **documento** tanto quanto do `ESTADO.md`.
   > - **DOIS sao retentativa barata, e sao da FUNDACAO.** `cortag-torques-azulejista-corte-curvo` (as
   >   chaves devolvem o anuncio de corte RETO, e so duas ofertas voltam da chave larga — vale tentar uma
   >   chave nova, escrita para o anuncio e nao para a busca do site — **TENTADO em 29/09 as 19h2xZ com
   >   quatro chaves novas, e a resposta e que a Shopee NAO anuncia este produto: "cortag corte curvo" e
   >   "torques corte curvo" devolvem a torques de MOSAICO, que ja e outro registro deste banco, e casar
   >   as duas seria a armadilha 5 da 25.7. Nao e chave ruim; e catalogo que nao tem o item**) e
   >   `cascola-pl500-adesivo-de-montagem`
   >   (o anuncio diz `Cola **Adesiva** Montagem`, o registro diz `**Adesivo** de Montagem`, e a trava do
   >   nome comercial nao conhece genero — **REMEDIDO em 29/09 as 19h2xZ e o diagnostico do genero esta
   >   INCOMPLETO**: existe anuncio com o genero certo, `Adesivo de Montagem Monta e Fixa 360g PL500 -
   >   CASCOLA`, e ele cai pela palavra **`Interior`** e pela marca repetida dentro do `nome_comercial`,
   >   nao pelo genero. E o `nome_comercial` **nao e defeito**: ele e identico ao slug da propria pagina
   >   do fabricante (`cascola-adesivo-de-montagem---pl500-interior`), que e a unica fonte deste registro.
   >   Entao aqui nao ha nome a consertar; ha uma chave a escrever ou nada a fazer). **O que NAO vale e afrouxar a trava para o Cascola passar:**
   >   isso e criterio dobrado para caber no dado que veio (1.2-b.4), e a trava existe porque sem ela um
   >   `Selador PU30` entrou como `fundo selador` no ensaio deste mesmo bloco. Se for mexer, mexa na
   >   CHAVE ou no `nome_comercial`, com fonte — nunca na regua.
   >
   > **E o que este item deixa desbloqueado para quem vier:** a mesma ferramenta
   > (`ferramentas/coletar-shopee.py`) sobe o degrau de **qualquer** registro novo que nascer no degrau 4,
   > sem codigo novo — `--ensaio` mostra o que ela faria sem tocar no banco. Ela e o caminho normal de todo
   > item daqui em diante, nao um mutirao de uma vez.

**1. CORPUS DE BUSCAS.** `dados/corpus-buscas.md` com os três clusters (materiais/ferramentas · peças prontas · aprender), faixa, concorrência, CPC e a classificação de SERP por consulta (aberta / tomada / armadilha). A base já está na memória; complete com autocomplete e buscas relacionadas. Não depende de infraestrutura.

**2. ESPECIFICAÇÃO DAS DUAS FERRAMENTAS.** `dados/especificacao-calculadoras.md` + `dados/constantes.json`:
- **F1 Calculadora de pastilhas e rejunte** — entrada: forma da peça (cilindro/vaso, placa, esfera, tampo redondo), medidas, tamanho da pastilha (1×1, 2×2, 2,5×2,5 cm, tessela irregular), junta; saída: área, quantidade com sobra, gramas de rejunte e de cola, tabela pré-renderizada com 12 peças típicas.
- **F2 Seletor de cola e rejunte** — entrada: base (cerâmica, vidro, MDF, cimento, plástico, parede), material da pastilha, ambiente (interno/externo/molhado); saída: tipo de adesivo (PVA, silicone, PU, argamassa ACII/ACIII, epóxi), rejunte compatível, cura. Constante só com fonte de fabricante (Quartzolit, Tekbond, Loctite, Cascola) e data. Sem fonte, `pendente` e fora de fórmula publicada.

**3. MODELO DO BANCO.** Três entidades, todas com `imagem` desde já: **MATERIAL** (categoria, tipo, medida, material, embalagem, `afiliado.programa`/`afiliado.url` vazios até a Sentinela preencher) · **PEÇA** (CPT `peca` no WordPress, cadastrada pela artesã no painel `/atelie/`: nome, técnica, base, medidas, peso, cores, preço, disponibilidade, prazo, fotos — nunca inventada) · **TÉCNICA** (bizantino, direto, indireto, opus).

**3b. CASCA DO SITE** — só depois que o WordPress existir. Seção 6 do contrato com a paleta acima. Páginas: início, loja, materiais, como-fazer, sobre, contato, divulgação de afiliados. Logo: ver regra no topo. **Cabeçalho CLARO (papel `#FFFFFF`) e rodapé escuro, miolo branco** — *esta linha dizia "cabeçalho e rodapé pretos", que é o mundo anterior a 11/09/2026 e contradizia a regra do topo deste arquivo, o `DESIGN.md` e o `VOZ.md`: o wordmark dentro do logo é vinho `#69030C` e some no preto, e foi isso que sumiu com o logo em 11/09. Corrigido pelo Pente Fino em 14/09/2026.*

**4. FERRAMENTAS**, cada uma com JSON-LD, tabela pré-renderizada, resposta antes da explicação, procedência na frase e vitrine (4e) desde a primeira. **A ordem é F2 e depois F1** — quem mandou foi o bloco 1, e a razão está no `dados/especificacao-calculadoras.md`: quem busca cola está com o vaso na mão e a cola errada no carrinho.

- **F2 — ENTREGUE e no ar em 11/09/2026**, em `/materiais/qual-cola-usar-no-mosaico/` (snippet `clubedomosaico-f2.php` **v1.1.0**, casca 1.5.0, manifest na revisão 12). Primeira ferramenta e primeira página de nível 3 da ilha. A resposta é servida pelo SERVIDOR — o formulário é um GET para a própria página e não existe uma linha de decisão em JavaScript —, a elegibilidade é recomputada das declarações dos fabricantes pelas regras do `dados/esquema-banco.json`, e o estado com parâmetro sai com `noindex, follow` e canonical para o endereço limpo. O que mede isso é `ferramentas/teste-f2.php` (69 afirmações, varrendo os 45 estados de cola e os 60 de rejunte, um processo cada) e `ferramentas/mutacoes-f2.py`.
- **F1 — ENTREGUE e no ar em 12/09/2026**, em `/materiais/quantas-pastilhas-para-mosaico/` (snippet `clubedomosaico-f1.php` **v1.1.0**, casca **1.6.0**, manifest na revisão 12). Segunda ferramenta e segunda URL de nível 3. A geometria (área por forma, com o cone pela **geratriz**) e a contagem pelo passo são aritmética da ilha e não dependem de banco; os gramas saem da fórmula publicada pela Quartzolit com o coeficiente **lido do banco**, e a ferramenta **recusa** calcular para acrílico e epóxi — a correção do bloco 3c, na tela. A régua do rejunte é a da F2, chamada daqui em vez de reescrita. Mede isso `ferramentas/teste-f1.php` (67 afirmações, régua aritmética própria, um processo por estado, varrendo forma × caquinho, folga × tipo, sobras, espessuras, lugares e as bordas) e `ferramentas/mutacoes-f1.py` (27 de 27). Desde 12/09 a prestação de contas do rejunte tem portão próprio nas duas ferramentas: `ferramentas/teste-prestacao-rejunte.php` e `ferramentas/mutacoes-prestacao.py` (despacho da Sentinela de 12/09).
  **O que ela custou e vale ser lido antes do próximo bloco:** a página nasceu **404** com o Sync dizendo revisão 10 e seis itens aplicados. A casca só remontava a estrutura quando a **versão dela** mudava, e o filtro `cdm_paginas` — criado na 1.5.0 justamente para a ferramenta se registrar sozinha — ficava inerte. A F2 escapou porque nasceu junto com a 1.5.0. Casca **1.6.0**: a chave de remontagem virou a versão **mais** um resumo do mapa de páginas. **Toda ferramenta ou página nova daqui em diante nasce sozinha depois do Sync** — e o portão 21b do `teste-casca.php` mede o mecanismo, nunca a versão.

**4c. FICHAS DE CATEGORIA DE MATERIAL** — /materiais/pastilhas, /alicates, /colas, /rejuntes, /bases, /acabamento: comparativo, "qual escolher para quê", vitrine. É a primeira leva que vai ao índice junto com F1 e F2.

**4d. LOJA** — ver DESPACHO de 10/09 acima: cadastro de peças é área da artesã no WordPress (snippet de CPT `peca`), não `dados/pecas.json`. Coleções por uso (/loja/centro-de-mesa, /loja/presentes, /loja/jardim) e por técnica listam as peças publicadas. Antes de existir peça cadastrada, as coleções ficam com estado vazio honesto ("em breve"), nunca com peça inventada.

**5. TUTORIAIS-ÂNCORA**, 12: vaso, cachepot, tampo de mesa, quadro, espelho, mandala, filtro de barro, parede, número de casa, colar, bizantino, iniciante. Cada um com lista de materiais (Guia) e "prefere pronto?" (Loja). Marcar `revisao_tecnica: pendente` até a mãe do Raphael revisar.

**5b. MALHA**, em levas de 5 a 10 guiadas por indexação. Página só nasce com 3 itens de banco reais e um número calculado (seção 9).

**6. FEED DE PRODUTO** para Google Merchant Center (listagens gratuitas) a partir do CPT `peca` — snippet que serve `/feed-produtos.xml`. Só quando houver peça publicada.

**7. LISTA DE PROSPECÇÃO DO WIDGET** (F1 incorporável): escolas e ateliês de mosaico, blogs de artesanato, lojas de material sem conteúdo. `publicar: false`.

## Específico desta ilha
- O dado que é o produto da ilha: a **compatibilidade cola × base × ambiente** e a **quantidade por peça**. Errar aí faz a peça descolar ou faltar material — é a confiança que separa a ilha da lojinha.
- Programas de afiliado: **Shopee** (conta única do Arquipélago; Sub_id 1 = `clubedomosaico`, Sub_id 2 = código da página: `F1`, `F2`, `GUIA`, `GPASTILHAS`, `GALICATES`, `GCOLAS`, `TVASO`… — *a forma com hífen que ficava aqui (`G-PASTILHAS`, `G-ALICATES`, `G-COLAS`, `T-VASO`) é **recusada pela própria Shopee**: a seção 25.7 do `ARQUIPELAGO.md` mediu em 16/09/2026 que hífen e sublinhado dentro de um `sub_id` devolvem `[11001] Params Error : invalid sub id`, e esta mesma linha já tinha sido corrigida em 14/09 só na metade do Mercado Livre. O `GUIA` está aqui porque é o código que o banco desta ilha já usa em 13 registros de alicate. Corrigido pelo Pente Fino em 28/09/2026*) e **Mercado Livre** (etiqueta `clubedomosaico<codigo>`, tudo junto e em minúsculas: `clubedomosaicof1`, `clubedomosaicof2` — *a forma com hífen que ficava aqui é recusada pelo painel do ML, medido em 13/09/2026; ver seção 7 do `ARQUIPELAGO.md`. Corrigido pelo Pente Fino em 14/09/2026*). Amazon só com tráfego.
- Enquanto falta infraestrutura: blocos 1, 2 e 3 não dependem de site. Não invente peça para preencher a Loja.

## DESPACHO DO RAPHAEL — 12/09/2026, 18h20 BRT — O ATELIÊ TEM DE ESTAR DE PÉ AMANHÃ

> **CUMPRIDO em 12/09/2026 23h20Z, e VERIFICADO no ar** — os cinco itens do corte
> saíram, o e-mail de acesso foi enviado às **23h13m23s Z**, e o fechamento inteiro
> está em `dados/despachos.md`. O texto original fica abaixo porque a 18.4 manda:
> despacho fechado nunca é apagado.
>
> **A metade do portão que a Fundação NÃO pode cumprir, e por quê:** a senha da
> artesã não existe em lugar nenhum a que a nuvem tenha acesso — o snippet a gera
> aleatória e a descarta sem imprimir, e o que chega a ela é um link na caixa dela.
> Não há como entrar como `artesa`, e fabricar um jeito seria quebrar a única coisa
> que protege a conta de uma pessoa de verdade. A metade da **janela de 360 px** foi
> cumprida num Chromium (91 medições, `teste-navegador-atelie.mjs`), e foi ela que
> achou os botões de foto com 38 px. O que resta é humano: confirmar a chegada do
> e-mail na Hotmail e o dedo dela na tela.
>
> **Para a próxima execução:** não há mais despacho aberto nesta ilha. A option
> `cdm_whatsapp` está vazia e é o primeiro item da fila, de uma linha; depois o
> adendo 3 inteiro (`lead_peca`), que era o corte de hoje.

Ele vai à casa dos pais **no domingo, 13/09**, e quer ensinar a própria mãe a entrar no site e cadastrar as peças dela. É a primeira vez que alguém de fora da máquina vai usar o que a gente construiu, e é a mãe dele. **Isto fura tudo** (seção 18.1: despacho aberto do Raphael vence qualquer rotação).

### O CORTE — o que entra hoje e o que NÃO entra
O bloco 4d inteiro não cabe numa noite, e tentar tudo é a forma mais segura de não entregar nada. **Entregue este mínimo, inteiro e funcionando; o resto do 4d continua na fila para depois de domingo.**

**ENTRA (nesta ordem, e cada peça só depois da anterior estar de pé):**
1. **CPT `peca`** e o papel `artesa`, com as capacidades da especificação (só as próprias peças, `upload_files`), e o bloqueio duplo do wp-admin.
2. **O usuário da artesã e o e-mail de acesso** — login `artesa`, e-mail `mina196@hotmail.com`, senha aleatória descartada e `retrieve_password` disparado, com o e-mail HTML em português, o logo e o botão único "Criar minha senha e entrar". **Este item é o que precisa estar feito mais cedo**, porque o e-mail tem de chegar hoje e ele quer poder conferir antes de sair de casa. Escreva no `ESTADO.md` a hora exata do envio.
3. **`/atelie/` — login e tela inicial**: formulário de login com a cara da ilha, "Olá, <nome>", botão grande **Nova peça**, e a lista das peças em cartões com Editar e Publicar/Pausar.
4. **Formulário de peça, uma tela só**, em português simples: título · descrição · **fotos (várias de uma vez, miniaturas, a primeira é a capa)** · preço · pronta entrega ou sob encomenda + prazo · medidas · base · técnica · coleção. Salvar rascunho e Publicar. **Tem de funcionar no CELULAR** — ela vai fotografar e cadastrar do telefone, e é assim que ele vai ensinar amanhã.
5. **A página pública da peça**: fotos, título, preço, medidas, disponibilidade, botão de WhatsApp, `Product`+`Offer`, breadcrumb. E `/loja/` listando o que estiver publicado.

**NÃO ENTRA HOJE — e não é esquecimento, é escolha:** o formulário "Verificar disponibilidade" e o CPT `lead_peca` (adendo 3), o feed do Merchant Center, as páginas de técnica, os textos editoriais das coleções, "peças parecidas" e a malha completa da peça. Tudo isso volta à fila depois de domingo. **Se faltar tempo, corte de baixo para cima nesta lista de 1 a 5, nunca pelo meio.**

### O PORTÃO, que aqui vale mais que o de sempre
Antes de dar por pronto: entre em `/atelie/` como `artesa`, **numa janela de 360 px de largura**, cadastre uma peça de teste com 3 fotos, publique, abra a página pública, volte, pause e apague. Se qualquer passo exigir saber o que é WordPress, **não está pronto** — ela nunca viu um painel de CMS, e o objetivo é que ela não precise ver.

### O que escrever no `ESTADO.md` ao fechar
A hora do envio do e-mail para `mina196@hotmail.com`, o que dos cinco itens saiu, o que ficou de fora, e **uma frase que o Raphael possa ler no domingo de manhã dizendo se ele pode ou não ensinar a mãe hoje**. Se não deu, diga que não deu — ele prefere saber antes de chegar lá do que descobrir na frente dela.

## DESPACHO DO RAPHAEL — 14/09/2026 — A ARTESÃ USOU O ATELIÊ, E ACHOU QUATRO COISAS
### FECHADO ÀS 21h17Z DE 14/09/2026 — os quatro itens saíram às 11h18Z e a página do Picassiete, que era o que sobrava, foi ao ar e foi conferida

**A mãe do Raphael recebeu o e-mail, criou a senha, entrou e cadastrou a primeira
peça do Arquipélago** — "Quadro flores do campo", quatro fotos, R$ 500, pronta
entrega. O ateliê funcionou de ponta a ponta com uma pessoa de verdade. Os quatro
itens que ela encontrou usando foram cumpridos e verificados no ar em 14/09/2026
(ateliê 1.3.0, loja 1.2.0, casca 1.9.2, manifest na revisão 30, `/status` com revisão 30); o que
cada um era, o que estava errado e como foi medido está no `REGISTRO.md` desta
execução. **Um resumo de uma linha por item, e só para não voltarem a eles:**

1. **O 404 ao publicar — CUMPRIDO, e a causa NÃO era a hipótese do despacho.** A
   regra de reescrita estava de pé (`/loja/quadro-flores-do-campo/` respondia 200
   antes de qualquer conserto). Era **colisão de nome**: o painel carregava o id em
   `?peca=`, e `peca` é o tipo de conteúdo, registrado com `query_var` — para o
   núcleo `/atelie/?peca=24` é "a peça de slug 24", que não existe. O parâmetro
   virou `cdm_peca`. **Atingia SETE voltas do painel, não só publicar.** A faixa de
   "Peça publicada!" com "Ver no site" e "Cadastrar outra peça" está no lugar do
   404. Medido no ar: `/atelie/?cdm_peca=999999` responde 200.
2. **"Escolha" — CUMPRIDO.** Toda lista do painel abre com
   `<option value="" disabled hidden selected>Selecione…</option>`. Coleção e
   técnica ganharam `required`, com frase do painel e não do navegador; o botão de
   rascunho ganhou `formnovalidate`, senão guardar o que ela digitou passaria a
   depender de ela ter decidido a coleção. No servidor a régua já existia.
3. **Picassiete — CUMPRIDO na lista.** A rota pública `/v1/loja` dizia `tecnica: 4` e
   agora diz **5**. O que faltava não era a linha: era a **versão da Loja**, que é
   quem manda criar os termos. Trincadís fica. A distinção entre os dois está na
   ajuda do campo. **A página `/tecnicas/Picassiete/` NÃO nasceu — veja abaixo.**
4. **O carrossel — CUMPRIDO, com código nosso.** Miniaturas quadradas por
   `aspect-ratio`, foto grande em 4:5, setas de 44 px com `aria-label`, ampliar em
   `<dialog>` nativo com X, `Esc` e clique fora, e zoom por `transform`. Zero
   biblioteca, zero busca em JavaScript, tudo sobre o HTML já servido. Os tokens
   nasceram no `DESIGN.md` antes do código, como a 22.6 manda.

**O QUINTO ITEM — a página do Picassiete — SAIU ÀS 21h17Z DE 14/09/2026, e o
despacho está FECHADO.** Conferido pela 18.4, abrindo a URL no ar e não o
repositório: `https://clubedomosaico.com.br/como-fazer/o-que-e-mosaico-picassiete/`
responde 200, manifest na revisão 34, `/status` na 34 em UM disparo com 12
aplicados, e `ferramentas/conferir-tecnica-no-ar.py` aprova com 23 afirmações
sobre o HTML servido — inclusive a comparação do endereço canônico com o mesmo
endereço sem cache, que é a trava do cache do hospedeiro.

**O ENDEREÇO NÃO É O QUE O DESPACHO PEDIU, e a diferença tem regra por trás.**
Você escreveu `/tecnicas/Picassiete/`; a página nasceu em
`/como-fazer/o-que-e-mosaico-picassiete/`. Dois motivos, nenhum de gosto: a
seção 16.1 do contrato proíbe página solta na raiz desde 11/09 (só home, sobre,
contato, divulgação de afiliados e privacidade moram lá), e o slug é a **consulta
que a pessoa digita** — é assim que as duas ferramentas desta ilha já vivem. A
categoria `/como-fazer/tecnicas/` só nasce com três filhas (16.5) e mover a URL
depois de a página posicionar é proibido pela 12.1, então o endereço de hoje
pendura na mãe que já existe. Está tudo na `ARVORE.md`, seção 4b.

**E O QUE DUAS EXECUÇÕES TINHAM DADO COMO IMPOSSÍVEL ERA ERRO DE LEITURA, NÃO
FALTA DE DADO.** As execuções de 11h18Z e 18h45Z de 14/09 responderam que a
página não podia nascer, cada uma com número na mão, e os **três** portões que
elas mediram decidiam errado: um contava caco de prato (que não tem fabricante)
quando o que a página recomenda é a **cola** do caco — são cinco, com link e
declaração datada; outro cobrava a 16.5 de uma página que nasce filha direta; e
o terceiro dizia que "nenhum número autoriza leva nova", que é o **oposto** do
que a seção 21.1 manda para ilha abaixo do piso. Esse terceiro virou regra nova
do Arquipélago (21.8), porque é a segunda ilha a lê-lo ao contrário.

**O que a página entrega, e é o que faltava na fila da Escola:** a resposta de
"com o que colar caquinho de louça" nas 45 combinações de superfície e lugar,
servida no HTML e recalculada da declaração dos fabricantes a cada
carregamento — 11 delas dizendo, com todas as letras, que não há resposta. E ela
se **recusa** a responder o rejunte, dizendo a causa que mediu.

**A taxonomia `tecnica` continua `public => false`**, e agora por uma razão que
não é mais o portão de dado: é o orçamento de rastreamento (decisão 4 do snippet
da Loja, 12/09). A página da técnica não é o arquivo da taxonomia — é página de
conteúdo, escrita e medida uma a uma.

**E O QUE SÓ UMA PESSOA PODE MEDIR, que fica escrito como o que falta e nunca como
conferido:** o **dedo dela na galeria nova**, num telefone. A Fundação mediu o HTML
servido, as marcas do `wpautop`, os `aria-label`, a proporção das fotos e as
âncoras das miniaturas; **ninguém tocou a tela**. Mesma metade humana do bloco do
ateliê, e pela mesma razão.

**A consequência boa que o despacho previu ACONTECEU:** `dados/pecas.json` nasceu
com a peça de verdade dentro (seção 24). O campo `gerado_em` da rota fica de fora da
cópia de propósito — com ele dentro, toda passada da ronda viraria um commit, e a
24.2 manda commitar só quando o JSON mudou.
## ESCLARECIMENTO DO RAPHAEL — 14/09/2026 — TRINCADÍS FICA; PICASSIETE É ADIÇÃO
O trincadís é o mosaico tradicional de caquinho, quebrado com torquês. Nunca foi para sair da lista.
O Picassiete usa louça quebrada (pratos, xícaras) misturada ao caquinho. É técnica própria, entrou como `picassiette`.
Observação registrada para decisão futura: o campo "técnica" hoje mistura MÉTODO (direto, indireto) com ESTILO (bizantino, trincadís, Picassiete). São dois eixos diferentes, e a artesã pode marcar um e achar que marcou o outro. Não mexer agora; anotar como dívida de modelagem.
Grafia definida pelo Raphael em 14/09/2026: **Picassiete**, palavra única, sem hífen. A chave interna continua `picassiette`; só o rótulo visível mudou.
