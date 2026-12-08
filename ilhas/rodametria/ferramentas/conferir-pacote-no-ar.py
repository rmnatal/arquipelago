#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""O PACOTE DE DADO QUE A FERRAMENTA MANDA AO NAVEGADOR, RELIDO NO AR.

    python3 ferramentas/conferir-pacote-no-ar.py
    python3 ferramentas/conferir-pacote-no-ar.py --autoteste   # sem rede

POR QUE ELE NASCEU, E ESTA E A 31.2 COM O DEFEITO NOMEADO. Medido em
08/12/2026 as 16h2xZ, em `https://rodametria.com.br/` com quebra de cache, o
HTML servido da home trazia, dentro do pacote `var D` da F1:

    {"id":"campinas","nome":"Campinas","ato_lido":false,"limite_kmh":20}
    {"id":"rio-de-janeiro","nome":"Rio de Janeiro","ato_lido":false,"limite_kmh":25}

Os dois numeros sao de municipio com o ato NAO LIDO, e os 25 km/h sao
exatamente o numero que a prosa da MESMA pagina gasta um paragrafo recusando:
*"A gente nao leu o ato dessa prefeitura, entao nao diz aqui qual e o limite de
la"*. No banco, `dados/municipios.json`, os quatro registros sao `pendente` e a
atribuicao ao Rio e de um publicador de NIVEL 7, o mais fraco que este banco
aceita em qualquer campo.

O comentario de `rodametria_f1_municipios_para_o_js()` escreve a regra desde
06/11/2026 — *"mandar o numero dele faria o navegador publicar um limite que a
pagina se recusa a publicar"* — e a linha de baixo mandava o numero SEMPRE. O
conserto de 06/11 trocou o NOME da chave (`publicavel` -> `ato_lido`, porque a
32.4 proibe a palavra de bastidor no HTML servido) e deixou o NUMERO viajando.
Ficou 32 dias no ar, e os 86 portoes desta ilha ficaram verdes nos 32, porque
TODOS leem o texto que a pessoa ve e NENHUM relia o pacote.

A FAMILIA E A DA 32.4-b, na frase dela: *"a 32.4 e sobre o que a pagina SERVE,
nao sobre o que o leitor VE"*. O JS nunca le o campo com `ato_lido` falso
(`if ( m.ato_lido && m.limite_kmh !== null )`), entao o numero era dado MORTO
para o visitante e dado VIVO para quem le o fonte — que e o que a visao geral de
IA ingere (secao 5). Numero que a prosa recusa nao viaja no pacote.

E A TERCEIRA CONTA (secao 8): a lista de municipios e RECONTADA aqui, em
Python, direto de `dados/municipios.json`, por um caminho diferente do que o PHP
usa, e comparada com o que foi ao ar. Duas metades que contam a mesma coisa
ficam verdes quando erram juntas.
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
ILHA = os.path.dirname(AQUI)
DOMINIO = "https://rodametria.com.br"

# As chaves que um municipio do pacote pode ter. Chave NOVA aqui nao e ruido: e
# campo que passou a viajar sem ninguem decidir que podia, que e literalmente o
# defeito de 08/12/2026 com outro nome.
CHAVES_DO_MUNICIPIO = ("id", "nome", "ato_lido", "limite_kmh")

falhas = []
registros = []
afirmacoes = 0


def afirma(cond, msg):
    global afirmacoes
    afirmacoes += 1
    if not cond:
        falhas.append(msg)
    return bool(cond)


def registro(msg):
    registros.append(msg)


def buscar(caminho):
    """Devolve (codigo, corpo). Quebra de cache sempre: as afirmacoes daqui sao
    sobre a ORIGEM, nunca sobre o que um intermediario guardou."""
    url = DOMINIO + caminho
    url += ("&" if "?" in caminho else "?") + "v=" + str(int(time.time() * 1000))
    req = urllib.request.Request(url, headers={
        "User-Agent": "rodametria-conferir/1.0",
        "Accept-Encoding": "identity",
    })
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")
    except Exception as e:
        return 0, "ERRO: %s" % e


