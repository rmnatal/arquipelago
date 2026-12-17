<?php
/**
 * RODAMETRIA — PAGINAS PELO NOME DO PRODUTO (secao 30 do ARQUIPELAGO.md)
 *
 * O motor da secao `/veiculos/` e das paginas de consulta de produto que nascem
 * filhas diretas dela: uma pagina por consulta de compra, slug igual a consulta.
 * Elas respondem "o que comprar quando a pessoa digita o NOME DO PRODUTO".
 *
 * -------------------------------------------------------------------------
 * POR QUE ELE E UM SNIPPET NOVO, E NAO UMA REGUA DENTRO DA F2
 * -------------------------------------------------------------------------
 * A F2 serve CONTA: ela recebe tensao e amperagem e devolve Wh e faixa de km,
 * e a camada de prova dela e a constante com fonte. Estas paginas servem
 * OFERTA DE LOJA, cuja procedencia e um anuncio datado — outra fonte, outra
 * regua de honestidade e outro prazo de validade. Juntar as duas faria a F2
 * decidir sobre dado que ela nao sabe medir, e a primeira vez que um anuncio
 * saisse do ar a calculadora cairia junto.
 *
 * -------------------------------------------------------------------------
 * AS DUAS METADES, E NENHUM NUMERO E DIGITADO AQUI
 * -------------------------------------------------------------------------
 *   - `dados/paginas-de-produto.json` e DECLARADO: titulo, description, a
 *     resposta em duas frases, o "qual escolher" e as perguntas. E a voz do
 *     `VOZ.md`, e a prosa dela traz MOLDES — {N}, {DE}, {ATE}, {MEDIANA},
 *     {DECLARAM_WATT}, {DIZEM_QUAL_WATT}, {SEM_WATT}, {LIDAS}, {RECUSADAS},
 *     {FRASE_DO_ROTULO}, {FRASE_DA_CARGA}, {DECLARAM_CARGA}, {CARGA_DE},
 *     {CARGA_ATE}, {CHAVE}, {DATA}.
 *   - `dados/vitrine-de-produto.json` e GERADO por
 *     `ferramentas/gerar-vitrine-de-produto.py`, que RECONTA tudo de
 *     `dados/anuncios-por-consulta.json` e sai com codigo 1 se discordar.
 *
 * Quem preenche os moldes e `rdm_produto_preencher()`. Preco escrito a mao na
 * frase e preco que mente na coleta seguinte, calado.
 *
 * -------------------------------------------------------------------------
 * A ORDEM DA TELA E A DA 32.2, E ELA NAO E A DA 32.1
 * -------------------------------------------------------------------------
 * Esta familia de pagina nao tem FORMULARIO, entao o teto de 700 px da 32.5 e
 * da CAIXA DE RESPOSTA e nao de um formulario que nao existe — e a 32.5-b e
 * explicita nisso ("portao que reprova pagina certa e o caminho mais curto para
 * alguem passar a ignora-lo"). De cima para baixo: trilha e H1 · caixa de
 * resposta com o numero em Mono · bloco de compra com `id="comprar"` · a
 * tabela-resumo VISIVEL, que e o que as IAs citam · a malha, tambem visivel
 * porque e alvo de link · o resto nas dobras · a barra fixa do telefone.
 *
 * -------------------------------------------------------------------------
 * O QUE A TABELA NAO TEM, E A DIFERENCA E HONESTIDADE
 * -------------------------------------------------------------------------
 * A 30.3 pede "tabela comparando os produtos". Potencia nominal, velocidade
 * maxima, acelerador e carga maxima NAO estao aqui, e nao e esquecimento: o
 * `niveis_minimos_por_campo` do esquema desta ilha exige nivel 5 ou melhor
 * nesses quatro, e titulo de anuncio e nivel 6. Entao a coluna diz o que o
 * anuncio DECLARA — "declara watt, sem dizer se e nominal ou de pico" — em vez
 * de preencher coluna tecnica com palavra tirada do titulo. A 30.2 manda
 * exatamente isso: "onde faltar, a pagina diz que falta e nao inventa".
 *
 * Sem `<script>` e sem `<style>` no retorno do shortcode (secao 8): o JSON-LD
 * sai no `wp_head` e a folha no `wp_footer`. Foi o E-comercial duplo dentro de
 * `<script>` que derrubou cinco calculadoras da Aquametria em 08/09/2026.
 *
 * 1.11.0 (12/11/2026) — A CAMADA DA MAQUINA DEIXA DE SER MENOS CUIDADOSA QUE A
 * TELA. `availability: InStock` saiu das `Offer` (ficha EXISTIR nao e estar
 * VENDENDO, e o campo nao tem onde pendurar a data da medicao) e o `price`
 * ganhou `priceSpecification.validFrom` com a data da coleta, lida do campo ISO
 * `preco_colhido_em` — a mesma fonte de onde a frase da tela e derivada. A
 * oferta virou FUNCAO NOMEADA (`rdm_produto_oferta_de_linha()`) para poder ser
 * chamada por portao sem rede, em vez de ser medida so depois do desembarque.
 *
 * 1.2.0 (02/11/2026) — A MAE ENTROU NO MOLDE, e ela estava FORA dele desde que
 * nasceu. O portao de pixel desta ilha a listava como "sem componente de molde
 * nenhum", e o preco disso nao era feio: era que os 700 px da 32.5 NUNCA a
 * julgaram — regua que nao alcanca a pagina nao a reprova, so a ignora (32.5-c).
 * Entrou a CAIXA DE RESPOSTA da 32.2, com o numero AGREGADO das filhas prontas
 * (`rdm_produto_agregado_das_prontas()`) e a prosa escolhida por mundo numa
 * funcao PURA (`rdm_produto_caixa_frases()`), mais o SEGUNDO BOTAO do cartao de
 * cada familia, que cai no `id="comprar"` da filha. O titulo do cartao nao
 * mudou um byte: a 32.3 protege ancora e link interno.
 */

/* A VERSAO MORA NUMA CONSTANTE.
   ESTE COMENTARIO AFIRMAVA, ATE 30/10/2026, que "`atualizar-manifest.py` casa
   esta constante com o campo `versao` do manifest". NAO CASA, e nunca casou:
   a palavra `versao` nao aparece uma vez em `atualizar-manifest.py` (que espelha
   sha256 e sobe a revisao, e so), e os itens de `snippets` do `manifest.json` nao
   tem campo `versao` — medido nos quatro itens. Esta constante e a do
   `rodametria-f2` sao LIDAS POR NINGUEM; a da casca e a unica viva, porque e o
   gatilho de reinstalacao dela.
   E a familia do `height:44px` morto que a 32.5-d registra: comentario que
   declara um mecanismo parece conferido e nao mede nada. A constante fica, porque
   subi-la junto com o snippet e barato e e o rastro que a Robometria pagou para
   aprender; o que sai e a frase que prometia um portao inexistente.
   E ESTE PROPRIO COMENTARIO ENVELHECEU, achado em 12/11/2026 por uma execucao que
   subiu esta constante: o portao que ele dizia inexistente FOI CONSTRUIDO em
   30/10/2026, no mesmo dia, e a frase "LIDAS POR NINGUEM" acima e FALSA desde
   entao. `atualizar-manifest.py` le a constante (`versao_do_arquivo()`) e grava
   `versao` ao lado do `sha256` de cada snippet, e `teste-versao-dos-snippets.php`
   REPROVA a divergencia — foi ele que acusou esta passada, com estas palavras:
   "subir a constante sem reespelhar e exatamente o rastro-sem-mecanismo que este
   portao existe para proibir". Comentario que corrige um comentario tambem
   envelhece, e por isso este diz a data e o nome do portao. O portao que
   faltaria esta nomeado no `REGISTRO.md` desta ilha, na entrada de 30/10/2026, com
   a decisao de NAO mexer no esquema do `manifest.json` na mesma passada que leva a
   escada da 25.2 ao ar: aquele arquivo e o contrato do Sync, e o Sync e o unico
   canal de desembarque desta ilha. (`dados/consertos.md` e da Sentinela, nao da
   Fundacao — por isso este achado nao foi escrito la.) */
/* 1.7.0 (04/11/2026) — A FILHA E A MAE DECLARAM A DATA QUE PUBLICAM, pendurada
   no filtro `rodametria_data_da_pagina` da casca (item 2 do despacho da ronda de
   04/11): a filha serve `colhido_em` da sua vitrine, o mesmo campo que a prosa
   imprime como {DATA}; a mae serve a MAIS RECENTE das datas das filhas, porque a
   pergunta que `dateModified` responde e "quando esta pagina mudou", e a mae muda
   no dia em que QUALQUER filha e recolhida. */
/* 1.14.0 (16/11/2026) — A OFERTA QUE A PROPRIA LOJA REPETE SAI DA LISTA, E A
   PRESTACAO DE CONTAS DIZ ISSO AO LEITOR. Medido em `/veiculos/moto-eletrica/`
   no dia em que a pagina nasceu: a loja `francyellenoliveira` anunciava o MESMO
   veiculo nos dois primeiros cartoes (itens 58273014613 e 58273026115, R$
   1.096,38 e R$ 1.522,76), a mediana publicada contava o mesmo anuncio duas
   vezes (R$ 5.011,38 contra os R$ 8.500,00 das tres ofertas distintas) e o nome
   do primeiro cartao comecava por `11.11`. A regra mora no coletor; o que muda
   aqui e a frase: sem ela a conta do leitor nao fecha com o tamanho da tabela. */
if ( ! defined( 'RODAMETRIA_PRODUTO_VERSAO' ) ) {
	define( 'RODAMETRIA_PRODUTO_VERSAO', '1.28.0' );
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
	$v['rodametria-produto'] = RODAMETRIA_PRODUTO_VERSAO;

	return $v;
} );
if ( ! defined( 'RODAMETRIA_PRODUTO_SECAO' ) ) {
	define( 'RODAMETRIA_PRODUTO_SECAO', 'veiculos' );
}
/* Os ids das options que o Sync grava. Eles saem de constante porque a casca
   1.0.0 digitou `f2_respostas` com sublinhado onde o manifest diz `f2-respostas`
   com hifen, e a pagina caiu no estado degradado honesto sem uma linha vermelha
   em lugar nenhum. */
if ( ! defined( 'RODAMETRIA_ID_DADOS_PRODUTO' ) ) {
	define( 'RODAMETRIA_ID_DADOS_PRODUTO', 'paginas-de-produto' );
}
if ( ! defined( 'RODAMETRIA_ID_DADOS_VITRINE' ) ) {
	define( 'RODAMETRIA_ID_DADOS_VITRINE', 'vitrine-de-produto' );
}

/* ---------------------------------------------------------------------------
 * 1. AS DUAS METADES, LIDAS DAS OPTIONS QUE O SYNC GRAVA
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rdm_produto_piso' ) ) {
/** O piso da 30.2. Mora numa funcao para a bancada poder cita-lo sem copia-lo. */
function rdm_produto_piso() {
	return 3;
}
}

if ( ! function_exists( 'rdm_produto_editorial' ) ) {
/** A camada declarada: a voz. Sem ela, nenhuma pagina existe. */
function rdm_produto_editorial() {
	static $d = null;
	if ( null !== $d ) {
		return $d;
	}
	$bruto = rodametria_casca_banco( RODAMETRIA_ID_DADOS_PRODUTO );
	$d     = is_array( $bruto ) ? $bruto : array();

	return $d;
}
}

if ( ! function_exists( 'rdm_produto_vitrine' ) ) {
/** A camada gerada: o numero e o link. */
function rdm_produto_vitrine() {
	static $v = null;
	if ( null !== $v ) {
		return $v;
	}
	$bruto = rodametria_casca_banco( RODAMETRIA_ID_DADOS_VITRINE );
	$v     = array();
	if ( is_array( $bruto ) && ! empty( $bruto['paginas'] ) && is_array( $bruto['paginas'] ) ) {
		foreach ( $bruto['paginas'] as $p ) {
			if ( ! empty( $p['id'] ) ) {
				$v[ $p['id'] ] = $p;
			}
		}
	}

	return $v;
}
}

if ( ! function_exists( 'rdm_produto_paginas_prontas' ) ) {
/**
 * As paginas que EXISTEM: tem camada declarada, tem vitrine, e a vitrine passa o
 * piso da 30.2. Esta funcao e a unica porta — menu, arvore, mae, JSON-LD e
 * instalacao saem todos dela, para nao haver duas listas que discordem.
 *
 * Pagina que perde um anuncio na coleta seguinte SAI DO AR em vez de servir uma
 * lista de dois, e `rodametria_casca_link()` faz o link da mae virar texto
 * sozinho, sem 404.
 */
function rdm_produto_paginas_prontas() {
	static $prontas = null;
	if ( null !== $prontas ) {
		return $prontas;
	}
	$ed      = rdm_produto_editorial();
	$vit     = rdm_produto_vitrine();
	$prontas = array();

	if ( empty( $ed['paginas'] ) || ! is_array( $ed['paginas'] ) ) {
		return $prontas;
	}
	foreach ( $ed['paginas'] as $p ) {
		$id = isset( $p['id'] ) ? $p['id'] : '';
		if ( '' === $id || empty( $vit[ $id ]['linhas'] ) ) {
			continue;
		}
		if ( count( $vit[ $id ]['linhas'] ) < rdm_produto_piso() ) {
			continue;
		}
		$slug = isset( $vit[ $id ]['slug'] ) ? $vit[ $id ]['slug'] : '';
		/* O slug da vitrine vem com a secao na frente (`veiculos/patinete-eletrico`)
		   porque e assim que a arvore da 16.1 o escreve; no WordPress o que vale e
		   a ultima parte, e o pai e quem monta o caminho. */
		$pedacos = explode( '/', $slug );
		$prontas[ $id ] = array(
			'id'          => $id,
			'slug'        => (string) end( $pedacos ),
			'declarado'   => $p,
			'vitrine'     => $vit[ $id ],
		);
	}

	return $prontas;
}
}

/* ---------------------------------------------------------------------------
 * 2. OS MOLDES — nenhum numero e digitado na prosa
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rdm_produto_criterio_de_ordem' ) ) {
/**
 * A FRASE DO CRITERIO DE ORDEM, LIDA DE QUEM ORDENA (item 4, 11/11/2026).
 *
 * Mesma funcao, mesmo dado e mesmo desenho de ausencia do
 * `rdm_inst_criterio_de_ordem()` das paginas institucionais: sem a frase no
 * dado, devolve o PROPRIO molde, cru, em vez de cadeia vazia — molde cru e
 * barato de ver na tela e o portao de ar o acha; frase mutilada em silencio e
 * o que custa caro (20.7).
 *
 * E A FRASE NAO E ESCRITA AQUI NEM LA: as duas camadas a LEEM de
 * `criterio_de_ordem_na_tela`, que o gerador monta da tupla que ordena. Tres
 * camadas serviam tres versoes diferentes dela antes deste conserto.
 */
function rdm_produto_criterio_de_ordem() {
	static $frase = null;
	if ( null !== $frase ) {
		return $frase;
	}
	$bruto = rodametria_casca_banco( RODAMETRIA_ID_DADOS_VITRINE );
	$frase = ( is_array( $bruto ) && ! empty( $bruto['criterio_de_ordem_na_tela'] )
		&& is_string( $bruto['criterio_de_ordem_na_tela'] ) )
		? trim( $bruto['criterio_de_ordem_na_tela'] )
		: '{CRITERIO_DE_ORDEM}';

	return $frase;
}
}

if ( ! function_exists( 'rdm_produto_preencher' ) ) {
function rdm_produto_preencher( $texto, $pagina ) {
	/* MOLDE QUE PODE VIR VAZIO EXIGE ESTA LINHA, e ela e de FORMA e nao de
	   conteudo (18/11/2026): `{FRASE_DO_MESMO_PRECO}` sai vazia no mundo sem
	   repeticao de preco, e a substituicao crua deixaria um espaco duplo no meio
	   do paragrafo e um espaco solto no fim dele — servido no HTML, que e a
	   camada que a visao geral de IA ingere (32.4-c). O colapso vale para todos
	   os moldes: `{FRASE_DO_DOBRAVEL} {FRASE_DO_PIVO}` ja vivia nesse risco. */
	$n = $pagina['vitrine']['numeros'];
	$de = array(
		'{N}'                => (string) $n['n'],
		'{DE}'               => (string) $n['de'],
		'{ATE}'              => (string) $n['ate'],
		'{MEDIANA}'          => (string) $n['mediana'],
		'{DECLARAM_WATT}'    => (string) $n['declaram_watt'],
		'{DIZEM_QUAL_WATT}'  => (string) $n['dizem_qual_watt'],
		'{SEM_WATT}'         => (string) $n['sem_watt'],
		'{LIDAS}'            => (string) $n['lidas'],
		'{RECUSADAS}'        => (string) $n['recusadas'],
		'{FRASE_DO_ROTULO}'  => (string) $n['frase_do_rotulo'],
		/* ITEM 4 DO DESPACHO DA RONDA DE 18/11/2026 — A FRASE CONTA O QUE ELA
		   CONTA. `{LOJAS}` entrou porque "7 anuncios" e "7 lojas" sao DOIS fatos
		   e a frase da faixa afirmava um so; `{FRASE_DO_MESMO_PRECO}` e a
		   contagem que explica a mediana colada no piso — em
		   `/veiculos/bicicleta-eletrica/`, SEIS dos sete anuncios custavam
		   exatamente R$ 2.299,99 e TRES deles serviam o mesmo titulo em tres
		   lojas diferentes, com a pagina dizendo "os 7 anuncios que a gente
		   conferiu" como se fossem sete observacoes independentes. A frase e
		   CONTADA no gerador (`frase_do_mesmo_preco`) e pode vir VAZIA — e o
		   mundo em que nao ha repeticao, como a pagina do patinete de hoje. */
		'{LOJAS}'            => (string) $n['lojas'],
		'{FRASE_DO_MESMO_PRECO}' => (string) $n['frase_do_mesmo_preco'],
		/* A CARGA MAXIMA DECLARADA NO TITULO — 03/11/2026. A frase e CONTADA no
		   gerador, nunca digitada na camada declarada, e a forma dela muda com o
		   mundo (zero declarando, um so, todos no mesmo numero, faixa de
		   verdade). Ela entrou porque a prosa que estava aqui afirmava o estado
		   do catalogo e a medicao a reprovou: a pagina do patinete dizia que a
		   carga "quase nunca esta no titulo" com SEIS dos DEZESSEIS anuncios
		   dela declarando. Os tres moldes de numero existem para quem quiser
		   escrever a frase de outro jeito; a frase inteira e o molde seguro. */
		'{FRASE_DA_CARGA}'   => (string) $n['frase_da_carga'],
		/* O PIVO DA F1 E O DOBRAVEL — 04/11/2026. A frase do pivo e a contagem
		   mais importante desta ilha e entrou pelo mesmo motivo que a da carga, um
		   grau acima: a camada declarada da pagina da bicicleta afirmava os DOIS
		   lados do pivo — "de pedal assistido" embaixo e "tem acelerador" em cima —
		   com ZERO dos seis anuncios declarando qualquer um dos dois, separando-os
		   por PRECO. A especificacao desta ilha proibe isso no BANCO com todas as
		   letras ("nunca cai no lado 'so pedal assistido' por omissao") e a prosa
		   fazia exatamente isso na TELA, na metade que decide se precisa de CNH. */
		'{FRASE_DO_PIVO}'     => (string) $n['frase_do_pivo'],
		'{FRASE_DO_DOBRAVEL}' => (string) $n['frase_do_dobravel'],
		/* O PAR DE ENTRADA DA F2 — 04/11/2026. Entrou porque a camada declarada
		   desta ilha mandava "olhar a tensao e a amperagem" (instrucao certa) e
		   emendava que bateria pequena em ladeira era "a RECLAMACAO MAIS COMUM de
		   quem compra sem fazer essa conta" — ranqueamento que esta ilha nunca
		   mediu, e que a lista de quantificadores dos portoes nao via porque e um
		   SUPERLATIVO e nao um quantificador. O numero que ela devia dizer: ZERO
		   dos 22 anuncios desta vitrine declara os DOIS no titulo. */
		'{FRASE_DO_PAR_DA_F2}' => (string) $n['frase_do_par_da_f2'],
		'{PAR_DA_F2_OS_DOIS}'  => (string) $n['par_da_f2_os_dois'],
		'{DECLARAM_PIVO}'     => (string) $n['declaram_pivo'],
		'{DOBRAVEIS}'         => (string) $n['dobraveis'],
		'{DECLARAM_CARGA}'   => (string) $n['declaram_carga'],
		'{CARGA_DE}'         => ( null === $n['carga_de'] ) ? '' : (string) $n['carga_de'],
		'{CARGA_ATE}'        => ( null === $n['carga_ate'] ) ? '' : (string) $n['carga_ate'],
		'{CHAVE}'            => (string) $pagina['vitrine']['chave_da_loja'],
		'{DATA}'             => (string) $pagina['vitrine']['colhido_em_br'],
		/* O CRITERIO QUE ORDENA A VITRINE — item 4 do despacho de 11/11/2026, e
		   esta era a QUARTA copia da mesma declaracao: o bloco de compra dizia
		   `A ordem e por venda medida e depois por preco`, com `venda medida`
		   dizendo que a VENDA foi medida por nos. Ela nao foi: o numero de
		   vendas vem da resposta da propria loja na busca que a gente mediu, e a
		   diferenca e exatamente a que o `VOZ.md` proibe apagar. O criterio tem
		   UM dono — a tupla `CHAVES_DE_ORDEM` de
		   ferramentas/gerar-vitrine-de-produto.py, de onde sai tambem a chave que
		   ordena de verdade — e chega aqui pelo dado. */
		'{CRITERIO_DE_ORDEM}' => rdm_produto_criterio_de_ordem(),
	);

	$cheio = str_replace( array_keys( $de ), array_values( $de ), (string) $texto );

	return trim( preg_replace( '/[ \t]{2,}/', ' ', $cheio ) );
}
}

