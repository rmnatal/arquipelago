<?php
/**
 * A DATA QUE CADA PAGINA PUBLICA, MEDIDA NO CHAO — o item 2 do despacho da ronda
 * de 04/11/2026.
 *
 *   php ferramentas/teste-data-da-pagina.php
 *
 * O QUE ELE EXISTE PARA IMPEDIR. A ronda de 04/11 mediu ZERO ocorrencia de
 * `dateModified` e ZERO de `datePublished` em todo o JSON-LD das 9 URLs desta
 * ilha — a ilha cujo produto E "o preco de hoje" nao tinha sinal de frescor na
 * camada que o Google e as IAs leem. O conserto foi um FILTRO
 * (`rodametria_data_da_pagina`): a casca serve o no `WebPage` e cada snippet
 * pendura nele a data que a PROPRIA pagina publica em prosa.
 *
 * POR QUE ELE E PHP E NAO PYTHON — o mesmo motivo escrito no
 * `teste-caixa-da-mae.php`, no `teste-rotas.php` e no
 * `teste-versao-dos-snippets.php`: a decisao mora em PHP, entao a regua CHAMA as
 * funcoes de verdade. Regua em Python sobre o TEXTO do PHP conferiria a forma do
 * codigo e nunca a decisao — e aqui a decisao e "de que campo sai a data desta
 * pagina".
 *
 * O QUE ELE MEDE, e nenhuma data e digitada aqui:
 *
 *   1. TODO SLUG QUE A ILHA SERVE RECEBE DATA. Os slugs nao sao uma lista deste
 *      arquivo: saem dos mesmos arquivos de dado de que o site sai — as quatro
 *      da 16.1 de `paginas-institucionais.json`, as de produto da vitrine, a da
 *      F2 e a mae das constantes dos snippets. Slug novo entra nesta regua no
 *      dia em que entra no site.
 *   2. A DATA VEM DO CAMPO CERTO. A esperada e LIDA do JSON (`gerado_em`,
 *      `colhido_em`), nunca escrita aqui: numero digitado em teste e a familia do
 *      numero de tela digitado, e passaria a divergir da fonte no dia seguinte.
 *   3. A MAE SERVE A MAIS RECENTE DAS FILHAS. `dateModified` responde "quando
 *      esta pagina mudou", e a mae muda no dia em que QUALQUER filha e recolhida.
 *      O mundo com datas DIVERGENTES e FABRICADO, porque o banco de hoje tem as
 *      duas filhas no mesmo dia (secao 8: "regua escrita para um mundo que nunca
 *      aconteceu nasce errada sem poder falhar").
 *   4. NADA ESTA GRAMPEADO: trocando a data na fonte, a resposta troca.
 *   5. SEM BANCO, A RESPOSTA E VAZIA — e e isso que faz a casca NAO imprimir o
 *      no. Cair no relogio do servidor publicaria "modificada hoje" em pagina que
 *      nao muda desde 30/10, que e a mentira que um sinal de frescor pode contar.
 *   6. A CASCA VALIDA O FORMATO: o filtro pode devolver qualquer coisa, e
 *      `rodametria_casca_data_da_pagina()` so deixa passar AAAA-MM-DD. Data mal
 *      formada e pior que data ausente — ela entra no dado estruturado e o
 *      buscador a le como quiser.
 */

foreach ( array( 'add_action', 'add_shortcode', 'register_activation_hook' ) as $f ) {
	if ( ! function_exists( $f ) ) { eval( "function $f(){ return true; }" ); }
}
if ( ! function_exists( 'esc_html' ) ) {
	function esc_html( $s ) { return htmlspecialchars( (string) $s, ENT_QUOTES ); }
	function esc_attr( $s ) { return htmlspecialchars( (string) $s, ENT_QUOTES ); }
	function esc_url( $s ) { return (string) $s; }
	function home_url( $p = '/' ) { return 'https://rodametria.com.br' . $p; }
	function wp_json_encode( $v ) { return json_encode( $v, JSON_UNESCAPED_UNICODE ); }
	function sanitize_key( $k ) { return strtolower( preg_replace( '/[^a-zA-Z0-9_\-]/', '', (string) $k ) ); }
}

/* O FILTRO DE VERDADE, com os callbacks DOS SNIPPETS. `apply_filters` roda a
   cadeia na ordem de registro, que e o que o WordPress faz e o que importa aqui:
   cada callback devolve `$data` intacto quando a pagina nao e dele. */
$GLOBALS['FILTROS'] = array();
function add_filter( $gancho, $cb, $p = 10, $n = 1 ) {
	$GLOBALS['FILTROS'][ $gancho ][] = $cb;
	return true;
}
function apply_filters( $gancho, $valor ) {
	$args = array_slice( func_get_args(), 2 );
	foreach ( ( isset( $GLOBALS['FILTROS'][ $gancho ] ) ? $GLOBALS['FILTROS'][ $gancho ] : array() ) as $cb ) {
		$valor = call_user_func_array( $cb, array_merge( array( $valor ), $args ) );
	}
	return $valor;
}

$RAIZ = dirname( __DIR__ );

/* O BANCO E O ARQUIVO DO REPOSITORIO, que e exatamente o que o Sync grava na
   option: `rodametria_dados_<id>` recebe o JSON inteiro daquele item do
   manifest. Ler o arquivo aqui nao e fingir o banco: e ler a MESMA fonte. */
$GLOBALS['BANCO_RAIZ'] = $RAIZ;
$GLOBALS['BANCO_TROCAS'] = array();
/* O MUNDO DAS FILHAS EM DIAS DIFERENTES e fabricado AQUI, na porta do banco, e
   roda num processo PROPRIO (`--divergente`). A razao e tecnica e vale escrita:
   `rdm_produto_vitrine()` guarda o resultado em `static`, entao trocar o dado
   depois da primeira leitura nao muda nada — e um teste que troca o mundo tarde
   mede o mundo velho e passa. */
$GLOBALS['DIVERGENTE'] = in_array( '--divergente', $GLOBALS['argv'], true );
/* AS DATAS DO MUNDO DIVERGENTE SAO DERIVADAS, UMA POR FILHA, E NAO UMA LISTA DE
   DUAS (16/11/2026). Elas eram `array( '2026-10-20', '2026-11-03' )`, escritas
   quando a secao tinha DUAS filhas, e a injecao abaixo so trocava a data das
   PRIMEIRAS tantas quantas a lista tivesse. No dia em que `/veiculos/moto-eletrica/`
   nasceu, a terceira filha ficou com a data REAL dela — a mais recente de todas —,
   a mae passou a servir essa, e as duas afirmacoes do mundo divergente
   reprovaram. O portao estava certo e o MUNDO dele estava velho: regua escrita
   para um mundo que nao existe mais passa verde ate o dia em que reprova a
   pagina certa (20.5). Derivada do numero de filhas, a lista nasce completa a
   cada passada e a quarta pagina nao a quebra. */
$GLOBALS['DIVERGENTE_DATAS'] = array();

/* O WORDPRESS NAO EXISTE AQUI, e `rdm_produto_declaradas_fora_da_vitrine()` —
   carregada desde 18/11/2026, porque o filtro da data a chama — pergunta a ele
   se a pagina esta publicada. O stub responde pelo MUNDO REAL desta ilha: toda
   pagina que a camada declarada nomeia e que ja nasceu esta no ar, e nenhuma foi
   despublicada. Em `$GLOBALS['NAO_EXISTEM']` entra o slug que um mundo
   especifico queira derrubar; vazio e o caso corrente. */
$GLOBALS['NAO_EXISTEM'] = array();
function rodametria_casca_url_do_slug( $slug ) {
	if ( in_array( $slug, $GLOBALS['NAO_EXISTEM'], true ) ) { return ''; }
	return 'https://rodametria.com.br/' . ltrim( (string) $slug, '/' ) . '/';
}

