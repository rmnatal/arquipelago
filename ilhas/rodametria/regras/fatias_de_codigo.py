#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AS FATIAS DE CODIGO DE UM SNIPPET — o grao da data do codigo, uma camada abaixo
do arquivo. Nasceu em 18/12/2026, fechando o despacho NORMAL aberto em 17/12.

    python3 regras/fatias_de_codigo.py                  # o retrato dos 7 snippets
    python3 regras/fatias_de_codigo.py --historico       # + a data medida no git

MORA EM `regras/` E NAO EM `ferramentas/` PORQUE NAO E PORTAO: ele PRODUZ a
resposta (o sha do codigo de cada parte), e portao que confere a propria producao
e o teste que mede a si mesmo da secao 8. A bancada o DENUNCIOU no dia em que ele
nasceu, exatamente como denunciou `f2-referencia.py` em 29/10/2026 — ver
`regras/LEIA.md`. Quem o cobra e `ferramentas/teste-fatias-de-codigo.py`, que a
bancada roda em toda passada.

O QUE ESTE ARQUIVO EXISTE PARA RESOLVER, e o numero que o pagou
==============================================================

Ate 17/12/2026 a data do codigo de uma pagina saia do ARQUIVO INTEIRO do snippet
que a desenha (`mudou_em` por item do `manifest.json`, secao 20.15). O despacho
daquela noite mediu o custo disso no `datas-de-codigo.json`, antes e depois do
commit `b81f2cc`: aquela passada mudou UM arquivo de snippet — a casca — e com
ele **7 das 12 paginas trocaram de data de codigo**. Uma mudou de verdade (a
home, cujo filtro de data foi reescrito); as outras SEIS foram ao ar dizendo ao
Google que mudaram naquele dia, e o unico byte delas que mudou foi o
`dateModified` que diz isso. **E circular: a pagina mudou porque declarou que
mudou.**

E ISTO FOI MEDIDO, NAO DEDUZIDO (18/12/2026, com o clone aprofundado ate 15/11
por `git fetch --shallow-since`, pela regra da 1.1 que manda nao contar historia
em clone raso): recortando da casca os TRES trechos que so a home usa — a
constante `RODAMETRIA_CASCA_FATIA_F2`, o ajudante
`rodametria_casca_data_da_fatia_f2()` e o filtro guardado por
`'inicio' !== $slug` —, o codigo que sobra e **identico byte a byte** entre a
versao de 08/12 (`4594f891`) e a de 17/12 (`b81f2cc`):
`b5db1b6b17daed55...` nas duas. A mudanca de 17/12 foi **inteira** da home, e as
outras seis paginas nao tiveram um byte de codigo alterado.

A ESCOLHA, COM A CAUSA E O CUSTO (o que o despacho pediu por escrito)
====================================================================

O despacho oferecia duas saidas: **(a)** grao fino, `renderiza` por bloco; e
**(b)** aceitar o grao do arquivo e DIZER o custo. Esta ilha escolheu a **(a)**,
e a causa cabe em duas linhas:

  1. **A (b) faz o sinal degenerar para uma constante.** A casca desta ilha muda
     quase toda execucao (vai na versao 1.45.x). Com a data por arquivo, toda
     pagina afirma "mudei hoje" toda semana — e sinal que e sempre "hoje" nao
     carrega informacao nenhuma, numa ilha cujo produto E o frescor do preco.
  2. **A (a) e a mesma forma que esta ilha ja usa um nivel abaixo, no dado.** Em
     17/12 a data da HOME deixou de sair do selo do banco inteiro e passou a sair
     da FATIA de quatro numeros de que ela e feita (`fatias_mudaram_em`, em
     `ferramentas/gerar-f2.py`). Aqui e a mesma frase no codigo: a data sai da
     FATIA do snippet que desenha aquela pagina. Mesmo vocabulario, mesmas
     disciplinas — o gerador declara, o consumidor so le, e `null` e "nao
     sabido".

