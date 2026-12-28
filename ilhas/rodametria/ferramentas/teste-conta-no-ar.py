#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A CONTA DA PRESTACAO DE CONTAS, MEDIDA NA TRAVESSIA ATE A TELA (sem rede).

    python3 ferramentas/teste-conta-no-ar.py

POR QUE ELE EXISTE, COM URL E DATA (31.2)
=========================================
Item 3 do despacho da ronda tecnica de 28/12/2026, aberto sobre
`https://rodametria.com.br/veiculos/patinete-eletrico/`. O despacho dizia que a
frase prestava contas de `60 - 7` e a tabela servia 51, com as duas que faltam
nomeadas no banco (`ofertas_aposentadas_nesta_coleta: 1` e
`ofertas_repetidas_pela_loja: 1`).

**MEDIDO NO AR AS 16h3xZ DE 28/12/2026, ANTES DE QUALQUER CONSERTO: A CONTA
FECHAVA, E FECHAVA NAS TRES.** O paragrafo `rdm-recusas` daquela pagina serve
QUATRO oracoes, nao uma, e as duas do meio sao exatamente as que faltavam na
leitura do despacho — *"Mais uma a busca devolveu nesta leitura e nao entrou"* e
*"E uma ficou de fora porque e a mesma oferta que a propria loja anuncia duas
vezes"*. Logo `60 - 7 - 1 - 1 = 51`, contra 51 linhas de dado no `<tbody>`. As
irmas idem: 60 - 25 = 35 contra 35, e 60 - 57 = 3 contra 3. **3 de 3, nao 2 de
3**, e o que o despacho mediu foi a frase cortada na primeira oracao — a familia
que a 20.8 nomeia, *o instrumento responde e a resposta nao e sobre o que se
perguntou*.

ENTAO O QUE ESTE PORTAO CONSERTA, SE NAO HAVIA DEFEITO NA TELA
==============================================================
O VAO QUE A PROPRIA MEDICAO ACHOU, e ele e real: a segunda metade do `pronto
quando` daquele item pede a regua *"para as tres paginas de uma vez"* e *"contada
no HTML no ar"*, e nada media isso.

`teste-conta-da-prestacao.php` cobra esta soma desde 09/12/2026 e cobra bem —
mas contra `numeros['n']`, que e o campo do REPOSITORIO. Entre o campo e a
tabela ha o render, e **pagina que servisse um numero de linhas diferente do seu
proprio `n` passaria nos dois portoes**. Esta bancada cobra as funcoes puras que
fecham esse vao, e `conferir-produto-no-ar.py` as aplica a TODA pagina de
vitrine do sitemap — a 32.5-b com todas as letras, *"regua que nao varre todas
certifica a pagina que o autor abriu"*.

