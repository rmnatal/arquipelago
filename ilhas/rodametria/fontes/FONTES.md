# AS QUATRO FAMÍLIAS DO `DESIGN.md`, GUARDADAS EM BYTE NESTA PASTA

**Escrito em 07/12/2026 pela Fundação, para fechar o item 2 do despacho da Sentinela de 07/12.**

## Por que esta pasta existe

O portão de pixel desta ilha (`ferramentas/conferir-32-5-no-navegador.mjs`) mede a altura das páginas
a 390 px, e **a altura depende da fonte**: medido em 30/11/2026, a mesma home deu **1.366 px** com as
fontes do `DESIGN.md` carregadas e **1.457 px** com `fonts.gstatic.com` abortado — **91 px**, contra um
teto de 1.400 da 32.5. A fonte reserva do navegador é mais larga que a Barlow Semi Condensed, quebra
mais linha e deixa a página mais alta. **A mesma página passava ou reprovava pela lista de domínios
permitidos da nuvem que media**, e foi isso que fez o portão sair `NAO SABIDO` nas rondas de 30/11,
02/12, 04/12 e 07/12.

Guardar os bytes aqui tira a medição dessa dependência: **o portão intercepta a rota da folha do
Google e serve estes arquivos**, então ele mede o mundo do visitante mesmo numa nuvem com a parede
fechada. É a saída que o item 2 do despacho chama de "a que não precisa de ninguém".

## Procedência de cada arquivo

A tabela abaixo é **prosa do que `fontes.json` afirma**, e quem decide é o JSON — o portão lê o JSON,
nunca esta tabela (20.7: fonte usada e nunca copiada).

| Arquivo | Família | Peso | Bytes | Papel no `DESIGN.md` |
|---|---|---|---|---|
| `alfa-slab-one-400-latin.woff2` | Alfa Slab One | 400 | 19.052 | nome da marca, só na assinatura |
| `barlow-400-latin.woff2` | Barlow | 400 | 22.196 | texto de corpo |
| `barlow-600-latin.woff2` | Barlow | 600 | 22.772 | ênfase e a linha `MOBILIDADE ELÉTRICA` |
| `barlow-semi-condensed-700-latin.woff2` | Barlow Semi Condensed | 700 | 23.244 | títulos — a família que mede a altura |
| `jetbrains-mono-500-latin.woff2` | JetBrains Mono | 500 | 21.832 | número e unidade, com `tabular-nums` |

- **Origem:** `fonts.gstatic.com`, pelas URLs que a própria folha do ar declara — a `css2?family=...` que
  o HTML desta ilha carrega, lida com User-Agent de Chrome para vir em `woff2`. A URL exata de cada
  arquivo, o `sha256` e os bytes estão em `fontes.json`.
- **Data:** baixados em **2026-12-07**, da nuvem do Claude Code, no dia em que o egresso desta nuvem
  **abriu** para `fonts.gstatic.com` (ver a sonda da 20.16 no `REGISTRO.md` desta data).
- **Subconjunto:** `latin`, e não `latin-ext`. O `unicode-range` do `latin` do Google Fonts cobre
  `U+0000-00FF`, logo cobre `á é ê ã ç` do português; o `latin-ext` começa em `U+0100` e nenhuma das 12
  páginas desta ilha tem um caractere dele.
- **Licença:** as cinco são **SIL Open Font License 1.1** (Alfa Slab One, Barlow, Barlow Semi Condensed e
  JetBrains Mono), que permite redistribuir o arquivo. **Nada aqui vai ao ar:** estes bytes só são
  servidos dentro do navegador do portão, por interceptação de rota, e o site continua carregando as
  fontes do Google como sempre.

## O que pode envelhecer, e quem vigia

**O risco deste atalho é medir uma fonte que a página não pede mais.** Se o `DESIGN.md` trocar uma
família, ou se o Google publicar uma revisão nova (o `v21`/`v13`/`v16`/`v24` nas URLs), estes arquivos
continuariam servindo o mundo de ontem **com cara de medição** — a mesma família de defeito que a 20.12
nomeia em arquivo gerado.

Quem vigia é `ferramentas/conferir-fontes-guardadas.py`:

- **sem rede** (`--autoteste`): os cinco arquivos existem, têm a magia `wOF2`, batem byte e `sha256` com
  o `fontes.json`, e as **quatro** famílias que o portão de pixel exige estão cobertas;
- **com rede** (`--no-ar`, na bancada): a folha `css2` do ar é lida de novo e as URLs `latin` dela são
  comparadas com as de `fontes.json`. Divergência **REPROVA**, nomeando o arquivo e a URL nova.
