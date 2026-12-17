# -*- coding: utf-8 -*-
"""O SELO `gerado_em` SO ANDA QUANDO O CONTEUDO ANDA — e ele mora aqui, num lugar so.

POR QUE ESTE ARQUIVO EXISTE, E O NUMERO QUE O PAGOU (17/12/2026, 14h3xZ)
=======================================================================
A recoleta daquele dia rodou `gerar-f1.py`, `gerar-f2.py` e `gerar-f3.py`, como a
receita do portao de idade manda. O `diff` dos tres, medido commit a commit:

    dados/f1-respostas.json   1 linha mudou:  "gerado_em": 2026-12-08 -> 2026-12-17
    dados/f3-respostas.json   1 linha mudou:  "gerado_em": 2026-12-08 -> 2026-12-17
    dados/f2-respostas.json   14 linhas      (preco de verdade: mudanca legitima)

Ou seja: **a F1 e a F3 nao mudaram um byte de resposta e mesmo assim passaram a
declarar que mudaram hoje.** E isso nao fica no arquivo: `/para-lojas/` publica
como `dateModified` a data MAIS RECENTE entre o `gerado_em` da camada declarada e
o da tabela da F1 (filtro `rodametria_data_da_pagina` em `snippets/rodametria-selo.php`),
entao a pagina foi ao ar dizendo ao Google `dateModified: 2026-12-17` com o corpo
de 08/12. Quem acusou foi o `conferir-no-ar.py`, no ar, pela regua do frescor:
*"o JSON-LD diz dateModified 2026-12-17, a prosa da pagina nao traz essa data
(traz 05/11/2026) e ela TAMBEM nao e a data do codigo (2026-12-08). Data sem
lastro em prosa nem no manifest e frescor fabricado."*

E O PORTAO JA SABIA QUE O SELO E UM RELOGIO, so que do outro lado
=================================================================
Os tres geradores ja TIRAM o `gerado_em` da comparacao no `--conferir`, cada um
com o comentario dizendo por que: *"ele e o relogio da execucao e nao entra em
nada que a F1 calcula, entao compara-lo reprovaria a pagina CERTA todo dia
seguinte"*. A leitura estava certa e PELA METADE: se o selo nao conta para dizer
que o arquivo mudou, ele tambem nao pode ANDAR quando o arquivo nao muda. A
metade que faltava e a da ESCRITA, e e a que vai ao ar.

E DEIXAR O SELO ANDAR NAO E INOFENSIVO: `dateModified` e uma afirmacao sobre o
mundo, dirigida a um buscador, e repeti-la sem lastro e a 24 e a 32.4 na mesma
frase — pagina afirmando o que nao mediu. Com uma recoleta a cada 7 dias (o teto
do `teste-cadencia-de-recoleta.py`), toda ferramenta cuja resposta nao mudasse
publicaria frescor novo a cada semana, para sempre.

A REGRA
=======
Quem grava um banco com selo compara o conteudo SEM o selo com o que ja esta em
disco. Igual: o selo VELHO e preservado e o arquivo nao e reescrito. Diferente: o
selo de hoje entra e o arquivo e gravado. **A pergunta "este arquivo mudou?" tem
uma resposta so, e ela e a mesma na escrita e na conferencia** — por isso as duas
chamam esta funcao, daqui, em vez de cada uma escrever a sua (20.7: duas
declaracoes do mesmo fato comecam iguais e so uma sobe).

E ela NAO e a mesma coisa que `gerar-datas-de-codigo.py`, que ja imprime "ja
estava em dia; nada mudou": aquele compara o arquivo INTEIRO, porque ele nao tem
selo de relogio. Aqui o selo precisa sair da conta antes de a pergunta fazer
sentido.
"""

import json

SELO = 'gerado_em'
FORA_DA_COMPARACAO = '<selo-fora-da-comparacao>'


def sem_o_selo(bruto, selo=SELO):
    """O JSON normalizado com o selo neutralizado, ou None se nao for JSON.

    Funcao PURA sobre o texto (secao 8): ela nao abre arquivo e nao olha relogio.
    `sort_keys` porque a pergunta e sobre o CONTEUDO e nao sobre a ordem em que
    alguem serializou — duas gravacoes do mesmo dado com chaves em ordens
    diferentes sao o mesmo arquivo.
    """
    try:
        d = json.loads(bruto)
    except (ValueError, TypeError):
        return None
    if isinstance(d, dict):
        d[selo] = FORA_DA_COMPARACAO
    return json.dumps(d, ensure_ascii=False, indent=2, sort_keys=True)


def mudou_fora_do_selo(novo_texto, atual_texto, selo=SELO):
    """True se o conteudo mudou, ignorando o selo. Funcao PURA sobre dois textos.

    Arquivo que nao existe, ou que esta ilegivel, conta como MUDOU: a saida certa
    ali e gravar, nunca preservar um selo que ninguem conseguiu ler.
    """
    if atual_texto is None:
        return True
    a = sem_o_selo(atual_texto, selo)
    b = sem_o_selo(novo_texto, selo)
    if a is None or b is None:
        return True
    return a != b


def selo_a_gravar(novo, atual_texto, selo=SELO):
    """(dicionario_a_gravar, mudou). Recebe o dicionario novo JA com o selo de
    hoje e o texto que esta em disco; devolve o dicionario com o selo CERTO.

    Nada muda fora do selo -> o selo VELHO volta, e `mudou` e False: quem chamou
    nao precisa nem reescrever o arquivo. Esta funcao nao grava nada e nao le
    disco — quem le e quem chama, para que a bancada possa fabricar os dois
    estados sem tocar no repositorio (secao 8).
    """
    texto_novo = json.dumps(novo, ensure_ascii=False, indent=2) + '\n'
    if mudou_fora_do_selo(texto_novo, atual_texto, selo):
        return novo, True
    try:
        antigo = json.loads(atual_texto)
    except (ValueError, TypeError):
        return novo, True
    if not isinstance(antigo, dict) or selo not in antigo:
        return novo, True
    preservado = dict(novo)
    preservado[selo] = antigo[selo]
    return preservado, False


def ler_se_existe(caminho):
    """O texto do arquivo, ou None. A unica funcao daqui que toca disco, e ela
    esta separada de proposito: as tres de cima sao puras e testaveis sem IO."""
    import os
    if not os.path.exists(caminho):
        return None
    try:
        with open(caminho, encoding='utf-8') as f:
            return f.read()
    except OSError:
        return None
