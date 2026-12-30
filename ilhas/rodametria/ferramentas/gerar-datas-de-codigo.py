#!/usr/bin/env python3
"""
A DATA DO CODIGO DE CADA PAGINA, DO MANIFEST PARA O AR — a segunda metade do
item 2 do despacho da ronda de 23/11/2026.

    python3 ferramentas/gerar-datas-de-codigo.py            # escreve
    python3 ferramentas/gerar-datas-de-codigo.py --conferir  # nao escreve; falha se divergir

O QUE ESTE ARQUIVO EXISTE PARA RESOLVER
=======================================

O despacho pedia *"o portao de ar cobrando, por URL, que ela nao seja mais
antiga que a revisao do `manifest.json` que a desembarcou"*. A execucao da tarde
de 23/11 fechou a primeira metade — a data de uma pagina e a MAIS RECENTE entre
as datas de tudo de que ela e feita — e escreveu pela 18.3 por que a segunda nao
cabia, em tres alineas:

  (a) o `mudou_em` por item do manifest: FEITO em `atualizar-manifest.py`;
  (b) declarar qual item renderiza qual pagina: FEITO no campo `renderiza` de
      cada item de `snippets`;
  (c) **o campo viajar ate o ar** — e era esta a alinea sem caminho obvio, porque
      a casca NAO le o `manifest.json`: ela le as options que o Sync grava, e o
      Sync so grava item de dado com `publicar: true`.

Este gerador E o caminho da alinea (c): ele compila o manifest em UM arquivo de
dado publicavel, `dados/datas-de-codigo.json`, que o Sync leva a option
`rodametria_dados_datas-de-codigo` e a casca le como le qualquer outro banco.
Dado que o snippet le e dado com `publicar: true` — entao a data do codigo passa
a ser dado.

TRES DECISOES QUE O ARQUIVO CARREGA, E O MOTIVO DE CADA UMA
===========================================================

1. **NADA DE "HOJE" AQUI DENTRO.** O arquivo e funcao PURA do manifest: mesmos
   `mudou_em`, mesmo byte. Se ele estampasse a data da geracao, o `sha256` dele
   trocaria todo dia, a revisao subiria por nada e o proprio `mudou_em` dele
   mentiria sobre o que mudou. Portao que reclama todo dia e portao que alguem
   desliga (20.5).

2. **A UNIAO DOS `renderiza` TEM DE SER EXATAMENTE OS SLUGS QUE A ILHA SERVE.**
   O `renderiza` e declaracao humana, e declaracao humana envelhece. Entao ela
   nao e aceita: e COBRADA. Os slugs de verdade saem das MESMAS fontes de que o
   site sai — `inicio` da casca, os das ferramentas das constantes dos snippets,
   os de produto da vitrine (inclusive a filha DEGRADADA, que e justamente a que
   some de toda lista) e os quatro da 16.1 de `paginas-institucionais.json`.
   Slug sem item que o renderize REPROVA, e item que declara slug inexistente
   REPROVA. Pagina nova obriga a declaracao a crescer no mesmo dia — ruidosamente,
   que e o contrario de envelhecer calada.

3. **`mudou_em: null` NAO VIRA DATA.** `null` e "o git deste clone nao soube
   semear", nunca "nao mudou nunca". Item assim nao contribui data nenhuma, e a
   pagina dele sai com `codigo_nao_sabido: true` para quem ler no ar saber que
   ali nao ha medicao em vez de ler ausencia como aprovacao.

O GRAO DA DATA DO CODIGO — A ESCOLHA, A CAUSA E O CUSTO (18/12/2026)
====================================================================

O despacho NORMAL de 17/12/2026 mediu o custo do grao que este arquivo tinha ate
aqui e pediu a escolha por escrito. **O numero, lido no proprio
`datas-de-codigo.json` antes e depois do commit `b81f2cc`:** aquela passada mudou
UM snippet — a casca — e com ele **7 das 12 paginas trocaram de data de codigo**.
**Uma** mudou de verdade (a home, cujo filtro de data foi reescrito); as outras
**seis** foram ao ar declarando ao Google que mudaram naquele dia, e o unico byte
delas que mudou foi o `dateModified` que diz isso. E circular: a pagina mudou
porque declarou que mudou.

**A ESCOLHA E A (a) — GRAO FINO, POR FATIA DE CODIGO.** O despacho oferecia
**(a)** recortar o snippet por pagina e **(b)** aceitar o grao do arquivo e dizer
o custo. A causa da escolha, em duas linhas:

  1. **A (b) faz o sinal degenerar para uma constante.** A casca desta ilha muda
     quase toda execucao. Com a data por arquivo, toda pagina diz "mudei hoje"
     toda semana — e sinal que e sempre "hoje" nao carrega informacao nenhuma,
     numa ilha cujo produto E o frescor do preco.
  2. **A (a) e a forma que esta ilha ja usa um grao abaixo, no dado.** Em 17/12 a
     data da HOME deixou de sair do selo do banco inteiro e passou a sair da FATIA
     de quatro numeros de que ela e feita (`fatias_mudaram_em`, em `gerar-f2.py`).
     Aqui e a mesma frase no codigo.

**O CUSTO, dito inteiro, porque o despacho o nomeou e ele e real:** recorte errado
publica data VELHA numa pagina que mudou, que e o defeito que a 20.15 existe para
impedir. O que o segura esta em `regras/fatias_de_codigo.py` e e medido, nao
prometido: codigo NAO marcado continua sendo compartilhado (o padrao devolve o
comportamento antigo), identificador definido dentro de uma fatia nao pode ser
citado fora dela (a regra do vazamento, que REPROVA), e fatia que pendura gancho
tem de conter a guarda do proprio slug. E o grao antigo nao foi apagado: item sem
`partes` cai em `grao: arquivo`, que e LIMITE SUPERIOR e vai dito na saida.

**O QUE A (a) CUSTA E QUE A (b) NAO CUSTARIA:** uma disciplina a mais para quem
editar snippet — marcar o que e de uma pagina so. Marca esquecida nao quebra nada
(vira compartilhado); marca ERRADA e o que o portao `teste-fatias-de-codigo.py`
cobra, nos dois lados.

O TERCEIRO CASO: CODIGO QUE NAO DESENHA PAGINA ALGUMA (30/12/2026)
==================================================================

O grao fino de 18/12 resolveu a divergencia ENTRE paginas e nao a categoria de
codigo que nao desenha pagina nenhuma. O despacho NORMAL de 29/12 mediu o custo:
o conserto da cura da porta daquela noite — gancho, contador, retrato de
`/casca`, encanamento puro — **moveu a data de codigo das 12 de 12 paginas**, e
em QUATRO delas isso chegou a tela (`/sobre/`, `/privacidade/`, `/contato/` e
`/divulgacao-de-afiliados/`, de 2026-12-08 para 2026-12-29, sem um byte de dado
nem de desenho ter mudado).

**A SAIDA ESCOLHIDA E A (a) DO DESPACHO — a fatia de nome reservado `nenhuma`**,
com a causa e o custo escritos em `regras/fatias_de_codigo.py`, que e onde a
marca mora. Aqui o que muda e uma linha: `nenhuma` nao e cobrada como slug.
**Ela nao vira data de pagina nenhuma** — `contribuicao_do_item` procura
`partes.get(slug)`, e `nenhuma` nunca e um slug servido.

E A `*` DA CASCA NAO E ATALHO: E O FATO
======================================

A casca e `escopo: global` e renderiza TODA pagina desta ilha — cabecalho, trilha,
menu, rodape, o `WebPage` do JSON-LD e os componentes do molde da secao 32. Entao
`renderiza: ["*"]` nela nao e uma lista preguicosa: e a unica declaracao
verdadeira. O custo esta dito na cara: **quando a casca muda, as 11 paginas
mudam**, e as 11 passam a publicar a data de hoje. Isso e verdade e nao
maquiagem — o HTML servido mudou mesmo. O que seria mentira e o contrario: a
pagina afirmar ao Google que nao mudou no dia em que o codigo que a desenha
mudou.
"""

