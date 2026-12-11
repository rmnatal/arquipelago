#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
QUAL GRANDEZA DA FICHA E "O PRECO" — O PORTAO DA CLASSE DA DIVERGENCIA
(item 4 do despacho da ronda de 11/12/2026, sem rede)

    python3 ferramentas/teste-grandeza-do-preco.py
    python3 ferramentas/teste-grandeza-do-preco.py --conferir   # idem

O DEFEITO MEDIDO QUE PAGA ESTE PORTAO (31.2 exige data e numero)
================================================================
A ficha da Shopee serve DOIS valores: o de TABELA e o DESCONTADO (cupom ou
cartao). Medido pela ronda de 11/12/2026 em 22 fichas: o banco casa com o de
TABELA em 22 de 22, e o par registrado daquela passada e o item `58270189618`,
tabela R$ 14.699,00 contra R$ 14.049,00 descontado — R$ 650,00 de diferenca,
-4,42%.

**O QUE ISSO CUSTARIA SEM REGUA ESCRITA:** um coletor que um dia leia o
DESCONTADO produz -4,42%, que cai entre o aviso (5%) e o teto (10%) do
`conferir-divergencia-de-preco.py` — e sem a classe, esse numero se chama "o
preco andou". O preco nao andou: mudou a grandeza. E a Fundacao remedia o banco
(recoleta) quando o conserto era no LEITOR.

E A OUTRA PONTA, que e o motivo de serem TRES classes e nao duas: o despacho de
09/12/2026 nomeou 5 fichas em 17 divergindo em EXATAMENTE um centavo, nos dois
sentidos, em quatro lojas — estao em `dados/preco-na-ficha-2026-12-09.json`. Um
centavo nao e tabela contra descontado (essa diferenca e de R$ 650,00): e o
`priceMin` da Open API contra o valor impresso na ficha, a MESMA grandeza por
dois instrumentos. Chamar um centavo de "grandeza diferente" seria trocar um nome
errado por outro.

QUANTOS MUNDOS ESTE PORTAO TEM, E POR QUE NAO SAO 22 — DITO PORQUE A AUSENCIA SE DIZ (20.8)
===========================================================================================
O item 4 do despacho pede "um portao de bancada com as 22 leituras desta ronda
como mundo fabricado (os dois valores de cada ficha, o de tabela e o
descontado)". **Os dois valores de cada ficha nao existem no repositorio.** A
ronda de 11/12 registrou os 22 `item_id` e o veredito de vida de cada um, e do
PRECO registrou a afirmacao "casou no centavo em 22 de 22" mais UM par completo,
o do `58270189618`. Os outros 21 valores descontados foram vistos no navegador e
nao foram escritos.

