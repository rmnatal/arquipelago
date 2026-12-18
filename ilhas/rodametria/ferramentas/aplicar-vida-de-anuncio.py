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
import tempfile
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
CONSULTAS = os.path.join(RAIZ, 'dados', 'consultas-de-produto.json')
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


# ---------------------------------------------------------------------------
# O AR SERVE ESTE ANUNCIO? — item 3 do despacho da ronda de 09/12/2026
# ---------------------------------------------------------------------------
# A MEDICAO QUE PAGOU ESTA FUNCAO. A ronda de 09/12 reconciliou, link por link, o
# HTML servido das 12 URLs contra o banco: o ar serve **87 links de afiliado
# unicos** — os **84** publicados mais os **3** do piso da busca — e **82 dos 84
# estao no ar**. Os dois que nao estao tem causa ESCRITA, e por isso nao sao
# defeito de pagina:
#
#   `58212379491` (patinete) — carrega `serve: true` E `repetido_por`: a mesma
#      loja (HONEYWHALE-MAF) anuncia o mesmo titulo duas vezes e o gerador fica
#      com um. E por isso que a tela diz 49 anuncios onde o banco conta 50, e as
#      duas contas estao certas.
#   `58270189618` (moto) — e o UNICO anuncio publicado daquela consulta, e 1 nao
#      alcanca o piso de 3 da 30.2: a pagina serve a caixa de ausencia honesta.
#
# **O QUE ISSO CUSTAVA, e e a frase do despacho:** `--pendentes` contava **84** e
# mandava testar a vida de **dois anuncios que nenhum leitor pode clicar**,
# enquanto 67 que ele pode clicar esperavam — com a janela do navegador fechando
# por CAPTCHA, a ordem decide quem nunca sera lido.
#
# **E A DERIVACAO NAO PRECISA DE REDE, de proposito.** Quem decide o que a tela
# serve e a VITRINE (`dados/vitrine-de-produto.json`), que e o dono da ordem na
# tela — a mesma fonte que `recomendados()` ja le, e pela mesma razao escrita
# nela: *"portao que descobre o que vai julgar nao deriva a lista de alvos do
# dado que ele julga"*. Reconciliar contra o HTML servido e trabalho da ronda, no
# ar; aqui a pergunta e respondida pelo artefato que GEROU aquele HTML.
def servidos_pelo_ar(vitrine=None):
    """Os `item_id` que a tela serve, lidos da VITRINE e nunca recalculados.

    Devolve `None` quando a vitrine nao pode ser lida — e `None` aqui quer dizer
    *"nao sabido"*, nunca *"nenhum"*. Fila que trata ausencia de vitrine como
    "o ar nao serve nada" poria os 84 publicados no fim de si mesma.
    """
    if vitrine is None:
        try:
            vitrine = carregar(VITRINE)
        except OSError:
            return None
    servidos = set()
    for pagina in vitrine.get('paginas') or []:
        for onde in ('cartoes', 'linhas'):
            for linha in pagina.get(onde) or []:
                if linha.get('item_id') is not None:
                    servidos.add(int(linha['item_id']))
    return servidos


def por_que_o_ar_nao_serve(anuncio, consulta, vitrine):
    """A frase da causa, em portugues, para UM publicado que a tela nao serve.

    Causa DERIVADA do dado, nunca escolhida: `repetido_por` esta no proprio
    anuncio e o piso da 30.2 esta no `nao_nasceram` da vitrine. Publicado fora do
    ar sem nenhuma das duas e DENUNCIA e nao palpite — a ronda tem de olhar.
    """
    repetido = anuncio.get('repetido_por') or {}
    if repetido:
        return ('repetido_por: %s — a mesma loja anuncia o mesmo titulo tambem no item %s, e o '
                'gerador fica com UM. Nao e defeito de pagina.'
                % (repetido.get('causa') or 'oferta repetida pela loja', repetido.get('mesmo_que')))

    piso = (vitrine or {}).get('piso_da_30_2')
    for fora in (vitrine or {}).get('nao_nasceram') or []:
        if fora.get('id') == (consulta or {}).get('id'):
            return ('a consulta %r nao virou pagina: %s (piso da 30.2 = %s). A pagina serve a '
                    'caixa de ausencia honesta com o link de busca, entao nenhum leitor pode '
                    'clicar neste anuncio. Nao e defeito de pagina.'
                    % (fora.get('id'), fora.get('causa'), piso))

    return ('SEM CAUSA ESCRITA: o anuncio diz `serve: true`, nao carrega `repetido_por` e a '
            'consulta %r virou pagina — logo a tela DEVERIA servi-lo e nao serve. Isto e '
            'denuncia, nao causa: a ronda tem de olhar.' % (consulta or {}).get('id'))


SEM_CAUSA = 'SEM CAUSA ESCRITA'


def ausencia_tem_causa_escrita(causa):
    """`True` so quando a ausencia do ar tem CAUSA, nunca quando e denuncia.

    ESTA DISTINCAO E O QUE SALVOU O ITEM 3 DE VIRAR DEFEITO (11/12/2026). A
    primeira escrita tirava da fila TODO publicado que o ar nao serve, e o
    autoteste reprovou na hora, com o mundo que ja existia: com a vitrine VAZIA
    ninguem e servido, entao a fila inteira saia vazia e NINGUEM seria lido — o
    conserto de uma ficha indevida custaria 85 devidas.
    So sai da oferta quem tem causa ESCRITA de nao estar no ar — `repetido_por`,
    ou a consulta que nao virou pagina pelo piso da 30.2. Ausencia SEM causa e
    denuncia e CONTINUA na fila, no fim dela: e justamente a que a ronda tem de
    olhar, e tirar denuncia da fila e a 20.8 por omissao.
    """
    return bool(causa) and not causa.startswith(SEM_CAUSA)


