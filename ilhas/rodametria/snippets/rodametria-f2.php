<?php
/**
 * RODAMETRIA — F2: "QUANTOS KM ELE FAZ DE VERDADE?"
 *
 * A primeira ferramenta desta ilha a ir ao ar, e a primeira pagina que um
 * visitante ve. A ordem da tela e a da 32.1, de cima para baixo: trilha e H1,
 * uma frase de promessa, o FORMULARIO ja preenchido, a CAIXA DE RESULTADO ja
 * pre-renderizada, o BLOCO DE COMPRA, a tabela visivel, e o resto em <details>.
 *
 * POR QUE A F2 E NAO A F1, e e decisao registrada e nao atalho: o limiar legal
 * da F1 esta `pendente` — o texto oficial da Resolucao Contran nao abre pelo
 * canal de leitura desta nuvem (medido em 28/10 e remedido em 29/10/2026, cinco
 * dominios oficiais em recusa). A especificacao desta ilha diz, com todas as
 * letras: "A F1 segue sem poder ir ao ar. A F2 e a F3 podem ir ao ar". E a F3
 * depende de `carga_max_kg`, que so tres registros do banco declaram, nenhum
 * deles com oferta aberta.
 *
 * ESTE ARQUIVO NAO DIGITA UM NUMERO E NAO ESCREVE UMA FRASE DE RESPOSTA. Tudo
 * vem da option que o Sync grava de `dados/f2-respostas.json`, que por sua vez
 * e escrito por `ferramentas/gerar-f2.py` a partir de `ferramentas/
 * f2-referencia.py` e de `dados/constantes.json`. E a regra da secao 8 do
 * ARQUIPELAGO.md: para cada campo publicado, aponte quem e a fonte, e numero de
 * tela nasce contado, nunca digitado.
 *
 * E O JS ESTA NO RODAPE, NUNCA DENTRO DO SHORTCODE. O WordPress roda os filtros
 * do the_content sobre o retorno do shortcode e troca && por &#038;&#038;,
 * matando o script — foi o defeito que derrubou cinco calculadoras da Aquametria
 * em 08/09/2026.
 */

/* 1.13.0 (13/11/2026) — ESTA PAGINA PASSOU A LER O PROPRIO ENDERECO, NO
   NAVEGADOR. O formulario e `method="get"` e manda os cinco campos para a URL
   desde que nasceu, e a pagina NAO LIA NENHUM: quem chegava pelo convite da F3
   ou por um endereco compartilhado via a pagina ignorar os numeros que ela
   mesma havia posto la. O que entra e sempre numero de LEITOR — digitado aqui
   ou declarado na F3 —, a validacao sai do PROPRIO controle (`select` pela
   lista de `option`, campo numerico pelos proprios `min`/`max`) e o SERVIDOR
   continua nao escrevendo valor nenhum: o HTML entregue e byte por byte o de
   antes, o que protege a 32.3 e mantem fechado o item 2 do despacho de 13/11.
   Portao: `ferramentas/teste-passagem-de-peso.mjs`.

   1.6.0 (06/11/2026) — A 32.1-b CHEGOU AQUI, E ELA E DE HOJE PELA MANHA.
   Os CINCO campos do formulario ganharam o prefixo da ilha (`v` -> `rdm_v`,
   `ah` -> `rdm_ah`, `peso` -> `rdm_peso`, `relevo` -> `rdm_relevo`, `aut` ->
   `rdm_aut`) e a pagina passou a servir o `<noscript>` que a segunda metade da
   regra exige. NENHUM DOS CINCO COLIDIA com query var do WordPress — foi
   medido, e os cinco respondiam 200 —, entao isto nao conserta um 404: fecha a
   CLASSE, que e o que a regra pede, e o risco que ela nomeia e "o proximo campo
   que alguem acrescentar". Quem cobrou foi `teste-formulario-da-ilha.py`, a
   primeira ponta do portao que a 32.1-b mandava existir e que nao existia.
   O JavaScript nao foi tocado: ele acha os campos por `data-rdm-f2-*`, nunca
   por `name`, e e por isso que a troca custou cinco linhas.

   1.5.0 (04/11/2026) — ESTA PAGINA DECLARA A DATA QUE PUBLICA, pendurando
   `gerado_em` do banco da F2 no filtro `rodametria_data_da_pagina` da casca
   (item 2 do despacho da ronda de 04/11). E o MESMO campo que o "Como sabemos"
   desta pagina ja imprimia em prosa — um fato, uma fonte (20.7). */
if ( ! defined( 'RODAMETRIA_F2_VERSAO' ) ) {
	define( 'RODAMETRIA_F2_VERSAO', '1.16.2' );
}

/* A VERSAO DESTE SNIPPET VAI AO AR, pelo filtro que a casca 1.6.0 abriu
 * (`rodametria_casca_versoes()`, e o porque esta escrito la por inteiro).
 *
 * A CHAVE E O `id` DO manifest.json, nao o nome da constante: o portao de ar
 * tem o manifest na mao, e casar por nome de constante o obrigaria a saber que
 * este arquivo abrevia o nome — a derivacao de cabeca que o espelho do manifest
 * se proibe de fazer.
 *
 * E O QUE ESTA LINHA MEDE E A ATIVACAO, nao o byte: se este snippet estiver
 * gravado e NAO ATIVADO (a 20.4, que custou sete paginas na clubedomosaico duas
 * vezes em tres dias), ele nao roda, este filtro nao e pendurado, e o `id`
 * SIMPLESMENTE NAO APARECE no /casca. A ausencia e o sinal. */
add_filter( 'rodametria_versoes', function ( $v ) {
	$v['rodametria-f2'] = RODAMETRIA_F2_VERSAO;

	return $v;
} );
if ( ! defined( 'RODAMETRIA_F2_SLUG' ) ) {
	define( 'RODAMETRIA_F2_SLUG', 'autonomia-patinete-eletrico' );
}

/* A pagina entra no mapa da casca por filtro: a casca nao conhece o nome dela. */
add_filter( 'rodametria_paginas', function ( $mapa ) {
	$mapa[ RODAMETRIA_F2_SLUG ] = array(
		'nome'        => 'Autonomia',
		'titulo'      => 'Quantos km o patinete elétrico faz de verdade — a conta por Wh',
		'tipo'        => 'ferramenta',
		'pai'         => 'inicio',
		'no_menu'     => false,
		/* ITENS 5 E 2 DO DESPACHO DE 30/10/2026, NA MESMA FRASE.
		   O 5: tinha 193 caracteres no HTML servido, contra o teto de 160 que o
		   portao de ar passou a cobrar. 151 agora, contados.
		   O 2: O PESO SAIU DA PROMESSA. Esta frase prometia "a faixa de km que da
		   para esperar com o seu peso", e o peso NAO entra em conta nenhuma — a
		   constante de consumo por quilo esta `pendente` e pela secao 10 nao pode
		   entrar em formula. O relevo, que FICOU na promessa, entra de verdade:
		   e o fator medido no estudo de Quito. Prometer o relevo e entregar o
		   relevo; prometer o peso era prometer o que nao se entrega. */
		'description' => 'Diga a tensão e a amperagem da bateria: a conta devolve os watt-hora '
			. 'e a faixa de km que dá para esperar no relevo do seu trajeto, ao lado do '
			. 'anúncio.',
	);

	return $mapa;
} );

if ( ! function_exists( 'rodametria_f2_na_pagina' ) ) {
function rodametria_f2_na_pagina() {
	return is_page( RODAMETRIA_F2_SLUG );
}
}

if ( ! function_exists( 'rodametria_f2_url' ) ) {
function rodametria_f2_url() {
	$u = rodametria_casca_url_do_slug( RODAMETRIA_F2_SLUG );

	return '' !== $u ? $u : home_url( '/' . RODAMETRIA_F2_SLUG . '/' );
}
}

/* ---------------------------------------------------------------------------
 * O FORMULARIO (32.1, item 3) — JA PREENCHIDO COM O CASO DE EXEMPLO
 *
 * As opcoes de V e Ah saem do banco publicado, nunca de uma lista escrita aqui:
 * formulario que oferece combinacao que nenhuma ficha declara convida a pessoa a
 * perguntar algo que a ilha nao mediu.
 * ------------------------------------------------------------------------- */

/**
 * OS ROTULOS DOS CAMPOS DESTA FERRAMENTA, NUM LUGAR SO (08/12/2026)
 *
 * Nasceu com o `WebApplication` da 5.3: o `featureList` dele enumera o que a
 * ferramenta recebe, e a primeira versao trazia *"Tensão da bateria (V)"* e
 * *"Amperagem da bateria (Ah)"* — PARECIDOS com os rotulos do formulario e nao
 * iguais a eles. Rotulo parecido e a 20.7 em miniatura: duas declaracoes do
 * mesmo fato, que comecam iguais e divergem no dia em que uma das duas e
 * editada. Agora o formulario e o JSON-LD leem a MESMA lista.
 *
 * A LISTA TEM OS CINCO CAMPOS DO FORMULARIO e o `featureList` leva QUATRO. O
 * quinto campo — `Km que o anúncio promete` — entrou nesta lista as 11h2xZ de
 * 08/12/2026, depois de a primeira versao do `WebApplication` ir ao ar sem ele:
 * medido no HTML servido da revisao 192, o formulario tem CINCO `<label>` e o
 * `featureList` levava tres. Ele e entrada de verdade (a conta compara a faixa
 * calculada com o numero que o anuncio declara), entao deixa-lo de fora era o
 * `featureList` sub-declarando o que a ferramenta recebe.
 *
 * `peso` FICA NA LISTA e sai do `featureList` de proposito: ele e um campo do
 * formulario (opcional) e NAO entra em conta nenhuma — a constante de consumo
 * por quilo esta `pendente`. Anuncia-lo como coisa que a ferramenta faz seria a
 * promessa que o item 2 do despacho de 30/10/2026 ja tirou da `description`
 * desta pagina. Quem o quiser, pega por chave.
 */
if ( ! function_exists( 'rodametria_f2_rotulos' ) ) {
function rodametria_f2_rotulos() {
	/* UM ROTULO POR INSTRUCAO, E ISTO FOI COBRADO POR UM PORTAO as 11h3xZ de
	   08/12/2026. A primeira versao devolvia os cinco num `return array()` so —
	   UMA instrucao de PHP —, e `teste-afirmacao-de-tela.py` a reprovou: a
	   superficie dele junta os literais POR INSTRUCAO, entao os cinco rotulos
	   chegavam a regua como a cadeia "Tensão da bateria Seu peso O seu trajeto
	   Km que o anúncio promete", que tem o gatilho de PESO e o contexto de
	   AUTONOMIA na mesma linha e nenhuma oracao de recusa. Lida como frase, ela
	   promete o que a F2 nao faz.
	   O PORTAO NAO ESTAVA ERRADO E A CADEIA NAO EXISTE NA TELA: no ar os cinco
	   moram em cinco `<label>` separados, e o portao de ar mede POR ELEMENTO. O
	   que estava errado era a GRANULARIDADE do lado do repositorio, e uma
	   instrucao por rotulo e a granularidade certa — a mesma que o ar tem. Nao e
	   contornar a regua: e dar a ela a unidade que ela mede. */
	$rot = array();

	$rot['tensao']    = 'Tensão da bateria';
	$rot['amperagem'] = 'Amperagem';
	$rot['peso']      = 'Seu peso';
	$rot['trajeto']   = 'O seu trajeto';
	$rot['declarada'] = 'Km que o anúncio promete';

	return $rot;
}
}

