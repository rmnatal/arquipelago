<?php
/**
 * Clube do Mosaico Atualizador de Ofertas
 * Versão: 1.0.0 (20/11/2026) — nasce o atualizador. Duas vezes por dia, em lotes pequenos, ele:
 * (a) relê na API oficial de afiliados da Shopee o preço, as vendas e a foto de cada oferta das
 * páginas de produto e grava com a data do dia; (b) esconde a oferta cujo anúncio saiu do ar
 * (duas leituras seguidas sem resposta) e, se o produto ficar sem nenhuma oferta, busca
 * candidatos para troca com um clique; (c) confere os links antigos da Shopee que estão nas
 * outras páginas do site; (d) varre os links internos atrás de endereço quebrado.
 * Tudo aparece em Ferramentas › Atualizador de ofertas.
 *
 * Depende do snippet "Clube do Mosaico Loja de Materiais" (campo cdm_item_json).
 * A senha da API fica na option cdma_secret e nunca é mostrada de volta na tela.
 *
 * Regras: sem "<?php" no topo; texto em UTF-8.
 */

if ( ! defined( 'ABSPATH' ) ) {
	return;
}

if ( ! defined( 'CDMA_VERSAO' ) ) {
	define( 'CDMA_VERSAO', '1.0.0' );
}
if ( ! defined( 'CDMA_META' ) ) {
	define( 'CDMA_META', 'cdm_item_json' );
}
if ( ! defined( 'CDMA_LOTE' ) ) {
	define( 'CDMA_LOTE', 12 );
}

/* ---------- API da Shopee ---------- */

if ( ! function_exists( 'cdma_tem_credencial' ) ) {
	function cdma_tem_credencial() {
		return '' !== (string) get_option( 'cdma_app_id', '' ) && '' !== (string) get_option( 'cdma_secret', '' );
	}
}

if ( ! function_exists( 'cdma_api' ) ) {
	/* Faz uma consulta GraphQL assinada. Devolve o campo data (array) ou WP_Error. */
	function cdma_api( $consulta ) {
		$app = (string) get_option( 'cdma_app_id', '' );
		$sec = (string) get_option( 'cdma_secret', '' );
		if ( '' === $app || '' === $sec ) {
			return new WP_Error( 'cdma_sem_credencial', 'AppID e senha da API ainda não foram gravados.' );
		}
		$corpo = wp_json_encode( array( 'query' => $consulta ) );
		$ts    = time();
		$ass   = hash( 'sha256', $app . $ts . $corpo . $sec );
		$r     = wp_remote_post( 'https://open-api.affiliate.shopee.com.br/graphql', array(
			'timeout' => 20,
			'headers' => array(
				'Content-Type'  => 'application/json',
				'Authorization' => 'SHA256 Credential=' . $app . ', Timestamp=' . $ts . ', Signature=' . $ass,
			),
			'body'    => $corpo,
		) );
		if ( is_wp_error( $r ) ) {
			return $r;
		}
		$http = (int) wp_remote_retrieve_response_code( $r );
		$j    = json_decode( (string) wp_remote_retrieve_body( $r ), true );
		if ( ! is_array( $j ) ) {
			return new WP_Error( 'cdma_resposta', 'A Shopee respondeu HTTP ' . $http . ' sem JSON.' );
		}
		if ( ! empty( $j['errors'] ) && is_array( $j['errors'] ) ) {
			$e   = $j['errors'][0];
			$msg = isset( $e['message'] ) ? (string) $e['message'] : 'erro';
			$cod = isset( $e['extensions']['code'] ) ? (string) $e['extensions']['code'] : '';
			return new WP_Error( 'cdma_api', trim( $cod . ' ' . $msg ) );
		}
		return ( isset( $j['data'] ) && is_array( $j['data'] ) ) ? $j['data'] : array();
	}
}

if ( ! function_exists( 'cdma_campos' ) ) {
	function cdma_campos() {
		return 'itemId productName priceMin priceMax sales imageUrl shopId shopName productLink commissionRate';
	}
}

if ( ! function_exists( 'cdma_oferta_shopee' ) ) {
	/* O anúncio pelo número do item: array do anúncio, array vazio se não existe mais, ou WP_Error. */
	function cdma_oferta_shopee( $item_id ) {
		$item_id = preg_replace( '/\D/', '', (string) $item_id );
		if ( '' === $item_id ) {
			return array();
		}
		$d = cdma_api( '{productOfferV2(itemId:' . $item_id . ',limit:1){nodes{' . cdma_campos() . '}}}' );
		if ( is_wp_error( $d ) ) {
			return $d;
		}
		$nos = isset( $d['productOfferV2']['nodes'] ) && is_array( $d['productOfferV2']['nodes'] ) ? $d['productOfferV2']['nodes'] : array();
		foreach ( $nos as $n ) {
			if ( isset( $n['itemId'] ) && (string) $n['itemId'] === $item_id ) {
				return $n;
			}
		}
		return array();
	}
}

if ( ! function_exists( 'cdma_buscar' ) ) {
	function cdma_buscar( $palavras, $limite = 5 ) {
		$d = cdma_api( '{productOfferV2(keyword:' . wp_json_encode( (string) $palavras ) . ',sortType:1,limit:' . (int) $limite . '){nodes{' . cdma_campos() . '}}}' );
		if ( is_wp_error( $d ) ) {
			return $d;
		}
		return isset( $d['productOfferV2']['nodes'] ) && is_array( $d['productOfferV2']['nodes'] ) ? $d['productOfferV2']['nodes'] : array();
	}
}

