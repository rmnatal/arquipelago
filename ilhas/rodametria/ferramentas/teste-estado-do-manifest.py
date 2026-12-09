#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""O `estado` do `manifest.json` E O MESMO que o do `ESTADO.md`? (sem rede)

    python3 ferramentas/teste-estado-do-manifest.py
    python3 ferramentas/teste-estado-do-manifest.py --autoteste

POR QUE ELE EXISTE, E O NUMERO QUE O PAGOU
==========================================
Item 4 do despacho da Sentinela de 09/12/2026 — o unico achado daquele dia que
nao era so desta ilha. A ronda leu os quatro `manifest.json` do Arquipelago
contra o campo que a **secao 2** torna autoritativo, o do `ESTADO.md`, e **tres
dos quatro mentiam**:

    ilha             manifest.json      ESTADO.md      desde
    rodametria       `nascendo`         `viva`         29/10/2026
    robometria       `nascendo`         `viva`         20/09/2026 — 80 DIAS
    aquametria       `fundacao`         `viva`         e `fundacao` nao e um dos
                                                       tres valores da secao 2
    clubedomosaico   `nascendo`         `nascendo`     as duas concordam

**E a parte honesta, que e o que fez o achado ser NORMAL e nao ALTA: nada le esse
campo hoje.** Varrido o repositorio, nenhuma ferramenta e nenhum snippet o
consulta; o Sync le `revisao`, nao `estado`. **Entao ele custa zero hoje e mente
ha 80 dias** — e e por isso que ele vira portao em vez de conserto: o que o
despacho chamou de *"a forma mais paciente do defeito"* e exatamente a que
ninguem acha, porque ninguem olha um campo que ninguem le. **No dia em que
alguem o ler, ele estara errado, e o leitor nao tera como saber.**

A ESCOLHA ENTRE AS DUAS SAIDAS QUE O DESPACHO OFERECE
=====================================================
O despacho deixou a escolha para a Fundacao: *"ou o campo `estado` sai dos quatro
`manifest.json` [...] ou existe um portao que DERIVA o valor do `ESTADO.md` da
propria ilha e REPROVA divergencia"*. **Esta execucao escolheu a segunda**, e as
tres razoes estao escritas no bloco do `estado` em
`ferramentas/atualizar-manifest.py`, que e quem faz o espelho. A curta: aquela
ferramenta **ja e uma maquina de espelho** (`sha256`, `versao`, `mudou_em`), e a
20.7 nao resolveu "duas declaracoes do mesmo fato" apagando a segunda — resolveu
fazendo dela um espelho da primeira, **com portao cobrando**.

A FONTE AUTORITATIVA CONTINUA SENDO UMA, e e o `ESTADO.md` pela secao 2. Este
portao nunca corrige o `ESTADO.md` a partir do manifest: o espelho tem um sentido
so, e espelho que escreve na fonte nao e espelho.

O QUE ELE NAO FAZ, DE PROPOSITO
===============================
- **nao chama rede.** O campo e metadado do repositorio; a pergunta se responde
  entre dois arquivos que estao no disco.
- **nao conserta.** Quem espelha e `atualizar-manifest.py`, que IMPRIME cada
  troca (secao 8) e sobe a revisao quando troca algo.
- **nao alcanca as outras tres ilhas.** O arquivo delas mora em `ilhas/<outra>/`
  e a secao 3 proibe editar ilha nao reservada, enquanto a 1.2 so fura o foco por
  ilha QUEBRADA. A parte delas esta aberta e nomeada em `dados/despachos.md`, com
  esta implementacao como referencia — o que este portao faz e impedir que a
  rodametria volte a mentir, nao arrumar quem ele nao pode tocar.
