# Boucle treize — couches adjacentes, incidences régulières et relaxation tensorielle

10 octobre 2026. Départ vérifié au commit `1c3a625` ; README, STATE et
RESEARCH_QUESTION relus. Recherche primaire bornée. Aucun contact, publication
ou dépôt distant ; aucune priorité scientifique déduite d'une recherche
sans résultat couvrant.

## 1. Cible exacte et évolution de portée

La cible initiale est m=2, n=2q+1, T>=2, puis root l'étend à m quelconque.
Le contrat reste préparé : un même encodeur et un même simulateur couvrent
toutes les préparations et politiques adaptatives, l'action précède
l'observation, tous les états persistants sont comptés, le temps est
externe et aucune graine partagée extérieure ne persiste.

Le tenseur A de format m^T compte des labels dans les intersections des
partitions. Les cellules entières peuvent dépasser un. La norme est

    nu_T(A)=max sum_e A_e product_t x^(t)_(e_t),
            x^(t)>=0, ||x^(t)||_T=1.

Le succès robuste du calendrier est nu_T(A)^(-T). Le rayon H normalisé
du pont multipartite donne cette norme ; un rayon Z ou une matrice de
2-section ne répondent pas à ce problème.

Pour n=mq+r, q>=1, 0<r<m, poser l=m−r. Le candidat général étudié dans
la session utilise

    k=floor[T*r*(q+1)/n],
    b=T*r*(q+1)−k*n,  a=n−b,
    lambda=max_(z>0) [a*z^k+b*z^(k+1)]/[l+r*z^T].

Une couche j signifie qu'exactement j coordonnées appartiennent à la
classe des r états de degré q+1. Ce sont des couches de Hamming pour
m=2 ; pour m>2, le mot binaire décrit les classes de degrés, et non
les états individuels. La relaxation conserve les marges entières mais
autorise des cellules réelles. Le critère d'atteinte entière proposé est

    T*r divise k*a,   T*l divise (T−k)*a.

Il porte sur l'atteinte de cette relaxation, pas sur la valeur entière
dans toutes les classes où elle échoue. La séparation entre cellules
entières, marges entières et simple masse totale fixée reste essentielle.

## 2. Antécédent spectral couvrant pour T=2

