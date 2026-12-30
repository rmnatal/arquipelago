<?php
/**
 * RODAMETRIA — CASCA (bloco 3b da fila do PROMPT.md)
 *
 * Identidade, estrutura e o MOLDE DE CONVERSAO da secao 32 do ARQUIPELAGO.md,
 * em um lugar so. Esta e a PRIMEIRA revisao desta ilha que publica alguma
 * coisa: a revisao 1 do manifest existia de proposito com os tres grupos
 * vazios, para provar o canal sem nada em risco.
 *
 * O QUE ESTA CASCA DECIDE, E POR QUE AQUI E NAO EM CADA SNIPPET (32.6-b):
 * "o que se repete entre paginas (ordem dos blocos, carrossel de compra, barra
 * fixa do rodape, <details>) vira componente da CASCA, reaproveitado por todas
 * as ferramentas, em vez de ser reescrito em cada snippet". Entao a caixa de
 * resultado, a dobra, o cartao de compra, o carrossel e a barra fixa do
 * telefone moram aqui, e a 32.5-c cobra que as regras de telefone do molde
 * alcancem toda familia de pagina POR SELETOR — por isso as classes do molde
 * sao `rdm-molde-*` e nenhuma folha de ferramenta redecora a caixa do molde.
 *
 * TRES REGRAS DA SECAO 8 QUE ESTE ARQUIVO OBEDECE DE PROPOSITO:
 *   1. Toda funcao de nivel superior dentro de if ( ! function_exists() ).
 *   2. NADA de <script> dentro do que um shortcode devolve: o WordPress roda os
 *      filtros do the_content sobre o retorno e troca && por &#038;&#038;,
 *      matando o script inteiro. Todo JS desta ilha sai no wp_footer.
 *   3. Texto de tela sai acentuado, e caminho de arquivo do repositorio nunca
 *      aparece na pagina (32.4: texto de bastidor da fabrica e proibido).
 *
 * Tokens: ilhas/rodametria/DESIGN.md e a lei (secao 22.6). Nenhuma cor, fonte
 * ou escala nasce aqui sem estar la.
 */

/* 1.16.0 (06/11/2026) — as tres regras de PARAGRAFO da F3 ganharam `body.rdm`, por
   32.5-d: sem o prefixo elas perdem por especificidade para `body.rdm p` e a pagina
   serve a margem da generica. MEDIDO pelo portao de pixel no ar: `.rdm-f3-convite`
   declarava var(--rdm-e5) e a pagina servia 16px onde o molde pedia 24px.

   1.15.0 (06/11/2026) — O BLOCO DE COMPRA NAO SERVE MAIS A MESMA FRASE DUAS VEZES.
   Com a vitrine vazia ele imprimia o paragrafo de ESCOPO e o da CAUSA, e quando a
   ferramenta nao tem o que vender os dois sao a mesma coisa. MEDIDO NO AR: a home,
   que foi ao ar hoje de manha, servia o paragrafo de 230 caracteres DUPLICADO —
   `rdm-molde-compra-escopo` e `rdm-molde-compra-vazio` identicos. Nenhum portao via,
   porque nenhum comparava os dois ENTRE SI: cada um, sozinho, e a frase certa. E a
   familia do bloco de compra da F2 em 29/10, que dizia a mesma coisa tres vezes.

   1.14.0 (06/11/2026) — a folha ganhou as classes da F3 (os tres grupos da 3.2, a
   ressalva sourced da 3.4, a frase de lista vazia e o convite para a F2). Elas moram
   AQUI e nao no snippet da F3 porque e a casca que imprime o <style>, desde a 32.4-b
   de 04/11 — e porque CSS de ferramenta espalhado pelos snippets foi o que fez a folha
   servir 23 comentarios de bastidor em toda pagina.

   1.13.0 (06/11/2026) — O AVISO DE JAVASCRIPT DESLIGADO VIROU COMPONENTE DAQUI
   (`rodametria_casca_noscript()`), e o seletor dele deixou de ser `.rdm-f1-noscript`
   para ser `.rdm-noscript`. A causa: a 32.1-b nasceu hoje de manha com a F1, a F1
   ganhou o aviso e a F2 NAO — a regra foi aplicada na pagina que a descobriu e nao
   viajou para a irma, que e a 32.5-c ao pe da letra. Com o componente aqui,
   ferramenta nova nasce dentro do conserto, sem ninguem se lembrar dele; e o nome
   do seletor deixou de prender uma familia do molde a UMA pagina.

   1.9.0 (04/11/2026) — DUAS COISAS, e as duas sao de item de despacho da ronda
   de 04/11.

   (1) A SEGUNDA METADE DA 32.5-d: 24 regras do molde passaram a carregar
   `body.rdm` no seletor. Elas DECLARAVAM margem, respiro e corpo e perdiam, em
   silencio, para `body.rdm p` e `body.rdm h2` — inclusive o bloco de telefone
   inteiro, escrito em 29/10 para comprar pixel e que nunca valeu um pixel.
   Medido: 48 px dentro do cartao, logo acima do botao que a 32.5 mede. O
   comentario longo esta junto das regras, e a trava nasceu na mesma passada
   dentro de `conferir-32-5-no-navegador.mjs`.

   (2) O `dateModified`: a casca passou a servir um no `WebPage` com a data que a
   propria pagina publica, pendurada por FILTRO (`rodametria_data_da_pagina`).
   Antes disto a ilha cujo produto e "o preco de hoje" tinha ZERO ocorrencia de
   `dateModified` e de `datePublished` em todo o JSON-LD das 9 URLs. */
/* 1.45.3 (18/12/2026) — AS TRES MARCAS DE FATIA DA HOME, E NENHUMA LINHA DE
   CODIGO MUDOU. O que entrou foram COMENTARIOS `rodametria:fatia inicio` em
   volta dos tres trechos que so a home usa — a constante da fatia do banco da
   F2, o ajudante que a le e o filtro guardado por `'inicio' !== $slug`. Eles
   dizem ao `regras/fatias_de_codigo.py` que aquele codigo desenha UMA pagina, e
   com isso a mudanca de 17/12 deixou de datar as outras seis. O sha do CODIGO
   desta casca nao mudou nesta passada, e e isso que faz as seis voltarem a
   publicar a data que elas de fato tem. */
if ( ! defined( 'RODAMETRIA_CASCA_VERSAO' ) ) {
	define( 'RODAMETRIA_CASCA_VERSAO', '1.46.1' );
}

/* ---------------------------------------------------------------------------
 * O TITULO DO ANUNCIO QUE PROMETE HABILITACAO VAI ENTRE ASPAS, PORQUE ALI A
 * PALAVRA E DA LOJA (16/11/2026)
 *
 * MEDIDO NO AR as 10h4xZ de 16/11/2026, em `/veiculos/moto-eletrica/`, revisao
 * 95, pelo portao `conferir-no-ar.py`: SEIS afirmacoes sobre habilitacao sem
 * nenhuma das oracoes de recusa desta ilha. Nenhuma delas foi escrita por nos —
 * sao DOIS titulos que a loja devolveu para a chave `moto eletrica adulto`,
 * `(...) Painel Led - SEM CNH` e `(...) Adulto Sem Cnh Bluetooth Re`, servidos
 * no nome do cartao, na celula da tabela e no `name` do `ItemList`.
 *
 * E O PORTAO ESTA CERTO: do lado de fora, o elemento que serve o titulo ao lado
 * da nossa prosa ("declara watt, sem dizer se e nominal ou de pico", "Ver na
 * Shopee") e uma unica cadeia, e nela a pagina PARECE afirmar que a moto
 * dispensa habilitacao — que e a unica coisa que o "Especifico desta ilha" do
 * `PROMPT.md` chama de risco de mandar alguem para a rua sem habilitacao.
 *
 * A LICENCA NAO FOI INVENTADA AQUI: ela e o mecanismo que esta ilha ja tem.
 * `_so_dentro_de_citacao` da regua de afirmacao de tela absolve o token que
 * esta DENTRO de aspas — curvas ou retas —, e a home desta ilha ja cita um
 * titulo de anuncio assim desde 06/11. O que faltava era o titulo CHEGAR
 * entre aspas na pagina de produto.
 *
 * POR QUE SO O TITULO QUE CARREGA O TOKEN, e nao todo titulo: aspas em todo
 * nome de anuncio seria tipografia mais uniforme e reescreveria o texto SERVIDO
 * das duas paginas que ja estao indexadas, uma delas a de 673 mil buscas/mes,
 * sem ganho medido — e a 12.1 manda nao trabalhar texto de pagina cujo sinal
 * ainda se espera. As aspas aqui nao sao enfeite: elas marcam a promessa como
 * palavra da loja, e e exatamente onde a loja a fez que elas aparecem.
 *
 * ELA MORA NA CASCA, E NAO NO SNIPPET DE PRODUTO, porque quem serve o nome sao
 * DOIS arquivos (o cartao aqui, a tabela e o `ItemList` la) e porque a 32.5-c
 * desta fabrica e literal: regra que nao viaja para as irmas e a doenca que
 * este molde ja pagou tres vezes. Ilha irma que colher titulo com esta promessa
 * ganha o conserto no dia em que copiar a casca.
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rodametria_casca_nome_de_anuncio' ) ) {
/**
 * O nome do anuncio como ele vai para a tela: entre aspas quando promete
 * habilitacao, cru quando nao promete.
 *
 * @param string $nome O titulo COLHIDO, letra por letra.
 * @return string
 */
function rodametria_casca_nome_de_anuncio( $nome ) {
	$nome = (string) $nome;
	if ( '' === trim( $nome ) ) {
		return $nome;
	}
	$abre  = json_decode( '"“"' );
	$fecha = json_decode( '"”"' );
	/* JA ENTRE ASPAS NAO GANHA OUTRO PAR: aspas sobre aspas e a familia do
	   numero contado duas vezes, e a regua de citacao le o par de fora. */
	$aspas = array( '"', "'", $abre, $fecha,
		json_decode( '"‘"' ), json_decode( '"’"' ) );
	$primeiro = mb_substr( trim( $nome ), 0, 1 );
	if ( in_array( $primeiro, $aspas, true ) ) {
		return $nome;
	}
	/* OS TOKENS SAO OS DA REGUA, sem acento, e a comparacao e sem acento pelo
	   mesmo motivo que a 32.4-e: o ar serve a palavra COM acento e comparar
	   cadeia crua deixa passar a mesma palavra com o traje de cima. */
	$sem_acento = $nome;
	if ( function_exists( 'iconv' ) ) {
		$convertido = @iconv( 'UTF-8', 'ASCII//TRANSLIT', $nome );
		if ( false !== $convertido && '' !== $convertido ) {
			$sem_acento = $convertido;
		}
	}
	$agulha = strtolower( $sem_acento );
	foreach ( array( 'cnh', 'habilitac', 'habilitad' ) as $t ) {
		if ( false !== strpos( $agulha, $t ) ) {
			return $abre . $nome . $fecha;
		}
	}

	return $nome;
}
}

/**
 * O ID DO ITEM DE DADOS, EXATAMENTE COMO ELE ESTA NO manifest.json.
 *
 * Quem grava a option e o Sync, e a chave dele e `rodametria_dados_` mais
 * `sanitize_key( $item['id'] )` — e sanitize_key PRESERVA hifen. Entao o nome
 * da option e FATO EXTERNO a este arquivo: ele sai do id do manifest, nunca de
 * um nome digitado aqui.
 *
 * A PRIMEIRA VERSAO DESTA CASCA DIGITOU `f2_respostas`, com sublinhado, e o
 * conferir-no-ar.py a pegou na primeira passada, as 10h4xZ de 29/10/2026: o
 * Sync gravou `rodametria_dados_f2-respostas`, a casca pediu
 * `rodametria_dados_f2_respostas`, get_option devolveu false e a pagina caiu no
 * estado degradado honesto — sem erro de PHP, sem linha vermelha no log do Sync
 * e com as tres linhas da revisao 2 dizendo `ok`. E a familia do "resumo verde
 * nao e entrega" da 20.4, num andar abaixo: aqui o desembarque ACONTECEU e o
 * que falhou foi a leitura dele.
 */
if ( ! defined( 'RODAMETRIA_ID_DADOS_F2' ) ) {
	define( 'RODAMETRIA_ID_DADOS_F2', 'f2-respostas' );
}

/* O NOME DA FATIA DO BANCO DA F2 DE QUE A HOME E FEITA (17/12/2026, 19h2xZ).
 *
 * A home nao serve o banco da F2: ela serve QUATRO numeros dele —
 * `compra.total_registros_veiculos`, a QUANTIDADE de cartoes de `compra.vitrine`
 * e as duas metades de `tabela.total_*` — contados em
 * `rodametria_casca_home_html()`. De preco, faixa, mediana e ordem de cartao ela
 * nao imprime um byte, e preco e o que mais anda naquele banco.
 *
 * O NOME E A UNICA COISA QUE VIAJA DO GERADOR PARA CA. As chaves da fatia sao
 * declaradas em `FATIAS`, no `ferramentas/gerar-f2.py`, que grava a data pronta
 * em `fatias_mudaram_em`; aqui a casca LE e nunca recorta o banco de novo (20.7).
 * O `teste-selo-de-geracao.py` confere que as duas pontas dizem a MESMA palavra. */
/* rodametria:fatia inicio — o nome da fatia do banco da F2, lido so pelo filtro da home */
if ( ! defined( 'RODAMETRIA_CASCA_FATIA_F2' ) ) {
	define( 'RODAMETRIA_CASCA_FATIA_F2', 'contagens_de_banco_vitrine_e_tabela' );
}
/* rodametria:fim-da-fatia inicio */

/* O BANCO DA DATA DO CODIGO (23/11/2026, segunda metade do item 2 do despacho da
   ronda deste dia). Ele e compilado do `mudou_em` por item do `manifest.json`
   por `ferramentas/gerar-datas-de-codigo.py`, e esta aqui como BANCO e nao como
   leitura do manifest por um motivo que o proprio despacho nomeou: **a casca nao
   le o manifest** — ela le as options que o Sync grava, e o Sync so grava item de
   dado com `publicar: true`. Dado que o snippet le e dado publicavel; logo, para
   a data do codigo alcancar a tela, ela tinha de virar dado. */
if ( ! defined( 'RODAMETRIA_ID_DADOS_CODIGO' ) ) {
	define( 'RODAMETRIA_ID_DADOS_CODIGO', 'datas-de-codigo' );
}

/* ===========================================================================
 * 1. O MAPA DAS PAGINAS
 *
 * Uma entrada por pagina da ilha, e e deste mapa que saem o menu, a trilha, o
 * <title>, a description e o BreadcrumbList. Pagina nova entra pelo filtro
 * 'rodametria_paginas', de dentro do proprio snippet dela — e foi assim que a
 * F2 entrou, sem esta casca saber o nome dela.
 *
 * `description` diz O QUE A PAGINA RESPONDE, na voz do VOZ.md, e NUNCA carrega
 * numero digitado: numero de tela nasce contado (secao 8). Quando a pagina quer
 * numero na description, ela o passa pelo filtro com o numero ja derivado.
 * ======================================================================== */

if ( ! function_exists( 'rodametria_casca_paginas' ) ) {
function rodametria_casca_paginas() {
	$mapa = array(
		'inicio' => array(
			'nome'        => 'Início',
			'titulo'      => 'Rodametria — os três números antes de comprar um elétrico',
			'tipo'        => 'website',
			'no_menu'     => false,
			/* O ROTULO DO MENU, E ELE EXISTE PORQUE A F1 NAO TINHA NOME NO
			   CABECALHO DE PAGINA NENHUMA (medido no ar as 19h4xZ de
			   09/11/2026, no navegador desta nuvem, nas 10 URLs).
			   O menu servia TRES itens — `Autonomia` (F2), `Carga maxima` (F3)
			   e `Veiculos` — e a F1, que e a ferramenta principal desta ilha e
			   mora NA HOME, nao aparecia em nenhum deles: `rodametria_casca_nav_html()`
			   pulava o slug `inicio` por literal, com o proprio mapa declarando
			   `no_menu => false` LOGO ACIMA. Duas declaracoes do mesmo fato, uma
			   delas lida por ninguem — a familia da 20.7 (*"subir uma constante
			   que ninguem le e rastro, nao mecanismo"*).
			   `nome` continua `Inicio` porque e dele que sai a TRILHA da 16.3
			   (`Inicio > Veiculos > ...`); o menu nomeia o que a ferramenta
			   ENTREGA, no mesmo padrao das irmas. */
			'menu_rotulo' => 'Categoria e placa',
			'pai'         => null,
			/* ITENS 5 E 2 DO DESPACHO DE 30/10/2026, NA MESMA FRASE.
			   O 5: tinha 161 caracteres no HTML servido, um acima do teto de 160.
			   O 2: o "com o seu peso" saiu da pergunta de KM, porque a F2 nao faz
			   essa conta. O peso ficou onde ele e de verdade — no "se aguenta
			   voce", que e a F3 e compara carga maxima. 149 agora, contados. */
			/* TROCADA EM 06/11/2026, NO DESEMBARQUE DA F1, E O MOTIVO E DE
			   HONESTIDADE E NAO DE SEO. A frase anterior prometia, em primeiro
			   lugar, *"se precisa de CNH"* — e a F1, que agora OCUPA a primeira
			   tela desta pagina, e literal sobre nao responder isso: a Resolucao
			   996/2023 nao tem artigo nenhum sobre habilitacao, e a pagina diz
			   com todas as letras que nao vai afirmar nem que dispensa nem que
			   exige. Descricao que promete o que a primeira tela recusa e a
			   pagina se desdizendo na propria aba do navegador, e e a mesma
			   familia do item 2 do despacho de 30/10 (*"o peso saiu da promessa
			   porque a F2 nao faz essa conta"*).
			   O que ela promete agora e o que a ferramenta entrega: a CATEGORIA
			   e a PLACA, as duas saindo do texto lido. 147 caracteres, contra o
			   teto de 160 que o portao de ar cobra. */
			'description' => 'Potência, velocidade e acelerador decidem se o seu elétrico é '
				. 'bicicleta, autopropelido ou ciclomotor — e a categoria é o que diz se ele '
				. 'pede placa.',
		),
	);

	/**
	 * Cada ferramenta e cada guia acrescenta a propria entrada aqui, de dentro
	 * do snippet dela. A casca nao conhece o nome de nenhuma por antecipacao —
	 * e por isso que ela nao precisa ser editada quando a ilha cresce.
	 */
	$mapa = apply_filters( 'rodametria_paginas', $mapa );

	return is_array( $mapa ) ? $mapa : array();
}
}

if ( ! function_exists( 'rodametria_casca_slug_atual' ) ) {
function rodametria_casca_slug_atual() {
	if ( is_front_page() ) {
		return 'inicio';
	}
	$id = get_queried_object_id();
	if ( ! $id ) {
		return '';
	}
	$slug = get_post_field( 'post_name', $id );

	return is_string( $slug ) ? $slug : '';
}
}

/**
 * A URL de um slug do mapa.
 *
 * A BUSCA E PELA META `_rodametria_id`, E NAO POR CAMINHO. `get_page_by_path()`
 * casa o caminho INTEIRO, entao no dia em que a arvore da 16.1 ganhou um nivel
 * — `/veiculos/patinete-eletrico/` — ele passou a devolver nulo para o slug da
 * filha, e `rodametria_casca_link()` faz link vazio virar texto sem reclamar:
 * a pagina ficaria no ar, orfa, com a mae apontando para texto morto e nenhum
 * portao vermelho. A meta e gravada por `garantir_pagina()` em toda pagina
 * desta ilha e nao muda quando a pagina ganha pai.
 */
if ( ! function_exists( 'rodametria_casca_url_do_slug' ) ) {
function rodametria_casca_url_do_slug( $slug ) {
	if ( 'inicio' === $slug ) {
		return home_url( '/' );
	}
	$achadas = get_posts( array(
		'post_type'   => 'page',
		'post_status' => 'publish',
		'meta_key'    => '_rodametria_id',
		'meta_value'  => $slug,
		'numberposts' => 1,
	) );
	if ( $achadas ) {
		return get_permalink( $achadas[0] );
	}
	/* Pagina que exista sem a meta (criada a mao) continua achavel pelo caminho. */
	$p = get_page_by_path( $slug, OBJECT, 'page' );
	if ( $p && 'publish' === $p->post_status ) {
		return get_permalink( $p );
	}

	return '';
}
}

/**
 * Link so sai se a pagina EXISTIR e estiver publicada. O motivo esta na secao
 * 16: link interno para URL que da 404 custa mais do que link que falta, e a
 * cicatriz de "o hub apontando para uma pagina que nao existe" e de 08/09/2026
 * na Robometria. Quem nao existe ainda simplesmente nao aparece no menu.
 */
if ( ! function_exists( 'rodametria_casca_link' ) ) {
function rodametria_casca_link( $slug, $rotulo = '' ) {
	$url = rodametria_casca_url_do_slug( $slug );
	if ( '' === $url ) {
		return '';
	}
	$mapa   = rodametria_casca_paginas();
	$rotulo = '' !== $rotulo ? $rotulo : ( isset( $mapa[ $slug ]['nome'] ) ? $mapa[ $slug ]['nome'] : $slug );

	return '<a href="' . esc_url( $url ) . '">' . esc_html( $rotulo ) . '</a>';
}
}

/* ===========================================================================
 * 2. A MARCA — simbolo V9 e assinatura H1, aprovados em 27/10/2026
 *
 * O DESIGN.md manda: "o simbolo nunca perde detalhe. Em qualquer tamanho do
 * cabecalho vai o desenho completo (raios, manetes, garfo, risquinhos da
 * roda)". Entao o SVG do cabecalho e o mesmo logo.svg da pasta da ilha, inteiro
 * — so o favicon (<= 32 px) simplifica.
 * ======================================================================== */

if ( ! function_exists( 'rodametria_casca_simbolo_svg' ) ) {
function rodametria_casca_simbolo_svg( $altura = 44, $negativo = false ) {
	$tinta  = $negativo ? '#FFFFFF' : '#13212B';
	$verde  = $negativo ? '#3FC08E' : '#0A6B4C';
	$miolo  = $negativo ? '#13212B' : '#FFFFFF';
	$largura = (int) round( $altura );

	$svg  = '<svg class="rdm-simbolo" viewBox="0 0 120 120" width="' . (int) $largura . '" height="' . (int) $altura . '"'
		. ' role="img" aria-label="Rodametria" focusable="false" xmlns="http://www.w3.org/2000/svg">';
	/* asas em pena, tres de cada lado */
	for ( $i = 0; $i < 3; $i++ ) {
		$y  = 34 + ( $i * 11 );
		$cx = 22 - ( $i * 3 );
		$svg .= '<path d="M' . $cx . ' ' . $y . ' q14 -7 26 0 q-13 5 -26 0 z" fill="' . esc_attr( $tinta ) . '" opacity="0.9"/>';
		$svg .= '<path d="M' . ( 120 - $cx ) . ' ' . $y . ' q-14 -7 -26 0 q13 5 26 0 z" fill="' . esc_attr( $tinta ) . '" opacity="0.9"/>';
	}
	/* raios verdes saindo do farol — onze, como o DESIGN.md manda */
	for ( $i = 0; $i < 11; $i++ ) {
		$ang = -90 + ( ( $i - 5 ) * 13 );
		$r1  = 23;
		$r2  = 32;
		$x1  = 60 + $r1 * cos( deg2rad( $ang ) );
		$y1  = 40 + $r1 * sin( deg2rad( $ang ) );
		$x2  = 60 + $r2 * cos( deg2rad( $ang ) );
		$y2  = 40 + $r2 * sin( deg2rad( $ang ) );
		$svg .= '<line x1="' . round( $x1, 1 ) . '" y1="' . round( $y1, 1 ) . '" x2="' . round( $x2, 1 )
			. '" y2="' . round( $y2, 1 ) . '" stroke="' . esc_attr( $verde ) . '" stroke-width="2.4" stroke-linecap="round"/>';
	}
	/* guidao com manoplas e manetes */
	$svg .= '<path d="M30 48 h60" stroke="' . esc_attr( $tinta ) . '" stroke-width="5" stroke-linecap="round" fill="none"/>';
	$svg .= '<path d="M28 48 h6 M86 48 h6" stroke="' . esc_attr( $tinta ) . '" stroke-width="9" stroke-linecap="round"/>';
	$svg .= '<path d="M36 52 l-6 5 M84 52 l6 5" stroke="' . esc_attr( $tinta ) . '" stroke-width="3" stroke-linecap="round"/>';
	/* painel com tela verde */
	$svg .= '<rect x="50" y="38" width="20" height="13" rx="2.5" fill="' . esc_attr( $tinta ) . '"/>';
	$svg .= '<rect x="53" y="41" width="14" height="7" rx="1" fill="' . esc_attr( $verde ) . '"/>';
	/* coluna e garfo */
	$svg .= '<path d="M60 51 v30" stroke="' . esc_attr( $tinta ) . '" stroke-width="6" stroke-linecap="round"/>';
	$svg .= '<path d="M60 81 l-9 10 M60 81 l9 10" stroke="' . esc_attr( $tinta ) . '" stroke-width="4" stroke-linecap="round"/>';
	/* para-lama */
	$svg .= '<path d="M46 92 q14 -10 28 0" stroke="' . esc_attr( $tinta ) . '" stroke-width="3.4" fill="none" stroke-linecap="round"/>';
	/* roda com tres risquinhos */
	$svg .= '<circle cx="60" cy="100" r="13" fill="none" stroke="' . esc_attr( $tinta ) . '" stroke-width="5"/>';
	$svg .= '<path d="M60 92 v6 M53 104 l5 -3 M67 104 l-5 -3" stroke="' . esc_attr( $tinta ) . '" stroke-width="2" stroke-linecap="round"/>';
	/* farol com centro verde */
	$svg .= '<circle cx="60" cy="40" r="7.5" fill="' . esc_attr( $tinta ) . '"/>';
	$svg .= '<circle cx="60" cy="40" r="3.6" fill="' . esc_attr( $verde ) . '"/>';
	$svg .= '<circle cx="60" cy="40" r="1.4" fill="' . esc_attr( $miolo ) . '"/>';
	$svg .= '</svg>';

	return $svg;
}
}

if ( ! function_exists( 'rodametria_casca_assinatura_html' ) ) {
function rodametria_casca_assinatura_html( $negativo = false ) {
	$na_home = is_front_page();
	$dentro  = rodametria_casca_simbolo_svg( 44, $negativo )
		. '<span class="rdm-marca-texto">'
		. '<span class="rdm-marca-nome">RODAMETRIA</span>'
		. '<span class="rdm-marca-linha">MOBILIDADE ELÉTRICA</span>'
		. '</span>';

	$classe = 'rdm-marca' . ( $negativo ? ' rdm-marca-negativa' : '' );

	if ( $na_home && ! $negativo ) {
		return '<span class="' . esc_attr( $classe ) . '">' . $dentro . '</span>';
	}

	return '<a class="' . esc_attr( $classe ) . '" href="' . esc_url( home_url( '/' ) ) . '">' . $dentro . '</a>';
}
}

/* ===========================================================================
 * 3. CABECALHO, MENU E RODAPE
 *
 * Menu hamburguer no celular e padrao fixo do Arquipelago (secao 6): os links
 * existem no HTML servido, sao <a href> de verdade dentro de <nav>, o botao e
 * <button> com aria-expanded e aria-controls, e o teclado funciona. O JS que
 * abre e fecha sai no wp_footer, nunca aqui.
 * ======================================================================== */

/**
 * O ROTULO DE UM ITEM DE MENU: `menu_rotulo` vence `nome`, e `nome` vence o slug.
 *
 * Os dois campos existem porque servem a DUAS superficies com exigencias
 * diferentes: `nome` e o degrau da trilha da 16.3 (`Inicio > Veiculos > ...`),
 * onde a home tem de se chamar `Inicio`; o menu nomeia o que a pagina ENTREGA,
 * no padrao das irmas (`Autonomia`, `Carga maxima`). Sem a separacao, consertar
 * um lado estraga o outro — e foi por nao ter onde escrever o rotulo do menu que
 * a home ficou fora dele por literal, de 29/10 a 09/11/2026.
 */
if ( ! function_exists( 'rodametria_casca_rotulo_de_menu' ) ) {
function rodametria_casca_rotulo_de_menu( $slug, $p ) {
	if ( is_array( $p ) && isset( $p['menu_rotulo'] ) && '' !== $p['menu_rotulo'] ) {
		return $p['menu_rotulo'];
	}
	if ( is_array( $p ) && isset( $p['nome'] ) && '' !== $p['nome'] ) {
		return $p['nome'];
	}

	return (string) $slug;
}
}

if ( ! function_exists( 'rodametria_casca_nav_html' ) ) {
function rodametria_casca_nav_html() {
	$mapa  = rodametria_casca_paginas();
	$itens = array();
	/* QUEM DECIDE E O CAMPO `no_menu`, E SO ELE. Antes de 09/11/2026 esta
	   linha trazia tambem `'inicio' === $slug`, e o literal VENCIA o campo: a
	   home declarava `no_menu => false` e ficava fora do menu de qualquer jeito.
	   Nesta ilha a home E a pagina da F1, entao o literal escondia do menu a
	   ferramenta principal — e o campo que dizia o contrario nao era lido por
	   ninguem. `teste-menu-da-casca.php` passa a provar que ele e lido. */
	foreach ( $mapa as $slug => $p ) {
		if ( ! empty( $p['no_menu'] ) ) {
			continue;
		}
		$url = rodametria_casca_url_do_slug( $slug );
		if ( '' === $url ) {
			continue;
		}
		$atual  = ( $slug === rodametria_casca_slug_atual() );
		$itens[] = '<li><a href="' . esc_url( $url ) . '"'
			. ( $atual ? ' aria-current="page"' : '' ) . '>'
			. esc_html( rodametria_casca_rotulo_de_menu( $slug, $p ) ) . '</a></li>';
	}

	$html  = '<nav class="rdm-nav" aria-label="Navegação principal">';
	$html .= '<button class="rdm-nav-botao" type="button" aria-expanded="false" aria-controls="rdm-nav-lista">';
	$html .= '<span class="rdm-nav-barras" aria-hidden="true"></span><span>Menu</span></button>';
	$html .= '<ul class="rdm-nav-lista" id="rdm-nav-lista">' . implode( '', $itens ) . '</ul>';
	$html .= '</nav>';

	return $html;
}
}

if ( ! function_exists( 'rodametria_casca_cabecalho_html' ) ) {
function rodametria_casca_cabecalho_html() {
	return '<header class="rdm-cabecalho"><div class="rdm-faixa">'
		. rodametria_casca_assinatura_html()
		. rodametria_casca_nav_html()
		. '</div></header>';
}
}

if ( ! function_exists( 'rodametria_casca_remissao_dos_numeros' ) ) {
/**
 * A DECISAO DO CREDITO COMO FUNCAO PURA: entra "a pagina serviu a secao?", sai o
 * pedaco de frase. Separada do registro de proposito — assim a decisao se
 * exercita nos dois mundos sem WordPress e sem rede, que e o que a secao 8 manda
 * e o que um `static` dentro da funcao nunca deixaria fazer no mesmo processo.
 */
function rodametria_casca_remissao_dos_numeros( $servido ) {
	return $servido ? 'citadas em “Como sabemos”' : 'que ela cita';
}
}

if ( ! function_exists( 'rodametria_casca_como_sabemos_servido' ) ) {
/**
 * ESTA PAGINA SERVIU A SECAO "Como sabemos"? — o registro que o credito do
 * rodape consulta (medido no ar em 04/12/2026 as 13h2xZ).
 *
 * O DEFEITO QUE ELA EXISTE PARA FECHAR, medido nas 12 URLs do sitemap servido:
 * a ultima linha do rodape dizia, em TODA pagina, *"Os numeros desta pagina vem
 * das fichas e das medicoes citadas em `Como sabemos`"* — e a secao `Como
 * sabemos` so existe em SETE delas. Nas outras CINCO
 * (`/sobre/`, `/contato/`, `/divulgacao-de-afiliados/`, `/privacidade/` e
 * `/para-lojas/`) o rodape mandava o leitor a uma secao que a pagina nao tem.
 * As cinco TEM a procedencia dos numeros, com outro nome — `De onde vem cada
 * numero`, `De onde saem os numeros deste bloco`, `Como estas afirmacoes sao
 * conferidas` —, entao o que estava errado nao era a pagina: era o rodape
 * afirmar o NOME de uma secao que ele nao sabia se estava ali.
 *
 * E O MOLDE DO CONSERTO JA ESTAVA NESTA MESMA FUNCAO, poucas linhas abaixo: a
 * remissao do criterio de ordem (item 4 do despacho de 11/11/2026) ja nasce
 * assim — *"O LINK SO SAI SE A PAGINA EXISTIR ... e a frase continua inteira e
 * verdadeira sem ele"*. Esta e a mesma regra aplicada a linha vizinha.
 *
 * POR QUE UM REGISTRO E NAO UM CAMPO DECLARADO: campo em JSON dizendo quais
 * paginas tem a secao e a SEGUNDA copia da declaracao, e ela envelhece calada
 * no dia em que um snippet trocar o titulo (20.7). Quem marca e o CODIGO QUE
 * EMITE a secao — `rodametria_casca_dobra()` quando o titulo e esse, e a F1 no
 * `<h2>` que ela imprime a mao. Snippet novo que esqueca de marcar cai na frase
 * generica, que e VERDADEIRA em toda pagina: o lado seguro do erro.
 *
 * O QUE FOI RECUSADO, dito para ninguem o reinventar: fazer o rodape nomear a
 * secao de procedencia DE CADA pagina (`De onde vem cada numero` e as outras).
 * Seria mais preciso e exigiria declarar QUAL das dobras de cada pagina e a
 * procedencia — um campo novo em dois arquivos de dado, que e exatamente a
 * segunda copia que o paragrafo acima recusa.
 *
 * A ORDEM FUNCIONA PORQUE O RODAPE E O ULTIMO: ele sai da `template_part` do
 * tema de blocos, renderizada DEPOIS do conteudo, ou do `wp_footer` na
 * prioridade 20 — nos dois caminhos o miolo da pagina ja foi montado, e e o
 * miolo que marca. Medido no ar depois do desembarque desta passada, nas 12.
 */
function rodametria_casca_como_sabemos_servido( $marcar = false ) {
	static $servido = false;
	if ( $marcar ) {
		$servido = true;
	}

	return $servido;
}
}

if ( ! function_exists( 'rodametria_casca_rodape_html' ) ) {
function rodametria_casca_rodape_html() {
	$ano   = (int) current_time( 'Y' );
	$links = array();
	foreach ( rodametria_casca_paginas() as $slug => $p ) {
		if ( 'inicio' === $slug ) {
			continue;
		}
		$l = rodametria_casca_link( $slug );
		if ( '' !== $l ) {
			$links[] = '<li>' . $l . '</li>';
		}
	}

	$html  = '<footer class="rdm-rodape"><div class="rdm-faixa">';
	$html .= '<div class="rdm-rodape-marca">' . rodametria_casca_assinatura_html( true ) . '</div>';
	if ( $links ) {
		$html .= '<ul class="rdm-rodape-links">' . implode( '', $links ) . '</ul>';
	}
	/* O RODAPE PAROU DE DECLARAR O CRITERIO DE ORDEM — item 4 do despacho de
	   11/11/2026, e esta era a TERCEIRA copia da mesma declaracao, servida em
	   TODA pagina da ilha: `quem decide a ordem e o que o fabricante declara`.
	   Ela era a mais errada das tres — a ordem da vitrine sai das vendas que a
	   propria loja declarou na busca medida e, no empate, do preco menor; o
	   fabricante nao entra nela. O criterio tem UM dono (a tupla
	   `CHAVES_DE_ORDEM` de ferramentas/gerar-vitrine-de-produto.py, que e de
	   onde sai tambem a chave que ordena), e a pagina que presta contas dele e
	   a `/divulgacao-de-afiliados/`. Aqui fica a REMISSAO, com link: o rodape
	   nao repete o criterio, ele diz onde ele esta escrito.

	   O LINK SO SAI SE A PAGINA EXISTIR: `rodametria_casca_link()` devolve vazio
	   quando nao existe, e a frase continua inteira e verdadeira sem ele — o
	   mesmo desenho da remissao da F2 para a F3. */
	$onde_esta_a_ordem = rodametria_casca_link( 'divulgacao-de-afiliados',
		'na página que explica como este site ganha dinheiro' );
	$html .= '<p class="rdm-rodape-aviso">A Rodametria participa de programas de afiliados: '
		. 'quando você compra pelos links desta página, a gente recebe uma comissão da loja, '
		. 'sem mudar o preço para você. Isso nunca muda a ordem das recomendações, e o critério '
		. 'que decide essa ordem está escrito '
		. ( '' !== $onde_esta_a_ordem ? $onde_esta_a_ordem
			: 'na página que explica como este site ganha dinheiro' ) . '.</p>';
	/* O CREDITO SO NOMEIA A SECAO QUANDO A PAGINA A SERVIU — ver
	   `rodametria_casca_como_sabemos_servido()` para o numero que pagou esta
	   linha (5 das 12 URLs nomeavam uma secao ausente). Sem a secao, a frase diz
	   o mesmo em prosa e continua verdadeira: as cinco paginas sem `Como
	   sabemos` CITAM a procedencia dos numeros, cada uma com o nome dela. */
	$onde_estao_os_numeros = rodametria_casca_remissao_dos_numeros(
		rodametria_casca_como_sabemos_servido() );
	$html .= '<p class="rdm-rodape-creditos">© ' . $ano . ' Rodametria · Os números desta página vêm '
		. 'das fichas e das medições ' . $onde_estao_os_numeros . ', com a data de cada leitura.</p>';
	$html .= '</div></footer>';

	return $html;
}
}

/**
 * Em tema de blocos o rodape e uma template part renderizada DENTRO do fluxo do
 * conteudo. Trocar a saida dela aqui e o que impede os dois rodapes empilhados —
 * a cicatriz esta escrita na casca da Robometria.
 */
if ( ! function_exists( 'rodametria_casca_rodape_impresso' ) ) {
function rodametria_casca_rodape_impresso( $marcar = false ) {
	static $impresso = false;
	if ( $marcar ) {
		$impresso = true;
	}

	return $impresso;
}
}

add_filter( 'render_block', function ( $conteudo, $bloco ) {
	if ( is_admin() || ( defined( 'REST_REQUEST' ) && REST_REQUEST ) ) {
		return $conteudo;
	}
	$nome = isset( $bloco['blockName'] ) ? $bloco['blockName'] : '';

	if ( 'core/site-title' === $nome || 'core/site-logo' === $nome ) {
		return rodametria_casca_assinatura_html();
	}
	if ( 'core/navigation' === $nome ) {
		return rodametria_casca_nav_html();
	}
	/* A tagline padrao do WordPress e residuo do tema. */
	if ( 'core/site-tagline' === $nome ) {
		return '';
	}
	/* DOIS <h1> POR PAGINA, medido no ar as 10h5xZ de 29/10/2026 na primeira
	   passada do portao: o tema de blocos imprime o post_title como <h1> e o
	   shortcode da pagina imprime o H1 dela. Quem sai e o do TEMA, porque o da
	   pagina e o que a 32.1 poe na ordem certa (depois da trilha, antes da
	   promessa) e o que a 32.3 protege como SEO que nao muda. H1 duplicado nao
	   da erro em lugar nenhum: so uma afirmacao que CONTA o ve. */
	if ( 'core/post-title' === $nome ) {
		return '';
	}
	if ( 'core/template-part' === $nome ) {
		$parte = isset( $bloco['attrs']['slug'] ) ? $bloco['attrs']['slug'] : '';
		if ( 'footer' === $parte || 'rodape' === $parte ) {
			rodametria_casca_rodape_impresso( true );

			return rodametria_casca_rodape_html();
		}
		if ( 'header' === $parte || 'cabecalho' === $parte ) {
			return rodametria_casca_cabecalho_html();
		}
	}

	return $conteudo;
}, 10, 2 );

add_action( 'wp_footer', function () {
	if ( rodametria_casca_rodape_impresso() ) {
		return;
	}
	rodametria_casca_rodape_impresso( true );
	echo rodametria_casca_rodape_html(); // markup proprio, escapado campo a campo
}, 20 );

/* ===========================================================================
 * 4. TRILHA (breadcrumb) E JSON-LD
 *
 * A 32.3 e explicita: trilha, BreadcrumbList, JSON-LD, title, H1 e URL NAO
 * mudam com o molde de conversao — sao SEO e ficam iguais. Entao os dois moram
 * aqui, numa funcao so, e toda pagina os recebe de graca.
 * ======================================================================== */

if ( ! function_exists( 'rodametria_casca_cadeia_da_trilha' ) ) {
function rodametria_casca_cadeia_da_trilha( $slug ) {
	$mapa   = rodametria_casca_paginas();
	$cadeia = array();
	$visto  = array();
	while ( '' !== $slug && isset( $mapa[ $slug ] ) && ! isset( $visto[ $slug ] ) ) {
		$visto[ $slug ] = true;
		array_unshift( $cadeia, $slug );
		$slug = isset( $mapa[ $slug ]['pai'] ) && $mapa[ $slug ]['pai'] ? $mapa[ $slug ]['pai'] : '';
	}
	if ( ! $cadeia || 'inicio' !== $cadeia[0] ) {
		array_unshift( $cadeia, 'inicio' );
	}

	return $cadeia;
}
}

if ( ! function_exists( 'rodametria_casca_trilha_html' ) ) {
function rodametria_casca_trilha_html() {
	$slug = rodametria_casca_slug_atual();
	if ( '' === $slug || 'inicio' === $slug ) {
		return '';
	}
	$mapa   = rodametria_casca_paginas();
	$cadeia = rodametria_casca_cadeia_da_trilha( $slug );
	$partes = array();
	$ultimo = count( $cadeia ) - 1;
	foreach ( $cadeia as $i => $s ) {
		$nome = isset( $mapa[ $s ]['nome'] ) ? $mapa[ $s ]['nome'] : $s;
		if ( $i === $ultimo ) {
			$partes[] = '<li><span aria-current="page">' . esc_html( $nome ) . '</span></li>';
			continue;
		}
		$url      = rodametria_casca_url_do_slug( $s );
		$partes[] = '<li>' . ( '' === $url
			? esc_html( $nome )
			: '<a href="' . esc_url( $url ) . '">' . esc_html( $nome ) . '</a>' ) . '</li>';
	}

	return '<nav class="rdm-trilha" aria-label="Trilha"><ol>' . implode( '', $partes ) . '</ol></nav>';
}
}

/* ---------------------------------------------------------------------------
 * A DATA QUE A PAGINA PUBLICA, PARA A CAMADA QUE O GOOGLE E AS IAs LEEM
 * (item 2 do despacho da ronda de 04/11/2026)
 *
 * O DEFEITO MEDIDO: ZERO ocorrencia de `dateModified` e ZERO de `datePublished`
 * em todo o JSON-LD das 9 URLs desta ilha — numa ilha cujo produto E "o preco
 * de hoje". As paginas diziam a data em PROSA ("os 16 anuncios que a gente
 * conferiu em 04/11/2026") e a camada estruturada nao dizia nada. E a familia da
 * 25.9: **chave ausente nao declara nada**, e aqui a chave ausente era o sinal
 * de frescor da ilha que recoleta preco.
 *
 * POR QUE FILTRO E NAO UM CAMPO DA CASCA: a casca nao sabe, e nao pode saber, de
 * que dado cada pagina e feita. Quem sabe e o snippet que a renderiza — a F2 sai
 * de `f2-respostas.json`, as duas de produto saem da vitrine, as quatro da 16.1
 * saem de `paginas-institucionais.json`. Entao cada snippet PENDURA a sua data
 * neste filtro, pelo proprio slug, como a 20.7 ja faz com a versao do snippet
 * carregado. A casca NAO inventa data: sem ninguem pendurando, o no nao sai, e o
 * portao de ar REPROVA a pagina — o contrario (cair no `date()` do servidor)
 * publicaria "modificada hoje" em pagina que nao muda desde 30/10, que e
 * exatamente a mentira que um sinal de frescor pode contar.
 *
 * E A DATA VEM DO MESMO CAMPO QUE A PROSA USA, nunca de uma segunda declaracao:
 * a licao da 20.7 e literal — "duas declaracoes do mesmo fato comecam iguais e
 * so uma sobe". A pagina da bicicleta diz `colhido_em_br` na tela e serve
 * `colhido_em` no JSON-LD: o mesmo campo, dois formatos.
 * ------------------------------------------------------------------------- */
if ( ! function_exists( 'rodametria_casca_data_da_pagina' ) ) {
function rodametria_casca_data_da_pagina( $slug = null ) {
	$slug = ( null === $slug ) ? rodametria_casca_slug_atual() : $slug;
	if ( '' === $slug ) {
		return '';
	}
	$data = apply_filters( 'rodametria_data_da_pagina', '', $slug );
	$data = is_string( $data ) ? trim( $data ) : '';

	/* AAAA-MM-DD ou nada. Data mal formada e pior que data ausente: ela entra no
	   dado estruturado e o buscador a le como quiser. */
	return rodametria_casca_data_valida( $data ) ? $data : '';
}
}

if ( ! function_exists( 'rodametria_casca_data_valida' ) ) {
/** AAAA-MM-DD, e so. Mora numa funcao porque tres lugares a perguntam. */
function rodametria_casca_data_valida( $data ) {
	return is_string( $data )
		&& 1 === preg_match( '/^[0-9]{4}-[0-9]{2}-[0-9]{2}$/', trim( $data ) );
}
}

if ( ! function_exists( 'rodametria_casca_data_mais_recente' ) ) {
/**
 * A COMPOSICAO DO FILTRO DA DATA PASSA A SER O **MAIS RECENTE** E NAO O PRIMEIRO
 * (23/11/2026, item 2 do despacho da ronda deste dia).
 *
 * O QUE ESTAVA ERRADO, e nao era o dado: era a FORMA DE COMPOR. Cada snippet
 * pendurava a sua data no filtro com a guarda `if ( '' !== $data ) return
 * $data;` — ou seja, **o primeiro a responder vencia**, e os outros se calavam.
 * Isso responde "de que dado esta pagina foi feita" e NAO a pergunta que o
 * `dateModified` faz, que e *"quando esta pagina mudou pela ultima vez"*. Pagina
 * feita de DOIS bancos muda quando o mais novo dos dois muda, e com o
 * primeiro-vence ela publica a data do outro.
 *
 * MEDIDO NO AR EM 23/11/2026, e a home e o caso: ela servia
 * `dateModified: 2026-11-11`, que e o `gerado_em` do banco da F1 (prioridade 9,
 * que roda primeiro **de proposito** — o comentario do filtro da F1 diz isso com
 * todas as letras). E no MESMO HTML ela imprime numeros contados do banco da F2,
 * cujo `gerado_em` era **2026-11-18** — sete dias depois. A pagina afirmava ao
 * Google ser mais velha do que o conteudo que estava servindo.
 *
 * A REGRA, EM UMA FRASE: a data de uma pagina e a MAIS RECENTE entre as datas de
 * tudo de que ela e feita. Nenhum snippet decide sozinho; cada um CONTRIBUI a
 * data da sua parte e esta funcao escolhe. "Um fato, uma fonte" (20.7) continua
 * valendo no outro eixo — cada data sai de UM campo, nunca de prosa paralela.
 *
 * E ELA VALIDA OS DOIS LADOS ANTES DE COMPARAR, porque AAAA-MM-DD compara como
 * TEXTO e e exatamente isso que faz a comparacao ser barata — e e tambem o que
 * faria uma cadeia mal formada VENCER o maximo e depois ser descartada pelo
 * validador do fim, deixando a pagina SEM data. Data invalida aqui nao vence,
 * nao contamina e nao apaga a boa: ela e ignorada.
 */
function rodametria_casca_data_mais_recente( $data, $minha ) {
	$data  = rodametria_casca_data_valida( $data ) ? trim( $data ) : '';
	$minha = rodametria_casca_data_valida( $minha ) ? trim( $minha ) : '';
	if ( '' === $minha ) {
		return $data;
	}
	if ( '' === $data ) {
		return $minha;
	}

	return ( $minha > $data ) ? $minha : $data;
}
}

/* rodametria:fatia inicio — o ajudante que le a fatia do banco da F2, chamado so pelo filtro da home */
if ( ! function_exists( 'rodametria_casca_data_da_fatia_f2' ) ) {
/**
 * A data da FATIA do banco da F2 de que a home e feita, ou `''`.
 *
 * Ela e LIDA de `fatias_mudaram_em`, gravado por `ferramentas/gerar-f2.py` no
 * gesto em que o banco e escrito. Aqui nao se recorta banco e nao se calcula
 * data: so se le a que ja esta pronta.
 *
 * E A FALTA DO CAMPO NAO CAI NO `gerado_em` DO BANCO. Banco sem a fatia, ou
 * fatia declarada como `null` — que e "nao sabido", a resposta que o gerador da
 * quando a fatia nasce sem ter mudado naquele gesto —, nao contribui data
 * nenhuma, e a home segue publicando a data do banco da F1 e a do codigo. Cair
 * no selo do banco seria voltar exatamente ao defeito, e calado, que e pior.
 * `null` nao vira data: e a mesma disciplina do filtro da data do codigo logo
 * abaixo e do `codigo_nao_sabido` do banco dele.
 */
function rodametria_casca_data_da_fatia_f2() {
	$banco = rodametria_casca_banco( RODAMETRIA_ID_DADOS_F2 );
	if ( ! $banco || empty( $banco['fatias_mudaram_em'] )
		|| ! is_array( $banco['fatias_mudaram_em'] ) ) {
		return '';
	}
	$f = $banco['fatias_mudaram_em'];

	return ! empty( $f[ RODAMETRIA_CASCA_FATIA_F2 ] )
		? (string) $f[ RODAMETRIA_CASCA_FATIA_F2 ] : '';
}
}
/* rodametria:fim-da-fatia inicio */

/* A HOME SAI DO MESMO BANCO QUE ELA IMPRIME, e isto esta aqui e nao no snippet
   da F2 porque quem renderiza a home e esta casca: os tres numeros dela — 17
   registros, 1 deles com oferta aberta, 4 combinacoes de bateria — sao contados
   de `f2-respostas.json`.

   E ELA NAO MAIS SE CALA QUANDO A F1 RESPONDEU PRIMEIRO (23/11/2026): a home e
   feita dos DOIS bancos, entao ela muda quando o mais novo dos dois muda. Era
   este filtro que estava sendo silenciado pela guarda do primeiro-vence, e o
   custo estava no ar — `dateModified: 2026-11-11` (F1) numa pagina servindo
   numeros contados de um banco de 2026-11-18 (F2).

   E O QUE ELE PENDURA DEIXOU DE SER O BANCO INTEIRO EM 17/12/2026 as 19h2xZ, e
   o numero que pagou a troca esta medido. Esta linha lia
   `$banco['gerado_em']` — a data em que QUALQUER coisa daquele banco mudou,
   inclusive o PRECO de cada cartao da vitrine, do qual a home nao imprime um
   byte. E o banco da F2 e o que MAIS anda nesta ilha justamente por ser o do
   preco. Medido no ar as 19h2xZ, antes de qualquer edicao: a home servia
   `dateModified: 2026-12-17` com as TRES outras fontes dela em 2026-12-08 — o
   banco da F1 (08/12), o codigo do slug `inicio` (08/12) e o proprio corpo da
   pagina. A unica coisa de 17/12 era o preco, e ele chegou pela recoleta das
   13h16Z. Nos TRES arquivos comparados (`4245a99`, `658b0d6^` e o de hoje) os
   quatro numeros da home estao IDENTICOS.

   Ela passa a ler a data da FATIA de que a home e feita, pelo mesmo campo e com
   o mesmo nome que o gerador grava — a lista de chaves mora em `FATIAS`, no
   `ferramentas/gerar-f2.py`, e nao e recortada nem aqui nem la. A outra metade
   da data da home continua sendo o banco da F1 INTEIRO, e essa esta CERTA: a
   home serve a calculadora da F1, logo e feita de todas as 144 respostas dela. */
/* rodametria:fatia inicio — a data da fatia da F2 so entra na home, e a guarda do slug esta aqui dentro */
add_filter( 'rodametria_data_da_pagina', function ( $data, $slug ) {
	if ( 'inicio' !== $slug ) {
		return $data;
	}

	return rodametria_casca_data_mais_recente( $data,
		rodametria_casca_data_da_fatia_f2() );
}, 10, 2 );
/* rodametria:fim-da-fatia inicio */


/* A TERCEIRA FONTE DA DATA DE UMA PAGINA: O CODIGO QUE A DESENHA (23/11/2026)
 *
 * O QUE FALTAVA, em uma frase: as duas fontes que esta ilha ja tinha respondem
 * "de que DADO esta pagina e feita". Nenhuma das duas se move quando o que muda
 * e o CODIGO — e a pagina muda. Em 23/11/2026, de manha, as 11 paginas desta
 * ilha serviam quatro datas diferentes, todas de banco, enquanto os SEIS
 * snippets que as renderizam haviam sido reescritos naquela mesma tarde. A
 * pagina afirmava ao Google nao ter mudado no dia em que o HTML dela mudou.
 *
 * DE ONDE SAI A DATA, e nao ha uma segunda declaracao do mesmo fato (20.7):
 * `mudou_em` nasce no `manifest.json`, no mesmo gesto em que o `sha256` daquele
 * item troca — byte igual, data parada. `gerar-datas-de-codigo.py` compila o
 * `mudou_em` com o `renderiza` de cada item e escreve `dados/datas-de-codigo.json`,
 * que o Sync leva a option. Aqui a casca so LE e compoe. Nenhuma data e digitada
 * em nenhum dos tres degraus.
 *
 * `null` NAO VIRA DATA. O campo `data` do banco pode ser `null` com
 * `codigo_nao_sabido: true` — e o caso do clone raso que nao soube semear. Ali a
 * casca nao contribui nada, e a pagina segue publicando a data dos bancos dela.
 * `null` e "nao sabido", nunca "nao mudou nunca", e inventar a data de hoje para
 * um arquivo que nao mudou hoje seria publicar frescor falso, que e a mentira
 * que um `dateModified` pode contar.
 *
 * E A PRIORIDADE DESTE FILTRO NAO IMPORTA, de proposito: desde a composicao pelo
 * MAIS RECENTE a ordem dos callbacks deixou de ser um fato do qual a resposta
 * depende. Ele entra em 10, como os outros, e entraria em 9 ou em 99 com o mesmo
 * resultado. */
add_filter( 'rodametria_data_da_pagina', function ( $data, $slug ) {
	$banco = rodametria_casca_banco( RODAMETRIA_ID_DADOS_CODIGO );
	if ( ! $banco || empty( $banco['paginas'][ $slug ]['data'] ) ) {
		return $data;
	}

	return rodametria_casca_data_mais_recente( $data,
		(string) $banco['paginas'][ $slug ]['data'] );
}, 10, 2 );

add_action( 'wp_head', function () {
	$slug = rodametria_casca_slug_atual();
	$mapa = rodametria_casca_paginas();
	if ( '' === $slug || ! isset( $mapa[ $slug ] ) ) {
		return;
	}
	$p = $mapa[ $slug ];

	if ( ! empty( $p['description'] ) ) {
		echo '<meta name="description" content="' . esc_attr( $p['description'] ) . '">' . "\n";
		echo '<meta property="og:description" content="' . esc_attr( $p['description'] ) . '">' . "\n";
	}
	/* O og:title E O <title> SERVIDO, LETRA POR LETRA — e nao o `nome`, que e o
	   rotulo da trilha. A razao inteira, com as 10 medicoes de 11/11/2026, esta
	   no comentario de `rodametria_casca_titulo_do_slug()`, que e quem resolve o
	   titulo para as DUAS chamadas. Sem titulo a tag nao sai: og:title vazio diz
	   menos do que og:title ausente. */
	$titulo_desta_pagina = rodametria_casca_titulo_do_slug( $slug );
	if ( '' !== $titulo_desta_pagina ) {
		echo '<meta property="og:title" content="' . esc_attr( $titulo_desta_pagina ) . '">' . "\n";
	}
	echo '<meta property="og:type" content="website">' . "\n";
	echo '<meta property="og:site_name" content="Rodametria">' . "\n";
	echo '<meta property="og:locale" content="pt_BR">' . "\n";
	echo '<meta property="og:url" content="' . esc_url( rodametria_casca_url_do_slug( $slug ) ) . '">' . "\n";

	/* O GRAFO DE ENTIDADE DA 5.3, EM TODA PAGINA E COM `@id` (08/12/2026)
	 *
	 * ISTO ERA "WebSite + Organization, uma ocorrencia so, na home", e a frase
	 * descrevia o codigo com precisao — o que ela nao dizia e o que a medicao no
	 * ar das 10h2xZ de 08/12/2026 mostrou, nas 12 URLs do `wp-sitemap.xml`:
	 *
	 *   - `Organization` aparecia em 1 das 12 paginas, aninhada dentro do
	 *     `publisher` do `WebSite` e SEM `@id`. No sinonimo da 5.3 isso e uma
	 *     entidade anonima: nada pode se referir a ela, e a identidade da marca
	 *     que a 5.6 pede so existia na home;
	 *   - `WebSite` aparecia DUAS vezes na home (este bloco mais o `isPartOf` do
	 *     no de pagina) e UMA vez nas outras 11 — a do `isPartOf`, tambem sem
	 *     `@id` e sem `publisher`. Ou seja: as 11 paginas declaravam um site sem
	 *     dono, e a home declarava DOIS sites que nada ligava um ao outro. E a
	 *     20.7 em miniatura (*"duas declaracoes do mesmo fato comecam iguais e so
	 *     uma sobe"*), aqui com as duas subindo juntas e divergindo no campo que
	 *     importa.
	 *
	 * A FORMA E A DAS TRES ILHAS IRMAS, e nao uma invencao desta passada: a
	 * `robometria-casca.php` serve este mesmo grafo — `Organization` com
	 * `@id` `#organizacao` e `WebSite` com `@id` `#site` apontando para ele — em
	 * toda pagina, e a `aquametria` e a `clubedomosaico` idem. Esta ilha nasceu
	 * em 27/10 sem herdar isso.
	 *
	 * O QUE NAO SAI DAQUI E O `sameAs`, pela mesma razao que as irmas escrevem no
	 * codigo delas: a Rodametria nao tem perfil externo nenhum hoje, e `sameAs`
	 * apontando para perfil inventado seria exatamente a fabricacao que esta
	 * fabrica existe para nao fazer. Ele entra no dia em que houver perfil.
	 *
	 * A DESCRICAO E A DA HOME, LIDA DO MAPA, nunca escrita aqui: e a mesma string
	 * que a home serve em `<meta name="description">`, entao a camada que a IA
	 * ingere e a que a pessoa le nao podem divergir. O `logo` e o MESMO byte do
	 * favicon (`RODAMETRIA_CASCA_ICONE_SVG`), por isso ele nao e uma segunda
	 * declaracao: e a primeira, reaproveitada.
	 */
	$desc_do_site = isset( $mapa['inicio']['description'] )
		? (string) $mapa['inicio']['description'] : '';

	$org = array(
		'@type' => 'Organization',
		'@id'   => home_url( '/#organizacao' ),
		'name'  => 'Rodametria',
		'url'   => home_url( '/' ),
	);
	if ( '' !== $desc_do_site ) {
		$org['description'] = $desc_do_site;
	}
	if ( defined( 'RODAMETRIA_CASCA_ICONE_SVG' ) && '' !== RODAMETRIA_CASCA_ICONE_SVG ) {
		$org['logo'] = 'data:image/svg+xml,' . rawurlencode( RODAMETRIA_CASCA_ICONE_SVG );
	}

	$site = array(
		'@type'      => 'WebSite',
		'@id'        => home_url( '/#site' ),
		'name'       => 'Rodametria',
		'url'        => home_url( '/' ),
		'inLanguage' => 'pt-BR',
		'publisher'  => array( '@id' => home_url( '/#organizacao' ) ),
	);
	if ( '' !== $desc_do_site ) {
		$site['description'] = $desc_do_site;
	}

	echo '<script type="application/ld+json" id="rodametria-casca-entidade">'
		. wp_json_encode( array(
			'@context' => 'https://schema.org',
			'@graph'   => array( $org, $site ),
		), JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES )
		. '</script>' . "\n";

	/* BreadcrumbList em toda pagina que nao e a home (16.4). */
	$cadeia = rodametria_casca_cadeia_da_trilha( $slug );
	if ( count( $cadeia ) > 1 ) {
		$itens = array();
		foreach ( $cadeia as $i => $s ) {
			$itens[] = array(
				'@type'    => 'ListItem',
				'position' => $i + 1,
				'name'     => isset( $mapa[ $s ]['nome'] ) ? $mapa[ $s ]['nome'] : $s,
				'item'     => rodametria_casca_url_do_slug( $s ),
			);
		}
		echo '<script type="application/ld+json">'
			. wp_json_encode( array(
				'@context'        => 'https://schema.org',
				'@type'           => 'BreadcrumbList',
				'itemListElement' => $itens,
			), JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES )
			. '</script>' . "\n";
	}

	/* O NO DA PAGINA, com a data que ela mesma publica. Sem data declarada ele
	   nao sai: `WebPage` sem `dateModified` nao acrescenta nada ao que o
	   BreadcrumbList e o ItemList ja dizem, e no vazio e ruido.
	   O `isPartOf` E UMA REFERENCIA, NAO UMA SEGUNDA DECLARACAO (08/12/2026): ele
	   redeclarava `WebSite` com `name` e `url` e SEM `@id`, em toda pagina —
	   entao a ilha servia DOIS sites por URL, o do grafo de entidade acima (com
	   `@id` e com `publisher`) e este, anonimo e sem dono, que nada ligava
	   aquele. A 20.7 ao pe da letra. Agora ele aponta para o `@id` do grafo, que
	   e a unica declaracao. */
	$data = rodametria_casca_data_da_pagina( $slug );
	if ( '' !== $data ) {
		$pagina_ld = array(
			'@context'     => 'https://schema.org',
			'@type'        => 'WebPage',
			'@id'          => rodametria_casca_url_do_slug( $slug ),
			'url'          => rodametria_casca_url_do_slug( $slug ),
			'name'         => isset( $p['nome'] ) ? $p['nome'] : '',
			'inLanguage'   => 'pt-BR',
			'dateModified' => $data,
			'isPartOf'     => array( '@id' => home_url( '/#site' ) ),
		);
		if ( ! empty( $p['description'] ) ) {
			$pagina_ld['description'] = $p['description'];
		}
		echo '<script type="application/ld+json">'
			. wp_json_encode( $pagina_ld, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES )
			. '</script>' . "\n";
	}
}, 6 );

/* O TITULO DESTA PAGINA, NUMA FUNCAO SO — e ela nasceu em 11/11/2026 porque a
 * SEGUNDA chamada estava lendo o campo ERRADO, nas 10 URLs.
 *
 * MEDIDO NO AR as 10h3xZ de 11/11/2026, revisao 78, nas 10 URLs do
 * `wp-sitemap.xml`: o `<title>` servia o `titulo` do mapa e o `og:title` servia
 * o `nome` — que e o rotulo da TRILHA da 16.3, de duas palavras. Em 10 de 10:
 *
 *   /                                 <title> "Rodametria — os tres numeros (...)"   og:title "Inicio"
 *   /peso-maximo-patinete-eletrico/   <title> "Peso maximo suportado (...)"           og:title "Carga maxima"
 *   /sobre/                           <title> "Quem publica a Rodametria (...)"       og:title "Sobre"
 *
 * E O og:title NAO E DECORACAO: e o nome que o WhatsApp, o Facebook, o LinkedIn
 * e o Slack mostram quando alguem compartilha o link, e e meta de LEITOR nesta
 * ilha (`META_DE_LEITOR` de `conferir-no-ar.py`). A home desta ilha
 * compartilhada em qualquer um deles se chamava "Inicio".
 *
 * E A LINHA DE BAIXO JA FAZIA CERTO, o que torna isto defeito e nao escolha: o
 * `og:description` ao lado le a MESMA `description` que a `<meta>` de cima —
 * mesma fonte, duas superficies. Era o par `og:` metade certo.
 *
 * O CONSERTO VAI NA RAIZ, no desenho da 20.7 que esta ilha usou em 10/11 no
 * rotulo da barra fixa: o titulo e resolvido UMA vez, aqui, e as DUAS chamadas
 * — o `<title>` do documento e o `og:title` do `wp_head` — recebem a mesma
 * expressao. Trocar o literal de um lado so e o que esta regra proibe, porque
 * amanha so um sobe. */
if ( ! function_exists( 'rodametria_casca_titulo_do_slug' ) ) {
function rodametria_casca_titulo_do_slug( $slug ) {
	$mapa = rodametria_casca_paginas();
	if ( '' !== (string) $slug && ! empty( $mapa[ $slug ]['titulo'] ) ) {
		return (string) $mapa[ $slug ]['titulo'];
	}

	return '';
}
}

/* O <title> do documento sai do mapa, nao do tema: titulo e campo publicado e
 * precisa ter uma fonte so (secao 8). */
add_filter( 'pre_get_document_title', function ( $titulo ) {
	$meu = rodametria_casca_titulo_do_slug( rodametria_casca_slug_atual() );

	return '' !== $meu ? $meu : $titulo;
}, 10, 1 );

/* ===========================================================================
 * 5. FAVICON — simbolo proprio desde o dia 1 (secao 6)
 *
 * Icone padrao do WordPress na aba = bloco reprovado. Aqui o <= 32 px pode
 * simplificar, e e a UNICA excecao que o DESIGN.md abre ao "nunca perde
 * detalhe": roda, coluna, guidao e farol verde.
 * ======================================================================== */

remove_action( 'wp_head', 'wp_site_icon', 99 );

if ( ! defined( 'RODAMETRIA_CASCA_ICONE_SVG' ) ) {
	define( 'RODAMETRIA_CASCA_ICONE_SVG',
		'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">'
		. '<rect width="32" height="32" rx="6" fill="#13212B"/>'
		. '<path d="M9 11 h14" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round"/>'
		. '<path d="M16 12 v10" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round"/>'
		. '<circle cx="16" cy="25" r="4.2" fill="none" stroke="#FFFFFF" stroke-width="2.2"/>'
		. '<circle cx="16" cy="11" r="3.2" fill="#3FC08E"/></svg>' );
}

add_action( 'wp_head', function () {
	echo '<link rel="icon" type="image/svg+xml" href="'
		. esc_attr( 'data:image/svg+xml,' . rawurlencode( RODAMETRIA_CASCA_ICONE_SVG ) ) . '">' . "\n";
	echo '<meta name="theme-color" content="#13212B">' . "\n";
}, 5 );

/* ===========================================================================
 * 6. OS COMPONENTES DO MOLDE DA SECAO 32
 *
 * Todos aqui, nenhum reescrito em snippet de ferramenta — e a 32.6-b. Cada um
 * devolve markup JA ESCAPADO campo a campo.
 * ======================================================================== */

/**
 * A CAIXA DE RESULTADO (32.1, item 4). Numero em Mono, frase de leitura
 * embaixo. O `tom` decide a cor da borda: 'verde' para o veredito que libera,
 * 'alerta' para o que trava, 'neutro' para numero sem veredito. O DESIGN.md
 * manda: um uso forte do verde por tela, fora da marca.
 */
/**
 * UMA CONTAGEM COM A FORMA QUE A CONTAGEM PEDE — zero, um, muitos.
 *
 * Existe por um defeito MEDIDO NO AR as 13h4xZ de 09/11/2026 na home desta
 * ilha, na frase irma desta: *"De 14 anuncios colhidos, 0 declaram a potencia
 * nominal e 0 DAO para classificar"*. Prosa com numero interpolado e plural
 * FIXO fica certa enquanto a contagem for maior que um e mente no dia em que
 * nao for — a cicatriz da clubedomosaico de 12/10/2026, que esta ilha pagou no
 * ar outra vez na manha de hoje ("1 dos 6 DECLARAM um watt").
 *
 * O ZERO SAI COMO PALAVRA e nao como digito: "nenhum veiculo colhido" diz a
 * mesma coisa que "0 veiculos colhidos" sem o plural que mente, e por isso o
 * mundo do zero recebe a frase INTEIRA em vez de um sufixo. Nos outros dois o
 * numero entra em Mono, que e o que a seccao de tipografia desta ilha pede de
 * todo numero.
 *
 * @param int    $n        a contagem, ja contada — nunca digitada.
 * @param string $nenhum   a frase inteira do mundo do zero, sem numero.
 * @param string $um       o que vem depois do `1`.
 * @param string $varios   o que vem depois do numero, no plural.
 */
if ( ! function_exists( 'rodametria_casca_contagem' ) ) {
function rodametria_casca_contagem( $n, $nenhum, $um, $varios ) {
	$n = (int) $n;
	if ( 0 === $n ) {
		return esc_html( $nenhum );
	}
	return '<span class="rdm-num">' . $n . '</span> '
		. esc_html( 1 === $n ? $um : $varios );
}
}

/**
 * UMA LISTA EM PROSA — "a", "a e b", "a, b e c" (08/12/2026)
 *
 * Nasceu para o `description` do `WebApplication` das tres ferramentas (5.3), que
 * enumera categoria, entrada e relevo a partir do BANCO de cada uma. Mora aqui e
 * nao em cada snippet pela 32.6-b: a forma e igual nas tres e o conteudo e de
 * cada uma. O "e" sem virgula antes e a norma do portugues e e o que o `VOZ.md`
 * desta ilha pede de toda enumeracao de tela.
 *
 * ELA NAO ESCAPA NADA, de proposito: as tres chamadas de hoje a usam dentro de
 * `wp_json_encode()`, que escapa sozinho, e escapar duas vezes serviria
 * `&amp;#039;` a quem le o JSON-LD. Quem a chamar para HTML escapa na saida.
 *
 * O SEPARADOR MUDA QUANDO O ITEM TEM VIRGULA, e isto nao e preciosismo: ele foi
 * medido na PRIMEIRA chamada, antes de ir ao ar. Os tres grupos da F3 saem do
 * molde dela como "Aguentam com folga", "Passam, mas no limite" e "Nao aguentam
 * o seu peso" — e o item do meio tem virgula dentro. Com virgula de separador a
 * lista sai *"Aguentam com folga, Passam, mas no limite e Nao aguentam o seu
 * peso"*, que lido por quem nao conhece os grupos tem QUATRO partes e nao tres.
 * Com ponto e virgula a fronteira volta a existir. E a norma do portugues para
 * enumeracao de itens que ja contem virgula, e e a familia do plural que mente:
 * a forma do texto afirmando uma contagem diferente da real.
 *
 * @param array $itens as partes, ja na ordem — nunca digitadas aqui.
 * @return string a lista em prosa, ou string vazia se nao houver item.
 */
if ( ! function_exists( 'rodametria_casca_lista' ) ) {
function rodametria_casca_lista( $itens ) {
	$itens = array_values( array_filter( array_map( 'strval', (array) $itens ), function ( $s ) {
		return '' !== trim( $s );
	} ) );
	$n = count( $itens );
	if ( 0 === $n ) {
		return '';
	}
	if ( 1 === $n ) {
		return $itens[0];
	}

	$com_virgula = false;
	foreach ( $itens as $i ) {
		if ( false !== strpos( $i, ',' ) ) {
			$com_virgula = true;
			break;
		}
	}

	$ultimo = array_pop( $itens );

	return implode( $com_virgula ? '; ' : ', ', $itens ) . ' e ' . $ultimo;
}
}

if ( ! function_exists( 'rodametria_casca_caixa' ) ) {
function rodametria_casca_caixa( $rotulo, $numero, $unidade, $frases, $tom = 'neutro', $atributos = '' ) {
	$tons  = array( 'verde', 'alerta', 'neutro' );
	$tom   = in_array( $tom, $tons, true ) ? $tom : 'neutro';
	$html  = '<div class="rdm-molde-caixa rdm-molde-caixa-' . esc_attr( $tom ) . '"' . $atributos . '>';
	$html .= '<p class="rdm-molde-caixa-rotulo">' . esc_html( $rotulo ) . '</p>';
	$html .= '<p class="rdm-molde-caixa-numero"><span class="rdm-num">' . esc_html( $numero ) . '</span>';
	if ( '' !== (string) $unidade ) {
		$html .= ' <span class="rdm-molde-caixa-unidade">' . esc_html( $unidade ) . '</span>';
	}
	$html .= '</p>';
	foreach ( (array) $frases as $f ) {
		$html .= '<p class="rdm-molde-caixa-frase">' . esc_html( $f ) . '</p>';
	}
	$html .= '</div>';

	return $html;
}
}

/**
 * O CARTAO DE FERRAMENTA DA HOME, E O ESTADO DELE SAI DA EXISTENCIA DA PAGINA
 * (item 1 do despacho da ronda de 06/11/2026)
 *
 * O DEFEITO MEDIDO: na revisao 60, o cartao da F3 servia, letra por letra, *"Ainda
 * nao esta no ar: das fichas que colhemos, so tres declaram carga maxima..."* — e
 * `/peso-maximo-patinete-eletrico/` estava no `wp-sitemap.xml`, em 200, e a F3 dela
 * devolveu 119 kg na mesma ronda. Pior que a frase errada: **o cartao nao tinha
 * `<a>`**, entao a pagina nasceu com ZERO link de miolo apontando para ela, contra
 * os dois que a 16.4(f) pede.
 *
 * E A CAUSA NAO ERA A FRASE: era haver DUAS declaracoes de "esta no ar" — a pagina
 * existir, e uma prosa dizendo que nao. A 20.7 ja nomeou esta familia nesta ilha:
 * *"duas declaracoes do mesmo fato comecam iguais e so uma sobe"*. Por isso o
 * conserto nao foi trocar o texto do cartao da F3: foi tirar do texto o direito de
 * declarar isso. **O estado do cartao passa a ser DERIVADO** de
 * `rodametria_casca_url_do_slug()`, que e a mesma funcao que decide se um link
 * interno pode nascer (secao 16: link para 404 custa mais que link que falta).
 *
 * Pagina existe -> o cartao e um LINK, com o rotulo da acao.
 * Pagina nao existe -> o cartao serve a prosa de espera, com a causa.
 *
 * NENHUM dos dois estados pode ser escrito a mao, e e isso que faz a ferramenta
 * seguinte nascer certa sem ninguem se lembrar deste paragrafo. O cartao da F1 e o
 * unico sem slug: a pagina dela E a home, e quem tira o cartao dela da lista e o
 * filtro `rodametria_home_cartoes` do proprio snippet da F1, que sabe se o banco
 * dela chegou. Slug vazio = sem pagina propria, entao a prosa de espera e a saida
 * certa quando a F1 nao esta na primeira tela.
 */
if ( ! function_exists( 'rodametria_casca_cartao_de_ferramenta' ) ) {
function rodametria_casca_cartao_de_ferramenta( $f ) {
	$url = ( '' === (string) $f['slug'] ) ? '' : rodametria_casca_url_do_slug( $f['slug'] );
	$li  = '<li><h3>' . esc_html( $f['titulo'] ) . '</h3>';
	$li .= '<p>' . esc_html( $f['prosa'] ) . '</p>';
	if ( '' === $url ) {
		$li .= '<p class="rdm-cartao-estado">' . esc_html( $f['espera'] ) . '</p>';
	} else {
		$li .= '<p><a class="rdm-molde-cartao-botao" href="' . esc_url( $url ) . '">'
			. esc_html( $f['rotulo'] ) . '</a></p>';
	}

	return $li . '</li>';
}
}

/**
 * O AVISO DE JAVASCRIPT DESLIGADO (32.1-b, segunda metade), E ELE MORA AQUI
 * PORQUE A REGRA JA FOI PERDIDA UMA VEZ POR MORAR NO SNIPPET.
 *
 * A 32.1-b nasceu em 06/11/2026, de manha, com a F1: o formulario de ferramenta
 * destas ilhas e `method="get"` para a propria pagina e o JavaScript e quem
 * chama `preventDefault()`. Logo, com o JavaScript desligado, o botao RECARREGA
 * A PAGINA e a caixa volta a servir o CASO DE EXEMPLO — a pagina responde outra
 * pergunta e parece responder a da pessoa. Do lado de fora as duas paginas sao
 * IDENTICAS, entao nem a 22.8 nem a 32.5 cobrem isso.
 *
 * A F1 ganhou o aviso naquela passada e a F2 NAO — a regra nasceu, foi aplicada
 * na pagina que a descobriu e nao viajou para a irma, que e a 32.5-c ao pe da
 * letra. Na tarde do mesmo dia o portao `teste-formulario-da-ilha.py` mediu a
 * divida e ela veio para ca: COMPONENTE DA CASCA, num lugar so, pela 32.6-b.
 * Ferramenta nova nasce dentro do conserto, sem ninguem se lembrar dele.
 *
 * O TEXTO continua sendo de cada ferramenta — o que a pagina oferece a quem
 * esta sem JavaScript muda de pagina para pagina (na F1, a tabela da regra; na
 * F2 e na F3, a tabela pre-renderizada). O que e igual, e portanto mora aqui, e
 * a FORMA: a tag, a classe e o escape.
 */
if ( ! function_exists( 'rodametria_casca_noscript' ) ) {
function rodametria_casca_noscript( $frases ) {
	$html = '';
	foreach ( (array) $frases as $f ) {
		if ( '' === (string) $f ) {
			continue;
		}
		$html .= '<p class="rdm-noscript">' . esc_html( $f ) . '</p>';
	}

	return ( '' === $html ) ? '' : '<noscript>' . $html . '</noscript>';
}
}

/**
 * A DOBRA (32.1, item 7). <details>/<summary> de verdade: pela 32.3 e pela
 * 22.8 o texto continua no HTML servido e legivel com o JavaScript desligado.
 */
if ( ! function_exists( 'rodametria_casca_dobra' ) ) {
function rodametria_casca_dobra( $titulo, $corpo, $aberta = false ) {
	/* QUEM EMITE A SECAO E QUEM A REGISTRA (04/12/2026). Seis das sete paginas
	   que servem `Como sabemos` a servem por aqui; a setima e a F1, que imprime
	   o <h2> a mao e marca no proprio lugar. */
	if ( 'Como sabemos' === $titulo ) {
		rodametria_casca_como_sabemos_servido( true );
	}

	return '<details class="rdm-molde-dobra"' . ( $aberta ? ' open' : '' ) . '>'
		. '<summary><span>' . esc_html( $titulo ) . '</span></summary>'
		. '<div class="rdm-molde-dobra-corpo">' . $corpo . '</div></details>';
}
}

/**
 * A MALHA DE SINONIMO — A SEGUNDA METADE DA 30.4, E ELA SO SAI NA FERRAMENTA
 * (24/11/2026)
 *
 * A 30.4 do ARQUIPELAGO.md fecha consulta canibalizada em favor da pagina que
 * existe "com a consulta como ancora", e tem DUAS metades. A do CORPO fechou na
 * revisao 130: as tres paginas de produto dizem a palavra em prosa que sobrevive
 * a degradacao da vitrine. ESTA E A DA ANCORA, e ela nunca havia sido verdade —
 * medido no ar em 24/11/2026 nas SETE URLs que servem miolo, ZERO link interno
 * tinha um dos cinco sinonimos declarados como texto de ancora.
 *
 * E O NUMERO QUE ESCOLHEU O LUGAR, porque a premissa com que o despacho foi
 * escrito estava errada e isso se mediu: a casa da `bike eletrica` NAO tinha
 * falta de link de entrada. Ela recebia 14 links de dentro da ilha — a mae, as
 * duas irmas e o rodape de 11 paginas — e TODOS OS 14 com a mesma ancora exata,
 * `bicicleta eletrica`. Faltava UMA palavra, nao mais um link.
 *
 * POR QUE A FERRAMENTA E NAO A MAE NEM A IRMA, e e a parte que custa um numero:
 * medido no mesmo dia, `/autonomia-patinete-eletrico/` e
 * `/peso-maximo-patinete-eletrico/` servem ZERO link de miolo para as paginas de
 * produto — nenhuma das duas tem `rdm-malha`, contra uma em cada filha e na mae
 * —, e alcancam as filhas somente pelo RODAPE, que e navegacao global e esta
 * fora da conta da 16.9(b). Logo o link daqui e o PRIMEIRO link de miolo daquela
 * pagina para aquela casa: nada e trocado e nada e repetido na mesma pagina. Em
 * qualquer outra pagina do silo ele seria o SEGUNDO link para o mesmo destino, e
 * o que um segundo link faz com o texto de ancora depende de como o buscador
 * atribui — hipotese que esta nuvem nao mede, e a 30.8 proibe mecanismo
 * construido sobre afirmacao que nao se mede.
 *
 * O QUE ESTA FUNCAO NAO TOCA, de proposito: a listagem da mae (16.4a, ancora na
 * consulta-alvo de cada filha) e o bloco "Veja tambem" entre irmas (16.4c,
 * ancora na consulta delas). As duas sao regra do contrato e seguem com a
 * consulta exata. Isto e um TERCEIRO lugar.
 *
 * E ELA DEGRADA CALADA EM DUAS SITUACOES, as duas pela mesma disciplina da 20.7
 * (ausencia e sinal, nunca molde cru): sem o snippet de produto carregado nao ha
 * porta do cluster e o bloco nao sai; sem `ancora_de_sinonimo` na camada
 * declarada daquela pagina, o ITEM dela nao sai e os outros saem. O que nao pode
 * acontecer e sair o bloco com a consulta no lugar do sinonimo — isso faria a
 * ferramenta repetir a ancora que a mae e as irmas ja dao, com cara de conserto.
 */
if ( ! function_exists( 'rodametria_casca_malha_de_sinonimo' ) ) {
function rodametria_casca_malha_de_sinonimo() {
	if ( ! function_exists( 'rdm_produto_paginas_no_ar' ) ) {
		return '';
	}
	$itens = '';
	foreach ( rdm_produto_paginas_no_ar() as $p ) {
		$ancora = isset( $p['ancora_de_sinonimo'] ) ? trim( (string) $p['ancora_de_sinonimo'] ) : '';
		$slug   = isset( $p['slug'] ) ? (string) $p['slug'] : '';
		if ( '' === $ancora || '' === $slug ) {
			continue;
		}
		$link = rodametria_casca_link( $slug, $ancora );
		if ( '' !== $link ) {
			$itens .= '<li>' . $link . '</li>';
		}
	}
	if ( '' === $itens ) {
		return '';
	}

	return '<nav class="rdm-malha rdm-malha-sinonimo" aria-label="Os veículos, pelos outros nomes">'
		. '<h2>Os mesmos veículos, pelos outros nomes</h2>'
		. '<ul>' . $itens . '</ul></nav>';
}
}

/**
 * ROTULO DO BOTAO DE LOJA, E ELE DEPENDE DO DEGRAU DA ESCADA DA 25.1.
 *
 * A secao 8 registra sete reguas que quebraram por procurar o rotulo de UM
 * degrau; entao o rotulo mora aqui, numa funcao so, e o degrau viaja ao lado
 * como informacao — nunca como critério de regua.
 */
if ( ! function_exists( 'rodametria_casca_nome_da_loja' ) ) {
/**
 * O NOME DA LOJA DE UM PROGRAMA, E ELE MORA NUMA FUNCAO SO.
 *
 * Extraido de rodametria_casca_rotulo_da_loja() pelo item 3 do despacho de
 * 30/10/2026: a partir dele o nome da loja e perguntado em DOIS lugares — o
 * rotulo do botao e a nota do preco, que precisa saber se a loja do preco e a
 * mesma do botao. Mapeamento escrito duas vezes e mapeamento que envelhece pela
 * metade no dia em que entrar o terceiro programa.
 */
function rodametria_casca_nome_da_loja( $programa ) {
	return ( 'mercado_livre' === $programa || 'mercadolivre' === $programa )
		? 'Mercado Livre' : 'Shopee';
}
}

if ( ! function_exists( 'rodametria_casca_artigo_da_loja' ) ) {
/**
 * O ARTIGO DA LOJA PELO NOME DELA — `a` Shopee, `o` Mercado Livre (11/11/2026).
 *
 * O PARAMETRO E O NOME E NAO O PROGRAMA, de proposito: o genero e propriedade
 * do NOME, e ha um caminho nesta ilha em que o nome da loja do preco vem CRU
 * de um campo do banco (`preco_loja`), sem programa nenhum para traduzir. Com
 * o programa na porta, aquele caminho pediria uma segunda regra de genero.
 *
 * MEDIDO NO AR as 13h2xZ de 11/11/2026, na pagina da F2, em DOIS cartoes:
 * *"R$ 8.244,00 lido na Mercado Livre em 27/10/2026"* e o mesmo no cartao
 * seguinte. `Mercado Livre` e masculino e a frase o tratava como feminino,
 * porque a PREPOSICAO era literal (`'lido na ' . $loja`) e so o NOME vinha da
 * funcao. A mesma linha estava escrita em quatro lugares: as duas frases da
 * nota de preco, o rotulo do botao de ficha e o de busca.
 *
 * E ELA E DA FAMILIA QUE ESTA ILHA JA PAGOU DUAS VEZES: o molde supoe uma
 * forma e o dado tem outra — *"e 0 declaram o nominal"*, o plural que mente
 * (06/11), e *"nenhum dos 3 veiculos aguenta"*, a frase de lista vazia que
 * mentia (06/11). Aqui quem mente e o ARTIGO, e por isso ele passa a ser
 * propriedade do NOME e nao da frase: o genero mora no mesmo lugar unico que
 * ja sabia traduzir programa em nome, e toda frase o pergunta.
 *
 * O PORTAO de `ferramentas/teste-nota-de-preco.php` tinha a frase errada
 * DENTRO DELE, como texto esperado, desde 30/10 — regua escrita a partir do
 * que o codigo fazia, e nao do que o portugues pede.
 */
function rodametria_casca_artigo_da_loja( $nome_da_loja ) {
	return ( 'Mercado Livre' === $nome_da_loja ) ? 'o' : 'a';
}
}

if ( ! function_exists( 'rodametria_casca_na_loja' ) ) {
/** `na Shopee` / `no Mercado Livre` — a preposicao `em` com o artigo da loja. */
function rodametria_casca_na_loja( $programa ) {
	$nome = rodametria_casca_nome_da_loja( $programa );

	return 'n' . rodametria_casca_artigo_da_loja( $nome ) . ' ' . $nome;
}
}

if ( ! function_exists( 'rodametria_casca_a_loja' ) ) {
/** `a Shopee` / `o Mercado Livre` — so o artigo com o nome. */
function rodametria_casca_a_loja( $programa ) {
	$nome = rodametria_casca_nome_da_loja( $programa );

	return rodametria_casca_artigo_da_loja( $nome ) . ' ' . $nome;
}
}

if ( ! function_exists( 'rodametria_casca_rotulo_da_loja' ) ) {
function rodametria_casca_rotulo_da_loja( $programa, $degrau ) {
	$na_loja = rodametria_casca_na_loja( $programa );

	return ( (int) $degrau >= 4 ) ? 'Ver ofertas ' . $na_loja : 'Ver ' . $na_loja;
}
}

/**
 * O ROTULO DA LINHA DISCRETA DO PISO, numa funcao so pelo mesmo motivo que o
 * rotulo da loja: a frase aparece no CARTAO e, desde 30/10/2026, tambem embaixo
 * da TABELA da vitrine. Duas copias de uma frase sao iguais so no dia em que se
 * escrevem.
 */
if ( ! function_exists( 'rodametria_casca_rotulo_do_piso' ) ) {
function rodametria_casca_rotulo_do_piso() {
	return 'Veja todos disponíveis aqui';
}
}

/**
 * A ESCADA DA 25.2 NA TELA, E ELA MORA AQUI PORQUE E A MESMA NAS DUAS FAMILIAS
 * DE PAGINA DESTA ILHA (a ferramenta e a vitrine de produto).
 *
 * A 25.2 e literal nas duas pontas: a ficha de produto e BONUS e "quando
 * existir e estiver viva, ela vira o botao e a busca desce para a linha
 * discreta"; e "quando nao existir, ou quando a ronda marcar como morta, A
 * BUSCA SOBE E VIRA O BOTAO — sem esperar decisao humana, sem pagina ficar com
 * 'link de loja em breve'".
 *
 * ATE 30/10/2026 SO A PRIMEIRA PONTA ESTAVA NA TELA, e a segunda vivia no
 * CHAMADOR: o gerador da F2 resolvia a escada antes de montar o item, e o
 * cartao desta casca devolvia STRING VAZIA quando a `url` chegava vazia. Para a
 * F2 nunca houve defeito, porque ela nunca entrega item sem resolver; para a
 * VITRINE de produto, que passa `url` crua do dado, o cartao SUMIA da pagina no
 * dia em que a ficha morresse — com o piso da 25.2 gravado no dado, ao lado,
 * sem ninguem para o promover. E a 32.5-c outra vez, e tambem a 32.5-d: a regra
 * alcancava a segunda familia e nunca havia rodado contra o dado que a acionaria,
 * porque os 21 anuncios da vitrine tinham ficha — 21 de 21.
 *
 * ENTAO A REGRA PASSA A SER MECANISMO DO MOLDE, nunca intencao de quem chama:
 * todo chamador entrega os DOIS links crus e esta funcao decide qual sobe.
 *
 * E O DEGRAU SOBE COM A BUSCA, que e a metade que mente se ficar para tras: o
 * rotulo do botao sai de `rodametria_casca_rotulo_da_loja()`, que diz "Ver na
 * Shopee" para ficha e "Ver ofertas na Shopee" para busca. Botao que abre uma
 * PAGINA DE BUSCA dizendo "Ver na Shopee" promete uma ficha que nao existe mais.
 */
if ( ! function_exists( 'rodametria_casca_escada_de_compra' ) ) {
function rodametria_casca_escada_de_compra( $item ) {
	$ficha = isset( $item['url'] ) ? trim( (string) $item['url'] ) : '';
	$busca = isset( $item['url_busca'] ) ? trim( (string) $item['url_busca'] ) : '';

	if ( '' !== $ficha ) {
		/* A ficha vive: ela e o botao, e a busca DESCE — nunca sai. */
		return array(
			'url'        => $ficha,
			'url_busca'  => $busca,
			/* `degrau_de_compra`, E NAO `degrau`, DESDE 16/11/2026 (item 3 do
			   despacho da ronda daquele dia): nesta ilha `degrau_da_escada`,
			   `degrau_escolhido` e o `degrau` de `escada_medida` guardam o
			   degrau da escada de PALAVRA-CHAVE da 25.6, e o campo da vitrine
			   chamado so `degrau` guardava o da escada de LINK DE COMPRA da
			   25.1. Duas escadas, um nome: quem lesse o banco pela 25.1 lia
			   "loja oficial do fabricante" em 24 anuncios de revendedor. */
			'degrau_de_compra' => isset( $item['degrau_de_compra'] ) ? (int) $item['degrau_de_compra'] : 0,
			'piso_subiu' => false,
			'tem_saida'  => true,
		);
	}

	if ( '' !== $busca ) {
		/* A ficha nao existe ou morreu: A BUSCA SOBE E VIRA O BOTAO, e o degrau
		   sobe com ela para 4, que e o degrau do link de busca na 25.1. A linha
		   discreta sai: com a busca NO botao, repeti-la abaixo seria o mesmo
		   link duas vezes no mesmo cartao. */
		return array(
			'url'        => $busca,
			'url_busca'  => '',
			'degrau_de_compra' => 4,
			'piso_subiu' => true,
			'tem_saida'  => true,
		);
	}

	/* NEM FICHA NEM BUSCA. Este e o UNICO mundo em que o cartao nao tem saida de
	   compra, e ele e defeito da 19.1 pela 25.2 ("item sem `url_busca` e defeito
	   da 19.1, sempre, em qualquer degrau") — nao um estado que a tela conserta.
	   Quem decide o que fazer com ele e quem chama: o cartao nao se imprime, e a
	   tabela nomeia o anuncio com a celula dizendo que falta a saida, porque a
	   secao 7 manda TODO item do banco ser nomeado uma vez em cada resposta. */
	return array(
		'url'        => '',
		'url_busca'  => '',
		'degrau_de_compra' => 0,
		'piso_subiu' => false,
		'tem_saida'  => false,
	);
}
}

/**
 * O CARTAO DE COMPRA (32.1, item 5). Foto, marca e modelo, a especificacao que
 * fez o produto entrar, preco com data da coleta, botao de loja.
 *
 * Produto SEM imagem nao some do resultado: aparece com espaco reservado neutro
 * (secao 6 — "perder a recomendacao tecnica certa por falta de foto e trocar o
 * certo pelo bonito"). Hoje nenhum registro desta ilha tem foto, e e por isso
 * que o espaco reservado nasce junto com o cartao, em vez de depois.
 *
 * Preco NUNCA e cravado como atual (secao 7): ou nao sai, ou sai com a data da
 * coleta ao lado.
 */
if ( ! function_exists( 'rodametria_casca_cartao_de_compra' ) ) {
function rodametria_casca_cartao_de_compra( $item ) {
	/* A ESCADA DA 25.2 DECIDE, E ELA ESTA NUMA FUNCAO SO (ver acima). Este
	   cartao NAO escolhe mais o link: ele recebe os dois crus e pergunta.
	   So nao se imprime quando NAO HA SAIDA NENHUMA — nem ficha nem busca —,
	   que pela 25.2 e defeito de banco e nao estado de tela. */
	$escada = rodametria_casca_escada_de_compra( $item );
	if ( ! $escada['tem_saida'] ) {
		return '';
	}
	$url    = $escada['url'];
	$rotulo = rodametria_casca_rotulo_da_loja(
		isset( $item['programa'] ) ? $item['programa'] : '',
		$escada['degrau_de_compra'] );

	$html = '<li class="rdm-molde-cartao">';

	if ( ! empty( $item['imagem']['url'] ) ) {
		$img = $item['imagem'];
		/* O `alt` E VAZIO QUANDO ELE SERIA O NOME QUE ESTE CARTAO IMPRIME TRES
		   LINHAS ABAIXO, e a comparacao e feita aqui porque ESTA funcao e a
		   unica que sabe que as duas cadeias ficam encostadas (11/11/2026).

		   MEDIDO NO AR as 19h2xZ de 11/11/2026, nos 8 cartoes com foto de
		   `/veiculos/patinete-eletrico/` e `/veiculos/bicicleta-eletrica/`: o
		   atributo e o `<p class="rdm-molde-cartao-nome">` seguinte serviam a
		   MESMA cadeia, de 60 a 120 caracteres. Para quem usa leitor de tela e o
		   titulo do anuncio anunciado DUAS vezes por cartao. E tem a metade de
		   voz: o `alt` e esta ilha descrevendo a imagem com as palavras dela, e a
		   cadeia copiada diz `Suporta Ate 150kg` sem o verbo que nomeia quem
		   declarou — numa ilha cuja tese e que o numero do anuncio engana (26, e o
		   item 4 do despacho de 09/11, que ancorou a regua no VERBO). Na tela a
		   frase de escopo do carrossel diz de onde a cadeia vem; no atributo nao
		   ha vizinho nenhum.

		   A COPIA NASCE NO COLETOR: `coletar-oferta.py` grava `imagem.alt` com o
		   `nome_do_registro()`, entao o campo e o mesmo dado duas vezes, e sera
		   assim em toda coleta nova. Consertar so o coletor deixaria no ar o que
		   ja foi colhido; a comparacao aqui atravessa a coleta seguinte, que e a
		   licao que a 25.11 escreveu nesta mesma ilha hoje.

		   ATRIBUTO VAZIO E UMA AFIRMACAO, e ela e verdadeira aqui: a imagem e
		   redundante porque a pagina imprime o nome ao lado dela. `alt` que
		   DESCREVA a foto continua sendo servido, porque o que sai e so a COPIA —
		   e e isso que `alts_que_repetem_a_prosa_vizinha()` mede no ar.

		   > SUPERADO EM 18/11/2026 NA METADE QUE IMPORTA, E O PARAGRAFO FICA
		   > PORQUE A OUTRA METADE SEGUE CERTA. A frase "`alt` que DESCREVA a foto
		   > continua sendo servido" descrevia um mundo que nao existia: nenhum
		   > `alt` que descrevesse a foto chegava ao banco, porque o gerador
		   > gravava o NOME ali. Entao "o que sai e so a COPIA" era, na pratica,
		   > "o que sai e TODO `alt`". Medido: 20 de 20 registros com foto, 7 de 7
		   > fotos no ar com `alt=""`. O item 1 do despacho de 18/11 fechou isso
		   > pela ponta do gerador — ver a guarda logo abaixo. */
		/* ESTA GUARDA PASSOU A SER ULTIMO RECURSO EM 18/11/2026, E A CAUSA E QUE
		   ELA ESTAVA DISPARANDO SEMPRE. Ela nasceu em 11/11 para o leitor de tela
		   nao ouvir o titulo duas vezes por cartao, e isso continua certo. O que
		   ninguem havia medido e que o GERADOR gravava `imagem.alt` com o MESMO
		   `nome` que este cartao imprime tres linhas abaixo — entao a igualdade
		   era verdadeira em TODO cartao, e as duas decisoes, certas sozinhas,
		   COMPUNHAM `alt=""` em toda foto de produto da ilha, para sempre: medido
		   no banco de 18/11, igual em 20 de 20 registros com foto, e no ar nas 7
		   fotos servidas. `alt=""` declara imagem DECORATIVA, e leitor de tela
		   pula a unica coisa da pagina que mostra o veiculo.

		   AGORA O `alt` VEM ESCRITO PELA ILHA (`alt_da_foto()` do gerador: a
		   classe do veiculo da propria pagina, mais a procedencia da foto, que e
		   da loja), e a trava do gerador RECUSA gravar vitrine com `alt` vazio ou
		   igual ao nome. Logo esta guarda nao tem como disparar — ela fica porque
		   banco velho pode chegar aqui, e porque a afirmacao que ela faz continua
		   verdadeira no mundo em que as duas cadeias forem iguais. */
		$alt_da_foto = isset( $img['alt'] ) ? (string) $img['alt'] : '';
		if ( $alt_da_foto === (string) $item['nome'] ) {
			$alt_da_foto = '';
		}
		$html .= '<img class="rdm-molde-cartao-foto" src="' . esc_url( $img['url'] ) . '"'
			. ' width="' . (int) ( isset( $img['largura'] ) ? $img['largura'] : 320 ) . '"'
			. ' height="' . (int) ( isset( $img['altura'] ) ? $img['altura'] : 320 ) . '"'
			. ' loading="lazy" decoding="async"'
			/* O `alt` NAO REPETE O NOME QUE O CARTAO IMPRIME TRES LINHAS ABAIXO
			   (11/11/2026). O padrao `$img['alt'] ?: $item['nome']` servia, nos 8
			   cartoes com foto das duas paginas de familia, a MESMA cadeia no
			   atributo e no `<p class="rdm-molde-cartao-nome">` encostado nele:
			   para quem usa leitor de tela, o titulo do anuncio — 60 a 120
			   caracteres — anunciado DUAS vezes por cartao. E tem a metade de
			   voz: o `alt` e a ilha descrevendo a imagem com as palavras dela, e
			   a cadeia copiada diz `Suporta Ate 150kg` sem o verbo que nomeia
			   quem declarou, numa ilha cuja tese e que o numero do anuncio engana
			   (26, e o item 4 do despacho de 09/11, que ancorou a regua no VERBO).
			   Na tela a frase de escopo do carrossel diz de onde a cadeia vem; no
			   atributo nao ha vizinho nenhum.
			   ATRIBUTO VAZIO E UMA AFIRMACAO, e ela e verdadeira aqui: a imagem
			   e redundante porque a pagina imprime o nome ao lado dela. `alt` que
			   DESCREVA a foto continua passando — o portao mede igualdade com o
			   vizinho, nao redacao —, e o dia em que o banco trouxer `imagem.alt`
			   escrito para a foto, ele e servido. */
			. ' alt="' . esc_attr( $alt_da_foto ) . '">';
	} else {
		$html .= '<span class="rdm-molde-cartao-sem-foto" aria-hidden="true"></span>';
	}

	$html .= '<p class="rdm-molde-cartao-nome">'
		. esc_html( rodametria_casca_nome_de_anuncio( $item['nome'] ) ) . '</p>';

	if ( ! empty( $item['especificacao'] ) ) {
		$html .= '<p class="rdm-molde-cartao-spec">' . esc_html( $item['especificacao'] ) . '</p>';
	}
	if ( ! empty( $item['preco'] ) ) {
		$html .= '<p class="rdm-molde-cartao-preco"><span class="rdm-num">'
			. esc_html( $item['preco'] ) . '</span>'
			. ( empty( $item['preco_nota'] ) ? '' :
				' <span class="rdm-molde-cartao-preco-nota">' . esc_html( $item['preco_nota'] ) . '</span>' )
			. '</p>';
	}

	$html .= '<a class="rdm-molde-cartao-botao" href="' . esc_url( $url ) . '"'
		. ' rel="sponsored noopener" target="_blank">' . esc_html( $rotulo ) . '</a>';

	/* A OUTRA METADE DA 25.2, e ela e literal: "quando existir e estiver viva,
	   ela vira o botao e a busca desce para a linha discreta `Veja todos
	   disponiveis aqui` logo abaixo". Ficha de produto apodrece — foi assim que
	   quatro dos nove links da clubedomosaico morreram em doze horas — e a busca
	   nao esgota e nao some. Enquanto a ficha vive, ela converte melhor; no dia
	   em que morrer, esta linha e a saida que a pessoa ja tinha na tela.

	   Ela so sai quando ha ficha: com a busca NO botao, repeti-la aqui seria o
	   mesmo link duas vezes no mesmo cartao — e quem decide isso agora e a
	   escada, que zera `url_busca` justamente no mundo em que o piso subiu. */
	if ( '' !== $escada['url_busca'] ) {
		$html .= '<a class="rdm-molde-cartao-todos" href="' . esc_url( $escada['url_busca'] ) . '"'
			. ' rel="sponsored noopener" target="_blank">'
			. esc_html( rodametria_casca_rotulo_do_piso() ) . '</a>';
	}

	$html .= '</li>';

	return $html;
}
}

/**
 * O BLOCO DE COMPRA inteiro (32.1, item 5): carrossel horizontal de cartoes com
 * scroll-snap em CSS puro, mais o aviso de comissao em uma linha.
 *
 * A 32.5 mede o PRIMEIRO BOTAO DE COMPRA antes de 1.400 px, e a secao 7 proibe
 * bloco vazio: "nenhum item fica sem saida de compra". Quando a lista chega
 * vazia este componente NAO imprime silencio — imprime a causa que a pagina
 * mediu, que e a outra metade da mesma secao 7.
 */
/**
 * O PISO DA 25.2 DENTRO DO BLOCO DE COMPRA QUE NASCEU SEM CARTAO (25/11/2026).
 *
 * O DEFEITO QUE ELA EXISTE PARA FECHAR FOI MEDIDO NO AR, nas QUATRO categorias
 * que a F1 devolve, executando o formulario e contando `a[href*="shopee"]` no
 * documento depois de cada resposta: quatro medicoes, quatro ZEROS. A home — a
 * ferramenta principal desta ilha — servia o bloco "À venda agora nesta
 * categoria" com a frase certa sobre a ausencia e com NENHUMA porta de compra, e
 * o piso daquelas prateleiras estava publicado no banco desde 16/11.
 *
 * E ELE E A 25.2-c UM ANDAR ACIMA DA PAGINA DE PRODUTO, que pagou a MESMA classe
 * seis dias antes em `/veiculos/moto-eletrica/`: naquele dia o piso morava dentro
 * do bloco da vitrine, e o bloco da vitrine e o que nao nasce quando o mercado
 * nao serve produto. Aqui o bloco nasce, e estava nascendo mudo.
 *
 * POR QUE O CONSERTO MORA NA CASCA E NAO NA F1 (32.6-b): o bloco de compra e o
 * mesmo componente nas quatro familias de pagina desta ilha. Com a decisao aqui,
 * ferramenta nova nasce sem poder servir bloco vazio sem piso, e a que nao tem
 * piso para passar recebe a frase da ausencia em vez de silencio.
 *
 * AS DUAS SAIDAS, E A 25.2-c REGRA 2 SO CONHECE ESTAS DUAS: com `url_busca` no
 * dado, a pagina SERVE o piso com `rel="sponsored noopener"`; sem ela, a pagina
 * DIZ que esta sem link de loja hoje. Nunca `href` vazio — que nao e botao morto
 * e sim um botao que RECARREGA A PROPRIA PAGINA com o rotulo da loja do lado, a
 * cicatriz de 30/10/2026 nesta mesma ilha.
 *
 * A FRASE VEM DO CHAMADOR quando ele a tiver, porque nas ferramentas desta ilha
 * texto de tela nao se escreve dentro do snippet (secao 8 e 32.4): o molde mora
 * no arquivo de dado, para a mesma frase servir o HTML pre-renderizado e a
 * recomputacao no navegador. Quem nao passar frase recebe a desta casca, que
 * promete a BUSCA e nunca a lista conferida.
 *
 * OS GANCHOS `data-rdm-piso-*` SAO PARA O NAVEGADOR TROCAR O DESTINO sem
 * remontar componente: a categoria da F1 muda a cada troca de campo, e a
 * prateleira muda com ela.
 */
/**
 * OS TRES MUNDOS DO BLOCO DE COMPRA, NUMA PORTA SO (25/11/2026, 19h2xZ).
 *
 * O DEFEITO MEDIDO NO AR, na revisao 145, a 390 px, no navegador: `/` e
 * `/peso-maximo-patinete-eletrico/` serviam a barra fixa do telefone com o botao
 * `Por que nao indicamos` apontando para `#comprar` — e dentro de `#comprar`
 * havia 1 link de compra VISIVEL, com `rel="sponsored noopener"`, que e o piso
 * da 25.2 desembarcado na vespera. A barra NEGAVA o que o bloco servia, nas
 * DUAS paginas que ganharam o piso no dia anterior.
 *
 * E ELE E O ITEM 3 DE 09/11/2026 COM O SINAL TROCADO. Naquele dia o rotulo
 * prometia produto onde o bloco dizia que nao havia; hoje ele promete
 * EXPLICACAO onde o bloco serve link de loja. A causa nao e o rotulo: e a
 * CONTAGEM que o decide. `rodametria_casca_rotulo_do_atalho()` nasceu em 09/11
 * conhecendo DOIS mundos — tem cartao, nao tem —, e o bloco de compra passou a
 * ter TRES em 25/11, quando o piso entrou no ramo sem cartao. O terceiro mundo
 * — sem cartao, COM saida de compra — nao existia quando aquela funcao foi
 * escrita, e ela o le como se fosse o segundo.
 *
 * E A LICAO QUE A PASSADA ANTERIOR PRE-REGISTROU NO `ESTADO.md` ACERTOU O ALVO:
 * *"quem acrescentar a uma pagina a PRIMEIRA coisa de uma familia roda os
 * portoes que diziam `nao se aplica` naquela pagina ANTES de desembarcar"*. O
 * portao de pixel foi um; este rotulo e outro, e o portao que o vigia
 * (`ferramentas/teste-barra-de-compra.php`) estava VERDE sobre um mundo de dois
 * estados que o ar nao tem mais.
 *
 * POR QUE UMA FUNCAO E NAO UM `if` EM CADA LADO (20.7): o ramo do bloco e o
 * rotulo da barra sao DUAS declaracoes do mesmo fato, e duas declaracoes do
 * mesmo fato comecam iguais e so uma sobe — foi exatamente isto que aconteceu
 * ontem. Com a decisao aqui, o bloco e a barra nao podem discordar por
 * construcao, e ferramenta nova herda os tres mundos sem ninguem se lembrar
 * deste paragrafo.
 *
 * E ELA E PURA DE PROPOSITO: a bancada a exercita sobre mundos fabricados, sem
 * WordPress e sem rede.
 */
if ( ! function_exists( 'rodametria_casca_estado_do_bloco' ) ) {
function rodametria_casca_estado_do_bloco( $itens, $piso ) {
	if ( count( (array) $itens ) ) {
		return 'cartoes';
	}

	$piso = (array) $piso;
	$url  = isset( $piso['url_busca'] ) ? trim( (string) $piso['url_busca'] ) : '';

	return '' === $url ? 'sem-saida' : 'piso';
}
}

if ( ! function_exists( 'rodametria_casca_piso_do_bloco' ) ) {
function rodametria_casca_piso_do_bloco( $piso ) {
	$piso = (array) $piso;
	$url  = isset( $piso['url_busca'] ) ? trim( (string) $piso['url_busca'] ) : '';
	$frase = isset( $piso['frase'] ) ? trim( (string) $piso['frase'] ) : '';

	/* A MESMA PORTA QUE O ROTULO DA BARRA (25/11/2026): este `if` era o segundo
	   lugar do snippet a decidir se existe saida de compra, e o rotulo do atalho
	   era o terceiro. Tres leituras do mesmo campo sao duas que um dia
	   discordam, e foi assim que a barra passou a negar o bloco. */
	if ( 'piso' !== rodametria_casca_estado_do_bloco( array(), $piso ) ) {
		/* A AUSENCIA E DITA, NUNCA MAQUIADA (20.8). */
		return '<p class="rdm-molde-compra-piso rdm-molde-compra-piso-sem"'
			. ' data-rdm-piso-frase>'
			. esc_html( '' !== $frase ? $frase
				: 'Esta tela também está sem link para a loja hoje.' )
			. '</p>';
	}

	if ( '' === $frase ) {
		$frase = 'A busca da loja onde a gente colhe os preços continua aberta, e '
			. 'ela é a lista da loja, do jeito que ela vier — não uma lista '
			. 'conferida por nós.';
	}

	return '<p class="rdm-molde-compra-piso" data-rdm-piso-frase>'
		. esc_html( $frase ) . '</p>'
		. '<p class="rdm-molde-compra-piso-link" data-rdm-piso>'
		. '<a href="' . esc_url( $url ) . '" rel="sponsored noopener"'
		. ' target="_blank" data-rdm-piso-link>'
		. esc_html( rodametria_casca_rotulo_do_piso() ) . '</a></p>'
		/* A DIVULGACAO ANDA COM O LINK, E O GANCHO EXISTE PARA ELA ANDAR TAMBEM
		   QUANDO O LINK SAI PELO NAVEGADOR: a F1 troca de categoria sem recarregar
		   a pagina, e categoria sem prateleira esconde o link. Frase de comissao de
		   pe sem link na tela e promessa de comissao que nao existe — o avesso do
		   que a secao 7 cobra, e o tipo de sobra que so aparece no mundo que o
		   servidor nunca serve. */
		. '<p class="rdm-molde-compra-comissao" data-rdm-piso-comissao>Link de afiliado: '
		. 'a gente recebe comissão da loja se você comprar, e o preço para você é o '
		. 'mesmo.</p>';
}
}

if ( ! function_exists( 'rodametria_casca_bloco_de_compra' ) ) {
function rodametria_casca_bloco_de_compra( $titulo, $itens, $frase_de_escopo, $causa_se_vazio = '', $piso = array() ) {
	$cartoes = '';
	foreach ( (array) $itens as $item ) {
		$cartoes .= rodametria_casca_cartao_de_compra( $item );
	}

	/* A MESMA FRASE NAO SAI DUAS VEZES, E ISTO FOI MEDIDO NO AR EM 06/11/2026.
	 *
	 * Com a vitrine VAZIA este componente imprimia o `frase_de_escopo` e o
	 * `causa_se_vazio`, um embaixo do outro — e quando a ferramenta nao tem o que
	 * vender as duas frases sao a MESMA COISA, porque a causa do escopo vazio E a
	 * causa de nao haver cartao. A F1 passa o mesmo texto nos dois argumentos (e
	 * nao estava errada em passar: ela tem um texto e precisa preencher dois
	 * campos), e a HOME foi ao ar hoje de manha servindo o paragrafo inteiro
	 * DUPLICADO: `rdm-molde-compra-escopo` e `rdm-molde-compra-vazio` identicos,
	 * com as mesmas 14 contagens, medidos um ao lado do outro no HTML servido.
	 *
	 * E NENHUM PORTAO VIA, porque nenhum comparava os dois paragrafos entre si:
	 * cada um, sozinho, e a frase certa. E a familia exata do bloco de compra da
	 * F2 em 29/10/2026, que "dizia a mesma coisa tres vezes" — e a licao de la
	 * nao havia viajado para este componente.
	 *
	 * O CONSERTO MORA AQUI E NAO NO CHAMADOR, pela 32.6-b: com ele na casca,
	 * ferramenta nova nasce sem poder cometer isto, e a que passa um texto so
	 * continua passando um texto so. */
	/* O RAMO SAI DE `rodametria_casca_estado_do_bloco()` E NAO DE `'' === $cartoes`
	   (25/11/2026): e a MESMA expressao que decide o rotulo da barra fixa, e e por
	   isso que as duas nao podem mais discordar. */
	$estado = rodametria_casca_estado_do_bloco( $itens, $piso );

	$duplicada = ( 'cartoes' !== $estado
		&& '' !== trim( (string) $causa_se_vazio )
		&& trim( (string) $frase_de_escopo ) === trim( (string) $causa_se_vazio ) );

	$html = '<section class="rdm-molde-compra" id="comprar">';
	$html .= '<h2 class="rdm-molde-compra-titulo">' . esc_html( $titulo ) . '</h2>';
	if ( ! $duplicada ) {
		$html .= '<p class="rdm-molde-compra-escopo">' . esc_html( $frase_de_escopo ) . '</p>';
	}

	if ( 'cartoes' !== $estado ) {
		/* O PISO DA 25.2 NO BLOCO QUE NASCEU VAZIO (25/11/2026, item 1 do despacho
		   da ronda de hoje), E ELE VEM ANTES DA CAUSA — pela MESMA razao de PIXEL
		   que a caixa de ausencia da pagina de produto escreveu em 19/11: a 32.5
		   poe teto de 1.400 px no PRIMEIRO botao de compra a 390 px, e este e a
		   UNICA saida de compra que o bloco sem cartao tem.
		   MEDIDO NO AR a 390 px as 16h4xZ de 25/11/2026, e nao deduzido: com o piso
		   DEPOIS da causa o botao da home caiu em 1.792 px e o portao de pixel desta
		   ilha REPROVOU. A causa ocupa 144 px naquela pagina.
		   E A LEITURA NAO PERDE NADA: o titulo do bloco promete produto, a frase do
		   piso diz na hora o que ha — a busca da loja, e nao uma lista conferida —, o
		   botao vem, e a causa de nao haver lista conferida vem embaixo, inteira.
		   Quem quer sair tem para onde; quem quer entender le. */
		$html .= rodametria_casca_piso_do_bloco( $piso );
		$html .= '<p class="rdm-molde-compra-vazio">' . esc_html( $causa_se_vazio ) . '</p>';
	} else {
		$html .= '<ul class="rdm-molde-carrossel">' . $cartoes . '</ul>';
		$html .= '<p class="rdm-molde-compra-comissao">Link de afiliado: a gente recebe '
			. 'comissão da loja se você comprar, e o preço para você é o mesmo.</p>';
	}

	$html .= '</section>';

	return $html;
}
}

/**
 * O ROTULO DO BOTAO DE ATALHO DA BARRA FIXA, DERIVADO DA MESMA LISTA QUE MONTA O
 * BLOCO DE COMPRA (09/11/2026, item 3 do despacho da ronda de hoje).
 *
 * O DEFEITO MEDIDO: a barra fixa trazia `Ver produtos` ESCRITO A MAO no molde,
 * nas tres ferramentas. Em `/` o destino `#comprar` serve *"Nao temos o que
 * recomendar aqui, e a causa e de ficha e nao de estoque"*; em
 * `/peso-maximo-patinete-eletrico/` serve *"nenhum deles tem oferta aberta hoje.
 * Nao montamos vitrine com item sem link de loja, porque o botao que nao leva a
 * lugar nenhum e pior que a ausencia dele"*. A pagina escrevia essa frase e
 * servia, acima dela, um botao prometendo produto. O gate do bloco NAO era o
 * defeito — o catalogo das duas paginas foi lido antes da acusacao, e nos dois
 * casos a ausencia e legitima. O defeito era o ROTULO.
 *
 * E E A MESMA FAMILIA DO ITEM 1 DE 06/11, com tres dias de diferenca: naquele
 * dia o ESTADO do cartao da home virou derivado de
 * `rodametria_casca_url_do_slug()` — "nenhum dos dois se escreve a mao, e e isso
 * que faz a quarta ferramenta nascer certa sem ninguem se lembrar deste
 * paragrafo" —, e esta barra ficou com o texto fixo. A licao viajou pela metade.
 *
 * A ESCOLHA, E ELA ERA ENTRE DUAS OPCOES DEFENSAVEIS (19.2): esconder a barra ou
 * trocar o rotulo. ESCOLHI TROCAR, e o motivo nao e gosto: a barra carrega o
 * NUMERO DA RESPOSTA da ferramenta, que e o produto desta ilha, e ela existe
 * para manter esse numero visivel enquanto a pessoa rola no telefone. Esconde-la
 * quando nao ha produto puniria a pessoa pela falta de oferta, tirando dela a
 * resposta que ela veio buscar. O bloco de compra SEMPRE tem o que dizer —
 * cartoes, ou a causa de nao haver —, entao o atalho continua levando a um lugar
 * que responde; o que muda e a promessa.
 *
 * POR QUE A LISTA E NAO UM BOOLEANO: o argumento e a MESMA `$itens` que vai para
 * `rodametria_casca_bloco_de_compra()`. Booleano seria uma segunda declaracao do
 * mesmo fato (20.7), e quem a calculasse de cabeca erraria no dia em que o bloco
 * passasse a filtrar item. Lista igual, decisao igual, por construcao.
 */
if ( ! function_exists( 'rodametria_casca_rotulo_do_atalho' ) ) {
function rodametria_casca_rotulo_do_atalho( $itens, $piso ) {
	switch ( rodametria_casca_estado_do_bloco( $itens, $piso ) ) {
		case 'cartoes':
			return 'Ver produtos';
		case 'piso':
			/* A BARRA PROMETE A LOJA E NUNCA A LISTA CONFERIDA, que e a mesma
			   disciplina da frase do piso logo acima — *"e a lista da loja, nao
			   uma lista conferida contra a regra"*. `Ver produtos` aqui diria que
			   ha vitrine, e nao ha; `Por que nao indicamos` diria que nao ha
			   saida, e ha. O rotulo curto e de proposito: ele mora num botao de
			   barra fixa a 390 px, ao lado do numero da resposta. */
			return 'Ver na loja';
	}

	return 'Por que não indicamos';
}
}

/**
 * A BARRA FIXA DO RODAPE NO CELULAR (32.1, ultima linha): numero do resultado e
 * botao para o bloco de compra, aparecendo quando o bloco de compra esta fora
 * da tela. Quem a mostra e a esconde e o JS do wp_footer; ela nasce escondida
 * para quem esta sem JavaScript nao receber barra que nao fecha.
 *
 * `$itens` E OBRIGATORIO E NAO TEM PADRAO, de proposito (09/11/2026, item 3).
 * Padrao `array()` daria a quem esquecesse o argumento o rotulo de "nao ha
 * produto" numa pagina COM produto — e padrao que mente calado e exatamente o
 * defeito que esta funcao acabou de pagar. Quem esquecer o argumento e pego
 * ANTES do ar, por `ferramentas/teste-barra-de-compra.php`, que conta os
 * argumentos de toda chamada no repositorio. A guarda e o portao, nunca um
 * padrao complacente.
 *
 * `$piso` E O QUINTO E TAMBEM NAO TEM PADRAO (25/11/2026), PELO MESMO MOTIVO E
 * PELA MEDICAO QUE O COBROU. Padrao `array()` aqui daria o rotulo de "nao ha
 * saida" a uma pagina COM o piso da 25.2 no bloco — que e, letra por letra, o
 * defeito medido no ar na revisao 145 em `/` e `/peso-maximo-patinete-eletrico/`.
 * O argumento e o MESMO que vai para `rodametria_casca_bloco_de_compra()`, e o
 * portao compara as duas expressoes.
 */
if ( ! function_exists( 'rodametria_casca_barra_fixa' ) ) {
function rodametria_casca_barra_fixa( $rotulo, $numero, $unidade, $itens, $piso ) {
	return '<div class="rdm-molde-barra" data-rdm-barra hidden>'
		. '<span class="rdm-molde-barra-num"><span class="rdm-molde-barra-rotulo">'
		. esc_html( $rotulo ) . '</span> <span class="rdm-num" data-rdm-barra-numero>'
		. esc_html( $numero ) . '</span> <span>' . esc_html( $unidade ) . '</span></span>'
		/* O GANCHO `data-rdm-barra-atalho` EXISTE PARA A F1 (25/11/2026): a
		   categoria dela muda no NAVEGADOR, a prateleira muda com ela, e com a
		   prateleira muda o estado do bloco. Sem o gancho o rotulo ficaria certo
		   no carregamento e mentiria na primeira troca de campo — e a camada do
		   navegador e justamente a que nenhum portao de ar enxerga. */
		. '<a class="rdm-molde-barra-botao" href="#comprar" data-rdm-barra-atalho>'
		. esc_html( rodametria_casca_rotulo_do_atalho( $itens, $piso ) ) . '</a></div>';
}
}

/* ===========================================================================
 * 7. A FOLHA — tokens do DESIGN.md e o molde
 *
 * Sai no wp_head porque e folha de estilo, nao script, e porque folha no rodape
 * pisca a pagina crua antes de pintar. O que a secao 8 proibe no rodape e JS e
 * CSS DENTRO do retorno do shortcode — isto nao esta dentro de shortcode
 * nenhum.
 * ======================================================================== */

/* ===========================================================================
 * 7-a. A FOLHA SAI SEM OS PROPRIOS COMENTARIOS — UM LUGAR SO, PARA AS TRES
 * FOLHAS DESTA ILHA (bloco 7, 04/11/2026)
 *
 * O DEFEITO, medido no ar as 19h2xZ de 04/11/2026 nas 9 URLs do sitemap: as
 * folhas DESTA ilha serviam 23 comentarios de CSS e 7.486 bytes na home e na
 * F2, 24 e 7.866 nas tres de produto, 24 e 7.827 nas quatro institucionais.
 * Na pagina da F2 isso e 10,6% do CSS que esta ilha escreve e 85,6% de TODOS
 * os bytes de comentario que a pagina serve — os outros 17 sao one-liners do
 * proprio WordPress, de 41 a 103 bytes, que nao sao desta ilha e nao saem
 * daqui. E tres desses comentarios nomeiam uma rotina desta pasta
 * (`conferir-32-5-no-navegador.mjs`), um deles diz `bancada`, e varios trazem
 * numero de secao do contrato e prosa de bastidor — tudo o que a 32.4 proibe.
 *
 * POR QUE NENHUM PORTAO VIA: a regua de bastidor desta ilha e a da ronda leem
 * o TEXTO VISIVEL, e `corpo_da_pagina()` tira `<script>` e `<style>` antes de
 * medir — com razao, porque ali mora CSS e nao prosa. So que a 32.4 nao e
 * sobre o que o leitor VE: e sobre o que a pagina SERVE, e e o fonte que a
 * visao geral de IA ingere.
 *
 * O COMENTARIO FICA NO REPOSITORIO, que e o lugar dele (secao 3) — foi ele que
 * pagou a 32.5-d duas vezes nesta ilha. O que muda e que ele nao sai na folha
 * impressa. E muda EM UM LUGAR, para as tres folhas, porque a 32.5-c e
 * literal: regra que nasce na folha de um snippet e nao viaja para as irmas e
 * a doenca que esta ilha ja pagou.
 *
 * COMO NAO SE QUEBRA CSS TIRANDO COMENTARIO, e isto e a parte dificil: `/*`
 * pode aparecer DENTRO de string (`content:"/* "`) e dentro de `url(...)` sem
 * quote, e um removedor ingenuo corta a declaracao no meio. Entao as strings e
 * as `url()` cruas sao consumidas INTEIRAS pela mesma varredura, antes de
 * qualquer `/*` dentro delas ser visto. As duas travas estao medidas em
 * `ferramentas/teste-folha-sem-comentario.php`, com os mundos FABRICADOS.
 * ======================================================================== */

if ( ! function_exists( 'rodametria_casca_css_sem_comentario' ) ) {
/**
 * Tira os comentarios de uma folha de estilo, sem tocar em mais nada.
 *
 * SAO DUAS PASSADAS, e a primeira existe por um motivo de CSS e nao de gosto:
 * comentario COLADO entre dois caracteres de palavra (`a/*c* /b`) separa dois
 * tokens, e tira-lo como nada colaria os dois num terceiro que ninguem
 * escreveu. Essa passada o troca por UM espaco. A segunda tira todo o resto
 * como nada. Nenhuma folha desta ilha tem o caso colado hoje — a passada
 * existe para o dia em que tiver, e o portao do chao a prova num mundo
 * fabricado.
 *
 * AS DUAS PASSADAS RODAM O MESMO PADRAO, e nele a ordem e o que protege o CSS:
 * string entre aspas e `url(...)` sem quote entram como alternativas e sao
 * devolvidas INTACTAS. E so por consumi-las INTEIRAS que um `/*` dentro delas
 * nunca e lido como comentario — a varredura nunca COMECA dentro de uma
 * string, porque a string ja casou como um pedaco so. `content:"/*"` e
 * `url(data:image/svg+xml;...)` sobrevivem, e as duas estao medidas em
 * `ferramentas/teste-folha-sem-comentario.php`.
 *
 * COMENTARIO SEM FECHAR come o resto da folha, que e exatamente o que o
 * navegador faz. Nao se inventa um fechamento que o autor nao escreveu; o
 * portao do chao reprova folha desta ilha que tenha um.
 */
function rodametria_casca_css_sem_comentario( $css ) {
	$cauda = '|"(?:\\\\.|[^"\\\\])*"'
		. "|'(?:\\\\.|[^'\\\\])*'"
		. '|url\(\s*[^)"\']*\)';

	/* Passada 1: so o comentario COLADO entre dois caracteres de palavra. Os
	   vizinhos entram por lookbehind e lookahead, que nao os consomem — se
	   fossem consumidos, o caractere seguinte sairia da varredura. */
	$css = preg_replace_callback(
		'~(?<=[A-Za-z0-9_-])/\*.*?\*/(?=[A-Za-z0-9_-])' . $cauda . '~s',
		function ( $m ) {
			return ( '/*' === substr( $m[0], 0, 2 ) ) ? ' ' : $m[0];
		},
		(string) $css
	);

	/* Passada 2: todo o resto, inclusive o comentario sem fechar. */
	$css = preg_replace_callback(
		'~/\*.*?\*/|/\*.*$' . $cauda . '~s',
		function ( $m ) {
			return ( '/*' === substr( $m[0], 0, 2 ) ) ? '' : $m[0];
		},
		$css
	);

	/* Linha que ficou vazia, e espaco no fim de linha, sao rastro do
	   comentario e nao CSS. A quebra de linha fica, entao nada se cola. */
	$css = preg_replace( '~[ \t]+$~m', '', $css );
	$css = preg_replace( '~\n[ \t]*(?:\n[ \t]*)+~', "\n", $css );

	return trim( $css, "\n" );
}
}

if ( ! function_exists( 'rodametria_casca_abrir_folha' ) ) {
/**
 * Abre a captura da folha.
 *
 * O CSS continua escrito como HTML cru dentro do snippet — nenhum byte dele
 * muda de lugar no repositorio, e era isso que importava: a folha da casca tem
 * 600 linhas e reescreve-las para trocar QUEM as imprime seria mexer na
 * variavel errada. A captura entrega o texto a funcao acima, e a tag `<style>`
 * passa a ser escrita por ela, em um lugar so, para as tres folhas.
 */
function rodametria_casca_abrir_folha() {
	ob_start();
}
}

if ( ! function_exists( 'rodametria_casca_fechar_folha' ) ) {
/** Fecha a captura e imprime a folha, sem um comentario.
 *
 * CADA FUNCAO EM SEU PROPRIO `if ( ! function_exists() )`, e isto nao e estilo:
 * o `teste-f2.py` mede, no fonte, que toda funcao de nivel superior da casca
 * esta atras de uma guarda — e ele REPROVOU a primeira versao deste bloco, que
 * punha as duas sob a mesma. Guarda compartilhada mente no dia em que uma das
 * duas existir e a outra nao.
 */
function rodametria_casca_fechar_folha( $id ) {
	$css = ob_get_clean();
	echo "\n" . '<style id="' . esc_attr( $id ) . '">' . "\n"
		. rodametria_casca_css_sem_comentario( $css ) . "\n</style>\n";
}
}

/* ==========================================================================
 * O ROTEIRO SERVIDO NAO LEVA OS PROPRIOS COMENTARIOS (32.4-b, 11/11/2026)
 *
 * A 32.4-b NASCEU NESTA ILHA EM 04/11/2026 E FOI APLICADA A UMA METADE SO DA
 * PAGINA. Ela tirou os comentarios da FOLHA e deixou os do ROTEIRO, e o
 * defeito que isso guardou esta medido no ar as 13h2xZ de 11/11/2026, nas 10
 * URLs do sitemap: os quatro blocos `<script>` desta ilha servem 14
 * comentarios e 3.489 bytes, em 3 das 10 paginas. SEIS deles trazem
 * exatamente o vocabulario que a 32.4 proibe — um nomeia OUTRA ILHA do
 * arquipelago (*"a cicatriz que a clubedomosaico pagou em 12/10/2026"*), um
 * diz `despacho` e cita o numero de uma secao deste contrato (*"o item 2 do
 * despacho de 30/10/2026"*, *"32.5"*), e outros dizem `cerebro` e `secao`.
 *
 * E A CAUSA DE NINGUEM VER E A MESMA DE 04/11, UM ANDAR AO LADO: o portao que
 * nasceu naquele dia conta comentario dentro de `<style>` e nunca olhou
 * `<script>`; a regua de palavra de bastidor varre o HTML inteiro, mas com
 * uma LISTA, e nenhuma das palavras destes 14 comentarios estava nela. Entre a
 * regua que mede o lugar certo com a lista curta e a que tem a lista boa e
 * mede o lugar errado cabia o defeito inteiro. E A 32.5-c LITERAL: *"regra que
 * nao viaja para as irmas e a doenca que este molde ja pagou tres vezes"* — e
 * aqui ela nem precisou viajar para outra ilha, bastou nao atravessar a
 * pagina.
 *
 * TIRAR COMENTARIO DE JAVASCRIPT E MAIS PERIGOSO QUE DE CSS, e por tres
 * razoes que nao existem na folha:
 *
 *   1. `//` APARECE DENTRO DE TODA URL (`https://...`). Um removedor de linha
 *      ingenuo apaga o resto da linha a partir do `//` de `https://` e come o
 *      codigo que vinha depois. Medido hoje: ZERO `//` no roteiro servido
 *      desta ilha — mas o pacote de dado do rodape e `wp_json_encode` do
 *      banco, e banco ganha URL. A trava existe para esse dia.
 *   2. A QUEBRA DE LINHA FICA. Em JavaScript o fim de linha fecha instrucao
 *      sozinho (insercao automatica de ponto e virgula): comer a quebra junto
 *      com o `//` colaria duas instrucoes numa, e isso NAO e erro de sintaxe —
 *      e comportamento trocado em silencio.
 *   3. `/` ABRE EXPRESSAO REGULAR *ou* DIVIDE, e as duas se escrevem igual: so
 *      a POSICAO as separa. Esta ilha tem duas expressoes regulares por
 *      ferramenta (o separador de milhar e o molde de `{chave}`), e ler a
 *      primeira como divisao faria a varredura entrar no meio dela.
 *
 * POR ISSO A VARREDURA AQUI E DE CARACTERE, e nao de expressao regular como a
 * da folha: string, template e expressao regular sao consumidos INTEIROS, e e
 * so por isso que um `/*` ou um `//` dentro deles nunca e lido como
 * comentario — a varredura nunca COMECA dentro de um literal.
 *
 * O QUE ELA NAO PROMETE, dito aqui porque promessa calada e pior que limite
 * escrito: a posicao da expressao regular e decidida por HEURISTICA (o ultimo
 * token significativo), que e o que todo destacador de sintaxe faz e nao e um
 * analisador de JavaScript. E comentario DENTRO da substituicao de um template
 * (`${/* ... * /}`) sobrevive, porque o template sai intacto — e o portao de
 * ar o acusa, porque ele conta o que a pagina SERVE e nao o que esta funcao
 * conseguiu tirar. O conserto, nesse dia, e mover o comentario para fora do
 * template.
 * ======================================================================== */

if ( ! function_exists( 'rodametria_casca_js_fim_do_literal' ) ) {
/**
 * Onde termina o literal que comeca em $i (aspas simples, dupla ou template).
 *
 * Devolve a posicao DEPOIS do fechamento. Literal sem fechar come o resto do
 * roteiro, que e o que o navegador faz — nao se inventa um fechamento que o
 * autor nao escreveu.
 */
function rodametria_casca_js_fim_do_literal( $js, $i ) {
	$n    = strlen( $js );
	$abre = $js[ $i ];
	$i++;
	while ( $i < $n ) {
		$c = $js[ $i ];
		if ( '\\' === $c ) {
			$i += 2;
			continue;
		}
		if ( $c === $abre ) {
			return $i + 1;
		}
		if ( '`' === $abre && '$' === $c && $i + 1 < $n && '{' === $js[ $i + 1 ] ) {
			$i = rodametria_casca_js_fim_da_substituicao( $js, $i + 1 );
			continue;
		}
		$i++;
	}

	return $n;
}
}

if ( ! function_exists( 'rodametria_casca_js_fim_da_substituicao' ) ) {
/**
 * Onde termina o `${...}` que comeca na chave em $i.
 *
 * A substituicao de um template e CODIGO, e dentro dela cabe outra string,
 * outro template e outra chave. Sem contar as chaves, um `}` de dentro
 * fecharia a substituicao cedo e o resto do template seria lido como codigo.
 */
function rodametria_casca_js_fim_da_substituicao( $js, $i ) {
	$n           = strlen( $js );
	$profundidade = 0;
	while ( $i < $n ) {
		$c = $js[ $i ];
		if ( "'" === $c || '"' === $c || '`' === $c ) {
			$i = rodametria_casca_js_fim_do_literal( $js, $i );
			continue;
		}
		if ( '{' === $c ) {
			$profundidade++;
			$i++;
			continue;
		}
		if ( '}' === $c ) {
			$profundidade--;
			$i++;
			if ( $profundidade <= 0 ) {
				return $i;
			}
			continue;
		}
		$i++;
	}

	return $n;
}
}

if ( ! function_exists( 'rodametria_casca_js_abre_regex' ) ) {
/**
 * A `/` que vem agora abre expressao regular, ou divide?
 *
 * Decide pelo ULTIMO TOKEN SIGNIFICATIVO ja emitido, que e a unica informacao
 * que separa as duas em JavaScript. Comeco de arquivo abre. Operador, abre
 * parentese, virgula, dois pontos e chave abrem. Nome, numero, fecha
 * parentese e fecha colchete dividem. E as palavras que esperam expressao
 * (`return /x/.test(s)`) abrem, porque sem elas a divisao ganharia o caso mais
 * comum de todos.
 *
 * `}` ABRE, e a escolha esta aqui para ser derrubada por quem medir o
 * contrario: fim de BLOCO abre (`if(a){b}/re/.test(s)`), fim de objeto
 * literal divide (`({}) / 2`), e as duas terminam no mesmo caractere. O
 * segundo caso praticamente nao se escreve; o primeiro, sim.
 */
function rodametria_casca_js_abre_regex( $emitido ) {
	$t = rtrim( $emitido );
	if ( '' === $t ) {
		return true;
	}
	$ultimo = substr( $t, -1 );
	if ( false !== strpos( '(,=:[!&|?{};+-*%~^<>', $ultimo ) ) {
		return true;
	}
	if ( preg_match( '~(?:^|[^A-Za-z0-9_$])(return|typeof|case|in|of|new|delete|void|do|else|yield|await|instanceof|throw)$~', $t ) ) {
		return true;
	}

	return false;
}
}

if ( ! function_exists( 'rodametria_casca_js_fim_da_regex' ) ) {
/**
 * Onde termina a expressao regular que comeca na `/` em $i.
 *
 * A CLASSE DE CARACTERE E O PONTO: dentro de `[...]` uma `/` crua e legal e
 * NAO fecha a expressao (`/[/]/` e valida). Quem nao conta a classe fecha a
 * expressao no meio dela.
 */
function rodametria_casca_js_fim_da_regex( $js, $i ) {
	$n      = strlen( $js );
	$classe = false;
	$i++;
	while ( $i < $n ) {
		$c = $js[ $i ];
		if ( '\\' === $c ) {
			$i += 2;
			continue;
		}
		if ( "\n" === $c || "\r" === $c ) {
			/* Expressao regular nao atravessa linha. Se chegou aqui, aquela
			   `/` era divisao e a heuristica errou: devolve a propria `/`
			   sozinha, em vez de engolir a linha. */
			return $i;
		}
		if ( '[' === $c ) {
			$classe = true;
		} elseif ( ']' === $c ) {
			$classe = false;
		} elseif ( '/' === $c && ! $classe ) {
			$i++;
			/* As bandeiras (`g`, `i`, `u`...) fazem parte do literal. */
			while ( $i < $n && preg_match( '~[A-Za-z]~', $js[ $i ] ) ) {
				$i++;
			}

			return $i;
		}
		$i++;
	}

	return $n;
}
}

if ( ! function_exists( 'rodametria_casca_js_sem_comentario' ) ) {
/**
 * Tira os comentarios de um roteiro, sem tocar em mais nada.
 *
 * Comentario COLADO entre dois caracteres de palavra vira UM espaco, pelo
 * mesmo motivo do CSS: para o JavaScript sao dois tokens, e cola-los inventa
 * um terceiro que ninguem escreveu. Comentario de BLOCO sem fechar come o
 * resto, como no navegador. Comentario de LINHA para na quebra e A QUEBRA
 * FICA.
 */
function rodametria_casca_js_sem_comentario( $js ) {
	$js    = (string) $js;
	$n     = strlen( $js );
	$saida = '';
	$i     = 0;

	while ( $i < $n ) {
		$c = $js[ $i ];

		if ( "'" === $c || '"' === $c || '`' === $c ) {
			$fim    = rodametria_casca_js_fim_do_literal( $js, $i );
			$saida .= substr( $js, $i, $fim - $i );
			$i      = $fim;
			continue;
		}

		if ( '/' === $c && $i + 1 < $n && '*' === $js[ $i + 1 ] ) {
			$fecha = strpos( $js, '*/', $i + 2 );
			$fim   = ( false === $fecha ) ? $n : $fecha + 2;
			$antes  = ( '' === $saida ) ? '' : substr( $saida, -1 );
			$depois = ( $fim < $n ) ? $js[ $fim ] : '';
			if ( '' !== $antes && '' !== $depois
				&& preg_match( '~[A-Za-z0-9_$]~', $antes )
				&& preg_match( '~[A-Za-z0-9_$]~', $depois ) ) {
				$saida .= ' ';
			}
			$i = $fim;
			continue;
		}

		if ( '/' === $c && $i + 1 < $n && '/' === $js[ $i + 1 ] ) {
			$i += strcspn( $js, "\n\r", $i );
			continue;
		}

		if ( '/' === $c && rodametria_casca_js_abre_regex( $saida ) ) {
			$fim    = rodametria_casca_js_fim_da_regex( $js, $i );
			$saida .= substr( $js, $i, $fim - $i );
			$i      = $fim;
			continue;
		}

		$saida .= $c;
		$i++;
	}

	/* Linha que ficou vazia, e espaco no fim de linha, sao rastro do
	   comentario e nao codigo. A quebra de linha fica, entao nada se cola e a
	   insercao automatica de ponto e virgula continua vendo o que via. */
	$saida = preg_replace( '~[ \t]+$~m', '', $saida );
	$saida = preg_replace( '~\n[ \t]*(?:\n[ \t]*)+~', "\n", $saida );

	return trim( $saida, "\n" );
}
}

if ( ! function_exists( 'rodametria_casca_abrir_roteiro' ) ) {
/**
 * Abre a captura do roteiro.
 *
 * O JavaScript continua escrito como HTML cru dentro do snippet, com o
 * `<?php echo wp_json_encode( ... ); ?>` do pacote de dado no lugar onde
 * sempre esteve — nenhum byte dele muda de lugar no repositorio. A captura
 * entrega o texto JA RESOLVIDO a funcao acima, e a tag `<script>` passa a ser
 * escrita por ela, em um lugar so, para os quatro roteiros: roteiro novo nasce
 * dentro do conserto, sem ninguem se lembrar dele (32.5-c).
 */
function rodametria_casca_abrir_roteiro() {
	ob_start();
}
}

if ( ! function_exists( 'rodametria_casca_fechar_roteiro' ) ) {
/** Fecha a captura e imprime o roteiro, sem um comentario. */
function rodametria_casca_fechar_roteiro( $id ) {
	$js = ob_get_clean();
	echo "\n" . '<script id="' . esc_attr( $id ) . '">' . "\n"
		. rodametria_casca_js_sem_comentario( $js ) . "\n</script>\n";
}
}

add_action( 'wp_head', function () {
	?>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Barlow:wght@400;600&family=Barlow+Semi+Condensed:wght@700&family=JetBrains+Mono:wght@500&display=swap">
<?php rodametria_casca_abrir_folha(); ?>
:root{
  --rdm-tinta:#13212B; --rdm-verde:#0A6B4C; --rdm-verde-claro:#3FC08E;
  --rdm-alerta:#8F4A00; --rdm-legenda:#4A5A66; --rdm-piso:#F6F8F7;
  --rdm-superficie:#FFFFFF; --rdm-traco:#D3DAD7;
  --rdm-verde-fundo:#E8F3EE; --rdm-alerta-fundo:#FBF1E6;
  --rdm-e1:4px; --rdm-e2:8px; --rdm-e3:12px; --rdm-e4:16px;
  --rdm-e5:24px; --rdm-e6:32px; --rdm-e7:48px; --rdm-e8:64px;
}
html{-webkit-text-size-adjust:100%}
body.rdm{margin:0;background:var(--rdm-piso);color:var(--rdm-tinta);
  font-family:Barlow,system-ui,-apple-system,"Segoe UI",sans-serif;
  font-size:1.0625rem;line-height:1.6}
body.rdm *{box-sizing:border-box}
body.rdm img{max-width:100%;height:auto}
.rdm-faixa{max-width:960px;margin:0 auto;padding:0 16px}
body.rdm h1,body.rdm h2,body.rdm h3{font-family:"Barlow Semi Condensed",Barlow,sans-serif;
  font-weight:700;line-height:1.18;margin:0 0 var(--rdm-e3)}
body.rdm h1{font-size:2.25rem}
body.rdm h2{font-size:1.75rem;margin-top:var(--rdm-e6)}
body.rdm h3{font-size:1.25rem;margin-top:var(--rdm-e5)}
body.rdm p{margin:0 0 var(--rdm-e4);max-width:68ch}
.rdm-num,body.rdm .rdm-num{font-family:"JetBrains Mono",ui-monospace,monospace;
  font-weight:500;font-variant-numeric:tabular-nums}
body.rdm a{color:var(--rdm-verde);text-underline-offset:2px}
body.rdm a:focus-visible,body.rdm button:focus-visible,body.rdm summary:focus-visible,
body.rdm select:focus-visible,body.rdm input:focus-visible{outline:2px solid var(--rdm-verde);outline-offset:2px}

/* cabecalho e marca */
.rdm-cabecalho{background:var(--rdm-superficie);border-bottom:1px solid var(--rdm-traco)}
.rdm-cabecalho .rdm-faixa{display:flex;align-items:center;justify-content:space-between;
  gap:var(--rdm-e4);min-height:72px}
.rdm-marca{display:inline-flex;align-items:center;gap:var(--rdm-e3);text-decoration:none;color:inherit}
.rdm-marca .rdm-simbolo{display:block;flex:0 0 auto}
.rdm-marca-texto{display:flex;flex-direction:column;gap:2px}
.rdm-marca-nome{font-family:"Alfa Slab One",Georgia,serif;font-size:1.25rem;letter-spacing:.01em;line-height:1}
.rdm-marca-linha{font-family:Barlow,sans-serif;font-weight:600;font-size:.6875rem;
  text-transform:uppercase;letter-spacing:.32em;color:var(--rdm-legenda);
  border-top:2px solid var(--rdm-traco);border-bottom:2px solid var(--rdm-traco);padding:2px 0}
.rdm-marca-negativa{color:#FFF}
.rdm-marca-negativa .rdm-marca-linha{color:#FFF;border-color:rgba(255,255,255,.45)}

/* menu */
.rdm-nav-botao{display:none;align-items:center;gap:var(--rdm-e2);background:none;
  border:1px solid var(--rdm-traco);border-radius:var(--rdm-e1);padding:8px 12px;
  font:600 .9375rem Barlow,sans-serif;color:var(--rdm-tinta);cursor:pointer}
.rdm-nav-barras{display:inline-block;width:16px;height:2px;background:var(--rdm-tinta);
  box-shadow:0 5px 0 var(--rdm-tinta),0 -5px 0 var(--rdm-tinta)}
.rdm-nav-lista{display:flex;gap:var(--rdm-e5);list-style:none;margin:0;padding:0}
.rdm-nav-lista a{font-weight:600;font-size:.9375rem;color:var(--rdm-tinta);text-decoration:none}
.rdm-nav-lista a:hover,.rdm-nav-lista a[aria-current=page]{text-decoration:underline;
  text-decoration-color:var(--rdm-verde);text-decoration-thickness:2px}

/* trilha */
.rdm-trilha{margin:var(--rdm-e4) 0 var(--rdm-e3)}
.rdm-trilha ol{display:flex;flex-wrap:wrap;gap:var(--rdm-e2);list-style:none;margin:0;padding:0;
  font-size:.8125rem;color:var(--rdm-legenda)}
.rdm-trilha li+li::before{content:"›";margin-right:var(--rdm-e2);color:var(--rdm-traco)}
.rdm-trilha a{color:var(--rdm-legenda)}

/* conteudo */
.rdm-pagina{padding:var(--rdm-e2) 0 var(--rdm-e8)}
body.rdm .rdm-promessa{font-size:1.125rem;color:var(--rdm-legenda);margin-bottom:var(--rdm-e5)}

/* formulario de ferramenta */
.rdm-f-formulario{background:var(--rdm-superficie);border:1px solid var(--rdm-traco);
  border-radius:var(--rdm-e2);padding:var(--rdm-e4);margin:0 0 var(--rdm-e4)}
.rdm-f-campos{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:var(--rdm-e3)}
.rdm-f-campo{display:flex;flex-direction:column;gap:var(--rdm-e1)}
.rdm-f-campo label{font-weight:600;font-size:.875rem}
.rdm-f-campo select,.rdm-f-campo input{font:500 1rem "JetBrains Mono",ui-monospace,monospace;
  padding:9px 10px;border:1px solid var(--rdm-traco);border-radius:var(--rdm-e1);
  background:var(--rdm-superficie);color:var(--rdm-tinta);width:100%}
.rdm-f-campo .rdm-f-dica{font-family:Barlow,sans-serif;font-size:.75rem;color:var(--rdm-legenda)}
body.rdm .rdm-f-acao{margin-top:var(--rdm-e3)}
.rdm-f-botao{background:var(--rdm-tinta);color:#FFF;border:0;border-radius:var(--rdm-e1);
  padding:12px 20px;font:600 1rem Barlow,sans-serif;cursor:pointer}

/* O PIVO DA F1 — um par de radios no MESMO NIVEL VISUAL dos dois numeros.
   A 1.1 da especificacao e literal: "nunca um checkbox abaixo do botao de
   calcular". `fieldset` cru tem borda e recuo do navegador, que neste molde
   apareceriam como uma caixa dentro da caixa: os dois sao zerados e o campo
   passa a se parecer com os irmaos dele na grade. `legend` vira o rotulo, com o
   mesmo peso e tamanho do `label` dos outros campos.
   O radio recebe `accent-color` da tinta da marca, que e a unica forma de
   colorir controle nativo sem reconstrui-lo — e reconstruir controle nativo
   custa teclado e leitor de tela, que e o que a 22.8 protege. */
.rdm-f-campo-pivo{border:0;padding:0;margin:0;min-width:0}
.rdm-f-campo-pivo>legend{font-weight:600;font-size:.875rem;padding:0;margin:0 0 var(--rdm-e1)}
.rdm-f-radio{display:flex;align-items:center;gap:var(--rdm-e2);
  font:500 .9375rem Barlow,sans-serif;padding:7px 10px;margin:0 0 var(--rdm-e1);
  border:1px solid var(--rdm-traco);border-radius:var(--rdm-e1);
  background:var(--rdm-superficie);cursor:pointer}
.rdm-f-radio:last-of-type{margin-bottom:var(--rdm-e1)}
.rdm-f-radio input{width:auto;margin:0;accent-color:var(--rdm-tinta);flex:0 0 auto}
.rdm-f-radio:has(input:checked){border-color:var(--rdm-tinta);
  box-shadow:inset 0 0 0 1px var(--rdm-tinta)}

/* A PERGUNTA DA FERRAMENTA NA HOME, e ela e H2 e nao H1: o H1 da home e a
   identidade da ilha e esta indexado. */
body.rdm .rdm-f1-pergunta{margin:0 0 var(--rdm-e3)}

/* A CAMADA 2 DA F1 — bloco SEPARADO com titulo proprio (1.2 da especificacao:
   "fundi-las numa frase e o defeito que a secao 7 nomeia"). O titulo e menor que
   um H2 de secao de propósito: ele rotula um bloco dentro da resposta, nao uma
   secao da pagina. */
.rdm-f1-municipal{border-left:3px solid var(--rdm-traco);padding:0 0 0 var(--rdm-e3);
  margin:0 0 var(--rdm-e4)}
body.rdm .rdm-f1-municipal-titulo{font-size:1rem;margin:0 0 var(--rdm-e1)}
body.rdm .rdm-f1-municipal p:last-child{margin-bottom:0}

/* AS RESSALVAS DA 1.4 — abaixo do bloco de compra, e elas NAO sao rodape. */
.rdm-f1-ressalva{margin:0 0 var(--rdm-e5)}

/* A F3 — "aguenta o meu peso?" (06/11/2026).
   Os TRES GRUPOS da 3.2 e o titulo de cada um. O titulo e menor que um H2 de
   secao, pelo mesmo motivo que o da camada municipal da F1: ele rotula um
   bloco DENTRO da resposta, nao uma secao da pagina. */
body.rdm .rdm-f3-grupo-titulo{font-size:1rem;margin:var(--rdm-e4) 0 var(--rdm-e1)}
body.rdm .rdm-f3-grupos > .rdm-f3-grupo-titulo:first-child{margin-top:0}
.rdm-f3-lista{margin:0 0 var(--rdm-e3);padding-left:var(--rdm-e4)}
.rdm-f3-lista li{margin:0 0 var(--rdm-e1)}

/* AS TRES REGRAS DE PARAGRAFO LEVAM `body.rdm`, E ISSO NAO E ESTILO: E A 32.5-d.
   Escritas sem o prefixo, elas PERDEM POR ESPECIFICIDADE para `body.rdm p`
   (0,1,1 contra 0,1,0) e a pagina serve a margem da generica. O portao de pixel
   reprovou esta pagina na primeira conferencia no ar, com o numero na mao:
   `.rdm-f3-convite` declarava `var(--rdm-e5)` e a pagina servia **16px onde o
   molde pedia 24px**. O conserto e por especificidade e NUNCA com `!important`,
   que e o que a propria 32.5-d manda. */
body.rdm .rdm-f3-ressalva{font-size:.9375rem;color:var(--rdm-legenda);
  margin:0 0 var(--rdm-e4)}

/* A FRASE DE LISTA VAZIA. Ela e a resposta quando a vitrine nao tem o que
   mostrar, entao NAO e legenda: tem o peso de texto normal, com o traco a
   esquerda dizendo que e um bloco e nao um paragrafo solto. */
body.rdm .rdm-f3-vazio{border-left:3px solid var(--rdm-traco);
  padding:0 0 0 var(--rdm-e3);margin:0 0 var(--rdm-e4)}

body.rdm .rdm-f3-convite{margin:0 0 var(--rdm-e5)}
.rdm-f3-contas{margin:0 0 var(--rdm-e5)}
.rdm-f3-data{color:var(--rdm-legenda)}

/* O AVISO DE QUEM ESTA SEM JAVASCRIPT. Legenda, nao alerta: a pagina continua
   respondendo, so nao responde ao que a pessoa escolheu. */
/* O aviso de JavaScript desligado (32.1-b). O SELETOR E DO MOLDE e nao da
   F1: ate 06/11/2026 ele se chamava `.rdm-f1-noscript`, e nome de familia
   preso a uma pagina e como a regra nao viaja para a irma (32.5-c). */
body.rdm .rdm-noscript{font-size:.9375rem;color:var(--rdm-legenda);
  background:var(--rdm-piso);border:1px dashed var(--rdm-traco);
  border-radius:var(--rdm-e1);padding:var(--rdm-e3);margin:0 0 var(--rdm-e4)}

/* MOLDE: caixa de resultado */
.rdm-molde-caixa{background:var(--rdm-superficie);border:2px solid var(--rdm-traco);
  border-radius:var(--rdm-e2);padding:var(--rdm-e4);margin:0 0 var(--rdm-e4)}
.rdm-molde-caixa-verde{border-color:var(--rdm-verde);background:var(--rdm-verde-fundo)}
.rdm-molde-caixa-alerta{border-color:var(--rdm-alerta);background:var(--rdm-alerta-fundo)}
body.rdm .rdm-molde-caixa-rotulo{font-size:.8125rem;text-transform:uppercase;letter-spacing:.08em;
  color:var(--rdm-legenda);margin:0 0 var(--rdm-e1)}
body.rdm .rdm-molde-caixa-numero{font-size:2.25rem;line-height:1.1;margin:0 0 var(--rdm-e3)}
.rdm-molde-caixa-unidade{font-size:1.25rem;color:var(--rdm-legenda)}
body.rdm .rdm-molde-caixa-frase{margin:0 0 var(--rdm-e2)}
body.rdm .rdm-molde-caixa-frase:last-child{margin-bottom:0}

/* ---------------------------------------------------------------------------
 * POR QUE TODA REGRA DO MOLDE DAQUI PARA BAIXO CARREGA `body.rdm`, e nao e
 * estilo: e a SEGUNDA METADE DA 32.5-d, medida em 04/11/2026 as 16h3xZ.
 *
 * Em 29/10 a 32.5-d achou que `body.rdm img{max-width:100%;height:auto}` vale
 * (0,1,2) e vence `.rdm-molde-cartao-foto`, que vale (0,1,0) — e o conserto
 * daquele dia pos `body.rdm` NO SELETOR DA FOTO. **So no da foto.** As outras
 * declaracoes do molde ficaram em (0,1,0), e `body.rdm p{margin:0 0 16px}`,
 * duas telas acima nesta mesma folha, vence TODAS elas pela mesma aritmetica.
 *
 * O QUE ISSO CUSTAVA, medido no navegador a 390 px nas 9 URLs do sitemap, com
 * a regua nova deste dia (`conferir-32-5-no-navegador.mjs --disputa`): 21
 * declaracoes do molde PERDIDAS so na pagina da F2, e tres delas dentro do
 * cartao, logo acima do botao que a 32.5 mede — `cartao-nome`, `cartao-spec` e
 * `cartao-preco` declaram `margin:0` e serviam 16 px cada uma. 48 px.
 *
 * E A IRONIA E EXATA: o bloco de telefone desta folha foi escrito em 29/10 para
 * COMPRAR PIXEL (`.rdm-molde-compra-escopo{margin-bottom:8px}`,
 * `.rdm-molde-compra-titulo{margin-bottom:4px;font-size:1.125rem}`), e nenhuma
 * dessas linhas nunca valeu um pixel: media query NAO acrescenta
 * especificidade, entao elas tambem perdiam para `body.rdm p` e `body.rdm h2`.
 * A pagina servia 16 px onde a folha pedia 8, 12 onde pedia 4, e corpo 22 px
 * onde pedia 18. E a familia da linha `height:44px` morta que a propria 32.5-d
 * achou tres telas abaixo — com uma diferenca que importa: aquela perdia para
 * uma IRMA, escrita depois com a mesma especificidade, e estas perdem para uma
 * regra GENERICA da casca, que ninguem le quando mexe no molde.
 *
 * O conserto e de ESPECIFICIDADE e nunca `!important`, pela 32.5-d item 2:
 * `body.rdm .rdm-molde-cartao-nome` vale (0,2,0) e vence `body.rdm p` (0,1,1).
 * As 24 regras foram prefixadas DE UMA VEZ, incluindo as das media queries, para
 * a ordem relativa entre elas nao mudar — prefixar metade seria trocar um
 * defeito calado por outro.
 *
 * E A TRAVA NASCEU NA MESMA PASSADA, porque esta classe ja voltou duas vezes:
 * `conferir-32-5-no-navegador.mjs` passou a comparar, em TODA pagina do molde,
 * a declaracao do molde com a regra generica que a disputa, e REPROVA quando a
 * generica vence E o valor servido discorda do declarado. Disputa que a
 * generica vence com o MESMO valor ele chama de LATENTE e imprime, em vez de
 * aprovar em silencio: foi exatamente assim que estas 48 px esperaram cinco
 * dias dentro de uma folha que parecia conferida.
 * ------------------------------------------------------------------------- */
/* MOLDE: bloco de compra e carrossel */
.rdm-molde-compra{margin:0 0 var(--rdm-e5)}
body.rdm .rdm-molde-compra-titulo{font-size:1.25rem;margin:0 0 var(--rdm-e2)}
body.rdm .rdm-molde-compra-escopo{color:var(--rdm-legenda);font-size:.9375rem;margin:0 0 var(--rdm-e3)}
body.rdm .rdm-molde-compra-vazio{color:var(--rdm-legenda);font-size:.9375rem;border-left:3px solid var(--rdm-traco);
  padding-left:var(--rdm-e3);margin:0}
body.rdm .rdm-molde-compra-comissao{font-size:.8125rem;color:var(--rdm-legenda);margin:var(--rdm-e3) 0 0}
/* O PISO DA 25.2 NO BLOCO VAZIO (25/11/2026). A frase e legenda; o LINK e botao,
   e ele e a unica saida de compra da tela quando nao ha cartao — por isso ele
   nao e uma linha discreta aqui, ao contrario da linha do piso dentro do cartao,
   onde a ficha e quem manda. O verde nao entra: pelo `DESIGN.md` ele aparece uma
   vez por tela e nesta tela ele e do veredito. */
body.rdm .rdm-molde-compra-piso{color:var(--rdm-legenda);font-size:.9375rem;margin:var(--rdm-e3) 0 var(--rdm-e2)}
body.rdm .rdm-molde-compra-piso-link{margin:0}
body.rdm .rdm-molde-compra-piso-link a{display:inline-block;font-weight:600;
  border:1px solid var(--rdm-traco);border-radius:var(--rdm-e2);
  padding:var(--rdm-e2) var(--rdm-e3);background:var(--rdm-superficie);color:var(--rdm-tinta)}
body.rdm .rdm-molde-compra-piso-sem{font-size:.9rem;margin:var(--rdm-e3) 0 0}
.rdm-molde-carrossel{display:flex;gap:var(--rdm-e3);list-style:none;margin:0;padding:0 0 var(--rdm-e2);
  overflow-x:auto;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch}
.rdm-molde-cartao{flex:0 0 232px;scroll-snap-align:start;background:var(--rdm-superficie);
  border:1px solid var(--rdm-traco);border-radius:var(--rdm-e2);padding:var(--rdm-e3);
  display:flex;flex-direction:column;gap:var(--rdm-e2)}
/* A FOTO E O RESERVADO TEM DE TER A MESMA ALTURA, E ISSO E REQUISITO DA 32.5 E
   NAO estetica: o reservado existe para a pagina nao PULAR quando a foto entra.
   Enquanto nenhum registro desta ilha tinha foto, esta regra nunca rodou contra
   uma foto de verdade — e ela estava QUEBRADA. Medido no ar a 390 px em
   29/10/2026, na primeira foto que a ilha teve: reservado 96 px, foto 182 px, e
   o primeiro botao de compra foi de 1.385 para 1.471 px, 71 acima do teto da
   32.5. A causa e de SELETOR, e e a familia da 32.5-c: `body.rdm img` vale
   (0,1,2) e vence `.rdm-molde-cartao-foto`, que vale (0,1,0), entao o
   `height:auto` daquela linha mandava na foto e a altura do molde era ignorada.
   Por isso o seletor da foto carrega `body.rdm` — para VENCER por especificidade,
   sem `!important`, que esconderia a disputa em vez de resolve-la. */
body.rdm .rdm-molde-cartao-foto,.rdm-molde-cartao-sem-foto{display:block;width:100%;height:120px;
  object-fit:contain;background:var(--rdm-piso);border-radius:var(--rdm-e1)}
body.rdm .rdm-molde-cartao-nome{font-weight:600;font-size:.9375rem;margin:0;line-height:1.3}
body.rdm .rdm-molde-cartao-spec{font-family:"JetBrains Mono",ui-monospace,monospace;font-size:.75rem;
  color:var(--rdm-legenda);margin:0}
body.rdm .rdm-molde-cartao-preco{font-size:1rem;margin:0}
.rdm-molde-cartao-preco-nota{font-family:Barlow,sans-serif;font-size:.6875rem;color:var(--rdm-legenda)}
.rdm-molde-cartao-botao{margin-top:auto;display:block;text-align:center;background:var(--rdm-tinta);
  color:#FFF;text-decoration:none;border-radius:var(--rdm-e1);padding:10px 12px;
  font-weight:600;font-size:.9375rem}
/* a linha discreta da 25.2, que so existe quando ha ficha. Ela vem DEPOIS do
   botao de proposito: a 32.5 mede o primeiro botao de compra, e saida secundaria
   acima da principal gastaria primeira tela com o elo mais fraco. O `margin-top`
   e zero porque o botao acima dele ja carrega o `margin-top:auto` do cartao. */
.rdm-molde-cartao-todos{display:block;text-align:center;font-size:.75rem;
  color:var(--rdm-legenda);text-decoration:underline;margin:0}

/* MOLDE: tabela pre-renderizada, visivel e nunca recolhida (32.1 item 6) */
.rdm-tabela-rolagem{overflow-x:auto;margin:0 0 var(--rdm-e4)}
.rdm-tabela{border-collapse:collapse;width:100%;background:var(--rdm-superficie);font-size:.9375rem}
.rdm-tabela caption{text-align:left;font-size:.8125rem;color:var(--rdm-legenda);padding:0 0 var(--rdm-e2)}
.rdm-tabela th,.rdm-tabela td{border:1px solid var(--rdm-traco);padding:8px 10px;text-align:left;
  vertical-align:top}
.rdm-tabela thead th{font-family:"Barlow Semi Condensed",sans-serif;font-size:.875rem;
  background:var(--rdm-piso)}
.rdm-tabela td.rdm-num,.rdm-tabela th.rdm-num{text-align:right;white-space:nowrap}

/* MOLDE: dobra */
.rdm-molde-dobra{background:var(--rdm-superficie);border:1px solid var(--rdm-traco);
  border-radius:var(--rdm-e2);margin:0 0 var(--rdm-e3)}
.rdm-molde-dobra>summary{cursor:pointer;padding:var(--rdm-e3) var(--rdm-e4);
  font-family:"Barlow Semi Condensed",sans-serif;font-weight:700;font-size:1.125rem;
  list-style:none;display:flex;align-items:center;gap:var(--rdm-e2)}
.rdm-molde-dobra>summary::-webkit-details-marker{display:none}
.rdm-molde-dobra>summary::before{content:"+";font-family:"JetBrains Mono",monospace;
  color:var(--rdm-verde);font-size:1.125rem}
.rdm-molde-dobra[open]>summary::before{content:"–"}
.rdm-molde-dobra-corpo{padding:0 var(--rdm-e4) var(--rdm-e4)}
.rdm-molde-dobra-corpo>:last-child{margin-bottom:0}

/* MOLDE: barra fixa do celular */
.rdm-molde-barra{display:none}

/* grupos de prestacao de contas (secao 7) */
.rdm-contas{list-style:none;margin:0 0 var(--rdm-e4);padding:0}
.rdm-contas>li{border-left:3px solid var(--rdm-traco);padding:0 0 0 var(--rdm-e3);
  margin:0 0 var(--rdm-e3)}
.rdm-contas b{font-family:"Barlow Semi Condensed",sans-serif}
.rdm-fonte{font-size:.8125rem;color:var(--rdm-legenda)}
.rdm-fonte a{color:var(--rdm-legenda)}

/* cartoes da home */
.rdm-cartoes{display:grid;grid-template-columns:repeat(auto-fit,minmax(248px,1fr));
  gap:var(--rdm-e3);list-style:none;margin:0 0 var(--rdm-e5);padding:0}
.rdm-cartoes>li{background:var(--rdm-superficie);border:1px solid var(--rdm-traco);
  border-radius:var(--rdm-e2);padding:var(--rdm-e4)}
.rdm-cartoes h3{margin:0 0 var(--rdm-e2);font-size:1.125rem}
body.rdm .rdm-cartoes p{font-size:.9375rem;margin:0 0 var(--rdm-e3)}
.rdm-cartao-estado{font-size:.8125rem;color:var(--rdm-legenda);margin:0}

/* A MALHA DE SINONIMO DA 30.4, e o CSS mora AQUI e nao no snippet de produto
   (24/11/2026). O bloco e servido em pagina de FERRAMENTA, e `rdm-malha{}` do
   rodametria-produto.php nao chega la: medido no HTML servido em 24/11, as duas
   paginas de ferramenta trazem ZERO ocorrencia de `rdm-malha{`. Classe com
   estilo que nao viaja com ela e lista sem borda nenhuma na tela. */
.rdm-malha-sinonimo{margin:var(--rdm-e6) 0 0}
.rdm-malha-sinonimo ul{list-style:none;padding:0;margin:0}
.rdm-malha-sinonimo li{padding:var(--rdm-e2) 0;border-top:1px solid var(--rdm-traco)}

/* rodape */
.rdm-rodape{background:var(--rdm-tinta);color:#FFF;margin-top:var(--rdm-e8);
  padding:var(--rdm-e6) 0 var(--rdm-e5)}
.rdm-rodape-links{display:flex;flex-wrap:wrap;gap:var(--rdm-e4);list-style:none;
  margin:var(--rdm-e4) 0;padding:0;font-size:.9375rem}
.rdm-rodape a{color:var(--rdm-verde-claro)}
.rdm-rodape-aviso,.rdm-rodape-creditos{color:rgba(255,255,255,.82);font-size:.8125rem;max-width:68ch}

/* ---------------------------------------------------------------------------
   AS REGRAS DE TELEFONE DO MOLDE, E CADA NUMERO AQUI SAI DE UMA MEDICAO A 390 px
   NUM NAVEGADOR DE VERDADE, NUNCA DE PALPITE.

   Medido as 11h2xZ de 29/10/2026 pelo conferir-32-5-no-navegador.mjs: o primeiro
   botao de compra da F2 estava a 1.730 px contra o teto de 1.400 da 32.5. A
   medicao dos blocos, um por um, disse onde estavam os pixels — e nao estavam
   onde a intuicao punha:

     84 px   de respiro do TEMA entre o cabecalho e a trilha, que nao e nosso
    144 px   a frase de promessa, em QUATRO linhas
    521 px   o formulario, com cinco campos de 100 px cada
    144 px   a frase de escopo do bloco de compra, em QUATRO linhas
     96 px   o espaco reservado da foto, por cartao, ANTES do botao
     77 px   a especificacao do cartao, em TRES linhas

   O corte foi feito nesses seis lugares e em nenhum outro: nenhuma palavra saiu
   da pagina (32.3), nenhum bloco mudou de ordem (32.1) e nenhuma afirmacao da
   bancada mudou. O que mudou foi densidade no telefone.
   --------------------------------------------------------------------------- */
@media (max-width:719px){
  body.rdm{font-size:1.0625rem}
  /* o respiro do tema acima da trilha: 84 px de espaco que nao e nosso */
  body.rdm .wp-site-blocks>*:first-child,
  body.rdm .wp-block-group.has-global-padding,
  body.rdm main{padding-top:0;margin-top:0}
  .rdm-pagina{padding-top:0}
  .rdm-trilha{margin-top:var(--rdm-e3)}
  /* o formulario: label, campo e dica mais juntos, e a dica menor */
  .rdm-f-formulario{padding:var(--rdm-e3)}
  .rdm-f-campos{gap:var(--rdm-e2) var(--rdm-e3)}
  .rdm-f-campo{gap:1px}
  .rdm-f-campo label{font-size:.8125rem;line-height:1.25}
  .rdm-f-campo select,.rdm-f-campo input{padding:7px 8px;font-size:.9375rem}
  .rdm-f-campo .rdm-f-dica{font-size:.6875rem;line-height:1.25}
  body.rdm .rdm-f-acao{margin-top:var(--rdm-e2)}
  .rdm-f-botao{padding:10px 16px;width:100%}
  /* a promessa e a frase de escopo: mesmo texto, linha mais densa */
  body.rdm .rdm-promessa{font-size:1rem;line-height:1.45;margin-bottom:var(--rdm-e4)}
  body.rdm .rdm-molde-compra-escopo{font-size:.875rem;line-height:1.4;margin-bottom:var(--rdm-e2)}
  /* o cartao: a 32.5 mede o BOTAO, e o espaco reservado da foto vinha antes
     dele. A secao 6 manda que produto sem foto apareca com espaco reservado
     neutro, e ele continua existindo.

     A LINHA `.rdm-molde-cartao-sem-foto{height:44px}` MORAVA AQUI E ESTAVA
     MORTA, e o comentario dela afirmava um numero que a pagina nunca serviu.
     Ela foi escrita em 29/10/2026 as 11h4xZ dizendo "44 px em vez de 96, porque
     no telefone esses 52 px sao do espaco mais caro da pagina" — e a regra de 96
     px, mais abaixo neste mesmo bloco de telefone, vem DEPOIS dela com a mesma
     especificidade e por isso vencia. MEDIDO no navegador a 390 px as 14h0xZ de
     29/10: o reservado serve **96 px**. Os 52 px nunca foram economizados, e a
     medicao de 1.385 px daquela manha foi feita COM 96. Afirmacao em comentario
     nao e medicao, e esta e da familia do numero de tela digitado: ela parece
     conferida. A linha saiu em vez de ser consertada porque o teto da 32.5 ja
     passa com 96, e trocar a altura agora mexeria no numero que o portao acabou
     de aprovar. */
  .rdm-molde-cartao{padding:var(--rdm-e2);gap:var(--rdm-e1)}
  body.rdm .rdm-molde-cartao-spec{font-size:.6875rem;line-height:1.3}
  body.rdm .rdm-molde-cartao-preco{font-size:.9375rem}
  .rdm-molde-cartao-botao{padding:9px 10px}
  /* SEGUNDA PASSADA, 29/10 as 11h4xZ: a primeira levou o botao de 1.730 para
     1.409 px — NOVE px acima do teto de 1.400. Nove px nao se resolve com
     palpite, entao a medicao foi refeita e o corte foi nos quatro blocos que
     ainda tinham folga, com margem para a pagina crescer um pouco sem voltar a
     reprovar: a caixa de resultado, o titulo e o respiro do bloco de compra, e
     a linha de preco do cartao, que gastava duas linhas para dizer o preco e a
     data. Nenhuma palavra saiu da pagina. */
  .rdm-molde-caixa{padding:var(--rdm-e3);margin-bottom:var(--rdm-e3)}
  body.rdm .rdm-molde-caixa-numero{margin-bottom:var(--rdm-e2)}
  body.rdm .rdm-molde-compra-titulo{font-size:1.125rem;margin-bottom:var(--rdm-e1)}
  .rdm-molde-carrossel{gap:var(--rdm-e2);padding-bottom:var(--rdm-e1)}
  body.rdm .rdm-molde-cartao-preco{line-height:1.25}
  body.rdm .rdm-molde-cartao-nome{font-size:.875rem}
  .rdm-f-formulario{margin-bottom:var(--rdm-e3)}
  body.rdm h1{font-size:1.75rem}
  body.rdm h2{font-size:1.375rem;margin-top:var(--rdm-e5)}
  .rdm-cabecalho .rdm-faixa{min-height:60px;flex-wrap:wrap}
  .rdm-marca-linha{display:none}
  .rdm-marca-nome{font-size:1.0625rem}
  .rdm-nav-botao{display:inline-flex}
  .rdm-nav-lista{display:none;flex-direction:column;gap:0;width:100%;
    border-top:1px solid var(--rdm-traco);margin:0 0 var(--rdm-e2)}
  .rdm-nav-lista>li{border-bottom:1px solid var(--rdm-traco)}
  .rdm-nav-lista a{display:block;padding:12px 0}
  .rdm-nav[data-aberto="1"] .rdm-nav-lista{display:flex}
  .rdm-f-campos{grid-template-columns:1fr 1fr}
  body.rdm .rdm-molde-caixa-numero{font-size:1.75rem}
  /* 32.5-c: a regra de telefone do molde alcanca TODA familia de cartao por
     seletor, e por isso ela mira a classe do MOLDE e nunca a de uma
     ferramenta. Cartao de 232 px no telefone de 390 px deixa a borda do
     seguinte visivel, que e o que convida a arrastar. */
  .rdm-molde-cartao{flex-basis:200px}
  body.rdm .rdm-molde-cartao-foto,.rdm-molde-cartao-sem-foto{height:96px}
  .rdm-molde-barra{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:40;
    align-items:center;justify-content:space-between;gap:var(--rdm-e3);
    background:var(--rdm-superficie);border-top:1px solid var(--rdm-traco);
    padding:10px 16px;box-shadow:0 -2px 8px rgba(19,33,43,.08)}
  .rdm-molde-barra[hidden]{display:none}
  .rdm-molde-barra-num{font-size:1.125rem}
  .rdm-molde-barra-rotulo{font-family:Barlow,sans-serif;font-size:.75rem;
    color:var(--rdm-legenda);display:block}
  .rdm-molde-barra-botao{background:var(--rdm-tinta);color:#FFF;text-decoration:none;
    border-radius:var(--rdm-e1);padding:10px 14px;font-weight:600;font-size:.9375rem;
    white-space:nowrap}
  body.rdm.rdm-com-barra{padding-bottom:72px}
}
@media (prefers-reduced-motion:reduce){body.rdm *{scroll-behavior:auto!important}}
<?php rodametria_casca_fechar_folha( 'rodametria-casca' ); ?>
	<?php
}, 8 );

add_filter( 'body_class', function ( $c ) {
	$c[] = 'rdm';

	return $c;
} );

/* ===========================================================================
 * 8. O JS DA CASCA — menu e barra fixa. NO RODAPE, SEMPRE.
 *
 * A secao 8 do contrato: "JS e CSS NUNCA vao dentro do que o shortcode
 * retorna — vao no wp_footer. O WordPress roda os filtros do the_content sobre
 * o retorno e converte o E-comercial duplo em entidade HTML, matando o script
 * inteiro. Foi o defeito que derrubou 5 calculadoras da Aquametria em
 * 08/09/2026."
 * ======================================================================== */

add_action( 'wp_footer', function () {
	?>
<?php rodametria_casca_abrir_roteiro(); ?>
(function(){
  var nav = document.querySelector('.rdm-nav');
  if (nav) {
    var botao = nav.querySelector('.rdm-nav-botao');
    if (botao) {
      botao.addEventListener('click', function(){
        var aberto = nav.getAttribute('data-aberto') === '1';
        nav.setAttribute('data-aberto', aberto ? '0' : '1');
        botao.setAttribute('aria-expanded', aberto ? 'false' : 'true');
      });
    }
  }

  var barra = document.querySelector('[data-rdm-barra]');
  var compra = document.getElementById('comprar');
  if (barra && compra) {
    document.body.classList.add('rdm-com-barra');
    var mostrar = function(visivel){
      if (visivel) { barra.removeAttribute('hidden'); }
      else { barra.setAttribute('hidden',''); }
    };
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function(entradas){
        entradas.forEach(function(e){ mostrar(!e.isIntersecting); });
      }, {threshold: 0.05}).observe(compra);
    } else {
      mostrar(true);
    }
  }
})();
<?php rodametria_casca_fechar_roteiro( 'rodametria-casca-js' ); ?>
	<?php
}, 30 );

/* ===========================================================================
 * 9. HIGIENE DO TEMA
 *
 * O que sai: emoji (requisicao extra e nenhum emoji nesta ilha), o bloco de
 * comentario do tema nas paginas, e o feed de comentarios. Nada aqui mexe em
 * robots, sitemap ou canonica — a porta de entrada da secao 29 e do WordPress e
 * continua sendo dele.
 * ======================================================================== */

remove_action( 'wp_head', 'print_emoji_detection_script', 7 );
remove_action( 'wp_print_styles', 'print_emoji_styles' );
add_filter( 'comments_open', function ( $aberto, $id ) {
	return is_page() ? false : $aberto;
}, 10, 2 );

/* ===========================================================================
 * 9-b. O SITEMAP E CURADORIA, NAO INVENTARIO (14.1)
 *
 * Medido no ar as 10h5xZ de 29/10/2026, na primeira passada do portao de ar:
 * o wp-sitemap.xml desta ilha publicava SEIS URLs e QUATRO delas eram lixo de
 * fabrica do WordPress — /2026/10/27/hello-world/, /sample-page/,
 * /category/uncategorized/ e /author/rodametria_gestor/ — contra as duas que a
 * ilha tem de verdade. A 14.1 e literal: "dominio novo tem orcamento de
 * rastreamento minusculo. Cada URL fraca gasta orcamento que uma pagina boa
 * precisaria, e ainda ensina ao Google que este site produz coisa que nao vale
 * voltar para buscar. O sitemap e curadoria, nao inventario".
 *
 * Duas coisas, e as duas sao conservadoras:
 *   (a) "Hello world!" e "Sample Page" vao para a LIXEIRA, nunca apagados —
 *       e a mesma decisao da casca da Robometria, e por isso o mesmo metodo:
 *       casa por slug E por titulo, nas duas linguas, e pula qualquer pagina
 *       que seja a home ou que a propria casca tenha criado.
 *   (b) os provedores de sitemap de AUTOR e de TAXONOMIA saem. Arquivo de autor
 *       e de categoria numa ilha de ferramenta nao e pagina de verdade: lista
 *       o que ja esta listado e nasce fina, que e o que a 14.4 recusa. Quando
 *       esta ilha tiver artigo (bloco 5 da fila), quem volta e o provedor de
 *       POST — nunca o de autor.
 * ======================================================================== */

if ( ! function_exists( 'rodametria_casca_limpar_padrao' ) ) {
function rodametria_casca_limpar_padrao() {
	$relato = array();
	$slugs   = array( 'hello-world', 'ola-mundo', 'sample-page',
		'pagina-exemplo', 'pagina-de-exemplo' );
	$titulos = array( 'Hello world!', 'Olá, mundo!', 'Ola, mundo!', 'Sample Page',
		'Página de exemplo', 'Pagina de exemplo' );

	$candidatos = get_posts( array(
		'post_type'        => array( 'post', 'page' ),
		'post_status'      => array( 'publish', 'draft', 'pending', 'private', 'future' ),
		'numberposts'      => 40,
		'orderby'          => 'ID',
		'order'            => 'ASC',
		'suppress_filters' => true,
	) );

	foreach ( $candidatos as $p ) {
		if ( get_post_meta( $p->ID, '_rodametria_id', true ) ) {
			continue;
		}
		if ( (int) get_option( 'page_on_front' ) === (int) $p->ID ) {
			continue;
		}
		if ( ! in_array( $p->post_name, $slugs, true )
			&& ! in_array( trim( $p->post_title ), $titulos, true ) ) {
			continue;
		}
		wp_trash_post( $p->ID );
		$relato[] = 'lixeira: ' . $p->post_type . ' #' . $p->ID . ' (' . $p->post_name . ')';
	}

	return $relato;
}
}

add_filter( 'wp_sitemaps_add_provider', function ( $provedor, $nome ) {
	if ( in_array( $nome, array( 'users', 'taxonomies' ), true ) ) {
		return false;
	}

	return $provedor;
}, 10, 2 );

/* ===========================================================================
 * 9-c. CURADORIA NAO E SO O SITEMAP: A URL FRACA TAMBEM TEM DE DEIXAR DE SER
 *      SERVIDA (14.1, a outra metade da decisao de 29/10/2026)
 *
 * MEDIDO NO AR EM 03/12/2026 as 10h2xZ-10h4xZ, pela execucao que foi atras do
 * numero que a leitura semanal de 02/12 deixou sem dono: o Search Console
 * conhece 41 URLs desta ilha contra as 11 do sitemap, com 10 em
 * "Rastreada - nao indexada", numa ilha com `primeira_indexacao: null` e ZERO
 * impressao em quatro semanas.
 *
 * A SECAO 9-b ACIMA REMOVEU OS PROVEDORES DE SITEMAP de autor e de taxonomia em
 * 29/10, e esta certa. Mas remover do INVENTARIO nao e a URL deixar de EXISTIR:
 * o proprio comentario da secao 9 diz, com todas as letras, "Nada aqui mexe em
 * robots, sitemap ou canonica". As URLs continuaram servidas em 200, fora do
 * sitemap e dentro do orcamento de rastreamento. A 14.1 e literal nas duas
 * metades: "o sitemap e curadoria, nao inventario — e, quase sempre, [a pagina]
 * nao deveria existir".
 *
 * O QUE FOI MEDIDO, com os controles que fazem disto defeito e nao fato do
 * WordPress:
 *
 *   (1) `/page/N/` responde 200 para QUALQUER N, nas 11 paginas. Na HOME o
 *       corpo e a home BYTE A BYTE — `diff` de /page/7/ contra / devolve DUAS
 *       linhas, a classe do <body> e a canonica — e a canonica declarada e
 *       `https://rodametria.com.br/7/`, que responde 404. Ou seja: um conjunto
 *       ILIMITADO de copias da home, cada uma apontando a canonica para uma
 *       pagina que nao existe.
 *   (2) O CONTROLE QUE FECHA A AFIRMACAO: as outras DEZ paginas canonicalizam
 *       a propria paginacao CERTO (`/veiculos/page/99/` -> `/veiculos/`).
 *       Mesmo site, mesmo WordPress, mesma passada: 10 certas e 1 errada, logo
 *       e defeito da home paginada e nao comportamento do motor.
 *   (3) `/category/uncategorized/` responde 200 com ZERO post, sem canonica,
 *       com `<h1>Categoria: </h1>` vazio e com slug em ingles numa ilha que
 *       escreve em portugues.
 *   (4) `/author/rodametria_gestor/` e `/?author=1` respondem 200 com ZERO
 *       post — e PUBLICAM O LOGIN DA CONTA de administracao no <title> e na
 *       URL. As duas foram nomeadas por escrito em 29/10 como lixo de fabrica
 *       e as duas seguiram no ar por 35 dias.
 *   (5) E O SEGUNDO CONTROLE, que diz de que tamanho e o conserto: `/tag/teste/`,
 *       `/2026/11/03/` e `/?m=202611` JA respondem 404 nesta ilha, e
 *       `/nao-existe-xyz-controle/` tambem (a porta de entrada da 29.2 esta sa).
 *       Arquivo vazio de categoria e de autor sao as DUAS classes que nao
 *       fecham sozinhas.
 *
 * O QUE ESTA SECAO FAZ, e sao duas travas e nenhuma reescrita:
 *   (a) paginacao PEDIDA sem nada para paginar responde 404. O que conta como
 *       "ha o que paginar" e medido na propria consulta — `max_num_pages` para
 *       listagem e os pedacos de `<!--nextpage-->` para pagina singular —,
 *       nunca suposto. Paginacao de verdade continua passando intacta.
 *   (b) arquivo de categoria, etiqueta, taxonomia, autor ou data com ZERO
 *       registro responde 404. Arquivo com registro continua passando.
 *
 * E ELA NAO TOCA O `.htaccess` NEM A REESCRITA, de proposito: a porta de
 * entrada da secao 29 e do WordPress, esta ilha ja a viu cair SEIS vezes, e
 * trava de indexacao nao e lugar para mexer nela. Isto e um guarda em
 * `template_redirect`, que roda DEPOIS de a consulta resolver e nao participa
 * de rota virtual nenhuma — e as tres URLs da 29.2 (`/wp-sitemap.xml`,
 * `/robots.txt`, `/wp-json/`) saem do guarda pela primeira linha dele.
 *
 * O QUE FOI MEDIDO E DELIBERADAMENTE NAO MEXIDO, dito porque silencio parece
 * esquecimento: os 11 `/feed/` e o `/comments/feed/` respondem 200 e FICAM.
 * Feed vazio nao e copia de pagina, nao disputa canonica com ninguem e matar
 * feed e decisao de produto, nao conserto de indexacao. Fica medido aqui para
 * a proxima execucao nao o redescobrir como novidade.
 *
 * O QUE ACONTECE DE VERDADE, MEDIDO NO AR EM DUAS RODADAS DE 03/12/2026, E
 * NENHUMA DAS DUAS FOI O QUE ESTA SECAO PREVIU — fica escrito porque previsao
 * corrigida por medicao e o unico tipo de previsao que vale guardar:
 *
 *   `/page/N/`          -> **301** para `/`            (a 9-c previa 404)
 *   `/veiculos/page/N/` -> **301** para `/veiculos/`   (a 9-c previa 404)
 *
 * E A MESMA PAGINACAO PELA FORMA DE QUERY SERVIA OUTRO DESFECHO, medida em
 * 03/12/2026 as 13h2xZ nas ONZE URLs do sitemap: `?paged=N` respondia **404
 * servindo o `<title>` da pagina de verdade**, para N sem teto, enquanto
 * `page/N/` na MESMA URL respondia 301 — dois desfechos para o mesmo pedido,
 * porque o 301 vinha do `redirect_canonical` do nucleo, que trata o CAMINHO e
 * nao a QUERY. Desde a casca 1.39.0 o destino e calculado por
 * `rodametria_casca_url_sem_paginacao()`, igual nas duas formas, e e la que
 * estao a medicao, o conserto e os controles.
 *   `/category/uncategorized/`, `/author/<login>/`, `/?author=1`
 *                       -> **301** para `/`            (a 9-c previa 404, e o
 *                          404 produziu SOFT 404; ver `acao_da_url_fraca`)
 *
 * A CAUSA DO 301 NA PAGINACAO e de ordem de prioridade: este guarda roda em
 * `template_redirect` na prioridade **1** e marca a consulta como 404; o
 * `redirect_canonical` do nucleo roda na **10**, ve o 404 e responde **301 para
 * a pagina sem a paginacao** — e para a pagina CERTA, que nenhum codigo meu
 * saberia melhor. Isso ficou.
 *
 * A CAUSA DA SEGUNDA CORRECAO, as 11h1xZ, esta inteira em
 * `rodametria_casca_acao_da_url_fraca()` e em uma frase: o arquivo vazio em 404
 * virou **200 com o corpo da pagina de erro**, porque o cache de pagina deste
 * hospedeiro guarda HTML e o repoe com 200 sem preservar o codigo de status.
 * `nocache_headers()` foi chamado e o hospedeiro devolveu `max-age=7200` por
 * cima. Arquivo vazio passou a **301 para a home**: redirecionamento e
 * cacheavel sem mentir.
 *
 * E ISTO FICA ASSIM DE PROPOSITO, em vez de ser forcado a 404: 301 para a
 * pagina de verdade CONSOLIDA o sinal na pagina certa, e 404 so o descarta. O
 * desfecho medido e melhor do que o pretendido, e forcar o 404 agora seria
 * trocar o melhor pelo previsto. O controle que fecha a afirmacao: as mesmas
 * URLs serviam **200 com corpo de copia** antes da casca 1.37.0.
 *
 * O portao de ar cobra o **destino** do 301, nao so o codigo — redirecionamento
 * para o lugar errado tambem responde 301 — e cobra que o destino termine em
 * 200. A funcao pura daqui continua devolvendo `paginacao inexistente`, que e a
 * DECISAO; o 301 e o que o nucleo faz com ela, e as duas coisas sao medidas em
 * lugares diferentes de proposito.
 *
 * O QUE ESTA SECAO NAO CONSERTA, pre-registrado para nao virar surpresa: a
 * canonica errada da home paginada deixa de ser servida porque a URL passa a
 * ser 404, e NAO porque a canonica foi corrigida. No dia em que esta ilha tiver
 * paginacao de verdade na home, a canonica dela volta a ser calculada pelo
 * nucleo e tem de ser REMEDIDA. Nao foi consertada hoje porque hoje nao existe
 * o caso que a justificaria, e a 31.3 proibe escrever codigo para dado que nao
 * ha.
 * ======================================================================== */

if ( ! function_exists( 'rodametria_casca_pagina_pedida' ) ) {
/**
 * Qual pagina da paginacao a URL pediu. 1 quando nao pediu nenhuma.
 *
 * Os DOIS nomes existem porque o WordPress usa `paged` para listagem e `page`
 * para os pedacos de `<!--nextpage-->` de uma pagina singular, e `/page/N/`
 * cai num ou no outro conforme a home seja estatica ou a listagem de posts.
 * Medido nesta ilha em 03/12/2026: a home e estatica (`page-id-7`) e a classe
 * do <body> de `/page/7/` traz `paged-7` E `page-paged-7`. Ler os dois e o que
 * torna o guarda independente dessa escolha de configuracao.
 */
function rodametria_casca_pagina_pedida() {
	$paged = (int) get_query_var( 'paged' );
	$page  = (int) get_query_var( 'page' );
	$maior = $paged > $page ? $paged : $page;

	return $maior > 1 ? $maior : 1;
}
}

if ( ! function_exists( 'rodametria_casca_paginas_que_existem' ) ) {
/**
 * Quantas paginas a consulta atual TEM de verdade. A medida sai da consulta,
 * nunca de palpite: `max_num_pages` para listagem, e para pagina singular a
 * contagem de pedacos de `<!--nextpage-->` do proprio conteudo (N marcas = N+1
 * pedacos).
 */
function rodametria_casca_paginas_que_existem( $consulta ) {
	if ( ! $consulta ) {
		return 1;
	}

	if ( $consulta->is_singular() ) {
		$alvo = $consulta->get_queried_object();
		if ( ! $alvo || ! isset( $alvo->post_content ) ) {
			return 1;
		}

		return 1 + (int) preg_match_all( '/<!--nextpage-->/', $alvo->post_content );
	}

	$total = (int) $consulta->max_num_pages;

	return $total > 1 ? $total : 1;
}
}

if ( ! function_exists( 'rodametria_casca_arquivo_vazio' ) ) {
/**
 * A consulta e um arquivo (categoria, etiqueta, taxonomia, autor ou data) com
 * ZERO registro? So entao e URL que nao deveria existir, pela 14.1.
 *
 * Arquivo COM registro nao entra aqui: o dia em que esta ilha tiver artigo
 * (bloco 5 da fila), a categoria dele passa por este guarda sem ser tocada, e
 * e por isso que a condicao e "vazio" e nao "e arquivo".
 */
function rodametria_casca_arquivo_vazio( $consulta ) {
	if ( ! $consulta ) {
		return false;
	}

	$e_arquivo = $consulta->is_category() || $consulta->is_tag()
		|| $consulta->is_tax() || $consulta->is_author() || $consulta->is_date();

	return $e_arquivo && 0 === (int) $consulta->post_count;
}
}

if ( ! function_exists( 'rodametria_casca_url_sem_paginacao' ) ) {
/**
 * A MESMA URL SEM A PAGINACAO, nas DUAS formas — e ela existe porque a 9-c
 * curou UMA das duas (03/12/2026, 13h2xZ).
 *
 * MEDIDO NO AR as 13h2xZ, nas 11 URLs do sitemap, com e sem quebra de cache:
 *
 *   `/page/99/`           -> **301** para `/`           (curado as 11h40Z)
 *   `/?paged=99`          -> **404** com o `<title>` DA HOME
 *   `/veiculos/page/99/`  -> **301** para `/veiculos/`  (curado as 11h40Z)
 *   `/veiculos/?paged=99` -> **404** com o `<title>` de `/veiculos/`
 *
 * **11 de 11, e o N nao tem teto.** Dois desfechos para o MESMO pedido, e o
 * corpo servido na forma por query contradiz o `<title>` que vai com ele: o
 * corpo e a pagina "Pagina nao encontrada" e o titulo diz que a URL e uma
 * pagina de verdade do site. A 32.4 e sobre o que a pagina SERVE, nao sobre o
 * que o leitor ve.
 *
 * A CAUSA, MEDIDA NO DESEMBARQUE DA REVISAO 161 E NAO DEDUZIDA — e a primeira
 * explicacao, escrita as 13h2xZ, ESTAVA ERRADA: ela supunha que o nucleo
 * resolvia `?paged=N` como 404 antes do `template_redirect` e que o guarda saia
 * na linha do `is_404`. **Nao e isso.** Quem poe `?paged=N` em 404 e o PROPRIO
 * guarda, pelo motivo `paginacao inexistente`, cuja acao era `404`; e o 301 que
 * a forma de CAMINHO servia vinha do `redirect_canonical` do nucleo, que faz
 * esse trabalho para o caminho e **nao faz para a query**.
 *
 * Como se soube: a revisao 161 subiu com o motivo separado para "ja 404" e a
 * forma por `paged` SEGUIU EM 404 nas 11 URLs, enquanto a forma por `page` — que
 * o nucleo ja tratava — respondia 301. Se a causa fosse a suposta, as duas
 * teriam mudado juntas.
 *
 * LOGO O CONSERTO NAO E DE ORDEM, E DE DESFECHO: a acao de `paginacao
 * inexistente` deixou de ser `404` e passou a ser o redirecionamento calculado
 * por esta funcao, igual para as duas formas. Uma decisao, um lugar.
 *
 * Devolve a URI com `paged` e `page` fora da query e `/page/N/` fora do
 * caminho, PRESERVANDO o resto na ordem em que veio — inclusive o `?v=` com
 * que esta fabrica mede tudo (20.14). Funcao PURA sobre texto: o portao
 * `teste-url-fraca.php` a exercita sem WordPress e sem rede.
 */
function rodametria_casca_url_sem_paginacao( $uri ) {
	$uri    = (string) $uri;
	$partes = explode( '?', $uri, 2 );
	$caminho = $partes[0];
	$query   = isset( $partes[1] ) ? $partes[1] : '';

	/* A forma de CAMINHO. */
	$caminho = preg_replace( '#/page/\d+/?$#', '/', $caminho );
	if ( '' === $caminho ) {
		$caminho = '/';
	}

	/* A forma de QUERY. Os dois nomes saem pelo mesmo motivo que
	   `rodametria_casca_pagina_pedida()` le os dois. */
	$ficam = array();
	foreach ( explode( '&', $query ) as $par ) {
		if ( '' === $par ) {
			continue;
		}
		$pedaco = explode( '=', $par, 2 );
		$nome   = rawurldecode( $pedaco[0] );
		if ( 'paged' === $nome || 'page' === $nome ) {
			continue;
		}
		$ficam[] = $par;
	}

	return $caminho . ( $ficam ? '?' . implode( '&', $ficam ) : '' );
}
}

if ( ! function_exists( 'rodametria_casca_feed_sem_sindicacao' ) ) {
/**
 * 9-d. O FEED DESTA ILHA NAO SINDICA NADA, E POR ISSO ELE NAO E SERVIDO
 *      (03/12/2026, 16h2xZ — a TERCEIRA metade da 14.1, que a 9-c nomeou e
 *      deixou aberta por escrito)
 *
 * O QUE A 9-c DEIXOU ESCRITO, e esta funcao e a revisao daquela frase: *"os 11
 * `/feed/` e o `/comments/feed/` respondem 200 e FICAM. Feed vazio nao e copia
 * de pagina, nao disputa canonica com ninguem e matar feed e decisao de
 * produto, nao conserto de indexacao."* Tres afirmacoes. **A primeira foi
 * medida e e FALSA em 10 URLs**, a segunda e verdadeira e irrelevante, e a
 * terceira deixa de valer quando a regra para de matar feed.
 *
 * O INVENTARIO, MEDIDO URL A URL EM 03/12/2026 as 16h2xZ, com quebra de cache,
 * contando `<item` e `<entry` COM o atributo — e a primeira contagem desta
 * passada estava errada justamente por procurar `<item>` fechado, que o RDF
 * nao escreve (`<item rdf:about="...">`):
 *
 *   **36 URLs de feed em 200, nenhuma no sitemap, e ZERO item util em todas.**
 *
 *   - **26 em 200 com ZERO item**: `/feed/`, `/feed/atom/`, `/feed/rdf/`,
 *     `/comments/feed/`, `/comments/feed/atom/`, `/comments/feed/rdf/` e o
 *     `/feed/` e o `/feed/atom/` de cada uma das 10 paginas filhas. De 612 a
 *     860 bytes de XML que nunca teve e nunca vai ter um item enquanto a ilha
 *     nao publicar `post`.
 *   - **10 em 200 QUE SAO COPIA DA PAGINA**: `/<pagina>/feed/rdf/`, uma por
 *     pagina, cada uma com **um `<item>` e um `<content:encoded>` carregando o
 *     corpo inteiro daquela pagina** — de 5.813 a **22.586** bytes. A causa e
 *     do nucleo: `do_feed_rdf()` nao honra `is_comment_feed`, entao onde o RSS
 *     serve o feed de comentarios (vazio) o RDF serve a consulta principal, que
 *     numa pagina singular e a propria pagina. **Logo "feed vazio nao e copia
 *     de pagina" e verdade nas 26 e MENTIRA nas 10** — e as 10 nao tem canonica
 *     nem podem ter, porque XML nao carrega canonica.
 *
 * E O CAMINHO DE DESCOBERTA ESTA MEDIDO, nao suposto: as **11** paginas
 * anunciam `/feed/` e `/comments/feed/` no proprio `<head>`, em
 * `<link rel="alternate" type="application/rss+xml">`. A ilha nao e achada por
 * acidente nessas URLs: ela CONVIDA o rastreador a elas, 11 vezes.
 *
 * O NUMERO QUE DA CAUSA, e e o mesmo que pagou a 9-c: a propriedade conhece
 * **41** URLs contra as **11** do sitemap, com **13 indexadas**, 28 nao e **10
 * em "Rastreada, mas nao indexada"** (leitura de 02/12). A ilha tem
 * `primeira_indexacao: null` **37 dias** depois de nascer e **0 impressao** em
 * quatro semanas, com a serie 8 -> 2 -> 1 -> 0. A 14.1 e literal nas duas
 * metades, e a segunda e a que manda aqui: *"cada URL fraca gasta orcamento que
 * uma pagina boa precisaria, e ainda ENSINA AO GOOGLE que este site produz
 * coisa que nao vale voltar para buscar"*. **36 URLs de feed vazio contra 11
 * paginas de verdade e mais de tres para uma.**
 *
 * A REGRA, E ELA E A (b) DA 9-c APLICADA AO MESMO VAZIO: arquivo de categoria
 * com ZERO registro deixou de ser servido e arquivo COM registro passa intacto.
 * Feed sem NADA para sindicar e o mesmo caso no mesmo site, e foi medido no
 * mesmo dia. Nada de produto morre aqui, e e isso que derruba a terceira
 * afirmacao da 9-c: **nao ha produto num feed com zero item.**
 *
 * AS DUAS CONTAS, e sao duas e nao uma de proposito:
 *
 *   `post` publicados     — medido em 03/12 as 16h2xZ por `/wp-json/wp/v2/posts`:
 *                           `X-WP-Total: 0`. Esta ilha tem 11 PAGINAS e ZERO
 *                           post, e o feed principal do WordPress sindica
 *                           `post`.
 *   comentarios aprovados — medido na mesma passada por
 *                           `/wp-json/wp/v2/comments`: `X-WP-Total: 0`. E a
 *                           conta do `/comments/feed/` e dos feeds de
 *                           comentario de cada pagina.
 *
 * **Com as duas em zero, nenhum feed desta ilha carrega um item que nao seja
 * uma pagina que a URL dela proprias ja serve.** Com qualquer uma delas acima
 * de zero, este guarda para de alcancar feed e os 36 voltam INTEIROS, sem gesto
 * nenhum — e e por isso que a condicao e "sem sindicacao" e nao "e feed".
 *
 * POR QUE AS CONTAS SAO DO SITE E NAO DA CONSULTA, e esta e a escolha que
 * sustenta a regra: a consulta de `/<pagina>/feed/rdf/` tem `post_count: 1` (a
 * propria pagina), e ler a consulta deixaria passar exatamente as 10 copias.
 * Contar o SITE torna o veredito independente da divergencia por template do
 * nucleo, que foi justamente o que produziu os dois desfechos medidos.
 *
 * O QUE ESTA REGRA NAO ALCANCA, pre-registrado para nao virar surpresa (31.3
 * proibe codigo para dado que nao ha): no dia em que esta ilha publicar um TIPO
 * PROPRIO sindicavel que nao seja `post`, a conta de cima tem de crescer, e o
 * portao desta trava nomeia esse mundo. Medido hoje em
 * `/wp-json/wp/v2/types`: so os tipos do nucleo, nenhum tipo proprio. E no dia
 * em que o bloco 5 publicar o primeiro guia, `/privacidade/feed/rdf/` volta a
 * servir a copia daquela pagina — comportamento normal de qualquer WordPress do
 * mundo, e nao o defeito que esta passada mediu.
 *
 * Devolve `true` quando nao ha o que sindicar. Funcao PURA sobre dois numeros:
 * o portao `teste-url-fraca.php` a exercita sem WordPress e sem rede.
 */
function rodametria_casca_feed_sem_sindicacao( $posts, $comentarios ) {
	return 0 === (int) $posts && 0 === (int) $comentarios;
}
}

if ( ! function_exists( 'rodametria_casca_caminho_da_caixa_certa' ) ) {
/**
 * 9-f. TODA PAGINA DESTA ILHA SERVIA UMA COPIA DE 200 PARA QUALQUER VARIACAO
 *      DE MAIUSCULA DO PROPRIO CAMINHO, E A CLASSE NAO TEM TETO
 *      (04/12/2026 — a TERCEIRA forma da mesma familia que a 9-c e a 9-d
 *      fecharam, e a primeira que foi medida nas QUATRO ilhas de uma vez)
 *
 * O QUE FOI MEDIDO, as 13h2xZ-13h4xZ de 04/12/2026 pela execucao que abriu o
 * despacho, com o controle na mesma passada, e RELIDO as 19h2xZ de 04/12 pela
 * execucao que escreveu esta secao — a segunda leitura foi em 11 de 11 dos
 * caminhos do sitemap desta ilha, nao em seis:
 *
 *   `/SOBRE/` e `/sObRe/`   -> **200 · 88.518 B**, o MESMO corpo de `/sobre/`
 *   `/VEICULOS/`, `/VEICULOS/PATINETE-ELETRICO/`, `/PARA-LOJAS/`,
 *   `/PRIVACIDADE/`, `/CONTATO/`, `/DIVULGACAO-DE-AFILIADOS/`,
 *   `/AUTONOMIA-PATINETE-ELETRICO/`, `/PESO-MAXIMO-PATINETE-ELETRICO/`,
 *   `/VEICULOS/BICICLETA-ELETRICA/`, `/VEICULOS/MOTO-ELETRICA/`
 *                           -> **200**, byte a byte igual a forma minuscula
 *   o controle contrario    -> `/sobre/XYZ/` em **404**
 *
 * **11 de 11, e o numero de grafias nao tem teto:** o caminho de `n` letras tem
 * `2^n` grafias, e cada uma e uma URL servida com o corpo INTEIRO da pagina.
 * `/privacidade/` sozinha sao 12 letras, 4.096 grafias de 89 KB.
 *
 * O QUE ISTO NAO E, dito primeiro para ninguem o ler como maior do que e. Na
 * paginacao da 9-c a copia declarava canonica para uma URL que responde 404,
 * que e sinal invalido. **Aqui a canonica esta CERTA nas 11 leituras** — o
 * buscador consolida na pagina de verdade, e o que se perde e **orcamento de
 * rastreamento**: divida de indexacao, nao pagina quebrada nem canonica
 * mentindo. E por isso o despacho entrou NORMAL e nao ALTA.
 *
 * E A CAUSA NAO E DA FABRICA, o que decide de quem e o conserto: as quatro
 * ilhas rodam o mesmo WordPress, nenhuma casca toca `redirect_canonical`
 * (medido: `grep` nos snippets desta ilha devolve so comentario) e o nucleo
 * normaliza a barra final (`/sobre` -> 301 `/sobre/`) e **nao** normaliza a
 * caixa, porque a busca do slug no banco e insensivel a ela. 4 de 4 nao e
 * divida que uma ilha contraiu: e comportamento do motor que nenhuma das
 * quatro fechou, e por isso o conserto e codigo na casca de cada uma.
 *
 * A REGUA, E ELA E A LINHA DE SEGURANCA DESTA SECAO: **o destino sai do DADO,
 * nunca de palpite.** Esta funcao NAO faz `strtolower()` do caminho pedido —
 * isso adivinharia o destino e produziria um redirecionamento para SI MESMO no
 * dia em que um permalink desta ilha tiver maiuscula. Quem diz qual e a grafia
 * certa e o **permalink do objeto que a consulta ja resolveu**, e so ele. E a
 * mesma exigencia que a 9-c pos sobre `rodametria_casca_url_sem_paginacao()`,
 * e o mundo W do portao prova a diferenca com um permalink de caixa mista.
 *
 * AS TRES ARMADILHAS MEDIDAS QUE ESTA TRAVA RESPEITA, e as tres sao o que a
 * torna segura:
 *
 *   1. `template_redirect` **nao roda** para arquivo estatico
 *      (`/wp-content/uploads/FOTO.JPG`), para `/wp-admin/` nem para
 *      `/wp-json/` — entao a trava nao alcanca NOME DE ARQUIVO, onde a caixa e
 *      significativa. As rotas REST desta ilha (`/status`, `/casca`, `/rotas`)
 *      respondem fora do `template_redirect`, e o gancho tambem sai por
 *      `REST_REQUEST`.
 *   2. **A caixa da QUERY nao se toca.** O que se normaliza e o CAMINHO; a
 *      query volta VERBATIM, inclusive o `?v=` com que esta fabrica mede tudo
 *      (20.14) e os campos das tres ferramentas (`rdm_v`, `rdm_peso`, ...),
 *      que carregam valor de pessoa e onde maiuscula e DADO.
 *   3. **O sitemap e o `robots.txt` ficam fora**, pela primeira linha do guarda
 *      da 9-c. Sao URLs da 29.2 e nenhuma trava de indexacao pode alcanca-las.
 *
 * E O QUE ELA NAO ALCANCA, pre-registrado para nao virar surpresa: caminho que
 * **nao resolve** segue em 404 pelo nucleo (o controle `/sobre/XYZ/`), e
 * `/SOBRE` sem a barra final nao casa com esta funcao — ele difere do
 * permalink por mais do que a caixa. Nesse caso o nucleo responde o 301 da
 * barra e esta trava responde o da caixa na requisicao seguinte: **dois saltos
 * terminando em 200**, medidos no ar, e nao um. Nao foi unificado de proposito:
 * tirar do nucleo o trabalho da barra final seria adivinhar um destino que ele
 * ja calcula certo, e a 9-c ja pagou essa licao duas vezes.
 *
 * Devolve o caminho de destino com a query PRESERVADA, ou '' quando nao ha o
 * que fazer. Funcao PURA sobre texto: o portao `teste-url-fraca.php` a
 * exercita sem WordPress e sem rede.
 */
function rodametria_casca_caminho_da_caixa_certa( $uri, $permalink ) {
	$uri       = (string) $uri;
	$permalink = (string) $permalink;

	if ( '' === $uri || '' === $permalink ) {
		return '';
	}

	$partes = explode( '?', $uri, 2 );
	$pedido = $partes[0];
	$query  = isset( $partes[1] ) ? $partes[1] : '';

	/* O DESTINO SAI DO PERMALINK, e e por isso que esta linha le o permalink e
	   nao o pedido. `parse_url` e texto puro e nao chama WordPress. */
	$certo = (string) parse_url( $permalink, PHP_URL_PATH );

	if ( '' === $pedido || '' === $certo ) {
		return '';
	}

	/* IGUAL NAO REDIRECIONA. Sem esta linha a trava responderia 301 para a
	   PROPRIA URL em toda pagina da ilha, que e um laco infinito — o mundo V
	   do portao e a mutacao M13 cobram exatamente isto. */
	if ( $pedido === $certo ) {
		return '';
	}

	/* DIFERENTE POR MAIS DO QUE A CAIXA e outra URL, e outra URL nao e assunto
	   desta trava: quem decide o destino dela e o nucleo. */
	if ( 0 !== strcasecmp( $pedido, $certo ) ) {
		return '';
	}

	return $certo . ( '' !== $query ? '?' . $query : '' );
}
}

if ( ! function_exists( 'rodametria_casca_curar_url_fraca' ) ) {
/**
 * O guarda da 9-c. Devolve o motivo do 404, ou '' quando a URL passa.
 *
 * E funcao PURA sobre a consulta recebida, de proposito: o portao
 * `teste-url-fraca.php` a exercita com consultas fabricadas, sem WordPress no
 * ar e sem rede, que e o que a secao 8 manda e o que a bancada desta ilha
 * descobre sozinha.
 */
function rodametria_casca_curar_url_fraca( $consulta, $pedida, $existem, $posts, $comentarios, $caixa = '' ) {
	if ( ! $consulta ) {
		return '';
	}

	/* AS DUAS ROTAS QUE NENHUMA TRAVA DE INDEXACAO PODE ALCANCAR: o sitemap
	   (e a folha de estilo dele) e o robots. Sao URLs da 29.2 e isto e a
	   PRIMEIRA linha do guarda justamente para nenhuma regra desta secao poder
	   derrubar a porta que o Google usa. O sitemap E paginado por `paged`, logo
	   sem esta saida a trava mataria o inventario.

	   O `is_feed()` SAIU DESTA LINHA EM 03/12/2026 as 16h2xZ, e saiu por
	   medicao: feed nunca foi URL da 29.2 — ele estava aqui de carona, pela
	   frase da 9-c que dizia que feed vazio "nao e copia de pagina", e essa
	   frase e falsa em 10 das 36 URLs de feed desta ilha. Ver
	   `rodametria_casca_feed_sem_sindicacao()`. */
	if ( $consulta->is_robots()
		|| $consulta->get( 'sitemap' ) || $consulta->get( 'sitemap-stylesheet' ) ) {
		return '';
	}

	/* O FEED, pela 9-d, E ELE VEM ANTES DO `is_404()` POR MEDICAO — E A MEDICAO
	   DESMENTIU A PRIMEIRA VERSAO DESTE GUARDA, escrita 20 minutos antes nesta
	   mesma passada.
	 *
	 * O QUE EU SUPUS as 16h2xZ, e estava escrito como se fosse medido:
	 * *"`/nao-existe-xyz/feed/` e 404 pelo nucleo, e um 301 dali para a home
	 * seria dar 200 a um pedido que nao tem destino"*. Por isso a linha do
	 * `is_404()` foi posta ACIMA do feed, e o mundo R do portao cobrava que
	 * aquela URL PASSASSE.
	 *
	 * O QUE O AR RESPONDEU as 16h4xZ, depois do desembarque da revisao 164, e
	 * quem perguntou foi o portao de ar desta mesma passada:
	 *
	 *   `/nao-existe-xyz-do-feed/`      -> **404** (a pagina HTML, correta)
	 *   `/nao-existe-xyz-do-feed/feed/` -> **200**, 765 bytes de RSS com
	 *                                      `<title>Comentarios sobre </title>`
	 *                                      VAZIO e ZERO item
	 *   `/outro-inexistente-999/feed/`  -> **200**, igual — e o caminho e livre
	 *
	 * **Logo o nucleo marca a consulta como 404 E SERVE O FEED COM 200 POR
	 * CIMA**, porque o `template_loader` entrega feed antes de olhar o 404. A
	 * minha linha do `is_404()` fazia o guarda sair calado exatamente ali, e o
	 * desfecho era um conjunto ILIMITADO de feeds vazios em 200 — pior do que
	 * as 36 URLs que esta secao foi escrita para consertar, porque aquelas sao
	 * 36 e estas sao o espaco inteiro de URLs do dominio.
	 *
	 * E o desfecho CERTO aqui nao e 301: um 301 de `/nao-existe/feed/` para a
	 * pagina sem o feed seria 301 para um 404, e um 301 para a HOME e o que o
	 * Google chama de soft 404 por redirecionamento. O desfecho e o **404 que
	 * a propria consulta ja diz ser** — o mesmo que `/nao-existe-xyz-do-feed/`
	 * serve hoje, medido em 404 no ar com e sem quebra de cache. O que este
	 * guarda faz e impedir que o feed seja servido POR CIMA desse 404:
	 * `set_404()` do nucleo reinicia as marcas da consulta, `is_feed` entre
	 * elas, e ai o `template_loader` entrega a pagina de erro da ilha.
	 *
	 * Feed COM o que sindicar passa INTACTO — e e por isso que a condicao de
	 * baixo esta na sindicacao e nao no `is_feed()`. */
	if ( $consulta->is_feed() ) {
		/* O QUE "NAO EXISTE" QUER DIZER AQUI, e a definicao saiu de uma TERCEIRA
		   medicao, as 17h1xZ, porque a segunda tambem errou a causa.
		 *
		 * A versao das 16h5xZ pos este veredito atras de `is_404()` e o ar
		 * respondeu 200 de novo — com `X-Server-Cache: false`, logo da ORIGEM e
		 * nao do cache, e com os dois controles verdes na mesma passada
		 * (`/veiculos/feed/` em 301 e `/nao-existe-xyz-do-feed/` em 404).
		 *
		 * A CAUSA ESTA NO NUCLEO, em `WP::handle_404()`, e ela e explicita:
		 * *"Don't 404 for these queries either"* — `is_home() || is_search() ||
		 * is_feed()` zera o `$set_404`. **Feed NUNCA chega em 404 pelo nucleo**,
		 * e um guarda que espera `is_404()` num feed espera uma coisa que o
		 * WordPress decidiu, por escrito, nunca fazer.
		 *
		 * E A MINHA GUARDA DE DESTINO E QUE DEIXAVA PASSAR: `/nao-existe/feed/`
		 * resolve como SINGULAR (o `name` entra na consulta mesmo sem post
		 * atras dele) com `get_queried_object()` em `null`, entao o guarda
		 * calculava destino vazio e saia calado — a linha que eu escrevi para
		 * nao redirecionar para lugar nenhum.
		 *
		 * Logo a pergunta certa nao e "o nucleo ja disse 404?", e sim **"a URL
		 * deste feed tem alvo?"**. Singular, categoria, etiqueta, taxonomia e
		 * autor PRECISAM de alvo; feed da home e de comentarios nao precisa,
		 * porque o alvo dele e o site. O `is_404()` fica de cinto: se um dia o
		 * nucleo mudar de ideia, o veredito nao depende so da minha leitura
		 * dele. */
		$precisa_de_alvo = $consulta->is_singular() || $consulta->is_category()
			|| $consulta->is_tag() || $consulta->is_tax() || $consulta->is_author();

		if ( $consulta->is_404() || ( $precisa_de_alvo && ! $consulta->get_queried_object() ) ) {
			return 'feed de url que nao existe';
		}

		return rodametria_casca_feed_sem_sindicacao( $posts, $comentarios )
			? 'feed sem sindicacao' : '';
	}

	/* Quem ja e 404 nao vira 404 de novo. `/nao-existe-xyz/?paged=2` chega aqui
	   assim, e sai por esta linha: o 404 do nucleo esta certo e redirecionar
	   para `/nao-existe-xyz/` seria 301 para outro 404. */
	if ( $consulta->is_404() ) {
		return '';
	}

	/* Busca interna ja nasce `noindex` pelo nucleo (medido em 03/12:
	   `/?s=patinete` serve `noindex`). */
	if ( $consulta->is_search() ) {
		return '';
	}

	/* O ARQUIVO VAZIO VEM ANTES DA PAGINACAO, e a ordem NAO e livre: os dois
	   motivos tem acoes DIFERENTES (`acao_da_url_fraca`), e
	   `/category/uncategorized/page/4/` cai nos dois. Arquivo vazio tem de
	   ganhar, senao aquela URL volta ao 404 que o cache deste hospedeiro
	   converte em SOFT 404. E o mundo K do portao. */
	if ( rodametria_casca_arquivo_vazio( $consulta ) ) {
		return 'arquivo vazio';
	}

	/* A CAIXA DIVERGENTE VEM ANTES DA PAGINACAO, e a ordem e escolhida e nao
	   livre. As duas sao disjuntas no caso nu (`/SOBRE/` nao pede paginacao
	   nenhuma), e se cruzam nas DUAS formas de paginacao: `/SOBRE/?paged=99` e
	   `/SOBRE/page/99/`. Nessas, qualquer das duas ordens da uma corrente de
	   dois saltos terminando em 200 — a diferenca e qual salto vem primeiro.
	   A caixa vem antes porque ela decide a IDENTIDADE da URL: assim o salto
	   intermediario e uma URL na grafia canonica, e nao uma segunda copia da
	   URL errada. O `$caixa` so chega preenchido para consulta RESOLVIDA com
	   objeto, e quem o calcula e `rodametria_casca_caminho_da_caixa_certa()`:
	   este guarda nao conhece texto de URL, de proposito. */
	if ( '' !== (string) $caixa ) {
		return 'caixa divergente';
	}

	if ( $pedida > 1 && $pedida > $existem ) {
		return 'paginacao inexistente';
	}

	return '';
}
}

if ( ! function_exists( 'rodametria_casca_acao_da_url_fraca' ) ) {
/**
 * O QUE SE FAZ COM CADA MOTIVO, e os dois sao diferentes POR MEDICAO e nao por
 * gosto. Devolve 'redirecionar', '404' ou '' (nada a fazer).
 *
 * MEDIDO NO AR EM 03/12/2026 as 11h1xZ, e e o achado que esta funcao existe
 * para carregar: a primeira versao da 9-c marcava 404 nos DOIS motivos, e no
 * arquivo vazio isso produziu um SOFT 404 — o cache do hospedeiro guardou o
 * CORPO da pagina "Pagina nao encontrada" e passou a replica-lo com
 * **HTTP 200**. Medido com tres instrumentos na mesma passada:
 *
 *   - `curl` na URL nua: **200**, `X-Server-Cache: true`,
 *     `Cache-Control: max-age=7200`, e o `<title>` do corpo e
 *     `Pagina nao encontrada - Rodametria`;
 *   - `Last-Modified: 11:09:58`, ONZE SEGUNDOS depois da purga das 11:09:47 —
 *     a purga funcionou, e foi a requisicao seguinte que encheu o cache com o
 *     corpo do 404 sob um 200;
 *   - a MESMA URL com cookie de sessao, que o cache do hospedeiro ignora:
 *     **404**. Logo a origem decide certo e o cache e que mente.
 *
 * `nocache_headers()` NAO resolve: ele foi chamado e o hospedeiro devolveu
 * `max-age=7200` por cima. O cache de pagina desta hospedagem guarda HTML e o
 * repoe com 200; ele nao preserva o codigo de status, e isso nao se conserta do
 * repositorio.
 *
 * A SAIDA NAO E LUTAR COM O CACHE, E SIM NAO DEPENDER DELE: arquivo vazio passa
 * a **301 para a home**. Redirecionamento e cacheavel sem mentir — o cache
 * guarda um 301 e replica um 301 —, carrega o sinal mais forte que existe para
 * consolidar, e e exatamente o que a paginacao JA faz e que foi medido
 * funcionando nas duas leituras. **Soft 404 e pior que os dois desfechos
 * possiveis**: ele fica no indice dizendo 200 com corpo de erro.
 *
 * A PAGINACAO CONTINUA EM `set_404()`, de proposito, e NAO foi trocada por
 * redirecionamento escrito a mao: o `redirect_canonical` do nucleo responde
 * 301 para a PAGINA CERTA (`/veiculos/page/9/` -> `/veiculos/`, nao -> `/`), e
 * nenhum codigo meu saberia o destino melhor que ele. Medido nas duas leituras,
 * com e sem quebra de cache: 301 nas duas.
 */
function rodametria_casca_acao_da_url_fraca( $motivo ) {
	if ( 'arquivo vazio' === $motivo ) {
		return 'redirecionar';
	}
	/* O FEED SEM SINDICACAO VAI PARA A PAGINA A QUE ELE PERTENCE, e o desfecho
	   e um TERCEIRO, diferente dos dois de cima por medicao e nao por gosto
	   (03/12/2026, 16h2xZ):
	 *
	 *   - NAO e `404`: o cache deste hospedeiro converte 404 em SOFT 404, que e
	 *     o achado das 11h1xZ do mesmo dia, uma secao acima. Vale igual para
	 *     XML.
	 *   - NAO e `redirecionar` (a home): `/veiculos/moto-eletrica/feed/rdf/`
	 *     carrega o corpo daquela pagina, e o sinal dele consolida NAQUELA
	 *     pagina, nunca na home. Mandar os 36 para a home jogaria para a home o
	 *     peso de 10 paginas filhas.
	 *   - NAO e `redirecionar para si sem a paginacao`: tirar a paginacao de
	 *     `/veiculos/feed/` devolve `/veiculos/feed/`, que e a propria URL
	 *     fraca de volta — o defeito que a M10 cobra no arquivo vazio.
	 *
	 * O destino e calculado no guarda, que e quem tem a consulta: pagina
	 * singular -> o permalink DELA; feed global ou de comentarios -> a home. */
	if ( 'feed sem sindicacao' === $motivo ) {
		return 'redirecionar para a pagina do feed';
	}
	/* E O FEED DE URL QUE NAO EXISTE FICA NO 404 QUE A CONSULTA JA E, com o
	   feed deixando de ser servido por cima dele. Este desfecho e `404` e NAO
	   redirecionamento, e isto nao contradiz o achado das 11h1xZ: ali o nucleo
	   servia 200 e o guarda inventava um 404, que o cache converteu em soft
	   404. Aqui o 404 e do PROPRIO nucleo — `is_404()` ja e verdadeiro — e a
	   URL gemea sem `/feed/` serve esse mesmo 404 no ar hoje, medido com e sem
	   quebra de cache. Redirecionar seria pior nas duas saidas possiveis: para
	   a pagina da um 301 para um 404, e para a home da o que o Google chama de
	   soft 404 por redirecionamento, num conjunto ilimitado de URLs. */
	if ( 'feed de url que nao existe' === $motivo ) {
		return '404';
	}
	/* A PAGINACAO REDIRECIONA PARA SI SEM A PAGINACAO, E ISTO SUBSTITUI O `404`
	   QUE ESTAVA AQUI ATE AS 13h4xZ DE 03/12/2026 — trocado por MEDICAO, e a
	   medicao desmentiu a frase que justificava o `404`.
	 *
	 * O QUE ESTAVA ESCRITO AQUI, e era a decisao das 11h1xZ do mesmo dia: *"a
	 * paginacao continua em `set_404()` de proposito, porque o
	 * `redirect_canonical` do nucleo responde 301 para a PAGINA CERTA e nenhum
	 * codigo meu saberia o destino melhor que ele"*.
	 *
	 * O QUE FOI MEDIDO as 13h2xZ, nas ONZE URLs do sitemap, com e sem quebra de
	 * cache: **o nucleo faz isso para a forma de CAMINHO e nao faz para a forma
	 * de QUERY.** `/page/99/` saia em 301 para `/`; `/?paged=99` saia em **404
	 * servindo o `<title>` da pagina de verdade**, 11 de 11 e com N sem teto. A
	 * cadeia e a mesma — este guarda marca 404 na prioridade 1, o
	 * `redirect_canonical` roda na 10 —, e o desfecho dela depende da FORMA da
	 * URL. Logo a frase acima e verdadeira em metade dos casos e o `404` era um
	 * desfecho herdado de um comportamento do nucleo que so vale numa das duas
	 * portas.
	 *
	 * E A PREVISAO DAS 13h2xZ TAMBEM ESTAVA ERRADA, e fica escrita porque
	 * previsao corrigida por medicao e a unica que vale guardar: ela supunha que
	 * `?paged=N` chegava ao guarda JA em 404 pelo nucleo, e abriu um motivo
	 * separado para esse caso. Nao chega — quem o poe em 404 e este guarda
	 * mesmo, pelo motivo `paginacao inexistente`. O desembarque que provou isso
	 * foi a revisao 161: a forma por `page` 301, a forma por `paged` seguiu 404.
	 *
	 * O DESTINO AGORA E CALCULADO AQUI, por `rodametria_casca_url_sem_paginacao()`,
	 * e o que autoriza nao herdar o do nucleo e que as duas respostas foram
	 * CONFRONTADAS: o portao cobra, afirmacao por afirmacao, que a funcao devolve
	 * para a forma de caminho exatamente o que o nucleo devolvia
	 * (`/veiculos/page/99/` -> `/veiculos/`, `/page/99/?v=1` -> `/?v=1`). Uma
	 * decisao, um lugar — e nao duas contas do mesmo numero, que e o defeito que
	 * a 20.7 nomeia. */
	if ( 'paginacao inexistente' === $motivo ) {
		return 'redirecionar para si sem a paginacao';
	}
	/* A CAIXA DIVERGENTE E O QUARTO DESFECHO, E ELE E `301` PELO MESMO MOTIVO
	   MEDIDO QUE FEZ O ARQUIVO VAZIO SAIR DO `404` AS 11h1xZ DE 03/12: o cache
	   de pagina desta hospedagem guarda CORPO e o repoe com 200, entao 404
	   inventado aqui viraria SOFT 404 — e seria pior do que a copia, porque
	   soft 404 fica no indice dizendo 200 com corpo de erro. E 301 e o desfecho
	   CERTO e nao so o seguro: a pagina de verdade existe, responde 200 e e
	   exatamente onde o sinal das 2^n grafias tem de consolidar. O destino e
	   calculado pela funcao pura da 9-f, nunca por `strtolower()`. */
	if ( 'caixa divergente' === $motivo ) {
		return 'redirecionar para a caixa certa';
	}

	return '';
}
}

add_action( 'template_redirect', function () {
	if ( is_admin() || ( defined( 'REST_REQUEST' ) && REST_REQUEST ) ) {
		return;
	}

	global $wp_query;
	if ( ! $wp_query ) {
		return;
	}

	/* AS DUAS CONTAS DA 9-d, medidas aqui e nunca supostas. Elas custam uma
	   consulta cada, as duas cacheadas pelo nucleo, e so sao lidas quando a
	   URL e feed — o `is_feed()` e a condicao, nao o resultado. */
	$posts       = 0;
	$comentarios = 0;
	if ( $wp_query->is_feed() ) {
		$contagem_de_posts = wp_count_posts( 'post' );
		$posts             = $contagem_de_posts && isset( $contagem_de_posts->publish )
			? (int) $contagem_de_posts->publish : 0;
		$contagem_de_com   = wp_count_comments();
		$comentarios       = $contagem_de_com && isset( $contagem_de_com->approved )
			? (int) $contagem_de_com->approved : 0;
	}

	/* O CAIXA DA 9-f. Ele e calculado AQUI e nao dentro do guarda porque exige
	   duas coisas que o guarda nao tem por desenho: o texto da URL pedida e o
	   permalink do objeto resolvido. So consulta SINGULAR com objeto entra —
	   arquivo, busca, feed e 404 nao tem permalink proprio para servir de
	   verdade, e inventar um seria adivinhar o destino. */
	$caixa = '';
	if ( $wp_query->is_singular() && ! $wp_query->is_404() ) {
		$alvo = $wp_query->get_queried_object();
		if ( $alvo && ! empty( $alvo->ID ) ) {
			$permalink = get_permalink( $alvo->ID );
			if ( $permalink ) {
				$caixa = rodametria_casca_caminho_da_caixa_certa(
					isset( $_SERVER['REQUEST_URI'] ) ? (string) $_SERVER['REQUEST_URI'] : '',
					$permalink
				);
			}
		}
	}

	$motivo = rodametria_casca_curar_url_fraca(
		$wp_query,
		rodametria_casca_pagina_pedida(),
		rodametria_casca_paginas_que_existem( $wp_query ),
		$posts,
		$comentarios,
		$caixa
	);

	$acao = rodametria_casca_acao_da_url_fraca( $motivo );

	if ( 'redirecionar' === $acao ) {
		wp_safe_redirect( home_url( '/' ), 301 );
		exit;
	}

	if ( 'redirecionar para a caixa certa' === $acao ) {
		/* O DESTINO JA FOI CALCULADO E JA FOI CONFERIDO: ele e o caminho do
		   PERMALINK do objeto que a consulta resolveu, logo e pagina de verdade
		   por construcao — nao precisa da guarda de `url_to_postid` que a
		   paginacao precisa, porque la o destino e derivado da URL PEDIDA e
		   aqui ele e derivado do objeto. */
		wp_safe_redirect( home_url( $caixa ), 301 );
		exit;
	}

	if ( 'redirecionar para a pagina do feed' === $acao ) {
		/* O DESTINO E A PAGINA A QUE O FEED PERTENCE, e so a home quando o feed
		   nao pertence a pagina nenhuma (`/feed/`, `/comments/feed/`). Mesma
		   guarda do destino da paginacao: sem pagina de verdade no destino,
		   nao se redireciona — 301 para um 404 e corrente que nao termina em
		   200, e ai o feed vazio fica como estava, que e menos pior. */
		$destino = '';
		if ( $wp_query->is_singular() ) {
			$alvo = $wp_query->get_queried_object();
			if ( $alvo && ! empty( $alvo->ID ) ) {
				$permalink = get_permalink( $alvo->ID );
				if ( $permalink ) {
					$destino = $permalink;
				}
			}
			if ( '' === $destino ) {
				/* ESTA LINHA ERA O VAZAMENTO, e fica de cinto e nao de regra.
				   Ate as 17h1xZ de 03/12 ela era o caminho por onde
				   `/nao-existe/feed/` saia calado em 200: feed singular sem
				   alvo chegava aqui e o destino era vazio. Agora aquele caso
				   nunca alcanca esta funcao — ele e veredito `feed de url que
				   nao existe` la em cima, com acao 404. O que sobra aqui e o
				   mundo em que ha alvo e o permalink nao sai, e nele nao
				   redirecionar continua certo. */
				return;
			}
		} else {
			$destino = home_url( '/' );
		}

		wp_safe_redirect( $destino, 301 );
		exit;
	}

	if ( 'redirecionar para si sem a paginacao' === $acao ) {
		$uri     = isset( $_SERVER['REQUEST_URI'] ) ? (string) $_SERVER['REQUEST_URI'] : '/';
		$destino = rodametria_casca_url_sem_paginacao( $uri );
		$pedacos = explode( '?', $destino, 2 );
		$so_caminho = $pedacos[0];

		/* O DESTINO TEM DE SER PAGINA DE VERDADE, e esta guarda e o que separa
		   conserto de defeito novo: `/nao-existe-xyz/?paged=2` tambem chega
		   aqui em 404, e um 301 para `/nao-existe-xyz/` seria 301 para um 404 —
		   corrente que nao termina em 200, pior que o 404 que ja estava. Sem
		   pagina no destino, o 404 do nucleo fica, e ele esta certo. */
		$e_home = ( '/' === $so_caminho );
		if ( $e_home || url_to_postid( home_url( $so_caminho ) ) > 0 ) {
			wp_safe_redirect( home_url( $destino ), 301 );
			exit;
		}

		return;
	}

	if ( '404' === $acao ) {
		/* AS DUAS MARCAS DO FEED SAEM EXPLICITAMENTE, E ISSO FOI MEDIDO E NAO
		   SUPOSTO (03/12/2026, 17h4xZ — a QUARTA medicao do mesmo defeito).
		 *
		 * `set_404()` do nucleo chama `init_query_flags()`, que pela leitura do
		 * codigo zera TODAS as marcas `is_*`, `is_feed` entre elas. Com isso o
		 * `template_loader` deveria deixar de entregar feed e cair no gabarito
		 * de 404. **Nao foi o que o ar respondeu.** Medido na origem, com
		 * `X-Server-Cache: false` e tambem num caminho virgem:
		 *
		 *   `/nao-existe-xyz-do-feed/feed/` -> **HTTP 404** (o codigo mudou, e o
		 *   `nocache_headers()` pegou: `no-store, private`) **com
		 *   `Content-Type: application/rss+xml` e 917 bytes de RSS no corpo**.
		 *
		 * Codigo certo com corpo de feed e METADE do conserto, e a metade pior:
		 * o cache deste hospedeiro guarda CORPO, e e exatamente assim que um
		 * 404 vira soft 404 nesta hospedagem. O WordPress desta ilha e o
		 * **7.1.5** (lido no `generatorAgent` do proprio RDF), e nele
		 * `set_404()` NAO impediu o despacho do feed — logo a deducao a partir
		 * do codigo do nucleo estava errada pela SEGUNDA vez nesta passada, e a
		 * licao e a mesma: so o ar sabe.
		 *
		 * As duas linhas abaixo nao dependem de leitura nenhuma do nucleo: elas
		 * apagam a marca que o `template_loader` consulta. */
		$wp_query->is_feed         = false;
		$wp_query->is_comment_feed = false;
		$wp_query->set_404();
		$wp_query->is_feed         = false;
		$wp_query->is_comment_feed = false;
		status_header( 404 );
		nocache_headers();
	}
}, 1 );

/* A PAGINA PARA DE ANUNCIAR O FEED QUE ELA NAO SERVE (9-d, 03/12/2026 16h2xZ).
 *
 * Medido nas ONZE paginas antes de uma linha ser escrita: cada uma trazia no
 * `<head>` `<link rel="alternate" type="application/rss+xml" href=".../feed/">`
 * e o mesmo para `/comments/feed/`. Esse e o CAMINHO DE DESCOBERTA das URLs que
 * o guarda acima passou a redirecionar — a ilha convidava o rastreador a elas,
 * 11 vezes —, e pagina que anuncia uma URL que responde 301 ensina duas coisas
 * erradas de uma vez.
 *
 * A CONDICAO E A MESMA FUNCAO PURA do guarda, de proposito: uma decisao, um
 * lugar (20.7). Se o anuncio sumisse por uma conta propria, o dia em que o
 * bloco 5 publicasse o primeiro guia poderia servir o feed e nao o anunciar —
 * ou o contrario, que e pior. Com a mesma funcao, os anuncios voltam no MESMO
 * instante em que os feeds voltam, sem gesto nenhum. */
add_action( 'wp_head', function () {
	$contagem_de_posts = wp_count_posts( 'post' );
	$posts             = $contagem_de_posts && isset( $contagem_de_posts->publish )
		? (int) $contagem_de_posts->publish : 0;
	$contagem_de_com   = wp_count_comments();
	$comentarios       = $contagem_de_com && isset( $contagem_de_com->approved )
		? (int) $contagem_de_com->approved : 0;

	if ( ! rodametria_casca_feed_sem_sindicacao( $posts, $comentarios ) ) {
		return;
	}

	remove_action( 'wp_head', 'feed_links', 2 );
	remove_action( 'wp_head', 'feed_links_extra', 3 );
}, 1 );

/* ===========================================================================
 * 9-e. A PAGINA DE ERRO DESTA ILHA SAI SEM `noindex`, E NESTA HOSPEDAGEM ISSO
 *      E UMA PAGINA INDEXAVEL EM CADA URL QUE NAO EXISTE (03/12/2026, 19h2xZ)
 *
 * O ACHADO, e ele e de UMA leitura: `/sonda-404-corpo-<agora>/` — caminho
 * VIRGEM, nunca pedido antes — responde **404** com **73.665 bytes**,
 * `<title>Pagina nao encontrada - Rodametria</title>`, e o UNICO
 * `<meta name="robots">` do corpo e `content='max-image-preview:large'`.
 * **Nao ha `noindex`.** Nao ha canonica tambem, e isso esta certo: canonica em
 * pagina de erro apontando para a home seria mentira.
 *
 * POR QUE ISTO IMPORTA AQUI E NAO EM QUALQUER WordPress DO MUNDO: nesta
 * hospedagem todo 404 vira **200 na segunda leitura anonima** — medido em 03/12
 * as 18h2xZ em CINCO caminhos virgens (404 -> 200 -> 200), com o corpo do erro
 * sob `X-Server-Cache: true` e `max-age=7200`, e remedido as 19h2xZ por esta
 * passada no mesmo desfecho. O cache guarda o CORPO e repoe o codigo como 200.
 * Num WordPress normal a falta de `noindex` na pagina de erro nao custa nada,
 * porque o 404 sozinho basta para o Google nao indexar. **Aqui o 404 nao
 * sobrevive a segunda leitura, e o que sobra para decidir indexacao e o
 * CORPO.**
 *
 * E POR ISSO O DESPACHO DE 03/12 MEDIU O CUSTO PELA METADE — esta secao e a
 * outra metade. Ele diz que o que se perde e *"orcamento de rastreamento e uma
 * linha no balde Soft 404 — divida de indexacao, nao pagina quebrada"*. Com o
 * corpo sem `noindex`, o que o Google recebe na segunda leitura e uma pagina
 * **200, INDEXAVEL, de 73.665 bytes, igual byte a byte em TODA URL que nao
 * existe** — e o espaco de URLs que nao existem nao tem teto. E a familia das
 * 10 copias da home que a 9-c matou hoje de manha, um andar mais fundo.
 *
 * O QUE ESTA SECAO NAO CONSERTA, dito ANTES do que ela conserta: **o CODIGO.**
 * O 200 e do cache do hospedeiro, nao se conserta do repositorio, e continua
 * sendo gesto do Raphael — excluir as respostas 4xx do cache de pagina no
 * painel (cPanel, Plano M, br604). Ele segue aberto como despacho NORMAL em
 * `dados/despachos.md`. Esta secao fecha a metade da INDEXACAO, que e a que o
 * repositorio alcanca: o corpo que o cache guarda passa a dizer `noindex`, e
 * entao o 200 repetido deixa de ser indexavel.
 *
 * E O QUE E HIPOTESE AQUI, escrito como hipotese porque esta ilha pagou TRES
 * causas erradas numa passada so hoje de manha: a cadeia *"o cache guarda o
 * corpo -> o corpo passa a ter noindex -> o 200 do cache carrega noindex"*
 * depende de o cache guardar o MESMO corpo. Os bytes dizem que sim (73.665 na
 * origem e 73.665 no `Content-Length` do 200 cacheado), e isso e medicao e nao
 * deducao — mas o veredito e do ar, e o portao de ar desta passada o cobra
 * **nas DUAS leituras**, com e sem quebra de cache.
 *
 * O desfecho e `noindex, follow`, e o `follow` nao e enfeite: a pagina de erro
 * desta ilha serve o menu inteiro, e rastreador que chegou ali por engano deve
 * sair pelas paginas de verdade. `nofollow` ali desperdicaria os unicos links
 * bons da pagina.
 * ======================================================================== */

if ( ! function_exists( 'rodametria_casca_robots_do_erro' ) ) {
/**
 * Devolve o mapa de `wp_robots` com `noindex` quando a resposta e a pagina de
 * erro desta ilha. Funcao PURA sobre o mapa e um booleano, de proposito: o
 * portao `teste-url-fraca.php` a exercita sem WordPress e sem rede.
 *
 * NAO MEXE no que ja esta no mapa — o `max-image-preview:large` do nucleo fica
 * onde esta — e NAO poe `nofollow`.
 */
function rodametria_casca_robots_do_erro( $robots, $e_erro ) {
	if ( ! is_array( $robots ) ) {
		$robots = array();
	}

	if ( ! $e_erro ) {
		return $robots;
	}

	$robots['noindex'] = true;
	$robots['follow']  = true;

	return $robots;
}
}

add_filter( 'wp_robots', function ( $robots ) {
	return rodametria_casca_robots_do_erro( $robots, is_404() );
} );


/* ===========================================================================
 * 10. A HOME
 *
 * O VOZ.md manda: "Sem manifesto, sem 'bem-vindo', sem parágrafo explicando o
 * que é o site". E manda que a ferramenta principal seja a F1 ("Esse elétrico
 * precisa de CNH?").
 *
 * E A DIVERGENCIA DESTE BLOCO, escrita aqui porque e decisao e nao esquecimento:
 * a F1 NAO PODE IR AO AR. O limiar legal dela (`limiares-categoria-contran-996
 * -2023`) esta `pendente`, porque o texto oficial da resolucao nao abre nesta
 * nuvem — cinco dominios oficiais medidos em 403 de egresso em 28/10 e
 * remedidos em 29/10. Pela secao 10 do contrato a ilha nunca inventa dado, e
 * uma home que FAZ a pergunta do titulo e nao a responde seria pior do que
 * nenhuma home. Entao a home nasce HUB: a caixa de resposta no topo diz o que a
 * ilha mede, os cartoes levam para a pergunta que JA tem resposta, e a que
 * ainda nao tem diz com uma linha o que falta, sem prometer data.
 *
 * No dia em que a resolucao for lida, a F1 toma a primeira tela da home e os
 * cartoes descem — e NENHUMA URL muda, que e o que a 32.3 protege.
 * ======================================================================== */

if ( ! function_exists( 'rodametria_casca_home_html' ) ) {
function rodametria_casca_home_html() {
	$html  = '<div class="rdm-faixa rdm-pagina">';
	$html .= '<h1>Os três números antes de comprar um elétrico</h1>';
	/* A FRASE DE PROMESSA DESTA HOME ERA A DA HOME HUB DE 29/10, E A HOME DEIXOU
	   DE SER HUB EM 06/11 — E A PRIMEIRA DAS TRES PERGUNTAS QUE ELA PROMETIA
	   RESPONDER E A UNICA QUE ESTA PAGINA RECUSA.
	   Medida no ar as 10h2xZ de 11/11/2026, revisao 78, em
	   https://rodametria.com.br/ : o primeiro paragrafo de prosa debaixo do H1
	   servia "Precisa de CNH? (...) AQUI A GENTE RESPONDE com a conta na mesa e a
	   ficha citada", e a MESMA pagina servia, 36 elementos abaixo, "Sobre
	   habilitacao esta pagina nao responde" e um titulo inteiro, "Por que esta
	   pagina nao responde sobre CNH".
	   E A METADE QUE FICOU DE UM CONSERTO JA FEITO: em 06/11 a `description`
	   desta MESMA pagina foi trocada por este mesmo motivo, e o comentario dela
	   logo acima o diz com todas as letras — "descricao que promete o que a
	   primeira tela recusa e a pagina se desdizendo na propria aba do
	   navegador". Em 09/11 o `menu_rotulo` foi trocado pela mesma razao ("o menu
	   nomeia o que a ferramenta ENTREGA"). Duas execucoes consertaram a
	   declaracao que estavam olhando, e as DUAS deixaram esta — que e a mais
	   lida das tres, porque e prosa de primeira tela. E a 20.7 literal: o mesmo
	   fato declarado a mao em lugares diferentes sobe de um lado so.
	   O QUE ELA DIZ AGORA e o que a 32.1, item 2, pede de pagina de FERRAMENTA:
	   o que a pessoa coloca e o que sai — no molde das duas irmas ("Diga a tensao
	   e a amperagem...", "Diga o seu peso e o que voce leva..."). A home passou a
	   ser pagina de ferramenta quando a F1 tomou a primeira tela, e a promessa
	   dela nao acompanhou.
	   E O NOME DA RESOLUCAO NAO ENTRA AQUI, de proposito: o `VOZ.md` proibe
	   "a Resolucao Contran no 996/2023" no titulo e no primeiro paragrafo — ela
	   mora na tabela e no "como sabemos", no fim da pagina. Por isso "a regra".
	   O QUE NAO MUDOU, e esta MEDIDO para ninguem gastar execucao mexendo: o H2
	   da F1 continua "Esse eletrico precisa de CNH?", e ele esta CERTO — o
	   `VOZ.md`, na secao "Home", o aprova letra por letra, e nomear a pergunta
	   que a pessoa digita e a forma que a regua de afirmacao de tela permite. O
	   que esta pagina nao pode e PROMETER a resposta dela. */
	$html .= '<p class="rdm-promessa">Diga a potência nominal, a velocidade máxima de fábrica e '
		. 'se tem acelerador: sai a categoria do seu elétrico — bicicleta elétrica, autopropelido '
		. 'ou ciclomotor — e o que a regra exige dele de placa e registro.</p>';

	/* Caixa de resposta no topo (32.2), e o numero dela e CONTADO do banco,
	   nunca digitado — a regra do numero de tela da secao 8. */
	$dados = rodametria_casca_banco( RODAMETRIA_ID_DADOS_F2 );
	$n_tabela = 0;
	$n_vitrine = 0;
	if ( $dados ) {
		$n_tabela  = (int) $dados['tabela']['total_do_banco'] + (int) $dados['tabela']['total_externas'];
		$n_vitrine = count( $dados['compra']['vitrine'] );
	}

	/* ---------------------------------------------------------------------
	 * 1.11.0 (06/11/2026) — A PRIMEIRA TELA DA HOME E FILTRAVEL, E A PROMESSA
	 * DE 29/10 FOI CUMPRIDA.
	 *
	 * O comentario acima diz, desde 29/10, que *"no dia em que a resolucao for
	 * lida, a F1 toma a primeira tela da home e os cartoes descem — e NENHUMA
	 * URL muda"*. Esse dia foi 05/11/2026, ~23h3x de Brasilia, no Chrome do
	 * Raphael. A ferramenta se pendura AQUI, de dentro do snippet dela, pela
	 * 32.6-b: a casca nao cresce quando a ilha cresce, e a ferramenta nao edita
	 * a casca para aparecer.
	 *
	 * FILTRO VAZIO = A HOME HUB DE 29/10, BYTE POR BYTE. E isso que acontece se
	 * o banco da F1 nao chegar ao site ou se o limiar legal voltar a `pendente`
	 * — a home volta a ser HUB sozinha, sem ninguem editar PHP. A caixa abaixo
	 * continua sendo a verdade do dia em que ela aparece.
	 * ------------------------------------------------------------------- */
	$ferramenta = (string) apply_filters( 'rodametria_home_ferramenta', '' );

	/* AS TRES FERRAMENTAS, UMA INSTRUCAO CADA. O estado de cada cartao e DERIVADO
	   pela `rodametria_casca_cartao_de_ferramenta()` — ver o comentario dela, que
	   e o item 1 do despacho de 06/11/2026. Nada aqui declara "esta no ar".

	   E UMA INSTRUCAO POR CARTAO NAO E ARRUMACAO: a regua de afirmacao de tela
	   desta ilha le o PHP por INSTRUCAO (literal em cadeia e meia frase), e um
	   `array()` com os tres dentro grudaria o "peso de quem pilota" do cartao da
	   F3 com a "faixa de km" do cartao da F2 — reprovando dois textos certos por
	   vizinhanca. Portao que reprova o certo e o caminho mais curto para alguem
	   ignora-lo (20.5). */
	$ferramentas = array();

	$ferramentas['f2'] = array(
		'slug'   => 'autonomia-patinete-eletrico',
		'titulo' => 'Quantos km ele faz no seu relevo?',
		'prosa'  => 'Tensão e amperagem da bateria entram, watt-hora e a faixa de km saem — '
			. 'com o relevo do seu trajeto descontando o que tem de descontar.',
		'rotulo' => 'Calcular a autonomia',
		'espera' => 'Está sendo publicada agora.',
	);

	$ferramentas['f1'] = array(
		'slug'   => '',
		'titulo' => 'Esse elétrico precisa de CNH?',
		'prosa'  => 'Potência, velocidade máxima e se tem acelerador decidem se o veículo é '
			. 'bicicleta elétrica, autopropelido ou ciclomotor — e a categoria é o que decide '
			. 'placa e registro.',
		'rotulo' => '',
		'espera' => 'Ainda não está no ar: o limite legal desta conta só entra com o texto '
			. 'oficial da resolução lido na fonte, e enquanto ele não estiver no nosso banco a '
			. 'gente não publica limite de potência tirado de notícia — errar para o lado '
			. 'permissivo manda alguém para a rua sem habilitação.',
	);

	$ferramentas['f3'] = array(
		'slug'   => 'peso-maximo-patinete-eletrico',
		'titulo' => 'Aguenta você e a mochila?',
		'prosa'  => 'Peso de quem pilota mais a carga, contra a carga máxima que o fabricante '
			. 'declara, com folga — e os que ficam de fora dizem por quê.',
		'rotulo' => 'Calcular a carga máxima',
		'espera' => 'Ainda não está no ar: das fichas que colhemos, só três declaram carga '
			. 'máxima, e nenhuma dessas três tem oferta aberta. Sem ficha que declare o limite, '
			. 'a conta não teria o que comparar.',
	);

	if ( '' !== $ferramenta ) {
		$html .= $ferramenta;
	} else {
		/* A CAIXA DE FORA DA PRIMEIRA TELA, E O NUMERO DELA E CONTADO.
		   Ela dizia '1' e 'de 3 ferramentas' com os dois numeros DIGITADOS, e a
		   frase seguinte afirmava que "as outras duas — a de CNH e a de carga
		   maxima — estao esperando dado". As duas afirmacoes envelheceram no
		   dia em que a F3 subiu, e e a mesma cicatriz do cartao: numero de tela
		   digitado. Agora os dois saem da contagem das paginas que EXISTEM, e as
		   ferramentas no ar sao NOMEADAS pelo proprio titulo do cartao delas. */
		$no_ar = array();
		foreach ( $ferramentas as $f ) {
			if ( '' !== (string) $f['slug']
				&& '' !== rodametria_casca_url_do_slug( $f['slug'] ) ) {
				$no_ar[] = $f['titulo'];
			}
		}
		$faltam = count( $ferramentas ) - count( $no_ar );
		$frases = array();
		if ( $no_ar ) {
			$frases[] = ( 1 === count( $no_ar ) ? 'Já responde: ' : 'Já respondem: ' )
				. implode( ' ', $no_ar );
		}
		if ( $faltam > 0 ) {
			$frases[] = ( 1 === $faltam
				? 'A que falta está esperando dado, e o cartão dela abaixo diz exatamente o quê.'
				: 'As outras ' . $faltam . ' estão esperando dado, e cada cartão abaixo diz '
					. 'exatamente o quê.' );
		}
		$html .= rodametria_casca_caixa(
			'Pronto para usar agora',
			(string) count( $no_ar ),
			'de ' . count( $ferramentas ) . ' ferramentas',
			$frases,
			'neutro' );
	}

	/* Os cartoes, na linguagem de quem pilota (VOZ.md).

	   ELES SAO UM MAPA COM CHAVE, E NAO HTML CORRIDO, desde 1.11.0: a ferramenta
	   que ocupa a primeira tela TIRA o proprio cartao da lista pelo filtro
	   `rodametria_home_cartoes`, porque cartao que aponta para a pagina em que ele
	   esta e ruido — e o `VOZ.md` e literal, *"a ferramenta principal em cima; as
	   OUTRAS ferramentas entram como cartoes"*. A chave e o que permite remover
	   por NOME e nao por posicao: lista que depende da ordem de hoje quebra calada.

	   O HTML DE CADA UM SAI DE `rodametria_casca_cartao_de_ferramenta()`, e e ela
	   que decide se o cartao e LINK ou prosa de espera — nunca este lugar. */
	$cartoes = array();
	foreach ( $ferramentas as $chave => $f ) {
		$cartoes[ $chave ] = rodametria_casca_cartao_de_ferramenta( $f );
	}

	$cartoes = (array) apply_filters( 'rodametria_home_cartoes', $cartoes );

	if ( $cartoes ) {
		/* O TITULO CONTA OS CARTOES QUE SOBRARAM, e nao diz "tres" de cabeca: a
		   lista encolhe quando uma ferramenta sobe para a primeira tela, e
		   titulo que afirma um numero que a lista nao tem e o numero de tela
		   digitado — a cicatriz mais cobrada desta ilha. Tres cartoes = a home
		   HUB, e o titulo e o de 29/10. */
		$quantos = count( $cartoes );
		if ( 3 === $quantos ) {
			$titulo_cartoes = 'As três perguntas';
		} elseif ( 1 === $quantos ) {
			$titulo_cartoes = 'A outra pergunta';
		} else {
			$titulo_cartoes = 'As outras perguntas';
		}
		$html .= '<h2>' . esc_html( $titulo_cartoes ) . '</h2>';
		$html .= '<ul class="rdm-cartoes">' . implode( '', $cartoes ) . '</ul>';
	}

	if ( $dados ) {
		$html .= '<h2>O que a gente já mediu</h2>';
		/* OS TRES NUMEROS DESTA FRASE SAO CONTADOS E A FORMA ACOMPANHA A
		   CONTAGEM (09/11/2026). Ela era escrita com o plural FIXO nos tres —
		   "N veiculos colhidos, N deles com oferta aberta e rastreavel, e N
		   combinacoes" —, e com 1 em qualquer dos tres ela serviria "1
		   veiculos", "1 deles" e "1 combinacoes". Nenhum dos tres mundos e
		   produzido pelo banco de hoje (17, 4 e 4), e os tres estao conjugados
		   agora pela mesma razao que fez o molde `ressalva_pico_com_nominal` da
		   F1 nascer antes do mundo dele: e hoje que alguem os le, e a irma
		   `prestacao_da_tabela` acabou de ser achada NO AR com o mesmo defeito.
		   Zero sai como palavra, nunca como digito no meio da frase: "0
		   veiculos colhidos" e o plural que mente da clubedomosaico (12/10). */
		/* O 17 E `registros` E O 14 E `anuncios colhidos` — UM NUMERO, UM
		   SUBSTANTIVO (09/11/2026, item 4 do despacho da ronda de hoje).
		
		   O DEFEITO MEDIDO no HTML servido desta pagina: tres afirmacoes, uma
		   pagina. Aqui dizia "Hoje o banco tem 17 VEICULOS COLHIDOS"; duas dobras
		   abaixo, "Dos 14 anuncios que a gente COLHEU" e "De 14 anuncios
		   COLHIDOS"; e na prestacao de contas, "A soma fecha os 17 registros do
		   banco" ao lado do grupo "Fora do banco, e cada um diz por que: 3". Os
		   numeros estavam todos CERTOS e as palavras nao: o verbo de colher
		   contava 17 numa frase e 14 na outra, a dois paragrafos de distancia.
		
		   O QUE FOI ESCOLHIDO, E ERA ESCOLHA ENTRE OPCOES DEFENSAVEIS (19.2):
		   17 = `registros` (tudo o que esta no arquivo, que e literalmente o que
		   `total_registros_veiculos` conta) e 14 = `anuncios colhidos` (os que o
		   banco conta). A soma fecha: 17 registros = 14 anuncios colhidos + 3
		   fora do banco, e a prestacao de contas ja enumera esses grupos.
		
		   POR QUE `anuncios` E NAO `veiculos colhidos`, QUE E O QUE O DESPACHO
		   SUGERIU: ele ofereceu a sugestao dizendo "sem escolher a redacao", e a
		   parte que obriga e "nunca os dois com o mesmo substantivo". `anuncio` e
		   LOAD-BEARING nesta ilha — a tese dela e que o numero do ANUNCIO engana,
		   e a tabela da F1 fala do que cada ANUNCIO declara, nao do que o veiculo
		   e. Trocar aquela palavra por `veiculo` consertaria a contradicao
		   apagando a distincao que o site existe para fazer (secao 26). Mudou,
		   entao, o lado que nao custava nada: o 17, que aqui nao precisava do
		   verbo de colher — a frase ao lado ja diz que cada campo entra "com a
		   ficha de onde saiu e a data da leitura".
		
		   E QUEM VIGIA ISSO E `ferramentas/teste-afirmacao-de-tela.py`, pela
		   mesma regua que `conferir-no-ar.py` aplica ao HTML servido: duas
		   contagens diferentes para o mesmo ato de colher REPROVAM. */
		$n_regs = (int) $dados['compra']['total_registros_veiculos'];
		$html .= '<p>A Rodametria não copia número de anúncio: cada campo entra no nosso banco com a '
			. 'ficha de onde saiu e a data da leitura, e campo que a ficha não declara fica vazio em '
			. 'vez de ser preenchido por estimativa. Hoje o banco tem '
			. rodametria_casca_contagem( $n_regs, 'nenhum registro', 'registro', 'registros' )
			. ', ' . rodametria_casca_contagem( $n_vitrine, 'nenhum deles com oferta aberta e rastreável',
				'dele com oferta aberta e rastreável', 'deles com oferta aberta e rastreável' )
			. ', e ' . rodametria_casca_contagem( $n_tabela, 'nenhuma combinação de bateria ainda '
				. 'calculada', 'combinação de bateria já calculada', 'combinações de bateria já '
				. 'calculadas' )
			. ' na conta de autonomia.</p>';
		$html .= '<p>O que ainda falta está dito em cada página, com a causa: é assim que a gente '
			. 'separa “não sabemos” de “não existe”.</p>';
	}

	/* A MALHA DE SINONIMO NA HOME — 07/12/2026, E ELA E A TERCEIRA METADE DE UM
	   CONSERTO QUE NASCEU PELA METADE EM 24/11.

	   O DEFEITO, MEDIDO NO AR HOJE as 19h2xZ, no HTML servido das 12 URLs e
	   dentro do `<main>`: a HOME servia CINCO links de miolo — a ancora
	   `#comprar`, um link de afiliado, o arquivo oficial da resolucao no gov.br,
	   e as duas outras ferramentas — e ZERO para o silo comercial. As tres
	   paginas de produto desta ilha (`patinete eletrico` 246 mil buscas/mes,
	   `bicicleta eletrica` 673 mil, `moto eletrica` 823 mil) alcancavam a home
	   somente pelo RODAPE, que a casca serve em TODA pagina e que a 16.9(b)
	   mantem fora da conta de entrada por isso mesmo.

	   E A 30.6 PEDE EXATAMENTE O CONTRARIO, na ultima oracao: *"a home destaca as
	   de maior intencao de compra"*. A home e a pagina mais forte desta ilha na
	   propria conta de entrada de miolo — 7 links, de 6 paginas, o maior numero
	   das 12 — e era a unica que nao passava nada para o que vende.

	   POR QUE ISTO NAO E BLOCO NOVO E NEM CODIGO NOVO: a funcao
	   `rodametria_casca_malha_de_sinonimo()` nasceu em 24/11/2026 e esta chamada
	   e a MESMA que a F2 e a F3 ja fazem, no MESMO lugar do corpo. O comentario
	   que a criou diz, com todas as letras, que mediu *"as SETE URLs que servem
	   miolo"* e nomeia `/autonomia-patinete-eletrico/` e
	   `/peso-maximo-patinete-eletrico/` como as duas que serviam zero link de
	   miolo para as filhas — a home e a TERCEIRA ferramenta desta ilha, estava no
	   mesmo estado, e ficou de fora sem que nenhuma linha dissesse por que.
	   Omissao, nao decisao: o argumento daquele comentario (*"o link daqui e o
	   PRIMEIRO link de miolo daquela pagina para aquela casa: nada e trocado e
	   nada e repetido"*) vale aqui com a mesma forca, porque aqui tambem era
	   zero.

	   POR QUE NA CASCA E NAO NO SNIPPET DA F1, e a 32.6-b nao e quebrada: quem
	   monta o corpo da home e esta funcao, nao `rodametria-f1.php` — a F1 se
	   pendura na primeira tela por filtro. A casca nao esta crescendo por causa
	   de uma ferramenta nova; ela esta chamando, na pagina que ela mesma monta,
	   funcao que ja e dela desde 24/11.

	   E ELE ENTRA NO FIM DO MIOLO, depois de "O que a gente ja mediu", pela
	   mesma razao escrita na F2: custa ZERO pixel acima da dobra e nao disputa a
	   primeira tela com a ferramenta (32.1 e 32.5). Degrada calada sem o snippet
	   de produto carregado. */
	if ( function_exists( 'rodametria_casca_malha_de_sinonimo' ) ) {
		$html .= rodametria_casca_malha_de_sinonimo();
	}

	$html .= '</div>';

	return $html;
}
}

/**
 * Leitura do banco que o Sync gravou. UM lugar so le a option, e o nome dela
 * segue o padrao do Sync desta ilha (rodametria_dados_<id com _>).
 *
 * Quando a option nao existe a funcao devolve null, e quem a chama imprime
 * pagina DEGRADADA e honesta em vez de pagina com molde cru. A cicatriz esta na
 * secao 8: "nao carregava nas options o que o Sync carrega, entao cada pagina
 * caia no aviso de 'estamos sem o banco' — que e uma pagina valida".
 */
if ( ! function_exists( 'rodametria_casca_banco' ) ) {
function rodametria_casca_banco( $id ) {
	$valor = get_option( 'rodametria_dados_' . sanitize_key( $id ) );
	if ( ! is_array( $valor ) ) {
		return null;
	}

	return $valor;
}
}

add_shortcode( 'rodametria_home', 'rodametria_casca_home_html' );

/* ===========================================================================
 * 11. CRIACAO DAS PAGINAS DA CASCA
 *
 * A home e a UNICA pagina que esta casca cria. Cada ferramenta cria a propria,
 * de dentro do snippet dela, pelo mesmo metodo — e o motivo e o da 32.6-b: a
 * casca nao cresce quando a ilha cresce.
 *
 * O WordPress NAO garante o slug pedido: se outra pagina ja ocupa o post_name
 * ele acrescenta "-2" sem avisar. Por isso a funcao devolve o slug REAL e quem
 * a chama compara. Foi assim que o hub da Robometria passou a apontar para uma
 * URL que dava 404, em 08/09/2026.
 * ======================================================================== */

if ( ! function_exists( 'rodametria_casca_garantir_pagina' ) ) {
function rodametria_casca_garantir_pagina( $slug, $titulo, $conteudo, $pai = 0 ) {
	$existente = get_posts( array(
		'post_type'   => 'page',
		'post_status' => array( 'publish', 'draft', 'pending', 'private' ),
		'meta_key'    => '_rodametria_id',
		'meta_value'  => $slug,
		'numberposts' => 1,
	) );

	$dados = array(
		'post_type'    => 'page',
		'post_title'   => $titulo,
		'post_name'    => $slug,
		'post_content' => $conteudo,
		'post_status'  => 'publish',
	);
	/* O PAI, pela 16.2: "toda pagina nova nasce com pai; pagina sem pai e defeito
	   e nao publica". Ele e opcional porque as cinco paginas da raiz que a 16.1
	   nomeia (home, sobre, contato, divulgacao de afiliados, privacidade) nao tem
	   pai — e so elas. */
	if ( (int) $pai > 0 ) {
		$dados['post_parent'] = (int) $pai;
	}

	if ( $existente ) {
		$dados['ID'] = $existente[0]->ID;
		$pid         = wp_update_post( wp_slash( $dados ), true );
	} else {
		$pid = wp_insert_post( wp_slash( $dados ), true );
	}
	if ( is_wp_error( $pid ) ) {
		return array( 'id' => 0, 'erro' => $pid->get_error_message(), 'slug' => '' );
	}
	update_post_meta( $pid, '_rodametria_id', $slug );

	$slug_real = get_post_field( 'post_name', $pid );

	return array(
		'id'        => (int) $pid,
		'slug'      => $slug_real,
		'slug_ok'   => ( $slug_real === $slug ),
		'permalink' => get_permalink( $pid ),
		'novo'      => empty( $existente ),
	);
}
}

if ( ! function_exists( 'rodametria_casca_instalar' ) ) {
function rodametria_casca_instalar() {
	$relato = array();

	$home = rodametria_casca_garantir_pagina(
		'inicio',
		'Os três números antes de comprar um elétrico',
		'[rodametria_home]' );

	if ( empty( $home['id'] ) ) {
		$relato[] = 'home: ERRO — ' . ( isset( $home['erro'] ) ? $home['erro'] : 'sem id' );

		return $relato;
	}
	$relato[] = 'home: #' . $home['id'] . ' (' . $home['slug'] . ')'
		. ( empty( $home['slug_ok'] ) ? ' — ATENCAO: slug divergente' : '' );

	if ( 'page' !== get_option( 'show_on_front' ) ) {
		update_option( 'show_on_front', 'page' );
		$relato[] = 'show_on_front: page';
	}
	if ( (int) get_option( 'page_on_front' ) !== (int) $home['id'] ) {
		update_option( 'page_on_front', (int) $home['id'] );
		$relato[] = 'page_on_front: #' . (int) $home['id'];
	}

	/* Cada ferramenta instala a propria pagina aqui, pelo mesmo gancho. */
	$relato = apply_filters( 'rodametria_instalar', $relato );

	/* E so DEPOIS a limpeza, porque ela pula a pagina inicial e precisa que a
	   home ja exista e ja esteja fixada para nao mandar a home para a lixeira. */
	foreach ( rodametria_casca_limpar_padrao() as $linha ) {
		$relato[] = $linha;
	}

	update_option( 'rodametria_casca_instalado', array(
		'versao'    => RODAMETRIA_CASCA_VERSAO,
		'assinatura' => rodametria_casca_assinatura_do_mapa(),
		'em'        => current_time( 'mysql', true ),
		'relato'    => $relato,
	), 'no' );

	return $relato;
}
}

/**
 * A ASSINATURA DO MAPA: os slugs que o mapa tem, em ordem, num texto so.
 *
 * Ela existe por um defeito medido em 29/10/2026 as 19h48Z, e ele e da familia
 * do "commit sem Sync nao e entrega". A instalacao rodava uma vez por VERSAO DA
 * CASCA, e a revisao 13 subiu casca nova e snippet de pagina nova na MESMA
 * passada do Sync: quando o `init` chamou a instalacao, o snippet novo ainda
 * nao estava carregado naquela requisicao — entao o filtro `rodametria_instalar`
 * dele nao existia, as tres paginas nao foram criadas, e a casca gravou
 * "instalado: 1.3.0". Com a versao ja marcada, a instalacao nunca mais rodaria.
 *
 * O sintoma era exatamente o que a secao 4 do contrato descreve: o `/status` em
 * 13, as cinco linhas do log dizendo `ok`, o mapa de paginas JA mostrando as
 * tres novas — e `wp-sitemap.xml` com duas URLs. **Verde em todo lugar e a
 * pagina nao existia.**
 *
 * Com a assinatura, pagina nova instala no dia em que o snippet dela entra, sem
 * ninguem tocar na versao da casca — que e o que o comentario do mapa, no topo
 * deste arquivo, promete desde a revisao 3: "a casca nao e editada quando a ilha
 * cresce".
 */
if ( ! function_exists( 'rodametria_casca_assinatura_do_mapa' ) ) {
function rodametria_casca_assinatura_do_mapa() {
	$slugs = array_keys( rodametria_casca_paginas() );
	sort( $slugs );

	return implode( ',', $slugs );
}
}

/**
 * A instalacao roda no `init`, e nao em toda requisicao: wp_insert_post em toda
 * visita e caro e sujo. Ela roda de novo quando a VERSAO DA CASCA muda OU
 * quando a ASSINATURA DO MAPA muda — e a segunda metade e a que faz pagina nova
 * nascer sem a casca ser editada. Ver a nota da assinatura acima.
 */
add_action( 'init', function () {
	$feito = get_option( 'rodametria_casca_instalado' );
	if ( is_array( $feito )
		&& isset( $feito['versao'] ) && RODAMETRIA_CASCA_VERSAO === $feito['versao']
		&& isset( $feito['assinatura'] )
		&& rodametria_casca_assinatura_do_mapa() === $feito['assinatura'] ) {
		return;
	}
	rodametria_casca_instalar();
}, 20 );

/**
 * AS VERSOES DOS SNIPPETS CARREGADOS, E A AUSENCIA E O SINAL (02/11/2026)
 * =======================================================================
 *
 * Cada snippet desta ilha define a propria constante `*_VERSAO`, e o
 * `manifest.json` passou a espelhar essa constante no campo `versao` de cada
 * item (ver o cabecalho de `ferramentas/atualizar-manifest.py`). O espelho do
 * manifest prova o que esta NO REPOSITORIO. Esta funcao prova o que esta
 * CARREGADO NO WORDPRESS, que nao e a mesma coisa e e a metade que faltava.
 *
 * POR QUE ISSO E PORTAO E NAO ENFEITE — a cicatriz e a da 20.4, e ela custou
 * SETE PAGINAS na clubedomosaico, DUAS VEZES em tres dias: o Sync grava o
 * snippet INATIVO de proposito e ATIVA depois, e quando a ativacao falha ele
 * escreve `gravado (#13) mas NAO ativado` numa linha do log e SEGUE EM FRENTE,
 * subindo a revisao. O sha256 do manifest nao pega isso, porque ele e sobre o
 * byte do repositorio, nao sobre o codigo que a requisicao carregou.
 *
 * E o mecanismo e a AUSENCIA, nao um valor errado: snippet que nao esta ativo
 * **nao roda**, logo nao chega a pendurar nada neste filtro, logo o `id` dele
 * NAO APARECE aqui. Quem confere no ar compara esta lista com os itens
 * `publicar: true` do manifest, e `id` que falta e snippet que nao carregou.
 *
 * AS CHAVES SAO OS `id` DO MANIFEST, nunca o nome da constante: e o manifest
 * que o portao tem na mao, e casar por nome de constante obrigaria o portao a
 * saber que `rodametria-institucional` se chama `RODAMETRIA_INST_VERSAO` —
 * exatamente a derivacao de cabeca que o espelho do manifest se proibe de fazer.
 */
if ( ! function_exists( 'rodametria_casca_versoes' ) ) {
function rodametria_casca_versoes() {
	$v = apply_filters( 'rodametria_versoes',
		array( 'rodametria-casca' => RODAMETRIA_CASCA_VERSAO ) );

	if ( ! is_array( $v ) ) {
		return array( 'rodametria-casca' => RODAMETRIA_CASCA_VERSAO );
	}

	$limpo = array();
	foreach ( $v as $id => $versao ) {
		if ( is_string( $id ) && '' !== $id && is_scalar( $versao ) ) {
			$limpo[ $id ] = (string) $versao;
		}
	}
	ksort( $limpo );

	return $limpo;
}
}

/* rodametria:fatia nenhuma — ENCANAMENTO: daqui ate o fim do arquivo nao sai um
 * byte de pagina. Sao as rotas REST (`/casca`, `/rotas`), a purga de cache do
 * hospedeiro, a cura da porta de entrada e o contador de quedas — codigo que
 * roda em toda requisicao e nao desenha pagina alguma. A marca nasceu em
 * 30/12/2026, fechando o despacho NORMAL de 29/12: o conserto da cura daquela
 * noite moveu a data de codigo das 12 de 12 paginas, QUATRO delas ate a tela.
 * A causa, a escolha entre as tres saidas e a guarda que torna o esquecimento
 * barulhento estao em `regras/fatias_de_codigo.py`, e nao aqui — esta marca
 * so delimita. */
/* O /status da ilha ganha a linha da casca, para a verificacao da secao 8 poder
 * ler o que foi instalado sem ninguem precisar entrar no painel. */
add_action( 'rest_api_init', function () {
	register_rest_route( 'rodametria/v1', '/casca', array(
		'methods'             => 'GET',
		'permission_callback' => '__return_true',
		'callback'            => function () {
			$feito = get_option( 'rodametria_casca_instalado' );
			$mapa  = array();
			foreach ( rodametria_casca_paginas() as $slug => $p ) {
				$mapa[ $slug ] = array(
					'nome' => isset( $p['nome'] ) ? $p['nome'] : $slug,
					'url'  => rodametria_casca_url_do_slug( $slug ),
				);
			}

			return array(
				'versao_casca' => RODAMETRIA_CASCA_VERSAO,
				'versoes'      => rodametria_casca_versoes(),
				'instalado'    => $feito ? $feito : null,
				'paginas'      => $mapa,
				/* A MESMA PERGUNTA QUE O RETRATO DA 29.3 RESPONDE, AQUI SEM
				   TOKEN (03/11/2026). O retrato da rota `/rotas` exige o token
				   do Sync, que não está no repositório e não deve estar — então
				   o "pronto quando" do despacho da purga não era conferível
				   desta nuvem, e portão que não roda não é portão. Isto é um
				   booleano sobre a existência de uma função desta ilha: não é
				   segredo do servidor, que é o que a 29.3 manda não vazar. */
				'tem_purga_de_cache' => function_exists( 'rodametria_casca_purgar_cache' ),
				/* A TRAVA DA 9-c, PELA MESMA REGRA DOS DOIS CAMPOS AO LADO
				   (03/12/2026). `tem_cura_de_url_fraca` diz se o guarda de
				   URL fraca esta carregado nesta ilha. Ele existe porque o
				   veredito dele e um 404, e 404 e indistinguivel de "a
				   reescrita caiu" — que e exatamente o defeito que a secao 29
				   desta ilha ja pagou SEIS vezes. Com o booleano, o portao
				   sabe se o 404 de `/page/2/` e a trava funcionando ou a
				   porta no chao, sem precisar do token. A ausencia e o
				   sinal (20.7). */
				'tem_cura_de_url_fraca' => function_exists( 'rodametria_casca_curar_url_fraca' ),
				'tem_cura_de_paginacao_por_query' => function_exists( 'rodametria_casca_url_sem_paginacao' ),
				/* `tem_cura_de_caixa_na_url` e da 9-f. O veredito dela no ar e
				   um 301, e 301 sozinho nao distingue o conserto de um
				   redirecionamento qualquer do hospedeiro — e e a mesma razao
				   pela qual a linha de cima existe. */
				'tem_cura_de_caixa_na_url' => function_exists( 'rodametria_casca_caminho_da_caixa_certa' ),
				/* A TRAVA DA 9-d (03/12/2026), pela mesma regra dos campos ao
				   lado: o veredito dela e um 301, e 301 sozinho nao distingue o
				   conserto de um redirecionamento qualquer do hospedeiro. A
				   ausencia e o sinal (20.7). */
				'tem_cura_de_feed_sem_sindicacao' => function_exists( 'rodametria_casca_feed_sem_sindicacao' ),
				/* A TRAVA DA 9-e (03/12/2026), e aqui o booleano vale mais que
				   nos campos ao lado: o veredito dela e uma PALAVRA dentro do
				   corpo, e corpo de pagina de erro e exatamente o que o cache
				   deste hospedeiro repoe com 200. Sem este campo, `noindex`
				   ausente no ar seria indistinguivel de "a casca nova nao
				   desembarcou". A ausencia e o sinal (20.7). */
				'tem_noindex_no_erro' => function_exists( 'rodametria_casca_robots_do_erro' ),
				/* A CURA DA PORTA (secao 14), PELA MESMA REGRA DO CAMPO ACIMA.
				   `tem_cura_da_porta` diz se a excecao da 29.4 esta carregada
				   nesta ilha, e `fonte_do_log_da_cura` diz POR ONDE a linha
				   dela seria escrita — `funcao:` pela do Sync, `option:` pelo
				   caminho de reserva, `null` quando nao ha caminho nenhum e a
				   cura, por desenho, NAO acontece. Os dois existem porque o
				   snippet do Sync desta ilha nao esta no repositorio: sem eles,
				   "a cura nunca escreveu linha nenhuma" e indistinguivel de
				   "a cura nunca precisou escrever", e a primeira e um defeito e
				   a segunda e o desfecho sadio. A ausencia e o sinal (20.7). */
				'tem_cura_da_porta'    => function_exists( 'rodametria_casca_cura_da_porta' ),
				'fonte_do_log_da_cura' => function_exists( 'rodametria_casca_cura_fonte_do_log' )
					? rodametria_casca_cura_fonte_do_log() : null,
				/* 14-b. O RETRATO MINIMO DA PORTA, SEM TOKEN (17/11/2026). Os
				   dois campos acima dizem se a cura esta CARREGADA e por onde
				   ela FALARIA; nenhum dos dois diz se a porta esta de pe AGORA,
				   e foi essa a pergunta que esta nuvem nao conseguiu responder
				   na queda de hoje. A funcao que monta este retrato explica o
				   acontecimento inteiro e diz o que ele NAO publica. */
				'porta'                => function_exists( 'rodametria_casca_porta_retrato_publico' )
					? rodametria_casca_porta_retrato_publico(
						rodametria_casca_cura_tem_bloco( rodametria_casca_cura_caminho() ),
						rodametria_casca_cura_espera_s(
							(int) get_option( RODAMETRIA_CASCA_CURA_OPTION, 0 ),
							time(),
							RODAMETRIA_CASCA_CURA_INTERVALO
						),
						/* 14-c (17/11/2026). O contador entra por aqui, e nao
						   de dentro do retrato, para o retrato continuar PURO
						   e o portao poder fabricar o estado que o disco deste
						   conteiner nao encena. */
						function_exists( 'rodametria_casca_porta_quedas_publico' )
							? rodametria_casca_porta_quedas_publico( rodametria_casca_porta_estado(), time() )
							: null
					) : null,
			);
		},
	) );
} );

/* =========================================================================
 * 12. A PORTA DE ENTRADA DO SITE, MEDIDA POR DENTRO — seção 29.3 do
 *     ARQUIPELAGO.md (03/11/2026)
 *
 * ESTA SEÇÃO É UMA DÍVIDA DE NASCIMENTO, E O PREÇO DELA FOI PAGO NA ILHA
 * IRMÃ. A 29.3 diz, desde 24/09/2026, que "a casca de TODA ilha serve
 * ?rest_route=/<ilha>/v1/rotas". Esta casca nasceu em 29/10/2026 sem ela, e a
 * varredura do despacho de 02/11/2026 em `dados/despachos.md` listou esta ilha
 * com `NÃO` nessa coluna, ao lado da aquametria.
 *
 * O CUSTO NÃO É HIPÓTESE — é a conta de uma queda que acabou de acontecer, e
 * numa ilha do MESMO plano de cPanel que este domínio (`/home3/rapha921/`):
 * em 30/10/2026 a ronda achou a robometria com 13 de 14 URLs em 404 e a home
 * em 200, e o despacho daquele dia escreveu "não é consertável pelo
 * repositório" — porque a rota que o consertaria não existia lá. A ilha passou
 * 30/10, 31/10, 01/11 e 02/11 fora do ar. A rota nasceu lá em 02/11 e o
 * defeito que ficou quatro dias de pé caiu em dois minutos depois disso.
 * A porta desta conta já caiu QUATRO vezes com a mesma assinatura.
 *
 * É a 29.1 na forma mais cara: todo portão desta ilha entra pela porta que
 * continua aberta. O Sync é `/?rodametria_sync=`, uma query na raiz. O
 * `/status` e o `/casca` são rotas REST, alcançáveis por `?rest_route=`. A
 * bancada roda sem rede. Os quatro estariam verdes com o site morto — e os
 * quatro continuariam certos, e continuariam irrelevantes.
 *
 *   ?rest_route=/rodametria/v1/rotas&token=<token do Sync>
 *   ?rest_route=/rodametria/v1/rotas&token=<token do Sync>&reparar=1
 *
 * O reparo é `flush_rewrite_rules( true )` — o mesmo caminho do botão Salvar
 * de Configurações > Links permanentes, que é o conserto que a documentação do
 * WordPress manda fazer para este defeito. A diferença é que daqui ele é
 * MEDIDO: a resposta traz o retrato de antes e o de depois, e quem lê compara
 * os dois em vez de acreditar.
 *
 * O `flush_rewrite_rules( false )` que já existe nesta casca (página criada) e
 * nos três snippets de página NÃO conserta isto e nunca consertou: o `false` é
 * a purga mole, que regrava a option `rewrite_rules` no banco e não encosta no
 * `.htaccess`. Era a escolha certa para o que ele faz — remontar a estrutura
 * de páginas não é motivo para reescrever a porta do site — e é por isso que o
 * reparo daqui é outra função, com outro portão, e não uma troca de argumento
 * lá dentro.
 *
 * NÃO HÁ GANCHO AUTOMÁTICO, e isso é a 29.4 e não preguiça: porta de entrada
 * que se conserta calada a cada carregamento é a que ninguém consegue desfazer
 * no dia em que estiver errada. O reparo é pedido, com token, e devolve o
 * antes e o depois para quem pediu comparar.
 *
 * O QUE ESTA SEÇÃO NÃO ALCANÇA, escrito para ninguém procurar aqui depois: se
 * o hospedeiro tiver desligado o `AllowOverride`, o `.htaccess` volta a ser
 * escrito e o Apache continua ignorando. Nesse caso o diagnóstico mostra o
 * arquivo gravado e correto E as URLs continuam em 404 — e aí é chamado na
 * HostGator, não é código desta ilha. O diagnóstico existe justamente para
 * separar os dois mundos com número em vez de palpite.
 *
 * AS DUAS COISAS EM QUE ESTA ILHA DIVERGE DO MODELO, ditas aqui porque
 * divergência calada é a que a próxima execução lê como descuido:
 *
 *   (a) ~~ESTA ILHA NÃO TEM FUNÇÃO DE PURGA DE CACHE.~~ **FECHADA EM
 *       03/11/2026, na casca 1.8.0:** a purga existe, mora na seção 13 deste
 *       arquivo e entrou COM os dois portões que o despacho exigia
 *       (`teste-purga-cache.php` e `mutacoes-purga-cache.py`). A chamada
 *       abaixo continua guardada por `function_exists` de propósito — ela é o
 *       contrato entre as duas seções, não uma suposição sobre esta ilha —, e
 *       `tem_purga_de_cache` continua saindo no retrato, agora dizendo `true`.
 *       O texto anterior desta alínea dizia que a chamada era no-op e que a
 *       primeira leitura depois de um reparo podia medir a cópia velha do
 *       hospedeiro: era verdade entre 03/11 às 10h4xZ e 03/11 às 13hxxZ, e
 *       deixou de ser. Quem reparar daqui continua lendo com quebra de cache,
 *       porque purga do hospedeiro não é promessa de cache de borda.
 *
 *   (b) O SNIPPET DO SYNC DESTA ILHA NÃO ESTÁ NO REPOSITÓRIO — as outras três
 *       têm o seu. Então o nome da função que guarda o token NÃO pôde ser
 *       conferido no chão, só herdado do padrão das irmãs
 *       (`<ilha>_sync_token()` e a option de mesmo nome). Herdar nome sem
 *       conferir é exatamente a derivação de cabeça que a 20.7 proíbe, e aqui
 *       ela erraria CALADA: `token_esperado()` devolveria vazio, a permissão
 *       negaria TODO pedido — inclusive o certo — e a rota seria um portão
 *       morto com cara de portão. É por isso que a negativa desta rota diz
 *       QUAL das três coisas faltou, em código de erro distinto, e os três
 *       códigos são legíveis SEM o token (ver a nota do `permission_callback`).
 *       A ausência passou a falar: é o mecanismo da 20.7 noutro traje.
 * ========================================================================= */

if ( ! function_exists( 'rodametria_casca_token_esperado' ) ) {
/**
 * O token do Sync, lido de onde o Sync o guarda.
 *
 * A função do Sync é preferida porque ela CRIA o token quando ele ainda não
 * existe; a option é o caminho de quem só lê. Um segundo segredo para esta
 * ilha seria um segredo a mais para perder.
 */
function rodametria_casca_token_esperado() {
	if ( function_exists( 'rodametria_sync_token' ) ) {
		$t = rodametria_sync_token();
		if ( is_string( $t ) && '' !== $t ) {
			return $t;
		}
	}
	$guardado = get_option( 'rodametria_sync_token', '' );

	return is_string( $guardado ) ? $guardado : '';
}
}

if ( ! function_exists( 'rodametria_casca_fonte_do_token' ) ) {
/**
 * DE ONDE o token veio, para quem tem o token poder ler.
 *
 * Existe por causa da divergência (b) do cabeçalho desta seção: o Sync desta
 * ilha não está no repositório, então o nome da função é herdado e não
 * conferido. Este campo é o que transforma "a rota nega tudo" em
 * "a rota nega tudo PORQUE o nome da fonte está errado".
 */
function rodametria_casca_fonte_do_token() {
	if ( function_exists( 'rodametria_sync_token' ) ) {
		$t = rodametria_sync_token();
		if ( is_string( $t ) && '' !== $t ) {
			return 'funcao:rodametria_sync_token';
		}
	}
	$guardado = get_option( 'rodametria_sync_token', '' );
	if ( is_string( $guardado ) && '' !== $guardado ) {
		return 'option:rodametria_sync_token';
	}

	return null;
}
}

if ( ! function_exists( 'rodametria_casca_carregar_ferramentas_de_admin' ) ) {
/**
 * Traz `get_home_path()`, `got_mod_rewrite()` e `save_mod_rewrite_rules()`.
 *
 * As três moram em `wp-admin/includes/` e não existem numa requisição comum.
 * Sem elas o `flush_rewrite_rules( true )` vira o `false`: o `flush_rules()`
 * do WordPress só chama `save_mod_rewrite_rules()`
 * `if ( function_exists(...) )`, e num carregamento sem admin essa condição é
 * falsa — o reparo pareceria rodar e não encostaria no arquivo. É a família do
 * "portão que nunca rodou é função morta", e aqui seria pior: um verde dizendo
 * que a porta foi consertada.
 */
function rodametria_casca_carregar_ferramentas_de_admin() {
	if ( ! defined( 'ABSPATH' ) ) {
		return false;
	}
	foreach ( array( 'file.php', 'misc.php' ) as $arquivo ) {
		$caminho = ABSPATH . 'wp-admin/includes/' . $arquivo;
		if ( is_readable( $caminho ) ) {
			require_once $caminho;
		}
	}

	return function_exists( 'get_home_path' )
		&& function_exists( 'got_mod_rewrite' )
		&& function_exists( 'save_mod_rewrite_rules' );
}
}

if ( ! function_exists( 'rodametria_casca_diagnostico_rotas' ) ) {
/**
 * O retrato do roteamento, medido de dentro do servidor.
 *
 * Só número e fato: o que o arquivo é, não o que deveria ser. Quem decide se
 * está certo é quem lê a resposta contra as URLs no ar — este lado não opina.
 */
function rodametria_casca_diagnostico_rotas() {
	$tem_admin = rodametria_casca_carregar_ferramentas_de_admin();
	$raiz      = function_exists( 'get_home_path' ) ? get_home_path() : ABSPATH;
	$arquivo   = rtrim( (string) $raiz, '/\\' ) . DIRECTORY_SEPARATOR . '.htaccess';

	/* AS FUNCOES DE `stat` DO PHP SAO CACHEADAS DENTRO DA REQUISICAO, e sem esta
	   linha o retrato de DEPOIS do reparo e o retrato de ANTES.
	   `file_exists()`, `filesize()`, `filemtime()`, `is_readable()` e
	   `is_writable()` leem o cache de stat; `file_get_contents()` nao. Entao o
	   reparo que acabou de criar o arquivo sairia com `existe: false` e
	   `bytes: 0` — e `reparado` e calculado SOBRE `existe`, logo a resposta
	   diria que a porta NAO foi consertada depois de conserta-la.
	   REPROVACAO FALSA, que e pior que nenhuma: a 20.5 escreve com todas as
	   letras que "portao que reprova pagina certa e o caminho mais curto para
	   alguem ignora-lo".
	   NAO E TEORIA — foi medido no chao em 03/11/2026, antes de esta rota ir ao
	   ar, pelo `ferramentas/teste-rotas.php`: a afirmacao que exige
	   `antes.bytes < depois.bytes` reprovou na primeira passada, com o reparo
	   tendo escrito o bloco do WordPress de verdade no arquivo fabricado.
	   O MODELO DA 29.3 NAO TEM ESTA LINHA, e as duas ilhas que servem a rota
	   (clubedomosaico desde 24/09 e robometria desde 02/11) estao sem ela —
	   virou despacho em `dados/despachos.md`, porque a secao 3 proibe editar
	   ilha que esta execucao nao reservou. */
	clearstatcache( true, $arquivo );

	$regras = get_option( 'rewrite_rules' );

	$retrato = array(
		'versao_casca'         => RODAMETRIA_CASCA_VERSAO,
		'permalink_structure'  => (string) get_option( 'permalink_structure', '' ),
		'regras_no_banco'      => is_array( $regras ) ? count( $regras ) : 0,
		'ferramentas_de_admin' => $tem_admin,
		'mod_rewrite'          => function_exists( 'got_mod_rewrite' ) ? (bool) got_mod_rewrite() : null,
		'home_url'             => home_url( '/' ),
		'site_url'             => site_url( '/' ),
		'raiz_gravavel'        => is_writable( (string) $raiz ),
		'fonte_do_token'       => rodametria_casca_fonte_do_token(),
		'tem_purga_de_cache'   => function_exists( 'rodametria_casca_purgar_cache' ),
		'htaccess'             => array(
			'caminho'  => $arquivo,
			'existe'   => file_exists( $arquivo ),
			'legivel'  => is_readable( $arquivo ),
			'gravavel' => is_writable( $arquivo ),
			'bytes'    => file_exists( $arquivo ) ? (int) filesize( $arquivo ) : 0,
			/* O `mtime` entra como FATO e nunca como sinal, e isto está medido:
			   em 05/10/2026, na segunda queda da clubedomosaico, três leituras
			   espaçadas por ~20 segundos devolveram 10:23:49, 10:24:10 e
			   10:24:31 — o arquivo é reescrito A CADA REQUISIÇÃO e acompanha o
			   relógio de quem lê. Vigiar esta data é o portão que qualquer um
			   escreveria primeiro e que não mede nada: o arquivo parece
			   recém-salvo todos os dias, inclusive nos dias em que está errado.
			   Quem for vigiar a porta vigia `blocos` e `tem_wordpress`. */
			'mtime'    => file_exists( $arquivo ) ? gmdate( 'Y-m-d H:i:s', (int) filemtime( $arquivo ) ) . 'Z' : null,
		),
	);

	/* O conteúdo do arquivo entra pelos MARCADORES e pela contagem de regras de
	   reescrita, nunca inteiro (29.3): `.htaccess` de hospedeiro compartilhado
	   carrega bloco de segurança de terceiro, e despejar isso numa resposta
	   HTTP é entregar a configuração do servidor a quem tiver o token. O que a
	   Fundação precisa saber é se o bloco do WordPress está lá — e isso são
	   duas linhas. */
	if ( $retrato['htaccess']['legivel'] ) {
		$texto = (string) @file_get_contents( $arquivo );
		preg_match_all( '/^#\s*BEGIN\s+(.+)$/mi', $texto, $achados );
		$retrato['htaccess']['blocos']         = array_map( 'trim', $achados[1] );
		$retrato['htaccess']['tem_wordpress']  = (bool) preg_match( '/^#\s*BEGIN\s+WordPress\s*$/mi', $texto );
		$retrato['htaccess']['linhas_rewrite'] = preg_match_all( '/^\s*Rewrite(Rule|Cond|Engine|Base)/mi', $texto );
	}

	return $retrato;
}
}

if ( ! function_exists( 'rodametria_casca_reparar_rotas' ) ) {
/**
 * Reescreve as regras de reescrita, e devolve o antes e o depois.
 *
 * `flush_rewrite_rules( true )` é o mesmo caminho do botão Salvar dos Links
 * permanentes. A purga de cache vai junto porque o defeito que trouxe esta
 * função foi lido, por dias, através de página servida de cache: sem ela, a
 * primeira medição depois do reparo mediria a cópia velha e diria que não
 * funcionou. Desde a casca 1.8.0 (03/11/2026) a função existe nesta ilha, na
 * seção 13; a chamada segue guardada por `function_exists` porque é assim que
 * as duas seções se falam, e `tem_purga_de_cache` no retrato continua dizendo
 * qual dos dois mundos está no ar, em vez de esconder.
 */
function rodametria_casca_reparar_rotas() {
	$antes = rodametria_casca_diagnostico_rotas();

	if ( ! $antes['ferramentas_de_admin'] ) {
		return array(
			'reparado' => false,
			'motivo'   => 'as funcoes de wp-admin/includes nao carregaram; sem elas o flush nao escreve o .htaccess',
			'antes'    => $antes,
			'depois'   => $antes,
		);
	}

	flush_rewrite_rules( true );

	if ( function_exists( 'rodametria_casca_purgar_cache' ) ) {
		rodametria_casca_purgar_cache();
	}

	$depois = rodametria_casca_diagnostico_rotas();

	return array(
		'reparado' => ( $depois['htaccess']['existe'] && ! empty( $depois['htaccess']['tem_wordpress'] ) ),
		'motivo'   => null,
		'antes'    => $antes,
		'depois'   => $depois,
	);
}
}

add_action( 'rest_api_init', function () {
	if ( ! function_exists( 'register_rest_route' ) ) {
		return;
	}
	register_rest_route( 'rodametria/v1', '/rotas', array(
		'methods'             => 'GET',
		'callback'            => function ( $pedido ) {
			if ( '1' === (string) $pedido->get_param( 'reparar' ) ) {
				return rodametria_casca_reparar_rotas();
			}

			return rodametria_casca_diagnostico_rotas();
		},
		/* A NEGATIVA DIZ QUAL DAS TRES COISAS FALTOU, e os tres codigos sao
		   legiveis SEM o token. O modelo das irmas devolve `false`, que o
		   WordPress traduz num 401 generico — e um 401 generico junta dois
		   mundos que o conserto separa: "o pedido trouxe o token errado"
		   (a rota esta viva e a parede funciona) e "esta casca nao achou de
		   onde ler o token" (a rota esta MORTA e nega tudo, inclusive o
		   pedido certo). Esta ilha precisa da distincao porque o Sync dela
		   nao esta no repositorio e o nome da fonte do token e herdado e nao
		   conferido — ver a divergencia (b) no cabecalho desta secao.
		   O `status` vai EXPLICITO em cada WP_Error: `WP_REST_Server` usa o
		   `data['status']` do erro e cai em 500 quando ele falta, e 500 numa
		   parede de permissao e exatamente o tipo de verde errado que a 20.5
		   nomeia. */
		'permission_callback' => function ( $pedido ) {
			$esperado = rodametria_casca_token_esperado();
			if ( '' === $esperado ) {
				return new WP_Error(
					'rodametria_rotas_sem_fonte_de_token',
					'esta casca nao achou de onde ler o token do Sync; a rota nega TODO pedido ate isso ser consertado',
					array( 'status' => 401 )
				);
			}
			$vindo = (string) $pedido->get_param( 'token' );
			if ( '' === $vindo ) {
				return new WP_Error(
					'rodametria_rotas_token_ausente',
					'falta o parametro token',
					array( 'status' => 401 )
				);
			}
			if ( ! hash_equals( $esperado, $vindo ) ) {
				return new WP_Error(
					'rodametria_rotas_token_invalido',
					'token invalido',
					array( 'status' => 401 )
				);
			}

			return true;
		},
	) );
} );

/* =========================================================================
 * 13. A PURGA DE CACHE DO HOSPEDEIRO — a divergência (a) da seção 12,
 *     fechada em 03/11/2026
 *
 * POR QUE ESTA SEÇÃO NASCEU DEPOIS DA 12, E NÃO JUNTO COM ELA. A seção 12
 * entrou em 03/11/2026 com a chamada da purga já escrita e GUARDADA por
 * `function_exists`, no-op, e com o cabeçalho dizendo com todas as letras que
 * esta ilha era a única no ar sem a função. Não foi esquecimento: purga que
 * apaga arquivo em disco é exatamente a função que entrou no Arquipélago com a
 * armadilha do `realpath('')` — e portar isso de carona, no fim de um bloco que
 * já havia mexido na porta de entrada do site, é como o defeito nasce. Virou
 * despacho NORMAL em `dados/despachos.md`, e este é o bloco que o fecha, com os
 * DOIS portões da aquametria do lado (`ferramentas/teste-purga-cache.php` e
 * `ferramentas/mutacoes-purga-cache.py`), que é a condição que o despacho
 * escreveu.
 *
 * ONDE ISSO CUSTA, e é medido nas irmãs e não suposto aqui: o reparo da 29.3
 * chama a purga DEPOIS do `flush_rewrite_rules( true )`, porque o defeito que
 * trouxe esta função foi lido, por dias, através de página servida de cache —
 * sem a purga, a primeira medição depois do reparo mede a cópia velha e diz que
 * não funcionou. É reprovação falsa, a mesma família que a 20.5 chama de "o
 * caminho mais curto para alguém passar a ignorar um portão", e no uso real é
 * pior: quem lê isso numa ilha caída conclui, pela 29.4, que o `AllowOverride`
 * está desligado e abre chamado na HostGator por um defeito que o reparo já
 * desfez.
 *
 * A LISTA DE GANCHOS É DEFENSIVA DE PROPÓSITO. A ilha não escolhe o hospedeiro
 * e não pode medir daqui qual cache estará instalado amanhã; cada entrada é um
 * `if` sobre algo que pode não existir, e nenhuma é obrigatória. O que NÃO é
 * defensivo são as guardas da função que apaga arquivo, e quem as mede é
 * `ferramentas/teste-purga-cache.php`, com `ferramentas/mutacoes-purga-cache.py`
 * cobrando que o portão reprove — e reprove PELA AFIRMAÇÃO CERTA — quando cada
 * guarda é retirada uma por vez.
 *
 * E A FALTA DESTA FUNÇÃO ERA DITA EM VEZ DE ESCONDIDA, que é o mecanismo da
 * 20.7 noutro traje: `tem_purga_de_cache` sai no retrato da rota da 29.3 desde
 * que a rota nasceu, e a partir desta revisão sai TAMBÉM no `/casca`, que é
 * público. A diferença importa e está escrita no `REGISTRO.md`: o retrato da
 * rota exige o token do Sync, que não está no repositório, então o "pronto
 * quando" do despacho não era conferível desta nuvem. No `/casca` ele é — e
 * booleano sobre a existência de uma função não é segredo do servidor (29.3).
 * ========================================================================= */

if ( ! function_exists( 'rodametria_casca_purgar_cache' ) ) {
/**
 * Esvazia o cache do hospedeiro, UMA vez por requisição.
 *
 * O `static` existe porque uma revisão do Sync grava muitas options, e o
 * gatilho desta função é a gravação de option: sem ele, uma revisão que grava
 * vinte options faria vinte varreduras de pasta na mesma requisição.
 */
function rodametria_casca_purgar_cache() {
	static $ja = false;
	if ( $ja ) {
		return;
	}
	$ja = true;

	/* Endurance Page Cache — é o que o `x-server-cache` desta hospedagem
	   anuncia. As duas formas: a ação que as versões novas escutam e o método
	   da classe, para as antigas. */
	do_action( 'epc_purge' );
	do_action( 'epc_purge_request' );
	if ( class_exists( 'Endurance_Page_Cache' ) ) {
		$epc = new Endurance_Page_Cache();
		if ( method_exists( $epc, 'purge_all' ) ) {
			$epc->purge_all();
		}
	}

	/* A PURGA QUE NÃO DEPENDE DO NOME DO GANCHO: esvaziar
	   `wp-content/endurance-page-cache/`, que é o que o `purge_all()` do próprio
	   plugin faz. Ela existe porque o gancho pode ter mudado de nome entre
	   versões, e gancho que ninguém escuta falha em silêncio.

	   AS GUARDAS, e nenhuma é decoração — este é o único código desta ilha que
	   apaga arquivo: o caminho é montado a partir de WP_CONTENT_DIR e nunca de
	   entrada de requisição; o caminho real é conferido contra a raiz a cada
	   nível da recursão; link simbólico não é seguido; e caminho VAZIO é
	   recusado antes de tudo. */
	$pasta = defined( 'WP_CONTENT_DIR' ) ? WP_CONTENT_DIR . '/endurance-page-cache' : '';
	if ( '' !== $pasta && is_dir( $pasta ) && ! is_link( $pasta ) ) {
		rodametria_casca_esvaziar_pasta( $pasta, $pasta );
	}

	/* Os outros, cada um só se estiver lá. Nenhum é esperado neste host. */
	if ( function_exists( 'wp_cache_clear_cache' ) ) {   // WP Super Cache
		wp_cache_clear_cache();
	}
	if ( function_exists( 'rocket_clean_domain' ) ) {    // WP Rocket
		rocket_clean_domain();
	}
	if ( function_exists( 'w3tc_flush_all' ) ) {         // W3 Total Cache
		w3tc_flush_all();
	}
	do_action( 'litespeed_purge_all' );                  // LiteSpeed Cache
}
}

/**
 * Apaga o conteúdo de uma pasta de cache, e NUNCA sai dela.
 *
 * `$raiz` viaja em toda chamada e é conferida a cada nível: antes de apagar
 * qualquer coisa, o caminho real tem de começar pelo caminho real da raiz, COM
 * a barra separadora no fim. É o que impede um link simbólico, um `..`, uma
 * pasta montada — ou uma pasta vizinha cujo nome apenas COMEÇA pelo da raiz —
 * de virarem uma exclusão em outro lugar do disco. A pasta raiz em si não é
 * removida, só esvaziada: o plugin a recria, e sumir com ela não é direito
 * desta ilha.
 *
 * A PRIMEIRA LINHA DESTA FUNÇÃO FOI ESCRITA, NA AQUAMETRIA, DEPOIS DE ELA
 * APAGAR A ILHA INTEIRA, em 15/09/2026, e o registro é copiado para cá porque a
 * causa é uma armadilha da linguagem que nenhuma leitura do código revelaria.
 * **`realpath('')` não devolve `false` em PHP: devolve o DIRETÓRIO DE TRABALHO
 * ATUAL.** Então, chamada com caminho e raiz vazios, a guarda de contenção
 * comparava o diretório atual consigo mesmo, aprovava, e a recursão esvaziava o
 * diretório de trabalho — que na bancada é a pasta da ilha. Foram 117 arquivos
 * apagados, recuperados na hora com `git checkout` porque o repositório é o
 * lugar do trabalho (seção 3); num servidor não haveria de onde recuperar.
 *
 * O QUE ISSO DIZ SOBRE A GUARDA, e é maior do que o caso: ela era escrita como
 * "o caminho real tem de estar DENTRO da raiz real", que é a pergunta certa — e
 * `realpath()` respondeu por um caminho que nunca foi pedido. Guarda que confia
 * numa função de biblioteca para dizer "isto não existe" herda todos os valores
 * que essa função devolve quando a entrada é degenerada. A primeira linha não
 * substitui a guarda: ela recusa o vazio ANTES, para que a comparação nunca
 * chegue a acontecer sobre um caminho inventado pela linguagem. O caso 5 do
 * portão é o que impede essa linha de ser retirada por parecer redundante.
 *
 * NO SITE NADA DISSO ACONTECE: o único chamador monta o caminho a partir de
 * `WP_CONTENT_DIR` e já exige `'' !== $pasta && is_dir( $pasta )`. O defeito era
 * da FUNÇÃO, não do caminho de produção — e é exatamente o tipo de defeito que
 * só aparece quando alguém escreve o portão, que é o motivo de o portão existir.
 */
if ( ! function_exists( 'rodametria_casca_esvaziar_pasta' ) ) {
function rodametria_casca_esvaziar_pasta( $pasta, $raiz ) {
	if ( ! is_string( $pasta ) || ! is_string( $raiz ) || '' === $pasta || '' === $raiz ) {
		return;
	}

	$real_raiz = realpath( $raiz );
	$real      = realpath( $pasta );
	if ( ! $real_raiz || ! $real || 0 !== strpos( $real . DIRECTORY_SEPARATOR,
		rtrim( $real_raiz, DIRECTORY_SEPARATOR ) . DIRECTORY_SEPARATOR ) ) {
		return;
	}

	$itens = @scandir( $real );
	if ( ! is_array( $itens ) ) {
		return;
	}
	foreach ( $itens as $item ) {
		if ( '.' === $item || '..' === $item ) {
			continue;
		}
		$caminho = $real . DIRECTORY_SEPARATOR . $item;
		if ( is_link( $caminho ) ) {
			/* Link simbólico não é seguido: apagar o link é seguro, apagar o que
			   ele aponta seria sair da pasta sem perceber. */
			@unlink( $caminho );
		} elseif ( is_dir( $caminho ) ) {
			rodametria_casca_esvaziar_pasta( $caminho, $real_raiz );
			@rmdir( $caminho );
		} else {
			@unlink( $caminho );
		}
	}
}
}

/**
 * O GATILHO: a ilha acabou de gravar dado no site.
 *
 * O Sync escreve `rodametria_dados_*` e `rodametria_sync_estado` a cada
 * aplicação, e a casca escreve `rodametria_casca_instalado` quando remonta a
 * estrutura, então uma revisão que muda QUALQUER coisa passa por aqui. O
 * prefixo é conferido para a purga não disparar em gravação de option de
 * terceiro — uma varredura de pasta em cada `update_option` do site inteiro —, e
 * o `static` da função acima faz a purga acontecer UMA vez por requisição.
 */
if ( ! function_exists( 'rodametria_casca_purgar_ao_gravar' ) ) {
function rodametria_casca_purgar_ao_gravar( $opcao ) {
	if ( 0 === strpos( (string) $opcao, 'rodametria_' ) ) {
		rodametria_casca_purgar_cache();
	}
}
}
add_action( 'updated_option', 'rodametria_casca_purgar_ao_gravar', 10, 1 );
add_action( 'added_option', 'rodametria_casca_purgar_ao_gravar', 10, 1 );

/* =========================================================================
 * 14. A CURA DA PORTA DE ENTRADA — a excecao nomeada da secao 29.4 do
 *     ARQUIPELAGO.md (12/11/2026)
 *
 * ITEM 1 DO DESPACHO DE CLASSE DA SENTINELA DE 11/11/2026, no `PROMPT.md` da
 * robometria, que diz com todas as letras: "a rodametria tambem esta sem a
 * cura, e o PROMPT.md dela registra isso" e "COPIE, NAO REINVENTE". A primeira
 * implementacao e a da clubedomosaico (casca 1.26.0, secao 6-b); esta e a
 * segunda, e as cinco travas sao as mesmas cinco do contrato.
 *
 * E O MOTIVO NAO E DE CLASSE SO: ESTA ILHA PAGOU A QUEDA COM INDEXACAO, e a
 * conta esta medida nesta mesma passada. A porta desta raiz caiu em 05/11/2026
 * entre 04/11 as 20h1xZ e 05/11 as 10h19Z, ficou no chao as 16 horas seguintes
 * (tres execucoes a mediram no chao: 10h19Z, 13h2xZ e 19h17Z) e so levantou as
 * ~02h3xZ de 06/11, pela mao do Raphael no cPanel. O Googlebot passou DENTRO
 * dessa janela — ultimo rastreamento de `/veiculos/bicicleta-eletrica/` em
 * 05/11 as 22:14:32 — e aquela URL esta fora do indice como 404 ate hoje. Ela
 * e uma das duas unicas paginas desta ilha com botao de compra, na consulta de
 * 673 mil buscas/mes. O tempo no chao foi decidido por quando alguem rodou um
 * comando, que e exatamente a frase que a 29.6 escreveu e que escrever de novo
 * nao conserta.
 *
 * AS CINCO TRAVAS, e a ilha que nao as tiver todas NAO tem a excecao:
 *
 *   1. Dispara so com as quatro grandezas da 29.7(3) na mesa ao mesmo tempo —
 *      bloco do WordPress ausente, `mod_rewrite` ligado, raiz e arquivo
 *      gravaveis, e PHP vivo (que e o que o proprio gancho rodando prova).
 *      Falta uma, nao dispara, e DIZ qual faltou.
 *   2. No maximo UMA tentativa por hora, contada em option e gravada ANTES de
 *      agir. Tentativa que so se registra no sucesso vira laco de reescrita da
 *      raiz na requisicao seguinte quando o `flush` morre no meio.
 *   3. Toda tentativa escreve UMA linha no log que o `/status` ja serve, com o
 *      antes e o depois em BYTES e em BLOCOS — nunca o conteudo do arquivo,
 *      porque o log do `/status` e publico e a rota de diagnostico pelo menos
 *      pede token (29.3).
 *   4. Com o bloco no lugar ela nao escreve nada e nao diz nada, nem no log.
 *      Porta que fala quando esta de pe enche a janela de 15 linhas, e janela
 *      cheia e item que rolou para fora dela sem ser conferido (20.4).
 *   5. Ela nao roda na rota que MEDE a porta. Curar no meio da propria medicao
 *      faria o retrato da 29.3 nunca mostrar a queda — e foi o `mtime` de uma
 *      porta caida que deu prova ao chamado na HostGator.
 *
 * O QUE ELA NAO E, e a 29.5 proibe o contrario: nao e o conserto da causa. A
 * causa continua sem nome, o chamado na HostGator continua aberto cobrindo as
 * duas raizes, e cada cura continua escrevendo uma linha na serie de
 * `dados/consertos.md`. Ela mantem a ilha NO AR entre a queda e a resposta do
 * fornecedor, e e isso que estava faltando.
 *
 * E ELA NAO ALCANCA `AllowOverride` DESLIGADO: nesse mundo o `flush` roda, o
 * arquivo e gravado e o Apache continua ignorando. O log diz isso com palavra
 * DIFERENTE da do sucesso, porque o conserto dos dois mundos nao e o mesmo e
 * portao que reprova pelo motivo errado e o caminho mais curto para alguem
 * passar a ignora-lo (20.5).
 *
 * A UNICA DIVERGENCIA DESTA ILHA EM RELACAO A IRMA, e ela e forcada por um
 * fato medido e nao por gosto: O SNIPPET DO SYNC DESTA ILHA NAO ESTA NO
 * REPOSITORIO (ele nasceu no site, pela mao do Raphael, passo 8 da secao 11).
 * Entao os nomes `rodametria_sync_estado()` e `rodametria_sync_log()` sao
 * HERDADOS das irmas e nao conferidos no chao — exatamente o que a secao 12
 * desta casca ja escreveu sobre o token, na divergencia (b). Na irma, cura que
 * nao consegue registrar NAO acontece; aqui, isso faria a excecao da 29.4
 * nascer INERTE nesta ilha por causa de um nome, e inercia silenciosa e o
 * oposto do que o despacho pediu. A saida e a mesma que a secao 12 usou para o
 * token: a cura escreve pela funcao do Sync quando ela existe e, quando nao
 * existe, escreve a MESMA linha, na MESMA forma, direto na option que o
 * `/status` serve — e `rodametria_casca_cura_fonte_do_log()` DIZ qual dos dois
 * caminhos esta vivo, num campo publico do `/casca`, para a leitura no ar nao
 * precisar supor. Cura que nao consegue registrar por caminho NENHUM continua
 * nao acontecendo.
 *
 * O portao sem rede e `ferramentas/teste-cura-da-porta.php`.
 * ------------------------------------------------------------------------- */

if ( ! defined( 'RODAMETRIA_CASCA_CURA_INTERVALO' ) ) {
	define( 'RODAMETRIA_CASCA_CURA_INTERVALO', 3600 );
}
if ( ! defined( 'RODAMETRIA_CASCA_CURA_OPTION' ) ) {
	define( 'RODAMETRIA_CASCA_CURA_OPTION', 'rodametria_casca_cura_ultima' );
}
if ( ! defined( 'RODAMETRIA_CASCA_SYNC_OPTION' ) ) {
	define( 'RODAMETRIA_CASCA_SYNC_OPTION', 'rodametria_sync_estado' );
}
/* 14-c. O CONTADOR DE QUEDAS (17/11/2026). A option e `no` de autoload: ela e
   lida pelo retrato publico e escrita SO em requisicao em que a porta ja esta
   no chao. O intervalo de episodio e o MESMO 3600 s da trava 2, e isso nao e
   coincidencia — esta escrito na funcao por que. */
if ( ! defined( 'RODAMETRIA_CASCA_PORTA_OPTION' ) ) {
	define( 'RODAMETRIA_CASCA_PORTA_OPTION', 'rodametria_casca_porta_quedas' );
}
if ( ! defined( 'RODAMETRIA_CASCA_PORTA_EPISODIO_S' ) ) {
	define( 'RODAMETRIA_CASCA_PORTA_EPISODIO_S', 3600 );
}

if ( ! function_exists( 'rodametria_casca_cura_caminho' ) ) {
/**
 * O caminho do `.htaccess` da raiz, SEM carregar nada de `wp-admin/includes`.
 *
 * O caminho canonico e o `get_home_path()` que o diagnostico da secao 12 usa, e
 * ele nao existe numa requisicao de visitante. Aqui vale o `ABSPATH`, e os dois
 * coincidem em instalacao na raiz do dominio — que e o caso desta ilha
 * (`home_url` e `site_url` sao o mesmo, medido na rota de diagnostico em
 * 03/11/2026). Em instalacao em subpasta eles divergem, e o efeito e so perder
 * o atalho: o pre-filtro devolve `null`, o gancho segue para o diagnostico
 * completo, e e o caminho de LA que a cura usa. Atalho que erra para o lado de
 * medir mais.
 */
function rodametria_casca_cura_caminho() {
	$raiz = function_exists( 'get_home_path' ) ? get_home_path() : ( defined( 'ABSPATH' ) ? ABSPATH : '' );
	if ( '' === (string) $raiz ) {
		return '';
	}

	return rtrim( (string) $raiz, '/\\' ) . DIRECTORY_SEPARATOR . '.htaccess';
}
}

if ( ! function_exists( 'rodametria_casca_cura_tem_bloco' ) ) {
/**
 * O bloco `# BEGIN WordPress` esta no arquivo? `true`, `false`, ou `null`.
 *
 * `null` e "nao sei" — arquivo ausente ou ilegivel — e nunca se le como "esta
 * de pe". E o MESMO regex do diagnostico da secao 12, de proposito: duas
 * leituras do mesmo fato com dois padroes diferentes e um jeito conhecido de os
 * dois lados discordarem no dia que importa.
 */
function rodametria_casca_cura_tem_bloco( $arquivo ) {
	if ( '' === (string) $arquivo ) {
		return null;
	}
	clearstatcache( true, $arquivo );
	if ( ! file_exists( $arquivo ) || ! is_readable( $arquivo ) ) {
		return null;
	}
	$texto = (string) @file_get_contents( $arquivo );

	return (bool) preg_match( '/^#\s*BEGIN\s+WordPress\s*$/mi', $texto );
}
}

if ( ! function_exists( 'rodametria_casca_cura_decidir' ) ) {
/**
 * A REGRA INTEIRA, como funcao PURA: o retrato entra, a decisao sai.
 *
 * Nada aqui toca arquivo, option, relogio ou rede — e e isso que permite medir
 * os mundos que nao se fabricam no disco deste conteiner. `raiz_gravavel:
 * false` nao se encena rodando como root (o `is_writable()` do PHP responde
 * `true` para diretorio 0444 quando quem pergunta e root), entao ele se mede
 * aqui, com retrato fabricado. E por isso esta funcao existe separada do
 * gancho.
 *
 * Devolve `motivo => null` quando nao ha NADA a dizer: porta de pe, ou hora nao
 * vencida. Motivo preenchido e linha no log.
 */
function rodametria_casca_cura_decidir( $retrato, $ultima, $agora, $intervalo ) {
	$nao = function ( $motivo ) {
		return array( 'curar' => false, 'motivo' => $motivo );
	};

	if ( ! is_array( $retrato ) || ! isset( $retrato['htaccess'] ) || ! is_array( $retrato['htaccess'] ) ) {
		return $nao( 'o retrato da porta nao veio; a cura nao age sobre medicao que nao existe' );
	}
	$h = $retrato['htaccess'];

	/* PORTA DE PE: o unico desfecho em que a cura nao tem nada a dizer, e e o
	   desfecho de quase toda requisicao desta ilha. E daqui que sai a promessa
	   "mil requisicoes nao tocam no arquivo e o log nao ganha linha" (trava 4). */
	if ( ! empty( $h['tem_wordpress'] ) ) {
		return $nao( null );
	}

	if ( empty( $h['existe'] ) || empty( $h['legivel'] ) ) {
		return $nao( 'o .htaccess da raiz nao existe ou nao e legivel, e a cura nao escreve arquivo que nao consegue ler' );
	}

	/* UMA POR HORA, e o relogio e checado ANTES dos motivos de recusa. Sem
	   isto, ilha com `mod_rewrite` desligado encheria as 40 linhas do log com a
	   mesma frase em um minuto — e a 20.4 ja mede item que saiu da janela como
	   item NAO conferido. */
	if ( (int) $ultima > 0 && ( (int) $agora - (int) $ultima ) < (int) $intervalo ) {
		return $nao( null );
	}

	if ( true !== $retrato['mod_rewrite'] ) {
		return $nao( 'mod_rewrite nao esta ligado (' . wp_json_encode( $retrato['mod_rewrite'] ) . '); reescrever o .htaccess nao poria a porta de pe' );
	}
	if ( empty( $retrato['raiz_gravavel'] ) ) {
		return $nao( 'a raiz do site nao e gravavel; o flush nao conseguiria escrever o .htaccess' );
	}
	if ( empty( $h['gravavel'] ) ) {
		return $nao( 'o .htaccess existe e nao e gravavel; o flush nao conseguiria reescreve-lo' );
	}
	if ( empty( $retrato['ferramentas_de_admin'] ) ) {
		return $nao( 'as funcoes de wp-admin/includes nao carregaram; sem elas o flush(true) vira flush(false) e nao encosta no arquivo' );
	}

	return array( 'curar' => true, 'motivo' => null );
}
}

if ( ! function_exists( 'rodametria_casca_cura_retrato_curto' ) ) {
/**
 * `1057 bytes [NFD EPC]` — o retrato que cabe numa linha de log.
 *
 * So bytes e NOMES de bloco. O conteudo do arquivo nao sai daqui pelo motivo da
 * 29.3, e aqui com mais forca: `.htaccess` de hospedeiro compartilhado carrega
 * regra de seguranca de terceiro, e o log do `/status` e PUBLICO — mais publico
 * que a rota de diagnostico, que pelo menos pede token.
 */
function rodametria_casca_cura_retrato_curto( $retrato ) {
	if ( ! is_array( $retrato ) || empty( $retrato['htaccess'] ) || ! is_array( $retrato['htaccess'] ) ) {
		return 'sem retrato';
	}
	$h      = $retrato['htaccess'];
	$blocos = isset( $h['blocos'] ) && is_array( $h['blocos'] ) ? $h['blocos'] : array();

	return (int) ( isset( $h['bytes'] ) ? $h['bytes'] : 0 ) . ' bytes [' . implode( ', ', $blocos ) . ']';
}
}

if ( ! function_exists( 'rodametria_casca_cura_fonte_do_log' ) ) {
/**
 * POR ONDE a linha da cura vai ser escrita — e e um campo publico do `/casca`.
 *
 * Existe pela mesma razao que `rodametria_casca_fonte_do_token()`: o Sync desta
 * ilha nao esta no repositorio, entao o nome da funcao e HERDADO e nao
 * conferido no chao. Este campo transforma "a cura nunca escreveu linha
 * nenhuma" em "a cura nao achou onde escrever, e o nome procurado foi este".
 *
 * `funcao:` e o caminho preferido — um escritor so, o do Sync, com a forma dele.
 * `option:` e o de reserva, que monta a MESMA linha na MESMA forma.
 * `null` e o unico mundo em que a cura NAO acontece por falta de registro.
 */
function rodametria_casca_cura_fonte_do_log() {
	if ( function_exists( 'rodametria_sync_estado' ) && function_exists( 'rodametria_sync_log' ) ) {
		return 'funcao:rodametria_sync_log';
	}
	if ( is_array( get_option( RODAMETRIA_CASCA_SYNC_OPTION ) ) ) {
		return 'option:' . RODAMETRIA_CASCA_SYNC_OPTION;
	}

	return null;
}
}

if ( ! function_exists( 'rodametria_casca_cura_espera_s' ) ) {
/**
 * QUANTOS SEGUNDOS FALTAM PARA A CURA PODER TENTAR DE NOVO (trava 2).
 *
 * Funcao PURA, para o portao poder fabricar o mundo que o disco nao encena:
 * `0` quer dizer "pode tentar agora", e qualquer numero acima de zero e a hora
 * ainda queimada. O teto e `<`, nao `<=`, igual ao do gancho — exatamente no
 * intervalo a hora JA venceu, e o MUNDO E-c do portao prende isso.
 */
function rodametria_casca_cura_espera_s( $ultima, $agora, $intervalo ) {
	$ultima    = (int) $ultima;
	$agora     = (int) $agora;
	$intervalo = (int) $intervalo;
	if ( $ultima <= 0 || $intervalo <= 0 ) {
		return 0;
	}
	$passado = $agora - $ultima;
	if ( $passado >= $intervalo || $passado < 0 ) {
		return 0;
	}

	return $intervalo - $passado;
}
}

/* =========================================================================
 * 14-c. O CONTADOR DE QUEDAS — A TRAVA DE UMA HORA ESCONDE APAGAMENTO, E A
 *       SERIE DO CHAMADO ESTAVA SENDO CONTADA PELO QUE A CURA CONSEGUIU DIZER
 *       (17/11/2026)
 *
 * O QUE ESTA SECAO CONSERTA, E NAO E A PORTA: E A CONTAGEM. A serie que o
 * chamado na HostGator leva — "quatro apagamentos em cinco dias" — e montada
 * lendo as linhas `cura da porta:` do log do `/status`. Essas linhas sao
 * escritas pela cura, e a cura tenta NO MAXIMO UMA VEZ POR HORA (trava 2 da
 * 29.4). Entao:
 *
 *   1. APAGAMENTO QUE CAI DENTRO DA HORA QUEIMADA NAO DEIXA RASTRO NENHUM. A
 *      cura ve o bloco ausente, respeita o relogio e sai CALADA — e a 29.4 quer
 *      que ela saia calada, porque motivo de recusa no log enche a janela e
 *      empurra item de desembarque para fora dela (20.4). O silencio esta certo
 *      no log e estava custando o NUMERO.
 *   2. E O LOG E UMA JANELA QUE ROLA. Ele e cortado em 40 linhas, e um
 *      desembarque de oito itens come oito delas. A serie de cinco dias desta
 *      ilha so existe hoje porque execucoes a copiaram a mao para
 *      `dados/consertos.md` antes de ela rolar para fora. Contador nao rola.
 *
 * ENTAO A FREQUENCIA QUE O CHAMADO USA E UM PISO, e ela estava sendo dita como
 * se fosse a conta. E a MESMA familia do defeito que esta ilha corrigiu quatro
 * horas atras, quando um intervalo de ~4 minutos foi escrito como se fosse uma
 * taxa: numero que parece medicao e mede menos do que diz (secao 8). Com a
 * diferenca de que ali o numero era grande demais e aqui e pequeno demais — e o
 * pequeno demais e o que o fornecedor usa para fechar o chamado.
 *
 * O QUE ELE CONTA, E A REGRA DO EPISODIO ESTA DITA EM UMA LINHA: uma QUEDA NOVA
 * e uma leitura do bloco ausente que vem depois de o bloco ter estado no lugar.
 * E "ter estado no lugar" se prova por dois caminhos, cada um pegando o que o
 * outro perde:
 *
 *   (a) A CURA CONFIRMOU A REPOSICAO desde a ultima leitura no chao. Esse e o
 *       caminho exato — e e o que mede o apagamento de 17/11 as ~10h19Z, quatro
 *       minutos depois da cura das 10:15.
 *   (b) PASSOU MAIS DE UMA HORA SEM NENHUMA LEITURA NO CHAO. Esse e o caminho
 *       que pega a porta levantada PELA MAO DO RAPHAEL no cPanel — que foi como
 *       ela levantou em 06/11 —, porque nessa reposicao a cura nao confirma
 *       nada e o caminho (a) perderia a queda seguinte.
 *
 * A HORA DO (b) E A MESMA DA TRAVA 2, DE PROPOSITO, e o argumento e este: numa
 * ilha com a cura carregada, uma hora inteira sem leitura no chao e uma hora em
 * que a cura tambem nao foi chamada, logo nada aconteceu naquela janela —
 * tratar a leitura seguinte como queda nova e a escolha que erra para o lado de
 * contar demais, e a 29.5 prefere isso a um chamado fechado por falta de numero.
 * O QUE ELA PODE ERRAR, dito aqui e nao escondido: uma queda unica e longa, com
 * uma hora inteira sem nenhuma requisicao chegando ao PHP no meio, sai contada
 * como DUAS. O campo diz `episodios_vistos` e a leitura publica explica a regra,
 * em vez de chamar isso de "numero de apagamentos".
 *
 * O QUE ELE CUSTA, e e por isso que ele cabe: ZERO em requisicao de porta de pe.
 * O gancho sai no passo 1 com uma leitura de arquivo e nenhuma option — e isso
 * continua valendo byte por byte, porque o contador e chamado DEPOIS daquele
 * `return`. A escrita acontece so na requisicao em que a porta JA esta no chao,
 * que e o mundo em que o site esta quebrado e uma linha de UPDATE e o menor dos
 * problemas. Nao ha coalescencia de proposito: contador amostrado seria contador
 * que diz menos do que viu, que e exatamente o defeito que esta secao conserta.
 *
 * AS FUNCOES SAO PURAS porque o mundo que elas medem — uma hora de relogio, uma
 * cura entre duas leituras — nao se encena no disco deste conteiner sem queimar
 * uma hora de verdade. E a licao do 14-b, repetida: o que nao se fabrica no
 * disco se fabrica no retrato.
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rodametria_casca_porta_estado_normal' ) ) {
/**
 * O estado do contador na forma canonica — funcao PURA e TOTAL.
 *
 * Qualquer coisa que venha da option (array meio preenchido de uma versao
 * anterior, `false` de option que nunca existiu, string de dado corrompido)
 * sai daqui com as sete chaves e com os tipos certos. Contador que explode em
 * cima de estado antigo e contador que some no dia do primeiro `deploy`.
 */
function rodametria_casca_porta_estado_normal( $bruto ) {
	$b = is_array( $bruto ) ? $bruto : array();
	$i = function ( $v ) {
		return ( is_int( $v ) || ( is_string( $v ) && ctype_digit( $v ) ) ) && (int) $v > 0 ? (int) $v : null;
	};

	return array(
		'episodios_vistos'  => isset( $b['episodios_vistos'] ) && (int) $b['episodios_vistos'] > 0 ? (int) $b['episodios_vistos'] : 0,
		'leituras_no_chao'  => isset( $b['leituras_no_chao'] ) && (int) $b['leituras_no_chao'] > 0 ? (int) $b['leituras_no_chao'] : 0,
		'leituras_nao_sei'  => isset( $b['leituras_nao_sei'] ) && (int) $b['leituras_nao_sei'] > 0 ? (int) $b['leituras_nao_sei'] : 0,
		/* 14-d (29/12/2026): a leitura que o RETRATO COMPLETO desmente. Nasce em 0
		   para a option que ja esta no banco, que e o que `total` quer dizer aqui. */
		'leituras_desmentidas' => isset( $b['leituras_desmentidas'] ) && (int) $b['leituras_desmentidas'] > 0 ? (int) $b['leituras_desmentidas'] : 0,
		'reposicoes'        => isset( $b['reposicoes'] ) && (int) $b['reposicoes'] > 0 ? (int) $b['reposicoes'] : 0,
		'primeira_no_chao'  => $i( isset( $b['primeira_no_chao'] ) ? $b['primeira_no_chao'] : null ),
		'inicio_episodio'   => $i( isset( $b['inicio_episodio'] ) ? $b['inicio_episodio'] : null ),
		'ultima_no_chao'    => $i( isset( $b['ultima_no_chao'] ) ? $b['ultima_no_chao'] : null ),
		'ultima_reposicao'  => $i( isset( $b['ultima_reposicao'] ) ? $b['ultima_reposicao'] : null ),
	);
}
}

if ( ! function_exists( 'rodametria_casca_porta_contar' ) ) {
/**
 * UMA LEITURA DA PORTA ENTRA, UM ESTADO NOVO SAI — funcao PURA.
 *
 * Devolve `array( 'estado' => <novo>, 'gravar' => bool, 'novo_episodio' => bool )`.
 * `gravar` e `false` no caso de longe mais comum, a porta de pe: ler nao e
 * escrever, e o contador nao pode cobrar uma linha de banco por visita.
 *
 * `null` (nao sei) NUNCA conta como queda. E a mesma regra do M6 do portao, pelo
 * mesmo motivo: arquivo ilegivel lido como porta caida manda abrir chamado por
 * um defeito que ninguem mediu. Ele tem contador PROPRIO, porque "nao consegui
 * ler a porta 300 vezes" tambem e um fato, e e um fato diferente.
 */
function rodametria_casca_porta_contar( $estado, $tem_bloco, $agora, $episodio_s, $retrato_desmente = false ) {
	$e          = rodametria_casca_porta_estado_normal( $estado );
	$agora      = (int) $agora;
	$episodio_s = (int) $episodio_s;

	if ( true === $tem_bloco ) {
		return array( 'estado' => $e, 'gravar' => false, 'novo_episodio' => false );
	}

	if ( null === $tem_bloco ) {
		$e['leituras_nao_sei'] = $e['leituras_nao_sei'] + 1;

		return array( 'estado' => $e, 'gravar' => true, 'novo_episodio' => false );
	}

	/* 14-d (29/12/2026) — O RETRATO COMPLETO DESMENTE O PRE-FILTRO, E ISSO E UM
	   FATO DIFERENTE DE UMA QUEDA.
	   MEDIDO NO AR: `episodios_vistos` foi de 20 para 21 as 19h06Z de 29/12/2026
	   com UMA leitura no chao, `reposicoes_da_cura` parado em 14, o bloco do
	   WordPress NO LUGAR e as 12 URLs em 200 — e o /status sem uma linha de cura
	   naquele minuto. O pre-filtro leu o arquivo (legivel, portanto `false` e
	   nao `null`) e nao achou o marcador; o `diagnostico_rotas()` da MESMA
	   requisicao, microssegundos depois, achou. Nesta hospedagem o `.htaccess` da
	   raiz e reescrito a cada requisicao (medido na clubedomosaico em 05/10/2026,
	   e o comentario do `mtime` no diagnostico registra isso), entao existe uma
	   janela em que o arquivo esta no meio da reescrita e o marcador ainda nao
	   voltou. Leitura rasgada, e o visitante nunca a viu.
	   POR QUE CONTADOR PROPRIO E NAO QUEDA: e o argumento do `leituras_nao_sei`
	   quatro ramos acima, com as mesmas palavras — "tambem e um fato, e e um fato
	   diferente". Somada em `leituras_no_chao` ela faz o chamado na HostGator
	   carregar um apagamento que nao houve; e abrindo episodio ela deixa a serie
	   com um episodio que nenhuma cura fecha, `reposto_depois: false` para sempre.
	   O que ela NAO faz: nao toca `ultima_no_chao` nem `primeira_no_chao`, porque
	   nao houve chao; e nao fecha episodio aberto, porque desmentir o pre-filtro
	   nao e prova de que uma queda de verdade terminou. */
	if ( $retrato_desmente ) {
		$e['leituras_desmentidas'] = $e['leituras_desmentidas'] + 1;

		return array( 'estado' => $e, 'gravar' => true, 'novo_episodio' => false );
	}

	/* Daqui para baixo o bloco esta AUSENTE, e so aqui se escreve. */
	$ultima = $e['ultima_no_chao'];
	$repos  = $e['ultima_reposicao'];

	/* OS DOIS CAMINHOS DA REGRA DO EPISODIO, e o `>=` do primeiro nao e
	   descuido: a cura dispara na MESMA requisicao em que a leitura no chao
	   acontece, entao a reposicao e a leitura carimbam o mesmo segundo. Com `>`
	   o apagamento seguinte nao seria visto — e e justamente ele o que esta
	   secao existe para contar. */
	$novo = ( null === $ultima )
		|| ( null !== $repos && $repos >= $ultima )
		|| ( $episodio_s > 0 && ( $agora - $ultima ) >= $episodio_s )
		/* Relogio andando para tras nao pode fundir dois episodios num so, pela
		   mesma razao que ele nao pode TRANCAR a cura (14-b). */
		|| ( $agora < $ultima );

	if ( $novo ) {
		$e['episodios_vistos'] = $e['episodios_vistos'] + 1;
		$e['inicio_episodio']  = $agora;
	}
	if ( null === $e['primeira_no_chao'] ) {
		$e['primeira_no_chao'] = $agora;
	}
	$e['leituras_no_chao'] = $e['leituras_no_chao'] + 1;
	$e['ultima_no_chao']   = $agora;

	return array( 'estado' => $e, 'gravar' => true, 'novo_episodio' => $novo );
}
}

if ( ! function_exists( 'rodametria_casca_porta_marcar_reposicao' ) ) {
/**
 * A CURA REPOS O BLOCO E A RELEITURA O ACHOU — funcao PURA.
 *
 * So e chamada no ramo em que `reparado` e verdadeiro. O ramo do FRACASSO (o
 * `flush` rodou e o bloco nao voltou) NAO passa por aqui de proposito: ali o
 * bloco segue fora, o episodio segue aberto, e marcar reposicao faria a leitura
 * seguinte contar uma queda nova em cima de uma queda que nunca terminou.
 */
function rodametria_casca_porta_marcar_reposicao( $estado, $agora ) {
	$e                     = rodametria_casca_porta_estado_normal( $estado );
	$e['reposicoes']       = $e['reposicoes'] + 1;
	$e['ultima_reposicao'] = (int) $agora;

	return $e;
}
}

if ( ! function_exists( 'rodametria_casca_porta_quedas_publico' ) ) {
/**
 * O QUE DO CONTADOR SAI SEM TOKEN — funcao PURA.
 *
 * Sai contagem e sai HORA (em minuto UTC), e nada mais. Nao sai tamanho, nao
 * sai nome de bloco, nao sai uma linha do arquivo: a 29.3 reserva isso para a
 * rota que pede token, e `.htaccess` de hospedeiro compartilhado carrega regra
 * de terceiro. Hora de queda da PROPRIA ilha nao e segredo do servidor — o log
 * do `/status`, que e publico, ja carimba o minuto de cada cura desde 12/11.
 *
 * `duracao_minima_s` e a palavra `minima` em vez de `duracao` porque e o que o
 * numero e: a distancia entre a primeira e a ultima leitura NO CHAO daquele
 * episodio. A queda comecou antes da primeira leitura e pode ter terminado
 * depois da ultima; o que esta medido e o miolo. Foi exatamente esta distincao
 * que a execucao das 11h17Z de hoje teve de escrever a mao sobre os 27 min 20 s
 * da segunda serie — "o limite inferior e 27min20s e nao ha limite superior
 * medido".
 */
function rodametria_casca_porta_quedas_publico( $estado, $agora ) {
	$e     = rodametria_casca_porta_estado_normal( $estado );
	$agora = (int) $agora;
	$min   = function ( $ts ) {
		return null === $ts ? null : gmdate( 'Y-m-d H:i', (int) $ts ) . 'Z';
	};

	$ep = null;
	if ( null !== $e['inicio_episodio'] && null !== $e['ultima_no_chao'] ) {
		$dur = $e['ultima_no_chao'] - $e['inicio_episodio'];
		$ep  = array(
			'comecou'          => $min( $e['inicio_episodio'] ),
			'ultima_no_chao'   => $min( $e['ultima_no_chao'] ),
			'duracao_minima_s' => $dur > 0 ? $dur : 0,
			'reposto_depois'   => null !== $e['ultima_reposicao'] && $e['ultima_reposicao'] >= $e['ultima_no_chao'],
		);
	}

	return array(
		/* O nome e `vistos` e nao `apagamentos` porque a regra tem duas pontas e
		   uma delas pode contar demais. A `leitura` abaixo diz a regra inteira. */
		'episodios_vistos'   => $e['episodios_vistos'],
		'leituras_no_chao'   => $e['leituras_no_chao'],
		'leituras_nao_sei'   => $e['leituras_nao_sei'],
		/* 14-d: leitura do pre-filtro que o retrato completo da MESMA requisicao
		   desmentiu. NAO e queda e NAO entra em `leituras_no_chao`. */
		'leituras_desmentidas' => $e['leituras_desmentidas'],
		'reposicoes_da_cura' => $e['reposicoes'],
		'primeira_no_chao'   => $min( $e['primeira_no_chao'] ),
		'episodio'           => $ep,
		'leitura'            => 0 === $e['episodios_vistos']
			? 'o contador nasceu e nunca viu esta porta no chao. Zero aqui NAO quer dizer que ela nunca caiu: ele conta desde que a secao 14-c entrou no ar, e as quedas anteriores estao em dados/consertos.md'
			: 'queda nova e leitura no chao depois de o bloco ter estado no lugar — provado pela cura ter confirmado a reposicao, ou por mais de '
				. (int) RODAMETRIA_CASCA_PORTA_EPISODIO_S . ' s sem nenhuma leitura no chao. Este numero nao rola com a janela de 40 linhas do log, e conta tambem o apagamento que cai dentro da hora queimada da trava 2 — que no log nao deixa rastro nenhum',
	);
}
}

if ( ! function_exists( 'rodametria_casca_porta_estado' ) ) {
/**
 * A leitura da option, ja normalizada. A unica funcao desta secao que toca no
 * banco para LER, e ela e chamada no retrato publico e na requisicao em que a
 * porta ja esta no chao — nunca no caminho barato do gancho.
 */
function rodametria_casca_porta_estado() {
	return rodametria_casca_porta_estado_normal( get_option( RODAMETRIA_CASCA_PORTA_OPTION, array() ) );
}
}

if ( ! function_exists( 'rodametria_casca_porta_observar' ) ) {
/**
 * O lado impuro, e ele e tres linhas: le, conta, grava se houve o que gravar.
 * Devolve o estado novo, para quem chamou nao precisar reler.
 */
function rodametria_casca_porta_observar( $tem_bloco, $agora = null, $retrato_desmente = false ) {
	$agora = null === $agora ? time() : (int) $agora;
	$r     = rodametria_casca_porta_contar( rodametria_casca_porta_estado(), $tem_bloco, $agora, RODAMETRIA_CASCA_PORTA_EPISODIO_S, $retrato_desmente );
	if ( ! empty( $r['gravar'] ) ) {
		update_option( RODAMETRIA_CASCA_PORTA_OPTION, $r['estado'], 'no' );
	}

	return $r['estado'];
}
}

if ( ! function_exists( 'rodametria_casca_porta_retrato_publico' ) ) {
/**
 * 14-b. O RETRATO MINIMO DA PORTA, SEM TOKEN — E ELE NASCEU DE UMA QUEDA EM QUE
 *       TODO INSTRUMENTO PUBLICO DESTA ILHA DIZIA O QUE DIRIA COM A PORTA DE PE.
 *
 * MEDIDO EM 17/11/2026 ENTRE 10h19Z E 10h2xZ, com a ilha em foco total no chao:
 * 10 das 11 URLs e as tres portas da 29.2 em 404 na pagina do hospedeiro, a home
 * em 200, e a linha `cura da porta: bloco WordPress reposto — 1057 bytes
 * [NFD EPC] -> 1580 bytes [NFD EPC, WordPress]` escrita as 10:15 — a cura
 * dizendo que repos o bloco, e o Apache em 404 quatro minutos depois.
 *
 * DOIS MUNDOS cabem naquele retrato, e o CONSERTO DOS DOIS NAO E O MESMO:
 *   (a) o bloco esta no arquivo e o Apache o ignora  => `AllowOverride` do lado
 *       do hospedeiro, e pela 29.4 isso e CHAMADO e nao codigo desta ilha;
 *   (b) o bloco foi apagado DE NOVO depois das 10:15 => o apagamento passou a
 *       ser mais frequente que a trava de uma tentativa por hora, e a ilha fica
 *       no chao ate a hora vencer.
 *
 * E NAO HAVIA COMO SEPARAR OS DOIS DESTA NUVEM. O `/status` nao ganha linha no
 * mundo (b) de proposito — o MUNDO E do portao cobra que a hora nao vencida
 * recuse CALADA, e a razao esta certa: motivo de recusa no log enche as 40
 * linhas e empurra item para fora da janela da 20.4. Mas o lugar onde aquele
 * silencio e correto e o LOG, nao o unico instrumento que esta nuvem consegue
 * abrir: o retrato da 29.3, que responde a pergunta, exige o token do Sync, que
 * nesta ilha nao esta no repositorio. Resultado: no mundo (b) `/casca`
 * respondia `tem_cura_da_porta: true` e `/status` nao tinha linha nova — byte
 * por byte o que os dois respondem com a porta DE PE. A ausencia era o sinal
 * (20.7) e nao havia onde le-la.
 *
 * O QUE ISTO PUBLICA, E O QUE NAO PUBLICA DE PROPOSITO. Publica UM booleano
 * sobre o bloco do WordPress — que e config desta ilha — e um relogio sobre a
 * option desta ilha. NAO publica bytes, NAO publica os nomes dos outros blocos
 * e NAO publica uma linha do arquivo: a 29.3 manda o conteudo nunca sair, e
 * `.htaccess` de hospedeiro compartilhado carrega regra de seguranca de
 * terceiro. O retrato com nome de bloco e tamanho continua atras do token, onde
 * sempre esteve; aqui vai o MINIMO que separa (a) de (b), e nada mais.
 */
function rodametria_casca_porta_retrato_publico( $tem_bloco, $espera_s, $quedas = null ) {
	return array(
		/* `true`, `false` ou `null` — e `null` e "nao sei" (arquivo ausente ou
		   ilegivel), que nunca se le como "esta de pe". */
		'tem_bloco_wordpress' => ( null === $tem_bloco ) ? null : (bool) $tem_bloco,
		/* 0 = a cura pode tentar na proxima requisicao. */
		'cura_liberada_em_s'  => (int) $espera_s,
		/* A LEITURA JA FEITA, para ninguem precisar refaze-la de cabeca na
		   pressa de uma queda. As quatro frases sao as unicas quatro possiveis. */
		'leitura'             => ( true === $tem_bloco )
			? 'bloco no lugar: se as tres portas da 29.2 estiverem em 404 agora, o Apache esta ignorando o arquivo — AllowOverride do hospedeiro, e pela 29.4 isso e chamado e nao codigo desta ilha'
			: ( ( null === $tem_bloco )
				? 'nao sei: o arquivo da porta esta ausente ou ilegivel daqui, e isso nunca se le como porta de pe'
				: ( ( (int) $espera_s > 0 )
					? 'bloco AUSENTE e a hora da trava 2 ainda queimada: a cura nao vai tentar por mais ' . (int) $espera_s . ' s, e a ilha fica no chao ate la'
					: 'bloco AUSENTE e a cura LIBERADA: a proxima requisicao a esta raiz deve repor o bloco e escrever a linha no /status' ) ),
		/* 14-c. A CONTAGEM, E ELA RESPONDE A OUTRA PERGUNTA. Os tres campos
		   acima dizem como a porta esta AGORA; este diz quantas vezes ela
		   caiu — inclusive as quedas que caem dentro da hora queimada da
		   trava 2 e que no log nao deixam rastro nenhum. `null` aqui quer
		   dizer que a 14-c nao esta carregada, nunca que a porta nunca caiu:
		   a ausencia e o sinal (20.7), e e por isso que ela e `null` e nao um
		   zero que soaria conferido. */
		'quedas'              => ( null === $quedas ) ? null : $quedas,
	);
}
}

if ( ! function_exists( 'rodametria_casca_cura_registrar' ) ) {
/**
 * Escreve a linha NO LOG QUE O `/status` JA SERVE — nunca num log novo.
 *
 * A trava 3 do contrato e literal: "uma linha no log que o `/status` ja serve".
 * Quem olha esta ilha olha aquele endpoint, e log paralelo e log que ninguem
 * abre. O estado e relido no instante da escrita, para a linha nao ser montada
 * sobre uma copia velha.
 *
 * A forma da linha — data de minuto na frente, empilhada por cima, lista
 * cortada em 40 — e a do Sync das irmas, byte por byte. O caminho de reserva
 * nao inventa formato: formato novo no mesmo log seria o mesmo fato dito de
 * duas maneiras, que e a divida que esta fabrica mais paga.
 *
 * Devolve `false` quando nao ha caminho nenhum. Isso aqui e o cinto de
 * seguranca, nao a trava: o gancho ja perguntou pela fonte ANTES de tocar em
 * qualquer coisa (passo 2) e devolveu sem agir, entao este `false` so se alcanca
 * se a fonte desaparecer entre os dois instantes.
 */
function rodametria_casca_cura_registrar( $msg ) {
	$fonte = rodametria_casca_cura_fonte_do_log();
	if ( null === $fonte ) {
		return false;
	}

	if ( 0 === strpos( $fonte, 'funcao:' ) ) {
		$estado = rodametria_sync_estado();
		rodametria_sync_log( $estado, (string) $msg );
		update_option( RODAMETRIA_CASCA_SYNC_OPTION, $estado, 'no' );

		return true;
	}

	$estado = get_option( RODAMETRIA_CASCA_SYNC_OPTION );
	if ( ! is_array( $estado ) ) {
		return false;
	}
	if ( ! isset( $estado['log'] ) || ! is_array( $estado['log'] ) ) {
		$estado['log'] = array();
	}
	array_unshift( $estado['log'], current_time( 'Y-m-d H:i' ) . ' ' . (string) $msg );
	$estado['log'] = array_slice( $estado['log'], 0, 40 );
	update_option( RODAMETRIA_CASCA_SYNC_OPTION, $estado, 'no' );

	return true;
}
}

if ( ! function_exists( 'rodametria_casca_cura_e_a_rota_que_mede' ) ) {
/**
 * A requisicao atual e a rota de diagnostico da 29.3?
 *
 * Se for, a cura se cala (trava 5): o retrato que a Sentinela le tem de mostrar
 * a porta como ela esta, inclusive caida. Foi o `mtime` de uma porta caida que
 * deu prova ao chamado na HostGator.
 *
 * SO A FORMA `?rest_route=` E CONFERIDA, E ISSO BASTA — nao por economia, por
 * argumento: a unica requisicao em que esta cura poderia atropelar a medicao e
 * a que acontece com a porta JA no chao, e com a porta no chao o caminho bonito
 * `/wp-json/...` morre ANTES do PHP (29.1 e 29.7), entao ele nao chega aqui
 * para ser conferido. Com a porta de pe a cura sai no primeiro passo do gancho
 * sem tocar em nada, e o que ela faria na rota e nada de qualquer forma.
 *
 * E LER A SUPERGLOBAL DE SERVIDOR AQUI ESTA PROIBIDO, por uma razao que nao e
 * de estilo: o ModSecurity deste hospedeiro recusa, EM SILENCIO, a gravacao de
 * snippet cujo corpo a contenha — e o corpo inclui COMENTARIO, entao o nome
 * dela nao se escreve nem aqui. Medido na clubedomosaico em 12/11/2026, na
 * primeira versao da cura dela. O caminho bonito seria justamente o que
 * exigiria aquela leitura, e e ele que o paragrafo acima dispensa.
 *
 * `$_GET` direto, e nao `filter_input( INPUT_GET, ... )`, pelo mesmo motivo das
 * irmas: `filter_input` nao ve o que a bancada escreve em `$_GET`, e afirmacao
 * que a bancada nao consegue produzir e afirmacao que nao existe.
 */
function rodametria_casca_cura_e_a_rota_que_mede() {
	$rota = isset( $_GET['rest_route'] ) ? (string) $_GET['rest_route'] : '';

	return '' !== $rota && false !== stripos( $rota, '/rodametria/v1/rotas' );
}
}

if ( ! function_exists( 'rodametria_casca_cura_da_porta' ) ) {
/**
 * O gancho. Devolve a linha que escreveu, ou `''` quando ficou calado.
 *
 * A ORDEM DOS PASSOS E A CONTA DO CUSTO, e ela importa: o caso de QUASE TODA
 * requisicao e "porta de pe", e ele sai no primeiro passo com UMA leitura de
 * arquivo de ~1,5 kB — sem option, sem `require` de `wp-admin/includes`, sem
 * escrita. O caro so roda no mundo em que a porta JA esta no chao.
 */
function rodametria_casca_cura_da_porta() {
	if ( rodametria_casca_cura_e_a_rota_que_mede() ) {
		return '';
	}

	/* PASSO 1, o barato: o bloco esta la? `true` encerra aqui. `null` (arquivo
	   ausente, ilegivel, ou raiz em subpasta) NAO encerra — segue para o
	   diagnostico completo, que sabe achar o caminho de verdade. */
	$tem_bloco = rodametria_casca_cura_tem_bloco( rodametria_casca_cura_caminho() );
	if ( true === $tem_bloco ) {
		return '';
	}

	$agora = time();

	/* PASSO 1-a (14-d, 29/12/2026): O RETRATO COMPLETO, E ELE VEM ANTES DA CONTA
	   PORQUE E ELE QUEM SABE SE HOUVE QUEDA.
	   Ele ja era lido nesta mesma requisicao, nove linhas abaixo, para alimentar
	   a decisao; subi-lo nao acrescenta uma leitura, so poe a medicao antes de
	   quem depende dela. E NAO ENCARECE A PORTA DE PE: este ponto so e alcancado
	   depois de o passo 1 ter dito que o bloco NAO esta no lugar, exatamente como
	   o passo 1-b abaixo. */
	$antes     = rodametria_casca_diagnostico_rotas();
	$desmentido = ( false === $tem_bloco )
		&& isset( $antes['htaccess'] ) && is_array( $antes['htaccess'] )
		&& ! empty( $antes['htaccess']['tem_wordpress'] );

	/* PASSO 1-b (14-c, 17/11/2026): A LEITURA E CONTADA AQUI, E AQUI E ANTES DA
	   TRAVA DE PROPOSITO — e esta ordem e a secao inteira.
	   Abaixo desta linha vem o relogio da trava 2, e ele faz a cura sair CALADA
	   quando a hora esta queimada. Esse silencio esta certo (a 29.4 o quer, e o
	   MUNDO E do portao o cobra), e ele custava o NUMERO: apagamento que cai
	   dentro da hora queimada nao escrevia linha no log e portanto nao existia
	   para o chamado na HostGator. Contar ANTES de perguntar a hora e o que
	   torna essa queda visivel sem encher a janela de 40 linhas da 20.4.
	   E ELE NAO ENCARECE A PORTA DE PE: este ponto so e alcancado quando o
	   passo 1 ja disse que o bloco NAO esta no lugar. */
	if ( function_exists( 'rodametria_casca_porta_observar' ) ) {
		rodametria_casca_porta_observar( $tem_bloco, $agora, $desmentido );
	}

	/* 14-d: A LEITURA RASGADA SAI AQUI, E SAI ANTES DO RELOGIO — E ESSA ORDEM E O
	   CONSERTO INTEIRO.
	   O QUE ACONTECIA ATE 29/12/2026: este ponto seguia em frente, `update_option`
	   mais abaixo QUEIMAVA A HORA da trava 2, e o `cura_decidir` logo depois
	   devolvia `curar: false, motivo: null` justamente porque o retrato dizia
	   `tem_wordpress: true` — entao a cura saia CALADA com a hora gasta. Custo
	   medido: uma queda de VERDADE nos 60 minutos seguintes encontraria a cura
	   amordacada, e a 20.4 ja mede essa janela como indefinida em ilha sem token.
	   Nada foi tentado nesta requisicao, entao nao ha tentativa a proteger: o
	   relogio da trava 2 existe para que um `flush` que morra no meio nao seja
	   repetido a cada visita, e aqui nao ha `flush` nenhum.
	   O SILENCIO NO LOG CONTINUA CERTO E AGORA TEM DONO: quem registra este fato e
	   o contador (`leituras_desmentidas` em `/casca`, sem token), nunca a janela de
	   40 linhas da 20.4 — que e o argumento da 14-c com o mesmo sinal. */
	if ( $desmentido ) {
		return '';
	}

	$ultima = (int) get_option( RODAMETRIA_CASCA_CURA_OPTION, 0 );
	if ( $ultima > 0 && ( $agora - $ultima ) < RODAMETRIA_CASCA_CURA_INTERVALO ) {
		return '';
	}

	/* PASSO 2: HA ONDE ESCREVER A LINHA? Se nao houver, a cura NAO acontece, e
	   o arquivo nao e tocado. A trava 3 da excecao da 29.4 nao e um enfeite do
	   sucesso: "toda tentativa escreve UMA linha no log", e a ilha que nao tem
	   as cinco travas nao tem a excecao. Cura sem linha e exatamente a porta
	   que se conserta CALADA que a 29.4 recusou — a palavra que carrega aquele
	   argumento inteiro.
	   E ESTA CHECAGEM VEM ANTES DE QUALQUER ESCRITA, de proposito: na primeira
	   implementacao (clubedomosaico, secao 6-b) ela mora DEPOIS do reparo, e o
	   comentario de la promete que "a cura NAO acontece" quando nao ha log —
	   mas o `reparar_rotas()` ja rodou quando o registro falha. O codigo cura e
	   a prosa diz que nao, que e a familia do comentario que declara mecanismo
	   da 32.5-d. Esta ilha nao pode editar aquela (secao 3), entao virou
	   despacho em `dados/despachos.md`.
	   A RECUSA NAO E CALADA, e e isso que a faz medivel em vez de silenciosa:
	   `/casca` serve `fonte_do_log_da_cura: null` no mesmo instante, sem token,
	   e a ausencia e o sinal (20.7). */
	if ( null === rodametria_casca_cura_fonte_do_log() ) {
		return 'cura da porta NAO disparou: nao ha onde escrever a linha da tentativa '
			. '(nem a funcao de log do Sync nem a option ' . RODAMETRIA_CASCA_SYNC_OPTION
			. '), e cura que nao conta e o que a 29.4 recusou';
	}

	/* O retrato foi lido no PASSO 1-a, na mesma requisicao: ler de novo seriam
	   duas medicoes do mesmo fato, e a 20.7 ja diz como elas acabam. */
	$decisao = rodametria_casca_cura_decidir( $antes, $ultima, $agora, RODAMETRIA_CASCA_CURA_INTERVALO );

	/* A TENTATIVA E GRAVADA ANTES DE AGIR (trava 2). Se o `flush` morrer no
	   meio — e ele escreve na porta de entrada do site —, a requisicao seguinte
	   encontra a hora ja queimada e nao tenta de novo. Marcar depois seria um
	   laco de reescrita da raiz a cada visita, que e a coisa exata que a 29.4
	   recusou. */
	update_option( RODAMETRIA_CASCA_CURA_OPTION, $agora, 'no' );

	if ( empty( $decisao['curar'] ) ) {
		if ( null === $decisao['motivo'] ) {
			return '';
		}
		$linha = 'cura da porta NAO disparou: ' . $decisao['motivo'] . ' — ' . rodametria_casca_cura_retrato_curto( $antes );
		rodametria_casca_cura_registrar( $linha );

		return $linha;
	}

	$r      = rodametria_casca_reparar_rotas();
	$depois = isset( $r['depois'] ) ? $r['depois'] : $antes;

	if ( ! empty( $r['reparado'] ) ) {
		$linha = 'cura da porta: bloco WordPress reposto — '
			. rodametria_casca_cura_retrato_curto( $antes ) . ' -> ' . rodametria_casca_cura_retrato_curto( $depois );
		/* 14-c: SO O RAMO DO SUCESSO FECHA O EPISODIO. No ramo de baixo o
		   `flush` rodou e a releitura NAO achou o bloco — ali o episodio segue
		   aberto, e marcar reposicao faria a leitura seguinte contar uma queda
		   nova em cima de uma queda que nunca terminou. E a mesma razao por que
		   as duas palavras do log sao diferentes: o conserto dos dois mundos
		   nao e o mesmo (20.5). */
		if ( function_exists( 'rodametria_casca_porta_marcar_reposicao' ) ) {
			update_option( RODAMETRIA_CASCA_PORTA_OPTION,
				rodametria_casca_porta_marcar_reposicao( rodametria_casca_porta_estado(), $agora ), 'no' );
		}
	} else {
		$linha = 'cura da porta FALHOU: o flush rodou e o bloco WordPress NAO voltou — '
			. rodametria_casca_cura_retrato_curto( $antes ) . ' -> ' . rodametria_casca_cura_retrato_curto( $depois )
			. ( empty( $r['motivo'] ) ? '. AllowOverride desligado do lado do hospedeiro? Pela 29.4 isto e chamado, nao codigo desta ilha' : '. ' . $r['motivo'] );
	}
	rodametria_casca_cura_registrar( $linha );

	return $linha;
}
}

/* O gancho e `wp_loaded`, e nao `init`: ele roda DEPOIS de todo snippet ter
   carregado, entao a funcao de log do Sync existe e a linha tem onde cair. E
   roda em requisicao REST tambem, de proposito — quando a porta cai, o caminho
   bonito morre ANTES do PHP, e o que continua chegando aqui e a home e a query
   na raiz (29.1). Curar so no caminho bonito seria curar pela porta que esta no
   chao. */
add_action( 'wp_loaded', 'rodametria_casca_cura_da_porta', 99 );
/* rodametria:fim-da-fatia nenhuma */
