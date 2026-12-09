# -*- coding: utf-8 -*-
"""PORTAO DA PROMESSA DE BUSCA — a pagina que promete servir a palavra que a
propria regua dela recusa, e que afirma a busca da loja que ninguem pediu.

NASCEU DE UM DEFEITO MEDIDO NO AR AS 19h2xZ DE 09/12/2026 EM
`https://rodametria.com.br/veiculos/moto-eletrica/`, a pagina da maior cabeca
deste nicho (823 mil buscas/mes), e ele tinha DUAS metades na mesma pagina:

(1) `o_que_e` servia **"Na loja ela aparece como moto, como scooter e como
    ciclomotor eletrico, e os tres nomes caem na mesma busca."** A `escada_medida`
    daquela consulta tem DOIS degraus — `moto eletrica adulto` e `moto eletrica` —
    e mais nenhum: as outras duas palavras NUNCA foram pedidas a loja por
    instrumento nenhum desta ilha. Sondadas nesta passada (`dados/
    palavra-da-loja-2026-12-09.json`): `scooter eletrica adulto` devolve **60**
    ofertas e `ciclomotor eletrico` devolve **60**, e das **120** nenhuma serve a
    familia da moto. A frase afirmava o estado da busca de uma loja, escrita a
    mao, sobre chave que o repositorio nao tem.

(2) A resposta do `FAQPage` de *"Moto eletrica e scooter eletrica sao a mesma
    coisa?"* servia **"Na loja, quase. O mesmo anuncio usa as duas palavras, e
    por isso esta pagina serve as duas."** Esta metade e falsa no MECANISMO e nao
    na vitrine: `exige_todas` da familia `moto-eletrica` pede a palavra `moto` no
    titulo, entao anuncio que so se chama scooter sai `fora_da_familia / moto`
    **sempre**, em qualquer dia e com qualquer catalogo. Nao era frase que
    envelheceu — ela nunca foi verdade desde que a familia foi declarada, em
    16/11/2026.

POR QUE NENHUM DOS 82 PORTOES VIA NENHUMA DAS DUAS, e a resposta e a mesma da
remissao de camada: as reguas de texto desta ilha medem AFIRMACAO (habilitacao,
peso, quantificador por extenso, proporcao, superlativo) e NUMERO digitado. As
duas frases nao tem numero, nao tem quantificador e nao tem superlativo — `os
tres nomes` e uma CONTAGEM de nomes que a propria frase enumera, e ela esta
certa: a pagina nomeia tres. O que esta errado e o VERBO: `caem na mesma busca` e
`serve as duas` sao afirmacoes sobre a BUSCA e sobre a REGUA, e nenhuma regua
desta ilha perguntava a busca nem a regua. A regua velha fica VERDE sobre as
duas, e o autoteste deste arquivo cobra isso, mundo 1, com ela ao lado.

A CLASSE TEM NOME: PROMESSA DE BUSCA. Prosa que afirma que palavras diferentes
acham a mesma coisa na loja, ou que esta pagina serve mais de uma palavra.

A REGUA, E ELA TEM DUAS COBRANCAS E NENHUMA E DE GOSTO:
  (a) a palavra tem de ser MEDIDA — presente numa chave de `escada_medida`
      daquela consulta, que e o unico lugar desta ilha onde mora o que a loja
      respondeu a uma palavra;
  (b) a palavra tem de ser ACEITA — a familia declarada daquela consulta tem de
      deixar passar um titulo cujo substantivo e aquela palavra. A cobranca roda
      `julgar_declaracao()`, a MESMA funcao que o coletor usa para gravar
      veredito: duas copias da regua de relevancia seriam a segunda declaracao do
      mesmo fato que a 20.7 proibe nesta ilha.

ESCOPO, DITO PARA NAO PARECER MAIOR DO QUE E: este portao le a CAMADA DECLARADA
das paginas de produto (`dados/paginas-de-produto.json`), que e onde o defeito
morava e de onde o PHP serve a prosa verbatim. Ele NAO alcanca a prosa escrita
dentro do PHP (a F2 e a casca, a terceira camada que
`dados/liberacoes-de-quantificador.json` registra) — e isso e deliberado: a
classe so existe onde existe `familia` e `escada_medida`, e so a pagina de
produto as tem. Camada de produto nova nasce JA coberta, porque o portao varre as
paginas do arquivo em vez de uma lista escrita a mao.

E O QUE ELE NAO FAZ: nao manda a escada ganhar degrau. A sonda que o pagou mostra
o contrario — chave que devolve a familia vizinha nao e degrau, e degrau que
devolve zero a cada coleta e chamada de API paga para reler a mesma recusa, que e
a aritmetica da 20.16 para parede de egresso. O conserto da pagina foi a PROSA
sair, nao a escada crescer.
"""
from __future__ import unicode_literals

