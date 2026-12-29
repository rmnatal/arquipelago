#!/usr/bin/env python3
"""
GERADOR DA F2 — escreve dados/f2-respostas.json, que e o que o site le.

Por que existe um arquivo entre a referencia e o snippet: pela secao 8 do
ARQUIPELAGO.md, "para cada campo publicado, aponte quem e a fonte e faca a
bancada ler DELA". Quem publica a tabela pre-renderizada e o texto da resposta
e o snippet PHP, e o snippet le a option que o Sync grava de
dados/f2-respostas.json. Entao e ESTE arquivo a fonte de todo numero e de toda
frase que a F2 serve — a referencia em Python o escreve, a bancada o confere
contra a referencia, e o PHP nunca digita numero nenhum.

AS LINHAS DA TABELA SAO CONTADAS DO BANCO, NUNCA DIGITADAS (secao 8). As
combinacoes de V x Ah saem de dados/veiculos.json, uma por registro que declara
os dois campos; as duas combinacoes EXTERNAS (a tese da UPS Quito e o blog do
Mercado Livre) entram declaradas como externas, com fonte e data dentro da
propria linha, e nunca se misturam com as do banco.

    python3 ferramentas/gerar-f2.py            # escreve
    python3 ferramentas/gerar-f2.py --conferir # nao escreve; falha se divergir
"""

import json
import os
import re
import sys
from fractions import Fraction

AQUI = os.path.dirname(os.path.abspath(__file__))
ILHA = os.path.dirname(AQUI)
sys.path.insert(0, os.path.join(ILHA, "regras"))

# O SELO `gerado_em` SO ANDA QUANDO O CONTEUDO ANDA, e a regra mora em
# `regras/selo_de_geracao.py` — medida no ar em 17/12/2026, quando os geradores
# reescreveram o selo sem mudar um byte de resposta e `/para-lojas/` foi ao ar
# com `dateModified` de hoje sobre o corpo de 08/12 (20.7: a pergunta "este
# arquivo mudou?" tem uma resposta so).
import selo_de_geracao  # noqa: E402

# A regra mora em regras/, fora de ferramentas/, porque a bancada desta ilha
# denuncia arquivo em ferramentas/ que nao e portao — ver regras/LEIA.md.
import importlib.util
_spec = importlib.util.spec_from_file_location("f2ref", os.path.join(ILHA, "regras", "f2.py"))
f2ref = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(f2ref)
# O NOME EXIBIDO DE UM REGISTRO MORA NUM LUGAR SO (09/11/2026, item 1 do despacho).
def alt_da_foto(consulta, exigir_classe=True):
    """O `alt` da foto do cartao, ESCRITO PELA ILHA a partir da consulta da
    pagina — nunca copiado do titulo do anuncio.

    POR QUE NAO E O TITULO, e isto esta MEDIDO e nao suposto (18/11/2026). Ate
    hoje esta funcao gravava `alt = nome_na_tela`, o MESMO nome que o cartao
    imprime tres linhas abaixo, e a casca servia `alt=""` sempre que os dois
    fossem iguais (decisao de 11/11/2026, para o leitor de tela nao ouvir o
    titulo duas vezes por cartao). As duas decisoes estao certas sozinhas e
    COMPOSTAS garantiam atributo VAZIO EM TODO CARTAO, para sempre: medido no
    banco de hoje, `imagem.alt` era igual a `nome` em 20 de 20 registros com
    foto, ZERO diferentes, e no ar as 7 fotos saiam com `alt=""`. Foto de
    produto dentro de cartao de compra e CONTEUDO, e `alt=""` declara
    decoracao: leitor de tela pula a unica coisa da pagina que mostra o
    veiculo.

    E NENHUM PORTAO VIA, porque cada um media a propria metade: o do ar cobra
    que o `alt` NAO repita a prosa vizinha (`alts_que_repetem_a_prosa_vizinha`,
    que ignora atributo vazio de proposito) e o do chao cobrava que o campo
    EXISTISSE no banco. Entre "nao repete" e "existe" cabe o vazio inteiro.

    O QUE A ILHA SABE DIZER DA FOTO SEM COPIAR O ANUNCIO e a CLASSE DO VEICULO,
    que e a consulta da propria pagina — dado, nunca prosa digitada —, mais a
    procedencia da imagem, que e da loja e nao desta ilha. Marca do produto NAO
    entra: ela so existe dentro do titulo, e adivinha-la do titulo seria
    inventar certeza que o banco nao tem (26).
    """
    classe = (consulta or '').strip()
    if not classe:
        if exigir_classe:
            raise ValueError('consulta vazia: o `alt` da foto sai da classe do '
                             'veiculo da pagina, e sem ela nao ha o que escrever')
        # SEM CLASSE A FRASE ENCURTA, E NAO INVENTA. O banco de veiculos admite
        # `tipo_comercial: nao_declarado` de proposito — e ali a ilha nao sabe a
        # classe. Dizer uma seria afirmar o que ela nao mediu (26); o que sobra e
        # a procedencia, que ela sabe: a foto e do anuncio da loja. Quem chama
        # assim e `gerar-f2.py`, cujo cartao e um VEICULO e nao uma pagina de
        # familia — e ele RELATA quantas fotos sairam sem classe.
        return 'Foto do anúncio na loja'

    return 'Foto do anúncio na loja: %s' % classe


# O `alt` DA FOTO VEM DA MESMA FUNCAO QUE A VITRINE USA — ITEM 1 DO DESPACHO DE
# 18/11/2026, E ESTA LINHA E A 32.5-c SENDO OBEDECIDA EM VEZ DE PAGA.
#
# Medido no ar as 16h5xZ de 18/11: o conserto do `alt` foi feito no gerador da
# vitrine e as duas paginas de familia passaram a servir a frase da ilha — e
# `/autonomia-patinete-eletrico/`, que monta o cartao DAQUI e nao de la, seguiu
# servindo `alt=""`. A causa e a mesma de sempre: `veiculos.json` grava
# `imagem.alt` com `"Honeywhale M2 MAX"`, que e o nome que o cartao imprime ao
# lado, e a casca esvazia o atributo quando os dois sao iguais (guarda de
# 11/11). Regra que nao viaja para a irma e a doenca que este molde ja pagou
# tres vezes — entao o que viaja aqui e a FUNCAO, nao a frase.
# A CLASSE DO VEICULO SAI DO `tipo_comercial`, E VALOR NOVO DENUNCIA EM VEZ DE
# CAIR NUM PADRAO (20.8): o banco admite `nao_declarado` de proposito, e nesse
# mundo a ilha NAO sabe a classe — a frase encurta e nao inventa uma.
CLASSE_POR_TIPO_COMERCIAL = {
    "patinete": "patinete elétrico",
    "bicicleta": "bicicleta elétrica",
    "nao_declarado": "",
}


def alt_da_foto_do_veiculo(registro):
    """O `alt` da foto do cartao de VEICULO, pela funcao da vitrine."""
    tipo = (registro.get("tipo_comercial") or "").strip()
    if tipo not in CLASSE_POR_TIPO_COMERCIAL:
        raise ValueError(
            "`tipo_comercial` %r nao esta em CLASSE_POR_TIPO_COMERCIAL: valor novo no "
            "banco nao escolhe classe de veiculo no escuro — declare a classe dele "
            "aqui" % (tipo,))
    classe = CLASSE_POR_TIPO_COMERCIAL[tipo]

    return alt_da_foto(classe, exigir_classe=False)


def imagem_do_cartao_de_veiculo(registro):
    """A foto do registro com o `alt` escrito pela ilha, nunca o modelo."""
    imagem = registro.get("imagem")
    if not imagem or not imagem.get("url"):
        return imagem
    nova = dict(imagem)
    nova["alt"] = alt_da_foto_do_veiculo(registro)
    nova["alt_como_foi_escrito"] = (
        "escrito por esta ilha a partir do `tipo_comercial` do registro (%r); o "
        "modelo NAO entra, porque o cartao o imprime no `<p>` encostado na foto e "
        "repeti-lo faria o leitor de tela dizer a mesma cadeia duas vezes "
        "(11/11/2026)" % ((registro.get("tipo_comercial") or "").strip(),))
    # O NOME EXIBIDO SAI DE `regras/nomes.py` E SO DE LA, e o portao
    # `teste-nome-do-registro.py` pegou esta funcao derivando `marca`+`modelo`
    # por conta propria na primeira passada — seria a SEXTA copia da mesma
    # pergunta (item 1 do despacho de 09/11/2026). A trava precisa comparar com
    # o nome que a TELA imprime, nao com um que ela monte aqui.
    if nova["alt"] == nomes.nome_do_registro(registro):
        raise ValueError("`alt` da foto saiu igual ao nome do veiculo que o cartao "
                         "imprime ao lado: a casca o esvaziaria e a foto voltaria a "
                         "ser decorativa")

    return nova


_spec_nomes = importlib.util.spec_from_file_location(
    "nomes", os.path.join(ILHA, "regras", "nomes.py"))
nomes = importlib.util.module_from_spec(_spec_nomes)
_spec_nomes.loader.exec_module(nomes)

SAIDA = os.path.join(ILHA, "dados", "f2-respostas.json")

