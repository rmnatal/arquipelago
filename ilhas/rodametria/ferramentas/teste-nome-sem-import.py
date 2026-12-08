#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Alguma ferramenta desta ilha usa um nome que NAO EXISTE no arquivo? (sem rede)

    python3 ferramentas/teste-nome-sem-import.py
    python3 ferramentas/teste-nome-sem-import.py --caso    # so a prova do proprio ramo

POR QUE ELE EXISTE, E O DEFEITO QUE O PAGOU ESTAVA NO AR
========================================================
Medido em 08/12/2026 as 13h2xZ pela Fundacao. `ferramentas/coletar-oferta.py` —
a ferramenta que RELE a loja para os registros de `dados/veiculos.json`, e com
ela o preco, a foto e o `url_produto` dos cartoes das ferramentas — morria na
PRIMEIRA linha de trabalho:

    NameError: name 'os' is not defined.  Did you forget to import 'os'?

A funcao `_nomes()` usa `os.path` e o arquivo nunca importou `os`. Ela so e
chamada no caminho VIVO (`trabalhar()`), nunca no `--conferir` — e e o
`--conferir` que a bancada roda. Logo a bancada imprimia, em toda passada:

    ok      coletar-oferta.py --conferir

com 84 afirmacoes APROVADAS, sobre uma ferramenta que nao conseguia dar um
passo. **A classe e a da 20.8, que esta ilha ja pagou varias vezes: o portao
responde, e a resposta nao e sobre o que se perguntou.**

E O CUSTO ESTAVA NA TELA, com URL e data (31.2)
-----------------------------------------------
`https://rodametria.com.br/autonomia-patinete-eletrico/`, lida as 13h2xZ de
08/12/2026 no HTML servido, publicava:

    "Honeywhale M2 MAX ... R$ 2.299,00 na Shopee, lido em 04/11/2026"

**34 dias** de preco, contra o teto de **7** que o `teste-cadencia-de-recoleta.py`
cobra do banco de anuncios — e tres horas antes, nesta mesma ilha, a recoleta da
`patinete-eletrico` achou dois precos de 4 dias divergindo **54,0%** e **51,3%**
da loja. O preco da F2 nao era remediavel por ninguem: a unica ferramenta que o
rele estava morta, e nenhuma regua perguntava por ela.

O QUE ELE FAZ, E A FRONTEIRA DELE
=================================
Le cada `.py` de `ferramentas/` e de `regras/` com o `ast` e procura nome CARREGADO
que nao esteja em lugar nenhum: nem importado, nem atribuido, nem parametro, nem
embutido do Python. **Nao executa nada** e nao chama rede — e por isso alcanca o
caminho que o `--conferir` nao alcanca.

A FRONTEIRA, dita para ninguem ler o verde dele como maior do que e: ele le
**`.py`, e so**. Os `.mjs` e os `.php` desta pasta ficam fora, e o motivo nao e
preguica: a classe de defeito que ele pega e "caminho VIVO que portao nenhum
exercita", e nesta ilha os caminhos vivos sao todos de Python — os `.php` sao
portoes que rodam inteiros e os `.mjs` tem `--autoteste` na bancada. No dia em
que houver um escritor em outra linguagem, a regua dele se escreve e esta frase
se corrige.

Ele e DELIBERADAMENTE PERMISSIVO onde o escopo e ambiguo (nome de corpo de classe
visto como visivel no metodo, `import *` tratado como "nao medido e dito"), porque
portao que reprova o que esta certo e portao que alguem passa a ignorar — a 20.5 ja
escreveu esse custo. O que ele promete e o outro lado: **nome que nao existe em
NENHUM escopo do arquivo e falha**, e foi assim que o `os` apareceu.

E ELE SE PROVA ANTES DE JULGAR
==============================
`--caso` roda a regua sobre o codigo que ESTAVA no ar em 08/12/2026 — a `_nomes()`
sem `import os` — e exige REPROVACAO, e sobre a versao consertada, e exige
aprovacao. Portao que nao reprova o defeito que o fez nascer e portao inerte, e a
bancada desta ilha chama inerte por esse nome.