Entao este portao fabrica os mundos que o dado SUSTENTA — 1 par de tabela e
descontado, mais as 5 leituras de um centavo e a divergencia de verdade de 09/12
— e NAO finge ter 22. Inventar 21 pares de preco para encher um portao seria
exatamente o numero digitado que esta fabrica mais paga. O que falta esta
reescrito no despacho pela 18.3: quem medir ficha nesta ilha grava os DOIS
valores, e no dia em que houver 22 pares este portao os le do arquivo.
"""
import importlib.util
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
ILHA = os.path.dirname(AQUI)


def _modulo(nome, caminho):
    spec = importlib.util.spec_from_file_location(nome, caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# O PAR COMPLETO QUE A RONDA DE 11/12/2026 REGISTROU — tabela, descontado e o que
# o banco carrega. Unico par dos 22 com os dois valores escritos.
PAR_DE_11_12 = {
    'item_id': 58270189618,
    'consulta': 'moto-eletrica',
    'tabela': 14699.00,
    'descontado': 14049.00,
    'banco': 14699.00,
    'de_onde': ('despacho da ronda diaria tecnica de 2026-12-11, no topo do PROMPT.md: '
                '"58270189618 tabela R$ 14.699,00 contra R$ 14.049,00 descontado, com o '
                'banco em R$ 14.699,00"'),
}

ARQUIVO_DE_FICHA = os.path.join(ILHA, 'dados', 'preco-na-ficha-2026-12-09.json')


def main():
    print('PORTAO DA GRANDEZA DO PRECO — RODAMETRIA (sem rede)')
    cd = _modulo('rodametria_divergencia',
                 os.path.join(AQUI, 'conferir-divergencia-de-preco.py'))
    afirmacoes = 0
    falhas = []

    def diz(cond, msg):
        nonlocal afirmacoes
        afirmacoes += 1
        if not cond:
            falhas.append(msg)

    # 1. A DECLARACAO EXISTE E VEM DO DONO (20.7), nunca reescrita aqui.
    diz(cd.GRANDEZA_DO_PRECO is not None,
        'o portao de divergencia nao declara a grandeza do preco: %s' % cd._POR_QUE_SEM_GRANDEZA)
    diz(cd.GRANDEZA_DO_PRECO == 'ficha-sem-cupom-outros-metodos-de-pagamento',
        'a grandeza declarada mudou sem este portao saber: %r' % (cd.GRANDEZA_DO_PRECO,))
    diz(bool(cd.PROCEDENCIA_DA_GRANDEZA) and 'priceMax' in (cd.PROCEDENCIA_DA_GRANDEZA or ''),
        'a procedencia da grandeza tem de dizer em palavras o que NAO e o preco (priceMax, Pix)')
    # e ela nao pode ser uma SEGUNDA copia: o texto e o mesmo objeto do dono
    dono = _modulo('rodametria_coletor', os.path.join(AQUI, 'coletar-por-consulta.py'))
    diz(cd.GRANDEZA_DO_PRECO == dono.GRANDEZA_DO_PRECO_PUBLICAVEL
        and cd.PROCEDENCIA_DA_GRANDEZA == dono.PROCEDENCIA_DO_PRECO_PUBLICAVEL,
        'a grandeza do portao de divergencia divergiu da do DONO — duas copias da mesma '
        'declaracao e a 20.7')
    print('  . a grandeza vem do dono e e %r' % cd.GRANDEZA_DO_PRECO)

    # 2. O MUNDO DE 11/12: quem compara com o DESCONTADO nao pode ouvir "preco andou".
    p = PAR_DE_11_12
    classe = cd.classe_da_divergencia(p['banco'], p['descontado'], p['descontado'])
    diz(classe == cd.GRANDEZA_DIFERENTE,
        'ler o DESCONTADO da ficha tinha de sair como %r e saiu %r — "preco andou" manda a '
        'Fundacao recolher o banco quando o conserto e no leitor'
        % (cd.GRANDEZA_DIFERENTE, classe))
    # E AQUI O MUNDO MEDIDO E PIOR DO QUE A PRIMEIRA ESCRITA DESTE PORTAO SUPOS,
    # e isto fica registrado porque e o numero que decide o valor da classe.
    # Esta afirmacao nasceu as 17h1xZ de 11/12 cobrando que o par caisse ENTRE o
    # aviso (5%) e o teto (10%) — "classificacao errada cara em vez de
    # academica". Medido: -4,42%, portanto ABAIXO do aviso. Logo a regua de
    # percentual deste portao nao reprova e nem AVISA: ela sai `ok` e fica
    # CALADA. Ler a grandeza errada numa ficha de R$ 14.699,00 nao acende luz
    # nenhuma, e e por isso que a classe tem de existir — o percentual nao
    # alcanca este defeito em nenhum dos dois lados.
    d = cd.divergencia(p['banco'], p['descontado'])
    veredito_do_percentual = cd.julgar(
        [{'item_id': p['item_id'], 'preco_banco': p['banco'],
          'preco_loja': p['descontado']}])['linhas'][0]['veredito']
    diz(abs(d) < cd.AVISO_DIVERGENCIA and veredito_do_percentual == 'ok',
        'o par de 11/12 deu %.2f%%, e a regua de percentual tinha de sair `ok` e CALADA '
        '(deu %r) — e essa e a razao de a classe existir' % (d, veredito_do_percentual))
    print('  . o par de 11/12 (%s): tabela %.2f x descontado %.2f = %.2f%%, classe %s'
          % (p['item_id'], p['tabela'], p['descontado'], d, classe))

    # 3. E COMPARAR COM A GRANDEZA CERTA NAO ACUSA NADA.
    diz(cd.classe_da_divergencia(p['banco'], p['tabela'], p['descontado']) is None,
        'comparar com o valor de TABELA tinha de nao acusar classe nenhuma: o banco casa com ela')

    # 4. AS 5 LEITURAS DE UM CENTAVO DE 09/12 — e elas vem do ARQUIVO, nunca
    #    digitadas aqui. Um centavo e RUIDO DO ESPELHO, nao grandeza diferente.
    with open(ARQUIVO_DE_FICHA, encoding='utf-8') as f:
        ficha = json.load(f)
    leituras = ficha.get('leituras') or []
    diz(len(leituras) == 6,
        'o arquivo de ficha de 09/12 tinha de trazer 6 leituras (5 de um centavo + 1 '
        'divergencia de verdade) e trouxe %d' % len(leituras))
    de_um_centavo = 0
    for l in leituras:
        obs = l.get('observacao') or ''
        if 'um centavo' not in obs:
            continue
        de_um_centavo += 1
        # o preco do banco sai da propria observacao, que o traz entre parenteses
        banco = float(obs.split('(')[-1].rstrip(')'))
        c = cd.classe_da_divergencia(banco, l['preco_na_ficha'], None)
        diz(c == cd.RUIDO_DO_ESPELHO,
            'o item %s difere em um centavo (banco %.2f x ficha %.2f) e tinha de sair como %r; '
            'saiu %r — um centavo nao e "o preco andou" nem "grandeza diferente"'
            % (l['item_id'], banco, l['preco_na_ficha'], cd.RUIDO_DO_ESPELHO, c))
    diz(de_um_centavo == 5,
        'o arquivo tinha de trazer as 5 leituras de um centavo do despacho de 09/12 e trouxe %d'
        % de_um_centavo)
    print('  . as %d leituras de um centavo de 09/12 saem como %r, lidas do arquivo'
          % (de_um_centavo, cd.RUIDO_DO_ESPELHO))

    # 5. A DIVERGENCIA DE VERDADE DE 09/12 CONTINUA SENDO "O PRECO ANDOU" — sem
    #    isto o conserto teria apagado o alarme que importa.
    verdade = [l for l in leituras if 'divergencia de verdade' in (l.get('observacao') or '')]
    diz(len(verdade) == 1, 'o arquivo tinha de trazer a divergencia de verdade de 09/12')
    if verdade:
        c = cd.classe_da_divergencia(1799.00, verdade[0]['preco_na_ficha'], None)
        diz(c == cd.PRECO_ANDOU,
            'a divergencia de -0,84%% de 09/12 (banco 1799,00 x ficha %.2f) tinha de seguir '
            'como %r e saiu %r' % (verdade[0]['preco_na_ficha'], cd.PRECO_ANDOU, c))
        print('  . a divergencia de verdade de 09/12 segue como %r' % cd.PRECO_ANDOU)

    # 6. O MUNDO QUE NAO SE MEDE SAI COMO NAO SABIDO, nunca como "casou" (20.8).
    diz(cd.classe_da_divergencia(2299.00, None, None) is None
        and cd.classe_da_divergencia(None, 2299.00, None) is None,
        'preco ausente tinha de sair sem classe: ausencia nao e "casou"')
    diz(cd.classe_da_divergencia(2299.00, 2299.00, 2000.00) is None,
        'preco que CASA nao carrega classe nenhuma, nem quando ha um descontado na mao')

    # 7. E A REGUA VELHA AO LADO DA NOVA (20.8). A velha e a UNICA que este
    #    arquivo tinha: o percentual contra teto e aviso. No par de 11/12 ela
    #    diz `ok` — ou seja, nao diz nada —, e a nova diz `comparou grandeza
    #    diferente`. A discordancia nao e de nome: e silencio contra nome.
    diz(veredito_do_percentual == 'ok' and classe == cd.GRANDEZA_DIFERENTE,
        'a regua VELHA (percentual) tinha de ficar CALADA (`ok`) onde a nova NOMEIA a causa — '
        'se as duas concordam, este portao nao mede conserto nenhum')
    print('  . a regua velha (percentual) diz %r — silencio — e a nova diz %r: elas discordam'
          % (veredito_do_percentual, classe))

    print('')
    print('  OS MUNDOS DESTE PORTAO SAO 7, E NAO 22 — dito de proposito: dos 22 pares da ronda')
    print('  de 11/12 so UM esta registrado com os dois valores. Ausencia DITA (20.8); o que')
    print('  falta esta no despacho pela 18.3.')
    print('')
    for f_ in falhas:
        print('FALHA: %s' % f_)
    print('%d afirmacao(oes), %d falha(s).' % (afirmacoes, len(falhas)))
    print('APROVADO' if not falhas else 'REPROVADO')
    return 1 if falhas else 0


if __name__ == '__main__':
    sys.exit(main())
