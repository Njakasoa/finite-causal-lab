# CU38 — exclusion universelle de la branche CH spécifiée

Statut : preuve par identité polynomiale et certificat rationnel exact,
reconstruit indépendamment depuis les quinze orbites du couplage. Aucune
formalisation compilée ni nouveauté historique n'est annoncée.

## CU38.1 — Contrat et énoncé

Conserver intégralement IG/CP/PB et le contrat de
[CH](central_hard_stationarity.md) : encodeur et transducteur communs à
toutes les préparations et politiques adaptatives, action avant observation,
m états persistants, label initial seulement, horloge externe, aucune graine
persistante extérieure gratuite. On fixe m,T,r et la classe q avant la
limite ; aucun noyau optimal à q fini n'est construit ici.

Prendre T=3,k=1,l=m−r,c=2l−r>0,h=2r−l>0. Les deux modes A identiques
et le singleton S ont, dans l'ordre L0,L1,H0,H1, les populations entières

    A=(l−a,a,r−b,b), S=(l−a+s,a−s,r−b−s,b+s), s∈{−1,1}.

Les HUIT populations sont strictement positives. Poser

    f=(a−s/3)/l, g=(b+s/3)/r,
    α=a/l,ρ=b/r,αS=(a−s)/l,ρS=(b+s)/r,
    μ1=2f+g, μ2=f+2g, t1=c/3,t2=h/3.

Les contrastes bruts sont A:(0,x,y,y+z),S:(0,u,0,w). La branche CH
impose simultanément

    x>z=u>0, w=x, y=x−z²/x,

le cube dur1000 et les paires P10 en couche1, puis le triangle
110/101/011 et les paires P10 en couche2, avec les masses de CH.2.

**Théorème CU38.** Aucun point-selle GLOBAL du problème canonique complet
avec huit catégories positives ne peut appartenir à cette branche,
quelles que soient les tailles entières et les deux signes de s. Par PB,
aucun optimum global IG des vraies classes correspondantes n'appartient
à cette branche.

La preuve porte sur un domaine plus grand que les classes CP : certains
profils entiers formels de ce domaine n'ont pas de classe q IG établie.
L'extension du domaine renforce l'exclusion ; elle n'affirme pas leur
réalisation opérationnelle. Ni les autres supports durs, ni u≠z, ni les
catégories absentes ne sont exclus par cet énoncé. Un complément des
marques ne conserve pas automatiquement le support doux spécifié.

## CU38.2 — Deux conditions nécessaires incompatibles

Écrire X=x,λ=z/x∈(0,1) et aλ=(1,1−λ²,λ,λ,1). Les formes de CH.4 sont

    A(λ)=aλᵀM(0,0,0)aλ, B(λ)=b5ᵀaλ,
    C(λ)=2B′(λ)A(λ)−B(λ)A′(λ).

Au point-selle, A>0,B>0,X=B/A et C=0. Les degrés de A,B,C sont au plus
4,2,4 ; le terme de degré 5 de C s'annule exactement.

Les bornes universelles [CO.2](global_contrast_order.md) et
[ST.2](singleton_stationarity_bounds.md), appliquées aux catégories
présentes, donnent

    X≤1/2, λX≥1/2−λX−cX(1−λ)/(3l).

Poser

    D(λ)=2λ+c(1−λ)/(3l), Q(λ)=2D(λ)B(λ)−A(λ).

Ces bornes imposent 2B≤A≤2DB, donc Q≥0 et D≥1. La dernière condition
équivaut à λ≥m/(4l+r). La borne de λ seule ne suffit pas ; la preuve
utilise bien Q≥0. La borne ST.1 sur w donnerait une condition supplémentaire,
mais elle n'est pas nécessaire ci-dessous.

L'obstruction certifiée est

    J(λ)=λC(λ)−2B(λ)(1−λ)²Q(λ).

Si C=0,Q≥0,B>0, alors J≤0. On démontre au contraire J>0 sur le domaine
nécessaire de CH pour toutes les tailles suffisamment grandes. Les petites
tailles sont exclues directement par C>0.

