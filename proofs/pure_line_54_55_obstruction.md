# Obstruction uniforme des cartes54 et55 — PL68

Statut : preuve analytique et certificat rationnel. Les verdicts des deux
contrôles exacts et de la contre-revue sont consignés dans
reports/round68_review.md et reports/round68_validation.json.
Aucune formalisation compilée ni priorité historique.

## Énoncé et contrat

Sous IG/CP/PB, T=3, huit populations entières positives, hard strict1000
et exactement une paire dure utilisable, les cartes pures ligne SC51
**54 et55**, pour chacun des deux signes, ne peuvent réaliser un point-selle
énergétique global. Les sept colonnes douces de la carte considérée doivent
être tendues pour le même dual, notamment les quatre du circuit ligne.
Leurs masses peuvent s'annuler ; les matrices singulières sont admises.
Une colonne retirée qui cesse d'être tendue peut perdre le circuit : aucune
exclusion d'un sous-support incomplet n'est déduite par inclusion.

Conserver un même encodeur/transducteur pour toutes les préparations et
politiques adaptatives, action avant observation, m états persistants,
horloge externe, label de préparation initial seulement, aucune graine
persistante gratuite. Fixer m,T=3,r et la classe CP avant q_IG→∞.
Il s'agit de couplages limites ; aucun noyau optimal à taille finie n'est
annoncé. Poser l=m−r, c=2l−r>0, h=2r−l>0 et s∈{−1,+1}.

    α=a0/l, ρ=b0/r, p=1/l, q=1/r, S=p+q,
    αS=α−sp, ρS=ρ+sq.

Les huit populations sont
(l−a0,a0,r−b0,b0,l−a0+s,a0−s,r−b0−s,b0+s).
Le symbole q=1/r diffère de q_IG. Le potentiel brut est
A=(0,X,y,y+z), S_mode=(0,u,0,w), avec X>max(z,u)>0 et w>0.
Le circuit doux01,10,11,20 impose u=z=aX, 0<a<1. Poser t=w/X>0.

## Réduction au contexte dur01

La quadrique dure donne y/X=εh+Lh*t−a² et le prix commun normalisé
η=εh+Lh*t+a(1−a). Pour54/55, l'exposition faible donne t≤η≤1.
Les contextes avant CO sont donc00 avec t≤a(1−a), ou01 avec
t≤1−a+a²<1. Les contextes10 et11 ont η>1.

CO.1/CO.2 et les étendues des compagnons, déjà contre-vérifiées au
jalon66, imposent a≥1/2 et X,w≤1/2. Pour le singleton haut, les
compagnons durs dans00/01 ont étendue X et les doux étendue(1−a)X.
Avec β1=(2q−p)/(3p), β2=2(2p−q)/(3p), β1+β2=1, on obtient

    1≤X[2t+β1+β2(1−a)],
    t≥1/2+β2*a/2>1/2.

Le contexte00 demanderait t≤a(1−a)≤1/4 : contradiction. Il reste donc
seulement hard01, avec le domaine nécessaire élargi

    V=(1,t−a²,a,a,t), potentiel réduit=X V,
    1/2≤a<1, 1/2≤t≤1−a+a².                     (1)

Ce n'est pas l'équation t=a² d'alignement H0. Aucune égalité d'alignement
n'est utilisée dans la preuve.

## Les cinq équations et les quatorze signes

La reconstruction uniforme est détaillée et contre-vérifiée dans
experiments/round68_review/elimination.md, sur22contextes signés.
Pour54/55, les masses libres réelles sont θ=hard cube011 et φ=soft ligne20.
Poser Q=2−2ρ−2αS, ν=4α−Q, U=ν−(1−ρS), κ=3−2α−4ρ.
Les sept masses dures, cubes100,010,001,011 puis lignes01,11,10, sont

    Q+θ, 2ρ−θ, 2αS−θ, θ,
    ρS−U+θ, U−θ, 1−ρS.

Les trois cubes doux ont masses

    54 :010,100,101 ; 2α, 2−2α−2ρS, 2ρS,
    55 :010,011,101 ; 2−2ρS, −2+2α+2ρS, 2−2α.

Les lignes douces01,10,11,20 ont masses

    κ+φ, 1−αS−φ, αS−κ−φ, φ.

Ces formules satisfont les marges séparées de chaque couche. Les directions
de θ etφ sont respectivement(1,−1,−1,1,1,−1,0) et(0,0,0,1,−1,−1,1).

Normaliser Mhat=9pqS*M_physique, cvec=3pq*b5. La stationnarité complète
est X Mhat V=3S cvec. Écrire Mhat=M0+θ Dh+φ Ds et rvec=M0V. Avec
H=3S(2q−p)>0 et J=3S(2p−q)>0,

    Dh V=H(a²,−1,−a,−a,1),
    Ds V=J(0,0,−a,a,0).

Le covecteur Vt=(0,1,0,0,1) annule les deux directions. Il fournit

    C=cw+cy=p(1−ρS)(3ρ+sq)>0,
    R=rw+ry, XR=3SC, donc R>0 et X=3SC/R.

