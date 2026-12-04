<?php
/**
 * A TRAVA DA URL FRACA, MEDIDA NO CHAO — a secao 9-c da casca, que e a outra
 * metade da decisao de 29/10/2026 e a 14.1 do ARQUIPELAGO.md inteira.
 *
 *   php ferramentas/teste-url-fraca.php
 *
 * POR QUE ESTE ARQUIVO EXISTE, e a causa esta medida e nao suposta. A secao 9-b
 * da casca removeu em 29/10 os provedores de sitemap de autor e de taxonomia, e
 * fez certo. Mas remover do INVENTARIO nao e a URL deixar de EXISTIR: medido no
 * ar em 03/12/2026, a ilha servia em 200 um conjunto ILIMITADO de copias da
 * home (`/page/N/` para qualquer N, corpo identico byte a byte, com a canonica
 * apontando para `/N/`, que e 404), mais a categoria vazia e o arquivo de
 * autor — este ultimo PUBLICANDO O LOGIN da conta de administracao. A leitura
 * semanal de 02/12 media 41 URLs conhecidas pela propriedade contra 11 no
 * sitemap, com 10 em "Rastreada - nao indexada", numa ilha com
 * `primeira_indexacao: null`. A 14.1 e literal: "cada URL fraca gasta
 * orcamento que uma pagina boa precisaria".
 *
 * O QUE ESTA REGUA NAO E, dito primeiro: ela nao mede o ar. O veredito da 9-c e
 * um **404**, e 404 e indistinguivel de "a reescrita caiu" — o defeito que a
 * secao 29 desta ilha ja pagou SEIS vezes. Quem confere no ar le as URLs
 * COM o booleano `tem_cura_de_url_fraca` do `/casca` ao lado, e isso e o
 * `conferir-no-ar.py`. Aqui se mede a DECISAO, e por isso a regra inteira mora
 * numa funcao PURA sobre a consulta (`rodametria_casca_curar_url_fraca`): o que
 * nao se encena num WordPress se encena numa consulta fabricada.
 *
 * POR QUE PHP E NAO PYTHON — o mesmo motivo do `teste-cura-da-porta.php`: a
 * decisao mora em PHP, entao a regua CHAMA as funcoes de verdade. Regua em
 * Python sobre o texto do PHP conferiria a FORMA do codigo, nunca a decisao.
 *
 * OS MUNDOS, e cada um existe porque um desfecho DIFERENTE tem de sair:
 *
 *   A. pagina sem paginacao pedida                 -> PASSA
 *   B. `/page/N/` sem nada para paginar            -> 404 `paginacao inexistente`
 *   C. `/page/N/` com paginacao DE VERDADE         -> PASSA (o caso que a trava
 *      nao pode matar: e o que separa curadoria de censura)
 *   D. paginacao pedida exatamente igual a que existe -> PASSA (a borda)
 *   E. arquivo de categoria/etiqueta/taxonomia/autor/data VAZIO -> 404
 *   F. arquivo COM registro                        -> PASSA (o dia em que o
 *      bloco 5 trouxer artigo, a categoria dele nao pode virar 404)
 *   G. robots, sitemap e folha do sitemap          -> PASSAM, mesmo com
 *      paginacao absurda pedida. Sao as URLs da 29.2 e a trava de indexacao
 *      nao pode derrubar a porta que o Google usa. **O FEED SAIU DESTE MUNDO
 *      EM 03/12/2026 as 16h2xZ**: ele estava aqui de carona, e feed nao e
 *      porta do Google — e conteudo. Ver os mundos N a R.
 *   N. feed sem NADA para sindicar                 -> 301 `feed sem sindicacao`
 *      (36 URLs medidas no ar: 26 vazias e 10 servindo a COPIA INTEIRA da
 *      pagina pelo `/feed/rdf/`, que o nucleo serve ignorando
 *      `is_comment_feed`)
 *   O. feed COM post publicado                     -> PASSA (o dia do bloco 5)
 *   P. feed COM comentario aprovado                -> PASSA (`/comments/feed/`
 *      e o feed de quem comentou; as duas contas existem separadas por isso)
 *   Q. a acao do feed e um TERCEIRO desfecho, diferente dos dois antigos por
 *      medicao: nao 404 (soft 404 do cache), nao a home (o sinal das 10 copias
 *      consolida na pagina DELAS) e nao "para si sem a paginacao" (que devolve
 *      a propria URL fraca)
 *   R. feed de URL que NAO EXISTE                  -> 404 `feed de url que nao
 *      existe`. **Este mundo cobrava o CONTRARIO ate as 16h4xZ de 03/12/2026**,
 *      com a premissa suposta de que o nucleo ja respondia 404 ali. O portao de
 *      ar mediu: `/nao-existe-xyz-do-feed/` da 404 e
 *      `/nao-existe-xyz-do-feed/feed/` dava **200** com RSS vazio, para
 *      QUALQUER caminho. **E a causa levou TRES medicoes:** nao e o nucleo
 *      marcando 404 e servindo feed por cima — `WP::handle_404()` diz *"Don't
 *      404 for these queries either"* para `is_feed()`, logo feed NUNCA chega
 *      em 404. A URL resolve como SINGULAR com `get_queried_object()` NULL, e
 *      quem a deixava passar era a minha propria guarda de destino vazio. A
 *      pergunta certa e "a URL deste feed tem alvo?".
 *   H. busca interna                               -> PASSA (ja nasce
 *      `noindex` pelo nucleo, medido em 03/12 em `/?s=patinete`)
 *   I. consulta que ja e 404                       -> PASSA (nao se 404 duas
 *      vezes, e `/nao-existe/?paged=2` sai por aqui: redirecionar para
 *      `/nao-existe/` seria 301 para outro 404)
 *   M. O DESTINO DA PAGINACAO, e e o conserto de 03/12/2026 as 13h4xZ. A acao
 *      de `paginacao inexistente` era `404` e o 301 vinha do
 *      `redirect_canonical` do nucleo — que trata a forma de CAMINHO e NAO a
 *      forma de QUERY. Medido nas 11 URLs do sitemap as 13h2xZ: `page/99/` em
 *      301 e `?paged=99` em **404 servindo o `<title>` da pagina de verdade**,
 *      com N sem teto. Agora o destino e calculado por
 *      `rodametria_casca_url_sem_paginacao()`, igual nas duas formas — e o que
 *      autoriza nao herdar o do nucleo e que as duas respostas sao
 *      CONFRONTADAS aqui, caso por caso, na forma de caminho.
 *   J. consulta nula                               -> PASSA (nunca derruba por
 *      falta de estado)
 *   K. arquivo vazio E paginacao inexistente       -> um motivo SO, e o mesmo
 *      sempre: ordem deterministica, senao o log do defeito varia por acidente
 *   S. O CORPO DA PAGINA DE ERRO, e ele e a 9-e (03/12/2026 as 19h2xZ). Os
 *      mundos acima decidem o CODIGO da URL fraca; este decide o que o CORPO
 *      diz quando o codigo nao sobrevive. Medido no ar num caminho VIRGEM: o
 *      404 desta ilha serve 73.665 bytes com `max-image-preview:large` e
 *      **sem `noindex`** — e nesta hospedagem o mesmo corpo volta com **200**
 *      na segunda leitura anonima. Logo o corpo e o unico lugar onde a decisao
 *      de indexacao sobrevive ao cache. A funcao pura e
 *      `rodametria_casca_robots_do_erro()`, e o desfecho e `noindex, follow`
 *      — `follow` porque a pagina de erro serve o menu inteiro.
 */

$falhas     = array();
$afirmacoes = 0;
function afirma( $cond, $msg ) {
	global $falhas, $afirmacoes;
	$afirmacoes++;
	if ( ! $cond ) { $falhas[] = $msg; }
}

/** Carrega UMA funcao de um snippet, equilibrando chaves — o mesmo mecanismo do
 *  `teste-cura-da-porta.php` e do `teste-rotas.php`: o snippet inteiro registra
 *  filtros e rotas ao ser lido. */
function carregar_funcao( $src, $nome ) {
	$i = strpos( $src, "function $nome(" );
	if ( false === $i ) { return false; }
	$j = strpos( $src, '{', $i );
	$n = 0;
	for ( $k = $j; $k < strlen( $src ); $k++ ) {
		if ( '{' === $src[ $k ] ) { $n++; }
		elseif ( '}' === $src[ $k ] ) { $n--; if ( 0 === $n ) { break; } }
	}
	eval( substr( $src, $i, $k - $i + 1 ) );
	return true;
}