if ( ! function_exists( 'rdm_produto_paragrafos' ) ) {
function rdm_produto_paragrafos( $lista, $pagina, $classe = '' ) {
	$html = '';
	foreach ( (array) $lista as $t ) {
		$html .= '<p' . ( '' !== $classe ? ' class="' . esc_attr( $classe ) . '"' : '' ) . '>'
			. esc_html( rdm_produto_preencher( $t, $pagina ) ) . '</p>';
	}

	return $html;
}
}

if ( ! function_exists( 'rdm_produto_sem_molde' ) ) {
/**
 * A STRING DA CAMADA DECLARADA E VERDADEIRA SEM ANUNCIO NENHUM? (20/11/2026)
 *
 * A forma do molde e a MESMA que `rdm_produto_preencher()` substitui e a mesma
 * que a trava de digito de `gerar-vitrine-de-produto.py` reconhece — `{` +
 * MAIUSCULA + maiusculas, digitos e sublinhado + `}`. Escrever uma terceira
 * forma aqui seria tres leituras do mesmo fato, e a 20.7 ja diz como isso acaba.
 *
 * Quem tem molde depende do numero da vitrine; quem nao tem, nao depende de
 * nada que a vitrine traga. E por isso que esta funcao decide, sozinha, o que a
 * pagina sem vitrine pode servir — a regua e MECANICA, nao e lista escrita a mao.
 */
function rdm_produto_sem_molde( $texto ) {
	return 0 === preg_match( '/\{[A-Z][A-Z0-9_]*\}/', (string) $texto );
}
}

if ( ! function_exists( 'rdm_produto_voz_sem_vitrine' ) ) {
/**
 * A VOZ DECLARADA QUE A PAGINA SEM VITRINE SERVE (20/11/2026).
 *
 * O DEFEITO QUE ELA EXISTE PARA FECHAR FOI MEDIDO NO AR, nao deduzido:
 * `/veiculos/moto-eletrica/`, a consulta de maior volume desta ilha, servia um
 * corpo curto, ZERO pergunta frequente e ZERO `FAQPage`, enquanto
 * `dados/paginas-de-produto.json` declarava para ela o que e e o que nao e, o
 * como sabemos e as perguntas. A voz inteira morava DENTRO do bloco que nao
 * nasce abaixo do piso da 30.2 — e e a MESMA familia do piso da busca de
 * 19/11/2026, que estava no banco e nao chegava a tela, um andar acima.
 *
 * OS CAMPOS SAIEM DO ARQUIVO (`campos_sem_vitrine`) E NAO DAQUI, pela licao que
 * esta ilha paga desde que a bancada passou a descobrir os portoes em vez de os
 * listar: lista escrita no codigo envelhece calada quando a camada declarada
 * ganha campo novo.
 *
 * AS EXCECOES SAO DECLARADAS, com ancora e motivo, em `sem_vitrine.recusadas`
 * de cada pagina — string sem molde que ainda assim pressupoe a vitrine (a
 * pergunta sobre a largura da faixa de preco numa pagina que nao publica faixa).
 * Nada sai em silencio: ou a frase e servida, ou o nome dela esta na lista.
 *
 * NAO SE CHAMA `rdm_produto_preencher()` AQUI, de proposito: ele le
 * `$pagina['vitrine']['numeros']`, que nesta pagina nao existe, e toda string
 * que sai daqui ja passou pela regua do molde. Chamar o preenchedor com uma
 * vitrine fabricada seria inventar o zero que a pagina nao tem.
 */
function rdm_produto_voz_sem_vitrine( $d ) {
	$ed     = rdm_produto_editorial();
	$campos = isset( $ed['campos_sem_vitrine'] ) ? (array) $ed['campos_sem_vitrine'] : array();

	$recusadas = array();
	if ( isset( $d['sem_vitrine']['recusadas'] ) ) {
		foreach ( (array) $d['sem_vitrine']['recusadas'] as $r ) {
			$campo  = isset( $r['campo'] ) ? (string) $r['campo'] : '';
			$ancora = isset( $r['ancora'] ) ? (string) $r['ancora'] : '';
			if ( '' !== $campo && '' !== $ancora ) {
				$recusadas[ $campo ][] = $ancora;
			}
		}
	}

	$voz = array();
	foreach ( $campos as $campo ) {
		$campo = (string) $campo;
		if ( empty( $d[ $campo ] ) || ! is_array( $d[ $campo ] ) ) {
			continue;
		}
		$fica = array();
		foreach ( $d[ $campo ] as $item ) {
			/* PERGUNTA E UM PAR, e a regua vale sobre as DUAS metades: pergunta
			   sem molde com resposta moldada iria ao ar como pergunta sem
			   resposta util. */
			if ( is_array( $item ) ) {
				if ( ! isset( $item['pergunta'] ) || ! isset( $item['resposta'] ) ) {
					continue;
				}
				$alvo = (string) $item['pergunta'] . ' ' . (string) $item['resposta'];
			} else {
				$alvo = (string) $item;
			}
			if ( ! rdm_produto_sem_molde( $alvo ) ) {
				continue;
			}
			$recusado = false;
			$lista    = isset( $recusadas[ $campo ] ) ? $recusadas[ $campo ] : array();
			foreach ( $lista as $ancora ) {
				if ( false !== strpos( $alvo, $ancora ) ) {
					$recusado = true;
					break;
				}
			}
			if ( ! $recusado ) {
				$fica[] = $item;
			}
		}
		if ( $fica ) {
			$voz[ $campo ] = $fica;
		}
	}

	return $voz;
}
}

if ( ! function_exists( 'rdm_produto_faq_mainentity' ) ) {
/**
 * O `mainEntity` do `FAQPage`, E ELE E CONSTRUIDO NUM LUGAR SO (32.4).
 *
 * A camada da maquina nasce do MESMO par que a tela imprime, ja preenchido por
 * quem o imprimiu. Duas funcoes montando `FAQPage` a partir de dois caminhos
 * comecam iguais e so uma e corrigida — e aqui a divergencia seria dado
 * estruturado afirmando o que a tela nao afirma, que e a 32.4-c ao pe da letra.
 */
function rdm_produto_faq_mainentity( $pares ) {
	$saida = array();
	foreach ( (array) $pares as $p ) {
		$saida[] = array(
			'@type'          => 'Question',
			'name'           => (string) $p['pergunta'],
			'acceptedAnswer' => array(
				'@type' => 'Answer',
				'text'  => (string) $p['resposta'],
			),
		);
	}

	return $saida;
}
}

/* ---------------------------------------------------------------------------
 * 3. O MAPA DAS PAGINAS — a secao e as filhas entram pelo filtro da casca
 * ------------------------------------------------------------------------- */

add_filter( 'rodametria_paginas', function ( $mapa ) {
	$ed = rdm_produto_editorial();
	if ( ! empty( $ed['mae'] ) ) {
		$mapa[ RODAMETRIA_PRODUTO_SECAO ] = array(
			'nome'        => (string) $ed['mae']['nome'],
			'titulo'      => (string) $ed['mae']['titulo'],
			'tipo'        => 'secao',
			'pai'         => 'inicio',
			'no_menu'     => false,
			'description' => (string) $ed['mae']['description'],
		);
	}
	foreach ( rdm_produto_paginas_prontas() as $pagina ) {
		$mapa[ $pagina['slug'] ] = array(
			'nome'        => (string) $pagina['declarado']['h1'],
			'titulo'      => (string) $pagina['declarado']['titulo'],
			'tipo'        => 'produto',
			'pai'         => RODAMETRIA_PRODUTO_SECAO,
			'no_menu'     => true,
			'description' => (string) $pagina['declarado']['description'],
		);
	}
	/* A CABECA NAO DEPENDE DA VITRINE, E ESSA SEPARACAO FOI PAGA EM 18/11/2026.
	   Este laco inteiro era alimentado SO por `paginas_prontas()`, e naquele dia
	   a `moto-eletrica` saiu da lista por perder um anuncio. Com ela saiu o
	   MAPA — e o mapa e quem da `<title>`, `meta description`, `og:title`, o
	   `pai` (logo o BreadcrumbList da 16.4) e o JSON-LD. Medido no ar: a pagina
	   degradada respondeu 200 com 891 caracteres, sem title proprio, sem
	   description, sem og, sem JSON-LD e sem breadcrumb, e `conferir-no-ar.py`
	   a reprovou em 6 afirmacoes — uma delas dizendo o custo com as palavras do
	   portao: *pagina fina gasta orcamento de rastreamento de dominio novo*.

	   O desenho da pagina degradada era so do CORPO
	   (`rdm_produto_pagina_html()`), e quem o escreveu nao viu que a casca
	   inteira entrava pela mesma porta. Entao: a vitrine decide o CORPO e o
	   MENU; a camada DECLARADA decide a cabeca. Pagina que perdeu a vitrine
	   continua sendo pagina desta ilha, com trilha e com nome. */
	foreach ( rdm_produto_declaradas_fora_da_vitrine() as $slug => $d ) {
		$mapa[ $slug ] = array(
			'nome'        => (string) $d['h1'],
			'titulo'      => (string) $d['titulo'],
			'tipo'        => 'produto',
			'pai'         => RODAMETRIA_PRODUTO_SECAO,
			/* FORA DO MENU, de proposito: o menu e a arvore da 16.1 anunciam o
			   que a ilha tem para oferecer, e hoje esta pagina nao tem vitrine.
			   A cabeca existe para quem JA esta nela ou chega por busca. */
			'no_menu'     => false,
			'description' => (string) $d['description'],
		);
	}

	return $mapa;
}, 20 );

