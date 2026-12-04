#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
APLICA AO BANCO O PRECO QUE UMA RONDA MEDIU NO NAVEGADOR, QUANDO A API NAO
ALCANCA MAIS AQUELE ANUNCIO — A TERCEIRA IRMA DE `aplicar-foto-remedida.py` E
`aplicar-aposentadoria-de-anuncio.py` (04/12/2026).

    python3 ferramentas/aplicar-preco-remedido.py --conferir      # SEM REDE
    python3 ferramentas/aplicar-preco-remedido.py \
        --consulta patinete-eletrico --item 22294726082 \
        --preco 1661.92 --em 2026-12-04 \
        --instrumento "Chrome do Raphael" --medicao "..."         # mostra o que mudaria
    ... mais --gravar                                             # grava

O QUE ELA EXISTE PARA FECHAR, E E O ITEM 2 DO DESPACHO DA RONDA DE 04/12/2026
=============================================================================
A ronda daquele dia abriu as dez fichas publicadas e achou UMA divergencia de
preco em nove medidas: `22294726082` (loja `945531325`) com banco **R$ 1.584,02**
contra loja **R$ 1.661,92** sem cupom, **+4,9%**, com as outras oito casando no
centavo. O "pronto quando" do despacho pede o `preco_numero` e o
`preco_colhido_em` daquele anuncio **recoletados** e a faixa da pagina recontada.

**E O CANAL QUE RECOLETARIA NAO ALCANCA ESSE ANUNCIO, E ISSO ESTA MEDIDO AQUI.**
O `conferir-divergencia-de-preco.py` ja documenta que a rota `productOfferV2` por
`itemId` desta conta devolve `wrong type`, e que o canal que responde e a busca
por PALAVRA-CHAVE, que traz as 20 primeiras ofertas. Em 04/12/2026 as 16h2xZ este
anuncio saiu dessa janela: o proprio portao o marcou `nao relido (saiu das 20
primeiras da chave)`, e uma varredura desta nuvem na mesma passada tentou **cinco
chaves em duas paginas cada** — `patinete eletrico adulto`, `patinete eletrico
scooter adulto`, `patinete eletrico scooter`, `patinete eletrico dobravel adulto`
e `patinete eletrico 150w` — com **zero** ocorrencia do `item_id` em 10 leituras
(duas delas perdidas para `error [10000]: System Error` nas quatro tentativas).
Logo: **nao existe recoleta por API para este anuncio hoje.** Dizer "recoletado"
sem canal seria a familia do numero de tela digitado.

O QUE EXISTE E UMA MEDICAO, E ELA E A DA RONDA — E E EXATAMENTE A DIVISAO DA
25.11: *"quem MEDE o esgotado e a ronda, no navegador; quem APLICA e a Fundacao"*.
Preco e dado do banco, portanto 19.2, portanto despacho; e esta ferramenta e o
lado de aplicar. Por isso ela EXIGE a prosa da medicao e o nome do INSTRUMENTO na
linha de comando, em vez de inventar qualquer um dos dois.

POR QUE UMA FERRAMENTA E NAO UMA EDICAO A MAO
=============================================
A 25.11 ja escreveu a regra para a irma: *"o conserto e ferramenta e nao edicao a
mao: link de afiliado apodrece (25.1), isto vai acontecer em toda ilha, e o
conserto a mao mexe em meia duzia de lugares do mesmo arquivo e erra calado no que
nao tocar"*. **Preco apodrece pelo mesmo motivo e em mais lugares que o link.** Um
preco mexe em: o campo do anuncio, a `faixa` e a `mediana` do `resumo` (que a
pagina publica em prosa), a ORDEM dos cartoes (que sai do preco em parte da
regua), e as duas copias do item na vitrine — o `cartoes` e o `linhas`. Esta
ferramenta troca UM campo de preco, chama o `recontar_resumo` do COLETOR (nunca
uma copia dele) e IMPRIME cada troca (secao 8).

A DATA DO PRECO GANHA CAMPO PROPRIO, E ELA E A METADE QUE ESTE ARQUIVO ENSINA
=============================================================================
O `gerar-vitrine-de-produto.py` derivava `preco_colhido_em` de `coletado_em`, o
campo que marca a coleta do registro INTEIRO. Isso estava certo enquanto preco e
foto e titulo chegavam sempre na mesma passada — e o proprio comentario dele ja
previa o dia em que nao chegariam: *"o campo e por LINHA e nao da pagina, porque
e o anuncio que tem data de leitura; vitrine recolhida em duas passadas nao tera"*.
Hoje e esse dia, e um andar abaixo do que ele imaginou: **nao e a pagina lida em
duas passadas, e o MESMO anuncio com preco de hoje e foto de dois dias atras.**

