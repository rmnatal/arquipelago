#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PORTAO DAS FATIAS DE CODIGO — nasceu em 18/12/2026, com o grao fino. Sem rede.

    python3 ferramentas/teste-fatias-de-codigo.py

O QUE ELE COBRA, e cada linha e um mundo FABRICADO e nao o arquivo de verdade: a
secao 8 do ARQUIPELAGO.md manda fabricar o mundo em que a regra falha, porque
"regua escrita para um mundo que nunca aconteceu nasce errada sem poder falhar".

  1. A MARCA DELIMITA, e marca torta REPROVA: aninhada, fechada com outro nome,
     fechada sem abrir, aberta sem fechar, e marca sem uma linha de codigo dentro.
  2. COMENTARIO NAO DESENHA PAGINA. Trocar comentario dentro da fatia nao muda o
     sha dela; trocar codigo muda. E comentario dentro de STRING continua sendo
     string — e por isso o recorte usa `token_get_all` do PHP e nunca regex.
  3. A VERSAO NAO DESENHA PAGINA. Subir `*_VERSAO` nao move sha de parte nenhuma;
     sem isso todo desembarque moveria a data de toda pagina pelo gesto de subir a
     versao, e o grao fino viraria o grao do arquivo pela porta dos fundos.
  4. A REGRA DO VAZAMENTO — o alcapao desta forma, e e ela que o torna barulhento.
     Identificador definido DENTRO de uma fatia e citado FORA dela REPROVA,
     nomeando o identificador e a linha. Era assim que codigo compartilhado
     entraria numa fatia e dataria so uma pagina, calado.
  5. FATIA QUE PENDURA GANCHO CARREGA A GUARDA do proprio slug; sem ela o gancho
     roda em toda pagina e a fatia nao e exclusiva de nenhuma.
  6. A ARQUEOLOGIA TEM TRES DESFECHOS, nao dois: ancora ausente e "a fatia nao
     existia nesta versao" (corta nada), ancora ambigua e `nao sabido` (nunca
     palpite), e ancora que casa uma vez e medicao.
  7. O ARQUIVO DE VERDADE: os 7 snippets desta ilha leem sem problema, a casca
     declara a fatia `inicio` com as tres marcas e a fatia `nenhuma` com uma.
  8. A FATIA RESERVADA `nenhuma` — codigo que nao desenha pagina alguma, nascida
     em 30/12/2026 com o despacho NORMAL de 29/12. Tres mundos fabricados:
     (a) gancho de encanamento SEM guarda de slug dentro da `nenhuma` PASSA, e o
     mesmo gancho dentro de uma fatia de pagina REPROVA — porque gancho de
     encanamento nao tem pagina para guardar; (b) identificador definido FORA de
     toda fatia e citado SO dentro da `nenhuma` REPROVA, que e a regra do
     vazamento ao contrario e a guarda que torna barulhento o esquecimento de
     marcar encanamento novo; (c) o mesmo identificador citado DOS DOIS LADOS
     passa, porque ai ele e compartilhado de verdade. E a palavra `nenhuma` e a
     MESMA nos dois arquivos que a usam (20.7).

O QUE ELE NAO MEDE: nao abre o ar e nao le o `manifest.json`. Quem cobra o
manifest contra os arquivos e `atualizar-manifest.py --conferir`; quem cobra a
copia publicada e `teste-datas-de-codigo.py`; quem cobra o ar e `conferir-no-ar.py`.
"""

import importlib.util
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
ILHA = os.path.dirname(AQUI)


def modulo(caminho, nome_modulo):
    spec = importlib.util.spec_from_file_location(nome_modulo, caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


F = modulo(os.path.join(ILHA, "regras", "fatias_de_codigo.py"), "fatias_de_codigo")

falhas = []
notas = []
afirmacoes = 0


def diz(cond, msg):
    global afirmacoes
    afirmacoes += 1
    if not cond:
        falhas.append(msg)


def nota(msg):
    notas.append(msg)


MUNDO = """<?php
if ( ! defined( 'MUNDO_VERSAO' ) ) {
\tdefine( 'MUNDO_VERSAO', '%(versao)s' );
}

