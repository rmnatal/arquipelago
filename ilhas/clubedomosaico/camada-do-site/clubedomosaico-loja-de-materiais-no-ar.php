<?php
/**
 * Clube do Mosaico Loja de Materiais
 * Versão: 1.4.3 (20/11/2026) — preparo para o snippet Atualizador de Ofertas: (a) a oferta marcada
 * como fora do ar (campo "fora") deixa de aparecer; (b) o produto que ficar sem nenhuma oferta
 * continua com a página no ar, com o aviso "sem oferta conferida no momento", em vez de página em
 * branco, e sai das grades até voltar a ter oferta.
 * Versão: 1.4.2 (20/11/2026) — (a) o redirecionamento de endereço aposentado aceita a home como
 * destino (valor "@inicio" na tabela), para os endereços /home do site antigo; (b) as categorias
 * Pastilhas e Pastilha de vidro ganham, abaixo da grade, uma linha que aponta uma para a outra
 * dizendo o que cada uma tem (kits por contagem x vidro por cor), para o Google e o visitante
 * não confundirem as duas.
 * Versão: 1.4.1 (19/11/2026) — celular: (a) a barra de categorias estourava a largura da tela e
 * a página inteira rolava para o lado (o <nav> não tinha limite); agora ela rola só dentro dela;
 * (b) grades de produto e de categoria em 2 colunas no celular, em vez de 1 cartão por linha.
 * Versão: 1.4.0 (19/11/2026) — (a) duas categorias novas na vitrine e na barra: Cola (produtos
 * filhos da página da ferramenta de cola) e Acabamento (verniz e seladora); nessas duas páginas,
 * que já têm conteúdo próprio no topo, a grade de produtos entra no FIM do conteúdo; (b) dado
 * estruturado Product com AggregateOffer na página de produto, só quando o preço foi visto há
 * 30 dias ou menos (preço velho não vai para o Google).
 * Versão: 1.3.0 (19/11/2026) — a loja ganha frente: (a) barra de categorias com busca de produto
 * logo abaixo do cabeçalho, em todas as páginas; (b) home nova ([cdm_home] passa a ser desenhado
 * aqui: categorias, produtos em destaque, calculadoras, peças do ateliê, técnicas); (c) página
 * /materiais/ nova ([cdm_materiais] passa a ser desenhado aqui, sem os cartões "Em breve");
 * (d) título e descrição da home falam de material para mosaico; (e) rota pública
 * clubedomosaico/v1/loja-indice, que alimenta a busca. A Casca não foi alterada: os dois
 * shortcodes são re-registrados no init e o resto entra pelos filtros dela.
 * Versão: 1.2.0 (19/11/2026) — (a) redirecionamento 301 de endereço aposentado: tabela na option
 * cdml_redirecionamentos (caminho antigo => caminho novo), consultada só quando a página daria 404,
 * gravada pela rota REST clubedomosaico/v1/loja-redirecionamentos (só administrador); (b) o cache
 * de página é limpo quando uma página de produto é salva, para a grade da categoria não ficar velha.
 * Versão: 1.1.0 (19/11/2026) — a oferta ganhou a linha de nota (quantidade do pacote e preço
 * por unidade, quando o mesmo produto é vendido em mais de um tamanho) e o <title> da página de
 * produto deixa de levar o nome do site quando passaria de 60 caracteres.
 * Versão: 1.0.0 (19/11/2026) — nasce a loja de materiais: cada produto ganha página própria
 * (página filha da categoria, ex.: /materiais/torques-para-mosaico/<produto>/), com ofertas
 * comparadas, ficha técnica, perguntas, produtos do mesmo grupo e links do cluster. A página
 * da categoria passa a mostrar a grade dos produtos dela. Feito direto no WordPress por
 * decisão do Raphael (ilha fora da fábrica; o Sync está desligado desde a 1.2.0 dele).
 *
 * Como funciona: o produto é uma PÁGINA comum, filha da página da categoria, com o conteúdo
 * [cdm_item] e os dados no campo cdm_item_json (JSON). Este snippet desenha tudo a partir
 * desse campo. Não mexe em nenhum outro snippet: conversa com a Casca só pelos filtros que
 * ela já oferece (cdm_caminho_atual, cdm_arvore, cdm_descricao).
 *
 * Regras: sem "<?php" no topo; texto em UTF-8; link de loja sempre com rel="sponsored".
 */

if ( ! defined( 'ABSPATH' ) ) {
	return;
}

if ( ! defined( 'CDML_VERSAO' ) ) {
	define( 'CDML_VERSAO', '1.4.3' );
}
if ( ! defined( 'CDML_META' ) ) {
	define( 'CDML_META', 'cdm_item_json' );
}

/* ---------- dados ---------- */

add_action( 'init', function () {
	register_post_meta( 'page', CDML_META, array(
		'type'          => 'string',
		'single'        => true,
		'show_in_rest'  => true,
		'auth_callback' => function () {
			return current_user_can( 'edit_pages' );
		},
	) );
} );

if ( ! function_exists( 'cdml_item' ) ) {
	function cdml_item( $post_id ) {
		static $cache = array();
		$post_id = (int) $post_id;
		if ( $post_id <= 0 ) {
			return null;
		}
		if ( array_key_exists( $post_id, $cache ) ) {
			return $cache[ $post_id ];
		}
		$bruto = get_post_meta( $post_id, CDML_META, true );
		$item  = null;
		if ( is_string( $bruto ) && '' !== $bruto ) {
			$d = json_decode( $bruto, true );
			if ( is_array( $d ) && ! empty( $d['ofertas'] ) && is_array( $d['ofertas'] ) ) {
				$item = $d;
			}
		}
		$cache[ $post_id ] = $item;
		return $item;
	}
}

if ( ! function_exists( 'cdml_todos' ) ) {
	/* Todas as páginas de produto publicadas: lista de WP_Post. */
	function cdml_todos() {
		static $lista = null;
		if ( null !== $lista ) {
			return $lista;
		}
		$lista = get_posts( array(
			'post_type'        => 'page',
			'post_status'      => 'publish',
			'numberposts'      => 1000,
			'meta_key'         => CDML_META,
			'orderby'          => 'menu_order title',
			'order'            => 'ASC',
			'suppress_filters' => true,
		) );
		if ( ! is_array( $lista ) ) {
			$lista = array();
		}
		return $lista;
	}
}

if ( ! function_exists( 'cdml_da_categoria' ) ) {
	function cdml_da_categoria( $mae_id ) {
		$saida = array();
		foreach ( cdml_todos() as $p ) {
			if ( (int) $p->post_parent === (int) $mae_id && cdml_item( $p->ID ) ) {
				$saida[] = $p;
			}
		}
		return $saida;
	}
}

if ( ! function_exists( 'cdml_ofertas' ) ) {
	/* Ofertas válidas do item, da mais barata para a mais cara. */
	function cdml_ofertas( $item ) {
		$ofertas = array();
		foreach ( (array) $item['ofertas'] as $o ) {
			if ( ! is_array( $o ) || empty( $o['url'] ) || ! isset( $o['preco'] ) || ! empty( $o['fora'] ) ) {
				continue;
			}
			$o['preco'] = (float) $o['preco'];
			$ofertas[]  = $o;
		}
		usort( $ofertas, function ( $a, $b ) {
			if ( $a['preco'] === $b['preco'] ) {
				return 0;
			}
			return ( $a['preco'] < $b['preco'] ) ? -1 : 1;
		} );
		return $ofertas;
	}
}

