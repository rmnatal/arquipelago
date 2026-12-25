#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
REAPLICA A REGUA DE RELEVANCIA SOBRE O BANCO JA COLHIDO, E E A PROVA DA 25.9.

    python3 ferramentas/aplicar-regua-de-relevancia.py --conferir
    python3 ferramentas/aplicar-regua-de-relevancia.py            # o laudo, sem gravar
    python3 ferramentas/aplicar-regua-de-relevancia.py --gravar

POR QUE ELA EXISTE. A 25.9 fecha com uma exigencia que nao e "os testes
passaram": *"rodar a regua ANTIGA sobre o banco ANTIGO e a NOVA sobre o NOVO,
registro por registro, e contar quantos (...) vereditos mudaram"*, porque
*"regua afrouxada apareceria aqui como verdadeiro novo em registro que nao tinha
nada a ganhar"*. Sem uma ferramenta, essa conta e feita a mao uma vez, no dia do
conserto, e nunca mais — e a regua seguinte muda sem ninguem refazer a conta.

E ELA NAO GUARDA COPIA DA REGUA ANTIGA, que seria a maneira obvia e errada de
fazer isto (duas declaracoes do mesmo fato comecam iguais e so uma sobe, 20.7).
As travas novas sao DECLARADAS na consulta
(`recusa_cabeca_de_outra_familia`, de 16/11/2026, e `exige_declaracao_de_forma`,
de 11/12/2026), entao a regua antiga e a MESMA FUNCAO com as declaracoes vazias —
`rel.julgar_declaracao(titulo, familia, sem_cabeca_de_outra_familia=True,
sem_declaracao_de_forma=True)`. No dia em que uma trava mudar de forma, esta
ferramenta deixa de medir a diferenca em vez de medir a diferenca errada.

O QUE ELA GRAVA: `serve`, `recusado_por`, `exigencia_que_faltou` e
`exigencias_atendidas` de cada anuncio, **e desde 25/12/2026 tambem
`rotulo_de_potencia`**, e depois chama `recontar_resumo` do
COLETOR — que e o dono do arquivo — para refazer o que serve HOJE.

POR QUE O ROTULO MORA AQUI E NAO NUMA FERRAMENTA PROPRIA (25/12/2026). Ele sai
da MESMA regua (`teste-relevancia-do-anuncio.py`) e a 25.9 pede dele a MESMA
conta: regua velha sobre banco velho contra regua nova sobre banco novo,
registro por registro. Uma ferramenta nova teria de aceitar `--conferir` pela
convencao da bancada, e esse `--conferir` ja existe inteiro no `--conferir` do
COLETOR, que reprova quando `rel.rotulo_de_potencia(titulo)` discorda do campo
gravado. Duas declaracoes do mesmo fato comecam iguais e so uma sobe (20.7),
entao aqui entra so a metade que falta: a ESCRITA e a CONTA.

E A REGUA VELHA DO ROTULO E O CAMPO GRAVADO, nao uma copia da funcao antiga —
pelo mesmo motivo escrito acima para o `serve`. O `--conferir` do coletor
garante que, antes de qualquer mudanca de regua, o campo gravado E o que a
regua de entao dizia; logo o campo e a regua velha, com a data da ultima
recoleta ao lado. As contagens
de coleta (`ofertas_lidas`, `ofertas_recusadas`, `recusas_por_causa`) NAO sao
tocadas: elas sao fato do dia em que a coleta aconteceu, como a 25.11 ja decidiu
para a quarentena.

ELA NAO COLHE NADA e nao toca a rede. Reaplicar regua sobre o banco colhido e
diferente de colher de novo: a coleta le a loja HOJE e troca o conjunto de
ofertas; esta aqui responde "o que a regua de hoje diria das ofertas que ja
estao no banco", que e a unica pergunta que a 25.9 manda responder.

