---
title: 'Pare-feu et VPN en première ligne : Cisco ASA/FTD noté 10,0, FortiWeb et SAP NetWeaver attaqués'
cat: securite
catLabel: Sécurité
date: 17 décembre 2026
iso: '2026-12-17'
read: 8 min
excerpt: 'Le 16 décembre, la CISA ajoute 22 failles activement exploitées à son catalogue, dont deux notées 10,0. Les équipements censés protéger le réseau sont devenus les cibles.'
desc: 'Analyse des failles critiques de décembre 2026 : Cisco ASA/FTD (CVE-2026-131524, CVSS 10,0), FortiWeb (CVE-2026-142383) et SAP NetWeaver (CVE-2026-120017), et les 22 ajouts au catalogue KEV de la CISA. Pourquoi les pare-feu et VPN sont en première ligne, et que faire.'
---

Il y a une ironie cruelle en cybersécurité : les équipements que l'on installe pour **protéger** le réseau, pare-feu et passerelles VPN en tête, sont parmi les plus visés par les attaquants. Le 16 décembre 2026 l'a rappelé avec force. En une seule journée, la **CISA** a ajouté **22 vulnérabilités activement exploitées** à son catalogue KEV, dont **deux notées 10,0 sur 10**, le maximum possible. En tête de liste : les pare-feu Cisco. Voici ce qu'il faut comprendre, et ce qu'il faut faire.

## Cisco ASA et FTD : la note maximale de 10,0

La faille la plus grave est référencée **CVE-2026-131524**. Elle touche le **serveur web VPN** des logiciels **Cisco Secure Firewall ASA** (Adaptive Security Appliance) et **Secure Firewall Threat Defense (FTD)**, deux produits de pare-feu parmi les plus répandus en entreprise. Son score est de **10,0 sur 10**, la note maximale de l'échelle CVSS.

Techniquement, il s'agit d'un **dépassement de tampon** (heap-based buffer overflow) dans la façon dont le serveur web VPN traite un tampon interne. Les conséquences sont maximales : un attaquant **non authentifié**, à distance, peut **exécuter du code avec les privilèges root** sur le pare-feu, ou le faire planter (déni de service). Autrement dit, il peut prendre le contrôle complet de l'équipement qui garde l'entrée du réseau. Le composant vulnérable est actif **dès que le VPN d'accès à distance est activé**, et Cisco précise qu'il **n'existe aucune solution de contournement** : seule la mise à jour protège.

Deux détails aggravent le tableau. D'abord, la faille est **exploitée depuis au moins novembre 2026**, avant même sa divulgation publique du 16 décembre. Ensuite, le correctif n'est pas nouveau : Cisco indique l'avoir livré dans ses **mises à jour de durcissement de septembre 2026**, mais les clients n'ont appris l'existence de la faille qu'au moment de l'avis. La CISA a inscrit la faille à son catalogue KEV le jour même, le 16 décembre, avec une échéance au 19 décembre pour les agences fédérales.

## FortiWeb : le pare-feu applicatif contourné

Deuxième équipement de sécurité visé : **FortiWeb**, le pare-feu applicatif web (WAF) de Fortinet, censé protéger les applications web contre les attaques. La faille **CVE-2026-142383** est une **traversée de répertoire** (path traversal) dans l'interface graphique d'administration. Elle permet à un attaquant non authentifié de **contourner l'authentification et d'exécuter des requêtes en tant qu'administrateur**. Son score est de **9,8 sur 10**.

D'après l'avis de Fortinet (FG-IR-26-280), les versions concernées s'étendent sur plusieurs branches : FortiWeb 8.0.2 à 8.0.5, 7.6.5 à 7.6.9, 7.4.10 à 7.4.13, et 7.2.12. La mise à jour vers une version corrigée est nécessaire. Là encore, c'est l'outil de défense lui même qui devient la porte d'entrée.

## SAP NetWeaver : l'autre note de 10,0

La seconde faille notée **10,0** de ce lot vise **SAP NetWeaver AS ABAP** et la plateforme ABAP, socle applicatif de très nombreux systèmes de gestion d'entreprise. Référencée **CVE-2026-120017**, il s'agit d'une **vérification insuffisante d'une signature cryptographique** (CWE-347) qui conduit, dans certaines configurations, à un **contournement d'authentification**. Publiée au NVD le 10 novembre 2026, elle figure elle aussi dans le lot ajouté au catalogue KEV le 16 décembre. Sans être un pare-feu, SAP NetWeaver est une cible de choix : il donne accès au coeur des données métier de l'organisation.