if ( ! function_exists( 'cdml_preco' ) ) {
	function cdml_preco( $v ) {
		return 'R$ ' . number_format( (float) $v, 2, ',', '.' );
	}
}

if ( ! function_exists( 'cdml_data_br' ) ) {
	function cdml_data_br( $iso ) {
		$iso = (string) $iso;
		if ( preg_match( '/^(\d{4})-(\d{2})-(\d{2})$/', $iso, $m ) ) {
			return $m[3] . '/' . $m[2] . '/' . $m[1];
		}
		return '';
	}
}

if ( ! function_exists( 'cdml_link_de_caminho' ) ) {
	/* Link para uma página pelo caminho, só se ela existir e estiver publicada. */
	function cdml_link_de_caminho( $caminho, $rotulo = '' ) {
		$p = get_page_by_path( trim( (string) $caminho, '/' ) );
		if ( ! $p || 'publish' !== $p->post_status ) {
			return '';
		}
		$rotulo = ( '' !== $rotulo ) ? $rotulo : get_the_title( $p );
		return '<a href="' . esc_url( get_permalink( $p ) ) . '">' . esc_html( $rotulo ) . '</a>';
	}
}

/* ---------- conversa com a Casca: trilha, caminho e descrição ---------- */

add_filter( 'cdm_caminho_atual', function ( $caminho, $post = null ) {
	if ( $post && isset( $post->ID ) && 'page' === $post->post_type && cdml_item( $post->ID ) ) {
		return (string) get_page_uri( $post );
	}
	return $caminho;
}, 10, 2 );

add_filter( 'cdm_arvore', function ( $mapa ) {
	if ( ! is_array( $mapa ) ) {
		return $mapa;
	}
	foreach ( cdml_todos() as $p ) {
		if ( ! cdml_item( $p->ID ) || ! $p->post_parent ) {
			continue;
		}
		$chave = (string) get_page_uri( $p );
		if ( isset( $mapa[ $chave ] ) ) {
			continue;
		}
		$mae_post = get_post( $p->post_parent );
		if ( ! $mae_post ) {
			continue;
		}
		$mae = (string) get_page_uri( $mae_post );
		if ( ! isset( $mapa[ $mae ] ) ) {
			$mae = '';
			foreach ( $mapa as $k => $v ) {
				$partes = explode( '/', (string) $k );
				if ( end( $partes ) === $mae_post->post_name ) {
					$mae = (string) $k;
					break;
				}
			}
		}
		if ( '' === $mae ) {
			continue;
		}
		$mapa[ $chave ] = array( 'nivel' => 3, 'mae' => $mae, 'rotulo' => get_the_title( $p ) );
	}
	return $mapa;
} );

add_filter( 'cdm_descricao', function ( $base, $slug = '' ) {
	if ( function_exists( 'is_page' ) && is_page() ) {
		$item = cdml_item( get_queried_object_id() );
		if ( $item && ! empty( $item['resumo'] ) ) {
			return (string) $item['resumo'];
		}
	}
	return $base;
}, 10, 2 );

/* ---------- cartão de produto (grade da categoria e "do mesmo grupo") ---------- */

if ( ! function_exists( 'cdml_cartao_html' ) ) {
	function cdml_cartao_html( $p ) {
		$item = cdml_item( $p->ID );
		if ( ! $item ) {
			return '';
		}
		$ofertas = cdml_ofertas( $item );
		if ( ! $ofertas ) {
			return '';
		}
		$n    = count( $ofertas );
		$html = '<article class="cdml-cartao">';
		$html .= '<a class="cdml-cartao-link" href="' . esc_url( get_permalink( $p ) ) . '">';
		if ( ! empty( $item['img'] ) ) {
			$html .= '<img class="cdml-cartao-foto" src="' . esc_url( $item['img'] ) . '" alt="' . esc_attr( ! empty( $item['img_alt'] ) ? $item['img_alt'] : get_the_title( $p ) ) . '" width="320" height="320" loading="lazy" decoding="async">';
		}
		$html .= '<span class="cdml-cartao-nome">' . esc_html( get_the_title( $p ) ) . '</span>';
		$html .= '</a>';
		$html .= '<span class="cdml-cartao-apartir">a partir de</span>';
		$html .= '<strong class="cdml-cartao-preco">' . esc_html( cdml_preco( $ofertas[0]['preco'] ) ) . '</strong>';
		$html .= '<span class="cdml-cartao-lojas">' . esc_html( 1 === $n ? '1 oferta conferida' : $n . ' ofertas comparadas' ) . '</span>';
		$html .= '</article>';
		return $html;
	}
}

/* ---------- a página do produto ---------- */

