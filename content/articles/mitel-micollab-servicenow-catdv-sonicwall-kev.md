---
title: 'Mitel MiCollab, ServiceNow, CatDV, SonicWall : les plateformes de collaboration et d''administration en première ligne (18-21 décembre 2026)'
cat: securite
catLabel: Sécurité
date: 21 décembre 2026
iso: '2026-12-21'
read: 10 min
excerpt: 'Huit failles Mitel MiCollab activement exploitées entrées au catalogue KEV, ServiceNow et Quantum CatDV attaqués avant correctif, SonicWall SMA 1000 visé : du 18 au 21 décembre, ce sont les outils de collaboration et d''administration qui concentrent les attaques.'
desc: 'Tour d''horizon des failles de la semaine du 18 au 21 décembre 2026 : huit vulnérabilités Mitel MiCollab et MiVB SVI (MISA-2026-0015) ajoutées au catalogue KEV de la CISA, le sandbox escape ServiceNow CVE-2026-138442 exploité avant correctif, le zero-day Quantum CatDV (CVE-2026-156441/156442) utilisé pour créer des comptes administrateurs, et le contournement d''authentification SonicWall SMA 1000 (CVE-2026-152654).'
---

Les semaines se suivent et confirment une tendance de fond : les attaquants visent de plus en plus les **plateformes de collaboration** (téléphonie, visioconférence, gestion de contenu) et les **consoles d'administration**, c'est-à-dire des systèmes centraux, souvent exposés sur Internet et riches en accès. La période du **18 au 21 décembre 2026** en donne quatre illustrations marquantes : Mitel, ServiceNow, Quantum CatDV et SonicWall. Tour d'horizon.

## Mitel MiCollab : huit failles exploitées, trois jours pour corriger

C'est l'événement majeur de la semaine. Le **18 décembre 2026**, la **CISA** (l'agence américaine de cybersécurité) a ajouté à son catalogue **KEV** (vulnérabilités activement exploitées) **huit failles** touchant **Mitel MiCollab** et **MiVoice Business Solution Virtual Instance (MiVB SVI)**, avec une échéance de correction fixée au **21 décembre** pour les agences fédérales, soit trois jours seulement, au titre de la directive BOD 26-04.

MiCollab est une **plateforme de communications unifiées** (téléphonie, messagerie, visioconférence) largement déployée en entreprise. L'affaire est d'autant plus sérieuse que Mitel a confirmé l'**exploitation active** des huit vulnérabilités. L'avis de sécurité de l'éditeur, **MISA-2026-0015**, avait été publié une première fois le **2 décembre** sans identifiants CVE ni correctifs, puis porté à la **révision 3.0 le 17 décembre**, avec la confirmation des attaques et la mise à disposition de correctifs. Au total, l'avis décrit **15 vulnérabilités**, dont ces huit sont exploitées.

Parmi les failles les plus graves :

- **CVE-2026-155121 (CVSS 10,0)** : une **injection de commandes non authentifiée** dans le composant **NuPoint Unified Messaging (NPM)**. Score maximal : un attaquant sans identifiants peut exécuter des commandes sur le serveur.
- **CVE-2026-146868 (CVSS 9,9)** : un **téléversement de fichier arbitraire** dans le composant **MiCollab Client Service**, par un attaquant authentifié, pouvant mener à l'exécution de code. C'est la seule faille qui touche **à la fois** MiCollab et MiVB SVI.
- **CVE-2026-146888 (CVSS 9,0)** : une **injection de commandes** dans le composant de conférence audio, web et vidéo (**AWV**), sans authentification mais nécessitant une conférence valide.

Fait notable, **six des huit** failles exploitées se situent dans le composant **AWV** (conférence). Mitel souligne surtout que l'exploitation **combinée** de ces vulnérabilités « peut en amplifier considérablement l'impact » : enchaînées, elles ouvrent un chemin complet vers la prise de contrôle du serveur. Pour **sept des huit** failles, la CISA n'exige pas seulement le correctif mais aussi une **analyse forensique** : les agences doivent vérifier si le serveur a déjà été compromis, et pas seulement le mettre à jour.

**Produits concernés :** MiCollab 10.3 (version 10.3.0.18) et antérieures. **À faire :** appliquer les correctifs de la révision 3.0 de MISA-2026-0015 (ou, à défaut immédiat, le script de durcissement fourni par Mitel), puis rechercher des traces de compromission.

## ServiceNow : un sandbox escape exploité avant le correctif

Le **17 décembre 2026**, **ServiceNow**, l'une des plateformes de gestion des services informatiques (ITSM) les plus répandues dans les grandes organisations, a divulgué **CVE-2026-138442** (CVSS **9,3**). Il s'agit d'une **évasion de bac à sable** (*sandbox escape*) dans sa plateforme d'IA, permettant une **exécution de code non authentifiée**.

Le point important : ServiceNow indique avoir **détecté une exploitation limitée avant la mise à disposition du correctif**. Autrement dit, des attaquants s'en servaient déjà. La faille a été divulguée aux côtés de **deux autres vulnérabilités non authentifiées**. Compte tenu de la position centrale de ServiceNow (tickets, flux de travail, accès à de nombreux systèmes), une exécution de code non authentifiée y est particulièrement préoccupante. La mise à jour vers les versions corrigées est prioritaire.

## Quantum CatDV : un zero-day pour se créer des comptes administrateurs

Toujours dans la même période, **Quantum** a signalé l'exploitation en **zero-day** de son logiciel **CatDV** (une solution de **gestion d'actifs numériques** et de catalogage de médias). Deux failles, **CVE-2026-156441** et **CVE-2026-156442**, ont été utilisées par des attaquants pour **créer des comptes administrateurs** chez un client exécutant la version **10.8.0** du serveur CatDV.

