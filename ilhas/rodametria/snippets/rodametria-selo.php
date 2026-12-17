<?php
/**
 * RODAMETRIA SELO — O BLOCO QUE UMA LOJA COLA, E A PAGINA QUE O ENTREGA (bloco 6b)
 *
 * `/para-lojas/`, uma pagina, mais o SELO: um bloco de HTML sem script, sem
 * iframe e sem cor, que uma loja de mobilidade eletrica cola na pagina de
 * produto dela, com o credito para esta ilha na ultima linha.
 *
 * -------------------------------------------------------------------------
 * POR QUE ISTO EXISTE, E O NUMERO ESTA MEDIDO
 * -------------------------------------------------------------------------
 * A 14.7 do ARQUIPELAGO.md diz que "a prospecao do widget em lojas e a UNICA
 * alavanca de link do projeto e por isso vale mais no comeco do que no fim:
 * backlink e o que faz o robo voltar", e a 12.1 repete a mesma frase na lista
 * do que a leitura semanal nao pode fazer. O bloco 6 desta ilha entregou em
 * 02/11/2026 a LISTA de prospeccao (dez candidatos, um de prioridade 1, em
 * `dados/prospeccao-widget.json`) — e o widget que aquela lista prospectava
 * NUNCA EXISTIU. Medido em 04/12/2026 varrendo a pasta da ilha: `widget`
 * aparecia em seis arquivos, e nenhum deles era codigo de selo.
 *
 * -------------------------------------------------------------------------
 * 0-b. DE ONDE SAI O `dateModified` DESTA PAGINA — A ESCOLHA, A CAUSA E O CUSTO
 *      (17/12/2026, 16h4xZ, fechando o despacho NORMAL aberto as 14h0xZ)
 * -------------------------------------------------------------------------
 * O DEFEITO MEDIDO, e ele tem duas metades. As 14h3xZ a recoleta do dia rodou os
 * tres geradores e `f1-respostas.json` mudou UMA linha — o proprio selo, de
 * 08/12 para 17/12 — sem uma resposta mudar. Esta pagina foi ao ar dizendo ao
 * Google `dateModified: 2026-12-17` com o corpo de 08/12, porque o filtro daqui
 * pendurava o `gerado_em` do banco INTEIRO da F1. A primeira metade (o selo
 * andando com o arquivo parado) fechou no mesmo dia, em
 * `regras/selo_de_geracao.py`. **A segunda e a FORMA, e e esta.**
 *
 * ESTA PAGINA NAO E FEITA DA F1: ela e feita de `widget.json` e de DUAS fatias
 * daquele banco — `tabela_regra`, que o selo entrega linha por linha, e
 * `constantes_usadas`, de onde sai a data da leitura na fonte. Das 144 respostas
 * da F1, das frases, dos limiares de tela e do bloco de compra ela nao serve um
 * byte. Com o selo do banco inteiro, no dia em que a F1 muda UMA resposta esta
 * pagina volta a afirmar que mudou sem mudar.
 *
 * O DESPACHO OFERECIA DUAS SAIDAS E A ESCOLHIDA E UMA TERCEIRA, com o custo das
 * tres na mesa:
 *
 *   (a) tirar a data do CODIGO que renderiza (`datas-de-codigo`), como a
 *       robometria faz desde 16/09/2026. RECUSADA: a **20.15** manda publicar a
 *       MAIS RECENTE entre as datas dos bancos de que a pagina e feita E a do
 *       codigo — tirar o banco da conta nao e apertar a regua, e furar a 20.15
 *       pelo outro lado. No dia em que a Resolucao Contran mudar e a tabela
 *       for regravada sem uma linha de PHP mudar, a pagina calaria sobre a
 *       unica mudanca que importa nela.
 *   (b) manter a data do banco e por essa data na PROSA. RECUSADA: ela nao
 *       conserta nada — a pagina continuaria dizendo que mudou no dia em que uma
 *       resposta da F1 mudou, so que agora tambem por escrito, na cara do
 *       leitor. Seria trocar uma afirmacao falsa escondida por uma exposta.
 *   (c) ESCOLHIDA — a contribuicao da F1 passa a ser a data da FATIA de que esta
 *       pagina e feita, gravada por `ferramentas/gerar-f1.py` em
 *       `fatias_mudaram_em` no gesto em que o banco e escrito, e lida aqui
 *       pronta. A 20.15 fica inteira: continuam sendo as datas dos bancos E a do
 *       codigo, so que o "banco" passa a ser medido no grao que a pagina
 *       consome.
 *
 * O CUSTO DE (c), e ele vai dito porque a escolha so vale com ele na mesa: o
 * campo nasce com o selo do ARQUIVO (08/12) e nao com a data em que a tabela de
 * fato mudou, que o repositorio nao guarda — e um limite SUPERIOR, nunca uma
 * medicao. A partir do primeiro gesto ele so anda quando a fatia andar, entao o
 * erro inicial nao cresce. E ele e um campo a mais para manter: fatia declarada
 * no gerador e consumida aqui, com o NOME conferido nas duas pontas pelo
 * `teste-selo-de-geracao.py`, porque nome que so uma ponta conhece quebra
 * calado.
 *
 * -------------------------------------------------------------------------
 * A DECISAO QUE MAIS IMPORTA: O SELO E HTML COLADO, NUNCA IFRAME NEM SCRIPT
 * -------------------------------------------------------------------------
 * Iframe NAO da link: o que vale para busca e um `<a href>` dentro do HTML
 * DA LOJA, e o conteudo de um iframe nao e dela. Script e a primeira coisa
 * que o editor de uma plataforma de loja remove, e selo que depende dele
 * chega quebrado sem ninguem ver. Entao o selo e texto: ele sobrevive ao
 * copiar e colar, aparece igual em qualquer tela, nao pesa na pagina de quem
 * colou e e rastreavel ali como conteudo dela.
 *
 * E O SELO NAO LEVA UM `&`, de proposito — a cicatriz da secao 8 (o
 * E-comercial duplo dentro de `<script>` que derrubou cinco calculadoras da
 * Aquametria) e a familia inteira do `&#038;`. Sem `&` no markup e sem query
 * no link do credito, essa classe de defeito nao tem por onde entrar, nem
 * aqui nem na pagina da loja. O portao de ar cobra isso com uma afirmacao
 * propria.
 *
 * -------------------------------------------------------------------------
 * A ANCORA DO CREDITO E O ENDERECO, E ISSO E REGRA E NAO MODESTIA
 * -------------------------------------------------------------------------
 * A mesma 14.7 que manda buscar o link proibe o jeito errado de busca-lo:
 * "nada de link pago, PBN ou troca em escala — a penalizacao custa mais do
 * que o ganho". Selo distribuido com ancora de CONSULTA, repetida em muitas
 * lojas, e esquema de link com outra roupa. Ancora de MARCA num bloco util e
 * de graca e o caso normal e defensavel. A ancora sai de
 * `selo.credito_ancora` do dado declarado, nunca daqui.
 *
 * -------------------------------------------------------------------------
 * O MARKUP E MONTADO DE `f1-respostas.json`, QUE E A FONTE DA HOME
 * -------------------------------------------------------------------------
 * `tabela_regra` daquele arquivo e a tabela que a primeira pagina deste site
 * ja serve. O selo nao tem uma segunda tabela escrita a mao: se tivesse, as
 * duas comecariam iguais e so uma subiria no dia em que a resolucao mudasse
 * — a 20.7, que esta ilha paga desde 29/10. Nenhum numero deste arquivo e
 * digitado; a prosa da pagina mora em `dados/widget.json` com MOLDES, e
 * `rdm_selo_preencher()` os conta.
 *
 * -------------------------------------------------------------------------
 * O SELO NAO DECLARA COR NENHUMA
 * -------------------------------------------------------------------------
 * Cor escrita aqui seria a segunda copia dos tokens do `DESIGN.md` (22.6), e
 * numa loja de fora ela brigaria com a identidade de quem colou. O selo
 * declara so ESTRUTURA — borda, respiro, alinhamento, tamanho relativo — e
 * herda cor e letra da pagina que o recebe. Estilo INLINE e a unica forma que
 * atravessa o copiar e colar: `<style>` colado em campo de descricao de loja
 * e removido, e classe sem folha nao veste nada. E o unico lugar desta ilha
 * com estilo inline, e e porque este e o unico HTML dela que roda fora dela.
 *
 * -------------------------------------------------------------------------
 * A PAGINA MORA NA RAIZ, E A 16.1 NAO A PREVE — DITO, NAO ESCONDIDO
 * -------------------------------------------------------------------------
 * A 16.1 fecha a lista de paginas soltas na raiz em cinco: home, sobre,
 * contato, divulgacao de afiliados e privacidade; a 16.2 diz que "pagina sem
 * pai e defeito e nao publica". Esta pagina nao tem mae possivel: o silo
 * desta ilha e `/veiculos/`, que e de quem COMPRA, e por-la ali faria a malha
 * de irmas da 16.4(c) pedir link de uma pagina de lojista para paginas de
 * produto. Pela FUNCAO ela e da familia institucional — nao responde a
 * consulta nenhuma, nao tem bloco de compra, e a 21.7 tira essa familia do
 * teto de leva exatamente por isso. Fica na raiz, `no_menu` TRUE, e e o
 * RODAPE que a casca monta do mapa inteiro que lhe da os links de entrada da
 * 16.4(f), como nas outras quatro. A tensao entre a 14.7 (que manda ter o
 * selo) e a 16.1 (que nao tem onde por a pagina dele) esta escrita no
 * REGISTRO.md e no despacho, em vez de ser resolvida em silencio.
 *
 * Sem `<script>` e sem `<style>` no retorno do shortcode (secao 8): a folha
 * da PAGINA sai no `wp_footer`. O estilo do SELO e atributo, nao elemento.
 */

