---
title: 'Les outils de sécurité et d''identité en première ligne : Barracuda, PingAM, Trellix HX et le choc Orlen'
cat: securite
catLabel: Sécurité
date: 18 décembre 2026
iso: '2026-12-18'
read: 9 min
excerpt: 'Passerelle de messagerie, gestion d''identité, console de détection : les outils censés défendre le réseau sont attaqués. Et chez Orlen, la conséquence devient très concrète.'
desc: 'Analyse des failles de décembre 2026 : Barracuda ESG (CVE-2026-151754), Ping Identity PingAM (CVE-2026-133146) et Drupal (CVE-2026-154269) au catalogue KEV, la console Trellix HX (CVE-2026-13403, CVSS 10,0) exploitée, et la cyberattaque qui a paralysé Orlen dans plusieurs pays.'
---

Nous avons vu récemment que les pare-feu et les consoles d'administration étaient devenus des cibles de choix. Cette semaine confirme une tendance plus troublante encore : ce sont les **outils de sécurité et d'identité eux-mêmes** qui sont attaqués, ceux-là mêmes censés protéger le reste. Et l'affaire Orlen rappelle, au même moment, ce qui se passe quand les défenses cèdent sur une infrastructure critique. Tour d'horizon.

## Barracuda, PingAM et Drupal : trois failles activement exploitées

Le 17 décembre 2026, la **CISA** a ajouté trois vulnérabilités à son catalogue KEV (failles activement exploitées), avec une échéance de correction au 20 décembre pour les agences fédérales américaines.