if ( ! function_exists( 'rodametria_f2_formulario_html' ) ) {
function rodametria_f2_formulario_html( $d ) {
	$ex = $d['campos']['exemplo'];
	$rot = rodametria_f2_rotulos();

	$opcoes = function ( $lista, $atual, $sufixo ) {
		$html = '';
		foreach ( $lista as $v ) {
			$rotulo = rodametria_f2_numero( $v ) . ' ' . $sufixo;
			$html  .= '<option value="' . esc_attr( $v ) . '"'
				. ( (float) $v === (float) $atual ? ' selected' : '' ) . '>'
				. esc_html( $rotulo ) . '</option>';
		}

		return $html;
	};

	$html  = '<form class="rdm-f-formulario rdm-f2" data-rdm-f2-form'
		. ' method="get" action="' . esc_url( rodametria_f2_url() ) . '">';
	$html .= '<div class="rdm-f-campos">';

	$html .= '<p class="rdm-f-campo"><label for="rdm-f2-v">' . esc_html( $rot['tensao'] ) . '</label>'
		. '<select id="rdm-f2-v" name="rdm_v" data-rdm-f2-v>'
		. $opcoes( $d['campos']['tensoes_v'], $ex['tensao_v'], 'V' )
		. '</select><span class="rdm-f-dica">Vem na etiqueta da bateria</span></p>';

	$html .= '<p class="rdm-f-campo"><label for="rdm-f2-ah">' . esc_html( $rot['amperagem'] ) . '</label>'
		. '<select id="rdm-f2-ah" name="rdm_ah" data-rdm-f2-ah>'
		. $opcoes( $d['campos']['amperagens_ah'], $ex['amperagem_ah'], 'Ah' )
		. '</select><span class="rdm-f-dica">Também na etiqueta, ao lado dos volts</span></p>';

	/* O PESO TAMBEM SO GANHA `value` SE O EXEMPLO TROUXER UM (13/11/2026, item 2).
	   Ele nao entra em conta nenhuma aqui, e com `value="90"` cravado a pagina
	   devolvia "Os seus 90 kg" a quem nunca informou peso. Informado, ele volta
	   a ser NOMEADO na ressalva — que e a decisao do item 2 de 30/10/2026 e
	   continua de pe. */
	$peso_do_exemplo = isset( $ex['peso_piloto_kg'] ) ? $ex['peso_piloto_kg'] : null;
	$html .= '<p class="rdm-f-campo"><label for="rdm-f2-peso">' . esc_html( $rot['peso'] ) . '</label>'
		. '<input id="rdm-f2-peso" name="rdm_peso" type="number" inputmode="numeric" min="30" max="200"'
		. ' step="1"'
		. ( null === $peso_do_exemplo ? '' : ' value="' . esc_attr( (int) $peso_do_exemplo ) . '"' )
		. ' data-rdm-f2-peso>'
		. '<span class="rdm-f-dica">Opcional — em kg, com mochila se você leva</span></p>';

	$html .= '<p class="rdm-f-campo"><label for="rdm-f2-relevo">' . esc_html( $rot['trajeto'] ) . '</label>'
		. '<select id="rdm-f2-relevo" name="rdm_relevo" data-rdm-f2-relevo>';
	$nomes = array( 'plano' => 'Plano', 'misto' => 'Um pouco de subida', 'ladeira' => 'Ladeira de verdade' );
	foreach ( $d['campos']['relevos'] as $r ) {
		$html .= '<option value="' . esc_attr( $r ) . '"'
			. ( $r === $ex['relevo'] ? ' selected' : '' ) . '>'
			. esc_html( isset( $nomes[ $r ] ) ? $nomes[ $r ] : $r ) . '</option>';
	}
	$html .= '</select><span class="rdm-f-dica">É o que mais muda o resultado</span></p>';

	/* O CAMPO OPCIONAL CHEGA VAZIO, E O `value` SO NASCE SE O EXEMPLO TROUXER UM
	   NUMERO (13/11/2026, item 2 do despacho da ronda). Ate aqui ele vinha com
	   `value="60"` cravado, e as duas consequencias foram MEDIDAS no navegador:
	   (1) o ramo que o rotulo ao lado promete — "sem ele a gente so da os Wh" —
	   era inalcancavel na pagina que o servidor entrega; (2) a faixa de km sai
	   de `declarada / fator` e nao depende da bateria, entao 374 Wh e 2.160 Wh
	   em ladeira devolviam a MESMA "25 a 60 km", fechada pelo 60 que ninguem
	   digitou. O molde e lido do banco e nao decidido aqui: se um dia o exemplo
	   voltar a trazer numero, o atributo volta junto — o que nao volta e a
	   decisao estar escrita no PHP. */
	$aut_do_exemplo = isset( $ex['autonomia_declarada_km'] ) ? $ex['autonomia_declarada_km'] : null;
	$html .= '<p class="rdm-f-campo"><label for="rdm-f2-aut">' . esc_html( $rot['declarada'] ) . '</label>'
		. '<input id="rdm-f2-aut" name="rdm_aut" type="number" inputmode="numeric" min="1" max="400"'
		. ' step="1"'
		. ( null === $aut_do_exemplo ? '' : ' value="' . esc_attr( (int) $aut_do_exemplo ) . '"' )
		. ' data-rdm-f2-aut>'
		. '<span class="rdm-f-dica">Opcional — sem ele a gente só dá os Wh</span></p>';

	$html .= '</div>';
	$html .= '<p class="rdm-f-acao"><button class="rdm-f-botao" type="submit">Calcular a autonomia</button></p>';
	$html .= '</form>';

	return $html;
}
}

/** Numero em portugues, para rotulo de opcao. Nenhuma conta mora aqui. */
if ( ! function_exists( 'rodametria_f2_numero' ) ) {
function rodametria_f2_numero( $v ) {
	$f = (float) $v;
	if ( $f === floor( $f ) ) {
		return number_format( $f, 0, ',', '.' );
	}

	return rtrim( rtrim( number_format( $f, 1, ',', '.' ), '0' ), ',' );
}
}

/* ---------------------------------------------------------------------------
 * A CAIXA DE RESULTADO (32.1, item 4) — PRE-RENDERIZADA NO HTML
 *
 * Pre-renderizada e OBRIGATORIO por duas razoes diferentes: a 32.1 quer o
 * resultado na primeira tela sem depender de clique, e a secao 5 (visibilidade
 * em IA) quer a resposta legivel por quem nao preenche formulario. Com o
 * JavaScript desligado a pagina continua respondendo o caso de exemplo —
 * exigencia literal da 22.8 e da 32.5.
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rodametria_f2_nota_de_preco' ) ) {
/**
 * A NOTA DO PRECO (item 3 do despacho de 30/10/2026).
 *
 * Duas frases, e quem decide qual e a comparacao entre o programa da COTACAO e
 * o programa do LINK. Mesma loja: a nota de sempre. Lojas diferentes: a nota
 * nomeia as duas, porque preco com procedencia e data ao lado de um botao que
 * vai para outro lugar e a pagina prometendo o que nao entrega.
 *
 * O nome da loja NAO e escrito aqui: vem de rodametria_casca_nome_da_loja(),
 * que e o unico lugar desta ilha que sabe traduzir programa em nome.
 */
function rodametria_f2_nota_de_preco( $f ) {
	$data = rodametria_f2_data( $f['preco_data'] );
	$loja_do_preco = ! empty( $f['preco_programa'] )
		? rodametria_casca_nome_da_loja( $f['preco_programa'] )
		: (string) $f['preco_loja'];
	/* A PREPOSICAO VEM DA LOJA E NAO DA FRASE (11/11/2026): o genero e
	   propriedade do NOME, e `lido na Mercado Livre` foi servido no ar em dois
	   cartoes desta pagina por 12 dias. Quando nao ha programa, o nome vem
	   cru do campo e o artigo sai da mesma funcao, pelo nome. */
	$na_loja_do_preco = ! empty( $f['preco_programa'] )
		? rodametria_casca_na_loja( $f['preco_programa'] )
		: 'n' . rodametria_casca_artigo_da_loja( $loja_do_preco ) . ' ' . $loja_do_preco;

	$programa_do_botao = empty( $f['url_afiliado_da_ficha'] ) && empty( $f['url_busca'] )
		? '' : (string) $f['programa'];
	$loja_do_botao = '' === $programa_do_botao
		? '' : rodametria_casca_nome_da_loja( $programa_do_botao );

	if ( '' === $loja_do_botao || $loja_do_preco === $loja_do_botao ) {
		return $na_loja_do_preco . ', lido em ' . $data;
	}

	return 'lido ' . $na_loja_do_preco . ' em ' . $data
		. ' — o botão abre ' . rodametria_casca_a_loja( $programa_do_botao );
}
}

/**
 * O AVISO DE JAVASCRIPT DESLIGADO (32.1-b), e esta pagina nasceu SEM ele.
 *
 * A 32.1-b e de 06/11/2026 pela manha e esta funcao e da tarde do mesmo dia:
 * a regra foi escrita dentro da execucao que levou a F1 ao ar, foi aplicada na
 * F1 e NAO VIAJOU PARA CA. Quem a cobrou foi o portao sem rede que a propria
 * regra mandava existir e que nao existia — `teste-formulario-da-ilha.py`.
 *
 * A FORMA vem da casca (32.6-b); o TEXTO e desta pagina, porque o que ela
 * oferece a quem esta sem JavaScript e a tabela pre-renderizada, que e dela.
 * OS NUMEROS DO EXEMPLO SAEM DO BANCO, nunca digitados aqui.
 */
if ( ! function_exists( 'rodametria_f2_noscript_html' ) ) {
function rodametria_f2_noscript_html( $d ) {
	$ex = $d['campos']['exemplo'];

	/* OS CAMPOS DO EXEMPLO SAO CONTADOS, NUNCA ENUMERADOS A MAO (13/11/2026,
	   item 2). Esta frase listava "48 V, 20 Ah, 90 kg" com o kg escrito na
	   emenda; desde que o peso e os km do anuncio chegam VAZIOS, listar um
	   campo vazio diria ao leitor que ele preencheu algo que nao preencheu. A
	   lista agora nasce do que o exemplo REALMENTE traz. */
	$preenchidos = array();
	if ( null !== $ex['tensao_v'] ) {
		$preenchidos[] = rodametria_f2_numero( $ex['tensao_v'] ) . ' V';
	}
	if ( null !== $ex['amperagem_ah'] ) {
		$preenchidos[] = rodametria_f2_numero( $ex['amperagem_ah'] ) . ' Ah';
	}
	if ( isset( $ex['peso_piloto_kg'] ) ) {
		$preenchidos[] = rodametria_f2_numero( $ex['peso_piloto_kg'] ) . ' kg';
	}
	if ( isset( $ex['autonomia_declarada_km'] ) ) {
		$preenchidos[] = rodametria_f2_numero( $ex['autonomia_declarada_km'] ) . ' km de anúncio';
	}

	return rodametria_casca_noscript( array(
		'A conta responde no seu navegador. Com o JavaScript desligado, o botão '
		. 'recarrega a página e a resposta abaixo continua sendo a do exemplo já '
		. 'preenchido no formulário — '
		. implode( ', ', $preenchidos ) . '. A tabela '
		. '“Já calculado para outras baterias”, mais abaixo, responde sem precisar '
		. 'de conta: ela já traz os watt-hora e a faixa de km de cada combinação '
		. 'de bateria que o nosso banco declara.',
	) );
}
}

