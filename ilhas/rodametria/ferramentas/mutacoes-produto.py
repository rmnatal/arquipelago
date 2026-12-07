#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""QUEBRA DE PROPOSITO as paginas da secao 30 e cobra que um portao reprove.

    python3 ferramentas/mutacoes-produto.py

Nada e gravado: cada mutacao e aplicada numa COPIA da pasta `dados/` dentro de
um diretorio temporario, o portao roda contra a copia, e a copia e jogada fora.

POR QUE ESTA BATERIA EXISTE
---------------------------
A secao 8 do ARQUIPELAGO.md escreve o motivo em uma frase: "TESTE QUE MEDE A SI
MESMO E UM TESTE VERDE QUE NAO MEDE NADA". A bancada desta ilha fecha verde com
`coletar-por-consulta.py --conferir` e `gerar-vitrine-de-produto.py --conferir`
aprovando; o que nenhuma das duas prova e que elas sabem REPROVAR.

E TODA MUTACAO TEM TRAVA DE ALVO EXATO. Se o texto a mutar nao estiver mais
onde a mutacao o espera, ela PARA a bateria em vez de passar medindo nada —
a cicatriz das 18 de 20 da Robometria, que o contrato chama de mutacao INERTE:
"quando a regua muda de arquivo, toda mutacao que editava o arquivo antigo vira
inerte, e sem a trava cinco mutacoes passam medindo nada e o relatorio diz
`0 sobrevivente`".

