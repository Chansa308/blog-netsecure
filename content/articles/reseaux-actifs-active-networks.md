---
title: 'Les réseaux actifs (active networks) : quand le réseau exécute le code des utilisateurs'
cat: reseaux
catLabel: Réseaux
date: 16 décembre 2026
iso: '2026-12-16'
read: 9 min
excerpt: 'Et si les routeurs ne faisaient pas que transporter les paquets, mais exécutaient le code qu''ils contiennent ? Retour sur une idée des années 1990, ancêtre du SDN et de la NFV.'
desc: 'Comprendre les réseaux actifs (active networks) : définition, origine DARPA, approche par capsules et commutateurs programmables, environnement d''exécution, applications, défis de sécurité et héritage vers le SDN et la NFV. Avec références académiques.'
---

Dans un réseau classique, les routeurs sont **passifs** : ils reçoivent des paquets, lisent leur en tête et les réacheminent, sans jamais regarder ni modifier les données transportées. Dans les années 1990, un courant de recherche a proposé une idée radicale : et si les noeuds du réseau pouvaient **exécuter du code** fourni par les utilisateurs, et adapter leur traitement paquet par paquet ? C'est le concept de **réseau actif** (*active network*). Longtemps resté au stade de la recherche, il a profondément inspiré les réseaux programmables d'aujourd'hui, du SDN à la NFV.

## Qu'est-ce qu'un réseau actif ?

Un réseau actif est une architecture dans laquelle **les commutateurs et les routeurs effectuent des calculs personnalisés sur les messages qui les traversent**. Au lieu de se contenter d'acheminer des bits, un noeud actif peut analyser, transformer, filtrer ou stocker le contenu des paquets, selon un programme qui lui est fourni.

L'idée centrale est que **l'utilisateur peut injecter ses propres programmes dans les noeuds du réseau**. Le traitement devient alors personnalisable, par utilisateur et par application : deux flux traversant le même routeur peuvent y subir des traitements totalement différents. On dit que le réseau est « actif » parce que ses noeuds agissent sur les paquets au lieu de les laisser passer inertes.

## Pourquoi cette idée ?

