# Revue de la réponse Claude42

Un appel Opus5.5High, effort high, délai1800s ; terminé avec code0
en793.49033227s, sans relance. Tâche mathématique autonome autorisée,
sans document du dépôt joint. Prompt, réponse brute, commande et
empreintes sont conservés. Cette revue sépare suggestions et résultats.

## Résultats effectivement vérifiés

Le contrôleur exact `check_candidates.py` reproduit les deux exemples
de bord dans le modèle40. Le profil(330,462,113,152,−1) donne C(1)<0
etν>1 ; il réfute une positivité sur la relaxation des profils, mais
ses fractions ne possèdent aucune classe calendrier IG compatible.
Le profil(5,4,2,1,+1) donne f=g=1/3, C(1)=0 etX=U=1/3. Il est
hors dominance stricte et lui aussi incompatible avec une classe IG.
Aucun de ces deux exemples n’est un optimum global certifié.

La perturbation inspirée du premier exemple conduit, après le premier
essai n10 de signe positif conservé, au profil n1000
(330001,462001,113333,151667,−1). Le contrôleur root indépendant39
`round42/check_sign_counterexamples.py` vérifie directement ses fractions
IG dans Q≡200105441376 modulo457382376003. C est strictement négatif
àλ=1 et999999/1000000, D>0 etNU>NX>0. Le signe fort est donc réfuté
sur une vraie classe IG, mais la dominanceν<1 est violée aux points
contrôlés. L’autre supportπ0 possède également un témoin IG indépendant.

## Suggestions non promues en théorèmes

Les formules génériques de coin, le changement de base de bord et la
linéarisation continue s=0 ne sont pas certifiés génériquement dans
ce tour. Leur exactitude ne découle pas des deux exemples. En particulier,
la linéarisation n’a aucune borne de reste et ne constitue pas une preuve
sur les profils entiers. Aucun de ces arguments n’entre dans LD42/LP42.
La suggestion d’une obstruction combinant dominance et masses reste
une direction de recherche ; les tentatives simples négatives sont archivées.

La nouveauté historique, la rationalité centrale générale et l’existence
d’un optimum IG irrationnel restent non établies. Aucune formalisation
compilée n’est revendiquée.