O PORTAO (`--conferir`) COBRA A ASSIMETRIA, e nao a igualdade: toda divergencia
entre a regua antiga e a nova tem de ser no sentido `serve: True -> False`.
Nunca `False -> True` (isso seria afrouxamento) e nunca troca de NOME de uma
recusa que ja existia (isso seria a trava nova roubando a recusa de outra, e e
por isso que ela e a ultima a decidir dentro do `julgar`).
"""

import argparse
import importlib.util
import json
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FERRAMENTAS = os.path.join(RAIZ, 'ferramentas')
BANCO = os.path.join(RAIZ, 'dados', 'anuncios-por-consulta.json')

# O RECUO DO BANCO SAI DA CONSTANTE DO COLETOR, NUNCA DE UM NUMERO AQUI
# (19/11/2026). Medido: `aplicar-foto-quebrada.py` gravava com `indent=2` e o
# `RECUO_DO_BANCO` do `coletar-por-consulta.py` e **1**. Como foi aquela
# ferramenta que escreveu o banco em 18/11, o arquivo em disco ficou com recuo
# 2 — e a passada seguinte que gravasse por qualquer outro caminho reescrevia
# **2.100 linhas so de recuo**, com a mudanca de verdade escondida dentro
# delas. Diff que some com o que mudou e a familia do instrumento que some com
# o que tentou, medido nesta ilha na manha do mesmo dia. Duas declaracoes do
# mesmo fato comecam iguais e so uma sobe (20.7), e aqui eram CINCO.
def _recuo_do_banco():
    caminho = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           'coletar-por-consulta.py')
    espec = importlib.util.spec_from_file_location('coletar_por_consulta_recuo', caminho)
    mod = importlib.util.module_from_spec(espec)
    espec.loader.exec_module(mod)
    return mod.RECUO_DO_BANCO


def _modulo(nome, caminho):
    spec = importlib.util.spec_from_file_location(nome, caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


rel = _modulo('relevancia', os.path.join(FERRAMENTAS, 'teste-relevancia-do-anuncio.py'))
esc = _modulo('escada_de_compra', os.path.join(RAIZ, 'regras', 'escada_de_compra.py'))
col = _modulo('coletor_por_consulta', os.path.join(FERRAMENTAS, 'coletar-por-consulta.py'))


def carregar():
    with open(BANCO, encoding='utf-8') as f:
        return json.load(f)


def familias():
    """A declaracao de cada consulta, pelo id — lida do dono dela."""
    return {c['id']: c for c in col.declaracao()['consultas']}


def comparar(banco, decl):
    """Devolve (linhas, divergencias). Nao grava nada.

    `linhas` e uma linha por anuncio, com o veredito das DUAS reguas; e
    `divergencias` so as que mudaram, que e o numero que a 25.9 pede.
    """
    linhas, divergencias = [], []
    for bloco in banco['consultas']:
        c = decl.get(bloco['id'])
        if not c or not c.get('familia'):
            continue
        f = c['familia']
        for a in bloco['anuncios']:
            # A REGUA BASE E A QUE TEM AS DUAS TRAVAS DECLARADAS DESLIGADAS, e
            # a segunda entrou em 11/12/2026 (`exige_declaracao_de_forma`). Quem
            # acrescentar trava declarada e nao a desligar aqui faz esta prova
            # deixar de medir a diferenca, em vez de medir a diferenca errada —
            # o docstring do topo ja avisa disso.
            antigo = rel.julgar_declaracao(a['titulo'], f,
                                           sem_cabeca_de_outra_familia=True,
                                           sem_declaracao_de_forma=True)
            novo = rel.julgar_declaracao(a['titulo'], f)
            reg = {
                'consulta': bloco['id'],
                'item_id': a['item_id'],
                'titulo': a['titulo'],
                'gravado': (a['serve'], a['recusado_por'], a['exigencia_que_faltou']),
                'antigo': antigo[:3],
                'novo': novo[:3],
                'novo_completo': novo,
            }
            linhas.append(reg)
            if antigo[:3] != novo[:3]:
                divergencias.append(reg)
    return linhas, divergencias


def comparar_rotulo(banco):
    """Uma linha por anuncio com o rotulo GRAVADO e o que a regua de hoje diz.

    O defeito que fez esta metade nascer esta medido no ar em 25/12/2026: o
    cartao do VYRON em `/veiculos/moto-eletrica/` afirmava que o nominal "nao
    aparece" e o titulo que a propria pagina imprime traz `4000W` ao lado de
    `7500W Pico`. Mudar a regua sem reaplicar deixa o banco num terceiro estado
    — e e o `--conferir` do coletor que o pega, depois de a pagina ja ter ido ao
    ar com o campo velho.
    """
    linhas, divergencias = [], []
    for bloco in banco['consultas']:
        for a in bloco['anuncios']:
            reg = {
                'consulta': bloco['id'],
                'item_id': a['item_id'],
                'titulo': a['titulo'],
                'gravado': a['rotulo_de_potencia'],
                'novo': rel.rotulo_de_potencia(a['titulo']),
                'watts': rel.watts_do_titulo(a['titulo']),
            }
            linhas.append(reg)
            if reg['gravado'] != reg['novo']:
                divergencias.append(reg)
    return linhas, divergencias


def _coletor_entra(a):
    """Quem entra na pagina sai do COLETOR, que e o dono do arquivo (20.7)."""
    return col.entra_na_pagina(a)


def comparar_degrau(banco):
    """O degrau da escada de DURABILIDADE da 25.1, gravado contra a regua de hoje.

    Item 2 do despacho da ronda de 25/12/2026: ate aquele dia o banco nao tinha
    este campo, e o `degrau_da_escada` (que e o da escada de PALAVRA-CHAVE da
    25.6) era lido como se fosse ele — 179 de 179 dizendo `1`, com 59 dos 90 que
    servem em loja de revendedor. A regua mora em `regras/escada_de_compra.py`,
    que o COLETOR tambem importa (20.7).
    """
    marcas = esc.marcas_do_registro()
    linhas, divergencias = [], []
    for bloco in banco['consultas']:
        for a in bloco['anuncios']:
            dg, como = esc.degrau_de_compra(a, marcas)
            reg = {
                'consulta': bloco['id'],
                'item_id': a['item_id'],
                'loja': a.get('loja'),
                'gravado': a.get('degrau_de_compra'),
                'tinha_frase': bool(a.get('degrau_de_compra_como_foi_medido')),
                'novo': dg,
                'como': como,
            }
            linhas.append(reg)
            if (reg['gravado'] != dg
                    or a.get('degrau_de_compra_como_foi_medido') != como):
                divergencias.append(reg)
    return linhas, divergencias


def laudo(gravar=False):
    banco = carregar()
    decl = familias()
    linhas, divergencias = comparar(banco, decl)

    print('A PROVA DA 25.9 — regua ANTIGA (sem a trava da cabeca) contra a NOVA,')
    print('anuncio por anuncio, sobre os %d anuncios do banco:\n' % len(linhas))
    for bid in sorted({l['consulta'] for l in linhas}):
        da_consulta = [l for l in linhas if l['consulta'] == bid]
        muda = [l for l in da_consulta if l in divergencias]
        f = decl[bid]['familia']
        print('  %-20s %2d anuncios | substantivo %-10s | cabeca barrada %s'
              % (bid, len(da_consulta), repr(f.get('substantivo')),
                 f.get('recusa_cabeca_de_outra_familia')))
        print('  %-20s %2d veredito(s) mudado(s)' % ('', len(muda)))
        for l in muda:
            print('      %s  %s' % (l['item_id'], l['titulo'][:78]))
            print('        antiga: serve=%s %s/%s' % l['antigo'])
            print('        nova:   serve=%s %s/%s' % l['novo'])
    print('\n%d de %d vereditos mudaram.' % (len(divergencias), len(linhas)))

    # A ASSIMETRIA, IMPRESSA ANTES DE QUALQUER GRAVACAO.
    afrouxou = [l for l in divergencias if l['novo'][0] and not l['antigo'][0]]
    relabel = [l for l in divergencias
               if not l['antigo'][0] and not l['novo'][0]]
    print('afrouxamentos (serve False -> True): %d' % len(afrouxou))
    print('recusas renomeadas (False -> False, outro nome): %d' % len(relabel))
    if afrouxou or relabel:
        print('REPROVADO: a trava nova so pode tirar o que passava.')
        return 1

    # O QUE ESTA GRAVADO NO BANCO HOJE tem de ser a regua ANTIGA (se nada foi
    # reaplicado ainda) ou a NOVA (se ja foi). Qualquer outra coisa e banco
    # fora das duas reguas, e isso e defeito que esta ferramenta nao conserta.
    fora = [l for l in linhas
            if l['gravado'] != l['antigo'] and l['gravado'] != l['novo']]
    if fora:
        print('\nREPROVADO: %d anuncio(s) com veredito gravado que nao e nem o da '
              'regua antiga nem o da nova:' % len(fora))
        for l in fora[:10]:
            print('   %s / %s: gravado %s | antiga %s | nova %s'
                  % (l['consulta'], l['item_id'], l['gravado'], l['antigo'], l['novo']))
        return 1

    pendentes = [l for l in divergencias if l['gravado'] != l['novo']]
    print('anuncios gravados com a regua VELHA, a reaplicar: %d' % len(pendentes))

    # A SEGUNDA METADE DA PROVA DA 25.9, do mesmo jeito e sobre o mesmo banco:
    # o ROTULO DE POTENCIA gravado contra o que a regua de hoje diz.
    linhas_r, diverg_r = comparar_rotulo(banco)
    print('\nA PROVA DA 25.9 NO ROTULO DE POTENCIA — campo GRAVADO (que e a regua de')
    print('ate ontem) contra a regua de HOJE, sobre os %d anuncios:\n' % len(linhas_r))
    for l in diverg_r:
        print('      %s / %s  %s' % (l['consulta'], l['item_id'], l['titulo'][:66]))
        print('        gravado: %s   ->   hoje: %s' % (l['gravado'], l['novo']))
        print('        watts do titulo: %s'
              % ', '.join('%sW%s' % (w['w'], ' (perto de pico)' if w['perto_de_pico'] else '')
                          for w in l['watts']))
    print('%d de %d rotulos mudaram.' % (len(diverg_r), len(linhas_r)))
    antes_r, depois_r = {}, {}
    for l in linhas_r:
        antes_r[l['gravado']] = antes_r.get(l['gravado'], 0) + 1
        depois_r[l['novo']] = depois_r.get(l['novo'], 0) + 1
    print('censo ANTES:  %s' % sorted(antes_r.items()))
    print('censo DEPOIS: %s' % sorted(depois_r.items()))

    # A TERCEIRA METADE, e ela e de CAMPO QUE NAO EXISTIA: o degrau da 25.1.
    linhas_d, diverg_d = comparar_degrau(banco)
    print('\nO DEGRAU DA ESCADA DE DURABILIDADE DA 25.1 — campo gravado contra a regua')
    print('de `regras/escada_de_compra.py`, sobre os %d anuncios:\n' % len(linhas_d))
    sem_campo = [l for l in linhas_d if l['gravado'] is None]
    sem_frase = [l for l in linhas_d if not l['tinha_frase']]
    print('  sem o campo `degrau_de_compra`: %d' % len(sem_campo))
    print('  sem a frase de como foi medido: %d' % len(sem_frase))
    censo_d = {}
    for l in linhas_d:
        censo_d[l['novo']] = censo_d.get(l['novo'], 0) + 1
    print('  censo do degrau pela regua de hoje, nos %d: %s'
          % (len(linhas_d), sorted(censo_d.items())))
    # AS DUAS POPULACOES, E ELAS NAO SAO A MESMA — a distincao esta medida e vai
    # impressa porque o despacho fala em "os 90 que servem" e quem chega a
    # PAGINA sao 89. A diferenca e de um registro: `serve: true` barrado por
    # `repetido_por`, que a propria ronda de 25/12 nomeia noutro item. Imprimir
    # so um dos dois numeros faria a conferencia do "pronto quando" parecer
    # errada por um.
    por_item = {}
    for b in banco['consultas']:
        for a in b['anuncios']:
            por_item[(b['id'], a['item_id'])] = a
    def _conta(filtro):
        alvo = [l for l in linhas_d if filtro(por_item[(l['consulta'], l['item_id'])])]
        um = [l for l in alvo if l['novo'] == 1]
        return len(alvo), len(um), len(alvo) - len(um)
    n_s, um_s, tres_s = _conta(lambda a: bool(a.get('serve')))
    n_e, um_e, tres_e = _conta(_coletor_entra)
    print('  entre os %d com `serve: true`:   degrau 1 em %d, degrau 3 em %d'
          % (n_s, um_s, tres_s))
    print('  entre os %d que ENTRAM na pagina: degrau 1 em %d, degrau 3 em %d'
          % (n_e, um_e, tres_e))
    print('%d de %d registros a escrever (campo, frase, ou os dois).'
          % (len(diverg_d), len(linhas_d)))

    if not gravar:
        if pendentes or diverg_r or diverg_d:
            print('\nnada gravado (rode outra vez com --gravar).')
        return 0

    # NAO HA SAIDA ANTECIPADA AQUI, e a ausencia dela e o conserto de 25/12/2026.
    # A linha que havia — `if not pendentes and not diverg_r: return 0` — lia
    # "nenhum anuncio mudou" como "nada a gravar", e com isso a reconta do resumo
    # abaixo nunca rodava no segundo `--gravar`: os dois blocos que ficaram com o
    # dicionario sem a chave nova seguiriam assim, com o portao do coletor
    # reprovando e esta ferramenta dizendo que estava tudo certo. O laco e
    # idempotente e so grava se alguma coisa de verdade mudou.
    houve_mudanca = False

    for bloco in banco['consultas']:
        mudou = False
        for a in bloco['anuncios']:
            d = next((x for x in diverg_d
                      if x['consulta'] == bloco['id'] and x['item_id'] == a['item_id']), None)
            if d:
                if a.get('degrau_de_compra') != d['novo']:
                    print('  %s / %s: degrau_de_compra %r -> %r (loja %r)'
                          % (bloco['id'], a['item_id'], a.get('degrau_de_compra'),
                             d['novo'], d['loja']))
                a['degrau_de_compra'] = d['novo']
                a['degrau_de_compra_como_foi_medido'] = d['como']
                mudou = True
            r = next((x for x in diverg_r
                      if x['consulta'] == bloco['id'] and x['item_id'] == a['item_id']), None)
            if r:
                print('  %s / %s: rotulo_de_potencia %r -> %r'
                      % (bloco['id'], a['item_id'], a['rotulo_de_potencia'], r['novo']))
                a['rotulo_de_potencia'] = r['novo']
                mudou = True
            l = next((x for x in pendentes
                      if x['consulta'] == bloco['id'] and x['item_id'] == a['item_id']), None)
            if not l:
                continue
            serve, por, faltou, atendidas = l['novo_completo']
            print('  %s / %s: serve %s -> %s, recusado_por %r -> %r'
                  % (bloco['id'], a['item_id'], a['serve'], serve, a['recusado_por'], por))
            a['serve'], a['recusado_por'] = serve, por
            a['exigencia_que_faltou'], a['exigencias_atendidas'] = faltou, atendidas
            mudou = True
        # O RESUMO SE REFAZ EM TODO BLOCO, E NAO SO NO QUE MUDOU DE VALOR —
        # CONSERTADO EM 25/12/2026, COM O PORTAO DO COLETOR REPROVANDO NA MESMA
        # PASSADA QUE O ACHOU. A versao anterior desta linha era `if mudou:`, e
        # ela basta enquanto a regua muda o VALOR de um campo derivado. No dia em
        # que a regua muda a FORMA dele — `contagem_de_rotulo_de_potencia` ganhou
        # a chave `pico_e_outro_watt` —, os blocos sem anuncio alterado ficam com
        # o dicionario de ontem, e o `--conferir` do coletor reprova com
        # *"contagem de rotulo de potencia nao refaz"* em DOIS dos tres blocos,
        # depois de o banco ja estar gravado. Recontar bloco que nao mudou e
        # barato e idempotente; banco meio refeito e o estado que esta ferramenta
        # existe para nao deixar acontecer em silencio.
        antes = dict(bloco['resumo'])
        col.recontar_resumo(bloco)
        mudou_resumo = [c for c in sorted(set(antes) | set(bloco['resumo']))
                        if antes.get(c) != bloco['resumo'].get(c)]
        for campo in mudou_resumo:
            print('  %s / resumo.%s: %r -> %r'
                  % (bloco['id'], campo, antes.get(campo), bloco['resumo'][campo]))
        if mudou or mudou_resumo:
            houve_mudanca = True
            print('  %s: `ofertas_lidas`, `ofertas_recusadas` e `recusas_por_causa` NAO '
                  'mudam — sao fato da coleta de %s.' % (bloco['id'], bloco.get('colhido_em')))

    if not houve_mudanca:
        print('\nnada a gravar: o banco ja esta na regua nova, resumo incluido.')
        return 0

    with open(BANCO, 'w', encoding='utf-8') as f:
        json.dump(banco, f, ensure_ascii=False, indent=_recuo_do_banco())
        f.write('\n')
    print('\ngravado em %s' % os.path.relpath(BANCO, RAIZ))
    print('AGORA RODE: python3 ferramentas/coletar-por-consulta.py --conferir')
    print('         E: python3 ferramentas/gerar-vitrine-de-produto.py --gravar')
    return 0


def conferir():
    if not os.path.exists(BANCO):
        print('REPROVADO: %s nao existe' % os.path.basename(BANCO))
        return 1
    banco = carregar()
    decl = familias()
    linhas, divergencias = comparar(banco, decl)
    falhas, afirmacoes = [], 0

    for l in divergencias:
        afirmacoes += 1
        if l['novo'][0] and not l['antigo'][0]:
            falhas.append('%s / %s: a regua nova AFROUXOU (serve False -> True)'
                          % (l['consulta'], l['item_id']))
        afirmacoes += 1
        if not l['antigo'][0] and not l['novo'][0]:
            falhas.append('%s / %s: a trava nova ROUBOU a recusa %r (virou %r)'
                          % (l['consulta'], l['item_id'], l['antigo'][1], l['novo'][1]))

    # E O BANCO GRAVADO TEM DE SER UMA DAS DUAS REGUAS, nunca um terceiro
    # estado: banco meio reaplicado e exatamente o que esta ferramenta existe
    # para nao deixar acontecer em silencio.
    for l in linhas:
        afirmacoes += 1
        if l['gravado'] != l['antigo'] and l['gravado'] != l['novo']:
            falhas.append('%s / %s: veredito gravado %s nao e nem a regua antiga %s nem a nova %s'
                          % (l['consulta'], l['item_id'], l['gravado'], l['antigo'], l['novo']))

    # A TRAVA TEM DE PODER FALHAR (secao 8): se a declaracao de toda consulta
    # viesse vazia, esta ferramenta mediria zero diferenca e aprovaria sempre.
    declaradas = [c['id'] for c in decl.values()
                  if c.get('familia') and c['familia'].get('recusa_cabeca_de_outra_familia')]
    afirmacoes += 1
    if not declaradas:
        falhas.append('nenhuma consulta declara `recusa_cabeca_de_outra_familia`: '
                      'este portao nao mede nada')

    for f in falhas:
        print('FALHA: ' + f)
    print('\n%d anuncio(s), %d divergencia(s), %d consulta(s) com a lista declarada.'
          % (len(linhas), len(divergencias), len(declaradas)))
    print('%d afirmacao(oes), %d falha(s).' % (afirmacoes, len(falhas)))
    print('APROVADO' if not falhas else 'REPROVADO')
    return 1 if falhas else 0


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--conferir', action='store_true', help='portao, sem rede')
    p.add_argument('--gravar', action='store_true')
    a = p.parse_args()
    if a.conferir:
        return conferir()
    return laudo(gravar=a.gravar)


if __name__ == '__main__':
    sys.exit(main())
