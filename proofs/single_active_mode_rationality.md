# SA — Un seul mode porte des variations à l'intérieur des types

Boucle31, déduction root à partir de VF.4 et UR. SA.1–4 ont été
relus intégralement par Sol. La preuve générale ci-dessous repose sur un
polytope orbital réduit à un point ; aucun moteur d'optimisation requis.
Aucune formalisation compilée ni nouveauté historique revendiquée.

## SA.1 — Optimalité du couplage uniforme

Conserver exactement le contrat causal IG/CP : encodeur et transducteur
communs à toutes préparations et politiques, action avant observation,
label initial seulement, m états persistants, horloge externe, sans graine
extérieure. Ici on optimise d'abord l'énergie continue d'un profil CP fixé.
Fixer m,T≥3,0<r<m ; l=m−r,k=floor(Tr/m),h=Tr−km. Le polytope P garde
les marges de chaque couche séparément. B0 est le couplage uniforme dans
chaque couche, avec masses m−h et h.

Supposer que T−1 modes A portent le même profil, constant sur les l bas
et constant sur les r hauts. Le dernier mode S peut porter des charges
rationnelles quelconques, avec les sommes CP. Alors

    min_(B∈P) δ' L_B† δ = δ' L_B0† δ ∈ Q.            (SA.1)

**Preuve.** Moyenner sur les permutations des modes A, sur les états de
chaque type dans chaque mode A, et sur les états de même charge/type de S.
Ce groupe fixe δ et P. La convexité de l'énergie donne un optimum invariant.
Dans une couche j, une orbite est entièrement déterminée par la catégorie
du sommet choisi dans S : elle impose j hauts dans A si S est bas, et j−1
si S est haut. Il n'existe aucune autre distinction dans A. La marge de
cette catégorie dans S fixe exactement la masse de l'orbite. Une catégorie
impossible à cette couche a marge nulle. Ainsi P invariant est réduit à
un point, qui est B0. B0 est positif sur U pour T≥3 (UR), donc son inverse
sur le sous-espace rationnel U et sa valeur sont rationnels. Cela traite
le profil fixé ; son optimalité contre d'autres profils demande PB ou un
autre argument séparé. L'unicité du couplage invariant ne prouve pas
l'unicité de tous les couplages étiquetés.

## SA.2 — Classe canonique aux deux fractions extrêmes

Supposer qu'une vraie classe IG satisfait

    fL=1/(Tl), fH=1−1/(Tr).                           (SA.2)

Alors K=r et J=Tr−1. Le profil canonique PB comporte T−1 modes
A=(l,0,0,r) et un singleton S=(l−1,1,1,r−1). SA.1 s'applique ; PB donne
l'optimalité GLOBALE de B0 pour ce profil. Poser

    D=T²(T−2)lr+h(m−h).

La valeur globale et la constante asymptotique sont

    E=(2−m/(lr))/(T−1)+(T−1)²m/D,
    C=c_IG² E/(2m).                                 (SA.3)

Cette formule est conditionnée à la réalisabilité arithmétique de SA.2 ;
elle ne suppose pas que toutes les paires(m,r) possèdent une telle classe.

**Calcul spectral.** Le carré de norme total vaut N0=2−m/(Tlr).
La projection sur les vecteurs constants par type dans chaque mode a norme
W=(T−1)m/(Tlr). Les coefficients modaux sont1/(Tlr) dans A et
−(T−1)/(Tlr) dans S, sur zL=−r,zH=l ; leur somme est nulle.
Les composantes à moyenne nulle dans chaque mode/type ont valeur propre
T−1 pour L_B0. Sur les coefficients modaux de somme nulle, la valeur
propre est

    λmode=T(T−2)/(T−1)+h(m−h)/(T(T−1)lr)
         =D/[T(T−1)lr].

C'est la décomposition UR de B0. On peut aussi retrouver cette valeur :
la valeur propre de z commun est λcommon=T−h(m−h)/(Tlr), et le coefficient
hors diagonale de la matrice de moments vaut1−λcommon/(T−1) ;
celui du Laplacien est son opposé.
Par suite E=(N0−W)/(T−1)+W/λmode, ce qui donne SA.3. D>0 pour T≥3.

## SA.3 — L'optimum explicite peut être hors de la face arithmétique

Si 0<h<m et1≤k≤T−2, les deux moyennes du nombre M de marques sont

    μk=k+h/(Tlr), μ(k+1)=k+1−(m−h)/(Tlr).

Elles sont strictement entre k et k+1, donc V impose M∈{k,k+1}
dans les deux couches. Mais S_H0 dans la couche k force M=k−1, avec
masse k(m−h)/(Tr)>0. S_L1 dans la couche k+1 force M=k+2, avec masse
h(T−k−1)/(Tl)>0. V est vide. La formule SA.3 résout néanmoins exactement
la valeur globale. Aucune minimisation de variance n'est substituée à
l'énergie inverse dans cet argument.

## Contrôles arithmétiques réels

- T3,m8,l3,r5,q≡19mod45 : a=q−5, fractions1/9 et14/15.
  SA.3 donne E1021/1065 et C137835/18612224. C'est VF.4.
- T5,m8,l5,r3,q≡53mod75 : a=q−9 ; à q53, a44, fractions1/25 et14/15.
  Le profil a quatre modes A et un singleton S. Une graine suffisante
  est q128≥2mT=80. Les moyennes82/75 et149/75 sont centrales.

Les périodes et les fractions se vérifient directement dans les degrés
IG. Ces contrôles ne constituent pas la preuve générale SA.1–3. Un résultat
à q fini, la rationalité de tous les profils et la nouveauté restent ouverts.

## SA.4 — Une infinité de classes réelles à trois tours

Pour tout l impair≥3 avec l non congru à2 modulo3, prendre r=l+2 et
m=2l+2. Alors k=1,h=l+4,c=m−h=l−2>0. Les congruences nécessaires sont

    a≡−1 (mod3r), 2a≡1 (mod3l), a=cq−r.

Comme gcd(l,r)=1 et l est impair, choisir t avec4t≡1 modulo l ;
a0=−1+3rt vérifie les deux premières congruences. Leurs solutions sont
a0+3lr z. Or gcd(l−2,3lr)=1 : les facteurs communs avec l et r divisent
respectivement2 et4, et3 est exclu par l≠2mod3. On peut donc imposer
a≡−r modulo c, puis définir q=(a+r)/c. La période de classe est3lr.
Toutes les grandes valeurs dans cette classe sont CP réalisables.
Ainsi SA.3 fournit une formule globale rationnelle pour une infinité de
mémoires, alors que V est vide dans les deux couches. Pour T3, elle devient

    E=1−m/(2lr)+2m/(7lr−l²−r²).

Exemples : (l,r,q,P)=(3,5,19,45) et(7,9,88,189). Cette famille est
distincte de VF.3 : ici les deux catégories L1,H0 de A sont absentes.
