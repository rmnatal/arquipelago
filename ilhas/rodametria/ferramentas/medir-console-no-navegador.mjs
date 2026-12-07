/**
 * "CONSOLE LIMPO" DA 32.5, MEDIDO NAS PAGINAS QUE O SITEMAP SERVE.
 *
 *   node ferramentas/medir-console-no-navegador.mjs --autoteste   # sem rede
 *   node ferramentas/medir-console-no-navegador.mjs               # as paginas do sitemap
 *   node ferramentas/medir-console-no-navegador.mjs --uma /veiculos/
 *
 * POR QUE ELE EXISTE, e a causa esta escrita em `dados/consertos.md` quatro
 * vezes: "console limpo" e uma das cinco exigencias do "pronto quando" da 32.5,
 * e foi a exigencia que as rondas de 04, 06 e 09/11/2026 declararam NAO MEDIDA,
 * sempre pela mesma frase — "nao havia navegador". A frase media a ausencia das
 * ferramentas de navegador (a extensao, o embutido, o shell do computador do
 * Raphael) e nao a ausencia de NAVEGADOR: esta nuvem tem Chromium e Playwright
 * pre-instalados, e a propria ilha ja tinha um portao de pixel usando os dois
 * desde 29/10. O instrumento estava na pasta ao lado da afirmacao "nao medido".
 *
 * O QUE ELE MEDE, por pagina, a 390 px (o telefone que a 32.5 nomeia) e com
 * quebra de cache:
 *
 *   1. toda mensagem de console, POR TIPO — nunca so `error`. Procurar `error` e
 *      a leitura pelo avesso que a 20.8 nomeia: ela acha o que alguem ja
 *      imaginou, e `warning` novo passa calado. O veredito reprova `error` e
 *      `pageerror`, e IMPRIME o resto em vez de o calar.
 *   2. excecao de JavaScript que nao passa pelo console (`pageerror`).
 *   3. requisicao que o navegador tentou e NAO conseguiu (`requestfailed`), que e
 *      como se ve recurso da pagina caido sem nenhum erro de script.
 *   4. resposta com codigo >= 400 entre os recursos da pagina. A pagina responde
 *      200 e carrega uma folha em 404 sem dizer nada a ninguem.
 *
 * ELE DESCOBRE AS PAGINAS: le o `wp-sitemap.xml` no ar. A 32.5-b e literal —
 * "regua que nao varre todas certifica a pagina que o autor abriu".
 *
 * E ELE TEM TRES DESFECHOS DESDE 07/12/2026, nao dois (item 1 do despacho da
 * Sentinela de 07/12): APROVADO quando nao houve achado; REPROVADO quando o
 * achado e da PROPRIA PAGINA; e `NAO SABIDO`, codigo de saida 2, quando o UNICO
 * achado e TERCEIRO recusado pelo egresso da nuvem que mede. A causa esta medida
 * na funcao `vereditoDoConsole` logo abaixo, e o conserto copia o que o
 * `conferir-32-5-no-navegador.mjs` ao lado ja faz com a foto que a CDN recusou.
 *
 * `createRequire` E NAO `import { chromium } from 'playwright'`: nesta nuvem o
 * playwright e alcancado por `NODE_PATH` e o resolvedor de ESM nao le
 * `NODE_PATH`. E o defeito do despacho de 26/10/2026 em `dados/despachos.md`
 * ("21 DOS 26 PORTOES DE NAVEGADOR DO ARQUIPELAGO ESTAO INERTES"), e este
 * arquivo tropecou nele as 19h2xZ de 09/11/2026 — a QUARTA confirmacao da mesma
 * causa. Quem copiar este portao copia estas duas linhas junto.
 */
import { createRequire } from 'node:module';
import { existsSync, readdirSync } from 'node:fs';
import { join } from 'node:path';

const exigir = createRequire(import.meta.url);
const { chromium } = exigir('playwright');

const SITE = process.env.RDM_SITE || 'https://rodametria.com.br';
const LARGURA = 390;

/* O caminho do Chromium se DESCOBRE, nunca se fixa: o `teste-navegador-casca.mjs`
   da aquametria aponta para `chromium-1194`, que nao existe mais. Copiado do
   `conferir-32-5-no-navegador.mjs` desta mesma pasta. */
