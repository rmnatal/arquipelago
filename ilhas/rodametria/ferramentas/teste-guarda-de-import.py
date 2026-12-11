#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
A GUARDA DE IMPORT DOS PORTOES TEM DE DIZER "NAO MEDI" — E ISSO SE PROVA
FABRICANDO A AUSENCIA, NUNCA LENDO O CODIGO (11/12/2026)

    python3 ferramentas/teste-guarda-de-import.py            # roda tudo
    python3 ferramentas/teste-guarda-de-import.py --conferir  # idem, sem rede
    python3 ferramentas/teste-guarda-de-import.py --lista     # os mundos

ITEM 2 DO DESPACHO DA RONDA DE 11/12/2026, E A 31.2 EXIGE O DEFEITO COM DATA
============================================================================
Medido quatro vezes na ronda de 11/12/2026, em dois portoes desta ilha: a guarda
`if _REGUA_* is None` NUNCA disparava para falha de execucao do irmao, porque o
nome publico recebia o modulo ANTES de o `exec_module` rodar —
`module_from_spec()` ja devolve um objeto de modulo, vazio e VERDADEIRO. O
comentario da guarda dizia, com todas as letras, *"qualquer falha aqui e 'nao
medi'"*, e o portao morria em `AttributeError` na primeira chamada:
`rodametria_envelope_do_itemlist` sem `itemlists_do_html` e sem
`declaracoes_da_pagina`, `rodametria_afirmacao_de_tela` sem
`problemas_de_habilitacao`, `rodametria_remissao_de_camada` sem
`problemas_de_remissao`.

POR QUE ESTE PORTAO EXISTE E POR QUE ELE RENOMEIA ARQUIVO DE VERDADE
====================================================================
Porque o conserto e INVISIVEL enquanto os arquivos estiverem todos no lugar — e
eles estao, todos os dias, o que e exatamente a condicao que escondeu o defeito.
Ler o codigo e dizer "agora esta certo" e a leitura que o despacho recusa: *"o
portao da bancada que prova isso fabrica a ausencia (renomeia o auxiliar numa
copia temporaria) em vez de confiar na leitura do codigo"*.

Entao cada mundo aqui COPIA a pasta `ferramentas/` para um diretorio temporario,
estraga UM auxiliar — some com ele, ou poe erro de sintaxe dentro dele —, e roda
o portao de verdade dali, por subprocesso. O que se cobra do portao e o que a
20.8 cobra de toda ausencia: ele TERMINA, ele NOMEIA o arquivo e o motivo, e nao
deixa `AttributeError` no `stderr`.

A FAMILIA DO DEFEITO: e a cicatriz da 20.4 desta fabrica — arquivo que deixa de
carregar sem avisar —, e a 20.8, que manda a ausencia se dizer.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
ILHA = os.path.dirname(AQUI)

# (portao, auxiliar que o portao importa, o nome que o portao da ao modulo)
#
# Os dois portoes rodam COM REDE no uso normal; aqui eles sao chamados com
# `--autoteste`, que e o modo sem rede dos dois. O que se mede e a GUARDA DE
# IMPORT, que roda no topo do arquivo, antes de qualquer modo.
MUNDOS = [
    ("conferir-no-ar.py", "teste-afirmacao-de-tela.py", "rodametria_afirmacao_de_tela"),
    ("conferir-no-ar.py", "teste-remissao-de-camada.py", "rodametria_remissao_de_camada"),
    ("conferir-no-ar.py", "teste-envelope-do-itemlist.py", "rodametria_envelope_do_itemlist"),
    ("conferir-produto-no-ar.py", "teste-envelope-do-itemlist.py",
     "rodametria_envelope_do_itemlist"),
    ("conferir-produto-no-ar.py", "coletar-piso-da-vitrine.py",
     "rodametria_coletar_piso_da_vitrine"),
    ("conferir-produto-no-ar.py", "gerar-vitrine-de-produto.py",
     "rodametria_gerar_vitrine_de_produto"),
]

# As duas formas de ausencia, e elas NAO sao a mesma coisa para a guarda velha:
# o arquivo SUMIDO costuma morrer no `spec_from_file_location`/`exec_module` com
# `FileNotFoundError`, e o arquivo com ERRO DE SINTAXE morre no `exec_module`
# depois de o modulo ja existir — que e justamente o caso que a guarda velha
# deixava passar com um modulo vazio e verdadeiro.
FORMAS = ("sumido", "sintaxe")


def _ilha_de_mentira(auxiliar, forma):
    """Copia a ilha para um temporario e estraga UM auxiliar. Devolve a raiz."""
    tmp = tempfile.mkdtemp(prefix="rdm-guarda-")
    destino = os.path.join(tmp, "ilha")
    shutil.copytree(ILHA, destino, symlinks=True,
                    ignore=shutil.ignore_patterns(".git"))
    alvo = os.path.join(destino, "ferramentas", auxiliar)
    if not os.path.exists(alvo):
        raise AssertionError("o auxiliar %s nao existe na ilha — este mundo nao mede nada"
                             % auxiliar)
    if forma == "sumido":
        os.rename(alvo, alvo + ".fora-do-lugar")
    else:
        with open(alvo, "w", encoding="utf-8") as f:
            f.write("def quebrado(   # erro de sintaxe DE PROPOSITO (teste-guarda-de-import)\n")
    return tmp, destino


