#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
REGERA O LINK DE COMPRA QUE ESTA SEM O `sub_id_2` DA SUPERFICIE — e so ele.

POR QUE ESTA FERRAMENTA EXISTE, E POR QUE ELA NAO E O COLETOR.
--------------------------------------------------------------
A secao 7 manda o `Sub_id 2` nomear a ferramenta de origem. Medido em
18/12/2026, resolvendo os encurtamentos que esta ilha serve e lendo o
`utm_content` do 301, os links de ficha e de piso dos registros do banco voltavam
`rodametria----` — a casa da ferramenta VAZIA. Os coletores foram consertados no
mesmo commit e passam a nascer com ela preenchida; **o que eles nao fazem e
voltar atras**:

  - `coletar-oferta.py` so reescreve `afiliado.url` quando REFAZ o casamento de
    oferta, e refazer o casamento mexe em preco, foto, vendas e nota — uma serie
    inteira movida para consertar um sub-id;
  - `coletar-piso-de-compra.py` reescreve `afiliado.url_busca`, e para isso
    remede a chave na loja.

Nenhum dos dois e errado; os dois sao CAROS para a pergunta de hoje, que e de uma
palavra. Esta regua faz uma coisa so: pega a URL de destino **que ja esta no
banco** (`url_produto` e `url_busca_produto`, colhidas e datadas por quem as
colheu) e pede o encurtamento de novo com os dois sub-ids. Ela nao abre a loja,
nao julga titulo, nao toca preco, nao toca foto e nao muda degrau.

E ELA E DE UMA VEZ SO, POR DESENHO: depois de corrigidos, os registros param de
casar com o criterio e a ferramenta vira no-op. Ela fica na pasta porque o
`--conferir` dela e o portao que cobra o sub-id da superficie em todo registro do
banco — e portao que mora no caminho do trabalho roda.

    python3 ferramentas/aplicar-sub-id-de-superficie.py            # mede, nao grava
    python3 ferramentas/aplicar-sub-id-de-superficie.py --gravar   # mede e grava
    python3 ferramentas/aplicar-sub-id-de-superficie.py --conferir # sem rede; portao