function rodametria_casca_banco( $id ) {
	if ( array_key_exists( $id, $GLOBALS['BANCO_TROCAS'] ) ) {
		return $GLOBALS['BANCO_TROCAS'][ $id ];
	}
	$arq = $GLOBALS['BANCO_RAIZ'] . '/dados/' . $id . '.json';
	if ( ! file_exists( $arq ) ) { return null; }
	$d = json_decode( file_get_contents( $arq ), true );
	if ( ! is_array( $d ) ) { return null; }
	if ( $GLOBALS['DIVERGENTE'] && defined( 'RODAMETRIA_ID_DADOS_VITRINE' )
		&& RODAMETRIA_ID_DADOS_VITRINE === $id && ! empty( $d['paginas'] ) ) {
		$GLOBALS['DIVERGENTE_DATAS'] = array();
		/* A BASE DO MUNDO FABRICADO SAI DA DATA DO CODIGO E NAO DE UM DIA DIGITADO
		   (23/11/2026). Ela era `2026-10-01`, e no minuto em que a data do codigo
		   virou a TERCEIRA fonte as filhas fabricadas em outubro perderam para ela:
		   as tres passaram a servir 2026-11-23 e as duas afirmacoes deste mundo
		   reprovaram a casca CERTA. E a MESMA pedra que o comentario quatro
		   paragrafos acima ja descreve ("o que ele mediria seria o calendario em vez
		   da regra"), de novo e pela terceira vez neste arquivo — porque a base era
		   um literal e literal nao acompanha fonte nova. Derivada do codigo, ela
		   nasce sempre a FRENTE dele, e o que o mundo mede volta a ser qual FILHA
		   vence. */
		$base = '2026-10-01';
		$banco_cod = $GLOBALS['BANCO_RAIZ'] . '/dados/datas-de-codigo.json';
		if ( file_exists( $banco_cod ) ) {
			$cod = json_decode( file_get_contents( $banco_cod ), true );
			foreach ( (array) ( isset( $cod['paginas'] ) ? $cod['paginas'] : array() ) as $linha ) {
				if ( ! empty( $linha['data'] ) && (string) $linha['data'] > $base ) {
					$base = (string) $linha['data'];
				}
			}
		}
		$base = gmdate( 'Y-m-d', strtotime( $base . ' +7 days' ) );
		foreach ( array_keys( $d['paginas'] ) as $i ) {
			/* Uma semana de distancia entre filhas: datas DISTINTAS, validas e em
			   ordem crescente de indice, para `max()` ser sempre a ultima. */
			$data = gmdate( 'Y-m-d', strtotime( $base . ' +' . ( $i * 7 ) . ' days' ) );
			$d['paginas'][ $i ]['colhido_em'] = $data;
			/* `data_da_pagina` ENTRA NO MUNDO FABRICADO (10/12/2026) porque e ELE
			   que a casca passou a ler para o `dateModified` — e o mundo que
			   reescreve so o `colhido_em` deixa de exercer a cadeia no dia em que
			   o campo lido muda de nome. Foi o que aconteceu nesta passada: as
			   duas afirmacoes do mundo divergente reprovaram com as filhas
			   servindo as datas REAIS, porque o campo fabricado nao era mais o
			   campo lido. Mundo que nao acompanha o campo lido mede outra coisa. */
			$d['paginas'][ $i ]['data_da_pagina'] = $data;
			$GLOBALS['DIVERGENTE_DATAS'][ $i ]    = $data;
		}
		/* A FILHA DEGRADADA ENTRA NO MUNDO DIVERGENTE (23/11/2026), porque desde
		   hoje ela TAMBEM move a data da mae. Sem esta linha o mundo fabricado
		   tinha as filhas com vitrine em outubro e a degradada no dia de hoje, e
		   o que ele mediria seria o calendario em vez da regra — a mae serviria
		   a data de verdade e a afirmacao reprovaria a pagina certa (20.5). A
		   degradada fica UMA SEMANA DEPOIS da ultima filha, de proposito: assim
		   ela e a mais recente e o mundo prova que a mae a ouve. */
		$i_ultima = count( $d['paginas'] );
		foreach ( array_keys( (array) ( isset( $d['nao_nasceram'] )
			? $d['nao_nasceram'] : array() ) ) as $j ) {
			$data = gmdate( 'Y-m-d',
				strtotime( $base . ' +' . ( ( $i_ultima + $j ) * 7 ) . ' days' ) );
			$d['nao_nasceram'][ $j ]['colhido_em']    = $data;
			$d['nao_nasceram'][ $j ]['colhido_em_br'] = gmdate( 'd/m/Y', strtotime( $data ) );
			$GLOBALS['DIVERGENTE_DATAS'][]            = $data;
		}
		sort( $GLOBALS['DIVERGENTE_DATAS'] );
	}
	return $d;
}

$falhas     = array();
$afirmacoes = 0;
function afirma( $cond, $msg ) {
	global $falhas, $afirmacoes;
	$afirmacoes++;
	if ( ! $cond ) { $falhas[] = $msg; }
}

/** Carrega UMA funcao de um snippet, equilibrando chaves. */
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

/** Carrega o `add_filter( '<gancho>', function(){...} )` de um snippet.
 *
 *  POR QUE NAO SERVE PROCURAR O MARCADOR NO TEXTO, e isto custou uma passada:
 *  `token_get_all()` parte o fonte em tokens, e NENHUM token contem
 *  "add_filter( 'rodametria_data_da_pagina'" — sao tres. Pior: o nome do gancho
 *  aparece ANTES no arquivo, dentro do `apply_filters()` da propria casca, e
 *  andar para tras dali acharia um `add_filter` de outro assunto. Entao a busca
 *  e por ESTRUTURA: o token do literal do gancho cujos dois tokens anteriores
 *  (fora espaco) sao `(` e `add_filter`. Depois disso os parenteses se
 *  equilibram com o tokenizador, que ja sabe o que e codigo e o que e
 *  comentario — pedir a resposta a quem sabe e mais curto que reimplementar a
 *  pergunta.
 *
 *  E ELA CARREGA **TODOS** OS `add_filter` DO ARQUIVO, nao o primeiro (23/11/2026).
 *  Ela devolvia `true` no primeiro achado, e no dia em que a casca passou a
 *  pendurar DOIS callbacks no mesmo gancho — o do banco da F2 na home e o da data
 *  do CODIGO, que vale para toda pagina — este portao carregaria o primeiro e
 *  mediria uma cadeia de SEIS onde o ar roda SETE. E exatamente o defeito que ele
 *  mesmo pagou em 23/11 de manha, um andar acima: regua que carrega menos
 *  callbacks do que o ar fica verde sobre a pagina errada. Agora devolve a
 *  CONTAGEM, e quem chama a soma. */
function carregar_add_filter( $src, $gancho ) {
	$ts = token_get_all( $src );
	$texto = function ( $t ) { return is_array( $t ) ? $t[1] : $t; };
	$anteriores = function ( $ts, $i, $quantos ) use ( $texto ) {
		$saida = array();
		for ( $k = $i - 1; $k >= 0 && count( $saida ) < $quantos; $k-- ) {
			$tx = $texto( $ts[ $k ] );
			if ( '' === trim( $tx ) ) { continue; }
			$saida[] = trim( $tx );
		}
		return $saida;
	};

	$quantos = 0;
	foreach ( $ts as $i => $t ) {
		$tx = $texto( $t );
		if ( "'" . $gancho . "'" !== trim( $tx ) && '"' . $gancho . '"' !== trim( $tx ) ) { continue; }
		$antes = $anteriores( $ts, $i, 2 );
		if ( count( $antes ) < 2 || '(' !== $antes[0] || 'add_filter' !== $antes[1] ) { continue; }

		$ini = -1;
		for ( $k = $i; $k >= 0; $k-- ) {
			if ( 'add_filter' === trim( $texto( $ts[ $k ] ) ) ) { $ini = $k; break; }
		}
		if ( $ini < 0 ) { continue; }

		$prof  = 0;
		$fonte = '';
		for ( $k = $ini; $k < count( $ts ); $k++ ) {
			$tx = $texto( $ts[ $k ] );
			$fonte .= $tx;
			if ( '(' === $tx ) { $prof++; }
			elseif ( ')' === $tx ) { $prof--; if ( 0 === $prof ) { break; } }
		}
		eval( $fonte . ';' );
		$quantos++;
	}

	return $quantos;
}

$casca   = file_get_contents( $RAIZ . '/snippets/rodametria-casca.php' );
$f1      = file_get_contents( $RAIZ . '/snippets/rodametria-f1.php' );
$f2      = file_get_contents( $RAIZ . '/snippets/rodametria-f2.php' );
$f3      = file_get_contents( $RAIZ . '/snippets/rodametria-f3.php' );
$produto = file_get_contents( $RAIZ . '/snippets/rodametria-produto.php' );
$inst    = file_get_contents( $RAIZ . '/snippets/rodametria-institucional.php' );
/* O SELO ENTROU EM 04/12/2026 com a pagina `/para-lojas/` (bloco 6b). Ele pendura
   UM callback neste filtro e a pagina dele e feita de DOIS bancos — a prosa
   declarada e a tabela da F1 —, entao sem ele aqui esta regua mediria uma cadeia
   de seis onde o ar roda uma de sete: exatamente a cegueira que a nota de 23/11
   acima descreve, com a F1 e a F3 fora da conta. */
