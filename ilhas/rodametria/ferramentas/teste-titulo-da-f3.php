<?php
/**
 * TESTE DO TITULO DA F3 — O CAMPO QUE O GOOGLE GUARDA, E ELE NAO TINHA UMA
 * AFIRMACAO SOBRE SI DESDE QUE NASCEU EM 10/12/2026.
 *
 * POR QUE ELE NASCE AGORA: em 24/12/2026 o item 1 do despacho da leitura
 * semanal de 23/12 reescreveu este titulo, e a funcao que o decide — quatro
 * numeros derivados do banco, um teto de 160 caracteres cobrado por dentro,
 * uma forma degradada sem banco e, desde hoje, uma concordancia de plural —
 * estava sem portao nenhum. A secao 8 do ARQUIPELAGO.md e literal sobre isto, e
 * a licao desta ilha e mais curta: portao que nao existe nao reprova nada.
 *
 * ESTE PORTAO E PHP porque o titulo e decidido em PHP, entao ele CHAMA a funcao
 * e le a frase que o leitor recebe. Uma regua em Python sobre o texto do arquivo
 * conferiria a FORMA do fonte, nao a frase.
 *
 * E ELE SE PROVA ANTES DE JULGAR: o primeiro caso da bateria e o titulo que
 * estava NO AR as 10h2xZ de 24/12/2026 — "Quantos quilos um patinete eletrico
 * aguenta? As fichas que declaram dizem 120 kg" — e ele TEM de ser reprovado
 * pelas duas reguas que fizeram este portao nascer. Portao que nao reprova o
 * defeito que o fez nascer e portao inerte, e a bancada desta ilha chama inerte
 * por esse nome.
 *
 * AS DUAS REGUAS, ESCRITAS AQUI E NAO IMPORTADAS DE QUEM PRODUZ A FRASE:
 *
 *   (a) O TITULO DIZ AS PALAVRAS DA CONSULTA QUE A PAGINA GANHA. `peso maximo`
 *       e `patinete eletrico` — a consulta medida em 1,0 na janela 15->21/12 —
 *       tem de estar nele, e `patinete eletrico` tambem porque esta pagina e de
 *       patinete e so dela.
 *
 *   (b) O TITULO NAO SE OFERECE PARA OUTRA FAMILIA DE VEICULO. A construcao
 *       `quantos quilos ... aguenta` e por onde esta pagina foi servida a
 *       `moto eletrica aguenta quantos quilos` em 53,0, e impressao em 53,0 e
 *       impressao gasta. A regua nao proibe a PALAVRA `aguenta` — ela e do
 *       `VOZ.md` e segue no corpo —, proibe a construcao no TITULO.
 *
 * E MAIS TRES, QUE SAO DA FUNCAO E NAO DO DESPACHO: o numero nunca e inventado
 * (sem banco, sem teto ou com zero declarantes, o titulo sai SEM numero), a
 * description nunca passa de 160 caracteres em mundo nenhum, e o plural
 * concorda com quantos declaram (32.8).
 */

foreach (array('add_filter', 'add_action', 'add_shortcode', 'register_activation_hook') as $f) {
	if (!function_exists($f)) { eval("function $f(){ return true; }"); }
}
if (!function_exists('esc_html')) {
	function esc_html($s) { return htmlspecialchars((string) $s, ENT_QUOTES); }
	function esc_attr($s) { return htmlspecialchars((string) $s, ENT_QUOTES); }
	function esc_url($s) { return (string) $s; }
	function is_page($s = null) { return false; }
	function get_option($k, $d = false) { return $d; }
	function update_option($k, $v) { return true; }
	function wp_json_encode($v) { return json_encode($v, JSON_UNESCAPED_UNICODE); }
	function date_i18n($fmt, $ts) { return date($fmt, $ts); }
}

$RAIZ = dirname(__DIR__);

/** O BANCO QUE A FUNCAO LE E DESTE PORTAO: a bateria fabrica o mundo. */
$GLOBALS['RDM_BANCO_DO_TESTE'] = null;
if (!function_exists('rodametria_casca_banco')) {
	function rodametria_casca_banco($id) { return $GLOBALS['RDM_BANCO_DO_TESTE']; }
}