def _rodar_portao(destino, portao):
    """Roda o portao no modo `--guardas`: SEM REDE, e e o modo que diz a ausencia.

    Era `--autoteste` na primeira versao desta ferramenta, escrita as 16h4xZ de
    11/12/2026, e isso estava errado por dois motivos medidos na mesma passada:
    `conferir-produto-no-ar.py` NAO TEM modo sem rede — ele cai direto no `main()`
    e abre o site —, entao seis dos doze mundos faziam requisicao de verdade e a
    ferramenta nao cabia na bancada; e o `--autoteste` do `conferir-no-ar.py` nao
    anuncia regua ausente nenhuma, so a de afirmacao, e nunca o MOTIVO. O
    `--guardas` imprime `dizer_as_reguas_ausentes()` e sai 0 — a MESMA funcao que
    o `main()` dos dois portoes chama na primeira linha, nao um caminho paralelo.
    """
    return subprocess.run(
        [sys.executable, os.path.join(destino, "ferramentas", portao), "--guardas"],
        capture_output=True, text=True, timeout=300, cwd=destino)


def main():
    if "--lista" in sys.argv:
        for portao, auxiliar, _ in MUNDOS:
            for forma in FORMAS:
                print("%-28s sem %-32s (%s)" % (portao, auxiliar, forma))
        print("")
        print("%d mundo(s)." % (len(MUNDOS) * len(FORMAS)))
        return 0

    print("PORTAO DA GUARDA DE IMPORT — RODAMETRIA (sem rede)")
    afirmacoes = 0
    falhas = []

    # O CONTROLE VERDE, e ele vem primeiro: sem o controle, seis mundos
    # vermelhos nao provam que a fabricacao e que os deixou vermelhos.
    for portao in sorted({p for p, _, _ in MUNDOS}):
        tmp, destino = _ilha_de_mentira("teste-afirmacao-de-tela.py", "sumido")
        try:
            # desfaz a avaria: este e o CONTROLE, a ilha inteira no lugar
            alvo = os.path.join(destino, "ferramentas", "teste-afirmacao-de-tela.py")
            os.rename(alvo + ".fora-do-lugar", alvo)
            r = _rodar_portao(destino, portao)
            afirmacoes += 2
            if "AttributeError" in r.stderr:
                falhas.append("CONTROLE %s: a copia INTEIRA da ilha deu AttributeError — a "
                              "copia e que esta errada, nao o portao" % portao)
            elif "NAO MEDI" in r.stdout:
                falhas.append("CONTROLE %s: a copia INTEIRA da ilha anunciou regua AUSENTE, "
                              "e nao falta nada nela: %r" % (portao, r.stdout[:200]))
            elif r.returncode != 0:
                falhas.append("CONTROLE %s: a copia INTEIRA da ilha saiu %d, e hoje o portao "
                              "sai 0 neste modo" % (portao, r.returncode))
            else:
                print("  . CONTROLE %s na copia INTEIRA: zero AttributeError, zero linha de "
                      "NAO MEDI, saida 0" % portao)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    for portao, auxiliar, nome_do_modulo in MUNDOS:
        for forma in FORMAS:
            onde = "%s sem %s (%s)" % (portao, auxiliar, forma)
            tmp, destino = _ilha_de_mentira(auxiliar, forma)
            try:
                try:
                    r = _rodar_portao(destino, portao)
                except subprocess.TimeoutExpired:
                    afirmacoes += 1
                    falhas.append("%s: o portao NAO TERMINOU" % onde)
                    continue
                saida = (r.stdout or "") + (r.stderr or "")

                # 1. ele TERMINA, e nao morre em AttributeError
                afirmacoes += 1
                if "AttributeError" in r.stderr:
                    falhas.append("%s: morreu em AttributeError no stderr — a guarda prometeu "
                                  "\"nao medi\" e nao cumpriu" % onde)

                # 2. ele NOMEIA o arquivo que faltou
                afirmacoes += 1
                if auxiliar not in saida:
                    falhas.append("%s: a saida NAO NOMEIA o arquivo ausente — ausencia que nao "
                                  "se diz e a 20.8 por omissao" % onde)

                # 3. ele diz o MOTIVO, com a classe do erro
                afirmacoes += 1
                motivo = ("FileNotFoundError" if forma == "sumido" else "SyntaxError")
                if motivo not in saida:
                    falhas.append("%s: a saida NAO diz o motivo (esperava ouvir %s)"
                                  % (onde, motivo))

                # 4. ele nao atravessa o traceback do proprio irmao
                afirmacoes += 1
                if re.search(r"Traceback \(most recent call last\)", r.stderr):
                    falhas.append("%s: deixou um Traceback no stderr — quem le traceback "
                                  "decide se roda de novo, e isso nao e medicao" % onde)

                # 5. ele diz a frase do "nao medi", e nao apenas o nome do arquivo
                afirmacoes += 1
                if "NAO MEDI" not in r.stdout:
                    falhas.append("%s: a saida NAO traz a linha `NAO MEDI` — a guarda voltou a "
                                  "None e a passada seguiu calada, que e a 20.8 por omissao"
                                  % onde)

                # 6. e ele sai com o MESMO codigo de saida de hoje (0)
                afirmacoes += 1
                if r.returncode != 0:
                    falhas.append("%s: saiu %d, e com tudo no lugar este modo sai 0 — ausencia "
                                  "de regua e \"nao medi\", nao reprovacao" % (onde, r.returncode))
            finally:
                shutil.rmtree(tmp, ignore_errors=True)
            if not any(onde in f for f in falhas):
                print("  . %s: terminou, nomeou o arquivo e disse o motivo" % onde)

    print("")
    for f in falhas:
        print("FALHA: %s" % f)
    print("%d afirmacao(oes), %d falha(s)." % (afirmacoes, len(falhas)))
    print("APROVADO" if not falhas else "REPROVADO")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