Sonny Ben-Shimon, Idan Eisner et Shlomo Hoory, *A New Lower Bound on the
Spectral Radius of Graphs with Prescribed Average Degree*,
[arXiv:2607.17895v1](https://arxiv.org/pdf/2607.17895v1), juillet 2026.
L'audit approfondi antérieur est conservé dans `round8.md`. Revalidés ici :
§1.3 p.3, théorèmes 1.4–1.5 ; §3 pp.7–10 avec quotient, lemme 3.1 et
preuve du théorème 1.4 ; début du §4 ; §8 pp.23–24 et bibliographie.

Le domaine est explicitement celui de matrices symétriques non négatives
à sommes de lignes entières. Les auteurs déterminent le minimum, imposent
les deux degrés consécutifs à tous ses minimiseurs et caractérisent les
blocs d'égalité. Cela couvre la relaxation du laboratoire pour T=2 via
la dilation symétrique. Ces énoncés et leur conclusion ne sont pas formulés
pour des tenseurs d'ordre T>=3. La recherche ciblée n'a identifié aucune
extension tensorielle dans un autre texte primaire de ces auteurs.
Cette observation bornée ne prouve pas une absence générale.

### Vérification algébrique indépendante du raccord T=2

Noter L=lq et H=r(q+1), donc n=L+H. La formule de la session se réduit à :

| Condition | Couches et masses | Quotient matriciel obtenu | Divisibilité entière |
|---|---|---|---|
| H<L | k=0, a=L−H, b=2H | [[q−H/l,H/l],[q+1,0]] | l divise H |
| H>L | k=1, a=2L, b=H−L | [[0,q],[L/r,q+1−L/r]] | r divise L |
| H=L | k=1, a=n, b=0 | [[0,q],[q+1,0]] | automatique |

Le maximum du quotient scalaire est le rayon de la matrice affichée.
On retrouve les valeurs et critères de `round8.md`, y compris le changement
de classe de plus faible masse de degrés. Il n'y a donc aucun nouveau
théorème matriciel à revendiquer dans cette spécialisation.

## 3. Les deux couches adjacentes relèvent de l'ordre convexe connu

Cindy Courtois et Michel Denuit, *S-convex extremal distributions with
arbitrary discrete support*, Journal of Mathematical Inequalities 2(2),
197–214 (2008), [texte primaire](https://files.ele-math.com/articles/jmi-02-18.pdf),
[page éditeur](https://jmi.ele-math.com/02-18/S-convex-extremal-distributions-with-arbitrary-discrete-support).
Lus : définition de l'ordre convexe pp.198–200 ; proposition 3.1 et preuve
pour s=2 pp.202–203 ; proposition 4.2, formule (6) et preuve p.205.

Cette proposition donne exactement le minimum pour l'ordre convexe sur
une grille à moyenne prescrite : la masse porte sur les deux points
consécutifs encadrant la moyenne, avec probabilités déterminées par elle.
Appliquer la grille {0,…,T}, la moyenne T*r*(q+1)/n et la fonction
j↦z^j donne les masses a,b de la session. Cette concentration n'est donc
pas un nouveau principe extrémal. Le texte ne traite ni norme tensorielle,
ni marges par état, ni classification des égalités entières du laboratoire.

Le cas de moyenne entière se réduit à une seule couche. Pour z>1,
la stricte convexité rend la droite entre deux points consécutifs
strictement inférieure aux autres valeurs entières ; cela fournit la
condition de support nécessaire dans le raisonnement de la session.

## 4. Réalisation des incidences : cas classique de Gale–Ryser

H. J. Ryser, *Combinatorial Properties of Matrices of Zeros and Ones*,
Canadian Journal of Mathematics 9 (1957), 371–377,
[PDF primaire](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/4BE766CCFDF1704C196AA182C0C5EC88/S0008414X00044734a.pdf/combinatorial_properties_of_matrices_of_zeros_and_ones.pdf),
[DOI](https://doi.org/10.4153/CJM-1957-044-3).
Lus : majorisation, théorème 2.1 et preuve pp.372–374, application aux
sommes de lignes constantes p.374. La note du théorème signale la découverte
indépendante par Gale. Le
[texte de Gale](https://msp.org/pjm/1957/7-2/pjm-v7-n2-p04-p.pdf),
*A theorem on flows in networks* (1957), a aussi été consulté : remarque
d'intégralité p.1078 et traduction matricielle pp.1079–1080.

Une incidence N×T, chaque ligne de somme j et chaque colonne de somme
jN/T, est un cas direct du théorème de Ryser lorsque 0<=j<=T et T|jN.
Deux lignes identiques sont autorisées : cela donne bien un multihypergraphe
sans répétition de sommet à l'intérieur d'une arête, mais avec arêtes
parallèles possibles. Aucune condition de simplicité des arêtes n'est
requise. Ce lemme d'existence ne constitue pas une nouvelle théorie des designs.

### Construction explicite utilisée dans la session

Prendre N blocs consécutifs de j positions dans la suite 0,1,… modulo T :

    E_h={hj,hj+1,…,hj+j−1} modulo T, 0<=h<N.

Chaque bloc a j éléments distincts ; la concaténation comporte jN positions,
donc chaque résidu apparaît jN/T fois. Le cas j=0 utilise des blocs vides.
Pour m>2, distribuer ensuite cycliquement, dans chaque mode, les occurrences
hautes entre r états et les basses entre l états. Les divisibilités proposées
assurent des comptes entiers constants à ces deux étapes. Les multiplicités
restent des labels distincts dans le contrat opérationnel.

## 5. Voisin tensoriel : borne sur les degrés, sans minimum relâché exact

Liying Kang, Lele Liu et Erfang Shan, *Sharp lower bounds for the spectral
radius of uniform hypergraphs concerning degrees*, Electronic Journal of
Combinatorics 25(2), P2.1 (2018),
[PDF primaire](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v25i2p1/pdf).
Lus : définition d'adjacence p.4, théorème 2 p.2 et preuve entière pp.5–8.

La borne est la moyenne de puissance des degrés, d'exposant T/(T−1),
élevée à (T−1)/T. Pour un hypergraphe connexe d'ordre uniforme au moins
trois, son égalité exige la régularité. La preuve passe par un relèvement
multipartite puis Hölder. Elle ne minimise pas sur les tenseurs à marges
entières, ne donne pas les deux couches et n'établit pas les divisibilités
de la session. Une extension aux poids ou multiplicités ne doit pas être
supposée sans la vérifier ; elle ne fournirait de toute façon pas le
minimum exact proposé, dont les degrés sont q et q+1.

## 6. Vérifications mathématiques transmises à l'équipe

La preuve binaire `proofs/binary_horizon_relaxation.md` a été relue en
entier, sans défaut identifié : maximum scalaire et bords, contraction
stricte, tous les cas d'égalité non symétriques, suffisance par concavité,
divisibilité et fenêtres cycliques. Les exemples de non-unicité sont
corrects : T4,n3 donne deux minimiseurs réels de supports distincts ;
T6,n7 donne deux minimiseurs entiers de supports distincts. La formulation
ne revendique pas une orbite unique à horizon arbitraire.

Le critère binaire se simplifie en T|k(k+1)n, puisque
a=(k+1)n−T(q+1). Ce calcul explique les classes arithmétiques de la
preuve ; il ne calcule pas les minima entiers hors atteinte.

Pour m>2, une précision essentielle a été transmise. L'égalité dans la
contraction bistochastique conserve les deux niveaux du vecteur maximisant,
mais ne force pas les matrices à être l'identité. Après restriction aux
couches k,k+1, noter d_j,d_(j+1) les degrés d'un sommet dans ces couches.
La stationnarité impose

    sommet bas : lambda=z^k(d_k+z*d_(k+1)) >= d_k+d_(k+1),
    sommet haut : lambda*z^(T−k)=d_k+z*d_(k+1)
                   <= z*(d_k+d_(k+1)).

Avec q<lambda<q+1, les degrés entiers bas sont donc <=q et les hauts
>=q+1. Les sommes conservées dans chaque groupe forcent alors tous les
degrés à être q ou q+1, respectivement. Cela comble le passage entre
préservation des niveaux du vecteur et équilibre des marges originales.
La preuve générale et son statut de revue sont gérés dans le fichier
principal réservé à root ; ce présent audit ne les remplace pas.

## 7. Recherche bornée, accès et conclusion de portée

Requêtes principales : « minimum spectral radius multipartite hypergraphs
fixed degrees », « hypergraph prescribed average degree », « integer row
sums hypergraph », « binary symmetric tensor Hamming layers minimum »,
« convex order fixed mean adjacent integers », « regular uniform
multihypergraph existence », « Gale Ryser original paper », et recherche
sur les noms Ben-Shimon, Eisner, Hoory avec « hypergraph ».

Les quatre textes développés ci-dessus étaient accessibles. Le lien PDF
de Denuit–Lefèvre–Utev, *Stochastic Orderings of Convex/Concave-Type on an
Arbitrary Grid* (1999), a redirigé vers un résumé : son texte intégral
n'a pas été vérifié ni utilisé. Certaines captures d'images du PDF BSEH
ont échoué avec « Cache miss » ; le texte intégral extrait restait lisible,
et l'audit antérieur est conservé. Les autres pistes issues de titres,
résumés ou moteurs ne sont pas assimilées à des théorèmes audités.

Le cas T=2 est couvert par BSEH et doit lui être attribué. Le minimum de
l'ordre convexe et l'existence des incidences régulières sont également
connus. Aucun passage primaire couvrant l'extension précise T>=3 —
minimum tensoriel relâché, toutes ses égalités et atteinte entière — n'a
été identifié dans cette recherche. Il s'agit d'une frontière d'audit,
pas d'une preuve de nouveauté ni d'une annonce de percée majeure.