$RAIZ    = dirname( __DIR__ );
$MUTACAO = (string) getenv( 'RDM_FRACA_MUTACAO' );
$casca   = file_get_contents( $RAIZ . '/snippets/rodametria-casca.php' );

/* AS MUTACOES SAO FEITAS NA FONTE, antes do `eval`: e a unica forma de a trava
   ser refeita COM o defeito e exigir reprovacao. Trava que nunca falhou nao e
   trava, e o `bancada.py` desta ilha cobra as duas metades do veredito. */
$MUTACOES = array(
	'M1' => array(
		'de'    => "	if ( \$pedida > 1 && \$pedida > \$existem ) {",
		'para'  => "	if ( \$pedida > 1 && \$pedida >= \$existem ) {",
		'o_que' => 'a ULTIMA pagina da paginacao de verdade viraria 404 (mundo D, a borda)',
	),
	'M13' => array(
		'de'    => "	if ( \$pedido === \$certo ) {\n\t\treturn '';\n\t}",
		'para'  => "	if ( false ) {\n\t\treturn '';\n\t}",
		'o_que' => 'TODA pagina da ilha passaria a responder 301 para a PROPRIA URL — laco infinito nas 12, e a trava da 9-f matando a ilha em vez de curar a copia (mundo V)',
	),
	'M14' => array(
		'de'    => "	if ( 0 !== strcasecmp( \$pedido, \$certo ) ) {",
		'para'  => "	if ( 0 !== strcmp( \$pedido, \$certo ) ) {",
		'o_que' => 'a 9-f pararia de ver variacao de maiuscula: `/SOBRE/` volta a servir a copia de 200, e o conjunto de 2^n grafias volta inteiro (mundo T)',
	),
	'M15' => array(
		'de'    => "	return \$certo . ( '' !== \$query ? '?' . \$query : '' );",
		'para'  => "	return strtolower( \$pedido ) . ( '' !== \$query ? '?' . \$query : '' );",
		'o_que' => 'o destino passaria a ser ADIVINHADO por `strtolower()` em vez de lido do permalink — e num permalink de caixa mista isso e 301 para a propria URL pedida, que e laco (mundo W, a regua de seguranca do despacho)',
	),
	'M16' => array(
		'de'    => "	return \$certo . ( '' !== \$query ? '?' . \$query : '' );",
		'para'  => "	return \$certo;",
		'o_que' => 'o destino perderia a query — e com ela o `?v=` com que esta fabrica mede tudo (20.14) e os campos das tres ferramentas, onde maiuscula e DADO da pessoa (mundo U)',
	),
	'M17' => array(
		'de'    => "	if ( '' !== (string) \$caixa ) {\n\t\treturn 'caixa divergente';\n\t}",
		'para'  => "	if ( false ) {\n\t\treturn 'caixa divergente';\n\t}",
		'o_que' => 'a funcao pura da 9-f ficaria escrita e nao PENDURADA no guarda — portao ausente com cara de portao, que e o defeito que o mundo S ja nomeia no `wp_robots` (mundo X)',
	),
	'M2' => array(
		'de'    => "	if ( \$consulta->is_robots()\n\t\t|| \$consulta->get( 'sitemap' ) || \$consulta->get( 'sitemap-stylesheet' ) ) {\n\t\treturn '';\n\t}",
		'para'  => "	if ( false ) {\n\t\treturn '';\n\t}",
		'o_que' => 'as URLs da 29.2 entrariam na trava — o sitemap e o robots do Google viram 404',
	),
	/* AS QUATRO MUTACOES DA 9-d. A `is_feed()` SAIU da linha da M2 em 03/12 as
	   16h2xZ — ela estava lá de carona e nao e URL da 29.2 —, e as quatro abaixo
	   sao o que impede que ela volte, que a trava alcance feed de verdade, ou
	   que o desfecho dela seja herdado de um dos dois motivos antigos. */
	'M12' => array(
		'de'    => "		return rodametria_casca_feed_sem_sindicacao( \$posts, \$comentarios )\n\t\t\t? 'feed sem sindicacao' : '';",
		'para'  => "		return '';",
		'o_que' => 'o feed voltaria a passar de carona: as 36 URLs de feed desta ilha voltam a 200, 26 vazias e 10 servindo a copia inteira da pagina (mundo N)',
	),
	'M13' => array(
		'de'    => "	return 0 === (int) \$posts && 0 === (int) \$comentarios;",
		'para'  => "	return 0 === (int) \$posts;",
		'o_que' => 'o feed de comentarios seria redirecionado num site que TEM comentario aprovado e nenhum post — o `/comments/feed/` deixaria de existir para quem comentou (mundo P)',
	),
	'M14' => array(
		'de'    => "	return 0 === (int) \$posts && 0 === (int) \$comentarios;",
		'para'  => "	return 0 <= (int) \$posts && 0 <= (int) \$comentarios;",
		'o_que' => 'TODO feed viraria 301, inclusive o do dia em que o bloco 5 publicar o primeiro guia — a trava deixaria de ser curadoria e passaria a ser censura (mundo O)',
	),
	'M16' => array(
		'de'    => "		if ( \$consulta->is_404() || ( \$precisa_de_alvo && ! \$consulta->get_queried_object() ) ) {\n\t\t\treturn 'feed de url que nao existe';\n\t\t}",
		'para'  => "		if ( false ) {\n\t\t\treturn 'feed de url que nao existe';\n\t\t}",
		'o_que' => 'o feed de QUALQUER caminho inexistente voltaria a servir 200 com RSS vazio — conjunto ILIMITADO de URLs fracas, medido no ar em 03/12 as 16h4xZ e as 17h0xZ (mundo R)',
	),
	'M18' => array(
		'de'    => "		if ( \$consulta->is_404() || ( \$precisa_de_alvo && ! \$consulta->get_queried_object() ) ) {",
		'para'  => "		if ( \$consulta->is_404() ) {",
		'o_que' => 'voltaria a esperar o 404 do nucleo num feed, que o nucleo NUNCA faz — e e assim que /nao-existe/feed/ serviu 200 com RSS vazio da ORIGEM, medido com X-Server-Cache false (mundo R)',
	),
	'M19' => array(
		'de'    => "		\$precisa_de_alvo = \$consulta->is_singular() || \$consulta->is_category()\n\t\t\t|| \$consulta->is_tag() || \$consulta->is_tax() || \$consulta->is_author();",
		'para'  => "		\$precisa_de_alvo = true;",
		'o_que' => 'o feed da HOME e o `/comments/feed/` passariam a ser "URL que nao existe", porque eles nao tem objeto consultado — o alvo deles e o site (mundo R)',
	),
	'M17' => array(
		'de'    => "	if ( 'feed de url que nao existe' === \$motivo ) {\n\t\treturn '404';\n\t}",
		'para'  => "	if ( 'feed de url que nao existe' === \$motivo ) {\n\t\treturn 'redirecionar';\n\t}",
		'o_que' => 'um conjunto ilimitado de URLs inexistentes passaria a redirecionar para a HOME, que e o que o Google chama de soft 404 por redirecionamento (mundo R)',
	),
	'M15' => array(
		'de'    => "	if ( 'feed sem sindicacao' === \$motivo ) {\n\t\treturn 'redirecionar para a pagina do feed';\n\t}",
		'para'  => "	if ( 'feed sem sindicacao' === \$motivo ) {\n\t\treturn 'redirecionar';\n\t}",
		'o_que' => 'os 10 `/<pagina>/feed/rdf/` que carregam o corpo daquela pagina iriam para a HOME, jogando nela o peso de 10 paginas filhas (mundo Q)',
	),
	/* AS QUATRO MUTACOES DA 9-e. A decisao delas mora no CORPO e nao no codigo,
	   e por isso cada uma troca um pedaco diferente da mesma funcao pura: a
	   palavra que nao sai, a palavra que sai em pagina de verdade, o `follow`
	   virado em `nofollow`, e o filtro pendurado na condicao errada. */
	'M20' => array(
		'de'    => "	\$robots['noindex'] = true;",
		'para'  => "	\$robots['noindex'] = false;",
		'o_que' => 'a pagina de erro voltaria a sair SEM `noindex`, e o 200 que o cache repoe volta a ser indexavel em toda URL que nao existe (mundo S)',
	),
	'M21' => array(
		'de'    => "	if ( ! \$e_erro ) {\n\t\treturn \$robots;\n\t}",
		'para'  => "	if ( false ) {\n\t\treturn \$robots;\n\t}",
		'o_que' => 'as 11 paginas DE VERDADE sairiam `noindex` — matar a ilha inteira para curar uma URL fraca (mundo S)',
	),
	'M22' => array(
		'de'    => "	\$robots['follow']  = true;",
		'para'  => "	\$robots['nofollow'] = true;",
		'o_que' => 'a pagina de erro desperdicaria os unicos links bons que ela serve, que e o menu inteiro da ilha (mundo S)',
	),
	'M23' => array(
		'de'    => "	return rodametria_casca_robots_do_erro( \$robots, is_404() );",
		'para'  => "	return rodametria_casca_robots_do_erro( \$robots, is_search() );",
		'o_que' => 'o `noindex` iria para a BUSCA, que o nucleo ja marca, e nao para a pagina de erro, que e a unica cujo codigo o cache deste hospedeiro apaga (mundo S)',
	),
	'M3' => array(
		'de'    => "	return \$e_arquivo && 0 === (int) \$consulta->post_count;",
		'para'  => "	return \$e_arquivo && 0 <= (int) \$consulta->post_count;",
		'o_que' => 'arquivo COM registro viraria 404 (mundo F: a categoria do artigo do bloco 5)',
	),
	'M4' => array(
		'de'    => "	\$e_arquivo = \$consulta->is_category() || \$consulta->is_tag()\n\t\t|| \$consulta->is_tax() || \$consulta->is_author() || \$consulta->is_date();",
		'para'  => "	\$e_arquivo = \$consulta->is_category()\n\t\t|| \$consulta->is_tax() || \$consulta->is_author() || \$consulta->is_date();",
		'o_que' => 'arquivo de ETIQUETA vazio voltaria a ser servido em 200',
	),
	'M5' => array(
		'de'    => "		return 1 + (int) preg_match_all( '/<!--nextpage-->/', \$alvo->post_content );",
		'para'  => "		return (int) preg_match_all( '/<!--nextpage-->/', \$alvo->post_content );",
		'o_que' => 'N marcas de `<!--nextpage-->` dao N+1 pedacos: sem o +1, o ULTIMO pedaco de toda pagina paginada vira 404',
	),
	'M7' => array(
		'de'    => "	if ( 'arquivo vazio' === \$motivo ) {\n\t\treturn 'redirecionar';\n\t}",
		'para'  => "	if ( 'arquivo vazio' === \$motivo ) {\n\t\treturn '404';\n\t}",
		'o_que' => 'arquivo vazio voltaria ao 404 que o cache do hospedeiro converte em SOFT 404 — 200 com corpo de erro',
	),
	'M8' => array(
		'de'    => "	if ( 'paginacao inexistente' === \$motivo ) {\n\t\treturn 'redirecionar para si sem a paginacao';\n\t}",
		'para'  => "	if ( 'paginacao inexistente' === \$motivo ) {\n\t\treturn '404';\n\t}",
		'o_que' => 'a paginacao voltaria ao `404` que depende do `redirect_canonical` do nucleo — e o nucleo trata a forma de CAMINHO e NAO a de QUERY: e o defeito medido em 11 de 11 URLs em 03/12 as 13h2xZ (mundo M)',
	),
	'M9' => array(
		'de'    => "	return \$caminho . ( \$ficam ? '?' . implode( '&', \$ficam ) : '' );",
		'para'  => "	return \$caminho;",
		'o_que' => 'o destino perderia o RESTO da query — inclusive o `?v=` com que esta fabrica mede tudo (20.14), e com ele a afirmacao do portao de ar mediria outra URL (mundo M)',
	),
	'M10' => array(
		'de'    => "	if ( 'arquivo vazio' === \$motivo ) {\n\t\treturn 'redirecionar';\n\t}\n\t/* O FEED SEM SINDICACAO VAI PARA A PAGINA",
		'para'  => "	if ( 'arquivo vazio' === \$motivo ) {\n\t\treturn 'redirecionar para si sem a paginacao';\n\t}\n\t/* O FEED SEM SINDICACAO VAI PARA A PAGINA",
		'o_que' => 'arquivo vazio redirecionaria para SI em vez de para a home — e `/category/uncategorized/` para si mesma e a propria URL fraca de volta (mundo L)',
	),
	'M11' => array(
		'de'    => "	\$caminho = preg_replace( '#/page/\\d+/?\$#', '/', \$caminho );",
		'para'  => "	\$caminho = preg_replace( '#/page/\\d+/?\$#', '', \$caminho );",
		'o_que' => '`/veiculos/page/9/` daria destino `/veiculos` sem a barra final, que e outra URL — e `/page/9/` daria string vazia (mundo M)',
	),
	'M6' => array(
		'de'    => "	\$maior = \$paged > \$page ? \$paged : \$page;",
		'para'  => "	\$maior = \$paged;",
		'o_que' => 'a paginacao pedida por `page` (pagina singular com `<!--nextpage-->`) deixaria de ser vista, e `/page/N/` da home volta a 200',
	),
);

