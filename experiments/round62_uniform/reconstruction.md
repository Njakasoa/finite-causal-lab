# Contre-vérification indépendante de la carte79

La décomposition marginale est contrôlée sans hypothèse de positivité de
tous les poids. Pour s=+1, poser d=r−b≥2 et aL=a≥2. La phase douce
impose ar≥l(d−1). La borne dure impose4ar≤l(3d−1). Leur combinaison
donne ar≤2l, d'où d≤3. De plus r>l/2, donc a<4.

- d=2 :4ar≤5l impose a=2 ;1/2<r/l≤5/8. La contrainte douceρ≥1/2
  donne r≥4.
- d=3 : ar=2l. Les possibilités sont a=2,r=l ou a=3,r=2l/3.
  La même contrainte douce donne r≥6. Les poids nuls sont conservés.

Pour s=−1, la somme du slack dur et de trois fois le slack de phase
vaut−α−2/r<0 ; les marges sont impossibles.

## Identité polynomiale, pas vérification sur une grille

Le reconstructeur root utilise la matrice PC52, séparément des formules
symboliques de moments écrites par Sol au tour62. Il pose
v=(1,−ξη,ξ,η,1) et v_ξ=(0,−η,1,0,0), puis calcule exactement
A=vᵀMv, A_ξ=2v_ξᵀMv, B=d5ᵀv et B_ξ=d5ᵀv_ξ.
Les normalisations sont Ahat=9pq(p+q)A et Bhat=3pqB.

Voici des bornes de degré A PRIORI, avant l'interpolation. Poser
p=τq, l=1/(τq), r=1/q, aL∈{2,3}, bH=1/q−d avec d∈{2,3}.
Toutes les marges normalisées sont affines en q etτq. Le facteur
9τ(τ+1)q³ élimine les dénominateurs de la matrice PC52 :

- le terme diagonal et les moments d'orbites deviennent des polynômes,
  de degré au plus3 en q et au plus3 enτ ;
- la correction de moyenne, après multiplication, est−18τ²q⁴ fois
  le produit extérieur de(aL,1/q,1/q−d,−(aL−1),−(1/q−d+1)) ;
- la correction de type, après multiplication, est−2τ²(τ+1)²q⁶ fois
  le produit extérieur de
  (−2aL/q,2/(τq²),2(1−dq)/(τq²),−(aL−1)/q,(1−(d−1)q)/(τq²)).

Ces corrections sont polynomiales : elles ont degré au plus4 en q et4
enτ. Les moments Ahat ont donc degrés au plus(4,4,2,2) en(τ,q,ξ,η).
La formule linéaire donne pour Bhat les bornes(2,3,1,1).
Ainsi Ga=2Bhat_ξ Ahat−Bhat Ahat_ξ a degrés au plus(6,7,2,3).
Ces bornes sont conservatrices ; aucune annulation n'y est présupposée.

Pour d2,a2, substituer τ=(4+t)/8 et q=size/4. Pour les deux autres
familles, τ est fixé à1 ou2/3 et q=size/6. L'interpolation rationnelle
sur des nœuds distincts en nombre degré+1 détermine donc le polynôme
ENTIER par unicité, et non seulement ses valeurs aux nœuds. Tous les
nœuds size sont positifs, afin d'éviter les expressions intermédiaires
1/q ; l'identité polynomiale reconstituée s'étend jusqu'à size=0.

Les coefficients de puissance de size inférieure à4 sont exactement nuls.
Après suppression du facteur size⁴, les degrés effectifs sont(5,3,1,3)
et(0,3,1,3) pour les familles à ratio fixé. Les coefficients de puissance
coïncident exactement avec la dérivation symbolique indépendante Sol.
Le changement de base en Bernstein est ensuite reconstruit séparément.

## Signe et frontières

Chaque coefficient Bernstein est non négatif. Pour chaque couple d'indices
de profil(t,size), le coefficient ξ0η0 est strictement positif. Leur
somme pondérée minore donc le quotient par
min_anchor*(1−ξ)*(1−η)³>0, y compris pour t ou size à une extrémité.
Les paramètres physiques ont size>0 et les contrastes ξ,η∈(0,1).
Donc Ga>0 sur tout le domaine nécessaire à la carte79,s+1.

À la stationnarité, la dérivée en amplitude X>0 donne B=XA ; celle enξ
donne2B_ξ=XA_ξ. Par multiplication,2B_ξA−BA_ξ=0, sans inverser A ouM.
Les facteurs de normalisation sont positifs et indépendants des contrastes.
Le signe strict contredit cette identité, même en présence de poids nuls
ou d'une matrice singulière. Il ne concerne pas les cartes78,218,219.
