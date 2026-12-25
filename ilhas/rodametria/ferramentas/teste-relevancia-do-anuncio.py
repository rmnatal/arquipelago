#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A REGUA QUE DECIDE SE UM ANUNCIO SERVE A UMA CONSULTA DE PRODUTO (secao 30.2).

    python3 ferramentas/teste-relevancia-do-anuncio.py

O NOME COMECA COM `teste-` E ISSO NAO E ENFEITE: `bancada.py` desta ilha varre
`ferramentas/` e classifica pela convencao do nome, e arquivo que nao casa com
nenhuma e DENUNCIADO. Esta regua nasceu chamada `relevancia-do-anuncio.py` e a
bancada a denunciou na primeira passada, com a frase certa: "ou ele e portao e
precisa do prefixo, ou nao e e precisa estar fora de ferramentas/ — silencio
aqui e portao que nunca roda". Ela e as duas coisas — biblioteca que o coletor
importa e bateria que se mede sozinha —, entao ela entra na bancada pelo nome e
roda a bateria quando chamada sem argumento.

POR QUE ELA EXISTE SEPARADA DO CASAMENTO DE OFERTA
--------------------------------------------------
Esta ilha ja tem `coletar-oferta.py`, que parte de um REGISTRO do banco e
procura o anuncio DAQUELE produto — marca e modelo batendo, as seis travas da
25.7. A pergunta dele e "onde se compra o Honeywhale M2 MAX".

Esta regua responde outra: "o que aparece quando a pessoa digita `patinete
eletrico`, e qual daquilo e o produto que esta pagina promete". Ela nao sabe de
marca nenhuma. As duas convivem porque a 30.2 abriu um portao que a 25.1 nao
abria: dado COMERCIAL de anuncio (titulo, preco, foto) vale para a pagina de
consulta de produto, e ali o anuncio nao precisa casar com registro nenhum.

O ACHADO QUE ESTA REGUA EXISTE PARA NAO DEIXAR PASSAR (29/10/2026)
------------------------------------------------------------------
Medido na Open API nas seis cabecas do dossie, 20 ofertas cada: a consulta
`patinete eletrico` devolve, nas 20 primeiras, ZERO patinete de adulto. O que
ela serve e `Patinete Eletrico Infantil 150W Rodas 6 Polegadas UNITOYS` e
`Moto Eletrica Infantil 6V`. `moto eletrica` devolve 20 de 20 entre brinquedo
infantil e peca de caminhao. `bicicleta eletrica` e `bike eletrica` devolvem
camara de ar, pneu, compressor e moto infantil.

**A palavra que a pessoa digita no Google e a palavra que acha o produto na
loja NAO sao a mesma, e neste nicho elas divergem por um qualificador:
`adulto`.** Com ele, `patinete eletrico adulto` devolve 12 patinetes de adulto
entre R$ 1.297 e R$ 3.399, e `bicicleta eletrica adulto` devolve 5 e-bikes, tres
delas com 74, 28 e 25 vendas.

Por isso a exigencia desta ilha e POSITIVA e nao negativa: o anuncio tem de
DECLARAR `adulto` no titulo. A secao 8 do contrato chama de adivinhacao
perdoar por presenca de palavra ("perdoar por presenca de palavra e adivinhar"),
e o avesso vale igual — recusar por presenca de `infantil` deixaria passar
`Patinete Eletrico 800W Pico 1000W Off-Road`, que nao diz nem uma coisa nem
outra, e barraria `Patinete Eletrico Dobravel 350W Adulto | infantil`, que e
produto de adulto anunciado tambem para filho. **Exigir a declaracao erra para
o lado de nao publicar, que e o lado barato da assimetria da 30.8.**

COMO SE LE O VEREDITO
---------------------
`serve=True` exige, nesta ordem e todas:
  1. toda palavra de `exige_todas` presente no titulo (a familia do produto e a
     palavra `eletric`, que separa o patinete eletrico do patinete de empurrar);
  2. ao menos uma palavra de `exige_alguma` presente (o qualificador `adulto`);
  3. nenhuma recusa disparada.

`recusado_por` nomeia a recusa com o NOME dela — `brinquedo`, `acessorio`,
`outro_veiculo`, `kit_multiplo`, `fora_da_familia`, `sem_qualificador` — e
`exigencia_que_faltou` guarda a palavra exata. A 30.2 manda a pagina dizer o que
o anuncio nao declara em vez de preencher coluna com palavra tirada do titulo, e
e com estes dois campos que ela diz.

AS LISTAS NASCERAM DE TITULOS REAIS DESTA COLETA, e cada grupo traz, no
comentario, o titulo que o fez existir. Lista escrita de cabeca envelhece
calada; lista com o titulo ao lado se audita.
"""
import argparse
import re
import sys
import unicodedata

# ---------------------------------------------------------------------------
# AS RECUSAS. Cada grupo traz o titulo REAL que o fez nascer, medido em
# 29/10/2026 na Open API de afiliados da Shopee.
# ---------------------------------------------------------------------------
RECUSAS = (
    ('outro_veiculo', (
        'quadriciclo', 'triciclo', 'hoverboard', 'kart', 'skate', 'patins',
        'cadeira de rodas', 'drift', 'carrinho', 'caminhao', 'scania',
    )),
    # "Capacete Coquinho Couro Moto Eletrica Scooter Patinete Eletrico Chopper"
    # "Capa de Chuva Longa Adulto Impermeavel para Scooter Eletrico e Bicicleta"
    # "Camara De Ar Fat Bike Aro 20x4.00 Valvula Americana 40mm Bike Eletrica"
    # "Assento De Plastico Para Kart Hoverboard Acessorio Adultos Criancas Scooter"
    #
    # ESTE GRUPO E O UNICO QUE SE MEDE POR POSICAO (ver `POR_POSICAO` abaixo), e
    # a razao e uma medicao: na primeira passada com rede, em 29/10/2026, ele
    # recusou QUATRO patinetes de adulto certos — `Patinete Eletrico 800W Pico
    # 1000W ... Pneu 10" Off-Road` (por `pneu`), `Patinete Eletrico Dobravel
    # Adulto com Assento Controle Bluetooth` (por `assento`), `VYRON Patinete
    # Eletrico Adulto Dobravel Pro Premium ... Amortecedor` (por `amortecedor`) e
    # outro por `pneu`. **O titulo de um veiculo nomeia as pecas DELE.** E o
    # absurdo que fechou a conta: `Bicicleta Eletrica Dobravel Adulto com Pneus A
    # Vacuo` PASSOU, porque `pneus` no plural nao casa com `pneu` entre bordas —
    # duas paginas certas, uma recusada e uma aprovada, pela letra `s`.
    # `1 peca` ENTROU EM 03/11/2026, E ELE E A SEGUNDA METADE DO MESMO TITULO
    # REAL QUE TROUXE A BORDA DA DIREITA (ver a nota em `_borda_direita`):
    #
    #   "1 Peca Certificado 3C ... Bicicleta Eletrica Motocicleta Meio Capacete1"
    #
    # Consertada a borda, este titulo AINDA passava — e por um segundo buraco,
    # independente: `capacete1` esta no FIM, DEPOIS de `bicicleta`, e a regra de
    # POSICAO abaixo le isso como "e peca DO veiculo" e pula a recusa. A regra de
    # posicao esta certa para o titulo que ela nasceu medindo (o veiculo que
    # nomeia as pecas DELE: `Patinete Eletrico 800W ... Pneu 10" Off-Road`) e
    # cega para a forma INVERSA, que e a forma mais comum de titulo de acessorio:
    # listar primeiro os veiculos COMPATIVEIS e nomear o produto por ultimo.
    #
    # `1 peca` fura os dois porque esta na POSICAO 0 — antes do substantivo da
    # familia —, e porque a afirmacao que ele carrega e verdadeira no nicho e
    # facil de conferir: **ninguem vende bicicleta, patinete ou moto eletrica
    # como "1 Peca".** Quem anuncia "1 Peca" esta vendendo uma peca. E a irma
    # singular do grupo `kit_multiplo` (`2 unidades`, `par de`), e mora aqui e
    # nao la porque o que ela decide nao e quantidade: e O QUE o anuncio e.
    ('acessorio', (
        '1 peca',
        'capacete', 'capa de chuva', 'pelicula', 'buzina', 'apoio', 'pedaleira',
        'pedal pes', 'assento', 'banco com encosto', 'camara de ar', 'camara',
        'pneu', 'pneus', 'aro 20', 'aro 4', 'garfo', 'quadro p/', 'corrente',
        'compressor', 'bomba', 'calibrador', 'abracadeira', 'carregador',
        'espelho', 'alarme', 'cadeado', 'esteque', 'laco para', 'viseira',
        'soquete', 'rele', 'amortecedor', 'haste frontal', 'descanso',
        'protetores de ouvido', 'chifre', 'suporte',
    )),
    ('kit_multiplo', (
        'kit 2', 'kit com 2', '2 unidades', 'par de', 'kit 5',
    )),
    # "Mini Moto Eletrica Esportiva Vermelha Alta Performance Criancas Adultos"
    # — este titulo declara `Adultos` e e brinquedo, e e por ele que este grupo
    # existe: ele e a UNICA recusa de publico que a exigencia positiva de
    # `adulto` nao resolve sozinha.
    #
    # A PALAVRA `infantil` SOZINHA NAO ESTA AQUI, e isto e decisao medida. O
    # titulo real `Patinete Eletrico Dobravel 350W Adulto | infantil Ate 30km/h
    # Suspensao Reforcada` e produto de ADULTO que o vendedor tambem oferece
    # para filho — recusa-lo custa um produto certo. Todo brinquedo das 180
    # ofertas medidas em 29/10/2026 carrega outro marcador deste grupo (`6v`,
    # `unitoys`, `mini moto`, `empurrador`, `passeio`) ou simplesmente nao
    # declara `adulto`, e cai na exigencia positiva, que e a trava barata.
    ('brinquedo', (
        'crianca', 'criancas', 'kids', 'bebe', 'motoca', 'unitoys',
        'un toys', 'unotoys', 'empurrador', 'passeio', 'brinquedo', '6v',
        '3 anos', 'coordenacao motora', 'mini moto', 'mini quadriciclo',
    )),
)

# ---------------------------------------------------------------------------
# O QUALIFICADOR DE ADULTO. Mora aqui, numa constante, porque ele e a lição da
# medicao de 29/10 e porque a declaracao de cada consulta o cita por nome em
# vez de repetir a lista.
# ---------------------------------------------------------------------------
QUALIFICADOR_ADULTO = ('adulto', 'adultos')

# ---------------------------------------------------------------------------
# A REGRA DA POSICAO: QUEM NOMEIA PRIMEIRO E O PRODUTO
#
# O anuncio de marketplace nomeia o produto no COMECO do titulo e descreve o
# resto depois. Entao `capa de chuva` em `Capa de Chuva Longa Adulto para
# Scooter Eletrico` esta ANTES do substantivo da familia e e o produto; `pneu`
# em `Patinete Eletrico 800W ... Pneu 10" Off-Road` esta DEPOIS e e uma peca do
# veiculo que esta a venda.
#
# A medida e a posicao do termo contra a posicao do SUBSTANTIVO DO PRODUTO, que
# a familia declara por nome em `substantivo` (`patinete`, `bicicleta`, `moto`,
# `scooter`). Ele e um campo e nao a primeira posicao de uma lista de proposito:
# regra que depende da ORDEM de uma lista se desliga em silencio no dia em que
# alguem reordena a lista por estetica. Quando o substantivo nao e declarado, o
# primeiro de `exige_todas` vale como ele; quando ele nao e achado no titulo, a
# regra da posicao NAO se aplica e o grupo volta a valer por presenca — que e o
# lado barato da assimetria da 30.8.
#
# Ela vale SO para `acessorio`. As outras tres sao por presenca, porque errar
# para o lado de nao publicar e o lado barato da assimetria da 30.8 e porque
# nenhuma delas recusou produto certo na medicao.
POR_POSICAO = ('acessorio',)


