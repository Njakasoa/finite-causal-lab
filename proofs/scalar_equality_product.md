# Égalité à la borne de norme et famille produit

Boucle25, 10 octobre2026. Proposition de Claude Opus5.5High relue et précisée
par root. Preuve analytique SE ; aucun calcul flottant n'intervient.

## Contrat et borne

Conserver intégralement le contrat IG : un encodeur et un transducteur
communs à toutes préparations et politiques adaptatives, label initial
seulement, action avant observation i+u mod n, m états persistants,
horloge externe, aucune graine persistante extérieure. m,T,r sont fixés,
T≥2, 0<r<m, puis q→∞ dans une classe de période CP. Les couplages limites
peuvent être réels ; les graines CP sont entières. Poser l=m−r,
fL={d*_L}, fH={d*_H} et N0=T[l fL(1−fL)+r fH(1−fH)].

La borne de NORME Lambda=c²N0/(2mT) est inférieure à C_s. Elle est en
général plus faible que la borne arithmétique AC, qu'il faut distinguer.
En effet, N−N0=Σn_v(n_v−1)≥0 et L_B≤T I sur U. L'égalité C_s=Lambda
équivaut à l'existence d'un profil CP d'arrondi (N=N0) et d'un B∈P dont
chaque cellule positive satisfait Σ_(v∈e)delta_v=0. Tous les couples
optimaux satisfont alors ces conditions. Cela suit de

    E≥N²/(delta' L_B delta)≥N/T,
    delta' L_B delta=TN−Σ_e B_e(Σ_(v∈e)delta_v)².

Réciproquement, les sommes de cellules nulles donnent L_B delta=T delta,
donc E=N/T, même si B est déconnecté. Le profil nul est traité directement.
Les minima sont atteints par IG ; cela justifie la stricte inégalité en
l'absence d'égalité. N0 est dans le rayon d'IG, comme indiqué dans UR.

## Nécessité et suffisance produit

Si h>0 et C_s=Lambda, les deux couches ont masse positive ; leurs sommes
appartiennent respectivement à Z−[(T−k)fL+k fH] et
Z−[(T−k−1)fL+(k+1)fH]. La présence d'une somme0 dans chaque couche impose

    fL=fH=f,   Tf entier.                              (SE.1)

Ce sont des conditions NÉCESSAIRES. La réciproque générale reste ouverte.
En particulier, il serait incorrect de conclure que toute constante
irrationnelle exige fL≠fH : des classes égales non couvertes subsistent.

**Suffisance SE.** Si fL=fH=f∈(0,1) et lf,rf,Tf sont entiers, alors

    C_s=Lambda=c² f(1−f)/2.                            (SE.2)

Dans chaque mode, marquer lf sommets bas et rf sommets hauts ; leur charge
est1−f, les autres ont charge−f. Le profil vérifie CP ; ses degrés sont des
arrondis entre bornes entières, donc les restrictions persistantes sont
respectées et CP donne la faisabilité éventuelle. Pour la couche j, tirer
indépendamment un j-sous-ensemble H de modes hauts et un Tf-sous-ensemble
M de modes marqués, chacun uniformément. Choisir ensuite un sommet uniforme
dans chaque catégorie (type,marquage) désignée. Chaque catégorie est non vide.
Multiplier la loi par m−h si j=k, par h si j=k+1, en omettant les masses0.

Conditionnellement au type, chaque sommet a la même probabilité : pour un
haut marqué, par exemple, f/(rf)=1/r. Les marges par couche sont donc
exactement uH=(m−h)k/(Tr), uL=(m−h)(T−k)/(Tl), et leurs compléments.
Toute cellule contient Tf sommets marqués, donc sa somme de charges est0.
SE.2 suit par IG, avec régularisation préalable pour la récupération si B
est déconnecté. Aucun optimum spectral à q fini n'est affirmé.

## Une famille infinie non commensurable

Choisir T≥2 et 1≤k≤T−1 tels que gcd(T,2k+1)=1 et T ne divise pas k(k+1).
Poser r0=2k+1, l0=2T−2k−1, P=l0 r0 et f={k(k+1)/T}∈(0,1).
Il existe une unique classe s modulo P telle que

    T s+r0(k+1−T)≡0 mod P.                            (SE.3)

En effet gcd(T,P)=1. Pour tout entier d positif divisible par den(f),
prendre m=2Td, r=r0d et q≡s mod P. Alors h=Td>0 ; les degrés relaxés sont
les mêmes qu'à d=1. Si a0=Tq+r0(k+1−T)=Pz, on a
l0z≡k+1 mod T, d*_H=kl0z/T et d*_L−d*_H=z. Les fractions sont donc f.
Les produits lf et rf sont entiers après multiplication par d, ainsi que
Tf. Avec c=P/[T(P−1)], SE donne

    C_s=P² f(1−f)/[2T²(P−1)²].                         (SE.4)

La période CP divise P pour ces paramètres ; SE.3 désigne une progression
entière complète compatible, sans choisir une sous-suite cachée. Le
résultat vaut pour tous les d prescrits et tous les q assez grands dans
cette progression, au sens de la limite. Par exemple :

| m,T,r | progression | C_s |
|---|---|---|
| 16,4,6 | q≡9 mod15 | 225/25088 |
| 50,5,15 | q≡6 mod21 | 1323/250000 |

Les calculs manuels supplémentaires de Claude, dont un témoin à m8,T4,r3
hors de la suffisance produit, restent dans la réponse brute sans être
utilisés ici. La preuve intégrée n'affirme pas la suffisance de SE.1.
Cette famille et son application causale n'ont pas de nouveauté historique
établie. L'arrondi entier et les réalisations de marges sont des outils
classiques, explicitement attribués dans l'audit de la boucle.
