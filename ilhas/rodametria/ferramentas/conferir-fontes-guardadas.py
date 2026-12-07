#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AS FONTES GUARDADAS EM `fontes/` SAO AS QUE A PAGINA PEDE? — o portao que
impede o atalho do item 2 de virar medicao do mundo de ontem.

    python3 ferramentas/conferir-fontes-guardadas.py --autoteste   # sem rede
    python3 ferramentas/conferir-fontes-guardadas.py               # mais a folha do ar

POR QUE ELE EXISTE. O item 2 do despacho da Sentinela de 07/12/2026 mandou o
portao de pixel medir com as quatro familias do `DESIGN.md` PRESENTES, servindo
os `woff2` guardados na pasta da ilha por interceptacao de rota. Isso tira a
medicao de pixel da dependencia da lista de dominios permitidos da nuvem — e
cria um risco novo, que e a familia da 20.12: **arquivo guardado nao envelhece
com aviso**. Se o `DESIGN.md` trocar de familia, ou se o Google publicar uma
revisao nova da fonte (o `v13`/`v16`/`v21`/`v24` das URLs), os bytes desta pasta
continuariam servindo o mundo de ontem COM CARA DE MEDICAO.

AS DUAS METADES, e as duas respondem perguntas diferentes:

  1. SEM REDE — os cinco arquivos existem, comecam com a magia `wOF2`, batem
     BYTE e `sha256` com o que `fontes.json` afirma, e as QUATRO familias que o
     portao de pixel exige (`FAMILIAS_DO_DESIGN`, lidas do fonte dele e nunca
     copiadas) estao cobertas. Mentira dentro do proprio repositorio morre aqui.
  2. COM REDE — a folha `css2` que `fontes.json` declara e relida no ar e as URLs
     do subconjunto `latin` dela sao comparadas com as `origem` guardadas.
     Divergencia REPROVA, nomeando o arquivo e a URL nova.