if ( '' !== $MUTACAO ) {
	if ( ! isset( $MUTACOES[ $MUTACAO ] ) ) { exit( 2 ); }
	$de = $MUTACOES[ $MUTACAO ]['de'];
	if ( false === strpos( $casca, $de ) ) { exit( 2 ); }
	$casca = str_replace( $de, $MUTACOES[ $MUTACAO ]['para'], $casca );
}

foreach ( array( 'rodametria_casca_pagina_pedida', 'rodametria_casca_paginas_que_existem',
	'rodametria_casca_arquivo_vazio', 'rodametria_casca_curar_url_fraca',
	'rodametria_casca_acao_da_url_fraca', 'rodametria_casca_url_sem_paginacao',
	'rodametria_casca_feed_sem_sindicacao',
	'rodametria_casca_caminho_da_caixa_certa',
	'rodametria_casca_robots_do_erro' ) as $f ) {
	if ( ! carregar_funcao( $casca, $f ) ) {
		echo "teste-url-fraca: a funcao $f nao existe na casca — a 9-c nao esta carregada\nREPROVADO\n";
		exit( 1 );
	}
}

/* ---------------------------------------------------------------------------
   A CONSULTA FABRICADA. Ela tem a forma que o guarda usa e nada mais: os
   `is_*()` que ele pergunta, `post_count`, `max_num_pages`, `get()` e
   `get_queried_object()`. Fabricar a consulta em vez de subir um WordPress e o
   que torna esta regua um comando sem rede.
   --------------------------------------------------------------------------- */
class ConsultaFabricada {
	public $post_count    = 0;
	public $max_num_pages = 0;
	private $flags;
	private $vars;
	private $alvo;

	public function __construct( $flags = array(), $vars = array(), $alvo = null ) {
		$this->flags = $flags;
		$this->vars  = $vars;
		$this->alvo  = $alvo;
	}
	private function f( $n ) { return ! empty( $this->flags[ $n ] ); }
	public function is_robots()  { return $this->f( 'robots' ); }
	public function is_feed()    { return $this->f( 'feed' ); }
	public function is_404()     { return $this->f( '404' ); }
	public function is_search()  { return $this->f( 'search' ); }
	public function is_category(){ return $this->f( 'category' ); }
	public function is_tag()     { return $this->f( 'tag' ); }
	public function is_tax()     { return $this->f( 'tax' ); }
	public function is_author()  { return $this->f( 'author' ); }
	public function is_date()    { return $this->f( 'date' ); }
	public function is_singular(){ return $this->f( 'singular' ); }
	public function get( $n ) { return isset( $this->vars[ $n ] ) ? $this->vars[ $n ] : ''; }
	public function get_queried_object() { return $this->alvo; }
}

/* `get_query_var()` e global no WordPress, e `rodametria_casca_pagina_pedida()`
   a chama. Aqui ela le o que cada mundo pendurou. */
$GLOBALS['QV'] = array();
function get_query_var( $n ) { return isset( $GLOBALS['QV'][ $n ] ) ? $GLOBALS['QV'][ $n ] : 0; }

function veredito( $consulta, $paged = 0, $page = 0, $posts = 0, $comentarios = 0, $caixa = '' ) {
	$GLOBALS['QV'] = array( 'paged' => $paged, 'page' => $page );
	return rodametria_casca_curar_url_fraca(
		$consulta,
		rodametria_casca_pagina_pedida(),
		rodametria_casca_paginas_que_existem( $consulta ),
		$posts,
		$comentarios,
		$caixa
	);
}

function pagina( $conteudo = '' ) {
	$o = new stdClass();
	$o->post_content = $conteudo;
	return $o;
}

