---
title: 'Ivanti déclare compromis tous les secrets confiés à son ITSM cloud, ServiceNow et Apple au catalogue KEV, le W3C piraté via son validateur : les identifiants d''intégration en première ligne'
cat: securite
catLabel: Sécurité
date: 23 décembre 2026
iso: '2026-12-23'
read: 11 min
excerpt: 'Ivanti suspend tout son ITSM cloud après le vol des secrets d''intégration de ses clients, aussitôt réutilisés contre Microsoft 365. En parallèle, ServiceNow et Apple entrent au catalogue KEV, et le W3C est piraté via son propre validateur HTML. Un même fil rouge : les identifiants qui relient les systèmes.'
desc: 'Analyse de la semaine du 22 décembre 2026 : la compromission du cloud ITSM d''Ivanti (vol des secrets d''intégration, abus contre Microsoft 365 par Storm-3429), l''ajout au catalogue KEV de la CISA des failles ServiceNow (CVE-2026-138442) et Apple iOS/iPadOS (CVE-2026-145459), et l''intrusion au W3C via une faille du Nu HTML Checker. Fil conducteur : les identifiants d''intégration comme cible prioritaire.'
---

Il est une catégorie de données plus précieuse encore que les mots de passe des utilisateurs : les **secrets d'intégration**, ces clés et jetons qui permettent à un logiciel de se connecter automatiquement à un autre. Clés d'API, secrets OAuth, certificats, mots de passe de service : ils relient les systèmes entre eux, et celui qui les détient peut souvent se faire passer pour une application de confiance. La semaine du 22 décembre 2026 l'a rappelé de façon spectaculaire, avec trois affaires convergentes : Ivanti, le W3C, et de nouvelles entrées au catalogue KEV. Décryptage.

## Ivanti : tout le cloud ITSM suspendu après le vol des secrets des clients

C'est l'événement majeur. **Ivanti a suspendu, dans le monde entier, l'ensemble de ses environnements ITSM cloud** (gestion des services informatiques, le logiciel de centre de services) le **21 décembre 2026**, pour répondre à une cyberattaque. La particularité, et la gravité, de cet incident tiennent à la nature de ce qui a été volé.

### Le déroulé

