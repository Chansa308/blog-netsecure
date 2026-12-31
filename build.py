# -*- coding: utf-8 -*-
"""Generateur du blog NetSecure en multi-pages (SEO)."""
import os, re, html, shutil, json, glob
from datetime import datetime, timezone
import yaml, markdown as md_lib

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "content")

OUT = os.path.join(HERE, "site")
DOMAIN = "https://www.chansangonga.com"
BRAND = "NetSécure"
AUTHOR = "CHANSA NGONGA Georges"
SUB = "PAR CHANSA NGONGA GEORGES"
EMAIL = "ngongachansa@umkmulungwishi1951.org"
TEL = "+243974571721"
TEL_AFF = "+243 974 571 721"
WA = "243974571721"
# Cloudflare Web Analytics : coller ici le jeton du tableau de bord Cloudflare.
CF_TOKEN = ""
# Google Search Console : coller ici le code de verification (methode balise HTML).
GSC_VERIFY = ""
# Editeur en ligne (Pages CMS) : adresse ouverte par la page /admin.
CMS_URL = "https://app.pagescms.org/Chansa308/blog-netsecure"
# API (Worker Cloudflare) pour les vues et commentaires.
API_BASE = "https://netsecure-api.chansangonga5.workers.dev"

# -------------------- Page de moderation des commentaires --------------------
MODERATION_PAGE = r"""<!doctype html><html lang="fr"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>Modération des commentaires · __BRAND__</title>
<link rel="stylesheet" href="../style.css">
</head><body>
<div class="mod-wrap">
  <h1>Modération des commentaires</h1>
  <p style="color:#6b7c90">Validez ou supprimez les commentaires en attente.</p>
  <div id="login" class="mod-login">
    <label for="tok"><strong>Jeton de modération</strong></label>
    <input type="password" id="tok" placeholder="Votre jeton secret" style="width:100%;box-sizing:border-box;padding:11px 13px;border:1px solid #d3dce6;border-radius:9px;margin:10px 0">
    <button class="btn primary" id="go">Se connecter</button>
    <span id="lmsg" style="margin-left:12px;color:#e23b3b"></span>
  </div>
  <div id="panel" hidden>
    <p><button class="btn ghost" id="reload">Rafraîchir</button>
       <button class="btn ghost" id="logout">Se déconnecter</button>
       <span id="pmsg" style="margin-left:10px;color:#1b7f8c"></span></p>
    <div id="list"></div>
  </div>
</div>
<script>
(function(){
  var KEY='netsecure_mod_token';
  function esc(s){var d=document.createElement('div');d.textContent=s;return d.innerHTML;}
  function tok(){return sessionStorage.getItem(KEY)||'';}
  var login=document.getElementById('login'),panel=document.getElementById('panel'),
      list=document.getElementById('list'),pmsg=document.getElementById('pmsg');
  function hdr(){return {'authorization':'Bearer '+tok()};}
  function show(ok){login.hidden=ok;panel.hidden=!ok;}
  function load(){
    pmsg.textContent='Chargement…';
    fetch('__API__/api/moderate',{headers:hdr()}).then(function(r){
      if(r.status===401){sessionStorage.removeItem(KEY);show(false);document.getElementById('lmsg').textContent='Jeton incorrect.';throw 0;}
      return r.json();
    }).then(function(d){
      var items=(d&&d.pending)||[];pmsg.textContent=items.length+' en attente';
      if(!items.length){list.innerHTML='<p style="color:#6b7c90">Aucun commentaire en attente.</p>';return;}
      list.innerHTML=items.map(function(c){
        return '<div class="mod-item" data-id="'+c.id+'"><div class="c-head"><strong>'+esc(c.name)+'</strong><span>'+esc(c.created_at)+'</span></div>'+
        '<div class="mod-meta">Article : '+esc(c.slug)+'</div><p>'+esc(c.body)+'</p>'+
        '<button class="btn ok" data-a="approve">Approuver</button>'+
        '<button class="btn no" data-a="reject">Supprimer</button></div>';
      }).join('');
    }).catch(function(){});
  }
  function act(id,action){
    fetch('__API__/api/moderate',{method:'POST',headers:Object.assign({'content-type':'application/json'},hdr()),
      body:JSON.stringify({id:id,action:action})}).then(function(r){return r.json();}).then(function(){load();});
  }
  document.getElementById('go').onclick=function(){
    var v=document.getElementById('tok').value.trim();
    if(!v)return;sessionStorage.setItem(KEY,v);document.getElementById('lmsg').textContent='';show(true);load();
  };
  document.getElementById('reload').onclick=load;
  document.getElementById('logout').onclick=function(){sessionStorage.removeItem(KEY);show(false);};
  list.addEventListener('click',function(e){
    var b=e.target.closest('button[data-a]');if(!b)return;
    var item=b.closest('.mod-item');act(parseInt(item.dataset.id,10),b.dataset.a);
  });
  if(tok()){show(true);load();}else{show(false);}
})();
</script>
</body></html>""".replace("__BRAND__", BRAND).replace("__API__", API_BASE)

# -------------------- Articles (lus depuis content/articles/*.md) --------------------
CAT_LABELS = {"reseaux": "Réseaux", "securite": "Sécurité",
              "crypto": "Cryptographie", "audit": "Audit"}

def parse_frontmatter(text):
    """Separe le frontmatter YAML (entre ---) du corps."""
    if text.startswith("﻿"):
        text = text[1:]
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", text, re.DOTALL)
    if not m:
        return {}, text
    meta = yaml.safe_load(m.group(1)) or {}
    return meta, m.group(2)

def _mots_lecture(txt):
    n = len(re.findall(r"\w+", txt))
    return f"{max(1, round(n / 200))} min"

def _toc_html(toc_items):
    """Construit un sommaire cliquable a partir des titres de niveau 2 (## )."""
    if len(toc_items) < 3:
        return ""
    lis = "".join(
        f'<li><a href="#{t["id"]}">{html.escape(t["name"])}</a></li>'
        for t in toc_items)
    return ('<details class="toc" open><summary>Sommaire</summary>'
            f'<ol>{lis}</ol></details>')

def load_articles():
    arts = []
    for path in glob.glob(os.path.join(CONTENT, "articles", "*.md")):
        meta, body_md = parse_frontmatter(open(path, encoding="utf-8").read())
        slug = meta.get("slug") or os.path.splitext(os.path.basename(path))[0]
        cat = (meta.get("cat") or "reseaux").strip()
        # Instance dediee : ajoute des id sur les titres (ancrages) + sommaire.
        md_inst = md_lib.Markdown(extensions=["extra", "sane_lists", "toc"],
                                  extension_configs={"toc": {"toc_depth": "2-3"}})
        body_html = md_inst.convert(body_md.strip())
        toc_items = [t for t in getattr(md_inst, "toc_tokens", []) if t["level"] == 2]
        arts.append(dict(
            slug=slug, cat=cat,
            catLabel=meta.get("catLabel") or CAT_LABELS.get(cat, "Réseaux"),
            date=str(meta.get("date", "")), iso=str(meta.get("iso", "")),
            maj=str(meta.get("maj", "")), majIso=str(meta.get("majIso", "")),
            read=meta.get("read") or _mots_lecture(body_md),
            title=meta.get("title", "Sans titre"),
            excerpt=meta.get("excerpt", ""),
            desc=meta.get("desc") or meta.get("excerpt", ""),
            toc=_toc_html(toc_items),
            body=body_html))
    # du plus recent au plus ancien
    arts.sort(key=lambda a: a["iso"], reverse=True)
    return arts

