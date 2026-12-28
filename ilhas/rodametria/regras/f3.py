#!/usr/bin/env python3
"""
F3 — "AGUENTA O MEU PESO?" — A REFERENCIA.

Este arquivo e o CEREBRO da F3: entrada -> resposta inteira, ja em frase
acentuada. O snippet PHP que vai ao ar e TRADUTOR dele, frase a frase, como a
Robometria faz entre cobertura-r1.py e robometria-r1.php e como a F1 e a F2
desta ilha fazem. O motivo esta na secao 8 do ARQUIPELAGO.md: quem confere
escreve a propria regua, e a regua da DECISAO se escreve duas vezes de
proposito — e o que e FATO EXTERNO (os valores das constantes) mora num lugar
so, que aqui e dados/constantes.json, lido e nunca digitado.

A COISA MAIS IMPORTANTE DESTA FERRAMENTA, E ELA SEPARA A F3 DAS DUAS IRMAS: A
RESPOSTA PRINCIPAL NAO DEPENDE DO BANCO. Dado o peso de quem pilota e o que ele
carrega, a F3 devolve QUANTOS KG DE CARGA MAXIMA A PESSOA PRECISA PROCURAR —
`peso_total x (1 + margem)` —, e isso e aritmetica sobre a entrada da pessoa
mais UMA constante. Nenhum registro do banco participa. A vitrine e a prestacao
de contas vem depois, e sao a segunda camada.

ISSO NAO E DETALHE DE ENGENHARIA: e a razao de esta ferramenta poder ir ao ar
hoje. Em 06/11/2026 o banco desta ilha tem 14 veiculos nao excluidos e TRES
declaram `carga_max_kg` — os tres em 120 kg, os tres lidos em ficha de varejo
grande (nivel 5, que e o piso que a 3.5 da especificacao exige para este
campo) — e NENHUM dos tres tem saida de compra. A F1 foi ao ar hoje de manha
com a vitrine VAZIA e a pagina dizendo por que, com os nomes contados; a F3
nasce com a vitrine vazia pelo MESMO desenho e com a resposta principal
INTEIRA, porque a pergunta "de quanto eu preciso" nao espera o mercado.

O QUE ESTA REFERENCIA SE RECUSA A FAZER, e esta e a metade que a 3.5 da
especificacao escreve com todas as letras:

  - NAO estima carga maxima de veiculo que nao a declara. Sem `carga_max_kg`, o
    veiculo vai para um grupo com nome proprio — "nao declara carga maxima" — e
    nao entra na vitrine. Estimar por aro, por potencia ou por "parece
    reforcado" e inventar dado.
  - NAO fala de garupa, carona nem bagageiro: o bloco 1 nao mediu nada disso.
  - NAO devolve lista vazia em silencio. Lista vazia imprime A CAUSA QUE A
    PAGINA MEDIU — e o numero dela e CONTADO do banco (`maior_teto_do_banco`),
    nunca lido da constante de mercado. A propria constante
    `teto-de-carga-do-mercado-brasileiro` diz isso de si mesma: "NAO entra em
    formula... existe para a tela ... com X CONTADO no banco, e nao digitado".
  - NAO atribui a margem a ninguem. Ela e `decisao_da_ilha`, e a constante
    carrega a busca limpa que NEGOU a fonte de terceiro que o bloco 1 supunha.

E A DECISAO MORA EM FUNCAO PURA, fora do laco que varre o banco: `grupo_do_veiculo()`
recebe a carga maxima, o peso total e a margem, e devolve o grupo. A bancada a
chama direto — com o veiculo exatamente no limite, exatamente na margem, um
grama acima e um grama abaixo — e nenhum desses mundos depende do banco de hoje.
E o "produza o mundo" da secao 8, e nesta ilha ele e obrigatorio: o mundo em que
um veiculo tem carga declarada E oferta aberta NAO EXISTE no banco de hoje, e so
a mutacao que o PRODUZ consegue enxergar a vitrine funcionando.
"""

import importlib.util
import os
import json
import re
import os
from fractions import Fraction

AQUI = os.path.dirname(os.path.abspath(__file__))
ILHA = os.path.dirname(AQUI)   # regras/ fica na raiz da ilha; ver regras/LEIA.md

# Os tres grupos da 3.2, na ORDEM EM QUE A PAGINA OS SERVE. A ordem e regra e
# nao arrumacao: a 3.2 e literal — o grupo do meio "nunca aparece em primeiro
# lugar", porque a secao 7 chama de defeito GRAVE recomendar em primeiro lugar
# um produto que a propria pagina diz nao servir.
GRUPOS_EM_ORDEM = ("folga", "no_limite", "nao_aguenta")

# Nome da constante de cada fato externo. O NUMERO NUNCA aparece neste arquivo.
CONSTANTE_DA_MARGEM = "margem-de-carga-f3"
CONSTANTE_DA_RESSALVA = "ressalva-desempenho-perto-do-teto-de-carga"
CONSTANTE_DO_TETO_DE_MERCADO = "teto-de-carga-do-mercado-brasileiro"

# A CLAUSULA DO ARREDONDAMENTO, DECLARADA NUM LUGAR SO (20.7) — e ela vive em
# DOIS arquivos por desenho: aqui, dentro dos moldes `minimo_explicado*` que a
# tela serve, e no `description` do JSON-LD de `snippets/rodametria-f3.php`, que
# e a camada que a IA ingere (32.4-c). `ferramentas/teste-titulo-da-f3.php`
# cobra a cadeia LITERAL nos dois, como a 25.9 item 3 ja faz nesta ilha.
#
# POR QUE ELA EXISTE, medido no ar em 28/12/2026 pela ronda tecnica: a F3
# imprimia o minimo certo e a frase ao lado nao produzia aquele numero. Com
# 132 + 100 kg a tela dizia *"Os 256 kg sao os seus 232 kg mais uma folga de
# 10%"*, e 232 x 1,1 da 255,2 — o leitor que refaz a conta obtem 255 e le 256.
# A direcao e REGRA e esta escrita em `_teto()`; o que faltava era a tela dizer
# isso. Contado na mesma passada: para totais inteiros de 40 a 300 kg, o teto
# difere do arredondamento comum em 122 dos 261 casos (46,7%) — todo total cujo
# ultimo digito seja 1, 2, 3, 4 ou 5. E a tabela pre-renderizada escondia o
# defeito, porque o caso do `VOZ.md` (108 -> 119, de 118,8) e um dos 139 em que
# as duas direcoes concordam.
# A CADEIA FICA NUMA LINHA SO, de proposito e contra o estilo do arquivo: ela e
# procurada LITERAL nos dois fontes, e quebra de string parte a cadeia no fonte
# sem partir nada na tela — o portao reprovaria o arquivo certo.
CLAUSULA_DO_ARREDONDAMENTO = "sobe para o quilo inteiro seguinte, porque para baixo o número sairia menor do que a folga pede"


