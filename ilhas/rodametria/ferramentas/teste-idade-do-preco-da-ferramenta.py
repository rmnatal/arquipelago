#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""O preco que as PAGINAS DE FERRAMENTA publicam envelheceu? (sem rede)

    python3 ferramentas/teste-idade-do-preco-da-ferramenta.py
    python3 ferramentas/teste-idade-do-preco-da-ferramenta.py --caso   # so a prova do ramo

POR QUE ELE EXISTE, E E UM BURACO DE INSTRUMENTO, NAO UM DEFEITO NOVO
=====================================================================
Esta ilha tem DOIS bancos de preco, e so UM deles tinha regua:

  (a) `dados/anuncios-por-consulta.json` + `dados/vitrine-de-produto.json` — os
      anuncios das tres paginas de produto. Cobrados por IDADE no
      `teste-cadencia-de-recoleta.py` (teto 7 dias) e por DIVERGENCIA no
      `conferir-divergencia-de-preco.py` (teto 10%). **82 itens.**

  (b) `dados/veiculos.json` e `dados/pecas.json` — os registros do banco, que
      chegam a tela pelo bloco `compra.vitrine` das TRES ferramentas (F1, F2, F3).
      **Cobrados por NADA.** O `conferir-divergencia-de-preco.py` le so o (a):
      `VITRINE = dados/vitrine-de-produto.json`, e o `teste-cadencia-de-recoleta.py`
      le so `dados/anuncios-por-consulta.json`.

O QUE O BURACO SERVIA, com URL e data (31.2)
--------------------------------------------
`https://rodametria.com.br/autonomia-patinete-eletrico/`, lida as 13h2xZ de
08/12/2026 no HTML servido:

    "Honeywhale M2 MAX ... R$ 2.299,00 na Shopee, lido em 04/11/2026"
    "X13 ... R$ 8.244,00 lido no Mercado Livre em 27/10/2026"
    "LS Sport ... R$ 8.856,00 lido no Mercado Livre em 27/10/2026"

**34 e 42 dias**, contra o teto de **7** do banco (a). E tres horas antes, na mesma
ilha, a recoleta da `patinete-eletrico` achou dois precos de QUATRO dias divergindo
**54,0%** e **51,3%** da loja — a grandeza que machuca nao e a idade, e a idade e o
que se pode cobrar sem rede. **A pagina nao mentia: ela dizia a data.** Mas o numero
que ela publicava nao era o de hoje, e e a mesma frase que o
`teste-cadencia-de-recoleta.py` escreveu sobre o outro banco em 30/11/2026.

E A CAUSA DE 34 DIAS SEM RELEITURA NAO FOI FALTA DE EXECUCAO: a ferramenta que rele
o banco (b), `coletar-oferta.py`, **morria no primeiro registro** com
`NameError: name 'os' is not defined`, e a bancada imprimia `ok` para ela em toda
passada porque so o `--conferir` roda ali (ver `teste-nome-sem-import.py`, nascido
na mesma passada). Duas ausencias somadas: ninguem cobrava, e quem consertaria
estava morto.

OS NUMEROS, E DE ONDE ELES SAEM
===============================
Teto **7 dias**, aviso em **5** — os MESMOS do `teste-cadencia-de-recoleta.py`, e
pelo mesmo motivo medido: 7 dias de banco produziram divergencia de 52,2% num cartao
de topo em 30/11/2026. Dois bancos da mesma ilha com dois tetos diferentes seriam
dois tetos a defender; copiar o numero NAO e copiar regra, e usar a medicao que esta
ilha ja pagou.

