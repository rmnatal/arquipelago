<?php
/**
 * RODAMETRIA — F1: "ESSE ELETRICO PRECISA DE CNH?"
 *
 * A ferramenta que a ilha existe para ter, e a razao do nicho: o bloco 1 mediu
 * SETE consultas independentes do eixo da CNH e nao achou UMA ferramenta que
 * receba potencia e velocidade e devolva categoria. *"Todos falam, ninguem
 * calcula."*
 *
 * ELA FICOU NOVE DIAS SEM PODER IR AO AR, e o motivo esta escrito no comentario
 * da home desta casca: o limiar legal estava `pendente` porque o texto oficial
 * da Resolucao Contran 996/2023 nao abre pelo canal de leitura desta nuvem. Em
 * 05/11/2026, ~23h3x de Brasilia, o Raphael abriu o PDF oficial do Ministerio
 * dos Transportes no Chrome dele e preencheu a secao 5 de
 * `dados/fonte-oficial-f1.md`. A constante destravou editando UM objeto JSON, e
 * nenhuma linha de logica mudou — era essa a aposta da secao 1.3 da
 * especificacao, e ela pagou.
 *
 * ESTE ARQUIVO NAO DIGITA UM NUMERO E NAO ESCREVE UMA FRASE DE RESPOSTA. Tudo
 * vem da option que o Sync grava de `dados/f1-respostas.json`, que e escrito por
 * `ferramentas/gerar-f1.py` a partir de `regras/f1.py` e de
 * `dados/constantes.json`.
 *
 * O QUE ESTA FERRAMENTA NAO RESPONDE, E ELA DIZ ISSO NA PRIMEIRA TELA: a
 * exigencia de HABILITACAO. A 996/2023 nao tem artigo nenhum sobre CNH — decide
 * a CATEGORIA e decide PLACA, REGISTRO, LICENCIAMENTO (arts. 12 e 13) e
 * CAPACETE (art. 19 V). Habilitacao vem do CTB, que esta ilha ainda nao leu em
 * fonte oficial. A constante `exigencia-de-habilitacao-por-categoria-ctb` nasceu
 * `pendente` para esse silencio ter NOME, e o portao da ferramenta cobra isso em
 * DOIS regimes, separados em 25/11/2026 — ate aquela data esta frase dizia que as
 * duas eram proibidas "enquanto ela for pendente", e era essa condicao que
 * desligava a trava sozinha no dia da destravada: "dispensa CNH" e "dispensa
 * habilitacao" sao proibidas SEMPRE (afirmacao permissiva e categorica, e o CTB
 * nao exime por veiculo), e "exige/precisa de habilitacao" e proibida so enquanto
 * a constante for `pendente` — no dia em que ela for `publicavel` o portao troca
 * de cobranca e passa a exigir PROCEDENCIA da constante, em vez de parar de
 * olhar. O regime inteiro esta em `proibicao_explicita`, na propria constante.
 * O `VOZ.md` traz as duas nos exemplos aprovados,
 * escritos em 27/10 — antes de alguem ter lido a resolucao — e o mesmo `VOZ.md`
 * proibe nominalmente *"qualquer frase que afirme o que a resolucao nao diz"*.
 * Onde os dois lados dele divergem, manda a proibicao.
 *
 * E ELA E A HOME, nao uma pagina nova: a casca promete isso desde 29/10 com
 * todas as letras — *"no dia em que a resolucao for lida, a F1 toma a primeira
 * tela da home e os cartoes descem, e NENHUMA URL muda, que e o que a 32.3
 * protege"*. Entao este snippet nao cria pagina: ele se pendura em DOIS filtros
 * novos da casca (`rodametria_home_ferramenta` e `rodametria_home_cartoes`),
 * pela 32.6-b — a casca nao cresce quando a ilha cresce, e a ferramenta nao
 * edita a casca para aparecer.
 *
 * E O JS ESTA NO RODAPE, NUNCA DENTRO DO SHORTCODE. O WordPress roda os filtros
 * do the_content sobre o retorno do shortcode e troca && por &#038;&#038;,
 * matando o script — o defeito que derrubou cinco calculadoras da Aquametria em
 * 08/09/2026.
 */

if ( ! defined( 'RODAMETRIA_F1_VERSAO' ) ) {
	/* 1.3.1 -> 1.3.2 EM 06/11/2026 as 20h4xZ, E ESTA SUBIDA NAO TROCA UM BYTE DE
	   CODIGO: ela existe para EXISTIR UMA REVISAO NOVA.
	   A revisao 64 gravou este snippet e NAO o ativou (a cicatriz da 20.4), e a
	   home ficou sem a F1. A 20.4 promete que "a passada seguinte o reaplica mesmo
	   sem forcar", porque na falha de ativacao o Sync retorna antes de gravar o sha
	   do item. MEDIDO HOJE: a promessa NAO se cumpre. O cron rodou as 20:39:46 e
	   NAO escreveu linha nenhuma, porque a linha 472 do Sync devolve `nada novo`
	   ANTES de olhar item nenhum quando a revisao do manifest e igual a guardada —
	   e a linha 515 grava a revisao como feita mesmo com item que falhou. Entao o
	   item que falhou NUNCA e retentado: as duas saidas sao `forcar=1` (que exige o
	   token, e a Fundacao nao o tem nesta ilha) ou uma REVISAO NOVA.
	   Esta e a revisao nova. Com o snippet INATIVO, ele nao esta carregado na
	   requisicao, que e a condicao que faz `activate_snippet` passar.

	   1.4.0 -> 1.4.1 EM 09/11/2026 as 13h5xZ, PELA MESMA CICATRIZ E PELA SEGUNDA
	   VEZ EM TRES DIAS, E AGORA ELA TEM FORMA PREVISIVEL: a revisao 69 trouxe
	   codigo NOVO neste snippet e o log disse `gravado (#10) mas NAO ativado: o
	   codigo nao passou na validacao`. A home degradou para a versao HUB — o
	   cartao da F1 virou "ainda nao esta no ar" e a tabela, a prestacao de contas
	   e o "quem entrou, quem nao entrou" sairam da pagina. A casca degradou
	   CERTO, e e por isso que ninguem viu erro: o que se perdeu foi conteudo, nao
	   um 500.
	   O PADRAO, medido nas duas ocorrencias: o snippet que estava ATIVO E
	   CARREGADO na requisicao do cron falha ao reativar; a passada seguinte,
	   com ele INATIVO, passa. Entao desembarque que muda o PHP de um snippet
	   desta ilha custa DUAS revisoes, e a segunda nao e opcional — e a unica
	   saida que a Fundacao tem sem o token (`forcar=1` exige o token, que nesta
	   ilha nao esta no repositorio por decisao). Quem desembarcar PHP aqui ja
	   sobe a segunda revisao sem esperar o log pedir. */
	/* 1.5.1 NAO MUDA CODIGO: ela existe para FORCAR UMA REVISAO NOVA, e e a
	   TERCEIRA ocorrencia da cicatriz da 20.4 em QUATRO DIAS (06/11, 09/11 as
	   13h48Z e 09/11 as 17h09Z). O Sync grava o snippet INATIVO de proposito e
	   ativa depois; quando ele JA ESTA ATIVO E CARREGADO na requisicao do cron,
	   a ativacao falha com `gravado (#10) mas NAO ativado: o codigo nao passou
	   na validacao`, e o Sync SEGUE e grava a revisao como feita. Sem o token
	   (`forcar=1`) nao ha retentativa possivel: a UNICA saida e subir uma
	   revisao nova, com o snippet agora INATIVO — e e por estar inativo que a
	   passada seguinte consegue ativa-lo.
	   O CUSTO MEDIDO NESTA PASSADA: a home respondeu 200 servindo a versao HUB,
	   SEM o formulario da F1 e SEM a barra fixa, e o `/casca` nao trazia
	   `rodametria-f1` nenhum — que e exatamente a ausencia que a 20.7 desenhou
	   para ser o sinal. Tres dos cinco portoes de pagina ficaram verdes. */
	/* 1.12.1 -> 1.13.0 EM 08/12/2026 as 16h3xZ: o pacote de dado desta
	   ferramenta deixa de mandar ao navegador o limite de velocidade de
	   municipio com o ato NAO LIDO. Medido no ar na home, nesta data, com
	   quebra de cache: `{"id":"campinas","nome":"Campinas","ato_lido":false,
	   "limite_kmh":20}` e o mesmo par com `"rio-de-janeiro"` e `25`. */
	/* 1.13.0 -> 1.14.0 EM 18/12/2026: o piso da 25.2 que esta ferramenta serve
	   passa a viajar com o `sub_id_2` DELA ao lado do link, e a funcao do piso o
	   devolve. Ate hoje a home servia o link BASE da pagina de produto — o MESMO
	   encurtamento em tres telas, com a casa da ferramenta vazia no
	   `utm_content` do 301 (`rodametria----`, medido no ar nesta data). A secao
	   7 manda o segundo sub-id nomear a ferramenta de origem; a causa inteira,
	   com os numeros, esta em `regras/superficies.py`. */
	define( 'RODAMETRIA_F1_VERSAO', '1.14.0' );
}

if ( ! defined( 'RODAMETRIA_ID_DADOS_F1' ) ) {
	define( 'RODAMETRIA_ID_DADOS_F1', 'f1-respostas' );
}

/* A VERSAO DESTE SNIPPET VAI AO AR, pela 20.7. A chave e o `id` do
   manifest.json, nunca o nome da constante — e a AUSENCIA dela no /casca e o
   sinal de snippet gravado e NAO ativado, que e a cicatriz da 20.4. */
add_filter( 'rodametria_versoes', function ( $v ) {
	$v['rodametria-f1'] = RODAMETRIA_F1_VERSAO;

	return $v;
} );

if ( ! function_exists( 'rodametria_f1_na_pagina' ) ) {
function rodametria_f1_na_pagina() {
	return is_front_page();
}
}

if ( ! function_exists( 'rodametria_f1_banco' ) ) {
function rodametria_f1_banco() {
	$d = rodametria_casca_banco( RODAMETRIA_ID_DADOS_F1 );
	if ( ! is_array( $d ) || empty( $d['campos'] ) || empty( $d['resposta_exemplo'] ) ) {
		return null;
	}

	/* O PORTAO DE DADO DO PROPRIO SNIPPET: sem limiar nao ha ferramenta, e a
	   ferramenta NAO aparece. Nao e defesa teorica — foi o estado real desta
	   pagina por nove dias, e o dia em que a constante voltar a `pendente` (por
	   erro de fase, por exemplo) a home tem de voltar a ser HUB sozinha, sem
	   ninguem editar PHP. Ler o status aqui e o que faz isso acontecer. */
	if ( empty( $d['limiares'] ) ) {
		return null;
	}

	return $d;
}
}

