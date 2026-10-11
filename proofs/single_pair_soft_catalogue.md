# SC51 — couverture combinatoire de la couche douce, une paire dure

Travail local round51, preuve analytique contre-relue Sol6.1Max favorablement. Aucune exclusion énergétique,
irrationalité, nouveauté historique ni formalisation compilée revendiquée.

## Contrat

Conserver IG/CP/PB : action avant observation, un encodeur/transducteur commun
à toutes les préparations/politiques, m états persistants, horloge externe,
label accessible initialement seulement, aucun aléa persistant extérieur gratuit.
T=3,k=1,c=2l−r>0,h=2r−l>0, huit populations positives. Supposer une couche1
dure1000, x>max(z,u)>0,w>0, avec une paire (εh,Lh) utilisable. Le complément
traite1110 : avec Y=y/x, Y devient1+t−a−b−Y ; (εh,Lh) devient
(1−εh,1−Lh), (J,K) devient(1−J,1−K) et(ε,L) devient(1−ε,1−L).
Cette formule conserve t sans supposer w=x. Poser a=z/x,b=u/x,t=w/x, donc 0<a,b<1,t>0 et

    y/x=εh+Lh t−ab.

Le résultat couvre le transport optimal de la couche2 à potentiel fixé.
Il ne suppose ni ne démontre sa stationnarité énergétique. Les masses nulles
et tous les ordres/collisions de seuils sont conservés.

## Deux triangles suffisent

Fixer la pente commune π de I dans le cube et n dans les lignes douces.
Après minimisation sur I, le coût du carré(J,K) est

    H(J,K)=xw JK+min(0,zx J+zw K−π).

Noter m0=min(zx,zw), M0=max(zx,zw). Sa différence croisée
H11+H00−H10−H01 vaut xw−d(π), avec

    d=0                  si π≤0,
    d=π                  si 0≤π≤m0,
    d=m0                 si m0≤π≤M0,
    d=m0+M0−π            si M0≤π≤m0+M0,
    d=0                  si π≥m0+M0.

Ainsi H11+H00−H10−H01≥xw−m0≥w(x−z)>0. À marges J,K fixées,
la masse11 est donc minimale. Pour la masse totale cube2 et les moyennes
J=α,K=ρS, elle vaut max(0,2α+2ρS−2). Le support JK est contenu dans
{00,10,01} si α+ρS≤1, ou {10,01,11} si α+ρS≥1. À l'égalité, les
colonnes00 et11 sont forcées nulles ; les deux sur-supports sont permis.
Ce raisonnement utilise le dual à π fixé : les colonnes de chaque fibre
sont précisément les minimisateurs sur I. Il n'ajoute aucune liberté de
modifier la marge totale I+n sans changer π.

## Huit seuils et ordres forcés

Normaliser π par zx>0. Les quatre seuils cube sont cJK=J+tK.
Les quatre seuils de lignes sont

    ℓεL=εh+Lh t−ab+εa+Lb.

Pour π sous/au-dessus d'un seuil cube, I=0/1 ; à égalité les deux sont
minimisants. Sur une ligne L, les seuils ℓ0L<ℓ1L sélectionnent n=0,
01,1,12,2 successivement. Les seuils cube sont ordonnés par t≶1 ;
ceux des lignes par a≶b, avec égalités explicitement conservées.

Lorsque K=Lh, la différence ℓεL−cJK est εh−J plus l'une des quantités

    −ab, b(1−a), a(1−b), a+b−ab.

La première appartient strictement à(−1,0), les trois autres à(0,1).
Son signe est donc fixé par εh−J. Cela fournit des comparaisons STRICTES
supplémentaires. Les autres comparaisons sont volontairement laissées libres.
Tout ordre faible réel doit respecter ce poset. Inversement nous ne
prétendons pas que chaque extension faible du poset soit réalisable.

## Couverture finie et marges

Le constructeur énumère les extensions faibles : choisir un sous-ensemble
non vide des éléments minimaux, en faire le prochain bloc d'égalité, puis
retirer ces éléments. Les égalités internes t=1 ou a=b sont d'abord fusionnées.
L'induction sur le nombre d'éléments prouve l'exhaustivité et l'unicité.
Le contrôleur indépendant utilise les extensions LINÉAIRES, puis toutes
leurs coupures en blocs consécutifs compatibles, et déduplique les résultats.

Sur les quatre couples(εh,Lh) et neuf ordres(t≶1,a≶b), on obtient
260 ordres faibles et7800 instances phase/triangle, soit222 supports distincts.
Les systèmes de marges doux ont167supports de rang6 et55de rang5.
Les solutions particulières, noyaux et conditions affines de compatibilité
sont conservés. Les conditions résiduelles ne sont PAS automatiquement
satisfaites par les paramètres physiques ; les masses ne sont pas supposées
positives. Ce catalogue est une sur-couverture exacte, pas une liste de
selles ni une élimination de222cas physiques.

Le contrôle reconstruit toutes les colonnes depuis les seuils, vérifie les
rangs et les identités des marges modulo les conditions résiduelles, puis
rejette des mutations. Les sources sont experiments/round51/soft_orders.py
et check_orders.py. La réduction suivante doit imposer les marges dures,
la positivité des masses et la stationnarité complète, en conservant les
paramètres libres des couplages.