## CU38.3 — Couverture exacte des grandes tailles

La faisabilité des masses CH.2 impose

    1≤μ1≤2, 5/3≤μ2≤2, α+ρS≥1.

En effet, les lignes dures demandent 0≤v1≤1 avec
v1=3μ1−3−θ ; les lignes douces demandent 0≤v2≤1 avec v2=3μ2−5.
La nonnégativité du cube dur impose 0≤θ≤2αS<2. On obtient μ1≥1 et μ1<2 ;
le domaine fermé μ1≤2 utilisé dans le certificat l'élargit.

Poser d=1−g. Les contraintes de moyennes utilisées sont exactement

    f≤2d, d≤2f, 2d−f≤1/3, 2f−d≤1.

L'intégralité et la positivité des populations donnent

    f≥K/(3l)=f0, d≥K/(3r)=d0,
    K=5 si s=+1, K=4 si s=−1.

Pour s=+1, a≥2 et b≤r−2 ; pour s=−1, a≥1 et b≤r−1. On n'utilise ni
la contrainte supplémentaire α+ρS≥1, ni les autres coupes dues à θ.

Pour n=min(l,r)≥15, écrire (l,r)=n(1+T,1) ou n(1,1+T),T∈[0,1].
Les hypothèses c,h>0 donnent T<1 ; inclure T=1 élargit le domaine.
Comme 1/2≤f0/d0≤2 et f0,d0≤1/9, l'intersection des six demi-plans
ci-dessus est l'hexagone de sommets ordonnés

    V0=(f0,d0), V1=(2d0,d0), V2=(2/3,1/3),
    V3=(7/9,5/9), V4=(1/9,2/9), V5=(f0,2f0).

Les quatre triangles (V0,V1,V2),(V0,V2,V3),(V0,V3,V4),(V0,V4,V5)
couvrent cet hexagone, y compris les dégénérescences sur ses bords.
Dans chaque triangle,

    (f,d)=V0+u(Vj−V0)+v(Vj+1−V0), u,v≥0,u+v≤1.

Enfin poser

    λ=(l+r+3l Z)/(4l+r), Z∈[0,1), n=15+Nsize, Nsize≥0.

Le domaine nécessaire de CH est ainsi couvert par seize cartes : deux
signes, deux orientations des tailles et quatre triangles. Ce domaine
continue bien au-delà des seuls profils entiers et des classes CP.

## CU38.4 — Normalisation et identité indépendantes

Écrire l=nL,r=nR avec (L,R)=(1+T,1) ou (1,1+T), et poser

    H=18(1+T)n, Nnorm=9(L+R)L²R², k=H²/n.

H est un dénominateur commun des coordonnées des sommets ci-dessus.
Le constructeur calcule exactement

    aa=Nnorm k A, bb=k B,
    Cscript=2bb′aa−bb aa′=Nnorm k² C,
    Qscript=3L Nnorm k Q,
    Jscript=3LλCscript−2bb(1−λ)²Qscript
           =3L Nnorm k² J.

Ces facteurs sont strictement positifs sur les cartes. La substitution
de λ multiplie Jscript par (4L+R)^8, le degré maximal de Jscript étant 8.
Le polynôme final P certifié est donc

    P=(4L+R)^8 3L Nnorm k² J.

Le constructeur développe A à partir des normes et produits de paires.
Le checker ne l'importe pas : il reconstruit directement 3G−ΣBe se²,
les deux projections de jauges et de type, puis B=δ·aλ, depuis les quinze
orbites de CH.2 à θ=η=κ=0. Il vérifie symboliquement les marges de chaque
catégorie dans CHAQUE couche sur chacune des seize cartes. Il retrouve
exactement le même P par développement inverse du certificat.

## CU38.5 — Positivité stricte, y compris sur les bords utiles

Après n=15+Nsize, P est développé en puissances ordinaires de Nsize,
base de Bernstein en T, base de Bernstein triangulaire de degré 4 en u,v,
et base de Bernstein de degré 8 en Z. Les degrés sont

    (4,18,4,8) pour (L,R)=(1+T,1),
    (4,17,4,8) pour (L,R)=(1,1+T).