OS MUNDOS QUE O BANCO DE HOJE NAO PRODUZ ESTAO AQUI FABRICADOS: foto sem
dimensao, pagina abaixo do piso de tres, carrossel acima do teto de cinco. A
secao 8 e explicita em que regua escrita para um mundo que nunca aconteceu
"nasce errada sem poder falhar".
"""
import copy
import datetime
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FERRAMENTAS = os.path.join(RAIZ, 'ferramentas')

COLETOR = 'coletar-por-consulta.py'
GERADOR = 'gerar-vitrine-de-produto.py'
RELEVANCIA = 'teste-relevancia-do-anuncio.py'

ANUNCIOS = 'anuncios-por-consulta.json'
VITRINE = 'vitrine-de-produto.json'
EDITORIAL = 'paginas-de-produto.json'
DECLARACAO = 'consultas-de-produto.json'


class Inerte(Exception):
    """O alvo da mutacao nao esta mais la. Para a bateria."""


def exigir(condicao, o_que):
    if not condicao:
        raise Inerte(o_que)


# ---------------------------------------------------------------------------
# A BANCADA DE AREIA
# ---------------------------------------------------------------------------
# As pastas que a areia carrega. `ferramentas` porque e o que roda, `dados`
# porque e o que se muta, `regras` porque e o que as ferramentas importam.
_ARQUIVOS_DA_AREIA = ('dados', 'ferramentas', 'regras')
def montar_areia():
    """Uma copia da ilha com `dados/`, `ferramentas/` e `regras/` reais.

    `regras/` ENTROU EM 10/11/2026 as 16h4xZ, e a ausencia dele nao era teorica:
    a areia so copiava `dados/` e `ferramentas/`, e no minuto em que
    `gerar-vitrine-de-produto.py` passou a importar as reguas de acento de
    `gerar-f2.py` — que importa `regras/f2.py` — a bateria inteira morreu com
    `FileNotFoundError: .../regras/f2.py`, e a BANCADA a chamou de INERTE em vez
    de aprovada. Areia que nao carrega o que a ferramenta importa nao mede a
    ferramenta: ela mede a areia.

    O `_ARQUIVOS_DA_AREIA` esta nomeado em vez de "as pastas do repositorio"
    porque `snippets/` fica FORA de proposito — a mutacao e de DADO, e copiar PHP
    para a areia nao muda nada que esta bateria leia.
    """
    areia = tempfile.mkdtemp(prefix='rdm-mut-')
    for pasta in _ARQUIVOS_DA_AREIA:
        de = os.path.join(RAIZ, pasta)
        if os.path.isdir(de):
            shutil.copytree(de, os.path.join(areia, pasta))
    return areia


def rodar(areia, ferramenta, *argumentos):
    """(codigo, saida). A ferramenta roda DE DENTRO da areia, nunca da ilha."""
    r = subprocess.run(
        [sys.executable, os.path.join(areia, 'ferramentas', ferramenta)] + list(argumentos),
        capture_output=True, text=True, timeout=300)
    return r.returncode, (r.stdout or '') + (r.stderr or '')


# O RECUO DA AREIA E O DO REPOSITORIO, E ELE SAI DA CONSTANTE (19/11/2026). Nao
# e so uniformidade: a areia e a copia sobre a qual esta bateria roda, e copia
# escrita de um jeito que o repositorio nao usa e bancada medindo outro arquivo.
# Ver `ferramentas/teste-recuo-do-banco.py`, que varre este diretorio e
# DENUNCIA literal — o numero era declarado em cinco lugares e um discordava.
def _recuo_do_banco():
    caminho = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           'coletar-por-consulta.py')
    espec = importlib.util.spec_from_file_location('coletar_por_consulta_recuo', caminho)
    mod = importlib.util.module_from_spec(espec)
    espec.loader.exec_module(mod)
    return mod.RECUO_DO_BANCO

def ler(areia, nome):
    with open(os.path.join(areia, 'dados', nome), encoding='utf-8') as f:
        return json.load(f)


def escrever(areia, nome, d):
    with open(os.path.join(areia, 'dados', nome), 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=_recuo_do_banco())


def primeiro_que_serve(banco, id_consulta='patinete-eletrico'):
    bloco = next(b for b in banco['consultas'] if b['id'] == id_consulta)
    anuncio = next(a for a in bloco['anuncios'] if a['serve'])
    return bloco, anuncio


# O ALVO DA VITRINE E DECLARADO, NUNCA `paginas[0]` (18/11/2026).
# ---------------------------------------------------------------------------
# Medido as 13h5xZ de 18/11/2026, na mesma passada que achou a mutacao de foto
# INERTE. DEZ mutacoes desta bateria mutavam `v['paginas'][0]` — a pagina que o
# GERADOR por acaso pos primeiro, que e ordem de catalogo e nao alvo escolhido.
# Hoje `paginas[0]` e a **bicicleta** (7 linhas, 3 cartoes), e DUAS docstrings
# desta mesma bateria falam dos numeros do PATINETE: a do piso diz *"as duas
# paginas de hoje tem cinco e dezesseis linhas"*. A bateria descrevia uma pagina
# e mutava outra, e nenhum veredito acusava — porque mutacao que troca de alvo
# em silencio continua REPROVANDO, so que outra coisa.
#
# E A ORDEM MUDA SOZINHA: pagina que perde a vitrine SAI da lista (a moto saiu em
# 18/11), entao `[0]` e decidido pelo catalogo da loja daquela manha. E a familia
# da 20.7 nesta ilha — o nome e o comentario declaram um mecanismo que o codigo
# nao tem — e da 20.8, que manda a afirmacao ser POSITIVA: alvo escolhido se
# NOMEIA, e a ausencia dele se DENUNCIA, em vez de cair no vizinho.
ALVO_DA_VITRINE = 'patinete-eletrico'


def pagina_da_vitrine(v, id_pagina=ALVO_DA_VITRINE):
    """A pagina DECLARADA da vitrine; INERTE denunciada se ela nao estiver la."""
    p = next((x for x in v['paginas'] if x.get('id') == id_pagina), None)
    exigir(p is not None,
           'a vitrine deveria ter a pagina declarada `%s` (tem: %s)'
           % (id_pagina, ', '.join(x.get('id') or '?' for x in v['paginas']) or 'nenhuma'))
    return p


# ---------------------------------------------------------------------------
# AS MUTACOES. Cada uma: (nome, ferramenta, argumentos, funcao que muta)
# ---------------------------------------------------------------------------
def m_veredito_trocado(areia):
    b = ler(areia, ANUNCIOS)
    _, a = primeiro_que_serve(b)
    exigir(a['serve'] is True and a['recusado_por'] is None,
           'o primeiro anuncio que serve deveria servir e ter recusado_por nulo')
    a['serve'] = False
    a['recusado_por'] = 'acessorio'
    escrever(areia, ANUNCIOS, b)


def m_numero_proprio_mexido(areia):
    b = ler(areia, ANUNCIOS)
    bloco, _ = primeiro_que_serve(b)
    n = bloco['resumo']['numero_proprio']
    exigir(isinstance(n, dict) and 'de' in n, 'o resumo deveria ter numero_proprio com `de`')
    n['de'] = round(n['de'] - 100, 2)
    escrever(areia, ANUNCIOS, b)


def m_rotulo_de_potencia_mexido(areia):
    b = ler(areia, ANUNCIOS)
    _, a = primeiro_que_serve(b)
    exigir(a['rotulo_de_potencia'] != 'nominal',
           'o primeiro anuncio que serve nao deveria declarar watt nominal')
    a['rotulo_de_potencia'] = 'nominal'
    escrever(areia, ANUNCIOS, b)


def m_link_de_afiliado_apagado(areia):
    b = ler(areia, ANUNCIOS)
    _, a = primeiro_que_serve(b)
    exigir(bool(a.get('url_afiliado')), 'o primeiro anuncio que serve deveria ter link')
    a['url_afiliado'] = None
    escrever(areia, ANUNCIOS, b)


def m_sub_id_apagado(areia):
    b = ler(areia, ANUNCIOS)
    _, a = primeiro_que_serve(b)
    exigir(bool(a.get('sub_id_2')), 'o primeiro anuncio que serve deveria ter sub_id_2')
    a['sub_id_2'] = None
    escrever(areia, ANUNCIOS, b)


def _fabricar_foto_medida(a):
    """POE a foto medida no anuncio da areia, em vez de PESCAR uma que esteja medida.

    AS DUAS MUTACOES DE FOTO CARREGAVAM `[mundo fabricado]` NO NOME E NAO
    FABRICAVAM NADA (achado em 18/11/2026 as 13h4xZ, pela bancada rodada DEPOIS
    de construir). Elas pescavam `primeiro_que_serve` e EXIGIAM que o anuncio
    daquele dia tivesse foto medida; a docstring de uma delas dizia, com todas as
    letras, *"o banco de HOJE tem as 21 fotos medidas"* — uma contagem de um dia
    que passou, dentro do codigo que dependia dela. Na recoleta de 18/11 o
    primeiro que serve do patinete voltou com `imagem: null` porque a CDN da loja
    respondeu **HTTP 503**, e a mutacao ficou **INERTE**: falso negativo, que a
    propria bateria classifica como pior que sobrevivente.

    E A CAUSA E A DA 20.7 NESTA ILHA: o nome e a docstring DECLARAVAM um
    mecanismo que o codigo nao tinha, entao a bateria parecia conferida e nao
    media. A foto da loja e dado de TERCEIRO, que muda sem avisar — mutacao que
    depende dela mede o humor da CDN, nao o portao.

    O mundo que esta funcao fabrica e o unico que a mutacao precisa: foto que
    EXISTE e esta MEDIDA. Dela as duas partem, cada uma quebrando a sua metade da
    regra do portao (largura medida, ou causa escrita na ausencia).
    """
    a['imagem'] = {
        'url': 'https://cf.shopee.com.br/file/areia-foto-fabricada',
        'largura': 1024,
        'altura': 1024,
        'alt': a.get('titulo') or 'foto fabricada na areia',
    }
    a['motivo_sem_imagem'] = None
    return a


def m_foto_sem_dimensao(areia):
    """MUNDO FABRICADO: a foto medida NASCE na areia, nunca e pescada do banco."""
    b = ler(areia, ANUNCIOS)
    _, a = primeiro_que_serve(b)
    _fabricar_foto_medida(a)
    exigir(isinstance(a.get('imagem'), dict) and a['imagem'].get('largura'),
           'a areia deveria ter fabricado imagem com largura medida')
    a['imagem']['largura'] = None
    escrever(areia, ANUNCIOS, b)


def m_foto_ausente_sem_causa(areia):
    """MUNDO FABRICADO: foto que nao foi medida e nao diz por que."""
    b = ler(areia, ANUNCIOS)
    _, a = primeiro_que_serve(b)
    _fabricar_foto_medida(a)
    exigir(isinstance(a.get('imagem'), dict) and (a.get('motivo_sem_imagem') is None),
           'a areia deveria ter fabricado foto medida e sem causa de ausencia')
    a['imagem'] = None
    a['motivo_sem_imagem'] = ''
    escrever(areia, ANUNCIOS, b)


def m_chave_do_anuncio_trocada(areia):
    b = ler(areia, ANUNCIOS)
    bloco, a = primeiro_que_serve(b)
    exigir(a['chave_que_achou'] == bloco['chave_escolhida'],
           'o anuncio deveria ter sido achado pela chave escolhida')
    a['chave_que_achou'] = 'outra palavra qualquer'
    escrever(areia, ANUNCIOS, b)


def m_chave_fora_da_escada(areia):
    b = ler(areia, ANUNCIOS)
    bloco, _ = primeiro_que_serve(b)
    exigir(bool(bloco['chave_escolhida']), 'o bloco deveria ter chave escolhida')
    bloco['chave_escolhida'] = 'patinete voador'
    for a in bloco['anuncios']:
        a['chave_que_achou'] = 'patinete voador'
    escrever(areia, ANUNCIOS, b)


def m_consulta_sem_motivo_para_nao_publicar(areia):
    d = ler(areia, DECLARACAO)
    c = next(c for c in d['consultas'] if not c.get('publicar_declarado'))
    exigir(bool((c.get('motivo_para_nao_publicar_agora') or '').strip()),
           'a consulta que nao publica deveria dizer por que')
    c['motivo_para_nao_publicar_agora'] = ''
    escrever(areia, DECLARACAO, d)


def m_consulta_promete_pagina_sem_coleta(areia):
    d = ler(areia, DECLARACAO)
    c = next(c for c in d['consultas'] if not c.get('publicar_declarado'))
    exigir(c['id'] not in [b['id'] for b in ler(areia, ANUNCIOS)['consultas']],
           'a consulta escolhida nao deveria ter sido colhida')
    c['publicar_declarado'] = True
    escrever(areia, DECLARACAO, d)


def m_vitrine_contagem_mexida(areia):
    v = ler(areia, VITRINE)
    p = pagina_da_vitrine(v)
    exigir(isinstance(p['numeros']['n'], int), 'a vitrine deveria ter `n` inteiro')
    p['numeros']['n'] += 1
    escrever(areia, VITRINE, v)


def m_vitrine_preco_mexido(areia):
    v = ler(areia, VITRINE)
    p = pagina_da_vitrine(v)
    exigir(p['linhas'][0]['preco'].startswith('R$'), 'a linha deveria ter preco em reais')
    p['linhas'][0]['preco'] = 'R$ 1,00'
    escrever(areia, VITRINE, v)


def m_vitrine_preco_sem_data(areia):
    v = ler(areia, VITRINE)
    p = pagina_da_vitrine(v)
    exigir('preço de' in p['linhas'][0]['preco_nota'],
           'a linha deveria trazer a data da coleta ao lado do preco')
    p['linhas'][0]['preco_nota'] = ''
    escrever(areia, VITRINE, v)


def m_vitrine_data_do_preco_em_portugues(areia):
    """A DATA DA TELA GRAVADA NO CAMPO QUE A MAQUINA LE (12/11/2026).

    O campo `preco_colhido_em` nasceu em 12/11/2026 ao lado de uma frase que
    diz a MESMA data em portugues, e e de la que sai o `validFrom` do JSON-LD.
    Trocar um pelo outro e o erro mais barato de cometer neste par de campos, e
    `validFrom` fora de AAAA-MM-DD e dado estruturado invalido que olho humano
    nenhum ve na pagina.
    """
    v = ler(areia, VITRINE)
    p = pagina_da_vitrine(v)
    exigir(p['linhas'][0]['preco_colhido_em'][:2] == '20',
           'a linha deveria trazer a data da coleta em AAAA-MM-DD')
    p['linhas'][0]['preco_colhido_em'] = '04/11/2026'
    escrever(areia, VITRINE, v)


def m_vitrine_nota_de_outra_data(areia):
    """AS DUAS SUPERFICIES DIVERGINDO, que e o defeito que o campo novo existe
    para tornar impossivel: a tela dizendo uma data e o JSON-LD servindo outra
    para o MESMO numero. Enquanto a data existia so em portugues, nao havia
    regua que pudesse comparar as duas."""
    v = ler(areia, VITRINE)
    p = pagina_da_vitrine(v)
    exigir('preço de' in p['linhas'][0]['preco_nota'],
           'a linha deveria trazer a data da coleta ao lado do preco')
    p['linhas'][0]['preco_nota'] = '(preço de 29/10/2026)'
    escrever(areia, VITRINE, v)


def m_vitrine_url_insegura(areia):
    v = ler(areia, VITRINE)
    p = pagina_da_vitrine(v)
    exigir(p['linhas'][0]['url'].startswith('https://'), 'a linha deveria ter url https')
    p['linhas'][0]['url'] = p['linhas'][0]['url'].replace('https://', 'http://', 1)
    escrever(areia, VITRINE, v)


def m_carrossel_acima_do_teto(areia):
    """MUNDO FABRICADO: o gerador nunca escreve mais de cinco.

    ATE 04/11/2026 esta mutacao EXIGIA que a pagina[0] estivesse exatamente no
    teto — e no dia em que o carrossel passou a ser escolhido por PRECO (item 3
    do despacho daquele dia) a pagina da bicicleta caiu para tres cartoes e a
    mutacao virou INERTE, que e pior que sobrevivente. Mutacao presa ao tamanho
    do dado de hoje mede o dado e nao o portao: agora ela EMPILHA cartoes ate
    passar do teto, seja qual for o tamanho de onde comecou.
    """
    v = ler(areia, VITRINE)
    p = pagina_da_vitrine(v)
    exigir(len(p['cartoes']) >= 1, 'o carrossel desta pagina deveria ter ao menos um cartao')
    while len(p['cartoes']) <= v['teto_do_carrossel']:
        p['cartoes'] = p['cartoes'] + [p['cartoes'][0]]
    escrever(areia, VITRINE, v)


def m_carrossel_todo_no_mesmo_preco(areia):
    """O DEFEITO DE 04/11/2026 DA BICICLETA, REFABRICADO: cinco cartoes no mesmo
    preco com a tabela guardando outro preco la fora. Era isso que ia ao ar sob
    uma frase de faixa que a mediana desmentia."""
    v = ler(areia, VITRINE)
    p = pagina_da_vitrine(v)
    exigir(len({l['preco_numero'] for l in p['linhas']}) > 1,
           'a tabela desta pagina deveria ter mais de um preco')
    p['cartoes'] = [dict(p['cartoes'][0]) for _ in p['cartoes']]
    escrever(areia, VITRINE, v)


def m_pagina_abaixo_do_piso(areia):
    """MUNDO FABRICADO: a pagina declarada tem mais linhas que o piso, e a
    mutacao corta para duas. *(Esta linha dizia "as duas paginas de hoje tem
    cinco e dezesseis linhas", numero de um dia que passou dentro do codigo que
    dependia dele; em 18/11/2026 as paginas tem 7 e 14. A secao 4 do contrato ao
    pe da letra. O codigo compara contra `piso_da_30_2` e nunca contra o numero
    da prosa, e e por isso que ele nao ficou INERTE junto.)*"""
    v = ler(areia, VITRINE)
    p = pagina_da_vitrine(v)
    exigir(len(p['linhas']) > v['piso_da_30_2'],
           'a pagina deveria ter mais linhas que o piso')
    p['linhas'] = p['linhas'][:2]
    escrever(areia, VITRINE, v)


def m_ordem_do_carrossel_trocada(areia):
    v = ler(areia, VITRINE)
    p = pagina_da_vitrine(v)
    exigir(len(p['cartoes']) >= 2, 'o carrossel deveria ter dois cartoes ou mais')
    p['cartoes'][0], p['cartoes'][1] = p['cartoes'][1], p['cartoes'][0]
    escrever(areia, VITRINE, v)


def m_editorial_com_preco_digitado(areia):
    d = ler(areia, EDITORIAL)
    p = d['paginas'][0]
    exigir(isinstance(p['resposta'], list) and p['resposta'],
           'a pagina deveria ter resposta em lista')
    p['resposta'][0] = 'Custa R$ 1.299,00 e pronto.'
    escrever(areia, EDITORIAL, d)


def m_editorial_com_contagem_digitada(areia):
    d = ler(areia, EDITORIAL)
    p = d['paginas'][0]
    exigir('{N}' in ' '.join(p['resposta']), 'a resposta deveria usar o molde {N}')
    p['resposta'][0] = p['resposta'][0].replace('{N}', '16')
    escrever(areia, EDITORIAL, d)


def m_editorial_com_numero_na_pergunta(areia):
    """A TRAVA DA PROPRIA TRAVA: a primeira versao da regua lia string e lista de
    string, e as perguntas frequentes sao lista de DICIONARIO — ela passava por
    cima de toda pergunta sem dizer que nao as leu."""
    d = ler(areia, EDITORIAL)
    p = d['paginas'][0]
    exigir(isinstance(p['perguntas'], list) and isinstance(p['perguntas'][0], dict),
           'as perguntas deveriam ser uma lista de dicionarios')
    p['perguntas'][0]['resposta'] = 'São 16 anúncios, e 15 declaram watt.'
    escrever(areia, EDITORIAL, d)


def m_editorial_com_numero_na_mae(areia):
    d = ler(areia, EDITORIAL)
    exigir('resposta' in d['mae'], 'a mae deveria ter resposta')
    d['mae']['resposta'][0] = 'São 2 famílias com página hoje.'
    escrever(areia, EDITORIAL, d)


def m_editorial_com_numero_colado_no_molde(areia):
    """A TRAVA DA TRAVA DO MOLDE (04/11/2026). A trava de digito passou a tirar
    os MOLDES antes de procurar digito, porque `{FRASE_DO_PAR_DA_F2}` carrega o
    `2` do nome da ferramenta e a trava reprovava a frase CERTA. Afrouxar uma
    regua pede provar que ela continua mordendo do lado de fora do que foi
    afrouxado: um digito FORA das chaves, colado num molde de verdade."""
    d = ler(areia, EDITORIAL)
    p = d['paginas'][1]
    campo = p['qual_escolher'][1]
    exigir('{FRASE_DO_PAR_DA_F2}' in campo['o_que_olhar'],
           'o segmento deveria usar o molde do par da F2')
    campo['o_que_olhar'] = campo['o_que_olhar'].replace(
        '{FRASE_DO_PAR_DA_F2}', '{FRASE_DO_PAR_DA_F2} e 2 deles declaram so a tensao.')
    escrever(areia, EDITORIAL, d)


def m_editorial_com_molde_em_minuscula(areia):
    """A OUTRA METADE: `{frase_do_par_da_f2}` em MINUSCULA nao e molde — o PHP
    nao o substitui e ele vai para a tela como esta, com o digito do nome. A
    forma que a trava tira e estreita de proposito, e esta mutacao prova que ela
    nao virou "tudo entre chaves passa"."""
    d = ler(areia, EDITORIAL)
    p = d['paginas'][1]
    campo = p['qual_escolher'][1]
    exigir('{FRASE_DO_PAR_DA_F2}' in campo['o_que_olhar'],
           'o segmento deveria usar o molde do par da F2')
    campo['o_que_olhar'] = campo['o_que_olhar'].replace(
        '{FRASE_DO_PAR_DA_F2}', '{frase_do_par_da_f2}')
    escrever(areia, EDITORIAL, d)


def m_regua_sem_a_leitura_da_amperagem(areia):
    """A regua do par de entrada da F2 sem a unidade `ah`: a contagem passa a
    dizer que ninguem declara amperagem em mundo nenhum, e o autoteste dela
    REPROVA — a frase que foi ao ar depende dessa leitura."""
    caminho = os.path.join(areia, 'ferramentas', RELEVANCIA)
    with open(caminho, encoding='utf-8') as f:
        t = f.read()
    alvo = "AMPERAGEM = re.compile(r'(?<![0-9a-z])(\\d{1,3}(?:[.,]\\d)?)\\s?ah(?![0-9a-z])')"
    exigir(alvo in t, 'a regua deveria declarar a leitura da amperagem')
    with open(caminho, 'w', encoding='utf-8') as f:
        f.write(t.replace(alvo, "AMPERAGEM = re.compile(r'(?!x)x')"))


def m_relevancia_sem_a_regra_da_posicao(areia):
    caminho = os.path.join(areia, 'ferramentas', RELEVANCIA)
    with open(caminho, encoding='utf-8') as f:
        t = f.read()
    alvo = "POR_POSICAO = ('acessorio',)"
    exigir(alvo in t, 'a regua deveria declarar POR_POSICAO com `acessorio`')
    with open(caminho, 'w', encoding='utf-8') as f:
        f.write(t.replace(alvo, 'POR_POSICAO = ()'))


def m_relevancia_sem_o_grupo_do_brinquedo(areia):
    caminho = os.path.join(areia, 'ferramentas', RELEVANCIA)
    with open(caminho, encoding='utf-8') as f:
        t = f.read()
    alvo = "    ('brinquedo', ("
    exigir(alvo in t, 'a regua deveria ter o grupo `brinquedo`')
    with open(caminho, 'w', encoding='utf-8') as f:
        f.write(t.replace(alvo, "    ('brinquedo_desligado', (", 1))


def m_relevancia_sem_o_prefixo_da_bicicleta(areia):
    caminho = os.path.join(areia, 'ferramentas', RELEVANCIA)
    with open(caminho, encoding='utf-8') as f:
        t = f.read()
    alvo = "PREFIXOS = ('eletric', 'adulto', 'bicicleta', 'patinete')"
    exigir(alvo in t, 'a regua deveria declarar os quatro prefixos')
    with open(caminho, 'w', encoding='utf-8') as f:
        f.write(t.replace(alvo, "PREFIXOS = ('eletric', 'adulto', 'patinete')"))


def m_relevancia_sem_o_qualificador(areia):
    caminho = os.path.join(areia, 'ferramentas', RELEVANCIA)
    with open(caminho, encoding='utf-8') as f:
        t = f.read()
    alvo = "QUALIFICADOR_ADULTO = ('adulto', 'adultos')"
    exigir(alvo in t, 'a regua deveria declarar o qualificador de adulto')
    with open(caminho, 'w', encoding='utf-8') as f:
        f.write(t.replace(alvo, "QUALIFICADOR_ADULTO = ()"))


# ---------------------------------------------------------------------------
# A OFERTA QUE A PROPRIA LOJA REPETE — 16/11/2026. As quatro mutacoes cobrem as
# quatro maneiras de o conserto se desfazer: a marca apagada do banco, a marca
# no anuncio ERRADO (a que esconde o defeito deixando o caro e tirando o
# barato), a regua que deixa de reconhecer a cabeca de campanha, e o nome do
# cartao voltando a trazer o `11.11`.
# ---------------------------------------------------------------------------
# A CABECA DE CAMPANHA QUE ESTE MUNDO USA. Ela e a forma que a 25.9 mediu na
# loja em 16/11/2026 (`11.11 Moto Eletrica Adulto Panda A4 ...`), e vive aqui
# como CONSTANTE DO MUNDO e nao como leitura do banco — ver `_garantir_repetido`.
CABECA_DE_CAMPANHA = '11.11'
HOJE = datetime.date.today().isoformat()


def _garantir_repetido(areia, banco):
    """Garante que o banco da AREIA tem um par de ofertas repetidas pela loja.

    POR QUE ESTA FUNCAO EXISTE, e o custo esta medido em 18/11/2026. As quatro
    mutacoes desta secao PESCAVAM o caso do banco de producao: `_repetido()`
    varria `anuncios-por-consulta.json` procurando um `repetido_por`. Funcionou
    enquanto a loja devolveu o par — e em 18/11 a recoleta da `moto eletrica`
    devolveu outro conjunto, sem o `11.11 Moto Eletrica Adulto Panda A4` e sem o
    seu irmao. Resultado na bancada DEPOIS de construir:

      * as duas mutacoes de BANCO ficaram INERTES (`o banco deveria ter um
        anuncio marcado como repeticao da loja`), e inerte a bancada acusa;
      * as duas mutacoes de CODIGO SOBREVIVERAM — `nome do cartao de volta com o
        11.11` e `alt da foto de volta com o 11.11` —, porque sem nenhum titulo
        com cabeca de campanha no banco a mutacao nao tem o que quebrar e o
        gerador aprova. **Sobrevivente e lido como "a trava nao morde", e aqui o
        que faltava era o CASO.** Falso negativo, nao defeito.

    E a regra que a secao 8 do `ARQUIPELAGO.md` ganhou em 17/11/2026, um dia
    antes, na mesma fabrica e por um defeito irmao: *portao que tira a condicao
    do ramo da mesma fonte que devia cobrar VIRA DE LADO quando a fonte esvazia.*
    A fonte aqui e a vitrine da loja, que muda todo dia e nao e nossa.

    O CONSERTO E DA CLASSE: a mutacao FABRICA o mundo de que precisa, na areia,
    em vez de depender do que a loja devolveu hoje. O par nasce num bloco que
    NASCE na vitrine (senao o gerador nao o processa), com a mesma loja, o mesmo
    nome e a cabeca de campanha — as tres condicoes que a 25.9 exige para marcar
    repeticao. Se o banco de verdade ja tiver um par, ele e usado como estava: o
    mundo real tem precedencia sobre o fabricado.
    """
    # O PAR REAL SO SERVE SE ELE EXERCITAR AS DUAS COISAS, E ISSO FOI MEDIDO EM
    # 07/12/2026, NA TERCEIRA VEZ DESTA MESMA FAMILIA.
    # A versao anterior aceitava QUALQUER par real e so fabricava quando nao
    # havia nenhum — e o docstring acima diz, com todas as letras, que "o mundo
    # real tem precedencia sobre o fabricado". Essa precedencia e que estava
    # errada: na passada que abriu a janela da escada para tres paginas, o banco
    # passou a ter par repetido DE VERDADE, e o titulo que FICA nesse par nao
    # tem cabeca de campanha nenhuma. Resultado na bancada: `nome do cartao de
    # volta com o 11.11` SOBREVIVEU — a mutacao nao tinha o que quebrar, e
    # sobrevivente se le como "a trava nao morde".
    # A primeira vez a fonte ESVAZIOU (18/11); desta vez ela ENCHEU com a forma
    # errada, e o efeito foi identico. Logo o par real so e aceito quando o
    # anuncio que vai a TELA carrega a cabeca de campanha; sem isso, fabrica-se
    # o mundo, que e o que garante o caso.
    for bloco in banco['consultas']:
        for a in bloco['anuncios']:
            if not a.get('repetido_por'):
                continue
            irmao = next((x for x in bloco['anuncios']
                          if x.get('item_id') == a['repetido_por'].get('mesmo_que')), None)
            if irmao and CABECA_DE_CAMPANHA in (irmao.get('titulo') or ''):
                return bloco, a

    # Nenhum par real hoje: fabrica um. O bloco tem de ser um que abra o portao
    # da 30.2, senao o gerador o pula e as mutacoes de codigo voltam a nao medir.
    bloco = None
    for b in banco['consultas']:
        if b.get('resumo', {}).get('abre_o_portao_da_30_2'):
            bloco = b
            break
    exigir(bloco is not None,
           'nenhuma consulta do banco abre o portao da 30.2: sem pagina que nasca '
           'o gerador nao processa anuncio nenhum e estas mutacoes nao medem nada')

    base = next((a for a in bloco['anuncios']
                 if a.get('serve') and a.get('preco') is not None
                 and a.get('url_afiliado')), None)
    exigir(base is not None,
           'a consulta %r nao tem anuncio que sirva com preco e link: nao da para '
           'fabricar o par repetido' % bloco['id'])

    # QUEM CARREGA A CABECA DE CAMPANHA E O QUE FICA, E ISSO NAO E DETALHE: a
    # marca da 25.9 cai no mais CARO, e quem nao entra na pagina nao chega ao
    # cartao. Com o `11.11` no caro, o titulo com a cabeca nunca seria
    # renderizado e as duas mutacoes de codigo (nome do cartao e alt da foto)
    # sobreviveriam de novo — por falta de caso, pela SEGUNDA vez e pela mesma
    # razao. Foi o que a primeira versao desta funcao fez, e a bateria a pegou.
    # No par REAL de 16/11/2026 era assim: `11.11 ... Panda A4` custava
    # R$ 1.096,38 (ficou) e o irmao sem cabeca R$ 1.522,76 (levou a marca).
    gemeo = copy.deepcopy(base)
    gemeo['item_id'] = int(base['item_id']) + 1
    gemeo['titulo'] = '%s %s' % (CABECA_DE_CAMPANHA, base['titulo'])
    gemeo['preco'] = round(float(base['preco']) - 426.38, 2)
    exigir(gemeo['preco'] > 0,
           'o anuncio base (%s, R$ %s) e barato demais para fabricar um gemeo '
           'mais barato que ele' % (base['item_id'], base['preco']))
    gemeo.pop('repetido_por', None)
    base['repetido_por'] = {
        'causa': 'mesma_oferta_repetida_pela_loja',
        'mesmo_que': gemeo['item_id'],
        'mais_caro_em_brl': round(float(base['preco']) - gemeo['preco'], 2),
        'como_foi_medido': (
            'MUNDO FABRICADO por mutacoes-produto.py em %s: a loja %s anuncia os '
            'itens %s e %s com o MESMO nome depois de tirada a cabeca de campanha '
            '%r. Ficou o mais barato (%s), que e o que carrega a cabeca - como no '
            'par real de 16/11/2026. Nasceu porque o banco de producao daquele '
            'dia nao tinha nenhum par repetido e as quatro mutacoes desta secao '
            'dependiam de haver um.'
            % (HOJE, base.get('loja'), gemeo['item_id'], base['item_id'],
               CABECA_DE_CAMPANHA, gemeo['item_id'])),
    }
    bloco['anuncios'].append(gemeo)
    escrever(areia, ANUNCIOS, banco)

    return bloco, base


def _repetido(areia, banco):
    return _garantir_repetido(areia, banco)


def m_marca_da_repeticao_apagada(areia):
    b = ler(areia, ANUNCIOS)
    bloco, a = _repetido(areia, b)
    a.pop('repetido_por')
    # O RESUMO FICA COMO ESTAVA, de proposito: a mutacao e a do banco editado a
    # mao, que e a unica maneira real de esta marca desaparecer. Se o portao so
    # olhasse o resumo, este mundo passaria verde.
    escrever(areia, ANUNCIOS, b)


def m_marca_da_repeticao_no_anuncio_errado(areia):
    b = ler(areia, ANUNCIOS)
    bloco, a = _repetido(areia, b)
    irmao = next(x for x in bloco['anuncios']
                 if x.get('item_id') == a['repetido_por']['mesmo_que'])
    irmao['repetido_por'] = a.pop('repetido_por')
    escrever(areia, ANUNCIOS, b)


def m_regua_sem_a_cabeca_de_campanha(areia):
    caminho = os.path.join(areia, 'ferramentas', RELEVANCIA)
    with open(caminho, encoding='utf-8') as f:
        t = f.read()
    alvo = "FORMA_DO_MARCADOR = re.compile(r'^\\d{1,2}(?:[./-]\\d{1,2})+$')"
    exigir(alvo in t, 'a regua deveria declarar a forma do marcador de campanha')
    with open(caminho, 'w', encoding='utf-8') as f:
        f.write(t.replace(alvo, "FORMA_DO_MARCADOR = re.compile(r'^(?!)$')", 1))


ALVO_DO_ALT = "    nova['alt'] = alt_da_foto(consulta)"


def _mutar_o_alt(areia, substituto, por_que):
    """O ALVO E DECLARADO NUMA CONSTANTE E A AUSENCIA DELE E DENUNCIADA PELO NOME
    (20.8): no dia em que a linha do `alt` mudar, estas mutacoes param com
    `exigir` em vez de mutar outra coisa em silencio — foi assim que as duas que
    moravam aqui ficaram INERTES em 18/11/2026, quando o `alt` deixou de derivar
    do nome da tela.
    """
    caminho = os.path.join(areia, 'ferramentas', GERADOR)
    with open(caminho, encoding='utf-8') as f:
        t = f.read()
    exigir(ALVO_DO_ALT in t, por_que)
    with open(caminho, 'w', encoding='utf-8') as f:
        f.write(t.replace(ALVO_DO_ALT, substituto, 1))


def m_alt_da_foto_de_volta_ao_nome(areia):
    """O MUNDO ATE 18/11/2026: o `alt` volta a ser o nome que o cartao imprime
    tres linhas abaixo — e a casca, pela guarda de 11/11, esvazia o atributo.
    Duas decisoes certas compondo `alt=""` em toda foto da ilha."""
    _mutar_o_alt(areia, "    nova['alt'] = nome_na_tela or ''",
                 'o gerador deveria escrever o alt com `alt_da_foto`')


def m_alt_da_foto_vazio(areia):
    """`alt=""` declara imagem DECORATIVA, e leitor de tela pula a unica coisa da
    pagina que mostra o veiculo."""
    _mutar_o_alt(areia, "    nova['alt'] = ''",
                 'o gerador deveria escrever o alt com `alt_da_foto`')


def m_alt_da_foto_fixo_sem_a_classe(areia):
    """A MUTACAO QUE PASSA PELAS DUAS PRIMEIRAS TRAVAS, e e por isso que ela
    existe: cadeia escrita a mao, nao vazia e diferente do nome, servindo a MESMA
    frase em toda pagina da ilha — o atributo perde o unico dado que carrega, que
    e a classe do veiculo daquela pagina. A trava do gerador nao a ve; quem a ve
    e a afirmacao da CLASSE no portao."""
    _mutar_o_alt(areia, "    nova['alt'] = 'Foto do anúncio na loja'",
                 'o gerador deveria escrever o alt com `alt_da_foto`')


def m_nome_do_cartao_com_o_marcador(areia):
    # MESMA RAZAO DA MUTACAO DO `alt`: o mundo primeiro, o codigo depois.
    _garantir_repetido(areia, ler(areia, ANUNCIOS))
    caminho = os.path.join(areia, 'ferramentas', GERADOR)
    with open(caminho, encoding='utf-8') as f:
        t = f.read()
    # O ALVO E A LINHA DO `nome` NO DICIONARIO, e nao a chamada que o calcula:
    # mutar a chamada derrubaria o `alt` junto (ele deriva do mesmo campo desde
    # 16/11/2026) e as duas mutacoes mediriam a mesma coisa. Esta mutacao nasceu
    # declarando-se INERTE no minuto em que a linha mudou de forma, que e o
    # portao fazendo o que ele promete.
    alvo = "'nome': nome_na_tela,"
    exigir(alvo in t, 'o gerador deveria publicar o nome sem a cabeca de campanha')
    with open(caminho, 'w', encoding='utf-8') as f:
        f.write(t.replace(alvo, "'nome': a['titulo'],", 1))


MUTACOES = (
    ('veredito de um anuncio trocado', COLETOR, ('--conferir',), m_veredito_trocado),
    ('numero proprio mexido no resumo', COLETOR, ('--conferir',), m_numero_proprio_mexido),
    ('rotulo de potencia mexido', COLETOR, ('--conferir',), m_rotulo_de_potencia_mexido),
    ('link de afiliado apagado', COLETOR, ('--conferir',), m_link_de_afiliado_apagado),
    ('sub-id 2 apagado do link', COLETOR, ('--conferir',), m_sub_id_apagado),
    ('foto sem dimensao medida [mundo fabricado]', COLETOR, ('--conferir',), m_foto_sem_dimensao),
    ('foto ausente sem causa escrita [mundo fabricado]', COLETOR, ('--conferir',),
     m_foto_ausente_sem_causa),
    ('chave do anuncio diferente da escolhida', COLETOR, ('--conferir',),
     m_chave_do_anuncio_trocada),
    ('chave escolhida fora da escada declarada', COLETOR, ('--conferir',), m_chave_fora_da_escada),
    ('consulta que nao publica e nao diz por que', COLETOR, ('--conferir',),
     m_consulta_sem_motivo_para_nao_publicar),
    ('consulta que promete pagina sem coleta', COLETOR, ('--conferir',),
     m_consulta_promete_pagina_sem_coleta),
    ('contagem da vitrine mexida', GERADOR, ('--conferir',), m_vitrine_contagem_mexida),
    ('preco da tabela mexido', GERADOR, ('--conferir',), m_vitrine_preco_mexido),
    ('preco sem a data da coleta', GERADOR, ('--conferir',), m_vitrine_preco_sem_data),
    ('data do preco em portugues no campo ISO', GERADOR, ('--conferir',),
     m_vitrine_data_do_preco_em_portugues),
    ('a nota da tela diz outra data que o JSON-LD', GERADOR, ('--conferir',),
     m_vitrine_nota_de_outra_data),
    ('link da tabela sem https', GERADOR, ('--conferir',), m_vitrine_url_insegura),
    ('carrossel acima do teto de cinco [mundo fabricado]', GERADOR, ('--conferir',),
     m_carrossel_acima_do_teto),
    ('carrossel todo no mesmo preco [o defeito de 04/11 da bicicleta]', GERADOR, ('--conferir',),
     m_carrossel_todo_no_mesmo_preco),
    ('pagina abaixo do piso de tres [mundo fabricado]', GERADOR, ('--conferir',),
     m_pagina_abaixo_do_piso),
    ('ordem do carrossel trocada', GERADOR, ('--conferir',), m_ordem_do_carrossel_trocada),
    ('preco digitado na prosa declarada', GERADOR, ('--conferir',),
     m_editorial_com_preco_digitado),
    ('contagem digitada no lugar do molde', GERADOR, ('--conferir',),
     m_editorial_com_contagem_digitada),
    ('numero digitado dentro da pergunta frequente', GERADOR, ('--conferir',),
     m_editorial_com_numero_na_pergunta),
    ('numero digitado na prosa da mae', GERADOR, ('--conferir',), m_editorial_com_numero_na_mae),
    ('numero digitado COLADO num molde de verdade', GERADOR, ('--conferir',),
     m_editorial_com_numero_colado_no_molde),
    ('molde em minuscula, que o PHP nao substitui', GERADOR, ('--conferir',),
     m_editorial_com_molde_em_minuscula),
    ('regua sem a leitura da amperagem', RELEVANCIA, (),
     m_regua_sem_a_leitura_da_amperagem),
    ('regua sem a regra da posicao', RELEVANCIA, (),
     m_relevancia_sem_a_regra_da_posicao),
    ('regua sem o grupo do brinquedo', RELEVANCIA, (),
     m_relevancia_sem_o_grupo_do_brinquedo),
    ('regua sem o prefixo da bicicleta', RELEVANCIA, (),
     m_relevancia_sem_o_prefixo_da_bicicleta),
    ('regua sem o qualificador de adulto', RELEVANCIA, (),
     m_relevancia_sem_o_qualificador),
    ('marca da repeticao apagada do banco', COLETOR, ('--conferir',),
     m_marca_da_repeticao_apagada),
    ('marca da repeticao no anuncio ERRADO (fica o caro)', COLETOR, ('--conferir',),
     m_marca_da_repeticao_no_anuncio_errado),
    ('regua sem a cabeca de campanha do titulo', RELEVANCIA, (),
     m_regua_sem_a_cabeca_de_campanha),
    ('nome do cartao de volta com o `11.11`', GERADOR, ('--conferir',),
     m_nome_do_cartao_com_o_marcador),
    ('alt da foto de volta a ser o nome encostado nele', GERADOR, ('--conferir',),
     m_alt_da_foto_de_volta_ao_nome),
    ('alt da foto VAZIO, que declara imagem decorativa', GERADOR, ('--conferir',),
     m_alt_da_foto_vazio),
    ('alt da foto FIXO, sem a classe do veiculo da pagina', GERADOR, ('--conferir',),
     m_alt_da_foto_fixo_sem_a_classe),
)


def main():
    # PRIMEIRO O MUNDO LIMPO: os portoes tem de APROVAR antes de alguem cobrar
    # que eles reprovem. Portao que reprova tudo nao mede nada.
    areia = montar_areia()
    try:
        for ferramenta, args in ((COLETOR, ('--conferir',)), (GERADOR, ('--conferir',)),
                                 (RELEVANCIA, ())):
            cod, saida = rodar(areia, ferramenta, *args)
            if cod != 0:
                print('PARADO: %s reprova o mundo LIMPO — nao ha o que mutar.\n%s'
                      % (ferramenta, saida[-800:]))
                return 1
        print('mundo limpo: os tres portoes aprovam.\n')
    finally:
        shutil.rmtree(areia, ignore_errors=True)

    sobreviventes, inertes = [], []
    for nome, ferramenta, args, mutar in MUTACOES:
        areia = montar_areia()
        try:
            try:
                mutar(areia)
            except Inerte as erro:
                inertes.append((nome, str(erro)))
                print('INERTE  %-52s %s' % (nome, erro))
                continue
            cod, saida = rodar(areia, ferramenta, *args)
            if cod == 0:
                sobreviventes.append(nome)
                print('SOBREVIVEU  %-48s (%s aprovou)' % (nome, ferramenta))
            else:
                print('reprovada   %-48s (%s)' % (nome, ferramenta))
        finally:
            shutil.rmtree(areia, ignore_errors=True)

    print('\n%d mutacao(oes): %d reprovada(s), %d sobrevivente(s), %d inerte(s).'
          % (len(MUTACOES), len(MUTACOES) - len(sobreviventes) - len(inertes),
             len(sobreviventes), len(inertes)))
    if inertes:
        print('INERTE e pior que sobrevivente: a mutacao nao mediu nada e o alvo dela mudou.')
    print('APROVADO' if not sobreviventes and not inertes else 'REPROVADO')

    return 1 if (sobreviventes or inertes) else 0


if __name__ == '__main__':
    sys.exit(main())
