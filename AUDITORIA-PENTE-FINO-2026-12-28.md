# AUDITORIA PENTE FINO — 2026-12-28

Varredura de coerência do corpo de regras do `rmnatal/arquipelago`, rodada na segunda de manhã **antes da
Bússola**, do estado real do `main` (`bdf0909`, 25/12/2026).

**Clone COMPLETO, e a fronteira foi medida antes de contar.** `.git/shallow` **não existe** nesta sessão;
`git rev-list --count HEAD` devolve **2.087** commits, e a janela desde a auditoria anterior (`5d66c3e`/21-12) tem
**43**. A régua da 1.1 (hash junto com a data, descartar a resposta que cair na fronteira) foi aplicada antes de
qualquer contagem de história.

**O CONTRATO NÃO MUDOU NESTA JANELA, e isso foi medido commit a commit.** `ARQUIPELAGO.md`, `bussola/BUSSOLA.md`,
`bussola/despacho-viagem.md`, `foco.md`, `README.md` e os dois arquivos de `ilhas/_modelo/` têm **zero** commits
em `git log --since=2026-12-21 --name-only`. Os arquivos de lei tocados foram os cinco `ilhas/*/PROMPT.md`,
`bussola/fila.md`, `bussola/cacados.md` e `bussola/rodadas/005.md`. **Trinta e nove dos 43 commits da janela são
de uma ilha só, a rodametria.**

**ESTE RELATÓRIO FOI ENTREGUE PELAS MÃOS, E É A QUINTA SEMANA SEGUIDA PELA MESMA CAUSA, QUE É DE CONFIGURAÇÃO E
NÃO DO REPOSITÓRIO.** O `git push origin HEAD:main` foi recusado pelo proxy de git com *"rmnatal/arquipelago is
not in this session's authorized repository set"* (HTTP 403), medido logo no começo desta passada com
`git push --dry-run` para não descobrir isso depois do trabalho feito. A mensagem do proxy manda **não repetir** a
tentativa e diz que uma execução agendada não pode acrescentar repositório. **A leitura funciona e a escrita não**
— `git clone` e `git fetch` passaram normalmente. É o mesmo 403 de 30/11, 07/12, 14/12 e 21/12, e é gesto do
Raphael: a rotina precisa do repositório `rmnatal/arquipelago` liberado no conjunto autorizado da sessão.

---

## O QUE FOI LIDO, E COMO — dito com a procedência que a 23.4 cobra

**Lidos inteiros por mim (6):** `bussola/cacados.md` (395 linhas) · `bussola/BUSSOLA.md` seções 0.8, 0.9, 2, 3.0-c
e 3.0-d · `bussola/fila.md` (cabeçalho, bloco da ⚖️, as duas linhas de dossiê e o passo 0-B) · `foco.md` (12) ·
`AUDITORIA-PENTE-FINO-2026-12-21.md` (338) · `AUDITORIA-PENTE-FINO-2026-10-26.md` (seções de achado e de herdados).

**Lido EM PARTE, e esta linha existe para não afirmar leitura que não houve:** `ARQUIPELAGO.md` — a **seção 0**
inteira, a **1**, a **1.1**, a **1.2**, a **1.2-b** e a **2** linha a linha, mais a **19.4**, a **19.5**, a
**29.6** e a **29.7** por citação conferida. As outras seções **não** foram lidas linha a linha nesta passada.

**Lidos inteiros por quatro leitores auxiliares, e NENHUM achado deles entrou aqui sem eu remedir no disco:**
`PROMPT.md`, `ESTADO.md`, `VOZ.md` e `DESIGN.md` das seis ilhas · os cinco `bussola/dossies/*/` · as cinco
`bussola/rodadas/00*.md` · `bussola/cacados.md` · `ilhas/_modelo/`. Eles levantaram **46** candidatos; **13**
sobreviveram à remedição e estão abaixo.

**E três candidatos caíram porque o trecho citado NÃO EXISTE NO ARQUIVO** — linha e frase conferidas por `grep`
no `main` de hoje. Vai dito porque é a família que esta rotina mais paga: leitor auxiliar que cita de memória
produz achado que não tem onde ser consertado. Os demais caíram por já estarem cobertos por errata datada, por
serem prosa longa sem defeito, ou por o número estar certo quando remedido.

**Medido por régua, não lido:** 860 arquivos versionados · **7** cabeçalhos de `ESTADO.md` em `yaml.safe_load`
(7 parseiam, antes e depois das minhas edições) · **104** `dados/*.json` em `json.load` (**zero** quebrado, antes
e depois) · as **149** linhas de `bussola/cacados.md` que trazem o par (volume, R\$ por venda), com o produto
recalculado uma a uma · as ocorrências em claro dos três valores de token de Sync (nenhum valor transcrito).

---

## GRAVE — decisão tomada com base errada (3)

### 1. `bussola/cacados.md` — A COLUNA QUE MATA NICHO CARREGA **DUAS RÉGUAS**, E 91 DAS 149 LINHAS FORAM JULGADAS COM A BARRA NO DOBRO DA LEI EM VIGOR — **REGISTRADO POR PONTEIRO, PRECISA DO RAPHAEL**