/* --- a leitura da pagina pedida, antes de qualquer veredito ---------------- */
$GLOBALS['QV'] = array( 'paged' => 0, 'page' => 0 );
afirma( 1 === rodametria_casca_pagina_pedida(), 'sem paginacao pedida a pagina pedida tem de ser 1' );
$GLOBALS['QV'] = array( 'paged' => 7, 'page' => 0 );
afirma( 7 === rodametria_casca_pagina_pedida(), '`paged=7` tem de dar 7' );
$GLOBALS['QV'] = array( 'paged' => 0, 'page' => 3 );
afirma( 3 === rodametria_casca_pagina_pedida(), '`page=3` tem de dar 3 — e o nome que `/page/N/` usa em home ESTATICA, que e o caso desta ilha' );
$GLOBALS['QV'] = array( 'paged' => 2, 'page' => 5 );
afirma( 5 === rodametria_casca_pagina_pedida(), 'com os dois nomes preenchidos vale o MAIOR: ler so um e como a trava deixa de ver metade das URLs' );
$GLOBALS['QV'] = array( 'paged' => 1, 'page' => 1 );
afirma( 1 === rodametria_casca_pagina_pedida(), '`paged=1` nao e paginacao pedida' );

/* --- quantas paginas existem de verdade ----------------------------------- */
afirma( 1 === rodametria_casca_paginas_que_existem( null ), 'sem consulta, uma pagina' );
$lista = new ConsultaFabricada();
$lista->max_num_pages = 0;
afirma( 1 === rodametria_casca_paginas_que_existem( $lista ), 'listagem sem paginacao: UMA pagina, nunca zero — zero faria a borda do guarda depender de um numero que nao existe' );
$lista5 = new ConsultaFabricada();
$lista5->max_num_pages = 5;
afirma( 5 === rodametria_casca_paginas_que_existem( $lista5 ), 'listagem com `max_num_pages` 5 tem 5 paginas' );
$sing0 = new ConsultaFabricada( array( 'singular' => true ), array(), pagina( 'texto sem marca' ) );
afirma( 1 === rodametria_casca_paginas_que_existem( $sing0 ), 'pagina singular sem `<!--nextpage-->`: UMA pagina' );
$sing2 = new ConsultaFabricada( array( 'singular' => true ), array(), pagina( 'a<!--nextpage-->b<!--nextpage-->c' ) );
afirma( 3 === rodametria_casca_paginas_que_existem( $sing2 ), 'DUAS marcas de `<!--nextpage-->` dao TRES pedacos' );
$semalvo = new ConsultaFabricada( array( 'singular' => true ), array(), null );
afirma( 1 === rodametria_casca_paginas_que_existem( $semalvo ), 'singular sem objeto na consulta: UMA pagina, sem explodir' );

/* --- MUNDO A: pagina normal, nada pedido ---------------------------------- */
$home = new ConsultaFabricada( array( 'singular' => true ), array(), pagina( 'a home desta ilha' ) );
afirma( '' === veredito( $home ), 'MUNDO A: a home sem paginacao pedida tem de PASSAR' );

/* --- MUNDO B: `/page/N/` sem nada para paginar ---------------------------- */
afirma( 'paginacao inexistente' === veredito( $home, 0, 2 ),
	'MUNDO B: `/page/2/` na home, que nao tem pedaco nenhum, tem de ser 404 — e a copia ilimitada medida no ar em 03/12' );
afirma( 'paginacao inexistente' === veredito( $home, 99, 0 ),
	'MUNDO B: `/page/99/` tem de ser 404 pelo mesmo motivo, e o N nao tem teto' );
afirma( 'paginacao inexistente' === veredito( $lista, 3, 0 ),
	'MUNDO B: listagem sem paginacao pedindo a pagina 3 tem de ser 404' );

/* --- MUNDO C: paginacao DE VERDADE passa ---------------------------------- */
afirma( '' === veredito( $sing2, 0, 2 ),
	'MUNDO C: a pagina 2 de uma pagina com TRES pedacos tem de PASSAR — a trava que mata esta URL deixa de ser curadoria' );
afirma( '' === veredito( $lista5, 3, 0 ),
	'MUNDO C: a pagina 3 de uma listagem de 5 tem de PASSAR' );

/* --- MUNDO D: a borda, pedida == existem ---------------------------------- */
afirma( '' === veredito( $sing2, 0, 3 ),
	'MUNDO D: o ULTIMO pedaco (3 de 3) tem de PASSAR — e a borda que separa `>` de `>=`' );
afirma( '' === veredito( $lista5, 5, 0 ),
	'MUNDO D: a ULTIMA pagina da listagem (5 de 5) tem de PASSAR' );
afirma( 'paginacao inexistente' === veredito( $sing2, 0, 4 ),
	'MUNDO D: o pedaco 4 de 3 tem de ser 404 — o outro lado da mesma borda' );

/* --- MUNDO E: arquivo vazio ----------------------------------------------- */
foreach ( array( 'category' => 'categoria', 'tag' => 'etiqueta', 'tax' => 'taxonomia',
	'author' => 'autor', 'date' => 'data' ) as $flag => $nome ) {
	$arq = new ConsultaFabricada( array( $flag => true ) );
	$arq->post_count = 0;
	afirma( 'arquivo vazio' === veredito( $arq ),
		"MUNDO E: arquivo de $nome com ZERO registro tem de ser 404 (14.1: quase sempre nao deveria existir)" );
}

/* --- MUNDO F: arquivo COM registro passa ---------------------------------- */
foreach ( array( 'category' => 'categoria', 'tag' => 'etiqueta', 'tax' => 'taxonomia',
	'author' => 'autor', 'date' => 'data' ) as $flag => $nome ) {
	$arq = new ConsultaFabricada( array( $flag => true ) );
	$arq->post_count = 4;
	afirma( '' === veredito( $arq ),
		"MUNDO F: arquivo de $nome COM registro tem de PASSAR — no dia em que o bloco 5 trouxer artigo, a categoria dele nao pode virar 404" );
}

/* --- MUNDO G: as URLs da 29.2 saem do guarda ------------------------------
   O FEED SAIU DESTE MUNDO EM 03/12/2026 as 16h2xZ, e saiu por medicao: ele
   estava aqui de carona, pela frase da 9-c que o chamava de URL da 29.2 junto
   com o sitemap e o robots. Feed nao e porta do Google: e conteudo, e nesta
   ilha ele serve 36 URLs em 200 sem um item util. O feed vive agora nos mundos
   N a Q, onde o que decide e a SINDICACAO e nao o `is_feed()`. */
$robots = new ConsultaFabricada( array( 'robots' => true ) );
afirma( '' === veredito( $robots, 9, 0 ), 'MUNDO G: `/robots.txt` PASSA (29.2)' );
$sitemap = new ConsultaFabricada( array(), array( 'sitemap' => 'posts' ) );
afirma( '' === veredito( $sitemap, 9, 0 ), 'MUNDO G: `/wp-sitemap.xml` PASSA (29.2) — e o sitemap E paginado por `paged`, logo sem esta saida a trava mataria o inventario do Google' );
$folha = new ConsultaFabricada( array(), array( 'sitemap-stylesheet' => 'sitemap' ) );
afirma( '' === veredito( $folha, 9, 0 ), 'MUNDO G: a folha de estilo do sitemap PASSA' );

/* --- MUNDO H: busca interna ---------------------------------------------- */
$busca = new ConsultaFabricada( array( 'search' => true ) );
$busca->post_count = 0;
afirma( '' === veredito( $busca, 7, 0 ),
	'MUNDO H: a busca interna PASSA — ela ja nasce `noindex` pelo nucleo, medido em 03/12 em `/?s=patinete`' );

/* --- MUNDO I: ja e 404 ---------------------------------------------------- */
$morta = new ConsultaFabricada( array( '404' => true ) );
afirma( '' === veredito( $morta, 5, 0 ),
	'MUNDO I: consulta que ja e 404 nao vira 404 de novo — e `/nao-existe-xyz/?paged=2` sai por esta linha: um 301 para `/nao-existe-xyz/` seria 301 para outro 404, corrente que nao termina em 200' );