if ( ! function_exists( 'rodametria_f2_resultado_html' ) ) {
function rodametria_f2_resultado_html( $d ) {
	$r = $d['resposta_exemplo'];

	$frases = array();
	$frases[] = $r['frase_wh'];
	foreach ( (array) $r['frases_km'] as $f ) {
		$frases[] = $f;
	}

	$tem_km = ( null !== $r['piso_km_tela'] );
	$numero = $tem_km
		? ( $r['piso_km_tela'] === $r['teto_km_tela']
			? $r['teto_km_tela']
			: $r['piso_km_tela'] . ' a ' . $r['teto_km_tela'] )
		: $r['wh_tela'];
	$unidade = $tem_km ? 'km' : 'Wh';
	/* O rotulo tambem e MOLDE, e nao literal: ele aparece na caixa, na barra
	   fixa do telefone e na recomputacao do navegador — tres lugares. A bateria
	   de mutacoes achou este defeito em 29/10/2026, com a trava "o JS volta a
	   escrever frase propria" passando: o JS tinha o rotulo escrito dentro dele
	   e esta funcao tinha o mesmo rotulo escrito aqui. */
	$m       = $d['frases_molde'];
	$rotulo  = $tem_km ? $m['rotulo_km'] : $m['rotulo_wh'];

	return rodametria_casca_caixa( $rotulo, $numero, $unidade, $frases, 'verde',
		' data-rdm-f2-caixa' )
		/* A BARRA RECEBE A MESMA EXPRESSAO QUE O BLOCO, E NAO A FONTE DELA
		   (09/11/2026, item 3). O bloco desta pagina recebe
		   `rodametria_f2_itens_da_vitrine( $d )`, que HOJE mapeia um para um
		   sobre `$d['compra']['vitrine']` — entao as duas contagens batem por
		   coincidencia, nao por construcao. Passar a FONTE aqui seria a segunda
		   declaracao do mesmo fato (20.7), e ela mentiria no dia em que aquela
		   funcao passasse a filtrar um cartao. */
		/* O 5o ARGUMENTO E `array()` E ISSO E A VERDADE DESTA PAGINA, NAO UM
		   PADRAO (25/11/2026): a chamada ao bloco de compra desta ferramenta
		   tambem nao passa piso, porque esta ilha ainda nao publicou piso para a
		   consulta da F2. Escrito aqui em vez de omitido para o portao poder
		   comparar as duas expressoes — e no dia em que o piso nascer, as duas
		   mudam juntas ou o portao reprova. */
		. rodametria_casca_barra_fixa( $rotulo, $numero, $unidade,
			rodametria_f2_itens_da_vitrine( $d ), array() );
}
}

/**
 * A RESSALVA DO PESO, abaixo do bloco de compra (ver o comentario acima).
 * O contêiner existe no HTML mesmo quando vazio, porque e nele que o navegador
 * reescreve a ressalva quando a pessoa troca o peso ou o relevo.
 */
if ( ! function_exists( 'rodametria_f2_ressalva_html' ) ) {
function rodametria_f2_ressalva_html( $d ) {
	/* A CAUSA DA RECUSA DO KM VEM ANTES DA RESSALVA DO PESO, e ela mora AQUI e
	   nao na caixa (13/11/2026, item 2 do despacho). A 2.4 da especificacao
	   exige que a recusa NOMEIE a causa, e ela continua nomeada e no HTML
	   servido, legivel com o JavaScript desligado (22.8). O que a mudou de
	   lugar foi a 32.5: desde que o campo opcional passou a chegar vazio, a
	   recusa e a PRIMEIRA TELA, e a causa inteira dentro da caixa empurraria o
	   primeiro botao de compra para fora dos 1.400 px.
	   O conteiner existe mesmo vazio: e nele que o navegador escreve e apaga a
	   causa quando a pessoa informa ou limpa os km do anuncio. */
	$porque = isset( $d['resposta_exemplo']['frase_porque_da_recusa'] )
		? (string) $d['resposta_exemplo']['frase_porque_da_recusa'] : '';
	$html  = '<div class="rdm-f2-porque" data-rdm-f2-porque>';
	$html .= ( '' === $porque ) ? '' : '<p>' . esc_html( $porque ) . '</p>';
	$html .= '</div>';

	$html .= '<div class="rdm-f2-ressalva" data-rdm-f2-ressalva>';
	foreach ( (array) $d['resposta_exemplo']['frases_peso'] as $f ) {
		$html .= '<p>' . esc_html( $f ) . '</p>';
	}
	$html .= '</div>';

	return $html;
}
}

/* ---------------------------------------------------------------------------
 * O BLOCO DE COMPRA (32.1, item 5) E A PRESTACAO DE CONTAS (secao 7)
 *
 * A VERDADE DESTA PAGINA, E ELA ESTA ESCRITA NA TELA EM VEZ DE ESCONDIDA: o
 * criterio de entrada do produto nesta ferramenta e o Wh (2.6 da
 * especificacao), e NENHUM registro do banco declara V e Ah junto com oferta
 * aberta — medido, nao suposto: dos registros nao excluidos, os que declaram
 * V e Ah nao tem saida de compra, e os que tem saida de compra nao declaram
 * V nem Ah. A intersecao e vazia.
 *
 * Entao o bloco NAO apresenta os cartoes como "o que a conta escolheu". Ele diz
 * o que eles sao: patinetes e scooters com oferta aberta cuja ficha nao declara
 * a bateria. A secao 7 proibe bloco de compra vazio e proibe recomendar em
 * primeiro lugar o que a pagina diz nao servir — as duas coisas sao obedecidas
 * dizendo a causa, com os grupos por motivo e cada registro nomeado uma vez.
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rodametria_f2_itens_da_vitrine' ) ) {
function rodametria_f2_itens_da_vitrine( $d ) {
	$itens = array();
	foreach ( (array) $d['compra']['vitrine'] as $f ) {
		$spec = array();
		/* ESTA PAGINA RESPONDE AUTONOMIA, ENTAO A AUTONOMIA VEM PRIMEIRO. Ate
		   29/10/2026 as 16h3xZ o cartao do Honeywhale M2 MAX era medido no ar
		   servindo `500 W no anúncio · bateria não declarada · a ficha não
		   declara a bateria` — e a oferta que o botao dele abre declara, no
		   proprio titulo, 22 km de autonomia, que e exatamente o numero desta
		   pagina. O cartao da pagina de autonomia estava calado sobre
		   autonomia. O numero vem com a atribuicao do nivel dele ao lado, que
		   o gerador le da escada do esquema: nivel 6 e declaracao de vendedor,
		   e numero de vendedor na tela sem dono vira promessa da ilha. */
		if ( ! empty( $f['autonomia_declarada_km'] ) ) {
			$spec[] = rodametria_f2_numero( $f['autonomia_declarada_km'] ) . ' km'
				. ( empty( $f['autonomia_quem_declara'] ) ? ''
					: ' declarados ' . $f['autonomia_quem_declara'] );
		}
		if ( ! empty( $f['watt_sem_rotulo'] ) ) {
			$spec[] = rodametria_f2_numero( $f['watt_sem_rotulo'] ) . ' W no anúncio';
		}
		/* A especificacao que fez o produto entrar (32.1). Quando ela EXISTE,
		   o cartao a serve; quando nao existe, o cartao NAO diz isso aqui —
		   `rotulo_do_grupo` logo abaixo ja e literalmente `a ficha não declara
		   a bateria`, e as duas linhas juntas eram a MESMA frase duas vezes no
		   mesmo cartao, medida no ar em 29/10/2026 (e uma terceira vez no
		   paragrafo de abertura do bloco). Dizer tres vezes nao informa mais:
		   gasta a primeira tela, que a 32.5 mede em pixel. */
		if ( ! empty( $f['tensao_v'] ) && ! empty( $f['amperagem_ah'] ) ) {
			$spec[] = rodametria_f2_numero( $f['tensao_v'] ) . ' V × '
				. rodametria_f2_numero( $f['amperagem_ah'] ) . ' Ah';
		}
		if ( ! empty( $f['rotulo_do_grupo'] ) ) {
			$spec[] = $f['rotulo_do_grupo'];
		}

		/* A MESMA LOJA NOS DOIS LADOS: onde o preco foi lido e de que programa
		   e a saida de compra. A comparacao e entre as duas CHAVES de programa,
		   nunca entre o nome humano da loja — `preco_loja` diz "Mercado Livre"
		   e `programa` diz `shopee`, e comparar os dois vocabularios e a familia
		   do campo que empacota dois identificadores da 25.9. */
		$mesma_loja = ( ! empty( $f['preco_brl'] )
			&& ! empty( $f['preco_data'] )
			&& ! empty( $f['preco_programa'] )
			&& (string) $f['preco_programa'] === (string) $f['programa'] );

		$itens[] = array(
			'nome'          => $f['nome'],
			'especificacao' => implode( ' · ', $spec ),
			'preco'         => empty( $f['preco_brl'] ) ? ''
				: 'R$ ' . number_format( (float) $f['preco_brl'], 2, ',', '.' ),
			/* ITEM 3 DO DESPACHO DE 30/10/2026 — O PRECO ERA DE UMA LOJA E O
			   BOTAO IA PARA OUTRA, e a nota antiga ('na Mercado Livre, lido
			   em 27/10/2026') prometia o destino: dois cartoes serviam esse
			   preco com o botao 'Ver ofertas na Shopee' do lado.
			   NAO E A ESCOLHA DA LOJA QUE MUDA — a regra de dinheiro desta
			   ilha manda preferir o link da Shopee, e o preco do Mercado
			   Livre e a unica cotacao com procedencia e data que estes
			   registros tem. O que muda e a FRASE: quando as duas lojas
			   divergem, a nota diz onde o preco foi lido E para onde o botao
			   vai, entao ela deixa de prometer o destino.
			   A nota continua CURTA de proposito: ela nasce ACIMA do botao
			   dentro do cartao, e a 32.5 mede o primeiro botao de compra a
			   1.400 px. */
			'preco_nota'    => empty( $f['preco_brl'] ) ? ''
				: rodametria_f2_nota_de_preco( $f ),
			/* OS DOIS LINKS VAO CRUS, E QUEM DECIDE QUAL SOBE E A ESCADA DA
			   CASCA — `rodametria_casca_escada_de_compra()`.
			   ATE 30/10/2026 A ESCOLHA ERA FEITA AQUI, e por isso a regra da
			   25.2 existia em DOIS lugares: resolvida neste chamador e ausente
			   do componente. A F2 nunca teve o defeito; a VITRINE de produto,
			   que passa a `url` crua, perdia o cartao inteiro quando a ficha
			   morria. Regra duplicada so e igual no dia em que se escreve —
			   e a 32.5-c desta fabrica foi escrita por causa da metade que
			   nao viajou. A saida nao muda nem um byte (provado caso a caso
			   em `ferramentas/teste-escada-de-compra.php`): o que muda e o
			   numero de lugares onde a regra pode divergir, de dois para um. */
			'url'           => isset( $f['url_afiliado_da_ficha'] )
				? $f['url_afiliado_da_ficha'] : '',
			'url_busca'     => isset( $f['url_busca'] ) ? $f['url_busca'] : '',
			'programa'      => $f['programa'],
			/* O `degrau` do `f2-respostas.json` vem de `afiliado.degrau` do
			   banco de veiculos, que e o nome que a PROPRIA 25.1 reserva para a
			   escada de link de compra — e naquele arquivo nao existe escada de
			   chaves para confundir com ele. A casca, que serve as duas fontes,
			   pede o nome sem ambiguidade. */
			'degrau_de_compra' => $f['degrau'],
			'imagem'        => $f['imagem'],
			/* O PRECO PARA A CAMADA DA MAQUINA, E ELE SO EXISTE QUANDO O PRECO E
			   A SAIDA SAO DA MESMA LOJA (12/11/2026).
			   A tela desta pagina ja resolveu isto em 30/10, no item 3 daquele
			   despacho: dois cartoes serviam um preco do Mercado Livre com o
			   botao "Ver ofertas na Shopee" do lado, e o conserto foi a FRASE —
			   `rodametria_f2_nota_de_preco()` passou a dizer onde o preco foi
			   lido E para onde o botao vai. **A frase da tela pode dizer as duas
			   coisas; uma `Offer` nao pode.** `Offer` e um par preco-URL: servir
			   R$ 8.244,00 lido no Mercado Livre com a `url` de uma busca da
			   Shopee e afirmar, na camada que a visao geral de IA ingere sem
			   abrir a pagina (32.4-c), um preco que ninguem mediu naquele
			   destino. Entao estes dois campos nascem VAZIOS quando as lojas
			   divergem, e sem eles `rdm_produto_oferta_de_linha()` nao monta
			   oferta nenhuma — a ausencia e a afirmacao certa, pela 25.9.
			   MEDIDO NO BANCO DE HOJE: dos 4 cartoes, 1 tem preco e saida na
			   Shopee (Honeywhale M2 MAX, degrau 1), 2 tem preco do Mercado Livre
			   com saida de busca da Shopee e 1 nao tem preco nenhum. */
			'preco_numero'     => $mesma_loja ? (float) $f['preco_brl'] : '',
			'preco_colhido_em' => $mesma_loja ? (string) $f['preco_data'] : '',
		);
	}

	return $itens;
}
}