# --------------------------------------------------------------------------
# OS MOLDES DE FRASE, NUM LUGAR SO.
#
# A pagina responde em DOIS lugares: o HTML pre-renderizado (que o PHP serve e
# que a IA le sem preencher formulario) e a recomputacao no navegador quando a
# pessoa troca um campo. Se cada um escrevesse a propria frase, a pagina diria
# duas coisas diferentes para a mesma entrada, e nenhum portao veria.
#
# Entao o molde e FATO EXTERNO as duas metades: mora aqui, viaja inteiro para
# dados/f3-respostas.json, e o navegador o preenche. O que continua escrito
# duas vezes de proposito e a DECISAO — qual molde vale em cada mundo.
# --------------------------------------------------------------------------

# A PRATELEIRA COMERCIAL DESTA FERRAMENTA (25/11/2026).
#
# A F3 responde sobre PESO de patinete eletrico — o `h1` dela e "Peso maximo
# suportado por patinete eletrico" —, e a prateleira que responde por ela no
# banco de ofertas e a consulta `veiculos/patinete-eletrico`, de onde sai o piso
# `patinete eletrico adulto`. Uma ferramenta, uma prateleira: ao contrario da F1,
# que responde por quatro categorias legais, esta nao troca de assunto quando a
# pessoa troca o peso.
#
# O NOME QUE VAI PARA A TELA SAI DA `consulta` DO BANCO, acentuada, e nunca da
# `chave`, que e ASCII.
PRATELEIRA = "veiculos/patinete-eletrico"

# A SUPERFICIE DESTA FERRAMENTA, que e o `sub_id_2` dos links que ela serve
# (secao 7). Ate 18/12/2026 esta pagina servia o MESMO encurtamento que a home e
# que a pagina de produto, com a casa do segundo sub-id VAZIA no `utm_content` do
# 301 — medido, nao suposto. A causa inteira esta em `regras/superficies.py`.
SUPERFICIE = "f3"


def _link_da_minha_superficie(piso):
    """O link que a F3 serve, lido do `piso_da_busca` da prateleira dela.

    TERCEIRA ESCRITA DA MESMA DECISAO, de proposito (secao 8) — as outras duas
    sao `link_da_superficie()` de `regras/superficies.py` e
    `_link_da_minha_superficie()` de `regras/f1.py`. O portao
    `ferramentas/teste-sub-id-da-superficie.py` alimenta as tres com o MESMO piso
    fabricado e REPROVA na divergencia.

    NAO CAI PARA O LINK BASE EM SILENCIO, pelo mesmo motivo da irma: o base e da
    pagina de produto, e servi-lo aqui atribui a venda da F3 aquela pagina.
    """
    linha = ((piso or {}).get("por_superficie") or {}).get(SUPERFICIE) or {}
    url = str(linha.get("url_busca") or "").strip()
    sub2 = str(linha.get("sub_id_2") or "").strip()
    if not linha:
        causa = ("o piso nao traz a superficie %r em `por_superficie` — rode "
                 "`ferramentas/coletar-piso-da-vitrine.py --gravar`" % SUPERFICIE)
    elif not url:
        causa = str(linha.get("motivo_sem_url_busca") or
                    "a superficie %r esta no piso e sem `url_busca`" % SUPERFICIE)
    elif not url.startswith("https://s.shopee.com.br/"):
        causa = "o link da superficie %r nao e encurtado da Shopee: %r" % (SUPERFICIE, url)
    elif sub2 != SUPERFICIE:
        causa = ("o link da superficie %r declara `sub_id_2` %r — a venda chegaria "
                 "atribuida a outra tela" % (SUPERFICIE, sub2 or None))
    else:
        causa = ""
    return {"url_busca": url if "" == causa else None,
            "sub_id_2": sub2 if "" == causa else None,
            "por_que_nao": causa or None}