/* ---------------------------------------------------------------------------
 * O FORMULARIO (32.1, item 3) — JA PREENCHIDO, E O PIVO NO MESMO NIVEL VISUAL
 *
 * A 1.1 e literal sobre o campo 3: *"na tela ele e um par de botoes de radio no
 * mesmo nivel visual dos dois numeros, nunca um checkbox abaixo do botao de
 * calcular"*. Ele nao e caixinha opcional: sem ele NENHUMA potencia classifica.
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rodametria_f1_formulario_html' ) ) {
function rodametria_f1_formulario_html( $d ) {
	$ex = $d['campos']['exemplo'];
	$r  = $d['rotulos'];

	$opcoes = function ( $lista, $atual, $sufixo ) {
		$html = '';
		foreach ( $lista as $v ) {
			$html .= '<option value="' . esc_attr( $v ) . '"'
				. ( (float) $v === (float) $atual ? ' selected' : '' ) . '>'
				. esc_html( rodametria_f1_numero( $v ) . ' ' . $sufixo ) . '</option>';
		}

		return $html;
	};

	/* OS NOMES DOS CAMPOS CARREGAM O PREFIXO DA ILHA, E ISSO NAO E ARRUMACAO —
	   E CONSERTO DE UM 404 MEDIDO NO AR EM 06/11/2026.
	   O formulario e `method="get"` para a propria home (o mesmo desenho da F2), e
	   o primeiro campo se chamava `w`. `w` E QUERY VAR RESERVADA DO WORDPRESS (a
	   SEMANA do arquivo de data): `https://rodametria.com.br/?w=500` devolve
	   **404** — a pagina "Pagina nao encontrada" da propria ilha. Medido campo por
	   campo: `w=500` da 404, e `kmh`, `acel` e `mun` dao 200 nas mesmas passadas,
	   com a home sem query em 200. Ou seja: **quem estiver sem JavaScript e
	   apertar o botao desta ferramenta cai num 404**, porque o JS e quem faz
	   `preventDefault()`.
	   O conserto e o PREFIXO EM TODOS OS QUATRO e nao so no que colidiu: a proxima
	   colisao esta a um nome de distancia (`m`, `p`, `s`, `cat`, `name`, `title`,
	   `order`, `author`, `paged`, `feed` e mais de vinte outras sao reservadas), e
	   um espaco de nomes proprio torna a classe inteira impossivel em vez de
	   consertar o caso de hoje. O portao cobra o prefixo, nao a lista. */
	$html  = '<form class="rdm-f-formulario rdm-f1" data-rdm-f1-form'
		. ' method="get" action="' . esc_url( home_url( '/' ) ) . '">';
	$html .= '<div class="rdm-f-campos">';

	$html .= '<p class="rdm-f-campo"><label for="rdm-f1-w">' . esc_html( $r['potencia_nominal_w'] )
		. '</label><select id="rdm-f1-w" name="rdm_w" data-rdm-f1-w>'
		. $opcoes( $d['campos']['potencias_w'], $ex['potencia_nominal_w'], 'W' )
		. '</select><span class="rdm-f-dica">A da ficha, não a do título do anúncio</span></p>';

	$html .= '<p class="rdm-f-campo"><label for="rdm-f1-kmh">' . esc_html( $r['velocidade_max_kmh'] )
		. '</label><select id="rdm-f1-kmh" name="rdm_kmh" data-rdm-f1-kmh>'
		. $opcoes( $d['campos']['velocidades_kmh'], $ex['velocidade_max_kmh'], 'km/h' )
		. '</select><span class="rdm-f-dica">A de fábrica, não a que ele já fez</span></p>';

	/* O PIVO. Radio, no mesmo nivel dos dois numeros (1.1). O terceiro valor do
	   enum (`nao_declarado`) NAO entra como opcao de formulario: aqui e a PESSOA
	   que responde, e ela sabe se o veiculo dela tem acelerador. `nao_declarado`
	   e para o BANCO, onde ele significa "a ficha nao diz". */
	$html .= '<fieldset class="rdm-f-campo rdm-f-campo-pivo">'
		. '<legend>' . esc_html( $r['acelerador'] ) . '</legend>';
	foreach ( array( 'manual', 'so_pedal_assistido' ) as $opt ) {
		$id = 'rdm-f1-acel-' . str_replace( '_', '-', $opt );
		$html .= '<label class="rdm-f-radio" for="' . esc_attr( $id ) . '">'
			. '<input type="radio" id="' . esc_attr( $id ) . '" name="rdm_acel" value="' . esc_attr( $opt ) . '"'
			. ( $opt === $ex['acelerador'] ? ' checked' : '' ) . ' data-rdm-f1-acel>'
			. '<span>' . esc_html( $r[ 'acelerador_' . $opt ] ) . '</span></label>';
	}
	$html .= '<span class="rdm-f-dica">É o que mais muda a resposta</span></fieldset>';

	$html .= '<p class="rdm-f-campo"><label for="rdm-f1-mun">' . esc_html( $r['municipio'] )
		. '</label><input id="rdm-f1-mun" name="rdm_mun" type="text" autocomplete="address-level2"'
		. ' value="' . esc_attr( (string) $ex['municipio'] ) . '" data-rdm-f1-mun>'
		. '<span class="rdm-f-dica">A categoria é nacional; o limite da rua é local</span></p>';

	$html .= '</div>';
	$html .= '<p class="rdm-f-acao"><button class="rdm-f-botao" type="submit">Ver a categoria</button></p>';
	$html .= '</form>';

	return $html;
}
}