A REGUA VELHA ESTA AQUI DE PROPOSITO, e so aqui: ela e a subtracao que o
despacho fez (`lidas - recusadas` contra as linhas) e existe para UMA coisa —
provar que a nova DISCORDA dela no mundo que foi medido. Portao que nao mostra a
discordancia nao prova que o conserto conserta.
"""

import importlib.util
import io
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))

falhas = []
notas = []
contador = [0]


def afirma(cond, msg):
    contador[0] += 1
    if not cond:
        falhas.append(msg)
    return cond


def nota(msg):
    notas.append(msg)


def portao():
    """Carrega o portao de ar SO para usar as funcoes puras dele (20.7)."""
    caminho = os.path.join(AQUI, 'conferir-produto-no-ar.py')
    spec = importlib.util.spec_from_file_location('conferir_produto_no_ar', caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def regua_velha(numeros, linhas_servidas):
    """A SUBTRACAO DO DESPACHO DE 28/12/2026, reescrita aqui e SO aqui.

    `lidas - recusadas` contra as linhas da tabela, ignorando as duas oracoes do
    meio. Era literalmente a conta que acusou a pagina certa. Devolve True
    quando ela aprova.
    """
    if numeros.get('lidas') is None or linhas_servidas is None:
        return False
    return numeros['lidas'] - numeros['recusadas'] == linhas_servidas


TABELA = ('<table class="rdm-tabela"><thead><tr><th>a</th></tr></thead>'
          '<tbody>%s</tbody></table>')


def tabela_com(n):
    return TABELA % ('<tr><td>x</td></tr>' * n)


def frase(lidas, recusadas, desta=0, repetidas=0):
    """O PORTUGUES QUE A PAGINA SERVE, montado como `rdm_produto_recusas_html`
    o monta: a primeira oracao sempre, as duas do meio so quando ha numero."""
    t = ('A mesma busca devolveu %d ofertas, e %d ficaram de fora: %d outra '
         'família de produto. Elas não estão na tabela porque não são o produto '
         'desta página.' % (lidas, recusadas, recusadas))
    if desta == 1:
        t += (' Mais uma a busca devolveu nesta leitura e não entrou: ela já '
              'estava fora da lista porque não vende.')
    elif desta > 1:
        t += (' Mais %d a busca devolveu nesta leitura e não entraram: elas já '
              'estavam fora da lista porque não vendem.' % desta)
    if repetidas == 1:
        t += (' E uma ficou de fora porque é a mesma oferta que a própria loja '
              'anuncia duas vezes: ficou a mais barata das duas.')
    elif repetidas > 1:
        t += (' E %d ficaram de fora porque são ofertas que a própria loja '
              'anuncia mais de uma vez: de cada uma ficou a mais barata.'
              % repetidas)
    return t


def main():
    m = portao()

    # ---- (A) A LEITURA DO PORTUGUES, ORACAO POR ORACAO ----
    casos = (
        # (lidas, recusadas, desta, repetidas)
        (60, 7, 1, 1),      # o mundo MEDIDO no ar em 28/12/2026
        (60, 25, 0, 0),     # a bicicleta: so a primeira oracao
        (60, 57, 0, 0),     # a moto
        (60, 7, 3, 0),      # plural so na oracao do meio
        (60, 7, 0, 2),      # plural so na da repeticao
        (60, 7, 2, 2),      # as duas no plural
        (60, 0, 0, 0),      # zero recusa
    )
    for lidas, recusadas, desta, repetidas in casos:
        lidos = m.numeros_da_prestacao(frase(lidas, recusadas, desta, repetidas))
        afirma(lidos == {'lidas': lidas, 'recusadas': recusadas,
                         'desta_leitura': desta, 'repetidas': repetidas},
               'a leitura do portugues errou em (%d,%d,%d,%d): devolveu %r'
               % (lidas, recusadas, desta, repetidas, lidos))
    nota('leitura do portugues: %d mundo(s), com singular e plural nas duas '
         'oracoes do meio' % len(casos))

    # A FRASE QUE NAO DIZ OS DOIS PRIMEIROS NUMEROS REPROVA, e nao soma zero:
    # ausente e diferente de medido-e-zero, que e a pedra desta ilha inteira.
    vazio = m.numeros_da_prestacao('Esta pagina nao presta contas de nada.')
    afirma(vazio['lidas'] is None and vazio['recusadas'] is None,
           'frase sem os dois numeros devolveu numero em vez de `None`')
    afirma(m.veredito_da_conta_da_prestacao(vazio, 10) != [],
           'frase sem os dois numeros foi APROVADA: ausente virou zero')

    # ---- (B) A JANELA DE LEITURA, que e a causa do falso positivo de 28/12 ----
    # A frase inteira do mundo medido, cortada onde o despacho a cortou.
    inteira = frase(60, 7, 1, 1)
    cortada = inteira.split('.')[0] + '.'
    afirma(m.veredito_da_conta_da_prestacao(
               m.numeros_da_prestacao(inteira), 51) == [],
           'a frase INTEIRA do mundo medido foi reprovada: a conta dela fecha')
    afirma(m.veredito_da_conta_da_prestacao(
               m.numeros_da_prestacao(cortada), 51) != [],
           'a frase CORTADA na primeira oracao foi aprovada: era 60-7=53 contra '
           '51, e e este corte que fabricou o item 3 de 28/12/2026')
    nota('janela de leitura: a mesma pagina APROVA inteira e REPROVA cortada na '
         'primeira oracao — a prova de que o falso positivo era do instrumento')

    # ---- (C) A DISCORDANCIA COM A REGUA VELHA, no mundo que foi medido ----
    lidos = m.numeros_da_prestacao(inteira)
    afirma(not regua_velha(lidos, 51),
           'a regua velha aprovou o mundo medido: ela tinha de reprova-lo, e e '
           'por isso que ela abriu despacho sobre pagina sa')
    afirma(m.veredito_da_conta_da_prestacao(lidos, 51) == [],
           'a regua nova reprovou o mundo medido')
    nota('as duas reguas DISCORDAM no mundo de 28/12/2026: a velha reprova a '
         'pagina sa e a nova a aprova')

    # ---- (D) O QUE A REGUA NOVA TEM DE REPROVAR ----
    maus = (
        ((60, 7, 1, 1), 50, 'tabela com uma linha a MENOS que a conta'),
        ((60, 7, 1, 1), 52, 'tabela com uma linha a MAIS que a conta'),
        ((60, 7, 0, 0), 51, 'as duas oracoes do meio SUMIRAM e a conta nao fecha'),
        ((60, 7, 1, 1), 53, 'a tabela tem a soma da regua VELHA'),
    )
    for (lidas, recusadas, desta, repetidas), linhas, porque in maus:
        v = m.veredito_da_conta_da_prestacao(
            m.numeros_da_prestacao(frase(lidas, recusadas, desta, repetidas)), linhas)
        afirma(v != [], 'mundo que tinha de reprovar passou (%s)' % porque)
    nota('mundos cobrados: %d, cada um com a falha que ele TEM de produzir'
         % len(maus))

    # ---- (E) A CONTAGEM DE LINHA E DO `<tbody>`, e tabela sem ele diz que nao sabe ----
    for n in (0, 1, 3, 35, 51):
        afirma(m.linhas_de_dado_da_tabela(tabela_com(n)) == n,
               'a contagem de linha de dado errou em %d linha(s): devolveu %s'
               % (n, m.linhas_de_dado_da_tabela(tabela_com(n))))
    # O CABECALHO NAO ENTRA: contar `<tr>` no `<table>` devolveria n+1, que e o
    # numero que parece defeito e nao e. Medido no ar: 52/36/4 contra 51/35/3.
    afirma(tabela_com(51).count('<tr') == 52,
           'o mundo fabricado nao tem o cabecalho que faz a diferenca de um')
    afirma(m.linhas_de_dado_da_tabela(tabela_com(51)) == 51,
           'a contagem do `<tbody>` nao descartou o cabecalho')
    # SEM `<tbody>` ela DIZ QUE NAO SABE, em vez de chutar.
    afirma(m.linhas_de_dado_da_tabela(
               '<table class="rdm-tabela"><tr><td>x</td></tr></table>') is None,
           'tabela sem `<tbody>` devolveu numero: ali o portao nao sabe separar '
           'cabecalho de dado e tem de dizer isso')
    afirma(m.linhas_de_dado_da_tabela('<p>sem tabela nenhuma</p>') is None,
           'pagina sem tabela devolveu numero em vez de `None`')
    afirma(m.veredito_da_conta_da_prestacao(lidos, None) != [],
           'pagina sem tabela foi aprovada: nao ha contra o que fechar')
    nota('contagem de linha: 5 tamanhos, mais o cabecalho descartado e os dois '
         'mundos em que o portao DIZ que nao sabe')

    # ---- (F) A TABELA SERVIDA DAS TRES PAGINAS, SE ESTIVER NO DISCO ----
    # Nao ha rede aqui (31.2: bancada roda sem rede). Quando uma passada guardar
    # o HTML, este bloco o le; sem ele, o portao DIZ que nao mediu o ar em vez de
    # aprovar com cara de completo.
    guardados = 0
    for nome in ('patinete-eletrico', 'bicicleta-eletrica', 'moto-eletrica'):
        caminho = os.path.join(AQUI, '..', 'dados', 'html-no-ar', nome + '.html')
        if not os.path.exists(caminho):
            continue
        guardados += 1
        html = io.open(caminho, encoding='utf-8').read()
        v = m.veredito_da_conta_da_prestacao(
            m.numeros_da_prestacao(m.texto_do_corpo(html)),
            m.linhas_de_dado_da_tabela(html))
        afirma(v == [], '%s: %s' % (nome, '; '.join(v)))
    if guardados:
        nota('HTML guardado: %d pagina(s) conferida(s) do disco' % guardados)
    else:
        nota('HTML guardado: NENHUM no disco — quem quiser a medicao do ar roda '
             '`ferramentas/conferir-produto-no-ar.py`, que aplica estas mesmas '
             'funcoes a TODA pagina de vitrine do sitemap')

    for n in notas:
        print('  . %s' % n)
    print('')
    for f in falhas:
        print('FALHA %s' % f)
    print('')
    print('teste-conta-no-ar: %d afirmacoes, %d falha(s).'
          % (contador[0], len(falhas)))
    print('APROVADO' if not falhas else 'REPROVADO')
    return 1 if falhas else 0


if __name__ == '__main__':
    sys.exit(main())