**O CUSTO DA (a), dito na cara, porque o despacho tambem o nomeou:** recorte
errado publica data VELHA numa pagina que mudou, que e o defeito que a 20.15
existe para impedir. Tres coisas o seguram, e as tres sao medidas e nao
prometidas:

  * **O padrao e o seguro.** Codigo NAO marcado e compartilhado, e compartilhado
    data TODA pagina que o item renderiza. Nao marcar nada devolve exatamente o
    comportamento antigo — o risco e por bloco e so existe onde alguem marcou.
  * **Marca nao reserva nada sozinha (a regra do vazamento).** Identificador
    definido dentro de uma fatia — `function` ou `define` — nao pode ser citado
    fora das fatias daquele mesmo nome. Se alguem puser um ajudante
    compartilhado dentro da fatia da home, o portao REPROVA, nomeando o
    identificador e a linha. Era este o alcapao silencioso da (a), e ele passa a
    ser barulhento.
  * **Fatia que pendura gancho carrega a guarda.** Span com `add_filter` ou
    `add_action` tem de conter o literal do proprio slug (`'inicio'`), que e a
    guarda que o torna exclusivo. Gancho sem guarda roda em toda pagina, e aqui
    ele nao passa por exclusivo.

COMENTARIO NAO DESENHA PAGINA, E A VERSAO TAMBEM NAO
====================================================

O sha das partes e tirado do CODIGO, nao dos bytes: comentario fora (pelo
`token_get_all` do PHP, nunca por regex), espaco em branco normalizado, e o
valor da constante `*_VERSAO` neutralizado.

**Por que o comentario sai:** este arquivo esta sendo escrito dentro de uma
fatia que e marcada por COMENTARIO. Se comentario datasse pagina, o ato de
marcar a fatia da home ja publicaria "a home mudou em 18/12" sem um byte de
codigo ter mudado — o proprio defeito, na primeira linha do conserto. E vai dita
a medicao que ISTO NAO conserta: nos 30 commits da casca na janela medida,
**nenhum** foi so de comentario — o codigo mudou em todos. O recorte do
comentario e guarda, nao conserto de defeito observado.

**Por que a versao sai:** a versao e declaracao SOBRE o arquivo, e ela nao
desenha pagina nenhuma — medido no ar em 18/12/2026, em tres URLs (`/`,
`/autonomia-patinete-eletrico/` e `/para-lojas/`): a versao do snippet nao
aparece no HTML servido, ela e servida em `/wp-json/rodametria/v1/casca`. Se ela
contasse, todo desembarque de snippet moveria a data de toda pagina que ele
desenha pelo gesto de subir a versao — e a (a) viraria a (b) pela porta dos
fundos.

A FATIA `nenhuma` — CODIGO QUE NAO DESENHA PAGINA ALGUMA (30/12/2026)
=====================================================================

O despacho NORMAL de 29/12/2026 mediu o terceiro caso que esta forma nao tinha:
**codigo executavel que nao desenha pagina nenhuma.** O conserto da cura da porta
daquela noite mexeu em encanamento puro — gancho `wp_loaded`, contador de quedas,
retrato de `/casca` — e **moveu a data de codigo das 12 de 12 paginas**, quatro
delas ate a tela (`/sobre/`, `/privacidade/`, `/contato/` e
`/divulgacao-de-afiliados/` publicavam 2026-12-08 e passaram a publicar
2026-12-29 sem um byte de dado nem de desenho ter mudado).

**A CAUSA ERA ESTRUTURAL E NAO UM ESQUECIMENTO:** a fatia e nomeada por **slug de
pagina servida** (o `gerar-datas-de-codigo.py` REPROVA marca cujo nome nao seja
slug que o item renderiza), e o padrao do nao marcado e `compartilhado`, que data
TODA pagina do `renderiza`. A casca declara `renderiza: ["*"]`, que e verdade.
**Nao havia onde por a cura da porta: ela nao renderiza nada, e `compartilhado`
era o unico balde que sobrava.**

**A ESCOLHA, ENTRE AS TRES DO DESPACHO: A (a), O NOME RESERVADO** `nenhuma`.
As outras duas e por que nao:

  * **(b) inverter o padrao** — so data pagina o codigo DENTRO de fatia nomeada
    por slug — troca o padrao seguro pelo arriscado: esquecer de marcar passaria a
    publicar data **velha**, que e o lado caro do erro e o defeito que a 20.15
    existe para impedir. O cabecalho deste arquivo escolheu "nao marcar nada
    devolve o comportamento antigo" de proposito, e essa escolha continua certa.
  * **(c) medir o alcance no HTML servido** — derivar que funcao produz byte em
    que pagina — e a unica que nao envelhece e a unica que esta ilha nao tem
    instrumento para fazer: ligar byte servido a trecho de PHP precisaria de um
    instrumento novo, e a 31.3 proibe parir mecanismo ao lado do conserto.