**Barracuda Email Security Gateway (CVE-2026-151754).** C'est une **injection de commandes système** (OS command injection), non authentifiée, dans la passerelle de messagerie sécurisée de Barracuda. Un attaquant peut exécuter des commandes avec les privilèges **root** sur l'appareil. Sur un nombre limité d'équipements, les chercheurs ont observé le dépôt de **fichiers persistants** et l'**effacement des journaux** (pour masquer l'intrusion). Score de gravité élevé (9,2, certaines sources parlent de 9,8), correctif disponible (version 9.4.0.033). Ironie de la situation : l'équipement qui filtre vos e-mails malveillants devient la porte d'entrée.

**Ping Identity PingAM (CVE-2026-133146).** PingAM est une solution de **gestion des accès et des identités** (IAM), au coeur de l'authentification de nombreuses entreprises. La faille, notée **9,5**, est une « liste incomplète d'entrées interdites » : lors de l'**inscription en libre-service**, un attaquant peut enregistrer un nom d'utilisateur correspondant à une **identité réservée** et obtenir ainsi un accès temporaire à des privilèges qu'il ne devrait pas avoir (élévation de privilèges). Elle touche les déploiements auto-hébergés non durcis. La CISA a imposé une **analyse forensique** pour détecter une éventuelle compromission.

**Drupal Core (CVE-2026-154269).** Dans le module JSON:API du célèbre système de gestion de contenu, une **autorisation manquante** (score 5,3) permet une divulgation d'informations. Drupal a confirmé l'exploitation. Les versions corrigées sont 10.6.24, 11.4.15 et 11.5.1.

## Trellix HX : la console de sécurité elle-même attaquée

Le cas le plus emblématique de la semaine est **Trellix HX**, une console de **détection et réponse sur les postes** (EDR, héritière de FireEye HX) : un outil de défense par excellence. Trois failles ont été publiées le 14 décembre, dont une maximale.

La principale, **CVE-2026-13403**, est une **falsification de requête côté serveur** (SSRF) dans la fonction de génération de PDF de la console. Elle permet à un attaquant **non authentifié d'exécuter des commandes arbitraires** sur la console HX. Son score est de **10,0 sur 10** (échelle CVSS 4.0), le maximum. S'y ajoutent deux contournements : **CVE-2026-107101** (injection d'en-tête Host conduisant à un contournement d'authentification) et **CVE-2026-107105** (contournement d'autorisation permettant le dépôt de fichiers arbitraires dans le répertoire de mises à jour de contenu de sécurité). Toutes touchent HX Console 10.0.5 et les versions antérieures.

Surtout, il ne s'agit pas d'une faille théorique : dès le **5 décembre 2026**, Trellix a confirmé l'**exploitation active** de la vulnérabilité sur ses appareils HX, après des signalements de clients. L'éditeur a publié un correctif d'urgence (Hotfix 22) le 7 décembre et a corrigé sa propre infrastructure HX. Les signalements d'exploitation ont été corroborés par le centre national de cybersécurité néerlandais (NCSC). Compromettre une console EDR, c'est aveugler et détourner l'outil qui surveille tous les postes de l'organisation.

## Orlen : quand l'attaque atteint le monde réel

Au même moment, l'affaire **Orlen** a montré ce que donne une cyberattaque réussie sur une infrastructure critique. Le 17 décembre 2026, le géant énergétique polonais, premier du pays avec environ 3 500 stations-service, a subi ce qu'il a qualifié de « **cyberattaque sérieuse** ».

Les conséquences ont dépassé les frontières de la Pologne :

- la raffinerie de **Płock**, la plus grande du pays, a dû se **déconnecter des systèmes informatiques** du groupe et fonctionner en « mode îlot » (l'approvisionnement en carburant, lui, n'a pas été interrompu) ;
- le groupe a **suspendu les échanges de gaz** sur la bourse polonaise de l'énergie ;
- en **Lituanie**, les **30 stations** du groupe ont été fermées, sans date de réouverture ;
- en **Slovaquie**, les **102 stations** ont fermé dans la journée, paiements par carte et en espèces hors service, distributeurs à l'arrêt ;
- en **République tchèque**, la filiale Orlen Unipetrol a temporairement restreint le traitement des commandes de gros ;
- en Pologne, des **paiements par carte** ont été bloqués dans plusieurs stations.

Orlen a indiqué que l'attaque venait « **probablement de l'Est** », et la presse polonaise (Business Insider Polska, Rzeczpospolita) a évoqué des pirates russes. Cette attribution reste à confirmer, mais l'épisode illustre une réalité : une attaque informatique peut, en quelques heures, paralyser des paiements, des livraisons et des services essentiels dans plusieurs pays à la fois.

## Le fil conducteur : viser les outils de défense et d'identité

Le point commun de ces affaires n'est pas un hasard. Passerelle de messagerie (Barracuda), gestion d'identité (PingAM), console EDR (Trellix HX) : ce sont des outils à **privilèges élevés** et **hautement fiables**, placés au coeur du système d'information.

- Compromettre une **solution d'identité**, c'est potentiellement se fabriquer des accès partout, sans forcer un seul mot de passe.
- Compromettre un **outil de sécurité** (filtrage e-mail, EDR), c'est désactiver ou détourner la défense, et souvent effacer ses propres traces.
- Et l'affaire Orlen rappelle la finalité : derrière les systèmes se trouvent des **services réels**, que les attaquants cherchent à atteindre.

C'est le prolongement direct de ce que nous observions avec les pare-feu, les consoles d'administration et les serveurs web : les attaquants remontent vers le **cœur de confiance** du réseau.

## Que faire concrètement

- **Corriger sans délai** les produits concernés : Barracuda ESG (9.4.0.033), PingAM (durcir et mettre à jour), Drupal (10.6.24 / 11.4.15 / 11.5.1), Trellix HX (Hotfix 22). L'échéance KEV du 20 décembre donne la mesure de l'urgence.
- **Supposer la compromission** là où un outil exposé est resté vulnérable. La CISA a d'ailleurs imposé une **analyse forensique** pour Barracuda et PingAM : recherchez fichiers suspects, comptes créés, journaux effacés.
- **Ne jamais exposer** sur Internet les consoles d'administration et d'identité (EDR, IAM, passerelles). Les placer derrière un VPN ou une liste d'accès, avec authentification multifacteur.
- **Protéger le plan d'identité en priorité** : surveiller les inscriptions et les élévations de privilèges, limiter l'auto-enregistrement, journaliser les accès d'administration.
- **Pour les infrastructures critiques**, séparer strictement l'informatique de gestion (IT) des systèmes industriels (OT), comme l'a fait Orlen en isolant sa raffinerie, afin qu'une attaque sur l'un ne contamine pas l'autre.

La leçon de cette semaine est sévère : un outil de sécurité n'est une protection que s'il est lui-même tenu à jour et correctement isolé. Mal entretenu ou exposé, il devient la cible la plus précieuse.

## Sources

- CISA, "CISA Adds Three Known Exploited Vulnerabilities to Catalog", 17 décembre 2026 : https://www.cisa.gov/news-events/alerts/2026/12/17/cisa-adds-three-known-exploited-vulnerabilities-catalog
- Security Affairs (P. Paganini), "U.S. CISA adds Barracuda, Drupal and Ping Identity PingAM flaws to its KEV catalog", 17 décembre 2026 : https://securityaffairs.com/
- SecurityOnline, "CISA Adds 3 Exploited Flaws to KEV: PingAM, Barracuda ESG, Drupal", 17 décembre 2026 : https://securityonline.info/cisa-kev-catalog-pingam-barracuda-drupal/
- Trellix / WindowsForum, "Trellix HX Zero-Day: Patch CVE-2026-13403 and Two Other Flaws, Check for Compromise", 17 décembre 2026 : https://windowsforum.com/news/trellix-hx-zero-day-patch-cve-2026-13403-and-two-other-flaws-check-for-compromise.457485/
- Rescana, "Trellix HX Console CVE-2026-13403 Flaw Lets Attackers Run Commands Without a Login", 17 décembre 2026 : https://www.rescana.com/post/trellix-hx-console-cve-2026-13403-flaw-lets-attackers-run-commands-without-a-login-confirm-hotfixes-now
- Reuters / Insurance Journal, "Cyberattack Hits Orlen Gas Trading, Plus Czech and Lithuanian Operations", 17 décembre 2026 : https://www.insurancejournal.com/news/international/2026/12/17/896290.htm
- Meduza, "Poland's largest energy company hit by major cyberattack 'from the east'", 17 décembre 2026 : https://meduza.io/en/news/2026/12/17/poland-s-largest-energy-company-hit-by-major-cyberattack-from-the-east-forcing-closure-of-all-its-gas-stations-in-lithuania
