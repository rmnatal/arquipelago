<?php
/**
 * A CONTA DA PRESTACAO DE CONTAS FECHA NA TELA? (sem rede)
 *
 *     php ferramentas/teste-conta-da-prestacao.php
 *
 * POR QUE ELE EXISTE, COM URL E DATA (31.2)
 * =========================================
 * Medido as 10h3xZ de 09/12/2026 no HTML servido de
 * `https://rodametria.com.br/veiculos/patinete-eletrico/`, revisao 202. O
 * paragrafo `rdm-recusas`, que e a prestacao de contas da pagina, dizia:
 *
 *     "A mesma busca devolveu 60 ofertas, e 9 ficaram de fora: ... Outras 3
 *      sairam da lista depois dessa leitura ... E uma ficou de fora porque e a
 *      mesma oferta que a propria loja anuncia duas vezes ..."
 *
 * A tabela da mesma pagina tinha 49 linhas, contadas uma a uma pelo link de
 * afiliado de cada uma. A subtracao que o leitor faz de cabeca:
 *
 *     60 - 9 - 3 - 1 = 47       e a tabela tem 49
 *
 * A CAUSA: `aposentadas` chegava a tela do campo `ofertas_aposentadas`, que e o
 * ACUMULADO da quarentena desta consulta — tres anuncios, aposentados em
 * 11/11, 13/11 e 04/12 —, e so UM deles estava dentro das 60 ofertas lidas em
 * 08/12. O coletor ja tinha o numero certo, com nome proprio e com o aviso
 * escrito ao lado: `ofertas_aposentadas_nesta_coleta`, *"e o numero que faz a
 * soma da pagina fechar, e ele NAO e `ofertas_aposentadas`"*. A conta certa ja
 * era cobrada NO BANCO por `aplicar-aposentadoria-de-anuncio.py --conferir`
 * (`ofertas_lidas == anuncios + nesta_coleta`). O campo errado era lido um andar
 * acima, na travessia para a tela — 20.7 com o sinal de sempre: dois nomes para
 * o mesmo fato, a regua em um dos dois.
 *
 * E A FRASE ERRAVA A CRONOLOGIA JUNTO COM O NUMERO: *"sairam da lista depois
 * dessa leitura"* era falso para as tres, aposentadas em 11/11, 13/11 e 04/12,
 * todas ANTES da leitura de 08/12 que a frase diz postergar.
 *
 * POR QUE ELE E PHP, E NAO UMA REGUA EM PYTHON SOBRE O FONTE
 * ==========================================================
 * Porque a frase e decidida em PHP, e porque o defeito nao era de FORMA do
 * arquivo: o codigo estava legivel, comentado e com a intencao certa escrita no
 * comentario (*"sem este numero a conta nao fecha para quem a soma"*). O que
 * faltava era LER a frase que sai. Este portao CHAMA a funcao e extrai os
 * numeros do texto do leitor, nunca dos campos que o alimentam — e a licao de
 * metodo desta ilha, de 08/12/2026, e exatamente essa: portao que CONTA nao e
 * portao que LE.
 *
 * O QUE ELE COBRA
 * ===============
 * 1. A soma lida NA FRASE fecha: `lidas - recusadas - aposentadas_desta_leitura
 *    - repetidas == n`, com os numeros extraidos do portugues.
 * 2. `aposentadas_nesta_leitura` tem de ESTAR no `numeros` quando ha
 *    aposentadoria. Ausente nao e medido-e-zero.
 * 3. O acumulado nunca e menor que o desta leitura.
 * 4. Nenhum rotulo de causa chega a tela como slug (`_` ou `-` no meio de
 *    palavra), que e o defeito de 16/11/2026 nesta mesma funcao.
 * 5. As contagens por causa fecham com os totais que a frase publica.
 * 6. Quando ha acumulado, a frase diz que ele NAO entra na conta.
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

/** Carrega UMA funcao de um snippet, equilibrando chaves (mesmo molde do
 *  `teste-nota-de-preco.php`): o snippet inteiro registra filtros ao ser lido,
 *  e o que este portao julga sao duas funcoes puras. */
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

$produto = file_get_contents($RAIZ . '/snippets/rodametria-produto.php');
foreach (array('rdm_produto_causa_da_quarentena', 'rdm_produto_recusas_html') as $nome) {
	if (!carregar_funcao($produto, $nome)) {
		print("  REPROVADO: a funcao $nome nao existe em snippets/rodametria-produto.php\n");
		exit(1);
	}
}

$falhas = array();
$afirmacoes = 0;
function afirma($cond, $msg) {
	global $falhas, $afirmacoes;
	$afirmacoes++;
	if (!$cond) { $falhas[] = $msg; }
}

