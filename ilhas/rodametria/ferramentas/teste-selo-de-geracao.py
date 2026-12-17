#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""O SELO `gerado_em` SO ANDA QUANDO O CONTEUDO ANDA (sem rede)

    python3 ferramentas/teste-selo-de-geracao.py

POR QUE ELE EXISTE, E O NUMERO QUE O PAGOU
==========================================
Medido no AR em 17/12/2026. A recoleta daquele dia rodou os tres geradores de
ferramenta, como a receita do `teste-idade-do-preco-da-ferramenta.py` manda. O
`diff` mostrou que `f1-respostas.json` e `f3-respostas.json` mudaram **UMA linha
cada** — o proprio selo, de `2026-12-08` para `2026-12-17` — e nada mais. Nenhuma
resposta da F1 ou da F3 mudou.

**E isso nao ficou no arquivo:** `/para-lojas/` publica como `dateModified` a data
mais recente entre o `gerado_em` da camada declarada e o da tabela da F1 (filtro
`rodametria_data_da_pagina`, em `snippets/rodametria-selo.php`). A pagina foi ao
ar afirmando ao Google que mudou em 17/12 com o corpo de 08/12, e quem a acusou
foi o `conferir-no-ar.py`, na regua do frescor fabricado — nao um portao sem
rede, porque nenhum deles comparava o selo gravado com o conteudo gravado.

O QUE ESTE PORTAO MEDE, e sao as DUAS metades
=============================================
1. A REGRA, em mundos fabricados: `selo_a_gravar` preserva o selo velho quando so
   o selo mudaria, e deixa o selo novo entrar quando o conteudo muda. Mundos
   fabricados porque a secao 8 manda: "todo caso que o ESQUEMA permite e o banco
   ainda nao tem e um caso que a regua precisa tratar HOJE".
2. OS TRES GERADORES CHAMAM A REGRA, lido no ARQUIVO e nao no comportamento. A
   secao 8 e literal sobre isto: "comportamento igual no dado de hoje nao e prova
   de regua unica; e a ausencia de contraexemplo confundida com prova" — os tres
   dariam a MESMA resposta hoje mesmo se um deles tivesse a sua propria copia.

A TERCEIRA METADE, DE FATIA (17/12/2026, 16h4xZ)
===============================================
A trava de cima impede o caso em que NADA muda. Ela nao impede o caso em que muda
a parte do banco que a pagina **nao serve**: `/para-lojas/` e feita de
`widget.json` e de DUAS fatias de `f1-respostas.json` (`tabela_regra` e
`constantes_usadas`), e o filtro pendurava o `gerado_em` do banco inteiro. Entao
este portao fabrica tambem O MUNDO QUE O DESPACHO PEDIU — *a F1 muda uma resposta
sem `/para-lojas/` mudar um byte* — e o contrario dele, que e o que impede a
regua de virar "a data nunca anda".