if ( ! function_exists( 'rdm_produto_pagina_sem_vitrine_html' ) ) {
/**
 * A ANCORA DO LINK DE MIOLO PARA A F3, UMA POR FAMILIA (17/12/2026).
 *
 * ITEM 1 DO DESPACHO DA LEITURA SEMANAL DE 16/12/2026, E A BANDA DECIDE. Na
 * janela 08->14/12 o Search Console nomeou a consulta `patinete eletrico
 * suporta quantos kg` em posicao **11,0**, 3 impressoes, servida por
 * `/peso-maximo-patinete-eletrico/`. E a PRIMEIRA linha de banda 11-20 da
 * historia desta ilha, e a 12.1 e literal sobre ela: *"e a unica banda em que
 * trabalho pequeno vira pagina um. Priorize sempre esta banda antes de qualquer
 * outra"*. Dos quatro movimentos que ela lista para esta banda, o que cabe aqui
 * e o quarto: *"tres links internos de paginas irmas, com ancora igual a
 * consulta"*.
 *
 * POR QUE A ANCORA E NAO A PAGINA DE DESTINO, e isto e a metade que protege 47
 * impressoes para nao perseguir 3. A MESMA pagina esta em posicao 8,0 com 47
 * impressoes (eram 16 em 8,7), e a 12.1 proibe mexer em pagina que sobe: *"se a
 * posicao melhorou em relacao a semana passada, a pagina fica como esta por mais
 * uma semana"*. Entao o `<title>`, a `description`, o H1 e o corpo DAQUELA
 * pagina nao sao tocados por este item — o trabalho acontece INTEIRO nas irmas,
 * que e onde a 12.1 o poe.
 *
 * POR QUE TROCAR A ANCORA E NAO ACRESCENTAR UMA SEGUNDA. As tres paginas de
 * familia ja servem UM link de miolo para a F3, e a decisao de malha desta ilha,
 * escrita em 24/11/2026 em `dados/paginas-de-produto.json`
 * (`de_onde_sai_a_ancora_de_sinonimo`), proibe o segundo: *"em qualquer outra
 * pagina do silo o link seria o SEGUNDO para o mesmo destino, e o efeito disso
 * depende de como o buscador atribui ancora quando ha dois — hipotese que esta
 * nuvem nao mede, e a 30.8 desta ilha proibe construir mecanismo sobre afirmacao
 * que nao se mede"*. Logo: mesma quantidade de links, ancora nova.
 *
 * E POR QUE UMA POR FAMILIA, QUE E O ACHADO DESTA PASSADA. Medido no ar as
 * 10h3xZ de 17/12 nas 12 URLs do sitemap servido, link de miolo por link de
 * miolo: as TRES paginas de familia serviam a MESMA string —
 * `o peso maximo que o eletrico suporta` — e nenhuma das seis ancoras que
 * apontam para a F3 carregava as palavras da consulta medida. Ancora identica
 * repetida tres vezes diz ao buscador uma coisa so; tres ancoras distintas, cada
 * uma verdadeira na sua propria pagina, dizem tres. A da familia do patinete e a
 * consulta medida, palavra por palavra na ordem natural da frase; as duas irmas
 * carregam as mesmas palavras-chave (`quantos kg`, `suporta`) com o nome da
 * propria familia, porque `patinete` na pagina da bicicleta seria ancora falsa —
 * a 26 desta fabrica classifica pela funcao, e a 16.4(c) quer a consulta DAQUELA
 * pagina, nunca a de outra.
 *
 * A FUNCAO E PURA sobre o id da familia, que e o que a secao 8 manda: ela nao le
 * banco, nao le option e nao tem data dentro. Familia desconhecida cai na forma
 * generica — que e a mesma frase de antes sem o nome, nunca uma string vazia.
 */
if ( ! function_exists( 'rdm_produto_ancora_da_carga' ) ) {
function rdm_produto_ancora_da_carga( $id ) {
	$por_familia = array(
		'patinete-eletrico'  => 'quantos kg um patinete elétrico suporta',
		'bicicleta-eletrica' => 'quantos kg uma bicicleta elétrica suporta',
		'moto-eletrica'      => 'quantos kg uma moto elétrica suporta',
	);

	return isset( $por_familia[ $id ] )
		? $por_familia[ $id ]
		: 'quantos kg o elétrico suporta';
}
}

/**
 * A PAGINA QUE EXISTE E ESTA SEM VITRINE HOJE (18/11/2026).
 *
 * Ela nao inventa numero nenhum: nao ha faixa de preco, nao ha cartao e nao ha
 * tabela, porque a coleta do dia nao alcancou o piso de tres da 30.2. O que ela
 * tem e o que e verdade sem anuncio: o assunto, a causa da ausencia, e as duas
 * saidas que funcionam hoje — as irmas com vitrine e as ferramentas da ilha,
 * que respondem a partir do banco e da regra, nunca da vitrine.
 *
 * NENHUM LINK E ESCRITO AS CEGAS: todos saem de `rodametria_casca_link()`, que
 * devolve vazio quando a pagina nao existe (secao 16, contra link interno para
 * 404). Se nada existir, a lista nao e servida — lista vazia e pior que lista
 * ausente.
 */
function rdm_produto_pagina_sem_vitrine_html() {
	$slug = rodametria_casca_slug_atual();
	$d    = null;
	$ed   = rdm_produto_editorial();
	foreach ( (array) ( isset( $ed['paginas'] ) ? $ed['paginas'] : array() ) as $p ) {
		if ( isset( $p['id'] ) && (string) $p['id'] === $slug ) {
			$d = $p;
			break;
		}
	}

	$html  = '<div class="rdm-faixa rdm-pagina">';
	$html .= rodametria_casca_trilha_html();
	/* O NOME DECLARADO, e o molde cru so se a declaracao nao tiver: molde cru e
	   barato de ver na tela e o portao de ar o acha; cadeia vazia em silencio e
	   o que custa caro (20.7). */
	$html .= '<h1>' . esc_html( $d && ! empty( $d['h1'] ) ? $d['h1'] : '{H1}' ) . '</h1>';

	$html .= '<div class="rdm-caixa rdm-caixa-ausencia" role="note">';
	$html .= '<p class="rdm-promessa">A comparação de preços desta página está sem '
		. 'dados hoje.</p>';

	/* O PISO DA 25.2, E ELE E O PRIMEIRO BLOCO DA CAIXA POR UMA RAZAO DE PIXEL E
	   UMA DE HONESTIDADE (19/11/2026).
	   PIXEL: a 32.5 poe teto de 1.400 px no PRIMEIRO botao de compra a 390 px, e
	   esta e a unica saida de compra que a pagina sem vitrine tem — embaixo dos
	   quatro paragrafos e dos dois `<h2>` ela nasceria fora do teto no dia em que
	   nascesse.
	   HONESTIDADE: a frase acima acaba de dizer que a comparacao esta sem dados.
	   Deixar a pessoa nesse ponto sem nenhuma saida e o que estava no ar por tres
	   dias. O que a busca da loja devolve NAO e a comparacao desta pagina, e a
	   linha diz isso com todas as letras — ela promete a BUSCA, nunca a faixa de
	   preco que a pagina nao tem.
	   A frase nao quantifica e nao tem numero: `conferir-no-ar.py` roda a lista de
	   quantificadores sobre este corpo, e este bloco nasceu no dia seguinte ao em
	   que tres quantificadores por extenso entraram nesta mesma caixa. */
	$piso = rdm_produto_piso_sem_vitrine( $slug );
	if ( ! empty( $piso['url_busca'] ) ) {
		$html .= '<p class="rdm-caixa-piso">A loja onde esta página lê os preços '
			. 'continua com a busca aberta para esta categoria, e ela não é a '
			. 'comparação desta página: é a lista da loja, do jeito que ela vier. '
			. '<a href="' . esc_url( (string) $piso['url_busca'] ) . '"'
			. ' rel="sponsored noopener" target="_blank">'
			. esc_html( rodametria_casca_rotulo_do_piso() ) . '</a></p>';
	} else {
		/* A AUSENCIA E DITA, NUNCA MAQUIADA (20.8): `href` vazio aqui seria um
		   botao que recarrega a propria pagina com "Veja todos disponíveis aqui"
		   do lado. Sem piso no dado, a pagina diz que nao tem saida de compra
		   hoje — e o portao de ar cobra o conserto de quem o le. */
		$html .= '<p class="rdm-caixa-piso rdm-caixa-piso-sem">Esta página também está '
			. 'sem link para a loja hoje.</p>';
	}
	/* A DATA DA LEITURA NA TELA (item 3 do despacho de 23/11/2026), e ela sai do
	   MESMO campo que o `dateModified` desta pagina — `colhido_em` em
	   `nao_nasceram`, aqui no formato de leitor. Ate hoje esta pagina dizia "a
	   leitura de hoje", e "hoje" e a palavra que envelhece sozinha: ela se lia
	   igual no dia da coleta e cinco dias depois, que e a familia da secao 4
	   dentro de uma frase. SEM A DATA NO DADO, a frase volta a nao prometer data
	   nenhuma, em vez de inventar uma — e o `conferir-no-ar.py` nao aceita
	   numero de tela sem procedencia. */
	$recusada = rdm_produto_nao_nasceram();
	$recusada = isset( $recusada[ $slug ] ) ? $recusada[ $slug ] : array();
	$data_br  = isset( $recusada['colhido_em_br'] )
		? trim( (string) $recusada['colhido_em_br'] ) : '';
	/* A CAUSA DESTA CAIXA SAI DO DADO, E ATE 02/12/2026 ELA SAIA DE UM LITERAL
	   QUE O DADO DESMENTIA. A frase dizia *"a loja parou de devolver um dos
	   anuncios que sustentavam a faixa"* — e nenhuma das tres oracoes dela se
	   sustentava: a loja NAO parou de devolver (medido as 19h3xZ de 02/12, a
	   busca do degrau 1 devolveu os DOIS aposentados desta consulta entre as 20
	   primeiras, `servem 3 · entram 1`, contra UM em 30/11), nao era "um" (sao
	   dois nesta pagina), e a causa de verdade e a oposta da que a frase sugere:
	   os anuncios continuam na vitrine da loja e NAO VENDEM — um serve "O
	   produto nao existe" na ficha, o outro serve "Esgotado" —, e quem os tira
	   e a QUARENTENA desta ilha (25.11).
	   A 25.11 ja escrevia a frase certa, e com todas as letras: *"outra saiu da
	   lista depois dessa leitura: a loja mostrava o produto como esgotado — e
	   ela e honesta porque e verdade"*. Causa inventada na tela e pior que tela
	   calada, pelo mesmo argumento com que a 25.11 manda a frase existir: ela
	   ensina a desconfiar do que esta certo.
	   E SEM QUARENTENA NO DADO A FRASE NAO PROMETE CAUSA NENHUMA, do mesmo jeito
	   que ela nao promete data quando `colhido_em_br` falta: piso que nao fecha
	   por catalogo pobre nao tem culpado, e inventar um seria o defeito de hoje
	   com o sinal trocado. */
	$aposentadas = isset( $recusada['aposentadas'] ) ? (int) $recusada['aposentadas'] : 0;
	$causa_dita  = rdm_produto_causa_da_quarentena(
		isset( $recusada['aposentadas_por_causa'] ) ? $recusada['aposentadas_por_causa'] : array() );
	if ( 1 === $aposentadas ) {
		$porque = sprintf(
			'. Um dos anúncios que sustentavam a faixa saiu da lista porque não '
			. 'vende%s. A loja continua com esse anúncio no ar, e é por isso que ele '
			. 'não entra aqui — e os que sobraram não dão base para um preço de ponta '
			. 'a ponta. ',
			$causa_dita );
	} elseif ( $aposentadas > 1 ) {
		$porque = sprintf(
			'. %d dos anúncios que sustentavam a faixa saíram da lista porque não '
			. 'vendem%s. A loja continua com esses anúncios no ar, e é por isso que '
			. 'eles não entram aqui — e os que sobraram não dão base para um preço de '
			. 'ponta a ponta. ',
			$aposentadas, $causa_dita );
	} else {
		$porque = ': os anúncios que ela achou não dão base para um preço de ponta a '
			. 'ponta. ';
	}
	$html .= '<p>Esta página compara os anúncios de adulto que estão à venda agora, e '
		. 'ela só publica a faixa de preço quando a leitura do dia alcança pelo menos '
		. 'três anúncios que sirvam. '
		. ( '' === $data_br
			? 'A leitura mais recente não alcançou'
			: 'A leitura de ' . esc_html( $data_br ) . ' não alcançou' )
		. esc_html( $porque )
		. 'Preferimos não publicar faixa nenhuma '
		. 'a publicar uma que a leitura já não sustenta — o preço que você veria aqui '
		. 'seria mais velho que a loja.</p>';
	$html .= '<p>Nenhum número desta página é estimado, e nenhum preço daqui é '
		. 'calculado por nós: cada um vem do anúncio, com a data em que foi lido. '
		. 'Quando a leitura voltar a alcançar três anúncios, a comparação volta com a '
		. 'data do dia.</p>';
	$html .= '</div>';

	/* O QUE A PAGINA DIZ SEM A VITRINE, e cada frase aqui e verdade sem anuncio
	   nenhum: o que ela compara quando tem dado, por que o piso existe, e a
	   licao do watt — que e do nicho e nao da coleta do dia. Isto NAO e enchimento
	   de corpo: o portao de ar cobra 1.500 caracteres porque pagina fina gasta
	   orcamento de rastreamento, e a saida honesta para o piso e dizer mais do
	   que se sabe, nunca repetir a mesma frase em tres trajes (a cicatriz de
	   29/10/2026 nesta ilha, quando o bloco de compra dizia a mesma coisa tres
	   vezes). Zero numero e zero preco: as duas coisas que esta pagina nao tem. */
	$html .= '<h2>O que esta página compara quando tem dados</h2>';
	$html .= '<p>Quando a leitura do dia alcança o piso, esta página mostra os '
		. 'anúncios de adulto que estão à venda agora, um ao lado do outro: o título '
		. 'que a loja escreveu, o preço com a data em que foi lido, a foto do próprio '
		. 'anúncio e o que o título declara de potência, velocidade e carga máxima — e, '
		. 'o que importa mais, o que ele <em>não</em> declara. Junto vem a faixa de '
		. 'preço do dia, do mais barato ao mais caro, com o meio da faixa.</p>';
	$html .= '<p>O piso existe por uma razão de aritmética: com um anúncio só não há '
		. 'faixa de preço, há um preço; com dois, há duas pontas e nenhum meio. Abaixo '
		. 'do piso, qualquer faixa que publicássemos diria mais do que a leitura '
		. 'sustenta, e o preço de um veículo elétrico varia demais entre anúncios para '
		. 'esse tipo de atalho.</p>';
	/* ESTE BLOCO FOI REESCRITO NO MINUTO SEGUINTE AO DE NASCER, em 18/11/2026, e
	   a correcao e registro de metodo: a primeira versao dele dizia *a coisa que
	   o anuncio QUASE SEMPRE esconde*, *o numero grande COSTUMA ser a potencia
	   de pico* e *a ficha que A MAIORIA dos anuncios nao publica* — tres
	   quantificadores da lista do `conferir-no-ar.py`, e o `costuma` e nomeado
	   no proprio `VOZ.md` desta ilha como *a classe do quantificador por extenso
	   que esta ilha paga desde 03/11/2026*. Escrever prosa nova e justamente
	   quando a classe volta, e por isso este portao passou a rodar a lista de
	   quantificadores sobre o corpo que ele mesmo gera. A frase certa nao
	   quantifica: ela diz o que o titulo DECLARA e o que ele NAO declara, que e
	   verificavel anuncio por anuncio. */
	$html .= '<h2>O que o título do anúncio não diz sobre os watts</h2>';
	$html .= '<p>Um motor elétrico tem duas potências: a nominal, que ele sustenta, e '
		. 'a de pico, que ele alcança por instantes. O número de watts que aparece no '
		. 'título do anúncio não diz qual dos dois está declarando — e é a nominal que '
		. 'a Resolução Contran nº 996/2023 lê para decidir em que categoria o veículo '
		. 'cai. Quem declara qual dos dois é a ficha do fabricante, e é ela que falta '
		. 'nos anúncios que esta página colhe. É por isso que, com a vitrine no ar, a '
		. 'tabela escreve ao lado de cada anúncio se ele disse qual watt declarou, em '
		. 'vez de tratar o número do título como se fosse o nominal.</p>';

	/* A MALHA DESTA PAGINA, E ELA PASSOU A SAIR DA MESMA ROTACAO DA PAGINA
	   COMPLETA EM 23/11/2026. Antes deste dia este laco varria
	   `paginas_prontas()` — a lista de quem TEM vitrine —, e a consequencia nao
	   estava aqui: estava na PONTA DE ENTRADA. Com as duas pontas lendo listas
	   diferentes, o grafo de irmas deixa de ser circulante e a conta da 16.9(a)
	   (`entrada == saida == min(4, irmas)`) para de fechar; medido no ar em
	   23/11, a pagina degradada listava as duas irmas e NENHUMA das duas a
	   listava de volta. Uma rotacao, uma lista, as duas pontas.

	   AS FERRAMENTAS CONTINUAM AQUI e nao dependem de vitrine: elas respondem do
	   banco e da regra. E e por isso que o titulo deste bloco e o MESMO da
	   pagina completa — "Veja tambem", que e como a 16.4(c) chama o bloco de
	   irmas. O titulo anterior, "O que a Rodametria responde hoje", prometia
	   RESPOSTA, e desde hoje a lista pode trazer uma irma degradada, que e uma
	   pagina honesta sem comparacao de preco: a promessa nao caberia nas duas. */
	$itens = array();
	$no_ar = rdm_produto_paginas_no_ar();
	foreach ( rdm_produto_irmas( $slug ) as $id ) {
		if ( ! isset( $no_ar[ $id ] ) ) {
			continue;
		}
		$link = rodametria_casca_link( $no_ar[ $id ]['slug'],
			(string) $no_ar[ $id ]['consulta'] );
		if ( '' !== $link ) {
			$itens[] = $link;
		}
	}
	$ferramentas = array(
		/* A ANCORA DA F1 FALA DE CATEGORIA, E NAO DE HABILITACAO, e isto nao e
		   preciosismo de palavra: a primeira versao desta linha dizia
		   `descobrir se o elétrico precisa de CNH` e o
		   `teste-afirmacao-de-tela.py` a REPROVOU na mesma passada, com razao.
		   Esta ilha decidiu por FONTE que nao responde sobre habilitacao — a
		   Resolucao Contran no 996/2023 nao tem artigo nenhum sobre CNH; ela
		   decide categoria, placa, registro, licenciamento e capacete —, e
		   ancora que promete a resposta recusada e a familia do erro que o
		   `Especifico desta ilha` do PROMPT.md chama de grave. O h1 da home pode
		   dizer `CNH` porque ele carrega a recusa no MESMO elemento; uma ancora
		   solta nao carrega nada. */
		array( 'inicio', 'descobrir se o elétrico precisa de placa e registro' ),
		array( 'autonomia-patinete-eletrico', 'quantos km o elétrico faz de verdade' ),
		array( 'peso-maximo-patinete-eletrico', rdm_produto_ancora_da_carga( $slug ) ),
	);
	foreach ( $ferramentas as $f ) {
		$link = rodametria_casca_link( $f[0], $f[1] );
		if ( '' !== $link ) {
			$itens[] = $link;
		}
	}
	if ( $itens ) {
		$html .= '<nav class="rdm-malha" aria-label="Veja também">';
		$html .= '<h2>Veja também</h2><ul>';
		foreach ( $itens as $i ) {
			$html .= '<li>' . $i . '</li>';
		}
		$html .= '</ul></nav>';
	}

	/* A VOZ DECLARADA DESTA PAGINA, NAS MESMAS DOBRAS DA PAGINA COMPLETA
	   (20/11/2026). Ate hoje esta funcao usava a declaracao para UMA coisa — o
	   `h1` — e escrevia todo o resto a mao, enquanto o arquivo declarava, para
	   esta mesma URL, o que e e o que nao e, o como sabemos e as perguntas.
	   Medido no ar nesta manha: corpo curto, ZERO pergunta e ZERO `FAQPage`,
	   contra cinco pares em cada irma.

	   A ORDEM E A MESMA DA PAGINA COMPLETA, de proposito: a pessoa que chega
	   aqui num dia sem vitrine e volta num dia com vitrine encontra os mesmos
	   titulos nos mesmos lugares. E as dobras sao `<details>` FECHADO (32.5),
	   entao isto custa ZERO pixel acima da dobra e o texto continua inteiro no
	   HTML servido, legivel com o JavaScript desligado (22.8 e 32.3).

	   `esc_html` do item cru e NAO `rdm_produto_paragrafos()`: aquele chama o
	   preenchedor de molde, que le a vitrine que esta pagina nao tem. */
	$voz = $d ? rdm_produto_voz_sem_vitrine( $d ) : array();

	$oque = '';
	foreach ( array( 'o_que_e', 'o_que_nao_e' ) as $campo ) {
		foreach ( (array) ( isset( $voz[ $campo ] ) ? $voz[ $campo ] : array() ) as $t ) {
			$oque .= '<p>' . esc_html( (string) $t ) . '</p>';
		}
	}
	if ( '' !== $oque ) {
		$html .= rodametria_casca_dobra( 'O que é, e o que não é', $oque );
	}

	if ( ! empty( $voz['perguntas'] ) ) {
		$faq = '';
		foreach ( $voz['perguntas'] as $q ) {
			$faq .= '<h3>' . esc_html( (string) $q['pergunta'] ) . '</h3>';
			$faq .= '<p>' . esc_html( (string) $q['resposta'] ) . '</p>';
		}
		$html .= rodametria_casca_dobra( 'Perguntas frequentes', $faq );
	}

	if ( ! empty( $voz['como_sabemos'] ) ) {
		$como = '';
		foreach ( $voz['como_sabemos'] as $t ) {
			$como .= '<p>' . esc_html( (string) $t ) . '</p>';
		}
		$html .= rodametria_casca_dobra( 'Como sabemos', $como );
	}

	$html .= '</div>';

	return $html;
}
}

if ( ! function_exists( 'rdm_produto_piso_sem_vitrine' ) ) {
/**
 * O PISO DA 25.2 DA PAGINA QUE EXISTE E ESTA SEM VITRINE (19/11/2026).
 *
 * O DEFEITO QUE ELA EXISTE PARA FECHAR FOI MEDIDO NO AR, nao suposto:
 * `/veiculos/moto-eletrica/`, a consulta de 823 mil buscas/mes desta ilha,
 * passou TRES DIAS servindo a caixa de ausencia com ZERO link de loja — zero
 * cartao, zero ocorrencia de `shopee.com.br`, zero de `s.shopee`, zero de
 * `sponsored`, e os dois unicos links externos da pagina eram
 * `fonts.googleapis.com` e `fonts.gstatic.com`.
 *
 * E O PISO DELA EXISTIA, com os tres campos, no banco daquela consulta. Ele nao
 * chegava a tela por uma razao de MECANISMO e nao de dado: `piso_da_busca`
 * morava DENTRO do bloco da vitrine, e o bloco da vitrine e exatamente o que nao
 * nasce quando a coleta do dia nao alcanca o piso da 30.2. **A 25.2 chama o piso
 * de o degrau que "nunca depende de ninguem", e era justamente ele que
 * desaparecia quando ninguem anuncia** — a hora em que a pessoa mais precisa de
 * uma saida de compra era a hora em que a pagina nao tinha nenhuma.
 *
 * DE ONDE ELE VEM, e isto nao e detalhe de arrumacao: de `nao_nasceram`, NA
 * VITRINE, que e o dado PUBLICADO. `anuncios-por-consulta` tem
 * `publicar: false` no manifest, logo nao e gravado como option e
 * `rodametria_casca_banco()` devolve `null` para ele — a cicatriz que o ramo da
 * data ao lado pagou em 18/11/2026, quando a revisao 109 desembarcou e a pagina
 * continuou sem `dateModified`. O piso viaja pelo mesmo caminho da data.
 *
 * DEVOLVE `array()` quando nao houver piso com `url_busca`, e quem chama trata
 * a ausencia dizendo o que falta — nunca servindo `href` vazio, que nao e botao
 * morto e sim um botao que RECARREGA A PROPRIA PAGINA.
 */
function rdm_produto_piso_sem_vitrine( $slug ) {
	$fora = rdm_produto_declaradas_fora_da_vitrine();
	if ( ! isset( $fora[ $slug ] ) ) {
		return array();
	}
	$r = rdm_produto_nao_nasceram();
	if ( ! isset( $r[ $slug ] ) ) {
		return array();
	}
	$p = isset( $r[ $slug ]['piso_da_busca'] ) && is_array( $r[ $slug ]['piso_da_busca'] )
		? $r[ $slug ]['piso_da_busca'] : array();
	$u = isset( $p['url_busca'] ) ? trim( (string) $p['url_busca'] ) : '';

	return '' === $u ? array() : $p;
}
}

