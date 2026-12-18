#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AS SUPERFICIES DESTA ILHA, E O `sub_id_2` DE CADA UMA (18/12/2026).

O DEFEITO QUE ESTE MODULO EXISTE PARA FECHAR, MEDIDO NO AR E NAO SUPOSTO.
----------------------------------------------------------------------
A secao 7 do ARQUIPELAGO.md e literal: *"Shopee: `Sub_id 1` = nome da ilha,
`Sub_id 2` = codigo da ferramenta de origem"*. Medido em 18/12/2026 as 13h3xZ,
resolvendo os links ENCURTADOS que esta ilha serve e lendo o `utm_content` do
301 — que e onde os sub-ids viajam, em cinco casas separadas por hifen:

    s.shopee.com.br/5VWwu572a8  -> utm_content=rodametria----
    s.shopee.com.br/1BNTcrnmhl -> utm_content=rodametria----
    s.shopee.com.br/115KlvPLVq -> utm_content=rodametria-patineteeletrico---

Os dois primeiros sao, respectivamente, o piso da 25.2 da prateleira do patinete
(servido pela HOME, que e a F1, pela F3 e pela pagina de produto) e o
`url_busca` da ficha do `honeywhale-m2-max` (servido pela F2). **A casa do
`sub_id_2` deles esta VAZIA**: uma venda que chegue por eles nao sabe dizer de
qual ferramenta veio. O terceiro e um cartao de anuncio da pagina de produto, e
ele carrega a superficie — porque `coletar-por-consulta.py` ja escreve
`sub_id_2` por consulta desde que a vitrine nasceu.

E O PIOR NAO E A CASA VAZIA, E A COLISAO: `5VWwu572a8` e **o mesmo link** em
tres telas — `/` (F1), `/peso-maximo-patinete-eletrico/` (F3) e
`/veiculos/patinete-eletrico/`. Mesmo que a casa fosse preenchida com um valor
so, as tres seriam indistinguiveis. **Um link por superficie, e nao um link com
um rotulo**, e por isso este modulo existe.

O QUE ELE DECIDE, E E A OPCAO (a) DO ITEM ABERTO DE 10/12/2026.
--------------------------------------------------------------
O item *"O `sub_id_2` DO UNICO REGISTRO COM PISO"*, aberto no `PROMPT.md` desta
ilha em 10/12/2026, poe tres saidas na mesa: **(a)** um link por ferramenta,
**(b)** `sub_id_2` = a superficie (`veiculos`), **(c)** declarar `null` com o
motivo escrito. Escolhida a **(a)**, e a causa e a propria secao 7: ela nomeia a
FERRAMENTA, e a (b) responderia outra pergunta — em que pagina o link estava —
enquanto a (c) desiste da pergunta. O custo da (a) esta dito na cara: ela
MULTIPLICA a geracao de link por superficie (o piso do patinete passa de 1 link
para 3). Na Shopee isso e barato e nao tem teto de calendario (secao 7, e a rota
e a 25.6); no Mercado Livre seria clique humano, e por isso esta decisao vale
hoje so para a Shopee.

E o que a medicao acrescentou ao item de 10/12, que o enxergava em UM registro:
o defeito nao e de um registro, e de **toda** saida de compra que uma FERRAMENTA
serve nesta ilha. Os cartoes da pagina de produto estao certos; o piso da 25.2 e
a ficha da F2 estao os dois com a casa vazia.