MOLDES = {
    # A RESPOSTA PRINCIPAL, e ela nao depende do banco.
    "precisa": (
        "Você e o que carrega dão {total} kg. Procure um que declare pelo menos "
        "{minimo} kg de carga máxima."
    ),
    "precisa_sem_carga": (
        "Com {piloto} kg, procure um que declare pelo menos {minimo} kg de carga "
        "máxima."
    ),
    # A margem, dita como escolha desta ilha e nunca atribuida a terceiro (3.3).
    #
    # DOIS MOLDES ONDE HAVIA UM, E A CAUSA E A CONTA DO LEITOR (28/12/2026).
    # O molde antigo chamava-se `margem` e nao dizia a direcao do
    # arredondamento, entao o numero que ele anunciava NAO SAIA da conta que ele
    # mesmo mostrava em 122 dos 261 totais inteiros possiveis. Agora a frase
    # carrega o valor EXATO (`{exato}`) e a `CLAUSULA_DO_ARREDONDAMENTO`, e quem
    # refaz a conta chega no mesmo lugar. Os dois mundos sao distintos de
    # verdade e por isso tem molde proprio: quando `total x (1 + margem)` ja cai
    # em quilo inteiro nao ha arredondamento nenhum, e dizer "a conta da 220 kg
    # e a gente sobe" seria afirmar um passo que nao aconteceu. A REGRA ela
    # mesma vai nos DOIS, porque o leitor do caso exato tambem precisa saber o
    # que acontece quando sobra fracao.
    "minimo_explicado": (
        "Os {minimo} kg são os seus {total} kg mais uma folga de {pct}%: a conta "
        "dá {exato} kg e a gente " + CLAUSULA_DO_ARREDONDAMENTO + ". A folga é "
        "critério nosso, não de norma: quem compra um que não aguenta o peso "
        "perde o veículo e pode se machucar, e quem compra com folga paga um "
        "pouco mais."
    ),
    "minimo_explicado_exato": (
        "Os {minimo} kg são os seus {total} kg mais uma folga de {pct}%, e aqui "
        "a conta fecha no quilo inteiro — quando sobra fração, ela "
        + CLAUSULA_DO_ARREDONDAMENTO + ". A folga é critério nosso, não de "
        "norma: quem compra um que não aguenta o peso perde o veículo e pode se "
        "machucar, e quem compra com folga paga um pouco mais."
    ),
    "rotulo_precisa": "A carga máxima que você precisa",
    # Os tres grupos da 3.2.
    "titulo_folga": "Aguentam com folga",
    "titulo_no_limite": "Passam, mas no limite",
    "titulo_nao_aguenta": "Não aguentam o seu peso",
    "titulo_sem_carga": "Não declaram carga máxima",
    "titulo_sem_compra": "Declaram a carga e não têm oferta aberta",
    # ESTE ROTULO FALTAVA, E A CONTA DA PRESTACAO DE CONTAS NAO FECHAVA POR
    # CAUSA DELE — medido no ar em 09/11/2026 em /peso-maximo-patinete-eletrico/.
    # A pagina abria dizendo *"Dos 17 veiculos que o nosso banco tem, 3 declaram
    # a carga maxima na ficha. OS OUTROS nao entram nesta conta, e A RAZAO ESTA
    # DITA ABAIXO"* — e a razao estava dita para 11 dos 14 outros. Os TRES
    # `excluido_do_banco` nao apareciam em grupo nenhum: os grupos servidos
    # somavam 14 contra os 17 anunciados.
    #
    # A CAUSA NAO ERA DE DADO: `grupos_de_compra` da f3 ja devolve
    # `fora_do_banco` e o gerador ja o GRAVA no JSON. O `$rotulos` do snippet
    # tinha DUAS chaves, e grupo sem rotulo nao e renderizado — entao o dado
    # estava no ar e invisivel.
    #
    # E A INTENCAO JA ESTAVA ESCRITA DUAS LINHAS ABAIXO, no comentario dos dois
    # rotulos: *"na PRESTACAO DE CONTAS, a conta que fecha os 17 registros"*. A
    # pagina prometia a conta no proprio texto e o comentario do codigo
    # prometia a mesma coisa; o render nao cumpria nenhuma das duas. E a familia
    # do defeito da home de 06/11 — prosa que promete uma conta e nao a fecha.
    "titulo_fora_do_banco": "Fora do banco, e cada um diz por quê",
    # A FAIXA QUE A LOJA DECLARA, E ELA E O AVESSO DO BLOCO DE CIMA (24/12/2026).
    # O bloco acima conta o que a nossa FICHA tem; este conta o que a LOJA
    # escreve. Os dois numeros sao contados — `quantos` e `de_quantos` saem de
    # `carga_na_palavra_da_loja()`, e os quilos saem do titulo colhido.
    #
    # O LEITOR VAI DITO NA FRASE ("a loja escreve"), e sem ele esta frase seria
    # promessa da ilha: carga de titulo de anuncio e nivel 6 da escada de fontes.
    # E a ultima oracao e a que impede a leitura errada: faixa de anuncio nao
    # vira veredito, e quem decide continua sendo a ficha do modelo.
    "carga_na_palavra_da_loja": (
        "Na loja onde a gente colhe os preços, a carga máxima aparece no próprio "
        "título do anúncio: de {de_quantos} anúncios de {prateleira} colhidos em "
        "{colhido_em}, {quantos} escrevem quanto aguentam, de {minimo} kg a "
        "{maximo} kg. Quem escreve esse número é o vendedor, não a ficha do "
        "fabricante — por isso ele não entra na conta acima nem na tabela, e o "
        "{maximo} kg mais alto da loja não é o mesmo tipo de dado que os "
        "{teto_do_banco} kg que as nossas fichas declaram."
    ),
    # DOIS ROTULOS PARA OS MESMOS NOMES, e eles sao dois porque os dois blocos
    # os mostram por motivos diferentes: na RESPOSTA, a carga que cada um
    # declara; na PRESTACAO DE CONTAS, a conta que fecha os 17 registros. Dois
    # blocos com o MESMO titulo leem como a pagina se repetindo, e isso foi
    # medido no ar em 06/11/2026 LENDO A PAGINA, junto com a duplicata do
    # paragrafo de causa que saia nos dois lugares.
    "titulo_aguentam_sem_link": "Aguentam o seu peso, e ainda não têm link de loja",
    # A ressalva SOURCED do grupo do meio (3.4), com o publicador nomeado.
    "ressalva_no_limite": (
        "Quem fica perto do teto declarado costuma não alcançar a velocidade e a "
        "aceleração máximas que o fabricante anuncia — é o que dizem a "
        "espanhola RACE e o brasileiro my-best, que fala em evitar sobrecarga no "
        "motor. Perto do limite, o peso não derruba só a carga: derruba os km."
    ),
    # Cada veiculo, na linha dele.
    "linha_folga": "{nome} declara {carga} kg — {sobra} kg acima do que você precisa.",
    "linha_no_limite": (
        "{nome} declara {carga} kg: até aguenta os seus {total} kg, mas sem a folga "
        "de {pct}% que a gente pede."
    ),
    "linha_nao_aguenta": (
        "{nome} declara {carga} kg — faltam {faltam} kg só para alcançar o seu peso."
    ),
    # A LISTA VAZIA NOMEIA A CAUSA QUE A PAGINA MEDIU (3.5), com o numero CONTADO.
    #
    # E SAO TRES CAUSAS E NAO UMA, porque os consertos sao diferentes e porque a
    # primeira versao desta frase MENTIU. Ela dizia, com um molde so, que
    # "nenhum dos 3 veiculos que declaram carga maxima aguenta os seus 108 kg
    # com folga" — e os tres declaram 120 kg, que cobre com folga os 119 que a
    # regra pede para 108. O que esvaziava a vitrine nao era a CARGA: era a
    # falta de oferta aberta, que e outro eixo. Afirmacao sobre o estado do
    # banco escrita num molde unico e a familia do numero de tela digitado, e
    # foi achada do mesmo jeito que a conversao de milimetro da F1 em 06/11 —
    # LENDO A FRASE QUE SAIU, nao o codigo que a escreve.
    "vazio_por_carga": (
        "Nenhum dos {quantos} veículos com carga declarada e oferta aberta no nosso "
        "banco aguenta os seus {total} kg com folga: o maior teto que temos declarado "
        "é de {teto} kg. Não estimamos a carga de quem não a declara, então aqui a "
        "gente prefere dizer que não tem do que apontar um que talvez não sirva."
    ),
    # TRES MOLDES ONDE HAVIA UM, E A CAUSA E DE CAMADA, NAO DE TEXTO (09/11/2026).
    #
    # Este molde terminava com *"Os nomes estao logo abaixo, com a carga de cada
    # um."* — e a frase e VERDADEIRA na pagina e FALSA no `FAQPage`. Medido no ar
    # as 13h4xZ de 09/11/2026 em `/peso-maximo-patinete-eletrico/`: a resposta da
    # pergunta "Quais modelos voces indicam para o meu peso?" do JSON-LD servia a
    # frase inteira, e **no JSON-LD nao existe "abaixo"** — os tres nomes nunca
    # aparecem naquele bloco. Quem ingere a camada da IA le uma promessa que a
    # camada nao pode cumprir.
    #
    # A CLASSE TEM NOME: *remissao locativa*. "logo abaixo", "na tabela acima",
    # "a seguir" — prosa que aponta para um LUGAR da pagina. Ela e barata e certa
    # no HTML e e sempre falsa no JSON-LD, que nao tem ordem nem vizinho. E a
    # 32.4-c de novo: *"toda regua de TEXTO de uma pagina vale para o HTML
    # SERVIDO"* — e aqui, mais do que a regua, o que precisava mudar era a FRASE.
    #
    # O CONSERTO NAO E CONSERTAR A FRASE DUAS VEZES: e cada camada receber a
    # frase que ela pode cumprir, das MESMAS contagens e da MESMA lista. O corpo
    # e um; a pagina ganha a REMISSAO (o que ela sempre fez), e a camada sem
    # vizinho ganha os NOMES, lidos da lista que a propria pagina serve.
    "vazio_por_falta_de_oferta": (
        "{quantos_servem} dos {quantos} veículos que declaram carga máxima no nosso "
        "banco aguentariam os seus {total} kg com folga — e nenhum deles tem oferta "
        "aberta hoje. Não montamos vitrine com item sem link de loja, porque o botão "
        "que não leva a lugar nenhum é pior que a ausência dele."
    ),
    # SO A PAGINA PODE SERVIR ESTE: ele aponta para um lugar.
    "vazio_remissao_aos_nomes": (
        "Os nomes estão logo abaixo, com a carga de cada um."
    ),
    # E ESTE E O DA CAMADA SEM VIZINHO: ele CARREGA os nomes em vez de apontar.
    # Dois moldes por contagem, porque "Os nomes" com um registro so e o plural
    # que mente — a mesma cicatriz da clubedomosaico de 12/10/2026, e a mesma que
    # a `frase_do_rotulo` pagou no ar em 09/11/2026 de manha.
    "vazio_nomes_autocontidos": (
        "São eles, com a carga que cada um declara: {lista}."
    ),
    "vazio_nome_autocontido_unico": (
        "É ele, com a carga que declara: {lista}."
    ),
    "vazio_sem_nenhum": (
        "Nenhum veículo do nosso banco declara carga máxima hoje, então não há o "
        "que comparar com os seus {total} kg. O campo exige ficha de varejo grande "
        "para entrar aqui, e estimar carga por tamanho de roda ou por potência "
        "seria inventar o número que esta página existe para dar."
    ),
    # O CONVITE PARA A F2, com o peso ja passado na URL (3.4 e 32.2).
    #
    # ELE PROMETIA O QUE A IRMA NAO FAZ, e foi o item 2 do despacho da ronda de
    # 06/11/2026: dizia *"a conta de autonomia aceita o seu peso e devolve a faixa
    # do seu trajeto"*, e a F2 responde a MESMA faixa para 50 kg e para 130 kg —
    # medido no navegador, byte por byte. A constante de consumo por quilo esta
    # `pendente` e pela secao 10 nao entra em formula, entao a unica frase honesta
    # aqui e a que a propria F2 serve na tela dela.
    #
    # O PESO CONTINUA INDO NA URL de proposito: a F2 preenche o campo com ele e
    # responde, com o numero da pessoa na mao, que ele nao entra na conta. Levar o
    # peso para ouvir a recusa nominal e melhor do que nao levar.
    "convite_f2": (
        "A conta de autonomia trabalha com a bateria e com o relevo, e é aberta "
        "sobre o que ela não faz: o peso de quem pilota não entra no cálculo, "
        "porque não existe régua publicada de quanto cada quilo custa em "
        "watt-hora por km."
    ),
    # O PISO DA 25.2 NA TELA DESTA FERRAMENTA (25/11/2026, item 2 do despacho da
    # ronda de hoje).
    #
    # O DEFEITO MEDIDO NO AR: com 100 kg + 8 kg a pagina responde que "3 dos 3
    # veiculos que declaram carga maxima no nosso banco aguentariam os seus 102
    # kg com folga — e nenhum deles tem oferta aberta hoje", nomeia os tres, e
    # serve ZERO link de loja na pagina inteira. A frase satisfaz o "ou" da
    # 25.2-c regra 2 (ela DIZ que esta sem oferta), e por isso o despacho a pos
    # como NORMAL e nao ALTA — mas o piso de `patinete eletrico adulto` esta
    # publicado no banco desde 16/11, e a pagina mandava para lugar nenhum quem
    # acabou de ler que tres aguentam o peso dele.
    #
    # A FRASE NAO PROMETE A CARGA, E ESSA E A LINHA FINA DELA: o que a busca
    # devolve e a prateleira da loja, e carga maxima e justamente o campo que
    # 14 dos 17 registros deste banco NAO declaram. Prometer "os que aguentam
    # voce" dentro de uma busca crua seria vender a conferencia que esta pagina
    # existe para fazer e que a loja nao faz.
    "piso_de_compra": (
        "Esta busca abre os anúncios de {prateleira} na loja onde a gente colhe "
        "os preços. É a lista da loja, e a carga máxima você confere na ficha de "
        "cada anúncio, com o número que a conta acima deu."
    ),
    # A frase do teto de mercado, dita como observacao datada e nunca como limite.
    "teto_de_mercado": (
        "Para calibrar a expectativa: na faixa que vimos no varejo brasileiro em "
        "outubro de 2026, a carga máxima declarada ia de 115 a 140 kg, com {teto} kg "
        "sendo o valor que mais se repetia. É o que observamos numa data, não um "
        "limite do mercado — e por isso a conta acima compara o seu peso com a "
        "ficha de cada veículo, nunca com esse número."
    ),
}


