# D6 — Une constante IG irrationnelle de degré exactement six

Tour52. Preuve analytique accompagnée de deux reconstructions exactes indépendantes
(root et Sol6.1Max). Pas de formalisation compilée. Nouveauté historique non établie.

## 1. Énoncé et portée

Conserver exactement le contrat IG/CP : UN encodeur et UN transducteur pour
TOUTES les préparations et politiques adaptatives ; action avant observation,
label accessible seulement à l'initialisation, m états persistants, horloge
externe, aucune graine persistante gratuite. Les paramètres m,T,r sont fixes ;
q tend vers l'infini. Il ne s'agit pas d'une formule d'optimum à q fini.

**Théorème D6.** Pour m=16,T=3,r=10 et q≡7 modulo45, la limite

    C = lim q³(M_q−lambda_q)

existe et est algébrique de degré exactement6 sur Q. Plus précisément,
C=2025E/524288, où E est l'énergie définie ci-dessous. Ainsi la rationalité
universelle des constantes IG est fausse, et la borne six du théorème FD
est atteinte dans son propre domaine d'hypothèses.

Dépendances analytiques : IG (identification de la limite), CP (classes
arithmétiques) et PB (profil canonique global). Les certificats ci-dessous
vérifient le nouvel optimum continu ; ils ne remplacent pas ces preuves.

## 2. Profil et paramètres arithmétiques

l=6,k=1,h=14, fL=4/9,fH=2/15. K=l fL+r fH=4 et J=Tr fH=4.
PB sélectionne deux modes A de populations (3,3,9,1) et un mode S de
populations (4,2,8,2), dans l'ordre bas non marqué, bas marqué, haut non
marqué, haut marqué. Les charges sont (−4/9,5/9,−2/15,13/15).
Les marges limites par sommet de couche1 sont 2/9 en bas et1/15 en haut ;
celles de couche2 sont leurs compléments7/9 et14/15.

Les congruences CP donnent précisément q≡7 mod45. Le vérificateur indépendant
construit une graine entière à q=97 et un incrément de45, avec contrôle de
chaque degré dans chaque couche : le profil est éventuellement réalisable.
Cela ne prétend pas que le couplage algébrique limite soit un tenseur entier.

La période suffisante d'IG.1 vaut ici
P0=lcm(1080/gcd(1080,2),1800/gcd(1800,14))=2700.
La classe7mod45 est l'union de60classes modulo2700. Dans chacune,
les mêmes fréquences et le même profil canonique PB donnent la même
énergie E. La limite sur leur union finie est donc identique. Le passage
à la période45 n'exige aucune nouvelle identification asymptotique.

## 3. Racine et potentiel exacts

Soit theta l'unique racine dans
(2651617505/10^11,2651617507/10^11) du polynôme

    f(X)=10530000000 X^6−331003800000 X^5+183178800000 X^4
         +14100771603000 X^3−9071355500975 X^2
         −158980023885500 X+4221657305331.

Sturm isole exactement cette racine. La réduction de f modulo53 est
irréductible : les pgcd avec X^(53²)−X et X^(53³)−X valent1,
et X^(53^6)−X est nul modulo f. Le degré est donc6 sur Q.

Les coordonnées brutes sont A=(0,x,0,z), S=(0,u,0,w), donc y=0.
Définir le faisceau symétrique P(X), dans l'ordre(x,z,u,w), par

    [527/72,        121/360,       −47/108,       17/12+2X/3]
    [121/360,       6719/1800,     263/540−2X/3,  97/900]
    [−47/108,       263/540−2X/3,  503/162,       −71/270]
    [17/12+2X/3,    97/900,        −71/270,       1511/450].

Poser b=(10/3,26/15,10/9,26/15), v=P(theta)^−1 b et E=b·v.
D=det P est strictement positif sur l'intervalle isolant. Les numérateurs
Cramer et D figurent dans experiments/round52_candidate/algebra.json,
et sont reconstruits depuis les potentiels physiques par l'autre programme.
Ils satisfont zu=xw, 0<z,u,w<x<1/2. Fixer

    tau = [(−371/180−2theta/3)x +(239/180)z
           +(71/54)u −(71/90)w +2/3] / [(14/3)z].

Pour passer au potentiel physique p, soustraire à chaque mode sa moyenne
pondérée brute, puis ajouter beta(H−5/8), où H indique le type haut et
beta=x/3−z/15+u/9−w/15. Ce potentiel appartient à U (somme nulle par mode).
Le terme linéaire est exactement delta·p=E ; aucune constante n'est omise.

## 4. Couplage positif

Les indices et orbites sont ceux de FD, rappelés ici. En couche1, cube(I,J,K)
réunit A bas I, A haut J, S bas K ; ligne(n,L) réunit deux A bas dont n
marqués et S haut L. En couche2, cube(I,J,K) réunit A bas J, A haut I,
S haut K ; ligne(n,L) réunit deux A hauts dont n marqués et S bas L.
Répartir chaque masse uniformément entre les permutations des deux modes A
et les choix d'étiquettes dans leurs catégories, en comptant chaque cellule
une seule fois.