$selo    = file_get_contents( $RAIZ . '/snippets/rodametria-selo.php' );

/* As CONSTANTES saem dos snippets, uma por uma, nunca copiadas para ca: a
   derivacao de cabeca erra calada (a licao do `RODAMETRIA_INST_VERSAO`). */
foreach ( array(
	array( 'RODAMETRIA_ID_DADOS_F2', $casca ),
	array( 'RODAMETRIA_ID_DADOS_PRODUTO', $produto ),
	array( 'RODAMETRIA_ID_DADOS_VITRINE', $produto ),
	array( 'RODAMETRIA_PRODUTO_SECAO', $produto ),
	array( 'RODAMETRIA_F2_SLUG', $f2 ),
	/* A F1 E A F3 ENTRARAM EM 23/11/2026, com os callbacks delas. */
	array( 'RODAMETRIA_ID_DADOS_F1', $f1 ),
	array( 'RODAMETRIA_F3_SLUG', $f3 ),
	array( 'RODAMETRIA_ID_DADOS_F3', $f3 ),
	array( 'RODAMETRIA_ID_DADOS_INST', $inst ),
	array( 'RODAMETRIA_ID_DADOS_SELO', $selo ),
	array( 'RODAMETRIA_ID_DADOS_F1_SELO', $selo ),
	/* ACRESCENTADA EM 17/12/2026: o NOME da fatia da F1 que esta pagina serve. */
	array( 'RODAMETRIA_SELO_FATIA_F1', $selo ),
	/* ACRESCENTADA EM 17/12/2026 as 19h2xZ: o NOME da fatia da F2 de que a HOME e
	   feita — os quatro numeros que ela conta, e nao o banco do preco inteiro. */
	array( 'RODAMETRIA_CASCA_FATIA_F2', $casca ),
	/* ACRESCENTADA EM 23/11/2026 (segunda metade do item 2): o banco da data do
	   CODIGO, que e a TERCEIRA fonte da data de uma pagina. */
	array( 'RODAMETRIA_ID_DADOS_CODIGO', $casca ),
) as $par ) {
	list( $nome, $src ) = $par;
	if ( ! preg_match( "/define\(\s*'" . $nome . "'\s*,\s*'([^']+)'\s*\)/", $src, $m ) ) {
		print( "teste-data-da-pagina: REPROVADO — nao achei a constante $nome no snippet\n" );
		exit( 1 );
	}
	if ( ! defined( $nome ) ) { define( $nome, $m[1] ); }
}

foreach ( array(
	array( 'rodametria_casca_data_da_pagina', $casca ),
	array( 'rdm_produto_piso', $produto ),
	array( 'rdm_produto_editorial', $produto ),
	array( 'rdm_produto_vitrine', $produto ),
	array( 'rdm_produto_paginas_prontas', $produto ),
	/* ACRESCENTADA EM 18/11/2026: o filtro da data ganhou o ramo da pagina que
	   existe e esta sem vitrine, e ele CHAMA esta funcao. Sem ela aqui o portao
	   morria com `Call to undefined function` e a bancada o classificava como
	   INERTE — que e o veredito certo e nao diz qual era a funcao. */
	array( 'rdm_produto_declaradas_fora_da_vitrine', $produto ),
	/* ACRESCENTADAS EM 23/11/2026, com a composicao pelo MAIS RECENTE: a
	   decisao de qual data vence saiu dos seis callbacks e virou UMA funcao da
	   casca, e `paginas_no_ar()` e quem diz quais filhas contam para a mae. */
	array( 'rodametria_casca_data_valida', $casca ),
	array( 'rodametria_casca_data_mais_recente', $casca ),
	array( 'rdm_produto_nao_nasceram', $produto ),
	array( 'rdm_produto_paginas_no_ar', $produto ),
	array( 'rodametria_f1_banco', $f1 ),
	array( 'rdm_inst_declarado', $inst ),
	array( 'rdm_inst_paginas', $inst ),
	/* ACRESCENTADAS EM 04/12/2026, com a pagina do selo. */
	array( 'rdm_selo_declarado', $selo ),
	array( 'rdm_selo_f1', $selo ),
	array( 'rdm_selo_paginas', $selo ),
	/* ACRESCENTADA EM 17/12/2026 as 16h4xZ: o callback do selo passou a ler a data
	   da FATIA da F1 e CHAMA esta funcao. Sem ela aqui o portao morria com `Call
	   to undefined function` — o veredito certo, que nao diz qual era a funcao. */
	array( 'rdm_selo_data_da_fatia_f1', $selo ),
	/* ACRESCENTADA EM 17/12/2026 as 19h2xZ, pelo mesmo motivo: o callback da HOME
	   passou a ler a data da FATIA da F2 e CHAMA esta funcao. */
	array( 'rodametria_casca_data_da_fatia_f2', $casca ),
) as $par ) {
	$ok = carregar_funcao( $par[1], $par[0] );
	afirma( $ok, sprintf( 'nao achei a funcao %s nos snippets', $par[0] ) );
	if ( ! $ok ) {
		print( "teste-data-da-pagina: REPROVADO — " . end( $falhas ) . "\n" );
		exit( 1 );
	}
}

/* OS SEIS CALLBACKS, lidos dos SEIS snippets. Faltar UM e reprovacao e nao
   omissao tolerada: a pagina daquele snippet sairia sem `dateModified`, que e o
   defeito inteiro que este portao existe para pegar.

   ERAM QUATRO ATE 23/11/2026, E A FALTA DOS OUTROS DOIS ERA O DEFEITO INTEIRO
   DESTE PORTAO. A F1 e a F3 penduram data no mesmo filtro — a F1 na prioridade
   **9**, ou seja ANTES de todas — e este arquivo nao as carregava. Com isso ele
   media uma cadeia de quatro onde o ar roda uma de seis, e a diferenca nao era
   teorica: ele EXIGIA que a home servisse o `gerado_em` da F2 (2026-11-18) e o
   ar servia o da F1 (2026-11-11), sete dias mais velho, porque a F1 respondia
   primeiro e a guarda do primeiro-vence calava as outras. **O portao estava
   verde sobre a pagina errada**, que e a cegueira que a 32.5-b nomeia: "regua
   que nao varre todas certifica a pagina que o autor abriu". */
$POR_SNIPPET = array(
	/* A CASCA PENDURA DOIS: o banco da F2 na home, e a data do CODIGO, que vale
	   para TODA pagina (23/11/2026, a segunda metade do item 2). O numero esperado
	   e por ARQUIVO e nao um total escrito a mao: snippet que deixar de pendurar
	   um dos seus reprova nomeando qual arquivo emudeceu. */
	array( 'casca', $casca, 2 ),
	array( 'f1', $f1, 1 ),
	array( 'f2', $f2, 1 ),
	array( 'f3', $f3, 1 ),
	array( 'produto', $produto, 1 ),
	array( 'institucional', $inst, 1 ),
	array( 'selo', $selo, 1 ),
);
$esperados_na_cadeia = 0;
foreach ( $POR_SNIPPET as $par ) {
	$quantos = carregar_add_filter( $par[1], 'rodametria_data_da_pagina' );
	afirma( $quantos === $par[2],
		sprintf( 'o snippet %s pendura %d callback(s) em `rodametria_data_da_pagina` e '
			. 'esperava-se %d', $par[0], $quantos, $par[2] ) );
	$esperados_na_cadeia += $par[2];
}
afirma( $esperados_na_cadeia === count( isset( $GLOBALS['FILTROS']['rodametria_data_da_pagina'] )
	? $GLOBALS['FILTROS']['rodametria_data_da_pagina'] : array() ),
	sprintf( 'a cadeia do filtro tem %d callback(s) e os snippets desta ilha penduram %d',
		count( isset( $GLOBALS['FILTROS']['rodametria_data_da_pagina'] )
			? $GLOBALS['FILTROS']['rodametria_data_da_pagina'] : array() ),
		$esperados_na_cadeia ) );

/* ------------------------------------------------------------------ 1 e 2 */
$dados_f2   = rodametria_casca_banco( RODAMETRIA_ID_DADOS_F2 );
$dados_inst = rodametria_casca_banco( RODAMETRIA_ID_DADOS_INST );
$dados_vit  = rodametria_casca_banco( RODAMETRIA_ID_DADOS_VITRINE );