Escrever `coletado_em: 2026-12-04` para publicar a data do preco afirmaria que a
FOTO e o TITULO foram relidos hoje, e nao foram. Entao o preco passa a ter data
propria, `preco_colhido_em` no anuncio, e o gerador a prefere quando ela existe —
`a.get('preco_colhido_em') or a['coletado_em']`. **Uma grandeza, um campo, uma
data.** E a mesma licao que o `mudou_em` do manifest aprendeu em 23/11: campo que
carrega duas grandezas publica a errada, e publica calado.

A MEDICAO VELHA NAO E APAGADA (o molde da `aplicar-foto-remedida.py`): o preco
que sai desce para `historico_do_preco`, com o valor, a data que ele carregava, a
data de hoje e o INSTRUMENTO que o substituiu. Medicao nao se reescreve.

O QUE ELA NAO FAZ, DE PROPOSITO
===============================
- **nao aposenta e nao escolhe anuncio novo.** Preco que andou nao e anuncio
  morto: quem morreu sai pela `aplicar-aposentadoria-de-anuncio.py`, e quem entra
  no carrossel e o `gerar-vitrine-de-produto.py`.
- **nao mede nada.** Sem rede, por desenho. O teste de preco da Shopee nao e
  exercitavel desta nuvem pelos tres canais que a irma mediu em 02/12 (`curl` na
  ficha traz 160 KB sem um `R$`, o Chromium daqui serve corpo vazio, e a rota por
  `itemId` responde `wrong type`), e grampear numero que esta nuvem nao pode ver
  e a 25.4-b.1 ao pe da letra.
- **nao reescreve a prosa da pagina.** A faixa e a mediana da tela saem do
  `resumo`, recontado aqui; a frase e montada pelo gerador.
- **nao mexe em `ofertas_lidas` nem em `ofertas_recusadas`**, que sao fato da
  coleta do dia em que ela aconteceu.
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
BANCO = os.path.join(RAIZ, 'dados', 'anuncios-por-consulta.json')
COLETOR = os.path.join(AQUI, 'coletar-por-consulta.py')
GERADOR = os.path.join(AQUI, 'gerar-vitrine-de-produto.py')

DATA_ISO = re.compile(r'^\d{4}-\d{2}-\d{2}$')

# O TETO DE SANIDADE DO NUMERO DIGITADO. Nao e regua de divergencia — essa e do
# `conferir-divergencia-de-preco.py`, com teto de 10% e a medicao que o pagou.
# Aqui o que se protege e do DEDO: preco digitado com uma virgula fora de lugar
# entra como 16.619,20 e a faixa da pagina publica isso sem reclamar. O limite e
# de ORDEM DE GRANDEZA de proposito (nada entre 1/4 e 4x do que estava), porque
# preco que andou de verdade cabe folgado nele e erro de digitacao nao cabe.
FATOR_MINIMO = 0.25
FATOR_MAXIMO = 4.0


def _modulo(nome, caminho):
    espec = importlib.util.spec_from_file_location(nome, caminho)
    mod = importlib.util.module_from_spec(espec)
    espec.loader.exec_module(mod)
    return mod


def _coletor():
    """O DONO da recontagem do `resumo`, importado e NUNCA copiado (20.7)."""
    return _modulo('coletar_por_consulta', COLETOR)


def _recuo_do_banco():
    """O recuo sai da constante do COLETOR, nunca de um numero aqui — a licao de
    19/11/2026, quando duas ferramentas gravaram o mesmo arquivo com recuos
    diferentes e um diff de 2.100 linhas de recuo esconderam a troca de verdade."""
    return _coletor().RECUO_DO_BANCO


def carregar():
    with open(BANCO, encoding='utf-8') as f:
        return json.load(f)


def hoje():
    return date.today().isoformat()