ARTICLES = load_articles()

# Date de construction, pour marquer les articles recents (badge "Nouveau").
BUILD_DATE = datetime.now(timezone.utc).date()
# Version des ressources (cache-busting) : change a chaque build -> le navigateur
# recharge style.css au lieu de servir une version perimee en cache.
ASSET_VER = datetime.now(timezone.utc).strftime("%Y%m%d%H%M")
RECENT_DAYS = 7
def _is_recent(iso):
    try:
        d = datetime.strptime(str(iso)[:10], "%Y-%m-%d").date()
        delta = (BUILD_DATE - d).days
        return 0 <= delta <= RECENT_DAYS
    except Exception:
        return False

THUMBS = {
 "reseaux":"<svg viewBox='0 0 400 160' preserveAspectRatio='none'><rect width='400' height='160' fill='#e8f2fb'/><g stroke='#1b4b73' stroke-width='2' fill='#1b4b73'><circle cx='200' cy='80' r='10'/><circle cx='90' cy='45' r='7'/><circle cx='90' cy='115' r='7'/><circle cx='310' cy='45' r='7'/><circle cx='310' cy='115' r='7'/><line x1='200' y1='80' x2='90' y2='45' stroke-width='1.5'/><line x1='200' y1='80' x2='90' y2='115' stroke-width='1.5'/><line x1='200' y1='80' x2='310' y2='45' stroke-width='1.5'/><line x1='200' y1='80' x2='310' y2='115' stroke-width='1.5'/></g></svg>",
 "securite":"<svg viewBox='0 0 400 160'><rect width='400' height='160' fill='#fdecea'/><path d='M200 35l44 18v26c0 26-18 44-44 51-26-7-44-25-44-51V53z' fill='none' stroke='#c0392b' stroke-width='3'/><path d='M184 88l12 12 22-24' fill='none' stroke='#c0392b' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'/></svg>",
 "crypto":"<svg viewBox='0 0 400 160'><rect width='400' height='160' fill='#eaf7ef'/><rect x='168' y='74' width='64' height='50' rx='6' fill='none' stroke='#1e8449' stroke-width='3'/><path d='M180 74v-12a20 20 0 0 1 40 0v12' fill='none' stroke='#1e8449' stroke-width='3'/><circle cx='200' cy='96' r='6' fill='#1e8449'/><rect x='197' y='98' width='6' height='14' fill='#1e8449'/></svg>",
 "audit":"<svg viewBox='0 0 400 160'><rect width='400' height='160' fill='#fdf3e3'/><circle cx='188' cy='74' r='30' fill='none' stroke='#b8860b' stroke-width='4'/><line x1='210' y1='96' x2='236' y2='122' stroke='#b8860b' stroke-width='6' stroke-linecap='round'/><path d='M176 74l9 9 16-18' fill='none' stroke='#b8860b' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'/></svg>",
}

LOGO = "<svg class='logo' viewBox='0 0 32 32'><rect width='32' height='32' rx='7' fill='{fill}'/><path d='M16 5l9 4v6c0 5.5-3.8 9.6-9 11-5.2-1.4-9-5.5-9-11V9z' fill='none' stroke='#34c5d6' stroke-width='2'/><circle cx='16' cy='14.5' r='2.4' fill='#34c5d6'/></svg>"

WA_SVG = "<svg width='30' height='30' viewBox='0 0 24 24' fill='#fff'><path d='M.06 24l1.68-6.14A11.86 11.86 0 0 1 .16 11.9C.16 5.34 5.5 0 12.06 0a11.82 11.82 0 0 1 8.41 3.49 11.82 11.82 0 0 1 3.48 8.42c0 6.56-5.34 11.9-11.9 11.9a11.9 11.9 0 0 1-5.69-1.45L.06 24zM6.6 20.2l.36.21a9.88 9.88 0 0 0 5.03 1.38 9.9 9.9 0 0 0 9.88-9.88 9.9 9.9 0 0 0-16.9-7A9.82 9.82 0 0 0 2.14 11.9a9.86 9.86 0 0 0 1.51 5.26l.24.38-1 3.63 3.71-.97zM17.4 14.2c-.1-.17-.37-.27-.77-.47s-2.36-1.17-2.73-1.3-.63-.2-.9.2-1.03 1.3-1.26 1.56-.46.3-.86.1a9.7 9.7 0 0 1-2.86-1.76 10.7 10.7 0 0 1-1.98-2.46c-.2-.37-.02-.56.17-.76.18-.17.4-.46.6-.7.2-.23.26-.4.4-.66.13-.27.06-.5-.04-.7S6.4 5.65 6.23 5.25c-.26-.63-.52-.54-.77-.55l-.65-.01c-.23 0-.6.08-.9.43-.3.36-1.17 1.14-1.17 2.78s1.2 3.23 1.37 3.46c.17.23 2.36 3.6 5.72 5.05.8.34 1.42.55 1.9.7.8.26 1.53.22 2.1.14.64-.1 1.97-.8 2.25-1.58.28-.78.28-1.44.2-1.58z'/></svg>"


def _themebtn():
    return ('<button class="themebtn" type="button" aria-label="Basculer le thème clair ou sombre" '
            'title="Thème clair / sombre" '
            'onclick="(function(b){var d=document.documentElement,dk=d.getAttribute(\'data-theme\')!==\'dark\';'
            'd.setAttribute(\'data-theme\',dk?\'dark\':\'light\');'
            'try{localStorage.setItem(\'ns-theme\',dk?\'dark\':\'light\');}catch(e){}})(this)">'
            '<svg class="ic-sun" width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.4M12 19.1v2.4M4.5 12H2.1M21.9 12h-2.4M6 6l-1.7-1.7M19.7 19.7 18 18M18 6l1.7-1.7M4.3 19.7 6 18"/></svg>'
            '<svg class="ic-moon" width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>'
            '</button>')

def nav(base):
    return f"""<header class="nav"><div class="wrap">
  <a href="{base}index.html" class="brand">{LOGO.format(fill='#102841')}<span>{BRAND}<small>{SUB}</small></span></a>
  <nav class="links">
    <a href="{base}index.html#articles">Articles</a>
    <a href="{base}index.html#cours">Cours</a>
    <a href="{base}index.html#veille">Veille sécurité</a>
    <a href="{base}a-propos/">À propos</a>
    <a href="{base}admin/" class="login-link" rel="nofollow" title="Espace administrateur"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="vertical-align:-2px;margin-right:5px"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>Connexion</a>
    <a href="{base}index.html#contact" class="cta">Me contacter</a>
  </nav>
  <div class="navr">{_themebtn()}
  <button class="burger" aria-label="Ouvrir le menu" aria-expanded="false" onclick="var n=document.querySelector('nav.links'),o=n.classList.toggle('open');this.setAttribute('aria-expanded',o);this.setAttribute('aria-label',o?'Fermer le menu':'Ouvrir le menu');">&#9776;</button>
  </div></div></header>"""


