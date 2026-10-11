# Bornes conditionnelles des deux paires douces

Statut : dérivation analytique indépendante, contre-revue root favorable.
Aucune classification générale des optima ou nouveauté historique annoncée.

## Contrat et hypothèses

Conserver IG/CP/PB : un encodeur/transducteur commun aux préparations et
politiques adaptatives, action avant observation, label initial seulement,
m états persistants, horloge externe et aucune graine persistante extérieure
gratuite. Fixer m,T=3,r et une classe CP avant la limite de taille.
Les couplages sont limites, à marges séparées par couche, pas des noyaux à
taille finie.

On est dans la branche1000 strictement dure : l=m−r,c=2l−r>0,h=2r−l>0,
huit populations positives, potentiel brut A=(0,X,y,y+z),S=(0,u,0,w),
0<z,u<X. La couche dure a les cubes100,010,001,011 et exactement une paire
de lignes utilisable, avec l'autre ligne déterminée par SP51. Les deux paires
douces sont12/L0 et01/L1. Leur exposition simultanée impose u=z=aX,
0<a<1. Les masses nulles sont admises dans tous les arguments ci-dessous.

CO.1 utilise ΔR=R1−R0, somme des AUTRES potentiels conditionnelle à la
marque ; elle donne2g=1+Σ_j slope_j ΔR_j. CO.2 donne X≤1/2,w≤1/2.
Ces propriétés exigent un point-selle énergétique global, pas la seule
exposition de transport. Les deux catégories du mode/type considéré sont
positives, donc les moyennes conditionnelles sont définies.

## 1. Borne a≥1/2, y compris pour les neuf supports purs ligne

Pour S bas, les compagnons A durs ont valeurs y+X,y+z,y,y+z ; leur étendue
est X et ΔR_hard≥−X. Dans les lignes douces, la somme des compagnons vaut
2y+nz. Conditionnellement à S non marqué, n∈{1,2} ; conditionnellement à
S marqué, n∈{0,1}. Par conséquent

    R0,soft∈[2y+z,2y+2z], R1,soft∈[2y,2y+z],
    ΔR_soft≥−2z.

La pente dure S bas est f=2c/(3l), la douce1−f=h/(3l), avec0<f<1.
CO.1 implique

    2aX≥1−fX−2(1−f)aX,
    2a(2−f)≥1/X−f≥2−f.

Comme2−f>0, a≥1/2. Cette borne vaut pour les sept doubles liaisons et
pour les neuf supports purs ligne, dès que les deux paires indiquées sont
les seuls supports doux de S bas et que u=z. Elle n'exige ni fibre cube
complète ni masse positive sur chacune des quatre colonnes de lignes.

## 2. Exclusion analytique des trois doubles liaisons58,59,167

Les numéros sont les source_index du catalogue SC51 gelé. Toutes les
colonnes des circuits considérés doivent être tendues pour invoquer SP51 ;
ensuite, l'exclusion ci-dessous admet que leurs masses s'annulent.

| Carte | Paire dure | Fibre douce | t=w/X |
|---|---|---|---|
|58,59|(0,0)|(0,1)|a(1−a)|
|167|(1,0),t<1|(1,1)|a(1−a)|

Dans la couche dure, S haut a des compagnons de somme nX. Pour58/59,
SP51 donne les lignes00,10,01, donc n∈{0,1}. Pour167, t=a(1−a)<1
et SP51 donne les lignes10,20,11, donc n∈{1,2}. Chaque étendue vaut X.

Dans la couche douce, S haut apparaît seulement dans les cubes. La somme
des compagnons vaut y+Iz+JX. Les cellules exactes de CK51 donnent

| Carte | Valeurs des compagnons, sans répétitions | Intervalle |
|---|---|---|
|58,59|y,y+z,y+X|[y,y+X]|
|167|y+z,y+X,y+z+X|[y+z,y+z+X]|

L'étendue vaut X, car0<z<X. Dans les deux couches, ΔR≥−X. Les pentes
S haut sont c/(3r) et2h/(3r), dont la somme vaut1 puisque c+2h=3r.
Ainsi CO.1 impose

    2w≥1−X, donc t=w/X≥(1/X−1)/2≥1/2.

Or t=a(1−a)≤1/4 : contradiction. Les trois cartes sont donc exclues
uniformément pour les deux signes, sans réalisation CP supplémentaire ni
inversion de matrice, et avec masses nulles admises. Pour167, les autres
ordres de t conservés par la sur-couverture SC51 ne réalisent pas la courbe
t=a(1−a) ; ils ne constituent pas des exceptions.

## 3. Renforcement pour196/197 : t=1+a(1−a)

Pour ces deux cartes, la courbe SP51 donne t=1+a−a²>1. La borne w≤1/2
implique X≤1/(2t). Reprendre l'inégalité de la section1 donne

    2a(2−f)≥1/X−f≥2t−f,
    2a²+2a−2+f(1−2a)≥0.                         (D64)