function acharChrome() {
	if (process.env.RDM_CHROME) return process.env.RDM_CHROME;
	const raiz = process.env.PLAYWRIGHT_BROWSERS_PATH || '/opt/pw-browsers';
	if (!existsSync(raiz)) return null;
	for (const dir of readdirSync(raiz).filter((d) => d.startsWith('chromium')).sort().reverse()) {
		for (const sub of ['chrome-linux64/chrome', 'chrome-linux/chrome']) {
			const caminho = join(raiz, dir, sub);
			if (existsSync(caminho)) return caminho;
		}
	}
	return null;
}

/* ------------------------------------------------------------------ o veredito

   Funcao PURA sobre o que a pagina disse, para o autoteste poder fabricar os
   mundos que a ilha sadia nao tem — regua que nunca viu o vermelho nao se sabe
   viva. REPROVA `error` e `pageerror`; `requestfailed` e resposta >= 400 tambem,
   porque recurso caido e defeito no ar. `warning`, `info` e `log` NAO reprovam e
   sao IMPRESSOS: a 20.8 manda afirmacao positiva, e calar o que nao esta na
   lista e como `gravado mas NAO ativado` chegou ao ar duas vezes.            */
/* ---------------------------------------------------------------------------
 * A SEGUNDA PERGUNTA DESTE PORTAO: DE QUEM E O ACHADO — DA PAGINA OU DO EGRESSO
 * DA NUVEM QUE MEDE? (07/12/2026, item 1 do despacho da Sentinela de 07/12)
 *
 * O DEFEITO QUE ISTO CONSERTA, medido na ronda de 07/12/2026 as 14h2xZ: este
 * portao fechou `REPROVADO — 12 de 12 pagina(s) com console sujo`, e as 142
 * mensagens eram TODAS `ERR_TUNNEL_CONNECTION_FAILED`, em `fonts.gstatic.com` e
 * `cf.shopee.com.br`. Zero `pageerror`, zero excecao de JavaScript, zero recurso
 * de PRIMEIRA PARTE caido. No Chrome do Raphael, na mesma hora, as 4 fontes do
 * DESIGN em `loaded`, 5 de 5 fotos com `naturalWidth` 1024 e console limpo.
 *
 * O portao respondeu, e a resposta nao era sobre o que se perguntou — a familia
 * do defeito da 20.8. E a 20.5 nomeia o que ele CUSTA, com todas as letras:
 * *"portao que reprova pelo motivo errado e o caminho mais curto para alguem
 * passar a ignora-lo"*. Portao que reprova 12 de 12 em toda ronda e portao que
 * ninguem le no dia em que o console sujar de verdade.
 *
 * O DESENHO COPIA, DE PROPOSITO, o que o `conferir-32-5-no-navegador.mjs` ao lado
 * ja faz com a foto que a CDN recusou e com a fonte que nao carregou: recusa de
 * egresso nao e falha da pagina, nao e aprovacao e nao e reprovacao — e um
 * TERCEIRO DESFECHO, `NAO SABIDO`, que NOMEIA os dominios recusados e diz quem
 * destrava. Codigo de saida 2, para a bancada o distinguir de REPROVADO.
 *
 * A LINHA QUE SEPARA, e ela e estreita de proposito: so a assinatura do TUNEL
 * (`ERR_TUNNEL_CONNECTION_FAILED` e `ERR_PROXY_CONNECTION_FAILED`) em host de
 * TERCEIRO. Nao entra aqui `ERR_NAME_NOT_RESOLVED`, nem `ERR_CONNECTION_REFUSED`,
 * nem resposta >= 400: essas sao o HOST respondendo, e recurso de terceiro morto
 * continua sendo defeito da pagina que o aponta. Terceiro recusado pelo tunel e
 * a nuvem que mede dizendo "nao te deixo sair"; nada disso e sobre a pagina.
 * ------------------------------------------------------------------------- */
const ASSINATURAS_DE_TUNEL = ['ERR_TUNNEL_CONNECTION_FAILED', 'ERR_PROXY_CONNECTION_FAILED'];

export function anfitriaoDe(url) {
	try { return new URL(url).hostname; } catch (e) { return null; }
}

/* PRIMEIRA PARTE E O DOMINIO DA ILHA E OS SUBDOMINIOS DELE. `about:`, `data:` e
   `blob:` nao tem anfitriao e contam como PRIMEIRA PARTE: sao a propria pagina. */
export function eDePrimeiraParte(url, anfitriao) {
	const h = anfitriaoDe(url);
	if (h === null) return true;
	return h === anfitriao || h.endsWith('.' + anfitriao);
}

export function eRecusaDeTunel(texto) {
	const t = String(texto || '');
	return ASSINATURAS_DE_TUNEL.some((a) => t.includes(a));
}