# --------------------------------------------------------------------- a regua
def julgar(anuncio, preco_novo, em):
    """(ok, motivo). O anuncio aceita este preco medido?

    As cinco condicoes, e as cinco sao sobre o estado de HOJE do registro mais o
    numero que chegou. Elas estao aqui, numa funcao so, porque o autoteste as
    exercita uma por uma — regua espalhada pelo caminho de gravar e regua que so
    falha no dia em que alguem grava.
    """
    if not anuncio.get('serve'):
        return False, ('o anuncio nao SERVE: preco de anuncio recusado nao vai para a '
                       'tela, logo nao ha faixa que ele mova')
    atual = anuncio.get('preco')
    if atual is None:
        return False, ('o anuncio esta SEM preco no banco: isto nao e preco que andou, e '
                       'registro incompleto — e bloco de coleta, nao desta ferramenta')
    if preco_novo is None or preco_novo <= 0:
        return False, 'preco medido tem de ser um numero maior que zero'
    if not DATA_ISO.match(em or ''):
        return False, 'a data da medicao tem de ser AAAA-MM-DD'
    if em > hoje():
        return False, 'a data da medicao esta no FUTURO (%s > %s)' % (em, hoje())
    if not (float(atual) * FATOR_MINIMO <= preco_novo <= float(atual) * FATOR_MAXIMO):
        return False, ('preco medido (%.2f) esta fora da ordem de grandeza do que estava '
                       '(%.2f): entre %.2f e %.2f. Virgula fora de lugar entra calada na '
                       'faixa publicada, entao aqui ela para'
                       % (preco_novo, float(atual), float(atual) * FATOR_MINIMO,
                          float(atual) * FATOR_MAXIMO))
    if abs(float(atual) - preco_novo) < 0.005:
        return False, 'nada a fazer: o banco ja tem esse preco no centavo'
    return True, 'preco medido aceito'


def arquivar_preco(anuncio, instrumento):
    """O preco que sai desce para o historico, e NAO e apagado."""
    historico = anuncio.setdefault('historico_do_preco', [])
    historico.append({
        'preco': anuncio.get('preco'),
        'colhido_em': anuncio.get('preco_colhido_em') or anuncio.get('coletado_em'),
        'arquivado_em': hoje(),
        'arquivado_por': 'aplicar-preco-remedido.py, com o preco de hoje medido em %s'
                         % instrumento,
    })
    return historico


def aplicar(anuncio, preco_novo, em, instrumento, medicao):
    """As trocas no anuncio, e so no anuncio. O `resumo` e do coletor."""
    arquivar_preco(anuncio, instrumento)
    anuncio['preco'] = round(float(preco_novo), 2)
    anuncio['preco_colhido_em'] = em
    anuncio['preco_medido_por'] = '%s; %s' % (instrumento, medicao)
    return anuncio