La section1 donne a≥1/2. Le cas a=1/2 rend le membre gauche négatif,
donc a>1/2 ; comme f>0, on en déduit2a²+2a−2>0. Ainsi

    a>(√5−1)/2>8/13>3/5.

Les comparaisons rationnelles se vérifient sans approximation : le
polynôme2a²+2a−2 est strictement croissant pour a>0 et vaut−2/169
en8/13,−2/25 en3/5. Pour un certificat sur un domaine fermé, remplacer
l'intervalle a∈(0,1) par[8/13,1] est donc une relaxation nécessaire sûre.
Ce renforcement n'exclut pas à lui seul196/197 et ne remplace pas la
stationnarité tangentielle de ces cartes.

## 4. Stationnarité tangentielle et certificats indépendants

Poser α=a0/l,ρ=b0/r,p=1/l,q=1/r,s∈{−1,+1},
αS=α−sp,ρS=ρ+sq. Attention : a0 est le nombre entier de marqués A bas,
tandis que a=z/X est le contraste normalisé. Les populations sont

    (l−a0,a0,r−b0,b0,l−a0+s,a0−s,r−b0−s,b0+s).

Les marges normalisées dures sont(2,1,4α,2ρ,ρS,2αS), les douces
(2,1,2α,2ρS,αS,4ρ), dans les ordres de colonnes explicités dans check.py.
La positivité entière des huit populations donne les bornes fermées
nécessaires utilisées par le domaine ; l>r/2,r>l/2 donnent c,h>0.

Sur chacune des quatre courbes de la section2/du tableau d'inventaire,
écrire V=(1,y/X,a,a,t). Le contrôle reconstruit la matrice catégorielle M
avant restriction, les masses particulières par RREF et les trois directions
de couplage. Il vérifie symboliquement que VᵀDV=0 identiquement en a pour
chacune des directions D. Définir

    A=9pq(p+q)VᵀMV, B=3pq b5ᵀV,
    G=2B' A−B A', où ' est la dérivée en a.

À un point-selle global, M(XV)=b5. Les directions libres disparaissent à
la fois de A et de A' puisque VᵀDV est identiquement nul sur la courbe.
La stationnarité projetée donne donc

    X A=3(p+q)B, X A'=6(p+q)B', donc G=0.

Cette conséquence n'inverse aucune matrice et ne divise ni par A ni par B.
Elle vaut aussi pour un couplage singulier estimable et sur les frontières
de masses. Il faut toutefois conserver les égalités de circuits définissant
la courbe : retirer une colonne non tendue n'autorise pas leur réutilisation.

Le vérificateur indépendant check.py reconstruit A/B/G/V pour les14 cas
signés et confirme coefficient par coefficient le modèle root. Il élimine
les masses hard/soft à partir de ses propres solutions et vérifie les
domaines convexes par tous leurs sommets et leurs chaînes de bord orientées.
Sur a∈[1/2,1], les résultats suivants sont exacts :

| Carte, signe | Simplexes de profils | Conclusion |
|---|---:|---|
|116,−|41|G>0 pour les profils physiques et a<1|
|116,+|5|idem|
|117,−|2|idem|
|117,+|19|idem|
|196,+|5|idem|
|197,+|8|idem|
|197,−|segment|p=q=0 dans tout le domaine, aucun profil physique|

Pour les80 simplexes, la base Bernstein a degré7 sur le profil4D et degré4
en τ=2a−1. Les132000 coefficients sont non négatifs, dont103276 strictement
positifs. Une substitution affine indépendante et la transformation inverse
par différences finies reconstruisent les polynômes de puissance exactement.
Les2480 faces non vides des simplexes sont contrôlées : chaque face possède
un coefficient positif d'indice τ=0 dont le support barycentrique est contenu
dans la face, sauf184 faces où p,q,h ou c est identiquement nul. Ces dernières
ne contiennent aucun profil physique. Puisque τ<1, le terme Bernstein d'indice0
reste positif ; le certificat donne donc bien G>0, y compris en a=1/2 et sur
les frontières admissibles des masses. Les résultats chiffrés sont conservés
dans verification.json, avec les empreintes des coefficients.

En combinaison avec la section2, cela exclut13 des14 cartes signées des
sept doubles liaisons. **Le certificat64 laisse196− ouverte.** La clôture
supplémentaire65, fondée sur une masse dure non négative et deux distinctions
entières, est contre-vérifiée dans experiments/round65_analytic/ ; le point
négatif de la relaxation64 reste conservé dans errors.md. Il ne s'agit pas
d'une couverture générale H0/H1 : les familles mixtes, pures ligne et sans
circuit ont des obligations distinctes. Contre-revue root de cette preuve :
favorable, avant gel du présent dossier.