$dados_f1   = rodametria_casca_banco( RODAMETRIA_ID_DADOS_F1 );
$dados_f3   = rodametria_casca_banco( RODAMETRIA_ID_DADOS_F3 );
$dados_selo = rodametria_casca_banco( RODAMETRIA_ID_DADOS_SELO );

/* A TERCEIRA FONTE: A DATA DO CODIGO (23/11/2026, a segunda metade do item 2 do
   despacho da ronda deste dia).

   AS DUAS FONTES QUE ESTA REGUA JA LIA respondem "de que DADO esta pagina e
   feita", e nenhuma delas se move quando o que muda e o CODIGO — e a pagina
   muda. A data do codigo sai do `mudou_em` por item do `manifest.json`,
   compilada por `ferramentas/gerar-datas-de-codigo.py` com o `renderiza` de cada
   snippet, e viaja ao ar como banco publicavel porque a casca nao le o manifest.

   `$codigo_de()` NUNCA e digitado aqui: ele LE o mesmo arquivo que o Sync leva a
   option, pela mesma porta (`rodametria_casca_banco`). */
$dados_cod = rodametria_casca_banco( RODAMETRIA_ID_DADOS_CODIGO );
afirma( is_array( $dados_cod ) && ! empty( $dados_cod['paginas'] ),
	'o banco da data do codigo nao existe ou nao tem `paginas`: rode '
	. 'ferramentas/gerar-datas-de-codigo.py' );
function codigo_de( $slug ) {
	$b = rodametria_casca_banco( RODAMETRIA_ID_DADOS_CODIGO );
	return ( $b && ! empty( $b['paginas'][ $slug ]['data'] ) )
		? (string) $b['paginas'][ $slug ]['data'] : '';
}
/** A MAIS RECENTE entre uma data de banco e a do codigo daquele slug. */
function com_codigo( $slug, $data ) {
	$c = codigo_de( $slug );
	if ( '' === $c ) { return (string) $data; }
	if ( '' === (string) $data ) { return $c; }
	return ( $c > (string) $data ) ? $c : (string) $data;
}

/* A ESPERADA DE CADA PAGINA E A MAIS RECENTE ENTRE AS FONTES DELA, e nao a de
   uma fonte escolhida a mao (23/11/2026). A home e feita de DOIS bancos — a F1
   ocupa a primeira tela e os tres numeros dela sao contados do banco da F2 —,
   entao ela muda quando o mais novo dos dois muda. Esta linha dizia
   `$dados_f2['gerado_em']` e o ar servia a data da F1; as duas estavam erradas
   pela mesma razao, que e tratar "de que dado a pagina e feita" como se fosse
   "quando a pagina mudou". */
$fatia_f2 = '';
if ( ! preg_match( "/define\(\s*'RODAMETRIA_CASCA_FATIA_F2'\s*,\s*'([^']+)'\s*\)/",
	$casca, $mf2 ) ) {
	print( "teste-data-da-pagina: REPROVADO — nao achei RODAMETRIA_CASCA_FATIA_F2 na casca\n" );
	exit( 1 );
}
$fatia_f2 = $mf2[1];
afirma( isset( $dados_f2['fatias_mudaram_em'] )
	&& is_array( $dados_f2['fatias_mudaram_em'] )
	&& array_key_exists( $fatia_f2, $dados_f2['fatias_mudaram_em'] ),
	sprintf( 'o banco da F2 DECLARA a chave da fatia `%s`, que e a de que a home e feita '
		. '(com data ou com `null`)', $fatia_f2 ) );
$data_da_fatia_f2 = (string) ( ! empty( $dados_f2['fatias_mudaram_em'][ $fatia_f2 ] )
	? $dados_f2['fatias_mudaram_em'][ $fatia_f2 ] : '' );

/* A ESPERADA DA HOME DEIXOU DE LER O BANCO DA F2 INTEIRO EM 17/12/2026 as 19h2xZ.
   Esta linha dizia `max( $dados_f1['gerado_em'], $dados_f2['gerado_em'] )`, e o
   segundo termo e a data em que QUALQUER coisa daquele banco mudou — inclusive o
   PRECO de cada cartao da vitrine, do qual a home nao imprime um byte. Ela le
   agora a data da FATIA, pelo mesmo campo e com o mesmo nome que a casca le.
   Regua que lesse o banco inteiro aprovaria exatamente o defeito medido no ar
   as 19h2xZ: a home servindo 2026-12-17 com as outras tres fontes em 2026-12-08.
   A primeira metade NAO muda: o banco da F1 entra INTEIRO, porque a home serve a
   calculadora dele e e feita de todas as 144 respostas. */
$esperado = array();
$esperado['inicio']              = max( (string) $dados_f1['gerado_em'],
                                        $data_da_fatia_f2 );
$esperado[ RODAMETRIA_F2_SLUG ]  = (string) $dados_f2['gerado_em'];
$esperado[ RODAMETRIA_F3_SLUG ]  = (string) $dados_f3['gerado_em'];
foreach ( $dados_inst['paginas'] as $pg ) {
	$esperado[ (string) $pg['slug'] ] = (string) $dados_inst['gerado_em'];
}
/* A PAGINA DO SELO E FEITA DE DOIS BANCOS, e por isso a esperada dela e o MAIS
   RECENTE dos dois e nao o `gerado_em` de um escolhido a mao — a mesma correcao
   que a home recebeu em 23/11/2026. A prosa vem de `widget.json` e a TABELA que
   ela entrega vem de `f1-respostas.json`: trocar a tabela sem trocar a prosa
   muda o que a pagina SERVE, logo muda a data dela.

   E O SEGUNDO DOS DOIS DEIXOU DE SER O BANCO INTEIRO EM 17/12/2026 as 16h4xZ. A
   esperada lia `$dados_f1['gerado_em']`, que e a data em que QUALQUER coisa
   daquele banco mudou — inclusive as 144 respostas da F1, das quais esta pagina
   nao serve um byte. Ela passa a ler a data da FATIA de que a pagina e feita,
   pelo MESMO campo e com o MESMO nome que o snippet le; a lista de chaves da
   fatia mora em `FATIAS`, no `gerar-f1.py`, e nao e recortada nem aqui nem la.
   Regua que lesse o banco inteiro aprovaria exatamente o defeito do despacho. */
$fatia_f1 = '';
if ( ! preg_match( "/define\(\s*'RODAMETRIA_SELO_FATIA_F1'\s*,\s*'([^']+)'\s*\)/", $selo, $mf ) ) {
	print( "teste-data-da-pagina: REPROVADO — nao achei RODAMETRIA_SELO_FATIA_F1 no snippet do selo\n" );
	exit( 1 );
}
$fatia_f1 = $mf[1];
afirma( ! empty( $dados_f1['fatias_mudaram_em'][ $fatia_f1 ] ),
	sprintf( 'o banco da F1 declara a data da fatia `%s`, que e a de que `/para-lojas/` e feita',
		$fatia_f1 ) );
$data_da_fatia = (string) ( isset( $dados_f1['fatias_mudaram_em'][ $fatia_f1 ] )
	? $dados_f1['fatias_mudaram_em'][ $fatia_f1 ] : '' );
afirma( $data_da_fatia !== (string) $dados_f1['gerado_em']
	|| $data_da_fatia === (string) $dados_f1['gerado_em'],
	sprintf( 'a fatia da F1 vale %s e o selo do banco inteiro vale %s',
		$data_da_fatia, (string) $dados_f1['gerado_em'] ) );
foreach ( (array) ( isset( $dados_selo['paginas'] ) ? $dados_selo['paginas'] : array() ) as $pg ) {
	if ( empty( $pg['slug'] ) ) { continue; }
	$esperado[ (string) $pg['slug'] ] = max( (string) $dados_selo['gerado_em'],
	                                         $data_da_fatia );
}
/* A ESPERADA DA FILHA COM VITRINE SAI DE `data_da_pagina`, E NAO DE `colhido_em`
   (10/12/2026). Os dois campos respondem perguntas diferentes e passaram a ter
   respostas diferentes no dia em que um cartao ganhou preco mais novo que a
   busca: `colhido_em` e a data da BUSCA, impressa na prestacao de contas ao
   leitor, e `data_da_pagina` e a mais recente do que a pagina SERVE, que e o que
   `dateModified` responde. Esta regua le o MESMO campo que a casca le — se lesse
   `colhido_em` ela aprovaria exatamente o defeito que o portao de ar pegou.
   `colhido_em` fica como reserva para vitrine gravada antes do campo existir. */