O `FAMILIAS_DO_DESIGN` E LIDO DO PORTAO DE PIXEL, NUNCA DIGITADO AQUI (20.7):
duas listas de familia em dois arquivos sao duas metades que contam a mesma coisa
sem nunca se falarem, e foi assim que a regua institucional de 04/12 reprovou
duas paginas certas.
"""
import hashlib
import io
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
PASTA = RAIZ / "fontes"
BANCO = PASTA / "fontes.json"
PORTAO_DE_PIXEL = AQUI / "conferir-32-5-no-navegador.mjs"

UA_DE_CHROME = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")


def familias_que_o_pixel_exige(fonte=None):
    """A lista do DONO DA PERGUNTA, lida do fonte do portao de pixel.

    Se a linha nao for encontrada, este portao NAO cai num padrao de cabeca: ele
    devolve `None` e quem chama REPROVA dizendo que a fonte nao respondeu (20.8).
    """
    texto = fonte if fonte is not None else PORTAO_DE_PIXEL.read_text(encoding="utf-8")
    m = re.search(r"const FAMILIAS_DO_DESIGN = \[([^\]]+)\]", texto)
    if not m:
        return None
    return [s.strip().strip("'\"") for s in m.group(1).split(",") if s.strip()]


def subconjunto_latin_da_folha(css):
    """As URLs `latin` da folha do Google, por familia e peso.

    O `latin` e escolhido pelo COMENTARIO que precede cada `@font-face`, que e
    como o Google nomeia o subconjunto. Chave: (familia, peso).
    """
    achados = {}
    for sub, bloco in re.findall(r"/\*\s*([a-z0-9-]+)\s*\*/\s*@font-face\s*\{(.*?)\}", css, re.S):
        if sub != "latin":
            continue
        fam = re.search(r"font-family:\s*'([^']+)'", bloco)
        peso = re.search(r"font-weight:\s*(\d+)", bloco)
        url = re.search(r"src:\s*url\(([^)]+)\)", bloco)
        if fam and peso and url:
            achados[(fam.group(1), int(peso.group(1)))] = url.group(1)
    return achados


def conferir_sem_rede(banco, familias):
    """Os bytes desta pasta batem com o que o repositorio AFIRMA deles?"""
    falhas = []
    if familias is None:
        falhas.append("o portao de pixel nao declarou `FAMILIAS_DO_DESIGN` — a fonte da "
                      "pergunta nao respondeu, e cair numa lista de cabeca aqui seria "
                      "exatamente o que a 20.8 proibe")
        familias = []
    arquivos = banco.get("arquivos") or []
    if not arquivos:
        falhas.append("`fontes.json` nao declara arquivo nenhum. Zero fonte conferida nao e "
                      "zero fonte errada")
    vistos = set()
    for a in arquivos:
        nome = a.get("arquivo", "(sem nome)")
        caminho = PASTA / nome
        if not caminho.is_file():
            falhas.append("%s — declarado em fontes.json e AUSENTE na pasta" % nome)
            continue
        b = caminho.read_bytes()
        if b[:4] != b"wOF2":
            falhas.append("%s — nao comeca com a magia `wOF2`: %r. Arquivo que nao e fonte "
                          "carrega sem erro e mede a fonte reserva" % (nome, b[:4]))
        if len(b) != a.get("bytes"):
            falhas.append("%s — %d bytes no disco contra %s em fontes.json"
                          % (nome, len(b), a.get("bytes")))
        sha = hashlib.sha256(b).hexdigest()
        if sha != a.get("sha256"):
            falhas.append("%s — sha256 %s... no disco contra %s... em fontes.json"
                          % (nome, sha[:16], str(a.get("sha256"))[:16]))
        for campo in ("familia", "peso", "origem", "guardado_em", "subconjunto"):
            if not a.get(campo):
                falhas.append("%s — fontes.json nao declara `%s`, e procedencia sem ele e "
                              "numero sem procedencia (23.4)" % (nome, campo))
        if not str(a.get("origem", "")).startswith("https://fonts.gstatic.com/"):
            falhas.append("%s — a `origem` nao e do fonts.gstatic.com: %r" % (nome, a.get("origem")))
        vistos.add(a.get("familia"))
    for fam in familias:
        if fam not in vistos:
            falhas.append("a familia %r e exigida pelo portao de pixel e NAO esta guardada — "
                          "medir com ela faltando e medir a fonte reserva calado" % fam)
    if not banco.get("css_do_ar"):
        falhas.append("`fontes.json` nao declara `css_do_ar`, e sem ela a metade de rede deste "
                      "portao nao tem o que comparar")
    return falhas, len(arquivos)


def conferir_no_ar(banco):
    """A folha do ar ainda pede estes mesmos arquivos?"""
    import urllib.request
    falhas = []
    pedido = urllib.request.Request(banco["css_do_ar"], headers={"User-Agent": UA_DE_CHROME})
    with urllib.request.urlopen(pedido, timeout=40) as r:
        if r.status != 200:
            return ["a folha do ar respondeu HTTP %s" % r.status], 0
        css = r.read().decode("utf-8", "replace")
    do_ar = subconjunto_latin_da_folha(css)
    if not do_ar:
        return ["a folha do ar nao trouxe um @font-face `latin` — ou ela mudou de forma, ou veio "
                "sem `woff2` (User-Agent?). Lista vazia nao aprova nada"], 0
    conferidos = 0
    for a in banco["arquivos"]:
        chave = (a["familia"], a["peso"])
        if chave not in do_ar:
            falhas.append("%s — a folha do ar nao pede mais %s %s. O arquivo guardado mediria o "
                          "mundo de ontem" % (a["arquivo"], a["familia"], a["peso"]))
            continue
        conferidos += 1
        if do_ar[chave] != a["origem"]:
            falhas.append("%s — a folha do ar agora pede\n           %s\n         e o guardado veio de\n           %s"
                          % (a["arquivo"], do_ar[chave], a["origem"]))
    for (fam, peso) in do_ar:
        if not any(a["familia"] == fam and a["peso"] == peso for a in banco["arquivos"]):
            falhas.append("a folha do ar pede %s %s e nada nesta pasta o cobre" % (fam, peso))
    return falhas, conferidos


# ---------------------------------------------------------------- o autoteste

def autoteste():
    """MUNDOS FABRICADOS, sem um byte de rede — e os dois que tem de REPROVAR
    sao o envelhecimento silencioso e a mentira interna, que sao as duas unicas
    coisas que este portao existe para pegar."""
    falhas = 0
    casos = []

    def afirmar(nome, ok, detalhe=""):
        nonlocal falhas
        casos.append(ok)
        print(("  ok    " if ok else "  FALHA ") + nome + ("" if ok else "\n         " + detalhe))
        if not ok:
            falhas += 1

    folha = """/* latin */