/* --- MUNDO N: FEED SEM NADA PARA SINDICAR (9-d) ---------------------------
   Medido no ar em 03/12/2026 as 16h2xZ: 36 URLs de feed em 200, nenhuma no
   sitemap — 26 com ZERO item e 10 (`/<pagina>/feed/rdf/`) com UM item que e a
   COPIA INTEIRA daquela pagina, de 5.813 a 22.586 bytes, porque
   `do_feed_rdf()` do nucleo nao honra `is_comment_feed`. As duas contas que
   decidem sairam do REST na mesma passada: `/wp-json/wp/v2/posts` e
   `/wp-json/wp/v2/comments` devolveram `X-WP-Total: 0` as duas. */
$feed_global = new ConsultaFabricada( array( 'feed' => true ) );
$feed_global->post_count = 0;
afirma( 'feed sem sindicacao' === veredito( $feed_global, 0, 0, 0, 0 ),
	'MUNDO N: feed com ZERO post e ZERO comentario tem de sair do 200 — sao as 26 URLs vazias medidas no ar' );
$feed_copia = new ConsultaFabricada( array( 'feed' => true, 'singular' => true ), array(), pagina( 'o corpo inteiro da pagina' ) );
$feed_copia->post_count = 1;
afirma( 'feed sem sindicacao' === veredito( $feed_copia, 0, 0, 0, 0 ),
	'MUNDO N: o feed de pagina singular com `post_count` 1 TAMBEM sai — e exatamente aqui que ler a consulta em vez do site deixaria passar as 10 copias de pagina do `/feed/rdf/`' );
$feed_vazio_arq = new ConsultaFabricada( array( 'feed' => true, 'author' => true ), array(), pagina( 'o autor existe e nao tem post' ) );
$feed_vazio_arq->post_count = 0;
afirma( 'feed sem sindicacao' === veredito( $feed_vazio_arq, 9, 0, 0, 0 ),
	'MUNDO N: feed de arquivo COM alvo e sem post, com paginacao absurda pedida, da UM motivo so, e o do feed — motivo que varia por acidente e log que nao se compara (mesma razao do mundo K)' );

/* --- MUNDO O: FEED COM POST PASSA INTACTO --------------------------------- */
afirma( '' === veredito( $feed_global, 0, 0, 1, 0 ),
	'MUNDO O: com UM post publicado o feed tem de PASSAR — no dia em que o bloco 5 trouxer o primeiro guia, `/feed/` volta sozinho e sem gesto, e e por isso que a condicao e "sem sindicacao" e nao "e feed"' );
afirma( '' === veredito( $feed_copia, 0, 0, 40, 0 ),
	'MUNDO O: o feed de pagina singular tambem volta quando a ilha tem post — a trava nao pode sobreviver ao motivo dela' );

/* --- MUNDO P: FEED COM COMENTARIO APROVADO PASSA -------------------------- */
afirma( '' === veredito( $feed_global, 0, 0, 0, 1 ),
	'MUNDO P: com UM comentario aprovado e ZERO post o feed tem de PASSAR — `/comments/feed/` e o feed de quem comentou, e as duas contas existem separadas por isso' );
afirma( 'feed sem sindicacao' === veredito( $feed_global, 0, 0, 0, 0 ),
	'MUNDO P: e o outro lado da mesma borda — as DUAS contas em zero e o unico mundo em que o feed sai' );
afirma( rodametria_casca_feed_sem_sindicacao( 0, 0 ) === true,
	'MUNDO P: a funcao pura da 9-d devolve `true` so com as duas contas em zero' );
foreach ( array( array( 1, 0 ), array( 0, 1 ), array( 1, 1 ), array( 40, 7 ) ) as $par ) {
	afirma( false === rodametria_casca_feed_sem_sindicacao( $par[0], $par[1] ),
		sprintf( 'MUNDO P: com %d post(s) e %d comentario(s) ha o que sindicar', $par[0], $par[1] ) );
}

/* --- MUNDO Q: A ACAO DO FEED E UM TERCEIRO DESFECHO ----------------------- */
$acao_feed = rodametria_casca_acao_da_url_fraca( 'feed sem sindicacao' );
afirma( 'redirecionar para a pagina do feed' === $acao_feed,
	'MUNDO Q: a acao do feed sem sindicacao tem de ser `redirecionar para a pagina do feed`, deu ' . var_export( $acao_feed, true ) );
afirma( '404' !== $acao_feed,
	'MUNDO Q: `404` esta proibido aqui pelo achado das 11h1xZ de 03/12 — o cache deste hospedeiro guarda HTML e repoe com 200, e soft 404 vale igual para XML' );
afirma( 'redirecionar' !== $acao_feed,
	'MUNDO Q: `redirecionar` manda para a HOME, e `/veiculos/moto-eletrica/feed/rdf/` carrega o corpo DAQUELA pagina — o sinal consolida nela, nunca na home' );
afirma( 'redirecionar para si sem a paginacao' !== $acao_feed,
	'MUNDO Q: tirar a paginacao de `/veiculos/feed/` devolve `/veiculos/feed/`, que e a propria URL fraca de volta — o defeito que a M10 cobra no arquivo vazio' );
afirma( 4 === count( array_unique( array(
		rodametria_casca_acao_da_url_fraca( 'arquivo vazio' ),
		rodametria_casca_acao_da_url_fraca( 'paginacao inexistente' ),
		rodametria_casca_acao_da_url_fraca( 'feed de url que nao existe' ),
		$acao_feed ) ) ),
	'MUNDO Q: os QUATRO motivos tem de ter QUATRO acoes diferentes — e a trava contra alguem "simplificar" os quatro num desfecho so' );

/* --- MUNDO R: O FEED DE URL QUE NAO EXISTE, E ELE E A CORRECAO DA PROPRIA
   9-d, 20 MINUTOS DEPOIS DE ELA SER ESCRITA --------------------------------
   A primeira versao deste mundo cobrava que `/nao-existe-xyz/feed/` PASSASSE,
   com a justificativa de que "ja e 404 pelo nucleo". **A premissa era suposta e
   o ar a desmentiu**, e quem perguntou foi o portao de ar desta mesma passada,
   as 16h4xZ, depois do desembarque da revisao 164:

     `/nao-existe-xyz-do-feed/`      -> 404 (a pagina HTML, correta)
     `/nao-existe-xyz-do-feed/feed/` -> **200**, 765 bytes de RSS com
                                        `<title>Comentarios sobre </title>`
                                        vazio e ZERO item
     `/outro-inexistente-999/feed/`  -> **200**, igual, e o caminho e livre

   O nucleo marca a consulta como 404 e SERVE O FEED COM 200 POR CIMA, porque o
   `template_loader` entrega feed antes de olhar o 404. Logo a linha do
   `is_404()` acima do feed fazia o guarda sair calado num conjunto ILIMITADO de
   feeds vazios em 200 — pior que as 36 URLs que a 9-d conserta, porque aquelas
   sao 36 e estas sao o espaco inteiro de URLs do dominio. */
/* A FORMA QUE O AR DE VERDADE TEM, E ELA E A TERCEIRA MEDICAO DESTE MESMO
   DEFEITO: `/nao-existe/feed/` resolve como SINGULAR, com `get_queried_object()`
   em `null`, e `is_404()` em **false** — porque `WP::handle_404()` do nucleo diz,
   com todas as letras, *"Don't 404 for these queries either"* para
   `is_home() || is_search() || is_feed()`. Feed NUNCA chega em 404 pelo nucleo. */
$feed_sem_alvo = new ConsultaFabricada( array( 'feed' => true, 'singular' => true ), array(), null );
$feed_sem_alvo->post_count = 0;
afirma( 'feed de url que nao existe' === veredito( $feed_sem_alvo, 0, 0, 0, 0 ),
	'MUNDO R: feed SINGULAR sem alvo e a forma real de `/nao-existe/feed/` — `is_404()` e FALSE ali pelo nucleo, e esperar o 404 dele foi a segunda causa errada desta passada' );
foreach ( array( 'category', 'tag', 'tax', 'author' ) as $flag ) {
	$f = new ConsultaFabricada( array( 'feed' => true, $flag => true ), array(), null );
	afirma( 'feed de url que nao existe' === veredito( $f, 0, 0, 0, 0 ),
		"MUNDO R: feed de $flag sem alvo tambem nao existe — a mesma URL inventada pela forma de arquivo" );
}
afirma( 'feed sem sindicacao' === veredito( new ConsultaFabricada( array( 'feed' => true ) ), 0, 0, 0, 0 ),
	'MUNDO R: o feed da HOME e o de COMENTARIOS nao precisam de alvo — o alvo deles e o site, e cobrar alvo ali mataria `/feed/` e `/comments/feed/`' );
