# MD44 — inversibilité projetée au support p10/A<B

Preuve analytique appuyée sur un certificat rationnel exact et un contrôle
indépendant. Aucun changement d'interface IG/CP : action avant observation,
un encodeur et un transducteur pour toutes les préparations et politiques,
label disponible à l'initialisation seulement, horloge externe, mémoire
persistante comptée sans graine externe gratuite. Aucune formalisation
compilée ni nouveauté historique revendiquée.

## Contrat

Soient T=3, k=1, l,r,a,b entiers, s∈{−1,+1}, c=2l−r>0, h=2r−l>0.
Les huit populations (l−a,a,r−b,b,l−a+s,a−s,r−b−s,b+s) sont strictement
positives. Dans la branche dure1000/P10, on impose x=w=X>max(z,u)>0 et
on pose λ=z/X, ν=u/X, U=u, avec λ<ν<1. Le support doux est contenu dans
le support de prix p10 du catalogue A<B, triangle bas ou haut ; les masses
nulles et sous-supports sont autorisés.

Avec α=a/l, ρ=b/r, p=1/l, q=1/r, les normalisations sont

    Mhat = 9pq(p+q)M,  bhat = 3pq b,
    Pλ(X,U) = (X, X−λU, λX, U, X),
    K = Pλᵀ Mhat Pλ,  d = Pλᵀ bhat,  D = det K.

**MD44.** Sur les domaines nécessaires de ce contrat, D>0 pour tout
λ∈[0,1]. Les deux extrémités appartiennent à la relaxation certifiée ;
le contrat physique strict utilise seulement 0<λ<1.

## Masses et domaines nécessaires

Écrivons αS=α−sp, ρS=ρ+sq. Les six masses douces sont fixées par les
marges. Pour le triangle bas, les cubes100,110,101 portent respectivement
2−2α−2ρS, 2α, 2ρS ; les lignes10,20,01 portent
4−4ρ−2αS, 4ρ−3+αS, αS.
Pour le triangle haut, les cubes110,101,011 portent respectivement
2−2ρS, 2−2α, 2α+2ρS−2 ; les mêmes lignes portent
6−4ρ−2α−2ρS−2αS, 4ρ−5+2α+2ρS+αS, αS.
Les douze identités sont vérifiées symboliquement par le système des marges.

Les quatre domaines fermés du catalogue39 relaxent les populations
entières positives, les rapports de tailles, les masses douces positives
ou nulles et la faisabilité des marges dures. L'audit indépendant reconstruit
les contraintes originales et valide leurs couvertures : 56 simplexes de
dimension quatre, 290 faces et 493 chaînes orientées. Quatre mutations de
la géométrie sont rejetées. Les paramètres libres durs disparaissent de K.

## Certificat et preuve de stricte positivité

D est exactement divisible par p+q. Sur chacun des 56 simplexes,
D/(p+q) a un certificat Bernstein de degrés (7,4) dans les quatre paramètres
et λ, soit 1650 coefficients par simplex et **92400 au total**. Tous sont
non négatifs. Le producteur utilise le modèle40 par différences de paires ;
le contrôleur reconstruit le modèle39 par produits extérieurs et recalcule
les coefficients par une formule combinatoire directe. Il contrôle aussi
la conversion inverse vers les coefficients monomiaux.

Pour 0<λ<1, les bases Bernstein en λ sont strictement positives. Parmi les
31 faces non vides de chaque simplex, toute face où tous les coefficients
pertinents s'annulent est contenue dans p=0, q=0, 2p=q ou 2q=p. Ces lieux
sont exclus par les tailles finies et c,h>0. Le même contrôle est effectué
séparément sur les tranches λ=0 et λ=1. Donc D/(p+q)>0 aux points permis,
et D>0 puisque p+q>0. Vingt-quatre mutations du certificat sont rejetées.

## Portée

La stationnarité projetée se résout donc sans ambiguïté par

    (X,U) = 3(p+q)(NX,NU)/D,
    NX = K11 d0 − K01 d1,  NU = K00 d1 − K01 d0.

Cela ne prouve aucune existence, absence ou unicité de racine critique,
aucune admissibilité des masses reconstruites et aucune rationalité de
l'optimum. Cela ne prouve pas non plus la positivité définie de la matrice
complète à quatre variables. La réalisation arithmétique IG des paramètres
n'est pas nécessaire à la relaxation utilisée dans la preuve.

La conclusion ne s'étend pas automatiquement à une collision λ=ν avec
colonnes supplémentaires. Un autre support ou complément exige son contrat
propre. Aucune case supplémentaire du catalogue n'est exclue par MD44 seul.

## Reproduction

- `python3 experiments/round44/check_domains.py`
- `python3 experiments/round44_middle/inspect_low_degree.py` (producteur)
- `python3 experiments/round44/check_determinant.py --sign -1`
- `python3 experiments/round44/check_determinant.py --sign 1`
- `python3 experiments/round44/check_physical_model.py`

Les deux contrôles de déterminant ont duré respectivement20,446s et12,877s.
Les rapports correspondants sont dans experiments/round44. Le contrôle
borné des matrices physiques dans check_physical_model.py est distinct de
la reconstruction polynomiale universelle utilisée pour le déterminant.