if ( ! function_exists( 'cdma_link_curto' ) ) {
	function cdma_link_curto( $url ) {
		$d = cdma_api( 'mutation{generateShortLink(input:{originUrl:' . wp_json_encode( (string) $url ) . ',subIds:["clubedomosaico","loja"]}){shortLink}}' );
		if ( is_wp_error( $d ) ) {
			return $d;
		}
		$l = isset( $d['generateShortLink']['shortLink'] ) ? (string) $d['generateShortLink']['shortLink'] : '';
		return ( '' !== $l ) ? $l : new WP_Error( 'cdma_link', 'A Shopee não devolveu o link curto.' );
	}
}

if ( ! function_exists( 'cdma_ids_do_endereco' ) ) {
	function cdma_ids_do_endereco( $url ) {
		$url = (string) $url;
		if ( preg_match( '~/product/(\d+)/(\d+)~', $url, $m ) || preg_match( '~[.\-]i\.(\d+)\.(\d+)~', $url, $m ) || preg_match( '~shopee\.com\.br/[A-Za-z_\-]+/(\d{4,})/(\d{6,})~', $url, $m ) ) {
			return array( 'shop' => $m[1], 'item' => $m[2] );
		}
		return null;
	}
}

if ( ! function_exists( 'cdma_resolver' ) ) {
	/* Segue o link curto da Shopee até achar o número do item. Devolve [shop,item] ou null. */
	function cdma_resolver( $url ) {
		$url = (string) $url;
		for ( $i = 0; $i < 5; $i++ ) {
			$achou = cdma_ids_do_endereco( $url );
			if ( $achou ) {
				return $achou;
			}
			$r = wp_remote_get( $url, array(
				'timeout'             => 12,
				'redirection'         => 0,
				'limit_response_size' => 4096,
				'user-agent'          => 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36',
			) );
			if ( is_wp_error( $r ) ) {
				return null;
			}
			$destino = wp_remote_retrieve_header( $r, 'location' );
			if ( is_array( $destino ) ) {
				$destino = end( $destino );
			}
			$destino = (string) $destino;
			if ( '' === $destino ) {
				return null;
			}
			if ( 0 === strpos( $destino, '/' ) ) {
				$p       = wp_parse_url( $url );
				$destino = ( isset( $p['scheme'] ) ? $p['scheme'] : 'https' ) . '://' . ( isset( $p['host'] ) ? $p['host'] : 'shopee.com.br' ) . $destino;
			}
			$url = $destino;
		}
		return cdma_ids_do_endereco( $url );
	}
}

/* ---------- utilidades ---------- */

if ( ! function_exists( 'cdma_vendas_txt' ) ) {
	function cdma_vendas_txt( $n ) {
		$n = (int) $n;
		if ( $n <= 0 ) {
			return '';
		}
		if ( $n >= 1000 ) {
			return 'mais de ' . number_format( floor( $n / 1000 ), 0, ',', '.' ) . ' mil vendas';
		}
		return ( 1 === $n ) ? '1 venda' : $n . ' vendas';
	}
}

if ( ! function_exists( 'cdma_nota_com_vendas' ) ) {
	function cdma_nota_com_vendas( $nota, $vendas ) {
		$base = preg_replace( '~(?:^|\s·\s)(?:mais de [\d.]+ mil vendas|\d+ vendas?)$~u', '', (string) $nota );
		$base = trim( (string) $base );
		$v    = cdma_vendas_txt( $vendas );
		if ( '' === $v ) {
			return $base;
		}
		return ( '' === $base ) ? $v : $base . ' · ' . $v;
	}
}

if ( ! function_exists( 'cdma_registrar' ) ) {
	function cdma_registrar( $linhas ) {
		if ( ! $linhas ) {
			return;
		}
		$log = get_option( 'cdma_relatorio' );
		$log = is_array( $log ) ? $log : array();
		foreach ( (array) $linhas as $l ) {
			$log[] = array( time(), (string) $l );
		}
		if ( count( $log ) > 300 ) {
			$log = array_slice( $log, -300 );
		}
		update_option( 'cdma_relatorio', $log, false );
	}
}

if ( ! function_exists( 'cdma_produtos' ) ) {
	/* Ids das páginas de produto publicadas, da mais tempo sem conferir para a mais recente. */
	function cdma_produtos() {
		$ids = get_posts( array(
			'post_type'      => 'page',
			'post_status'    => 'publish',
			'posts_per_page' => -1,
			'fields'         => 'ids',
			'meta_key'       => CDMA_META,
			'no_found_rows'  => true,
		) );
		$ord = array();
		foreach ( $ids as $id ) {
			$ord[ $id ] = (int) get_post_meta( $id, 'cdma_visto', true );
		}
		asort( $ord );
		return array_keys( $ord );
	}
}

if ( ! function_exists( 'cdma_gravar_item' ) ) {
	function cdma_gravar_item( $id, $item ) {
		update_post_meta( $id, CDMA_META, wp_slash( wp_json_encode( $item, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES ) ) );
	}
}

/* ---------- o trabalho: um produto ---------- */