/* O VEREDITO. Funcao PURA sobre o que a pagina disse, para o autoteste poder
   fabricar os mundos que a ilha sadia nao tem — regua que nunca viu o vermelho
   nao se sabe viva, e desde 07/12/2026 a ilha sadia tambem nao tem mais o
   vermelho do tunel, porque o egresso desta nuvem abriu. Os dois mundos SO
   existem fabricados.

   REPROVA `error` de primeira parte, `pageerror`, `requestfailed` e resposta
   >= 400. SAI DA REPROVACAO, para `NAO SABIDO`, o achado cuja UNICA causa e a
   assinatura do tunel em host de terceiro. `warning`, `info` e `log` nao reprovam
   e sao IMPRESSOS: a 20.8 manda afirmacao positiva, e calar o que nao esta na
   lista e como `gravado mas NAO ativado` chegou ao ar duas vezes. */
export function vereditoDoConsole(colhido, anfitriao) {
	const casa = anfitriao || colhido.anfitriao || null;
	const porTipo = {};
	for (const m of colhido.mensagens || []) porTipo[m.tipo] = (porTipo[m.tipo] || 0) + 1;

	const graves = [];
	const recusados = [];
	const dominios = new Set();

	/* O `de_terceiro` de uma MENSAGEM de console sai do `location.url` que o
	   Chromium entrega junto, e nao de adivinhar host dentro da prosa: o texto da
	   mensagem de recurso caido e do navegador e pode mudar de forma. Quando a
	   mensagem nao traz lugar, o `url` do colhido fica nulo e ela conta como
	   PRIMEIRA PARTE — a leitura conservadora, porque o custo de reprovar a mais
	   e uma linha no relatorio e o de aprovar a mais e defeito no ar. */
	const classificar = (texto, url, prefixo) => {
		if (eRecusaDeTunel(texto) && !eDePrimeiraParte(url, casa)) {
			const h = anfitriaoDe(url);
			if (h) dominios.add(h);
			recusados.push(prefixo + texto + (h ? ' [' + h + ']' : ''));
			return;
		}
		graves.push(prefixo + texto);
	};

	for (const m of colhido.mensagens || []) {
		if (m.tipo !== 'error') continue;
		classificar(m.texto, m.url || null, 'console.error: ');
	}
	/* EXCECAO DE JAVASCRIPT NUNCA SAI DA REPROVACAO: ela e codigo da pagina
	   quebrando, e nao recurso recusado. Nem que o texto dela cite o tunel. */
	for (const t of colhido.excecoes || []) graves.push('excecao de JavaScript: ' + t);
	for (const f of colhido.falhas || []) classificar(f.motivo, f.url, 'requisicao falhou: ' + f.url + ' ');
	for (const r of colhido.ruins || []) graves.push('recurso em ' + r);

	return {
		limpo: graves.length === 0 && recusados.length === 0,
		sabido: graves.length > 0 || recusados.length === 0,
		graves,
		recusados,
		dominios_recusados: [...dominios].sort(),
		porTipo,
		total: (colhido.mensagens || []).length,
	};
}

/* O VEREDITO DE UMA PAGINA EM UMA PALAVRA, e os tres desfechos sao de verdade:
   REPROVADO quando a PAGINA tem achado, NAO SABIDO quando o unico achado e
   terceiro recusado pelo tunel, APROVADO quando nao ha achado nenhum. */
export function palavraDoVeredito(v) {
	if (v.graves.length) return 'REPROVADO';
	if (v.recusados.length) return 'NAO SABIDO';
	return 'APROVADO';
}

/* A BANCADA DESTA ILHA LE O TEXTO DO PORTAO E CHAMA DE `INERTE` QUEM IMPRIME
   `REPROVADO` e sai ZERO — e ela esta certa: texto e codigo de saida tem de
   concordar. Mas um portao que FABRICA mundos precisa DIZER o veredito que
   espera de cada um, e a palavra do veredito, dita no meio de um caso que
   passou, mente para quem le o arquivo inteiro de longe.

   A convencao, e ela ja estava no `conferir-32-5-no-navegador.mjs` ao lado: nos
   casos, o VERBO CONJUGADO (`REPROVA`, `APROVA`); o SUBSTANTIVO (`REPROVADO`,
   `APROVADO`) so na linha final, que e o veredito da passada. Custou uma passada
   de bancada vermelha para ficar escrito. */
const COMO_SE_DIZ_NUM_CASO = { APROVADO: 'APROVA', REPROVADO: 'REPROVA', 'NAO SABIDO': 'NAO SABIDO' };
const numCaso = (palavra) => COMO_SE_DIZ_NUM_CASO[palavra] || palavra;