La positivité de C suit des populations : pour s=−1, ρ≥2q donne
3ρ−q≥5q ; pour s=+1 le facteur est positif immédiatement. Les équations
y etu−z fixent ensuite

    Nh=C*ry−cy*R, θ=Nh/(HC),
    Ns=R(cu−cz)−C(ru−rz), φ=Ns/(2aJC).

Tous les dénominateurs sont strictement positifs. Pour chaque masse
β0+dθ ouβ0+dφ, on obtient un numérateur nécessairement non négatif

    Ni=HC*β0+dNh, ou Ni=2aJC*β0+dNs.              (2)

Les quatorze signes sont conservés. Aucune masse n'est supposée strictement
positive. Les deux compatibilités restantes sont, avec A=VᵀM0V, B=cvecᵀV,

    radial=R B−C A=0,
    angular=R Ba−C Aa/2=0.                       (3)

Les identités vectorielles de la note d'élimination établissent ces deux
compatibilités directement, sans division parA,B ni déterminant. Ni une
matrice inversible ni une stricte convexité n'est nécessaire.

## Certificat rationnel et couverture

Pour chacun des66simplexes du domaine de profils, certificate.json donne
ε∈{−1,+1}, un rationnel k libre et des rationnels di≥0 tels que

    P=ε*angular+k*radial−Σ di Ni>0.               (4)

Au candidat supposé, (2),(3) imposent P≤0 : contradiction. Les fichiers
conservent21sources non négatives, incluant R, les deux bornes d'échelle,
deux bornes CO simples et deux bornes CO conditionnelles exactes. Dans
ces66témoins, les sept multiplicateurs après les14masses sont **tous nuls**.
La contradiction utilise donc seulement les masses et (1),(3).

Les domaines fermés de profils sont les projections exactes des marges
non négatives, augmentées de p,q,2p−q,2q−p≥0 et des huit contraintes
nécessaires de populations positives entières. Ils sur-couvrent le domaine
physique. Leurs triangulations comptent54−:40,54+:5,55−:1,55+:20cellules.
L'audit géométrique indépendant vérifie tous les sommets et facettes et les
chaînes orientées des simplexes ; une comparaison de listes ne suffit pas.

Toutes les sources sont affines en t. Substituer

    a=(1+τ)/2, 0≤τ<1,
    t=1/2+(1/2−a+a²)v, 0≤v≤1.                   (5)

L'intervalle est non vide, puisque1/2−a+a²≥1/4. Aucun dénominateur
variable n'est introduit. Sur chaque simplexe, P devient un polynôme de
degré profil≤7, degréτ≤4, degrév≤1. Tous ses coefficients Bernstein sont
non négatifs. Sur toute face de profil physiquement possible, à chacun des
deux endpoints v=0,1, un coefficient positif d'indiceτ=0 a son support
barycentrique contenu dans cette face. Son facteur(1−τ)^4 reste strictement
positif pourτ<1 ; par affinité en v, P est strictement positif dans tout (1).

Le contrôle racine donne217800positions de coefficients,174063positifs
et268faces sans ancrage. Chacune de ces faces a p,q,2p−q ou2q−p
identiquement nul et ne contient aucun profil physique. Il n'y a **aucune**
exception par non-intégralité ou congruence CP dans ce lot. Les masses nulles
sur les autres frontières sont incluses.

## Vérification, découvertes complémentaires et limites

Root différentie l'énergie scalaire catégorielle ; la contre-revue reconstruit
séparément la matrice et les solutions affines des marges. Les22contextes
concordent coefficient par coefficient. Le checker racine contrôle les66
témoins et rejette quatre mutations de signe, couverture ou contrat. Le
second checker reconstruit transformations affines et coefficients Bernstein
par une route combinatoire distincte, sans solveur ni routine de découverte.
Ses verdicts, empreintes et commandes sont conservés dans son dossier
distinct, puis intégrés au gel et au rejeu scientifique du jalon.

Le lot apporte aussi les moyennes conditionnelles douces exactes de Shigh
etAlow pour54/55/114/115, avec raccord aux équations complètes. Ce sont des
contraintes nécessaires analytiques. Les pilotes hard10,t>1 pour114± et115+
ne trouvent toujours pas de certificat constant-multiplicateur ; cet échec
borné ne prouve ni existence ni impossibilité. Les couvertures diagnostiques
des autres contextes sont conservées et ne sont pas promues en exclusions
uniformes de114/115.

Après cette obstruction54/55, restent114 et115 pures ligne,42mixtes et
158sans circuit, ainsi que le raccord global et les populations absentes.
H0∪H1 demeure ouvert, la borne universelle32 et le degré maximal certifié6
sont inchangés. Aucune percée majeure extérieure, priorité historique ou
formalisation compilée n'est établie. L'appel Claude68 n'a pas démarré :
le contrôle automatique exige un accord précis sur le prompt préparé.
