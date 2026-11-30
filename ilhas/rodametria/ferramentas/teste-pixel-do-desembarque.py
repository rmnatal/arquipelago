#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""COBRA a medicao de pixel da 32.5 quando a casca ou a F1 andaram e o pixel nao foi remedido.

    python3 ferramentas/teste-pixel-do-desembarque.py     # SEM REDE, roda em toda bancada

POR QUE ELE EXISTE, e a frase e do despacho que o pediu
-------------------------------------------------------
Item 1 do despacho da Sentinela de 30/11/2026, ALTA: *"o portao de pixel existe,
esta certo, e so roda quando a ronda o roda — desembarque nao o chama"*. E o custo
disso estava medido no mesmo item: a revisao 145 foi medida em 1.366 px as 16h16Z
de 25/11, a revisao 147 desembarcou as 19h39Z do MESMO dia, e **nenhuma medicao de
pixel aconteceu entre aquele desembarque e a ronda de cinco dias depois**.

O item pedia que a bancada passasse a rodar o portao de pixel no fecho de todo
desembarque que toque a casca ou a F1. **Ele nao pode rodar aqui:** portao de pixel
precisa de navegador e de rede, e a bancada que roda em TODA passada e a sem rede
(`conferir-*` e `medir-*` so entram com `--no-ar`). Mover o portao para a bancada
sem rede seria transformar uma regua certa num arquivo que nunca roda — a licao da
Robometria que a propria bancada desta ilha cita no cabecalho.

Entao o que roda aqui nao e a medicao: e a COBRANCA dela. O portao de pixel grava
`dados/ultimo-pixel.json` com o sha256 da casca e da F1 que ele mediu; este portao
compara com os do `manifest.json` de agora e REPROVA quando o codigo andou e o
pixel ficou atras. Cobranca sem rede custa um `open()` e aparece em toda bancada.

AS TRES COISAS QUE ELE COBRA, e cada uma com conserto diferente (20.5)
---------------------------------------------------------------------
1. **Rastro nao existe** — o portao de pixel nunca rodou nesta copia. Conserto:
   `node ferramentas/conferir-32-5-no-navegador.mjs`.
2. **O codigo andou** — sha256 da casca ou da F1 no manifest diferente do gravado.
   Conserto: o mesmo comando, depois do desembarque entrar no ar.
3. **O rastro e de FONTE RESERVA** — o pixel foi medido numa nuvem que nao carrega
   `fonts.gstatic.com`, e esse numero nao e o do visitante. Medido na home em
   30/11/2026: **1.366 px** com as fontes do DESIGN e **1.457 px** sem elas, na
   MESMA revisao 147 — **91 px** contra um teto de 1.400. Foi essa diferenca que
   abriu o item 1 ALTA como se fosse regressao da revisao 147. Conserto: remedir
   onde as fontes respondam, ou pedir `fonts.gstatic.com` na lista de dominios
   permitidos da conta.

