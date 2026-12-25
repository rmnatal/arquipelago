#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Escreve `dados/vitrine-de-produto.json`, que e o que a TELA das paginas da 30 serve.

    python3 ferramentas/gerar-vitrine-de-produto.py            # mostra o que mudaria
    python3 ferramentas/gerar-vitrine-de-produto.py --gravar
    python3 ferramentas/gerar-vitrine-de-produto.py --conferir  # SEM REDE

AS DUAS METADES, E POR QUE ELAS MORAM EM ARQUIVOS SEPARADOS
-----------------------------------------------------------
`dados/paginas-de-produto.json` e DECLARADO e escrito a mao: titulo,
`description`, a resposta em duas frases, o "qual escolher" e as perguntas. E a
voz do `VOZ.md`, e nela NENHUM numero e digitado — a prosa traz moldes
(`{DE}`, `{ATE}`, `{MEDIANA}`, `{N}`, `{DECLARAM_WATT}`, `{DIZEM_QUAL_WATT}`,
`{DATA}`) e quem os preenche e o PHP, com o numero que sai deste arquivo.

`dados/vitrine-de-produto.json` e GERADO daqui: o cartao de compra, a tabela e
os numeros, RECONTADOS de `dados/anuncios-por-consulta.json`. Preco escrito a
mao na frase e preco que mente na coleta seguinte, calado.

A ORDEM DA VITRINE, E ELA E A DA SECAO 7
----------------------------------------
A secao 7 manda: (1) elegibilidade tecnica completa; (2) adequacao tecnica entre
os elegiveis; (3) e so como DESEMPATE entre itens equivalentes, quem tem link de
loja aparece antes. Nesta pagina NAO existe criterio tecnico que separe os
anuncios: o dado tecnico de anuncio e nivel 6 e o esquema desta ilha exige nivel
5 ou melhor em watt, velocidade, acelerador e carga maxima — nenhum deles entra.
Logo os anuncios sao, para a regra, EQUIVALENTES, e o passo 3 e o unico que
vale. A ordem e por `vendas` (medidas na propria API, com data) e depois por
preco crescente, e a pagina DIZ isso no "como sabemos" em vez de ordenar em
silencio.

`vendas` ordena e NAO vai para a tela. A secao 7 proibe "selo de mais vendido" e
"avaliacao que a ilha nao mediu"; esta ilha mediu as vendas, mas publicar a
contagem ao lado do produto e prova social, e prova social nao e o que esta
pagina vende. O que vai para a tela e o que o anuncio DECLARA e o que ele NAO
declara.