# AS FATIAS DESTE BANCO QUE UMA OUTRA PAGINA SERVE, e por que elas sao
# declaradas AQUI (17/12/2026, 19h2xZ, fechando o passo que o `ESTADO.md` desta
# ilha deixou escrito).
#
# A HOME NAO E FEITA DESTE BANCO: ela e feita da calculadora da F1 — e dai a
# data do banco da F1 INTEIRO, que esta certa, porque a home serve TODAS as
# respostas dela — e de QUATRO NUMEROS daqui, contados em
# `rodametria_casca_home_html()`:
#
#     compra.total_registros_veiculos   "Hoje o banco tem 17 registros"
#     compra.vitrine                    SO A QUANTIDADE: "1 deles com oferta
#                                       aberta e rastreavel" sai de `count()`
#     tabela.total_do_banco   +         "4 combinacoes de bateria ja calculadas"
#     tabela.total_externas             (a frase soma os dois)
#
# De resto — preco, faixa, mediana, ordem de cartao, frases de molde, relevo —
# a home nao serve um byte.
#
# PENDURAR O `gerado_em` DESTE BANCO NO `dateModified` DA HOME E DIZER QUE ELA
# MUDOU NO DIA EM QUE UM PRECO ANDOU, e este banco e o que MAIS anda na ilha
# justamente porque e o do preco. MEDIDO, e nao suposto: a recoleta das 13h16Z
# de hoje (commit `658b0d6`) mudou 7 linhas aqui — o selo, dois `preco_data`,
# dois `url_afiliado_da_ficha` e dois `dimensao_medida_em` — e NENHUMA delas e
# um dos quatro numeros. A home foi ao ar servindo `dateModified: 2026-12-17`
# com os quatro numeros, o texto e o codigo de 08/12.
#
# POR QUE `QUANTOS` NA VITRINE E NAO A VITRINE: a vitrine carrega o preco de
# cada cartao. Declarar `compra` inteiro, ou mesmo `compra.vitrine`, faria a
# fatia andar a cada recoleta e nao consertaria nada — a home le `count()` e
# nunca imprime um byte de dentro dela. O grao da fatia e o grao que a pagina
# le, e o modo `QUANTOS` de `regras/selo_de_geracao.py` nasceu para dizer isso.
#
# A DECLARACAO MORA JUNTO DE QUEM GRAVA O BANCO porque e aqui que se sabe o que
# cada chave e; a casca LE a data pronta e nunca recorta o banco de novo (20.7).
# O nome da fatia e a unica coisa que viaja para o PHP, e o
# `teste-selo-de-geracao.py` confere que as duas pontas dizem a MESMA palavra.
FATIAS = {
    "contagens_de_banco_vitrine_e_tabela": (
        (selo_de_geracao.VALOR, "compra", "total_registros_veiculos"),
        (selo_de_geracao.QUANTOS, "compra", "vitrine"),
        (selo_de_geracao.VALOR, "tabela", "total_do_banco"),
        (selo_de_geracao.VALOR, "tabela", "total_externas"),
    ),
}

# O caso de exemplo que a 32.1 manda vir JA PREENCHIDO no formulario e JA
# PRE-RENDERIZADO na caixa de resultado. Os valores sao os da tabela 2.1 da
# especificacao, nao escolhidos aqui.
#
# `autonomia_declarada_km` PASSOU A SER `None` EM 13/11/2026 — item 2 do
# despacho da ronda daquele dia, e a linha 5 da tabela 2.1 da especificacao foi
# corrigida na mesma passada (de `60` para `vazio`). Duas coisas obrigaram:
#
# 1. O rotulo do campo promete "Opcional — sem ele a gente so da os Wh", e o
#    ramo que ele descreve era inalcancavel na pagina que o servidor entrega,
#    porque o campo nunca chegava vazio. Rotulo que descreve um ramo que a
#    entrega nao tem e afirmacao falsa na tela.
# 2. Pior, e e isto que decidiu: com um numero declarado, a faixa de km sai de
#    `declarada / fator` e NAO DEPENDE DA BATERIA. Com os 60 vindo de NOS, a
#    pagina respondia "25 a 60 km" tanto para 374 Wh quanto para 2.160 Wh em
#    ladeira — uma bateria 5,8 vezes maior devolvendo a mesma faixa, fechada
#    pelo numero que ninguem digitou. A aritmetica estava certa nos tres casos
#    conferidos na mao; o defeito era de ENTRADA, e por isso nenhum portao de
#    numero o via.
#
# O que a pagina entrega agora: a ENERGIA (Wh), que e o degrau 1 da 2.2 da
# especificacao e, nas palavras dela, "a ferramenta inteira funcionando". O km
# aparece quando o leitor informar o numero do anuncio — e ai ele e dele.
# `peso_piloto_kg` TAMBEM PASSOU A SER `None` NA MESMA PASSADA, e pela outra
# metade do mesmo item: com `value="90"` no campo, a resposta dizia "Os seus 90
# kg" e "Com 90 kg e ladeira" a quem nunca informou peso nenhum. O peso nao
# entra em conta nenhuma desta ferramenta — a propria resposta diz isso — e a
# unica decisao que ele toma e a da frase de carga acima do teto. A linha 3 da
# tabela 2.1 da especificacao foi corrigida junto (de `sim`/`90` para
# `nao`/`vazio`). O que NAO mudou: informado, o peso continua sendo NOMEADO na
# ressalva, que foi a decisao do item 2 do despacho de 30/10/2026 e segue de pe.
EXEMPLO = {"tensao_v": 48, "amperagem_ah": 20, "peso_piloto_kg": None,
           "relevo": "misto", "autonomia_declarada_km": None}

# Opcoes dos campos de escolha. V e Ah saem das faixas que as fichas colhidas
# declaram (bloco 1 e banco); a lista existe para o formulario nao aceitar
# combinacao que nenhuma ficha publica e para a resposta do navegador ser
# consulta e nao aritmetica livre.
TENSOES = [24, 36, 48, 60, 72]
AMPERAGENS = [7.8, 10.4, 12, 15, 20, 26, 30]

# As duas combinacoes que NAO saem do banco. Ficam aqui, separadas, com a
# procedencia dentro da linha — e o gerador as marca `externa: true` para a
# tela nunca as apresentar como ficha de produto a venda.
EXTERNAS = [
    {
        "rotulo": "Moto elétrica da medição de Quito",
        "tensao_v": 60, "amperagem_ah": 30, "autonomia_declarada_km": 60,
        "fonte": "Limaico Quinteros, R. D. — Universidade Politécnica Salesiana, "
                 "sede Quito, 2025 (mestrado em Engenharia Automotiva)",
        "data_leitura": "2026-10-28",
        "nota": "É MOTO, não patinete. Entra aqui porque é a única medição real de "
                "autonomia que temos com a ficha do fabricante ao lado: 29,8 km medidos em "
                "condição mista contra 60 km de ficha.",
    },
    {
        "rotulo": "Modelo urbano de 36 V",
        "tensao_v": 36, "amperagem_ah": 10.4, "autonomia_declarada_km": 30,
        "fonte": "blog do Mercado Livre (mercadolivre.com.br/blog)",
        "data_leitura": "2026-10-28",
        "nota": "Declaração de publicador de marketplace, não de fabricante: o texto "
                "diz \"até 30 km\" para 36 V e 10,4 Ah.",
    },
]


# ---------------------------------------------------------------------------
# A 32.4 SE COBRA ONDE O TEXTO ENTRA NA PAGINA, E NAO ONDE ELE E IMPRESSO.
#
# Medido no ar as 11h1xZ de 29/10/2026, pelo conferir-no-ar.py: a palavra
# "egresso" — que a 32.4 lista por nome entre as proibidas na pagina publica —
# apareceu no texto servido da F2. NAO VEIO DO PHP: a regua de fonte do
# teste-f2.py varre o snippet e estava verde. Veio do `fonte` da constante
# `energia-wh-tensao-vezes-amperagem`, que diz "Nao depende de fonte nem de
# egresso" — frase CERTA no arquivo de constantes, que e registro interno, e
# proibida na tela, que e onde a dobra "As reguas que a conta usa" a imprime.
#
# E a familia do numero de tela digitado com o sinal invertido: ali o defeito
# era texto escrito a mao numa metade que nao fala com o banco; aqui e texto do
# banco indo para a tela sem ninguem o ler como texto de tela.
#
# O conserto e estrutural e tem duas metades:
#   (a) a constante que precisa de frase de leitor ganha uma AQUI, declarada,
#       com o texto interno preservado no arquivo de constantes;
#   (b) o gerador RECUSA publicar qualquer frase que carregue palavra de
#       bastidor. Ele falha em vez de publicar — portao no ponto em que o dado
#       vira texto, nao no ponto em que o texto e impresso.
# ---------------------------------------------------------------------------

PALAVRAS_DE_BASTIDOR = (
    "egresso", "SERP", "snippet", "wp-sitemap", "manifest", "ARQUIPELAGO",
    "bancada", "dados/", "ferramentas/", "regras/", "publicavel", "sha256",
    "nuvem", "getaddrinfo", "ENOTFOUND", "repositorio", "commit",
)

