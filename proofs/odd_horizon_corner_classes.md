# OH — Classes extrêmes à tout horizon impair

Boucle32, preuve root relue intégralement par Sol6.1Max. Complément arithmétique de SA.
Même contrat IG/CP, quantificateurs et mémoires ; m,T,r fixés avant q→infini.
La nouveauté historique et la formalisation compilée ne sont pas établies.

## OH.1 — Exclusion de tous les horizons pairs

Les fractions de SA, fL=1/(Tl), fH=1−1/(Tr), imposent

    (T−k)a≡1 (modTl), ka≡−1 (modTr),
    a=((k+1)m−Tr)q+r(k+1−T).

Si T est pair, la seconde congruence impose k et a impairs. Mais k+1,
T et k+1−T sont alors pairs : la dernière formule impose a pair.
Contradiction. Il n'existe donc aucune vraie classe IG de ce type à
horizon pair. La formule conditionnelle SA n'affirmait pas cette existence.

## OH.2 — Une infinité de mémoires pour chaque T impair≥3

Fixer un T impair≥3 et k=(T−1)/2. Soit M=2T(T²−1) après suppression de
tous ses facteurs3. Choisir une infinité de l satisfaisant

    l≡1 (modM),
    l≡2 (mod3) si3 ne divise pas T ; l≡1 (mod3) sinon,
    l>T−1.

M est premier à3 ; les deux premières conditions définissent donc une
classe non vide modulo3M. Poser r=l+2,m=2l+2. Alors l est impair,
gcd(l,r)=1, floor(Tr/m)=k, h=l+T+1 et c=m−h=l−T+1>0.

Les choix donnent

    gcd(k,Tr)=gcd(k+1,Tl)=gcd(c,Tlr)=1.               (OH.gcd)

En effet gcd(k,T)=gcd(k+1,T)=1. Tout premier p>3 divisant T(T²−1)
divise M : l≡1,r≡3 modulo p. Pour les facteurs de T, T−1 et T+1,
c est respectivement congru à2,1 et3, tous non nuls modulo p. Les nombres
l,r,c sont impairs, ce qui traite2. Si3 ne divise pas T, l≡2,r≡1 modulo3 ;
c vaut2 quand T≡1 et1 quand T≡2. Si3 divise T, ni k ni k+1 ne sont
multiples de3, et c≡l+1≡2 modulo3. Enfin les facteurs communs de c avec
l ou r divisent respectivement T−1 ou T+1. Cela établit (OH.gcd).

Choisir a par les congruences

    ka≡−1 (modTr), (k+1)a≡1 (modTl).

Chacune a une solution unique par (OH.gcd). Les deux imposent a≡2 moduloT,
car2k≡−1 et2(k+1)≡1 moduloT. Puisque gcd(Tr,Tl)=T, elles définissent
une classe a0 moduloTlr. Comme c est inversible moduloTlr, il existe
ensuite une classe q définie par

    cq≡a0+kr (modTlr).

Pour ce k, a=cq−kr est précisément la formule IG. Les fractions de SA
sont donc réalisées dans cette classe. Les pentes de degrés sont
(k+1)c/(Tl) et kc/(Tr) ; (OH.gcd) donne la période suffisante exacte de
ces pentes P=Tlr. Toutes les grandes valeurs q dans la classe satisfont CP.

SA donne alors explicitement la valeur globale rationnelle pour une
infinité de mémoires à chaque horizon impair. De plus1≤k≤T−2 et0<h<m,
donc sa face V est vide dans les deux couches. Ce résultat ne porte pas
sur la rationalité de toutes les autres classes à ce même horizon.

## Petits exemples hors de la progression suffisante

La progression ci-dessus n'est pas nécessaire. Il suffit de vérifier
(OH.gcd) pour un l impair>T−1 et de résoudre les mêmes congruences. Par exemple :

- T5,l5,r7,m12,q31 modulo175 : k2,h11,a17.
- T7,l11,r13,m24,q851 modulo1001 : k3,h19,a4216.

Ces exemples et les contrôles de la progression sont distincts de la preuve
universelle. Les représentants q peuvent être relevés de multiples de P
pour atteindre le seuil suffisant CP2mT ; ils ne sont pas tous des graines
finies dès leur première valeur positive.
