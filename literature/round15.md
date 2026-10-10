# Équilibre et confinement éventuels : audit primaire ciblé

10 octobre 2026 ; base relue `41816fc`. Recherche publique bornée,
sans contact ni publication. `README.md`, `STATE.md`,
`RESEARCH_QUESTION.md` et les audits matriciels des boucles 8–9 ont été
relus. Aucun théorème de priorité scientifique n'est déduit de cette recherche.

## 1. Énoncé examiné et distinctions nécessaires

Fixer `m,T>=2` et `0<r<m`, puis poser `n=mq+r`, `l=m-r`.
La variable est un tenseur **entier non négatif** de format `m^T`, de
masse n. Sa norme est la norme multilinéaire avec une contrainte
`||x^(t)||_T=1` dans chaque mode. Elle coïncide avec le rayon H du
multihypergraphe T-parti associé, avec normalisation tensorielle
`1/(T-1)!`. Ce n'est ni le rayon Z, ni une norme euclidienne de
tenseur lorsque `T>2`.

La cible est : pour q assez grand à m,T,r fixés, **tous** les minimiseurs
entiers ont des marges q/q+1 et, après orientation des r états hauts
de chaque mode, un support dans les couches

```text
k=floor[Tr(q+1)/(mq+r)] et k+1.
```

La relaxation GH autorise des cellules réelles mais garde les marges
entières. Ses cas d'égalité ne suffisent pas à cette cible quand les
divisibilités GH échouent. La proximité d'une table entière avec un
témoin réel ne suffit pas non plus : il faut un contrôle de l'excès de
norme assez précis pour exclure les concurrents.

## 2. Antécédent matriciel couvrant la relaxation