# O PADRAO QUE LE A CARGA NO TITULO DO ANUNCIO (24/12/2026, metade de tela do
# item 2 do despacho da leitura semanal de 23/12).
#
# POR QUE ELE EXIGE A PALAVRA DO EIXO e nao aceita `NNN kg` solto: no banco de
# anuncios desta ilha o quilo aparece tambem como PESO DO VEICULO e como peso de
# bagageiro, e os dois sao `kg` na mesma frase. Medido no banco de hoje: o padrao
# frouxo achou 10 titulos na prateleira e o estrito achou 8 — e os dois que
# sobraram eram `Patinete Infantil ... 100 kg` (recusado pela propria ilha por
# `fora_da_familia`) e um titulo que escreve o quilo sem dizer de que ele e.
#
# E ELE NAO JULGA FAMILIA NEM RELEVANCIA: quem julga isso e o `serve` que
# `coletar-por-consulta.py` ja gravou, que e a regua de relevancia desta ilha
# (secao 26). Reescrever aqui o criterio de familia seria a "segunda declaracao
# do mesmo fato" que a 20.7 proibe nesta ilha.
CARGA_NO_TITULO = re.compile(
    r"(?:at[\u00e9e]\s*"
    r"|suporta(?:\s+at[\u00e9e])?\s*"
    r"|capacidade\s+de\s+carga\s+(?:de\s+)?"
    r"|carga\s+m[\u00e1a]x\w*\s*(?:de\s*)?)"
    r"([0-9]{2,3})\s*kg",
    re.IGNORECASE,
)