if ( ! function_exists( 'cdma_processar_produto' ) ) {
	/* Devolve [ 'eventos' => linhas, 'mudou' => bool, 'erro' => texto ou '' ]. */
	function cdma_processar_produto( $id, $gravar = true ) {
		$saida = array( 'eventos' => array(), 'mudou' => false, 'erro' => '' );
		$bruto = get_post_meta( $id, CDMA_META, true );
		$item  = is_string( $bruto ) ? json_decode( $bruto, true ) : null;
		if ( ! is_array( $item ) || empty( $item['ofertas'] ) || ! is_array( $item['ofertas'] ) ) {
			return $saida;
		}
		$nome   = get_the_title( $id );
		$hoje   = wp_date( 'Y-m-d' );
		$antes  = wp_json_encode( $item );
		$vivas  = 0;
		$foto   = '';
		foreach ( $item['ofertas'] as $k => $o ) {
			if ( ! is_array( $o ) || empty( $o['url'] ) || false === strpos( (string) $o['url'], 'shopee' ) ) {
				if ( is_array( $o ) && empty( $o['fora'] ) ) {
					$vivas++;
				}
				continue;
			}
			if ( empty( $o['item_id'] ) ) {
				$ids = cdma_resolver( $o['url'] );
				if ( $ids ) {
					$o['item_id'] = $ids['item'];
					$o['shop_id'] = $ids['shop'];
				}
			}
			if ( empty( $o['item_id'] ) ) {
				$saida['eventos'][] = $nome . ': não consegui ler o número do anúncio de ' . $o['url'];
				if ( empty( $o['fora'] ) ) {
					$vivas++;
				}
				$item['ofertas'][ $k ] = $o;
				continue;
			}
			$no = cdma_oferta_shopee( $o['item_id'] );
			if ( is_wp_error( $no ) ) {
				$saida['erro'] = $no->get_error_message();
				return $saida;
			}
			if ( ! $no ) {
				$o['falhas'] = isset( $o['falhas'] ) ? (int) $o['falhas'] + 1 : 1;
				if ( $o['falhas'] >= 2 && empty( $o['fora'] ) ) {
					$o['fora']          = $hoje;
					$saida['eventos'][] = $nome . ': a oferta de R$ ' . number_format( (float) $o['preco'], 2, ',', '.' ) . ' saiu do ar e foi escondida';
				}
				if ( empty( $o['fora'] ) ) {
					$vivas++;
				}
				$item['ofertas'][ $k ] = $o;
				continue;
			}
			$novo = isset( $no['priceMin'] ) ? (float) $no['priceMin'] : 0.0;
			if ( $novo > 0 ) {
				if ( abs( $novo - (float) $o['preco'] ) >= 0.005 ) {
					$saida['eventos'][] = $nome . ': preço de R$ ' . number_format( (float) $o['preco'], 2, ',', '.' ) . ' para R$ ' . number_format( $novo, 2, ',', '.' );
				}
				$o['preco'] = $novo;
				$o['visto'] = $hoje;
			}
			if ( ! empty( $o['fora'] ) ) {
				$saida['eventos'][] = $nome . ': uma oferta que estava fora voltou ao ar';
			}
			unset( $o['fora'], $o['falhas'] );
			if ( isset( $no['sales'] ) ) {
				$o['nota'] = cdma_nota_com_vendas( isset( $o['nota'] ) ? $o['nota'] : '', $no['sales'] );
			}
			if ( '' === $foto && ! empty( $no['imageUrl'] ) ) {
				$foto = (string) $no['imageUrl'];
			}
			$vivas++;
			$item['ofertas'][ $k ] = $o;
		}

		/* foto quebrada: troca pela foto do anúncio vivo */
		if ( ! empty( $item['img'] ) && '' !== $foto ) {
			$h = wp_remote_head( (string) $item['img'], array( 'timeout' => 8, 'redirection' => 3 ) );
			$c = is_wp_error( $h ) ? 0 : (int) wp_remote_retrieve_response_code( $h );
			if ( $c >= 400 ) {
				$item['img']        = $foto;
				$saida['eventos'][] = $nome . ': a foto estava quebrada e foi trocada pela do anúncio';
			}
		}

		/* sem nenhuma oferta: procura candidatos para a troca */
		$cand = get_option( 'cdma_candidatos' );
		$cand = is_array( $cand ) ? $cand : array();
		if ( 0 === $vivas ) {
			$achados = cdma_buscar( preg_replace( '~[:,(].*$~u', '', $nome ), 5 );
			if ( ! is_wp_error( $achados ) ) {
				$cand[ $id ] = array_slice( $achados, 0, 5 );
				if ( $gravar ) {
					update_option( 'cdma_candidatos', $cand, false );
				}
			}
			$saida['eventos'][] = $nome . ': ficou sem nenhuma oferta no ar; candidatos para troca na tela do atualizador';
		} elseif ( isset( $cand[ $id ] ) ) {
			unset( $cand[ $id ] );
			if ( $gravar ) {
				update_option( 'cdma_candidatos', $cand, false );
			}
		}

		$saida['mudou'] = ( wp_json_encode( $item ) !== $antes );
		if ( $gravar ) {
			if ( $saida['mudou'] ) {
				cdma_gravar_item( $id, $item );
			}
			update_post_meta( $id, 'cdma_visto', time() );
		}
		return $saida;
	}
}

/* ---------- links antigos da Shopee nas outras páginas ---------- */