if ( ! function_exists( 'rodametria_f2_data' ) ) {
function rodametria_f2_data( $iso ) {
	if ( ! $iso ) {
		return 'data não registrada';
	}
	$t = strtotime( $iso );

	return $t ? date_i18n( 'd/m/Y', $t ) : (string) $iso;
}
}

if ( ! function_exists( 'rodametria_f2_contas_html' ) ) {
function rodametria_f2_contas_html( $d ) {
	$g     = $d['compra']['grupos'];
	$total = (int) $d['compra']['total_registros_veiculos'];

	$nomes = function ( $lista ) {
		$ns = array();
		foreach ( (array) $lista as $f ) {
			$ns[] = $f['nome'];
		}

		return implode( ', ', $ns );
	};

	$linhas = array();

	$linhas[] = array(
		'Cabem no Wh que você pediu',
		count( $g['cabem_no_wh'] ),
		$g['cabem_no_wh']
			? 'Estão na vitrine acima: ' . $nomes( $g['cabem_no_wh'] ) . '.'
			: 'Nenhum, e a causa é a mesma da linha de baixo: para entrar por Wh o anúncio '
				. 'precisa declarar tensão e amperagem junto com a oferta aberta, e isso não '
				. 'acontece em nenhum registro que colhemos até agora.',
	);
	$linhas[] = array(
		'De outro Wh',
		count( $g['de_outro_wh'] ),
		$g['de_outro_wh']
			? $nomes( $g['de_outro_wh'] ) . ' — a bateria deles é de outra faixa de energia.'
			: 'Nenhum: não há registro com bateria declarada e oferta aberta para comparar.',
	);
	$linhas[] = array(
		'Não declaram tensão nem amperagem',
		count( $g['nao_declaram_v_ou_ah'] ),
		/* ESTA LINHA DIZIA "É a lacuna MAIS COMUM do varejo" — um ranqueamento que
		   esta ilha nunca mediu, servido desde 29/10/2026. Trocado em 04/11/2026 pela
		   contagem que esta propria funcao tem na mao: quantos dos registros do banco
		   nao declaram o par, de quantos. Prosa que afirma o estado do mercado e numero
		   digitado em outro traje, e aqui o numero estava na linha de cima. */
		$nomes( $g['nao_declaram_v_ou_ah'] ) . '. São ' . count( $g['nao_declaram_v_ou_ah'] )
			. ' dos ' . $total . ' registros deste banco: o anúncio '
			. 'grita o watt do motor e cala a energia da bateria, que é o que de fato decide '
			. 'quantos km dá. Os que têm oferta aberta estão na vitrine acima, com esse rótulo.',
	);
	$linhas[] = array(
		'Declaram a bateria, mas não têm oferta aberta',
		count( $g['sem_saida_de_compra'] ),
		$g['sem_saida_de_compra']
			? $nomes( $g['sem_saida_de_compra'] ) . ' — declaram tensão e amperagem, e é por isso '
				. 'que eles estão na tabela abaixo; o que falta é a oferta, e sem oferta aberta '
				. 'nós não publicamos botão.'
			: 'Nenhum.',
	);
	$linhas[] = array(
		'Fora do banco',
		count( $g['fora_do_banco'] ),
		$g['fora_do_banco']
			? $nomes( $g['fora_do_banco'] ) . ' — saíram por não serem veículo de mobilidade '
				. 'elétrica, e não contam em nenhuma conta desta página.'
			: 'Nenhum.',
	);

	$html  = '<ul class="rdm-contas">';
	$soma  = 0;
	foreach ( $linhas as $l ) {
		$soma += (int) $l[1];
		$html .= '<li><b>' . esc_html( $l[0] ) . ': <span class="rdm-num">'
			. (int) $l[1] . '</span></b><br>' . esc_html( $l[2] ) . '</li>';
	}
	$html .= '</ul>';

	/* A soma fecha o banco, e o numero e CONTADO aqui e nao digitado — secao 7:
	   "a soma dos nomeados fecha o banco, e isso se mede". */
	$html .= '<p class="rdm-fonte">São <span class="rdm-num">' . (int) $soma . '</span> veículos '
		. 'nomeados de <span class="rdm-num">' . $total . '</span> no banco. '
		. ( $soma === $total
			? 'A conta fecha: nenhum registro deixou de ser dito nesta página.'
			: 'A conta NÃO fecha, e isso é defeito desta página, não do banco.' ) . '</p>';

	$pecas = (array) $d['compra']['pecas_publicaveis'];
	$html .= '<p>E as peças que esta resposta pede — bateria por V/Ah e carregador pela tensão — '
		. ( $pecas
			? 'ainda não estão no nosso banco com oferta aberta; o que temos de peça hoje é outra '
				. 'coisa (' . esc_html( count( $pecas ) ) . ' item com oferta), e peça de outra '
				. 'função não entra numa resposta de autonomia.'
			: 'ainda não estão no nosso banco.' )
		. ' Enquanto não estiverem, esta página não oferece bateria nem carregador — oferecer '
		. 'qualquer um dos dois sem a tensão certa é vender a peça errada.</p>';

	return $html;
}
}