/** Numero em portugues, para rotulo de opcao. Nenhuma conta mora aqui. */
if ( ! function_exists( 'rodametria_f1_numero' ) ) {
function rodametria_f1_numero( $v ) {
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
 * O numero grande da caixa da F1 NAO e um numero: e a CATEGORIA. Entao o lugar
 * do numero recebe o nome curto dela e a unidade fica vazia — a categoria e o
 * veredito, e veredito e o que a pessoa le primeiro.
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rodametria_f1_nome_curto' ) ) {
function rodametria_f1_nome_curto( $categoria ) {
	/* O nome CURTO da caixa, e ele e diferente do nome longo que a prosa usa.
	   Os dois saem do banco: o longo em `nome_da_categoria`, o curto aqui, e o
	   curto existe porque "equipamento de mobilidade individual autopropelido"
	   nao cabe no lugar do numero a 390 px. Nenhum dos dois e inventado — o
	   curto e a primeira palavra do longo, que e como a propria resolucao o
	   chama no corpo do texto. */
	$curtos = array(
		'bicicleta_eletrica'  => 'bicicleta elétrica',
		'autopropelido'       => 'autopropelido',
		'ciclomotor'          => 'ciclomotor',
		'acima_do_ciclomotor' => 'acima do ciclomotor',
	);

	return isset( $curtos[ $categoria ] ) ? $curtos[ $categoria ] : '';
}
}

/* ---------------------------------------------------------------------------
 * O QUE A PAGINA DIZ A QUEM ESTA SEM JAVASCRIPT — e isto nasceu de LER O
 * PROPRIO DESENHO em 06/11/2026, nao de um portao.
 *
 * O formulario e `method="get"` para a propria pagina e o JS e quem chama
 * `preventDefault()`. Quem estiver sem JavaScript e apertar o botao recarrega a
 * home — e a caixa de resposta volta a servir O CASO DE EXEMPLO, com cara de
 * resposta ao que a pessoa acabou de escolher. **A pagina estaria respondendo
 * outra pergunta e parecendo responder a dela.**
 *
 * A 22.8 e a 32.5 exigem que a resposta pre-renderizada esteja no HTML servido
 * com o JavaScript desligado, e ela esta — o que elas NAO cobrem e esta
 * confusao, porque do lado de fora as duas paginas sao identicas. A saida nao e
 * esconder o botao nem prometer o que a pagina nao faz: e DIZER, e apontar o que
 * funciona sem JavaScript nenhum, que nesta pagina e a tabela da resolucao.
 *
 * O numero do exemplo vem do banco, nunca digitado aqui. */
if ( ! function_exists( 'rodametria_f1_noscript_html' ) ) {
function rodametria_f1_noscript_html( $d ) {
	$ex = $d['campos']['exemplo'];
	$r  = $d['rotulos'];
	$acel = isset( $r[ 'acelerador_' . $ex['acelerador'] ] )
		? $r[ 'acelerador_' . $ex['acelerador'] ] : (string) $ex['acelerador'];

	/* A FORMA SAI DA CASCA (32.6-b), o TEXTO fica aqui: o que esta pagina
	   oferece a quem esta sem JavaScript — a tabela da REGRA — e dela e de mais
	   nenhuma. Ate 06/11/2026 a tag e a classe eram escritas aqui dentro, e foi
	   por isso que a F2 nasceu sem o aviso: regra que mora no snippet nao viaja
	   para a irma (32.5-c). O <span class="rdm-num"> dos dois numeros saiu com
	   a mudanca — o componente escapa texto, e numero dentro de aviso de
	   rodape nao e numero de caixa de resultado. */
	return rodametria_casca_noscript( array(
		'A conta responde no seu navegador. Com o JavaScript desligado, o botão '
		. 'recarrega a página e a resposta abaixo continua sendo a do exemplo já '
		. 'preenchido no formulário — '
		. rodametria_f1_numero( $ex['potencia_nominal_w'] ) . ' W, '
		. rodametria_f1_numero( $ex['velocidade_max_kmh'] ) . ' km/h, '
		. mb_strtolower( $acel, 'UTF-8' ) . '. Para o seu caso, a tabela '
		. '“' . $r['titulo_tabela_regra'] . '”, mais abaixo, responde sem precisar '
		. 'de conta: ela tem os limites de cada categoria e o artigo de onde cada '
		. 'um saiu.',
	) );
}
}

if ( ! function_exists( 'rodametria_f1_resultado_html' ) ) {
function rodametria_f1_resultado_html( $d ) {
	$r = $d['resposta_exemplo'];

	$frases = array();
	foreach ( (array) $r['frases_categoria'] as $f ) {
		$frases[] = $f;
	}

	$classifica = ! empty( $r['classifica'] );
	$numero     = $classifica ? rodametria_f1_nome_curto( $r['categoria'] ) : 'sem resposta';
	$rotulo     = $d['rotulos']['titulo_categoria'];
	$tom        = (string) $r['tom'];

	$html  = rodametria_casca_caixa( $rotulo, $numero, '', $frases, $tom,
		' data-rdm-f1-caixa' );

	/* A LISTA DA VITRINE VIAJA PARA A BARRA (09/11/2026, item 3): o rotulo do
	   atalho sai da MESMA lista que monta o bloco de compra, nunca de um literal.
	   E O PISO VIAJA COM ELA DESDE 25/11/2026, pela mesma razao e por uma medicao:
	   com a lista vazia e o piso NO AR, a barra dizia `Por que nao indicamos`
	   acima de um link de compra visivel. A expressao e identica a do 5o argumento
	   de `rodametria_casca_bloco_de_compra()`, e o portao compara as duas. */
	$html .= rodametria_casca_barra_fixa( $rotulo, $numero, '',
		(array) $d['compra']['vitrine'],
		rodametria_f1_piso_da_categoria( $d,
			(string) $d['resposta_exemplo']['categoria'] ) );

	return $html;
}
}

/**
 * A CAMADA 2 — O LIMITE MUNICIPAL —, EM FUNCAO PROPRIA DESDE 25/11/2026.
 *
 * ELA ERA O SEGUNDO PEDACO DE `rodametria_f1_resultado_html()`, e saiu de la por
 * uma razao de PIXEL que so apareceu quando a home ganhou o primeiro botao de
 * compra da vida dela. Medido no ar a 390 px as 16h4xZ de 25/11/2026, com o piso
 * da 25.2 recem-desembarcado: a caixa do veredito termina em 1.241 px, esta
 * camada ocupava de 1.253 a 1.466, e o bloco de compra comecava em 1.482 — o
 * primeiro botao de compra caiu em **1.792 px**, contra o teto de **1.400** da
 * 32.5. O portao de pixel desta ilha REPROVOU a home, e ele estava certo.
 *
 * E O CONSERTO NAO E UM TRUQUE DE PIXEL: a **32.1 item 5** diz, com todas as
 * letras, *"o BLOCO DE COMPRA imediatamente abaixo do resultado"*, e havia um
 * bloco de 213 px com `<h2>` proprio no meio. A regra de layout e a regra de
 * pixel apontavam para o mesmo lado, e ninguem tinha medido — porque enquanto a
 * home nao servia botao de compra nenhum, o portao de pixel dizia "nao se aplica
 * (a pagina nao vende nada)" e nao media.
 *
 * O QUE **NAO** MUDA, e isto e a 1.2 da especificacao desta ferramenta: *"as duas
 * camadas saem em blocos separados com titulo proprio. Fundi-las numa frase e o
 * defeito que a secao 7 nomeia como inventar uma das causas."* Ela continua
 * bloco separado, com titulo proprio e com o conteiner que o navegador reescreve
 * quando a pessoa troca a cidade — o que mudou foi so a ORDEM, e a camada 2 passa
 * a ficar ao lado das ressalvas, que e onde moram as nuances da resposta.
 */
if ( ! function_exists( 'rodametria_f1_municipal_html' ) ) {
function rodametria_f1_municipal_html( $d ) {
	$html  = '<div class="rdm-f1-municipal" data-rdm-f1-municipal>';
	$html .= '<h2 class="rdm-f1-municipal-titulo">'
		. esc_html( $d['rotulos']['titulo_municipal'] ) . '</h2>';
	foreach ( (array) $d['resposta_exemplo']['frases_municipal'] as $f ) {
		$html .= '<p>' . esc_html( $f ) . '</p>';
	}

	return $html . '</div>';
}
}

/* ---------------------------------------------------------------------------
 * AS RESSALVAS (1.4) — abaixo do bloco de compra, e elas NAO sao rodape
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rodametria_f1_ressalva_html' ) ) {
function rodametria_f1_ressalva_html( $d ) {
	$html = '<div class="rdm-f1-ressalva" data-rdm-f1-ressalva>';
	if ( ! empty( $d['resposta_exemplo']['frases_ressalva'] ) ) {
		$html .= '<h2>' . esc_html( $d['rotulos']['titulo_ressalva'] ) . '</h2>';
		foreach ( (array) $d['resposta_exemplo']['frases_ressalva'] as $f ) {
			$html .= '<p>' . esc_html( $f ) . '</p>';
		}
	}
	$html .= '</div>';

	return $html;
}
}

/* ---------------------------------------------------------------------------
 * A PRESTACAO DE CONTAS DA SECAO 7 (1.7) — TODO veiculo aparece UMA VEZ
 *
 * Os nomes e a contagem saem do banco, contados por `grupos_de_compra()` em
 * `regras/f1.py`. Nenhum numero e digitado aqui, e a soma dos grupos fecha o
 * total de registros — a assercao mora na propria funcao que agrupa.
 *
 * E O QUE ESTA SECAO PUBLICA HOJE E A TESE DA ILHA, nao um buraco nela: ZERO
 * dos registros declara potencia NOMINAL, contra 14 que declaram um watt SEM
 * ROTULO. A F1 nao tem o que vender porque o varejo nao publica o numero que a
 * regra le — e a pagina diz isso com os nomes contados.
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rodametria_f1_contas_html' ) ) {
function rodametria_f1_contas_html( $d ) {
	$c = $d['compra'];
	$grupos = array(
		'cabem_na_categoria'   => 'Cabem nesta categoria',
		'de_outra_categoria'   => 'São de outra categoria',
		'nao_declaram_nominal' => 'Não dá para classificar: a ficha não declara o que a regra lê',
		'sem_saida_de_compra'  => 'Classificam, mas ainda não têm saída de compra',
		'fora_do_banco'        => 'Fora do banco, e cada um diz por quê',
	);

	$html  = '<p>Nossa regra é simples e a gente a cumpre à vista: <b>todo</b> veículo que a '
		. 'gente colheu aparece aqui exatamente uma vez, no grupo que explica por que ele está '
		. 'ou não está na recomendação. A soma fecha os '
		. '<span class="rdm-num">' . (int) $c['total_registros_veiculos'] . '</span> '
		. 'registros do banco, contada e nunca digitada.</p>';

	$html .= '<ul class="rdm-contas">';
	foreach ( $grupos as $chave => $titulo ) {
		$nomes = isset( $c['nomes_por_grupo'][ $chave ] ) ? (array) $c['nomes_por_grupo'][ $chave ] : array();
		$html .= '<li><b>' . esc_html( $titulo ) . ':</b> '
			. '<span class="rdm-num">' . count( $nomes ) . '</span>';
		if ( $nomes ) {
			$html .= ' — ' . esc_html( implode( ', ', $nomes ) );
		}
		$html .= '</li>';
	}
	$html .= '</ul>';

	return $html;
}
}

/* ---------------------------------------------------------------------------
 * A TABELA DA REGRA (32.1, item 6) — visivel, NUNCA recolhida
 *
 * POR QUE ELA EXISTE E A 1.6 NAO A PREVIA: a 1.6 pede uma tabela de combinacoes
 * colhidas e proibe grade sintetica. Esta nao e nem uma nem outra — ela e a
 * FONTE pre-renderizada, uma linha por categoria, com o artigo ao lado. E a
 * unica coisa desta pagina que responde a quem NAO sabe os numeros do proprio
 * veiculo, e e a metade que a visao geral de IA le sem preencher formulario.
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rodametria_f1_tabela_regra_html' ) ) {
function rodametria_f1_tabela_regra_html( $d ) {
	$html  = '<div class="rdm-tabela-rolagem"><table class="rdm-tabela">';
	$html .= '<caption>Os limites que a Resolução Contran nº 996/2023 fixa para cada categoria, '
		. 'com o artigo de onde cada linha saiu. Watt é potência nominal; km/h é velocidade '
		. 'máxima de fábrica.</caption>';
	$html .= '<thead><tr><th scope="col">Categoria</th>'
		. '<th scope="col" class="rdm-num">W</th><th scope="col" class="rdm-num">km/h</th>'
		. '<th scope="col">Acelerador</th><th scope="col">Tamanho</th>'
		. '<th scope="col">Registro e placa</th><th scope="col">Artigo</th></tr></thead><tbody>';

	foreach ( (array) $d['tabela_regra'] as $l ) {
		$html .= '<tr><th scope="row">' . esc_html( $l['nome'] ) . '</th>';
		$html .= '<td class="rdm-num">' . esc_html( $l['potencia_w'] ) . '</td>';
		$html .= '<td class="rdm-num">' . esc_html( $l['velocidade_kmh'] ) . '</td>';
		$html .= '<td>' . esc_html( $l['acelerador'] ) . '</td>';
		$html .= '<td>' . esc_html( $l['dimensao'] ) . '</td>';
		$html .= '<td>' . esc_html( $l['placa'] ) . '</td>';
		$html .= '<td>' . esc_html( $l['artigo'] ) . '</td></tr>';
	}

	$html .= '</tbody></table></div>';

	return $html;
}
}

/* ---------------------------------------------------------------------------
 * A TABELA DO BANCO (1.6) — e a coluna `categoria` NASCE, com a recusa dentro
 *
 * A 1.6 dizia: *"a coluna categoria desta tabela esta VAZIA neste bloco, e isso
 * e proposital. Ela so pode ser preenchida pelos limiares da 1.3."* Os limiares
 * chegaram e a coluna nasceu — com o que a arvore devolve para cada registro,
 * que hoje e RECUSA em todos, porque nenhum declara o watt nominal. A coluna
 * nao fica vazia e NAO e preenchida com o watt sem rotulo: ela diz a causa.
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rodametria_f1_causa_na_tela' ) ) {
function rodametria_f1_causa_na_tela( $causa ) {
	$frases = array(
		'acelerador_nao_declarado'  => 'a ficha não diz se tem acelerador',
		'potencia_nominal_ausente'  => 'o watt do anúncio não diz se é nominal',
		'velocidade_max_ausente'    => 'a ficha não declara a velocidade de fábrica',
		'entrada_nao_positiva'      => 'o número declarado não é utilizável',
		'limiar_legal_pendente'     => 'ainda não lemos o texto oficial',
	);

	return isset( $frases[ $causa ] ) ? $frases[ $causa ] : 'não classificável';
}
}

if ( ! function_exists( 'rodametria_f1_tabela_banco_html' ) ) {
function rodametria_f1_tabela_banco_html( $d ) {
	$t = $d['tabela_banco'];

	$html  = '<div class="rdm-tabela-rolagem"><table class="rdm-tabela">';
	$html .= '<caption>Os anúncios que a gente colheu, com o que cada ficha declara. A última '
		. 'coluna é o que a regra consegue dizer sobre cada um — e onde ela não consegue, diz '
		. 'por quê.</caption>';
	$html .= '<thead><tr><th scope="col">Anúncio</th>'
		. '<th scope="col" class="rdm-num">W nominal</th>'
		. '<th scope="col" class="rdm-num">W sem rótulo</th>'
		. '<th scope="col" class="rdm-num">km/h</th>'
		. '<th scope="col">Acelerador</th>'
		. '<th scope="col">O que a regra diz</th></tr></thead><tbody>';

	$acel = array(
		'manual'             => 'tem',
		'so_pedal_assistido' => 'só pedalando',
		'nao_declarado'      => 'não declara',
	);

	foreach ( (array) $t['linhas'] as $l ) {
		$html .= '<tr><th scope="row">' . esc_html( $l['rotulo'] ) . '</th>';
		$html .= '<td class="rdm-num">' . ( null === $l['watt_nominal'] ? '—'
			: esc_html( $l['watt_nominal'] ) ) . '</td>';
		$html .= '<td class="rdm-num">' . ( null === $l['watt_sem_rotulo'] ? '—'
			: esc_html( $l['watt_sem_rotulo'] ) ) . '</td>';
		$html .= '<td class="rdm-num">' . ( null === $l['velocidade_kmh'] ? '—'
			: esc_html( $l['velocidade_kmh'] ) ) . '</td>';
		$html .= '<td>' . esc_html( isset( $acel[ $l['acelerador'] ] ) ? $acel[ $l['acelerador'] ]
			: (string) $l['acelerador'] ) . '</td>';
		$html .= '<td>' . ( null === $l['categoria']
			? esc_html( rodametria_f1_causa_na_tela( $l['causa_da_recusa'] ) )
			: '<b>' . esc_html( $l['categoria_nome'] ) . '</b>' ) . '</td>';
		$html .= '</tr>';
	}

	$html .= '</tbody></table></div>';

	/* A PRESTACAO DE CONTAS DA TABELA SAI DO MOLDE, E ELA NAO ERA ASSIM.
	   Era esta prosa, escrita a mao aqui, com os tres numeros interpolados e o
	   plural FIXO — e o que ela servia no ar, medido as 13h4xZ de 09/11/2026 na
	   home, era *"De 14 anuncios colhidos, 0 declaram a potencia nominal e 0 DAO
	   para classificar"*: dois plurais que mentem na mesma frase, no mundo que
	   este banco produz HOJE. A cicatriz e a da clubedomosaico de 12/10/2026, e
	   a `frase_do_rotulo` desta ilha pagou a mesma na manha de hoje, no ar.
	   A FORMA e escolhida pela CONTAGEM num lugar so (`regras/f1.py`); aqui so se
	   trocam as chaves pelo numero dentro do span, para o numero continuar em
	   Mono. Molde ausente (banco de antes de hoje) imprime o paragrafo NENHUM, em
	   vez de voltar a frase de plural fixo. */
	if ( ! empty( $t['molde_da_prestacao'] ) ) {
		$html .= '<p>' . str_replace(
			array( '{total}', '{com_nominal}', '{classificaveis}' ),
			array(
				'<span class="rdm-num">' . (int) $t['total'] . '</span>',
				'<span class="rdm-num">' . (int) $t['com_nominal'] . '</span>',
				'<span class="rdm-num">' . (int) $t['classificaveis'] . '</span>',
			),
			esc_html( (string) $t['molde_da_prestacao'] )
		) . '</p>';
	}

	return $html;
}
}

/* ---------------------------------------------------------------------------
 * AS DOBRAS (32.1, item 7) — o texto inteiro continua no HTML servido
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rodametria_f1_dobras_html' ) ) {
/**
 * AS TRES FRASES DOS TRES NUMEROS — lidas do dado, nunca escritas aqui.
 *
 * Elas sao pedidas em DOIS lugares: a dobra desta pagina e a pergunta do
 * `FAQPage`. Quem as monta e o cerebro (`frases_dos_numeros_que_circulam` em
 * regras/f1.py), de um lugar so, e por um motivo que esta ilha pagou em
 * 06/11/2026: a resposta de `FAQPage` sobre potencia de pico era prosa escrita a
 * mao e foi ao ar com os dois defeitos que a camada visivel da mesma pagina ja
 * tinha consertado meia hora antes. A regra que nasceu daquilo e a 32.4-b do
 * ARQUIPELAGO.md, e ela e literal: *o conserto de uma frase duplicada nao e
 * consertar as duas, e a segunda deixar de existir*.
 *
 * Lista vazia quer dizer que falta base, e quem chama fica SEM a explicacao —
 * nunca com ela pela metade.
 */