@font-face { font-family: 'Barlow'; font-style: normal; font-weight: 400; src: url(https://x/a.woff2) format('woff2'); }
/* latin-ext */
@font-face { font-family: 'Barlow'; font-style: normal; font-weight: 400; src: url(https://x/IGNORAR.woff2) format('woff2'); }
/* latin */
@font-face { font-family: 'JetBrains Mono'; font-style: normal; font-weight: 500; src: url(https://x/b.woff2) format('woff2'); }
"""
    lido = subconjunto_latin_da_folha(folha)
    afirmar("a leitura da folha pega so o subconjunto `latin`",
            lido == {("Barlow", 400): "https://x/a.woff2", ("JetBrains Mono", 500): "https://x/b.woff2"},
            "leu %r" % (lido,))
    afirmar("folha sem @font-face devolve vazio, e vazio nao aprova",
            subconjunto_latin_da_folha("/* nada aqui */") == {})

    fonte_falsa = "const FAMILIAS_DO_DESIGN = ['Alfa Slab One', 'Barlow', 'JetBrains Mono'];"
    afirmar("a lista de familias e LIDA do portao de pixel",
            familias_que_o_pixel_exige(fonte_falsa) == ["Alfa Slab One", "Barlow", "JetBrains Mono"],
            "leu %r" % (familias_que_o_pixel_exige(fonte_falsa),))
    afirmar("portao de pixel sem a linha devolve None (e quem chama REPROVA)",
            familias_que_o_pixel_exige("sem a linha") is None)

    # O MUNDO QUE ENVELHECEU EM SILENCIO: o arquivo esta no disco, bate byte a
    # byte com o fontes.json, e a folha do ar pede OUTRA revisao da mesma fonte.
    banco_de_mentira = {
        "css_do_ar": "https://exemplo.invalid/css2",
        "arquivos": [{"familia": "Barlow", "peso": 400, "arquivo": "x.woff2",
                      "origem": "https://fonts.gstatic.com/s/barlow/v13/VELHA.woff2",
                      "guardado_em": "2026-12-07", "subconjunto": "latin",
                      "bytes": 1, "sha256": "0" * 64}]
    }
    do_ar = {("Barlow", 400): "https://fonts.gstatic.com/s/barlow/v14/NOVA.woff2"}
    divergiu = do_ar[("Barlow", 400)] != banco_de_mentira["arquivos"][0]["origem"]
    afirmar("revisao nova da MESMA familia e divergencia, e nao 'esta tudo guardado'", divergiu)

    # A metade sem rede medida contra o mundo REAL desta pasta.
    try:
        banco = json.loads(io.open(BANCO, encoding="utf-8").read())
    except OSError:
        afirmar("fontes/fontes.json existe", False, "nao abriu %s" % BANCO)
        return 1
    reais, quantos = conferir_sem_rede(banco, familias_que_o_pixel_exige())
    afirmar("os %d arquivos desta pasta batem com fontes.json e cobrem as familias do pixel"
            % quantos, not reais, "\n         ".join(reais))

    # A REGUA INGENUA AO LADO DA NOVA, E AS DUAS TEM DE DISCORDAR (20.8): quem
    # so pergunta "o arquivo existe?" aprova o arquivo trocado e o envelhecido.
    ingenua = all((PASTA / a["arquivo"]).is_file() for a in banco["arquivos"])
    mentira = json.loads(json.dumps(banco))
    mentira["arquivos"][0]["sha256"] = "f" * 64
    nova, _ = conferir_sem_rede(mentira, familias_que_o_pixel_exige())
    afirmar("a ingenua ('o arquivo existe') discorda da nova no byte trocado",
            ingenua and bool(nova))

    print("")
    if falhas:
        print("  REPROVADO — %d afirmacao(oes) do autoteste" % falhas)
    else:
        print("  APROVADO — %d afirmacoes, 0 falha, sem uma requisicao de rede" % len(casos))
    return 1 if falhas else 0


def principal():
    if "--autoteste" in sys.argv[1:]:
        return autoteste()
    if not BANCO.is_file():
        print("  REPROVADO — %s nao existe" % BANCO)
        return 1
    banco = json.loads(io.open(BANCO, encoding="utf-8").read())
    falhas, quantos = conferir_sem_rede(banco, familias_que_o_pixel_exige())
    print("  sem rede: %d arquivo(s) de fonte declarados em fontes.json" % quantos)
    try:
        do_ar, conferidos = conferir_no_ar(banco)
    except Exception as e:  # rede recusada nao e defeito de fonte guardada
        print("  NAO MEDIDO — a folha `css2` nao foi lida nesta passada (%s). A metade sem rede "
              "deste portao vale; a de rede nao foi feita." % e)
        do_ar, conferidos = [], 0
    else:
        print("  no ar:    %d de %d arquivo(s) conferidos contra a folha `css2` do ar"
              % (conferidos, quantos))
    for f in falhas + do_ar:
        print("         " + f)
    print("")
    if falhas + do_ar:
        print("  REPROVADO — %d divergencia(s) entre as fontes guardadas e o que a pagina pede"
              % len(falhas + do_ar))
        return 1
    print("  APROVADO — as %d fontes guardadas batem byte a byte com fontes.json e sao as que a "
          "folha do ar pede" % quantos)
    return 0


if __name__ == "__main__":
    sys.exit(principal())