/* ---------------------------------------------------------------------------
 * A TABELA PRE-RENDERIZADA (32.1, item 6; e a secao 5, visibilidade em IA)
 *
 * Visivel, NUNCA recolhida — e a metade que um modelo de linguagem le sem
 * preencher formulario. As linhas do banco e as externas ficam em blocos
 * separados, com a fonte dentro da linha: a 2.5 da especificacao manda
 * "combinacoes de V x Ah colhidas em ficha real", e medicao de moto nao se
 * mistura com ficha de patinete.
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rodametria_f2_tabela_html' ) ) {
function rodametria_f2_tabela_html( $d ) {
	$relevos = array( 'plano' => 'Plano', 'misto' => 'Pouca subida', 'ladeira' => 'Ladeira' );

	$linha = function ( $l ) use ( $relevos ) {
		$html  = '<tr><th scope="row">' . esc_html( $l['rotulo'] ) . '</th>';
		$html .= '<td class="rdm-num">' . esc_html( rodametria_f2_numero( $l['tensao_v'] ) ) . '</td>';
		$html .= '<td class="rdm-num">' . esc_html( rodametria_f2_numero( $l['amperagem_ah'] ) ) . '</td>';
		$html .= '<td class="rdm-num">' . esc_html( $l['wh'] ) . '</td>';
		$html .= '<td class="rdm-num">' . ( null === $l['autonomia_declarada_km']
			? '—' : esc_html( rodametria_f2_numero( $l['autonomia_declarada_km'] ) ) ) . '</td>';
		foreach ( array_keys( $relevos ) as $r ) {
			$f = $l['faixas'][ $r ];
			if ( null === $f['piso_km'] ) {
				$html .= '<td class="rdm-num">—</td>';
				continue;
			}
			$html .= '<td class="rdm-num">' . esc_html(
				$f['piso_km'] === $f['teto_km'] ? $f['piso_km'] : $f['piso_km'] . '–' . $f['teto_km'] )
				. '</td>';
		}
		$html .= '</tr>';

		return $html;
	};

	$cabeca  = '<thead><tr><th scope="col">De onde saiu</th><th scope="col" class="rdm-num">V</th>'
		. '<th scope="col" class="rdm-num">Ah</th><th scope="col" class="rdm-num">Wh</th>'
		. '<th scope="col" class="rdm-num">km no anúncio</th>';
	foreach ( $relevos as $nome ) {
		$cabeca .= '<th scope="col" class="rdm-num">' . esc_html( $nome ) . '</th>';
	}
	$cabeca .= '</tr></thead>';

	$html  = '<div class="rdm-tabela-rolagem"><table class="rdm-tabela">';
	$html .= '<caption>Combinações de bateria que a gente já colheu, com os watt-hora '
		. 'calculados e a faixa de km em cada relevo. As três últimas colunas são km.</caption>';
	$html .= $cabeca . '<tbody>';
	foreach ( (array) $d['tabela']['do_banco'] as $l ) {
		$html .= $linha( $l );
	}
	$html .= '</tbody></table></div>';

	if ( ! empty( $d['tabela']['externas'] ) ) {
		$html .= '<h3>Duas combinações que não são ficha de loja</h3>';
		$html .= '<div class="rdm-tabela-rolagem"><table class="rdm-tabela">';
		$html .= '<caption>Estas duas não estão à venda aqui: entram porque são as únicas '
			. 'medições com a ficha ao lado que a gente conseguiu ler.</caption>';
		$html .= $cabeca . '<tbody>';
		foreach ( (array) $d['tabela']['externas'] as $l ) {
			$html .= $linha( $l );
		}
		$html .= '</tbody></table></div>';
		$html .= '<ul class="rdm-fonte">';
		foreach ( (array) $d['tabela']['externas'] as $l ) {
			$html .= '<li><b>' . esc_html( $l['rotulo'] ) . '</b> — ' . esc_html( $l['fonte'] )
				. ( empty( $l['nota'] ) ? '' : '. ' . esc_html( $l['nota'] ) ) . '</li>';
		}
		$html .= '</ul>';
	}

	return $html;
}
}

/* ---------------------------------------------------------------------------
 * AS DOBRAS (32.1, item 7) — o texto inteiro continua no HTML servido
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rodametria_f2_dobras_html' ) ) {
function rodametria_f2_dobras_html( $d ) {
	$c = $d['constantes_usadas'];
	$f = $d['fatores_de_relevo_tela'];

	/* --- como chegamos no numero --- */
	$conta  = '<p>A conta tem três degraus, e eles têm força de prova diferente. A gente os '
		. 'mantém separados de propósito: misturar identidade matemática com medição de '
		. 'terceiro e com decisão nossa é como se publica número sem procedência.</p>';
	$conta .= '<h3>Degrau 1 — a energia</h3>';
	$conta .= '<p><span class="rdm-num">Wh = V × Ah</span>. Isso é identidade de unidades, não '
		. 'fonte: volt vezes ampère-hora dá watt-hora, e não depende de ninguém publicar nada. '
		. 'É também metade do valor desta página, porque o anúncio compara autonomia por '
		. '<em>watt do motor</em> — e watt de motor não é a grandeza que armazena energia.</p>';
	$conta .= '<h3>Degrau 2 — o relevo, por razão e nunca por valor absoluto</h3>';
	$conta .= '<p>Na mesma rota, com o mesmo veículo e a mesma bateria, a medição de Quito '
		. 'registrou <span class="rdm-num">97,74</span> Wh/km numa subida de 12% de inclinação '
		. 'média contra <span class="rdm-num">41,29</span> Wh/km no trecho plano. A razão entre '
		. 'os dois é <span class="rdm-num">' . esc_html( $f['ladeira'] ) . '</span>, e é ela que a '
		. 'gente usa — nunca os valores absolutos, que são de uma moto de 1.800 Wh e não '
		. 'transferem para patinete.</p>';
	$conta .= '<p>O relevo “pouca subida” é <span class="rdm-num">' . esc_html( $f['misto'] )
		. '</span>, e esse número é <strong>decisão da Rodametria</strong>, não medição: é o '
		. 'meio-caminho geométrico entre os dois extremos medidos. A gente escolheu o geométrico '
		. 'e não a média simples porque a grandeza é um multiplicador, e a média simples puxaria '
		. 'o meio para perto da ladeira sem base. O estudo também mediu uma condição mista, mas a '
		. 'mista dele é a rota dele, com a proporção de subida dele — usar aquele número aqui '
		. 'seria emprestar a geografia de Quito ao seu trajeto.</p>';
	$conta .= '<h3>Degrau 3 — o consumo por km, e ele não existe aqui</h3>';
	$conta .= '<p>Para dizer quantos km uma bateria faz <em>sem</em> olhar o número do anúncio, '
		. 'faltaria uma régua de quantos watt-hora um patinete gasta por quilômetro. A gente '
		. 'procurou e não publicou nenhuma, e os motivos de cada candidato estão logo abaixo. '
		. 'Enquanto não houver, esta página degrada o número que o fabricante declarou — e diz '
		. 'que é isso que está fazendo.</p>';

	/* --- as reguas, uma a uma, com fonte e data --- */
	/* A PRESTACAO DE CONTAS DE CADA REGUA FALA PORTUGUES DE LEITOR, E NAO O
	   VOCABULARIO DO BANCO — item 3 do despacho de 11/11/2026.

	   O QUE ESTAVA NO AR, letra por letra: `Consumo de um patinete por km — sem
	   valor publicável. Tipo: pendente, sem valor publicado. Nao publicamos
	   nenhum valor. A medicao mais forte que achamos esta em periodico que nao
	   conseguimos abrir...`. TRES coisas erradas numa linha:

	   (a) `publicável` e `pendente` sao VALORES DO ENUM de `status` do banco
	       (`dados/esquema-banco.json`), servidos como se fossem palavra de
	       leitor;
	   (b) `Tipo:` e ROTULO DE CAMPO DE BANCO impresso como frase;
	   (c) a mesma coisa era dita TRES vezes — e a terceira, a do `fonte`, e a
	       unica que diz POR QUE. Pela 32.4-c o conserto de uma frase duplicada
	       nao e consertar as duas: e a segunda deixar de existir.

	   ENTAO, COM VALOR NULO, A LINHA E SO A PROSA DA FONTE, que e a que explica.
	   E a ausencia tem guarda: se nao houver fonte escrita, a linha diz em
	   portugues que nao publicamos numero ali — nunca fica so o nome da regua,
	   que seria a lacuna aparecendo como se fosse descuido de layout.

	   E A CLAUSULA DO TIPO SAI DA LINHA DE VALOR NULO pelo mesmo motivo: o tipo
	   de uma regua sem valor e `pendente`, e dizer `pendente` ali e repetir, no
	   vocabulario da fabrica, o que a frase anterior ja disse em portugues. */
	$reguas = '<ul>';
	foreach ( $c as $id => $k ) {
		$valor = $k['valor'];
		$tem_fonte = '' !== trim( (string) ( isset( $k['fonte'] ) ? $k['fonte'] : '' ) );
		$reguas .= '<li><b>' . esc_html( rodametria_f2_nome_da_regua( $id ) ) . '</b> — '
			. ( null === $valor
				? ( $tem_fonte ? '' : 'ainda não publicamos nenhum número aqui.' )
				: '<span class="rdm-num">' . esc_html( is_string( $valor ) ? $valor
					: rodametria_f2_numero( $valor ) ) . '</span>.' )
			. ( ( null === $valor || '' === rodametria_f2_nome_do_tipo( $k ) )
				? ''
				: ' ' . esc_html( rodametria_f2_frase_do_tipo( $k ) ) . '.' )
			. ( empty( $k['fonte'] ) ? '' : ' ' . esc_html( $k['fonte'] ) )
			. ( empty( $k['url'] ) ? '' : ' <a href="' . esc_url( $k['url'] )
				. '" rel="nofollow noopener">fonte</a>' )
			. ( empty( $k['verificado_em'] ) ? '' : ' Lido em '
				. esc_html( rodametria_f2_data( $k['verificado_em'] ) ) . '.' )
			. '</li>';
	}
	$reguas .= '</ul>';

	/* --- perguntas frequentes, e as respostas sao as recusas da 2.4 --- */
	$faq  = '<h3>Por que vocês não dizem direto quantos km ele faz?</h3>';
	$faq .= '<p>Porque para isso faltaria o degrau 3 acima, e a gente não inventa número. Com os '
		. 'km do anúncio na mão, o que esta página faz é descontar o relevo e mostrar os '
		. 'watt-hora ao lado — quem conclui é você.</p>';
	$faq .= '<h3>Vocês estão dizendo que o fabricante mente?</h3>';
	$faq .= '<p>Não. A gente põe os watt-hora ao lado do número declarado e a faixa descontada '
		. 'pelo relevo. O número do fabricante costuma ser de condição ideal; o seu trajeto não é '
		. 'condição ideal.</p>';
	$faq .= '<h3>E o meu peso, não conta nada?</h3>';
	/* E AQUI QUE A ILHA MANDA QUEM PERGUNTA PELO PESO PARA A FERRAMENTA QUE
	   RESPONDE PELO PESO (item 1 do despacho de 06/11/2026). A F3 nasceu sem
	   nenhum link de miolo apontando para ela, e esta e a resposta da irma em
	   que a pergunta da pessoa e exatamente a da F3. O link so sai se a pagina
	   existir: `rodametria_casca_link()` devolve vazio quando nao existe, e a
	   frase continua inteira e verdadeira sem ele. */
	$pergunta_mais_dura = rodametria_casca_link( 'peso-maximo-patinete-eletrico',
		'se o modelo aguenta você' );
	$faq .= '<p>Conta na vida real, e não conta na nossa conta — e isso está dito na resposta em '
		. 'vez de disfarçado. A gente não achou, em fonte que alcance, nenhuma régua de quantos '
		. 'watt-hora por km cada quilo de quem pilota custa. O seu peso entra aqui escolhendo o '
		. 'que esperar da faixa, e numa pergunta mais dura: '
		. ( '' !== $pergunta_mais_dura ? $pergunta_mais_dura : 'se o modelo aguenta você' )
		. '.</p>';
	$faq .= '<h3>Serve para bateria usada?</h3>';
	$faq .= '<p>Não. Bateria perde capacidade com os ciclos, e a gente não tem fonte para dizer '
		. 'quanto. A conta aqui é da bateria como ela é declarada.</p>';

	/* --- como sabemos --- */
	$como  = '<p>Toda linha da tabela traz de onde ela saiu. As combinações de bateria vieram das '
		. 'fichas que a gente colheu dos anúncios, com a data da leitura; as duas medições de '
		. 'terceiros estão nomeadas com autor, instituição e ano, e ficam em bloco separado '
		. 'justamente para ninguém as confundir com ficha de loja.</p>';
	$como .= '<p>O que a gente <em>não</em> publicou, e por quê, está na lista das réguas acima: '
		. 'candidato reprovado por canal de leitura, por classe de veículo errada, por conta '
		. 'circular ou por interesse comercial do publicador. A gente prefere dizer “não sabemos” '
		. 'a preencher a lacuna com estimativa.</p>';
	$como .= '<p class="rdm-fonte">Esta página foi gerada a partir do nosso banco em '
		. esc_html( rodametria_f2_data( isset( $d['gerado_em'] ) ? $d['gerado_em'] : '' ) )
		. ', e o número de veículos citado nela é contado no banco, nunca escrito à mão.</p>';

	return rodametria_casca_dobra( 'Como chegamos nesse número', $conta )
		. rodametria_casca_dobra( 'As réguas que a conta usa, uma a uma', $reguas )
		. rodametria_casca_dobra( 'Perguntas frequentes', $faq )
		. rodametria_casca_dobra( 'Como sabemos', $como );
}
}

if ( ! function_exists( 'rodametria_f2_nome_da_regua' ) ) {
function rodametria_f2_nome_da_regua( $id ) {
	$mapa = array(
		'energia-wh-tensao-vezes-amperagem'            => 'Watt-hora = volt × ampère-hora',
		'fator-relevo-ladeira-contra-plano'            => 'Quanto a ladeira custa contra o plano',
		'fator-relevo-misto'                           => 'O multiplicador de “pouca subida”',
		'calibracao-autonomia-declarada-contra-medida' => 'Quanto do declarado uma medição real entregou',
		'consumo-absoluto-wh-por-km-patinete'          => 'Consumo de um patinete por km',
		'teto-de-carga-do-mercado-brasileiro'          => 'Maior carga máxima que vimos no varejo',
	);

	return isset( $mapa[ $id ] ) ? $mapa[ $id ] : $id;
}
}

/**
 * A FRASE DO TIPO VEM PRONTA DO DADO, E ESTA FUNCAO NAO TRADUZ NADA (10/11/2026).
 *
 * O QUE ESTAVA AQUI ERA UM MAPA DE QUATRO ENTRADAS, e esta ilha declara NOVE
 * tipos em `dados/constantes.json`. O fallback era `: (string) $tipo`, e foi
 * por ele que a dobra "Como a gente chegou nesses numeros" serviu, em texto
 * visivel, `Tipo: observacao_de_mercado` — a chave de maquina como frase, ao
 * lado de cinco irmas que serviam frase de leitor na mesma lista.
 *
 * CINCO DOS NOVE ESTAVAM ARMADOS, nao um: `oficial` (o tipo dos limiares legais
 * da F1), `afirmacao_qualitativa`, `observacao_de_mercado`, `entrada_do_leitor` e
 * `afirmacao_de_terceiro`.
 *
 * O mapa era a segunda declaracao do mesmo fato que a 20.7 proibe nesta ilha, e
 * aconteceu com ele o que a 20.7 avisa: as duas declaracoes comecaram iguais e
 * so uma subiu. A frase agora nasce em `ferramentas/gerar-f2.py` (`TIPO_NA_TELA`,
 * cobrada INTEIRA contra as chaves de `tipos_de_constante`, nas duas direcoes) e
 * viaja no `*-respostas.json` como `tipo_na_tela`.
 *
 * E A AUSENCIA E O SINAL, como na 20.7: campo que nao veio devolve cadeia VAZIA,
 * e quem chama OMITE a oracao inteira. Nunca a chave, nunca molde cru. A pagina
 * perde uma clausula de procedencia e continua honesta; imprimir a chave e
 * servir o vocabulario de quem escreveu a fabrica (32.4).
 */