O QUE ELE NAO FAZ: ele nao julga pixel. Quem julga e o portao de pixel, e este
arquivo nunca repete o teto nem o numero — ele le o veredito gravado. Duas reguas
para a mesma grandeza e a segunda declaracao que sobe sozinha de um lado so (20.7).
"""
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
RASTRO = RAIZ / "dados" / "ultimo-pixel.json"
MANIFEST = RAIZ / "manifest.json"

# A casca renderiza TODA pagina desta ilha e a F1 ocupa a primeira tela da home:
# as duas mudam pixel em pagina que nao e a delas, e e por isso que o despacho
# nomeou estas duas.
#
# `rodametria-produto` ENTROU AQUI EM 30/11/2026 e o despacho NAO o pedia — ele
# dizia "a casca ou a F1". A razao de acrescentar e medida e cabe numa linha: a
# grandeza que a 32.5 mede nas paginas de familia e o TOPO DO PRIMEIRO LINK DE
# COMPRA, e quem desenha o bloco de compra dessas paginas e o snippet de produto.
# Cobrar casca e F1 e deixar de fora justamente o codigo que desenha o elemento
# medido seria uma regua que olha para o lado do pixel que nao se move.
COBRADOS = {
    "rodametria-casca": "casca",
    "rodametria-f1": "f1",
    "rodametria-produto": "produto",
}


def main():
    afirmacoes = 0
    falhas = []
    print("PORTAO DA COBRANCA DE PIXEL DO DESEMBARQUE — RODAMETRIA (sem rede)")

    if not MANIFEST.exists():
        print("REPROVADO: manifest.json nao existe.")
        return 1
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    por_id = {s.get("id"): s for s in manifest.get("snippets", [])}

    afirmacoes += 1
    faltando = [i for i in COBRADOS if i not in por_id]
    if faltando:
        falhas.append("o manifest nao declara o(s) snippet(s) %s — a cobranca nao tem "
                      "contra o que comparar" % ", ".join(sorted(faltando)))
        print("  . snippets cobrados: FALTANDO %s" % ", ".join(sorted(faltando)))
    else:
        print("  . snippets cobrados: %s" % ", ".join(
            "%s %s" % (COBRADOS[i], por_id[i].get("versao")) for i in sorted(COBRADOS)))

    afirmacoes += 1
    if not RASTRO.exists():
        falhas.append("dados/ultimo-pixel.json NAO EXISTE: o portao de pixel nunca rodou "
                      "nesta copia. Rode `node ferramentas/conferir-32-5-no-navegador.mjs`")
        print("  . rastro de pixel: NAO EXISTE")
        print()
        print("%d afirmacao(oes), %d falha(s)." % (afirmacoes, len(falhas)))
        for f in falhas:
            print("FALHA: %s" % f)
        print("REPROVADO")
        return 1

    rastro = json.loads(RASTRO.read_text(encoding="utf-8"))
    print("  . rastro de pixel: revisao %s, %s, medido em %s" % (
        rastro.get("revisao_do_manifest"), rastro.get("veredito"), rastro.get("medido_em")))
    print("  . condicao de fonte do rastro: %s" % rastro.get("condicao_de_fonte"))

    # 1. o codigo andou desde a medicao?
    medido = rastro.get("codigo_medido") or {}
    for ident, apelido in sorted(COBRADOS.items()):
        if ident not in por_id:
            continue
        afirmacoes += 1
        agora = por_id[ident].get("sha256")
        antes = (medido.get(apelido) or {}).get("sha256")
        if antes is None:
            falhas.append("o rastro nao guardou o sha256 da %s — rastro de portao antigo, "
                          "rode o portao de pixel de novo" % apelido)
        elif agora != antes:
            falhas.append(
                "a %s MUDOU desde a ultima medicao de pixel (manifest %s..., rastro %s...): "
                "a 32.5 nao foi remedida neste desembarque. Rode "
                "`node ferramentas/conferir-32-5-no-navegador.mjs`" % (
                    apelido, (agora or "")[:12], (antes or "")[:12]))
        else:
            print("  . %s: sha256 igual ao medido (%s...)" % (apelido, (agora or "")[:12]))

    # 2. o veredito gravado passa?
    afirmacoes += 1
    veredito = rastro.get("veredito")
    if veredito == "REPROVADO":
        falhas.append("o ultimo pixel medido REPROVOU (pior compra %s px, teto %s) — "
                      "defeito no ar, nao e cobranca de cadencia" % (
                          rastro.get("pior_compra"), rastro.get("teto_compra")))
    elif veredito == "NAO SABIDO":
        falhas.append("o ultimo pixel medido saiu NAO SABIDO: passou do teto em FONTE "
                      "RESERVA, e esse numero nao e o do visitante. Remeca onde "
                      "`fonts.gstatic.com` responda")
    else:
        print("  . veredito gravado: %s (pior compra %s px de %s)" % (
            veredito, rastro.get("pior_compra"), rastro.get("teto_compra")))

    # 3. o rastro mediu uma tela que serve o codigo cujo sha256 ele guarda?
    afirmacoes += 1
    if "ar_bate_com_manifest" not in rastro:
        falhas.append("o rastro nao diz qual revisao o site servia quando o pixel foi "
                      "medido — rastro de portao antigo, rode o portao de pixel de novo")
    elif not rastro.get("ar_bate_com_manifest"):
        falhas.append(
            "o rastro foi medido com o ar na revisao %s e o manifest na %s: ele mediu uma "
            "tela que NAO servia o codigo cujo sha256 ele guarda, logo nao fecha a "
            "cobranca. Espere o Sync levar a revisao e remeca o pixel" % (
                rastro.get("revisao_no_ar"), rastro.get("revisao_do_manifest")))
    else:
        print("  . o ar servia a revisao %s, igual a do manifest medido"
              % rastro.get("revisao_no_ar"))

    # 4. o rastro vale? medicao em fonte reserva nao fecha a cobranca.
    afirmacoes += 1
    if rastro.get("fonte_reserva"):
        falhas.append("o rastro foi medido em FONTE RESERVA (%s): 91 px de diferenca medidos "
                      "na home em 30/11/2026 contra um teto de 1.400, logo esta medicao nao "
                      "fecha a cobranca" % rastro.get("condicao_de_fonte"))
    else:
        print("  . o rastro vale: as fontes do DESIGN carregaram na medicao")

    print()
    print("%d afirmacao(oes), %d falha(s)." % (afirmacoes, len(falhas)))
    for f in falhas:
        print("FALHA: %s" % f)
    print("REPROVADO" if falhas else "APROVADO")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
