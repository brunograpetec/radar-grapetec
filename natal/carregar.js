/* Natal em Família — carregador para a página do WordPress.
   Busca o app do GitHub (via jsDelivr) e monta na página. */
(async function(){
  var BASE="https://cdn.jsdelivr.net/gh/brunograpetec/radar-grapetec@main/natal/";
  var alvo=document.getElementById("natal26")||document.body;
  try{
    var html=await (await fetch("https://raw.githubusercontent.com/brunograpetec/radar-grapetec/main/natal/app.html?t="+Date.now(),{cache:"no-store"})).text();
    var doc=new DOMParser().parseFromString(html,"text/html");
    doc.querySelectorAll("style,link[rel=stylesheet],link[rel=preconnect],meta[name=viewport]").forEach(function(n){document.head.appendChild(n.cloneNode(true))});
    var t=doc.querySelector("title");if(t)document.title=t.textContent;
    var scripts=[].slice.call(doc.querySelectorAll("script"));
    scripts.forEach(function(s){s.remove()});
    doc.querySelectorAll("style,link,title,meta").forEach(function(n){n.remove()});
    alvo.innerHTML=doc.body.innerHTML;
    for(var i=0;i<scripts.length;i++){
      await new Promise(function(ok){var n=document.createElement("script");
        if(scripts[i].src){n.src=scripts[i].src;n.onload=ok;n.onerror=ok}else{n.textContent=scripts[i].textContent;setTimeout(ok,0)}
        document.body.appendChild(n)});
    }
  }catch(e){alvo.innerHTML='<p style="font:16px sans-serif;padding:20px">Não consegui carregar o Natal em Família. Atualize a página.</p>';console.error(e)}
})();