add_shortcode( 'cdm_item', function () {
	$id   = get_the_ID();
	$item = cdml_item( $id );
	if ( ! $item ) {
		return '';
	}
	$post    = get_post( $id );
	$ofertas = cdml_ofertas( $item );
	$titulo = get_the_title( $post );

	$html = '<div class="cdml-item alignwide">';

	/* topo: foto + compra */
	$html .= '<div class="cdml-topo">';
	$html .= '<div class="cdml-galeria">';
	if ( ! empty( $item['img'] ) ) {
		$html .= '<img class="cdml-foto" src="' . esc_url( $item['img'] ) . '" alt="' . esc_attr( ! empty( $item['img_alt'] ) ? $item['img_alt'] : $titulo ) . '" width="560" height="560" decoding="async" fetchpriority="high">';
	}
	$html .= '</div>';

	$html .= '<div class="cdml-compra" id="compra">';
	if ( ! empty( $item['chips'] ) && is_array( $item['chips'] ) ) {
		$html .= '<ul class="cdml-chips">';
		foreach ( $item['chips'] as $c ) {
			$html .= '<li>' . esc_html( (string) $c ) . '</li>';
		}
		$html .= '</ul>';
	}
	if ( ! empty( $item['resumo'] ) ) {
		$html .= '<p class="cdml-resumo">' . esc_html( (string) $item['resumo'] ) . '</p>';
	}

	$visto = '';
	foreach ( $ofertas as $o ) {
		if ( ! empty( $o['visto'] ) && (string) $o['visto'] > $visto ) {
			$visto = (string) $o['visto'];
		}
	}
	$html .= '<div class="cdml-ofertas">';
	$html .= '<div class="cdml-ofertas-cab"><span>Onde comprar</span>';
	if ( '' !== cdml_data_br( $visto ) ) {
		$html .= '<span class="cdml-visto">preços vistos em ' . esc_html( cdml_data_br( $visto ) ) . '</span>';
	}
	$html .= '</div>';
	if ( ! $ofertas ) {
		$html .= '<div class="cdml-oferta"><div class="cdml-oferta-info"><strong class="cdml-preco-n">Sem oferta conferida no momento</strong><span class="cdml-oferta-nota">O anúncio que a gente acompanhava saiu do ar. Veja os produtos do mesmo grupo, logo abaixo.</span></div></div>';
	}
	foreach ( $ofertas as $i => $o ) {
		$mercado = ! empty( $o['mercado'] ) ? (string) $o['mercado'] : 'Shopee';
		$html   .= '<div class="cdml-oferta">';
		$html   .= '<div class="cdml-oferta-info"><strong class="' . ( 0 === $i ? 'cdml-preco-1' : 'cdml-preco-n' ) . '">' . esc_html( cdml_preco( $o['preco'] ) ) . '</strong>';
		$html   .= '<span class="cdml-oferta-loja">' . esc_html( $mercado . ( ! empty( $o['loja'] ) ? ' · ' . $o['loja'] : '' ) . ( 0 === $i && count( $ofertas ) > 1 ? ' · menor preço' : '' ) ) . '</span>';
		if ( ! empty( $o['nota'] ) ) {
			$html .= '<span class="cdml-oferta-nota">' . esc_html( (string) $o['nota'] ) . '</span>';
		}
		$html .= '</div>';
		$html   .= '<a class="' . ( 0 === $i ? 'cdml-botao' : 'cdml-botao cdml-botao-2' ) . '" href="' . esc_url( $o['url'] ) . '" rel="sponsored noopener" target="_blank">' . esc_html( 0 === $i ? 'Comprar na ' . $mercado : 'Ver oferta' ) . '</a>';
		$html   .= '</div>';
	}
	$html .= '<p class="cdml-aviso">O preço pode ter mudado: confira na loja antes de fechar. Os links são de afiliado';
	$afil  = cdml_link_de_caminho( 'divulgacao-de-afiliados', 'como isso funciona' );
	$html .= ( '' !== $afil ) ? ' (' . $afil . ').' : '.';
	$html .= '</p>';
	$html .= '</div>'; /* ofertas */
	$html .= '</div>'; /* compra */
	$html .= '</div>'; /* topo */

	/* para usar junto */
	if ( ! empty( $item['junto'] ) && is_array( $item['junto'] ) ) {
		$links = '';
		foreach ( $item['junto'] as $j ) {
			$rot = '';
			$cam = $j;
			if ( is_array( $j ) ) {
				$cam = isset( $j[0] ) ? $j[0] : '';
				$rot = isset( $j[1] ) ? (string) $j[1] : '';
			}
			$l = cdml_link_de_caminho( $cam, $rot );
			if ( '' !== $l ) {
				$links .= '<li>' . $l . '</li>';
			}
		}
		if ( '' !== $links ) {
			$html .= '<section class="cdml-secao"><h2>' . esc_html( ! empty( $item['junto_titulo'] ) ? (string) $item['junto_titulo'] : 'Para usar junto' ) . '</h2><ul class="cdml-pilulas">' . $links . '</ul></section>';
		}
	}

	/* sobre + ficha */
	$html .= '<div class="cdml-duas">';
	$html .= '<section class="cdml-secao cdml-sobre"><h2>Sobre este produto</h2>';
	if ( ! empty( $item['desc'] ) && is_array( $item['desc'] ) ) {
		foreach ( $item['desc'] as $par ) {
			$html .= '<p>' . esc_html( (string) $par ) . '</p>';
		}
	}
	if ( ! empty( $item['faq'] ) && is_array( $item['faq'] ) ) {
		$html .= '<h3 class="cdml-faq-titulo">Perguntas</h3>';
		foreach ( $item['faq'] as $qa ) {
			if ( ! is_array( $qa ) || count( $qa ) < 2 ) {
				continue;
			}
			$html .= '<details class="cdml-faq"><summary>' . esc_html( (string) $qa[0] ) . '</summary><p>' . esc_html( (string) $qa[1] ) . '</p></details>';
		}
	}
	$html .= '</section>';

	if ( ! empty( $item['ficha'] ) && is_array( $item['ficha'] ) ) {
		$html .= '<section class="cdml-secao cdml-ficha"><h2>Ficha técnica</h2><table><tbody>';
		foreach ( $item['ficha'] as $lin ) {
			if ( ! is_array( $lin ) || count( $lin ) < 2 ) {
				continue;
			}
			$html .= '<tr><th scope="row">' . esc_html( (string) $lin[0] ) . '</th><td>' . esc_html( (string) $lin[1] ) . '</td></tr>';
		}
		$html .= '</tbody></table>';
		if ( ! empty( $item['ficha_nota'] ) ) {
			$html .= '<p class="cdml-aviso">' . esc_html( (string) $item['ficha_nota'] ) . '</p>';
		}
		$html .= '</section>';
	}
	$html .= '</div>';

	/* do mesmo grupo */
	$irmaos = '';
	$conta  = 0;
	foreach ( cdml_da_categoria( $post->post_parent ) as $p ) {
		if ( (int) $p->ID === (int) $id ) {
			continue;
		}
		$irmaos .= cdml_cartao_html( $p );
		$conta++;
		if ( $conta >= 6 ) {
			break;
		}
	}
	if ( '' !== $irmaos ) {
		$mae   = get_post( $post->post_parent );
		$html .= '<section class="cdml-secao"><h2>Do mesmo grupo</h2><div class="cdml-grade">' . $irmaos . '</div>';
		if ( $mae ) {
			$html .= '<p class="cdml-ver-todos"><a href="' . esc_url( get_permalink( $mae ) ) . '">Ver tudo em ' . esc_html( get_the_title( $mae ) ) . '</a></p>';
		}
		$html .= '</section>';
	}

	/* aprenda a usar */
	$aprenda = '';
	foreach ( array(
		array( 'materiais/qual-cola-usar-no-mosaico', 'Qual cola usar no mosaico, e qual rejunte' ),
		array( 'materiais/quantas-pastilhas-para-mosaico', 'Quantas pastilhas e quanto rejunte comprar' ),
		array( 'loja', 'Prefere a peça pronta? Veja o que sai do ateliê' ),
	) as $a ) {
		$l = cdml_link_de_caminho( $a[0], $a[1] );
		if ( '' !== $l ) {
			$aprenda .= '<li>' . $l . '</li>';
		}
	}
	if ( '' !== $aprenda ) {
		$html .= '<section class="cdml-secao cdml-aprenda"><h2>Aprenda a usar</h2><ul>' . $aprenda . '</ul></section>';
	}

	$html .= '</div>';
	return $html;
} );

/* ---------- a grade na página da categoria ---------- */

add_filter( 'the_content', function ( $html ) {
	static $feito = false;
	if ( $feito || is_admin() || ! function_exists( 'is_page' ) || ! is_page() ) {
		return $html;
	}
	$id = (int) get_queried_object_id();
	if ( ! $id || (int) get_the_ID() !== $id || cdml_item( $id ) ) {
		return $html;
	}
	$filhos = cdml_da_categoria( $id );
	if ( ! $filhos ) {
		return $html;
	}
	$feito = true;
	$grade = '';
	$n     = 0;
	foreach ( $filhos as $p ) {
		$cartao = cdml_cartao_html( $p );
		if ( '' !== $cartao ) {
			$grade .= $cartao;
			$n++;
		}
	}
	if ( '' === $grade ) {
		return $html;
	}
	$bloco = '<section class="cdml-secao cdml-vitrine alignwide"><h2>' . esc_html( get_the_title( $id ) ) . ': ' . esc_html( 1 === $n ? '1 produto' : $n . ' produtos' ) . ' com página própria</h2>'
		. '<p>Cada produto abre a sua página, com as ofertas comparadas, a ficha e as perguntas mais comuns.</p>'
		. '<div class="cdml-grade">' . $grade . '</div></section>';
	$guias = cdml_guias_com_produto();
	$uri   = (string) get_page_uri( $id );
	$ponte = array(
		'materiais/pastilhas-para-mosaico'         => array( 'materiais/pastilha-de-vidro-para-mosaico', 'Aqui estão os kits de pastilha vendidos por contagem. Para pastilha de vidro por cor (azul, verde, vermelha, preta), plaquinha e gema, veja ', 'Pastilha de vidro para mosaico' ),
		'materiais/pastilha-de-vidro-para-mosaico' => array( 'materiais/pastilhas-para-mosaico', 'Aqui está a pastilha de vidro: por cor, em plaquinha e em gema. Para os kits grandes vendidos por contagem, de 675 a 3.388 peças, veja ', 'Pastilhas para mosaico' ),
	);
	if ( isset( $ponte[ $uri ] ) ) {
		$elo = cdml_link_de_caminho( $ponte[ $uri ][0], $ponte[ $uri ][2] );
		if ( '' !== $elo ) {
			$bloco = str_replace( '</div></section>', '</div><p class="cdml-ponte">' . esc_html( $ponte[ $uri ][1] ) . $elo . '.</p></section>', $bloco );
		}
	}
	if ( isset( $guias[ $uri ] ) ) {
		$bloco = '<section class="cdml-secao cdml-vitrine alignwide" id="produtos"><h2>' . esc_html( $guias[ $uri ] ) . ': ' . esc_html( 1 === $n ? '1 produto' : $n . ' produtos' ) . ' com página própria</h2>'
			. '<p>Os produtos citados nesta página, cada um com as ofertas comparadas, a ficha e as perguntas mais comuns.</p>'
			. '<div class="cdml-grade">' . $grade . '</div></section>';
		return $html . $bloco;
	}
	return $bloco . $html;
}, 12 );

