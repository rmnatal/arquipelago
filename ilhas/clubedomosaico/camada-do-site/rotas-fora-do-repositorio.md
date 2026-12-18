# AS ROTAS REST QUE O SITE SERVE E QUE ESTE REPOSITÓRIO NÃO REGISTRA (medido em 18/12/2026)

Lido em `https://clubedomosaico.com.br/wp-json/clubedomosaico/v1`, o namespace desta ilha serve **12 rotas**:

```
/clubedomosaico/v1            /clubedomosaico/v1/status      /clubedomosaico/v1/sync
/clubedomosaico/v1/token      /clubedomosaico/v1/rotas       /clubedomosaico/v1/pecas
/clubedomosaico/v1/loja       /clubedomosaico/v1/atelie      /clubedomosaico/v1/loja-redirecionamentos
/clubedomosaico/v1/loja-frente  /clubedomosaico/v1/loja-indice  /clubedomosaico/v1/atualizador
```

**QUATRO delas não aparecem em nenhum `snippets/*.php` deste repositório**, procuradas pelo nome:

| rota | existe no repositório? | o que se sabe dela, medido |
|---|---|---|
| `loja-indice` | **não** | responde **200** com **19.518 bytes** de JSON — a lista `[{t,u,c}]` que alimenta a busca instantânea da `cdml-barra` |
| `loja-frente` | **não** | não medida (exige sessão ou não foi aberta) |
| `loja-redirecionamentos` | **não** | não medida |
| `atualizador` | **não** | responde **401** `rest_forbidden` sem sessão |

**A PERGUNTA QUE ESTE ARQUIVO ABRIU ÀS 14h0xZ FOI RESPONDIDA ÀS 17h3xZ DO MESMO DIA, DENTRO DO wp-admin — E A RESPOSTA É A BOA.**

A dúvida era: o PHP que registra essas quatro rotas está num snippet **separado** (e aí o Sync nunca encosta nele) ou **dentro de um dos 9 que o Sync sobrescreve** (e aí a primeira revisão nova apagaria a busca do topo do site)? Medido com sessão de administrador, lendo a lista de snippets do próprio WordPress:

**ESTÁ EM SNIPPET SEPARADO. São dois, e nenhum dos dois está na lista do `manifest.json`:**

| # | snippet | bytes | ativo | o que carrega |
|---|---|---|---|---|
| **16** | **Clube do Mosaico Loja de Materiais** | 48.373 | sim | **a camada `cdml-` inteira** e a rota `loja-indice` |
| **18** | **Clube do Mosaico Atualizador de Ofertas** | 32.982 | sim | a rota `atualizador` |

**E A OUTRA METADE DA PROVA, que é mais forte que a primeira:** os **9 snippets que o Sync SOBRESCREVE** foram comparados, um a um, com os arquivos de `ilhas/clubedomosaico/snippets/` deste repositório — sha256 do código normalizado (sem o `<?php` inicial, sem CRLF, sem espaço nas pontas):

| snippet | repositório × site |
|---|---|
| `casca` · `f1` · `f2` · `loja` · `produto` · `atelie` · `leads` · `guia` · `tecnicas` | **os 9 IDÊNTICOS, byte a byte** |

**Logo: religar o Sync não pode desfazer trabalho nenhum.** O que ele escreveria nos nove é exatamente o que já está lá, e o que é do Raphael está em dois snippets que ele não conhece.

**O `sync` é o único que difere, e a diferença tem nome.** O repositório tem `45508eea3d6df5cd` / 23.714 bytes — **hash e tamanho idênticos ao snippet `#15`, "BACKUP 19-11-2026 — Sync v1.1.5 original (NAO ATIVAR)"**, que está no site, desativado. O que roda é o `#5`, **Sync 1.2.0**, com o interruptor que desligou a ilha em 19/11. **O repositório guarda a versão de ANTES da modificação.** Isso não é risco de sobrescrita — o `sync` não está na lista de snippets do manifesto, então o Sync nunca se reescreve —, é **dívida de cópia**: o 1.2.0 existe num lugar só.

**E O TEMA ESTÁ LIMPO, medido pelo outro lado:** `/wp-json/wp/v2/template-parts` devolve **7** partes, as **7** com `source: theme` e **nenhuma** contendo `cdml-`. A `cdml-barra` é impressa pelo snippet `#16` no gancho do cabeçalho, não por parte de tema editada. **Não há nada do Raphael escondido no tema.**

## O QUE AINDA FALTA, E É SÓ CÓPIA DE SEGURANÇA

Três códigos existem **num lugar só, o site**, e este repositório não é cópia deles:

| # | snippet | bytes | sha256 do código normalizado (medido em 18/12/2026) |
|---|---|---|---|
| 16 | Clube do Mosaico Loja de Materiais | 48.373 | `cdd537f30a614343` |
| 18 | Clube do Mosaico Atualizador de Ofertas | 32.982 | `c2e8e0055ac7a7aa` |
| 5 | Clube do Mosaico Sync **1.2.0** (o que roda) | 24.828 | `b1e96cde3c749d28` |

*(Os dois backups que o Raphael mesmo deixou no site, desativados, também só existem lá: `#15` Sync 1.1.5 `45508eea3d6df5cd` — que é o que este repositório tem — e `#17` Loja de Materiais 1.4.2 `ea4d84d5dbdce183`.)*

**POR QUE A SENTINELA NÃO OS TROUXE NA MESMA PASSADA, dito em vez de ficar parecendo esquecimento:** ler o código pela aba do navegador foi **bloqueado pelo guarda da própria extensão** (`[BLOCKED: Cookie/query string data]` — o PHP tem URLs com query string e o filtro trata como dado sensível), e **dar a volta nisso codificando o conteúdo seria burlar o filtro, o que não se faz**. O caminho de ler o arquivo exportado pela pasta de Downloads foi **negado pelo modo automático** (`Cowork Folder Access`). **O caminho que sobra é o Raphael exportar os três pelo Code Snippets e mandar o arquivo** — e aí eles entram aqui num disparo só.

**ENQUANTO ISSO, O QUE ESTA PASTA TEM da camada `cdml-` é o que o visitante recebe** (HTML, CSS e JS servidos), que serve para reconstruir, não para dar `git checkout`. **Quando o código do `#16` entrar aqui, ele substitui `camada-cdml.css`, `camada-cdml.js` e a parte `cdml-` do `header-no-ar.html` como fonte da verdade** — e nenhum deles deve entrar no `manifest.json`, nunca: é o que os mantém fora do alcance do Sync.
