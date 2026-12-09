#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""O PRECO QUE O BANCO COLHEU E O MESMO QUE A FICHA DA LOJA IMPRIME? (sem rede)

    python3 ferramentas/teste-preco-na-ficha.py              # cobra o banco de verdade
    python3 ferramentas/teste-preco-na-ficha.py --autoteste  # os mundos fabricados
    python3 ferramentas/teste-preco-na-ficha.py --lista      # imprime as leituras que existem

POR QUE ELE EXISTE, E O NUMERO QUE O PAGOU
==========================================
Item 2 do despacho da Sentinela de 09/12/2026. A ronda daquele dia abriu **17
fichas** no Chrome do Raphael, na `url_produto` crua, e achou:

    11 casam no centavo
     1 diverge de verdade  — `22994639601`, -0,84% (item 1 do mesmo despacho)
     5 diferem por EXATAMENTE R$ 0,01, NOS DOIS SENTIDOS, em quatro lojas:

        item_id        banco        ficha        banco esta
        58217716573    2.299,89     2.299,88     um centavo ACIMA
        58267720195    2.299,89     2.299,88     um centavo ACIMA
        58267857893    2.299,89     2.299,88     um centavo ACIMA
        58220407859    2.259,88     2.259,89     um centavo ABAIXO
        58272235351    2.259,88     2.259,89     um centavo ABAIXO

**O sentido ALTERNA**, entao nao e arredondamento para um lado so: e que os dois
lados estao lendo grandezas diferentes, e a diferenca some no arredondamento em
11 casos e aparece em 5. O despacho escreveu o custo com todas as letras: *"a
pagina serve um numero que a loja nao cobra em 3 de 17 anuncios medidos — pouco
dinheiro e exatamente a familia que esta ilha mais paga: duas fontes para a mesma
grandeza, e nenhuma regua dizendo qual manda."*

**A GRANDEZA AGORA TEM NOME, E ELE NAO MORA AQUI.** Quem a declara e a constante
`GRANDEZA_DO_PRECO_PUBLICAVEL` do `coletar-por-consulta.py`, com a frase de
procedencia ao lado — este portao a IMPORTA do coletor e nunca a copia. Regra
escrita em dois lugares envelhece em um deles, e a 20.7 ja mediu o preco disso:
*"duas declaracoes do mesmo fato comecam iguais e so uma sobe"*.

A REGUA, E ELA E DE ZERO
========================
**Qualquer diferenca maior que ZERO reprova**, e isso e de proposito, contra a
tentacao de um teto de centavos. O `conferir-divergencia-de-preco.py` ja tem o
teto de 10% e ele mede outra coisa — preco que ANDOU na loja. Aqui a pergunta nao
e "andou?", e "a gente esta lendo a MESMA grandeza?", e para essa pergunta um
centavo e tanta resposta quanto cem reais. Divergencia que cabe num teto e
divergencia que ninguem investiga.

O QUE ELE NAO FAZ, DE PROPOSITO
===============================
- **nao chama rede, e nao mede ficha.** Quem le a ficha e a ronda, no navegador
  (25.11); este portao cobra o rastro que ela deixou. A API de afiliado desta
  conta nao alcanca a ficha por `itemId` (`wrong type`), o `curl` traz 160 KB sem
  um `R$` e o Chromium desta nuvem serve corpo vazio — os tres canais estao
  medidos em `conferir-divergencia-de-preco.py`.
- **nao aplica nada.** Quem aplica e `aplicar-preco-remedido.py`, que arquiva o
  preco que sai em `historico_do_preco` e recontabiliza o `resumo` pelo coletor.
- **nao exige leitura de todo item publicado.** Ele cobra o que EXISTE e diz
  quantos dos publicados tem leitura, em vez de aprovar sobre o que sobrou com
  cara de completo (a regra da 20.4 sobre a janela do log, aplicada a amostra).
- **nao trata ficha sem preco como preco zero.** A licao de instrumento da mesma
  ronda: a primeira leitura de `58200647160`, com 3 segundos de espera, devolveu a
  ficha sem preco; relida com 6 segundos, ela serve R$ 2.239,99. Leitura sem
  numero nao gera linha no arquivo de leituras, e linha sem numero aqui e DENUNCIA.