# ------------------------------------------------------------------- o portao
def conferir():
    """SEM REDE. Exercita a regua ramo por ramo, num mundo fabricado, e cobra do
    GERADOR a linha que faz a data propria chegar a tela.

    A licao que este portao herda pronta esta no cabecalho da
    `aplicar-aposentadoria-de-anuncio.py`: o autoteste dela aprovava 81
    afirmacoes lendo linhas que JA estavam no banco, e o unico caminho que GRAVA
    morria em `TypeError` — *"a regua existia e nao tinha falhado porque nao tinha
    rodado"*. Entao aqui o portao CHAMA `aplicar()` e `julgar()`, nunca uma copia
    delas, e o mundo e fabricado para o arquivo de verdade nao ser tocado.
    """
    a, falhas = 0, []

    def diz(cond, frase):
        nonlocal a
        a += 1
        if not cond:
            falhas.append(frase)

    print('PORTAO DA `aplicar-preco-remedido.py` — RODAMETRIA (sem rede)')

    base = {'item_id': 1, 'shop_id': 2, 'titulo': 'ficha de mentira',
            'preco': 1000.0, 'coletado_em': '2026-12-02', 'serve': True}

    # 1. OS RAMOS DA REGUA, um por um.
    ok, _ = julgar(dict(base, serve=False), 1100.0, '2026-12-04')
    diz(not ok, 'anuncio que nao serve tinha de ser recusado')
    ok, _ = julgar(dict(base, preco=None), 1100.0, '2026-12-04')
    diz(not ok, 'anuncio sem preco no banco tinha de ser recusado')
    ok, _ = julgar(base, 0, '2026-12-04')
    diz(not ok, 'preco zero tinha de ser recusado')
    ok, _ = julgar(base, 1100.0, '04/12/2026')
    diz(not ok, 'data fora do AAAA-MM-DD tinha de ser recusada')
    ok, _ = julgar(base, 1100.0, '2099-01-01')
    diz(not ok, 'data no futuro tinha de ser recusada')
    ok, motivo = julgar(base, 11000.0, '2026-12-04')
    diz(not ok and 'ordem de grandeza' in motivo,
        'preco 11x maior tinha de ser recusado pela ordem de grandeza')
    ok, _ = julgar(base, 1000.001, '2026-12-04')
    diz(not ok, 'preco igual no centavo tinha de ser recusado como "nada a fazer"')
    ok, _ = julgar(base, 1100.0, '2026-12-04')
    diz(ok, 'preco 10% acima, data de hoje ou de ontem: tinha de ser ACEITO')
    ok, _ = julgar(base, 500.0, '2026-12-04')
    diz(ok, 'preco que CAIU tinha de ser aceito: a ferramenta nao tem lado')

    # 2. A APLICACAO, num mundo fabricado — e o arquivo de verdade nao e tocado.
    mundo = dict(base)
    aplicar(mundo, 1661.92, '2026-12-04', 'Chrome do Raphael', 'duas leituras sem CAPTCHA')
    diz(mundo['preco'] == 1661.92, 'o preco novo tinha de estar no registro')
    diz(mundo['preco_colhido_em'] == '2026-12-04',
        'a data do preco tinha de ser a da MEDICAO, nunca a de hoje nem a do registro')
    diz(mundo['coletado_em'] == '2026-12-02',
        'o `coletado_em` do registro NAO se move: foto e titulo nao foram relidos')
    diz(len(mundo['historico_do_preco']) == 1,
        'o preco que saiu tinha de descer para o historico')
    h = mundo['historico_do_preco'][0]
    diz(h['preco'] == 1000.0 and h['colhido_em'] == '2026-12-02',
        'o historico tinha de guardar o valor E a data que ele carregava')
    diz('Chrome do Raphael' in (mundo.get('preco_medido_por') or ''),
        'o instrumento tinha de ficar escrito no registro')
    # segunda passada: o historico CRESCE e nao substitui
    aplicar(mundo, 1700.00, '2026-12-05', 'Chrome do Raphael', 'terceira leitura')
    diz(len(mundo['historico_do_preco']) == 2, 'o historico tinha de CRESCER, nao substituir')
    diz(mundo['historico_do_preco'][1]['colhido_em'] == '2026-12-04',
        'a segunda linha do historico tinha de guardar a data da medicao anterior, '
        'nao a do `coletado_em`')

    # 3. A LINHA DO GERADOR, cobrada na FONTE. Sem ela a data propria fica no
    #    banco e nunca chega a tela — defeito que nenhum portao de ar pegaria,
    #    porque a tela continuaria servindo uma data verdadeira, so que a errada.
    fonte = open(GERADOR, encoding='utf-8').read()
    diz("a.get('preco_colhido_em') or a['coletado_em']" in fonte,
        'o `gerar-vitrine-de-produto.py` tem de PREFERIR o `preco_colhido_em` do '
        'anuncio; sem essa linha a data propria nao chega a tela')

    # 4. O DONO DA RECONTAGEM EXISTE, e o nome dele nao e derivado de cabeca —
    #    a familia da chamada inexistente que custou tela branca na F3 em 06/11.
    col = _coletor()
    diz(hasattr(col, 'recontar_resumo'),
        '`recontar_resumo` tem de existir no coletor: e ele que reconta a faixa')
    diz(isinstance(getattr(col, 'RECUO_DO_BANCO', None), int),
        '`RECUO_DO_BANCO` tem de existir no coletor: o recuo nao se digita aqui')

    # 5. O BANCO DE VERDADE nao ficou com preco sem data de preco onde a
    #    ferramenta passou, e todo historico tem as quatro chaves.
    banco = carregar()
    for bloco in banco['consultas']:
        for an in bloco.get('anuncios') or []:
            if 'preco_colhido_em' in an:
                diz(DATA_ISO.match(str(an['preco_colhido_em'])) is not None,
                    '%s/%s: `preco_colhido_em` tem de ser AAAA-MM-DD'
                    % (bloco['id'], an['item_id']))
            for linha in an.get('historico_do_preco') or []:
                diz(set(linha) == {'preco', 'colhido_em', 'arquivado_em', 'arquivado_por'},
                    '%s/%s: linha de `historico_do_preco` com chaves fora do molde: %s'
                    % (bloco['id'], an['item_id'], sorted(linha)))

    print()
    for f in falhas:
        print('FALHA: %s' % f)
    print('\n%d afirmacao(oes), %d falha(s).' % (a, len(falhas)))
    print('REPROVADO' if falhas else 'APROVADO')
    return 1 if falhas else 0


