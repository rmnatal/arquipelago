<?php
/**
 * RODAMETRIA F3 — "AGUENTA O MEU PESO?"
 *
 * A TERCEIRA E ULTIMA DAS TRES FERRAMENTAS QUE ESTA ILHA EXISTE PARA TER. A F2
 * esta no ar desde 29/10/2026 e a F1 desde 06/11/2026 pela manha; esta nasceu
 * na tarde do mesmo dia.
 *
 * ESTE ARQUIVO E TRADUTOR, frase a frase, de `regras/f3.py`. Nenhum numero e
 * nenhuma frase de resposta e digitado aqui: tudo vem da option que o Sync
 * grava de `dados/f3-respostas.json`, escrito por `ferramentas/gerar-f3.py` a
 * partir de `regras/f3.py` e de `dados/constantes.json`. O motivo esta na
 * secao 8 do ARQUIPELAGO.md: a regra da DECISAO se escreve duas vezes de
 * proposito, e o FATO EXTERNO mora num lugar so.
 *
 * O QUE SEPARA ESTA FERRAMENTA DAS DUAS IRMAS, e e por isso que ela pode ir ao
 * ar hoje: A RESPOSTA PRINCIPAL NAO DEPENDE DO BANCO. Dado o peso de quem
 * pilota e o que ele carrega, a carga maxima a procurar sai de
 * `total x (1 + margem)` — aritmetica sobre a entrada da pessoa mais UMA
 * constante desta ilha. A vitrine e a segunda camada, e hoje ela esta VAZIA
 * por um motivo que a pagina NOMEIA com os numeros contados: os tres registros
 * do banco que declaram carga maxima declaram 120 kg, os tres lidos em ficha de
 * varejo grande, e NENHUM dos tres tem oferta aberta — pela 25.2 item sem piso
 * de compra nao entra em vitrine.
 *
 * A VIRADA QUE A TABELA PRE-RENDERIZADA PUBLICA E A TESE DESTA ILHA: com a
 * folga de 10%, 109 kg e o ultimo peso total que os 120 kg do teto de varejo
 * acolhem, e 110 kg ja nao. A pessoa do `VOZ.md` — "o patinete aguenta 100 kg,
 * voce e a mochila dao 108" — cabe por um quilo, e e por isso que o caso de
 * exemplo desta pagina e ela e nao um caso que passa folgado (32.1 item 4).
 *
 * 1.7.0 (13/11/2026) — O CONVITE PARA A F2 LEVA O NUMERO DO LEITOR, E SO O
 * DELE. Ate hoje o href servido saia com `?rdm_peso=<o peso do EXEMPLO desta
 * pagina>` e a F2 nunca leu `$_GET`: o parametro nao fazia nada, e no dia em
 * que fizesse entregaria a ela um numero que esta ilha escreveu. Agora o
 * servidor serve o href CRU e quem acrescenta o parametro e o JS, no instante
 * em que o leitor declara o peso — e ele manda `peso + carga`, porque o campo
 * da F2 e o peso COM MOCHILA e mandar so o piloto subestima o total. Campo
 * apagado devolve o href cru. Portao: `ferramentas/teste-passagem-de-peso.mjs`.
 *
 * 1.0.0 (06/11/2026) — a F3 nasce, com os campos ja prefixados pela 32.1-b e
 * com o `<noscript>` pelo componente da casca. Ela e a primeira ferramenta
 * desta ilha a nascer DENTRO do conserto da 32.1-b, que e exatamente o que a
 * regra pede ao mandar o componente morar na casca.
 */

if ( ! defined( 'RODAMETRIA_F3_VERSAO' ) ) {
	/* 1.15.0 -> 1.15.1 EM 24/12/2026: conserto de DEFEITO MEDIDO NO AR na propria
	   revisao 244, pelo portao `conferir-no-ar.py` — a oracao nova do `FAQPage`
	   escrevia `chegam a 150 kg, colhidos em 24/12/2026`, e a regua de contagem de
	   colheita leu `150 ... colhidos` como uma SEGUNDA colheita: a pagina passou a
	   responder DUAS coisas a "quantos voces colheram" (52 na tela, 150 no
	   JSON-LD). A oracao foi reescrita com o 52 antes do participio, que e o mesmo
	   numero que a tela declara. Nenhum numero mudou; mudou a ordem deles. */
	/* 1.14.0 -> 1.15.0 EM 24/12/2026: a prestacao de contas passa a FECHAR com a
	   carga que a LOJA declara no titulo do anuncio — 8 de 52 anuncios da
	   prateleira, de 60 kg a 150 kg, colhidos em 24/12 —, com o vendedor
	   nomeado como quem declara e com a frase dizendo que isso nao e ficha e nao
	   entra na conta nem na tabela. Metade de tela do item 2 do despacho da
	   leitura semanal de 23/12: a pagina respondia so com os 120 kg das tres
	   fichas enquanto a Visao Geral de IA daquela SERP respondia com 150 kg, que
	   o nosso banco de anuncios ja tinha.
	   NA MESMA VERSAO, e de proposito: a resposta do `FAQPage` — a metade que o
	   Google e as ferramentas de IA leem sem abrir formulario nenhum (secao 5 e
	   14.9) — ganha a mesma oracao, com o mesmo leitor dito. Ela ficava calada
	   sobre o teto que o mercado anuncia, e e ela que disputa com a Visao Geral de
	   IA. Nao e 1.15.1 porque os bytes de 1.15.0 nunca chegaram ao ar: a revisao
	   243 ainda nao tinha sido aplicada quando esta oracao entrou. */
	/* 1.13.0 -> 1.14.0 EM 24/12/2026: o <title> desta pagina passa a dizer
	   `peso maximo`, as palavras da consulta que ela GANHA, e deixa de dizer
	   `quantos quilos ... aguenta`, as palavras pelas quais ela foi servida a
	   uma consulta de MOTO em 53,0. Item 1 do despacho da leitura semanal de
	   23/12/2026. O <h1> NAO mudou, a URL NAO mudou e o corpo NAO perdeu uma
	   palavra. Ver o comentario longo da funcao do titulo, mais abaixo. */
	/* 1.12.0 -> 1.13.0 EM 18/12/2026: o piso da 25.2 desta ferramenta passa a
	   viajar com o `sub_id_2` dela ao lado do link. Ate hoje esta pagina servia
	   o MESMO encurtamento que a home e que /veiculos/patinete-eletrico/, com a
	   casa da ferramenta vazia no `utm_content` do 301 — medido, nao suposto.
	   Ver `regras/superficies.py`. */
	define( 'RODAMETRIA_F3_VERSAO', '1.15.1' );
}

/* A VERSAO DESTE SNIPPET VAI AO AR (20.7). A CHAVE E O `id` DO manifest.json, e
 * o que esta linha mede e a ATIVACAO e nao o byte: snippet gravado e NAO
 * ATIVADO (a 20.4) nao roda, este filtro nao e pendurado, e o `id` SIMPLESMENTE
 * NAO APARECE no /casca. A ausencia e o sinal. */
add_filter( 'rodametria_versoes', function ( $v ) {
	$v['rodametria-f3'] = RODAMETRIA_F3_VERSAO;

	return $v;
} );

if ( ! defined( 'RODAMETRIA_F3_SLUG' ) ) {
	/* A URL carrega a consulta MEDIDA do eixo C do corpus
	   (`patinete eletrico peso maximo suportado`, bloco 1, 28/10/2026), e nao
	   a pergunta do H1. Pela 32.3 ela nao muda mais depois de publicada. */
	define( 'RODAMETRIA_F3_SLUG', 'peso-maximo-patinete-eletrico' );
}

if ( ! defined( 'RODAMETRIA_ID_DADOS_F3' ) ) {
	define( 'RODAMETRIA_ID_DADOS_F3', 'f3-respostas' );
}

