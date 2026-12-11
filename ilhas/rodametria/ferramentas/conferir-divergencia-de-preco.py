#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""O preco que a TELA publica ainda e o preco que a LOJA cobra? (com rede)

    python3 ferramentas/conferir-divergencia-de-preco.py            # le a loja e GRAVA o rastro
    python3 ferramentas/conferir-divergencia-de-preco.py --ensaio   # le a loja e NAO grava
    python3 ferramentas/conferir-divergencia-de-preco.py --autoteste  # SEM REDE, exercita os ramos

POR QUE ELE EXISTE, E E O ITEM 2 DO DESPACHO DA SENTINELA DE 02/12/2026
=======================================================================
O `teste-cadencia-de-recoleta.py` nasceu em 30/11/2026 cobrando IDADE do banco:
teto de 7 dias, aviso em 5, e o numero nao foi escolhido a gosto — era "a idade
exata que produziu a divergencia de 52,2%".

**EM 02/12/2026 ELE ESTAVA VERDE E A TELA ESTAVA ERRADA.** O banco tinha DOIS
dias, bem dentro do teto, e a ronda daquele dia abriu as fichas uma a uma e
achou **4 divergencias de preco em 10 fichas**, as duas maiores de **-30,9%** e
**-28,6%**:

    20998008328  banco R$ 3.600,00  x  loja R$ 2.486,99  =  -30,9%
    21599581551  banco R$ 3.500,00  x  loja R$ 2.499,99  =  -28,6%

E a primeira nao era um cartao qualquer: dela saia o **teto da faixa publicada**.
A pagina servia, no HTML, *"custa de R$ 2.248,98 a R$ 3.600,00"* — e o
R$ 3.600,00 nao existia mais na loja.

**A FRASE DO DESPACHO, e ela e o contrato deste arquivo:** *"Idade nao e a
grandeza que o portao queria limitar; ele queria limitar a DIVERGENCIA, e esta
medindo o calendario no lugar dela."* Banco de 2 dias com 30,9% de divergencia
prova que **idade nao limita divergencia**: sao duas grandezas, e a que machuca
a tela e a segunda. O teto de 7 dias FICA, porque ele pega o abandono — banco
que ninguem recolhe nunca; este portao acrescenta a grandeza que faltava.

E a classe do defeito e a da 20.8, que esta ilha ja pagou varias vezes: **o
portao responde, e a resposta nao e sobre o que se perguntou.**

O LIMITE, E DE ONDE ELE SAI — 10%, E NAO E GOSTO
================================================
As divergencias medidas em 02/12/2026 nas 10 fichas se separam em dois grupos,
com um vazio enorme entre eles:

    casaram no centavo ........................ 6 de 10 (0,0%)
    ruido de cupom / arredondamento ........... -0,9% e +1,2%
    O PRECO ANDOU ............................ -28,6% e -30,9%

Entre 1,2% e 28,6% nao ha NADA medido. O teto de **10%** cai nesse vazio: longe
o bastante do ruido para nao reprovar o que nao mudou, e longe o bastante do
dano para nao deixar passar o que mudou. O **aviso em 5%** existe pelo mesmo
motivo que o aviso de 5 dias do portao de cadencia: a cobranca tem de chegar
antes do defeito, nao junto com ele.

**O que acontece quando a medicao desmentir este numero:** ele se mexe AQUI, com
a medicao nova escrita do lado, como esta. Limite digitado sem o numero que o
pagou e a familia do numero de tela digitado.