"""

import argparse
import glob
import importlib.util
import json
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AQUI = os.path.join(RAIZ, 'ferramentas')
BANCO = os.path.join(RAIZ, 'dados', 'anuncios-por-consulta.json')
COLETOR = os.path.join(AQUI, 'coletar-por-consulta.py')
PADRAO_DAS_LEITURAS = os.path.join(RAIZ, 'dados', 'preco-na-ficha-*.json')

# Diferenca ACEITA, em reais. ZERO, e a razao esta no cabecalho: a pergunta deste
# portao e "estamos lendo a mesma grandeza?", e para ela um centavo e resposta.
# A comparacao e feita em CENTAVOS INTEIROS para nao perguntar a um float se ele
# e igual a outro — a familia do defeito que este portao existe para medir.
DIFERENCA_ACEITA_EM_CENTAVOS = 0


def _coletor():
    """O DONO da declaracao da grandeza, importado e NUNCA copiado (20.7)."""
    espec = importlib.util.spec_from_file_location('coletar_por_consulta', COLETOR)
    mod = importlib.util.module_from_spec(espec)
    espec.loader.exec_module(mod)
    return mod


def centavos(valor):
    """Reais em centavos INTEIROS. `round` antes de `int` de proposito: 2299.88
    e 2299.8799999 em binario, e `int()` cortaria para 2299.87."""
    return int(round(float(valor) * 100))


# ------------------------------------------------------------------- a regua
def julgar_leitura(leitura, anuncio):
    """(veredito, frase). Os vereditos sao cinco, e cada um tem conserto proprio
    — portao de duas pontas onde ha cinco causas e o que a 20.9 ja mediu como o
    caminho mais curto para alguem ignorar o portao.

    `casa`           — o banco e a ficha dizem o mesmo centavo.
    `diverge`        — dizem centavos diferentes: a tela serve o que a loja nao cobra.
    `sem-anuncio`    — a leitura aponta um item que o banco nao tem.
    `nao-serve`      — o item existe e nao vai para a tela: nao ha faixa que ele mova.
    `leitura-torta`  — a propria linha de leitura esta sem numero utilizavel.
    """
    bruto = leitura.get('preco_na_ficha')
    if bruto is None or isinstance(bruto, bool) or not isinstance(bruto, (int, float)):
        return 'leitura-torta', ('a leitura de %s nao traz `preco_na_ficha` como numero (%r): '
                                 'ficha sem preco e `sem veredito` e NAO gera linha — leitura '
                                 'de 3 segundos devolve ficha sem preco, a de 6 devolve o preco'
                                 % (leitura.get('item_id'), bruto))
    if bruto <= 0:
        return 'leitura-torta', ('a leitura de %s traz `preco_na_ficha` igual a %r: preco de '
                                 'ficha e maior que zero' % (leitura.get('item_id'), bruto))
    if anuncio is None:
        return 'sem-anuncio', ('a leitura aponta o item %s na consulta %r e o banco nao tem esse '
                               'item ali: leitura sobre outro dado nao mede este'
                               % (leitura.get('item_id'), leitura.get('consulta')))
    if not anuncio.get('serve'):
        return 'nao-serve', ('o item %s existe no banco e NAO serve a tela: preco de anuncio '
                             'recusado nao move faixa nenhuma' % leitura.get('item_id'))
    if anuncio.get('preco') is None:
        return 'diverge', ('o item %s esta SEM preco no banco e a ficha imprime R$ %.2f: isto '
                           'nao e grandeza divergente, e registro incompleto'
                           % (leitura.get('item_id'), bruto))

    delta = centavos(anuncio['preco']) - centavos(bruto)
    if abs(delta) <= DIFERENCA_ACEITA_EM_CENTAVOS:
        return 'casa', ('item %s: banco R$ %.2f = ficha R$ %.2f'
                        % (leitura.get('item_id'), anuncio['preco'], bruto))
    return 'diverge', ('item %s: o banco carrega R$ %.2f e a ficha imprime R$ %.2f — %d centavo(s) '
                       '%s. A grandeza publicavel e %r (ver `PROCEDENCIA_DO_PRECO_PUBLICAVEL` no '
                       'coletor): manda a FICHA, e quem aplica e '
                       '`aplicar-preco-remedido.py` pela 25.11'
                       % (leitura.get('item_id'), anuncio['preco'], bruto, abs(delta),
                          'ACIMA' if delta > 0 else 'ABAIXO',
                          _coletor().GRANDEZA_DO_PRECO_PUBLICAVEL))


def indexar_banco(banco):
    """(item_id, nome_da_consulta) -> anuncio. A chave leva a consulta porque o
    mesmo `item_id` pode aparecer em duas consultas, e o preco e por registro.

    AS DUAS GRAFIAS ENTRAM NO INDICE, e isto nao e frouxidao: foi um defeito
    MEDIDO neste portao as 16h3xZ de 09/12/2026, na primeira vez que ele rodou
    contra o banco de verdade. A consulta do banco tem `id`
    (`bicicleta-eletrica`) e `slug` (`veiculos/bicicleta-eletrica`), que e o
    CAMINHO da pagina; este portao indexava pelo `slug` e as leituras da ronda
    usam o `id`, entao as SEIS leituras sairam `sem-anuncio` — ou seja, o portao
    reprovou pelo motivo errado e nao mediu nenhum centavo. **Os dez mundos
    fabricados estavam verdes, porque eles fabricavam a consulta com a MESMA
    chave que o indice lia.** E a familia que a 20.8 nomeou: autoteste que
    concorda consigo mesmo nao mede conserto nenhum. O mundo 11 cobra isto.
    """
    indice = {}
    for consulta in banco.get('consultas', []):
        for anuncio in consulta.get('anuncios', []):
            for nome in (consulta.get('id'), consulta.get('slug')):
                if nome:
                    indice[(str(anuncio.get('item_id')), nome)] = anuncio
    return indice


def publicados(banco):
    conta = 0
    for consulta in banco.get('consultas', []):
        for anuncio in consulta.get('anuncios', []):
            if anuncio.get('serve') and anuncio.get('url_afiliado'):
                conta += 1
    return conta


def medir(banco, arquivos_de_leitura):
    """(afirmacoes, falhas, avisos, linhas) — a conta do portao, sem imprimir."""
    afirmacoes, falhas, avisos, linhas = 0, [], [], []
    indice = indexar_banco(banco)
    vistos = set()

    for caminho, dados in arquivos_de_leitura:
        nome = os.path.basename(caminho)
        afirmacoes += 1
        if not dados.get('instrumento'):
            falhas.append('%s nao declara `instrumento`: leitura de ficha sem o nome de quem a '
                          'leu e numero sem procedencia (23.4)' % nome)
        afirmacoes += 1
        if not dados.get('em'):
            falhas.append('%s nao declara `em`: leitura sem data nao se compara com banco nenhum'
                          % nome)
        leituras = dados.get('leituras')
        afirmacoes += 1
        if not isinstance(leituras, list) or not leituras:
            falhas.append('%s nao traz lista `leituras` com ao menos uma linha: arquivo de '
                          'leitura vazio aprovando e portao que mede nada' % nome)
            continue

        for leitura in leituras:
            slug = leitura.get('consulta')
            chave = (str(leitura.get('item_id')), slug)
            vistos.add(chave)
            afirmacoes += 1
            veredito, frase = julgar_leitura(leitura, indice.get(chave))
            linhas.append((veredito, '%s · %s' % (nome, frase)))
            if veredito in ('diverge', 'leitura-torta', 'sem-anuncio'):
                falhas.append(frase)
            elif veredito == 'nao-serve':
                avisos.append(frase)

    # A CONTA FICA ABERTA E ISSO E DITO (a regra da janela do log, 20.4): este
    # portao mede uma AMOSTRA, e amostra que aprova com cara de completo e o
    # defeito que a 20.8 nomeou no portao do desembarque.
    total = publicados(banco)
    linhas.append(('cobertura',
                   'amostra: %d leitura(s) de ficha contra %d item(ns) publicado(s) no banco — '
                   'os outros %d NAO foram conferidos contra a ficha nesta passada, e isto e '
                   'registro, nao aprovacao' % (len(vistos), total, max(total - len(vistos), 0))))
    return afirmacoes, falhas, avisos, linhas


def carregar_leituras():
    saida = []
    for caminho in sorted(glob.glob(PADRAO_DAS_LEITURAS)):
        with open(caminho, encoding='utf-8') as f:
            saida.append((caminho, json.load(f)))
    return saida


# ---------------------------------------------------------------- o autoteste
def _mundo(precos_do_banco, leituras, serve=True):
    banco = {'consultas': [{'slug': 'bicicleta-eletrica', 'anuncios': [
        {'item_id': int(i), 'preco': p, 'serve': serve,
         'url_afiliado': 'https://s.shopee.com.br/x'}
        for i, p in precos_do_banco.items()]}]}
    arquivo = [('mundo.json', {'instrumento': 'mundo fabricado', 'em': '2026-12-09',
                               'leituras': leituras})]
    return banco, arquivo


def autoteste():
    print('AUTOTESTE DO `teste-preco-na-ficha.py` — RODAMETRIA (sem rede)')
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

    # ---- MUNDO 1: O MUNDO MEDIDO DE 09/12/2026, ANTES DO CONSERTO.
    # Os cinco de um centavo, com os numeros exatos da tabela do despacho, nos
    # dois sentidos. O portao TEM de pegar os cinco. Autoteste cujo primeiro
    # mundo nao e o mundo medido e autoteste que mede o que alguem imaginou.
    banco, leituras = _mundo(
        {'58217716573': 2299.89, '58267720195': 2299.89, '58267857893': 2299.89,
         '58220407859': 2259.88, '58272235351': 2259.88},
        [{'consulta': 'bicicleta-eletrica', 'item_id': 58217716573, 'preco_na_ficha': 2299.88},
         {'consulta': 'bicicleta-eletrica', 'item_id': 58267720195, 'preco_na_ficha': 2299.88},
         {'consulta': 'bicicleta-eletrica', 'item_id': 58267857893, 'preco_na_ficha': 2299.88},
         {'consulta': 'bicicleta-eletrica', 'item_id': 58220407859, 'preco_na_ficha': 2259.89},
         {'consulta': 'bicicleta-eletrica', 'item_id': 58272235351, 'preco_na_ficha': 2259.89}])
    _, f1, _, linhas1 = medir(banco, leituras)
    exigir(len(f1) == 5,
           'MUNDO MEDIDO 09/12 (os 5 de um centavo, antes do conserto): o portao pega os CINCO '
           '(pegou %d)' % len(f1))
    exigir(sum(1 for v, _ in linhas1 if v == 'diverge') == 5,
           'e os cinco saem com veredito `diverge`, nao com um veredito generico')
    exigir(any('ACIMA' in f for f in f1) and any('ABAIXO' in f for f in f1),
           'a frase nomeia o SENTIDO, e os dois sentidos aparecem — e o sentido alternado que '
           'desmente arredondamento para um lado')

    # ---- MUNDO 2: a mesma amostra DEPOIS do conserto. Tem de aprovar.
    banco, leituras = _mundo(
        {'58217716573': 2299.88, '58267720195': 2299.88, '58267857893': 2299.88,
         '58220407859': 2259.89, '58272235351': 2259.89},
        [{'consulta': 'bicicleta-eletrica', 'item_id': 58217716573, 'preco_na_ficha': 2299.88},
         {'consulta': 'bicicleta-eletrica', 'item_id': 58267720195, 'preco_na_ficha': 2299.88},
         {'consulta': 'bicicleta-eletrica', 'item_id': 58267857893, 'preco_na_ficha': 2299.88},
         {'consulta': 'bicicleta-eletrica', 'item_id': 58220407859, 'preco_na_ficha': 2259.89},
         {'consulta': 'bicicleta-eletrica', 'item_id': 58272235351, 'preco_na_ficha': 2259.89}])
    _, f2, _, _ = medir(banco, leituras)
    exigir(not f2, 'MUNDO CONSERTADO: a mesma amostra com o banco igual a ficha APROVA (%d falha)'
                   % len(f2))

    # ---- MUNDO 3: UM centavo basta para reprovar. E a regua de zero, e ela e o
    # motivo deste portao nao ser o `conferir-divergencia-de-preco.py`.
    banco, leituras = _mundo(
        {'1': 1000.00},
        [{'consulta': 'bicicleta-eletrica', 'item_id': 1, 'preco_na_ficha': 1000.01}])
    _, f3, _, _ = medir(banco, leituras)
    exigir(len(f3) == 1, 'UM CENTAVO reprova: nao ha teto de centavos aqui (falhas=%d)' % len(f3))

    # ---- MUNDO 4: a regua VELHA ao lado da nova, e as duas TEM de discordar.
    # Autoteste em que a regua nova e a velha concordam nao mede conserto nenhum
    # (a licao do `--autoteste` da 20.8).
    with_teto = abs(centavos(1000.00) - centavos(1000.01)) <= 1   # a regua "teto de 1 centavo"
    exigir(with_teto and len(f3) == 1,
           'a regua VELHA (teto de 1 centavo) APROVARIA este mundo e a nova REPROVA: as duas '
           'discordam, logo o portao mede um conserto de verdade')

    # ---- MUNDO 5: ficha sem preco e `leitura-torta`, nunca `morto` nem zero.
    # A licao de instrumento da ronda de 09/12: 3 segundos devolvem ficha sem preco.
    banco, leituras = _mundo(
        {'58200647160': 2239.99},
        [{'consulta': 'bicicleta-eletrica', 'item_id': 58200647160, 'preco_na_ficha': None}])
    _, f5, _, linhas5 = medir(banco, leituras)
    exigir(any(v == 'leitura-torta' for v, _ in linhas5) and len(f5) == 1,
           'FICHA SEM PRECO (a leitura de 3 segundos de 58200647160) sai `leitura-torta` e '
           'REPROVA, em vez de entrar como preco zero')

    # ---- MUNDO 6: item que o banco nao tem.
    banco, leituras = _mundo(
        {'1': 100.00},
        [{'consulta': 'bicicleta-eletrica', 'item_id': 999, 'preco_na_ficha': 100.00}])
    _, f6, _, linhas6 = medir(banco, leituras)
    exigir(any(v == 'sem-anuncio' for v, _ in linhas6) and len(f6) == 1,
           'leitura de item que o banco nao tem sai `sem-anuncio` e REPROVA')

    # ---- MUNDO 7: item que nao serve a tela e AVISO, nao falha.
    banco, leituras = _mundo(
        {'1': 100.00},
        [{'consulta': 'bicicleta-eletrica', 'item_id': 1, 'preco_na_ficha': 111.00}],
        serve=False)
    _, f7, a7, _ = medir(banco, leituras)
    exigir(not f7 and len(a7) == 1,
           'item que NAO serve a tela sai como AVISO e nao como falha: preco de anuncio recusado '
           'nao move faixa')

    # ---- MUNDO 8: a cobertura e DITA, sempre.
    banco, leituras = _mundo(
        {'1': 100.00, '2': 200.00, '3': 300.00},
        [{'consulta': 'bicicleta-eletrica', 'item_id': 1, 'preco_na_ficha': 100.00}])
    _, _, _, linhas8 = medir(banco, leituras)
    cobertura = [t for v, t in linhas8 if v == 'cobertura']
    exigir(cobertura and '1 leitura(s)' in cobertura[0] and '3 item' in cobertura[0]
           and 'outros 2' in cobertura[0],
           'a COBERTURA e dita: 1 leitura contra 3 publicados, com os 2 nao conferidos nomeados')

    # ---- MUNDO 9: a grandeza vem do COLETOR, nunca copiada para ca.
    mod = _coletor()
    exigir(mod.GRANDEZA_DO_PRECO_PUBLICAVEL == 'ficha-sem-cupom-outros-metodos-de-pagamento',
           'a grandeza publicavel e importada do coletor: %r' % mod.GRANDEZA_DO_PRECO_PUBLICAVEL)
    exigir('manda a FICHA' in mod.PROCEDENCIA_DO_PRECO_PUBLICAVEL,
           'e a frase de procedencia do coletor diz, com todas as letras, qual lado manda')
    exigir(mod.CAMPO_DA_API_QUE_ESPELHA_O_PRECO == 'priceMin',
           'o campo da API que espelha a grandeza esta nomeado: %r'
           % mod.CAMPO_DA_API_QUE_ESPELHA_O_PRECO)

    # ---- MUNDO 11: A CONSULTA TEM DUAS GRAFIAS, E O DEFEITO E DESTE PORTAO.
    # Mundo com `id` e `slug` como o banco de verdade tem, e a leitura usando o
    # `id`. A regua VELHA (indice so pelo `slug`) devolveria `sem-anuncio` e
    # deixaria a divergencia de um centavo passar calada. As duas discordam.
    banco_duas_grafias = {'consultas': [{
        'id': 'bicicleta-eletrica', 'slug': 'veiculos/bicicleta-eletrica',
        'anuncios': [{'item_id': 58217716573, 'preco': 2299.89, 'serve': True,
                      'url_afiliado': 'https://s.shopee.com.br/x'}]}]}
    leitura_pelo_id = [('mundo.json', {'instrumento': 'mundo fabricado', 'em': '2026-12-09',
                                       'leituras': [{'consulta': 'bicicleta-eletrica',
                                                     'item_id': 58217716573,
                                                     'preco_na_ficha': 2299.88}]})]
    _, f11, _, linhas11 = medir(banco_duas_grafias, leitura_pelo_id)
    exigir(any(v == 'diverge' for v, _ in linhas11) and len(f11) == 1,
           'CONSULTA COM DUAS GRAFIAS (`id` e `slug`): leitura pelo `id` acha o anuncio e sai '
           '`diverge`, nao `sem-anuncio` — o defeito que o mundo real pegou neste portao')
    exigir(not any(v == 'sem-anuncio' for v, _ in linhas11),
           'e a regua VELHA (indice so pelo `slug`) diria `sem-anuncio` aqui: as duas discordam')
    leitura_pelo_slug = [('mundo.json', {'instrumento': 'mundo fabricado', 'em': '2026-12-09',
                                         'leituras': [{'consulta': 'veiculos/bicicleta-eletrica',
                                                       'item_id': 58217716573,
                                                       'preco_na_ficha': 2299.88}]})]
    _, f11b, _, linhas11b = medir(banco_duas_grafias, leitura_pelo_slug)
    exigir(any(v == 'diverge' for v, _ in linhas11b) and len(f11b) == 1,
           'e a leitura escrita pelo `slug` tambem acha: as duas grafias entram no indice')

    # ---- MUNDO 10: arquivo de leitura sem instrumento REPROVA.
    _, f10, _, _ = medir({'consultas': []},
                         [('mundo.json', {'em': '2026-12-09', 'leituras': [
                             {'consulta': 'x', 'item_id': 1, 'preco_na_ficha': 1.0}]})])
    exigir(any('instrumento' in f for f in f10),
           'arquivo de leitura sem `instrumento` REPROVA: numero sem procedencia (23.4)')

    print()
    print('%d afirmacao(oes), %d falha(s).' % (afirmacoes, len(falhas)))
    for f in falhas:
        print('FALHA: %s' % f)
    print('REPROVADO' if falhas else 'APROVADO')
    return 1 if falhas else 0


# -------------------------------------------------------------------- o portao
def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--autoteste', action='store_true',
                   help='os mundos fabricados, o primeiro sendo o medido em 09/12/2026')
    p.add_argument('--lista', action='store_true',
                   help='so imprime as leituras de ficha que existem no repositorio')
    args = p.parse_args()

    if args.autoteste:
        return autoteste()

    arquivos = carregar_leituras()
    if args.lista:
        for caminho, dados in arquivos:
            print('%s — %d leitura(s), instrumento: %s'
                  % (os.path.basename(caminho), len(dados.get('leituras') or []),
                     dados.get('instrumento')))
            for l in dados.get('leituras') or []:
                print('   %s %-14s R$ %s' % (l.get('consulta'), l.get('item_id'),
                                             l.get('preco_na_ficha')))
        return 0

    print('O PRECO DO BANCO CONTRA O PRECO IMPRESSO NA FICHA — RODAMETRIA (sem rede)')
    print('grandeza publicavel: %s' % _coletor().GRANDEZA_DO_PRECO_PUBLICAVEL)
    print()

    if not arquivos:
        print('0 afirmacao(oes), 1 falha(s).')
        print('FALHA: nao existe nenhum `dados/preco-na-ficha-*.json`. A ronda le a ficha no '
              'navegador (25.11) e deixa o rastro ali; portao de amostra sem amostra nao mede '
              'nada, e aprovar sem amostra seria a aprovacao mais barata desta bancada.')
        print('REPROVADO')
        return 1

    with open(BANCO, encoding='utf-8') as f:
        banco = json.load(f)

    afirmacoes, falhas, avisos, linhas = medir(banco, arquivos)
    for veredito, texto in linhas:
        print('  %s %s' % ('.' if veredito in ('casa', 'cobertura') else 'X', texto))

    print()
    print('%d afirmacao(oes), %d falha(s), %d aviso(s).' % (afirmacoes, len(falhas), len(avisos)))
    for a in avisos:
        print('AVISO: %s' % a)
    for f in falhas:
        print('FALHA: %s' % f)
    print('REPROVADO' if falhas else 'APROVADO')
    return 1 if falhas else 0


if __name__ == '__main__':
    sys.exit(main())