/* ---------------------------------------------------------------------------
 * O <title> E A `description` DESTA PAGINA SAEM DO DADO, E ISTO E O ITEM 1 DO
 * DESPACHO DA LEITURA SEMANAL DE 09/12/2026 (ESCRITO EM 10/12/2026) — E O
 * TITULO FOI REESCRITO EM 24/12/2026 PELO ITEM 1 DO DESPACHO DA LEITURA
 * SEMANAL DE 23/12, QUE MEDIU AS DUAS PONTAS DO MESMO ERRO NA MESMA JANELA.
 *
 * O QUE MUDOU, E AS DUAS CONSULTAS NOMEADAS DA JANELA 15->21/12 SAO AS DUAS
 * PROVAS, UMA DE CADA LADO (`dados/posicoes.md`, leitura de 23/12/2026):
 *
 *   `patinete eletrico peso maximo`       -> posicao  1,0  — a MELHOR da
 *      historia desta ilha, e sao as palavras do <h1> ("Peso maximo suportado
 *      por patinete eletrico"), que o <title> NAO tinha.
 *   `moto eletrica aguenta quantos quilos` -> posicao 53,0  — servida por ESTA
 *      pagina, que e de PATINETE, e sao as palavras do <title> de entao
 *      ("Quantos quilos um patinete eletrico aguenta?").
 *
 * Ou seja: o titulo anunciava a pagina para a familia ERRADA de veiculo e nao
 * trazia a palavra da consulta que ela ganha. A troca e so no titulo: o <h1>
 * fica como esta porque e ele que esta ganhando (12.1, "nao mexer em pagina que
 * esta subindo"), a URL nao muda (12.1, nunca) e NENHUMA palavra sai do corpo —
 * `aguenta` e `quantos quilos` continuam no <h2>, na tabela e no VOZ.md, que e
 * onde elas valem. O que elas nao podem mais fazer e assinar a aba.
 *
 * O NUMERO CONTINUA NO TITULO, E ISSO E A METADE DA 12.1 QUE NAO SE DESFAZ:
 * a banda 4-10 pede "titulo que promete o NUMERO", e a pagina segue em 8,5.
 * O que ele ganhou foi POSICAO NA FRASE — o `120 kg` saiu do caractere 63 para
 * o 34, porque titulo de 79 caracteres e cortado na SERP justamente no fim, que
 * era onde o numero morava. Promessa que o Google corta nao e promessa.
 *
 * E O PLURAL PASSOU A CONCORDAR COM QUEM O USA (32.8): `nas fichas que
 * declaram` com dois ou mais, `na unica ficha que declara` com um. A forma
 * anterior ("As fichas que declaram dizem %s kg") carregava o plural literal e
 * o banco de hoje tem TRES declarantes — um dia com um so, ela publicaria a
 * concordancia errada no campo que o Google guarda.
 *
 * O QUE FOI MEDIDO, e e a primeira consulta nomeada da historia desta ilha: na
 * janela 01->07/12 o Search Console serviu 16 impressoes, 0 clique, posicao
 * media 8,7 na pagina e 8,0 na consulta `quantos quilos um patinete eletrico
 * aguenta` — banda 4-10 da 12.1, que e literal sobre o que fazer aqui: *"esta
 * na primeira pagina e ainda nao e clicada. O trabalho aqui e de CTR, nao de
 * conteudo"*. O corpo da pagina NAO foi tocado e a URL NAO mudou (32.3).
 *
 * O TITULO ANTERIOR — "Peso maximo suportado por patinete eletrico — quanto
 * voce precisa" — nao tinha NENHUMA das palavras com que a pessoa pergunta
 * (`quantos quilos`, `aguenta`) e nao tinha numero. As duas faltas sao as que a
 * 12.1 manda consertar nesta banda: o titulo promete o NUMERO e a description
 * promete a FAIXA e a FONTE. `aguenta` e palavra do `VOZ.md` ("aguenta", "nao
 * aguenta", "no limite"), nao invencao de SEO.
 *
 * NENHUM NUMERO E DIGITADO AQUI, e a casca escreve a regra com todas as letras
 * na secao 1 dela: *"quando a pagina quer numero na description, ela o passa
 * pelo filtro com o numero ja derivado"*. Os quatro numeros saem da option que
 * o Sync grava de `dados/f3-respostas.json`: o teto e `compra.teto_do_banco_kg`,
 * quantos declaram e `compra.quantos_declaram_carga`, o total e
 * `compra.total_registros_veiculos` e a folga e `margem_pct`. Banco ausente
 * (instalacao, option nao gravada) devolve a forma SEM numero, que e a unica
 * degradacao honesta: titulo com numero inventado e o defeito que esta ilha paga
 * mais caro, e titulo e campo que o Google guarda.
 *
 * O TETO DE 160 DA `description` E COBRADO AQUI DENTRO, nao confiado ao
 * comprimento de hoje: com os numeros de 10/12 ela sai com 159 caracteres, um
 * abaixo do teto que `conferir-no-ar.py` cobra. Numero maior no banco (mais
 * registros, teto com casa decimal) estouraria, e o estouro cairia no ar e nao
 * aqui. Entao a forma longa e TENTADA e a curta e o desfecho, com o corte
 * medido pelo proprio filtro.
 * ------------------------------------------------------------------------- */

/** O numero como a tela desta ilha o escreve: sem casa decimal quando e inteiro. */
if ( ! function_exists( 'rodametria_f3_meta_numero' ) ) {
function rodametria_f3_meta_numero( $v ) {
	if ( null === $v || '' === $v ) {
		return null;
	}

	return rodametria_f3_numero( $v );
}
}

/**
 * O par (titulo, description) desta pagina, DERIVADO do banco.
 *
 * Devolve sempre as duas chaves. Sem banco, as duas saem na forma sem numero.
 */
if ( ! function_exists( 'rodametria_f3_titulo_e_description' ) ) {
function rodametria_f3_titulo_e_description() {
	$sem_numero = array(
		'titulo'      => 'Peso máximo de patinete elétrico: o que a ficha precisa declarar',
		'description' => 'Diga o seu peso e o que você carrega: a conta devolve a carga '
			. 'máxima que o patinete precisa declarar na ficha, com a folga que a gente '
			. 'exige e o motivo dela.',
	);

	$d = rodametria_casca_banco( RODAMETRIA_ID_DADOS_F3 );
	if ( ! is_array( $d ) || empty( $d['compra'] ) || ! is_array( $d['compra'] ) ) {
		return $sem_numero;
	}

	$c       = $d['compra'];
	$teto    = rodametria_f3_meta_numero( isset( $c['teto_do_banco_kg'] ) ? $c['teto_do_banco_kg'] : null );
	$quantos = isset( $c['quantos_declaram_carga'] ) ? (int) $c['quantos_declaram_carga'] : 0;
	$total   = isset( $c['total_registros_veiculos'] ) ? (int) $c['total_registros_veiculos'] : 0;
	$folga   = rodametria_f3_meta_numero( isset( $d['margem_pct'] ) ? $d['margem_pct'] : null );

	/* SEM TETO NAO HA NUMERO A PROMETER. Zero registro declarando carga e um
	   estado real deste banco (os 11 de hoje em `nao_declaram_carga` seriam 14
	   amanha), e nesse dia o titulo volta a ser a pergunta sem numero — nunca a
	   pergunta com um numero que ninguem declarou. */
	if ( null === $teto || $quantos < 1 ) {
		return $sem_numero;
	}

	$titulo = sprintf(
		'Peso máximo de patinete elétrico: %s kg %s',
		$teto,
		1 === $quantos ? 'na única ficha que declara' : 'nas fichas que declaram'
	);

	$longa = sprintf(
		'Dos %d veículos que a gente leu, %d declaram carga máxima — e os %d dizem %s kg, '
		. 'lido em ficha de varejo. A conta soma o seu peso e a mochila, com %s%% de folga.',
		$total, $quantos, $quantos, $teto, $folga
	);
	$curta = sprintf(
		'Os %d veículos do nosso banco que declaram carga máxima dizem %s kg, lido em ficha '
		. 'de varejo. A conta soma o seu peso e a mochila, com %s%% de folga.',
		$quantos, $teto, $folga
	);

	foreach ( array( $longa, $curta ) as $tentativa ) {
		if ( mb_strlen( $tentativa, 'UTF-8' ) <= 160 ) {
			return array( 'titulo' => $titulo, 'description' => $tentativa );
		}
	}

	/* As duas estouraram: a description perde a promessa da fonte e nao o teto
	   do ar. Titulo com numero fica — ele nao tem teto cobrado. */
	return array(
		'titulo'      => $titulo,
		'description' => sprintf(
			'Os %d que declaram carga máxima dizem %s kg. A conta soma o seu peso e a '
			. 'mochila, com %s%% de folga.',
			$quantos, $teto, $folga
		),
	);
}
}

/* A pagina entra no mapa da casca por filtro: a casca nao conhece o nome dela
   (32.6-b — a casca nao cresce quando a ilha cresce). */
add_filter( 'rodametria_paginas', function ( $mapa ) {
	$meta = rodametria_f3_titulo_e_description();

	$mapa[ RODAMETRIA_F3_SLUG ] = array(
		'nome'    => 'Carga máxima',
		/* O TITULO E AS PALAVRAS DA CONSULTA QUE ESTA PAGINA GANHA MAIS O
		   NUMERO (item 1 do despacho de 23/12/2026, que reescreveu o de
		   09/12/2026). Ver o comentario longo acima: `peso maximo` sai da
		   consulta medida em 1,0, o numero sai do banco, e a pergunta
		   `quantos quilos ... aguenta` saiu daqui porque era por ela que esta
		   pagina de PATINETE era servida a consulta de MOTO. */
		'titulo'  => $meta['titulo'],
		'tipo'    => 'ferramenta',
		'pai'     => 'inicio',
		'no_menu' => false,
		/* 160 e o teto que o portao de ar cobra (item 5 do despacho de 30/10),
		   e ele e cobrado DENTRO de `rodametria_f3_titulo_e_description()`.
		   E ela PROMETE O QUE A PAGINA ENTREGA: a faixa que as fichas declaram,
		   de onde ela foi lida, e a conta da carga minima com a folga. Nao
		   promete vitrine, porque a vitrine esta vazia — descricao que promete o
		   que a primeira tela recusa e a pagina se desdizendo na propria aba.
		   A FRASE ANTERIOR ("Diga o seu peso e o que voce carrega: ...") nao
		   tinha numero nenhum e segue viva como a forma SEM BANCO, logo acima. */
		'description' => $meta['description'],
	);

	return $mapa;
} );

if ( ! function_exists( 'rodametria_f3_na_pagina' ) ) {
function rodametria_f3_na_pagina() {
	return rodametria_casca_slug_atual() === RODAMETRIA_F3_SLUG;
}
}

if ( ! function_exists( 'rodametria_f3_url' ) ) {
function rodametria_f3_url() {
	return home_url( '/' . RODAMETRIA_F3_SLUG . '/' );
}
}

/** Numero em portugues. NENHUMA conta mora aqui: so a forma. */
if ( ! function_exists( 'rodametria_f3_numero' ) ) {
function rodametria_f3_numero( $v ) {
	$f = (float) $v;
	if ( $f === floor( $f ) ) {
		return number_format( $f, 0, ',', '.' );
	}

	return rtrim( rtrim( number_format( $f, 1, ',', '.' ), '0' ), ',' );
}
}

/* ---------------------------------------------------------------------------
 * O FORMULARIO (32.1, item 3) — JA PREENCHIDO com o caso de exemplo.
 *
 * OS NOMES DOS CAMPOS CARREGAM O PREFIXO DA ILHA (32.1-b), e esta ferramenta e
 * a primeira a nascer com eles. O motivo nao e arrumacao: o formulario e
 * `method="get"` para a propria pagina e o JavaScript e quem chama
 * `preventDefault()`, entao a URL que o botao monta e uma pagina de verdade. Um
 * campo chamado `peso` ou `carga` nao colide com query var do WordPress HOJE —
 * foi medido —, mas a lista reservada tem mais de trinta nomes curtos e muda
 * com a versao. Prefixo proprio torna a classe inteira impossivel.
 * ------------------------------------------------------------------------- */

