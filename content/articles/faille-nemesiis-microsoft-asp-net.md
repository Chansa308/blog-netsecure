---
title: 'NemesIIS : la faille Microsoft qui a mis l''ANSSI en alerte'
cat: securite
catLabel: Sécurité
date: 15 décembre 2026
iso: '2026-12-15'
read: 9 min
excerpt: 'Une faille critique d''ASP.NET, exploitée en masse dès sa divulgation, rappelle pourquoi corriger vite ne suffit pas toujours.'
desc: 'NemesIIS (CVE-2026-142748), faille critique de Microsoft ASP.NET : fonctionnement, serveurs touchés, exploitation massive, alerte de l''ANSSI et mesures de remédiation à appliquer sans délai.'
---

En décembre 2026, une seule vulnérabilité a suffi à mettre en alerte les agences de cybersécurité de dizaines de pays. Baptisée **NemesIIS**, elle touche une brique fondamentale des serveurs web Microsoft. En France, l'**ANSSI**, via son centre d'alerte le CERT-FR, a publié un bulletin d'urgence. Voici ce qu'il faut comprendre, et surtout ce qu'il faut faire.

## Qu'est-ce que NemesIIS ?

NemesIIS est le surnom de la vulnérabilité référencée **CVE-2026-142748**. Elle se situe dans **ASP.NET**, la technologie de Microsoft qui fait tourner d'innombrables sites et applications web sur le serveur **IIS** (Internet Information Services). Son score de gravité est de **9,8 sur 10** sur l'échelle CVSS, soit la catégorie "critique", presque le maximum.

Ce qui la rend redoutable tient en une phrase : un attaquant **non authentifié**, c'est-à-dire sans compte ni mot de passe, peut **exécuter son propre code à distance** sur le serveur, à partir d'une **simple requête HTTP**. Autrement dit, il suffit d'envoyer un message bien formé au site pour en prendre le contrôle.

## Comment la faille fonctionne

Le mécanisme est une **injection de code** dans la compilation dynamique d'ASP.NET. De façon simplifiée :

- l'attaquant envoie une adresse (un chemin de fichier) contenant du code et des caractères Unicode particuliers, comme des guillemets ou des séparateurs de ligne ;
- ce chemin contourne une partie des contrôles d'IIS et d'ASP.NET et vise un fichier `.aspx` présent sur une installation standard ;
- ASP.NET recopie ce chemin à l'intérieur du code qu'il génère pour afficher ses messages d'erreur. Le code glissé par l'attaquant "s'échappe" de la chaîne de texte, est compilé, puis exécuté par le serveur.

Le code s'exécute alors avec les droits du **pool d'applications IIS** (souvent `IIS APPPOOL\DefaultAppPool`). La faille est d'autant plus dangereuse qu'elle se trouve dans les **fondations** de la plateforme, et non dans une application précise : tout serveur concerné est exposé, quel que soit le site qu'il héberge.

## Quels serveurs sont touchés

Sont vulnérables les serveurs utilisant **.NET Framework 3.5** et les versions **4.6.2 à 4.8.1**, sur Windows 10, Windows 11 et Windows Server 2016 à 2025. Les anciens **Windows Server 2012 et 2012 R2** seraient également touchés, mais sans correctif disponible.

Bonne nouvelle pour les architectures modernes : **ASP.NET Core, .NET Core et .NET 5 et suivants ne sont pas concernés**. Les environnements **Exchange et SharePoint hébergés sur site** figurent en revanche parmi les plus exposés.

## Une exploitation massive, et immédiate

La particularité de cet épisode, c'est la vitesse. Microsoft a publié son correctif le **8 décembre 2026**, lors de son "Patch Tuesday" mensuel. Dès le lendemain, le CERT-FR constatait des **tentatives d'exploitation**, et un code de démonstration (PoC) était déjà public.

Les chiffres donnent le vertige. Entre les 9 et 10 décembre, un attaquant a compromis **81 serveurs dans 65 organismes publics** américains en **moins de treize heures**. Le bilan outre-Atlantique approche les **80 agences**, dont la NASA, et la campagne mondiale touche désormais **56 pays**. En France, le ministère de l'Économie a reconnu que la **direction générale du Trésor**, à Bercy, avait été visée dans la nuit du 9 au 10 décembre via cette faille.

## Une faille découverte grâce à l'intelligence artificielle