def pacotes_do_html(html):
    """Todo `var D = {...}` do HTML servido, decodificado como JSON.

    O corte NAO se faz por expressao regular ate o `};`: o pacote tem chaves
    dentro de string (os moldes da ferramenta trazem `{municipio}` e
    `{limite_kmh}`), e regra gulosa ou preguicosa erra as duas pontas. Quem
    fecha a chave e o decodificador de JSON, que sabe onde o objeto acaba.
    """
    achados = []
    dec = json.JSONDecoder()
    for m in re.finditer(r"var\s+D\s*=\s*", html):
        resto = html[m.end():]
        if not resto.startswith("{"):
            continue
        try:
            obj, _ = dec.raw_decode(resto)
        except ValueError:
            achados.append(None)   # pacote ilegivel e achado, nunca silencio
            continue
        achados.append(obj)
    return achados


def municipios_do_banco():
    """A terceira conta: a lista lida do banco, por caminho proprio."""
    caminho = os.path.join(ILHA, "dados", "municipios.json")
    with open(caminho, encoding="utf-8") as f:
        banco = json.load(f)
    saida = []
    for r in banco.get("registros", []):
        saida.append({
            "id": str(r.get("id", "")),
            "nome": str(r.get("nome", "")),
            "ato_lido": r.get("status") == "publicavel",
        })
    return saida


def cobrar_municipios(onde, lista):
    """As afirmacoes do pacote de municipio, nos DOIS sentidos.

    Devolve o numero de municipios cobrados.
    """
    afirma(isinstance(lista, list), "%s: `municipios` do pacote nao e lista" % onde)
    if not isinstance(lista, list):
        return 0

    for i, m in enumerate(lista):
        rotulo = "%s: municipio #%d (%s)" % (onde, i, (m or {}).get("id", "sem id")
                                             if isinstance(m, dict) else "nao e objeto")
        if not afirma(isinstance(m, dict), rotulo + " nao e objeto"):
            continue

        sobrando = sorted(set(m.keys()) - set(CHAVES_DO_MUNICIPIO))
        afirma(not sobrando,
               rotulo + " traz chave que ninguem decidiu publicar: %s — campo novo "
               "no pacote e o defeito de 08/12/2026 com outro nome" % ", ".join(sobrando))

        ato = m.get("ato_lido")
        afirma(isinstance(ato, bool),
               rotulo + " nao declara `ato_lido` como booleano (veio %r)" % (ato,))

        AUSENTE = object()
        limite = m.get("limite_kmh", AUSENTE)
        if not afirma(limite is not AUSENTE,
                      rotulo + " nao declara `limite_kmh`; chave ausente nao declara nada"):
            # Chave que falta e o achado; julgar o VALOR dela depois disso seria
            # inventar um valor para reprovar. A 25.4-b.1 ja diz por que: dado
            # errado e pior que dado nenhum, porque parece dado.
            continue

        if ato is False:
            # A afirmacao central deste portao.
            afirma(limite is None,
                   rotulo + " tem o ato NAO LIDO e manda `limite_kmh` = %r ao "
                   "navegador — a pagina se recusa a publicar esse numero na prosa "
                   "e o serve no fonte (secao 5 e 32.4-b)" % (limite,))
        elif ato is True:
            # O outro sentido: sem o numero, o molde `municipal_conhecido`
            # imprimiria "limita a  km/h". Ato lido sem numero e dado pela metade.
            afirma(isinstance(limite, (int, float)),
                   rotulo + " tem o ato LIDO e nao manda numero (`limite_kmh` = %r): "
                   "o molde `municipal_conhecido` sai com o buraco na tela" % (limite,))

    return len(lista)


def cobrar_terceira_conta(onde, lista):
    """O que foi ao ar contra o banco relido aqui, item por item e na ordem."""
    banco = municipios_do_banco()
    if not afirma(len(lista) == len(banco),
                  "%s: o pacote leva %d municipio(s) e o banco tem %d"
                  % (onde, len(lista), len(banco))):
        return
    for ar, bc in zip(lista, banco):
        if not isinstance(ar, dict):
            continue
        afirma(ar.get("id") == bc["id"],
               "%s: `id` no ar (%r) nao e o do banco (%r)" % (onde, ar.get("id"), bc["id"]))
        afirma(ar.get("nome") == bc["nome"],
               "%s: `nome` no ar (%r) nao e o do banco (%r)" % (onde, ar.get("nome"), bc["nome"]))
        afirma(ar.get("ato_lido") == bc["ato_lido"],
               "%s: `ato_lido` de %s no ar e %r e o banco diz %r"
               % (onde, bc["id"], ar.get("ato_lido"), bc["ato_lido"]))