def normalizar_mapeado(texto):
    """Como `normalizar`, E diz de onde cada caractere veio no texto ORIGINAL.

    Devolve `(normalizado, de_onde)`, com `de_onde[i]` sendo o indice, no texto
    original, do caractere que produziu `normalizado[i]`. Com isso um casamento
    feito na cadeia normalizada se recorta do ORIGINAL.

    POR QUE ISTO EXISTE, E E DEFEITO MEDIDO NO AR EM 10/11/2026 as 16h3xZ:
    `carga_declarada` promete, no proprio docstring, devolver *"o PEDACO DO
    TITULO que sustenta o numero (...) procedencia que se confere abrindo o
    anuncio"* — e devolvia `m.group(0)` da cadeia NORMALIZADA. Resultado servido
    em `/veiculos/patinete-eletrico/`, no `title` do `<td>` da coluna de carga:
    `suporta ate 150kg`, quando o anuncio escreve `Suporta Até 150kg`. Quem
    abrisse o anuncio e procurasse aquela cadeia NAO a acharia — a procedencia
    que o comentario promete nao se conferia. E a familia da 20.7: comentario
    que declara um mecanismo parece conferido e nao mede nada.

    `normalizar` passa a DERIVAR daqui, e nao a repetir a conta: duas
    declaracoes do mesmo fato comecam iguais e so uma sobe (20.7). O autoteste
    prova que a derivacao reproduz a implementacao velha em todo titulo real
    desta ilha e nos mundos fabricados de espaco, acento e caixa.
    """
    saida, de_onde = [], []
    texto = texto or ''
    i, n = 0, len(texto)
    while i < n:
        if texto[i].isspace():
            # O COLAPSO DE ESPACO PRESERVA O INDICE DO PRIMEIRO da sequencia:
            # `re.sub(r'\s+', ' ')` da implementacao velha come o resto, e o
            # mapa tem de apontar para onde a sequencia COMECA no original.
            j = i
            while j < n and texto[j].isspace():
                j += 1
            saida.append(' ')
            de_onde.append(i)
            i = j
            continue
        base = ''.join(c for c in unicodedata.normalize('NFD', texto[i].lower())
                       if unicodedata.category(c) != 'Mn')
        # UM CARACTERE PODE RENDER MAIS DE UM (caixa alta turca, ligadura), e os
        # dois apontam para o MESMO indice de origem. O mapa e normalizado ->
        # original, nunca o contrario, e por isso nao precisa ser bijecao.
        for c in base:
            saida.append(c)
            de_onde.append(i)
        i += 1

    return ''.join(saida), de_onde


def normalizar(texto):
    """Sem acento e em minuscula. Titulo de anuncio vem dos dois jeitos."""
    return normalizar_mapeado(texto)[0]


def pedaco_do_original(texto, inicio, fim):
    """O trecho do texto ORIGINAL que produziu `normalizado[inicio:fim]`.

    E este o valor que vai para a tela quando a ilha diz "foi isto que o anuncio
    escreveu": literal, achavel no anuncio, com acento e caixa do vendedor.
    """
    _, de_onde = normalizar_mapeado(texto)
    if not de_onde or inicio >= len(de_onde):
        return ''
    a = de_onde[inicio]
    b = de_onde[min(fim, len(de_onde)) - 1]
    return (texto or '')[a:b + 1].strip()


# A BUSCA E POR PALAVRA INTEIRA, NUNCA POR PEDACO DE PALAVRA — e isto nao e
# capricho: a primeira versao desta regua recusou
# `Patinete Eletrico Adulto 350W 36V | Dobravel 30km/h` com a causa `infantil`,
# porque a lista do brinquedo tem `6v` (a bateria de 6 volts do brinquedo) e
# `36V` TERMINA em `6v` (a recusa chamava-se `infantil` quando isso aconteceu;
# hoje o grupo se chama `brinquedo`). Recusa por pedaco de palavra e a mesma
# familia do `grep` que atravessa YAML quebrado: ela responde, e a resposta e
# errada.
#
# PREFIXOS DECLARADOS: termo que vale como comeco de palavra, e nao como palavra
# inteira. Sao poucos e estao nomeados um por um, porque prefixo implicito e
# justamente o defeito que a nota acima conta. `eletric` cobre eletrico,
# eletrica, eletricos e eletricas sem precisar das quatro, e `bicicleta` cobre o
# plural do titulo real `Kit 2 Bicicletas Eletricas`.
#
# `moto` NAO e prefixo, e a razao e medida: como prefixo ele casaria com
# `motocicleta`, `motorizado` e `motoca` — tres palavras que aparecem em titulo
# de acessorio e de brinquedo desta coleta. A consulta `motos eletricas para
# adultos` nao tem pagina (ver `dados/consultas-de-produto.json`), entao o
# plural de `moto` nao e cobrado por ninguem hoje; quem for abrir aquela pagina
# declara o plural na propria familia em vez de alargar este prefixo.
PREFIXOS = ('eletric', 'adulto', 'bicicleta', 'patinete')

# A BORDA DA DIREITA NAO E A MESMA DA ESQUERDA, E A ASSIMETRIA E MEDIDA
# (03/11/2026)
# ---------------------------------------------------------------------------
# Medido na coleta das 16h5xZ de 03/11/2026, na consulta `bicicleta eletrica`:
# o titulo real
#
#   "1 Peca Certificado 3C Masculino E Feminino Adulto Desenho Animado
#    Bicicleta Eletrica Motocicleta Meio Capacete1"
#
# PASSOU a regua, e com R$ 113,34 ele seria o PISO da faixa de preco da pagina
# `/veiculos/bicicleta-eletrica/` — o numero PROPRIO da ilha, servido na
# primeira tela sob a frase "Preco mediano hoje". Um capacete publicado como
# bicicleta, com botao de afiliado ao lado.
#
# A CAUSA: a recusa `capacete` nao casou porque o vendedor escreveu
# `Capacete1`, com o digito COLADO. `\b` e borda entre caractere de palavra e
# nao-palavra, e `1` E caractere de palavra — entao nao ha borda, e a regua
# recusou DEZ capacetes pela palavra e deixou passar o DECIMO PRIMEIRO pelo
# digito. Mesma familia do `git log` raso da 1.1 e do numero de tela digitado:
# o instrumento responde, e a resposta sai curta com cara de completa.
#
# E A CORRECAO NAO PODE SER "casar por pedaco de palavra", porque a nota de cima
# conta o que isso custou (`36V` recusado por `6v`). Entao as duas bordas deixam
# de ser a mesma coisa, cada uma pelo que ela PROTEGE:
#
#   - a da ESQUERDA segue `\b`, estrita. E ela que impede `6v` de casar `36V`:
#     o digito ANTES do termo e justamente o caso medido, e afrouxa-la aqui
#     reabriria o defeito de 29/10 pelo qual esta regua tem bordas.
#   - a da DIREITA, para termo que termina em LETRA, passa a ser "nao seguido de
#     LETRA" (`(?![a-z])`). Digito colado no fim nao faz outra palavra —
#     `capacete1` e `capacete` com a enumeracao do vendedor —, mas letra colada
#     FAZ, e e por isso que `moto` continua nao casando `motocicleta` e
#     `pneu` continua nao casando `pneus` (os dois estao na lista, pelo motivo
#     escrito la).
#   - a da DIREITA, para termo que termina em DIGITO, segue `\b`: `aro 20` nao
#     pode casar `aro 200`, e ali o digito seguinte MUDA a medida.
#
# `normalizar` tira acento e baixa a caixa antes disto, entao `[a-z]` alcanca o
# alfabeto inteiro que chega aqui.
_CACHE = {}


def _borda_direita(t):
    if t in PREFIXOS:
        return ''
    if t[-1:].isdigit():
        return r'\b'              # `aro 20` nao casa `aro 200`
    if t[-1:].isalpha():
        return r'(?![a-z])'       # `capacete` casa `capacete1`, nao casa `capacetear`

    return ''


def _padrao(termo):
    p = _CACHE.get(termo)
    if p is None:
        t = normalizar(termo)
        esq = r'\b' if t[:1].isalnum() else ''
        p = _CACHE[termo] = re.compile(esq + re.escape(t) + _borda_direita(t))

    return p


def _onde(texto_normalizado, termo):
    """Posicao da primeira ocorrencia, ou -1. E a mesma busca do `_contem`."""
    m = _padrao(termo).search(texto_normalizado)

    return m.start() if m else -1


def _contem(texto_normalizado, termo):
    return _onde(texto_normalizado, termo) >= 0


def julgar(titulo, exige_todas, exige_alguma=(), recusas_desligadas=(),
           substantivo=None, cabeca_de_outra_familia=(),
           declaracao_de_forma=()):
    """Devolve (serve, recusado_por, exigencia_que_faltou, exigencias_atendidas).

    `recusas_desligadas` existe para a consulta cujo produto E o que outra
    recusa: uma pagina de PECA desta ilha vai querer `acessorio` desligada. Ela
    e DECLARADA na consulta, nunca decidida aqui — regua que escolhe sozinha
    qual trava vale e a regua que mede a si mesma.

    `cabeca_de_outra_familia` E A TRAVA DE 16/11/2026, item 2 do despacho da
    ronda daquele dia, e ela tambem e DECLARADA na consulta pelo mesmo motivo.
    O QUE ELA CONSERTA, medido no ar: o 1o cartao de `/veiculos/moto-eletrica/`,
    pagina publicada em 16/11, era o anuncio 58271745327 — *"Bicicleta Bike Moto
    Scooter Eletrica Dobravel Adulto ..."*, cuja descricao lista "Pedais para
    utilizacao como bicicleta" — numa pagina que define moto eletrica, poucos
    paragrafos abaixo do cartao, como *"a que voce senta e anda no acelerador,
    sem pedalar"*. A regra de `exige_todas` cobra o token `moto` em QUALQUER
    lugar do titulo, e "Bicicleta Bike **Moto** Scooter" a satisfaz com a palavra
    perdida no meio enquanto a CABECA do titulo diz "Bicicleta Bike". E a
    armadilha 1 da 25.7 (*"o tipo tem de ser o objeto, e nao uma palavra perdida
    no meio"*) e a 3 (*"o produto na cabeca do titulo"*).

    A FORMA DA TRAVA E A ASSIMETRIA DA 25.9(3), e e ela que a torna barata:
    titulo que CALA a outra familia nao barra nada; titulo que declara OUTRA
    familia ANTES do proprio substantivo barra sempre, porque ai ele nao esta
    calado sobre o que vende — *esta dizendo outro*. Nao se exige o substantivo
    na cabeca (isso recusaria `VYRON Moto Eletrica Cross GT600`, com a marca na
    frente): exige-se que nenhuma familia CONCORRENTE venha antes dele.

    E A LISTA E DECLARADA POR CONSULTA, nunca global, porque sinonimo de uma
    pagina e familia concorrente de outra, e isto esta nas proprias paginas
    desta ilha: a `/veiculos/moto-eletrica/` escreve *"na loja ela aparece como
    moto, como scooter e como ciclomotor eletrico"* (`scooter` e SINONIMO ali, e
    nao pode barrar) e a `/veiculos/bicicleta-eletrica/` escreve *"aqui tambem
    chamam de bike eletrica e de e-bike"* (`bike` e sinonimo ali). Lista global
    barraria o anuncio 58215666648, *"Scooter (Bike) Eletrica Foston X15 Max
    ... Moto Eletrica Adulto"*, que e o produto certo da pagina da moto.

    `declaracao_de_forma` E A TRAVA DE 11/12/2026, e ela e a OPCAO (a) do
    despacho NORMAL daquele dia: a exigencia POSITIVA de que o titulo declare um
    atributo do veiculo SENTADO. Ela tambem e DECLARADA na consulta, pelo mesmo
    motivo das outras duas.

    O QUE ELA CONSERTA, e e a `recusa_cabeca_de_outra_familia` com a palavra
    faltando: aquela trava recusa a PALAVRA `patinete`, e um patinete cujo titulo
    NAO escreve `patinete` passa por ela. Medido em 11/12/2026 na quinta medicao
    da `scooter eletrica`: os dois unicos anuncios que a regua ja aprovou em
    cinco medicoes sao `Scooter Eletrico 150W Adulto - Estrutura Dobravel e
    Suporte 60kg` (58251758333) e `Scooter Eletrico 550W para Adultos - Dobravel
    Suporta ate 150kg` (58218519631) — dobraveis de 60 kg e 150 kg, que e a
    FORMA do patinete de pe, numa pagina cujo H1 prometeria a scooter sentada que
    a SERP mostra (loja.shineray, motochefebrasil, ecomotorsbrasil).

    POR QUE POSITIVA E NAO NEGATIVA, e a razao nao e nova: e a mesma frase que o
    topo deste arquivo ja escreve sobre o qualificador `adulto` — *"a exigencia
    desta ilha e POSITIVA e nao negativa (...) perdoar por presenca de palavra e
    adivinhar, e o avesso vale igual"*. A opcao (b) do despacho era recusar a
    FORMA declarada (`dobravel` com carga baixa), e ela e uma lista de palavras
    que o titulo seguinte dribla por nao escrever a palavra — o MESMO defeito que
    esta trava existe para fechar, com outra palavra.

    AS TRES DECLARACOES DA LISTA, e cada uma tem o titulo REAL que a paga, dos
    tres veiculos SENTADOS que esta ilha serve hoje em `/veiculos/moto-eletrica/`:
      · `cnh`        — `Scooter (Bike) Eletrica Foston X15 Max ... - SEM CNH`
                       (58215666648) e `Scooter Moto Eletrica 1000w Adulto Sem Cnh
                       Bluetooth Re` (23598774355). E o eixo desta ilha (a F1
                       pergunta "precisa de CNH e placa?"), e e a palavra que o
                       patinete nao tem motivo de escrever.
      · `ciclomotor` — a categoria legal do veiculo sentado, e a propria pagina
                       da moto declara que *"na loja ela aparece como moto, como
                       scooter e como ciclomotor eletrico"*. Medida em 11/12 na
                       chave `ciclomotor eletrico`: 1 veiculo de verdade
                       (`Ciclomotor Eletrico Dobravel 48V com Acelerador e Cesta`,
                       58212114432) em 20 ofertas, as outras 19 sendo peca.
      · `72v`        — `VYRON Moto Eletrica Cross GT600 7500W Pico 72V 30Ah`
                       (58270189618). Patinete desta loja e 36V ou 48V.

    E A CONTAGEM QUE PROVA QUE AS TRES SEPARAM, sobre os 179 titulos ja colhidos
    em `dados/anuncios-por-consulta.json` (11/12/2026): `cnh` aparece em 2, e os
    DOIS sao os veiculos sentados da pagina da moto; `72v` em 1, o terceiro
    sentado; `ciclomotor` em ZERO. Nos 59 titulos da pagina do patinete e nos 60
    da bicicleta, as tres aparecem ZERO vezes.

    `assento` NAO ESTA NA LISTA, E ISSO E MEDICAO E NAO ESQUECIMENTO. O despacho
    a sugeria; a chave `scooter eletrica com assento`, lida em 11/12/2026, devolve
    em 20 ofertas ZERO scooter sentada e QUATRO patinetes COM assento — `Patinete
    Eletrico M4 800 W - Patinete Bolin M4 Com Assento` (46371671703), `Com Assento
    Suspensao Dupla 800W Trailforge-T1 Patinete Eletrico` (58271772143) e os dois
    `Patinete Eletrico Dobravel 800W 48V 10Ah Com Assento` (58270465799 e
    58207244583) —, mais capa e almofada de assento. Nesta loja o assento e
    ACESSORIO de patinete antes de ser atributo de scooter. `placa`, `emplacav` e
    `selim` tambem ficaram fora, por ausencia: ZERO ocorrencia nos 179 titulos
    colhidos, e lista POSITIVA que aceita palavra nao medida admite o
    desconhecido, que e o avesso da assimetria deste portao.

    O CUSTO DELA VAI DITO, porque e o lado caro da escolha (30.8): com esta trava
    o degrau 1 da `scooter eletrica` cai de 2 que entram para ZERO em 11/12/2026,
    e a consulta fica MAIS LONGE do piso de 3 da 30.2, nao mais perto. O caminho
    de compra que sobra para ela e o Mercado Livre, onde a 25.6 exige clique
    humano — que e o desfecho `SAI DA SERIE` ja pre-registrado nela.

    ELA E A ULTIMA A DECIDIR, DEPOIS DAS `RECUSAS`, de proposito: assim ela so
    pode tirar o que passava, nunca TROCAR o nome de uma recusa que ja existia —
    e a prova da 25.9 (*"regua antiga sobre o banco antigo e a nova sobre o
    novo, anuncio por anuncio, com a contagem de quantos vereditos mudaram"*)
    sai limpa, com os vereditos mudados sendo exatamente os anuncios que a trava
    nova barra. A ferramenta que faz essa prova e
    `ferramentas/aplicar-regua-de-relevancia.py`.
    """
    t = normalizar(titulo)
    atendidas = []

    for palavra in exige_todas:
        if not _contem(t, palavra):
            return (False, 'fora_da_familia', palavra, atendidas)
        atendidas.append(palavra)

    if exige_alguma:
        achou = next((p for p in exige_alguma if _contem(t, p)), None)
        if not achou:
            return (False, 'sem_qualificador', ' ou '.join(exige_alguma), atendidas)
        atendidas.append(achou)

    onde_o_produto = _onde(t, substantivo or exige_todas[0])

    for nome, palavras in RECUSAS:
        if nome in recusas_desligadas:
            continue
        for palavra in palavras:
            onde = _onde(t, palavra)
            if onde < 0:
                continue
            if nome in POR_POSICAO and 0 <= onde_o_produto < onde:
                continue              # e peca DO veiculo, nao o produto a venda
            return (False, nome, palavra, atendidas)

    # A TRAVA DA CABECA DE OUTRA FAMILIA — ver o docstring. Ela e a ULTIMA, e
    # `onde_o_produto` aqui nunca e -1: `exige_todas` ja provou que o
    # substantivo esta no titulo (ele e `exige_todas[0]` quando a consulta nao
    # o declara por nome).
    for palavra in cabeca_de_outra_familia:
        onde = _onde(t, palavra)
        if 0 <= onde < onde_o_produto:
            return (False, 'outra_familia_na_cabeca', palavra, atendidas)

    # A EXIGENCIA POSITIVA DE FORMA — ver o docstring. Ela e a ULTIMA de todas,
    # pelo mesmo motivo que a trava da cabeca e a penultima: assim ela so pode
    # TIRAR o que passava, e nunca trocar o NOME de uma recusa que ja existia —
    # que e exatamente o que `aplicar-regua-de-relevancia.py --conferir` REPROVA.
    # Ela NAO esta junto das outras duas exigencias positivas por isso, e nao por
    # simetria de leitura: ali, um acessorio sem a declaracao de forma sairia
    # como `sem_declaracao_de_forma` em vez de `acessorio`, e a prova da 25.9
    # mediria a diferenca errada.
    if declaracao_de_forma:
        achou = next((p for p in declaracao_de_forma if _contem(t, p)), None)
        if not achou:
            return (False, 'sem_declaracao_de_forma',
                    ' ou '.join(declaracao_de_forma), atendidas)
        atendidas.append(achou)

    return (True, None, None, atendidas)


