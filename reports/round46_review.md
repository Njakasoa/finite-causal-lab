# Revue46 — obstructions régionales et projection par ν

Deux résultats vérifiés restreignent l'espace des paramètres. MS46 exclut
17 simplexes bas/s− et11 haut/s+ ; MR46 exclut le simplexe0 bas/s+.
Ce sont29 des50 simplexes paramétriques encore étudiés après45. Les21
autres ne sont pas exclus, et les36 cas signés du catalogue restent ouverts.
Un nombre de simplexes n'est ni un volume ni un nombre de phases fermées.

## Raccord MS46

ST et X≤1/2 donnent ν≥k(1−λ), k=(p+q)/(3q)∈(1/2,1). Avec λ<ν,
on obtient ν>v=k/(1+k). À ν fixé, le domaine est l'intervalle
[max(0,1−ν/k),ν]. La forme F=Θ−2αSτβ, nécessairement≤0 par la masse
cube001, est affine enλ. Ses trois bords rationnels sont strictement
positifs dans les28 simplexes déclarés. Le raccord à ν=k est justifié
par interpolation, même en n'utilisant qu'une borne large au bord λ0.
Aucun facteur s'annulant dans l'intervalle n'est supprimé.

Le checker indépendant reconstruit81060 coefficients par un second modèle
et une formule combinatoire directe, inverse la conversion, contrôle les
faces aux deux extrémités et à l'intérieur, et rejette20 mutations.
Les masses nulles sont incluses ; les collisions actives complètes restent
séparées. Aucune division par D ou Ψ n'est nécessaire.

## Raccord MR46

La projection Pν(X,Z)=(X,X−νZ,Z,νX,X) annule les deux variations libres
de masses. Au vrai candidat, Kν(X,Z)=3(p+q)dν. L'identité d'adjugée
DZ=3(p+q)NZ reste valable même si l'on ne suppose pas D inversible.
Le certificat NZ>0 et Z>0 imposent D>0, puis NX>0. Les pivots y,w donnent
m11=[(3μ1−3)τNX+Rw]/(τNX). Le certificat du signe opposé au numérateur
impose m11<0 : contradiction.

6325 coefficients sont reconstruits indépendamment, avec dix mutations.
Les48 identités de projection et de pivots sont vérifiées sur les quatre
domaines. La preuve MR46 est relue par Sol6.1Max. Le simplexe1 bas/s+
n'est pas absorbé dans la conclusion. Le complément est l'échange exact
des marques de TP39, sans fermeture supplémentaire de phase entière.

## Essais conservés et limites

L'équation résiduelle u seule reste mixte. L'équation radiale devient
NZ−λNX ; cette annulation exacte du terme quadratique motive la projection
inverse. Les paires d'inégalités ancrées sur η(0)<0 retrouvent les mêmes
28 régions que MS46 et ne les agrandissent pas. La borne de ν plus forte
sur le simplexe voisin bas/s+ laisse tous les tests supplémentaires mixtes.
Aucun de ces échecs ne prouve une selle admissible.

Claude Opus5.5High : un appel,646,613s sous plafond1800s, sans relance.
Son identité d'indifférence, le polygone des masses et les formes restreintes
sont vérifiés par328 identités exactes. Un premier essai d'audit contenait
des divisions Python flottantes : il est conservé séparément et remplacé
par des fractions avec contrôle de types. Il ne sert à aucune preuve.

La dualité est conditionnelle à la PSD au candidat. Aux points singuliers,
le supremum quadratique remplace N/D ; la monotonie n'est pas déclarée
strictement croissante sans condition additionnelle. Les coupes strictes
exigent un gradient non nul. L'audit détaillé reste distinct des certificats
MS/MR46. Le test ciblé de ψ(0), ψ(∞), ΓS1, ΓS2 contre Bsharp sur le
simplexe1 bas/s+ donne des coefficients de comparaison tous non positifs :
aucune exclusion par ces quatre bornes. Ce diagnostic et ses paramètres
sont conservés, sans extension universelle à d'autres domaines.

Aucune preuve de rationalité centrale générale, priorité historique ou
formalisation compilée. L'objectif majeur reste actif. La prochaine cible
précise est le simplexe1 bas/s+ ; toute poursuite doit apporter une égalité
ou implication supplémentaire, pas refaire les mêmes bornes d'énergie.

Le contrôle de contrat vérifie aussi trois appartenances barycentriques
exactes et leurs classes arithmétiques IG : (l,r,a,b,s)=(3,5,1,3,−1)
pour MS46 bas, (6,5,3,3,+1) pour MS46 haut et (11,15,2,11,+1) pour
MR46 bas. Les régions ne sont donc pas vides du point de vue arithmétique.
Ces exemples ne sont pas des selles : c'est précisément le support étudié
qui leur est interdit. Les poids barycentriques et congruences sont archivés.
