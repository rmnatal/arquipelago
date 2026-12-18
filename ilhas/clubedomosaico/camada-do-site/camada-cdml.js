/* bloco <script> servido em 11 de 11 paginas da amostra; colhido em 18/12/2026, sha256 a6c56575c109ded8.
   E a busca instantanea da cdml-barra. Le o indice da rota REST `clubedomosaico/v1/loja-indice`,
   que ESTE REPOSITORIO NAO REGISTRA — ver rotas-fora-do-repositorio.md nesta pasta. */
(function(){
  var caixa=document.querySelector('.cdml-busca'); if(!caixa){return;}
  var campo=caixa.querySelector('input'), lista=caixa.querySelector('.cdml-busca-lista'), dados=null, pedindo=false;
  function limpo(s){return (s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');}
  function carregar(){ if(dados||pedindo){return;} pedindo=true;
    fetch(caixa.getAttribute('data-indice')).then(function(r){return r.json();}).then(function(j){dados=(j||[]).map(function(x){x.n=limpo(x.t);return x;});mostrar();}).catch(function(){pedindo=false;}); }
  function mostrar(){
    var q=limpo(campo.value).trim(); lista.textContent='';
    if(q.length<2||!dados){lista.hidden=true;return;}
    var partes=q.split(/\s+/), achados=dados.filter(function(x){return partes.every(function(p){return x.n.indexOf(p)>-1;});}).slice(0,8);
    if(!achados.length){var li=document.createElement('li');li.className='cdml-busca-vazio';li.textContent='Nada encontrado para essa busca.';lista.appendChild(li);lista.hidden=false;return;}
    achados.forEach(function(x){
      var li=document.createElement('li'), a=document.createElement('a'); a.href=x.u;
      if(x.i){var im=document.createElement('img');im.src=x.i;im.alt='';im.loading='lazy';a.appendChild(im);}
      var sp=document.createElement('span'); sp.textContent=x.t; var sm=document.createElement('small'); sm.textContent=x.c||''; sp.appendChild(sm); a.appendChild(sp);
      li.appendChild(a); lista.appendChild(li); });
    lista.hidden=false;
  }
  campo.addEventListener('focus',carregar);
  campo.addEventListener('input',function(){carregar();mostrar();});
  campo.addEventListener('keydown',function(e){ if(e.key==='Enter'){var a=lista.querySelector('a'); if(a){e.preventDefault();window.location.href=a.href;}} if(e.key==='Escape'){lista.hidden=true;} });
  document.addEventListener('click',function(e){ if(!caixa.contains(e.target)){lista.hidden=true;} });
})();