/* A VERSAO MORA NUMA CONSTANTE, e `atualizar-manifest.py` a casa com o campo
   `versao` do manifest. */
/* 1.1.0 (04/12/2026) — A TABELA DO SELO PASSA A ROLAR DENTRO DA PROPRIA CAIXA.
   Medido no navegador desta nuvem, na pagina SERVIDA, antes de qualquer pessoa de
   fora abrir: a 375 px `/para-lojas/` tinha 120 px de rolagem horizontal, e a
   causa era a tabela do selo com largura minima de 435 px. O portao de pixel desta
   ilha (`conferir-32-5-no-navegador.mjs`, linha da `rolagem_h`) teria pegado na
   passada seguinte — ele existe e cobra zero rolagem em toda URL do sitemap —, e o
   que esta medicao comprou foi o dia. O conserto e INLINE porque ele vale mais na
   LOJA do que aqui. */
if ( ! defined( 'RODAMETRIA_SELO_VERSAO' ) ) {
	define( 'RODAMETRIA_SELO_VERSAO', '1.2.0' );
}

add_filter( 'rodametria_versoes', function ( $v ) {
	$v['rodametria-selo'] = RODAMETRIA_SELO_VERSAO;

	return $v;
} );

if ( ! defined( 'RODAMETRIA_ID_DADOS_SELO' ) ) {
	define( 'RODAMETRIA_ID_DADOS_SELO', 'widget' );
}
if ( ! defined( 'RODAMETRIA_SELO_FATIA_F1' ) ) {
	/* O NOME DA FATIA daquele banco de que ESTA pagina e feita. A lista de chaves
	   que a compoe mora em `FATIAS`, em `ferramentas/gerar-f1.py`, e nunca aqui. */
	define( 'RODAMETRIA_SELO_FATIA_F1', 'tabela_e_constantes_da_regra' );
}
if ( ! defined( 'RODAMETRIA_ID_DADOS_F1_SELO' ) ) {
	define( 'RODAMETRIA_ID_DADOS_F1_SELO', 'f1-respostas' );
}
/* O ENDERECO DO CREDITO SAI DAQUI e nao de `home_url()`: o selo vive na pagina
   de OUTRO site, e link relativo ou link de ambiente de teste colado numa loja
   aponta para o lugar errado para sempre. Barra no fim, sem query e sem `&`. */