if ( ! function_exists( 'cdma_conferir_avulsos' ) ) {
	function cdma_conferir_avulsos( $quantos, $gravar = true ) {
		$av = get_option( 'cdma_avulsos' );
		$av = is_array( $av ) ? $av : array();
		if ( ! $av ) {
			return array();
		}
		uasort( $av, function ( $a, $b ) {
			$x = isset( $a['t'] ) ? (int) $a['t'] : 0;
			$y = isset( $b['t'] ) ? (int) $b['t'] : 0;
			return $x - $y;
		} );
		$eventos = array();
		$n       = 0;
		foreach ( $av as $url => $d ) {
			if ( $n >= $quantos ) {
				break;
			}
			$n++;
			if ( empty( $d['item'] ) ) {
				$ids = cdma_resolver( $url );
				if ( $ids ) {
					$d['item'] = $ids['item'];
				}
			}
			$d['t'] = time();
			if ( empty( $d['item'] ) ) {
				$d['ok'] = '?';
			} else {
				$no = cdma_oferta_shopee( $d['item'] );
				if ( is_wp_error( $no ) ) {
					break;
				}
				if ( $no ) {
					$d['ok']     = 'sim';
					$d['falhas'] = 0;
				} else {
					$d['falhas'] = isset( $d['falhas'] ) ? (int) $d['falhas'] + 1 : 1;
					if ( $d['falhas'] >= 2 && ( ! isset( $d['ok'] ) || 'nao' !== $d['ok'] ) ) {
						$d['ok']   = 'nao';
						$eventos[] = 'Link antigo da Shopee sem anúncio no ar: ' . $url . ' (em ' . implode( ', ', array_slice( (array) $d['de'], 0, 3 ) ) . ')';
					}
				}
			}
			$av[ $url ] = $d;
		}
		if ( $gravar ) {
			update_option( 'cdma_avulsos', $av, false );
		}
		return $eventos;
	}
}

/* ---------- varredura dos links internos ---------- */

if ( ! function_exists( 'cdma_varrer_links' ) ) {
	function cdma_varrer_links( $quantas, $gravar = true ) {
		$todas = get_posts( array(
			'post_type'      => array( 'page', 'peca' ),
			'post_status'    => 'publish',
			'posts_per_page' => -1,
			'fields'         => 'ids',
			'orderby'        => 'ID',
			'order'          => 'ASC',
			'no_found_rows'  => true,
		) );
		if ( ! $todas ) {
			return array();
		}
		$cursor = (int) get_option( 'cdma_cursor_links', 0 );
		if ( $cursor >= count( $todas ) ) {
			$cursor = 0;
		}
		$fatia   = array_slice( $todas, $cursor, $quantas );
		$casa    = wp_parse_url( home_url( '/' ), PHP_URL_HOST );
		$estado  = get_option( 'cdma_links' );
		$estado  = is_array( $estado ) ? $estado : array();
		$avulsos = get_option( 'cdma_avulsos' );
		$avulsos = is_array( $avulsos ) ? $avulsos : array();
		$meus    = array();
		foreach ( cdma_produtos() as $pid ) {
			$it = json_decode( (string) get_post_meta( $pid, CDMA_META, true ), true );
			if ( is_array( $it ) && ! empty( $it['ofertas'] ) ) {
				foreach ( (array) $it['ofertas'] as $o ) {
					if ( ! empty( $o['url'] ) ) {
						$meus[ (string) $o['url'] ] = 1;
					}
				}
			}
		}
		$eventos = array();
		$checks  = 0;
		foreach ( $fatia as $pid ) {
			$de = wp_make_link_relative( get_permalink( $pid ) );
			$r  = wp_remote_get( add_query_arg( 'cdma', time(), get_permalink( $pid ) ), array( 'timeout' => 15, 'redirection' => 2 ) );
			if ( is_wp_error( $r ) ) {
				continue;
			}
			$html = (string) wp_remote_retrieve_body( $r );
			if ( ! preg_match_all( '~<a\s[^>]*href=["\']([^"\'#]+)~i', $html, $m ) ) {
				continue;
			}
			foreach ( array_unique( $m[1] ) as $h ) {
				$h = html_entity_decode( (string) $h, ENT_QUOTES );
				if ( 0 === strpos( $h, '/' ) && 0 !== strpos( $h, '//' ) ) {
					$h = home_url( $h );
				}
				$host = wp_parse_url( $h, PHP_URL_HOST );
				if ( ! $host ) {
					continue;
				}
				if ( 's.shopee.com.br' === $host ) {
					if ( ! isset( $meus[ $h ] ) ) {
						if ( ! isset( $avulsos[ $h ] ) ) {
							$avulsos[ $h ] = array( 'de' => array(), 't' => 0 );
						}
						if ( ! in_array( $de, (array) $avulsos[ $h ]['de'], true ) ) {
							$avulsos[ $h ]['de'][] = $de;
						}
					}
					continue;
				}
				if ( $host !== $casa && $host !== 'www.' . $casa ) {
					continue;
				}
				if ( preg_match( '~/wp-(admin|login|json)|/feed/?$|\?~', $h ) ) {
					continue;
				}
				$chave = untrailingslashit( $h );
				if ( isset( $estado[ $chave ] ) && ( time() - (int) $estado[ $chave ]['t'] ) < 6 * DAY_IN_SECONDS ) {
					if ( (int) $estado[ $chave ]['c'] >= 400 && ! in_array( $de, (array) $estado[ $chave ]['de'], true ) ) {
						$estado[ $chave ]['de'][] = $de;
					}
					continue;
				}
				$cod = 200;
				if ( untrailingslashit( home_url() ) !== $chave && ! url_to_postid( $h ) ) {
					if ( $checks >= 25 ) {
						continue;
					}
					$checks++;
					$t   = wp_remote_head( $h, array( 'timeout' => 10, 'redirection' => 0 ) );
					$cod = is_wp_error( $t ) ? 0 : (int) wp_remote_retrieve_response_code( $t );
					if ( 0 === $cod ) {
						continue;
					}
				}
				$era              = isset( $estado[ $chave ] ) ? (int) $estado[ $chave ]['c'] : 0;
				$estado[ $chave ] = array( 'c' => $cod, 't' => time(), 'de' => ( $cod >= 400 ? array( $de ) : array() ) );
				if ( $cod >= 400 && $era < 400 ) {
					$eventos[] = 'Link interno quebrado (' . $cod . '): ' . wp_make_link_relative( $h ) . ' na página ' . $de;
				}
			}
		}
		if ( $gravar ) {
			update_option( 'cdma_links', $estado, false );
			update_option( 'cdma_avulsos', $avulsos, false );
			update_option( 'cdma_cursor_links', $cursor + count( $fatia ), false );
		}
		return $eventos;
	}
}

