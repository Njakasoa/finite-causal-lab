# VF — Faisabilité de la face arithmétique canonique à trois tours

Boucle31, 11 octobre2026. Preuve analytique ; calcul de facettes rationnel
séparé. Relecture des identités et de la famille par Sol6.1Max. La nouveauté
historique et la formalisation compilée ne sont pas établies.

## Contrat et portée

Conserver IG/CP/PB : un encodeur et un transducteur communs à toutes les
préparations et politiques adaptatives, action avant observation, label
initial seulement, m états persistants, horloge externe, aucune graine
extérieure. Fixer les paramètres, puis q tend vers l'infini dans sa classe.
Les deux marges de couche sont conservées séparément. Ici T=3, k=1,
0<h=3r−m<m et rfH non entier. Poser l=m−r ; l/2<r<2l.

Le profil canonique PB a deux modes identiques A et un mode S. Dans A,
aL bas et aH hauts sont marqués. Dans S, ces nombres sont aL−s et aH+s,
s∈{−1,1}. Chaque marque ajoute1 à la charge de son type. Poser

    αA=aL/l, ρA=aH/r, αS=(aL−s)/l, ρS=(aH+s)/r,
    fL=αA−s/(3l), fH=ρA+s/(3r),
    μ1=2fL+fH, μ2=fL+2fH.

V est l'ensemble des couplages de P dont, dans chaque couche j, le nombre
M de marques appartient à {floor(μj),ceil(μj)}. C'est la face d'égalité
de la borne arithmétique scalaire AC ; elle peut être vide. Ne pas la
confondre avec la face minimisant effectivement la variance sur P.

## VF.1 — Critère exact

La couche1 admet une loi dans V si et seulement si la condition correspondant
à sa moyenne est satisfaite :

| Moyenne | Condition supplémentaire |
|---|---|
| μ1≤1 | ρA+αS≤1 |
| 1≤μ1≤2 | 1≤4αA+ρS≤4 |
| μ1≥2 | ρA+αS≥1 |

Pour la couche2, échanger α et ρ dans ce tableau. V est non vide si et
seulement si les deux conditions passent. Aux moyennes entières, utiliser
l'un ou l'autre régime adjacent : l'espérance impose M=μj presque sûrement.

**Justification finie exacte.** Une orbite est un vecteur de comptes c de
longueur8, dans l'ordre A(L0,L1,H0,H1),S(L0,L1,H0,H1). Les sommes par
groupe sont2 et1, la somme des coordonnées hautes est1 en couche1.
La projection sur les coordonnées (0,1,2,4,6) est injective dans cet espace
affine de dimension5. Ses marges normalisées sont

    X=(4(1−αA)/3, 4αA/3, 2(1−ρA)/3,
       2(1−αS)/3, (1−ρS)/3).

Pour M∈{0,1}, {1,2}, {2,3}, les enveloppes convexes ont respectivement
7,10,7 colonnes et 7,10,7 facettes. Les listes entières complètes figurent
dans experiments/round31/facets.json. Substituer X dans ces inégalités,
puis fL=(2αA+αS)/3 et fH=(2ρA+ρS)/3 : après les bornes de catégories
et le régime de μ1, seules restent les conditions du tableau.
L'échange des types donne la couche2. Toute loi de comptes se relève en
loi sur cellules en répartissant uniformément les choix dans les catégories
et les deux modes A. Une catégorie absente a marge nulle et interdit
automatiquement toute colonne qui l'utilise. Les couches sont indépendantes.
Le vérificateur indépendant check_faces.py certifie l'enveloppe complète :
une combinaison strictement positive des normales vaut zéro, et leur rang
vaut5, donc le polyèdre est borné. Tous les sommets obtenus en intersectant
cinq facettes indépendantes sont des colonnes autorisées ; inversement,
toutes les colonnes satisfont les facettes. Cela certifie les deux inclusions,
sans faire confiance à la procédure de découverte des hyperplans.

## VF.2 — Toutes les catégories de A présentes impliquent V non vide

Supposer 1≤aL≤l−1 et 1≤aH≤r−1. Aucune positivité stricte des catégories
de S n'est nécessaire. Poser d=αA+s/(3l)+s/(3r). Alors 0<d<1 : la
borne défavorable est 2/(3l)−1/(3r)>0, puisque 2r>l. De plus

    μ1−(ρA+αS)=d,
    4αA+ρS=μ1+2d.