if ( ! defined( 'RODAMETRIA_SELO_ENDERECO' ) ) {
	define( 'RODAMETRIA_SELO_ENDERECO', 'https://rodametria.com.br/' );
}

/* ---------------------------------------------------------------------------
 * 1. AS DUAS CAMADAS
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rdm_selo_declarado' ) ) {
/** A voz. Sem ela a pagina nao existe, e e assim que deve ser. */
function rdm_selo_declarado() {
	static $d = null;
	if ( null !== $d ) {
		return $d;
	}
	$bruto = rodametria_casca_banco( RODAMETRIA_ID_DADOS_SELO );
	$d     = is_array( $bruto ) ? $bruto : array();

	return $d;
}
}

if ( ! function_exists( 'rdm_selo_f1' ) ) {
/** O banco da F1 — a MESMA fonte da tabela que a home serve. */
function rdm_selo_f1() {
	static $f = null;
	if ( null !== $f ) {
		return $f;
	}
	$bruto = rodametria_casca_banco( RODAMETRIA_ID_DADOS_F1_SELO );
	$f     = is_array( $bruto ) ? $bruto : array();

	return $f;
}
}

if ( ! function_exists( 'rdm_selo_data_da_fatia_f1' ) ) {
/**
 * A data em que a FATIA da F1 que esta pagina serve mudou pela ultima vez.
 *
 * Ela e LIDA de `fatias_mudaram_em`, gravado por `ferramentas/gerar-f1.py` no
 * gesto em que o banco e escrito. Nenhuma conta aqui: esta funcao nao sabe de
 * que chaves a fatia e feita, e e de proposito — segunda declaracao do mesmo
 * recorte comecaria igual a do gerador e so uma subiria (20.7).
 *
 * Devolve `''` quando o campo nao existe, nao e dicionario, ou nao traz esta
 * fatia. `''` e "nao sabido" e nunca "hoje".
 */
function rdm_selo_data_da_fatia_f1() {
	$f1 = rdm_selo_f1();
	if ( empty( $f1['fatias_mudaram_em'] ) || ! is_array( $f1['fatias_mudaram_em'] ) ) {
		return '';
	}
	$f = $f1['fatias_mudaram_em'];

	return ! empty( $f[ RODAMETRIA_SELO_FATIA_F1 ] )
		? (string) $f[ RODAMETRIA_SELO_FATIA_F1 ] : '';
}
}

