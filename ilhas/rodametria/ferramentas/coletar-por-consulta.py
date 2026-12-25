#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Colhe o dado COMERCIAL das consultas de produto da secao 30, consulta por consulta.

    python3 ferramentas/coletar-por-consulta.py --ensaio  [--so <id>]
    python3 ferramentas/coletar-por-consulta.py --gravar  [--so <id>] [--sem-link]
    python3 ferramentas/coletar-por-consulta.py --conferir   # SEM REDE

`--ensaio` nao toca no banco: escreve o laudo na tela e para (25.3).
`--conferir` nao chama a rede: recarrega `dados/anuncios-por-consulta.json`,
REAPLICA a regua de relevancia sobre os titulos gravados e reprova se algum
veredito gravado discordar do calculado, ou se algum numero do resumo nao
refizer. `--sem-link` grava sem chamar o encurtador, para medir a coleta sem
gastar chamada de geracao de link.

Credencial: `SHOPEE_APP_ID` e `SHOPEE_SECRET` no AMBIENTE (25.6). Esta
ferramenta nunca as imprime e nunca as grava.

---------------------------------------------------------------------------
A DIFERENCA ENTRE ESTA FERRAMENTA E AS DUAS QUE JA EXISTEM NESTA ILHA
---------------------------------------------------------------------------
`coletar-piso-de-compra.py` parte de um REGISTRO do banco e grava a BUSCA
encurtada daquele produto: o degrau 4 da escada da 25.1.
`coletar-oferta.py` parte do mesmo registro e procura a FICHA daquele produto:
os degraus 1 a 3, com as seis travas do casamento da 25.7.

Esta parte da CONSULTA. A pergunta nao e "onde se compra o Honeywhale M2 MAX",
e "o que a loja tem para quem digita `patinete eletrico`" — e quem decide e
`relevancia-do-anuncio.py`, que nao sabe de marca nenhuma. A 30.2 abriu esse
portao com todas as letras: anuncio de Shopee e de Mercado Livre e fonte valida
de dado COMERCIAL (titulo, preco, foto, medida e quantidade declaradas), com
fonte e data, e ali o anuncio nao precisa casar com registro do banco.

**Dado TECNICO continua fora.** O watt, a velocidade, o acelerador e a carga
maxima tem piso de nivel 5 no `niveis_minimos_por_campo` do esquema desta ilha,
e titulo de anuncio e nivel 6. Nada que sai daqui entra em campo tecnico de
registro nenhum: o que sai e anuncio, com o que ele declara e o que ele NAO
declara escritos lado a lado.

---------------------------------------------------------------------------
A ESCADA DE CHAVES, E POR QUE ELA EXISTE AQUI E NAO NA `coletar-por-consulta`
DAS OUTRAS ILHAS
---------------------------------------------------------------------------
No Clube do Mosaico a chave da loja E a consulta: quem digita `torques para
mosaico` no Google acha torques na Shopee com a mesma palavra. Aqui elas
divergem, e a divergencia foi medida em 29/10/2026 nas seis cabecas do dossie:
`patinete eletrico` devolve ZERO patinete de adulto nas 20 primeiras ofertas, e
`patinete eletrico adulto` devolve doze. A consulta e a palavra da PESSOA; a
chave e a palavra da LOJA. Por isso cada consulta declara uma escada, do degrau
mais especifico para o mais largo, a escada PARA no primeiro degrau que alcanca
o piso de tres, e o degrau que casou fica gravado em cada anuncio.

E o degrau NAO e escolhido por quem escreve: e medido. Chave que devolve menos
de tres anuncios que servem nao vira a chave da pagina — a escada desce, e os
degraus medidos ficam gravados em `escada_medida`, que e procedencia e e o que a
ronda compara para ver uma palavra-chave morrer sem ninguem avisar.