/* ---------- a rodada ---------- */

if ( ! function_exists( 'cdma_rodar' ) ) {
	function cdma_rodar( $quantos = CDMA_LOTE, $gravar = true ) {
		$res = array( 'produtos' => 0, 'mudaram' => 0, 'eventos' => array(), 'erro' => '' );
		if ( get_transient( 'cdma_trava' ) ) {
			$res['erro'] = 'Já existe uma rodada em andamento.';
			return $res;
		}
		set_transient( 'cdma_trava', 1, 5 * MINUTE_IN_SECONDS );
		$inicio = microtime( true );
		if ( cdma_tem_credencial() ) {
			foreach ( array_slice( cdma_produtos(), 0, $quantos ) as $id ) {
				if ( ( microtime( true ) - $inicio ) > 40 ) {
					break;
				}
				$r = cdma_processar_produto( $id, $gravar );
				if ( '' !== $r['erro'] ) {
					$res['erro'] = $r['erro'];
					break;
				}
				$res['produtos']++;
				if ( $r['mudou'] ) {
					$res['mudaram']++;
				}
				$res['eventos'] = array_merge( $res['eventos'], $r['eventos'] );
			}
			if ( '' === $res['erro'] && ( microtime( true ) - $inicio ) < 40 ) {
				$res['eventos'] = array_merge( $res['eventos'], cdma_conferir_avulsos( 8, $gravar ) );
			}
		} else {
			$res['erro'] = 'AppID e senha da API ainda não foram gravados: preços e ofertas não foram conferidos.';
		}
		if ( ( microtime( true ) - $inicio ) < 45 ) {
			$res['eventos'] = array_merge( $res['eventos'], cdma_varrer_links( 12, $gravar ) );
		}
		if ( $gravar ) {
			$linhas = $res['eventos'];
			if ( '' !== $res['erro'] ) {
				$linhas[] = 'ERRO: ' . $res['erro'];
			}
			$linhas[] = 'Rodada: ' . $res['produtos'] . ' produtos conferidos, ' . $res['mudaram'] . ' atualizados.';
			cdma_registrar( $linhas );
			update_option( 'cdma_ultima', time(), false );
			if ( $res['mudaram'] > 0 && function_exists( 'cdm_casca_purgar_cache' ) ) {
				cdm_casca_purgar_cache();
			}
		}
		delete_transient( 'cdma_trava' );
		return $res;
	}
}

/* ---------- agenda: duas vezes por dia ---------- */

add_action( 'init', function () {
	if ( ! wp_next_scheduled( 'cdma_evento' ) ) {
		wp_schedule_event( time() + 1800, 'twicedaily', 'cdma_evento' );
	}
} );
add_action( 'cdma_evento', function () {
	cdma_rodar( CDMA_LOTE, true );
} );

/* ---------- troca com um clique ---------- */

if ( ! function_exists( 'cdma_trocar' ) ) {
	function cdma_trocar( $id, $indice ) {
		$cand = get_option( 'cdma_candidatos' );
		if ( ! is_array( $cand ) || empty( $cand[ $id ][ $indice ] ) ) {
			return new WP_Error( 'cdma_troca', 'Candidato não encontrado.' );
		}
		$c    = $cand[ $id ][ $indice ];
		$item = json_decode( (string) get_post_meta( $id, CDMA_META, true ), true );
		if ( ! is_array( $item ) || empty( $c['productLink'] ) ) {
			return new WP_Error( 'cdma_troca', 'Produto ou candidato sem dados.' );
		}
		$curto = cdma_link_curto( $c['productLink'] );
		if ( is_wp_error( $curto ) ) {
			return $curto;
		}
		$item['ofertas']   = isset( $item['ofertas'] ) && is_array( $item['ofertas'] ) ? $item['ofertas'] : array();
		$item['ofertas'][] = array(
			'loja'    => '',
			'mercado' => 'Shopee',
			'preco'   => (float) $c['priceMin'],
			'url'     => $curto,
			'visto'   => wp_date( 'Y-m-d' ),
			'nota'    => cdma_vendas_txt( isset( $c['sales'] ) ? $c['sales'] : 0 ),
			'item_id' => (string) $c['itemId'],
		);
		if ( ! empty( $c['imageUrl'] ) ) {
			$item['img'] = (string) $c['imageUrl'];
		}
		cdma_gravar_item( $id, $item );
		unset( $cand[ $id ] );
		update_option( 'cdma_candidatos', $cand, false );
		cdma_registrar( get_the_title( $id ) . ': oferta trocada por "' . ( isset( $c['productName'] ) ? $c['productName'] : '' ) . '"' );
		if ( function_exists( 'cdm_casca_purgar_cache' ) ) {
			cdm_casca_purgar_cache();
		}
		return true;
	}
}