if ( ! function_exists( 'rdm_selo_linhas' ) ) {
/** As linhas da tabela do selo, lidas de `tabela_regra` e nunca escritas aqui. */
function rdm_selo_linhas() {
	$f1 = rdm_selo_f1();
	if ( empty( $f1['tabela_regra'] ) || ! is_array( $f1['tabela_regra'] ) ) {
		return array();
	}
	$linhas = array();
	foreach ( $f1['tabela_regra'] as $l ) {
		if ( ! is_array( $l ) ) {
			continue;
		}
		foreach ( array( 'nome', 'potencia_w', 'velocidade_kmh', 'acelerador', 'placa' ) as $c ) {
			if ( ! isset( $l[ $c ] ) || '' === (string) $l[ $c ] ) {
				/* Linha incompleta NAO vira linha com buraco: a tabela inteira
				   nao sai, e a pagina diz que nao saiu. Meia tabela de regra de
				   transito e pior que nenhuma. */
				return array();
			}
		}
		$linhas[] = $l;
	}

	return $linhas;
}
}

if ( ! function_exists( 'rdm_selo_data_da_leitura' ) ) {
/** A data em que a resolucao foi lida na fonte, no formato de tela. */
function rdm_selo_data_da_leitura() {
	$f1 = rdm_selo_f1();
	$c  = isset( $f1['constantes_usadas'] ) ? $f1['constantes_usadas'] : array();
	$id = 'limiares-categoria-contran-996-2023';
	$d  = ( isset( $c[ $id ]['verificado_em'] ) ) ? (string) $c[ $id ]['verificado_em'] : '';
	if ( ! preg_match( '/^(\d{4})-(\d{2})-(\d{2})$/', $d, $m ) ) {
		return '';
	}

	return $m[3] . '/' . $m[2] . '/' . $m[1];
}
}

if ( ! function_exists( 'rdm_selo_preencher' ) ) {
/**
 * Os MOLDES da prosa declarada, preenchidos com numero CONTADO (secao 8).
 *
 * `{CATEGORIAS}` e a contagem das linhas da tabela, nunca um digito digitado:
 * no dia em que a resolucao separar outra categoria, a prosa acompanha sem
 * ninguem reescrever frase nenhuma.
 */
function rdm_selo_preencher( $texto ) {
	$texto = (string) $texto;
	$de    = array(
		'{CATEGORIAS}'      => (string) count( rdm_selo_linhas() ),
		'{DATA_DA_LEITURA}' => rdm_selo_data_da_leitura(),
	);

	return strtr( $texto, $de );
}
}

/* ---------------------------------------------------------------------------
 * 2. O SELO — UMA FONTE SO PARA O QUE A LOJA COPIA E PARA O QUE ELA VE
 *
 * A funcao devolve a cadeia. A pagina a imprime DUAS vezes: crua, como
 * amostra, e escapada, dentro do `<pre>` que a pessoa copia. Duas montagens
 * independentes seriam duas verdades (20.7), e a amostra passaria a mostrar
 * uma coisa e o codigo a entregar outra sem nenhum portao ver.
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rdm_selo_estilo' ) ) {
/** Os estilos inline do selo. So ESTRUTURA: nenhuma cor, nenhuma familia de letra. */
function rdm_selo_estilo( $parte ) {
	$e = array(
		'bloco'   => 'border:1px solid currentColor;border-radius:4px;padding:16px;'
			. 'margin:24px 0;font-size:15px;line-height:1.45',
		'titulo'  => 'margin:0 0 12px;font-size:17px;font-weight:700',
		/* O ENVOLTORIO DA TABELA, E ELE NASCEU DE UM DEFEITO MEDIDO NO NAVEGADOR
		   EM 04/12/2026, antes de ninguem de fora ver a pagina: a 375 px a pagina
		   `/para-lojas/` tinha **120 px de rolagem horizontal** e a causa era esta
		   tabela, que a `width:100%` nao encolhe porque as frases da coluna de
		   placa fixam uma largura minima de 435 px. Nenhum portao desta ilha
		   pegaria: o de ar nao mede pixel e o de console nao viu erro nenhum.
		   O CONSERTO E INLINE DE PROPOSITO, e ele vale mais na LOJA que aqui: o
		   selo entra em pagina de celular de gente que a gente nunca vai medir, e
		   folha de estilo nao viaja com o copiar e colar. Tabela que rola DENTRO
		   da propria caixa e a unica forma de ela caber em qualquer largura sem
		   cortar frase nenhuma. */
		'envoltorio' => 'overflow-x:auto;max-width:100%',
		'tabela'  => 'width:100%;border-collapse:collapse;font-size:14px',
		/* A LEGENDA E O QUE CARREGA O `TETO`, e sem ela a celula `1.000 W` debaixo
		   de `Potencia nominal` se le, numa pagina de loja, como a potencia DO
		   MODELO. A tabela da F1 na home resolve isso pela `<caption>` dela desde
		   que nasceu; o selo nasceu sem e foi corrigido na bancada, antes do ar. */
		'legenda' => 'caption-side:top;text-align:left;padding:0 0 8px;font-size:13px',
		'th'      => 'text-align:left;padding:6px 8px;border-bottom:1px solid currentColor;'
			. 'font-weight:700;vertical-align:top',
		'td'      => 'text-align:left;padding:6px 8px;border-bottom:1px solid currentColor;'
			. 'vertical-align:top',
		'credito' => 'margin:12px 0 0;font-size:13px',
	);

	return isset( $e[ $parte ] ) ? $e[ $parte ] : '';
}
}

