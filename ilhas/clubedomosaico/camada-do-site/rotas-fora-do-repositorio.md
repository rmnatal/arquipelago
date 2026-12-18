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

**POR QUE ISTO IMPORTA, e é a pergunta que decide se religar o Sync é seguro.** Essas quatro rotas são registradas por PHP que vive **só no WordPress**. Elas podem estar em (a) um snippet **separado**, que o Sync não conhece e portanto nunca toca — e aí religar o Sync é inofensivo para elas; ou em (b) **dentro de um dos 9 snippets que o Sync sobrescreve** (`casca`, `f1`, `f2`, `loja`, `produto`, `atelie`, `guia`, `leads`, `tecnicas`) — e aí a primeira revisão nova **apaga as quatro**, e com elas a busca do topo do site.

**ISTO NÃO FOI RESOLVIDO EM 18/12 E NÃO PODE SER RESOLVIDO DE FORA:** `/rotas` e `/atualizador` devolvem **401** sem sessão, e `/wp-json/wp/v2/template-parts` também. **Só se responde abrindo o wp-admin** e olhando em qual snippet do Code Snippets está o `register_rest_route` dessas quatro. **Enquanto essa pergunta não tiver resposta, NÃO publique revisão nova nesta ilha.**

**O jeito de responder sem risco, quando houver sessão:** abrir o Code Snippets, procurar `loja-indice`, e anotar aqui o nome do snippet que a registra. Se for um dos 9 do manifesto, o conserto é trazer aquele snippet inteiro — com as rotas — para este repositório ANTES de qualquer revisão nova; se for separado, basta escrever aqui que é separado, e a dúvida morre.