# Frase de leitor para a constante cujo texto interno carrega bastidor. A chave
# e o id; o valor e o que a tela diz. Constante que nao esta aqui publica o
# proprio `fonte`, e se ele carregar bastidor o gerador PARA.
FONTE_NA_TELA = {
    "energia-wh-tensao-vezes-amperagem":
        "Identidade de unidades: volt × ampère-hora dá watt-hora. Não é dado de "
        "ninguém e não tem fonte a citar — é a definição das unidades.",
    "consumo-absoluto-wh-por-km-patinete":
        "Não publicamos nenhum valor. As medições de patinete que a gente achou "
        "estão em periódico e em anais de congresso que não abrem por aqui — "
        "nenhuma delas foi lida na fonte, então nenhuma vira número nosso. E as "
        "outras três candidatas foram recusadas pelo que elas são: uma é de "
        "bicicleta e de fabricante de kit, uma é conta circular (divide a "
        "autonomia declarada pela energia, assumindo o número do fabricante) e "
        "uma é de moto, não de patinete.",
    "teto-de-carga-do-mercado-brasileiro":
        "Fichas de varejo lidas em extra.com.br, casasbahia.com.br e "
        "magazineluiza.com.br, mais o painel de afiliado da Shopee, em 27 e "
        "28/10/2026. A faixa observada foi de 115 a 140 kg, com 120 kg repetido.",
    "margem-de-carga-f3":
        "Decisão da Rodametria, e a página nunca a atribui a ninguém.",
    # ACRESCENTADA EM 06/11/2026, pela F3, que e quem imprime esta constante na
    # dobra "Como sabemos". O `fonte` interno dela nomeia os tres publicadores
    # em ASCII e com aspas simples dentro de aspas simples; a frase de leitor
    # nomeia os mesmos tres, acentuada e sem a prosa de coleta.
    "ressalva-desempenho-perto-do-teto-de-carga":
        "Três publicadores dizem a mesma coisa, sem número: a espanhola RACE "
        "(quem está perto do peso máximo anunciado pode não obter a velocidade e "
        "a aceleração máximas que o fabricante declara), a Milar (o peso não deve "
        "exceder a recomendação, porque o desempenho é afetado) e a brasileira "
        "my-best (o limite extra evita sobrecarga no motor e mantém a velocidade "
        "e a segurança). Lidos em 28/10/2026.",
    "fator-relevo-ladeira-contra-plano":
        "Limaico Quinteros, Rodrigo David. “Análisis de la eficiencia energética de "
        "la batería de ion litio en una moto eléctrica para el uso de micro "
        "movilidad”. Mestrado em Engenharia Automotiva, Universidade Politécnica "
        "Salesiana, sede Quito, 2025. Bateria de 60 V e 30 Ah numa moto elétrica, em "
        "rota de 25,8 km: 41,29 Wh/km no plano e 97,74 Wh/km em subida de 12%.",
    "fator-relevo-misto":
        "Decisão da Rodametria, não medição. O estudo de Quito também mediu uma "
        "condição mista, mas a mista dele é a rota dele, com a proporção de subida "
        "dele — usar aquele número aqui seria emprestar a geografia de Quito ao seu "
        "trajeto. O nosso é o meio-caminho geométrico entre os dois extremos "
        "medidos, e a página diz que é nosso.",
    "calibracao-autonomia-declarada-contra-medida":
        "Mesma medição de Quito, de 2025: a mesma moto elétrica de 60 V e 30 Ah, na "
        "mesma rota de 25,8 km, entregou 29,8 km contra os 60 km que a ficha "
        "declarava.",
    # AS SETE DA F1, ACRESCENTADAS EM 10/11/2026, E A PRIMEIRA DELAS ESTAVA NO AR
    # CRUA DESDE 06/11. A home servia, em negrito, dentro da dobra "De onde
    # sairam os limites": "Resolucao CONTRAN no 996 (...) Ed. 117, Secao 1 (...)
    # LIDA NO PDF OFICIAL do Ministerio dos Transportes em 2026-11-05 ~23h3x de
    # Brasilia (2026-11-06 ~02h3xZ), no Chrome do Raphael." Cinco defeitos num
    # paragrafo: quatro palavras portuguesas sem acento, o NOME DO DONO e o
    # navegador dele, duas datas em AAAA-MM-DD duas frases antes de a propria
    # pagina escrever "lido em 05/11/2026", hora Zulu, e o `x` da convencao de
    # hora desta fabrica — que para quem le a pagina e um erro de digitacao.
    # As outras seis nunca foram impressas e iam no mesmo JSON, armadas.
    "limiares-categoria-contran-996-2023":
        "Resolução Contran nº 996, de 15/06/2023, publicada no Diário Oficial da "
        "União de 22/06/2023 (edição 117, seção 1, página 327). É o texto original, "
        "em vigor desde 03/07/2023 pelo art. 22. Lemos o PDF oficial no site do "
        "Ministério dos Transportes em 05/11/2026.",
    "consequencias-por-categoria-contran-996-2023":
        "Mesma Resolução Contran nº 996, de 15/06/2023: os arts. 12, 13 e 19, lidos "
        "no PDF oficial do site do Ministério dos Transportes em 05/11/2026.",
    "assistencia-a-pe-contran-996-2023":
        "Mesma Resolução Contran nº 996, de 15/06/2023: o art. 2º, § 4º, lido no PDF "
        "oficial do site do Ministério dos Transportes em 05/11/2026.",
    "alteracao-pos-compra-caso-medido":
        "Matéria do folhavitoria.com.br, lida em 28/10/2026: uma scooter adulterada "
        "foi flagrada a 73 km/h, com 32 km/h de fábrica declarados.",
    "watt-sem-rotulo-no-titulo-caso-medido":
        "Título lido numa ficha do extra.com.br em 28/10/2026.",
    "numero-que-circula-como-limite-nacional":
        "Lido em 28/10/2026 em páginas de portal de trânsito e de notícia que "
        "explicam a regra em prosa: elas repetem este par, e a atribuição à regra do "
        "município do Rio de Janeiro aparece no tupi.fm. Nenhuma delas é ato oficial.",
}

# PALAVRA PORTUGUESA SEM ACENTO NA TELA E DEFEITO, E ELA CHEGA DE ARQUIVO.
#
# A secao 8 manda: "texto na tela sai acentuado". Os arquivos de dado desta ilha
# sao escritos em ASCII — e o `fonte` de duas constantes ia para a dobra dizendo
# "Decisao desta ilha, nao medicao". Nenhuma regua de PHP veria: o texto nao
# mora no PHP. E a mesma familia do achado da 32.4 acima, no mesmo campo.
#
# A regua nao adivinha: ela tem a lista das formas que esta ilha de fato produz,
# e cresce quando alguem achar outra. Heuristica sobre acento reprova nome
# proprio estrangeiro (o titulo em espanhol da tese, por exemplo).
SEM_ACENTO_NA_TELA = (
    "decisao", "medicao", "proposito", "numero", "nao ", "tambem", "voce",
    "veiculo", "eletric", "reguas", "procedencia", "amperagem-hora",
    "pagina", "secao", "ultima", "proximo", "orcamento", "duvida",
    # ACRESCENTADA EM 10/11/2026 as 16h3xZ, pelo defeito medido no ar: o `title`
    # do `<td>` da coluna de carga servia `o titulo nao declara nenhum kg` em
    # `/veiculos/patinete-eletrico/` (9 vezes) e em `/veiculos/bicicleta-eletrica/`
    # (6). O `nao ` desta mesma tupla pegou a frase; `titulo` nao estava aqui, e
    # e a palavra que o defeito tem no meio. Por SUBSTRING de proposito: cobre
    # `titulos` sem precisar das duas, e `titulo` nao e inicio de nenhuma palavra
    # portuguesa que esta ilha escreva certa sem acento.
    "titulo",
)

# AS FORMAS QUE SO PODEM SER COBRADAS POR PALAVRA INTEIRA, E A LISTA ACIMA NAO
# PODIA RECEBE-LAS (10/11/2026).
#
# A tupla de cima casa por SUBSTRING, e isso esta certo para os radicais que ela
# guarda (`eletric` cobre eletrico e eletrica). Mas `fabrica` por substring
# reprovaria `fabricante`, que esta CERTO e aparece na F2 ("o numero do
# fabricante", "que o fabricante declara"); `materia` reprovaria `material`.
# E a armadilha que esta ilha ja pagou duas vezes no mesmo dia — o `so` que
# casou dentro de "nosso" e "isso" em 06/11/2026 — e a licao escrita entao foi
# "procura a palavra escrita sem o acento que ela exige, POR PALAVRA INTEIRA".
# Ela morava so na regua da F3. Aqui ela vira mecanismo.
#
# Misturar os dois modos numa tupla so erraria CALADO, porque o modo de casar
# nao estaria escrito em lugar nenhum. Sao duas tuplas de proposito.
SEM_ACENTO_PALAVRA_INTEIRA = (
    # Medidas em 10/11/2026 nos campos `fonte` das sete constantes da F1.
    "resolucao", "ministerio", "brasilia", "materia", "fabrica",
    "transito", "noticia", "atribuicao",
    # ACRESCENTADO EM 10/11/2026 as 16h3xZ, e ELE SO PODIA ENTRAR AQUI: o `title`
    # da celula de carga servia `suporta ate 150kg` e `ate 60kg`, a NORMALIZACAO
    # do pedaco do titulo. Por SUBSTRING o `ate` casaria dentro de `atender`,
    # `atencao` e `atento` — a armadilha que esta ilha ja pagou com o `so` dentro
    # de `nosso` e com o `6v` dentro de `36V`. Por palavra inteira, `ate` em
    # portugues e sempre o `até` sem acento: a forma do verbo atar existe na
    # lingua e nao existe no vocabulario desta ilha, que fala de veiculo.
    "ate",
)