if ( ! function_exists( 'rodametria_f1_frases_dos_numeros' ) ) {
/* A GUARDA QUE FALTAVA, E ELA DERRUBOU A HOME POR 30 MINUTOS EM 11/11/2026.
 *
 * Esta era a UNICA funcao de nivel superior das tres ferramentas desta ilha
 * FORA de `if ( ! function_exists() )` — 18 funcoes neste snippet, 16 na F2,
 * 12 na F3, e so esta. No desembarque da revisao 82 o Sync escreveu
 * `snippets/rodametria-f1: gravado (#10) mas NAO ativado: o codigo nao passou
 * na validacao`, seguiu em frente e subiu a revisao — e a home VOLTOU A SER
 * HUB, sem a F1, porque o filtro dela nao e pendurado por snippet inativo.
 *
 * A CAUSA NAO E DO PLUGIN: o Code Snippets ATIVA avaliando o codigo, e o
 * snippet ja estava carregado naquela requisicao — a cicatriz que a 20.4
 * descreve. Com a guarda, reavaliar e inofensivo; sem ela, PHP recusa
 * redeclarar a funcao e a ativacao falha. A F2 e a F3 passaram no MESMO
 * desembarque, pela mesma porta, porque as 28 funcoes delas tem guarda.
 *
 * E A REGUA QUE DEVIA TER PEGADO MEDIA SO DOIS DOS SEIS SNIPPETS: o
 * `teste-f2.py` cobra a guarda na CASCA e na F2 — `for nome, bruto in
 * ( ('casca', casca), ('f2', php_f2) )` —, e a F1, a F3, a institucional e a
 * de produto nunca foram medidas. Desde 11/11/2026 quem cobra isso nos SEIS
 * e `ferramentas/teste-formulario-da-ilha.py`, que ja lia os seis para outra
 * coisa. 32.5-c outra vez, e desta vez a regra nem precisou sair da ilha. */
function rodametria_f1_frases_dos_numeros( $d ) {
	if ( empty( $d['frases_numeros_que_circulam'] )
		|| ! is_array( $d['frases_numeros_que_circulam'] ) ) {
		return array();
	}
	$fs = array();
	foreach ( $d['frases_numeros_que_circulam'] as $f ) {
		$f = trim( (string) $f );
		if ( $f !== '' ) {
			$fs[] = $f;
		}
	}
	return $fs;
}
}

function rodametria_f1_dobras_html( $d ) {
	$c = $d['constantes_usadas'];

	$lim = isset( $c['limiares-categoria-contran-996-2023'] )
		? $c['limiares-categoria-contran-996-2023'] : array();
	$hab = isset( $c['exigencia-de-habilitacao-por-categoria-ctb'] )
		? $c['exigencia-de-habilitacao-por-categoria-ctb'] : array();

	/* --- de onde saem os limites --- */
	$fonte  = '<p>Os quatro limites que decidem a categoria vieram de uma leitura só, e ela está '
		. 'nomeada: <b>' . esc_html( isset( $lim['fonte'] ) ? (string) $lim['fonte'] : '' )
		. '</b></p>';
	if ( ! empty( $lim['url'] ) ) {
		$fonte .= '<p><a href="' . esc_url( (string) $lim['url'] ) . '" rel="nofollow noopener">'
			. 'O arquivo oficial da resolução</a> — lido em '
			. esc_html( rodametria_f1_data( (string) $lim['verificado_em'] ) ) . '.</p>';
	}
	/* ESTE PARAGRAFO EXPLICAVA "TRES NUMEROS" E DAVA CONTA DE DOIS, SEM NOMEAR
	   NENHUM, desde que a F1 foi ao ar em 06/11/2026 pela manha. Ele dizia "a
	   leitura oficial (...) mostrou de que lado estava o erro: os dois numeros
	   existem, para categorias diferentes" — e os dois que ele explicava estao
	   os DOIS certos. O terceiro, que e o unico errado e o que mais gente leu
	   antes de chegar aqui, ficava de fora: quem chegasse tendo lido 350 W via
	   esta pagina dizer outro numero e nao tinha como saber qual dos dois
	   acreditar. A conta de tres que fecha em dois agora e dobra propria, logo
	   abaixo, montada do dado e nao de prosa. O que fica aqui e o que e desta
	   dobra: a PROCEDENCIA, e o custo de ela ter faltado. */
	$fonte .= '<p>Antes dessa leitura a mesma pergunta tinha resposta diferente em cada '
		. 'página — e <b>duas páginas do mesmo site</b> citavam esta mesma resolução com '
		. 'limites diferentes. Enquanto a gente não tinha o texto, esta ferramenta ficou fora '
		. 'do ar — porque errar para o lado permissivo aqui manda alguém para a rua sem '
		. 'habilitação.</p>';

	/* --- a metade que a gente nao responde, e ela e uma dobra PROPRIA ---
	   A FRASE DA CAIXA NAO SE REPETE AQUI, e isso foi MEDIDO NO AR em
	   06/11/2026: `habilitacao_pendente` ja e a terceira frase da caixa de
	   resposta, e esta dobra a imprimia DE NOVO — a home servia os mesmos 290
	   caracteres duas vezes, desde que a F1 foi ao ar nesta manha. Nenhum portao
	   via, porque cada paragrafo, sozinho, e a frase certa; quem viu foi a regua
	   de paragrafo duplicado, escrita na mesma tarde e medida nas 10 URLs antes
	   de entrar. A dobra explica o que a resolucao RESPONDE e onde mora o resto;
	   a recusa em si mora na caixa, que e onde a pessoa olha primeiro. */
	$cnh  = '<p>A resolução que decide a categoria responde <b>placa, registro, licenciamento e '
		. 'capacete</b>, e é isso que a caixa de resposta mostra, com o artigo ao lado. A '
		. 'habilitação está em outra lei, e a gente só vai publicar o que ela diz depois de ler '
		. 'nela.</p>';

	/* --- como a conta decide --- */
	$conta  = '<p>A decisão é uma árvore de três perguntas, nesta ordem, e a primeira é a que '
		. 'mais gente erra:</p>';
	$conta .= '<ol><li><b>Tem acelerador?</b> Acelerador manual tira o veículo da definição de '
		. 'bicicleta elétrica <i>mesmo</i> com a potência abaixo do limite. E o autopropelido, ao '
		. 'contrário, <i>pode</i> ter acelerador. É o campo que decide, não o que completa — sem '
		. 'ele nenhuma potência classifica.</li>';
	$conta .= '<li><b>A potência nominal e a velocidade de fábrica cabem no limite?</b> As duas '
		. 'juntas, nunca uma só.</li>';
	$conta .= '<li><b>Se não cabem, cabem no teto do ciclomotor?</b> Se também não, a resolução '
		. 'manda classificar como motocicleta, motoneta ou triciclo, conforme o caso — e não diz '
		. 'qual. A gente não escolhe por ela.</li></ol>';
	$conta .= '<p>Os números dos limites não estão escritos dentro do nosso programa: eles moram '
		. 'num único lugar, lido da resolução, e a árvore os chama pelo nome. Foi isso que fez a '
		. 'ferramenta poder ser construída inteira antes de a gente conseguir ler o texto '
		. 'oficial — quando ele chegou, destravou sem uma linha de lógica mudar.</p>';

	/* A DATA QUE ESTA PAGINA PUBLICA, EM PROSA, e ela nao e enfeite: o portao de
	   ar cruza o `dateModified` do JSON-LD com as datas que a prosa traz, e
	   reprovou esta pagina na primeira passada por servir `2026-11-06` na camada
	   que a maquina le e em lugar nenhum na camada que a pessoa le. Duas
	   declaracoes do mesmo fato comecam iguais e so uma sobe (20.7) — a saida
	   nao e tirar o JSON-LD, e a pagina DIZER a data.

	   E DESDE 23/11/2026 ELA DIZ A DATA **DA PAGINA**, E NAO A DO BANCO DESTA
	   FERRAMENTA. A home nao e feita so da F1: os tres numeros do topo dela sao
	   contados do banco da F2, e esta frase dizia "gerada a partir do nosso
	   banco em 11/11/2026" numa pagina cuja outra metade saiu de um banco de
	   18/11. A frase nao estava mentindo sobre o banco da F1 — ela estava
	   respondendo a pergunta errada, que e a mesma troca que o `dateModified`
	   fazia. A data vem de `rodametria_casca_data_da_pagina()`, que compoe a
	   MAIS RECENTE das fontes da pagina, e e por isso que as duas camadas
	   continuam dizendo a MESMA data — que e o que o portao de ar cobra.
	   Sem data composta (sem banco nenhum), a frase nao sai: frase que promete
	   data e serve vazio e pior que frase ausente. */
	$data_da_pagina = rodametria_casca_data_da_pagina( 'inicio' );
	if ( '' === $data_da_pagina ) {
		$data_da_pagina = (string) $d['gerado_em'];
	}
	if ( '' !== $data_da_pagina ) {
		$fonte .= '<p>Esta página foi gerada a partir do nosso banco em '
			. esc_html( rodametria_f1_data( $data_da_pagina ) ) . '.</p>';
	}

	/* A DOBRA DOS TRES NUMEROS. Ela e a SEGUNDA de propósito: quem abre "de onde
	   saíram os limites" e a pessoa que desconfia do número, e a pergunta
	   seguinte dela é sempre a mesma. */
	$tres = rodametria_f1_frases_dos_numeros( $d );
	$html  = rodametria_casca_dobra( 'De onde saíram os limites', $fonte );
	if ( $tres ) {
		$circ = '';
		foreach ( $tres as $f ) {
			$circ .= '<p>' . esc_html( $f ) . '</p>';
		}
		$html .= rodametria_casca_dobra(
			'Se você leu outro número em outro lugar', $circ );
	}
	$html .= rodametria_casca_dobra( 'Por que esta página não responde sobre CNH', $cnh );
	$html .= rodametria_casca_dobra( 'Como a conta decide', $conta );

	return $html;
}
}

/**
 * A FRASE DO PICO, MONTADA DO MOLDE E DA CONTAGEM — um lugar so.
 *
 * Ela e pedida em DOIS lugares: a ressalva da pagina (que vem pre-renderizada do
 * cerebro) e a resposta do `FAQPage`. A versao do FAQ era prosa escrita a mao e
 * foi ao ar com o quantificador `costuma` e com `0 de 14 declaram` — os dois
 * defeitos que a camada visivel ja nao tinha. Esta funcao existe para a pergunta
 * do JSON-LD ler o MESMO molde que a tela le.
 *
 * Os dois moldes (zero nominal e algum nominal) sao escolhidos pela CONTAGEM,
 * como no cerebro e no JS: tres lugares, uma decisao, nenhuma frase digitada.
 * Sem titulo ou sem contagem a funcao devolve string vazia, e quem a chama fica
 * sem a frase — nunca com a frase pela metade.
 */
if ( ! function_exists( 'rodametria_f1_frase_do_pico' ) ) {
function rodametria_f1_frase_do_pico( $d ) {
	$c = isset( $d['contagem_de_fichas'] ) ? $d['contagem_de_fichas'] : null;
	$titulo = isset( $d['constantes_usadas']['watt-sem-rotulo-no-titulo-caso-medido']['valor'] )
		? (string) $d['constantes_usadas']['watt-sem-rotulo-no-titulo-caso-medido']['valor'] : '';

	if ( ! is_array( $c ) || '' === $titulo ) {
		return '';
	}

	$chave = ( (int) $c['com_nominal'] > 0 )
		? 'ressalva_pico_com_nominal' : 'ressalva_pico_nenhum_nominal';
	if ( empty( $d['frases_molde'][ $chave ] ) ) {
		return '';
	}

	$molde = (string) $d['frases_molde'][ $chave ];
	$vals  = array(
		'{titulo}'      => $titulo,
		'{colhidos}'    => number_format( (float) $c['colhidos'], 0, ',', '.' ),
		'{sem_rotulo}'  => number_format( (float) $c['sem_rotulo'], 0, ',', '.' ),
		'{com_nominal}' => number_format( (float) $c['com_nominal'], 0, ',', '.' ),
	);

	return strtr( $molde, $vals );
}
}