/**
 * A FRASE DO TIPO COMO FRASE, E NAO COMO VALOR DE CAMPO (11/11/2026).
 *
 * `rodametria_f2_nome_do_tipo()` devolve a frase como ela nasce no dado, em
 * minuscula, porque e assim que ela viaja: `medicao de terceiro, nomeada`. Na
 * tela ela deixou de ter o rotulo `Tipo:` na frente — rotulo de campo de banco
 * nao e texto de leitor (item 3 do despacho de 11/11/2026) —, e sem o rotulo ela
 * precisa comecar como frase comeca.
 *
 * `ucfirst` basta e isto NAO e descuido com acento: as nove frases de
 * `TIPO_NA_TELA` comecam todas com letra ASCII (`a`, `d`, `f`, `i`, `m`, `n`,
 * `o`, `p`), e `ferramentas/gerar-f2.py` cobra a lista INTEIRA contra as chaves
 * de `tipos_de_constante` nas duas direcoes. No dia em que uma frase comecar com
 * letra acentuada, `ucfirst` a devolveria intacta — e minuscula no inicio da
 * frase e defeito de tela, nao de dado, entao quem acrescentar frase assim
 * acrescenta tambem a regua que a maiuscula pede.
 */
if ( ! function_exists( 'rodametria_f2_frase_do_tipo' ) ) {
function rodametria_f2_frase_do_tipo( $k ) {
	$frase = rodametria_f2_nome_do_tipo( $k );

	return '' === $frase ? '' : ucfirst( $frase );
}
}

if ( ! function_exists( 'rodametria_f2_nome_do_tipo' ) ) {
function rodametria_f2_nome_do_tipo( $k ) {
	if ( ! is_array( $k ) || empty( $k['tipo_na_tela'] ) || ! is_string( $k['tipo_na_tela'] ) ) {
		return '';
	}

	return trim( $k['tipo_na_tela'] );
}
}

/* O H1 DESTA PAGINA, NUMA FUNCAO SO — e ela nasce em 12/11/2026 pelo motivo que
 * a `rodametria_casca_titulo_do_slug()` escreveu em 11/11: a frase morava em
 * DOIS literais neste arquivo (a pagina viva e a pagina degradada) e o
 * `ItemList` que nasce hoje seria o TERCEIRO. Tres literais da mesma frase e a
 * 20.7 esperando a vez — "comecam iguais e so uma sobe", e aqui quem sobe
 * sozinho e o nome que a visao geral de IA le da lista.
 *
 * E NAO SERVE O `nome` NEM O `titulo` DO MAPA: `nome` e `Autonomia`, o rotulo
 * da trilha da 16.3, que e exatamente o campo errado que o `og:title` desta
 * ilha servia nas 10 URLs; `titulo` carrega a promessa de busca ("— a conta por
 * Wh"), que nao e o H1. O `name` de uma lista e o nome da LISTA, e nesta pagina
 * a lista e a resposta: a mesma frase do H1. */
if ( ! function_exists( 'rodametria_f2_h1' ) ) {
function rodametria_f2_h1() {
	return 'Quantos km o patinete elétrico faz de verdade';
}
}

/* ---------------------------------------------------------------------------
 * A PAGINA INTEIRA, NA ORDEM DA 32.1
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rodametria_f2_pagina_html' ) ) {
function rodametria_f2_pagina_html() {
	$d = rodametria_casca_banco( RODAMETRIA_ID_DADOS_F2 );

	if ( ! $d || empty( $d['campos'] ) || empty( $d['resposta_exemplo'] ) ) {
		/* Pagina DEGRADADA e honesta. Nunca molde cru, nunca numero inventado. */
		return '<div class="rdm-faixa rdm-pagina">'
			. rodametria_casca_trilha_html()
			. '<h1>' . esc_html( rodametria_f2_h1() ) . '</h1>'
			. '<p class="rdm-promessa">A calculadora está fora do ar neste momento: o banco de '
			. 'dados que alimenta as contas não chegou ao site nesta atualização. Nenhum número '
			. 'desta página é estimado, então ela prefere não responder a responder errado.</p>'
			. '</div>';
	}

	/* NOME LOCAL UNICO NO ARQUIVO (09/11/2026, item 3). Ele se chamava `$itens`,
	   e `$itens` tambem e o acumulador DENTRO de
	   `rodametria_f2_itens_da_vitrine()` — dois locais homonimos em funcoes
	   diferentes. Nada quebrava por isso, e era impossivel conferir de fora
	   que a barra e o bloco recebem a MESMA lista: quem resolvesse o nome
	   achava `array()` primeiro e concluia o contrario. Nome ambiguo nao e
	   defeito de estilo; e defeito de CONFERIBILIDADE. */
	$itens_da_vitrine = rodametria_f2_itens_da_vitrine( $d );

	$html  = '<div class="rdm-faixa rdm-pagina">';
	$html .= rodametria_casca_trilha_html();
	$html .= '<h1>' . esc_html( rodametria_f2_h1() ) . '</h1>';
	$html .= '<p class="rdm-promessa">Diga a tensão e a amperagem da bateria: saem os watt-hora e '
		. 'a faixa de km do seu trajeto, ao lado do número que o anúncio promete.</p>';

	$html .= rodametria_f2_formulario_html( $d );
	$html .= rodametria_f2_noscript_html( $d );
	$html .= rodametria_f2_resultado_html( $d );

	/* A frase de abertura NAO E DIGITADA AQUI. Ate 29/10/2026 ela era, e dizia
	   "Nenhum destes entrou pela conta de Wh" — afirmacao sobre o estado do
	   banco, escrita a mao, que nenhum portao conferia e que viraria mentira
	   calada no dia em que um registro declarasse V e Ah com oferta aberta.
	   Agora ela sai contada da propria vitrine, em gerar-f2.py. */
	$html .= rodametria_casca_bloco_de_compra(
		'À venda agora, e o que cada um é',
		$itens_da_vitrine,
		(string) $d['compra']['frase_de_abertura'],
		'Nenhum veículo do nosso banco tem oferta aberta neste momento.' );

	$html .= rodametria_f2_ressalva_html( $d );

	$html .= '<h2>Quem entrou, quem não entrou, e por quê</h2>';
	$html .= rodametria_f2_contas_html( $d );

	$html .= '<h2>Já calculado para outras baterias</h2>';
	$html .= rodametria_f2_tabela_html( $d );

	foreach ( (array) $d['resposta_exemplo']['frases_calibracao'] as $f ) {
		$html .= '<p>' . esc_html( $f ) . '</p>';
	}

	$html .= '<h2>O resto da conta</h2>';
	$html .= rodametria_f2_dobras_html( $d );

	/* A MALHA DE SINONIMO DA 30.4 (24/11/2026). Esta pagina servia ZERO link de
	   miolo para as paginas de produto — medido no ar no mesmo dia — e alcancava
	   as tres filhas somente pelo rodape, que e navegacao global e esta fora da
	   conta da 16.9(b). O bloco entra DEPOIS das dobras, no fim do miolo, pela
	   mesma razao que o "Veja tambem" das filhas: ele custa ZERO pixel acima da
	   dobra e nao disputa a primeira tela com a ferramenta (32.1 e 32.5). A
	   funcao mora na casca e degrada calada se o snippet de produto nao estiver
	   carregado. */
	if ( function_exists( 'rodametria_casca_malha_de_sinonimo' ) ) {
		$html .= rodametria_casca_malha_de_sinonimo();
	}

	$html .= '</div>';

	return $html;
}
}

add_shortcode( 'rodametria_f2', 'rodametria_f2_pagina_html' );

/* A DATA QUE ESTA PAGINA PUBLICA, pendurada no filtro da casca (item 2 do
   despacho de 04/11/2026). Sai de `gerado_em` do banco da F2 — o MESMO campo
   que a secao "Como sabemos" desta pagina ja imprime em prosa ("Esta pagina foi
   gerada a partir do nosso banco em 04/11/2026"). Um fato, uma fonte (20.7). */
/* A GUARDA DO PRIMEIRO-VENCE SAIU EM 23/11/2026: cada snippet CONTRIBUI a data
   da sua parte e a casca escolhe a MAIS RECENTE, porque e essa a pergunta que o
   `dateModified` faz. Esta pagina sai de um banco so, entao hoje a resposta e a
   mesma — o que muda e o dia em que ela passar a servir dado de dois lugares:
   antes, o segundo se calaria. */
add_filter( 'rodametria_data_da_pagina', function ( $data, $slug ) {
	if ( RODAMETRIA_F2_SLUG !== $slug ) {
		return $data;
	}
	$d = rodametria_casca_banco( RODAMETRIA_ID_DADOS_F2 );

	return rodametria_casca_data_mais_recente( $data,
		( $d && ! empty( $d['gerado_em'] ) ) ? (string) $d['gerado_em'] : '' );
}, 10, 2 );

