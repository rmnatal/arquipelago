#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""O PISO DA 25.2 LEVA A UMA PRATELEIRA DO PRODUTO, OU A UMA DE ACESSORIO? (sem rede)

    python3 ferramentas/teste-piso-que-serve.py
    python3 ferramentas/teste-piso-que-serve.py --autoteste   # mundos fabricados

POR QUE ELE EXISTE, COM URL E DATA (31.2)
=========================================
`escada_de_compra.regra_de_zero` do esquema desta ilha diz, desde 28/10/2026, que
*"chave com ZERO oferta nao vira piso e a escada desce: um botao que leva a uma
pagina de busca vazia e o beco sem saida que o piso existe para impedir"*.

A regra CONTAVA as ofertas e nunca as LIA. Medido as 19h3xZ de 08/12/2026, nas
tres chaves que o proprio `coletar-piso-de-compra.py` havia gravado:

    X13 scooter eletrica           20 ofertas lidas,  0 servem (17 sem_qualificador, 3 fora_da_familia)
    LS Sport scooter eletrica       2 ofertas lidas,  0 servem
    Sousa Bike bicicleta eletrica  20 ofertas lidas,  0 servem

As 20 do X13 sao capa de couro (R$ 42,57 a R$ 84,99), manete de freio, paralama,
retrovisor, bagageiro e um carregador — ZERO scooter. As 2 do LS Sport sao
controle de velocidade de R$ 22,19 e R$ 36,62, de uma loja chamada `LS-STORE`.
As 20 da Sousa Bike sao pastilha de freio, cubo, raio, garfo, cesta, buzina e
banco, todas da mesma loja — ZERO bicicleta.

E O QUE ISSO SERVIA, no ar, em
`https://rodametria.com.br/autonomia-patinete-eletrico/`, lido as 19h2xZ de
08/12/2026 no HTML servido:

    "X13 ... R$ 8.244,00 lido no Mercado Livre em 27/10/2026 — o botao abre a
     Shopee"  [botao: Ver ofertas na Shopee]
    "LS Sport ... R$ 8.856,00 lido no Mercado Livre em 27/10/2026 — o botao abre
     a Shopee"  [botao: Ver ofertas na Shopee]

Um preco de R$ 8.244 de uma loja que o botao nao abre, ao lado de um botao que
abre uma prateleira de capas de R$ 79,99. **Prateleira cheia da coisa errada e o
mesmo beco sem saida que a prateleira vazia, e e pior, porque parece cheia.**

E O DEFEITO NAO ERA DE DADO NEM DE REGUA: ERA DE LUGAR
======================================================
A regua que separa o produto do acessorio existe nesta ilha desde 29/10/2026 —
`ferramentas/teste-relevancia-do-anuncio.py` — e e ela que decide o que entra nas
paginas de produto, com a lista `acessorio` nomeando `capa de chuva`, `espelho`,
`carregador`, `suporte`, `pneu`, `camara`. Ela nunca foi chamada no caminho que
decide o PISO DE REGISTRO, que e o que alimenta o bloco de compra das TRES
ferramentas. Mesma familia do buraco que o `teste-idade-do-preco-da-ferramenta.py`
nomeou em 08/12 pela manha: **esta ilha tem dois bancos de preco e dois caminhos
de oferta, e a regua estava em um dos dois.**

O QUE ESTE PORTAO COBRA
=======================
1. Piso com a regua aplicada tem de ter `ofertas_que_servem >= 1`.
2. `titulos_do_piso` tem de ESTAR GRAVADO, com um titulo por oferta lida —
   ausente nao e medido-e-zero, e essa distincao e a regra inteira (25.2-b).
3. O veredito gravado em cada titulo tem de ser o que a regua diz HOJE. Ele e
   REAPLICADO aqui, nunca lido como fato: procedencia que mente e pior que
   procedencia ausente, e e assim que regua afrouxada apareceria.
4. `ofertas_que_servem` tem de refazer a partir dos titulos.
5. Piso que a regua NAO julgou (peca, tipo sem consulta declarada) tem de trazer
   o motivo escrito. Ele sai como REGISTRO, nunca como aprovacao silenciosa —
   fonte vazia e o estado em que o portao mais precisa falar (25.2-c).

