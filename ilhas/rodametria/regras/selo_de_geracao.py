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

A SEGUNDA METADE, E ELA E DE FATIA (17/12/2026, 16h3xZ)
=======================================================
A regra de cima responde *"este ARQUIVO mudou?"*, e isso basta para o arquivo nao
mentir sobre si mesmo. **Nao basta para a PAGINA**, e o despacho NORMAL aberto as
14h0xZ do mesmo dia mediu por que: `/para-lojas/` e feita de `widget.json` e de
DUAS fatias de `f1-respostas.json` — `tabela_regra` e `constantes_usadas` —, e de
mais nada daquele banco. Pendurar o `gerado_em` do banco INTEIRO no
`dateModified` daquela pagina e dizer que ela mudou no dia em que uma das 144
respostas da F1 mudou, **sem um byte da pagina mudar**.

E a MESMA pergunta num grao mais fino: *"esta FATIA mudou?"*. Por isso ela mora
aqui e nao num quarto lugar — a 20.7 e literal, e tres declaracoes de "mudou"
comecariam iguais e so uma subiria.

COMO A DATA DE UMA FATIA NASCE, e nenhuma data e digitada: no gesto em que o
arquivo e gravado, cada fatia declarada e comparada com a mesma fatia do arquivo
que esta em disco. Igual: a data VELHA daquela fatia e preservada. Diferente: a
data de hoje — o proprio selo do arquivo — entra so naquela fatia. O campo
`fatias_mudaram_em` e, como o selo, um RELOGIO: ele sai da comparacao de
conteudo nos dois lados, senao ele mesmo faria o arquivo "mudar" todo dia.

