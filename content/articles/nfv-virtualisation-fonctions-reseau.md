---
title: 'La NFV (Network Functions Virtualization) : quand le réseau devient logiciel'
cat: reseaux
catLabel: Réseaux
date: 16 décembre 2026
iso: '2026-12-16'
read: 10 min
excerpt: 'Pare-feu, routeurs, équilibreurs de charge : la virtualisation des fonctions réseau transforme ces boîtiers en logiciels. Principes, architecture ETSI et enjeux.'
desc: 'Comprendre la NFV (Network Functions Virtualization) : définition, origine, architecture ETSI (VNF, NFVI, MANO), différence avec le SDN, avantages, limites et enjeux de sécurité.'
---

Pendant des décennies, chaque fonction du réseau a eu sa boîte dédiée : un pare-feu matériel, un routeur matériel, un équilibreur de charge matériel, une sonde matérielle. La **NFV**, pour *Network Functions Virtualization* (virtualisation des fonctions réseau), renverse cette logique : elle transforme ces équipements spécialisés en **logiciels** qui tournent sur des serveurs standards. C'est l'une des évolutions les plus importantes du réseau de ces dix dernières années. Voici ce qu'il faut en comprendre.

## Qu'est-ce que la NFV ?

La NFV est une approche qui consiste à **découpler les fonctions réseau du matériel propriétaire** sur lequel elles tournaient, pour les exécuter sous forme de logiciels sur une infrastructure informatique banalisée (serveurs x86, stockage et commutateurs standards).

Une fonction réseau, c'est n'importe quel service traité par un équipement dédié : pare-feu, routeur, commutateur, équilibreur de charge, passerelle VPN, système de détection d'intrusion, contrôleur d'accès, etc. Avec la NFV, ces fonctions deviennent des **VNF** (*Virtualised Network Functions*), c'est-à-dire des machines virtuelles ou des conteneurs qui rendent le même service, mais en logiciel.

L'analogie la plus parlante est celle de la téléphonie. Avant, il fallait un téléphone fixe, un répondeur et un fax, chacun étant un appareil distinct. Aujourd'hui, un seul smartphone fait tout cela avec des applications. La NFV applique exactement cette idée au réseau : au lieu d'acheter un boîtier par fonction, on fait tourner plusieurs fonctions, sous forme d'applications, sur une même infrastructure mutualisée.

## D'où vient la NFV ?

La NFV n'est pas née dans les laboratoires d'un seul constructeur, mais d'un besoin partagé par les **opérateurs de télécommunications**. En octobre 2012, un groupe de grands opérateurs mondiaux publie un livre blanc fondateur lors du congrès *SDN and OpenFlow World Congress* à Darmstadt, en Allemagne. Leur constat : multiplier les boîtiers matériels propriétaires coûte cher, immobilise de l'espace et de l'énergie, et surtout **freine l'innovation**, car chaque nouveau service impose l'achat et l'installation d'un nouvel équipement.

Pour structurer cette idée, un groupe de normalisation est créé au sein de l'**ETSI** (l'Institut européen des normes de télécommunications) : l'ISG NFV (*Industry Specification Group*). C'est lui qui publiera les spécifications de référence, à commencer par le cadre architectural **ETSI GS NFV 002**, qui fait toujours autorité aujourd'hui.

## L'architecture NFV selon l'ETSI

Le cadre défini par l'ETSI organise la NFV en **trois grands domaines**. Les comprendre, c'est comprendre la NFV.

### 1. Les VNF (les fonctions, en logiciel)

Les **VNF** sont les fonctions réseau virtualisées elles-mêmes : le pare-feu logiciel, le routeur logiciel, la passerelle logicielle. Chaque VNF rend un service précis et peut être composée de plusieurs machines virtuelles travaillant ensemble. Plusieurs VNF peuvent être enchaînées pour former un **service réseau** complet (par exemple : pare-feu, puis équilibreur de charge, puis cache web).

### 2. La NFVI (l'infrastructure qui les fait tourner)

La **NFVI** (*NFV Infrastructure*) est l'ensemble des ressources matérielles et logicielles sur lesquelles s'exécutent les VNF. Elle comprend trois types de ressources (**calcul**, **stockage**, **réseau**) et surtout une **couche de virtualisation** (un hyperviseur, ou une plateforme de conteneurs) qui transforme le matériel physique en ressources virtuelles distribuables. C'est la NFVI qui permet à une même machine physique d'héberger plusieurs VNF de clients ou de services différents.

### 3. Le MANO (l'orchestration et la gestion)

C'est la partie la plus spécifique de la NFV, détaillée dans la spécification **ETSI GS NFV 006**. Le **NFV-MANO** (*Management and Orchestration*) est le cerveau qui déploie, surveille, met à l'échelle et supprime les VNF automatiquement. Il se compose de trois blocs :