E A PROVA DIZ "COBRADO" E NAO "REPROVADO" DE PROPOSITO: a bancada le
`\bREPROVADO\b` em QUALQUER linha da saida como o veredito do portao
(`veredito_do_texto`, em `bancada.py`), entao narrar a prova com essa palavra
faria o portao sair INERTE — texto reprovando e codigo de saida zero. A palavra
e so a narracao; o veredito continua sendo a ultima linha.
"""
import argparse
import ast
import builtins
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
PASTAS = ("ferramentas", "regras")

EMBUTIDOS = set(dir(builtins)) | {"__file__", "__name__", "__doc__", "__spec__",
                                  "__loader__", "__package__", "__builtins__", "__debug__"}


def _alvos(no):
    """Os nomes que um alvo de atribuicao amarra (tupla, lista, estrela, tudo)."""
    if isinstance(no, ast.Name):
        return [no.id]
    if isinstance(no, (ast.Tuple, ast.List)):
        fora = []
        for e in no.elts:
            fora += _alvos(e)
        return fora
    if isinstance(no, ast.Starred):
        return _alvos(no.value)
    return []   # Attribute e Subscript nao amarram nome novo


class Escopo:
    """Os nomes amarrados num corpo, sem descer para funcoes de dentro."""

    def __init__(self):
        self.nomes = set()
        self.tem_estrela = False

    def amarrar(self, nome):
        if nome:
            self.nomes.add(nome)


def _amarrados(corpo, incluir_defs=True):
    """Varre UM corpo (modulo ou funcao) e devolve o Escopo dele.

    Nao desce para o corpo de funcoes e classes internas: o nome DELAS e amarrado
    aqui, o conteudo e outro escopo.
    """
    esc = Escopo()

    def anda(nos, raiz=False):
        for no in nos:
            if isinstance(no, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                if incluir_defs:
                    esc.amarrar(no.name)
                continue                      # corpo dela e outro escopo
            if isinstance(no, ast.Import):
                for a in no.names:
                    esc.amarrar(a.asname or a.name.split(".")[0])
                continue
            if isinstance(no, ast.ImportFrom):
                for a in no.names:
                    if a.name == "*":
                        esc.tem_estrela = True
                    else:
                        esc.amarrar(a.asname or a.name)
                continue
            if isinstance(no, (ast.Assign, ast.AugAssign, ast.AnnAssign)):
                alvos = no.targets if isinstance(no, ast.Assign) else [no.target]
                for t in alvos:
                    for n in _alvos(t):
                        esc.amarrar(n)
            if isinstance(no, (ast.Global, ast.Nonlocal)):
                for n in no.names:
                    esc.amarrar(n)
            if isinstance(no, (ast.For, ast.AsyncFor)):
                for n in _alvos(no.target):
                    esc.amarrar(n)
            if isinstance(no, (ast.With, ast.AsyncWith)):
                for it in no.items:
                    if it.optional_vars is not None:
                        for n in _alvos(it.optional_vars):
                            esc.amarrar(n)
            if isinstance(no, ast.ExceptHandler) and no.name:
                esc.amarrar(no.name)
            if isinstance(no, ast.NamedExpr) and isinstance(no.target, ast.Name):
                esc.amarrar(no.target.id)
            # walrus, for e with escondidos dentro de expressoes e compreensoes
            for dentro in ast.iter_child_nodes(no):
                if isinstance(dentro, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                    if incluir_defs:
                        esc.amarrar(dentro.name)
                    continue
                anda([dentro])

    anda(corpo, raiz=True)
    return esc


def _param_nomes(args):
    nomes = []
    for a in list(args.posonlyargs) + list(args.args) + list(args.kwonlyargs):
        nomes.append(a.arg)
    if args.vararg:
        nomes.append(args.vararg.arg)
    if args.kwarg:
        nomes.append(args.kwarg.arg)
    return nomes


def _compreensao_nomes(no):
    """Os nomes que as compreensoes DENTRO deste no amarram."""
    nomes = []
    for d in ast.walk(no):
        if isinstance(d, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)):
            for g in d.generators:
                nomes += _alvos(g.target)
        if isinstance(d, ast.Lambda):
            nomes += _param_nomes(d.args)
        if isinstance(d, ast.NamedExpr) and isinstance(d.target, ast.Name):
            nomes.append(d.target.id)
    return nomes


def medir_fonte(texto, rotulo):
    """Devolve (achados, afirmacoes, nao_medido_por_estrela)."""
    arvore = ast.parse(texto, filename=rotulo)
    global_ = _amarrados(arvore.body)
    if global_.tem_estrela:
        return [], 1, True

    achados = []
    afirmacoes = 0

    def visitar(no, visiveis):
        """`no` e uma funcao/classe; `visiveis` e o que ela ve de fora."""
        nonlocal afirmacoes
        if isinstance(no, ast.ClassDef):
            # corpo de classe: nome dele NAO alcanca os metodos no Python, mas aqui
            # ele alcanca de proposito (permissivo onde o escopo e ambiguo).
            interno = _amarrados(no.body)
            aqui = visiveis | interno.nomes
            for d in no.body:
                if isinstance(d, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                    visitar(d, aqui)
            cobrar(no.body, aqui, no.name)
            return

        interno = _amarrados(no.body)
        aqui = (visiveis | interno.nomes | set(_param_nomes(no.args))
                | set(_compreensao_nomes(no)))
        for d in no.body:
            if isinstance(d, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                visitar(d, aqui)
        cobrar(no.body, aqui, no.name)

    def cobrar(corpo, visiveis, dono):
        """Todo Name CARREGADO no corpo, sem descer para funcoes internas."""
        nonlocal afirmacoes
        pilha = list(corpo)
        while pilha:
            no = pilha.pop()
            if isinstance(no, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                continue
            if isinstance(no, ast.Name) and isinstance(no.ctx, ast.Load):
                afirmacoes += 1
                if no.id not in visiveis and no.id not in EMBUTIDOS:
                    achados.append((no.lineno, dono, no.id))
            pilha.extend(ast.iter_child_nodes(no))

    visiveis0 = global_.nomes | set(_compreensao_nomes(arvore))
    for d in arvore.body:
        if isinstance(d, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            visitar(d, visiveis0)
    cobrar(arvore.body, visiveis0, "(modulo)")
    return achados, afirmacoes, False


# ---------------------------------------------------------------------------
# A PROVA DO PROPRIO RAMO — o codigo que ESTAVA no ar em 08/12/2026
# ---------------------------------------------------------------------------
CASO_DOENTE = '''
import argparse
import importlib.util


def _nomes():
    caminho = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                           "regras", "nomes.py")
    spec = importlib.util.spec_from_file_location("nomes", caminho)
    return importlib.util.module_from_spec(spec)
'''

CASO_SAO = CASO_DOENTE.replace("import importlib.util\n",
                               "import importlib.util\nimport os\n")

CASO_PERMISSIVO = '''
from pathlib import Path
import json


class Coisa:
    TETO = 7

    def mede(self, valores):
        [x for x in valores if x]
        with open("a") as f:
            pass
        try:
            json.loads(f.read())
        except ValueError as e:
            print(e, self.TETO, Path("."))
        for i, (a, b) in enumerate(valores):
            print(i, a, b)
        g = lambda z: z + 1
        return g(1)
'''


def prova():
    """Reprova o caso doente, aprova o sao, e nao reprova o permissivo."""
    falhas = []
    afirmacoes = 0

    achados, _, _ = medir_fonte(CASO_DOENTE, "<caso doente>")
    afirmacoes += 1
    nomes = sorted({n for _, _, n in achados})
    if nomes != ["os"]:
        falhas.append("a regua NAO reprovou o caso que a pagou: esperava achar so %r e "
                      "achou %r. Portao que nao pega o defeito que o criou e inerte."
                      % (["os"], nomes))
    else:
        print("  . caso doente (coletar-oferta.py de 08/12, sem `import os`): COBRADO, "
              "achou `os` na linha %d" % achados[0][0])

    achados, _, _ = medir_fonte(CASO_SAO, "<caso sao>")
    afirmacoes += 1
    if achados:
        falhas.append("a regua reprovou o caso CONSERTADO: %r. Ela cobraria o conserto "
                      "para sempre." % (achados,))
    else:
        print("  . caso consertado (com `import os`): APROVADO, zero achado")

    achados, _, _ = medir_fonte(CASO_PERMISSIVO, "<caso permissivo>")
    afirmacoes += 1
    if achados:
        falhas.append("a regua reprovou escopo LEGITIMO (compreensao, `with as`, "
                      "`except as`, tupla de `for`, lambda, atributo de classe): %r"
                      % (achados,))
    else:
        print("  . caso de escopo legitimo (compreensao, `with as`, `except as`, tupla "
              "de `for`, lambda, atributo de classe): APROVADO, zero achado")

    return afirmacoes, falhas


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--caso", action="store_true", help="so a prova do proprio ramo")
    args = p.parse_args()

    print("PORTAO DO NOME SEM IMPORT — RODAMETRIA (sem rede)")
    afirmacoes, falhas = prova()
    if args.caso:
        print()
        print("%d afirmacao(oes) de prova, %d falha(s)." % (afirmacoes, len(falhas)))
        for f in falhas:
            print("  FALHA: %s" % f)
        print("APROVADO" if not falhas else "REPROVADO")
        return 1 if falhas else 0

    if falhas:
        # A prova vem ANTES do julgamento: regua que nao se prova nao julga ninguem.
        print()
        for f in falhas:
            print("  FALHA: %s" % f)
        print("REPROVADO: a propria regua nao passou na prova — nada foi medido.")
        return 1

    arquivos = []
    for pasta in PASTAS:
        d = RAIZ / pasta
        if d.is_dir():
            arquivos += sorted(x for x in d.glob("*.py") if x.is_file())

    print()
    nao_medidos = []
    for f in arquivos:
        rotulo = "%s/%s" % (f.parent.name, f.name)
        try:
            achados, n, estrela = medir_fonte(f.read_text(encoding="utf-8"), rotulo)
        except SyntaxError as e:
            falhas.append("%s nao e Python valido (linha %s): %s — ferramenta que nao "
                          "compila nao roda, e a bancada nao ve isso no `--conferir`"
                          % (rotulo, e.lineno, e.msg))
            continue
        afirmacoes += n
        if estrela:
            nao_medidos.append(rotulo)
            continue
        for linha, dono, nome in sorted(set(achados)):
            falhas.append(
                "%s:%d usa `%s` dentro de `%s` e esse nome nao esta em escopo nenhum do "
                "arquivo: nao e importado, nao e atribuido, nao e parametro e nao e "
                "embutido. Ou falta o `import`, ou o nome esta errado. Foi exatamente "
                "assim que `coletar-oferta.py` morria em 08/12/2026 com a bancada verde"
                % (rotulo, linha, nome, dono))

    print("  %d arquivo(s) de ferramentas/ e regras/ lidos, %d nome(s) carregado(s) "
          "conferido(s)." % (len(arquivos), afirmacoes))
    for r in nao_medidos:
        print("  ! %s tem `import *`: NAO MEDIDO, e dito em vez de aprovado por omissao"
              % r)

    print()
    print("%d afirmacao(oes), %d falha(s)." % (afirmacoes, len(falhas)))
    for f in falhas:
        print("  FALHA: %s" % f)
    print("APROVADO" if not falhas else "REPROVADO")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