/** O texto do leitor, sem tag nenhuma. */
function frase_de($numeros) {
	$html = rdm_produto_recusas_html(array('vitrine' => array('numeros' => $numeros)));
	$txt  = html_entity_decode(strip_tags($html), ENT_QUOTES, 'UTF-8');
	return trim(preg_replace('/\s+/u', ' ', $txt));
}

/**
 * OS NUMEROS LIDOS DA FRASE, nunca dos campos. E a metade que faz deste portao
 * um portao que LE: se amanha a frase mudar de forma e parar de dizer um dos
 * tres, o `null` abaixo reprova em vez de passar com a conta pela metade.
 */
function numeros_na_frase($txt) {
	$r = array('lidas' => null, 'recusadas' => null, 'desta_leitura' => 0, 'repetidas' => 0);
	if (preg_match('/A mesma busca devolveu (\d+) ofertas, e (\d+) ficaram de fora/u', $txt, $m)) {
		$r['lidas'] = (int) $m[1];
		$r['recusadas'] = (int) $m[2];
	}
	if (preg_match('/Mais (\d+) a busca devolveu nesta leitura/u', $txt, $m)) {
		$r['desta_leitura'] = (int) $m[1];
	} elseif (strpos($txt, 'Mais uma a busca devolveu nesta leitura') !== false) {
		$r['desta_leitura'] = 1;
	}
	if (preg_match('/E (\d+) ficaram de fora porque s[ãa]o ofertas/u', $txt, $m)) {
		$r['repetidas'] = (int) $m[1];
	} elseif (strpos($txt, 'E uma ficou de fora porque é a mesma oferta') !== false) {
		$r['repetidas'] = 1;
	}
	return $r;
}

/**
 * O TOTAL E AS CAUSAS LIDOS DA FRASE DO ACUMULADO. `total` e o numero que a
 * frase publica; `soma` e quanto as causas DITAS nela somam. Os dois sao lidos
 * do portugues: rotulo que a funcao de causa nao soube dizer desaparece da
 * frase em silencio, e e a diferenca entre os dois que o denuncia.
 */
function causas_na_frase($txt) {
	$r = array('total' => null, 'soma' => 0);
	if (!preg_match('/Somando todas as leituras desta busca, (\d+|um) an[úu]ncios? '
			. 'est[ãa]o? fora da lista por n[ãa]o vender([^—]*)/u', $txt, $m)) {
		return $r;
	}
	$r['total'] = ('um' === $m[1]) ? 1 : (int) $m[1];
	$cauda = trim($m[2]);
	if ('' === $cauda) {
		return $r;              // sem dois-pontos: nenhuma causa foi dita
	}
	$cauda = ltrim($cauda, ': ');
	foreach (explode('·', $cauda) as $pedaco) {
		$pedaco = trim($pedaco);
		if ('' === $pedaco) { continue; }
		if (preg_match('/^(\d+) porque /u', $pedaco, $q)) {
			$r['soma'] += (int) $q[1];
		} else {
			$r['soma'] += 1;    // causa unica e unitaria sai sem numero
		}
	}
	return $r;
}

/** Palavra com `_`, ou com `-` entre letras: slug de regua vazando para a tela. */
function slugs_na_frase($txt) {
	$fora = array();
	if (preg_match_all('/[a-zà-ú]+(?:[_]|-(?=[a-zà-ú]))[a-zà-ú_-]+/u', $txt, $m)) {
		foreach ($m[0] as $s) { $fora[] = $s; }
	}
	return $fora;
}

/**
 * UM MUNDO. `$espera` e `fecha` ou `cobrado`; quando e `cobrado`, `$trecho`
 * nomeia a falha que ele TEM de produzir — mundo cobrado por outro motivo
 * passaria por engano.
 */