def carga_na_palavra_da_loja(consultas):
    """A FAIXA DE CARGA QUE A LOJA DECLARA NOS PROPRIOS TITULOS, contada (24/12/2026).

    ENTRA a lista `consultas` de `dados/anuncios-por-consulta.json`; SAI a faixa
    declarada na prateleira desta ferramenta, SEMPRE como dicionario, com `tem` e
    a causa escrita quando falso — mesmo desenho de `piso_da_busca()` acima.

    POR QUE ELA EXISTE, e a causa e de tela e nao de banco. Ate hoje esta pagina
    abria a prestacao de contas dizendo que 3 dos 17 registros declaram carga e
    que os tres dizem 120 kg, e parava ai. A leitura semanal de 23/12 mediu, na
    SERP, a Visao Geral de IA respondendo a mesma pergunta com `150 kg` — numero
    que o nosso banco de FICHAS nao tem e que o nosso banco de ANUNCIOS tem desde
    sempre, colhido toda semana e nunca publicado.

    O QUE ELA NAO E, e isto decide onde a frase pode aparecer: isto e NIVEL 6 da
    escada de fontes — palavra do vendedor, no titulo do anuncio. Nao vira
    `carga_max_kg` de registro nenhum, nao entra na conta dos grupos, nao entra na
    tabela pre-renderizada e nao multiplica nada. Vai a tela com o leitor dito
    ("a loja escreve"), porque numero de nivel 6 na tela sem dizer de quem e
    promessa da ilha.
    """
    c = None
    for linha in (consultas or []):
        if str(linha.get("slug") or "") == PRATELEIRA:
            c = linha
            break

    if c is None:
        return {"tem": False, "por_que_nao":
                "a consulta %r nao existe no banco de ofertas" % PRATELEIRA,
                "prateleira": None, "colhido_em": None, "de_quantos": 0,
                "quantos": 0, "minimo_kg": None, "maximo_kg": None,
                "valores_kg": [], "itens": []}

    # SO O ANUNCIO QUE A PROPRIA ILHA ACEITOU. `serve` e o veredito da regua de
    # relevancia; anuncio recusado nao fala pelo mercado desta prateleira.
    servem = [a for a in (c.get("anuncios") or []) if a.get("serve")]

    itens = []
    for a in servem:
        m = CARGA_NO_TITULO.search(str(a.get("titulo") or ""))
        if not m:
            continue
        itens.append({
            "item_id": a.get("item_id"),
            "carga_kg": int(m.group(1)),
            # O TRECHO QUE SUSTENTA O NUMERO, para a conferencia nao precisar
            # reabrir a loja: e a cadeia IDENTICA do titulo colhido.
            "declarado_como": m.group(0).strip(),
        })

    valores = sorted({x["carga_kg"] for x in itens})
    colhido_em = str(c.get("colhido_em") or "") or None

    if not valores:
        return {"tem": False, "por_que_nao":
                "nenhum dos %d anuncios que servem na prateleira %r escreve a carga "
                "no titulo" % (len(servem), PRATELEIRA),
                "prateleira": str(c.get("consulta") or "") or None,
                "colhido_em": colhido_em, "de_quantos": len(servem),
                "quantos": 0, "minimo_kg": None, "maximo_kg": None,
                "valores_kg": [], "itens": []}

    return {
        "tem": True,
        "por_que_nao": None,
        "prateleira": str(c.get("consulta") or "") or None,
        "consulta_slug": PRATELEIRA,
        "colhido_em": colhido_em,
        "de_quantos": len(servem),
        "quantos": len(itens),
        "minimo_kg": valores[0],
        "maximo_kg": valores[-1],
        "valores_kg": valores,
        "nivel_da_fonte": 6,
        "quem_declara": "pelo vendedor",
        "itens": sorted(itens, key=lambda x: (x["carga_kg"], str(x["item_id"]))),
    }


def piso_da_busca(consultas):
    """O PISO DA 25.2 DESTA FERRAMENTA, juntado do banco de ofertas (25/11/2026).

    ENTRA a lista `consultas` de `dados/anuncios-por-consulta.json`; SAI o piso
    da prateleira desta ferramenta, SEMPRE como dicionario, com `tem_piso` e a
    causa escrita quando falso. A irma desta funcao e `piso_por_categoria()` em
    regras/f1.py, e as duas tem o mesmo desenho de proposito: a decisao de qual
    prateleira responde pela ferramenta mora na referencia, que e o lugar que o
    portao consegue refabricar.

    Piso sem `url_busca` nao e piso, e piso sem o nome visivel da prateleira
    tambem nao: sem ele a frase sairia com um buraco onde devia estar o nome.
    """
    c = None
    for linha in (consultas or []):
        if str(linha.get("slug") or "") == PRATELEIRA:
            c = linha
            break

    piso = (c or {}).get("piso_da_busca") or {}
    # O LINK DESTA FERRAMENTA, E NAO O LINK BASE (18/12/2026, secao 7).
    meu = _link_da_minha_superficie(piso)
    url = str(meu.get("url_busca") or "").strip()
    prateleira = str((c or {}).get("consulta") or "").strip()

    if c is None:
        causa = "a consulta %r nao existe no banco de ofertas" % PRATELEIRA
    elif not str(piso.get("url_busca") or "").strip():
        causa = "a consulta %r esta no banco e nao tem `piso_da_busca.url_busca`" % PRATELEIRA
    elif not url:
        causa = ("a consulta %r tem piso e nao tem o link da F3: %s"
                 % (PRATELEIRA, meu["por_que_nao"]))
    elif not prateleira:
        causa = "a consulta %r nao declara o nome visivel em `consulta`" % PRATELEIRA
    else:
        causa = ""

    return {
        "tem_piso": "" == causa,
        "prateleira": prateleira,
        "consulta_slug": PRATELEIRA,
        "chave": str(piso.get("chave") or "") or None,
        "url_busca": url or None,
        "url_busca_produto": str(piso.get("url_busca_produto") or "") or None,
        "sub_id_1": str(piso.get("sub_id_1") or "") or None,
        # A SUPERFICIE DO LINK QUE ESTA TELA SERVE, ao lado do link.
        "sub_id_2": str(meu.get("sub_id_2") or "") or None,
        "superficie": SUPERFICIE,
        "medido_em": str(piso.get("medido_em") or "") or None,
        "encurtamento_tentado_em": str(piso.get("encurtamento_tentado_em") or "") or None,
        "por_que_nao": causa or None,
    }


def carregar_constantes(caminho=None):
    """Le dados/constantes.json e devolve {id: registro}."""
    caminho = caminho or os.path.join(ILHA, "dados", "constantes.json")
    with open(caminho, encoding="utf-8") as f:
        bruto = json.load(f)
    return {c["id"]: c for c in bruto["constantes"]}


def constante_publicavel(constantes, cid):
    """Devolve o valor SO se a constante estiver publicavel; senao None.

    O status e LIDO do arquivo. Nenhuma lista de pendencias e escrita dentro
    deste codigo, porque lista escrita a mao envelhece calada no dia em que a
    constante destrava — foi exatamente assim que a F1 destravou em 06/11/2026,
    editando um objeto JSON e sem uma linha de logica mudar.
    """
    c = constantes.get(cid)
    if not c or c.get("status") != "publicavel":
        return None
    return c.get("valor")


def margem(constantes):
    """A folga, em FRACAO (0,10 e nao 10). Devolve (fracao, pct_inteiro) ou (None, None).

    A constante guarda o numero em POR CENTO (`valor: 10`, `unidade: "por cento
    acima do peso total"`), e e por isso que esta funcao converte num lugar so:
    dividir por cem espalhado pelo codigo e a familia da conversao de milimetro
    para centimetro que a F1 errou nos tres lugares que convertiam, em 06/11.
    """
    pct = constante_publicavel(constantes, CONSTANTE_DA_MARGEM)
    if pct is None:
        return None, None
    fr = Fraction(str(pct)) / 100
    return fr, pct