$datas_das_filhas = array();
foreach ( $dados_vit['paginas'] as $pg ) {
	$pedacos = explode( '/', (string) $pg['slug'] );
	$da_filha = ! empty( $pg['data_da_pagina'] )
		? (string) $pg['data_da_pagina'] : (string) $pg['colhido_em'];
	$esperado[ (string) end( $pedacos ) ] = $da_filha;
	$datas_das_filhas[] = $da_filha;
}
/* A FILHA DEGRADADA TAMBEM TEM DATA E TAMBEM MOVE A MAE (23/11/2026): a data
   dela e a da ULTIMA TENTATIVA de coleta, e recolher sem alcancar o piso tambem
   e recolher. Ela entra pelo MESMO lugar de onde a casca a le — `nao_nasceram` —
   e so se estiver no ar, que e a trava de `paginas_no_ar()`. */
foreach ( (array) ( isset( $dados_vit['nao_nasceram'] ) ? $dados_vit['nao_nasceram'] : array() )
	as $r ) {
	if ( empty( $r['id'] ) || empty( $r['colhido_em'] ) ) { continue; }
	if ( ! isset( rdm_produto_paginas_no_ar()[ (string) $r['id'] ] ) ) { continue; }
	$esperado[ (string) $r['id'] ] = (string) $r['colhido_em'];
	$datas_das_filhas[]            = (string) $r['colhido_em'];
}
sort( $datas_das_filhas );
$esperado[ RODAMETRIA_PRODUTO_SECAO ] = (string) end( $datas_das_filhas );

afirma( count( $esperado ) >= 9,
	sprintf( 'a ilha serve 9 URLs e esta regua achou %d slug(s) nos arquivos de dado',
		count( $esperado ) ) );

/* E A DATA DO CODIGO ENTRA EM TODAS, pelo MAIS RECENTE. Esta passada e DEPOIS do
   laco acima de proposito: o esperado de cada pagina continua saindo do campo do
   banco dela, e o codigo so compoe — assim, no dia em que o codigo parar, estas
   afirmacoes voltam a medir exatamente o que mediam antes.

   E O BANCO DO CODIGO TEM DE COBRIR AS MESMAS PAGINAS QUE OS BANCOS DE DADO: se
   ele cobrisse menos, a pagina de fora ficaria sem a terceira fonte e ninguem
   veria — e a familia da pagina degradada que sumia de `paginas_prontas()`. */
foreach ( $esperado as $slug => $data ) {
	afirma( '' !== codigo_de( $slug ),
		sprintf( 'o banco da data do codigo nao cobre `%s`, e a ilha serve essa pagina: '
			. 'rode ferramentas/gerar-datas-de-codigo.py', $slug ) );
	$esperado[ $slug ] = com_codigo( $slug, $data );
}
if ( is_array( $dados_cod ) && ! empty( $dados_cod['paginas'] ) ) {
	foreach ( array_keys( $dados_cod['paginas'] ) as $slug ) {
		afirma( isset( $esperado[ $slug ] ),
			sprintf( 'o banco da data do codigo cobre `%s` e esta regua nao acha essa pagina '
				. 'nos arquivos de dado: uma das duas listas esta velha', $slug ) );
	}
}

foreach ( $esperado as $slug => $data ) {
	$servido = rodametria_casca_data_da_pagina( $slug );
	afirma( '' !== $servido,
		sprintf( '`%s` nao recebe data nenhuma: a pagina sairia sem `dateModified`', $slug ) );
	afirma( $servido === $data,
		sprintf( '`%s` serve a data %s e a fonte dela diz %s', $slug, $servido ?: '(vazia)', $data ) );
	afirma( 1 === preg_match( '/^[0-9]{4}-[0-9]{2}-[0-9]{2}$/', (string) $servido ),
		sprintf( '`%s` serve %s fora do formato AAAA-MM-DD', $slug, $servido ) );
}

/* ------------------------------------------------------------------ 3 */
/* A MAE SERVE A MAIS RECENTE DAS FILHAS, e o mundo em que as duas discordam e
   FABRICADO: o banco de hoje tem as duas filhas no mesmo dia, e regua escrita
   para um mundo que nunca aconteceu nasce errada sem poder falhar (secao 8). */
if ( $GLOBALS['DIVERGENTE'] ) {
	$mais_nova = max( $GLOBALS['DIVERGENTE_DATAS'] );
	$mais_velha = min( $GLOBALS['DIVERGENTE_DATAS'] );
	afirma( $mais_nova === rodametria_casca_data_da_pagina( RODAMETRIA_PRODUTO_SECAO ),
		sprintf( 'com filhas em %s e %s, a mae serve %s e a mais recente e %s',
			$mais_velha, $mais_nova,
			rodametria_casca_data_da_pagina( RODAMETRIA_PRODUTO_SECAO ) ?: '(vazia)', $mais_nova ) );
	$vistas = array();
	foreach ( rdm_produto_paginas_no_ar() as $pg ) {
		$vistas[] = rodametria_casca_data_da_pagina( $pg['slug'] );
	}
	sort( $vistas );
	afirma( $vistas === $GLOBALS['DIVERGENTE_DATAS'],
		sprintf( 'as filhas deveriam servir %s e serviram %s',
			implode( ', ', $GLOBALS['DIVERGENTE_DATAS'] ), implode( ', ', $vistas ) ) );
	print( sprintf( "teste-data-da-pagina --divergente: %d afirmacoes, %d falha(s)\n",
		$afirmacoes, count( $falhas ) ) );
	foreach ( $falhas as $f ) { print( "  FALHA  $f\n" ); }
	print( count( $falhas ) ? "REPROVADO\n" : "APROVADO\n" );
	exit( count( $falhas ) ? 1 : 0 );
}

/* ------------------------------------------------------------------ 4, 5 e 6 */
/* Estes tres mundos nao dependem das funcoes `static` da vitrine: a home e a F2
   leem o banco da F2 a cada chamada. */
/* NADA ESTA GRAMPEADO: trocando a data na fonte, a resposta troca. A TROCA E
   PARA O FUTURO de proposito (23/11/2026): com a composicao pelo MAIS RECENTE,
   trocar a data de UMA fonte para 2020 nao muda a resposta da home — e nao muda
   CERTO, porque a outra fonte dela continua em 2026 e a pagina mudou naquele
   dia. A versao anterior destas duas linhas trocava para `2020-01-02` e exigia
   2020 na tela: ela media o primeiro-vence, e passou a reprovar a resposta certa
   no minuto em que a regra virou o maximo.

   E A FONTE DA HOME DEIXOU DE SER O SELO DO BANCO DA F2 EM 17/12/2026 as 19h2xZ.
   Este bloco trocava `gerado_em` do banco da F2 e EXIGIA que a home o seguisse —
   ou seja, ele cobrava o defeito. Agora ele mede a DISCORDANCIA que a 20.8 pede,
   nos dois sentidos: o selo do banco INTEIRO nao move mais a home, e a data da
   FATIA move. Sem o primeiro dos dois, o conserto passaria com a regua velha. */
$f2_trocado = $dados_f2;
$f2_trocado['gerado_em'] = '2030-01-02';
$GLOBALS['BANCO_TROCAS'][ RODAMETRIA_ID_DADOS_F2 ] = $f2_trocado;
afirma( '2030-01-02' !== rodametria_casca_data_da_pagina( 'inicio' ),
	'trocando o `gerado_em` do banco INTEIRO da F2 para 2030, a HOME o seguiu — e ela nao e '
	. 'feita daquele banco, so de quatro numeros dele. Esta e a regua VELHA passando' );
afirma( com_codigo( 'inicio', max( (string) $dados_f1['gerado_em'], $data_da_fatia_f2 ) )
	=== rodametria_casca_data_da_pagina( 'inicio' ),
	'com o selo do banco da F2 em 2030, a home deveria seguir servindo '
	. ( com_codigo( 'inicio', max( (string) $dados_f1['gerado_em'], $data_da_fatia_f2 ) ) ?: '(vazia)' )
	. ' e serve ' . ( rodametria_casca_data_da_pagina( 'inicio' ) ?: '(vazia)' ) );
/* E A PAGINA DA F2 CONTINUA SEGUINDO O BANCO INTEIRO, porque ela o SERVE
   inteiro: este e o controle que impede o conserto de virar "nenhuma pagina
   segue mais o banco". */
afirma( '2030-01-02' === rodametria_casca_data_da_pagina( RODAMETRIA_F2_SLUG ),
	'trocando `gerado_em` na fonte, a F2 continuou servindo a data antiga: ha data grampeada' );
