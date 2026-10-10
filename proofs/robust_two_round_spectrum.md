# Deux tours robustes : norme spectrale et forêt de chemins

10 octobre 2026. Preuve analytique interne, nouveauté non établie. Le modèle
est celui de `preparation_robust_encoding.md` : un encodeur commun dans m
états, puis deux émissions, pour toutes les préparations ponctuelles parmi
n labels. Les noyaux ont une horloge et ne disposent d'aucune graine commune
extérieure. La réduction à deux partitions vient de sa forme normale.

Le minimum spectral du chemin utilisé au §3 est un théorème classique,
vérifié dans une source primaire indiquée ci-dessous. Le calcul spectral
à partitions fixées relève aussi des étiquetages alpha-normaux de Linyuan
Lu et Shoudong Man, [Connected Hypergraphs with Small Spectral Radius,
définitions 3–4 et lemmes 3–4, arXiv:1402.5402v3](https://arxiv.org/pdf/1402.5402v3).
À deux tours, leurs poids d'incidence sont exactement nos x_e et y_e ;
le produit constant alpha vaut 1/rho^2. Leur article traite des hypergraphes
sans arêtes répétées ; la preuve directe ci-dessous compte explicitement
les multiplicités et traite les composantes séparément. Le pont de Perron
n'est donc pas une découverte autonome. Le maillon opérationnel à auditer
séparément est la réduction depuis tous les encodeurs et transducteurs,
puis les optimisations entières propres au budget m et au nombre n de labels.

## 1. Une matrice entière décrit exactement deux partitions

Soient P et Q les partitions aux deux tours, avec au plus m blocs chacune.
Ajouter des blocs vides pour les indexer par a,b dans {1,...,m}. La matrice

`A_ab=|P_a intersect Q_b|`

a des coefficients entiers non négatifs de somme n. Un label e appartient
à une seule intersection (a,b). Noter x_e sa probabilité au premier tour
dans P_a, et y_e sa probabilité au second dans Q_b. Les contraintes sont

`sum_(e in P_a) x_e=1`, `sum_(e in Q_b) y_e=1`

pour les blocs non vides. Le succès du label est x_e*y_e. Les blocs vides
ne demandent aucune émission utile ; les lignes de noyau correspondantes
se complètent arbitrairement.

Réciproquement, toute matrice entière A de somme n se réalise : créer A_ab
labels distincts dans l'intersection (a,b). L'encodeur envoie le label e
vers l'état a ; après la première émission e, l'état devient b. Les deux
familles de blocs utilisent les mêmes m noms d'états à des temps différents.
Il n'y a aucune contrainte supplémentaire de compatibilité des deux côtés.

## 2. Valeur exacte à matrice fixée

**Théorème spectral.** Pour une matrice A non nulle, le meilleur succès
minimal de ces partitions est

`s(A)=1/||A||_2^2`,                                      (RS.1)

où ||A||_2 est la norme opérateur euclidienne. Par conséquent

`s(n,m,2)=1/min {||A||_2^2 : A in N^(m times m), sum A_ab=n}`.
                                                                    (RS.2)

### Borne supérieure

Supposons x_e*y_e>=s. Pour des vecteurs u,v non négatifs,

`2*sqrt(s)*u_a*v_b <= u_a^2*x_e+v_b^2*y_e`

pour chaque label e de l'intersection (a,b), par AM-GM. Additionner sur les
labels et utiliser les normalisations de blocs donne

`2*sqrt(s)*u^T A v <= ||u||^2+||v||^2`.

Les blocs vides peuvent seulement réduire le membre droit avant cette
majoration. En choisissant u,v de norme un qui maximisent u^T A v, on
obtient sqrt(s)||A||_2<=1. De tels vecteurs peuvent être choisis non
négatifs : remplacer leurs coordonnées par leurs valeurs absolues ne
diminue pas la forme bilinéaire pour A>=0. D'où s<=1/||A||_2^2.

### Construction atteignant la borne

Interpréter A comme le multigraphe biparti entre ses m lignes et ses m
colonnes, avec A_ab arêtes distinctes. Considérer une composante connexe
contenant au moins une arête, et noter sigma son rayon spectral, égal à
la norme de sa matrice d'incidence bipartie. Perron–Frobenius fournit des
vecteurs strictement positifs u,v sur cette composante, satisfaisant

`A v=sigma*u`, `A^T u=sigma*v`.

Pour chaque label e reliant a à b, poser

`x_e=v_b/(sigma*u_a)`, `y_e=u_a/(sigma*v_b)`.

Chaque ligne est normalisée par la première équation et chaque colonne
par la seconde. Les multiplicités A_ab sont bien comptées dans ces sommes.
Tous les labels de cette composante réussissent avec probabilité
1/sigma^2. Faire cette construction séparément sur chaque composante.

Les composantes sont disjointes ; la norme globale de A est le maximum
des sigma. Le pire succès est donc exactement 1/||A||_2^2. Les sommets
isolés ne portent aucun label et ne contraignent pas la construction.
Cela évite de diviser par les coordonnées nulles d'un unique vecteur
singulier global lorsque plusieurs composantes ont des rayons différents.

Les noyaux ainsi construits peuvent être algébriques. Leur approximation
rationnelle préserve le supremum, par continuité ; aucune atteinte rationnelle
générale n'est déduite de cette construction.

## 3. Formule fermée dans le régime n<2m

Supposons 1<=n<2m. Posons

`c=2m-n`, `L=ceil(n/c)`.

Alors

`s(n,m,2)=1/[4*cos^2(pi/(L+2))]`.                        (RS.3)

L'erreur TV robuste est un moins cette quantité. La formule inclut n<=m :
alors L=1 et le succès vaut un.

### Dépendance spectrale classique vérifiée

Pour un arbre à v sommets, le rayon spectral est au moins celui du chemin
à v sommets. Cette propriété est explicitement démontrée dans Péter Csikvári,
[On a poset of trees, corollaire 4.8(a), page 9 du préprint](https://csikvarip.web.elte.hu/csikvarin2002uj.pdf).
La preuve repose sur les déplacements d'arbres et leur monotonie spectrale ;
la remarque 4.9 y attribue le résultat spectral antérieur à Lovász–Pelikán.
La référence historique est [On the eigenvalues of trees, 1973](https://link.springer.com/article/10.1007/BF02018473).
L'énoncé utilisé ici est le minimum sur un nombre fixé de sommets, sans
contrainte de bipartition ; l'appliquer aux arbres bipartis reste donc valide.

Le rayon du chemin à l arêtes est `2*cos(pi/(l+2))`. En effet, sur ses l+1
sommets, les coordonnées sin(j*pi/(l+2)), j=1,...,l+1, forment un vecteur
strictement positif propre de cette valeur. Perron–Frobenius identifie alors
le rayon spectral. La formule donne zéro pour l=0, un sommet isolé.

### Construction avec exactement m sommets de chaque côté

Répartir n arêtes entre c chemins, avec des longueurs l_j égales à
floor(n/c) ou ceil(n/c), et somme n. Un chemin de longueur zéro est autorisé.
Le nombre total de sommets est

`sum_j(l_j+1)=n+c=2m`.

Un chemin de longueur impaire a autant de sommets dans chaque classe de
bipartition. Un chemin de longueur paire a un sommet de plus d'un côté.
Le nombre de chemins de longueur paire est pair : c'est le nombre de
composantes ayant un nombre impair de sommets, alors que leur somme 2m
est paire. Orienter la moitié de ces chemins avec le surplus à gauche,
et l'autre moitié avec le surplus à droite. Cela comprend les sommets
isolés, dont la couleur est libre.

On obtient exactement m sommets gauches et m sommets droits. La forêt
fournit donc une matrice admissible A de taille m par m. Son rayon spectral
est celui du plus long chemin, de longueur L, soit

`||A||_2=2*cos(pi/(L+2))<2`.

Cette construction prouve l'atteinte du membre droit de (RS.3).

### Borne globale

Grâce à la construction précédente, un minimiseur de ||A||_2 a norme
strictement inférieure à deux. Le multigraphe associé ne peut alors avoir
ni arêtes parallèles ni cycle. Deux arêtes parallèles donnent une entrée
A_ab>=2, donc une norme au moins deux. Un cycle simple a rayon spectral
deux ; étendre par zéro son vecteur propre positif donne, par Rayleigh,
un rayon au moins deux pour tout graphe qui le contient.

Le graphe optimal est donc une forêt simple sur les 2m sommets, y compris
les isolés. Avec n arêtes, elle a exactement c=2m-n composantes. Une
composante possède au moins ceil(n/c)=L arêtes. Le théorème classique du
minimum du chemin minore son rayon par 2*cos(pi/(L+2)), car cette expression
croît avec la longueur. Le rayon de toute la forêt est au moins ce nombre.
Avec la construction, cela prouve (RS.3).

Cette preuve n'affirme pas que toutes les forêts optimales sont nécessairement
l'union équilibrée construite ; elle suffit à établir la valeur et un témoin.
Elle n'étend pas (RS.3) à n>=2m, où une norme inférieure à deux n'est plus
assurée et l'exclusion des cycles ne s'applique plus.

## 4. Classification complète de l'avantage dynamique sur la mémoire fixe

Pour tous n,m>=1 et T>=1, la mémoire dynamique a un succès strictement
supérieur à la mémoire latente fixe si et seulement si

`T>=2`, `n>m`, et `m ne divise pas n`.                    (RS.4)

Les valeurs statiques et dynamiques sont égales dans tous les autres cas.
À T=1, il n'y a pas de mise à jour utile et les deux classes valent
ceil(n/m)^(-1). Si n<=m, elles stockent tous les labels. Si n=mq, la borne
entropique impose s<=q^(-T), atteint par une partition fixe. Il reste à
construire le gain strict dans le cas non divisible.

Écrire n=mq+r, q>=1, 0<r<m. Partitionner cycliquement les labels en m
blocs consécutifs P_j de tailles k_j dans {q,q+1}. Définir Q_j comme la
translation de P_j d'un label vers l'avant. Pour m>=2, l'incidence satisfait

`A_jj=k_j-1`, `A_(j+1),j=1`,                             (RS.5)

indices modulo m, et ses autres entrées sont nulles. Les sommes de chaque
ligne et de chaque colonne sont les k_j. La condition r>0 implique m>=2,
donc les deux positions de (RS.5) sont distinctes.

Si q>=2, le graphe biparti pondéré est connexe : toutes les arêtes diagonales
et de décalage du cycle sont présentes. Son degré pondéré maximal est q+1,
et certains sommets ont degré q. Pour un graphe connexe non négatif,
Perron–Frobenius donne un rayon strictement inférieur au degré maximal dès
que les degrés ne sont pas tous égaux. On peut le voir par
H*1<=(q+1)*1, avec une inégalité stricte et H irréductible. Ainsi
`||A||_2<q+1`.

Si q=1, les arêtes diagonales correspondant aux singletons disparaissent.
Le cycle biparti perd au moins une arête, puisque r<m. Chaque composante
est alors un chemin fini, avec des extrémités de degré un. Son rayon est
strictement inférieur à deux, donc encore `||A||_2<q+1`.

Le théorème spectral donne donc à deux tours

`s(n,m,2)>=1/||A||_2^2>(q+1)^(-2)`.

Pour T>2, conserver ces deux premiers tours, puis ajouter T-2 partitions
équilibrées avec émission uniforme. Chaque label a, à chaque tour ajouté,
une probabilité au moins 1/(q+1). Réactualiser l'état vers son bloc suivant
n'utilise pas plus de m états. Le pire succès reste strictement supérieur
à (q+1)^(-T), qui est la valeur statique. Cela prouve (RS.4).

L'avantage strict dès deux tours ne donne pas une valeur fermée pour tous
n,m,T. La formule (RS.3) couvre n<2m et T=2 ; le pont (RS.2) couvre tous
n,m mais laisse une optimisation entière de matrices.

## 5. Exemples, limites et quantificateurs

- n=3,m=2 : c=1,L=3, succès `(3-sqrt(5))/2`.
- n=4,m=3 : c=2,L=2, succès `1/2`.
- n=5,m=3 : c=1,L=5, succès `1/[4*cos^2(pi/7)]`.
- n=5,m=4 : c=3,L=2, succès `1/2`, réalisé par des chemins de longueurs2,2,1.
- n<=m : le graphe peut être un couplage avec des sommets isolés, succès un.

Le nombre 2m désigne les occurrences d'états aux deux coupures, pas 2m états
physiques simultanés : le transducteur possède m états et connaît le tour.
Les deux vecteurs singuliers ne sont pas un aléa commun ajouté ; ils définissent
les probabilités fixes des noyaux. Un même encodeur et un même transducteur
valent pour tous les labels. Le transfert modulaire permet ensuite un même
simulateur pour toutes les politiques adaptatives, selon les quantificateurs
de `preparation_robust_encoding.md`.