Les 199 800 coefficients sont non négatifs : 189 676 sont positifs et 10 124
sont nuls. Le checker effectue les trois développements inverses séparés
et compare tous les coefficients rationnels au polynôme reconstruit
indépendamment. Aucune interpolation ni grille numérique ne fonde cette
identité.

Dans chaque carte, TOUS les coefficients de la tranche puissance
Nsize^0 et indice Bernstein Z=0 sont strictement positifs, quels que soient
les indices en T et dans le triangle. Les bases en T et dans le triangle
sont non négatives et chacune somme à 1 ; B0,8(Z)=(1−Z)^8>0 pour Z<1.
Cette tranche seule est donc strictement positive. Toutes les autres
contributions sont non négatives. Ainsi P>0 et J>0, même à n=15,
T=0/1, aux sommets et arêtes du triangle et à Z=0.

Z=1 correspond à λ=1, exclu par x>z. Il n'est pas nécessaire de
revendiquer une positivité stricte à cette extrémité. La contradiction
avec CU38.2 exclut tous les grands profils de la branche.

## CU38.6 — Complément entier fini

Si min(l,r)<15, c,h>0 impose max(l,r)<2min(l,r)≤28 ; l,r sont donc
entiers dans [1,27]. Les entiers a,b satisfont 1≤a<l,1≤b<r ; les autres
quatre populations filtrent exactement les deux signes.

Les 44 616 profils à huit populations positives sont tous énumérés. Le
critère fermé exact de faisabilité du support CH est

    α+ρS≥1, 5/3≤μ2≤2,
    max(0,2ρ+2αS−2,3μ1−4)≤min(2ρ,2αS,3μ1−3).

Il en reste 2 983. Pour CH, les masses de cube donnent l'intervalle en θ ;
les paires imposent v1,v2∈[0,1], ce qui donne exactement ce critère.
Tous les autres profils sont infaisables sur le support spécifié.

Pour chacun des 2 983 profils, les CINQ coefficients de Bernstein de degré 4
de C sont strictement positifs, soit 14 915 coefficients. Le checker
reconstruit indépendamment C depuis les quinze orbites et contrôle
l'annulation exacte des termes hors quartique. Il retrouve la liste
complète des paramètres par sa propre énumération. Ainsi C>0 sur [0,1]
pour tous ces profils, excluant C=0. Il s'agit d'un complément entier
fini exhaustif, et non d'une grille continue en f,g.

## CU38.7 — Échecs conservés, reproduction et limites

Les premiers diagnostics bornés n'étaient pas des preuves. Une première
normalisation symbolique contenait a−b−s=lf−rg−s au lieu de
lf−rg−s/3 ; une comparaison exacte l'a rejetée avant certification.
L'échec et ses valeurs sont archivés dans symbolic_identity_failure.json.
Le signe C>0 sur le domaine formel élargi est lui-même faux : certains
grands profils entiers formels ont deux racines de C dans(0,1). Les
réalisations CP de ces profils ne sont pas établies ; les masses aux
milieux des boîtes de racines restent des diagnostics, jamais des
certificats globaux. Ces échecs motivent l'usage de la condition ST pleine.

Le certificat final est certificate.json.gz : JSON exact comprimé par
la bibliothèque standard, sans solveur externe. Le checker indépendant
rejette 26 mutations touchant domaine, tailles, signes, normalisation,
bases, coefficients, identités et complément fini. Le constructeur et
le checker utilisent uniquement Python standard et Fraction.

Reproduction séquentielle depuis la racine :

```sh
python3 -B experiments/round38_central/reproduce.py
```

Le constructeur est régénéré dans un répertoire temporaire et son
certificat comparé octet par octet ; le checker indépendant est ensuite
rejoué intégralement avec les mutations. Le manifeste inclut sources,
certificat, vérification, échecs et prémisses analytiques historiques.

CU38 exclut une branche précise et entière. Il ne prouve pas la
localisation universelle du support ni la rationalité centrale générale,
ne construit aucun optimum irrationnel et n'établit aucune nouveauté
historique ou importance externe.