/**
 * OS ROTULOS DOS CAMPOS DESTA FERRAMENTA, NUM LUGAR SO (08/12/2026)
 *
 * A causa esta no comentario gemeo de `rodametria_f2_rotulos()` e nao se repete
 * aqui (20.7): o `featureList` do `WebApplication` da 5.3 enumera o que a
 * ferramenta recebe, e rotulo PARECIDO com o do formulario e duas declaracoes
 * do mesmo fato. O formulario e o JSON-LD leem a mesma lista.
 */
if ( ! function_exists( 'rodametria_f3_rotulos' ) ) {
function rodametria_f3_rotulos() {
	return array(
		'peso'  => 'Seu peso',
		'carga' => 'O que você carrega',
	);
}
}

if ( ! function_exists( 'rodametria_f3_formulario_html' ) ) {
function rodametria_f3_formulario_html( $d ) {
	$ex  = $d['campos']['exemplo'];
	$rot = rodametria_f3_rotulos();

	$html  = '<form class="rdm-f-formulario rdm-f3" data-rdm-f3-form'
		. ' method="get" action="' . esc_url( rodametria_f3_url() ) . '">';
	$html .= '<div class="rdm-f-campos">';

	$html .= '<p class="rdm-f-campo"><label for="rdm-f3-peso">' . esc_html( $rot['peso'] ) . '</label>'
		. '<input id="rdm-f3-peso" name="rdm_peso" type="number" inputmode="numeric"'
		. ' min="' . esc_attr( (int) $d['campos']['peso_minimo_kg'] ) . '"'
		. ' max="' . esc_attr( (int) $d['campos']['peso_maximo_kg'] ) . '"'
		. ' step="1" value="' . esc_attr( (int) $ex['peso_piloto_kg'] ) . '" data-rdm-f3-peso>'
		. '<span class="rdm-f-dica">Em kg, só você</span></p>';

	$html .= '<p class="rdm-f-campo"><label for="rdm-f3-carga">' . esc_html( $rot['carga'] ) . '</label>'
		. '<input id="rdm-f3-carga" name="rdm_carga" type="number" inputmode="numeric"'
		. ' min="0" max="' . esc_attr( (int) $d['campos']['carga_maxima_kg'] ) . '"'
		. ' step="1" value="' . esc_attr( (int) $ex['carga_kg'] ) . '" data-rdm-f3-carga>'
		. '<span class="rdm-f-dica">Mochila, compras, capacete — 0 se não leva nada</span></p>';

	$html .= '</div>';
	$html .= '<p class="rdm-f-acao"><button class="rdm-f-botao" type="submit">'
		. 'Ver de quanto eu preciso</button></p>';
	$html .= '</form>';

	return $html;
}
}

/**
 * O AVISO DE JAVASCRIPT DESLIGADO (32.1-b). A FORMA vem da casca (32.6-b); o
 * TEXTO e desta pagina, porque o que ela oferece a quem esta sem JavaScript —
 * a tabela de pesos ja calculados — e dela. OS NUMEROS SAEM DO BANCO.
 */
if ( ! function_exists( 'rodametria_f3_noscript_html' ) ) {
function rodametria_f3_noscript_html( $d ) {
	$ex = $d['campos']['exemplo'];

	return rodametria_casca_noscript( array(
		'A conta responde no seu navegador. Com o JavaScript desligado, o botão '
		. 'recarrega a página e a resposta abaixo continua sendo a do exemplo já '
		. 'preenchido no formulário — '
		. rodametria_f3_numero( $ex['peso_piloto_kg'] ) . ' kg de pessoa e '
		. rodametria_f3_numero( $ex['carga_kg'] ) . ' kg de carga. A tabela '
		. '“Já calculado para outros pesos”, mais abaixo, responde sem precisar de '
		. 'conta: ela traz a carga mínima de cada peso, inclusive o seu.',
	) );
}
}

/* ---------------------------------------------------------------------------
 * A CAIXA DE RESULTADO (32.1, item 4), JA PRE-RENDERIZADA.
 *
 * O numero e a carga minima recomendada — a resposta que nao depende do banco.
 * O rotulo e MOLDE e nao literal, porque ele aparece em TRES lugares (a caixa,
 * a barra fixa do telefone e a recomputacao do navegador) e literal repetido em
 * tres lugares diverge em dois deles.
 * ------------------------------------------------------------------------- */
if ( ! function_exists( 'rodametria_f3_frase_do_minimo' ) ) {
/**
 * A FRASE QUE EXPLICA O MINIMO, LIDA DO BANCO NUM LUGAR SO (28/12/2026).
 *
 * O campo mudou de nome junto com o molde — era `frase_margem` e e
 * `frase_minimo_explicado`, porque a frase deixou de ser so sobre a margem: ela
 * agora carrega o valor EXATO da conta e a direcao do arredondamento, que era o
 * que faltava para o leitor refazer o numero (ronda de 28/12/2026, item 2).
 *
 * O RECUO AO NOME ANTIGO NAO E ZELO DECORATIVO, e ele some sozinho: dentro de
 * UMA revisao o Sync aplica os `dados/*` e os `snippets/*` no mesmo laco, e
 * entre os dois ha uma janela de segundos em que o snippet novo pode ler o banco
 * velho. Sem o recuo, essa janela serve a caixa de resultado com UMA frase em
 * vez de duas — e a 20.4 ja registra que o visitante ve 200 enquanto isso.
 * Tres lugares liam o campo; agora os tres passam por aqui (20.7).
 */
function rodametria_f3_frase_do_minimo( $r ) {
	if ( ! empty( $r['frase_minimo_explicado'] ) ) {
		return (string) $r['frase_minimo_explicado'];
	}
	return isset( $r['frase_margem'] ) ? (string) $r['frase_margem'] : '';
}
}

if ( ! function_exists( 'rodametria_f3_resultado_html' ) ) {
function rodametria_f3_resultado_html( $d ) {
	$r = $d['resposta_exemplo'];
	$m = $d['frases_molde'];

	$frases = array( $r['frase_precisa'], rodametria_f3_frase_do_minimo( $r ) );

	return rodametria_casca_caixa(
		$m['rotulo_precisa'], $r['carga_minima_tela'], 'kg', $frases, 'verde',
		' data-rdm-f3-caixa' )
		/* O PISO VIAJA PARA A BARRA (25/11/2026, 19h2xZ), pela mesma expressao que
		   vai para o bloco de compra: medido no ar na revisao 145, esta pagina
		   servia `Por que nao indicamos` na barra fixa acima de um link de compra
		   visivel no proprio `#comprar`. */
		. rodametria_casca_barra_fixa( $m['rotulo_precisa'], $r['carga_minima_tela'], 'kg',
			(array) $d['compra']['vitrine'],
			rodametria_f3_piso_da_busca( $d ) );
}
}

/* ---------------------------------------------------------------------------
 * OS TRES GRUPOS DA 3.2, NA ORDEM EM QUE A PAGINA OS SERVE.
 *
 * A ORDEM E REGRA E NAO ARRUMACAO: a 3.2 e literal ao dizer que o grupo do
 * meio "nunca aparece em primeiro lugar", porque a secao 7 chama de defeito
 * GRAVE recomendar em primeiro lugar um produto que a propria pagina diz nao
 * servir. A ordem sai de `grupos_em_ordem` do banco, nunca escrita aqui.
 *
 * O CONTEINER EXISTE NO HTML MESMO VAZIO, porque e nele que o navegador
 * reescreve os grupos quando a pessoa troca o peso.
 * ------------------------------------------------------------------------- */
if ( ! function_exists( 'rodametria_f3_grupos_html' ) ) {
function rodametria_f3_grupos_html( $d ) {
	$r = $d['resposta_exemplo'];
	$m = $d['frases_molde'];

	$titulo_do_grupo = array(
		'folga'       => $m['titulo_folga'],
		'no_limite'   => $m['titulo_no_limite'],
		'nao_aguenta' => $m['titulo_nao_aguenta'],
	);

	$html = '<div class="rdm-f3-grupos" data-rdm-f3-grupos>';

	foreach ( (array) $d['grupos_em_ordem'] as $g ) {
		$linhas = isset( $r['linhas'][ $g ] ) ? (array) $r['linhas'][ $g ] : array();
		if ( ! $linhas ) {
			continue;
		}
		$html .= '<h3 class="rdm-f3-grupo-titulo">'
			. esc_html( $titulo_do_grupo[ $g ] ) . '</h3>';
		$html .= '<ul class="rdm-f3-lista">';
		foreach ( $linhas as $l ) {
			$html .= '<li>' . esc_html( $l['frase'] ) . '</li>';
		}
		$html .= '</ul>';

		/* A RESSALVA SOURCED DA 3.4 vem logo DEPOIS do grupo do meio, e so
		   quando ele existe: a pagina avisando sobre um grupo que ela nao
		   mostra seria a pagina se desdizendo. */
		if ( 'no_limite' === $g ) {
			foreach ( (array) $r['frases_ressalva'] as $f ) {
				$html .= '<p class="rdm-f3-ressalva">' . esc_html( $f ) . '</p>';
			}
		}
	}

	/* A CAUSA DE LISTA VAZIA NAO MORA AQUI, E ISSO FOI MEDIDO NO AR EM
	   06/11/2026, LENDO A PAGINA. Ela moro aqui ate a primeira leitura: o
	   paragrafo de 300 caracteres saia DUAS VEZES na mesma pagina — uma como
	   causa do bloco de compra vazio e outra logo abaixo, neste bloco —, e as
	   duas eram byte por byte a mesma frase.
	   E O DEFEITO ERA MEU, no mesmo arquivo em que eu acabara de consertar o
	   gemeo dele na casca: a afirmacao de ar que escrevi compara os dois
	   paragrafos DENTRO do bloco de compra, e esta duplicata atravessa dois
	   blocos. Um fato, um lugar (20.7): a causa mora no BLOCO DE COMPRA, que e
	   quem precisa explicar por que nao ha o que comprar, e e la que o
	   navegador a reescreve. Este bloco fica com o que e dele — os grupos e os
	   nomes. */

	/* E OS NOMES DE QUEM SERVIRIA E NAO TEM LINK, porque a secao 7 manda
	   nomear em vez de sumir — e a frase de vazio acima aponta para eles. */
	$servem = isset( $d['compra']['serviriam_sem_oferta'] )
		? (array) $d['compra']['serviriam_sem_oferta'] : array();
	if ( $servem ) {
		/* ROTULO PROPRIO, e nao o da prestacao de contas: os dois blocos mostram
		   os mesmos nomes por motivos diferentes (aqui, a carga de cada um;
		   la, a conta que fecha os 17), e dois blocos com o MESMO titulo leem
		   como a pagina se repetindo. */
		$html .= '<h3 class="rdm-f3-grupo-titulo">'
			. esc_html( $m['titulo_aguentam_sem_link'] ) . '</h3>';
		$html .= '<ul class="rdm-f3-lista">';
		foreach ( $servem as $s ) {
			$html .= '<li>' . esc_html( $s['nome'] ) . ' — '
				. '<span class="rdm-num">'
				. esc_html( rodametria_f3_numero( $s['carga_max_kg'] ) )
				. '</span> kg declarados</li>';
		}
		$html .= '</ul>';
	}

	$html .= '</div>';

	return $html;
}
}