/* ---------- cabeça: folha de estilo e perguntas em dado estruturado ---------- */

if ( ! function_exists( 'cdml_pagina_usa' ) ) {
	/* 'item' na página de produto, 'categoria' na categoria com produtos, '' no resto. */
	function cdml_pagina_usa() {
		if ( ! function_exists( 'is_page' ) || ! is_page() ) {
			return '';
		}
		$id = (int) get_queried_object_id();
		if ( cdml_item( $id ) ) {
			return 'item';
		}
		return cdml_da_categoria( $id ) ? 'categoria' : '';
	}
}

add_action( 'wp_head', function () {
	$uso = cdml_pagina_usa();
	$css = 'body{--cdml-rubi:#8A0F18;--cdml-vinho:#69030C;--cdml-linha:#EADFDA;--cdml-fundo:#FBF4F1;--cdml-cinza:#5A4A45}'
		. '.cdml-topo{display:flex;flex-wrap:wrap;gap:32px;align-items:flex-start;margin:8px 0 32px}'
		. '.cdml-galeria{flex:1 1 280px;max-width:440px}'
		. '.cdml-foto{width:100%;height:auto;border-radius:12px;border:1px solid var(--cdml-linha);background:#fff}'
		. '.cdml-compra{flex:1 1 320px;display:flex;flex-direction:column;gap:16px}'
		. '.cdml-chips{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}'
		. '.cdml-chips li{border:1px solid var(--cdml-linha);border-radius:999px;padding:4px 12px;font-size:.9rem;color:#4A3C38}'
		. '.cdml-resumo{margin:0;font-size:1.05rem;color:#4A3C38}'
		. '.cdml-ofertas{border:1px solid var(--cdml-linha);border-radius:12px;overflow:hidden}'
		. '.cdml-ofertas-cab{background:var(--cdml-fundo);padding:12px 16px;font-weight:600;display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px}'
		. '.cdml-visto{font-weight:400;font-size:.875rem;color:var(--cdml-cinza)}'
		. '.cdml-oferta{padding:14px 16px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;border-top:1px solid var(--cdml-linha)}'
		. '.cdml-oferta-info{display:flex;flex-direction:column}'
		. '.cdml-preco-1{font-size:1.6rem;line-height:1.2}.cdml-preco-n{font-size:1.2rem}'
		. '.cdml-oferta-loja{font-size:.875rem;color:var(--cdml-cinza)}'
		. '.cdml-oferta-nota{font-size:.875rem;color:#4A3C38}'
		. '.cdml-botao{display:inline-block;background:var(--cdml-rubi);color:#fff!important;text-decoration:none;font-weight:600;padding:13px 22px;border-radius:10px;border:1px solid var(--cdml-rubi)}'
		. '.cdml-botao:hover{background:var(--cdml-vinho)}'
		. '.cdml-botao-2{background:#fff;color:var(--cdml-rubi)!important}.cdml-botao-2:hover{background:var(--cdml-fundo)}'
		. '.cdml-aviso{margin:0;padding:10px 16px;font-size:.875rem;color:var(--cdml-cinza)}'
		. '.cdml-ofertas .cdml-aviso{border-top:1px solid var(--cdml-linha)}'
		. '.cdml-secao{margin:36px 0}.cdml-secao h2{margin:0 0 14px}'
		. '.cdml-pilulas{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:10px}'
		. '.cdml-pilulas a{display:inline-block;border:1px solid #C9B8B0;border-radius:10px;padding:10px 16px;text-decoration:none}'
		. '.cdml-duas{display:flex;flex-wrap:wrap;gap:40px}.cdml-sobre{flex:2 1 380px;margin:0}.cdml-ficha{flex:1 1 260px;margin:0}'
		. '.cdml-ficha table{width:100%;border-collapse:collapse;font-size:.95rem}'
		. '.cdml-ficha th{text-align:left;font-weight:400;color:var(--cdml-cinza);padding:10px 12px 10px 0;border-bottom:1px solid var(--cdml-linha);vertical-align:top}'
		. '.cdml-ficha td{padding:10px 0;border-bottom:1px solid var(--cdml-linha)}'
		. '.cdml-ficha .cdml-aviso{padding:10px 0}'
		. '.cdml-faq-titulo{margin:24px 0 4px}'
		. '.cdml-faq{border-top:1px solid var(--cdml-linha);padding:12px 0}.cdml-faq summary{font-weight:600;cursor:pointer;min-height:28px}.cdml-faq p{margin:8px 0 0}'
		. '.cdml-grade{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:18px}'
		. '.cdml-cartao{border:1px solid var(--cdml-linha);border-radius:12px;padding:14px;display:flex;flex-direction:column;gap:4px;background:#fff}'
		. '.cdml-cartao-link{display:flex;flex-direction:column;gap:8px;text-decoration:none;color:inherit}'
		. '.cdml-cartao-foto{width:100%;height:auto;aspect-ratio:1;object-fit:contain;border-radius:8px;background:#fff}'
		. '.cdml-cartao-nome{font-weight:600;line-height:1.3}'
		. '.cdml-cartao-apartir,.cdml-cartao-lojas{font-size:.85rem;color:var(--cdml-cinza)}'
		. '.cdml-cartao-preco{font-size:1.25rem}'
		. '.cdml-ver-todos{margin:14px 0 0;font-weight:600}'
		. '.cdml-aprenda{background:var(--cdml-fundo);border-radius:14px;padding:22px 24px}.cdml-aprenda ul{margin:0;padding-left:18px}.cdml-aprenda li{margin:6px 0}'
		. '.cdml-vitrine{margin:8px 0 40px}'
		. '.cdml-barra{border-top:1px solid var(--cdml-linha);border-bottom:1px solid var(--cdml-linha);background:#fff}'
		. '.cdml-barra-dentro{max-width:1340px;margin:0 auto;padding:8px 24px;display:flex;flex-wrap:wrap;align-items:center;gap:8px 24px}'
		. '.cdml-barra-links{list-style:none;margin:0;padding:0;display:flex;gap:4px 18px;flex:1 1 420px;flex-wrap:wrap}'
		. '.cdml-barra-links a{display:inline-block;padding:8px 0;text-decoration:none;color:#1A1414;font-weight:600;font-size:.95rem;white-space:nowrap}'
		. '.cdml-barra-links a:hover,.cdml-barra-links a[aria-current]{color:var(--cdml-rubi)}'
		. '.cdml-busca{position:relative;flex:1 1 240px;max-width:380px}'
		. '.cdml-busca input{width:100%;box-sizing:border-box;height:44px;border:1px solid #C9B8B0;border-radius:10px;padding:0 14px;font:inherit;background:#fff}'
		. '.cdml-busca-lista{position:absolute;z-index:50;left:0;right:0;top:48px;background:#fff;border:1px solid var(--cdml-linha);border-radius:12px;box-shadow:0 8px 24px rgba(26,20,20,.12);list-style:none;margin:0;padding:6px;max-height:70vh;overflow:auto}'
		. '.cdml-busca-lista[hidden]{display:none}'
		. '.cdml-busca-lista a{display:flex;gap:10px;align-items:center;padding:8px;border-radius:8px;text-decoration:none;color:#1A1414}'
		. '.cdml-busca-lista a:hover,.cdml-busca-lista a:focus{background:var(--cdml-fundo)}'
		. '.cdml-busca-lista img{width:40px;height:40px;object-fit:contain;border-radius:6px;flex:none}'
		. '.cdml-busca-lista small{display:block;color:var(--cdml-cinza)}'
		. '.cdml-busca-vazio{padding:10px;color:var(--cdml-cinza)}'
		. '.cdml-heroi{display:flex;flex-wrap:wrap;gap:28px;align-items:center;background:var(--cdml-fundo);border-radius:16px;padding:32px;margin:0 0 8px}'
		. '.cdml-heroi-texto{flex:1 1 320px;display:flex;flex-direction:column;gap:14px}.cdml-heroi-texto p{margin:0;font-size:1.1rem;color:#4A3C38}'
		. '.cdml-heroi-botoes{display:flex;flex-wrap:wrap;gap:12px}'
		. '.cdml-tiles{flex:1 1 260px;display:grid;grid-template-columns:repeat(4,1fr);gap:10px;max-width:420px}'
		. '.cdml-tile{aspect-ratio:1;border-radius:10px;background-image:linear-gradient(#fff 3px,transparent 3px),linear-gradient(90deg,#fff 3px,transparent 3px);background-size:25% 25%}'
		. '.cdml-cats{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:16px}'
		. '.cdml-cat{border:1px solid var(--cdml-linha);border-radius:12px;padding:14px;display:flex;flex-direction:column;gap:8px;text-decoration:none;color:#1A1414;background:#fff}'
		. '.cdml-cat:hover{border-color:var(--cdml-rubi)}'
		. '.cdml-cat img{width:100%;height:auto;aspect-ratio:4/3;object-fit:contain;border-radius:8px}'
		. '.cdml-cat strong{line-height:1.25}.cdml-cat span{font-size:.875rem;color:var(--cdml-cinza)}'
		. '.cdml-cab{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:12px;margin:0 0 14px}.cdml-cab h2{margin:0}.cdml-cab a{font-weight:600}'
		. '.cdml-home .cdml-secao,.cdml-mat .cdml-secao{margin:44px 0}'
		. '.cdml-barra-dentro nav{flex:1 1 420px;min-width:0}'
		. '@media (max-width:700px){.cdml-barra-dentro nav{flex-basis:100%;max-width:100%}.cdml-barra-links{flex-wrap:nowrap;overflow-x:auto}.cdml-busca{max-width:none;flex-basis:100%}.cdml-heroi{padding:22px}'
		. '.cdml-grade,.cdml-cats{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.cdml-cartao,.cdml-cat{padding:10px}.cdml-cartao-nome,.cdml-cat strong{font-size:.9rem}.cdml-cartao-preco{font-size:1.1rem}.cdml-cartao-apartir,.cdml-cartao-lojas,.cdml-cat span{font-size:.78rem}}';
	echo '<style id="cdml-folha">' . $css . '</style>' . "\n";

	if ( 'item' !== $uso ) {
		return;
	}
	$item = cdml_item( get_queried_object_id() );

	/* Product + AggregateOffer: só com preço visto há 30 dias ou menos. */
	$ofs   = cdml_ofertas( $item );
	$visto = '';
	foreach ( $ofs as $o ) {
		if ( ! empty( $o['visto'] ) && (string) $o['visto'] > $visto ) {
			$visto = (string) $o['visto'];
		}
	}
	$ts = ( '' !== $visto ) ? strtotime( $visto . ' 00:00:00' ) : 0;
	if ( $ofs && $ts && ( time() - $ts ) <= 30 * DAY_IN_SECONDS ) {
		$precos = array();
		foreach ( $ofs as $o ) {
			$precos[] = (float) $o['preco'];
		}
		$produto = array(
			'@context' => 'https://schema.org',
			'@type'    => 'Product',
			'name'     => wp_strip_all_tags( get_the_title( get_queried_object_id() ) ),
			'url'      => get_permalink( get_queried_object_id() ),
			'offers'   => array(
				'@type'         => 'AggregateOffer',
				'priceCurrency' => 'BRL',
				'lowPrice'      => number_format( min( $precos ), 2, '.', '' ),
				'highPrice'     => number_format( max( $precos ), 2, '.', '' ),
				'offerCount'    => count( $precos ),
			),
		);
		if ( ! empty( $item['resumo'] ) ) {
			$produto['description'] = (string) $item['resumo'];
		}
		if ( ! empty( $item['img'] ) ) {
			$produto['image'] = (string) $item['img'];
		}
		if ( ! empty( $item['ficha'] ) && is_array( $item['ficha'] ) ) {
			foreach ( $item['ficha'] as $linha ) {
				if ( is_array( $linha ) && count( $linha ) > 1 && 'Marca' === (string) $linha[0] ) {
					$produto['brand'] = array( '@type' => 'Brand', 'name' => (string) $linha[1] );
					break;
				}
			}
		}
		echo '<script type="application/ld+json" id="cdml-produto-jsonld">' . wp_json_encode( $produto ) . '</script>' . "\n";
	}

	if ( empty( $item['faq'] ) || ! is_array( $item['faq'] ) ) {
		return;
	}
	$perguntas = array();
	foreach ( $item['faq'] as $qa ) {
		if ( ! is_array( $qa ) || count( $qa ) < 2 ) {
			continue;
		}
		$perguntas[] = array(
			'@type'          => 'Question',
			'name'           => (string) $qa[0],
			'acceptedAnswer' => array( '@type' => 'Answer', 'text' => (string) $qa[1] ),
		);
	}
	if ( ! $perguntas ) {
		return;
	}
	echo '<script type="application/ld+json" id="cdml-faq-jsonld">' . wp_json_encode( array(
		'@context'   => 'https://schema.org',
		'@type'      => 'FAQPage',
		'mainEntity' => $perguntas,
	) ) . '</script>' . "\n";
}, 9 );