if ( ! function_exists( 'rdm_selo_markup' ) ) {
/**
 * O bloco que a loja cola. Devolve cadeia vazia quando o banco nao chegou —
 * ausencia e sinal, nunca molde cru (20.7).
 */
function rdm_selo_markup() {
	$linhas = rdm_selo_linhas();
	$dec    = rdm_selo_declarado();
	$selo   = isset( $dec['selo'] ) ? $dec['selo'] : array();
	$data   = rdm_selo_data_da_leitura();

	if ( ! $linhas || empty( $selo['colunas'] ) || empty( $selo['credito_molde'] )
		|| empty( $selo['credito_ancora'] ) || empty( $selo['titulo_do_bloco'] )
		|| empty( $selo['legenda_da_tabela'] ) || '' === $data ) {
		return '';
	}

	$colunas = (array) $selo['colunas'];
	$nl      = "\n";

	$h  = '<div style="' . esc_attr( rdm_selo_estilo( 'bloco' ) ) . '">' . $nl;
	$h .= '  <p style="' . esc_attr( rdm_selo_estilo( 'titulo' ) ) . '">'
		. esc_html( (string) $selo['titulo_do_bloco'] ) . '</p>' . $nl;
	$h .= '  <div style="' . esc_attr( rdm_selo_estilo( 'envoltorio' ) ) . '">' . $nl;
	$h .= '  <table style="' . esc_attr( rdm_selo_estilo( 'tabela' ) ) . '">' . $nl;
	$h .= '    <caption style="' . esc_attr( rdm_selo_estilo( 'legenda' ) ) . '">'
		. esc_html( (string) $selo['legenda_da_tabela'] ) . '</caption>' . $nl;
	$h .= '    <thead>' . $nl . '      <tr>' . $nl;
	foreach ( $colunas as $c ) {
		$h .= '        <th style="' . esc_attr( rdm_selo_estilo( 'th' ) ) . '">'
			. esc_html( (string) $c ) . '</th>' . $nl;
	}
	$h .= '      </tr>' . $nl . '    </thead>' . $nl . '    <tbody>' . $nl;
	foreach ( $linhas as $l ) {
		$celulas = array(
			(string) $l['nome'],
			/* "ate" e "mais de" vem do proprio dado em `potencia_w`; o que o PHP
			   acrescenta e a UNIDADE, que e rotulo e nao numero. */
			rdm_selo_celula_de_teto( (string) $l['potencia_w'], 'W' ),
			rdm_selo_celula_de_teto( (string) $l['velocidade_kmh'], 'km/h' ),
			(string) $l['acelerador'],
			(string) $l['placa'],
		);
		$h .= '      <tr>' . $nl;
		foreach ( $celulas as $c ) {
			$h .= '        <td style="' . esc_attr( rdm_selo_estilo( 'td' ) ) . '">'
				. esc_html( $c ) . '</td>' . $nl;
		}
		$h .= '      </tr>' . $nl;
	}
	$h .= '    </tbody>' . $nl . '  </table>' . $nl;
	$h .= '  </div>' . $nl;

	$link = '<a href="' . esc_url( RODAMETRIA_SELO_ENDERECO ) . '">'
		. esc_html( (string) $selo['credito_ancora'] ) . '</a>';
	/* O credito e montado do MOLDE declarado: a frase e voz e mora no dado. */
	$credito = strtr( (string) $selo['credito_molde'], array(
		'{DATA_DA_LEITURA}' => $data,
		'{CREDITO_LINK}'    => '@@LINK@@',
	) );
	$credito = str_replace( '@@LINK@@', $link, esc_html( $credito ) );

	$h .= '  <p style="' . esc_attr( rdm_selo_estilo( 'credito' ) ) . '">' . $credito . '</p>' . $nl;
	$h .= '</div>';

	return $h;
}
}

