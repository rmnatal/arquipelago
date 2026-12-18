#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A recoleta pode apagar um veredito de teste de vida em silencio? (sem rede)

    python3 ferramentas/teste-vida-na-recoleta.py

POR QUE ELE EXISTE, e o numero que o pagou
------------------------------------------
Item 1 (ALTA) do despacho da ronda de 18/12/2026. Contado nos commits, registro a
registro: o banco de `255e683` (11/12) tinha **39** vereditos de teste de vida e o
de `658b0d6` (17/12, *"recoleta das tres consultas"*) tem **36**. **Tres sumiram e
nenhum entrou**, com nome:

    22994639601   vivo, lido em 2026-12-09   (patinete)
    40580407306   vivo, lido em 2026-12-11   (patinete)
    58259744161   vivo, lido em 2026-12-09   (bicicleta)

E A CAUSA NAO E A QUE O DESPACHO SUPOS, e isto esta medido antes de qualquer
conserto: `vida_atravessa` preserva por `item_id` desde 10/12/2026 e **preservou**.
Os tres nao estavam no bloco novo PARA receber nada — a chave deixou de os
devolver (15 saidas e 15 entradas na `patinete-eletrico`, 6 e 6 na
`bicicleta-eletrica`). O veredito foi embora **com o anuncio**, e carrega-lo seria
publicar vida de quem saiu do catalogo.

**O QUE ERA DEFEITO ENTAO: O SILENCIO.** A perda nao aparecia em numero nenhum.
`--pendentes` conta a FILA (`FALTAM 50 de 86`), e fila que cresce porque o banco
cresceu e fila que cresce porque um veredito foi APAGADO sao a mesma linha. E o
que se perde em cada uma dessas linhas e a janela mais cara desta ilha: leitura de
ficha no navegador do Raphael, pela 25.4, que esta nuvem nao sabe refazer.

O QUE ELE COBRA, em quatro mundos fabricados e uma leitura do arquivo de verdade
--------------------------------------------------------------------------------
  1. O veredito ATRAVESSA para quem a chave devolveu de novo (o conserto de 10/12
     continua de pe — portao novo que nao vigia o conserto velho deixa ele cair).
  2. Quem a chave NAO devolveu sai NOMEADO no stdout e CONTADO no campo
     `vereditos_perdidos_na_recoleta`, com veredito, data e titulo.
  3. A quarentena conta na MESMA conta: anuncio que a loja devolveu e a quarentena
     recusou tambem perde o veredito, e pela mesma consequencia — ele sai dos
     `anuncios` e nenhuma pagina o serve.
  4. Recoleta sem perda escreve `quantos: 0` COM a data (medicao), e bloco sem
     bloco antigo NAO ganha o campo (ausencia e NAO SABIDO, nunca zero).
  5. As duas contas de idade do item 2 do mesmo despacho: a leitura mais velha que
     ainda conta como veredito, e quantos vereditos sao mais velhos que a coleta
     do proprio anuncio — com `nao_sabido` fora da conta dos velhos.
  6. No arquivo DE VERDADE: `quantos` igual ao tamanho da lista (numero que nao
     sai da lista e numero sem procedencia, 23.4) e `em` igual ao `colhido_em` do
     bloco — a conta da perda pertence a recoleta que a produziu.

ELE MORDE? TRES MUTACOES, com o conserto desfeito numa COPIA do modulo
----------------------------------------------------------------------
  (a) `vida_atravessa` virando no-op  -> a afirmacao 1 tem de REPROVAR;
  (b) `vereditos_que_sumiram` devolvendo []  -> as afirmacoes 2 e 3 tem de REPROVAR;
  (c) `quantos` como constante 0 com a lista cheia  -> a afirmacao 6 tem de REPROVAR.
