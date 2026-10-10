# Dimension générale : équilibrage contractant et atteinte entière du quotient

10 octobre 2026. Soit

`M(n,m)=min{||A||_2 : A dans Z_+^(m x m), somme A_ij=n}`,

pour n,m entiers positifs. La réussite robuste à deux émissions, avec
un encodeur commun compté et sans graine commune persistante gratuite,
est `M(n,m)^(-2)` ; voir `robust_two_round_spectrum.md`.

**Statut bibliographique.** La borne globale qui suit est déjà couverte
par Ben-Shimon–Eisner–Hoory, *A New Lower Bound on the Spectral Radius of
Graphs with Prescribed Average Degree*, juillet 2026,
[arXiv:2607.17895v1](https://arxiv.org/pdf/2607.17895v1), théorèmes 1.4–1.5,
page 3. Ces théorèmes portent sur des matrices symétriques non négatives
à sommes de lignes entières, classe contenant `[[0,A],[A^t,0]]`.
Ils donnent aussi les cas d'égalité utilisés à la section 4. La preuve
élémentaire autonome ci-dessous et les constructions bipartites explicitent
l'application au laboratoire ; elles ne constituent pas une revendication
de nouvelle borne spectrale. Le relâché admet des entrées réelles.

## 1. Équilibrage des marges sans augmenter la norme

Écrire `n=mq+r`, `0<=r<m`. Le vecteur équilibré b possède r entrées
q+1 et m-r entrées q, dans cet ordre.

**Lemme.** Pour toute matrice réelle non négative A dont les sommes de
lignes et de colonnes sont entières et dont la somme totale vaut n,
il existe des matrices bistochastiques D,E telles que

`A'=DAE`, `A'1=b`, `(A')^t1=b`, `||A'||_2<=||A||_2`.         (DGE.1)

Les entrées de A' ne sont pas nécessairement entières.

**Preuve élémentaire.** Si deux sommes de lignes entières a,c vérifient
a>=c+2, prendre `alpha=1/(a-c)` et mélanger ces deux lignes par le bloc

```text
K = [ 1-alpha   alpha   ]
    [ alpha     1-alpha ].
```

Les nouvelles sommes valent a-1 et c+1. K est bistochastique ; ses
valeurs propres sont 1 et 1-2alpha, donc sa norme est 1. La multiplication
à gauche par ce bloc, complété par l'identité, n'augmente pas la norme de
A. Elle conserve toutes les sommes de colonnes. La somme des carrés des
sommes de lignes décroît de `2(a-c-1)>=2`. L'itération finit donc avec
des sommes de lignes différant d'au plus un, qui sont exactement b à
permutation près. Permuter les lignes pour obtenir l'ordre choisi.

Appliquer ensuite la même procédure aux colonnes, par multiplication
à droite. Leurs sommes sont encore les entiers initiaux, puisque tous
les mélanges de lignes étaient bistochastiques. Ces opérations conservent
le vecteur des sommes de lignes déjà équilibré. Des permutations finales
de colonnes donnent le même ordre b. Les produits D,E des opérations
sont bistochastiques et contractants pour la norme euclidienne. □

Ce lemme est une réduction pour une borne inférieure. Il ne construit
pas en général une matrice ENTIÈRE équilibrée aussi bonne que A, et ne
prouve donc pas à lui seul que tout optimum entier a des marges équilibrées.

## 2. Borne globale explicite

Les cas simples sont `M(n,m)=1` pour `1<=n<=m`, et `M(mq,m)=q` pour
q>=1. Supposons désormais `q>=1`, `0<r<m`, et poser

`s=m-r`, `H=q+1`, `L=q`, `a_*=max(0,H-sL/r)`.

Définir

```text
Q(a) = [ a                   sqrt(r/s)(H-a) ]
       [ sqrt(r/s)(H-a)      L-(r/s)(H-a)   ],
```

et `Lambda=lambda_max Q(a_*)`. Alors, SANS hypothèse sur les marges de A,

`M(n,m)>=Lambda`.                                          (DGE.2)

**Preuve.** Appliquer (DGE.1), puis symétriser
`B=(A'+(A')^t)/2`. B garde les deux marges b et sa norme n'augmente pas.
Comprimer B sur les indicatrices normalisées des r indices hauts et des
s indices bas. Si a est la somme moyenne par ligne du bloc haut–haut,
le quotient symétrique est Q(a). La non-négativité des blocs impose
a>=a_*. La différence

`Q(a)-Q(a_*)=(a-a_*) w w^t`, `w=(1,-sqrt(r/s))`,

est positive semi-définie. Le principe de Rayleigh donne successivement
`||A||_2>=||A'||_2>=||B||_2>=lambda_max Q(a)>=Lambda`. □

Deux expressions évitent toute ambiguïté sur la branche :

* Si `rH<=sL`, poser `beta=rH/s`. Alors
  `Lambda=(L-beta+sqrt((L-beta)^2+4H beta))/2`.
* Si `rH>=sL`, poser `gamma=sL/r`. Alors
  `Lambda=(H-gamma+sqrt((H-gamma)^2+4L gamma))/2`.

Lorsque rH=sL, les deux donnent `Lambda=sqrt(HL)`.

L'équilibrage rend inutile une exclusion préalable par la variance pour
cette borne. La variance demeure utile lorsque l'intégralité empêche
d'atteindre Lambda et qu'il faut analyser l'écart strict.

## 3. Réalisations entières : conditions suffisantes autonomes

La borne (DGE.2) est atteinte dans chacun des cas suivants :

`rH<=sL` et `s divise rH`,                                  (DGE.3a)

ou

`rH>=sL` et `r divise sL`.                                  (DGE.3b)

**Preuve constructive.** Dans la première branche, beta=rH/s est un
entier entre 1 et L. Choisir une matrice entière non négative R de taille
r×s dont les lignes somment à H et les colonnes à beta. Elle existe
puisque les masses totales coïncident : on peut remplir successivement
chaque case avec le minimum des masses de sa ligne et de sa colonne
restant à distribuer. Poser

```text
A = [ 0        R               ].
    [ R^t      (L-beta) I_s     ]
```

Ses marges sont b. Chaque ligne d'un groupe a les mêmes sommes vers les
deux groupes, et son quotient est Q(a_*), à normalisation des groupes
près. Un vecteur propre positif du quotient se relève en un vecteur
propre strictement positif de A. Si Av=Lambda v avec v>0, la similarité
par diag(v) donne une matrice non négative de sommes de lignes Lambda,
donc de rayon spectral Lambda. Comme A est symétrique non négative,
sa norme vaut Lambda.

Dans la seconde branche, gamma=sL/r est un entier entre 1 et H. Choisir
R de taille r×s à sommes de lignes gamma et sommes de colonnes L, puis
poser

```text
A = [ (H-gamma) I_r    R   ].
    [ R^t              0   ]
```

Le même argument donne sa norme Lambda. Les multiplicités sont permises ;
aucune condition de réalisation par un graphe simple n'est ajoutée. □

## 4. Nécessité et tous les cas d'égalité : dépendance primaire explicite

Les conditions (DGE.3a)–(DGE.3b) sont aussi NÉCESSAIRES pour atteindre
Lambda. Cette assertion et la description exhaustive ci-dessous utilisent
les cas d'égalité des théorèmes 1.4–1.5 de Ben-Shimon–Eisner–Hoory cités
en ouverture, appliqués au relèvement symétrique

`G_A=[[0,A],[A^t,0]]`, de rayon spectral `||A||_2`.

Voici le transfert, pour distinguer clairement ce qui vient de la source
et ce que demandent les contraintes bipartites de notre modèle.

Le théorème 1.5 impose, en cas d'égalité avec le minimum du relâché,
des degrés q ou q+1 pour TOUS les 2m sommets. Comme chacune des deux
parties a masse n, chaque partie possède exactement r sommets hauts
et s sommets bas. Après permutations indépendantes, A a donc les deux
marges b.

Si rH<=sL, le théorème 1.4 impose l'absence d'arêtes entre sommets hauts
et un degré interne constant chez les sommets bas. Les degrés croisés
de chaque sommet bas valent nécessairement beta=rH/s, qui doit être
entier. Toutes les matrices d'égalité sont exactement

```text
A = [ 0   X ]
    [ Y   Z ],
```

où X est r×s, Y est s×r et Z est s×s, à entrées entières non négatives,
avec les marges suivantes :

* X : sommes de lignes H, sommes de colonnes beta ;
* Y : sommes de lignes beta, sommes de colonnes H ;
* Z : sommes de lignes ET colonnes L-beta.

Si rH>=sL, les sommets bas n'ont aucune arête entre eux et les sommets
hauts ont degré interne constant. Le degré croisé de chaque sommet
haut vaut gamma=sL/r, nécessairement entier. Toutes les matrices
d'égalité sont exactement

```text
A = [ Z   X ]
    [ Y   0 ],
```

où X est r×s, Y est s×r et Z est r×r, avec :

* X : sommes de lignes gamma, sommes de colonnes L ;
* Y : sommes de lignes L, sommes de colonnes gamma ;
* Z : sommes de lignes ET colonnes H-gamma.

Dans les deux descriptions, X et Y ne sont pas tenus d'être transposés.
La réciproque suit directement du quotient équitable du relèvement G_A :
son vecteur propre positif constant par groupe donne le rayon Lambda,
par la même similarité diagonale que dans la section 3. La connexité
n'est pas nécessaire.

Ainsi, si la divisibilité de la branche applicable échoue, la finitude
de l'ensemble des matrices entières donne `M(n,m)>Lambda`. Le résultat
ne quantifie pas cet écart et ne décrit pas les minimiseurs au-dessus
du relâché. En particulier, il ne résout pas la conjecture générale
d'équilibre des marges pour les cas où le relâché n'est pas atteignable.

## 5. Reste égal à la moitié de la dimension : aucune restriction de taille

Pour tout m pair positif, m>=2, et tout q>=1,

`M(mq+m/2,m)=(1+sqrt(1+4q^2))/2`.                           (DGE.4)

En effet r=s=m/2, gamma=q et H-gamma=1. La construction explicite

```text
A = [ I_(m/2)     q I_(m/2) ]
    [ q I_(m/2)   0         ]
```

est une somme directe, après permutation, de copies de
`[[1,q],[q,0]]`. Elle atteint la borne globale. Le succès robuste vaut

`s(mq+m/2,m,2)=4/(1+sqrt(1+4q^2))^2`.

La preuve initialement envisagée par la variance ne couvrait que
m<=16q. En effet, l'excès du carré candidat sur la moyenne minimale
des carrés des marges est

`delta=(sqrt(4q^2+1)-2q)/2=1/[2(sqrt(4q^2+1)+2q)]`,

tandis qu'une marge entière non équilibrée coûte au moins 2/m.
Cette limitation appartenait à cette méthode de preuve, pas au théorème.
Pour q=1, la même valeur est déjà celle de la construction par chemins
de trois arêtes de `robust_two_round_spectrum.md`.

## 6. Liens avec les cas précédents et limites du jalon

Pour m=3, la divisibilité de (DGE.3a) est q impair dans le cas r=1 ;
celle de (DGE.3b) est q pair dans le cas r=2. On retrouve exactement
les deux familles quadratiques de `integer_matrix_extrema.md`.
Les deux autres parités exigent les arguments entiers supplémentaires
de ce fichier et ont des valeurs cubiques strictement supérieures.

Pour n=m²−1, on a q=m−1, r=m−1, s=1 et gamma=1. La seconde description
de la section 4, en plaçant le singleton bas en premier, devient
`A=[[0,1^t],[1,C]]`, avec C à marges m−1. C'est le résultat et tous
les cas d'égalité de `near_square_integer_extrema.md`.

La borne globale, l'équilibre des minimisateurs du relâché et leur
caractérisation ne sont donc pas des découvertes de ce laboratoire.
La frontière restante est l'optimisation ENTIÈRE lorsque la divisibilité
échoue, ainsi que le transfert opérationnel déjà explicité. Aucun
contre-exemple à l'équilibre des marges des minimiseurs entiers n'est
établi ici, et aucune conclusion générale à ce sujet n'est présumée.


**Complément ultérieur (même session).** `eventual_integer_balance.md`
prouve l’équilibre de tous les minimiseurs entiers pour
q>=64m(4m)^(2m), puis l’ordre Theta(q^(-3)) dans chaque classe où la
relaxation n’est pas atteinte. Ce résultat distinct utilise la construction
supérieure et une stabilité quantitative ; il ne découle pas du seul cas
d’égalité de la relaxation.