if ( ! function_exists( 'rdm_selo_celula_de_teto' ) ) {
/**
 * A celula de um teto: o valor do dado mais a unidade.
 *
 * FUNCAO PURA de proposito (secao 8): a decisao — quando a unidade entra e
 * quando nao entra — e testavel sem WordPress e sem banco. O travessao da
 * linha "acima disso" NAO recebe unidade: "— km/h" seria unidade pendurada em
 * ausencia, que e numero de tela inventado com outra roupa.
 */
function rdm_selo_celula_de_teto( $valor, $unidade ) {
	$valor = trim( (string) $valor );
	if ( '' === $valor || '—' === $valor || '-' === $valor ) {
		return '—';
	}

	return $valor . ' ' . (string) $unidade;
}
}

/* ---------------------------------------------------------------------------
 * 3. A PAGINA NO MAPA
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rdm_selo_paginas' ) ) {
function rdm_selo_paginas() {
	$dec = rdm_selo_declarado();
	$out = array();
	foreach ( (array) ( isset( $dec['paginas'] ) ? $dec['paginas'] : array() ) as $pg ) {
		if ( empty( $pg['slug'] ) ) {
			continue;
		}
		$out[ (string) $pg['slug'] ] = $pg;
	}

	return $out;
}
}

add_filter( 'rodametria_paginas', function ( $mapa ) {
	foreach ( rdm_selo_paginas() as $slug => $pg ) {
		$mapa[ $slug ] = array(
			'nome'        => (string) $pg['nome'],
			'titulo'      => (string) $pg['titulo'],
			'tipo'        => 'institucional',
			'pai'         => null,
			'no_menu'     => true,
			'description' => (string) $pg['description'],
		);
	}

	return $mapa;
}, 40 );

if ( ! function_exists( 'rdm_selo_atual' ) ) {
/** A pagina do selo desta requisicao, ou null. */
function rdm_selo_atual() {
	$slug    = rodametria_casca_slug_atual();
	$paginas = rdm_selo_paginas();

	return isset( $paginas[ $slug ] ) ? $paginas[ $slug ] : null;
}
}

/* ---------------------------------------------------------------------------
 * 4. OS PEDACOS DA TELA
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rdm_selo_secoes_html' ) ) {
function rdm_selo_secoes_html( $secoes ) {
	$html = '';
	foreach ( (array) $secoes as $s ) {
		if ( empty( $s['titulo'] ) ) {
			continue;
		}
		$html .= '<section class="rdm-selo-secao">';
		$html .= '<h2>' . esc_html( rdm_selo_preencher( $s['titulo'] ) ) . '</h2>';
		foreach ( (array) ( isset( $s['paragrafos'] ) ? $s['paragrafos'] : array() ) as $p ) {
			$html .= '<p>' . esc_html( rdm_selo_preencher( $p ) ) . '</p>';
		}
		$html .= '</section>';
	}

	return $html;
}
}

if ( ! function_exists( 'rdm_selo_recusa_html' ) ) {
/** O bloco de recusa, marcado no markup pela regra da secao 8. */
function rdm_selo_recusa_html( $recusa ) {
	if ( empty( $recusa['itens'] ) ) {
		return '';
	}
	$html = '<section class="rdm-selo-secao rdm-selo-recusa rdm-inst-recusa">';
	$html .= '<h2>' . esc_html( rdm_selo_preencher( isset( $recusa['titulo'] ) ? $recusa['titulo'] : '' ) ) . '</h2>';
	$html .= '<ul>';
	foreach ( (array) $recusa['itens'] as $i ) {
		$html .= '<li>' . esc_html( rdm_selo_preencher( $i ) ) . '</li>';
	}
	$html .= '</ul></section>';

	return $html;
}
}

if ( ! function_exists( 'rdm_selo_dobras_html' ) ) {
function rdm_selo_dobras_html( $dobras ) {
	$html = '';
	foreach ( (array) $dobras as $d ) {
		if ( empty( $d['titulo'] ) ) {
			continue;
		}
		$corpo = '';
		foreach ( (array) ( isset( $d['paragrafos'] ) ? $d['paragrafos'] : array() ) as $p ) {
			$corpo .= '<p>' . esc_html( rdm_selo_preencher( $p ) ) . '</p>';
		}
		$html .= rodametria_casca_dobra( rdm_selo_preencher( $d['titulo'] ), $corpo );
	}

	return $html;
}
}

