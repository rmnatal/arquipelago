#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
APLICA AO BANCO O TESTE DE VIDA QUE UMA RONDA FEZ NO NAVEGADOR, E DIZ QUEM AINDA
NAO FOI LIDO — A QUARTA IRMA DE `aplicar-preco-remedido.py`,
`aplicar-foto-remedida.py` E `aplicar-aposentadoria-de-anuncio.py` (07/12/2026).

    python3 ferramentas/aplicar-vida-de-anuncio.py --conferir     # SEM REDE, o portao
    python3 ferramentas/aplicar-vida-de-anuncio.py --pendentes    # quem nunca foi lido
    python3 ferramentas/aplicar-vida-de-anuncio.py \
        --consulta patinete-eletrico --item 22294726082 \
        --veredito vivo --em 2026-12-07 \
        --instrumento "Chrome do Raphael"                         # mostra o que mudaria
    ... mais --gravar                                             # grava
    python3 ferramentas/aplicar-vida-de-anuncio.py --lote <arquivo.json> [--gravar]

O QUE ELA EXISTE PARA FECHAR, E E O ITEM 3 DO DESPACHO DA RONDA DE 07/12/2026
=============================================================================
A **25.4** manda a ronda conferir os links dos itens publicados, *"os que a
ferramenta mais recomenda e os que nunca foram testados"* — e a segunda metade
dessa ordem **nao era consultavel**: nada no repositorio dizia quem ja tinha sido
lido. O custo esta contado no despacho: sao **84** itens publicados, a janela do
navegador do Raphael fecha com CAPTCHA por volta da **14a** ficha, e as rondas de
25/11, 30/11, 02/12, 04/12 e 07/12 leram **todas** os cartoes do topo. Logo a
cauda de cerca de **70** anuncios nunca foi testada uma vez, e e nela que mora o
link que vai morrer sem ninguem ver. **E a 25.4-b com outro nome: link cuja saude
e desconhecida e PERMANECERA desconhecida.**

POR QUE A MEDICAO NAO E DAQUI, E ISSO ESTA REMEDIDO HOJE
========================================================
Esta ferramenta **nao mede nada** — e nao e escolha de desenho, e a parede medida.
Remedido as 16h4xZ de 07/12/2026, nesta nuvem, DEPOIS de o egresso abrir para
`cf.shopee.com.br`: a `url_produto` crua de `1684498287/58215248310` responde
**HTTP 200** no Chromium desta nuvem com **titulo vazio e ZERO caractere de texto
no `body`** — a ficha e casca de JavaScript que nao hidrata daqui. Entao vale a
divisao da **25.11**: *"quem MEDE o esgotado e a ronda, no navegador; quem APLICA
e a Fundacao"*. Por isso ela EXIGE o nome do INSTRUMENTO na linha de comando, em
vez de inventar um.

OS CINCO VEREDITOS, E ELES SAO OS DA 25.4 E NAO UMA LISTA NOVA
==============================================================
`vivo`, `esgotado`, `nao_existe`, `nao_listado`, `sem_veredito_captcha`. O quinto
nao e um verdeito sobre o anuncio: e a leitura DECLARANDO que nao houve leitura, e
ele existe porque a janela fecha com CAPTCHA e **nao se resolve CAPTCHA**. Ele
grava `vida_lida_em` (a tentativa aconteceu) e **nao conta como testado** na
ordem dos pendentes — quem saiu sem veredito volta para a fila, no topo.

O CAMPO AUSENTE E DIVIDA NOMEADA, NUNCA `vivo`
==============================================
A regra mora em duas metades que tem de concordar: aqui, no que esta ferramenta
grava; e no `validar-banco.py`, que conta os publicados sem `vida_lida_em` e os
NOMEIA como divida — nunca os trata como vivos. **Ausencia que se comporta como o
valor bom e a forma mais paciente de defeito**, e a secao 1 do ARQUIPELAGO.md ja
paga essa licao num campo de cabecalho.