Sonny Ben-Shimon, Idan Eisner et Shlomo Hoory, *A New Lower Bound on
the Spectral Radius of Graphs with Prescribed Average Degree*,
[préprint arXiv:2607.17895v1](https://arxiv.org/pdf/2607.17895v1).
Relus : §1.3 pp.3–4, théorème 1.4 et preuve pp.9–10,
lemmes 4.3–4.4 et théorème 1.5 pp.10–12, théorème 5.1 et preuve p.12.

Leur classe contient les matrices symétriques réelles non négatives
à sommes de lignes entières. Le théorème 1.5 équilibre les degrés de
tous ses minimiseurs ; le théorème 1.4 impose le bloc vide et la
régularité du second bloc. Le théorème 5.1 calcule l'écart asymptotique
entre le minimum relâché et le degré moyen. Le lissage du lemme 4.3
utilise une combinaison avec une conjugaison par transposition et
l'égalité dans la convexité.

La dilation `[[0,A],[Aᵀ,0]]` rend ces résultats directement pertinents
pour T=2 ; l'audit `round8.md` détaille ce transfert. Les passages relus
n'établissent pas le confinement éventuel de minimiseurs à cellules
entières **au-dessus** de la relaxation, ni un théorème pour T>=3.
L'argument matriciel quantitatif interne figure déjà dans
`proofs/eventual_integer_balance.md` ; il ne doit pas être attribué
à ce préprint.

## 3. Proximité bornée des tables : antécédent général exact

W. Cook, A. M. H. Gerards, A. Schrijver et É. Tardos,
*Sensitivity theorems in integer linear programming*, Mathematical
Programming 34 (1986), 251–264,
[PDF hébergé par un auteur](https://www.math.uwaterloo.ca/~bico/papers/sensitivity.pdf).
Lus : conventions p.252, théorème 1 et preuve complète pp.252–253 ;
corollaire 2 et début de la discussion p.253.

Pour une matrice entière A, un polyèdre `Ax<=b` possédant un point
entier et un optimum linéaire, le théorème 1(i) approche **chaque**
optimum réel par un optimum entier à distance
`||x-z||_infty<=d Delta(A)`, où d est le nombre de variables et
Delta(A) le plus grand déterminant absolu d'une sous-matrice carrée.
L'objectif nul donne directement un théorème de proximité pour tout
point réel admissible. Ni totale unimodularité, ni arrondi cellule par
cellule au plancher/plafond ne sont requis ou promis.

**Application au problème présent.** Restreindre les variables aux
cellules des deux couches ; coder les marges, les masses de couches
et la non-négativité par une matrice fixe. Si la faisabilité entière
est démontrée, la proximité uniforme en q avec le témoin GH est donc
déjà couverte. Ce résultat est linéaire et ne minimise pas la norme
spectrale tensorielle.

## 4. Stabilité des moyennes géométriques : outil déjà publié

J. M. Aldaz, *Self-improvement of the inequality between arithmetic
and geometric means*, Journal of Mathematical Inequalities 3(2)
(2009), 213–216,
[préprint intégral](https://arxiv.org/pdf/0807.1788).
Relus : théorème 0.1 et preuve pp.1–2, corollaire 0.2 et preuve p.2.
Pour des poids alpha de somme un, le défaut AM–GM minore
`Var_alpha(sqrt(x))`. Avec T poids égaux et `0<=R_i<=M`, cela donne

```text
(sum_i R_i)/T - (prod_i R_i)^(1/T)
 >= (1/T^2) sum_(i<j) (sqrt(R_i)-sqrt(R_j))^2
 >= [1/(4 M T^2)] sum_(i<j) (R_i-R_j)^2.
```

Cet outil fournit une perte quadratique sur chaque cellule, y compris
au bord. Une borne uniforme sur tout le tenseur exige encore de
contrôler le graphe de cooccurrence de son support. L'article ne
traite pas notre optimisation entière ou ses deux couches ;
l'application géométrique est séparée dans
`proofs/eventual_layer_independent_notes.md`.

## 5. Vérification d'un résultat récent de stabilité tensorielle

Yi Xu et Yi-Zheng Fan, *Tensor Spectral Stability for Uniform
Hypergraphs with Bounded Matching Number*,
[arXiv:2607.23560v1](https://arxiv.org/pdf/2607.23560), juillet 2026.
Lus pour filtrage : définitions pp.1 et 3–4, théorème 1.1 et corollaire
1.2 p.3 ; la preuve complète n'est pas auditée ici.

Leur stabilité porte sur le voisinage d'un **maximum**, pour des
hypergraphes simples d'ordre croissant et de nombre de couplage borné.
Elle contrôle l'écart d'ensembles d'arêtes à un hypergraphe extrémal.
La normalisation H est compatible, mais le sens de l'optimisation,
la famille admissible et le paramètre asymptotique diffèrent : ce
théorème ne couvre pas notre minimum à nombre fixe de sommets et
multiplicités croissantes. Ce constat repose sur l'énoncé intégral,
pas sur le seul titre.

## 6. Portée de la recherche et conclusion d'attribution

Requêtes ciblées : « sensitivity theorems in integer linear
programming », « multiway rounding margins contingency tables »,
« tensor spectral radius minimum fixed vertices edges multipartite »,
« hypergraphs spectral radius stability minimum ». Trois sources
principales ont été relues aux passages indiqués ; le quatrième texte
a seulement servi à vérifier le domaine d'un résultat récent.
Le résultat de recherche *On properties of multi-dimensional
statistical tables* (2003) n'a livré ici qu'une notice : son contenu
intégral n'est pas vérifié et aucun lemme ne lui est attribué.

L'arrondi à proximité bornée et la stabilité AM–GM ont des antécédents
précis. La relaxation matricielle est aussi couverte. La conversion
en un excès spectral `O(q^-3)` et l'exclusion de **tous** les
minimiseurs entiers mal équilibrés ou hors couches sont établies
analytiquement dans `proofs/eventual_layer_construction.md` et
`proofs/eventual_integer_structure.md`, avec relecture distincte dans
`proofs/eventual_layer_independent_notes.md`. Ces arguments restent
distincts des théorèmes lus.
Cette recherche n'a pas identifié un énoncé couvrant déjà cette
combinaison pour T>=3 ; elle n'établit ni son absence générale dans
la littérature ni sa nouveauté.