/* O compartilhado: %(comentario_geral)s */
function mundo_cabecalho() {
\techo '%(compartilhado)s';
}

/* rodametria:fatia inicio — %(comentario_da_fatia)s */
if ( ! function_exists( 'mundo_so_da_home' ) ) {
function mundo_so_da_home() {
\treturn '%(codigo_da_fatia)s';
}
}
add_filter( 'mundo_data', function ( $data, $slug ) {
\tif ( 'inicio' !== $slug ) {
\t\treturn $data;
\t}

\treturn mundo_so_da_home();
}, 10, 2 );
/* rodametria:fim-da-fatia inicio */
"""

BASE = {"versao": "1.0.0", "comentario_geral": "a prosa de sempre",
        "compartilhado": "cabecalho", "comentario_da_fatia": "so a home le",
        "codigo_da_fatia": "2026-12-17"}


def mundo(**troca):
    d = dict(BASE)
    d.update(troca)
    return MUNDO % d


ENCANAMENTO = """<?php
/* O compartilhado: quem desenha a pagina de verdade. */
function mundo_rodape() {
	echo 'rodape';
}
%(compartilhado_extra)s
/* rodametria:fatia nenhuma — o encanamento: rota REST e gancho de requisicao, e
 * nenhum deles poe um byte em pagina alguma. */
function mundo_do_cano() {
	return 'retrato';
}
add_action( 'rest_api_init', function () {
	register_rest_route( 'mundo/v1', '/cano', array(
		'callback' => 'mundo_do_cano',
	) );
} );
add_action( 'wp_loaded', function () {
%(dentro_extra)s	mundo_do_cano();
} );
/* rodametria:fim-da-fatia nenhuma */
"""


def encanamento(compartilhado_extra="", dentro_extra=""):
    """O MUNDO DO ENCANAMENTO: um gancho de requisicao que nao desenha pagina.

    Ele existe fabricado e nao lido do arquivo de verdade porque a casca tem 6 mil
    linhas e um mundo de 6 mil linhas nao prova regra nenhuma: prova que aquele
    arquivo passa hoje. Os buracos `compartilhado_extra` e `dentro_extra` sao as
    duas pontas da regra do vazamento ao contrario — um ajudante largado fora de
    toda fatia e a citacao dele la dentro.
    """
    return ENCANAMENTO % {"compartilhado_extra": compartilhado_extra,
                          "dentro_extra": dentro_extra}


def shas(texto):
    s, problemas = F.shas_do_texto(texto)
    return s, problemas


def main():
    # ------------------------------------------------------------------ 1
    s, problemas = shas(mundo())
    diz(not problemas, "o mundo de controle reclamou: %s" % "; ".join(problemas))
    diz(s is not None and list(s) == ["compartilhado", "inicio"],
        "o mundo de controle devia ter as partes compartilhado e inicio, e tem %r"
        % (list(s) if s else None))
    nota("mundo de controle: %s" % ", ".join("%s=%s" % (n, v[:10]) for n, v in (s or {}).items()))

    tortas = [
        ("aninhada",
         mundo().replace("/* rodametria:fim-da-fatia inicio */",
                         "/* rodametria:fatia sobre — aninhada */\n"
                         "/* rodametria:fim-da-fatia inicio */")),
        ("fechada com outro nome",
         mundo().replace("/* rodametria:fim-da-fatia inicio */",
                         "/* rodametria:fim-da-fatia sobre */")),
        ("fechada sem abrir",
         mundo() + "\n/* rodametria:fim-da-fatia inicio */\n"),
        ("aberta sem fechar",
         mundo().replace("/* rodametria:fim-da-fatia inicio */", "")),
    ]
    for rotulo, texto in tortas:
        s2, p2 = shas(texto)
        diz(s2 is None and p2,
            "marca %s passou sem reprovar" % rotulo)

    vazia = """<?php