/* ---------------------------------------------------------------------------
 * A PRESTACAO DE CONTAS DA SECAO 7 — todo registro em EXATAMENTE um grupo, com
 * nome proprio, e os numeros CONTADOS do banco e nunca digitados aqui.
 * ------------------------------------------------------------------------- */
if ( ! function_exists( 'rodametria_f3_contas_html' ) ) {
function rodametria_f3_contas_html( $d ) {
	$c = $d['compra']['contagem'];
	$g = $d['compra']['grupos'];
	$m = $d['frases_molde'];

	$nomes = function ( $lista ) {
		$out = array();
		foreach ( (array) $lista as $x ) {
			$out[] = $x['nome'];
		}

		return implode( ', ', $out );
	};

	// OS TRES GRUPOS QUE A CONTA PRECISA PARA FECHAR. `fora_do_banco` entrou em
	// 09/11/2026: o dado sempre esteve aqui (o gerador o grava) e esta lista
	// tinha DUAS chaves, entao os tres `excluido_do_banco` ficavam invisiveis e
	// os grupos servidos somavam 14 contra os 17 que o paragrafo anuncia.
	$rotulos = array(
		'nao_declaram_carga'  => $m['titulo_sem_carga'],
		'sem_saida_de_compra' => $m['titulo_sem_compra'],
		'fora_do_banco'       => $m['titulo_fora_do_banco'],
	);

	$html = '<div class="rdm-f3-contas">';

	$html .= '<p>Dos <span class="rdm-num">'
		. esc_html( rodametria_f3_numero( $d['compra']['total_registros_veiculos'] ) )
		. '</span> veículos que o nosso banco tem, <span class="rdm-num">'
		. esc_html( rodametria_f3_numero( $d['compra']['quantos_declaram_carga'] ) )
		. '</span> declaram a carga máxima na ficha. Os outros não entram nesta conta, '
		. 'e a razão está dita abaixo: a gente não estima carga máxima por tamanho de '
		. 'roda, por potência nem por aparência.</p>';

	foreach ( $rotulos as $chave => $rotulo ) {
		$quantos = isset( $c[ $chave ] ) ? (int) $c[ $chave ] : 0;
		if ( ! $quantos ) {
			continue;
		}
		$html .= '<h3 class="rdm-f3-grupo-titulo">' . esc_html( $rotulo )
			. ' (<span class="rdm-num">' . esc_html( rodametria_f3_numero( $quantos ) )
			. '</span>)</h3>';
		$html .= '<p>' . esc_html( $nomes( isset( $g[ $chave ] ) ? $g[ $chave ] : array() ) )
			. '</p>';
	}

	/* A FAIXA QUE A LOJA DECLARA NO TITULO DO ANUNCIO (24/12/2026, metade de tela
	   do item 2 do despacho da leitura semanal de 23/12).
	   ELA FECHA ESTE BLOCO E NAO O ABRE, de proposito: a conta dos 17 registros e
	   a da FICHA, e esta frase e o contraponto dela. Posta antes, ela seria lida
	   como parte da conta — e o molde diz, com todas as letras, que nao entra
	   nela. Todo numero sai de `compra.carga_na_palavra_da_loja`, contado em
	   `regras/f3.py`, e nenhum e digitado aqui. */
	$html .= rodametria_f3_carga_da_loja_html( $d );

	$html .= '</div>';

	return $html;
}
}

/* ---------------------------------------------------------------------------
 * A CARGA NA PALAVRA DA LOJA (24/12/2026) — o nivel 6 da escada de fontes na
 * tela, COM O LEITOR DITO.
 *
 * Por que ela existe: ate hoje esta pagina respondia a pergunta do peso so com
 * o que as nossas FICHAS declaram — tres registros, 120 kg os tres — enquanto o
 * nosso proprio banco de anuncios, recolhido toda semana, trazia a loja
 * escrevendo de 60 kg a 150 kg nos titulos e nunca publicava isso. A leitura
 * semanal de 23/12 mediu a Visao Geral de IA daquela SERP respondendo com os
 * 150 kg que nos tinhamos e nao diziamos.
 *
 * O QUE ELA NAO FAZ, e e a metade que a mantem honesta: nao vira `carga_max_kg`
 * de registro, nao entra na contagem dos grupos, nao entra na tabela e nao
 * multiplica nada. O molde nomeia o vendedor como quem declara, porque numero de
 * nivel 6 na tela sem dizer de quem e promessa da ilha.
 *
 * VAZIO E VAZIO, nunca molde cru: sem `tem` a funcao devolve string vazia e o
 * bloco fecha sem ela.
 * ------------------------------------------------------------------------- */
if ( ! function_exists( 'rodametria_f3_carga_da_loja_html' ) ) {
function rodametria_f3_carga_da_loja_html( $d ) {
	$l = isset( $d['compra']['carga_na_palavra_da_loja'] )
		? (array) $d['compra']['carga_na_palavra_da_loja'] : array();
	$molde = isset( $d['frases_molde']['carga_na_palavra_da_loja'] )
		? (string) $d['frases_molde']['carga_na_palavra_da_loja'] : '';
	$teto = isset( $d['compra']['teto_do_banco_kg'] ) ? $d['compra']['teto_do_banco_kg'] : null;

	if ( empty( $l['tem'] ) || '' === $molde || null === $teto ) {
		return '';
	}

	$prateleira = isset( $l['prateleira'] ) ? trim( (string) $l['prateleira'] ) : '';
	if ( '' === $prateleira ) {
		return '';
	}

	/* OS NUMEROS SAIEM EM MONOESPACADA (DESIGN.md: todo numero e toda unidade),
	   e por isso o molde e preenchido com o `<span>` ja montado e o texto ao
	   redor e escapado em pedacos. `esc_html` no molde inteiro mataria o span. */
	$num = function ( $v ) {
		return '<span class="rdm-num">' . esc_html( rodametria_f3_numero( $v ) ) . '</span>';
	};

	$frase = $molde;
	$pares = array(
		'{de_quantos}'    => $num( (int) $l['de_quantos'] ),
		'{quantos}'       => $num( (int) $l['quantos'] ),
		'{minimo}'        => $num( (int) $l['minimo_kg'] ),
		'{maximo}'        => $num( (int) $l['maximo_kg'] ),
		'{teto_do_banco}' => $num( $teto ),
		'{prateleira}'    => esc_html( $prateleira ),
		'{colhido_em}'    => '<span class="rdm-num">'
			. esc_html( rodametria_f3_data( isset( $l['colhido_em'] ) ? $l['colhido_em'] : '' ) )
			. '</span>',
	);
	/* O TEXTO DO MOLDE E ESCAPADO ANTES, e so depois as casas sao preenchidas com
	   o HTML dos numeros: escapar depois comeria os proprios spans. O molde e
	   nosso, vem do repositorio, e mesmo assim passa por `esc_html` — a cicatriz
	   de 29/10/2026 nesta ilha foi texto de bastidor chegando a tela POR DADO. */
	$frase = esc_html( $frase );
	foreach ( $pares as $casa => $valor ) {
		$frase = str_replace( esc_html( $casa ), $valor, $frase );
	}

	return '<h3 class="rdm-f3-grupo-titulo">'
		. esc_html( 'O que a loja declara, e quem declara' )
		. '</h3><p>' . $frase . '</p>';
}
}

/* ---------------------------------------------------------------------------
 * A TABELA PRE-RENDERIZADA (32.1, item 6) — VISIVEL, nunca recolhida: e o que
 * as IAs citam. Cada linha e um PESO, e a carga minima de cada uma vem
 * recomputada pela referencia, nunca digitada.
 * ------------------------------------------------------------------------- */
if ( ! function_exists( 'rodametria_f3_tabela_html' ) ) {
function rodametria_f3_tabela_html( $d ) {
	$html  = '<div class="rdm-tabela-rolo"><table class="rdm-tabela">';
	$html .= '<thead><tr>'
		. '<th scope="col">Você mais o que carrega</th>'
		. '<th scope="col">Carga mínima a procurar</th>'
		. '<th scope="col">Do nosso banco, quantos aguentariam</th>'
		. '</tr></thead><tbody>';

	foreach ( (array) $d['tabela']['linhas'] as $l ) {
		$html .= '<tr>';
		$html .= '<td><span class="rdm-num">'
			. esc_html( rodametria_f3_numero( $l['peso_total_kg'] ) ) . '</span> kg</td>';
		$html .= '<td><span class="rdm-num">'
			. esc_html( $l['carga_minima_tela'] ) . '</span> kg</td>';
		$html .= '<td><span class="rdm-num">'
			. esc_html( rodametria_f3_numero( $l['quantos_do_banco_aguentariam'] ) )
			. '</span> de <span class="rdm-num">'
			. esc_html( rodametria_f3_numero( $d['compra']['quantos_declaram_carga'] ) )
			. '</span></td>';
		$html .= '</tr>';
	}

	$html .= '</tbody></table></div>';

	return $html;
}
}