def julgar_declaracao(titulo, familia, sem_cabeca_de_outra_familia=False,
                      sem_declaracao_de_forma=False):
    """`julgar` lendo a DECLARACAO da consulta, e ela e a unica traducao dela.

    POR QUE ELA EXISTE, E E A 20.7 AO PE DA LETRA: ate 16/11/2026 a traducao de
    `familia` (o dicionario do `consultas-de-produto.json`) para os argumentos
    do `julgar` estava escrita DUAS vezes dentro do `coletar-por-consulta.py` —
    uma no `julgar_oferta`, que grava o veredito, e outra no `conferir()`, que
    o confere. Duas declaracoes do mesmo fato comecam iguais e so uma sobe: a
    trava nova de `cabeca_de_outra_familia` entraria numa delas, e o portao que
    confere o banco ficaria conferindo com a regua velha — ou seja, aprovando.

    `sem_cabeca_de_outra_familia=True` devolve o veredito da REGUA ANTIGA, sem
    nenhuma copia do codigo antigo: e com ele que a prova da 25.9 e feita.

    `sem_declaracao_de_forma=True` faz o mesmo pela trava de 11/12/2026, e os
    dois ANDAM JUNTOS na prova da 25.9: `aplicar-regua-de-relevancia.py` desliga
    as duas para ter a regua base. Cada trava declarada que nascer daqui para
    frente precisa da sua linha aqui, senao a ferramenta da prova deixa de medir
    a diferenca em vez de medir a diferenca errada — e o docstring dela ja avisa
    disso com estas palavras.
    """
    return julgar(
        titulo,
        exige_todas=tuple(familia['exige_todas']),
        exige_alguma=tuple(familia.get('exige_alguma') or ()),
        recusas_desligadas=tuple(familia.get('recusas_desligadas') or ()),
        substantivo=familia.get('substantivo'),
        cabeca_de_outra_familia=(
            () if sem_cabeca_de_outra_familia
            else tuple(familia.get('recusa_cabeca_de_outra_familia') or ())),
        declaracao_de_forma=(
            () if sem_declaracao_de_forma
            else tuple(familia.get('exige_declaracao_de_forma') or ())))


# ---------------------------------------------------------------------------
# A CONTAGEM DO ROTULO DE POTENCIA — o numero proprio desta ilha
#
# O `VOZ.md` escreve a tese em uma linha: "O numero grande no anuncio as vezes e
# o pico do motor. O que conta para a regra e a potencia nominal". Esta funcao
# conta, nos titulos colhidos, quantos declaram watt e quantos dizem qual dos
# dois watts e aquele. E a mesma distincao que o banco desta ilha guarda em
# `potencia_declarada_sem_rotulo_w`, agora medida na vitrine.
#
# Ela NAO atribui o watt a `potencia_nominal_w` de ninguem: a 10 do contrato e o
# `niveis_minimos_por_campo` do esquema exigem nivel 5 ou melhor nesse campo, e
# titulo de anuncio e nivel 6. O que sai daqui e uma CONTAGEM sobre titulos,
# nunca um dado tecnico atribuido a um veiculo.
# ---------------------------------------------------------------------------
PADRAO_WATT = re.compile(r'(\d{2,5})\s*w\b')
PADRAO_NOMINAL = re.compile(r'\bnominal\b')
# `peak` ENTRA AO LADO DE `pico` EM 25/12/2026, pelo item 3 do despacho da ronda
# daquele dia, que nomeia a vizinhanca de "pico"/"peak" com estas duas palavras.
# Medido antes de entrar, para nao mudar nada as cegas: nos 179 titulos do banco
# de hoje ha ZERO ocorrencia de `peak` e ZERO de `nominal`, entao esta linha nao
# move um registro sequer hoje — ela existe para o titulo em ingles que a
# proxima colheita trouxer.
PADRAO_PICO = re.compile(r'\b(?:pico|peak)\b')

# A JANELA DA VIZINHANCA, EM CARACTERES DA CADEIA NORMALIZADA. `7500w pico` tem
# um espaco entre a unidade e a palavra; `pico 1000w` tem um do outro lado;
# `pico: 1000w` tem dois. Seis e o que cabe entre a unidade e a palavra com
# pontuacao e espaco no meio, e NAO cabe o que ha entre os dois watts do titulo
# que pagou este conserto (sao 56 caracteres entre o `pico` e o `4000w` do
# VYRON, medidos no titulo real e nao estimados).
JANELA_DO_ROTULO = 6

# O VOCABULARIO DO ROTULO MORA AQUI, E ELE E DECLARADO EM VEZ DE REPETIDO
# (25/12/2026). Esta lista nasceu de um defeito que eu mesma medi na mesma
# passada em que o valor novo entrou: `gerar-vitrine-de-produto.py` somava o
# proprio `dizem_qual` com a tupla `('nominal', 'pico', 'os_dois')` escrita a
# mao, e o `coletar-por-consulta.py` somava o dele com outra copia da mesma
# lista. Com o valor novo gravado no banco, a pagina da moto foi GERADA dizendo
# `dizem qual 0` enquanto o `resumo` do banco dizia **1** — as duas metades da
# mesma pagina discordando, que e a 20.7 ao pe da letra, pega antes do ar por um
# minuto. Quem acrescentar rotulo novo acrescenta aqui, e as duas contas o
# herdam no mesmo commit.
ROTULOS_DE_POTENCIA = ('sem_watt', 'watt_sem_rotulo', 'nominal', 'pico',
                       'pico_e_outro_watt', 'os_dois')
ROTULOS_QUE_DIZEM_QUAL_WATT = ('nominal', 'pico', 'pico_e_outro_watt', 'os_dois')


def watts_do_titulo(titulo):
    """TODOS os numeros de watt do titulo, cada um com a vizinhanca medida.

    Devolve uma tupla de dicionarios, na ordem em que aparecem:
    `{'w', 'inicio', 'fim', 'no_original', 'perto_de_pico', 'perto_de_nominal'}`.

    POR QUE ELA EXISTE, E E DEFEITO MEDIDO NO AR EM 25/12/2026. A ronda daquele
    dia leu `/veiculos/moto-eletrica/` como um leitor le e achou o cartao do
    VYRON afirmando *"declara o watt de pico — o nominal, que e o que vale para
    a regra, NAO APARECE"* duas linhas abaixo do titulo que a propria pagina
    imprime: *"VYRON Moto Eletrica Cross GT600 7500W Pico 72V 30Ah Off Road
    Trilha Adulto 4000W Freio Hidraulico"*. **O nominal aparece: e o 4000W.** A
    causa estava aqui — `rotulo_de_potencia` perguntava se a PALAVRA `pico`
    existia no titulo e nunca quantos NUMEROS de watt havia, entao o segundo
    watt era invisivel para a regua e a pagina publicava a ausencia dele.

    ELA NAO ATRIBUI WATT A NINGUEM, pelo mesmo motivo escrito acima: titulo de
    anuncio e nivel 6. O que sai daqui e a POSICAO dos numeros e a medida da
    vizinhanca — quem le decide o rotulo, e o rotulo e sobre o titulo, nunca
    sobre o veiculo.
    """
    t = normalizar(titulo)
    achados = []
    for m in PADRAO_WATT.finditer(t):
        antes = t[max(0, m.start() - JANELA_DO_ROTULO):m.start()]
        depois = t[m.end():m.end() + JANELA_DO_ROTULO]
        vizinhanca = antes + ' ' + depois
        achados.append({
            'w': m.group(1),
            'inicio': m.start(),
            'fim': m.end(),
            # A PROCEDENCIA SE RECORTA DO ORIGINAL, nunca da cadeia normalizada:
            # e a licao de 10/11/2026 desta mesma regua, onde o `title` do `<td>`
            # servia `suporta ate 150kg` para um anuncio que escreve `Suporta
            # Ate 150kg` e a procedencia prometida nao se conferia.
            'no_original': pedaco_do_original(titulo, m.start(), m.end()),
            'perto_de_pico': bool(PADRAO_PICO.search(vizinhanca)),
            'perto_de_nominal': bool(PADRAO_NOMINAL.search(vizinhanca)),
        })

    return tuple(achados)