function autoteste() {
	const CASA = 'rodametria.com.br';
	const TUNEL = 'net::ERR_TUNNEL_CONNECTION_FAILED';
	const casos = [
		['pagina muda', { mensagens: [], excecoes: [], falhas: [], ruins: [] }, 'APROVADO', 0, 0],
		['so um log', { mensagens: [{ tipo: 'log', texto: 'oi' }] }, 'APROVADO', 0, 0],
		['um warning NAO reprova mas aparece', { mensagens: [{ tipo: 'warning', texto: 'x' }] }, 'APROVADO', 0, 0],
		['console.error reprova', { mensagens: [{ tipo: 'error', texto: 'x is not defined', url: 'https://rodametria.com.br/' }] }, 'REPROVADO', 1, 0],
		['excecao reprova', { mensagens: [], excecoes: ['TypeError: x'] }, 'REPROVADO', 1, 0],
		['recurso caido reprova', { mensagens: [], falhas: [{ url: 'https://rodametria.com.br/f.css', motivo: 'net::ERR_FAILED' }] }, 'REPROVADO', 1, 0],
		['folha em 404 reprova', { mensagens: [], ruins: ['404: https://rodametria.com.br/f.css'] }, 'REPROVADO', 1, 0],
		['dois graves somam', { mensagens: [{ tipo: 'error', texto: 'a', url: 'https://rodametria.com.br/' }], excecoes: ['b'] }, 'REPROVADO', 2, 0],
		['colhido vazio nao estoura', {}, 'APROVADO', 0, 0],

		/* ---------------------------------------------------------------- OS DOIS
		   MUNDOS QUE O ITEM 1 DO DESPACHO DE 07/12/2026 EXIGE, E ELES TEM DE
		   DISCORDAR. O primeiro e o mundo medido pela ronda de 07/12 as 14h2xZ: so
		   terceiro recusado pelo tunel, e o veredito certo e `NAO SABIDO`. O
		   segundo e o mundo que NAO pode escapar: recurso de PRIMEIRA PARTE caido,
		   e ele REPROVA mesmo com os terceiros recusados ao lado. */
		['MUNDO 1 — so terceiro recusado pelo tunel: NAO SABIDO, e nunca a reprovacao',
			{
				mensagens: [
					{ tipo: 'error', texto: 'Failed to load resource: ' + TUNEL, url: 'https://fonts.gstatic.com/s/barlow/v13/a.woff2' },
					{ tipo: 'error', texto: 'Failed to load resource: ' + TUNEL, url: 'https://cf.shopee.com.br/file/abc' },
				],
				falhas: [
					{ url: 'https://fonts.gstatic.com/s/barlow/v13/a.woff2', motivo: TUNEL },
					{ url: 'https://cf.shopee.com.br/file/abc', motivo: TUNEL },
				],
			}, 'NAO SABIDO', 0, 4],
		['MUNDO 2 — PRIMEIRA PARTE caida entre terceiros recusados: REPROVA',
			{
				mensagens: [
					{ tipo: 'error', texto: 'Failed to load resource: ' + TUNEL, url: 'https://fonts.gstatic.com/x.woff2' },
				],
				falhas: [
					{ url: 'https://fonts.gstatic.com/x.woff2', motivo: TUNEL },
					{ url: 'https://rodametria.com.br/wp-content/casca.css', motivo: 'net::ERR_CONNECTION_RESET' },
				],
			}, 'REPROVADO', 1, 2],
		['MUNDO 2b — PRIMEIRA PARTE em 404 reprova, mesmo com o tunel ao lado',
			{
				mensagens: [{ tipo: 'error', texto: 'Failed to load resource: ' + TUNEL, url: 'https://cf.shopee.com.br/y.webp' }],
				falhas: [{ url: 'https://cf.shopee.com.br/y.webp', motivo: TUNEL }],
				ruins: ['404: https://rodametria.com.br/wp-content/f1.js'],
			}, 'REPROVADO', 1, 2],

		/* AS BORDAS DA LINHA ESTREITA, cada uma com a causa escrita. */
		['tunel no PROPRIO dominio da ilha nao e recusa de terceiro: REPROVA',
			{ falhas: [{ url: 'https://rodametria.com.br/a.css', motivo: TUNEL }] }, 'REPROVADO', 1, 0],
		['subdominio da ilha e PRIMEIRA PARTE: REPROVA',
			{ falhas: [{ url: 'https://www.rodametria.com.br/a.css', motivo: TUNEL }] }, 'REPROVADO', 1, 0],
		['terceiro com ERR_NAME_NOT_RESOLVED e o HOST respondendo, nao o tunel: REPROVA',
			{ falhas: [{ url: 'https://cf.shopee.com.br/z.webp', motivo: 'net::ERR_NAME_NOT_RESOLVED' }] }, 'REPROVADO', 1, 0],
		['terceiro em 404 e recurso morto que a pagina aponta: REPROVA',
			{ ruins: ['404: https://cf.shopee.com.br/z.webp'] }, 'REPROVADO', 1, 0],
		['excecao de JavaScript que CITA o tunel ainda reprova: e codigo da pagina',
			{ excecoes: ['TypeError ao tratar ' + TUNEL] }, 'REPROVADO', 1, 0],
		['console.error de terceiro SEM lugar conta como primeira parte: REPROVA',
			{ mensagens: [{ tipo: 'error', texto: 'Failed to load resource: ' + TUNEL }] }, 'REPROVADO', 1, 0],
	];
	let falhas = 0;
	for (const [nome, mundo, palavraEsperada, gravesEsperados, recusadosEsperados] of casos) {
		const v = vereditoDoConsole(mundo, CASA);
		const palavra = palavraDoVeredito(v);
		const ok = palavra === palavraEsperada
			&& v.graves.length === gravesEsperados
			&& v.recusados.length === recusadosEsperados;
		console.log((ok ? '  ok   ' : '  FALHA') + '  ' + nome
			+ ' -> ' + numCaso(palavra) + ', graves=' + v.graves.length + ', recusados=' + v.recusados.length
			+ (ok ? '' : '   (esperado ' + numCaso(palavraEsperada) + ', graves=' + gravesEsperados + ', recusados=' + recusadosEsperados + ')'));
		if (!ok) falhas++;
	}

	/* O MUNDO 1 TEM DE NOMEAR OS DOMINIOS, porque `NAO SABIDO` sem o nome de quem
	   destrava e um silencio com cara de veredito. */
	const m1 = vereditoDoConsole(casos.find((c) => c[0].startsWith('MUNDO 1'))[1], CASA);
	const nomeou = m1.dominios_recusados.join(',') === 'cf.shopee.com.br,fonts.gstatic.com';
	console.log((nomeou ? '  ok   ' : '  FALHA') + '  o MUNDO 1 NOMEIA os dominios recusados -> ' + JSON.stringify(m1.dominios_recusados));
	if (!nomeou) falhas++;

	/* A REGUA INGENUA AO LADO DA NOVA, E AS DUAS TEM DE DISCORDAR (20.8). Sao
	   DUAS ingenuas, porque este portao ja trocou de defeito uma vez: a de
	   09/11/2026, que procurava a palavra `error` no texto; e a de 04/12/2026, a
	   que este item conserta — "todo achado grave REPROVA", sem perguntar de quem
	   e o achado. */
	const ingenuaDoTexto = (m) => JSON.stringify(m).includes('error');
	const ingenuaDeOntem = (m) => {
		const v = vereditoDoConsole(m, CASA);
		return v.graves.length + v.recusados.length > 0;  /* reprovava os dois juntos */
	};
	const discorda = [
		['excecao de JavaScript (a ingenua do texto)', { mensagens: [], excecoes: ['TypeError: x'] },
			(m) => vereditoDoConsole(m, CASA).limpo !== !ingenuaDoTexto(m)],
		['log que contem a palavra (a ingenua do texto)', { mensagens: [{ tipo: 'log', texto: 'nenhum error aqui' }] },
			(m) => vereditoDoConsole(m, CASA).limpo !== !ingenuaDoTexto(m)],
		['o MUNDO 1 (a ingenua de ontem reprovava, a nova diz NAO SABIDO)',
			casos.find((c) => c[0].startsWith('MUNDO 1'))[1],
			(m) => ingenuaDeOntem(m) && palavraDoVeredito(vereditoDoConsole(m, CASA)) === 'NAO SABIDO'],
		['o MUNDO 2 (as duas reprovam, e e por isso que a nova nao e afrouxamento)',
			casos.find((c) => c[0].startsWith('MUNDO 2 '))[1],
			(m) => ingenuaDeOntem(m) && palavraDoVeredito(vereditoDoConsole(m, CASA)) === 'REPROVADO'],
	];
	for (const [nome, mundo, prova] of discorda) {
		const ok = prova(mundo);
		console.log((ok ? '  ok   ' : '  FALHA') + '  ' + nome);
		if (!ok) falhas++;
	}
	console.log('');
	console.log(falhas
		? '  REPROVADO — ' + falhas + ' afirmacao(oes) do autoteste'
		: '  APROVADO — ' + (casos.length + 1 + discorda.length) + ' afirmacoes, 0 falha, sem uma requisicao de rede');
	return falhas ? 1 : 0;
}