if ( ! function_exists( 'rdm_produto_nao_nasceram' ) ) {
/**
 * AS CONSULTAS QUE NAO ABRIRAM O PORTAO DA 30.2 NA COLETA DE HOJE, por `id`.
 *
 * Elas moram em `nao_nasceram`, DENTRO da vitrine, que e o dado publicado — e
 * nao em `anuncios-por-consulta`, que tem `publicar: false` no manifest e
 * portanto nao existe como option no ar. Tres coisas viajam por aqui hoje: a
 * DATA da ultima tentativa de coleta (18/11/2026), o PISO da busca da 25.2
 * (19/11/2026) e a CONSULTA, que e a ancora do link de cluster (23/11/2026).
 *
 * UMA LEITURA, UM LUGAR: o piso e a malha pediam esta mesma lista, e duas
 * leituras do mesmo campo em dois lacos sao as duas metades que um dia
 * discordam (20.7).
 */
function rdm_produto_nao_nasceram() {
	/* SEM `static`, pelo mesmo motivo escrito em `paginas_no_ar()`: cache aqui
	   impediria a bancada de fabricar mundo, e `rodametria_casca_banco()` e um
	   `get_option()`, que o WordPress ja serve do cache de objeto. */
	$vit = rodametria_casca_banco( RODAMETRIA_ID_DADOS_VITRINE );
	$r   = array();
	foreach ( (array) ( is_array( $vit ) && isset( $vit['nao_nasceram'] )
		? $vit['nao_nasceram'] : array() ) as $linha ) {
		if ( ! empty( $linha['id'] ) ) {
			$r[ (string) $linha['id'] ] = $linha;
		}
	}

	return $r;
}
}

if ( ! function_exists( 'rdm_produto_declaradas_fora_da_vitrine' ) ) {
/**
 * As paginas DECLARADAS que ja estao no ar e perderam a vitrine.
 *
 * Devolve `slug => declaracao`. As duas travas, e as duas sao para nao criar
 * link nem breadcrumb para URL que nao existe (secao 16: *link interno para URL
 * que da 404 custa mais do que link que falta*):
 *
 *   1. a pagina tem de estar FORA de `paginas_prontas()` — quem tem vitrine ja
 *      entrou no mapa com `no_menu => true`, e entrar duas vezes sobrescreveria
 *      a entrada boa pela fraca;
 *   2. a pagina tem de EXISTIR e estar publicada, medido com
 *      `rodametria_casca_url_do_slug()`, que e a mesma funcao que
 *      `rodametria_casca_link()` usa. Consulta declarada que nunca nasceu
 *      (`scooter-eletrica`, com `publicar_declarado: false`) nao entra: ela nao
 *      tem pagina, e dar-lhe cabeca poria a mae apontando para 404.
 *
 * O SLUG DA FILHA E O `id` DA DECLARACAO, e isto e medido e nao suposto: em
 * `paginas_prontas()` o slug sai da vitrine (`veiculos/<id>`, do qual a casca
 * usa o ultimo pedaco) e nas tres paginas desta ilha ele e igual ao `id`. O
 * portao `teste-cabeca-sem-vitrine.php` cobra essa igualdade nas prontas, para
 * o dia em que alguem declarar um slug diferente do id nao passar calado.
 */
function rdm_produto_declaradas_fora_da_vitrine() {
	$ed      = rdm_produto_editorial();
	$prontas = rdm_produto_paginas_prontas();
	$fora    = array();

	if ( empty( $ed['paginas'] ) || ! is_array( $ed['paginas'] ) ) {
		return $fora;
	}
	foreach ( $ed['paginas'] as $p ) {
		$id = isset( $p['id'] ) ? (string) $p['id'] : '';
		if ( '' === $id || isset( $prontas[ $id ] ) ) {
			continue;
		}
		if ( '' === rodametria_casca_url_do_slug( $id ) ) {
			continue;
		}
		$fora[ $id ] = $p;
	}

	return $fora;
}
}

if ( ! function_exists( 'rdm_produto_paginas_no_ar' ) ) {
/**
 * TODA PAGINA DE FAMILIA QUE ESTA NO AR — a de vitrine E a degradada —, na
 * ORDEM da camada declarada, e ela e a UNICA porta do cluster da 16.4 (23/11/2026).
 *
 * O DEFEITO QUE ELA EXISTE PARA FECHAR FOI MEDIDO NO AR, nao deduzido. Em
 * 23/11/2026, no HTML servido das 11 URLs e dentro do `<main>`,
 * `/veiculos/moto-eletrica/` — a consulta de 823 mil buscas/mes, a de MAIOR
 * volume do nicho — recebia **ZERO** link de entrada de miolo, contra os 2 que a
 * 16.4(f) exige: a mae `/veiculos/` servia 6 links de miolo e nenhum era o dela,
 * e as duas irmas listavam uma a outra e nunca a moto. A moto, ao contrario,
 * listava as duas — o grafo estava de UM LADO SO, que e exatamente o que a
 * 16.9(a) manda nao acontecer. As outras dez recebiam de 3 a 10.
 *
 * A CAUSA E DE MECANISMO E E A MESMA DA 25.2-c: a listagem de filhas da mae e o
 * bloco "Veja tambem" nasciam de `rdm_produto_paginas_prontas()`, que e a lista
 * de quem TEM VITRINE — e a pagina degradada esta ausente dela POR DEFINICAO.
 * A 25.2-c nomeou esta mesma fonte para o LINK DE COMPRA, e aquilo foi
 * consertado em 19/11; o que ninguem havia medido e que ela tambem decidia o
 * CLUSTER. Pagina que perde a vitrine perdia a cabeca (consertado em 18/11), a
 * saida de compra (19/11) e os links de entrada (hoje) — a mesma fonte, tres vezes.
 *
 * E POR QUE NAO BASTAVA ALARGAR `paginas_prontas()`: ela e, pelo proprio
 * comentario dela, *"a unica porta — menu, arvore, mae, JSON-LD e instalacao
 * saem todos dela"*, e TER VITRINE e justamente o que decide o CORPO e o MENU.
 * Pagina degradada entrar no menu seria prometer comparacao de preco onde nao
 * ha. O cluster e uma pergunta diferente: *quem esta no ar*. Duas perguntas,
 * duas funcoes, e a de hoje CHAMA a de ontem em vez de a copiar.
 *
 * A ORDEM SAI DA CAMADA DECLARADA (`$ed['paginas']`) e nao da vitrine, porque a
 * rotacao de irmas da 16.9(a) precisa de uma ordem ESTAVEL: ordem que muda com a
 * coleta do dia faz o grafo circulante girar sozinho, e pagina que entra e sai
 * da ordem muda o link de entrada de todas as outras sem ninguem ter mexido nelas.
 *
 * CADA ENTRADA TRAZ `degradada`, porque quem desenha a tela precisa saber: a
 * mae serve CARTAO COM NUMERO para quem tem vitrine e cartao sem numero nenhum
 * para quem nao tem, e inventar o zero seria pior que nao listar.
 */
function rdm_produto_paginas_no_ar() {
	/* SEM `static` DE PROPOSITO, e a razao e de MEDICAO e nao de desempenho: as
	   tres fontes desta funcao — `editorial()`, `paginas_prontas()` e
	   `nao_nasceram()` — ja sao memoizadas, entao o laco custa quase nada; e
	   cache aqui impediria a bancada de FABRICAR mundo, porque a primeira
	   resposta ficaria grudada em todos os mundos seguintes. A secao 8 e
	   literal sobre regua que nunca rodou contra o mundo que nao aconteceu. */
	$no_ar   = array();
	$ed      = rdm_produto_editorial();
	$prontas = rdm_produto_paginas_prontas();
	$fora    = rdm_produto_declaradas_fora_da_vitrine();
	$recusadas = rdm_produto_nao_nasceram();

	foreach ( (array) ( isset( $ed['paginas'] ) ? $ed['paginas'] : array() ) as $p ) {
		$id = isset( $p['id'] ) ? (string) $p['id'] : '';
		if ( '' === $id ) {
			continue;
		}
		if ( isset( $prontas[ $id ] ) ) {
			$no_ar[ $id ] = array(
				'id'        => $id,
				'slug'      => (string) $prontas[ $id ]['slug'],
				'consulta'  => (string) $prontas[ $id ]['vitrine']['consulta'],
				/* A ANCORA DE SINONIMO DA 30.4 (24/11/2026). Ela vem da CAMADA
				   DECLARADA e nao da vitrine, pelo mesmo motivo que a palavra no
				   corpo mora num `campo_sem_vitrine`: a palavra pela qual a
				   pessoa chega nao pode depender da coleta do dia. E ela viaja
				   NESTA funcao porque a 23/11 decidiu que `paginas_no_ar()` e a
				   UNICA porta do cluster, e ancora e cluster. */
				'ancora_de_sinonimo' => isset( $p['ancora_de_sinonimo'] )
					? trim( (string) $p['ancora_de_sinonimo'] ) : '',
				'degradada' => false,
				'pronta'    => $prontas[ $id ],
			);
			continue;
		}
		/* A DEGRADADA ENTRA SO COM AS DUAS TRAVAS JA MEDIDAS: ela esta em
		   `declaradas_fora_da_vitrine()`, que ja cobra que a pagina EXISTA e
		   esteja publicada no WordPress (secao 16, contra link interno para
		   404), e ela tem `consulta` na fonte. SEM A CONSULTA ELA NAO ENTRA, e
		   isto e deliberado: a ancora e a consulta (16.4c), e ancora inventada
		   aqui seria a segunda declaracao do mesmo fato que a 20.7 proibe.
		   Ausencia da consulta na fonte vira pagina FORA do cluster, que o
		   portao de ar acusa como orfa — barato de ver, e o conserto e no
		   gerador. */
		if ( ! isset( $fora[ $id ] ) ) {
			continue;
		}
		$consulta = isset( $recusadas[ $id ]['consulta'] )
			? trim( (string) $recusadas[ $id ]['consulta'] ) : '';
		if ( '' === $consulta ) {
			continue;
		}
		$no_ar[ $id ] = array(
			'id'        => $id,
			/* O SLUG DA DEGRADADA E O `id`, e isto e MEDIDO e nao suposto: e a
			   mesma igualdade que `declaradas_fora_da_vitrine()` usa para
			   perguntar ao WordPress se a pagina existe, e que
			   `teste-cabeca-sem-vitrine.php` cobra nas prontas. */
			'slug'      => $id,
			'consulta'  => $consulta,
			/* A DEGRADADA TAMBEM TRAZ A ANCORA, e isso e deliberado: a pagina
			   que perdeu a vitrine e justamente a que mais precisa de link de
			   entrada, e a de 23/11 mediu a moto degradada com ZERO. */
			'ancora_de_sinonimo' => isset( $p['ancora_de_sinonimo'] )
				? trim( (string) $p['ancora_de_sinonimo'] ) : '',
			'degradada' => true,
			'pronta'    => null,
		);
	}

	return $no_ar;
}
}

if ( ! function_exists( 'rdm_produto_atual' ) ) {
/** A pagina de produto desta requisicao, ou null. */
function rdm_produto_atual() {
	$slug = rodametria_casca_slug_atual();
	foreach ( rdm_produto_paginas_prontas() as $pagina ) {
		if ( $pagina['slug'] === $slug ) {
			return $pagina;
		}
	}

	return null;
}
}

/* ---------------------------------------------------------------------------
 * 4. A TABELA-RESUMO — visivel, e e ela que nomeia TODO anuncio uma vez
 *
 * A secao 7 manda: "TODO ITEM DO BANCO E NOMEADO UMA VEZ EM CADA RESPOSTA". O
 * carrossel leva de 3 a 5 pela 32.1; a tabela leva todos, e e por isso que ela
 * nao e recolhida.
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rdm_produto_tabela_html' ) ) {
function rdm_produto_tabela_html( $pagina ) {
	$html  = '<div class="rdm-tabela-rolo"><table class="rdm-tabela">';
	$html .= '<caption>Todos os anúncios que entraram, com o preço do dia da leitura'
		. ' e o que cada um declara</caption>';
	/* A COLUNA DA CARGA ENTROU EM 03/11/2026, e ela fica NA TABELA e nao na
	   primeira tela por uma razao de pixel: a 32.5 poe teto de 1.400 px no
	   primeiro botao de compra, a tabela vive DEPOIS do bloco de compra, e
	   coluna aqui custa ZERO pixel acima dele. A tabela e tambem o que a 32.1
	   chama de "o que as IAs citam", que e onde este numero vale mais. */
	$html .= '<thead><tr><th scope="col">Anúncio</th><th scope="col">Preço</th>'
		. '<th scope="col">O que o anúncio declara</th>'
		. '<th scope="col">Carga máxima no título</th>'
		. '<th scope="col">Loja</th>'
		. '<th scope="col">Comprar</th></tr></thead><tbody>';

	/* O PISO DA 25.2 E DA CONSULTA, NAO DO ANUNCIO, e e por isso que ele aparece
	   UMA VEZ embaixo da tabela em vez de uma vez por linha: a chave que achou
	   todos os anuncios desta pagina e uma so, entao a mesma `url_busca` esta
	   gravada nas 16 linhas da pagina do patinete e nas 5 da bicicleta — medido
	   em 30/10/2026, UMA url distinta por pagina nas duas. Repeti-la por linha
	   seria o mesmo link dezesseis vezes.
	   Se um dia houver mais de uma, a linha NAO sai: escolher "a primeira" seria
	   arbitrario, e o portao desta regra reprova o caso em vez de o maquiar. */
	$buscas = array();
	foreach ( $pagina['vitrine']['linhas'] as $item ) {
		$b = isset( $item['url_busca'] ) ? trim( (string) $item['url_busca'] ) : '';
		if ( '' !== $b ) {
			$buscas[ $b ] = true;
		}
	}

	foreach ( $pagina['vitrine']['linhas'] as $item ) {
		/* A ESCADA DA 25.2 DECIDE AQUI TAMBEM, e nao so no cartao. Antes de
		   30/10/2026 esta celula servia `esc_url( $item['url'] )` cru: no dia em
		   que a ficha morresse, o `href` sairia VAZIO — e `href=""` nao e botao
		   morto, e um botao que recarrega a propria pagina, com o rotulo "Ver na
		   Shopee" do lado. Pior que o cartao do carrossel, que ao menos sumia. */
		$escada = rodametria_casca_escada_de_compra( $item );

		$html .= '<tr>';
		/* O NOME VAI PELA CITACAO DA CASCA (16/11/2026): titulo de anuncio que
		   promete habilitacao sai entre aspas, porque ali a palavra e da loja.
		   Ver o comentario de `rodametria_casca_nome_de_anuncio()`. */
		$html .= '<td>' . esc_html( rodametria_casca_nome_de_anuncio( $item['nome'] ) ) . '</td>';
		$html .= '<td class="rdm-num">' . esc_html( $item['preco'] ) . '</td>';
		$html .= '<td>' . esc_html( $item['especificacao'] ) . '</td>';
		/* A CELULA NUNCA NASCE VAZIA: ou traz o numero que o titulo declara, ou
		   diz que o titulo nao declara. Coluna vazia deixaria o leitor sem saber
		   se ninguem declarou ou se ninguem leu.

		   O `title` LEVA UMA DE DUAS COISAS, E O DADO DIZ QUAL — este comentario
		   dizia "nunca uma frase nossa" e era FALSO nas duas pontas, medido no ar
		   em 10/11/2026 as 16h3xZ: esta celula servia `o titulo nao declara nenhum
		   kg` NOVE vezes nesta pagina e SEIS na da bicicleta (frase nossa, e sem
		   acento), e `suporta ate 150kg` onde o anuncio escreve `Suporta Até
		   150kg` (a normalizacao do pedaco, que nao se acha no anuncio). Comentario
		   que declara um mecanismo parece conferido e nao mede nada (20.7), e
		   nenhum portao desta ilha lia texto de ATRIBUTO.

		   `carga_porque_e_citacao` true  -> pedaco LITERAL do titulo, conferivel
		                                     abrindo o anuncio (secao 24);
		                        false -> frase nossa, na voz do leitor e acentuada.
		   O PHP serve o campo como ele vem: quem garante o conteudo das duas
		   metades e o portao de `gerar-vitrine-de-produto.py`, e quem o confere no
		   ar e a regua de atributo de `conferir-no-ar.py`. */
		$carga = isset( $item['carga'] ) ? (string) $item['carga'] : '';
		$porque = isset( $item['carga_porque'] ) ? (string) $item['carga_porque'] : '';
		$html .= '<td class="rdm-tabela-carga" title="' . esc_attr( $porque ) . '">'
			. esc_html( '' === $carga ? 'o título não declara' : $carga ) . '</td>';
		$html .= '<td>' . esc_html( $item['loja'] ) . '</td>';
		/* O ROTULO SAI DA CASCA, nunca digitado aqui: ela guarda numa funcao so
		   o rotulo por degrau da escada da 25.1, e a secao 8 registra sete
		   reguas que quebraram por procurar o rotulo de UM degrau. O degrau que
		   ela recebe e o RESOLVIDO pela escada, nunca o do dado: quando a busca
		   sobe, o degrau sobe com ela e o rotulo passa a dizer "Ver ofertas". */
		if ( $escada['tem_saida'] ) {
			$html .= '<td><a href="' . esc_url( $escada['url'] ) . '"'
				. ' rel="sponsored noopener" target="_blank">'
				. esc_html( rodametria_casca_rotulo_da_loja(
					$item['programa'], $escada['degrau_de_compra'] ) ) . '</a></td>';
		} else {
			/* NEM FICHA NEM BUSCA. O anuncio continua NOMEADO na tabela, porque
			   a secao 7 manda todo item ser nomeado uma vez em cada resposta —
			   o que sai e a promessa de compra, nunca o produto. */
			$html .= '<td class="rdm-tabela-sem-saida">sem link de compra hoje</td>';
		}
		$html .= '</tr>';
	}

	$html .= '</tbody></table></div>';
	$html .= '<p class="rdm-tabela-nota">'
		. esc_html( rdm_produto_preencher(
			'Preços lidos em {DATA}. Preço de marketplace muda: o que está aqui é o do dia '
			. 'da leitura, não o de agora.', $pagina ) )
		. '</p>';

	/* A LINHA DISCRETA DO PISO, que esta tabela devia a quem le desde que nasceu:
	   ela serve so a ficha de cada anuncio, e anuncio de marketplace esgota. */
	if ( 1 === count( $buscas ) ) {
		$busca = key( $buscas );
		$html .= '<p class="rdm-tabela-piso"><a href="' . esc_url( $busca ) . '"'
			. ' rel="sponsored noopener" target="_blank">'
			. esc_html( rodametria_casca_rotulo_do_piso() ) . '</a></p>';
	}

	return $html;
}
}