Si μ1≤1, la première identité impose ρA+αS<1. Si μ1≥2, elle impose
ρA+αS>1. Au milieu, la seconde donne 1<4αA+ρS<4. Les trois régimes
passent. L'échange des types utilise 2l>r et donne le même résultat pour
la couche2. Ceci établit la faisabilité, pas la localisation de l'optimum
de l'énergie inverse sur V.

## VF.3 — Une famille canonique où V est vide

Prendre l impair≥3, l non congru à1 modulo3, r=l+1, m=2l+1, T=3.
Poser c=l−1=m−h, et choisir q tel que a=cq−r vérifie

    a≡−4 (mod 3r),  2a≡1 (mod 3l).                     (VF.3)

Ces classes existent. En effet t=(l+3)/2 et a0=−4+3rt satisfont les deux
congruences. Leurs solutions sont a0+3lr z. Or gcd(c,3lr)=2, et −r−a0
est pair : on peut imposer a≡−r modulo c. La période en q est P=3lr/2.
Elle conserve les deux fractions et les degrés de couche modulo1. Choisir
ensuite q assez grand dans cette classe assure la réalisation CP.

On obtient fL=1/(3l), fH=1−4/(3r), et le profil canonique

    A=(l,0,1,r−1), S=(l−1,1,2,r−2), s=−1.

La moyenne μ1=1+2/(3l)−4/(3r) est strictement entre0 et1. Pourtant
ρA+αS=1−1/r+1/l>1 : VF.1 exclut V.

Voici une preuve directe, indépendante des facettes. Normaliser la couche1
en probabilité. L'événement H « le sommet haut est dans A » a probabilité
2/3. L'événement U « ce sommet est marqué » a probabilité 2(r−1)/(3r).
L'événement W « le sommet de S est bas marqué » a probabilité 2/(3l).
U et W sont inclus dans H ; par inclusion-exclusion,

    P(U∩W) ≥ 2(r−l)/(3lr) >0.

Sur cette intersection M=2, alors que V exige M∈{0,1}. La masse de couche1
étant c=l−1, tout couplage admissible porte au moins

    2(l−1)/(3l(l+1))                                   (VF.4)

sur des cellules exclues de V. Ici M≤2 ; l'excès de second moment au-dessus
de l'interpolation entre0 et1 vaut E[M(M−1)] et est donc au moins deux
fois (VF.4), en masse non normalisée. Aucune égalité ni valeur optimale
de l'énergie inverse n'est déduite de ce minorant.

Exemples (l,r,q,P) : (3,4,18,18), (5,6,41,45), (9,10,57,135),
(11,12,26,198). On peut ajouter des multiples de P pour atteindre CP.
Le premier donne m7,r4,q≡0 modulo18, fL=1/9,fH=2/3, μ1=8/9 ;
la masse forcée vaut1/9. PB assure un optimum global sur ce profil
canonique : cet optimum est nécessairement hors de V. Cela réfute une
localisation canonique universelle, sans exclure un autre profil global
ex aequo dont sa propre face V serait réalisable. La rationalité globale
et la localisation dans le régime de VF.2 restent ouvertes.

## VF.4 — L'obstruction peut aussi être centrale dans les deux couches

Un second exemple, sans optimisation énergétique, est m=8,l=3,r=5,T=3,
q≡19 modulo45. Ici h=7, a=q−5 ; à q=19, a=14, fL=1/9,fH=14/15.
Le profil PB est A=(3,0,0,5), S=(2,1,1,4), et

    μ1=52/45, μ2=89/45,

strictement entre1 et2. Pourtant la catégorie S_H0 de la couche1 impose
M=0 : les deux sommets A sont alors bas et non marqués. Sa masse est
uH1=1/15. Dans la couche2, la catégorie S_L1 impose M=3 : les deux
sommets A sont alors hauts et marqués. Sa masse est 1−uL1=7/9.
Ces masses sont des égalités de marges, et pas seulement des minorants.
La face centrale M1/2 est donc vide dans les deux couches.
La période des degrés est lcm(9,15)=45 ; par exemple q=64 dépasse le
seuil CP suffisant2mT=48. Ce cas appartient réellement à IG, pas seulement
à une relaxation de populations. Il confirme que les hypothèses de
catégories présentes ne peuvent être omises, même dans le régime central.