/* O SITEMAP SE LE PELO `request` DA ABA, NUNCA POR `page.content()`, E O PORTAO
   REPROVOU QUEM O ESCREVEU NESTE MESMO PONTO. Primeira versao deste arquivo
   lia o XML com `page.content()`: o Chromium embrulha XML no proprio visualizador,
   o `<loc>` sai dentro de `<span>`, o padrao nao casou com nenhum, a lista veio
   VAZIA — e o veredito imprimiu `APROVADO — 0 de 0 paginas com console limpo`.
   Aprovar sobre o NADA, com cara de medicao, as 19h3xZ de 09/11/2026. Dai as
   duas correcoes: o XML vem pelo `request` (texto cru, sem visualizador) e LISTA
   VAZIA REPROVA — nenhuma pagina medida nunca e o mesmo que nenhuma pagina
   suja. */
async function paginasDoSitemap(aba) {
	const quebra = (u) => u + (u.includes('?') ? '&' : '?') + 'v=' + Date.now();
	const ler = async (endereco) => {
		const r = await aba.request.get(quebra(endereco));
		if (r.status() !== 200) throw new Error('o sitemap ' + endereco + ' respondeu ' + r.status());
		const xml = await r.text();
		return [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]);
	};
	const urls = new Set();
	for (const sub of await ler(SITE + '/wp-sitemap.xml')) {
		if (sub.includes('wp-sitemap')) {
			for (const u of await ler(sub)) if (u.startsWith(SITE) && !u.includes('wp-sitemap')) urls.add(u);
		} else if (sub.startsWith(SITE)) urls.add(sub);
	}
	return [...urls].sort();
}