/**
 * Carrega UMA funcao de um snippet, equilibrando chaves. Nao carrega o snippet
 * inteiro de proposito: ele registra filtros do WordPress ao ser lido.
 */
function carregar_funcao($src, $nome) {
	$i = strpos($src, "function $nome(");
	if ($i === false) { return false; }
	$j = strpos($src, '{', $i);
	$n = 0;
	for ($k = $j; $k < strlen($src); $k++) {
		if ($src[$k] === '{') { $n++; }
		elseif ($src[$k] === '}') { $n--; if ($n === 0) { break; } }
	}
	eval(substr($src, $i, $k - $i + 1));
	return true;
}

$f3 = file_get_contents($RAIZ . '/snippets/rodametria-f3.php');

/* A CONSTANTE DO ID DO BANCO E LIDA DO FONTE, NUNCA COPIADA PARA CA (20.7):
   duas declaracoes do mesmo nome comecam iguais e so uma sobe. */
if (preg_match("/define\(\s*'RODAMETRIA_ID_DADOS_F3'\s*,\s*'([^']+)'\s*\)/", $f3, $m)) {
	define('RODAMETRIA_ID_DADOS_F3', $m[1]);
} else {
	print("REPROVADO: nao achei o define de RODAMETRIA_ID_DADOS_F3 no snippet da F3\n");
	exit(1);
}

$falhas = array();
$afirmacoes = 0;
function afirma($cond, $msg) {
	global $falhas, $afirmacoes;
	$afirmacoes++;
	if (!$cond) { $falhas[] = $msg; }
}

foreach (array('rodametria_f3_numero', 'rodametria_f3_meta_numero',
		'rodametria_f3_titulo_e_description') as $nome) {
	$ok = carregar_funcao($f3, $nome);
	afirma($ok, sprintf('nao achei a funcao %s no snippet da F3 — o titulo desta pagina '
		. 'deixou de ser derivado do banco', $nome));
	if (!$ok) {
		print("REPROVADO: " . end($falhas) . "\n");
		exit(1);
	}
}

/* ---------------------------------------------------------------------------
 * AS REGUAS. Escritas aqui, a mao.
 * ------------------------------------------------------------------------- */

/** Sem acento e sem caixa, para a regua nao depender de como a frase se escreve. */
function rdm_cru($s) {
	$de = array('á','à','â','ã','é','ê','í','ó','ô','õ','ú','ü','ç');
	$pa = array('a','a','a','a','e','e','i','o','o','o','u','u','c');
	return str_replace($de, $pa, mb_strtolower($s, 'UTF-8'));
}

/** (a) As palavras da consulta que esta pagina ganha. */
function rdm_falta_a_consulta_que_ganha($titulo) {
	$faltam = array();
	foreach (array('peso maximo', 'patinete eletrico') as $exigida) {
		if (false === strpos(rdm_cru($titulo), $exigida)) { $faltam[] = $exigida; }
	}
	return $faltam;
}

/**
 * (b) A construcao que serve esta pagina a outra familia de veiculo.
 *
 * E A CONSTRUCAO, NAO A PALAVRA: `aguenta` sozinha passa — ela e do `VOZ.md` e
 * o corpo a usa —, e o que reprova e `quantos quilos` junto de `aguenta`, em
 * qualquer ordem, que e a forma literal da consulta de moto medida em 53,0.
 */
function rdm_se_oferece_a_outra_familia($titulo) {
	$c = rdm_cru($titulo);
	return false !== strpos($c, 'quantos quilos') && false !== strpos($c, 'aguenta');
}

/* ---------------------------------------------------------------------------
 * A PROVA DE QUE O PORTAO MORDE: o titulo que estava no ar hoje de manha.
 * ------------------------------------------------------------------------- */

$no_ar_hoje = 'Quantos quilos um patinete elétrico aguenta? As fichas que declaram dizem 120 kg';
afirma(array('peso maximo') === rdm_falta_a_consulta_que_ganha($no_ar_hoje),
	sprintf('a regua (a) nao acha a falta que fez este portao nascer: o titulo de hoje de '
		. 'manha nao diz `peso maximo` e a regua devolveu %s',
		json_encode(rdm_falta_a_consulta_que_ganha($no_ar_hoje), JSON_UNESCAPED_UNICODE)));