/* ---------------------------------------------------------------------------
 * 5. A MALHA — 16.4, e ela e bidirecional e ROTACIONA
 *
 * A 16.9(a) e literal: "cada pagina leva as ate-quatro irmas que vem DEPOIS
 * dela na ordem do mapa, dando a volta no fim". Janela fixa fica verde enquanto
 * a categoria e pequena e deixa a quinta e a sexta filha sem link de entrada
 * nenhum. Com duas filhas, `min(4, irmas)` e UMA, e e isso que sai — e a conta
 * de ENTRADA fecha igual, que e o que a 16.9(b) cobra.
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rdm_produto_irmas' ) ) {
function rdm_produto_irmas( $id_atual ) {
	/* A ORDEM E A DE QUEM ESTA NO AR, e nao a de quem tem vitrine (23/11/2026).
	   Com `paginas_prontas()` aqui, a pagina degradada nao era candidata a irma
	   de ninguem — ela recebia ZERO link de entrada de miolo, medido no ar em
	   `/veiculos/moto-eletrica/`, e nenhuma regua ficava vermelha. O grafo
	   circulante da 16.9(a) so fecha `entrada == saida` se as DUAS pontas
	   enxergarem a MESMA lista. */
	$ordem = array_keys( rdm_produto_paginas_no_ar() );
	$onde  = array_search( $id_atual, $ordem, true );
	if ( false === $onde ) {
		return array();
	}
	$total = count( $ordem );
	$fora  = array();
	for ( $i = 1; $i < $total && count( $fora ) < 4; $i++ ) {
		$fora[] = $ordem[ ( $onde + $i ) % $total ];
	}

	return $fora;
}
}

if ( ! function_exists( 'rdm_produto_malha_html' ) ) {
function rdm_produto_malha_html( $pagina ) {
	$no_ar = rdm_produto_paginas_no_ar();
	$html  = '<nav class="rdm-malha" aria-label="Veja também">';
	$html .= '<h2>Veja também</h2><ul>';

	foreach ( rdm_produto_irmas( $pagina['id'] ) as $id ) {
		if ( ! isset( $no_ar[ $id ] ) ) {
			continue;
		}
		/* A ancora e a CONSULTA da irma, nunca "saiba mais" (16.4c) — e ela sai
		   da MESMA chave nas duas familias de irma: da vitrine na pronta, de
		   `nao_nasceram` na degradada. Quem monta a lista nao precisa saber qual
		   das duas e, e e por isso que `paginas_no_ar()` normaliza o campo. */
		$link = rodametria_casca_link( $no_ar[ $id ]['slug'],
			(string) $no_ar[ $id ]['consulta'] );
		if ( '' !== $link ) {
			$html .= '<li>' . $link . '</li>';
		}
	}

	/* 16.4(d): a ferramenta e a pagina que a explica se linkam no corpo. */
	$calc = function_exists( 'rodametria_f2_url' )
		? rodametria_casca_link( 'autonomia-patinete-eletrico',
			'quantos km o elétrico faz de verdade' )
		: '';
	if ( '' !== $calc ) {
		$html .= '<li>' . $calc . '</li>';
	}

	/* A TERCEIRA PERGUNTA DA ILHA, pelo item 1 do despacho de 06/11/2026.
	   A F3 nasceu com ZERO link de miolo apontando para ela — so o menu e o
	   rodape, que a casca serve em toda pagina, e navegacao NAO e cluster: a
	   16.4(f) fala de QUEM APONTA, nao de quantos `href` existem no documento.
	   Estas duas paginas de familia sao justamente onde a pergunta da carga
	   nasce, porque e nelas que a ilha conta, anuncio por anuncio, qual titulo
	   declarou o peso e qual se calou.

	   A ancora e a CONSULTA e nunca "saiba mais" (16.4c), e o link so sai se a
	   PAGINA existir — `rodametria_casca_link()` devolve vazio quando nao
	   existe, que e a trava da secao 16 contra link interno para 404. */
	$carga = rodametria_casca_link( 'peso-maximo-patinete-eletrico',
		rdm_produto_ancora_da_carga( $pagina['id'] ) );
	if ( '' !== $carga ) {
		$html .= '<li>' . $carga . '</li>';
	}

	/* 16.4(b): a filha linka a mae no corpo, e nao so na trilha. */
	$mae = rodametria_casca_link( RODAMETRIA_PRODUTO_SECAO, 'todos os veículos elétricos' );
	if ( '' !== $mae ) {
		$html .= '<li>' . $mae . '</li>';
	}

	$html .= '</ul></nav>';

	return $html;
}
}

/* ---------------------------------------------------------------------------
 * 6. A PAGINA DE CONSULTA DE PRODUTO
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rdm_produto_pagina_html' ) ) {
function rdm_produto_pagina_html() {
	$pagina = rdm_produto_atual();

	if ( ! $pagina ) {
		/* Pagina DEGRADADA e honesta. Nunca molde cru, nunca numero inventado.

		   REESCRITA EM 18/11/2026, E O QUE MUDOU E DE FUNDO: ela servia o h1
		   "Esta pagina esta fora do ar neste momento" e tres frases, 891
		   caracteres no total. Medida no ar naquele dia, `conferir-no-ar.py` a
		   reprovou em 6 afirmacoes, e a mais cara delas foi *o corpo tem 891
		   caracteres e o piso e 1.500 — pagina fina gasta orcamento de
		   rastreamento de dominio novo*.

		   E O h1 ESTAVA ERRADO ANTES DE SER FINO. Esta URL e sobre moto
		   eletrica e continua sendo: o que faltou foi a VITRINE de hoje, nao o
		   assunto. Trocar o h1 pelo aviso entrega ao Google uma pagina cujo
		   titulo diz que ela nao existe — e ela existe, responde 200 e esta no
		   indice. Entao o h1 volta a ser o nome declarado, e a indisponibilidade
		   vira o AVISO que ela e, com a causa escrita e com saida: as irmas que
		   TEM vitrine hoje e as tres ferramentas da ilha, que respondem sem
		   depender de anuncio nenhum. */
		return rdm_produto_pagina_sem_vitrine_html();
	}

	$d = $pagina['declarado'];
	$n = $pagina['vitrine']['numeros'];

	$html  = '<div class="rdm-faixa rdm-pagina">';
	$html .= rodametria_casca_trilha_html();
	$html .= '<h1>' . esc_html( $d['h1'] ) . '</h1>';

	/* (32.2) A CAIXA DE RESPOSTA NO TOPO: o numero e a condicao em uma frase.
	   O numero e a MEDIANA e nao a faixa, porque numero grande em Mono e um
	   numero so — a faixa inteira vive na frase logo abaixo, onde ela cabe.

	   O ROTULO E O NUMERO SAO DECLARADOS UMA VEZ, AQUI, porque a barra fixa do
	   rodape (32.1, ultima linha) serve O MESMO NUMERO no fim desta funcao —
	   e, pela 20.7, "duas declaracoes do mesmo fato comecam iguais e so uma
	   sobe". Medido no ar as 19h2xZ de 10/11/2026: a barra servia 'Mediano' ao
	   lado de R$ 1.647,95 enquanto esta caixa servia 'Preço mediano hoje' para
	   o MESMO R$ 1.647,95 — adjetivo solto, sem o substantivo que diz mediano
	   de QUE, na superficie que o visitante de telefone le por mais tempo. As
	   outras quatro barras desta ilha ja nasciam certas por construcao (f1 e
	   f2 passam `$rotulo`/`$numero`, a f3 passa `$m['rotulo_precisa']`): esta
	   era a UNICA que escrevia o rotulo a mao uma segunda vez. Quem cobra isso
	   e `ferramentas/teste-barra-de-compra.php`, que exige que toda barra case
	   com uma caixa do mesmo arquivo pela MESMA EXPRESSAO. */
	$rotulo  = 'Preço mediano hoje';
	$numero  = $n['mediana'];
	$unidade = '';

	$html .= rodametria_casca_caixa(
		$rotulo,
		$numero,
		$unidade,
		array_map(
			function ( $t ) use ( $pagina ) {
				return rdm_produto_preencher( $t, $pagina );
			},
			(array) $d['resposta'] ),
		'verde' );

	/* (32.2) O BLOCO DE COMPRA logo abaixo da resposta, com `id="comprar"`. */
	$html .= rodametria_casca_bloco_de_compra(
		'À venda agora',
		$pagina['vitrine']['cartoes'],
		rdm_produto_preencher(
			'Os {N} anúncios abaixo foram lidos em {DATA} na busca por "{CHAVE}". '
			. '{CRITERIO_DE_ORDEM}', $pagina ),
		'Nenhum anúncio desta família passou pela nossa conferência nesta leitura.' );

	/* (32.2) A TABELA-RESUMO VISIVEL — e o que as IAs citam. */
	$html .= '<h2>Todos os anúncios que entraram</h2>';
	$html .= rdm_produto_tabela_html( $pagina );

	/* A PRESTACAO DE CONTAS DA SECAO 7: quem NAO entrou, e por que. A frase e
	   CONTADA da propria vitrine, nunca digitada. */
	$html .= rdm_produto_recusas_html( $pagina );

	/* A malha fica VISIVEL e fora de dobra: ela e alvo de link e nem todo
	   navegador abre um `<details>` fechado ao pular para dentro dele. */
	$html .= rdm_produto_malha_html( $pagina );

	/* (32.2) O RESTO DO TEXTO NAS DOBRAS — e pela 32.3 e pela 22.8 ele continua
	   inteiro no HTML servido, legivel com o JavaScript desligado. */
	$html .= rodametria_casca_dobra( 'O que é, e o que não é',
		rdm_produto_paragrafos( $d['o_que_e'], $pagina )
		. rdm_produto_paragrafos( $d['o_que_nao_e'], $pagina ) );

	$escolher = '<dl class="rdm-escolher">';
	foreach ( (array) $d['qual_escolher'] as $caso ) {
		$escolher .= '<dt>' . esc_html( rdm_produto_preencher( $caso['para'], $pagina ) ) . '</dt>';
		$escolher .= '<dd>' . esc_html( rdm_produto_preencher( $caso['o_que_olhar'], $pagina ) ) . '</dd>';
	}
	$escolher .= '</dl>';
	$html .= rodametria_casca_dobra( 'Qual escolher, pelo seu uso', $escolher );

	$faq = '';
	foreach ( (array) $d['perguntas'] as $q ) {
		$faq .= '<h3>' . esc_html( rdm_produto_preencher( $q['pergunta'], $pagina ) ) . '</h3>';
		$faq .= '<p>' . esc_html( rdm_produto_preencher( $q['resposta'], $pagina ) ) . '</p>';
	}
	$html .= rodametria_casca_dobra( 'Perguntas frequentes', $faq );

	$html .= rodametria_casca_dobra( 'Como sabemos',
		rdm_produto_paragrafos( $d['como_sabemos'], $pagina )
		. '<p>' . esc_html( (string) $d['aviso_de_afiliado'] ) . '</p>' );

	$html .= '</div>';

	/* (32.1, ultima linha) A barra fixa do telefone com o numero e o botao.
	   O rotulo, o numero e a unidade sao os DA CAIXA, pela MESMA expressao
	   (20.7): a barra repete o numero da resposta, entao repete o rotulo dela. */
	/* O 5o ARGUMENTO E `array()` PORQUE NESTA FAMILIA O PISO NAO MORA NO BLOCO
	   (25/11/2026): a pagina de produto com vitrine serve cartoes, e a pagina
	   DEGRADADA — a que esta abaixo do piso da 30.2 — nao serve bloco de compra
	   nenhum e leva o piso na caixa da resposta, por `rdm_produto_piso_sem_vitrine()`.
	   MEDIDO no ar em `/veiculos/moto-eletrica/` as 19h2xZ: zero `#comprar` e zero
	   barra fixa naquela pagina, com o piso servido na caixa. A chamada ao bloco de
	   compra tambem nao passa piso, e as duas expressoes batem. */
	$html .= rodametria_casca_barra_fixa( $rotulo, $numero, $unidade,
		(array) $pagina['vitrine']['cartoes'], array() );

	return $html;
}
}

if ( ! function_exists( 'rdm_produto_causa_da_quarentena' ) ) {
/**
 * A CAUSA DA APOSENTADORIA EM PALAVRAS DE LEITOR — UM DONO, DOIS CAMINHOS.
 *
 * Nasceu em 02/12/2026 porque havia DOIS caminhos de tela para o mesmo fato e
 * so um deles dizia a verdade. A pagina COM vitrine lia a causa do banco desde
 * 16/11 (`rdm_produto_recusas_html()`); a pagina DEGRADADA — a que perdeu a
 * vitrine POR aposentadoria — afirmava, em literal escrito aqui, que *"a loja
 * parou de devolver um dos anuncios que sustentavam a faixa"*, e o dado
 * desmente a frase: a busca segue devolvendo os anuncios, e quem os tira e a
 * QUARENTENA desta ilha (25.11), porque eles nao vendem.
 *
 * Por isso o mapa `$frases` mora AQUI e em mais nenhum lugar: ele e a metade de
 * TELA de `CAUSAS_DE_APOSENTADORIA` (em `ferramentas/coletar-por-consulta.py`),
 * e `ferramentas/teste-causa-de-aposentadoria.py` reprova as duas em desacordo
 * — porque o `continue` abaixo SALTA CALADO a causa que este mapa nao conhece,
 * e causa que a tela engole e a 25.11 nao cumprida sem ninguem ver.
 *
 * AS DUAS ULTIMAS LINHAS DO MAPA entraram em 30/11/2026, com o teste de vida
 * que achou os estados que a regua nao sabia nomear: "Nao Listado" servido
 * junto de estoque 14 e botao ativo, e "de ferias".
 *
 * SEM ROTULO NAO SE INVENTA CAUSA: a funcao devolve string VAZIA, e quem a
 * chama diz que a oferta saiu e para ali. Causa suposta na tela e exatamente o
 * que o conserto de 02/12 desfez.
 *
 * @param array $por_causa {rotulo: quantos}, como o coletor o conta.
 * @return string O pedaco pronto para colar numa frase, ja com o `: ` na
 *                frente, ou '' quando nao ha causa com rotulo conhecido.
 */
function rdm_produto_causa_da_quarentena( $por_causa ) {
	$frases = array(
		'esgotado'           => 'a loja mostrava o produto como esgotado',
		'produto-nao-existe' => 'a página do produto já não existia na loja',
		'nao-listado'        => 'a loja marcava o anúncio como não listado',
		'vendedor-de-ferias' => 'o vendedor estava de férias',
	);
	$por_causa = is_array( $por_causa ) ? $por_causa : array();
	$ditas     = array();
	foreach ( $por_causa as $causa => $quantos ) {
		if ( ! isset( $frases[ $causa ] ) || (int) $quantos < 1 ) {
			continue;
		}
		$ditas[] = ( 1 === count( $por_causa ) && 1 === (int) $quantos )
			? $frases[ $causa ]
			: (int) $quantos . ' porque ' . $frases[ $causa ];
	}

	return $ditas ? ( ': ' . implode( ' · ', $ditas ) ) : '';
}
}