/* ---------- título do documento: sem o nome do site quando passaria de 60 caracteres ---------- */

add_filter( 'document_title_parts', function ( $partes ) {
	if ( ! is_array( $partes ) || ! isset( $partes['title'] ) || ! function_exists( 'is_page' ) || ! is_page() ) {
		return $partes;
	}
	if ( ! cdml_item( get_queried_object_id() ) ) {
		return $partes;
	}
	$site = isset( $partes['site'] ) ? (string) $partes['site'] : '';
	if ( mb_strlen( (string) $partes['title'] . ' – ' . $site, 'UTF-8' ) > 60 ) {
		unset( $partes['site'], $partes['tagline'] );
	}
	return $partes;
}, 30 );

/* ---------- endereço aposentado: 301 para o endereço novo ---------- */

add_action( 'template_redirect', function () {
	if ( ! function_exists( 'is_404' ) || ! is_404() ) {
		return;
	}
	$mapa = get_option( 'cdml_redirecionamentos' );
	if ( ! is_array( $mapa ) || ! $mapa ) {
		return;
	}
	global $wp;
	$pedido = isset( $wp->request ) ? trim( (string) $wp->request, '/' ) : '';
	if ( '' === $pedido || ! isset( $mapa[ $pedido ] ) ) {
		return;
	}
	$destino = trim( (string) $mapa[ $pedido ], '/' );
	if ( '@inicio' === $destino ) {
		wp_safe_redirect( home_url( '/' ), 301 );
		exit;
	}
	if ( '' === $destino || $destino === $pedido ) {
		return;
	}
	wp_safe_redirect( home_url( '/' . $destino . '/' ), 301 );
	exit;
}, 1 );

