---
title: 'SD-WAN et MPLS : comprendre, comparer et faire cohabiter les deux technologies du réseau étendu'
cat: reseaux
catLabel: Réseaux
date: 22 décembre 2026
iso: '2026-12-22'
read: 12 min
excerpt: 'MPLS, la valeur sûre des réseaux d''entreprise, face au SD-WAN, l''approche logicielle et agile. Comment fonctionnent-ils, en quoi diffèrent-ils, et pourquoi les entreprises les combinent de plus en plus souvent.'
desc: 'Article détaillé sur le SD-WAN et le MPLS : principes de fonctionnement du MPLS (commutation de labels, LSR/LER, VPN MPLS), architecture du SD-WAN (overlay, séparation des plans, routage applicatif, orchestration centralisée), comparaison coûts/performance/sécurité, scénarios hybrides et lien avec le SASE, avec références (MEF 70.1, RFC 3031, Cisco, Gartner).'
---

Pendant près de vingt ans, le **MPLS** a été le choix par défaut pour relier les sites d'une entreprise : fiable, prévisible, mais coûteux et long à déployer. Depuis quelques années, le **SD-WAN** bouscule cet ordre établi en proposant un réseau étendu piloté par logiciel, plus souple et moins cher. Faut-il pour autant jeter le MPLS ? La réalité est plus nuancée : ces deux technologies ne jouent pas tout à fait dans la même catégorie, et de nombreuses entreprises les font aujourd'hui cohabiter. Cet article explique en profondeur comment elles fonctionnent, ce qui les distingue, et comment choisir.

## Le besoin : qu'est-ce qu'un réseau étendu (WAN) ?

Un **réseau étendu** (WAN, *Wide Area Network*) relie des sites géographiquement distants : un siège, des agences, des usines, des centres de données, et de plus en plus le cloud. Sa mission est de transporter le trafic entre ces sites de façon fiable, sécurisée et performante. Pendant longtemps, deux grandes options s'offraient aux entreprises : louer des liaisons spécialisées à un opérateur (coûteuses mais garanties), ou passer par Internet (bon marché mais sans garantie). Le MPLS et le SD-WAN sont deux réponses, de générations différentes, à ce même problème.

## Le MPLS : la commutation par labels

### Le principe

Le **MPLS** (*Multiprotocol Label Switching*) est une technique de transport normalisée par l'IETF dans la **RFC 3031**. Son idée centrale est simple mais puissante : au lieu d'examiner l'adresse IP de destination à chaque routeur (une opération coûteuse qui exige de consulter une grande table de routage), on attache à chaque paquet une **étiquette** courte (un *label*). Les routeurs du cœur de réseau ne regardent alors plus que cette étiquette pour commuter le paquet, très rapidement, le long d'un chemin prédéterminé.

On parle de réseau **orienté connexion** : le chemin, appelé **LSP** (*Label Switched Path*), est établi à l'avance. MPLS se situe « entre » les couches 2 et 3 du modèle OSI, ce qui lui vaut parfois le surnom de technologie de « couche 2,5 ».

### Les acteurs

Dans un réseau MPLS, on distingue deux rôles :

- le **LER** (*Label Edge Router*), ou routeur de périphérie, situé à l'entrée et à la sortie du réseau de l'opérateur. À l'entrée, il **ajoute** l'étiquette au paquet (opération dite *push*) ; à la sortie, il la **retire** (*pop*) ;
- le **LSR** (*Label Switching Router*), ou routeur de cœur, qui se contente de **remplacer** une étiquette par une autre (opération *swap*) et de transmettre le paquet au LSR suivant, le long du LSP.

La distribution des étiquettes entre routeurs est assurée par des protocoles dédiés, principalement **LDP** (*Label Distribution Protocol*) ou **RSVP-TE** lorsque l'on veut faire de l'ingénierie de trafic.

### Les VPN MPLS

L'usage le plus répandu du MPLS en entreprise est le **VPN MPLS de niveau 3** (L3VPN), décrit dans la **RFC 4364**. Il permet à un opérateur de faire transiter, sur une même infrastructure partagée, les réseaux de nombreux clients tout en les **isolant** parfaitement les uns des autres. Chaque client a l'impression de disposer d'un réseau privé, d'où le terme de VPN. C'est cette capacité d'isolation, combinée à des engagements de qualité, qui a fait le succès du MPLS.

### Les forces et les limites