/* ---------------------------------------------------------------------------
 * A PROVA DE QUE O RAMO `NAO SABIDO` ESTA VIVO, FEITA NUM NAVEGADOR DE VERDADE
 * COM UMA RECUSA DE TUNEL DE VERDADE (07/12/2026)
 *
 * POR QUE ISTO E PRECISO. O mundo que o item 1 do despacho de 07/12 conserta —
 * 142 `ERR_TUNNEL_CONNECTION_FAILED` em 12 de 12 paginas — DESAPARECEU no mesmo
 * dia: entre as 14h2xZ da ronda e as 16h3xZ desta execucao o egresso desta nuvem
 * ABRIU para `fonts.gstatic.com` e `cf.shopee.com.br` (sonda da 20.16 no
 * `REGISTRO.md` desta data). Entao o ramo novo nasce sem poder ser exercitado
 * pelas 12 URLs, e a licao desta ilha sobre isso ja esta escrita no portao de
 * pixel ao lado: *"portao que nao roda nao e trava, e arquivo"*.
 *
 * O AUTOTESTE fabrica os mundos em memoria, e isso prova a FUNCAO. Esta prova e
 * a outra metade: um navegador de verdade, uma recusa de tunel de verdade, os
 * mesmos coletores de evento e a mesma funcao de veredito. Nada do texto do erro
 * e inventado — `playwright` nao sabe produzir `ERR_TUNNEL_CONNECTION_FAILED` por
 * `route.abort()`, e por isso a recusa tem de ser REAL.
 *
 * O HOST: um `.invalid`, que a RFC 2606 reserva para nunca existir, entao o
 * egresso o recusa em qualquer nuvem e em qualquer dia. Se algum dia ele NAO for
 * recusado, esta prova sai `nao medida` e diz isso — nunca verde por omissao.
 * ------------------------------------------------------------------------- */
const HOST_QUE_O_EGRESSO_RECUSA = 'egresso-recusa-isto.invalid';