| Couche1 : multiplier par2/3 | Masse normalisée |
|---|---:|
| cube100 |17/15+theta|
| cube010 |1/5−theta|
| cube001 |2/3−theta|
| cube011 |theta|
| ligne10 |4/5|
| ligne01 |2/15+theta|
| ligne11 |1/15−theta|

| Couche2 : multiplier par14/3 | Masse normalisée |
|---|---:|
| cube000 |1/5+tau|
| cube001 |2/5|
| cube010 |1|
| cube100 |2/5−tau|
| ligne00 |2/3−tau|
| ligne01 |1/3|
| ligne10 |tau|

Toutes ces masses sont strictement positives. Leurs sommes valent2 et14,
respectivement. Le levage étiqueté contrôle96 marges (48 par couche),
48 équations L_B p=delta et la connexité sur48 sommets. Les2136 cellules
positives parmi2880 autorisées donnent un graphe connexe ; le Laplacien
L_B=Σ_e B_e(3 diag(1_e)−1_e1_eᵀ) est positif semi-défini de noyau
constant. Sa restriction à U est donc définie positive.

## 5. Dualité globale, sans restriction aux couplages invariants

En couche1, les coûts réduits FD sont
f1=xz IJ+xu IK+zu JK et g1=x²[n=2]+xw nL (y=0).
Le minorant affine a pour prix commun pi=zu, prix J=K=zu,
constante cube−zu, constante ligne L0=−zu et L1=0.
Il est égal au coût sur les sept colonnes du support.
Les sept écarts hors support sont

    zu, z(x−u), u(x−z), x(z+u)−zu,
    zu, x(x−w), x².

En couche2, les coûts après soustraction de marges sont
f2=zx IJ+zw IK+xw JK et g2=z²[n=2]+zu nL ; le minorant zéro
est tendu sur les sept colonnes. Les sept autres écarts sont

    zx, zw, xw, z(x+w)+xw, zu, z², z²+2zu.

Ils sont tous strictement positifs. Les termes supprimés dépendent uniquement
des marges fixées. Le vérificateur indépendant reconstruit aussi le dual du
carré COMPLET des sommes physiques, sans utiliser ces formules réduites.
Ces minorants valent cellule par cellule, donc pour tout couplage admissible,
y compris non invariant.

Ainsi pᵀL_B'p≤pᵀL_Bp pour tout B' admissible. Par la définition variationnelle,

    E_B'(delta) ≥ 2delta·p−pᵀL_B'p ≥ delta·p = E_B(delta).

La deuxième égalité utilise L_Bp=delta. B est donc globalement optimal
pour le profil fixé. PB étend cette optimalité à tous les profils CP.
IG/CP donne la limite annoncée. Ici g=45/64,V=2,cIG=45/128,
d'où C=(45/128)²E/32=2025E/524288.

## 6. Degré de la valeur, distinct du degré du paramètre

Il ne suffit pas que theta soit irrationnel. Dans Q[X]/(f), calculer
E=N/D avec N=b·adj(P)b. Les six éléments1,E,E²,E³,E⁴,E⁵ sont linéairement
indépendants sur Q (élimination rationnelle indépendante dans les deux
programmes). Le polynôme minimal de E, coefficients par degrés croissants, est

    [73821674313221642562491608268800,
     −471818937572760788107900984344576,
     418574427939738130337171260945920,
     −147840623414847073728108325193408,
     24231561261935204053996864502853,
     −1774771675370671945918090770162,
     47397302270585949821003906173].

E a donc degré6, ainsi que son multiple rationnel non nul C.
**Corollaire — absence de couplage optimal rationnel.** Aucun couplage
limite global optimal de cette classe ne peut avoir toutes ses entrées
rationnelles, pour le profil canonique comme pour tout autre profil CP
optimal. En effet, les charges delta de tout profil CP sont rationnelles.
Si B était rationnel, L_B serait rationnel. Une énergie optimale finie
impose delta dans l'image de L_B sur U ; le système rationnel L_Bp=delta,
p∈U, admet alors une solution rationnelle par élimination de Gauss.
Son énergie delta·p serait rationnelle, même si L_B était singulier,
contrairement au degré6 de la valeur globale. Ce corollaire concerne
le couplage du problème limite ; il n'affirme rien sur la rationalité
d'un noyau optimal pour un q fini.

Le domaine FD contient ce profil : T3,k1,h14>0 et rfH=4/3 non entier.
La borne FD est atteinte. Aucun résultat sur le groupe de Galois ou
l'expression par radicaux n'est déduit du seul degré6.

## 7. Reproduction et limites

    python3 experiments/round52_candidate/check_exact.py
    python3 experiments/round52_candidate_review/check.py

Le second reconstruit à partir des populations et des potentiels physiques,
sans importer le premier modèle. Les recherches flottantes ont servi à
la découverte seulement. Le premier candidat formel (l4,r7,a2,b1,s+) a
été rejeté par la parité CP ; ses données sont conservées. Le théorème
ne dépend pas des réponses Claude52 sur d'autres supports.

L'irrationalité et les degrés élevés en optimisation conique sont connus.
L'apport candidat ici est leur réalisation dans cette famille IG/CP précise
et l'atteinte de sa borne structurelle6 ; voir literature/round52.md.
Une percée majeure reconnue hors du laboratoire n'est pas établie.