/* ---------------------------------------------------------------------------
 * O `ItemList` DO BLOCO DE COMPRA DESTA PAGINA (12/11/2026)
 *
 * POR QUE ELE NASCE, e a causa esta MEDIDA no ar as 19h2xZ de 12/11/2026 nas 10
 * URLs desta ilha: `/autonomia-patinete-eletrico/` serve bloco de compra com
 * QUATRO cartoes — nome, especificacao, preco com a data da leitura e botao de
 * afiliado — e **ZERO `Product` no JSON-LD**. Das TRES paginas desta ilha que
 * servem `id="comprar"`, duas o servem VAZIO (`/` e
 * `/peso-maximo-patinete-eletrico/`, onde a ausencia e legitima) e esta e a
 * UNICA com cartao e sem declaracao nenhuma. **O leitor recebia quatro precos
 * datados e a maquina nao recebia nada** — e a camada da maquina e a que a
 * visao geral de IA ingere sem abrir a pagina (32.4-c). E a mesma assimetria
 * que o `availability` sem data desta manha consertou na vitrine, com o sinal
 * invertido: la a maquina dizia MAIS do que a tela; aqui ela nao diz nada.
 *
 * A ESCOLHA ENTRE DECLARAR E NAO DECLARAR ERA DA FUNDACAO (19.2) e esta
 * registrada: declarar. A alternativa que a passada das 16h18Z deixou escrita
 * — "ou a pagina de produto nao precisava do dela" — seria apagar uma
 * declaracao VERDADEIRA para resolver uma AUSENCIA, o que troca um buraco por
 * dois.
 *
 * E A LISTA NAO E UM ESPELHO DOS CARTOES: ela declara `Offer` so onde o preco e
 * a saida sao da MESMA loja. Ver o comentario de `preco_numero` em
 * `rodametria_f2_itens_da_vitrine()` — no banco de hoje sao 4 itens e UMA
 * oferta. Os outros tres entram como `Product` com nome (e foto, quando ha),
 * porque estar na lista e verdade; o preco deles naquele destino nao e.
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rodametria_f2_itemlist' ) ) {
function rodametria_f2_itemlist( $d ) {
	/* A LISTA VEM DA MESMA EXPRESSAO QUE O BLOCO E QUE A BARRA, nunca da fonte
	   dela — a licao ja estava escrita neste arquivo em 09/11, sobre a barra
	   fixa: passar `$d['compra']['vitrine']` aqui seria a segunda declaracao do
	   mesmo fato (20.7) e mentiria no dia em que
	   `rodametria_f2_itens_da_vitrine()` passasse a filtrar um cartao. */
	/* NOME LOCAL UNICO NO ARQUIVO, e esta linha nasceu VERMELHA: a primeira
	   versao desta funcao chamou o local de `$itens_da_vitrine`, que e o nome
	   que `rodametria_f2_pagina_html()` ja usa, e o `teste-barra-de-compra.php`
	   REPROVOU na mesma passada — "AMBIGUO: 2 atribuicoes no arquivo". Aquele
	   portao nasceu em 09/11/2026 do item 3 do despacho, e o que ele protege e
	   a CONFERIBILIDADE de fora: que a barra fixa e o bloco de compra recebam a
	   MESMA expressao. Um homonimo meu cegava essa leitura. */
	$itens_da_lista = rodametria_f2_itens_da_vitrine( $d );
	if ( ! $itens_da_lista ) {
		return array();
	}

	$mapa = rodametria_casca_paginas();
	$desc = isset( $mapa[ RODAMETRIA_F2_SLUG ]['description'] )
		? (string) $mapa[ RODAMETRIA_F2_SLUG ]['description'] : '';

	$degraus = array();
	foreach ( $itens_da_lista as $i => $item ) {
		$produto = array(
			'@type' => 'Product',
			'name'  => (string) $item['nome'],
		);
		if ( ! empty( $item['imagem']['url'] ) ) {
			$produto['image'] = (string) $item['imagem']['url'];
		}
		/* A OFERTA SAI DA FUNCAO DA VITRINE DE PRODUTO, nao de uma copia: e a
		   mesma regra de oferta datada da secao 7-b, com o mesmo portao sem
		   rede (`teste-oferta-datada.php`) por tras. Duas copias da regra do
		   dinheiro seriam iguais so no dia em que fossem escritas (32.5-c). */
		if ( function_exists( 'rdm_produto_oferta_de_linha' ) ) {
			$oferta = rdm_produto_oferta_de_linha( $item );
			if ( $oferta ) {
				$produto['offers'] = $oferta;
			}
		}
		$degraus[] = array(
			'@type'    => 'ListItem',
			'position' => $i + 1,
			'item'     => $produto,
		);
	}

	$lista = array(
		'@context'      => 'https://schema.org',
		'@type'         => 'ItemList',
		/* O `name` E O H1 SERVIDO e a `description` e a MESMA que a casca
		   imprime na `<meta>` e no `og:`, lida do MESMO mapa — por construcao,
		   nao por coincidencia. O portao do envelope compara as tres letra por
		   letra (`ferramentas/teste-envelope-do-itemlist.py`). */
		'name'          => rodametria_f2_h1(),
		'numberOfItems' => count( $degraus ),
	);
	if ( '' !== $desc ) {
		$lista['description'] = $desc;
	}
	$lista['itemListElement'] = $degraus;

	return $lista;
}
}

add_action( 'wp_head', function () {
	if ( ! rodametria_f2_na_pagina() ) {
		return;
	}
	$d = rodametria_casca_banco( RODAMETRIA_ID_DADOS_F2 );
	if ( ! $d || empty( $d['compra']['vitrine'] ) ) {
		return;
	}
	$lista = rodametria_f2_itemlist( $d );
	if ( ! $lista ) {
		return;
	}
	echo '<script type="application/ld+json">'
		. wp_json_encode( $lista, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES )
		. "</script>\n";
}, 21 );

/* ---------------------------------------------------------------------------
 * JSON-LD da ferramenta — e ele nao repete o BreadcrumbList, que e da casca
 * ------------------------------------------------------------------------- */

add_action( 'wp_head', function () {
	if ( ! rodametria_f2_na_pagina() ) {
		return;
	}
	$d = rodametria_casca_banco( RODAMETRIA_ID_DADOS_F2 );
	if ( ! $d ) {
		return;
	}

	$perguntas = array(
		array(
			'Quantos km um patinete elétrico faz de verdade?',
			'Depende da energia da bateria (volt × ampère-hora = watt-hora) e do relevo do '
				. 'trajeto. A Rodametria desconta o relevo do número que o fabricante declara, '
				. 'pela razão medida entre subida de 12% e trecho plano, e mostra os watt-hora '
				. 'ao lado. Não estimamos km sem o número declarado: falta uma medição de '
				. 'consumo por km de patinete em fonte que a gente consiga ler.',
		),
		array(
			'Como calcular os watt-hora da bateria de um patinete?',
			'Multiplique a tensão pela amperagem: 48 V × 20 Ah são 960 Wh; 60 V × 20 Ah são '
				. '1.200 Wh. É identidade de unidades, não estimativa. O watt do motor não '
				. 'serve para isso — ele não é a grandeza que armazena energia.',
		),
		array(
			'O peso de quem pilota muda a autonomia?',
			'Muda na vida real, mas a Rodametria não converte peso em km: não existe, em fonte '
				. 'que a gente consiga ler, régua de quantos watt-hora por km cada quilo de '
				. 'condutor custa. O peso entra na expectativa — com peso alto e ladeira, espere '
				. 'o piso da faixa — e na pergunta sobre a carga máxima do modelo.',
		),
	);

	$faq = array( '@context' => 'https://schema.org', '@type' => 'FAQPage', 'mainEntity' => array() );
	foreach ( $perguntas as $p ) {
		$faq['mainEntity'][] = array(
			'@type'          => 'Question',
			'name'           => $p[0],
			'acceptedAnswer' => array( '@type' => 'Answer', 'text' => $p[1] ),
		);
	}

	echo '<script type="application/ld+json">'
		. wp_json_encode( $faq, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES )
		. '</script>' . "\n";
}, 7 );

/* ---------------------------------------------------------------------------
 * JSON-LD — `WebApplication` (seção 5.3 do ARQUIPELAGO.md), 08/12/2026
 *
 * A causa e a medição estão no comentário gêmeo de `rodametria-f1.php`, que não
 * se repete aqui (20.7): em resumo, a 5.3 pede `WebApplication` NA FERRAMENTA,
 * as três ilhas irmãs servem e esta servia ZERO nas três — medido no ar às
 * 10h2xZ de 08/12/2026, nas 12 URLs do `wp-sitemap.xml`.
 *
 * O QUE ESTA FERRAMENTA DECLARA, e cada número sai do banco: as entradas são a
 * tensão e a amperagem (os dois eixos de `campos`), e os fatores de relevo são
 * os de `fatores_de_relevo_tela` — os MESMOS que a tabela visível publica e que
 * o JavaScript recebe pela option. Nenhum deles é digitado aqui.
 *
 * E O QUE ELA NÃO DECLARA: o peso de quem pilota. Ele não entra em conta nenhuma
 * desta ferramenta — a constante de consumo por quilo está `pendente` — e
 * anunciá-lo no `featureList` seria a promessa que o item 2 do despacho de
 * 30/10/2026 já tirou da `description` desta mesma página.
 * ------------------------------------------------------------------------- */

add_action( 'wp_head', function () {
	if ( ! rodametria_f2_na_pagina() ) {
		return;
	}
	$d = rodametria_casca_banco( RODAMETRIA_ID_DADOS_F2 );
	if ( ! $d || ! function_exists( 'rodametria_casca_lista' ) ) {
		return;
	}

	$fatores = isset( $d['fatores_de_relevo_tela'] ) ? (array) $d['fatores_de_relevo_tela'] : array();
	$tensoes = isset( $d['campos']['tensoes_v'] ) ? (array) $d['campos']['tensoes_v'] : array();
	$amperes = isset( $d['campos']['amperagens_ah'] ) ? (array) $d['campos']['amperagens_ah'] : array();
	if ( ! $fatores || ! $tensoes || ! $amperes ) {
		return;
	}

	$relevos = array();
	foreach ( $fatores as $nome => $fator ) {
		$relevos[] = (string) $nome . ' ' . (string) $fator;
	}

	$desc = sprintf(
		'Calcula a faixa de autonomia real de um patinete elétrico a partir da tensão em volts e '
			. 'da amperagem em ampère-hora da bateria: devolve os watt-hora (V × Ah) e os '
			. 'quilômetros esperados, descontando o relevo do trajeto pelo fator medido de cada '
			. 'um dos %d relevos (%s), ao lado da autonomia que o anúncio declara. '
			. 'São %d tensões e %d amperagens no seletor.',
		count( $relevos ),
		rodametria_casca_lista( $relevos ),
		count( $tensoes ),
		count( $amperes )
	);

	/* O `featureList` SAO OS ROTULOS QUE O FORMULARIO SERVE, lidos da mesma lista
	   que ele le — ver `rodametria_f2_rotulos()`, inclusive por que o `peso` fica
	   de fora. */
	$rot      = rodametria_f2_rotulos();
	$entradas = array( $rot['tensao'], $rot['amperagem'], $rot['trajeto'], $rot['declarada'] );

	$app = array(
		'@context'            => 'https://schema.org',
		'@type'               => 'WebApplication',
		'@id'                 => rodametria_f2_url() . '#ferramenta',
		'name'                => rodametria_f2_h1(),
		'url'                 => rodametria_f2_url(),
		'applicationCategory' => 'UtilitiesApplication',
		'operatingSystem'     => 'Web',
		'inLanguage'          => 'pt-BR',
		'isAccessibleForFree' => true,
		'description'         => $desc,
		'featureList'         => $entradas,
		'publisher'           => array( '@id' => home_url( '/#organizacao' ) ),
	);
	if ( '' === (string) $app['name'] ) {
		unset( $app['name'] );
	}

	echo '<script type="application/ld+json" id="rodametria-f2-ferramenta">'
		. wp_json_encode( $app, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES )
		. '</script>' . "\n";
}, 7 );

/* ---------------------------------------------------------------------------
 * O JS DA F2 — NO RODAPE, E ELE NAO ESCREVE UMA FRASE SOZINHO
 *
 * Os moldes de frase e os fatores de relevo viajam da MESMA option que o PHP
 * leu. O navegador preenche o molde; ele nao tem texto proprio. E por isso que
 * a pagina nao pode dizer uma coisa no HTML servido e outra depois do clique.
 * ------------------------------------------------------------------------- */