if ( ! function_exists( 'rdm_produto_recusas_html' ) ) {
/**
 * O QUE A LOJA DEVOLVEU E NAO ENTROU, com a causa CONTADA.
 *
 * A secao 7 manda nomear quem nao entrou e proibe oferecer hipotese: "a recusa
 * nomeia a causa que a pagina MEDIU". Aqui a causa de cada recusa esta gravada
 * no anuncio, e esta funcao so a traduz para portugues de leitor.
 */
function rdm_produto_recusas_html( $pagina ) {
	$n           = $pagina['vitrine']['numeros'];
	/* DOIS NUMEROS, DUAS PERGUNTAS — e a tela servia o acumulado na frase do
	   leitor, consertado em 09/12/2026 com o defeito medido no ar em
	   `/veiculos/patinete-eletrico/`: ela dizia "Outras 3 sairam da lista depois
	   dessa leitura" quando UMA das tres estava dentro das 60 lidas, e a
	   subtracao que o leitor faz de cabeca dava 60 - 9 - 3 - 1 = 47 contra as 49
	   linhas da tabela. `$nesta_leitura` e o unico que se subtrai das `lidas`:
	   aposentado de coleta velha que a loja nao devolveu nesta leitura nunca
	   esteve dentro dela. `$aposentadas` continua indo a tela, em frase propria,
	   porque e a verdade da quarentena de HOJE e a 25.11 pede a causa em
	   palavras — o que ele nao pode e entrar na conta das `lidas`. */
	$aposentadas   = isset( $n['aposentadas'] ) ? (int) $n['aposentadas'] : 0;
	$nesta_leitura = isset( $n['aposentadas_nesta_leitura'] )
		? (int) $n['aposentadas_nesta_leitura']
		: null;
	$repetidas   = isset( $n['repetidas'] ) ? (int) $n['repetidas'] : 0;
	/* A FRASE DO ACUMULADO SAI POR ULTIMO, DEPOIS DE TODAS AS SUBTRACOES, e a
	   ordem e a propria tese do conserto: primeiro o que sai das 60 (recusadas,
	   aposentadas DESTA leitura, repetidas), e so depois o numero que NAO sai
	   dela. Posta no meio, a frase "nao entra na conta acima" tinha uma
	   subtracao depois dela e o "acima" apontava para metade da conta. */
	$fora_da_conta = '';
	if ( empty( $n['recusadas'] ) && ! $aposentadas && ! $repetidas ) {
		return '';
	}
	$nomes = array(
		'acessorio'       => 'acessório (capacete, capa de chuva, pneu, buzina)',
		'brinquedo'       => 'veículo de criança',
		'outro_veiculo'   => 'outro tipo de veículo (triciclo, quadriciclo, hoverboard)',
		'kit_multiplo'    => 'kit com mais de uma unidade',
		'fora_da_familia' => 'outra família de produto',
		/* NASCEU EM 16/11/2026 COM A TRAVA DA CABECA DO TITULO, e a linha ficou
		   faltando na primeira passada: a pagina serviu, no ar, a revisao 99,
		   `4 outra_familia_na_cabeca` — o SLUG da regua, com sublinhado, na
		   frase que presta contas ao leitor. Nome de recusa sem frase de leitor
		   cai no `isset` logo abaixo e vira jargao de maquina na tela. */
		'outra_familia_na_cabeca' => 'anúncio cujo título começa por outro tipo de veículo',
		'sem_qualificador' => 'anúncio que não diz ser de adulto',
	);
	$pedacos = array();
	foreach ( (array) $n['recusas_por_causa'] as $causa => $quantos ) {
		$rotulo    = isset( $nomes[ $causa ] ) ? $nomes[ $causa ] : $causa;
		$pedacos[] = $quantos . ' ' . $rotulo;
	}

	$frase = sprintf(
		'A mesma busca devolveu %d ofertas, e %d ficaram de fora: %s. '
		. 'Elas não estão na tabela porque não são o produto desta página.',
		(int) $n['lidas'], (int) $n['recusadas'], implode( ' · ', $pedacos ) );

	/* A OFERTA QUE SAIU DEPOIS DA LEITURA — item 1 do despacho de 11/11/2026.
	   `lidas` e `recusadas` sao fato do dia da coleta e nao mudam; quando uma
	   oferta para de vender, ela sai da tabela e das contas de preco, e sem
	   esta frase a conta que o leitor faz de cabeca (lidas menos recusadas)
	   NAO FECHA com o tamanho da tabela. Conta que nao fecha na tela e pior
	   que conta ausente: ela ensina a desconfiar do numero que esta certo. */
	/* A CAUSA VEM DO BANCO, E NAO ESTAVA VINDO — consertado em 16/11/2026, item
	   1 do despacho da ronda daquele dia. As duas frases que ficavam aqui diziam
	   "a loja mostrava o produto como esgotado" para TODA aposentadoria, e a
	   25.11 pede a causa em palavras dizendo, com todas as letras, que a frase
	   "e honesta porque e verdade". Desde 13/11 ela era FALSA nesta ilha: o
	   anuncio 23898889810 de `/veiculos/patinete-eletrico/` saiu porque a ficha
	   dele devolve "O produto nao existe", que a propria 25.4 separa de
	   `Esgotado` como o OUTRO desfecho. Tela que diz a causa errada e pior que
	   tela calada: ela ensina a desconfiar do que esta certo, que e o mesmo
	   argumento com que a 25.11 manda a frase existir. */
	if ( $aposentadas > 0 ) {
		$por_causa = isset( $n['aposentadas_por_causa'] ) && is_array( $n['aposentadas_por_causa'] )
			? $n['aposentadas_por_causa'] : array();
		/* A FRASE DA CAUSA SAIU DAQUI EM 02/12/2026 e passou a ter UM dono,
		   `rdm_produto_causa_da_quarentena()`, porque a pagina DEGRADADA
		   precisava da mesma frase e estava inventando outra. Duas funcoes
		   montando o mesmo dado a partir de dois caminhos comecam iguais e so
		   uma e corrigida (20.7, e a 32.9 regra 5 com todas as letras). O mapa
		   `$frases` e o comentario que o explica mudaram de lugar, nao de
		   conteudo. */
		$causa_dita = rdm_produto_causa_da_quarentena( $por_causa );

		/* PRIMEIRO A PARTE QUE ENTRA NA CONTA DAS `lidas`, e so ela.
		   `$nesta_leitura` conta os aposentados que a loja DEVOLVEU nesta
		   leitura: sao eles, e mais ninguem, que saem das `lidas` e precisam de
		   frase para a soma do leitor fechar. Quando ele e `null` a pagina esta
		   servindo um `vitrine-de-produto.json` anterior a 09/12/2026, que nao
		   tinha o campo; aqui a tela fica CALADA sobre a conta em vez de
		   afirmar um numero que ela nao tem, que e a diferenca entre nao saber e
		   errar. */
		if ( null !== $nesta_leitura && $nesta_leitura > 0 ) {
			$frase .= ' ' . ( 1 === $nesta_leitura
				? 'Mais uma a busca devolveu nesta leitura e não entrou: ela já '
					. 'estava fora da lista porque não vende, e oferta que não vende '
					. 'não entra na tabela nem nas contas de preço desta página.'
				: sprintf( 'Mais %d a busca devolveu nesta leitura e não entraram: '
					. 'elas já estavam fora da lista porque não vendem, e oferta que '
					. 'não vende não entra na tabela nem nas contas de preço desta '
					. 'página.', $nesta_leitura ) );
		}

		/* DEPOIS O ACUMULADO, FORA DA CONTA, com a causa em palavras (25.11).
		   Ele responde outra pergunta — quantos anuncios desta busca estao fora
		   da lista HOJE, de todas as leituras — e a frase diz isso com todas as
		   letras, para ninguem o somar com as de cima. Era este numero que a
		   tela subtraia das `lidas` ate 09/12/2026. */
		$fora_da_conta = ( 1 === $aposentadas
			? sprintf( 'Somando todas as leituras desta busca, um anúncio está fora '
				. 'da lista por não vender%s — ele pode ser de uma leitura anterior, '
				. 'e por isso não entra na conta acima.', $causa_dita )
			: sprintf( 'Somando todas as leituras desta busca, %d anúncios estão fora '
				. 'da lista por não vender%s — eles podem ser de leituras anteriores, '
				. 'e por isso não entram na conta acima.', $aposentadas, $causa_dita ) );
	}

	/* A OFERTA QUE A PROPRIA LOJA REPETE — 16/11/2026, medido em
	   `/veiculos/moto-eletrica/` no dia em que a pagina nasceu: a loja
	   `francyellenoliveira` anunciava o MESMO veiculo nos dois primeiros
	   cartoes, R$ 426,38 de diferenca, e a mediana publicada contava o mesmo
	   anuncio duas vezes. Esta frase existe pela MESMA razao da de cima: sem
	   ela a conta que o leitor faz de cabeca — as lidas menos as recusadas
	   menos as que sairam — NAO FECHA com o tamanho da tabela, e conta que nao
	   fecha na tela e pior que conta ausente, porque ela ensina a desconfiar do
	   numero que esta certo. E ela diz o que a pagina FEZ, nao so o que tirou:
	   ficou a mais barata. */
	if ( $repetidas > 0 ) {
		$frase .= ' ' . ( 1 === $repetidas
			? 'E uma ficou de fora porque é a mesma oferta que a própria loja '
				. 'anuncia duas vezes: ficou a mais barata das duas, para o mesmo '
				. 'veículo não ocupar dois lugares da lista.'
			: sprintf( 'E %d ficaram de fora porque são ofertas que a própria loja '
				. 'anuncia mais de uma vez: de cada uma ficou a mais barata, para o '
				. 'mesmo veículo não ocupar dois lugares da lista.', $repetidas ) );
	}

	if ( '' !== $fora_da_conta ) {
		$frase .= ' ' . $fora_da_conta;
	}

	return '<p class="rdm-recusas">' . esc_html( $frase ) . '</p>';
}
}

add_shortcode( 'rodametria_produto', 'rdm_produto_pagina_html' );

/* ---------------------------------------------------------------------------
 * 7. A SECAO MAE — 16.4(a): ela lista TODAS as filhas, com a consulta de ancora
 * ------------------------------------------------------------------------- */

/**
 * O AGREGADO DAS FILHAS PRONTAS, e ele e FUNCAO PURA sobre a lista.
 *
 * A mae nao tem consulta propria: o numero dela e a soma das filhas, e a faixa
 * de preco vai do MENOR `de` de todas ao MAIOR `ate` de todas — comparados pelo
 * campo numerico da vitrine (`de_numero`/`ate_numero`), nunca pela string com
 * `R$` e virgula, que ordena por texto e poe `R$ 6.199,90` antes de
 * `R$ 1.297,13` sem reclamar. A string formatada que sai e a do registro que
 * ganhou a comparacao, nunca remontada aqui.
 *
 * As DATAS saem como lista de distintas, e nao como "a data": duas filhas lidas
 * em dias diferentes nao tem uma data, e a frase que escolher uma delas mente
 * sobre a outra. E a mesma pedra da linha do piso na tabela da filha — "com
 * duas buscas distintas a linha NAO sai, porque a primeira e arbitraria".
 */
if ( ! function_exists( 'rdm_produto_agregado_das_prontas' ) ) {
function rdm_produto_agregado_das_prontas( $prontas ) {
	$ag = array(
		'familias' => 0,
		'anuncios' => 0,
		'de'       => '',
		'ate'      => '',
		'datas'    => array(),
		/* A CARGA AGREGADA — 04/11/2026. A mae tinha, escrita a mao, a frase que
		   a execucao de 03/11 aposentou da pagina do patinete: "o filtro que
		   quase ninguem olha e que QUASE NUNCA ESTA NO TITULO". Ela sobreviveu um
		   dia inteiro no ar aqui porque o conserto foi feito na pagina onde o
		   defeito foi ACHADO, e esta pagina e outra familia — a 32.5-c um andar
		   acima do CSS. O numero dela e a soma das filhas, contado aqui. */
		'carga_declaram' => 0,
		'carga_de'       => null,
		'carga_ate'      => null,
	);
	$de_num  = null;
	$ate_num = null;

	foreach ( (array) $prontas as $p ) {
		$n = ( isset( $p['vitrine']['numeros'] ) && is_array( $p['vitrine']['numeros'] ) )
			? $p['vitrine']['numeros'] : array();

		$ag['familias']++;
		$ag['anuncios'] += isset( $n['n'] ) ? (int) $n['n'] : 0;

		$ag['carga_declaram'] += isset( $n['declaram_carga'] ) ? (int) $n['declaram_carga'] : 0;
		if ( isset( $n['carga_de'] ) && null !== $n['carga_de']
			&& ( null === $ag['carga_de'] || (int) $n['carga_de'] < $ag['carga_de'] ) ) {
			$ag['carga_de'] = (int) $n['carga_de'];
		}
		if ( isset( $n['carga_ate'] ) && null !== $n['carga_ate']
			&& ( null === $ag['carga_ate'] || (int) $n['carga_ate'] > $ag['carga_ate'] ) ) {
			$ag['carga_ate'] = (int) $n['carga_ate'];
		}

		if ( isset( $n['de_numero'], $n['de'] )
			&& ( null === $de_num || (float) $n['de_numero'] < $de_num ) ) {
			$de_num   = (float) $n['de_numero'];
			$ag['de'] = (string) $n['de'];
		}
		if ( isset( $n['ate_numero'], $n['ate'] )
			&& ( null === $ate_num || (float) $n['ate_numero'] > $ate_num ) ) {
			$ate_num   = (float) $n['ate_numero'];
			$ag['ate'] = (string) $n['ate'];
		}

		$data = isset( $p['vitrine']['colhido_em_br'] ) ? (string) $p['vitrine']['colhido_em_br'] : '';
		if ( '' !== $data && ! in_array( $data, $ag['datas'], true ) ) {
			$ag['datas'][] = $data;
		}
	}

	return $ag;
}
}

/**
 * AS FRASES DA CAIXA DA MAE — UMA FRASE POR MUNDO, escolhida aqui e escrita no
 * `dados/paginas-de-produto.json`.
 *
 * POR QUE FUNCAO PURA, e a secao 8 escreveu o motivo com todas as letras: "toda
 * recusa que depende de uma relacao entre os dados — empate, ausencia, borda,
 * limite — mora numa funcao pura que recebe a relacao JA CALCULADA; recusa
 * escrita dentro do laco que a calcula so e testavel no dia em que o banco
 * produzir o caso, e e esse o dia em que ela vai estar errada". Hoje esta ilha
 * tem DUAS familias prontas, as duas lidas no MESMO dia, e TRES que faltam: de
 * sete mundos possiveis o dado exercita um. `teste-caixa-da-mae.php` fabrica os
 * outros seis.
 *
 * E a frase do que falta SO SAI quando falta algo, pelo mesmo motivo que o
 * gerador da vitrine ja cobra na frase do rotulo de potencia: "imprime zero no
 * meio da frase" e falha nomeada naquele portao.
 */
/**
 * A FRASE DA CARGA AGREGADA DA SECAO MAE — UMA FRASE POR MUNDO (04/11/2026).
 *
 * POR QUE ELA EXISTE, e a causa e a mais instrutiva desta ilha: a execucao de
 * 03/11 achou, na pagina do patinete, a frase declarada *"a carga maxima (...)
 * QUASE NUNCA ESTA NO TITULO"* com SEIS dos DEZESSEIS anuncios daquela pagina
 * declarando, e a trocou por uma contagem. **A MESMA AFIRMACAO VIVIA AQUI**, no
 * `o_que_decide` da mae — *"o filtro que quase ninguem olha e que quase nunca
 * esta no titulo"* — e sobreviveu o dia inteiro no ar, porque o conserto foi
 * feito na pagina onde o defeito foi ACHADO. E a 32.5-c um andar acima do CSS: a
 * metade que aprendeu nao contou a irma. O portao escrito no mesmo dia para
 * impedir o retorno da frase tambem nao a pegou, porque ele varria as paginas de
 * FILHA e a mae nao e uma delas.
 *
 * FUNCAO PURA sobre a relacao ja calculada, pelo mesmo motivo da irma de baixo: o
 * mundo "todos declaram" e o mundo "todos no mesmo numero" nao existem no dado de
 * hoje, e recusa escrita dentro do laco que a calcula so e testavel no dia em que
 * o banco produzir o caso — que e o dia em que ela vai estar errada.
 *
 * E ELA E AGREGADA DE PROPOSITO: a mae nao tem anuncio proprio. O numero dela e a
 * soma das filhas publicadas, e a faixa e o menor e o maior entre todas — nunca a
 * faixa de uma familia servida como se fosse da secao.
 */
if ( ! function_exists( 'rdm_produto_frase_da_carga_agregada' ) ) {
function rdm_produto_frase_da_carga_agregada( $ag, $moldes ) {
	$n        = isset( $ag['anuncios'] ) ? (int) $ag['anuncios'] : 0;
	$declaram = isset( $ag['carga_declaram'] ) ? (int) $ag['carga_declaram'] : 0;
	$de       = ( isset( $ag['carga_de'] ) && null !== $ag['carga_de'] ) ? (int) $ag['carga_de'] : null;
	$ate      = ( isset( $ag['carga_ate'] ) && null !== $ag['carga_ate'] ) ? (int) $ag['carga_ate'] : null;

	if ( 0 === $declaram || null === $de || null === $ate ) {
		/* O RAMO DO ZERO VEM PRIMEIRO E COBRE TAMBEM A FAIXA AUSENTE: sem ele a
		   frase sairia com "de  a  kg" na tela, que e pior que numero velho
		   porque nao parece defeito de dado, parece defeito de texto. */
		$molde = isset( $moldes['nenhum'] ) ? $moldes['nenhum'] : '';
	} elseif ( $de === $ate ) {
		/* TODOS NO MESMO NUMERO. Sem este ramo a frase diria "de 60 a 60 kg". */
		$molde = ( 1 === $declaram )
			? ( isset( $moldes['um'] ) ? $moldes['um'] : '' )
			: ( isset( $moldes['mesmo_valor'] ) ? $moldes['mesmo_valor'] : '' );
	} elseif ( $declaram === $n ) {
		$molde = isset( $moldes['todos'] ) ? $moldes['todos'] : '';
	} else {
		$molde = isset( $moldes['faixa'] ) ? $moldes['faixa'] : '';
	}

	return str_replace(
		array( '{N}', '{DECLARAM}', '{CARGA_DE}', '{CARGA_ATE}' ),
		array( (string) $n, (string) $declaram,
			( null === $de ) ? '' : (string) $de,
			( null === $ate ) ? '' : (string) $ate ),
		(string) $molde );
}
}

if ( ! function_exists( 'rdm_produto_caixa_frases' ) ) {
function rdm_produto_caixa_frases( $ag, $faltam, $moldes ) {
	$familias = isset( $ag['familias'] ) ? (int) $ag['familias'] : 0;
	$datas    = ( isset( $ag['datas'] ) && is_array( $ag['datas'] ) ) ? $ag['datas'] : array();
	$faltam   = (int) $faltam;
	$frases   = array();

	$tem_faixa = ( '' !== (string) $ag['de'] && '' !== (string) $ag['ate'] );

	if ( 0 === $familias ) {
		$frases[] = isset( $moldes['escopo_nenhuma'] ) ? $moldes['escopo_nenhuma'] : '';
	} elseif ( ! $tem_faixa ) {
		/* FAMILIA PRONTA SEM FAIXA DE PRECO. Sem este ramo a frase sairia com
		   "de  a ." na tela — buraco no lugar do numero, que e pior que numero
		   velho porque nao parece defeito de dado, parece defeito de texto.
		   E ELE TAMBEM TEM SINGULAR: a primeira versao deste ramo nao tinha, e o
		   portao o pegou no minuto em que nasceu, servindo "nas 1 familias" —
		   o MESMO plural que mente que o ramo com faixa ja pagava ao lado. */
		$chave    = ( 1 === $familias ) ? 'escopo_sem_faixa_uma' : 'escopo_sem_faixa';
		$frases[] = isset( $moldes[ $chave ] ) ? $moldes[ $chave ] : '';
	} elseif ( 1 === $familias ) {
		$frases[] = isset( $moldes['escopo_uma'] ) ? $moldes['escopo_uma'] : '';
	} else {
		$frases[] = isset( $moldes['escopo_muitas'] ) ? $moldes['escopo_muitas'] : '';
	}

	if ( $familias > 0 && 1 === count( $datas ) ) {
		$frases[] = isset( $moldes['data_igual'] ) ? $moldes['data_igual'] : '';
	} elseif ( $familias > 0 && count( $datas ) > 1 ) {
		$frases[] = isset( $moldes['data_divergente'] ) ? $moldes['data_divergente'] : '';
	}

	if ( $faltam > 0 ) {
		$frases[] = ( 1 === $faltam && isset( $moldes['falta_uma'] ) )
			? $moldes['falta_uma']
			: ( isset( $moldes['faltam'] ) ? $moldes['faltam'] : '' );
	}

	$troca = array(
		'{N}'      => (string) ( isset( $ag['anuncios'] ) ? (int) $ag['anuncios'] : 0 ),
		'{NO_AR}'  => (string) $familias,
		'{FALTAM}' => (string) $faltam,
		'{DE}'     => (string) $ag['de'],
		'{ATE}'    => (string) $ag['ate'],
		'{DATA}'   => ( 1 === count( $datas ) ) ? (string) $datas[0] : '',
	);

	$saida = array();
	foreach ( $frases as $f ) {
		$f = str_replace( array_keys( $troca ), array_values( $troca ), (string) $f );
		if ( '' !== trim( $f ) ) {
			$saida[] = $f;
		}
	}

	return $saida;
}
}

