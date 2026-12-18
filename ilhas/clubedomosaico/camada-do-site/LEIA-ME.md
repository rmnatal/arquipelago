# A CAMADA DO SITE QUE NÃO ESTÁ NO REPOSITÓRIO — cópia de segurança tirada em 18/12/2026

**Por que esta pasta existe.** Em 18/12/2026, antes de religar o Sync desta ilha (desligado desde 19/11), a Sentinela mediu o que o ar serve e achou uma camada inteira de interface com o prefixo **`cdml-`** que **não existe em lugar nenhum deste repositório** — 230 ocorrências no HTML servido, 52 seletores de CSS, 80 elementos visíveis, presente nas **105 de 105** páginas do sitemap. Ela foi construída no WordPress, fora da fábrica, e o repositório **não era cópia dela**. Esta pasta passa a ser.

**O que tem aqui, e o que isto NÃO é.** O que está gravado aqui é o que o **visitante recebe** — HTML, CSS e JS servidos —, colhido com `curl` e `User-Agent` de navegador em 11 páginas de amostra (home, 3 de `/loja/`, 3 de `/materiais/`, 3 de `/como-fazer/`, `/sobre/`). **Não é o código-fonte guardado no wp-admin**: o `template-part` e os snippets de PHP que produzem isto estão no WordPress e exigem sessão (`/wp-json/wp/v2/template-parts` devolve **401**). Serve para reconstruir, não para dar `git checkout`.

| arquivo | o que é |
|---|---|
| `header-no-ar.html` | o `<header>` servido, inteiro. Contém **as duas camadas**: a da fábrica (`cdm-marca`, `cdm-nav`, do snippet `casca`) e a do site (`cdml-barra` com as 11 categorias e o campo de busca) |
| `camada-cdml.css` | o bloco `<style>` com os 52 seletores `cdml-`, copiado byte a byte como é servido. Um bloco só, idêntico nas 11 páginas da amostra |
| `camada-cdml.js` | o bloco `<script>` da busca instantânea, byte a byte |
| `rotas-fora-do-repositorio.md` | as **4 rotas REST** que o site serve e que o repositório não registra |

**O QUE A MEDIÇÃO DE 18/12 ESTABELECEU, e é o que decide se religar o Sync é seguro:**

1. **A camada da fábrica está intacta.** Das **227 regras de CSS `cdm-` servidas no ar, 227 são byte a byte idênticas** aos snippets deste repositório, medidas em 5 páginas. Ninguém editou os snippets da fábrica pelo wp-admin — a camada nova foi construída **ao lado**, não por cima. É a condição em que a 19.3 não foi violada.
2. **O Sync não escreve conteúdo de página.** O `manifest.json` desta ilha declara `conteudo: 0 itens`. Ele escreve 9 snippets e 27 opções de dado, e nada mais.
3. **O Sync não se sobrescreve:** `clubedomosaico-sync` **não está** na lista de snippets do próprio manifesto.
4. **Com a revisão igual, o Sync não aplica nada.** No código deste repositório (`clubedomosaico-sync.php`, linha 473): `if ( ! $forcar && (int) $m['revisao'] === (int) $estado['revisao'] )` — ele sai sem escrever. O ar está em **94** e o manifesto em **94**.
5. **MAS O CÓDIGO DESTE REPOSITÓRIO NÃO É O QUE RODA NO AR.** O `/status` devolve `versao_sync: 1.2.0` e este repositório tem **1.1.5**. O próprio interruptor que desligou a ilha em 19/11 **não está aqui**. Logo o item 4 é forte, **não é prova**: foi lido numa versão que não é a que roda.

**O RISCO QUE SOBRA, e ele não é "o site velho volta": é COLISÃO.** Hoje existe **um** `<header>` carregando as duas camadas — a linha de cima é do `casca` e a de baixo é a `cdml-barra`. Quando a Fundação publicar um `casca` novo, a linha de baixo fica e **a de cima muda por baixo dela**. Quem mexer no `casca` desta ilha lê o `header-no-ar.html` desta pasta antes.

**COMO ATUALIZAR ESTA CÓPIA.** Recolha de novo com `curl` (`?v=<agora>`, `User-Agent` de navegador), extraia o `<header>`, os blocos `<style>` e `<script>` que contenham `cdml-`, e grave por cima. Enquanto a fonte do wp-admin não estiver aqui, esta pasta é a única cópia que existe fora do site.