## 22 failles en un jour : à quoi sert le catalogue KEV ?

Ces trois vulnérabilités font partie d'un **lot de 22 failles** ajoutées le même jour par la CISA, réparties sur dix-sept éditeurs (Cisco, SAP, Fortinet, Veeam, F5, Apple, Apache, Microsoft, Google, Zyxel et d'autres). Le catalogue total est ainsi passé à environ 1 850 entrées.

Le **catalogue KEV** (*Known Exploited Vulnerabilities*) n'est pas une simple liste de failles théoriques. Il recense uniquement les vulnérabilités pour lesquelles la CISA dispose de **preuves d'exploitation réelle**. Y figurer signifie donc : « ce n'est plus hypothétique, des attaques ont lieu ». Pour les agences fédérales américaines, une directive (BOD 26-04) impose des **délais de correction** stricts, ici le 19 décembre pour 18 des 22 entrées. Pour toutes les autres organisations, même sans obligation légale, le catalogue KEV est un excellent **ordre de priorité** : il indique précisément quelles failles corriger en premier.

## Pourquoi les pare-feu et VPN sont en première ligne

Le point commun de ce lot n'est pas un hasard. Les **pare-feu, VPN et pare-feu applicatifs** présentent une combinaison idéale pour l'attaquant :

- ils sont, par nature, **exposés sur Internet** : c'est leur rôle d'être le point de contact du réseau avec l'extérieur ;
- ils bénéficient d'une **confiance élevée** et se trouvent souvent au périmètre, avec une vue sur l'intérieur du réseau ;
- compromettre un pare-feu, c'est obtenir une position idéale pour pénétrer plus loin, et souvent avec les **privilèges les plus élevés** (root).

C'est le prolongement direct de ce que nous observions récemment avec les consoles d'administration (vCenter, ONLYOFFICE) et les serveurs web (NemesIIS) : les attaquants ciblent en priorité les **équipements de périmètre et les interfaces exposées**, car un seul d'entre eux, mal corrigé, ouvre tout le reste.

## Que faire

- **Corriger en urgence** les équipements concernés : Cisco ASA/FTD vers les versions corrigées, FortiWeb vers une version non vulnérable, SAP NetWeaver selon les notes de SAP. Pour Cisco, rappelons qu'il **n'y a pas de contournement** : la mise à jour est la seule option.
- **Supposer la compromission** là où un équipement vulnérable est resté exposé, surtout pour Cisco (exploité depuis novembre). Rechercher les traces d'accès anormal, et renouveler les secrets et certificats hébergés sur l'équipement.
- **Réduire l'exposition** : n'exposer l'interface d'administration d'un pare-feu ou d'un WAF que lorsque c'est indispensable, et la restreindre par liste d'accès. Ne jamais laisser une interface de gestion ouverte à tout Internet.
- **Utiliser le catalogue KEV comme boussole** : vérifier régulièrement les ajouts et traiter en priorité les équipements qui y figurent.

La leçon de décembre 2026 est claire : la sécurité du périmètre ne se résume pas à **posséder** un pare-feu, mais à le **maintenir à jour**. Un équipement de sécurité non corrigé n'est pas une protection, c'est une cible.

## Sources

- CISA, "CISA Adds 22 Known Exploited Vulnerabilities to Catalog", 16 décembre 2026 : https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog
- BleepingComputer, "Cisco warns of max severity ASA, FTD firewall flaw exploited in attacks", 16 décembre 2026 : https://www.bleepingcomputer.com/news/security/cisco-warns-of-max-severity-asa-ftd-firewall-flaw-exploited-in-attacks/
- Sophos, "Cisco ASA and FTD vulnerability (CVE-2026-131524) in active exploitation", 16 décembre 2026 : https://www.sophos.com/en-us/vulnerability-advisories/cve-2026-131524
- Field Effect, "Active exploitation of Cisco ASA and FTD VPN vulnerability", 16 décembre 2026 : https://fieldeffect.com/blog/active-exploit-of-cisco-asa-and-ftd-vpn-vulnerability
- SecurityOnline, "CISA Adds 22 Exploited Flaws to KEV: Cisco ASA, SAP, FortiWeb", 16 décembre 2026 : https://securityonline.info/cisa-kev-catalog-22-exploited-flaws-cisco-sap-fortiweb/