def rotulo_de_potencia(titulo):
    """'sem_watt' | 'watt_sem_rotulo' | 'nominal' | 'pico' | 'pico_e_outro_watt' | 'os_dois'."""
    t = normalizar(titulo)
    watts = watts_do_titulo(titulo)
    if not watts:
        return 'sem_watt'
    nominal = bool(PADRAO_NOMINAL.search(t))
    pico = bool(PADRAO_PICO.search(t))
    if nominal and pico:
        return 'os_dois'
    if nominal:
        return 'nominal'
    if pico:
        # O GATILHO E "MAIS DE UM WATT", E ELE E MAIS LARGO DO QUE O DESPACHO
        # PEDIU — de proposito, e a medicao que decidiu esta linha esta na
        # bateria logo abaixo. O item 3 pede o valor novo *"havendo um [watt]
        # fora da vizinhanca de pico/peak"*; aplicado ao pe da letra ele deixa
        # de pe o caso `800W Pico 1000W`, que ja estava na bateria desta regua
        # desde que ela nasceu: ali a palavra `Pico` fica ENTRE os dois numeros
        # e os DOIS caem na vizinhanca dela, entao nenhum esta "fora" e a pagina
        # continuaria publicando que o nominal nao aparece — com o 800W impresso
        # na linha de cima. A natureza do defeito e a mesma nos dois: o titulo
        # declara mais de um watt e a pagina afirma a ausencia de um deles.
        # `watts_do_titulo` mede a vizinhanca de cada um e deixa a medicao na
        # mesa para quem precisar dela; o rotulo so pergunta quantos sao.
        return 'pico_e_outro_watt' if len(watts) > 1 else 'pico'

    # O ESPELHO DESTE CASO EXISTE E NAO NASCE AQUI, dito para ninguem o procurar
    # depois: titulo com a palavra `nominal` e um segundo watt sem rotulo cai em
    # `nominal`, e a frase da pagina para ele e verdadeira do mesmo jeito ("declara
    # a potencia nominal"). Nao ha defeito medido no ar nesse lado — sao ZERO os
    # titulos deste banco com a palavra `nominal` —, e a 31.2 proibe regua nova
    # sem defeito medido.
    return 'watt_sem_rotulo'


# ---------------------------------------------------------------------------
# A CARGA QUE O ANUNCIO DECLARA — o terceiro numero da ilha, lido do titulo
#
# O `PROMPT.md` desta ilha diz que o nicho e "acertar os TRES numeros antes de
# comprar": potencia e velocidade (a F1), bateria (a F2) e CARGA MAXIMA (a F3).
# A F3 nao vai ao ar: `carga_max_kg` esta declarado em TRES registros do banco e
# os tres sao `rascunho` — a escada de compra inteira devolveu zero oferta nos
# tres, remedido em 03/11/2026. Entao a pergunta "aguenta o meu peso?" nao tinha
# NENHUMA resposta no site, e tinha dado para responder: o titulo do anuncio.
#
# O DEFEITO MEDIDO QUE FEZ ESTA FUNCAO NASCER (03/11/2026, no ar):
# `/veiculos/patinete-eletrico/` servia, na dobra "Qual escolher", a frase
# declarada *"a carga maxima declarada e o primeiro filtro, e ela QUASE NUNCA
# ESTA NO TITULO"* — e naquele instante SEIS dos DEZESSEIS anuncios publicados
# naquela pagina a declaravam no titulo, de 60 a 150 kg. Prosa escrita a mao
# afirmando o estado do catalogo: a cicatriz que o `REGISTRO.md` de 29/10 ja
# tinha nomeado nesta ilha com estas palavras — **prosa que afirma o estado do
# banco e numero digitado em outro traje**. A frase saiu e virou contagem.
#
# ELA NAO ATRIBUI `carga_max_kg` A NINGUEM, pelo mesmo motivo que
# `rotulo_de_potencia` nao atribui watt: titulo de anuncio e nivel 6 e o
# `niveis_minimos_por_campo` do esquema exige melhor nesse campo. O que sai daqui
# e uma CONTAGEM sobre titulos e uma FAIXA do que os vendedores declaram.
#
# A LIGACAO E OBRIGATORIA, E ISSO E A REGRA INTEIRA. `kg` solto no titulo e
# AMBIGUO entre a carga que o veiculo aguenta e o peso do PROPRIO veiculo — e as
# duas aparecem em titulo de patinete ("dobravel 12kg" e "ate 120kg"). Ler kg
# solto como carga maxima publicaria o peso do aparelho como se fosse o limite
# de quem sobe nele, numa pagina que diz "passar da carga maxima deixa a solda do
# guidao mais perto de ceder". Entao o numero so e lido quando uma palavra de
# CAPACIDADE o liga: `capacidade`, `suporta`, `suporte`, `aguenta`, `carga`,
# `peso maximo`, `maximo`, `max`, `ate`.
# O CASO REAL QUE A REGRA DEIXA DE FORA DE PROPOSITO, e ele estava na coleta de
# hoje: `patinete eletrico 350w 10ah 120kg autonomia 30km dobravel` — `120kg`
# solto, entre a amperagem e a autonomia. Quase certamente e carga, e "quase
# certamente" nao e procedencia (secao 8). Ele entra na contagem como NAO
# DECLARADO, e a pagina nao perde nada: ele continua nomeado na tabela.
#
# AS BORDAS SAO ASSIMETRICAS, CADA UMA PELO QUE PROTEGE — a licao de 03/11 desta
# mesma regua, onde `\b` depois de LETRA deixou passar `Capacete1`:
#   - a da ESQUERDA, na palavra que liga, e `\b` estrita: `ate` nao pode casar
#     dentro de outra palavra.
#   - a da DIREITA, depois de `kg`, e `(?![a-z])`, e NAO `(?![a-z0-9])`: ela
#     barra `90kgf` (kgf e forca, nao massa) e DEIXA PASSAR `150kg1`, a
#     enumeracao do vendedor. A primeira versao desta linha escreveu
#     `(?![a-z0-9])` e o caso do `150kg1` do autoteste a REPROVOU na primeira
#     passada — o mesmo buraco que o `Capacete1` abriu hoje nesta regua, do
#     outro lado. A diferenca com `aro 20`/`aro 200` da regua de recusa e que
#     la o digito vem DENTRO da medida e a MUDA; aqui ele vem depois da UNIDADE
#     e nao pode mudar nada.
# ---------------------------------------------------------------------------
PALAVRAS_DE_CAPACIDADE = ('capacidade', 'suporta', 'suporte', 'aguenta',
                          'carga', 'peso maximo', 'maximo', 'max', 'ate')

# Entre a palavra que liga e o numero cabe pouco: `suporta ate 150kg` tem 4
# caracteres no meio, `capacidade de carga 120kg` tem 10. O teto de 14 e o que
# separa a ligacao de uma coincidencia a meia frase de distancia, e ele esta
# medido contra os titulos reais da coleta nos casos do autoteste.
PADRAO_CARGA = re.compile(
    r'\b(?:' + '|'.join(p.replace(' ', r'\s+') for p in PALAVRAS_DE_CAPACIDADE)
    + r')[^0-9]{0,14}(\d{2,3})\s*(?:kg|quilos?)(?![a-z])')

PADRAO_KG_SOLTO = re.compile(r'(\d{2,3})\s*(?:kg|quilos?)(?![a-z])')


def carga_declarada(titulo):
    """`(valor_kg, porque, porque_e_citacao)`. Nunca atribui campo tecnico.

    `porque` vai para o `title` do `<td>` da coluna de carga, e ele e UMA DE
    DUAS COISAS — por isso o terceiro valor existe e e DECLARADO, nunca
    inferido por quem recebe:

      - `porque_e_citacao=True`: e o PEDACO LITERAL DO TITULO que sustenta o
        numero, recortado do titulo ORIGINAL. Procedencia que se confere
        abrindo o anuncio e procurando a cadeia.
      - `porque_e_citacao=False`: e UMA FRASE NOSSA, explicando por que a ilha
        nao afirma a carga. Vai na voz do leitor, acentuada, porque e a ilha
        falando.

    OS DOIS DEFEITOS QUE FIZERAM ESTA ASSINATURA MUDAR, medidos no ar em
    10/11/2026 as 16h3xZ nas duas paginas de familia:

      (1) O pedaco saia da cadeia NORMALIZADA: `/veiculos/patinete-eletrico/`
          servia `suporta ate 150kg` num anuncio que escreve
          `Suporta Até 150kg`. Procedencia que nao se acha no anuncio nao e
          procedencia, e o comentario do gerador prometia que se achava.
      (2) As duas saidas sem numero devolviam FRASE NOSSA em portugues sem
          acento — `o titulo nao declara nenhum kg`, servido NOVE vezes na
          pagina do patinete e SEIS na da bicicleta —, enquanto o comentario
          que as imprimia declarava, letra por letra, *"nunca uma frase
          nossa"*. O codigo dizia uma coisa e servia a outra, e nenhum portao
          lia o texto de ATRIBUTO.
    """
    t, _ = normalizar_mapeado(titulo)
    m = PADRAO_CARGA.search(t)
    if m:
        # O PEDACO SAI DO ORIGINAL, nunca da cadeia normalizada: e o unico jeito
        # de a cadeia servida existir dentro do anuncio.
        return (int(m.group(1)),
                pedaco_do_original(titulo, m.start(), m.end()),
                True)
    solto = PADRAO_KG_SOLTO.search(t)
    if solto:
        return (None, 'o título diz %r e nenhuma palavra de capacidade liga esse '
                      'número à carga: kg solto é ambíguo entre o que o veículo '
                      'aguenta e o peso do próprio veículo'
                      % pedaco_do_original(titulo, solto.start(), solto.end()),
                False)

    return (None, 'o título não declara nenhum kg', False)


# ---------------------------------------------------------------------------
# O PIVO DA F1 LIDO DO TITULO — e a leitura mais ASSIMETRICA desta ilha
#
# Nasceu de um defeito MEDIDO NO AR em 04/11/2026: a camada declarada de
# `/veiculos/bicicleta-eletrica/` servia, escrito a mao, *"quase toda a faixa de
# baixo e dobravel, de PEDAL ASSISTIDO (...); o topo da faixa e a que tem
# ACELERADOR e motor forte"*. Naquele instante, dos SEIS anuncios que aquela
# pagina publica, ZERO declarava acelerador e ZERO declarava nao ter um.
#
# E ISTO NAO E "numero velho na prosa": e a prosa afirmando o PIVO. A seção 3 da
# `dados/especificacao-calculadoras.md` e literal — *"o enum de `acelerador` e
# pivo da F1, entao ele NAO aceita nulo silencioso: ficha sem a informacao grava
# `nao_declarado` (...) e NUNCA cai no lado 'so pedal assistido' por omissao"*. A
# camada declarada fazia em PROSA exatamente o que o esquema proibe no BANCO, e
# na metade que decide se a pessoa precisa de habilitacao.
#
# A REGRA, e ela e assimetrica DE PROPOSITO, cada lado pelo que ele afirma:
#
#   - `manual` (TEM acelerador): a palavra no titulo basta. Quem escreve
#     "acelerador" esta vendendo o acelerador; ninguem o anuncia por engano.
#   - `so_pedal_assistido`: a palavra "pedal assistido" NAO basta, e e aqui que
#     esta o buraco que ninguem via. Ter pedal nao exclui ter acelerador — a
#     maioria das bicicletas eletricas tem os dois. So declara este lado o
#     titulo que NEGA o acelerador ("sem acelerador", "somente pedal assistido",
#     "apenas pedal assistido"). E a regra do esquema aplicada a camada do
#     titulo: nunca por omissao.
#   - `pedal tripulado`, que esta em DOIS titulos reais desta coleta, nao declara
#     nada: e traducao de maquina de "pedal assisted", e atribuir sentido a uma
#     frase truncada e a familia do `kg` solto — "quase certamente" nao e
#     procedencia.
#
# O que sai daqui e CONTAGEM, nunca campo tecnico: titulo e nivel 6, e
# `niveis_minimos_por_campo` exige melhor para `acelerador`.
# ---------------------------------------------------------------------------
NEGA_O_ACELERADOR = ('sem acelerador', 'somente pedal assistido',
                     'apenas pedal assistido', 'so pedal assistido',
                     'sem manopla de aceleracao')

TEM_ACELERADOR = ('acelerador', 'aceleracao', 'throttle')


def declaracao_do_pivo(titulo):
    """(lado, pedaco_do_titulo) ou (None, motivo). Nunca atribui `acelerador`.

    `lado` e 'manual' ou 'so_pedal_assistido'. O pedaco do titulo e a
    procedencia — se confere abrindo o anuncio, e nao e uma frase nossa.
    """
    t = normalizar(titulo)
    # A NEGACAO VEM PRIMEIRO: "somente pedal assistido, sem acelerador" tem a
    # palavra `acelerador` dentro dela, e ler a ordem inversa classificaria como
    # `manual` o titulo que diz o contrario.
    for termo in NEGA_O_ACELERADOR:
        i = _onde(t, termo)
        if i >= 0:
            return ('so_pedal_assistido', t[i:i + len(normalizar(termo))])
    for termo in TEM_ACELERADOR:
        i = _onde(t, termo)
        if i >= 0:
            return ('manual', t[i:i + len(normalizar(termo))])
    if _contem(t, 'pedal assistido') or _contem(t, 'pedal tripulado'):
        return (None, 'fala de pedal e nao diz se tem acelerador: ter pedal nao '
                      'exclui ter acelerador, e e o acelerador que decide a categoria')

    return (None, 'o titulo nao diz se tem acelerador')


