#!/usr/bin/env python3
"""
GERA dados/f1-respostas.json — tudo o que a F1 serve na tela.

NENHUM numero e NENHUMA frase de resposta da F1 e digitado dentro do snippet
PHP: tudo sai deste arquivo, que sai de regras/f1.py e de dados/constantes.json.
E o mesmo desenho da F2 desta ilha, pelo mesmo motivo da secao 8 do
ARQUIPELAGO.md.

AS DUAS GUARDAS DE TEXTO DE TELA SAO IMPORTADAS DA IRMA, nao reescritas.
`ferramentas/gerar-f2.py` tem `conferir_acento_na_tela()` e as duas listas
(PALAVRAS_DE_BASTIDOR e SEM_ACENTO_NA_TELA), e as duas cicatrizes que as
produziram sao de ARQUIVO indo para a TELA — exatamente o canal desta
ferramenta. Copia-las seria a 32.5-c acontecendo de novo: *"a regra deixou de
morar em dois lugares onde podia divergir"*. Importar da irma tem o custo de
acoplar dois geradores; duplicar tem o custo de uma delas envelhecer sozinha, e
esse e o custo que esta ilha ja pagou tres vezes.

E A GUARDA PEGOU ALGO NO DIA EM QUE ESTE ARQUIVO NASCEU: o campo `artigo` da
constante `consequencias-por-categoria-contran-996-2023` e TEXTO DE TELA, e a
primeira versao dele trazia a prosa inteira do registro — sem acento, porque os
arquivos de dado desta ilha sao ASCII de proposito. O smoke test de regras/f1.py
servia "a resolucao NAO diz qual" dentro de uma frase acentuada. O conserto foi
no DADO (o `artigo` ficou curto e acentuado, e o longo virou `artigo_detalhe`,
que nunca vai a tela), e esta guarda agora cobra isso em toda passada.

DOIS NUMEROS QUE ESTE GERADOR MEDE E QUE SAO A TESE DA ILHA:
  - `vitrine` nasce com ZERO cartoes, e a causa esta contada: NENHUM dos 17
    registros do banco declara `potencia_nominal_w`. A F1 nao tem o que vender
    porque o varejo nao declara o watt que a regra le — e a pagina diz isso com
    os nomes contados, em vez de nao ter bloco de compra e nao explicar.
  - a tabela de veiculos colhidos nasce com a coluna `categoria` cheia de
    recusa, e isso NAO e a tabela falhando: e a tabela sendo a prova da tese.
"""

import importlib.util
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
ILHA = os.path.dirname(AQUI)
sys.path.insert(0, os.path.join(ILHA, "regras"))

# O SELO `gerado_em` SO ANDA QUANDO O CONTEUDO ANDA, e a regra mora em
# `regras/selo_de_geracao.py` — medida no ar em 17/12/2026, quando este
# gerador reescreveu o selo sem mudar um byte de resposta e `/para-lojas/`
# foi ao ar com `dateModified` de hoje sobre o corpo de 08/12 (20.7: a
# pergunta "este arquivo mudou?" tem uma resposta so).
import selo_de_geracao  # noqa: E402

import f1 as f1ref  # noqa: E402
import nomes  # noqa: E402  (o nome exibido de um registro mora num lugar so)

SAIDA = os.path.join(ILHA, "dados", "f1-respostas.json")

# AS FATIAS DESTE BANCO QUE UMA OUTRA PAGINA SERVE, e por que elas sao declaradas
# AQUI (17/12/2026, 16h3xZ, fechando o despacho NORMAL das 14h0xZ).
#
# `/para-lojas/` nao e feita da F1: ela e feita de `widget.json` e de DUAS fatias
# deste banco — a tabela da Resolucao Contran 996/2023 (`tabela_regra`, que o
# selo entrega linha por linha) e as constantes que a datam
# (`constantes_usadas`, de onde sai a data da leitura na fonte). Das 144
# respostas da F1, das frases, dos limiares de tela e do bloco de compra ela nao
# serve um byte.
#
# PENDURAR O `gerado_em` DO BANCO INTEIRO NO `dateModified` DAQUELA PAGINA E
# DIZER QUE ELA MUDOU NO DIA EM QUE UMA RESPOSTA DA F1 MUDOU. A trava de hoje
# impede o caso em que NADA muda; este campo impede o caso em que muda a parte
# que aquela pagina nao serve. Sao dois defeitos distintos, e so o primeiro
# estava fechado as 14h0xZ.
#
# A DECLARACAO MORA JUNTO DE QUEM GRAVA O BANCO porque e aqui que se sabe o que
# cada chave e; o snippet LE a data pronta e nunca recorta o banco de novo (20.7).
# O nome da fatia e a unica coisa que viaja para o PHP, e o
# `teste-selo-de-geracao.py` confere que as duas pontas dizem a MESMA palavra.
FATIAS = {
    "tabela_e_constantes_da_regra": ("tabela_regra", "constantes_usadas"),
}