import collections
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
ILHA = os.path.dirname(AQUI)
MANIFEST = os.path.join(ILHA, "manifest.json")
SAIDA = os.path.join(ILHA, "dados", "datas-de-codigo.json")

ID = "datas-de-codigo"

# O NOME RESERVADO DE `regras/fatias_de_codigo.py`: a fatia do codigo que nao
# desenha pagina alguma. Ele e repetido aqui de proposito como LITERAL e nao
# importado, porque este gerador nao carrega aquele modulo — e o portao
# `teste-fatias-de-codigo.py` cobra que os dois digam a mesma palavra.
FATIA_NENHUMA = "nenhuma"


def carregar(caminho):
    with open(caminho, encoding="utf-8") as f:
        return json.load(f, object_pairs_hook=collections.OrderedDict)


def constante(snippet, nome):
    """Le `define( 'NOME', 'valor' )` do PHP. Nunca copia o valor para ca."""
    with open(os.path.join(ILHA, "snippets", snippet), encoding="utf-8") as f:
        m = re.search(r"define\(\s*'" + nome + r"'\s*,\s*'([^']+)'\s*\)", f.read())
    return m.group(1) if m else None


def slugs_que_a_ilha_serve():
    """Os slugs REAIS, das mesmas fontes de que o site sai. (lista, problemas)"""
    problemas = []
    slugs = ["inicio"]          # a home, a unica pagina que a casca cria

    for snippet, nome in (("rodametria-f2.php", "RODAMETRIA_F2_SLUG"),
                          ("rodametria-f3.php", "RODAMETRIA_F3_SLUG"),
                          ("rodametria-produto.php", "RODAMETRIA_PRODUTO_SECAO")):
        v = constante(snippet, nome)
        if not v:
            problemas.append("nao achei a constante %s em snippets/%s — sem ela o slug "
                             "daquela pagina seria DERIVADO de cabeca, que e o defeito "
                             "do RODAMETRIA_INST_VERSAO" % (nome, snippet))
        else:
            slugs.append(v)

    vit = os.path.join(ILHA, "dados", "vitrine-de-produto.json")
    if os.path.exists(vit):
        v = carregar(vit)
        for grupo in ("paginas", "nao_nasceram"):
            for p in (v.get(grupo) or []):
                if p.get("id"):
                    slugs.append(p["id"])
    else:
        problemas.append("dados/vitrine-de-produto.json nao existe — as paginas de "
                         "produto nao puderam ser contadas")

    inst = os.path.join(ILHA, "dados", "paginas-institucionais.json")
    if os.path.exists(inst):
        for p in (carregar(inst).get("paginas") or []):
            if p.get("slug"):
                slugs.append(p["slug"])
    else:
        problemas.append("dados/paginas-institucionais.json nao existe — as quatro "
                         "paginas da 16.1 nao puderam ser contadas")

    # A QUARTA FONTE DE SLUG, e ela entrou em 04/12/2026 com a pagina `/para-lojas/`
    # (bloco 6b, o selo embutivel). ESTA LISTA DE FONTES E ESCRITA A MAO, e isso esta
    # dito aqui porque e a familia que esta fabrica mais paga: fonte nova que ninguem
    # acrescenta nao aparece em lugar nenhum, e o verde das outras ocupa o espaco do
    # que faltou. O que impede isso aqui e a trava de MAO DUPLA do proprio portao —
    # a uniao dos `renderiza` do manifest tem de ser EXATAMENTE esta lista —, e ela
    # funcionou: ela REPROVOU o manifest no minuto em que o snippet do selo declarou
    # `para-lojas` e esta funcao ainda nao sabia do arquivo.
    selo = os.path.join(ILHA, "dados", "widget.json")
    if os.path.exists(selo):
        for p in (carregar(selo).get("paginas") or []):
            if p.get("slug"):
                slugs.append(p["slug"])
    else:
        problemas.append("dados/widget.json nao existe — a pagina do selo nao pudo ser "
                         "contada, e o snippet rodametria-selo declara renderiza-la")

    repetidos = [s for s, n in collections.Counter(slugs).items() if n > 1]
    if repetidos:
        problemas.append("slug repetido nas fontes: %s" % ", ".join(sorted(repetidos)))

    return sorted(set(slugs)), problemas