# ---------------------------------------------------------------------------
# A QUARENTENA TAMBEM E FILA DE LEITURA — metade GERAL do despacho NORMAL de
# 02/12/2026, fechada em 10/12/2026 as 16h2xZ
# ---------------------------------------------------------------------------
# O DEFEITO, medido no dado e nao suposto. O despacho de 02/12 escreveu, com
# todas as letras, o que valia mais que os dois anuncios que ele pedia:
# *"o teste de vida da 25.4 que a ronda roda em toda passada le as FICHAS VIVAS.
# Anuncio em quarentena esta fora dessa lista por construcao, entao ele nunca e
# relido. Um anuncio pode ressuscitar e ninguem olha."* A metade dos dois
# anuncios fechou em 09 e 10/12 — os dois estavam VIVOS e a vitrine da cabeca de
# 823 mil buscas/mes nasceu. **A metade geral nao tinha fechado.**
#
# E A LISTA DA QUARENTENA EXISTE — o erro nao era ausencia de lista, era PORTA.
# `aplicar-volta-da-quarentena.py --pendentes` ja a imprime bloco por bloco, e
# ate diz *"quem decide se um deles volta e o TESTE DE VIDA da ronda (25.4)"*. Mas
# a receita escrita da ronda, no `PROMPT.md` desta ilha, nomeia **UM** comando
# antes de abrir a primeira ficha, e e este arquivo. Duas filas, uma porta: quem
# segue a receita da ilha ao pe da letra nunca ve a quarentena.
#
# O CUSTO, contado em 10/12/2026: 3 anuncios em quarentena, nenhum NUNCA relido,
# o mais velho aposentado em 11/11 (29 dias). E os UNICOS dois que esta ilha ja
# releu — e so porque um despacho os nomeava um por um — estavam **vivos os
# dois**. Taxa de ressurreicao da unica amostra que existe: 2 de 2.
#
# A URL QUE ESTA FILA IMPRIME E A CRUA, DERIVADA DO PAR (loja, item), E NUNCA O
# ENCURTADO QUE A PROSA DA QUARENTENA GUARDA. A linha de quarentena carrega
# `encurtado https://s.shopee.com.br/...`, que e LINK DE AFILIADO, e a 25.4 e
# literal: o teste de vida se faz pela `url_produto` crua. Fila que imprimisse o
# encurtado convidaria a ronda a quebrar a 25.4 em toda passada.
#
# A CADENCIA SAI DO DADO, NUNCA DE UM NUMERO DIGITADO AQUI (30.9 regra 1 e a
# licao da 20.16: parede remedida DEMAIS e desperdicio). O intervalo e pelo menos
# o maior em que esta ilha ja mediu o catalogo MUDAR, e esse numero ja esta
# pre-registrado em `dados/consultas-de-produto.json`, no criterio da scooter:
# `nao_antes_de` menos `escrito_em`. Ele e LIDO de la; ausencia dele e NAO
# SABIDO, e nao sabido nao desce ninguem na fila — sem o numero, todos saem como
# devidos, dizendo que a cadencia nao foi sabida.
def intervalo_de_releitura_da_30_9(caminho=None):
    """Quantos dias antes de reabrir uma ficha de quarentena — LIDO do dado.

    Devolve `(dias, de_onde)` ou `(None, por_que_nao_sabido)`. A fonte e o
    criterio pre-registrado da `scooter-eletrica`, que a 1.2-b.4 obriga a existir
    escrito ANTES do dado: a distancia entre a data em que ele foi escrito e a
    data em que ele libera a remedicao E o intervalo da 30.9 desta ilha.
    """
    destino = caminho or CONSULTAS
    try:
        d = carregar(destino)
    except OSError as e:
        return None, 'o arquivo %s nao pode ser lido (%s)' % (os.path.basename(destino), e)
    for c in d.get('consultas') or []:
        crit = c.get('criterio_da_proxima_remedicao') or {}
        de = crit.get('escrito_em')
        ate = crit.get('nao_antes_de')
        if not (DATA_ISO.match(de or '') and DATA_ISO.match(ate or '')):
            continue
        dias = (date.fromisoformat(ate) - date.fromisoformat(de)).days
        if dias <= 0:
            continue
        return dias, ('o criterio pre-registrado de %r: %s -> %s'
                      % (c.get('id'), de, ate))
    return None, ('nenhuma consulta de %s traz `criterio_da_proxima_remedicao` com '
                  '`escrito_em` e `nao_antes_de` em AAAA-MM-DD'
                  % os.path.basename(destino))