afirma(rdm_se_oferece_a_outra_familia($no_ar_hoje),
	'a regua (b) nao reprova o titulo que serviu esta pagina de PATINETE a '
		. '`moto eletrica aguenta quantos quilos` em 53,0 — portao inerte');

/* E O MUNDO QUE NAO PODE ESCAPAR: `aguenta` sozinha NAO reprova. */
afirma(!rdm_se_oferece_a_outra_familia('O patinete aguenta você e a mochila?'),
	'a regua (b) reprova a palavra `aguenta` sozinha, que e do VOZ.md e segue no corpo — '
		. 'regua larga demais e regua que alguem passa a ignorar');
afirma(!rdm_se_oferece_a_outra_familia('Peso máximo de patinete elétrico: 120 kg nas fichas que declaram'),
	'a regua (b) reprova o titulo novo, que nao tem a construcao nenhuma');

/* ---------------------------------------------------------------------------
 * OS MUNDOS DA FUNCAO. Cada um fabricado, e o dado de hoje e UM deles.
 * ------------------------------------------------------------------------- */

/** O banco como a option o entrega. */
function rdm_banco($teto, $quantos, $total, $margem = 10) {
	return array(
		'margem_pct' => $margem,
		'compra'     => array(
			'teto_do_banco_kg'         => $teto,
			'quantos_declaram_carga'   => $quantos,
			'total_registros_veiculos' => $total,
		),
	);
}

$mundos = array(
	// nome, banco, espera_numero
	array('o banco de hoje: 3 de 17 declaram, teto 120', rdm_banco(120, 3, 17), true),
	array('um declarante so', rdm_banco(120, 1, 17), true),
	array('teto com casa decimal e banco grande', rdm_banco(137.5, 12, 240), true),
	array('o teto que a leitura de 23/12 aponta como o que falta colher', rdm_banco(150, 5, 17), true),
	array('ZERO declarante: nao ha numero a prometer', rdm_banco(120, 0, 17), false),
	array('teto nulo com declarante contado', rdm_banco(null, 3, 17), false),
	array('sem banco nenhum (instalacao, option nao gravada)', null, false),
	array('banco sem a chave `compra`', array('margem_pct' => 10), false),
	array('`compra` que nao e vetor', array('margem_pct' => 10, 'compra' => 'nada'), false),
);

foreach ($mundos as $m) {
	list($nome, $banco, $espera_numero) = $m;
	$GLOBALS['RDM_BANCO_DO_TESTE'] = $banco;
	$r = rodametria_f3_titulo_e_description();

	afirma(is_array($r) && isset($r['titulo'], $r['description']),
		sprintf('%s: a funcao nao devolveu as duas chaves', $nome));
	if (!is_array($r) || !isset($r['titulo'], $r['description'])) { continue; }

	$t = $r['titulo'];

	// (a) em TODO mundo, inclusive na forma degradada (32.9).
	$faltam = rdm_falta_a_consulta_que_ganha($t);
	afirma(array() === $faltam,
		sprintf('%s: o titulo %s nao diz %s', $nome, json_encode($t, JSON_UNESCAPED_UNICODE),
			implode(' nem ', $faltam)));

	// (b) em TODO mundo.
	afirma(!rdm_se_oferece_a_outra_familia($t),
		sprintf('%s: o titulo %s carrega a construcao que serve esta pagina a consulta de '
			. 'MOTO', $nome, json_encode($t, JSON_UNESCAPED_UNICODE)));

	// O NUMERO NUNCA E INVENTADO.
	$tem_numero = (bool) preg_match('/\d/u', $t);
	afirma($tem_numero === $espera_numero,
		sprintf('%s: o titulo %s %s numero e devia %s', $nome,
			json_encode($t, JSON_UNESCAPED_UNICODE),
			$tem_numero ? 'tem' : 'nao tem', $espera_numero ? 'ter' : 'nao ter'));

	/* O TETO DO TITULO, E ELE NASCEU DE UMA MUTACAO DESTA PROPRIA BATERIA
	   (24/12/2026): a mutacao 3 pos o numero no comeco e esticou o titulo para
	   103 caracteres, e as reguas (a), (b) e a do numero aprovaram as tres.
	   Numero no lugar certo de uma frase que a SERP corta nao resolve nada.
	   70 e o teto desta ilha: as quatro formas que a funcao produz hoje medem
	   64, 64, 66 e 67, entao ele cobra sem estar colado no dado de hoje. */
	$tt = mb_strlen($t, 'UTF-8');
	afirma($tt <= 70,
		sprintf('%s: o titulo tem %d caracteres (%s) — a SERP corta por volta de 60 e a '
			. 'promessa do numero mora no fim', $nome, $tt,
			json_encode($t, JSON_UNESCAPED_UNICODE)));

	// O TETO DA DESCRIPTION, COBRADO EM TODO MUNDO E NAO NO DE HOJE.
	$n = mb_strlen($r['description'], 'UTF-8');
	afirma($n <= 160,
		sprintf('%s: a description tem %d caracteres, acima do teto de 160 que o portao de '
			. 'ar cobra — e o estouro cairia no ar, nao aqui', $nome, $n));
	afirma($n >= 20, sprintf('%s: description de %d caracteres', $nome, $n));
}

