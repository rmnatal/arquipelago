#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CONFERE NO AR AS PAGINAS DE VITRINE (secao 30) — A ESCADA DA 25.2 NA TELA.

    python3 ferramentas/conferir-produto-no-ar.py

POR QUE ELE NASCEU EM 30/10/2026, e a causa e uma LACUNA e nao um defeito:
`conferir-no-ar.py` confere a casca e a F2, e `conferir-institucional-no-ar.py`
confere as quatro paginas do bloco 5d. As paginas de VITRINE — `/veiculos/` e as
filhas — nao tinham portao de ar NENHUM desde que nasceram em 29/10. O que as
media era `conferir-32-5-no-navegador.mjs`, que julga PIXEL, e `mutacoes-produto.py`,
que roda sem rede sobre o gerador. **Entre os dois faltava quem lesse o HTML
servido.** E foi justamente ali que a escada da 25.2 tinha TRES lugares lendo a
`url` crua do dado.

O QUE ELE COBRA, e cada item e uma coisa que o dado de hoje NAO exercita:
  1. ZERO `href=""` no HTML servido. Era o estado em que a celula "Comprar" da
     tabela cairia no dia em que uma ficha morresse — e `href=""` nao e botao
     morto: e um botao que RECARREGA A PROPRIA PAGINA, com o rotulo "Ver na
     Shopee" do lado.
  2. A LINHA DISCRETA DO PISO da 25.2, UMA vez por pagina. Uma, e nao uma por
     linha, porque o piso e da CONSULTA e nao do anuncio — ha UMA `url_busca`
     distinta por pagina, e repeti-la seria o mesmo link dezesseis vezes.
  3. TODO anuncio da vitrine NOMEADO na tabela (secao 7) e com saida de compra.
  4. `rel="sponsored noopener"` e `target="_blank"` em TODO link de afiliado.
  5. O JSON-LD: nenhuma `Offer` com `url` vazia; NENHUMA com `availability` ou
     `priceValidUntil`; e TODA com `priceSpecification.validFrom` igual a data
     de coleta daquela linha, que e a MESMA que a tela imprime ao lado do
     numero. Ate 12/11/2026 este item dizia "`availability` so onde ha ficha", e
     a frase estava meia certa: ficha EXISTIR nao e estar VENDENDO, e
     `availability` nao tem onde pendurar a data da medicao. Ver a secao 7-b do
     `rodametria-produto.php` e o `teste-oferta-datada.php`.
  6. A SECAO MAE (`/veiculos/`), ACRESCENTADA EM 02/11/2026 no bloco que a poe no
     molde. Ela nao aparecia aqui porque este portao descobre as paginas CASANDO o
     sitemap com os slugs da vitrine — e a mae nao e uma consulta, entao nao tem
     linha na vitrine e CAIA FORA de todo portao de ar desta ilha. O que ele cobra
     nela: a CAIXA DE RESPOSTA da 32.2 existe e vem ANTES dos cartoes; o numero
     dela e a SOMA dos anuncios das filhas publicadas, contada aqui da fonte;
     nenhum molde `{...}` cru na tela; o botao de cada familia cai no `#comprar` de
     uma URL que esta no sitemap; e ZERO link patrocinado, porque a mae nao vende
     nada e link de afiliado fora de bloco de compra e reprovacao da 32.5.