def footer(base):
    return f"""<footer><div class="wrap">
  <a href="{base}index.html" class="brand">{LOGO.format(fill='#1b4b73')}<span>{BRAND}<small>{SUB}</small></span></a>
  <div class="fnav"><a href="{base}index.html#articles">Articles</a><a href="{base}a-propos/">À propos</a><a href="{base}index.html#contact">Contact</a><a href="{base}mentions-legales/">Mentions légales</a><a href="{base}confidentialite/">Confidentialité</a><a href="{base}admin/" rel="nofollow">Administration</a></div>
  <div class="copy">© <span id="year"></span> {BRAND} · {AUTHOR} · www.chansangonga.com · Tous droits réservés</div>
</div></footer>
<a href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="WhatsApp" class="wafloat">{WA_SVG}</a>
<script>document.getElementById('year').textContent=new Date().getFullYear();
function nc(){{document.querySelector('nav.links').classList.remove('open');}}
document.querySelectorAll('nav.links a').forEach(a=>a.addEventListener('click',nc));</script>
{_cf_analytics()}"""


def _cf_analytics():
    if not CF_TOKEN:
        return ""
    return ('<script defer src="https://static.cloudflareinsights.com/beacon.min.js" '
            f'data-cf-beacon=\'{{"token": "{CF_TOKEN}"}}\'></script>')


def head(title, desc, canonical, base, extra="", og_type="website"):
    return f"""<!doctype html><html lang="fr"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<script>(function(){{try{{var t=localStorage.getItem('ns-theme');if(t==='dark'||(!t&&window.matchMedia&&matchMedia('(prefers-color-scheme:dark)').matches))document.documentElement.setAttribute('data-theme','dark');}}catch(e){{}}}})();</script>
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="author" content="{AUTHOR}">
<meta name="robots" content="index, follow, max-image-preview:large">
{('<meta name="google-site-verification" content="' + GSC_VERIFY + '">') if GSC_VERIFY else ''}
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:locale" content="fr_FR">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{DOMAIN}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{BRAND} · blog de {AUTHOR}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{DOMAIN}/og-image.png">
<meta name="theme-color" content="#0b1d33">
<link rel="icon" href="{base}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{base}favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{base}apple-touch-icon.png">
<link rel="manifest" href="{base}site.webmanifest">
<link rel="alternate" type="application/rss+xml" title="{BRAND} · Flux RSS" href="{DOMAIN}/feed.xml">
<link rel="stylesheet" href="{base}style.css?v={ASSET_VER}">
{extra}</head><body>
<a class="skip" href="#main">Aller au contenu</a>"""


def card(a):
    badge = '<span class="badge-new">Nouveau</span>' if _is_recent(a['iso']) else ''
    return f"""<a class="card" href="articles/{a['slug']}.html" data-slug="{a['slug']}" data-iso="{a['iso']}" data-cat="{a['cat']}" aria-label="{html.escape(a['title'])}">
  <div class="thumb" role="img" aria-label="Illustration {a['catLabel']}">{THUMBS[a['cat']]}{badge}</div>
  <div class="body">
    <span class="cat {a['cat']}">{a['catLabel']}</span>
    <h3>{html.escape(a['title'])}</h3>
    <p class="ex">{html.escape(a['excerpt'])}</p>
    <div class="meta"><span>&#128197; {a['date']}</span><span>&#9201; {a['read']}</span><span class="cviews" hidden>&#128065; <b>—</b> vues</span></div>
  </div></a>"""


CONTACT = f"""<section class="block" id="contact"><div class="wrap">
  <div class="sec-head"><div><h2><span class="bar"></span>Me contacter</h2>
  <p>Pour une collaboration, une formation, un audit ou une question sur un article.</p></div></div>
  <div class="contact-grid">
    <div class="ci"><div class="ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg></div>
      <div class="lbl">E-mail</div><a href="mailto:{EMAIL}">{EMAIL}</a></div>
    <div class="ci"><div class="ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.8 19.8 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.8 19.8 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.9.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/></svg></div>
      <div class="lbl">Téléphone</div><a href="tel:{TEL}">{TEL_AFF}</a></div>
    <div class="ci"><div class="ic" style="background:#e3f6ea;color:#1e8449"><svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor"><path d="M.06 24l1.68-6.14A11.86 11.86 0 0 1 .16 11.9C.16 5.34 5.5 0 12.06 0a11.82 11.82 0 0 1 8.41 3.49 11.82 11.82 0 0 1 3.48 8.42c0 6.56-5.34 11.9-11.9 11.9a11.9 11.9 0 0 1-5.69-1.45L.06 24zM6.6 20.2l.36.21a9.88 9.88 0 0 0 5.03 1.38 9.9 9.9 0 0 0 9.88-9.88 9.9 9.9 0 0 0-16.9-7A9.82 9.82 0 0 0 2.14 11.9a9.86 9.86 0 0 0 1.51 5.26l.24.38-1 3.63 3.71-.97zM17.4 14.2c-.1-.17-.37-.27-.77-.47s-2.36-1.17-2.73-1.3-.63-.2-.9.2-1.03 1.3-1.26 1.56-.46.3-.86.1a9.7 9.7 0 0 1-2.86-1.76 10.7 10.7 0 0 1-1.98-2.46c-.2-.37-.02-.56.17-.76.18-.17.4-.46.6-.7.2-.23.26-.4.4-.66.13-.27.06-.5-.04-.7S6.4 5.65 6.23 5.25c-.26-.63-.52-.54-.77-.55l-.65-.01c-.23 0-.6.08-.9.43-.3.36-1.17 1.14-1.17 2.78s1.2 3.23 1.37 3.46c.17.23 2.36 3.6 5.72 5.05.8.34 1.42.55 1.9.7.8.26 1.53.22 2.1.14.64-.1 1.97-.8 2.25-1.58.28-.78.28-1.44.2-1.58z"/></svg></div>
      <div class="lbl">WhatsApp</div><a href="https://wa.me/{WA}" target="_blank" rel="noopener">{TEL_AFF}</a></div>
    <div class="ci"><div class="ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a15 15 0 0 1 0 18M12 3a15 15 0 0 0 0 18"/></svg></div>
      <div class="lbl">Site web</div><a href="https://www.chansangonga.com" target="_blank" rel="noopener">www.chansangonga.com</a></div>
  </div></div></section>"""

AUTHOR_CARD = f"""<aside class="author-card">
  <div class="ac-avatar">CG</div>
  <div class="ac-body">
    <div class="ac-top">À propos de l'auteur</div>
    <div class="ac-name">{AUTHOR}</div>
    <div class="ac-role">Enseignant et expert en réseaux informatiques et sécurité réseau · Université Méthodiste au Katanga</div>
    <p class="ac-bio">Titulaire d'un master en sciences de l'ingénieur (option computer sciences). Il conçoit des architectures réseau, forme à la sécurité des systèmes d'information et accompagne les organisations dans leur audit informatique.</p>
    <div class="ac-links">
      <a class="ac-profile" href="../a-propos/">Voir le profil complet →</a>
      <a href="mailto:{EMAIL}" aria-label="E-mail">E-mail</a>
      <a href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="WhatsApp">WhatsApp</a>
    </div>
  </div>
</aside>"""