Le concept de réseau actif est né de discussions au sein de la communauté de recherche financée par la **DARPA** (l'agence de recherche de la défense américaine), en 1994 et 1995. Les chercheurs partaient d'un constat de frustration : les réseaux de l'époque étaient **rigides**. Intégrer une nouvelle technologie ou un nouveau standard dans l'infrastructure partagée prenait des années de normalisation, et toute évolution du service exigeait de modifier les équipements eux mêmes.

L'ambition des réseaux actifs était de **découpler les services réseau du matériel sous jacent** et de permettre le chargement de nouveaux services à la demande, sans attendre le prochain cycle de standardisation. On reconnaît déjà, en filigrane, la motivation qui portera plus tard le SDN et la NFV.

L'article fondateur, « Towards an Active Network Architecture » de David Tennenhouse et David Wetherall (MIT), publié en 1996, pose cette vision. Il est aujourd'hui considéré comme un classique : il a reçu le **Test-of-Time Award** de l'ACM SIGCOMM en 2007, récompensant son influence durable.

## Les deux approches : commutateurs programmables et capsules

La recherche a exploré deux grandes manières de rendre un réseau actif.

### L'approche par commutateurs programmables (approche discrète)

Dans ce modèle, le programme et les données restent **séparés**. Le code de traitement est chargé au préalable dans les noeuds, par un canal distinct. Les paquets qui circulent se contentent de **référencer** la fonction à appliquer, que le noeud exécute. C'est l'approche la plus proche du fonctionnement d'un routeur traditionnel enrichi.

### L'approche par capsules (approche intégrée)

C'est la version la plus audacieuse, et celle qui a le plus marqué les esprits. Ici, **le paquet lui même est un programme** : on remplace le paquet passif par une **capsule**, un petit fragment de code qui s'exécute dans chaque noeud qu'il visite. La capsule décide elle même de ce qui doit se passer : comment elle est traitée, vers où elle est renvoyée, ce qu'elle laisse derrière elle.

Deux mécanismes complètent ce modèle : le **stockage actif**, qui permet à une capsule de laisser un état persistant sur un noeud pour les capsules suivantes ; et l'**extensibilité**, qui permet à une capsule d'installer de nouvelles méthodes réutilisables par les capsules ultérieures.

## L'environnement d'exécution

Faire tourner du code fourni par des utilisateurs à l'intérieur même du réseau pose un problème évident : il faut l'**encadrer**. Chaque noeud actif fournit donc un **environnement d'exécution** (*execution environment*) qui isole les programmes et limite ce qu'ils peuvent faire.

Deux contraintes sont fondamentales. La **sûreté des ressources** : une capsule ne doit pas pouvoir monopoliser le processeur ou la mémoire du noeud, ni partir en boucle infinie. La **sûreté d'accès** : le code d'un utilisateur ne doit pas pouvoir supprimer les capsules des autres, ni modifier les tables de routage qui ne le concernent pas. Le choix de l'encodage du code (code source portable mais lourd, ou format compilé plus efficace) et sa vérification de sûreté sont au coeur de ces travaux.

## Les applications envisagées

Les chercheurs avaient identifié plusieurs usages où le traitement au coeur du réseau apportait un vrai gain :

- les **pare-feu**, placés au plus près du trafic ;
- les **caches et mandataires web** (proxies), pour rapprocher les contenus des utilisateurs ;
- la **communication multipoint** (multicast) et la **fusion d'informations**, où agréger ou dupliquer les données dans le réseau évite de saturer les liens ;
- l'**informatique mobile et nomade** ;
- des traitements sur mesure comme la **compression adaptée** injectée dans le réseau par l'utilisateur.

L'un des enseignements importants du projet **ANTS** (une boîte à outils de réseau actif développée au MIT) fut que l'intérêt le plus convaincant des capsules résidait moins dans l'exécution de code arbitraire partout que dans la capacité à **faire évoluer les services de la couche réseau** sans attendre une normalisation globale.

## Les défis : sécurité et performance

Si les réseaux actifs ne se sont pas imposés à grande échelle, c'est à cause de deux obstacles majeurs, toujours d'actualité pour qui pense la sécurité des réseaux.

- La **sécurité** : introduire du **code mobile** à l'intérieur du réseau élargit considérablement la surface d'attaque. Un noeud qui exécute le code des utilisateurs devient une cible de choix, et l'isolation entre programmes doit être irréprochable.
- La **performance** : exécuter un programme pour chaque paquet est bien plus coûteux que simplement consulter une table de routage. Concilier flexibilité et débit élevé reste difficile.

Le bilan dressé en 1999 autour d'ANTS reconnaissait honnêtement ces difficultés : les réseaux actifs demeuraient un domaine de recherche ouvert, prometteur mais inabouti dans sa forme « pure ».

## L'héritage : du réseau actif au SDN et à la NFV

Les réseaux actifs n'ont pas conquis Internet, mais leurs idées ont essaimé. La séparation entre le service réseau et le matériel, la programmabilité de l'infrastructure, le chargement de fonctions à la demande : ces principes se retrouvent au coeur du **SDN** (*Software-Defined Networking*) et de la **NFV** (*Network Functions Virtualization*), que nous avons présentée dans un article dédié.

Là où les réseaux actifs plaçaient l'intelligence programmable dans chaque paquet, le SDN l'a centralisée dans un contrôleur, et la NFV l'a déplacée dans des fonctions logicielles sur serveurs standards. Trois réponses différentes à une même question posée dès 1994 : **comment rendre le réseau programmable et évolutif ?** À ce titre, les réseaux actifs méritent d'être connus, non comme une curiosité historique, mais comme la racine intellectuelle des réseaux modernes.

## Références

- D. L. Tennenhouse, D. J. Wetherall, « Towards an Active Network Architecture », ACM SIGCOMM Computer Communication Review, vol. 26, n° 2, 1996 (ACM SIGCOMM Test-of-Time Award 2007) : https://www.cs.princeton.edu/courses/archive/fall10/cos561/papers/ActiveNet96.pdf
- D. L. Tennenhouse, J. M. Smith, W. D. Sincoskie, D. J. Wetherall, G. J. Minden, « A Survey of Active Network Research », IEEE Communications Magazine, vol. 35, n° 1, p. 80-86, janvier 1997 : https://dspace.mit.edu/bitstream/handle/1721.1/149265/MIT-LCS-TM-557.pdf
- D. J. Wetherall, « Active Network Vision and Reality: Lessons from a Capsule-Based System (ANTS) », 17th ACM Symposium on Operating Systems Principles (SOSP '99), ACM Operating Systems Review, vol. 34, n° 5, p. 64-79, 1999 : https://sites.cs.ucsb.edu/~ravenben/classes/276/papers/anet-sosp99.pdf
- DARPA Active Networks Program (origine du concept, 1994-1995), présenté dans les références ci dessus.