# O NOME DO DONO E O NAVEGADOR DELE NUNCA VAO PARA A PAGINA PUBLICA.
#
# PROMOVIDO PARA CA EM 10/11/2026, DE `gerar-f3.py`, ONDE NASCEU EM 06/11 —
# e e por ter nascido la que o defeito foi ao ar aqui. A F3 escreveu esta guarda
# as 13h2xZ de 06/11 porque o `fonte` cru de uma constante dela dizia "painel da
# Shopee do DOSSIE, lido pelo RAPHAEL". A F1 tinha ido ao ar as 10h4xZ do MESMO
# DIA servindo "no Chrome do Raphael" na home — tres horas antes, no arquivo ao
# lado, com a guarda nascendo na pasta e nunca voltando. A 32.5-c literal: a
# licao que nao viaja paga duas vezes.
#
# `Chrome` entrou em 10/11/2026 pelo defeito medido no ar: qual navegador leu a
# fonte e bastidor da fabrica, e a forca da prova que o leitor precisa (PDF
# oficial, e nao noticia) ja esta dita sem ele.
NUNCA_NA_PAGINA_PUBLICA = ("Raphael", "Chrome", "dossie", "dossiê")

# VOCABULARIO DE MAQUINA NA TELA, E ELE NAO E PALAVRA: E FORMATO.
#
# Nenhuma lista de palavras pegaria `2026-11-05`, `02h3xZ` ou `~23h3x`, e os
# tres estavam no ar na home. O pior dos tres e o `x`: ele e o marcador de
# minuto da convencao de hora DESTA FABRICA ("as 19h1xZ"), que diz "a hora esta
# certa e o minuto nao importa" para quem escreve o repositorio e parece erro de
# digitacao para quem le a pagina. A pagina servia as duas datas em AAAA-MM-DD
# DUAS FRASES antes de escrever "lido em 05/11/2026" — o mesmo fato em dois
# vocabularios, no mesmo paragrafo, que e a assinatura da 20.7.
VOCABULARIO_DE_MAQUINA = (
    (r"\b\d{4}-\d{2}-\d{2}\b", "data em AAAA-MM-DD; a tela escreve DD/MM/AAAA"),
    (r"\b\d{1,2}h\d{2}Z\b", "hora Zulu; a tela nao serve fuso de servidor"),
    (r"\b\d{1,2}h\d?x", "o marcador `x` de minuto da convencao desta fabrica"),
    # O SUBLINHADO (10/11/2026). Prosa portuguesa nao tem sublinhado: toda cadeia
    # com um e nome de chave, de campo ou de constante. Esta regua e de FORMATO
    # como as tres de cima, e por isso ela pega a chave DENTRO de uma frase, onde
    # `conferir_nao_e_chave_de_maquina` (que e sobre o texto INTEIRO) nao chega —
    # e era exatamente ali que `observacao_de_mercado` estava: dentro do `<li>`
    # de procedencia da F2, "Maior carga maxima que vimos no varejo — 120. Tipo:
    # observacao_de_mercado. Fichas de varejo lidas em (...)".
    #
    # MEDIDA ANTES DE ENTRAR, nas 10 URLs do sitemap: UMA ocorrencia de
    # sublinhado em todo o texto de prosa servido, e ela era o defeito. Zero
    # falso positivo — por isso esta regua pode ser de substring sem repetir o
    # erro do `so` dentro de "nosso".
    (r"\b[a-z0-9]+_[a-z0-9_]+\b", "identificador com sublinhado; prosa portuguesa "
                                   "nao tem sublinhado, entao isto e nome de chave"),
)


# CHAVE DE MAQUINA COMO O TEXTO INTEIRO, E ELA NAO E PALAVRA NEM FORMATO
# (10/11/2026).
#
# AS DUAS REGUAS ABAIXO NAO A PEGARIAM, E A PROVA E QUE NENHUMA PEGOU: a F2
# serviu `observacao_de_mercado` em texto visivel, na dobra "Como a gente chegou
# nesses numeros", desde que aquela dobra nasceu. A lista de acento procura
# PALAVRA portuguesa sem acento, e `observacao_de_mercado` nao e palavra: e um
# identificador. O vocabulario de maquina procura FORMATO de data e de hora.
#
# E O PORTAO QUE DEVERIA PEGAR TINHA A EXCLUSAO ESCRITA NO PROPRIO COMENTARIO:
# `textos_de_tela_do_dado`, em `teste-afirmacao-de-tela.py`, pula toda cadeia sem
# espaco dizendo "SEM ESPACO = IDENTIFICADOR, nunca frase" — e aquela frase esta
# CERTA sobre o dado e FALSA sobre a tela, porque o PHP promovia o identificador
# a frase. Mesma cadeia, papel oposto: a assinatura da 20.7, a mesma do campo
# `fonte` de 09/11, um degrau abaixo.
#
# A REGUA E SOBRE O TEXTO INTEIRO DE PROPOSITO. Chave DENTRO de uma frase pode
# ser legitima — a propria pagina cita o nome de um degrau quando explica a
# escada — e cobrar substring reprovaria texto certo, que e o erro que esta ilha
# ja pagou duas vezes na regua de acento (o `so` dentro de "nosso" e "isso").
CHAVE_DE_MAQUINA = re.compile(r"^[a-z0-9]+(?:[_-][a-z0-9]+)+$")


def conferir_nao_e_chave_de_maquina(textos):
    """Texto de tela que e, INTEIRO, um identificador de maquina REPROVA."""
    for onde, texto in textos:
        limpo = texto.strip().rstrip(".")
        assert not CHAVE_DE_MAQUINA.match(limpo), (
            "32.4: %s serve %r, que e chave de maquina e nao frase de leitor. "
            "Chave na tela e o vocabulario de quem escreveu a fabrica, nunca o de "
            "quem le a pagina." % (onde, limpo[:120]))


def conferir_acento_na_tela(textos):
    """Toda frase que a tela serve tem de estar acentuada (secao 8).

    A LACUNA DE MOLDE SAI ANTES, pelo mesmo motivo que ela sai antes das reguas
    de formato, e ESTA FUNCAO NAO A TIRAVA (10/11/2026, 16h4xZ). Acusou no minuto
    em que `titulo` entrou na tupla de cima: o molde
    `ressalva_pico_nenhum_nominal` serve *"Um deles se chama, letra por letra,
    “{titulo}”"*, e `titulo` ali e o NOME DA LACUNA — quem a preenche e o molde,
    antes de a frase existir. Chamar isso de palavra sem acento e reprovar a
    pagina certa, que e o caminho mais curto para alguem passar a ignorar o
    portao (20.5). A nota de `_RE_LACUNA_DE_MOLDE` abaixo ja escreveu esta licao
    para a regua do sublinhado, nesta mesma manha, e a licao nao tinha chegado
    aqui: `sem_lacuna_de_molde` esta definida DEPOIS desta funcao no arquivo, e
    por isso ela se chama aqui dentro, em tempo de execucao.
    """
    for onde, texto in textos:
        baixo = sem_lacuna_de_molde(texto).lower()
        for forma in SEM_ACENTO_NA_TELA:
            assert forma not in baixo, (
                "texto de tela sem acento em %s: a forma %r aparece em %r. Texto de "
                "arquivo ASCII nao vai para a tela cru." % (onde, forma, texto[:120]))
        for forma in SEM_ACENTO_PALAVRA_INTEIRA:
            assert not re.search(r"\b%s\b" % re.escape(forma), baixo), (
                "texto de tela sem acento em %s: a palavra %r aparece inteira em %r. "
                "Texto de arquivo ASCII nao vai para a tela cru."
                % (onde, forma, texto[:120]))


# A LACUNA DE MOLDE NAO E TEXTO DE TELA, E ELA REPROVOU TEXTO CERTO NO MINUTO EM
# QUE A REGUA DO SUBLINHADO NASCEU (10/11/2026).
#
# A regua do sublinhado acima reprovou `gerar-f1.py --conferir` com a mensagem
# certa pelo motivo errado: o molde `veredito_bicicleta_eletrica` traz
# `{lim_w}`, e `lim_w` tem sublinhado porque e o NOME DA LACUNA — quem a
# preenche e o molde, antes de a frase existir. Chamar isso de vocabulario de
# maquina na tela e reprovar a pagina certa, que e o caminho mais curto para
# alguem passar a ignorar o portao (20.5), e foi assim que o portao de pixel
# desta ilha quase morreu em 30/10.
#
# A LACUNA SAI ANTES DAS REGUAS DE FORMATO, e a conta de quem a preenche e de
# outro portao: `teste-institucional.py` ja reprova *"molde que o preenchedor
# nao conhece"*, que e o unico mundo em que uma lacuna chegaria crua a tela.
# Duas reguas, duas perguntas — a mesma separacao que a 20.5 pede.
_RE_LACUNA_DE_MOLDE = re.compile(r"\{[^}]*\}")