Ivanti a détecté une première activité suspecte le **17 décembre 2026** dans son centre de données de la région de Washington (WAZ). Malgré des mesures de confinement initiales (coupure du VPN et de certains services, restrictions d'accès), l'activité malveillante s'est étendue à d'autres environnements à partir du **20 décembre**, avec des connexions suspectes provenant notamment de Hong Kong et de Singapour. Devant cette propagation, l'éditeur a pris la décision radicale de **mettre hors ligne la totalité** de son ITSM cloud le 21 décembre, pour une durée indéterminée.

### Ce qui a été volé : les clés du royaume

Les attaquants ont accédé à une **base de données contenant les identifiants d'intégration** que les clients avaient confiés au service. Ce ne sont pas de simples mots de passe, mais l'éventail complet des secrets qui connectent un centre de services à l'informatique de l'entreprise :

- des **secrets OAuth Exchange** et des **secrets clients Microsoft Entra ID** ;
- des **certificats SAML et ADFS** (fédération d'identité) ;
- des **mots de passe de liaison LDAP** (annuaire) ;
- de nombreuses **clés d'API et jetons d'intégration**.

Autrement dit : tout ce qu'il faut pour se faire passer, auprès d'autres systèmes, pour l'application Ivanti légitime.

### L'exploitation : de la base volée à Microsoft 365

Les attaquants n'ont pas tardé à transformer ce butin en accès concret. À l'aide des secrets dérobés, ils se sont connectés aux **tenants Microsoft 365 des clients**, via l'API **Microsoft Graph**. Microsoft suit cette activité sous le nom de **Storm-3429** : l'acteur a fouillé des boîtes mail et établi un **accès persistant**. Le point clé, et inquiétant, est que ces secrets appartenaient à des **applications réelles et déjà approuvées** : du point de vue de Microsoft Entra ID, rien d'anormal, l'authentification était parfaitement valide. La confiance accordée à l'intégration s'est retournée contre les clients.

Fait notable, **aucune faille « zero-day » n'a été confirmée** : il ne s'agit pas de l'exploitation d'une vulnérabilité logicielle nouvelle, mais de l'accès à une base de secrets. L'incident, bien que survenu chez le fournisseur, devient de fait un **problème Microsoft 365** pour les clients touchés.

### Que faire

Ivanti a demandé à ses clients de **remplacer (faire tourner) tous les secrets** partagés avec le service. Concrètement, pour une organisation concernée :

- **révoquer et régénérer** l'ensemble des secrets confiés à l'ITSM : secrets OAuth/Entra, certificats SAML/ADFS, mots de passe LDAP, clés d'API, jetons ;
- **rechercher des traces de compromission** dans Microsoft 365 (connexions inhabituelles, règles de boîte mail créées) en remontant au moins au **17 décembre** ;
- **auditer les applications et consentements** OAuth dans Entra ID, et révoquer les sessions suspectes.

## ServiceNow et Apple entrent au catalogue KEV

Le **22 décembre 2026**, la **CISA** (l'agence américaine de cybersécurité) a ajouté **deux vulnérabilités** à son catalogue **KEV** (vulnérabilités activement exploitées), sur la base de preuves d'exploitation en cours :

- **CVE-2026-138442** : la faille d'**« unsafe reflection » de la plateforme d'IA de ServiceNow**. C'est la vulnérabilité d'évasion de bac à sable que nous évoquions il y a quelques jours ; son entrée au KEV **confirme officiellement** qu'elle est activement exploitée. Les organisations utilisant ServiceNow doivent appliquer les correctifs sans délai.
- **CVE-2026-145459** : une **injection SQL dans iOS et iPadOS d'Apple**. Une faille de ce type sur des terminaux aussi répandus, ajoutée au KEV, appelle une mise à jour rapide des appareils.

Au titre de la directive **BOD 26-04**, les agences fédérales américaines doivent corriger en priorité ces failles ; pour toutes les autres organisations, le catalogue KEV reste un excellent indicateur des vulnérabilités à traiter en premier.

## Le W3C piraté par sa propre porte : le validateur HTML

Dernière affaire, presque symbolique. Le **World Wide Web Consortium (W3C)**, l'organisation qui définit les standards du web, a été victime d'une intrusion dans son infrastructure interne, par le biais de l'un de ses outils les plus connus des développeurs : son **validateur HTML**.

### Comment

Le validateur HTML du W3C repose sur un logiciel open source, le **Nu HTML Checker**. Celui-ci contenait une **vulnérabilité critique** (exécution de code à distance, de score CVSS 9,8). Le **19 décembre 2026**, un attaquant a envoyé une simple requête HTTP au validateur public et a ainsi pu **exécuter des commandes** sur les serveurs qui l'hébergent. De là, il s'est **déplacé latéralement** vers d'autres systèmes internes, en réutilisant les **clés SSH et mots de passe** trouvés en chemin.

### La détection et l'impact

Le W3C a repéré l'intrusion le **20 décembre**, grâce à une alerte signalant un **jeton d'accès qui n'aurait pas dû exister**, et a coupé l'accès de l'attaquant le jour même, sans activité observée après 16h40 UTC. L'attaquant est néanmoins resté environ **32 heures** à l'intérieur. Il a pu copier des **empreintes (hachages) de mots de passe** de comptes, et accéder à des enregistrements internes : courriels, documents, données de configuration. En réponse, le W3C a **réinitialisé tous les mots de passe** de comptes et laissé ses validateurs hors ligne le temps de reconstruire ses systèmes.

### La leçon

Un outil public, en apparence anodin et exposé à Internet, a servi de **point d'entrée** vers le réseau interne. C'est l'illustration parfaite d'un principe de sécurité : tout service exposé est une porte, et une faille dans un composant open source largement déployé (ici, un validateur utilisé et auto-hébergé par de nombreuses organisations) peut avoir des conséquences bien au-delà de l'outil lui-même.

## Le fil rouge : les identifiants d'intégration en première ligne

Ces trois affaires, en apparence distinctes, racontent la même histoire. Le maillon visé n'est plus seulement l'utilisateur ou le serveur, mais les **identifiants qui relient les systèmes** :

- chez **Ivanti**, ce sont les secrets d'intégration des clients, volés puis rejoués contre Microsoft 365 ;
- au **W3C**, ce sont les clés SSH et mots de passe trouvés de proche en proche, qui ont permis le mouvement latéral ;
- et **ServiceNow** comme Ivanti rappellent que les **plateformes d'intégration** (centres de services, plateformes d'IA) sont des cibles de choix, car elles concentrent les accès à tout le reste.

Trois enseignements pratiques en découlent :

- **traiter les secrets comme des actifs critiques** : les faire tourner régulièrement, limiter leur portée, les stocker dans des coffres dédiés, et surveiller leur usage ;
- **se méfier de la confiance implicite** : un secret valide ne garantit pas une intention légitime. Les contrôles d'**accès conditionnel** et la détection d'anomalies restent indispensables, même pour des applications approuvées ;
- **réduire la surface exposée** : corriger sans délai les composants accessibles depuis Internet (validateurs, API, plateformes cloud) et surveiller leurs journaux.

À l'heure où tout est intégré à tout, la sécurité des **identités machine et des secrets** devient aussi importante que celle des mots de passe humains. C'est désormais là que se joue une part décisive de la défense.

## Sources

- BleepingComputer, « Ivanti shuts down ITSM cloud services after AI-driven cyberattack » (22 décembre 2026).
- SOCRadar, « Ivanti ITSM Breach: Storm-3429 Hits Microsoft 365 Tenants » (22 décembre 2026) ; avis client d'Ivanti.
- CISA, « CISA Adds Two Known Exploited Vulnerabilities to Catalog » (22 décembre 2026) : CVE-2026-138442 (ServiceNow) et CVE-2026-145459 (Apple iOS/iPadOS).
- Cybersecurity News et The Cyber Sec Guru, sur l'intrusion au W3C via le Nu HTML Checker (22-23 décembre 2026) ; déclarations du W3C.