ELE DESCOBRE AS URLs NO `wp-sitemap.xml` LIDO NO AR, nunca de uma lista, pela
frase da 32.5-b: "regua que nao varre todas certifica a pagina que o autor
abriu". Pagina de vitrine nova entra no dia em que desembarca.
"""
import html as html_lib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
ILHA = os.path.dirname(AQUI)
DOMINIO = "https://rodametria.com.br"

# A REGUA DO ENVELOPE DO `ItemList` (12/11/2026). Dona:
# `ferramentas/teste-envelope-do-itemlist.py`, que a aplica aos mundos
# fabricados; aqui ela chega ao HTML SERVIDO das paginas de vitrine, COM as
# linhas da fonte na mao — e so com elas se pode afirmar o pareamento POR
# POSICAO de que a secao (5) deste arquivo ja dependia sem nunca o ter provado.
# Duas copias da mesma regua seriam a segunda declaracao do mesmo fato que a
# 20.7 proibe aqui.
_REGUA_DO_ENVELOPE = None
_POR_QUE_SEM_ENVELOPE = ""
try:
    import importlib.util as _ilu

    _spec = _ilu.spec_from_file_location(
        "rodametria_envelope_do_itemlist",
        os.path.join(AQUI, "teste-envelope-do-itemlist.py"))
    _mod = _ilu.module_from_spec(_spec)
    _spec.loader.exec_module(_mod)   # so DEPOIS disto o nome publico recebe o modulo
    _REGUA_DO_ENVELOPE = _mod
except Exception as _e:  # noqa: BLE001 — qualquer falha aqui e "nao medi"
    _REGUA_DO_ENVELOPE = None   # a promessa de "nao medi" (20.8): o nome VOLTA a None
    _POR_QUE_SEM_ENVELOPE = "teste-envelope-do-itemlist.py: %s: %s" % (type(_e).__name__, _e)

falhas = []
registros = []
afirmacoes = 0


def afirma(cond, msg):
    global afirmacoes
    afirmacoes += 1
    if not cond:
        falhas.append(msg)
    return bool(cond)


def registro(msg):
    registros.append(msg)


def buscar(caminho):
    """Quebra de cache sempre: as afirmacoes daqui sao sobre a ORIGEM."""
    url = DOMINIO + caminho
    url += ("&" if "?" in caminho else "?") + "v=" + str(int(time.time() * 1000))
    req = urllib.request.Request(url, headers={
        "User-Agent": "rodametria-conferir/1.0",
        "Accept-Encoding": "identity",
    })
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")
    except Exception as e:
        return 0, "ERRO: %s" % e


def corpo_da_pagina(html):
    """So o CORPO: `<script>` fora, senao a afirmacao sobre o que a pagina DIZ
    se acha dentro do proprio JSON-LD."""
    m = re.search(r"<body[^>]*>(.*)</body>", html, re.S | re.I)
    corpo = m.group(1) if m else html
    corpo = re.sub(r"<script.*?</script>", " ", corpo, flags=re.S | re.I)
    corpo = re.sub(r"<style.*?</style>", " ", corpo, flags=re.S | re.I)
    return corpo


def urls_do_sitemap():
    """TODA URL do sitemap, lida no ar. O sitemap do WordPress e um indice."""
    cod, xml = buscar("/wp-sitemap.xml")
    if cod != 200:
        return cod, []
    urls = []
    for sub in re.findall(r"<loc>([^<]+)</loc>", xml):
        if "wp-sitemap" in sub:
            c2, x2 = buscar(sub.replace(DOMINIO, ""))
            if c2 == 200:
                urls += re.findall(r"<loc>([^<]+)</loc>", x2)
        else:
            urls.append(sub)
    return cod, sorted(set(urls))


def vitrine_do_repositorio():
    """A FONTE, lida do repositorio: o que a tela DEVIA servir."""
    with open(os.path.join(ILHA, "dados", "vitrine-de-produto.json"), encoding="utf-8") as f:
        d = json.load(f)
    return {p["slug"]: p for p in d.get("paginas", []) if p.get("slug")}


def normalizar(t):
    """O NOME COMO ELE E COMPARAVEL, e as tres normalizacoes sao CICATRIZ.

    (1) `unescape`, porque `esc_html()` troca a aspa reta por `&quot;` e um
        titulo desta vitrine tem `10"`.
    (2) espaco colapsado, porque dois titulos trazem ESPACO DUPLO da loja.
    (3) TRAVESSAO VIRA HIFEN, e esta e a que vale registro: o WordPress roda os
        filtros do `the_content` sobre o retorno do shortcode, e o `wptexturize`
        troca o hifen CERCADO DE ESPACOS por EN DASH. Medido em 30/10/2026 no
        `patinete-eletrico`: o dado diz `550W - 40km/h` e o corpo serve
        `550W &#8211; 40km/h`. O JSON-LD, que sai no `wp_head` e NAO passa por
        aquele filtro, serve o hifen cru — entao o MESMO nome sai de duas formas
        na MESMA pagina. Nao e defeito a consertar: e tipografia do WordPress, e
        brigar com ela custa mais do que vale. E a mesma pedra que esta ilha ja
        tem escrita no topo da casca ("o WordPress troca && por &#038;&#038; no
        retorno do shortcode"), num traje novo — e quem nao a souber escreve uma
        regua que reprova a pagina certa.
    """
    t = html_lib.unescape(str(t or ""))
    t = t.replace("\u2013", "-").replace("\u2014", "-")
    return re.sub(r"\s+", " ", t).strip()


def jsonld_da_pagina(html):
    """TODO BLOCO `application/ld+json` da pagina, ja parseado (20/11/2026).

    Ele existe porque a cobranca do `FAQPage` da pagina sem vitrine precisava do
    mesmo laco que a do `ItemList` ja fazia a mao, e duas leituras do mesmo HTML
    comecam iguais. Bloco que nao parseia e DENUNCIADO aqui, uma vez, em vez de
    ser engolido por quem procurava outro `@type`.
    """
    saida = []
    for bloco in re.findall(
            r'<script type="application/ld\+json"[^>]*>(.*?)</script>', html, re.S):
        try:
            dado = json.loads(bloco)
        except Exception:
            afirma(False, "a pagina serve JSON-LD que nao parseia")
            continue
        if isinstance(dado, dict):
            saida.append(dado)
        elif isinstance(dado, list):
            saida.extend(x for x in dado if isinstance(x, dict))

    return saida


def texto_do_corpo(html):
    """O texto que a PESSOA le, com as entidades JA DESFEITAS.

    O `unescape` nao e detalhe, e esta regua o aprendeu reprovando a pagina
    CERTA na primeira passada: `esc_html()` transforma a aspa reta em `&quot;`,
    e o anuncio `Patinete Eletrico Scooter 350W 10" com App` nunca casaria com o
    nome do dado. E a mesma pedra em que `conferir-institucional-no-ar.py`
    bateu, e o comentario dele diz por que ela importa: portao que reprova
    pagina certa e o caminho mais curto para alguem passar a ignora-lo.
    """
    return normalizar(re.sub(r"<[^>]+>", " ", corpo_da_pagina(html)))



def _sem_acento(t):
    import unicodedata
    t = unicodedata.normalize("NFD", str(t or "").lower())
    return "".join(c for c in t if unicodedata.category(c) != "Mn")


# OS TERMOS SAO OS MESMOS DO `gerar-vitrine-de-produto.py`, e a lista esta
# DUPLICADA de proposito: aquele portao julga o REPOSITORIO e este julga o AR, e
# ha um mundo entre os dois — prosa escrita direto no PHP, que a camada declarada
# nao ve. Lista unica num modulo compartilhado faria este portao medir o mesmo
# arquivo duas vezes e perder exatamente o caso que ele existe para pegar.
QUANTIFICADORES = (
    "quase nunca", "quase sempre", "quase todo", "quase toda", "quase todos",
    "quase todas", "quase ninguem", "quase nenhum", "quase nenhuma", "a maioria",
    "maioria", "a minoria", "minoria", "raramente", "costuma", "costumam",
    "na maior parte", "a maior parte", "maior parte", "boa parte", "grande parte",
    "geralmente", "normalmente", "em geral", "de modo geral", "via de regra",
    "tipicamente", "frequentemente", "na pratica", "poucos", "poucas", "muitos",
    "muitas",
    # A CLASSE DO SUPERLATIVO DE FREQUENCIA E DE VENDA, acrescentada em
    # 04/11/2026: ela NAO e quantificador e por isso a lista acima nao a via.
    # Medido no ar no mesmo dia, em TRES paginas de TRES camadas diferentes:
    # "a RECLAMACAO MAIS COMUM de quem compra sem fazer essa conta" (produto),
    # "a maneira MAIS COMUM de prometer um aparelho e entregar outro"
    # (institucional) e "e a lacuna MAIS COMUM do varejo" (F2, prosa em PHP).
    # Nenhuma das tres tem um digito e nenhuma tem um quantificador — as duas
    # travas anteriores aprovavam as tres. Venda entra na mesma lista porque a
    # secao 7 proibe afirmacao de venda na tela, e "vende mais" e a forma dela
    # sem numero. "a media" entra porque media e distribuicao, e esta ilha nao
    # mede distribuicao de nada: ela conta titulos.
    "mais comum", "mais comuns", "mais vendido", "mais vendida",
    "mais vendidos", "mais vendidas", "vende mais", "vendem mais",
    "mais popular", "mais populares", "a media", "na media", "da media",
)


def ancoras_liberadas():
    """Os pedacos LITERAIS dentro dos quais um quantificador esta liberado.

    Lidos da camada declarada, nunca escritos aqui: quem libera uma frase responde
    por escrito no arquivo, e `gerar-vitrine-de-produto.py --conferir` cobra que a
    ancora exista no texto e contenha o proprio termo.
    """
    with open(os.path.join(ILHA, "dados", "paginas-de-produto.json"), encoding="utf-8") as f:
        d = json.load(f)
    return tuple(sorted({
        _sem_acento(q.get("ancora_no_ar") or "")
        for q in d.get("quantificadores_declarados_permitidos", [])
        if (q.get("ancora_no_ar") or "").strip()}))


def conferir_quantificadores(caminho, texto, ancoras):
    """A CLASSE NO AR, EM TODA PAGINA DESTE MOTOR — e ela substitui a afirmacao
    que nomeava UMA frase.

    POR QUE ELA NASCEU ASSIM, e a causa esta medida duas vezes em dois dias:

      03/11 — a pagina do patinete servia "a carga maxima QUASE NUNCA ESTA NO
              TITULO" com SEIS dos DEZESSEIS declarando. O conserto trocou a
              frase por uma contagem e escreveu, aqui, uma afirmacao que nomeava
              a frase aposentada inteira.
      04/11 — a MESMA afirmacao estava viva na secao MAE, servida o dia inteiro.
              A afirmacao de 03/11 nao a pegou porque ela morava no laco das
              FILHAS, e a mae nao e uma delas — e o cabecalho deste portao JA
              DIZIA que a mae "caia fora de todo portao de ar desta ilha", de um
              defeito identico de 02/11. A trava nomeava a INSTANCIA; o que
              envelhece e a CLASSE.

    Ela nao julga prosa (20.5): denuncia a ocorrencia e exige que ela esteja
    liberada por escrito, com ancora, na camada declarada.
    """
    t = _sem_acento(texto)
    for anc in ancoras:
        t = t.replace(anc, " ")
    for q in QUANTIFICADORES:
        i = t.find(q)
        while i >= 0:
            antes = t[i - 1] if i else " "
            depois = t[i + len(q):i + len(q) + 1] or " "
            if not (antes.isalpha() or depois.isalpha()):
                afirma(False,
                       "%s serve uma PROPORCAO por extenso (%r) que nao esta liberada na "
                       "camada declarada: %r — prosa que afirma o estado do catalogo "
                       "envelhece calada, e foi assim que a frase da carga ficou cinco dias "
                       "no ar na filha e um dia na mae"
                       % (caminho, q, texto[max(0, i - 60):i + 80]))
                return
            i = t.find(q, i + 1)
    afirma(True, "")
    registro("%s: zero quantificador por extenso fora da lista liberada" % caminho)

ROTULO_DO_PISO = "Veja todos disponíveis aqui"

# A LINHA DO PISO DA TABELA SE CONTA PELA CLASSE, NUNCA PELA FRASE, e a primeira
# versao desta regua contou pela frase e reprovou a pagina certa: a MESMA frase e
# a linha discreta de cada CARTAO do carrossel (25.2), entao ela aparece 5 vezes
# numa pagina sa antes de a tabela existir. Contar a frase e medir duas coisas
# diferentes com a mesma regua — a familia das sete reguas desta fabrica que
# quebraram por procurar o rotulo de UM degrau.
CLASSE_DO_PISO_DA_TABELA = 'class="rdm-tabela-piso"'
# A CAIXA DE AUSENCIA E A LINHA DO PISO DELA (19/11/2026). Classes separadas das
# da tabela de proposito: contar as duas com a mesma regua faria a pagina sem
# vitrine aprovar com a linha da outra familia, e o portao perderia justamente a
# distincao que ele nasceu para medir.
CLASSE_DA_CAIXA_DE_AUSENCIA = 'rdm-caixa-ausencia'
CLASSE_DO_PISO_DA_CAIXA = 'class="rdm-caixa-piso"'
# A SECAO MAE, e ela sai de UMA declaracao: o PHP a tem em
# `RODAMETRIA_PRODUTO_SECAO` e as URLs das filhas sao `/<secao>/<id>/`.
SECAO = "veiculos"
# O `sub_id_1` DESTA ILHA (25.8), LIDO DO DONO DO CAMPO e nunca digitado aqui:
# quem o escreve no banco e `coletar-piso-da-vitrine.py`, e segunda declaracao do
# mesmo fato e o que a 20.7 proibe — duas copias erram juntas no dia em que o
# sub_id da ilha mudar. Se o import falhar, o portao DIZ que nao mediu em vez de
# aprovar com um valor de cabeca.
SUB_ID_1 = None
_POR_QUE_SEM_SUB_ID = ""
try:
    import importlib.util as _ilu2

    _spec2 = _ilu2.spec_from_file_location(
        "rodametria_coletar_piso_da_vitrine",
        os.path.join(AQUI, "coletar-piso-da-vitrine.py"))
    _COLETOR_DO_PISO = _ilu2.module_from_spec(_spec2)
    _spec2.loader.exec_module(_COLETOR_DO_PISO)
    SUB_ID_1 = _COLETOR_DO_PISO.SUB_ID_1
except Exception as _e2:  # noqa: BLE001 — qualquer falha aqui e "nao medi"
    SUB_ID_1 = None   # esta guarda ja voltava a None: le um ATRIBUTO, nao o modulo
    _POR_QUE_SEM_SUB_ID = "coletar-piso-da-vitrine.py: %s: %s" % (type(_e2).__name__, _e2)


# A REGUA DA VOZ SEM VITRINE VEM DO DONO DA CAMADA DECLARADA, nunca reescrita
# aqui (20/11/2026). Quem decide no ar e o PHP; a tradutora em Python mora em
# `gerar-vitrine-de-produto.py`, que e o dono de `paginas-de-produto.json`, e e
# importada pelos DOIS cobradores — o `--conferir` dele e este portao. Terceira
# copia da mesma regua e a 20.7 pela terceira vez neste mesmo mecanismo.
# Se o import falhar, o portao DIZ que nao mediu, nunca aprova de cabeca.
VOZ_SEM_VITRINE = None
_POR_QUE_SEM_VOZ = ""
try:
    import importlib.util as _ilu3

    _spec3 = _ilu3.spec_from_file_location(
        "rodametria_gerar_vitrine_de_produto",
        os.path.join(AQUI, "gerar-vitrine-de-produto.py"))
    _GERADOR = _ilu3.module_from_spec(_spec3)
    _spec3.loader.exec_module(_GERADOR)
    VOZ_SEM_VITRINE = _GERADOR.voz_sem_vitrine
except Exception as _e3:  # noqa: BLE001 — qualquer falha aqui e "nao medi"
    VOZ_SEM_VITRINE = None   # esta guarda ja voltava a None: le um ATRIBUTO, nao o modulo
    _POR_QUE_SEM_VOZ = "gerar-vitrine-de-produto.py: %s: %s" % (type(_e3).__name__, _e3)



_REGUAS_IRMAS = (
    ("envelope do ItemList", _REGUA_DO_ENVELOPE, "ferramentas/teste-envelope-do-itemlist.py", _POR_QUE_SEM_ENVELOPE),
    ("sub_id do link de afiliado", SUB_ID_1, "ferramentas/coletar-piso-da-vitrine.py", _POR_QUE_SEM_SUB_ID),
    ("voz sem vitrine", VOZ_SEM_VITRINE, "ferramentas/gerar-vitrine-de-produto.py", _POR_QUE_SEM_VOZ),
)

# ------------------------------------------------------------------ 20.8
# A AUSENCIA DE UMA REGUA IRMA SE DIZ EM VOZ ALTA, NO COMECO DE TODO MODO
# (item 2 do despacho de 11/12/2026).
#
# A guarda de import acima devolve `None` quando o irmao nao carrega — e isso,
# sozinho, so faz a medicao daquela regua desaparecer em silencio no meio de uma
# saida de milhares de afirmacoes. A 20.8 manda a ausencia se dizer, e e isto:
# uma linha por regua ausente, com o ARQUIVO e o MOTIVO, antes de qualquer
# medicao. Com os arquivos todos no lugar esta funcao devolve lista vazia e nao
# imprime nada, que e o dia de hoje.
#
# `--guardas` imprime so este bloco e sai 0: e o modo SEM REDE que
# `teste-guarda-de-import.py` roda sobre uma copia da ilha com um auxiliar
# estragado de proposito.
def reguas_ausentes():
    """[(regua, arquivo do irmao, motivo)] das reguas que nao carregaram."""
    ausentes = []
    for nome, valor, arquivo, motivo in _REGUAS_IRMAS:
        if valor is None:
            ausentes.append((nome, arquivo, motivo or "motivo nao registrado"))
    return ausentes


def dizer_as_reguas_ausentes():
    ausentes = reguas_ausentes()
    for nome, arquivo, motivo in ausentes:
        print("NAO MEDI: a regua `%s` nao carregou, entao o que ela cobra NAO foi medido "
              "nesta passada. Arquivo: %s. Motivo: %s" % (nome, arquivo, motivo))
    return ausentes


def editorial_do_repositorio():
    """A CAMADA DECLARADA, lida do repositorio: a voz, nunca o numero."""
    with open(os.path.join(ILHA, "dados", "paginas-de-produto.json"), encoding="utf-8") as f:
        return json.load(f)


def consultas_do_repositorio():
    """A DECLARACAO das consultas da secao 30, lida do repositorio.

    Ela tem `publicar: false` no manifest de proposito — e um arquivo de DECISAO,
    nao de tela —, e e por isso que este portao a le do disco e nao de uma option
    no ar. E dela que sai `sinonimos_no_corpo`, o campo da 30.4.
    """
    with open(os.path.join(ILHA, "dados", "consultas-de-produto.json"), encoding="utf-8") as f:
        return json.load(f)


def veredito_do_sinonimo_declarado(sinonimo, na_voz_declarada, no_html_servido):
    """A DECISAO sobre o SINONIMO da 30.4, como funcao pura — irma de
    `veredito_do_piso_da_tabela` e `veredito_do_piso_sem_vitrine`, com a mesma
    disciplina: entram as relacoes ja calculadas, sai a lista de falhas em
    palavras, e ela nao abre pagina, nao le arquivo e nao usa rede, para a
    bancada poder FABRICAR o mundo (secao 8).

    O QUE A 30.4 DECIDE, e e a metade dela que ninguem estava cobrando. A secao
    diz que consulta que NAO recebe URL propria por canibalizacao e carregada
    pela pagina que existe, *"com a consulta como ancora"*. Nesta ilha o campo
    que declara isso e `sinonimos_no_corpo`, em `dados/consultas-de-produto.json`
    — e ele e a palavra pela qual a pessoa chega, nunca um numero: ele nao
    depende da coleta do dia, nao tem molde e e verdadeiro sem anuncio nenhum.

    OS DOIS DEFEITOS QUE ESTA FUNCAO EXISTE PARA FECHAR, MEDIDOS NO AR EM
    24/11/2026 as 16h3xZ, e eles sao DUAS causas com DOIS consertos — por isso
    as falhas saem separadas (a licao da 20.5: portao que junta duas causas numa
    frase manda consertar a errada).

    (1) `/veiculos/moto-eletrica/` — a maior cabeca do nicho — declara
        `motos elétricas para adultos` como sinonimo, que e uma consulta de 201
        mil buscas/mes com veredito `alvo` visto no Chrome do Raphael em
        27/10/2026, e a pagina servia a expressao ZERO vez: zero no texto
        visivel e zero no HTML inteiro. A 30.4 fechou aquela consulta em favor
        desta pagina, e a pagina nao diz a palavra. **A consulta nao tem URL e
        tambem nao tem casa.**

    (2) `/veiculos/patinete-eletrico/` declara `scooter elétrico` e
        `patinete elétrico dobrável`, e as duas estavam na tela — por ACIDENTE.
        Elas vinham dos TITULOS DOS ANUNCIOS que a loja escreveu: medido em
        `dados/vitrine-de-produto.json`, 1 e 4 ocorrencias, exatamente os 1 e 4
        contados no HTML servido. Na prosa declarada da ilha, ZERO das duas. **O
        dia em que aquela coleta nao alcancar o piso da 30.2 — que e o que
        aconteceu com a moto — as duas somem com a vitrine.**

    E ESSE E O TERCEIRO CASO DA MESMA FAMILIA NESTA MESMA PAGINA EM CINCO DIAS:
    a 25.2-c (19/11, o LINK de compra dentro do bloco que nao nasce) e a 32.9
    (20/11, a VOZ dentro do bloco que nao nasce). Aqui e a PALAVRA. As tres vezes
    o que a pagina devia dizer estava no repositorio e nao chegava a tela.

    E A CAUSA DE NINGUEM VER: `sinonimos_no_corpo` nao era lido por ferramenta,
    portao nem snippet NENHUM — `grep -rn` em `ferramentas/` e `snippets/`
    devolvia zero em 24/11/2026, com os 64 portoes sem rede e os 70 com rede em 0
    falha. Campo declarado que ninguem le e RASTRO, nao mecanismo, que e a 20.7
    escrita com outro campo.

    POR QUE AS DUAS AFIRMACOES, E NAO SO A DO AR: a do ar pega o caso (1) e
    APROVA o caso (2), porque no ar a palavra esta la — a tela nao sabe dizer
    quem a escreveu. Quem separa a palavra da ilha da palavra da loja e a voz
    declarada, e e por isso que a regua tem duas pontas.

    POR QUE A PONTA DA VOZ E COBRADA NA `voz_sem_vitrine` E NAO NA PROSA INTEIRA:
    porque e justamente a prosa de fora dela que desaparece quando a coleta cai.
    Sinonimo que mora so em `resposta` ou em `qual_escolher` esta na pagina
    completa e fora da degradada, e a 30.4 nao e sobre o dia bom.

    E O QUE ESTA FUNCAO NAO TEM, dito para ninguem o acrescentar: lista de
    excecao. Sinonimo e uma PALAVRA, e nao existe palavra que a pagina nao possa
    dizer sem o dado que faltou — ao contrario da frase da 32.9, que podia
    pressupor a faixa de preco. Excecao que nunca e usada e a liberacao morta que
    esta ilha ja cobra em dois outros mecanismos.
    """
    falhas = []
    if not na_voz_declarada:
        # POSITIVA DE PROPOSITO (20.8): acusa a ausencia em vez de a tolerar.
        falhas.append("declara o sinonimo %r da 30.4 e a VOZ da ilha nao o diz em NENHUMA "
                      "string que sobreviva sem vitrine: enquanto a palavra na tela vier so do "
                      "titulo do anuncio, quem a escreveu foi a LOJA, e ela vai embora junto "
                      "com a vitrine no primeiro dia em que a coleta nao alcancar o piso da "
                      "30.2. Escreva-a numa string sem molde de um dos `campos_sem_vitrine` em "
                      "`dados/paginas-de-produto.json`" % sinonimo)
    if not no_html_servido:
        falhas.append("declara o sinonimo %r da 30.4 e NAO o serve: a consulta foi fechada em "
                      "favor desta pagina por canibalizacao, entao ela nao tem URL propria — e "
                      "sem a palavra aqui ela tambem nao tem casa" % sinonimo)
    return falhas


def numeros_da_prestacao(texto):
    """OS NUMEROS DA PRESTACAO DE CONTAS, LIDOS DO PORTUGUES QUE O LEITOR LE.

    Funcao PURA sobre o texto do corpo. Ela nao olha o banco de proposito: o que
    esta sendo medido e a conta que a PESSOA faz de cabeca, e campo do
    repositorio nao aparece na tela dela. Devolve
    `{lidas, recusadas, desta_leitura, repetidas}`, com `None` nos dois
    primeiros quando a frase nao os diz — ausente e diferente de zero, e frase
    que parou de dizer um numero tem de REPROVAR em vez de somar zero.

    POR QUE A LEITURA NAO PODE TER JANELA, e isto custou um item de despacho
    inteiro: a frase e composta de ATE quatro oracoes e as tres ultimas so
    existem quando ha aposentadoria ou repeticao. Quem a ler cortada em N
    caracteres — ou so ate o primeiro ponto — enxerga `lidas - recusadas`, acha
    que o resto da conta sumiu e acusa a pagina certa. Foi o que aconteceu em
    28/12/2026 com `/veiculos/patinete-eletrico/`, cuja conta FECHAVA: a frase
    servida dizia 60 - 7 - 1 - 1 = 51 e a tabela servia 51. Por isso esta funcao
    recebe o texto INTEIRO do corpo e ancora cada oracao pelo seu proprio
    comeco, sem supor que elas sejam vizinhas.
    """
    t = re.sub(r"\s+", " ", texto)
    r = {"lidas": None, "recusadas": None, "desta_leitura": 0, "repetidas": 0}
    m = re.search(r"A mesma busca devolveu (\d+) ofertas, e (\d+) ficaram de fora", t)
    if m:
        r["lidas"] = int(m.group(1))
        r["recusadas"] = int(m.group(2))
    m = re.search(r"Mais (\d+) a busca devolveu nesta leitura", t)
    if m:
        r["desta_leitura"] = int(m.group(1))
    elif "Mais uma a busca devolveu nesta leitura" in t:
        r["desta_leitura"] = 1
    m = re.search(r"E (\d+) ficaram de fora porque s\u00e3o ofertas", t)
    if m:
        r["repetidas"] = int(m.group(1))
    elif "E uma ficou de fora porque \u00e9 a mesma oferta" in t:
        r["repetidas"] = 1
    return r


def linhas_de_dado_da_tabela(html):
    """QUANTAS LINHAS DE DADO A TABELA SERVIDA TEM. Funcao PURA sobre o HTML.

    Devolve `None` quando nao ha tabela: ausente nao e zero, e zero linha e um
    veredito que a pagina pode legitimamente ter.

    A CONTAGEM E DO `<tbody>`, e a escolha e o miolo da funcao: `<tr>` no
    `<table>` inteiro inclui o cabecalho e devolve SEMPRE um a mais — o numero
    que parece defeito e nao e. Medido em 28/12/2026 nas tres paginas: 52, 36 e
    4 no `<table>` contra 51, 35 e 3 no `<tbody>`, que sao as linhas de dado. E
    e por isso que a funcao nao aceita tabela sem `<tbody>`: ali ela nao sabe
    separar cabecalho de dado, e diz que nao sabe em vez de chutar.
    """
    m = re.search(r'<table[^>]*\bclass="[^"]*rdm-tabela[^"]*"[^>]*>.*?</table>',
                  html, re.S | re.I)
    if not m:
        return None
    corpo = re.search(r"<tbody[^>]*>.*?</tbody>", m.group(0), re.S | re.I)
    if not corpo:
        return None
    return len(re.findall(r"<tr\b", corpo.group(0), re.I))


def veredito_da_conta_da_prestacao(numeros, linhas_servidas):
    """A CONTA DO LEITOR FECHA COM A TABELA QUE ELE TEM NA FRENTE?

    Funcao PURA, e e a DECISAO: quem a chama so lhe entrega fatos.
    `numeros` vem de `numeros_da_prestacao` (o portugues) e `linhas_servidas` de
    `linhas_de_dado_da_tabela` (o HTML). Devolve lista de falhas — vazia e
    aprovado.

    POR QUE ELA EXISTE E POR QUE NO AR (item 3 do despacho de 28/12/2026).
    `teste-conta-da-prestacao.php` ja cobra esta soma desde 09/12/2026, e cobra
    bem — mas ele a cobra contra `numeros['n']`, que e o campo do REPOSITORIO.
    Entre o campo e a tabela ha o render, e nada media esse trecho: pagina que
    servisse um numero de linhas diferente do seu proprio `n` passaria nos dois
    portoes. Esta funcao fecha esse vao, e ela roda em TODA pagina de vitrine do
    sitemap, nunca na que alguem foi conferir — a 32.5-b com todas as letras,
    *"regua que nao varre todas certifica a pagina que o autor abriu"*.

    A 25.11 previu o dia em que isto quebra, e e a previsao que a torna barata:
    *"Pagina que presta contas dizendo 'a busca devolveu N ofertas e M ficaram
    de fora' passa a ter uma tabela menor que N - M no dia em que uma oferta
    sai. Conta que nao fecha na tela e pior que conta ausente: ela ensina a
    desconfiar do numero que esta certo."*
    """
    falhas = []
    if linhas_servidas is None:
        return ["nao serve tabela com `<tbody>`: a conta da prestacao nao tem "
                "contra o que fechar"]
    if numeros.get("lidas") is None or numeros.get("recusadas") is None:
        return ["a prestacao de contas nao diz quantas a busca devolveu e quantas "
                "ficaram de fora: sem os dois numeros nao ha conta para o leitor "
                "fechar"]
    sobra = (numeros["lidas"] - numeros["recusadas"]
             - numeros["desta_leitura"] - numeros["repetidas"])
    if sobra != linhas_servidas:
        falhas.append(
            "a conta da prestacao NAO fecha na tela: %d - %d - %d - %d = %d, e a "
            "tabela servida tem %d linha(s) de dado"
            % (numeros["lidas"], numeros["recusadas"], numeros["desta_leitura"],
               numeros["repetidas"], sobra, linhas_servidas))
    # AS ORACOES QUE NAO EXISTEM SAO A OUTRA METADE: quando a conta so fecha
    # porque uma delas foi dita, ela TEM de ter sido dita. Esta trava nao se
    # dispara sozinha hoje; ela existe para o dia em que alguem "simplificar" a
    # frase e a soma voltar a ser `lidas - recusadas`.
    if sobra == linhas_servidas and numeros["lidas"] - numeros["recusadas"] != sobra:
        if not (numeros["desta_leitura"] or numeros["repetidas"]):
            falhas.append(
                "a conta fecha por numero que a frase nao diz: sem a oracao da "
                "oferta que saiu nem a da repetida, o leitor soma %d - %d e nao "
                "chega as %d linhas"
                % (numeros["lidas"], numeros["recusadas"], linhas_servidas))
    return falhas


def veredito_do_piso_da_tabela(quantas_buscas, quantos_na_tela):
    """A DECISAO sobre a linha do piso da 25.2, como FUNCAO PURA: entra a relacao
    ja calculada (quantas `url_busca` distintas a FONTE tem para esta pagina, e
    quantas linhas de piso a PAGINA serve) e sai a lista de falhas em palavras.
    Lista vazia = aprovado. Ela nao abre pagina, nao le arquivo e nao usa rede,
    para a bancada poder FABRICAR o mundo em vez de esperar que ele aconteca —
    a regra da secao 8 para toda recusa que depende de ausencia ou de borda.

    O DEFEITO QUE ESTA FUNCAO EXISTE PARA FECHAR, e ele estava NO AR e VERDE.
    Medido em 17/11/2026 as 19h3xZ. A versao anterior tinha dois ramos — `if
    len(buscas) == 1` cobrava a linha do piso, e o `else` cobrava a AUSENCIA dela
    ("duas buscas distintas: 'a primeira' e arbitraria"). O mundo de ZERO buscas
    caia no `else`, entao quando a recoleta das 16h25Z apagou o `piso_da_busca`
    das duas consultas, a afirmacao VIROU DE LADO: ela passou a exigir que a
    pagina NAO servisse piso, e aprovou — 425 afirmacoes, 0 falha — duas paginas
    servindo 21 cartoes de ficha de anuncio sem nenhuma saida para o dia em que a
    ficha morrer. O portao nao estava cego: ele estava cobrando o contrario.

    A causa tem nome e e a da seção 8: a condicao do ramo saiu da MESMA FONTE que
    a afirmacao devia cobrar. Fonte vazia nao e um terceiro caso de empate, e
    `else` sobre duas perguntas junta o mundo legitimo (duas buscas) com o mundo
    proibido (nenhuma) — e quem decide passa a ser o dado, nao a regra.
    """
    falhas = []
    if quantas_buscas == 0:
        # PAGINA DE PRODUTO SEM PISO NA FONTE E A 25.2 QUEBRADA, e esta linha e
        # POSITIVA de proposito (20.8): ela acusa a ausencia em vez de a tolerar.
        falhas.append("nao tem NENHUMA `url_busca` na fonte: a pagina serve cartao de ficha de "
                      "anuncio e nenhuma saida de compra para o dia em que a ficha morrer (25.2). "
                      "Rode `coletar-piso-da-vitrine.py --gravar`")
        if quantos_na_tela:
            # O OUTRO LADO DO MESMO MUNDO, e o conserto dele e outro: aqui a tela
            # tem piso que a fonte nao tem, que e numero de tela sem procedencia.
            falhas.append("serve a linha do piso %d vez(es) e a fonte nao tem `url_busca` "
                          "nenhuma: piso na tela sem procedencia na fonte" % quantos_na_tela)
    elif quantas_buscas == 1:
        if quantos_na_tela != 1:
            falhas.append("serve a linha do piso da TABELA %d vez(es) e devia servir UMA: o piso "
                          "e da consulta, nao do anuncio" % quantos_na_tela)
    else:
        if quantos_na_tela != 0:
            falhas.append("tem %d buscas distintas na fonte e ainda serve a linha unica do piso "
                          "da tabela: 'a primeira' e arbitraria" % quantas_buscas)
    return falhas


def veredito_do_piso_sem_vitrine(tem_url_na_fonte, quantos_na_tela):
    """A DECISAO sobre o piso da 25.2 na PAGINA QUE EXISTE E ESTA SEM VITRINE,
    como funcao pura — irma de `veredito_do_piso_da_tabela` e com a mesma
    disciplina: entra a relacao ja calculada, sai a lista de falhas em palavras,
    e ela nao abre pagina, nao le arquivo e nao usa rede, para a bancada poder
    FABRICAR o mundo em vez de esperar que ele aconteca (secao 8).

    O DEFEITO QUE ELA EXISTE PARA FECHAR ESTAVA NO AR TRES DIAS, E ESTE PORTAO
    NAO O VIA — nao por ter a afirmacao virada de lado, como em 17/11, mas por
    uma razao um degrau antes: **a pagina nao estava na lista de alvos.** Os
    alvos saiam do casamento entre o sitemap e `fonte`, e `fonte` e
    `vitrine['paginas']` — exatamente o lugar de onde a pagina sem vitrine esta
    ausente por definicao. O portao media 425 afirmacoes em duas paginas e a
    terceira, a de MAIOR volume do nicho (823 mil buscas/mes), nao era aberta.

    Medido em `/veiculos/moto-eletrica/` em 19/11/2026: zero cartao, zero
    ocorrencia de `shopee.com.br`, zero de `s.shopee`, zero de `sponsored`; os
    dois unicos links externos eram as fontes do Google. O `piso_da_busca`
    existia no banco com os tres campos.

    A REGRA EM UMA LINHA: consulta DECLARADA que nao abre o portao da 30.2
    continua com pagina no ar, e pagina no ar serve o piso da 25.2 — o degrau que
    "nunca depende de ninguem" nao pode ser o que desaparece quando ninguem
    anuncia.
    """
    falhas = []
    if not tem_url_na_fonte:
        # POSITIVA DE PROPOSITO (20.8): acusa a ausencia em vez de a tolerar.
        falhas.append("esta no ar SEM vitrine e a fonte nao tem `url_busca` para ela em "
                      "`nao_nasceram`: a pagina serve a caixa de ausencia e NENHUMA saida de "
                      "compra, que e o degrau que a 25.2 diz nunca depender de ninguem. Rode "
                      "`coletar-piso-da-vitrine.py --gravar` e `gerar-vitrine-de-produto.py "
                      "--gravar`")
        if quantos_na_tela:
            falhas.append("serve a linha do piso %d vez(es) e a fonte nao tem `url_busca`: "
                          "piso na tela sem procedencia na fonte" % quantos_na_tela)
    elif quantos_na_tela != 1:
        falhas.append("a fonte tem `url_busca` para ela e a pagina serve a linha do piso %d "
                      "vez(es), e devia servir UMA: o piso e da consulta, nao do anuncio"
                      % quantos_na_tela)
    return falhas


def miolo_da_pagina(html):
    """SO O MIOLO: o que esta DENTRO de `<main>`, e e por isso que esta funcao
    existe separada de `corpo_da_pagina()`.

    A NAVEGACAO GLOBAL NAO E CLUSTER, e essa frase e a licao de 23/11/2026. A
    casca desta ilha serve `<header class="rdm-cabecalho">` e
    `<footer class="rdm-rodape">` em TODA pagina, com 5 links cada — entao toda
    pagina recebe 10 links de entrada por construcao. Contagem de entrada que os
    inclui fica VERDE em qualquer mundo: o veredito de 18/11 dizia *"zero pagina
    orfa na direcao de ENTRADA (as 11 recebem 10 links de entrada cada)"* no mesmo
    site em que `/veiculos/moto-eletrica/` recebia ZERO link de miolo. A 16.9(b) e
    uma afirmacao sobre quem APONTA no corpo, nao sobre quantos `href` existem no
    documento.

    O `<main>` DESTA CASCA E EXATAMENTE O MIOLO, medido em 23/11/2026 no HTML
    servido: no `<body>` vem o `<header>` da casca, depois `<main>` com o retorno
    do shortcode, depois o `<footer>`. Sem `<main>` a funcao devolve cadeia vazia
    em vez de cair no `<body>` inteiro, e quem chama ACUSA a falta — cair no corpo
    inteiro seria voltar a contar o menu, que e o defeito que ela existe para
    fechar (20.8: a ausencia se diz, nunca se maquia).
    """
    m = re.search(r"<main\b[^>]*>(.*?)</main>", html, re.S | re.I)
    if not m:
        return ""
    miolo = m.group(1)
    miolo = re.sub(r"<script.*?</script>", " ", miolo, flags=re.S | re.I)
    miolo = re.sub(r"<style.*?</style>", " ", miolo, flags=re.S | re.I)
    return miolo


def caminhos_internos(miolo):
    """Os caminhos internos que este pedaco de HTML APONTA, sem ancora e sem query.

    Link externo fora, `#` fora (ancora na propria pagina nao e link de entrada),
    e o caminho normalizado com barra no fim, que e como o sitemap desta ilha os
    escreve.
    """
    fora = set()
    for href in re.findall(r'href="([^"]+)"', miolo):
        href = html_lib.unescape(href.strip())
        if href.startswith(DOMINIO):
            href = href[len(DOMINIO):]
        elif not href.startswith("/"):
            continue
        caminho = href.split("#")[0].split("?")[0]
        if not caminho:
            continue
        if not caminho.endswith("/"):
            caminho += "/"
        fora.add(caminho)
    return fora


def ancoras_internas(miolo):
    """`{caminho interno: conjunto de TEXTOS de ancora que apontam para ele}` —
    irma de `caminhos_internos()`, e ela existe porque aquela joga fora
    exatamente o que a 30.4 pede.

    A 30.4 nao fala de LINK, fala de ANCORA: *"as novas linkam para ela com a
    consulta como ancora"*. Medido no ar em 24/11/2026, a casa da `bike eletrica`
    recebia 14 links de dentro da ilha e **os 14 com o mesmo texto**; uma conta de
    links aprova esse mundo sem ver nada. Quem mede ancora precisa do TEXTO.

    O TEXTO SAI SEM TAG E COM ESPACO COLAPSADO, porque o `<a>` desta casca pode
    trazer `<span>` dentro — a marca no rodape e assim —, e `bike  elétrica` com
    dois espacos no HTML e a mesma palavra na tela.

    A NORMALIZACAO DO CAMINHO E A MESMA de `caminhos_internos()`, de proposito:
    duas normalizacoes do mesmo caminho fariam os dois mapas discordarem no
    caso com query, que e o do bloco de compra (`?v=1#comprar`).
    """
    mapa = {}
    for m in re.finditer(r"(?is)<a\b([^>]*)>(.*?)</a>", miolo):
        hm = re.search(r'href="([^"]+)"', m.group(1))
        if not hm:
            continue
        href = html_lib.unescape(hm.group(1).strip())
        if href.startswith(DOMINIO):
            href = href[len(DOMINIO):]
        elif not href.startswith("/"):
            continue
        caminho = href.split("#")[0].split("?")[0]
        if not caminho:
            continue
        if not caminho.endswith("/"):
            caminho += "/"
        texto = html_lib.unescape(re.sub(r"(?is)<[^>]+>", " ", m.group(2)))
        texto = " ".join(texto.split())
        if texto:
            mapa.setdefault(caminho, set()).add(texto)
    return mapa


def veredito_do_cluster_de_entrada(mae, filhas_no_ar, quem_aponta):
    """A 16.4(f) MEDIDA NA DIRECAO DE QUEM APONTA, como FUNCAO PURA — irma de
    `veredito_do_piso_da_tabela` e com a mesma disciplina: entram as relacoes ja
    calculadas, sai a lista de falhas em palavras, e ela nao abre pagina, nao le
    arquivo e nao usa rede, para a bancada poder FABRICAR o mundo (secao 8).

    O QUE ENTRA: `mae` e o caminho da mae; `filhas_no_ar` sao os caminhos das
    filhas que estao no ar; `quem_aponta` e `{caminho: conjunto de caminhos que
    apontam para ele NO MIOLO}`, com o menu e o rodape JA FORA.

    O DEFEITO QUE ELA EXISTE PARA FECHAR ESTAVA NO AR E NENHUMA REGUA FICAVA
    VERMELHA. Medido em 23/11/2026, no `<main>` das 11 URLs: `/veiculos/moto-eletrica/`
    — a consulta de 823 mil buscas/mes, a de MAIOR volume do nicho — recebia **0**
    link de entrada de miolo contra os 2 da 16.4(f); as outras dez recebiam de 3 a
    10. A mae servia 6 links de miolo e nenhum era o dela, e as duas irmas
    listavam uma a outra e nunca a moto — o grafo de UM LADO SO que a 16.9(a)
    proibe. A causa era a fonte: a listagem da mae e o bloco de irmas nasciam de
    `paginas_prontas()`, de onde a pagina degradada pelo piso da 30.2 esta ausente
    por definicao; a 25.2-c nomeou essa mesma fonte para o LINK DE COMPRA em
    19/11, e o CLUSTER era o andar que ninguem havia medido.

    E A REGUA DE ANTES NAO PODIA REPROVAR AQUILO: ela contava `href` no documento
    INTEIRO, menu e rodape incluidos, e por isso dizia 10 entradas para a pagina
    com zero. Regua que inclui a navegacao global e verde em todo mundo possivel.
    """
    falhas = []
    if not filhas_no_ar:
        # POSITIVA DE PROPOSITO (20.8): zero filha no ar e secao sem filha, e a
        # 16.5 diz que categoria so nasce com filhas. Silencio aqui aprovaria.
        falhas.append("nenhuma filha da secao foi achada no ar: ou a secao esta sem filha "
                      "nenhuma (e a 16.5 diz que categoria so nasce com filhas), ou este "
                      "portao nao achou as filhas e esta cego")
        return falhas

    for filha in sorted(filhas_no_ar):
        aponta = set(quem_aponta.get(filha, set()))
        aponta.discard(filha)
        irmas = sorted(aponta & set(filhas_no_ar))
        da_mae = mae in aponta
        if not da_mae:
            falhas.append("%s nao recebe link de miolo da mae %s: a 16.4(a) manda a mae listar "
                          "TODAS as filhas com a ancora na consulta-alvo de cada uma, e cartao "
                          "mudo da 16.5 e para familia que NAO TEM pagina" % (filha, mae))
        if len(filhas_no_ar) > 1 and not irmas:
            falhas.append("%s e ORFA NA DIRECAO DE ENTRADA: nenhuma irma no ar aponta para ela "
                          "no miolo, e a 16.9(b) manda refazer a conta na direcao de QUEM "
                          "APONTA (menu e rodape fora: eles sao navegacao global, nao cluster)"
                          % filha)
        if len(aponta) < 2:
            falhas.append("%s recebe %d link(s) de entrada de miolo e a 16.4(f) exige ao menos "
                          "2, um deles da mae — quem aponta hoje: %s"
                          % (filha, len(aponta), ", ".join(sorted(aponta)) or "ninguem"))
    return falhas


def mae_pelo_caminho(caminho, urls_no_ar):
    """A MAE DE UM CAMINHO, DERIVADA DO CAMINHO E CONFERIDA NO SITEMAP — nunca de
    uma lista do repositorio (04/12/2026, item 3 do despacho daquele dia).

    `/veiculos/patinete-eletrico/` -> `/veiculos/` se `/veiculos/` estiver no ar;
    `/sobre/` -> None, porque o pai dela e a home e a home nao e mae de secao;
    `/` -> None.

    POR QUE DERIVADA E NAO LISTADA, e e a frase da 25.2-c um andar acima:
    *"portao que descobre o que vai julgar nao deriva a lista de alvos do dado que
    ele julga"*. A mae sai da FORMA do caminho servido e so vale se o pai estiver
    ele mesmo no sitemap — assim secao nova entra sem ninguem a cadastrar, e pai
    que nao existe no ar nao e cobrado de ninguem.
    """
    pedacos = [x for x in (caminho or "/").split("/") if x]
    if len(pedacos) < 2:
        return None
    pai = "/" + "/".join(pedacos[:-1]) + "/"
    return pai if pai in urls_no_ar else None


def veredito_da_entrada_de_toda_url(urls_no_ar, quem_aponta):
    """A 16.4(f) MEDIDA EM **TODA** URL DO SITEMAP, como funcao pura — a irma que
    faltava de `veredito_do_cluster_de_entrada` (04/12/2026).

    O DEFEITO QUE ELA EXISTE PARA FECHAR, medido na ronda tecnica de 04/12/2026:
    `/para-lojas/` nasceu naquele dia (snippet `rodametria-selo.php` 1.1.0,
    revisao 177) e foi ao ar com **ZERO** link interno de miolo contra os 2 da
    16.4(f). Ela linkava `/sobre/` e `/divulgacao-de-afiliados/` e nenhuma das
    duas a linkava de volta. **E nenhum portao desta ilha podia reprova-la**: a
    conta de entrada julgava a lista de FILHAS, que nasce da vitrine mais as
    degradadas — e pagina que nao e de produto esta ausente dessa lista POR
    DEFINICAO. A Sentinela consertou a pagina pela 19.1 na mesma passada; o
    portao e o que faltava, e e 19.2.

    E E A TERCEIRA VEZ QUE ESTA MESMA FONTE TIRA ALGO DE UMA PAGINA DESTA ILHA: a
    cabeca em 18/11, a saida de compra em 19/11 (25.2-c), o cluster das filhas em
    23/11 — e agora o cluster de quem nunca foi filha. A causa nao e a lista: e
    derivar a lista de alvos do dado que se julga.

    O QUE ENTRA: `urls_no_ar` e o conjunto dos caminhos do `wp-sitemap.xml` LIDO
    NO AR, e `quem_aponta` e `{caminho: conjunto de caminhos que apontam para ele
    NO MIOLO}`, com menu e rodape JA FORA. Sai a lista de falhas em palavras.
    Sem rede, sem arquivo: a bancada FABRICA o mundo (secao 8).

    A REGRA, e ela e a do despacho: menos de 2 entradas de miolo REPROVA, e uma
    delas tem de ser da mae QUANDO HOUVER MAE. A regra das IRMAS fica na irma
    desta funcao, porque irma e conceito de secao e nao de sitemap: `/sobre/` e
    `/veiculos/` nao sao irmas de nada.
    """
    falhas = []
    if not urls_no_ar:
        # POSITIVA DE PROPOSITO (20.8): sitemap vazio e portao cego, nao site sao.
        falhas.append("nenhuma URL no sitemap lido no ar: este portao esta cego, e "
                      "portao que nao mediu nada e diz APROVADO e pior que portao ausente")
        return falhas
    for caminho in sorted(urls_no_ar):
        aponta = set(quem_aponta.get(caminho, set()))
        aponta.discard(caminho)
        mae = mae_pelo_caminho(caminho, urls_no_ar)
        if len(aponta) < 2:
            falhas.append("%s recebe %d link(s) de entrada de miolo e a 16.4(f) exige ao "
                          "menos 2 — quem aponta hoje: %s. Pagina nasce com as duas entradas "
                          "ou nao nasce: orfa de miolo e pagina que o visitante so acha pelo "
                          "menu, e o menu nao e cluster (16.9(b))"
                          % (caminho, len(aponta), ", ".join(sorted(aponta)) or "ninguem"))
        if mae is not None and mae not in aponta:
            falhas.append("%s nao recebe link de miolo da mae %s: a 16.4(a) manda a mae "
                          "listar TODAS as filhas, e esta pagina tem mae no proprio sitemap"
                          % (caminho, mae))
    return falhas


def substantivos_com_url_propria(consultas):
    """OS SUBSTANTIVOS DE FAMILIA QUE JA TEM, OU VAO TER, URL PROPRIA — funcao
    pura, e e ela que torna a escolha da ancora de sinonimo DECIDIVEL em vez de
    opinada.

    O QUE ENTRA e a lista de consultas da declaracao (`consultas-de-produto.json`);
    o que sai e o conjunto dos `familia.substantivo` das que trazem `slug`.
    Consulta com `slug` e consulta que TEM pagina ou que tem pagina PLANEJADA, e
    nos dois casos o substantivo dela esta reservado: ancora que o use mandaria
    peso para a pagina errada no dia em que a URL nascer.

    O CASO QUE ELA EXISTE PARA PEGAR E REAL E ESTA NO BANCO HOJE. A camada
    declarada de `/veiculos/moto-eletrica/` lista `scooter elétrica` como
    sinonimo, e `scooter elétrica` e uma consulta de 301 mil buscas/mes com
    `slug: veiculos/scooter-eletrica` e remedicao PRE-REGISTRADA para 11/12/2026
    pela 30.9 — ela nao nasceu por falta de produto na loja, nao por falta de
    vaga. Usa-la como ancora da moto seria construir hoje o link que amanha
    aponta para a casa errada, e o erro nao apareceria em portao nenhum: ele
    apareceria no dia da pagina nova, com a ancora ja distribuida.
    """
    reservados = set()
    for c in consultas:
        if not (c.get("slug") or ""):
            continue
        fam = c.get("familia") or {}
        subst = (fam.get("substantivo") or "").strip().lower()
        if subst:
            reservados.add(subst)
    return reservados


def sinonimo_elegivel_para_ancora(sinonimos, substantivo_proprio, substantivos_reservados):
    """QUAL DOS SINONIMOS DECLARADOS PODE SER TEXTO DE ANCORA — funcao pura, sem
    rede, sem arquivo, para a bancada FABRICAR o mundo (secao 8).

    A REGRA, e ela cabe numa frase: serve o PRIMEIRO sinonimo declarado que nao
    carregue o substantivo de familia de OUTRA consulta com URL propria. O
    `substantivo_proprio` sai da conta de proposito — `patinete elétrico
    dobrável` e sinonimo da pagina do patinete e a palavra `patinete` ali e a
    dela mesma, nao emprestada.

    POR QUE A ORDEM DA DECLARACAO DECIDE O EMPATE: porque a lista
    `sinonimos_no_corpo` e escrita por quem mediu a consulta, e o primeiro item
    dela e o de maior volume nos tres casos desta ilha. Ordenar aqui por volume
    exigiria trazer o volume para dentro desta funcao, e volume e numero que
    muda; a ordem declarada nao muda sozinha.

    O CASAMENTO E POR RAIZ DE PALAVRA, e nao por substring solta: `scooter` casa
    `scooter elétrica` e `scooter elétrico`, e NAO casaria dentro de uma palavra
    maior. Sem a raiz, `moto` casaria `motos elétricas para adultos` — que e o
    plural da propria familia da moto — e a unica ancora elegivel da maior cabeca
    do nicho sumiria calada.

    DEVOLVE CADEIA VAZIA quando nenhum sinonimo sobra, e isso NAO e falha: e a
    resposta honesta de que aquela pagina nao tem palavra livre para ancorar.
    Quem chama decide o que fazer com o vazio — e nesta ilha o snippet OMITE o
    item, pela mesma disciplina da ausencia da 20.7.
    """
    proprio = (substantivo_proprio or "").strip().lower()
    reservados = set(s for s in substantivos_reservados if s != proprio)
    for sin in sinonimos or []:
        texto = (sin or "").strip()
        if not texto:
            continue
        palavras = re.findall(r"[0-9a-záàâãéêíóôõúüç]+", texto.lower())
        if any(p.startswith(r) for p in palavras for r in reservados):
            continue
        return texto
    return ""


def veredito_da_ancora_de_sinonimo(ancoras_declaradas, ancoras_no_ar):
    """A SEGUNDA METADE DA 30.4 MEDIDA NA TELA, como funcao pura — irma de
    `veredito_do_sinonimo_declarado` (que mede a PALAVRA no corpo) e de
    `veredito_do_cluster_de_entrada` (que mede o LINK de entrada). Esta mede o
    LINK CUJO TEXTO E A PALAVRA, que e o que nenhuma das duas alcanca.

    O QUE ENTRA: `ancoras_declaradas` e `{caminho da casa: texto da ancora}`, com
    o texto ja escolhido por `sinonimo_elegivel_para_ancora`; `ancoras_no_ar` e
    `{caminho da casa: conjunto de textos de ancora que apontam para ela no
    MIOLO de qualquer pagina da ilha}`, com o menu e o rodape JA FORA, pela mesma
    razao da 16.9(b) — navegacao global e verde em todo mundo possivel.

    O DEFEITO QUE ELA EXISTE PARA FECHAR, MEDIDO NO AR EM 24/11/2026 as 16h3xZ e
    19h2xZ, nas SETE URLs que servem miolo: **ZERO** link interno cujo texto de
    ancora seja um dos cinco sinonimos declarados desta ilha. E a ilha prometia o
    contrario POR ESCRITO, em duas oracoes de
    `dados/consultas-de-produto.json`: *"o sinonimo vive no corpo desta pagina, e
    a ancora `bike eletrica` aponta para ca"* e *"carrega `bike eletrica` no corpo
    e na ancora"*. A metade do CORPO passou a ser verdade na revisao 130, no
    mesmo dia; a da ANCORA nunca foi.

    POR QUE A CONTA E POR TEXTO DE ANCORA E NAO POR NUMERO DE LINKS: porque a
    ilha nao tinha falta de link de entrada — a casa da `bike elétrica` recebia
    14 links, medidos no ar, e **todos os 14** com a mesma ancora exata,
    `bicicleta elétrica`. O que faltava era UMA palavra, nao mais um link, e
    portao que conta links aprova esse mundo.

    E O QUE ELA NAO COBRA, dito para ninguem o acrescentar: ela nao cobra DE
    QUAL pagina a ancora sai. A escolha do lugar e decisao de malha e esta
    escrita no REGISTRO.md e no campo `de_onde_sai_a_ancora_de_sinonimo` da
    camada declarada; cobrar o lugar aqui transformaria uma decisao revisavel em
    regua, e a 16.4(c) ja reserva o bloco de irmas para a consulta.
    """
    falhas = []
    if not ancoras_declaradas:
        # POSITIVA DE PROPOSITO (20.8): silencio aqui aprovaria a ilha sem
        # nenhuma ancora declarada, que e exatamente o mundo de 24/11.
        falhas.append("nenhuma ancora de sinonimo declarada: ou a camada declarada perdeu o "
                      "campo, ou este portao nao achou as paginas e esta cego")
        return falhas
    def _mesma(t):
        # ESPACO COLAPSADO E CAIXA FORA, nas DUAS pontas: o rodape desta casca
        # escreve `Bicicleta elétrica` e o miolo `bicicleta elétrica`, e sao a
        # mesma palavra. Portao que exigisse a grafia do HTML cobraria o
        # maiusculo de quem desenhou a tela, nao a palavra da 30.4.
        return " ".join(str(t or "").split()).lower()

    for casa in sorted(ancoras_declaradas):
        esperada = " ".join(str(ancoras_declaradas[casa] or "").split())
        vistas = set(_mesma(v) for v in ancoras_no_ar.get(casa, set()))
        if not esperada:
            continue
        if _mesma(esperada) not in vistas:
            falhas.append("%s declara a ancora de sinonimo %r da 30.4 e NENHUM link de miolo da "
                          "ilha aponta para ela com esse texto — as ancoras vistas sao: %s"
                          % (casa, esperada, ", ".join(sorted(vistas)) or "nenhuma"))
    return falhas


def sem_vitrine_do_repositorio():
    """AS PAGINAS QUE EXISTEM E ESTAO SEM VITRINE, lidas do repositorio.

    Elas moram em `nao_nasceram`, que e o mesmo lugar de onde o snippet le a data
    e o piso delas — e nao em `anuncios-por-consulta`, que tem `publicar: false`
    no manifest e NAO existe como option no ar.
    """
    with open(os.path.join(ILHA, "dados", "vitrine-de-produto.json"), encoding="utf-8") as f:
        d = json.load(f)
    return {r["id"]: r for r in d.get("nao_nasceram", []) if r.get("id")}


def main():
    dizer_as_reguas_ausentes()
    ancoras = ancoras_liberadas()
    cod, urls = urls_do_sitemap()
    if not afirma(cod == 200, "o wp-sitemap.xml nao respondeu 200 (deu %s)" % cod):
        return encerrar()

    fonte = vitrine_do_repositorio()
    afirma(bool(fonte), "dados/vitrine-de-produto.json nao tem pagina nenhuma")

    # AS PAGINAS DE VITRINE SE DESCOBREM PELO CASAMENTO entre o sitemap no ar e
    # os slugs da fonte — nunca por uma lista digitada aqui.
    # O `slug` da fonte e o CAMINHO INTEIRO (`veiculos/patinete-eletrico`), nao a
    # ultima parte — e a primeira versao desta regua comparou a ultima parte e
    # achou ZERO pagina, denunciando-se com "este portao ficou cego" em vez de
    # aprovar em silencio. E o que a 32.5-b pede: regua que nao varre todas diz
    # que nao varreu.
    alvos = []
    for u in urls:
        caminho = u.replace(DOMINIO, "")
        slug = caminho.strip("/")
        if slug in fonte:
            alvos.append((caminho, slug))

    if not afirma(alvos, "nenhuma pagina de vitrine achada no sitemap: este portao ficou cego"):
        return encerrar()
    registro("paginas de vitrine descobertas no sitemap: %d (%s)"
             % (len(alvos), ", ".join(s for _, s in alvos)))

    for caminho, slug in alvos:
        pg = fonte[slug]
        linhas = pg.get("linhas", [])
        cod, html = buscar(caminho)
        if not afirma(cod == 200, "%s nao respondeu 200 (deu %s)" % (caminho, cod)):
            continue
        corpo = corpo_da_pagina(html)

        # (1) O href VAZIO, e ele e medido no HTML INTEIRO e nao so no corpo.
        vazios = len(re.findall(r'href=""', html)) + len(re.findall(r"href=''", html))
        afirma(vazios == 0,
               "%s serve %d href vazio: botao que recarrega a propria pagina" % (caminho, vazios))

        # (2) A LINHA DISCRETA DO PISO, uma vez. A DECISAO E A FUNCAO PURA
        # `veredito_do_piso_da_tabela`, acima; aqui ficam so os FATOS que ela
        # recebe. O que se le no corpo (o link estar servido) continua aqui,
        # porque e fato externo e nao decisao.
        buscas = {str(l.get("url_busca") or "").strip() for l in linhas}
        buscas.discard("")
        quantos = corpo.count(CLASSE_DO_PISO_DA_TABELA)
        nos_cartoes = corpo.count(ROTULO_DO_PISO) - quantos
        for falha in veredito_do_piso_da_tabela(len(buscas), quantos):
            afirma(False, "%s %s" % (caminho, falha))
        if len(buscas) == 1:
            afirma(list(buscas)[0] in corpo,
                   "%s nao serve o piso da 25.2 (%s)" % (caminho, list(buscas)[0]))

        # (2-b) A PRESTACAO DE CONTAS DA RECUSA NAO FALA JARGAO DE MAQUINA, e
        # isto foi medido NO AR, nao suposto: a revisao 99 de 16/11/2026 serviu
        # em `/veiculos/moto-eletrica/` a frase *"20 ofertas, e 15 ficaram de
        # fora: 4 outra_familia_na_cabeca · 3 outra familia de produto ..."* — o
        # SLUG da regua de relevancia, com sublinhado, na frase que presta contas
        # ao leitor. A causa: a trava `outra_familia_na_cabeca` nasceu na mesma
        # passada e o mapa de frases de leitor do `rdm_produto_recusas_html` nao
        # a tinha, e aquele mapa cai no `isset` e imprime a CHAVE.
        #
        # A REGUA E O SUBLINHADO, e ela e barata exatamente por isso: nome de
        # recusa desta ilha e sempre `a_b_c` e frase de leitor nunca tem
        # sublinhado. Toda recusa nova que chegar a tela sem frase cai aqui, e
        # nao so esta.
        texto_das_recusas = ''
        m_rec = re.search(r'A mesma busca devolveu.{0,400}', texto_do_corpo(html), re.S)
        if m_rec:
            texto_das_recusas = m_rec.group(0)
            afirma('_' not in texto_das_recusas,
                   "%s serve JARGAO na prestacao de contas da recusa (nome de recusa sem frase "
                   "de leitor cai no mapa e imprime a chave): %s"
                   % (caminho, texto_das_recusas[:160]))

        # (2-c) A CONTA DA PRESTACAO DE CONTAS FECHA COM A TABELA SERVIDA —
        # item 3 do despacho de 28/12/2026, e a regua vale para TODAS as paginas
        # de vitrine de uma vez, nunca so para a que alguem foi conferir (32.5-b).
        # A DECISAO esta nas tres funcoes puras la em cima; aqui so se entregam
        # os fatos: o portugues que o leitor le e as linhas que a tabela serve.
        linhas_servidas = linhas_de_dado_da_tabela(html)
        numeros_lidos = numeros_da_prestacao(texto_do_corpo(html))
        for falha in veredito_da_conta_da_prestacao(numeros_lidos, linhas_servidas):
            afirma(False, "%s %s" % (caminho, falha))
        if linhas_servidas is not None and numeros_lidos.get("lidas") is not None:
            registro("%s: a conta da prestacao fecha na tela — %d - %d - %d - %d = "
                     "%d, e a tabela serve %d linha(s) de dado"
                     % (caminho, numeros_lidos["lidas"], numeros_lidos["recusadas"],
                        numeros_lidos["desta_leitura"], numeros_lidos["repetidas"],
                        numeros_lidos["lidas"] - numeros_lidos["recusadas"]
                        - numeros_lidos["desta_leitura"] - numeros_lidos["repetidas"],
                        linhas_servidas))
        # E A TABELA SERVIDA CASA COM O REPOSITORIO: este e o trecho que nenhum
        # dos dois portoes media. `teste-conta-da-prestacao.php` compara a frase
        # com `numeros['n']` do arquivo; esta linha compara o ARQUIVO com o que o
        # render pos na tela, e as duas juntas cobrem a travessia inteira.
        if linhas_servidas is not None:
            afirma(linhas_servidas == len(linhas),
                   "%s serve %d linha(s) de dado na tabela e o repositorio traz %d: "
                   "o render e o arquivo discordam"
                   % (caminho, linhas_servidas, len(linhas)))

        # (3) TODO anuncio NOMEADO, e TODO anuncio com saida de compra.
        texto = texto_do_corpo(html)
        for l in linhas:
            # OS DOIS LADOS PASSAM PELA MESMA NORMALIZACAO, nunca um so: regua
            # que normaliza metade reprova a pagina certa (ver `normalizar`).
            nome = normalizar(l.get("nome"))
            afirma(nome in texto,
                   "%s nao nomeia o anuncio %r: a secao 7 manda nomear todo item uma vez"
                   % (caminho, nome[:40]))
            saida = str(l.get("url") or "").strip() or str(l.get("url_busca") or "").strip()
            afirma(saida != "",
                   "%s: o anuncio %r nao tem saida de compra NENHUMA no dado — defeito da 19.1 "
                   "pela 25.2" % (caminho, nome[:40]))
            if saida:
                afirma(saida in corpo,
                       "%s: a saida de compra do anuncio %r nao esta no ar" % (caminho, nome[:40]))
        afirma("rdm-tabela" in corpo, "%s nao serve a tabela pre-renderizada (32.1 item 6)" % caminho)
        afirma("sem link de compra hoje" not in corpo,
               "%s serve celula 'sem link de compra hoje': ha anuncio sem saida no ar" % caminho)

        # (3-b) A COLUNA DA CARGA MAXIMA — 03/11/2026, e as quatro afirmacoes
        # abaixo existem por um defeito MEDIDO NO AR naquele dia: esta pagina
        # servia, na dobra "Qual escolher", a frase declarada "a carga maxima
        # declarada e o primeiro filtro, e ela QUASE NUNCA ESTA NO TITULO",
        # enquanto SEIS dos DEZESSEIS anuncios dela a declaravam no titulo, de 60
        # a 150 kg. Nenhum portao podia pegar aquilo, porque nenhum comparava a
        # prosa declarada com o que a regua le dos titulos.
        afirma("Carga máxima no título" in corpo,
               "%s nao serve a coluna de carga maxima da tabela" % caminho)
        celulas = corpo.count('class="rdm-tabela-carga"')
        afirma(celulas == len(linhas),
               "%s serve %d celula(s) de carga para %d linha(s): a coluna nao cobre a tabela"
               % (caminho, celulas, len(linhas)))
        # A FRASE E A CONTADA, byte por byte. Se a camada declarada voltar a
        # escrever a mao o estado do catalogo, o molde deixa de ser preenchido com
        # ela e esta afirmacao fica vermelha.
        frase = str(pg["numeros"].get("frase_da_carga") or "")
        afirma(frase != "", "%s: a vitrine do repositorio nao tem frase_da_carga" % caminho)
        afirma(normalizar(frase) in normalizar(texto),
               "%s nao serve a frase contada da carga: %r" % (caminho, frase[:70]))
        # A FRASE CONTADA DO PIVO DA F1 — 04/11/2026, e e a contagem que mais
        # vale nesta ilha: hoje ZERO dos 22 anuncios que ela publica diz se o
        # veiculo tem acelerador, que e o que decide se precisa de habilitacao.
        pivo = str(pg["numeros"].get("frase_do_pivo") or "")
        afirma(pivo != "", "%s: a vitrine do repositorio nao tem frase_do_pivo" % caminho)
        afirma(normalizar(pivo) in normalizar(texto),
               "%s nao serve a frase contada do pivo da F1: %r" % (caminho, pivo[:70]))
        dobr = str(pg["numeros"].get("frase_do_dobravel") or "")
        afirma(dobr != "", "%s: a vitrine do repositorio nao tem frase_do_dobravel" % caminho)

        # A CLASSE, NAO A FRASE APOSENTADA. A versao anterior desta afirmacao
        # nomeava "quase nunca esta no titulo" e vigiava SO as filhas; a mesma
        # frase viveu um dia na secao mae por isso. A varredura esta numa funcao
        # unica, chamada daqui E de `conferir_a_mae`.
        conferir_quantificadores(caminho, texto, ancoras)

        # (4) rel e target em TODO link de afiliado.
        for a in re.findall(r"<a[^>]*s\.shopee\.com\.br[^>]*>", corpo):
            afirma('rel="sponsored noopener"' in a,
                   "%s: link de afiliado sem rel sponsored: %s" % (caminho, a[:90]))
            afirma('target="_blank"' in a,
                   "%s: link de afiliado sem target _blank: %s" % (caminho, a[:90]))

        # (5) O JSON-LD, que e o lugar mais silencioso dos tres: `"url": ""` numa
        #     `Offer` e dado estruturado invalido que olho humano nao ve.
        ofertas = 0
        com_disponibilidade = 0
        com_data = 0
        for bloco in re.findall(
                r'<script type="application/ld\+json"[^>]*>(.*?)</script>', html, re.S):
            try:
                dado = json.loads(bloco)
            except Exception:
                afirma(False, "%s serve JSON-LD que nao parseia" % caminho)
                continue
            if not isinstance(dado, dict) or dado.get("@type") != "ItemList":
                continue
            itens = dado.get("itemListElement") or []
            afirma(len(itens) == len(linhas),
                   "%s: o ItemList tem %d itens e a vitrine tem %d linhas"
                   % (caminho, len(itens), len(linhas)))
            for i, it in enumerate(itens):
                of = ((it or {}).get("item") or {}).get("offers") or {}
                if not of:
                    continue
                ofertas += 1
                afirma(str(of.get("url") or "").strip() != "",
                       "%s: uma Offer do JSON-LD esta com url vazia" % caminho)
                if of.get("availability"):
                    com_disponibilidade += 1
                # A OFERTA DATADA, NO AR — 12/11/2026. A regua e a mesma que o
                # `teste-oferta-datada.php` aplica do chao sobre a funcao; aqui
                # ela mede o que o WordPress SERVIU, que e a camada que a visao
                # geral de IA ingere sem abrir a pagina (32.4-c). A data
                # esperada sai da linha da vitrine de MESMA POSICAO — o
                # `ItemList` e ordenado pela mesma lista, e a afirmacao de
                # contagem logo acima e o que torna o pareamento por indice
                # legitimo.
                esperada = ""
                if i < len(linhas):
                    esperada = str(linhas[i].get("preco_colhido_em") or "")
                afirma("priceValidUntil" not in of,
                       "%s: uma Offer declara priceValidUntil — validade FUTURA que esta ilha "
                       "nao mediu" % caminho)
                if not esperada:
                    afirma("priceSpecification" not in of,
                           "%s: a linha %d nao tem data de coleta e a Offer serve uma "
                           "priceSpecification" % (caminho, i + 1))
                    continue
                ps = of.get("priceSpecification") or {}
                afirma(bool(ps),
                       "%s: a Offer da linha %d serve `price` CRU, sem a data da coleta, "
                       "enquanto a tela diz %r ao lado do mesmo numero"
                       % (caminho, i + 1, linhas[i].get("preco_nota")))
                if not ps:
                    continue
                com_data += 1
                afirma(ps.get("@type") == "UnitPriceSpecification",
                       "%s: a priceSpecification da linha %d nao e UnitPriceSpecification"
                       % (caminho, i + 1))
                afirma(ps.get("validFrom") == esperada,
                       "%s: o `validFrom` da linha %d e %r e a data da coleta e %r"
                       % (caminho, i + 1, ps.get("validFrom"), esperada))
                afirma(ps.get("price") == of.get("price"),
                       "%s: os dois `price` da Offer da linha %d discordam (%r e %r)"
                       % (caminho, i + 1, of.get("price"), ps.get("price")))
                # AS DUAS SUPERFICIES DIZEM A MESMA DATA, no HTML servido: a
                # frase que o leitor le e o campo que a maquina recebe. Enquanto
                # a data existia so em portugues, nao havia como afirmar isto.
                br = "%s/%s/%s" % (esperada[8:10], esperada[5:7], esperada[0:4])
                afirma(br in str(linhas[i].get("preco_nota") or ""),
                       "%s: a nota da tela da linha %d (%r) nao diz a data que o JSON-LD serve "
                       "(%s)" % (caminho, i + 1, linhas[i].get("preco_nota"), br))
                afirma(br in corpo,
                       "%s: a data %s do `validFrom` da linha %d nao aparece no corpo servido — "
                       "a tela e o dado divergiram" % (caminho, br, i + 1))
        afirma(ofertas == len(linhas),
               "%s: o JSON-LD serve %d Offer(s) e a vitrine tem %d linhas"
               % (caminho, ofertas, len(linhas)))
        # ZERO, E ESTE ZERO E A REGRA E NAO UM ACIDENTE DO DADO DE HOJE.
        # Ate 12/11/2026 esta afirmacao cobrava `availability` em toda linha com
        # ficha. Ficha EXISTIR nao e estar VENDENDO: a garantia desta ilha e
        # "nenhuma ficha foi medida esgotada na ULTIMA LEITURA" — afirmacao
        # datada, e `availability` nao tem data. A ronda de 11/11/2026 achou UMA
        # ficha esgotada entre 24.
        com_ficha = sum(1 for l in linhas if str(l.get("url") or "").strip())
        afirma(com_disponibilidade == 0,
               "%s: %d Offer(s) declaram availability — promessa de estoque no presente do "
               "indicativo sobre leitura de dias atras" % (caminho, com_disponibilidade))
        afirma(com_data == ofertas,
               "%s: %d de %d Offer(s) dizem a data do preco" % (caminho, com_data, ofertas))

        # (5-b) O ENVELOPE DA LISTA, que e o que a secao (5) acima NAO olha.
        #       Ela desce fundo na `Offer` de dentro de cada item e trata a
        #       lista como uma CONTAGEM. O que a lista declara de fora —
        #       `name`, `description`, `numberOfItems`, a `position` de cada
        #       degrau e o `@type` dos dois niveis — nao tinha portao nenhum, e
        #       a `description` dela e IDENTICA a `meta name=description` da
        #       mesma pagina: duas declaracoes do mesmo fato, que pela 20.7
        #       "comecam iguais e so uma sobe". A regra inteira e o motivo estao
        #       em `teste-envelope-do-itemlist.py`.
        if _REGUA_DO_ENVELOPE is None:
            registro("%s: o envelope do ItemList NAO foi medido (%s)"
                     % (caminho, _POR_QUE_SEM_ENVELOPE))
        else:
            _tela = _REGUA_DO_ENVELOPE.declaracoes_da_pagina(html)
            _listas = _REGUA_DO_ENVELOPE.itemlists_do_html(html)
            afirma(len(_listas) == 1,
                   "%s: serve %d ItemList e a pagina de vitrine tem UMA lista"
                   % (caminho, len(_listas)))
            for _i, _lista in _listas:
                _maus_env = (_REGUA_DO_ENVELOPE.problemas_do_envelope(
                                 caminho, _lista, _tela, linhas)
                             + _REGUA_DO_ENVELOPE.problemas_da_foto_na_tela(
                                 caminho, _lista, html, linhas))
                afirma(not _maus_env,
                       "%s: %d problema(s) no ENVELOPE do ItemList. O primeiro: %s"
                       % (caminho, len(_maus_env),
                          _maus_env[0] if _maus_env else ""))
            for _i, _lista in _listas:
                _na_tela, _declaradas = _REGUA_DO_ENVELOPE.fotos_na_tela(
                    _lista, html, linhas)
                registro("%s: %d de %d foto(s) declarada(s) estao na tela — o "
                         "carrossel tem teto pela 32.1 e a tabela da secao 7 nao "
                         "leva foto, entao o numero menor e o estado certo"
                         % (caminho, _na_tela, _declaradas))
            registro("%s: envelope do ItemList medido em %d lista(s) (name x h1, "
                     "description x meta x og, numberOfItems, posicoes 1..N, tipos "
                     "dos dois niveis, pareamento por posicao com a fonte e a foto)"
                     % (caminho, len(_listas)))

        registro("%s: %d linha(s), %d com ficha, %d href vazio, piso da tabela %dx, a MESMA frase "
                 "%dx nos cartoes do carrossel, %d Offer(s) (%d com availability, %d datadas)"
                 % (caminho, len(linhas), com_ficha, vazios, quantos, nos_cartoes, ofertas,
                    com_disponibilidade, com_data))

    conferir_as_sem_vitrine(urls)
    conferir_os_sinonimos(urls)
    conferir_a_mae(urls, fonte, ancoras)
    conferir_o_cluster_de_entrada(urls, fonte)

    registro("NAO MEDIDO AQUI: pixel. A 32.5 e trabalho de "
             "conferir-32-5-no-navegador.mjs, que abre a pagina a 390 px num navegador.")
    return encerrar()


def conferir_o_cluster_de_entrada(urls, fonte):
    """A 16.4(f) E A 16.9(b) NO HTML SERVIDO — a conta na direcao de QUEM APONTA,
    com o menu e o rodape FORA (23/11/2026).

    ELE ABRE TODA URL DO SITEMAP, e nao so as da secao: link de entrada pode vir
    de qualquer pagina da ilha, e varrer so as filhas mediria o grafo pela metade
    — a mesma cegueira da 32.5-b ("regua que nao varre todas certifica a pagina
    que o autor abriu").

    A DECISAO E A FUNCAO PURA `veredito_do_cluster_de_entrada`, acima; aqui ficam
    so os FATOS que ela recebe: quem aponta para quem no `<main>`.
    """
    mae = "/" + SECAO + "/"
    if not afirma(DOMINIO + mae in urls,
                  "a secao mae %s nao esta no wp-sitemap.xml: sem ela nao ha cluster" % mae):
        return

    # AS FILHAS SE DESCOBREM, NUNCA SE LISTAM: as com vitrine saem de `fonte` e as
    # degradadas de `nao_nasceram`, e as duas listas sao cruzadas com o sitemap no
    # ar. Consulta declarada que nunca nasceu nao tem pagina e nao entra.
    filhas = set()
    for slug in fonte:
        if DOMINIO + "/" + slug + "/" in urls:
            filhas.add("/" + slug + "/")
    for ident in sem_vitrine_do_repositorio():
        caminho = "/" + SECAO + "/" + ident + "/"
        if DOMINIO + caminho in urls:
            filhas.add(caminho)

    aponta_de = {}
    ancoras_de = {}
    sem_main = []
    for u in sorted(urls):
        caminho = u.replace(DOMINIO, "") or "/"
        cod, html = buscar(caminho)
        if cod != 200:
            afirma(False, "%s nao respondeu 200 na leitura do cluster (deu %s)" % (caminho, cod))
            continue
        miolo = miolo_da_pagina(html)
        if not miolo:
            # A AUSENCIA SE DIZ (20.8): sem `<main>` este portao NAO cai no corpo
            # inteiro, porque ali o menu volta a contar e a regua fica verde em
            # qualquer mundo. Pagina sem miolo e pagina nao medida.
            sem_main.append(caminho)
            continue
        aponta_de[caminho] = caminhos_internos(miolo)
        # A ANCORA SAI DA MESMA LEITURA, de proposito: abrir as 11 URLs duas
        # vezes para medir duas coisas do mesmo miolo dobraria a leitura de rede
        # sem medir nada a mais, e a 20.2 manda a conferencia ser barata.
        ancoras_de[caminho] = ancoras_internas(miolo)

    afirma(not sem_main,
           "sem `<main>` no HTML servido, logo sem miolo para medir o cluster: %s"
           % ", ".join(sem_main))

    quem_aponta = {}
    for origem, destinos in aponta_de.items():
        for d in destinos:
            quem_aponta.setdefault(d, set()).add(origem)

    for falha in veredito_do_cluster_de_entrada(mae, sorted(filhas), quem_aponta):
        afirma(False, "cluster: %s" % falha)

    # =====================================================================
    # TODA URL DO SITEMAP, E NAO SO AS FILHAS (04/12/2026, item 3 do despacho)
    # =====================================================================
    # A conta acima julga `filhas`, que nasce da vitrine mais as degradadas — e
    # `/para-lojas/` nasceu orfa em 04/12 sem nenhum portao poder reprova-la,
    # porque pagina que nao e de produto esta ausente daquela lista por
    # definicao. Os ALVOS desta segunda conta saem do `wp-sitemap.xml` NO AR,
    # que e a unica lista que nao depende do dado que o portao julga.
    caminhos_no_ar = {(u.replace(DOMINIO, "") or "/") for u in urls}
    for falha in veredito_da_entrada_de_toda_url(caminhos_no_ar, quem_aponta):
        afirma(False, "cluster (toda URL do sitemap): %s" % falha)

    registro("entrada de miolo medida em TODA URL do sitemap (%d), menu e rodape FORA: %s"
             % (len(caminhos_no_ar),
                " · ".join("%s recebe %d" % (c, len(quem_aponta.get(c, set()) - {c}))
                           for c in sorted(caminhos_no_ar))))

    registro("cluster de entrada medido no `<main>` de %d URL(s) (menu e rodape FORA): "
             "%s" % (len(aponta_de),
                     " · ".join("%s recebe %d" % (f, len(quem_aponta.get(f, set()) - {f}))
                                for f in sorted(filhas))))

    # =====================================================================
    # A SEGUNDA METADE DA 30.4: A ANCORA, NA MESMA LEITURA (24/11/2026)
    # =====================================================================
    # A conta acima aprova, com nota cheia, a ilha em que as tres filhas recebem
    # cinco links cada e TODOS com o mesmo texto — que era o mundo no ar hoje de
    # manha: 14 links na casa da `bike eletrica`, 14 vezes `bicicleta eletrica`,
    # zero sinonimo. A decisao e a funcao pura `veredito_da_ancora_de_sinonimo`.
    declaradas = {}
    for pagina in (editorial_do_repositorio().get("paginas") or []):
        ident = (pagina.get("id") or "").strip()
        ancora = (pagina.get("ancora_de_sinonimo") or "").strip()
        if not ident or not ancora:
            continue
        caminho = "/" + SECAO + "/" + ident + "/"
        if caminho in filhas:
            declaradas[caminho] = ancora

    # QUEM APONTA COM QUE TEXTO, da pagina de ORIGEM para a casa — e o auto-aponte
    # sai fora pela mesma razao da conta de entrada: ancora de uma pagina para
    # ela mesma nao distribui nada.
    ancoras_no_ar = {}
    for origem, mapa in ancoras_de.items():
        for destino, textos in mapa.items():
            if destino == origem:
                continue
            ancoras_no_ar.setdefault(destino, set()).update(textos)

    for falha in veredito_da_ancora_de_sinonimo(declaradas, ancoras_no_ar):
        afirma(False, "ancora de sinonimo: %s" % falha)

    # E DE ONDE ELA SAI, DITO NO REGISTRO E NAO COBRADO COMO REGUA (a funcao pura
    # diz por que): quem le o relatorio precisa saber se o link veio da ferramenta
    # ou se alguem o pos na mae por engano.
    for casa in sorted(declaradas):
        quem = sorted(o for o, mapa in ancoras_de.items()
                      if o != casa
                      and any(" ".join(t.split()).lower()
                              == " ".join(declaradas[casa].split()).lower()
                              for t in mapa.get(casa, set())))
        registro("ancora de sinonimo %r -> %s, servida no miolo de: %s"
                 % (declaradas[casa], casa, ", ".join(quem) or "NENHUMA pagina"))


def conferir_as_sem_vitrine(urls):
    """AS PAGINAS QUE EXISTEM E ESTAO SEM VITRINE — e ate 19/11/2026 este portao
    NAO AS ABRIA.

    Os `alvos` de `main()` saem do casamento entre o sitemap e `vitrine['paginas']`,
    e e desse lugar que a pagina sem vitrine esta ausente POR DEFINICAO. O portao
    media 425 afirmacoes em duas paginas e a terceira — a de maior volume do nicho,
    823 mil buscas/mes — nao era aberta. Nao era afirmacao virada de lado como a de
    17/11: era pagina fora da lista, que e a cegueira que a 32.5-b nomeia.

    ELA DESCOBRE AS PAGINAS, NUNCA AS LISTA (32.5-b): o cruzamento e entre
    `nao_nasceram` do repositorio e o `wp-sitemap.xml` no ar, e id que nao aparece
    no sitemap vira REGISTRO em vez de aprovar em silencio — consulta declarada que
    nunca nasceu (`scooter-eletrica`) nao tem pagina, e exigir piso dela reprovaria
    o mundo certo.
    """
    sem = sem_vitrine_do_repositorio()
    ed = editorial_do_repositorio()
    if not sem:
        registro("nenhuma pagina em `nao_nasceram`: todas as consultas declaradas tem vitrine "
                 "hoje, e as afirmacoes do piso sem vitrine NAO foram exercitadas nesta passada")
        return

    for pid, reg in sorted(sem.items()):
        caminho = "/%s/%s/" % (SECAO, pid)
        if DOMINIO + caminho not in urls:
            registro("%s esta em `nao_nasceram` e NAO esta no wp-sitemap.xml: consulta sem "
                     "pagina no ar, nada a conferir (causa gravada: %s)"
                     % (caminho, reg.get("causa")))
            continue

        cod, html = buscar(caminho)
        if not afirma(cod == 200, "%s nao respondeu 200 (deu %s)" % (caminho, cod)):
            continue
        corpo = corpo_da_pagina(html)

        # (1) A CAIXA DE AUSENCIA E O QUE ESTA PAGINA SERVE. Se ela nao estiver
        # ali, a pagina nao esta no estado que este portao julga, e aprovar as
        # afirmacoes do piso sobre outro estado seria medir a coisa errada.
        afirma(CLASSE_DA_CAIXA_DE_AUSENCIA in corpo,
               "%s esta em `nao_nasceram` e NAO serve a caixa de ausencia: a fonte e a tela "
               "discordam sobre o estado desta pagina" % caminho)

        # (2) ZERO href VAZIO, no HTML INTEIRO — a mesma regua das paginas com
        # vitrine, e aqui ela e o que impede a linha do piso de nascer como um
        # botao que recarrega a propria pagina.
        vazios = len(re.findall(r'href=""', html)) + len(re.findall(r"href=''", html))
        afirma(vazios == 0,
               "%s serve %d href vazio: botao que recarrega a propria pagina" % (caminho, vazios))

        # (3) O PISO DA 25.2. A DECISAO E A FUNCAO PURA
        # `veredito_do_piso_sem_vitrine`; aqui ficam so os FATOS que ela recebe.
        piso = reg.get("piso_da_busca") or {}
        url = str(piso.get("url_busca") or "").strip()
        quantos = corpo.count(CLASSE_DO_PISO_DA_CAIXA)
        for falha in veredito_do_piso_sem_vitrine(bool(url), quantos):
            afirma(False, "%s %s" % (caminho, falha))

        if url:
            # (3-a) O LINK SERVIDO E O DA FONTE, e nao um parecido: `url_busca` e
            # o link ENCURTADO, que e quem carrega o `sub_id_1` desta ilha (25.8).
            afirma(url in corpo,
                   "%s nao serve o piso da 25.2 que a fonte tem (%s)" % (caminho, url))
            # (3-b) `rel="sponsored"` NO LINK DO PISO, cobrado no pedaco de HTML
            # do proprio link e nao na pagina inteira — `sponsored` em qualquer
            # lugar do HTML nao prova nada sobre ESTE link (a cicatriz da 20.7).
            m = re.search(r'<a[^>]+href="%s"[^>]*>' % re.escape(url), corpo)
            if afirma(m is not None,
                      "%s serve a URL do piso e nao como `<a href>`: link de compra tem de "
                      "ser link" % caminho):
                tag = m.group(0)
                afirma("sponsored" in tag,
                       "%s serve o piso sem `rel=\"sponsored\"`: a 25.8 e literal, e link de "
                       "afiliado sem rel e o que faz o Google ler a ilha como editorial "
                       "(tag servida: %s)" % (caminho, tag))
                afirma("noopener" in tag,
                       "%s serve o piso sem `noopener` (tag servida: %s)" % (caminho, tag))
            # (3-c) O `sub_id_1` DA ILHA, conferido na FONTE: ele viaja DENTRO do
            # link encurtado, entao nao se le no HTML — o que se pode cobrar aqui
            # e que a fonte do link servido o declare, e nunca outro.
            if SUB_ID_1 is None:
                registro("%s: `sub_id_1` NAO MEDIDO — nao consegui ler a constante do dono do "
                         "campo (coletar-piso-da-vitrine.py): %s" % (caminho, _POR_QUE_SEM_SUB_ID))
            else:
                afirma(piso.get("sub_id_1") == SUB_ID_1,
                       "%s serve um piso cujo `sub_id_1` e %r, e nesta ilha ele e sempre %r "
                       "(25.8)" % (caminho, piso.get("sub_id_1"), SUB_ID_1))
            afirma(url.startswith("https://s.shopee.com.br/"),
                   "%s serve um piso que NAO e link encurtado: %s" % (caminho, url))

        # (4) A VOZ DECLARADA DESTA PAGINA CHEGA A TELA (20/11/2026).
        #
        # O DEFEITO QUE ESTA AFIRMACAO EXISTE PARA IMPEDIR FOI MEDIDO NO AR as
        # 13h3xZ de 20/11/2026, na revisao 116: esta pagina — 823 mil buscas/mes,
        # a maior cabeca do nicho — servia 3.303 caracteres de corpo, ZERO par de
        # pergunta frequente e ZERO `FAQPage`, contra CINCO pares em cada irma,
        # enquanto `dados/paginas-de-produto.json` declarava para ela o que e e o
        # que nao e, o como sabemos e seis perguntas. A voz inteira morava DENTRO
        # do bloco que nao nasce abaixo do piso da 30.2 — a mesma familia do piso
        # da busca de 19/11, um andar acima.
        #
        # E ELE NAO ERA VISIVEL POR NENHUMA REGUA DAQUI: as afirmacoes (1) a (3)
        # julgam a caixa de ausencia e o piso, e as duas estavam CERTAS. O que
        # faltava nao era afirmacao virada de lado: era a pergunta nunca feita.
        if VOZ_SEM_VITRINE is None:
            registro("%s: a voz declarada NAO FOI MEDIDA — nao consegui importar a regua do "
                     "dono da camada declarada: %s" % (caminho, _POR_QUE_SEM_VOZ))
        else:
            declarada = None
            for p in ed.get("paginas") or []:
                if str(p.get("id") or "") == pid:
                    declarada = p
                    break
            if not afirma(declarada is not None,
                          "%s esta em `nao_nasceram` e NAO tem pagina na camada declarada: "
                          "sem declaracao ela nao teria nem `h1`" % caminho):
                continue
            voz = VOZ_SEM_VITRINE(ed, declarada)

            # (4-a) TODA STRING SERVIVEL ESTA NO CORPO. A conta e por string e
            # nao por bloco: bloco presente com uma frase faltando passaria uma
            # afirmacao de presenca e perderia a frase.
            texto = texto_do_corpo(html)
            faltando = []
            total = 0
            for campo, itens in sorted(voz.items()):
                for item in itens:
                    partes = ([item["pergunta"], item["resposta"]]
                              if isinstance(item, dict) else [item])
                    for t in partes:
                        total += 1
                        if normalizar(t) not in texto:
                            faltando.append("%s: %s" % (campo, t[:70]))
            afirma(not faltando,
                   "%s declara %d string(s) servivel(eis) sem vitrine e NAO serve %d delas: %s"
                   % (caminho, total, len(faltando), " | ".join(faltando[:4])))
            afirma(total > 0,
                   "%s nao tem UMA string servivel sem vitrine: a pagina iria ao ar como o "
                   "toco de 18/11, e a trava do arquivo tinha de ter pegado antes" % caminho)

            # (4-b) O `FAQPage` TEM UM PAR POR PERGUNTA SERVIDA, e os textos sao
            # os MESMOS da tela (32.4). Camada da maquina afirmando mais do que a
            # tela e a 32.4-c com o sinal invertido.
            pares = voz.get("perguntas") or []
            faqs = [b for b in jsonld_da_pagina(html) if b.get("@type") == "FAQPage"]
            if pares:
                if afirma(len(faqs) == 1,
                          "%s serve %d FAQPage e devia servir UM: ela serve %d pergunta(s) na "
                          "tela" % (caminho, len(faqs), len(pares))):
                    mains = faqs[0].get("mainEntity") or []
                    afirma(len(mains) == len(pares),
                           "%s serve %d par(es) no FAQPage e %d pergunta(s) na tela"
                           % (caminho, len(mains), len(pares)))
                    nomes_tela = [normalizar(p["pergunta"]) for p in pares]
                    nomes_ld = [normalizar(m.get("name") or "") for m in mains]
                    afirma(nomes_ld == nomes_tela,
                           "%s serve, no FAQPage, perguntas que nao sao as da tela na mesma "
                           "ordem" % caminho)
                    for m, p in zip(mains, pares):
                        texto = ((m.get("acceptedAnswer") or {}).get("text") or "")
                        afirma(normalizar(texto) == normalizar(p["resposta"]),
                               "%s: a resposta do FAQPage de %r nao e a da tela, letra por "
                               "letra" % (caminho, p["pergunta"][:50]))
            else:
                afirma(not faqs,
                       "%s serve FAQPage sem UMA pergunta na tela: dado estruturado afirmando "
                       "o que a tela nao afirma" % caminho)

            registro("%s: voz declarada sem vitrine — %d string(s) servida(s), %d par(es) de "
                     "pergunta com FAQPage" % (caminho, total, len(pares)))

        registro("%s: SEM vitrine (causa: %s) · caixa de ausencia servida · linha do piso %dx · "
                 "piso na fonte: %s" % (caminho, reg.get("causa"), quantos, url or "NENHUM"))


def conferir_a_mae(urls, fonte, ancoras):
    """A SECAO MAE, que nao tinha portao de ar nenhum ate 02/11/2026.

    O numero da caixa dela e AGREGADO das filhas, entao ele se confere de um jeito
    que nenhuma outra pagina desta ilha permite: somando a fonte do repositorio e
    comparando com o que a tela diz. Numero de tela contado contra a fonte e a
    unica forma de a secao 8 ser obedecida numa pagina que fala do estado do banco.
    """
    caminho = "/veiculos/"
    if not afirma(DOMINIO + caminho in urls,
                  "a secao mae nao esta no wp-sitemap.xml"):
        return

    cod, html = buscar(caminho)
    if not afirma(cod == 200, "%s nao respondeu 200 (deu %s)" % (caminho, cod)):
        return
    corpo = corpo_da_pagina(html)

    # (a) A CAIXA DE RESPOSTA EXISTE. Ate 02/11 ela NAO existia, e o portao de
    #     pixel listava esta pagina como "sem componente de molde nenhum" — o que
    #     significa que os 700 px da 32.5 nunca a julgaram (32.5-c).
    # A CAIXA SE CONTA PELO CONTEINER, NUNCA PELO PREFIXO DA CLASSE, e esta regua
    # aprendeu isso REPROVANDO A PAGINA CERTA na primeira passada depois do
    # desembarque: `class="rdm-molde-caixa` casa tambem
    # `rdm-molde-caixa-rotulo`, `-numero`, `-unidade` e cada `-frase`, entao uma
    # caixa sa com tres frases contava SETE. E a mesma pedra da linha do piso da
    # tabela ("se conta pela CLASSE, nunca pela frase") com o sinal invertido —
    # aqui a classe e prefixo de outras seis. Portao que reprova pagina certa e o
    # caminho mais curto para alguem passar a ignora-lo (20.5).
    caixas = len(re.findall(r'class="rdm-molde-caixa rdm-molde-caixa-(?:verde|alerta|neutro)"',
                            corpo))
    afirma(caixas == 1,
           "%s serve %d caixa de resposta do molde (a 32.2 pede uma)" % (caminho, caixas))

    # (b) E ELA VEM ANTES DOS CARTOES. "Caixa no topo" e ordem, nao presenca:
    #     caixa depois da lista passaria a afirmacao (a) e reprovaria a 32.2.
    i_caixa = corpo.find("rdm-molde-caixa")
    i_cartoes = corpo.find('class="rdm-cartoes"')
    afirma(i_caixa != -1 and i_cartoes != -1 and i_caixa < i_cartoes,
           "%s nao serve a caixa de resposta ANTES dos cartoes das familias" % caminho)

    # (c) O NUMERO DA CAIXA E A SOMA DAS FILHAS PUBLICADAS, contada da fonte.
    #     So entram as familias que estao no sitemap: a vitrine pode trazer uma
    #     familia que ainda nao desembarcou, e somar o que a tela nao mostra seria
    #     cobrar da pagina um numero que ela nao tem como ter.
    no_ar = [p for slug, p in fonte.items()
             if DOMINIO + "/" + slug + "/" in urls]
    soma = sum(int(p.get("numeros", {}).get("n") or 0) for p in no_ar)
    m = re.search(r'class="rdm-molde-caixa-numero"[^>]*>\s*<span class="rdm-num">([^<]+)</span>',
                  corpo)
    if afirma(m is not None, "%s nao serve o numero da caixa em Mono" % caminho):
        afirma(normalizar(m.group(1)) == str(soma),
               "%s diz %r anuncios na caixa e a fonte das %d familia(s) no ar soma %d"
               % (caminho, normalizar(m.group(1)), len(no_ar), soma))

    # (d) NENHUM MOLDE CRU NA TELA. A prosa da caixa vem da camada declarada com
    #     moldes, e molde que o preenchedor nao conhece sai literal para quem le —
    #     a cicatriz que `teste-institucional.py` ja cobra na irma institucional.
    crus = re.findall(r"\{[A-Z_]{2,}\}", texto_do_corpo(html))
    afirma(not crus, "%s serve molde cru na tela: %s" % (caminho, ", ".join(sorted(set(crus)))))

    # (d-2) A CLASSE, NA MAE, PELA MESMA FUNCAO QUE JULGA AS FILHAS — 04/11/2026.
    #     Esta e a afirmacao que faltava, e a falta tem data: a frase declarada
    #     "o filtro que quase ninguem olha e que QUASE NUNCA ESTA NO TITULO" foi
    #     aposentada da pagina do patinete em 03/11 e serviu NESTA pagina o dia
    #     inteiro depois disso, com SEIS dos DEZESSEIS anuncios da filha
    #     declarando a carga no titulo. O portao escrito em 03/11 para impedir o
    #     retorno dela nomeava a frase e vivia no laco das FILHAS.
    conferir_quantificadores(caminho, texto_do_corpo(html), ancoras)

    # (d-3) A FRASE DA CARGA DA MAE E A CONTADA, AGREGADA DAS FILHAS NO AR, e ela
    #     se recalcula aqui da fonte em vez de ser lida de campo gravado — a mae
    #     nao tem arquivo gerado, o numero dela nasce em PHP na hora de servir.
    declaram = sum(int(p.get("numeros", {}).get("declaram_carga") or 0) for p in no_ar)
    valores = [p["numeros"][k] for p in no_ar for k in ("carga_de", "carga_ate")
               if p.get("numeros", {}).get(k) is not None]
    if declaram and valores:
        menor, maior = min(valores), max(valores)
        esperado = ("%d dos %d anúncios desta seção declaram a carga máxima no título"
                    % (declaram, soma))
        afirma(normalizar(esperado) in normalizar(texto_do_corpo(html)),
               "%s nao serve a contagem agregada da carga: %r" % (caminho, esperado))
        afirma(("de %d a %d kg" % (menor, maior)) in texto_do_corpo(html),
               "%s nao serve a faixa agregada da carga (de %d a %d kg)"
               % (caminho, menor, maior))
    else:
        afirma(("Nenhum dos %d" % soma) in texto_do_corpo(html),
               "%s: nenhuma filha declara carga e a mae nao diz isso" % caminho)

    # (e) O BOTAO DE CADA FAMILIA CAI NO BLOCO DE COMPRA DELA, e o alvo existe.
    #     Link interno para 404 e o defeito que a casca desta ilha publica a rota
    #     `/casca` para ninguem precisar adivinhar.
    botoes = re.findall(r'<a class="rdm-molde-cartao-botao" href="([^"]+)"', corpo)
    afirma(len(botoes) == len(no_ar),
           "%s serve %d botao de familia para %d familia(s) no ar"
           % (caminho, len(botoes), len(no_ar)))
    for u in botoes:
        afirma(u.endswith("#comprar"),
               "%s: o botao da familia nao cai no bloco de compra: %s" % (caminho, u))
        afirma(u.split("#")[0] in urls,
               "%s: o botao da familia aponta para fora do sitemap: %s" % (caminho, u))

    # (f) ZERO href VAZIO e ZERO LINK PATROCINADO. A mae nao vende nada; link de
    #     afiliado FORA de um bloco de compra e reprovacao no portao de pixel,
    #     porque sem o componente o teto de 1.400 px nao teria o que medir.
    vazios = len(re.findall(r'href=""', html)) + len(re.findall(r"href=''", html))
    afirma(vazios == 0, "%s serve %d href vazio" % (caminho, vazios))
    patrocinados = len(re.findall(r'rel="[^"]*sponsored', html))
    afirma(patrocinados == 0,
           "%s serve %d link patrocinado e nao tem bloco de compra" % (caminho, patrocinados))

    registro("%s: %d caixa de resposta (numero %s = soma das %d familia(s) no ar), "
             "%d botao(oes) de familia para o #comprar da filha, %d molde cru, "
             "%d link patrocinado"
             % (caminho, caixas, m.group(1) if m else "?", len(no_ar),
                len(botoes), len(crus), patrocinados))


def conferir_os_sinonimos(urls):
    """O SINONIMO DA 30.4 NA TELA — nasceu em 24/11/2026 as 16h3xZ.

    ELA DESCOBRE AS PAGINAS, NUNCA AS LISTA (32.5-b, e o item 2 da 32.9): os
    alvos saem de `dados/consultas-de-produto.json`, que e o arquivo DECLARADO
    onde o campo mora, cruzado com o `wp-sitemap.xml` no ar. Lista no codigo
    envelhece calada no dia em que a camada declarada ganha consulta nova.

    E ELA ALCANCA OS DOIS ESTADOS DE PAGINA. As outras reguas desta ilha se
    partem em duas — `main()` cobra a pagina com vitrine e
    `conferir_as_sem_vitrine()` cobra a degradada —, e o defeito de 24/11 estava
    um de cada lado: o sinonimo ausente na degradada (moto) e o sinonimo servido
    pelo titulo do anuncio na completa (patinete). Cobrar isto em UM lugar e o
    que impede a regua de aprovar a pagina que trocou de estado.
    """
    if VOZ_SEM_VITRINE is None:
        registro("SINONIMOS NAO MEDIDOS: nao consegui importar `voz_sem_vitrine` do dono da "
                 "camada declarada: %s" % _POR_QUE_SEM_VOZ)
        return

    try:
        decl = consultas_do_repositorio()
    except Exception as e:  # noqa: BLE001
        registro("SINONIMOS NAO MEDIDOS: nao consegui ler `dados/consultas-de-produto.json` "
                 "(%s)" % e)
        return

    ed = editorial_do_repositorio()
    paginas_declaradas = {p.get("id"): p for p in (ed.get("paginas") or []) if p.get("id")}

    medidas = 0
    for c in (decl.get("consultas") or []):
        sins = c.get("sinonimos_no_corpo") or []
        cid = c.get("id")
        if not sins:
            continue
        if not c.get("publicar_declarado"):
            # CONSULTA DECLARADA QUE NAO NASCEU nao tem pagina para servir
            # palavra nenhuma, e exigir dela reprovaria o mundo certo.
            registro("sinonimos de %s: a consulta tem `publicar_declarado: false` e nao tem "
                     "pagina — os %d sinonimo(s) dela nao foram exercitados"
                     % (cid, len(sins)))
            continue

        slug = str(c.get("slug") or "").strip("/")
        caminho = "/%s/" % slug if slug else ""
        if not slug or DOMINIO + caminho not in urls:
            registro("sinonimos de %s: a consulta diz `publicar_declarado: true` e o slug %r "
                     "NAO esta no wp-sitemap.xml — nada a conferir no ar" % (cid, slug))
            continue

        pag = paginas_declaradas.get(cid)
        if not afirma(pag is not None,
                      "%s esta no ar e NAO tem entrada em `dados/paginas-de-produto.json`: a "
                      "voz dela nao existe para ser conferida" % caminho):
            continue

        cod, html = buscar(caminho)
        if not afirma(cod == 200, "%s nao respondeu 200 (deu %s)" % (caminho, cod)):
            continue

        # A VOZ QUE SOBREVIVE SEM VITRINE, pela regua do DONO da camada
        # declarada — nunca reescrita aqui (20.7).
        voz = VOZ_SEM_VITRINE(ed, pag)
        texto_da_voz = normalizar(json.dumps(voz, ensure_ascii=False))
        # O HTML INTEIRO, e nao so o corpo: a 30.4 e sobre o que a pagina SERVE,
        # e `<title>`, description e JSON-LD tambem carregam a palavra. E a mesma
        # leitura que a 32.4 usa no `<style>`.
        texto_servido = normalizar(html)

        for s_ in sins:
            alvo = normalizar(s_)
            na_voz = alvo in texto_da_voz
            no_ar = alvo in texto_servido
            for falha in veredito_do_sinonimo_declarado(s_, na_voz, no_ar):
                afirma(False, "%s %s" % (caminho, falha))
            medidas += 1

        registro("%s: %d sinonimo(s) da 30.4 cobrados nas DUAS pontas (voz declarada que "
                 "sobrevive sem vitrine, e HTML servido)" % (caminho, len(sins)))

    if not medidas:
        registro("NENHUM sinonimo da 30.4 foi exercitado nesta passada: nenhuma consulta "
                 "declarada com `sinonimos_no_corpo` tem pagina no sitemap")


def encerrar():
    for r in registros:
        print("  . %s" % r)
    print("")
    for f in falhas:
        print("FALHA %s" % f)
    print("")
    print("%d afirmacao(oes), %d falha(s)." % (afirmacoes, len(falhas)))
    print("APROVADO" if not falhas else "REPROVADO")
    return 1 if falhas else 0


if __name__ == "__main__":
    if "--guardas" in sys.argv:
        # modo SEM REDE: diz as reguas ausentes e sai. Com tudo no lugar, nao
        # imprime nada e sai 0 — o mesmo codigo de saida de hoje.
        dizer_as_reguas_ausentes()
        sys.exit(0)
    sys.exit(main())
