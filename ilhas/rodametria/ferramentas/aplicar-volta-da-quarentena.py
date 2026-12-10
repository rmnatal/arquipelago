#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DEVOLVE AOS CAMPOS VIVOS O ANUNCIO CUJA CAUSA DE APOSENTADORIA MORREU — o
caminho inverso de `aplicar-aposentadoria-de-anuncio.py`, e ele e o ITEM 2 DO
DESPACHO DA LEITURA SEMANAL DE 09/12/2026.

    python3 ferramentas/aplicar-volta-da-quarentena.py --conferir
    python3 ferramentas/aplicar-volta-da-quarentena.py --pendentes
    python3 ferramentas/aplicar-volta-da-quarentena.py \\
        --consulta moto-eletrica --item 23598774355 --veredito vivo \\
        --em 2026-12-09 --instrumento "Chrome do Raphael ..." \\
        --medicao "..."                      # mostra o que mudaria
    ... mais --gravar                        # grava

O DADO QUE A JUSTIFICA, E ELA NAO NASCE ANTES DELE (31.2). O despacho NORMAL de
02/12/2026 pediu o teste de vida das DUAS fichas em quarentena da
`veiculos/moto-eletrica` e a leitura semanal de 09/12 o fechou com o desfecho
(a): **as duas estao VIVAS**, lidas no Chrome do Raphael pela `url_produto` crua
e nunca pelo link de afiliado (25.4), com a API de ficha confirmando
`item_status: normal` nas duas e zero CAPTCHA. A medicao inteira esta em
`dados/consertos.md`, nas duas linhas de 2026-12-09. Aquele mesmo despacho ja
escreveu, com todas as letras, que esta ferramenta *"nasce quando houver o dado
que o justifique, nunca antes"*.

POR QUE UMA FERRAMENTA E NAO UMA EDICAO A MAO — a 25.11 nao da escolha, e a
aritmetica explica: tirar um anuncio da quarentena mexe na lista de bloqueio, na
lista de anuncios vivos, em CINCO contas do `resumo` (`ofertas_que_servem`,
`ofertas_com_link_de_afiliado`, `ofertas_aposentadas`, `numero_proprio` e o
portao da 30.2) e na conta que fecha a soma da coleta. A mao erra calado no que
nao tocar, e a passada seguinte nao tem como saber o que a anterior fez.

O QUE ELA NAO FAZ, de proposito:

  - **nao testa vida.** O teste de vida nao e tarefa desta nuvem (25.4): quem
    mede e a ronda, no navegador do Raphael. Esta ferramenta APLICA o que foi
    medido, e por isso ela EXIGE a prosa da medicao e o instrumento na linha de
    comando em vez de inventar uma. O que ela mede por conta propria e outra
    coisa, e esta na linha seguinte.
  - **nao acredita na prosa sobre o CATALOGO.** Antes de devolver o anuncio ela
    le o par (itemId, shopId) na Open API de afiliados — `por_item()` — e exige
    que a loja o devolva HOJE. Ficha viva no navegador e anuncio no catalogo de
    afiliado sao dois fatos diferentes, e o segundo e o que decide se existe
    link para a pagina servir. O preco, o titulo, a foto e a loja vem DESSA
    leitura, nunca da prosa da quarentena: a prosa guarda o preco do dia da
    aposentadoria, que aqui tem tres semanas, e o teto de 7 dias do
    `teste-cadencia-de-recoleta.py` existe porque banco de sete dias ja produziu
    divergencia de 52,2% num cartao de topo.
  - **nao julga a familia por conta propria.** `serve`, `recusado_por`,
    `exigencias_atendidas` e `rotulo_de_potencia` saem de `julgar_oferta()` do
    coletor, que e a mesma funcao que julga a coleta inteira. Duas reguas de
    relevancia comecam iguais e so uma sobe (20.7).
  - **nao escolhe anuncio novo e nao gera pagina.** Quem decide o carrossel e
    `gerar-vitrine-de-produto.py`, e e so roda-lo depois.