Autre fait marquant : NemesIIS a été découverte par Adam Kues, chercheur chez **Searchlight Cyber**, avec l'aide des modèles d'**intelligence artificielle d'OpenAI**. Les deux acteurs l'ont signalée ensemble à Microsoft le 2 décembre 2026. Le chercheur Kevin Beaumont la présente comme "la première vulnérabilité réelle et à fort impact découverte avec l'aide de l'IA". Un signal, pour les défenseurs comme pour les attaquants, de ce que l'IA change déjà dans la recherche de failles.

## Pourquoi appliquer le correctif ne suffit pas toujours

C'est le point le plus contre-intuitif, et le plus important. Installer la mise à jour **referme la porte**, mais ne chasse pas un attaquant **déjà entré**. Un pirate ayant eu le temps de copier des secrets du serveur (les clés `machineKey` d'ASP.NET, les secrets des fichiers `web.config`) peut **revenir librement** après la mise à jour, en se servant de ces clés volées.

C'est pourquoi le NCSC britannique est allé jusqu'à recommander, dans les cas les plus sensibles, de **réinstaller les serveurs**. L'ANSSI, de son côté, insiste sur une démarche en plusieurs temps, et non sur le seul correctif.

## Que faire : les mesures à appliquer sans délai

En suivant les recommandations de l'ANSSI et des chercheurs :

1. **Installer le correctif** .NET Framework de décembre 2026 correspondant à votre système, puis **redémarrer complètement** le serveur.
2. **Rechercher des traces de compromission** sur les serveurs exposés à Internet avant la mise à jour : web shells, fichiers récents inattendus, processus enfants anormaux de `w3wp.exe`.
3. **Renouveler les clés machine** (`machineKey`) et les secrets des `web.config`, en cas de doute, pour invalider d'éventuelles clés volées.
4. **Surveiller les journaux** IIS et HTTP.sys : chemins anormalement longs, séquences `/.../` ou `\..\`, caractères Unicode encodés, guillemets suspects.
5. Si le correctif est impossible dans l'immédiat : filtrer au niveau d'un **pare-feu applicatif (WAF)**, désactiver ASP.NET s'il est inutile, et **isoler ou retirer** les serveurs 2012 et 2012 R2 qui ne seront pas corrigés.

Pensez aussi à la faille compagne **"iis2bleed" (CVE-2026-145705)**, une fuite d'informations dans HTTP.sys qui peut exposer le contenu des `web.config`. Elle se corrige par la mise à jour cumulative de Windows, distincte de la mise à jour .NET : il faut installer **les deux**.

## Ce que cet épisode nous enseigne

NemesIIS est un cas d'école pour nos cours de sécurité réseau. Il illustre plusieurs principes :

- **La surface d'exposition est le premier risque.** Un serveur web accessible depuis Internet doit être traité comme une cible permanente.
- **La rapidité de correction compte autant que la correction elle-même.** Entre la divulgation et l'exploitation de masse, il s'est écoulé moins d'une journée.
- **Un correctif n'efface pas une intrusion.** La gestion d'incident (recherche de compromission, rotation des secrets) fait partie intégrante de la réponse.
- **La défense en profondeur reste la meilleure assurance.** Segmentation, filtrage applicatif, supervision et sauvegardes testées limitent les dégâts quand une barrière cède.

La sécurité n'est pas un état que l'on atteint une fois pour toutes : c'est un processus que l'on entretient, jour après jour.

## Sources

- Vulnérabilité dans Microsoft .NET (CERTFR-2026-ALE-020), CERT-FR (ANSSI), 9 décembre 2026 (mise à jour des 11 et 14 décembre).
- "Microsoft .NET : l'Anssi alerte sur une faille critique déjà exploitée", Le Monde Informatique, 9 décembre 2026.
- "CVE-2026-142748 (NemesIIS) : détails techniques de cette vulnérabilité IIS", CoreUpdate, décembre 2026.
- "Faille NemesIIS d'ASP.NET exploitée en masse", IT Social, 10 décembre 2026.
- "La NASA et 80 agences américaines piratées via l'IA et les failles Microsoft", Génération-NT, décembre 2026.
- "Cyberattaque à Bercy : la direction générale du Trésor visée via une faille Microsoft", LegiFiscal, décembre 2026 (communiqué du ministère de l'Économie n° 1323 du 11 décembre 2026).
- "Faille critique chez Microsoft : le NCSC britannique recommande de réinstaller les serveurs", MacGeneration, décembre 2026.
- December 2026 Security Updates et .NET Framework Remote Code Execution Vulnerability (CVE-2026-142748), Microsoft Security Response Center, 8 décembre 2026.