**O trecho (três exemplos no mesmo volume, do mesmo arquivo):** `135 mil/mês → exigiria ≈ R$ 56 por venda em
top-3` (porcelanato, 30/11) · `135 mil/mês → exigiria ≈ R$ 57` (prateleira, 21/12) · **`135 mil/mês → exigiria ≈
R$ 113`** (porta de madeira, 10/12). E `90,5 mil/mês → R$ 84` (berço, 30/11; forro PVC, 21/12) contra
**`90,5 mil/mês → R$ 169`** (martelete e lixadeira, 14/12).

**A contradição, medida por script e não por amostra.** O produto `volume × R$ por venda` tem de ser **constante**
dentro de uma régua. Nas 149 linhas que trazem o par, ele é **≈ 15,3 milhões em 91 linhas** e **≈ 7,6 milhões em
45**.

**Qual é a lei, e ela está escrita em dois lugares.** A **0.9** da `BUSSOLA.md` (27/10/2026) põe o piso de
**R$ 10.000/mês** de comissão projetada e manda calculá-lo como *visitas/dia conservador × 1% × 30 × ticket
mediano × comissão mediana*. `bussola/medicoes/volume-cacada-2026-11-30.md:15` e `volume-cacada-2026-12-07.md:17`
escrevem a conta já fechada: *"o piso de R$ 10.000/mês da 0.9 exige volume × R$ por venda ≥ ≈ **7,6 milhões**"*,
no melhor caso (top-3, 18,7%, só o desconto de IA × 0,7). **Refeita por mim:**
10.000 × 30 ÷ (0,187 × 0,7 × 0,01 × 30) = **7,639 milhões**. **A base de 15,3 milhões é a mesma conta com um
desconto de ×0,5 a mais**, que é o método escrito em `volume-cacada-2026-10-29.md:10` (*"top-3, 18,7% × 0,5 ×
0,7"*). **As duas são métodos documentados. O que não é defensável é a mesma coluna apresentar as duas sem dizer
qual usou.**

**E há uma regressão datada, que é a metade sem leitura defensável.** A régua dos 7,6 milhões foi escrita em
**30/11/2026**, e as rodadas de **30/11, 03/12 e 07/12** a aplicaram. As de **10/12 e 14/12** voltaram à base
antiga — **16 nichos mortos com a barra de entrada no dobro de uma régua que já estava escrita no repositório** —
e as de 17/12, 21/12 e 24/12 voltaram para os 7,6 milhões. Não existe arquivo de medição para 10/12 nem para
14/12.

**Por que isto é GRAVE e não MÉDIO:** a coluna é o número que esta tabela apresenta como **motivo da morte do
nicho**, e `cacados.md` existe para que nicho morto **não seja testado de novo**. A Bússola lê este arquivo
minutos depois desta rotina. **O que NÃO afirmo, porque a tabela não publica o limiar contra o qual o número é
comparado:** que algum nicho teria sobrevivido. Afirmo que 91 das 149 linhas foram julgadas por uma régua que a
lei em vigor não é.

**O que fiz:** escrevi o ponteiro no topo do arquivo, com a aritmética das duas bases, os exemplos e a data da
regressão, e **não alterei uma linha da tabela**. **O que NÃO fiz, de propósito:** reescrever o número — pode
ressuscitar nicho, e ressuscitar nicho muda a ordem da fila, que é a linha que esta rotina não cruza. Os três
desfechos estão escritos no ponteiro, sem eu escolher: carimbar as 91 linhas com o método de 29/10 mantendo o
veredito; remedir as 16 de 10/12 e 14/12 pela régua em vigor; ou declarar que a base ×0,5 é a régua e corrigir a
0.9 e as três medições.

### 2. `ilhas/clubedomosaico/ESTADO.md` — DOIS ITENS DA LISTA "PRECISA DO RAPHAEL" FORAM DECLARADOS REMOVIDOS POR UMA AUDITORIA QUE NÃO OS REMOVEU, E ESTÃO LÁ HÁ **NOVE SEMANAS** — **CORRIGIDO**

**Os trechos, vivos no `main` de hoje:** *"**Trocar a linha `ilha:` do `foco.md`, ou dizer que a fila mudou.** A
`fila_decidida_pelo_raphael` diz `aquametria em foco de 10/10 a 16/10`, hoje é 12/10 e a linha `ilha:` ainda diz
`clubedomosaico`"* e *"**M10 do Pente Fino: a altura do cabeçalho, 84 ou 96 px** — o `DESIGN.md` diz 96 e está
sozinho contra três documentos"*.

**As duas condições estão fechadas, e isso é medição.** `foco.md` traz `ilha: rodametria`, `desde: 2026-10-27`,
decisão escrita dele, e o `historico:` do mesmo arquivo registra a passagem por `aquametria` e `jornadafly`. O
`DESIGN.md:36` traz a errata de **05/10/2026** e o `:38` diz hoje *"altura **~84 px**"* com logo de 52 px —
**nenhuma ponta diz 96**, e o item é de 09/10, **posterior** à correção.

**A parte que faz disto GRAVE, e ela é sobre esta rotina.** A **`AUDITORIA-PENTE-FINO-2026-10-26.md` declarou os
dois CORRIGIDOS** — achado 17 (*"CORRIGIDO: a condição fechou há 12 dias"*), achado 18 (*"CORRIGIDO: estava
fechado quatro dias antes de o item ser escrito"*), o M10 listado como *"FECHADO HOJE"* na tabela de herdados — e
escreveu, na observação de processo: *"a lista «Precisa do Raphael» do `ESTADO.md` da clubedomosaico tinha, hoje,
**dois** itens cuja condição já havia fechado (…) e **os dois saíram nesta passada**"*. **Medido hoje:**
`git show --stat a56f98e` devolve **`1 file changed`**, e o arquivo é a própria auditoria;
`git log --since=2026-10-25 --until=2026-10-28 -- ilhas/clubedomosaico/ESTADO.md` não devolve **nenhum** commit.
**O relatório descreveu um conserto que não houve, e nove semanas de leitores confiaram nele.**

**O que isso custava:** a lista "Precisa do Raphael" é curta de propósito e é onde ele decide. Dois dos itens dela
não tinham decisão a tomar, e empurravam para baixo os que têm — entre eles religar o Sync, que é o achado 6 desta
semana.

**O que fiz:** risquei os dois pela 28.4 (texto original de pé) e escrevi o ponteiro com os três commits nomeados.
**Não toquei em mais nada da lista.**

### 3. `ilhas/rodametria/PROMPT.md` (bloco 4b, **ABERTO**) — A PREMISSA MEDIDA DO ÚNICO ITEM DE FILA QUE SOBROU MORREU EM 09/12, E QUEM O LER DECIDE SOBRE UM MUNDO QUE ACABOU — **CORRIGIDO (ponteiro) + a decisão fica para a leitura semanal**

**O trecho:** *"**A pergunta, para quem tiver o painel aberto:** com `primeira_indexacao: null` e **0 impressão**,
a home **não tem posição a perder** — e é a janela mais barata que vai existir para mexer no título."*

**A contradição é com o disco, duas vezes.** `ilhas/rodametria/ESTADO.md:758` traz
`primeira_indexacao: 2026-11-11 # PREENCHIDO PELA LEITURA SEMANAL DE 09/12/2026`; e
`ilhas/rodametria/dados/search-console-2026-12-23.md` traz, na tabela de páginas,
`| / | 4.0 | 1 | 0 | 4-10 |`. **A home tem posição 4,0 e tem impressão.** Ela tem, sim, posição a perder, e esta
não é mais "a janela mais barata que vai existir".

**Por que GRAVE:** o bloco 4b é **item não riscado**, e a fila de construção desta ilha — a ilha em foco total e
absoluto desde 27/10 — tem só ele e o bloco 5. É a próxima decisão de produto a ser tomada aqui, e a premissa que
a sustenta é de antes de 09/12.

**O que fiz:** ponteiro acima do trecho, com os dois números medidos. **O que NÃO fiz:** dizer se a troca do
`<title>` da home continua valendo — isso é a leitura semanal que diz, com a série na mesa, e não o auditor.
*(As ocorrências de `primeira_indexacao: null` nas linhas 1823 e 2675 do mesmo arquivo estão dentro de blocos
`ENTREGUE EM`/despacho datado e são registro histórico: não são defeito.)*

---

## MÉDIO — regra inconsistente, sem decisão contaminada (7)

### 4. `bussola/dossies/camametria/` e `bussola/dossies/pneumetria/` — OS DOIS DOSSIÊS DIZEM QUE FALTA O VOLUME E QUE "A DECISÃO SERÁ DE MINUTOS"; O VOLUME FOI MEDIDO EM 27/10 E MATOU OS DOIS NICHOS — **CORRIGIDO NOS DOIS + a linha `pendente` da `fila.md` é dele**

**Os trechos:** *"este dossiê tem tudo pronto *menos* as duas medições que só o Raphael faz logado. Ele existe
para que, no dia em que essas duas sessões logadas acontecerem, a decisão seja de minutos"* (pneumetria) e o
carimbo gêmeo da camametria, *"a trava de **1.000 visitas/dia de intenção de compra** exige volume medido no
Planejador, e a rodada 008 **não alcançou o Planejador**"*.

**A contradição, com o arquivo que a Bússola lê na mesma passada.** `bussola/cacados.md` traz, nas linhas de
**27/10/2026**: *"pneumetria (compressor e ferramenta pneumática) | 3.0-d (…) | ponte ≈ 230 buscas/mês;
`compressor de ar` 110 mil tomada"* e *"camametria (lençol por medida e aba) | 3.0-d (volume) | universo medido ≈
130 mil/mês → teto ≈ 810 visitas/dia"*. **Medido hoje com `grep` nos quatro arquivos das duas pastas: zero linha
menciona 27/10, "caçado" ou "reprovado".** A decisão não é "de minutos" — ela foi tomada há dois meses, e o
dossiê não sabe.

**E a segunda metade, que é a quarta e a quinta ocorrência de uma frase já corrigida duas vezes.** Os dois
carimbos chamam a **3.0-d.1 de eliminatória**, e a **0.9** da `BUSSOLA.md`, de 27/10/2026, diz textual *"A 3.0-c.1
e a 3.0-d.1 (1.000 visitas/dia) **deixam de ser eliminatórias**"*. A `bussola/fila.md` recebeu ponteiro disto em
**16/11** e outro em **21/12** — e o de 21/12 abre dizendo, com estas palavras, que a correção de 16/11 *"não
perguntou ao disco quem mais afirmava o mesmo"*. **Perguntou ao arquivo, não ao disco: as duas pastas de dossiê
ficaram de pé, mais a linha 58 do `DOSSIE.md` da camametria.** É a terceira passada seguida em que a mesma frase
sobrevive a quem foi consertá-la.

**O que fiz:** ponteiro no topo dos dois dossiês, com as duas metades e a citação da 0.9, e um ponteiro curto nas
duas linhas de dossiê do fim da `bussola/fila.md`, que seguem publicando `pendente — portão 3.0-d aberto`.
**O que NÃO fiz:** mudar o veredito nem trocar a palavra `pendente` — está na lista PRECISA DO RAPHAEL abaixo.

### 5. `ilhas/clubedomosaico/PROMPT.md:425` — A FRASE DIZ "**0 SEM `url_produto`**" E A PARÊNTESE DA MESMA ORAÇÃO DIZ "**19 EM 4**" — **CORRIGIDO**

**O trecho:** *"Por contraste, os cinco `materiais-*.json` têm 43 itens, **0 sem piso e 0 sem `url_produto`**
(degraus: 1 em 1, 4 em 2, 19 em 3, 19 em 4) — o defeito não é o banco da ilha, é um segundo banco que nenhum
portão lê"*.

**A contradição é com a ferramenta da própria ilha, e é interna à frase.**
`python3 ferramentas/contar-piso-de-compra.py .` imprime `sem url_produto .... 19 (25.4)` e, duas linhas abaixo,
`sem url_produto == degrau 4: os dois conjuntos batem, 19 a 19`. **O `19 em 4` que a frase acabou de escrever É o
conjunto sem `url_produto`.** Os cinco bancos não mudam desde **13/10/2026** (`git log -1` em cada um), então a
frase já era falsa quando foi escrita. O `:786` e o `:333` do mesmo arquivo trazem os números certos.

**O que isto sustentava:** a oração seguinte, *"o defeito não é o banco da ilha"*. O defeito do segundo banco é
real e maior — 58 intestáveis seguem 58 —, mas o banco desta ilha **também** tem 19 itens sem ficha. Pela 25.4-b.4
eles são dívida de mercado com causa escrita, o que é diferente de **zero**.

### 6. `ilhas/clubedomosaico/PROMPT.md:211` e `ESTADO.md:406` — "SYNC v1.1.5 = SNIPPET **#5**, ATIVO" ESTÁ TROCADO DESDE 19/11, E É A LINHA QUE QUEM FOR RELIGAR O SYNC ABRE PRIMEIRO — **CORRIGIDO NOS DOIS**

**Os trechos:** *"Snippet \"Clube do Mosaico Sync\" **v1.1.5 = snippet #5** do Code Snippets, ATIVO desde
11/09/2026"* e *"Snippet de Sync: \"Clube do Mosaico Sync\" **v1.1.5, snippet #5**, ATIVO"*.

**A contradição é com o vizinho que mediu no wp-admin.**
`camada-do-site/rotas-fora-do-repositorio.md:40` registra, com sessão de administrador e `sha256`, que **o `#5` é
o Sync 1.2.0** — o que roda, com o interruptor `CLUBEDOMOSAICO_SYNC_LIGADO` — e que a **1.1.5 é o `#15`, "BACKUP
19-11-2026 — Sync v1.1.5 original (NAO ATIVAR)"**, desativado. **Conferido por mim no repositório:**
`snippets/clubedomosaico-sync.php:47` declara `1.1.5` e `camada-do-site/clubedomosaico-sync-1.2.0-no-ar.php:54`
declara `1.2.0`.

**Por que importa esta semana:** **religar o Sync é o item 4 da lista PRECISA DO RAPHAEL**, e o Sync está
desligado há **39 dias**. Quem for religar abre o `PROMPT.md` e o `ESTADO.md` primeiro e lê o número de snippet
errado — com a etiqueta "NAO ATIVAR" no snippet que os dois documentos indicam.

### 7. `ilhas/robometria/PROMPT.md` — O CRITÉRIO PRÉ-REGISTRADO DA 1.2-b.4 PENDE DE UMA LEITURA QUE **NUNCA EXISTIU**, E ESSA É A CAUSA DE O DESFECHO NÃO PODER SER ESCRITO — **CORRIGIDO (ponteiro) + PRECISA DO RAPHAEL**

**O trecho, em duas ocorrências no mesmo arquivo:** *"**A LEITURA DE 30/09 FIXA O NUMERO DE CORTE**, e o fixa com
DUAS referencias na mesa (…) Fixar corte hoje, com 11 impressoes, seria inventar."*, acima de
*"As leituras que contam sao **23/09, 30/09, 07/10 e 14/10** — quatro pontos, e nenhum a mais"*.

**Medido, não presumido.** `ls ilhas/robometria/dados/search-console-*.md` devolve `2026-09-23`, `2026-10-07`,
`2026-10-14`, `2026-10-21` (…) e **nenhum `2026-09-30`**. A série de `dados/indexacao.md` tem linhas de 10/09,
16/09, 23/09 e **07/10** — **sem 30/09**. E `git log` de 28/09 a 03/10 traz só uma ronda diária técnica.

**O que isto acrescenta ao herdado, e é a razão de ele nunca fechar.** A errata do Pente Fino de 21/12 registrou
que o calendário venceu e que nenhum dos três desfechos foi escrito. **Ela não registrou que o ponto que fixava o
número de corte não aconteceu.** Os três desfechos — (a) volta ao investimento, (b) manutenção, (c) arquivada —
estão sem **portão numérico nenhum desde o dia 1**, e não por desleixo da leitura semanal: o insumo que o próprio
critério nomeia nunca foi produzido. É classe 3, regra impossível de obedecer.

**Por que o desfecho continua sendo dele:** escolher o corte agora é escrever critério **depois** do dado, que é
exatamente o que esta seção proíbe com todas as letras (*"criterio escrito depois do dado e criterio dobrado para
caber no dado que veio"*). O ponteiro nomeia a ausência e **não escolhe**.

### 8. `ilhas/robometria/PROMPT.md:106` — "A **QUINTA** MEDIÇÃO" ACIMA DE UMA LISTA DE QUATRO, E A 19.4(b) CITADA COMO SE DISSESSE CINCO QUANDO DIZ **SEGUNDA** — **CORRIGIDO**

**O trecho:** *"É A **QUINTA MEDIÇÃO** COM O NÚMERO PARADO EM ZERO (…) Medições: 30/11, 07/12, 16/12, 21/12 (não
medida, ilha fora da janela) e hoje. **E A PARTIR DESTA RONDA ELE DEIXA DE SER RECONFERIDO E PASSA A SER SÓ
DESPACHO, pela 19.4(b):** defeito que volta **cinco vezes** na mesma página não é defeito"*.

**As duas metades estão erradas, e a segunda é com o contrato.** A própria lista traz quatro medições (30/11,
07/12, 16/12 e 23/12) mais uma **não-medição declarada**; o `:199` de 07/12 escreve *"É A SEGUNDA MEDIÇÃO DO MESMO
NÚMERO"* e o `:168` de 16/12 escreve *"REMEDIDO PELA QUARTA VEZ"* sobre três — **o ordinal vem adiantado de um
desde o começo da série**. E o texto da 19.4(b) (`ARQUIPELAGO.md:697`) é: *"**Segunda vez vira despacho** — se o
MESMO defeito voltar na mesma página, a Sentinela para de consertar e despacha."*

**O que isso muda no veredito, e é menos do que parece:** a aposentadoria do reteste não está uma medição **cedo**,
está **três tarde** — pela letra da regra este item devia ter virado só-despacho em 07/12. **A decisão de aposentar
está certa; errada é a contagem e a citação que a justificam.** Por isso MÉDIO e não GRAVE.

### 9. `ilhas/robometria/PROMPT.md:112` — "`dateModified` EXISTE EM **8** DAS 14" ACIMA DE UMA LINHA QUE CONTA **SETE**, DUAS VEZES — **CORRIGIDO**

A lista de quem tem traz sete endereços e os chama, no próprio texto, de *"**as sete** com `2026-11-20`"*; a lista
de quem **não** tem traz sete; 7 + 7 = 14, que é o `urls_publicadas` desta ilha. **O título é a única ponta que
diz 8.** O veredito do item não muda: as duas páginas de maior intenção seguem sem o campo. É a família do
*"6 dos 7 fabricantes"* acima de uma lista de oito, corrigido em 21/12.

### 10. `ilhas/rodametria/ESTADO.md:3534` — "A ÚNICA CURA QUE JÁ DISPAROU" É AFIRMAÇÃO UNIVERSAL EM TEMPO PRESENTE, E O CABEÇALHO DO MESMO ARQUIVO A DESMENTE — **CORRIGIDO**

**O trecho:** *"A única cura que já disparou escreveu **uma** linha, às 16:25Z de 12/11/2026, e em **21 horas**
ela já não estava no log — medido em 13/11/2026."*

Os quatro campos do contador, no cabeçalho deste mesmo arquivo (linhas 1028 e 2613, e `REGISTRO.md:19`), trazem
`episodios_vistos` **17** e `reposicoes_da_cura` **12**; `dados/consertos.md` tem **13** linhas de cura da porta.
**A data *"medido em 13/11/2026"* data a medição das 21 horas, não a universalidade da oração** — e por isso ela
não é errata deste ponto. O que a frase ainda acerta, e é o motivo de a seção existir: a janela de 15 linhas do
`/status` rola a cada desembarque, então a série só existe no repositório.

---

## BAIXO (3)

### 11. `ilhas/rodametria/ESTADO.md:5` — O COMENTÁRIO VIVO DE `piso` AINDA AFIRMA `primeira_indexacao null`, E A LINHA 758 DO MESMO CABEÇALHO DIZ 11/11 — **CORRIGIDO**

A correção de **04/12/2026**, registrada no próprio comentário, mexeu **só no número de URLs** (de 10 para 12) e
deixou a oração *"e primeira_indexacao null"* descrevendo o mundo anterior a **09/12**, quando a leitura semanal
preencheu o campo com `2026-11-11`. É, letra por letra, a família que o próprio comentário nomeia duas orações
adiante (*"numero velho lido como fato e o defeito que a secao 4 nomeia"*). O resto da linha continua certo: 12
URLs contra as 40 da 21.1.

### 12. `ilhas/jornadafly/PROMPT.md` — QUATRO NÚMEROS DE ESTADO SÃO OS DE **ANTES** DA CARGA QUE A FRASE DIZ SEREM DE DEPOIS — **CORRIGIDO (ponteiro)**

**O trecho:** *"(**224 estados, 180 com conta, 60 linhas de tabela** depois da carga de 27/10/2026,
`publicar: false`)"*. Lido hoje no `resumo` de `dados/f1-respostas.json` com `json.load`: **`estados` 238 ·
`estados_com_conta` 192 · `linhas_da_tabela` 64**. O JSON foi reescrito em **27/10 às 19h18Z**, depois do commit
que escreveu esta linha no mesmo dia. **Na mesma família, medidos:** a F2 é citada como *"3.077 estados servidos,
197 gravados"* e o arquivo traz **3.846** e **246** — o ponteiro de 27/10 no `:104` cobre o 3.077 e **não** cobre o
197; a F3 é citada como *"os 1.038 estados"* no `:88` e o arquivo traz **1.801**; e *"74 parágrafos de dobra"*
(`:213` e `ESTADO.md:152`) são **78** em `dados/artigos-ancora.json`. **As 44 linhas de tabela, as 14 perguntas de
FAQ e os sete números de `experiencias.json` batem.** BAIXO porque a ilha tem `publicar: false` em todos os bancos
e nada disto está no ar.

### 13. `bussola/BUSSOLA.md:296` e `bussola/rodadas/006.md:201` — "**TRINTA E UM** NOMES NOVOS" ACIMA DE UMA LISTA DE **35** — **CORRIGIDO NOS DOIS**

Contados por script sobre as linhas 296 a 322 da `BUSSOLA.md`, extraindo os nomes entre crases: **35 domínios
distintos**, e **nenhum** deles aparece antes da linha 296 — logo os 35 são novos. Mesma família do *"6 de 7"*;
aqui o erro é de **quatro para menos** e não muda veredito nenhum, porque a lista é um reconhecedor de molde e
não um portão.

---

## O QUE VERIFIQUEI E **NÃO** É ACHADO (para não gastar passada reconferindo)

- **Três candidatos caíram porque o trecho não existe no arquivo**, e vale dito: um leitor auxiliar reportou
  `PROMPT.md:425` da clubedomosaico dizendo *"0 sem piso e 0 sem `url_produto`"* **junto com** uma repartição
  *"19 sem, todos degrau 4 (10/5/2)"* na mesma linha, e `ESTADO.md:6` como achado novo. Conferido por `grep` no
  `main`: a primeira frase existe (**achado 5**), a repartição mora no `:333` e é outro trecho (**corrigido no
  achado 5 e no ponteiro do `:333`**), e a terceira já está nomeada por `dados/PAINEL.md`. **Leitor auxiliar que
  cita de memória produz achado que não tem onde ser consertado** — é por isso que nada entra aqui sem remedição
  minha no disco.
- **Os 7 cabeçalhos de `ESTADO.md` parseiam em `yaml.safe_load` e os 104 `dados/*.json` passam em `json.load`** —
  medido **antes e depois** das 22 edições desta passada, porque duas delas caem dentro de cabeçalho YAML.
- **A aritmética dos cinco dossiês fecha**, refeita por script: `M = 2,2·log10(R$) − 0,07`,
  `S = 0,85·S_par + 0,15·S_com`, `Facilidade = 0,6S + 0,4P`, `Retorno = 0,4M + 0,3D + 0,15R + 0,15A`, média
  harmônica, e **46 pares de contraste WCAG nas cinco paletas, todos ao centésimo**.
- **A correção de 21/12 do *"6 dos 7 fabricantes"* pegou nos cinco lugares** — `rodadas/005.md:82`, `fila.md:387`,
  `som-automotivo/DOSSIE.md:20` e `:26`, `ohmetria/PROMPT.md:114` —, **sem sexta ocorrência**.
- **`bussola/fila.md` está coberta no "eliminatório"**: os três pontos (linhas 26, 83 e 606) têm ponteiro datado de
  16/11 ou 21/12. Quem ficou de fora foram as **pastas de dossiê** — achado 4.
- **Caminhos citados e inexistentes:** `pauta.md` segue em **zero** na árvore, citado por **16** arquivos
  (eram 14) — herdado 7, sem mudança estrutural.
- **A aquametria está certa agora:** `PROMPT.md:115` diz *"segue na revisão **138**, a mesma de **06/11**"* e o
  `manifest.json` traz `revisao: 138`, `atualizado_em: 2026-11-06`. A frase gêmea errada está no `:187` **com a
  errata datada no `:186`**. O achado 1 de 21/12 está pago.

---

## HERDADOS QUE CONTINUAM ABERTOS — PRECISA DO RAPHAEL (19)

Nenhum foi reaberto para discussão; os que dão para medir da nuvem foram **remedidos** hoje.

| # | o que é | herdado de | semanas | medido hoje |
|---|---|---|---|---|
| **novo** | **as duas bases da coluna de `cacados.md`** (achado 1) — carimbar as 91 linhas, remedir as 16 de 10/12 e 14/12, ou corrigir a 0.9 | **28/12** | **0** | 91 linhas em ≈15,3 M e 45 em ≈7,6 M, de 149 |
| **novo** | **a palavra `pendente` nas duas linhas de dossiê da `fila.md`** (achado 4) — os dois nichos foram caçados em 27/10 | **28/12** | **0** | `fila.md:578-579`, as duas com ponteiro escrito hoje |
| 4 | **clubedomosaico fora da fábrica com `bloqueada_por: null`** | 30/11 | **4** | sem mudança: `estado: nascendo`, manifest na revisão **94** (12/11). **39 dias** de Sync desligado (eram 32). O achado 6 de hoje tira o último obstáculo de leitura: o número de snippet para religar estava errado nos dois documentos de entrada |
| 51 | **o desfecho da `ohmetria`** — a 1.2-b.4 pede critério com três desfechos que esta ilha nunca recebeu | 16/11 | **6** | sem mudança: `ultima_execucao: 2026-09-15T11:17Z` — **104 dias**, a mais antiga do arquipélago |
| 52 | **a regra de processo da 3.x** — "regra nova fecha a velha no mesmo commit" | 16/11 | **6** | **não inserida**, como manda a regra de regra nova de política. Os achados 2 e 4 desta semana são o caso dela outra vez |
| 7 | a 0.8 fecha o portão 4 para nicho de SERVIÇO e as seções 2 e 3 da `BUSSOLA.md` o mantêm aberto | 16/11 | **6** | sem mudança — `BUSSOLA.md` **zero** commits de conteúdo na janela. Relidas hoje as três: a §2 aceita *"serviço com preço e condição publicados por quem opera"*; a 0.8 exige *"7 de 10 produtos na Shopee"*. Para serviço não existem 7 produtos na Shopee |
| 8 | a 0.6 diz que a SERP vista no Chrome dele satisfaz a 30.8; a 30.8 exige olhos | 16/11 | **6** | sem mudança |
| 53 | **`/para-lojas/` é a sexta página de raiz da rodametria e a 16.1 nomeia cinco** | 07/12 | **3** | sem mudança; o despacho segue exemplar (dois desfechos escritos, nada decidido por conta própria) |
| 36 | `jornadafly/VOZ.md` manda um lockup que o `DESIGN.md` declarou descartado | 12/10 | **11** | sem mudança nos dois, **e nas duas cópias** (ilha e dossiê, byte-idênticas por `diff`). `DESIGN.md:44` segue mandando pintar "FLY" com `--sinal` e o `:34` segue dizendo *"Ninguém pinta FLY de azul"* |
| 37 | o `alicate` da clubedomosaico tem três endereços para a mesma camada | 21/09 | **14** | **cresceu de novo**: `alicate-para-mosaico` em **32** arquivos (eram 22), `alicates-e-corte` em **16** (eram 8), `materiais/alicates` em **12** (eram 4) |
| 38 | a 16.6 escrita no `PROMPT.md` da clubedomosaico proibiria as páginas que a §30 autorizou | 12/10 | **11** | sem mudança — **4** citações da 16.6 naquele arquivo |
| 39 | M9 — a camada de coleção da Loja tem três desenhos de URL escritos e um publicado | 21/09 | **14** | sem mudança; mexe em peça da mãe dele |
| 40 | `/metodologia/` na raiz: a §21.7 a exclui por nome da família das cinco | 14/09 | **15** | sem mudança |
| 41 | oito subseções mandam toda ilha ganhar um portão que a §31.2 proíbe criar | 26/10 | **9** | sem mudança no alcance |
| 42 | a §31.6 manda item de prioridade alta abaixo de 7 em 10, e o despacho de 21/10 declarou que não é | 26/10 | **9** | sem mudança |
| 43 | o `esquema-banco.json` da jornadafly não exige o piso que a §25.2 declara inegociável | 05/10 | **12** | sem mudança no dado: `experiencias.json` segue **0 de 6** com `url_busca` e **6 de 6** com `url_busca_produto`; `publicar: false` em todos os arquivos e a ilha **não tem `manifest.json`**. A causa (linha do `PROMPT.md`) foi corrigida em 21/12 |
| 44 | o `esquema-banco.json` da ohmetria declara `url_busca.obrigatorio: false` | 26/10 | **9** | sem mudança, conferido no JSON: `"url_busca": {"tipo":"url","obrigatorio": false …}` contra a 25.2 |
| 45 | **SEGREDO** — token do Sync em texto puro | 14/09 | **15** | **estabilizou pela OITAVA medição seguida: 16 ocorrências em 4 arquivos, 3 ilhas** (aquametria `REGISTRO.md` 12 e `PROMPT.md` 1, clubedomosaico `PROMPT.md` 2, robometria `PROMPT.md` 1), idêntico a 26/10, 16/11, 23/11, 30/11, 07/12, 14/12 e 21/12. A rodametria **não** tem token no repositório. Rotação segue sendo o único conserto real. **Nenhum valor escrito aqui nem em commit.** As duas coisas baratas seguem não feitas: `.gitignore` com **5 linhas** e **zero** menção a `.env`, `*.pem`, `*.key` ou JSON de conta de serviço; `ilhas/_modelo/PROMPT.md` com **zero** menção a segredo, token ou credencial |
| 46 | **SEGREDO** — o e-mail pessoal da artesã em arquivo versionado | 14/09 | **15** | **não cresceu: 29 ocorrências em 9 arquivos**, entre eles `snippets/clubedomosaico-leads.php` e `snippets/clubedomosaico-atelie.php`. Dado pessoal de terceiro: **registro, não conserto** |
| 48 | `ilhas/ohmetria/ESTADO.md` sem `ultima_ronda` e sem `bloqueada_por` | 16/09 | **15** | **é a única dos sete** que falha na régua de presença da §2, e falha nos dois. *(Na mesma medição: `clubedomosaico` segue com `primeira_indexacao: desconhecida`, que não é "data ou null" como a 21.6 pede, e com `urls_publicadas: 44` contra as 105 do sitemap — divergência que o `dados/PAINEL.md` nomeia e o `ESTADO.md` não)* |
| 49 | a régua de presença da §2 não cobre os dois campos que a §21.6 exige | 26/10 | **9** | sem mudança |
| 50 | `dados/PAINEL.md` escreve narrativa, que a §23.3 proíbe | 12/10 | **11** | sem mudança. **Continua sendo a tensão mais antiga sem desfecho escrito** |
| 7 | **`pauta.md` nunca existiu** e o terceiro nível da malha depende dele | 21/12 | **1** | **zero** na árvore, citado por **16** arquivos (eram 14) |

**Resolvido desde 21/12: um, e por consequência.** O achado 6 desta semana fecha o obstáculo de **leitura** do
herdado 4 — quem for religar o Sync agora lê o número de snippet certo. A decisão de religar continua sendo dele.

---

## O PADRÃO

1. **Onze dos treze achados têm uma forma só, e ela não é "regra errada": é NÚMERO OU FRASE QUE NUNCA FOI
   PERGUNTADO AO DISCO QUE ELE RESUME.** No 5 e no 9, a contradição está **dentro da própria oração** — "0 sem
   `url_produto` (… 19 em 4)" e "8 das 14 (… as sete …)" —, e bastava somar a parêntese. No 1, duas réguas convivem
   numa coluna de 149 linhas e ninguém multiplicou volume por R\$. No 8, um ordinal adiantado de um sobreviveu
   quatro rondas e virou citação errada do contrato.
2. **E o defeito mais caro da semana é de autoria desta rotina, pela segunda semana seguida.** O achado 2 é uma
   auditoria que **escreveu "CORRIGIDO" para um conserto que o próprio commit não contém** — `a56f98e`, `1 file
   changed`, o arquivo sendo a própria auditoria. Em 21/12 foram duas correções do Pente Fino que criaram o
   defeito; hoje é uma que **relatou** o conserto sem fazê-lo, e nove semanas de leitores confiaram no relatório.
   **O achado 4 é o terceiro andar do mesmo:** o ponteiro de 21/12 abre dizendo que a correção de 16/11 "não
   perguntou ao disco quem mais afirmava o mesmo" — e perguntou ao **arquivo**, não ao disco, deixando duas pastas
   de dossiê de pé.
3. **Os dois relatórios anteriores já propuseram a regra que teria pego sete destes.** Ela não foi inserida, e não
   deve ser por mim. O caso desta semana é mais forte que o de 21/12 em espécie, não em grau: lá a correção foi
   incompleta; **aqui ela foi apenas declarada.**

**TEXTO PROPOSTO, e NÃO inserido** (caberia como **20.7-b**, ou na 3.x que o herdado 52 propõe — quem decide é o
Raphael; é o texto de 14/12 e 21/12 com o caso novo, e com uma segunda metade que os dois não tinham):

> **20.7-b QUEM CORRIGE UM NÚMERO OU DESMENTE UMA FRASE PERGUNTA AO DISCO QUEM MAIS A AFIRMA, ANTES DE FECHAR — E
> PROVA O CONSERTO NO COMMIT.**
> **(a)** Um `git grep` da frase ou do número corrigido, **no repositório inteiro**, e cada ocorrência fora do
> arquivo corrigido vira uma linha do fecho — consertada, ou nomeada com o motivo de não ter sido. Não é releitura
> do documento: é uma pergunta ao disco, e custa dez segundos. *(O caso que paga esta metade é de 21/12/2026: o
> ponteiro que a invocava perguntou ao `bussola/fila.md` e não ao disco, e duas pastas de dossiê que afirmavam a
> mesma frase sobreviveram mais uma semana — no arquivo que a Bússola lê para pontuar.)*
> **(b)** **Relatório que escreve "CORRIGIDO" nomeia o arquivo alterado, e o commit que fecha a passada contém
> esse arquivo.** Um `git show --stat` do próprio commit, conferido antes de declarar, e **`1 file changed` com o
> relatório sendo o único arquivo é prova de que nada foi consertado.** *(O caso que paga esta metade é de
> 26/10/2026: a `AUDITORIA-PENTE-FINO-2026-10-26.md` declarou dois itens CORRIGIDOS e escreveu "os dois saíram
> nesta passada"; o commit `a56f98e` tem `1 file changed`, e os dois itens estavam na lista de decisões do Raphael
> **nove semanas depois**.)*
> Vale para contrato, despacho, painel, registro de ilha e **relatório de auditoria**.

---

## FECHO

**Lidos 6 arquivos inteiros por mim e 10 seções do contrato; os documentos das seis ilhas, os cinco dossiês e as
cinco rodadas lidos inteiros por quatro leitores auxiliares, com os 13 achados remedidos por mim no disco antes de
entrarem aqui, e três candidatos descartados por não existirem no arquivo.** **22 edições aplicadas em 12
arquivos**, todas por ponteiro datado com o texto original de pé pela 28.4, e os 7 cabeçalhos YAML e os 104 JSON
reconferidos depois. **Uma linha de `bussola/cacados.md` não foi tocada**, de propósito: 91 das 149 linhas daquela
tabela foram julgadas com a barra no dobro da régua em vigor, e remediá-las pode ressuscitar nicho — que é a ordem
da fila, e a ordem da fila é dele.
