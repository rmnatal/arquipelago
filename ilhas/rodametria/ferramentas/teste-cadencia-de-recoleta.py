#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""O banco de anuncios que a tela publica envelheceu? (sem rede)

    python3 ferramentas/teste-cadencia-de-recoleta.py

POR QUE ELE EXISTE, e o numero que o pagou
------------------------------------------
Item 3 do despacho da Sentinela de 30/11/2026. O teste de vida daquele dia abriu
as fichas uma a uma e achou **quatro divergencias de preco em seis fichas
medíveis**, sobre um banco de **sete dias** (`gerado_em: 2026-11-23`). A pior:

    21599581551 (NIUDA, segundo cartao da bicicleta)
      banco R$ 2.299,99  x  loja R$ 3.500,00   =   +52,2%

E esse cartao **nao era um cartao qualquer**: dele saia a mediana publicada na
pagina, e o anuncio de R$ 6.199,90 que era o **teto da faixa publicada** servia
"Nao Listado". A pagina dizia a data da leitura, logo ela **nao mentia** — mas o
numero que ela publicava nao era o de hoje.

O proprio item escreveu a trava que faltava, com todas as letras: *"a ronda nao tem
como recoletar (25.2-b: encurtar e chamada de API, recoletar e bloco), entao o que
falta aqui e **cadencia de recoleta** — sete dias de banco ja produziram uma
divergencia de 52% num cartao de topo."*

**E A CAUSA DE SETE DIAS SEM RECOLETA NAO FOI TECNICA.** A API de afiliado da
Shopee estava aberta o tempo todo: foi ela que colheu o banco de 23/11, declarado
no proprio arquivo (`canal: API de afiliado da Shopee (productOfferV2)`). O que
faltou foi **execucao**: recoletar e bloco da Fundacao, e as dez execucoes
seguintes fecharam sob a trava da 34 sem abrir bloco. Cadencia que depende de
alguem lembrar nao e cadencia — e por isso ela vira portao.

O QUE ELE NAO FAZ: ele nao recoleta e nao chama rede. Ele le `colhido_em` de cada
consulta e COBRA. Quem conserta roda
`python3 ferramentas/coletar-por-consulta.py --gravar` e depois
`python3 ferramentas/gerar-vitrine-de-produto.py --gravar`.

O TETO DE DIAS, e de onde ele sai
---------------------------------
**7 dias**, e nao e numero escolhido a gosto: e exatamente a idade que produziu a
divergencia de 52,2% medida em 30/11/2026 contra o banco de 23/11. O aviso comeca
em **5**, para a cobranca chegar antes do defeito e nao junto com ele.

A IDADE NAO LIMITA A DIVERGENCIA, E ISSO FOI MEDIDO EM 02/12/2026
----------------------------------------------------------------
**Este portao estava VERDE e a tela estava errada.** O banco tinha **dois** dias,
bem dentro do teto de 7, e a ronda daquele dia achou **4 divergencias de preco em
10 fichas**, as duas maiores de **-30,9%** e **-28,6%** — e a maior era o anuncio
de onde saia o **teto da faixa publicada**: a pagina servia `R$ 3.600,00` onde a
loja cobrava `R$ 2.486,99`.

**Banco de 2 dias com 30,9% de divergencia prova que idade nao limita
divergencia.** Sao duas grandezas, e este portao mede a que NAO machuca a tela
sozinha. O teto de 7 dias FICA — ele pega o abandono, o banco que ninguem recolhe
nunca. A grandeza que faltava mora em `ferramentas/conferir-divergencia-de-preco.py`,
que precisa de rede, e por isso deixa rastro em `dados/ultima-divergencia.json`:
**este portao, que roda em toda passada sem rede, cobra o rastro.** Portao de rede
sem rastro cobrado e portao que depende de alguem lembrar.