A CAUSA ANTIGA NAO SE APAGA (25.4-b.3). A linha de bloqueio morre — tem de
morrer, senao a coleta seguinte recusa o anuncio por uma causa que hoje e falsa
— e nasce uma linha de HISTORIA em `anuncios_que_voltaram`, com a causa antiga
inteira dentro e a medicao de hoje do outro lado do `||`. O formato dela e
fechado e mora no coletor (`PADRAO_VOLTOU`), que e o dono do banco; o unico
leitor da lista e o laudo da coleta, que imprime uma linha quando a loja devolve
um anuncio que ja voltou uma vez — porque segunda aposentadoria pela MESMA causa
e sinal da 19.4(b), nao rotina.

A SOMA TEM DE CONTINUAR FECHANDO, E ELA E A TRAVA QUE PODE RECUSAR A VOLTA.
`ofertas_lidas` e fato da coleta do dia: ele conta o que a LOJA DEVOLVEU naquela
leitura. Um anuncio volta para `anuncios` **sem** mexer nesse numero so se ele
tiver sido lido NAQUELA coleta — e o que prova isso e
`ofertas_aposentadas_nesta_coleta`, que a aposentadoria incrementa. Se ele
estiver em zero, o anuncio nao foi lido na coleta deste bloco, a volta
quebraria a soma, e a ferramenta RECUSA pedindo a recoleta. Inverso exato da
afirmacao 3 do portao da aposentadoria.
"""

import argparse
import datetime
import importlib.util
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
BANCO = os.path.join(RAIZ, 'dados', 'anuncios-por-consulta.json')
COLETOR = os.path.join(AQUI, 'coletar-por-consulta.py')

# OS VEREDITOS QUE DEVOLVEM O ANUNCIO, e e um so. Os outros vereditos do teste
# de vida da 25.4 (`esgotado`, `nao_existe`, `nao_listado`,
# `sem_veredito_captcha`) sao exatamente as causas pelas quais ele ESTA fora: um
# deles nunca pode desaposentar, e `sem_veredito` muito menos — leitura sem
# veredito e `sem veredito`, nunca `vivo` (licao de instrumento da ronda de
# 09/12/2026, em que uma ficha lida com 3 segundos saiu sem preco e a mesma
# ficha com 6 segundos serviu R$ 2.239,99).
VEREDITO_QUE_DEVOLVE = 'vivo'


def carregar():
    with open(BANCO, encoding='utf-8') as f:
        return json.load(f)


def _coletor():
    """Importa o coletor: o formato das linhas, o julgamento e a recontagem."""
    spec = importlib.util.spec_from_file_location('coletor_por_consulta', COLETOR)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _recuo_do_banco():
    return _coletor().RECUO_DO_BANCO


def montar_linha(em, item_id, shop_id, oferta, aposentado_em, causa,
                 causa_prosa, ultima_medicao):
    """A LINHA FECHADA DA HISTORIA DA VOLTA, montada num lugar so.

    E ESTA funcao que o autoteste chama, nunca uma copia dela — a licao e a de
    18/11/2026 na irma desta ferramenta, em que a montagem da linha era a UNICA
    coisa que o portao nao exercia e um erro de precedencia de `%` derrubou o
    unico caminho que grava, com 81 afirmacoes verdes.
    """
    preco = oferta.get('preco')
    return ('VOLTOU EM %s — item %d da loja %d — %s — R$ %s, preco de %s, '
            'encurtado %s, loja "%s" — APOSENTADO EM %s PELA CAUSA (%s): %s '
            '|| ULTIMA MEDICAO: %s'
            % (em, int(item_id), int(shop_id),
               (oferta.get('titulo') or '').strip(),
               ('%.2f' % preco).replace('.', ',') if preco is not None else 'sem preco',
               oferta.get('coletado_em'),
               oferta.get('url_afiliado') or 'sem encurtado',
               oferta.get('loja'),
               aposentado_em, causa, (causa_prosa or '').strip(),
               (ultima_medicao or '').strip()))


def _partes_da_quarentena(col, linha):
    """(item_id, shop_id, em, causa, causa_prosa) lidos da linha de bloqueio.

    A CAUSA EM PROSA E RECORTADA DA PROPRIA LINHA e nunca pedida na linha de
    comando: ela "nao muda nunca" (25.4-b.3), e pedi-la ao operador e abrir a
    porta para ela ser reescrita na volta — que e exatamente o que a regra
    proibe. O recorte vai do `): ` que fecha o rotulo da causa ate o `||`.
    """
    linha = (linha or '').strip()
    m = col.PADRAO_APOSENTADO.match(linha)
    if not m:
        return None
    corpo = linha[linha.index(' — CAUSA ('):]
    prosa = corpo[corpo.index('): ') + 3:]
    prosa = prosa[:prosa.index(' || ULTIMA MEDICAO: ')]
    return (int(m.group('item')), int(m.group('loja')), m.group('em'),
            m.group('causa'), prosa)


def achar_quarentena(col, bloco, item_id):
    """(indice, partes) da linha de bloqueio deste item, ou (None, None)."""
    for i, linha in enumerate(col.aposentados_de(bloco)):
        partes = _partes_da_quarentena(col, linha)
        if partes and partes[0] == int(item_id):
            return i, partes
    return None, None


def ler_no_catalogo(col, item_id, shop_id, familia, chave, degrau):
    """O anuncio como a Open API o serve HOJE, julgado pela regua do coletor.

    Devolve (registro, erro). `registro` e None quando o catalogo de afiliado
    nao devolve mais o par (itemId, shopId) — e isso NAO e falha: e o veredito
    de que nao existe link para a pagina servir.
    """
    api = col.shopee()
    try:
        achados = api.por_item(item_id, shop_id)
    except Exception as erro:                              # noqa: BLE001
        return None, 'a Open API nao respondeu: %s: %s' % (type(erro).__name__, erro)
    if not achados:
        return None, ('o catalogo de afiliado nao devolve mais o item %d da loja %d. '
                      'Ficha viva no navegador e anuncio no catalogo sao dois fatos '
                      'diferentes, e sem o segundo nao ha link para a pagina servir.'
                      % (int(item_id), int(shop_id)))
    registro = col.julgar_oferta(achados[0], familia, chave, degrau)
    registro['url_bruto_da_imagem'] = achados[0].get('imagem_url')
    return registro, None


def vestir_registro(col, registro, sub_id_2, com_link=True):
    """A foto e o link, pelos mesmos caminhos da coleta (20.7)."""
    if registro['serve']:
        dim, erro = col.medir_foto(registro.get('url_bruto_da_imagem'))
        if dim:
            registro['imagem'] = {
                'url': registro['url_bruto_da_imagem'],
                'largura': dim[0], 'altura': dim[1],
                'alt': col.rel.nome_do_anuncio(registro['titulo']),
                'fonte': 'anuncio-shopee',
                'coletado_em': col.HOJE,
                'como_a_dimensao_foi_medida': 'cabecalho do arquivo na CDN, nunca digitada',
            }
            registro['motivo_sem_imagem'] = None
        else:
            registro['imagem'] = None
            registro['motivo_sem_imagem'] = erro
    else:
        registro['imagem'] = None
        registro['motivo_sem_imagem'] = ('anuncio recusado: foto nao e medida para '
                                         'quem nao serve')
    registro.pop('url_bruto_da_imagem', None)

    if com_link and registro['serve'] and registro.get('url_produto'):
        api = col.shopee()
        try:
            registro['url_afiliado'] = api.encurtar(registro['url_produto'],
                                                    col.SUB_ID_1, sub_id_2)
            registro['sub_id_2'] = sub_id_2
            registro['url_afiliado_gerada_em'] = col.HOJE
            registro['motivo_sem_link'] = None
        except Exception as e:                             # noqa: BLE001
            registro['motivo_sem_link'] = 'encurtamento falhou: %s' % type(e).__name__
    elif not registro['serve']:
        registro['motivo_sem_link'] = ('anuncio recusado: link nao e gerado para '
                                       'quem nao serve')
    return registro


# ---------------------------------------------------------------------------
# `--pendentes`: quem esta na quarentena e o que falta para decidir
# ---------------------------------------------------------------------------
def pendentes():
    banco = carregar()
    col = _coletor()
    print('A QUARENTENA DESTA ILHA, bloco por bloco (sem rede)\n')
    total = 0
    for bloco in banco['consultas']:
        linhas = col.aposentados_de(bloco)
        voltaram = col.ids_que_voltaram(bloco)
        print('%-28s %d na quarentena · %d na historia de volta'
              % (bloco['id'], len(linhas), len(voltaram)))
        nesta = int(bloco['resumo'].get('ofertas_aposentadas_nesta_coleta') or 0)
        for linha in linhas:
            partes = _partes_da_quarentena(col, linha)
            if not partes:
                print('   ! linha fora do formato fechado: %r' % linha[:90])
                continue
            item_id, shop_id, em, causa, _ = partes
            total += 1
            print('   %-14d loja %-12d aposentado em %s pela causa %r'
                  % (item_id, shop_id, em, causa))
        if linhas:
            print('     (ofertas_aposentadas_nesta_coleta = %d — a volta exige que ele '
                  'seja maior que zero)' % nesta)
    print('\n%d anuncio(s) em quarentena. Quem decide se um deles volta e o TESTE '
          'DE VIDA da ronda (25.4), nunca esta nuvem.' % total)
    return 0


# ---------------------------------------------------------------------------
# `--conferir`: sem rede, prova o que a volta promete
# ---------------------------------------------------------------------------
def conferir():
    if not os.path.exists(BANCO):
        print('REPROVADO: %s nao existe' % os.path.basename(BANCO))
        return 1
    banco = carregar()
    col = _coletor()
    falhas, afirmacoes, observacoes = [], 0, []

    for bloco in banco['consultas']:
        bid = bloco['id']
        quarentena = col.ids_em_quarentena(bloco)
        historia = col.ids_que_voltaram(bloco)

        # 1. O FORMATO DA LINHA DE HISTORIA E FECHADO, porque o laudo da coleta
        #    o le para nomear a causa antiga.
        for linha in col.voltaram_de(bloco):
            afirmacoes += 1
            if not col.PADRAO_VOLTOU.match((linha or '').strip()):
                falhas.append('%s: linha de volta fora do formato fechado (VOLTOU EM '
                              '<aaaa-mm-dd> — item <id> da loja <id> — ... APOSENTADO EM '
                              '<aaaa-mm-dd> PELA CAUSA (<causa>): ... || ULTIMA MEDICAO: '
                              '...): %r' % (bid, (linha or '')[:120]))

        # 2. A CAUSA DA HISTORIA TEM DE SER UMA DAS DECLARADAS. Causa que nao
        #    esta no mapa do coletor nao tem frase de leitor, e a linha de
        #    historia e justamente a que guarda a causa depois de a de bloqueio
        #    morrer: rotulo invalido aqui apaga a causa de vez.
        for item_id, linha in sorted(historia.items()):
            m = col.PADRAO_VOLTOU.match(linha.strip())
            afirmacoes += 1
            if m.group('causa') not in col.CAUSAS_DE_APOSENTADORIA:
                falhas.append('%s: a historia do item %d guarda a causa %r, que nao esta '
                              'em CAUSAS_DE_APOSENTADORIA' % (bid, item_id, m.group('causa')))
            # 3. A VOLTA E POSTERIOR A APOSENTADORIA. Data invertida e prosa
            #    montada de cabeca, nao medicao.
            afirmacoes += 1
            if m.group('em') < m.group('aposentado_em'):
                falhas.append('%s: o item %d voltou em %s e foi aposentado em %s — a volta '
                              'nao pode ser anterior a causa' % (bid, item_id, m.group('em'),
                                                                 m.group('aposentado_em')))

        # 4. A VOLTA NAO SE APLICA DUAS VEZES. Rodar a ferramenta de novo sobre
        #    o mesmo item nao encontra linha de bloqueio e para — mas duas
        #    linhas de historia com o MESMO id e a MESMA data seriam duas
        #    declaracoes do mesmo fato (20.7), e a segunda e a que ninguem le.
        datas = {}
        for item_id, linha in sorted(historia.items()):
            m = col.PADRAO_VOLTOU.match(linha.strip())
            chave_dupla = (item_id, m.group('em'))
            afirmacoes += 1
            if chave_dupla in datas:
                falhas.append('%s: o item %d tem DUAS linhas de volta com a data %s'
                              % (bid, item_id, m.group('em')))
            datas[chave_dupla] = True

        # E O TERCEIRO ESTADO, QUE E LEGITIMO E SO PRECISA SER DITO EM VOZ ALTA:
        # id na historia, fora dos anuncios vivos e fora da quarentena. Ele
        # significa que a chave desta pagina deixou de devolver o anuncio — a
        # saida e do CATALOGO DA CHAVE, nao da vida do anuncio, e as duas coisas
        # se confundem com facilidade. Isto NAO e falha: portao que reprova a
        # coisa certa pelo motivo errado e o caminho mais curto para alguem
        # ignora-lo (20.5). Quem o produz e a recoleta, que imprime a mesma
        # leitura na hora em que ela acontece.
        vivos = {int(a.get('item_id') or 0) for a in bloco['anuncios']}
        for item_id in sorted(historia):
            if item_id not in vivos and item_id not in quarentena:
                observacoes.append('%s: o item %d voltou da quarentena e a chave desta '
                                   'pagina nao o devolve na coleta atual — ele esta vivo e '
                                   'fora do catalogo da chave, nao morto' % (bid, item_id))

        # 5. A SOMA DA COLETA CONTINUA FECHANDO depois da volta. E a mesma
        #    invariante da afirmacao 3 do portao da aposentadoria, cobrada aqui
        #    porque esta ferramenta mexe nos DOIS lados dela.
        r = bloco['resumo']
        nesta = int(r.get('ofertas_aposentadas_nesta_coleta') or 0)
        afirmacoes += 1
        if int(r['ofertas_lidas']) != len(bloco['anuncios']) + nesta:
            falhas.append('%s: ofertas_lidas %d nao fecha com %d anuncio(s) + %d '
                          'aposentado(s) desta coleta' % (bid, r['ofertas_lidas'],
                                                          len(bloco['anuncios']), nesta))
        afirmacoes += 1
        if nesta > len(col.aposentados_de(bloco)):
            falhas.append('%s: ofertas_aposentadas_nesta_coleta %d e maior que a '
                          'quarentena inteira (%d): a volta tem de descer o primeiro'
                          % (bid, nesta, len(col.aposentados_de(bloco))))

        # 6. O `resumo` REFAZ sobre quem esta vivo AGORA — a vaga do cartao, a
        #    faixa e a mediana. Volta que nao refaz publica uma faixa que nao
        #    inclui o anuncio que voltou.
        num, motivo = col.numero_proprio(r.get('numero_proprio_pedido'), bloco['anuncios'])
        afirmacoes += 1
        if num != r.get('numero_proprio'):
            falhas.append('%s: numero_proprio gravado %r nao refaz sobre quem esta vivo: %r'
                          % (bid, r.get('numero_proprio'), num))

    # ------------------------------------------------------------------
    # O MUNDO FABRICADO: a LINHA E MONTADA aqui dentro, e e o unico lugar do
    # portao que a monta. Ver o comentario de `montar_linha`.
    # ------------------------------------------------------------------
    areia_oferta = {
        'titulo': '  Scooter Moto Eletrica 1000w Adulto Sem Cnh Bluetooth Re  ',
        'preco': 15000.0, 'coletado_em': '2026-12-10',
        'url_afiliado': 'https://s.shopee.com.br/XXXXXXXXXX', 'loja': 'LOJA DA AREIA',
    }
    afirmacoes += 1
    try:
        montada = montar_linha('2026-12-10', 23598774355, 1329464417, areia_oferta,
                               '2026-11-16', 'produto-nao-existe',
                               'a ficha abre e a Shopee serve "O produto nao existe"',
                               'lida em 09/12/2026 no Chrome do Raphael: item_status normal')
    except Exception as erro:                              # noqa: BLE001
        montada = None
        falhas.append('montar_linha morreu antes de devolver cadeia: %s: %s'
                      % (type(erro).__name__, erro))
    if montada is not None:
        afirmacoes += 1
        if not col.PADRAO_VOLTOU.match(montada):
            falhas.append('a linha MONTADA nao casa com PADRAO_VOLTOU, que e o regex que '
                          'o laudo da coleta le: %r' % (montada[:160],))
        afirmacoes += 1
        if col.ids_que_voltaram({'anuncios_que_voltaram': [montada]}).get(23598774355) \
                != montada:
            falhas.append('o coletor nao acha o id na linha de volta montada: historia '
                          'que o dono do banco nao le e rastro, nao mecanismo')
        # A LINHA DE VOLTA NAO PODE SER LIDA COMO BLOQUEIO. Se ela casasse com
        # `PADRAO_APOSENTADO`, o anuncio que acabou de voltar seria recusado
        # pela coleta seguinte — a volta se desfaria calada, que e a 25.11 com o
        # sinal invertido.
        afirmacoes += 1
        if col.ids_em_quarentena({'anuncios_aposentados': [montada]}):
            falhas.append('a linha de VOLTA foi lida como linha de BLOQUEIO: o anuncio que '
                          'voltou seria recusado na coleta seguinte, em silencio')
        # A CAUSA ANTIGA CONTINUA LEGIVEL NA LINHA (25.4-b.3): o rotulo e a
        # prosa. Linha que perde a causa transforma a volta em amnesia.
        afirmacoes += 1
        if 'O produto nao existe' not in montada:
            falhas.append('a prosa da CAUSA antiga nao sobreviveu a montagem da linha de '
                          'volta: a causa nao muda nunca (25.4-b.3)')

        # A REGUA VELHA OBRIGADA A DISCORDAR (20.8): antes de 10/12/2026 a volta
        # da quarentena so existia como "apagar a linha", e apagar nao deixa
        # causa nenhuma. O mundo de cima prova o formato; este prova que o
        # desfecho antigo REPROVA.
        afirmacoes += 1
        apagada = {'anuncios_aposentados': [], 'anuncios_que_voltaram': [],
                   'anuncios': [{'item_id': 23598774355}]}
        if col.ids_que_voltaram(apagada):
            falhas.append('o mundo da regua VELHA (linha apagada) devolveu historia: se '
                          'ele passa, este autoteste nao mede o conserto de 10/12/2026')

    # A PROSA DA CAUSA E RECORTADA DA LINHA DE BLOQUEIO, nunca redigitada: o
    # recorte tem de devolver exatamente o que entrou.
    afirmacoes += 1
    try:
        irma = importlib.util.spec_from_file_location(
            'aposentar', os.path.join(AQUI, 'aplicar-aposentadoria-de-anuncio.py'))
        mod_irma = importlib.util.module_from_spec(irma)
        irma.loader.exec_module(mod_irma)
        bloqueio = mod_irma.montar_linha(
            '2026-11-16',
            {'item_id': 23598774355, 'shop_id': 1329464417,
             'titulo': 'Scooter Moto Eletrica 1000w', 'preco': 15000.0,
             'coletado_em': '2026-11-16', 'degrau_da_escada': 1,
             'url_afiliado': 'https://s.shopee.com.br/YYYY', 'loja': 'GTRBSHOP'},
            'produto-nao-existe', 'a ficha abre e a Shopee serve "O produto nao existe"',
            'duas leituras em 16/11')
        partes = _partes_da_quarentena(col, bloqueio)
        if partes != (23598774355, 1329464417, '2026-11-16', 'produto-nao-existe',
                      'a ficha abre e a Shopee serve "O produto nao existe"'):
            falhas.append('o recorte da causa nao devolve o que a irma escreveu: %r' % (partes,))
    except Exception as erro:                              # noqa: BLE001
        falhas.append('o recorte da causa morreu sobre a linha da irma: %s: %s'
                      % (type(erro).__name__, erro))

    for o in observacoes:
        print('  . ' + o)
    for f in falhas:
        print('FALHA: ' + f)
    print('\n%d afirmacao(oes), %d falha(s), %d observacao(oes).'
          % (afirmacoes, len(falhas), len(observacoes)))
    print('APROVADO' if not falhas else 'REPROVADO')
    return 1 if falhas else 0


# ---------------------------------------------------------------------------
def devolver(args):
    banco = carregar()
    col = _coletor()

    bloco = None
    for b in banco['consultas']:
        if b['id'] == args.consulta:
            bloco = b
    if bloco is None:
        print('REPROVADO: consulta %r nao esta no banco (%s)'
              % (args.consulta, ', '.join(b['id'] for b in banco['consultas'])))
        return 1

    if args.veredito != VEREDITO_QUE_DEVOLVE:
        print('REPROVADO: veredito %r nao devolve anuncio. Os outros vereditos do teste '
              'de vida da 25.4 sao as CAUSAS pelas quais ele esta fora, e `sem veredito` '
              'nao e `vivo`.' % args.veredito)
        return 1

    i, partes = achar_quarentena(col, bloco, args.item)
    if i is None:
        if int(args.item) in {int(a.get('item_id') or 0) for a in bloco['anuncios']}:
            print('nada a fazer: o item %d JA esta nos anuncios vivos de %s'
                  % (args.item, args.consulta))
            return 0
        print('REPROVADO: nenhuma linha de quarentena de %s menciona o item %d'
              % (args.consulta, args.item))
        return 1
    item_id, shop_id, aposentado_em, causa, causa_prosa = partes

    r = bloco['resumo']
    nesta = int(r.get('ofertas_aposentadas_nesta_coleta') or 0)
    if nesta < 1:
        print('REPROVADO: `ofertas_aposentadas_nesta_coleta` esta em %d, logo o item %d '
              'NAO foi lido na coleta deste bloco (colhida em %s) e devolve-lo quebraria '
              'a soma `ofertas_lidas == anuncios + aposentados desta coleta`. Recolha '
              'primeiro: python3 ferramentas/coletar-por-consulta.py --gravar --so %s'
              % (nesta, item_id, bloco.get('colhido_em'), args.consulta))
        return 1

    declaracao = col.declaracao()
    decl = [c for c in declaracao['consultas'] if c['id'] == args.consulta]
    if not decl:
        print('REPROVADO: a consulta %r nao esta declarada em consultas-de-produto.json'
              % args.consulta)
        return 1
    decl = decl[0]

    chave = bloco.get('chave_escolhida') or decl['escada_de_chaves'][0]['chave']
    degrau = bloco.get('degrau_escolhido') or decl['escada_de_chaves'][0]['degrau']

    print('LENDO O CATALOGO DE AFILIADO para o item %d da loja %d (a prosa da '
          'quarentena nao serve de preco: ela e de %s)' % (item_id, shop_id, aposentado_em))
    registro, erro = ler_no_catalogo(col, item_id, shop_id, decl['familia'], chave, degrau)
    if registro is None:
        print('REPROVADO: %s' % erro)
        print('  A quarentena NAO foi tocada: anuncio que a loja nao devolve nao volta '
              'para campo vivo, e a causa de hoje e outra — ela vira ULTIMA MEDICAO na '
              'linha de bloqueio, por `--rotular` da irma ou pela proxima leitura.')
        return 1

    sub2 = col.sub_id_2_de(args.consulta)
    # O ENSAIO NAO CHAMA O ENCURTADOR, e isto nao e economia de chamada: link de
    # afiliado gerado e um objeto que passa a existir na conta do Raphael, e a
    # 25.8 trata geracao de link como coisa contada, nao como efeito colateral de
    # um `--help`. Ensaio imprime o motivo no lugar do link e diz que ele nasce
    # no `--gravar`.
    registro = vestir_registro(col, registro, sub2,
                               com_link=(not args.sem_link) and args.gravar)
    if not args.gravar and not args.sem_link:
        registro['motivo_sem_link'] = ('ensaio: o encurtador nao e chamado sem --gravar '
                                       '(25.8 — link gerado e objeto que passa a existir)')

    # O TESTE DE VIDA MEDIDO PELA RONDA VIAJA COM O ANUNCIO (a mesma forma que
    # `aplicar-vida-de-anuncio.py` grava), senao a volta apaga a leitura que a
    # justificou e a fila do teste de vida pede a ficha de novo amanha.
    registro['vida_lida_em'] = args.em
    registro['vida_veredito'] = args.veredito
    registro['vida_lida_por'] = args.instrumento.strip()

    linha_de_volta = montar_linha(col.HOJE, item_id, shop_id, registro, aposentado_em,
                                  causa, causa_prosa, args.medicao)
    if not col.PADRAO_VOLTOU.match(linha_de_volta):
        print('REPROVADO: a linha de historia montada nao casa com o formato fechado. '
              'Nenhuma troca feita.')
        print(linha_de_volta)
        return 1

    # AS TROCAS, TODAS IMPRESSAS (secao 8).
    print('\nDEVOLVENDO o item %d a consulta %s:' % (item_id, args.consulta))
    print('  - sai da LISTA DE BLOQUEIO a linha de %s, causa %r' % (aposentado_em, causa))
    print('  + entra na lista `anuncios`: %s' % (registro['titulo'] or '')[:70])
    print('      preco lido HOJE na Open API: R$ %s (a prosa da quarentena dizia o preco '
          'de %s)' % (registro.get('preco'), aposentado_em))
    print('      serve: %s%s' % (registro['serve'],
                                 '' if registro['serve']
                                 else ' — recusado_por %r (%s)' % (registro['recusado_por'],
                                                                   registro['exigencia_que_faltou'])))
    print('      link de afiliado: %s' % (registro.get('url_afiliado')
                                          or '(nenhum) %s' % registro.get('motivo_sem_link')))
    print('      foto: %s' % ('%dx%d' % (registro['imagem']['largura'],
                                         registro['imagem']['altura'])
                              if registro.get('imagem') else registro.get('motivo_sem_imagem')))
    print('  + entra na HISTORIA `anuncios_que_voltaram` (a causa antiga nao se apaga):')
    print('      %s' % linha_de_volta)

    bloco['anuncios_aposentados'] = [l for k, l in enumerate(col.aposentados_de(bloco))
                                     if k != i]
    bloco['anuncios_que_voltaram'] = col.voltaram_de(bloco) + [linha_de_volta]
    bloco['anuncios'] = bloco['anuncios'] + [registro]
    r['ofertas_aposentadas_nesta_coleta'] = nesta - 1

    antes = {k: r.get(k) for k in ('ofertas_que_servem', 'ofertas_com_link_de_afiliado',
                                   'ofertas_aposentadas', 'numero_proprio',
                                   'motivo_sem_numero_proprio',
                                   'contagem_de_rotulo_de_potencia',
                                   'abre_o_portao_da_30_2')}
    col.recontar_resumo(bloco)
    for campo, valor in sorted(antes.items()):
        if valor != r.get(campo):
            print('  - %s: %r -> %r' % (campo, valor, r.get(campo)))
    print('  - ofertas_aposentadas_nesta_coleta: %d -> %d (ele foi lido naquela coleta)'
          % (nesta, nesta - 1))
    print('  - `ofertas_lidas` e `ofertas_recusadas` NAO mudam: sao fato da coleta de %s.'
          % bloco.get('colhido_em'))

    if not args.gravar:
        print('\nnada gravado (rode outra vez com --gravar).')
        return 0

    with open(BANCO, 'w', encoding='utf-8') as f:
        json.dump(banco, f, ensure_ascii=False, indent=_recuo_do_banco())
        f.write('\n')
    print('\ngravado em %s' % os.path.relpath(BANCO, RAIZ))
    print('AGORA RODE: python3 ferramentas/gerar-vitrine-de-produto.py --gravar')
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--conferir', action='store_true', help='portao, sem rede')
    p.add_argument('--pendentes', action='store_true',
                   help='imprime a quarentena de cada bloco, sem rede')
    p.add_argument('--consulta')
    p.add_argument('--item', type=int)
    p.add_argument('--veredito', choices=('vivo', 'esgotado', 'nao_existe',
                                          'nao_listado', 'sem_veredito_captcha'))
    p.add_argument('--em', help='data do teste de vida, aaaa-mm-dd')
    p.add_argument('--instrumento', help='com que instrumento a vida foi medida (25.4)')
    p.add_argument('--medicao', help='a ULTIMA MEDICAO, em prosa (25.4-b.3)')
    p.add_argument('--sem-link', action='store_true',
                   help='nao chama o encurtador (o link fica como motivo)')
    p.add_argument('--gravar', action='store_true')
    a = p.parse_args()

    if a.conferir:
        return conferir()
    if a.pendentes:
        return pendentes()

    faltando = [n for n in ('consulta', 'item', 'veredito', 'em', 'instrumento', 'medicao')
                if getattr(a, n) in (None, '')]
    if faltando:
        print('REPROVADO: falta %s (ou use --conferir / --pendentes)'
              % ', '.join('--' + x.replace('_', '-') for x in faltando))
        return 1
    if not re.match(r'^\d{4}-\d{2}-\d{2}$', a.em or ''):
        print('REPROVADO: --em tem de ser aaaa-mm-dd')
        return 1
    if a.em > datetime.date.today().isoformat():
        print('REPROVADO: --em %s esta no futuro' % a.em)
        return 1
    return devolver(a)


if __name__ == '__main__':
    sys.exit(main())