E ELE NAO COBRA QUE O SELO SEJA DE HOJE: cobrar isso seria o defeito ao contrario
— a regua que reprova a pagina certa todo dia seguinte ao que ela foi gerada, que
e exatamente o motivo pelo qual os tres `--conferir` tiram o selo da comparacao.
"""

import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
ILHA = os.path.dirname(AQUI)
sys.path.insert(0, os.path.join(ILHA, 'regras'))

import selo_de_geracao as S  # noqa: E402

GERADORES = ('gerar-f1.py', 'gerar-f2.py', 'gerar-f3.py')


def main():
    print('O SELO `gerado_em` SO ANDA QUANDO O CONTEUDO ANDA — RODAMETRIA (sem rede)')
    print()
    afirmacoes, falhas = 0, []

    def exigir(condicao, frase):
        nonlocal afirmacoes
        afirmacoes += 1
        if condicao:
            print('  . %s' % frase)
        else:
            falhas.append(frase)
            print('  X %s' % frase)

    def texto(d):
        return json.dumps(d, ensure_ascii=False, indent=2) + '\n'

    # ---- MUNDO 1: O MEDIDO EM 17/12/2026. So o selo mudaria -> ele NAO anda.
    antigo = texto({'ferramenta': 'F1', 'gerado_em': '2026-12-08', 'tabela': [1, 2, 3]})
    novo = {'ferramenta': 'F1', 'gerado_em': '2026-12-17', 'tabela': [1, 2, 3]}
    saida, mudou = S.selo_a_gravar(novo, antigo)
    exigir(not mudou and saida['gerado_em'] == '2026-12-08',
           'MUNDO MEDIDO 17/12 (so o selo mudaria): o selo FICA em 2026-12-08 e o arquivo nao e '
           'reescrito (selo=%s, mudou=%s)' % (saida['gerado_em'], mudou))

    # ---- MUNDO 2: O CONTROLE. Conteudo mudou -> o selo de hoje ENTRA.
    # Sem este mundo, "nunca mover o selo" passaria no mundo 1 e seria pior que o
    # defeito: a pagina pararia de dizer que mudou no dia em que mudou de verdade.
    novo2 = {'ferramenta': 'F2', 'gerado_em': '2026-12-17', 'tabela': [1, 2, 4]}
    saida2, mudou2 = S.selo_a_gravar(novo2, texto({'ferramenta': 'F2',
                                                   'gerado_em': '2026-12-08',
                                                   'tabela': [1, 2, 3]}))
    exigir(mudou2 and saida2['gerado_em'] == '2026-12-17',
           'CONTROLE — o conteudo mudou: o selo de HOJE entra (selo=%s, mudou=%s). A regra e '
           '"so anda quando anda", nunca "nunca anda"' % (saida2['gerado_em'], mudou2))

    # ---- MUNDO 3: A ORDEM DAS CHAVES NAO E CONTEUDO.
    saida3, mudou3 = S.selo_a_gravar(
        {'b': 2, 'a': 1, 'gerado_em': '2026-12-17'},
        texto({'a': 1, 'b': 2, 'gerado_em': '2026-12-08'}))
    exigir(not mudou3 and saida3['gerado_em'] == '2026-12-08',
           'as MESMAS chaves em outra ordem sao o mesmo arquivo: o selo nao anda por '
           'serializacao')

    # ---- MUNDO 4: ARQUIVO QUE NAO EXISTE conta como MUDOU.
    # O mundo de ZERO escrito EXPLICITO, e nao caindo num `else` escrito para
    # outra pergunta — a cicatriz de 17/11/2026 da secao 8.
    saida4, mudou4 = S.selo_a_gravar({'a': 1, 'gerado_em': '2026-12-17'}, None)
    exigir(mudou4 and saida4['gerado_em'] == '2026-12-17',
           'arquivo INEXISTENTE conta como mudou e grava com o selo de hoje: preservar selo que '
           'ninguem leu seria inventar data')

    # ---- MUNDO 5: ARQUIVO ILEGIVEL tambem conta como MUDOU, e nao estoura.
    saida5, mudou5 = S.selo_a_gravar({'a': 1, 'gerado_em': '2026-12-17'}, '{ isto nao e json')
    exigir(mudou5 and saida5['gerado_em'] == '2026-12-17',
           'arquivo ILEGIVEL conta como mudou, sem excecao: JSON quebrado em disco nao emprega '
           'ninguem como fonte de data')

    # ---- MUNDO 6: ARQUIVO ANTIGO SEM O SELO conta como MUDOU.
    saida6, mudou6 = S.selo_a_gravar({'a': 1, 'gerado_em': '2026-12-17'}, texto({'a': 1}))
    exigir(mudou6 and saida6['gerado_em'] == '2026-12-17',
           'arquivo sem o campo `gerado_em` conta como mudou: nao ha selo velho para preservar')

    # ---- MUNDO 7: A REGUA VELHA, OBRIGADA A DISCORDAR NO MUNDO 1 (20.8).
    # A velha era "grava sempre com o selo de hoje", e era literalmente a linha
    # que estes tres geradores tinham ate as 14h3xZ de 17/12/2026.
    velho_selo = dict(novo)['gerado_em']
    exigir(velho_selo == '2026-12-17' and saida['gerado_em'] == '2026-12-08',
           'a regua VELHA ("grava sempre com o selo de hoje") gravaria 2026-12-17 no mundo 1 e a '
           'NOVA grava 2026-12-08: as duas discordam, logo o conserto e medido')

    # ---- MUNDO 8: AS FUNCOES PURAS, na borda.
    exigir(S.mudou_fora_do_selo(texto({'a': 1, 'gerado_em': 'x'}),
                                texto({'a': 1, 'gerado_em': 'y'})) is False,
           'BORDA: dois textos que diferem SO no selo nao mudaram')
    exigir(S.mudou_fora_do_selo(texto({'a': 1, 'gerado_em': 'x'}),
                                texto({'a': 2, 'gerado_em': 'x'})) is True,
           'BORDA: dois textos que diferem fora do selo mudaram')
    exigir(S.sem_o_selo('nao e json') is None,
           'BORDA: `sem_o_selo` devolve None em texto que nao e JSON, em vez de estourar')

    # ---- MUNDOS DE FATIA: O QUE O DESPACHO DAS 14h0xZ PEDIU, FABRICADO.
    # `/para-lojas/` e feita de DUAS fatias de `f1-respostas.json` e de mais nada
    # daquele banco. Os mundos abaixo sao o banco da F1 em miniatura: a fatia que
    # a pagina serve, uma resposta que ela NAO serve, e o selo.
    FATIAS_DA_LOJA = {'tabela_e_constantes_da_regra': ('tabela_regra', 'constantes_usadas')}

    def banco_f1(tabela, resposta, selo, fatias=None):
        d = {'id': 'f1-respostas', 'gerado_em': selo,
             'tabela_regra': tabela, 'constantes_usadas': {'c': 1},
             'respostas': resposta}
        if fatias is not None:
            d['fatias_mudaram_em'] = fatias
        return d

    tabela_de_ontem = [{'categoria': 'ciclomotor', 'potencia_w': '4.000'}]
    em_disco = texto(banco_f1(tabela_de_ontem, [1, 2, 3], '2026-12-08',
                              {'tabela_e_constantes_da_regra': '2026-12-08'}))

    # MUNDO 9 — O MUNDO DO DESPACHO: a F1 muda UMA RESPOSTA e a tabela nao muda.
    # O selo do ARQUIVO anda (ele mudou mesmo) e o da FATIA fica — e e o da fatia
    # que `/para-lojas/` publica.
    s9, m9 = S.selos_a_gravar(banco_f1(tabela_de_ontem, [1, 2, 9], '2026-12-17'),
                              em_disco, FATIAS_DA_LOJA)
    exigir(m9 and s9['gerado_em'] == '2026-12-17'
           and s9['fatias_mudaram_em']['tabela_e_constantes_da_regra'] == '2026-12-08',
           'MUNDO DO DESPACHO (a F1 muda uma RESPOSTA, a tabela nao): o selo do ARQUIVO anda para '
           '2026-12-17 e o da FATIA FICA em 2026-12-08 — `/para-lojas/` nao diz que mudou '
           '(arquivo=%s, fatia=%s)' % (s9['gerado_em'],
                                       s9['fatias_mudaram_em']['tabela_e_constantes_da_regra']))

    # MUNDO 10 — O CONTROLE, e sem ele o conserto seria "a data nunca anda".
    # A Resolucao Contran muda, a tabela e regravada: a fatia TEM de andar.
    s10, m10 = S.selos_a_gravar(
        banco_f1([{'categoria': 'ciclomotor', 'potencia_w': '5.000'}], [1, 2, 3], '2026-12-17'),
        em_disco, FATIAS_DA_LOJA)
    exigir(m10 and s10['fatias_mudaram_em']['tabela_e_constantes_da_regra'] == '2026-12-17',
           'CONTROLE — a TABELA mudou (a resolucao mudaria assim): a fatia anda para 2026-12-17 '
           '(fatia=%s)' % s10['fatias_mudaram_em']['tabela_e_constantes_da_regra'])

    # MUNDO 11 — A OUTRA CHAVE DA MESMA FATIA. `constantes_usadas` carrega o
    # `verificado_em` que a pagina IMPRIME: reler a fonte muda o que ela serve.
    s11, _ = S.selos_a_gravar(
        banco_f1(tabela_de_ontem, [1, 2, 3], '2026-12-17'), 
        texto(banco_f1(tabela_de_ontem, [1, 2, 3], '2026-12-08',
                       {'tabela_e_constantes_da_regra': '2026-12-08'})).replace(
            '"c": 1', '"c": 0'),
        FATIAS_DA_LOJA)
    exigir(s11['fatias_mudaram_em']['tabela_e_constantes_da_regra'] == '2026-12-17',
           'a fatia e as DUAS chaves: mexer so em `constantes_usadas` tambem a move '
           '(fatia=%s)' % s11['fatias_mudaram_em']['tabela_e_constantes_da_regra'])

    # MUNDO 12 — NADA MUDOU: nem o arquivo nem a fatia, e o arquivo nao e reescrito.
    s12, m12 = S.selos_a_gravar(banco_f1(tabela_de_ontem, [1, 2, 3], '2026-12-17'),
                                em_disco, FATIAS_DA_LOJA)
    exigir(not m12 and s12['gerado_em'] == '2026-12-08'
           and s12['fatias_mudaram_em']['tabela_e_constantes_da_regra'] == '2026-12-08',
           'nada mudou: os DOIS relogios ficam em 2026-12-08 e o arquivo nao e reescrito')

    # MUNDO 13 — A FATIA QUE O DISCO NAO DECLARA OBRIGA A GRAVAR, E O SELO DO
    # ARQUIVO NAO ANDA. E o mundo medido as 16h4xZ de 17/12: o gerador rodou com
    # `FATIAS` pela primeira vez, disse "ja estava em dia" e gravou NADA, entao o
    # campo nunca nasceria. Campo derivado que aparece nao e resposta que mudou.
    sem_campo = texto(banco_f1(tabela_de_ontem, [1, 2, 3], '2026-12-08'))
    s13, m13 = S.selos_a_gravar(banco_f1(tabela_de_ontem, [1, 2, 3], '2026-12-17'),
                                sem_campo, FATIAS_DA_LOJA)
    exigir(m13 and s13['gerado_em'] == '2026-12-08'
           and s13['fatias_mudaram_em']['tabela_e_constantes_da_regra'] == '2026-12-08',
           'fatia AUSENTE do disco obriga a gravar (mudou=%s) e semeia com o selo do ARQUIVO, '
           'nao com hoje: o selo fica em %s e a fatia nasce em %s'
           % (m13, s13['gerado_em'],
              s13['fatias_mudaram_em']['tabela_e_constantes_da_regra']))

    # MUNDO 14 — O SEGUNDO RELOGIO SAI DA COMPARACAO. Sem isto o proprio campo
    # faria o arquivo "mudar" todo dia: a mordida da propria cauda.
    exigir(S.mudou_fora_do_selo(
        texto(banco_f1(tabela_de_ontem, [1], 'x', {'tabela_e_constantes_da_regra': '2026-12-17'})),
        texto(banco_f1(tabela_de_ontem, [1], 'x', {'tabela_e_constantes_da_regra': '2026-12-08'}))
    ) is False,
           'BORDA: dois textos que diferem SO em `fatias_mudaram_em` nao mudaram — o campo '
           'derivado e um RELOGIO, como o selo')

    # MUNDO 15 — `fatias` VAZIO nao cria o campo: banco sem consumidor de fatia
    # nao ganha campo que ninguem le. O mundo de ZERO escrito EXPLICITO.
    s15, _ = S.selos_a_gravar({'a': 1, 'gerado_em': '2026-12-17'}, None, {})
    exigir('fatias_mudaram_em' not in s15,
           'BORDA: `fatias` vazio nao cria `fatias_mudaram_em` — a F2 e a F3 seguem como estavam')

    # MUNDO 16 — CHAVE AUSENTE NAO E CHAVE NULA, e os dois mundos existem no
    # esquema desta ilha (`por_que_nao: null` mora dentro do banco da F1).
    exigir(S.fatia_de({'a': 1}, ('a', 'b')) != S.fatia_de({'a': 1, 'b': None}, ('a', 'b')),
           'BORDA: `b` ausente e `b: null` sao fatias DIFERENTES — a pagina os serve diferente')

    # ---- E AS DUAS PONTAS DO NOME DA FATIA TEM DE DIZER A MESMA PALAVRA.
    # O gerador declara as CHAVES, o snippet le a DATA pronta, e a unica coisa
    # que viaja entre os dois e o NOME. Nome que so uma ponta conhece quebra
    # calado: o filtro devolveria `''` para sempre e a pagina publicaria a data
    # da camada declarada sem ninguem ver.
    fonte_ger = open(os.path.join(AQUI, 'gerar-f1.py'), encoding='utf-8').read()
    nomes_ger = re.findall(r'^\s{4}"([a-z0-9_]+)":\s*\(', fonte_ger, re.M)
    exigir(len(nomes_ger) == 1,
           'gerar-f1.py declara EXATAMENTE uma fatia em `FATIAS` (achei %d)' % len(nomes_ger))
    fonte_php = open(os.path.join(ILHA, 'snippets', 'rodametria-selo.php'),
                     encoding='utf-8').read()
    m_php = re.search(r"define\(\s*'RODAMETRIA_SELO_FATIA_F1'\s*,\s*'([^']+)'\s*\)", fonte_php)
    exigir(m_php is not None,
           'rodametria-selo.php define `RODAMETRIA_SELO_FATIA_F1`')
    if m_php and nomes_ger:
        exigir(m_php.group(1) == nomes_ger[0],
               'o NOME da fatia e o MESMO nas duas pontas: gerador diz %r e snippet diz %r'
               % (nomes_ger[0], m_php.group(1)))
    exigir('$f1[\'gerado_em\']' not in fonte_php,
           'rodametria-selo.php NAO le mais `gerado_em` do banco da F1 em lugar nenhum — cair '
           'nele seria voltar ao defeito, e calado')
    exigir('fatias_mudaram_em' in fonte_php,
           'rodametria-selo.php le `fatias_mudaram_em`')

    # ---- A SEGUNDA METADE: OS TRES GERADORES CHAMAM A REGRA, LIDO NO ARQUIVO.
    # Nenhum pode ter a sua propria copia, em qualquer indentacao — a medicao da
    # secao 8 sobre a mutacao que define a funcao DENTRO da que a usa.
    for g in GERADORES:
        caminho = os.path.join(AQUI, g)
        fonte = open(caminho, encoding='utf-8').read()
        exigir('import selo_de_geracao' in fonte,
               '%s importa `regras/selo_de_geracao.py`' % g)
        exigir('selo_de_geracao.selo_a_gravar(' in fonte
               or 'selo_de_geracao.selos_a_gravar(' in fonte,
               '%s chama `selo_a_gravar` ou `selos_a_gravar` antes de gravar' % g)
        exigir(not re.search(r'^\s*def\s+selos?_a_gravar\b', fonte, re.M),
               '%s NAO redefine `selo_a_gravar` nem `selos_a_gravar` — nem no topo, nem aninhado '
               '(copia aninhada e copia)' % g)
        # E NENHUM PODE TER A SUA PROPRIA NEUTRALIZACAO DO SELO. Ate as 16h3xZ de
        # 17/12/2026 o `--conferir` do `gerar-f1.py` tinha a sua `sem_selo()`,
        # enquanto o docstring da regra afirmava que as duas a chamavam de la. As
        # duas comecaram iguais e so uma aprendeu o SEGUNDO relogio.
        exigir(not re.search(r'^\s*def\s+sem_o?_selo\b', fonte, re.M),
               '%s NAO redefine a neutralizacao do selo: ela e importada da regra' % g)

    # ---- E O SELO GRAVADO EM DISCO NAO PODE SER MAIS NOVO QUE A RESPOSTA.
    # Esta e a unica afirmacao sobre o repositorio de verdade, e ela e a que teria
    # pego o defeito de 17/12 sem rede: se rodar o gerador nao muda nada alem do
    # selo, entao o selo em disco e o certo.
    for arq in ('f1-respostas.json', 'f2-respostas.json', 'f3-respostas.json'):
        caminho = os.path.join(ILHA, 'dados', arq)
        bruto = S.ler_se_existe(caminho)
        exigir(bruto is not None, 'dados/%s existe' % arq)
        if bruto is None:
            continue
        try:
            d = json.loads(bruto)
        except ValueError:
            falhas.append('dados/%s nao e JSON legivel' % arq)
            afirmacoes += 1
            continue
        exigir(bool(re.fullmatch(r'\d{4}-\d{2}-\d{2}', str(d.get('gerado_em') or ''))),
               'dados/%s traz `gerado_em` como data `YYYY-MM-DD` (%r)'
               % (arq, d.get('gerado_em')))
        # E O BANCO DA F1 TEM DE TRAZER A FATIA QUE `/para-lojas/` LE. Sem esta
        # afirmacao o campo poderia sumir do arquivo e o filtro devolveria `''`
        # para sempre, calado: a pagina publicaria so a data da camada declarada
        # e a do codigo, e ninguem veria a fonte faltando.
        if arq == 'f1-respostas.json' and nomes_ger:
            fat = d.get('fatias_mudaram_em')
            tem = isinstance(fat, dict) and str(fat.get(nomes_ger[0]) or '')
            exigir(bool(tem) and bool(re.fullmatch(r'\d{4}-\d{2}-\d{2}', tem)),
                   'dados/%s traz `fatias_mudaram_em[%r]` como data `YYYY-MM-DD` (%r)'
                   % (arq, nomes_ger[0], tem or None))
            exigir(bool(tem) and tem <= str(d.get('gerado_em') or ''),
                   'a data da FATIA (%s) nunca e mais nova que o selo do ARQUIVO (%s): fatia e '
                   'parte do conteudo, e parte nao muda depois do todo'
                   % (tem or None, d.get('gerado_em')))

    print()
    print('%d afirmacao(oes), %d falha(s).' % (afirmacoes, len(falhas)))
    for f in falhas:
        print('FALHA: %s' % f)
    print('REPROVADO' if falhas else 'APROVADO')
    return 1 if falhas else 0


if __name__ == '__main__':
    sys.exit(main())
