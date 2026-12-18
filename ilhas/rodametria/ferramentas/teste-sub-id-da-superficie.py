#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
O PORTAO DO `sub_id_2` DA SUPERFICIE — RODAMETRIA (18/12/2026, sem rede).

O QUE ELE VIGIA, E A MEDICAO QUE O PAGOU.
-----------------------------------------
A secao 7 manda o `Sub_id 2` nomear a ferramenta de origem. Medido em 18/12/2026
as 13h3xZ, resolvendo os encurtamentos que esta ilha SERVE e lendo o
`utm_content` do 301 — que e onde os cinco sub-ids viajam, separados por hifen:

    piso do patinete (home/F1, F3 e pagina de produto) -> rodametria----
    `url_busca` da ficha do honeywhale (F2)            -> rodametria----
    cartao de anuncio da pagina de produto             -> rodametria-patineteeletrico---

Duas coisas erradas ao mesmo tempo, e a segunda e a que um rotulo nao conserta:
a casa da ferramenta estava VAZIA, e `s.shopee.com.br/5VWwu572a8` era **o mesmo
link** em TRES telas. Preencher a casa com um valor so deixaria as tres
indistinguiveis. Por isso a saida e um link POR SUPERFICIE, e por isso este
portao compara os destinos ENTRE SI em vez de so olhar o campo.

AS QUATRO PERGUNTAS QUE ELE FAZ, e nenhuma delas e sobre o campo isolado:

  1. As TRES escritas da mesma decisao concordam? `link_da_superficie()` de
     `regras/superficies.py`, `_link_da_minha_superficie()` de `regras/f1.py` e a
     de `regras/f3.py` sao a mesma regra escrita tres vezes de proposito (secao
     8). Este portao alimenta as tres com o MESMO piso fabricado e REPROVA na
     divergencia — copiar uma da outra e o que ele existe para pegar.
  2. O mapa de prateleiras de `superficies.py` bate com o de quem toma a decisao
     (`PRATELEIRA_DA_CATEGORIA` da F1 e `PRATELEIRA` da F3)?
  3. Nos bancos DE VERDADE: todo link que uma ferramenta serve carrega o sub-id
     DELA, e nenhum encurtamento aparece com dois sub-ids diferentes?
  4. O portao MORDE? Tres mutacoes fabricam o mundo de ontem — piso sem
     `por_superficie`, link de ferramenta igual ao base, e sub-id de outra
     superficie — e exigem recusa nas tres.

    python3 ferramentas/teste-sub-id-da-superficie.py
