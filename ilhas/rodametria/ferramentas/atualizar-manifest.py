#!/usr/bin/env python3
"""
ATUALIZA O manifest.json DESTA ILHA — e IMPRIME CADA TROCA QUE FAZ.

Por que imprimir: a secao 8 do ARQUIPELAGO.md registra a cicatriz da Aquametria
de 11/09/2026, em que "a ferramenta que atualiza o manifest so recalculava
sha256: o `titulo` NUNCA era reespelhado", e o resultado foi o corpo de nove
paginas trocando no ar e os nove titulos nao. A regra que saiu de la e literal:
"a ferramenta que espelha um campo de uma fonte para outra imprime cada troca
que fez, senao o espelho envelhece calado".

A REVISAO SOBE SOZINHA quando alguma troca acontece, e nunca e digitada: revisao
digitada e a familia do numero de tela digitado. E DESDE 04/11/2026 O
`atualizado_em` SOBE COM ELA, no mesmo gesto — ver a secao do `atualizado_em`
mais abaixo.

TRES CAMPOS SAO ESPELHADOS, E O TERCEIRO NASCEU EM 23/11/2026
============================================================

  `sha256` — o conteudo do arquivo. Diz se o BYTE mudou.
  `versao` — a constante `*_VERSAO` que o proprio snippet define. Diz QUAL
             VERSAO aquele byte se declara ser.
  `mudou_em` — O DIA EM QUE AQUELE `sha256` MUDOU. Diz QUANDO aquele byte
             passou a ser este. Os dois primeiros respondem "o que e"; este
             responde "desde quando", e e a unica pergunta das tres que o
             manifest nao sabia responder.

O `mudou_em` — A TERCEIRA FONTE DA DATA DE UMA PAGINA (23/11/2026)
=================================================================

O pedido vem da segunda metade do item 2 do despacho da ronda de 23/11/2026, e
a frase dele e literal: *"o portao de ar cobrando, por URL, que ela nao seja
mais antiga que a revisao do `manifest.json` que a desembarcou"*. A execucao da
tarde daquele dia fechou a primeira metade — a data de uma pagina e a MAIS
RECENTE entre as datas de tudo de que ela e feita — e escreveu, pela 18.3, por
que a segunda nao cabia: **a data em que uma pagina muda quando o CODIGO dela
muda nao existia em lugar nenhum.** O manifest tinha UM `atualizado_em` para a
revisao INTEIRA, e revisao inteira nao distingue a pagina que mudou da que nao
mudou: com ela, ou todas as 11 paginas se dizem modificadas a cada desembarque,
ou nenhuma.

Este campo e essa data, e ela e DERIVADA e nunca digitada: `mudou_em` recebe a
data de HOJE no mesmo gesto em que o `sha256` daquele item troca. Byte igual,
data parada; byte novo, data de hoje. Nao ha caminho para ela subir sozinha.

**A SEMEADURA DO PRIMEIRO DIA SAI DO GIT, E O QUE O GIT NAO SOUBER FICA `null`.**
Item sem o campo (todos, no dia em que ele nasceu) e semeado com a data do
ULTIMO COMMIT QUE TOCOU AQUELE ARQUIVO. Em clone RASO — e a 1.1 do contrato
avisa que esta nuvem clona raso — o git pode nao ter esse commit, e nesse caso o
campo nasce `null` e esta ferramenta DIZ que nao pudo semear. **E a resposta que
cai no commit de FRONTEIRA do clone tambem e `null`**, por um motivo medido na
propria passada que escreveu este campo: no clone raso a fronteira e tratada
como commit sem pais, entao TODO arquivo nao tocado na janela aparece como
adicionado ali. A primeira rodada desta ferramenta gravou `2026-11-19` em NOVE
arquivos de dado que nao mudaram naquele dia — era o commit de fronteira
respondendo no lugar da historia. Ver `fronteiras_do_clone_raso()`. `null` nao e "nao
mudou nunca": e "nao sabido", e quem le trata os dois diferente. Inventar a data
de hoje para um arquivo que nao mudou hoje seria publicar frescor falso, que e
exatamente a mentira que o `dateModified` pode contar.

O `versao` existe porque em 30/10/2026 esta ilha mediu o seguinte, e esta
escrito no REGISTRO.md daquele dia: o comentario da vitrine afirmava que
"`atualizar-manifest.py` casa esta constante com o campo `versao` do manifest"
e **nao casava, e nunca casou** — a palavra `versao` nao aparecia uma vez nesta
ferramenta e os itens de `snippets` nao tinham o campo. `RODAMETRIA_PRODUTO_VERSAO`
e `RODAMETRIA_F2_VERSAO` eram **lidas por ninguem**; so a da casca era viva,
porque e o gatilho de reinstalacao dela. Naquela passada o que saiu foi a frase
que prometia um portao inexistente, e o campo ficou pre-registrado como bloco,
porque mexer no manifest e mexer no CONTRATO DO SYNC — o unico canal desta ilha.

E a licao que o campo carrega e a da 32.5-d: **comentario que declara um
mecanismo parece conferido e nao mede nada.** Subir uma constante que ninguem le
e rastro, nao mecanismo. A partir deste campo, subi-la sem reespelhar REPROVA.

POR QUE A CONSTANTE E ACHADA NO ARQUIVO E NUNCA DERIVADA DO `id`
================================================================

Seria natural escrever `id.upper().replace('-', '_') + '_VERSAO'` e ler
`rodametria-institucional` como `RODAMETRIA_INSTITUCIONAL_VERSAO`. **Esse
constante nao existe:** o arquivo define `RODAMETRIA_INST_VERSAO`, abreviado.
Convencao derivada de cabeca acerta em tres dos quatro snippets desta ilha e
erra no quarto — e erraria CALADA, porque "constante ausente" pareceria "snippet
sem versao". Entao a ferramenta PERGUNTA AO ARQUIVO quem ele define, e:

  - zero `define( '..._VERSAO', '...' )` no snippet  -> DENUNCIA e sai 1;
  - mais de um                                       -> DENUNCIA e sai 1.

Nunca escolhe. Espelho que adivinha a fonte nao e espelho. E a ferramenta
IMPRIME o nome da constante que leu, para o espelho ser auditavel sem abrir o
PHP — mesma razao de imprimir a troca.

O `atualizado_em` — ITEM 5 DO DESPACHO DA RONDA DE 04/11/2026
===========================================================

O defeito medido: `manifest.json` dizia `atualizado_em: 2026-11-02` na revisao
**40**, publicada em 04/11. A revisao batia (`/status` em 40, manifest em 40); a
data ao lado dela era de dois dias antes. A secao 3 manda incrementar a revisao
**e** atualizar o `atualizado_em` no mesmo commit, e a execucao daquela manha
subiu a revisao deixando a data velha — porque a data era DIGITADA A MAO e a
revisao nao.

A regra aqui e a mesma da revisao: **data que sobe sozinha nao esquece.** Quando
esta ferramenta troca qualquer coisa, ela escreve `atualizado_em` com a data de
HOJE, lida do relogio na mesma passada, e IMPRIME a troca como imprime as outras.

E O `--conferir` NAO EXIGE "HOJE", de proposito: manifest em dia hoje continua em
dia amanha, e portao que reprova manifest certo e o caminho mais curto para
alguem ignora-lo (a licao da 20.5). O que ele exige e que o `atualizado_em` bata
com a data do **ultimo commit que tocou o manifest** — que e a frase do despacho
("igual a data do commit que subiu a revisao corrente"). Em clone RASO desta
nuvem o git pode nao ter esse commit; nesse caso o portao DIZ que nao pudo
conferir, em vez de aprovar com cara de completo (a licao do `git log` raso da
1.1).

Somente `snippets` tem versao: `conteudo` e `dados` sao arquivo de dado, nao
tem codigo e nao se declaram versao nenhuma. O `mudou_em`, ao contrario, e de
TODO item: a pergunta "desde quando este byte e este" cabe em dado tanto quanto
em codigo.

O `renderiza` — QUAL ITEM RENDERIZA QUAL PAGINA (23/11/2026)
============================================================

Esta ferramenta NAO escreve o `renderiza` dos snippets: ele e declaracao humana,
e quem a confere e `ferramentas/teste-datas-de-codigo.py`, que casa a uniao das
declaracoes com os slugs que a ilha serve de verdade. O que esta ferramenta faz
e DENUNCIAR snippet sem o campo — porque sem ele o portao de ar nao sabe o que
comparar, que e a alinea (b) do pedido do despacho.

    python3 ferramentas/atualizar-manifest.py            # escreve
    python3 ferramentas/atualizar-manifest.py --conferir  # nao escreve; falha se divergir
"""