/** A data em portugues. A irma tem a dela; esta nao vai para a casca porque
 * duas linhas repetidas custam menos que um componente que ninguem procura. */
if ( ! function_exists( 'rodametria_f3_data' ) ) {
function rodametria_f3_data( $iso ) {
	if ( ! $iso ) {
		return 'data não registrada';
	}
	$t = strtotime( $iso );

	return $t ? date_i18n( 'd/m/Y', $t ) : (string) $iso;
}
}

/* ---------------------------------------------------------------------------
 * AS DOBRAS (32.1, item 7). O texto continua no HTML servido e legivel com o
 * JavaScript desligado (32.3 e 22.8).
 * ------------------------------------------------------------------------- */
if ( ! function_exists( 'rodametria_f3_dobras_html' ) ) {
function rodametria_f3_dobras_html( $d ) {
	$r = $d['resposta_exemplo'];
	$html = '';

	/* COMO CHEGAMOS NO NUMERO.
	   A frase do minimo NAO SE REPETE AQUI, e isso foi medido no ar em
	   06/11/2026: ela ja esta na CAIXA DE RESULTADO, e a pagina servia os
	   mesmos 200 caracteres duas vezes. A dobra explica o MECANISMO; o numero e
	   a razao dele ficam na caixa, que e onde a pessoa olha primeiro. */
	$corpo = '<p>A conta é uma só: somamos o seu peso com o que você carrega e '
		. 'acrescentamos a folga. O resultado é a carga máxima que a ficha do veículo '
		. 'precisa declarar — não é o peso que ele “provavelmente” aguenta.</p>';
	foreach ( (array) $r['frases_mercado'] as $f ) {
		$corpo .= '<p>' . esc_html( $f ) . '</p>';
	}
	$html .= rodametria_casca_dobra( 'Como chegamos nesse número', $corpo );

	/* O QUE ESTA CONTA SE RECUSA A FAZER (3.5) */
	$corpo = '<ul>';
	$corpo .= '<li>Não estimamos a carga máxima de um veículo que não a declara. '
		. 'Sem o número na ficha, ele fica de fora da comparação e aparece nomeado, '
		. 'com a causa.</li>';
	$corpo .= '<li>Não falamos de garupa, carona nem bagageiro: não medimos nada '
		. 'disso, e o que não medimos a gente não publica.</li>';
	$corpo .= '<li>Não devolvemos lista vazia em silêncio. Quando ninguém serve, a '
		. 'página diz por que e com quantos veículos ela contou.</li>';
	$corpo .= '<li>A folga é critério nosso e a página nunca a atribui a ninguém. '
		. 'Procuramos uma régua publicada em percentual e não achamos: o que existe '
		. 'publicado é qualitativo.</li>';
	$corpo .= '</ul>';
	$html .= rodametria_casca_dobra( 'O que esta conta se recusa a fazer', $corpo );

	/* COMO SABEMOS — fonte nomeada e data (32.4: procedencia continua) */
	$corpo = '<ul>';
	foreach ( (array) $d['constantes_usadas'] as $c ) {
		if ( empty( $c['fonte'] ) ) {
			continue;
		}
		$corpo .= '<li>' . esc_html( $c['fonte'] );
		if ( ! empty( $c['verificado_em'] ) ) {
			$corpo .= ' <span class="rdm-f3-data">(conferido em '
				. esc_html( rodametria_f3_data( $c['verificado_em'] ) )
				. ')</span>';
		}
		$corpo .= '</li>';
	}
	/* A DATA QUE A PROSA DECLARA, E ELA TEM DE SER A MESMA DO `dateModified` DO
	   JSON-LD (20.7: um fato, uma fonte). O portao de ar REPROVOU esta pagina
	   por isso na primeira conferencia: o JSON-LD dizia 06/11/2026 e a prosa
	   trazia so os 28/10/2026 das constantes — duas declaracoes do mesmo fato
	   comecam iguais e so uma sobe. As duas saem agora de `gerado_em`. */
	$corpo .= '</ul>';
	$corpo .= '<p class="rdm-fonte">Esta página foi gerada a partir do nosso banco em '
		. esc_html( rodametria_f3_data( isset( $d['gerado_em'] ) ? $d['gerado_em'] : '' ) )
		. ', e os números de veículos citados nela são contados no banco, nunca '
		. 'escritos à mão.</p>';
	$html .= rodametria_casca_dobra( 'Como sabemos', $corpo );

	return $html;
}
}

/* ---------------------------------------------------------------------------
 * A PAGINA, na ordem da 32.1.
 * ------------------------------------------------------------------------- */
/**
 * O PISO DA 25.2 DESTA FERRAMENTA, LIDO DO DADO PUBLICADO (25/11/2026).
 *
 * A FRASE SAI DO MOLDE E NUNCA DAQUI, pela secao 8 e pela 32.4: nenhum numero e
 * nenhuma frase de resposta desta ferramenta e digitada dentro do snippet. O
 * molde `piso_de_compra` viaja em `frases_molde`, e o nome da prateleira vem do
 * banco de ofertas por dentro de `compra.piso_da_busca` — que e o campo que a
 * 25.2-c regra 1 manda viver FORA do bloco da vitrine.
 *
 * DEVOLVE `url_busca` VAZIA quando o piso nao existe, e a casca, recebendo isso,
 * DIZ que a tela esta sem link de loja em vez de servir `href` vazio.
 */
if ( ! function_exists( 'rodametria_f3_piso_da_busca' ) ) {
function rodametria_f3_piso_da_busca( $d ) {
	$p = isset( $d['compra']['piso_da_busca'] )
		? (array) $d['compra']['piso_da_busca'] : array();
	$u = isset( $p['url_busca'] ) ? trim( (string) $p['url_busca'] ) : '';
	$prateleira = isset( $p['prateleira'] ) ? trim( (string) $p['prateleira'] ) : '';
	$molde = isset( $d['frases_molde']['piso_de_compra'] )
		? (string) $d['frases_molde']['piso_de_compra'] : '';

	if ( '' === $u || '' === $prateleira || '' === $molde ) {
		/* SEM LINK NAO HA ATRIBUICAO A DECLARAR, e a chave existe assim mesmo:
		   chave que falta e lida como `undefined`, e `undefined` nao tem causa. */
		return array( 'url_busca' => '', 'sub_id_2' => '', 'frase' => '' );
	}

	return array(
		'url_busca' => $u,
		/* A SUPERFICIE DO LINK QUE ESTA TELA SERVE (18/12/2026, secao 7). Ate hoje
		   esta pagina servia o MESMO encurtamento que a home e que a pagina de
		   produto, com a casa da ferramenta vazia no `utm_content` do 301 — medido,
		   nao suposto. Ver `regras/superficies.py`. */
		'sub_id_2'  => isset( $p['sub_id_2'] ) ? trim( (string) $p['sub_id_2'] ) : '',
		'frase'     => str_replace( '{prateleira}', $prateleira, $molde ),
	);
}
}