$feed_morto = new ConsultaFabricada( array( 'feed' => true, '404' => true ) );
$feed_morto->post_count = 0;
afirma( 'feed de url que nao existe' === veredito( $feed_morto, 0, 0, 0, 0 ),
	'MUNDO R: e o `is_404()` fica de CINTO — se um dia o nucleo mudar de ideia, o veredito nao depende so da minha leitura dele' );
afirma( '404' === rodametria_casca_acao_da_url_fraca( 'feed de url que nao existe' ),
	'MUNDO R: o desfecho e o 404 que a consulta JA e, nunca redirecionamento — para a pagina daria 301 para um 404, e para a home daria soft 404 por redirecionamento num conjunto ilimitado de URLs' );
afirma( 'feed de url que nao existe' === veredito( $feed_morto, 0, 0, 40, 7 ),
	'MUNDO R: a URL que nao existe nao passa a existir porque a ilha ganhou post e comentario — este veredito e INDEPENDENTE das duas contas, e e por isso que ele vem antes delas' );
$nao_feed_morto = new ConsultaFabricada( array( '404' => true ) );
afirma( '' === veredito( $nao_feed_morto, 5, 0, 0, 0 ),
	'MUNDO R: consulta em 404 que NAO e feed continua passando — `/nao-existe-xyz/?paged=2` sai por aquela linha, e mover o feed para cima dela nao podia trocar esse veredito (mundo I)' );

/* --- a trava das DUAS marcas do feed no desfecho 404 ----------------------
   Medido no ar as 17h4xZ de 03/12/2026, a QUARTA medicao do mesmo defeito: com
   `set_404()` sozinho o codigo virou 404 e o CORPO continuou sendo RSS, 917
   bytes, `Content-Type: application/rss+xml`, na origem e num caminho virgem.
   Codigo certo com corpo de feed e a metade pior do conserto, porque o cache
   deste hospedeiro guarda CORPO — e e assim que um 404 vira soft 404 aqui. */
afirma( false !== strpos( $casca, "\t\t\$wp_query->is_feed         = false;\n\t\t\$wp_query->is_comment_feed = false;\n\t\t\$wp_query->set_404();" ),
	'o desfecho 404 tem de apagar `is_feed` e `is_comment_feed` ANTES do `set_404()`: medido no ar, `set_404()` sozinho devolveu 404 com 917 bytes de RSS no corpo neste WordPress (7.1.5)' );
afirma( 2 === preg_match_all( '/\$wp_query->is_comment_feed = false;/', $casca ),
	'as duas marcas saem ANTES e DEPOIS do `set_404()`: ele reinicia as marcas, e apagar so antes deixaria o desfecho na mao do que o `init_query_flags()` faz ou nao faz' );

/* --- a trava do anuncio no <head>, e ela e a outra metade da 9-d ---------- */
afirma( false !== strpos( $casca, "remove_action( 'wp_head', 'feed_links', 2 );" )
	&& false !== strpos( $casca, "remove_action( 'wp_head', 'feed_links_extra', 3 );" ),
	'a casca tem de PARAR DE ANUNCIAR o feed no `<head>` enquanto nao houver o que sindicar: as 11 paginas traziam `<link rel="alternate" type="application/rss+xml">` para `/feed/` e `/comments/feed/`, e esse e o caminho de descoberta das URLs que o guarda redireciona' );
afirma( false !== strpos( $casca, "	if ( ! rodametria_casca_feed_sem_sindicacao( \$posts, \$comentarios ) ) {\n\t\treturn;\n\t}" ),
	'o anuncio no `<head>` tem de usar a MESMA funcao pura do guarda — duas contas do mesmo numero e o defeito que a 20.7 nomeia, e aqui elas divergiriam no dia em que o bloco 5 publicasse o primeiro guia' );
afirma( false !== strpos( $casca, "'tem_cura_de_feed_sem_sindicacao' => function_exists( 'rodametria_casca_feed_sem_sindicacao' )" ),
	'o `/casca` tem de publicar `tem_cura_de_feed_sem_sindicacao`: o veredito da 9-d e um 301, e 301 sozinho nao distingue o conserto de um redirecionamento qualquer do hospedeiro' );

/* --- MUNDO M: O DESTINO DA PAGINACAO — o conserto de 03/12 as 13h4xZ -------
   A acao deste motivo era `404`, e o 301 que a tela servia vinha do
   `redirect_canonical` do nucleo. Medido nas 11 URLs do sitemap as 13h2xZ: o
   nucleo faz isso para a forma de CAMINHO e NAO para a forma de QUERY —
   `page/99/` em 301 e `?paged=99` em 404 servindo o `<title>` da pagina de
   verdade, com N sem teto. Desfecho que depende da FORMA da URL nao e desfecho:
   e duas contas do mesmo numero (20.7). */
$acao_pag = rodametria_casca_acao_da_url_fraca( 'paginacao inexistente' );
afirma( 'redirecionar para si sem a paginacao' === $acao_pag,
	'MUNDO M: a acao da paginacao inexistente tem de ser `redirecionar para si sem a paginacao`, deu ' . var_export( $acao_pag, true ) );
afirma( '404' !== $acao_pag,
	'MUNDO M: `404` era o desfecho antigo, e ele dependia do `redirect_canonical` do nucleo, que trata o CAMINHO e nao a QUERY — foi assim que 11 de 11 URLs serviram `?paged=N` em 404 com o titulo da pagina de verdade' );
afirma( 'redirecionar' !== $acao_pag,
	'MUNDO M: `redirecionar` manda para a HOME — `/veiculos/?paged=9` tem de voltar para `/veiculos/`, e 301 para o lugar errado tambem responde 301' );

/* E O DESTINO, funcao pura sobre texto. As DUAS formas saem, e o RESTO da query
   fica — inclusive o `?v=` com que esta fabrica mede tudo (20.14). As quatro
   primeiras linhas de CAMINHO sao o CONFRONTO com o nucleo: e o que autoriza
   esta funcao a substituir o `redirect_canonical` em vez de so o imitar. */
foreach ( array(
	array( '/page/99/',                  '/',                    'CONFRONTO: o nucleo devolvia `/` para esta, medido no ar em 03/12 as 10h4xZ' ),
	array( '/veiculos/page/99/',         '/veiculos/',           'CONFRONTO: o nucleo devolvia `/veiculos/`, nunca `/` — a pagina CERTA' ),
	array( '/page/99/?v=1',              '/?v=1',                'CONFRONTO: o nucleo preservava o `?v=` da quebra de cache' ),
	array( '/page/99',                   '/',                    'sem a barra final tambem' ),
	array( '/?paged=99',                 '/',                    'a home paginada por query — a forma que servia 404' ),
	array( '/?paged=99&v=123',           '/?v=123',              'o `?v=` tem de SOBREVIVER, senao o portao de ar mede outra URL' ),
	array( '/veiculos/?paged=99&v=1',    '/veiculos/?v=1',       'a pagina filha volta para SI, nunca para a home' ),
	array( '/veiculos/?page=3',          '/veiculos/',           'a forma por `page` tambem sai' ),
	array( '/?paged=2&page=3&v=9',       '/?v=9',                'os DOIS nomes saem na mesma URL' ),
	array( '/veiculos/',                 '/veiculos/',           'quem nao pediu paginacao sai intacto — a funcao e idempotente' ),
	array( '/?s=patinete&paged=2',       '/?s=patinete',         'o termo da busca interna nao pode ser perdido' ),
) as $caso ) {
	list( $uri, $esperado, $oque ) = $caso;
	$deu = rodametria_casca_url_sem_paginacao( $uri );
	afirma( $esperado === $deu,
		sprintf( 'MUNDO M: `%s` tinha de virar `%s` e virou `%s` — %s', $uri, $esperado, $deu, $oque ) );
}
afirma( '' !== rodametria_casca_url_sem_paginacao( '/page/2/' ),
	'MUNDO M: o destino NUNCA pode ser string vazia — 301 para string vazia e 301 para o lugar nenhum' );

/* --- MUNDO J: consulta nula ---------------------------------------------- */
afirma( '' === veredito( null, 5, 0 ), 'MUNDO J: sem consulta o guarda se cala — trava de indexacao nunca derruba pagina por falta de estado' );

/* --- MUNDO K: ordem deterministica -------------------------------------- */
$ambos = new ConsultaFabricada( array( 'category' => true ) );
$ambos->post_count = 0;
afirma( 'arquivo vazio' === veredito( $ambos, 4, 0 ),
	'MUNDO K: arquivo vazio E paginacao inexistente dao UM motivo so, e sempre o mesmo — motivo que varia por acidente e log que nao se compara' );