if ( ! function_exists( 'rdm_selo_malha_html' ) ) {
function rdm_selo_malha_html( $pagina ) {
	$html  = '<nav class="rdm-malha rdm-selo-malha" aria-label="Veja também">';
	$html .= '<h2>Veja também</h2><ul>';
	$achou = false;
	foreach ( (array) ( isset( $pagina['veja_tambem'] ) ? $pagina['veja_tambem'] : array() ) as $slug ) {
		$link = rodametria_casca_link( (string) $slug );
		if ( '' !== $link ) {
			$html .= '<li>' . $link . '</li>';
			$achou = true;
		}
	}
	$home = rodametria_casca_link( 'inicio', 'a calculadora que diz a categoria do seu elétrico' );
	if ( '' !== $home ) {
		$html .= '<li>' . $home . '</li>';
		$achou = true;
	}
	$html .= '</ul></nav>';

	return $achou ? $html : '';
}
}

if ( ! function_exists( 'rdm_selo_entrega_html' ) ) {
/**
 * A AMOSTRA E O CODIGO, as duas da MESMA cadeia.
 *
 * A amostra sai crua (e o que a loja vera) e o codigo sai dentro de
 * `<pre><code>`, escapado (e o que ela copia). Quando o selo nao monta, os
 * dois somem juntos e a pagina diz a causa — meia entrega aqui seria mandar
 * alguem colar uma tabela de regra de transito pela metade.
 */
function rdm_selo_entrega_html() {
	$markup = rdm_selo_markup();
	if ( '' === $markup ) {
		return '<section class="rdm-selo-secao"><h2>O bloco não está disponível neste momento</h2>'
			. '<p>A tabela que alimenta o bloco não chegou nesta atualização do site. '
			. 'Ela prefere não aparecer a aparecer pela metade — volte mais tarde e o bloco estará aqui.</p>'
			. '</section>';
	}

	$html  = '<section class="rdm-selo-secao rdm-selo-amostra">';
	$html .= '<h2>Como ele fica na sua página</h2>';
	$html .= '<div class="rdm-selo-moldura">' . $markup . '</div>';
	$html .= '</section>';

	$html .= '<section class="rdm-selo-secao rdm-selo-codigo">';
	$html .= '<h2>O código para copiar</h2>';
	$html .= '<pre class="rdm-selo-pre"><code>' . esc_html( $markup ) . '</code></pre>';
	$html .= '</section>';

	return $html;
}
}

/* ---------------------------------------------------------------------------
 * 5. A PAGINA
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rdm_selo_pagina_html' ) ) {
function rdm_selo_pagina_html() {
	$pagina = rdm_selo_atual();

	if ( ! $pagina ) {
		return '<div class="rdm-faixa rdm-pagina">'
			. rodametria_casca_trilha_html()
			. '<h1>Esta página está fora do ar neste momento</h1>'
			. '<p class="rdm-promessa">O texto dela não chegou nesta atualização. '
			. 'Ela prefere não dizer nada a dizer uma parte.</p>'
			. '</div>';
	}

	$html  = '<div class="rdm-faixa rdm-pagina rdm-selo">';
	$html .= rodametria_casca_trilha_html();
	$html .= '<h1>' . esc_html( rdm_selo_preencher( $pagina['h1'] ) ) . '</h1>';

	if ( ! empty( $pagina['caixa'] ) ) {
		$c     = $pagina['caixa'];
		$html .= rodametria_casca_caixa(
			rdm_selo_preencher( isset( $c['rotulo'] ) ? $c['rotulo'] : '' ),
			rdm_selo_preencher( isset( $c['numero'] ) ? $c['numero'] : '' ),
			rdm_selo_preencher( isset( $c['unidade'] ) ? $c['unidade'] : '' ),
			array_map( 'rdm_selo_preencher', (array) ( isset( $c['frases'] ) ? $c['frases'] : array() ) ),
			isset( $c['tom'] ) ? $c['tom'] : 'neutro' );
	}

	if ( ! empty( $pagina['linha_mestra'] ) ) {
		$html .= '<p class="rdm-promessa">' . esc_html( rdm_selo_preencher( $pagina['linha_mestra'] ) ) . '</p>';
	}

	/* A ENTREGA VEM ANTES DA PROSA LONGA, pela 32.2: quem chega aqui veio
	   buscar o bloco, e o bloco e a resposta desta pagina. */
	$html .= rdm_selo_entrega_html();

	$html .= rdm_selo_secoes_html( isset( $pagina['secoes'] ) ? $pagina['secoes'] : array() );
	$html .= rdm_selo_recusa_html( isset( $pagina['recusa'] ) ? $pagina['recusa'] : array() );
	$html .= rdm_selo_dobras_html( isset( $pagina['dobras'] ) ? $pagina['dobras'] : array() );
	$html .= rdm_selo_malha_html( $pagina );

	$html .= '</div>';

	return $html;
}
}

add_shortcode( 'rodametria_selo', 'rdm_selo_pagina_html' );

