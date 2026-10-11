# Contre-audit indépendant 70 — résultant, domaines et limites

Statut : avis favorable aux cinq cellules positives du certificat canonique,
après contrôle exact terminal ; le cas 114− reste ouvert. Le GEL70 est déclaré par le manifeste local après le dernier contrôle
terminal de la preuve canonique stabilisée.

Le contrat est celui de PL69 : IG/CP/PB, T=3, huit populations entières
positives, hard1000 strict, exactement une paire dure utilisable et les sept
colonnes douces de la carte tendues pour le même dual. Masses nulles et
matrices singulières restent incluses. Un même encodeur/transducteur sert
toutes les préparations et politiques adaptatives, action avant observation,
label initial seulement, m états persistants, horloge externe et aucune graine
persistante gratuite. Fixer m, T, r et la classeCP avant la limiteIG ; les
couplages sont limites. Aucun optimum de noyau fini n'est affirmé.

## Résultant et facteurs positifs

Le modèle catégoriel local gelé69 reconstruit les14 masses et les cinq
équations pour hard10, t>1, cartes114± et115+. En particulier,

    angular=A0+A1*t=0, radial=R0+R1*t=0

implique E=A0*R1−A1*R0=0, même lorsque des pentes s'annulent. Aucune
division par A1, R1 ou une matrice n'intervient. Le contre-audit vérifie
coefficient par coefficient, par multiplication retour indépendante,

    E=36*C*(p+q)*Q,
    C=p*(ρ+s*q)*(3*(1−ρ)−s*q).

Q est le quotient archivé69, de degré profil10, degré a4, sans t. L'identité
est vérifiée aussi sur les frontières C*(p+q)=0 sans division ponctuelle.
Sur le domaine physique, p, q>0,ρ+s*q>0. Pour s=+1, 1−ρ≥2 q donne
3*(1−ρ)−q≥5 q>0 ; pour s=−1, 3*(1−ρ)+q>0. Le facteur36*C*(p+q)
est donc strictement positif. Une stricte positivité de Q contredit E=0.

CO donne a≥1/2, et hard1000 strict donne a<1. Une substitution directe par
développement binomial a=(1+τ)/2 transporte l'intervalle sur 0≤τ<1.
Elle ne réemploie aucun transformateur racine.

## Certificat canonique positif

Le candidat final est experiments/round70/certificate.json. Ses domaines
fermés sont reconstruits par projection indépendante des bases affines des
masses et de toutes les bornes de leurs deux paramètres libres, avec les
inégalités nécessaires des populations positives. Ils sur-couvrent tous les
profils physiques ; ni borne supérieure de l, r ni congruenceCP n'est utilisée.
L'outil indépendant64 retrouve sommets et facettes, et vérifie les chaînes
orientées positives de chaque face des domaines. Les deux couvertures
comportent respectivement2 et3 simplexes. Une comparaison de listes de
simplexes ne sert pas de preuve de couverture.

La conversion affine indépendante emploie des sommes multinomiales, puis
la conversion de Bernstein des factorielles descendantes. L'inverse à sommes
binomiales signées retrouve chacun des cinq polynômes exactement. Aucun
constructeur Bernstein racine, moment racine, résultant racine, LP ou outil de
découverte n'est importé, même transitivement. Les seules implémentations
scientifiques réutilisées sont les outils indépendants69, le conteneur Poly
historique et la géométrie64 ; leurs dépendances sont hashées.

Les cinq cellules comptent25025 positions, 18060 coefficients positifs,
aucun négatif. Chaque face de profil physique possède un coefficient
positif d'indiceτ=0 dont le support barycentrique est inclus dans la face.
Le facteur(1−τ)^4 est strictement positif pourτ<1. Les19 faces sans cet
ancrage ont p, q, 2 p−q ou2 q−p identiquement nul. Les136 autres faces ont
un témoin explicite, et aucune face n'est écartée par non-intégralité ou CP.
Toutes les masses nulles et autres frontières restent incluses.

Le raccord canonique termine en 5,580 s et rejette quatre mutations de
contrat, couverture ou orientation. Les cinq empreintes rationnelles et les
19 faces concordent exactement avec verification.json racine, lu après la
reconstruction indépendante. L'avis est favorable à l'exclusion énergétique
114+/115+ sous le contrat annoncé. Il n'affirme aucune exclusion114−.

## Partition entière nécessaire et diagnostics conservés

Pour114−, a0≥2 impliqueα≥2 p. Sinon a0=1,α=p etρ=1−kq, avec
k=r−b0 entier positif. Les trois contraintes supplémentaires sont des
sommes de masses dont la dépendance aux paramètres libres s'annule :

    hard_line20+hard_cube011=8 p−(3 k+1)q=U,
    (hard_line10+hard_cube001)/2=(2 k+1)q−2 p,
    soft_line11+soft_line20=1+2 p−4 kq.