Le scénario est caractéristique d'un objectif de **persistance** : en se fabriquant un compte administrateur, l'attaquant s'assure un accès durable, indépendant du vecteur d'entrée initial, qui survit souvent aux premières mesures de nettoyage. Les organisations utilisant CatDV doivent appliquer les correctifs de l'éditeur et **auditer la liste des comptes administrateurs** à la recherche de création suspecte.

## SonicWall SMA 1000 : un contournement d'authentification visé

Enfin, le **17 décembre 2026**, **SonicWall** a publié l'avis **SNWLID-2026-0024** concernant **CVE-2026-152654** (CVSS **9,8**), un **contournement d'authentification** dans l'**API REST de la console de gestion** des passerelles d'accès distant **SMA 1000** (firmware 12.4.x).

SonicWall a choisi une formulation prudente, qu'il faut citer telle quelle : l'entreprise dit avoir eu connaissance de « **tentatives d'exploitation suspectées** » visant cette vulnérabilité, tout en précisant que l'exploitation affectant des systèmes clients **reste non confirmée**. La faille permet, lorsque l'interface de gestion est accessible, de contourner l'authentification et potentiellement de prendre le contrôle de l'appareil. Au 21 décembre, elle **ne figurait pas** encore au catalogue KEV de la CISA. **Correctif :** firmware **12.4.3-04052** ou ultérieur. Rappelons que les équipements SMA 1000 ont déjà été ciblés plusieurs fois cette année : il n'y a aucune raison d'attendre pour corriger.

## Ce qu'il faut en retenir

Quatre produits différents, un même enseignement : les **systèmes de collaboration et d'administration** sont devenus des cibles de choix, parce qu'ils sont centraux, souvent exposés et qu'ils donnent accès à beaucoup. Trois constats transversaux :

- **l'exploitation précède souvent le correctif** (ServiceNow, CatDV, et la publication tardive des CVE chez Mitel) : attendre « le patch officiel » ne suffit plus, il faut aussi durcir et surveiller ;
- **corriger ne suffit pas** : quand la CISA impose une analyse forensique (cas Mitel), c'est le signe qu'il faut **chercher des traces de compromission**, pas seulement mettre à jour ;
- **la persistance est l'objectif** : création de comptes administrateurs (CatDV), enchaînement de failles (Mitel). D'où l'importance d'**auditer les comptes** et les accès après tout incident.

**Mesures prioritaires :** réduire l'exposition des interfaces de gestion sur Internet, appliquer sans délai les correctifs des quatre éditeurs, et lancer une recherche de compromission sur les systèmes concernés (comptes créés, fichiers déposés, journaux effacés).

## Sources

- The Hacker News, « Hackers Exploit Eight Mitel MiCollab and MiVoice Flaws, Including Critical RCE Bugs » (18 décembre 2026).
- CISA, catalogue KEV (ajout du 18 décembre 2026) et directive BOD 26-04 ; Mitel, avis MISA-2026-0015 (révision 3.0).
- SOCRadar, « ServiceNow AI Platform Flaw CVE-2026-138442 Exploited » ; Daily Security Review, « Quantum CatDV Zero-Day CVE-2026-156441 Exploited to Create Admins ».
- The Hacker News, « SonicWall Warns of Suspected Exploitation Attempts Targeting Critical SMA 1000 Vulnerability » (18 décembre 2026) ; SonicWall, avis SNWLID-2026-0024.