/* ---------- rota REST (só administrador): estado, teste, simulação, rodada ---------- */

add_action( 'rest_api_init', function () {
	register_rest_route( 'clubedomosaico/v1', '/atualizador', array(
		'methods'             => array( 'GET', 'POST' ),
		'permission_callback' => function () {
			return current_user_can( 'manage_options' );
		},
		'callback'            => function ( $req ) {
			$acao = (string) $req->get_param( 'acao' );
			if ( 'resolver' === $acao ) {
				return array( 'ids' => cdma_resolver( (string) $req->get_param( 'url' ) ) );
			}
			if ( 'testar' === $acao ) {
				$r = cdma_buscar( 'pastilha de vidro', 1 );
				return is_wp_error( $r ) ? array( 'ok' => false, 'erro' => $r->get_error_message() ) : array( 'ok' => true, 'exemplo' => isset( $r[0]['productName'] ) ? $r[0]['productName'] : '' );
			}
			if ( 'simular' === $acao ) {
				return cdma_rodar( max( 1, (int) $req->get_param( 'n' ) ), false );
			}
			if ( 'rodar' === $acao ) {
				return cdma_rodar( max( 1, (int) $req->get_param( 'n' ) ), true );
			}
			if ( 'links' === $acao ) {
				return array( 'eventos' => cdma_varrer_links( max( 1, (int) $req->get_param( 'n' ) ), 'sim' === (string) $req->get_param( 'gravar' ) ) );
			}
			$av    = get_option( 'cdma_avulsos' );
			$links = get_option( 'cdma_links' );
			$ruins = array();
			foreach ( (array) $links as $u => $d ) {
				if ( isset( $d['c'] ) && (int) $d['c'] >= 400 ) {
					$ruins[ $u ] = $d;
				}
			}
			return array(
				'versao'     => CDMA_VERSAO,
				'credencial' => cdma_tem_credencial(),
				'produtos'   => count( cdma_produtos() ),
				'ultima'     => (int) get_option( 'cdma_ultima', 0 ),
				'proxima'    => (int) wp_next_scheduled( 'cdma_evento' ),
				'avulsos'    => is_array( $av ) ? count( $av ) : 0,
				'links'      => is_array( $links ) ? count( $links ) : 0,
				'quebrados'  => $ruins,
				'candidatos' => array_keys( (array) get_option( 'cdma_candidatos', array() ) ),
			);
		},
	) );
} );

/* ---------- tela: Ferramentas › Atualizador de ofertas ---------- */

add_action( 'admin_menu', function () {
	add_management_page( 'Atualizador de ofertas', 'Atualizador de ofertas', 'manage_options', 'cdma', 'cdma_tela' );
} );

if ( ! function_exists( 'cdma_voltar' ) ) {
	function cdma_voltar( $msg ) {
		set_transient( 'cdma_aviso_' . get_current_user_id(), (string) $msg, 120 );
		wp_safe_redirect( admin_url( 'tools.php?page=cdma' ) );
		exit;
	}
}

add_action( 'admin_post_cdma_salvar', function () {
	if ( ! current_user_can( 'manage_options' ) ) {
		wp_die( 'Sem permissão.' );
	}
	check_admin_referer( 'cdma_salvar' );
	$app = isset( $_POST['cdma_app_id'] ) ? preg_replace( '/\D/', '', (string) wp_unslash( $_POST['cdma_app_id'] ) ) : '';
	$sec = isset( $_POST['cdma_secret'] ) ? trim( (string) wp_unslash( $_POST['cdma_secret'] ) ) : '';
	if ( '' !== $app ) {
		update_option( 'cdma_app_id', $app, false );
	}
	if ( '' !== $sec ) {
		update_option( 'cdma_secret', $sec, false );
	}
	$t = cdma_buscar( 'pastilha de vidro', 1 );
	cdma_voltar( is_wp_error( $t ) ? 'Gravado, mas o teste de conexão falhou: ' . $t->get_error_message() : 'Gravado e conexão testada: a Shopee respondeu.' );
} );

