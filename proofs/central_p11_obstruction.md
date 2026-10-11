# P1148 — obstruction critique du support p11, dans les deux ordres

## Énoncé et portée

Dans le contrat IG à trois tours de TP39, supposons k=1, c,h>0 et les
huit populations strictement positives. Le motif dur1000/P10 satisfait
x=w=X>max(z,u)>0, y=X−zu/X. Aucun optimum stationnaire n'a son support
doux contenu dans p11 du triangle haut. Les deux signes s=±1, les deux
ordres z<u et z>u, et z=u sous la même hypothèse de support contenu sont
couverts. Le complément donne l'énoncé1110 correspondant. Une collision
avec des colonnes actives supplémentaires n'est pas incluse.

Le contrat expérimental reste celui de TP39 et IG : action avant observation,
préparations quantifiées, même encodeur et même transducteur pour toutes les
préparations/politiques, m états persistants, étiquette disponible seulement
initialement, horloge extérieure déclarée, aucune graine persistante gratuite.
Ce lemme concerne le problème énergétique canonique déjà réduit ; il ne
modifie ni ces quantificateurs ni les mémoires admissibles.

La preuve est analytique avec certificat polynomial exact reconstruit.
Elle n'est pas une formalisation compilée. Ni rationalité centrale générale,
ni irrationalité globale, ni nouveauté historique ne sont établies ici.

## Support et paramètres

Écrivons α=a/l, ρ=b/r, p=1/l, q=1/r, T=p+q,
αS=α−sp, ρS=ρ+sq et τ=3T(2q−p)>0.
Le support doux est

- cube :110,101,011, de masses2−2ρS,2−2α,2α+2ρS−2 ;
- ligne :20,11,21, de masses1−αS,6−2α−4ρ−2ρS,
  −6+2α+4ρ+αS+2ρS.

Ces six masses sont l'unique solution des six marges affines (rang6).
Le support est identique dans les deux ordres. Les populations, rapports
stricts, marges douces et l'intervalle admissible θJ définissent une
relaxation fermée nécessaire en(α,ρ,p,q). Les dix simplexes stockés dans
`experiments/round48_p11/domains.json` couvrent cette relaxation : sept
pour s=−1, trois pour s=+1. Le contrôleur reconstruit les contraintes
originelles, vérifie tous les sommets et les chaînes orientées du bord,
pour chacun des deux ordres. Aucune suffisance IG de cette relaxation
réelle n'est supposée.

## Identité critique sans division

Posons ν=u/X∈(0,1), Z=z et
Pν(X,Z)=(X,X−νZ,Z,νX,X). La matrice normalisée est
M̂=9pqT M=M̂0+θM̂θ+ηM̂η et b̂=3pq b.
Les deux directions θ,η satisfont PνᵀM̂θPν=PνᵀM̂ηPν=0.
Définissons

K=PνᵀM̂0Pν, d=Pνᵀb̂, D=detK,
(NX,NZ)=adj(K)d, N=dᵀadj(K)d,
vnum=Pν(NX,NZ), R=M̂0 vnum−b̂D.

Le polynôme critique est

Cν=N′D−ND′=2(NZ Ry−NX Ru).

Toute stationnarité physique Mv=b donne K(X,Z)=3T d, donc
3T(NX,NZ)=D(X,Z), par l'identité d'adjugée, même si D=0.
En multipliant l'équation complète normalisée par D/(3T), on obtient
R+θM̂θvnum+ηM̂ηvnum=0. Les lignes y et u donnent
Ry=θτNX et Ru=θτNZ, donc Cν=0 sans aucune division par D, NX ou NZ.
En particulier D=0 force NX=NZ=R=0 et conduit à la même nécessité.
Aucune hypothèse de positivité d'un déterminant ou d'une matrice n'est
utilisée. L'argument n'utilise pas non plus ν>λ ou une borne ST.

## Certificat strict sur tout l'intervalle ν

Cν est divisible exactement une fois par T. Pour chaque signe, Cν/T a
bidegré(17,6) en paramètres et ν. Sur chacun des dix simplexes et tout
ν∈(0,1), ses coefficients de Bernstein sont non négatifs.
Les418950 coefficients comptent281448 positifs et137502 nuls.

La stricte positivité ne résulte pas seulement du comptage : pour chaque
carte, les31 faces paramétriques non vides sont parcourues. Toute face
sans coefficient positif est contenue dans p=0, q=0, 2p−q=0 ou2q−p=0,
interdite par les tailles et rapports physiques stricts. Les bases en ν
sont strictement positives dans(0,1). Ainsi Cν/T>0 sur tout le domaine
physique, en contradiction avec Cν=0. Les masses nulles sont admises.

Le constructeur utilise les différences de paires du modèle40 ; le
contrôleur reconstruit M̂0 et b̂ par les comptes de catégories, puis
l'adjugée et l'identité d'enveloppe. Une conversion combinatoire par
additions de Pascal indépendante du convertisseur constructeur retrouve
les coefficients ; l'identité inverse polynomiale et dix évaluations
rationnelles confirment les normalisations. Les douze altérations de
certificat ou de couverture sont rejetées.

Commande de contrôle :
`python3 -B experiments/round48_p11/check.py` (plafond540s).
Empreinte logique des certificats :
`42e1231f7c47693bbc951eaf01df7ecfd9d2d5d7b8d6ea98a855a834bbeaf576`.

## Sous-supports et diagnostics conservés

Les phases9,10,11 ont un support contenu dans p11, dans chaque ordre ;
les phases déjà exclues gardent leur statut antérieur. Le contrôle48
compte16 nouvelles exclusions signées après complément. Il distingue
ces phases hors collision des collisions complètes non traitées.

Le profil IG(l,r,a,b,s)=(20,23,5,20,+1), qcal≡630mod690, a une racine
critique selon λ, mais elle impose u>x et deux masses négatives. Ce n'est
pas un contre-exemple physique. Les essais planaires θ≤2αS échouent à
certifier tout le domaine ; leurs coefficients mixtes sont conservés.
Le certificat Cν ci-dessus couvre la branche sans utiliser ces essais.