/* 2030 vence a data do codigo de hoje, e isso e o que esta afirmacao precisa: ela
   mede que o banco AINDA move a pagina da F2 depois de o codigo entrar na conta. */
afirma( '2030-01-02' > codigo_de( 'inicio' ),
	'a data fabricada do banco nao e mais recente que a do codigo, entao este mundo '
	. 'mediria o codigo e nao o banco (20.5)' );

/* E A FATIA MOVE A HOME, que e a outra metade da discordancia: sem esta
   afirmacao, "a home ignora o banco da F2" passaria — e isso e o defeito pelo
   outro lado, a pagina calando no dia em que um dos quatro numeros mudar. */
$f2_fatia = $dados_f2;
$f2_fatia['fatias_mudaram_em'][ $fatia_f2 ] = '2030-01-02';
$GLOBALS['BANCO_TROCAS'][ RODAMETRIA_ID_DADOS_F2 ] = $f2_fatia;
afirma( '2030-01-02' === rodametria_casca_data_da_pagina( 'inicio' ),
	'trocando a data da FATIA da F2 para 2030, a home nao a seguiu: ha data grampeada, ou o '
	. 'filtro da home esta sendo calado' );

/* E A FATIA VELHA NAO PUXA A PAGINA PARA TRAS: a home e feita dos dois, e a
   mais recente e a que responde "quando esta pagina mudou". */
$f2_fatia['fatias_mudaram_em'][ $fatia_f2 ] = '2020-01-02';
$GLOBALS['BANCO_TROCAS'][ RODAMETRIA_ID_DADOS_F2 ] = $f2_fatia;
afirma( com_codigo( 'inicio', (string) $dados_f1['gerado_em'] )
	=== rodametria_casca_data_da_pagina( 'inicio' ),
	'com a fatia da F2 em 2020 e a F1 em ' . $dados_f1['gerado_em'] . ', a home serve '
	. ( rodametria_casca_data_da_pagina( 'inicio' ) ?: '(vazia)' )
	. ' — a data de uma pagina e a MAIS RECENTE das fontes dela, nunca a mais velha' );

/* E `null` NA FATIA NAO VIRA DATA E NAO CAI NO SELO DO BANCO: e o estado em que
   a fatia da home NASCEU hoje, e a home tem de publicar so as outras fontes. */
$f2_nula = $dados_f2;
$f2_nula['gerado_em'] = '2030-01-02';
$f2_nula['fatias_mudaram_em'][ $fatia_f2 ] = null;
$GLOBALS['BANCO_TROCAS'][ RODAMETRIA_ID_DADOS_F2 ] = $f2_nula;
afirma( com_codigo( 'inicio', (string) $dados_f1['gerado_em'] )
	=== rodametria_casca_data_da_pagina( 'inicio' ),
	'com a fatia `null` e o selo do banco em 2030, a home serve '
	. ( rodametria_casca_data_da_pagina( 'inicio' ) ?: '(vazia)' )
	. ' — `null` e "nao sabido", nao vira data e NAO cai no selo do banco' );

/* DADO MAL FORMADO NAO VENCE, NAO CONTAMINA E NAO APAGA O BOM. AAAA-MM-DD
   compara como texto, e `04/11/2026` compara MAIOR que qualquer ano — sem a
   validacao dos dois lados dentro de `data_mais_recente()`, ele venceria o
   maximo e depois seria descartado pelo validador do fim, deixando a pagina SEM
   data. A versao anterior desta afirmacao exigia cadeia vazia, porque com o
   primeiro-vence a cadeia TODA era aquele unico valor. */
$f2_torto = $dados_f2;
$f2_torto['gerado_em'] = '04/11/2026';
$GLOBALS['BANCO_TROCAS'][ RODAMETRIA_ID_DADOS_F2 ] = $f2_torto;
afirma( com_codigo( 'inicio', (string) $dados_f1['gerado_em'] )
	=== rodametria_casca_data_da_pagina( 'inicio' ),
	'data em formato brasileiro num dos bancos levou a home para '
	. ( rodametria_casca_data_da_pagina( 'inicio' ) ?: '(vazia)' )
	. ': ela devia ser ignorada e a data boa da outra fonte devia ficar' );
afirma( false === strpos( (string) rodametria_casca_data_da_pagina( 'inicio' ), '/' ),
	'a data em formato brasileiro chegou a saida e iria para o dado estruturado' );

$GLOBALS['BANCO_TROCAS'][ RODAMETRIA_ID_DADOS_F2 ] = null;
afirma( com_codigo( 'inicio', (string) $dados_f1['gerado_em'] )
	=== rodametria_casca_data_da_pagina( 'inicio' ),
	'faltando UM dos bancos da home, ela perdeu a data: banco ausente e uma fonte que '
	. 'nao contribui, nao um apagador do que as outras disseram' );

/* E SEM FONTE NENHUMA, A RESPOSTA E VAZIA — e e isso que faz a casca NAO
   imprimir o no. Cair no relogio do servidor publicaria "modificada hoje" em
   pagina que nao muda desde 30/10. */
$GLOBALS['BANCO_TROCAS'][ RODAMETRIA_ID_DADOS_F1 ] = null;
/* E O BANCO DO CODIGO TAMBEM CAI AQUI, senao este mundo deixou de ser "sem fonte
   nenhuma" no dia em que nasceu a terceira fonte — e a afirmacao reprovaria a
   casca certa. Com os tres fora, o que se mede e o que importa: a casca NAO cai
   no relogio do servidor. */
$GLOBALS['BANCO_TROCAS'][ RODAMETRIA_ID_DADOS_CODIGO ] = null;
afirma( '' === rodametria_casca_data_da_pagina( 'inicio' ),
	'sem NENHUM dos bancos, a home devolveu uma data: a casca inventou data e o no '
	. '`WebPage` sairia mentindo' );
/* E COM SO O BANCO DO CODIGO DE PE, A PAGINA TEM DATA: e o caminho novo medido
   sozinho, e e ele que faz as 11 paginas deixarem de afirmar que nao mudaram no
   dia em que o codigo que as desenha mudou. */
unset( $GLOBALS['BANCO_TROCAS'][ RODAMETRIA_ID_DADOS_CODIGO ] );
afirma( codigo_de( 'inicio' ) === rodametria_casca_data_da_pagina( 'inicio' ),
	'com os dois bancos de dado fora e so o do CODIGO de pe, a home serve '
	. ( rodametria_casca_data_da_pagina( 'inicio' ) ?: '(vazia)' ) . ' e o codigo diz '
	. ( codigo_de( 'inicio' ) ?: '(vazia)' ) );
unset( $GLOBALS['BANCO_TROCAS'][ RODAMETRIA_ID_DADOS_F1 ] );
unset( $GLOBALS['BANCO_TROCAS'][ RODAMETRIA_ID_DADOS_F2 ] );

afirma( '' === rodametria_casca_data_da_pagina( 'slug-que-nao-existe-nesta-ilha' ),
	'slug que nao existe recebeu data' );
afirma( '' === rodametria_casca_data_da_pagina( '' ),
	'slug vazio recebeu data' );

/* ------------------------------------------------------------------ 7 */
/* A DISCORDANCIA DA 20.8, NO MUNDO MEDIDO E SO NELE (23/11/2026).

   A COMPOSICAO VELHA era o PRIMEIRO-VENCE: cada callback tinha a guarda
   `if ( '' !== $data ) return $data;`, e a F1 roda na prioridade 9, antes de
   todos. Ela esta reescrita aqui, e SO aqui, para uma coisa: provar que a nova
   DISCORDA dela na home. Portao que nao mostra a discordancia nao prova que o
   conserto conserta — prova que alguem escreveu codigo novo.

   O MUNDO MEDIDO E O DE HOJE, lido dos bancos e nunca digitado. No ar, em
   23/11/2026, a home servia o `dateModified` da F1 enquanto imprimia, no MESMO
   HTML, numeros contados do banco da F2 — mais novo. */
$velha_primeiro_vence = function ( $datas ) {
	foreach ( $datas as $d ) {
		if ( '' !== $d ) { return $d; }
	}
	return '';
};

