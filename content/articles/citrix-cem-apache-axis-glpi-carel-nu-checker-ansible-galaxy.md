---
title: 'Citrix Endpoint Management pillé via Apache Axis, GLPI, CAREL et Nu Html Checker au catalogue KEV, Ansible Galaxy compromis : les plateformes d''administration et la chaîne logicielle en première ligne'
cat: securite
catLabel: Sécurité
date: 30 décembre 2026
iso: '2026-12-30'
read: 12 min
excerpt: 'Le cloud Citrix Endpoint Management vidé de ses secrets via une faille d''Apache Axis 1.4, quatre failles GLPI, CAREL boss et Nu Html Checker ajoutées au catalogue KEV, le registre Ansible Galaxy compromis pendant trois semaines : fin 2026, les attaquants visent le trousseau de clés.'
desc: 'Analyse des incidents de fin décembre 2026 : brèche de Citrix Endpoint Management cloud via CVE-2026-90436 (Apache Axis 1.4), ajout au catalogue KEV de la CISA de CVE-2026-161211 (Nu Html Checker, brèche du W3C), CVE-2026-52728 et CVE-2020-15175 (GLPI) et CVE-2026-149358 (CAREL boss), compromission du registre Ansible Galaxy, et recommandations pratiques.'
---

Pendant que beaucoup d'équipes informatiques étaient en congé de fin d'année, les attaquants ont visé des cibles bien précises : non pas les postes de travail, mais **les outils qui servent à administrer les autres**. Une console de gestion des téléphones professionnels, un outil de gestion de parc, des superviseurs de climatisation, un validateur HTML et le registre officiel d'Ansible : ces cinq incidents racontent la même histoire. **Celui qui compromet l'outil d'administration hérite de tous ses droits.**

## Citrix Endpoint Management : un composant de 2006 ouvre la porte du cloud

**Citrix Endpoint Management (CEM)** est un service cloud qui permet aux entreprises de gérer et sécuriser les téléphones, les tablettes et les applications de leurs employés (MDM). Le **24 décembre 2026**, un attaquant a pris le contrôle d'un serveur du service en exploitant **CVE-2026-90436**, une faille connue d'un composant tiers : **Apache Axis 1.4**, un moteur de services web SOAP **qui n'est plus maintenu et date de 2006**. À partir de ce serveur, il a atteint des identifiants de service, des bases de données clients et des sauvegardes. Citrix a rendu l'incident public le **28 décembre**.

**La faille.** Le bulletin **CTX697472** la classe **critique** (CVSS **9,8**) : une **désérialisation** d'un message d'erreur SOAP entrant permet d'instancier des classes à distance, **sans authentification**. Toutes les versions d'Apache Axis 1.x jusqu'à la 1.4 sont touchées. Les défenseurs n'avaient pourtant aucune excuse de l'ignorer : la faille figurait **au catalogue KEV de la CISA depuis novembre 2026**.

**Les données copiées** sont particulièrement sensibles :

- noms, adresses e-mail et numéros de mobile ;
- détails des appareils, y compris l'**historique de localisation** ;
- paramètres d'annuaire et de passerelle ;
- **identifiants, jetons, certificats et clés**, notamment les jetons Apple VPP et DEP et les certificats APNs.

Point remarquable : Citrix considère comme exposés **tous** les identifiants et clés stockés pour un client touché, **y compris les valeurs chiffrées**. Le nombre de clients concernés n'a pas été communiqué : « certains, pas tous », selon l'éditeur, qui les a prévenus directement. Les clients qui exploitent eux-mêmes **XenMobile Server** sur site n'ont pas été touchés par le vol ; un correctif distinct existe pour eux.

**Ce que Citrix demande :** remplacer les identifiants, jetons, certificats et clés stockés, réinitialiser les mots de passe de l'annuaire, surveiller toute activité inhabituelle des appareils depuis le 24 décembre, et se méfier du **phishing** qui utiliserait les noms et numéros volés.

## Quatre failles activement exploitées au catalogue KEV

Le **29 décembre 2026**, la CISA a ajouté quatre vulnérabilités à son catalogue **KEV** (*Known Exploited Vulnerabilities*), sur la base de preuves d'exploitation active : **CVE-2020-15175** (GLPI), **CVE-2026-52728** (plugin GenericObject de GLPI), **CVE-2026-149358** (CAREL boss) et **CVE-2026-161211** (Nu Html Checker). Les agences fédérales américaines ont jusqu'au **1er janvier 2027** pour corriger. Pour les autres organisations, aucune obligation légale, mais le catalogue KEV reste la meilleure liste de priorités qui existe.

### Nu Html Checker : le validateur qui a ouvert le réseau du W3C

