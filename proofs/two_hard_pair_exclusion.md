# TP50 — exclusion de la branche à deux paires dures

## Contrat et conclusion

Conserver exactement IG/CP/PB : un encodeur et un transducteur communs à
toutes les préparations et politiques adaptatives, action avant observation,
m états persistants, label accessible seulement initialement, horloge externe,
aucun aléa persistant gratuit. Fixer m,T,r et la classe q avant la limite ;
aucun noyau optimal à q fini n'est déduit du seul couplage limite.

Le théorème concerne T=3,k=1, l=m−r,c=2l−r>0,h=2r−l>0, profil canonique
A2/S1 et huit populations entières strictement positives. Dans les coordonnées
brutes A:(0,x,y,y+z), S:(0,u,0,w), supposer

    x=w=X>max(z,u)>0,

un support dur contenu dans le tétraèdre1000 avec les deux pairesP10 et
la relation y=X−zu/X, ou dans son complément1110 avec
y=(X−z)(X−u)/X. Les masses nulles et sous-supports sont admis.
La couche douce est quelconque parmi les supports exposés du catalogueTP39 ;
aucune localisation préalable de cette couche sur un triangle particulier.

**TP50.** Aucune selle globale physique ne satisfait ces conditions.
L'énoncé inclut la collision u=z. Il n'exclut pas les branches avec une
seule paire dure, les catégories absentes ni tous les optima centraux.

## Hors collision

Si u≠z, TP39 donne sept prix distincts et quinze phases par ordre,
triangle et motif. Le catalogue signé possède240cas. Les exclusions
successives et le raccord49 couvrent tous ces cas ; le résultat repose
sur les théorèmes régionaux et leurs contraintes physiques, pas sur une
recherche de profils bornée. Voir experiments/round49/coverage_after.json
et son contrôle de supports. Les certitudes antérieures restent des
dépendances explicites, non de nouveaux calculs de ce jalon.

## Collision : ordre des prix et supports complets

Par complémentTP39, il suffit du motif1000. Poser λ=z/X=u/X∈(0,1).
Les prix sont alors

    0, p00=λ(1−λ²), λ,
    p*=p10=p01=λ(1+λ−λ²),
    p11=λ(1+2λ−λ²), 2λ.

Les différences consécutives sont respectivement

    λ(1−λ)(1+λ), λ³, λ²(1−λ), λ², λ(1−λ)²,

strictement positives. Il existe donc six prix distincts et treize phases,
intervalles extrêmes compris. Seuls p10 etp01 fusionnent ; l'intervalle
qui les séparait disparaît. À ce prix fusionné, l'union des cellules des
deux événements est le support réel complet, car les deux égalités de
coûts de lignes tiennent simultanément ; les seuils cube restent distincts.

Pour triangle bas α+ρS≤1, ce support comprend cubes100,110,101 et les
quatre lignes10,20,01,11. Il est exclu parLC50, qui conserve la libertéκ
et projette suru=z,w=x. Pour triangle haut α+ρS≥1, les cubes sont110,101,011
et les mêmes quatre lignes : c'est exactementCH, exclu parCU38 pour les
deux signes. À α+ρS=1, les cellules supplémentaires de chaque triangle
ont masse zéro et les deux résultats restent applicables.

Aux autres prix, aucune cellule supplémentaire ne naît :

- Les supports basπ0,p00 etleurs sous-supports sont couverts parLB43 ;
  sa section de raccord montre que les écarts de seuils restent stricts
  àν=λ et que la preuve ne requiert pas d'ordre strict entreν etλ.
- Le support cubeπλ etses sous-supports sont couverts parTP39.7,
  qui inclut explicitement la diagonaleu=z.
- Le support hautp11 etses sous-supports sont couverts parP1148,
  sur0<ν<1 sans ordreλ/ν ; il n'y a ici aucun seuil fusionné.
- Le support extrême hautπ2λ est couvert parEX49, qui ne suppose aucun
  ordre entreλ etν. Les autres cas sélectionnés sont impossibles par
  leurs marges affines, indépendamment de ces contrastes.

Aucun raccord au bordν=T/(p+4q) du certificatML47 n'est nécessaire :
les événements auxquels il s'appliquait sont précisément remplacés par
le support fusionné complet, traité parLC50/CU38. Les matrices d'événements
séparés ne sont pas réutilisées en supprimant gratuitementκ.

## Couverture exacte et complément

experiments/round50/check_collision_catalogue.py vérifie les cellules,
leurs inclusions et leurs compléments sur104cas signés, soit52cas1000
et52compléments1110. Les deux triangles sont des domaines fermés pouvant
se chevaucher à leur frontière ; aucun décompte de volume n'est impliqué.
Vingt-quatre certificats de Farkas1000 sont rejoués exactement depuis
les contraintes de marges39 ; ils ne contiennent niλ niν. Le complément
en fournit24autres. Les cas sont répartis comme suit :

    LC50:4, CU38:4, LB43:12, TP39:20,
    P1148:12, EX49:4, impossibilité de marges:48.

Le complément transforme(a,b,s) en(l−a,r−b,−s), échange triangles et
motifs, conserveλ, et envoieπ sur2λ−π. Il transporte toutes les cellules,
les marges et les contraintes physiques. Le contrôle vérifie l'égalité
des ensembles de cellules, pas uniquement leurs cardinalités.

## Portée scientifique

Cette preuve rassemble une classification exhaustive sous le contratTP39
et des obstructions analytiques ou rationnelles exactes. Elle n'est pas une
formalisation compilée. Elle n'établit pas la rationalité générale : une
branche strictement dure à une seule paire peut encore porter une quadrique
irréductible, et les catégories absentes exigent leurs propres raccords.
La nouveauté historique demeure non établie sans audit primaire du résultat
global. L'objectif de recherche reste actif.
