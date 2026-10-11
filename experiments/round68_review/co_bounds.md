# CO avec l'échelle reconstruite

Statut : conséquences analytiques nécessaires, masses nulles admises.
Conserver le contrat et les notations d'elimination.md. CO.1 donne
2g=1+Σj slope_j ΔRj avec ΔRj=R1j−R0j. On ne suppose pas séparément
ΔRj≤0. Les huit catégories positives rendent chaque moyenne conditionnelle
définie, même sur une frontière de masses.

## Singleton bas

Les compagnons durs ont valeurs y+X,y+aX,y,y+aX ; leur étendue estX.
Les compagnons doux sont2y+naX : n∈{1,2} pour le nonmarqué,
n∈{0,1} pour le marqué, d'étendue au plus2aX. Ainsi

    ΔRhard≥−X, ΔRsoft≥−2aX,
    f=2(2q−p)/(3q), 1−f=(2p−q)/(3q),
    X[2a(2−f)+f]≥1.

Avec X=3SC/R etR>0, la dernière condition devient exactement

    Nlow=SC[4aS+2(2q−p)]−qR≥0.

En combinant avec X≤1/2 etw=tX≤1/2, on retrouve

    a≥1/2,
    3q t≤2aS+2q−p, donc t≤2a.

Ces bornes valent pour tous les22contextes.

## Singleton haut

Les fractions des deux couches valentβ1=(2q−p)/(3p) et
β2=2(2p−q)/(3p), avecβ1+β2=1. Les compagnons durs sontnX.
Leur étendue estX pour01/10,t<1 et11 ; elle est2X pour01/10,t>1.

Pour les cartes54/55, les compagnons cubes doux après soustraction de y
valent aX etX. DoncΔRsoft≥−(1−a)X et

    X[2t+1−β2 a]≥1,
    Nhigh=SC[6pt+3p−2a(2p−q)]−pR≥0.

Pour114, ils valent aX et(1+a)X. Pour115, ils valent aX,X,(1+a)X.
Leur étendue vautX dans les deux cas, doncΔRsoft≥−X. Ceci donne

    t<1 ou contexte11 :
      Nhigh=SC[6pt+3p]−pR≥0,
    t>1, contexte01/10 :
      Nhigh=SC[6pt+2S]−pR≥0.

Ce sont des minorations de différences conditionnelles par les étendues,
pas des valeurs exactes des différences. Elles conservent toute distribution
sur les sept colonnes. Pour11,t=1 est inclus dans la première formule.
Pour01/10,t=1 est déjà écarté par la condition de paire dure unique.

Les trois formules Nhigh etNlow concordent avec celles proposées parroot68.
Elles ne fournissent seules aucune contradiction ni égalité d'alignement.

## Moyennes exactes du singleton haut

Les trois masses cubes douces sont fixées par les marges ; les lignes
douces ne contiennent pas le singleton haut. Par conséquent sa différence
conditionnelle douce est indépendante deθ etφ. Écrire ΔRsoft/X=−D/E :

| Carte | D | E>0 |
|---|---|---|
|54|(1−a)α|1−ρS|
|55|(1−a)(1−α)|ρS|
|114|α|1−ρS|
|115|aρS+(1−a)(1−α)|ρS|

Par exemple, pour114 les cubes100 et110 sont nonmarqués en K et ont
compagnons aX et(1+a)X ; leurs masses sont2−2α−2ρS et2α. Le cube101
est marqué, de masse2ρS et de compagnon aX. Ainsi
R1−R0=−αX/(1−ρS). Les autres lignes du tableau suivent du même calcul.
Les facteurs y communs aux deux moyennes s'annulent.

Pour les lignes dures, P=ρS siLh=1 etP=1−ρS sinon, et n est l'autre
ligne du contexte. Avec ν de la reconstruction,

    ΔRhard/X=(2Lh−1)(ν−n−θ)/P.

Poser kh=−ΔRhard/X. Pour01/10,t>1, kh∈[1,2] ; sinon kh∈[0,1].
Les masses nulles aux extrémités conservent ces intervalles fermés. Si
kh∈[U,L], l'équation CO exacte donne

    X[2t+β1 U+β2 D/E]≤1≤X[2t+β1 L+β2 D/E].

Les deux numérateurs nécessaires sont

    lower=SC[(6pt+L(2q−p))E+2(2p−q)D]−pER≥0,
    upper=pER−SC[(6pt+U(2q−p))E+2(2p−q)D]≥0.

Pour vérifier directement le raccord avec les cinq équations, le covecteur
du contraste haut physique est ew+ρS*ey. Sa charge vaut
3pρS(1−ρS)>0, sa contraction avec dh vautH(Lh−ρS), et celle avec ds
est nulle. `conditional_co.py` vérifie aussi l'identité polynomiale complète
entre ce covecteur de M0V et les deux moyennes affichées. Ces bornes ne
reposent donc pas sur une attribution implicite de poids uniformes.

## Moyennes exactes du groupe A bas

De même, un A bas apparaît une fois dans chaque cube doux, avec marque J.
Ses compagnons ont valeurs y+IaX+KtX. Poser encore ΔRsoft/X=−D/E :

| Carte | D | E>0 |
|---|---|---|
|54|a(1−α)+tρS|1−α|
|55|aα+t(1−ρS)|α|
|114|tρS|1−α|
|115|t(1−ρS)+a(α+ρS−1)|α|

Les numérateurs sont non négatifs : notamment la carte115 impose
α+ρS−1≥0 par la masse cube011. L'ordre des compagnons dans le transport
optimal donneΔRhard≤0, par CO, `global_contrast_order.md`§2. Avec
f=2(2q−p)/(3q), on déduit

    X[2+(1−f)D/E]≤1,
    NAlow=qER−SC[6qE+(2p−q)D]≥0.

Le covecteur physique correspondant ex+αey a charge6qα(1−α)>0 et
annule ds ; `conditional_co.py` contrôle les moyennes et ces contractions.
Cette utilisation deΔRhard≤0 est conditionnée à l'optimalité du transport,
et pas seulement aux marges ou à la stationnarité d'un M arbitraire.

Pour54/55, D/E>a strictement, car t>0 et0<ρS<1. En combinant la borne
supérieure surX avec la borne du singleton bas, on obtient strictement

    2+(1−f)a < 1/X ≤2a(2−f)+f,
    a>(2−f)/(3−f)=2(p+q)/(2p+5q).

Le numérateur a(2p+5q)−2(p+q) est donc strictement positif à un candidat
global54/55. C'est un renforcement de a≥1/2, pas une équation t=a².
Il n'impose pas d'intégralité nouvelle et ne clôt aucune carte à lui seul.