async function provaDoTunelNoNavegador(ctx, casa) {
	const colher = async (html) => {
		const colhido = { mensagens: [], excecoes: [], falhas: [], ruins: [] };
		const p = await ctx.newPage();
		p.on('console', (m) => {
			const l = m.location ? m.location() : null;
			colhido.mensagens.push({ tipo: m.type(), texto: m.text().slice(0, 160), url: (l && l.url) || null });
		});
		p.on('pageerror', (e) => colhido.excecoes.push(String(e.message).slice(0, 160)));
		p.on('requestfailed', (r) => colhido.falhas.push({ url: r.url().slice(0, 160), motivo: r.failure() ? r.failure().errorText : '?' }));
		p.on('response', (r) => { if (r.status() >= 400) colhido.ruins.push(r.status() + ': ' + r.url().slice(0, 120)); });
		try {
			await p.setContent(html, { waitUntil: 'load' });
			await p.waitForTimeout(3500);
		} finally { await p.close(); }
		return colhido;
	};

	const soTerceiro = await colher(
		`<!doctype html><meta charset=utf-8><img src="https://${HOST_QUE_O_EGRESSO_RECUSA}/foto.webp" alt=""><p>pagina de prova</p>`);
	const houveRecusaReal = soTerceiro.falhas.some((f) => eRecusaDeTunel(f.motivo));
	if (!houveRecusaReal) {
		console.log('  prova do ramo NAO SABIDO: NAO MEDIDA — o egresso desta nuvem nao recusou `' + HOST_QUE_O_EGRESSO_RECUSA
			+ '` com assinatura de tunel, entao nao houve recusa REAL para medir. O ramo segue provado pelos mundos fabricados do --autoteste.');
		return 0;
	}
	const v1 = vereditoDoConsole(soTerceiro, casa);
	const p1 = palavraDoVeredito(v1);

	/* O SEGUNDO MUNDO, e sem ele o primeiro seria afrouxamento: a MESMA pagina,
	   com a MESMA recusa de terceiro, mais UM recurso de PRIMEIRA PARTE que nao
	   existe. Ele tem de REPROVAR. O 404 vem do proprio site (a 29.2 garante que
	   caminho virgem desta ilha responde 404 de verdade). */
	const comPrimeiraParte = await colher(
		`<!doctype html><meta charset=utf-8><img src="https://${HOST_QUE_O_EGRESSO_RECUSA}/foto.webp" alt="">`
		+ `<img src="${SITE}/nao-existe-prova-do-portao-${Date.now()}.png" alt=""><p>pagina de prova</p>`);
	const v2 = vereditoDoConsole(comPrimeiraParte, casa);
	const p2 = palavraDoVeredito(v2);

	const ok1 = p1 === 'NAO SABIDO' && v1.dominios_recusados.includes(HOST_QUE_O_EGRESSO_RECUSA);
	const ok2 = p2 === 'REPROVADO' && v2.recusados.length > 0;
	console.log('  ' + (ok1 ? 'ok   ' : 'FALHA') + ' prova no navegador, mundo 1 (so terceiro recusado de VERDADE) -> ' + numCaso(p1)
		+ ', recusados=' + v1.recusados.length + ', dominios=' + JSON.stringify(v1.dominios_recusados));
	console.log('  ' + (ok2 ? 'ok   ' : 'FALHA') + ' prova no navegador, mundo 2 (o mesmo, mais PRIMEIRA PARTE que nao existe) -> ' + numCaso(p2)
		+ ', graves=' + v2.graves.length + ', recusados=' + v2.recusados.length);
	if (!ok2 && p2 !== 'REPROVADO') {
		console.log('          o mundo 2 nao reprovou, e sem ele o ramo NAO SABIDO e afrouxamento: '
			+ JSON.stringify({ graves: v2.graves, ruins: comPrimeiraParte.ruins }));
	}
	console.log('');
	return (ok1 ? 0 : 1) + (ok2 ? 0 : 1);
}