"""

import argparse
import importlib.util
import json
import sys
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
BANCOS = ("veiculos", "pecas")
ENCURTADO = "https://s.shopee.com.br/"


def _ferramenta(nome):
    caminho = AQUI / ("%s.py" % nome)
    spec = importlib.util.spec_from_file_location(nome.replace("-", "_"), str(caminho))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# O DONO DA SUPERFICIE E O DONO DO PISO DE COMPRA, e ela e lida de la e nunca
# digitada aqui: duas grafias do mesmo sub-id sao duas atribuicoes para a mesma
# venda. Mesmo motivo pelo qual `conferir-produto-no-ar.py` le o `sub_id_1` do
# dono do campo em vez de o escrever.
PISO = _ferramenta("coletar-piso-de-compra")
SUPERFICIE = PISO.SUPERFICIE

# OS DOIS PARES (destino no banco -> link servido). O destino NUNCA e montado
# aqui: ele foi colhido e datado por quem o colheu, e esta regua so o reencurta.
PARES = (
    ("url_produto", "url"),
    ("url_busca_produto", "url_busca"),
)


def ler():
    return {n: json.loads((RAIZ / "dados" / ("%s.json" % n)).read_text(encoding="utf-8"))
            for n in BANCOS}


def a_corrigir(dados):
    """Os registros cujo link servido nao carrega o sub-id da superficie.

    O CRITERIO E O CAMPO `sub_id_2`, nao a leitura do link: resolver o
    encurtamento para saber o sub-id seria uma chamada de rede por link e a
    resposta ja esta declarada no banco. Quem desconfia do campo abre o 301 —
    foi o que a medicao de 18/12 fez, nos dois sentidos."""
    saida = []
    for nome in BANCOS:
        for r in dados[nome]["registros"]:
            if r.get("status") == "excluido_do_banco":
                continue
            af = r.get("afiliado") or {}
            servidos = [(d, s) for d, s in PARES
                        if str(af.get(s) or "").startswith(ENCURTADO)]
            if not servidos:
                continue
            if af.get("sub_id_2") == SUPERFICIE:
                continue
            saida.append({"banco": nome, "id": r["id"], "registro": r,
                          "campos": servidos,
                          "sub_id_2_de_hoje": af.get("sub_id_2")})
    return saida


def trabalhar(dados, gravar):
    hoje = date.today().isoformat()
    relatorio = []
    for alvo in a_corrigir(dados):
        af = alvo["registro"]["afiliado"]
        trocados, erros = [], []
        for destino, servido in alvo["campos"]:
            crua = str(af.get(destino) or "").strip()
            if not crua:
                erros.append("%s: serve `%s` e nao guarda `%s` — sem o destino nao ha o que "
                             "reencurtar, e montar a URL aqui seria inventa-la" % (servido, servido, destino))
                continue
            novo, erro = PISO.encurtar(crua, SUPERFICIE)
            if erro or not novo:
                erros.append("%s: %s" % (servido, erro or "sem link"))
                continue
            if novo == af.get(servido):
                erros.append("%s: a API devolveu o MESMO encurtamento com outro sub-id, o que "
                             "nao acontece — isto e copia, nao geracao (25.8)" % servido)
                continue
            trocados.append((servido, af.get(servido), novo))
        relatorio.append({"banco": alvo["banco"], "id": alvo["id"],
                          "trocados": trocados, "erros": erros})
        if gravar and trocados and not erros:
            for servido, _velho, novo in trocados:
                af[servido] = novo
            af["sub_id_1"] = PISO.SUB_ID_1
            af["sub_id_2"] = SUPERFICIE
            af["encurtamento_tentado_em"] = hoje
            af["sub_id_2_corrigido_em"] = hoje
            af["por_que_o_sub_id_2_mudou"] = (
                "ATE %s ESTES LINKS SAIAM SEM O SEGUNDO SUB-ID, e isso foi medido no ar e nao "
                "deduzido: o `utm_content` do 301 deles voltava `rodametria----`, com a casa da "
                "ferramenta vazia, enquanto os cartoes da pagina de produto voltavam "
                "`rodametria-patineteeletrico---`. A secao 7 manda o `Sub_id 2` nomear a "
                "ferramenta de origem, e a destes dois campos e a %r — medida abrindo as 12 "
                "paginas desta ilha, nao suposta. O destino nao mudou: so o encurtamento foi "
                "pedido de novo, com os dois sub-ids." % (hoje, SUPERFICIE))
    return relatorio


def conferir(dados):
    """O portao, SEM REDE: todo registro que SERVE link de compra declara o
    `sub_id_2` da superficie. E ele cobra o banco inteiro, nao so o que esta
    ferramenta corrigiu — o defeito que ela fechou nasceu de uma linha que
    escrevia `None` e de nenhum portao que a lesse."""
    falhas = []
    servindo = 0
    for nome in BANCOS:
        for r in dados[nome]["registros"]:
            if r.get("status") == "excluido_do_banco":
                continue
            af = r.get("afiliado") or {}
            onde = "%s / %s" % (nome, r["id"])
            servidos = [s for _d, s in PARES if str(af.get(s) or "").startswith(ENCURTADO)]
            if not servidos:
                # SEM LINK SERVIDO NAO HA ATRIBUICAO A COBRAR — e sub-id gravado
                # sem link e sobra de passada velha, que esta regua tambem acusa.
                if af.get("sub_id_2"):
                    falhas.append("%s: declara `sub_id_2` %r e nao serve link encurtado nenhum. "
                                  "Sobra de passada velha lida como atribuicao e pior que lacuna."
                                  % (onde, af.get("sub_id_2")))
                continue
            servindo += 1
            if af.get("sub_id_2") != SUPERFICIE:
                falhas.append("%s: serve %s e declara `sub_id_2` %r, e a superficie destes links "
                              "e %r (secao 7)." % (onde, ", ".join("`%s`" % s for s in servidos),
                                                   af.get("sub_id_2"), SUPERFICIE))
            if af.get("sub_id_1") != PISO.SUB_ID_1:
                falhas.append("%s: serve link de compra e `sub_id_1` = %r, e nesta ilha ele e "
                              "sempre %r (25.8)." % (onde, af.get("sub_id_1"), PISO.SUB_ID_1))
            for destino, servido in PARES:
                if str(af.get(servido) or "").startswith(ENCURTADO) and not af.get(destino):
                    falhas.append("%s: serve `%s` e nao guarda `%s`. Link encurtado sem o destino "
                                  "nao e reencurtavel e nao e testavel (25.4-b)."
                                  % (onde, servido, destino))
    pendentes = a_corrigir(dados)
    if pendentes:
        falhas.append("%d registro(s) ainda esperam o reencurtamento desta ferramenta: %s. Ela "
                      "precisa de rede — rode `--gravar`."
                      % (len(pendentes), ", ".join(p["id"] for p in pendentes)))
    if not servindo:
        falhas.append("nenhum registro do banco serve link encurtado — este portao ficou cego")
    return falhas, servindo


def main():
    p = argparse.ArgumentParser(add_help=True)
    p.add_argument("--gravar", action="store_true")
    p.add_argument("--conferir", action="store_true")
    a = p.parse_args()
    dados = ler()

    if a.conferir:
        falhas, servindo = conferir(dados)
        print("CONFERENCIA DO SUB-ID DA SUPERFICIE — RODAMETRIA (sem rede)")
        for f in falhas:
            print("FALHA %s" % f)
        print("")
        print("%d registro(s) servindo link de compra, %d falha(s)." % (servindo, len(falhas)))
        print("APROVADO" if not falhas else "REPROVADO")
        return 1 if falhas else 0

    rel = trabalhar(dados, a.gravar)
    for l in rel:
        for campo, velho, novo in l["trocados"]:
            print("TROCA %-30s %-10s %s -> %s" % (l["id"], campo, velho, novo))
        for e in l["erros"]:
            print("ERRO  %-30s %s" % (l["id"], e))
    print("")
    print("%d registro(s) alcancado(s), %d link(s) reencurtado(s)."
          % (len(rel), sum(len(l["trocados"]) for l in rel)))
    if a.gravar:
        for nome in BANCOS:
            (RAIZ / "dados" / ("%s.json" % nome)).write_text(
                json.dumps(dados[nome], ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("GRAVADO em dados/veiculos.json e dados/pecas.json.")
    else:
        print("(nada gravado — use --gravar)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