def urls_do_sitemap():
    cod, mapa = buscar("/wp-sitemap-posts-page-1.xml")
    if not afirma(cod == 200, "wp-sitemap-posts-page-1.xml respondeu %s" % cod):
        return []
    urls = re.findall(r"<loc>([^<]+)</loc>", mapa)
    afirma(len(urls) >= 1, "o sitemap nao publica nenhuma URL")
    return urls


def main():
    if "--autoteste" in sys.argv:
        return autoteste()

    urls = urls_do_sitemap()
    if not urls:
        return encerrar()
    registro("sitemap: %d URL(s)" % len(urls))

    com_pacote = 0
    com_municipio = 0
    for u in urls:
        caminho = u.replace(DOMINIO, "") or "/"
        cod, html = buscar(caminho)
        if not afirma(cod == 200, "%s respondeu %s" % (caminho, cod)):
            continue
        pacotes = pacotes_do_html(html)
        for n, p in enumerate(pacotes):
            if not afirma(p is not None,
                          "%s: pacote `var D` #%d nao decodifica como JSON" % (caminho, n)):
                continue
            com_pacote += 1
            if "municipios" in p:
                onde = "%s pacote #%d" % (caminho, n)
                qtd = cobrar_municipios(onde, p["municipios"])
                cobrar_terceira_conta(onde, p["municipios"])
                com_municipio += 1
                registro("%s: %d municipio(s) cobrado(s)" % (onde, qtd))

    registro("%d pacote(s) `var D` lido(s) nas %d URL(s)" % (com_pacote, len(urls)))

    # A camada municipal e UMA no site: a F1, que mora na home. Zero pacote com
    # `municipios` nao e "nada a medir" — e o portao medindo o lugar errado, e
    # foi assim que a 32.5-b descreveu a regua que certifica a pagina que o
    # autor abriu.
    afirma(com_municipio >= 1,
           "nenhuma URL do sitemap serve pacote com `municipios`: a camada 2 da F1 "
           "saiu do ar ou este portao deixou de alcancar a pagina que a serve")

    return encerrar()


# ---------------------------------------------------------------- autoteste ---

MUNDO_MEDIDO_EM_08_12 = [
    {"id": "campinas", "nome": "Campinas", "ato_lido": False, "limite_kmh": 20},
    {"id": "rio-de-janeiro", "nome": "Rio de Janeiro", "ato_lido": False, "limite_kmh": 25},
    {"id": "joinville", "nome": "Joinville", "ato_lido": False, "limite_kmh": None},
    {"id": "sao-jose-dos-campos", "nome": "Sao Jose dos Campos", "ato_lido": False,
     "limite_kmh": None},
]

MUNDO_CONSERTADO = [
    {"id": "campinas", "nome": "Campinas", "ato_lido": False, "limite_kmh": None},
    {"id": "rio-de-janeiro", "nome": "Rio de Janeiro", "ato_lido": False, "limite_kmh": None},
    {"id": "joinville", "nome": "Joinville", "ato_lido": False, "limite_kmh": None},
    {"id": "sao-jose-dos-campos", "nome": "Sao Jose dos Campos", "ato_lido": False,
     "limite_kmh": None},
]


def _mundo(lista, terceira_conta=False):
    """Roda as afirmacoes sobre um mundo fabricado e devolve as falhas dele."""
    global falhas, afirmacoes
    guardadas, guardado = falhas, afirmacoes
    falhas, afirmacoes = [], 0
    cobrar_municipios("mundo", lista)
    if terceira_conta:
        cobrar_terceira_conta("mundo", lista)
    minhas, quantas = falhas, afirmacoes
    falhas, afirmacoes = guardadas, guardado
    return minhas, quantas