O CANAL, E POR QUE ESTE E NAO O DA FICHA CRUA
=============================================
O despacho pediu "abrir uma amostra de `url_produto` dos cartoes publicados".
**O canal foi medido nesta nuvem em 02/12/2026, e so um dos tres responde:**

  (a) `url_produto` crua por `curl` ......... 200 e **160 KB sem um preco**: a
      ficha da Shopee e casca de JavaScript, e nenhum `R$` chega ao HTML servido.
  (b) `url_produto` crua em Chromium ....... corpo **VAZIO** no navegador desta
      nuvem. O que a ronda usa e o Chrome do Raphael, que esta nuvem nao tem
      (a mesma licao do pixel da 32.5, que a ronda de 02/12 escreveu: "o
      instrumento e o navegador do Raphael").
  (c) `productOfferV2` por PALAVRA-CHAVE na Open API de afiliado .... RESPONDE,
      e e o MESMO canal que colheu o banco.
  (d) `productOfferV2` por `itemId` ........ `error: wrong type`, nas duas formas
      (com e sem `shopId`). A rota de item desta conta nao atende; fica medido
      aqui para a proxima passada nao a redescobrir.

Entao o canal e o (c): a chave que a consulta JA declara (`chave_escolhida`) e
relida na loja, e o preco de hoje de cada anuncio sai dai. **E ele foi validado
contra a leitura humana no centavo**, no mesmo dia: a ronda leu R$ 2.486,99 e
R$ 2.499,99 abrindo as fichas no Chrome do Raphael, e a releitura por chave
devolveu **exatamente** esses dois numeros para os mesmos dois `item_id`. Canal
diferente, mesmo numero — e e isso que autoriza usar o (c) no lugar do (b).

**E ELE NUNCA ABRE O LINK DE AFILIADO.** Ler preco pelo `url_afiliado` sujaria a
metrica de clique do Raphael; aqui nao se clica em nada, se consulta a API.

O QUE O PORTAO NAO SABE, E ELE DIZ EM VEZ DE APROVAR
====================================================
A releitura por chave devolve a JANELA do coletor — hoje tres paginas de 20, e o
numero e PEDIDO a `coletar-por-consulta.py`, nunca copiado. Anuncio
publicado que SAIU dessa janela nao tem preco de hoje por este canal, e isso NAO
e aprovacao: ele sai como **`nao_relido`**, contado e nomeado no rastro. E se
NENHUM item for relido, o portao **REPROVA**: portao que nao mediu nada e diz
APROVADO e pior que portao ausente.

O RASTRO, E POR QUE ELE E METADE DO PEDIDO
==========================================
Este portao precisa de rede, e a bancada que roda em TODA passada e a **sem
rede**. Portao que so existe no ramo com rede e portao que depende de alguem
lembrar — e a licao desta ilha, escrita no `PROMPT.md` da clubedomosaico, e que
"portao que mora no caminho do trabalho roda, portao que depende de alguem
lembrar nao roda".

Entao ele deixa rastro em `dados/ultima-divergencia.json`, como o
`dados/ultimo-pixel.json` ja faz: data, amostra, maior divergencia e veredito. E
o `teste-cadencia-de-recoleta.py`, que roda SEM rede, **REPROVA quando o rastro
estiver ausente ou mais velho que o `colhido_em` do banco** — porque rastro mais
velho que o dado e rastro sobre outro dado.
"""
import argparse
import datetime
import importlib.util
import json
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(RAIZ))
BANCO = os.path.join(RAIZ, 'dados', 'anuncios-por-consulta.json')
VITRINE = os.path.join(RAIZ, 'dados', 'vitrine-de-produto.json')
RASTRO = os.path.join(RAIZ, 'dados', 'ultima-divergencia.json')
SHOPEE_API = os.path.join(REPO, 'ferramentas', 'shopee-api.py')

# O TETO E O AVISO, em pontos percentuais de divergencia absoluta. A medicao que
# os pagou esta no docstring, no paragrafo "O LIMITE".
TETO_DIVERGENCIA = 10.0
AVISO_DIVERGENCIA = 5.0

# ---------------------------------------------------------------------------
# QUAL GRANDEZA DA FICHA E "O PRECO" — ITEM 4 DO DESPACHO DE 11/12/2026
#
# ESTE ARQUIVO COMPARAVA DOIS NUMEROS SEM DIZER DE QUE GRANDEZA ELES SAO. O dono
# da declaracao e `coletar-por-consulta.py`, que a fechou em 09/12/2026 na
# constante `GRANDEZA_DO_PRECO_PUBLICAVEL`; aqui ela e IMPORTADA e nunca
# reescrita, porque segunda copia da mesma declaracao e o que a 20.7 proibe nesta
# ilha — duas copias erram juntas no dia em que a grandeza mudar.
#
# O QUE A RONDA DE 11/12/2026 MEDIU, e e o que obriga esta declaracao a existir
# aqui: **a ficha da Shopee serve DOIS valores** — o de TABELA e o DESCONTADO (de
# cupom ou de cartao) —, e nas 22 fichas lidas naquele dia o banco casou com o de
# TABELA em 22 de 22. Exemplo com os dois numeros na mao, o unico par registrado
# daquela passada: item `58270189618`, tabela R$ 14.699,00 e descontado
# R$ 14.049,00, com o banco em R$ 14.699,00.
#
# A CONSEQUENCIA QUE ESTA FERRAMENTA PRECISA SABER: um coletor que um dia pegue o
# DESCONTADO produz uma divergencia de alguns por cento que, sem esta declaracao,
# este portao chamaria de "o preco andou" — e o preco nao andou, mudou a
# grandeza. Classificacao errada manda a Fundacao remediar o numero certo.
# (o carregamento esta logo depois de `_modulo()`, que e quem o faz — ver abaixo)
GRANDEZA_DO_PRECO = None
PROCEDENCIA_DA_GRANDEZA = None
_POR_QUE_SEM_GRANDEZA = ''

# UM CENTAVO NAO E PRECO QUE ANDOU, E TAMBEM NAO E GRANDEZA DIFERENTE — SAO TRES
# CLASSES E NAO DUAS (medido em 09/12 e em 11/12/2026).
#
# O despacho de 09/12 nomeou 5 fichas em 17 divergindo em EXATAMENTE um centavo,
# nos dois sentidos, em quatro lojas (estao em `dados/preco-na-ficha-2026-12-09.json`).
# Um centavo nao e a diferenca entre tabela e descontado — essa, medida em 11/12,
# e de R$ 650,00 em R$ 14.699,00 —, entao as duas classes sao DIFERENTES e dizer
# "comparou grandeza diferente" para um centavo seria trocar um nome errado por
# outro. O que um centavo e: RUIDO DO ESPELHO, o `priceMin` da Open API contra o
# valor que a ficha imprime, a MESMA grandeza lida por dois instrumentos.
RUIDO_DO_ESPELHO_EM_REAIS = 0.01
RUIDO_DO_ESPELHO = 'ruido_do_espelho'
GRANDEZA_DIFERENTE = 'comparou_grandeza_diferente'
PRECO_ANDOU = 'preco_andou'


def classe_da_divergencia(preco_banco, preco_loja, preco_descontado=None):
    """A CLASSE da divergencia, que decide o que a Fundacao remedia.

    Devolve `None` quando nao ha o que classificar (casou, ou nao foi relido).

      `ruido_do_espelho`           ate um centavo: a MESMA grandeza por dois
                                   instrumentos, a API e a ficha. Nao e defeito
                                   de tela e nao se remedia com recoleta.
      `comparou_grandeza_diferente` o valor relido casa com o DESCONTADO da
                                   ficha, nao com o de tabela. O preco nao andou:
                                   quem leu pegou a outra grandeza, e o conserto
                                   e no LEITOR, nunca no banco.
      `preco_andou`                 o resto. Este sim e recoleta.
    """
    if preco_banco in (None, 0) or preco_loja is None:
        return None
    banco, loja = float(preco_banco), float(preco_loja)
    if banco == loja:
        return None
    if abs(loja - banco) <= RUIDO_DO_ESPELHO_EM_REAIS:
        return RUIDO_DO_ESPELHO
    if preco_descontado is not None and abs(loja - float(preco_descontado)) <= \
            RUIDO_DO_ESPELHO_EM_REAIS:
        return GRANDEZA_DIFERENTE
    return PRECO_ANDOU


# O RECUO DOS ARQUIVOS DE `dados/` SAI DA CONSTANTE DO COLETOR, NUNCA DE UM
# NUMERO AQUI — ver `ferramentas/teste-recuo-do-banco.py`, que varre este
# diretorio e DENUNCIA literal. Este portao foi o decimo escritor de JSON desta
# ilha e nasceu com `indent=1` digitado; a regua o pegou na primeira passada da
# bancada, que e exatamente o que ela existe para fazer.
def _recuo_do_banco():
    caminho = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           'coletar-por-consulta.py')
    espec = importlib.util.spec_from_file_location('coletar_por_consulta_recuo', caminho)
    mod = importlib.util.module_from_spec(espec)
    espec.loader.exec_module(mod)
    return mod.RECUO_DO_BANCO


# A JANELA DE RELEITURA E A DO COLETOR, PEDIDA A ELE E NUNCA COPIADA (20.7).
# ELA ERA UM `20` DIGITADO AQUI, e em 07/12/2026 o coletor passou a ler TRES
# paginas por chave. Com o numero copiado, este portao releria a primeira pagina
# e sairia dizendo `nao_relido` em dois tercos dos itens publicados — portao
# verde-por-ignorancia, que e a familia da 20.8 que o proprio docstring deste
# arquivo nomeia. Quem decide o tamanho da janela e quem a le na coleta.
def _janela_do_coletor():
    """(quantos_por_chamada, paginas, de_onde). Caiu? diz que caiu (20.8)."""
    caminho = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           'coletar-por-consulta.py')
    try:
        espec = importlib.util.spec_from_file_location('coletar_por_consulta_janela', caminho)
        mod = importlib.util.module_from_spec(espec)
        espec.loader.exec_module(mod)
        return (int(mod.QUANTOS), int(mod.JANELA_DE_PAGINAS),
                'coletar-por-consulta.py (QUANTOS x JANELA_DE_PAGINAS)')
    except Exception as e:                                 # noqa: BLE001
        print('  . a janela do coletor nao pudo ser lida (%s): este portao cai '
              'em 20 x 1 e ESTA DIZENDO que caiu (20.8)' % type(e).__name__)
        return 20, 1, 'reserva: o coletor nao respondeu'


def _modulo(nome, caminho):
    spec = importlib.util.spec_from_file_location(nome, caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# A GRANDEZA, carregada do DONO dela (ver o bloco do topo deste arquivo).
try:
    _COLETOR_DA_GRANDEZA = _modulo('rodametria_coletar_por_consulta',
                                   os.path.join(RAIZ, 'ferramentas', 'coletar-por-consulta.py'))
    GRANDEZA_DO_PRECO = _COLETOR_DA_GRANDEZA.GRANDEZA_DO_PRECO_PUBLICAVEL
    PROCEDENCIA_DA_GRANDEZA = _COLETOR_DA_GRANDEZA.PROCEDENCIA_DO_PRECO_PUBLICAVEL
    _POR_QUE_SEM_GRANDEZA = ''
except Exception as _eg:  # noqa: BLE001 — qualquer falha aqui e "nao medi" (20.8)
    GRANDEZA_DO_PRECO = None
    PROCEDENCIA_DA_GRANDEZA = None
    _POR_QUE_SEM_GRANDEZA = ('coletar-por-consulta.py: %s: %s'
                             % (type(_eg).__name__, _eg))


# --------------------------------------------------------------------------
# A CONTA, PURA — nenhuma rede aqui dentro, para o autoteste poder exercita-la
# --------------------------------------------------------------------------
def divergencia(preco_banco, preco_loja):
    """Quanto o preco da loja se afastou do que a tela publica, em %.

    O sinal diz a direcao e o |valor| decide o veredito: preco que CAIU espanta a
    compra (o leitor ve a tela caro) e preco que SUBIU entrega promessa que a loja
    nao cumpre. As duas machucam, entao o teto e sobre o modulo.
    """
    if preco_banco in (None, 0) or preco_loja is None:
        return None
    return (float(preco_loja) - float(preco_banco)) / float(preco_banco) * 100.0


def julgar(itens, teto=TETO_DIVERGENCIA, aviso=AVISO_DIVERGENCIA):
    """`itens` e uma lista de dicts com `item_id`, `preco_banco` e `preco_loja`.

    `preco_loja is None` quer dizer NAO RELIDO — nao e aprovacao e nao e falha;
    entra na contagem e no rastro com esse nome.
    """
    linhas, falhas, avisos = [], [], []
    relidos = 0
    for it in itens:
        d = divergencia(it.get('preco_banco'), it.get('preco_loja'))
        linha = dict(it)
        if d is None:
            linha['divergencia_pct'] = None
            linha['veredito'] = 'nao_relido'
        else:
            relidos += 1
            linha['divergencia_pct'] = round(d, 2)
            # A CLASSE AO LADO DO PERCENTUAL — item 4 do despacho de 11/12/2026.
            # O percentual diz QUANTO; a classe diz DE QUE, e sao perguntas
            # diferentes: um centavo e ruido do espelho (API x ficha, mesma
            # grandeza) e nao "o preco andou", e o valor DESCONTADO da ficha e
            # grandeza diferente — este, medido em -4,42% no par de 11/12, nem
            # chega ao aviso de 5%, entao sem a classe ele passa CALADO.
            # `preco_descontado` e opcional porque quem o le e a ronda, no
            # navegador (25.11): ausente, a classe nao afirma grandeza nenhuma.
            linha['classe'] = classe_da_divergencia(
                it.get('preco_banco'), it.get('preco_loja'), it.get('preco_descontado'))
            linha['grandeza_declarada'] = GRANDEZA_DO_PRECO
            if abs(d) >= teto:
                linha['veredito'] = 'reprovado'
                falhas.append(linha)
            elif abs(d) >= aviso:
                linha['veredito'] = 'aviso'
                avisos.append(linha)
            else:
                linha['veredito'] = 'ok'
        linhas.append(linha)

    com_numero = [l for l in linhas if l['divergencia_pct'] is not None]
    maior = max(com_numero, key=lambda l: abs(l['divergencia_pct'])) if com_numero else None

    # Portao que nao releu NADA nao aprova: ele nao mediu (familia da 20.8).
    nada_medido = relidos == 0 and len(linhas) > 0
    return {
        'linhas': linhas,
        'falhas': falhas,
        'avisos': avisos,
        'relidos': relidos,
        'nao_relidos': len(linhas) - relidos,
        'maior': maior,
        'nada_medido': nada_medido,
        'teto_pct': teto,
        'aviso_pct': aviso,
        'grandeza_declarada': GRANDEZA_DO_PRECO,
        'por_que_sem_grandeza': _POR_QUE_SEM_GRANDEZA or None,
        'por_classe': {c: sum(1 for l in linhas if l.get('classe') == c)
                       for c in (RUIDO_DO_ESPELHO, GRANDEZA_DIFERENTE, PRECO_ANDOU)},
        'aprovado': (not falhas) and (not nada_medido) and len(linhas) > 0,
    }


# --------------------------------------------------------------------------
# A AMOSTRA — os cartoes PUBLICADOS, lidos da vitrine que a tela serve
# --------------------------------------------------------------------------
def amostra_publicada():
    """Todo registro que a tela serve, por pagina: carrossel mais tabela.

    A 7 manda nomear todo item uma vez em cada resposta, e e a TABELA que faz
    isso — entao a amostra e a tabela, nao so o carrossel. Dedupe por `item_id`
    porque o cartao do carrossel tambem e linha da tabela.
    """
    vitrine = json.load(open(VITRINE, encoding='utf-8'))
    banco = json.load(open(BANCO, encoding='utf-8'))
    chave_por_pagina = {}
    colhido_por_pagina = {}
    for c in banco.get('consultas') or []:
        chave_por_pagina[c.get('id')] = c.get('chave_escolhida')
        colhido_por_pagina[c.get('id')] = c.get('colhido_em')

    paginas = []
    for pg in vitrine.get('paginas') or []:
        vistos, itens = set(), []
        for r in (pg.get('linhas') or []) + (pg.get('cartoes') or []):
            iid = r.get('item_id')
            if iid is None or iid in vistos:
                continue
            vistos.add(iid)
            itens.append({
                'item_id': iid,
                'shop_id': r.get('shop_id'),
                'nome': (r.get('nome') or '')[:70],
                'preco_banco': r.get('preco_numero'),
                'preco_na_tela': r.get('preco'),
                'url_produto': r.get('url_produto'),
                'no_carrossel': any(c.get('item_id') == iid for c in (pg.get('cartoes') or [])),
            })
        paginas.append({
            'id': pg.get('id'),
            'slug': pg.get('slug'),
            'chave_da_loja': pg.get('chave_da_loja') or chave_por_pagina.get(pg.get('id')),
            'colhido_em': pg.get('colhido_em') or colhido_por_pagina.get(pg.get('id')),
            'itens': itens,
        })
    return paginas


def reler_a_loja(chave):
    """Os precos de HOJE daquela chave, por `item_id`. Canal (c) do docstring.

    A janela e a MESMA do coletor (`_janela_do_coletor`), e nao um numero deste
    arquivo. Pagina que falha nao mata a releitura: os itens dela ficam sem
    preco de hoje e saem como `nao_relido`, que e o veredito honesto — o
    docstring deste portao ja diz que `nao_relido` nao e aprovacao.
    """
    api = _modulo('shopee_api', SHOPEE_API)
    quantos, paginas, _ = _janela_do_coletor()
    precos = {}
    for pagina in range(1, paginas + 1):
        try:
            ofertas = api.buscar(chave, quantos=quantos, pagina=pagina)
        except Exception as e:                             # noqa: BLE001
            print('  . releitura de %r: pagina %d falhou (%s) — segue com as que '
                  'vieram, e o que faltar sai como nao_relido'
                  % (chave, pagina, type(e).__name__))
            continue
        if not ofertas:
            break
        for o in ofertas:
            iid = o.get('item_id')
            preco = o.get('preco_min')
            if iid is None or preco is None:
                continue
            precos.setdefault(int(iid), float(preco))
    return precos


# --------------------------------------------------------------------------
# O AUTOTESTE — sem rede, e ele exercita os DOIS ramos que o despacho nomeou
# --------------------------------------------------------------------------
def autoteste():
    afirmacoes, falhas = 0, []
    print('AUTOTESTE DO PORTAO DE DIVERGENCIA DE PRECO — RODAMETRIA (sem rede)')

    # RAMO 1, e e o "pronto quando" do item 2 do despacho de 02/12: a amostra que
    # contem 20998008328 com o banco em R$ 3.600,00 tem de REPROVAR. Os numeros
    # abaixo sao os MEDIDOS pela ronda de 02/12, nunca inventados.
    caso = [
        {'item_id': 20998008328, 'preco_banco': 3600.00, 'preco_loja': 2486.99},
        {'item_id': 21599581551, 'preco_banco': 3500.00, 'preco_loja': 2499.99},
        {'item_id': 58200647160, 'preco_banco': 2259.78, 'preco_loja': 2239.99},
        {'item_id': 22294726082, 'preco_banco': 1565.25, 'preco_loja': 1584.02},
        {'item_id': 58259744161, 'preco_banco': 2299.99, 'preco_loja': 2299.99},
    ]
    v = julgar(caso)
    afirmacoes += 1
    if v['aprovado']:
        falhas.append('a amostra de 02/12 com 20998008328 a R$ 3.600,00 foi APROVADA — '
                      'e e exatamente o caso que pagou este portao')
    afirmacoes += 1
    reprovados = {l['item_id'] for l in v['falhas']}
    if 20998008328 not in reprovados:
        falhas.append('20998008328 (-30,9%%) nao foi reprovado; reprovados: %r' % sorted(reprovados))
    afirmacoes += 1
    if 21599581551 not in reprovados:
        falhas.append('21599581551 (-28,6%%) nao foi reprovado')
    afirmacoes += 1
    if 58200647160 in reprovados or 22294726082 in reprovados:
        falhas.append('ruido de cupom (-0,9%% e +1,2%%) foi reprovado: o teto de %.1f%% esta baixo '
                      'demais e o portao vai reclamar todo dia (20.5)' % TETO_DIVERGENCIA)
    afirmacoes += 1
    d = divergencia(3600.00, 2486.99)
    if not (-31.0 < d < -30.8):
        falhas.append('a conta de 20998008328 deu %r e a ronda mediu -30,9%%' % round(d, 2))
    afirmacoes += 1
    d2 = divergencia(3500.00, 2499.99)
    if not (-28.7 < d2 < -28.5):
        falhas.append('a conta de 21599581551 deu %r e a ronda mediu -28,6%%' % round(d2, 2))
    print('  . ramo 1: a amostra de 02/12 REPROVA, e o ruido de cupom passa — '
          '%d reprovado(s), maior %.1f%%' % (len(v['falhas']), v['maior']['divergencia_pct']))

    # RAMO 2: o banco de HOJE, com os precos consertados, tem de APROVAR. Senao o
    # portao reprovaria o conserto que ele mesmo pediu.
    hoje = [
        {'item_id': 20998008328, 'preco_banco': 2486.99, 'preco_loja': 2486.99},
        {'item_id': 21599581551, 'preco_banco': 2499.99, 'preco_loja': 2499.99},
    ]
    v2 = julgar(hoje)
    afirmacoes += 1
    if not v2['aprovado']:
        falhas.append('a amostra recolhida de 02/12 foi REPROVADA: o portao reprova o proprio conserto')
    print('  . ramo 2: a amostra recolhida de 02/12 APROVA')

    # RAMO 3: nada relido nao e aprovacao.
    v3 = julgar([{'item_id': 1, 'preco_banco': 100.0, 'preco_loja': None}])
    afirmacoes += 1
    if v3['aprovado'] or not v3['nada_medido']:
        falhas.append('amostra com ZERO item relido saiu aprovada — portao que nao mediu '
                      'e diz APROVADO e pior que portao ausente')
    afirmacoes += 1
    if v3['linhas'][0]['veredito'] != 'nao_relido':
        falhas.append('item sem preco de loja nao saiu como `nao_relido`')
    print('  . ramo 3: amostra sem nenhum item relido NAO aprova, e o item sai `nao_relido`')

    # RAMO 4: amostra vazia tambem nao aprova.
    afirmacoes += 1
    if julgar([])['aprovado']:
        falhas.append('amostra VAZIA saiu aprovada')
    print('  . ramo 4: amostra vazia NAO aprova')

    # RAMO 5: o aviso existe e e distinto da falha.
    v5 = julgar([{'item_id': 2, 'preco_banco': 1000.0, 'preco_loja': 1070.0}])
    afirmacoes += 1
    if v5['falhas'] or not v5['avisos'] or not v5['aprovado']:
        falhas.append('7%% devia ser AVISO (>= %.1f e < %.1f) e sair aprovado'
                      % (AVISO_DIVERGENCIA, TETO_DIVERGENCIA))
    print('  . ramo 5: 7% e aviso, nao falha, e nao derruba a passada')

    # RAMO 6: a amostra sai da vitrine de verdade, e ela tem de ter item.
    afirmacoes += 1
    try:
        paginas = amostra_publicada()
        total = sum(len(p['itens']) for p in paginas)
        if total == 0:
            falhas.append('a vitrine desta ilha nao devolveu nenhum item publicado')
        else:
            sem_chave = [p['id'] for p in paginas if not p['chave_da_loja']]
            if sem_chave:
                falhas.append('pagina(s) sem `chave_da_loja`, e sem ela nao ha como reler a loja: %r'
                              % sem_chave)
            print('  . ramo 6: a vitrine serve %d item(ns) publicado(s) em %d pagina(s), '
                  'todas com chave de loja' % (total, len(paginas)))
    except (OSError, ValueError) as e:
        falhas.append('a amostra nao pode ser lida da vitrine: %s' % e)

    print()
    print('%d afirmacao(oes), %d falha(s).' % (afirmacoes, len(falhas)))
    for f in falhas:
        print('FALHA: %s' % f)
    print('REPROVADO' if falhas else 'APROVADO')
    return 1 if falhas else 0


# --------------------------------------------------------------------------
def com_rede(gravar):
    print('PORTAO DE DIVERGENCIA DE PRECO — RODAMETRIA (com rede)')
    print('  teto %.1f%% · aviso %.1f%% · canal: productOfferV2 por chave, NUNCA o link de afiliado'
          % (TETO_DIVERGENCIA, AVISO_DIVERGENCIA))
    paginas = amostra_publicada()
    todos, por_pagina = [], []
    for pg in paginas:
        chave = pg['chave_da_loja']
        if not chave:
            print('  ! %-20s sem `chave_da_loja`: nao ha como reler' % pg['id'])
            continue
        precos = reler_a_loja(chave)
        itens = []
        for it in pg['itens']:
            copia = dict(it)
            copia['preco_loja'] = precos.get(int(it['item_id']))
            itens.append(copia)
        v = julgar(itens)
        por_pagina.append((pg, v))
        todos.extend(itens)
        print('  %-20s chave %r · %d publicado(s), %d relido(s), %d nao relido(s) · '
              'maior %s · %s'
              % (pg['id'], chave, len(itens), v['relidos'], v['nao_relidos'],
                 ('%.1f%%' % v['maior']['divergencia_pct']) if v['maior'] else 'nada',
                 'REPROVA' if not v['aprovado'] else ('aviso' if v['avisos'] else 'ok')))
        for l in v['falhas']:
            print('     X  %s  banco R$ %.2f x loja R$ %.2f  = %+.1f%%  %s'
                  % (l['item_id'], l['preco_banco'], l['preco_loja'],
                     l['divergencia_pct'], l['nome']))
        for l in v['avisos']:
            print('     !  %s  banco R$ %.2f x loja R$ %.2f  = %+.1f%%  %s'
                  % (l['item_id'], l['preco_banco'], l['preco_loja'],
                     l['divergencia_pct'], l['nome']))
        _q, _pg, _de = _janela_do_coletor()
        for l in l_nao_relidos(v):
            print('     ?  %s  nao relido (saiu das %d primeiras da chave: %d x %d, %s)  %s'
                  % (l['item_id'], _q * _pg, _q, _pg, _de, l['nome']))

    geral = julgar(todos)
    banco = json.load(open(BANCO, encoding='utf-8'))
    colhido = sorted([c.get('colhido_em') for c in (banco.get('consultas') or [])
                      if c.get('colhido_em') and c.get('id') in {p['id'] for p in paginas}])
    rastro = {
        'id': 'ultima-divergencia',
        'ilha': 'rodametria',
        'publicar': False,
        'o_que_este_arquivo_e': (
            'O RASTRO do portao `conferir-divergencia-de-preco.py`, que precisa de rede. '
            'A bancada SEM rede (`teste-cadencia-de-recoleta.py`) REPROVA quando este arquivo '
            'esta ausente ou mais velho que o `colhido_em` do banco — rastro mais velho que o '
            'dado e rastro sobre outro dado. Mesma funcao que `dados/ultimo-pixel.json` cumpre '
            'para o teto da 32.5.'),
        'medido_em': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'),
        'medido_em_data': datetime.date.today().isoformat(),
        'colhido_em_do_banco': colhido[-1] if colhido else None,
        'canal': 'Open API de afiliado da Shopee, productOfferV2 por palavra-chave (nunca o link de afiliado)',
        'por_que_este_canal': (
            'Medido em 02/12/2026 nesta nuvem: a `url_produto` crua devolve 200 com 160 KB e ZERO '
            'preco (a ficha e casca de JavaScript); em Chromium desta nuvem o corpo vem vazio; e a '
            'rota `productOfferV2` por `itemId` devolve `wrong type`. A releitura por CHAVE responde, '
            'e foi validada no centavo contra a leitura humana da ronda de 02/12 nos item_id '
            '20998008328 (R$ 2.486,99) e 21599581551 (R$ 2.499,99).'),
        'teto_pct': TETO_DIVERGENCIA,
        'aviso_pct': AVISO_DIVERGENCIA,
        'de_onde_sai_o_teto': (
            'As 10 fichas medidas em 02/12/2026 se separam em dois grupos com um vazio entre eles: '
            '6 casaram no centavo, 2 deram ruido de cupom (-0,9% e +1,2%) e 2 andaram de verdade '
            '(-28,6% e -30,9%). Entre 1,2% e 28,6% nao ha nada medido, e 10% cai nesse vazio.'),
        'amostra': len(todos),
        'relidos': geral['relidos'],
        'nao_relidos': geral['nao_relidos'],
        'maior_divergencia': geral['maior'],
        'reprovados': geral['falhas'],
        'avisos': geral['avisos'],
        'veredito': 'APROVADO' if geral['aprovado'] else 'REPROVADO',
        'itens': todos and [{k: l.get(k) for k in
                             ('item_id', 'nome', 'preco_banco', 'preco_loja',
                              'divergencia_pct', 'veredito', 'no_carrossel')}
                            for l in geral['linhas']],
    }
    if gravar:
        with open(RASTRO, 'w', encoding='utf-8') as fh:
            json.dump(rastro, fh, ensure_ascii=False, indent=_recuo_do_banco())
            fh.write('\n')
        print('  rastro gravado: dados/ultima-divergencia.json')
    else:
        print('  --ensaio: o rastro NAO foi gravado')

    print()
    print('%d item(ns) publicado(s), %d relido(s), %d nao relido(s), %d reprovado(s), %d aviso(s).'
          % (len(todos), geral['relidos'], geral['nao_relidos'],
             len(geral['falhas']), len(geral['avisos'])))
    if geral['nada_medido']:
        print('FALHA: nenhum item foi relido na loja — o portao nao mediu nada, e isso nao e aprovacao.')
    for l in geral['falhas']:
        print('FALHA: %s divergiu %+.1f%% (banco R$ %.2f x loja R$ %.2f), no teto de %.1f%% ou acima. '
              'Recoletar: `python3 ferramentas/coletar-por-consulta.py --gravar` e depois '
              '`python3 ferramentas/gerar-vitrine-de-produto.py --gravar`'
              % (l['item_id'], l['divergencia_pct'], l['preco_banco'], l['preco_loja'],
                 TETO_DIVERGENCIA))
    print('REPROVADO' if not geral['aprovado'] else 'APROVADO')
    return 0 if geral['aprovado'] else 1


def l_nao_relidos(v):
    return [l for l in v['linhas'] if l['veredito'] == 'nao_relido']


def main():
    ap = argparse.ArgumentParser(add_help=True)
    ap.add_argument('--autoteste', action='store_true',
                    help='exercita os ramos do veredito SEM rede')
    ap.add_argument('--ensaio', action='store_true',
                    help='le a loja e NAO grava o rastro')
    a = ap.parse_args()
    if a.autoteste:
        return autoteste()
    return com_rede(gravar=not a.ensaio)


if __name__ == '__main__':
    sys.exit(main())
