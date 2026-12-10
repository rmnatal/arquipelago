#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Open API de Afiliados da Shopee — Projeto Arquipélago.

Uso:
    python3 ferramentas/shopee-api.py busca "<palavra-chave>" [--quantos 10] [--sub-id <ilha>]
    python3 ferramentas/shopee-api.py item <itemId> [--shop-id <shopId>] [--sub-id <ilha>]
    python3 ferramentas/shopee-api.py link <url> --sub-id <ilha>

Saída: JSON normalizado em stdout, uma lista de ofertas, cada uma com
`item_id`, `shop_id`, `titulo`, `imagem_url`, `url_produto`, `url_afiliado`,
`preco_min`, `preco_max`, `loja`, `nota`, `vendas` e `tipo_de_loja`.

`vendas` (`sales`) e `tipo_de_loja` (`shopType`) entraram em 29/10/2026, pelo
bloco 3d da rodametria, e os dois foram **medidos como legiveis por esta conta**
antes de entrar — 44 ofertas em cinco consultas — porque o aviso logo abaixo diz,
com razao, que campo a mais e uma chance a mais de a consulta inteira ser
recusada. `vendas` e o unico desempate honesto entre duas ofertas aprovadas (a
comissao nunca ordena, pela secao 7). E `tipo_de_loja` entrou com o achado que
desmente o nome dele: **ele NAO diz `loja oficial do fabricante`** — na mesma
medicao, `[1]` saiu em `RM BIKES`, `RTM BIKES LTDA` e `Auto Home Shop`, e a
`HONEYWHALE-Scooter`, que carrega a marca no nome, saiu `[]`. E o programa de
vendedor da Shopee, e serve como procedencia, nunca para decidir o degrau 1 da
25.1.

CREDENCIAL — A REGRA QUE NÃO SE NEGOCIA (seção 25.6 do ARQUIPELAGO.md)
---------------------------------------------------------------------
`SHOPEE_APP_ID` e `SHOPEE_SECRET` são lidos **do ambiente do processo**, e de
lugar nenhum mais. Eles moram num documento privado do Google Drive do Raphael
chamado `arquipelago-credenciais`; quem chama esta ferramenta lê o documento
pelo conector e passa os dois adiante em memória.

Esta ferramenta **nunca** grava credencial em disco, **nunca** a imprime — nem
em mensagem de erro, nem em modo de depuração — e **nunca** a manda para o
repositório, que é público: o que entra lá fica no histórico do git para
sempre. A mensagem de falta de credencial diz o NOME do campo e nada do valor.

A ASSINATURA, medida em 16/09/2026
----------------------------------
GraphQL puro em `https://open-api.affiliate.shopee.com.br/graphql`. POST com o
corpo `{"query": "..."}` e o cabeçalho:

    Authorization: SHA256 Credential=<AppId>, Timestamp=<unix em segundos>,
                   Signature=<sha256(AppId + Timestamp + Payload + Secret)>

onde `Payload` é **o corpo JSON exato que vai no POST**, byte a byte. Se o
corpo for serializado duas vezes — uma para assinar e outra para enviar — a
assinatura vale para um texto que não foi o enviado e a Shopee devolve
`Invalid Signature`. Por isso o corpo é serializado UMA vez, numa variável, e
essa mesma variável é assinada e enviada.

Credencial errada devolve `error [10020]: Invalid Credential`, com HTTP 200 —
o que é, ele mesmo, a prova de que a chamada chegou ao servidor da Shopee.
Erro de GraphQL não é erro de HTTP, então quem lê só o código de status
conclui sucesso sobre uma resposta vazia.

O EGRESSO — e isto não é passo de rotina
----------------------------------------
`open-api.affiliate.shopee.com.br` precisa estar na lista de domínios
permitidos da conta. Antes de 16/09/2026 o proxy devolvia
`CONNECT tunnel failed, response 403`. Nenhuma rotina mexe nessa lista: é passo
do Raphael (seção 25.6). Quando o egresso estiver fechado, esta ferramenta
falha alto dizendo isso, para ninguém confundir rede fechada com API morta.