def sem_lacuna_de_molde(texto):
    """O texto sem as lacunas `{ASSIM}`, que sao slot e nao frase."""
    return _RE_LACUNA_DE_MOLDE.sub(" ", texto)


def conferir_vocabulario_de_maquina(textos):
    """Data ISO, hora Zulu, o marcador de minuto desta fabrica e o sublinhado."""
    for onde, texto in textos:
        alvo = sem_lacuna_de_molde(texto)
        for padrao, porque in VOCABULARIO_DE_MAQUINA:
            achado = re.search(padrao, alvo)
            assert achado is None, (
                "32.4: %s serve %r, que e %s: %r"
                % (onde, achado.group(0), porque, texto[:120]))


def fonte_na_tela(cid, registro):
    """O que a tela diz sobre a procedencia desta regua — e nada mais.

    ESTA E A UNICA FUNCAO QUE RESPONDE ESTA PERGUNTA NAS TRES FERRAMENTAS
    (10/11/2026). Ate 09/11 eram TRES: esta, a `fonte_na_tela` de `gerar-f3.py`
    (que tinha a guarda do nome do dono) e a `fonte_na_tela_legal` de
    `gerar-f1.py` (que nao tinha nenhuma das duas, e cujo comentario AFIRMAVA
    que o `fonte` das constantes legais "ja e frase de leitor, porque foi escrito
    sabendo que iria para a tela"). A afirmacao era falsa e estava no ar: e a
    32.5-d, o comentario que declara um mecanismo e nao mede nada.

    As quatro reguas correm AQUI, no ponto em que o dado vira texto, e nao no
    ponto em que o texto e impresso — por isso elas alcancam tambem as seis
    frases que hoje nao sao impressas e viajam no JSON da pagina.
    """
    texto = FONTE_NA_TELA.get(cid) or (registro.get("fonte") or "")
    onde = "a frase de procedencia de %r" % cid
    for palavra in PALAVRAS_DE_BASTIDOR:
        assert palavra.lower() not in texto.lower(), (
            "32.4: a frase de procedencia de %r carrega a palavra de bastidor %r e ela "
            "iria para a tela: %r. Declare a frase de leitor em FONTE_NA_TELA."
            % (cid, palavra, texto[:120]))
    for proibido in NUNCA_NA_PAGINA_PUBLICA:
        assert proibido.lower() not in texto.lower(), (
            "32.4: a frase de procedencia de %r carrega %r, que e bastidor da fabrica "
            "na pagina publica: %r. Declare a frase de leitor em FONTE_NA_TELA."
            % (cid, proibido, texto[:120]))
    conferir_acento_na_tela([(onde, texto)])
    conferir_vocabulario_de_maquina([(onde, texto)])
    conferir_nao_e_chave_de_maquina([(onde, texto)])

    return texto


# ---------------------------------------------------------------------------
# O TIPO DA REGUA, NA VOZ DO LEITOR — E A LISTA E COBRADA INTEIRA CONTRA
# `dados/constantes.json` (10/11/2026)
# ---------------------------------------------------------------------------
#
# O DEFEITO, MEDIDO NO AR AS 13h2xZ DE 10/11/2026, em texto visivel da F2:
#
#     "Maior carga maxima que vimos no varejo — 120. Tipo: observacao_de_mercado."
#
# As outras CINCO reguas da mesma lista serviam frase de leitor na MESMA tela
# ("medicao de terceiro, nomeada", "identidade matematica, nao depende de
# fonte"). Uma servia a chave.
#
# A CAUSA: o mapa que traduzia tipo em frase morava dentro de
# `snippets/rodametria-f2.php` com QUATRO entradas escritas a mao, e esta ilha
# declara NOVE tipos em `dados/constantes.json`. O fallback era
# `return isset( $mapa[ $tipo ] ) ? $mapa[ $tipo ] : (string) $tipo;` — e chave
# que cai num `return $tipo` nao reclama: ela VIRA a frase. E o item 1 de 09/11
# outra vez ("tres geradores, tres decisoes de fallback, e o da F2 cai no `id`"),
# agora em cima do tipo e nao do nome do produto.
#
# CINCO DOS NOVE ESTAVAM ARMADOS, nao um: `oficial` — que e o tipo dos limiares
# legais da F1 —, `afirmacao_qualitativa`, `observacao_de_mercado`,
# `entrada_do_leitor` e `afirmacao_de_terceiro`. So um e impresso hoje porque a
# F2 serve seis reguas; os tres `*-respostas.json` usam OITO dos nove tipos.
# Buraco pre-aberto, como o de ontem.
#
# POR QUE O MAPA SAIU DO PHP: ele era a segunda declaracao do mesmo fato que a
# 20.7 proibe nesta ilha, e "duas declaracoes do mesmo fato comecam iguais e so
# uma sobe" — foi literalmente o que aconteceu, a declaracao do JSON chegou a
# nove e o mapa do PHP ficou em quatro. A frase nasce AQUI, no ponto em que o
# dado vira texto; viaja no `*-respostas.json` como `tipo_na_tela`; e o PHP
# IMPRIME O QUE RECEBE, sem mapa e portanto sem fallback que possa cair na chave.
#
# A COMPLETUDE E COBRADA COMO NUMERO CONTRA NUMERO, pela licao da 20.10, nas
# duas direcoes: tipo novo no JSON reprova na bancada, nunca na tela; e frase
# que sobrou aqui depois de o tipo sair do JSON tambem reprova, porque
# declaracao sem dono envelhece calada.
TIPO_NA_TELA = {
    "oficial":
        "norma oficial, lida na fonte",
    "identidade_matematica":
        "identidade matemática, não depende de fonte",
    "medicao_de_terceiro":
        "medição de terceiro, nomeada",
    "afirmacao_qualitativa":
        "afirmação de terceiro sem número, e mais de um publicador diz o mesmo",
    "decisao_da_ilha":
        "decisão nossa, e está dito que é nossa",
    "observacao_de_mercado":
        "faixa que a gente observou no varejo, numa data",
    "entrada_do_leitor":
        "número que você informa, e não é nosso",
    # ERA `pendente, sem valor publicado` — e `pendente` e VALOR DO ENUM de
    # `status` do banco, servido como palavra de leitor (item 3 do despacho de
    # 11/11/2026). A frase de leitor nao usa o nome que o banco da ao estado.
    "pendente":
        "ainda sem número publicado, e o porquê está nesta lista",
    "afirmacao_de_terceiro":
        "número que circula por aí, e esta página o contradiz",
}


def tipo_na_tela(tipo):
    """O que a tela diz sobre o TIPO de uma regua — e tipo sem frase DENUNCIA.

    DENUNCIA e nunca escolhe, pela 20.7. O mapa antigo ESCOLHIA: devolvia a
    propria chave, e foi por isso que `observacao_de_mercado` foi para a tela.
    Aqui o gerador PARA antes de gravar, que e o lugar certo de parar — a mesma
    decisao que `fonte_na_tela` ja tomava para a frase de procedencia.
    """
    texto = TIPO_NA_TELA.get(tipo)
    assert texto, (
        "32.4: o tipo de constante %r nao tem frase de leitor em TIPO_NA_TELA, e "
        "iria para a tela como chave de maquina. Declare a frase aqui." % (tipo,))
    onde = "a frase do tipo %r" % tipo
    conferir_acento_na_tela([(onde, texto)])
    conferir_vocabulario_de_maquina([(onde, texto)])
    conferir_nao_e_chave_de_maquina([(onde, texto)])

    return texto


def tipos_declarados_no_json(caminho=None):
    """As chaves de `tipos_de_constante` de `dados/constantes.json`.

    `carregar_constantes()` de `regras/f2.py` devolve `{id: registro}` e PERDE
    esta secao — ela nao e constante, e a declaracao dos tipos. Por isso a regua
    de completude le o arquivo cru em vez de reaproveitar aquele carregador.
    """
    caminho = caminho or os.path.join(ILHA, "dados", "constantes.json")
    with open(caminho, encoding="utf-8") as f:
        bruto = json.load(f)

    return bruto.get("tipos_de_constante") or {}


def conferir_tipos_na_tela_completos(declarados=None):
    """NOVE contra NOVE: a lista daqui e a declaracao do JSON, nas duas direcoes.

    Devolve quantos tipos conferiu, para quem chama poder IMPRIMIR o numero —
    portao que nao diz sobre quantos decidiu aprova com cara de completo, que e
    o que a 20.4 e a 20.8 cobram da janela do log.
    """
    if declarados is None:
        declarados = tipos_declarados_no_json()
    declarados = set(declarados.keys() if hasattr(declarados, "keys") else declarados)
    com_frase = set(TIPO_NA_TELA.keys())

    assert declarados, (
        "dados/constantes.json nao declara `tipos_de_constante`, e e dele que esta "
        "regua tira a lista. Sem a declaracao nao ha o que conferir, e aprovar "
        "sobre lista vazia e o portao inerte da 20.8.")

    faltam = sorted(declarados - com_frase)
    sobram = sorted(com_frase - declarados)
    assert not faltam, (
        "32.4: %d tipo(s) declarado(s) em dados/constantes.json sem frase de leitor "
        "em TIPO_NA_TELA: %s. Sem a frase, a chave de maquina vai para a tela."
        % (len(faltam), ", ".join(faltam)))
    assert not sobram, (
        "TIPO_NA_TELA tem %d frase(s) para tipo que dados/constantes.json nao "
        "declara: %s. Frase sem dono envelhece calada." % (len(sobram), ", ".join(sobram)))

    return len(declarados)