if ( ! function_exists( 'rodametria_f1_data' ) ) {
function rodametria_f1_data( $iso ) {
	if ( ! preg_match( '/^(\d{4})-(\d{2})-(\d{2})$/', (string) $iso, $m ) ) {
		return (string) $iso;
	}

	return $m[3] . '/' . $m[2] . '/' . $m[1];
}
}

/* ---------------------------------------------------------------------------
 * A FERRAMENTA INTEIRA, pendurada na PRIMEIRA TELA DA HOME
 * ------------------------------------------------------------------------- */

/**
 * O PISO DA 25.2 DA CATEGORIA, LIDO DO DADO PUBLICADO (25/11/2026).
 *
 * UMA LEITURA, UM LUGAR (20.7): o HTML pre-renderizado pede por aqui e o pacote
 * do JS pede por aqui. Duas metades escolhendo o piso em dois lacos sao as duas
 * que um dia discordam — e esta ilha ja pagou isso na frase de abertura deste
 * mesmo bloco, que era string no PHP e nasceu derivada do banco em 29/10.
 *
 * A FRASE SAI DO MOLDE E NUNCA DAQUI, pela secao 8 e pela 32.4: nenhum texto de
 * tela da F1 e digitado dentro deste snippet. O molde `piso_de_compra` viaja em
 * `frases_molde` e e o MESMO que o navegador preenche.
 *
 * DEVOLVE `array()` quando a categoria nao tem piso — e a casca, que recebe
 * `array()`, DIZ que a tela esta sem link de loja em vez de servir `href` vazio.
 * Categoria desconhecida (ou vazia, que e o mundo da RECUSA) tambem cai aqui: o
 * molde `piso_sem_categoria` e quem fala nesse mundo, e a casca o recebe como
 * frase da ausencia.
 */
if ( ! function_exists( 'rodametria_f1_piso_da_categoria' ) ) {
function rodametria_f1_piso_da_categoria( $d, $categoria ) {
	$moldes = isset( $d['frases_molde'] ) ? (array) $d['frases_molde'] : array();
	$mapa   = isset( $d['compra']['piso_por_categoria'] )
		? (array) $d['compra']['piso_por_categoria'] : array();
	$cat    = trim( (string) $categoria );

	if ( '' === $cat || ! isset( $mapa[ $cat ] ) ) {
		return array(
			'url_busca' => '',
			/* SEM LINK NAO HA ATRIBUICAO A DECLARAR, e a chave existe assim mesmo:
			   chave que falta e lida pelo JS como `undefined`, e `undefined` nao
			   tem causa. Ver a nota do `sub_id_2` no retorno de sucesso. */
			'sub_id_2'  => '',
			'frase'     => isset( $moldes['piso_sem_categoria'] )
				? (string) $moldes['piso_sem_categoria'] : '',
		);
	}

	$p = (array) $mapa[ $cat ];
	$u = isset( $p['url_busca'] ) ? trim( (string) $p['url_busca'] ) : '';
	$prateleira = isset( $p['prateleira'] ) ? trim( (string) $p['prateleira'] ) : '';
	if ( '' === $u || '' === $prateleira || empty( $moldes['piso_de_compra'] ) ) {
		/* Piso sem busca encurtada, sem nome de prateleira ou sem molde nao e
		   piso. A tela diz a ausencia — com a causa DESTE mundo, que nao e a do
		   mundo sem categoria — e o portao cobra o conserto de quem a le. */
		return array(
			'url_busca' => '',
			'sub_id_2'  => '',
			'frase'     => isset( $moldes['piso_sem_prateleira'] )
				? (string) $moldes['piso_sem_prateleira'] : '',
		);
	}

	return array(
		'url_busca' => $u,
		/* A SUPERFICIE DO LINK QUE ESTA TELA SERVE (18/12/2026, secao 7). Ela nao
		   vai para o HTML: ela viaja para que o portao e a conferencia no ar digam
		   de QUEM e a atribuicao sem resolver o encurtamento. Ate hoje a home
		   servia o link BASE da pagina de produto, com a casa da ferramenta vazia
		   no `utm_content` do 301 — ver `regras/superficies.py`. */
		'sub_id_2'  => isset( $p['sub_id_2'] ) ? trim( (string) $p['sub_id_2'] ) : '',
		'frase'     => str_replace( '{prateleira}', $prateleira,
			(string) $moldes['piso_de_compra'] ),
	);
}
}

/**
 * O PISO DAS QUATRO CATEGORIAS, PARA O NAVEGADOR — pela MESMA funcao que o PHP.
 *
 * As CATEGORIAS saem do mapa do dado publicado e nunca de uma lista escrita
 * aqui: lista digitada em PHP envelhece sozinha no dia em que a resolucao ganhar
 * uma categoria, e o portao da F1 cobra que as quatro estejam no dado.
 */
if ( ! function_exists( 'rodametria_f1_piso_para_o_js' ) ) {
function rodametria_f1_piso_para_o_js( $d ) {
	$saida = array();
	$mapa  = isset( $d['compra']['piso_por_categoria'] )
		? (array) $d['compra']['piso_por_categoria'] : array();
	$itens = isset( $d['compra']['vitrine'] ) ? (array) $d['compra']['vitrine'] : array();
	foreach ( array_keys( $mapa ) as $cat ) {
		$p = rodametria_f1_piso_da_categoria( $d, (string) $cat );
		$saida[ (string) $cat ] = array(
			'url'   => (string) $p['url_busca'],
			'frase' => (string) $p['frase'],
			/* O ROTULO DO ATALHO DA BARRA FIXA, DECIDIDO PELA CASCA E NUNCA PELO JS
			   (25/11/2026). O navegador nao escolhe rotulo: ele le o que a mesma
			   funcao que serviu o HTML ja decidiu para aquela categoria. Escolher no
			   JS seria a quarta declaracao do mesmo fato, e a terceira acabou de
			   custar duas paginas no ar. */
			'atalho' => rodametria_casca_rotulo_do_atalho( $itens, $p ),
		);
	}

	return $saida;
}
}

if ( ! function_exists( 'rodametria_f1_html' ) ) {
function rodametria_f1_html() {
	$d = rodametria_f1_banco();
	if ( ! $d ) {
		/* Sem banco ou sem limiar a ferramenta NAO aparece, e a home volta a ser
		   HUB sozinha. Nunca molde cru, nunca numero inventado. */
		return '';
	}

	$html  = '<h2 class="rdm-f1-pergunta">Esse elétrico precisa de CNH?</h2>';
	$html .= rodametria_f1_formulario_html( $d );
	$html .= rodametria_f1_noscript_html( $d );
	$html .= rodametria_f1_resultado_html( $d );

	/* A VITRINE, E NAO `array()` LITERAL (09/11/2026, achado ao consertar o item
	   3). Esta chamada passava uma lista VAZIA escrita a mao. Ela esta certa
	   HOJE, por coincidencia — `gerar-f1.py` escreve `compra.vitrine` com zero
	   cartao, porque nenhum dos 14 registros classifica —, e e a mesma familia
	   do numero de tela digitado: no dia em que o primeiro registro declarar a
	   potencia NOMINAL e tiver oferta, a F1 continuaria servindo bloco vazio com
	   a vitrine cheia, e nenhum portao veria, porque os dois numeros batem
	   enquanto os dois sao zero. */
	$html .= rodametria_casca_bloco_de_compra(
		'À venda agora nesta categoria',
		(array) $d['compra']['vitrine'],
		(string) $d['compra']['frase_de_abertura'],
		(string) $d['compra']['frase_de_abertura'],
		/* O PISO DA 25.2 DA CATEGORIA QUE ESTA NA TELA (25/11/2026, item 1 do
		   despacho da ronda de hoje). A categoria pre-renderizada e a da
		   `resposta_exemplo`; quando a pessoa troca um campo, o JS do rodape
		   troca o destino e a frase pela prateleira da categoria nova. Sem isto
		   o HTML servido — que e o que a visao geral de IA le sem preencher
		   formulario — ficaria sem porta de compra nenhuma. */
		rodametria_f1_piso_da_categoria( $d,
			(string) $d['resposta_exemplo']['categoria'] ) );

	/* A CAMADA 2 DESCEU PARA DEPOIS DO BLOCO DE COMPRA (25/11/2026). O motivo
	   inteiro — a 32.1 item 5 e os 1.792 px medidos no ar — esta em
	   `rodametria_f1_municipal_html()`. Ela fica ao lado das ressalvas, que e
	   onde moram as nuances da resposta. */
	$html .= rodametria_f1_municipal_html( $d );

	$html .= rodametria_f1_ressalva_html( $d );

	$html .= '<h2>Quem entrou, quem não entrou, e por quê</h2>';
	$html .= rodametria_f1_contas_html( $d );

	$html .= '<h2>' . esc_html( $d['rotulos']['titulo_tabela_regra'] ) . '</h2>';
	$html .= rodametria_f1_tabela_regra_html( $d );

	$html .= '<h2>' . esc_html( $d['rotulos']['titulo_tabela_banco'] ) . '</h2>';
	$html .= rodametria_f1_tabela_banco_html( $d );

	/* A F1 E A UNICA DAS SETE QUE IMPRIME ESTA SECAO COMO <h2> A MAO, e por isso
	   ela marca no proprio lugar: quem emite a secao e quem a registra, e o
	   credito do rodape le o registro (04/12/2026). As outras seis passam por
	   `rodametria_casca_dobra()`, que marca sozinha. */
	rodametria_casca_como_sabemos_servido( true );
	$html .= '<h2>Como sabemos</h2>';
	$html .= rodametria_f1_dobras_html( $d );

	return $html;
}
}

/* A PRIMEIRA TELA DA HOME. Vazio = a casca imprime a home HUB de 29/10, byte
   por byte — e e isso que acontece se o banco nao chegar ou se o limiar voltar
   a `pendente`. */
add_filter( 'rodametria_home_ferramenta', function ( $html ) {
	$meu = rodametria_f1_html();

	return '' !== $meu ? $meu : $html;
} );

/* O CARTAO DA F1 SAI DA LISTA quando a F1 esta na primeira tela: cartao que
   aponta para a propria pagina em que esta e ruido, e o `VOZ.md` e literal —
   *"a ferramenta principal em cima; as OUTRAS ferramentas entram como
   cartoes"*. A remocao e por CHAVE e nao por posicao: lista que depende da
   ordem de hoje quebra calada no dia em que a F3 entrar. */
add_filter( 'rodametria_home_cartoes', function ( $cartoes ) {
	if ( ! rodametria_f1_banco() ) {
		return $cartoes;
	}
	unset( $cartoes['f1'] );

	return $cartoes;
} );

/* A DATA QUE A HOME PUBLICA — a CONTRIBUICAO da F1, e nao mais a palavra final
   (23/11/2026).

   O TEXTO QUE ESTAVA AQUI dizia: *"a prioridade 9 roda ANTES do filtro da casca,
   que a tira do banco da F2 e que devolve o que achar se `$data` ja estiver
   preenchido"* — ou seja, ele AFIRMAVA a vitoria do primeiro como desenho. E o
   desenho estava errado sobre a pergunta que o `dateModified` faz: a home nao e
   feita so da F1; ela imprime, no mesmo HTML, numeros contados do banco da F2.
   MEDIDO NO AR em 23/11: ela servia `2026-11-11` (F1) com o banco da F2 em
   `2026-11-18`, sete dias mais novo. A pagina se declarava mais velha que o
   conteudo que servia.

   AGORA A PRIORIDADE NAO DECIDE NADA — a composicao e o MAIS RECENTE
   (`rodametria_casca_data_mais_recente`), entao a ordem dos filtros deixou de
   ser um fato do qual a resposta depende. Isso e o conserto mais barato do que
   parece: regra cuja resposta depende da ORDEM em que os snippets carregam e
   regra que muda sozinha no dia em que um snippet nao ativa (20.4). */