L'identité U+8*(2 q−p)=3*(5−k)*q et U≥0, 2 q−p>0, q>0
impliquent k<5, donc k∈{1, 2, 3, 4}. Ces cinq branches sont nécessaires.
Leur géométrie est contrôlée indépendamment, y compris les quatre domaines
de dimension 2 : dimensions 4, 2, 2, 2, 2 et 19, 2, 2, 1, 1 simplexes.

Le pilote entier termine en 30,169 s :25 cellules, 125125 positions,
87593 coefficients positifs, 47 négatifs, 22 cellules strictes. Les cellules
non certifiées sont a0_ge2/0, a0_eq1_k2/0, a0_eq1_k3/0. Les58 faces
exclues concernent seulement les22 cellules strictes. Aucune couverture
positive complète114− n'est produite.

Deux véritables contre-exemples à la positivité relaxée sont confirmés :

    k=2 : (α,ρ, p, q)=(7/800, 49/50, 7/800, 1/100),
    Q(1)=−2977404469389/655360000000000000000000,
    Q(999/1000)=−571489099441225565607/163840000000000000000000000000000 ;

    k=3 : (α,ρ, p, q)=(5/2432, 605/608, 5/2432, 1/608),
    Q(1)=−2457366474915/27611867714016404964477239296,
    Q(9999/10000)=−2717871012863763384114459/34514834642520506205596549120000000000000.

Toutes les marges affines faibles de leur branche sont non négatives et
U=0. Leur l vaut800/7 ou2432/5 ; ils ne sont donc pas des profils IG
entiers. Ils réfutent la stricte positivité de Q sur les domaines relaxés,
y compris à a<1, mais ne donnent aucun point-selle, aucun contre-exemple
CP énergétique et aucune conclusion générale sur114−.

Le pilote brut 36 cellules, également conservé, termine en 27,893 s :
180180 positions, 150313 positifs, 17 négatifs, 33 cellules strictes, 57 faces
exclues ; les cellules114−0, 3, 4 ne sont pas certifiées. Ses coefficients
négatifs seuls étaient un échec de représentation, distinct des deux points
négatifs rationnels ci-dessus. Les subdivisions racines de profondeur4/8
et les balayages CP restent des diagnostics distincts ; cette revue ne les
transforme pas en couverture ni en recherche exhaustive.

## Lemme auxiliaire de dérivée

Depuis le N_h catégoriel local, sans importer la formule racine, la substitution
α=p=zq,ρ=1−kq donne exactement, pour k=2, 3,

    ∂tN_h=6(k+1)zq^4 F_k(z, q),
    F_k=1−7 z+z²
        +q[−2(k+1)+(14 k+8)z−2(k+4)z²]
        +q²[(k+1)²−(k+1)(7 k+1)z+(k+1)(k+7)z²].

U≥0 et2 q−p>0 donnent(3 k+1)/8≤z<2. La troisième somme de
masses donne q≤1/(4 k−2 z), dont le dénominateur reste positif. Poser
q=v/(4 k−2 z), 0≤v≤1, et G=−(4 k−2 z)²F_k. Après transformation
affine de z, une conversion tensorielle autonome de degrés (4, 2) donne
15 coefficients strictement positifs pour chaque k ; minima exacts45 et
17919/64. Les deux identités inverses retrouvent les polynômes. Comme
6(k+1)zq^4>0, la conclusion ∂tN_h<0 vaut sur ces branches physiques.
Ce lemme de monotonie ne constitue pas une exclusion de leurs racines et
n'est pas nécessaire aux cinq cellules du certificat positif. Comme N_h
est affine en t et N_h=HCθ aux points stationnaires,θ=qζ donne
t=(N_h|t=0−HCqζ)/(−∂tN_h), avec dénominateur strictement positif.
La frontièreζ=0 reste admise.

## Portée de l'avis

La preuve canonique proofs/pure_line_positive_resultant_obstruction.md a
été lue avant gel ; aucun correctif demandé sur l'identité nécessaire, le
facteur positif, l'intervalle a ou les faces. Les données de balayage borné,
les familles CP et les autres exclusions historiques sont hors du calcul
autonomement rejoué ici. Sous le contrat des sept colonnes douces tendues,
le composant positif PL70 est favorable. Le cas 114−, les autres cartes,
H0∪H1, la portée majeure extérieure et la nouveauté restent ouverts.
Aucune formalisation compilée ni audit primaire de priorité n'est revendiqué.