# --------------------------------------------------------------------------
# A CONTA. Duas funcoes puras, e as duas sao fabricaveis sem tocar no banco.
# --------------------------------------------------------------------------

def peso_total(peso_piloto_kg, carga_kg=0):
    """Soma, em Fraction, para a bancada poder discordar sem erro de float."""
    p = Fraction(str(peso_piloto_kg))
    c = Fraction(str(carga_kg or 0))
    if p <= 0:
        raise ValueError("peso_piloto_kg tem de ser positivo")
    if c < 0:
        raise ValueError("carga_kg nao pode ser negativa")
    return p + c


def carga_minima_com_folga(total, margem_fr):
    """A RESPOSTA PRINCIPAL DA F3, e ela nao toca o banco.

    `total x (1 + margem)`. Quem arredonda e a tela, uma vez, no fim — e o
    arredondamento da tela e para CIMA, por `_teto()`, porque arredondar para
    baixo uma carga minima recomendada devolve um numero MENOR do que a regra
    pede, e o erro caro desta ferramenta e o permissivo.
    """
    if margem_fr is None:
        raise ValueError("a margem nao esta publicavel; a conta nao sai")
    return Fraction(str(total)) * (1 + margem_fr)


def grupo_do_veiculo(carga_max_kg, total, margem_fr):
    """A DECISAO, em funcao pura. Devolve um dos tres nomes de GRUPOS_EM_ORDEM.

    A 3.2 da especificacao, literal:
      folga       -> carga_max >= total x (1 + margem)
      no_limite   -> total <= carga_max, e abaixo da margem
      nao_aguenta -> total > carga_max

    O veiculo EXATAMENTE na margem entra em `folga` (o `>=` e da propria
    especificacao) e o EXATAMENTE no teto entra em `no_limite` (o `<=` tambem).
    As duas fronteiras tem mundo proprio na bancada, porque e nelas que a
    mutacao de `<` para `<=` muda o veredito — e a cicatriz da F1 em 06/11 foi
    uma grade de teste cujos valores nao caiam em limiar nenhum, o que deixava a
    mutacao de fronteira passar sem morder.
    """
    if carga_max_kg is None:
        raise ValueError("grupo_do_veiculo nao decide sobre veiculo sem carga declarada: "
                         "esse caso tem grupo PROPRIO, pela 3.5")
    cm = Fraction(str(carga_max_kg))
    t = Fraction(str(total))
    if cm >= carga_minima_com_folga(t, margem_fr):
        return "folga"
    if t <= cm:
        return "no_limite"
    return "nao_aguenta"


# --------------------------------------------------------------------------
# A PRESTACAO DE CONTAS DA SECAO 7, EM FUNCAO PURA SOBRE O BANCO JA LIDO.
# --------------------------------------------------------------------------

def _valor(campo):
    """Campo do banco: ou {'valor': x, ...} ou o valor cru."""
    if isinstance(campo, dict):
        return campo.get("valor")
    return campo


def _tem_saida_de_compra(r):
    af = r.get("afiliado") or {}
    return bool(af.get("url_busca") or af.get("url_produto"))


def grupos_de_carga(registros, total, margem_fr):
    """Agrupa TODO registro por CAUSA, cada um em EXATAMENTE um grupo.

    Os grupos, e a ordem das perguntas e regra:
      fora_do_banco       -> `excluido_do_banco`, antes de tudo
      nao_declaram_carga  -> sem `carga_max_kg`. VEM ANTES de "sem oferta",
                             porque o registro pode ter link e continuar sem
                             declarar a carga, e a causa que importa para ESTA
                             ferramenta e a da carga. (Na F2 a ordem e a mesma
                             pelo mesmo motivo, com V e Ah no lugar.)
      folga/no_limite/nao_aguenta -> declaram a carga E tem oferta aberta
      sem_saida_de_compra -> declaram a carga e NAO tem oferta aberta. Nao e
                             defeito nem acidente: pela 25.2 nenhum item e
                             publicavel sem piso de compra, entao estes nao
                             entram na vitrine — e a pagina os NOMEIA em vez de
                             os sumir, que e a secao 7.

    A soma dos grupos fecha o total recebido, e isso e AFIRMADO aqui dentro:
    numero de tela nasce contado, nunca digitado.
    """
    g = {
        "folga": [],
        "no_limite": [],
        "nao_aguenta": [],
        "nao_declaram_carga": [],
        "sem_saida_de_compra": [],
        "fora_do_banco": [],
    }
    for r in registros:
        if r.get("status") == "excluido_do_banco":
            g["fora_do_banco"].append(r)
            continue
        carga = _valor(r.get("carga_max_kg"))
        if carga is None:
            g["nao_declaram_carga"].append(r)
            continue
        if not _tem_saida_de_compra(r):
            g["sem_saida_de_compra"].append(r)
            continue
        g[grupo_do_veiculo(carga, total, margem_fr)].append(r)

    soma = sum(len(v) for v in g.values())
    assert soma == len(registros), (
        "prestacao de contas furada: %d agrupados de %d recebidos" % (soma, len(registros)))
    return g


def quantos_serviriam_sem_a_oferta(registros, total, margem_fr):
    """Quantos registros com carga declarada CABERIAM no grupo de folga se a
    oferta aberta nao fosse exigida — e o que a vitrine perde por falta de link.

    Esta funcao existe porque a frase de lista vazia precisa saber QUAL dos dois
    eixos esvaziou a vitrine: a CARGA (ninguem aguenta o peso) ou a COMPRA
    (aguentam e nao ha link). Sem ela, um molde unico afirmava o primeiro em
    todo mundo que o segundo produzia — e isso foi medido como falso no banco
    de 06/11/2026, onde os tres registros com carga declarada declaram 120 kg e
    cobrem com folga o caso do `VOZ.md` (108 kg, que pede 119).

    Devolve (quantos_serviriam, lista_de_nomes). A lista sai em ordem de carga
    declarada, da maior para a menor, porque e assim que a pagina os serve.
    """
    servem = []
    for r in registros:
        if r.get("status") == "excluido_do_banco":
            continue
        carga = _valor(r.get("carga_max_kg"))
        if carga is None:
            continue
        if grupo_do_veiculo(carga, total, margem_fr) == "folga":
            servem.append((Fraction(str(carga)), nome_do_registro(r), r.get("id")))
    servem.sort(key=lambda x: (-x[0], x[1]))
    return len(servem), [{"id": i, "nome": n, "carga_max_kg": float(c)}
                         for c, n, i in servem]


