---
title: 'Hostile Harbor : un kit d''hameçonnage détourne plus de 2 800 comptes Microsoft 365 malgré la double authentification'
cat: securite
catLabel: Sécurité
date: 20 décembre 2026
iso: '2026-12-20'
read: 10 min
excerpt: 'Un kit d''hameçonnage automatisé prend le contrôle d''un compte Microsoft 365 en 18 secondes, contourne l''authentification à deux facteurs et s''y installe durablement. Comprendre l''attaque « adversary-in-the-middle » et s''en protéger.'
desc: 'Analyse du kit d''hameçonnage Hostile Harbor révélé par Huntress en décembre 2026 : plus de 2 800 comptes Microsoft 365 compromis dans 265 organisations, contournement de la MFA par attaque de l''intercepteur (AitM), enregistrement d''un authentificateur pirate « NO_DEVICE », et mesures de protection (FIDO2, passkeys, accès conditionnel).'
---

On répète depuis des années aux utilisateurs d'activer la **double authentification** (MFA) pour protéger leurs comptes. C'est un excellent conseil, et il reste valable. Mais une campagne révélée en décembre 2026 rappelle une vérité inconfortable : la MFA classique n'est pas une protection absolue. Le kit d'hameçonnage **Hostile Harbor** a automatisé la prise de contrôle de plus de **2 800 comptes Microsoft 365** dans **265 organisations**, en **contournant la double authentification** et en s'installant durablement, parfois en à peine **18 secondes**. Décryptage d'une attaque qui change les règles du jeu.

## Ce qui s'est passé

Le **14 décembre 2026**, les chercheurs de la société de sécurité **Huntress** ont publié une analyse d'un kit d'hameçonnage qu'ils ont baptisé **Hostile Harbor**. Selon eux, l'opération est active **depuis au moins février 2026** et a servi à compromettre **plus de 2 800 comptes Microsoft 365** répartis sur **265 organisations**.

Le chiffre impressionne, mais c'est surtout la **méthode** qui doit retenir l'attention. Hostile Harbor n'est pas un simple vol de mot de passe. C'est une attaque dite **« de l'intercepteur »** (en anglais *adversary-in-the-middle*, AitM), entièrement **automatisée par des scripts**, capable de voler non seulement le mot de passe mais aussi le **jeton de session** et de **neutraliser la double authentification**. Le délai le plus court observé entre la connexion de la victime et la première connexion de l'attaquant a été de **18 secondes**, avec une médiane d'environ **3,5 minutes**.

## Comprendre l'attaque de l'intercepteur (AitM)

Pour saisir la gravité de l'affaire, il faut comprendre comment la MFA classique est contournée.

Dans un hameçonnage traditionnel, l'attaquant crée une fausse page de connexion, récupère votre mot de passe, puis essaie de s'en servir. Si vous avez activé la MFA, il est bloqué : il lui manque le code à usage unique ou la validation sur votre téléphone.

Dans une attaque **de l'intercepteur**, le principe est différent. L'attaquant se place **entre vous et le vrai site de Microsoft**, comme un relais. Concrètement :

1. vous cliquez sur un lien et arrivez sur une page qui ressemble parfaitement à la connexion Microsoft, mais qui appartient à l'attaquant ;
2. vous saisissez votre mot de passe : le relais le **transmet en temps réel** au vrai site de Microsoft ;
3. Microsoft déclenche la demande de double authentification ; vous la validez (code, notification sur l'application) **en toute bonne foi**, puisque c'est bien le vrai site qui la demande ;
4. une fois l'authentification réussie, Microsoft renvoie un **jeton de session** (un cookie qui prouve que vous êtes connecté) : le relais l'**intercepte et le vole**.

Avec ce jeton, l'attaquant est connecté **à votre place**, sans jamais avoir eu besoin de votre deuxième facteur. La MFA a bien fonctionné, mais c'est la **session déjà authentifiée** qui a été dérobée. Voilà pourquoi ce type d'attaque est si redoutable : il ne casse pas la MFA, il la **contourne**.

## La vraie nouveauté : un authentificateur pirate persistant

Jusqu'ici, la limite de ces attaques était la **durée de vie du jeton de session volé** : une fois le cookie expiré, ou la session révoquée par l'administrateur, l'accès était perdu. Hostile Harbor franchit une étape supplémentaire et c'est ce qui le rend particulièrement dangereux.

Dès qu'il a accès au compte, le kit **enregistre automatiquement son propre authentificateur** (une méthode MFA de type TOTP, celle des applications qui génèrent des codes à six chiffres), nommé de façon caractéristique **« NO_DEVICE »**. Autrement dit, l'attaquant ajoute **sa propre deuxième clé** au compte de la victime.

La conséquence est brutale : même si la victime **change son mot de passe** et même si l'administrateur **révoque toutes les sessions actives**, l'attaquant peut **se reconnecter** en utilisant l'authentificateur qu'il a lui-même enregistré. Les mesures de remédiation habituelles (réinitialiser le mot de passe, fermer les sessions) **ne suffisent plus**. C'est la raison pour laquelle les chercheurs parlent d'un accès « persistant ».

## La chaîne d'attaque, étape par étape

L'opération est soignée et abuse de **services parfaitement légitimes** pour passer sous les radars :

- **l'appât :** la victime reçoit un e-mail déguisé en **facture** ou en **demande de signature électronique**, souvent envoyé depuis un **compte professionnel déjà compromis** (donc un expéditeur de confiance) ;
- **la redirection :** le lien s'appuie sur des services légitimes comme **SendGrid, Google ou OneDrive** pour rediriger la victime, ce qui déjoue les filtres ;
- **les URL d'authentification Microsoft légitimes :** les attaquants enregistrent à l'avance des applications dans leurs propres tenants Microsoft pour générer de **vraies URL d'authentification Microsoft**. Huntress a associé **11 applications** de ce type à la campagne, chacune utilisée pendant près de deux semaines ;
- **la fausse page :** une page d'hameçonnage **écrite en PHP** imite la connexion Microsoft. Elle se protège des chercheurs et des robots avec **Cloudflare Turnstile**, du **filtrage par adresse IP** et des mécanismes anti-analyse ;
- **le relais via proxys résidentiels :** pour éviter les blocages d'**accès conditionnel** fondés sur la localisation, le kit fait transiter la connexion par des **proxys résidentiels** (des adresses IP d'apparence ordinaire), de sorte que la connexion semble venir d'un lieu plausible ;
- **la prise de contrôle :** vol du jeton, enregistrement de l'authentificateur « NO_DEVICE », puis exploitation du compte.