def autoteste():
    """As duas pontas, e elas tem de DISCORDAR — senao a regua nao morde.

    A palavra do veredito nao se escreve na narracao de um mundo cobrado: a
    bancada desta ilha le `REPROVADO` em qualquer linha como o veredito da
    passada, e foi assim que dois portoes nasceram INERTES em 08/12/2026 de
    manha. Mundo que tem de falhar se narra como COBRADO.
    """
    print("AUTOTESTE — sem rede, mundos fabricados")

    # 1. O mundo medido no ar em 08/12/2026: tem de ser COBRADO, e nos dois
    #    municipios que mandavam numero.
    f, q = _mundo(MUNDO_MEDIDO_EM_08_12)
    afirma(len(f) == 2,
           "o mundo medido em 08/12 devia ser COBRADO em 2 municipios e foi em %d" % len(f))
    afirma(all("ato NAO LIDO e manda `limite_kmh`" in x for x in f),
           "a cobranca do mundo de 08/12 nao e a do numero que viaja: %r" % (f,))
    print("  . mundo de 08/12 (o defeito real): COBRADO em %d de 4, %d afirmacao(oes)"
          % (len(f), q))

    # 2. O mundo consertado: nenhuma cobranca.
    f, q = _mundo(MUNDO_CONSERTADO)
    afirma(not f, "o mundo consertado foi cobrado sem motivo: %r" % (f,))
    print("  . mundo consertado: livre, %d afirmacao(oes)" % q)

    # 3. O outro sentido: ato LIDO e sem numero tem de ser COBRADO tambem,
    #    senao o molde `municipal_conhecido` sai com buraco na tela.
    f, _ = _mundo([{"id": "x", "nome": "X", "ato_lido": True, "limite_kmh": None}])
    afirma(len(f) == 1 and "nao manda numero" in f[0],
           "ato LIDO sem numero passou: %r" % (f,))
    print("  . ato lido sem numero: COBRADO")

    # 4. Chave nova no pacote tem de ser COBRADA.
    f, _ = _mundo([{"id": "x", "nome": "X", "ato_lido": False, "limite_kmh": None,
                    "limite_potencia_w": 350}])
    afirma(len(f) == 1 and "limite_potencia_w" in f[0],
           "chave nova no pacote passou calada: %r" % (f,))
    print("  . chave nova no pacote (`limite_potencia_w`): COBRADA")

    # 5. Chave AUSENTE nao declara nada, e isso e diferente de `null`.
    f, _ = _mundo([{"id": "x", "nome": "X", "ato_lido": False}])
    afirma(len(f) == 1 and "chave ausente" in f[0],
           "`limite_kmh` ausente passou como se fosse null: %r" % (f,))
    print("  . `limite_kmh` ausente: COBRADA")

    # 6. A terceira conta: o pacote que diz `ato_lido` diferente do banco tem de
    #    ser COBRADO, e o banco de verdade e que entra na conta.
    mentira = [dict(m) for m in MUNDO_CONSERTADO]
    mentira[0]["ato_lido"] = True
    mentira[0]["limite_kmh"] = 20
    f, _ = _mundo(mentira, terceira_conta=True)
    afirma(any("o banco diz" in x for x in f),
           "pacote discordando do banco passou: %r" % (f,))
    print("  . pacote dizendo `ato_lido` que o banco nega: COBRADO")

    # 7. O leitor de pacote, no corte que a expressao regular erra: molde com
    #    chave dentro de string.
    html = ('<script>var D = {"moldes":{"a":"{municipio} limita a {limite_kmh} km/h"},'
            '"municipios":[{"id":"x","nome":"X","ato_lido":false,"limite_kmh":null}]};'
            '\n  var outra = 1;</script>')
    ps = pacotes_do_html(html)
    afirma(len(ps) == 1 and ps[0] is not None, "o leitor de pacote nao achou o pacote")
    if ps and ps[0]:
        afirma(ps[0]["moldes"]["a"].endswith("km/h"),
               "o leitor cortou o pacote no meio de um molde com chave")
        afirma(len(ps[0]["municipios"]) == 1, "o leitor perdeu a lista de municipios")
    print("  . leitor de pacote com molde `{chave}` dentro de string: inteiro")

    # 8. Pacote ilegivel e ACHADO, nunca silencio.
    ps = pacotes_do_html('<script>var D = {"a": ;</script>')
    afirma(ps == [None], "pacote ilegivel saiu como se nao existisse: %r" % (ps,))
    print("  . pacote ilegivel: achado, nao silencio")

    return encerrar()


def encerrar():
    for r in registros:
        print("  . %s" % r)
    print("")
    for f in falhas:
        print("FALHA %s" % f)
    print("")
    print("%d afirmacao(oes), %d falha(s)." % (afirmacoes, len(falhas)))
    print("APROVADO" if not falhas else "REPROVADO")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
