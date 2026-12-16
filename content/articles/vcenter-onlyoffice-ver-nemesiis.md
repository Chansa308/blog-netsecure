---
title: 'Consoles d''administration et portails web en première ligne : vCenter, ONLYOFFICE et le ver NemesIIS'
cat: securite
catLabel: Sécurité
date: 16 décembre 2026
iso: '2026-12-16'
read: 9 min
excerpt: 'En une seule semaine, trois incidents majeurs visent le même maillon : les interfaces d''administration et les portails web exposés sur Internet.'
desc: 'VMware vCenter (CVE-2026-123903) exploité et clés SSO volées, ONLYOFFICE (CVE-2026-142119) ajouté au catalogue KEV de la CISA, et un ver qui automatise l''exploitation de NemesIIS (CVE-2026-142748) : analyse et mesures à prendre.'
---

La semaine du 15 décembre 2026 a été dense pour les équipes de sécurité. Trois évènements, en apparence sans rapport, racontent en réalité la même histoire : les **consoles d'administration** et les **portails web** exposés sur Internet sont devenus la cible prioritaire des attaquants. Un serveur de virtualisation VMware vidé de ses secrets en moins de 70 secondes, une suite bureautique ajoutée en urgence au catalogue des failles activement exploitées, et une faille Microsoft déjà critique qui se transforme en **ver** auto propagé. Voici ce qu'il faut retenir, et ce qu'il faut faire.

## VMware vCenter : une console d'administration vidée en 69 secondes