Une fois dans la place, les attaquants consultent les **boîtes mail**, créent des **règles de messagerie cachées** (pour détourner ou dissimuler des courriers), et se déplacent vers **SharePoint** et les services d'administration. Huntress note par ailleurs que l'infrastructure de Hostile Harbor **recoupe** celle d'une opération antérieure suivie sous le nom de **RedLogin**.

## Pourquoi c'est important

Cette campagne illustre une **maturation industrielle** de l'hameçonnage. Trois éléments méritent qu'on s'y arrête :

- **l'automatisation complète :** là où une prise de contrôle manuelle prenait du temps, les scripts agissent en quelques secondes, à grande échelle ;
- **le contournement de la MFA classique :** la double authentification par code ou notification, longtemps présentée comme la parade, ne protège plus contre une attaque de l'intercepteur ;
- **l'abus de la confiance :** tout, dans la chaîne, repose sur des éléments légitimes (expéditeurs connus, services grand public, vraies URL Microsoft, adresses résidentielles), ce qui rend la détection par les outils classiques très difficile.

Le message n'est pas « la MFA ne sert à rien » : la MFA reste indispensable. Le message est que **toutes les MFA ne se valent pas**, et que les codes à usage unique ou les notifications « push » sont désormais **contournables**.

## Comment se protéger

Les recommandations issues de l'analyse de Huntress et de la documentation de Microsoft se répartissent en deux volets : prévenir et détecter.

### Prévenir

- **Adopter une MFA résistante à l'hameçonnage.** C'est la mesure la plus efficace. Les **clés de sécurité FIDO2** et les **passkeys** sont liées cryptographiquement au vrai domaine : même un relais parfait ne peut pas les rejouer sur un faux site. Elles neutralisent par conception l'attaque de l'intercepteur.
- **Durcir l'accès conditionnel** (Conditional Access) : restreindre les connexions aux appareils gérés et conformes, limiter les géographies, exiger des conditions que le simple vol de jeton ne satisfait pas.
- **Restreindre l'enregistrement des applications OAuth** par les utilisateurs, et encadrer les consentements accordés aux applications tierces.
- **Former les utilisateurs** à se méfier des factures et demandes de signature inattendues, **même venant d'un expéditeur connu** (le compte de ce contact peut être compromis).

### Détecter et réagir

- **Rechercher un authentificateur pirate.** Vérifiez, pour chaque compte sensible, les **méthodes MFA enregistrées** et supprimez toute méthode inconnue, en particulier un authentificateur nommé **« NO_DEVICE »**. C'est le marqueur caractéristique de cette campagne.
- **Surveiller les règles de messagerie** nouvellement créées, souvent masquées, qui transfèrent ou suppriment des courriers.
- **Traquer les connexions anormales :** une même adresse de centre de données complétant la MFA pour **plusieurs identités** dans la même journée est un signal d'alerte.
- **En cas de compromission :** la seule réinitialisation du mot de passe ne suffit pas. Il faut **révoquer les sessions**, **supprimer les méthodes MFA pirates**, **passer en revue les applications ayant reçu un consentement** et les règles de boîte mail, conformément aux procédures de Microsoft pour un compte compromis.

## En résumé

Hostile Harbor n'invente pas l'attaque de l'intercepteur, mais il la **rend automatique, rapide et persistante**. En enregistrant son propre authentificateur, il survit aux réponses habituelles que sont le changement de mot de passe et la fermeture des sessions. La leçon pour nos organisations est claire : il faut **migrer vers une authentification résistante à l'hameçonnage** (FIDO2, passkeys) et renforcer l'accès conditionnel, car la double authentification par code ou notification, à elle seule, ne tient plus face à ce niveau d'automatisation.

## Sources

- Huntress, « Hostile Harbor Phishing Kit: Scripted Account Takeover » (14 décembre 2026).
- BleepingComputer, « Phishing kit hijacks 2,800 Microsoft 365 accounts in automated attacks ».
- Microsoft Learn, « Respond to a compromised email account in Microsoft 365 » et « Revoke user access in an emergency in Microsoft Entra ID ».