import importlib.util
import io
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
ILHA = os.path.dirname(AQUI)
PAGINAS = os.path.join(ILHA, "dados", "paginas-de-produto.json")
CONSULTAS = os.path.join(ILHA, "dados", "consultas-de-produto.json")
BANCO = os.path.join(ILHA, "dados", "anuncios-por-consulta.json")
LIBERACOES = os.path.join(ILHA, "dados", "liberacoes-de-promessa.json")

# ---------------------------------------------------------------------------
# A LISTA E DOS VERBOS DA PROMESSA, nao de toda mencao a `busca`.
#
# A diferenca foi medida e um falso positivo aqui custaria caro: a mesma pagina
# da moto serve, com razao, *"a palavra que a busca da loja exige ja dentro da
# consulta"* e *"a busca da loja devolve moto de brinquedo de crianca"* — as duas
# sao sobre a busca e as duas sao sobre a chave que a escada MEDE (`moto eletrica
# adulto` contra `moto eletrica`), que e o unico degrau que a ilha pediu. Portao
# que reprova pagina certa e o caminho mais curto para alguem passar a ignora-lo
# (20.5). Entao a lista e das formas que afirmam IDENTIDADE de busca entre
# palavras, ou COBERTURA de mais de uma palavra pela pagina.
TERMOS = (
    "caem na mesma busca",
    "cai na mesma busca",
    "caem na mesma chave",
    "cai na mesma chave",
    "caem na mesma consulta",
    "a mesma busca acha",
    "serve as duas",
    "serve as tres",
    "serve os dois",
    "serve os tres",
    "servem a mesma busca",
    "sao a mesma busca",
    "e a mesma busca",
    "da na mesma busca",
    "dao na mesma busca",
)


def _normal(t):
    return re.sub(r"\s+", " ", (t or "")).strip()