add_action( 'wp_footer', function () {
	if ( ! rodametria_f2_na_pagina() ) {
		return;
	}
	$d = rodametria_casca_banco( RODAMETRIA_ID_DADOS_F2 );
	if ( ! $d ) {
		return;
	}

	$pacote = array(
		'fatores'   => $d['fatores_de_relevo'],
		'moldes'    => $d['frases_molde'],
		'relevo'    => $d['relevo_frase'],
		'degrau3'   => ! empty( $d['degrau_3_disponivel'] ),
		'tetoCarga' => isset( $d['constantes_usadas']['teto-de-carga-do-mercado-brasileiro']['valor'] )
			? $d['constantes_usadas']['teto-de-carga-do-mercado-brasileiro']['valor'] : null,
		'calibracao' => isset( $d['constantes_usadas']['calibracao-autonomia-declarada-contra-medida']['valor'] )
			? $d['constantes_usadas']['calibracao-autonomia-declarada-contra-medida']['valor'] : null,
	);
	?>
<?php rodametria_casca_abrir_roteiro(); ?>
(function(){
  var D = <?php echo wp_json_encode( $pacote, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES ); ?>;
  var form = document.querySelector('[data-rdm-f2-form]');
  var caixa = document.querySelector('[data-rdm-f2-caixa]');
  if (!form || !caixa) { return; }

  function num(x, casas){
    casas = casas || 0;
    var s = (Math.round(x * Math.pow(10, casas)) / Math.pow(10, casas))
      .toFixed(casas);
    var p = s.split('.');
    p[0] = p[0].replace(/\B(?=(\d{3})+(?!\d))/g, '.');
    return p.join(',');
  }
  function preencher(molde, vals){
    return molde.replace(/\{(\w+)\}/g, function(_, k){
      return (k in vals) ? vals[k] : '{' + k + '}';
    });
  }
  function fracao(txt){
    if (txt.indexOf('/') === -1) { return parseFloat(txt); }
    var p = txt.split('/');
    return parseFloat(p[0]) / parseFloat(p[1]);
  }

  var elV = form.querySelector('[data-rdm-f2-v]');
  var elAh = form.querySelector('[data-rdm-f2-ah]');
  var elPeso = form.querySelector('[data-rdm-f2-peso]');
  var elRelevo = form.querySelector('[data-rdm-f2-relevo]');
  var elAut = form.querySelector('[data-rdm-f2-aut]');

  /* O QUE CHEGA PELO ENDERECO (13/11/2026)
     --------------------------------------
     Este formulario e `method="get"` e manda os cinco campos para a propria
     URL — e ate hoje a pagina NAO LIA NENHUM. Quem chegava pelo convite da F3
     (`?rdm_peso=...`) ou por um endereco compartilhado via a pagina ignorar os
     numeros que ela mesma havia posto no endereco. O que entra aqui e SEMPRE
     numero de leitor: ou ele o digitou neste formulario, ou o declarou na F3 e
     clicou no convite. O SERVIDOR CONTINUA NAO ESCREVENDO VALOR NENHUM — o
     HTML entregue e byte por byte o de antes, o que e o que protege a 32.3 e o
     que mantem o item 2 do despacho de 13/11 fechado: a pagina nunca devolve
     um numero que ela mesma inventou.
     A VALIDACAO SAI DO PROPRIO CONTROLE, nunca de um numero escrito aqui:
     `select` responde pela lista de `option` que ele serve, e campo numerico
     responde pelos proprios `min`/`max`. Fato externo mora num lugar so, e
     aqui o lugar e o HTML do formulario. */
  function valorDaUrl(busca, nome){
    var partes = String(busca).replace(/^[?]/, '').split('&');
    for (var i = 0; i < partes.length; i++) {
      if (!partes[i]) { continue; }
      var corte = partes[i].indexOf('=');
      var chave = corte === -1 ? partes[i] : partes[i].slice(0, corte);
      if (chave.replace(/[+]/g, ' ') !== nome) { continue; }
      var cru = corte === -1 ? '' : partes[i].slice(corte + 1);
      try { return decodeURIComponent(cru.replace(/[+]/g, ' ')); }
      catch (e) { return null; }
    }
    return null;
  }

  function aplicarNoCampo(el, texto){
    if (!el || texto === null || texto === '') { return false; }
    if (el.tagName === 'SELECT') {
      for (var i = 0; i < el.options.length; i++) {
        if (el.options[i].value === texto) { el.value = texto; return true; }
      }
      return false;
    }
    /* Inteiro e nada mais: `step="1"` nos dois campos numericos, e
       `parseFloat` sozinho aceitaria "60kg", "6e2" e " 60". */
    if (!/^[0-9]{1,4}$/.test(texto)) { return false; }
    var n = parseInt(texto, 10);
    if (el.min !== '' && el.min !== undefined && n < parseFloat(el.min)) { return false; }
    if (el.max !== '' && el.max !== undefined && n > parseFloat(el.max)) { return false; }
    el.value = String(n);
    return true;
  }

  function aplicarUrl(busca){
    var mapa = [[elV, 'rdm_v'], [elAh, 'rdm_ah'], [elPeso, 'rdm_peso'],
                [elRelevo, 'rdm_relevo'], [elAut, 'rdm_aut']];
    var mexeu = false;
    for (var i = 0; i < mapa.length; i++) {
      if (aplicarNoCampo(mapa[i][0], valorDaUrl(busca, mapa[i][1]))) { mexeu = true; }
    }
    return mexeu;
  }

  function responder(){
    var v = parseFloat(elV.value);
    var ah = parseFloat(elAh.value);
    var peso = elPeso.value === '' ? null : parseFloat(elPeso.value);
    var relevo = elRelevo.value;
    var aut = elAut.value === '' ? null : parseFloat(elAut.value);
    /* O PESO SAIU DA GUARDA (13/11/2026, item 2): ele e OPCIONAL, nao entra em
       conta nenhuma, e deixa-lo na guarda fazia a pagina CONGELAR a resposta
       quando alguem apagava o campo — a caixa ficava com a frase anterior,
       dizendo um peso que ja nao estava mais la. */
    if (!(v > 0) || !(ah > 0)) { return; }
    if (peso !== null && !(peso > 0)) { return; }

    var wh = v * ah;
    var fator = fracao(String(D.fatores[relevo]));
    var frases = [];
    frases.push(preencher(D.moldes.wh, {v: num(v), ah: num(ah, 1), wh: num(wh)}));

    var rotulo, numero, unidade, porque;
    if (aut !== null && aut > 0) {
      var piso = aut / fator;
      if (piso === aut) {
        frases.push(preencher(D.moldes.km_plano, {teto: num(aut)}));
        numero = num(aut);
      } else {
        frases.push(preencher(D.moldes.km_degradado, {
          relevo_frase: D.relevo[relevo] || relevo,
          piso: num(piso), teto: num(aut)
        }));
        numero = num(piso) + ' a ' + num(aut);
      }
      rotulo = D.moldes.rotulo_km;
      unidade = 'km';
      porque = null;
    } else {
      frases.push(D.moldes.km_recusa);
      rotulo = D.moldes.rotulo_wh;
      numero = num(wh);
      unidade = 'Wh';
      /* A CAUSA NAO ENTRA NA CAIXA (13/11/2026, item 2). Ela vai para o
         conteiner proprio abaixo do bloco de compra, pelo mesmo motivo de
         pixel que o PHP explica la — e e APAGADA assim que a conta de km
         sai, senao a pagina explicaria uma recusa que ela nao fez. */
      porque = D.moldes.km_recusa_porque;
    }

    /* A RESSALVA DO PESO, abaixo do bloco de compra. Ela NAO sobe para a caixa:
       o item 2 do despacho de 30/10/2026 foi fechado pela segunda saida (o peso
       sai da PROMESSA), porque a primeira foi medida em navegador a 390 px e nao
       cabe — frase nova na caixa custa 97 px FIXOS e a 32.5 tinha 20 px de folga.
       E `peso_ladeira` so nasce onde existe faixa com DUAS PONTAS: ela fala do
       PISO DA FAIXA, e com ladeira sem autonomia declarada a caixa RECUSA o km,
       entao a ressalva mandava esperar o piso de uma faixa que nao existe. */
    var faixaComDuasPontas = (aut !== null && aut > 0 && fator !== 1);
    /* O PAR DE MOLDES DO PESO (13/11/2026, item 2): informado, o peso e
       NOMEADO — que e a decisao do item 2 de 30/10/2026 e continua de pe; nao
       informado, ele nao existe para ser nomeado, e a pagina nao devolve ao
       leitor um numero que ela mesma escreveu no campo dele. */
    var temPeso = (peso !== null && peso > 0);
    var ressalvas = [temPeso
      ? preencher(D.moldes.peso_informado, {peso: num(peso)})
      : D.moldes.peso];
    if (relevo === 'ladeira' && faixaComDuasPontas) {
      ressalvas.push(temPeso
        ? preencher(D.moldes.peso_ladeira_informado, {peso: num(peso)})
        : D.moldes.peso_ladeira);
    }
    if (temPeso && D.tetoCarga !== null && peso > D.tetoCarga) {
      ressalvas.push(preencher(D.moldes.peso_acima_do_teto, {
        peso: num(peso), teto_carga: num(D.tetoCarga)
      }));
    }

    caixa.querySelector('.rdm-molde-caixa-rotulo').textContent = rotulo;
    caixa.querySelector('.rdm-molde-caixa-numero').innerHTML =
      '<span class="rdm-num"></span> <span class="rdm-molde-caixa-unidade"></span>';
    caixa.querySelector('.rdm-molde-caixa-numero .rdm-num').textContent = numero;
    caixa.querySelector('.rdm-molde-caixa-unidade').textContent = unidade;

    var antigas = caixa.querySelectorAll('.rdm-molde-caixa-frase');
    for (var i = 0; i < antigas.length; i++) { antigas[i].remove(); }
    frases.forEach(function(f){
      var p = document.createElement('p');
      p.className = 'rdm-molde-caixa-frase';
      p.textContent = f;
      caixa.appendChild(p);
    });

    var alvoPorque = document.querySelector('[data-rdm-f2-porque]');
    if (alvoPorque) {
      alvoPorque.textContent = '';
      if (porque) {
        var pPorque = document.createElement('p');
        pPorque.textContent = porque;
        alvoPorque.appendChild(pPorque);
      }
    }

    var alvoRessalva = document.querySelector('[data-rdm-f2-ressalva]');
    if (alvoRessalva) {
      alvoRessalva.textContent = '';
      ressalvas.forEach(function(f){
        var p = document.createElement('p');
        p.textContent = f;
        alvoRessalva.appendChild(p);
      });
    }

    var barra = document.querySelector('[data-rdm-barra]');
    if (barra) {
      barra.querySelector('[data-rdm-barra-numero]').textContent = numero;
      barra.querySelector('.rdm-molde-barra-rotulo').textContent = rotulo;
    }
  }

  [elV, elAh, elPeso, elRelevo, elAut].forEach(function(el){
    el.addEventListener('change', responder);
    el.addEventListener('input', responder);
  });
  form.addEventListener('submit', function(e){
    e.preventDefault();
    responder();
    caixa.scrollIntoView({behavior: 'smooth', block: 'start'});
  });

  /* E SO AGORA O ENDERECO E LIDO, uma vez: se nenhum campo mudou, a pagina
     fica EXATAMENTE como o servidor a entregou — nao ha recomputo a esmo, e
     endereco sem parametro nosso nao mexe um pixel. Sem `scrollIntoView`: quem
     chega por link nao pediu para a pagina pular. */
  if (aplicarUrl(window.location.search)) { responder(); }
})();
<?php rodametria_casca_fechar_roteiro( 'rodametria-f2-js' ); ?>
	<?php
}, 30 );

/* ---------------------------------------------------------------------------
 * INSTALACAO DA PAGINA — pelo gancho da casca, nunca em toda requisicao
 * ------------------------------------------------------------------------- */

add_filter( 'rodametria_instalar', function ( $relato ) {
	$p = rodametria_casca_garantir_pagina(
		RODAMETRIA_F2_SLUG,
		'Quantos km o patinete elétrico faz de verdade',
		'[rodametria_f2]' );

	if ( empty( $p['id'] ) ) {
		$relato[] = 'f2: ERRO — ' . ( isset( $p['erro'] ) ? $p['erro'] : 'sem id' );

		return $relato;
	}
	$relato[] = 'f2: #' . $p['id'] . ' (' . $p['slug'] . ')'
		. ( empty( $p['slug_ok'] ) ? ' — ATENCAO: slug divergente' : '' );

	return $relato;
} );