"""

import argparse
import importlib.util
import json
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AQUI = os.path.dirname(os.path.abspath(__file__))
MANIFEST = os.path.join(RAIZ, 'manifest.json')
FERRAMENTA_DO_ESPELHO = os.path.join(AQUI, 'atualizar-manifest.py')


def _espelho():
    """O DONO da leitura do `ESTADO.md` e da lista de valores, importado e NUNCA
    copiado (20.7). Portao que reimplementa a regua do conserto mede a sua
    propria regua, e aprova no dia em que as duas divergirem."""
    espec = importlib.util.spec_from_file_location('atualizar_manifest',
                                                   FERRAMENTA_DO_ESPELHO)
    mod = importlib.util.module_from_spec(espec)
    espec.loader.exec_module(mod)
    return mod


def julgar(estado_do_manifest, estado_da_fonte, denuncia):
    """(veredito, frase). Quatro vereditos, e os consertos sao diferentes."""
    if denuncia:
        return 'fonte-torta', ('a FONTE da secao 2 nao pode ser lida: %s. Enquanto isso, o '
                               'manifest diz %r — e um espelho sem fonte nao e espelho'
                               % (denuncia, estado_do_manifest))
    if estado_do_manifest is None:
        return 'sem-campo', ('o `manifest.json` nao traz o campo `estado`, e o `ESTADO.md` diz '
                             '%r. Rode `python3 ferramentas/atualizar-manifest.py` — ele espelha '
                             'o campo e sobe a revisao' % estado_da_fonte)
    if estado_do_manifest != estado_da_fonte:
        return 'diverge', ('o `manifest.json` diz `estado: %s` e o `ESTADO.md` diz `estado: %s`. '
                           'A secao 2 torna o `ESTADO.md` autoritativo, logo o manifest esta '
                           'ERRADO — e este e o campo que mentiu 80 dias na robometria. Rode '
                           '`python3 ferramentas/atualizar-manifest.py`'
                           % (estado_do_manifest, estado_da_fonte))
    return 'casa', ('`estado: %s` nos dois arquivos, espelhado do `ESTADO.md` pela secao 2'
                    % estado_da_fonte)


def autoteste():
    print('AUTOTESTE DO `teste-estado-do-manifest.py` — RODAMETRIA (sem rede)')
    print()
    afirmacoes, falhas = 0, []

    def exigir(cond, frase):
        nonlocal afirmacoes
        afirmacoes += 1
        print('  %s %s' % ('.' if cond else 'X', frase))
        if not cond:
            falhas.append(frase)

    mod = _espelho()

    # MUNDO 1: O MUNDO MEDIDO EM 09/12/2026, as quatro linhas da tabela da ronda.
    # As tres que mentiam TEM de reprovar, e a que concordava TEM de aprovar.
    medido = [
        ('rodametria', 'nascendo', 'viva', 'diverge'),
        ('robometria', 'nascendo', 'viva', 'diverge'),
        ('aquametria', 'fundacao', 'viva', 'diverge'),
        ('clubedomosaico', 'nascendo', 'nascendo', 'casa'),
    ]
    for ilha, no_manifest, no_estado, esperado in medido:
        veredito, frase = julgar(no_manifest, no_estado, None)
        exigir(veredito == esperado,
               'MUNDO MEDIDO 09/12 — %s (manifest %r, ESTADO.md %r) sai %r (esperado %r)'
               % (ilha, no_manifest, no_estado, veredito, esperado))
    pegos = sum(1 for _, a, b, e in medido if julgar(a, b, None)[0] == 'diverge')
    exigir(pegos == 3,
           'e o portao pega TRES das quatro ilhas medidas, que e o numero da ronda (pegou %d)'
           % pegos)

    # MUNDO 2: campo ausente e `sem-campo`, nunca `casa` por omissao — a saida
    # (a) do despacho (apagar o campo) nao foi a escolhida, e se alguem a
    # aplicar neste manifest o portao TEM de dizer isso em palavras.
    veredito, _ = julgar(None, 'viva', None)
    exigir(veredito == 'sem-campo',
           'campo AUSENTE sai `sem-campo` e reprova: ausencia nao e concordancia')

    # MUNDO 3: fonte ilegivel e `fonte-torta`, e nao `casa`.
    veredito, frase = julgar('viva', None, 'ESTADO.md nao traz uma linha `estado:`')
    exigir(veredito == 'fonte-torta' and 'nao e espelho' in frase,
           'fonte ilegivel sai `fonte-torta`: espelho sem fonte nao aprova nada')

    # MUNDO 4: a regua VELHA ao lado da nova, e as duas TEM de discordar (20.8).
    # A velha e "o manifest tem o campo `estado`?" — ela estava verde nas quatro
    # ilhas no dia em que tres delas mentiam.
    velha = all(a is not None for _, a, _, _ in medido)
    exigir(velha and pegos == 3,
           'a regua VELHA ("o campo existe?") APROVAVA as quatro e a nova REPROVA tres: as duas '
           'discordam, logo o autoteste mede um conserto de verdade')

    # MUNDO 5: a lista de valores e a da secao 2, e `fundacao` nao esta nela.
    exigir(tuple(mod.ESTADOS_DA_SECAO_2) == ('nascendo', 'viva', 'pausada'),
           'os tres valores da secao 2 vem da ferramenta do espelho: %r'
           % (mod.ESTADOS_DA_SECAO_2,))
    exigir('fundacao' not in mod.ESTADOS_DA_SECAO_2,
           'e `fundacao` — o valor que a aquametria carrega — NAO e um deles')

    # MUNDO 6: o leitor do `ESTADO.md` denuncia em vez de escolher. Mundos em
    # arquivo de verdade, porque e um arquivo que a funcao le.
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        original = mod.ESTADO_MD
        try:
            casos = [
                ('estado: viva\nprioridade: 1\n', 'viva', False, 'linha normal'),
                ('prioridade: 1\n', None, True, 'ESTADO.md sem linha `estado:`'),
                ('estado: viva\nestado: pausada\n', None, True, 'duas linhas `estado:`'),
                ('estado: fundacao\n', None, True, 'valor fora dos tres da secao 2'),
                ('estado: viva   # com comentario na mesma linha\n', 'viva', False,
                 'comentario na mesma linha nao estraga a leitura'),
                ('  estado: viva\n', None, True,
                 'linha INDENTADA nao conta: `estado:` dentro de comentario de outro campo '
                 'nao e o campo'),
            ]
            for conteudo, esperado, espera_denuncia, nome in casos:
                caminho = os.path.join(tmp, 'ESTADO.md')
                with open(caminho, 'w', encoding='utf-8') as f:
                    f.write(conteudo)
                mod.ESTADO_MD = caminho
                valor, denuncia = mod.estado_da_ilha()
                exigir(valor == esperado and bool(denuncia) == espera_denuncia,
                       'LEITOR DA FONTE — %s: valor=%r denuncia=%s' % (nome, valor, bool(denuncia)))
        finally:
            mod.ESTADO_MD = original

    print()
    print('%d afirmacao(oes), %d falha(s).' % (afirmacoes, len(falhas)))
    for f in falhas:
        print('FALHA: %s' % f)
    print('REPROVADO' if falhas else 'APROVADO')
    return 1 if falhas else 0


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--autoteste', action='store_true')
    args = p.parse_args()
    if args.autoteste:
        return autoteste()

    print('O `estado` DO MANIFEST CONTRA O `estado` DO ESTADO.md — RODAMETRIA (sem rede)')
    print()
    mod = _espelho()
    with open(MANIFEST, encoding='utf-8') as f:
        manifest = json.load(f)
    da_fonte, denuncia = mod.estado_da_ilha()
    veredito, frase = julgar(manifest.get('estado'), da_fonte, denuncia)
    print('  %s %s' % ('.' if veredito == 'casa' else 'X', frase))
    print()
    print('1 afirmacao(oes), %d falha(s).' % (0 if veredito == 'casa' else 1))
    if veredito != 'casa':
        print('FALHA: %s' % frase)
    print('APROVADO' if veredito == 'casa' else 'REPROVADO')
    return 0 if veredito == 'casa' else 1


if __name__ == '__main__':
    sys.exit(main())