Portao que nao morde e verde que ocupa o lugar de uma medicao.
"""
import importlib.util
import io
import json
import os
import sys
from contextlib import redirect_stdout

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
BANCO = os.path.join(RAIZ, 'dados', 'anuncios-por-consulta.json')

afirmacoes = 0
falhas = []


def afirma(cond, texto, detalhe=''):
    global afirmacoes
    afirmacoes += 1
    if cond:
        print('  ok   %s' % texto)
    else:
        falhas.append('%s%s' % (texto, ('\n         ' + detalhe) if detalhe else ''))
        print('  FALHA %s%s' % (texto, ('\n         ' + detalhe) if detalhe else ''))


def carregar(nome, caminho):
    spec = importlib.util.spec_from_file_location(nome, caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def anuncio(item_id, **extra):
    a = {'item_id': item_id, 'shop_id': 1000 + item_id, 'serve': True,
         'titulo': 'Fabricado pelo portao %d' % item_id, 'preco': '1599.99',
         'url_afiliado': 'https://s.shopee.com.br/9zzNAOABRIR', 'url_produto': 'p',
         'vendas': 0, 'imagem': None, 'rotulo_de_potencia': 'watt_sem_rotulo',
         'recusado_por': None, 'nota': None, 'loja': 'LOJA',
         'coletado_em': '2026-12-18'}
    a.update(extra)
    return a


def com_vida(item_id, lida_em='2026-12-09', veredito='vivo', **extra):
    return anuncio(item_id, vida_lida_em=lida_em, vida_veredito=veredito,
                   vida_lida_por='portao', **extra)


def bloco(anuncios, **extra):
    b = {'id': 'x', 'consulta': 'x', 'chave_escolhida': 'k', 'degrau_escolhido': 1,
         'anuncios': list(anuncios), 'resumo': {}, 'escada_medida': []}
    b.update(extra)
    return b


LINHA_DE_QUARENTENA = (
    'APOSENTADO EM 2026-11-10 — item 555 da loja 1555 — Patinete de mentira — '
    'R$ 100,00, preco de 2026-11-01, degrau 1 da escada de chaves, encurtado '
    'https://s.shopee.com.br/9zzNAOABRIR, loja "LOJA" — CAUSA (esgotado): fabricada pelo '
    'portao || ULTIMA MEDICAO: fabricada pelo portao')


def mundos(col):
    """Roda os quatro mundos fabricados e devolve o que cada um produziu.

    Uma funcao so, para a mutacao exercitar EXATAMENTE o mesmo caminho que a
    medicao limpa — portao cuja mutacao roda outro codigo nao morde nada.
    """
    out = {}

    # MUNDO 1 — a chave devolveu dois dos quatro.
    velho = bloco([com_vida(11), com_vida(22, lida_em='2026-12-11'),
                   com_vida(33), com_vida(44)])
    novo = bloco([anuncio(11), anuncio(22), anuncio(99)])
    saida = io.StringIO()
    with redirect_stdout(saida):
        col.atravessar_a_coleta(novo, velho)
    out['saida'] = saida.getvalue()
    out['novo'] = novo

    # MUNDO 2 — a quarentena recusa um anuncio que TINHA veredito.
    velho_q = bloco([com_vida(555)], anuncios_aposentados=[LINHA_DE_QUARENTENA])
    novo_q = bloco([anuncio(555), anuncio(10)])
    saida_q = io.StringIO()
    with redirect_stdout(saida_q):
        col.atravessar_a_coleta(novo_q, velho_q)
    out['saida_q'] = saida_q.getvalue()
    out['novo_q'] = novo_q

    # MUNDO 3 — recoleta sem perda nenhuma.
    velho_z = bloco([com_vida(11)])
    novo_z = bloco([anuncio(11)])
    with redirect_stdout(io.StringIO()):
        col.atravessar_a_coleta(novo_z, velho_z)
    out['novo_z'] = novo_z

    # MUNDO 4 — nao havia bloco antigo com anuncio.
    novo_v = bloco([anuncio(11)])
    with redirect_stdout(io.StringIO()):
        col.atravessar_a_coleta(novo_v, {})
    out['novo_v'] = novo_v
    return out


def conferir_mundos(col, afirma):
    m = mundos(col)
    novo = m['novo']

    # 1. O CONSERTO DE 10/12 CONTINUA DE PE.
    vivos = {int(a['item_id']): a for a in novo['anuncios']}
    afirma(vivos.get(11, {}).get('vida_veredito') == 'vivo'
           and vivos.get(22, {}).get('vida_lida_em') == '2026-12-11',
           'o veredito ATRAVESSA para quem a chave devolveu de novo (conserto de 10/12)',
           'o que ficou: %r' % ({i: a.get('vida_veredito') for i, a in vivos.items()},))
    afirma(vivos.get(99, {}).get('vida_veredito') is None,
           'anuncio novo nao herda veredito de ninguem')

    # 2. A PERDA E CONTADA E NOMEADA.
    campo = novo.get('vereditos_perdidos_na_recoleta') or {}
    perdidos = {str(a.get('item_id')) for a in campo.get('anuncios') or []}
    afirma(campo.get('quantos') == 2 and perdidos == {'33', '44'},
           'os dois que a chave NAO devolveu sao CONTADOS no campo da recoleta',
           'campo: %r' % ({'quantos': campo.get('quantos'), 'ids': sorted(perdidos)},))
    um = next((a for a in campo.get('anuncios') or []
               if str(a.get('item_id')) == '33'), {})
    afirma(um.get('vida_veredito') == 'vivo' and um.get('vida_lida_em') == '2026-12-09'
           and um.get('titulo') and um.get('saiu_na_recoleta_de'),
           'cada perdido guarda veredito, data, titulo e a recoleta em que saiu',
           'o que ficou: %r' % (um,))
    afirma('VEREDITO PERDIDO NA RECOLETA' in m['saida']
           and '33' in m['saida'] and '44' in m['saida'],
           'a perda sai NOMEADA no stdout da coleta (20.8: perda calada e omissao)',
           'stdout: %r' % (m['saida'][-300:],))

    # 3. A QUARENTENA CONTA NA MESMA CONTA.
    campo_q = m['novo_q'].get('vereditos_perdidos_na_recoleta') or {}
    ids_q = {str(a.get('item_id')) for a in campo_q.get('anuncios') or []}
    afirma(campo_q.get('quantos') == 1 and ids_q == {'555'},
           'anuncio com veredito recusado pela QUARENTENA tambem conta como perda',
           'campo: %r' % ({'quantos': campo_q.get('quantos'), 'ids': sorted(ids_q)},))

    # 4. ZERO MEDIDO E AUSENCIA NAO SABIDA SAO COISAS DIFERENTES.
    campo_z = m['novo_z'].get('vereditos_perdidos_na_recoleta') or {}
    afirma(campo_z.get('quantos') == 0 and campo_z.get('em'),
           'recoleta sem perda escreve `quantos: 0` COM a data — isso e medicao',
           'campo: %r' % (campo_z,))
    afirma('vereditos_perdidos_na_recoleta' not in m['novo_v'],
           'bloco sem bloco antigo NAO ganha o campo (ausencia e NAO SABIDO, nunca zero)',
           'campo: %r' % (m['novo_v'].get('vereditos_perdidos_na_recoleta'),))
    return m


def conferir_contas(vida, afirma):
    """As duas contas de idade do item 2, em mundo fabricado."""
    banco = {'consultas': [
        {'id': 'a', 'colhido_em': '2026-12-17', 'anuncios': [
            com_vida(11, lida_em='2026-12-09'),                       # velho
            com_vida(22, lida_em='2026-12-18', coletado_em='2026-12-17'),  # responde
            com_vida(33, lida_em='2026-12-01', veredito='sem_veredito_captcha'),  # nao conta
            com_vida(44, lida_em='2026-12-05', coletado_em=None),      # nao sabido
            anuncio(55),                                               # sem leitura
        ]},
    ]}
    # o anuncio 44 nao tem `coletado_em`, e o bloco tem — a regra manda cair para
    # o bloco; para exercitar o NAO SABIDO, um bloco sem nenhuma das duas datas.
    banco['consultas'].append({'id': 'b', 'anuncios': [com_vida(66, lida_em='2026-12-02',
                                                               coletado_em=None)]})
    idade = vida.idade_dos_vereditos(banco)
    afirma(idade['quantos'] == 4,
           'so entram na conta os publicados com veredito que CONTA como teste (fora do CAPTCHA)',
           'quantos: %r' % (idade['quantos'],))
    afirma((idade['mais_velho'] or {}).get('vida_lida_em') == '2026-12-02',
           'a leitura mais velha que ainda conta como veredito sai com item e consulta',
           'mais_velho: %r' % (idade['mais_velho'],))
    velhos = {str(i['item_id']) for i in idade['velhos']}
    afirma(velhos == {'11', '44'},
           'mais velhos que a coleta do proprio anuncio: so quem tem as duas datas e e anterior',
           'velhos: %r' % (sorted(velhos),))
    nao_sabido = {str(i['item_id']) for i in idade['nao_sabido']}
    afirma(nao_sabido == {'66'} and '66' not in velhos,
           'veredito sem data de coleta e NAO SABIDO e NUNCA conta como velho',
           'nao_sabido: %r' % (sorted(nao_sabido),))

    # A CONTA DA PERDA E LIDA, NAO DERIVADA — e ausencia nunca e zero.
    sem = vida.perdas_da_ultima_recoleta({'consultas': [{'id': 'a', 'anuncios': []}]})
    afirma(sem['quantos'] is None and sem['sem_campo'] == ['a'],
           'banco sem o campo devolve NAO SABIDO (None) e NOMEIA o bloco, nunca zero',
           'perdas: %r' % (sem,))
    meio = vida.perdas_da_ultima_recoleta({'consultas': [
        {'id': 'a', 'anuncios': [], 'vereditos_perdidos_na_recoleta': {
            'em': '2026-12-17', 'quantos': 2,
            'anuncios': [{'item_id': 1}, {'item_id': 2}]}},
        {'id': 'b', 'anuncios': []},
    ]})
    afirma(meio['quantos'] == 2 and meio['sem_campo'] == ['b'] and len(meio['anuncios']) == 2,
           'com um bloco medido e outro nao, a conta sai e o bloco sem campo sai NOMEADO',
           'perdas: %r' % (meio,))


def conferir_o_arquivo(afirma, banco):
    """O arquivo de verdade: numero que nao sai da lista e numero sem procedencia."""
    blocos = [c for c in banco.get('consultas') or []
              if isinstance(c.get('vereditos_perdidos_na_recoleta'), dict)]
    afirma(blocos,
           'o banco de verdade traz `vereditos_perdidos_na_recoleta` em pelo menos um bloco')
    ruins = []
    for c in blocos:
        campo = c['vereditos_perdidos_na_recoleta']
        if int(campo.get('quantos') or 0) != len(campo.get('anuncios') or []):
            ruins.append('%s: quantos=%r mas a lista tem %d'
                         % (c.get('id'), campo.get('quantos'), len(campo.get('anuncios') or [])))
        if campo.get('em') != c.get('colhido_em'):
            ruins.append('%s: `em`=%r e o bloco foi colhido em %r — a conta da perda pertence '
                         'a recoleta que a produziu'
                         % (c.get('id'), campo.get('em'), c.get('colhido_em')))
        for a in campo.get('anuncios') or []:
            if not a.get('vida_lida_em') or not a.get('vida_veredito'):
                ruins.append('%s: perdido %r sem veredito ou sem data'
                             % (c.get('id'), a.get('item_id')))
    afirma(not ruins,
           'no arquivo, `quantos` sai da LISTA e `em` e a data da recoleta daquele bloco',
           '\n         '.join(ruins))


def main():
    print('PORTAO DO VEREDITO DE VIDA NA RECOLETA — RODAMETRIA (sem rede)')
    print('')
    col = carregar('coletar_por_consulta', os.path.join(AQUI, 'coletar-por-consulta.py'))
    vida = carregar('aplicar_vida', os.path.join(AQUI, 'aplicar-vida-de-anuncio.py'))

    print(' OS QUATRO MUNDOS FABRICADOS')
    conferir_mundos(col, afirma)
    print('')
    print(' AS CONTAS DE IDADE E DE PERDA (item 2 do despacho de 18/12)')
    conferir_contas(vida, afirma)
    print('')
    print(' O ARQUIVO DE VERDADE')
    with open(BANCO, encoding='utf-8') as f:
        banco = json.load(f)
    conferir_o_arquivo(afirma, banco)

    # ----------------------------------------------------------------- MORDE?
    print('')
    print(' AS TRES MUTACOES — o conserto desfeito numa COPIA, e o portao tem de REPROVAR')

    def mordeu(nome, preparar, quais):
        """Roda a mesma medicao com o conserto desfeito e exige falha."""
        global afirmacoes
        mordidas = []

        def registrar(cond, texto, detalhe=''):
            if not cond:
                mordidas.append(texto)
        copia = carregar('mutante_%s' % nome, os.path.join(AQUI, preparar[0]))
        preparar[1](copia)
        try:
            with redirect_stdout(io.StringIO()):
                quais(copia, registrar)
        except Exception as e:                      # mutacao que explode tambem e mordida
            mordidas.append('a mutacao levantou %s: %s' % (type(e).__name__, e))
        afirmacoes += 1
        if mordidas:
            print('  ok   MUTACAO %s: o portao reprovou (%d afirmacao(oes) caiu/cairam)'
                  % (nome, len(mordidas)))
        else:
            falhas.append('MUTACAO %s NAO foi mordida — o portao aprova o defeito' % nome)
            print('  FALHA MUTACAO %s NAO foi mordida — o portao aprova o defeito' % nome)

    def sem_atravessar(mod):
        mod.vida_atravessa = lambda novo, velho: 0

    def sem_contar(mod):
        mod.vereditos_que_sumiram = lambda velho, novo: []

    mordeu('a-vida-nao-atravessa', ('coletar-por-consulta.py', sem_atravessar),
           lambda mod, reg: conferir_mundos(mod, reg))
    mordeu('b-perda-nao-contada', ('coletar-por-consulta.py', sem_contar),
           lambda mod, reg: conferir_mundos(mod, reg))

    # (c) o `quantos` virando constante: o arquivo de verdade com a lista cheia e
    # o numero zerado — a mutacao e no DADO porque e ali que a afirmacao 6 mede.
    global afirmacoes
    afirmacoes += 1
    torto = json.loads(json.dumps(banco))
    for c in torto['consultas']:
        campo = c.get('vereditos_perdidos_na_recoleta')
        if isinstance(campo, dict):
            campo['quantos'] = 0
    caiu = []
    conferir_o_arquivo(lambda cond, texto, detalhe='': None if cond else caiu.append(texto),
                       torto)
    if caiu:
        print('  ok   MUTACAO c-quantos-constante: o portao reprovou')
    else:
        falhas.append('MUTACAO c-quantos-constante NAO foi mordida')
        print('  FALHA MUTACAO c-quantos-constante NAO foi mordida')

    print('')
    print('%d afirmacao(oes), %d falha(s).' % (afirmacoes, len(falhas)))
    print('APROVADO' if not falhas else 'REPROVADO')
    return 1 if falhas else 0


if __name__ == '__main__':
    sys.exit(main())
