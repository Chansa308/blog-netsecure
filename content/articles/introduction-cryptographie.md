---
title: 'Introduction à la cryptographie : symétrique, asymétrique et hachage'
cat: crypto
catLabel: Cryptographie
date: 10 décembre 2026
iso: '2026-12-10'
read: 6 min
excerpt: Les trois briques fondamentales qui protègent la confidentialité, l'intégrité
  et l'authenticité.
desc: 'Comprendre les bases de la cryptographie : chiffrement symétrique, chiffrement
  asymétrique, fonctions de hachage et signature numérique.'
---

La cryptographie protège l'information. Trois mécanismes en forment la base : le chiffrement symétrique, le chiffrement asymétrique et les fonctions de hachage.

## Le chiffrement symétrique

Une **même clé** sert à chiffrer et à déchiffrer. C'est rapide, idéal pour de gros volumes de données, mais il faut partager la clé de manière sûre. Exemple courant : AES.

## Le chiffrement asymétrique

Une **paire de clés** : une clé publique et une clé privée. Ce que l'une chiffre, l'autre seule le déchiffre. On évite ainsi d'avoir à partager un secret. C'est la base du HTTPS et des signatures numériques.

> En pratique, on combine les deux : l'asymétrique pour échanger une clé, le symétrique pour chiffrer le trafic.

## Les fonctions de hachage

Une fonction de hachage produit une **empreinte** courte et unique d'un fichier. La moindre modification change l'empreinte : c'est ainsi qu'on vérifie l'intégrité d'un téléchargement. Exemple : SHA-256.

## La signature numérique

En chiffrant l'empreinte d'un message avec sa clé privée, on prouve à la fois son **origine** et son **intégrité**. C'est le fondement de la confiance numérique et des certificats.

Maîtriser ces trois briques, c'est comprendre comment sont protégés la confidentialité, l'intégrité et l'authenticité des échanges.