/* --- MUNDO L: A ACAO DE CADA MOTIVO, E ELA E A SEGUNDA CORRECAO DO DIA ----
   O arquivo vazio em 404 virou SOFT 404 no ar — 200 com o corpo da pagina de
   erro, porque o cache de pagina do hospedeiro guarda HTML e o repoe com 200.
   Entao arquivo vazio REDIRECIONA e paginacao inexistente fica em 404. Estas
   quatro afirmacoes sao o que impede a proxima passada de "simplificar" os
   dois motivos num desfecho so. */
afirma( 'redirecionar' === rodametria_casca_acao_da_url_fraca( 'arquivo vazio' ),
	'MUNDO L: arquivo vazio tem de REDIRECIONAR, nunca 404 — 404 ali virou 200 com corpo de erro no ar, medido em 03/12 as 11h1xZ' );
afirma( 'redirecionar para si sem a paginacao' === rodametria_casca_acao_da_url_fraca( 'paginacao inexistente' ),
	'MUNDO L: paginacao inexistente redireciona para SI SEM a paginacao — e o desfecho e DIFERENTE do arquivo vazio, que vai para a home: `/veiculos/?paged=9` nao pode cair em `/`' );
afirma( rodametria_casca_acao_da_url_fraca( 'arquivo vazio' ) !== rodametria_casca_acao_da_url_fraca( 'paginacao inexistente' ),
	'MUNDO L: os DOIS motivos tem de continuar com acoes DIFERENTES — e a trava contra alguem "simplificar" os dois num desfecho so' );
afirma( '' === rodametria_casca_acao_da_url_fraca( '' ),
	'MUNDO L: sem motivo, nenhuma acao' );
afirma( '' === rodametria_casca_acao_da_url_fraca( 'motivo que nao existe' ),
	'MUNDO L: motivo desconhecido nao age — desfecho novo tem de ser escrito, nunca herdado por acidente' );

/* --- MUNDO S: O CORPO DA PAGINA DE ERRO, E A 9-e ------------------------
   Os mundos acima decidem o CODIGO. Este decide o que o CORPO diz quando o
   codigo nao sobrevive: nesta hospedagem todo 404 volta em 200 na segunda
   leitura anonima, com o MESMO corpo (73.665 bytes, medido nas duas pontas em
   03/12 as 18h2xZ e as 19h2xZ). Entao `noindex` no corpo e a unica decisao de
   indexacao que atravessa o cache. */
$com_nucleo = array( 'max-image-preview' => 'large' );

$erro = rodametria_casca_robots_do_erro( $com_nucleo, true );
afirma( isset( $erro['noindex'] ) && true === $erro['noindex'],
	'MUNDO S: a pagina de erro TEM de sair `noindex` — sem ele, o 200 que o cache deste hospedeiro repoe e uma pagina INDEXAVEL de 73.665 bytes em TODA URL que nao existe, e o espaco delas nao tem teto' );
afirma( isset( $erro['follow'] ) && true === $erro['follow'],
	'MUNDO S: o desfecho e `noindex, follow` e nao `noindex, nofollow` — a pagina de erro desta ilha serve o menu inteiro, e `nofollow` ali desperdicaria os unicos links bons dela' );
afirma( isset( $erro['max-image-preview'] ) && 'large' === $erro['max-image-preview'],
	'MUNDO S: o que o nucleo ja pos no mapa fica — a 9-e ACRESCENTA, nunca substitui o mapa de `wp_robots`' );

$normal = rodametria_casca_robots_do_erro( $com_nucleo, false );
afirma( ! isset( $normal['noindex'] ),
	'MUNDO S: pagina que NAO e erro nunca recebe `noindex` — esta e a afirmacao que impede a 9-e de tirar as 11 paginas de verdade do indice, que seria matar a ilha para curar uma URL fraca' );
afirma( $normal === $com_nucleo,
	'MUNDO S: fora do erro, o mapa sai IGUAL ao que entrou — a 9-e nao e dona do `wp_robots` das outras paginas' );

$vazio = rodametria_casca_robots_do_erro( null, true );
afirma( is_array( $vazio ) && isset( $vazio['noindex'] ),
	'MUNDO S: mapa nao-array nao derruba a decisao — o filtro `wp_robots` pode chegar com qualquer coisa de outro plugin, e a pagina de erro continua `noindex`' );

afirma( false !== strpos( $casca, "add_filter( 'wp_robots', function ( \$robots ) {" ),
	'MUNDO S: a funcao pura nao serve de nada sem o filtro `wp_robots` registrado — funcao escrita e nao pendurada e portao ausente com cara de portao' );
afirma( false !== strpos( $casca, 'rodametria_casca_robots_do_erro( $robots, is_404() )' ),
	'MUNDO S: a condicao do filtro tem de ser `is_404()`, que e o que marca a pagina de erro desta ilha — qualquer outra condicao decide outro conjunto de URLs' );

/* ===========================================================================
   MUNDOS T a X — A 9-f: A VARIACAO DE MAIUSCULA DO CAMINHO (04/12/2026)

   O que se mede aqui e a funcao PURA que decide o destino, e ela e pura de
   proposito: o conserto da 9-f e um 301, e 301 se confere no ar; o que NAO se
   confere no ar e a regua de seguranca do despacho — *"nunca `strtolower()` do
   caminho pedido"* —, porque nesta ilha TODO permalink e minusculo e o erro
   seria invisivel. O mundo W e quem o pega, com um permalink de caixa mista
   que esta ilha nao tem hoje: regua que so sabe reprovar o dado de hoje nao
   mede desenho nenhum (31.3 proibe codigo para dado que nao ha, e nao proibe
   PORTAO para o dado que a funcao aceita).
   ======================================================================== */

/* --- MUNDO T: a variacao de caixa que o despacho mediu em 4 de 4 ---------- */
afirma( '/sobre/' === rodametria_casca_caminho_da_caixa_certa( '/SOBRE/', 'https://rodametria.com.br/sobre/' ),
	'MUNDO T: `/SOBRE/` tem de apontar para `/sobre/` — e a copia de 200 medida em 11 de 11 caminhos desta ilha em 04/12/2026' );
afirma( '/sobre/' === rodametria_casca_caminho_da_caixa_certa( '/sObRe/', 'https://rodametria.com.br/sobre/' ),
	'MUNDO T: a caixa MISTA conta igual — o conjunto e de 2^n grafias, nao de duas' );
afirma( '/veiculos/patinete-eletrico/' === rodametria_casca_caminho_da_caixa_certa( '/VEICULOS/PATINETE-ELETRICO/', 'https://rodametria.com.br/veiculos/patinete-eletrico/' ),
	'MUNDO T: arvore de dois niveis sai CERTA num salto so — o permalink carrega os dois segmentos, e e por isso que o destino sai dele' );
afirma( '/privacidade/' === rodametria_casca_caminho_da_caixa_certa( '/PRIVACIDADE/', 'https://rodametria.com.br/privacidade/' ),
	'MUNDO T: `/privacidade/` sozinha sao 12 letras e 4.096 grafias de 89 KB — e a aritmetica que faz desta classe uma sem teto' );

/* --- MUNDO U: a query volta VERBATIM, e a caixa dela nao se toca ---------- */
afirma( '/sobre/?v=123' === rodametria_casca_caminho_da_caixa_certa( '/SOBRE/?v=123', 'https://rodametria.com.br/sobre/' ),
	'MUNDO U: o `?v=` com que esta fabrica mede tudo (20.14) tem de ATRAVESSAR o 301 — sem ele a afirmacao do portao de ar mediria outra URL' );
afirma( '/sobre/?rdm_v=Patinete&rdm_peso=108' === rodametria_casca_caminho_da_caixa_certa( '/SOBRE/?rdm_v=Patinete&rdm_peso=108', 'https://rodametria.com.br/sobre/' ),
	'MUNDO U: a MAIUSCULA DA QUERY e dado de pessoa e fica INTACTA — normalizar o caminho nao autoriza mexer no valor que alguem digitou' );
afirma( '/veiculos/' === rodametria_casca_caminho_da_caixa_certa( '/VEICULOS/', 'https://rodametria.com.br/veiculos/?nada=1' ),
	'MUNDO U: a query do PERMALINK nao viaja — o que o destino carrega e a query de quem PEDIU' );

