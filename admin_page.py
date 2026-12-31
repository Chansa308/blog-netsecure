# -*- coding: utf-8 -*-
"""Tableau de bord d'administration du blog (page /admin).

Page statique generee par build.py. Elle reunit :
- les commentaires (en attente : valider / supprimer ; publies : consultation),
- les statistiques de vues par article,
- la liste des articles avec les liens d'edition (Pages CMS, GitHub),
- les acces aux autres contenus et au suivi de publication.
L'acces est protege par le jeton de moderation (secret MOD_TOKEN du Worker API).
"""
import json

REPO = "Chansa308/blog-netsecure"
CF_ACCOUNT = "242e6fd85cfca5238fa51d6783872b6f"

ADMIN_TEMPLATE = r"""<!doctype html><html lang="fr"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>Tableau de bord · __BRAND__</title>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>
:root{--bg:#0b1624;--panel:#112236;--panel2:#16304a;--line:#22405f;--txt:#e6eef7;--mut:#8aa1b8;
--acc:#34c5d6;--ok:#2fb67c;--no:#e2574c;--warn:#e7a73a;--r:12px}
*{box-sizing:border-box}
body{margin:0;font:15px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--txt)}
a{color:var(--acc)}
button,.btn{font:inherit;cursor:pointer;border:1px solid var(--line);background:var(--panel2);color:var(--txt);
 padding:7px 13px;border-radius:8px;text-decoration:none;display:inline-block;white-space:nowrap}
button:hover,.btn:hover{border-color:var(--acc)}
.btn.pri{background:var(--acc);border-color:var(--acc);color:#06222a;font-weight:600}
.btn.ok{background:#173d2e;border-color:#2b6b50}.btn.no{background:#3d1c1a;border-color:#7a3530}
.btn.sm{padding:4px 10px;font-size:13px}
input{font:inherit;width:100%;padding:11px 13px;border-radius:9px;border:1px solid var(--line);background:#0d1c2d;color:var(--txt)}
header{display:flex;align-items:center;gap:14px;padding:14px 24px;border-bottom:1px solid var(--line);background:#0d1b2c;position:sticky;top:0;z-index:5}
header .brand{font-weight:700;font-size:17px}header .brand small{display:block;color:var(--mut);font-weight:400;font-size:12px}
header .sp{flex:1}
nav.tabs{display:flex;gap:6px;flex-wrap:wrap;padding:14px 24px 0}
nav.tabs button{border-radius:8px 8px 0 0;border-bottom:none;background:transparent;color:var(--mut)}
nav.tabs button.on{background:var(--panel);color:var(--txt);border-color:var(--line)}
main{padding:0 24px 40px}
.sec{background:var(--panel);border:1px solid var(--line);border-radius:0 var(--r) var(--r) var(--r);padding:22px}
h2{margin:0 0 4px;font-size:20px}h3{margin:22px 0 10px;font-size:16px}
.mut{color:var(--mut)}.small{font-size:13px}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin:16px 0}
.kpi{background:var(--panel2);border:1px solid var(--line);border-radius:var(--r);padding:14px 16px}
.kpi b{display:block;font-size:28px;line-height:1.2;font-variant-numeric:tabular-nums}
.kpi span{color:var(--mut);font-size:13px}
.kpi.alert b{color:var(--warn)}
table{width:100%;border-collapse:collapse;font-size:14px}
th,td{text-align:left;padding:9px 8px;border-bottom:1px solid var(--line);vertical-align:top}
th{color:var(--mut);font-weight:600;font-size:12px;text-transform:uppercase;letter-spacing:.04em}
td.acts{white-space:nowrap}
td.n{text-align:right;font-variant-numeric:tabular-nums}
.bar{height:6px;background:#0d1c2d;border-radius:3px;margin-top:5px;overflow:hidden}
.bar i{display:block;height:100%;background:var(--acc)}
.tag{display:inline-block;font-size:11px;padding:1px 8px;border-radius:20px;background:#0d1c2d;border:1px solid var(--line);color:var(--mut)}
.cm{background:var(--panel2);border:1px solid var(--line);border-radius:10px;padding:12px 14px;margin:10px 0}
.cm .h{display:flex;gap:10px;flex-wrap:wrap;align-items:baseline}
.cm p{margin:8px 0;white-space:pre-wrap;word-wrap:break-word}
.cm .act{display:flex;gap:8px;flex-wrap:wrap}
.cm textarea{font:inherit;width:100%;min-height:110px;padding:10px 12px;border-radius:9px;border:1px solid var(--line);background:#0d1c2d;color:var(--txt);margin:8px 0}
.cm .ed input{margin-top:8px}
.cm .rep{margin:8px 0 4px 16px;padding:8px 12px;border-left:3px solid var(--acc);background:#0f2a3c;border-radius:0 8px 8px 0}
.cm .rep p{margin:4px 0 0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:12px;margin-top:14px}
.card{background:var(--panel2);border:1px solid var(--line);border-radius:var(--r);padding:16px}
.card h4{margin:0 0 6px;font-size:15px}.card p{margin:0 0 12px;color:var(--mut);font-size:13.5px}
.login{max-width:430px;margin:60px auto;background:var(--panel);border:1px solid var(--line);border-radius:var(--r);padding:26px}
.login h1{font-size:21px;margin:0 0 6px}
.msg{min-height:20px;margin-top:10px;font-size:14px}.msg.err{color:var(--no)}.msg.okm{color:var(--ok)}
.toolbar{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:12px 0}
.toolbar input{max-width:320px;padding:8px 11px}
.steps{margin:8px 0 0;padding-left:20px}.steps li{margin:4px 0}
@media(max-width:700px){header,main,nav.tabs{padding-left:12px;padding-right:12px}.hide-m{display:none}}
</style>
</head><body>

<div id="login" class="login" hidden>
  <h1>Administration __BRAND__</h1>
  <p class="mut">Saisissez votre code de modération (le secret <code>MOD_TOKEN</code> enregistré dans Cloudflare).</p>
  <form id="lf"><input type="password" id="tok" autocomplete="current-password" placeholder="Code de modération" required>
  <p style="margin:14px 0 0"><button class="btn pri" type="submit">Se connecter</button></p></form>
  <div id="lmsg" class="msg"></div>
  <p class="small" style="margin:16px 0 0"><a href="/">← Retour au site</a></p>
</div>

<div id="app" hidden>
<header>
  <div class="brand">__BRAND__ · Tableau de bord<small>Administration du blog</small></div>
  <div class="sp"></div>
  <a class="btn sm hide-m" href="/" target="_blank" rel="noopener">Voir le site ↗</a>
  <button class="btn sm" id="refresh">Actualiser</button>
  <button class="btn sm" id="logout">Se déconnecter</button>
</header>
<nav class="tabs" id="tabs">
  <button data-t="dash" class="on">Vue d'ensemble</button>
  <button data-t="com">Commentaires <span id="badge" class="tag">0</span></button>
  <button data-t="art">Articles</button>
  <button data-t="cnt">Publier &amp; contenus</button>
</nav>
<main>
<section class="sec" id="t-dash">
  <h2>Vue d'ensemble</h2><p class="mut small" id="upd"></p>
  <div class="kpis">
    <div class="kpi"><b id="k-art">–</b><span>articles publiés</span></div>
    <div class="kpi"><b id="k-vues">–</b><span>vues au total</span></div>
    <div class="kpi" id="kp-wait"><b id="k-wait">–</b><span>commentaires en attente</span></div>
    <div class="kpi"><b id="k-pub">–</b><span>commentaires publiés</span></div>
  </div>
  <h3>Articles les plus lus</h3>
  <table><thead><tr><th>Article</th><th class="n">Vues</th></tr></thead><tbody id="top"></tbody></table>
  <h3>Derniers articles</h3>
  <table><thead><tr><th>Article</th><th class="hide-m">Catégorie</th><th>Date</th></tr></thead><tbody id="last"></tbody></table>
</section>

<section class="sec" id="t-com" hidden>
  <h2>Commentaires</h2>
  <p class="mut small">Les commentaires des visiteurs n'apparaissent sur le site qu'après votre validation. « Répondre » publie votre réponse sous le commentaire, avec la mention « Auteur » (visible dès que le commentaire est publié).</p>
  <h3>En attente de validation (<span id="n-wait">0</span>)</h3>
  <div id="wait"></div>
  <h3>Publiés (<span id="n-pub">0</span>)</h3>
  <p class="mut small">« Retirer » masque le commentaire du site sans l'effacer (il revient dans « En attente ») ; « Supprimer » l'efface définitivement.</p>
  <div id="pub"></div>
</section>

<section class="sec" id="t-art" hidden>
  <h2>Articles</h2>
  <div class="toolbar">
    <a class="btn pri" href="__CMS_NEW__" target="_blank" rel="noopener">+ Écrire un nouvel article</a>
    <input id="q" type="search" placeholder="Rechercher un article…">
  </div>
  <table><thead><tr><th>Titre</th><th class="hide-m">Catégorie</th><th>Date</th><th class="n">Vues</th><th class="n hide-m">Comm.</th><th>Actions</th></tr></thead>
  <tbody id="arts"></tbody></table>
</section>

<section class="sec" id="t-cnt" hidden>
  <h2>Publier &amp; modifier les contenus</h2>
  <p class="mut">Les articles et les bulletins de veille s'écrivent dans l'éditeur en ligne (connexion avec votre compte GitHub). Chaque enregistrement met le site à jour automatiquement en <strong>2 à 4 minutes</strong>.</p>
  <div class="grid">
    <div class="card"><h4>Écrire un article</h4><p>Titre, catégorie, date, résumé et contenu mis en forme.</p><a class="btn pri" href="__CMS_NEW__" target="_blank" rel="noopener">Nouvel article</a></div>
    <div class="card"><h4>Modifier les articles</h4><p>Corriger ou compléter un article déjà en ligne.</p><a class="btn" href="__CMS_ARTS__" target="_blank" rel="noopener">Ouvrir la liste</a></div>
    <div class="card"><h4>Veille en sécurité</h4><p>Bulletins affichés dans la section « Veille sécurité » de l'accueil.</p><a class="btn" href="__CMS_VEILLE__" target="_blank" rel="noopener">Gérer la veille</a></div>
    <div class="card"><h4>Images et médias</h4><p>Ajouter des images à insérer dans les articles.</p><a class="btn" href="__CMS_MEDIA__" target="_blank" rel="noopener">Médiathèque</a></div>
    <div class="card"><h4>Pages et réglages du site</h4><p>Page « À propos », coordonnées, cours, menus : ces éléments sont dans le fichier <code>build.py</code>.</p><a class="btn" href="https://github.com/__REPO__/edit/main/build.py" target="_blank" rel="noopener">Modifier sur GitHub</a></div>
    <div class="card"><h4>Suivi des publications</h4><p>Vérifier qu'une mise à jour est bien en ligne (statut vert = publié).</p><a class="btn" href="https://dash.cloudflare.com/__CF__/pages/view/netsecure" target="_blank" rel="noopener">Déploiements</a> <a class="btn" href="https://github.com/__REPO__/commits/main" target="_blank" rel="noopener">Historique</a></div>
  </div>
  <h3>Publier un article, pas à pas</h3>
  <ol class="steps mut">
    <li>Cliquez sur « Nouvel article » et connectez-vous avec GitHub si demandé.</li>
    <li>Remplissez le titre, l'adresse (slug, sans espaces ni accents), la catégorie et la date de tri (AAAA-MM-JJ).</li>
    <li>Rédigez le contenu, puis cliquez sur « Save » / « Enregistrer ».</li>
    <li>Patientez 2 à 4 minutes : l'article apparaît sur l'accueil et dans l'onglet « Articles » de ce tableau de bord.</li>
  </ol>
</section>
</main>
</div>

<script>
(function(){
var API='__API__', ARTS=__ARTS__, KEY='netsecure_mod_token';
var CMS_EDIT='__CMS_EDIT__', GH_EDIT='https://github.com/__REPO__/edit/main/content/articles/';
var S={views:{},wait:[],pub:[]};
function $(id){return document.getElementById(id);}
function esc(s){var d=document.createElement('div');d.textContent=s==null?'':String(s);return d.innerHTML;}
function tok(){try{return sessionStorage.getItem(KEY)||'';}catch(e){return '';}}
function setTok(v){try{v?sessionStorage.setItem(KEY,v):sessionStorage.removeItem(KEY);}catch(e){}}
function hdr(){return {'authorization':'Bearer '+tok()};}
function title(slug){for(var i=0;i<ARTS.length;i++)if(ARTS[i].slug===slug)return ARTS[i].title;return slug;}
function fmt(n){return (n||0).toLocaleString('fr-FR');}
function fdate(s){if(!s)return '';var d=new Date(String(s).replace(' ','T')+'Z');return isNaN(d)?esc(s):d.toLocaleString('fr-FR',{dateStyle:'medium',timeStyle:'short'});}

function showApp(on){$('login').hidden=on;$('app').hidden=!on;}
$('lf').onsubmit=function(e){e.preventDefault();var v=$('tok').value.trim();if(!v)return;
  $('lmsg').className='msg';$('lmsg').textContent='Vérification…';
  fetch(API+'/api/moderate',{headers:{'authorization':'Bearer '+v}}).then(function(r){
    if(r.status===401){$('lmsg').className='msg err';$('lmsg').textContent='Code incorrect.';return;}
    if(!r.ok)throw 0;setTok(v);$('tok').value='';showApp(true);loadAll();
  }).catch(function(){$('lmsg').className='msg err';$('lmsg').textContent='Service indisponible, réessayez.';});
};
$('logout').onclick=function(){setTok('');showApp(false);};
$('refresh').onclick=function(){loadAll();};
$('tabs').onclick=function(e){var b=e.target.closest('button[data-t]');if(!b)return;
  [].forEach.call($('tabs').children,function(x){x.classList.toggle('on',x===b);});
  ['dash','com','art','cnt'].forEach(function(t){$('t-'+t).hidden=(t!==b.dataset.t);});};

function loadAll(){
  $('upd').textContent='Chargement…';
  var p1=fetch(API+'/api/stats').then(function(r){return r.json();}).then(function(d){S.views=(d&&d.views)||{};}).catch(function(){S.views={};});
  var p2=fetch(API+'/api/admin/comments',{headers:hdr()}).then(function(r){
    if(r.status===401){setTok('');showApp(false);$('lmsg').className='msg err';$('lmsg').textContent='Session expirée : reconnectez-vous.';throw 0;}
    return r.json();}).then(function(d){var all=(d&&d.comments)||[];
    S.wait=all.filter(function(c){return !c.approved;});S.pub=all.filter(function(c){return c.approved;});});
  var p3=Promise.resolve();
  Promise.all([p1,p2,p3]).then(render).catch(function(){});
}

function render(){
  var tot=0,k;for(k in S.views)tot+=S.views[k];
  $('k-art').textContent=ARTS.length;$('k-vues').textContent=fmt(tot);
  $('k-wait').textContent=S.wait.length;$('k-pub').textContent=S.pub.length;
  $('kp-wait').classList.toggle('alert',S.wait.length>0);
  $('badge').textContent=S.wait.length;$('n-wait').textContent=S.wait.length;$('n-pub').textContent=S.pub.length;
  $('upd').textContent='Mis à jour le '+new Date().toLocaleString('fr-FR',{dateStyle:'long',timeStyle:'short'});
  var top=ARTS.slice().sort(function(a,b){return (S.views[b.slug]||0)-(S.views[a.slug]||0);}).slice(0,8),
      mx=top.length?(S.views[top[0].slug]||1):1;
  $('top').innerHTML=top.map(function(a){var v=S.views[a.slug]||0;
    return '<tr><td><a href="/articles/'+esc(a.slug)+'" target="_blank" rel="noopener">'+esc(a.title)+'</a><div class="bar"><i style="width:'+Math.round(v/mx*100)+'%"></i></div></td><td class="n">'+fmt(v)+'</td></tr>';}).join('');
  $('last').innerHTML=ARTS.slice(0,5).map(function(a){
    return '<tr><td><a href="/articles/'+esc(a.slug)+'" target="_blank" rel="noopener">'+esc(a.title)+'</a></td><td class="hide-m"><span class="tag">'+esc(a.catLabel)+'</span></td><td>'+esc(a.date)+'</td></tr>';}).join('');
  $('wait').innerHTML=S.wait.length?S.wait.map(function(c){return card(c,false);}).join('')
    :'<p class="mut">Aucun commentaire en attente.</p>';
  $('pub').innerHTML=S.pub.length?S.pub.map(function(c){return card(c,true);}).join('')
    :'<p class="mut">Aucun commentaire publié pour le moment.</p>';
  renderArts();
}
function card(c,pub){
  return '<div class="cm" data-id="'+c.id+'"><div class="h"><strong>'+esc(c.name)+'</strong><span class="mut small">'+fdate(c.created_at)+'</span><a class="tag" href="/articles/'+esc(c.slug)+'#comments" target="_blank" rel="noopener">'+esc(title(c.slug))+'</a></div>'+
  '<div class="view"><p>'+esc(c.body)+'</p>'+
  (c.reply?'<div class="rep"><strong class="small">Votre réponse</strong> <span class="mut small">'+fdate(c.reply_at)+'</span><p>'+esc(c.reply)+'</p></div>':'')+
  '<div class="act">'+
  (pub?'':'<button class="btn ok sm" data-a="approve">Valider et publier</button>')+
  '<button class="btn sm" data-a="reply">'+(c.reply?'Modifier ma réponse':'Répondre')+'</button>'+
  '<button class="btn sm" data-a="edit">Modifier</button>'+
  (pub?'<button class="btn sm" data-a="unpublish">Retirer du site</button>':'')+
  '<button class="btn no sm" data-a="reject">Supprimer</button></div></div>'+
  '<div class="ed" hidden><input class="e-name" maxlength="60" value="'+esc(c.name).replace(/"/g,'&quot;')+'"><textarea class="e-body" maxlength="2000">'+esc(c.body)+'</textarea>'+
  '<div class="act"><button class="btn pri sm" data-a="save">Enregistrer</button><button class="btn sm" data-a="cancel">Annuler</button><span class="mut small e-msg"></span></div></div>'+
  '<div class="rp" hidden><textarea class="r-body" maxlength="2000" placeholder="Votre réponse, publiée sous ce commentaire avec la mention « Auteur »">'+esc(c.reply||'')+'</textarea>'+
  '<div class="act"><button class="btn pri sm" data-a="savereply">Publier la réponse</button>'+(c.reply?'<button class="btn no sm" data-a="delreply">Supprimer la réponse</button>':'')+'<button class="btn sm" data-a="cancel">Annuler</button><span class="mut small e-msg"></span></div></div></div>';
}
function renderArts(){
  var q=($('q').value||'').toLowerCase(),cnt={};
  S.pub.forEach(function(c){cnt[c.slug]=(cnt[c.slug]||0)+1;});
  $('arts').innerHTML=ARTS.filter(function(a){return !q||a.title.toLowerCase().indexOf(q)>=0;}).map(function(a){
    return '<tr><td>'+esc(a.title)+'</td><td class="hide-m"><span class="tag">'+esc(a.catLabel)+'</span></td><td>'+esc(a.date)+'</td>'+
    '<td class="n">'+fmt(S.views[a.slug]||0)+'</td><td class="n hide-m">'+(cnt[a.slug]||0)+'</td>'+
    '<td class="acts"><a class="btn sm" href="/articles/'+esc(a.slug)+'" target="_blank" rel="noopener">Voir</a> '+
    '<a class="btn sm" href="'+CMS_EDIT+encodeURIComponent('content/articles/'+a.file)+'" target="_blank" rel="noopener">Modifier</a> '+
    '<a class="btn sm hide-m" href="'+GH_EDIT+encodeURIComponent(a.file)+'" target="_blank" rel="noopener" title="Modifier le fichier sur GitHub">GitHub</a></td></tr>';}).join('');
}
$('q').oninput=renderArts;
function post(body){return fetch(API+'/api/moderate',{method:'POST',headers:Object.assign({'content-type':'application/json'},hdr()),body:JSON.stringify(body)})
  .then(function(r){return r.json().then(function(d){if(!r.ok||!d.ok)throw new Error((d&&d.error)||'erreur');return d;});});}
function onCm(e){var b=e.target.closest('button[data-a]');if(!b)return;
  var it=b.closest('.cm'),a=b.dataset.a,id=parseInt(it.dataset.id,10),v=it.querySelector('.view'),ed=it.querySelector('.ed'),rp=it.querySelector('.rp');
  if(a==='edit'){v.hidden=true;ed.hidden=false;ed.querySelector('.e-body').focus();return;}
  if(a==='reply'){v.hidden=true;rp.hidden=false;rp.querySelector('.r-body').focus();return;}
  if(a==='cancel'){ed.hidden=true;rp.hidden=true;v.hidden=false;return;}
  if(a==='delreply'&&!window.confirm('Supprimer votre réponse à ce commentaire ?'))return;
  if(a==='reject'&&!window.confirm('Supprimer définitivement ce commentaire ?'))return;
  if(a==='unpublish'&&!window.confirm('Retirer ce commentaire du site ? Il reviendra dans « En attente ».'))return;
  var body={id:id,action:a};
  if(a==='save'){body.action='edit';body.name=ed.querySelector('.e-name').value;body.body=ed.querySelector('.e-body').value;}
  if(a==='savereply'){body.action='reply';body.reply=rp.querySelector('.r-body').value;if(!body.reply.trim()){rp.querySelector('.e-msg').textContent='Écrivez votre réponse.';return;}}
  if(a==='delreply'){body.action='reply';body.reply='';}
  b.disabled=true;
  post(body).then(function(){loadAll();}).catch(function(err){b.disabled=false;
    var m=(a==='savereply'?rp:ed).querySelector('.e-msg');if((a==='save'||a==='savereply')&&m){m.textContent=err.message;}else{alert('Action impossible : '+err.message);}});
}
$('wait').onclick=onCm;$('pub').onclick=onCm;
if(tok()){showApp(true);loadAll();}else{showApp(false);}
})();
</script>
</body></html>"""


def build_admin(articles, cms_url, api_base, brand):
    """Retourne le HTML du tableau de bord /admin."""
    arts = [dict(slug=a["slug"], file=a.get("file") or (a["slug"] + ".md"),
                 title=a["title"], date=a["date"], iso=a["iso"],
                 catLabel=a["catLabel"]) for a in articles]
    branch = cms_url.rstrip("/") + "/main"
    data = json.dumps(arts, ensure_ascii=False).replace("</", "<\\/")
    return (ADMIN_TEMPLATE
            .replace("__ARTS__", data)
            .replace("__CMS_NEW__", branch + "/collection/articles/new")
            .replace("__CMS_ARTS__", branch + "/collection/articles")
            .replace("__CMS_VEILLE__", branch + "/collection/veille")
            .replace("__CMS_MEDIA__", branch + "/media")
            .replace("__CMS_EDIT__", branch + "/collection/articles/edit/")
            .replace("__API__", api_base)
            .replace("__REPO__", REPO)
            .replace("__CF__", CF_ACCOUNT)
            .replace("__BRAND__", brand))