$provas = array();
function mundo($nome, $numeros, $espera, $trecho = null) {
	global $provas;
	$txt = frase_de($numeros);
	$lidos = numeros_na_frase($txt);
	$motivos = array();

	$n = isset($numeros['n']) ? (int) $numeros['n'] : null;
	if (null === $lidos['lidas'] || null === $lidos['recusadas']) {
		$motivos[] = 'a frase nao diz quantas a busca devolveu e quantas ficaram de fora';
	} elseif (null !== $n) {
		$sobra = $lidos['lidas'] - $lidos['recusadas'] - $lidos['desta_leitura'] - $lidos['repetidas'];
		if ($sobra !== $n) {
			$motivos[] = sprintf('a conta da frase NAO fecha: %d - %d - %d - %d = %d, e a tabela '
				. 'tem %d linha(s)', $lidos['lidas'], $lidos['recusadas'],
				$lidos['desta_leitura'], $lidos['repetidas'], $sobra, $n);
		}
	}

	$acumulado = isset($numeros['aposentadas']) ? (int) $numeros['aposentadas'] : 0;
	$declarado = array_key_exists('aposentadas_nesta_leitura', $numeros)
		? (int) $numeros['aposentadas_nesta_leitura'] : null;
	if ($acumulado > 0 && null === $declarado) {
		$motivos[] = 'ha aposentadoria e o `numeros` nao traz `aposentadas_nesta_leitura`: '
			. 'ausente nao e medido-e-zero, e e esse campo que fecha a conta';
	}
	if (null !== $declarado && $declarado > $acumulado) {
		$motivos[] = sprintf('aposentadas desta leitura (%d) e maior que o acumulado (%d)',
			$declarado, $acumulado);
	}
	if ($acumulado > 0 && strpos($txt, 'conta acima') === false) {
		$motivos[] = 'a frase publica o acumulado e nao diz que ele fica FORA da conta';
	}

	/* AS CAUSAS LIDAS DA FRASE, e nao do campo que as alimenta. Comparar o
	   `array_sum` do campo com o total do campo nao mediria nada: as duas pontas
	   sao o mesmo dado. O que chega ao leitor sao as causas que
	   `rdm_produto_causa_da_quarentena()` SOUBE dizer em portugues — ela pula em
	   silencio o rotulo sem frase —, e e essa soma que tem de fechar com o total
	   que a mesma frase publica. Foi assim que o slug `outra_familia_na_cabeca`
	   chegou a tela em 16/11/2026: rotulo sem frase de leitor, do outro lado da
	   mesma funcao. */
	$causas_ditas = causas_na_frase($txt);
	if ($acumulado > 0) {
		if (null === $causas_ditas['total']) {
			$motivos[] = 'a frase publica o acumulado e nao diz quantos sao';
		} elseif ($causas_ditas['total'] !== $acumulado) {
			$motivos[] = sprintf('a frase diz %d fora da lista e o campo diz %d',
				$causas_ditas['total'], $acumulado);
		} elseif ($causas_ditas['soma'] !== $acumulado) {
			$motivos[] = sprintf('as causas DITAS na frase somam %d e ela publica %d fora '
				. 'da lista: ha rotulo de causa sem frase de leitor',
				$causas_ditas['soma'], $acumulado);
		}
	}
	$rec = isset($numeros['recusas_por_causa']) && is_array($numeros['recusas_por_causa'])
		? array_sum($numeros['recusas_por_causa']) : 0;
	if (null !== $lidos['recusadas'] && $rec !== $lidos['recusadas']) {
		$motivos[] = sprintf('as causas de recusa somam %d e a frase publica %d',
			$rec, $lidos['recusadas']);
	}

	$slugs = slugs_na_frase($txt);
	if ($slugs) {
		$motivos[] = 'slug de regua na tela: ' . implode(', ', $slugs);
	}

	$bateu = ('cobrado' === $espera) ? (bool) count($motivos) : !count($motivos);
	if ($bateu && 'cobrado' === $espera && $trecho) {
		$achou = false;
		foreach ($motivos as $m) { if (strpos($m, $trecho) !== false) { $achou = true; } }
		$bateu = $achou;
	}
	$provas[] = array($nome, $espera, $bateu,
		$motivos ? $motivos[0] : '(nenhuma divergencia)', $txt);
	afirma($bateu, sprintf('mundo %s: esperava %s e deu %s — %s', $nome, $espera,
		$motivos ? 'cobrado' : 'fecha', $motivos ? $motivos[0] : '(nada)'));
}

/* --------------------------------------------------------------------------
 * 1. O MUNDO QUE ESTAVA NO AR as 10h3xZ de 09/12/2026, e e o unico com numero
 *    de tela medido: ele TEM de ser cobrado, pela propria conta.
 * ------------------------------------------------------------------------ */
$ar_09_12 = array(
	'n' => 49, 'lidas' => 60, 'recusadas' => 9,
	'recusas_por_causa' => array('fora_da_familia' => 6, 'outro_veiculo' => 1,
		'sem_qualificador' => 1, 'acessorio' => 1),
	'aposentadas' => 3, 'repetidas' => 1,
	'aposentadas_por_causa' => array('esgotado' => 2, 'produto-nao-existe' => 1),
);
mundo('o paragrafo de /veiculos/patinete-eletrico/ no ar em 09/12, SEM o campo novo',
	$ar_09_12, 'cobrado', 'ausente nao e medido-e-zero');