def _valor(campo):
    if isinstance(campo, dict):
        return campo.get("valor")
    return campo


def frase_do_bloco_de_compra(quantos, cabem_no_wh):
    """A frase de abertura do bloco de compra, DERIVADA da contagem da vitrine.

    POR QUE ELA NASCEU AQUI EM 29/10/2026: ela era uma string digitada dentro do
    PHP — "Nenhum destes entrou pela conta de Wh: a ficha deles não declara
    tensão nem amperagem" — e portanto uma afirmacao sobre o ESTADO DO BANCO que
    nenhum portao conferia. Hoje ela e verdadeira; no dia em que um registro
    declarar V e Ah com oferta aberta, o cartao entra em `cabem_no_wh` e o
    paragrafo acima dele continua dizendo que nenhum entrou. E a mesma familia
    da 32.5-d: regra escrita para o mundo que existia, sa por falta de dado que
    a contradiga. Agora o numero e contado e a frase sai dele.

    E ela DEIXOU DE NOMEAR A CAUSA de proposito. Nomeando, o bloco dizia a mesma
    coisa tres vezes na mesma tela: o paragrafo, a linha `bateria não declarada`
    do cartao e o rotulo do grupo do cartao. A causa e por cartao — cada um pode
    estar aqui por motivo diferente — e e o cartao que a diz.
    """
    if quantos <= 0:
        return ""
    if cabem_no_wh == 0:
        if quantos == 1:
            return ("O único com oferta aberta hoje não entrou pela conta de Wh, e o "
                    "cartão dele diz por quê. Vem com o watt do anúncio e o preço com "
                    "a data da leitura.")
        return ("Nenhum dos %d com oferta aberta hoje entrou pela conta de Wh, e cada "
                "cartão diz por quê. Vêm com o watt do anúncio e o preço com a data "
                "da leitura." % quantos)
    if cabem_no_wh == quantos:
        if quantos == 1:
            return ("O único com oferta aberta hoje cabe no Wh que você pediu. Vem com "
                    "o watt do anúncio e o preço com a data da leitura.")
        return ("Os %d com oferta aberta hoje cabem no Wh que você pediu. Vêm com o "
                "watt do anúncio e o preço com a data da leitura." % quantos)
    return ("%d dos %d com oferta aberta hoje cabem no Wh que você pediu e vêm "
            "primeiro; o que cada um dos outros é está escrito no cartão dele."
            % (cabem_no_wh, quantos))


def quem_declara(registro, campo, escada):
    """A atribuicao que a tela imprime ao lado de um numero colhido.

    A frase NUNCA e digitada aqui: ela sai de `escada_de_fontes.niveis[].na_tela
    .quem_declara` do esquema, alcancada pelo caminho que o proprio banco grava
    — o campo diz qual `fonte` o sustenta, a fonte do registro diz o `nivel`, e
    o nivel diz como se atribui na tela. Entao o dia em que a escada mudar a
    palavra, o cartao muda com ela, e nao ha segunda copia para envelhecer.

    Devolve None quando o campo nao foi colhido: ai nao ha o que atribuir.
    """
    c = registro.get(campo)
    if not isinstance(c, dict) or c.get("valor") is None:
        return None
    fonte = (registro.get("fontes") or {}).get(c.get("fonte")) or {}
    nivel = fonte.get("nivel")
    for n in escada["niveis"]:
        if n["nivel"] == nivel:
            return (n.get("na_tela") or {}).get("quem_declara")
    return None


def linhas_do_banco(veiculos):
    """Uma linha por registro do banco que declara V E Ah. Contado, nunca digitado."""
    linhas = []
    for r in veiculos["registros"]:
        if r.get("status") == "excluido_do_banco":
            continue
        v = _valor(r.get("tensao_v"))
        a = _valor(r.get("amperagem_ah"))
        if v is None or a is None:
            continue
        aut = _valor(r.get("autonomia_declarada_km"))
        fonte_campo = (r.get("tensao_v") or {}).get("fonte") if isinstance(r.get("tensao_v"), dict) else None
        fonte = (r.get("fontes") or {}).get(fonte_campo) or {}
        # ESTA LINHA ERA O ITEM 1 DO DESPACHO: ela caia no `id` e servia
        # `scooter-chopper-1000w-48v` em texto visivel, no grupo "Nao declaram
        # tensao nem amperagem", onde a home e a F3 serviam o nome humano.
        nome = nomes.nome_do_registro(r)
        linhas.append({
            "rotulo": nome,
            "id_registro": r["id"],
            "tensao_v": v,
            "amperagem_ah": a,
            "autonomia_declarada_km": aut,
            "fonte": fonte.get("tipo") or "não declarada",
            "fonte_nivel": fonte.get("nivel"),
            "data_leitura": fonte.get("data_leitura"),
            "externa": False,
            "nota": None,
        })
    return linhas


def montar_linha(base, constantes):
    """Monta a linha da tabela com Wh e a faixa degradada nos tres relevos."""
    wh = f2ref.energia_wh(base["tensao_v"], base["amperagem_ah"])
    faixas = {}
    for relevo in f2ref.RELEVOS:
        fator, _cid = f2ref.fator_do_relevo(constantes, relevo)
        f = f2ref.faixa_de_km(base.get("autonomia_declarada_km"), fator)
        if f["tem_km"]:
            faixas[relevo] = {
                "piso_km": f2ref._n(f["piso_km"]),
                "teto_km": f2ref._n(f["teto_km"]),
                "degenerada": f["faixa_degenerada"],
            }
        else:
            faixas[relevo] = {"piso_km": None, "teto_km": None, "causa": f["causa"]}
    saida = dict(base)
    saida["wh"] = f2ref._n(wh)
    saida["wh_bruto"] = int(wh) if wh == int(wh) else float(wh)
    saida["faixas"] = faixas
    saida["externa"] = bool(base.get("externa", False))
    return saida


def conferir_moldes(constantes):
    """O MOLDE PREENCHIDO TEM DE SER, LETRA POR LETRA, A FRASE DA REFERENCIA.

    Esta afirmacao e a unica coisa que impede o arquivo publicado de carregar um
    molde que ninguem usa — o caso em que o navegador preenche um texto e o PHP
    serve outro. Ela varre os quatro mundos da `faixa_de_km`, inclusive os dois
    que o banco de hoje nao produz (plano com faixa degenerada, e o mundo em que
    o degrau 3 existe), porque e a regra do "produza o mundo" da secao 8.
    """
    from fractions import Fraction as F
    casos = [
        (48, 20, 90, "misto", 60),
        (60, 20, 90, "ladeira", 70),
        (36, 10.4, 70, "plano", 25),
        (48, 20, 90, "misto", None),
        (72, 30, 130, "ladeira", 100),
        # OS TRES MUNDOS DO PESO AUSENTE (13/11/2026, item 2 do despacho): sem
        # peso com faixa, sem peso em ladeira (a frase do piso muda de molde) e
        # sem peso nem km do anuncio, que e a ENTRADA QUE O SERVIDOR ENTREGA.
        (48, 20, None, "misto", 60),
        (60, 20, None, "ladeira", 70),
        (48, 20, None, "misto", None),
    ]
    for c in casos:
        r = f2ref.responder(*c, constantes=constantes)
        v, ah, peso, relevo, aut = c
        esperado = f2ref.MOLDES["wh"].format(
            v=f2ref._n(F(str(v))), ah=f2ref._n(F(str(ah)), 1), wh=f2ref._n(r["wh"]))
        assert r["frase_wh"] == esperado, (r["frase_wh"], esperado)

        f = r["faixa"]
        if not f["tem_km"]:
            assert r["frases_km"][0] == f2ref.MOLDES["km_recusa"]
        elif f["faixa_degenerada"] and f["degrau"] == 2:
            assert r["frases_km"][0] == f2ref.MOLDES["km_plano"].format(
                teto=f2ref._n(f["teto_km"]))
        elif f["degrau"] == 2:
            assert r["frases_km"][0] == f2ref.MOLDES["km_degradado"].format(
                relevo_frase=f2ref.RELEVO_FRASE[relevo],
                piso=f2ref._n(f["piso_km"]), teto=f2ref._n(f["teto_km"]))
        # O PAR DE MOLDES DO PESO: informado, NOMEIA; ausente, nao inventa.
        if peso is None:
            assert r["frases_peso"][0] == f2ref.MOLDES["peso"], r["frases_peso"][0]
        else:
            assert r["frases_peso"][0] == f2ref.MOLDES["peso_informado"].format(
                peso=f2ref._n(F(str(peso))))
        # E NENHUMA FRASE ENTREGUE SEM PESO PODE CARREGAR UM NUMERO DE KG: e a
        # afirmacao que o item 2 do despacho de 13/11/2026 cobra, e ela e sobre
        # a frase SERVIDA, nao sobre a escolha do molde.
        if peso is None:
            for frase in r["frases_peso"]:
                assert " kg" not in frase, (
                    "a resposta sem peso informado cita kg: %r" % frase)

        # ITEM 1: NENHUMA frase da caixa pode negar o numero que a propria
        # caixa serve. A oracao proibida e "nao os <teto> km", com o teto que
        # esta publicado na faixa — era exatamente o que o `km_degradado` dizia.
        if f["tem_km"]:
            teto_tela = f2ref._n(f["teto_km"])
            for frase in r["frases_km"] + r["frases_peso"]:
                nua = frase.replace("\u00e3", "a")
                assert ("nao os %s km" % teto_tela) not in nua.lower(), (
                    "a caixa nega o topo da faixa que ela mesma serve: %r" % frase)

    # O mundo que o banco nao tem: o degrau 3 publicavel.
    fator, _ = f2ref.fator_do_relevo(constantes, "misto")
    f3 = f2ref.faixa_de_km(None, fator, consumo_wh_por_km=20, wh=960)
    assert f3["tem_km"] and f3["degrau"] == 3, f3
    assert f2ref.MOLDES["km_absoluto"].format(
        wh="960", piso=f2ref._n(f3["piso_km"])).startswith("Com 960 Wh")