/* --- MUNDO V: igual nao redireciona, e esta e a afirmacao que impede o laco */
afirma( '' === rodametria_casca_caminho_da_caixa_certa( '/sobre/', 'https://rodametria.com.br/sobre/' ),
	'MUNDO V: a grafia JA certa nao redireciona — sem esta linha as 12 URLs da ilha respondem 301 para si mesmas, que e laco infinito e a ilha inteira fora do ar' );
afirma( '' === rodametria_casca_caminho_da_caixa_certa( '/sobre/?v=9', 'https://rodametria.com.br/sobre/' ),
	'MUNDO V: query nao torna a URL divergente — o que a 9-f julga e o CAMINHO' );
afirma( '' === rodametria_casca_caminho_da_caixa_certa( '/', 'https://rodametria.com.br/' ),
	'MUNDO V: a HOME nao tem caixa para divergir, e tem de passar calada' );

/* --- MUNDO W: O DESTINO SAI DO PERMALINK, NUNCA DE `strtolower()` --------- */
afirma( '/Sobre-Nos/' === rodametria_casca_caminho_da_caixa_certa( '/sobre-nos/', 'https://rodametria.com.br/Sobre-Nos/' ),
	'MUNDO W: com permalink de caixa MISTA o destino e o PERMALINK, e a forma minuscula e que redireciona — `strtolower()` aqui devolveria a propria URL pedida, que e um 301 para si mesma. E a regua de seguranca que o despacho escreveu com todas as letras' );
afirma( '/Sobre-Nos/' === rodametria_casca_caminho_da_caixa_certa( '/SOBRE-NOS/', 'https://rodametria.com.br/Sobre-Nos/' ),
	'MUNDO W: e a forma MAIUSCULA tambem vai para o permalink, nao para a minuscula' );
afirma( '' === rodametria_casca_caminho_da_caixa_certa( '/Sobre-Nos/', 'https://rodametria.com.br/Sobre-Nos/' ),
	'MUNDO W: e a propria grafia do permalink passa calada, mesmo tendo maiuscula' );

/* --- MUNDO X: o que a 9-f NAO alcanca, e cada linha e uma porta fechada --- */
afirma( '' === rodametria_casca_caminho_da_caixa_certa( '/CONTATO/', 'https://rodametria.com.br/sobre/' ),
	'MUNDO X: caminho que difere do permalink por MAIS do que a caixa nao e assunto desta trava — quem decide o destino dele e o nucleo' );
afirma( '' === rodametria_casca_caminho_da_caixa_certa( '/SOBRE', 'https://rodametria.com.br/sobre/' ),
	'MUNDO X: sem a barra final a URL difere do permalink por mais do que a caixa — a barra e trabalho do `redirect_canonical` do nucleo, e tirar isso dele seria adivinhar um destino que ele ja calcula certo' );
afirma( '' === rodametria_casca_caminho_da_caixa_certa( '', 'https://rodametria.com.br/sobre/' ),
	'MUNDO X: sem URL pedida nao ha o que decidir' );
afirma( '' === rodametria_casca_caminho_da_caixa_certa( '/SOBRE/', '' ),
	'MUNDO X: sem permalink nao ha destino — e a funcao cala em vez de inventar um' );
afirma( '' === rodametria_casca_caminho_da_caixa_certa( '/SOBRE/', 'nao-e-url' ),
	'MUNDO X: permalink sem caminho nao produz destino' );

/* --- MUNDO X: e o veredito do GUARDA, porque funcao pura sem o guarda e portao ausente */
$pag_caixa = new ConsultaFabricada( array( 'singular' => true ), array(), pagina() );
afirma( 'caixa divergente' === veredito( $pag_caixa, 0, 0, 0, 0, '/sobre/' ),
	'MUNDO X: com o caixa preenchido o guarda tem de emitir `caixa divergente` — a funcao pura escrita e nao pendurada no guarda e exatamente o defeito que o mundo S nomeia no `wp_robots`' );
afirma( '' === veredito( $pag_caixa, 0, 0, 0, 0, '' ),
	'MUNDO X: com o caixa vazio o guarda passa calado — a 9-f nao alcanca quem nao divergiu' );
afirma( 'caixa divergente' === veredito( $pag_caixa, 99, 0, 0, 0, '/sobre/' ),
	'MUNDO X: a caixa GANHA da paginacao inexistente, e a ordem e escolhida: o salto intermediario fica numa URL na grafia canonica em vez de numa segunda copia da URL errada' );
$morta_caixa = new ConsultaFabricada( array( 'singular' => true, '404' => true ), array(), pagina() );
afirma( '' === veredito( $morta_caixa, 0, 0, 0, 0, '/sobre/' ),
	'MUNDO X: quem JA e 404 nao vira 301 — `/sobre/XYZ/` e o controle contrario medido em 404, e ele tem de FICAR em 404' );
$arq_caixa = new ConsultaFabricada( array( 'category' => true ), array(), null );
afirma( 'arquivo vazio' === veredito( $arq_caixa, 0, 0, 0, 0, '/sobre/' ),
	'MUNDO X: arquivo vazio continua ganhando da caixa — os dois desfechos sao diferentes e a 9-c ja mediu que inverter isso devolve o arquivo vazio ao 404 que o cache converte em SOFT 404' );

afirma( false !== strpos( $casca, "'tem_cura_de_caixa_na_url' => function_exists( 'rodametria_casca_caminho_da_caixa_certa' )" ),
	'MUNDO X: o `/casca` tem de publicar `tem_cura_de_caixa_na_url` — o veredito da 9-f no ar e um 301, e 301 sozinho nao distingue o conserto de um redirecionamento qualquer do hospedeiro' );
afirma( false !== strpos( $casca, 'rodametria_casca_caminho_da_caixa_certa(' ) && false !== strpos( $casca, "'redirecionar para a caixa certa' === \$acao" ),
	'MUNDO X: a 9-f tem de estar CHAMADA no gancho e ter desfecho no `template_redirect` — decisao sem desfecho nao chega a URL nenhuma' );

/* --- a trava do booleano do /casca --------------------------------------- */
afirma( false !== strpos( $casca, "'tem_cura_de_paginacao_por_query' => function_exists( 'rodametria_casca_url_sem_paginacao' )" ),
	'o `/casca` tem de publicar `tem_cura_de_paginacao_por_query`: o veredito da forma por query e um 301, e 301 sozinho nao distingue o conserto de um redirecionamento qualquer do hospedeiro' );
afirma( false !== strpos( $casca, "'tem_noindex_no_erro' => function_exists( 'rodametria_casca_robots_do_erro' )" ),
	'o `/casca` tem de publicar `tem_noindex_no_erro`: o veredito da 9-e e uma PALAVRA dentro do corpo, e sem o booleano `noindex` ausente no ar seria indistinguivel de "a casca nova nao desembarcou"' );
afirma( false !== strpos( $casca, "'tem_cura_de_url_fraca' => function_exists( 'rodametria_casca_curar_url_fraca' )" ),
	'o `/casca` tem de publicar `tem_cura_de_url_fraca`: sem ele, o 404 de `/page/2/` e indistinguivel da porta de entrada no chao, e a secao 29 desta ilha ja caiu SEIS vezes' );

/* --- E AS MUTACOES, cobradas numa passada so ----------------------------- */
$mortas = array();
if ( '' === $MUTACAO ) {
	foreach ( array_keys( $MUTACOES ) as $mut ) {
		$saida = array();
		$cod   = 0;
		exec( 'RDM_FRACA_MUTACAO=' . $mut . ' php ' . escapeshellarg( __FILE__ ) . ' 2>&1', $saida, $cod );
		if ( 2 === $cod ) {
			$mortas[] = "$mut: a mutacao nao achou o trecho que ela troca — ela envelheceu junto com a casca";
		} elseif ( 0 === $cod ) {
			$mortas[] = "$mut: a mutacao PASSOU, e ela devia reprovar — " . $MUTACOES[ $mut ]['o_que'];
		}
	}
	foreach ( $mortas as $m ) { afirma( false, $m ); }
}

$rotulo = 'teste-url-fraca' . ( '' === $MUTACAO ? '' : " (mutacao $MUTACAO)" );
printf( "%s: %d afirmacoes, %d mutacao(oes) cobrada(s), %d falha(s)\n",
	$rotulo, $afirmacoes, '' === $MUTACAO ? count( $MUTACOES ) : 0, count( $falhas ) );
foreach ( $falhas as $f ) { echo "  - $f\n"; }
echo count( $falhas ) ? "REPROVADO\n" : "APROVADO\n";
exit( count( $falhas ) ? 1 : 0 );