def contribuicao_do_item(item, slug):
    """O que ESTE item contribui para a data DESTA pagina. (OrderedDict)

    O GRAO MUDOU EM 18/12/2026, E A CAUSA ESTA MEDIDA no despacho de 17/12 e no
    cabecalho de `regras/fatias_de_codigo.py`: a data saia do ARQUIVO inteiro
    do snippet, e com isso uma mudanca inteiramente da home moveu a data de SETE
    paginas — seis sem um byte de codigo alterado. Agora ela sai das PARTES:

      `compartilhado`  o codigo do item que desenha TODA pagina que ele renderiza.
      fatia `<slug>`   o codigo marcado no PHP como exclusivo daquela pagina.

    A contribuicao e o MAXIMO entre o compartilhado e a fatia desta pagina, e o
    campo `grao` diz de onde ela veio — `fatia` quando a fatia venceu,
    `compartilhado` quando o compartilhado venceu, e `arquivo` quando o item nao
    tem `partes` (ilha nova, snippet novo, ou o `php` ausente do ambiente). O
    `arquivo` nao e erro: e o grao antigo, que continua correto como LIMITE
    SUPERIOR e vai dito em vez de parecer medicao.
    """
    partes = item.get("partes") or None
    linha = collections.OrderedDict((("id", item["id"]), ("versao", item.get("versao"))))
    if not partes:
        linha["mudou_em"] = item.get("mudou_em")
        linha["grao"] = "arquivo"
        return linha
    candidatas = []
    compartilhado = (partes.get("compartilhado") or {}).get("mudou_em")
    if compartilhado:
        candidatas.append(("compartilhado", compartilhado))
    da_fatia = (partes.get(slug) or {}).get("mudou_em")
    if da_fatia:
        candidatas.append(("fatia", da_fatia))
    if not candidatas:
        linha["mudou_em"] = None
        linha["grao"] = "fatia" if slug in partes else "compartilhado"
        return linha
    grao, data = max(candidatas, key=lambda c: c[1])
    linha["mudou_em"] = data
    linha["grao"] = grao
    return linha


