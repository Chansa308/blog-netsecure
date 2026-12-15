---
title: 'VLAN et segmentation : limiter les mouvements latéraux'
cat: securite
catLabel: Sécurité
date: 18 novembre 2026
iso: '2026-11-18'
read: 5 min
excerpt: Pourquoi découper son réseau en zones est la première mesure de sécurité.
desc: 'VLAN et segmentation réseau : isoler les zones, appliquer une matrice de flux
  et confiner un attaquant pour limiter les mouvements latéraux.'
---

Un réseau où tout le monde partage le même segment est simple, mais dangereux : un seul poste compromis peut atteindre tous les autres. La **segmentation** répond à ce risque.

## Le principe des VLAN

Un VLAN (réseau local virtuel) isole logiquement un groupe d'équipements. On sépare ainsi l'administration, les serveurs, les utilisateurs, les invités et la téléphonie, chacun avec son propre niveau de confiance.

## Le rôle du pare-feu

Entre deux VLAN, rien ne passe sans une règle explicite. C'est le routeur ou le pare-feu qui applique la **matrice de flux** : qui a le droit de parler à qui, et sur quels ports.

> Isoler le réseau invité des réseaux internes est un réflexe de base : c'est souvent la zone la moins fiable.

## Le bénéfice

En cas d'incident, la segmentation **confine** l'attaquant à une zone et l'empêche de rebondir vers les ressources critiques. C'est l'une des mesures au meilleur rapport entre effort et gain de sécurité.