add_action( 'rest_api_init', function () {
	register_rest_route( 'clubedomosaico/v1', '/loja-redirecionamentos', array(
		array(
			'methods'             => 'GET',
			'permission_callback' => function () {
				return current_user_can( 'manage_options' );
			},
			'callback'            => function () {
				$m = get_option( 'cdml_redirecionamentos' );
				return is_array( $m ) ? $m : array();
			},
		),
		array(
			'methods'             => 'POST',
			'permission_callback' => function () {
				return current_user_can( 'manage_options' );
			},
			'callback'            => function ( $req ) {
				$novos = $req->get_param( 'mapa' );
				$m     = get_option( 'cdml_redirecionamentos' );
				$m     = is_array( $m ) ? $m : array();
				if ( is_array( $novos ) ) {
					foreach ( $novos as $de => $para ) {
						$de   = trim( (string) $de, '/' );
						$para = trim( (string) $para, '/' );
						if ( '' === $de ) {
							continue;
						}
						if ( '' === $para ) {
							unset( $m[ $de ] );
						} else {
							$m[ $de ] = $para;
						}
					}
				}
				update_option( 'cdml_redirecionamentos', $m, 'no' );
				return $m;
			},
		),
	) );
} );

/* ---------- cache de página: limpa quando um produto é salvo ---------- */

if ( ! function_exists( 'cdml_limpar_cache' ) ) {
	function cdml_limpar_cache( $post ) {
		$id = is_object( $post ) ? (int) $post->ID : (int) $post;
		if ( $id <= 0 || 'page' !== get_post_type( $id ) ) {
			return;
		}
		if ( '' === (string) get_post_meta( $id, CDML_META, true ) ) {
			return;
		}
		if ( function_exists( 'cdm_casca_purgar_cache' ) ) {
			cdm_casca_purgar_cache();
		}
	}
}
add_action( 'rest_after_insert_page', 'cdml_limpar_cache', 20 );

/* ---------- portão da frente nova: só administrador vê até a option cdml_frente virar 1 ---------- */

if ( ! function_exists( 'cdml_frente' ) ) {
	function cdml_frente() {
		if ( '1' === (string) get_option( 'cdml_frente' ) ) {
			return true;
		}
		return function_exists( 'current_user_can' ) && current_user_can( 'manage_options' );
	}
}

add_action( 'rest_api_init', function () {
	register_rest_route( 'clubedomosaico/v1', '/loja-frente', array(
		'methods'             => 'POST',
		'permission_callback' => function () {
			return current_user_can( 'manage_options' );
		},
		'callback'            => function ( $req ) {
			update_option( 'cdml_frente', $req->get_param( 'ligada' ) ? '1' : '0', 'yes' );
			if ( function_exists( 'cdm_casca_purgar_cache' ) ) {
				cdm_casca_purgar_cache();
			}
			return array( 'ligada' => (string) get_option( 'cdml_frente' ) );
		},
	) );
} );

/* ---------- as categorias da loja ---------- */

if ( ! function_exists( 'cdml_categorias' ) ) {
	/* Lista fixa, na ordem da vitrine: caminho da página => rótulo curto da barra. */
	function cdml_categorias() {
		return array(
			'materiais/pastilhas-para-mosaico'         => 'Pastilhas',
			'materiais/pastilha-de-vidro-para-mosaico' => 'Pastilha de vidro',
			'materiais/torques-para-mosaico'           => 'Torquês',
			'materiais/alicate-para-mosaico'           => 'Alicate',
			'materiais/cortador-de-vidro-para-mosaico' => 'Cortador de vidro',
			'materiais/espelho-para-mosaico'           => 'Espelho',
			'materiais/base-de-mdf-para-mosaico'       => 'Base de MDF',
			'materiais/rejunte-para-mosaico'           => 'Rejunte',
			'materiais/qual-cola-usar-no-mosaico'      => 'Cola',
			'materiais/acabamento'                     => 'Acabamento',
		);
	}
}

if ( ! function_exists( 'cdml_guias_com_produto' ) ) {
	/* Páginas que já têm ferramenta ou guia no topo: nelas a grade de produtos vai no fim,
	   e o cartão da vitrine leva nome de categoria, não o título do guia. */
	function cdml_guias_com_produto() {
		return array(
			'materiais/qual-cola-usar-no-mosaico' => 'Cola para mosaico',
			'materiais/acabamento'                => 'Verniz e seladora',
		);
	}
}

if ( ! function_exists( 'cdml_cats_html' ) ) {
	/* Cartões das categorias: foto do primeiro produto, nome da página e quantos produtos. */
	function cdml_cats_html() {
		$html = '';
		foreach ( cdml_categorias() as $caminho => $rotulo ) {
			$pag = get_page_by_path( $caminho );
			if ( ! $pag || 'publish' !== $pag->post_status ) {
				continue;
			}
			$filhos = cdml_da_categoria( $pag->ID );
			$n      = count( $filhos );
			$html  .= '<a class="cdml-cat" href="' . esc_url( get_permalink( $pag ) ) . '">';
			if ( $filhos ) {
				$item = cdml_item( $filhos[0]->ID );
				if ( $item && ! empty( $item['img'] ) ) {
					$html .= '<img src="' . esc_url( $item['img'] ) . '" alt="" width="240" height="180" loading="lazy" decoding="async">';
				}
			}
			$guias = cdml_guias_com_produto();
			$html .= '<strong>' . esc_html( isset( $guias[ $caminho ] ) ? $guias[ $caminho ] : get_the_title( $pag ) ) . '</strong>';
			$html .= '<span>' . esc_html( 0 === $n ? 'guia e ofertas' : ( 1 === $n ? '1 produto' : $n . ' produtos' ) ) . '</span>';
			$html .= '</a>';
		}
		return ( '' === $html ) ? '' : '<div class="cdml-cats">' . $html . '</div>';
	}
}

/* ---------- a barra de categorias e a busca, abaixo do cabeçalho ---------- */

