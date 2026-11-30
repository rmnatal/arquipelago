#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Os DOIS mapas de causa de aposentadoria dizem a mesma coisa? (sem rede)

    python3 ferramentas/teste-causa-de-aposentadoria.py

A CAUSA DE APOSENTADORIA E DECLARADA DUAS VEZES NESTA ILHA, e tem de ser:

  - `CAUSAS_DE_APOSENTADORIA`, em `ferramentas/coletar-por-consulta.py`, e a
    REGUA — o rotulo que `aplicar-aposentadoria-de-anuncio.py` aceita gravar.
  - `$frases`, em `snippets/rodametria-produto.php`, e a TELA — a frase que o
    leitor le quando a 25.11 manda a pagina dizer a causa em palavras.

Uma nao pode virar a outra: a regua e nome curto de dado, a tela e portugues com
acento. **O que elas nao podem e discordar sobre QUAIS causas existem**, e e isso
que este portao mede.

POR QUE ELE EXISTE, e o defeito e silencioso de propósito do lado errado
-----------------------------------------------------------------------
O laco da tela faz, com todas as letras:

    if ( ! isset( $frases[ $causa ] ) || (int) $quantos < 1 ) { continue; }

Ou seja: causa que existe na regua e falta na tela e **saltada em silencio**. A
pagina nao quebra, nao avisa e nao reclama — ela so para de dizer a causa, e a
25.11 deixa de ser cumprida sem nenhum portao acusar. E a 25.11 existe porque
*"tela que diz a causa errada e pior que tela calada: ela ensina a desconfiar do
que esta certo"* — tela calada pelo `continue` cai no mesmo buraco por outro
caminho.

E o inverso tambem e defeito, por outro motivo: frase na tela sem rotulo na regua
e frase que nunca sera usada, porque `aplicar-aposentadoria-de-anuncio.py` recusa
gravar rotulo que nao esteja na regua. Codigo morto com cara de cobertura.

E A FAMILIA DISSO E A 20.7: duas declaracoes do mesmo fato comecam iguais e so uma
sobe. Em 30/11/2026 duas causas novas entraram (`nao-listado` e
`vendedor-de-ferias`, do teste de vida que achou "Nao Listado" servido junto de
estoque 14 e botao ativo) — e foi ao acrescenta-las que se viu que **nada** segurava
os dois lados juntos. Este portao e esse segurador, e ele custa dois `open()`.
"""
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
REGUA = AQUI / "coletar-por-consulta.py"
TELA = RAIZ / "snippets" / "rodametria-produto.php"


def causas_da_regua(texto):
    """Os rotulos de `CAUSAS_DE_APOSENTADORIA`, lidos do fonte e nao importados.

    Lido do TEXTO de proposito: importar o modulo levaria as dependencias de rede
    dele para dentro de um portao que a bancada roda SEM rede.
    """
    m = re.search(r"CAUSAS_DE_APOSENTADORIA\s*=\s*\{(.*?)\n\}", texto, re.S)
    if not m:
        return None, "nao achei `CAUSAS_DE_APOSENTADORIA = {` em coletar-por-consulta.py"
    return set(re.findall(r"^\s*'([a-z][a-z-]*)'\s*:", m.group(1), re.M)), None


def causas_da_tela(texto):
    """Os rotulos do `$frases` do snippet de produto."""
    m = re.search(r"\$frases\s*=\s*array\((.*?)\);", texto, re.S)
    if not m:
        return None, "nao achei `$frases = array(` em snippets/rodametria-produto.php"
    return set(re.findall(r"'([a-z][a-z-]*)'\s*=>", m.group(1))), None


def main():
    afirmacoes = 0
    falhas = []
    print("PORTAO DA CAUSA DE APOSENTADORIA — RODAMETRIA (sem rede)")

    for caminho in (REGUA, TELA):
        afirmacoes += 1
        if not caminho.exists():
            falhas.append("%s nao existe" % caminho.relative_to(RAIZ))
    if falhas:
        print()
        print("%d afirmacao(oes), %d falha(s)." % (afirmacoes, len(falhas)))
        for f in falhas:
            print("FALHA: %s" % f)
        print("REPROVADO")
        return 1

    regua, erro_r = causas_da_regua(REGUA.read_text(encoding="utf-8"))
    tela, erro_t = causas_da_tela(TELA.read_text(encoding="utf-8"))

    afirmacoes += 1
    if erro_r:
        falhas.append(erro_r)
    afirmacoes += 1
    if erro_t:
        falhas.append(erro_t)

    if not erro_r and not erro_t:
        print("  . regua: %d causa(s) — %s" % (len(regua), ", ".join(sorted(regua))))
        print("  . tela:  %d frase(s) — %s" % (len(tela), ", ".join(sorted(tela))))

        afirmacoes += 1
        so_na_regua = sorted(regua - tela)
        if so_na_regua:
            falhas.append(
                "causa(s) na REGUA e sem frase na TELA: %s. O laco da tela faz "
                "`continue` na causa que nao conhece, logo a pagina SALTA A CAUSA EM "
                "SILENCIO e a 25.11 deixa de ser cumprida sem nenhum portao acusar. "
                "Acrescente a frase em $frases, em snippets/rodametria-produto.php"
                % ", ".join(so_na_regua))
        else:
            print("  . toda causa da regua tem frase na tela")

        afirmacoes += 1
        so_na_tela = sorted(tela - regua)
        if so_na_tela:
            falhas.append(
                "frase(s) na TELA e sem rotulo na REGUA: %s. "
                "aplicar-aposentadoria-de-anuncio.py recusa gravar rotulo fora da regua, "
                "logo esta frase nunca sera servida — codigo morto com cara de cobertura. "
                "Acrescente o rotulo em CAUSAS_DE_APOSENTADORIA, ou tire a frase"
                % ", ".join(so_na_tela))
        else:
            print("  . toda frase da tela tem rotulo na regua")

        # As duas causas de 30/11/2026 sao cobradas por NOME: elas sao o motivo de
        # este portao existir, e perde-las de novo seria perder a medicao que as achou.
        for causa in ("nao-listado", "vendedor-de-ferias"):
            afirmacoes += 1
            if causa not in regua or causa not in tela:
                falhas.append(
                    "a causa %r, que o teste de vida de 30/11/2026 mediu nas duas ilhas, "
                    "saiu de um dos dois mapas (regua: %s, tela: %s)" % (
                        causa, causa in regua, causa in tela))
        if all(c in regua and c in tela for c in ("nao-listado", "vendedor-de-ferias")):
            print("  . as duas causas de 30/11/2026 estao nos dois mapas")

    print()
    print("%d afirmacao(oes), %d falha(s)." % (afirmacoes, len(falhas)))
    for f in falhas:
        print("FALHA: %s" % f)
    print("REPROVADO" if falhas else "APROVADO")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