def contagem_do_pivo(anuncios_que_servem):
    """(declaram, com_acelerador, so_pedal) sobre os titulos que a pagina publica."""
    com, so = 0, 0
    for a in anuncios_que_servem:
        lado = declaracao_do_pivo(a['titulo'])[0]
        if lado == 'manual':
            com += 1
        elif lado == 'so_pedal_assistido':
            so += 1

    return (com + so, com, so)


# ---------------------------------------------------------------------------
# O DOBRAVEL, e ele esta aqui porque a frase falsa de 04/11 tinha DUAS metades:
# a do pivo (acima, grave) e a do dobravel (contavel e nao contada). A palavra
# esta no titulo ou nao esta — e esta e a leitura mais simples desta regua, com
# a MESMA borda assimetrica das outras: `dobravel` casa `dobravel1` e nao casa
# `dobravelmente`.
# ---------------------------------------------------------------------------
DOBRAVEL = ('dobravel', 'dobraveis', 'plegable')


def declara_dobravel(titulo):
    t = normalizar(titulo)
    for termo in DOBRAVEL:
        i = _onde(t, termo)
        if i >= 0:
            return (True, t[i:i + len(termo)])

    return (False, 'o titulo nao diz dobravel')


def contagem_do_dobravel(anuncios_que_servem):
    return sum(1 for a in anuncios_que_servem if declara_dobravel(a['titulo'])[0])


# ---------------------------------------------------------------------------
# O PAR DE ENTRADA DA F2 — TENSAO E AMPERAGEM, LIDOS DO TITULO (04/11/2026)
#
# POR QUE ESTA REGUA NASCEU, e a causa esta no AR: a camada declarada de
# `/veiculos/bicicleta-eletrica/` mandava a pessoa "olhar a tensao e a
# amperagem" e emendava, escrito a mao, que bateria pequena em cidade de ladeira
# "e a RECLAMACAO MAIS COMUM de quem compra sem fazer essa conta". Esta ilha
# nunca mediu reclamacao nenhuma: a frase era um RANQUEAMENTO inventado, servido
# o dia inteiro ao lado de uma instrucao correta.
#
# E O NUMERO QUE ELA DEVIA DIZER ESTAVA A UM `grep` DE DISTANCIA: dos 22
# anuncios que esta ilha publica, ZERO declara os dois no titulo — 1 de 6 e 1 de
# 16 declaram so a TENSAO, e nenhum declara a amperagem. A pagina manda usar uma
# calculadora cujas duas entradas a propria vitrine nao entrega, e e a tese da
# ilha outra vez: "todos falam, ninguem calcula".
#
# A LEITURA E DE UNIDADE E NUNCA DE NUMERO SOLTO: `48v` e tensao, `10ah` e
# amperagem, e `350W 36V` tem as duas unidades no mesmo titulo sem uma vir da
# outra. A borda e a mesma assimetria das outras reguas deste arquivo: digito
# colado a esquerda DERROTA (`1048v` nao e tensao), letra colada a direita
# DERROTA (`48va` nao e), e digito colado a direita idem.
TENSAO = re.compile(r'(?<![0-9a-z])(\d{2,3})\s?v(?![0-9a-z])')
AMPERAGEM = re.compile(r'(?<![0-9a-z])(\d{1,3}(?:[.,]\d)?)\s?ah(?![0-9a-z])')


def declaracao_do_par_da_f2(titulo):
    """(tem_tensao, tem_amperagem, pedaco_ou_motivo) sobre o TITULO.

    O pedaco e a procedencia: confere abrindo o anuncio, e nao e frase nossa.
    """
    t = normalizar(titulo)
    mv, ma = TENSAO.search(t), AMPERAGEM.search(t)
    if mv and ma:
        return (True, True, '%s + %s' % (mv.group(0).strip(), ma.group(0).strip()))
    if mv:
        return (True, False, mv.group(0).strip() + ' (sem amperagem)')
    if ma:
        return (False, True, ma.group(0).strip() + ' (sem tensao)')

    return (False, False, 'o titulo nao declara tensao nem amperagem')


def contagem_do_par_da_f2(anuncios_que_servem):
    """(os_dois, so_tensao, so_amperagem) sobre os titulos que a pagina publica."""
    dois = so_v = so_ah = 0
    for a in anuncios_que_servem:
        v, ah, _ = declaracao_do_par_da_f2(a['titulo'])
        if v and ah:
            dois += 1
        elif v:
            so_v += 1
        elif ah:
            so_ah += 1

    return (dois, so_v, so_ah)


def faixa_de_carga(anuncios_que_servem):
    """(quantos_declaram, menor, maior) sobre os titulos que a pagina publica."""
    valores = sorted(v for v in (carga_declarada(a['titulo'])[0]
                                 for a in anuncios_que_servem)
                     if v is not None)
    if not valores:
        return (0, None, None)

    return (len(valores), valores[0], valores[-1])


# ---------------------------------------------------------------------------
# O MARCADOR DE CAMPANHA NA CABECA DO TITULO, E ELE NAO E ADIVINHADO: QUEM O
# PROVA E A PROPRIA LOJA (16/11/2026)
#
# Medido em `/veiculos/moto-eletrica/`, a pagina que nasceu na manha do mesmo
# dia. A loja `francyellenoliveira` anunciava o MESMO veiculo DUAS vezes, e os
# dois titulos eram iguais menos a cabeca:
#
#   "11.11 Moto Eletrica Adulto Panda A4 ... Capacidade De Carga 150kg"  R$ 1.096,38
#   "Moto Eletrica Adulto Panda A4 ... Capacidade De Carga 150kg"        R$ 1.522,76
#
# E A PAGINA PUBLICAVA `11.11` COMO NOME DO VEICULO no primeiro cartao, que e o
# espaco mais caro da tela. E a familia do item 1 do despacho de 09/11/2026,
# que servia identificador de repositorio como nome de produto, num traje novo:
# aqui o identificador e de CAMPANHA da loja.
#
# A PROVA DE QUE `11.11` NAO E NOME NAO E NOSSA. Esta ilha nao afirma semelhanca
# entre titulos — a 25.9 ja mediu o que isso custa, e o comentario de
# `escolher_carrossel` no gerador recusa deduplicar "oferta equivalente"
# justamente por isso. O que se afirma aqui e mais fraco e mais forte ao mesmo
# tempo: **o vendedor escreveu as duas formas**, uma com o marcador e outra sem,
# com o resto identico. Quem declarou que `11.11` nao faz parte do nome foi ele.
#
# A REGUA E ESTREITA DE PROPOSITO, E E A FORMA QUE A DECIDE: a cabeca sai so
# quando ela e um PAR DE NUMEROS separado por ponto, barra ou hifen — a forma da
# data de campanha do varejo brasileiro (`11.11`, `12.12`, `9.9`, `11/11`) — e
# quando sobra nome comecando por letra. Com isso:
#
#   "1000W Moto Eletrica ..."        -> intacto (tem letra na cabeca)
#   "48V 20Ah Patinete ..."          -> intacto (tem letra na cabeca)
#   "2 Unidades de Capacete ..."     -> intacto (`2` nao e par de numeros)
#   "2026 Patinete ..."              -> intacto (`2026` nao e par de numeros)
#   "11.11 Moto Eletrica Panda A4"   -> marcador `11.11`
#
# O caso do `2 Unidades` e o que mandou a regua ser de FORMA e nao de "cabeca
# sem letra": aquele `2` E o produto (quantidade), e cortar o numero da frente
# dele publicaria "Unidades de Capacete" como nome. Errar para o lado de NAO
# mexer no nome e o lado barato — nome encurtado demais e a ilha reescrevendo o
# produto da loja, que e pior que o marcador aparecendo na tela.
# ---------------------------------------------------------------------------
FORMA_DO_MARCADOR = re.compile(r'^\d{1,2}(?:[./-]\d{1,2})+$')

# O que pode cercar o marcador sem fazer parte dele: a loja escreve "11.11 |",
# "11.11 -" e "11.11:" com a mesma intencao.
BORDA_DO_MARCADOR = ' \t|:·-\u2013\u2014'


def marcador_de_campanha(titulo):
    """`(marcador, nome)` — o marcador de campanha da cabeca, e o nome sem ele.

    Sem marcador devolve `('', titulo)`: a ausencia e o caso comum e ela nao e
    um erro. O nome devolvido e o do VENDEDOR, com acento e caixa dele — a unica
    coisa que esta funcao faz e tirar da frente o que ele mesmo provou nao ser
    nome (ver o comentario acima).
    """
    bruto = titulo or ''
    i = 0
    while i < len(bruto) and not bruto[i].isalpha():
        i += 1
    cabeca, nome = bruto[:i], bruto[i:].strip()
    miolo = cabeca.strip(BORDA_DO_MARCADOR)
    if not nome or not FORMA_DO_MARCADOR.match(miolo):
        return ('', bruto.strip())

    return (miolo, nome)


def nome_do_anuncio(titulo):
    """O nome que a TELA publica: o titulo da loja sem o marcador de campanha."""
    return marcador_de_campanha(titulo)[1]


def chave_de_oferta_da_loja(titulo):
    """A identidade de uma oferta DENTRO DE UMA LOJA SO, e nunca entre lojas.

    Duas lojas com titulos iguais NAO sao o mesmo produto para esta ilha, e isso
    nao e cautela vazia: a 25.9 mediu a chave `MAXSHOT` devolvendo pelicula de
    Zenfone e `Honeywhale` devolvendo bolsa. O que esta chave serve e para a
    pergunta estreita que tem resposta medida — *a mesma loja esta anunciando
    duas vezes a mesma coisa?* —, e quem responde e o vendedor, que escreveu os
    dois titulos.

    A chave e o nome sem o marcador, normalizado (sem acento, minuscula) e com o
    espaco colapsado. Nada de reordenar palavra, nada de casar por pedaco: duas
    cadeias iguais ou nada.
    """
    return ' '.join(normalizar(nome_do_anuncio(titulo)).split())


# ---------------------------------------------------------------------------
# AUTOTESTE — e os casos sao titulos REAIS da medicao de 29/10/2026
# ---------------------------------------------------------------------------
PATINETE = dict(exige_todas=('patinete', 'eletric'), exige_alguma=QUALIFICADOR_ADULTO,
                substantivo='patinete')
BICICLETA = dict(exige_todas=('bicicleta', 'eletric'), exige_alguma=QUALIFICADOR_ADULTO,
                 substantivo='bicicleta')
# A familia da `moto eletrica`, que ainda nao tem pagina: ela entra no autoteste
# porque os dois casos de brinquedo que declaram `Adultos` sao motos.
MOTO = dict(exige_todas=('moto', 'eletric'), exige_alguma=QUALIFICADOR_ADULTO,
            substantivo='moto')

# AS TRES FAMILIAS COM A LISTA DE CABECA DE 16/11/2026, para o autoteste
# exercer a trava nova. A lista de verdade mora no `consultas-de-produto.json`;
# aqui ela e repetida so para o caso de teste, como as outras tres acima.
# A FAMILIA DA `scooter eletrica`, QUE AINDA NAO TEM PAGINA, COM E SEM A TRAVA
# DE 11/12/2026. A declaracao de verdade mora no `consultas-de-produto.json`;
# aqui ela e repetida so para o caso de teste, como as outras.
SCOOTER = dict(exige_todas=('scooter', 'eletric'), exige_alguma=QUALIFICADOR_ADULTO,
               substantivo='scooter',
               recusa_cabeca_de_outra_familia=('bicicleta', 'patinete'))
SCOOTER_COM_FORMA = dict(SCOOTER,
                         exige_declaracao_de_forma=('cnh', 'ciclomotor', '72v'))

MOTO_COM_CABECA = dict(MOTO, recusa_cabeca_de_outra_familia=('bicicleta', 'patinete'))
BICICLETA_COM_CABECA = dict(BICICLETA, recusa_cabeca_de_outra_familia=('patinete', 'moto'))
PATINETE_COM_CABECA = dict(PATINETE, recusa_cabeca_de_outra_familia=('bicicleta', 'moto'))