if ( ! function_exists( 'cdml_barra_html' ) ) {
	function cdml_barra_html() {
		$atual = function_exists( 'get_queried_object_id' ) ? (int) get_queried_object_id() : 0;
		$links = '';
		$extra = array(
			'materiais/quantas-pastilhas-para-mosaico' => 'Calculadora',
		);
		foreach ( array_merge( cdml_categorias(), $extra ) as $caminho => $rotulo ) {
			$pag = get_page_by_path( $caminho );
			if ( ! $pag || 'publish' !== $pag->post_status ) {
				continue;
			}
			$aqui   = ( $atual && ( $atual === (int) $pag->ID || (int) wp_get_post_parent_id( $atual ) === (int) $pag->ID ) );
			$links .= '<li><a href="' . esc_url( get_permalink( $pag ) ) . '"' . ( $aqui ? ' aria-current="true"' : '' ) . '>' . esc_html( $rotulo ) . '</a></li>';
		}
		if ( '' === $links ) {
			return '';
		}
		$html  = '<div class="cdml-barra"><div class="cdml-barra-dentro">';
		$html .= '<nav aria-label="Categorias de material"><ul class="cdml-barra-links">' . $links . '</ul></nav>';
		$html .= '<div class="cdml-busca" data-indice="' . esc_url( rest_url( 'clubedomosaico/v1/loja-indice' ) ) . '">';
		$html .= '<label class="screen-reader-text" for="cdml-busca-campo">Buscar produto</label>';
		$html .= '<input type="search" id="cdml-busca-campo" placeholder="Buscar pastilha, torquês, rejunte…" autocomplete="off" aria-controls="cdml-busca-lista">';
		$html .= '<ul class="cdml-busca-lista" id="cdml-busca-lista" hidden></ul>';
		$html .= '</div></div></div>';
		return $html;
	}
}

add_filter( 'render_block', function ( $conteudo, $bloco ) {
	static $feito = false;
	if ( $feito || ! cdml_frente() || is_admin() || ( defined( 'REST_REQUEST' ) && REST_REQUEST ) ) {
		return $conteudo;
	}
	if ( ! isset( $bloco['blockName'] ) || 'core/template-part' !== $bloco['blockName'] ) {
		return $conteudo;
	}
	$parte = isset( $bloco['attrs']['slug'] ) ? (string) $bloco['attrs']['slug'] : '';
	if ( 'header' !== $parte ) {
		return $conteudo;
	}
	$barra = cdml_barra_html();
	if ( '' === $barra ) {
		return $conteudo;
	}
	$feito = true;
	$pos   = strrpos( $conteudo, '</header>' );
	if ( false === $pos ) {
		return $conteudo . $barra;
	}
	return substr( $conteudo, 0, $pos ) . $barra . substr( $conteudo, $pos );
}, 20, 2 );

add_action( 'rest_api_init', function () {
	register_rest_route( 'clubedomosaico/v1', '/loja-indice', array(
		'methods'             => 'GET',
		'permission_callback' => '__return_true',
		'callback'            => function () {
			$itens = array();
			foreach ( cdml_categorias() as $caminho => $rotulo ) {
				$pag = get_page_by_path( $caminho );
				if ( $pag && 'publish' === $pag->post_status ) {
					$itens[] = array( 't' => get_the_title( $pag ), 'u' => get_permalink( $pag ), 'c' => 'Categoria' );
				}
			}
			foreach ( cdml_todos() as $p ) {
				$item = cdml_item( $p->ID );
				if ( ! $item ) {
					continue;
				}
				$of = cdml_ofertas( $item );
				if ( ! $of ) {
					continue;
				}
				$itens[] = array(
					't' => get_the_title( $p ),
					'u' => get_permalink( $p ),
					'c' => 'a partir de ' . cdml_preco( $of[0]['preco'] ),
					'i' => ! empty( $item['img'] ) ? (string) $item['img'] : '',
				);
			}
			return $itens;
		},
	) );
} );

add_action( 'wp_footer', function () {
	if ( ! cdml_frente() ) {
		return;
	}
	echo <<<'CDMLJS'
<script id="cdml-busca-js">
(function(){
  var caixa=document.querySelector('.cdml-busca'); if(!caixa){return;}
  var campo=caixa.querySelector('input'), lista=caixa.querySelector('.cdml-busca-lista'), dados=null, pedindo=false;
  function limpo(s){return (s||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'');}
  function carregar(){ if(dados||pedindo){return;} pedindo=true;
    fetch(caixa.getAttribute('data-indice')).then(function(r){return r.json();}).then(function(j){dados=(j||[]).map(function(x){x.n=limpo(x.t);return x;});mostrar();}).catch(function(){pedindo=false;}); }
  function mostrar(){
    var q=limpo(campo.value).trim(); lista.textContent='';
    if(q.length<2||!dados){lista.hidden=true;return;}
    var partes=q.split(/\s+/), achados=dados.filter(function(x){return partes.every(function(p){return x.n.indexOf(p)>-1;});}).slice(0,8);
    if(!achados.length){var li=document.createElement('li');li.className='cdml-busca-vazio';li.textContent='Nada encontrado para essa busca.';lista.appendChild(li);lista.hidden=false;return;}
    achados.forEach(function(x){
      var li=document.createElement('li'), a=document.createElement('a'); a.href=x.u;
      if(x.i){var im=document.createElement('img');im.src=x.i;im.alt='';im.loading='lazy';a.appendChild(im);}
      var sp=document.createElement('span'); sp.textContent=x.t; var sm=document.createElement('small'); sm.textContent=x.c||''; sp.appendChild(sm); a.appendChild(sp);
      li.appendChild(a); lista.appendChild(li); });
    lista.hidden=false;
  }
  campo.addEventListener('focus',carregar);
  campo.addEventListener('input',function(){carregar();mostrar();});
  campo.addEventListener('keydown',function(e){ if(e.key==='Enter'){var a=lista.querySelector('a'); if(a){e.preventDefault();window.location.href=a.href;}} if(e.key==='Escape'){lista.hidden=true;} });
  document.addEventListener('click',function(e){ if(!caixa.contains(e.target)){lista.hidden=true;} });
})();
</script>
CDMLJS;
	echo "\n";
}, 30 );

/* ---------- a home e a página de materiais ---------- */