# ------------------------------------------------------------------- o trabalho
def remedir(args):
    banco = carregar()
    col = _coletor()
    bloco = None
    for b in banco['consultas']:
        if b['id'] == args.consulta:
            bloco = b
    if bloco is None:
        print('REPROVADO: consulta %r nao esta no banco' % args.consulta)
        return 1

    alvo = [x for x in bloco['anuncios'] if int(x['item_id']) == args.item]
    if not alvo:
        if args.item in col.ids_em_quarentena(bloco):
            print('REPROVADO: o item %d esta APOSENTADO nesta consulta. Preco de anuncio '
                  'em quarentena nao vai para a tela.' % args.item)
            return 1
        print('REPROVADO: item %d nao esta nos anuncios de %s' % (args.item, args.consulta))
        return 1
    an = alvo[0]

    ok, motivo = julgar(an, args.preco, args.em)
    if not ok:
        print('REPROVADO: %s' % motivo)
        return 1
    if not (args.instrumento or '').strip():
        print('REPROVADO: --instrumento e obrigatorio. Esta ferramenta nao mede: ela '
              'aplica o que outro instrumento mediu, e quem le o banco tem de saber qual.')
        return 1
    if not (args.medicao or '').strip():
        print('REPROVADO: --medicao e obrigatoria (a prosa do que foi medido, 25.11).')
        return 1

    antes_preco = an['preco']
    antes_data = an.get('preco_colhido_em') or an.get('coletado_em')

    print('REMEDINDO o preco do item %d da consulta %s:' % (args.item, args.consulta))
    print('  - %s' % an['titulo'][:70])
    print('  - preco: R$ %.2f (de %s)  ->  R$ %.2f (de %s)'
          % (antes_preco, antes_data, args.preco, args.em))
    delta = (args.preco - antes_preco) / antes_preco * 100.0
    print('  - divergencia que isto fecha: %+.1f%%' % delta)
    print('  - instrumento: %s' % args.instrumento)
    print('  - `coletado_em` do registro NAO muda (%s): foto e titulo nao foram relidos.'
          % an.get('coletado_em'))

    aplicar(an, args.preco, args.em, args.instrumento, args.medicao)

    r = bloco['resumo']
    guardados = ('ofertas_que_servem', 'ofertas_com_link_de_afiliado', 'ofertas_aposentadas',
                 'numero_proprio', 'motivo_sem_numero_proprio',
                 'contagem_de_rotulo_de_potencia', 'abre_o_portao_da_30_2')
    antes = {k: json.loads(json.dumps(r.get(k))) for k in guardados}
    col.recontar_resumo(bloco)
    mexeu = False
    for campo in guardados:
        if antes[campo] != r.get(campo):
            print('  - %s: %r -> %r' % (campo, antes[campo], r.get(campo)))
            mexeu = True
    if not mexeu:
        print('  - o `resumo` nao mudou: este preco nao era limite da faixa nem a mediana.')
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
    p = argparse.ArgumentParser(description='Aplica preco medido fora desta nuvem.')
    p.add_argument('--conferir', action='store_true', help='portao, sem rede')
    p.add_argument('--consulta')
    p.add_argument('--item', type=int)
    p.add_argument('--preco', type=float, help='o preco medido, em reais')
    p.add_argument('--em', help='data da MEDICAO, aaaa-mm-dd')
    p.add_argument('--instrumento', help='o que mediu (ex.: "Chrome do Raphael")')
    p.add_argument('--medicao', help='a prosa do que foi medido (25.11)')
    p.add_argument('--gravar', action='store_true')
    a = p.parse_args()

    if a.conferir:
        return conferir()
    if not a.consulta or a.item is None or a.preco is None or not a.em:
        p.error('--consulta, --item, --preco e --em sao obrigatorios '
                '(ou use --conferir)')
    return remedir(a)


if __name__ == '__main__':
    sys.exit(main())