def _modulo(nome, caminho):
    spec = importlib.util.spec_from_file_location(nome, caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def relevancia():
    """A regua de relevancia desta ilha, importada e nunca recopiada (20.7)."""
    return _modulo("relevancia_do_anuncio",
                   os.path.join(AQUI, "teste-relevancia-do-anuncio.py"))


# ---------------------------------------------------------------------------
# (A) A PALAVRA FOI MEDIDA?
# ---------------------------------------------------------------------------
def palavra_medida(palavra, escada_medida):
    """A palavra aparece na CHAVE de algum degrau que a ilha mediu?

    `escada_medida` e a lista de degraus que a coleta gravou, com a chave que foi
    pedida a loja e quantas ofertas ela devolveu. E o unico lugar desta ilha em
    que mora o que a loja RESPONDEU a uma palavra — e e por isso que a cobranca e
    aqui e nao na escada DECLARADA: declarar uma chave e intencao, e o passo 3 da
    secao 1 do contrato ja ensinou nesta fabrica que intencao e atividade
    discordam exatamente no caso que importa.

    Degrau com `ofertas_lidas` ZERO nao mede nada e NAO conta: chave que a loja
    nao respondeu continua sem resposta, e contar a tentativa como medicao e a
    familia do `ultimo` do Sync que diz que rodou sem ter aplicado (20.9).
    """
    alvo = _normal(palavra).lower()
    if not alvo:
        return False
    for degrau in escada_medida or []:
        if not (degrau.get("ofertas_lidas") or 0):
            continue
        if alvo in _normal(degrau.get("chave")).lower():
            return True
    return False


# ---------------------------------------------------------------------------
# (B) A FAMILIA ACEITA A PALAVRA?
# ---------------------------------------------------------------------------
def titulo_de_sonda(palavra, familia):
    """Um titulo minimo em que `palavra` esta no lugar do substantivo.

    A sonda troca SO o substantivo e mantem tudo o mais que a familia exige — as
    outras palavras de `exige_todas` e o primeiro qualificador de `exige_alguma`
    —, para a unica pergunta do veredito ser *"esta palavra pode ser o nome do
    produto nesta pagina?"*. Titulo fabricado com menos do que a familia pede
    reprovaria por falta do qualificador e responderia outra pergunta: e a
    armadilha que a 20.8 nomeia, o instrumento que responde sem ser sobre o que se
    perguntou.
    """
    exige_todas = list(familia.get("exige_todas") or [])
    substantivo = familia.get("substantivo") or (exige_todas[0] if exige_todas else "")
    partes = [_normal(palavra)]
    partes += [p for p in exige_todas if p != substantivo]
    alguma = list(familia.get("exige_alguma") or [])
    if alguma:
        partes.append(alguma[0])
    return " ".join(p for p in partes if p)


def familia_aceita(palavra, familia, rel=None):
    """(aceita, recusado_por, exigencia_que_faltou) pela regua DO COLETOR."""
    rel = rel or relevancia()
    ok, por, exig, _ = rel.julgar_declaracao(titulo_de_sonda(palavra, familia),
                                             familia)
    return (bool(ok), por, exig)


# ---------------------------------------------------------------------------
# (C) AS LIBERACOES
# ---------------------------------------------------------------------------
def carregar_liberacoes(caminho=None):
    """As liberacoes escritas, ou lista vazia se o arquivo nao existir.

    Arquivo ausente NAO e liberacao implicita: e zero liberacao. Liberacao que
    nao esta escrita nao existe, e e a mesma forma das duas outras camadas
    declaradas desta ilha (quantificador e remissao), pela mesma razao —
    liberacao morta e tao perigosa quanto frase sem liberacao, porque ela parece
    conferida.
    """
    caminho = caminho or LIBERACOES
    if not os.path.exists(caminho):
        return []
    with io.open(caminho, encoding="utf-8") as f:
        return list(json.load(f).get("promessas_declaradas_permitidas") or [])


def problemas_de_promessa(onde, textos, familia, escada_medida,
                          liberacoes=None, rel=None):
    """As promessas de busca de uma pagina de produto, uma por ocorrencia.

    Devolve uma lista de frases de reprovacao — vazia quer dizer limpo.

    A LIBERACAO E POR OCORRENCIA, A ANCORA E LITERAL E AS PALAVRAS SAO
    CONFERIDAS, uma a uma, nas duas cobrancas da regua. Liberacao sem `palavras`
    nao libera: ela seria um passe para a frase sem o teste que a frase afirma.
    """
    liberacoes = carregar_liberacoes() if liberacoes is None else liberacoes
    rel = rel or relevancia()
    maus = []
    for texto in textos:
        t = _normal(texto)
        baixo = t.lower()
        for termo in TERMOS:
            if termo not in baixo:
                continue
            lib = None
            for cand in liberacoes:
                ancora = _normal(cand.get("ancora_no_ar"))
                if (cand.get("termo") == termo and cand.get("pagina") == onde
                        and ancora and termo in ancora.lower() and ancora in t):
                    lib = cand
                    break
            if lib is None:
                maus.append(
                    "%s: promessa de busca %r sem liberacao escrita — a frase "
                    "afirma a busca da loja ou a cobertura desta pagina, e "
                    "nenhuma das duas sai de prosa: %r"
                    % (onde, termo, t[:200]))
                continue
            palavras = [p for p in (lib.get("palavras") or []) if _normal(p)]
            if not palavras:
                maus.append(
                    "%s: a liberacao de %r nao nomeia `palavras` — liberacao sem "
                    "as palavras que ela promete nao e conferivel" % (onde, termo))
                continue
            for palavra in palavras:
                if not palavra_medida(palavra, escada_medida):
                    maus.append(
                        "%s: a liberacao de %r promete a palavra %r, e nenhum "
                        "degrau medido desta consulta a pediu a loja — a `escada_"
                        "medida` e o unico lugar onde mora o que a loja respondeu"
                        % (onde, termo, palavra))
                aceita, por, exig = familia_aceita(palavra, familia, rel)
                if not aceita:
                    maus.append(
                        "%s: a liberacao de %r promete a palavra %r, e a familia "
                        "declarada desta consulta a recusa (%s / %r) — a pagina "
                        "nao pode servir a palavra que a propria regua dela joga "
                        "fora" % (onde, termo, palavra, por, exig))
    return maus


# ---------------------------------------------------------------------------
# A VARREDURA DO REPOSITORIO
# ---------------------------------------------------------------------------
def textos_da_pagina(pagina):
    """Toda prosa declarada da pagina, achatada, com o campo no rotulo.

    Ela NAO enumera os campos a mao: varre o dicionario inteiro e desce em lista
    e em dicionario. Campo de prosa novo nasce coberto — e a licao do portao do
    quantificador desta ilha, que nasceu nomeando UMA frase de um laco e virou
    varredura quando a mesma classe apareceu numa camada que a lista nao via.
    """
    fora = ("id", "slug", "consulta")
    saida = []

    def desce(v):
        if isinstance(v, dict):
            for k, vv in v.items():
                if k not in fora:
                    desce(vv)
        elif isinstance(v, list):
            for vv in v:
                desce(vv)
        elif isinstance(v, str):
            saida.append(v)

    for k, v in pagina.items():
        if k in fora:
            continue
        desce(v)
    return saida


def _ler(caminho):
    with io.open(caminho, encoding="utf-8") as f:
        return json.load(f)


def varrer(paginas=None, consultas=None, banco=None, liberacoes=None):
    """(problemas, quantas_paginas, quantas_sem_consulta) sobre o repositorio."""
    paginas = _ler(PAGINAS) if paginas is None else paginas
    consultas = _ler(CONSULTAS) if consultas is None else consultas
    banco = _ler(BANCO) if banco is None else banco
    rel = relevancia()

    familia_de = {}
    for c in consultas.get("consultas") or []:
        if c.get("familia"):
            familia_de[c.get("id")] = c["familia"]
    escada_de = {}
    for b in banco.get("consultas") or []:
        escada_de[b.get("id")] = b.get("escada_medida") or []

    problemas, n, sem_consulta = [], 0, 0
    for p in paginas.get("paginas") or []:
        pid = p.get("id")
        familia = familia_de.get(pid)
        if not familia:
            sem_consulta += 1
            continue
        n += 1
        problemas += problemas_de_promessa(
            pid, textos_da_pagina(p), familia, escada_de.get(pid) or [],
            liberacoes=liberacoes, rel=rel)
    return problemas, n, sem_consulta


# ---------------------------------------------------------------------------
# O AUTOTESTE — o PRIMEIRO mundo e o MEDIDO, e a regua velha vem ao lado
# ---------------------------------------------------------------------------
_falhas = []
_afirmacoes = [0]


def ok(condicao, frase):
    _afirmacoes[0] += 1
    if not condicao:
        _falhas.append(frase)
        print("FALHA: %s" % frase)


FAMILIA_DA_MOTO = {
    "exige_todas": ["moto", "eletric"],
    "exige_alguma": ["adulto", "adultos"],
    "substantivo": "moto",
    "recusa_cabeca_de_outra_familia": ["bicicleta", "patinete"],
}
ESCADA_DA_MOTO = [
    {"degrau": 1, "chave": "moto eletrica adulto", "ofertas_lidas": 60},
    {"degrau": 2, "chave": "moto eletrica", "ofertas_lidas": 60},
]

# As duas frases que estavam NO AR as 19h2xZ de 09/12/2026, copiadas do
# `dados/paginas-de-produto.json` daquele minuto.
FRASE_1 = ("Moto eletrica de adulto e a que voce senta e anda no acelerador, sem "
           "pedalar. Na loja ela aparece como moto, como scooter e como ciclomotor "
           "eletrico, e os tres nomes caem na mesma busca.")
FRASE_2 = ("Na loja, quase. O mesmo anuncio usa as duas palavras, e por isso esta "
           "pagina serve as duas. O que separa de verdade nao e a palavra: e a "
           "potencia nominal, a velocidade maxima e o acelerador.")


def autoteste():
    rel = relevancia()

    # ---- MUNDO 1: o medido. As duas frases de 09/12, e as duas reprovam.
    maus = problemas_de_promessa("moto-eletrica", [FRASE_1, FRASE_2],
                                 FAMILIA_DA_MOTO, ESCADA_DA_MOTO,
                                 liberacoes=[], rel=rel)
    ok(len(maus) == 2,
       "mundo 1: as DUAS frases que estavam no ar reprovam (achou %d)" % len(maus))
    ok(any("caem na mesma busca" in m for m in maus),
       "mundo 1: a frase do `o_que_e` reprova pela identidade de busca")
    ok(any("serve as duas" in m for m in maus),
       "mundo 1: a resposta do FAQPage reprova pela cobertura prometida")

    # ---- MUNDO 1-b: A REGUA VELHA DISCORDA, e e por isso que este arquivo existe.
    # As reguas de texto desta ilha medem digito, proporcao por extenso e
    # superlativo. Nenhuma das duas frases tem nenhum dos tres.
    digito = re.compile(r"\d")
    for nome, frase in (("o_que_e", FRASE_1), ("FAQPage", FRASE_2)):
        ok(not digito.search(frase),
           "mundo 1-b: a frase do %s nao tem digito — a trava de numero "
           "digitado fica VERDE sobre ela" % nome)
    ok("quase" in FRASE_2.lower(),
       "mundo 1-b: a frase do FAQPage trazia `quase`, e a lista de "
       "quantificadores desta ilha nao o cobrava nesta pagina")

    # ---- MUNDO 2: a prosa de HOJE, depois do conserto, passa limpa.
    hoje = ("Moto eletrica de adulto e a que voce senta e anda no acelerador, sem "
            "pedalar. A loja tambem a anuncia como scooter e como ciclomotor "
            "eletrico, e o nome nao e a busca: esta pagina serve o anuncio que se "
            "chama moto, e a scooter de assento entra quando o proprio titulo dela "
            "diz moto tambem.")
    ok(problemas_de_promessa("moto-eletrica", [hoje], FAMILIA_DA_MOTO,
                             ESCADA_DA_MOTO, liberacoes=[], rel=rel) == [],
       "mundo 2: a prosa consertada de hoje passa sem liberacao nenhuma")

    # ---- MUNDO 3: a frase CERTA sobre busca nao e reprovada (o falso positivo
    # que custaria o portao). As duas estao no ar na mesma pagina, hoje.
    certas = ["E quem digita motos eletricas para adultos chega a esta mesma "
              "pagina: e a mesma compra, com a palavra que a busca da loja exige "
              "ja dentro da consulta.",
              "Sem o adulto ali, a busca da loja devolve moto de brinquedo de "
              "crianca no lugar do veiculo que voce quer comprar."]
    ok(problemas_de_promessa("moto-eletrica", certas, FAMILIA_DA_MOTO,
                             ESCADA_DA_MOTO, liberacoes=[], rel=rel) == [],
       "mundo 3: prosa que fala da busca MEDIDA desta pagina nao e reprovada")

    # ---- MUNDO 4: a cobranca (a) — palavra que nenhum degrau pediu.
    lib_scooter = [{"termo": "serve as duas", "pagina": "moto-eletrica",
                    "ancora_no_ar": "esta pagina serve as duas",
                    "palavras": ["scooter"]}]
    maus = problemas_de_promessa("moto-eletrica", [FRASE_2], FAMILIA_DA_MOTO,
                                 ESCADA_DA_MOTO, liberacoes=lib_scooter, rel=rel)
    ok(any("nenhum degrau medido" in m for m in maus),
       "mundo 4: liberacao que promete `scooter` cai na cobranca (a) — nenhum "
       "degrau da escada pediu aquela palavra")
    ok(any("a familia declarada desta consulta a recusa" in m for m in maus),
       "mundo 4: e cai TAMBEM na cobranca (b) — `exige_todas` pede `moto`")
    ok(len(maus) == 2,
       "mundo 4: as duas cobrancas saem SEPARADAS, porque o conserto de cada uma "
       "e diferente (achou %d)" % len(maus))

    # ---- MUNDO 5: a cobranca (b) sozinha — palavra MEDIDA que a familia recusa.
    # O degrau 2 da escada da moto e `moto eletrica`; uma liberacao que prometesse
    # `eletrica` passaria a cobranca (a) e tem de cair na (b).
    lib_eletrica = [{"termo": "serve as duas", "pagina": "moto-eletrica",
                     "ancora_no_ar": "esta pagina serve as duas",
                     "palavras": ["eletrica"]}]
    maus = problemas_de_promessa("moto-eletrica", [FRASE_2], FAMILIA_DA_MOTO,
                                 ESCADA_DA_MOTO, liberacoes=lib_eletrica, rel=rel)
    ok(len(maus) == 1 and "recusa" in maus[0],
       "mundo 5: palavra medida que a familia recusa cai SO na cobranca (b)")

    # ---- MUNDO 6: a liberacao LEGITIMA passa — `moto`, medida e aceita.
    lib_moto = [{"termo": "serve as duas", "pagina": "moto-eletrica",
                 "ancora_no_ar": "esta pagina serve as duas",
                 "palavras": ["moto"]}]
    ok(problemas_de_promessa("moto-eletrica", [FRASE_2], FAMILIA_DA_MOTO,
                             ESCADA_DA_MOTO, liberacoes=lib_moto, rel=rel) == [],
       "mundo 6: liberacao com palavra medida E aceita pela familia libera")

    # ---- MUNDO 7: a liberacao e POR PAGINA, e a de outra pagina nao vale.
    lib_outra = [dict(lib_moto[0], pagina="patinete-eletrico")]
    ok(problemas_de_promessa("moto-eletrica", [FRASE_2], FAMILIA_DA_MOTO,
                             ESCADA_DA_MOTO, liberacoes=lib_outra, rel=rel) != [],
       "mundo 7: liberacao escrita para outra pagina nao libera esta")

    # ---- MUNDO 8: ancora que nao casa com o texto NAO libera (liberacao morta).
    lib_morta = [dict(lib_moto[0], ancora_no_ar="esta pagina serve as duas rodas")]
    ok(problemas_de_promessa("moto-eletrica", [FRASE_2], FAMILIA_DA_MOTO,
                             ESCADA_DA_MOTO, liberacoes=lib_morta, rel=rel) != [],
       "mundo 8: ancora que nao existe no texto NAO libera")

    # ---- MUNDO 9: liberacao sem `palavras` nao e conferivel, e nao libera.
    lib_vazia = [dict(lib_moto[0], palavras=[])]
    maus = problemas_de_promessa("moto-eletrica", [FRASE_2], FAMILIA_DA_MOTO,
                                 ESCADA_DA_MOTO, liberacoes=lib_vazia, rel=rel)
    ok(any("nao nomeia `palavras`" in m for m in maus),
       "mundo 9: liberacao sem `palavras` e denunciada por nao ser conferivel")

    # ---- MUNDO 10: degrau com ZERO oferta lida nao mede nada.
    escada_vazia = [{"degrau": 1, "chave": "scooter eletrica adulto",
                     "ofertas_lidas": 0}]
    ok(not palavra_medida("scooter", escada_vazia),
       "mundo 10: degrau que a loja nao respondeu (0 ofertas) nao mede a palavra")
    ok(palavra_medida("scooter", [{"degrau": 1, "chave": "scooter eletrica",
                                  "ofertas_lidas": 60}]),
       "mundo 10: degrau com oferta lida mede a palavra")

    # ---- MUNDO 11: o titulo de sonda troca SO o substantivo.
    ok(titulo_de_sonda("scooter", FAMILIA_DA_MOTO) == "scooter eletric adulto",
       "mundo 11: a sonda mantem o resto de `exige_todas` e o qualificador")
    ok(familia_aceita("moto", FAMILIA_DA_MOTO, rel)[0],
       "mundo 11: a familia aceita o proprio substantivo dela")

    # ---- MUNDO 12: a varredura NAO enumera campo a mao.
    pagina = {"id": "moto-eletrica", "o_que_e": [FRASE_1],
              "perguntas": [{"pergunta": "p", "resposta": FRASE_2}],
              "campo_que_ninguem_previu": {"fundo": ["serve as tres"]}}
    textos = textos_da_pagina(pagina)
    ok(FRASE_1 in textos and FRASE_2 in textos,
       "mundo 12: a varredura desce em lista e em dicionario")
    ok("serve as tres" in textos,
       "mundo 12: campo de prosa que ninguem previu nasce coberto")
    ok("moto-eletrica" not in textos,
       "mundo 12: o `id` da pagina nao e prosa e nao entra na varredura")

    # ---- MUNDO 13: o REPOSITORIO de hoje, com as liberacoes de verdade.
    problemas, n, sem = varrer()
    ok(problemas == [],
       "mundo 13: o repositorio de hoje esta limpo (%d problema(s): %s)"
       % (len(problemas), problemas[:2]))
    ok(n >= 3,
       "mundo 13: a varredura alcancou as %d pagina(s) de produto com familia" % n)


def main():
    autoteste()
    problemas, n, sem = varrer()
    print("  . %d pagina(s) de produto varrida(s), %d sem consulta declarada"
          % (n, sem))
    for p in problemas:
        print("FALHA: %s" % p)
        _falhas.append(p)
    print("\n%d afirmacao(oes), %d falha(s)." % (_afirmacoes[0] + len(problemas),
                                                 len(_falhas)))
    print("APROVADO" if not _falhas else "REPROVADO")
    return 1 if _falhas else 0


if __name__ == "__main__":
    sys.exit(main())
