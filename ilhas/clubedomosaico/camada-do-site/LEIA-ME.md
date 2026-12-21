# A CAMADA DO SITE QUE NÃO ESTÁ NO REPOSITÓRIO — cópia de segurança tirada em 18/12/2026
> **ERRATA DO PENTE FINO, 21/12/2026 — ESTE ARQUIVO É DE 18/12 E O MUNDO QUE ELE DESCREVE ACABOU EM 19/12. O TEXTO FICA DE PÉ PELA 28.4; LEIA ESTA CAIXA ANTES DELE.** Em 19/12/2026 os três códigos que existiam **num lugar só, o site**, entraram **nesta mesma pasta**, conferidos por sha256 contra o ar (o vizinho `rotas-fora-do-repositorio.md` registra: *"A DÍVIDA DE CÓPIA ESTÁ PAGA"*). O que muda, ponto por ponto:
>
> - **O item 5 abaixo está vencido.** Ele diz *"MAS O CÓDIGO DESTE REPOSITÓRIO NÃO É O QUE RODA NO AR (…) este repositório tem **1.1.5**. O próprio interruptor que desligou a ilha em 19/11 **não está aqui**. Logo o item 4 é forte, **não é prova**"*. O 1.2.0 que roda está em `clubedomosaico-sync-1.2.0-no-ar.php`, nesta pasta, **com o interruptor** (`CLUBEDOMOSAICO_SYNC_LIGADO`, linha 469). **O item 4 deixou de ser "forte" e virou prova, medida na versão que roda:** a mesma saída antecipada por revisão igual está na **linha 489** do 1.2.0 (`if ( ! $forcar && (int) $m['revisao'] === (int) $estado['revisao'] )`), e a linha 469, antes dela, sai sem fazer nada enquanto o interruptor estiver desligado. Quem decidir sobre religar o Sync lê o 1.2.0 desta pasta, não a 1.1.5 de `snippets/`.
> - **A frase *"Não é o código-fonte guardado no wp-admin"* (linha abaixo) e *"Enquanto a fonte do wp-admin não estiver aqui, esta pasta é a única cópia que existe fora do site"* (fim do arquivo) valem só para a camada `cdml-` colhida por `curl`.** A fonte do wp-admin dos snippets `#16`, `#18` e `#5` **está aqui**, exportada pelo *Exportar* do Code Snippets.
> - **A tabela abaixo lista 4 arquivos; a pasta tem 7.** Faltam nela `clubedomosaico-loja-de-materiais-no-ar.php` (`#16`, a camada `cdml-` inteira e as rotas `loja-indice`, `loja-frente` e `loja-redirecionamentos`), `clubedomosaico-atualizador-de-ofertas-no-ar.php` (`#18`, a rota `atualizador`) e `clubedomosaico-sync-1.2.0-no-ar.php` (`#5`, o que roda).
> - **E o que isso rebaixa:** `camada-cdml.css`, `camada-cdml.js` e a parte `cdml-` do `header-no-ar.html` deixaram de ser fonte da verdade e são **retrato do que o visitante recebia em 18/12** — úteis para comparar, não para restaurar.
>
> **Nenhum dos três entra no `manifest.json`.** O que continua sem cópia aqui é só o snippet `#17` (Loja de Materiais 1.4.2, desativado), que é histórico.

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