CASOS = (
    # (titulo, familia, serve_esperado, recusa_esperada)
    # ---- A EXIGENCIA POSITIVA DE FORMA (opcao (a) do despacho de 11/12/2026)
    # OS DOIS TITULOS REAIS QUE PAGARAM A TRAVA, colhidos em 11/12/2026 na chave
    # `scooter eletrica adulto` (60 ofertas, 3 de 3 paginas): os UNICOS dois que
    # a regua aprovou em CINCO medicoes desta consulta, e os dois sao dobraveis
    # de 60 kg e 150 kg — a forma do patinete de pe.
    ('Scooter Elétrico 150W Adulto – Estrutura Dobrável e Suporte 60kg',
     SCOOTER_COM_FORMA, False, 'sem_declaracao_de_forma'),
    ('Scooter Elétrico 550W para Adultos – Dobrável Suporta até 150kg Bateria Potente',
     SCOOTER_COM_FORMA, False, 'sem_declaracao_de_forma'),
    # E A METADE QUE FAZ O AUTOTESTE MEDIR CONSERTO (20.8): sem a trava, os
    # MESMOS dois SERVEM. Autoteste em que a regua velha e a nova concordam nao
    # mede nada — e eram justamente estes dois que a passada de 11/12 contou
    # como `2 que entram`.
    ('Scooter Elétrico 150W Adulto – Estrutura Dobrável e Suporte 60kg',
     SCOOTER, True, None),
    ('Scooter Elétrico 550W para Adultos – Dobrável Suporta até 150kg Bateria Potente',
     SCOOTER, True, None),
    # O MUNDO QUE TEM DE PASSAR, e os dois titulos sao REAIS e estao NO AR hoje:
    # sao o 2o e o 3o cartao de `/veiculos/moto-eletrica/`, os dois veiculos
    # SENTADOS que esta ilha serve. Trava positiva que nao deixa passar o produto
    # certo nao e trava, e sim a pagina fechada por outro nome.
    ('Scooter (Bike) Elétrica Foston X15 Max (X13 EX) 1000w 32km/h Moto Elétrica '
     'Adulto Bateria Litio Painel Led - SEM CNH',
     SCOOTER_COM_FORMA, True, None),
    ('Scooter Moto Elétrica 1000w Adulto Sem Cnh Bluetooth Ré',
     SCOOTER_COM_FORMA, True, None),
    # E O PATINETE COM ASSENTO, QUE E A RAZAO DE `assento` NAO ESTAR NA LISTA:
    # titulo real da chave `scooter eletrica com assento`, lida em 11/12/2026.
    # Ele cai pela trava da CABECA (ele escreve `patinete`), e e o par que mostra
    # que a trava nova nao rouba recusa de quem ja caia.
    ('Patinete Elétrico Dobrável 800W 48V 10Ah Com Assento, Amortecimento Duplo, '
     'Velocidade 50km/h',
     SCOOTER_COM_FORMA, False, 'fora_da_familia'),
    # A TRAVA NOVA E A ULTIMA DE TODAS, e este e o mundo que o prova: acessorio
    # SEM declaracao de forma continua saindo como `acessorio`, e nao como
    # `sem_declaracao_de_forma`. Titulo real da mesma chave, 11/12/2026.
    ('Capa De Assento De Scooter Elétrica De 1/2 Unidades-Almofada De Proteção À '
     'Prova D\'água-Para Adultos',
     SCOOTER_COM_FORMA, False, 'acessorio'),
    # E ELA E POR CONSULTA E NUNCA GLOBAL: o mesmo titulo que a scooter recusa
    # por falta de forma SERVE na pagina do patinete, que e de quem ele e.
    ('Patinete Elétrico Adulto Dobrável 30km/h Original Premium',
     PATINETE_COM_CABECA, True, None),
    # ---- A TRAVA DA CABECA DE OUTRA FAMILIA (item 2 do despacho de 16/11/2026)
    # O TITULO REAL, 1o cartao de `/veiculos/moto-eletrica/` em 16/11/2026: a
    # cabeca diz "Bicicleta Bike" e a descricao do anuncio lista "Pedais para
    # utilizacao como bicicleta", numa pagina que define a moto como "sem
    # pedalar". Com a lista declarada ele CAI; sem ela, ele serve — e e esse o
    # par que faz a trava poder falhar (secao 8).
    ('Bicicleta Bike Moto Scooter Elétrica Dobrável Adulto Bateria de Lítio 48v 10Ah 32km/h 350W',
     MOTO_COM_CABECA, False, 'outra_familia_na_cabeca'),
    ('Bicicleta Bike Moto Scooter Elétrica Dobrável Adulto Bateria de Lítio 48v 10Ah 32km/h 350W',
     MOTO, True, None),
    # O MESMO TITULO NA PAGINA DA BICICLETA SERVE, e e a metade que prova que a
    # trava e por consulta e nao global: ali `bicicleta` E a cabeca.
    ('Bicicleta Bike Moto Scooter Elétrica Dobrável Adulto Bateria de Lítio 48v 10Ah 32km/h 350W',
     BICICLETA_COM_CABECA, True, None),
    # O ANUNCIO CERTO QUE UMA LISTA GLOBAL MATARIA: `Scooter (Bike)` na cabeca,
    # `Moto Eletrica` depois. `scooter` e `bike` NAO estao na lista da moto
    # porque a propria pagina os declara sinonimos.
    ('Scooter (Bike) Elétrica Foston X15 Max (X13 EX) 1000w 32km/h Moto Elétrica Adulto Bateria Litio',
     MOTO_COM_CABECA, True, None),
    # A MARCA NA FRENTE DO SUBSTANTIVO NAO BARRA: a trava nao exige o
    # substantivo na cabeca, exige que nenhuma familia concorrente venha antes.
    ('VYRON Moto Elétrica Cross GT600 7500W Pico 72V 30Ah Off Road Trilha Adulto 4000W',
     MOTO_COM_CABECA, True, None),
    # E O AVESSO, EM MUNDO FABRICADO: familia concorrente DEPOIS do substantivo
    # nao barra — a pagina da bicicleta publica hoje um titulo assim
    # ("Bicicleta Elétrica Ebike M2 ... Scooter eletrica Trabalho adulto").
    ('Patinete Elétrico Adulto 350W Dobrável tipo Bicicleta Elétrica',
     PATINETE_COM_CABECA, True, None),
    # E A TRAVA NAO ROUBA RECUSA QUE JA EXISTIA, porque ela e a ULTIMA: este
    # titulo tem `bicicleta` na cabeca E e capacete, e a recusa que sai e
    # `acessorio`, como antes dela existir.
    ('Capacete de Bicicleta Leve para Adultos com Óculos para Moto Elétrica',
     MOTO_COM_CABECA, False, 'acessorio'),
    ('Patinete Elétrico Adulto 350W 36V | Dobrável 30km/h com Bluetooth, LED Alta Potência',
     PATINETE, True, None),
    ('Patinete Elétrico Adulto Dobrável Turbo 550W - 40km/h, 40km Autonomia Portátil',
     PATINETE, True, None),
    # O caso que a prosa do topo cita: adulto E infantil no mesmo titulo. A
    # exigencia POSITIVA o aprova; recusar por presenca de `infantil` o barraria.
    ('Patinete Elétrico Dobrável 350W Adulto | infantil Até 30km/h Suspensão Reforçada',
     PATINETE, True, None),
    # E o avesso dele, tambem real: declara `Adultos` e e brinquedo. Sem o grupo
    # `brinquedo` este passaria, e e a unica razao pela qual o grupo existe.
    ('Mini Moto Elétrica Esportiva Vermelha Alta Performance Crianças Adultos Presente',
     MOTO, False, 'brinquedo'),
    # Brinquedo: nao declara adulto, e a recusa que dispara primeiro e a do
    # qualificador, porque ela e a de ordem 2 e as recusas sao a de ordem 3.
    ('Patinete Elétrico Infantil Laranja Rodas PU 6 Polegadas 150W Dobrável UNITOYS',
     PATINETE, False, 'sem_qualificador'),
    # Patinete de EMPURRAR anunciado para adulto: sem `eletric` no titulo, cai
    # na familia. E a trava que separa o veiculo do brinquedo de rua.
    ('Patinete Scooter Dobrável Capacidade 70kg Jovens Adultos',
     PATINETE, False, 'fora_da_familia'),
    # Acessorio que declara adulto — a recusa de acessorio tem de vencer.
    ('Capa de Chuva Longa Adulto Impermeável para Scooter Elétrico e Bicicleta',
     BICICLETA, False, 'acessorio'),
    ('Capacete Coquinho Couro Moto Elétrica Scooter Patinete Elétrico Chopper Custom',
     PATINETE, False, 'sem_qualificador'),
    # O TITULO REAL DE 03/11/2026, medido na Open API na consulta
    # `bicicleta eletrica adulto`, a R$ 113,34 e com `serve: True` na regua de
    # ontem. Ele e UM caso e DOIS defeitos somados, e por isso esta aqui inteiro:
    # o digito colado em `Capacete1` furou a borda da direita, e a posicao do
    # `capacete` DEPOIS de `bicicleta` furou a regra de POSICAO. A recusa que
    # vence hoje e `1 peca`, que esta na posicao 0.
    ('1 Peça Certificado 3C Masculino E Feminino Adulto Desenho Animado '
     'Bicicleta Elétrica Motocicleta Meio Capacete1',
     BICICLETA, False, 'acessorio'),
    # E A METADE DA BORDA, SOZINHA, EM MUNDO FABRICADO — porque o titulo real
    # acima e recusado por `1 peca` e NAO exerce a borda da direita: com ela
    # quebrada ele continuaria sendo recusado, e a correcao da borda passaria
    # por conferida sem nunca ter sido medida. Aqui o `Capacete1` esta ANTES do
    # substantivo da familia (logo a regra de posicao nao o pula) e nao ha
    # `1 peca` para salvar o veredito: se `(?![a-z])` voltar a ser `\b`, este
    # caso PASSA e a bateria reprova. E a regra da secao 8 — trava que nunca viu
    # o mundo dela nasce errada sem poder falhar.
    ('Capacete1 Meio Casco Adulto para Bicicleta Elétrica e Motocicleta',
     BICICLETA, False, 'acessorio'),
    # O avesso dela, para a borda nao virar pedaco de palavra: `capacetear` nao
    # e capacete, e letra colada tem de continuar barrando a recusa.
    ('Bicicleta Elétrica Dobrável Adulto Capaceteria Lítio 350W',
     BICICLETA, True, None),
    # Kit de dois veiculos que declara adulto. Na familia da bicicleta ele cai
    # antes, na familia, porque o titulo nao diz `bicicleta` — e e assim no ar.
    ('Kit 2 Triciclos Elétricos Drift 350W Adulto Infantil 3 Velocidades Motorizado',
     BICICLETA, False, 'fora_da_familia'),
    # E o kit DENTRO da familia, FABRICADO para a trava `kit_multiplo` poder
    # falhar: nenhuma oferta real das 180 medidas em 29/10/2026 era um kit de
    # dois veiculos da mesma familia, e trava que nunca viu o mundo dela nasce
    # errada sem poder falhar (secao 8 do ARQUIPELAGO.md).
    ('Kit 2 Bicicletas Elétricas Dobráveis Adulto Bateria de Lítio',
     BICICLETA, False, 'kit_multiplo'),
    ('Bicicleta elétrica dobrável NIUDA para adultos, ideal para viagens e deslocamento',
     BICICLETA, True, None),
    ('Bicicleta Elétrica Ebike M2 800w Litio 48v 43kmh Scooter eletrica Trabalho adulto',
     BICICLETA, True, None),
    # ESTE CASO E A RAZAO DE `bike` NAO ESTAR EM `exige_todas` DA BICICLETA: o
    # titulo diz `Bike` e nao `Bicicleta`, e quem aceitasse `bike` como
    # substantivo da familia estaria aceitando o vocabulario do acessorio.
    ('Câmara De Ar Fat Bike Aro 20x4.00 Válvula Americana 40mm Bike Elétrica',
     BICICLETA, False, 'fora_da_familia'),
    # OS QUATRO QUE A REGRA DA POSICAO EXISTE PARA NAO RECUSAR. Os quatro sao
    # titulos reais da primeira passada com rede, em 29/10/2026, e os quatro
    # eram patinete ou bicicleta de adulto a venda com a peca DELES no titulo.
    ('Patinete Elétrico 800W Pico 1000W 40km/h Bateria 36V 15Ah Pneu 10” Off-Road '
     'LCD Scooter Dobrável Adulto', PATINETE, True, None),
    ('Patinete Elétrico Dobrável Adulto com Assento Controle Bluetooth Suspensão LED',
     PATINETE, True, None),
    ('VYRON Patinete Elétrico Adulto Dobrável Pro Premium 36V 350W 3 Velocidades Amortecedor',
     PATINETE, True, None),
    ('Bicicleta Elétrica Dobrável Adulto com Pneus A Vácuo e Bateria de Lítio',
     BICICLETA, True, None),
    # E O AVESSO, que e o que a regra da posicao NAO pode deixar passar: o
    # acessorio nomeado ANTES do substantivo da familia.
    ('Capacete De Bicicleta Seguro E Confortável Adulto Leve Com Óculos Para '
     'Motocicleta Veículo Elétrico Mountain Bike', BICICLETA, False, 'acessorio'),
    # Este cai em `outro_veiculo` (`kart`) antes de cair em `acessorio`
    # (`assento`), porque aquele grupo vem primeiro e nao e medido por posicao.
    # As duas leituras estao certas e a ordem decide qual a pagina imprime.
    ('Assento De Plástico Para Kart Hoverboard Acessório Adultos Crianças Scooter '
     'Elétrico Auto Balanceamento',
     dict(exige_todas=('scooter', 'eletric'), exige_alguma=QUALIFICADOR_ADULTO,
          substantivo='scooter'), False, 'outro_veiculo'),
)