def compilar(manifest, slugs_reais):
    """(dado, problemas). `dado` e None quando ha problema que o invalida."""
    problemas = []
    itens = manifest.get("snippets") or []

    por_slug = collections.OrderedDict((s, []) for s in slugs_reais)
    for item in itens:
        decl = item.get("renderiza")
        if decl is None:
            problemas.append("snippets:%s nao declara `renderiza` — sem isso o "
                             "`mudou_em` dele nao alcanca URL nenhuma (alinea (b) "
                             "do despacho de 23/11)" % item["id"])
            continue
        if not isinstance(decl, list) or not decl:
            problemas.append("snippets:%s declara `renderiza` que nao e lista com ao "
                             "menos um slug" % item["id"])
            continue
        alvos = slugs_reais if decl == ["*"] else decl
        if "*" in decl and decl != ["*"]:
            problemas.append("snippets:%s mistura `*` com slug nomeado, e `*` ja quer "
                             "dizer todas — a declaracao fica ambigua" % item["id"])
            continue

        # AS FATIAS SAO COBRADAS CONTRA AS DUAS PONTAS (18/12/2026): o nome de uma
        # fatia e um slug que a ilha SERVE e que ESTE item renderiza. Marca com nome
        # de pagina que nao existe, ou que aquele snippet nao desenha, nao data nada
        # e some calada — e marca que some calada e a (a) virando a (b) sem aviso.
        for nome in (item.get("partes") or {}):
            if nome == "compartilhado":
                continue
            # A FATIA RESERVADA `nenhuma` (30/12/2026) NAO E SLUG E NAO TEM DE SER:
            # ela e o balde do codigo que nao desenha pagina alguma, e a cobranca de
            # "o nome da fatia e um slug que este item renderiza" a REPROVARIA. Ela
            # tambem nao entra no `max()` da contribuicao, porque `partes.get(slug)`
            # nunca casa com ela — e e por nao casar que ela nao data nada.
            if nome == FATIA_NENHUMA:
                continue
            if nome not in slugs_reais:
                problemas.append("snippets:%s marca a fatia %r e esse slug nao esta "
                                 "entre os %d que a ilha serve"
                                 % (item["id"], nome, len(slugs_reais)))
            elif nome not in alvos:
                problemas.append("snippets:%s marca a fatia %r e nao declara renderizar "
                                 "essa pagina (`renderiza`: %s)"
                                 % (item["id"], nome, decl))

        # E A DESIGUALDADE QUE AMARRA OS DOIS GRAOS: nenhuma parte pode ter mudado
        # DEPOIS do arquivo que a contem. Parte mais nova que o arquivo e sinal de
        # data escrita a mao ou de espelho fora de ordem, e seria a unica forma de
        # o grao fino publicar frescor MAIOR que o do grao antigo.
        do_arquivo = item.get("mudou_em")
        for nome, parte in (item.get("partes") or {}).items():
            data = (parte or {}).get("mudou_em")
            if data and do_arquivo and data > do_arquivo:
                problemas.append("snippets:%s: a parte %r diz ter mudado em %s e o "
                                 "ARQUIVO diz %s — parte nao muda depois do arquivo"
                                 % (item["id"], nome, data, do_arquivo))
        for slug in alvos:
            if slug not in por_slug:
                problemas.append("snippets:%s declara renderizar %r, e esse slug nao "
                                 "esta entre os %d que a ilha serve"
                                 % (item["id"], slug, len(slugs_reais)))
                continue
            por_slug[slug].append(item)

    for slug, quem in por_slug.items():
        if not quem:
            problemas.append("o slug %r nao e renderizado por item nenhum do manifest "
                             "— pagina nova entra na declaracao `renderiza` no mesmo "
                             "dia em que entra no site" % slug)

    if problemas:
        return None, problemas

    paginas = collections.OrderedDict()
    for slug, quem in por_slug.items():
        linha = collections.OrderedDict()
        contribuicoes = [contribuicao_do_item(i, slug) for i in quem]
        datas = [c["mudou_em"] for c in contribuicoes if c.get("mudou_em")]
        linha["data"] = max(datas) if datas else None
        if not datas:
            linha["codigo_nao_sabido"] = True
        linha["itens"] = contribuicoes
        paginas[slug] = linha

    dado = collections.OrderedDict()
    dado["id"] = ID
    dado["ilha"] = manifest.get("ilha")
    dado["o_que_este_arquivo_e"] = (
        "A DATA EM QUE O CODIGO DE CADA PAGINA MUDOU, compilada do `mudou_em` por "
        "item do manifest.json pelo campo `renderiza` de cada snippet. E a TERCEIRA "
        "fonte da data de uma pagina: as duas primeiras sao os bancos de que ela e "
        "feita, e esta e o codigo que a desenha. A casca a compoe com as outras por "
        "`rodametria_casca_data_mais_recente()`, entao a pagina publica a MAIS "
        "RECENTE das tres e nunca uma data mais velha do que o seu proprio HTML."
    )
    dado["por_que_sem_data_de_geracao"] = (
        "Este arquivo e funcao PURA do manifest: mesmos `mudou_em`, mesmo byte. "
        "Estampar a data da geracao faria o `sha256` dele trocar todo dia e a "
        "revisao subir por nada, e o `mudou_em` do proprio arquivo passaria a "
        "dizer que mudou o que nao mudou."
    )
    dado["o_que_null_quer_dizer"] = (
        "`data: null` com `codigo_nao_sabido: true` e `o git deste clone nao soube "
        "semear o `mudou_em`', nunca `nao mudou nunca'. A casca nao publica data "
        "nenhuma a partir disso, e o portao de ar DIZ que nao mediu em vez de "
        "aprovar com cara de completo."
    )
    dado["gerado_por"] = "ferramentas/gerar-datas-de-codigo.py"
    dado["paginas"] = paginas

    return dado, []