**O CUSTO DA (a) ESTA NOMEADO NO PROPRIO DESPACHO, E ELE E QUE A MARCA HUMANA
ENVELHECE: trecho novo de encanamento nasce NAO MARCADO, logo compartilhado,
logo datando tudo de novo — e o erro e SILENCIOSO.** E por isso a `nenhuma` nao
entra sozinha: ela entra com a regra que torna esse erro BARULHENTO, e ela e a do
vazamento com o sinal invertido.

**A REGRA DO VAZAMENTO AO CONTRARIO — e ela fecha a porta por onde o encanamento
volta para o balde errado.** Identificador definido FORA de toda fatia e citado
**so** dentro da `nenhuma` e encanamento sentado no compartilhado: ele nao desenha
pagina nenhuma e esta datando as 12. O portao REPROVA, nomeando o identificador e
a linha. **Medido em 30/12/2026, antes de virar codigo:** dos 72 identificadores
definidos fora da regiao do encanamento nesta casca, **ZERO** e citado so la
dentro — entao a regra nasce verde no arquivo de verdade e so fala no dia em que
alguem puser encanamento no balde compartilhado. E a outra direcao vale igual: os
29 identificadores definidos DENTRO da `nenhuma` nao sao citados fora dela, pela
regra do vazamento de sempre, que nao precisou de excecao.

**A UNICA EXCECAO QUE A `nenhuma` CARREGA, com a causa:** ela esta fora da regra
"fatia que pendura gancho carrega a guarda do proprio slug". Gancho de
encanamento — `rest_api_init`, `wp_loaded`, `updated_option` — **nao tem pagina
para guardar**, e exigir dele o literal `'nenhuma'` seria pedir uma guarda contra
uma pagina que nao existe. A guarda do slug existe para tornar o gancho
EXCLUSIVO de uma pagina; aqui o que se afirma e o contrario — que ele nao e de
pagina nenhuma.

**O QUE A `nenhuma` NAO AFROUXA:** ela nao vira data de pagina em lugar nenhum
(`gerar-datas-de-codigo.py` nao a procura entre os slugs e nao a soma ao
`max()`), e continua sendo cobrada pela desigualdade que amarra os dois graos —
parte nao muda depois do arquivo que a contem.

A MARCA, e ela mora no PHP e em mais lugar nenhum (20.7)
========================================================

    /* rodametria:fatia inicio — a home, e so ela, le a fatia do banco da F2 */
    ... codigo que desenha SO a home ...
    /* rodametria:fim-da-fatia inicio */