CASOS_DE_ROTULO = (
    ('Patinete Elétrico Adulto 350W 36V | Dobrável 30km/h', 'watt_sem_rotulo'),
    # ESTE CASO MUDOU DE ESPERADO EM 25/12/2026, de `pico` para
    # `pico_e_outro_watt`, e a mudanca E o conserto: o titulo declara DOIS watts
    # (800 e 1000) e a frase de `pico` afirma que o nominal nao aparece. A
    # palavra `Pico` fica entre os dois numeros, entao os dois estao na
    # vizinhanca dela — e por isso o gatilho da regua e "mais de um watt", nao
    # "um watt fora da vizinhanca". O valor antigo fica escrito aqui pela 28.4,
    # porque e ele que explica por que a bateria nao pegou o defeito antes: ela
    # cobrava exatamente o que a regua fazia.
    ('Patinete Elétrico 800W Pico 1000W 40km/h Bateria 36V 15Ah Pneu 10" Off-Road',
     'pico_e_outro_watt'),
    # O TITULO REAL QUE PAGOU O CONSERTO — item `58270189618`, segundo cartao de
    # `/veiculos/moto-eletrica/`, lido no HTML servido em 25/12/2026. Aqui os
    # dois watts estao LONGE um do outro e so o 7500 encosta na palavra `Pico`.
    ('VYRON Moto Elétrica Cross GT600 7500W Pico 72V 30Ah Off Road Trilha Adulto '
     '4000W Freio Hidráulico', 'pico_e_outro_watt'),
    # E O CONTROLE QUE IMPEDE A REGUA DE VIRAR "TODO TITULO COM PICO": um watt
    # so, com o rotulo, continua sendo `pico` — e e o mundo mais comum do nicho.
    ('Patinete Elétrico 1000W Pico 40km/h Dobrável Adulto', 'pico'),
    # `peak` EM VEZ DE `pico`, nos dois mundos, porque o despacho nomeia as duas
    # palavras e este banco nao tem nenhuma ocorrencia de `peak` para as provar.
    ('Scooter Elétrica 1000W Peak 45km/h Adulto', 'pico'),
    ('Scooter Elétrica 800W 45km/h Adulto 1000W Peak', 'pico_e_outro_watt'),
    ('Patinete Elétrico Adulto Dobrável 30km/h Original Premium', 'sem_watt'),
    ('Scooter com 500 W nominal e 1000 W de pico', 'os_dois'),
    ('Motor de 500 W nominal declarado pela ficha', 'nominal'),
)


# OS CASOS DA CARGA SAO TITULOS REAIS DA COLETA DE 03/11/2026, e os tres que
# NAO declaram estao aqui pelo mesmo motivo que os que declaram: a regra que
# nunca viu o mundo em que ela tem de se calar nasce errada sem poder falhar.
CASOS_DE_CARGA = (
    ('Patinete Elétrico Scooter 350W 10" com Amortecedor e App GPS Dobrável Super '
     'Autonomia Para Adultos Até 150kg', 150),
    ('Patinete Elétrico Scooter Adulto 150w Dobrável Até 60kg Preto', 60),
    ('Patinete Scooter Dobrável Capacidade 70kg Jovens Adultos', 70),
    ('Patinete Elétrico Dobrável 350W Adulto | infantil Até 30km/h Suspensão '
     'Reforçada Suporta 100kg', 100),
    ('Patinete Elétrico Adulto,potência 500w Até 140kg Dobrável E Patinete', 140),
    # KG SOLTO: a carga quase certamente e esta, e "quase certamente" nao e
    # procedencia. Este titulo e real e esta na coleta de hoje.
    ('Patinete Elétrico 350w 10ah 120kg Autonomia 30km Dobravel Preto', None),
    # O PESO DO PROPRIO APARELHO, que e a razao de a ligacao ser obrigatoria.
    ('Patinete Elétrico Adulto Dobrável Leve 12kg Para Levar no Ônibus', None),
    ('Bicicleta Elétrica Dobrável Adulto com Pneus A Vácuo e Bateria de Lítio', None),
    # A BORDA DA DIREITA, pela licao do `Capacete1` desta mesma regua: digito
    # colado no fim nao pode derrotar a leitura, e `kgf` nao e `kg`.
    ('Patinete Elétrico Adulto Suporta 150kg1 Dobrável', 150),
    ('Patinete Elétrico Adulto Torque Máximo 90kgf Dobrável', None),
    # A BORDA DA ESQUERDA: `ate` dentro de outra palavra nao liga nada. Sem o
    # `\\b`, o `ate` de `Matelado` ligaria os 95kg do estofamento.
    ('Patinete Elétrico Adulto Assento Matelado 95kg de Espuma', None),
)


# OS CASOS DO PIVO. Os quatro primeiros sao titulos REAIS da coleta de
# 03-04/11/2026 e os quatro devolvem None — que e o achado, nao a lacuna: as 22
# ofertas que esta ilha publica nao declaram o pivo da F1 em nenhum titulo. Os
# fabricados estao aqui porque regra que nunca viu o mundo dela nasce errada sem
# poder falhar (secao 8), e o terceiro fabricado e o que separa esta regua de uma
# regua ingenua: "pedal assistido" NAO declara o lado do pedal.
CASOS_DO_PIVO = (
    ('Bicicleta elétrica dobrável para adultos, pedal tripulado, compras ao ar livre', None),
    ('Bicicleta Elétrica Ebike M2 800w Litio 48v 43kmh Scooter eletrica adulto', None),
    ('Patinete Elétrico Adulto 350W 36V | Dobrável 30km/h com Bluetooth', None),
    ('Bicicleta Elétrica Dobrável Adulto com Pneus A Vácuo e Bateria de Lítio', None),
    ('Bicicleta Elétrica Adulto com Acelerador e Pedal Assistido 500W', 'manual'),
    ('Bicicleta Elétrica Adulto Somente Pedal Assistido, Sem Acelerador, 350W',
     'so_pedal_assistido'),
    # O CASO QUE A REGUA INGENUA ERRA: pedal declarado e acelerador CALADO. Ter
    # pedal nao exclui ter acelerador, e por omissao nunca se cai neste lado.
    ('Bicicleta Elétrica Adulto com Pedal Assistido 350W Dobrável', None),
    # A ORDEM DA LEITURA: a negacao TEM a palavra `acelerador` dentro dela, e ler
    # `TEM_ACELERADOR` primeiro classificaria como `manual` o titulo que nega.
    ('Bike Elétrica Adulto Sem Acelerador 250W Dobrável', 'so_pedal_assistido'),
    # A BORDA DA DIREITA, pela licao do `Capacete1`: digito colado nao derrota.
    ('Bicicleta Elétrica Adulto com Acelerador1 500W', 'manual'),
    # E A BORDA QUE PROTEGE: `aceleradormente` nao existe, mas `acelerado` sim,
    # e ele nao e `acelerador`.
    ('Bicicleta Elétrica Adulto Carregamento Acelerado 350W', None),
)

# OS CASOS DO DOBRAVEL — os tres primeiros reais, o quarto o mundo que se cala.
CASOS_DO_DOBRAVEL = (
    ('Bicicleta elétrica dobrável NIUDA para adultos, viagens diárias', True),
    ('Patinete Elétrico Scooter Adulto 150w Dobrável Até 60kg Preto', True),
    ('Patinete Elétrico 350w 10ah 120kg Autonomia 30km Dobravel Preto', True),
    ('Bicicleta Elétrica Ebike M2 800w Litio 48v 43kmh Scooter eletrica adulto', False),
    ('Patinete Elétrico Adulto Dobrável1 350W', True),
)


# OS CASOS DO PAR DA F2 — os quatro primeiros sao titulos REAIS desta vitrine
# (medidos em 04/11/2026), e os fabricados existem porque regra que nunca viu o
# mundo dela nasce errada sem poder falhar (secao 8): o mundo "os dois
# declarados" NAO EXISTE em anuncio nenhum que esta ilha publica.
CASOS_DO_PAR_DA_F2 = (
    # (titulo, (tem_tensao, tem_amperagem))
    ('Bicicleta Elétrica Ebike M2 800w Litio 48v 43kmh Scooter eletrica adulto', (True, False)),
    ('Patinete Elétrico Adulto 350W 36V | Dobrável 30km/h com Bluetooth', (True, False)),
    ('Patinete Elétrico 350w 10ah 120kg Autonomia 30km Dobravel Preto', (False, True)),
    ('Bicicleta elétrica dobrável NIUDA para adultos, viagens diárias', (False, False)),
    # O MUNDO QUE A VITRINE NAO TEM: os dois no mesmo titulo.
    ('Scooter Elétrica Adulto 60V 20Ah 1000W Autonomia 60km', (True, True)),
    # A BORDA DA ESQUERDA: digito colado derrota, senao `1048v` viraria 48 V.
    ('Patinete Elétrico Adulto Código 1048v Dobrável', (False, False)),
    # A BORDA DA DIREITA, nas duas unidades.
    ('Bicicleta Elétrica Adulto 48va 350W', (False, False)),
    ('Patinete Elétrico Adulto 10aho 350W', (False, False)),
    # 43kmh NAO e tensao, e `10km` nao e amperagem: a unidade e que manda.
    ('Bicicleta Elétrica Adulto 43kmh 10km Dobrável', (False, False)),
    # Amperagem com decimal, que a Shopee escreve com virgula e com ponto.
    ('Patinete Elétrico Adulto 36V 7,8Ah Dobrável', (True, True)),
)


# OS DOIS TITULOS REAIS DE 16/11/2026 E AS BORDAS QUE A FORMA DECIDE. Cada caso
# diz o marcador que espera e o nome que sobra — e os casos que esperam `''`
# sao os que mais importam, porque o estrago desta regua e cortar nome certo.
CASOS_DO_MARCADOR = (
    # (titulo, marcador_esperado, nome_esperado)
    # OS DOIS TITULOS REAIS, medidos na loja `francyellenoliveira`:
    ('11.11 Moto Elétrica Adulto Panda A4 Bateria De Lítio 1000W 60V 24ah '
     'Velocidade Max 32km h Capacidade De Carga 150kg',
     '11.11',
     'Moto Elétrica Adulto Panda A4 Bateria De Lítio 1000W 60V 24ah '
     'Velocidade Max 32km h Capacidade De Carga 150kg'),
    ('Moto Elétrica Adulto Panda A4 Bateria De Lítio 1000W 60V 24ah '
     'Velocidade Max 32km h Capacidade De Carga 150kg',
     '',
     'Moto Elétrica Adulto Panda A4 Bateria De Lítio 1000W 60V 24ah '
     'Velocidade Max 32km h Capacidade De Carga 150kg'),
    # AS OUTRAS FORMAS DA MESMA INTENCAO, que o varejo brasileiro escreve:
    ('12.12 Patinete Elétrico Adulto 350W', '12.12', 'Patinete Elétrico Adulto 350W'),
    ('9.9 Patinete Elétrico Adulto 350W', '9.9', 'Patinete Elétrico Adulto 350W'),
    ('11/11 Patinete Elétrico Adulto 350W', '11/11', 'Patinete Elétrico Adulto 350W'),
    ('11.11 | Patinete Elétrico Adulto 350W', '11.11', 'Patinete Elétrico Adulto 350W'),
    ('11.11 - Patinete Elétrico Adulto 350W', '11.11', 'Patinete Elétrico Adulto 350W'),
    # O QUE NAO SE TOCA, E ESTA METADE E A QUE SUSTENTA A REGUA. Os quatro
    # primeiros sao titulos da forma mais comum deste nicho: numero tecnico na
    # cabeca. O `2 Unidades` e o caso que mandou a regua ser de FORMA e nao de
    # "cabeca sem letra" — ali o numero E o produto.
    ('1000W Moto Elétrica Adulto 60V', '', '1000W Moto Elétrica Adulto 60V'),
    ('48V 20Ah Patinete Elétrico Adulto', '', '48V 20Ah Patinete Elétrico Adulto'),
    ('10" Patinete Elétrico Adulto Off-Road', '', '10" Patinete Elétrico Adulto Off-Road'),
    ('2026 Patinete Elétrico Adulto 350W', '', '2026 Patinete Elétrico Adulto 350W'),
    ('2 Unidades de Capacete Coquinho Adulto', '',
     '2 Unidades de Capacete Coquinho Adulto'),
    ('Kit 2 Unidades de Capacete Adulto', '', 'Kit 2 Unidades de Capacete Adulto'),
    # AS BORDAS DEGENERADAS: titulo so de numero nao tem nome a devolver, e
    # titulo vazio nao e marcador nenhum.
    ('11.11', '', '11.11'),
    ('11.11 ', '', '11.11'),
    ('', '', ''),
    # Tres digitos de cada lado nao e data de campanha.
    ('111.111 Patinete Elétrico Adulto', '', '111.111 Patinete Elétrico Adulto'),
)