def frase_dos_nomes_que_serviriam(serviriam):
    """Os nomes que a pagina serve LOGO ABAIXO, carregados dentro da frase.

    Existe por um defeito medido no ar as 13h4xZ de 09/11/2026 em
    `/peso-maximo-patinete-eletrico/`: a resposta do `FAQPage` terminava com
    *"Os nomes estao logo abaixo, com a carga de cada um"* — e no JSON-LD nao
    existe "abaixo". A camada que a visao geral de IA ingere lia uma promessa
    que ela nao podia cumprir, enquanto a camada visivel a cumpria duas telas
    depois. E a 32.4-c: as duas camadas nao podem divergir, e a que nao tem
    vizinho recebe o CONTEUDO em vez da seta.

    A lista sai NA ORDEM EM QUE A PAGINA A SERVE (`quantos_serviriam_sem_a_oferta`
    ja ordena por carga declarada), e o molde muda com a contagem: com um
    registro so, "Sao eles" e o plural que mente — a cicatriz da clubedomosaico
    de 12/10/2026, e a mesma que a `frase_do_rotulo` pagou NO AR na manha de
    09/11/2026. Lista vazia devolve string vazia: quem chama fica sem a frase,
    nunca com a frase pela metade.
    """
    if not serviriam:
        return ""
    partes = ["%s (%s kg)" % (r["nome"],
                              _n(Fraction(str(r["carga_max_kg"]))))
              for r in serviriam]
    if len(partes) == 1:
        lista = partes[0]
    else:
        lista = ", ".join(partes[:-1]) + " e " + partes[-1]
    chave = ("vazio_nome_autocontido_unico" if len(partes) == 1
             else "vazio_nomes_autocontidos")
    return MOLDES[chave].format(lista=lista)


def maior_teto_do_banco(registros):
    """O maior `carga_max_kg` declarado no banco, e QUANTOS o declaram.

    Devolve (teto, quantos) com teto None quando ninguem declara. Este numero e
    o que a frase de lista vazia da 3.5 publica, e ele e CONTADO daqui — nunca
    lido da constante `teto-de-carga-do-mercado-brasileiro`, que fala do
    MERCADO e diz de si mesma que nao entra em formula. Sao dois fatos
    diferentes, e confundi-los publicaria o numero do mercado com a cara de
    numero do banco.
    """
    valores = []
    for r in registros:
        if r.get("status") == "excluido_do_banco":
            continue
        v = _valor(r.get("carga_max_kg"))
        if v is not None:
            valores.append(Fraction(str(v)))
    if not valores:
        return None, 0
    return max(valores), len(valores)


def _n(fr, casas=0):
    """Numero em portugues: milhar com ponto, decimal com virgula."""
    if casas == 0:
        inteiro = int(fr + Fraction(1, 2)) if fr >= 0 else -int(-fr + Fraction(1, 2))
        return "{:,}".format(inteiro).replace(",", ".")
    q = Fraction(10) ** casas
    arred = int(fr * q + Fraction(1, 2)) / float(q)
    s = ("{:,.%df}" % casas).format(arred)
    return s.replace(",", "\x00").replace(".", ",").replace("\x00", ".")


def _n_exato(fr):
    """O valor EXATO da conta, para a frase do minimo (28/12/2026).

    Nem `_n(fr)` nem `_n(fr, 2)` servem aqui, e a razao e a propria tese do
    conserto: `_n(fr)` ARREDONDA (255,2 viraria 255, que e justamente o numero
    errado que o leitor obtinha) e `_n(fr, 2)` imprime zero a direita (255,20),
    que faz uma conta de quilo parecer conta de centavo. Esta funcao corta o
    zero da direita e NUNCA arredonda para menos casas do que o valor tem, ate
    duas — com `step="1"` nos dois campos o total e inteiro e a fracao e de uma
    casa so, mas a funcao nao depende disso para dizer a verdade.
    """
    s = _n(fr, 2)
    if "," in s:
        s = s.rstrip("0").rstrip(",")
    return s


def _teto(fr):
    """Arredonda para CIMA, em inteiro. A direcao e regra, nao estilo.

    A carga minima recomendada arredondada para BAIXO devolve um numero menor
    do que a margem pede, e com 108 kg e 10% isso seria publicar 118 onde a
    regra diz 118,8 — ou seja, aprovar um veiculo de 118 kg que a propria regra
    recusa. O erro caro desta ferramenta e o permissivo (3.3), entao o
    arredondamento anda para o lado seguro.
    """
    inteiro = int(fr)
    return inteiro if Fraction(inteiro) == fr else inteiro + 1


# O NOME EXIBIDO SAIU DAQUI E PASSOU A MORAR EM `regras/nomes.py` (09/11/2026,
# item 1 do despacho). Esta era a UNICA das cinco decisoes de nome desta ilha que
# estava certa — e justamente por isso ela nao podia continuar sendo a quinta
# copia: enquanto a regra morasse dentro da F3, cada gerador novo ia escrever a
# sua, como escreveram. O reexporte abaixo mantem `f3ref.nome_do_registro` vivo
# para quem ja o chama, sem criar uma segunda declaracao do mesmo fato (20.7).
_spec_nomes = importlib.util.spec_from_file_location(
    "nomes", os.path.join(os.path.dirname(os.path.abspath(__file__)), "nomes.py"))
_nomes = importlib.util.module_from_spec(_spec_nomes)
_spec_nomes.loader.exec_module(_nomes)

nome_do_registro = _nomes.nome_do_registro
nome_e_fonte = _nomes.nome_e_fonte