import collections
import datetime
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
ILHA = os.path.dirname(AQUI)
MANIFEST = os.path.join(ILHA, "manifest.json")
ESTADO_MD = os.path.join(ILHA, "ESTADO.md")


def _modulo(caminho, nome_modulo):
    """Importa um arquivo desta ilha PELO CAMINHO. A guarda da 20.7: o nome
    publico so recebe o modulo DEPOIS do `exec_module`, senao import quebrado vira
    `AttributeError` calado (item 2 do despacho de 11/12/2026)."""
    spec = importlib.util.spec_from_file_location(nome_modulo, caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


FATIAS = None
FATIAS_AUSENTE = None
try:
    FATIAS = _modulo(os.path.join(ILHA, "regras", "fatias_de_codigo.py"),
                     "fatias_de_codigo")
except Exception as e:                                    # noqa: BLE001
    FATIAS_AUSENTE = "%s: %s" % (type(e).__name__, e)

# ---------------------------------------------------------------------------
# O QUINTO CAMPO ESPELHADO: `partes` — a data do codigo POR FATIA (18/12/2026)
# ---------------------------------------------------------------------------
# A MEDICAO QUE PAGOU ISTO esta no despacho NORMAL de 17/12/2026 e no cabecalho
# de `regras/fatias_de_codigo.py`: o `mudou_em` acima e por ARQUIVO, e em
# 17/12 uma mudanca inteiramente da home moveu a data de 7 paginas — SEIS delas
# sem um byte de codigo alterado. `partes` e o mesmo campo um grao abaixo:
#
#   "partes": {
#     "compartilhado": { "codigo_sha256": "...", "mudou_em": "2026-12-08" },
#     "inicio":        { "codigo_sha256": "...", "mudou_em": "2026-12-17" }
#   }
#
# TRES SEMANTICAS, e elas nao se misturam:
#   `sha256`               os BYTES do arquivo — o contrato do Sync, intocado.
#   `mudou_em`             o dia em que os BYTES mudaram.
#   `partes[*].mudou_em`   o dia em que o CODIGO daquela parte mudou — comentario
#                          fora, valor de `*_VERSAO` fora. Sempre <= `mudou_em`,
#                          e o portao cobra essa desigualdade.
#
# A SEMEADURA DO PRIMEIRO DIA: o `compartilhado` sai da ARQUEOLOGIA do git
# (`datar_partes_no_historico`), que recorta as fatias de hoje das versoes
# antigas pelas ancoras e acha o commit em que o codigo compartilhado deixou de
# ser o de hoje. Fatia nova e semeada com o `mudou_em` do ARQUIVO, que e limite
# superior: a fatia nao pode ter mudado depois do arquivo que a contem.
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# O DIA EM QUE UMA MARCA NASCE: A PARTICAO MUDA E O CODIGO NAO (30/12/2026)
# ---------------------------------------------------------------------------
# O DEFEITO QUE ISTO TIRA DO AR, e ele quase saiu publicado hoje. Marcar uma
# fatia nova tira codigo do balde `compartilhado` e o poe num balde proprio:
# **o `codigo_sha256` do compartilhado muda sem que uma linha de codigo tenha
# mudado.** A regra de cima dizia, para toda parte conhecida cujo sha trocou,
# `mudou_em = hoje()` — e com isso o conserto que tira a mentira do ar a
# publicaria uma ultima vez, nas 12 de 12 paginas, no proprio dia do conserto.
#
# POR QUE ISSO NAO APARECEU EM 18/12, quando a fatia `inicio` nasceu: naquele dia
# `partes` NAO EXISTIA ainda, entao TODA parte era nova e TODA parte passou pela
# arqueologia (que e quem recorta as fatias de hoje das versoes antigas). Hoje
# `partes` existe, e o caminho do `elif nome in velhas` e que pega o compartilhado.
#
# A REGRA, e ela e uma pergunta so, respondida sem palpite: **o CODIGO do arquivo
# inteiro mudou em relacao ao que esta no `HEAD`?** Comentario fora e `*_VERSAO`
# fora, pela mesma `codigo_que_desenha()` que produz os shas das partes. Se nao
# mudou, nenhuma parte mudou hoje e o que mudou foi so a PARTICAO — entao cada
# parte volta a ser datada pela arqueologia, que e a medicao. Se mudou, vale a
# regra de sempre.
#
# O ERRO QUE ESTA REGRA PODE COMETER VAI DITO, e ele e do lado seguro: quem marcar
# uma fatia **e** mexer no codigo no MESMO commit cai no `hoje()`, que e data mais
# NOVA que a verdade. A 20.15 e explicita sobre qual das duas pontas custa caro —
# publicar data VELHA numa pagina que mudou —, e esta cai na outra.
# ---------------------------------------------------------------------------

def codigo_do_arquivo_mudou_desde_o_head(caminho, rel_do_repo):
    """(mudou, como). `mudou` e None quando NAO SE SABE, e None nunca vira `nao`."""
    if FATIAS is None:
        return None, "o modulo das fatias nao carregou, entao o codigo nao pode ser lido"
    p = subprocess.run(["git", "show", "HEAD:%s" % rel_do_repo],
                       capture_output=True, text=True, cwd=ILHA)
    if p.returncode != 0:
        return None, ("o `git show HEAD:%s` falhou (%s) — arquivo novo ou clone sem a "
                      "versao" % (rel_do_repo, (p.stderr or "").strip()[:80]))
    with open(caminho, encoding="utf-8") as f:
        hoje_txt = f.read()
    a, pa = FATIAS.codigo_que_desenha(p.stdout)
    b, pb = FATIAS.codigo_que_desenha(hoje_txt)
    if pa or pb:
        return None, "o codigo nao pudo ser normalizado: %s" % (pa or pb)
    if a == b:
        return False, ("o CODIGO do arquivo e identico ao do HEAD (comentario e "
                       "`*_VERSAO` fora): o que mudou hoje foi a PARTICAO, nao o codigo")
    return True, "o CODIGO do arquivo mudou em relacao ao HEAD"


# ---------------------------------------------------------------------------
# O QUARTO CAMPO ESPELHADO: `estado` — item 4 do despacho da ronda de 09/12/2026
# ---------------------------------------------------------------------------
# A MEDICAO QUE PAGOU ISTO. A ronda de 09/12 leu os quatro `manifest.json` do
# Arquipelago contra o campo que a **secao 2** torna autoritativo, o do
# `ESTADO.md`, e tres dos quatro MENTIAM:
#
#   rodametria      manifest `nascendo`   ESTADO.md `viva`   — desde 29/10/2026
#   robometria      manifest `nascendo`   ESTADO.md `viva`   — desde 20/09, 80 DIAS
#   aquametria      manifest `fundacao`   ESTADO.md `viva`   — e `fundacao` NAO E
#                   um dos tres valores que a secao 2 admite
#   clubedomosaico  manifest `nascendo`   ESTADO.md `nascendo` — as duas concordam
#
# **E a parte honesta, que e o que fez o achado ser NORMAL e nao ALTA: nada le
# esse campo hoje.** Varrido o repositorio, nenhuma ferramenta e nenhum snippet o
# consulta; o Sync le `revisao`, nao `estado`. **Entao ele custa zero hoje e
# mente ha 80 dias** — a forma mais paciente do defeito que a nota de 30/09 da
# secao 2 nomeou: *campo que se comporta como o valor certo espera o dia em que o
# valor certo muda*, aqui com o sinal invertido, porque ja esta errado e so
# espera um leitor.
#
# A ESCOLHA DA FUNDACAO ENTRE AS DUAS SAIDAS QUE O DESPACHO OFERECE, e ela esta
# aqui porque o despacho a deixou para quem executa: **o campo FICA e passa a ser
# ESPELHO**, em vez de sair dos manifests. Tres razoes medidas:
#   1. o `manifest.json` e o unico arquivo desta ilha que o site LE de fora
#      (`raw.githubusercontent.com`), e estado de ilha e exatamente o tipo de
#      coisa que um dia a casca vai querer servir no `/status`. Campo apagado
#      volta a nascer digitado;
#   2. **esta ferramenta ja e uma maquina de espelho** — ela espelha `sha256`,
#      `versao` e `mudou_em`, e o cabecalho dela carrega a regra que isto obedece:
#      *"a ferramenta que espelha um campo de uma fonte para outra imprime cada
#      troca que fez, senao o espelho envelhece calado"*;
#   3. a 20.7 ja decidiu a forma: *"duas declaracoes do mesmo fato comecam iguais
#      e so uma sobe"* — e a saida dela nao foi apagar a segunda, foi fazer dela
#      um **espelho da primeira, com portao cobrando**. A fonte autoritativa
#      continua sendo UMA, o `ESTADO.md`, pela secao 2.
#
# Quem cobra: `ferramentas/teste-estado-do-manifest.py`, na bancada sem rede.
# Espelho sem portao e o que deixou este campo mentir 80 dias.
ESTADOS_DA_SECAO_2 = ("nascendo", "viva", "pausada")

ESTADO_RE = re.compile(r"^estado:\s*([a-z]+)", re.M)

# `define( 'RODAMETRIA_F2_VERSAO', '1.3.2' );` — com folga de espaco em toda
# junta, porque o PHP desta ilha e escrito com espaco dentro do parenteses.
VERSAO_RE = re.compile(
    r"""define\(\s*['"]([A-Z][A-Z0-9_]*_VERSAO)['"]\s*,\s*['"]([^'"]+)['"]\s*\)"""
)


def hoje():
    """A data de HOJE, do relogio, nunca digitada."""
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")


def estado_da_ilha():
    """(estado, denuncia) — o `estado` lido do `ESTADO.md`, a fonte da secao 2.

    O campo se ACHA no arquivo e nunca se deriva de outra coisa, pela regra que a
    20.7 escreveu para a constante de versao: *"espelho que adivinha a fonte nao
    e espelho"*. Zero ocorrencia, mais de uma, ou valor fora dos tres que a secao
    2 admite e **DENUNCIA**, nunca escolha — foi um valor fora dos tres
    (`fundacao`, na aquametria) que a ronda de 09/12 achou num manifest.
    """
    try:
        with open(ESTADO_MD, encoding="utf-8") as f:
            texto = f.read()
    except OSError as e:
        return None, "ESTADO.md nao pode ser lido (%s): sem a fonte da secao 2 nao ha espelho" % e
    achados = ESTADO_RE.findall(texto)
    if not achados:
        return None, ("ESTADO.md nao traz uma linha `estado:` no comeco de linha: a secao 2 "
                      "torna esse campo obrigatorio, e sem ele o espelho nao tem fonte")
    if len(achados) > 1:
        return None, ("ESTADO.md traz %d linhas `estado:` (%s): mais de uma fonte nao e fonte"
                      % (len(achados), ", ".join(achados)))
    valor = achados[0]
    if valor not in ESTADOS_DA_SECAO_2:
        return None, ("ESTADO.md diz `estado: %s`, que NAO e um dos tres valores da secao 2 (%s)"
                      % (valor, " | ".join(ESTADOS_DA_SECAO_2)))
    return valor, None


def fronteiras_do_clone_raso():
    """Os commits de FRONTEIRA deste clone, lidos de `.git/shallow`.

    POR QUE ISTO EXISTE, E FOI MEDIDO NA PASSADA QUE ESCREVEU ESTE CAMPO
    (23/11/2026). A 1.1 do contrato avisa que esta nuvem clona raso e que
    `git log` "responde curto SEM DAR ERRO". Aqui o defeito e pior que responder
    curto: num clone raso o commit de fronteira e tratado como se NAO TIVESSE
    PAIS, entao todo arquivo que nao foi tocado dentro da janela aparece como
    ADICIONADO ali. Medido: `git log -1 -- dados/f1-respostas.json` devolveu
    `d8e582e 2026-11-19`, que e exatamente o commit de fronteira — e o
    `gerado_em` daquele banco e de 11/11. A semeadura teria gravado 19/11 em
    NOVE arquivos que nao mudaram naquele dia, com cara de medicao.

    Entao a regra: resposta que cai na fronteira do clone NAO e resposta.
    """
    try:
        r = subprocess.run(["git", "rev-parse", "--git-dir"],
                           cwd=ILHA, capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.SubprocessError):
        return set()
    if r.returncode != 0:
        return set()
    git_dir = (r.stdout or "").strip()
    if not git_dir:
        return set()
    if not os.path.isabs(git_dir):
        git_dir = os.path.join(ILHA, git_dir)
    arq = os.path.join(git_dir, "shallow")
    if not os.path.exists(arq):
        return set()
    with open(arq, encoding="utf-8") as f:
        return set(l.strip() for l in f if l.strip())


def data_do_ultimo_commit_de(rel, fronteiras=frozenset()):
    """A data do ultimo commit que tocou UM arquivo da ilha, ou None.

    None nao e "nao mudou nunca": e "o git deste clone nao sabe". A 1.1 do
    contrato mede que esta nuvem clona RASO e que `git log` responde curto SEM
    DAR ERRO, entao a unica leitura honesta de vazio aqui e "nao sabido" — e o
    mesmo vale para a resposta que cai no commit de FRONTEIRA do clone, que e
    uma resposta inventada pela topologia e nao pela historia do arquivo.
    """
    try:
        r = subprocess.run(
            ["git", "log", "-1", "--format=%H %cd", "--date=format:%Y-%m-%d", "--",
             os.path.join(ILHA, rel)],
            cwd=ILHA, capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.SubprocessError):
        return None
    if r.returncode != 0:
        return None
    saida = (r.stdout or "").strip().split()
    if len(saida) != 2:
        return None
    commit, data = saida
    if commit in fronteiras:
        return None

    return data if re.match(r"^\d{4}-\d{2}-\d{2}$", data) else None


def data_do_ultimo_commit():
    """A data do ultimo commit que tocou o manifest, ou None se o git nao souber.

    None nao e "esta certo": e "nao pude conferir", e quem chama imprime isso.
    """
    try:
        r = subprocess.run(
            ["git", "log", "-1", "--format=%cd", "--date=format:%Y-%m-%d", "--", MANIFEST],
            cwd=ILHA, capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.SubprocessError):
        return None
    if r.returncode != 0:
        return None
    saida = (r.stdout or "").strip()

    return saida if re.match(r"^\d{4}-\d{2}-\d{2}$", saida) else None


def sha(rel):
    with open(os.path.join(ILHA, rel), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def versao_do_arquivo(rel):
    """Devolve (nome_da_constante, valor) lido do PHP, ou (None, motivo)."""
    with open(os.path.join(ILHA, rel), encoding="utf-8") as f:
        achados = VERSAO_RE.findall(f.read())
    if not achados:
        return None, ("nao define nenhuma constante `*_VERSAO` — o espelho nao "
                      "inventa versao, e derivar o nome do `id` erra calado "
                      "(RODAMETRIA_INST_VERSAO e abreviado)")
    if len(achados) > 1:
        return None, ("define %d constantes `*_VERSAO` (%s) e o espelho nao "
                      "escolhe entre elas"
                      % (len(achados), ", ".join(n for n, _ in achados)))
    return achados[0], None


def com_campo_depois_de(item, campo, valor, depois_de):
    """Grava `campo` LOGO DEPOIS de `depois_de`, preservando a ordem do resto.

    A ordem importa de verdade aqui: o `--conferir` compara o JSON reserializado
    com os BYTES do arquivo, entao chave que cai em lugar instavel faz o portao
    reprovar um manifest em dia.

    `depois_de` e uma LISTA em ordem de preferencia: o `mudou_em` quer cair
    depois do `versao` nos snippets e depois do `sha256` no dado, que nao tem
    versao. Chave ausente nao e erro aqui — a seguinte da lista responde.
    """
    alvos = [depois_de] if isinstance(depois_de, str) else list(depois_de)
    ancora = next((a for a in alvos if a in item and a != campo), None)
    novo = {}
    for chave, v in item.items():
        if chave == campo:
            continue
        novo[chave] = v
        if chave == ancora:
            novo[campo] = valor
    if campo not in novo:             # nenhuma ancora existe: vai no fim
        novo[campo] = valor
    return novo


def semear_parte(item, nome, fronteiras=frozenset()):
    """(data|None, como_foi_medida) para uma parte que o manifest ainda nao tem.

    DUAS FONTES, E ELAS RESPONDEM PERGUNTAS DIFERENTES:

    * `compartilhado` sai da ARQUEOLOGIA do git — recorta das versoes antigas, pelas
      ancoras, as fatias que existem hoje, e acha o commit em que o codigo
      compartilhado deixou de ser o de hoje. E a unica parte cuja data pode ser
      MAIS VELHA que a do arquivo, e e justamente a que paga o despacho: sem ela,
      toda pagina herdaria a data do arquivo e nada mudaria no ar.
    * **cada fatia** sai da MESMA arqueologia, pela concatenacao dos spans dela que
      aquela versao tinha. Span que nasceu depois nao esta na versao antiga, o sha
      sai diferente, e a fatia e datada no dia em que o span nasceu.

    **E A HERANCA DO ARQUIVO E O ULTIMO RECURSO, NAO O PRIMEIRO — a ordem importa e
    esta medida.** Semear fatia com o `mudou_em` do arquivo parece seguro (limite
    superior) e nao e, no unico dia em que ela nasce: a marca da fatia e
    COMENTARIO, entao marcar muda os BYTES do arquivo e nao muda o codigo. O
    `mudou_em` do arquivo vai para hoje, a fatia herdaria "hoje", e a pagina
    publicaria frescor que nenhum byte de codigo justifica — o proprio defeito que
    este arquivo tira do ar, na primeira linha do conserto. Medido em 18/12/2026:
    a primeira escrita desta funcao semeou a home em 2026-12-18, e a arqueologia
    diz 2026-12-17, que e o dia em que o filtro dela de fato mudou.

    `null` continua sendo `nao sabido`, nunca `nao mudou nunca` (a disciplina do
    `mudou_em`): a pagina que so tiver `null` sai com `codigo_nao_sabido`.
    """
    rel_do_repo = os.path.join("ilhas", "rodametria", item["arquivo"])
    try:
        datas, relato = FATIAS.datar_partes_no_historico(rel_do_repo)
    except Exception as e:                                # noqa: BLE001
        return (item.get("mudou_em"),
                "a arqueologia do git falhou (%s: %s); herdado do `mudou_em` do arquivo"
                % (type(e).__name__, e))
    if datas and datas.get(nome):
        return datas[nome], "medido no git: %s" % "; ".join(
            l for l in relato if l.startswith(nome + ":"))[:200]
    return (item.get("mudou_em"),
            "a arqueologia nao soube datar esta parte (%s); herdado do `mudou_em` do "
            "arquivo, que e limite superior e nao medicao"
            % ("; ".join(l for l in (relato or []) if l.startswith(nome + ":"))[:160]
               or "sem relato"))


def main():
    conferir = "--conferir" in sys.argv
    m = json.load(open(MANIFEST, encoding="utf-8"))
    trocas = []
    denuncias = []
    constantes_lidas = []
    revisao_antiga = int(m.get("revisao", 0))
    fronteiras = fronteiras_do_clone_raso()
    if fronteiras:
        print("clone RASO: %d commit(s) de fronteira; semeadura que cair neles sai "
              "`null` (1.1)" % len(fronteiras))

    for grupo in ("snippets", "conteudo", "dados"):
        itens = m.get(grupo, [])
        for i, item in enumerate(itens):
            rel = item["arquivo"]
            caminho = os.path.join(ILHA, rel)
            if not os.path.exists(caminho):
                denuncias.append("AUSENTE  %s:%s -> %s nao existe no repositorio"
                                 % (grupo, item["id"], rel))
                continue
            novo = sha(rel)
            sha_mudou = item.get("sha256") != novo
            if sha_mudou:
                trocas.append("sha256   %s:%s  %s -> %s"
                              % (grupo, item["id"],
                                 (item.get("sha256") or "(vazio)")[:12], novo[:12]))
                item["sha256"] = novo

            if grupo == "snippets":
                lido, motivo = versao_do_arquivo(rel)
                if lido is None:
                    denuncias.append("SEM VERSAO  %s:%s -> %s" % (grupo, item["id"], motivo))
                else:
                    nome, valor = lido
                    constantes_lidas.append("%s:%s  %s = %s" % (grupo, item["id"], nome, valor))
                    if item.get("versao") != valor:
                        trocas.append("versao   %s:%s  %s -> %s  (de %s)"
                                      % (grupo, item["id"],
                                         item.get("versao") or "(nao tinha o campo)",
                                         valor, nome))
                        itens[i] = com_campo_depois_de(item, "versao", valor, "sha256")
                        item = itens[i]

                # O `renderiza` E DECLARACAO HUMANA e esta ferramenta nao a
                # inventa: sem ela o portao de ar nao sabe QUAL pagina cobrar de
                # qual item, que e a alinea (b) do pedido do despacho de 23/11.
                if "renderiza" not in item:
                    denuncias.append(
                        "SEM RENDERIZA  %s:%s -> o item nao declara quais paginas "
                        "renderiza, e sem isso o `mudou_em` dele nao alcanca URL "
                        "nenhuma (quem confere a declaracao e "
                        "ferramentas/teste-datas-de-codigo.py)" % (grupo, item["id"]))

            # ---------------------------------------------------------------
            # O `mudou_em`: HOJE no dia em que o `sha256` troca, e so nesse dia.
            # Em `--conferir` nada e datado — o `sha256` divergente ja reprovou,
            # e portao que depende de "hoje" reprova manifest em dia amanha
            # (a licao da 20.5, escrita no bloco do `atualizado_em`).
            # ---------------------------------------------------------------
            if sha_mudou:
                if not conferir:
                    agora = hoje()
                    if item.get("mudou_em") != agora:
                        trocas.append("mudou_em %s:%s  %s -> %s  (o sha256 trocou hoje)"
                                      % (grupo, item["id"],
                                         item.get("mudou_em") or "(nao tinha o campo)", agora))
                        itens[i] = com_campo_depois_de(item, "mudou_em", agora,
                                                       ("versao", "sha256"))
            elif "mudou_em" not in item:
                semeada = data_do_ultimo_commit_de(rel, fronteiras)
                trocas.append(
                    "mudou_em %s:%s  (nao tinha o campo) -> %s"
                    % (grupo, item["id"],
                       ("%s  (semeado do ultimo commit deste arquivo)" % semeada)
                       if semeada else
                       "null  (NAO SEMEADO: o git deste clone nao tem commit deste "
                       "arquivo; a 1.1 avisa que esta nuvem clona raso. `null` e "
                       "`nao sabido`, nunca `nao mudou nunca`)"))
                itens[i] = com_campo_depois_de(item, "mudou_em", semeada,
                                               ("versao", "sha256"))

            # -----------------------------------------------------------
            # O QUINTO ESPELHO: `partes` — a data do codigo POR FATIA.
            # So em `snippets`: fatia e marca dentro de PHP, e `conteudo` e
            # `dados` sao arquivo de dado, que ja tem o grao proprio deles
            # (o `fatias_mudaram_em` do banco da F2 e desse outro eixo).
            # -----------------------------------------------------------
            if grupo == "snippets":
                item = itens[i]
                if FATIAS is None:
                    denuncias.append("FATIAS  snippets:%s -> o modulo das fatias nao "
                                     "carregou (%s), e sem ele a data do codigo volta "
                                     "ao grao do ARQUIVO calada"
                                     % (item["id"], FATIAS_AUSENTE))
                else:
                    atual_partes, problemas = FATIAS.shas_do_arquivo(caminho)
                    if problemas:
                        for p in problemas:
                            denuncias.append("FATIAS  snippets:%s -> %s" % (item["id"], p))
                    elif conferir:
                        velhas = item.get("partes") or {}
                        if sorted(velhas) != sorted(atual_partes):
                            denuncias.append(
                                "PARTES  snippets:%s -> o manifest declara as partes %s e "
                                "o arquivo tem %s" % (item["id"], sorted(velhas),
                                                      sorted(atual_partes)))
                        else:
                            for nome, csha in atual_partes.items():
                                if (velhas.get(nome) or {}).get("codigo_sha256") != csha:
                                    denuncias.append(
                                        "PARTES  snippets:%s:%s -> o `codigo_sha256` do "
                                        "manifest nao bate com o codigo do arquivo"
                                        % (item["id"], nome))
                    else:
                        velhas = item.get("partes") or {}
                        novas = collections.OrderedDict()
                        # A PARTICAO MUDOU E O CODIGO NAO? A pergunta so e feita quando
                        # o CONJUNTO de marcas mudou — nasceu ou morreu fatia —, que e
                        # o unico dia em que o sha de uma parte conhecida pode trocar
                        # sem o codigo dela ter trocado. Ver o bloco de 30/12/2026.
                        particao_mudou = sorted(velhas) != sorted(atual_partes)
                        so_a_particao = False
                        if particao_mudou and velhas:
                            mudou, como = codigo_do_arquivo_mudou_desde_o_head(
                                caminho, os.path.join("ilhas", "rodametria",
                                                      item["arquivo"]))
                            so_a_particao = (mudou is False)
                            trocas.append(
                                "partes   snippets:%s  a PARTICAO mudou (%s -> %s): %s"
                                % (item["id"], sorted(velhas), sorted(atual_partes), como))
                        for nome, csha in atual_partes.items():
                            anterior = velhas.get(nome) or {}
                            if anterior.get("codigo_sha256") == csha:
                                data = anterior.get("mudou_em")
                            elif nome in velhas and so_a_particao:
                                data, como = semear_parte(item, nome, fronteiras)
                                trocas.append(
                                    "partes   snippets:%s:%s  %s -> %s  (o sha trocou "
                                    "porque a PARTICAO mudou e o codigo do arquivo NAO; "
                                    "redatada pela arqueologia: %s)"
                                    % (item["id"], nome,
                                       anterior.get("mudou_em") or "(sem data)",
                                       data or "null", como))
                            elif nome in velhas:
                                data = hoje()
                                trocas.append(
                                    "partes   snippets:%s:%s  %s -> %s  (o CODIGO desta "
                                    "parte trocou hoje)"
                                    % (item["id"], nome,
                                       anterior.get("mudou_em") or "(sem data)", data))
                            else:
                                data, como = semear_parte(item, nome, fronteiras)
                                trocas.append(
                                    "partes   snippets:%s:%s  (nova) -> %s  (%s)"
                                    % (item["id"], nome, data or "null", como))
                            novas[nome] = collections.OrderedDict(
                                (("codigo_sha256", csha), ("mudou_em", data)))
                        for nome in velhas:
                            if nome not in novas:
                                trocas.append(
                                    "partes   snippets:%s:%s  SAIU (a marca desta fatia "
                                    "nao existe mais no arquivo)" % (item["id"], nome))
                        if novas != velhas:
                            itens[i] = com_campo_depois_de(
                                item, "partes", novas, ("mudou_em", "versao", "sha256"))

    # O QUARTO ESPELHO: `estado`, do `ESTADO.md` para o manifest (09/12/2026).
    # Ele vem DEPOIS do laco dos itens e ANTES da revisao, de proposito: troca de
    # estado e troca, logo ela sobe a revisao como qualquer outra — e manifest que
    # anda sem a revisao andar e o defeito que a 20.5 mede do outro lado.
    estado_fonte, denuncia_do_estado = estado_da_ilha()
    if denuncia_do_estado:
        denuncias.append("ESTADO    %s" % denuncia_do_estado)
    elif m.get("estado") != estado_fonte:
        trocas.append("estado   %s -> %s  (espelhado do `estado:` do ESTADO.md, a fonte da "
                      "secao 2)" % (m.get("estado") or "(vazio)", estado_fonte))
        m["estado"] = estado_fonte

    if trocas:
        m["revisao"] = revisao_antiga + 1
        trocas.append("revisao  %d -> %d" % (revisao_antiga, m["revisao"]))
        # A DATA SOBE COM A REVISAO, no mesmo gesto e do relogio (item 5 do
        # despacho de 04/11/2026). Em `--conferir` nada e escrito: o bloco abaixo
        # compara o que esta no arquivo com o git e nunca com "hoje".
        if not conferir:
            data_nova = hoje()
            if m.get("atualizado_em") != data_nova:
                trocas.append("atualizado_em  %s -> %s"
                              % (m.get("atualizado_em") or "(vazio)", data_nova))
                m["atualizado_em"] = data_nova

    texto = json.dumps(m, ensure_ascii=False, indent=2) + "\n"

    if conferir:
        atual = open(MANIFEST, encoding="utf-8").read()
        if trocas or denuncias or atual != texto:
            print("REPROVADO: o manifest nao bate com os arquivos do repositorio.")
            for t in trocas + denuncias:
                print("  " + t)
            if not trocas and not denuncias and atual != texto:
                print("  formato   o arquivo nao esta na forma que esta ferramenta escreve")
            return 1
        for c in constantes_lidas:
            print("  versao lida de  " + c)
        print("  estado espelhado do ESTADO.md (secao 2): %r" % m.get("estado"))

        do_git = data_do_ultimo_commit()
        if do_git is None:
            print("  atualizado_em   %s — NAO CONFERIDO contra o git (o ultimo commit do manifest "
                  "nao esta neste clone; a 1.1 avisa que esta nuvem clona raso)"
                  % (m.get("atualizado_em") or "(vazio)"))
        elif m.get("atualizado_em") != do_git:
            print("REPROVADO: `atualizado_em` %s e o ultimo commit do manifest e de %s."
                  % (m.get("atualizado_em") or "(vazio)", do_git))
            print("  A secao 3 manda subir a revisao E a data no MESMO commit. Rode esta "
                  "ferramenta sem --conferir, ou corrija a data para a do commit.")
            return 1
        else:
            print("  atualizado_em   %s, igual a data do ultimo commit do manifest" % do_git)

        print("APROVADO: manifest em dia, revisao %d, %d constante(s) de versao espelhada(s)."
              % (m["revisao"], len(constantes_lidas)))
        return 0

    if denuncias and not trocas:
        print("REPROVADO: nada escrito.")
        for d in denuncias:
            print("  " + d)
        return 1

    if not trocas:
        print("nada a trocar; revisao %d." % m["revisao"])
        for c in constantes_lidas:
            print("  versao lida de  " + c)
        return 0

    with open(MANIFEST, "w", encoding="utf-8") as f:
        f.write(texto)
    print("manifest atualizado:")
    for t in trocas:
        print("  " + t)
    for d in denuncias:
        print("  " + d)

    return 1 if denuncias else 0


if __name__ == "__main__":
    sys.exit(main())