ABOUT = f"""<section class="block about" id="apropos"><div class="wrap"><div class="about-grid">
  <div class="avatar">CG</div>
  <div><h2>À propos</h2><div class="role">Expert en réseaux informatiques et sécurité réseau</div>
  <p><strong>{AUTHOR}</strong> est enseignant et expert en réseaux informatiques et sécurité réseau. Titulaire d'un master en sciences de l'ingénieur (option computer sciences), il conçoit des architectures réseau, forme aux bonnes pratiques de sécurité et accompagne les organisations dans l'audit de leur système d'information.</p>
  <p>Ce blog rassemble ses publications et ressources pédagogiques autour des réseaux, de la sécurité, de la cryptographie et de l'audit.</p>
  <div class="tags"><span>Conception d'architectures réseau</span><span>Sécurité des SI</span><span>Cryptographie</span><span>Audit informatique</span><span>Pare-feu &amp; VPN</span></div>
  <a class="profil-link" href="a-propos/">Voir le profil complet →</a></div>
</div></div></section>"""

COURS_ITEMS = [
 ("reseaux", "Réseaux", "Conception des architectures réseaux",
  "Concevoir des réseaux fiables et évolutifs : méthodologie, cycle PPDIOO, approche top-down et modélisation."),
 ("securite", "Sécurité", "Sécurité informatique",
  "Approche défensive (CEH, CompTIA) : menaces, défense en profondeur et bonnes pratiques de protection."),
 ("crypto", "Cryptographie", "Initiation à la cryptographie",
  "Chiffrement symétrique et asymétrique, fonctions de hachage, signatures numériques et PKI."),
 ("audit", "Audit", "Audit informatique",
  "Méthode d'audit des systèmes d'information : périmètre, analyse des écarts, recommandations et suivi."),
 ("reseaux", "Réseaux", "Télématique",
  "Réseaux de télécommunications : couches physique et liaison, supports et transmission des données."),
 ("audit", "Méthode", "Méthodologie de la recherche",
  "Types de recherche, méthodes scientifiques et rédaction d'un travail de recherche structuré."),
]

def _cours_card(cat, lbl, titre, desc):
    return (f'<div class="ccard"><span class="cat {cat}">{html.escape(lbl)}</span>'
            f'<h3>{html.escape(titre)}</h3><p>{html.escape(desc)}</p>'
            f'<a class="more" href="#contact">Demander les supports →</a></div>')

COURS = f"""<section class="block alt" id="cours"><div class="wrap">
  <div class="sec-head"><div><h2><span class="bar"></span>Cours &amp; formations</h2>
  <p>Les enseignements et formations assurés par {AUTHOR}, en réseaux, sécurité et informatique.</p></div></div>
  <div class="grid">{''.join(_cours_card(*c) for c in COURS_ITEMS)}</div>
</div></section>"""

def load_veille():
    items = []
    for path in glob.glob(os.path.join(CONTENT, "veille", "*.md")):
        meta, body = parse_frontmatter(open(path, encoding="utf-8").read())
        items.append((meta.get("order", 0), str(meta.get("date", "")),
                      meta.get("title", ""), body.strip()))
    items.sort(key=lambda x: x[0], reverse=True)
    return [(d, t, x) for _, d, t, x in items]

VEILLE_ITEMS = load_veille()

def _veille_item(date, titre, txt):
    return (f'<div class="vitem"><div class="vdate">{html.escape(date)}</div>'
            f'<h3>{html.escape(titre)}</h3><p>{html.escape(txt)}</p></div>')

VEILLE = f"""<section class="block" id="veille"><div class="wrap">
  <div class="sec-head"><div><h2><span class="bar"></span>Veille en sécurité</h2>
  <p>Bulletins et bonnes pratiques pour rester informé des menaces et protéger votre système d'information. Mis à jour régulièrement.</p></div></div>
  <div class="veille-list">{''.join(_veille_item(*v) for v in VEILLE_ITEMS)}</div>
</div></section>"""


INDEX_SORT_JS = r"""
(function(){
  var API='__API__';
  var grid=document.getElementById('articles-grid');
  if(!grid) return;
  var cards=[].slice.call(grid.children);
  var recentOrder=cards.slice();
  function setSort(mode){
    var btns=document.querySelectorAll('.sortbtn');
    for(var i=0;i<btns.length;i++){btns[i].classList.toggle('active', btns[i].getAttribute('data-sort')===mode);}
    var arr=recentOrder;
    if(mode==='views'){
      arr=cards.slice().sort(function(a,b){
        return (parseInt(b.getAttribute('data-views')||'0',10))-(parseInt(a.getAttribute('data-views')||'0',10));
      });
    }
    for(var j=0;j<arr.length;j++){grid.appendChild(arr[j]);}
  }
  var sb=document.querySelectorAll('.sortbtn');
  for(var i=0;i<sb.length;i++){
    (function(b){b.addEventListener('click', function(){setSort(b.getAttribute('data-sort'));});})(sb[i]);
  }
  fetch(API+'/api/stats').then(function(r){return r.json();}).then(function(d){
    var views=(d&&d.views)||{}; var any=false;
    for(var k=0;k<cards.length;k++){
      var c=cards[k]; var s=c.getAttribute('data-slug'); var n=views[s];
      if(typeof n==='number'){
        c.setAttribute('data-views', n);
        var vs=c.querySelector('.cviews');
        if(vs){vs.getElementsByTagName('b')[0].textContent=n.toLocaleString('fr-FR'); vs.hidden=false;}
        any=true;
      } else { c.setAttribute('data-views','0'); }
    }
    if(any){var vb=document.querySelector('.sortbtn[data-sort="views"]'); if(vb) vb.hidden=false;}
  }).catch(function(){});
})();
""".replace("__API__", API_BASE)

FILTER_JS = r"""
(function(){
  var grid=document.getElementById('articles-grid'); if(!grid) return;
  var cards=[].slice.call(grid.querySelectorAll('.card'));
  var search=document.getElementById('art-search');
  var noRes=document.getElementById('art-noresults');
  var cat='all', q='';
  function norm(s){return (s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');}
  function apply(){
    var shown=0;
    for(var i=0;i<cards.length;i++){
      var c=cards[i];
      var okCat=(cat==='all')||(c.getAttribute('data-cat')===cat);
      var okQ=(!q)||(norm(c.textContent).indexOf(q)>-1);
      var vis=okCat&&okQ;
      c.style.display=vis?'':'none';
      if(vis)shown++;
    }
    if(noRes)noRes.hidden=shown>0;
  }
  var btns=document.querySelectorAll('.catbtn');
  for(var j=0;j<btns.length;j++){
    (function(b){b.addEventListener('click',function(){
      for(var k=0;k<btns.length;k++)btns[k].classList.remove('active');
      b.classList.add('active'); cat=b.getAttribute('data-cat'); apply();
    });})(btns[j]);
  }
  if(search){search.addEventListener('input',function(){q=norm(search.value.trim());apply();});}
})();
"""