if ( ! function_exists( 'rdm_produto_mae_html' ) ) {
function rdm_produto_mae_html() {
	$ed = rdm_produto_editorial();
	if ( empty( $ed['mae'] ) ) {
		return '<div class="rdm-faixa rdm-pagina">' . rodametria_casca_trilha_html()
			. '<h1>Veículos elétricos</h1>'
			. '<p class="rdm-promessa">Esta seção está fora do ar neste momento.</p></div>';
	}
	$mae     = $ed['mae'];
	$prontas = rdm_produto_paginas_prontas();
	/* 16.5: as familias que a mae nomeia e ainda nao tem pagina. SOBIU para ca
	   em 02/11/2026 porque a caixa de resposta as CONTA, e a lista continua
	   servindo os cartoes mudos mais abaixo — uma leitura, dois usos. */
	$faltam  = rdm_produto_familias_que_faltam();

	$html  = '<div class="rdm-faixa rdm-pagina">';
	$html .= rodametria_casca_trilha_html();
	$html .= '<h1>' . esc_html( $mae['h1'] ) . '</h1>';
	foreach ( (array) $mae['resposta'] as $t ) {
		$html .= '<p class="rdm-promessa">' . esc_html( $t ) . '</p>';
	}

	/* (32.2) A CAIXA DE RESPOSTA NO TOPO, E ELA FALTAVA DESDE QUE A SECAO NASCEU.
	   O portao de pixel desta ilha dizia isso com essas palavras — "sem
	   componente de molde nenhum" —, e a consequencia nao era feia: era que os
	   700 px da 32.5 NUNCA JULGARAM esta pagina. Ela servia
	   `<p class="rdm-promessa">` onde o molde pede a caixa, entao o portao a
	   listava FORA DO MOLDE e ia embora. E a 32.5-c em estado puro: a familia de
	   pagina que entra depois nao herda a regra por intencao, so por seletor.

	   O NUMERO E AGREGADO DAS FILHAS, contado na hora de servir, e a prosa sai
	   da camada declarada com moldes. Pagina que fala do estado do banco e
	   justamente onde numero digitado passa a mentir calado (secao 8). */
	$caixa = ( isset( $mae['caixa'] ) && is_array( $mae['caixa'] ) ) ? $mae['caixa'] : array();
	/* UMA LEITURA, DOIS USOS: o agregado sai do laco das filhas uma vez e serve a
	   caixa de resposta E a frase da carga do `o_que_decide`. Calcula-lo duas
	   vezes abriria a porta para as duas metades divergirem, que e a 32.5-c. */
	$ag = rdm_produto_agregado_das_prontas( $prontas );
	if ( $caixa ) {
		$html .= rodametria_casca_caixa(
			isset( $caixa['rotulo'] ) ? (string) $caixa['rotulo'] : '',
			(string) (int) $ag['anuncios'],
			isset( $caixa['unidade'] ) ? (string) $caixa['unidade'] : '',
			rdm_produto_caixa_frases( $ag, count( $faltam ), $caixa ),
			'neutro' );
	}

	$html .= '<ul class="rdm-cartoes">';
	/* A MAE LISTA TODA FILHA QUE ESTA NO AR, E ATE 23/11/2026 ELA LISTAVA SO AS
	   QUE TEM VITRINE. O que a 16.4(a) manda e literal — *"a pagina-mae lista
	   TODAS as filhas com o texto-ancora igual a consulta-alvo da filha"* — e o
	   laco varria `$prontas`, de onde a filha degradada esta ausente por
	   definicao. Medido no ar em 23/11: a mae servia 6 links de miolo e nenhum
	   deles era `/veiculos/moto-eletrica/`, a consulta de 823 mil buscas/mes.
	   Nao era nem cartao, nem o "em breve" da 16.5 — a filha simplesmente nao
	   aparecia, e o cartao mudo da 16.5 e para familia que NAO TEM pagina, nao
	   para pagina que esta no ar respondendo 200 no indice do Google. */
	foreach ( rdm_produto_paginas_no_ar() as $no_ar_id => $no_ar_p ) {
		if ( $no_ar_p['degradada'] ) {
			/* O CARTAO DA FILHA DEGRADADA: LINK SIM, NUMERO NENHUM. A ancora e a
			   consulta (16.4a e 16.4c), e a frase NAO TEM UM DIGITO de proposito
			   — a pagina nao alcancou o piso de tres da 30.2, entao nao ha faixa,
			   nao ha mediana e nao ha contagem, e servir zero aqui seria inventar
			   o numero que a leitura do dia nao deu. O cartao tambem NAO leva o
			   botao do `#comprar`: aquele ancora no bloco de compra, que e
			   exatamente o bloco que a pagina degradada nao tem — botao para
			   ancora que nao existe cai no topo da pagina com o rotulo de compra
			   do lado. E a frase e sem quantificador: `conferir-produto-no-ar.py`
			   roda a lista deles sobre o corpo desta pagina. */
			$link_degradada = rodametria_casca_link( $no_ar_p['slug'],
				(string) $no_ar_p['consulta'] );
			if ( '' === $link_degradada ) {
				continue;
			}
			$html .= '<li class="rdm-cartao rdm-cartao-degradado"><h2>'
				. $link_degradada . '</h2>'
				. '<p>A comparação de preços desta família está sem dados na leitura '
				. 'de hoje. A página segue no ar, com a busca da loja e a causa da '
				. 'ausência escrita nela.</p></li>';
			continue;
		}
		$pagina = $no_ar_p['pronta'];
		$n    = $pagina['vitrine']['numeros'];
		$link = rodametria_casca_link( $pagina['slug'],
			(string) $pagina['vitrine']['consulta'] );
		if ( '' === $link ) {
			continue;
		}
		$html .= '<li class="rdm-cartao"><h2>' . $link . '</h2>'
			. '<p>' . esc_html( sprintf(
				'%d anúncios de adulto à venda, de %s a %s.',
				(int) $n['n'], (string) $n['de'], (string) $n['ate'] ) ) . '</p>';

		/* (32.2) O SEGUNDO BOTAO DO CARTAO: "Ver produtos" da secao, e ele cai no
		   BLOCO DE COMPRA da filha (`id="comprar"`), nao no topo dela. O titulo
		   do cartao continua levando a pagina inteira — o link de cima nao muda
		   um byte, porque a 32.3 protege ancora e link interno.

		   O SEGUNDO BOTAO DA 32.2 SERIA "Calcular", e ELE NAO SAI AQUI, com o
		   motivo escrito para a proxima execucao nao o "consertar": a 32.2 pede
		   a ferramenta "com o parametro da pagina ja passado na URL", e a F2
		   desta ilha recebe tensao e amperagem de BATERIA — familia de veiculo
		   nao e parametro dela. Botao por familia seria o MESMO link duas vezes,
		   a mesma pedra que a linha do piso da tabela ja paga ("repeti-la seria o
		   mesmo link dezesseis vezes"). A conta de bateria continua linkada UMA
		   vez, mais abaixo, na frase que ja existia. */
		$url_filha = rodametria_casca_url_do_slug( $pagina['slug'] );
		$rotulo    = isset( $mae['rotulo_do_botao_da_filha'] )
			? (string) $mae['rotulo_do_botao_da_filha'] : '';
		if ( '' !== $url_filha && '' !== $rotulo ) {
			$html .= '<p><a class="rdm-molde-cartao-botao" href="'
				. esc_url( $url_filha . '#comprar' ) . '">'
				. esc_html( $rotulo ) . '</a></p>';
		}

		$html .= '</li>';
	}

	/* 16.5, e a nota dela: o cartao da pagina que ainda nao nasceu NAO e link, e
	   a frase diz a CAUSA medida em vez de prometer data. "Em breve" de
	   categoria nao e a frase proibida pela secao 7 — aquela e "link de loja em
	   breve", dentro do bloco de compra, e nao existe aqui. */
	if ( $faltam ) {
		$html .= '<li class="rdm-cartao rdm-cartao-mudo"><h2>Ainda não nasceram</h2><ul>';
		foreach ( $faltam as $f ) {
			$html .= '<li><strong>' . esc_html( $f['consulta'] ) . '</strong> — '
				. esc_html( $f['causa'] ) . '</li>';
		}
		$html .= '</ul></li>';
	}
	$html .= '</ul>';

	if ( ! empty( $mae['o_que_falta_dizer'] ) ) {
		$html .= '<p>' . esc_html( (string) $mae['o_que_falta_dizer'] ) . '</p>';
	}

	/* OS TRES NUMEROS. Eles nao sao enchimento de pagina: sao o produto desta
	   casa, escritos na secao que lista as familias porque e ali que a pessoa
	   decide qual familia olhar. Entraram depois de a conta do corpo medir
	   1.253 caracteres contra o piso de 1.500 que a secao 8 cobra de pagina de
	   dominio novo — e o conserto de pagina fina nunca e texto a mais, e o
	   texto que faltava. */
	if ( ! empty( $mae['o_que_decide'] ) ) {
		$html .= '<h2>' . esc_html( (string) $mae['o_que_decide_rotulo'] ) . '</h2>';
		$html .= '<dl class="rdm-escolher">';
		$moldes_carga = ( isset( $mae['carga'] ) && is_array( $mae['carga'] ) )
			? $mae['carga'] : array();
		$frase_carga  = rdm_produto_frase_da_carga_agregada( $ag, $moldes_carga );
		foreach ( (array) $mae['o_que_decide'] as $item ) {
			/* O PREENCHEDOR DA MAE — 04/11/2026. Este laco servia a prosa CRUA, e
			   era por isso que a afirmacao da carga estava escrita a mao aqui: nao
			   havia por onde um molde entrar. Molde cru na tela e reprovado pelo
			   `conferir-produto-no-ar.py`, que ja varre `{...}` nesta pagina. */
			$porque = str_replace( '{FRASE_DA_CARGA_AGREGADA}', $frase_carga,
				(string) $item['porque'] );
			$html .= '<dt>' . esc_html( $item['numero'] ) . '</dt>';
			$html .= '<dd>' . esc_html( $porque ) . '</dd>';
		}
		$html .= '</dl>';
	}

	/* AS TRES CONTAS, UMA POR NUMERO — 07/12/2026.
	   Este paragrafo dava UMA conta, a de bateria, e as telhas acima sao TRES:
	   potencia e velocidade, watt-hora, carga maxima. Medido no ar as 19h2xZ de
	   07/12/2026, no `<main>` servido desta pagina: 7 links de miolo, e
	   `/peso-maximo-patinete-eletrico/` nao estava entre eles — a secao de NIVEL
	   1 do silo de compra servia ZERO link, de qualquer tipo, para a ferramenta
	   que responde a terceira telha, enquanto a telha dela termina dizendo *"a
	   pagina de cada familia diz, linha por linha, qual titulo declarou e qual
	   nao"*. A telha da potencia tem o mesmo problema com a F1: ela nomeia a
	   categoria legal — a pergunta que a home responde — e o unico link para a
	   home nesta pagina era o `Inicio` do breadcrumb, que e navegacao e nao
	   ancora editorial.
	   A 16.4(d) manda ferramenta e texto que a explica se linkarem NO CORPO, e as
	   tres telhas sao, uma a uma, as tres ferramentas desta ilha. Os rotulos sao
	   a pergunta na lingua de quem pilota, como o VOZ.md manda, e nao a consulta
	   de produto — a ancora na consulta e da listagem de filhas (16.4a), que fica
	   acima e nao se toca. Cada link degrada calado se a pagina dele nao estiver
	   no ar. */
	$contas = array();
	/* A ANCORA DA F1 PROMETE PLACA E REGISTRO, E NUNCA CNH — e o portao
	   `teste-afirmacao-de-tela.py` reprovou a primeira versao desta linha, que
	   dizia *"se esse eletrico precisa de CNH e placa"*, na mesma passada em que
	   ela foi escrita. Ele estava certo: a resolucao que a F1 le decide
	   categoria, placa, registro, licenciamento e capacete, e NAO tem artigo
	   nenhum sobre habilitacao — quem decide isso e o Codigo de Transito, que
	   esta ilha ainda nao leu na fonte. Ancora e promessa: prometer CNH aqui
	   seria mandar a pessoa para a pagina que recusa justamente essa resposta. */
	$c_f1 = rodametria_casca_link( 'inicio', 'se esse elétrico precisa de placa e registro' );
	if ( '' !== $c_f1 ) {
		$contas[] = $c_f1;
	}
	$c_f2 = rodametria_casca_link( 'autonomia-patinete-eletrico',
		'quantos km o elétrico faz de verdade' );
	if ( '' !== $c_f2 ) {
		$contas[] = $c_f2;
	}
	$c_f3 = rodametria_casca_link( 'peso-maximo-patinete-eletrico',
		'se o modelo aguenta você e a mochila' );
	if ( '' !== $c_f3 ) {
		$contas[] = $c_f3;
	}
	if ( $contas ) {
		/* A FRASE ACOMPANHA A CONTAGEM, nunca afirma tres de cabeca: se uma das
		   paginas sair do ar o link dela nao sai, e texto que diz "as tres contas"
		   com duas na lista e o numero de tela digitado — a cicatriz mais cobrada
		   desta ilha. */
		$abertura = ( 1 === count( $contas ) )
			? 'Antes de fechar a compra, faça a conta: '
			: 'Antes de fechar a compra, faça as contas: ';
		$ult  = array_pop( $contas );
		$lista = $contas ? implode( ', ', $contas ) . ' e ' . $ult : $ult;
		$html .= '<p>' . $abertura . $lista . '.</p>';
	}

	if ( ! empty( $mae['como_sabemos'] ) ) {
		$corpo = '';
		foreach ( (array) $mae['como_sabemos'] as $t ) {
			$corpo .= '<p>' . esc_html( $t ) . '</p>';
		}
		$html .= rodametria_casca_dobra( 'Como sabemos', $corpo );
	}

	$html .= '</div>';

	return $html;
}
}

if ( ! function_exists( 'rdm_produto_familias_que_faltam' ) ) {
/**
 * As familias que a mae nomeia e que ainda nao tem pagina, com a causa CURTA.
 *
 * A causa longa e medida mora em `dados/consultas-de-produto.json`, que NAO vai
 * para o site (`publicar: false`): ela e cheia de vocabulario de bastidor que a
 * 32.4 proibe na pagina publica. O que vai para a tela e a frase de leitor, e
 * ela mora na camada declarada ao lado da familia.
 */
function rdm_produto_familias_que_faltam() {
	$ed = rdm_produto_editorial();

	return ( ! empty( $ed['mae']['familias_que_faltam'] ) && is_array( $ed['mae']['familias_que_faltam'] ) )
		? $ed['mae']['familias_que_faltam'] : array();
}
}

add_shortcode( 'rodametria_veiculos', 'rdm_produto_mae_html' );

/* ---------------------------------------------------------------------------
 * A DATA QUE ESTAS PAGINAS PUBLICAM, pendurada no filtro da casca (item 2 do
 * despacho de 04/11/2026). O mecanismo e o comentario estao em
 * `rodametria_casca_data_da_pagina()`; aqui fica so o que e DESTE snippet.
 *
 * A FILHA: `colhido_em` da sua propria vitrine — o MESMO campo que a prosa
 * imprime como {DATA} em `colhido_em_br` ("os 16 anuncios que a gente conferiu
 * em 04/11/2026"). Um fato, uma fonte (20.7).
 *
 * A MAE: a MAIS RECENTE das datas das filhas, e nao a unica. A caixa dela ja
 * trata os dois mundos — `data_igual` quando as filhas foram lidas no mesmo dia
 * e `data_divergente` quando nao — e `dateModified` nao tem dois mundos: a
 * pergunta que ele responde e "quando esta pagina mudou pela ultima vez", e a
 * mae muda no dia em que QUALQUER filha e recolhida. Com datas divergentes, a
 * mais antiga seria falsa.
 * ------------------------------------------------------------------------- */
/* A GUARDA DO PRIMEIRO-VENCE SAIU EM 23/11/2026, e aqui ela tinha um efeito a
   mais do que nas irmas: a MAE desta secao ja compunha a data pelo MAIS RECENTE
   das filhas — a receita certa — e ainda assim se calava inteira se outro
   snippet tivesse respondido antes. A composicao agora e a mesma nos dois
   niveis, e mora em UM lugar (`rodametria_casca_data_mais_recente`).

   E A MAE GANHOU A FILHA DEGRADADA NA CONTA (23/11/2026): ate hoje ela somava
   so `paginas_prontas()`, e a filha que perdeu a vitrine nao movia a data da
   mae — mesmo sendo a MAE quem passou a lista-la desde esta mesma passada. A
   mae muda no dia em que QUALQUER filha e recolhida, e recolher sem alcancar o
   piso tambem e recolher: foi o que mudou na pagina da moto hoje. */
/* A DATA QUE O `dateModified` RECEBE E A DO QUE A PAGINA SERVE, E ELA NAO E O
   `colhido_em` (10/12/2026). As duas respondem perguntas diferentes:
   `colhido_em` diz QUANDO A BUSCA FOI FEITA — e e ele que a prestacao de contas
   imprime ao leitor —, e `dateModified` diz QUANDO A PAGINA MUDOU. Eram o mesmo
   campo, e o dia em que um cartao ganhou preco mais novo que a busca (a volta da
   quarentena de hoje; antes dela, `aplicar-preco-remedido.py`) a moto foi ao ar
   servindo *"(preco de 10/12/2026)"* com `dateModified: 2026-12-09`. Quem pegou
   foi o portao de ar, com a frase certa: "a pagina exibe dado mais novo do que a
   propria modificacao". O campo derivado mora no gerador da vitrine, com a
   procedencia escrita ao lado (`data_da_pagina_de_onde`), e aqui ele e LIDO —
   derivar de novo seria a segunda conta do mesmo numero que a 20.7 proibe. O
   `colhido_em` fica como RESERVA para vitrine gravada antes deste campo existir. */
