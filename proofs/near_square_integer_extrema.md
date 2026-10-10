# Matrices entières de masse m²−1 : extension d'une preuve spectrale connue

10 octobre 2026. Cette note établit directement le résultat pour les
multigraphes bipartis, sans hypothèse de connexité ni restriction 0/1.
La méthode — carrés des degrés puis quotient à deux classes — est celle
employée par Cioabă–Gupta–Marques, *On the minimum spectral radius of
connected graphs of given order and size*, 2024,
[arXiv:2405.15046v2](https://arxiv.org/pdf/2405.15046v2), théorèmes 2.2,
2.7–2.8 et propositions 4.4–4.6. Leur énoncé porte sur les graphes simples
connexes. Le calcul ci-dessous vérifie l'extension aux matrices entières
et ses cas d'égalité ; il n'est pas présenté comme une nouvelle méthode
spectrale ni comme une priorité établie. Voir `literature/round7.md`.

L'audit suivant a également identifié la relaxation globale et ses cas
d'égalité de Ben-Shimon–Eisner–Hoory2026 comme couverture directe de cette
famille après réalisation entière bipartie. Voir `literature/round8.md` et
`dimension_general_extrema.md`. La preuve autonome ci-dessous est conservée.
Une formulation du quotient équitable pour toute matrice non négative,
sans connexité, figure aussi dans Cheng–Weng, *A matrix realization of
spectral bounds*, 2025, corollaire 2.8, p.6,
[PDF auteur](https://jupiter.math.nycu.edu.tw/~weng/papers/2025_matrix_spectral_bounds.pdf).

## 1. Énoncé

Pour m≥3, soit

`M(n,m)=min { ||A||₂ : A∈N₀^(m×m), Σ_(i,j) A_ij=n }`,

où ||A||₂ est la plus grande valeur singulière. Alors

`M(m²−1,m)=λ_m=(m−1+sqrt(m²+2m−3))/2`.                 (NS.1)

De plus, à permutations indépendantes des lignes et colonnes près,
les matrices atteignant ce minimum sont exactement

```text
       [ 0    1ᵀ ]
  A =  [ 1     C ],
```

où C est une matrice entière non négative (m−1)×(m−1) dont chaque
somme de ligne et chaque somme de colonne vaut m−1. Il n'y a donc pas
d'unicité en général dans la classe autorisant les multiplicités.

Le minimum existe : l'ensemble des matrices entières admissibles est fini.
Autoriser au plus m lignes et m colonnes donne la même valeur, par ajout
de lignes et colonnes nulles.

## 2. Deux outils, avec preuves valables pour les multiplicités

Associer à A la matrice d'adjacence symétrique

`B = [[0,A],[Aᵀ,0]]`.

Elle représente un multigraphe biparti sans boucle, sur 2m sommets,
avec n arêtes comptées avec multiplicité. On a `ρ(B)=||A||₂`.
Écrire d=B1 pour le vecteur des degrés, multiplicités incluses.
La norme opérateur donne directement

`ρ(B)² = ||B||₂² ≥ ||B1||₂²/||1||₂² = (Σ_v d_v²)/(2m)`.   (NS.2)

Pour une partition des sommets en cellules non vides V₁,...,V_k,
poser `Q_ab=|V_a|⁻¹ Σ_(u∈V_a,v∈V_b) B_uv`. Soit U la matrice dont
la colonne a est `1_(V_a)/sqrt(|V_a|)`. Les colonnes de U sont
orthonormées. Si D=diag(|V_a|), la compression symétrique est

`UᵀBU = D^(1/2) Q D^(−1/2)`.

Le principe de Rayleigh implique

`ρ(B) ≥ λ_max(UᵀBU)=ρ(Q)`.                              (NS.3)

La dernière égalité utilise la non-négativité de la compression et sa
similarité avec Q. Aucune connexité n'est requise. En cas d'égalité,
un vecteur maximal de la compression, relevé par U, atteint le maximum
du quotient de Rayleigh de B et est donc un vecteur propre de B.
C'est cette condition précise, et non une hypothèse d'équité automatique,
qui sera utilisée à la section 5.

## 3. Une borne supérieure et l'élimination des degrés non équilibrés

Noter λ=λ_m. C'est la racine positive de

`f(z)=z²−(m−1)z−(m−1)`.

On a `m−1<λ<m`. Pour la matrice `A₀=J_m−E_11`, les deux sommets de
degré m−1 forment une cellule, les 2m−2 sommets de degré m l'autre.
Cette partition est équitable et son quotient est

`Q₀=[[0,m−1],[1,m−1]]`.

Prendre a=(m−1)/λ, b=1. Le vecteur x valant a sur les deux sommets
faibles et b ailleurs est strictement positif et satisfait B₀x=λx.
La similarité par diag(x) transforme B₀ en une matrice non négative
de sommes de lignes λ ; sa norme infinie est λ. Ainsi ρ(B₀)=λ,
et `M(m²−1,m)≤λ` sans devoir invoquer la connexité.

Pour tout A admissible, les 2m degrés sont des entiers non négatifs de
somme `2m²−2`. Leur somme de carrés est minimale exactement lorsque
deux degrés valent m−1 et tous les autres m. Pour le vérifier, remplacer
une paire u≥v+2 par u−1,v+1 conserve la somme et diminue la somme des
carrés de `2(u−v−1)≥2`. Une suite de ces opérations atteint la suite
équilibrée. Par conséquent, toute autre suite a

`Σ_v d_v² ≥ 2(m−1)²+(2m−2)m²+2 = 2m³−4m+4`.

La borne (NS.2) donne alors `ρ(B)²≥m²−2+2/m>λ²`. La stricte
inégalité se vérifie sans approximation :

`λ²=[m²−1+(m−1)sqrt(m²+2m−3)]/2`,

et les deux termes à comparer sont positifs, avec

```text
(m²−3+4/m)² − (m−1)²(m²+2m−3)
    = 4[3(m−1)²+1]/m² > 0.
```

Tout minimiseur possède donc exactement deux degrés m−1 et 2m−2
degrés m. Les degrés dans chacune des deux parties somment à m²−1.
Il y a nécessairement un sommet faible dans chaque partie.

## 4. Quotient en fonction de la multiplicité entre les sommets faibles

Permuter lignes et colonnes pour placer les deux sommets faibles en
première position ; noter `k=A_11`, donc `0≤k≤m−1`. Prendre comme
cellules L les deux sommets faibles et H tous les autres. Les degrés
moyens entre cellules donnent

```text
       [ k                 m−1−k          ]
Q(k) = [ 1−k/(m−1)         m−1+k/(m−1)    ].
```

Sa trace vaut `m−1+mk/(m−1)` et son déterminant
`(m+1)k−(m−1)`. Pour son polynôme caractéristique χ_k,

`χ_k(λ)=k[(m+1)−mλ/(m−1)]`.

Or `λ>m−1/m` : ce dernier nombre est positif et

`f(m−1/m)=−(m−1)/m²<0`,

tandis que f possède exactement une racine positive. Ainsi le crochet
est strictement négatif. Si k>0, χ_k(λ)<0 place λ strictement entre
les deux racines réelles de χ_k, réelles par similarité avec la
compression symétrique. Donc `ρ(Q(k))>λ`. Pour k=0, Q(k)=Q₀ et
`ρ(Q(k))=λ`. Avec (NS.3), cela prouve (NS.1) et montre qu'un
minimiseur vérifie k=0.

## 5. Caractérisation complète de l'égalité

Supposer `ρ(B)=λ`. Les sections précédentes imposent les degrés
équilibrés et k=0. Le vecteur x valant `a=(m−1)/λ` sur L et 1 sur H
est le relevé du vecteur propre positif du quotient Q₀. Son quotient
de Rayleigh pour B vaut λ. L'égalité dans (NS.3) impose donc Bx=λx.

Pour un sommet v de H, noter h_v la multiplicité totale de ses arêtes
vers L. Son degré total étant m,

`(Bx)_v=h_v a+(m−h_v)=λ`.

L'équation propre de Q₀ donne également `a+(m−1)=λ`. Comme a≠1,
la soustraction implique h_v=1 pour tout v∈H. Par bipartition, chaque
sommet de H ne peut être relié qu'au sommet de L situé dans la partie
opposée. Les coefficients de la première ligne et de la première
colonne hors A_11 sont donc tous égaux à 1. Le sous-bloc C restant
a exactement les sommes de lignes et colonnes m−1 annoncées.

Réciproquement, tout A de cette forme a somme m²−1 et sa partition
L,H possède le quotient équitable Q₀. Le même vecteur strictement
positif x satisfait Bx=λx. La normalisation par diag(x), comme à la
section 3, montre `ρ(B)=λ`. Ceci prouve les deux sens du cas d'égalité.

Pour m=3, `C=[[1,1],[1,1]]` et `C=[[0,2],[2,0]]` donnent deux
minimiseurs distincts, tous deux de norme carrée `4+2sqrt(3)`.
La restriction binaire force C à être toute-un : l'unicité dans cette
sous-classe ne s'étend pas aux matrices entières.

## 6. Conséquence pour les préparations robustes, à deux émissions

Avec les conventions de `partition_hypergraph_bridge.md`, la réussite
maximin du modèle à encodeur informé, m états comptés et T=2 émissions
est `s(n,m,2)=M(n,m)^(−2)`. En particulier,

`s(m²−1,m,2)=4/[m−1+sqrt(m²+2m−3)]²`.

Cette conséquence dépend de la forme normale opérationnelle déjà
prouvée. Le calcul spectral et son extension ci-dessus sont explicitement
attribués à une adaptation de méthodes connues.