- le **VIM** (*Virtualised Infrastructure Manager*) gère les ressources de la NFVI (il sait quelles ressources sont libres, les alloue et les libère) ;
- le **VNFM** (*VNF Manager*) gère le cycle de vie des VNF (création, mise à jour, mise à l'échelle, suppression) ;
- le **NFVO** (*NFV Orchestrator*) coordonne l'ensemble, assemble les VNF en services réseau de bout en bout et orchestre les ressources à grande échelle.

Sans le MANO, la NFV ne serait qu'un ensemble de machines virtuelles. C'est l'orchestration qui lui donne son intérêt : pouvoir déployer un nouveau service réseau en quelques minutes, par logiciel, sans toucher au matériel.

## NFV, SDN et virtualisation : ne pas confondre

Ces trois notions sont liées mais distinctes, et les étudiants les confondent souvent.

- La **virtualisation** classique transforme un serveur physique en plusieurs machines virtuelles. C'est la brique de base.
- La **NFV** utilise cette virtualisation pour remplacer des **équipements réseau** matériels par des logiciels.
- Le **SDN** (*Software-Defined Networking*) sépare le **plan de contrôle** du **plan de données** du réseau, pour piloter l'acheminement du trafic de façon centralisée et programmable.

NFV et SDN sont **complémentaires** mais indépendants. On peut faire de la NFV sans SDN, et inversement. En pratique, les deux se marient très bien : le SDN sait acheminer intelligemment le trafic entre des VNF que la NFV a déployées.

## Les avantages de la NFV

- **Réduction des coûts** : moins de matériel propriétaire, mutualisation des serveurs, baisse de la consommation d'énergie et d'espace.
- **Agilité** : un nouveau service se déploie par logiciel, en minutes, au lieu de semaines d'achat et d'installation.
- **Élasticité** : une fonction peut être automatiquement démultipliée en période de forte charge, puis réduite ensuite, grâce à l'orchestration.
- **Innovation** : il devient possible de tester un service, de le modifier ou de le retirer sans immobiliser du matériel.

## Les limites et les défis

La NFV n'est pas une solution magique. Elle apporte ses propres difficultés :

- **La performance** : un pare-feu logiciel sur serveur standard n'atteint pas toujours le débit d'un boîtier spécialisé. Des techniques d'accélération (DPDK, SR-IOV) sont souvent nécessaires.
- **La complexité du MANO** : l'orchestration multi-fournisseurs reste difficile à mettre en œuvre et à exploiter.
- **La maturité opérationnelle** : exploiter un réseau logiciel demande des compétences nouvelles, à la croisée du réseau et de l'informatique.

## NFV et sécurité

Virtualiser le réseau déplace et élargit la surface d'attaque, un point crucial pour tout responsable sécurité.

- **La couche de virtualisation devient critique** : compromettre l'hyperviseur ou la plateforme de conteneurs, c'est potentiellement compromettre toutes les VNF qu'il héberge.
- **L'isolation entre VNF** doit être rigoureuse : plusieurs fonctions, parfois de clients différents, cohabitent sur le même matériel.
- **L'orchestrateur (MANO) est une cible de choix** : il a les droits de déployer et de reconfigurer des fonctions réseau entières. C'est exactement le type de **plan de contrôle** que les attaquants cherchent à atteindre, comme nous l'avons vu avec les consoles d'administration récemment exploitées.

La bonne nouvelle, c'est que la NFV permet aussi de **déployer la sécurité plus vite** : insérer un pare-feu virtuel ou une sonde dans une chaîne de services devient une opération logicielle, applicable à grande échelle.

## Des exemples concrets

La NFV est déjà partout, souvent sans qu'on la nomme :

- le **CPE virtuel** (vCPE), qui remplace le boîtier installé chez le client par des fonctions hébergées dans le réseau de l'opérateur ;
- le **cœur de réseau mobile virtualisé**, pierre angulaire de la **5G**, où les fonctions du cœur sont entièrement logicielles ;
- le **SD-WAN**, qui s'appuie largement sur des fonctions réseau virtualisées ;
- les **pare-feu, routeurs et équilibreurs de charge virtuels** proposés par les fournisseurs de cloud.

## En résumé

La NFV fait passer le réseau d'une logique de **boîtiers** à une logique de **logiciels**. Portée par l'ETSI depuis 2012, elle s'articule autour de trois domaines : les fonctions virtualisées (VNF), l'infrastructure qui les héberge (NFVI) et l'orchestration qui les pilote (MANO). Couplée au SDN, elle est devenue le socle des réseaux d'opérateurs modernes et de la 5G. Pour l'ingénieur réseau, elle n'est plus une option de laboratoire : c'est la façon dont se construit, aujourd'hui, une grande partie du réseau.

## Sources

- ETSI, "Network Functions Virtualisation (NFV)" (page de référence de l'ISG NFV) : https://www.etsi.org/technologies/nfv
- ETSI GS NFV 002, "Network Functions Virtualisation (NFV); Architectural Framework" : https://www.etsi.org/deliver/etsi_gs/NFV/001_099/002/01.02.01_60/gs_NFV002v010201p.pdf
- ETSI GS NFV 006, "Management and Orchestration; Architectural Framework Specification" (NFV-MANO) : https://www.etsi.org/deliver/etsi_gs/NFV/001_099/006/04.05.01_60/gs_nfv006v040501p.pdf
- ETSI GS NFV 003, "Terminology for Main Concepts in NFV" : https://www.etsi.org/standards