O QUE ELA NAO FAZ, DE PROPOSITO
===============================
- **nao aposenta.** `esgotado` e `nao_existe` sao o MOTIVO de aposentar, e quem
  aposenta e a `aplicar-aposentadoria-de-anuncio.py`, que reconta a faixa e a
  mediana da pagina. Esta ferramenta grava o veredito e **IMPRIME, em voz alta,
  que a aposentadoria e o passo seguinte** — nunca o faz calada.
- **nao mexe em preco, foto nem titulo.** Cada grandeza tem campo e data propria,
  que e a licao que a irma de 04/12 ensinou: *"uma grandeza, um campo, uma data"*.
- **nao reescreve o `resumo`**, porque veredito de vida nao move faixa nenhuma
  sozinho; o que move e a aposentadoria.
"""

import argparse
import importlib.util
import json
import os
import re
import sys
from datetime import date

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AQUI = os.path.join(RAIZ, 'ferramentas')
# `RDM_BANCO` EXISTE PARA QUE O CAMINHO QUE GRAVA SEJA EXERCITAVEL (07/12/2026).
# A licao e da irma `aplicar-aposentadoria-de-anuncio.py`: o autoteste dela
# aprovava 81 afirmacoes lendo linhas que JA estavam no banco, e o unico caminho
# que GRAVA morria em `TypeError` — *"a regua existia e nao tinha falhado porque
# nao tinha rodado"*. Com o alvo trocavel, o portao desta ferramenta roda a
# ferramenta DE VERDADE, com `--gravar`, contra um banco fabricado num arquivo
# temporario, e le o que ficou gravado. O arquivo de verdade nao e tocado.
BANCO = os.environ.get('RDM_BANCO') or os.path.join(RAIZ, 'dados', 'anuncios-por-consulta.json')
VITRINE = os.path.join(RAIZ, 'dados', 'vitrine-de-produto.json')
COLETOR = os.path.join(AQUI, 'coletar-por-consulta.py')

DATA_ISO = re.compile(r'^\d{4}-\d{2}-\d{2}$')

# OS CINCO VEREDITOS DA 25.4. `sem_veredito_captcha` nao afirma nada sobre o
# anuncio: ele afirma que a LEITURA nao aconteceu, e e por isso que ele tem lugar
# proprio em `NAO_E_TESTADO` abaixo.
VEREDITOS = ('vivo', 'esgotado', 'nao_existe', 'nao_listado', 'sem_veredito_captcha')
NAO_E_TESTADO = ('sem_veredito_captcha',)
PEDEM_APOSENTADORIA = ('esgotado', 'nao_existe', 'nao_listado')


def _modulo(nome, caminho):
    espec = importlib.util.spec_from_file_location(nome, caminho)
    mod = importlib.util.module_from_spec(espec)
    espec.loader.exec_module(mod)
    return mod


def _recuo_do_banco():
    """O recuo sai da constante do COLETOR, nunca de um numero aqui — a licao de
    19/11/2026, quando duas ferramentas gravaram o mesmo arquivo com recuos
    diferentes e um diff de recuo esconderam a troca de verdade."""
    return _modulo('coletar_por_consulta', COLETOR).RECUO_DO_BANCO


def carregar(caminho=BANCO):
    with open(caminho, encoding='utf-8') as f:
        return json.load(f)


def hoje():
    return date.today().isoformat()


# --------------------------------------------------------------------- a regua
def julgar(anuncio, veredito, em):
    """(ok, motivo). O anuncio aceita este veredito de vida?

    Numa funcao so, porque o portao a exercita ramo por ramo — regua espalhada
    pelo caminho de gravar e regua que so falha no dia em que alguem grava.
    """
    if anuncio is None:
        return False, 'o anuncio nao existe nesta consulta'
    if not anuncio.get('serve'):
        return False, ('o anuncio nao SERVE: o teste de vida da 25.4 e dos itens PUBLICADOS, '
                       'e anuncio recusado nao esta no ar para ninguem clicar')
    if veredito not in VEREDITOS:
        return False, ('veredito %r nao e um dos cinco da 25.4: %s'
                       % (veredito, ', '.join(VEREDITOS)))
    if not DATA_ISO.match(em or ''):
        return False, 'a data da leitura tem de ser AAAA-MM-DD'
    if em > hoje():
        return False, 'a data da leitura esta no FUTURO (%s > %s)' % (em, hoje())
    anterior = anuncio.get('vida_lida_em')
    if anterior and em < anterior:
        return False, ('a leitura que chegou (%s) e MAIS VELHA que a que o banco tem (%s): '
                       'medicao nova nao anda para tras, e sobrescrever aqui apagaria a '
                       'leitura mais recente' % (em, anterior))
    return True, 'leitura de vida aceita'


def aplicar(anuncio, veredito, em, instrumento, medicao=None):
    """As trocas no anuncio, e so no anuncio.

    A medicao velha NAO e apagada (o molde da `aplicar-foto-remedida.py`): a
    leitura que sai desce para `historico_da_vida`, com o veredito, a data que ele
    carregava e o instrumento que o substituiu. Medicao nao se reescreve.
    """
    if anuncio.get('vida_lida_em'):
        anuncio.setdefault('historico_da_vida', []).append({
            'veredito': anuncio.get('vida_veredito'),
            'lida_em': anuncio.get('vida_lida_em'),
            'lida_por': anuncio.get('vida_lida_por'),
            'arquivada_em': hoje(),
        })
    anuncio['vida_lida_em'] = em
    anuncio['vida_veredito'] = veredito
    anuncio['vida_lida_por'] = instrumento if not medicao else '%s; %s' % (instrumento, medicao)
    return anuncio


# ------------------------------------------------------- quem ainda nao foi lido
def recomendados(vitrine=None):
    """Os `item_id` que a ferramenta MAIS recomenda, na ordem em que a tela os
    serve: o carrossel de cada pagina primeiro, depois as linhas da tabela.

    Lido da VITRINE, que e o dono da ordem na tela, e nunca recalculado aqui — a
    cicatriz da 25.2-c desta ilha e inteira sobre isso: *"portao que descobre o
    que vai julgar nao deriva a lista de alvos do dado que ele julga"*.
    """
    if vitrine is None:
        try:
            vitrine = carregar(VITRINE)
        except OSError:
            return []
    ordem = []
    for pagina in vitrine.get('paginas') or []:
        for cartao in pagina.get('cartoes') or []:
            if cartao.get('item_id') is not None:
                ordem.append(int(cartao['item_id']))
    for pagina in vitrine.get('paginas') or []:
        for linha in pagina.get('linhas') or []:
            if linha.get('item_id') is not None:
                ordem.append(int(linha['item_id']))
    vistos, saida = set(), []
    for i in ordem:
        if i not in vistos:
            vistos.add(i)
            saida.append(i)
    return saida


def fila_de_leitura(banco, vitrine=None):
    """A ORDEM DA 25.4, e ela tem tres degraus — devolve (fila, ja_testados).

    *"os que a ferramenta mais recomenda e os que nunca foram testados"*. Com a
    janela do navegador fechando por CAPTCHA na 14a ficha, a ordem decide quem
    nunca sera lido, entao ela e explicita:

      1. quem NUNCA foi lido (sem `vida_lida_em`) ou saiu `sem_veredito_captcha`;
         entre eles, primeiro quem a vitrine recomenda, na ordem da tela;
      2. depois os JA testados, do mais velho para o mais novo — porque leitura de
         11 dias atras nao e mais leitura, e a 25.1 diz que link apodrece;
      3. e a fila NOMEIA o degrau de cada um, para quem a le saber o que esta
         fazendo em vez de confiar na ordem.
    """
    rec = recomendados(vitrine)
    posicao = {i: n for n, i in enumerate(rec)}
    nunca, testados = [], []
    for consulta in banco.get('consultas') or []:
        for a in consulta.get('anuncios') or []:
            if not a.get('serve'):
                continue
            item = {
                'item_id': a.get('item_id'),
                'consulta': consulta.get('id'),
                'loja': a.get('loja'),
                'titulo': (a.get('titulo') or '')[:58],
                'url_produto': a.get('url_produto'),
                'vida_lida_em': a.get('vida_lida_em'),
                'vida_veredito': a.get('vida_veredito'),
                'recomendado': posicao.get(int(a['item_id'])) if a.get('item_id') is not None else None,
            }
            if not a.get('vida_lida_em'):
                item['degrau'] = 'nunca lido'
                nunca.append(item)
            elif a.get('vida_veredito') in NAO_E_TESTADO:
                item['degrau'] = 'tentado e SEM veredito (%s)' % a.get('vida_veredito')
                nunca.append(item)
            else:
                item['degrau'] = 'lido em %s (%s)' % (a['vida_lida_em'], a.get('vida_veredito'))
                testados.append(item)
    chave_rec = lambda i: (i['recomendado'] is None, i['recomendado'] or 0, i['item_id'] or 0)
    nunca.sort(key=chave_rec)
    testados.sort(key=lambda i: (i['vida_lida_em'], chave_rec(i)))
    return nunca + testados, testados


def contar(banco):
    """A conta que o despacho manda medir: quantos dos publicados tem leitura."""
    publicados = com_leitura = com_veredito = 0
    por_veredito = {}
    for consulta in banco.get('consultas') or []:
        for a in consulta.get('anuncios') or []:
            if not a.get('serve'):
                continue
            publicados += 1
            if a.get('vida_lida_em'):
                com_leitura += 1
                v = a.get('vida_veredito')
                por_veredito[v] = por_veredito.get(v, 0) + 1
                if v not in NAO_E_TESTADO:
                    com_veredito += 1
    return {'publicados': publicados, 'com_leitura': com_leitura,
            'com_veredito': com_veredito, 'por_veredito': por_veredito}


def achar(banco, consulta_id, item_id):
    for consulta in banco.get('consultas') or []:
        if consulta.get('id') != consulta_id:
            continue
        for a in consulta.get('anuncios') or []:
            if str(a.get('item_id')) == str(item_id):
                return consulta, a
        return consulta, None
    return None, None


# -------------------------------------------------------------------- impressao
def imprimir_pendentes(banco, limite):
    c = contar(banco)
    fila, _ = fila_de_leitura(banco)
    print('TESTE DE VIDA DA 25.4 — A FILA DE LEITURA DESTA ILHA')
    print('')
    print('  publicados: %d   com leitura gravada: %d   com VEREDITO (fora do CAPTCHA): %d'
          % (c['publicados'], c['com_leitura'], c['com_veredito']))
    if c['por_veredito']:
        print('  por veredito: ' + '  '.join('%s=%d' % (k, v) for k, v in sorted(c['por_veredito'].items())))
    faltam = c['publicados'] - c['com_veredito']
    print('  FALTAM %d de %d publicados sem veredito de vida — e isto e DIVIDA NOMEADA, '
          'nunca `vivo` por omissao.' % (faltam, c['publicados']))
    print('')
    print('  A ORDEM DA 25.4: quem nunca foi lido (ou saiu sem veredito) primeiro, com os que a')
    print('  vitrine mais recomenda na frente; depois os ja lidos, do mais velho para o mais novo.')
    print('  Abra a `url_produto` CRUA, nunca o link de afiliado (25.4).')
    print('')
    mostrados = fila[:limite] if limite else fila
    for n, i in enumerate(mostrados, 1):
        rec = ('#%d do carrossel/tabela' % (i['recomendado'] + 1)) if i['recomendado'] is not None else 'fora da vitrine'
        print('  %3d. %-13s %-12s %s' % (n, i['item_id'], i['consulta'], i['degrau']))
        print('       %s  (%s)' % (i['url_produto'], rec))
        print('       %s' % i['titulo'])
    if limite and len(fila) > limite:
        print('')
        print('  ... e mais %d. Use --pendentes --quantos 0 para a fila inteira.' % (len(fila) - limite))
    return 0


# ---------------------------------------------------------------------- o portao
def conferir():
    """SEM REDE. Exercita a regua ramo por ramo, num mundo fabricado, e cobra a
    conta e a ordem da fila.

    A licao que este portao herda pronta esta no cabecalho da
    `aplicar-aposentadoria-de-anuncio.py`: o autoteste dela aprovava 81 afirmacoes
    lendo linhas que JA estavam no banco, e o unico caminho que GRAVA morria em
    `TypeError` — *"a regua existia e nao tinha falhado porque nao tinha rodado"*.
    Entao aqui o portao CHAMA `aplicar()`, `julgar()` e `fila_de_leitura()`, nunca
    uma copia delas, e o mundo e fabricado para o arquivo de verdade nao ser
    tocado.
    """
    a, falhas = 0, []

    def diz(cond, frase):
        nonlocal a
        a += 1
        if not cond:
            falhas.append(frase)

    print('PORTAO DA `aplicar-vida-de-anuncio.py` — RODAMETRIA (sem rede)')

    base = {'item_id': 1, 'shop_id': 2, 'titulo': 'ficha de mentira', 'loja': 'LOJA',
            'preco': 1000.0, 'coletado_em': '2026-12-02', 'serve': True,
            'url_produto': 'https://shopee.com.br/product/2/1'}

    # 1. OS RAMOS DA REGUA, um por um.
    ok, _ = julgar(None, 'vivo', hoje())
    diz(not ok, 'anuncio inexistente tinha de ser recusado')
    ok, _ = julgar(dict(base, serve=False), 'vivo', hoje())
    diz(not ok, 'anuncio que nao serve tinha de ser recusado: o teste de vida e do publicado')
    ok, motivo = julgar(base, 'morto', hoje())
    diz(not ok and 'cinco da 25.4' in motivo, 'veredito fora dos cinco tinha de ser recusado')
    ok, _ = julgar(base, 'vivo', '07/12/2026')
    diz(not ok, 'data fora do AAAA-MM-DD tinha de ser recusada')
    ok, _ = julgar(base, 'vivo', '2099-01-01')
    diz(not ok, 'data no futuro tinha de ser recusada')
    ok, motivo = julgar(dict(base, vida_lida_em='2026-12-07'), 'vivo', '2026-12-01')
    diz(not ok and 'MAIS VELHA' in motivo,
        'leitura mais velha que a do banco tinha de ser recusada: medicao nao anda para tras')
    for v in VEREDITOS:
        ok, _ = julgar(base, v, hoje())
        diz(ok, 'o veredito %r tinha de ser ACEITO' % v)
    ok, _ = julgar(dict(base, vida_lida_em='2026-12-01'), 'esgotado', '2026-12-07')
    diz(ok, 'releitura mais NOVA que a do banco tinha de ser aceita')

    # 2. A APLICACAO, num mundo fabricado — e o arquivo de verdade nao e tocado.
    mundo = dict(base)
    aplicar(mundo, 'vivo', '2026-12-07', 'Chrome do Raphael', 'ficha aberta pela url_produto crua')
    diz(mundo['vida_veredito'] == 'vivo', 'o veredito tinha de estar no registro')
    diz(mundo['vida_lida_em'] == '2026-12-07',
        'a data tinha de ser a da LEITURA, nunca a de hoje nem a do registro')
    diz(mundo['coletado_em'] == '2026-12-02',
        'o `coletado_em` do registro NAO se move: foto e titulo nao foram relidos')
    diz(mundo['preco'] == 1000.0, 'o preco NAO se move: uma grandeza, um campo, uma data')
    diz('Chrome do Raphael' in (mundo.get('vida_lida_por') or ''),
        'o instrumento tinha de ficar escrito no registro')
    diz('historico_da_vida' not in mundo,
        'primeira leitura nao tem historico: nao havia leitura anterior para arquivar')
    aplicar(mundo, 'esgotado', '2026-12-09', 'Chrome do Raphael')
    diz(len(mundo['historico_da_vida']) == 1, 'a leitura que saiu tinha de descer para o historico')
    h = mundo['historico_da_vida'][0]
    diz(h['veredito'] == 'vivo' and h['lida_em'] == '2026-12-07',
        'o historico tinha de guardar o veredito E a data que ele carregava')
    diz(mundo['vida_veredito'] == 'esgotado' and mundo['vida_lida_em'] == '2026-12-09',
        'a leitura nova tinha de ficar nos campos vivos')

    # 3. A CONTA E A FILA, num banco fabricado de quatro anuncios.
    banco = {'consultas': [
        {'id': 'patinete-eletrico', 'anuncios': [
            dict(base, item_id=10, serve=True),                                       # nunca lido, recomendado
            dict(base, item_id=11, serve=True, vida_lida_em='2026-12-01', vida_veredito='vivo'),
            dict(base, item_id=12, serve=True, vida_lida_em='2026-12-07',
                 vida_veredito='sem_veredito_captcha'),
            dict(base, item_id=13, serve=False),                                      # nao publicado
            dict(base, item_id=14, serve=True, vida_lida_em='2026-11-20', vida_veredito='vivo'),
        ]},
    ]}
    vitrine = {'paginas': [{'cartoes': [{'item_id': 12}, {'item_id': 10}],
                            'linhas': [{'item_id': 11}, {'item_id': 14}]}]}
    c = contar(banco)
    diz(c['publicados'] == 4, 'publicados tinha de contar so os que SERVEM: %r' % (c,))
    diz(c['com_leitura'] == 3, 'com_leitura tinha de contar as tres leituras: %r' % (c,))
    diz(c['com_veredito'] == 2,
        'com_veredito tinha de EXCLUIR o sem_veredito_captcha: %r' % (c,))
    fila, _ = fila_de_leitura(banco, vitrine)
    ids = [i['item_id'] for i in fila]
    diz(ids == [12, 10, 14, 11],
        'a fila tinha de ser: sem veredito e nunca lido primeiro (na ordem da vitrine: 12, 10), '
        'depois os lidos do mais velho para o mais novo (14, 11). Veio %r' % (ids,))
    diz(all(i['item_id'] != 13 for i in fila),
        'anuncio que nao serve nao entra na fila do teste de vida')
    diz(fila[0]['degrau'].startswith('tentado e SEM veredito'),
        'quem saiu no CAPTCHA tinha de voltar ao TOPO da fila, com o degrau nomeado')

    # 4. A REGUA INGENUA AO LADO DA NOVA, E AS DUAS TEM DE DISCORDAR (20.8).
    #    A ingenua e "tem campo de vida?" — ela conta o CAPTCHA como testado e
    #    manda a ronda seguinte comecar pela ficha errada.
    ingenua = sum(1 for cq in banco['consultas'] for x in cq['anuncios']
                  if x.get('serve') and x.get('vida_lida_em'))
    diz(ingenua == 3 and c['com_veredito'] == 2,
        'a ingenua ("tem campo?") tinha de discordar da nova ("tem veredito?") no CAPTCHA')

    # 5. A ORDEM NAO SAI DO BANCO QUE ELA JULGA (a cicatriz da 25.2-c).
    diz(recomendados({'paginas': []}) == [],
        'vitrine vazia devolve ordem vazia, e a fila cai na ordem de item_id — nunca inventa')

    # 6. O CAMINHO QUE GRAVA, RODADO DE VERDADE — a licao da irma de 25/11/2026,
    #    em que o autoteste aprovava 81 afirmacoes e o unico caminho que gravava
    #    morria em `TypeError`. Aqui a ferramenta e chamada como a ronda a chama,
    #    por linha de comando, com `--gravar`, contra um banco FABRICADO num
    #    arquivo temporario — e o portao LE o que ficou gravado.
    import subprocess
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        alvo = os.path.join(tmp, 'banco-de-mentira.json')
        gravar_banco({'id': 'de-mentira', 'consultas': [
            {'id': 'patinete-eletrico', 'anuncios': [dict(base, item_id=99, serve=True)]}]}, alvo)
        ambiente = dict(os.environ, RDM_BANCO=alvo)
        r = subprocess.run(
            [sys.executable, os.path.abspath(__file__), '--consulta', 'patinete-eletrico',
             '--item', '99', '--veredito', 'vivo', '--em', hoje(),
             '--instrumento', 'portao desta ferramenta', '--gravar'],
            capture_output=True, text=True, env=ambiente)
        diz(r.returncode == 0, 'a ferramenta com --gravar tinha de sair 0: %r' % (r.stderr[-300:],))
        depois = carregar(alvo)
        a99 = depois['consultas'][0]['anuncios'][0]
        diz(a99.get('vida_veredito') == 'vivo' and a99.get('vida_lida_em') == hoje(),
            'o campo tinha de estar GRAVADO no arquivo, e nao so em memoria: %r'
            % ({k: v for k, v in a99.items() if k.startswith('vida')},))
        diz('GRAVADO' in r.stdout, 'a ferramenta tinha de DIZER que gravou (secao 8)')

        # E O LOTE, que e como a ronda aplica catorze fichas de uma vez.
        lote = os.path.join(tmp, 'lote.json')
        with open(lote, 'w', encoding='utf-8') as f:
            json.dump({'instrumento': 'Chrome do Raphael', 'em': hoje(),
                       'leituras': [{'consulta': 'patinete-eletrico', 'item': 99,
                                     'veredito': 'sem_veredito_captcha'}]}, f)
        r2 = subprocess.run([sys.executable, os.path.abspath(__file__), '--lote', lote, '--gravar'],
                            capture_output=True, text=True, env=ambiente)
        diz(r2.returncode == 0, 'o --lote com --gravar tinha de sair 0: %r' % (r2.stderr[-300:],))
        a99b = carregar(alvo)['consultas'][0]['anuncios'][0]
        diz(a99b.get('vida_veredito') == 'sem_veredito_captcha',
            'o lote tinha de gravar o veredito novo')
        diz(len(a99b.get('historico_da_vida') or []) == 1,
            'a leitura anterior tinha de descer para o historico no arquivo gravado')

        # E O LOTE SEM INSTRUMENTO NAO GRAVA NADA — leitura sem procedencia para aqui.
        lote2 = os.path.join(tmp, 'lote2.json')
        with open(lote2, 'w', encoding='utf-8') as f:
            json.dump({'em': hoje(), 'leituras': [
                {'consulta': 'patinete-eletrico', 'item': 99, 'veredito': 'vivo'}]}, f)
        r3 = subprocess.run([sys.executable, os.path.abspath(__file__), '--lote', lote2, '--gravar'],
                            capture_output=True, text=True, env=ambiente)
        diz(r3.returncode == 1 and 'sem INSTRUMENTO' in r3.stdout,
            'lote sem instrumento tinha de ser RECUSADO: %r' % (r3.stdout[-200:],))
        a99c = carregar(alvo)['consultas'][0]['anuncios'][0]
        diz(a99c.get('vida_veredito') == 'sem_veredito_captcha',
            'a recusa NAO podia ter gravado nada por cima')

    print('')
    for f in falhas:
        print('  FALHA  ' + f)
    if falhas:
        print('')
        print('REPROVADO — %d de %d afirmacoes' % (len(falhas), a))
        return 1
    print('APROVADO — %d afirmacoes, 0 falha, sem uma requisicao de rede' % a)
    return 0


def gravar_banco(banco, caminho=None):
    """O unico lugar que escreve o arquivo. O recuo sai do COLETOR (20.7)."""
    destino = caminho or BANCO
    with open(destino, 'w', encoding='utf-8') as f:
        json.dump(banco, f, ensure_ascii=False, indent=_recuo_do_banco())
        f.write('\n')
    return destino


# ----------------------------------------------------------------------- aplicar
def uma(banco, consulta_id, item_id, veredito, em, instrumento, medicao, gravar):
    consulta, anuncio = achar(banco, consulta_id, item_id)
    if consulta is None:
        print('  RECUSADO — nao existe consulta %r no banco. As que existem: %s'
              % (consulta_id, ', '.join(c.get('id') for c in banco.get('consultas') or [])))
        return 1
    ok, motivo = julgar(anuncio, veredito, em)
    if not ok:
        print('  RECUSADO — %s / %s: %s' % (consulta_id, item_id, motivo))
        return 1
    antes = (anuncio.get('vida_lida_em'), anuncio.get('vida_veredito'))
    aplicar(anuncio, veredito, em, instrumento, medicao)
    print('  %s / %s  %s -> vida_veredito=%r, vida_lida_em=%s, por %r'
          % (consulta_id, item_id,
             ('(sem leitura anterior)' if not antes[0] else '%s/%s' % antes),
             veredito, em, anuncio['vida_lida_por']))
    if veredito in PEDEM_APOSENTADORIA:
        print('       ATENCAO: %r e MOTIVO DE APOSENTADORIA, e esta ferramenta nao aposenta. '
              'O passo seguinte e `aplicar-aposentadoria-de-anuncio.py`, que tira o anuncio dos '
              'campos vivos e RECONTA a faixa e a mediana da pagina.' % veredito)
    if not gravar:
        print('       (ensaio: nada foi gravado. Repita com --gravar.)')
    return 0


def principal():
    p = argparse.ArgumentParser(add_help=True)
    p.add_argument('--conferir', action='store_true')
    p.add_argument('--pendentes', action='store_true')
    p.add_argument('--quantos', type=int, default=20,
                   help='quantos pendentes imprimir (0 = a fila inteira)')
    p.add_argument('--consulta')
    p.add_argument('--item')
    p.add_argument('--veredito', choices=VEREDITOS)
    p.add_argument('--em')
    p.add_argument('--instrumento')
    p.add_argument('--medicao')
    p.add_argument('--lote', help='JSON com uma lista de leituras: consulta, item, veredito, em')
    p.add_argument('--gravar', action='store_true')
    args = p.parse_args()

    if args.conferir:
        return conferir()

    banco = carregar()

    if args.pendentes:
        return imprimir_pendentes(banco, max(0, args.quantos))

    leituras = []
    if args.lote:
        with open(args.lote, encoding='utf-8') as f:
            lote = json.load(f)
        instrumento = lote.get('instrumento') if isinstance(lote, dict) else None
        em_do_lote = lote.get('em') if isinstance(lote, dict) else None
        itens = lote.get('leituras') if isinstance(lote, dict) else lote
        for l in itens or []:
            leituras.append({
                'consulta': l.get('consulta'),
                'item': l.get('item') or l.get('item_id'),
                'veredito': l.get('veredito'),
                'em': l.get('em') or em_do_lote,
                'instrumento': l.get('instrumento') or instrumento or args.instrumento,
                'medicao': l.get('medicao') or args.medicao,
            })
        if not leituras:
            print('  RECUSADO — o lote nao trouxe leitura nenhuma. Zero leitura aplicada nao e '
                  'zero anuncio por ler.')
            return 1
    else:
        if not (args.consulta and args.item and args.veredito and args.em and args.instrumento):
            p.error('sem --lote, sao obrigatorios: --consulta --item --veredito --em --instrumento')
        leituras.append({'consulta': args.consulta, 'item': args.item, 'veredito': args.veredito,
                         'em': args.em, 'instrumento': args.instrumento, 'medicao': args.medicao})

    antes = contar(banco)
    ruins = 0
    for l in leituras:
        if not l.get('instrumento'):
            print('  RECUSADO — %s / %s: sem INSTRUMENTO. Quem mede e a ronda, no navegador '
                  '(25.11), e leitura sem instrumento e numero sem procedencia (23.4).'
                  % (l.get('consulta'), l.get('item')))
            ruins += 1
            continue
        ruins += uma(banco, l['consulta'], l['item'], l['veredito'], l['em'],
                     l['instrumento'], l.get('medicao'), args.gravar)
    depois = contar(banco)
    print('')
    print('  publicados %d: com leitura %d -> %d, com veredito %d -> %d'
          % (depois['publicados'], antes['com_leitura'], depois['com_leitura'],
             antes['com_veredito'], depois['com_veredito']))
    if ruins:
        print('  %d leitura(s) RECUSADA(S) — nada foi gravado.' % ruins)
        return 1
    if args.gravar:
        gravar_banco(banco)
        print('  GRAVADO em %s' % BANCO)
    else:
        print('  (ensaio: nada foi gravado. Repita com --gravar.)')
    return 0


if __name__ == '__main__':
    sys.exit(principal())