O PROGRAMA QUE NAO SE RELE DAQUI — E POR QUE ELE E AVISO E NUNCA FALHA
======================================================================
`coletar-oferta.py` rele a loja pela Open API de afiliado da **Shopee**. O
**Mercado Livre** nao e alcancavel desta nuvem por porta NENHUMA, e isso esta medido
por exaustao, nao suposto: em 23/11/2026 a ficha `/p/MLB` devolveu **403** tambem no
navegador (corpo "Hubo un error accediendo a esta pagina", sem captcha), e em
24/11/2026 os tres dominios de varejo repetiram `ERR_TUNNEL_CONNECTION_FAILED` no
Chromium com `rodametria.com.br` em 200 no mesmo navegador (registro em
`dados/esquema-banco.json`, `observacao` do nivel 5).

Logo preco de `mercado_livre` **nao tem conserto do lado da fabrica**, e portao que
reprova o que ninguem pode consertar e portao que alguem passa a ignorar — a **20.5**
ja escreveu esse custo. Ele sai como **AVISO nomeado**, com a idade, com o gesto que
o destrava (os 5 links do Mercado Livre da lista ALTA da 34.5, em
`dados/despachos.md`) e **nunca** em silencio. O que ele exige desses mesmos itens,
e ai e falha, e o que a tela precisa para nao mentir: `preco_loja` e `preco_data`
declarados. Preco sem loja e sem data e numero sem procedencia, e a **23.4** ja o
proibe.

E ELE SE PROVA ANTES DE JULGAR
==============================
`--caso` roda a regua sobre a vitrine que ESTAVA no ar as 13h2xZ de 08/12/2026 — os
mesmos quatro cartoes, com `preco_data` de 04/11 e 27/10 — e exige **REPROVACAO** com
o Honeywhale nomeado; e sobre a mesma vitrine com o preco relido hoje, e exige
aprovacao com os dois do Mercado Livre em AVISO. Portao que nao reprova o defeito que
o fez nascer e inerte, e a bancada desta ilha chama inerte por esse nome.