/* rodametria:fatia inicio — sem codigo nenhum */
/* so comentario aqui dentro */
/* rodametria:fim-da-fatia inicio */
"""
    anc, p3 = F.ancoras_das_fatias(vazia)
    diz(p3, "fatia sem uma linha de codigo dentro das marcas passou sem reprovar")

    # ------------------------------------------------------------------ 2
    so_comentario = shas(mundo(comentario_da_fatia="outra prosa, mesmo codigo"))[0]
    diz(so_comentario and so_comentario["inicio"] == s["inicio"],
        "trocar COMENTARIO dentro da fatia mudou o sha dela — comentario nao desenha "
        "pagina, e se ele datasse, marcar uma fatia ja publicaria frescor falso")
    diz(so_comentario and so_comentario["compartilhado"] == s["compartilhado"],
        "trocar comentario da fatia mexeu no sha do compartilhado")

    codigo_novo = shas(mundo(codigo_da_fatia="2026-12-18"))[0]
    diz(codigo_novo and codigo_novo["inicio"] != s["inicio"],
        "trocar CODIGO dentro da fatia NAO mudou o sha dela — o portao ficaria cego "
        "para a unica coisa que ele existe para ver")
    diz(codigo_novo and codigo_novo["compartilhado"] == s["compartilhado"],
        "mudanca DENTRO da fatia moveu o compartilhado — e esse e o defeito inteiro "
        "que esta forma existe para tirar do ar")

    compart_novo = shas(mundo(compartilhado="outro cabecalho"))[0]
    diz(compart_novo and compart_novo["compartilhado"] != s["compartilhado"],
        "trocar codigo COMPARTILHADO nao mudou o sha do compartilhado")
    diz(compart_novo and compart_novo["inicio"] == s["inicio"],
        "mudanca no compartilhado moveu o sha da fatia")

    na_string = mundo(compartilhado="ok") .replace(
        "function mundo_cabecalho() {",
        "function mundo_cabecalho() {\n\t$x = '/* isto nao e comentario */';")
    s4 = shas(na_string)[0]
    diz(s4 and s4["compartilhado"] != s["compartilhado"],
        "`/* ... */` DENTRO de string foi tratado como comentario — e o erro que regex "
        "comete e `token_get_all` nao")

    # ------------------------------------------------------------------ 3
    outra_versao = shas(mundo(versao="9.9.9"))[0]
    diz(outra_versao and outra_versao["compartilhado"] == s["compartilhado"],
        "subir a constante `*_VERSAO` moveu o sha do compartilhado — com isso todo "
        "desembarque dataria toda pagina pelo gesto de subir a versao")

    # ------------------------------------------------------------------ 4
    vazou = mundo().replace("\treturn mundo_so_da_home();",
                            "\treturn mundo_so_da_home();") \
                   .replace("function mundo_cabecalho() {",
                            "function mundo_cabecalho() {\n\techo mundo_so_da_home();")
    s5, p5 = shas(vazou)
    diz(s5 is None and any("mundo_so_da_home" in p for p in p5),
        "identificador definido na fatia e citado FORA dela passou sem reprovar — era "
        "este o alcapao silencioso desta forma: %r" % (p5,))
    nota("vazamento: %s" % (p5[0][:150] if p5 else "(nao reprovou)"))

    # ------------------------------------------------------------------ 5
    sem_guarda = mundo().replace("\tif ( 'inicio' !== $slug ) {\n\t\treturn $data;\n\t}\n\n", "")
    s6, p6 = shas(sem_guarda)
    diz(s6 is None and any("gancho" in p for p in p6),
        "fatia que pendura gancho SEM a guarda do slug passou sem reprovar: %r" % (p6,))

    # ------------------------------------------------------------------ 6
    anc, p7 = F.ancoras_das_fatias(mundo())
    diz(not p7 and anc and "inicio" in anc,
        "as ancoras do mundo de controle nao sairam: %s" % "; ".join(p7))
    cortado, faltando = F.cortar_por_ancora(mundo(), anc)
    diz(not faltando, "cortar pela propria ancora reclamou: %s" % "; ".join(faltando))
    diz("mundo_so_da_home" not in cortado,
        "o corte pela ancora deixou codigo da fatia no compartilhado")
    diz("mundo_cabecalho" in cortado,
        "o corte pela ancora levou codigo COMPARTILHADO junto")

    sem_fatia = "\n".join(l for l in mundo().split("\n")
                          if "rodametria:fatia" not in l
                          and "rodametria:fim-da-fatia" not in l
                          and "mundo_so_da_home" not in l
                          and "mundo_data" not in l)
    _c, faltando2 = F.cortar_por_ancora("<?php\nfunction mundo_cabecalho() {}\n", anc)
    diz(not faltando2,
        "ancora AUSENTE devia querer dizer `a fatia nao existia nesta versao` e corta "
        "nada; ela reclamou: %s" % "; ".join(faltando2))

    dobrado = mundo() + mundo()
    _c2, faltando3 = F.cortar_por_ancora(dobrado, anc)
    diz(faltando3 and any("ambigua" in f for f in faltando3),
        "ancora AMBIGUA (duas ocorrencias) devia devolver `nao sabido` e nao palpite: %r"
        % (faltando3,))

    # ------------------------------------------------------------------ 7
    manifest = json.load(open(os.path.join(ILHA, "manifest.json"), encoding="utf-8"))
    for item in manifest.get("snippets") or []:
        s7, p7 = F.shas_do_arquivo(os.path.join(ILHA, item["arquivo"]))
        diz(not p7, "o snippet de verdade %s reclamou: %s" % (item["id"], "; ".join(p7)))
        if item["id"] == "rodametria-casca":
            diz(s7 and "inicio" in s7,
                "a casca de verdade devia declarar a fatia `inicio` e declara %r"
                % (list(s7) if s7 else None))
            spans, _ = F.spans_marcados(
                open(os.path.join(ILHA, item["arquivo"]), encoding="utf-8").read())
            diz(s7 and "nenhuma" in s7,
                "a casca de verdade devia declarar a fatia reservada `nenhuma` (o "
                "encanamento) e declara %r" % (list(s7) if s7 else None))
            diz(len(spans) == 4,
                "a casca devia ter 4 spans marcados (constante, ajudante e filtro da "
                "home, mais o encanamento) e tem %d" % len(spans))
            nota("a casca marca %d span(s) nas fatias %s"
                 % (len(spans), ", ".join(sorted(set(s[0] for s in spans)))))
            diz(s7 and s7.get("nenhuma") != s7.get("compartilhado"),
                "o sha do encanamento e o do compartilhado sairam iguais — sinal de "
                "recorte que nao recortou")

    # ------------------------------------------------------------------ 8
    # A FATIA RESERVADA `nenhuma`, e os tres mundos sao fabricados: o despacho de
    # 29/12/2026 nomeou o custo da saida (a) — marca humana envelhece, trecho novo
    # de encanamento nasce nao marcado e data tudo de novo, CALADO. Estas
    # afirmacoes sao o que troca esse silencio por uma reprovacao com nome e linha.
    s8, p8 = shas(encanamento())
    diz(not p8, "o mundo do encanamento reclamou: %s" % "; ".join(p8))
    diz(s8 is not None and sorted(s8) == ["compartilhado", "nenhuma"],
        "o mundo do encanamento devia ter as partes compartilhado e nenhuma, e tem %r"
        % (list(s8) if s8 else None))
    nota("mundo do encanamento: %s"
         % ", ".join("%s=%s" % (n, v[:10]) for n, v in (s8 or {}).items()))

    # (a) O MESMO GANCHO, NOS DOIS NOMES: dentro da `nenhuma` passa, dentro de uma
    # fatia de pagina reprova. E a unica excecao que a `nenhuma` carrega, e ela vai
    # medida nos dois lados em vez de prometida.
    como_pagina = encanamento().replace("nenhuma", "inicio")
    s9, p9 = shas(como_pagina)
    diz(s9 is None and any("gancho" in x for x in p9),
        "o MESMO gancho de encanamento, renomeado para uma fatia de PAGINA, devia "
        "reprovar por falta da guarda do slug e nao reprovou: %r" % (p9,))
    nota("a excecao da `nenhuma` morde dos dois lados: o mesmo gancho passa como "
         "`nenhuma` e reprova como `inicio`")

    # (b) ENCANAMENTO NO BALDE ERRADO — o ajudante que so o encanamento chama,
    # largado FORA de toda fatia. Hoje ele data as 12 paginas sem desenhar nenhuma.
    no_balde_errado = encanamento(
        compartilhado_extra="function mundo_so_o_cano_chama() {\n\treturn 1;\n}\n",
        dentro_extra="\t$x = mundo_so_o_cano_chama();\n")
    s10, p10 = shas(no_balde_errado)
    diz(s10 is None and any("mundo_so_o_cano_chama" in x for x in p10),
        "identificador definido FORA de toda fatia e citado SO dentro da `nenhuma` "
        "passou sem reprovar — era este o erro SILENCIOSO que a saida (a) do despacho "
        "de 29/12/2026 nomeou: %r" % (p10,))
    nota("balde errado: %s" % (p10[0][:150] if p10 else "(nao reprovou)"))

    # (c) O ESPELHO QUE TEM DE PASSAR: o mesmo ajudante citado dos DOIS lados e
    # compartilhado de verdade, e acusa-lo seria a regra mordendo o inocente.
    dos_dois_lados = encanamento(
        compartilhado_extra=("function mundo_os_dois_chamam() {\n\treturn 1;\n}\n"
                             "function mundo_quem_desenha() {\n"
                             "\techo mundo_os_dois_chamam();\n}\n"),
        dentro_extra="\t$x = mundo_os_dois_chamam();\n")
    s11, p11 = shas(dos_dois_lados)
    diz(not p11,
        "identificador citado DOS DOIS LADOS e compartilhado de verdade e nao podia "
        "reprovar: %r" % (p11,))

    # (d) A OUTRA DIRECAO NAO PRECISOU DE EXCECAO: identificador definido DENTRO da
    # `nenhuma` e citado fora continua reprovando pela regra do vazamento de sempre.
    vazou_do_cano = encanamento(
        compartilhado_extra="function mundo_quem_desenha() {\n\techo mundo_do_cano();\n}\n")
    s12, p12 = shas(vazou_do_cano)
    diz(s12 is None and any("mundo_do_cano" in x for x in p12),
        "identificador definido DENTRO da `nenhuma` e citado fora dela devia reprovar "
        "pela regra do vazamento, sem excecao nenhuma: %r" % (p12,))

    # (e) A PALAVRA E A MESMA NOS DOIS ARQUIVOS (20.7): o gerador nao importa este
    # modulo, entao ele repete o literal — e literal repetido so e seguro com portao.
    gerador = open(os.path.join(AQUI, "gerar-datas-de-codigo.py"), encoding="utf-8").read()
    diz('FATIA_NENHUMA = "%s"' % F.NENHUMA in gerador,
        "o `gerar-datas-de-codigo.py` nao declara `FATIA_NENHUMA` com a mesma palavra "
        "que `regras/fatias_de_codigo.py` usa (%r) — duas palavras para a mesma fatia "
        "e a (a) virando a (b) calada" % F.NENHUMA)
    diz(F.NENHUMA == "nenhuma",
        "o nome reservado mudou de palavra e a marca dos snippets nao mudou junto")

    print("PORTAO DAS FATIAS DE CODIGO — RODAMETRIA (sem rede)")
    for n in notas:
        print("  . " + n)
    print()
    print("%d afirmacao(oes), %d falha(s)." % (afirmacoes, len(falhas)))
    for f in falhas:
        print("  FALHA  " + f)
    print("APROVADO" if not falhas else "REPROVADO")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
