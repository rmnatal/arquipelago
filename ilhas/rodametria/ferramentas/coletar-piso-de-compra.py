#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Escreve o PISO DE COMPRA da secao 25.2 em todo registro do banco da Rodametria.

    python3 ferramentas/coletar-piso-de-compra.py             # mede e mostra o que mudaria
    python3 ferramentas/coletar-piso-de-compra.py --gravar    # mede e grava
    python3 ferramentas/coletar-piso-de-compra.py --so <id>   # um registro so
    python3 ferramentas/coletar-piso-de-compra.py --conferir  # SEM REDE: confere o que esta escrito

POR QUE ISTO EXISTE
-------------------
O bloco 3 entregou 24 registros e ZERO publicaveis, com a causa escrita identica
em cada `motivo_do_status`: ninguem tem saida de compra, e a 25.2 do
ARQUIPELAGO.md nao admite item publicavel sem piso. Este arquivo e o bloco que a
frase "o que destrava e o bloco de coleta de link" nomeia.

A 25.2 tem a palavra do dono dentro dela — "deve ser 100% automatico sem eu
tocar" — e por isso o piso e a BUSCA: e o unico elo da corrente que a maquina
fabrica sozinha. A 25.2-b acrescenta a trava: registro publicavel nao entra sem
que o ENCURTAMENTO tenha sido tentado pela API do programa da ilha, e AUSENTE e
diferente de tentado-e-falhou.

AS TRES COISAS QUE ESTE ARQUIVO NAO FAZ
---------------------------------------
1. NAO INVENTA PALAVRA. A chave sai de campos que ja estao no banco (`marca`,
   `modelo`, a medida de encaixe da peca) mais o TERMO DE CONTEXTO, que mora no
   ESQUEMA e nao aqui dentro. Entidade ou tipo sem termo declarado no esquema
   faz este arquivo PARAR — a licao da Robometria: lista dentro da regua
   envelhece calada, e tipo novo entraria sem termo nenhum com o banco verde.
2. NAO COMPOE BUSCA SO POR MARCA, SO POR MODELO NEM SO PELO TERMO. Busca so por
   marca e a armadilha que a 25.3 nomeia; busca so pelo termo nao e deste
   produto, e daria a VINTE registros a MESMA URL.
3. NAO ESCOLHE FICHA DE PRODUTO. Casar oferta da API com registro do banco e o
   casamento das cinco armadilhas da 25.7, e e bloco proprio. Aqui a escada para
   no degrau 4 de proposito, e o degrau fica GRAVADO.

A CHAVE E MEDIDA, NUNCA SUPOSTA
-------------------------------
A 25.6(a) mediu em 16/09/2026 que palavra-chave longa devolve ZERO e que zero
nao e erro: "use escada de palavra-chave, pare no primeiro degrau util e
registre em qual degrau casou, que e procedencia". E o que acontece aqui, com
uma diferenca que a busca permite e a ficha nao: o degrau util nao e aquele que
casa com o registro, e aquele em que a loja TEM o que vender. Chave com zero
oferta e um botao que leva a uma pagina vazia — o beco sem saida que o piso
existe para impedir —, entao ela nao vira piso e a escada desce.

`ofertas_na_medicao` fica gravado junto. Ele nao e enfeite: busca nao esgota,
mas muda de nome, e e esse numero que a ronda compara para ver a palavra-chave
morrer sem ninguem avisar.

E A CHAVE E LIDA, NAO SO CONTADA (08/12/2026)
---------------------------------------------
A frase acima — "chave com zero oferta e um botao que leva a uma pagina vazia" —
estava escrita aqui e no `regra_de_zero` do esquema desde 28/10/2026, e esta
regua a cumpria CONTANDO. Medido no ar as 19h3xZ de 08/12/2026, nas tres chaves
que ela mesma gravou:

    X13 scooter eletrica          20 ofertas, 20 ACESSORIO,  ZERO scooter
    LS Sport scooter eletrica      2 ofertas,  2 ACESSORIO,  ZERO scooter
    Sousa Bike bicicleta eletrica 20 ofertas, 20 PECA,       ZERO bicicleta

Capa de couro a R$ 42,57, manete de freio, paralama, bagageiro, retrovisor,
pastilha de freio, cubo, raio, cesta, buzina — e, no ar,
`/autonomia-patinete-eletrico/` servia o cartao do X13 com "R$ 8.244,00 lido no
Mercado Livre em 27/10/2026" e o botao "Ver ofertas na Shopee" do lado.
**Prateleira cheia da coisa errada e o MESMO beco sem saida que a prateleira
vazia, e e pior, porque parece cheia.** A regua contava 20 e aprovava.

