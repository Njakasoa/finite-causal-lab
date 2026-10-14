# Identification restante de la relaxation scalaire

Plan historique du raccord scalaire, désormais compilé et audité par validation_006.
Les étapes au-delà de cette identité restent ouvertes. Les objets sont ceux de TensorNorm/TensorDomains/TensorMinima.
La réduction par équilibrage dans TensorPermutation, TensorMarginBalancing
et TensorBalancedDegrees est compilée et auditée intégralement par validation_005.
Les deux preuves de valeur décrites ci-dessous sont maintenant compilées et auditées :
TensorScalarLower et TensorReferenceWeighted, réunies dans TensorRelaxationScalar.

## Frontière acquise

balanced_relaxed_minimum_attained fournit un véritable minimiseur B et une
table naturelle D, avec marges q/q+1, six basses/dix hautes par mode. Les
types degreeHigh sont dérivés de D ; ne pas supposer leur alignement avec
Coupling.category. La norme conserve trois vecteurs indépendants.

## Minoration scalaire sur les tenseurs équilibrés

Pour t>0 et des types binaires sigma avec dix hauts par mode, prendre un
vecteur non normalisé v=1 sur les bas et v=t sur les hauts. Sa somme des
cubes dans chacun des trois modes est Z=6+10t^3. Le normaliser par la racine
cubique positive de 1/Z ; Mathlib local fournit Real.rpow_inv_natCast_pow.

Si j est le nombre de hauts d'une cellule, j appartient à0..3. Vérifier pour
chacun de ces quatre cas :

    t^j >= (2-j)t+(j-1)t^2.

Les défauts aux couches0et3 sont respectivement (t-1)^2 et t(t-1)^2 ; les
couches1et2 donnent l'égalité. La masse totale N=16q+10 et le premier
moment haut H=30(q+1), déduit des marges, donnent

    sum B_e*t^(j_e) >= (2N-H)t+(H-N)t^2
                       = (2q-10)t+(14q+20)t^2.

Le test normalisé minore donc norm B par scalarQuotient q t. Appliquer au
minimiseur équilibré puis à scalarParameter q. Cette preuve ne suppose ni
symétrie de B, ni support central, ni inversion d'une matrice.

## Majoration exacte du tenseur de référence

Établir un certificat générique de norme par AM-GM pondérée. Pour un profil
strictement positif v, poser C_e=A_e*prod(v aux trois sommets). Si

    margin C t i <= R*(v t i)^3,

alors norm A<=R : appliquer 3xyz<=x^3+y^3+z^3 aux rapports p/v, sommer
contre C>=0 et utiliser all_margin_cube_test. La compétition reste sur tous
les p du vrai unitDomain, y compris ses bords.

Pour referenceTensor q, prendre v=1 sur les bas et v=t sur les hauts. Les marges
pondérées divisées par v^3 sont

    L(q,t)=((2q-10)t+(7q+10)t^2)/9,
    H(q,t)=((q-5)t+(14q+20)t^2)/(15*t^3).

Vérifier par ring/field_simp, pour t>0 :

    45*t^2*(L-H) = -scalarStationarity q t/4.

La stationnarité déjà prouvée de scalarParameter donne L=H. La somme des
marges pondérées identifie leur valeur commune au quotient N(q,t)/Z(t).
Le certificat générique fournit norm(referenceTensor q)<=scalarReference q.
La faisabilité réelle de referenceTensor est déjà compilée dans TensorReference.
Avec la minoration précédente, conclure l'égalité du vrai relaxedMinimum,
du quotient scalaire maximal et de la norme du tenseur de référence.

## Après cette identité

Le point2 ne sera toujours pas terminé : majorant entier uniforme d'ordre
q^-3, courbure/stabilité, limites de profils et de tenseurs, Taylor uniforme,
récupération entière convergeant vers le couplage D6 régularisé, puis union
des classes et limite complète. CP général, réduction causale, conséquences
et rattrapage historique demeurent dans le périmètre. Ne pas remplacer ces
obligations par des hypothèses de convergence ou de domination.
