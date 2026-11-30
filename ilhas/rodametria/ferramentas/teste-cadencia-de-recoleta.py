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