def responder(peso_piloto_kg, carga_kg=0, constantes=None, registros=None):
    """A resposta inteira da F3, ja em frases acentuadas.

    `registros` e OPCIONAL de proposito: a resposta principal — de quanta carga
    maxima a pessoa precisa — nao depende do banco, e passar None devolve a
    resposta sem a camada de vitrine. E o que torna esta ferramenta publicavel
    com o banco de hoje, e e o mundo que a bancada fabrica primeiro.
    """
    constantes = constantes if constantes is not None else carregar_constantes()

    total = peso_total(peso_piloto_kg, carga_kg)
    margem_fr, margem_pct = margem(constantes)
    if margem_fr is None:
        raise ValueError(
            "a constante %s nao esta publicavel: a F3 nao tem resposta a dar, e a "
            "pagina deve dizer isso em vez de escolher um numero" % CONSTANTE_DA_MARGEM)

    minimo = carga_minima_com_folga(total, margem_fr)
    minimo_tela = _n(Fraction(_teto(minimo)))

    tem_carga_informada = Fraction(str(carga_kg or 0)) > 0
    if tem_carga_informada:
        frase_precisa = MOLDES["precisa"].format(total=_n(total), minimo=minimo_tela)
    else:
        frase_precisa = MOLDES["precisa_sem_carga"].format(
            piloto=_n(Fraction(str(peso_piloto_kg))), minimo=minimo_tela)

    # QUAL DOS DOIS MOLDES, e a pergunta e feita AO NUMERO e nunca a uma lista:
    # houve arredondamento se, e so se, o teto difere do valor exato.
    houve_arredondamento = Fraction(_teto(minimo)) != minimo
    chave_do_minimo = ("minimo_explicado" if houve_arredondamento
                       else "minimo_explicado_exato")
    frase_minimo_explicado = MOLDES[chave_do_minimo].format(
        minimo=minimo_tela, total=_n(total), exato=_n_exato(minimo),
        pct=_n(Fraction(str(margem_pct))))

    # ---- a camada do banco. Opcional, e a pagina diz quando ela esta vazia. ----
    grupos = None
    linhas = {}
    contagem = {}
    frases_vazio = []
    # A MESMA CAUSA, NA FRASE QUE UMA CAMADA SEM VIZINHO PODE CUMPRIR (09/11/2026).
    # Mesmo tamanho e mesma ordem de `frases_vazio`, item por item: onde a frase
    # da pagina aponta para um LUGAR, esta CARREGA o conteudo apontado; onde nao
    # aponta, as duas sao a MESMA string. Quem serve JSON-LD le esta; quem serve
    # HTML le a de cima. Ver o comentario dos tres moldes de `vazio_*`.
    frases_vazio_autocontidas = []
    teto_do_banco = None
    quantos_declaram = 0
    quantos_serviriam = 0
    serviriam = []

    if registros is not None:
        grupos = grupos_de_carga(registros, total, margem_fr)
        contagem = {k: len(v) for k, v in grupos.items()}
        teto_do_banco, quantos_declaram = maior_teto_do_banco(registros)

        for nome_grupo in GRUPOS_EM_ORDEM:
            linhas[nome_grupo] = []
            for r in grupos[nome_grupo]:
                carga = Fraction(str(_valor(r.get("carga_max_kg"))))
                if nome_grupo == "folga":
                    texto = MOLDES["linha_folga"].format(
                        nome=nome_do_registro(r), carga=_n(carga),
                        sobra=_n(carga - Fraction(_teto(minimo))))
                elif nome_grupo == "no_limite":
                    texto = MOLDES["linha_no_limite"].format(
                        nome=nome_do_registro(r), carga=_n(carga), total=_n(total),
                        pct=_n(Fraction(str(margem_pct))))
                else:
                    texto = MOLDES["linha_nao_aguenta"].format(
                        nome=nome_do_registro(r), carga=_n(carga),
                        faltam=_n(total - carga))
                linhas[nome_grupo].append({"id": r.get("id"),
                                           "nome": nome_do_registro(r),
                                           "carga_max_kg": float(carga),
                                           "frase": texto})

        # A LISTA VAZIA NOMEIA A CAUSA QUE A PAGINA MEDIU, e sao TRES causas com
        # consertos diferentes (3.5). A ordem das perguntas e a da causa mais
        # funda para a mais rasa: sem banco, sem link, sem carga que sirva.
        quantos_serviriam, serviriam = quantos_serviriam_sem_a_oferta(
            registros, total, margem_fr)
        if not linhas["folga"]:
            if teto_do_banco is None:
                _f = MOLDES["vazio_sem_nenhum"].format(total=_n(total))
                frases_vazio.append(_f)
                # Nao aponta para lugar nenhum: a mesma string nas duas camadas.
                frases_vazio_autocontidas.append(_f)
            elif quantos_serviriam > 0:
                # Aguentam e nao ha link: o eixo que esvaziou e o da COMPRA.
                _corpo = MOLDES["vazio_por_falta_de_oferta"].format(
                    quantos_servem=_n(Fraction(quantos_serviriam)),
                    quantos=_n(Fraction(quantos_declaram)), total=_n(total))
                frases_vazio.append(
                    _corpo + " " + MOLDES["vazio_remissao_aos_nomes"])
                frases_vazio_autocontidas.append(
                    _corpo + " " + frase_dos_nomes_que_serviriam(serviriam))
            else:
                # Ninguem aguenta: o eixo que esvaziou e o da CARGA.
                _f = MOLDES["vazio_por_carga"].format(
                    quantos=_n(Fraction(quantos_declaram)), total=_n(total),
                    teto=_n(teto_do_banco))
                frases_vazio.append(_f)
                frases_vazio_autocontidas.append(_f)

    # ---- a ressalva SOURCED do grupo do meio, e ela so nasce onde ha grupo ----
    frases_ressalva = []
    if constante_publicavel(constantes, CONSTANTE_DA_RESSALVA) is not None:
        if grupos is None or linhas.get("no_limite"):
            frases_ressalva.append(MOLDES["ressalva_no_limite"])

    # ---- a observacao de mercado, datada, e NUNCA limite ----
    frases_mercado = []
    teto_mercado = constante_publicavel(constantes, CONSTANTE_DO_TETO_DE_MERCADO)
    if teto_mercado is not None:
        frases_mercado.append(MOLDES["teto_de_mercado"].format(
            teto=_n(Fraction(str(teto_mercado)))))

    return {
        "entrada": {
            "peso_piloto_kg": float(peso_piloto_kg),
            "carga_kg": float(carga_kg or 0),
        },
        "peso_total": total,
        "peso_total_tela": _n(total),
        "carga_minima_kg": minimo,
        "carga_minima_tela": minimo_tela,
        "margem_pct": margem_pct,
        "frase_precisa": frase_precisa,
        # O NOME MUDOU COM O CONTEUDO (28/12/2026): era `frase_margem`, e a
        # frase deixou de ser so sobre a margem — ela agora explica o minimo
        # inteiro, com o valor exato e a direcao do arredondamento. Dois nomes
        # para o mesmo fato e o que a 20.7 proibe, entao o campo foi renomeado
        # junto com o molde em vez de ganhar um irmao.
        "frase_minimo_explicado": frase_minimo_explicado,
        "minimo_houve_arredondamento": houve_arredondamento,
        "minimo_exato_tela": _n_exato(minimo),
        "frase_convite_f2": MOLDES["convite_f2"],
        "grupos": grupos,
        "contagem": contagem,
        "linhas": linhas,
        "frases_vazio": frases_vazio,
        "frases_vazio_autocontidas": frases_vazio_autocontidas,
        "frases_ressalva": frases_ressalva,
        "frases_mercado": frases_mercado,
        "teto_do_banco_kg": (None if teto_do_banco is None else float(teto_do_banco)),
        "quantos_declaram_carga": quantos_declaram,
        # OS NOMES DE QUEM SERVIRIA E NAO TEM LINK. A pagina os NOMEIA em vez
        # de os sumir (secao 7), e a frase de lista vazia acima aponta para
        # eles: "os nomes estao logo abaixo, com a carga de cada um".
        "quantos_serviriam_sem_oferta": quantos_serviriam,
        "serviriam_sem_oferta": serviriam,
    }


if __name__ == "__main__":
    import sys
    cs = carregar_constantes()
    with open(os.path.join(ILHA, "dados", "veiculos.json"), encoding="utf-8") as f:
        regs = json.load(f)["registros"]
    for caso in ((100, 8), (110, 0), (70, 5), (130, 10)):
        r = responder(caso[0], caso[1], constantes=cs, registros=regs)
        print("--", caso)
        print("  ", r["frase_precisa"])
        for f_ in r["frases_vazio"]:
            print("  ", f_)
    sys.exit(0)