O conserto nao inventa julgamento nenhum: ele CHAMA a regua que esta ilha ja
tem — `teste-relevancia-do-anuncio.py`, com a familia declarada em
`dados/consultas-de-produto.json` —, que e a mesma que decide o que entra nas
paginas de produto. Duas reguas para o mesmo julgamento seriam duas a defender
(20.7). A regra mora no esquema, em `escada_de_compra.regua_de_relevancia`,
com o custo dela escrito la: o qualificador `adulto` e exigencia positiva, logo
prateleira de veiculo certo que nao diga `adulto` perde o piso — o lado barato
da assimetria da 30.8.

E A PECA NAO E JULGADA, E ISSO SAI ESCRITO: as familias desta ilha sao de
VEICULO, e aplicar uma delas a uma camara de ar RECUSARIA o produto certo
(`camara`, `pneu`, `carregador` estao na lista `acessorio` das recusas). Peca
fica com `regua_de_relevancia_aplicada: false` e o motivo no registro, e o
portao a conta como NAO JULGADA — nunca aprovada em silencio.
"""
import argparse
import importlib.util
import json
import subprocess
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from urllib.parse import quote

RAIZ = Path(__file__).resolve().parent.parent
FABRICA = RAIZ.parent.parent                      # a raiz do repositorio
API = FABRICA / "ferramentas" / "shopee-api.py"
BUSCA_CRUA = "https://shopee.com.br/search?keyword=%s"
SUB_ID_1 = "rodametria"
REGUA = Path(__file__).resolve().parent / "teste-relevancia-do-anuncio.py"
CONSULTAS = RAIZ / "dados" / "consultas-de-produto.json"

# Quantas ofertas se pedem a loja por degrau. Fica numa constante com nome
# porque desde 08/12/2026 o veredito do piso depende do que vem nessa janela, e
# janela sem nome e numero digitado esperando para envelhecer: ela e GRAVADA em
# `ofertas_pedidas_na_medicao`, do lado do numero que ela produziu.
OFERTAS_PEDIDAS = 10


def _regua():
    """A regua de relevancia desta ilha, carregada do arquivo que a define.

    Nenhuma copia: `julgar_declaracao` e a MESMA funcao que o
    `coletar-por-consulta.py` chama para decidir o que entra nas paginas de
    produto. Duas reguas para o mesmo julgamento seriam duas a defender (20.7).
    """
    espec = importlib.util.spec_from_file_location("relevancia_do_piso", str(REGUA))
    mod = importlib.util.module_from_spec(espec)
    espec.loader.exec_module(mod)
    return mod


def familias_declaradas():
    """{id_da_consulta: familia}, lido do arquivo das consultas e nunca daqui."""
    d = json.loads(CONSULTAS.read_text(encoding="utf-8"))
    saida = {}
    for c in (d.get("consultas") or []):
        if c.get("familia"):
            saida[c.get("id")] = c["familia"]
    return saida


def familia_do_registro(registro, entidade, escada, familias):
    """(familia, motivo_quando_nao_ha). Falta de familia e RESPOSTA, nao silencio."""
    bloco = escada.get("regua_de_relevancia")
    if not bloco:
        raise SystemExit("ERRO: `escada_de_compra.regua_de_relevancia` nao existe em "
                         "dados/esquema-banco.json. A regra mora no ESQUEMA, nunca dentro "
                         "desta regua — e sem ela o piso voltaria a ser contado sem ser lido.")
    if entidade == "PECA":
        return None, ("as familias desta ilha sao de VEICULO, e aplicar uma delas a uma peca "
                      "RECUSARIA o produto certo: `camara`, `pneu` e `carregador` estao na lista "
                      "`acessorio` das recusas da regua. Familia de PECA e bloco proprio, e a "
                      "porta dela ja existe (`recusas_desligadas`, declarada na consulta).")
    mapa = bloco["familia_por_tipo_comercial"]["valores"]
    tipo = registro.get("tipo_comercial")
    if tipo not in mapa:
        raise SystemExit("ERRO: `tipo_comercial` %r nao esta em "
                         "escada_de_compra.regua_de_relevancia.familia_por_tipo_comercial.valores. "
                         "Tipo novo entra numa linha do esquema; aqui ele PARA a regua." % tipo)
    id_consulta = mapa[tipo]
    if id_consulta is None:
        return None, ("`tipo_comercial` %r nao tem consulta declarada, logo nao tem familia a "
                      "aplicar. O esquema o declara `null` de proposito." % tipo)
    fam = familias.get(id_consulta)
    if not fam:
        raise SystemExit("ERRO: o esquema manda julgar `%s` pela familia da consulta %r, e essa "
                         "consulta nao tem `familia` em dados/consultas-de-produto.json."
                         % (tipo, id_consulta))
    return fam, None


# --------------------------------------------------------------- o banco e o esquema
def carregar():
    d = {}
    for nome in ("esquema-banco", "veiculos", "pecas"):
        d[nome] = json.loads((RAIZ / "dados" / ("%s.json" % nome)).read_text(encoding="utf-8"))
    return d


def escada_do_esquema(esquema):
    e = esquema.get("escada_de_compra")
    if not e:
        raise SystemExit("ERRO: `escada_de_compra` nao existe em dados/esquema-banco.json. "
                         "A regra da palavra-chave mora no ESQUEMA, nunca dentro desta regua.")
    return e


def termo_de(escada, entidade, chave):
    """O termo de contexto da entidade. Chave sem termo DECLARADO e erro, nunca silencio."""
    bloco = escada["termo_de_contexto"].get(entidade)
    if bloco is None:
        raise SystemExit("ERRO: a entidade %r nao tem termo de contexto declarado no esquema." % entidade)
    valores = bloco["valores"]
    if chave not in valores:
        raise SystemExit("ERRO: %r nao esta em escada_de_compra.termo_de_contexto.%s.valores. "
                         "Valor novo entra numa linha do esquema; aqui ele PARA a regua."
                         % (chave, entidade))
    return valores[chave]


def medida_de_encaixe(peca):
    c = peca.get("compatibilidade") or {}
    if c.get("chave") in (None, "nenhuma"):
        return None
    v = c.get("valor")
    return str(v) if v else None


def _juntar(*partes):
    """Compoe o degrau SO quando TODAS as partes que o nomeiam existem.

    A primeira versao desta funcao filtrava as partes vazias e devolvia o que
    sobrasse — e com isso o degrau `marca_modelo_termo` de um registro sem
    modelo compunha, na verdade, `marca_termo` e era GRAVADO com o nome errado.
    Procedencia que mente e pior que procedencia ausente: `degrau_da_palavra_chave`
    existe para a execucao seguinte saber por que aquela chave e aquela, e o
    conferidor sem rede recompoe o degrau pelo nome para cobrar isso."""
    if any(p is None or not str(p).strip() for p in partes):
        return None
    return " ".join(str(p).strip() for p in partes)


def candidatas(registro, entidade, escada):
    """A escada de palavra-chave deste registro, do degrau mais especifico ao menos.

    Devolve [(nome_do_degrau, chave)]. Lista vazia quer dizer que o banco nao tem
    com o que compor nada — e isso e resposta, nao lacuna."""
    marca = registro.get("marca")
    if entidade == "VEICULO":
        modelo = registro.get("modelo")
        termo = termo_de(escada, "VEICULO", registro.get("tipo_comercial"))
        bruto = [("marca_modelo_termo", _juntar(marca, modelo, termo)),
                 ("marca_modelo", _juntar(marca, modelo)),
                 ("modelo_termo", _juntar(modelo, termo)),
                 ("marca_termo", _juntar(marca, termo))]
    elif entidade == "PECA":
        termo = termo_de(escada, "PECA", registro.get("tipo"))
        medida = medida_de_encaixe(registro)
        bruto = [("marca_termo_medida", _juntar(marca, termo, medida)),
                 ("marca_termo", _juntar(marca, termo)),
                 ("termo_medida", _juntar(termo, medida))]
    else:
        raise SystemExit("ERRO: entidade %r desconhecida." % entidade)
    vistas, saida = set(), []
    for nome, chave in bruto:
        if chave and chave not in vistas:
            vistas.add(chave)
            saida.append((nome, chave))
    return saida


def ingredientes(registro, entidade, escada):
    """As TRES partes que a escada de palavra-chave combina, e quais existem.

    Devolve [(nome, valor)] na ordem em que a escada as usa. Valor `None` quer
    dizer que o banco nao tem aquela parte — e a razao de cada ausencia nao e a
    mesma, que e exatamente o que esta funcao existe para deixar dito.

    POR QUE ELA NASCEU, MEDIDO EM 10/12/2026. A causa que esta regua gravava
    quando nenhum degrau compoe dizia *"faltam os dois identificadores que a
    escada combina"* — e nos cinco registros de `dados/veiculos.json` que estavam
    nesse estado isso era **falso em quatro**: a `siena-1000w-sem-cnh` tem
    `marca`, a `verdevento-750w-60v-20ah` tem `marca`, a `evoo-scooter-1000w`
    tem `marca` e a `l40-plus` tem `modelo`. O que faltava para as quatro era a
    SEGUNDA parte **e** o `termo`, que e `null` porque `tipo_comercial` e
    `nao_declarado` — e o esquema ja escreve essa aritmetica com todas as
    letras: *"Sem termo, o registro so compoe chave se tiver marca E modelo"*.
    A quinta, `scooter-chopper-1000w-48v`, e o caso oposto: ela tem o TERMO
    (`scooter eletrica`) e mais nada, e nenhum degrau usa o termo sozinho, de
    proposito, porque `scooter eletrica` sozinha daria a varios registros a
    MESMA busca.

    O CUSTO DA IMPRECISAO NAO E DE REDACAO, e e a 25.9 ao pe da letra — *"a
    recusa se disfarca de mercado"*, com uma camada a mais: a causa escrita
    empacotava TRES estados diferentes numa frase, e a leitura semanal de
    09/12/2026 leu os cinco como uma classe so (*"o banco nao tem com o que
    compor chave nenhuma — faltam os dois identificadores"*) e despachou um
    conserto unico para eles. Tres estados numa frase viram um numero que nao
    diz o que fazer: um precisa de `modelo`, outro de `marca`, e o terceiro nao
    tem conserto de dado nenhum do lado da escada.
    """
    marca = registro.get("marca")
    if entidade == "VEICULO":
        return [("marca", marca), ("modelo", registro.get("modelo")),
                ("termo", termo_de(escada, "VEICULO", registro.get("tipo_comercial")))]
    return [("marca", marca),
            ("termo", termo_de(escada, "PECA", registro.get("tipo"))),
            ("medida", medida_de_encaixe(registro))]


def causa_de_nenhum_degrau(registro, entidade, escada, hoje):
    """A causa escrita quando `candidatas()` volta vazia, parte por parte.

    Ela nomeia o que o registro TEM, o que FALTA, e — quando o termo e a parte
    ausente — por que ele e `null`, que e dado CERTO e nao lacuna: o titulo da
    fonte nao se comprometeu com uma palavra (`tipo_comercial: nao_declarado`),
    e escolher uma aqui seria a ilha inventando o nome do produto (secao 26).
    """
    partes = ingredientes(registro, entidade, escada)
    tem = [n for n, v in partes if v not in (None, "")]
    falta = [n for n, v in partes if v in (None, "")]
    frase_do_termo = ""
    if "termo" in falta:
        frase_do_termo = (
            " O `termo` e null porque `tipo_comercial` e %r, e isso e dado CERTO e nao "
            "lacuna: o titulo da fonte nao se comprometeu com UMA palavra, e escolher "
            "uma aqui seria a ilha inventando o nome do produto (secao 26). O esquema ja "
            "escreve a aritmetica: sem termo, o registro so compoe chave se tiver marca E "
            "modelo." % (registro.get("tipo_comercial") if entidade == "VEICULO"
                         else registro.get("tipo"),))
    return (
        "CAUSA: o banco nao tem com o que compor chave nenhuma para este registro. A "
        "escada combina %d partes e este registro tem %s e nao tem %s.%s Compor so pelo "
        "termo daria a varios registros a MESMA busca. Nao e lacuna de regua: e o que a "
        "fonte declarou, e o conserto e COLHER a parte que falta (identidade_minima do "
        "esquema), nunca afrouxar a escada. || ULTIMA TENTATIVA: %s."
        % (len(partes),
           ", ".join("`%s`" % n for n in tem) if tem else "NENHUMA das partes",
           ", ".join("`%s`" % n for n in falta) if falta else "nada",
           frase_do_termo, hoje))


def url_crua(chave):
    return BUSCA_CRUA % quote(chave)


# --------------------------------------------------------------- a rede, por um canal so
def _api(args):
    """A Open API da Shopee, sempre pelo utilitario compartilhado da fabrica.

    A credencial e lida POR ELE, do ambiente do processo, e nunca passa por aqui:
    esta regua nao le, nao imprime e nao grava credencial nenhuma."""
    r = subprocess.run([sys.executable, str(API)] + args,
                       capture_output=True, text=True, cwd=str(FABRICA))
    if r.returncode != 0:
        return None, (r.stderr or r.stdout or "").strip().splitlines()[-1:] or ["falha sem mensagem"]
    try:
        return json.loads(r.stdout), None
    except json.JSONDecodeError:
        return None, ["resposta da API nao e JSON"]


def medir_chave(chave, familia, regua):
    """Mede a chave na loja e JULGA o que ela devolveu.

    Devolve (lidas, servem, titulos, erro). `servem` e None quando nao ha
    familia a aplicar — e None nao e zero e nao e aprovacao: quem decide o que
    fazer com ele e `trabalhar`, e o portao sem rede o conta como NAO JULGADO.
    """
    dados, erro = _api(["busca", chave, "--quantos", str(OFERTAS_PEDIDAS)])
    if erro:
        return None, None, None, erro[0] if isinstance(erro, list) else str(erro)
    ofertas = dados or []
    titulos = []
    servem = None if familia is None else 0
    for o in ofertas:
        t = (o.get("titulo") or "").strip()
        linha = {"titulo": t}
        if familia is not None:
            serve, recusado_por, exigencia, _ = regua.julgar_declaracao(t, familia)
            linha["serve"] = bool(serve)
            linha["recusado_por"] = recusado_por
            linha["exigencia_que_faltou"] = exigencia
            if serve:
                servem += 1
        titulos.append(linha)
    return len(ofertas), servem, titulos, None


# A SUPERFICIE QUE SERVE ESTES LINKS, e ela e UMA so: a F2. Medido no ar em
# 18/12/2026 — `afiliado.url` e `afiliado.url_busca` dos registros publicaveis
# aparecem em `/autonomia-patinete-eletrico/` e em pagina nenhuma alem dela. O
# `sub_id_2` deles e `f2` pela secao 7, e ate hoje era `None` de proposito, com a
# linha que o escrevia logo abaixo. A causa inteira, com a medicao do
# `utm_content` no 301, esta em `regras/superficies.py`.
SUPERFICIE = "f2"


def encurtar(url, sub_id_2=SUPERFICIE):
    """O link COM os DOIS sub-ids (18/12/2026). O segundo nomeia a superficie que
    serve a tela, e sem ele a venda chega com a casa vazia no `utm_content` —
    `rodametria----`, medido no ar neste mesmo `url_busca`."""
    if not sub_id_2:
        return None, "encurtar sem `sub_id_2` e o que a secao 7 existe para impedir"
    dados, erro = _api(["link", url, "--sub-id", SUB_ID_1, "--sub-id-2", sub_id_2])
    if erro:
        return None, erro[0] if isinstance(erro, list) else str(erro)
    curto = (dados or {}).get("url_afiliado")
    if not curto:
        return None, "generateShortLink nao devolveu link"
    return curto, None


# --------------------------------------------------------------- o trabalho
def trabalhar(dados, gravar, so=None):
    escada = escada_do_esquema(dados["esquema-banco"])
    regua = _regua()
    familias = familias_declaradas()
    hoje = date.today().isoformat()
    relatorio = []
    for arquivo, entidade in (("veiculos", "VEICULO"), ("pecas", "PECA")):
        for r in dados[arquivo]["registros"]:
            if r.get("status") == "excluido_do_banco":
                continue
            if so and r["id"] not in so:
                continue
            familia, sem_familia = familia_do_registro(r, entidade, escada, familias)
            linha = {"id": r["id"], "entidade": entidade, "degraus": [],
                     "familia_aplicada": familia is not None,
                     "motivo_sem_familia": sem_familia}
            escolhida = None
            for nome, chave in candidatas(r, entidade, escada):
                n, servem, titulos, erro = medir_chave(chave, familia, regua)
                linha["degraus"].append({"degrau": nome, "chave": chave, "ofertas": n,
                                         "servem": servem, "titulos": titulos, "erro": erro})
                if erro:
                    linha["erro_de_rede"] = erro
                    break
                # O DEGRAU SO VENCE SE A LOJA TIVER O PRODUTO, NAO SO ALGO.
                # Com familia: `servem >= 1`. Sem familia a aplicar, o criterio
                # volta a ser o antigo (`n >= 1`) e o registro sai marcado como
                # NAO JULGADO — julgar sem regua seria pior que nao julgar, e
                # aprovar em silencio e o que esta linha existe para impedir.
                venceu = (servem or 0) >= 1 if familia is not None else bool(n)
                if venceu:
                    escolhida = (nome, chave, n, servem, titulos)
                    break
            linha["escolhida"] = escolhida
            af = r["afiliado"]
            if escolhida:
                nome, chave, n, servem, titulos = escolhida
                crua = url_crua(chave)
                # O LINK NAO SE REGERA QUANDO A CHAVE E O DEGRAU NAO MUDARAM
                # (08/12/2026). Antes desta linha toda passada de `--gravar`
                # pedia um `generateShortLink` novo para a MESMA busca, e o teto
                # semanal de geracao de link vai inteiro para a ilha em foco
                # (1.2): gastar chamada para reescrever a mesma URL e gastar o
                # teto da ilha que mais precisa dele. `encurtamento_tentado_em`
                # fica com a data em que ele FOI tentado, que e a verdade — a
                # distincao da 25.2-b e entre AUSENTE e tentado-e-falhou, e
                # nenhuma das duas muda aqui.
                # E O SUB-ID DA SUPERFICIE ENTRA NA CONDICAO (18/12/2026): link
                # guardado com a casa do `sub_id_2` vazia NAO e link reaproveitavel,
                # porque e justamente ele o defeito. Sem esta terceira metade, a
                # linha acima protegeria para sempre os links errados que ela
                # existia para nao regerar.
                ja_tem = (af.get("url_busca") and af.get("palavra_chave") == chave
                          and af.get("degrau_da_palavra_chave") == nome
                          and af.get("sub_id_2") == SUPERFICIE)
                if ja_tem:
                    curto, erro = af["url_busca"], None
                    linha["link_reaproveitado"] = True
                else:
                    curto, erro = encurtar(crua)
                linha["encurtado"] = curto
                linha["erro_do_encurtamento"] = erro
                if gravar:
                    af["programa"] = "shopee"
                    # A FICHA NAO E DESTA REGUA, E ESTAS TRES LINHAS A APAGAVAM
                    # (medido em 08/12/2026). Ate hoje esta regua escrevia
                    # `degrau: 4`, `url: ""` e `url_produto: None` SEMPRE, porque
                    # ela nasceu em 28/10 — antes do bloco 3d — num banco em que
                    # ficha nenhuma existia, e nesse mundo as tres linhas eram
                    # verdade. Rodada hoje sobre o `honeywhale-m2-max`, que e
                    # degrau 1 com ficha casada em 08/12, ela apagou
                    # `url_produto` e o `--conferir` do `coletar-oferta.py`
                    # cobrou na mesma bancada: "imagem veio de uma oferta; sem
                    # `url_produto` ela nao tem procedencia". O dono da ficha e
                    # `coletar-oferta.py`; o dono do piso e este arquivo. Cada
                    # regua escreve o que ela mediu, e so.
                    if not af.get("url_produto"):
                        af["degrau"] = 4
                        af["url"] = ""
                        af["url_produto"] = None
                        af["par_colhido_em"] = None
                    af["url_busca_produto"] = crua
                    af["url_busca"] = curto
                    af["palavra_chave"] = chave
                    af["degrau_da_palavra_chave"] = nome
                    af["ofertas_na_medicao"] = n
                    af["ofertas_pedidas_na_medicao"] = OFERTAS_PEDIDAS
                    af["ofertas_que_servem"] = servem
                    af["titulos_do_piso"] = titulos
                    af["regua_de_relevancia_aplicada"] = familia is not None
                    af["motivo_sem_regua_de_relevancia"] = sem_familia
                    af["medido_em"] = hoje
                    if not ja_tem:
                        af["encurtamento_tentado_em"] = hoje
                    af["sub_id_1"] = SUB_ID_1
                    # ATE 18/12/2026 ESTA LINHA ESCREVIA `None`, e o `None` ia
                    # para o ar: o `utm_content` do 301 deste `url_busca` saia
                    # `rodametria----`, com a casa da ferramenta VAZIA. A secao 7
                    # manda ela nomear a origem, e a origem deste link e a F2 —
                    # medido, e nao deduzido, abrindo as 12 paginas da ilha.
                    af["sub_id_2"] = SUPERFICIE
                    if not af.get("url_produto"):
                        af["motivo_sem_url_produto"] = (
                            "CAUSA: a escada da 25.1 parou no degrau 4 de proposito — escolher ficha de "
                            "produto e casar oferta com registro, que e o casamento das cinco armadilhas "
                            "da 25.7 e e bloco proprio. || ULTIMA TENTATIVA: nenhuma em %s; nenhuma ficha "
                            "foi escolhida por esta execucao." % hoje)
                    af["motivo_sem_url_busca"] = None
                    if curto:
                        r["status"] = "publicavel"
                        julgamento = (
                            ("%d delas SERVEM a familia pela regua de "
                             "`ferramentas/teste-relevancia-do-anuncio.py`" % servem)
                            if familia is not None else
                            ("e a regua de relevancia NAO foi aplicada — %s" % sem_familia))
                        r["motivo_do_status"] = (
                            "`publicavel` pelo PISO da 25.2: a busca `%s` foi medida na Open API em %s e "
                            "devolveu %d oferta(s) no degrau `%s`, e %s; o encurtamento com `sub_id_1` foi "
                            "feito na mesma passada (25.2-b). O que este registro ainda NAO tem e ficha "
                            "de produto (degrau 4), e o que ele publica e o que o banco declara dele — "
                            "nada alem." % (chave, hoje, n, nome, julgamento))
                    else:
                        r["motivo_do_status"] = (
                            "`rascunho`: a palavra-chave existe e foi medida (`%s`, %d oferta(s) em %s), "
                            "mas o encurtamento FOI TENTADO E FALHOU em %s. Link cru nao vira piso pela "
                            "25.2-b, e a distincao entre ausente e tentado-e-falhou esta gravada em "
                            "`encurtamento_tentado_em`." % (chave, n, hoje, hoje))
                        af["motivo_sem_url_busca"] = (
                            "CAUSA: generateShortLink nao devolveu link para a busca medida. || "
                            "ULTIMA TENTATIVA: %s." % hoje)
            else:
                if gravar:
                    por_que = linha.get("erro_de_rede")
                    af["encurtamento_tentado_em"] = None
                    # O PISO PODE AGORA SER PERDIDO, E ANTES DE 08/12/2026 ELE SO
                    # PODIA SER GANHO — por isso este bloco nao existia. Registro
                    # que perde o piso tem de perder os CAMPOS do piso junto: o
                    # proprio `conferir()` desta regua reprova "nao tem
                    # `url_busca_produto` e tem `palavra_chave`" com a frase certa
                    # ("sobra de passada velha lida como piso e pior que lacuna"),
                    # e a casca leria o link velho e serviria o botao.
                    for campo in ("url_busca", "url_busca_produto", "palavra_chave",
                                  "degrau_da_palavra_chave", "ofertas_na_medicao",
                                  "ofertas_pedidas_na_medicao", "ofertas_que_servem",
                                  "titulos_do_piso", "medido_em"):
                        af[campo] = None
                    af["regua_de_relevancia_aplicada"] = familia is not None
                    af["motivo_sem_regua_de_relevancia"] = sem_familia
                    if por_que:
                        af["motivo_sem_url_busca"] = (
                            "CAUSA: a medicao da palavra-chave nao chegou a loja. || ULTIMA TENTATIVA: "
                            "%s — %s." % (hoje, por_que))
                    elif not candidatas(r, entidade, escada):
                        # A CAUSA SAI PARTE POR PARTE, e nao numa frase que
                        # empacota tres estados diferentes: ver
                        # `causa_de_nenhum_degrau` e a medicao de 10/12/2026 no
                        # comentario de `ingredientes`.
                        af["motivo_sem_url_busca"] = causa_de_nenhum_degrau(
                            r, entidade, escada, hoje)
                    else:
                        tent = "; ".join(
                            "%s=%s (%s oferta(s), %s servem)"
                            % (d["degrau"], d["chave"], d["ofertas"],
                               "regua nao aplicada" if d["servem"] is None else d["servem"])
                            for d in linha["degraus"])
                        causas = {}
                        for d in linha["degraus"]:
                            for t in (d.get("titulos") or []):
                                if t.get("serve") is False:
                                    causas[t["recusado_por"]] = causas.get(t["recusado_por"], 0) + 1
                        amostra = "; ".join(
                            "%r (%s)" % (t["titulo"][:70], t.get("recusado_por"))
                            for d in linha["degraus"] for t in (d.get("titulos") or [])[:2])
                        af["motivo_sem_url_busca"] = (
                            "CAUSA: a escada inteira foi percorrida e NENHUM degrau devolveu oferta QUE "
                            "SERVE a familia deste registro — prateleira cheia da coisa errada e o mesmo "
                            "beco sem saida que a prateleira vazia, e e pior, porque parece cheia "
                            "(escada_de_compra.regua_de_relevancia do esquema). Degraus medidos: %s. "
                            "Recusas por causa: %s. Amostra do que a loja devolveu: %s. "
                            "|| ULTIMA TENTATIVA: %s."
                            % (tent, causas or "nenhuma", amostra or "nenhum titulo", hoje))
                    antes = r.get("status")
                    r["status"] = "rascunho"
                    r["motivo_do_status"] = (
                        "`rascunho` por falta de PISO (25.2), e a causa esta em "
                        "`afiliado.motivo_sem_url_busca`, medida em %s e nao suposta.%s" % (
                            hoje,
                            (" REBAIXADO de `publicavel` nesta passada: nao existe item publicavel "
                             "sem piso (25.2), e o piso deste registro era uma prateleira de "
                             "acessorio que a regra antiga aprovava por CONTAGEM.")
                            if antes == "publicavel" else ""))
                    linha["rebaixado_de"] = antes
            relatorio.append(linha)
    return relatorio


# --------------------------------------------------------------- o portao sem rede
def conferir(dados):
    """SEM REDE. Confere que o que esta gravado e o que a regra do esquema produz."""
    escada = escada_do_esquema(dados["esquema-banco"])
    falhas = []
    for arquivo, entidade in (("veiculos", "VEICULO"), ("pecas", "PECA")):
        for r in dados[arquivo]["registros"]:
            if r.get("status") == "excluido_do_banco":
                # Registro recusado FICA GRAVADO para a proxima execucao nao o recolher de novo, e
                # por isso a coleta o PULA. Cobrar dele o motivo de hoje seria reprovar o banco por
                # um campo que, de proposito, ninguem mais escreve. Foi esta regua que achou a
                # divergencia entre os dois lados: a coleta pulava e a conferencia nao.
                continue
            onde = "%s / %s" % (arquivo, r["id"])
            af = r.get("afiliado") or {}
            cands = dict(((n, c) for n, c in candidatas(r, entidade, escada)))
            chave = af.get("palavra_chave")
            nome = af.get("degrau_da_palavra_chave")
            if af.get("url_busca_produto"):
                if not chave:
                    falhas.append("%s: tem `url_busca_produto` e nao tem `palavra_chave`. A URL sem a "
                                  "palavra que a gerou nao se reconfere." % onde)
                    continue
                if url_crua(chave) != af["url_busca_produto"]:
                    falhas.append("%s: `url_busca_produto` nao e a URL que a chave %r produz. URL "
                                  "digitada a mao e o que esta regua existe para impedir." % (onde, chave))
                if nome not in cands:
                    falhas.append("%s: `degrau_da_palavra_chave` = %r nao e um degrau que o banco de HOJE "
                                  "compoe para este registro (%s). Campo mudou e a chave ficou para tras."
                                  % (onde, nome, ", ".join(sorted(cands)) or "nenhum"))
                elif cands[nome] != chave:
                    falhas.append("%s: a chave gravada e %r e o degrau %r compoe %r hoje."
                                  % (onde, chave, nome, cands[nome]))
                if not isinstance(af.get("ofertas_na_medicao"), int) or af["ofertas_na_medicao"] < 1:
                    falhas.append("%s: tem piso e `ofertas_na_medicao` = %r. Chave que a loja nao responde "
                                  "nao vira piso." % (onde, af.get("ofertas_na_medicao")))
                if not af.get("medido_em"):
                    falhas.append("%s: tem piso e nao diz QUANDO foi medido." % onde)
            else:
                for ch in ("palavra_chave", "url_busca", "ofertas_na_medicao"):
                    if af.get(ch):
                        falhas.append("%s: nao tem `url_busca_produto` e tem `%s` = %r. Sobra de passada "
                                      "velha lida como piso e pior que lacuna." % (onde, ch, af.get(ch)))
                if not cands and af.get("motivo_sem_url_busca") and \
                        "nao tem com o que compor" not in af["motivo_sem_url_busca"]:
                    falhas.append("%s: o banco nao compoe chave nenhuma e o motivo gravado diz outra "
                                  "coisa. Motivo velho manda a execucao seguinte nem tentar (25.4-b.3)."
                                  % onde)
            if r.get("status") == "publicavel" and not af.get("url_busca"):
                falhas.append("%s: `publicavel` sem `url_busca`. Nao existe item publicavel sem piso "
                              "(25.2)." % onde)
            if af.get("url_busca") and not af.get("encurtamento_tentado_em"):
                falhas.append("%s: tem link encurtado e nao tem `encurtamento_tentado_em` (25.2-b)." % onde)
            if af.get("sub_id_1") and af["sub_id_1"] != SUB_ID_1:
                falhas.append("%s: `sub_id_1` = %r, e nesta ilha ele e sempre %r (25.8)."
                              % (onde, af["sub_id_1"], SUB_ID_1))
            # O SEGUNDO SUB-ID, QUE A SECAO 7 MANDA NOMEAR A FERRAMENTA DE ORIGEM
            # (18/12/2026). Esta regua o escrevia `None` e nada o cobrava, entao
            # a casa vazia viajou ate o ar sem um portao vermelho.
            if (af.get("url_busca") or af.get("url")) and af.get("sub_id_2") != SUPERFICIE:
                falhas.append("%s: serve link de compra e declara `sub_id_2` %r, e a superficie "
                              "destes links e %r (secao 7). Venda que chega com a casa vazia nao "
                              "sabe dizer de qual ferramenta veio."
                              % (onde, af.get("sub_id_2"), SUPERFICIE))
    return falhas


def main():
    p = argparse.ArgumentParser(add_help=True)
    p.add_argument("--gravar", action="store_true")
    p.add_argument("--conferir", action="store_true")
    p.add_argument("--so", action="append", metavar="ID",
                   help="mede so estes registros (pode repetir). O resto do banco nao e tocado.")
    a = p.parse_args()
    dados = carregar()

    if a.conferir:
        falhas = conferir(dados)
        print("CONFERENCIA DO PISO DE COMPRA — RODAMETRIA (sem rede)")
        for f in falhas:
            print("FALHA %s" % f)
        print("")
        print("%d falha(s)." % len(falhas))
        print("APROVADO" if not falhas else "REPROVADO")
        return 1 if falhas else 0

    if a.so:
        existentes = {r["id"] for arq in ("veiculos", "pecas") for r in dados[arq]["registros"]}
        faltam = [x for x in a.so if x not in existentes]
        if faltam:
            raise SystemExit("ERRO: id(s) que o banco nao tem: %s" % ", ".join(faltam))
    rel = trabalhar(dados, a.gravar, so=set(a.so) if a.so else None)
    com, sem = [], []
    for l in rel:
        (com if l["escolhida"] else sem).append(l)
    for l in rel:
        if l["escolhida"]:
            nome, chave, n, servem, _t = l["escolhida"]
            print("PISO  %-34s %-18s %-45s %3d oferta(s) / %s servem  %s"
                  % (l["id"], nome, chave, n,
                     "regua NAO aplicada" if servem is None else servem,
                     ("%s%s" % (l.get("encurtado") or l.get("erro_do_encurtamento"),
                                "  [link reaproveitado]" if l.get("link_reaproveitado") else ""))))
        else:
            tent = ", ".join(
                "%s(%s lidas/%s servem)" % (d["degrau"], d["ofertas"],
                                             "n/a" if d["servem"] is None else d["servem"])
                for d in l["degraus"]) or "nenhum degrau composto"
            print("-     %-34s %s%s" % (l["id"], tent,
                                        "  [REBAIXADO de publicavel]" if l.get("rebaixado_de") == "publicavel" else ""))
    print("")
    print("%d com piso, %d sem, de %d registro(s)." % (len(com), len(sem), len(rel)))
    if a.gravar:
        agora = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        for arquivo in ("veiculos", "pecas"):
            dados[arquivo]["piso_de_compra_colhido_em"] = agora
            caminho = RAIZ / "dados" / ("%s.json" % arquivo)
            caminho.write_text(json.dumps(dados[arquivo], ensure_ascii=False, indent=1) + "\n",
                               encoding="utf-8")
        print("GRAVADO em dados/veiculos.json e dados/pecas.json.")
    else:
        print("(nada gravado — use --gravar)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