/* 2. O MESMO MUNDO com o acumulado posto no lugar do desta-leitura: a conta
 *    erra por dois, que e exatamente o que o leitor via. */
$como_era = $ar_09_12;
$como_era['aposentadas_nesta_leitura'] = 3;   // o acumulado, como a tela o lia
mundo('o acumulado (3) lido como se fosse o desta leitura', $como_era, 'cobrado',
	'NAO fecha');

/* 3. O MUNDO CERTO: o numero desta leitura e 1, e a conta fecha. */
$certo = $ar_09_12;
$certo['aposentadas_nesta_leitura'] = 1;
mundo('o mesmo dado com `aposentadas_nesta_leitura: 1`', $certo, 'fecha');

/* 4. A PAGINA SEM QUARENTENA NENHUMA — /veiculos/bicicleta-eletrica/ hoje. */
mundo('bicicleta-eletrica: 60 lidas, 27 recusadas, zero fora da lista', array(
	'n' => 33, 'lidas' => 60, 'recusadas' => 27,
	'recusas_por_causa' => array('fora_da_familia' => 12, 'acessorio' => 15),
	'aposentadas' => 0, 'aposentadas_nesta_leitura' => 0, 'repetidas' => 0,
	'aposentadas_por_causa' => array(),
), 'fecha');

/* 5. O DESTA LEITURA MAIOR QUE O ACUMULADO: impossivel por construcao. */
$impossivel = $certo;
$impossivel['aposentadas'] = 1;
$impossivel['aposentadas_nesta_leitura'] = 2;
$impossivel['aposentadas_por_causa'] = array('esgotado' => 1);
mundo('desta leitura 2 contra acumulado 1', $impossivel, 'cobrado', 'maior que o acumulado');

/* 6. CAUSA SEM FRASE DE LEITOR: o slug vaza para a tela (o defeito de 16/11). */
$slug = $certo;
$slug['aposentadas_por_causa'] = array('esgotado' => 2, 'vendedor_bloqueado' => 1);
mundo('causa de quarentena sem frase de leitor', $slug, 'cobrado', 'somam');

/* 7. CAUSAS DE RECUSA QUE NAO SOMAM COM O TOTAL PUBLICADO. */
$nao_soma = $certo;
$nao_soma['recusas_por_causa'] = array('fora_da_familia' => 6);
mundo('as causas de recusa somando 6 contra as 9 publicadas', $nao_soma, 'cobrado', 'somam 6');

/* 8. O PLURAL DAS DUAS FRASES, para a leitura do portugues nao depender do
 *    singular: dois desta leitura e duas repetidas. */
$plural = array(
	'n' => 45, 'lidas' => 60, 'recusadas' => 11,
	'recusas_por_causa' => array('fora_da_familia' => 11),
	'aposentadas' => 5, 'aposentadas_nesta_leitura' => 2, 'repetidas' => 2,
	'aposentadas_por_causa' => array('esgotado' => 3, 'produto-nao-existe' => 2),
);
mundo('plural nas duas frases: 2 desta leitura e 2 repetidas', $plural, 'fecha');

/* --------------------------------------------------------------------------
 * E O DADO DE VERDADE, que e o que esta ilha publica hoje.
 * ------------------------------------------------------------------------ */
$vitrine = json_decode(file_get_contents($RAIZ . '/dados/vitrine-de-produto.json'), true);
$paginas = 0;
foreach ((array) $vitrine['paginas'] as $p) {
	$paginas++;
	mundo('NO REPOSITORIO: ' . $p['id'], $p['numeros'], 'fecha');
	afirma(count($p['linhas']) === (int) $p['numeros']['n'],
		sprintf('%s: a tabela tem %d linha(s) e `n` diz %d — a conta da frase sai de `n`',
			$p['id'], count($p['linhas']), (int) $p['numeros']['n']));
}
afirma($paginas > 0, 'nenhuma pagina com vitrine no arquivo publicado — este portao ficou cego');

print("A CONTA DA PRESTACAO DE CONTAS FECHA NA TELA? — RODAMETRIA (sem rede)\n\n");
foreach ($provas as $pr) {
	printf("%-5s %-8s %s\n", $pr[2] ? 'ok' : 'FALHA', $pr[1], $pr[0]);
	printf("        %s\n", $pr[3]);
}
printf("\n%d afirmacoes sobre %d mundo(s) e %d pagina(s) do repositorio, %d falha(s).\n",
	$afirmacoes, count($provas), $paginas, count($falhas));
foreach ($falhas as $f) { print("  REPROVADO: $f\n"); }
exit(count($falhas) ? 1 : 0);