"""

import importlib.util
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
ENCURTADO = "https://s.shopee.com.br/"

falhas = []
afirmacoes = 0


def afirma(cond, texto, detalhe=""):
    global afirmacoes
    afirmacoes += 1
    if cond:
        print("  ok    %s" % texto)
    else:
        print("  FALHA %s%s" % (texto, ("\n          %s" % detalhe) if detalhe else ""))
        falhas.append(texto)


def nota(texto):
    print("  .     %s" % texto)


def _carregar(nome, caminho):
    spec = importlib.util.spec_from_file_location(nome, str(caminho))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def banco(nome):
    return json.loads((RAIZ / "dados" / ("%s.json" % nome)).read_text(encoding="utf-8"))


def encurtamentos(valor):
    """Todo encurtamento que aparece em qualquer canto de uma estrutura."""
    return set(re.findall(r"https://s\.shopee\.com\.br/[A-Za-z0-9]+",
                          json.dumps(valor, ensure_ascii=False)))


print("PORTAO DO `sub_id_2` DA SUPERFICIE — RODAMETRIA (sem rede)")

sup = _carregar("superficies", RAIZ / "regras" / "superficies.py")
f1ref = _carregar("f1ref", RAIZ / "regras" / "f1.py")
f3ref = _carregar("f3ref", RAIZ / "regras" / "f3.py")
porconsulta = _carregar("porconsulta", AQUI / "coletar-por-consulta.py")

# ---------------------------------------------------------------------------
print("\n1. A GRAFIA DO SUB-ID E UMA SO NA ILHA")
# Duas grafias do mesmo sub-id sao duas atribuicoes para a mesma venda. A outra
# escrita desta regra e `sub_id_2_de()` de `coletar-por-consulta.py`, que ja a
# aplica aos cartoes desde que a vitrine nasceu.
ENTRADAS = ("patinete-eletrico", "moto-eletrica", "F1", "f1", "bicicleta eletrica",
            "a" * 40, "", "veiculos/patinete-eletrico")
divergem = [e for e in ENTRADAS if sup.sub_id_2_de(e) != porconsulta.sub_id_2_de(e)]
afirma(not divergem,
       "`superficies.sub_id_2_de` e `coletar-por-consulta.sub_id_2_de` concordam nas %d "
       "entradas" % len(ENTRADAS),
       "divergem em: %r" % (divergem,))
afirma(sup.sub_id_2_de("F1/x_2") == "f1x2",
       "a grafia derruba maiuscula, barra e sublinhado — a Shopee os recusa")
afirma(len(sup.sub_id_2_de("a" * 40)) <= 24,
       "e corta em 24, abaixo do teto de 30 da etiqueta do Mercado Livre (secao 7)")

# ---------------------------------------------------------------------------
print("\n2. O MAPA DE PRATELEIRAS BATE COM QUEM TOMA A DECISAO")
afirma(set(sup.PRATELEIRA_DA_FERRAMENTA["f1"]) == set(f1ref.PRATELEIRA_DA_CATEGORIA.values()),
       "as prateleiras da f1 em `superficies.py` sao as de `PRATELEIRA_DA_CATEGORIA` da F1",
       "%r / %r" % (sorted(sup.PRATELEIRA_DA_FERRAMENTA["f1"]),
                    sorted(set(f1ref.PRATELEIRA_DA_CATEGORIA.values()))))
afirma(sup.PRATELEIRA_DA_FERRAMENTA["f3"] == (f3ref.PRATELEIRA,),
       "a prateleira da f3 em `superficies.py` e a `PRATELEIRA` da F3",
       "%r / %r" % (sup.PRATELEIRA_DA_FERRAMENTA["f3"], f3ref.PRATELEIRA))
afirma(f1ref.SUPERFICIE == "f1" and f3ref.SUPERFICIE == "f3"
       and set(sup.FERRAMENTAS) == {"f1", "f2", "f3"},
       "as tres ferramentas declaram o proprio codigo, e a lista de `superficies.py` as cobre",
       "%r / %r / %r" % (f1ref.SUPERFICIE, f3ref.SUPERFICIE, sup.FERRAMENTAS))
afirma(sup.ferramentas_da_prateleira(f3ref.PRATELEIRA) == ("f1", "f3"),
       "a prateleira do patinete e servida por DUAS ferramentas — e e ela a colisao medida",
       "%r" % (sup.ferramentas_da_prateleira(f3ref.PRATELEIRA),))

# ---------------------------------------------------------------------------
print("\n3. AS TRES ESCRITAS DA MESMA DECISAO CONCORDAM (secao 8)")
BASE = ENCURTADO + "BASE00"


def piso_fabricado(mapa):
    return {"chave": "patinete eletrico adulto", "url_busca": BASE,
            "sub_id_1": "rodametria", "sub_id_2": "patineteeletrico",
            "por_superficie": mapa}


MUNDOS = (
    ("o mundo de HOJE: cada ferramenta com o seu",
     piso_fabricado({"f1": {"url_busca": ENCURTADO + "UM", "sub_id_2": "f1"},
                     "f3": {"url_busca": ENCURTADO + "TRES", "sub_id_2": "f3"}}), True),
    ("o mundo de ONTEM: piso sem `por_superficie`",
     {"chave": "x", "url_busca": BASE, "sub_id_1": "rodametria"}, False),
    ("o mapa existe e a ferramenta nao esta nele",
     piso_fabricado({"f2": {"url_busca": ENCURTADO + "DOIS", "sub_id_2": "f2"}}), False),
    ("a ferramenta esta no mapa e sem `url_busca`",
     piso_fabricado({"f1": {"url_busca": None, "sub_id_2": "f1",
                            "motivo_sem_url_busca": "a API recusou"},
                     "f3": {"url_busca": None, "sub_id_2": "f3"}}), False),
    ("o link da ferramenta nao e encurtado da Shopee",
     piso_fabricado({"f1": {"url_busca": "https://shopee.com.br/search?k=x", "sub_id_2": "f1"},
                     "f3": {"url_busca": "https://shopee.com.br/search?k=x", "sub_id_2": "f3"}}),
     False),
    ("o link da ferramenta carrega o sub-id de OUTRA superficie",
     piso_fabricado({"f1": {"url_busca": ENCURTADO + "UM", "sub_id_2": "patineteeletrico"},
                     "f3": {"url_busca": ENCURTADO + "TRES", "sub_id_2": "f1"}}), False),
    ("o piso e um dicionario vazio",
     {}, False),
)

for titulo, piso, deve_servir in MUNDOS:
    vereditos = {
        "superficies(f1)": sup.link_da_superficie(piso, "f1"),
        "f1": f1ref._link_da_minha_superficie(piso),
    }
    # A F3 e perguntada com a MESMA estrutura, pela chave dela.
    v3 = {"superficies(f3)": sup.link_da_superficie(piso, "f3"),
          "f3": f3ref._link_da_minha_superficie(piso)}
    for par, alvo in (("f1", vereditos), ("f3", v3)):
        serviram = {k: bool(v["url_busca"]) for k, v in alvo.items()}
        urls = {k: v["url_busca"] for k, v in alvo.items()}
        causas = {k: bool(v["por_que_nao"]) for k, v in alvo.items()}
        afirma(len(set(serviram.values())) == 1 and len(set(urls.values())) == 1
               and len(set(causas.values())) == 1,
               "%s / %s: as duas escritas dao o MESMO veredito" % (titulo, par),
               "%r" % (alvo,))
        afirma(all(s is deve_servir for s in serviram.values()),
               "%s / %s: %s" % (titulo, par,
                                "serve o link" if deve_servir else "RECUSA e diz a causa"),
               "%r" % (urls,))
        if not deve_servir:
            afirma(all(causas.values()),
                   "%s / %s: a recusa vem COM causa escrita, nunca `None` calado"
                   % (titulo, par))

# ---------------------------------------------------------------------------
print("\n4. OS BANCOS DE VERDADE")
anuncios = banco("anuncios-por-consulta")
f1resp = banco("f1-respostas")
f2resp = banco("f2-respostas")
f3resp = banco("f3-respostas")

# 4-a. O SUB-ID DECLARADO AO LADO DE CADA LINK QUE UMA FERRAMENTA SERVE.
pc = (f1resp.get("compra") or {}).get("piso_por_categoria") or {}
com_piso = {k: v for k, v in pc.items() if v.get("tem_piso")}
afirma(com_piso and all(v.get("sub_id_2") == "f1" and v.get("superficie") == "f1"
                        for v in com_piso.values()),
       "as %d categoria(s) com piso da F1 declaram `sub_id_2` f1" % len(com_piso),
       "%r" % ({k: v.get("sub_id_2") for k, v in com_piso.items()},))
p3 = (f3resp.get("compra") or {}).get("piso_da_busca") or {}
afirma(p3.get("tem_piso") and p3.get("sub_id_2") == "f3" and p3.get("superficie") == "f3",
       "o piso da F3 declara `sub_id_2` f3",
       "%r" % ({k: p3.get(k) for k in ("tem_piso", "sub_id_2", "superficie")},))

# 4-b. A COLISAO QUE PAGOU ESTE PORTAO NAO PODE VOLTAR: o link de uma ferramenta
# nunca e o link base da prateleira dela, nem o da ferramenta irma.
por_slug = {c.get("slug"): c for c in anuncios["consultas"]}
colisoes = []
for slug, c in por_slug.items():
    piso = c.get("piso_da_busca") or {}
    if not piso.get("url_busca"):
        continue
    vistos = {"(pagina de produto)": piso["url_busca"]}
    for f, linha in sorted((piso.get(sup.CAMPO) or {}).items()):
        u = linha.get("url_busca")
        if not u:
            continue
        for quem, outro in vistos.items():
            if u == outro:
                colisoes.append("%s: %s e %s servem %s" % (slug, f, quem, u))
        vistos[f] = u
afirma(not colisoes,
       "nenhuma prateleira serve o MESMO encurtamento em duas superficies",
       "\n          ".join(colisoes))

# 4-c. E NENHUM ENCURTAMENTO DA ILHA E DECLARADO COM DOIS SUB-IDS DIFERENTES.
sub_do_link = {}
conflitos = []


def anotar(url, sub2, onde):
    if not url or not str(url).startswith(ENCURTADO):
        return
    antes = sub_do_link.get(url)
    if antes and antes[0] != sub2:
        conflitos.append("%s: %s em %s e %s em %s" % (url, antes[0], antes[1], sub2, onde))
    sub_do_link.setdefault(url, (sub2, onde))


for slug, c in por_slug.items():
    piso = c.get("piso_da_busca") or {}
    anotar(piso.get("url_busca"), piso.get("sub_id_2"), "%s / piso" % slug)
    for f, linha in (piso.get(sup.CAMPO) or {}).items():
        anotar(linha.get("url_busca"), linha.get("sub_id_2"), "%s / %s" % (slug, f))
    for a in c.get("anuncios", []):
        anotar(a.get("url_afiliado"), a.get("sub_id_2"), "%s / anuncio %s" % (slug, a.get("item_id")))
for nome in ("veiculos", "pecas"):
    for r in banco(nome)["registros"]:
        af = r.get("afiliado") or {}
        for campo in ("url", "url_busca"):
            anotar(af.get(campo), af.get("sub_id_2"), "%s / %s / %s" % (nome, r["id"], campo))
afirma(not conflitos,
       "nenhum dos %d encurtamentos do repositorio e declarado com dois sub-ids"
       % len(sub_do_link),
       "\n          ".join(conflitos))
vazios = sorted(u for u, (s, _o) in sub_do_link.items() if not s)
afirma(not vazios,
       "nenhum encurtamento do repositorio esta sem `sub_id_2` — era este o defeito de 18/12",
       "%d sem sub-id: %s" % (len(vazios), ", ".join(vazios[:6])))

# 4-d. O QUE CADA FERRAMENTA SERVE NO DADO PUBLICADO carrega o sub-id dela.
# Esta e a volta inteira: o portao nao pergunta ao campo, ele varre o BANCO DE
# RESPOSTAS e cobra cada encurtamento que a tela daquela ferramenta pode imprimir.
for nome, resp, codigo in (("F1", f1resp, "f1"), ("F2", f2resp, "f2"), ("F3", f3resp, "f3")):
    servidos = encurtamentos(resp)
    erradas = sorted(u for u in servidos
                     if (sub_do_link.get(u) or ("?", "?"))[0] != codigo)
    afirma(servidos and not erradas,
           "os %d encurtamento(s) do banco de respostas da %s carregam `sub_id_2` %s"
           % (len(servidos), nome, codigo),
           "fora do codigo: %s" % ", ".join("%s (%s)" % (u, (sub_do_link.get(u) or ("ausente",))[0])
                                            for u in erradas))

nota("sub-ids em uso no repositorio: %s"
     % ", ".join(sorted({s for s, _o in sub_do_link.values() if s})))

print("")
print("%d afirmacao(oes), %d falha(s)." % (afirmacoes, len(falhas)))
print("APROVADO" if not falhas else "REPROVADO")
sys.exit(1 if falhas else 0)