def fila_da_quarentena(banco, em=None, intervalo=None):
    """As fichas em quarentena, na ordem da mais antiga, com a idade e a causa.

    A prosa da quarentena e lida pelo `PADRAO_APOSENTADO` do COLETOR, que e o
    dono do formato — usado e nunca copiado (20.7). Linha fora do formato fechado
    e DENUNCIADA e entra na fila mesmo assim: quem nao casa com o padrao e
    justamente quem ninguem mais vai olhar.
    """
    col = _modulo('coletar_por_consulta', COLETOR)
    hoje_iso = em or hoje()
    agora = date.fromisoformat(hoje_iso)
    if intervalo is None:
        intervalo, de_onde = intervalo_de_releitura_da_30_9()
    else:
        de_onde = 'passado pelo portao'
    saida = []
    for bloco in banco.get('consultas') or []:
        for linha in col.aposentados_de(bloco):
            texto = (linha or '').strip()
            m = col.PADRAO_APOSENTADO.match(texto)
            if not m:
                saida.append({'item_id': None, 'shop_id': None, 'consulta': bloco.get('id'),
                              'aposentado_em': None, 'causa': None, 'dias': None,
                              'url_produto': None, 'devido': True,
                              'denuncia': 'linha de quarentena FORA do formato fechado do '
                                          'coletor, logo item e causa nao foram lidos: %r'
                                          % texto[:90]})
                continue
            item_id = int(m.group('item'))
            shop_id = int(m.group('loja'))
            aposentado_em = m.group('em')
            dias = (agora - date.fromisoformat(aposentado_em)).days
            # A ULTIMA LEITURA DE CATALOGO DESTA FICHA, e ela decide QUAL das
            # fichas vale o clique do navegador (10/12/2026). Quem a escreve e o
            # coletor, no caminho do `--gravar`, para TODA ficha da quarentena do
            # bloco — logo `None` aqui e NAO SABIDO (coleta anterior ao campo) e
            # nunca "a chave nao devolveu", que e `devolvido: False`.
            catalogo = ((bloco.get('quarentena_no_catalogo') or {}).get(str(item_id)))
            saida.append({
                'item_id': item_id,
                'shop_id': shop_id,
                'consulta': bloco.get('id'),
                'aposentado_em': aposentado_em,
                'causa': m.group('causa'),
                'dias': dias,
                # DERIVADA do par, nunca o `encurtado` da prosa: 25.4.
                'url_produto': 'https://shopee.com.br/product/%d/%d' % (shop_id, item_id),
                'devido': True if intervalo is None else (dias >= intervalo),
                'denuncia': None,
                'catalogo': catalogo,
                # A CAUSA GRAVADA QUE A MEDICAO DESMENTE, e so esta: produto que
                # a loja ANUNCIA existe. `esgotado` NAO entra aqui, porque a rota
                # de catalogo nao traz estoque (25.4 continua pedindo a ficha).
                'causa_desmentida': bool(catalogo and catalogo.get('devolvido')
                                         and m.group('causa') == 'produto-nao-existe'),
            })
    # A ORDEM TEM DOIS GRUPOS, e o portao pegou isto no desenho e nao no ar: a
    # linha DENUNCIADA nao tem data, e `''` ordena antes de qualquer AAAA-MM-DD —
    # entao ela subia ao topo e quebrava a promessa "da mais antiga para a mais
    # nova" sem nenhum erro. Ela VEM primeiro de proposito, porque e defeito do
    # banco e nao cadencia de leitura, mas vem num grupo proprio: a ordem por
    # idade e uma afirmacao sobre as linhas que FORAM LIDAS.
    saida.sort(key=lambda i: (0 if i['denuncia'] else 1,
                              i['aposentado_em'] or '', i['item_id'] or 0))
    return saida, intervalo, de_onde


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
    if vitrine is None:
        try:
            vitrine = carregar(VITRINE)
        except OSError:
            vitrine = None
    rec = recomendados(vitrine)
    posicao = {i: n for n, i in enumerate(rec)}
    no_ar = servidos_pelo_ar(vitrine)
    nunca, testados = [], []
    for consulta in banco.get('consultas') or []:
        for a in consulta.get('anuncios') or []:
            if not a.get('serve'):
                continue
            ident = int(a['item_id']) if a.get('item_id') is not None else None
            # `None` e NAO SABIDO: sem vitrine ninguem desce ninguem na fila.
            serve_no_ar = None if no_ar is None else (ident in no_ar)
            item = {
                'item_id': a.get('item_id'),
                'consulta': consulta.get('id'),
                'loja': a.get('loja'),
                'titulo': (a.get('titulo') or '')[:58],
                'url_produto': a.get('url_produto'),
                'vida_lida_em': a.get('vida_lida_em'),
                'vida_veredito': a.get('vida_veredito'),
                'recomendado': posicao.get(ident) if ident is not None else None,
                'o_ar_serve': serve_no_ar,
                'por_que_fora_do_ar': (None if serve_no_ar is not False
                                       else por_que_o_ar_nao_serve(a, consulta, vitrine)),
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
    # A ORDEM GANHOU UMA CHAVE ACIMA DE TODAS EM 09/12/2026 (item 3 do despacho
    # daquele dia): **o que o ar NAO serve vai para o FIM DA FILA INTEIRA**, nao
    # para o fim do seu degrau. O despacho mede isso com numero — *"a fila sai
    # com 82 a frente e os 2 ao fim"* —, e a primeira escrita desta regra os
    # deixou em 66 e 67 de 84, porque o degrau `nunca lido` vencia o ar: os dois
    # nunca tinham sido lidos, entao subiam na frente de 17 que o leitor PODE
    # clicar. Anuncio que nenhum leitor pode clicar nao disputa a janela do
    # navegador com nenhum que ele pode, lido ou nao.
    #
    # `o_ar_serve is None` (vitrine ilegivel) conta como SERVE, de proposito:
    # ausencia de vitrine e NAO SABIDO, e nao sabido nunca desce ninguem na fila.
    #
    # E EM 11/12/2026 ELES SAIRAM DA FILA, pelo item 3 do despacho daquele dia:
    # "fim da fila" ainda e OFERECER. Quem le a fila com a janela do navegador
    # fechando por CAPTCHA por volta da 14a ficha nunca chega ao fim dela, mas
    # quem a le INTEIRA — ou quem a consome por programa — recebia uma ficha que
    # a tela nao serve como se fosse leitura devida. Elas passam a sair numa
    # LISTA SEPARADA, com a causa de cada uma, e nao na fila de leitura.
    chave_rec = lambda i: (i['recomendado'] is None, i['recomendado'] or 0, i['item_id'] or 0)
    nunca.sort(key=chave_rec)
    testados.sort(key=lambda i: (i['vida_lida_em'], chave_rec(i)))
    # O degrau continua decidindo a ordem: `nunca` antes de `testados`.
    todos = nunca + testados
    sai = lambda i: (i['o_ar_serve'] is False
                     and ausencia_tem_causa_escrita(i['por_que_fora_do_ar']))
    fora = [i for i in todos if sai(i)]
    # Quem o ar nao serve SEM causa escrita e denuncia: fica na fila, no fim dela,
    # pela mesma regra de 09/12 — nao disputa a janela com quem o leitor clica,
    # mas nao desaparece.
    resto = [i for i in todos if not sai(i)]
    fila = sorted(resto, key=lambda i: 1 if i['o_ar_serve'] is False else 0)
    return fila, testados, fora


def contar(banco, vitrine=None):
    """A conta que o despacho manda medir: quantos dos publicados tem leitura —
    e, desde 09/12/2026, quantos dos publicados o AR realmente serve.

    `no_ar` sai `None` quando a vitrine nao pode ser lida, e `None` e NAO SABIDO:
    quem imprime diz isso em palavras em vez de publicar um numero que nao mediu.
    """
    if vitrine is None:
        try:
            vitrine = carregar(VITRINE)
        except OSError:
            vitrine = None
    servidos = servidos_pelo_ar(vitrine)
    publicados = com_leitura = com_veredito = 0
    no_ar = None if servidos is None else 0
    por_veredito = {}
    # ITEM 3 DO DESPACHO DE 11/12/2026 — TRES NUMEROS, NAO UM.
    # `publicados` contava 86 e a linha dizia "o AR serve: 85 de 86" sem dizer
    # QUAL nem POR QUE, e a conta do teste de vida (`FALTAM x de 86`) usava o 86
    # como denominador. 86 nao e o denominador: um dos publicados e a MESMA oferta
    # que a propria loja anunciou duas vezes (`repetido_por`), e o gerador fica com
    # UM — logo nenhum leitor pode clicar no outro, e cobrar veredito de vida dele
    # e cobrar leitura de uma ficha que a tela nao oferece. Os `item_id` saem
    # NOMEADOS na mesma linha, porque numero de denominador sem o nome do que saiu
    # dele e numero sem procedencia (23.4).
    repetidos, fora_do_ar = [], []
    for consulta in banco.get('consultas') or []:
        for a in consulta.get('anuncios') or []:
            if not a.get('serve'):
                continue
            publicados += 1
            ident = a.get('item_id')
            if a.get('repetido_por'):
                repetidos.append(ident)
            if servidos is not None and ident is not None:
                if int(ident) in servidos:
                    no_ar += 1
                elif ausencia_tem_causa_escrita(
                        por_que_o_ar_nao_serve(a, consulta, vitrine)):
                    # MESMA regra da fila: so sai do denominador quem tem causa
                    # ESCRITA de nao estar no ar. Denuncia continua no
                    # denominador, porque ela DEVERIA estar no ar.
                    fora_do_ar.append(ident)
            if a.get('vida_lida_em'):
                com_leitura += 1
                v = a.get('vida_veredito')
                por_veredito[v] = por_veredito.get(v, 0) + 1
                if v not in NAO_E_TESTADO:
                    com_veredito += 1
    # O DENOMINADOR E O QUE A TELA OFERECE, e `None` continua sendo NAO SABIDO:
    # sem vitrine o denominador volta a ser `publicados`, porque nao sabido nunca
    # tira ninguem da conta.
    denominador = publicados if servidos is None else publicados - len(fora_do_ar)
    return {'publicados': publicados, 'com_leitura': com_leitura,
            'com_veredito': com_veredito, 'por_veredito': por_veredito,
            'no_ar': no_ar, 'repetidos': repetidos, 'fora_do_ar': fora_do_ar,
            'denominador': denominador}


# ---------------------------------------------------------------------------
# AS DUAS CONTAS DE IDADE E A CONTA DA PERDA — itens 1(d) e 2 do despacho da
# ronda de 18/12/2026
# ---------------------------------------------------------------------------
# O QUE ELAS RESPONDEM, e a pergunta e da propria ronda: *"hoje a ronda nao
# consegue dizer, sem recontar a mao, quantos dos 36 vereditos respondem ao banco
# de hoje"*. A fila ja ordena por idade e ja diz quem nunca foi lido; o que
# faltava era a conta do ESTOQUE — a leitura mais velha que ainda conta como
# veredito, e quantos vereditos sao mais velhos que a coleta do proprio anuncio.
#
# POR QUE A SEGUNDA CONTA E CONTRA O `coletado_em` DO ANUNCIO e nao contra o
# `colhido_em` do bloco: o anuncio carrega a propria data de coleta, e e ela que
# diz se a leitura da ficha respondeu AO PRECO que o banco publica hoje. Quando o
# anuncio nao tem `coletado_em`, a conta cai para o `colhido_em` do bloco; quando
# nenhum dos dois existe, o anuncio entra em `nao_sabido` e NUNCA na conta dos
# velhos — ausencia de data nao e prova de atraso.
#
# E A TERCEIRA CONTA — quantos vereditos a ultima recoleta apagou — NAO e
# derivada aqui: ela e LIDA do campo que `coletar-por-consulta.py` grava
# (`vereditos_perdidos_na_recoleta`), porque quem mede a perda e quem recoleta, e
# derivar aqui seria a segunda verdade sobre o mesmo fato. Bloco sem o campo sai
# NOMEADO como NAO SABIDO: ausencia e banco de antes de 18/12/2026, nunca zero.
def idade_dos_vereditos(banco):
    """A idade do ESTOQUE de vereditos: o mais velho, e quantos ja nao respondem
    ao banco. So conta anuncio que a pagina publica (`serve`) e veredito que
    conta como teste (fora do CAPTCHA), que e o mesmo recorte de `com_veredito`.
    """
    lidos, velhos, nao_sabido = [], [], []
    for consulta in banco.get('consultas') or []:
        for a in consulta.get('anuncios') or []:
            if not a.get('serve') or not a.get('vida_lida_em'):
                continue
            if a.get('vida_veredito') in NAO_E_TESTADO:
                continue
            linha = {'item_id': a.get('item_id'), 'consulta': consulta.get('id'),
                     'vida_lida_em': a.get('vida_lida_em'),
                     'vida_veredito': a.get('vida_veredito'),
                     'coletado_em': a.get('coletado_em') or consulta.get('colhido_em')}
            lidos.append(linha)
            if not linha['coletado_em']:
                nao_sabido.append(linha)
            elif linha['vida_lida_em'] < linha['coletado_em']:
                velhos.append(linha)
    lidos.sort(key=lambda i: (i['vida_lida_em'], str(i['item_id'])))
    velhos.sort(key=lambda i: (i['vida_lida_em'], str(i['item_id'])))
    return {'quantos': len(lidos), 'mais_velho': lidos[0] if lidos else None,
            'velhos': velhos, 'nao_sabido': nao_sabido}


def perdas_da_ultima_recoleta(banco):
    """Quantos vereditos a ultima recoleta apagou — LIDO do banco, nunca derivado.

    `quantos` sai `None` quando nenhum bloco traz o campo: isso e NAO SABIDO (o
    banco e anterior a 18/12/2026), e nunca zero.
    """
    total, anuncios, datas, sem_campo = 0, [], set(), []
    medidos = 0
    for consulta in banco.get('consultas') or []:
        campo = consulta.get('vereditos_perdidos_na_recoleta')
        if not isinstance(campo, dict):
            sem_campo.append(consulta.get('id'))
            continue
        medidos += 1
        total += int(campo.get('quantos') or 0)
        if campo.get('em'):
            datas.add(campo['em'])
        for a in campo.get('anuncios') or []:
            linha = dict(a)
            linha['consulta'] = consulta.get('id')
            anuncios.append(linha)
    anuncios.sort(key=lambda i: str(i.get('item_id')))
    return {'quantos': total if medidos else None, 'blocos_medidos': medidos,
            'em': sorted(datas), 'anuncios': anuncios, 'sem_campo': sem_campo}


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
    fila, _, fora_da_oferta = fila_de_leitura(banco)
    print('TESTE DE VIDA DA 25.4 — A FILA DE LEITURA DESTA ILHA')
    print('')
    # A CONTA DO AR VAI NA MESMA LINHA DO TOTAL, e o despacho de 09/12 pede isso
    # com todas as letras: a fila contava 84 e mandava testar dois anuncios que
    # nenhum leitor pode clicar. `None` e NAO SABIDO, e sai em palavras.
    if c['no_ar'] is None:
        do_ar = '   o ar serve: NAO SABIDO (vitrine ilegivel)'
    else:
        do_ar = '   o AR serve: %d de %d' % (c['no_ar'], c['publicados'])
    print('  publicados: %d%s   com leitura gravada: %d   com VEREDITO (fora do CAPTCHA): %d'
          % (c['publicados'], do_ar, c['com_leitura'], c['com_veredito']))
    # OS TRES NUMEROS DO ITEM 3 DO DESPACHO DE 11/12/2026, com os `item_id` na
    # mesma linha: `publicados`, quantos a propria loja repetiu, e o DENOMINADOR
    # do teste de vida — que e o que a tela oferece a um leitor.
    print('  publicados: %d   repetidos_por_outro: %d%s   DENOMINADOR do teste de vida: %d%s'
          % (c['publicados'], len(c['repetidos']),
             (' (' + ', '.join(str(i) for i in c['repetidos']) + ')') if c['repetidos'] else '',
             c['denominador'],
             '' if c['no_ar'] is not None else '  [vitrine ilegivel: NAO SABIDO, '
             'entao o denominador volta a ser `publicados`]'))
    outros = [i for i in c['fora_do_ar'] if i not in c['repetidos']]
    if outros:
        print('    e mais %d publicado(s) que o ar nao serve por OUTRA causa (%s) — a causa de '
              'cada um sai na fila abaixo.'
              % (len(outros), ', '.join(str(i) for i in outros)))
    if c['por_veredito']:
        print('  por veredito: ' + '  '.join('%s=%d' % (k, v) for k, v in sorted(c['por_veredito'].items())))
    faltam = c['denominador'] - c['com_veredito']
    print('  FALTAM %d de %d que a TELA OFERECE sem veredito de vida — e isto e DIVIDA NOMEADA, '
          'nunca `vivo` por omissao.' % (faltam, c['denominador']))
    # AO LADO DA DIVIDA, AS TRES CONTAS QUE FALTAVAM (itens 1(d) e 2 do despacho
    # da ronda de 18/12/2026). A divida sozinha nao distingue fila que cresceu
    # porque o banco cresceu de fila que cresceu porque um veredito foi APAGADO —
    # e foi exatamente isso que aconteceu na recoleta de 17/12, calado.
    perdas = perdas_da_ultima_recoleta(banco)
    if perdas['quantos'] is None:
        print('  VEREDITOS APAGADOS PELA ULTIMA RECOLETA: NAO SABIDO — nenhum bloco deste banco '
              'traz `vereditos_perdidos_na_recoleta` (banco anterior a 18/12/2026). Ausencia '
              'aqui nunca e zero.')
    else:
        print('  VEREDITOS APAGADOS PELA ULTIMA RECOLETA (%s): %d — leitura de ficha ja paga que '
              'saiu do banco com o anuncio que a chave deixou de devolver.%s'
              % (', '.join(perdas['em']) or 'data nao declarada', perdas['quantos'],
                 '' if not perdas['sem_campo'] else
                 '  [%d bloco(s) sem o campo, NAO SABIDO: %s]'
                 % (len(perdas['sem_campo']), ', '.join(str(b) for b in perdas['sem_campo']))))
        for a in perdas['anuncios']:
            print('    . %-13s %-18s %s lido em %s — %s'
                  % (a.get('item_id'), a.get('consulta'), a.get('vida_veredito'),
                     a.get('vida_lida_em'), (a.get('titulo') or '')[:48]))
    idade = idade_dos_vereditos(banco)
    if not idade['mais_velho']:
        print('  IDADE DO ESTOQUE DE VEREDITOS: nao ha veredito gravado neste banco.')
    else:
        v = idade['mais_velho']
        print('  A LEITURA MAIS VELHA QUE AINDA CONTA COMO VEREDITO: %s (item %s, %s, %s).'
              % (v['vida_lida_em'], v['item_id'], v['consulta'], v['vida_veredito']))
        print('  MAIS VELHOS QUE A COLETA DO PROPRIO ANUNCIO: %d de %d veredito(s) — leitura de '
              'ficha anterior ao preco que o banco publica hoje nao responde pelo banco de '
              'hoje.%s'
              % (len(idade['velhos']), idade['quantos'],
                 '' if not idade['nao_sabido'] else
                 '  [%d sem data de coleta, NAO SABIDO: nunca contados como velhos]'
                 % len(idade['nao_sabido'])))
    print('')
    print('  A ORDEM DA 25.4: quem nunca foi lido (ou saiu sem veredito) primeiro, com os que a')
    print('  vitrine mais recomenda na frente; depois os ja lidos, do mais velho para o mais novo.')
    print('  Abra a `url_produto` CRUA, nunca o link de afiliado (25.4).')
    print('')
    mostrados = fila[:limite] if limite else fila
    for n, i in enumerate(mostrados, 1):
        rec = ('#%d do carrossel/tabela' % (i['recomendado'] + 1)) if i['recomendado'] is not None else 'fora da vitrine'
        marca = '' if i['o_ar_serve'] is not False else '   [O AR NAO SERVE]'
        print('  %3d. %-13s %-12s %s%s' % (n, i['item_id'], i['consulta'], i['degrau'], marca))
        print('       %s  (%s)' % (i['url_produto'], rec))
        print('       %s' % i['titulo'])
        # A CAUSA NA LINHA DE BAIXO, para cada publicado que a tela nao serve —
        # sem ela, "o ar nao serve" parece defeito de pagina e nao e.
        if i['por_que_fora_do_ar']:
            print('       POR QUE NAO ESTA NO AR: %s' % i['por_que_fora_do_ar'])
    if limite and len(fila) > limite:
        print('')
        print('  ... e mais %d. Use --pendentes --quantos 0 para a fila inteira.' % (len(fila) - limite))

    # O FIM DA FILA E DITO MESMO QUANDO A JANELA CORTA, porque e justamente la
    # que moram os que o ar nao serve: quem le 20 linhas de uma fila de 84 nao
    # saberia que eles existem.
    fora = fora_da_oferta
    if fora:
        print('')
        print('  OS %d PUBLICADO(S) QUE O AR NAO SERVE, FORA DA FILA por desenho (item 3 do '
              'despacho de 11/12/2026): nenhum leitor pode clicar neles, entao eles NAO sao '
              'leitura devida — e nao entram no denominador do teste de vida.' % len(fora))
        for i in fora:
            print('   . %-13s %-12s %s' % (i['item_id'], i['consulta'], i['por_que_fora_do_ar']))

    # A QUARENTENA, E ELA VEM DEPOIS DE PROPOSITO — e fila de releitura, nao de
    # primeira leitura, e nao disputa a janela do navegador com quem esta no ar.
    # Mas ela VEM, porque antes de 10/12/2026 a receita da ronda nomeava so o
    # comando acima e ninguem a abria: tres fichas, a mais velha de 29 dias,
    # nenhuma nunca relida, e os unicos dois que esta ilha ja releu estavam VIVOS
    # os dois.
    quarentena, intervalo, de_onde = fila_da_quarentena(banco)
    print('')
    if not quarentena:
        print('  A QUARENTENA ESTA VAZIA: zero anuncio aposentado neste banco.')
        return 0
    devidos = [i for i in quarentena if i['devido']]
    print('  A QUARENTENA — %d ficha(s), FORA da conta dos publicados por construcao.'
          % len(quarentena))
    if intervalo is None:
        print('    CADENCIA NAO SABIDA (%s), entao as %d saem como DEVIDAS: nao sabido nao '
              'desce ninguem na fila.' % (de_onde, len(quarentena)))
    else:
        print('    Cadencia da 30.9: %d dia(s), lida de %s. DEVIDAS hoje: %d de %d.'
              % (intervalo, de_onde, len(devidos), len(quarentena)))
    print('    Abra a `url_produto` CRUA abaixo. A prosa da quarentena guarda um link')
    print('    ENCURTADO, que e link de afiliado, e a 25.4 proibe abrir por ele.')
    print('    O veredito e do navegador do Raphael (a ficha da Shopee vem vazia desta')
    print('    nuvem, medido em tres portas) e a volta e por ferramenta, nunca a mao:')
    print('    aplicar-volta-da-quarentena.py (25.11).')
    for i in quarentena:
        if i['denuncia']:
            print('   ! %s' % i['denuncia'])
            continue
        marca = 'DEVIDA' if i['devido'] else 'ainda nao devida'
        print('   . %-13s %-12s aposentado em %s (%d dia(s)) pela causa %r — %s'
              % (i['item_id'], i['consulta'], i['aposentado_em'], i['dias'], i['causa'], marca))
        print('       %s' % i['url_produto'])
        c = i.get('catalogo')
        if not c:
            print('       CATALOGO DA CHAVE: NAO SABIDO — a ultima coleta deste bloco e '
                  'anterior ao campo que grava isto. Rode coletar-por-consulta.py --gravar.')
        elif c.get('devolvido'):
            print('       CATALOGO DA CHAVE: DEVOLVEU em %s, pela chave %r (degrau %s)%s. '
                  'Esta e ficha que vale o clique: anuncio fora do catalogo nao rende link '
                  'nem vivo (25.8).'
                  % (c.get('medido_em'), c.get('chave'), c.get('degrau'),
                     (' por R$ %s' % c.get('preco_no_catalogo')) if c.get('preco_no_catalogo')
                     else ''))
        else:
            print('       CATALOGO DA CHAVE: NAO devolveu em %s (chave %r). Isto e sobre o '
                  'catalogo DESTA CHAVE e nao sobre a vida do anuncio — a rota por item id '
                  'pode acha-lo fora da janela da chave.'
                  % (c.get('medido_em'), c.get('chave')))
        if i.get('causa_desmentida'):
            print('       A CAUSA GRAVADA ESTA DESMENTIDA PELA MEDICAO: a loja anuncia este '
                  'item, logo %r e falso. A causa original NAO se apaga (25.4-b.3); o que '
                  'esta linha diz e que a ULTIMA medicao a contradiz.' % i['causa'])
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
    c = contar(banco, vitrine)
    diz(c['publicados'] == 4, 'publicados tinha de contar so os que SERVEM: %r' % (c,))
    diz(c['com_leitura'] == 3, 'com_leitura tinha de contar as tres leituras: %r' % (c,))
    diz(c['com_veredito'] == 2,
        'com_veredito tinha de EXCLUIR o sem_veredito_captcha: %r' % (c,))
    fila, _, _fora = fila_de_leitura(banco, vitrine)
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

    # 5-b. O AR SERVE QUANTOS? — item 3 do despacho de 09/12/2026, e o mundo
    #      fabricado aqui e o MEDIDO naquele dia, em miniatura: um publicado que
    #      a loja repetiu (`repetido_por`) e um publicado de consulta que nao
    #      virou pagina pelo piso da 30.2. Os dois TEM de ir para o fim da fila
    #      INTEIRA, com a causa ao lado — nao para o fim do proprio degrau, que
    #      foi o defeito da primeira escrita desta regra (os dois sairam em 66 e
    #      67 de 84, na frente de 17 que o leitor PODE clicar).
    banco_ar = {'consultas': [
        {'id': 'patinete-eletrico', 'anuncios': [
            dict(base, item_id=20, serve=True),                                    # nunca lido, no ar
            dict(base, item_id=21, serve=True, vida_lida_em='2026-12-01',
                 vida_veredito='vivo'),                                            # lido, no ar
            dict(base, item_id=22, serve=True,                                     # repetido: FORA do ar
                 repetido_por={'causa': 'mesma_oferta_repetida_pela_loja', 'mesmo_que': 21}),
        ]},
        {'id': 'moto-eletrica', 'anuncios': [
            dict(base, item_id=23, serve=True),                                    # consulta sem pagina
        ]},
    ]}
    vitrine_ar = {'piso_da_30_2': 3,
                  'paginas': [{'cartoes': [{'item_id': 20}], 'linhas': [{'item_id': 21}]}],
                  'nao_nasceram': [{'id': 'moto-eletrica',
                                    'causa': 'menos de 3 anuncios que servem COM link e preco: 1'}]}
    c_ar = contar(banco_ar, vitrine_ar)
    diz(c_ar['publicados'] == 4 and c_ar['no_ar'] == 2,
        'a conta tinha de dizer 4 publicados e 2 no AR: %r' % (c_ar,))
    fila_ar, _, fora_ar = fila_de_leitura(banco_ar, vitrine_ar)
    ids_ar = [i['item_id'] for i in fila_ar]
    ids_fora = [i['item_id'] for i in fora_ar]
    diz(ids_ar == [20, 21],
        'a fila OFERECIDA tinha de ser SO os dois que o ar serve, cada um na ordem do seu '
        'degrau: %r' % (ids_ar,))
    # ITEM 3 DO DESPACHO DE 11/12/2026: ate 11/12 estes dois iam para o FIM da
    # fila e a afirmacao de 09/12 cobrava exatamente isso. "Fim da fila" ainda e
    # oferecer, e quem a consome por programa recebia leitura que a tela nao
    # serve. Agora eles saem da fila e vem numa lista SEPARADA, com a causa.
    diz(set(ids_fora) == {22, 23},
        'os DOIS que o ar nao serve tinham de sair da fila e vir na lista separada: %r'
        % (ids_fora,))
    diz(all(i not in ids_ar for i in (22, 23)),
        'a fila OFERECIDA nao pode trazer ficha que nenhum leitor pode clicar: %r' % (ids_ar,))
    por_id = {i['item_id']: i for i in fila_ar + fora_ar}
    diz(por_id[22]['o_ar_serve'] is False and 'repetido_por' in (por_id[22]['por_que_fora_do_ar'] or ''),
        'o repetido tinha de sair com a causa `repetido_por` e o item irmao nomeados')
    diz(por_id[23]['o_ar_serve'] is False
        and 'piso da 30.2' in (por_id[23]['por_que_fora_do_ar'] or ''),
        'o de consulta sem pagina tinha de sair com o piso da 30.2 nomeado')
    diz(por_id[20]['o_ar_serve'] is True and por_id[20]['por_que_fora_do_ar'] is None,
        'quem esta no ar nao carrega causa de ausencia: causa so existe para quem falta')

    # A REGUA VELHA AO LADO DA NOVA, E AS DUAS DISCORDAM (20.8): a velha e "conta
    # os publicados", e ela mandaria testar a vida dos dois que ninguem clica.
    diz(c_ar['publicados'] == 4 and c_ar['no_ar'] == 2 and len(ids_ar) == 2,
        'a regua velha ("4 publicados, todos na fila") discorda da nova ("2 oferecidos, 2 na '
        'lista separada"): sem isso o autoteste nao mede conserto nenhum')
    # OS TRES NUMEROS DO ITEM 3, no mundo fabricado: 4 publicados, 1 repetido
    # pela propria loja, denominador 2 — porque o outro que o ar nao serve esta
    # fora pelo piso da 30.2, que e causa diferente e sai nomeada a parte.
    diz(c_ar['repetidos'] == [22],
        'a conta tinha de NOMEAR o repetido pela propria loja: %r' % (c_ar,))
    diz(c_ar['denominador'] == 2,
        'o DENOMINADOR do teste de vida e o que a tela oferece (2), nunca os publicados (4): %r'
        % (c_ar,))

    # 5-c. SEM VITRINE, `no_ar` E NAO SABIDO — e nao sabido nao desce ninguem.
    diz(servidos_pelo_ar({'paginas': []}) == set(),
        'vitrine vazia serve conjunto VAZIO (nao `None`): vazia e uma resposta, ilegivel e outra')
    c_sem = contar(banco_ar, {})
    diz(c_sem['no_ar'] == 0,
        'vitrine vazia conta 0 no ar — e quem imprime diz 0 de 4, nunca aprova por omissao')
    # E O DENOMINADOR COM VITRINE VAZIA MEDE DE ONDE VEM CADA CAUSA: o repetido
    # sai (a causa mora no PROPRIO anuncio, `repetido_por`, e sobrevive a vitrine
    # ilegivel); o do piso da 30.2 VOLTA ao denominador, porque sem vitrine a
    # causa dele nao existe e a ausencia vira denuncia. 4 - 1 = 3, e nao 2 nem 0.
    c_vazia = contar(banco_ar, {'paginas': []})
    diz(c_vazia['denominador'] == 3 and c_vazia['repetidos'] == [22],
        'com vitrine vazia so o repetido sai do denominador (a causa dele e do anuncio); o do '
        'piso volta, porque sem vitrine a ausencia dele e DENUNCIA: %r' % (c_vazia,))
    fila_sem, _, _fora_sem = fila_de_leitura(banco_ar, {'paginas': []})
    diz([i['item_id'] for i in fila_sem][:1] == [20],
        'com vitrine vazia TODOS caem no mesmo lado e a ordem volta a ser a do degrau: %r'
        % ([i['item_id'] for i in fila_sem],))

    # 6. O CAMINHO QUE GRAVA, RODADO DE VERDADE — a licao da irma de 25/11/2026,
    #    em que o autoteste aprovava 81 afirmacoes e o unico caminho que gravava
    #    morria em `TypeError`. Aqui a ferramenta e chamada como a ronda a chama,
    #    por linha de comando, com `--gravar`, contra um banco FABRICADO num
    #    arquivo temporario — e o portao LE o que ficou gravado.
    import subprocess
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

    # 9. A QUARENTENA ENTRA NA FILA — metade GERAL do despacho de 02/12/2026.
    #    O mundo e fabricado para que o portao prove o ramo em vez de esperar que
    #    o banco de verdade tenha uma linha torta no dia certo.
    ENCURTADO = 'https://s.shopee.com.br/9zzNAOABRIR'
    linha_velha = ('APOSENTADO EM 2026-11-10 — item 777 da loja 888 — Patinete de mentira — '
                   'R$ 100,00, preco de 2026-11-01, degrau 1 da escada de chaves, encurtado '
                   '%s, loja "LOJA" — CAUSA (esgotado): a ficha serve a palavra Esgotado '
                   'colada ao titulo || ULTIMA MEDICAO: fabricada pelo portao' % ENCURTADO)
    linha_nova = ('APOSENTADO EM 2026-12-08 — item 999 da loja 111 — Outro de mentira — '
                  'R$ 200,00, preco de 2026-12-01, degrau 1 da escada de chaves, encurtado '
                  '%s, loja "LOJA" — CAUSA (produto-nao-existe): a ficha devolve "O produto '
                  'nao existe" || ULTIMA MEDICAO: fabricada pelo portao' % ENCURTADO)
    torta = 'APOSENTADO: o item sumiu (prosa escrita a mao, fora do formato fechado)'
    banco_q = {'consultas': [
        {'id': 'patinete-eletrico', 'anuncios': [dict(base, item_id=10, serve=True)],
         'anuncios_aposentados': [linha_nova, linha_velha, torta]},
    ]}

    q, intervalo, de_onde = fila_da_quarentena(banco_q, em='2026-12-10', intervalo=18)
    diz(len(q) == 3, 'a fila da quarentena tinha de trazer as TRES linhas: %r' % (len(q),))
    lidas = [i for i in q if not i['denuncia']]
    diz([i['item_id'] for i in lidas] == [777, 999],
        'a ordem das LIDAS tinha de ser da mais ANTIGA para a mais nova: %r'
        % ([i['item_id'] for i in lidas],))
    diz(q[0]['denuncia'] is not None,
        'a linha DENUNCIADA vem primeiro, em grupo proprio: ela e defeito do banco e nao '
        'cadencia de leitura, e sem data ela nao pode disputar a ordem por idade')
    velha = lidas[0]
    diz(velha['dias'] == 30 and velha['devido'] is True,
        'a de 2026-11-10 lida em 2026-12-10 tinha de ter 30 dias e ser DEVIDA: %r' % (velha,))
    diz(velha['causa'] == 'esgotado' and velha['shop_id'] == 888,
        'a causa e a loja saem do PADRAO_APOSENTADO do coletor: %r' % (velha,))
    diz(velha['url_produto'] == 'https://shopee.com.br/product/888/777',
        'a url tinha de ser a CRUA, derivada do par (loja, item): %r' % (velha['url_produto'],))
    # A TRAVA QUE IMPORTA MAIS QUE A URL ESTAR CERTA: o encurtado da prosa e LINK
    # DE AFILIADO, e a 25.4 proibe abrir a ficha por ele. Fila que o carregasse
    # convidaria a ronda a quebrar a 25.4 em toda passada.
    diz(all(ENCURTADO not in (i.get('url_produto') or '') for i in q),
        'NENHUM item da fila podia carregar o link ENCURTADO (25.4)')
    nova = [i for i in q if i['item_id'] == 999][0]
    diz(nova['dias'] == 2 and nova['devido'] is False,
        'a de 2 dias NAO podia ser devida com cadencia de 18: %r' % (nova,))
    denunciada = [i for i in q if i['denuncia']]
    diz(len(denunciada) == 1 and denunciada[0]['item_id'] is None,
        'a linha fora do formato tinha de ser DENUNCIADA, nao lida: %r' % (denunciada,))
    diz(denunciada[0]['devido'] is True,
        'linha torta entra na fila mesmo assim: quem nao casa com o padrao e justamente '
        'quem ninguem mais vai olhar')

    # A DISCORDANCIA QUE PROVA O CONSERTO (20.8): a regua VELHA — "a fila do teste
    # de vida sao os publicados" — nao ve nenhuma das tres, e a nova ve as tres.
    # Autoteste em que as duas concordam nao mede conserto nenhum.
    fila_velha, _, _fora_velha = fila_de_leitura(banco_q, {'paginas': []})
    ids_velha = {i['item_id'] for i in fila_velha}
    diz(777 not in ids_velha and 999 not in ids_velha,
        'a regua velha NAO podia ver a quarentena — se vir, este conserto nao e sobre nada')
    diz(len(fila_velha) == 1,
        'a fila dos publicados tinha de seguir com UM: a quarentena nao entra nela')

    # E A QUARENTENA NAO MOVE A CONTA DOS PUBLICADOS, nos dois sentidos.
    c_sem = contar({'consultas': [{'id': 'patinete-eletrico',
                                   'anuncios': [dict(base, item_id=10, serve=True)]}]},
                   {'paginas': []})
    c_com = contar(banco_q, {'paginas': []})
    diz(c_sem['publicados'] == c_com['publicados'] == 1,
        'a quarentena nao podia mexer em `publicados`: %r vs %r' % (c_sem, c_com))

    # A CADENCIA E LIDA DO DADO DE VERDADE, nunca digitada aqui.
    dias_reais, onde_reais = intervalo_de_releitura_da_30_9()
    diz(dias_reais == 18,
        'o intervalo da 30.9 desta ilha tinha de sair do criterio pre-registrado da '
        'scooter (2026-11-23 -> 2026-12-11 = 18 dias): %r (%s)' % (dias_reais, onde_reais))
    diz('scooter-eletrica' in (onde_reais or ''),
        'a procedencia do intervalo tinha de nomear de onde ele saiu: %r' % (onde_reais,))
    # AUSENCIA E NAO SABIDO, e nao sabido nao desce ninguem na fila.
    with tempfile.TemporaryDirectory() as tmp:
        vazio = os.path.join(tmp, 'consultas.json')
        with open(vazio, 'w', encoding='utf-8') as f:
            json.dump({'consultas': [{'id': 'x'}]}, f)
        d_none, por_que = intervalo_de_releitura_da_30_9(vazio)
        diz(d_none is None and 'criterio_da_proxima_remedicao' in por_que,
            'sem criterio no dado, o intervalo tinha de sair NAO SABIDO com a causa: %r'
            % (por_que,))
    # A ULTIMA LEITURA DE CATALOGO DA FICHA DE QUARENTENA (10/12/2026), e o que
    # este ramo prova e a DISCORDANCIA entre tres mundos que antes eram um
    # silencio so (20.8): campo ausente, `devolvido: False` e `devolvido: True`.
    sem_campo, _i, _d = fila_da_quarentena(banco_q, em='2026-12-10', intervalo=18)
    diz(all(i.get('catalogo') is None for i in sem_campo),
        'bloco SEM `quarentena_no_catalogo` tinha de sair NAO SABIDO, nunca "nao devolveu"')
    diz(not any(i.get('causa_desmentida') for i in sem_campo),
        'sem leitura de catalogo nenhuma causa pode ser declarada desmentida')
    banco_cat = {'consultas': [dict(banco_q['consultas'][0], quarentena_no_catalogo={
        '999': {'devolvido': True, 'medido_em': '2026-12-10', 'chave': 'k', 'degrau': 1,
                'preco_no_catalogo': '1599.99'},
        '777': {'devolvido': False, 'medido_em': '2026-12-10', 'chave': 'k', 'degrau': 1},
    })]}
    q_cat, _i, _d = fila_da_quarentena(banco_cat, em='2026-12-10', intervalo=18)
    por_id = {i['item_id']: i for i in q_cat if i['item_id']}
    diz(por_id[999]['catalogo']['devolvido'] is True
        and por_id[777]['catalogo']['devolvido'] is False,
        'a leitura de catalogo tinha de chegar por item_id, cada ficha com a sua: %r'
        % ({k: (v.get('catalogo') or {}).get('devolvido') for k, v in por_id.items()},))
    # E A CAUSA SO SE DECLARA DESMENTIDA ONDE A MEDICAO ALCANCA A CAUSA: o
    # catalogo desmente `produto-nao-existe` (produto que a loja anuncia existe) e
    # NAO alcanca `esgotado`, porque esta rota nao traz estoque.
    diz(por_id[999]['causa_desmentida'] is True,
        'devolvido pela chave + causa `produto-nao-existe` tinha de sair DESMENTIDA')
    banco_esg = {'consultas': [dict(banco_q['consultas'][0], quarentena_no_catalogo={
        '777': {'devolvido': True, 'medido_em': '2026-12-10', 'chave': 'k', 'degrau': 1},
    })]}
    q_esg, _i, _d = fila_da_quarentena(banco_esg, em='2026-12-10', intervalo=18)
    esg = {i['item_id']: i for i in q_esg if i['item_id']}[777]
    diz(esg['catalogo']['devolvido'] is True and esg['causa_desmentida'] is False,
        'devolvido pela chave com causa `esgotado` NAO pode sair desmentida: catalogo nao '
        'traz estoque, e isso e veredito de ficha pela 25.4: %r' % (esg['causa_desmentida'],))

    q2, intervalo2, _ = fila_da_quarentena(banco_q, em='2026-12-10', intervalo=None)
    if intervalo2 is None:
        diz(all(i['devido'] for i in q2),
            'cadencia NAO SABIDA tinha de deixar todas DEVIDAS, nunca nenhuma')
    else:
        diz(intervalo2 == 18, 'a cadencia do arquivo de verdade tinha de ser 18: %r' % intervalo2)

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
