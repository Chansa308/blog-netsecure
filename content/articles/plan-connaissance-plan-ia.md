---
title: 'Plan de connaissance et plan d''IA : vers des réseaux qui se comprennent eux-mêmes'
cat: reseaux
catLabel: Réseaux
date: 16 décembre 2026
iso: '2026-12-16'
read: 10 min
excerpt: 'Après le plan de données, de contrôle et de gestion, un nouveau plan émerge : celui où le réseau raisonne sur lui-même grâce à l''intelligence artificielle.'
desc: 'Comprendre le plan de connaissance (Knowledge Plane de David Clark, 2003), le Knowledge-Defined Networking et le plan d''IA moderne (ETSI ENI, ZSM, réseaux intentionnels, 6G). Définitions, différences, enjeux de sécurité. Avec références.'
---

Un réseau informatique s'organise traditionnellement en **plans** (en anglais *planes*), des couches fonctionnelles qui séparent les rôles. Mais depuis une vingtaine d'années, une idée revient avec force : ajouter un plan dédié non pas au transport ou à la configuration, mais à la **connaissance** et à l'**intelligence**. Le réseau pourrait alors raisonner sur lui-même, se diagnostiquer et s'adapter tout seul. Cet article retrace cette idée, du **plan de connaissance** imaginé en 2003 au **plan d'IA** des réseaux 5G et 6G d'aujourd'hui.

## Rappel : les plans classiques du réseau

Pour situer le propos, rappelons les trois plans historiques d'un réseau :