def build_index():
    cards = "\n".join(card(a) for a in ARTICLES)
    hero = f"""<section class="hero"><div class="wrap">
  <span class="eyebrow">{BRAND} · Blog professionnel</span>
  <h1>Réseaux, sécurité et <span class="accent">cryptographie</span>, expliqués avec méthode.</h1>
  <p class="lead">Articles, analyses et retours d'expérience sur la conception des architectures réseau, la sécurité des systèmes d'information, la cryptographie et l'audit informatique.</p>
  <div class="chips"><span class="chip"><i></i> Réseaux</span><span class="chip"><i></i> Sécurité</span><span class="chip"><i></i> Cryptographie</span><span class="chip"><i></i> Audit</span></div>
  <div class="hero-actions"><a href="#articles" class="btn primary">Lire les articles →</a><a href="#apropos" class="btn ghost">À propos de l'auteur</a></div>
</div></section>"""
    arts = f"""<section class="block" id="articles"><div class="wrap">
  <div class="sec-head"><div><h2><span class="bar"></span>Derniers articles</h2>
  <p>Des contenus clairs et appliqués, pensés pour les étudiants, les administrateurs et les professionnels de la sécurité.</p></div>
  <div class="sortbar" aria-label="Trier les articles">
    <button type="button" class="sortbtn active" data-sort="recent">Plus récents</button>
    <button type="button" class="sortbtn" data-sort="views" hidden>Les plus lus</button>
  </div></div>
  <div class="filterbar">
    <div class="searchbox">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/></svg>
      <input type="search" id="art-search" placeholder="Rechercher un article…" aria-label="Rechercher un article" autocomplete="off">
    </div>
    <div class="catfilter" role="group" aria-label="Filtrer par catégorie">
      <button type="button" class="catbtn active" data-cat="all">Tous</button>
      <button type="button" class="catbtn" data-cat="reseaux">Réseaux</button>
      <button type="button" class="catbtn" data-cat="securite">Sécurité</button>
      <button type="button" class="catbtn" data-cat="crypto">Cryptographie</button>
      <button type="button" class="catbtn" data-cat="audit">Audit</button>
    </div>
  </div>
  <div class="grid" id="articles-grid">{cards}</div>
  <p class="no-results" id="art-noresults" hidden>Aucun article ne correspond à votre recherche.</p></div>
  <script>{INDEX_SORT_JS}{FILTER_JS}</script></section>"""
    site_ld = ('{"@context":"https://schema.org","@type":"WebSite",'
               f'"name":"{BRAND}","url":"{DOMAIN}/",'
               f'"inLanguage":"fr","author":{{"@type":"Person","name":"{AUTHOR}"}}}}')
    person_ld = ('{"@context":"https://schema.org","@type":"Person",'
                 f'"name":"{AUTHOR}","url":"{DOMAIN}/",'
                 '"jobTitle":"Expert en réseaux informatiques et sécurité réseau",'
                 '"knowsAbout":["Réseaux informatiques","Sécurité des systèmes d\'information","Cryptographie","Audit informatique"],'
                 f'"email":"mailto:{EMAIL}","telephone":"{TEL}",'
                 f'"sameAs":["{DOMAIN}/"]}}')
    extra = (f'<script type="application/ld+json">{site_ld}</script>\n'
             f'<script type="application/ld+json">{person_ld}</script>\n')
    doc = (head(f"{BRAND} · Réseaux, Sécurité & Cryptographie | {AUTHOR}",
                f"{BRAND}, le blog professionnel de {AUTHOR} : articles sur les réseaux, la sécurité, la cryptographie et l'audit informatique.",
                DOMAIN + "/", "", extra)
           + nav("") + '<main id="main">' + hero + arts + COURS + VEILLE + ABOUT + CONTACT + '</main>' + footer("") + "</body></html>")
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(doc)