E CADA DEGRAU LE A JANELA INTEIRA DA CHAVE, nao a primeira pagina dela: ver
`JANELA_DE_PAGINAS` e `ler_a_janela()`, com a medicao de 07/12/2026 que mostrou
o teto de preco publicado valendo 18% do teto da propria chave.
"""
import argparse
import datetime
import importlib.util
import json
import os
import re
import statistics
import sys
import time

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FERRAMENTAS = os.path.join(RAIZ, 'ferramentas')
DECLARACAO = os.path.join(RAIZ, 'dados', 'consultas-de-produto.json')
BANCO = os.path.join(RAIZ, 'dados', 'anuncios-por-consulta.json')

SUB_ID_1 = 'rodametria'      # a Shopee recusa sub-id com hifen ou sublinhado
QUANTOS = 20
# A JANELA DA CHAVE TEM TRES PAGINAS, E ATE 07/12/2026 ELA TINHA UMA SEM NINGUEM
# TER ESCRITO ISSO EM LUGAR NENHUM. `QUANTOS = 20` e o teto POR CHAMADA, e a
# chamada era uma: `api.buscar(chave, quantos=QUANTOS)`, com `pagina` no valor
# padrao de 1. Ou seja: a faixa, a mediana e as contagens que as paginas desta
# secao publicam como fato de MERCADO eram fato da PRIMEIRA PAGINA de uma chave,
# e a escada de degraus nunca teve como saber o que havia na segunda.
#
# MEDIDO EM 07/12/2026, em ensaio, com a REGUA DESTA ILHA julgando cada anuncio:
#
#   `bicicleta eletrica adulto`  pagina 1:  8 entram, R$ 2.239,99 a R$  2.499,99
#                                pagina 2: 13 entram, R$ 2.399,00 a R$ 13.999,00
#                                pagina 3: 12 entram, R$ 2.248,98 a R$ 13.999,00
#   `patinete eletrico adulto`   pagina 1: 14 entram, R$ 1.297,13 a R$  2.699,00
#                                pagina 2: 16 entram, R$ 1.799,00 a R$  7.788,99
#                                pagina 3: 20 entram, R$ 1.799,00 a R$  7.999,00
#
# O TETO PUBLICADO DA BICICLETA ERA 18% DO TETO DA PROPRIA CHAVE (R$ 2.499,99
# contra R$ 13.999,00) e o do patinete era 34% (R$ 2.699,00 contra R$ 7.999,00).
# A pagina dizia, na primeira linha que o visitante le, "A bicicleta eletrica de
# adulto a venda hoje custa de R$ 2.239,99 a R$ 2.499,99" — verdade sobre os
# oito anuncios que ela conferiu, e um numero que o visitante le como o preco da
# coisa. E a mesma familia que esta ilha ja pagou duas vezes: o numero da tela
# era sobre a JANELA DO INSTRUMENTO e a frase era sobre o mundo.
#
# POR QUE TRES E NAO UMA NEM DEZ: uma e o que estava medido como insuficiente.
# Dez seria janela escolhida por gosto. Tres e o que o ensaio de 07/12 mediu com
# a regua desta ilha — na terceira pagina da bicicleta o teto ja nao se move
# (R$ 13.999,00 nas duas ultimas) e no patinete ele anda 2,7% (7.788,99 para
# 7.999,00): a serie que decide a janela e a do TETO, e ela estabiliza aqui.
# Janela maior se abre quando uma coleta medir o teto ainda andando na pagina 3.
JANELA_DE_PAGINAS = 3
# O QUE NAO SE PERDOA AO LER A JANELA: erro de codigo. Ver o `raise` em
# `ler_a_janela()` e a medicao que o pagou, no comentario de la.
ERRO_DE_PROGRAMACAO = (TypeError, AttributeError, NameError, KeyError, IndexError)
PAUSA = 0.5
PISO_DA_30_2 = 3
# O RECUO COM QUE ESTE ARQUIVO E GRAVADO, declarado UMA vez. Ele estava escrito
# so dentro do `--gravar` daqui, e a ferramenta que aplicou a repeticao da loja
# em 16/11/2026 gravou com outro — o diff saiu com o arquivo INTEIRO reformatado,
# 2.199 linhas trocadas para marcar um anuncio. Formato de arquivo gerado e fato
# do dono dele: quem grava le daqui.
RECUO_DO_BANCO = 1
HOJE = datetime.date.today().isoformat()


def _modulo(nome, caminho):
    spec = importlib.util.spec_from_file_location(nome, caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


rel = _modulo('relevancia', os.path.join(FERRAMENTAS, 'teste-relevancia-do-anuncio.py'))
# A REGRA DO DEGRAU DA ESCADA DE DURABILIDADE DA 25.1, que mora em `regras/`
# desde 25/12/2026 justamente porque este arquivo e a vitrine precisam dela
# (20.7). Ver `regras/escada_de_compra.py` e `regras/LEIA.md`.
esc = _modulo('escada_de_compra', os.path.join(RAIZ, 'regras', 'escada_de_compra.py'))

_MARCAS = []


def marcas():
    """As marcas do banco desta ilha, lidas UMA vez por execucao.

    Elas sao a regua do degrau 1 da 25.1 pela 25.10 e saem de
    `dados/veiculos.json` — nunca de lista escrita aqui, porque lista na regua
    envelhece calada no dia em que o banco de registros cresce.
    """
    if not _MARCAS:
        _MARCAS.append(esc.marcas_do_registro())
    return _MARCAS[0]

# A DIMENSAO DA FOTO E LIDA DE UM LUGAR SO, e o lugar e `coletar-oferta.py`.
# A secao 8 do contrato separa as duas metades com todas as letras: DECISAO se
# escreve duas vezes e se confere; FATO EXTERNO se le de um lugar so, porque
# "ninguem redescobre fato externo de forma independente, entao a segunda
# escrita dele nao confere nada e so cria duas verdades". Largura e altura de um
# arquivo na CDN sao fato externo. Quem decide se a foto ENTRA e desta
# ferramenta; quem le os bytes e aquela.
oferta_mod = _modulo('coletar_oferta', os.path.join(FERRAMENTAS, 'coletar-oferta.py'))
medir_foto = oferta_mod.medir_foto


def shopee():
    """A API so e carregada quando a rede vai ser usada: `--conferir` nao a quer."""
    return _modulo('shopee_api', os.path.abspath(
        os.path.join(RAIZ, '..', '..', 'ferramentas', 'shopee-api.py')))


def declaracao():
    with open(DECLARACAO, encoding='utf-8') as f:
        return json.load(f)


def sub_id_2_de(id_da_consulta):
    """So letras e digitos: a Shopee recusa o resto, e o ML tem teto de 30.

    Derivado do `id` da consulta e nunca digitado, pelo mesmo motivo que o ID de
    medicao do GA4 mora numa constante.
    """
    return re.sub(r'[^0-9a-z]', '', (id_da_consulta or '').lower())[:24]


# ---------------------------------------------------------------------------
# O NUMERO PROPRIO
#
# A 30.2 pede UM numero proprio por pagina, e a declaracao de cada consulta diz
# qual. Hoje ha uma forma, e ela nao e estimada: `faixa_de_preco`, o menor e o
# maior preco entre os anuncios que SERVEM, com a mediana ao lado e a contagem de
# sobre quantas ofertas ela foi feita.
#
# A CONTAGEM DO ROTULO DE POTENCIA viaja junto, e ela e o numero que e a TESE
# desta ilha: de quantos anuncios declaram watt, quantos dizem se o watt e
# nominal ou de pico. Ela nao e o numero proprio declarado — e a prestacao de
# contas da secao 7 em forma de contagem, e e o que separa esta pagina de uma
# lista de precos.
#
# Os dois sao RECALCULADOS por `--conferir` e comparados com o gravado: numero
# que a ilha publica sobre si mesma nasce contado, e continua contado na passada
# seguinte (secao 8).
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# A MESMA LOJA ANUNCIANDO A MESMA OFERTA DUAS VEZES — 16/11/2026
#
# MEDIDO NO AR em `/veiculos/moto-eletrica/`, a pagina que nasceu na manha do
# mesmo dia, e o estrago era de TRES ordens diferentes ao mesmo tempo:
#
#   cartao 1  "11.11 Moto Eletrica Adulto Panda A4 ... 150kg"   R$ 1.096,38
#   cartao 2  "Moto Eletrica Adulto Panda A4 ... 150kg"         R$ 1.522,76
#
# os dois da loja `francyellenoliveira`, shop_id 277054573, item 58273014613 e
# 58273026115 — o mesmo veiculo, nos DOIS cartoes mais caros da tela.
#
#   (1) O LEITOR PAGA PELO CARTAO ERRADO. Clicar no segundo custa R$ 426,38 mais
#       (38,9%) pelo MESMO produto da MESMA loja. Nao e escolha a oferecer: e a
#       pagina cobrando do leitor por existir.
#   (2) A MEDIANA PUBLICADA ESTAVA ERRADA. Com o repetido dentro, a pagina
#       publicava mediana de R$ 5.011,38 sobre 4 ofertas; sobre as 3 ofertas
#       DISTINTAS ela e R$ 8.500,00. A diferenca e de R$ 3.488,62, e e a
#       cicatriz do item 3 do despacho de 04/11/2026 num traje novo — lá a
#       mediana virou o MINIMO porque cinco anuncios tinham o mesmo preco, e o
#       conserto daquele dia alcancou o CARROSSEL e nao a CONTA.
#   (3) TODA FRASE "X DOS 4" CONTAVA O MESMO ANUNCIO DUAS VEZES: "2 dos 4
#       declaram a carga maxima, e os 2 dizem o mesmo numero: 150 kg" — os 2
#       eram um.
#
# POR QUE O `escolher_carrossel` DO GERADOR NAO PEGAVA, e ele nao esta errado: a
# regra dele e de PRECO ("enquanto houver preco que o carrossel ainda nao mostra,
# a vaga e dele") e os dois precos sao DISTINTOS. Ela recusa deduplicar por
# produto com a razao certa — *"deduplicar oferta equivalente exigiria afirmar
# que dois anuncios de duas lojas SAO o mesmo produto, e esta ilha nao mede
# isso"*. Esta passada nao fura aquela recusa: ela e de UMA LOJA SO, e quem
# afirma a identidade e o VENDEDOR, que escreveu os dois titulos (ver
# `chave_de_oferta_da_loja` na regua).
#
# E ELA NAO E UMA RECUSA DE RELEVANCIA, E `serve` NAO E TOCADO. O anuncio
# repetido E o produto da pagina — ele e exatamente igual ao que ficou. Escrever
# `serve: False` nele seria o item 3 do despacho de 16/11 acontecendo outra vez:
# duas perguntas diferentes num campo so. `serve` responde "e o produto desta
# pagina?"; `repetido_por` responde "esta oferta ja esta nesta pagina, mais
# barata?". Quem le a pagina usa `entra_na_pagina`, que e as duas.
#
# E ELA NAO E QUARENTENA, e isto e deliberado: a quarentena da 25.11 e para
# anuncio que MORREU e ela atravessa a coleta seguinte de proposito. Aqui o
# repetido esta VIVO, e no dia em que o mais barato sair do ar o mais caro passa
# a ser a unica oferta daquele veiculo — e tem de voltar sozinho. Por isso esta
# marca e DERIVADA, recalculada do zero em toda passada (`a.pop`), como o
# `energia_wh` do `derivar-banco.py`. Marca derivada que se grava uma vez e
# nunca se refaz e a divida que a 25.11 pagou do outro lado.
#
# QUEM FICA E O MAIS BARATO, e o desempate e o `item_id` menor: precos iguais
# com o mesmo nome na mesma loja sao a mesma oferta duplicada, e escolher pelo
# `item_id` e escolher o anuncio mais antigo da loja em vez de deixar a ordem do
# dicionario decidir.
# ---------------------------------------------------------------------------
CAUSA_DA_REPETICAO = 'mesma_oferta_repetida_pela_loja'


def entra_na_pagina(a):
    """O anuncio entra na tela e nas CONTAS da pagina?

    Duas perguntas, e as duas no mesmo lugar porque toda conta desta pagina quer
    as duas: `serve` (e o produto desta pagina) e `repetido_por` (esta oferta ja
    esta aqui, mais barata). Ela existe para nao haver um segundo filtro escrito
    a mao em cada conta — era `a['serve']` em quatro lugares, e trava nova
    entraria em tres deles (20.7).
    """
    return bool(a.get('serve')) and not a.get('repetido_por')


def marcar_repeticao_da_loja(bloco, dizer=False):
    """Marca como repetida a oferta que a MESMA loja anuncia duas vezes.

    Devolve a lista dos anuncios marcados. Recalcula do zero: a marca de ontem
    e apagada antes, porque ela e derivada do preco de HOJE (ver o comentario
    acima). `dizer=True` imprime cada marca — a secao 8 nao admite que uma
    passada deixe oferta de fora em silencio.
    """
    for a in bloco.get('anuncios') or []:
        a.pop('repetido_por', None)

    grupos = {}
    for a in bloco.get('anuncios') or []:
        # SO QUEM TEM PRECO E JULGADO: sem preco nao ha "mais barato" a medir, e
        # anuncio sem preco ja nao entra na faixa nem no carrossel. Inventar um
        # criterio de desempate para ele seria escolher no escuro.
        if not a.get('serve') or a.get('preco') is None:
            continue
        chave = (a.get('shop_id'), rel.chave_de_oferta_da_loja(a.get('titulo')))
        if not chave[1]:
            continue
        grupos.setdefault(chave, []).append(a)

    marcados = []
    for (shop_id, _), grupo in sorted(grupos.items(), key=lambda kv: str(kv[0])):
        if len(grupo) < 2:
            continue
        grupo = sorted(grupo, key=lambda a: (a['preco'], int(a.get('item_id') or 0)))
        fica = grupo[0]
        for a in grupo[1:]:
            diferenca = round(a['preco'] - fica['preco'], 2)
            a['repetido_por'] = {
                'causa': CAUSA_DA_REPETICAO,
                'mesmo_que': fica.get('item_id'),
                'mais_caro_em_brl': diferenca,
                # COMO FOI MEDIDO, EM PALAVRAS, NO PROPRIO REGISTRO: e a
                # exigencia que a 25.10 poe no degrau de compra, e ela vale
                # igual aqui — marca que ninguem consegue reauditar e marca que
                # ninguem vai desfazer no dia em que estiver errada.
                'como_foi_medido': (
                    'a loja %s (shop_id %s) anuncia os itens %s e %s com o MESMO nome '
                    'depois de tirada a cabeca de campanha do titulo, e quem declarou '
                    'que a cabeca nao e nome foi ela mesma, publicando as duas formas. '
                    'Ficou o mais barato (R$ %s contra R$ %s). A identidade e de UMA '
                    'loja so: titulo parecido entre lojas NAO e prova, e esta ilha nao '
                    'a usa (25.9).'
                    % (a.get('loja'), shop_id, fica.get('item_id'), a.get('item_id'),
                       ('%.2f' % fica['preco']).replace('.', ','),
                       ('%.2f' % a['preco']).replace('.', ','))),
            }
            marcados.append(a)
            if dizer:
                print('  REPETIDA: a loja %s anuncia o item %s pelo mesmo nome do item '
                      '%s e R$ %s mais caro; fica o mais barato.'
                      % (a.get('loja'), a.get('item_id'), fica.get('item_id'),
                         ('%.2f' % diferenca).replace('.', ',')))

    return marcados


def numero_proprio(pedido, anuncios):
    servem = [a for a in anuncios if entra_na_pagina(a) and a.get('preco') is not None]
    if pedido != 'faixa_de_preco':
        return (None, 'forma de numero proprio nao implementada: %r' % pedido)
    if len(servem) < PISO_DA_30_2:
        return (None, 'menos de %d anuncios com preco' % PISO_DA_30_2)
    precos = sorted(a['preco'] for a in servem)

    return ({
        'de': precos[0],
        'ate': precos[-1],
        'mediana': round(statistics.median(precos), 2),
        'sobre_quantas_ofertas': len(precos),
    }, None)


def contagem_de_rotulo(anuncios):
    """Quantos titulos declaram watt, e quantos dizem QUAL watt e."""
    # `pico_e_outro_watt` ENTROU EM 25/12/2026 pelo item 3 do despacho da ronda
    # daquele dia. Ele entra nas DUAS somas derivadas, e cada uma por um motivo
    # proprio: declara watt (sao dois), e diz qual e um deles (o de pico). Com
    # isso a frase do censo da pagina da moto nao se mexe — `dizem_qual_watt`
    # continua 1 de 3 —, e e o CARTAO daquele anuncio que deixa de afirmar a
    # ausencia do nominal. Chave que falta aqui vira `KeyError` na soma e nao
    # numero errado em silencio: foi por isso que o dicionario nasceu com as
    # chaves escritas e nao com `defaultdict`.
    conta = {r: 0 for r in rel.ROTULOS_DE_POTENCIA}
    for a in anuncios:
        if entra_na_pagina(a):
            conta[a['rotulo_de_potencia']] = conta.get(a['rotulo_de_potencia'], 0) + 1
    conta['declaram_watt'] = sum(v for k, v in conta.items() if k != 'sem_watt')
    conta['dizem_qual_watt'] = sum(conta[k] for k in rel.ROTULOS_QUE_DIZEM_QUAL_WATT)

    return conta


# ---------------------------------------------------------------------------
# A COLETA
# ---------------------------------------------------------------------------
# A Open API devolve `priceMin` como TEXTO ("1399.90"), nao como numero. Quem
# nao converter soma preco com `+` e concatena, ou chama `round()` num str e
# morre — foi o que esta ferramenta fez na primeira passada. A conversao e
# estrita de proposito: preco que nao vira numero vira `None` com o motivo, e o
# anuncio deixa de contar para a faixa em vez de entrar com zero.
# ---------------------------------------------------------------------------
# A QUARENTENA DO ANUNCIO APOSENTADO — e ela mora AQUI, e nao na ferramenta que
# aposenta, por um motivo so: e ESTE arquivo que reescreve o bloco inteiro a
# partir da API. Sem a quarentena no caminho do `--gravar`, o anuncio esgotado
# VOLTA na proxima coleta, com o mesmo id, como oferta viva — e o conserto de
# 11/11/2026 se desfaria calado na primeira coleta seguinte.
#
# O ID DO APOSENTADO NAO VIVE EM CAMPO NENHUM, por desenho (item 1 do despacho
# de 11/11/2026: "zero ocorrencia em campo vivo do banco"). Ele vive DENTRO da
# prosa da quarentena, num formato fechado, e e de la que esta funcao o le.
# Prosa que e tambem a lista de quarentena nao envelhece separada da historia.
# O FORMATO FECHADO DA LINHA DE QUARENTENA (25.11), E ELE GANHOU O ROTULO CURTO
# DA CAUSA EM 16/11/2026. A linha ja guardava a causa em PROSA, e prosa nao se
# conta: a frase de leitor que a 25.11 exige — *"outra saiu da lista depois dessa
# leitura: a loja mostrava o produto como esgotado"* — era servida IGUAL para as
# duas causas, e desde 13/11 ela publicava `esgotado` para um anuncio cuja ficha
# devolve "O produto nao existe". A 25.11 pede a causa EM PALAVRAS na tela, e
# tela que diz a causa errada e pior que tela calada. O rotulo e o que a contagem
# le; a prosa continua sendo a historia.
# AS CAUSAS DE APOSENTADORIA, E CADA UMA E UM VEREDITO PROPRIO DO TESTE DE VIDA
# DA 25.4 — nenhuma delas se dobra em "vivo" (item 2(a) do despacho de 30/11/2026).
#
# `nao-listado` e `vendedor-de-ferias` entraram em 30/11/2026, e a causa esta
# medida: o teste de vida daquele dia abriu 13 fichas e achou DOIS estados que esta
# regua nao sabia nomear. O `58220113046` de `/veiculos/bicicleta-eletrica/` servia
# **"Nao Listado"** logo abaixo do titulo e, na MESMA tela, estoque 14, preco sem
# cupom e botao de compra ativo — nao e `esgotado` e nao e `produto-nao-existe`. E
# na robometria, no mesmo dia, `58212272304` servia "de ferias" + "Nao Listado" e
# `22995152053` servia "Esgotado" + "de ferias". Dois estados, duas ilhas, uma
# passada: nao e caso isolado.
#
# POR QUE NOMEAR IMPORTA MAIS QUE APOSENTAR: sem rotulo, a 25.11 manda a tela dizer
# que a oferta saiu e CALAR a causa — e a tela que cala a causa ensina a desconfiar
# do numero que esta certo, que e o argumento com que a propria 25.11 existe. O
# anuncio folgado em "vivo" e pior ainda: ele fica no carrossel sendo o teto da
# faixa de preco publicada, que e exatamente o que o `58220113046` era.
#
# QUEM ACRESCENTAR CAUSA AQUI acrescenta a frase de leitor no `$frases` de
# `snippets/rodametria-produto.php` na MESMA passada: `teste-causa-de-aposentadoria.py`
# reprova os dois mapas em desacordo, porque a tela SALTA calada a causa que nao
# conhece (20.7 — duas declaracoes do mesmo fato, e so uma sobe).
CAUSAS_DE_APOSENTADORIA = {
    'esgotado': 'a loja mostrava o produto como esgotado',
    'produto-nao-existe': 'a pagina do produto ja nao existia na loja',
    'nao-listado': 'a loja marcava o anuncio como nao listado',
    'vendedor-de-ferias': 'o vendedor estava de ferias',
}

PADRAO_APOSENTADO = re.compile(
    r'^APOSENTADO EM (?P<em>\d{4}-\d{2}-\d{2}) — item (?P<item>\d+) '
    r'da loja (?P<loja>\d+) — .*CAUSA \((?P<causa>[a-z][a-z-]*)\): .+ '
    r'\|\| ULTIMA MEDICAO: .+$', re.S)


# O FORMATO FECHADO DA LINHA DE VOLTA DA QUARENTENA (10/12/2026), E ELE MORA AQUI
# PELO MESMO MOTIVO QUE O DE CIMA: este arquivo e o dono do banco.
#
# POR QUE A VOLTA DEIXA RASTRO EM VEZ DE APAGAR A LINHA. A 25.4-b.3 separa duas
# coisas com vidas diferentes dentro do mesmo campo: a CAUSA, que nao muda
# nunca, e a ULTIMA MEDICAO, que se reescreve a cada passada. Anuncio que volta
# da quarentena sai da LISTA DE BLOQUEIO — tem de sair, senao a coleta seguinte
# o recusa com uma causa que hoje e falsa (*"motivo velho manda nao tentar"*) —,
# e a causa pela qual ele ficou fora NAO pode ir embora com ela. Entao a linha
# de bloqueio morre e nasce uma linha de HISTORIA, com a causa antiga inteira
# dentro e a medicao de hoje do lado.
#
# E ELA NAO E LISTA DE BLOQUEIO: `ids_em_quarentena` nao a le, de proposito.
# Anuncio que volta, morre e e aposentado de novo fica nas DUAS listas — a de
# bloqueio, que decide, e a de historia, que nao decide nada. Isso e desejado:
# a segunda aposentadoria pela MESMA causa e o sinal da 19.4(b) (*"defeito que
# volta nao e defeito, e sintoma de causa que ela nao enxerga"*), e quem a ve e
# quem le o laudo da coleta.
PADRAO_VOLTOU = re.compile(
    r'^VOLTOU EM (?P<em>\d{4}-\d{2}-\d{2}) — item (?P<item>\d+) '
    r'da loja (?P<loja>\d+) — .*APOSENTADO EM (?P<aposentado_em>\d{4}-\d{2}-\d{2}) '
    r'PELA CAUSA \((?P<causa>[a-z][a-z-]*)\): .+ \|\| ULTIMA MEDICAO: .+$', re.S)


def voltaram_de(bloco):
    """As linhas de HISTORIA de quem voltou da quarentena neste bloco."""
    return list(bloco.get('anuncios_que_voltaram') or [])


def ids_que_voltaram(bloco):
    """{item_id: a linha} de quem voltou — HISTORIA, nunca lista de bloqueio."""
    achados = {}
    for linha in voltaram_de(bloco):
        m = PADRAO_VOLTOU.match((linha or '').strip())
        if m:
            achados[int(m.group('item'))] = linha
    return achados


def aposentados_de(bloco):
    return list(bloco.get('anuncios_aposentados') or [])


def causas_em_quarentena(bloco):
    """{rotulo_da_causa: quantos} lido da prosa da quarentena deste bloco.

    E daqui que sai a contagem que a tela usa para dizer a causa EM PALAVRAS
    (25.11). Ela mora no dono do arquivo e e USADA por quem precisa, nunca
    copiada (20.7).
    """
    contagem = {}
    for linha in aposentados_de(bloco):
        m = PADRAO_APOSENTADO.match((linha or '').strip())
        if m:
            causa = m.group('causa')
            contagem[causa] = contagem.get(causa, 0) + 1
    return contagem


def ids_em_quarentena(bloco):
    """Os `item_id` aposentados deste bloco, lidos da prosa da quarentena."""
    ids = set()
    for linha in aposentados_de(bloco):
        m = PADRAO_APOSENTADO.match((linha or '').strip())
        if m:
            ids.add(int(m.group('item')))
    return ids


def recontar_resumo(bloco):
    """Reconta o `resumo` sobre os anuncios que SOBRARAM no bloco.

    `ofertas_lidas` e `ofertas_recusadas` NAO entram: sao fato da coleta do dia
    em que ela aconteceu. O que esta funcao reconta e o que serve HOJE — e e por
    isso que ela e uma funcao, chamada pelo `--gravar` daqui e pela ferramenta
    que aposenta anuncio: duas contas do mesmo numero comecam iguais e so uma
    sobe (20.7).
    """
    r = bloco['resumo']
    # A MARCA DA REPETICAO E REFEITA AQUI, ANTES DE QUALQUER CONTA, e nao na
    # ferramenta que a aplica: e esta funcao que todo caminho de escrita chama
    # (o `--gravar` daqui, a ferramenta que aposenta anuncio e a que reaplica a
    # regua), e marca derivada que depende de alguem se lembrar de a refazer nao
    # se refaz. A ordem importa: a repeticao se mede sobre quem SERVE e as
    # contas se fazem sobre quem ENTRA.
    repetidos = marcar_repeticao_da_loja(bloco)
    servem = [x for x in bloco['anuncios'] if entra_na_pagina(x)]
    com_link = [x for x in servem if x.get('url_afiliado')]
    num, motivo = numero_proprio(r.get('numero_proprio_pedido'), bloco['anuncios'])
    r['ofertas_que_servem'] = len(servem)
    r['ofertas_com_link_de_afiliado'] = len(com_link)
    r['ofertas_aposentadas'] = len(aposentados_de(bloco))
    # QUANTAS FICARAM DE FORA POR REPETICAO DA PROPRIA LOJA. Vai para a tela
    # porque sem ela a conta do leitor (lidas menos recusadas menos aposentadas)
    # NAO FECHA com o tamanho da tabela — a mesma razao pela qual
    # `ofertas_aposentadas` existe, e conta que nao fecha na tela e pior que
    # conta ausente.
    r['ofertas_repetidas_pela_loja'] = len(repetidos)
    r['numero_proprio'] = num
    r['motivo_sem_numero_proprio'] = motivo
    r['contagem_de_rotulo_de_potencia'] = contagem_de_rotulo(bloco['anuncios'])
    r['abre_o_portao_da_30_2'] = len(com_link) >= PISO_DA_30_2 and num is not None
    return r


# O QUE ATRAVESSA A COLETA E O QUE NAO ATRAVESSA, declarado em UM lugar porque
# `montar()` monta o bloco DO ZERO e tudo o que nao estiver nesta lista MORRE na
# recoleta, em silencio. Medido em 17/11/2026 as 19h3xZ, e o custo foi exatamente
# este: a recoleta das 16h25Z daquele dia apagou o `piso_da_busca` das duas
# consultas que viram pagina — 21 cartoes de ficha de anuncio servindo, no ar, sem
# a saida da 25.2 para o dia em que a ficha morrer. O `piso_da_busca` nao e fato da
# coleta do dia: ele e medido por `coletar-piso-da-vitrine.py`, que e OUTRA
# ferramenta e nao roda nesta, e por isso quem o apaga nao tem como o repor.
#
# A REGRA DE QUEM ACRESCENTAR CAMPO AQUI DEPOIS: campo escrito por ferramenta de
# FORA desta entra nesta lista no mesmo commit em que nasce. Campo que esta coleta
# escreve nao entra — recoleta tem de o refazer, e carregar o velho seria publicar
# a leitura de anteontem com a data de hoje, que e o defeito que a recoleta das
# 16h25Z existiu para consertar.
CAMPOS_QUE_ATRAVESSAM_A_COLETA = (
    # quem escreve: a ferramenta que aposenta anuncio (a quarentena da 25.11)
    'anuncios_aposentados',
    # quem escreve: coletar-piso-da-vitrine.py (o piso da 25.2, com rede)
    'piso_da_busca',
    # quem escreve: aplicar-volta-da-quarentena.py (a volta da 25.11, 10/12/2026)
    # Ela ENTRA AQUI no mesmo commit em que nasce, pela regra do paragrafo acima.
    # Sem isto a historia da volta morreria na primeira recoleta, em silencio —
    # e a proxima passada releria do zero se aquele anuncio ja esteve fora e por
    # que, que e a metade que a 25.11 chama de "o conserto se desfaz calado".
    'anuncios_que_voltaram',
)


# O TESTE DE VIDA DA 25.4 ATRAVESSA A COLETA, POR ANUNCIO — e isto e per-ANUNCIO,
# nao per-bloco, por isso ele nao cabe na lista de cima (10/12/2026).
#
# O QUE FOI MEDIDO, e a propria ronda de 09/12/2026 pre-registrou a pergunta: ela
# fechou a passada dizendo que o que a ronda seguinte tem de reconferir e *"se os
# 17 `vida_lida_em` de hoje continuam no banco depois de a Fundacao regerar a
# vitrine"*. A resposta era NAO: `montar()` monta o bloco do zero a partir da
# API, e tudo o que nao atravessa MORRE na recoleta, em silencio. Contados em
# 10/12/2026 antes da recoleta da `patinete-eletrico`: 19 anuncios com veredito
# de vida gravado nos tres blocos, nenhum deles reposto por rede nenhuma — o
# teste de vida nao e tarefa desta nuvem (25.4), quem o mede e a ronda no
# navegador do Raphael, e uma recoleta apagaria a fila inteira que
# `aplicar-vida-de-anuncio.py --pendentes` ordena.
#
# POR QUE ELE PODE ATRAVESSAR SEM MENTIR, que e a trava da lista de cima: estes
# campos carregam a PROPRIA data (`vida_lida_em`) e o proprio instrumento
# (`vida_lida_por`). Carregar o valor velho nao publica a leitura de anteontem
# com a data de hoje — publica a leitura de anteontem COM A DATA DE ANTEONTEM,
# que e o oposto. O preco nao atravessa justamente porque o `coletado_em` dele
# seria reescrito pela coleta.
CAMPOS_DE_VIDA_QUE_ATRAVESSAM = ('vida_lida_em', 'vida_veredito', 'vida_lida_por')


def vida_atravessa(novo_bloco, bloco_antigo):
    """Copia o veredito de vida do anuncio ANTIGO para o anuncio NOVO, por item_id.

    Devolve quantos anuncios receberam veredito de volta. Imprime a conta (secao
    8): o que uma coleta apaga em silencio e o que a passada seguinte redescobre
    do zero — e aqui o "do zero" custa uma ida ao navegador de uma pessoa.
    """
    antigos = {int(a.get('item_id') or 0): a
               for a in (bloco_antigo or {}).get('anuncios') or []}
    quantos = 0
    for a in novo_bloco['anuncios']:
        velho = antigos.get(int(a.get('item_id') or 0))
        if not velho or not velho.get('vida_lida_em'):
            continue
        for campo in CAMPOS_DE_VIDA_QUE_ATRAVESSAM:
            if velho.get(campo) is not None:
                a[campo] = velho[campo]
        quantos += 1
    if quantos:
        print('  VIDA QUE ATRAVESSOU: %d anuncio(s) voltaram com o veredito do teste de '
              'vida que a ronda mediu (25.4), com a data e o instrumento dela.' % quantos)
    return quantos


def atravessar_a_coleta(novo_bloco, bloco_antigo):
    """Carrega do bloco antigo o que a recoleta nao sabe refazer, e aplica a
    quarentena: RECUSA o anuncio que ela nomeia.

    Devolve quantos anuncios foram recusados. Imprime cada recusa (secao 8): o
    que uma coleta deixa de fora em silencio e o que a passada seguinte
    redescobre do zero.

    ESTA FUNCAO NAO TEM MAIS SAIDA ANTECIPADA, e o motivo esta medido: ela
    retornava `0` antes de qualquer coisa quando o bloco antigo nao tinha
    quarentena — e com isso `recontar_resumo` nao rodava, entao a
    `veiculos/bicicleta-eletrica` saiu da recoleta de 17/11 sem
    `ofertas_aposentadas` e sem `ofertas_repetidas_pela_loja` no resumo. Bloco sem
    quarentena nao e bloco sem contas derivadas.
    """
    bloco_antigo = bloco_antigo or {}
    for campo in CAMPOS_QUE_ATRAVESSAM_A_COLETA:
        if bloco_antigo.get(campo) and not novo_bloco.get(campo):
            novo_bloco[campo] = bloco_antigo[campo]

    vida_atravessa(novo_bloco, bloco_antigo)

    quarentena = ids_em_quarentena(novo_bloco)
    fora = [a for a in novo_bloco['anuncios'] if int(a.get('item_id') or 0) in quarentena]
    for a in fora:
        print('  QUARENTENA: a loja devolveu de novo o item %s (%s) e ele esta APOSENTADO; '
              'nao entra.' % (a.get('item_id'), (a.get('titulo') or '')[:60]))
    # E A IDENTIDADE DE QUEM A CHAVE DEVOLVEU FICA GRAVADA, porque antes de
    # 10/12/2026 ela morria neste `print` (10/12/2026, 19h5xZ).
    #
    # O QUE FOI MEDIDO, e nao e dedução: a recoleta da `patinete-eletrico` desta
    # mesma manhã (10h16Z, com `--gravar`) imprimiu a linha `QUARENTENA` acima
    # para o item 23898889810 — aposentado em 13/11 pela causa
    # `produto-nao-existe`, 27 dias sem ninguém reler — e o bloco gravado NÃO
    # guardou nada disso. O único rastro era o NÚMERO
    # (`ofertas_aposentadas_nesta_coleta`), que diz QUANTOS e nunca QUEM. Logo a
    # fila da quarentena que a execução anterior abriu (`aplicar-vida-de-anuncio.py
    # --pendentes`) não tinha como dizer à ronda qual das fichas a loja ainda
    # devolve — e é essa a única das três que vale o clique do navegador do
    # Raphael, porque anúncio fora do catálogo não rende link nem se estiver vivo
    # (25.8: o link sai da Open API, nunca da mão).
    #
    # É A MESMA FAMÍLIA DO CONSERTO DE 10/12 ÀS 16h2xZ: lá a lista existia e
    # faltava PORTA; aqui a medição acontece e falta RASTRO. `20.7` em uma linha
    # — campo que ninguém lê é rastro e não mecanismo —, com o sinal invertido:
    # medição que ninguém grava não é nem rastro.
    #
    # POR QUE ELE É ESCRITO PARA TODAS AS FICHAS DA QUARENTENA, e não só para as
    # devolvidas: AUSÊNCIA TEM DE SIGNIFICAR UMA COISA SÓ. Se o campo só
    # nascesse para quem a chave devolve, a ficha sem campo seria ao mesmo tempo
    # "a chave não a devolveu" e "esta coleta é velha e não mediu isso" — duas
    # leituras opostas no mesmo silêncio, que é o defeito que a `20.8` nomeia.
    # Com o campo escrito para as três, `devolvido: false` é medição e campo
    # ausente é NÃO SABIDO.
    #
    # E O VEREDITO DE VIDA NÃO MORA AQUI, de propósito (25.4): `devolvido` diz
    # que o catálogo DESTA CHAVE trouxe o anúncio, e isso não afirma estoque. A
    # causa `produto-nao-existe` ele desmente — produto que a loja anuncia
    # existe —; a causa `esgotado` ele não alcança, porque esta rota não traz
    # estoque. Quem dá veredito é a ficha, no navegador do Raphael.
    devolvidos = {int(a.get('item_id') or 0): a for a in fora}
    if quarentena:
        no_catalogo = {}
        for item_id in sorted(quarentena):
            a = devolvidos.get(item_id)
            no_catalogo[str(item_id)] = {
                'devolvido': a is not None,
                'medido_em': HOJE,
                'chave': novo_bloco.get('chave_escolhida'),
                'degrau': novo_bloco.get('degrau_escolhido'),
                'titulo_no_catalogo': (a or {}).get('titulo'),
                'preco_no_catalogo': (a or {}).get('preco'),
                'o_que_isto_afirma': (
                    'A chave devolveu este anuncio nesta coleta: ele existe e esta no '
                    'catalogo de afiliado. NAO afirma estoque — quem da veredito de vida '
                    'e a ficha, pela 25.4.'
                    if a is not None else
                    'A chave NAO devolveu este anuncio nesta coleta. Isso e sobre o '
                    'catalogo DESTA CHAVE, nao sobre a vida do anuncio: a rota por item '
                    'id pode ache-lo fora da janela da chave.'),
            }
        novo_bloco['quarentena_no_catalogo'] = no_catalogo
    if fora:
        novo_bloco['anuncios'] = [a for a in novo_bloco['anuncios']
                                  if int(a.get('item_id') or 0) not in quarentena]
    # QUANTOS APOSENTADOS ESTAVAM DENTRO DO `ofertas_lidas` DESTA COLETA. E o
    # numero que faz a soma da pagina fechar, e ele NAO e `ofertas_aposentadas`:
    # aposentado de coleta velha que a loja NAO devolveu hoje nunca foi lido hoje.
    # Ver a afirmacao 3 de `aplicar-aposentadoria-de-anuncio.py`.
    novo_bloco['resumo']['ofertas_aposentadas_nesta_coleta'] = len(fora)

    # QUEM JA VOLTOU DA QUARENTENA E A LOJA DEVOLVEU DE NOVO: uma linha por
    # anuncio, com a causa antiga pelo nome. E o unico leitor da lista de
    # historia, e ele existe para a segunda aposentadoria pela MESMA causa nao
    # passar como rotina (19.4(b)). Campo que ninguem le e rastro, nao
    # mecanismo (20.7).
    historia = ids_que_voltaram(novo_bloco)
    if historia:
        vivos = {int(a.get('item_id') or 0) for a in novo_bloco['anuncios']}
        quarentena_agora = ids_em_quarentena(novo_bloco)
        for item_id, linha in sorted(historia.items()):
            m = PADRAO_VOLTOU.match(linha.strip())
            if item_id in vivos:
                print('  VOLTOU UMA VEZ: o item %d esta vivo nesta coleta e ja foi '
                      'aposentado em %s pela causa %r, com a volta medida em %s.'
                      % (item_id, m.group('aposentado_em'), m.group('causa'), m.group('em')))
            elif item_id not in quarentena_agora:
                # A SAIDA SILENCIOSA QUE ESTA LINHA EXISTE PARA IMPEDIR: o
                # anuncio voltou da quarentena por teste de vida medido, e a
                # CHAVE desta pagina deixou de o devolver. Ele sai da vitrine
                # sem nenhuma causa escrita em lugar nenhum — e quem ler o banco
                # amanha vai supor que ele morreu. Ele nao morreu: ele esta fora
                # do catalogo DESTA CHAVE, e isso se mede com `por_item()`.
                print('  FORA DO CATALOGO DA CHAVE: o item %d voltou da quarentena em %s '
                      '(causa antiga %r, de %s) e esta chave NAO o devolveu nesta coleta. '
                      'Ele sai da pagina, e a saida e do catalogo da chave — nao da vida do '
                      'anuncio. Quem quiser o veredito de vida roda: python3 '
                      '../../ferramentas/shopee-api.py item %d --shop-id %s'
                      % (item_id, m.group('em'), m.group('causa'),
                         m.group('aposentado_em'), item_id, m.group('loja')))

    # O QUE A RECOLETA APAGOU SEM PODER CARREGAR — e esta e a metade que faltava
    # ao `vida_atravessa` acima (18/12/2026, item 1 ALTA do despacho da ronda de
    # 18/12).
    #
    # O DEFEITO MEDIDO, nos commits e nao suposto: a recoleta de 17/12 (`658b0d6`)
    # fechou com **36** vereditos de teste de vida onde a de 11/12 (`255e683`)
    # tinha **39**. Tres sumiram e nenhum entrou. E a causa NAO e a que o
    # despacho supos — `vida_atravessa` preserva por `item_id` desde 10/12 e
    # preservou: os tres `22994639601`, `40580407306` e `58259744161` nao estavam
    # no bloco novo PARA receber nada. A chave deixou de os devolver (15 saidas e
    # 15 entradas na `patinete-eletrico`, 6 e 6 na `bicicleta-eletrica`), e com o
    # anuncio foi embora o veredito que a janela mais cara desta ilha pagou — a
    # ronda, no navegador do Raphael, pela 25.4.
    #
    # POR QUE ISTO NAO SE CONSERTA CARREGANDO O VEREDITO: anuncio que a chave nao
    # devolve nao e servido por pagina nenhuma, entao guardar o veredito dele na
    # vitrine seria publicar vida de quem saiu do catalogo. O que se conserta e o
    # SILENCIO: a perda nao aparecia em numero nenhum. `--pendentes` conta a FILA
    # (`FALTAM 50 de 86`), e fila que cresce porque o banco cresceu e fila que
    # cresce porque um veredito foi apagado sao a mesma linha — a 20.8 em uma
    # frase, por omissao.
    #
    # ENTAO O CAMPO DIZ TRES COISAS, e cada uma tem leitor: `em` (de que recoleta
    # esta conta e), `quantos` (o numero que `--pendentes` imprime) e a LISTA com
    # `item_id`, veredito, data e titulo — porque numero diz quantos e nunca
    # quem, e e a mesma licao do `ofertas_aposentadas_nesta_coleta` de 10/12.
    #
    # E ELE SO NASCE QUANDO HOUVE BLOCO ANTIGO COM ANUNCIO: sem isso nao houve o
    # que perder, e `quantos: 0` afirmaria "medido e nada se perdeu" onde nao
    # houve medicao. Ausencia do campo e NAO SABIDO; `quantos: 0` e medicao.
    # Mesma regra do `quarentena_no_catalogo` oito linhas acima.
    perdidos = vereditos_que_sumiram(bloco_antigo, novo_bloco)
    if (bloco_antigo or {}).get('anuncios'):
        novo_bloco['vereditos_perdidos_na_recoleta'] = {
            'em': HOJE,
            'quantos': len(perdidos),
            'anuncios': perdidos,
            'o_que_isto_afirma': (
                'Anuncios que tinham veredito de teste de vida (25.4) no bloco ANTERIOR e '
                'que esta recoleta nao devolveu: a chave deixou de os trazer, entao nao '
                'havia registro novo para o veredito atravessar. O veredito NAO foi '
                'carregado de proposito — anuncio fora do catalogo da chave nao e servido '
                'por pagina nenhuma. Isto conta a leitura PAGA que se perdeu, para a fila '
                'de `aplicar-vida-de-anuncio.py --pendentes` nao crescer em silencio.'),
        }
    for a in perdidos:
        print('  VEREDITO PERDIDO NA RECOLETA: o item %s tinha %r lido em %s e esta chave NAO '
              'o devolveu nesta coleta — a leitura sai do banco com ele. (%s)'
              % (a.get('item_id'), a.get('vida_veredito'), a.get('vida_lida_em'),
                 (a.get('titulo') or '')[:60]))
    if perdidos:
        print('  TOTAL DE VEREDITOS PERDIDOS NESTA RECOLETA: %d. Eles voltam para a fila do '
              'teste de vida se a chave devolver o anuncio de novo, e a leitura tera de ser '
              'refeita no navegador (25.4).' % len(perdidos))

    recontar_resumo(novo_bloco)
    return len(fora)


def vereditos_que_sumiram(bloco_antigo, novo_bloco):
    """Quem tinha veredito de vida no bloco ANTIGO e nao esta no bloco NOVO.

    Roda DEPOIS da quarentena, de proposito: anuncio que a loja devolveu e a
    quarentena recusou tambem perde o veredito, e pela mesma consequencia — ele
    sai dos `anuncios` e nenhuma pagina o serve. As duas portas de saida contam
    na mesma conta, porque o que a conta mede e leitura paga que o banco perdeu,
    nao o motivo pelo qual ela se perdeu. O motivo de cada uma esta nas outras
    linhas que esta funcao nao duplica (`QUARENTENA` acima diz quem ela recusou).
    """
    agora = {int(a.get('item_id') or 0) for a in novo_bloco.get('anuncios') or []}
    perdidos = []
    for a in (bloco_antigo or {}).get('anuncios') or []:
        if not a.get('vida_lida_em'):
            continue
        if int(a.get('item_id') or 0) in agora:
            continue
        perdidos.append({
            'item_id': a.get('item_id'),
            'shop_id': a.get('shop_id'),
            'titulo': a.get('titulo'),
            'vida_lida_em': a.get('vida_lida_em'),
            'vida_veredito': a.get('vida_veredito'),
            'vida_lida_por': a.get('vida_lida_por'),
            'saiu_na_recoleta_de': HOJE,
        })
    perdidos.sort(key=lambda x: int(x.get('item_id') or 0))
    return perdidos


# ---------------------------------------------------------------------------
# QUAL GRANDEZA DA FICHA E O PRECO PUBLICAVEL — a declaracao que faltava, e ela
# e o item 2 do despacho da ronda de 09/12/2026 (ESCRITA EM 09/12/2026).
# ---------------------------------------------------------------------------
# A MEDICAO QUE PAGOU ESTA CONSTANTE. Das 17 fichas que a ronda de 09/12 abriu no
# Chrome do Raphael, **11 casam no centavo com o banco, 1 diverge de verdade
# (-0,84%) e 5 diferem por EXATAMENTE R$ 0,01 — nos DOIS sentidos**, em quatro
# lojas diferentes: `58217716573`, `58267720195` e `58267857893` com o banco um
# centavo ACIMA (2.299,89 contra 2.299,88) e `58220407859` e `58272235351` com o
# banco um centavo ABAIXO (2.259,88 contra 2.259,89). **O sentido alterna, entao
# nao e arredondamento para um lado: e que os dois lados leem grandezas
# diferentes**, e a diferenca some no arredondamento em 11 casos e aparece em 5.
#
# E A HIPOTESE MAIS NATURAL FOI MEDIDA E ESTA DESCARTADA, dita para ninguem
# gastar passada nela: se o bruto da API tivesse tres casas terminadas em 5
# (`2299.885`, `2259.885`), o `round()` do Python e o arredondamento HALF_UP da
# ficha dariam os dois **2.299,89 e 2.259,89** — ou seja, explicariam o par ACIMA
# e **desmentiriam** o par ABAIXO, que e justamente o que o banco tem. Nao e
# arredondamento do meio. **E esta nuvem nao pode fechar a causa:** a rota
# `productOfferV2` por `itemId` desta conta responde `wrong type`, o `curl` na
# ficha traz 160 KB sem um `R$` e o Chromium daqui serve corpo vazio
# (`conferir-divergencia-de-preco.py` mede os tres canais). **Causa em aberto,
# dita; escolha de grandeza, fechada aqui** — que e o que a tela precisa para
# parar de servir dois numeros para a mesma coisa.
#
# A ESCOLHA, E ELA E A UNICA QUE O LEITOR PODE CONFERIR SOZINHO: o preco
# publicavel e o que a FICHA imprime, sem cupom, em outros metodos de pagamento.
# Nao o do Pix, que e condicional; nao o `priceMax`, que e outra variante; nao a
# media. A API e o ESPELHO mecanico dessa grandeza e nao a grandeza: onde as duas
# discordarem, **manda a ficha**, porque e o numero que a loja cobra de quem
# clica no nosso link — e aplica-lo e trabalho da Fundacao pela 25.11, por
# `aplicar-preco-remedido.py`, nunca uma edicao a mao aqui.
#
# QUEM COBRA ISTO: `ferramentas/teste-preco-na-ficha.py`, sem rede, contra
# `dados/preco-na-ficha-<data>.json` — e ele REPROVA qualquer diferenca maior que
# ZERO, porque um centavo que ninguem sabe explicar e a mesma familia que esta
# ilha mais paga: duas fontes para a mesma grandeza e nenhuma regua dizendo qual
# manda. Constante sem portao e comentario que declara um mecanismo, e a 20.7 ja
# mediu que isso "parece conferido e nao mede nada".
GRANDEZA_DO_PRECO_PUBLICAVEL = 'ficha-sem-cupom-outros-metodos-de-pagamento'

PROCEDENCIA_DO_PRECO_PUBLICAVEL = (
    'O preco publicavel desta ilha e o valor que a FICHA DA LOJA imprime sem cupom, em '
    'outros metodos de pagamento (nunca o do Pix, nunca o `priceMax`, nunca a media). O '
    'campo `priceMin` do `productOfferV2` da Open API de afiliado da Shopee e o espelho '
    'mecanico dessa grandeza, e e por ele que o banco colhe; onde o espelho e a ficha '
    'discordarem, manda a FICHA, e quem aplica a diferenca e a Fundacao pela 25.11. '
    'Declarado em 09/12/2026 ao fechar o item 2 do despacho da ronda do mesmo dia, que '
    'mediu 5 divergencias de um centavo em 17 fichas, nos dois sentidos, em quatro lojas.'
)

# O ESPELHO DA GRANDEZA NA API, nomeado para o portao poder dizer POR QUAL campo o
# banco colheu em vez de supor. O caminho inteiro e
# `productOfferV2.nodes[].priceMin` -> `preco_min` (em `ferramentas/shopee-api.py`,
# na raiz) -> `preco` (aqui).
CAMPO_DA_API_QUE_ESPELHA_O_PRECO = 'priceMin'


def preco_numero(bruto):
    try:
        return round(float(str(bruto).replace(',', '.')), 2)
    except (TypeError, ValueError):
        return None


def julgar_oferta(oferta, familia, chave, degrau):
    titulo = oferta.get('titulo') or ''
    # A TRADUCAO DE `familia` PARA ARGUMENTOS MORA NA REGUA, numa funcao so, e
    # nao aqui — ela estava escrita duas vezes neste arquivo (aqui e no
    # `conferir()`), e a trava nova de 16/11 entraria em uma delas e deixaria o
    # portao conferindo com a regua velha, ou seja aprovando (20.7).
    serve, por, faltou, atendidas = rel.julgar_declaracao(titulo, familia)
    degrau_de_compra, degrau_de_compra_como_foi_medido = esc.degrau_de_compra(
        {'loja': oferta.get('loja'), 'tipo_de_loja': oferta.get('tipo_de_loja')},
        marcas())

    return {
        'item_id': oferta.get('item_id'),
        'shop_id': oferta.get('shop_id'),
        'titulo': titulo,
        'preco': preco_numero(oferta.get('preco_min')),
        'moeda': 'BRL',
        'loja': oferta.get('loja'),
        'nota': oferta.get('nota'),
        'vendas': oferta.get('vendas'),
        'tipo_de_loja': oferta.get('tipo_de_loja'),
        'url_bruto_da_imagem': oferta.get('imagem_url'),
        'imagem': None,
        'motivo_sem_imagem': 'foto nao medida nesta passada',
        'url_produto': oferta.get('url_produto'),
        'url_afiliado': None,
        'motivo_sem_link': 'encurtamento nao tentado nesta passada',
        'sub_id_1': SUB_ID_1,
        'sub_id_2': None,
        'fonte': 'anuncio-shopee',
        'coletado_em': HOJE,
        'chave_que_achou': chave,
        # AS DUAS ESCADAS, COM UM NOME CADA — item 2 do despacho da ronda de
        # 25/12/2026. `degrau_da_escada` e o degrau da escada de PALAVRA-CHAVE da
        # 25.6: qual chave de busca achou este anuncio. Ele sempre foi isso, e
        # continua. O que faltava era o OUTRO degrau, o da escada de
        # DURABILIDADE da 25.1, que o `esquema-banco.json` desta ilha descrevia
        # no campo errado: medido em 25/12, os 179 registros diziam `1` e 59 dos
        # 90 que servem eram loja de revendedor. Agora sao dois campos, e o da
        # 25.1 vem com a frase de COMO foi medido ao lado, que e a exigencia da
        # 25.10 e o que faltava em 179 de 179.
        'degrau_da_escada': degrau,
        'degrau_de_compra': degrau_de_compra,
        'degrau_de_compra_como_foi_medido': degrau_de_compra_como_foi_medido,
        'serve': serve,
        'recusado_por': por,
        'exigencia_que_faltou': faltou,
        'exigencias_atendidas': atendidas,
        'rotulo_de_potencia': rel.rotulo_de_potencia(titulo),
    }


def quantos_entram_no_degrau(julgadas, quarentena):
    """Quantos anuncios deste degrau ENTRAM NA PAGINA — a regua que decide.

    E a MESMA pergunta que `recontar_resumo` faz no fim, e ela mora aqui para a
    escada nao decidir por uma regua mais frouxa do que a que publica. As tres
    exclusoes, na ordem em que a pagina as aplica:

      1. `serve`      — a regua de relevancia (`julgar_oferta`);
      2. quarentena    — o aposentado da 25.11, que a loja ressuscita na busca;
      3. `repetido_por` — a dedupe da 25.9, a mesma loja com o mesmo nome.

    POR QUE ESTA FUNCAO EXISTE, e o custo esta medido em 18/11/2026: a escada
    contava `a['serve']` e so isso. No dia em que a `moto eletrica` perdeu uma
    ficha, o degrau 1 contou TRES (um deles o item 23598774355, APOSENTADO em
    16/11), declarou `alcancou_o_piso` e a escada PAROU — e `atravessar_a_coleta`,
    que roda depois, derrubou o mesmo bloco para DOIS. A pagina de 823 mil
    buscas/mes degradou com o degrau 2 (`moto eletrica`, a consulta crua)
    NUNCA CONSULTADO. E a 20.7 em traje de escada: duas contas do mesmo numero
    comecando diferentes, e a que decide era a mais frouxa.

    A repeticao da loja se mede sobre um BLOCO, entao o degrau vira um bloco de
    mentira aqui — de proposito: medir a repeticao com outra conta seria abrir
    uma terceira regua, que e o defeito que esta funcao fecha.
    """
    vivas = [a for a in julgadas if int(a.get('item_id') or 0) not in quarentena]
    marcar_repeticao_da_loja({'anuncios': vivas})
    return sum(1 for a in vivas if entra_na_pagina(a))


def ler_a_janela(api, chave):
    """As ofertas da chave em ATE `JANELA_DE_PAGINAS` paginas, sem repetida.

    Devolve (ofertas, paginas_lidas, paginas_que_falharam). Tres cuidados, e os
    tres sao medidos e nao supostos:

      1. **A MESMA OFERTA APARECE EM DUAS PAGINAS.** A ordenacao da loja muda
         entre chamadas, entao `item_id` repetido entre paginas e esperado — e
         contar duas vezes inflaria `ofertas_lidas` e a faixa. A primeira
         aparicao fica; as seguintes nao entram. A dedupe POR LOJA da 25.9
         continua sendo outra, e roda depois, em `marcar_repeticao_da_loja`.
      2. **PAGINA QUE FALHA NAO MATA A COLETA, E NAO FICA CALADA** (20.8). O
         `error [10000]: System Error` da Shopee foi medido em 2 de 10 chamadas
         identicas em 23/11/2026, e `shopee-api.py` ja repete quatro vezes. Com
         tres paginas por degrau as chamadas triplicam, e uma recusa teimosa
         derrubaria a coleta inteira no meio. Aqui ela vira numero: a pagina
         entra em `paginas_que_falharam`, a leitura segue com o que tem, e o
         campo sobe para `escada_medida`, que e onde a ronda le procedencia.
         O que NAO se perdoa e a pagina 1: sem ela a chave nao foi lida, e a
         leitura devolve vazio dizendo que devolveu vazio.
      3. **PAGINA VAZIA ENCERRA A JANELA.** Chave com catalogo curto devolve
         lista vazia na pagina 2, e insistir na 3 e uma chamada paga para nada.
    """
    vistos = set()
    ofertas, paginas_lidas, falharam = [], 0, []
    for pagina in range(1, JANELA_DE_PAGINAS + 1):
        try:
            lote = api.buscar(chave, quantos=QUANTOS, pagina=pagina)
        except ERRO_DE_PROGRAMACAO:
            # ERRO DE CODIGO NAO E RECUSA DA LOJA, E ENGOLI-LO FOI MEDIDO NA
            # PASSADA QUE ESCREVEU ESTA FUNCAO (07/12/2026): o `except
            # Exception` desta linha transformou um `TypeError` de assinatura
            # — a API de mentira do `teste-escada-que-desce.py` nao aceitava
            # `pagina` — em "a pagina falhou, a leitura segue", e a escada
            # desceu os dois degraus lendo ZERO oferta, com uma frase de
            # procedencia tranquilizadora em cada uma. O portao caiu depois,
            # tres afirmacoes adiante, com `KeyError: degrau_escolhido`, que
            # nao nomeia nada do que aconteceu. Tolerancia a falha de rede que
            # tambem cobre defeito de codigo e a 20.8 ao contrario: o
            # instrumento responde, e a resposta esconde a pergunta errada.
            raise
        except Exception as e:                             # noqa: BLE001
            falharam.append({'pagina': pagina, 'erro': type(e).__name__,
                             'mensagem': str(e)[:200]})
            print('  janela: pagina %d de %r falhou (%s) — a leitura segue com '
                  'as que vieram' % (pagina, chave, type(e).__name__),
                  file=sys.stderr)
            continue
        paginas_lidas += 1
        novas = 0
        for o in lote:
            chaveia = (o.get('item_id'), o.get('shop_id'))
            if chaveia in vistos:
                continue
            vistos.add(chaveia)
            ofertas.append(o)
            novas += 1
        if not lote:
            break
        if pagina < JANELA_DE_PAGINAS:
            time.sleep(PAUSA)
    return ofertas, paginas_lidas, falharam


def colher_consulta(c, api, com_link, bloco_antigo=None):
    """Sobe a escada de chaves e para no primeiro degrau que alcanca o piso.

    `bloco_antigo` entra porque a QUARENTENA mora na prosa do bloco anterior, e
    sem ela a escada julga o piso contando anuncio que a pagina nao publica.
    """
    escada_medida = []
    escolhido = None
    # AS JULGADAS DE CADA DEGRAU FICAM GUARDADAS porque, sem nenhum degrau
    # alcancar o piso, a escada volta ao MELHOR degrau medido em vez de devolver
    # vazio (ver o fim desta funcao). Recolher aquele degrau de novo seria uma
    # segunda chamada de rede para uma resposta que ja esta na mao.
    julgadas_por_degrau = {}
    quarentena = ids_em_quarentena(bloco_antigo or {})

    for passo in c['escada_de_chaves']:
        chave, degrau = passo['chave'], passo['degrau']
        ofertas, paginas_lidas, paginas_que_falharam = ler_a_janela(api, chave)
        julgadas = [julgar_oferta(o, c['familia'], chave, degrau) for o in ofertas]
        servem = sum(1 for a in julgadas if a['serve'])
        entram = quantos_entram_no_degrau(julgadas, quarentena)
        julgadas_por_degrau[degrau] = julgadas
        escada_medida.append({
            'degrau': degrau,
            'chave': chave,
            # A JANELA E PROCEDENCIA, nao detalhe de implementacao: sem ela
            # `ofertas_lidas: 20` e `ofertas_lidas: 60` sao o mesmo campo
            # contando mundos diferentes, e a ronda que compara duas coletas
            # leria crescimento de catalogo onde houve mudanca de instrumento.
            'paginas_lidas': paginas_lidas,
            'paginas_da_janela': JANELA_DE_PAGINAS,
            'paginas_que_falharam': paginas_que_falharam,
            'ofertas_lidas': len(ofertas),
            'ofertas_que_servem': servem,
            # O NUMERO QUE DECIDE, e ele e separado do de cima de proposito: os
            # dois juntos sao a procedencia da descida. Quando eles divergem, a
            # diferenca E a quarentena mais a dedupe, e ela fica legivel.
            'ofertas_que_entram': entram,
            'alcancou_o_piso': entram >= PISO_DA_30_2,
            'medido_em': HOJE,
        })
        if entram >= PISO_DA_30_2 and escolhido is None:
            escolhido = (chave, degrau, julgadas)
            break
        time.sleep(PAUSA)

    if escolhido is None:
        # NENHUM DEGRAU ALCANCOU O PISO. Antes de 18/11/2026 este caminho
        # devolvia lista VAZIA, e naquele dia ele foi exercido pela primeira vez
        # nesta ilha — a moto, com o degrau 1 em 2 que entram e o degrau 2
        # (`moto eletrica`, a consulta crua) em ZERO, medido pela primeira vez
        # na vida da ilha porque a escada nunca havia descido ate ele.
        #
        # VAZIO ERA PIOR QUE DOIS, E NAO MAIS HONESTO. A pagina degrada igual
        # nos dois casos (quem a publica exige `>= PISO_DA_30_2` em
        # `rdm_produto_paginas_prontas()`, e `abre_o_portao_da_30_2` segue
        # `false`), mas com a lista vazia a ilha perde a LEITURA DO DIA: quantos
        # anuncios existem hoje, quais sao, e de quanto a consulta esta longe do
        # piso. Apagar dado colhido nao produz honestidade nenhuma — produz uma
        # passada que nao sabe dizer se a consulta esta a um anuncio ou a tres.
        #
        # Entao a escada guarda o MELHOR degrau medido: o que mais entrega, e
        # entre empates o mais especifico (o de cima). Isto NAO publica nada —
        # e o que mede o tamanho do buraco.
        melhores = sorted(
            escada_medida,
            key=lambda e: (-e['ofertas_que_entram'], e['degrau']))
        melhor = melhores[0] if melhores else None
        if not melhor or not melhor['ofertas_que_entram']:
            return {'escada_medida': escada_medida, 'anuncios': [],
                    'chave_escolhida': None}
        escolhido = (melhor['chave'], melhor['degrau'],
                     julgadas_por_degrau[melhor['degrau']])

    chave, degrau, julgadas = escolhido

    # A FOTO E MEDIDA SO PARA QUEM SERVE. A 32.1 pede foto no cartao e a secao 6
    # manda que produto sem foto apareca com espaco reservado neutro, nunca que
    # ele suma — e a 32.5-d, escrita nesta ilha HOJE, mostra por que a dimensao
    # nao pode ser digitada: reservado e foto sao CSS diferente, e a medicao de
    # pixel feita sobre o reservado nao vale para a foto.
    for a in julgadas:
        if not a['serve']:
            a['imagem'] = None
            a['motivo_sem_imagem'] = 'anuncio recusado: foto nao e medida para quem nao serve'
            continue
        dim, erro = medir_foto(a.get('url_bruto_da_imagem'))
        if dim:
            a['imagem'] = {
                'url': a['url_bruto_da_imagem'],
                'largura': dim[0],
                'altura': dim[1],
                # SEM A CABECA DE CAMPANHA E SEM CORTE (16/11/2026): o `alt`
                # e texto de pagina, `11.11` nao e nome de veiculo, e quem
                # decide se o atributo vai VAZIO e a casca, comparando o `alt`
                # com o nome do cartao (trava de 11/11). Corte em 120 produzia
                # um `alt` QUASE igual ao nome em titulo de 121 caracteres, e
                # quase igual desliga a trava em silencio. O titulo cru da loja
                # segue ao lado, no campo `titulo`, que e a procedencia.
                'alt': rel.nome_do_anuncio(a['titulo']),
                'fonte': 'anuncio-shopee',
                'coletado_em': HOJE,
                'como_a_dimensao_foi_medida': 'cabecalho do arquivo na CDN, nunca digitada',
            }
            a['motivo_sem_imagem'] = None
        else:
            a['imagem'] = None
            a['motivo_sem_imagem'] = erro
        a.pop('url_bruto_da_imagem', None)
        time.sleep(PAUSA / 2)
    for a in julgadas:
        a.pop('url_bruto_da_imagem', None)

    if com_link:
        sub2 = sub_id_2_de(c['id'])
        for a in julgadas:
            if not a['serve'] or not a['url_produto']:
                a['motivo_sem_link'] = ('anuncio recusado: link nao e gerado para quem nao serve'
                                        if not a['serve'] else 'anuncio sem url de produto')
                continue
            try:
                curto = api.encurtar(a['url_produto'], SUB_ID_1, sub2)
                a['url_afiliado'] = curto
                a['sub_id_2'] = sub2
                a['url_afiliado_gerada_em'] = HOJE
                a['motivo_sem_link'] = None
            except Exception as e:                         # noqa: BLE001
                a['motivo_sem_link'] = 'encurtamento falhou: %s' % type(e).__name__
            time.sleep(PAUSA)

    return {'escada_medida': escada_medida, 'anuncios': julgadas,
            'chave_escolhida': chave, 'degrau_escolhido': degrau}


def montar(c, colhido):
    anuncios = colhido['anuncios']
    servem = [a for a in anuncios if a['serve']]
    # A 25.2-b: publicavel exige piso de compra TENTADO. Aqui o piso e o proprio
    # anuncio, e `com_link` sem link gerado nao abre o portao.
    com_link = [a for a in servem if a.get('url_afiliado')]
    num, motivo = numero_proprio(c.get('numero_proprio_pedido'), anuncios)
    recusas = {}
    for a in anuncios:
        if not a['serve']:
            recusas[a['recusado_por']] = recusas.get(a['recusado_por'], 0) + 1

    return {
        'id': c['id'],
        'consulta': c['consulta'],
        'slug': c['slug'],
        'publicar_declarado': bool(c.get('publicar_declarado')),
        'colhido_em': HOJE,
        'canal': 'API de afiliado da Shopee (productOfferV2), credencial no ambiente',
        'chave_escolhida': colhido['chave_escolhida'],
        'degrau_escolhido': colhido.get('degrau_escolhido'),
        'escada_medida': colhido['escada_medida'],
        'resumo': {
            'ofertas_lidas': len(anuncios),
            'ofertas_que_servem': len(servem),
            'ofertas_recusadas': len(anuncios) - len(servem),
            'recusas_por_causa': recusas,
            'ofertas_com_link_de_afiliado': len(com_link),
            'abre_o_portao_da_30_2': len(com_link) >= PISO_DA_30_2 and num is not None,
            'numero_proprio_pedido': c.get('numero_proprio_pedido'),
            'numero_proprio': num,
            'motivo_sem_numero_proprio': motivo,
            'contagem_de_rotulo_de_potencia': contagem_de_rotulo(anuncios),
        },
        'anuncios': anuncios,
    }


# ---------------------------------------------------------------------------
# `--conferir`: sem rede, reaplica a regua e refaz as contas
# ---------------------------------------------------------------------------
def conferir():
    if not os.path.exists(BANCO):
        print('REPROVADO: %s nao existe' % os.path.basename(BANCO))
        return 1
    with open(BANCO, encoding='utf-8') as f:
        banco = json.load(f)
    decl = {c['id']: c for c in declaracao()['consultas']}

    falhas, afirmacoes = [], 0
    for bloco in banco['consultas']:
        c = decl.get(bloco['id'])
        afirmacoes += 1
        if not c:
            falhas.append('%s: colhido e nao declarado em consultas-de-produto.json' % bloco['id'])
            continue
        if not c.get('familia'):
            falhas.append('%s: colhido e a declaracao nao tem `familia`' % bloco['id'])
            continue

        for a in bloco['anuncios']:
            afirmacoes += 1
            serve, por, faltou, _ = rel.julgar_declaracao(a['titulo'], c['familia'])
            if serve != a['serve'] or por != a['recusado_por'] or faltou != a['exigencia_que_faltou']:
                # A MENSAGEM IMPRIME AS TRES COISAS QUE A COMPARACAO LE, e isto
                # foi consertado em 03/11/2026 porque ela imprimia DUAS: a
                # comparacao sempre leu `exigencia_que_faltou`, e quando era so
                # ela que divergia a linha saia dizendo
                # `gravado (False/acessorio) discorda do calculado
                # (False/acessorio)` — o portao acusando a divergencia certa e
                # escondendo QUAL campo divergiu, com os dois lados impressos
                # identicos. Aconteceu na mesma passada que trocou a ordem da
                # lista de `acessorio`: a palavra que recusa mudou, o nome do
                # grupo nao. Portao que nao imprime o campo que ele compara faz
                # quem o le duvidar do portao em vez do dado (20.5).
                falhas.append('%s / %s: veredito gravado (%s/%s/%s) discorda do calculado (%s/%s/%s)'
                              % (bloco['id'], a['item_id'],
                                 a['serve'], a['recusado_por'], a['exigencia_que_faltou'],
                                 serve, por, faltou))
            afirmacoes += 1
            if rel.rotulo_de_potencia(a['titulo']) != a['rotulo_de_potencia']:
                falhas.append('%s / %s: rotulo de potencia gravado discorda do calculado'
                              % (bloco['id'], a['item_id']))
            # O DEGRAU DA 25.1 E COBRADO NO CAMPO E NA FRASE — as duas metades,
            # porque degrau sem a frase de como foi medido e justamente o que a
            # 25.10 chama de "degrau que ninguem consegue reauditar", e era o
            # estado de 179 de 179 registros ate 25/12/2026.
            afirmacoes += 2
            dg, como = esc.degrau_de_compra(a, marcas())
            if a.get('degrau_de_compra') != dg:
                falhas.append('%s / %s: degrau de compra gravado (%r) discorda do '
                              'calculado (%r) pela loja %r'
                              % (bloco['id'], a['item_id'], a.get('degrau_de_compra'),
                                 dg, a.get('loja')))
            if a.get('degrau_de_compra_como_foi_medido') != como:
                falhas.append('%s / %s: a frase de como o degrau de compra foi medido '
                              'nao bate com a regua (ou nao existe)'
                              % (bloco['id'], a['item_id']))

        # A CHAVE GRAVADA TEM DE SER UMA DAS DECLARADAS, e todo anuncio tem de
        # ter sido achado por ELA. Sem isto o degrau viaja como enfeite: a
        # 25.6(a) manda registrar em qual degrau a escada parou porque e
        # procedencia, e procedencia que ninguem confere e prosa.
        declaradas = [p['chave'] for p in (c.get('escada_de_chaves') or [])]
        afirmacoes += 1
        if bloco['chave_escolhida'] not in declaradas:
            falhas.append('%s: chave escolhida %r nao esta na escada declarada %r'
                          % (bloco['id'], bloco['chave_escolhida'], declaradas))
        for a in bloco['anuncios']:
            afirmacoes += 1
            if a['chave_que_achou'] != bloco['chave_escolhida']:
                falhas.append('%s / %s: achado por %r e a chave do bloco e %r'
                              % (bloco['id'], a['item_id'], a['chave_que_achou'],
                                 bloco['chave_escolhida']))

        r = bloco['resumo']
        num, motivo = numero_proprio(r.get('numero_proprio_pedido'), bloco['anuncios'])
        afirmacoes += 1
        if num != r.get('numero_proprio'):
            falhas.append('%s: numero proprio gravado %r nao refaz: %r'
                          % (bloco['id'], r.get('numero_proprio'), num))
        afirmacoes += 1
        if motivo != r.get('motivo_sem_numero_proprio'):
            falhas.append('%s: motivo_sem_numero_proprio gravado %r nao refaz: %r'
                          % (bloco['id'], r.get('motivo_sem_numero_proprio'), motivo))
        afirmacoes += 1
        if contagem_de_rotulo(bloco['anuncios']) != r.get('contagem_de_rotulo_de_potencia'):
            falhas.append('%s: contagem de rotulo de potencia nao refaz' % bloco['id'])

        # A MARCA DA REPETICAO GRAVADA TEM DE SER A QUE A REGRA REFAZ. Este
        # portao le o arquivo como ele esta no disco, entao sem esta afirmacao
        # um banco editado a mao — marca apagada, marca posta no anuncio errado
        # — passaria verde: as contas abaixo concordariam com o resumo porque as
        # duas leriam a MESMA marca errada. A regra nao e repetida aqui; ela e
        # chamada, e o que se confere e o arquivo contra ela.
        marcados_no_disco = sorted(int(a.get('item_id') or 0) for a in bloco['anuncios']
                                   if a.get('repetido_por'))
        marcados_pela_regra = sorted(int(a.get('item_id') or 0)
                                     for a in marcar_repeticao_da_loja(
                                         json.loads(json.dumps(bloco))))
        afirmacoes += 1
        if marcados_no_disco != marcados_pela_regra:
            falhas.append('%s: a repeticao da loja gravada e %s e a regra refaz %s'
                          % (bloco['id'], marcados_no_disco, marcados_pela_regra))

        # QUEM ENTRA NA PAGINA, E NAO QUEM SERVE: a conta e refeita aqui por um
        # caminho proprio (a terceira conta que a secao 8 pede), mas a PERGUNTA
        # e a mesma que o resumo responde. Contar `serve` aqui mediria uma coisa
        # e o resumo outra, e o portao reprovaria a pagina certa.
        servem = [a for a in bloco['anuncios'] if entra_na_pagina(a)]
        com_link = [a for a in servem if a.get('url_afiliado')]
        afirmacoes += 1
        if len(servem) != r['ofertas_que_servem']:
            falhas.append('%s: ofertas_que_servem gravado %d, contado %d'
                          % (bloco['id'], r['ofertas_que_servem'], len(servem)))
        afirmacoes += 1
        if len(com_link) != r['ofertas_com_link_de_afiliado']:
            falhas.append('%s: ofertas_com_link_de_afiliado gravado %d, contado %d'
                          % (bloco['id'], r['ofertas_com_link_de_afiliado'], len(com_link)))
        afirmacoes += 1
        abre = len(com_link) >= PISO_DA_30_2 and num is not None
        if abre != r['abre_o_portao_da_30_2']:
            falhas.append('%s: abre_o_portao_da_30_2 gravado %s, calculado %s'
                          % (bloco['id'], r['abre_o_portao_da_30_2'], abre))
        # O link de afiliado e `sponsored` e vai para o visitante: ele nunca pode
        # sair sem o sub-id da ilha, senao a venda chega sem dono (secao 7).
        for a in com_link:
            afirmacoes += 1
            if a.get('sub_id_1') != SUB_ID_1 or not a.get('sub_id_2'):
                falhas.append('%s / %s: link de afiliado sem sub-id completo'
                              % (bloco['id'], a['item_id']))
        # A 32.5-d, escrita nesta ilha em 29/10/2026: dimensao de foto DIGITADA
        # e da familia do numero de tela digitado. Ou ela foi medida no cabecalho
        # do arquivo, ou a foto nao entra e a causa esta escrita.
        for a in servem:
            afirmacoes += 1
            img = a.get('imagem')
            if img:
                if not (isinstance(img.get('largura'), int) and img['largura'] > 0
                        and isinstance(img.get('altura'), int) and img['altura'] > 0):
                    falhas.append('%s / %s: imagem sem largura e altura MEDIDAS'
                                  % (bloco['id'], a['item_id']))
            elif not (a.get('motivo_sem_imagem') or '').strip():
                falhas.append('%s / %s: sem imagem e sem causa escrita'
                              % (bloco['id'], a['item_id']))

    # A declaracao nao pode prometer pagina para consulta que nao foi colhida.
    colhidas = {b['id'] for b in banco['consultas']}
    for c in declaracao()['consultas']:
        afirmacoes += 1
        if c.get('publicar_declarado') and c['id'] not in colhidas:
            falhas.append('%s: `publicar_declarado` e nao foi colhida' % c['id'])
        afirmacoes += 1
        if not c.get('publicar_declarado') and not (c.get('motivo_para_nao_publicar_agora') or '').strip():
            falhas.append('%s: nao publica e nao diz por que' % c['id'])

    # ---------------------------------------------------------------------
    # AUTOTESTE DA JANELA DE PAGINAS (07/12/2026), com API FABRICADA.
    # A janela nasceu de uma medicao no ar e nao de "pode acontecer", e o que
    # ela faz de nao-obvio sao tres coisas que nenhum dado gravado prova:
    # oferta repetida entre paginas, pagina que falha e pagina vazia. Sem estes
    # mundos a dedupe entre paginas e uma suposicao, e `ofertas_lidas` dobraria
    # calado — que e exatamente o numero que esta mudanca existe para corrigir.
    class _ApiDeMentira:
        def __init__(self, paginas):
            self.paginas, self.chamadas = paginas, []

        def buscar(self, chave, quantos=20, pagina=1):
            self.chamadas.append(pagina)
            r = self.paginas.get(pagina, [])
            if isinstance(r, Exception):
                raise r
            return r

    def _o(item_id):
        return {'item_id': item_id, 'shop_id': 1, 'titulo': 't%s' % item_id}

    janela_antes = globals()['JANELA_DE_PAGINAS']
    try:
        globals()['JANELA_DE_PAGINAS'] = 3
        casos = [
            # (nome, paginas, ofertas esperadas, paginas_lidas, quantas falharam)
            ('tres paginas cheias e distintas',
             {1: [_o(1), _o(2)], 2: [_o(3)], 3: [_o(4)]}, [1, 2, 3, 4], 3, 0),
            ('a MESMA oferta em duas paginas conta UMA vez',
             {1: [_o(1), _o(2)], 2: [_o(2), _o(3)], 3: [_o(1)]}, [1, 2, 3], 3, 0),
            ('pagina do meio falha: a leitura segue e a falha e DITA',
             {1: [_o(1)], 2: RuntimeError('System Error'), 3: [_o(2)]}, [1, 2], 2, 1),
            ('pagina 2 vazia encerra a janela e a 3 nao e paga',
             {1: [_o(1)], 2: [], 3: [_o(9)]}, [1], 2, 0),
            ('pagina 1 falha: vazio, e o vazio e DITO',
             {1: RuntimeError('System Error'), 2: [_o(1)], 3: [_o(2)]}, [1, 2], 2, 1),
        ]
        for nome, paginas, esperado, lidas_esperadas, falhas_esperadas in casos:
            api = _ApiDeMentira(paginas)
            ofertas, lidas, falhou = ler_a_janela(api, 'chave de mentira')
            afirmacoes += 1
            if [o['item_id'] for o in ofertas] != esperado:
                falhas.append('autoteste da janela (%s): ofertas %r, esperado %r'
                              % (nome, [o['item_id'] for o in ofertas], esperado))
            afirmacoes += 1
            if lidas != lidas_esperadas:
                falhas.append('autoteste da janela (%s): paginas_lidas %d, esperado %d'
                              % (nome, lidas, lidas_esperadas))
            afirmacoes += 1
            if len(falhou) != falhas_esperadas:
                falhas.append('autoteste da janela (%s): %d pagina(s) em falha, esperado %d'
                              % (nome, len(falhou), falhas_esperadas))
            afirmacoes += 1
            if falhou and not (falhou[0].get('mensagem') or '').strip():
                falhas.append('autoteste da janela (%s): falha sem mensagem escrita' % nome)
        # E A DISCORDANCIA QUE PROVA A MUDANCA: com a janela em UMA pagina, o
        # mundo da bicicleta de 07/12 para em 8 anuncios; com tres, em 33. Sem
        # esta afirmacao o `JANELA_DE_PAGINAS` poderia voltar a 1 num diff e
        # nenhum portao desta ilha diria uma palavra.
        api = _ApiDeMentira({1: [_o(i) for i in range(8)],
                             2: [_o(i) for i in range(8, 21)],
                             3: [_o(i) for i in range(21, 33)]})
        globals()['JANELA_DE_PAGINAS'] = 1
        afirmacoes += 1
        if len(ler_a_janela(api, 'k')[0]) != 8:
            falhas.append('autoteste da janela: com janela de 1 a leitura nao para em 8')
        globals()['JANELA_DE_PAGINAS'] = 3
        afirmacoes += 1
        if len(ler_a_janela(_ApiDeMentira(api.paginas), 'k')[0]) != 33:
            falhas.append('autoteste da janela: com janela de 3 a leitura nao chega a 33')
        afirmacoes += 1
        if janela_antes < 2:
            falhas.append('JANELA_DE_PAGINAS esta em %d: a medicao de 07/12/2026 '
                          'mediu uma pagina como insuficiente' % janela_antes)
    finally:
        globals()['JANELA_DE_PAGINAS'] = janela_antes

    # A IDENTIDADE DO APOSENTADO QUE A LOJA DEVOLVEU FICA GRAVADA (10/12/2026).
    # A DISCORDANCIA QUE PROVA O CONSERTO (20.8): a regua VELHA guardava so o
    # NUMERO (`ofertas_aposentadas_nesta_coleta`), e com ele a fila da quarentena
    # nao sabe QUAL ficha a loja ainda devolve. Mundo fabricado com DOIS
    # aposentados, UM devolvido pela chave e outro nao.
    ENC = 'https://s.shopee.com.br/9zzNAOABRIR'
    def _linha(item, loja, causa):
        return ('APOSENTADO EM 2026-11-10 — item %d da loja %d — Patinete de mentira — '
                'R$ 100,00, preco de 2026-11-01, degrau 1 da escada de chaves, encurtado '
                '%s, loja "LOJA" — CAUSA (%s): fabricada pelo portao '
                '|| ULTIMA MEDICAO: fabricada pelo portao' % (item, loja, ENC, causa))
    velho = {'anuncios_aposentados': [_linha(777, 888, 'produto-nao-existe'),
                                      _linha(555, 666, 'esgotado')]}
    novo_b = {
        'id': 'x', 'consulta': 'x', 'chave_escolhida': 'k', 'degrau_escolhido': 1,
        'anuncios': [
            {'item_id': 777, 'serve': True, 'titulo': 'Devolvido pela chave',
             'preco': '1599.99', 'shop_id': 888, 'url_afiliado': 'u', 'vendas': 0,
             'imagem': None, 'rotulo_de_potencia': 'watt_sem_rotulo', 'recusado_por': None,
             'nota': None, 'loja': 'LOJA', 'url_produto': 'p'},
            {'item_id': 10, 'serve': True, 'titulo': 'Vivo', 'preco': '1.0',
             'shop_id': 1, 'url_afiliado': 'u', 'vendas': 0, 'imagem': None,
             'rotulo_de_potencia': 'watt_sem_rotulo', 'recusado_por': None,
             'nota': None, 'loja': 'LOJA', 'url_produto': 'p'}],
        'resumo': {}, 'escada_medida': [],
    }
    atravessar_a_coleta(novo_b, velho)
    cat = novo_b.get('quarentena_no_catalogo') or {}
    afirmacoes += 1
    if sorted(cat) != ['555', '777']:
        falhas.append('a leitura de catalogo tinha de nascer para TODA ficha da quarentena '
                      '(ausencia tem de significar NAO SABIDO, nunca "nao devolveu"): %r'
                      % (sorted(cat),))
    afirmacoes += 1
    if not (cat.get('777', {}).get('devolvido') is True
            and cat.get('555', {}).get('devolvido') is False):
        falhas.append('o devolvido pela chave e o nao devolvido tinham de sair separados: %r'
                      % ({k: v.get('devolvido') for k, v in cat.items()},))
    afirmacoes += 1
    if cat.get('777', {}).get('preco_no_catalogo') != '1599.99':
        falhas.append('a ficha devolvida tinha de guardar o preco que a loja anuncia hoje: %r'
                      % (cat.get('777'),))
    afirmacoes += 1
    if cat.get('555', {}).get('titulo_no_catalogo') is not None:
        falhas.append('ficha que a chave NAO devolveu nao pode ganhar titulo nem preco: %r'
                      % (cat.get('555'),))
    # E O APOSENTADO CONTINUA FORA DOS `anuncios`, que e a trava que o rastro nao
    # pode afrouxar: gravar a leitura NAO e republicar o anuncio.
    afirmacoes += 1
    if 777 in [int(a['item_id']) for a in novo_b['anuncios']]:
        falhas.append('gravar a leitura de catalogo nao pode devolver o aposentado a vitrine')
    afirmacoes += 1
    if novo_b['resumo'].get('ofertas_aposentadas_nesta_coleta') != 1:
        falhas.append('o numero antigo tinha de continuar certo ao lado da identidade: %r'
                      % (novo_b['resumo'].get('ofertas_aposentadas_nesta_coleta'),))
    # BLOCO SEM QUARENTENA NAO GANHA O CAMPO, para ausencia seguir sendo NAO SABIDO.
    sem_q = {'id': 'x', 'consulta': 'x', 'chave_escolhida': 'k', 'degrau_escolhido': 1,
             'anuncios': [], 'resumo': {}, 'escada_medida': []}
    atravessar_a_coleta(sem_q, {})
    afirmacoes += 1
    if 'quarentena_no_catalogo' in sem_q:
        falhas.append('bloco sem quarentena nao pode ganhar o campo vazio: ele viraria '
                      '"medido e nada devolvido" onde nao houve o que medir')

    # A JANELA ALCANCADA, E NAO SO A CONSTANTE (10/12/2026). FALHA e ESGOTAMENTO
    # sao mundos diferentes, e a discordancia e o que prova a regua (20.8).
    por_falha = {'escada_medida': [{'degrau': 1, 'chave': 'k', 'paginas_lidas': 2,
                                    'paginas_da_janela': 3, 'ofertas_lidas': 40,
                                    'paginas_que_falharam': [{'pagina': 3,
                                                              'erro': 'ErroDaShopee'}]}]}
    por_esgotamento = {'escada_medida': [{'degrau': 1, 'chave': 'k', 'paginas_lidas': 2,
                                          'paginas_da_janela': 3, 'ofertas_lidas': 28,
                                          'paginas_que_falharam': []}]}
    afirmacoes += 1
    if not janela_incompleta(por_falha):
        falhas.append('janela com pagina FALHADA tinha de ser recusada: foi assim que a '
                      'patinete-eletrico quase publicou 30 cartoes no lugar de 49')
    afirmacoes += 1
    if janela_incompleta(por_esgotamento):
        falhas.append('catalogo que ACABA antes da janela foi lido INTEIRO e nao pode ser '
                      'recusado: isso barraria toda chave com menos de 60 ofertas')
    afirmacoes += 1
    if janela_incompleta({'escada_medida': []}):
        falhas.append('bloco sem escada medida nao pode sair degradado')

    for f in falhas:
        print('FALHA: ' + f)
    print('\n%d afirmacao(oes), %d falha(s).' % (afirmacoes, len(falhas)))
    print('APROVADO' if not falhas else 'REPROVADO')

    return 1 if falhas else 0


# ---------------------------------------------------------------------------
def janela_incompleta(bloco):
    """Os degraus deste bloco em que a janela da chave veio INCOMPLETA POR FALHA.

    MEDIDO EM 10/12/2026 as 19h4xZ, e nao e hipotese: um `--gravar` da
    `patinete-eletrico` voltou com a **pagina 3 de 3** em
    `error [10000]: System Error` nas QUATRO tentativas, e o bloco foi gravado
    assim mesmo — **40 de 60 ofertas lidas, 49 cartoes caindo para 30, e a
    mediana publicada indo de R$ 2.299,00 para R$ 1.844,99** na pagina de mais
    intencao de compra desta ilha. O dado saiu HONESTO (o
    `paginas_que_falharam` do degrau registra a falha pelo nome), e foi so isso
    que permitiu desfazer: nada no caminho do `--gravar` RECUSOU a escrita.

    E a familia que a 20.8 nomeia, no caso mais caro dela: *o instrumento
    responde, e a resposta nao e sobre o que se perguntou* — aqui a resposta e
    sobre um catalogo DOIS TERCOS menor, e o numero que ela produz tem a mesma
    cara do numero certo. O bloco 8 desta ilha (07/12/2026) existiu para medir
    que UMA pagina de janela era insuficiente e fixar a janela em TRES; o
    `--conferir` chegou a cobrar a CONSTANTE (`JANELA_DE_PAGINAS >= 2`) e nunca
    a janela ALCANCADA. Constante conferida com janela nao conferida e a metade
    da regra.

    FALHA E ESGOTAMENTO SAO COISAS DIFERENTES, e por isso esta regua le
    `paginas_que_falharam` e nunca `paginas_lidas < paginas_da_janela`: catalogo
    que ACABA na pagina 2 foi lido inteiro (e o caso de toda chave com menos de
    60 ofertas), e barrar esse seria barrar a leitura certa.
    """
    ruins = []
    for e in bloco.get('escada_medida') or []:
        if e.get('paginas_que_falharam'):
            ruins.append(e)
    return ruins


def laudo(bloco):
    r = bloco['resumo']
    print('\n=== %s (%s)' % (bloco['consulta'], bloco['id']))
    for e in bloco['escada_medida']:
        # OS DOIS NUMEROS NA TELA, e `entram` e o que decide. Quando eles
        # divergem, a diferenca e a quarentena mais a dedupe — e e justamente a
        # divergencia que o degrau de 18/11/2026 mostrou calada.
        print('  degrau %d  %-34s lidas=%2d servem=%2d entram=%2d piso=%s'
              % (e['degrau'], e['chave'], e['ofertas_lidas'], e['ofertas_que_servem'],
                 e.get('ofertas_que_entram', e['ofertas_que_servem']),
                 'SIM' if e['alcancou_o_piso'] else 'nao'))
    print('  chave escolhida: %r (degrau %s)' % (bloco['chave_escolhida'], bloco['degrau_escolhido']))
    print('  servem %d · recusadas %d %s' % (r['ofertas_que_servem'], r['ofertas_recusadas'],
                                             r['recusas_por_causa']))
    print('  com link de afiliado: %d · abre o portao da 30.2: %s'
          % (r['ofertas_com_link_de_afiliado'], r['abre_o_portao_da_30_2']))
    print('  numero proprio: %s %s' % (r['numero_proprio'], r['motivo_sem_numero_proprio'] or ''))
    print('  rotulo de potencia: %s' % r['contagem_de_rotulo_de_potencia'])
    for a in bloco['anuncios']:
        print('   %s %-9s v=%-4s %s' % ('ok ' if a['serve'] else 'X  ',
                                        a['preco'], a['vendas'], a['titulo'][:76]))
        if not a['serve']:
            print('        recusado_por=%s (%s)' % (a['recusado_por'], a['exigencia_que_faltou']))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument('--ensaio', action='store_true')
    g.add_argument('--gravar', action='store_true')
    g.add_argument('--conferir', action='store_true')
    p.add_argument('--so', help='colhe so esta consulta, pelo id')
    p.add_argument('--sem-link', action='store_true',
                   help='nao chama o encurtador')
    a = p.parse_args()

    if a.conferir:
        return conferir()

    d = declaracao()
    alvos = [c for c in d['consultas']
             if c.get('publicar_declarado') and c.get('familia') and c.get('escada_de_chaves')]
    if a.so:
        alvos = [c for c in alvos if c['id'] == a.so]
        if not alvos:
            print('nada a colher com --so %r' % a.so)
            return 1

    # O BANCO ANTIGO E LIDO ANTES DA COLETA, e nao depois: a QUARENTENA mora nele
    # e a escada precisa dela para julgar o piso de cada degrau (18/11/2026).
    # Lido tambem no `--ensaio`, senao o ensaio promete uma escada que o
    # `--gravar` nao vai percorrer — e ensaio que mente e pior que ensaio nenhum.
    antigo = {}
    if os.path.exists(BANCO):
        with open(BANCO, encoding='utf-8') as f:
            antigo = {b['id']: b for b in json.load(f).get('consultas', [])}

    api = shopee()
    blocos = []
    for c in alvos:
        colhido = colher_consulta(c, api, com_link=not a.sem_link,
                                  bloco_antigo=antigo.get(c['id']))
        bloco = montar(c, colhido)
        # A QUARENTENA E O PISO ATRAVESSAM A COLETA (ver `atravessar_a_coleta`), E
        # ELA RODA ANTES DO LAUDO, NAO DEPOIS. Medido em 18/11/2026: o laudo da
        # moto imprimiu na tela `servem 3 · abre o portao da 30.2: True ·
        # numero proprio de 8500 ate 15000 sobre 3` e o que FOI GRAVADO no mesmo
        # segundo era `servem 2 · portao False · numero None`. Os dois estavam
        # certos sobre momentos diferentes, e o da tela era o momento que nao
        # existe — antes da quarentena. E a familia da bancada lida antes de
        # construir e do resumo verde da 20.4: veredito no instante errado e
        # pior que veredito ausente, porque ele e lido como fato.
        #
        # E RODA TAMBEM NO `--ensaio`, que nao grava nada: ensaio que anuncia um
        # numero diferente do que o `--gravar` vai escrever nao serve de ensaio.
        atravessar_a_coleta(bloco, antigo.get(c['id']))
        blocos.append(bloco)
        laudo(bloco)

    if a.ensaio:
        print('\n--ensaio: nada foi gravado.')
        return 0

    # A ESCRITA E RECUSADA QUANDO A JANELA DA CHAVE VEIO INCOMPLETA POR FALHA
    # (10/12/2026). Ver `janela_incompleta`: o custo desta linha nao faltar esta
    # medido em ofertas e em mediana, nesta mesma data.
    degradados = [(b, janela_incompleta(b)) for b in blocos]
    degradados = [(b, r) for b, r in degradados if r]
    if degradados:
        print('')
        for b, ruins in degradados:
            for e in ruins:
                for f in e['paginas_que_falharam']:
                    print('  JANELA INCOMPLETA: %s, degrau %s (%r) — pagina %s de %s falhou '
                          '(%s). Lidas %s oferta(s) de uma janela de %s pagina(s).'
                          % (b['id'], e['degrau'], e['chave'], f.get('pagina'),
                             e.get('paginas_da_janela'), f.get('erro'),
                             e.get('ofertas_lidas'), e.get('paginas_da_janela')))
        print('  RECUSADO: nada foi gravado. Numero proprio contado sobre janela incompleta e')
        print('  numero sobre um catalogo menor com a cara do catalogo inteiro (20.8) — e o')
        print('  que ele move na tela e a faixa, a mediana e a contagem de cartoes.')
        print('  A API respondeu `System Error` nas quatro tentativas em 10/12/2026: pela')
        print('  secao 4 isso e a API fora do ar, e o certo e VOLTAR DEPOIS, nao publicar')
        print('  dois tercos do catalogo. Rode de novo quando a chave fechar a janela.')
        return 1

    for b in blocos:
        antigo[b['id']] = b

    saida = {
        'id': 'anuncios-por-consulta',
        'ilha': 'rodametria',
        'bloco': '5b',
        'gerado_em': HOJE,
        'gerado_por': 'ferramentas/coletar-por-consulta.py',
        'o_que_este_arquivo_e': (
            'O dado COMERCIAL das consultas de produto da secao 30: os anuncios lidos na '
            'Open API de afiliados da Shopee, com o veredito da regua de relevancia por '
            'anuncio, a escada de chaves medida, o numero proprio contado e a contagem do '
            'rotulo de potencia. Dado TECNICO nao entra aqui: titulo de anuncio e nivel 6 e '
            'o `niveis_minimos_por_campo` do esquema exige nivel 5 ou melhor em watt, '
            'velocidade, acelerador e carga maxima.'),
        'abre_o_portao_NAO_e_o_mesmo_que_publica': (
            '`abre_o_portao_da_30_2` diz que a consulta tem tres anuncios que servem COM link '
            'de afiliado e um numero proprio contado. Quem decide se a pagina nasce e a '
            'declaracao (`publicar_declarado`) mais este portao, os dois.'),
        'o_que_decide_o_veredito': 'ferramentas/teste-relevancia-do-anuncio.py',
        'consultas': [antigo[k] for k in sorted(antigo)],
    }
    with open(BANCO, 'w', encoding='utf-8') as f:
        json.dump(saida, f, ensure_ascii=False, indent=RECUO_DO_BANCO)
        f.write('\n')
    print('\ngravado: %s (%d consulta(s))' % (os.path.basename(BANCO), len(saida['consultas'])))

    return 0


if __name__ == '__main__':
    sys.exit(main())
