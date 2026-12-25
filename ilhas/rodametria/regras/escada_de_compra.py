# -*- coding: utf-8 -*-
"""
O DEGRAU DA ESCADA DE COMPRA DA 25.1 — UMA FUNCAO SO, PARA AS DUAS CAMADAS.

Esta regra nasceu dentro de `ferramentas/gerar-vitrine-de-produto.py` em
16/11/2026 (item 3 do despacho da ronda daquele dia) e mudou para ca em
25/12/2026, pelo item 2 do despacho da ronda de 25/12. **Ela nao mudou de
conteudo na mudanca: so de endereco.**

POR QUE ELA SAIU DE LA, E A CAUSA E A 20.7
==========================================
O item 2 daquele despacho mediu, registro por registro, que
`dados/anuncios-por-consulta.json` trazia **179 de 179** com
`degrau_da_escada: 1` — e esse campo guarda o degrau da escada de
PALAVRA-CHAVE da 25.6, nao o da escada de DURABILIDADE da 25.1. O
`dados/esquema-banco.json` da ilha, porem, descrevia o campo com a regua da
25.1 (*"pelo NOME DA LOJA carregar a marca do registro"*) e exigia, ao lado
dele, a frase de **como** o degrau foi medido — frase que nao existia em
registro nenhum. Dois donos, um nome so.

O conserto pede o degrau da 25.1 **gravado no banco de coleta**, e ele ja
estava calculado, certo e com a frase, do outro lado da fabrica: na vitrine.
Copiar a funcao para o coletor seria a segunda declaracao do mesmo fato, que e
a armadilha que esta ilha ja pagou mais de uma vez (20.7). Entao a funcao mudou
para `regras/`, que e onde esta ilha guarda regra que mais de uma ferramenta
usa, e as duas camadas passam a importar a MESMA.

A REGUA, E ELA E A DA 25.10 AO PE DA LETRA
==========================================
O degrau 1 se mede pelo NOME DA LOJA CARREGAR A MARCA DO REGISTRO, e a lista de
marcas sai do banco desta ilha (`dados/veiculos.json`), nunca de uma lista
escrita aqui — a disciplina da 25.9(3), *"a lista de codigos sai do banco,
nunca de lista escrita na regua"*. `shopType` (gravado como `tipo_de_loja`)
**nao** e consultado como decisor: a 25.10 mediu que ele e o programa de
vendedor da plataforma e saiu `[1]` em `Auto Home Shop` e `[]` em
`HONEYWHALE-Scooter`. Ele viaja ao lado, como procedencia.

E CADA ITEM LEVA A FRASE DE COMO O DEGRAU FOI MEDIDO, que e a outra metade da
exigencia da 25.10: *"toda ilha grava, junto do degrau, COMO ele foi medido, em
palavras, no proprio registro. Degrau sem essa frase e degrau que ninguem
consegue reauditar."*

O DEFEITO ORIGINAL, GUARDADO AQUI PELA 28.4, porque e ele que paga a regra: os
24 itens das tres paginas estavam gravados com `degrau: 1` e NENHUM era loja
oficial de fabricante — eram `3B LOJA`, `Boa sorte vem`, `vipcasa`, `GTRBSHOP`,
`Auto Home Shop`. E a causa nao foi descuido: o comentario que estava no lugar
dizia, com todas as letras, *"estes links sao `url_produto` encurtado, ou seja
FICHA, entao o degrau de compra e 1"*. A deducao e falsa e e facil de fazer —
ficha de produto e o que o degrau 1 e o 3 TEM EM COMUM; o que separa os dois e
DE QUEM e a loja.
"""
import json
import os
import unicodedata as _unicodedata

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VEICULOS = os.path.join(RAIZ, 'dados', 'veiculos.json')


def sem_acento(texto):
    """Minuscula e sem acento — o nome da loja vem dos dois jeitos."""
    t = _unicodedata.normalize('NFD', (texto or '').lower())

    return ''.join(c for c in t if _unicodedata.category(c) != 'Mn')


def marcas_do_registro(caminho=None):
    """As marcas que o banco desta ilha conhece, normalizadas. Nunca uma lista
    escrita aqui: lista na regua envelhece calada quando o banco cresce."""
    with open(caminho or VEICULOS, encoding='utf-8') as f:
        registros = json.load(f).get('registros') or []
    marcas = {}
    for r in registros:
        bruta = (r.get('marca') or '').strip()
        if bruta:
            marcas[sem_acento(bruta)] = bruta

    return marcas


def degrau_de_compra(a, marcas):
    """(degrau, como_foi_medido) para um anuncio da Shopee com ficha de produto.

    Devolve 1 so quando o nome da loja carrega uma marca do registro; nos outros
    casos devolve 3, que e o que a 25.1 reserva para "anuncio de vendedor comum
    na Shopee". O degrau 4 (link de busca) nao nasce aqui: ele e decidido na
    TELA, pela casca, no dia em que a ficha morre — e e por isso que todo item
    leva `url_busca` (25.2).
    """
    loja = (a.get('loja') or '').strip()
    nome = sem_acento(loja)
    achada = next((bruta for chave, bruta in sorted(marcas.items())
                   if chave and chave in nome), None)
    tipo = a.get('tipo_de_loja')
    if achada:
        return 1, (
            'degrau 1 da 25.1: o nome da loja "%s" carrega a marca "%s", que e marca de '
            'registro do banco desta ilha (dados/veiculos.json), e a 25.10 define essa '
            'presenca como a regua do degrau 1. Medido no nome da loja, sem acento e sem '
            'caixa, contra as %d marcas do banco; `tipo_de_loja` %s NAO foi decisor '
            '(25.10: ele e o programa de vendedor da plataforma, nao a relacao com o '
            'fabricante), e viaja neste mesmo registro como procedencia.'
            % (loja, achada, len(marcas), tipo))
    return 3, (
        'degrau 3 da 25.1 ("anuncio de vendedor comum na Shopee, ultimo recurso"): o nome '
        'da loja "%s" nao carrega nenhuma das %d marcas de registro do banco desta ilha '
        '(dados/veiculos.json), que e a regua do degrau 1 pela 25.10. O link e ficha de '
        'produto encurtada, e ficha e o que o degrau 1 e o 3 tem em comum — o que separa os '
        'dois e de quem e a loja. `tipo_de_loja` %s NAO foi decisor (25.10) e viaja neste '
        'mesmo registro como procedencia. O piso da 25.2 esta neste item em `url_busca`, '
        'que e o que a 25.1 exige justamente deste degrau.'
        % (loja, len(marcas), tipo))