Le **Nu Html Checker** (vnu) est le moteur libre de validation HTML qui tourne derrière validator.w3.org, et que beaucoup d'organisations hébergent elles-mêmes. Sa faille **CVE-2026-161211** (CVSS **9,8**) permet l'**exécution de commandes à distance** : lorsque le checker fonctionne comme service web, n'importe qui peut lui fournir un fichier de schéma par URL, **sans authentification**. Elle permet aussi de lire des fichiers locaux. Versions touchées : **antérieures à 26.12.22**.

Le **W3C** en a fait les frais avant même la publication de la faille. Le **19 décembre**, l'attaquant exécute des commandes sur les serveurs du validateur ; le **20 décembre**, le W3C détecte l'intrusion et coupe l'accès ; le **21 décembre**, il informe le public. L'attaquant est resté **environ 32 heures** dans le réseau. Données potentiellement compromises : les **hashes des mots de passe** des comptes W3C, des bases internes de membres et participants, et les e-mails du personnel et du conseil. Le W3C a **réinitialisé tous les mots de passe** ; le validateur HTML restera hors ligne jusqu'à son déploiement dans un environnement plus isolé, et les autres validateurs (CSS, Link Checker) sont suspendus par précaution.

### GLPI : l'outil de gestion de parc visé deux fois

**GLPI** est très répandu, notamment dans les administrations et les universités, pour gérer le parc informatique et l'assistance.

- **CVE-2026-52728** (plugin **GenericObject**, CVSS **8,9**) : renommer un type d'actif permet de faire écrire du **code PHP** dans un fichier. Cela exige normalement des droits, mais les attaquants l'ont **enchaînée** avec **CVE-2026-46422**, une faille XSS stockée du plugin **Formcreator**, pour obtenir une exécution de code à distance **sans authentification**. Version recommandée : **2.14.16** sur GLPI 10 (la 2.14.15 corrige cette CVE mais laisse deux autres failles ouvertes).
- **CVE-2020-15175** (cœur de GLPI, CVSS **7,4**) : une faille de l'endpoint `pluginimage.send.php` permet de supprimer le fichier qui protège les dossiers privés, exposant ensuite **les données de session et les journaux**. Elle touche les versions **antérieures à 9.5.2**. Une faille de **2020** encore exploitée en 2026 : tout est dit sur les installations jamais mises à jour.

### CAREL boss : quand la climatisation devient une cible

**CVE-2026-149358** (CVSS **9,3**) vient d'un **compte administrateur intégré aux identifiants prévisibles**. Un attaquant distant peut prendre le contrôle des systèmes de **climatisation et de CVC**, et modifier consignes, plannings et alarmes. Des attaques ont été observées dès novembre. Correctif : **Service Pack 1.15.0** (avec le hotfix 20260501 pour boss mini) ; en attendant, restreindre l'accès au port **TCP 8443**. CAREL invite ses clients à rechercher des indicateurs de compromission. Dans une salle serveurs, une climatisation sabotée peut provoquer une panne matérielle aussi sûrement qu'un rançongiciel.

## Ansible Galaxy : le registre d'automatisation compromis pendant trois semaines

**Ansible Galaxy** (galaxy.ansible.com) est le registre officiel où les administrateurs téléchargent des **collections**, des paquets d'automatisation qui configurent serveurs, équipements réseau et environnements cloud. Le site est hors ligne depuis le **26 décembre 2026**, et la communauté Ansible a confirmé un incident de sécurité le **28 décembre**. Selon la société **Lava**, qui l'a découvert, l'intrusion a commencé le **7 décembre** via une faille **zero-day**.

**Le mode opératoire** est instructif :

1. l'attaquant publie une dizaine de collections **presque vides**, dont la seule « documentation » renvoie vers un fragment contenant le code malveillant ;
2. Galaxy exécute **`ansible-doc`** sur chaque collection importée pour générer sa documentation, ce qui **importe et exécute** le code Python de la collection dans le processus d'import ;
3. ce processus détient les identifiants de Galaxy (mot de passe PostgreSQL, stockage, jeton de service Kubernetes) : le code récupère les fichiers d'identifiants, interroge les métadonnées cloud, puis la base de données pour obtenir **les jetons OAuth GitHub des utilisateurs** et le hash du mot de passe administrateur ;
4. détail remarquable, les résultats sont écrits dans le **journal d'erreur d'import**, que Galaxy affiche à l'auteur de l'upload : **aucun serveur externe**, donc aucun indicateur réseau à bloquer.

**Le risque :** avec ces accès, un attaquant pouvait potentiellement publier des **mises à jour malveillantes de collections de confiance**, c'est-à-dire une attaque de la **chaîne d'approvisionnement logicielle** à l'échelle mondiale.

**Ce qui a été vérifié :** la société **StepSecurity** a retrouvé les **1 026 versions** de **318 collections** publiées entre le 7 et le 26 décembre et n'a trouvé **aucune modification malveillante** dans les collections qu'un utilisateur installerait. Elle précise toutefois que ce n'est pas un « feu vert » : on ignore encore si Automation Hub hébergé a été touché et ce que l'attaquant a fait des identifiants volés.

