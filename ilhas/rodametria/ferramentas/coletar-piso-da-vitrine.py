#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
O PISO DE COMPRA DA VITRINE — ITEM 4 DO DESPACHO DE 30/10/2026.

O DEFEITO QUE ESTE ARQUIVO EXISTE PARA FECHAR: `dados/vitrine-de-produto.json`
servia 21 ofertas nas duas paginas da secao 30 com SO `url` — o link de afiliado
encurtado da ficha. Sem `url_produto` elas sao INTESTAVEIS pela 25.4-b (nao ha
como conferir se o anuncio esta vivo); sem `url_busca` estao SEM PISO pela 25.2
(no dia em que o anuncio esgotar, o cartao fica sem saida de compra). E a ilha
nao soube: o portao do piso lia `veiculos.json` e `pecas.json` e podia escrever
"intestaveis: ZERO" com verdade sobre o banco que lia e falso sobre um terco dos
links que a ilha servia — a licao literal do painel de 28/10/2026 na
clubedomosaico.

OS TRES PRIMEIROS CAMPOS NAO SE COLHEM: ELES JA ESTAO NO REPOSITORIO.
`dados/anuncios-por-consulta.json` guarda `url_produto`, `shop_id` e `item_id`
de 40 de 40 anuncios, colhidos NA MESMA CHAMADA da API que devolveu
`url_afiliado` — entao o par da 25.4-b.1 e demonstravel sem remendo, e quem os
leva para a vitrine e `gerar-vitrine-de-produto.py`. Era assim que a ronda de
30/10 conseguiu testar 9 das 21: lendo o par no arquivo de anuncios, porque a
vitrine nao o tinha.

O QUE ESTE ARQUIVO COLHE E SO O PISO, porque ele e a unica parte que precisa de
REDE: a busca da loja encurtada com o sub-id da ilha. Ele mora fora do gerador
de proposito — `gerar-vitrine-de-produto.py` roda na bancada com `--conferir`,
sem rede, e gerador que depende de rede nao se reconfere.

UM LINK POR SUPERFICIE DENTRO DESSE PISO (18/12/2026). O piso e um por consulta,
e as TELAS que o servem sao ate tres: a pagina de produto, a home (que e a F1) e
a F3. Ate hoje as tres serviam o MESMO encurtamento, com a casa do `sub_id_2`
vazia no `utm_content` do 301 — medido, nao suposto. Agora cada superficie tem o
seu, gerado com o `sub_id_2` dela, e `piso_da_busca.por_superficie` guarda os das
ferramentas. A causa inteira, com os numeros, esta em `regras/superficies.py`.

UM PISO POR CONSULTA, E NAO UM POR ANUNCIO, e isto e decisao com motivo: a
chave que achou TODOS os anuncios de uma pagina e uma so (`chave_escolhida`), e
e ela que a 25.2 pode oferecer como saida honesta — "a busca da chave que achou
este anuncio". Os titulos dos anuncios sao titulos de marketplace, nao marca
mais modelo, e uma busca por titulo inteiro devolve menos que a chave medida.

    python3 ferramentas/coletar-piso-da-vitrine.py             # mede, nao grava
    python3 ferramentas/coletar-piso-da-vitrine.py --gravar    # mede e grava
    python3 ferramentas/coletar-piso-da-vitrine.py --conferir  # sem rede; portao