def autoteste():
    falhas = []
    for titulo, familia, esperado, recusa in CASOS:
        # PELO `julgar_declaracao`, E NAO PELO `julgar`, de proposito: assim o
        # autoteste exerce a UNICA traducao de `familia` para argumentos, que e
        # a mesma que o coletor usa para gravar e para conferir (20.7). Com
        # `julgar(**familia)` o caso novo de 16/11 nem chegava a rodar: ele
        # estourava `TypeError` na chave da declaracao.
        serve, por, _, _ = julgar_declaracao(titulo, familia)
        if serve is not esperado or por != recusa:
            falhas.append('FALHOU: %r -> serve=%s recusado_por=%s (esperava %s/%s)'
                          % (titulo[:60], serve, por, esperado, recusa))
    for titulo, esperado in CASOS_DE_ROTULO:
        obtido = rotulo_de_potencia(titulo)
        if obtido != esperado:
            falhas.append('FALHOU rotulo: %r -> %s (esperava %s)'
                          % (titulo[:60], obtido, esperado))

    # AS AFIRMACOES NOVAS DE 10/11/2026 SE CONTAM DE VERDADE, e nao entram na
    # formula do fim: ela SOMA TUPLAS DE CASO e, por desenho, nao vê afirmacao
    # acrescentada dentro de um laco. A 20.8 ja escreveu o preco disso nesta
    # ilha — *"o portao nao acredita na propria contagem"* —, e a formula velha
    # imprimiu 71 com as 100 afirmacoes novas ja rodando.
    afirmacoes_novas = 0

    for titulo, esperado in CASOS_DE_CARGA:
        valor, porque, e_citacao = carga_declarada(titulo)
        afirmacoes_novas += 2
        if valor != esperado:
            falhas.append('FALHOU carga: %r -> %s (esperava %s) [%s]'
                          % (titulo[:60], valor, esperado, porque))
        # A PROCEDENCIA TEM DE SE ACHAR NO ANUNCIO, e e esta afirmacao que
        # faltava: o autoteste velho conferia SO o valor, e por isso o pedaco
        # normalizado foi ao ar por dez dias. Citacao que nao esta no titulo
        # nao e citacao.
        if e_citacao and porque not in titulo:
            falhas.append('FALHOU procedencia da carga: %r diz que %r e pedaco do '
                          'titulo, e a cadeia NAO esta nele' % (titulo[:60], porque))
        # A FRASE NOSSA VAI ACENTUADA, porque e a ilha falando com o visitante.
        if not e_citacao:
            afirmacoes_novas += 1 + 5
            if porque != porque.strip() or not porque:
                falhas.append('FALHOU frase da carga: %r -> %r' % (titulo[:60], porque))
            for forma in ('nao ', 'titulo', 'numero', 'veiculo', ' ate '):
                if forma in porque.lower():
                    falhas.append('FALHOU acento na frase da carga: %r traz %r em %r'
                                  % (titulo[:60], forma, porque))
        # E O LADO QUE NAO PODE SER O OUTRO: quem tem numero tem citacao, quem
        # nao tem numero tem frase nossa. Sem esta afirmacao o terceiro valor
        # poderia mentir sem ninguem ver.
        if e_citacao is not (valor is not None):
            falhas.append('FALHOU par da carga: %r -> valor=%s e_citacao=%s'
                          % (titulo[:60], valor, e_citacao))

    # O PEDACO SAI DO ORIGINAL, COM ACENTO E CAIXA DO VENDEDOR. Os tres mundos
    # sao os que a implementacao velha errava, e o terceiro e o que o colapso de
    # espaco quebra: sem o mapa de indices, o recorte sai deslocado.
    for titulo, esperada in (
        ('Patinete Elétrico Adulto 350W – Alta Velocidade, Bateria Longa e '
         'Suporta Até 150kg', 'Suporta Até 150kg'),
        ('Patinete Elétrico Scooter Adulto 150w Dobrável Até 60kg Preto', 'Até 60kg'),
        ('Patinete  Elétrico   Adulto    Suporta    Até    120kg',
         'Suporta    Até    120kg'),
    ):
        obtido = carga_declarada(titulo)[1]
        afirmacoes_novas += 2
        if obtido != esperada:
            falhas.append('FALHOU pedaco do original: %r -> %r (esperava %r)'
                          % (titulo[:60], obtido, esperada))
        if obtido not in titulo:
            falhas.append('FALHOU pedaco do original: %r nao esta em %r'
                          % (obtido, titulo[:60]))

    # A DERIVACAO REPRODUZ A IMPLEMENTACAO VELHA, e este e o preco de `normalizar`
    # ter passado a derivar de `normalizar_mapeado`: duas declaracoes do mesmo
    # fato comecam iguais e so uma sobe (20.7), entao aqui a velha e o ORACULO.
    def _normalizar_velha(texto):
        t = unicodedata.normalize('NFD', (texto or '').lower())
        t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
        return re.sub(r'\s+', ' ', t)

    mundos = [t for t, _ in CASOS_DE_CARGA] + [t for t, _, _, _ in CASOS]
    mundos += ['', '   ', 'Até  150kg', 'ÁGUA ÔNIBUS Çedilha',
               'Patinete\tElétrico\nAdulto', 'ß æ Œ İ', 'sem acento nenhum']
    for t in mundos:
        nova, de_onde = normalizar_mapeado(t)
        afirmacoes_novas += 3
        if nova != _normalizar_velha(t):
            falhas.append('FALHOU normalizar: %r -> %r, a velha diz %r'
                          % (t[:60], nova, _normalizar_velha(t)))
        if len(de_onde) != len(nova):
            falhas.append('FALHOU mapa de normalizar: %r tem %d caracteres e %d '
                          'indices' % (t[:60], len(nova), len(de_onde)))
        if de_onde and (min(de_onde) < 0 or max(de_onde) >= len(t)):
            falhas.append('FALHOU mapa de normalizar: indice fora do original em %r'
                          % t[:60])

    # A FAIXA E CONTADA, NUNCA DIGITADA, e o mundo VAZIO tem de devolver zero
    # sem inventar extremo: e o mundo da pagina da bicicleta eletrica, medido em
    # 03/11/2026 — 0 dos 6 anuncios dela declara kg no titulo.
    quantos, menor, maior = faixa_de_carga(
        [{'titulo': t} for t, _ in CASOS_DE_CARGA])
    if (quantos, menor, maior) != (6, 60, 150):
        falhas.append('FALHOU faixa: (%s, %s, %s), esperava (6, 60, 150)'
                      % (quantos, menor, maior))
    if faixa_de_carga([{'titulo': 'Bicicleta Elétrica Dobrável Adulto'}]) != (0, None, None):
        falhas.append('FALHOU faixa: mundo sem nenhuma carga nao devolveu (0, None, None)')

    for titulo, esperado in CASOS_DO_PIVO:
        lado, porque = declaracao_do_pivo(titulo)
        if lado != esperado:
            falhas.append('FALHOU pivo: %r -> %s (esperava %s) [%s]'
                          % (titulo[:60], lado, esperado, porque))

    for titulo, esperado in CASOS_DO_DOBRAVEL:
        obtido = declara_dobravel(titulo)[0]
        if obtido is not esperado:
            falhas.append('FALHOU dobravel: %r -> %s (esperava %s)'
                          % (titulo[:60], obtido, esperado))

    # A CONTAGEM E CONTADA. O mundo dos casos acima tem 2 `manual` e 2 `so_pedal`;
    # o mundo REAL desta ilha tem (0, 0, 0) nas duas paginas, e so a bateria
    # fabricada prova que a contagem sabe somar.
    obtido = contagem_do_pivo([{'titulo': t} for t, _ in CASOS_DO_PIVO])
    if obtido != (4, 2, 2):
        falhas.append('FALHOU contagem do pivo: %s, esperava (4, 2, 2)' % (obtido,))
    if contagem_do_pivo([{'titulo': 'Bicicleta Elétrica Dobrável Adulto'}]) != (0, 0, 0):
        falhas.append('FALHOU contagem do pivo: mundo calado nao devolveu (0, 0, 0)')
    if contagem_do_dobravel([{'titulo': t} for t, _ in CASOS_DO_DOBRAVEL]) != 4:
        falhas.append('FALHOU contagem do dobravel: esperava 4')

    for titulo, esperado in CASOS_DO_PAR_DA_F2:
        v, ah, porque = declaracao_do_par_da_f2(titulo)
        if (v, ah) != esperado:
            falhas.append('FALHOU par da F2: %r -> (%s, %s) (esperava %s) [%s]'
                          % (titulo[:60], v, ah, esperado, porque))

    # A CONTAGEM E CONTADA. No mundo dos casos acima: 2 com os DOIS, 2 so
    # tensao, 1 so amperagem. O mundo REAL desta ilha e (0, 1, 0) em cada uma
    # das duas paginas, e so a bateria fabricada prova que a contagem soma.
    obtido = contagem_do_par_da_f2([{'titulo': t} for t, _ in CASOS_DO_PAR_DA_F2])
    if obtido != (2, 2, 1):
        falhas.append('FALHOU contagem do par da F2: %s, esperava (2, 2, 1)' % (obtido,))
    if contagem_do_par_da_f2([{'titulo': 'Bicicleta Elétrica Dobrável Adulto'}]) != (0, 0, 0):
        falhas.append('FALHOU contagem do par da F2: mundo calado nao devolveu (0, 0, 0)')

    # A trava da propria trava: recusa DESLIGADA tem de deixar passar.
    serve, por, _, _ = julgar(
        'Pneu Bike Bicicleta Elétrica Scooter 14x2.50 para adulto',
        exige_todas=('pneu', 'eletric'), exige_alguma=QUALIFICADOR_ADULTO,
        substantivo='pneu', recusas_desligadas=('acessorio',))
    if not serve:
        falhas.append('FALHOU: recusa desligada nao deixou passar (recusado_por=%s)' % por)

    # O MARCADOR DE CAMPANHA — tres afirmacoes por caso, e a terceira e a que
    # prende a regua ao que ela promete: o nome devolvido tem de ser o FIM do
    # titulo do vendedor, byte por byte. Funcao que "limpa" o nome por dentro
    # estaria reescrevendo o produto da loja, e nenhuma das duas primeiras
    # afirmacoes veria isso.
    for titulo, marcador_esperado, nome_esperado in CASOS_DO_MARCADOR:
        marcador, nome = marcador_de_campanha(titulo)
        afirmacoes_novas += 3
        if marcador != marcador_esperado:
            falhas.append('FALHOU marcador: %r -> %r (esperava %r)'
                          % (titulo[:60], marcador, marcador_esperado))
        if nome != nome_esperado:
            falhas.append('FALHOU nome sem marcador: %r -> %r (esperava %r)'
                          % (titulo[:60], nome, nome_esperado))
        if nome and not titulo.strip().endswith(nome):
            falhas.append('FALHOU nome sem marcador: %r NAO e o fim do titulo %r'
                          % (nome, titulo[:60]))

    # A CHAVE DE IDENTIDADE: os dois titulos reais de 16/11 tem de dar a MESMA
    # chave, e esta e a unica afirmacao que decide se a repeticao e vista. E a
    # chave tem de DISCORDAR de produto diferente da mesma loja, senao a regua
    # apagaria oferta de verdade — as duas metades, sempre.
    iguais = chave_de_oferta_da_loja(CASOS_DO_MARCADOR[0][0])
    afirmacoes_novas += 4
    if iguais != chave_de_oferta_da_loja(CASOS_DO_MARCADOR[1][0]):
        falhas.append('FALHOU chave de oferta: os dois titulos reais de 16/11 nao '
                      'deram a mesma chave')
    if not iguais:
        falhas.append('FALHOU chave de oferta: chave vazia para titulo com nome')
    if iguais == chave_de_oferta_da_loja('11.11 Moto Elétrica Adulto Panda A5 '
                                         'Bateria De Lítio 1000W'):
        falhas.append('FALHOU chave de oferta: A4 e A5 deram a mesma chave')
    # ACENTO E CAIXA DO VENDEDOR NAO SEPARAM A MESMA OFERTA: a loja reescreve o
    # proprio titulo entre campanhas, e `LITIO` e `Lítio` sao a mesma palavra.
    if chave_de_oferta_da_loja('MOTO ELETRICA ADULTO PANDA A4') != \
            chave_de_oferta_da_loja('Moto  Elétrica   Adulto Panda A4'):
        falhas.append('FALHOU chave de oferta: acento e espaco separaram a mesma '
                      'oferta')

    for f in falhas:
        print(f)
    total = (len(CASOS) + len(CASOS_DE_ROTULO) + len(CASOS_DE_CARGA)
             + len(CASOS_DO_PIVO) + len(CASOS_DO_DOBRAVEL)
             + len(CASOS_DO_PAR_DA_F2) + len(CASOS_DO_MARCADOR) + 8)
    print('\n%d caso(s) e %d afirmacao(oes) contada(s) uma por uma, %d falha(s).'
          % (total, afirmacoes_novas, len(falhas)))
    print('APROVADO' if not falhas else 'REPROVADO')
    return 1 if falhas else 0


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--autoteste', action='store_true',
                   help='o padrao; fica por compatibilidade com quem o chamava assim')
    p.parse_args()
    sys.exit(autoteste())