add_filter( 'rodametria_data_da_pagina', function ( $data, $slug ) {
	if ( 'inicio' !== $slug ) {
		return $data;
	}
	$d = rodametria_f1_banco();

	return rodametria_casca_data_mais_recente( $data,
		( $d && ! empty( $d['gerado_em'] ) ) ? (string) $d['gerado_em'] : '' );
}, 9, 2 );

/* ---------------------------------------------------------------------------
 * JSON-LD — FAQPage com as perguntas que a ferramenta responde
 *
 * Ele NAO repete o WebSite nem o Organization, que sao da casca, e nao repete o
 * BreadcrumbList, que a home nao tem (16.3).
 * ------------------------------------------------------------------------- */

add_action( 'wp_head', function () {
	if ( ! rodametria_f1_na_pagina() ) {
		return;
	}
	$d = rodametria_f1_banco();
	if ( ! $d ) {
		return;
	}

	$t = array();
	foreach ( (array) $d['tabela_regra'] as $l ) {
		$t[ $l['categoria'] ] = $l;
	}

	$bike = $t['bicicleta_eletrica'];
	$auto = $t['autopropelido'];
	$ciclo = $t['ciclomotor'];

	/* AS RESPOSTAS SAO MONTADAS DOS CAMPOS DA TABELA, nunca digitadas: e o mesmo
	   dado que a tabela visivel publica, entao a camada que a IA le e a camada
	   que a pessoa le nao podem divergir. */
	$perguntas = array(
		array(
			'Quando um veículo elétrico é bicicleta elétrica?',
			'Pela Resolução Contran nº 996/2023, quando o motor auxiliar tem até '
				. $bike['potencia_w'] . ' W de potência nominal, a velocidade do motor não passa de '
				. $bike['velocidade_kmh'] . ' km/h, o veículo só funciona quando a pessoa pedala e '
				/* A FRASE NOMEIA A CATEGORIA DE QUE FALA, e isto nao e estilo
				   (11/11/2026). O campo `placa` e um PEDACO DE ORACAO que
				   concorda com o sujeito de quem o usa: na tabela da regra o
				   sujeito e a linha (`bicicleta eletrica`, feminino) e aqui era
				   `o veiculo`, masculino. A home servia, nas duas camadas,
				   *"o art. 12 diz que o veiculo nao e SUJEITA a registro"*, com
				   a resposta seguinte dizendo *"ele nao e SUJEITO"* tres linhas
				   abaixo — duas concordancias para a mesma afirmacao, medidas no
				   ar as 19h2xZ de 11/11/2026. A celula estava certa onde nasceu e
				   errada onde foi colada, e trocar a celula quebraria a tabela. */
				. 'ele não tem acelerador. Nessa categoria, o ' . $bike['artigo'] . ' diz que '
				. $bike['artigo_definido'] . ' ' . $bike['nome'] . ' ' . $bike['placa'] . '.',
		),
		array(
			'Quando é autopropelido, e o que muda em relação à bicicleta elétrica?',
			'O autopropelido tem os mesmos tetos de ' . $auto['potencia_w'] . ' W e '
				. $auto['velocidade_kmh'] . ' km/h, e a diferença é o acelerador: ele PODE ter, e a '
				. 'bicicleta elétrica não pode. A resolução também limita o tamanho dele — '
				. $auto['dimensao'] . '. Pelo ' . $auto['artigo'] . ', ele ' . $auto['placa'] . '.',
		),
		array(
			'Quando o elétrico passa a ser ciclomotor?',
			'Quando a potência nominal ou a velocidade de fábrica passam dos tetos do '
				. 'autopropelido e ainda cabem em ' . $ciclo['potencia_w'] . ' W e '
				. $ciclo['velocidade_kmh'] . ' km/h. Aí o ' . $ciclo['artigo'] . ' manda que ele '
				. 'seja ' . $ciclo['placa'] . '.',
		),
	);

	/* A PERGUNTA DO PICO — A RESPOSTA SAI DO MOLDE, E ELA NAO ERA ASSIM. Era prosa
	   escrita A MAO aqui, e foi ao ar com DOIS defeitos que a propria pagina ja
	   tinha consertado na camada visivel, medidos no JSON-LD servido em
	   06/11/2026: o quantificador `costuma` (a classe que esta ilha paga desde
	   03/11) e `0 de 14 declaram`, que e o plural que mente.
	   A CAUSA E ESTRUTURAL E VALE MAIS QUE AS DUAS FRASES: a varredura de
	   quantificador do portao de ar le o TEXTO VISIVEL, e `corpo_da_pagina()`
	   tira `<script>` antes de medir — com razao, porque ali mora CSS e JSON.
	   Entao o JSON-LD escapa dela. E ele e justamente a camada que a visao geral
	   de IA ingere: defeito ali vale MAIS do que na prosa, nao menos. E a familia
	   da 32.4-b (o comentario de CSS que nenhum portao via) um andar acima.

	   E O CONSERTO DE 06/11 DEIXOU UMA CICATRIZ QUE ESTA PASSADA MEDIU NO AR, as
	   13h4xZ de 09/11/2026: a abertura escrita a mao dizia *"Nao. A regra le a
	   potencia NOMINAL, que fica na ficha."* e o molde logo em seguida abre com
	   *"O numero grande do anuncio nao e o que a regra le: ela le a potencia
	   NOMINAL, que fica na ficha."* — a MESMA oracao, palavra por palavra, duas
	   vezes em duas frases seguidas, na camada que a IA ingere. E a 20.7 em
	   miniatura: *"duas declaracoes do mesmo fato comecam iguais e so uma sobe"*,
	   com o agravante de que aqui as duas subiram juntas, na mesma resposta.
	   A abertura ficou sendo o que ela tem de ser e o molde nao repete: um "Nao."
	   que responde a pergunta, e a explicacao vindo de um lugar so.

	   SEM O MOLDE A PERGUNTA NAO SAI. A frase do pico devolve string vazia quando
	   falta o titulo literal ou a contagem, e "Nao." sozinho nao e resposta —
	   pergunta de `FAQPage` com resposta de uma palavra e pior do que pergunta
	   que nao existe. */
	$pico = rodametria_f1_frase_do_pico( $d );
	if ( '' !== $pico ) {
		$perguntas[] = array(
			'A potência de pico do anúncio serve para classificar?',
			'Não. ' . $pico,
		);
	}

	$perguntas[] = array(
		'Essa resolução diz se precisa de CNH?',
		(string) $d['frases_molde']['habilitacao_pendente'],
	);

	/* A PERGUNTA DOS TRES NUMEROS — e ela le a MESMA lista que a dobra da pagina
	   le, pela 32.4-c. A pergunta em si tambem e MONTADA: os dois numeros dela
	   saem do limiar lido e da constante de terceiro, nunca digitados aqui. Sem
	   os dois a pergunta nao entra — pergunta com um numero so nao e a pergunta
	   que a pessoa faz. */
	$tres = rodametria_f1_frases_dos_numeros( $d );
	$circula = isset( $d['constantes_usadas']['numero-que-circula-como-limite-nacional']['valor'] )
		? $d['constantes_usadas']['numero-que-circula-como-limite-nacional']['valor']
		: null;
	$lim_tela = isset( $d['limiares_tela'] ) ? (array) $d['limiares_tela'] : array();
	if ( $tres && is_array( $circula ) && ! empty( $circula['potencia_w'] )
		&& ! empty( $lim_tela['LIMIAR_AUTOPROP_W'] ) ) {
		$perguntas[] = array(
			'O limite é ' . rodametria_f1_numero( $circula['potencia_w'] ) . ' W ou '
				. $lim_tela['LIMIAR_AUTOPROP_W'] . ' W?',
			implode( ' ', $tres ),
		);
	}

	$itens = array();
	foreach ( $perguntas as $p ) {
		$itens[] = array(
			'@type'          => 'Question',
			'name'           => $p[0],
			'acceptedAnswer' => array( '@type' => 'Answer', 'text' => $p[1] ),
		);
	}

	$dados = array(
		'@context'   => 'https://schema.org',
		'@type'      => 'FAQPage',
		'mainEntity' => $itens,
	);

	echo "\n" . '<script type="application/ld+json" id="rodametria-f1-faq">'
		. wp_json_encode( $dados, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES )
		. '</script>' . "\n";
}, 20 );

/* ---------------------------------------------------------------------------
 * JSON-LD — `WebApplication` (seção 5.3 do ARQUIPELAGO.md), 08/12/2026
 *
 * POR QUE ELE NASCE SÓ AGORA, medido no ar às 10h2xZ de 08/12/2026 nas 12 URLs
 * do `wp-sitemap.xml` e não lido no código: a 5.3 lista, letra por letra,
 * *"`WebApplication` na ferramenta"* entre as marcações de primeira classe, e
 * esta ilha servia ZERO ocorrência dela nas três ferramentas — a home (esta F1),
 * a F2 e a F3. As TRÊS ilhas irmãs servem: `aquametria` em 7 arquivos PHP,
 * `robometria` em 5, `clubedomosaico` em 4. E a dívida não é de leitura do
 * contrato: a própria `dados/especificacao-calculadoras.md` desta ilha, escrita
 * no bloco 2 em 28/10/2026, promete na seção de visibilidade em IA
 * *"`WebApplication` em cada ferramenta"*. A promessa tem 41 dias e nunca foi
 * cumprida. É a família da dívida de molde que o Pente Fino vem achando: campo
 * que as irmãs têm e a ilha nova não herdou.
 *
 * O QUE ISSO VALE, e não é enfeite: a 5 inteira existe porque calculadora que
 * calcula em JavaScript mostra a um modelo de linguagem um FORMULÁRIO VAZIO. O
 * `FAQPage` acima e a tabela pré-renderizada já cobrem *as respostas*; o que
 * faltava era a entidade dizendo QUE ISTO É UMA FERRAMENTA, o que ela recebe e o
 * que ela devolve.
 *
 * TODO NÚMERO E TODO NOME SAEM DO BANCO, nunca digitados aqui — é a regra que
 * esta ilha mais paga quando esquece. As categorias e a contagem delas saem de
 * `tabela_regra` com o nome de `nome_da_categoria`; as entradas saem de
 * `rotulos`; e a oração sobre CNH é a frase do molde que a PRÓPRIA PÁGINA serve
 * (`frases_molde.habilitacao_pendente`), escolhida pelo booleano
 * `habilitacao_respondida` — porque a camada que a IA ingere e a camada que a
 * pessoa lê não podem divergir, e essa é justamente a afirmação que esta ilha
 * não pode fazer (a resolução não tem artigo sobre habilitação).
 * ------------------------------------------------------------------------- */