add_filter( 'rodametria_data_da_pagina', function ( $data, $slug ) {
	$prontas = rdm_produto_paginas_prontas();

	/* A LEITURA DO CAMPO MORA DENTRO DESTE CALLBACK, e nao numa funcao ao lado,
	   por uma razao de INSTRUMENTO que ja custou uma passada: o
	   `teste-data-da-pagina.php` recorta do fonte APENAS a chamada
	   `add_filter(...)` deste gancho e a executa com `eval` — funcao auxiliar
	   declarada fora dela nao existe no mundo do portao, e a primeira versao
	   deste conserto morreu em `Call to undefined function`. Regua que executa
	   um recorte do codigo so ve o que esta dentro do recorte. */
	$da_vitrine = function ( $vitrine ) {
		if ( ! is_array( $vitrine ) ) {
			return '';
		}
		if ( ! empty( $vitrine['data_da_pagina'] ) ) {
			return (string) $vitrine['data_da_pagina'];
		}

		return ! empty( $vitrine['colhido_em'] ) ? (string) $vitrine['colhido_em'] : '';
	};

	foreach ( $prontas as $pagina ) {
		$minha = $da_vitrine( isset( $pagina['vitrine'] ) ? $pagina['vitrine'] : null );
		if ( $pagina['slug'] === $slug && '' !== $minha ) {
			return rodametria_casca_data_mais_recente( $data, $minha );
		}
	}

	if ( RODAMETRIA_PRODUTO_SECAO === $slug ) {
		foreach ( $prontas as $pagina ) {
			$minha = $da_vitrine( isset( $pagina['vitrine'] ) ? $pagina['vitrine'] : null );
			if ( '' !== $minha ) {
				$data = rodametria_casca_data_mais_recente( $data, $minha );
			}
		}
		foreach ( rdm_produto_nao_nasceram() as $ident => $linha ) {
			/* SO A DEGRADADA QUE ESTA NO AR: consulta declarada que nunca nasceu
			   nao e pagina desta secao, e a data dela nao muda a mae. A trava e
			   a mesma de `paginas_no_ar()` e nao uma segunda. */
			if ( isset( rdm_produto_paginas_no_ar()[ $ident ] )
				&& ! empty( $linha['colhido_em'] ) ) {
				$data = rodametria_casca_data_mais_recente( $data,
					(string) $linha['colhido_em'] );
			}
		}

		return $data;
	}

	/* A PAGINA QUE EXISTE E ESTA SEM VITRINE (18/11/2026). Sem este ramo ela
	   fica sem `dateModified`, e sem ele a casca nao serve o `WebPage` — foi
	   uma das 6 afirmacoes com que `conferir-no-ar.py` reprovou a moto naquele
	   dia. A data e a da ULTIMA TENTATIVA de coleta daquela consulta, que e o
	   que de fato mudou na pagina: ela foi medida hoje e hoje nao alcancou o
	   piso. Dizer a data da vitrine velha seria afirmar frescor de um conteudo
	   que saiu do ar.

	   ELA SAI DE `nao_nasceram`, NA VITRINE, E A PRIMEIRA VERSAO DESTE RAMO IA
	   LER `anuncios-por-consulta` — QUE NAO EXISTE NO AR. Aquele dado tem
	   `publicar: false` no manifest, logo nao e gravado como option e
	   `rodametria_casca_banco()` devolve `null` para ele; o ramo rodava, nao
	   achava nada, devolvia cadeia vazia e a pagina continuou sem
	   `dateModified` depois do desembarque da revisao 109. O `id` dele aparece
	   no manifest como o de qualquer outro dado, e quem escreveu isto leu a
	   PRESENCA DO ID como publicacao sem olhar o campo ao lado. A regra que
	   sobra: dado lido pelo snippet e dado com `publicar: true`, conferido no
	   manifest e nao no `ls` da pasta. */
	$fora = rdm_produto_declaradas_fora_da_vitrine();
	if ( isset( $fora[ $slug ] ) ) {
		$r = rdm_produto_nao_nasceram();
		if ( ! empty( $r[ $slug ]['colhido_em'] ) ) {
			return rodametria_casca_data_mais_recente( $data,
				(string) $r[ $slug ]['colhido_em'] );
		}
	}

	return $data;
}, 10, 2 );

/* ---------------------------------------------------------------------------
 * 7-b. A `Offer` DE UMA LINHA — A CAMADA DA MAQUINA DEIXA DE SER MENOS
 *      CUIDADOSA QUE A TELA (12/11/2026)
 *
 * ELA E FUNCAO NOMEADA, e nao mais um pedaco solto dentro do `wp_head`, por
 * uma razao de portao e nao de arrumacao: a escolha e decidida em PHP, e a
 * secao 8 do ARQUIPELAGO.md manda quem confere CHAMAR a funcao em vez de ler o
 * texto do arquivo. Dentro do fecho anonimo do `wp_head` ela nao era chamavel,
 * e o que media esta camada era SO o portao de ar — depois do desembarque, que
 * e o lugar mais caro de descobrir o defeito.
 *
 * OS DOIS DEFEITOS QUE ESTA FUNCAO NASCE CONSERTANDO, e nos dois a TELA estava
 * mais cuidadosa que o DADO. Medido no ar as 16h2xZ de 12/11/2026 em
 * `/veiculos/bicicleta-eletrica/`: as SEIS `Offer` serviam
 * `availability: InStock` e um `price` cru, enquanto a mesma pagina escrevia
 * "(preco de 04/11/2026)" ao lado do mesmo numero, na linha que o leitor le.
 *
 * (1) `availability: InStock` SAI, E A RAZAO E A QUE JA ESTAVA ESCRITA AQUI
 *     — ela so nao tinha sido levada ate o fim. O comentario anterior recusava
 *     o campo quando o piso sobe, porque "dizer que um resultado de busca esta
 *     em estoque e afirmar o que ninguem mediu". O mesmo vale para a FICHA:
 *     ficha EXISTIR nao e estar VENDENDO. A garantia real desta ilha e
 *     "nenhuma ficha foi medida esgotada na ultima leitura" — uma afirmacao
 *     DATADA, da ronda de 11/11/2026, que achou UMA ficha esgotada entre 24 —
 *     e `availability` nao tem onde pendurar data: e presente do indicativo,
 *     lido no dia em que o robo passar, que pode ser semanas depois. Sem o
 *     campo, o buscador nao recebe promessa nenhuma, que e a verdade.
 *     E O QUE NAO SE FAZ: `availabilityStarts` NAO e a saida. Ele afirma
 *     quando a disponibilidade COMECOU, e o que medimos foi um dia em que ela
 *     existia — nao o primeiro. Vocabulario emprestado para caber na data que
 *     temos e a mesma familia do numero digitado em outro traje.
 *
 * (2) O `price` GANHA DATA, pelo unico campo do vocabulario que diz uma data
 *     PASSADA sem prometer futuro: `priceSpecification.validFrom`.
 *     `priceValidUntil` NAO e a resposta e foi recusado por escrito — ele
 *     afirma validade FUTURA, e esta ilha nao sabe ate quando o preco vale;
 *     seria exatamente a promessa sem lastro que a secao 7 proibe. A data sai
 *     de `preco_colhido_em`, o campo ISO da linha, que e a MESMA fonte de onde
 *     a frase da tela e derivada no gerador (32.4-c): tres lugares, uma
 *     decisao, nenhuma data digitada.
 *
 * O `price` APARECE DUAS VEZES E ISSO E DELIBERADO: o de cima e o campo que o
 * buscador exige e o de dentro da `priceSpecification` e o datado. Os dois
 * saem da MESMA variavel, na mesma linha de codigo, entao nao ha mundo em que
 * discordem — e o portao cobra que sejam identicos, porque promessa de
 * mecanismo sem afirmacao e comentario, nao trava (20.7).
 * ------------------------------------------------------------------------- */

if ( ! function_exists( 'rdm_produto_oferta_de_linha' ) ) {
function rdm_produto_oferta_de_linha( $item ) {
	/* O TERCEIRO LUGAR QUE LIA A `url` CRUA, e o mais silencioso dos tres:
	   com a ficha morta, a `Offer` saia com `"url": ""` — dado estruturado
	   invalido que nenhum olho humano ve na pagina. */
	$escada = rodametria_casca_escada_de_compra( $item );

	/* SEM PRECO UTIL NAO EXISTE OFERTA, E A RECUSA MORA AQUI E NAO NO CHAMADOR
	   (12/11/2026, pela 32.6-b: "o conserto mora na casca e nao no chamador,
	   para ferramenta nova nascer sem poder cometer isto").
	   Ate hoje esta funcao era chamada so pela vitrine de produto, onde as 21
	   linhas tem preco — medido: zero sem preco, minimo R$ 1.030,00 —, e um
	   `preco_numero` ausente teria virado `"price": "0.00"`, que e a mentira
	   mais barata que esta camada pode contar. A F2 passa a chama-la hoje e
	   tem, no banco de hoje, UM cartao sem preco nenhum (Sousa Bike) e DOIS cujo
	   preco foi lido em OUTRA loja que a da saida — nos tres o campo chega vazio
	   de proposito, e aqui a resposta certa e nao declarar oferta. Pela 25.9,
	   chave ausente nao declara nada; `price: 0.00` declara que e de graca. */
	$cru = isset( $item['preco_numero'] ) ? $item['preco_numero'] : '';
	if ( '' === $cru || null === $cru || ! ( (float) $cru > 0 ) ) {
		return array();
	}
	$preco = number_format( (float) $cru, 2, '.', '' );

	$oferta = array(
		'@type'         => 'Offer',
		'price'         => $preco,
		'priceCurrency' => 'BRL',
	);
	if ( $escada['tem_saida'] ) {
		$oferta['url'] = $escada['url'];
	}

	/* A DATA E CONFERIDA NA FORMA ANTES DE IR, e a recusa e calada de
	   proposito: `validFrom` fora de AAAA-MM-DD e dado estruturado invalido, e
	   um campo ausente afirma menos que um campo errado. Quem denuncia a
	   ausencia e o portao — sem rede o `teste-oferta-datada.php`, no ar o
	   `conferir-produto-no-ar.py` —, nunca a pagina. */
	$colhido = isset( $item['preco_colhido_em'] ) ? (string) $item['preco_colhido_em'] : '';
	if ( 1 === preg_match( '/^\d{4}-\d{2}-\d{2}$/', $colhido ) ) {
		$oferta['priceSpecification'] = array(
			'@type'         => 'UnitPriceSpecification',
			'price'         => $preco,
			'priceCurrency' => 'BRL',
			'validFrom'     => $colhido,
		);
	}

	return $oferta;
}
}

/* ---------------------------------------------------------------------------
 * 8. JSON-LD — ItemList na pagina de produto (30.3) e FAQPage onde ha pergunta
 *
 * O BreadcrumbList nao se repete aqui: ele e da casca.
 * ------------------------------------------------------------------------- */

add_action( 'wp_head', function () {
	$opcoes = JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE;
	$pagina = rdm_produto_atual();

	if ( ! $pagina ) {
		/* A PAGINA DECLARADA SEM VITRINE TAMBEM TEM CAMADA DE MAQUINA
		   (20/11/2026). Ate hoje este laco saia aqui, e com ele saia o
		   `FAQPage` da URL de maior volume desta ilha — medido no ar nesta
		   manha, ZERO `FAQPage` nela contra um em cada irma.

		   SEM `ItemList`, E ISSO E DECISAO E NAO ESQUECIMENTO: nao ha produto
		   nesta pagina hoje, e `numberOfItems` em zero com `itemListElement`
		   vazio e dado estruturado dizendo "lista de nada" — a mesma razao pela
		   qual `offers` so entra quando ha oferta, dez linhas abaixo. */
		$slug = rodametria_casca_slug_atual();
		$fora = rdm_produto_declaradas_fora_da_vitrine();
		if ( ! isset( $fora[ $slug ] ) ) {
			return;
		}
		$voz  = rdm_produto_voz_sem_vitrine( $fora[ $slug ] );
		$pares = isset( $voz['perguntas'] ) ? $voz['perguntas'] : array();
		$mains = rdm_produto_faq_mainentity( $pares );
		if ( $mains ) {
			$faq = array(
				'@context'   => 'https://schema.org',
				'@type'      => 'FAQPage',
				'mainEntity' => $mains,
			);
			echo '<script type="application/ld+json">' . wp_json_encode( $faq, $opcoes )
				. "</script>\n";
		}

		return;
	}
	$d = $pagina['declarado'];

	$itens = array();
	foreach ( $pagina['vitrine']['linhas'] as $i => $item ) {
		$oferta = rdm_produto_oferta_de_linha( $item );

		$produto = array(
			'@type' => 'Product',
			/* A CAMADA DA MAQUINA NAO E MENOS CUIDADOSA QUE A TELA (32.4-c), E A
			   REGUA DE AFIRMACAO MEDE AS DUAS: o `name` passa pela MESMA citacao
			   do cartao e da tabela. Sem isto o `ItemList` afirmaria, em dado
			   estruturado, o que a tela ja nao afirma — que e o defeito da
			   32.4-c com o sinal invertido. */
			'name'  => rodametria_casca_nome_de_anuncio( $item['nome'] ),
		);
		/* `offers` SO QUANDO HA OFERTA (12/11/2026). Com a recusa da secao 7-b,
		   um item sem preco util devolve `array()`, e `"offers": []` seria dado
		   estruturado dizendo "nenhuma oferta" onde o certo e nao dizer nada. */
		if ( $oferta ) {
			$produto['offers'] = $oferta;
		}
		if ( ! empty( $item['imagem']['url'] ) ) {
			$produto['image'] = $item['imagem']['url'];
		}
		$itens[] = array(
			'@type'    => 'ListItem',
			'position' => $i + 1,
			'item'     => $produto,
		);
	}

	$lista = array(
		'@context'        => 'https://schema.org',
		'@type'           => 'ItemList',
		'name'            => $d['h1'],
		'description'     => $d['description'],
		'numberOfItems'   => count( $itens ),
		'itemListElement' => $itens,
	);

	/* O PAR JA PREENCHIDO VAI PARA O CONSTRUTOR UNICO (32.4): quem preenche o
	   molde e esta funcao, que tem a vitrine na mao; quem monta o `Question` e
	   `rdm_produto_faq_mainentity()`, que e o mesmo das paginas sem vitrine. */
	$pares = array();
	foreach ( (array) $d['perguntas'] as $q ) {
		$pares[] = array(
			'pergunta' => rdm_produto_preencher( $q['pergunta'], $pagina ),
			'resposta' => rdm_produto_preencher( $q['resposta'], $pagina ),
		);
	}
	$perguntas = rdm_produto_faq_mainentity( $pares );
	$faq = array(
		'@context'   => 'https://schema.org',
		'@type'      => 'FAQPage',
		'mainEntity' => $perguntas,
	);

	echo '<script type="application/ld+json">' . wp_json_encode( $lista, $opcoes ) . "</script>\n";
	if ( $perguntas ) {
		echo '<script type="application/ld+json">' . wp_json_encode( $faq, $opcoes ) . "</script>\n";
	}
}, 20 );

/* ---------------------------------------------------------------------------
 * 9. A FOLHA — no rodape, nunca dentro do shortcode (secao 8)
 *
 * Ela redecora o MINIMO: os componentes do molde sao da casca, e a 32.5-c
 * aprendeu no Clube do Mosaico que folha de snippet que redecora a caixa do
 * molde vence por ordem de carga e desfaz a regra de telefone. Daqui so saem as
 * classes que SO existem nesta familia de pagina.
 * ------------------------------------------------------------------------- */

add_action( 'wp_footer', function () {
	if ( ! rdm_produto_atual() && ! is_page( RODAMETRIA_PRODUTO_SECAO ) ) {
		return;
	}
	?>
<?php rodametria_casca_abrir_folha(); ?>
body.rdm .rdm-tabela-rolo{overflow-x:auto;-webkit-overflow-scrolling:touch}
body.rdm .rdm-tabela-nota,body.rdm .rdm-recusas{font-size:.9rem;color:var(--rdm-legenda)}
/* A CELULA SEM SAIDA e a LINHA DO PISO, as duas de 30/10/2026. A celula nao e
   alerta: e ausencia, e cor de alerta aqui gritaria sobre o que o leitor nao
   pode resolver. A linha do piso copia a `.rdm-molde-cartao-todos` da casca de
   proposito — e a MESMA frase no mesmo papel, uma vez por pagina em vez de uma
   por cartao, porque o piso e da consulta e nao do anuncio. */
body.rdm .rdm-tabela-sem-saida{color:var(--rdm-legenda);font-size:.875rem}
body.rdm .rdm-tabela-piso{margin:0 0 var(--rdm-e4);font-size:.9rem}
body.rdm .rdm-tabela-piso a{color:var(--rdm-legenda);text-decoration:underline}
/* A LINHA DO PISO DA CAIXA DE AUSENCIA (19/11/2026). Ela NAO copia a
   `.rdm-tabela-piso` acima: aquela e a linha discreta embaixo de uma tabela que
   ja serve 16 botoes de compra, e esta e a UNICA saida de compra da pagina. Pelo
   mesmo motivo o link nao vem na cor de legenda — legenda e o traje do que e
   secundario, e aqui nao ha nada de que ele seja secundario. */
body.rdm .rdm-caixa-piso{margin:0 0 var(--rdm-e3)}
body.rdm .rdm-caixa-piso a{font-weight:600}
body.rdm .rdm-caixa-piso-sem{color:var(--rdm-legenda);font-size:.9rem}
body.rdm .rdm-escolher{margin:0}
body.rdm .rdm-escolher dt{font-family:"Barlow Semi Condensed",Barlow,sans-serif;font-weight:700;margin-top:1rem}
body.rdm .rdm-escolher dd{margin:.25rem 0 0}
body.rdm .rdm-malha{margin:2rem 0}
body.rdm .rdm-malha ul{list-style:none;padding:0;margin:0}
body.rdm .rdm-malha li{padding:.5rem 0;border-top:1px solid var(--rdm-traco)}
body.rdm .rdm-cartoes{list-style:none;padding:0;margin:1.5rem 0;display:grid;gap:1rem}
body.rdm .rdm-cartao{border:1px solid var(--rdm-traco);background:var(--rdm-superficie);padding:1rem}
body.rdm .rdm-cartao h2{margin:0 0 .5rem;font-size:1.15rem}
body.rdm .rdm-cartao p{margin:0}
body.rdm .rdm-cartao-mudo ul{margin:.5rem 0 0;padding-left:1.1rem}
body.rdm .rdm-cartao-mudo li{padding:.25rem 0}
@media (min-width:52rem){body.rdm .rdm-cartoes{grid-template-columns:repeat(2,minmax(0,1fr))}}
<?php rodametria_casca_fechar_folha( 'rodametria-produto-css' ); ?>
	<?php
}, 30 );

/* ---------------------------------------------------------------------------
 * 10. INSTALACAO — pelo gancho da casca, nunca em toda requisicao
 *
 * A mae nasce primeiro: o pai tem de existir antes da filha, senao a 16.2
 * ("pagina sem pai e defeito e nao publica") e a trilha da 16.3 saem erradas.
 * ------------------------------------------------------------------------- */

add_filter( 'rodametria_instalar', function ( $relato ) {
	$ed = rdm_produto_editorial();
	if ( empty( $ed['mae'] ) ) {
		$relato[] = 'produto: ERRO — a camada declarada nao chegou';

		return $relato;
	}

	$mae = rodametria_casca_garantir_pagina(
		RODAMETRIA_PRODUTO_SECAO,
		(string) $ed['mae']['titulo'],
		'[rodametria_veiculos]' );

	if ( empty( $mae['id'] ) ) {
		$relato[] = 'veiculos: ERRO — ' . ( isset( $mae['erro'] ) ? $mae['erro'] : 'sem id' );

		return $relato;
	}
	$relato[] = 'veiculos: #' . $mae['id'] . ' (' . $mae['slug'] . ')'
		. ( empty( $mae['slug_ok'] ) ? ' — ATENCAO: slug divergente' : '' );

	foreach ( rdm_produto_paginas_prontas() as $pagina ) {
		$p = rodametria_casca_garantir_pagina(
			$pagina['slug'],
			(string) $pagina['declarado']['titulo'],
			'[rodametria_produto]',
			(int) $mae['id'] );
		if ( empty( $p['id'] ) ) {
			$relato[] = 'produto/' . $pagina['slug'] . ': ERRO — '
				. ( isset( $p['erro'] ) ? $p['erro'] : 'sem id' );
			continue;
		}
		$relato[] = 'produto/' . $pagina['slug'] . ': #' . $p['id'] . ' (' . $p['slug'] . ')'
			. ( empty( $p['slug_ok'] ) ? ' — ATENCAO: slug divergente' : '' );
	}

	return $relato;
}, 20 );