E A PROVA DIZ "COBRADO" E NAO "REPROVADO" DE PROPOSITO: a bancada le
`\bREPROVADO\b` em QUALQUER linha da saida como o veredito do portao
(`veredito_do_texto`, em `bancada.py`), entao narrar a prova com essa palavra
faria o portao sair INERTE — texto reprovando e codigo de saida zero. A palavra
e so a narracao; o veredito continua sendo a ultima linha.
"""
import argparse
import datetime
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent

BANCOS_DA_FERRAMENTA = ("f1-respostas.json", "f2-respostas.json", "f3-respostas.json")
BANCOS_DE_REGISTRO = ("veiculos.json", "pecas.json")

TETO_DIAS = 7
AVISO_DIAS = 5

# O programa que ESTA ferramenta consegue reler desta nuvem. Lista fechada de
# proposito: programa novo entra aqui com a medicao do lado, nunca por omissao.
RELEIVEIS = {"shopee"}

GESTO_QUE_DESTRAVA_ML = (
    "uma leitura HUMANA num navegador de verdade: o Mercado Livre devolve 403 a "
    "esta nuvem pelas DUAS portas (curl e Chromium, com controle verde na mesma "
    "passada), medido em 23/11 e 24/11/2026, e nao e egresso nem sessao — e o "
    "anti-robo da loja. O gesto do Mercado Livre que ja esta na lista ALTA da "
    "34.5 em dados/despachos.md sao os 5 links da moto eletrica, aberto em "
    "11/11; este preco pede a MESMA porta, e por isso ele e nomeado aqui em vez "
    "de somado la (34.5: a escalada e um despacho so)")

RECEITA = ("`python3 ferramentas/coletar-oferta.py --gravar` e depois "
           "`python3 ferramentas/gerar-f1.py`, `gerar-f2.py` e `gerar-f3.py`")


def _data(valor):
    """Aceita `aaaa-mm-dd` e `aaaa-mm-ddThh:mmZ`; devolve date ou None."""
    if not valor or not isinstance(valor, str):
        return None
    try:
        return datetime.date.fromisoformat(valor[:10])
    except ValueError:
        return None


def julgar_vitrine(itens, hoje, rotulo):
    """Devolve (afirmacoes, falhas, avisos, linhas) para uma lista de cartoes."""
    afirmacoes, falhas, avisos, linhas = 0, [], [], []

    for it in itens:
        ident = it.get("id") or it.get("nome") or "(sem id)"
        preco = it.get("preco_brl")

        if preco is None:
            # Cartao sem preco nao publica preco: nada a envelhecer. A ausencia
            # honesta e governada pela 25.2-c, nao por este portao.
            afirmacoes += 1
            if it.get("preco_data"):
                falhas.append("%s / %s nao tem `preco_brl` e TEM `preco_data` = %r: data de "
                              "um preco que a tela nao serve" % (rotulo, ident, it.get("preco_data")))
            continue

        programa = (it.get("preco_programa") or "").strip()
        loja = (it.get("preco_loja") or "").strip()
        bruta = it.get("preco_data")
        data = _data(bruta)

        # (1) procedencia: preco na tela sem loja e sem data e numero sem procedencia
        afirmacoes += 1
        if not loja:
            falhas.append("%s / %s publica R$ %s e nao declara `preco_loja`: preco sem loja "
                          "e numero sem procedencia (23.4)" % (rotulo, ident, preco))
        afirmacoes += 1
        if data is None:
            falhas.append("%s / %s publica R$ %s e nao declara `preco_data` legivel (valor "
                          "%r): sem a data a idade nao e medivel e a tela nao pode dizer "
                          "quando leu" % (rotulo, ident, preco, bruta))
            continue

        idade = (hoje - data).days

        # (2) data no futuro e relogio ou digitacao, e nao se cala
        afirmacoes += 1
        if idade < 0:
            falhas.append("%s / %s diz ter lido o preco em %s, que e no FUTURO: data digitada "
                          "ou relogio errado" % (rotulo, ident, bruta))
            continue

        # (3) a idade, cobrada so de quem tem conserto
        afirmacoes += 1
        if programa in RELEIVEIS:
            if idade >= TETO_DIAS:
                falhas.append(
                    "%s / %s publica R$ %s lido em %s na %s — %d dia(s), no teto de %d ou "
                    "acima. Este preco E RELEIVEL desta nuvem (programa %r). Em 08/12/2026 "
                    "este mesmo cartao servia 34 dias, e na mesma manha dois precos de 4 "
                    "dias divergiam 54,0%% e 51,3%% da loja. Receita: %s"
                    % (rotulo, ident, preco, bruta, loja or "(sem loja)", idade,
                       TETO_DIAS, programa, RECEITA))
            elif idade >= AVISO_DIAS:
                avisos.append("%s / %s: %d dia(s) (aviso a partir de %d, teto %d)"
                              % (rotulo, ident, idade, AVISO_DIAS, TETO_DIAS))
                linhas.append("  ! %-26s R$ %-10s lido em %s — %d dia(s), ja no aviso"
                              % (ident, preco, bruta, idade))
            else:
                linhas.append("  . %-26s R$ %-10s lido em %s — %d dia(s), dentro do teto de %d"
                              % (ident, preco, bruta, idade, TETO_DIAS))
        else:
            avisos.append(
                "%s / %s publica R$ %s lido em %s na %s — %d dia(s) e NAO RELEIVEL desta "
                "nuvem (programa %r). Isto nao e falha porque nao tem conserto do lado da "
                "fabrica: o que o destrava e %s"
                % (rotulo, ident, preco, bruta, loja or "(sem loja)", idade,
                   programa or "(sem programa)", GESTO_QUE_DESTRAVA_ML))
            linhas.append("  ~ %-26s R$ %-10s lido em %s — %d dia(s), NAO RELEIVEL daqui (%s)"
                          % (ident, preco, bruta, idade, programa or "sem programa"))

    return afirmacoes, falhas, avisos, linhas


# ---------------------------------------------------------------------------
# A PROVA DO PROPRIO RAMO — a vitrine que ESTAVA no ar as 13h2xZ de 08/12/2026
# ---------------------------------------------------------------------------
HOJE_DA_PROVA = datetime.date(2026, 12, 8)

VITRINE_DOENTE = [
    {"id": "honeywhale-m2-max", "preco_brl": 2299.0, "preco_loja": "Shopee",
     "preco_programa": "shopee", "preco_data": "2026-11-04"},
    {"id": "x13-chopper-1000w", "preco_brl": 8244.0, "preco_loja": "Mercado Livre",
     "preco_programa": "mercado_livre", "preco_data": "2026-10-27"},
    {"id": "ls-sport-scooter-1000w", "preco_brl": 8856.0, "preco_loja": "Mercado Livre",
     "preco_programa": "mercado_livre", "preco_data": "2026-10-27"},
    {"id": "sousa-bike-aro-24", "preco_brl": None, "preco_loja": None,
     "preco_programa": None, "preco_data": None},
]

VITRINE_SA = [dict(x) for x in VITRINE_DOENTE]
VITRINE_SA[0]["preco_data"] = "2026-12-08"

VITRINE_SEM_PROCEDENCIA = [
    {"id": "sem-loja", "preco_brl": 1999.0, "preco_loja": None,
     "preco_programa": "shopee", "preco_data": "2026-12-08"},
    {"id": "sem-data", "preco_brl": 1999.0, "preco_loja": "Shopee",
     "preco_programa": "shopee", "preco_data": None},
]


def prova():
    afirmacoes, falhas = 0, []

    _, f, a, _ = julgar_vitrine(VITRINE_DOENTE, HOJE_DA_PROVA, "<prova>")
    afirmacoes += 1
    if not any("honeywhale-m2-max" in x for x in f):
        falhas.append("a regua NAO reprovou a vitrine que a pagou: o Honeywhale de 04/11 "
                      "lido em 08/12 sao 34 dias e tinha de falhar. Falhas vistas: %r" % (f,))
    elif len(f) != 1:
        falhas.append("a regua reprovou MAIS do que o cartao releivel: %r" % (f,))
    else:
        print("  . vitrine de 08/12/2026 as 13h2xZ (Honeywhale de 04/11, 34 dias): "
              "COBRADO, e so ele")
    afirmacoes += 1
    if len(a) != 2:
        falhas.append("os dois cartoes do Mercado Livre tinham de sair como AVISO nomeado, "
                      "e sairam %d aviso(s): %r" % (len(a), a))
    else:
        print("  . os dois do Mercado Livre (42 dias, sem porta desta nuvem): AVISO nomeado, "
              "nunca falha e nunca silencio")

    _, f, a, _ = julgar_vitrine(VITRINE_SA, HOJE_DA_PROVA, "<prova>")
    afirmacoes += 1
    if f:
        falhas.append("a regua reprovou a vitrine CONSERTADA (preco relido em 08/12): %r "
                      "— ela cobraria o conserto para sempre" % (f,))
    else:
        print("  . a mesma vitrine com o preco relido hoje: APROVADO, com os dois avisos "
              "de pe")

    _, f, _, _ = julgar_vitrine(VITRINE_SEM_PROCEDENCIA, HOJE_DA_PROVA, "<prova>")
    afirmacoes += 1
    if len(f) != 2:
        falhas.append("preco sem loja e preco sem data tinham de falhar os dois (23.4), e "
                      "falharam %d: %r" % (len(f), f))
    else:
        print("  . preco sem `preco_loja` e preco sem `preco_data`: COBRADO nos dois")

    return afirmacoes, falhas


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--caso", action="store_true", help="so a prova do proprio ramo")
    args = p.parse_args()

    print("PORTAO DA IDADE DO PRECO DAS FERRAMENTAS — RODAMETRIA (sem rede)")
    afirmacoes, falhas = prova()
    if args.caso:
        print()
        print("%d afirmacao(oes) de prova, %d falha(s)." % (afirmacoes, len(falhas)))
        for x in falhas:
            print("  FALHA: %s" % x)
        print("APROVADO" if not falhas else "REPROVADO")
        return 1 if falhas else 0

    if falhas:
        print()
        for x in falhas:
            print("  FALHA: %s" % x)
        print("REPROVADO: a propria regua nao passou na prova — nada foi medido.")
        return 1

    hoje = datetime.date.today()
    avisos = []
    print()

    # ------------------------------------------------------------------
    # (1) os cartoes que as TRES ferramentas publicam
    # ------------------------------------------------------------------
    cartoes_medidos = 0
    for nome in BANCOS_DA_FERRAMENTA:
        caminho = RAIZ / "dados" / nome
        afirmacoes += 1
        if not caminho.exists():
            falhas.append("dados/%s nao existe: a ferramenta dele nao tem banco, e a tela "
                          "dela sai de algum lugar" % nome)
            continue
        try:
            banco = json.loads(caminho.read_text(encoding="utf-8"))
        except ValueError as e:
            falhas.append("dados/%s nao e JSON valido: %s" % (nome, e))
            continue

        itens = ((banco.get("compra") or {}).get("vitrine")) or []
        print("  %s — %d cartao(oes) na vitrine" % (nome, len(itens)))
        cartoes_medidos += len(itens)
        n, f, a, linhas = julgar_vitrine(itens, hoje, nome)
        afirmacoes += n
        falhas += f
        avisos += a
        for l in linhas:
            print(l)

    # ------------------------------------------------------------------
    # (2) a IDADE DA PROPRIA RELEITURA, que e o campo que ficou 34 dias parado
    # ------------------------------------------------------------------
    print()
    for nome in BANCOS_DE_REGISTRO:
        caminho = RAIZ / "dados" / nome
        afirmacoes += 1
        if not caminho.exists():
            falhas.append("dados/%s nao existe" % nome)
            continue
        banco = json.loads(caminho.read_text(encoding="utf-8"))
        bruta = banco.get("casamento_de_oferta_colhido_em")
        data = _data(bruta)

        afirmacoes += 1
        if data is None:
            falhas.append("dados/%s nao declara `casamento_de_oferta_colhido_em` legivel "
                          "(valor %r): sem ela nao ha como saber quando a loja foi relida "
                          "pela ultima vez" % (nome, bruta))
            continue

        idade = (hoje - data).days
        afirmacoes += 1
        if idade >= TETO_DIAS:
            falhas.append(
                "dados/%s foi casado com a loja em %s, ha %d dia(s), no teto de %d ou "
                "acima: os cartoes das ferramentas saem deste banco e ninguem releu a "
                "loja desde entao. Em 08/12/2026 este campo estava em 04/11 — 34 dias — "
                "porque a ferramenta que o escreve morria no primeiro registro. "
                "Receita: %s" % (nome, bruta, idade, TETO_DIAS, RECEITA))
        elif idade >= AVISO_DIAS:
            avisos.append("dados/%s casado ha %d dia(s) (aviso a partir de %d, teto %d)"
                          % (nome, idade, AVISO_DIAS, TETO_DIAS))
            print("  ! dados/%-16s casado com a loja em %s — %d dia(s), ja no aviso"
                  % (nome, bruta, idade))
        else:
            print("  . dados/%-16s casado com a loja em %s — %d dia(s), dentro do teto de %d"
                  % (nome, bruta, idade, TETO_DIAS))

    print()
    print("%d cartao(oes) de ferramenta medido(s)." % cartoes_medidos)
    print("%d afirmacao(oes), %d falha(s), %d aviso(s)." % (afirmacoes, len(falhas), len(avisos)))
    for a in avisos:
        print("  AVISO: %s" % a)
    for f in falhas:
        print("  FALHA: %s" % f)
    print("APROVADO" if not falhas else "REPROVADO")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