"""

import argparse
import importlib.util
import json
import subprocess
import sys
from datetime import date
from pathlib import Path
from urllib.parse import quote

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
FABRICA = RAIZ.parent.parent
API = FABRICA / "ferramentas" / "shopee-api.py"
ANUNCIOS = RAIZ / "dados" / "anuncios-por-consulta.json"


def _regra(nome):
    """A regra mora em `regras/`, fora de `ferramentas/`, porque a bancada desta
    ilha denuncia arquivo em `ferramentas/` que nao e portao — ver regras/LEIA.md."""
    caminho = RAIZ / "regras" / ("%s.py" % nome)
    spec = importlib.util.spec_from_file_location(nome, str(caminho))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sup = _regra("superficies")

# O MOLDE DA BUSCA E O MESMO DO PISO DO BANCO, e ele e um literal so nesta ilha
# por nascimento: duas grafias de busca seriam dois pisos diferentes para a
# mesma loja. Se um dia divergirem, quem diverge esta errado.
BUSCA_CRUA = "https://shopee.com.br/search?keyword=%s"
SUB_ID_1 = "rodametria"


def url_crua(chave):
    return BUSCA_CRUA % quote(chave)


def _api(args):
    """A Open API da Shopee, sempre pelo utilitario compartilhado da fabrica.

    A credencial e lida POR ELE, do ambiente do processo: esta regua nao le, nao
    imprime e nao grava credencial nenhuma."""
    r = subprocess.run([sys.executable, str(API)] + args,
                       capture_output=True, text=True, cwd=str(FABRICA))
    if r.returncode != 0:
        linha = (r.stderr or r.stdout or "").strip().splitlines()
        return None, (linha[-1] if linha else "falha sem mensagem")
    try:
        return json.loads(r.stdout), None
    except json.JSONDecodeError:
        return None, "resposta da API nao e JSON"


def encurtar(url, sub_id_2):
    """O link COM os DOIS sub-ids. O segundo nomeia a SUPERFICIE que serve a tela
    (secao 7), e ele e obrigatorio aqui desde 18/12/2026: link sem ele volta com
    a casa vazia no `utm_content` e a venda chega sem saber de qual ferramenta
    veio. Ver o cabecalho de `regras/superficies.py`, com a medicao no ar."""
    if not sub_id_2:
        return None, "encurtar sem `sub_id_2` e o que a secao 7 existe para impedir"
    dados, erro = _api(["link", url, "--sub-id", SUB_ID_1, "--sub-id-2", sub_id_2])
    if erro:
        return None, erro
    curto = (dados or {}).get("url_afiliado")
    if not curto:
        return None, "generateShortLink nao devolveu link"
    return curto, None


def ler():
    return json.loads(ANUNCIOS.read_text(encoding="utf-8"))


def consultas_que_servem(a):
    """As consultas que viram pagina — e o que decide isso e `publicar_declarado`,
    NAO o portao da 30.2.

    ATE 19/11/2026 ESTA FUNCAO EXIGIA `abre_o_portao_da_30_2`, e o comentario
    dela dizia: *"Vitrine so nasce de quem abre o portao da 30.2, e piso de
    consulta que nao vira pagina seria link gerado por nada"*. A primeira metade
    era verdadeira e a segunda deixou de ser: desde 18/11/2026 a pagina DECLARADA
    continua no ar quando a vitrine nao nasce — ela serve a caixa de ausencia, com
    cabeca, trilha e `dateModified` proprios (ver `teste-cabeca-sem-vitrine.php`).
    **Pagina que existe nao e "pagina que nao nasceu", e o piso dela nao e link
    gerado por nada: e a UNICA saida de compra que ela tem.**

    O CUSTO MEDIDO: `/veiculos/moto-eletrica/`, a consulta de 823 mil buscas/mes
    desta ilha, ficou TRES DIAS no ar sem nenhum link de loja — zero cartao, zero
    `shopee.com.br`, zero `sponsored` —, e o `piso_da_busca` dela existia no banco
    com os tres campos desde 16/11, de quando ela ainda abria o portao. Se a
    consulta tivesse FECHADO o piso antes de o piso ser colhido, nao haveria nem
    isso: esta funcao nunca teria pedido o link, e a caixa de ausencia nasceria
    vazia para sempre, sem ninguem poder consertar do banco.

    A 25.2 e literal sobre o que o piso e — o degrau que *"nunca depende de
    ninguem"*. Degrau que depende de a loja ter tres anuncios no dia depende de
    alguem.
    """
    for c in a["consultas"]:
        if c.get("publicar_declarado"):
            yield c


def superficies_desta_consulta(c):
    """A superficie PROPRIA da pagina de produto, mais as FERRAMENTAS que servem
    o mesmo piso. A primeira sai do `id` da consulta — a mesma grafia que
    `coletar-por-consulta.py` ja da aos cartoes dela —, e as outras saem de
    `regras/superficies.py`. Devolve [(nome_da_superficie, sub_id_2), ...] com a
    propria SEMPRE primeiro, porque e ela que grava o link BASE."""
    propria = sup.sub_id_2_de(c["id"])
    saida = [(c["id"], propria)]
    for f in sup.ferramentas_da_prateleira(str(c.get("slug") or "")):
        saida.append((f, sup.sub_id_2_de(f)))
    return saida


def trabalhar(a, gravar):
    hoje = date.today().isoformat()
    relatorio = []
    for c in consultas_que_servem(a):
        chave = c["chave_escolhida"]
        crua = url_crua(chave)
        superficies = superficies_desta_consulta(c)
        # O LINK BASE E O DA SUPERFICIE PROPRIA — a pagina de produto. Ele vem
        # primeiro porque e ele que decide se ha piso; sem ele a consulta cai no
        # ramo da causa escrita, como sempre caiu.
        curto, erro = encurtar(crua, superficies[0][1])
        # OS LINKS DAS FERRAMENTAS, um por superficie (18/12/2026). NAO e o mesmo
        # link com rotulo: `5VWwu572a8` era o MESMO destino em tres telas, e mesmo
        # com a casa do `sub_id_2` preenchida as tres seriam indistinguiveis.
        por_superficie = {}
        for nome, sub2 in superficies[1:]:
            l, e = encurtar(crua, sub2)
            por_superficie[nome] = {
                "url_busca": l,
                "sub_id_1": SUB_ID_1,
                "sub_id_2": sub2,
                "encurtamento_tentado_em": hoje,
                "motivo_sem_url_busca": None if l else ("ULTIMA TENTATIVA em %s: %s" % (hoje, e)),
            }
            relatorio.append({"id": "%s / %s" % (c["id"], nome), "chave": chave,
                              "curto": l, "erro": e})
        relatorio.append({"id": c["id"], "chave": chave, "curto": curto, "erro": erro})
        if gravar and curto:
            c["piso_da_busca"] = {
                "chave": chave,
                "url_busca_produto": crua,
                "url_busca": curto,
                "sub_id_1": SUB_ID_1,
                "sub_id_2": superficies[0][1],
                "encurtamento_tentado_em": hoje,
                "medido_em": hoje,
                "por_que_existe": (
                    "PISO DA 25.2 para os cartoes desta pagina: o link de cada cartao e a "
                    "ficha de um anuncio, e ficha apodrece. Quando ela morrer, esta busca e "
                    "a saida que a pessoa ja tinha na tela."),
                sup.CAMPO: por_superficie,
                "por_que_ha_um_link_POR_SUPERFICIE": (
                    "A secao 7 manda o `sub_id_2` nomear a FERRAMENTA de origem, e ate "
                    "18/12/2026 este piso tinha UM link servido por ate TRES telas — a home "
                    "(F1), a F3 e a propria pagina de produto —, com a casa do `sub_id_2` "
                    "vazia no `utm_content` do 301. Um rotulo so nao separaria as tres: "
                    "sao links diferentes. A medicao esta em `regras/superficies.py`."),
            }
        elif gravar and erro:
            # A CAUSA FICA GRAVADA, porque motivo velho manda a execucao seguinte
            # nem tentar (25.4-b.3) e lacuna sem motivo manda tentar as cegas.
            c["piso_da_busca"] = {
                "chave": chave,
                "url_busca_produto": crua,
                "url_busca": None,
                "motivo_sem_url_busca": "ULTIMA TENTATIVA em %s: %s" % (hoje, erro),
                "encurtamento_tentado_em": hoje,
            }
    return relatorio


def conferir(a):
    """O portao, SEM REDE: toda consulta DECLARADA tem piso, e o piso se reconfere
    a partir da chave — URL digitada a mao e o que esta regua existe para
    impedir (a mesma regua do piso do banco, na mesma ilha)."""
    falhas = []
    vistas = 0
    for c in consultas_que_servem(a):
        vistas += 1
        onde = "consulta %s" % c["id"]
        p = c.get("piso_da_busca")
        if not p:
            falhas.append("%s: e declarada para publicar e nao tem `piso_da_busca`. Com "
                          "vitrine, a pagina serve cartao com ficha de anuncio e nenhuma saida "
                          "para o dia em que ela esgotar; SEM vitrine ela serve a caixa de "
                          "ausencia e o piso e a unica saida de compra que lhe resta (25.2)."
                          % onde)
            continue
        if p.get("chave") != c["chave_escolhida"]:
            falhas.append("%s: o piso foi medido na chave %r e a consulta escolhe %r hoje. "
                          "Chave mudou e o piso ficou para tras." % (onde, p.get("chave"),
                                                                     c["chave_escolhida"]))
        if p.get("url_busca_produto") != url_crua(c["chave_escolhida"]):
            falhas.append("%s: `url_busca_produto` nao e a URL que a chave produz hoje. URL "
                          "digitada a mao e o que esta regua existe para impedir." % onde)
        if not p.get("encurtamento_tentado_em"):
            falhas.append("%s: tem piso e nao diz QUANDO o encurtamento foi tentado (25.2-b)." % onde)
        if p.get("url_busca"):
            if not str(p["url_busca"]).startswith("https://s.shopee.com.br/"):
                falhas.append("%s: `url_busca` nao e link encurtado da Shopee: %r"
                              % (onde, p["url_busca"]))
            if p.get("sub_id_1") != SUB_ID_1:
                falhas.append("%s: `sub_id_1` = %r, e nesta ilha ele e sempre %r (25.8)."
                              % (onde, p.get("sub_id_1"), SUB_ID_1))
            if p.get("motivo_sem_url_busca"):
                falhas.append("%s: tem `url_busca` E `motivo_sem_url_busca`. Sobra de passada "
                              "velha lida como causa e pior que lacuna." % onde)
            # O `sub_id_2` DA SUPERFICIE PROPRIA (18/12/2026, secao 7). Link com a
            # casa vazia foi MEDIDO no ar neste piso: `utm_content=rodametria----`.
            propria = sup.sub_id_2_de(c["id"])
            if p.get("sub_id_2") != propria:
                falhas.append("%s: o piso declara `sub_id_2` %r, e a superficie propria desta "
                              "consulta e %r. A secao 7 manda o segundo sub-id nomear a origem, "
                              "e sem ele a venda chega sem saber de que tela veio."
                              % (onde, p.get("sub_id_2"), propria))
            # E O LINK DE CADA FERRAMENTA QUE SERVE A MESMA PRATELEIRA.
            esperadas = sup.ferramentas_da_prateleira(str(c.get("slug") or ""))
            mapa = p.get(sup.CAMPO) or {}
            sobrando = sorted(set(mapa) - set(esperadas))
            if sobrando:
                falhas.append("%s: `%s` traz superficie(s) que nenhuma ferramenta serve nesta "
                              "prateleira: %s. Link gerado por nada envelhece como se fosse "
                              "servido." % (onde, sup.CAMPO, ", ".join(sobrando)))
            for f in esperadas:
                lido = sup.link_da_superficie(p, f)
                if lido["por_que_nao"]:
                    falhas.append("%s: a ferramenta %s serve este piso e nao tem link proprio — "
                                  "%s." % (onde, f, lido["por_que_nao"]))
                elif lido["url_busca"] == p.get("url_busca"):
                    falhas.append("%s: o link da ferramenta %s e BYTE A BYTE o link base. Dois "
                                  "sub-ids diferentes nunca devolvem o mesmo encurtamento, entao "
                                  "isto e copia e nao geracao (25.8)." % (onde, f))
        elif not p.get("motivo_sem_url_busca"):
            falhas.append("%s: sem `url_busca` e sem o motivo. Lacuna sem causa manda a "
                          "execucao seguinte tentar as cegas (25.4-b.3)." % onde)
    if not vistas:
        falhas.append("nenhuma consulta esta declarada para publicar — este portao ficou cego")
    return falhas, vistas


def main():
    p = argparse.ArgumentParser(add_help=True)
    p.add_argument("--gravar", action="store_true")
    p.add_argument("--conferir", action="store_true")
    a_ = p.parse_args()
    a = ler()

    if a_.conferir:
        falhas, vistas = conferir(a)
        print("CONFERENCIA DO PISO DA VITRINE — RODAMETRIA (sem rede)")
        for f in falhas:
            print("FALHA %s" % f)
        print("")
        print("%d consulta(s) com pagina, %d falha(s)." % (vistas, len(falhas)))
        print("APROVADO" if not falhas else "REPROVADO")
        return 1 if falhas else 0

    rel = trabalhar(a, a_.gravar)
    for l in rel:
        print("PISO  %-22s %-30s %s" % (l["id"], l["chave"], l["curto"] or ("ERRO: %s" % l["erro"])))
    print("")
    print("%d consulta(s) medida(s), %d com link." % (len(rel), sum(1 for l in rel if l["curto"])))
    if a_.gravar:
        ANUNCIOS.write_text(json.dumps(a, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("GRAVADO em dados/anuncios-por-consulta.json.")
    else:
        print("(nada gravado — use --gravar)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