if ( ! function_exists( 'rodametria_f3_pagina_html' ) ) {
function rodametria_f3_pagina_html() {
	$d = rodametria_casca_banco( RODAMETRIA_ID_DADOS_F3 );

	if ( ! $d || empty( $d['campos'] ) || empty( $d['resposta_exemplo'] ) ) {
		/* Pagina DEGRADADA e honesta. Nunca molde cru, nunca numero inventado. */
		return '<div class="rdm-faixa rdm-pagina">'
			. rodametria_casca_trilha_html()
			. '<h1>Peso máximo suportado por patinete elétrico</h1>'
			. '<p class="rdm-promessa">A calculadora está fora do ar neste momento: o banco '
			. 'de dados que alimenta as contas não chegou ao site nesta atualização. Nenhum '
			. 'número desta página é estimado, então ela prefere não responder a responder '
			. 'errado.</p>'
			. '</div>';
	}

	$html  = '<div class="rdm-faixa rdm-pagina">';
	$html .= rodametria_casca_trilha_html();
	$html .= '<h1>Peso máximo suportado por patinete elétrico</h1>';
	$html .= '<p class="rdm-promessa">Diga o seu peso e o que você leva: sai a carga '
		. 'máxima que a ficha precisa declarar, com a folga que a gente exige e o '
		. 'motivo dela.</p>';

	$html .= rodametria_f3_formulario_html( $d );
	$html .= rodametria_f3_noscript_html( $d );
	$html .= rodametria_f3_resultado_html( $d );

	/* O BLOCO DE COMPRA VEM IMEDIATAMENTE ABAIXO DO RESULTADO (32.1, item 5), e
	   hoje ele esta VAZIO. A frase que entra no lugar sai da referencia e nomeia
	   a causa medida — a 32.1 proibe bloco de compra vazio SEM causa, nunca
	   bloco de compra honesto sobre a falta. */
	$causa = '';
	foreach ( (array) $d['resposta_exemplo']['frases_vazio'] as $f ) {
		$causa = $f;
		break;
	}
	/* DOIS TEXTOS DIFERENTES, E ISSO E REGRA DESDE 06/11/2026: o de ESCOPO diz
	   o que entra neste bloco, e o da CAUSA diz por que ele esta vazio hoje. A
	   casca passou a nao imprimir o escopo quando os dois sao iguais — porque a
	   home foi ao ar hoje de manha com o paragrafo DUPLICADO —, e aqui eles
	   nascem distintos. O de escopo NAO carrega numero: contagem fica na
	   prestacao de contas, que a conta do banco. */
	$html .= rodametria_casca_bloco_de_compra(
		'À venda agora, e o que cada um aguenta',
		(array) $d['compra']['vitrine'],
		'Entram aqui os veículos que declaram a carga máxima na ficha e têm link de '
			. 'loja aberto. Quem declara a carga e não tem link aparece logo abaixo, '
			. 'nomeado.',
		$causa,
		/* O PISO DA 25.2 (25/11/2026, item 2 do despacho da ronda de hoje). A
		   `$causa` acima acaba de dizer que os veiculos que aguentam o peso nao
		   tem oferta aberta — e e exatamente ali que a pessoa ficava sem saida
		   de compra, com o piso de `patinete eletrico adulto` publicado no banco
		   desde 16/11. Esta ferramenta tem UMA prateleira e nao troca de assunto
		   quando a pessoa troca o peso, entao o piso dela nao precisa do
		   navegador: o HTML servido ja o traz resolvido. */
		rodametria_f3_piso_da_busca( $d ) );

	$html .= '<h2>O que o nosso banco tem para o seu peso</h2>';
	$html .= rodametria_f3_grupos_html( $d );

	/* O CONVITE PARA A F2 (3.4 e 32.2), E A CHAMADA E GUARDADA.
	   `rodametria_f2_url()` mora em OUTRO snippet, e pela cicatriz da 20.4 um
	   snippet pode estar gravado e NAO ATIVADO — e ai a chamada direta seria
	   erro fatal, ou seja TELA BRANCA nesta pagina por causa da irma. O snippet
	   `rodametria-produto` ja guardava esta mesma funcao desde 29/10 e a licao
	   nao havia viajado (32.5-c outra vez, dentro da mesma ilha). Sem a F2, o
	   convite simplesmente NAO NASCE: a pagina perde um link e nao cai. */
	/* O CONVITE SERVIDO NAO LEVA NUMERO NENHUM (13/11/2026), E A DECISAO E
	   DE AUTORIA. Ate hoje este href saia como `?rdm_peso=<exemplo da F3>` e a
	   F2 NUNCA LEU $_GET: o parametro nao fazia nada, e no dia em que fizesse
	   entregaria a ela um peso que e o EXEMPLO DESTA ILHA, nao o do leitor — o
	   mesmo defeito que o item 2 do despacho de 13/11 fechou do outro lado
	   (campo com `value` cravado que a pagina devolvia como "os seus 90 kg").
	   A pergunta que a passada anterior deixou escrita era "DE QUEM E aquele
	   numero", e a resposta e: numero que a ilha escreveu NAO VIAJA; numero
	   que o LEITOR declarou viaja, e quem o escreve no href e o JS do rodape,
	   no momento em que ele e declarado.
	   E A QUANTIDADE TAMBEM ESTAVA ERRADA, o que e a metade mais dura do
	   achado: o campo da F2 diz "em kg, COM MOCHILA se voce leva" — ele e o
	   peso TOTAL —, e esta pagina separa piloto e carga. Mandar so
	   `peso_piloto_kg` subestimaria o total em tudo o que a pessoa carrega, e
	   a ressalva do teto de carga da F2 (`peso_acima_do_teto`) compara esse
	   numero com o maior limite que o varejo publica: com 115 kg de piloto e
	   8 kg de mochila, o piloto sozinho passa calado e o total nao passa. O JS
	   manda `peso + carga`. */
	if ( function_exists( 'rodametria_f2_url' ) ) {
		$html .= '<p class="rdm-f3-convite">'
			. esc_html( $d['resposta_exemplo']['frase_convite_f2'] ) . ' '
			. '<a href="' . esc_url( rodametria_f2_url() ) . '"'
			. ' data-rdm-f3-convite>Ver a conta de autonomia</a>.</p>';
	}

	$html .= '<h2>Quem entrou, quem não entrou, e por quê</h2>';
	$html .= rodametria_f3_contas_html( $d );

	$html .= '<h2>Já calculado para outros pesos</h2>';
	$html .= rodametria_f3_tabela_html( $d );

	$html .= '<h2>O resto da conta</h2>';
	$html .= rodametria_f3_dobras_html( $d );

	/* A MALHA DE SINONIMO DA 30.4 (24/11/2026), igual a da F2 e pela mesma
	   medicao: esta pagina tambem servia ZERO link de miolo para as filhas. A
	   decisao de malha inteira esta em `de_onde_sai_a_ancora_de_sinonimo`, em
	   dados/paginas-de-produto.json. */
	if ( function_exists( 'rodametria_casca_malha_de_sinonimo' ) ) {
		$html .= rodametria_casca_malha_de_sinonimo();
	}

	$html .= '</div>';

	return $html;
}
}

add_shortcode( 'rodametria_f3', 'rodametria_f3_pagina_html' );

/* A DATA QUE ESTA PAGINA PUBLICA, pendurada no filtro da casca. Sai de
   `gerado_em` do banco da F3 — o MESMO campo que a dobra "Como sabemos" ja
   usa. Um fato, uma fonte (20.7). */
/* A GUARDA DO PRIMEIRO-VENCE SAIU EM 23/11/2026: cada snippet CONTRIBUI a data
   da sua parte e a casca escolhe a MAIS RECENTE, porque e essa a pergunta que o
   `dateModified` faz. Esta pagina sai de um banco so, entao hoje a resposta e a
   mesma — o que muda e o dia em que ela passar a servir dado de dois lugares:
   antes, o segundo se calaria. */
add_filter( 'rodametria_data_da_pagina', function ( $data, $slug ) {
	if ( RODAMETRIA_F3_SLUG !== $slug ) {
		return $data;
	}
	$d = rodametria_casca_banco( RODAMETRIA_ID_DADOS_F3 );

	return rodametria_casca_data_mais_recente( $data,
		( $d && ! empty( $d['gerado_em'] ) ) ? (string) $d['gerado_em'] : '' );
}, 10, 2 );

/* ---------------------------------------------------------------------------
 * JSON-LD — FAQPage montado CAMPO POR CAMPO do mesmo banco que a pagina serve,
 * para a camada que a IA le e a que a pessoa le nao poderem divergir. Nao
 * repete o BreadcrumbList, que e da casca.
 * ------------------------------------------------------------------------- */
add_action( 'wp_head', function () {
	if ( ! rodametria_f3_na_pagina() ) {
		return;
	}
	$d = rodametria_casca_banco( RODAMETRIA_ID_DADOS_F3 );
	if ( ! $d || empty( $d['resposta_exemplo'] ) ) {
		return;
	}
	$r = $d['resposta_exemplo'];

	$perguntas = array(
		array(
			'De quanta carga máxima eu preciso?',
			$r['frase_precisa'] . ' ' . rodametria_f3_frase_do_minimo( $r ),
		),
	);

	/* A pergunta da tabela sai da propria tabela, com a VIRADA nomeada: e a
	   linha que mostra a tese desta ferramenta. */
	$virada = null;
	$anterior = null;
	foreach ( (array) $d['tabela']['linhas'] as $l ) {
		if ( null !== $anterior
			&& (int) $anterior['quantos_do_banco_aguentariam'] > 0
			&& 0 === (int) $l['quantos_do_banco_aguentariam'] ) {
			$virada = array( $anterior, $l );
			break;
		}
		$anterior = $l;
	}
	if ( $virada ) {
		$resposta = 'Na faixa que vimos no varejo brasileiro, a carga máxima declarada mais '
			. 'comum é de ' . rodametria_f3_numero( $d['compra']['teto_do_banco_kg'] )
			. ' kg. Com a nossa folga, isso acolhe até '
			. rodametria_f3_numero( $virada[0]['peso_total_kg'] )
			. ' kg de pessoa mais carga; a partir de '
			. rodametria_f3_numero( $virada[1]['peso_total_kg'] )
			. ' kg nenhum dos modelos com carga declarada no nosso banco serve.';

		/* O TETO DA LOJA DENTRO DA RESPOSTA QUE AS IAs CITAM (24/12/2026, secao 5 e
		   14.9: visibilidade em IA e regra de primeira classe).
		   A frase acima e a do nosso banco de FICHAS e para nos 120 kg. A Visao
		   Geral de IA desta mesma consulta, medida na SERP em 23/12, responde com
		   `150 kg` — e o numero esta no NOSSO banco de anuncios desde sempre. Esta
		   oracao o traz para dentro da resposta, COM o leitor dito: o `FAQPage` e a
		   metade que o Google e as ferramentas de IA leem sem abrir formulario
		   nenhum, e era a metade calada sobre o teto que o mercado anuncia.
		   O numero NAO e digitado: sai do mesmo bloco contado que a tela le, e a
		   oracao so nasce quando o teto da loja e MAIOR que o das nossas fichas —
		   igual, ela nao acrescentaria fato e so faria barulho. */
		$lj = isset( $d['compra']['carga_na_palavra_da_loja'] )
			? (array) $d['compra']['carga_na_palavra_da_loja'] : array();
		if ( ! empty( $lj['tem'] )
			&& (float) $lj['maximo_kg'] > (float) $d['compra']['teto_do_banco_kg'] ) {
			/* A ORDEM DOS DOIS NUMEROS DESTA ORACAO E REGRA, NAO ESTILO — e ela
			   custou duas reprovacoes do proprio portao desta ilha, medidas no ar
			   na revisao 244 e simuladas na segunda.
			   A regua `contagens_de_colheita` ancora no PARTICIPIO e leva o
			   PRIMEIRO numero que o antecede, e exige que a pagina inteira
			   declare UMA colheita so (tela + JSON-LD juntos).
			   1a redacao: `chegam a 150 kg, colhidos em 24/12` — leu `150 ...
			   colhidos` e a pagina passou a dizer 52 e 150. REPROVADA no ar.
			   2a: `8 dos 52 anuncios ... colhidos` — leu `8`, porque o 8 vem
			   antes do 52. Teria reprovado igual, com outro par.
			   3a, a que esta aqui: `dos 52 anuncios ... colhidos em <data>, 8
			   escrevem` — o numero antes do participio e o MESMO 52 que a tela
			   declara, e a pagina volta a responder uma coisa so.
			   Quem reescrever esta frase confere isto ANTES de empurrar, com
			   `contagens_de_colheita` da propria bancada: a frase, sozinha, esta
			   certa nas tres redacoes, e e a PAGINA que reprova. */
			$resposta .= ' Na loja onde a gente colhe os preços, dos '
				. rodametria_f3_numero( (int) $lj['de_quantos'] )
				. ' anúncios desta prateleira colhidos em '
				. rodametria_f3_data( isset( $lj['colhido_em'] ) ? $lj['colhido_em'] : '' )
				. ', ' . rodametria_f3_numero( (int) $lj['quantos'] )
				. ' escrevem a carga máxima no próprio título e chegam a '
				. rodametria_f3_numero( (int) $lj['maximo_kg'] )
				. ' kg. Quem escreve esse número é o vendedor, não a ficha do '
				. 'fabricante: confira na ficha do anúncio antes de comprar.';
		}

		$perguntas[] = array(
			'Quantos quilos o patinete elétrico aguenta?',
			$resposta,
		);
	}

	/* A RESPOSTA DO JSON-LD LE A LISTA AUTOCONTIDA, E NAO A DA TELA (09/11/2026).
	   Medido no ar as 13h4xZ de 09/11/2026 nesta URL: esta resposta servia, letra
	   por letra, a frase da TELA — que termina em *"Os nomes estao logo abaixo,
	   com a carga de cada um"*. No JSON-LD **nao existe "abaixo"**: o bloco nao
	   tem vizinho, nao tem ordem e nao carrega os tres nomes. A camada que a
	   visao geral de IA ingere lia uma promessa que ela nao podia cumprir,
	   enquanto a camada visivel a cumpria duas telas depois — a 32.4-c literal,
	   com o sinal invertido (la a tela estava certa e o JSON-LD errado; aqui as
	   duas estao certas, cada uma com a frase que a sua camada pode cumprir).
	   `frases_vazio_autocontidas` vem do MESMO corpo e da MESMA lista ordenada:
	   so a seta final e trocada pelo conteudo apontado. Campo ausente (banco
	   velho, de antes de hoje) faz a pergunta NAO SAIR — nunca sair apontando
	   para um lugar que nao existe. */
	foreach ( (array) ( isset( $r['frases_vazio_autocontidas'] )
			? $r['frases_vazio_autocontidas'] : array() ) as $f ) {
		$perguntas[] = array( 'Quais modelos vocês indicam para o meu peso?', $f );
		break;
	}

	$itens = array();
	foreach ( $perguntas as $p ) {
		$itens[] = array(
			'@type'          => 'Question',
			'name'           => $p[0],
			'acceptedAnswer' => array( '@type' => 'Answer', 'text' => $p[1] ),
		);
	}

	echo "\n" . '<script type="application/ld+json">'
		. wp_json_encode( array(
			'@context'   => 'https://schema.org',
			'@type'      => 'FAQPage',
			'mainEntity' => $itens,
		), JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES )
		. '</script>' . "\n";
}, 20 );