def montar(constantes, veiculos, pecas, escada):
    # NOVE CONTRA NOVE, antes de montar qualquer coisa (10/11/2026): tipo novo
    # em `dados/constantes.json` sem frase de leitor para a tela REPROVA aqui, e
    # nao na pagina servida.
    conferir_tipos_na_tela_completos()

    conferir_moldes(constantes)
    CONSTANTES_NA_TELA = (
        "energia-wh-tensao-vezes-amperagem",
        "fator-relevo-ladeira-contra-plano",
        "fator-relevo-misto",
        "calibracao-autonomia-declarada-contra-medida",
        "consumo-absoluto-wh-por-km-patinete",
        "teto-de-carga-do-mercado-brasileiro",
    )
    conferir_acento_na_tela(
        [("fonte de " + cid, fonte_na_tela(cid, constantes[cid]))
         for cid in CONSTANTES_NA_TELA]
        + [("molde " + k, v) for k, v in f2ref.MOLDES.items()]
        + [("externa " + e["rotulo"], e["fonte"] + " " + (e.get("nota") or ""))
           for e in EXTERNAS])
    exemplo = f2ref.responder(constantes=constantes, **EXEMPLO)

    linhas = [montar_linha(l, constantes) for l in linhas_do_banco(veiculos)]
    linhas_externas = [montar_linha(dict(e, externa=True), constantes) for e in EXTERNAS]

    # Prestacao de contas da secao 7, contada sobre o banco inteiro.
    wh_exemplo = f2ref.energia_wh(EXEMPLO["tensao_v"], EXEMPLO["amperagem_ah"])
    grupos = f2ref.grupos_de_compra(veiculos["registros"], wh_exemplo)

    def ficha(r):
        af = r.get("afiliado") or {}
        cot = (r.get("cotacoes") or [{}])[0] if r.get("cotacoes") else {}
        # A MESMA FUNCAO, e esta era a chamada que servia os TRES slugs do grupo
        # "Fora do banco" na ficha do cartao.
        nome = nomes.nome_do_registro(r)
        return {
            "id": r["id"],
            "nome": nome,
            "tipo_comercial": r.get("tipo_comercial"),
            "status": r.get("status"),
            "watt_sem_rotulo": _valor(r.get("potencia_declarada_sem_rotulo_w")),
            "tensao_v": _valor(r.get("tensao_v")),
            "amperagem_ah": _valor(r.get("amperagem_ah")),
            "carga_max_kg": _valor(r.get("carga_max_kg")),
            # A AUTONOMIA DECLARADA NO CARTAO, e ela nao e enfeite: esta pagina
            # RESPONDE autonomia, e o cartao dela vinha calado sobre o unico
            # numero de autonomia que a oferta linkada publica. A atribuicao vem
            # junta e sai da escada (nivel 6 = "pelo vendedor"), porque numero de
            # nivel 6 na tela sem dizer de quem e promessa da ilha.
            "autonomia_declarada_km": _valor(r.get("autonomia_declarada_km")),
            "autonomia_quem_declara": quem_declara(r, "autonomia_declarada_km", escada),
            "preco_brl": cot.get("valor_brl"),
            "preco_loja": cot.get("loja"),
            # ITEM 3 DO DESPACHO DE 30/10/2026: o PROGRAMA da cotacao viaja ao
            # lado do nome de tela dela. Sem ele a tela nao tinha como saber se
            # o preco que ela publica e da MESMA loja que o botao abre — e dois
            # cartoes serviam "R$ 8.244,00 na Mercado Livre" com o botao "Ver
            # ofertas na Shopee". Comparar nome de tela com nome de tela
            # funcionaria hoje e quebraria calado no dia em que uma loja mudar
            # de grafia num dos dois lados.
            "preco_programa": cot.get("programa"),
            "preco_data": cot.get("data_leitura"),
            "url_busca": af.get("url_busca"),
            # A FICHA, quando o casamento do bloco 3d a achou. Pela 25.2 ela
            # vira o BOTAO e a busca desce para a linha discreta — e e a tela
            # que faz essa troca, nao o banco: o banco guarda as duas, porque
            # ficha morre e busca nao.
            "url_afiliado_da_ficha": af.get("url"),
            "url_produto": af.get("url_produto"),
            "programa": af.get("programa"),
            "degrau": af.get("degrau"),
            "imagem": imagem_do_cartao_de_veiculo(r),
        }

    grupos_tela = {k: [ficha(r) for r in v] for k, v in grupos.items()}

    # A VITRINE: todo item PUBLICAVEL e com saida de compra (25.2), NA ORDEM DA
    # SECAO 7 — elegibilidade tecnica completa primeiro, e quem falha numa
    # condicao nunca vem antes de quem passa em todas.
    #
    # A PRIMEIRA VERSAO DESTA FUNCAO ESTAVA ERRADA, e quem a pegou foi a mutacao
    # que PRODUZ O MUNDO (secao 8), rodada em 29/10/2026: ela lia SO o grupo
    # `nao_declaram_v_ou_ah`, porque e o unico que o banco de hoje enche. Com um
    # registro fabricado declarando V, Ah E oferta aberta, o item caia em
    # `de_outro_wh` e DESAPARECIA da vitrine — item publicavel com piso fora do
    # bloco de compra, que e o avesso da 25.2. A regua nasceu para um mundo que
    # nunca aconteceu e nao podia falhar ate o mundo existir.
    ORDEM_DOS_GRUPOS = (
        ("cabem_no_wh", "cabe no Wh que você pediu"),
        ("de_outro_wh", "bateria de outra faixa de energia"),
        ("nao_declaram_v_ou_ah", "a ficha não declara a bateria"),
    )
    vitrine = []
    quantos_por_grupo = {}
    for chave, rotulo in ORDEM_DOS_GRUPOS:
        parte = [dict(f, rotulo_do_grupo=rotulo) for f in grupos_tela[chave]
                 if f["status"] == "publicavel" and f["url_busca"]]
        parte.sort(key=lambda f: (f["tipo_comercial"] != "patinete",
                                  -(f["watt_sem_rotulo"] or 0)))
        quantos_por_grupo[chave] = len(parte)
        vitrine.extend(parte)

    frase_de_abertura = frase_do_bloco_de_compra(len(vitrine),
                                                 quantos_por_grupo["cabem_no_wh"])
    # AS CINCO FRASES SAO CONFERIDAS, NAO SO A QUE O BANCO DE HOJE ACENDE. E o
    # proprio defeito que esta funcao veio consertar: texto que so e lido no
    # mundo que existe envelhece sao. Os mundos sao fabricados aqui — vitrine
    # de 1 e de 4, com 0, com todos e com parte cabendo no Wh.
    conferir_acento_na_tela(
        [("frase do bloco de compra %r" % (c,), frase_do_bloco_de_compra(*c))
         for c in ((1, 0), (4, 0), (1, 1), (4, 4), (4, 1))]
        + [("frase do bloco de compra, vitrine vazia", frase_do_bloco_de_compra(0, 0))])

    pecas_pub = [ficha(r) for r in pecas["registros"]
                 if r.get("status") == "publicavel" and (r.get("afiliado") or {}).get("url_busca")]

    return {
        "id": "f2-respostas",
        "ilha": "rodametria",
        "ferramenta": "F2",
        "bloco": "3b",
        "gerado_em": __import__("datetime").datetime.utcnow().strftime("%Y-%m-%d"),
        "gerado_por": "ferramentas/gerar-f2.py",
        "referencia": "ferramentas/f2-referencia.py",
        "especificacao": "dados/especificacao-calculadoras.md, secao 2",
        "publicar": True,
        "nota": "Tudo que a F2 serve na tela sai daqui: nenhum numero e nenhuma frase "
                "da F2 e digitado dentro do snippet PHP. As linhas do banco sao "
                "CONTADAS de dados/veiculos.json; as duas externas estao marcadas "
                "`externa: true` com fonte e data dentro da linha.",
        "campos": {
            "tensoes_v": TENSOES,
            "amperagens_ah": AMPERAGENS,
            "relevos": list(f2ref.RELEVOS),
            "exemplo": EXEMPLO,
        },
        "constantes_usadas": {
            cid: {
                "valor": constantes[cid].get("valor"),
                "status": constantes[cid].get("status"),
                "tipo": constantes[cid].get("tipo"),
                # A FRASE DO TIPO, E ELA NASCE AQUI (10/11/2026). O `tipo` acima
                # continua viajando porque e a chave de maquina que o dado precisa
                # ter; o que a TELA imprime e este campo, e o PHP nao tem mais
                # mapa nenhum para traduzir um do outro.
                "tipo_na_tela": tipo_na_tela(constantes[cid].get("tipo")),
                "fonte": fonte_na_tela(cid, constantes[cid]),
                "url": constantes[cid].get("url"),
                "verificado_em": constantes[cid].get("verificado_em"),
            }
            for cid in ("energia-wh-tensao-vezes-amperagem",
                        "fator-relevo-ladeira-contra-plano",
                        "fator-relevo-misto",
                        "calibracao-autonomia-declarada-contra-medida",
                        "consumo-absoluto-wh-por-km-patinete",
                        "teto-de-carga-do-mercado-brasileiro")
        },
        # Os moldes de frase viajam INTEIROS, de um lugar so: e deles que o
        # navegador monta a resposta quando a pessoa troca um campo, e e deles
        # que o PHP monta a resposta pre-renderizada. Duas metades lendo o
        # mesmo molde nao podem dizer coisas diferentes para a mesma entrada.
        "frases_molde": dict(f2ref.MOLDES),
        "relevo_frase": dict(f2ref.RELEVO_FRASE),
        "fatores_de_relevo": {
            relevo: str(f2ref.fator_do_relevo(constantes, relevo)[0])
            for relevo in f2ref.RELEVOS
        },
        "fatores_de_relevo_tela": {
            relevo: f2ref._n(f2ref.fator_do_relevo(constantes, relevo)[0], 2)
            for relevo in f2ref.RELEVOS
        },
        "degrau_3_disponivel": f2ref.constante_publicavel(
            constantes, "consumo-absoluto-wh-por-km-patinete") is not None,
        "resposta_exemplo": {
            "entrada": exemplo["entrada"],
            "wh_tela": exemplo["wh_tela"],
            "piso_km_tela": exemplo["piso_km_tela"],
            "teto_km_tela": exemplo["teto_km_tela"],
            "frase_wh": exemplo["frase_wh"],
            "frases_km": exemplo["frases_km"],
            "frase_porque_da_recusa": exemplo["frase_porque_da_recusa"],
            "frases_peso": exemplo["frases_peso"],
            "frases_calibracao": exemplo["frases_calibracao"],
        },
        "tabela": {
            "do_banco": linhas,
            "externas": linhas_externas,
            "total_do_banco": len(linhas),
            "total_externas": len(linhas_externas),
        },
        "compra": {
            "vitrine": vitrine,
            "frase_de_abertura": frase_de_abertura,
            "grupos": grupos_tela,
            "contagem": {k: len(v) for k, v in grupos_tela.items()},
            "total_registros_veiculos": len(veiculos["registros"]),
            "pecas_publicaveis": pecas_pub,
            "pecas_que_a_resposta_pede": ["bateria por V/Ah", "carregador pela tensão"],
        },
    }