O SUB-ID, e por que ele é obrigatório aqui
------------------------------------------
`offerLink` volta **sem** sub-id, e link sem sub-id não sabe dizer de onde
veio: a ilha perde a atribuição do que ela mesma rendeu. Então
`--sub-id <ilha>` faz esta ferramenta pedir o link por `generateShortLink`, que
aceita sub-id, e devolver ESSE link em `url_afiliado`. Sem `--sub-id` ela
devolve `url_afiliado: null` e escreve o motivo — nunca o `offerLink` pelado,
porque link bonito sem atribuição é pior que link feio com atribuição.
"""

import argparse
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request

ENDERECO = 'https://open-api.affiliate.shopee.com.br/graphql'
TEMPO_LIMITE = 45

# A consulta pede só o que o banco das ilhas grava. Campo a mais é byte a mais
# no ar e uma chance a mais de a consulta inteira ser recusada por um campo que
# a conta não tem permissão de ler.
CONSULTA_BUSCA = '''
query($palavra: String, $pagina: Int, $quantos: Int) {
  productOfferV2(keyword: $palavra, page: $pagina, limit: $quantos) {
    nodes {
      itemId
      shopId
      productName
      imageUrl
      productLink
      offerLink
      priceMin
      priceMax
      shopName
      ratingStar
      sales
      shopType
    }
    pageInfo { page limit hasNextPage }
  }
}
'''

# A CONSULTA DE UM ITEM LEVA OS IDS *DENTRO* DO TEXTO, E NAO COMO VARIAVEL —
# MEDIDO EM 10/12/2026 e nao suposto. Com `query($itemId: Int64, $shopId: Int64)`
# a Shopee devolve `erro da API: wrong type` para QUALQUER par de ids, inclusive
# os tres que respondem 200 com os mesmos ids escritos no corpo da consulta. O
# tipo `Int64` do esquema deles nao e aceito na DECLARACAO de variavel, so na
# posicao do argumento; a mensagem nao diz qual variavel, nem que o problema e a
# declaracao. `buscar()` nunca sofreu disso porque as variaveis dela sao `String`
# e `Int`, que o esquema aceita declarar.
#
# POR QUE ISSO FICOU DOIS MESES SEM APARECER: nenhuma ferramenta desta fabrica
# chamava `por_item()`. Ela nasceu com o modulo, em 29/10/2026, e a primeira
# chamada de verdade foi a da ferramenta que devolve anuncio da quarentena
# (`aplicar-volta-da-quarentena.py`, 10/12/2026) — a familia que esta fabrica
# mais paga, escrita com todas as letras no `bancada.py` desta ilha: *"a licao
# mais cara da Robometria nao foi uma regua errada: foi uma regua certa que
# nunca rodou"*.
#
# INTERPOLAR TEXTO NUMA CONSULTA GRAPHQL E INJECAO quando o valor vem de fora, e
# aqui ele nao vem: `por_item()` passa os dois pelo `int()` ANTES de montar, e
# `int()` ou devolve um inteiro ou levanta. Nao ha cadeia a escapar.
CONSULTA_ITEM = '''
query {
  productOfferV2(itemId: %d, shopId: %d) {
    nodes {
      itemId
      shopId
      productName
      imageUrl
      productLink
      offerLink
      priceMin
      priceMax
      shopName
      ratingStar
      sales
      shopType
    }
    pageInfo { page limit hasNextPage }
  }
}
'''

CONSULTA_LINK = '''
mutation($entrada: ShortLinkInput!) {
  generateShortLink(input: $entrada) { shortLink }
}
'''


class ErroDaShopee(Exception):
    """Falha que veio da Shopee ou da rede. Nunca carrega valor de credencial."""


def _credenciais():
    """Os dois campos, do AMBIENTE e de lugar nenhum mais.

    A mensagem de erro nomeia o campo que falta e não repete o valor de nada —
    inclusive porque o valor que falta é, por definição, o que não existe, e o
    que existe é o que não pode aparecer.
    """
    app_id = (os.environ.get('SHOPEE_APP_ID') or '').strip()
    segredo = (os.environ.get('SHOPEE_SECRET') or '').strip()

    faltando = [nome for nome, valor in (('SHOPEE_APP_ID', app_id),
                                         ('SHOPEE_SECRET', segredo)) if not valor]
    if faltando:
        raise ErroDaShopee(
            'credencial ausente no ambiente: %s. Ela mora no documento privado '
            '`arquipelago-credenciais` do Google Drive do Raphael (seção 25.6 do '
            'ARQUIPELAGO.md) e entra neste processo APENAS como variável de '
            'ambiente, em memória.' % ', '.join(faltando))

    # COLE_AQUI é o marcador do documento: campo não preenchido. Tratá-lo como
    # credencial faria a chamada voltar `Invalid Credential` e alguém concluiria
    # que a API caiu. O despacho manda parar antes da coleta e dizer isso.
    for nome, valor in (('SHOPEE_APP_ID', app_id), ('SHOPEE_SECRET', segredo)):
        if valor.startswith('COLE_AQUI'):
            raise ErroDaShopee(
                '%s ainda está com o marcador de não preenchido no documento de '
                'credenciais. Não é falha da API: a credencial não foi cadastrada.'
                % nome)

    return app_id, segredo


# O ERRO QUE É DA SHOPEE E NÃO DA CHAMADA — e ele foi MEDIDO em 23/11/2026, não
# suposto: `error [10000]: System Error`, com HTTP 200, em **2 de 10** chamadas
# idênticas e seguidas (`busca "moto eletrica adulto"`, a mesma credencial e o
# mesmo corpo). As outras 8 voltaram com a lista de ofertas. Não é credencial,
# não é assinatura, não é egresso: é o servidor da Shopee recusando uma chamada
# que ele aceita no segundo seguinte.
#
# POR QUE ISSO IMPORTA MAIS DO QUE UM EM CINCO: a coleta de uma ilha faz DEZENAS
# de chamadas numa passada (a escada de chaves de cada consulta, mais o
# encurtador por anúncio). Com 20% de recusa por chamada e nenhuma repetição, a
# coleta inteira morre quase sempre, e morre no MEIO — e o que a execução lê é um
# traceback, que parece defeito do código ou da credencial. A primeira tentativa
# do item 3 do despacho de 23/11 morreu exatamente assim, na primeira consulta.
#
# A RÉGUA É A DA SEÇÃO 4 E DA 20.2, aplicada a esta porta: *"falha de rede só
# vira bloqueio depois de repetir"*. Uma falha isolada é o túnel; três seguidas é
# bloqueio. O que NÃO se repete é recusa de CREDENCIAL ou de ASSINATURA — ali
# repetir é bater na porta com a chave errada, e o conserto é do Raphael (25.6).
# E a repetição é DITA no stderr, nunca engolida: repetição silenciosa esconde
# justamente a medição que fez esta trava nascer.
ERROS_QUE_SE_REPETEM = ('10000',)
TENTATIVAS = 4
ESPERA_ENTRE_TENTATIVAS = 3


def _chamar(corpo_dict):
    """Uma chamada GraphQL assinada. Devolve o `data` já desembrulhado.

    O CORPO É SERIALIZADO UMA VEZ SÓ, de propósito: a assinatura vale sobre o
    texto exato do POST. Serializar duas vezes produz assinatura de um corpo
    que não foi enviado — e a Shopee recusa sem dizer por quê.

    E ELA REPETE o erro transitório da Shopee (ver `ERROS_QUE_SE_REPETEM` acima),
    reassinando a cada tentativa — a assinatura leva o `Timestamp`, então
    repetir o MESMO cabeçalho seria repetir uma assinatura envelhecida.
    """
    ultimo = None
    for tentativa in range(1, TENTATIVAS + 1):
        try:
            return _chamar_uma_vez(corpo_dict)
        except ErroDaShopee as erro:
            ultimo = erro
            if not _vale_repetir(erro):
                raise
            if tentativa == TENTATIVAS:
                break
            sys.stderr.write(
                'shopee-api: %s — tentativa %d de %d, repetindo em %ds '
                '(erro transitorio medido em 2 de 10 chamadas em 23/11/2026)\n'
                % (erro, tentativa, TENTATIVAS, ESPERA_ENTRE_TENTATIVAS))
            time.sleep(ESPERA_ENTRE_TENTATIVAS)
    raise ErroDaShopee(
        '%s — e ele voltou nas %d tentativas. Agora SIM e para tratar como a '
        'API fora do ar, nao como intermitencia (secao 4 do ARQUIPELAGO.md).'
        % (ultimo, TENTATIVAS))


def _vale_repetir(erro):
    """A DECISÃO como função pura, para a bancada poder fabricar o mundo (seção 8).

    Entra o erro, sai `True` só para a classe transitória. Credencial e
    assinatura devolvem `False` de propósito: repetir ali é bater na porta com a
    chave errada, e a frase de erro é o que diz ao Raphael o que fazer (25.6).
    """
    texto = str(erro)
    if 'HTTP 5' in texto:
        return True
    for codigo in ERROS_QUE_SE_REPETEM:
        if '[%s]' % codigo in texto:
            return True
    return False


def _chamar_uma_vez(corpo_dict):
    """UMA tentativa, assinada na hora. Quem repete é `_chamar`."""
    app_id, segredo = _credenciais()

    corpo = json.dumps(corpo_dict, ensure_ascii=False, separators=(',', ':'))
    agora = str(int(time.time()))
    assinatura = hashlib.sha256(
        (app_id + agora + corpo + segredo).encode('utf-8')).hexdigest()

    pedido = urllib.request.Request(
        ENDERECO,
        data=corpo.encode('utf-8'),
        headers={
            'Content-Type': 'application/json',
            'Authorization': 'SHA256 Credential=%s, Timestamp=%s, Signature=%s'
                             % (app_id, agora, assinatura),
        },
        method='POST')

    try:
        with urllib.request.urlopen(pedido, timeout=TEMPO_LIMITE) as resposta:
            bruto = resposta.read().decode('utf-8')
    except urllib.error.HTTPError as erro:
        raise ErroDaShopee('a Shopee devolveu HTTP %s' % erro.code)
    except urllib.error.URLError as erro:
        # Egresso fechado tem cara de erro de rede comum. Dizer o nome do
        # domínio aqui é o que separa "a API caiu" de "a lista de domínios
        # permitidos da conta não tem este endereço" — que é passo do Raphael.
        raise ErroDaShopee(
            'não foi possível alcançar %s (%s). Confira se o domínio '
            '`open-api.affiliate.shopee.com.br` está na lista de domínios '
            'permitidos da conta — seção 25.6 do ARQUIPELAGO.md.'
            % (ENDERECO, erro.reason))

    try:
        resposta = json.loads(bruto)
    except ValueError:
        raise ErroDaShopee('a Shopee devolveu algo que não é JSON (%d bytes)' % len(bruto))

    # ERRO DE GRAPHQL CHEGA COM HTTP 200. Quem lê só o status conclui sucesso
    # sobre uma resposta vazia — e foi assim que a chamada com credencial falsa
    # de 16/09/2026 provou que o caminho de rede estava aberto.
    if resposta.get('errors'):
        primeiro = resposta['errors'][0]
        raise ErroDaShopee('erro da API: %s' % (primeiro.get('message') or primeiro))
    if resposta.get('error'):
        raise ErroDaShopee('erro da API: [%s] %s'
                           % (resposta.get('error'), resposta.get('message') or ''))

    return resposta.get('data') or {}


def _normalizar(no):
    """Um nó da Shopee na forma que o banco das ilhas grava.

    `url_afiliado` sai VAZIO aqui de propósito: quem o preenche é
    `_encurtar_com_sub_id`, e só quando há sub-id. Ver o cabeçalho.
    """
    return {
        'item_id': no.get('itemId'),
        'shop_id': no.get('shopId'),
        'titulo': no.get('productName'),
        'imagem_url': no.get('imageUrl'),
        'url_produto': no.get('productLink'),
        'url_afiliado': None,
        'url_afiliado_sem_sub_id': no.get('offerLink'),
        'preco_min': no.get('priceMin'),
        'preco_max': no.get('priceMax'),
        'loja': no.get('shopName'),
        'nota': no.get('ratingStar'),
        'vendas': no.get('sales'),
        'tipo_de_loja': no.get('shopType'),
    }


def buscar(palavra, quantos=10, pagina=1):
    dados = _chamar({'query': CONSULTA_BUSCA,
                     'variables': {'palavra': palavra, 'pagina': pagina,
                                   'quantos': quantos}})
    oferta = (dados.get('productOfferV2') or {})
    return [_normalizar(n) for n in (oferta.get('nodes') or [])]


def por_item(item_id, shop_id):
    """A oferta de UM anuncio, pelo par (itemId, shopId).

    OS DOIS IDS SAO OBRIGATORIOS desde 10/12/2026. O `shop_id=None` de antes
    montava `shopId: None` no texto da consulta e a Shopee recusava com a mesma
    `wrong type` do defeito acima — argumento opcional que nao funciona e pior
    que argumento ausente, porque ele promete um caminho que nao existe.

    Devolve lista: vazia quando o anuncio nao esta mais no catalogo de afiliado,
    e UM elemento quando esta. Lista vazia e informacao — ela e a diferenca
    entre *"a loja nao vende mais"* e *"a chave de busca nao o devolve"*, que
    sao os dois mundos que a quarentena da 25.11 nao distinguia.
    """
    dados = _chamar({'query': CONSULTA_ITEM % (int(item_id), int(shop_id))})
    oferta = (dados.get('productOfferV2') or {})
    return [_normalizar(n) for n in (oferta.get('nodes') or [])]


def encurtar(url, sub_id, sub_id_2=None):
    """O link COM sub-id, que é o único que entra no banco.

    Sem sub-id a ilha não consegue separar o que ela rendeu do que veio de
    qualquer outro lugar — e o banco já carrega `afiliado.sub_id_1` em todo
    registro justamente para isso.
    """
    if not sub_id:
        raise ErroDaShopee('encurtar sem sub-id é o que esta ferramenta existe para impedir')
    # O SEGUNDO SUB-ID É OPCIONAL E EXISTE PORQUE UMA ILHA JÁ O USAVA. O banco
    # da Aquametria grava `afiliado.sub_id_2` desde 07/09/2026 com o código da
    # calculadora que gerou o clique (C3, C5, C12, C15) — é ele que diz, no
    # painel da Shopee, QUAL ferramenta vende. Sem este parâmetro, todo link
    # gerado por API nasceria sem essa metade da atribuição, e a ilha perderia
    # uma medição que já tinha. Quem não passa nada continua com o mesmo
    # comportamento de antes.
    dados = _chamar({'query': CONSULTA_LINK,
                     'variables': {'entrada': {'originUrl': url,
                                               'subIds': [sub_id, sub_id_2 or '',
                                                          '', '', '']}}})
    curto = ((dados.get('generateShortLink') or {}).get('shortLink'))
    if not curto:
        raise ErroDaShopee('generateShortLink não devolveu link para %s' % url)
    return curto


def _com_sub_id(ofertas, sub_id):
    """Preenche `url_afiliado` com o link que carrega o sub-id da ilha.

    Falha de uma oferta não derruba as outras: o motivo fica escrito NO item,
    porque item sem link com motivo em branco é o mesmo que item sem link
    inventado — ninguém sabe se faltou dado ou faltou tentativa.
    """
    for oferta in ofertas:
        origem = oferta.get('url_produto') or oferta.get('url_afiliado_sem_sub_id')
        if not origem:
            oferta['motivo_sem_link'] = 'a Shopee não devolveu endereço de produto'
            continue
        try:
            oferta['url_afiliado'] = encurtar(origem, sub_id)
            oferta['sub_id_1'] = sub_id
        except ErroDaShopee as erro:
            oferta['motivo_sem_link'] = str(erro)
    return ofertas


def main():
    p = argparse.ArgumentParser(description='Open API de Afiliados da Shopee')
    sub = p.add_subparsers(dest='acao', required=True)

    b = sub.add_parser('busca', help='buscar ofertas por palavra-chave')
    b.add_argument('palavra')
    b.add_argument('--quantos', type=int, default=10)
    b.add_argument('--pagina', type=int, default=1)
    b.add_argument('--sub-id', default=None)

    i = sub.add_parser('item', help='buscar uma oferta por itemId')
    i.add_argument('item_id')
    i.add_argument('--shop-id', required=True,
                   help='obrigatorio: a Shopee recusa a consulta sem a loja')
    i.add_argument('--sub-id', default=None)

    l = sub.add_parser('link', help='encurtar uma URL com o sub-id da ilha')
    l.add_argument('url')
    l.add_argument('--sub-id', required=True)
    l.add_argument('--sub-id-2', default=None,
                   help='segundo sub-id (na Aquametria, o código da calculadora)')

    args = p.parse_args()

    try:
        if args.acao == 'busca':
            ofertas = buscar(args.palavra, args.quantos, args.pagina)
        elif args.acao == 'item':
            ofertas = por_item(args.item_id, args.shop_id)
        else:
            print(json.dumps({'url': args.url, 'sub_id_1': args.sub_id,
                              'sub_id_2': args.sub_id_2,
                              'url_afiliado': encurtar(args.url, args.sub_id,
                                                       args.sub_id_2)},
                             ensure_ascii=False, indent=1))
            return 0

        if args.sub_id:
            ofertas = _com_sub_id(ofertas, args.sub_id)

        # ZERO RESULTADO NÃO É ERRO (seção 25.6). Palavra-chave longa devolve
        # vazio, e quem trata vazio como falha desiste da escada no primeiro
        # degrau.
        print(json.dumps(ofertas, ensure_ascii=False, indent=1))
        return 0
    except ErroDaShopee as erro:
        sys.stderr.write('shopee-api: %s\n' % erro)
        return 1


if __name__ == '__main__':
    sys.exit(main())