/* ---------------------------------------------------------------------------
 * JSON-LD — `WebApplication` (seção 5.3 do ARQUIPELAGO.md), 08/12/2026
 *
 * A causa e a medição estão no comentário gêmeo de `rodametria-f1.php` e não se
 * repetem aqui (20.7): a 5.3 pede `WebApplication` NA FERRAMENTA, as três ilhas
 * irmãs servem e esta servia ZERO nas três — medido no ar às 10h2xZ de
 * 08/12/2026 nas 12 URLs do `wp-sitemap.xml`.
 *
 * OS TRÊS GRUPOS SAEM DE `grupos_em_ordem` E O NOME DE CADA UM DE `frases_molde`
 * — os MESMOS títulos que a página imprime acima de cada lista. A margem sai de
 * `margem_pct`, e ela vai dita como CRITÉRIO DESTA ILHA e não como norma, que é
 * exatamente o que a frase `margem` do molde declara na tela: a folga de 10% é
 * decisão da casa, e a 10 proíbe vesti-la de regra alheia na camada que a IA
 * ingere tanto quanto na que a pessoa lê.
 * ------------------------------------------------------------------------- */

add_action( 'wp_head', function () {
	if ( ! rodametria_f3_na_pagina() ) {
		return;
	}
	$d = rodametria_casca_banco( RODAMETRIA_ID_DADOS_F3 );
	if ( ! $d || ! function_exists( 'rodametria_casca_lista' ) ) {
		return;
	}

	$grupos = array();
	foreach ( (array) $d['grupos_em_ordem'] as $g ) {
		$chave = 'titulo_' . (string) $g;
		if ( ! empty( $d['frases_molde'][ $chave ] ) ) {
			$grupos[] = (string) $d['frases_molde'][ $chave ];
		}
	}
	$pct = isset( $d['margem_pct'] ) ? (int) $d['margem_pct'] : 0;
	if ( ! $grupos || $pct <= 0 ) {
		return;
	}

	/* A CLAUSULA DO ARREDONDAMENTO ENTRA AQUI TAMBEM, E A CADEIA E LITERAL
	   (28/12/2026, item 2 da ronda). A dona dela e
	   `CLAUSULA_DO_ARREDONDAMENTO`, em `regras/f3.py`; este e o SEGUNDO lugar
	   onde ela vive, porque a 32.4-c manda a procedencia alcancar o JSON-LD, que
	   e a camada que a IA ingere — e uma IA que leia so o `description` tem de
	   poder refazer o numero igual ao leitor humano. `teste-titulo-da-f3.php`
	   cobra a cadeia nos DOIS arquivos e reprova se um deles mudar sozinho. */
	$desc = sprintf(
		'Soma o peso de quem pilota com o peso da carga e compara o total com a carga máxima que '
			. 'o fabricante declara, somando uma folga de %d%% — critério desta casa, não de '
			. 'norma. O resultado '
			. 'sobe para o quilo inteiro seguinte, porque para baixo o número sairia menor do que a folga pede'
			. '. Devolve a carga máxima mínima a procurar e separa os modelos do banco em %d '
			. 'grupos (%s), com o motivo de cada um que fica de fora.',
		$pct,
		count( $grupos ),
		rodametria_casca_lista( $grupos )
	);

	/* O `featureList` SAO OS ROTULOS QUE O FORMULARIO SERVE, da mesma lista que
	   ele le (`rodametria_f3_rotulos()`). */
	$rot      = rodametria_f3_rotulos();
	$entradas = array_values( $rot );

	$app = array(
		'@context'            => 'https://schema.org',
		'@type'               => 'WebApplication',
		'@id'                 => rodametria_f3_url() . '#ferramenta',
		'name'                => rodametria_casca_titulo_do_slug( RODAMETRIA_F3_SLUG ),
		'url'                 => rodametria_f3_url(),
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

	echo "\n" . '<script type="application/ld+json" id="rodametria-f3-ferramenta">'
		. wp_json_encode( $app, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES )
		. '</script>' . "\n";
}, 20 );

/* ---------------------------------------------------------------------------
 * A RECOMPUTACAO NO NAVEGADOR.
 *
 * A DECISAO ESTA ESCRITA DUAS VEZES DE PROPOSITO (secao 8): aqui e em
 * `regras/f3.py`. O que NAO esta escrito duas vezes e a FRASE — todo molde vem
 * do banco, e o portao `teste-f3.py` proibe prosa literal dentro deste bloco.
 * Duas metades escrevendo a propria frase dizem duas coisas para a mesma
 * entrada, e nenhum portao ve.
 * ------------------------------------------------------------------------- */
add_action( 'wp_footer', function () {
	if ( ! rodametria_f3_na_pagina() ) {
		return;
	}
	$d = rodametria_casca_banco( RODAMETRIA_ID_DADOS_F3 );
	if ( ! $d || empty( $d['frases_molde'] ) ) {
		return;
	}

	$pacote = array(
		'moldes'   => $d['frases_molde'],
		'margem'   => $d['margem_pct'],
		'ordem'    => $d['grupos_em_ordem'],
		'servem'   => $d['compra']['serviriam_sem_oferta'],
		/* A VITRINE DE VERDADE (carga declarada E oferta aberta). Hoje e vazia, e
		   ela viaja porque e dela que o navegador reclassifica os grupos: sem
		   ela, o dia em que um registro ganhasse link seria o dia em que a
		   recomputacao o deixaria CAIR DA TELA. 32.5-d fechada, nao
		   pre-registrada. */
		'vitrine'  => isset( $d['compra']['com_oferta'] ) ? $d['compra']['com_oferta'] : array(),
		'declaram' => $d['compra']['quantos_declaram_carga'],
		'teto'     => $d['compra']['teto_do_banco_kg'],
	);
	?>
<?php rodametria_casca_abrir_roteiro(); ?>
(function(){
  var D = <?php echo wp_json_encode( $pacote, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES ); ?>;
  var form = document.querySelector('[data-rdm-f3-form]');
  if (!form) { return; }
  var campoPeso = form.querySelector('[data-rdm-f3-peso]');
  var campoCarga = form.querySelector('[data-rdm-f3-carga]');
  var caixa = document.querySelector('[data-rdm-f3-caixa]');
  var grupos = document.querySelector('[data-rdm-f3-grupos]');

  function num(x){
    return String(Math.round(x)).replace(/\B(?=(\d{3})+(?!\d))/g, '.');
  }

  /* O CONVITE PARA A F2 LEVA O NUMERO DO LEITOR, E SO O DELE (13/11/2026).
     O servidor serve o href SEM parametro (a razao esta escrita no PHP, junto
     ao link); quem o acrescenta e esta funcao, no momento em que o leitor
     declara o peso. Campo vazio ou invalido DEVOLVE o href cru em vez de
     deixar o ultimo numero pendurado: link que leva um numero que nao esta
     mais na tela e a mesma mentira, com um passo a mais. E o que viaja e o
     TOTAL (`peso + carga`), porque o campo da F2 e o peso com mochila. */
  var convite = document.querySelector('[data-rdm-f3-convite]');
  var conviteCru = convite ? convite.getAttribute('href') : null;

  function sincronizarConvite(){
    if (!convite || conviteCru === null) { return; }
    var peso = parseFloat(campoPeso.value);
    var carga = parseFloat(campoCarga.value);
    if (!(peso > 0)) { convite.setAttribute('href', conviteCru); return; }
    if (!(carga >= 0)) { carga = 0; }
    var total = Math.round(peso + carga);
    convite.setAttribute('href', conviteCru
      + (conviteCru.indexOf('?') === -1 ? '?' : '&')
      + 'rdm_peso=' + encodeURIComponent(String(total)));
  }
  function preencher(molde, vals){
    return molde.replace(/\{(\w+)\}/g, function(_, k){
      return (k in vals) ? vals[k] : '';
    });
  }
  /* O ARREDONDAMENTO ANDA PARA CIMA, igual a referencia. Para baixo publicaria
     um numero MENOR do que a folga pede, e o erro caro aqui e o permissivo. */
  function exatoDe(total){
    return total * (100 + D.margem) / 100;
  }
  function minimo(total){
    return Math.ceil(exatoDe(total) - 1e-9);
  }
  /* O VALOR EXATO NA TELA — 28/12/2026, item 2 da ronda daquele dia.
     Ele nao passa por `num()`, e a razao e a propria tese do conserto: `num()`
     ARREDONDA, e arredondar o exato devolveria 255 onde a conta da 255,2 —
     exatamente o numero errado que o leitor obtinha. Espelha `_n_exato()` de
     `regras/f3.py`: ate duas casas, com o zero da direita cortado. */
  function numExato(x){
    var s = x.toFixed(2);
    if (s.indexOf('.') !== -1) { s = s.replace(/0+$/, '').replace(/\.$/, ''); }
    var partes = s.split('.');
    partes[0] = partes[0].replace(/\B(?=(\d{3})+(?!\d))/g, '.');
    return partes.join(',');
  }
  function grupoDe(cargaMax, total){
    if (cargaMax >= minimo(total)) { return 'folga'; }
    if (total <= cargaMax) { return 'no_limite'; }
    return 'nao_aguenta';
  }

  function responder(){
    var peso = parseFloat(campoPeso.value);
    var carga = parseFloat(campoCarga.value);
    if (!(peso > 0)) { return; }
    if (!(carga >= 0)) { carga = 0; }
    var total = peso + carga;
    var min = minimo(total);

    if (caixa) {
      var alvo = caixa.querySelector('.rdm-molde-caixa-numero .rdm-num');
      if (alvo) { alvo.textContent = num(min); }
      var frases = caixa.querySelectorAll('.rdm-molde-caixa-frase');
      if (frases.length >= 1) {
        frases[0].textContent = carga > 0
          ? preencher(D.moldes.precisa, {total: num(total), minimo: num(min)})
          : preencher(D.moldes.precisa_sem_carga, {piloto: num(peso), minimo: num(min)});
      }
      if (frases.length >= 2) {
        /* QUAL DOS DOIS MOLDES: a pergunta e feita AO NUMERO, igual a
           `responder()` de `regras/f3.py`. Sem arredondamento, dizer "a conta
           da 220 kg e a gente sobe" afirmaria um passo que nao aconteceu. */
        var exato = exatoDe(total);
        var molde = (min !== exato) ? D.moldes.minimo_explicado
                                    : D.moldes.minimo_explicado_exato;
        frases[1].textContent = preencher(molde,
          {minimo: num(min), total: num(total), exato: numExato(exato),
           pct: num(D.margem)});
      }
    }
    /* O atributo dedicado, que e o que as duas irmas usam.  dentro
       da barra tambem casaria hoje, e casaria por acidente: ele e a classe de
       TODO numero desta ilha, e no dia em que a barra ganhar um segundo numero
       o seletor pegaria o primeiro que aparecesse. */
    var barra = document.querySelector('[data-rdm-barra-numero]');
    if (barra) { barra.textContent = num(min); }

    if (!grupos) { return; }
    /* DOIS conjuntos, e eles nao se misturam: `baldes` e a VITRINE (tem link) e
       `sem` e quem aguenta e nao tem link. O servidor serve os dois separados e
       o navegador tem de servir os dois separados tambem. */
    var baldes = {folga: [], no_limite: [], nao_aguenta: []};
    var sem = {folga: [], no_limite: [], nao_aguenta: []};
    var i;
    for (i = 0; i < D.vitrine.length; i++) {
      var v = D.vitrine[i];
      baldes[grupoDe(v.carga_max_kg, total)].push(v);
    }
    for (i = 0; i < D.servem.length; i++) {
      var s = D.servem[i];
      sem[grupoDe(s.carga_max_kg, total)].push(s);
    }
    var html = '';
    var titulos = {folga: D.moldes.titulo_folga, no_limite: D.moldes.titulo_no_limite,
                   nao_aguenta: D.moldes.titulo_nao_aguenta};
    for (i = 0; i < D.ordem.length; i++) {
      var g = D.ordem[i];
      var lista = baldes[g];
      if (!lista || !lista.length) { continue; }
      html += '<h3 class="rdm-f3-grupo-titulo">' + titulos[g] + '</h3><ul class="rdm-f3-lista">';
      for (var j = 0; j < lista.length; j++) {
        var it = lista[j];
        var frase;
        if (g === 'folga') {
          frase = preencher(D.moldes.linha_folga, {nome: it.nome,
            carga: num(it.carga_max_kg), sobra: num(it.carga_max_kg - min)});
        } else if (g === 'no_limite') {
          frase = preencher(D.moldes.linha_no_limite, {nome: it.nome,
            carga: num(it.carga_max_kg), total: num(total), pct: num(D.margem)});
        } else {
          frase = preencher(D.moldes.linha_nao_aguenta, {nome: it.nome,
            carga: num(it.carga_max_kg), faltam: num(total - it.carga_max_kg)});
        }
        html += '<li>' + frase + '</li>';
      }
      html += '</ul>';
      if (g === 'no_limite') {
        html += '<p class="rdm-f3-ressalva">' + D.moldes.ressalva_no_limite + '</p>';
      }
    }
    /* A VITRINE E VAZIA HOJE, e a frase de vazio e escolhida pela MESMA causa
       que a referencia usa: se algum do banco aguentaria e nao ha link, a
       frase e a da falta de oferta; se nenhum aguenta, e a da carga. */
    /* A FRASE DE LISTA VAZIA ESCOLHE PELA MESMA CAUSA QUE A REFERENCIA USA, e as
       duas causas sao de eixos diferentes: `baldes.folga` vazio diz que a
       VITRINE nao tem o que mostrar, e `sem.folga` diz se o que falta e o LINK
       ou a CARGA. Molde unico aqui mentiu na primeira versao da ferramenta. */
    /* A CAUSA E REESCRITA NO BLOCO DE COMPRA, que e onde ela mora — nunca aqui.
       Ate 06/11/2026 ela era escrita nos dois lugares e a pagina servia o
       paragrafo DUAS VEZES. */
    var pVazio = document.querySelector('.rdm-molde-compra-vazio');
    if (pVazio) {
      if (!baldes.folga.length && sem.folga.length) {
        /* O CORPO MAIS A REMISSAO, nesta ordem — e a remissao e um molde
           PROPRIO desde 09/11/2026, porque so a TELA pode servi-la: ela
           aponta para a lista de nomes que este mesmo bloco escreve logo
           abaixo. O JSON-LD recebe os nomes em vez da seta. */
        pVazio.textContent = preencher(D.moldes.vazio_por_falta_de_oferta,
          {quantos_servem: num(sem.folga.length), quantos: num(D.declaram),
           total: num(total)}) + ' ' + D.moldes.vazio_remissao_aos_nomes;
      } else if (!baldes.folga.length) {
        pVazio.textContent = preencher(D.moldes.vazio_por_carga,
          {quantos: num(D.declaram), total: num(total), teto: num(D.teto)});
      }
    }
    /* E OS NOMES DE QUEM AGUENTA E NAO TEM LINK, nomeados e nunca sumidos
       (secao 7) — independentes da vitrine estar cheia ou vazia. */
    if (sem.folga.length) {
      html += '<h3 class="rdm-f3-grupo-titulo">' + D.moldes.titulo_aguentam_sem_link + '</h3>';
      html += '<ul class="rdm-f3-lista">';
      for (i = 0; i < sem.folga.length; i++) {
        html += '<li>' + sem.folga[i].nome + '</li>';
      }
      html += '</ul>';
    }
    grupos.innerHTML = html;
  }

  /* UM SO LUGAR AMARRA OS DOIS GESTOS: a caixa responde e o convite se
     sincroniza na MESMA mexida. Pendurar `responder` direto no listener
     deixava o href envelhecer sozinho, que e como a divergencia nasce. */
  function aoMexer(){ responder(); sincronizarConvite(); }

  form.addEventListener('submit', function(e){ e.preventDefault(); aoMexer(); });
  campoPeso.addEventListener('change', aoMexer);
  campoCarga.addEventListener('change', aoMexer);
})();
<?php rodametria_casca_fechar_roteiro( 'rodametria-f3-js' ); ?>
	<?php
}, 30 );

/* A PAGINA NASCE NA INSTALACAO, pelo filtro da casca. A casca reinstala quando
   a ASSINATURA do mapa muda — e foi ela que fez as quatro paginas do bloco 5d
   nascerem sem ninguem acionar nada. */
add_filter( 'rodametria_instalar', function ( $relato ) {
	$p = rodametria_casca_garantir_pagina(
		RODAMETRIA_F3_SLUG,
		'Peso máximo suportado por patinete elétrico',
		'[rodametria_f3]' );

	if ( empty( $p['id'] ) ) {
		$relato[] = 'f3: ERRO — ' . ( isset( $p['erro'] ) ? $p['erro'] : 'sem id' );

		return $relato;
	}
	$relato[] = 'f3: #' . $p['id'] . ' (' . $p['slug'] . ')'
		. ( empty( $p['slug_ok'] ) ? ' — ATENCAO: slug divergente' : '' );

	return $relato;
} );