O CARROSSEL LEVA DE 3 A 5, A TABELA LEVA TODOS
----------------------------------------------
A 32.1 (item 5) pede "carrossel horizontal de 3 a 5 cartoes" e a 30.3 pede
"tabela comparando os produtos". Sao duas coisas: o carrossel e a primeira tela
e tem teto, a tabela e a prestacao de contas e nao tem. A 32.5-b mede o primeiro
botao de compra antes de 1.400 px, e carrossel de dezesseis cartoes nao muda esse
numero (ele rola na horizontal) — mas a secao 7 manda nomear TODO item uma vez
em cada resposta, e e a tabela que faz isso.
"""
import argparse
import importlib.util
import json
import json as _json
import os
import re as _re
import unicodedata as _unicodedata
import statistics
import sys

# O RECUO DOS ARQUIVOS DE `dados/` SAI DA CONSTANTE DO COLETOR, NUNCA DE UM
# NUMERO AQUI (19/11/2026) — ver `ferramentas/teste-recuo-do-banco.py`, que
# varre este diretorio e DENUNCIA literal. O numero era declarado em cinco
# lugares e um deles discordava; o custo foi um diff de 2.100 linhas de recuo
# com dez fotos escondidas dentro dele.
def _recuo_do_banco():
    caminho = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           'coletar-por-consulta.py')
    espec = importlib.util.spec_from_file_location('coletar_por_consulta_recuo', caminho)
    mod = importlib.util.module_from_spec(espec)
    espec.loader.exec_module(mod)
    return mod.RECUO_DO_BANCO

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANUNCIOS = os.path.join(RAIZ, 'dados', 'anuncios-por-consulta.json')
EDITORIAL = os.path.join(RAIZ, 'dados', 'paginas-de-produto.json')
VITRINE = os.path.join(RAIZ, 'dados', 'vitrine-de-produto.json')
VEICULOS = os.path.join(RAIZ, 'dados', 'veiculos.json')

PISO_DA_30_2 = 3

# A FORMA DO MOLDE DA CAMADA DECLARADA, NUM LUGAR SO. Ela e a mesma que
# `rdm_produto_preencher()` do snippet substitui — `{` + MAIUSCULA + maiusculas,
# digitos e sublinhado + `}` — e e a mesma que a trava de digito do `--conferir`
# usa para tirar os moldes antes de procurar numero. Tres copias da mesma forma
# em tres arquivos e a 20.7 escrita de novo.
MOLDE_DECLARADO = _re.compile(r'\{[A-Z][A-Z0-9_]*\}')


def voz_sem_vitrine(editorial, pag):
    """A VOZ DECLARADA QUE A PAGINA SEM VITRINE SERVE (20/11/2026).

    QUEM DECIDE NO AR E O PHP (`rdm_produto_voz_sem_vitrine()`), e esta e a
    TRADUTORA dela, frase a frase — o mesmo desenho que esta fabrica usa entre
    `cobertura-r1.py` e o PHP da Robometria. Ela mora aqui, no dono da camada
    declarada, e e IMPORTADA por quem precisa dela: o `--conferir` deste arquivo,
    que cobra o arquivo, e `conferir-produto-no-ar.py`, que cobra o ar. Escrita
    tres vezes, ela comecaria igual e so uma seria corrigida.

    A REGUA: string sem molde e verdadeira sem anuncio nenhum, entao entra; com
    molde fica fora, porque quem preenche molde e o numero da vitrine. As
    excecoes sao DECLARADAS em `sem_vitrine.recusadas`, com ancora e motivo.
    """
    campos = editorial.get('campos_sem_vitrine') or []
    recusadas = {}
    for r in ((pag.get('sem_vitrine') or {}).get('recusadas') or []):
        campo = (r.get('campo') or '').strip()
        ancora = (r.get('ancora') or '').strip()
        if campo and ancora:
            recusadas.setdefault(campo, []).append(ancora)

    voz = {}
    for campo in campos:
        campo = str(campo)
        itens = pag.get(campo)
        if not isinstance(itens, list) or not itens:
            continue
        fica = []
        for item in itens:
            if isinstance(item, dict):
                if not item.get('pergunta') or not item.get('resposta'):
                    continue
                alvo = '%s %s' % (item['pergunta'], item['resposta'])
            else:
                alvo = str(item)
            if MOLDE_DECLARADO.search(alvo):
                continue
            if any(a in alvo for a in recusadas.get(campo, [])):
                continue
            fica.append(item)
        if fica:
            voz[campo] = fica

    return voz
TETO_DO_CARROSSEL = 5

FERRAMENTAS = os.path.dirname(os.path.abspath(__file__))


def _modulo(nome, caminho):
    spec = importlib.util.spec_from_file_location(nome, caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# A REGUA MORA NUM LUGAR SO. O coletor a carrega do mesmo jeito, e e por isso
# que este gerador LE a carga do titulo em vez de a herdar de um campo gravado:
# os anuncios colhidos antes de 03/11/2026 nao tem o campo, e campo ausente lido
# como "nao declara" seria o portao aprovando o que nao mediu. O titulo esta
# gravado; a leitura dele e refeita aqui e refeita no `--conferir`.
rel = _modulo('relevancia', os.path.join(FERRAMENTAS, 'teste-relevancia-do-anuncio.py'))

# AS REGUAS DE ACENTO SAO AS DA ILHA, IMPORTADAS, NUNCA UMA LISTA NOVA AQUI.
# `gerar-f2.py` e onde elas moram desde 10/11/2026, e `teste-afirmacao-de-tela.py`
# as carrega do mesmo jeito, com a razao escrita no cabecalho dele: *"duas copias
# da mesma regra seriam a segunda declaracao do mesmo fato que a 20.7 proibe
# nesta ilha"*. Lista nova aqui envelheceria sozinha no dia em que alguem achasse
# a proxima forma sem acento.
_VOZ = _modulo('voz_da_tela', os.path.join(FERRAMENTAS, 'gerar-f2.py'))
SEM_ACENTO_NA_FRASE_DA_CARGA = _VOZ.conferir_acento_na_tela


def _textos(valor):
    """Toda string dentro de um valor da camada declarada, em qualquer profundidade.

    Ela e recursiva de proposito: a primeira versao olhava so string e lista de
    string, e as perguntas frequentes sao uma lista de DICIONARIOS — a trava
    passaria por cima de toda pergunta e resposta sem dizer que nao as leu, que
    e a cara do portao que aprova em silencio o que nao mediu (32.5-b).
    """
    if isinstance(valor, str):
        yield valor
    elif isinstance(valor, dict):
        for v in valor.values():
            for t in _textos(v):
                yield t
    elif isinstance(valor, (list, tuple)):
        for v in valor:
            for t in _textos(v):
                yield t


def _sem_acento(texto):
    """Minuscula e sem acento. A trava de quantificador compara assim porque a
    camada declarada escreve `pratica` e `prática` no mesmo arquivo."""
    t = _unicodedata.normalize('NFD', (texto or '').lower())

    return ''.join(c for c in t if _unicodedata.category(c) != 'Mn')


def ler(caminho):
    with open(caminho, encoding='utf-8') as f:
        return json.load(f)


def real(valor):
    """R$ 1.297,13 — o separador do Brasil, feito aqui e nunca no PHP."""
    inteiro, centavos = ('%.2f' % float(valor)).split('.')
    partes = []
    while len(inteiro) > 3:
        partes.insert(0, inteiro[-3:])
        inteiro = inteiro[:-3]
    partes.insert(0, inteiro)

    return 'R$ ' + '.'.join(partes) + ',' + centavos


def data_br(iso):
    a, m, d = (iso or '').split('-')

    return '%s/%s/%s' % (d, m, a)


def o_que_o_anuncio_declara(a):
    """A frase da coluna "o que o anuncio diz", e ela nunca afirma dado tecnico.

    O watt do titulo NAO e atribuido a `potencia_nominal_w` de ninguem: o que a
    pagina diz e que o anuncio declara aquele numero e se ele diz QUAL watt e.
    E a tese do `VOZ.md` em forma de coluna.
    """
    rotulo = a['rotulo_de_potencia']
    if rotulo == 'sem_watt':
        return 'o anúncio não declara potência'
    if rotulo == 'watt_sem_rotulo':
        return 'declara watt, sem dizer se é nominal ou de pico'
    if rotulo == 'pico':
        return 'declara o watt de pico — o nominal, que é o que vale para a regra, não aparece'
    if rotulo == 'nominal':
        return 'declara a potência nominal'
    # 25/12/2026 — A FRASE QUE O DEFEITO MEDIDO NO AR PEDIU. Ela nao diz que o
    # segundo watt E o nominal: o titulo nao diz isso, e esta coluna e sobre o
    # que o ANUNCIO declara. O que ela deixa de dizer e a afirmacao falsa que
    # estava no ar — que o nominal "nao aparece" — num cartao cujo titulo, duas
    # linhas acima, imprime os dois numeros.
    if rotulo == 'pico_e_outro_watt':
        return ('declara mais de um watt — um deles como pico — e não diz qual '
                'dos outros é o nominal')
    if rotulo == 'os_dois':
        return 'declara os dois watts, nominal e de pico'

    # ROTULO QUE ESTA FUNCAO NAO CONHECE NAO VIRA FRASE DE OUTRO (25/12/2026).
    # Ate hoje o ultimo `return` era o de `os_dois` SEM `if`, entao um valor novo
    # da regua herdava, calada, a frase mais forte do conjunto — a que afirma
    # nominal E pico. E a familia do instrumento que responde sem ser sobre o que
    # se perguntou (20.8), e ela teria servido esta frase no ar se o valor novo
    # tivesse entrado sem esta linha.
    raise ValueError('rotulo_de_potencia desconhecido: %r' % (rotulo,))


# ---------------------------------------------------------------------------
# A FRASE DO ROTULO DE POTENCIA — contada, nunca digitada
#
# Esta funcao existe por uma cicatriz desta ilha, de HOJE: o `REGISTRO.md` de
# 29/10/2026 as 16h2xZ escreve que a frase de abertura do bloco de compra da F2
# era digitada, dizia "Nenhum destes entrou pela conta de Wh", e teria virado
# mentira calada no dia em que o banco mudasse. A licao esta la com estas
# palavras: **prosa que afirma o estado do banco e numero digitado em outro
# traje.**
#
# A camada declarada NAO pode escrever esta frase, porque ela muda de FORMA e
# nao so de numero: com zero watt declarado, com todos declarados, e com nenhum
# rotulado, as tres pedem frases diferentes, e um molde `{DIZEM_QUAL_WATT}` solto
# produz "sem dizer, em 0 deles, se e o nominal" — portugues que so aparece no
# dia em que a contagem chega em zero.
#
# As cinco formas sao conferidas sobre MUNDOS FABRICADOS em `--conferir`, porque
# o banco de hoje produz uma delas so e regua que nunca viu o mundo dela nasce
# errada sem poder falhar (secao 8).
# A CONCORDANCIA DE NUMERO ENTROU EM 09/11/2026, E ELA FOI AO AR ERRADA, medida
# em `/veiculos/bicicleta-eletrica/`: a pagina servia **"1 dos 6 DECLARAM um
# watt"**. As cinco formas desta funcao foram desenhadas para a FORMA mudar com a
# contagem — e nenhuma delas conjugava o VERBO. O mundo `(5, 1, 0)` estava
# FABRICADO em `MUNDOS_DO_ROTULO` desde o primeiro dia, ou seja o portao viu
# exatamente este mundo e fez a pergunta errada: perguntou se a frase continha
# `1 dos 5` e nunca perguntou como o verbo saiu.
#
# E A IRMA DELA JA GUARDAVA ISSO. `frase_da_carga`, escrita na mesma passada por
# um defeito da mesma familia, tem a afirmacao `decl_c == 1 and 'declaram' in
# frase` no `--conferir` desde 03/11. Duas funcoes irmas, o mesmo risco, e a
# trava numa so — a familia que esta ilha paga desde que a 20.4 escreveu que
# conserto escrito num lugar conserta aquele dia.
#
# A MESMA PASSADA ACHOU, pela mesma lente, que a `dizem_qual_watt == 1` do
# quinto molde imprimia "so 1 DIZEM" e que `declaram_watt == 1` no quarto
# imprimia "Os 1 que declaram". Nenhum dos dois estava no ar — o banco de hoje
# nao os produz —, e os dois estao conjugados aqui porque e hoje que alguem os
# le (a mesma razao que fez o molde `ressalva_pico_com_nominal` da F1 nascer
# antes do mundo dele).
def frase_do_rotulo(n, declaram_watt, dizem_qual_watt):
    if declaram_watt == 0:
        if n == 1:
            return ('O único anúncio não declara potência, e é a potência nominal que '
                    'decide se precisa de habilitação.')
        return ('Nenhum dos %d anúncios declara potência, e é a potência nominal que '
                'decide se precisa de habilitação.' % n)
    if dizem_qual_watt == 0 and declaram_watt == n:
        if n == 1:
            return ('O único declara um watt, e não diz se aquele número é o nominal '
                    'ou o de pico — e é o nominal que decide a categoria.')
        return ('Todos os %d declaram um watt, e nenhum diz se aquele número é o nominal '
                'ou o de pico — e é o nominal que decide a categoria.' % n)
    if dizem_qual_watt == 0:
        return ('%d dos %d %s um watt, e %s diz se aquele número é o nominal ou '
                'o de pico — e é o nominal que decide a categoria.'
                % (declaram_watt, n,
                   'declara' if declaram_watt == 1 else 'declaram',
                   'ele não' if declaram_watt == 1 else 'nenhum'))
    if dizem_qual_watt == declaram_watt:
        if declaram_watt == 1:
            return ('O único que declara watt diz qual watt é aquele, o que nesta '
                    'família é raro.')
        return ('Os %d que declaram watt dizem todos qual watt é aquele, o que nesta '
                'família é raro.' % declaram_watt)

    return ('%d dos %d declaram um watt e só %d %s qual watt é aquele — e é o nominal '
            'que decide a categoria.'
            % (declaram_watt, n, dizem_qual_watt,
               'diz' if dizem_qual_watt == 1 else 'dizem'))


MUNDOS_DO_ROTULO = (
    # (n, declaram, dizem_qual, pedaco que a frase tem de conter)
    (5, 0, 0, 'Nenhum dos 5'),
    (5, 5, 0, 'Todos os 5'),
    (5, 1, 0, '1 dos 5 declara um watt'),   # O MUNDO QUE FOI AO AR ERRADO
    (5, 3, 3, 'Os 3 que declaram'),
    (16, 15, 1, 'só 1 diz'),                # "so 1 dizem" ate 09/11/2026
    # OS TRES MUNDOS DE UM SO, nenhum deles produzido pelo banco de hoje:
    (1, 0, 0, 'O único anúncio não declara potência'),
    (1, 1, 0, 'O único declara um watt'),
    (6, 1, 1, 'O único que declara watt'),
)


# ---------------------------------------------------------------------------
# A FRASE DA CARGA DECLARADA — contada, nunca digitada, pela MESMA cicatriz
#
# Esta funcao nasceu de um defeito MEDIDO NO AR em 03/11/2026: a dobra "Qual
# escolher" de `/veiculos/patinete-eletrico/` servia, escrito a mao,
# *"a carga maxima declarada e o primeiro filtro, e ela QUASE NUNCA ESTA NO
# TITULO"* — e naquele instante SEIS dos DEZESSEIS anuncios publicados naquela
# pagina a declaravam no titulo. A prosa afirmava o estado do catalogo e estava
# errada; a contagem nao pode estar.
#
# E A FORMA MUDA, nao so o numero — por isso a camada declarada nao pode
# escrever esta frase. Com zero declarando (o mundo da pagina da bicicleta
# eletrica, medido no mesmo dia: 0 de 6), com um so, com todos declarando o
# MESMO valor e com uma faixa de verdade, as quatro pedem portugues diferente, e
# um molde `{CARGA_DE}`/`{CARGA_ATE}` solto produziria "de 60 a 60 kg".
def frase_da_carga(n, declaram, menor, maior):
    if declaram == 0:
        return ('Nenhum dos %d anúncios declara no título a carga máxima que aguenta '
                '— e é ela que decide se o veículo aguenta você.' % n)
    if menor == maior:
        if declaram == 1:
            return ('Um dos %d anúncios declara no título a carga máxima: %d kg. '
                    'Nos outros, o limite não está no título.' % (n, menor))
        return ('%d dos %d anúncios declaram no título a carga máxima, e os %d dizem '
                'o mesmo número: %d kg.' % (declaram, n, declaram, menor))
    if declaram == n:
        return ('Todos os %d declaram no título a carga máxima, e ela vai de %d a %d kg '
                '— a diferença entre os dois extremos é maior que o peso de uma pessoa.'
                % (n, menor, maior))

    return ('%d dos %d anúncios declaram no título a carga máxima, e entre eles ela vai '
            'de %d a %d kg. Nos outros, o limite não está no título.'
            % (declaram, n, menor, maior))


# ---------------------------------------------------------------------------
# A FRASE DO MESMO PRECO — ITEM 4 DO DESPACHO DA RONDA DE 18/11/2026, e ela
# existe porque a pagina publicava uma MEDIANA COLADA NO PISO sem dizer por que.
#
# MEDIDO NO AR em `/veiculos/bicicleta-eletrica/` as 15h0xZ de 18/11/2026, na
# pagina de 673 mil buscas/mes: *"custa de R$ 2.299,99 a R$ 6.199,90, com a
# mediana em R$ 2.299,99 sobre os 7 anuncios que a gente conferiu"*. A
# aritmetica esta CERTA e foi refeita a mao — a mediana de 7 e o 4o, e o 4o e
# 2.299,99 porque SEIS dos sete custam exatamente isso. O que a frase nao diz e
# que ela nao informa dispersao nenhuma: ela parece uma faixa medida e e um
# preco repetido seis vezes mais um ponto solto.
#
# E TRES DOS SETE SERVEM O MESMO TITULO, LETRA POR LETRA, EM TRES LOJAS
# DIFERENTES, pelo mesmo preco (`3G MAX`, `FLBAZAR`, `3FMAXLTDA`, R$ 2.299,99).
#
# POR QUE A SAIDA NAO E DEDUPLICAR, e isto nao e escolha nova: esta ilha ja
# decidiu duas vezes que titulo entre lojas NAO prova produto — em 04/11, no
# `escolher_carrossel` (*"deduplicar oferta equivalente exigiria afirmar que dois
# anuncios de duas lojas SAO o mesmo produto, e esta ilha nao mede isso"*) e em
# 16/11, no `marcar_repeticao_da_loja` (*"a identidade e de UMA loja so"*). O
# despacho de hoje oferece as duas saidas, e a primeira — "nenhum preco se repete
# mais de duas vezes" — exigiria tirar da tela oferta de loja de verdade por
# semelhanca de texto. MEDIDO HOJE, a semelhanca nem alcanca o caso: agrupados
# por titulo identico E preco identico, os 7 anuncios dao CINCO chaves (um grupo
# de 3 e quatro sozinhos), nao "2 produtos" — a leitura de que os outros tres sao
# "a mesma dobravel NIUDA/NUDA com texto reescrito" e julgamento de quem leu, e
# esta ilha nao tem como prova-la.
#
# ENTAO O CONSERTO E A FRASE CONTAR O QUE ELA CONTA, que e a segunda saida do
# despacho e a que o 25.10 ja exige do degrau: o numero fica, a repeticao e DITA,
# e quem le sabe que a mediana e igual ao piso porque o mercado publica um preco
# so. Numero que ninguem explica e numero que engana sem mentir.
def contagem_do_mesmo_preco(servem, mediana):
    """Um dicionario com SETE fatos, porque nenhum deles responde pelo outro.

    O grupo de titulo e a chave do COLETOR (`chave_de_oferta_da_loja`, que tira
    a cabeca de campanha do titulo) MAIS o preco identico ao centavo, e ele so
    conta quando as lojas sao DIFERENTES — dentro de uma loja so, a repeticao ja
    e tirada da pagina por `marcar_repeticao_da_loja` desde 16/11/2026, e
    contar de novo aqui seria a mesma oferta somada duas vezes.

    A REGUA E DE IDENTIDADE E NUNCA DE SEMELHANCA, e e isso que a mantem do lado
    de ca das duas decisoes desta ilha (04/11 e 16/11): titulo IGUAL letra por
    letra e preco IGUAL ao centavo e um fato publicado pelas lojas, nao um
    julgamento nosso sobre qual produto e qual. Ela nao tira ninguem da tela:
    declara.

    O RECORTE, CONSERTADO EM 09/12/2026 — ATE HOJE ESTA FUNCAO DEVOLVIA SO O
    MAIOR GRUPO, E A TELA PUBLICAVA ESSE NUMERO COMO SE FOSSE O TOTAL.
    `maior_grupo_de_titulo` responde "qual e o maior bolo de anuncios iguais";
    `anuncios_em_titulo_repetido` responde "quantos dos N nao sao observacao
    independente", que e a pergunta que o paragrafo faz ao leitor quando diz
    "sobre os N anuncios de M lojas que a gente conferiu". As duas eram o MESMO
    campo, e o menor dos dois ia a tela. Medido no ar em
    `/veiculos/bicicleta-eletrica/`: a pagina servia *"3 deles servem o mesmo
    titulo, em 3 lojas diferentes"* e o banco do mesmo dia tem SEIS titulos
    repetidos cobrindo TREZE dos 33 anuncios.

    A LOJA E CONTADA PELO `shop_id` E NUNCA PELO NOME, pela mesma razao que a
    repeticao da propria loja e medida por `shop_id` em
    `marcar_repeticao_da_loja`: nome de loja e aparencia, `shop_id` e
    identidade. Dois vendedores diferentes podem publicar o mesmo nome de
    vitrine, e nesse dia o nome subcontaria as lojas numa frase que afirma
    concentracao de mercado. Em 09/12/2026 as duas reguas davam o MESMO numero
    nas tres consultas do banco (30, 15 e 1), entao esta troca nao move um byte
    de tela hoje — ela move no dia em que mover, que e o dia em que o nome
    mentiria sozinho.
    """
    def _loja(a):
        return a.get('shop_id')

    lojas = len({_loja(a) for a in servem})

    no_preco = sum(1 for a in servem if a.get('preco') == mediana)

    grupos = {}
    sem_chave = 0
    for a in servem:
        chave = (rel.chave_de_oferta_da_loja(a.get('titulo')), a.get('preco'))
        if not chave[0] or chave[1] is None:
            sem_chave += 1
            continue
        grupos.setdefault(chave, []).append(a)

    # OS GRUPOS QUE CONTAM, apurados UMA vez e lidos por todos os numeros daqui
    # (20.7): grupo de dois ou mais, em duas ou mais lojas.
    repetidos = [g for g in grupos.values()
                 if len(g) > 1 and len({_loja(a) for a in g}) > 1]

    maior, lojas_do_maior = 1, 1
    for grupo in repetidos:
        if len(grupo) > maior:
            maior, lojas_do_maior = len(grupo), len({_loja(a) for a in grupo})

    em_repetido = sum(len(g) for g in repetidos)

    return {
        'lojas': lojas,
        'no_preco_da_mediana': no_preco,
        'maior_grupo_de_titulo': maior,
        'lojas_do_maior_grupo': lojas_do_maior,
        # QUANTOS DOS `n` ESTAO DENTRO DE ALGUM GRUPO REPETIDO. E o numero que
        # faz a conta do leitor fechar, e ele NAO e `maior_grupo_de_titulo`.
        'anuncios_em_titulo_repetido': em_repetido,
        'titulos_repetidos': len(repetidos),
        # DESCONTADA A REPETICAO: cada grupo de k anuncios vale UM titulo, logo
        # o excesso e (em_repetido - titulos_repetidos). Anuncio sem chave de
        # titulo conta como titulo proprio, porque nao ha com que o casar.
        'titulos_distintos': len(servem) - (em_repetido - len(repetidos)),
        'sem_chave_de_titulo': sem_chave,
    }


def frase_do_mesmo_preco(n, c, preco_txt, mediana_e_o_menor):
    """A frase que explica a mediana colada no piso e a repeticao entre lojas.

    `c` e o dicionario de `contagem_do_mesmo_preco`. A forma muda com o mundo, e
    os dois ramos CALAM sozinhos: sem preco repetido nao ha mediana a explicar, e
    sem titulo repetido nao ha repeticao a declarar.

    O PRONOME SAIU EM 09/12/2026. A forma antiga comecava com *"3 deles"* e,
    quando o ramo do preco calava, esse `deles` chegava a tela como primeira
    palavra da frase, apontando para fora dela — para `os N anuncios de M lojas`
    do paragrafo anterior, se o leitor fizesse a ligacao, ou para as lojas, que e
    a outra leitura possivel. Agora cada ramo nomeia o que conta dentro de si.

    E A SEGUNDA AFIRMACAO DESTA FRASE NUNCA FOI MEDIDA: *"A mediana e igual ao
    menor preco"* era texto fixo do ramo, e ela e FALSA quando a maioria se
    concentra num preco que nao e o piso da faixa. Nao estava no ar em 09/12
    (nenhuma das duas paginas dispara este ramo hoje), e passa a depender de
    `mediana_e_o_menor`, que o chamador mede comparando os dois numeros.
    """
    pedacos = []
    # O RAMO QUE CALA: sem preco repetido a frase nao tem o que explicar, e
    # inventar uma seria prosa sobre o nada.
    if c['no_preco_da_mediana'] >= 2 and c['no_preco_da_mediana'] * 2 > n:
        if mediana_e_o_menor:
            pedacos.append('A mediana é igual ao menor preço porque %d dos %d '
                           'anúncios custam exatamente %s'
                           % (c['no_preco_da_mediana'], n, preco_txt))
        else:
            pedacos.append('%d dos %d anúncios custam exatamente %s, que é a '
                           'mediana' % (c['no_preco_da_mediana'], n, preco_txt))

    # O RAMO DA REPETICAO. Ele publica o TOTAL, e o maior grupo entra como
    # detalhe nomeado — nunca mais sozinho, fazendo as vezes do total.
    if c['titulos_repetidos'] == 1:
        pedacos.append('%d desses %d anúncios são o mesmo título, em %d lojas '
                       'diferentes e pelo mesmo preço — descontada a repetição, '
                       'a faixa sai de %d títulos diferentes'
                       % (c['anuncios_em_titulo_repetido'], n,
                          c['lojas_do_maior_grupo'], c['titulos_distintos']))
    elif c['titulos_repetidos'] >= 2:
        pedacos.append('%d desses %d anúncios repetem um título que outra loja '
                       'anuncia pelo mesmo preço: são %d títulos em mais de uma '
                       'loja, o maior deles em %d lojas diferentes — descontada '
                       'a repetição, a faixa sai de %d títulos diferentes'
                       % (c['anuncios_em_titulo_repetido'], n,
                          c['titulos_repetidos'], c['lojas_do_maior_grupo'],
                          c['titulos_distintos']))

    if not pedacos:
        return ''

    return '%s.' % ', e '.join(pedacos) if len(pedacos) == 2 else '%s.' % pedacos[0]


def _mundo_do_mesmo_preco(no_preco, maior, lojas_do_maior, em_repetido,
                          titulos_repetidos, titulos_distintos, lojas=0):
    """Monta o dicionario de contagem de um mundo de teste, sem banco nenhum."""
    return {
        'lojas': lojas,
        'no_preco_da_mediana': no_preco,
        'maior_grupo_de_titulo': maior,
        'lojas_do_maior_grupo': lojas_do_maior,
        'anuncios_em_titulo_repetido': em_repetido,
        'titulos_repetidos': titulos_repetidos,
        'titulos_distintos': titulos_distintos,
        'sem_chave_de_titulo': 0,
    }


MUNDOS_DO_MESMO_PRECO = (
    # (n, contagem, preco_txt, mediana_e_o_menor, pedaco exigido, pedaco proibido)
    #
    # MUNDO 1 — O PARAGRAFO QUE ESTAVA NO AR EM 09/12/2026 em
    # `/veiculos/patinete-eletrico/`, revisao 205, COBRADO: 4 era o maior grupo e
    # 11 dos 49 estavam dentro de algum grupo repetido. A frase antiga publicava
    # o 4.
    (49, _mundo_do_mesmo_preco(1, 4, 4, 11, 4, 42), 'R$ 2.178,00', False,
     '11 desses 49 anúncios repetem um título', 'deles servem o mesmo título'),
    (49, _mundo_do_mesmo_preco(1, 4, 4, 11, 4, 42), 'R$ 2.178,00', False,
     'são 4 títulos em mais de uma loja, o maior deles em 4 lojas diferentes', ''),
    (49, _mundo_do_mesmo_preco(1, 4, 4, 11, 4, 42), 'R$ 2.178,00', False,
     'a faixa sai de 42 títulos diferentes', ''),
    #
    # MUNDO 2 — A OUTRA PAGINA NO AR NO MESMO DIA, `/veiculos/bicicleta-eletrica/`,
    # e e a pior das duas: a tela dizia 3 e o banco tem 13 de 33 em SEIS titulos.
    (33, _mundo_do_mesmo_preco(4, 3, 3, 13, 6, 26), 'R$ 2.299,99', False,
     '13 desses 33 anúncios repetem um título', '3 deles'),
    (33, _mundo_do_mesmo_preco(4, 3, 3, 13, 6, 26), 'R$ 2.299,99', False,
     'são 6 títulos em mais de uma loja', ''),
    #
    # MUNDO 3 — O MUNDO DE 18/11/2026 na bicicleta, que e a razao desta frase
    # existir: SEIS dos sete no preco da mediana, e ela era o piso da faixa.
    (7, _mundo_do_mesmo_preco(6, 3, 3, 3, 1, 5), 'R$ 2.299,99', True,
     'A mediana é igual ao menor preço porque 6 dos 7 anúncios custam exatamente', ''),
    (7, _mundo_do_mesmo_preco(6, 3, 3, 3, 1, 5), 'R$ 2.299,99', True,
     '3 desses 7 anúncios são o mesmo título, em 3 lojas diferentes', ''),
    #
    # MUNDO 4 — A AFIRMACAO QUE NUNCA FOI MEDIDA: maioria concentrada num preco
    # que NAO e o piso. A frase nao pode dizer que a mediana e o menor preco.
    (7, _mundo_do_mesmo_preco(6, 1, 1, 0, 0, 7), 'R$ 2.299,99', False,
     '6 dos 7 anúncios custam exatamente R$ 2.299,99, que é a mediana',
     'igual ao menor preço'),
    #
    # MUNDO 5 — O MUNDO LIMPO: nada repetido e preco minoritario, frase VAZIA.
    # Ramo que cala e ramo, e sem mundo para ele a funcao passaria a afirmar
    # repeticao onde nao ha.
    (5, _mundo_do_mesmo_preco(1, 1, 1, 0, 0, 5), 'R$ 1.000,00', True, '', ''),
    #
    # MUNDO 6 — SO A METADE DO TITULO: preco minoritario, UM titulo repetido em
    # duas lojas. Ela sai sozinha porque titulo identico em duas lojas e
    # informacao para quem compara, em qualquer proporcao de preco.
    (10, _mundo_do_mesmo_preco(2, 2, 2, 2, 1, 9), 'R$ 1.000,00', True,
     '2 desses 10 anúncios são o mesmo título, em 2 lojas diferentes', 'títulos em mais de uma'),
    #
    # MUNDO 7 — UM GRUPO DE DOIS E OUTRO DE DOIS: dois titulos, quatro anuncios,
    # e o maior grupo (2) seria a metade do total. E o mundo em que a forma
    # antiga errava por dois sem nenhum grupo grande para disfarcar.
    (12, _mundo_do_mesmo_preco(1, 2, 2, 4, 2, 10), 'R$ 1.000,00', True,
     '4 desses 12 anúncios repetem um título', ''),
)


MUNDOS_DA_CARGA = (
    # (n, declaram, menor, maior, pedaco que a frase tem de conter)
    (6, 0, None, None, 'Nenhum dos 6'),
    (16, 1, 150, 150, 'Um dos 16'),
    (16, 3, 100, 100, 'dizem o mesmo número: 100 kg'),
    (16, 16, 60, 150, 'Todos os 16'),
    (16, 6, 60, 150, 'de 60 a 150 kg'),
)


# ---------------------------------------------------------------------------
# A FRASE DO PIVO DA F1 — a contagem que mais vale nesta ilha, e ela nasceu de
# uma prosa que afirmava o PIVO sem um anuncio declarando (04/11/2026)
#
# A camada declarada de `/veiculos/bicicleta-eletrica/` servia, escrito a mao:
# *"quase toda a faixa de baixo e dobravel, de PEDAL ASSISTIDO (...); o topo da
# faixa e a que tem ACELERADOR e motor forte — e e justamente ela que pode sair
# da categoria de bicicleta e entrar na de ciclomotor."*
#
# Medido no mesmo instante, nos seis anuncios que aquela pagina publica: ZERO
# declara acelerador e ZERO declara nao ter um. A frase punha os seis em dois
# lados do pivo da F1 — o que decide se a pessoa precisa de habilitacao — por
# PRECO, que nao e fonte de nada.
#
# E A ESPECIFICACAO DESTA ILHA JA PROIBIA ISSO NO BANCO, com estas palavras:
# "o enum de `acelerador` e pivo da F1, entao ele nao aceita nulo silencioso
# (...) e NUNCA cai no lado 'so pedal assistido' por omissao". A camada declarada
# fazia em prosa o que o esquema proibe no registro — e nenhuma regua desta ilha
# olhava para a prosa.
#
# O QUE A FRASE PODE DIZER E A CONTAGEM, e com zero declarando ela e a tese da
# ilha medida na propria vitrine: "todos falam, ninguem calcula".
def frase_do_pivo(n, declaram, com_acelerador, so_pedal):
    # O RAMO DO ZERO DIZIA "a diferenca entre andar sem habilitacao e precisar de
    # uma", NAS DUAS PAGINAS DE FAMILIA, e foi o item 3 do despacho de 06/11/2026:
    # a Resolucao 996/2023 decide a CATEGORIA e nao tem artigo nenhum sobre CNH,
    # entao dizer que o acelerador separa quem anda com e sem habilitacao e a ilha
    # afirmando o que a fonte dela nao diz — para o lado PERMISSIVO, que e o lado
    # caro. O que a categoria decide de verdade, e esta escrito na resolucao, e
    # placa e registro.
    if declaram == 0:
        return ('Nenhum dos %d anúncios diz se o veículo tem acelerador, e é o '
                'acelerador que decide se ele é bicicleta elétrica ou ciclomotor '
                '— duas categorias com regras de placa e registro diferentes.' % n)
    if com_acelerador and not so_pedal:
        return ('%d dos %d anúncios declaram acelerador no título; os outros não '
                'dizem se têm um, e é o acelerador que separa bicicleta elétrica '
                'de ciclomotor.' % (com_acelerador, n))
    if so_pedal and not com_acelerador:
        return ('%d dos %d anúncios declaram no título que não têm acelerador; os '
                'outros não dizem, e é o acelerador que separa bicicleta elétrica '
                'de ciclomotor.' % (so_pedal, n))

    return ('Dos %d anúncios, %d declaram acelerador no título e %d declaram não '
            'ter um; o resto não diz, e é o acelerador que separa bicicleta '
            'elétrica de ciclomotor.' % (n, com_acelerador, so_pedal))


MUNDOS_DO_PIVO = (
    # (n, declaram, com, so, pedaco que a frase tem de conter)
    (6, 0, 0, 0, 'Nenhum dos 6'),
    (16, 0, 0, 0, 'Nenhum dos 16'),
    (6, 2, 2, 0, '2 dos 6 anúncios declaram acelerador'),
    (6, 1, 0, 1, '1 dos 6 anúncios declaram no título que não têm'),
    (6, 5, 3, 2, 'Dos 6 anúncios, 3 declaram acelerador no título e 2'),
)


# A FRASE DO DOBRAVEL — a outra metade da mesma prosa falsa, e esta era apenas
# NAO CONTADA em vez de errada: `dobravel` esta no titulo ou nao esta.
def frase_do_dobravel(n, quantos):
    if quantos == 0:
        return 'Nenhum dos %d anúncios diz dobrável no título.' % n
    if quantos == n:
        return 'Os %d anúncios dizem dobrável no título.' % n
    if quantos == 1:
        return 'Um dos %d anúncios diz dobrável no título.' % n

    return '%d dos %d anúncios dizem dobrável no título.' % (quantos, n)


MUNDOS_DO_DOBRAVEL = (
    (6, 0, 'Nenhum dos 6'),
    (6, 6, 'Os 6 anúncios dizem'),
    (6, 1, 'Um dos 6'),
    (6, 5, '5 dos 6'),
)


# A FRASE DO PAR DE ENTRADA DA F2 — TENSAO E AMPERAGEM (04/11/2026)
#
# ELA NASCEU DE UMA FRASE QUE ESTAVA NO AR E NAO TINHA FONTE NENHUMA. A camada
# declarada da pagina da bicicleta mandava "olhar a tensao e a amperagem, e
# passar os dois na calculadora de autonomia" — instrucao CORRETA — e emendava,
# escrito a mao: *"bateria pequena em cidade de ladeira e a RECLAMACAO MAIS
# COMUM de quem compra sem fazer essa conta"*. Esta ilha nunca mediu reclamacao
# de ninguem: era um RANQUEAMENTO inventado, e a lista de quantificadores dos
# portoes de ar nao o via porque ele nao e um quantificador — e um SUPERLATIVO.
#
# E O NUMERO QUE A FRASE DEVIA DIZER E O MELHOR DESTA PAGINA: dos anuncios que
# ela publica, ZERO declara os DOIS no titulo. A pagina manda usar uma
# calculadora cujas duas entradas a propria vitrine nao entrega — a tese da ilha
# medida na vitrine, como a do pivo.
def frase_do_par_da_f2(n, os_dois, so_tensao, so_amperagem):
    if os_dois == 0 and so_tensao == 0 and so_amperagem == 0:
        return ('Nenhum dos %d anúncios declara a tensão e a amperagem no título '
                '— e são esses dois números que a calculadora de autonomia pede.' % n)
    if os_dois == 0:
        partes = []
        if so_tensao:
            partes.append('%d declara%s só a tensão'
                          % (so_tensao, '' if so_tensao == 1 else 'm'))
        if so_amperagem:
            partes.append('%d declara%s só a amperagem'
                          % (so_amperagem, '' if so_amperagem == 1 else 'm'))
        return ('Nenhum dos %d anúncios declara a tensão E a amperagem no mesmo '
                'título (%s) — e a calculadora de autonomia pede os dois.'
                % (n, ' e '.join(partes)))
    if os_dois == n:
        return ('Os %d anúncios declaram a tensão e a amperagem no título, que é '
                'o par que a calculadora de autonomia pede.' % n)
    if os_dois == 1:
        return ('Um dos %d anúncios declara a tensão e a amperagem no título; nos '
                'outros, o par que a calculadora de autonomia pede está na ficha.' % n)

    return ('%d dos %d anúncios declaram a tensão e a amperagem no título; nos '
            'outros, o par que a calculadora de autonomia pede está na ficha.'
            % (os_dois, n))


MUNDOS_DO_PAR_DA_F2 = (
    # (n, os_dois, so_tensao, so_amperagem, pedaco que a frase tem de conter)
    # O MUNDO REAL DAS DUAS PAGINAS em 04/11/2026: so a tensao, num anuncio so.
    (6, 0, 1, 0, 'Nenhum dos 6 anúncios declara a tensão E a amperagem'),
    (16, 0, 1, 0, '1 declara só a tensão'),
    (16, 0, 0, 0, 'Nenhum dos 16 anúncios declara a tensão e a amperagem no título'),
    (6, 6, 0, 0, 'Os 6 anúncios declaram'),
    (6, 1, 2, 0, 'Um dos 6 anúncios declara'),
    (16, 4, 3, 1, '4 dos 16 anúncios declaram'),
    (6, 0, 2, 1, '2 declaram só a tensão e 1 declara só a amperagem'),
)


def o_que_o_anuncio_declara_de_carga(a):
    """A celula da coluna de carga, e o que o `title` dela leva.

    Devolve `(celula, porque, porque_e_citacao)`. O terceiro valor e DECLARADO
    pela regua, nunca adivinhado aqui: `True` quer dizer que `porque` e o pedaco
    LITERAL do titulo do anuncio, `False` que e uma frase nossa. A diferenca
    importa porque o portao exige coisas diferentes das duas — a citacao tem de
    existir dentro do titulo, a frase nossa tem de estar acentuada.
    """
    valor, porque, e_citacao = rel.carga_declarada(a['titulo'])
    if valor is None:
        return ('o título não declara', porque, e_citacao)

    return ('até %d kg' % valor, porque, e_citacao)


# ---------------------------------------------------------------------------
# A ORDEM DA VITRINE E DADO, E A FRASE QUE A PAGINA PUBLICA SAI DESSE DADO
# (item 4 do despacho de 11/11/2026)
# ---------------------------------------------------------------------------
# O DEFEITO: `/sobre/` e `/divulgacao-de-afiliados/` declaravam o MESMO fato —
# o criterio que ordena a vitrine — com DUAS reguas diferentes. A primeira dizia
# `quem ordena uma lista aqui e o que o anuncio declara e o preco`; a segunda,
# `Primeiro vem quem a loja mostra como mais vendido na busca medida, e o
# desempate e o preco`. As duas concordavam no que a ordem NAO e (comissao) e
# discordavam no que ela E — e a ordem real e UMA, esta aqui, e nenhuma das duas
# a descrevia inteira.
#
# A 20.7 ja mediu o que isso da: "duas declaracoes do mesmo fato comecam iguais e
# so uma sobe". E a 32.4-c diz o conserto: "o conserto de uma frase duplicada nao
# e consertar as duas: e a segunda deixar de existir".
#
# ENTAO NAO HA FRASE ESCRITA A MAO EM LUGAR NENHUM. A ordem e declarada UMA vez,
# como dado, em `CHAVES_DE_ORDEM`; `ordenar()` monta a chave de ordenacao dela, e
# `frase_do_criterio_de_ordem()` monta a frase de leitor da MESMA tupla. As duas
# paginas recebem a frase pelo molde `{CRITERIO_DE_ORDEM}`, que o PHP preenche do
# campo `criterio_de_ordem_na_tela` deste arquivo. Mudar a ordem sem mudar a
# frase deixa de ser possivel: a frase nao existe separada da ordem.
#
# POR QUE `vendas` E NAO "mais vendido": a contagem vem da resposta da propria
# loja na busca que esta ilha mediu (`vendas` de cada anuncio, colhido com data),
# e a frase diz isso com todas as letras. Ela nao afirma que o produto e o mais
# vendido do mercado — afirmacao que esta ilha nao mede e que o `VOZ.md` proibe —,
# e e por isso que a palavra na tela e `vendas declaradas pela propria loja`.
CHAVES_DE_ORDEM = (
    {'campo': 'vendas', 'sentido': 'desc',
     'na_tela': 'o anúncio com mais vendas declaradas pela própria loja na busca que a gente mediu'},
    {'campo': 'preco', 'sentido': 'asc',
     'na_tela': 'o preço menor'},
)


def frase_do_criterio_de_ordem(chaves=CHAVES_DE_ORDEM):
    """A frase de leitor do criterio de ordem, montada das CHAVES de ordenacao.

    Primeira chave = quem vem primeiro; as seguintes = desempate, na ordem. A
    frase termina pela recusa que as duas paginas sempre fizeram e que e a razao
    de a secao 7 existir: comissao nunca ordena.
    """
    primeira = chaves[0]['na_tela']
    desempates = [c['na_tela'] for c in chaves[1:]]
    frase = 'Primeiro vem ' + primeira
    if len(desempates) == 1:
        frase += ', e o desempate é ' + desempates[0]
    elif desempates:
        frase += ', e o desempate é ' + ', depois '.join(desempates)
    return frase + ' — nunca a comissão que um programa paga.'


def ordenar(servem):
    """Secao 7, passo 3: desempate entre equivalentes. Ver o cabecalho.

    A chave sai de `CHAVES_DE_ORDEM`, que e a MESMA declaracao de onde sai a
    frase que a pagina publica. Escrever a chave aqui a mao seria a segunda
    declaracao do mesmo fato (20.7).
    """
    def chave(a):
        valores = []
        for c in CHAVES_DE_ORDEM:
            v = a.get(c['campo']) or 0
            valores.append(-v if c['sentido'] == 'desc' else v)
        return tuple(valores)

    return sorted(servem, key=chave)


def texto_do_cartao(item):
    r"""A CHAVE DE TEXTO DE UM CARTAO: o que o leitor LE nele, normalizado do mesmo
    jeito que o portao do ar normaliza. Funcao pura sobre um item (secao 8).

    EXATA, NUNCA PARECIDA, e isto nao e timidez: esta ilha ja decidiu DUAS vezes,
    por escrito, que titulo PARECIDO entre lojas nao prova produto — em 04/11 no
    proprio `escolher_carrossel` e em 16/11 no `marcar_repeticao_da_loja` — e a
    25.9 ja ensinou o que custa casar anuncio por semelhanca. Identidade LETRA POR
    LETRA depois de colapsar espaco nao e julgamento: e um fato sobre a string, e
    e exatamente o fato que o portao do ar mede.

    E E CASE-SENSITIVE DE PROPOSITO, pelo mesmo motivo: o
    `conferir-no-ar.py` compara o texto extraido do HTML com `re.sub(r"\s+", " ")`
    e `strip()`, sem baixar caixa. Baixar caixa aqui faria esta regua responder uma
    pergunta que aquele portao nao faz, e duas reguas que respondem perguntas
    diferentes sobre o mesmo fato e o jeito de ficar com as duas erradas.
    """
    return _re.sub(r'\s+', ' ', str(item.get('nome') or '')).strip()


def escolher_carrossel(linhas):
    """O CARROSSEL NUNCA REPETE UM PRECO ENQUANTO HOUVER OUTRO PRECO ESPERANDO FORA DELE.

    ITEM 3 DO DESPACHO DA RONDA DE 04/11/2026, e o defeito foi lido como um leitor
    leria. O carrossel da bicicleta era os CINCO primeiros de `servem`, e os cinco
    custavam `R$ 2.299,99` — em cinco lojas diferentes, com titulos que descrevem a
    mesma bicicleta dobravel. A SEXTA linha, a unica de outro preco (R$ 6.199,90),
    ficava de fora. Consequencia aritmetica, e ela estava certa: a pagina publicava
    "custa de R$ 2.299,99 a R$ 6.199,90, com a mediana em R$ 2.299,99 sobre os 6
    anuncios" — e **a mediana era o MINIMO**, porque 5 dos 6 tinham o mesmo preco.
    A frase de faixa e o primeiro paragrafo da pagina, e ela nao informava nada.

    E O DESEMPATE DECLARADO NUNCA ENGATAVA: a `ordem` deste arquivo diz "vendas
    medidas na API (decrescente), depois preco crescente", e com cinco precos
    iguais o segundo critério nao tem o que ordenar — o carrossel saia na ordem de
    vendas de cinco anuncios que, para quem le, sao a mesma oferta.

    A ESCOLHA, e ela e de PRECO e nao de produto. Deduplicar "oferta equivalente"
    exigiria afirmar que dois anuncios de duas lojas SAO o mesmo produto, e esta
    ilha nao mede isso: titulo parecido nao e prova, e a 25.9 ja ensinou o que
    custa casar anuncio por semelhanca. Preco e campo medido, lido da loja na mesma
    passada. Entao a regra fala do que esta medido: **enquanto houver preco que o
    carrossel ainda nao mostra, a vaga e dele.**

    O PISO DA 32.1 VEM ANTES DA DIVERSIDADE, e nessa ordem: a 32.1 pede "carrossel
    horizontal de 3 a 5 cartoes", e carrossel de 2 cartoes seria trocar um defeito
    de informacao por um de molde. Com dois precos e seis anuncios, saem TRES
    cartoes: os dois precos distintos mais o primeiro repetido da ordem da secao 7.

    A ORDEM DA SECAO 7 E PRESERVADA no que sai: a funcao escolhe QUEM entra e nunca
    reordena. Carrossel ordenado por diversidade mentiria sobre o criterio que a
    propria pagina declara no "como sabemos".

    O SEGUNDO EIXO, ACRESCENTADO EM 17/12/2026 E MEDIDO NO AR: **o mesmo TEXTO nao
    vai duas vezes.** O eixo de preco acima e certo e nao basta — dois anuncios de
    lojas diferentes podem trazer o titulo igual letra por letra com precos
    distintos, e foi o que a recoleta de 17/12 pos na pagina da bicicleta. A causa
    e a mesma em um nivel acima: a regra fala do que esta MEDIDO, e aqui o medido e
    a string. Ver `texto_do_cartao`, e a razao de a comparacao ser exata esta la.
    """
    escolhidos, sobra, quantas = [], [], {}
    textos = set()

    # PASSADA 1 — UMA VAGA POR PRECO **E UMA POR TEXTO**, na ordem da secao 7.
    for item in linhas:
        if len(escolhidos) >= TETO_DO_CARROSSEL:
            break
        preco = item['preco_numero']
        if preco in quantas:
            sobra.append(item)
            continue
        # O MESMO TEXTO NAO VAI DUAS VEZES AO CARROSSEL — medido no ar em
        # 17/12/2026, e o eixo de PRECO nao alcanca este caso.
        #
        # A recoleta daquele dia colocou em `/veiculos/bicicleta-eletrica/` dois
        # cartoes que, lado a lado, sao a MESMA frase letra por letra: o titulo
        # `Bicicleta EléTrica DobráVel Para Adultos 9Cavalo, Pedal Tripulado...`
        # servido pela loja `9Cavalo` a R$ 2.299,89 e pela `Tecido São Paulo` a
        # R$ 2.259,89. **O eixo de preco os APROVOU com razao** — os dois precos
        # sao distintos e nenhum estava na tela —, e nenhum outro portao os via,
        # porque a 20.4, a 32.5 e o portao de produto contam CARTAO e nao
        # comparam o texto de um com o do outro. Quem viu foi o
        # `conferir-no-ar.py`, no ar, na regua de paragrafo repetido: dois
        # `<li class="rdm-molde-cartao">` identicos em 227 caracteres, diferindo
        # so na foto, no preco e no link.
        #
        # ISTO NAO AFIRMA QUE OS DOIS ANUNCIOS SAO O MESMO PRODUTO, e a diferenca
        # importa: a regra e sobre a TELA, nao sobre identidade de produto. A
        # pagina nao pode dizer a mesma coisa duas vezes — e o leitor que compara
        # nao tem como distinguir dois cartoes cujo texto inteiro e igual, por
        # mais que o preco difira. Os dois anuncios seguem no banco, seguem na
        # TABELA (onde a linha carrega loja e preco e a comparacao faz sentido) e
        # o segundo so perde a vaga da PRIMEIRA TELA.
        #
        # E ELA NAO CUSTOU CARTAO NO CASO MEDIDO: recusado o 2o `9Cavalo`, a
        # passada 1 seguiu para a linha seguinte, que trazia um preco AINDA NAO
        # mostrado — o carrossel saiu com os mesmos 5 cartoes e 5 precos
        # distintos, com a faixa da tela MAIOR do que antes.
        texto = texto_do_cartao(item)
        if texto and texto in textos:
            sobra.append(item)
            continue
        quantas[preco] = 1
        textos.add(texto)
        escolhidos.append(item)

    # PASSADA 2 — AS VAGAS QUE SOBRARAM, com no maximo UMA repeticao por preco.
    # Carrossel de quatro quando ha vaga para cinco desperdicia a tela mais cara
    # da pagina; carrossel com cinco do mesmo preco e o defeito de 04/11. O teto
    # de duas ocorrencias e o meio: a segunda oferta de um preco e outra LOJA, que
    # e informacao de verdade para quem compara, e a terceira nao acrescenta nada.
    for item in sobra:
        if len(escolhidos) >= TETO_DO_CARROSSEL:
            break
        preco = item['preco_numero']
        if quantas.get(preco, 0) >= 2:
            continue
        # O eixo de TEXTO vale aqui tambem: a segunda oferta de um preco e
        # informacao porque e outra LOJA com outro anuncio — se o texto e o mesmo,
        # ela nao e informacao nenhuma, e o paragrafo repetido volta.
        texto = texto_do_cartao(item)
        if texto and texto in textos:
            continue
        quantas[preco] = quantas.get(preco, 0) + 1
        textos.add(texto)
        escolhidos.append(item)

    # PASSADA 3 — O PISO DE TRES DA 32.1 VENCE OS DOIS TETOS, o de preco E o de
    # texto, e so ele: familia que de fato tem um preco so (quatro ofertas, um
    # valor) sairia com dois cartoes, e carrossel de dois nao e o molde. Aqui a
    # repeticao e o que o mercado tem, nao uma escolha nossa.
    #
    # E O PISO VENCER O EIXO DE TEXTO E DELIBERADO, com o custo na mesa: numa
    # familia em que a loja repete o MESMO anuncio em tres vitrines e nao ha um
    # quarto texto, o carrossel sai com paragrafo repetido e o `conferir-no-ar.py`
    # reprova a pagina. Preferir isso a um carrossel de dois e a escolha da 32.1, e
    # o dia em que acontecer o defeito aparece NO PORTAO DO AR, nomeado, em vez de
    # a pagina encolher calada. Hoje nenhuma das tres familias chega nesse caso.
    for item in sobra:
        if len(escolhidos) >= PISO_DA_30_2:
            break
        if item not in escolhidos:
            escolhidos.append(item)

    posicao = {id(x): i for i, x in enumerate(linhas)}

    return sorted(escolhidos, key=lambda x: posicao[id(x)])


# ---------------------------------------------------------------------------
# O DEGRAU DA ESCADA DE COMPRA DA 25.1 — item 3 do despacho da ronda de
# 16/11/2026, e a regua dele e a da 25.10.
#
# O DEFEITO QUE ISTO FECHA, medido item por item em `vitrine-de-produto.json`:
# os 24 itens das tres paginas estavam gravados com `degrau: 1` e NENHUM e loja
# oficial de fabricante. A 25.1 define o degrau 1 como "Loja oficial do
# fabricante na Shopee" e o degrau 3 como "Anuncio de vendedor comum na Shopee.
# Ultimo recurso" — e as lojas eram `3B LOJA`, `Boa sorte vem`, `vipcasa`,
# `GTRBSHOP`, `Auto Home Shop` (a loja que a propria 25.10 nomeia como exemplo
# de quem NAO e fabricante de nada do que vende). Quem lesse o banco pela 25.1
# lia "loja oficial do fabricante" em 24 anuncios de revendedor.
#
# E A CAUSA NAO FOI DESCUIDO: o comentario que ficava aqui dizia, com todas as
# letras, *"Estes links sao `url_produto` encurtado, ou seja FICHA, entao o
# degrau de compra e 1"*. A deducao e falsa e e facil de fazer — ficha de
# produto e o que o degrau 1 e o 3 TEM EM COMUM; o que separa os dois e DE QUEM
# e a loja. Comentario que declara um mecanismo parece conferido e nao mede
# nada (20.7).
#
# E O NOME ERA A OUTRA METADE DO PROBLEMA: o campo chamava-se `degrau`, e nesta
# ilha `degrau_da_escada`, `degrau_escolhido` e o `degrau` de `escada_medida`
# guardam o degrau da ESCADA DE PALAVRA-CHAVE da 25.6. Duas escadas, um nome.
# Ele passa a ser `degrau_de_compra`, e a escada de chaves segue em
# `degrau_da_escada_de_chaves`.
#
# A REGUA, E ELA E A DA 25.10 AO PE DA LETRA: o degrau 1 se mede pelo NOME DA
# LOJA CARREGAR A MARCA DO REGISTRO, e a lista de marcas sai do banco desta
# ilha (`dados/veiculos.json`), nunca de uma lista escrita aqui — e a disciplina
# da 25.9(3), *"a lista de codigos sai do banco, nunca de lista escrita na
# regua"*. `shopType` (gravado como `tipo_de_loja`) NAO e consultado como
# decisor: a 25.10 mediu que ele e o programa de vendedor da plataforma e saiu
# `[1]` em `Auto Home Shop` e `[]` em `HONEYWHALE-Scooter`. Ele viaja ao lado,
# como procedencia.
#
# E CADA ITEM LEVA A FRASE DE COMO O DEGRAU FOI MEDIDO, que e a outra metade da
# exigencia da 25.10: *"toda ilha grava, junto do degrau, COMO ele foi medido,
# em palavras, no proprio registro. Degrau sem essa frase e degrau que ninguem
# consegue reauditar."*
# ---------------------------------------------------------------------------
_COLETOR = []


def _coletor():
    """O coletor, carregado UMA vez. Ele e o dono de `anuncios-por-consulta.json`,
    e e dele que saem as regras sobre quem entra na pagina e as contagens de
    coleta — este gerador LE, nunca refaz a conta (20.7)."""
    if not _COLETOR:
        _COLETOR.append(_modulo('coletor_por_consulta',
                                os.path.join(RAIZ, 'ferramentas',
                                             'coletar-por-consulta.py')))
    return _COLETOR[0]


def rel_quarentena(bloco):
    """A contagem de aposentadorias por causa, LIDA do coletor (20.7)."""
    return _coletor().causas_em_quarentena(bloco)


# O `alt` DA FOTO MORA EM `gerar-f2.py`, COM AS OUTRAS FRASES DA VOZ DA TELA
# (onde elas estao desde 10/11/2026), e nao aqui: a pagina da F2 monta cartao de
# VEICULO por outro caminho e precisa da MESMA funcao. Medido no ar em 18/11: com
# o conserto so deste lado, `/autonomia-patinete-eletrico/` seguiu servindo
# `alt=""` — a 32.5-c outra vez. Este modulo JA importa `gerar-f2.py` (`_VOZ`),
# entao a seta aponta para la e nao ha ciclo.
alt_da_foto = _VOZ.alt_da_foto


def imagem_do_cartao(anuncio, nome_na_tela, consulta):
    """A foto do cartao, com o `alt` escrito pela ilha (ver `alt_da_foto`).

    O banco de coleta segue guardando em `imagem.alt` o nome do anuncio — o que
    esta funcao faz e escolher o que VAI A TELA, sem tocar na procedencia. O
    titulo cru continua em `titulo`, no `anuncios-por-consulta.json`.

    A TRAVA E POSITIVA E DENUNCIA (20.8): atributo vazio, ou igual ao nome que o
    cartao imprime ao lado, para a geracao aqui em vez de chegar a tela e virar
    `alt=""` calado na casca. A guarda de 11/11/2026 na casca continua la, e
    passa a ser ultimo recurso: com esta trava ela nao tem como disparar.
    """
    imagem = anuncio.get('imagem')
    if not imagem:
        return imagem
    nova = dict(imagem)
    nova['alt'] = alt_da_foto(consulta)
    nova['alt_como_foi_escrito'] = (
        'escrito por esta ilha a partir da consulta da pagina (%r), que e a '
        'classe do veiculo; o titulo do anuncio NAO entra, porque o cartao o '
        'imprime no `<p>` encostado na foto e repeti-lo faria o leitor de tela '
        'dizer a mesma cadeia duas vezes (11/11/2026)' % ((consulta or '').strip(),))

    if not nova['alt'].strip():
        raise ValueError('`alt` da foto saiu vazio: atributo vazio declara '
                         'imagem decorativa, e foto de produto em cartao de '
                         'compra e conteudo')
    if nova['alt'] == (nome_na_tela or ''):
        raise ValueError('`alt` da foto saiu IGUAL ao nome que o cartao imprime '
                         'ao lado (%r): a casca o esvaziaria pela guarda de '
                         '11/11/2026 e a foto voltaria a ser decorativa'
                         % (nome_na_tela,))

    return nova


def marcas_do_registro():
    """As marcas que o banco desta ilha conhece, normalizadas. Nunca uma lista
    escrita aqui: lista na regua envelhece calada quando o banco cresce."""
    with open(VEICULOS, encoding='utf-8') as f:
        registros = json.load(f).get('registros') or []
    marcas = {}
    for r in registros:
        bruta = (r.get('marca') or '').strip()
        if bruta:
            marcas[_sem_acento(bruta)] = bruta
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
    nome = _sem_acento(loja)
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


def montar(bloco, editorial_da_pagina):
    # AS MARCAS DO REGISTRO, LIDAS UMA VEZ POR PAGINA: elas sao a regua do
    # degrau 1 da 25.1 pela 25.10, e vem do banco desta ilha.
    marcas = marcas_do_registro()
    # O piso de compra desta consulta, colhido por coletar-piso-da-vitrine.py.
    # Este gerador roda na bancada SEM REDE, entao ele LE o piso e nunca o gera.
    piso = bloco.get('piso_da_busca') or {}
    # QUEM ENTRA NA PAGINA SAI DO COLETOR, QUE E O DONO DO ARQUIVO (20.7): ele
    # junta `serve` (e o produto desta pagina) com a repeticao da propria loja
    # (16/11/2026). Escrever `a['serve']` aqui a mao deixaria esta tela servindo
    # a oferta repetida enquanto o `resumo` do banco ja a tirou das contas — as
    # duas metades da mesma pagina discordando, que e o defeito que a 32.5-c
    # nomeia.
    servem = ordenar([a for a in bloco['anuncios']
                      if _coletor().entra_na_pagina(a) and a.get('url_afiliado')
                      and a.get('preco') is not None])
    if len(servem) < PISO_DA_30_2:
        return None, ('menos de %d anuncios que servem COM link e preco: %d'
                      % (PISO_DA_30_2, len(servem)))

    precos = sorted(a['preco'] for a in servem)
    rotulos = {}
    for a in servem:
        rotulos[a['rotulo_de_potencia']] = rotulos.get(a['rotulo_de_potencia'], 0) + 1
    declaram_watt = sum(v for k, v in rotulos.items() if k != 'sem_watt')
    # A LISTA VEM DA REGUA, NAO DAQUI (25/12/2026). Esta linha trazia a tupla
    # `('nominal', 'pico', 'os_dois')` escrita a mao, e no minuto em que a regua
    # ganhou `pico_e_outro_watt` ela gerou `dizem_qual 0` para a pagina da moto
    # com o `resumo` do mesmo banco dizendo 1. Rotulo novo nao pode depender de
    # alguem se lembrar de dois lugares.
    dizem_qual = sum(v for k, v in rotulos.items()
                     if k in rel.ROTULOS_QUE_DIZEM_QUAL_WATT)
    declaram_carga, carga_menor, carga_maior = rel.faixa_de_carga(servem)
    # O PIVO DA F1 E O DOBRAVEL, CONTADOS DO TITULO. Os dois entraram em
    # 04/11/2026, quando a camada declarada da pagina da bicicleta foi medida
    # afirmando os DOIS lados do pivo com ZERO anuncio declarando um deles.
    declaram_pivo, com_acelerador, so_pedal = rel.contagem_do_pivo(servem)
    dobraveis = rel.contagem_do_dobravel(servem)
    # O PAR DE ENTRADA DA F2, CONTADO DO TITULO (04/11/2026): entrou quando a
    # camada declarada da pagina da bicicleta foi medida afirmando um
    # RANQUEAMENTO de reclamacao que esta ilha nunca mediu.
    par_dois, par_so_v, par_so_ah = rel.contagem_do_par_da_f2(servem)

    cartoes, linhas = [], []
    for a in servem:
        # O DEGRAU DE COMPRA E MEDIDO UMA VEZ POR ANUNCIO, e as duas pontas
        # (o numero e a frase de como foi medido) saem da MESMA chamada: duas
        # chamadas da mesma funcao sao duas declaracoes do mesmo fato (20.7).
        compra = degrau_de_compra(a, marcas)
        nome_na_tela = rel.nome_do_anuncio(a['titulo'])
        item = {
            # O NOME SAI DO TITULO DA LOJA SEM A CABECA DE CAMPANHA (16/11/2026):
            # a pagina publicava `11.11 Moto Eletrica Adulto Panda A4 ...` como
            # NOME DO VEICULO no primeiro cartao. Quem provou que `11.11` nao e
            # nome foi a propria loja, que publicou o mesmo produto sem ele —
            # ver `marcador_de_campanha` na regua. O titulo INTEIRO do vendedor
            # segue no banco, em `anuncios-por-consulta.json`: o que muda e o
            # que a tela chama de nome, nunca o que a loja escreveu.
            'nome': nome_na_tela,
            'preco': real(a['preco']),
            'preco_numero': a['preco'],
            # A DATA DO PRECO DEIXA DE EXISTIR SO EM PORTUGUES (12/11/2026).
            # `preco_nota` e a frase da TELA e ela sempre foi cuidadosa — diz
            # "(preco de 04/11/2026)" ao lado do numero. A camada que a visao
            # geral de IA ingere nao dizia data nenhuma: o `price` do `Offer`
            # saia cru. Para o JSON-LD poder dizer a MESMA data sem ninguem a
            # digitar duas vezes, a data passa a existir como CAMPO ISO, e a
            # frase da tela e DERIVADA dele logo abaixo deste dicionario —
            # nunca o contrario. E a 32.4-c ao pe da letra: "o conserto de uma
            # frase duplicada nao e consertar as duas: e a segunda deixar de
            # existir". O campo e por LINHA e nao da pagina, porque e o anuncio
            # que tem data de leitura; hoje as 21 linhas das duas paginas foram
            # lidas no mesmo dia, e vitrine recolhida em duas passadas nao tera.
            #
            # O PRECO GANHOU DATA PROPRIA EM 04/12/2026, e a oracao acima ja
            # previa o dia: *"vitrine recolhida em duas passadas nao tera"*. O
            # caso medido e um andar abaixo do que ela imaginou — nao e a
            # PAGINA lida em duas passadas, e o MESMO anuncio com preco de hoje
            # e foto de dois dias atras. O item 2 do despacho de 04/12 pediu o
            # `preco_colhido_em` do `22294726082` recoletado, e recoletar o
            # preco sozinho pela `aplicar-preco-remedido.py` nao autoriza
            # afirmar que a foto e o titulo foram relidos no mesmo dia.
            # Entao: data propria quando ela existe, `coletado_em` quando nao.
            # Uma grandeza, um campo, uma data — a mesma licao do `mudou_em` do
            # manifest, de 23/11: campo que carrega duas grandezas publica a
            # errada, e publica calado.
            'preco_colhido_em': a.get('preco_colhido_em') or a['coletado_em'],
            'preco_nota': '',
            'especificacao': o_que_o_anuncio_declara(a),
            # A CARGA QUE O TITULO DECLARA, E `carga_porque` E UMA DE DUAS
            # COISAS — por isso o campo ao lado existe, e por isso ele e
            # GRAVADO e nao deduzido na hora de servir.
            #
            # O COMENTARIO QUE ESTAVA AQUI DIZIA `nunca uma frase nossa`, E ERA
            # FALSO NAS DUAS PONTAS, medido no ar em 10/11/2026 as 16h3xZ:
            # `/veiculos/patinete-eletrico/` servia, no `title` da celula,
            # `o titulo nao declara nenhum kg` NOVE vezes (frase nossa, e sem
            # acento) e `suporta ate 150kg` (a NORMALIZACAO do pedaco, que nao
            # se acha no anuncio que escreve `Suporta Até 150kg`). Comentario
            # que declara um mecanismo parece conferido e nao mede nada (20.7).
            #
            # `carga_porque_e_citacao=True` -> pedaco LITERAL do titulo, que se
            # confere abrindo o anuncio (secao 24). `False` -> frase nossa, na
            # voz do leitor e acentuada, dizendo por que a ilha nao afirma a
            # carga daquele anuncio.
            'carga': o_que_o_anuncio_declara_de_carga(a)[0],
            'carga_porque': o_que_o_anuncio_declara_de_carga(a)[1],
            'carga_porque_e_citacao': o_que_o_anuncio_declara_de_carga(a)[2],
            'url': a['url_afiliado'],
            'programa': 'shopee',
            # DOIS "DEGRAUS" DIFERENTES, E JUNTA-LOS FOI DEFEITO SILENCIOSO POR
            # DEZESSEIS DIAS. `degrau_da_escada_de_chaves` e o degrau da escada
            # de CHAVES da 25.6 (que palavra achou o produto na loja). O degrau
            # de COMPRA da 25.1 e o que o cartao da casca le para decidir o
            # rotulo do botao: ficha diz "Ver na Shopee", busca diz "Ver ofertas
            # na Shopee". Ele chamava-se `degrau` — o mesmo nome — e vinha
            # gravado `1`, "loja oficial do fabricante", em 24 anuncios de
            # revendedor. Agora ele tem NOME proprio e e MEDIDO: ver
            # `degrau_de_compra()`, logo acima, e a 25.10.
            'degrau_de_compra': compra[0],
            'degrau_de_compra_como_medido': compra[1],
            'degrau_da_escada_de_chaves': a['degrau_da_escada'],
            # `shopType` DA 25.10, GRAVADO COMO PROCEDENCIA E NUNCA COMO
            # DECISOR: ele viaja ao lado do degrau para quem for reauditar a
            # escolha nao ter de voltar ao `anuncios-por-consulta.json`.
            'tipo_de_loja': a.get('tipo_de_loja'),
            # O `alt` DA FOTO E TEXTO DA PAGINA, E POR ISSO ELE DERIVA DO `nome`
            # DA TELA E NAO DO TITULO CRU (16/11/2026, conferido no ar na mesma
            # passada que o nome). O conserto do nome foi ao ar e a METADE DO
            # `alt` NAO VIAJOU: a revisao 102 servia `alt="11.11 Moto Eletrica
            # Adulto Panda A4 ..."` no primeiro cartao de
            # `/veiculos/moto-eletrica/`, com o nome visivel ja limpo. E a
            # 32.5-c ao pe da letra — e quem leu o `alt` foi um `grep` por
            # `11.11` no HTML servido, nao um portao. Derivar aqui, do mesmo
            # campo, e o que torna as duas metades incapazes de divergir.
            'imagem': imagem_do_cartao(a, nome_na_tela, bloco['consulta']),
            'loja': a['loja'],
            # ITEM 4 DO DESPACHO DE 30/10/2026 — O PAR DA 25.4-b E O PISO DA 25.2.
            # As 21 ofertas desta vitrine iam para a tela com SO `url`, o
            # encurtado da ficha: INTESTAVEIS pela 25.4-b (sem `url_produto` nao
            # ha como conferir se o anuncio vive) e SEM PISO pela 25.2 (no dia em
            # que o anuncio esgotar, o cartao fica sem saida de compra).
            # OS TRES PRIMEIROS NAO FORAM COLHIDOS AGORA: vinham da MESMA chamada
            # da API que devolveu `url_afiliado`, e e por isso que a 25.4-b.1
            # esta atendida sem remendo — os dois lados do par sao da mesma
            # oferta, da mesma leitura. Eles so nao chegavam ate aqui.
            'url_produto': a.get('url_produto'),
            'shop_id': a.get('shop_id'),
            'item_id': a.get('item_id'),
            'par_colhido_em': a.get('coletado_em'),
            # O PISO E DA CONSULTA, nao do anuncio, e a causa esta escrita em
            # coletar-piso-da-vitrine.py: a chave que achou TODOS os anuncios
            # desta pagina e uma so, e e ela que a 25.2 pode oferecer como saida
            # honesta. Ele nunca e montado aqui — vem colhido, com data.
            'url_busca': (piso or {}).get('url_busca'),
            'url_busca_produto': (piso or {}).get('url_busca_produto'),
            'piso_medido_em': (piso or {}).get('medido_em'),
        }
        # A FRASE DA TELA SAI DO CAMPO ISO, UMA LINHA DEPOIS DO DICIONARIO.
        # Enquanto as duas nasciam lado a lado do mesmo `a['coletado_em']`,
        # eram DUAS declaracoes do mesmo fato — e a 20.7 ja mediu nesta fabrica
        # o que isso da: "duas declaracoes do mesmo fato comecam iguais e so
        # uma sobe". Agora ha uma fonte e duas leituras dela.
        item['preco_nota'] = '(preço de %s)' % data_br(item['preco_colhido_em'])
        linhas.append(item)

    # QUEM VAI AO CARROSSEL E ESCOLHIDO, NAO CORTADO NO TETO — ver
    # escolher_carrossel(). Ate 04/11/2026 esta linha era `if i < TETO`, e era
    # ela que publicava cinco cartoes do mesmo preco na pagina da bicicleta.
    cartoes = escolher_carrossel(linhas)

    # AS RECUSAS VAO PARA A TELA, porque a secao 7 manda a pagina dizer o que
    # deve ao leitor sobre quem NAO entrou — e aqui o que nao entrou e, na
    # maioria, acessorio e brinquedo que a loja devolve na mesma busca.
    recusas = {}
    for a in bloco['anuncios']:
        if not a['serve']:
            recusas[a['recusado_por']] = recusas.get(a['recusado_por'], 0) + 1

    # A CONTAGEM DO MESMO PRECO, FEITA UMA VEZ: o dicionario e o portao leem o
    # mesmo numero, nunca cada um a sua conta (20.7).
    _mp = contagem_do_mesmo_preco(servem, round(statistics.median(precos), 2))

    # A DATA DA PAGINA E A MAIS RECENTE DO QUE ELA SERVE, E ELA NAO E O
    # `colhido_em` — medido no ar em 10/12/2026, e o portao de ar foi quem pegou.
    #
    # O DEFEITO: `/veiculos/moto-eletrica/` servia *"(preco de 10/12/2026)"* em
    # dois cartoes com `dateModified: 2026-12-09`, e o `conferir-no-ar.py`
    # reprovou com a frase certa — *"a pagina exibe dado mais novo do que a
    # propria modificacao"*. A causa e de VOCABULARIO: `colhido_em` responde
    # *quando a BUSCA foi feita* (07/12, e isso e fato da coleta, impresso na
    # prestacao de contas ao leitor), e `dateModified` responde *quando a PAGINA
    # mudou*. Os dois eram o mesmo campo, e no dia em que um anuncio ganhou preco
    # mais novo que a busca — pela volta da quarentena de hoje, e antes dela pelo
    # `aplicar-preco-remedido.py`, que escreve `preco_colhido_em` por anuncio —
    # as duas perguntas passaram a ter respostas diferentes.
    #
    # POR QUE NAO SE CONSERTA SUBINDO O `colhido_em`: a pagina imprime
    # `colhido_em_br` na frase que presta contas da busca (*"a busca devolveu N
    # ofertas"*). Subi-lo faria a pagina afirmar que a busca foi feita hoje, que
    # e falso — e trocar um defeito de data por uma afirmacao falsa e pior, pela
    # mesma razao que a 25.11 da para a conta que nao fecha na tela.
    #
    # ELA E DERIVADA E DIZ DE ONDE VEIO, porque data sem procedencia na tela e o
    # que a 23.4 proibe.
    datas_do_que_serve = [bloco['colhido_em']] + [
        c['preco_colhido_em'] for c in cartoes if c.get('preco_colhido_em')]
    data_da_pagina = max(d for d in datas_do_que_serve if d)
    de_onde = ('a busca (`colhido_em`)' if data_da_pagina == bloco['colhido_em']
               else 'o preco mais novo de um cartao (`preco_colhido_em`), mais recente que a busca')

    return {
        'id': bloco['id'],
        'consulta': bloco['consulta'],
        'slug': bloco['slug'],
        'chave_da_loja': bloco['chave_escolhida'],
        'degrau_da_escada': bloco['degrau_escolhido'],
        'colhido_em': bloco['colhido_em'],
        'colhido_em_br': data_br(bloco['colhido_em']),
        'data_da_pagina': data_da_pagina,
        'data_da_pagina_de_onde': de_onde,
        'numeros': {
            'n': len(servem),
            'de': real(precos[0]),
            'ate': real(precos[-1]),
            'mediana': real(statistics.median(precos)),
            'de_numero': precos[0],
            'ate_numero': precos[-1],
            'declaram_watt': declaram_watt,
            'dizem_qual_watt': dizem_qual,
            'sem_watt': rotulos.get('sem_watt', 0),
            'frase_do_rotulo': frase_do_rotulo(len(servem), declaram_watt, dizem_qual),
            'declaram_carga': declaram_carga,
            'carga_de': carga_menor,
            'carga_ate': carga_maior,
            'frase_da_carga': frase_da_carga(len(servem), declaram_carga,
                                             carga_menor, carga_maior),
            'declaram_pivo': declaram_pivo,
            'com_acelerador': com_acelerador,
            'so_pedal_assistido': so_pedal,
            'frase_do_pivo': frase_do_pivo(len(servem), declaram_pivo,
                                           com_acelerador, so_pedal),
            'dobraveis': dobraveis,
            'frase_do_dobravel': frase_do_dobravel(len(servem), dobraveis),
            'par_da_f2_os_dois': par_dois,
            'par_da_f2_so_tensao': par_so_v,
            'par_da_f2_so_amperagem': par_so_ah,
            'frase_do_par_da_f2': frase_do_par_da_f2(len(servem), par_dois,
                                                     par_so_v, par_so_ah),
            # ITEM 4 DO DESPACHO DE 18/11/2026 — A FRASE CONTA O QUE ELA CONTA.
            # `lojas` vai a tela porque "7 anuncios" e "7 lojas" sao dois fatos
            # diferentes e a frase afirmava um so; as outras sao o que explica a
            # mediana colada no piso e a repeticao entre lojas. Ver
            # `frase_do_mesmo_preco`.
            #
            # OS TRES CAMPOS NOVOS DE 09/12/2026, e eles existem porque o campo
            # que ia a tela respondia a pergunta errada: `maior_grupo_de_titulo`
            # e o MAIOR BOLO de anuncios iguais e
            # `anuncios_em_titulo_repetido` e QUANTOS DOS `n` nao sao observacao
            # independente. A tela publicava o primeiro numa frase que o leitor
            # soma como se fosse o segundo. O nome antigo era
            # `mesmo_titulo_em_outras_lojas`, que nao dizia "maior" em lugar
            # nenhum — e nome que nao diz o recorte e como a tela o perdeu.
            'lojas': _mp['lojas'],
            'no_preco_da_mediana': _mp['no_preco_da_mediana'],
            'maior_grupo_de_titulo': _mp['maior_grupo_de_titulo'],
            'lojas_do_maior_grupo': _mp['lojas_do_maior_grupo'],
            'anuncios_em_titulo_repetido': _mp['anuncios_em_titulo_repetido'],
            'titulos_repetidos': _mp['titulos_repetidos'],
            'titulos_distintos': _mp['titulos_distintos'],
            'sem_chave_de_titulo': _mp['sem_chave_de_titulo'],
            'frase_do_mesmo_preco': frase_do_mesmo_preco(
                len(servem), _mp, real(statistics.median(precos)),
                round(statistics.median(precos), 2) == precos[0]),
            'lidas': bloco['resumo']['ofertas_lidas'],
            'recusadas': bloco['resumo']['ofertas_recusadas'],
            'recusas_por_causa': recusas,
            # QUANTAS SAIRAM DEPOIS DA COLETA, por nao vender mais (item 1 do
            # despacho de 11/11/2026). `lidas` e `recusadas` sao fato do dia da
            # coleta e nao mudam; esta contagem e o que mudou DESDE ela, e vai
            # para a tela porque a prestacao de contas da pagina diz quantas
            # ofertas a busca devolveu e quantas ficaram de fora — sem este
            # numero a conta nao fecha para quem a soma, e conta que nao fecha
            # na tela e pior que conta ausente.
            # O NUMERO QUE FECHA A SOMA E O `nesta_coleta`, E NAO O ACUMULADO —
            # consertado em 09/12/2026, com o defeito medido no ar em
            # `/veiculos/patinete-eletrico/`: a tela servia *"Outras 3 sairam da
            # lista depois dessa leitura"* contra `ofertas_aposentadas_nesta_coleta:
            # 1`, e a subtracao do leitor dava 60 - 9 - 3 - 1 = 47 contra as 49
            # linhas da tabela. Aposentado de coleta VELHA que a loja nao devolveu
            # nesta leitura nunca esteve dentro das `lidas` desta leitura, e o
            # proprio coletor escreve isso ao lado do campo: *"e o numero que faz a
            # soma da pagina fechar, e ele NAO e `ofertas_aposentadas`"*. A conta
            # certa ja era cobrada no BANCO por `aplicar-aposentadoria-de-anuncio.py
            # --conferir` (`ofertas_lidas == anuncios + nesta_coleta`) — o campo
            # errado era lido UM ANDAR ACIMA, na travessia para a tela. E a 20.7
            # com o sinal de sempre: dois nomes para o mesmo fato, a regua em um dos
            # dois. Os DOIS vao daqui, cada um com o nome da pergunta que responde.
            'aposentadas_nesta_leitura': int(
                bloco['resumo'].get('ofertas_aposentadas_nesta_coleta') or 0),
            # O ACUMULADO, que e outra pergunta: quantos anuncios desta consulta
            # estao em quarentena HOJE, de todas as coletas. Ele NAO se subtrai das
            # `lidas` e a tela o diz em frase propria, com as causas da 25.11.
            'aposentadas': int(bloco['resumo'].get('ofertas_aposentadas') or 0),
            # QUANTAS FICARAM DE FORA PORQUE A PROPRIA LOJA AS REPETE
            # (16/11/2026). Mesma razao de `aposentadas` existir: `lidas` e
            # `recusadas` sao fato do dia da coleta, e sem este numero a conta
            # que o leitor faz de cabeca nao fecha com o tamanho da tabela.
            # LIDO do dono do arquivo, nunca refeito aqui (20.7).
            'repetidas': int(bloco['resumo'].get('ofertas_repetidas_pela_loja') or 0),
            # A CAUSA DE CADA APOSENTADORIA, EM ROTULO, PARA A TELA PODER
            # DIZE-LA EM PALAVRAS (25.11). Ate 16/11/2026 a tela servia
            # "esgotado" para TODA aposentadoria, e desde 13/11 isso era FALSO
            # em `/veiculos/patinete-eletrico/`, que tem um anuncio aposentado
            # por "O produto nao existe". A 25.11 pede a causa em palavras, e a
            # frase e honesta "porque e verdade" — frase que diz a causa errada
            # e pior que frase ausente. A contagem e LIDA do dono do arquivo,
            # nunca refeita aqui (20.7).
            'aposentadas_por_causa': rel_quarentena(bloco),
        },
        'cartoes': cartoes,
        'linhas': linhas,
        'ordem': 'vendas medidas na API (decrescente), depois preço crescente — '
                 'o desempate entre equivalentes da seção 7',
    }, None


def gerar():
    anuncios = ler(ANUNCIOS)
    editorial = ler(EDITORIAL)
    decl = {p['id']: p for p in editorial['paginas']}

    paginas, recusadas = [], []
    for bloco in anuncios['consultas']:
        if not bloco.get('publicar_declarado'):
            recusadas.append({'id': bloco['id'],
                              'causa': 'nao declarada para publicar em consultas-de-produto.json'})
            continue
        if bloco['id'] not in decl:
            recusadas.append({'id': bloco['id'],
                              'causa': 'colhida e sem camada editorial em paginas-de-produto.json'})
            continue
        v, causa = montar(bloco, decl[bloco['id']])
        if v is None:
            # `colhido_em` ENTRA AQUI, E ELE NAO E ENFEITE (18/11/2026): a pagina
            # que existe e esta sem vitrine precisa de uma DATA para o
            # `dateModified` do `WebPage`, e sem ele a casca nao serve o no —
            # foi uma das seis afirmacoes com que `conferir-no-ar.py` reprovou
            # `/veiculos/moto-eletrica/` naquele dia.
            #
            # E A PRIMEIRA TENTATIVA DE DAR ESSA DATA FALHOU NO AR, pelo motivo
            # que esta linha existe para fechar: o snippet foi ler
            # `anuncios-por-consulta`, que tem `publicar: false` no manifest e
            # portanto NAO existe como option no WordPress. O `id` dele aparece
            # no manifest como o de qualquer outro dado, e eu li a presenca do id
            # como publicacao sem olhar o campo. `nao_nasceram` mora na VITRINE,
            # que e publicada — entao a data tem de viajar com ela.
            #
            # E O `piso_da_busca` VIAJA COM ELA, pelo MESMO motivo e um degrau
            # acima (19/11/2026). A pagina que perde a vitrine caia na caixa de
            # ausencia servindo ZERO link de loja — medido no ar em
            # `/veiculos/moto-eletrica/`, a pagina de 823 mil buscas/mes, tres
            # dias assim: zero cartao, zero `shopee.com.br`, zero `sponsored`, e
            # os dois unicos links externos eram as fontes do Google. O piso da
            # 25.2 estava no BANCO daquela consulta, com os tres campos, e nao
            # chegava a TELA, porque ele morava DENTRO do bloco que nao nasceu.
            #
            # A 25.2 chama o piso de o degrau que "nunca depende de ninguem", e
            # era justamente ele que desaparecia quando ninguem anuncia — a hora
            # em que a pessoa mais precisa de uma saida de compra e exatamente a
            # hora em que a pagina nao tinha nenhuma. `nao_nasceram` mora na
            # VITRINE, que e publicada; `anuncios-por-consulta` tem
            # `publicar: false` e NAO existe como option no ar, entao o piso tem
            # de viajar por aqui como a data ja viaja.
            #
            # E A `consulta` VIAJA COM ELA PELO MESMO MOTIVO, UM DEGRAU ACIMA
            # DOS OUTROS DOIS (23/11/2026). A pagina que perde a vitrine caia
            # ORFA NO MIOLO: a mae nao a listava e nenhuma irma apontava para
            # ela, porque a listagem de filhas e o bloco "Veja tambem" nascem de
            # `paginas_prontas()` — a MESMA fonte de que a pagina degradada esta
            # ausente por definicao. Medido no ar em 23/11 em
            # `/veiculos/moto-eletrica/`, a consulta de 823 mil buscas/mes:
            # ZERO link de entrada de miolo contra os 2 que a 16.4(f) exige, com
            # as outras dez recebendo de 3 a 10. E a 25.2-c nomeou esta mesma
            # fonte para o LINK DE COMPRA e ela foi consertada em 19/11; o que
            # ninguem mediu e que ela tambem decide o CLUSTER.
            #
            # A ANCORA DO LINK E A CONSULTA (16.4a e 16.4c, "nunca 'clique aqui'
            # nem 'saiba mais'"), e ela tem de sair da MESMA fonte de onde sai a
            # ancora das prontas — `consulta` — e nunca de prosa escrita no PHP:
            # duas declaracoes do mesmo fato comecam iguais e so uma sobe (20.7).
            # `nao_nasceram` mora na VITRINE, que e publicada;
            # `anuncios-por-consulta` tem `publicar: false` e NAO existe como
            # option no ar, entao a consulta tem de viajar por aqui.
            # `colhido_em_br` VIAJA JUNTO porque a pagina degradada passou a
            # DIZER A DATA DA LEITURA NA TELA (item 3 do despacho de 23/11), e a
            # data da tela sai do MESMO campo que o `dateModified` do JSON-LD,
            # em outro formato — um fato, uma fonte (20.7). Sem este campo o PHP
            # teria de formatar a data, que e a segunda declaracao do mesmo
            # fato: a filha com vitrine ja recebe `colhido_em_br` daqui, e duas
            # formatacoes da mesma data comecam iguais e so uma sobe.
            # E A CAUSA DA QUARENTENA VIAJA COM ELA, PELO MESMO MOTIVO DAS TRES
            # DE CIMA E PELA QUARTA VEZ NESTA MESMA PAGINA (02/12/2026). A
            # caixa de ausencia de `/veiculos/moto-eletrica/` afirmava, EM
            # LITERAL ESCRITO NO PHP, que *"a loja parou de devolver um dos
            # anuncios que sustentavam a faixa"* — e o dado desmente a frase:
            # medido as 19h3xZ de 02/12, a busca do degrau 1 devolveu os DOIS
            # anuncios aposentados desta consulta entre as 20 primeiras
            # (`servem 3 · entram 1`), contra UM em 30/11 (`servem 2 · entram
            # 1`). A loja nao parou de devolver nada: quem os tira e a
            # QUARENTENA desta ilha (25.11), porque eles nao vendem — um serve
            # "O produto nao existe" na ficha e o outro serve "Esgotado".
            #
            # A causa em palavras ja existia no repositorio e ja tinha dono:
            # `causas_em_quarentena()`, no coletor, cuja propria docstring diz
            # *"e daqui que sai a contagem que a tela usa para dizer a causa EM
            # PALAVRAS (25.11)"*. Ela chegava a tela da pagina COM vitrine
            # (`rdm_produto_recusas_html()`) e nunca a da pagina DEGRADADA,
            # que e precisamente a pagina que perdeu a vitrine POR
            # aposentadoria. E a 32.9 outra vez, na mesma URL de 823 mil
            # buscas/mes: o que a pagina devia dizer estava no repositorio e
            # nao chegava a tela — com o agravante de que aqui ela nao ficava
            # calada, ela dizia outra coisa.
            #
            # `nao_nasceram` mora na VITRINE, que e publicada;
            # `anuncios-por-consulta` tem `publicar: false` e NAO existe como
            # option no ar — entao a contagem tem de viajar por aqui, como a
            # data, o piso e a consulta ja viajam. A contagem e LIDA do coletor
            # por `rel_quarentena()` e nunca refeita aqui (20.7).
            quarentena = rel_quarentena(bloco)
            recusadas.append({'id': bloco['id'], 'causa': causa,
                              'consulta': bloco.get('consulta'),
                              'colhido_em': bloco.get('colhido_em'),
                              'colhido_em_br': data_br(bloco['colhido_em'])
                              if bloco.get('colhido_em') else None,
                              'aposentadas': len(_coletor().aposentados_de(bloco)),
                              'aposentadas_por_causa': quarentena or None,
                              'piso_da_busca': bloco.get('piso_da_busca') or None})
            continue
        paginas.append(v)

    return {
        'id': 'vitrine-de-produto',
        'ilha': 'rodametria',
        'bloco': '5b',
        'gerado_em': anuncios['gerado_em'],
        'gerado_por': 'ferramentas/gerar-vitrine-de-produto.py',
        'o_que_este_arquivo_e': (
            'O que a TELA das paginas da secao 30 serve: cartoes do carrossel, linhas da '
            'tabela e os numeros, todos RECONTADOS de dados/anuncios-por-consulta.json. '
            'Nenhum numero desta ilha e digitado em prosa: a camada declarada traz moldes e '
            'quem os preenche e o PHP com o numero daqui.'),
        'vendas_ordenam_e_nao_vao_para_a_tela': (
            'A ordem e o desempate entre equivalentes da secao 7, e `vendas` e o unico '
            'desempate honesto porque comissao nunca ordena. Mas a contagem de vendas NAO '
            'e publicada: a secao 7 proibe selo de mais vendido, e prova social nao e o que '
            'esta pagina vende.'),
        'piso_da_30_2': PISO_DA_30_2,
        'teto_do_carrossel': TETO_DO_CARROSSEL,
        # A FRASE QUE AS DUAS PAGINAS INSTITUCIONAIS PUBLICAM, e ela mora aqui
        # porque e aqui que a ordem acontece (item 4 do despacho de 11/11/2026).
        # O PHP a serve pelo molde `{CRITERIO_DE_ORDEM}`; prosa declarada que
        # descreva a ordem com palavras proprias e a segunda copia, e
        # `ferramentas/teste-criterio-de-ordem.py` a reprova sem rede.
        'criterio_de_ordem_na_tela': frase_do_criterio_de_ordem(),
        'de_onde_sai_o_criterio_de_ordem': (
            'Montado de `CHAVES_DE_ORDEM` em ferramentas/gerar-vitrine-de-produto.py, '
            'que e a MESMA declaracao de onde sai a chave de `ordenar()`. Frase e ordem '
            'nao podem divergir porque nao existem separadas.'),
        'paginas': paginas,
        'nao_nasceram': recusadas,
    }


def conferir():
    if not os.path.exists(VITRINE):
        print('REPROVADO: %s nao existe' % os.path.basename(VITRINE))
        return 1
    gravado = ler(VITRINE)
    calculado = gerar()

    falhas, afirmacoes = [], 0

    afirmacoes += 1
    if [p['id'] for p in gravado['paginas']] != [p['id'] for p in calculado['paginas']]:
        falhas.append('a lista de paginas gravada discorda da calculada')
    afirmacoes += 1
    if gravado.get('nao_nasceram') != calculado.get('nao_nasceram'):
        falhas.append('a lista de `nao_nasceram` gravada discorda da calculada')
    afirmacoes += 1
    if gravado.get('criterio_de_ordem_na_tela') != calculado.get('criterio_de_ordem_na_tela'):
        falhas.append('`criterio_de_ordem_na_tela` gravado %r nao refaz: %r'
                      % (gravado.get('criterio_de_ordem_na_tela'),
                         calculado.get('criterio_de_ordem_na_tela')))

    for g, c in zip(gravado['paginas'], calculado['paginas']):
        for campo in ('numeros', 'cartoes', 'linhas', 'chave_da_loja', 'degrau_da_escada',
                      'colhido_em', 'colhido_em_br', 'consulta', 'slug', 'ordem'):
            afirmacoes += 1
            if g.get(campo) != c.get(campo):
                falhas.append('%s: campo %r gravado nao refaz' % (g['id'], campo))
        afirmacoes += 1
        if len(g['cartoes']) > calculado['teto_do_carrossel']:
            falhas.append('%s: carrossel com %d cartoes, teto %d'
                          % (g['id'], len(g['cartoes']), calculado['teto_do_carrossel']))
        afirmacoes += 1
        if len(g['linhas']) < calculado['piso_da_30_2']:
            falhas.append('%s: tabela com %d linhas, piso da 30.2 e %d'
                          % (g['id'], len(g['linhas']), calculado['piso_da_30_2']))
        afirmacoes += 1
        if len(g['cartoes']) < calculado['piso_da_30_2']:
            falhas.append('%s: carrossel com %d cartoes, piso da 32.1 e %d'
                          % (g['id'], len(g['cartoes']), calculado['piso_da_30_2']))

        # ITEM 3 DO DESPACHO DE 04/11/2026 — A DIVERSIDADE DE PRECO DO CARROSSEL.
        # A afirmacao e POSITIVA e sobre o que a pagina SERVE, nao sobre a funcao
        # que a montou: enquanto a tabela tiver mais de um preco, o carrossel tem
        # de mostrar mais de um. E ela tem a segunda metade, que e a que pega o
        # defeito de verdade: todo preco que o carrossel deixou de fora tem de
        # estar REPETIDO dentro dele — preco unico esquecido la fora e o defeito
        # da bicicleta com outro nome.
        afirmacoes += 1
        precos_carrossel = [c['preco_numero'] for c in g['cartoes']]
        precos_tabela = [l['preco_numero'] for l in g['linhas']]
        if len(set(precos_tabela)) > 1 and len(set(precos_carrossel)) < 2:
            falhas.append('%s: a tabela tem %d precos distintos e o carrossel serve %d '
                          '(todos os %d cartoes no mesmo preco). A frase de faixa do primeiro '
                          'paragrafo publica uma faixa que o carrossel desmente'
                          % (g['id'], len(set(precos_tabela)), len(set(precos_carrossel)),
                             len(g['cartoes'])))
        afirmacoes += 1
        fora = set(precos_tabela) - set(precos_carrossel)
        repetidos = len(precos_carrossel) - len(set(precos_carrossel))
        if fora and repetidos and len(g['cartoes']) < calculado['teto_do_carrossel']:
            falhas.append('%s: o carrossel repete %d preco(s) com %d preco(s) de fora (%s) e '
                          'ainda tem vaga (teto %d). A vaga e de quem ainda nao apareceu'
                          % (g['id'], repetidos, len(fora),
                             ', '.join(real(x) for x in sorted(fora)),
                             calculado['teto_do_carrossel']))
        # Link de compra sem `url` nao e saida de compra, e a secao 7 proibe
        # bloco de compra com item sem saida.
        for item in g['linhas']:
            afirmacoes += 1
            if not (item.get('url') or '').startswith('https://'):
                falhas.append('%s: linha sem url de afiliado' % g['id'])
            afirmacoes += 1
            if 'preço de' not in (item.get('preco_nota') or ''):
                falhas.append('%s: preco sem a data da coleta ao lado (secao 7)' % g['id'])
            # AS DUAS SUPERFICIES DIZEM A MESMA DATA, E ELA E UMA SO.
            # A primeira afirmacao e sobre a FORMA do campo que o JSON-LD le
            # (`validFrom` exige AAAA-MM-DD; data em portugues ali seria dado
            # estruturado invalido que olho humano nenhum ve). A segunda cobra
            # que a frase da TELA seja a leitura DAQUELE campo — e e a unica
            # trava que impede as duas superficies de voltarem a divergir, que
            # e exatamente o que a 32.4-c manda nao deixar acontecer.
            afirmacoes += 1
            iso = str(item.get('preco_colhido_em') or '')
            if not _re.match(r'^\d{4}-\d{2}-\d{2}$', iso):
                falhas.append('%s: preco_colhido_em %r nao e AAAA-MM-DD — o '
                              '`validFrom` do JSON-LD sai desse campo'
                              % (g['id'], iso))
            else:
                afirmacoes += 1
                if data_br(iso) not in (item.get('preco_nota') or ''):
                    falhas.append('%s: a nota da tela %r nao diz a data do campo '
                                  '(%s) — as duas superficies divergiram'
                                  % (g['id'], item.get('preco_nota'), data_br(iso)))

    # OS CINCO MUNDOS DO CARROSSEL, e o banco de hoje produz DOIS deles (a
    # bicicleta, com dois precos em seis anuncios, e o patinete, com dezesseis
    # precos distintos). Os outros tres sao fabricados pela razao da secao 8:
    # "regua escrita para um mundo que nunca aconteceu nasce errada sem poder
    # falhar" — e o terceiro mundo, o da familia que SO tem um preco, e o unico
    # em que o carrossel pode honestamente sair todo no mesmo preco.
    def _linhas(precos):
        return [{'preco_numero': x, 'nome': 'item %d' % i} for i, x in enumerate(precos)]

    MUNDOS_DO_CARROSSEL = (
        # (precos da tabela, quantos cartoes, quantos precos distintos no carrossel)
        ([2299.99] * 5 + [6199.90], 3, 2),          # a bicicleta de 04/11/2026
        ([1030.0, 1499.0, 1297.13, 1398.9, 1399.99, 1490.0, 1581.06,
          1599.99, 1695.92, 1699.0, 1768.0, 1851.9, 2299.0, 2399.99,
          2647.02, 2699.0], 5, 5),                  # o patinete de 04/11/2026
        ([999.0] * 4, 3, 1),                        # familia de um preco so: honesto
        ([100.0, 200.0, 100.0], 3, 2),
        ([100.0, 100.0, 100.0, 200.0, 300.0, 400.0], 5, 4),
    )
    for precos, n_cartoes, n_precos in MUNDOS_DO_CARROSSEL:
        linhas_fab = _linhas(precos)
        escolhidos = escolher_carrossel(linhas_fab)
        afirmacoes += 1
        if len(escolhidos) != n_cartoes:
            falhas.append('escolher_carrossel(%d linhas, %d precos) devolveu %d cartoes, esperado %d'
                          % (len(precos), len(set(precos)), len(escolhidos), n_cartoes))
        afirmacoes += 1
        distintos = len({c['preco_numero'] for c in escolhidos})
        if distintos != n_precos:
            falhas.append('escolher_carrossel(%d linhas) devolveu %d preco(s) distinto(s), esperado %d'
                          % (len(precos), distintos, n_precos))
        afirmacoes += 1
        # A ORDEM DA SECAO 7 E PRESERVADA: a funcao escolhe QUEM entra e nunca
        # reordena, porque a pagina DECLARA o criterio de ordem no "como sabemos".
        pos = [linhas_fab.index(c) for c in escolhidos]
        if pos != sorted(pos):
            falhas.append('escolher_carrossel reordenou o carrossel: posicoes %r' % (pos,))
        afirmacoes += 1
        # E O PRECO QUE SOBROU DE FORA SO PODE EXISTIR SE O CARROSSEL ESTIVER CHEIO.
        fora_fab = set(precos) - {c['preco_numero'] for c in escolhidos}
        if fora_fab and len(escolhidos) < TETO_DO_CARROSSEL:
            falhas.append('escolher_carrossel deixou %d preco(s) de fora com vaga sobrando (%d cartoes)'
                          % (len(fora_fab), len(escolhidos)))

    # OS MUNDOS DO EIXO DE TEXTO, acrescentados em 17/12/2026 — e o primeiro e o
    # MEDIDO NO AR naquele dia, nao um que alguem imaginou. A 20.8 exige que a
    # regua nova DISCORDE da velha no mundo medido, e ela discorda: a velha (so
    # preco) escolhe dois cartoes com o MESMO titulo e a nova troca o segundo
    # pelo proximo preco ainda nao mostrado.
    _T_9CAVALO = ('Bicicleta EléTrica DobráVel Para Adultos 9Cavalo, Pedal Tripulado, '
                  'Compras Ao Ar Livre, Viagem Bicicleta Scooter EléTric')

    def _linhas_nomeadas(pares):
        return [{'preco_numero': pr, 'nome': nm} for pr, nm in pares]

    # o mundo medido: as 8 primeiras linhas de `/veiculos/bicicleta-eletrica/` em
    # 17/12/2026, com os precos e os titulos como estavam no banco daquele dia
    mundo_17_12 = _linhas_nomeadas([
        (2299.89, _T_9CAVALO),
        (2288.00, 'Oimotoo S6 Bicicleta Eletrica Adulto Dobravel'),
        (2299.89, 'Bicicleta Eletrica Dobravel Para Adultos Com Pedalada Assistida'),
        (2269.89, 'Bicicleta Eletrica Adulto Dobravel T1 400W Aro 14'),
        (2299.89, 'Bicicleta Dobravel Eletrica Adultos 400W 48V'),
        (2268.88, 'Bicicleta Eletrica Adulto Dobravel 400W 48V 10Ah'),
        (2259.89, _T_9CAVALO),
        (2399.00, 'HONEYWHALE B20 Bicicleta Eletrica Adulto'),
    ])
    _esc = escolher_carrossel(mundo_17_12)
    afirmacoes += 1
    if len(_esc) != TETO_DO_CARROSSEL:
        falhas.append('MUNDO MEDIDO 17/12: o carrossel saiu com %d cartoes e o teto e %d — o eixo '
                      'de texto NAO pode custar cartao aqui, porque havia preco novo esperando'
                      % (len(_esc), TETO_DO_CARROSSEL))
    afirmacoes += 1
    _txt_esc = [texto_do_cartao(c) for c in _esc]
    if len(set(_txt_esc)) != len(_txt_esc):
        falhas.append('MUNDO MEDIDO 17/12: o carrossel ainda serve o MESMO texto duas vezes — %r'
                      % [t[:40] for t in _txt_esc])
    afirmacoes += 1
    if len({c['preco_numero'] for c in _esc}) != 5:
        falhas.append('MUNDO MEDIDO 17/12: o carrossel devia servir 5 precos distintos e serviu %d'
                      % len({c['preco_numero'] for c in _esc}))
    afirmacoes += 1
    # E A REGUA VELHA, ESCRITA AQUI DENTRO, OBRIGADA A DISCORDAR: so o eixo de
    # preco, que e exatamente o que esta funcao fazia ate as 14h2xZ de 17/12/2026.
    _velha, _q = [], {}
    for _it in mundo_17_12:
        if len(_velha) >= TETO_DO_CARROSSEL:
            break
        if _it['preco_numero'] in _q:
            continue
        _q[_it['preco_numero']] = 1
        _velha.append(_it)
    _tv = [texto_do_cartao(c) for c in _velha]
    if len(set(_tv)) == len(_tv):
        falhas.append('MUNDO MEDIDO 17/12: a regua VELHA (so preco) devia servir texto repetido e '
                      'nao serviu — sem a discordancia este mundo nao mede conserto nenhum (20.8)')
    afirmacoes += 1
    if _T_9CAVALO not in _txt_esc:
        falhas.append('MUNDO MEDIDO 17/12: o PRIMEIRO `9Cavalo` tem de continuar no carrossel — a '
                      'regra tira a REPETICAO, nunca o anuncio')

    # CONTROLE: todos os textos distintos — a funcao se comporta como antes.
    _ctrl = _linhas_nomeadas([(100.0, 'a'), (200.0, 'b'), (300.0, 'c'), (400.0, 'd'), (500.0, 'e')])
    afirmacoes += 1
    if len(escolher_carrossel(_ctrl)) != 5:
        falhas.append('CONTROLE do eixo de texto: com 5 textos distintos o carrossel sai com 5')

    # O PISO VENCE O EIXO DE TEXTO, e o mundo e o da loja que repete o mesmo
    # anuncio e nao ha quarto texto. A pagina sai com paragrafo repetido DE
    # PROPOSITO, e o portao do ar reprova — escolha da 32.1, dita e nao escondida.
    _piso = _linhas_nomeadas([(100.0, 'z'), (200.0, 'z'), (300.0, 'z')])
    _e3 = escolher_carrossel(_piso)
    afirmacoes += 1
    if len(_e3) != PISO_DA_30_2:
        falhas.append('PISO x TEXTO: tres ofertas do mesmo texto tem de dar %d cartoes (o piso da '
                      '32.1 vence o eixo de texto) e deram %d' % (PISO_DA_30_2, len(_e3)))

    # TEXTO VAZIO NAO AGRUPA: `nome` ausente em dois itens nao os torna o mesmo
    # cartao. O `if texto and ...` das tres passadas e o que garante isto, e sem
    # este mundo ele seria uma linha sem trava.
    _vazios = [{'preco_numero': 100.0, 'nome': ''}, {'preco_numero': 200.0, 'nome': ''},
               {'preco_numero': 300.0, 'nome': ''}, {'preco_numero': 400.0, 'nome': ''},
               {'preco_numero': 500.0, 'nome': ''}]
    afirmacoes += 1
    if len(escolher_carrossel(_vazios)) != 5:
        falhas.append('TEXTO VAZIO: cinco itens sem `nome` sao cinco cartoes, nao um — texto '
                      'ausente nao e texto igual')

    # E A CHAVE E EXATA: dois titulos que diferem SO na caixa sao textos
    # diferentes, porque o portao do ar compara sem baixar caixa e as duas reguas
    # tem de responder a MESMA pergunta.
    afirmacoes += 1
    if texto_do_cartao({'nome': 'Bicicleta'}) == texto_do_cartao({'nome': 'bicicleta'}):
        falhas.append('texto_do_cartao baixou a caixa: o portao do ar compara case-sensitive, '
                      'entao esta chave tambem compara')
    afirmacoes += 1
    if texto_do_cartao({'nome': ' a   b \n'}) != 'a b':
        falhas.append('texto_do_cartao nao colapsou espaco como o portao do ar colapsa: %r'
                      % texto_do_cartao({'nome': ' a   b \n'}))

    # OS CINCO MUNDOS DA FRASE DO ROTULO, e quatro deles o banco de hoje nao
    # produz. Trava que nunca viu o mundo dela nasce errada sem poder falhar.
    for n, decl_w, dizem, pedaco in MUNDOS_DO_ROTULO:
        afirmacoes += 1
        frase = frase_do_rotulo(n, decl_w, dizem)
        if pedaco not in frase:
            falhas.append('frase_do_rotulo(%d,%d,%d) nao traz %r: %r'
                          % (n, decl_w, dizem, pedaco, frase))
        afirmacoes += 1
        if ', 0 ' in frase or frase.endswith(' 0.'):
            falhas.append('frase_do_rotulo(%d,%d,%d) imprime zero no meio da frase: %r'
                          % (n, decl_w, dizem, frase))
        # A AFIRMACAO QUE FALTAVA, E A IRMA `frase_da_carga` JA A TINHA desde
        # 03/11: UM anuncio nao pode sair com verbo no plural. Sem ela o mundo
        # `(5, 1, 0)` passava verde servindo "1 dos 5 DECLARAM um watt" — e foi
        # exatamente isso que `/veiculos/bicicleta-eletrica/` serviu ao visitante.
        afirmacoes += 1
        if decl_w == 1 and 'declaram' in frase:
            falhas.append('frase_do_rotulo(%d,%d,%d) usa verbo no plural para UM '
                          'anuncio que declara watt: %r' % (n, decl_w, dizem, frase))
        afirmacoes += 1
        if dizem == 1 and 'dizem' in frase:
            falhas.append('frase_do_rotulo(%d,%d,%d) usa verbo no plural para UM '
                          'anuncio que diz qual watt: %r' % (n, decl_w, dizem, frase))
        afirmacoes += 1
        if n == 1 and ('dos 1' in frase or 'Os 1 ' in frase or 'os 1 ' in frase):
            falhas.append('frase_do_rotulo(%d,%d,%d) escreve "1" onde o portugues '
                          'pede "o unico": %r' % (n, decl_w, dizem, frase))

    # OS MUNDOS DA FRASE DO MESMO PRECO (item 4 do despacho de 18/11/2026,
    # recortado em 09/12/2026). O banco de hoje produz os DOIS primeiros — e os
    # dois sao o paragrafo que estava no ar quando a frase publicava o maior
    # grupo no lugar do total. Os outros sao fabricados, e o VAZIO e o mais
    # importante, porque frase que nao sabe calar afirma repeticao onde nao ha.
    for n, cont, preco_txt, med_menor, pedaco, proibido in MUNDOS_DO_MESMO_PRECO:
        frase = frase_do_mesmo_preco(n, cont, preco_txt, med_menor)
        afirmacoes += 1
        if pedaco not in frase:
            falhas.append('frase_do_mesmo_preco(n=%s, %r, %r, %s) nao traz %r: %r'
                          % (n, cont, preco_txt, med_menor, pedaco, frase))
        afirmacoes += 1
        # O PEDACO PROIBIDO E A FORMA ANTIGA, NOMEADA: mundo que a cobra e mundo
        # que reprova o conserto se ele for desfeito.
        if proibido and proibido in frase:
            falhas.append('frase_do_mesmo_preco(n=%s, %r) traz a forma PROIBIDA '
                          '%r: %r' % (n, cont, proibido, frase))
        afirmacoes += 1
        # O RAMO QUE CALA TEM DE CALAR: pedaco vazio e mundo que exige frase
        # vazia, e nao mundo que aceita qualquer frase.
        if pedaco == '' and frase != '':
            falhas.append('frase_do_mesmo_preco(n=%s, %r) deveria CALAR e falou: %r'
                          % (n, cont, frase))
        afirmacoes += 1
        # NUMERO DIGITADO NAO ENTRA NA FRASE: se o preco nao vem do argumento, a
        # frase esta afirmando um preco que o banco nao mediu.
        if frase and cont['no_preco_da_mediana'] >= 2 \
                and cont['no_preco_da_mediana'] * 2 > n and preco_txt not in frase:
            falhas.append('frase_do_mesmo_preco nao imprime o preco que recebeu '
                          '(%r): %r' % (preco_txt, frase))
        # A CONTA DO LEITOR, LIDA DA PROPRIA FRASE E NAO DOS CAMPOS QUE A
        # ALIMENTAM — a licao de 09/12/2026 virada em regua: portao que conta nao
        # e portao que le. `n - repetidos + titulos = distintos` e a subtracao que
        # quem le faz de cabeca, e os quatro numeros sao colhidos do portugues.
        if cont['titulos_repetidos'] >= 1:
            afirmacoes += 1
            lido = _re.search(r'(\d+) desses (\d+) anúncios', frase)
            distintos = _re.search(r'faixa sai de (\d+) títulos diferentes', frase)
            if not lido or not distintos:
                falhas.append('frase_do_mesmo_preco(n=%s) tem repeticao a declarar '
                              'e a frase nao publica os numeros da conta: %r'
                              % (n, frase))
            else:
                rep, dito_n = int(lido.group(1)), int(lido.group(2))
                afirmacoes += 1
                if dito_n != n:
                    falhas.append('frase_do_mesmo_preco(n=%s) diz "desses %s '
                                  'anuncios": %r' % (n, dito_n, frase))
                afirmacoes += 1
                if dito_n - rep + cont['titulos_repetidos'] != int(distintos.group(1)):
                    falhas.append('a conta da frase NAO FECHA: %s - %s + %s != %s '
                                  'em %r' % (dito_n, rep, cont['titulos_repetidos'],
                                             distintos.group(1), frase))
            afirmacoes += 1
            # O TOTAL NUNCA E MENOR QUE O MAIOR GRUPO, e e esta desigualdade que
            # o defeito de 09/12 violava: a tela publicava o maior grupo na casa
            # do total, logo os dois numeros eram o mesmo.
            if cont['anuncios_em_titulo_repetido'] < cont['maior_grupo_de_titulo']:
                falhas.append('contagem incoerente: %s anuncios em titulo repetido '
                              'e maior grupo de %s'
                              % (cont['anuncios_em_titulo_repetido'],
                                 cont['maior_grupo_de_titulo']))

    # O `alt` DA FOTO DIZ A CLASSE DO VEICULO DAQUELA PAGINA (item 1 do despacho
    # de 18/11/2026). Tres afirmacoes, separadas porque o conserto de cada uma e
    # diferente (20.5): nao vazio, nao igual ao nome encostado nele, e a CLASSE
    # dentro dele. A terceira e a que pega o `alt` fixo — cadeia escrita a mao,
    # que passa pelas duas primeiras e serve a mesma frase em toda pagina da
    # ilha, perdendo justamente o unico dado que o atributo carrega.
    for g in calculado['paginas']:
        esperado_alt = alt_da_foto(g['consulta'])
        for lista in ('cartoes', 'linhas'):
            for item in g[lista]:
                img = item.get('imagem') or {}
                if not img.get('url'):
                    continue
                afirmacoes += 1
                if not (img.get('alt') or '').strip():
                    falhas.append('%s/%s: foto com `alt` VAZIO — atributo vazio declara '
                                  'imagem decorativa, e foto de produto em cartao de '
                                  'compra e conteudo' % (g['id'], lista))
                afirmacoes += 1
                if img.get('alt') == item.get('nome'):
                    falhas.append('%s/%s: o `alt` da foto e IGUAL ao nome que o cartao '
                                  'imprime ao lado — a casca o esvazia pela guarda de '
                                  '11/11/2026 e a foto volta a ser decorativa'
                                  % (g['id'], lista))
                afirmacoes += 1
                if img.get('alt') != esperado_alt:
                    falhas.append('%s/%s: o `alt` da foto %r nao e o que `alt_da_foto` '
                                  'escreve para a consulta desta pagina (%r)'
                                  % (g['id'], lista, img.get('alt'), esperado_alt))
                afirmacoes += 1
                if (g['consulta'] or '').strip().lower() not in (img.get('alt') or '').lower():
                    falhas.append('%s/%s: o `alt` da foto nao diz a classe do veiculo '
                                  'desta pagina (%r): %r'
                                  % (g['id'], lista, g['consulta'], img.get('alt')))
                afirmacoes += 1
                if not (img.get('alt_como_foi_escrito') or '').strip():
                    falhas.append('%s/%s: foto sem `alt_como_foi_escrito` — texto de '
                                  'pagina que ninguem consegue reauditar e texto que '
                                  'ninguem desfaz no dia em que estiver errado (25.10)'
                                  % (g['id'], lista))

    # A CONTAGEM DO MESMO PRECO, REFEITA POR UMA SEGUNDA REGUA ESCRITA DE OUTRO
    # JEITO (20.8). Comparar `gravado` com `calculado` nao prova esta contagem:
    # os dois saem da MESMA funcao, e o laco de campos acima ja faz isso. O que
    # prova e uma passada independente sobre o banco — contagem de loja por
    # dicionario, sem reusar `contagem_do_mesmo_preco` —, e e ela que acusaria a
    # funcao nova se ela passasse a contar grupo de UMA loja (que a irma de 16/11
    # ja tira da pagina) ou a somar grupos diferentes.
    for g in calculado['paginas']:
        bloco = next((b for b in ler(ANUNCIOS)['consultas'] if b['id'] == g['id']), None)
        if bloco is None:
            continue
        # A POPULACAO E A MESMA DA TELA, INCLUSIVE O `url_afiliado` (09/12/2026):
        # ela estava sem essa exigencia aqui e com ela no gerador, e regua que
        # mede outra populacao reprova a pagina sa no dia em que um anuncio
        # perder o link. Hoje os dois numeros batem nas tres consultas.
        ad = [a for a in bloco['anuncios']
              if _coletor().entra_na_pagina(a) and a.get('url_afiliado')
              and a.get('preco') is not None]
        mediana_num = round(statistics.median(sorted(a['preco'] for a in ad)), 2)

        # A LOJA E O `shop_id`, igual ao gerador e igual a irma de 16/11: nome de
        # vitrine e aparencia, e dois vendedores podem publicar o mesmo nome.
        lojas_vistas, grupos = set(), {}
        for a in ad:
            lojas_vistas.add(a.get('shop_id'))
            ch = (rel.chave_de_oferta_da_loja(a.get('titulo')), a.get('preco'))
            if ch[0] and ch[1] is not None:
                grupos.setdefault(ch, set()).add(a.get('shop_id'))
        quantos = {}
        for a in ad:
            ch = (rel.chave_de_oferta_da_loja(a.get('titulo')), a.get('preco'))
            if ch[0] and ch[1] is not None:
                quantos[ch] = quantos.get(ch, 0) + 1
        maior_mt, maior_lojas = 1, 1
        # E AS DUAS CONTAGENS QUE A PRIMEIRA VERSAO DESTA REGUA NAO FAZIA, e e
        # por isso que ela ficou VERDE as 80 passadas em que a tela publicava o
        # maior grupo como total: ela media exatamente o campo errado.
        em_repetido, titulos_rep = 0, 0
        for ch, n_ad in quantos.items():
            if n_ad > 1 and len(grupos[ch]) > 1:
                em_repetido += n_ad
                titulos_rep += 1
                if n_ad > maior_mt:
                    maior_mt, maior_lojas = n_ad, len(grupos[ch])

        afirmacoes += 1
        if g['numeros']['lojas'] != len(lojas_vistas):
            falhas.append('%s: `lojas` gravado %s e a segunda regua conta %s'
                          % (g['id'], g['numeros']['lojas'], len(lojas_vistas)))
        afirmacoes += 1
        no_preco = sum(1 for a in ad if a['preco'] == mediana_num)
        if g['numeros']['no_preco_da_mediana'] != no_preco:
            falhas.append('%s: `no_preco_da_mediana` gravado %s e a segunda regua '
                          'conta %s' % (g['id'], g['numeros']['no_preco_da_mediana'],
                                        no_preco))
        afirmacoes += 1
        if (g['numeros']['maior_grupo_de_titulo'],
                g['numeros']['lojas_do_maior_grupo']) != (maior_mt, maior_lojas):
            falhas.append('%s: o maior grupo de titulo igual gravado %r e a segunda '
                          'regua acha %r' % (g['id'],
                                             (g['numeros']['maior_grupo_de_titulo'],
                                              g['numeros']['lojas_do_maior_grupo']),
                                             (maior_mt, maior_lojas)))
        afirmacoes += 1
        if (g['numeros']['anuncios_em_titulo_repetido'],
                g['numeros']['titulos_repetidos']) != (em_repetido, titulos_rep):
            falhas.append('%s: o TOTAL da repeticao gravado %r e a segunda regua '
                          'acha %r' % (g['id'],
                                       (g['numeros']['anuncios_em_titulo_repetido'],
                                        g['numeros']['titulos_repetidos']),
                                       (em_repetido, titulos_rep)))
        afirmacoes += 1
        if g['numeros']['titulos_distintos'] != len(ad) - (em_repetido - titulos_rep):
            falhas.append('%s: `titulos_distintos` gravado %s e a segunda regua '
                          'acha %s' % (g['id'], g['numeros']['titulos_distintos'],
                                       len(ad) - (em_repetido - titulos_rep)))
        # O GRUPO NUNCA E DE UMA LOJA SO: dentro de uma loja a repeticao ja sai
        # da pagina desde 16/11, e conta-la aqui seria a mesma oferta duas vezes.
        afirmacoes += 1
        if g['numeros']['maior_grupo_de_titulo'] > 1 and \
                g['numeros']['lojas_do_maior_grupo'] < 2:
            falhas.append('%s: grupo de titulo igual com %s anuncios e %s loja(s): '
                          'repeticao de UMA loja nao entra nesta contagem'
                          % (g['id'], g['numeros']['maior_grupo_de_titulo'],
                             g['numeros']['lojas_do_maior_grupo']))
        # E O NUMERO QUE A TELA PUBLICA E O TOTAL, NUNCA O MAIOR GRUPO: esta
        # afirmacao e a que acusa o defeito de 09/12/2026 por URL. Quando ha mais
        # de um titulo repetido, os dois numeros DIVERGEM, e a frase tem de
        # carregar o maior dos dois.
        afirmacoes += 1
        if g['numeros']['titulos_repetidos'] >= 1 and \
                str(g['numeros']['anuncios_em_titulo_repetido']) not in \
                (g['numeros']['frase_do_mesmo_preco'] or ''):
            falhas.append('%s: a frase de tela nao publica o TOTAL da repeticao '
                          '(%s de %s): %r'
                          % (g['id'], g['numeros']['anuncios_em_titulo_repetido'],
                             g['numeros']['n'],
                             g['numeros']['frase_do_mesmo_preco']))

    # OS CINCO MUNDOS DA FRASE DA CARGA, e o banco de hoje produz DOIS deles (o
    # vazio na bicicleta e a faixa no patinete). Os outros tres sao fabricados
    # pelo mesmo motivo dos do rotulo.
    for n, decl_c, menor, maior, pedaco in MUNDOS_DA_CARGA:
        afirmacoes += 1
        frase = frase_da_carga(n, decl_c, menor, maior)
        if pedaco not in frase:
            falhas.append('frase_da_carga(%s,%s,%s,%s) nao traz %r: %r'
                          % (n, decl_c, menor, maior, pedaco, frase))
        afirmacoes += 1
        # O PORTUGUES QUE SO APARECE NO MUNDO QUE O BANCO NAO TEM: faixa de um
        # valor so nao pode sair como "de X a X", e um anuncio so nao pode sair
        # com verbo no plural.
        if menor is not None and menor == maior and ' a %d kg' % maior in frase:
            falhas.append('frase_da_carga(%s,%s,%s,%s) imprime faixa de valor unico: %r'
                          % (n, decl_c, menor, maior, frase))
        afirmacoes += 1
        if decl_c == 1 and 'declaram' in frase:
            falhas.append('frase_da_carga com UM anuncio usa verbo no plural: %r' % frase)

    # TODA LINHA TEM A CELULA DA CARGA, E ELA TEM PROCEDENCIA. A celula pode
    # dizer que o titulo se cala — o que ela nao pode e nascer vazia, porque
    # coluna vazia na tabela e a pagina deixando o leitor sem saber se ninguem
    # declarou ou se ninguem leu.
    for g in calculado['paginas']:
        for item in g['linhas']:
            afirmacoes += 1
            if not (item.get('carga') or '').strip():
                falhas.append('%s: linha sem a celula de carga' % g['id'])
            afirmacoes += 1
            if not (item.get('carga_porque') or '').strip():
                falhas.append('%s: celula de carga sem procedencia' % g['id'])

            # O `title` DA CELULA E TEXTO QUE O VISITANTE LE, E ELE PASSOU DEZ
            # DIAS SERVINDO O VOCABULARIO DA FABRICA (10/11/2026, 16h3xZ).
            # O portao velho conferia que o campo EXISTIA; nunca o que ele
            # dizia. As duas afirmacoes abaixo sao as que faltavam, e cada uma
            # cobra o que a sua metade promete.
            porque = (item.get('carga_porque') or '')
            e_cit = item.get('carga_porque_e_citacao')
            afirmacoes += 1
            if e_cit not in (True, False):
                falhas.append('%s: carga_porque sem declarar se e citacao (%r). '
                              'Quem recebe o campo nao pode adivinhar de qual das '
                              'duas metades ele e' % (g['id'], e_cit))
            afirmacoes += 1
            if e_cit is True and porque not in (item.get('nome') or ''):
                falhas.append('%s: carga_porque %r se declara pedaco do titulo e NAO '
                              'esta no titulo do anuncio — procedencia que nao se '
                              'acha no anuncio nao e procedencia (secao 24)'
                              % (g['id'], porque))
            afirmacoes += 1
            if e_cit is False:
                # A REGUA INTEIRA DA ILHA, as duas tuplas, pela funcao dela —
                # nao uma copia da lista de substring, que deixaria de fora a
                # cobranca por palavra inteira (`resolucao`, `transito`, `ate`).
                try:
                    SEM_ACENTO_NA_FRASE_DA_CARGA(
                        [('%s: carga_porque' % g['id'], porque)])
                except AssertionError as erro:
                    falhas.append('%s (e FRASE NOSSA, nao citacao: texto de '
                                  'atributo e texto de tela, secao 8)' % erro)
            afirmacoes += 1
            # A CELULA TEM DE REFAZER DA REGUA, nunca de campo herdado.
            valor = rel.carga_declarada(item['nome'])[0]
            esperado = 'o título não declara' if valor is None else 'até %d kg' % valor
            if item['carga'] != esperado:
                falhas.append('%s: celula de carga %r nao refaz da regua: %r'
                              % (g['id'], item['carga'], esperado))

    # OS MUNDOS FABRICADOS DAS DUAS FRASES NOVAS (04/11/2026). O dado de hoje
    # produz UM dos cinco mundos do pivo — zero declarando nas duas paginas — e
    # dois dos quatro do dobravel. Mundo que o banco nao tem e mundo que so a
    # bateria fabricada ve: a frase do pivo com acelerador declarado NUNCA rodou
    # contra dado de verdade, e e por isso que ela esta aqui.
    for n, decl, com, so, pedaco in MUNDOS_DO_PIVO:
        frase = frase_do_pivo(n, decl, com, so)
        afirmacoes += 1
        if pedaco not in frase:
            falhas.append('frase_do_pivo(%d,%d,%d,%d) nao traz %r: %r'
                          % (n, decl, com, so, pedaco, frase))
        afirmacoes += 1
        # IMPRIMIR ZERO NO MEIO DA FRASE e falha nomeada nas irmas desta funcao:
        # "0 dos 6 anuncios declaram acelerador" e portugues de maquina, e o
        # ramo do zero existe justamente para nao sair.
        if ' 0 ' in frase:
            falhas.append('frase_do_pivo(%d,%d,%d,%d) imprime zero no meio da frase: %r'
                          % (n, decl, com, so, frase))
        afirmacoes += 1
        if decl == 1 and 'anúncios declaram' in frase and 'os outros' not in frase:
            falhas.append('frase_do_pivo com UM declarando perde a ressalva dos outros')

    for n, quantos, pedaco in MUNDOS_DO_DOBRAVEL:
        frase = frase_do_dobravel(n, quantos)
        afirmacoes += 1
        if pedaco not in frase:
            falhas.append('frase_do_dobravel(%d,%d) nao traz %r: %r'
                          % (n, quantos, pedaco, frase))
        afirmacoes += 1
        if ' 0 ' in frase:
            falhas.append('frase_do_dobravel(%d,%d) imprime zero no meio: %r'
                          % (n, quantos, frase))

    # OS MUNDOS FABRICADOS DA FRASE DO PAR DA F2 (04/11/2026). O dado de hoje
    # produz UM dos sete — zero com os dois e UM so com a tensao, nas duas
    # paginas. O mundo "os dois declarados" nao existe em anuncio nenhum desta
    # vitrine, e e exatamente por isso que ele esta fabricado aqui.
    for n, dois, so_v, so_ah, pedaco in MUNDOS_DO_PAR_DA_F2:
        frase = frase_do_par_da_f2(n, dois, so_v, so_ah)
        afirmacoes += 1
        if pedaco not in frase:
            falhas.append('frase_do_par_da_f2(%d,%d,%d,%d) nao traz %r: %r'
                          % (n, dois, so_v, so_ah, pedaco, frase))
        afirmacoes += 1
        if ' 0 ' in frase:
            falhas.append('frase_do_par_da_f2(%d,%d,%d,%d) imprime zero no meio: %r'
                          % (n, dois, so_v, so_ah, frase))
        afirmacoes += 1
        # A FRASE NUNCA PODE AFIRMAR RANQUEAMENTO, que e o defeito que ela
        # substituiu: superlativo de frequencia sobre o mercado nao tem fonte
        # nesta ilha.
        for proibida in ('mais comum', 'mais comuns', 'vende mais', 'mais vendid'):
            if proibida in frase.lower():
                falhas.append('frase_do_par_da_f2 afirma ranqueamento (%r): %r'
                              % (proibida, frase))

    for g in calculado['paginas']:
        ad = [{'titulo': item['nome']} for item in g['linhas']]
        afirmacoes += 1
        esperado_par = rel.contagem_do_par_da_f2(ad)
        obtido_par = (g['numeros']['par_da_f2_os_dois'],
                      g['numeros']['par_da_f2_so_tensao'],
                      g['numeros']['par_da_f2_so_amperagem'])
        if obtido_par != esperado_par:
            falhas.append('%s: a contagem do par da F2 %s nao refaz da regua: %s'
                          % (g['id'], obtido_par, esperado_par))
        afirmacoes += 1
        if g['numeros']['frase_do_par_da_f2'] != frase_do_par_da_f2(len(ad), *esperado_par):
            falhas.append('%s: a frase do par da F2 no arquivo nao e a que a funcao produz'
                          % g['id'])

    # E OS DOIS NUMEROS NOVOS REFAZEM DA REGUA, nunca de campo herdado — a mesma
    # cobranca que a celula da carga ja tinha. Campo gravado que ninguem recontra
    # e numero digitado com data de validade.
    for g in calculado['paginas']:
        ad = [{'titulo': item['nome']} for item in g['linhas']]
        afirmacoes += 1
        esperado = rel.contagem_do_pivo(ad)
        obtido = (g['numeros']['declaram_pivo'], g['numeros']['com_acelerador'],
                  g['numeros']['so_pedal_assistido'])
        if obtido != esperado:
            falhas.append('%s: a contagem do pivo %s nao refaz da regua: %s'
                          % (g['id'], obtido, esperado))
        afirmacoes += 1
        if g['numeros']['dobraveis'] != rel.contagem_do_dobravel(ad):
            falhas.append('%s: a contagem do dobravel nao refaz da regua' % g['id'])
        afirmacoes += 1
        if g['numeros']['frase_do_pivo'] != frase_do_pivo(len(ad), *esperado):
            falhas.append('%s: a frase do pivo no arquivo nao e a que a funcao produz'
                          % g['id'])

    # A CAMADA DECLARADA NAO PODE TRAZER NUMERO DIGITADO. Esta e a trava que a
    # cicatriz do `REGISTRO.md` desta ilha de 29/10 (16h2xZ) deixou escrita:
    # "prosa que afirma o estado do banco e numero digitado em outro traje".
    editorial = ler(EDITORIAL)
    permitidos = tuple(n['texto'] for n in editorial.get('numeros_declarados_permitidos', []))
    # QUALQUER DIGITO, e nao "grupo de dois ou mais": a primeira versao desta
    # trava cobrava `\d{2,}` e a mutacao `Sao 2 familias com pagina hoje` na
    # prosa da mae SOBREVIVEU — justamente a contagem de um digito, que e a
    # contagem que esta ilha tem. Numero pequeno digitado e o que envelhece
    # primeiro: a prosa que diz `2 familias` mente no dia em que a terceira
    # nascer, e nada acusa.
    #
    # O que escapa e so o que esta NOMEADO em `numeros_declarados_permitidos`,
    # com o motivo ao lado — o numero da Resolucao Contran e nome proprio de
    # documento, nao numero de tela. Numero que a prosa precisa dizer e nao e
    # contagem (oito quilometros, cem quilos) se escreve por extenso.
    proibido = _re.compile(r'\d')
    # O MOLDE NAO E NUMERO DIGITADO — ELE E O OPOSTO, E A TRAVA NAO SABIA DISSO
    # (04/11/2026). Todo molde desta ilha nasceu sem digito no nome
    # (`{FRASE_DA_CARGA}`, `{DECLARAM_WATT}`), entao a trava nunca encontrou um
    # e o buraco ficou invisivel. O molde do par de entrada da F2 e o primeiro
    # nomeado pela FERRAMENTA desta ilha, e as tres ferramentas se chamam F1, F2
    # e F3: o nome carrega um digito, e a trava reprovou a frase CERTA — aquela
    # que SUBSTITUIU uma afirmacao inventada por uma contagem.
    #
    # Renomear o molde para fugir da trava seria o conserto errado: o proximo
    # `{FRASE_DA_F1}` pagaria de novo, e e a 32.5-c outra vez. A trava passa a
    # tirar os MOLDES antes de procurar digito, e a forma do molde e estreita de
    # proposito — `{` + MAIUSCULA/digito/sublinhado + `}` —, porque e a forma que
    # o PHP substitui. Minuscula dentro das chaves NAO e molde e continua
    # reprovando: molde que o PHP nao reconhece vai para a tela como esta.
    molde = MOLDE_DECLARADO
    for pag in editorial['paginas'] + [editorial['mae']]:
        for campo, valor in sorted(pag.items()):
            for texto in _textos(valor):
                limpo = molde.sub(' ', texto)
                for ok in permitidos:
                    limpo = limpo.replace(ok, '')
                afirmacoes += 1
                achado = proibido.search(limpo)
                if achado:
                    falhas.append('%s: a camada declarada traz numero digitado em %r (%r): %r'
                                  % (pag.get('id', pag.get('slug')), campo,
                                     achado.group(0), texto[:70]))

    # A CAMADA DECLARADA NAO PODE TRAZER QUANTIFICADOR POR EXTENSO, E ESTA TRAVA
    # E IRMA DA DE CIMA — ela existe porque a de cima esta CERTA e nao bastava.
    #
    # Medido em 03/11 e outra vez em 04/11/2026, duas frases diferentes, o mesmo
    # buraco. A trava de digito reprova QUALQUER digito na camada declarada, ate
    # um so. As duas frases que foram ao ar afirmando o estado do catalogo
    # passaram por ela SEM ESFORCO, porque nenhuma das duas tem um digito:
    #
    #   "a carga maxima (...) QUASE NUNCA ESTA NO TITULO"  -> 6 de 16 declaravam
    #   "QUASE TODA a faixa de baixo e dobravel, de PEDAL ASSISTIDO"  -> 0 de 6
    #                                                      declarava o pivo
    #
    # Proporcao por extenso e contagem com outro traje: ela afirma o estado do
    # banco com a mesma validade de prazo que um numero, e envelhece do mesmo
    # jeito — calada. Esta trava e a 32.5-d uma familia acima: a regua que nunca
    # viu o mundo dela aprova o mundo que existia.
    #
    # E ELA NAO JULGA PROSA, DE PROPOSITO. Regua que tentasse decidir se um
    # "quase nunca" fala do mundo ou do catalogo reprovaria voz legitima, que e o
    # caminho mais curto para alguem a ignorar (20.5). Ela DENUNCIA a ocorrencia
    # e exige que alguem a tenha olhado: o que escapa e so o que esta NOMEADO em
    # `quantificadores_declarados_permitidos`, com o campo e o motivo ao lado —
    # exatamente a forma de `numeros_declarados_permitidos`, que esta ilha ja
    # usa. Quem acrescentar prosa nova com quantificador tem de responder, por
    # escrito e no arquivo, se aquilo e voz ou contagem.
    quantificadores = (
        'quase nunca', 'quase sempre', 'quase todo', 'quase toda', 'quase todos',
        'quase todas', 'quase ninguem', 'quase nenhum', 'quase nenhuma',
        'a maioria', 'maioria', 'a minoria', 'minoria', 'raramente', 'costuma',
        'costumam', 'na maior parte', 'a maior parte', 'maior parte', 'boa parte',
        'grande parte', 'geralmente', 'normalmente', 'em geral', 'de modo geral',
        'via de regra', 'tipicamente', 'frequentemente', 'na pratica',
        'a maior parte das', 'poucos', 'poucas', 'muitos', 'muitas',
    )
    liberados = {}
    for q in editorial.get('quantificadores_declarados_permitidos', []):
        liberados.setdefault(q['termo'], []).append(q)
        afirmacoes += 1
        if not (q.get('porque') or '').strip():
            falhas.append('quantificador liberado %r sem motivo escrito' % q['termo'])
        afirmacoes += 1
        if not (q.get('campo') or '').strip():
            falhas.append('quantificador liberado %r sem o campo onde ele mora' % q['termo'])
        afirmacoes += 1
        if not (q.get('ancora_no_ar') or '').strip():
            falhas.append('quantificador liberado %r sem ancora_no_ar: o portao de ar nao '
                          'teria como saber dentro de que texto ele vale' % q['termo'])

    # OS CAMPOS DE DOCUMENTACAO DA RAIZ ficam fora: eles nao vao para a tela e
    # falam justamente desta trava. Varrer o que explica a regra e a familia do
    # portao que reprova a pagina certa.
    usados = set()
    for pag in editorial['paginas'] + [editorial['mae']]:
        quem = pag.get('id', pag.get('slug'))
        for campo, valor in sorted(pag.items()):
            for texto in _textos(valor):
                t = _sem_acento(texto)
                for q in quantificadores:
                    i = t.find(q)
                    if i < 0:
                        continue
                    # BORDA A DIREITA pela licao do `Capacete1` desta ilha:
                    # `poucos` nao pode casar dentro de `poucossimos`, e `muitas`
                    # nao pode casar `muitassimas`. A esquerda tem de ser inicio
                    # ou nao-letra, senao `maioria` casaria dentro de outra.
                    antes = t[i - 1] if i else ' '
                    depois = t[i + len(q):i + len(q) + 1] or ' '
                    if antes.isalpha() or depois.isalpha():
                        continue
                    afirmacoes += 1
                    ok = [x for x in liberados.get(q, []) if x['campo'] == campo]
                    if not ok:
                        falhas.append(
                            '%s: a camada declarada afirma uma PROPORCAO por extenso em %r '
                            '(%r) e ela nao esta em quantificadores_declarados_permitidos: '
                            '%r' % (quem, campo, q, texto[:90]))
                    else:
                        usados.add((q, campo))
                        # A ANCORA TEM DE EXISTIR NO PROPRIO TEXTO, e ela tem de
                        # CONTER o termo. Ancora solta (ou que nao cerca o termo)
                        # faz o portao de ar apagar um pedaco qualquer da pagina e
                        # aprovar o resto: liberacao de uma frase viraria anistia.
                        for x in ok:
                            anc = _sem_acento(x.get('ancora_no_ar') or '')
                            afirmacoes += 1
                            if anc and anc not in t:
                                falhas.append(
                                    '%s: a ancora %r do quantificador liberado %r nao '
                                    'existe no texto declarado de %r'
                                    % (quem, x['ancora_no_ar'], q, campo))
                            afirmacoes += 1
                            if anc and q not in anc:
                                falhas.append(
                                    'a ancora %r do quantificador liberado %r nao contem o '
                                    'proprio termo' % (x['ancora_no_ar'], q))

    # LIBERACAO QUE NAO LIBERA NADA E LIXO, e lixo nesta lista e pior que em
    # outra: ela e a lista de quem JA FOI OLHADO. Entrada morta faz a proxima
    # execucao pensar que alguem conferiu uma frase que nao existe mais.
    for termo, itens in sorted(liberados.items()):
        for q in itens:
            afirmacoes += 1
            if (termo, q['campo']) not in usados:
                falhas.append('quantificador liberado %r em %r nao existe mais na camada '
                              'declarada: liberacao morta' % (termo, q['campo']))

    # A VOZ SEM VITRINE: A LISTA DE CAMPOS E AS RECUSAS DECLARADAS (20/11/2026).
    #
    # O DEFEITO MEDIDO NO AR as 13h3xZ de hoje, na revisao 116:
    # `/veiculos/moto-eletrica/`, a consulta de maior volume desta ilha, servia
    # 3.303 caracteres de corpo, ZERO par de pergunta e ZERO `FAQPage`, enquanto
    # ESTE arquivo declarava para ela o que e e o que nao e, o como sabemos e
    # seis perguntas. A voz inteira morava dentro do bloco que nao nasce abaixo
    # do piso da 30.2 — a mesma familia do piso da busca de 19/11, um andar
    # acima.
    #
    # QUEM DECIDE O QUE A PAGINA SEM VITRINE SERVE E O PHP, com a regua do
    # molde; esta trava cobra o ARQUIVO, que e a outra metade: lista de campos
    # viva, recusa com motivo escrito, e ancora que casa com EXATAMENTE UMA
    # string do campo que ela nomeia. Recusa com ancora morta cala nada e mente
    # sobre ter sido olhada; recusa com ancora ambigua cala a frase errada. E a
    # mesma familia da `liberacao morta` logo acima, e ela e irma por desenho.
    campos_sv = editorial.get('campos_sem_vitrine')
    afirmacoes += 1
    if not isinstance(campos_sv, list) or not campos_sv:
        falhas.append('a raiz nao declara `campos_sem_vitrine`, ou declara vazio: sem ela a '
                      'pagina sem vitrine volta a servir o toco de 18/11')
        campos_sv = []
    for campo in campos_sv:
        afirmacoes += 1
        if not isinstance(campo, str) or not campo.strip():
            falhas.append('`campos_sem_vitrine` traz um campo que nao e nome: %r' % (campo,))

    for pag in editorial['paginas']:
        quem = pag.get('id')
        sv = pag.get('sem_vitrine')
        afirmacoes += 1
        if not isinstance(sv, dict) or not isinstance(sv.get('recusadas'), list):
            falhas.append('%s: sem `sem_vitrine.recusadas` — a lista pode ser vazia, mas a '
                          'chave nao: chave ausente nao se distingue de chave esquecida'
                          % quem)
            continue
        for r in sv['recusadas']:
            campo = (r.get('campo') or '').strip()
            ancora = (r.get('ancora') or '').strip()
            porque = (r.get('porque') or '').strip()
            afirmacoes += 1
            if campo not in campos_sv:
                falhas.append('%s: recusa num campo que `campos_sem_vitrine` nao lista (%r): '
                              'ela nao calaria nada e diria que alguem olhou' % (quem, campo))
                continue
            afirmacoes += 1
            if not ancora:
                falhas.append('%s: recusa em %r sem ancora' % (quem, campo))
                continue
            afirmacoes += 1
            if not porque:
                falhas.append('%s: recusa em %r sem motivo escrito — e o motivo e a unica '
                              'coisa que distingue recusa de esquecimento' % (quem, campo))
            # A ANCORA CASA COM EXATAMENTE UMA STRING DAQUELE CAMPO. A busca e a
            # MESMA que o PHP faz (`strpos` sobre o texto cru), para as duas
            # metades nao discordarem sobre o que e casar.
            casadas = 0
            for item in pag.get(campo) or []:
                if isinstance(item, dict):
                    alvo = '%s %s' % (item.get('pergunta') or '', item.get('resposta') or '')
                else:
                    alvo = str(item)
                if ancora in alvo:
                    casadas += 1
            afirmacoes += 1
            if casadas != 1:
                falhas.append('%s: a ancora %r da recusa em %r casa com %d string(s) daquele '
                              'campo, e tem de casar com UMA: zero e recusa morta, mais de '
                              'uma cala a frase errada' % (quem, ancora[:50], campo, casadas))
            # RECUSAR O QUE A REGUA DO MOLDE JA DEIXA FORA e recusa morta de
            # outra forma: ela nao cala nada e faz a proxima execucao pensar que
            # alguem pesou uma frase que nunca chegaria a tela.
            afirmacoes += 1
            if casadas == 1:
                for item in pag.get(campo) or []:
                    if isinstance(item, dict):
                        alvo = '%s %s' % (item.get('pergunta') or '',
                                          item.get('resposta') or '')
                    else:
                        alvo = str(item)
                    if ancora in alvo and molde.search(alvo):
                        falhas.append('%s: a recusa em %r cala uma string que JA tem molde e '
                                      'por isso nunca chegaria a tela sem vitrine: recusa '
                                      'morta' % (quem, campo))
                        break

        # E A METADE QUE PROTEGE A PAGINA, nao o arquivo: pagina declarada que
        # perca a vitrine e nao tenha UMA pergunta servivel vai ao ar sem
        # `FAQPage` e sem par nenhum, que e exatamente o estado que esta trava
        # nasceu para nao deixar voltar calado.
        servivel = len(voz_sem_vitrine(editorial, pag).get('perguntas') or [])
        afirmacoes += 1
        if servivel < 1:
            falhas.append('%s: nenhuma pergunta sobreviveria a perda da vitrine (molde ou '
                          'recusa em todas), e a pagina iria ao ar sem FAQPage e sem par '
                          'nenhum — o estado medido na moto em 20/11/2026' % quem)

    # A PROVA DE QUE A TRAVA DO QUANTIFICADOR MORDE — trava que nunca falhou nao
    # e trava, e a `bancada.py` desta ilha cobra as duas metades do veredito.
    #
    # OS MUNDOS SAO FABRICADOS A PARTIR DA CAMADA DECLARADA REAL, mexendo UMA
    # coisa de cada vez, e o primeiro deles e a FRASE DE VERDADE que esteve no ar
    # — nao um exemplo inventado.
    def _varre(pag, liberados_de_teste):
        achados = []
        for campo, valor in sorted(pag.items()):
            for texto in _textos(valor):
                tt = _sem_acento(texto)
                for q in quantificadores:
                    i = tt.find(q)
                    while i >= 0:
                        antes = tt[i - 1] if i else ' '
                        depois = tt[i + len(q):i + len(q) + 1] or ' '
                        if not (antes.isalpha() or depois.isalpha()):
                            if not [x for x in liberados_de_teste.get(q, [])
                                    if x['campo'] == campo]:
                                achados.append((campo, q))
                            break
                        i = tt.find(q, i + 1)
        return achados

    base = _json.loads(_json.dumps(editorial['mae']))
    afirmacoes += 1
    if _varre(base, liberados):
        falhas.append('o mundo REAL da mae nao passa na trava do quantificador: a prova de '
                      'que ela morde mede nada se o mundo sadio ja reprova')

    # (a) A FRASE REAL DE 03/11, que viveu um dia inteiro nesta pagina.
    real = _json.loads(_json.dumps(editorial['mae']))
    real['o_que_decide'][2]['porque'] = (
        'é o filtro que quase ninguém olha e que quase nunca está no título.')
    afirmacoes += 1
    if not _varre(real, liberados):
        falhas.append('a frase REAL que esteve no ar ("quase nunca esta no titulo") NAO e '
                      'achada pela trava do quantificador')

    # (b) OUTRA FORMA, porque a trava nao pode pegar so o "quase nunca" que
    #     alguem ja imaginou — a leitura pelo avesso e o defeito da 20.8.
    outra = _json.loads(_json.dumps(editorial['mae']))
    outra['resposta'].append('A maioria das famílias desta seção não declara a bateria.')
    afirmacoes += 1
    if not _varre(outra, liberados):
        falhas.append('outra forma de proporcao ("a maioria") NAO e achada pela trava')

    # (c) A LIBERACAO VALE PARA O CAMPO DELA E NAO PARA OUTRO. Sem esta, a lista
    #     de quem foi olhado viraria anistia por palavra.
    afirmacoes += 1
    if not _varre(real, {'quase nunca': [{'campo': 'outro_campo'}]}):
        falhas.append('a liberacao de um quantificador em OUTRO campo liberou este: a lista '
                      'de quem foi olhado virou anistia por palavra')

    for f in falhas:
        print('FALHA: ' + f)
    print('\n%d afirmacao(oes), %d falha(s).' % (afirmacoes, len(falhas)))
    print('APROVADO' if not falhas else 'REPROVADO')

    return 1 if falhas else 0


def main():
    p = argparse.ArgumentParser(description=__doc__)
    g = p.add_mutually_exclusive_group()
    g.add_argument('--gravar', action='store_true')
    g.add_argument('--conferir', action='store_true')
    a = p.parse_args()

    if a.conferir:
        return conferir()

    saida = gerar()
    for pg in saida['paginas']:
        n = pg['numeros']
        print('%s: %d anuncios · %s a %s (mediana %s) · declaram watt %d, dizem qual %d'
              % (pg['id'], n['n'], n['de'], n['ate'], n['mediana'],
                 n['declaram_watt'], n['dizem_qual_watt']))
        print('   carga declarada em %d de %d · faixa %s a %s kg'
              % (n['declaram_carga'], n['n'], n['carga_de'], n['carga_ate']))
        print('   %s' % n['frase_da_carga'])
        print('   carrossel %d cartao(oes) · recusadas %d %s'
              % (len(pg['cartoes']), n['recusadas'], n['recusas_por_causa']))
    for r in saida['nao_nasceram']:
        print('NAO NASCEU %s: %s' % (r['id'], r['causa']))

    if not a.gravar:
        print('\nsem --gravar: nada foi escrito.')
        return 0

    with open(VITRINE, 'w', encoding='utf-8') as f:
        json.dump(saida, f, ensure_ascii=False, indent=_recuo_do_banco())
        f.write('\n')
    print('\ngravado: %s' % os.path.basename(VITRINE))

    return 0


if __name__ == '__main__':
    sys.exit(main())