async function principal() {
	const argv = process.argv.slice(2);
	if (argv.includes('--autoteste')) process.exit(autoteste());

	const CASA = anfitriaoDe(SITE);
	const chrome = acharChrome();
	const navegador = await chromium.launch(chrome ? { executablePath: chrome } : {});
	let falhasDePagina = 0;
	let naoSabidos = 0;
	const dominiosRecusados = new Set();
	let total = 0;
	try {
		const ctx = await navegador.newContext({ viewport: { width: LARGURA, height: 844 }, deviceScaleFactor: 1 });
		const aba = await ctx.newPage();
		const i = argv.indexOf('--uma');
		const lista = i >= 0 ? [SITE + argv[i + 1]] : await paginasDoSitemap(aba);
		if (!lista.length) {
			console.log('  REPROVADO — o sitemap nao devolveu URL nenhuma. Zero pagina medida nao e zero pagina suja.');
			await navegador.close();
			process.exit(1);
		}
		total = lista.length;
		console.log('  ' + lista.length + ' pagina(s), a ' + LARGURA + ' px, com quebra de cache, com `' + CASA + '` como PRIMEIRA PARTE');
		console.log('');
		/* A PROVA DO RAMO VEM ANTES DAS 12: regua que nunca viu o vermelho nao se
		   sabe viva, e a falha dela REPROVA a passada inteira — porque um portao
		   com o terceiro desfecho morto e pior que o portao de ontem. */
		falhasDePagina += await provaDoTunelNoNavegador(ctx, CASA);
		for (const url of lista) {
			const colhido = { mensagens: [], excecoes: [], falhas: [], ruins: [] };
			const p = await ctx.newPage();
			/* O `location()` DA MENSAGEM VEM JUNTO, e e ele que diz de QUEM e o
			   achado. A primeira versao deste portao guardava so o texto, e e por
			   isso que ela nao tinha como separar o terceiro recusado da propria
			   pagina: a informacao estava na mao e era jogada fora. */
			p.on('console', (m) => {
				const l = m.location ? m.location() : null;
				colhido.mensagens.push({ tipo: m.type(), texto: m.text().slice(0, 160), url: (l && l.url) || null });
			});
			p.on('pageerror', (e) => colhido.excecoes.push(String(e.message).slice(0, 160)));
			p.on('requestfailed', (r) => colhido.falhas.push({
				url: r.url().slice(0, 160),
				motivo: r.failure() ? r.failure().errorText : '?',
			}));
			p.on('response', (r) => { if (r.status() >= 400) colhido.ruins.push(r.status() + ': ' + r.url().slice(0, 120)); });
			try {
				const r = await p.goto(url + (url.includes('?') ? '&' : '?') + 'v=' + Date.now(), { waitUntil: 'networkidle', timeout: 60000 });
				const v = vereditoDoConsole(colhido, CASA);
				const palavra = palavraDoVeredito(v);
				const tipos = Object.entries(v.porTipo).map(([t, n]) => t + '=' + n).join(' ') || 'nenhuma mensagem';
				const caminho = url.replace(SITE, '') || '/';
				const marca = { APROVADO: 'ok   ', 'NAO SABIDO': '?    ', REPROVADO: 'FALHA' }[palavra];
				console.log('  ' + marca + ' ' + caminho.padEnd(34) + ' HTTP ' + (r ? r.status() : '?') + '   console: ' + tipos);
				for (const g of v.graves) console.log('          ' + g);
				if (v.recusados.length) {
					console.log('          NAO SABIDO: ' + v.recusados.length + ' achado(s) de TERCEIRO recusado pelo egresso desta nuvem, em ' + v.dominios_recusados.join(', ')
						+ ' — isto NAO e aprovacao e NAO e reprovacao: a pagina nao foi medida nesses recursos. Remeca onde esses dominios respondam, ou ponha-os na lista de permitidos da conta.');
					for (const r2 of v.recusados) console.log('            ' + r2);
				}
				for (const d of v.dominios_recusados) dominiosRecusados.add(d);
				if (v.graves.length) falhasDePagina++;
				else if (v.recusados.length) naoSabidos++;
			} catch (e) {
				console.log('  FALHA ' + url + ' nao abriu: ' + e.message);
				falhasDePagina++;
			} finally { await p.close(); }
		}
		console.log('');
		/* OS TRES DESFECHOS, e `NAO SABIDO` sai com codigo 2 para a bancada o
		   distinguir de REPROVADO — igual ao que o `conferir-32-5-no-navegador.mjs`
		   ao lado faz com a fonte reserva. */
		if (falhasDePagina) {
			console.log('  REPROVADO — ' + falhasDePagina + ' de ' + total + ' pagina(s) com achado da PROPRIA PAGINA no console. A 32.5 pede console limpo.'
				+ (naoSabidos ? ' (' + naoSabidos + ' outra(s) ficaram em NAO SABIDO por terceiro recusado.)' : ''));
		} else if (naoSabidos) {
			console.log('  NAO SABIDO — ' + naoSabidos + ' de ' + total + ' pagina(s) tiveram como UNICO achado terceiro recusado pelo egresso desta nuvem ('
				+ [...dominiosRecusados].sort().join(', ') + '). Zero achado da propria pagina: zero error de primeira parte, zero excecao de JavaScript, zero recurso de primeira parte caido.'
				+ ' Isto NAO e aprovacao e NAO e reprovacao.');
		} else {
			console.log('  APROVADO — ' + total + ' de ' + total + ' paginas com console limpo (0 error, 0 excecao, 0 recurso caido, 0 terceiro recusado).');
		}
	} finally {
		await navegador.close();
	}
	process.exit(falhasDePagina ? 1 : (naoSabidos ? 2 : 0));
}

principal().catch((e) => { console.log('  REPROVADO — ' + e.message); process.exit(1); });