La grande force du MPLS est la **qualité de service** (QoS). L'opérateur s'engage contractuellement, via un **SLA** (*Service Level Agreement*), sur la latence, la gigue (variation de latence) et le taux de perte de paquets. Pour des applications sensibles comme la voix sur IP ou la visioconférence, cette prévisibilité est précieuse.

Les limites, elles, sont surtout économiques et pratiques :

- le **coût** : la bande passante MPLS est bien plus chère que l'accès Internet, souvent plusieurs fois plus ;
- les **délais de déploiement** : raccorder un nouveau site peut prendre des semaines, voire des mois ;
- la **rigidité** : les modifications passent par l'opérateur ;
- l'**inadaptation au cloud** : MPLS a été conçu pour relier des sites entre eux, pas pour accéder efficacement à des applications dans le cloud (SaaS, IaaS). Faire remonter tout le trafic cloud vers un centre de données central avant de ressortir vers Internet (effet dit de « trombone ») dégrade les performances.

## Le SD-WAN : un réseau étendu piloté par logiciel

### Le principe

Le **SD-WAN** (*Software-Defined Wide Area Network*) applique au réseau étendu les principes du **réseau défini par logiciel** (SDN) : séparer le **plan de contrôle** (les décisions : quels chemins, quelles règles) du **plan de données** (l'acheminement effectif des paquets), et centraliser l'intelligence dans un **contrôleur** logiciel.

Concrètement, le SD-WAN crée un **réseau de recouvrement** (*overlay*) : une couche virtuelle de tunnels chiffrés qui s'appuie sur **n'importe quel transport sous-jacent** (*underlay*) disponible : un accès Internet fibre ou ADSL, un lien 4G/5G, et même... un lien MPLS. Le SD-WAN est donc **indifférent au transport** (*transport-agnostic*) : il agrège plusieurs liens et répartit intelligemment le trafic entre eux.

### Les composants

Le standard **MEF 70.1**, publié par le MEF Forum, définit un vocabulaire et une architecture communs pour les services SD-WAN. On retrouve essentiellement :

- le **SD-WAN Edge** : l'équipement (physique ou virtuel) installé sur chaque site, qui établit les tunnels et applique les règles ;
- le **contrôleur** et l'**orchestrateur** : le cerveau centralisé, qui diffuse la configuration et les politiques à tous les sites depuis une interface unique ;
- les **politiques applicatives** : des règles qui décrivent comment traiter chaque type d'application.

Un élément distinctif, souligné par le MEF, est l'**Internet Breakout** : la capacité d'envoyer certains flux (par exemple vers Microsoft 365) **directement** vers Internet depuis le site local, au lieu de les faire transiter par un point central.

### Le routage applicatif, cœur de la valeur

La fonctionnalité la plus emblématique du SD-WAN est le **routage par application** (*application-aware routing*). Le SD-WAN identifie l'application à laquelle appartient chaque flux (voix, visioconférence, ERP, sauvegarde, navigation web...) puis choisit, en temps réel, le meilleur chemin selon des critères mesurés en continu : latence, gigue, perte de paquets. Si un lien se dégrade, le trafic sensible bascule automatiquement vers un autre lien, sans coupure perceptible. On parle de **steering dynamique** et de **basculement** (*failover*) applicatif.

### Les autres atouts

- le **déploiement sans intervention** (*zero-touch provisioning*) : un équipement envoyé sur un site se configure tout seul en se connectant à l'orchestrateur ;
- la **gestion centralisée** : une seule console pour tout le réseau, au lieu de configurer chaque routeur un par un ;
- la **réduction des coûts** : en remplaçant tout ou partie du MPLS par des accès Internet, bien moins chers ;
- l'**agilité** : ajouter un site ou changer une politique prend des minutes.

## MPLS contre SD-WAN : le comparatif

Il faut éviter un contresens fréquent : MPLS et SD-WAN ne sont pas strictement comparables. Le **MPLS est un service de transport** (l'underlay), tandis que le **SD-WAN est une couche de pilotage** (l'overlay) qui peut utiliser le MPLS comme l'un de ses transports. Cela dit, du point de vue de l'entreprise qui doit choisir comment relier ses sites, la comparaison reste éclairante.

| Critère | MPLS | SD-WAN |
|---|---|---|
| Nature | Service de transport (opérateur) | Surcouche logicielle (overlay) |
| Qualité de service | Garantie par contrat (SLA) | Optimisée dynamiquement, sans garantie de bout en bout sur Internet |
| Coût | Élevé | Réduit (accès Internet) |
| Délai de déploiement | Semaines à mois | Jours, voire heures |
| Accès au cloud | Indirect, peu optimisé | Direct (Internet Breakout) |
| Gestion | Via l'opérateur | Centralisée, en autonomie |
| Sécurité | Isolation par le VPN MPLS | Chiffrement des tunnels, intégration SASE |
| Résilience | Lien unique (sauf redondance payante) | Multi-liens, basculement automatique |

## Pourquoi les deux cohabitent : le WAN hybride

Dans la pratique, la question « MPLS **ou** SD-WAN ? » se transforme souvent en « MPLS **et** SD-WAN ». C'est l'approche du **WAN hybride** : on conserve un lien MPLS pour les flux les plus critiques et sensibles à la latence (téléphonie, applications métier internes), et on ajoute un ou plusieurs accès Internet pilotés par le SD-WAN pour le reste (cloud, navigation, sauvegardes, trafic invité). Le SD-WAN orchestre l'ensemble et répartit le trafic selon les politiques définies.

Cette stratégie offre le meilleur des deux mondes : la **garantie** du MPLS là où elle est indispensable, l'**économie et l'agilité** du SD-WAN partout ailleurs. Beaucoup d'entreprises l'adoptent comme étape de transition, réduisant progressivement la part du MPLS à mesure qu'elles gagnent en confiance.

## SD-WAN et sécurité : vers le SASE

Déporter le trafic directement vers Internet depuis chaque site (l'Internet Breakout) augmente la surface d'exposition : chaque site devient un point d'accès à Internet à sécuriser. C'est pourquoi le SD-WAN est de plus en plus associé à une approche de sécurité intégrée, le **SASE** (*Secure Access Service Edge*), un modèle popularisé par le cabinet **Gartner** en 2019. Le SASE fusionne les fonctions réseau du SD-WAN et des fonctions de sécurité délivrées dans le cloud : pare-feu *as a service* (FWaaS), passerelle web sécurisée (SWG), accès réseau *zero trust* (ZTNA), courtier de sécurité cloud (CASB). L'objectif est d'appliquer une sécurité cohérente, quel que soit l'endroit d'où l'utilisateur se connecte.

## Comment choisir : quelques repères

- **Peu de sites, trafic surtout interne et très sensible à la latence** (centres d'appels, applications temps réel) : le MPLS garde tout son sens, éventuellement en WAN hybride.
- **Nombreux sites, forte dépendance au cloud et au SaaS, budget contraint** : le SD-WAN apporte des gains rapides.
- **Déploiements rapides, sites temporaires, télétravail** : l'agilité du SD-WAN et le *zero-touch provisioning* sont décisifs.
- **Exigences fortes de sécurité et de mobilité** : orientez-vous vers une architecture SD-WAN intégrée au SASE.

Dans tous les cas, la décision doit reposer sur une analyse concrète : cartographier les applications, mesurer leurs besoins (latence, bande passante, criticité), évaluer la qualité des accès Internet disponibles sur chaque site, et chiffrer le coût total sur plusieurs années.

## Conclusion

Le MPLS n'est pas mort, et le SD-WAN n'est pas une solution miracle. Le premier reste une référence de fiabilité pour le trafic critique ; le second apporte l'agilité, l'optimisation applicative et les économies qu'exige un monde devenu *cloud-first*. L'avenir du réseau étendu n'est pas dans l'opposition, mais dans la **complémentarité** : un SD-WAN intelligent, orchestré de façon centralisée, s'appuyant sur une combinaison de transports (Internet et, au besoin, MPLS), et sécurisé par une approche SASE. Pour l'ingénieur réseau, comprendre finement ces deux technologies n'est plus une option : c'est la clé pour concevoir les infrastructures d'aujourd'hui et de demain.

## Références

- IETF, **RFC 3031**, *Multiprotocol Label Switching Architecture* (E. Rosen, A. Viswanathan, R. Callon), janvier 2001.
- IETF, **RFC 4364**, *BGP/MPLS IP Virtual Private Networks (VPNs)*, février 2006.
- MEF Forum, **MEF 70.1**, *SD-WAN Service Attributes and Service Framework*, novembre 2021 (première version MEF 70, juillet 2019).
- Gartner, *The Future of Network Security Is in the Cloud* (introduction du modèle SASE), août 2019 ; et *Magic Quadrant for SD-WAN / WAN Edge Infrastructure*.
- Cisco, documentation *Catalyst SD-WAN* (ex-Viptela) et *MPLS Configuration Guide*.
- Fortinet et VMware (VeloCloud), documentations techniques sur le Secure SD-WAN et le routage applicatif.