def _irma():
    """Importa gerar-f2.py pelo caminho (o nome tem hifen e nao e identificador).

    So as guardas de texto de tela sao usadas daqui. O modulo nao executa nada
    ao ser importado: o `main()` dele esta sob `if __name__ == "__main__"`.
    """
    caminho = os.path.join(AQUI, "gerar-f2.py")
    spec = importlib.util.spec_from_file_location("gerar_f2", caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


IRMA = _irma()
conferir_acento_na_tela = IRMA.conferir_acento_na_tela
conferir_vocabulario_de_maquina = IRMA.conferir_vocabulario_de_maquina
PALAVRAS_DE_BASTIDOR = IRMA.PALAVRAS_DE_BASTIDOR
# A FRASE DE PROCEDENCIA VEM DA IRMA DESDE 10/11/2026, E ANTES DISSO ESTA
# FERRAMENTA TINHA A PROPRIA. Ver `fonte_na_tela` em `gerar-f2.py`: a copia que
# morava aqui (`fonte_na_tela_legal`) nao tinha a guarda do nome do dono nem a
# regua de acento, e a home foi ao ar servindo "no Chrome do Raphael" com quatro
# palavras sem acento, duas datas em AAAA-MM-DD e hora Zulu.
fonte_na_tela = IRMA.fonte_na_tela
# E A FRASE DO TIPO, PELO MESMO MOTIVO E NO MESMO DIA SEGUINTE (10/11/2026): o
# mapa de tipo->frase vivia dentro do PHP da F2 com quatro das nove entradas, e
# a F2 serviu a chave `observacao_de_mercado` na tela. A F1 usa SETE constantes e
# os tipos delas incluem `oficial` e `afirmacao_de_terceiro`, dois dos cinco que
# o mapa nao tinha. Uma funcao, tres geradores — como a 20.7 manda.
tipo_na_tela = IRMA.tipo_na_tela


# O caso que a casca ja deixa preenchido no formulario (1.1 da especificacao).
# Os valores sao os do exemplo da propria especificacao, e o municipio nasce
# vazio de proposito: o terceiro estado da camada 2 (municipio conhecido com ato
# LIDO) nao existe no banco de hoje, e pre-preencher uma cidade faria a resposta
# de exemplo prometer um numero municipal que a ilha nao tem.
EXEMPLO = {
    "potencia_nominal_w": 500,
    "velocidade_max_kmh": 32,
    "acelerador": "manual",
    "municipio": "",
}

# A FAIXA DOS CAMPOS, para o formulario e para a bancada. Nao e grade sintetica
# de resposta (a 1.6 proibe): e o limite do que o campo aceita.
POTENCIAS_W = [250, 350, 500, 750, 1000, 1500, 2000, 3000, 4000, 5000]
VELOCIDADES_KMH = [6, 20, 25, 32, 40, 45, 50, 60, 80]

ROTULOS = {
    "potencia_nominal_w": "Potência nominal (W)",
    "velocidade_max_kmh": "Velocidade máxima de fábrica (km/h)",
    "acelerador": "Tem acelerador?",
    "municipio": "Sua cidade (opcional)",
    "acelerador_manual": "Tem acelerador",
    "acelerador_so_pedal_assistido": "Só funciona pedalando",
    "titulo_categoria": "O que a resolução diz",
    "titulo_municipal": "E a rua, que é municipal",
    "titulo_ressalva": "Antes de usar esta resposta",
    "titulo_tabela_regra": "Os limites da resolução, do jeito que ela escreve",
    "titulo_tabela_banco": "O que os anúncios que a gente colheu declaram",
}


def _valor(campo):
    if isinstance(campo, dict):
        return campo.get("valor")
    return campo


def tabela_da_regra(constantes):
    """A tabela PRE-RENDERIZADA da regra: o que a resolucao poe em cada categoria.

    POR QUE ESTA TABELA EXISTE E A 1.6 NAO A PREVIA. A 1.6 pede uma tabela de
    "combinacoes reais colhidas no bloco 1" e proibe grade sintetica — e esta
    nao e nem uma nem outra: ela e a FONTE pre-renderizada, linha por categoria,
    com o artigo ao lado. E a metade que a visao geral de IA le sem preencher
    formulario, e e a unica coisa desta pagina que nao depende de o visitante
    saber os numeros do proprio veiculo. Nenhum numero aqui e digitado: todos
    saem da constante.
    """
    lim = f1ref.limiares_publicaveis(constantes)
    if lim is None:
        return None
    cons = f1ref.consequencias_publicaveis(constantes)

    # A CONVERSAO E A DA REFERENCIA, nao uma copia. A copia existiu por meia
    # hora em 06/11/2026 e dividia por CEM nos DOIS lugares — a pagina foi ao ar
    # dizendo "7 cm de largura" onde a resolucao diz 70. Duas conversoes do mesmo
    # fato comecam iguais e so uma e consertada.
    cm = f1ref._mm_para_cm

    linhas = [
        {
            "categoria": "bicicleta_eletrica",
            # O ARTIGO VEM DA REFERENCIA, nunca digitado: e ele que deixa a
            # resposta nomear a categoria com que a celula `placa` concorda.
            "artigo_definido": f1ref.ARTIGO_DA_CATEGORIA["bicicleta_eletrica"],
            "nome": f1ref.NOME_DA_CATEGORIA["bicicleta_eletrica"],
            "potencia_w": f1ref._n(lim["LIMIAR_BIKE_W"]),
            "velocidade_kmh": f1ref._n(lim["LIMIAR_BIKE_KMH"]),
            "acelerador": "não pode ter",
            "dimensao": "a resolução não limita",
            "placa": "não é sujeita a registro, licenciamento nem placa",
            "artigo": cons["bicicleta_eletrica"]["artigo"],
        },
        {
            "categoria": "autopropelido",
            # O ARTIGO VEM DA REFERENCIA, nunca digitado: e ele que deixa a
            # resposta nomear a categoria com que a celula `placa` concorda.
            "artigo_definido": f1ref.ARTIGO_DA_CATEGORIA["autopropelido"],
            "nome": f1ref.NOME_DA_CATEGORIA["autopropelido"],
            "potencia_w": f1ref._n(lim["LIMIAR_AUTOPROP_W"]),
            "velocidade_kmh": f1ref._n(lim["LIMIAR_AUTOPROP_KMH"]),
            "acelerador": "pode ter",
            "dimensao": "até %s cm de largura e %s cm entre eixos"
                        % (cm(lim["LIMIAR_AUTOPROP_LARGURA_MM"]),
                           cm(lim["LIMIAR_AUTOPROP_ENTRE_EIXOS_MM"])),
            "placa": "não é sujeito a registro, licenciamento nem placa",
            "artigo": cons["autopropelido"]["artigo"],
        },
        {
            "categoria": "ciclomotor",
            # O ARTIGO VEM DA REFERENCIA, nunca digitado: e ele que deixa a
            # resposta nomear a categoria com que a celula `placa` concorda.
            "artigo_definido": f1ref.ARTIGO_DA_CATEGORIA["ciclomotor"],
            "nome": f1ref.NOME_DA_CATEGORIA["ciclomotor"],
            "potencia_w": f1ref._n(lim["LIMIAR_CICLOMOTOR_W"]),
            "velocidade_kmh": f1ref._n(lim["LIMIAR_CICLOMOTOR_KMH"]),
            "acelerador": "pode ter",
            "dimensao": "a resolução não limita",
            "placa": "registrado e licenciado, e com capacete",
            "artigo": cons["ciclomotor"]["artigo"],
        },
        {
            "categoria": "acima_do_ciclomotor",
            # O ARTIGO VEM DA REFERENCIA, nunca digitado: e ele que deixa a
            # resposta nomear a categoria com que a celula `placa` concorda.
            "artigo_definido": f1ref.ARTIGO_DA_CATEGORIA["acima_do_ciclomotor"],
            "nome": "acima disso",
            "potencia_w": "mais de %s" % f1ref._n(lim["LIMIAR_CICLOMOTOR_W"]),
            "velocidade_kmh": "mais de %s" % f1ref._n(lim["LIMIAR_CICLOMOTOR_KMH"]),
            "acelerador": "—",
            "dimensao": "—",
            "placa": "motocicleta, motoneta ou triciclo, conforme o caso — e a "
                     "resolução não diz qual",
            "artigo": cons["acima_do_ciclomotor"]["artigo"],
        },
    ]
    return linhas


def tabela_do_banco(veiculos, constantes):
    """A tabela da 1.6: os veiculos COLHIDOS, com o que a ficha declara.

    A 1.6 dizia *"a coluna categoria desta tabela esta VAZIA neste bloco, e isso
    e proposital. Ela so pode ser preenchida pelos limiares da 1.3"*. Os
    limiares chegaram, e a coluna nasce — com o que a arvore devolve PARA CADA
    REGISTRO, que em 06/11/2026 e recusa em todos, porque nenhum declara o watt
    nominal. A coluna nao e deixada vazia e nao e preenchida com o watt sem
    rotulo: ela diz o nome da causa, e e por isso que esta tabela e a prova da
    tese da ilha e nao um buraco nela.
    """
    lim = f1ref.limiares_publicaveis(constantes)
    linhas = []
    for r in veiculos["registros"]:
        if r.get("status") == "excluido_do_banco":
            continue
        w_nom = _valor(r.get("potencia_nominal_w"))
        w_sem = _valor(r.get("potencia_declarada_sem_rotulo_w"))
        w_pico = _valor(r.get("potencia_pico_w"))
        kmh = _valor(r.get("velocidade_max_kmh"))
        acel = _valor(r.get("acelerador"))
        v = f1ref.classificar(w_nom, kmh, acel, lim)

        fontes = r.get("fontes") or {}
        primeira = None
        for k in fontes:
            primeira = fontes[k]
            break

        linhas.append({
            "id": r.get("id"),
            # UMA FUNCAO DECIDE O NOME (09/11/2026, item 1 do despacho). Esta
            # linha cortava o titulo em 60 caracteres e a home servia
            # `(+25 vendid` e `(2 x 1.000 ` — cortado no meio do NUMERO.
            "rotulo": nomes.nome_do_registro(r),
            "titulo_colhido": r.get("titulo_colhido"),
            "watt_nominal": None if w_nom is None else f1ref._n(
                f1ref.Fraction(str(w_nom))),
            "watt_sem_rotulo": None if w_sem is None else f1ref._n(
                f1ref.Fraction(str(w_sem))),
            "watt_pico": None if w_pico is None else f1ref._n(
                f1ref.Fraction(str(w_pico))),
            "velocidade_kmh": None if kmh is None else f1ref._n(
                f1ref.Fraction(str(kmh))),
            "acelerador": acel,
            "categoria": v["categoria"],
            "categoria_nome": (f1ref.NOME_DA_CATEGORIA[v["categoria"]]
                               if v["categoria"] else None),
            "causa_da_recusa": v["causa"],
            "fonte_tipo": (primeira or {}).get("tipo"),
            "data_leitura": (primeira or {}).get("data_leitura"),
        })
    return linhas


def frase_do_bloco_de_compra(grupos, categoria_pedida):
    """A frase de abertura do bloco de compra, DERIVADA da contagem.

    A irma desta funcao nasceu em 29/10/2026 na F2 por um defeito medido: a
    frase era string digitada no PHP, e portanto uma afirmacao sobre o estado do
    banco que nenhum portao conferia. Aqui ela nasce derivada desde o primeiro
    dia, com as quatro saidas escolhidas pela CONTAGEM e nunca pela intencao.
    """
    cabem = len(grupos["cabem_na_categoria"])
    sem_ficha = len(grupos["nao_declaram_nominal"])
    outra = len(grupos["de_outra_categoria"])
    nome = f1ref.NOME_DA_CATEGORIA.get(categoria_pedida, "") if categoria_pedida else ""

    if cabem:
        return ("Dos anúncios que a gente colheu, %d declara%s os números que a "
                "regra lê e cai%s nesta categoria."
                % (cabem, "m" if cabem > 1 else "", "em" if cabem > 1 else ""))
    if sem_ficha and not outra:
        # OS NUMEROS SAO CONTADOS SOBRE O MESMO CONJUNTO DE QUE A FRASE FALA, e
        # isso e o conserto de 09/11/2026. A versao anterior dizia "TODOS
        # declaram um watt sem dizer se e nominal ou de pico" sobre os
        # `nao_declaram_nominal`, e isso era FALSO no ar: dos 14, treze
        # declaravam watt e UM (a ficha PLAYBIK) nao declarava watt nenhum. A
        # ressalva do pico, duas telas abaixo na MESMA pagina, dizia `13` —
        # contado do banco pelo gerador. A pagina se contradizia por escrito na
        # mesma hora, e a TABELA dela, logo embaixo, imprimia "nao declara" na
        # linha do PLAYBIK.
        #
        # POR QUE NENHUM PORTAO VIU: a regua de quantificador por extenso do
        # `teste-f1.py` le `frases_molde`, e esta frase nasce AQUI, string
        # inline no gerador, fora daquela lista — e `todos` nao estava entre os
        # proibidos. As duas pontas foram fechadas na mesma passada.
        #
        # TRES MUNDOS, ESCOLHIDOS PELA CONTAGEM E NUNCA PELA INTENCAO, pelo
        # mesmo desenho dos dois moldes de `ressalva_pico_*`: o plural que mente
        # (" 0 declaram") e a cicatriz que a clubedomosaico pagou em 12/10/2026,
        # e o mundo do zero existe neste banco.
        sem_rotulo = sum(
            1 for r in grupos["nao_declaram_nominal"]
            if f1ref._valor(r.get("potencia_declarada_sem_rotulo_w")) is not None)
        sem_watt = sem_ficha - sem_rotulo
        abertura = ("Não temos o que recomendar aqui, e a causa é de ficha e não "
                    "de estoque: nenhum dos %d anúncios que a gente colheu declara "
                    "a potência NOMINAL. " % sem_ficha)
        if sem_watt == 0:
            return abertura + (
                "Os %d declaram um watt sem dizer se é nominal ou de pico — e "
                "esse número a regra não lê." % sem_ficha)
        if sem_rotulo == 0:
            return abertura + (
                "E não é que o watt deles seja o errado: %s não declara%s watt "
                "nenhum, nem com rótulo nem sem."
                % (("nenhum dos %d" % sem_ficha) if sem_ficha > 1 else "o único",
                   "" if sem_ficha == 1 else "m"))
        return abertura + (
            "%d declara%s um watt sem dizer se é nominal ou de pico — e esse "
            "número a regra não lê; %s não declara%s watt nenhum."
            % (sem_rotulo, "m" if sem_rotulo > 1 else "",
               ("os outros %d" % sem_watt) if sem_watt > 1 else "o outro",
               "m" if sem_watt > 1 else ""))
    if outra and not cabem:
        return ("Nenhum dos anúncios colhidos cai em %s: %d dele%s classifica%s "
                "noutra categoria e %d não declara%s a potência nominal."
                % (nome, outra, "s" if outra > 1 else "", "m" if outra > 1 else "",
                   sem_ficha, "m" if sem_ficha != 1 else ""))
    return ("Ainda não temos anúncio colhido para esta categoria, e a página "
            "diz isso em vez de oferecer outra coisa.")


def contagem_de_fichas(linhas_banco):
    """Os tres numeros que a ressalva do pico cita, CONTADOS da tabela.

    Ela nasceu em 06/11/2026 porque o portao de ar reprovou a primeira versao
    daquela ressalva: ela dizia *"o numero grande do anuncio COSTUMA ser o de
    pico"*, e `costuma` e a classe do quantificador por extenso que esta ilha
    paga desde 03/11. O portao estava certo por um motivo melhor do que o de
    estilo — a frase afirma FREQUENCIA e esta pagina TEM a frequencia medida.
    Trocar a hesitacao pelo numero contado deixou a frase mais forte.
    """
    sem_rotulo = sum(1 for l in linhas_banco if l["watt_sem_rotulo"])
    com_nominal = sum(1 for l in linhas_banco if l["watt_nominal"])

    return {
        "colhidos": len(linhas_banco),
        "sem_rotulo": sem_rotulo,
        "com_nominal": com_nominal,
    }


def montar(constantes, veiculos, municipios, consultas):
    lim = f1ref.limiares_publicaveis(constantes)
    linhas_banco = tabela_do_banco(veiculos, constantes)
    fichas = contagem_de_fichas(linhas_banco)
    exemplo = f1ref.responder(
        EXEMPLO["potencia_nominal_w"], EXEMPLO["velocidade_max_kmh"],
        EXEMPLO["acelerador"], EXEMPLO["municipio"],
        constantes=constantes, municipios=municipios,
        contagem_de_fichas=fichas)

    grupos = f1ref.grupos_de_compra(
        veiculos["registros"], exemplo["categoria"], lim)

    # O PISO DA 25.2 DE CADA CATEGORIA (25/11/2026). A decisao de qual prateleira
    # responde por qual categoria esta na REFERENCIA, nunca aqui: este gerador so
    # junta. Ver `PRATELEIRA_DA_CATEGORIA` em regras/f1.py.
    piso_cat = f1ref.piso_por_categoria(consultas)

    linhas_regra = tabela_da_regra(constantes)

    # AS TRES FRASES DOS TRES NUMEROS, montadas pelo CEREBRO e nao aqui: a dobra
    # da pagina e a pergunta do `FAQPage` leem esta MESMA lista, pela 32.4-c.
    frases_circulam = f1ref.frases_dos_numeros_que_circulam(constantes, lim)

    # ---- TODO texto que a tela serve passa pelas duas guardas, aqui, ANTES de
    # ser gravado. Portao no ponto em que o dado vira texto, nunca no ponto em
    # que o texto e impresso.
    textos = [("molde %s" % k, v) for k, v in f1ref.MOLDES.items()]
    textos += [("rotulo %s" % k, v) for k, v in ROTULOS.items()]
    textos += [("frase de exemplo", f) for f in
               exemplo["frases_categoria"] + exemplo["frases_municipal"]
               + exemplo["frases_ressalva"]]
    textos += [("frase de abertura da compra",
                frase_do_bloco_de_compra(grupos, exemplo["categoria"]))]
    # AS FRASES DO PISO PASSAM PELAS GUARDAS JA PREENCHIDAS, e nao so como molde:
    # o que vai para a tela e o molde COM o nome da prateleira dentro, e o nome
    # vem do banco de ofertas — que e ASCII em `chave` e acentuado em `consulta`.
    # Conferir so o molde deixaria o buraco por onde o ASCII entraria no dia em
    # que alguem trocasse a fonte do nome.
    for _cat, _p in sorted(piso_cat.items()):
        if _p["tem_piso"]:
            textos.append(("frase do piso de %s" % _cat,
                           f1ref.MOLDES["piso_de_compra"].replace(
                               "{prateleira}", _p["prateleira"])))
    textos.append(("frase do piso sem categoria", f1ref.MOLDES["piso_sem_categoria"]))
    textos += [("frase dos numeros que circulam %d" % i, f)
               for i, f in enumerate(frases_circulam, 1)]
    for linha in (linhas_regra or []):
        for k, v in linha.items():
            if isinstance(v, str) and k != "categoria":
                textos.append(("tabela da regra, %s de %s" % (k, linha["categoria"]), v))
    conferir_acento_na_tela(textos)
    conferir_vocabulario_de_maquina(textos)
    for onde, texto in textos:
        for palavra in PALAVRAS_DE_BASTIDOR:
            assert palavra.lower() not in texto.lower(), (
                "32.4: %s carrega a palavra de bastidor %r e ela iria para a tela: %r"
                % (onde, palavra, texto[:140]))

    constantes_na_tela = {}
    for cid in (f1ref.ID_LIMIARES, f1ref.ID_CONSEQUENCIAS, f1ref.ID_HABILITACAO,
                f1ref.ID_ASSISTENCIA_A_PE, f1ref.ID_ALTERACAO, f1ref.ID_WATT_SEM_ROTULO,
                f1ref.ID_NUMERO_QUE_CIRCULA):
        reg = constantes[cid]
        constantes_na_tela[cid] = {
            "valor": reg.get("valor"),
            "status": reg.get("status"),
            "tipo": reg.get("tipo"),
            "tipo_na_tela": tipo_na_tela(reg.get("tipo")),
            "fonte": fonte_na_tela(cid, reg),
            "url": reg.get("url"),
            "verificado_em": reg.get("verificado_em"),
        }

    return {
        "id": "f1-respostas",
        "ilha": "rodametria",
        "ferramenta": "F1",
        "bloco": "4",
        "gerado_em": __import__("datetime").datetime.utcnow().strftime("%Y-%m-%d"),
        "gerado_por": "ferramentas/gerar-f1.py",
        "referencia": "regras/f1.py",
        "especificacao": "dados/especificacao-calculadoras.md, secao 1",
        "publicar": True,
        "nota": "Tudo que a F1 serve na tela sai daqui: nenhum numero e nenhuma "
                "frase da F1 e digitado dentro do snippet PHP. Os limiares legais "
                "saem da constante `limiares-categoria-contran-996-2023`, lida no "
                "PDF oficial da Resolucao Contran 996/2023 em 05/11/2026; as "
                "consequencias por categoria saem de "
                "`consequencias-por-categoria-contran-996-2023`; e a exigencia de "
                "HABILITACAO nao sai de nenhuma, porque a resolucao nao a declara — "
                "a F1 cala sobre CNH e nomeia a causa.",
        "campos": {
            "potencias_w": POTENCIAS_W,
            "velocidades_kmh": VELOCIDADES_KMH,
            "aceleradores": list(f1ref.ACELERADORES),
            "exemplo": EXEMPLO,
        },
        "rotulos": ROTULOS,
        "categorias": list(f1ref.CATEGORIAS),
        "nome_da_categoria": dict(f1ref.NOME_DA_CATEGORIA),
        "constantes_usadas": constantes_na_tela,
        "limiares": (None if lim is None
                     else {k: str(v) for k, v in lim.items()}),
        "limiares_tela": (None if lim is None
                          else {k: f1ref._n(v) for k, v in lim.items()}),
        "habilitacao_respondida": f1ref.habilitacao_publicavel(constantes) is not None,
        # Os moldes viajam INTEIROS, de um lugar so: e deles que o navegador
        # monta a resposta quando a pessoa troca um campo, e e deles que o PHP
        # monta a resposta pre-renderizada. Duas metades lendo o mesmo molde nao
        # podem dizer coisas diferentes para a mesma entrada.
        "frases_molde": dict(f1ref.MOLDES),
        # PRONTAS, de um lugar so: a dobra da pagina e a pergunta do `FAQPage`
        # leem esta lista. Lista VAZIA quer dizer que falta base — e quem a le
        # fica sem a explicacao, nunca com ela pela metade.
        "frases_numeros_que_circulam": frases_circulam,
        "contagem_de_fichas": fichas,
        # OS FATOS DAS RESSALVAS SAO CONSTANTES, e por isso aparecem junto das
        # outras em `constantes_usadas` em vez de num campo proprio. O campo
        # proprio existiu por meia hora em 06/11/2026, quando eles moravam
        # dentro de regras/f1.py, e o portao da ferramenta os mandou para o
        # arquivo de dado — o que os poe automaticamente neste laco.
        "resposta_exemplo": {
            "entrada": exemplo["entrada"],
            "classifica": exemplo["classifica"],
            "categoria": exemplo["categoria"],
            "categoria_nome": exemplo["categoria_nome"],
            "causa_da_recusa": exemplo["causa_da_recusa"],
            "tom": exemplo["tom"],
            "frases_categoria": exemplo["frases_categoria"],
            "frases_municipal": exemplo["frases_municipal"],
            "frases_ressalva": exemplo["frases_ressalva"],
        },
        "tabela_regra": linhas_regra,
        "tabela_banco": {
            "linhas": linhas_banco,
            "total": len(linhas_banco),
            "com_nominal": sum(1 for l in linhas_banco if l["watt_nominal"]),
            "classificaveis": sum(1 for l in linhas_banco if l["categoria"]),
            # O MOLDE JA CONJUGADO DA PRESTACAO DE CONTAS (09/11/2026). A frase
            # estava escrita A MAO no snippet, com os numeros interpolados em PHP
            # e o plural FIXO, e servia no ar *"0 declaram a potencia nominal e 0
            # DAO para classificar"*. A FORMA e decidida num lugar so (a
            # referencia, por contagem); o PHP troca `{total}`, `{com_nominal}` e
            # `{classificaveis}` pelo numero dentro do span de Mono, e por isso
            # as chaves viajam ABERTAS aqui de proposito.
            "molde_da_prestacao": f1ref.molde_da_prestacao_da_tabela(
                sum(1 for l in linhas_banco if l["watt_nominal"]),
                sum(1 for l in linhas_banco if l["categoria"])),
        },
        "compra": {
            "vitrine": [
                {
                    "id": r.get("id"),
                    # SEM FALLBACK esta linha devolvia CADEIA VAZIA para
                    # registro sem marca e sem modelo. O grupo esta vazio hoje, e
                    # o buraco estava armado para o primeiro que classificasse.
                    "nome": nomes.nome_do_registro(r),
                }
                for r in grupos["cabem_na_categoria"]
            ],
            "frase_de_abertura": frase_do_bloco_de_compra(grupos, exemplo["categoria"]),
            "grupos": {k: [r.get("id") for r in v] for k, v in grupos.items()},
            "contagem": {k: len(v) for k, v in grupos.items()},
            "nomes_por_grupo": {
                k: [nomes.nome_do_registro(r) for r in v]
                for k, v in grupos.items()
            },
            "total_registros_veiculos": len(veiculos["registros"]),
            # O PISO DA 25.2, POR CATEGORIA, DENTRO DO DADO PUBLICADO
            # (25/11/2026, item 1 do despacho da ronda de hoje).
            #
            # ELE MORA AQUI E NAO NO BLOCO DA VITRINE, e isso e a 25.2-c regra 1
            # ao pe da letra: `vitrine` e exatamente o que NAO nasce quando
            # nenhum anuncio classifica, e e nessa hora que a pessoa mais precisa
            # de uma saida. `f1-respostas` tem `publicar: true` no manifest, logo
            # existe como option no ar; `anuncios-por-consulta`, de onde o piso
            # vem, tem `publicar: false` e NAO existe — ler de la no PHP seria a
            # cicatriz de 18/11/2026 outra vez.
            #
            # AS QUATRO CATEGORIAS ESTAO SEMPRE AQUI, com `tem_piso` e a causa
            # escrita quando falso: chave ausente viraria `undefined` no
            # navegador, e `undefined` nao tem causa para a tela dizer.
            "piso_por_categoria": piso_cat,
        },
    }


def main():
    conferir = "--conferir" in sys.argv
    constantes = f1ref.carregar_constantes()
    with open(os.path.join(ILHA, "dados", "veiculos.json"), encoding="utf-8") as f:
        veiculos = json.load(f)
    with open(os.path.join(ILHA, "dados", "municipios.json"), encoding="utf-8") as f:
        municipios = json.load(f)["registros"]
    # O BANCO DE OFERTAS, de onde sai o piso da 25.2 de cada prateleira. Ele tem
    # `publicar: false` e por isso NAO e lido no ar: o piso viaja daqui para
    # dentro de `f1-respostas.json`, que e publicado.
    with open(os.path.join(ILHA, "dados", "anuncios-por-consulta.json"),
              encoding="utf-8") as f:
        consultas = json.load(f)["consultas"]

    novo = montar(constantes, veiculos, municipios, consultas)
    texto = json.dumps(novo, ensure_ascii=False, indent=2) + "\n"

    if conferir:
        if not os.path.exists(SAIDA):
            print("REPROVADO: %s nao existe. Rode sem --conferir." % SAIDA)
            return 1
        atual = open(SAIDA, encoding="utf-8").read()

        # OS DOIS RELOGIOS SAEM DA COMPARACAO, pela MESMA medicao que tirou o
        # selo da irma em 30/10/2026: o selo e o relogio da execucao e nao entra
        # em nada que a F1 calcula, entao compara-lo reprovaria a pagina CERTA
        # todo dia seguinte ao que ela foi gerada. A licao nao foi inferida aqui:
        # ela esta medida no comentario de `ferramentas/gerar-f2.py`.
        #
        # E ELA DEIXOU DE TER COPIA AQUI EM 17/12/2026 as 16h3xZ. Ate esta data
        # este `--conferir` tinha a sua PROPRIA `sem_selo()`, enquanto o
        # docstring de `regras/selo_de_geracao.py` afirmava, com todas as letras,
        # que "as duas chamam esta funcao, daqui, em vez de cada uma escrever a
        # sua (20.7)". As duas comecaram iguais e so uma aprendeu o segundo
        # relogio: o campo `fatias_mudaram_em`, que nasceu hoje. A copia daqui
        # teria reprovado este banco amanha, por causa do campo que existe para
        # dizer que ele NAO mudou.
        a = selo_de_geracao.sem_o_selo(atual)
        b = selo_de_geracao.sem_o_selo(texto)
        if a is None:
            print("REPROVADO: o arquivo gravado nao e JSON legivel (%s)" % SAIDA)
            return 1
        if b is None:
            print("REPROVADO: a referencia nao produziu JSON legivel (%s)" % SAIDA)
            return 1
        if a != b:
            print("REPROVADO: dados/f1-respostas.json esta diferente do que a "
                  "referencia produz agora, FORA dos relogios (`gerado_em` e "
                  "`fatias_mudaram_em`). Rode `python3 ferramentas/gerar-f1.py`.")
            return 1
        print("APROVADO: dados/f1-respostas.json bate com a referencia "
              "(os dois relogios ficam fora da comparacao, de proposito).")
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
    t = novo["tabela_banco"]
    print("gravado %s" % SAIDA)
    print("  limiares: %s" % ("LIDOS, a F1 pode ir ao ar" if novo["limiares"]
                              else "PENDENTES, a F1 nao vai ao ar"))
    print("  habilitacao (CNH): %s" % ("respondida" if novo["habilitacao_respondida"]
                                       else "NAO respondida, e a pagina diz isso"))
    print("  tabela da regra: %d linha(s)" % len(novo["tabela_regra"] or []))
    print("  tabela do banco: %d linha(s), %d com watt NOMINAL, %d classificavel(eis)"
          % (t["total"], t["com_nominal"], t["classificaveis"]))
    print("  vitrine: %d cartao(oes)" % len(novo["compra"]["vitrine"]))
    pc = novo["compra"]["piso_por_categoria"]
    com = [k for k, v in pc.items() if v["tem_piso"]]
    print("  piso da 25.2: %d de %d categoria(s) com busca encurtada%s"
          % (len(com), len(pc),
             "" if len(com) == len(pc) else
             " — SEM piso: " + ", ".join(
                 "%s (%s)" % (k, v["por_que_nao"])
                 for k, v in sorted(pc.items()) if not v["tem_piso"])))
    print("  prestacao de contas (soma fecha %d registros): %s"
          % (novo["compra"]["total_registros_veiculos"], c))
    return 0


if __name__ == "__main__":
    sys.exit(main())