def main():
    conferir = "--conferir" in sys.argv
    constantes = f2ref.carregar_constantes()
    with open(os.path.join(ILHA, "dados", "veiculos.json"), encoding="utf-8") as f:
        veiculos = json.load(f)
    with open(os.path.join(ILHA, "dados", "pecas.json"), encoding="utf-8") as f:
        pecas = json.load(f)
    with open(os.path.join(ILHA, "dados", "esquema-banco.json"), encoding="utf-8") as f:
        escada = json.load(f)["escada_de_fontes"]

    novo = montar(constantes, veiculos, pecas, escada)
    texto = json.dumps(novo, ensure_ascii=False, indent=2) + "\n"

    if conferir:
        if not os.path.exists(SAIDA):
            print("REPROVADO: %s nao existe. Rode sem --conferir." % SAIDA)
            return 1
        atual = open(SAIDA, encoding="utf-8").read()
        # O SELO `gerado_em` SAI DA COMPARACAO, E ISSO E CONSERTO MEDIDO, NAO
        # FROUXIDAO (30/10/2026). Ele e o RELOGIO DA EXECUCAO (ver `montar`),
        # nao um dado derivado das entradas: a F2 nao depende da data para
        # nada que ela calcula. Comparando-o, este portao reprovava a pagina
        # CERTA todo dia seguinte ao que ela foi gerada — medido as 10h3xZ de
        # 30/10/2026, com a bancada acusando `REPROVADO` e a unica diferenca
        # entre o arquivo no ar e o recem-gerado sendo `2026-10-29` ->
        # `2026-10-30`. E o perigo que a 20.5 e a 32.5-b nomeiam com todas as
        # letras: portao que reprova pagina certa e o caminho mais curto para
        # alguem passar a ignora-lo. A irma `gerar-vitrine-de-produto.py` ja
        # fazia certo (`'gerado_em': anuncios['gerado_em']`, herdada do dado),
        # e os `coletar-*` selam a data da MEDICAO, que e procedencia e tem de
        # entrar. O que o portao continua cobrando e TODO o resto do arquivo.
        # A NEUTRALIZACAO DOS RELOGIOS VEM DA REGRA, E A COPIA QUE MORAVA AQUI
        # FOI REMOVIDA EM 17/12/2026 as 19h4xZ — pelo mesmo motivo, e com o mesmo
        # numero, que removeu a do `gerar-f1.py` as 16h3xZ do mesmo dia: ela
        # neutralizava UM relogio e o banco passou a ter DOIS. Esta copia
        # reprovou de verdade, nesta passada, no minuto em que a fatia da home
        # nasceu — `REPROVADO: ... FORA do selo gerado_em`, com o arquivo CERTO.
        #
        # E O PORTAO QUE PROIBE ESTA COPIA NAO A VIA: a regua dele era
        # `def sem_o?_selo`, que casa `sem_o_selo` e `sem__selo` e NAO casa
        # `sem_selo`, que e o nome que as duas copias tinham. Escrita contra o
        # nome da funcao da REGRA em vez de contra o nome da COPIA, ela ficou
        # verde com duas copias de pe. Corrigida na mesma passada.
        a = selo_de_geracao.sem_o_selo(atual)
        b = selo_de_geracao.sem_o_selo(texto)
        if a is None:
            print("REPROVADO: o arquivo gravado nao e JSON legivel (%s)" % SAIDA)
            return 1
        if b is None:
            print("REPROVADO: a referencia nao produziu JSON legivel (%s)" % SAIDA)
            return 1
        if a != b:
            print("REPROVADO: dados/f2-respostas.json esta diferente do que a "
                  "referencia produz agora, FORA dos relogios (`gerado_em` e `fatias_mudaram_em`). Rode "
                  "`python3 ferramentas/gerar-f2.py`.")
            return 1
        print("APROVADO: dados/f2-respostas.json bate com a referencia "
              "(os DOIS relogios ficam fora da comparacao, de "
              "proposito: `gerado_em` e o da execucao e `fatias_mudaram_em` e "
              "derivado do proprio conteudo, e nenhum dos dois entra no que a F2 "
              "calcula).")
        return 0

    # A ESCRITA PERGUNTA SE MUDOU ALGO ALEM DO SELO (17/12/2026). Arquivo que nao
    # mudou nao e reescrito, e o selo VELHO fica — senao esta ferramenta publica
    # frescor que a resposta nao tem, e o `dateModified` de quem a le vai junto.
    novo, mudou = selo_de_geracao.selos_a_gravar(
        novo, selo_de_geracao.ler_se_existe(SAIDA), FATIAS)
    if not mudou:
        print("%s ja estava em dia; o selo `gerado_em` FICA em %s, porque nenhuma "
              "resposta mudou (17/12/2026)." % (SAIDA, novo.get("gerado_em")))
        return 0
    texto = json.dumps(novo, ensure_ascii=False, indent=2) + "\n"
    with open(SAIDA, "w", encoding="utf-8") as f:
        f.write(texto)
    c = novo["compra"]["contagem"]
    print("gravado %s" % SAIDA)
    print("  tabela: %d linhas do banco + %d externas"
          % (novo["tabela"]["total_do_banco"], novo["tabela"]["total_externas"]))
    print("  vitrine: %d item(ns) publicavel(eis) com piso de compra"
          % len(novo["compra"]["vitrine"]))
    print("  prestacao de contas (soma fecha %d registros): %s"
          % (novo["compra"]["total_registros_veiculos"], c))
    return 0


if __name__ == "__main__":
    sys.exit(main())