if ( ! function_exists( 'cdml_home_html' ) ) {
	function cdml_home_html() {
		$html  = '<div class="cdml-home alignwide">';

		$html .= '<div class="cdml-heroi"><div class="cdml-heroi-texto">';
		$html .= '<p>Pastilhas, ferramentas de corte, espelho, base e rejunte, cada produto com página própria e preço comparado entre lojas. E, para quem prefere pronto, as peças feitas à mão no ateliê.</p>';
		$html .= '<div class="cdml-heroi-botoes">';
		$l1    = get_page_by_path( 'materiais/pastilhas-para-mosaico' );
		$l2    = get_page_by_path( 'materiais' );
		if ( $l1 ) {
			$html .= '<a class="cdml-botao" href="' . esc_url( get_permalink( $l1 ) ) . '">Ver pastilhas</a>';
		}
		if ( $l2 ) {
			$html .= '<a class="cdml-botao cdml-botao-2" href="' . esc_url( get_permalink( $l2 ) ) . '">Todos os materiais</a>';
		}
		$html .= '</div></div>';
		$html .= '<div class="cdml-tiles" aria-hidden="true">';
		foreach ( array( '#1F6FB5', '#2E9E8F', '#F2B632', '#FC483B', '#7A4FA3', '#E8E2D6', '#1A1414', '#5BAA4A' ) as $cor ) {
			$html .= '<div class="cdml-tile" style="background-color:' . esc_attr( $cor ) . '"></div>';
		}
		$html .= '</div></div>';

		$cats = cdml_cats_html();
		if ( '' !== $cats ) {
			$html .= '<section class="cdml-secao"><h2>Compre por categoria</h2>' . $cats . '</section>';
		}

		$dest = '';
		$ja   = array();
		foreach ( array(
			'materiais/torques-para-mosaico/torques-vonder-8-polegadas-com-roldanas',
			'materiais/pastilhas-para-mosaico/kit-pastilhas-para-mosaico-2x2-cm-1250-ou-2000-pecas',
			'materiais/pastilha-de-vidro-para-mosaico/kit-5-plaquinhas-pastilhas-de-vidro-2x2-cm-245-pecas',
			'materiais/espelho-para-mosaico/rolo-de-espelho-autoadesivo-prata-para-mosaico-1600-pecas',
			'materiais/base-de-mdf-para-mosaico/kit-100-plaquinhas-de-mdf-cru-5x5-cm',
			'materiais/torques-para-mosaico/torques-berg-corneta-8-polegadas-com-mola',
		) as $caminho ) {
			$p = get_page_by_path( $caminho );
			if ( $p && 'publish' === $p->post_status ) {
				$dest .= cdml_cartao_html( $p );
				$ja[]  = (int) $p->ID;
			}
		}
		if ( '' !== $dest ) {
			$html .= '<section class="cdml-secao"><h2>Para começar a sua peça</h2><div class="cdml-grade">' . $dest . '</div></section>';
		}

		if ( function_exists( 'cdm_casca_cards_ferramentas_html' ) ) {
			$html .= '<section class="cdml-secao"><h2>Duas contas prontas</h2>';
			$html .= '<p>Uma diz qual cola e qual rejunte servem na sua base; a outra, quantas pastilhas e quanto rejunte a sua peça consome.</p>';
			$html .= cdm_casca_cards_ferramentas_html() . '</section>';
		}

		if ( function_exists( 'cdm_casca_vitrine_de_pecas_html' ) ) {
			$vit = cdm_casca_vitrine_de_pecas_html( 8 );
			if ( '' !== $vit ) {
				$loja  = get_page_by_path( 'loja' );
				$html .= '<section class="cdml-secao"><div class="cdml-cab"><h2>Peças prontas do ateliê</h2>';
				if ( $loja ) {
					$html .= '<a href="' . esc_url( get_permalink( $loja ) ) . '">Ver todas as peças</a>';
				}
				$html .= '</div><p>Cada peça é feita uma a uma. Se gostou, avisa a gente: a disponibilidade muda rápido.</p>' . $vit . '</section>';
			}
		}

		if ( function_exists( 'cdm_casca_tecnicas_html' ) ) {
			$tec = cdm_casca_tecnicas_html();
			if ( '' !== $tec ) {
				$html .= '<section class="cdml-secao"><h2>O nome daquilo que você viu</h2>';
				$html .= '<p>Viu uma peça de caquinho e ficou com o nome na ponta da língua? Aqui a gente explica a técnica e com o que se cola aquele caquinho em cada superfície.</p>' . $tec . '</section>';
			}
		}

		$html .= '<section class="cdml-secao"><h2>Quem faz</h2>';
		$html .= '<p>Uma artesã, à mão, uma peça de cada vez. É ela quem corta, assenta, rejunta, fotografa e cadastra cada peça do ateliê. O guia de materiais nasceu das perguntas que ela mais ouve de quem quer fazer o próprio mosaico.</p>';
		$html .= '</section>';

		$html .= '</div>';
		return $html;
	}
}

if ( ! function_exists( 'cdml_materiais_html' ) ) {
	function cdml_materiais_html() {
		$html  = '<div class="cdml-mat alignwide">';
		$html .= '<p>Antes do primeiro caco, duas perguntas: sobre o que você vai colar, e onde a peça vai ficar. As duas juntas decidem a cola e o rejunte. A mesma peça feita para a sala e para o jardim leva material diferente, e a que foi feita para dentro não sobrevive lá fora.</p>';

		$cats = cdml_cats_html();
		if ( '' !== $cats ) {
			$html .= '<section class="cdml-secao"><h2>Materiais por categoria</h2><p>Cada categoria abre os produtos dela, e cada produto tem página própria com as ofertas comparadas.</p>' . $cats . '</section>';
		}

		if ( function_exists( 'cdm_casca_cards_ferramentas_html' ) ) {
			$html .= '<section class="cdml-secao"><h2>Duas perguntas que a gente responde por você</h2>';
			$html .= '<p>Não precisa ler tudo: escolha a sua peça e a resposta sai pronta, com o motivo e com o que não usar.</p>';
			$html .= cdm_casca_cards_ferramentas_html() . '</section>';
		}

		$html .= '<section class="cdml-secao"><h2>O que quase todo mundo erra</h2>';
		$html .= '<p>Se a sua peça é de espelho, de cimento ou de vidro laminado, o <strong>silicone acético</strong> não serve, e é justamente o que a maioria dos tutoriais manda usar. O <strong>silicone neutro</strong> serve, e é do mesmo fabricante: não precisa trocar de marca, precisa pegar o tubo certo na prateleira.</p>';
		$html .= '<p>O acético continua ótimo para o que ele foi feito. O problema é o caquinho de espelho e o vaso de cimento, que são metade do mosaico brasileiro.</p>';
		$html .= '</section>';

		$html .= '<section class="cdml-secao"><h2>Como sabemos</h2>';
		$html .= '<p>As recomendações de cola, rejunte e acabamento saem do que o fabricante publica sobre o próprio produto. Nas páginas de produto, a ficha traz só o que o anúncio declara, e o preço leva a data em que foi visto.</p><p>';
		$cs    = cdml_link_de_caminho( 'materiais/como-sabemos', 'Como sabemos' );
		$af    = cdml_link_de_caminho( 'divulgacao-de-afiliados', 'Divulgação de afiliados' );
		if ( '' !== $cs ) {
			$html .= 'O método inteiro está em ' . $cs . '. ';
		}
		if ( '' !== $af ) {
			$html .= 'Os links de loja são de afiliado: como isso funciona está em ' . $af . '.';
		}
		$html .= '</p></section>';

		$html .= '</div>';
		return $html;
	}
}

/* Os dois shortcodes são da Casca; aqui eles só mudam de desenho. Prioridade 99 no init,
   depois de todo snippet ter registrado o seu. */
add_action( 'init', function () {
	global $shortcode_tags;
	foreach ( array( 'cdm_home' => 'cdml_home_html', 'cdm_materiais' => 'cdml_materiais_html' ) as $tag => $novo ) {
		$antigo = isset( $shortcode_tags[ $tag ] ) ? $shortcode_tags[ $tag ] : null;
		remove_shortcode( $tag );
		add_shortcode( $tag, function () use ( $antigo, $novo ) {
			if ( cdml_frente() ) {
				return call_user_func( $novo );
			}
			return is_callable( $antigo ) ? call_user_func( $antigo ) : '';
		} );
	}
}, 99 );

/* Título (H1) e descrição da home, pela definição de páginas da própria Casca. */
add_filter( 'cdm_paginas', function ( $paginas ) {
	if ( '1' === (string) get_option( 'cdml_frente' ) && is_array( $paginas ) && isset( $paginas['inicio'] ) && is_array( $paginas['inicio'] ) ) {
		$paginas['inicio']['titulo']    = 'Material para mosaico e peças feitas à mão';
		$paginas['inicio']['descricao'] = 'Tudo para fazer mosaico: pastilhas, torquês, espelho, base e rejunte com preço comparado entre lojas, e peças prontas feitas à mão no ateliê.';
	}
	return $paginas;
}, 20 );

add_filter( 'document_title_parts', function ( $partes ) {
	if ( is_array( $partes ) && cdml_frente() && function_exists( 'is_front_page' ) && is_front_page() ) {
		$partes['title'] = 'Material para mosaico e peças feitas à mão';
		$partes['site']  = 'Clube do Mosaico';
		unset( $partes['tagline'] );
	}
	return $partes;
}, 31 );