add_action( 'wp_head', function () {
	if ( ! rodametria_f1_na_pagina() ) {
		return;
	}
	$d = rodametria_f1_banco();
	if ( ! $d ) {
		return;
	}
	if ( ! function_exists( 'rodametria_casca_lista' ) ) {
		return;
	}

	$url = home_url( '/' );

	/* AS CATEGORIAS, CONTADAS E NOMEADAS PELO BANCO. */
	$categorias = array();
	foreach ( (array) $d['tabela_regra'] as $l ) {
		$c = isset( $l['categoria'] ) ? (string) $l['categoria'] : '';
		if ( '' === $c ) {
			continue;
		}
		$categorias[] = isset( $d['nome_da_categoria'][ $c ] )
			? (string) $d['nome_da_categoria'][ $c ] : $c;
	}

	/* AS ENTRADAS, PELO RÓTULO QUE O FORMULÁRIO SERVE. O município fica fora: ele
	   é opcional no formulário e a camada municipal desta ilha está pendente (os
	   quatro atos de prefeitura seguem atrás da parede de egresso), então
	   anunciá-lo como entrada seria prometer o que a conta não usa. */
	$entradas = array();
	foreach ( array( 'potencia_nominal_w', 'velocidade_max_kmh', 'acelerador' ) as $campo ) {
		if ( ! empty( $d['rotulos'][ $campo ] ) ) {
			$entradas[] = (string) $d['rotulos'][ $campo ];
		}
	}

	/* SEM CATEGORIA OU SEM ENTRADA A MARCAÇÃO NÃO SAI. `WebApplication` com
	   `description` genérica diz menos do que `WebApplication` ausente, e é a
	   mesma régua que o `FAQPage` acima aplica à pergunta do pico. */
	if ( ! $categorias || ! $entradas ) {
		return;
	}

	/* A CLÁUSULA DAS ENTRADAS VAI EM PROSA E OS RÓTULOS VÃO NO `featureList`, e
	   esta divisão foi medida antes de ir ao ar. A primeira versão enfiava os
	   rótulos do formulário dentro da frase e saía assim: *"a partir de Potência
	   nominal (W), Velocidade máxima de fábrica (km/h) e Tem acelerador?"* — três
	   maiúsculas no meio da oração e uma INTERROGAÇÃO no meio de uma afirmação.
	   Rótulo de campo é rótulo de campo; `featureList` é o lugar dele, literal,
	   como o formulário o serve. O que vai na prosa é a mesma coisa dita como
	   quem fala.
	   E A SAÍDA SE CHAMA "LINHA DA TABELA DA REGRA" E NÃO "CATEGORIA DA
	   RESOLUÇÃO": a quarta linha é `acima do ciclomotor`, que a resolução
	   decide pelo art. 2º, §§ 6º e 7º SEM dizer se é motocicleta, motoneta ou
	   triciclo — o próprio campo `placa` dela diz *"conforme o caso — e a
	   resolução não diz qual"*. Chamar as quatro de "categorias da 996/2023"
	   prometeria uma classificação que a quarta linha recusa a dar. */
	$desc = sprintf(
		'Classifica um veículo elétrico pela Resolução Contran nº 996/2023: lê a potência '
			. 'nominal em watts, a velocidade máxima de fábrica em km/h e se o veículo tem '
			. 'acelerador, e devolve uma das %d linhas da tabela da regra (%s) com o artigo que '
			. 'a decide e o que ela exige de placa e registro.',
		count( $categorias ),
		rodametria_casca_lista( $categorias )
	);
	if ( empty( $d['habilitacao_respondida'] )
		&& ! empty( $d['frases_molde']['habilitacao_pendente'] ) ) {
		$desc .= ' ' . (string) $d['frases_molde']['habilitacao_pendente'];
	}

	$app = array(
		'@context'            => 'https://schema.org',
		'@type'               => 'WebApplication',
		'@id'                 => $url . '#ferramenta',
		'name'                => rodametria_casca_titulo_do_slug( 'inicio' ),
		'url'                 => $url,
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

	echo "\n" . '<script type="application/ld+json" id="rodametria-f1-ferramenta">'
		. wp_json_encode( $app, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES )
		. '</script>' . "\n";
}, 20 );

/* ---------------------------------------------------------------------------
 * O JS DO RODAPE — ele PREENCHE MOLDE e DECIDE a arvore; nunca escreve frase
 *
 * A arvore esta escrita DUAS VEZES de proposito, e isto e a secao 8 e nao
 * descuido: a decisao e o que se escreve duas vezes, porque e ali que a
 * divergencia ensina algo. O que NAO se escreve duas vezes e o FATO EXTERNO —
 * os limiares e os moldes viajam inteiros, de um lugar so, no pacote abaixo.
 *
 * E A DIVERGENCIA E MEDIDA, nao prometida: `ferramentas/teste-f1-arvore.mjs`
 * extrai a funcao `categoria()` deste arquivo, escreve uma TERCEIRA arvore em
 * JavaScript e compara as duas sobre a grade dos limiares ficticios — a mesma
 * grade que `ferramentas/teste-f1.py` usa contra `regras/f1.py`.
 * ------------------------------------------------------------------------- */

add_action( 'wp_footer', function () {
	if ( ! rodametria_f1_na_pagina() ) {
		return;
	}
	$d = rodametria_f1_banco();
	if ( ! $d ) {
		return;
	}

	$pacote = array(
		'limiares'    => $d['limiares'],
		'moldes'      => $d['frases_molde'],
		'curtos'      => array(
			'bicicleta_eletrica'  => 'bicicleta elétrica',
			'autopropelido'       => 'autopropelido',
			'ciclomotor'          => 'ciclomotor',
			'acima_do_ciclomotor' => 'acima do ciclomotor',
		),
		'consequencias' => isset( $d['constantes_usadas']['consequencias-por-categoria-contran-996-2023']['valor'] )
			? $d['constantes_usadas']['consequencias-por-categoria-contran-996-2023']['valor']
			: array(),
		'habilitacao' => ! empty( $d['habilitacao_respondida'] ),
		'assistenciaPe' => isset( $d['constantes_usadas']['assistencia-a-pe-contran-996-2023']['valor'] )
			? $d['constantes_usadas']['assistencia-a-pe-contran-996-2023']['valor'] : null,
		'alteracao'   => isset( $d['constantes_usadas']['alteracao-pos-compra-caso-medido']['valor'] )
			? $d['constantes_usadas']['alteracao-pos-compra-caso-medido']['valor'] : null,
		'tituloPico'  => isset( $d['constantes_usadas']['watt-sem-rotulo-no-titulo-caso-medido']['valor'] )
			? $d['constantes_usadas']['watt-sem-rotulo-no-titulo-caso-medido']['valor'] : null,
		'contagem'    => isset( $d['contagem_de_fichas'] ) ? $d['contagem_de_fichas'] : null,
		'municipios'  => rodametria_f1_municipios_para_o_js(),
		/* O PISO DA 25.2 DAS QUATRO CATEGORIAS, JA RESOLVIDO PELA MESMA FUNCAO
		   QUE O PHP USA (25/11/2026). O navegador nao reimplementa a escolha: ele
		   recebe, por categoria, o destino e a frase prontos. Mandar o mapa cru e
		   deixar o JS montar a frase seria a segunda metade escrevendo texto de
		   tela — a cicatriz que a frase de abertura deste mesmo bloco pagou. */
		'piso'        => rodametria_f1_piso_para_o_js( $d ),
		/* O MUNDO DA RECUSA tem frase propria e nenhum destino: sem categoria nao
		   ha prateleira, e escolher uma por quem nao tem resposta seria escolher o
		   veiculo por ela. */
		'pisoSemCategoria' => isset( $d['frases_molde']['piso_sem_categoria'] )
			? (string) $d['frases_molde']['piso_sem_categoria'] : '',
		'pisoSemPrateleira' => isset( $d['frases_molde']['piso_sem_prateleira'] )
			? (string) $d['frases_molde']['piso_sem_prateleira'] : '',
		/* O MUNDO DA RECUSA — categoria nenhuma na tela — nao tem entrada no mapa
		   de prateleiras, entao o rotulo dele vem solto, e tambem da casca. */
		'atalhoSemCategoria' => rodametria_casca_rotulo_do_atalho(
			isset( $d['compra']['vitrine'] ) ? (array) $d['compra']['vitrine'] : array(),
			array() ),
	);
	?>
<?php rodametria_casca_abrir_roteiro(); ?>
(function(){
  var D = <?php echo wp_json_encode( $pacote, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES ); ?>;
  var form = document.querySelector('[data-rdm-f1-form]');
  var caixa = document.querySelector('[data-rdm-f1-caixa]');
  var blocoMun = document.querySelector('[data-rdm-f1-municipal]');
  var blocoRes = document.querySelector('[data-rdm-f1-ressalva]');
  /* O PISO DA 25.2 (25/11/2026): a frase e o paragrafo do link, os dois impressos
     pela casca. O JS NAO remonta o componente — ele troca o no de texto e o
     `href`, que e a mesma disciplina da caixa do veredito logo abaixo. */
  var pisoFrase = document.querySelector('[data-rdm-piso-frase]');
  var pisoBloco = document.querySelector('[data-rdm-piso]');
  var pisoLink = document.querySelector('[data-rdm-piso-link]');
  var pisoComissao = document.querySelector('[data-rdm-piso-comissao]');
  /* O BOTAO DA BARRA FIXA (25/11/2026): ele promete o que o bloco de compra
     SERVE, e o que o bloco serve muda com a prateleira da categoria. */
  var barraAtalho = document.querySelector('[data-rdm-barra-atalho]');
  if (!form || !caixa) { return; }

  function num(x){
    var s = String(Math.round(x));
    return s.replace(/\B(?=(\d{3})+(?!\d))/g, '.');
  }
  function preencher(molde, vals){
    return molde.replace(/\{(\w+)\}/g, function(_, k){
      return (k in vals) ? vals[k] : '{' + k + '}';
    });
  }
  function lim(nome){ return parseFloat(D.limiares[nome]); }

  /* A ARVORE, ESCRITA AQUI PELA SEGUNDA VEZ (secao 8). Ela nao le numero
     nenhum escrito neste arquivo: `lim()` vai ao pacote, que vem da constante. */
  function categoria(w, kmh, acel){
    if (!(w > 0) || !(kmh > 0)) { return null; }
    if (acel !== 'manual' && acel !== 'so_pedal_assistido') { return null; }
    if (acel === 'so_pedal_assistido'
        && w <= lim('LIMIAR_BIKE_W') && kmh <= lim('LIMIAR_BIKE_KMH')) {
      return 'bicicleta_eletrica';
    }
    if (w <= lim('LIMIAR_AUTOPROP_W') && kmh <= lim('LIMIAR_AUTOPROP_KMH')) {
      return 'autopropelido';
    }
    if (w <= lim('LIMIAR_CICLOMOTOR_W') && kmh <= lim('LIMIAR_CICLOMOTOR_KMH')) {
      return 'ciclomotor';
    }
    return 'acima_do_ciclomotor';
  }

  /* QUAL MOLDE DO VEREDITO, pela CAUSA do estouro — e nunca os dois ao mesmo
     tempo. O defeito que isto evita foi medido no cerebro em 06/11/2026: a
     frase dizia "1.000 W passa dos 1.000 W" ao lado da metade verdadeira. */
  function moldeDoEstouro(eW, eKmh, soW, soKmh, osDois){
    if (eW && eKmh) { return osDois; }
    return eW ? soW : soKmh;
  }

  var elW = form.querySelector('[data-rdm-f1-w]');
  var elKmh = form.querySelector('[data-rdm-f1-kmh]');
  var elMun = form.querySelector('[data-rdm-f1-mun]');

  /* A RESSALVA DO PICO, com a contagem CONTADA do banco e dois moldes por
     mundo. O molde do zero existe porque o mundo de hoje e o do zero, e "e 0
     declaram o nominal" e o plural que mente — a cicatriz que a clubedomosaico
     pagou em 12/10/2026. Sem titulo ou sem contagem a ressalva NAO SAI. */
  function ressalvaPico(){
    var c = D.contagem;
    if (!D.tituloPico || !c) { return ''; }
    var chave = c.com_nominal > 0 ? 'ressalva_pico_com_nominal' : 'ressalva_pico_nenhum_nominal';
    return preencher(D.moldes[chave], {
      titulo: D.tituloPico, colhidos: num(c.colhidos),
      sem_rotulo: num(c.sem_rotulo), com_nominal: num(c.com_nominal)
    });
  }

  function acelEscolhido(){
    var rs = form.querySelectorAll('[data-rdm-f1-acel]');
    for (var i = 0; i < rs.length; i++) { if (rs[i].checked) { return rs[i].value; } }
    return null;
  }

  function camadaMunicipal(nome){
    nome = (nome || '').trim();
    if (!nome) { return D.moldes.municipal_generica; }
    var alvo = nome.toLowerCase();
    for (var i = 0; i < D.municipios.length; i++) {
      var m = D.municipios[i];
      if (m.nome.toLowerCase() === alvo || m.id.toLowerCase() === alvo) {
        if (m.ato_lido && m.limite_kmh !== null) {
          return preencher(D.moldes.municipal_conhecido,
            {municipio: m.nome, limite_kmh: num(m.limite_kmh)});
        }
        return preencher(D.moldes.municipal_conhecido_pendente, {municipio: m.nome});
      }
    }
    return preencher(D.moldes.municipal_desconhecido, {municipio: nome});
  }

  function responder(){
    var w = parseFloat(elW.value);
    var kmh = parseFloat(elKmh.value);
    var acel = acelEscolhido();
    var cat = categoria(w, kmh, acel);

    var frases = [];
    var ressalvas = [];
    var tom = 'neutro';
    var numeroCaixa = 'sem resposta';

    if (cat === null) {
      frases.push(acel === null ? D.moldes.recusa_acelerador : D.moldes.recusa_nao_positivo);
      if (ressalvaPico()) { ressalvas.push(ressalvaPico()); }
    } else {
      numeroCaixa = D.curtos[cat];
      tom = (cat === 'ciclomotor' || cat === 'acima_do_ciclomotor') ? 'alerta' : 'verde';

      if (cat === 'bicicleta_eletrica') {
        frases.push(preencher(D.moldes.veredito_bicicleta_eletrica, {
          w: num(w), kmh: num(kmh),
          lim_w: num(lim('LIMIAR_BIKE_W')), lim_kmh: num(lim('LIMIAR_BIKE_KMH'))
        }));
      } else if (cat === 'autopropelido') {
        frases.push(preencher(D.moldes.veredito_autopropelido, {
          w: num(w), kmh: num(kmh),
          lim_w: num(lim('LIMIAR_AUTOPROP_W')), lim_kmh: num(lim('LIMIAR_AUTOPROP_KMH'))
        }));
        /* O DIVISOR E DEZ. Ele foi 100 por meia hora em 06/11/2026, nos TRES
           lugares que convertem mm para cm, e a pagina foi ao ar dizendo "7 cm
           de largura" onde a resolucao diz 70. O portao da ferramenta cobra a
           conta agora, com a regua escrita do outro lado (cm x 10 == mm). */
        ressalvas.push(preencher(D.moldes.ressalva_dimensao_autopropelido, {
          largura_cm: num(lim('LIMIAR_AUTOPROP_LARGURA_MM') / 10),
          eixos_cm: num(lim('LIMIAR_AUTOPROP_ENTRE_EIXOS_MM') / 10)
        }));
      } else if (cat === 'ciclomotor') {
        frases.push(preencher(D.moldes[moldeDoEstouro(
          w > lim('LIMIAR_AUTOPROP_W'), kmh > lim('LIMIAR_AUTOPROP_KMH'),
          'veredito_ciclomotor_por_potencia', 'veredito_ciclomotor_por_velocidade',
          'veredito_ciclomotor_por_dois')], {
          w: num(w), kmh: num(kmh),
          lim_autoprop_w: num(lim('LIMIAR_AUTOPROP_W')),
          lim_autoprop_kmh: num(lim('LIMIAR_AUTOPROP_KMH')),
          lim_w: num(lim('LIMIAR_CICLOMOTOR_W')), lim_kmh: num(lim('LIMIAR_CICLOMOTOR_KMH'))
        }));
      } else {
        frases.push(preencher(D.moldes[moldeDoEstouro(
          w > lim('LIMIAR_CICLOMOTOR_W'), kmh > lim('LIMIAR_CICLOMOTOR_KMH'),
          'veredito_acima_por_potencia', 'veredito_acima_por_velocidade',
          'veredito_acima_por_dois')], {
          w: num(w), kmh: num(kmh),
          lim_w: num(lim('LIMIAR_CICLOMOTOR_W')), lim_kmh: num(lim('LIMIAR_CICLOMOTOR_KMH'))
        }));
      }

      var c = D.consequencias[cat];
      if (c) {
        var exig = c.registro_licenciamento_emplacamento;
        var chave = exig === 'nao_sujeito' ? 'placa_nao_sujeito'
          : (exig === 'exigido' ? 'placa_exigido' : 'placa_nao_decidido');
        frases.push(preencher(D.moldes[chave], {artigo: c.artigo}));
      }
      if (!D.habilitacao) { frases.push(D.moldes.habilitacao_pendente); }

      if (ressalvaPico()) { ressalvas.push(ressalvaPico()); }
      if (acel === 'manual' && D.assistenciaPe !== null
          && w <= lim('LIMIAR_BIKE_W') && kmh <= lim('LIMIAR_BIKE_KMH')) {
        ressalvas.push(preencher(D.moldes.ressalva_assistencia_a_pe,
          {kmh_pe: num(D.assistenciaPe)}));
      }
      if (D.alteracao) {
        ressalvas.push(preencher(D.moldes.ressalva_alteracao, {
          kmh_flagrado: num(D.alteracao.kmh_flagrado),
          kmh_fabrica: num(D.alteracao.kmh_fabrica)
        }));
      }
    }

    /* A CAIXA: so os nos de texto trocam, e o tom troca de classe. O markup e o
       que a casca imprimiu — o JS nao remonta componente de molde. */
    caixa.className = 'rdm-molde-caixa rdm-molde-caixa-' + tom;
    var elNum = caixa.querySelector('.rdm-molde-caixa-numero .rdm-num');
    if (elNum) { elNum.textContent = numeroCaixa; }
    var antigas = caixa.querySelectorAll('.rdm-molde-caixa-frase');
    for (var j = 0; j < antigas.length; j++) { antigas[j].remove(); }
    for (var k = 0; k < frases.length; k++) {
      var p = document.createElement('p');
      p.className = 'rdm-molde-caixa-frase';
      p.textContent = frases[k];
      caixa.appendChild(p);
    }
    var barra = document.querySelector('[data-rdm-barra-numero]');
    if (barra) { barra.textContent = numeroCaixa; }

    /* A PRATELEIRA ACOMPANHA A CATEGORIA (25/11/2026, item 1 do despacho da
       ronda de hoje). As duas saidas da 25.2-c, e a 25.2-c so conhece estas
       duas: com destino no dado, o link aparece; sem destino — e o mundo da
       RECUSA e um deles —, o link SAI DA ARVORE e a frase diz que a tela esta sem
       link de loja. `href` vazio aqui seria um botao que recarrega a home com o
       rotulo da loja do lado, a cicatriz de 30/10/2026 nesta ilha. */
    var piso = (cat !== null && D.piso) ? D.piso[cat] : null;
    if (pisoFrase) {
      pisoFrase.textContent = (piso && piso.url)
        ? piso.frase
        : (cat === null ? D.pisoSemCategoria : D.pisoSemPrateleira);
      pisoFrase.className = (piso && piso.url)
        ? 'rdm-molde-compra-piso' : 'rdm-molde-compra-piso rdm-molde-compra-piso-sem';
    }
    if (pisoBloco) {
      if (piso && piso.url) {
        pisoBloco.hidden = false;
        if (pisoLink) { pisoLink.setAttribute('href', piso.url); }
      } else {
        pisoBloco.hidden = true;
        if (pisoLink) { pisoLink.removeAttribute('href'); }
      }
    }
    /* A FRASE DA COMISSAO SAI COM O LINK: ela e a divulgacao DELE, e nao um aviso
       geral da pagina. De pe sem link na tela ela promete comissao que nao existe. */
    if (pisoComissao) { pisoComissao.hidden = !(piso && piso.url); }
    /* O ROTULO DO ATALHO ACOMPANHA O MESMO PISO. Ele nao e calculado aqui: vem
       resolvido no pacote, categoria por categoria, pela casca — e o mundo sem
       categoria tem o seu. */
    if (barraAtalho) {
      barraAtalho.textContent = (piso && piso.atalho)
        ? piso.atalho
        : D.atalhoSemCategoria;
    }

    if (blocoMun) {
      var ps = blocoMun.querySelectorAll('p');
      for (var m2 = 0; m2 < ps.length; m2++) { ps[m2].remove(); }
      var pm = document.createElement('p');
      pm.textContent = camadaMunicipal(elMun ? elMun.value : '');
      blocoMun.appendChild(pm);
    }

    if (blocoRes) {
      var pr = blocoRes.querySelectorAll('p');
      for (var n2 = 0; n2 < pr.length; n2++) { pr[n2].remove(); }
      for (var q = 0; q < ressalvas.length; q++) {
        var pp = document.createElement('p');
        pp.textContent = ressalvas[q];
        blocoRes.appendChild(pp);
      }
    }
  }

  form.addEventListener('submit', function (e) { e.preventDefault(); responder(); });
  form.addEventListener('change', responder);
  if (elMun) { elMun.addEventListener('input', responder); }
})();
<?php rodametria_casca_fechar_roteiro( 'rodametria-f1-js' ); ?>
<?php
}, 20 );

/* Os municipios que o JS precisa, com o STATUS e nunca so o numero: municipio
   com ato NAO LIDO tem frase propria, e mandar o numero dele faria o navegador
   publicar um limite que a pagina se recusa a publicar. */
if ( ! function_exists( 'rodametria_f1_municipios_para_o_js' ) ) {
function rodametria_f1_municipios_para_o_js() {
	$banco = rodametria_casca_banco( 'municipios' );
	$saida = array();
	if ( ! is_array( $banco ) || empty( $banco['registros'] ) ) {
		return $saida;
	}
	foreach ( (array) $banco['registros'] as $m ) {
		/* A CHAVE NAO SE CHAMA `publicavel`, E ISSO FOI MEDIDO NO AR: a 32.4
		   lista essa palavra entre as de bastidor, e o portao de ar a achou
		   CINCO vezes no HTML servido da home em 06/11/2026 — dentro deste
		   pacote JSON. Invisivel para o visitante e perfeitamente legivel
		   para quem le o fonte, que e o que a visao geral de IA ingere.
		   `ato_lido` diz o que o campo significa, e em portugues. */
		$ato_lido = ( isset( $m['status'] ) && 'publicavel' === $m['status'] );
		$saida[]  = array(
			'id'          => isset( $m['id'] ) ? (string) $m['id'] : '',
			'nome'        => isset( $m['nome'] ) ? (string) $m['nome'] : '',
			'ato_lido'    => $ato_lido,
			/* O NUMERO SO VIAJA COM O ATO LIDO, E A LINHA ANTERIOR DESTE ARQUIVO
			   MANDAVA O NUMERO SEMPRE — o comentario no topo desta funcao escreve
			   a regra desde 06/11/2026 ("mandar o numero dele faria o navegador
			   publicar um limite que a pagina se recusa a publicar") e o codigo a
			   quebrava na linha de baixo. O conserto de 06/11 trocou o NOME da
			   chave e deixou o NUMERO viajando: 32 dias.
			   MEDIDO NO AR EM 08/12/2026 as 16h2xZ, na home, com quebra de cache:
			   `"nome":"Rio de Janeiro","ato_lido":false,"limite_kmh":25` — e os
			   25 km/h sao exatamente o numero que a prosa da MESMA pagina gasta um
			   paragrafo recusando ("A gente nao leu o ato dessa prefeitura, entao
			   nao diz aqui qual e o limite de la"), atribuido no banco a um
			   publicador de nivel 7. O JS nunca le este campo com `ato_lido`
			   falso (`if ( m.ato_lido && m.limite_kmh !== null )`), entao o numero
			   era dado MORTO para o visitante e dado VIVO para quem le o fonte,
			   que e o que a visao geral de IA ingere (secao 5 e 32.4-b).
			   O portao que o rele no ar e `ferramentas/conferir-pacote-no-ar.py`. */
			'limite_kmh'  => ( $ato_lido && isset( $m['limite_velocidade_kmh'] ) )
				? $m['limite_velocidade_kmh']
				: null,
		);
	}

	return $saida;
}
}