add_action( 'admin_post_cdma_acao', function () {
	if ( ! current_user_can( 'manage_options' ) ) {
		wp_die( 'Sem permissão.' );
	}
	check_admin_referer( 'cdma_acao' );
	$acao = isset( $_POST['acao'] ) ? sanitize_key( wp_unslash( $_POST['acao'] ) ) : '';
	if ( 'testar' === $acao ) {
		$t = cdma_buscar( 'pastilha de vidro', 1 );
		cdma_voltar( is_wp_error( $t ) ? 'Teste de conexão falhou: ' . $t->get_error_message() : 'Conexão funcionando: a Shopee respondeu.' );
	}
	if ( 'rodar' === $acao || 'simular' === $acao ) {
		$r   = cdma_rodar( CDMA_LOTE, 'rodar' === $acao );
		$msg = ( 'rodar' === $acao ? 'Rodada feita: ' : 'Simulação (nada foi gravado): ' ) . $r['produtos'] . ' produtos conferidos, ' . $r['mudaram'] . ( 'rodar' === $acao ? ' atualizados.' : ' mudariam.' );
		if ( '' !== $r['erro'] ) {
			$msg .= ' Erro: ' . $r['erro'];
		}
		if ( $r['eventos'] ) {
			$msg .= ' | ' . implode( ' | ', array_slice( $r['eventos'], 0, 15 ) );
		}
		cdma_voltar( $msg );
	}
	if ( 'trocar' === $acao ) {
		$t = cdma_trocar( isset( $_POST['produto'] ) ? (int) $_POST['produto'] : 0, isset( $_POST['indice'] ) ? (int) $_POST['indice'] : -1 );
		cdma_voltar( is_wp_error( $t ) ? 'A troca falhou: ' . $t->get_error_message() : 'Oferta trocada e página atualizada.' );
	}
	cdma_voltar( 'Ação desconhecida.' );
} );

if ( ! function_exists( 'cdma_botao' ) ) {
	function cdma_botao( $acao, $rotulo, $extra = array(), $classe = 'button' ) {
		$h = '<form method="post" action="' . esc_url( admin_url( 'admin-post.php' ) ) . '" style="display:inline-block;margin:0 8px 8px 0">';
		$h .= '<input type="hidden" name="action" value="cdma_acao"><input type="hidden" name="acao" value="' . esc_attr( $acao ) . '">';
		foreach ( $extra as $k => $v ) {
			$h .= '<input type="hidden" name="' . esc_attr( $k ) . '" value="' . esc_attr( $v ) . '">';
		}
		$h .= wp_nonce_field( 'cdma_acao', '_wpnonce', true, false );
		$h .= '<button type="submit" class="' . esc_attr( $classe ) . '">' . esc_html( $rotulo ) . '</button></form>';
		return $h;
	}
}

