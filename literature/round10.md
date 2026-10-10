# Constantes de l'écart entier : audit primaire ciblé

10 octobre 2026. Recherche bornée après le jalon d'équilibre éventuel.
La question est la constante de `q³[M(mq+r,m)−λ]`, m et r fixés,
sur une classe arithmétique obstructive. La relaxation λ et les outils
de perturbation restent attribués aux antécédents déjà identifiés.
Trois textes primaires ont été lus dans les passages indiqués ci-dessous.
Aucun résultat couvrant exactement cette constante entière générale
n'a été identifié ; ce constat n'établit pas la nouveauté.

## 1. McKee 2018 : texte désormais accessible, portée déterminée

James McKee, *A contraction theorem for the largest eigenvalue of a
multigraph*, Linear Algebra and its Applications 557 (2018), 339–349,
[DOI](https://doi.org/10.1016/j.laa.2018.07.032).
Publication en ligne le 30 juillet, numéro du 15 novembre 2018.
Le [portail institutionnel](https://pure.royalholloway.ac.uk/en/publications/a-contraction-theorem-for-the-largest-eigenvalue-of-a-multigraph/)
donne ces métadonnées. Le [manuscrit accepté, neuf pages](https://pure.royalholloway.ac.uk/ws/portalfiles/portal/30287715/contractionv2.pdf)
a été obtenu par cette adresse alternative avec un User-Agent navigateur.
L'ancienne adresse `/files/30287715/contractionv2.pdf` renvoie encore 403.

Texte des neuf pages lu, notamment définitions §§2–3, théorèmes 5–6
pp.6–7 et preuve §8 pp.7–9. Les dessins des familles exceptionnelles
de rayon deux n'ont pas fait l'objet d'une reconstruction indépendante.

Les matrices sont symétriques, entières, non négatives, avec boucles
comptées par les entrées diagonales. Le théorème 5 classe le signe
du changement du rayon sous contraction d'une arête d'un multigraphe
connexe. Le théorème 6 établit l'augmentation stricte sous fusion de
deux sommets. La preuve construit un vecteur de comparaison Perron.
Ces opérations changent la dimension ; la contraction change aussi
la masse. Aucun minimum à dimension et masse fixées ni développement
en grande multiplicité n'est énoncé. Aucune réduction couvrante vers
notre constante n'a été trouvée. L'inaccessibilité signalée dans round9
est donc levée, sans convertir ce voisin en antécédent exact.

## 2. La forme quadratique de perturbation est un outil classique

Michael L. Overton et Robert S. Womersley, *Second Derivatives for
Optimizing Eigenvalues of Symmetric Matrices*, SIAM Journal on Matrix
Analysis and Applications 16(3) (juillet 1995), 697–718,
[DOI](https://doi.org/10.1137/S089547989324598X),
[manuscrit auteur](https://cs.nyu.edu/~overton/papers/pdffiles/eighess.pdf).
Lus : pp.1–10 du manuscrit de 23 pages, particulièrement équation (1.4)
p.2 et sa version directionnelle p.3, puis la paramétrisation locale.
La preuve complète de convergence de leur algorithme n'est pas auditée.

Pour une valeur propre maximale simple d'une famille symétrique, (1.4)
donne le terme quadratique par les écarts aux autres valeurs propres.
Les auteurs indiquent explicitement que cette formule est classique.
Les multiplicités au maximum demandent une analyse supplémentaire ;
ce problème motive leur méthode. Le texte n'impose pas d'intégralité
et ne détermine pas la constante étudiée ici.

Pour préciser le transfert, voici une vérification autonome du cas utile.
Si `Hv=λv`, `||v||=1`, λ simple, et H est perturbée en H+εE,
choisir la dérivée du vecteur orthogonale à v. La différentiation de
l'équation propre donne

```text
λ′=vᵀEv,
v′=(λI−H)^† Ev,
λ″=2 vᵀE(λI−H)^†Ev.
```

La composante selon v est annulée par le pseudoinverse. Le coefficient
de ε² vaut donc `vᵀE(λI−H)^†Ev`, sans facteur deux supplémentaire.
L'emploi de cette énergie pour notre résidu serait une application de
perturbation classique, pas un nouvel outil spectral.

La référence plus ancienne Deutsch–Neumann, *Derivatives of the Perron
root at an essentially nonnegative matrix and the group inverse of an
M-matrix*, J. Math. Anal. Appl. 102(1) (1984), 1–29,
[DOI](https://doi.org/10.1016/0022-247X(84)90198-7), a été identifiée.
Seules sa page éditeur et ses métadonnées ont été accessibles ; le PDF
tenté n'a pas été obtenu. Ses théorèmes ne sont donc pas audités ici.

## 3. Optimiser l'énergie d'un résidu : outil convexe déjà disponible

Arpita Ghosh, Stephen Boyd et Amin Saberi, *Minimizing Effective Resistance
of a Graph*, SIAM Review 50(1) (février 2008), 37–66,
[DOI](https://doi.org/10.1137/050645452),
[PDF auteur](https://web.stanford.edu/~boyd/papers/pdf/eff_res.pdf).
Lus : pp.37,39–48,51–55,64–65 imprimées, notamment §§2.4,2.7,3.2,
4.1–4.3 et les extensions du §8. Les calculs analytiques pour les
familles de graphes du §5 n'ont pas été audités.

Les équations (7)–(9) expriment la résistance par pseudoinverse ou
inverse régularisé du laplacien. Le §2.7 prouve la convexité à partir
de `cᵀX⁻¹c`. Le §3.2 traite l'énergie d'un courant de somme nulle.
Le §4.1 donne une formulation SDP par complément de Schur, puis
§§4.2–4.3 des conditions d'optimalité et un dual. L'objectif principal
est la résistance totale, à conductances réelles de somme fixée.
Ce n'est ni notre norme entière ni notre contrainte de marges, mais
l'outil d'optimisation de l'inverse est directement pertinent.

### Réduction proposée, distincte du résultat publié

Soit P une matrice **symétrique bistochastique** limite de dimension d,
et w un résidu fixé avec `1ᵀw=0`. Alors `L=I−P` est un laplacien
positif semi-défini. Si le graphe est connexe,

`wᵀL^†w = wᵀ(L+11ᵀ/d)^(-1)w`.

La minimisation de cette quantité sous des contraintes affines de
marges, support et symétrie relève donc de la convexité déjà exposée.
Pour gérer aussi les graphes réductibles, définir l'énergie étendue

```text
E(P,w)=wᵀ(I−P)^†w       si w appartient à range(I−P),
E(P,w)=+∞              sinon.
```

Son épigraphe s'écrit exactement

`[[I−P,w],[wᵀ,c]] ⪰ 0`.

En effet, la positivité du bloc impose d'abord l'orthogonalité de w
au noyau de I−P ; sur son image, le complément de Schur impose
`c>=wᵀ(I−P)^†w`. Cette vérification étend simplement l'outil connu
au cas singulier. Avec P variable et w fixé, c'est un SDP. La relation
avec une énergie électrique n'est donc pas à annoncer comme nouvelle.

La matrice originale A peut être non symétrique : sa dilation
`[[0,A],[Aᵀ,0]]` rend la limite symétrique. Il faut alors conserver
les zéros du support biparti dans le programme, ainsi que les masses
de blocs. Remplacer cette classe par toutes les matrices symétriques
bistochastiques serait une relaxation supplémentaire, à signaler.

## 4. Ce que l'outil ne prouve pas encore pour la constante entière

Une situation suffisante pour une limite se formule par Schur.
Dans une base dont le premier vecteur est le test de Rayleigh unitaire,
écrire la dilation B_q sous la forme

`B_q=[[λ_q,R_qᵀ],[R_q,K_q]]`,

et supposer `qR_q -> w`, `K_q/q -> P_perp` et
`λ_max(P_perp)<1`. Alors le complément de Schur donne directement

`q³(λ_max(B_q)−λ_q) -> wᵀ(I−P_perp)^(-1)w`.

Les hypothèses de séparation garantissent ici la convergence des
inverses. Elles ne découlent pas de la seule convergence de B_q/q.
Si P a plusieurs composantes, `1` est multiple : le pseudoinverse
de la limite n'autorise pas à échanger automatiquement limite et
inverse. De petits liens entre composantes peuvent porter un terme
de même ordre ou imposer une contrainte supplémentaire au résidu.
Cette difficulté n'est résolue ni par la formule de dérivée simple
ni par la convexité de l'énergie étendue.

En outre, le minimum du SDP pour un w fixé ne résout pas à lui seul
le problème discret. Il reste à déterminer les résidus entiers
admissibles sur chaque classe de congruence, à construire des matrices
entières approchant les couples (P,w), et à justifier le passage de
l'optimum fini à l'optimum limite, y compris sur les faces réductibles.
Ce sont précisément les étapes qui peuvent contenir une contribution
distincte des outils classiques.

## 5. Recherche effectuée et conclusion bornée

Les requêtes ont visé notamment les formulations « minimum operator
norm nonnegative integer matrix prescribed sum », « minimum spectral
radius multigraph fixed order », « spectral radius integrality gap »,
puis le titre exact de McKee, les dérivées du rayon par inverse de
groupe et l'optimisation de l'énergie sur matrices bistochastiques.
Les résultats sur matrices aléatoires, comptage de tables de contingence,
maximum spectral et rayon borné par deux n'ont pas été utilisés pour
conclure une couverture du régime fixé m, q tendant vers l'infini.

L'audit lève l'inaccessibilité de McKee et identifie une voie précise
par énergie de laplacien et SDP. Aucun des trois textes lus ne fournit
la constante générale de `q³(M−λ)`, sa convergence sur chaque classe
arithmétique, ni la réalisation entière des optima d'énergie. Le silence
de cette recherche bornée ne prouve pas que ces résultats soient nouveaux.
Aucune publication, aucun contact et aucun calcul numérique présenté
comme preuve n'ont été effectués dans cette sous-tâche.


## 6. Relecture du complément variationnel et portée de la formule

Le texte entier de `proofs/sharp_integer_gap_asymptotics.md`, §§1–7,
a ensuite été relu, sans nouvelle recherche bibliographique. Aucune erreur
n'a été trouvée dans cette relecture analytique ; elle ne constitue pas
une formalisation compilée. Les résultats antérieurs d'équilibre éventuel
et de majoration en `O(q^−3)` restent des dépendances explicites.

Pour `g=min(r,m−r)`, `l=max(r,m−r)`, `eta=gD mod l>0`,
`k=min(eta,l−eta)`, `b=max(eta,l−eta)` et `c=1−g/l`,
la formule réellement démontrée dans ce complément est

`lim q³[M(mq+r,m)−λ] = l² k b²/[m³(l²−gk)]`,

sur chaque progression où eta est constant. Elle inclut l'équilibre
éventuel des sous-degrés croisés de **tous** les minimiseurs, sans
hypothèse de symétrie ; le seuil supplémentaire reste existentiel.

Points vérifiés : la dilation donne exactement
`RᵀBR=h²uᵀZv`, avec `||R||²=h²S/2`. Le test
`z+(tau/q)R` fournit donc le dénominateur quadratique
`S−2c uᵀPv`. La variance d'une variable sur `Z−2eta/l`
borne ce dénominateur, et la fonction résultante est strictement
croissante en S. Cette minoration vaut pour toute limite bistochastique
P, y compris réductible ; aucun inverse ni échange entre limite et
optimisation n'y est requis. L'objection générale du §4 ci-dessus
n'affecte donc pas cette nouvelle preuve.

Pour le témoin entier, `k d_K<=b d_J` implique
`ceil(k d_K/b)<=d_J`, ce qui vérifie la non-négativité de la diagonale
résiduelle. Sa limite explicite a une valeur propre maximale simple ;
le résidu est dans le mode de valeur propre `−c k/b`. L'application
du complément de Schur et la convergence de la résolvante sont ainsi
justifiées **pour ce témoin**. Elles donnent exactement le facteur
`1/(1+c k/b)`. La stricte croissance précédente exclut ensuite les
sous-degrés non équilibrés des minimiseurs éventuels.

La portée bibliographique doit être séparée de cette validation :
Rayleigh, variance entière minimale, complément de Schur et perturbation
d'une valeur propre simple sont des outils classiques. Les passages
primaires effectivement lus aux §§1–3 ne donnent pas la combinaison
arithmétique ci-dessus, sa réalisation entière ni la conclusion sur
tous les minimiseurs. Aucun de ces résultats lus ne réduit directement
le théorème à un énoncé déjà couvert. Cette
comparaison précise laisse sa nouveauté **non établie**, sans prétendre
avoir épuisé les antécédents possibles.


## 7. Comparaison des trois antécédents les plus proches

| Source effectivement lue | Couverture | Différence avec le théorème entier |
|---|---|---|
| Ben-Shimon–Eisner–Hoory 2026, th.1.4–1.5 et §5, lecture détaillée dans round8–9 | Relaxation globale à marges entières, entrées réelles ; égalités et asymptotique de lambda | Ne calcule pas l’écart additionnel imposé par les entrées entières lorsque la divisibilité échoue |
| Overton–Womersley 1995, eq.(1.4) | Terme quadratique classique pour une valeur propre simple | Outil du témoin supérieur ; aucune optimisation sur résidus entiers ou classes arithmétiques |
| Ghosh–Boyd–Saberi 2008, §§2.7,3.2,4.1 | Convexité de l’énergie inverse et formulation SDP | Outil de la dérivation m4 ; contraintes et objectif publiés différents, sans réalisation entière de la constante |

Le théorème retenu optimise exactement l’écart dans toutes les dimensions
fixées et toutes les classes obstructives. La minoration arithmétique couvre
les concurrents non symétriques ; une construction à deux arrondis atteint
la constante. Cette différence précise justifie de conserver la cible comme
contribution candidate. Elle ne suffit pas à établir une priorité mondiale.