Le 15 décembre 2026, la **CISA** (l'agence américaine de cybersécurité) a ajouté la vulnérabilité **CVE-2026-123903** à son catalogue des failles activement exploitées (KEV), avec une échéance de correction au 18 décembre pour les agences fédérales. Son score de gravité est de **9,8 sur 10**.

La faille se trouve dans le **VMware Directory Service** (vmdir), l'annuaire LDAP qui alimente l'authentification unique (**SSO**) de vCenter, c'est-à-dire la console centrale qui pilote des environnements de virtualisation entiers. Le défaut est un **contournement d'authentification** : un attaquant non authentifié, disposant d'un simple accès réseau au service, peut se faire passer pour l'administrateur SSO et effectuer des opérations privilégiées dans l'annuaire, comme créer des comptes administrateur ou lire les données sensibles du SSO.

Le plus préoccupant est le scénario d'attaque documenté par la société Hive Pro et relayé par The Register. Un attaquant, décrit comme **assisté par IA**, a exploité la faille contre une organisation au Japon environ cinq jours après la publication du correctif par Broadcom. Techniquement, l'exploit revendique l'identité de l'administrateur SSO lors d'une négociation d'authentification (liaison SASL SRP), puis envoie une preuve volontairement invalide composée de 20 octets à zéro. En **69 secondes**, le programme a extrait plus de 1 500 entrées de l'annuaire (utilisateurs, groupes, comptes de service) et dérobé la **clé privée servant à signer les jetons SAML**.

C'est là toute la gravité : cette clé permet de **forger des jetons de connexion valides**. Appliquer le correctif referme la porte d'entrée, mais **ne récupère pas la clé volée**. Tant que le certificat de signature n'a pas été réémis, l'attaquant peut continuer à se fabriquer des accès. Broadcom avait divulgué la faille juste avant la fête de Thanksgiving ; les versions corrigées sont les 9.1.2, 9.0.2.0300 et 8.0 U3m.

## ONLYOFFICE : un portail bureautique au catalogue KEV

Le même jour, la CISA a ajouté une seconde faille à son catalogue : **CVE-2026-142119**, dans **ONLYOFFICE Workspace**, la suite collaborative open source utilisée comme portail bureautique (documents, courriel, agenda) par de nombreuses organisations. Score de gravité : **9,8 sur 10** également.

Il s'agit d'une **exécution de code à distance avant authentification**, classée comme une vérification insuffisante de l'authenticité des données (CWE-345). Concrètement, la faille repose sur une **désérialisation non sûre** liée à un mauvais contrôle d'intégrité du `ViewState` sur la **page de connexion**. En clair : un attaquant peut faire exécuter son code au serveur avant même de s'authentifier, en passant par l'interface de login elle-même.

Sont concernées les installations **ONLYOFFICE Workspace 12.8 et antérieures tournant sous Mono** (sous Linux), lorsque l'interface d'authentification est accessible depuis le réseau. Le correctif est intégré à la version **12.9.0**. La faille a été découverte par Barricade Cyber Solutions au cours d'une réponse à incident en octobre 2026, avec un avis publié le 10 décembre. Un signe d'exploitation à surveiller : l'apparition de **nouveaux fichiers `.aspx`, `.ashx`, `.txt` ou `.config`** sous `/var/www/onlyoffice`.

## NemesIIS : la faille se transforme en ver

Enfin, la faille **NemesIIS** (**CVE-2026-142748**), que nous avons détaillée dans un précédent article, vient de franchir un cap. Le 14 décembre 2026, les chercheurs d'**ESET** ont annoncé avoir observé un **ver auto propagé** exploitant cette vulnérabilité d'ASP.NET, soit six jours seulement après la publication du correctif par Microsoft (8 décembre).

Baptisé **NemesIIS Autohunt** par ses auteurs, ce logiciel malveillant est conçu pour **découvrir, exploiter et signaler** tout seul les serveurs **IIS / ASP.NET** exposés sur Internet. Il scanne le réseau mondial, identifie (par empreinte) les hôtes vulnérables, tente l'exploitation via CVE-2026-142748, puis **télécharge une charge malveillante de l'étape suivante**. Il prend en charge aussi bien des cibles désignées par l'attaquant qu'une sélection automatique des victimes, et a été repéré dans plus de **70 pays**.

L'enjeu d'échelle est considérable. Selon l'unité Cortex Xpanse de Palo Alto Networks (Unit 42), plus de **1,2 million d'instances ASP.NET** étaient exposées sur Internet, réparties sur environ 869 000 adresses IP. Un ver supprime le dernier obstacle des attaquants : le temps. Là où l'exploitation manuelle prenait des heures, l'automatisation permet de balayer et d'infecter en continu, et plusieurs familles (rançongiciels, mineurs de cryptomonnaie) utilisent déjà la faille. Comme pour vCenter, corriger ne suffit pas : il faut **rechercher un éventuel accès résiduel** (porte dérobée, webshell) laissé avant le correctif.

## Le point commun : le plan de contrôle

Ces trois affaires visent le même type de cible : non pas de simples postes de travail, mais le **plan de contrôle** du système d'information. vCenter administre toute une infrastructure virtualisée ; ONLYOFFICE est un portail collaboratif ouvert aux utilisateurs ; IIS / ASP.NET fait tourner les applications web elles mêmes. Trois interfaces légitimes, souvent exposées sur Internet pour des raisons de confort, et trois points d'entrée vers le cœur du réseau.

La leçon est constante : **une interface d'administration ou un portail web accessible depuis Internet est une surface d'attaque de premier ordre**. Quand la faille permet une exécution de code ou un contournement d'authentification avant connexion, la barrière du mot de passe ne protège plus rien.

## Que faire concrètement

- **Inventorier** les consoles d'administration et portails exposés : vCenter, ONLYOFFICE, serveurs IIS / ASP.NET, mais aussi pare-feu, VPN, hyperviseurs et interfaces web diverses.
- **Réduire l'exposition** : ne jamais publier une console d'administration directement sur Internet. La placer derrière un VPN, un réseau restreint ou une liste d'accès, et activer l'authentification multifacteur.
- **Corriger sans délai** : vCenter vers 9.1.2 / 9.0.2.0300 / 8.0 U3m ; ONLYOFFICE Workspace vers 12.9.0 ; pour NemesIIS, appliquer la mise à jour .NET Framework du 8 décembre puis **redémarrer** le serveur.
- **Supposer la compromission** là où un service vulnérable est resté exposé. Pour vCenter, **réémettre le certificat de signature SAML** et faire tourner les secrets, car le correctif ne récupère pas la clé volée. Pour IIS, chercher les webshells et accès résiduels. Pour ONLYOFFICE, vérifier l'apparition de fichiers suspects sous `/var/www/onlyoffice`.
- **Suivre le catalogue KEV de la CISA** : même sans obligation légale, une faille qui y figure est, par définition, déjà exploitée. Les échéances fédérales (ici le 18 décembre) donnent une bonne mesure de l'urgence.

Dans les trois cas, le réflexe gagnant est le même : **diminuer la surface d'attaque du plan de contrôle**, segmenter, journaliser, et traiter toute console exposée comme une cible déjà repérée.

## Sources

- CISA, "CISA Adds Two Known Exploited Vulnerabilities to Catalog", 15 décembre 2026 : https://www.cisa.gov/news-events/alerts/2026/12/15/cisa-adds-two-known-exploited-vulnerabilities-catalog
- The Register / Cryptobriefing, "AI-assisted attacker exploited VMware vCenter flaw to steal SSO signing key", 15 décembre 2026 : https://cryptobriefing.com/vmware-vcenter-bug-exploited-sso-signing-key/
- CybersecurityNews, "CISA Warns of Critical VMware vCenter Vulnerability Exploited in Attacks", 16 décembre 2026 : https://cybersecuritynews.com/vmware-vcenter-vulnerability-cve-2026-123903/
- WindowsForum, "CISA Flags Exploited VMware vCenter and ONLYOFFICE Flaws", 15 décembre 2026 : https://windowsforum.com/news/cisa-flags-exploited-vmware-vcenter-and-onlyoffice-flaws-patch-and-check-for-compromise.457081/
- SecurityOnline, "CISA Adds 2 Exploited Flaws to KEV: vCenter, ONLYOFFICE", 15 décembre 2026 : https://securityonline.info/cisa-kev-catalog-vmware-vcenter-onlyoffice/
- The Hacker News, "Self-Spreading Worm Exploits Critical ASP.NET RCE Flaw to Infect Microsoft IIS Servers", 15 décembre 2026 : https://thehackernews.com/2026/12/self-spreading-worm-exploits-critical.html
- ESET / BleepingComputer, "Hackers automate NemesIIS exploitation with self-spreading malware", 15 décembre 2026 : https://www.bleepingcomputer.com/news/security/hackers-automate-nemesiis-exploitation-with-self-spreading-malware/
- Unit 42 (Palo Alto Networks), "NemesIIS: Critical Unauthenticated Vulnerabilities in Microsoft IIS, ASP.NET Actively Exploited", 12 décembre 2026 : https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/