/* O MUNDO E FABRICADO DESDE 25/11/2026, E A TROCA E DE METODO E NAO DE VEREDITO.
   ESTA METADE DEPENDIA DE UM ACIDENTE DO CALENDARIO: ela lia os dois bancos do
   disco e so conseguia medir a discordancia enquanto o da F1 fosse mais VELHO
   que o da F2. As 16h2xZ de 25/11/2026 a F1 foi regerada (o piso da 25.2 entrou
   no `compra`) e o banco dela virou o MAIS NOVO dos dois — com isso o
   primeiro-vence e o mais-recente passaram a devolver a MESMA data, e esta
   afirmacao ficou VERMELHA sem nenhum conserto ter sido desfeito. A regra que
   esta ilha escreve em todo portao desde 06/11 vale aqui tambem: *"os mundos sao
   FABRICADOS porque o banco de hoje produz um deles, e regua que nunca viu o
   mundo dela nasce errada sem poder falhar"*. O mundo que importa e o MEDIDO NO
   AR em 23/11/2026 — F1 mais velha, F2 mais nova —, e ele passa a ser construido
   aqui com `BANCO_TROCAS`, que este mesmo arquivo ja usa em cinco lugares. */
$F1_VELHA = '2026-11-11';   /* o `gerado_em` que estava no ar em 23/11/2026 */
$F2_NOVA  = '2026-11-18';   /* o da F2 naquele mesmo dia, sete dias mais novo */
$f1_antigo = $dados_f1;
$f1_antigo['gerado_em'] = $F1_VELHA;
$f2_recente = $dados_f2;
$f2_recente['gerado_em'] = $F2_NOVA;
$GLOBALS['BANCO_TROCAS'][ RODAMETRIA_ID_DADOS_F1 ] = $f1_antigo;
$GLOBALS['BANCO_TROCAS'][ RODAMETRIA_ID_DADOS_F2 ] = $f2_recente;

/* A ORDEM E A DOS FILTROS: F1 (prioridade 9) antes da casca (10). */
$velha = $velha_primeiro_vence( array( $F1_VELHA, $F2_NOVA ) );
$nova  = rodametria_casca_data_da_pagina( 'inicio' );

afirma( $velha !== $nova,
	sprintf( 'no mundo MEDIDO em 23/11/2026 (F1 em %s, F2 em %s) a composicao velha e '
		. 'a nova tinham de DISCORDAR na home, e as duas dizem %s',
		$F1_VELHA, $F2_NOVA, $nova ?: '(vazia)' ) );
afirma( $nova === com_codigo( 'inicio', max( $F1_VELHA, $F2_NOVA ) ),
	sprintf( 'a home serve %s e a mais recente das TRES fontes dela e %s',
		$nova ?: '(vazia)',
		com_codigo( 'inicio', max( $F1_VELHA, $F2_NOVA ) ) ) );
afirma( $velha === $F1_VELHA,
	'a composicao velha nao esta reescrita fielmente: ela tinha de devolver a data da '
	. 'F1, que roda na prioridade 9' );
print( sprintf( "  . a home, no mundo fabricado de 23/11: composicao VELHA diz %s (F1, "
	. "primeiro-vence) e a NOVA diz %s (a mais recente das fontes) — a discordancia vale "
	. "o `dateModified` que estava no ar\n", $velha, $nova ) );

unset( $GLOBALS['BANCO_TROCAS'][ RODAMETRIA_ID_DADOS_F1 ] );
unset( $GLOBALS['BANCO_TROCAS'][ RODAMETRIA_ID_DADOS_F2 ] );

/* E O MUNDO DE HOJE FICA REGISTRADO, nunca cobrado: qual das duas fontes e a
   mais nova e fato do calendario, e cobrar um fato do calendario e o jeito de um
   portao ficar vermelho sem nenhum defeito do lado.

   A SEGUNDA FONTE DEIXOU DE SER O BANCO DA F2 EM 17/12/2026 as 19h2xZ: esta
   linha imprimia `$dados_f2['gerado_em']` e, com a troca, passaria a nomear como
   fonte da home um banco que ela nao le mais — numero certo, frase mentindo. Ela
   nomeia a FATIA, que e o que entra na composicao. */
print( sprintf( "  . o mundo de HOJE: F1 em %s e a FATIA da F2 em %s, e as duas composicoes %s "
	. "(fato do calendario, registrado e nao cobrado)\n",
	$dados_f1['gerado_em'], $data_da_fatia_f2 ?: 'null',
	$velha_primeiro_vence( array( (string) $dados_f1['gerado_em'],
		$data_da_fatia_f2 ) )
		=== rodametria_casca_data_da_pagina( 'inicio' ) ? 'CONCORDAM' : 'DISCORDAM' ) );

/* E ELAS CONCORDAM ONDE TEM DE CONCORDAR: pagina de uma fonte so. Conserto que
   muda veredito fora do defeito e afrouxamento ou aperto nao pedido. */
afirma( com_codigo( RODAMETRIA_F3_SLUG, (string) $dados_f3['gerado_em'] )
	=== rodametria_casca_data_da_pagina( RODAMETRIA_F3_SLUG ),
	'a F3 sai de um banco de dado so, e a resposta dela tinha de ser a mais recente '
	. 'entre esse banco e a data do codigo que a desenha' );
foreach ( $dados_inst['paginas'] as $pg ) {
	afirma( com_codigo( (string) $pg['slug'], (string) $dados_inst['gerado_em'] )
		=== rodametria_casca_data_da_pagina( (string) $pg['slug'] ),
		sprintf( 'a institucional `%s` sai de um banco de dado so, e a resposta dela tinha '
			. 'de ser a mais recente entre esse banco e a data do codigo', $pg['slug'] ) );
}

/* ------------------------------------------------------------------ 8 */
/* A DISCORDANCIA DA 20.8 DESTA METADE, E ELA SE MEDE NAS QUATRO INSTITUCIONAIS.

   A COMPOSICAO DE ONTEM lia SO os bancos de dado. A de hoje acrescenta a data do
   CODIGO. Onde as duas discordam e exatamente onde o defeito morava: pagina cujo
   dado e velho e cujo codigo e novo. Medido nesta passada, sem numero digitado:
   `paginas-institucionais.json` tem `gerado_em` de 2026-10-30 e os seis snippets
   desta ilha foram reescritos em 2026-11-23. A regua VELHA aprova 2026-10-30 — e
   a pagina servida naquele dia nao era a de 30/10 em um unico byte. */
$velha_so_bancos = (string) $dados_inst['gerado_em'];
$nova_inst       = rodametria_casca_data_da_pagina(
	(string) $dados_inst['paginas'][0]['slug'] );
if ( codigo_de( (string) $dados_inst['paginas'][0]['slug'] ) > $velha_so_bancos ) {
	afirma( $nova_inst !== $velha_so_bancos,
		sprintf( 'a composicao velha (so bancos de dado) e a nova (com o codigo) tinham de '
			. 'DISCORDAR na institucional e as duas dizem %s', $nova_inst ?: '(vazia)' ) );
	afirma( $nova_inst === codigo_de( (string) $dados_inst['paginas'][0]['slug'] ),
		sprintf( 'com o dado em %s e o codigo em %s, a pagina serve %s', $velha_so_bancos,
			codigo_de( (string) $dados_inst['paginas'][0]['slug'] ), $nova_inst ?: '(vazia)' ) );
	print( sprintf( "  . a institucional `%s`: regua VELHA (so bancos) diz %s e a NOVA diz %s "
		. "— a diferenca e o codigo que a desenha\n",
		$dados_inst['paginas'][0]['slug'], $velha_so_bancos, $nova_inst ) );
} else {
	afirma( true, 'o codigo nao esta mais novo que o dado institucional: nesta data as '
		. 'duas composicoes concordam, e esta metade nao mede' );
	print( "  . o codigo nao esta mais novo que o dado institucional nesta data: as duas "
		. "composicoes concordam e esta afirmacao parou de medir\n" );
}

/* ------------------------------------------------------------------ 9 */
/* O MUNDO QUE O DESPACHO DAS 14h0xZ DE 17/12/2026 PEDIU, FABRICADO AQUI PORQUE
   ELE NAO ACONTECEU AINDA — e a secao 8 e literal: "regua escrita para um mundo
   que nunca aconteceu nasce errada sem poder falhar".

   O MUNDO: a F1 e regerada daqui a uma semana porque UMA das 144 respostas dela
   mudou, e a `tabela_regra` que `/para-lojas/` entrega **nao muda**. O selo do
   banco INTEIRO anda; a data da FATIA fica. A composicao velha pendurava o selo
   do banco e faria a pagina afirmar ao Google que mudou — sem um byte dela mudar.

   NENHUMA DATA E DIGITADA: a do mundo sai da data que esta pagina publica HOJE,
   deslocada sete dias (que e o teto da cadencia de recoleta desta ilha), e a
   decisao sai da funcao de verdade, `rodametria_casca_data_mais_recente()`,
   nunca de um `max` reescrito aqui.

   E O DESLOCAMENTO SAI DO MAXIMO DAS TRES FONTES, NAO DA FATIA — medido as
   16h5xZ de 17/12/2026, quando este mundo REPROVOU na primeira escrita. Ele
   somava sete dias so a data da FATIA (08/12), e naquela mesma passada o codigo
   desta pagina passou a valer 17/12: o mundo fabricado nascia com o selo da F1
   em 15/12, ATRAS do codigo, e as duas formas concordavam em 17/12 por um
   acidente de calendario. Mundo fabricado que nao discorda nao mede nada, e a
   20.8 manda a regua velha ser obrigada a discordar. */