def build_article(a):
    canonical = f"{DOMAIN}/articles/{a['slug']}.html"
    date_mod = a["majIso"] or a["iso"]
    ld = ('{"@context":"https://schema.org","@type":"BlogPosting",'
          f'"headline":"{html.escape(a["title"])}","datePublished":"{a["iso"]}","dateModified":"{date_mod}",'
          f'"inLanguage":"fr","articleSection":"{a["catLabel"]}",'
          f'"image":"{DOMAIN}/og-image.png",'
          f'"author":{{"@type":"Person","name":"{AUTHOR}","url":"{DOMAIN}/"}},'
          f'"publisher":{{"@type":"Organization","name":"{BRAND}","url":"{DOMAIN}/"}},'
          f'"mainEntityOfPage":"{canonical}","description":"{html.escape(a["desc"])}"}}')
    bread = ('{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
             f'{{"@type":"ListItem","position":1,"name":"Accueil","item":"{DOMAIN}/"}},'
             f'{{"@type":"ListItem","position":2,"name":"Articles","item":"{DOMAIN}/#articles"}},'
             f'{{"@type":"ListItem","position":3,"name":{json.dumps(a["title"], ensure_ascii=False)},"item":"{canonical}"}}]}}')
    og_article = (f'<meta property="article:published_time" content="{a["iso"]}">\n'
                  f'<meta property="article:modified_time" content="{a["iso"]}">\n'
                  f'<meta property="article:section" content="{html.escape(a["catLabel"])}">\n'
                  f'<meta property="article:author" content="{html.escape(AUTHOR)}">\n')
    extra = (og_article
             + f'<script type="application/ld+json">{ld}</script>\n'
             + f'<script type="application/ld+json">{bread}</script>\n')
    # autres articles
    autres = [x for x in ARTICLES if x["slug"] != a["slug"]][:3]
    autres_html = "\n".join(
        f'<a class="rel" href="{x["slug"]}.html"><span class="cat {x["cat"]}">{x["catLabel"]}</span><strong>{html.escape(x["title"])}</strong></a>'
        for x in autres)
    # precedent / suivant (ordre de la liste = du plus recent au plus ancien)
    idx = next(i for i, x in enumerate(ARTICLES) if x["slug"] == a["slug"])
    prev_a = ARTICLES[idx - 1] if idx > 0 else None            # plus recent
    next_a = ARTICLES[idx + 1] if idx < len(ARTICLES) - 1 else None  # plus ancien
    pn = []
    if next_a:
        pn.append(f'<a class="pn prev" href="{next_a["slug"]}.html"><span>← Article précédent</span><strong>{html.escape(next_a["title"])}</strong></a>')
    else:
        pn.append('<span class="pn disabled"></span>')
    if prev_a:
        pn.append(f'<a class="pn next" href="{prev_a["slug"]}.html"><span>Article suivant →</span><strong>{html.escape(prev_a["title"])}</strong></a>')
    else:
        pn.append('<span class="pn disabled"></span>')
    pn_html = f'<nav class="prevnext" aria-label="Navigation entre articles">{"".join(pn)}</nav>'
    crumb = (f'<nav class="crumb" aria-label="Fil d\'Ariane"><a href="../index.html">Accueil</a>'
             f'<span>›</span><a href="../index.html#articles">Articles</a>'
             f'<span>›</span><span aria-current="page">{a["catLabel"]}</span></nav>')
    maj_html = f'<span class="maj">&#128260; Mis à jour le {a["maj"]}</span>' if a["maj"] else ''
    art = f"""<div class="progress" id="prog"></div>
<main id="main"><article class="article-top"><div class="article-wrap">
  {crumb}
  <span class="cat {a['cat']}">{a['catLabel']}</span>
  <h1>{html.escape(a['title'])}</h1>
  <div class="am011"><span>&#128197; {a['date']}</span>{maj_html}<span>&#9201; {a['read']} de lecture</span><span class="views" id="views-stat" hidden>&#128065; <b id="views-n">—</b> vues</span><span>Par {AUTHOR}</span></div>
  {a['toc']}
  <div class="article-body">{a['body']}</div>
  <div class="share"><span>Partager :</span>
    <a href="https://wa.me/?text={canonical}" target="_blank" rel="noopener">WhatsApp</a>
    <a href="https://www.facebook.com/sharer/sharer.php?u={canonical}" target="_blank" rel="noopener">Facebook</a>
    <a href="https://www.linkedin.com/sharing/share-offsite/?url={canonical}" target="_blank" rel="noopener">LinkedIn</a>
  </div>
  {AUTHOR_CARD}
  {pn_html}
  <section class="comments" id="comments" data-slug="{a['slug']}">
    <h3>Commentaires (<span id="c-count">0</span>)</h3>
    <div id="c-list" class="c-list"><p class="c-empty">Chargement des commentaires…</p></div>
    <form id="c-form" class="c-form" autocomplete="off">
      <h4>Laisser un commentaire</h4>
      <div class="c-row">
        <input type="text" id="c-name" name="name" placeholder="Votre nom" maxlength="60" required>
      </div>
      <textarea id="c-body" name="body" rows="4" placeholder="Votre message…" maxlength="2000" required></textarea>
      <input type="text" id="c-website" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px">
      <div class="c-actions">
        <button type="submit" class="btn primary">Publier mon commentaire</button>
        <span id="c-msg" class="c-msg" role="status"></span>
      </div>
      <p class="c-note">Les commentaires sont relus avant publication.</p>
    </form>
  </section>
  <div class="rel-wrap"><h3>À lire aussi</h3><div class="rel-grid">{autres_html}</div></div>
  <a class="back" href="../index.html#articles">← Tous les articles</a>
</div></article></main>
<script>
(function(){{var p=document.getElementById('prog');function u(){{var h=document.documentElement,sc=h.scrollTop||document.body.scrollTop,mx=(h.scrollHeight-h.clientHeight)||1;p.style.width=(sc/mx*100)+'%';}}window.addEventListener('scroll',u,{{passive:true}});u();}})();
(function(){{
  var API="{API_BASE}";
  var slug=document.getElementById('comments').dataset.slug;
  function esc(s){{var d=document.createElement('div');d.textContent=s;return d.innerHTML;}}
  // --- vues ---
  fetch(API+'/api/views?slug='+encodeURIComponent(slug)).then(function(r){{return r.json();}}).then(function(d){{
    if(d&&typeof d.count==='number'){{document.getElementById('views-n').textContent=d.count.toLocaleString('fr-FR');document.getElementById('views-stat').hidden=false;}}
  }}).catch(function(){{}});
  // --- commentaires ---
  var list=document.getElementById('c-list'),count=document.getElementById('c-count');
  function fmt(s){{try{{return new Date((s||'').replace(' ','T')+'Z').toLocaleDateString('fr-FR',{{day:'numeric',month:'long',year:'numeric'}});}}catch(e){{return '';}}}}
  function render(items){{
    count.textContent=items.length;
    if(!items.length){{list.innerHTML='<p class="c-empty">Soyez le premier à commenter cet article.</p>';return;}}
    list.innerHTML=items.map(function(c){{return '<div class="c-item"><div class="c-head"><strong>'+esc(c.name)+'</strong><span>'+fmt(c.created_at)+'</span></div><p>'+esc(c.body)+'</p>'+(c.reply?'<div class="c-reply" style="margin:10px 0 0 18px;padding:10px 14px;border-left:3px solid #34c5d6;background:rgba(52,197,214,.08);border-radius:0 8px 8px 0"><div class="c-head"><strong>{AUTHOR} <span style="font-size:11px;padding:1px 7px;border-radius:10px;background:#34c5d6;color:#06222a;font-weight:600">Auteur</span></strong><span>'+fmt(c.reply_at)+'</span></div><p style="margin:6px 0 0">'+esc(c.reply)+'</p></div>':'')+'</div>';}}).join('');
  }}
  fetch(API+'/api/comments?slug='+encodeURIComponent(slug)).then(function(r){{return r.json();}}).then(function(d){{render((d&&d.comments)||[]);}}).catch(function(){{list.innerHTML='<p class="c-empty">Les commentaires ne sont pas disponibles pour le moment.</p>';}});
  // --- envoi ---
  var form=document.getElementById('c-form'),msg=document.getElementById('c-msg');
  form.addEventListener('submit',function(e){{
    e.preventDefault();
    var payload={{slug:slug,name:document.getElementById('c-name').value,body:document.getElementById('c-body').value,website:document.getElementById('c-website').value}};
    if(payload.name.trim().length<2||payload.body.trim().length<2){{msg.textContent='Merci de remplir votre nom et votre message.';return;}}
    msg.textContent='Envoi…';
    fetch(API+'/api/comments',{{method:'POST',headers:{{'content-type':'application/json'}},body:JSON.stringify(payload)}}).then(function(r){{return r.json();}}).then(function(d){{
      if(d&&d.ok){{msg.textContent='Merci ! Votre commentaire sera publié après validation.';form.reset();}}
      else{{msg.textContent=(d&&d.error)||'Échec de l\\'envoi.';}}
    }}).catch(function(){{msg.textContent='Échec de l\\'envoi. Réessayez plus tard.';}});
  }});
}})();
</script>"""
    doc = (head(f"{a['title']} | {BRAND}", a['desc'], canonical, "../", extra, og_type="article")
           + nav("../") + art + footer("../") + "</body></html>")
    open(os.path.join(OUT, "articles", f"{a['slug']}.html"), "w", encoding="utf-8").write(doc)


# -------------------- CSS --------------------
CSS = open(os.path.join(HERE, "style.css"), encoding="utf-8").read()


MOIS = {"janvier":"01","février":"02","mars":"03","avril":"04","mai":"05","juin":"06",
        "juillet":"07","août":"08","septembre":"09","octobre":"10","novembre":"11","décembre":"12"}
JOURS = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
MOIS_EN = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

def rfc822(iso):
    d = datetime.strptime(iso, "%Y-%m-%d").replace(tzinfo=timezone.utc)
    return f"{JOURS[d.weekday()]}, {d.day:02d} {MOIS_EN[d.month-1]} {d.year} 09:00:00 +0000"

def build_404():
    body = """<main id="main"><section class="hero" style="min-height:60vh">
<div class="wrap" style="text-align:center">
  <span class="eyebrow">Erreur 404</span>
  <h1>Cette page est introuvable</h1>
  <p class="lead" style="margin-left:auto;margin-right:auto">La page que vous cherchez n'existe pas ou a été déplacée.</p>
  <div class="hero-actions" style="justify-content:center">
    <a href="/" class="btn primary">Retour à l'accueil →</a>
    <a href="/#articles" class="btn ghost">Voir les articles</a>
  </div>
</div></section></main>"""
    doc = (head(f"Page introuvable | {BRAND}", "La page demandée est introuvable.", DOMAIN + "/404.html", "")
           + nav("") + body + footer("") + "</body></html>")
    open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write(doc)


