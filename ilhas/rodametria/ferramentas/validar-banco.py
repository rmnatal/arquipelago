#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validador do banco da Rodametria — o portao que cobra dados/esquema-banco.json.

Roda sem rede. Uso:

    python3 ferramentas/validar-banco.py            # da raiz da ilha
    python3 ferramentas/validar-banco.py --json      # so o veredito, para outro portao ler

NADA AQUI E LISTA DIGITADA DE CABECA. O enum de cada campo, o piso de nivel de fonte por
campo, a lista de campos que exigem procedencia de leitura e os grupos de prestacao de contas
saem todos do ESQUEMA; o status de constante sai de dados/constantes.json. Regua que guarda a
propria lista envelhece calada (secao 26.2 do ARQUIPELAGO.md), e e por isso que a bateria
ferramentas/mutacoes-banco.py apaga chaves DO ESQUEMA e exige que este arquivo REPROVE.
"""
import re
import json
import sys
from pathlib import Path


def carregar(raiz):
    raiz = Path(raiz)
    def ler(rel):
        return json.loads((raiz / rel).read_text(encoding="utf-8"))
    return {
        "esquema": ler("dados/esquema-banco.json"),
        "constantes": ler("dados/constantes.json"),
        "veiculos": ler("dados/veiculos.json"),
        "pecas": ler("dados/pecas.json"),
        "municipios": ler("dados/municipios.json"),
        # ITEM 4 DO DESPACHO DE 30/10/2026: A VITRINE ENTRA AQUI.
        # Este portao lia veiculos.json e pecas.json e podia escrever
        # "intestaveis: ZERO" com VERDADE sobre o banco que lia e FALSO sobre um
        # terco dos links que a ilha servia — a licao literal do painel de
        # 28/10/2026 na clubedomosaico. A regua nao muda; o que muda e o que ela
        # alcanca. Piso e teste de vida se cobram de TODO link que vai a tela,
        # venha ele de registro de banco ou de anuncio colhido por consulta.
        "vitrine": ler("dados/vitrine-de-produto.json"),
        # ITEM 3 DO DESPACHO DE 07/12/2026: O BANCO DE ANUNCIOS ENTRA AQUI.
        # A vitrine e o que foi PARA A TELA; o banco de anuncios e o que a ilha
        # PUBLICA, e e nele que mora o registro do teste de vida da 25.4
        # (`vida_lida_em`, `vida_veredito`). A regua chega aqui pelo mesmo motivo
        # que a vitrine chegou em 30/10: este portao podia escrever "zero
        # intestavel" com verdade sobre o que lia e silencio sobre o que a ilha
        # servia. Campo AUSENTE de teste de vida e DIVIDA NOMEADA, nunca `vivo`.
        "anuncios": ler("dados/anuncios-por-consulta.json"),
    }


# --------------------------------------------------------------------- auxiliares
def _slug(s):
    return isinstance(s, str) and s == s.lower() and " " not in s and s.strip("-") == s \
        and all(c.isalnum() or c == "-" for c in s)


def _status_da_constante(constantes, id_):
    for c in constantes.get("constantes", []):
        if c.get("id") == id_:
            return c.get("status")
    return None


def _limiares_lidos(constantes):
    """Os limiares da F1, ou None se a constante nao estiver publicavel.

    O STATUS e lido do arquivo, como o resto deste portao ja faz. Limiar
    faltando numa constante publicavel devolve None de proposito: melhor nao
    classificar do que classificar com um limiar por omissao.
    """
    for c in constantes.get("constantes", []):
        if c.get("id") == "limiares-categoria-contran-996-2023":
            if c.get("status") != "publicavel":
                return None
            valor = c.get("valor") or {}
            nomes = ("LIMIAR_BIKE_W", "LIMIAR_BIKE_KMH", "LIMIAR_AUTOPROP_W",
                     "LIMIAR_AUTOPROP_KMH", "LIMIAR_CICLOMOTOR_W", "LIMIAR_CICLOMOTOR_KMH")
            if any(n not in valor for n in nomes):
                return None
            return {n: valor[n] for n in nomes}
    return None


def _categoria_a_mao(w, kmh, acel, lim):
    """A arvore da F1 ESCRITA AQUI, e nao importada de regras/f1.py.

    E a regra da secao 8 do ARQUIPELAGO.md: *"quem confere escreve a propria
    regua, nunca chama a de quem produziu o dado"*. E o mesmo que este portao ja
    faz com `energia_wh`, que ele recalcula com a propria aritmetica em vez de
    pedir o derivado a quem o escreveu. A arvore independente de
    `ferramentas/teste-f1.py` confere a referencia; esta confere o CAMPO.
    """
    if lim is None:
        return {"classifica": False, "categoria": None, "causa": "limiar_legal_pendente"}
    if acel is None or acel == "nao_declarado":
        return {"classifica": False, "categoria": None, "causa": "acelerador_nao_declarado"}
    if w is None:
        return {"classifica": False, "categoria": None, "causa": "potencia_nominal_ausente"}
    if kmh is None:
        return {"classifica": False, "categoria": None, "causa": "velocidade_max_ausente"}
    if w <= 0 or kmh <= 0:
        return {"classifica": False, "categoria": None, "causa": "entrada_nao_positiva"}
    if (acel == "so_pedal_assistido" and w <= lim["LIMIAR_BIKE_W"]
            and kmh <= lim["LIMIAR_BIKE_KMH"]):
        cat = "bicicleta_eletrica"
    elif w <= lim["LIMIAR_AUTOPROP_W"] and kmh <= lim["LIMIAR_AUTOPROP_KMH"]:
        cat = "autopropelido"
    elif w <= lim["LIMIAR_CICLOMOTOR_W"] and kmh <= lim["LIMIAR_CICLOMOTOR_KMH"]:
        cat = "ciclomotor"
    else:
        cat = "acima_do_ciclomotor"
    return {"classifica": True, "categoria": cat, "causa": None}


# ---------------------------------------------------------------------------
# A REGUA DE 25/11/2026: PROSA QUE AFIRMA O STATUS DE UMA CONSTANTE E CONFERIDA
# CONTRA O STATUS VIVO, ONDE QUER QUE ELA ESTEJA ESCRITA.
#
# A causa esta medida e e dupla. (1) Os 17 registros de `veiculos.json`
# declaravam, no `motivo_categoria_null`, que `limiares-categoria-contran-996-2023`
# estava `pendente`; ela esta `publicavel` desde 06/11/2026, e o proprio
# `constantes.json` escreve a destravada em `pendencias_resumidas`. (2) O
# `pendencias_do_bloco.bloqueiam_a_f1` de `esquema-banco.json` dizia a MESMA coisa
# morta, e o arquivo foi reescrito em 23/11 com a frase intacta dentro.
#
# TRES LUGARES DECLARAVAM O MESMO FATO E SO UM SUBIA — a 20.7 desta ilha, de novo.
# A regua nao proibe falar de status: proibe falar de status DIFERENTE do que o
# arquivo que o guarda diz hoje.
#
# O QUE ELA NAO ALCANCA, dito para ninguem a ler como mais forte do que e: ela le
# a palavra que esta AO LADO do id da constante, ate o fim daquela sentenca. Prosa
# que NEGUE ali ("nao esta mais `pendente`") a engana. A regra que sai disso e de
# escrita e esta nos dois geradores: ao lado do id vai o status, nunca a negacao
# dele.
PALAVRAS_DE_STATUS = ("publicavel", "pendente")


def _status_vencidos_no_texto(texto, constantes):
    """Toda afirmacao de status, no texto, que o `constantes.json` desmente.

    Devolve (id_da_constante, status_afirmado, status_vivo). Procura o id com e
    sem crase, porque as duas grafias existem nos arquivos desta ilha.
    """
    vencidos = []
    if not isinstance(texto, str):
        return vencidos
    for c in constantes.get("constantes", []):
        cid, vivo = c.get("id"), c.get("status")
        if not cid:
            continue
        for marca in ("`%s`" % cid, cid):
            i = 0
            while True:
                j = texto.find(marca, i)
                if j < 0:
                    break
                trecho = texto[j + len(marca): j + len(marca) + 160]
                # A sentenca acaba no ponto que NAO e de nome de arquivo.
                for k, ch in enumerate(trecho):
                    if ch == "." and not trecho[k + 1: k + 2].isalnum():
                        trecho = trecho[:k]
                        break
                for palavra in PALAVRAS_DE_STATUS:
                    if palavra in trecho and vivo != palavra:
                        vencidos.append((cid, palavra, vivo))
                i = j + len(marca)
            if ("`%s`" % cid) in texto:
                break   # com crase basta; sem crase repetiria o mesmo achado
    # Sem repetir o mesmo par duas vezes no relatorio.
    unicos, vistos = [], set()
    for t in vencidos:
        if t not in vistos:
            vistos.add(t)
            unicos.append(t)
    return unicos



def _campos_tecnicos_do_esquema(esquema):
    tec = esquema["entidades"]["VEICULO"]["campos_tecnicos"]
    # `forma_do_campo` e prosa (string) e cai fora sozinho; `acelerador` NAO tem unidade e
    # precisa entrar — filtrar por "unidade" o deixava de fora, e ele e o PIVO da F1.
    return {k: v for k, v in tec.items() if isinstance(v, dict)}


def grupos_f1(v):
    """Onde este veiculo cai na prestacao de contas da F1. Lista, para que o
    validador possa provar que ela tem EXATAMENTE um elemento."""
    g = []
    if not v.get("_piso"):
        g.append("sem_saida_de_compra")
    elif (v.get("potencia_nominal_w") or {}).get("valor") is None:
        g.append("sem_potencia_nominal_declarada")
    elif v.get("categoria") is None:
        # categoria null com nominal declarado so acontece enquanto o limiar e pendente;
        # a F1 nao esta no ar nesse estado, e o registro nao e candidato de nenhum grupo.
        g.append("sem_categoria_derivada")
    else:
        g.append("cabe_na_categoria_ou_de_outra")
    return g


def grupos_f2(v):
    g = []
    if not v.get("_piso"):
        g.append("sem_saida_de_compra")
    elif (v.get("tensao_v") or {}).get("valor") is None or \
         (v.get("amperagem_ah") or {}).get("valor") is None:
        g.append("nao_declara_tensao_ou_amperagem")
    else:
        g.append("cabe_no_wh_pedido_ou_de_outro_wh")
    return g


def grupos_f3(v):
    g = []
    if not v.get("_piso"):
        g.append("sem_saida_de_compra")
    elif (v.get("carga_max_kg") or {}).get("valor") is None:
        g.append("nao_declara_carga_maxima")
    else:
        g.append("aguenta_com_folga_ou_limite_ou_nao")
    return g


# --------------------------------------------------------------------- o portao
def validar(dados):
    """Devolve (falhas, avisos, contagem). Falha = o banco esta errado. Aviso = o banco
    esta certo e incompleto, e o numero vai para o relatorio."""
    falhas, avisos = [], []
    cont = {}
    esq = dados["esquema"]
    const = dados["constantes"]

    def falha(onde, o_que):
        falhas.append("%s: %s" % (onde, o_que))

    # ---- 0. o esquema tem de ter as chaves que este portao LE. Chave que some aprova
    #         tudo em silencio, e e isso que a 26.2 manda reprovar.
    exigidas = [
        ("campos_que_exigem_procedencia_de_leitura", ["campos", "origens_legitimas_de_leitura"]),
        ("escada_de_fontes", ["niveis", "origens_validas", "niveis_que_exigem_leitura_declarada",
                              "niveis_minimos_por_campo"]),
        ("entidades", ["VEICULO", "PECA", "MUNICIPIO"]),
        ("grupos_de_prestacao_de_contas", ["F1", "F2", "F3"]),
    ]
    for chave, subs in exigidas:
        if chave not in esq:
            falha("esquema", "a chave `%s` desapareceu do esquema. Este portao LE essa chave; "
                             "sem ela ele aprovaria o banco em silencio (26.2)" % chave)
            continue
        for s in subs:
            if s not in esq[chave]:
                falha("esquema", "a chave `%s.%s` desapareceu do esquema (26.2)" % (chave, s))
    if falhas:
        return falhas, avisos, cont

    esc = esq["escada_de_fontes"]
    origem_por_nivel = {n["nivel"]: n["origem"] for n in esc["niveis"]}
    exigem_leitura = set(esc["niveis_que_exigem_leitura_declarada"])
    piso_por_campo = esc["niveis_minimos_por_campo"]["pior_nivel_aceito"]
    campos_com_leitura = set(esq["campos_que_exigem_procedencia_de_leitura"]["campos"])
    origens_leitura = set(esq["campos_que_exigem_procedencia_de_leitura"]["origens_legitimas_de_leitura"])
    tecnicos = _campos_tecnicos_do_esquema(esq)
    ident = esq["entidades"]["VEICULO"]["campos_de_identidade"]
    enum_tipo_comercial = set(ident["tipo_comercial"]["valores"])
    derivados = esq["entidades"]["VEICULO"]["campos_derivados"]
    enum_categoria = set(x for x in derivados["categoria"]["valores"] if x)
    enum_acelerador = set(tecnicos["acelerador"]["valores"])
    enum_status = set(esq["entidades"]["VEICULO"]["campos_de_estado"]["status"]["valores"])
    enum_tipo_peca = set(esq["entidades"]["PECA"]["campos_de_identidade"]["tipo"]["valores"])
    chave_por_tipo_peca = esq["entidades"]["PECA"]["compatibilidade"]["por_tipo"]

    # ---- 1. os dois enums de classificacao nao podem ter valor em comum
    comum = enum_tipo_comercial & enum_categoria
    if comum:
        falha("esquema", "`tipo_comercial` e `categoria` compartilham %s. O que o anuncio chama "
                         "nao pode ser gravavel como categoria da resolucao" % sorted(comum))

    # ---- 2. a constante que trava a categoria
    st_limiar = _status_da_constante(const, "limiares-categoria-contran-996-2023")
    if st_limiar is None:
        falha("constantes", "a constante `limiares-categoria-contran-996-2023` nao existe mais em "
                            "dados/constantes.json. Este portao le o STATUS dela para decidir se "
                            "`categoria` pode ser nao-null")
    categoria_travada = (st_limiar != "publicavel")

    # ---- 2-b. `pendencias_do_bloco` DO ESQUEMA: prosa que afirma status de
    #           constante, conferida contra o status vivo (25/11/2026).
    #
    # Este campo era LIDO POR NINGUEM — `grep -rn pendencias_do_bloco` nas
    # ferramentas, nos snippets e nas regras desta ilha devolvia zero. E ele
    # afirmava, em `bloqueiam_a_f1`, que `limiares-categoria-contran-996-2023`
    # estava `(pendente)` e *"trava `categoria` em TODO registro"* — frase que
    # morreu em 06/11/2026 e que atravessou intacta a reescrita do arquivo em
    # 23/11. Campo declarado que ninguem le e a regua desta ilha para achar
    # trabalho com a fila vazia, e foi ela que achou este.
    pend = esq.get("pendencias_do_bloco")
    if not isinstance(pend, dict):
        falha("esquema", "a chave `pendencias_do_bloco` desapareceu do esquema. Este portao LE "
                         "essa chave para conferir o status que ela afirma (26.2)")
    else:
        for lista, linhas in pend.items():
            for linha in (linhas if isinstance(linhas, list) else []):
                for cid, afirmado, vivo in _status_vencidos_no_texto(linha, const):
                    falha("esquema", "`pendencias_do_bloco.%s` afirma que a constante `%s` esta "
                                     "`%s`, e o status dela em dados/constantes.json e `%s`"
                          % (lista, cid, afirmado, vivo))

    # ---- 3. VEICULO, registro por registro
    vistos = set()
    regs = dados["veiculos"].get("registros", [])
    if dados["veiculos"].get("versao_esquema") != esq["versao_esquema"]:
        falha("veiculos.json", "versao_esquema %r nao bate com a do esquema (%r)"
              % (dados["veiculos"].get("versao_esquema"), esq["versao_esquema"]))

    # O `nota` DE veiculos.json TEM DE DIZER OS NUMEROS QUE O ARQUIVO TEM
    # (item 5 do despacho de 06/11/2026).
    #
    # O DEFEITO: o `nota` afirmava *"nenhum tem saida de compra"* com QUATRO
    # registros de `afiliado` preenchido no mesmo arquivo, quatro deles servindo
    # cartao no ar. Nao quebra pagina — `publicar: false` —, e e por isso que
    # sobreviveu: o risco e de METODO, porque a proxima execucao que ler esse
    # campo como fato conclui que a ilha nao tem monetizacao, e ela tem.
    #
    # QUEM ESCREVE E `derivar-banco.py`; QUEM CONFERE E AQUI, e as duas metades
    # nao se falam de proposito — este portao RECONTA com a propria regua, como
    # ja faz com `energia_wh` e com `intestavel`. Espelho sem portao envelhece
    # calado; portao sem espelho obriga toda ronda a refazer a conta de cabeca.
    campos_de_saida = ("url", "url_produto", "url_busca", "url_busca_produto")
    com_saida = [r.get("id") for r in regs
                 if isinstance(r.get("afiliado"), dict)
                 and any((r["afiliado"] or {}).get(c) for c in campos_de_saida)]
    # `publicavel` E VALOR DE `status`, NUNCA CAMPO (09/11/2026, item 2 do
    # despacho). Esta linha dizia `r.get("publicavel")` — uma chave BOOLEANA que
    # 0 dos 17 registros carrega —, e o espelho de derivar-banco.py dizia o
    # MESMO. As duas metades liam a chave ausente, as duas contavam ZERO e as
    # duas CONCORDAVAM: a frase do `nota` afirmou tres dias que NENHUM registro
    # estava publicavel, com quatro estando, DEBAIXO do par espelho+portao que
    # nasceu em 06/11 exatamente para impedir isso. E o proprio arquivo le o
    # conceito certo (`status == "publicavel"`) em quatro outros lugares.
    # ESTE PORTAO NAO CHAMA O ESPELHO, pela secao 8: a regua e reescrita aqui.
    publicaveis = [r.get("id") for r in regs if r.get("status") == "publicavel"]
    nota = str(dados["veiculos"].get("nota") or "")
    marca = "SAIDA DE COMPRA E PUBLICAVEIS, RECONTADOS POR"
    if marca not in nota:
        falha("veiculos.json",
              "o `nota` nao traz o bloco recontado da saida de compra. Quem o escreve e "
              "ferramentas/derivar-banco.py, e sem ele o campo volta a ser prosa digitada "
              "a mao — que foi como ele passou a afirmar `nenhum tem saida de compra` com "
              "%d registros tendo" % len(com_saida))
    else:
        bloco = nota.split(marca, 1)[1]
        esperado_saida = ("%d deles JA tem saida de compra" % len(com_saida)
                          if len(com_saida) > 1
                          else ("1 deles JA tem saida de compra" if com_saida
                                else "nenhum deles tem saida de compra"))
        if esperado_saida not in bloco:
            falha("veiculos.json",
                  "o `nota` recontado nao diz %r. Contei %d registro(s) com saida de compra "
                  "neste arquivo (%s) — rode ferramentas/derivar-banco.py"
                  % (esperado_saida, len(com_saida), ", ".join(com_saida) or "nenhum"))
        for ident in com_saida:
            if ident not in bloco:
                falha("veiculos.json",
                      "o `nota` recontado nao nomeia `%s`, que tem saida de compra" % ident)
        # A CLAUSULA DE PUBLICAVEIS E COBRADA INTEIRA, COMO PREFIXO, E NAO POR
        # DOIS `in` SOLTOS — E ISSO FOI MEDIDO DESFAZENDO A PROPRIA VERSAO
        # ANTERIOR DESTA LINHA (09/11/2026, item 2 do despacho).
        #
        # A versao de 06/11 perguntava duas coisas com `in`: se o bloco tinha
        # `"%d dos %d registros"` OU `"os %d registros estao"`. A segunda era a
        # saida de escape para o mundo em que TODOS sao publicaveis — e ela e
        # SUBSTRING DA PRIMEIRA: `"4 d` + `os 17 registros estao"`. Logo, enquanto
        # a frase dissesse "N dos M registros estao", a afirmacao NAO PODIA
        # FALHAR, qualquer que fosse N. Esse foi o SEGUNDO motivo, independente da
        # chave booleana inexistente, pelo qual o campo envelheceu tres dias
        # debaixo do portao que nasceu para vigia-lo: a chave errada fazia a
        # contagem dar zero, e o `in` solto fazia a comparacao nunca morder.
        # A bateria de mutacao achou este, nao eu: a quebra "um registro SAI de
        # `publicavel`" foi escrita, rodou, e o validador APROVOU o banco
        # estragado.
        #
        # PREFIXO E NAO `in` porque e a unica forma que nao tem vizinho: a
        # clausula comeca onde a marca termina, e qualquer palavra diferente ali
        # — numero, nome, ordem, conjugacao — reprova. Os nomes viajam DENTRO
        # dela, entao nao precisam de um laco proprio (o laco que eu escrevi
        # primeiro nao mordia: removido de UMA clausula, o id continuava na
        # outra, e `ident not in bloco` seguia falso).
        #
        # A REGUA E REESCRITA AQUI, pela secao 8, e nao importada do espelho.
        # Divergencia de redacao entre as duas e exatamente o que este portao
        # deve acusar: e alguem tendo trocado a frase num lugar so.
        if not publicaveis:
            clausula = "NENHUM dos %d registros esta `publicavel`" % len(regs)
        elif len(publicaveis) == len(regs):
            clausula = ("os %d registros estao `publicavel` (%s)"
                        % (len(regs), ", ".join(publicaveis)))
        else:
            clausula = ("%d dos %d registros estao `publicavel` (%s)"
                        % (len(publicaveis), len(regs), ", ".join(publicaveis)))
        abertura = "validar-banco.py: "
        depois = bloco.split(abertura, 1)[1] if abertura in bloco else ""
        if not depois.startswith(clausula):
            falha("veiculos.json",
                  "a clausula de publicaveis do `nota` recontado nao e %r. Contei %d "
                  "publicavel(eis) em %d registros, por `status`, e o campo abre com %r "
                  "— rode ferramentas/derivar-banco.py"
                  % (clausula, len(publicaveis), len(regs), depois[:len(clausula) + 20]))

    for v in regs:
        onde = "veiculo %s" % v.get("id")
        # A CHAVE QUE NAO PODE VOLTAR A NASCER. O defeito de 06/11 a 09/11 nao
        # foi um numero errado: foi duas metades inventando um campo booleano
        # `publicavel` que o esquema nunca declarou, e concordando no zero. Se
        # alguem a escrever num registro para "consertar" a contagem, passam a
        # existir DUAS verdades sobre publicavel no mesmo arquivo — e e a 20.7
        # desta ilha: a segunda declaracao do mesmo fato comeca igual e envelhece
        # sozinha. Publicavel se diz pelo `status`, num lugar so.
        if "publicavel" in v:
            falha(onde, "carrega a chave `publicavel`. Publicavel e VALOR de `status` neste "
                        "banco (`dados/esquema-banco.json`: 'todo VEICULO com status "
                        "publicavel'), nunca um campo booleano. Chave booleana aqui cria uma "
                        "segunda verdade sobre o mesmo fato (20.7) — e foi uma chave como esta, "
                        "LIDA e nunca escrita, que fez o espelho e este portao contarem zero "
                        "publicavel e CONCORDAREM, de 06/11 a 09/11, com quatro publicaveis")
        if not _slug(v.get("id")):
            falha(onde, "`id` nao e slug")
        if v.get("id") in vistos:
            falha(onde, "`id` repetido")
        vistos.add(v.get("id"))

        for c, mot in (("marca", "motivo_sem_marca"), ("modelo", "motivo_sem_modelo")):
            if c not in v:
                falha(onde, "a chave `%s` esta ausente — ausente e diferente de null" % c)
            elif v.get(c) is None and not v.get(mot):
                falha(onde, "`%s` e null e nao ha `%s`. Null e resposta, e resposta tem motivo" % (c, mot))

        if not v.get("titulo_colhido"):
            falha(onde, "`titulo_colhido` vazio. O titulo literal e PROVA: a tese da ilha e que o nome "
                        "do anuncio nao e o que a regra le, e sem o literal a tese nao se demonstra")
        if v.get("tipo_comercial") not in enum_tipo_comercial:
            falha(onde, "`tipo_comercial` %r fora do enum" % v.get("tipo_comercial"))

        fontes = v.get("fontes") or {}
        if not fontes:
            falha(onde, "sem `fontes{}`. Nenhum numero entra no banco sem entrada em fontes{}")
        for fid, f in fontes.items():
            o = "%s / fonte %s" % (onde, fid)
            nivel = f.get("nivel")
            if nivel not in origem_por_nivel:
                falha(o, "`nivel` %r nao existe na escada" % nivel)
                continue
            if f.get("origem") != origem_por_nivel[nivel]:
                falha(o, "`origem` %r nao e a que a escada da ao nivel %s (%r). O defeito da Robometria "
                         "entrava por aqui, porque so o numero era conferido"
                      % (f.get("origem"), nivel, origem_por_nivel[nivel]))
            if nivel in exigem_leitura and not f.get("leitura"):
                falha(o, "nivel %s exige `leitura` declarada, e silencio nunca promove" % nivel)
            for campo_obrig in ("url", "autoria", "custodia", "data_leitura"):
                if campo_obrig not in f:
                    falha(o, "falta `%s`" % campo_obrig)

        # campos tecnicos
        for nome, decl in tecnicos.items():
            if nome not in v:
                falha(onde, "a chave `%s` esta ausente. Campo ausente no mundo e {valor: null, "
                            "motivo: ...}, nunca chave faltando" % nome)
                continue
            obj = v[nome] or {}
            val = obj.get("valor")
            if val is None:
                if nome == "acelerador":
                    falha(onde, "`acelerador` com valor null. E o PIVO da F1 e nao aceita nulo: enum de "
                                "tres valores, e `nao_declarado` e o terceiro")
                elif not obj.get("motivo"):
                    falha(onde, "`%s` e null e nao ha `motivo`" % nome)
                continue
            # valor presente
            if nome == "acelerador":
                if val not in enum_acelerador:
                    falha(onde, "`acelerador` %r fora do enum %s" % (val, sorted(enum_acelerador)))
            sentinela = decl.get("valor_sentinela_de_ausencia")
            if sentinela is not None and val == sentinela:
                # O conteudo deste valor E a ausencia de declaracao: exigir `declarado_como` dele
                # seria cobrar o literal de uma frase que nao existe. Exige-se onde se olhou e por que
                # nao se achou. O nome da sentinela sai do ESQUEMA, nunca daqui (26.2).
                if not obj.get("motivo"):
                    falha(onde, "`%s` = %r (sentinela de ausencia) sem `motivo`. O terceiro valor tem "
                                "frase propria, e a frase nasce do motivo" % (nome, sentinela))
                if obj.get("fonte") not in fontes:
                    falha(onde, "`%s` = %r aponta a fonte %r, que nao esta em fontes{}. A sentinela "
                                "dispensa o literal, nunca o registro de ONDE se olhou"
                          % (nome, sentinela, obj.get("fonte")))
                continue
            if nome == "energia_wh":
                pass  # conferido abaixo, como derivado
            else:
                if obj.get("declarado_como") in (None, ""):
                    falha(onde, "`%s` tem valor e nao tem `declarado_como` (o texto LITERAL da fonte)" % nome)
                fid = obj.get("fonte")
                if fid not in fontes:
                    falha(onde, "`%s` aponta a fonte %r, que nao esta em fontes{}" % (nome, fid))
                else:
                    nivel = fontes[fid].get("nivel")
                    if nivel == 8:
                        falha(onde, "`%s` se sustenta em fonte de nivel 8 (fazenda ou catalogo comercial), "
                                    "que nao sustenta campo nenhum" % nome)
                    piso = piso_por_campo.get(nome)
                    if piso is not None and isinstance(nivel, int) and nivel > piso:
                        falha(onde, "`%s` vem de fonte nivel %s e o pior nivel aceito neste campo e %s "
                                    "(escada_de_fontes.niveis_minimos_por_campo)" % (nome, nivel, piso))
                if nome in campos_com_leitura:
                    dp = obj.get("declarada_por")
                    if dp not in origens_leitura:
                        falha(onde, "`%s` tem valor e `declarada_por` %r nao e uma das origens legitimas "
                                    "de leitura %s (secao 26.1)" % (nome, dp, sorted(origens_leitura)))

        # energia_wh: DERIVADA de V x Ah
        tv = (v.get("tensao_v") or {}).get("valor")
        ah = (v.get("amperagem_ah") or {}).get("valor")
        wh = (v.get("energia_wh") or {}).get("valor")
        if tv is not None and ah is not None:
            esperado = round(tv * ah)
            if wh is None:
                falha(onde, "tem tensao e amperagem e `energia_wh` esta null. Wh = V x Ah e identidade, "
                            "nao fonte: com os dois lados preenchidos o derivado existe (%s Wh)" % esperado)
            elif round(wh) != esperado:
                falha(onde, "`energia_wh` %r nao e V x Ah (%s x %s = %s). O campo guarda o DERIVADO; Wh "
                            "declarado em desacordo vai para divergencias[], nunca para ca, e nunca a media"
                      % (wh, tv, ah, esperado))
            elif not (v.get("energia_wh") or {}).get("derivado_de"):
                falha(onde, "`energia_wh` sem `derivado_de`. Derivado que nao se declara derivado passa a "
                            "ser lido como digitado na primeira releitura")
        elif wh is not None:
            falha(onde, "`energia_wh` tem valor (%r) sem tensao e amperagem dos dois lados. Wh copiado de "
                        "anuncio e exatamente o que o esquema proibe" % wh)

        # categoria
        if "categoria" not in v:
            falha(onde, "a chave `categoria` esta ausente")
        elif categoria_travada and v.get("categoria") is not None:
            falha(onde, "`categoria` = %r com a constante `limiares-categoria-contran-996-2023` em %r. "
                        "A 1.3 da especificacao proibe a F1 de ir ao ar com numero de portal, e gravar "
                        "categoria a mao e o anuncio escrevendo a regra"
                  % (v.get("categoria"), st_limiar))
        elif v.get("categoria") is not None and v.get("categoria") not in enum_categoria:
            falha(onde, "`categoria` %r fora do enum" % v.get("categoria"))
        elif v.get("categoria") is not None:
            # A TRAVA REAPONTADA, 06/11/2026. Com o limiar `publicavel` a trava
            # antiga ("categoria tem de ser null") desliga SOZINHA, e o campo
            # mais perigoso do banco ficaria sem portao. Nenhum portao novo
            # nasceu aqui: o mesmo portao passou de "tem de ser null" para "tem
            # de ser DERIVAVEL e CONFERIDA", porque foi o mundo que mudou.
            #
            # A tese da ilha e que o numero do anuncio nao e o que a regra le.
            # Categoria escrita a mao a partir de um watt sem rotulo e o ANUNCIO
            # ESCREVENDO A REGRA, e o erro e para o lado permissivo — manda
            # alguem para a rua sem habilitacao. Entao o validador RECALCULA:
            # ele nao acredita no campo.
            w = (v.get("potencia_nominal_w") or {}).get("valor")
            kmh = (v.get("velocidade_max_kmh") or {}).get("valor")
            acel = (v.get("acelerador") or {}).get("valor")
            esperado = _categoria_a_mao(w, kmh, acel, _limiares_lidos(const))
            if not esperado["classifica"]:
                falha(onde, "`categoria` = %r e a arvore da F1 NAO classifica este registro "
                            "(causa: %s). Os tres campos de entrada tem de estar declarados: "
                            "nominal=%r, km/h=%r, acelerador=%r"
                      % (v.get("categoria"), esperado["causa"], w, kmh, acel))
            elif esperado["categoria"] != v.get("categoria"):
                falha(onde, "`categoria` = %r e a arvore da F1 devolve %r para nominal=%r, "
                            "km/h=%r e acelerador=%r. O campo e DERIVADO: ele nao escolhe, ele "
                            "e recalculado"
                      % (v.get("categoria"), esperado["categoria"], w, kmh, acel))
        # ---------------------------------------------------------------
        # A SEGUNDA PONTA DA MESMA TRAVA, REAPONTADA EM 25/11/2026 — E ELA
        # DESLIGOU SOZINHA NO DIA 06/11, QUATRO LINHAS ABAIXO DO COMENTARIO QUE
        # NOMEIA EXATAMENTE ESSE RISCO.
        #
        # A linha era `if categoria_travada and categoria is None and not
        # motivo`. Ela cobrava o motivo SO ENQUANTO a constante estivesse
        # `pendente` — isto e, so enquanto a frase *"a constante esta pendente"*
        # fosse VERDADE. No instante em que a constante destravou, a frase ficou
        # falsa e o portao parou de olhar: o mesmo gesto fez as duas coisas.
        # Custou 19 dias com 17 de 17 registros declarando uma causa morta.
        #
        # O QUE ELA COBRA AGORA, e sao tres afirmacoes com consertos diferentes
        # (a 20.5 desta fabrica ja ensinou que portao que reprova a coisa certa
        # pelo motivo errado e o caminho mais curto para alguem ignora-lo):
        #   (a) `categoria` null SEMPRE tem motivo escrito, com constante
        #       travada ou destravada;
        #   (b) se a arvore CLASSIFICA o registro e o campo esta null, isso e
        #       AUSENCIA SILENCIOSA da recomendacao da F1 — o veiculo cabe numa
        #       categoria e nao aparece nela;
        #   (c) o motivo tem de nomear a causa que ESTE portao calcula, e nao
        #       pode afirmar status de constante que `dados/constantes.json`
        #       desmente.
        if "categoria" in v and v.get("categoria") is None:
            motivo = v.get("motivo_categoria_null")
            if not motivo:
                falha(onde, "`categoria` null sem `motivo_categoria_null`")
            w = (v.get("potencia_nominal_w") or {}).get("valor")
            kmh = (v.get("velocidade_max_kmh") or {}).get("valor")
            acel = (v.get("acelerador") or {}).get("valor")
            esperado = _categoria_a_mao(w, kmh, acel, _limiares_lidos(const))
            if esperado["classifica"]:
                falha(onde, "`categoria` esta null e a arvore da F1 CLASSIFICA este registro "
                            "como %r (nominal=%r, km/h=%r, acelerador=%r). Isto e ausencia "
                            "silenciosa: o veiculo cabe numa categoria e nao aparece nela. O "
                            "campo e DERIVADO — quem o escreve e ferramentas/derivar-banco.py"
                      % (esperado["categoria"], w, kmh, acel))
            elif motivo and ("`%s`" % esperado["causa"]) not in motivo:
                falha(onde, "`motivo_categoria_null` nao nomeia a causa que a arvore devolve "
                            "hoje (`%s`). Motivo que fala de outra causa e causa vencida lida "
                            "como fato — reescreva com ferramentas/derivar-banco.py"
                      % esperado["causa"])
            if motivo:
                for cid, afirmado, vivo in _status_vencidos_no_texto(motivo, const):
                    falha(onde, "`motivo_categoria_null` afirma que a constante `%s` esta "
                                "`%s`, e o status dela em dados/constantes.json e `%s`"
                          % (cid, afirmado, vivo))
        elif v.get("categoria") is not None and v.get("motivo_categoria_null"):
            falha(onde, "`categoria` = %r COM `motivo_categoria_null` de pe. Motivo de null ao "
                        "lado de categoria preenchida e a mesma frase valendo para dois mundos: "
                        "um deles esta vencido e nao se sabe qual" % v.get("categoria"))

        # estado
        if v.get("status") not in enum_status:
            falha(onde, "`status` %r fora do enum" % v.get("status"))
        if not v.get("motivo_do_status"):
            falha(onde, "`motivo_do_status` vazio — ele e escrito inclusive em `publicavel`")
        if v.get("status") == "excluido_do_banco" and not v.get("excluido_do_banco_por_que"):
            falha(onde, "`excluido_do_banco` sem `excluido_do_banco_por_que`. Recusa que nao se escreve e "
                        "recusa que a proxima coleta repete")

        # conteudo
        for lista in ("divergencias", "afirmacao_do_vendedor", "alteracao_pos_compra", "cotacoes"):
            if not isinstance(v.get(lista), list):
                falha(onde, "`%s` nao e lista. Lista vazia e AFIRMACAO; chave ausente e silencio" % lista)
        for d in v.get("divergencias") or []:
            if not d.get("resolucao"):
                falha(onde, "divergencia em `%s` sem `resolucao` escrita. Divergencia sem resolucao e a "
                            "ilha empurrando a duvida para o visitante" % d.get("campo"))
        for c in v.get("cotacoes") or []:
            if not c.get("data_leitura"):
                falha(onde, "cotacao sem `data_leitura`. Preco sem a data da leitura e proibido")
            if not isinstance(c.get("valor_brl"), (int, float)):
                falha(onde, "cotacao com `valor_brl` %r" % c.get("valor_brl"))
            if c.get("fonte") not in fontes:
                falha(onde, "cotacao aponta a fonte %r, que nao esta em fontes{}" % c.get("fonte"))

        # afiliado e os derivados da escada de compra
        af = v.get("afiliado") or {}
        for ch in ("programa", "degrau", "url", "url_produto", "url_busca", "url_busca_produto",
                   "encurtamento_tentado_em"):
            if ch not in af:
                falha(onde, "`afiliado.%s` ausente" % ch)
        piso = bool(af.get("url_busca")) and bool(af.get("url_busca_produto"))
        # ITEM 4 DO DESPACHO DE 04/11/2026 — O `intestavel` E DECLARADO, E ESTE
        # PORTAO RECALCULA. Ate hoje esta linha era a UNICA existencia do
        # conceito: uma variavel local, viva por 20 linhas, e o campo nao existia
        # em registro nenhum. A 25.9 (item 2) manda o contrario com todas as
        # letras — campo declarado em todo registro, "pela mesma razao do
        # `intestavel`" —, e sem a chave a ronda que mede "0 intestavel" mede a
        # AUSENCIA DELA. Quem escreve e `derivar-banco.py`; aqui se RECALCULA e
        # reprova divergencia, como ja e feito com `energia_wh`: duas metades que
        # existem para discordar.
        intestavel = bool(af.get("url")) and not af.get("url_produto")
        if "intestavel" not in af:
            falha(onde, "`afiliado.intestavel` AUSENTE. Chave ausente nao declara nada (25.9), e "
                        "campo ausente que se comporta como o valor certo espera o dia em que o "
                        "valor certo muda. Quem o escreve e `derivar-banco.py`")
        elif bool(af.get("intestavel")) != intestavel:
            falha(onde, "`afiliado.intestavel` declarado %r e a regra da 25.4-b diz %r "
                        "(url=%s, url_produto=%s). O espelho envelheceu: rode `derivar-banco.py`"
                        % (af.get("intestavel"), intestavel,
                           "S" if af.get("url") else "-",
                           "S" if af.get("url_produto") else "-"))
        elif intestavel and not (af.get("motivo_sem_url_produto") or "").strip():
            falha(onde, "`intestavel: true` sem `motivo_sem_url_produto`. Intestavel sem motivo "
                        "escrito manda a execucao seguinte adivinhar a causa (25.4-b.3)")
        v["_piso"] = piso
        if af.get("url") and af.get("url_produto") and not af.get("par_colhido_em"):
            falha(onde, "tem `url` e `url_produto` e nao tem `par_colhido_em`. Os dois vem da MESMA oferta "
                        "na MESMA chamada, ou nenhum entra (25.4-b.1)")
        if af.get("degrau") == 4 and af.get("url"):
            falha(onde, "degrau 4 com `url` preenchida. No degrau 4 a busca sobe e vira o botao pela "
                        "escada da casca, nao pela ficha")
        if af.get("degrau") in (1, 2, 3) and af.get("url") and not af.get("url_produto"):
            falha(onde, "degrau %s com `url` e sem `url_produto`: link cuja saude e desconhecida e "
                        "permanecera desconhecida (25.4-b)" % af.get("degrau"))
        for mot in ("motivo_sem_url_produto", "motivo_sem_url_busca"):
            texto = af.get(mot)
            if texto and "||" not in texto:
                falha(onde, "`afiliado.%s` nao separa CAUSA de ULTIMA TENTATIVA pelo marcador `||`. "
                            "Motivo velho manda a execucao seguinte nem tentar (25.4-b.3)" % mot)
        if v.get("status") == "publicavel":
            if not piso:
                falha(onde, "`publicavel` sem piso de compra (`url_busca` e `url_busca_produto`). "
                            "Nao existe item publicavel sem piso (25.2)")
            if not af.get("encurtamento_tentado_em"):
                falha(onde, "`publicavel` sem `encurtamento_tentado_em`. AUSENTE e diferente de "
                            "tentado-e-falhou, e essa distincao e a regra inteira (25.2-b)")
            if intestavel and af.get("degrau") != 4:
                falha(onde, "`publicavel` e intestavel fora do degrau 4")

        if "imagem" not in v:
            falha(onde, "a chave `imagem` esta ausente. Imagem ausente nao elimina o registro, mas a "
                        "chave e declarada")

    # ---- 4. prestacao de contas: os grupos tem de ser EXAUSTIVOS e EXCLUSIVOS
    for nome, fn in (("F1", grupos_f1), ("F2", grupos_f2), ("F3", grupos_f3)):
        for v in regs:
            g = fn(v)
            if len(g) != 1:
                falha("prestacao de contas %s / %s" % (nome, v.get("id")),
                      "caiu em %d grupos (%s). A secao 7 exige que todo item seja nomeado EXATAMENTE "
                      "uma vez" % (len(g), g))

    # ---- 5. PECA
    vistos = set()
    for p in dados["pecas"].get("registros", []):
        onde = "peca %s" % p.get("id")
        if not _slug(p.get("id")):
            falha(onde, "`id` nao e slug")
        if p.get("id") in vistos:
            falha(onde, "`id` repetido")
        vistos.add(p.get("id"))
        if p.get("tipo") not in enum_tipo_peca:
            falha(onde, "`tipo` %r fora do vocabulario da ilha %s" % (p.get("tipo"), sorted(enum_tipo_peca)))
        if not p.get("titulo_colhido"):
            falha(onde, "`titulo_colhido` vazio")
        if p.get("status") not in enum_status:
            falha(onde, "`status` %r fora do enum" % p.get("status"))
        if not p.get("motivo_do_status"):
            falha(onde, "`motivo_do_status` vazio")
        comp = p.get("compatibilidade")
        if not isinstance(comp, dict):
            falha(onde, "sem `compatibilidade{}`")
        else:
            chave = comp.get("chave")
            esperada = chave_por_tipo_peca.get(p.get("tipo"), "")
            if chave is None and not comp.get("motivo"):
                falha(onde, "`compatibilidade.chave` null sem `motivo`. Compatibilidade nao se deduz, e "
                            "a ausencia dela e dado")
            if chave and chave != "nenhuma":
                if comp.get("valor") in (None, ""):
                    falha(onde, "`compatibilidade.chave` = %r e `valor` vazio" % chave)
                if comp.get("declarada_por") not in origens_leitura:
                    falha(onde, "compatibilidade declarada por %r, fora das origens legitimas de leitura"
                          % comp.get("declarada_por"))
                if comp.get("declarado_como") in (None, ""):
                    falha(onde, "compatibilidade com valor e sem `declarado_como` literal")
            if chave == "nenhuma" and "nenhuma" not in str(esperada):
                falha(onde, "`chave: nenhuma` num tipo cuja chave de encaixe no esquema e %r" % esperada)
        for c in p.get("cotacoes") or []:
            if not c.get("data_leitura"):
                falha(onde, "cotacao sem `data_leitura`")

    # ---- 6. MUNICIPIO
    enum_mun = set(esq["entidades"]["MUNICIPIO"]["campos"]["status"]["valores"])
    for m in dados["municipios"].get("registros", []):
        onde = "municipio %s" % m.get("id")
        if not _slug(m.get("id")):
            falha(onde, "`id` nao e slug")
        if m.get("status") not in enum_mun:
            falha(onde, "`status` %r fora do enum" % m.get("status"))
        if not m.get("motivo_do_status"):
            falha(onde, "`motivo_do_status` vazio")
        fontes = m.get("fontes") or {}
        if not fontes:
            falha(onde, "sem `fontes{}`")
        if m.get("status") == "publicavel":
            niveis = [f.get("nivel") for f in fontes.values()]
            if not any(isinstance(n, int) and n <= 3 for n in niveis):
                falha(onde, "`publicavel` sem fonte de nivel 3 ou melhor (ato lido no dominio .gov.br do "
                            "municipio). Materia sobre o ato nao e o ato")
        if m.get("limite_velocidade_kmh") is None and m.get("limite_potencia_w") is None \
           and m.get("status") == "publicavel":
            falha(onde, "`publicavel` sem nenhum dos dois limites. Municipio sem limite nao e camada 2")

    # ---- 6-b. A VITRINE: OS LINKS QUE A ILHA SERVE E QUE NAO MORAM NO BANCO
    #
    # As paginas da secao 30 servem oferta colhida por CONSULTA, nao registro de
    # banco. A 25.2 (piso) e a 25.4-b (par testavel) nao falam de arquivo: falam
    # de item publicado. Entao a mesma regua desce aqui.
    vitrine = dados.get("vitrine") or {}
    itens_da_vitrine = []
    for pagina in vitrine.get("paginas", []):
        for item in pagina.get("linhas", []):
            itens_da_vitrine.append((pagina.get("slug") or pagina.get("id"), item))

    for slug, it in itens_da_vitrine:
        onde = "vitrine / %s / %s" % (slug, str(it.get("item_id") or it.get("nome"))[:40])
        tem_url = bool(it.get("url"))
        # INTESTAVEL e o MESMO derivado do banco: tem link de ficha e nao tem a
        # ficha crua com que se pergunta a loja se o anuncio vive (25.4-b).
        intestavel = tem_url and not it.get("url_produto")
        piso = bool(it.get("url_busca")) and bool(it.get("url_busca_produto"))
        if intestavel:
            falha(onde, "serve `url` de ficha e nao tem `url_produto`: link cuja saude e desconhecida "
                        "e permanecera desconhecida (25.4-b). O par vem da MESMA chamada da API em "
                        "dados/anuncios-por-consulta.json — se ele nao chegou aqui, quem nao o "
                        "carregou foi o gerador da vitrine")
        if tem_url and not piso:
            falha(onde, "serve link de ficha e nao tem piso de compra (`url_busca` e "
                        "`url_busca_produto`). Ficha apodrece; quando esta morrer o cartao fica sem "
                        "saida de compra (25.2)")
        if it.get("url_produto") and not it.get("par_colhido_em"):
            falha(onde, "tem `url` e `url_produto` e nao diz QUANDO o par foi colhido. Os dois vem da "
                        "MESMA oferta na MESMA chamada, ou nenhum entra (25.4-b.1)")
        if it.get("url_produto"):
            # A ficha crua se reconfere a partir do par shop_id/item_id: URL de
            # ficha digitada a mao e o que esta regua existe para impedir.
            for campo in ("shop_id", "item_id"):
                if not it.get(campo):
                    falha(onde, "tem `url_produto` e nao tem `%s`. Sem o par a ficha nao se "
                                "reconfere e o teste de vida da 25.4 nao tem com o que perguntar"
                                % campo)
            if it.get("shop_id") and it.get("item_id"):
                esperada = "https://shopee.com.br/product/%s/%s" % (it["shop_id"], it["item_id"])
                if it["url_produto"] != esperada:
                    falha(onde, "`url_produto` nao e a URL que shop_id/item_id produzem (%s). URL "
                                "digitada a mao e o que esta regua existe para impedir" % esperada)
        if it.get("url_busca") and not str(it["url_busca"]).startswith("https://s.shopee.com.br/"):
            falha(onde, "`url_busca` nao e link encurtado da Shopee: %r. A 25.2-b nao aceita piso "
                        "sem encurtamento tentado" % it["url_busca"])
        it["_piso"] = piso
        it["_intestavel"] = intestavel

    # ---- 7. contagem, SAINDO DO BANCO e nunca digitada
    pub = [v for v in regs if v.get("status") == "publicavel"]
    cont["veiculos"] = len(regs)
    cont["veiculos_publicaveis"] = len(pub)
    cont["veiculos_excluidos"] = sum(1 for v in regs if v.get("status") == "excluido_do_banco")
    cont["veiculos_com_piso_de_compra"] = sum(1 for v in regs if v.get("_piso"))
    cont["veiculos_com_nominal_declarado"] = sum(
        1 for v in regs if (v.get("potencia_nominal_w") or {}).get("valor") is not None)
    cont["veiculos_com_watt_sem_rotulo"] = sum(
        1 for v in regs if (v.get("potencia_declarada_sem_rotulo_w") or {}).get("valor") is not None)
    cont["veiculos_com_wh_derivado"] = sum(
        1 for v in regs if (v.get("energia_wh") or {}).get("valor") is not None)
    cont["veiculos_com_carga_max"] = sum(
        1 for v in regs if (v.get("carga_max_kg") or {}).get("valor") is not None)
    cont["veiculos_com_categoria"] = sum(1 for v in regs if v.get("categoria") is not None)
    cont["veiculos_publicaveis_com_tensao_e_amperagem"] = sum(
        1 for v in pub if (v.get("tensao_v") or {}).get("valor") is not None
        and (v.get("amperagem_ah") or {}).get("valor") is not None)
    cont["veiculos_publicaveis_com_carga_max"] = sum(
        1 for v in pub if (v.get("carga_max_kg") or {}).get("valor") is not None)
    # A VITRINE CONTADA AO LADO DO BANCO, e NUNCA somada dentro dele: as duas
    # origens respondem a mesma regua e tem causas diferentes quando falham.
    cont["vitrine_itens_servidos"] = len(itens_da_vitrine)
    cont["vitrine_com_piso_de_compra"] = sum(1 for _, it in itens_da_vitrine if it.get("_piso"))
    cont["vitrine_intestaveis"] = sum(1 for _, it in itens_da_vitrine if it.get("_intestavel"))
    cont["itens_servidos_intestaveis_em_toda_a_ilha"] = (
        cont["vitrine_intestaveis"]
        + sum(1 for v in regs if v.get("status") == "publicavel"
              and (v.get("afiliado") or {}).get("url")
              and not (v.get("afiliado") or {}).get("url_produto")))
    cont["pecas"] = len(dados["pecas"].get("registros", []))
    cont["municipios"] = len(dados["municipios"].get("registros", []))
    cont["municipios_publicaveis"] = sum(
        1 for m in dados["municipios"].get("registros", []) if m.get("status") == "publicavel")

    # ---- 7b. O TESTE DE VIDA DA 25.4 POR ANUNCIO PUBLICADO (item 3 do despacho
    #          de 07/12/2026). A 25.4 manda a ronda conferir os links publicados,
    #          *"os que a ferramenta mais recomenda e os que nunca foram
    #          testados"* — e a segunda metade dessa ordem nao era consultavel:
    #          nada no repositorio dizia quem ja tinha sido lido. Com o campo
    #          existindo, este portao cobra as tres coisas que a AUSENCIA nao pode
    #          virar: (a) ausencia nao e `vivo`, e sai como divida NOMEADA e
    #          contada; (b) campo pela metade e FALHA, porque data sem veredito e
    #          veredito sem data sao meia medicao com cara de medicao; e (c)
    #          veredito de MORTE num anuncio que ainda SERVE e defeito no ar — e
    #          exatamente o `23399661765` de 04/12, que serviu com botao ativo.
    VEREDITOS_DE_VIDA = ("vivo", "esgotado", "nao_existe", "nao_listado", "sem_veredito_captcha")
    VEREDITOS_DE_MORTE = ("esgotado", "nao_existe", "nao_listado")
    DATA_DE_VIDA = re.compile(r"^\d{4}-\d{2}-\d{2}$")
    publicados = sem_leitura = com_veredito = 0
    por_veredito = {}
    for consulta in dados["anuncios"].get("consultas", []):
        for a in consulta.get("anuncios", []):
            if not a.get("serve"):
                continue
            publicados += 1
            onde = "anuncio / %s / %s" % (consulta.get("id"), a.get("item_id"))
            lida = a.get("vida_lida_em")
            vered = a.get("vida_veredito")
            if lida is None and vered is None:
                sem_leitura += 1
                continue
            if lida is None or vered is None:
                falha(onde, "o teste de vida da 25.4 esta PELA METADE: vida_lida_em=%r e "
                            "vida_veredito=%r. Data sem veredito e veredito sem data sao meia "
                            "medicao com cara de medicao — quem grava os dois e "
                            "ferramentas/aplicar-vida-de-anuncio.py" % (lida, vered))
                continue
            if not DATA_DE_VIDA.match(str(lida)):
                falha(onde, "`vida_lida_em` nao e AAAA-MM-DD: %r" % (lida,))
            if vered not in VEREDITOS_DE_VIDA:
                falha(onde, "`vida_veredito` %r nao e um dos cinco da 25.4: %s"
                            % (vered, ", ".join(VEREDITOS_DE_VIDA)))
                continue
            if vered in VEREDITOS_DE_MORTE:
                falha(onde, "a ronda leu %r em %s e o anuncio continua com `serve: true`, logo "
                            "continua no ar com botao ativo. Veredito de morte e MOTIVO de "
                            "aposentadoria, e quem aposenta (recontando a faixa e a mediana da "
                            "pagina) e ferramentas/aplicar-aposentadoria-de-anuncio.py"
                            % (vered, lida))
            por_veredito[vered] = por_veredito.get(vered, 0) + 1
            if vered not in ("sem_veredito_captcha",):
                com_veredito += 1
    cont["anuncios_publicados"] = publicados
    cont["anuncios_com_veredito_de_vida"] = com_veredito
    cont["anuncios_sem_teste_de_vida"] = publicados - com_veredito
    cont["anuncios_por_veredito_de_vida"] = por_veredito

    # ---- 8. avisos: o banco esta certo e incompleto, e o numero e registro, nao aprovacao
    if cont["anuncios_sem_teste_de_vida"]:
        avisos.append(
            "%d de %d anuncios PUBLICADOS estao sem veredito de teste de vida da 25.4 "
            "(`vida_lida_em`/`vida_veredito` ausentes, ou a leitura fechou em CAPTCHA). "
            "ISTO E DIVIDA NOMEADA E NAO APROVACAO: campo ausente aqui NAO significa `vivo`, "
            "significa que ninguem perguntou a loja. A fila na ordem da 25.4 sai de um comando "
            "— `python3 ferramentas/aplicar-vida-de-anuncio.py --pendentes` —, quem mede e a "
            "ronda no navegador (25.11) e quem aplica e a Fundacao, pela "
            "`aplicar-vida-de-anuncio.py`."
            % (cont["anuncios_sem_teste_de_vida"], cont["anuncios_publicados"]))
    if cont["veiculos_publicaveis"] == 0:
        avisos.append("ZERO veiculo publicavel, e a prestacao de contas das tres ferramentas e portanto "
                      "VERDADEIRA POR VACUIDADE. Isto e REGISTRO e nao aprovacao: a regra da secao 7 so "
                      "sera exercitada quando o primeiro registro ganhar piso de compra. A causa do zero "
                      "esta em cada `motivo_do_status`, e e uma so: ninguem tem saida de compra ainda.")
    if cont["veiculos_publicaveis"] and not (cont["veiculos_publicaveis_com_tensao_e_amperagem"]
                                             or cont["veiculos_publicaveis_com_carga_max"]):
        avisos.append(
            "O PISO E O DADO TECNICO CAIRAM EM REGISTROS DIFERENTES, E A INTERSECAO E VAZIA: dos %d "
            "veiculos publicaveis, ZERO declara tensao+amperagem (entrada da F2) e ZERO declara carga "
            "maxima (entrada da F3), enquanto %d registro(s) com Wh derivado e %d com carga maxima estao "
            "entre os que NAO tem saida de compra. Nao e coincidencia e nao se conserta com mais link: o "
            "anuncio que nomeia MARCA e MODELO e achavel na loja e nao publica ficha; o que publica 60 V "
            "20 Ah ou 120 kg empacota tres nomes no titulo e nao e achavel por nome nenhum. CONSEQUENCIA "
            "PARA QUEM FOR CONSTRUIR A CASCA: o bloco de compra da 32.1 pede o produto QUE A FERRAMENTA "
            "ESCOLHEU, e hoje nenhuma das tres escolhe um publicavel. O que destrava nao e piso: e o "
            "casamento do registro com a oferta (degraus 1 a 3 da 25.1), que traz a ficha e, com ela, o "
            "campo tecnico."
            % (cont["veiculos_publicaveis"], cont["veiculos_com_wh_derivado"],
               cont["veiculos_com_carga_max"]))
    if cont["veiculos_com_nominal_declarado"] == 0:
        avisos.append("ZERO veiculo com `potencia_nominal_w` declarada, contra %d com um watt SEM ROTULO. "
                      "Nao e lacuna de coleta: e a medicao da tese da ilha. Enquanto for zero, a F1 nao "
                      "tem candidato nenhum na vitrine, nem com os limiares na mao."
                      % cont["veiculos_com_watt_sem_rotulo"])
    if cont["municipios_publicaveis"] == 0:
        avisos.append("ZERO municipio publicavel: a camada 2 da F1 tem HOJE duas saidas iguais em vez de "
                      "tres (1.1 da especificacao).")
    if st_limiar != "publicavel":
        avisos.append("`limiares-categoria-contran-996-2023` em %r: `categoria` e null em todo registro "
                      "por forca do esquema, e a F1 nao vai ao ar." % st_limiar)
    return falhas, avisos, cont


def main():
    raiz = Path(__file__).resolve().parent.parent
    dados = carregar(raiz)
    falhas, avisos, cont = validar(dados)
    if "--json" in sys.argv:
        print(json.dumps({"falhas": falhas, "avisos": avisos, "contagem": cont},
                         ensure_ascii=False, indent=1))
        return 1 if falhas else 0
    print("VALIDADOR DO BANCO — RODAMETRIA (esquema versao %s)" % dados["esquema"]["versao_esquema"])
    print("")
    for k in sorted(cont):
        print("  %-34s %s" % (k, cont[k]))
    print("")
    for a in avisos:
        print("AVISO: %s" % a)
    if avisos:
        print("")
    for f in falhas:
        print("FALHA %s" % f)
    print("")
    print("%d falha(s)." % len(falhas))
    print("APROVADO" if not falhas else "REPROVADO")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