if ( ! function_exists( 'cdma_tela' ) ) {
	function cdma_tela() {
		if ( ! current_user_can( 'manage_options' ) ) {
			return;
		}
		$aviso = get_transient( 'cdma_aviso_' . get_current_user_id() );
		if ( $aviso ) {
			delete_transient( 'cdma_aviso_' . get_current_user_id() );
		}
		$tem     = cdma_tem_credencial();
		$ultima  = (int) get_option( 'cdma_ultima', 0 );
		$proxima = (int) wp_next_scheduled( 'cdma_evento' );
		$prods   = cdma_produtos();
		$velhos  = 0;
		foreach ( $prods as $pid ) {
			if ( ( time() - (int) get_post_meta( $pid, 'cdma_visto', true ) ) > 7 * DAY_IN_SECONDS ) {
				$velhos++;
			}
		}

		echo '<div class="wrap"><h1>Atualizador de ofertas <small style="font-size:12px;color:#666">v' . esc_html( CDMA_VERSAO ) . '</small></h1>';
		if ( $aviso ) {
			echo '<div class="notice notice-info"><p>' . esc_html( $aviso ) . '</p></div>';
		}
		echo '<p>Duas vezes por dia, ' . (int) CDMA_LOTE . ' produtos por vez: relê preço, vendas e foto na Shopee, esconde oferta que saiu do ar, confere os links antigos e varre os links internos.</p>';
		echo '<table class="widefat striped" style="max-width:760px"><tbody>';
		echo '<tr><td>Conexão com a Shopee</td><td><strong>' . ( $tem ? 'AppID e senha gravados' : 'FALTA gravar o AppID e a senha' ) . '</strong></td></tr>';
		echo '<tr><td>Produtos acompanhados</td><td>' . count( $prods ) . ' (' . (int) $velhos . ' sem conferência há mais de 7 dias)</td></tr>';
		echo '<tr><td>Última rodada</td><td>' . ( $ultima ? esc_html( wp_date( 'd/m/Y H:i', $ultima ) ) : 'ainda não rodou' ) . '</td></tr>';
		echo '<tr><td>Próxima rodada</td><td>' . ( $proxima ? esc_html( wp_date( 'd/m/Y H:i', $proxima ) ) : 'não agendada' ) . '</td></tr>';
		echo '</tbody></table>';

		echo '<h2>Conexão</h2><form method="post" action="' . esc_url( admin_url( 'admin-post.php' ) ) . '">';
		echo '<input type="hidden" name="action" value="cdma_salvar">';
		wp_nonce_field( 'cdma_salvar' );
		echo '<p><label>AppID<br><input type="text" name="cdma_app_id" value="' . esc_attr( (string) get_option( 'cdma_app_id', '' ) ) . '" class="regular-text" autocomplete="off"></label></p>';
		echo '<p><label>Senha da API (Shopee Afiliados › Abrir API)<br><input type="password" name="cdma_secret" value="" class="regular-text" autocomplete="new-password" placeholder="' . ( '' !== (string) get_option( 'cdma_secret', '' ) ? 'já gravada; preencha só para trocar' : 'cole aqui' ) . '"></label></p>';
		echo '<p><button type="submit" class="button button-primary">Gravar e testar</button></p></form>';

		echo '<h2>Ações</h2><p>';
		echo cdma_botao( 'rodar', 'Rodar um lote agora', array(), 'button button-primary' );
		echo cdma_botao( 'simular', 'Simular um lote (não grava)' );
		echo cdma_botao( 'testar', 'Testar conexão' );
		echo '</p>';

		/* precisa de você */
		$cand = get_option( 'cdma_candidatos' );
		$cand = is_array( $cand ) ? $cand : array();
		echo '<h2>Produtos sem nenhuma oferta no ar</h2>';
		if ( ! $cand ) {
			echo '<p>Nenhum.</p>';
		}
		foreach ( $cand as $pid => $lista ) {
			echo '<h3><a href="' . esc_url( get_permalink( $pid ) ) . '" target="_blank">' . esc_html( get_the_title( $pid ) ) . '</a></h3>';
			if ( ! $lista ) {
				echo '<p>A busca não achou candidato.</p>';
				continue;
			}
			echo '<table class="widefat striped" style="max-width:980px"><thead><tr><th></th><th>Anúncio</th><th>Preço</th><th>Vendas</th><th>Comissão</th><th></th></tr></thead><tbody>';
			foreach ( $lista as $i => $c ) {
				echo '<tr><td>' . ( ! empty( $c['imageUrl'] ) ? '<img src="' . esc_url( $c['imageUrl'] ) . '" width="56" height="56" style="object-fit:cover">' : '' ) . '</td>';
				echo '<td><a href="' . esc_url( isset( $c['productLink'] ) ? $c['productLink'] : '' ) . '" target="_blank" rel="noopener">' . esc_html( isset( $c['productName'] ) ? $c['productName'] : '' ) . '</a><br><small>' . esc_html( isset( $c['shopName'] ) ? $c['shopName'] : '' ) . '</small></td>';
				echo '<td>R$ ' . esc_html( number_format( (float) ( isset( $c['priceMin'] ) ? $c['priceMin'] : 0 ), 2, ',', '.' ) ) . '</td>';
				echo '<td>' . (int) ( isset( $c['sales'] ) ? $c['sales'] : 0 ) . '</td>';
				echo '<td>' . esc_html( number_format( 100 * (float) ( isset( $c['commissionRate'] ) ? $c['commissionRate'] : 0 ), 0 ) ) . '%</td>';
				echo '<td>' . cdma_botao( 'trocar', 'Trocar por esta', array( 'produto' => $pid, 'indice' => $i ), 'button button-primary' ) . '</td></tr>';
			}
			echo '</tbody></table>';
		}

		$links = get_option( 'cdma_links' );
		echo '<h2>Links internos quebrados</h2>';
		$algum = false;
		foreach ( (array) $links as $u => $d ) {
			if ( isset( $d['c'] ) && (int) $d['c'] >= 400 ) {
				if ( ! $algum ) {
					echo '<table class="widefat striped" style="max-width:980px"><thead><tr><th>Endereço</th><th>Resposta</th><th>Aparece em</th></tr></thead><tbody>';
					$algum = true;
				}
				echo '<tr><td>' . esc_html( wp_make_link_relative( $u ) ) . '</td><td>' . (int) $d['c'] . '</td><td>' . esc_html( implode( ', ', array_slice( (array) $d['de'], 0, 6 ) ) ) . '</td></tr>';
			}
		}
		echo $algum ? '</tbody></table>' : '<p>Nenhum encontrado (' . ( is_array( $links ) ? count( $links ) : 0 ) . ' endereços conferidos até agora).</p>';

		$av = get_option( 'cdma_avulsos' );
		$av = is_array( $av ) ? $av : array();
		echo '<h2>Links antigos da Shopee nas outras páginas</h2>';
		$mortos = 0;
		$vistos = 0;
		foreach ( $av as $d ) {
			if ( ! empty( $d['t'] ) ) {
				$vistos++;
			}
			if ( isset( $d['ok'] ) && 'nao' === $d['ok'] ) {
				$mortos++;
			}
		}
		echo '<p>' . count( $av ) . ' links encontrados, ' . (int) $vistos . ' já conferidos, <strong>' . (int) $mortos . ' sem anúncio no ar</strong>.</p>';
		if ( $mortos ) {
			echo '<table class="widefat striped" style="max-width:980px"><thead><tr><th>Link</th><th>Aparece em</th></tr></thead><tbody>';
			foreach ( $av as $u => $d ) {
				if ( isset( $d['ok'] ) && 'nao' === $d['ok'] ) {
					echo '<tr><td>' . esc_html( $u ) . '</td><td>' . esc_html( implode( ', ', array_slice( (array) $d['de'], 0, 6 ) ) ) . '</td></tr>';
				}
			}
			echo '</tbody></table>';
		}

		$log = get_option( 'cdma_relatorio' );
		echo '<h2>O que aconteceu nas últimas rodadas</h2>';
		if ( ! is_array( $log ) || ! $log ) {
			echo '<p>Ainda sem registros.</p>';
		} else {
			echo '<table class="widefat striped" style="max-width:980px"><tbody>';
			foreach ( array_slice( array_reverse( $log ), 0, 80 ) as $l ) {
				echo '<tr><td style="white-space:nowrap">' . esc_html( wp_date( 'd/m H:i', (int) $l[0] ) ) . '</td><td>' . esc_html( (string) $l[1] ) . '</td></tr>';
			}
			echo '</tbody></table>';
		}
		echo '</div>';
	}
}