/* O PLURAL CONCORDA COM QUEM O USA (32.8), e isto se le nas duas frases. */
$GLOBALS['RDM_BANCO_DO_TESTE'] = rdm_banco(120, 1, 17);
$um = rodametria_f3_titulo_e_description();
afirma(false !== strpos(rdm_cru($um['titulo']), 'na unica ficha que declara'),
	sprintf('com UM declarante o titulo diz %s: plural literal no campo que o Google guarda',
		json_encode($um['titulo'], JSON_UNESCAPED_UNICODE)));

$GLOBALS['RDM_BANCO_DO_TESTE'] = rdm_banco(120, 3, 17);
$tres = rodametria_f3_titulo_e_description();
afirma(false !== strpos(rdm_cru($tres['titulo']), 'nas fichas que declaram'),
	sprintf('com TRES declarantes o titulo diz %s',
		json_encode($tres['titulo'], JSON_UNESCAPED_UNICODE)));
afirma($um['titulo'] !== $tres['titulo'],
	'um declarante e tres declarantes produzem o MESMO titulo — a concordancia nao esta '
		. 'sendo decidida pelo numero');

/* O NUMERO SAI DO BANCO E NAO DE LITERAL: trocar o teto tem de trocar o titulo. */
$GLOBALS['RDM_BANCO_DO_TESTE'] = rdm_banco(150, 3, 17);
$outro = rodametria_f3_titulo_e_description();
afirma(false !== strpos($outro['titulo'], '150 kg'),
	sprintf('o teto do banco virou 150 e o titulo diz %s — numero literal no titulo',
		json_encode($outro['titulo'], JSON_UNESCAPED_UNICODE)));

/* O NUMERO SOBREVIVE AO CORTE DA SERP, que e o motivo de ele ter mudado de
   lugar: ~60 caracteres e onde o Google corta, e a promessa tem de caber. */
$GLOBALS['RDM_BANCO_DO_TESTE'] = rdm_banco(120, 3, 17);
$hoje = rodametria_f3_titulo_e_description();
$pos = mb_strpos($hoje['titulo'], '120 kg', 0, 'UTF-8');
afirma(false !== $pos && $pos <= 45,
	sprintf('o numero esta no caractere %s do titulo %s: na SERP ele seria cortado, e '
		. 'promessa cortada nao e promessa', var_export($pos, true),
		json_encode($hoje['titulo'], JSON_UNESCAPED_UNICODE)));

/* O TITULO DA F3 NAO E O <h1> DELA, e o <h1> e quem esta ganhando em 1,0: as
   duas declaracoes se parecem de proposito e nao podem ser a mesma. */
afirma('Peso máximo suportado por patinete elétrico' !== $hoje['titulo'],
	'o <title> ficou igual ao <h1> letra por letra');

printf("teste-titulo-da-f3: %d afirmacoes sobre %d mundo(s) fabricado(s), %d falha(s)\n",
	$afirmacoes, count($mundos), count($falhas));
foreach ($falhas as $f) { print("  REPROVADO: $f\n"); }
exit(count($falhas) ? 1 : 0);
