# NetSécure — blog de CHANSA NGONGA Georges

Blog professionnel (réseaux, sécurité, cryptographie, audit) publié sur
Cloudflare Pages et accessible sur https://www.chansangonga.com

## Comment ça marche

- Les articles sont dans `content/articles/` (un fichier `.md` par article).
- Les bulletins de veille sont dans `content/veille/`.
- Le script `build.py` lit ces fichiers et génère le site complet dans `site/`.
- À chaque modification envoyée sur GitHub, Cloudflare Pages reconstruit et
  republie le site automatiquement.

## Rédiger un article sans toucher au code

Ouvrez l'éditeur en ligne : **https://www.chansangonga.com/admin**
(connexion avec GitHub). Vous écrivez dans un formulaire, vous enregistrez,
et le site se met à jour tout seul en 1 à 2 minutes.

## Construction (pour Cloudflare Pages)

- Commande de build : `pip install -r requirements.txt && python build.py`
- Dossier de sortie : `site`

## Construire en local (optionnel)

```
pip install -r requirements.txt
python build.py
# le site est généré dans le dossier site/
```