**E A COMPARACAO E `>=` E NAO `>`, POR UM DEFEITO QUE ESTE PORTAO TEVE NA PRIMEIRA
VERSAO, achado ao exercita-lo minutos depois de escrito:** com `>` o teto de 7
APROVAVA o banco de 23/11 lido em 30/11 — sete dias exatos —, que e **exatamente o
caso medido que pagou este arquivo**. Portao que aprova o defeito que o criou e pior
que portao ausente: ele poe verde onde ninguem mais vai olhar. A classe disso e a da
20.8, e esta ilha ja a pagou duas vezes hoje.
"""
import datetime
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
BANCO = RAIZ / "dados" / "anuncios-por-consulta.json"
RASTRO = RAIZ / "dados" / "ultima-divergencia.json"

TETO_DIAS = 7
AVISO_DIAS = 5


def main():
    afirmacoes = 0
    falhas = []
    avisos = []
    print("PORTAO DA CADENCIA DE RECOLETA — RODAMETRIA (sem rede)")

    afirmacoes += 1
    if not BANCO.exists():
        print("REPROVADO: dados/anuncios-por-consulta.json nao existe.")
        return 1

    banco = json.loads(BANCO.read_text(encoding="utf-8"))
    consultas = banco.get("consultas") or []
    hoje = datetime.date.today()

    afirmacoes += 1
    if not consultas:
        falhas.append("o banco nao tem consulta nenhuma — nao ha cadencia a medir")

    for c in consultas:
        ident = c.get("id") or c.get("consulta") or "(sem id)"
        colhido = c.get("colhido_em")

        afirmacoes += 1
        if not colhido:
            falhas.append("a consulta %r nao declara `colhido_em`: sem esse campo a idade do "
                          "banco nao e medivel, e numero sem procedencia e o que a 23.4 "
                          "proibe na tela" % ident)
            continue

        try:
            data = datetime.date.fromisoformat(colhido)
        except ValueError:
            falhas.append("a consulta %r traz `colhido_em` = %r, que nao e uma data "
                          "aaaa-mm-dd" % (ident, colhido))
            continue

        idade = (hoje - data).days

        afirmacoes += 1
        if idade >= TETO_DIAS:
            falhas.append(
                "a consulta %r foi colhida em %s, ha %d dia(s), no teto de %d ou acima. "
                "Sete dias de banco produziram uma divergencia de 52,2%% num cartao de "
                "topo em 30/11/2026. Recoletar: "
                "`python3 ferramentas/coletar-por-consulta.py --gravar` e depois "
                "`python3 ferramentas/gerar-vitrine-de-produto.py --gravar`"
                % (ident, colhido, idade, TETO_DIAS))
        elif idade >= AVISO_DIAS:
            avisos.append("a consulta %r tem %d dia(s) (aviso a partir de %d, teto %d)"
                          % (ident, idade, AVISO_DIAS, TETO_DIAS))
            print("  ! %-22s colhida em %s — %d dia(s), ja no aviso" % (ident, colhido, idade))
        else:
            print("  . %-22s colhida em %s — %d dia(s), dentro do teto de %d"
                  % (ident, colhido, idade, TETO_DIAS))

        # A data no futuro e defeito de relogio ou de digitacao, e nao se cala.
        afirmacoes += 1
        if idade < 0:
            falhas.append("a consulta %r diz ter sido colhida em %s, que e no FUTURO: "
                          "data digitada ou relogio errado" % (ident, colhido))

    # ----------------------------------------------------------------------
    # O RASTRO DO PORTAO DE DIVERGENCIA — a outra grandeza, cobrada de ca
    # ----------------------------------------------------------------------
    # Item 2 do despacho da Sentinela de 02/12/2026. O portao que mede divergencia
    # precisa de rede; a bancada que roda em TODA passada e esta. Entao ela cobra o
    # RASTRO que ele deixa, exatamente como a regua da 32.5 cobra `ultimo-pixel.json`.
    # Rastro mais velho que o banco e rastro sobre OUTRO dado: ele mediu precos que
    # a tela nao serve mais.
    colhido_mais_novo = max(
        [c.get("colhido_em") for c in consultas if c.get("colhido_em")] or [None])

    afirmacoes += 1
    if not RASTRO.exists():
        falhas.append(
            "dados/ultima-divergencia.json NAO EXISTE: a divergencia de preco nunca foi "
            "medida contra este banco, e idade nao limita divergencia (banco de 2 dias com "
            "30,9% em 02/12/2026). Rode "
            "`python3 ferramentas/conferir-divergencia-de-preco.py`")
    else:
        try:
            rastro = json.loads(RASTRO.read_text(encoding="utf-8"))
        except ValueError as e:
            rastro = None
            falhas.append("dados/ultima-divergencia.json nao e JSON valido: %s" % e)

        if rastro is not None:
            medido = rastro.get("medido_em_data")
            afirmacoes += 1
            if not medido:
                falhas.append("o rastro de divergencia nao declara `medido_em_data`: sem essa "
                              "data nao ha como saber se ele e deste banco")
            elif colhido_mais_novo and medido < colhido_mais_novo:
                falhas.append(
                    "o rastro de divergencia e de %s e o banco foi colhido em %s: rastro MAIS "
                    "VELHO que o dado e rastro sobre outro dado — ele mediu precos que a tela "
                    "nao serve mais. Rode "
                    "`python3 ferramentas/conferir-divergencia-de-preco.py`"
                    % (medido, colhido_mais_novo))
            else:
                print("  . rastro de divergencia medido em %s, banco de %s — do mesmo dado ou "
                      "mais novo" % (medido, colhido_mais_novo))

            afirmacoes += 1
            veredito = rastro.get("veredito")
            if veredito != "APROVADO":
                falhas.append("o rastro de divergencia diz %r, nao APROVADO: a tela publica preco "
                              "que a loja ja nao cobra. Maior divergencia registrada: %r"
                              % (veredito, (rastro.get("maior_divergencia") or {}).get("divergencia_pct")))

            afirmacoes += 1
            if not rastro.get("relidos"):
                falhas.append("o rastro de divergencia diz `relidos: %r`: o portao de rede nao "
                              "releu nenhum item, logo nao mediu nada — e isso nao e aprovacao"
                              % rastro.get("relidos"))

    print()
    print("%d afirmacao(oes), %d falha(s), %d aviso(s)." % (afirmacoes, len(falhas), len(avisos)))
    for a in avisos:
        print("AVISO: %s" % a)
    for f in falhas:
        print("FALHA: %s" % f)
    print("REPROVADO" if falhas else "APROVADO")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