E ELE NAO JULGA O QUE NAO TEM PISO: registro sem `url_busca` nao tem prateleira
a julgar, e a causa dele e cobrada pelo `--conferir` do coletor e pelo validador.

A PALAVRA `REPROVADO` NAO APARECE NA NARRACAO DOS MUNDOS, de proposito: a
bancada desta ilha le `\\bREPROVADO\\b` em QUALQUER linha da saida como o veredito
(`veredito_do_texto`, em `bancada.py`), entao narrar a prova com essa palavra
faria o portao sair INERTE. Os mundos dizem COBRADO; o veredito e a ultima linha.
"""
import argparse
import importlib.util
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
REGUA = AQUI / "teste-relevancia-do-anuncio.py"


def _regua():
    espec = importlib.util.spec_from_file_location("relevancia_do_piso", str(REGUA))
    mod = importlib.util.module_from_spec(espec)
    espec.loader.exec_module(mod)
    return mod


def _ler(nome):
    return json.loads((RAIZ / "dados" / ("%s.json" % nome)).read_text(encoding="utf-8"))


def familias_declaradas(consultas):
    return {c.get("id"): c["familia"] for c in (consultas.get("consultas") or []) if c.get("familia")}


def familia_do(registro, entidade, esquema, familias):
    """(familia, motivo). A mesma leitura do coletor, e ela sai do ESQUEMA."""
    bloco = (esquema.get("escada_de_compra") or {}).get("regua_de_relevancia")
    if not bloco:
        return None, None, ("`escada_de_compra.regua_de_relevancia` nao existe no esquema: "
                            "sem ela o piso volta a ser contado sem ser lido.")
    if entidade == "PECA":
        return None, "peca: as familias desta ilha sao de VEICULO", None
    mapa = bloco["familia_por_tipo_comercial"]["valores"]
    tipo = registro.get("tipo_comercial")
    if tipo not in mapa:
        return None, None, ("`tipo_comercial` %r nao esta declarado em "
                            "regua_de_relevancia.familia_por_tipo_comercial" % tipo)
    id_consulta = mapa[tipo]
    if id_consulta is None:
        return None, "tipo_comercial %r sem consulta declarada" % tipo, None
    fam = familias.get(id_consulta)
    if not fam:
        return None, None, ("o esquema manda julgar %r pela consulta %r, que nao tem `familia`"
                            % (tipo, id_consulta))
    return fam, None, None


# ---------------------------------------------------------------------------
# A REGUA, sobre um banco qualquer — e e por isso que ela recebe os dicts em vez
# de os ler do disco: e a MESMA funcao que julga o banco de verdade e os mundos
# fabricados. Portao que se prova num caminho de codigo proprio nao se prova.
# ---------------------------------------------------------------------------
def julgar_banco(veiculos, pecas, esquema, consultas, regua):
    familias = familias_declaradas(consultas)
    falhas, nao_julgados, ok = [], [], []
    for banco, entidade in ((veiculos, "VEICULO"), (pecas, "PECA")):
        for r in banco.get("registros", []):
            if r.get("status") == "excluido_do_banco":
                continue
            af = r.get("afiliado") or {}
            if not af.get("url_busca"):
                continue                       # sem piso nao ha prateleira a julgar
            onde = r.get("id")
            fam, motivo, erro_de_esquema = familia_do(r, entidade, esquema, familias)
            if erro_de_esquema:
                falhas.append("%s: %s" % (onde, erro_de_esquema))
                continue

            titulos = af.get("titulos_do_piso")
            lidas = af.get("ofertas_na_medicao")
            aplicada = af.get("regua_de_relevancia_aplicada")

            if aplicada is None:
                falhas.append("%s: tem piso e nao diz se a regua de relevancia foi aplicada. "
                              "Ausente nao e medido-e-zero." % onde)
                continue
            if not aplicada:
                if not (af.get("motivo_sem_regua_de_relevancia") or "").strip():
                    falhas.append("%s: piso NAO julgado pela regua e sem motivo escrito. "
                                  "Aprovacao silenciosa e o que este portao existe para impedir."
                                  % onde)
                else:
                    nao_julgados.append("%s: %s" % (onde, af["motivo_sem_regua_de_relevancia"]))
                continue
            if fam is None:
                falhas.append("%s: diz que a regua foi aplicada (%r) e o esquema nao da familia "
                              "para este registro (%s)." % (onde, aplicada, motivo))
                continue
            if not isinstance(titulos, list) or not titulos:
                falhas.append("%s: tem piso com a regua aplicada e NAO tem `titulos_do_piso`. "
                              "Sem os titulos o veredito nao se reconfere sem chamar a loja." % onde)
                continue
            if isinstance(lidas, int) and len(titulos) != lidas:
                falhas.append("%s: `ofertas_na_medicao` = %d e `titulos_do_piso` tem %d titulo(s). "
                              "Contagem e amostra do mesmo fato comecam iguais e so uma sobe."
                              % (onde, lidas, len(titulos)))

            servem_agora, divergentes = 0, []
            for t in titulos:
                titulo = (t.get("titulo") or "")
                serve, recusado_por, _exig, _at = regua.julgar_declaracao(titulo, fam)
                if bool(serve):
                    servem_agora += 1
                if t.get("serve") is not None and bool(t["serve"]) != bool(serve):
                    divergentes.append((titulo[:60], t.get("serve"), bool(serve)))
                elif (t.get("serve") is False and t.get("recusado_por")
                      and t["recusado_por"] != recusado_por):
                    divergentes.append((titulo[:60], t.get("recusado_por"), recusado_por))
            for titulo, gravado, hoje_ in divergentes:
                falhas.append("%s: o veredito gravado de %r e %r e a regua de HOJE diz %r. "
                              "Procedencia que mente e pior que procedencia ausente."
                              % (onde, titulo, gravado, hoje_))

            gravado = af.get("ofertas_que_servem")
            if gravado != servem_agora:
                falhas.append("%s: `ofertas_que_servem` = %r e a regua reaplicada conta %d."
                              % (onde, gravado, servem_agora))
            if servem_agora < 1:
                causas = {}
                for t in titulos:
                    serve, recusado_por, _e, _a = regua.julgar_declaracao(t.get("titulo") or "", fam)
                    if not serve:
                        causas[recusado_por] = causas.get(recusado_por, 0) + 1
                falhas.append("%s: tem PISO e a prateleira dele nao tem UMA oferta que sirva — "
                              "%d titulo(s) lidos, 0 servem (%s). Chave: %r. Prateleira cheia da "
                              "coisa errada e o mesmo beco sem saida que a vazia (25.2)."
                              % (onde, len(titulos), causas, af.get("palavra_chave")))
            else:
                ok.append("%s: %d de %d servem (chave %r)"
                          % (onde, servem_agora, len(titulos), af.get("palavra_chave")))
    return falhas, nao_julgados, ok


# ---------------------------------------------------------------------------
# OS MUNDOS FABRICADOS — e os titulos sao REAIS, medidos as 19h3xZ de 08/12/2026
# ---------------------------------------------------------------------------
TITULOS_X13 = [
    "Capa Couro Cobrir Scooter Elétrica Citycoco X10 X11 X12 X13 Impermeável 100% Forrada Sob medida",
    "Capa Cobrir Anti Risco Impermeável Scooter Elétrica 1000 e 2000E 3000 W X11,X12, X13,X15",
    "Capa Cobrir Scooter Elétrica Harley X13 Em Couro Impermeáv Proteção Uv",
    "Par Manetes De Freio Oval Completa 10/12mm Scooter X11 E X13",
    "Par De Paralama Scooter Bicicleta Elétrica X7, X9, X11, X13",
    "Carregador Fonte 60v Para Scooter Elétrica X12 X13 X14 2000w",
    "Bagageiro Suporte Baú Bauleto Scooter Elétrica X11 X12 X13 X15 Reforçado Em Aço",
]
TITULOS_HONEYWHALE = [
    "M2 MAX-B HONEYWHALE 500W Patinete Eletrico Scooter, 32KM Autonomia, Velocidade Máxima de 32 KM/H",
    "HONEYWHALE M2 MAX Patinete Elétrico Adulto, 500W Scooter Eletrica, 32KM/H Velocidade, 22KM Autonomia",
    "Honeywhale M2 Max-b Patinete Elétrico Adulto, 500w Scooter Elétrica, 32 Km/h",
]
TITULOS_KENDA = [
    "Câmara Ar Bicicleta Elétrica 16 X 3.0 E-bike Kenda Bico Torto Curvo",
    "Câmara De Ar Kenda Aro 16 X 3.0 E-bike Bico Grosso 33mm",
]


def _registro(id_, tipo, chave, titulos, fam, servem=None, **extra):
    """Um registro so, com o piso montado. `fam` diz se a regua foi aplicada."""
    regua_mod = _regua()
    julgados = []
    for t in titulos:
        if fam is None:
            julgados.append({"titulo": t})
        else:
            serve, por, exig, _ = regua_mod.julgar_declaracao(t, fam)
            julgados.append({"titulo": t, "serve": bool(serve), "recusado_por": por,
                             "exigencia_que_faltou": exig})
    af = {
        "programa": "shopee", "degrau": 4, "url_busca": "https://s.shopee.com.br/XXXX",
        "palavra_chave": chave, "ofertas_na_medicao": len(titulos),
        "ofertas_pedidas_na_medicao": 10,
        "ofertas_que_servem": (sum(1 for j in julgados if j.get("serve")) if servem is None else servem),
        "titulos_do_piso": julgados,
        "regua_de_relevancia_aplicada": fam is not None,
        "motivo_sem_regua_de_relevancia": None if fam is not None else "peca: familia de VEICULO nao traduz",
        "medido_em": "2026-12-08",
    }
    af.update(extra.pop("afiliado", {}))
    r = {"id": id_, "tipo_comercial": tipo, "status": "publicavel", "afiliado": af}
    r.update(extra)
    return r


def autoteste():
    regua = _regua()
    esquema = _ler("esquema-banco")
    consultas = _ler("consultas-de-produto")
    familias = familias_declaradas(consultas)
    fam_scooter = familias["scooter-eletrica"]
    fam_patinete = familias["patinete-eletrico"]
    vazio = {"registros": []}
    provas, falhou = [], 0

    def mundo(nome, veiculos, pecas, espera_falha, trecho=None):
        nonlocal falhou
        f, nj, ok = julgar_banco(veiculos, pecas, esquema, consultas, regua)
        bateu = bool(f) == espera_falha
        if bateu and espera_falha and trecho:
            bateu = any(trecho in x for x in f)
        provas.append((nome, "COBRADO" if espera_falha else "passa", bateu,
                       (f[0][:150] if f else "(nenhuma falha)")))
        if not bateu:
            falhou += 1

    # 1. O MUNDO QUE ESTAVA NO AR. Tem de ser cobrado, e pela frase do beco.
    mundo("o X13 no ar as 19h2xZ de 08/12: 7 titulos, todos acessorio",
          {"registros": [_registro("x13-chopper-1000w", "scooter", "X13 scooter eletrica",
                                   TITULOS_X13, fam_scooter)]},
          vazio, True, "nao tem UMA oferta que sirva")
    # 2. O mundo que esta certo: o Honeywhale, com patinetes de adulto na prateleira.
    mundo("o Honeywhale M2 MAX: 3 titulos, com `Adulto` em dois",
          {"registros": [_registro("honeywhale-m2-max", "patinete",
                                   "Honeywhale M2 MAX patinete eletrico",
                                   TITULOS_HONEYWHALE, fam_patinete)]},
          vazio, False)
    # 3. PISO SEM OS TITULOS: ausente nao e medido-e-zero.
    r = _registro("sem-titulos", "patinete", "x", TITULOS_HONEYWHALE, fam_patinete)
    r["afiliado"]["titulos_do_piso"] = None
    mundo("piso com a regua aplicada e SEM `titulos_do_piso`",
          {"registros": [r]}, vazio, True, "NAO tem `titulos_do_piso`")
    # 4. PROCEDENCIA QUE MENTE: o veredito gravado diz que serve e a regua recusa.
    r = _registro("veredito-mentiroso", "scooter", "x", TITULOS_X13, fam_scooter)
    r["afiliado"]["titulos_do_piso"][0]["serve"] = True
    r["afiliado"]["ofertas_que_servem"] = 1
    mundo("veredito gravado dizendo que uma capa de couro SERVE",
          {"registros": [r]}, vazio, True, "Procedencia que mente")
    # 5. A CONTA QUE NAO REFAZ.
    r = _registro("conta-que-nao-refaz", "patinete", "x", TITULOS_HONEYWHALE, fam_patinete, servem=9)
    mundo("`ofertas_que_servem` = 9 com 3 titulos no banco",
          {"registros": [r]}, vazio, True, "a regua reaplicada conta")
    # 6. A PECA: regua nao aplicada COM motivo passa, e sai como NAO JULGADA.
    pecas_ok = {"registros": [_registro("camara-kenda-16x3-0", None, "Kenda camara de ar 16 x 3.0",
                                        TITULOS_KENDA, None)]}
    mundo("a camara Kenda: regua nao aplicada, com o motivo escrito",
          vazio, pecas_ok, False)
    f, nj, _ok = julgar_banco(vazio, pecas_ok, esquema, consultas, regua)
    provas.append(("e a peca sai LISTADA como nao julgada, nunca aprovada em silencio",
                   "passa", len(nj) == 1, (nj[0][:120] if nj else "(nao listada)")))
    if len(nj) != 1:
        falhou += 1
    # 7. A PECA SEM MOTIVO: silencio e cobrado.
    r = _registro("camara-sem-motivo", None, "x", TITULOS_KENDA, None)
    r["afiliado"]["motivo_sem_regua_de_relevancia"] = None
    mundo("regua nao aplicada e SEM motivo escrito",
          vazio, {"registros": [r]}, True, "sem motivo escrito")
    # 8. O CAMPO QUE NEM DECLARA: `regua_de_relevancia_aplicada` ausente.
    r = _registro("nao-declara", "patinete", "x", TITULOS_HONEYWHALE, fam_patinete)
    del r["afiliado"]["regua_de_relevancia_aplicada"]
    mundo("piso que nao diz se a regua foi aplicada",
          {"registros": [r]}, vazio, True, "nao diz se a regua")
    # 9. REGISTRO SEM PISO NAO E JULGADO — e nao vira falha por omissao.
    mundo("registro sem `url_busca`: nao ha prateleira a julgar",
          {"registros": [{"id": "sem-piso", "tipo_comercial": "scooter", "status": "rascunho",
                          "afiliado": {"url_busca": None}}]}, vazio, False)
    # 10. TIPO NOVO SEM LINHA NO ESQUEMA PARA A REGUA.
    mundo("`tipo_comercial` que o esquema nao declara para a regua",
          {"registros": [_registro("tipo-novo", "monociclo", "x", TITULOS_HONEYWHALE, fam_patinete)]},
          vazio, True, "nao esta declarado")

    print("AUTOTESTE — O PISO LEVA A UMA PRATELEIRA DO PRODUTO? (sem rede)")
    print("")
    for nome, esperado, bateu, detalhe in provas:
        print("%-4s %-9s %s" % ("ok" if bateu else "FALHA", esperado, nome))
        print("        %s" % detalhe)
    print("")
    print("%d mundo(s), %d divergente(s)." % (len(provas), falhou))
    print("APROVADO" if not falhou else "REPROVADO")
    return 1 if falhou else 0


def main():
    p = argparse.ArgumentParser(add_help=True)
    p.add_argument("--autoteste", action="store_true")
    a = p.parse_args()
    if a.autoteste:
        return autoteste()

    regua = _regua()
    falhas, nao_julgados, ok = julgar_banco(
        _ler("veiculos"), _ler("pecas"), _ler("esquema-banco"), _ler("consultas-de-produto"), regua)
    print("O PISO DA 25.2 LEVA A UMA PRATELEIRA DO PRODUTO? — RODAMETRIA (sem rede)")
    print("")
    for linha in ok:
        print("ok    %s" % linha)
    for linha in nao_julgados:
        print("NAO JULGADO  %s" % linha)
    for f in falhas:
        print("FALHA %s" % f)
    print("")
    print("%d piso(s) com a regua aplicada e com oferta que serve, %d nao julgado(s), %d falha(s)."
          % (len(ok), len(nao_julgados), len(falhas)))
    print("APROVADO" if not falhas else "REPROVADO")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