def build_about_page():
    expertise = ["Conception d'architectures réseau", "Sécurité des systèmes d'information",
                 "Cryptographie & PKI", "Audit informatique", "Pare-feu & VPN",
                 "Réseaux Cisco / CCNA", "Supervision & administration réseau"]
    exp_html = "".join(f"<span>{html.escape(x)}</span>" for x in expertise)
    cours_html = "".join(
        f'<li><span class="cat {cat}">{html.escape(lbl)}</span>{html.escape(titre)}</li>'
        for (cat, lbl, titre, _desc) in COURS_ITEMS)
    body = f"""
<section class="about-hero">
  <div class="ap-avatar">CG</div>
  <div>
    <h1>{AUTHOR}</h1>
    <div class="ap-role">Enseignant et expert en réseaux informatiques et sécurité réseau</div>
    <div class="ap-org">Université Méthodiste au Katanga · Faculté des Sciences Informatiques · Campus de Mulungwishi</div>
    <div class="ap-contact">
      <a href="mailto:{EMAIL}">{EMAIL}</a>
      <a href="tel:{TEL}">{TEL_AFF}</a>
      <a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp</a>
    </div>
  </div>
</section>

<div class="ap-section">
  <h2>Présentation</h2>
  <p><strong>{AUTHOR}</strong> est enseignant et expert en réseaux informatiques et sécurité réseau. Titulaire d'un <strong>master en sciences de l'ingénieur (option computer sciences)</strong>, il allie une solide culture technique à une pratique pédagogique régulière auprès des étudiants et des professionnels.</p>
  <p>Son activité s'articule autour de trois axes : la <strong>conception d'architectures réseau</strong> fiables et évolutives, la <strong>sécurité des systèmes d'information</strong> (approche défensive, durcissement, bonnes pratiques) et l'<strong>audit informatique</strong>. Il accompagne les organisations dans l'analyse de leur système d'information, la protection de leurs infrastructures et la montée en compétence de leurs équipes.</p>
  <p>Ce blog, <strong>{BRAND}</strong>, rassemble ses publications, analyses et ressources pédagogiques : veille sur les menaces, explications de fond et retours d'expérience, pensés aussi bien pour les étudiants que pour les administrateurs et les responsables de la sécurité.</p>
</div>

<div class="ap-section">
  <h2>Domaines d'expertise</h2>
  <div class="ap-tags">{exp_html}</div>
</div>

<div class="ap-section">
  <h2>Enseignement &amp; formations</h2>
  <p>Cours et formations assurés en réseaux, sécurité et informatique :</p>
  <ul class="ap-cours">{cours_html}</ul>
  <p>Les supports de ces cours peuvent être demandés via la page de contact.</p>
</div>

<div class="ap-section">
  <h2>Formation</h2>
  <ul class="ap-timeline">
    <li><strong>Master en sciences de l'ingénieur</strong> — option computer sciences.</li>
  </ul>
</div>

<div class="ap-section">
  <h2>Me contacter</h2>
  <p>Pour une collaboration, une formation, un audit, ou une question sur un article :</p>
  <div class="ap-contact big">
    <a href="mailto:{EMAIL}">✉ {EMAIL}</a>
    <a href="tel:{TEL}">☎ {TEL_AFF}</a>
    <a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp</a>
    <a href="../index.html#articles">Lire les articles →</a>
  </div>
</div>
"""
    doc = (head(f"À propos · {AUTHOR} | {BRAND}",
                f"{AUTHOR}, enseignant et expert en réseaux informatiques et sécurité réseau à l'Université Méthodiste au Katanga. Expertise, enseignement et contact.",
                DOMAIN + "/a-propos/", "../")
           + nav("../")
           + '<main id="main"><article class="article-top"><div class="article-wrap about-page">'
           + '<nav class="crumb" aria-label="Fil d\'Ariane"><a href="../index.html">Accueil</a><span>›</span><span aria-current="page">À propos</span></nav>'
           + body
           + '</div></article></main>'
           + footer("../") + "</body></html>")
    os.makedirs(os.path.join(OUT, "a-propos"), exist_ok=True)
    open(os.path.join(OUT, "a-propos", "index.html"), "w", encoding="utf-8").write(doc)


def build_legal_page(folder, title, canonical_path, body_html):
    doc = (head(f"{title} | {BRAND}",
                f"{title} du blog {BRAND} de {AUTHOR}.",
                DOMAIN + canonical_path, "../")
           + nav("../")
           + f'<main id="main"><article class="article-top"><div class="article-wrap legal">'
           + f'<nav class="crumb" aria-label="Fil d\'Ariane"><a href="../index.html">Accueil</a><span>›</span><span aria-current="page">{html.escape(title)}</span></nav>'
           + f'<h1>{html.escape(title)}</h1><div class="article-body">{body_html}</div>'
           + '<a class="back" href="../index.html">← Retour à l\'accueil</a>'
           + '</div></article></main>'
           + footer("../") + "</body></html>")
    os.makedirs(os.path.join(OUT, folder), exist_ok=True)
    open(os.path.join(OUT, folder, "index.html"), "w", encoding="utf-8").write(doc)


def build_legal():
    ml = f"""
<p><strong>Dernière mise à jour :</strong> {datetime.now(timezone.utc).strftime('%d/%m/%Y')}</p>
<h2>Éditeur du site</h2>
<p>Le présent site <strong>{BRAND}</strong> (www.chansangonga.com) est édité par <strong>{AUTHOR}</strong>, enseignant et expert en réseaux informatiques et sécurité réseau.</p>
<ul>
<li>Courriel : <a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li>Téléphone : <a href="tel:{TEL}">{TEL_AFF}</a></li>
</ul>
<h2>Directeur de la publication</h2>
<p>{AUTHOR}.</p>
<h2>Hébergement</h2>
<p>Le site est hébergé par <strong>Cloudflare, Inc.</strong> (Cloudflare Pages), 101 Townsend Street, San Francisco, CA 94107, États-Unis.</p>
<h2>Propriété intellectuelle</h2>
<p>L'ensemble des contenus publiés sur ce site (articles, textes, illustrations, mise en page) est la propriété de {AUTHOR}, sauf mention contraire. Toute reproduction, représentation ou diffusion, totale ou partielle, sans autorisation écrite préalable, est interdite. Une citation courte est autorisée à condition de mentionner la source et un lien vers la page d'origine.</p>
<h2>Responsabilité</h2>
<p>Les informations publiées le sont à titre informatif et pédagogique. L'auteur s'efforce d'en assurer l'exactitude mais ne saurait être tenu responsable d'erreurs, d'omissions ou de l'usage qui en est fait. Les liens vers des sites tiers sont fournis pour votre commodité ; leur contenu n'engage que leurs éditeurs respectifs.</p>
<h2>Contact</h2>
<p>Pour toute question relative au site, écrivez à <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
"""
    pc = f"""
<p><strong>Dernière mise à jour :</strong> {datetime.now(timezone.utc).strftime('%d/%m/%Y')}</p>
<p>Cette politique explique quelles données sont collectées sur <strong>{BRAND}</strong> et comment elles sont utilisées. Le site se veut sobre et respectueux de la vie privée.</p>
<h2>Commentaires</h2>
<p>Lorsque vous laissez un commentaire sous un article, les informations suivantes sont enregistrées : le <strong>nom (ou pseudonyme)</strong> que vous saisissez et le <strong>texte de votre message</strong>. Aucune adresse électronique n'est exigée. Les commentaires sont <strong>relus et validés</strong> avant publication. Ils servent uniquement à animer les échanges sous les articles.</p>
<h2>Mesure d'audience</h2>
<p>Un <strong>compteur de vues</strong> agrégé indique le nombre de consultations d'un article. Il ne collecte aucune donnée personnelle et ne permet pas de vous identifier. Le cas échéant, une mesure d'audience <strong>anonyme</strong> (Cloudflare Web Analytics), <strong>sans cookie</strong> et sans suivi publicitaire, peut être utilisée pour connaître la fréquentation globale du site.</p>
<h2>Cookies</h2>
<p>Le site <strong>n'utilise pas de cookies publicitaires</strong> ni de traceurs tiers. Une préférence technique (thème clair ou sombre) peut être enregistrée localement dans votre navigateur ; elle reste sur votre appareil et n'est jamais transmise.</p>
<h2>Vos droits</h2>
<p>Vous pouvez demander la <strong>rectification ou la suppression</strong> d'un commentaire vous concernant. Il suffit d'en faire la demande à <a href="mailto:{EMAIL}">{EMAIL}</a> en précisant l'article et le nom utilisé.</p>
<h2>Contact</h2>
<p>Pour toute question relative à vos données, écrivez à <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
"""
    build_legal_page("mentions-legales", "Mentions légales", "/mentions-legales/", ml)
    build_legal_page("confidentialite", "Politique de confidentialité", "/confidentialite/", pc)