A REGRA, E ELA CABE EM UMA FRASE: o link que uma tela serve carrega o
`sub_id_2` da superficie DAQUELA tela, e quando duas telas servem o mesmo
destino sao dois links, nao um.
"""

import re

# AS TRES FERRAMENTAS DESTA ILHA. O codigo e o proprio nome: ele ja e minusculo
# e sem hifen, que e o que a Shopee aceita e o que a etiqueta do Mercado Livre
# exige (secao 7). Nao ha o que sanear aqui, e a funcao abaixo o prova em vez de
# supor.
FERRAMENTAS = ("f1", "f2", "f3")

# QUAL PRATELEIRA RESPONDE POR CADA FERRAMENTA — e esta e a SEGUNDA escrita da
# decisao, de proposito (secao 8: decisao se escreve duas vezes e se confere).
# A PRIMEIRA mora em quem a toma: `PRATELEIRA_DA_CATEGORIA` de `regras/f1.py` e
# `PRATELEIRA` de `regras/f3.py`. O portao `ferramentas/teste-sub-id-da-
# superficie.py` compara as duas escritas e REPROVA quando divergirem — copiar
# daqui para la, ou de la para ca, e o que ele existe para pegar.
#
# A F2 NAO ESTA NESTE MAPA, E ISSO NAO E ESQUECIMENTO: ela nao serve piso de
# prateleira. A saida de compra dela sai da FICHA de cada registro
# (`afiliado.url` e `afiliado.url_busca` de `dados/veiculos.json` e de
# `dados/pecas.json`), e o `sub_id_2` daqueles links e `f2` pelo mesmo motivo —
# so que gravado no proprio registro, nao no banco de ofertas.
PRATELEIRA_DA_FERRAMENTA = {
    "f1": ("veiculos/bicicleta-eletrica",
           "veiculos/patinete-eletrico",
           "veiculos/moto-eletrica"),
    "f3": ("veiculos/patinete-eletrico",),
}

# O CAMPO ONDE OS LINKS POR SUPERFICIE MORAM, dentro do `piso_da_busca` de cada
# consulta. Ele esta num literal so porque e lido em quatro lugares — este
# modulo, `regras/f1.py`, `regras/f3.py` e o portao — e nome de campo digitado
# em quatro lugares diverge em tres.
CAMPO = "por_superficie"


def sub_id_2_de(nome):
    """So letras e digitos: a Shopee recusa o resto e a etiqueta do ML tem teto
    de 30 (secao 7). Derivado do nome e nunca digitado.

    E a MESMA regra de `sub_id_2_de()` em `ferramentas/coletar-por-consulta.py`,
    que a aplica ao `id` da consulta desde que a vitrine nasceu. O portao compara
    as duas sobre a mesma entrada: duas grafias de sub-id sao duas atribuicoes
    para a mesma venda.
    """
    return re.sub(r"[^0-9a-z]", "", (nome or "").lower())[:24]


def ferramentas_da_prateleira(slug):
    """Quais FERRAMENTAS servem o piso desta prateleira, em ordem.

    ENTRA o slug da consulta (`veiculos/patinete-eletrico`); SAI a tupla das
    ferramentas que servem aquele piso na tela. Prateleira que nenhuma ferramenta
    serve devolve tupla vazia — e vazio aqui nao e falha: a pagina de produto
    serve o piso dela com a superficie PROPRIA, que nao e ferramenta nenhuma.
    """
    return tuple(f for f in sorted(PRATELEIRA_DA_FERRAMENTA)
                 if slug in PRATELEIRA_DA_FERRAMENTA[f])


def link_da_superficie(piso, ferramenta):
    """O link que ESTA ferramenta serve, lido do `piso_da_busca` de uma consulta.

    DEVOLVE sempre um dicionario com as tres chaves — `url_busca`, `sub_id_2` e
    `por_que_nao` —, nunca None e nunca lanca: quem chama imprime tela, e chave
    que falta e lida pelo navegador como `undefined`, que nao tem causa.

    O QUE ELA NAO FAZ, de proposito: nao cai para o link BASE em silencio. Ela
    devolve `url_busca: None` com a causa escrita, e quem chama decide — porque
    cair para o base calado e publicar uma atribuicao errada com cara de certa,
    que e o defeito inteiro que este modulo veio fechar.
    """
    alvo = sub_id_2_de(ferramenta)
    mapa = (piso or {}).get(CAMPO) or {}
    linha = mapa.get(ferramenta) or {}
    url = str(linha.get("url_busca") or "").strip()
    sub2 = str(linha.get("sub_id_2") or "").strip()

    if not mapa:
        causa = ("o piso desta prateleira nao tem `%s`: ele foi colhido antes de "
                 "18/12/2026 e nunca mais. Rode "
                 "`ferramentas/coletar-piso-da-vitrine.py --gravar`" % CAMPO)
    elif not linha:
        causa = ("o piso tem `%s` e nao traz a superficie %r. Prateleira servida "
                 "por ferramenta que nao tem link proprio serve a atribuicao de "
                 "outra tela" % (CAMPO, ferramenta))
    elif not url:
        causa = str(linha.get("motivo_sem_url_busca") or
                    "a superficie %r existe no piso e esta sem `url_busca`" % ferramenta)
    elif not url.startswith("https://s.shopee.com.br/"):
        causa = "o link da superficie %r nao e encurtado da Shopee: %r" % (ferramenta, url)
    elif sub2 != alvo:
        causa = ("o link da superficie %r declara `sub_id_2` %r, e o codigo desta "
                 "ferramenta e %r (secao 7)" % (ferramenta, sub2 or None, alvo))
    else:
        causa = ""

    return {
        "url_busca": url if "" == causa else None,
        "sub_id_2": sub2 if "" == causa else None,
        "por_que_nao": causa or None,
    }