## Le fil rouge : les outils qui ont « les clés de la maison »

- **Des outils à privilèges élevés** : une console MDM gère tous les téléphones, GLPI connaît tout le parc, Ansible pousse des configurations sur tous les serveurs, un superviseur CAREL pilote la climatisation. Compromettre l'outil, c'est obtenir tous ses droits.
- **Des composants oubliés** : Apache Axis 1.4 n'est plus maintenu depuis 2006, la faille GLPI date de 2020. La **dette technique** devient une porte d'entrée.
- **Des services « annexes » mal isolés** : un simple validateur HTML public a servi de point d'entrée vers le réseau interne du W3C.
- **La chaîne logicielle** : avec Ansible Galaxy, l'attaque ne vise pas une victime mais le **fournisseur commun** de milliers de victimes.
- **Le calendrier** : du 7 au 24 décembre, en pleine période de fêtes, quand la surveillance est réduite.

## Recommandations pratiques

**Citrix Endpoint Management (cloud)** : remplacer tous les identifiants, jetons, certificats et clés stockés ; réinitialiser les mots de passe de l'annuaire ; prévenir les utilisateurs d'un risque de phishing ciblé (SMS ou e-mail usurpant le service informatique). **XenMobile Server sur site** : appliquer le correctif du bulletin CTX697472.

**GLPI** : passer à une version supportée, mettre GenericObject en **2.14.16**, vérifier Formcreator, et **ne pas exposer GLPI directement sur Internet** (VPN ou reverse proxy avec authentification).

**CAREL boss** : appliquer le Service Pack 1.15.0, restreindre le port TCP 8443 et rechercher des traces de compromission.

**Nu Html Checker en service web** : mettre à jour vers **26.12.22** et renouveler les identifiants accessibles au service.

**Ansible Galaxy** :

- ne rien retélécharger depuis Galaxy tant que Red Hat n'a pas publié la liste des versions touchées, et **inventorier** tout ce qui a été téléchargé depuis le 7 décembre ;
- **révoquer l'application OAuth « Ansible Galaxy »** dans GitHub si vous vous y êtes connecté avec GitHub, et renouveler les jetons API Galaxy ;
- vérifier les collections avec des sources **extérieures à Galaxy** (tags git, releases GitHub) en comparant les empreintes **SHA-256** : le contenu de Galaxy n'étant pas signé, les signatures n'aident pas ;
- si vous hébergez votre propre Galaxy ou Automation Hub : mettre `run_ansible_doc = False` dans `/etc/galaxy-importer/galaxy-importer.cfg` et renouveler les identifiants des workers d'import.

**Pour tous :**

- suivre le **catalogue KEV** de la CISA et traiter ses entrées en priorité ;
- tenir un **inventaire des composants logiciels (SBOM)** pour repérer les bibliothèques abandonnées comme Apache Axis ;
- **isoler les outils d'administration** dans un réseau dédié, avec authentification forte (MFA) et **moindre privilège** ;
- maintenir une veille et une capacité de réponse, **y compris pendant les congés**.

## Et chez nous ?

Dans nos universités et nos entreprises en RDC, **GLPI** est souvent l'outil de gestion de parc choisi parce qu'il est libre et gratuit ; **Ansible** gagne du terrain dans l'administration des serveurs ; et le **cloud** devient la norme pour gérer les appareils mobiles. La leçon est simple : un outil gratuit ou externalisé n'est pas un outil sans entretien. **Inventorier, corriger et isoler** les outils d'administration est à la portée de toute équipe informatique, quelle que soit sa taille.

Fin 2026, les attaquants ne cherchent plus seulement à forcer la porte d'entrée : ils visent **le trousseau de clés**. Pour le défenseur, la priorité est claire : connaître ses outils d'administration, les mettre à jour, les isoler et surveiller leurs accès.

## Sources

- SecurityWeek, « Citrix Cloud Service Hacked via Known Apache Vulnerability » ; CyberScoop, « Citrix confirms Endpoint Management cloud breach and customer data theft » (décembre 2026) ; Citrix, bulletin CTX697472.
- CISA, catalogue KEV (ajout du 29 décembre 2026) ; SecurityOnline, « CISA Adds 4 Exploited Flaws to KEV: GLPI, CAREL boss » ; avis GitHub GHSA-h42g-x9f9-rgvr (Nu Html Checker).
- BleepingComputer, « W3C resets all account passwords after hackers breach its systems » (23 décembre 2026) ; eSecurity Planet, « W3C Resets All Account Passwords After HTML Validator Breach ».
- StepSecurity, « Ansible Galaxy Compromise: What We Verified Across 1,026 Collection Versions » ; Lava Security, « Ansible Galaxy Registry Breach: Full Technical Details » ; SiliconANGLE, « Hackers breach Ansible Galaxy automation workflow registry » (28 décembre 2026).