Um nome pode ter varios spans (na casca a `inicio` tem tres: constante, ajudante
e filtro). As marcas entram e saem do sha junto com o resto do comentario, entao
marcar nao data nada.
"""

import collections
import json
import os
import re
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))     # ilhas/<ilha>/regras
ILHA = os.path.dirname(AQUI)
RAIZ = os.path.dirname(os.path.dirname(ILHA))

COMPARTILHADO = "compartilhado"

# O NOME RESERVADO: codigo que nao desenha pagina alguma (30/12/2026). Ele e fatia
# para sair do balde `compartilhado`, e nao e slug — logo nao data pagina nenhuma.
NENHUMA = "nenhuma"

ABRE = re.compile(r"^\s*/\*\s*rodametria:fatia\s+([a-z0-9][a-z0-9-]*)\b.*$")
FECHA = re.compile(r"^\s*/\*\s*rodametria:fim-da-fatia\s+([a-z0-9][a-z0-9-]*)\s*\*/\s*$")

# O programa que tira comentario de PHP. Ele usa `token_get_all`, que e o
# tokenizador do proprio PHP — regex sobre PHP erra em `/*` dentro de string e em
# `//` dentro de URL, e errar aqui publica data errada.
TOKENIZADOR = r"""
$src = stream_get_contents( STDIN );
$out = '';
foreach ( token_get_all( $src ) as $t ) {
    if ( is_string( $t ) ) { $out .= $t; continue; }
    list( $id, $texto ) = $t;
    if ( T_COMMENT === $id || T_DOC_COMMENT === $id ) { continue; }
    if ( T_WHITESPACE === $id ) { $out .= ' '; continue; }
    $out .= $texto;
}
echo $out;
"""


def codigo_que_desenha(texto):
    """(codigo normalizado, problema). Comentario fora, versao neutralizada."""
    if not texto.strip():
        return "", None
    try:
        p = subprocess.run(["php", "-r", TOKENIZADOR], input=texto.encode("utf-8"),
                           capture_output=True)
    except FileNotFoundError:
        return None, ("o `php` nao existe neste ambiente, e sem ele o comentario "
                      "nao pode ser tirado com o tokenizador do proprio PHP — "
                      "regex sobre PHP erra em `/*` dentro de string. `null` e "
                      "`nao sabido`, nunca `nao mudou`")
    if p.returncode != 0:
        return None, ("o `php` reprovou o trecho: %s"
                      % (p.stderr.decode("utf-8", "replace").strip()[:200] or "sem mensagem"))
    codigo = re.sub(r" +", " ", p.stdout.decode("utf-8", "replace"))
    # A versao e declaracao SOBRE o arquivo e nao desenha pagina: ela sai.
    codigo = re.sub(r"(define\(\s*'[A-Z0-9_]*_VERSAO'\s*,\s*')[^']*'",
                    r"\1<versao>'", codigo)
    return codigo.strip(), None


def spans_marcados(texto):
    """([(nome, inicio, fim)] em linhas 0-indexadas, inclusivas), problemas."""
    problemas = []
    linhas = texto.split("\n")
    spans = []
    aberto = None
    for n, linha in enumerate(linhas):
        a = ABRE.match(linha)
        f = FECHA.match(linha)
        if a and f:
            problemas.append("linha %d abre e fecha fatia na mesma linha" % (n + 1))
            continue
        if a:
            if aberto is not None:
                problemas.append("linha %d abre a fatia %r com a fatia %r ainda aberta "
                                 "(linha %d) — fatia nao aninha"
                                 % (n + 1, a.group(1), aberto[0], aberto[1] + 1))
                continue
            aberto = (a.group(1), n)
            continue
        if f:
            if aberto is None:
                problemas.append("linha %d fecha a fatia %r sem ter aberto nenhuma"
                                 % (n + 1, f.group(1)))
                continue
            if f.group(1) != aberto[0]:
                problemas.append("linha %d fecha %r e o que estava aberto desde a linha "
                                 "%d e %r" % (n + 1, f.group(1), aberto[1] + 1, aberto[0]))
                aberto = None
                continue
            spans.append((aberto[0], aberto[1], n))
            aberto = None
    if aberto is not None:
        problemas.append("a fatia %r, aberta na linha %d, nunca foi fechada"
                         % (aberto[0], aberto[1] + 1))
    return spans, problemas


def _vazamento(texto, spans):
    """Identificador definido DENTRO de uma fatia e citado FORA das fatias dela."""
    problemas = []
    linhas = texto.split("\n")

    def dentro_de(nome, n):
        return any(s[0] == nome and s[1] <= n <= s[2] for s in spans)

    for nome, ini, fim in spans:
        corpo = "\n".join(linhas[ini:fim + 1])
        definidos = set(re.findall(r"^\s*function\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*\(",
                                   corpo, re.M))
        definidos |= set(re.findall(r"define\(\s*'([A-Z0-9_]+)'\s*,", corpo))
        for ident in sorted(definidos):
            for n, linha in enumerate(linhas):
                if re.search(r"\b%s\b" % re.escape(ident), linha) and not dentro_de(nome, n):
                    problemas.append(
                        "a fatia %r define %s (que e o que a torna exclusiva daquela "
                        "pagina) e ele e citado FORA das fatias %r, na linha %d: %s — "
                        "identificador compartilhado dentro de fatia e o alcapao "
                        "silencioso desta forma, e por isso ele REPROVA"
                        % (nome, ident, nome, n + 1, linha.strip()[:90]))
                    break

    for nome, ini, fim in spans:
        # A `nenhuma` ESTA FORA DESTA REGRA, e a causa e o que ela afirma: gancho de
        # encanamento (`rest_api_init`, `wp_loaded`, `updated_option`) nao tem pagina
        # para guardar. A guarda do slug existe para tornar o gancho EXCLUSIVO de uma
        # pagina; aqui o que se declara e que ele nao e de pagina nenhuma.
        if nome == NENHUMA:
            continue
        corpo = "\n".join(linhas[ini:fim + 1])
        if re.search(r"\badd_(filter|action)\s*\(", corpo) and ("'%s'" % nome) not in corpo:
            problemas.append(
                "a fatia %r pendura gancho (`add_filter`/`add_action`) e nao contem o "
                "literal '%s' — gancho sem a guarda do slug roda em TODA pagina, e "
                "fatia sem guarda nao e exclusiva de pagina nenhuma" % (nome, nome))

    problemas += _encanamento_no_balde_errado(texto, spans)
    return problemas


def _encanamento_no_balde_errado(texto, spans):
    """A REGRA DO VAZAMENTO AO CONTRARIO — a guarda que torna a `nenhuma` barulhenta.

    Identificador definido FORA de toda fatia e citado **so** dentro da `nenhuma` e
    encanamento sentado no balde `compartilhado`: ele nao poe byte em pagina alguma
    e mesmo assim data todas. Esse e o custo que o despacho de 29/12/2026 nomeou na
    saida (a) — *"trecho novo de encanamento nasce nao marcado, logo compartilhado,
    logo datando tudo de novo, e o erro e SILENCIOSO"* —, e esta funcao e o que
    troca o silencio por uma reprovacao com o nome e a linha.

    **A direcao importa e a outra ja existia:** `_vazamento` cobra o identificador
    definido DENTRO da fatia e citado fora (codigo compartilhado escondido numa
    fatia, datando uma pagina so). Esta cobra o contrario (encanamento largado
    fora da fatia, datando todas). Sem as duas, a marca so e confiavel no dia em
    que foi escrita.

    **O que ela NAO cobra, dito para ninguem ler a mais:** identificador que nao e
    citado em lugar nenhum nao e acusado — ausencia de citacao nao prova
    encanamento, e acusar por ausencia e o palpite que este arquivo recusa em toda
    parte. Quem chama por string (`add_action( 'x', 'nome_da_funcao' )`) e citacao
    e conta, porque o nome aparece na linha.
    """
    problemas = []
    if not any(s[0] == NENHUMA for s in spans):
        return problemas
    linhas = texto.split("\n")
    marcadas = set()
    for _nome, ini, fim in spans:
        marcadas.update(range(ini, fim + 1))
    de_nenhuma = set()
    for nome, ini, fim in spans:
        if nome == NENHUMA:
            de_nenhuma.update(range(ini, fim + 1))

    fora = "\n".join(l for n, l in enumerate(linhas) if n not in marcadas)
    definidos = set(re.findall(r"^\s*function\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*\(",
                               fora, re.M))
    definidos |= set(re.findall(r"define\(\s*'([A-Z0-9_]+)'\s*,", fora))

    for ident in sorted(definidos):
        citacoes = []
        for n, linha in enumerate(linhas):
            if not re.search(r"\b%s\b" % re.escape(ident), linha):
                continue
            if re.search(r"^\s*function\s+%s\s*\(" % re.escape(ident), linha):
                continue          # a propria definicao nao e citacao
            if re.search(r"define\(\s*'%s'\s*," % re.escape(ident), linha):
                continue
            citacoes.append(n)
        if not citacoes:
            continue
        if all(n in de_nenhuma for n in citacoes):
            problemas.append(
                "%s e definido FORA de toda fatia (logo no balde %r, que data TODA "
                "pagina do `renderiza`) e e citado SO dentro da fatia %r, na(s) "
                "linha(s) %s — encanamento no balde errado data as paginas que ele "
                "nao desenha, e e este o erro silencioso que a saida (a) do despacho "
                "de 29/12/2026 nomeou: mova o trecho para dentro da fatia %r"
                % (ident, COMPARTILHADO, NENHUMA,
                   ", ".join(str(n + 1) for n in citacoes[:6]), NENHUMA))
    return problemas


def partes_do_texto(texto):
    """(OrderedDict nome -> codigo, problemas). `compartilhado` sempre existe."""
    spans, problemas = spans_marcados(texto)
    if problemas:
        return None, problemas
    problemas += _vazamento(texto, spans)
    if problemas:
        return None, problemas

    linhas = texto.split("\n")
    marcadas = set()
    por_nome = collections.OrderedDict()
    for nome, ini, fim in spans:
        por_nome.setdefault(nome, [])
        por_nome[nome].append("\n".join(linhas[ini:fim + 1]))
        marcadas.update(range(ini, fim + 1))

    fora = "\n".join(l for n, l in enumerate(linhas) if n not in marcadas)

    partes = collections.OrderedDict()
    partes[COMPARTILHADO] = fora
    for nome in por_nome:
        partes[nome] = "\n".join(por_nome[nome])
    return partes, []


def shas_do_texto(texto):
    """(OrderedDict nome -> sha256 do codigo, problemas)."""
    import hashlib
    partes, problemas = partes_do_texto(texto)
    if problemas:
        return None, problemas
    shas = collections.OrderedDict()
    for nome, trecho in partes.items():
        if nome == COMPARTILHADO:
            codigo, problema = codigo_que_desenha(trecho)
        else:
            # A fatia e um trecho solto: ela nao abre `<?php`, entao o
            # tokenizador precisa do prefixo para ler PHP e nao HTML cru.
            codigo, problema = codigo_que_desenha("<?php\n" + trecho)
        if problema:
            return None, ["a parte %r nao pudo ser lida: %s" % (nome, problema)]
        shas[nome] = hashlib.sha256(codigo.encode("utf-8")).hexdigest()
    return shas, []


def shas_do_arquivo(caminho):
    with open(caminho, encoding="utf-8") as f:
        return shas_do_texto(f.read())


# ---------------------------------------------------------------------------
# A ARQUEOLOGIA — a data da primeira semeadura, medida no git e nunca digitada.
#
# O PROBLEMA QUE ELA RESOLVE, e ele e real: a marca nasce HOJE, entao as versoes
# antigas do arquivo nao a tem, e comparar "o codigo inteiro de ontem" com "o
# codigo menos as fatias de hoje" da diferente SEMPRE — o que dataria toda parte
# com a data de hoje, que e exatamente a mentira que este arquivo existe para
# tirar do ar.
#
# A SAIDA, validada na medicao de 18/12/2026 antes de virar codigo: a fatia de
# hoje tem ANCORAS — a primeira e a ultima linha de CODIGO dentro das marcas —,
# e essas duas linhas existem igual nas versoes antigas enquanto aquele trecho
# existir. Recortando por ancora, o compartilhado de versoes diferentes vira
# comparavel. Ancora que nao casa EXATAMENTE uma vez devolve "nao sabido", e nao
# um palpite: foi assim que a medicao de 18/12 achou `b5db1b6b17daed55` igual em
# 08/12 e em 17/12 e datou o compartilhado da casca em 2026-12-08.
# ---------------------------------------------------------------------------

def ancoras_das_fatias(texto):
    """{nome: [(abertura, fechamento)]}, problemas.

    A ABERTURA e a primeira linha de CODIGO dentro das marcas. O FECHAMENTO sao
    as DUAS ultimas, verbatim — e duas, nao uma, porque a ultima linha de quase
    todo bloco PHP e `}`, que casa cedo demais: na fatia do ajudante a primeira
    `}` de coluna zero fecha a FUNCAO e nao a fatia, e cortar ali deixaria um `}`
    orfao no compartilhado, dando sha diferente com cara de "o codigo mudou".
    """
    spans, problemas = spans_marcados(texto)
    if problemas:
        return None, problemas
    linhas = texto.split("\n")
    ancoras = collections.OrderedDict()
    for nome, ini, fim in spans:
        codigo = [n for n in range(ini + 1, fim) if linhas[n].strip()
                  and not linhas[n].strip().startswith(("*", "/*", "//"))]
        if not codigo:
            problemas.append("a fatia %r (linha %d) nao tem linha de codigo nenhuma "
                             "dentro das marcas" % (nome, ini + 1))
            continue
        # A ABERTURA CRESCE ATE SER UNICA: nesta casca a primeira linha dos DOIS
        # filtros de `rodametria_data_da_pagina` e identica, e ancora ambigua
        # recortaria o filtro errado. Com duas linhas a guarda do slug entra e
        # desempata.
        abre = linhas[codigo[0]]
        for k in range(2, min(8, len(codigo)) + 1):
            if texto.count(abre) == 1:
                break
            abre = "\n".join(linhas[codigo[0]:codigo[k - 1] + 1])
        if texto.count(abre) != 1:
            problemas.append("a fatia %r (linha %d) nao tem abertura unica nem com 8 "
                             "linhas de codigo — sem ancora nao ha arqueologia"
                             % (nome, ini + 1))
            continue
        # O FECHAMENTO CRESCE SO ATE DAR CHAVE BALANCEADA, e e ao contrario da
        # abertura: ancora de fechamento longa demais capta o CORPO da fatia, e
        # corpo e o que muda entre versoes — na casca, o fechamento de duas linhas
        # do filtro da home carregava a chamada do ajudante, que nasceu em 17/12 e
        # por isso nao casava na versao de 08/12. Curto e estavel; comprido e
        # version-specific.
        fecha = None
        for k in range(1, min(6, len(codigo)) + 1):
            tentativa = "\n".join(linhas[codigo[-k]:codigo[-1] + 1])
            j = texto.index(abre)
            f = texto.find(tentativa, j)
            if f < 0:
                continue
            recorte = texto[j:f + len(tentativa)]
            if recorte.count("{") == recorte.count("}"):
                fecha = tentativa
                break
        if fecha is None:
            problemas.append("a fatia %r (linha %d) nao fecha com chave balanceada nem "
                             "com 6 linhas de codigo no fechamento" % (nome, ini + 1))
            continue
        ancoras.setdefault(nome, [])
        ancoras[nome].append((abre, fecha))
    return ancoras, problemas


def cortar_por_ancora(texto, ancoras):
    """Tira de `texto` os trechos entre as ancoras. (texto, [o que nao deu])."""
    nao_achados = []
    for nome, pares in ancoras.items():
        for abre, fecha in pares:
            quantas = texto.count(abre)
            if quantas == 0:
                # A FATIA NAO EXISTIA NESTA VERSAO, e isso nao e `nao sabido`: nao
                # ha o que cortar, e o compartilhado daquele dia era o codigo
                # inteiro mesmo. Foi o caso medido em 18/12: a constante e o
                # ajudante da home NASCERAM em 17/12, entao em 08/12 nao havia
                # nada deles para recortar.
                continue
            if quantas > 1:
                nao_achados.append("%s: a abertura %r aparece %d vezes, e ancora "
                                   "ambigua devolve `nao sabido` em vez de palpite"
                                   % (nome, abre.strip()[:50], quantas))
                continue
            j = texto.index(abre)
            k = texto.find(fecha, j)
            if k < 0:
                nao_achados.append("%s: o fechamento %r nao aparece depois da abertura"
                                   % (nome, fecha.strip()[:50]))
                continue
            recorte = texto[j:k + len(fecha)]
            if recorte.count("{") != recorte.count("}"):
                nao_achados.append("%s: o recorte saiu com chave desbalanceada (%d `{` "
                                   "para %d `}`) — sinal de fechamento que casou cedo "
                                   "demais" % (nome, recorte.count("{"), recorte.count("}")))
                continue
            texto = texto[:j] + texto[k + len(fecha):]
    return texto, nao_achados


def _git(args):
    p = subprocess.run(["git"] + args, capture_output=True, text=True, cwd=RAIZ)
    return p.stdout if p.returncode == 0 else ""


def fronteiras_do_clone():
    caminho = os.path.join(RAIZ, ".git", "shallow")
    if not os.path.exists(caminho):
        return set()
    return set(open(caminho).read().split())


def datar_partes_no_historico(rel, limite=60):
    """{nome: data|None}, relato. `rel` e o caminho a partir da raiz do repo."""
    import hashlib
    relato = []
    caminho = os.path.join(RAIZ, rel)
    with open(caminho, encoding="utf-8") as f:
        hoje_txt = f.read()
    ancoras, problemas = ancoras_das_fatias(hoje_txt)
    if problemas:
        return None, problemas

    commits = [l.split() for l in _git(["log", "--format=%H %cd",
                                        "--date=format:%Y-%m-%d", "--", rel]).split("\n") if l]
    if not commits:
        return None, ["o git deste clone nao tem commit nenhum de %s" % rel]
    fronteiras = fronteiras_do_clone()
    relato.append("%d commit(s) de %s na janela deste clone%s"
                  % (len(commits), rel,
                     " (CLONE RASO: %d fronteira(s))" % len(fronteiras) if fronteiras else ""))

    def partes_da_versao(txt):
        """({parte: sha}, [o que nao deu]). `None` e `nao sabido`.

        A FATIA de uma versao antiga e a concatenacao dos spans dela que AQUELA
        versao tem — se um span nasceu depois, ele nao esta la, e o sha sai
        diferente do de hoje, que e a resposta certa: a fatia mudou no dia em que
        o span nasceu.
        """
        sem, faltando = cortar_por_ancora(txt, ancoras)
        if faltando:
            return None, faltando
        shas = collections.OrderedDict()
        codigo, problema = codigo_que_desenha(sem)
        if problema:
            return None, [problema]
        shas[COMPARTILHADO] = hashlib.sha256(codigo.encode("utf-8")).hexdigest()
        for nome, pares in ancoras.items():
            pedacos = []
            for abre, fecha in pares:
                if txt.count(abre) != 1:
                    continue
                j = txt.index(abre)
                k = txt.find(fecha, j)
                if k < 0:
                    continue
                pedacos.append(txt[j:k + len(fecha)])
            codigo, problema = codigo_que_desenha("<?php\n" + "\n".join(pedacos))
            if problema:
                return None, [problema]
            shas[nome] = hashlib.sha256(codigo.encode("utf-8")).hexdigest()
        return shas, []

    atual, faltando = partes_da_versao(hoje_txt)
    if atual is None:
        return None, (["a versao de HOJE de %s nao pudo ser recortada pelas proprias "
                       "ancoras" % rel] + faltando)

    # Cada parte desce a historia por conta propria ate o codigo dela DIFERIR. A
    # data da parte e a do commit imediatamente MAIS NOVO que aquele — o commit em
    # que ela passou a ser o que e hoje.
    datas = {}
    mais_novo = dict((nome, commits[0][1]) for nome in atual)
    for sha, data in commits[:limite]:
        if len(datas) == len(atual):
            break
        txt = _git(["show", "%s:%s" % (sha, rel)])
        if not txt:
            break
        versao, faltando = partes_da_versao(txt)
        for nome in atual:
            if nome in datas:
                continue
            if versao is None:
                datas[nome] = mais_novo[nome]
                relato.append("%s: a ancora deixou de casar no commit %s (%s), entao "
                              "dali para tras e `nao sabido` e a data fica em %s "
                              "(limite superior medido): %s"
                              % (nome, sha[:8], data, mais_novo[nome],
                                 "; ".join(faltando)[:120]))
            elif versao.get(nome) != atual[nome]:
                datas[nome] = mais_novo[nome]
                relato.append("%s: mudou em %s (o commit %s ja era outro codigo)"
                              % (nome, mais_novo[nome], sha[:8]))
            elif sha in fronteiras:
                relato.append("%s: igual ate a FRONTEIRA do clone (%s, %s) — a data "
                              "exata e mais velha que a janela e fica `nao sabido`"
                              % (nome, data, sha[:8]))
                datas[nome] = None
            else:
                mais_novo[nome] = data
    for nome in atual:
        if nome not in datas:
            relato.append("%s: igual em todos os %d commits lidos e a janela acabou — "
                          "`nao sabido`" % (nome, min(limite, len(commits))))
    return dict((n, d) for n, d in datas.items() if d), relato


def main():
    import hashlib
    manifest = json.load(open(os.path.join(ILHA, "manifest.json"), encoding="utf-8"),
                         object_pairs_hook=collections.OrderedDict)
    historico = "--historico" in sys.argv
    ruim = 0
    for item in manifest.get("snippets") or []:
        caminho = os.path.join(ILHA, item["arquivo"])
        shas, problemas = shas_do_arquivo(caminho)
        if problemas:
            ruim = 1
            print("REPROVADO  %s" % item["id"])
            for p in problemas:
                print("    " + p)
            continue
        print("%-26s %s" % (item["id"], "  ".join(
            "%s=%s" % (n, s[:12]) for n, s in shas.items())))
        if historico and len(shas) > 1:
            datas, relato = datar_partes_no_historico(
                os.path.join("ilhas", manifest["ilha"], item["arquivo"]))
            for linha in (relato or []):
                print("    " + linha)
    return ruim


if __name__ == "__main__":
    sys.exit(main())