def main():
    conferir = "--conferir" in sys.argv
    manifest = carregar(MANIFEST)
    slugs, problemas_slug = slugs_que_a_ilha_serve()
    dado, problemas = compilar(manifest, slugs)
    problemas = problemas_slug + problemas

    if problemas:
        print("REPROVADO: a declaracao `renderiza` nao bate com as paginas da ilha.")
        for p in problemas:
            print("  " + p)
        return 1

    texto = json.dumps(dado, ensure_ascii=False, indent=2) + "\n"

    if conferir:
        if not os.path.exists(SAIDA):
            print("REPROVADO: dados/datas-de-codigo.json nao existe. Rode esta "
                  "ferramenta sem --conferir.")
            return 1
        atual = open(SAIDA, encoding="utf-8").read()
        if atual != texto:
            print("REPROVADO: dados/datas-de-codigo.json nao bate com o manifest.")
            antigas = (carregar(SAIDA).get("paginas") or {})
            for slug, linha in dado["paginas"].items():
                velha = (antigas.get(slug) or {}).get("data")
                if velha != linha["data"]:
                    print("  %-32s  %s -> %s" % (slug, velha or "(ausente)",
                                                 linha["data"] or "null"))
            for slug in antigas:
                if slug not in dado["paginas"]:
                    print("  %-32s  sobra no arquivo e nao e pagina da ilha" % slug)
            return 1
        sem = [s for s, l in dado["paginas"].items() if l.get("codigo_nao_sabido")]
        print("APROVADO: %d pagina(s), %d item(ns) de codigo, %d sem data sabida%s."
              % (len(dado["paginas"]), len(manifest.get("snippets") or []), len(sem),
                 (" (%s)" % ", ".join(sem)) if sem else ""))
        for slug, linha in dado["paginas"].items():
            print("  %-32s %s  <- %s"
                  % (slug, linha["data"] or "null",
                     ", ".join("%s %s" % (i["id"], i["mudou_em"] or "null")
                               for i in linha["itens"])))
        return 0

    antigo = open(SAIDA, encoding="utf-8").read() if os.path.exists(SAIDA) else None
    with open(SAIDA, "w", encoding="utf-8") as f:
        f.write(texto)
    if antigo == texto:
        print("dados/datas-de-codigo.json ja estava em dia; nada mudou.")
    else:
        print("dados/datas-de-codigo.json escrito:")
        antigas = json.loads(antigo).get("paginas", {}) if antigo else {}
        for slug, linha in dado["paginas"].items():
            velha = (antigas.get(slug) or {}).get("data") if antigas else None
            marca = "   " if velha == linha["data"] else "-> "
            print("  %s%-32s %s%s"
                  % (marca, slug, linha["data"] or "null",
                     "" if velha == linha["data"]
                     else ("  (era %s)" % (velha or "ausente"))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