FAVICON_SVG = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">'
               '<rect width="32" height="32" rx="7" fill="#0b1d33"/>'
               '<path d="M16 5l9 4v6c0 5.5-3.8 9.6-9 11-5.2-1.4-9-5.5-9-11V9z" fill="none" stroke="#34c5d6" stroke-width="2"/>'
               '<circle cx="16" cy="14.5" r="2.4" fill="#34c5d6"/></svg>')

def _png_icon(size):
    """Rend l'icone bouclier en PNG. Essaie cairosvg, sinon dessine avec Pillow."""
    try:
        import cairosvg
        return cairosvg.svg2png(bytestring=FAVICON_SVG.encode("utf-8"),
                                output_width=size, output_height=size)
    except Exception:
        pass
    from PIL import Image, ImageDraw
    s = size
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    k = s / 32.0
    rad = int(7 * k)
    d.rounded_rectangle([0, 0, s - 1, s - 1], radius=rad, fill=(11, 29, 51, 255))
    teal = (52, 197, 214, 255)
    pts = [(16, 5), (25, 9), (25, 15), (16, 26), (7, 15), (7, 9)]
    pts = [(x * k, y * k) for (x, y) in pts]
    d.line(pts + [pts[0]], fill=teal, width=max(1, int(2 * k)), joint="curve")
    r = 2.4 * k
    cx, cy = 16 * k, 14.5 * k
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=teal)
    import io
    buf = io.BytesIO()
    img.save(buf, "PNG")
    return buf.getvalue()

def build_icons():
    open(os.path.join(OUT, "favicon.svg"), "w", encoding="utf-8").write(FAVICON_SVG)
    sizes = {"favicon-32.png": 32, "apple-touch-icon.png": 180,
             "icon-192.png": 192, "icon-512.png": 512}
    for name, sz in sizes.items():
        try:
            open(os.path.join(OUT, name), "wb").write(_png_icon(sz))
        except Exception as e:
            print("  (icone non generee:", name, "-", e, ")")
    manifest = {
        "name": BRAND, "short_name": BRAND,
        "description": f"Blog de {AUTHOR} : réseaux, sécurité, cryptographie et audit.",
        "start_url": "/", "display": "standalone",
        "background_color": "#0b1d33", "theme_color": "#0b1d33",
        "icons": [
            {"src": "/favicon.svg", "sizes": "any", "type": "image/svg+xml"},
            {"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"},
        ]}
    open(os.path.join(OUT, "site.webmanifest"), "w", encoding="utf-8").write(
        json.dumps(manifest, ensure_ascii=False, indent=2))


def build_feed():
    now = datetime.now(timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")
    items = []
    for a in ARTICLES:
        link = f"{DOMAIN}/articles/{a['slug']}.html"
        items.append(
            "    <item>\n"
            f"      <title>{html.escape(a['title'])}</title>\n"
            f"      <link>{link}</link>\n"
            f"      <guid isPermaLink=\"true\">{link}</guid>\n"
            f"      <category>{html.escape(a['catLabel'])}</category>\n"
            f"      <pubDate>{rfc822(a['iso'])}</pubDate>\n"
            f"      <description>{html.escape(a['desc'])}</description>\n"
            "    </item>")
    feed = ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n  <channel>\n'
            f"    <title>{BRAND} · {AUTHOR}</title>\n"
            f"    <link>{DOMAIN}/</link>\n"
            f'    <atom:link href="{DOMAIN}/feed.xml" rel="self" type="application/rss+xml"/>\n'
            "    <description>Réseaux, sécurité, cryptographie et audit informatique.</description>\n"
            "    <language>fr</language>\n"
            f"    <lastBuildDate>{now}</lastBuildDate>\n"
            + "\n".join(items) +
            "\n  </channel>\n</rss>\n")
    open(os.path.join(OUT, "feed.xml"), "w", encoding="utf-8").write(feed)


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "articles"))
    open(os.path.join(OUT, "style.css"), "w", encoding="utf-8").write(CSS)
    build_index()
    for a in ARTICLES:
        build_article(a)
    build_404()
    build_about_page()
    build_legal()
    build_feed()
    build_icons()
    # image de partage
    shutil.copy(os.path.join(HERE, "og-image.png"), os.path.join(OUT, "og-image.png"))
    # images deposees dans content/uploads -> /uploads
    if os.path.isdir(os.path.join(CONTENT, "uploads")):
        shutil.copytree(os.path.join(CONTENT, "uploads"), os.path.join(OUT, "uploads"))
    # page /admin : tableau de bord d'administration (commentaires, stats, articles)
    from admin_page import build_admin
    os.makedirs(os.path.join(OUT, "admin"), exist_ok=True)
    open(os.path.join(OUT, "admin", "index.html"), "w", encoding="utf-8").write(
        build_admin(ARTICLES, CMS_URL, API_BASE, BRAND))
    # page de moderation des commentaires : /moderation
    os.makedirs(os.path.join(OUT, "moderation"), exist_ok=True)
    open(os.path.join(OUT, "moderation", "index.html"), "w", encoding="utf-8").write(MODERATION_PAGE)
    # en-tetes de securite pour Cloudflare Pages
    open(os.path.join(OUT, "_headers"), "w").write(
        "/*\n"
        "  X-Content-Type-Options: nosniff\n"
        "  X-Frame-Options: SAMEORIGIN\n"
        "  Referrer-Policy: strict-origin-when-cross-origin\n"
        "  Permissions-Policy: geolocation=(), camera=(), microphone=()\n"
        "  Strict-Transport-Security: max-age=31536000; includeSubDomains\n")
    # robots.txt + sitemap (avec lastmod)
    open(os.path.join(OUT, "robots.txt"), "w").write(
        f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
          f"  <url><loc>{DOMAIN}/</loc><lastmod>{today}</lastmod><changefreq>weekly</changefreq><priority>1.0</priority></url>"]
    for a in ARTICLES:
        sm.append(f"  <url><loc>{DOMAIN}/articles/{a['slug']}.html</loc>"
                  f"<lastmod>{a['iso']}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>")
    sm.append("</urlset>")
    open(os.path.join(OUT, "sitemap.xml"), "w").write("\n".join(sm))
    print("OK ->", OUT)
    for root, _, files in os.walk(OUT):
        for f in files:
            print(" ", os.path.relpath(os.path.join(root, f), OUT))


if __name__ == "__main__":
    main()
