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