/* A DATA QUE ESTA PAGINA PUBLICA: a MAIS RECENTE entre o `gerado_em` da camada
   declarada e a data da FATIA da F1 de que ela e feita — nunca o `gerado_em` do
   banco inteiro da F1 (17/12/2026, 16h4xZ; o porque esta na secao 0-b do topo
   deste arquivo).

   O NOME DA FATIA E A UNICA COISA QUE VIAJA DO GERADOR PARA CA, e ele nao e
   recortado de novo aqui: quem sabe de que chaves a fatia e feita e
   `ferramentas/gerar-f1.py`, que as declara em `FATIAS` e grava a data pronta. O
   `teste-selo-de-geracao.py` confere que as duas pontas dizem a MESMA palavra.

   E A FALTA DO CAMPO NAO CAI NO `gerado_em`: banco sem a fatia nao contribui
   data nenhuma, e a pagina segue publicando a data da camada declarada e a do
   codigo. Cair no selo do banco seria voltar exatamente ao defeito — e calado,
   que e pior. `null` nao vira data, a mesma disciplina do filtro da data do
   codigo na casca. */
add_filter( 'rodametria_data_da_pagina', function ( $data, $slug ) {
	$paginas = rdm_selo_paginas();
	if ( ! isset( $paginas[ $slug ] ) ) {
		return $data;
	}
	$dec = rdm_selo_declarado();
	$d   = rodametria_casca_data_mais_recente( $data,
		( ! empty( $dec['gerado_em'] ) ) ? (string) $dec['gerado_em'] : '' );

	return rodametria_casca_data_mais_recente( $d, rdm_selo_data_da_fatia_f1() );
}, 10, 2 );

/* ---------------------------------------------------------------------------
 * 6. A FOLHA — no wp_footer, nunca no retorno do shortcode (secao 8)
 *
 * Ela veste so o que e DESTA pagina. Caixa, dobra e trilha vem da casca
 * (32.6-b); redecora-las aqui seria a 32.5-c outra vez.
 * ------------------------------------------------------------------------- */

add_action( 'wp_footer', function () {
	if ( ! rdm_selo_atual() ) {
		return;
	}
	?>
<?php rodametria_casca_abrir_folha(); ?>
/* A LARGURA DE LEITURA, igual a das institucionais. */
body.rdm .rdm-selo-secao p{max-width:62ch}
body.rdm .rdm-selo-recusa ul{max-width:62ch}
body.rdm .rdm-selo-recusa li{margin-bottom:var(--rdm-e2)}
/* A MOLDURA DA AMOSTRA: ela nao veste o selo, ela o SEPARA da pagina. O selo
   herda cor desta ilha aqui dentro, e herdara a da loja quando for colado —
   e esse e o desenho, nao um descuido. */
body.rdm .rdm-selo-moldura{border:1px dashed var(--rdm-traco);padding:var(--rdm-e3);
  border-radius:4px;background:var(--rdm-piso)}
/* O CODIGO PARA COPIAR: rolagem propria, para a pagina nao ganhar rolagem
   horizontal (a 22.x cobra zero rolagem lateral nas URLs desta ilha). */
body.rdm .rdm-selo-pre{overflow-x:auto;max-width:100%;border:1px solid var(--rdm-traco);
  border-radius:4px;padding:var(--rdm-e3);background:var(--rdm-superficie)}
body.rdm .rdm-selo-pre code{font-family:"JetBrains Mono",ui-monospace,monospace;font-size:.8125rem;line-height:1.5;
  white-space:pre}
<?php rodametria_casca_fechar_folha( 'rdm-selo-folha' ); ?>
	<?php
}, 40 );

/* ---------------------------------------------------------------------------
 * 7. INSTALACAO — pelo gancho da casca, nunca em toda requisicao
 * ------------------------------------------------------------------------- */

add_filter( 'rodametria_instalar', function ( $relato ) {
	$paginas = rdm_selo_paginas();
	if ( ! $paginas ) {
		$relato[] = 'selo: ERRO — a camada declarada nao chegou';

		return $relato;
	}
	foreach ( $paginas as $slug => $pg ) {
		$p = rodametria_casca_garantir_pagina(
			$slug,
			(string) $pg['titulo'],
			'[rodametria_selo]' );
		if ( empty( $p['id'] ) ) {
			$relato[] = 'selo/' . $slug . ': ERRO — '
				. ( isset( $p['erro'] ) ? $p['erro'] : 'sem id' );
			continue;
		}
		$relato[] = 'selo/' . $slug . ': #' . $p['id'] . ' (' . $p['slug'] . ')'
			. ( empty( $p['slug_ok'] ) ? ' — ATENCAO: slug divergente' : '' );
	}

	return $relato;
}, 40 );