- le **plan de données** (ou plan d'acheminement) transporte effectivement les paquets d'un point à un autre ;
- le **plan de contrôle** décide des chemins : c'est lui qui construit les tables de routage ;
- le **plan de gestion** supervise, configure et surveille l'ensemble.

Ces trois plans suffisent à faire fonctionner un réseau, mais ils ne lui donnent aucune **compréhension** de ce qu'il fait. Un routeur applique des règles ; il ne sait pas *pourquoi*, ne détecte pas seul une anomalie subtile et ne s'améliore pas avec l'expérience. C'est précisément ce manque que le plan de connaissance veut combler.

## Le plan de connaissance (Knowledge Plane)

En 2003, David Clark et ses collègues du MIT publient un article devenu une référence : « A Knowledge Plane for the Internet », présenté à la conférence ACM SIGCOMM. Ils y proposent un **nouveau construit** : le **plan de connaissance** (*Knowledge Plane*), un système réparti et omniprésent dans le réseau, qui **construit et entretient des modèles de haut niveau de ce que le réseau est censé faire**, afin de rendre des services et de donner des conseils aux autres éléments du réseau.

La grande originalité de cette proposition est son appui sur les outils de l'**intelligence artificielle** et des **systèmes cognitifs**. Les auteurs défendent l'idée qu'il faut des techniques de raisonnement, et pas seulement des algorithmes figés, pour gérer une infrastructure aussi complexe qu'Internet. Leur vision : un réseau capable de **s'assembler** à partir d'instructions de haut niveau, de **se réorganiser** quand les besoins changent, de **découvrir automatiquement** ce qui ne va pas, puis de **corriger** le problème ou de l'**expliquer**.

Le plan de connaissance est, par nature, **intelligent** : il rassemble et agrège l'information sur le comportement du réseau, il raisonne, il agit sur le résultat de son raisonnement, et il **apprend** de son expérience passée. En 2003, l'idée était en avance sur les capacités techniques de l'époque. Elle est longtemps restée un horizon de recherche, faute d'outils assez mûrs. Ce sont deux évolutions ultérieures qui vont la rendre réaliste.

## Du plan de connaissance au Knowledge-Defined Networking

En 2016-2017, une équipe menée par Albert Mestres et Albert Cabellos (Universitat Politècnica de Catalunya) revisite l'idée dans un article intitulé « Knowledge-Defined Networking », publié dans l'ACM SIGCOMM Computer Communication Review. Leur constat : deux paradigmes récents rendent enfin le plan de connaissance applicable.

- Le **SDN** (*Software-Defined Networking*) centralise le contrôle et offre une **vue globale** du réseau, ainsi qu'un point unique pour le programmer.
- La **télémétrie** et l'**analyse de réseau** (*network analytics*) fournissent une observation riche et en temps réel de ce qui se passe.

En combinant SDN, télémétrie, analyse et plan de connaissance, les auteurs définissent le **Knowledge-Defined Networking (KDN)**. Concrètement, le plan de connaissance utilise l'**apprentissage automatique** (*machine learning*) et l'apprentissage profond pour transformer les données de télémétrie en **connaissance**, puis exploite cette connaissance pour piloter le réseau via le contrôleur SDN.

Deux grands modes d'usage résument son intérêt : l'**automatisation** (reconnaître une situation, puis agir) et la **recommandation** (reconnaître, expliquer, puis suggérer une action à l'opérateur). Ajouter ce plan de connaissance aux trois plans traditionnels du SDN, c'est ce qui donne le KDN.

## Le plan d'IA : la vision devient opérationnelle

Depuis, l'idée a mûri jusqu'à devenir un véritable **plan d'IA** (*AI plane*), au coeur des réseaux 5G et 6G. Là où le plan de connaissance décrivait une ambition, le plan d'IA en est la mise en oeuvre industrielle, portée par la normalisation.

L'**ETSI** y joue un rôle central avec deux groupes majeurs :

- **ENI** (*Experiential Networked Intelligence*) définit une **architecture de gestion cognitive** du réseau, fondée sur l'IA et des politiques sensibles au contexte. L'ETSI la présente comme « le cerveau » qui traduit des objectifs de haut niveau en **actions automatisées en boucle fermée**. Les travaux récents du groupe portent même sur les **agents d'IA** (*agentic AI*) pour les réseaux.
- **ZSM** (*Zero-touch network and Service Management*) vise l'**exploitation entièrement autonome** du réseau, où la détection, la prédiction et la remédiation se font sans intervention humaine.

Ces approches s'appuient sur les **réseaux intentionnels** (*Intent-Based Networking*) : l'opérateur exprime une **intention** de haut niveau (par exemple « garantir moins de 5 ms de latence pour ce service »), et le système d'IA se charge de la réaliser, de la vérifier en continu et de la corriger. Le plan d'IA suit alors une **boucle fermée** : observer (télémétrie), raisonner (modèles d'IA), décider, agir, puis recommencer.

## Plan de connaissance ou plan d'IA : continuité et différence

Les deux notions partagent la même vision fondatrice : **un réseau qui sait ce qu'il fait**. La différence tient au degré de réalisation.

- Le **plan de connaissance** (2003) est un concept, d'inspiration cognitive, posé alors que l'IA pratique n'était pas prête.
- Le **plan d'IA** (années 2020) en est la concrétisation opérationnelle, rendue possible par le SDN, la télémétrie massive, l'apprentissage automatique, et aujourd'hui les grands modèles de langage et les agents autonomes. Il est en cours de **normalisation** (ENI, ZSM) et se déploie dans les réseaux mobiles modernes.

On peut donc voir le plan d'IA comme le plan de connaissance devenu adulte.

## Les enjeux, dont la sécurité

Confier des décisions au réseau à une intelligence artificielle soulève des questions importantes, en particulier pour qui pense la sécurité.

- **La qualité des données** : un plan d'IA ne vaut que par la télémétrie qui le nourrit. Des données incomplètes ou biaisées produisent de mauvaises décisions.
- **L'explicabilité et la confiance** : un opérateur doit pouvoir comprendre pourquoi l'IA a pris une décision, surtout avant de lui déléguer des actions critiques. D'où une montée en autonomie **par niveaux**, progressive.
- **La sécurité du plan d'IA lui même** : c'est un point capital. Ce plan devient un **plan de contrôle** à part entière, donc une cible. Un attaquant peut chercher à **empoisonner les données** d'apprentissage, à mener des **attaques adverses** contre les modèles, ou à détourner les agents autonomes pour qu'ils reconfigurent le réseau à son profit. Protéger l'intelligence du réseau devient aussi important que protéger ses routeurs.

Autrement dit, le plan d'IA apporte une puissance d'automatisation inédite, mais il élargit aussi la surface d'attaque vers le coeur décisionnel du réseau.

## En résumé

Du **plan de connaissance** de David Clark (2003) au **Knowledge-Defined Networking** (2017), puis au **plan d'IA** des réseaux 5G et 6G normalisé par l'ETSI, c'est une même idée qui se déploie : donner au réseau la capacité de se comprendre, de raisonner et d'agir sur lui même. Associée aux paradigmes que nous avons présentés dans nos articles sur la NFV et les réseaux actifs, cette évolution dessine le réseau de demain : programmable, virtualisé, et désormais **cognitif**. Pour l'ingénieur comme pour le responsable sécurité, en comprendre les principes n'est plus optionnel.

## Références

- D. D. Clark, C. Partridge, J. C. Ramming, J. T. Wroclawski, « A Knowledge Plane for the Internet », Proceedings of ACM SIGCOMM 2003, Karlsruhe, p. 3-10. DOI : https://doi.org/10.1145/863955.863957
- A. Mestres, A. Rodriguez-Natal, J. Carner, P. Barlet-Ros, E. Alarcón, A. Cabellos-Aparicio et al., « Knowledge-Defined Networking », ACM SIGCOMM Computer Communication Review, vol. 47, n° 3, p. 2-10, juillet 2017 : https://arxiv.org/abs/1606.06222
- ETSI ISG ENI, « Experiential Networked Intelligence : A Cognitive Network Management Architecture for 5G, 6G and Future Networks » : https://www.etsi.org/technologies/experiential-networked-intelligence
- ETSI ISG ZSM, « Zero-touch network and Service Management » : https://www.etsi.org/technologies/zero-touch-network-service-management