O QUE ELA NAO SABE, DITO PARA NINGUEM LER COMO MEDICAO: no primeiro gesto em que
uma fatia e declarada nao ha data velha para preservar, entao ela nasce com o
selo do arquivo — que e o limite SUPERIOR do que o repositorio sabe (a fatia
mudou naquele dia ou antes dele, nunca depois). A partir dali ela so anda quando
a fatia andar, e o erro inicial nao cresce.
"""

import json

SELO = 'gerado_em'
FORA_DA_COMPARACAO = '<selo-fora-da-comparacao>'
CAMPO_DAS_FATIAS = 'fatias_mudaram_em'


def sem_o_selo(bruto, selo=SELO, campo_das_fatias=CAMPO_DAS_FATIAS):
    """O JSON normalizado com os RELOGIOS neutralizados, ou None se nao for JSON.

    Funcao PURA sobre o texto (secao 8): ela nao abre arquivo e nao olha relogio.
    `sort_keys` porque a pergunta e sobre o CONTEUDO e nao sobre a ordem em que
    alguem serializou — duas gravacoes do mesmo dado com chaves em ordens
    diferentes sao o mesmo arquivo.

    SAO DOIS RELOGIOS E NAO UM (17/12/2026, 16h3xZ): o selo do arquivo e o
    `fatias_mudaram_em`, que e derivado do proprio conteudo. Deixar o segundo
    dentro da comparacao faria o arquivo "mudar" no dia seguinte por causa do
    campo que existe justamente para dizer que ele NAO mudou — a mordida da
    propria cauda. Os dois sao neutralizados nos DOIS lados, e por isso a
    neutralizacao e incondicional: chave ausente de um lado e presente do outro
    nao pode virar diferenca de conteudo.
    """
    try:
        d = json.loads(bruto)
    except (ValueError, TypeError):
        return None
    if isinstance(d, dict):
        d[selo] = FORA_DA_COMPARACAO
        d[campo_das_fatias] = FORA_DA_COMPARACAO
    return json.dumps(d, ensure_ascii=False, indent=2, sort_keys=True)


def fatia_de(d, chaves):
    """O texto canonico da fatia `chaves` de um dicionario. Funcao PURA.

    Chave ausente entra como ausente e nao como `None`: assim "a chave sumiu" e
    diferente de "a chave existe valendo nulo", que sao dois mundos diferentes e
    a pagina os serve diferente.
    """
    if not isinstance(d, dict):
        return None
    recorte = {k: d[k] for k in chaves if k in d}
    return json.dumps(recorte, ensure_ascii=False, indent=2, sort_keys=True)


def mudou_fora_do_selo(novo_texto, atual_texto, selo=SELO,
                       campo_das_fatias=CAMPO_DAS_FATIAS):
    """True se o conteudo mudou, ignorando o selo. Funcao PURA sobre dois textos.

    Arquivo que nao existe, ou que esta ilegivel, conta como MUDOU: a saida certa
    ali e gravar, nunca preservar um selo que ninguem conseguiu ler.
    """
    if atual_texto is None:
        return True
    a = sem_o_selo(atual_texto, selo, campo_das_fatias)
    b = sem_o_selo(novo_texto, selo, campo_das_fatias)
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


def fatias_a_gravar(novo, atual_texto, fatias, selo=SELO,
                    campo_das_fatias=CAMPO_DAS_FATIAS):
    """O dicionario `{nome_da_fatia: AAAA-MM-DD}` a gravar. Funcao PURA sobre o
    dicionario novo e o texto em disco — ela nao abre arquivo e nao olha relogio.

    `fatias` e `{nome: (chave, chave, ...)}`, declarado por quem grava o banco,
    porque e la que se sabe de que fatias uma pagina e feita. A data de "mudou
    hoje" NAO e o relogio do sistema: e o `selo` que o chamador ja pos em `novo`,
    pela mesma razao que esta nota da 20.7 repete — duas ideias de "hoje" no
    mesmo gesto comecariam iguais e so uma subiria.

    FATIA SEM DATA VELHA NASCE COM O SELO DO ARQUIVO, e isso vai dito no
    docstring do modulo: e o limite superior do que o repositorio sabe sobre
    ela, nunca uma medicao de quando ela mudou.
    """
    hoje = str(novo.get(selo) or '')
    try:
        antigo = json.loads(atual_texto) if atual_texto is not None else None
    except (ValueError, TypeError):
        antigo = None
    if not isinstance(antigo, dict):
        antigo = None
    velhas = {}
    if antigo is not None and isinstance(antigo.get(campo_das_fatias), dict):
        velhas = antigo[campo_das_fatias]

    saida = {}
    for nome in sorted(fatias):
        chaves = fatias[nome]
        igual = (antigo is not None
                 and fatia_de(novo, chaves) == fatia_de(antigo, chaves))
        velha = str(velhas.get(nome) or '')
        saida[nome] = velha if (igual and velha) else hoje
    return saida


def fatias_em_falta(atual_texto, fatias, campo_das_fatias=CAMPO_DAS_FATIAS):
    """Os nomes de fatia que o arquivo em disco ainda NAO declara (ordenados).

    E a mesma pergunta do "arquivo antigo sem o selo conta como MUDOU", um grao
    mais fino. Sem ela o campo nunca nasceria: no dia em que uma fatia e
    declarada, o conteudo do banco nao mudou — logo `selo_a_gravar` nao reescreve
    o arquivo, e o campo derivado ficaria para sempre fora dele. Medido na
    rodametria em 17/12/2026 as 16h4xZ, na primeira vez que o gerador rodou com
    `FATIAS`: ele imprimiu "ja estava em dia" e gravou nada.

    Campo que falta e campo a gravar, e gravar um campo DERIVADO nao move o selo
    do arquivo: a resposta nao mudou, so passou a ter procedencia escrita.
    """
    try:
        antigo = json.loads(atual_texto) if atual_texto is not None else None
    except (ValueError, TypeError):
        antigo = None
    if not isinstance(antigo, dict):
        return sorted(fatias)
    tem = antigo.get(campo_das_fatias)
    if not isinstance(tem, dict):
        return sorted(fatias)
    return sorted(n for n in fatias if not str(tem.get(n) or ''))


def selos_a_gravar(novo, atual_texto, fatias, selo=SELO,
                   campo_das_fatias=CAMPO_DAS_FATIAS):
    """(dicionario_a_gravar, mudou) com os DOIS relogios resolvidos: o do arquivo
    e o de cada fatia declarada. E esta que os geradores com fatia chamam.

    A ORDEM IMPORTA E ESTA ESCRITA, e ela foi corrigida por uma medicao uma hora
    depois da primeira escrita (17/12/2026): o selo do ARQUIVO e decidido
    PRIMEIRO, e so entao as datas das fatias sao calculadas — contra o selo que
    de fato vai ao disco, nunca contra o "hoje" que o chamador trouxe. A primeira
    versao fazia o contrario e semeava a fatia com a data de hoje num arquivo
    cujo selo seria preservado em 08/12: duas datas do mesmo gesto, e a mais nova
    indo ao ar.

    `fatias` vazio devolve exatamente o que `selo_a_gravar` devolveria, e o campo
    NAO e criado: banco sem consumidor de fatia nao ganha um campo que ninguem le.
    """
    if not fatias:
        return selo_a_gravar(novo, atual_texto, selo)

    base, mudou = selo_a_gravar(dict(novo), atual_texto, selo)
    base = dict(base)
    base[campo_das_fatias] = fatias_a_gravar(
        base, atual_texto, fatias, selo, campo_das_fatias)

    # FATIA QUE O DISCO NAO DECLARA OBRIGA A GRAVAR, sem mover o selo do arquivo.
    faltando = fatias_em_falta(atual_texto, fatias, campo_das_fatias)
    return base, bool(mudou or faltando)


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