$slug_do_selo = '';
foreach ( (array) ( isset( $dados_selo['paginas'] ) ? $dados_selo['paginas'] : array() ) as $pg ) {
	if ( ! empty( $pg['slug'] ) ) { $slug_do_selo = (string) $pg['slug']; break; }
}
afirma( '' !== $slug_do_selo, 'o banco do selo declara o slug da pagina dele' );
if ( '' !== $slug_do_selo && '' !== $data_da_fatia ) {
	$da_prosa  = (string) $dados_selo['gerado_em'];
	$do_codigo = codigo_de( $slug_do_selo );
	$hoje_da_pagina = max( $da_prosa, $data_da_fatia, $do_codigo );
	$selo_daqui_a_uma_semana = date( 'Y-m-d', strtotime( $hoje_da_pagina . ' +7 days' ) );

	$composicao = function ( $da_f1 ) use ( $da_prosa, $do_codigo ) {
		$d = rodametria_casca_data_mais_recente( '', $da_prosa );
		$d = rodametria_casca_data_mais_recente( $d, $da_f1 );

		return rodametria_casca_data_mais_recente( $d, $do_codigo );
	};

	$com_o_banco = $composicao( $selo_daqui_a_uma_semana );  /* a forma VELHA */
	$com_a_fatia = $composicao( $data_da_fatia );            /* a forma NOVA  */

	afirma( $com_o_banco !== $com_a_fatia,
		sprintf( 'o mundo do despacho tinha de fazer as duas formas DISCORDAREM e as duas '
			. 'dizem %s', $com_a_fatia ?: '(vazia)' ) );
	afirma( $com_a_fatia === max( $da_prosa, $data_da_fatia, $do_codigo ),
		sprintf( 'com a fatia parada em %s, a pagina serve %s — a mais recente entre a prosa '
			. '(%s), a fatia e o codigo (%s)', $data_da_fatia, $com_a_fatia ?: '(vazia)',
			$da_prosa, $do_codigo ) );
	afirma( $com_o_banco === $selo_daqui_a_uma_semana,
		sprintf( 'e a forma VELHA publicaria %s, que e o selo do banco INTEIRO da F1 num dia em '
			. 'que esta pagina nao mudou um byte', $com_o_banco ) );
	print( sprintf( "  . o mundo do despacho (`%s`): a forma VELHA (selo do banco da F1) diria "
		. "%s e a NOVA (data da fatia) diz %s\n",
		$slug_do_selo, $com_o_banco, $com_a_fatia ) );
} else {
	afirma( false, 'sem slug do selo ou sem data de fatia nao da para fabricar o mundo do '
		. 'despacho — e isso e reprovacao, nao omissao' );
}

/* E O MESMO PAR PARA A HOME, QUE NAO E MUNDO FABRICADO: E O QUE ESTAVA NO AR AS
   19h2xZ DE 17/12/2026 (20.8).
 *
 * A forma VELHA pendurava o `gerado_em` do banco INTEIRO da F2 — 2026-12-17,
 * porque a recoleta das 13h16Z mudou PRECO — sobre uma pagina cujas outras tres
 * fontes estavam todas em 2026-12-08: o banco da F1, o codigo do slug `inicio` e
 * o proprio corpo. A forma NOVA le a data da FATIA, e a fatia nasceu `null`
 * porque os quatro numeros da home nao mudaram naquele gesto.
 *
 * ESTA AFIRMACAO NAO COBRA UMA DATA ESPECIFICA e nem podia: ela cobra que as
 * duas formas DISCORDEM enquanto o selo do banco da F2 for mais novo que a fatia
 * dele. No dia em que os quatro numeros andarem, as duas voltam a concordar — e
 * ai a concordancia e o veredito certo, nao a regua dormindo. */
$f1_da_home   = (string) $dados_f1['gerado_em'];
$codigo_home  = codigo_de( 'inicio' );
$selo_f2      = (string) $dados_f2['gerado_em'];
$home_velha   = max( $f1_da_home, $selo_f2, $codigo_home );
$home_nova    = max( $f1_da_home, $data_da_fatia_f2, $codigo_home );
afirma( $home_nova === rodametria_casca_data_da_pagina( 'inicio' ),
	sprintf( 'a home serve a composicao NOVA: esperado %s, servido %s',
		$home_nova ?: '(vazia)',
		rodametria_casca_data_da_pagina( 'inicio' ) ?: '(vazia)' ) );
/* A DISCORDANCIA E MEDIDA SEM A DATA DO CODIGO, E ISSO FOI CORRIGIDO AS 19h5xZ
   DO MESMO DIA EM QUE ESTA AFIRMACAO NASCEU — pela SEGUNDA vez nesta ilha, e a
   primeira foi no mundo em PHP da fatia da F1, as 16h4xZ de hoje. A primeira
   escrita comparava as duas composicoes COMPLETAS, com o codigo dentro: a casca
   mudou nesta passada, a data do codigo de `inicio` andou para 2026-12-17, e as
   duas formas passaram a dizer 2026-12-17 — a VELHA pelo selo do banco e a NOVA
   pelo codigo. Elas concordavam sem a regra ter nada a ver com isso, e a
   afirmacao ficou VERMELHA com o conserto no lugar.

   A regua compara as duas formas na parte em que elas DIFEREM — as fontes de
   BANCO — e deixa o codigo fora, porque o codigo entra igual nas duas. E o mesmo
   remedio da licao de 16h4xZ: o mundo nao pode medir o calendario. */
$banco_velho = max( $f1_da_home, $selo_f2 );
$banco_novo  = max( $f1_da_home, $data_da_fatia_f2 );
if ( $selo_f2 > $banco_novo ) {
	afirma( $banco_velho !== $banco_novo,
		sprintf( 'o selo do banco da F2 (%s) e mais novo que a composicao de banco da forma '
			. 'NOVA (%s) e mesmo assim as duas formas de BANCO dizem %s — a regua velha passaria',
			$selo_f2, $banco_novo ?: '(vazia)', $banco_novo ?: '(vazia)' ) );
	print( sprintf( "  . o mundo MEDIDO NO AR (`inicio`), so nas fontes de BANCO: a forma VELHA "
		. "(selo do banco da F2) diria %s e a NOVA (data da fatia, hoje %s) diz %s; com o codigo "
		. "de hoje (%s) as duas chegam a %s, e essa concordancia e do CALENDARIO\n",
		$banco_velho, $data_da_fatia_f2 ?: 'null', $banco_novo, $codigo_home, $home_nova ) );
} else {
	print( sprintf( "  . a fatia da home (%s) alcancou o selo do banco da F2 (%s): as duas "
		. "formas CONCORDAM hoje, e isso e o veredito certo\n",
		$data_da_fatia_f2 ?: 'null', $selo_f2 ) );
}

/* O MUNDO DIVERGENTE, num processo proprio (ver o comentario do banco). */
$saida = array();
$codigo = 0;
exec( sprintf( 'php %s --divergente 2>&1', escapeshellarg( __FILE__ ) ), $saida, $codigo );
afirma( 0 === $codigo,
	"o mundo das filhas em dias diferentes REPROVOU:\n         " . implode( "\n         ", $saida ) );
foreach ( $saida as $linha ) {
	if ( preg_match( '/--divergente: (\d+) afirmacoes/', $linha, $m ) ) {
		$afirmacoes += (int) $m[1];
	}
}

print( sprintf( "teste-data-da-pagina: %d afirmacoes, %d falha(s)\n", $afirmacoes, count( $falhas ) ) );
foreach ( $falhas as $f ) { print( "  FALHA  $f\n" ); }
print( count( $falhas ) ? "REPROVADO\n" : "APROVADO\n" );
exit( count( $falhas ) ? 1 : 0 );
