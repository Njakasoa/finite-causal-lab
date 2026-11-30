# Trois sites où le prix géométrique sépare les étiquettes

Le chemin commuté ci-dessous permet d’extraire exactement deux étiquettes communes en un usage. Les rangs de toutes ses coupures en admettent trois. Le prix euclidien du théorème 1.1 d’OpenAI exclut la troisième. La commutation est essentielle pour cet exemple. Pour un produit de liaisons indépendantes et de demandes d’étiquettes indépendantes, nous montrons plus bas pourquoi aucune taille de réseau ne peut donner la séparation cherchée. [Théorème 1.1 et discussion des coupures](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex)

## Modèle de l’expérience

Une ressource est un tenseur sur des espaces de dimension finie, un par site. Pour extraire une étiquette commune à $q$ valeurs, le produit d’une application linéaire par site doit envoyer ce tenseur sur $\Delta(q)=\sum_{i=0}^{q-1} e_i\otimes e_i\otimes e_i$. Nous travaillons sur les réels, en un usage, avec les registres fournis par la ressource. Chaque site lit son propre registre et produit sa sortie. Il n’y a aucun tour de communication, choix ultérieur du mode, source aléatoire commune extérieure ou mémoire entre usages. Il s’agit d’extraction d’une corrélation distribuée. Dans le modèle causal historique, l’encodeur reçoit une étiquette imposée et répond à des actions successives.

Prendre les trois sites $A=0$, $B=1$, $C=2$ sur la droite. Un mode visible à chaque site sélectionne l’une de deux branches. Dans la branche gauche, $A$ et $B$ partagent un bit et $C$ reçoit un symbole fixe. Dans la branche droite, $B$ et $C$ partagent un bit et $A$ reçoit un symbole fixe. Les deux modes occupent des blocs disjoints **chez chacun** des trois sites. La ressource est donc la somme directe de deux fils binaires, $R=U_{AB}\oplus V_{BC}$. Dans des bases de dimensions $(3,4,3)$, ses quatre coefficients égaux à un sont portés par

```text
      A  B  C
      0  0  0     gauche, bit 0
      1  1  0     gauche, bit 1
      2  2  1     droite, bit 0
      2  3  2     droite, bit 1
```

Sur les réels, diviser cette table par quatre donne aussi une préparation probabiliste précise. L’impossibilité de conversion linéaire implique l’impossibilité pour des noyaux stochastiques locaux sur cette loi, puisque de tels noyaux sont linéaires et qu’un scalaire non nul peut s’absorber localement dans le test algébrique.

## Toutes les coupures passent

Une coupure regroupe les indices en deux côtés et forme une matrice. Les deux modes occupent des blocs disjoints des deux côtés, donc leurs rangs s’additionnent. Les trois lignes du tableau représentent toutes les bipartitions non triviales à complément près.

| Site isolé | Fil gauche | Fil droit | Ressource $R$ | Cible $\Delta(3)$ |
|---|---:|---:|---:|---:|
| A | 2 | 1 | 3 | 3 |
| B | 2 | 2 | 4 | 3 |
| C | 1 | 2 | 3 | 3 |

## Le prix exclut trois valeurs et deux sont atteintes

Sur l’ensemble fixe de ces trois sites, de largeur normalisée $W=2$, le théorème donne un point spectral $F$ et un prix $H=2\log_2 F$. Chaque fil binaire a pour prix sa longueur, soit 1. Ainsi $F(U_{AB})=F(V_{BC})=\sqrt2$. C’est **$F$** qui est additif sur la somme directe. On obtient

$$
F(R)=2\sqrt2 < 3=F(\Delta(3)),\qquad 8<9.
$$

L’inégalité des carrés est entière et stricte. Les applications locales ne peuvent augmenter $F$, ce qui exclut la cible. En unités de prix, la ressource vaut $3$ et la cible $2\log_2 3$. Pour atteindre deux valeurs, il suffit que chaque site restitue le mode, uniformément distribué sous la préparation ci-dessus. Pour l’égalité des tenseurs à coefficients unitaires, on peut aussi annuler au site $B$ le second terme de chaque branche avant de restituer le mode. Ces applications produisent exactement $\Delta(2)$. Comme $F(\Delta(q))=q$ pour tout $q$, le maximum sur un usage est **2**.

Trois sites sont minimaux pour une telle séparation. À deux sites, toute matrice de rang $r>0$ est localement équivalente à la diagonale à $r$ valeurs, en supprimant ou en ajoutant des coordonnées nulles. Son prix est donc la distance des sites multipliée par $\log_2 r$. La comparaison des prix découle alors du rang de l’unique coupure.

Pour la lecture classique, on peut vérifier la borne directement sur les quatre lignes. Conditionnellement à une ligne, les tirages privés des trois sites sont indépendants. Trois sorties indépendantes égales presque sûrement doivent prendre une valeur déterministe. Dans les deux lignes gauches, $C$ voit le même symbole et impose donc la même valeur commune. Dans les deux lignes droites, c’est $A$ qui impose la même valeur commune. Deux valeurs au total sont ainsi possibles. L’argument spectral couvre en plus les applications linéaires à coefficients de signe quelconque.

## Pourquoi le modèle à liens indépendants ne fournit aucun témoin

Soit une famille de ressources ou de demandes indépendantes. Un facteur $j$ partage la même étiquette de dimension $d_j$ entre les sites d’un ensemble $S_j$. Un lien ordinaire est le cas $|S_j|=2$. Sur la coupure $D$, le logarithme en base 2 du rang de la matrice du produit vaut

$$
r(D)=\sum_j \log_2 d_j\,\mathbf 1\{S_j\text{ rencontre les deux côtés de }D\}.
$$

Chaque diagonale coupée a rang $d_j$ et chaque diagonale entièrement d’un côté a rang un. Les rangs se multiplient sous produit tensoriel.

Pour un placement quelconque des sites $x_v$, prenons un vecteur gaussien standard $g$ dans l’espace de dimension finie engendré par leurs différences. Fixons $g$ et coupons en $D_t=\{v:\langle g,x_v\rangle\le t\}$. La longueur de l’intervalle des seuils qui séparent un groupe $S$ vaut exactement son étendue projetée

$$
\int_{\mathbb R}\mathbf 1\{S\text{ rencontre les deux côtés de }D_t\}\,dt
=\max_{v\in S}\langle g,x_v\rangle-\min_{v\in S}\langle g,x_v\rangle .
$$

Par symétrie gaussienne et avec la normalisation du théorème, $W(S)$ est $\sqrt{\pi/2}$ fois l’espérance de cette étendue. Pour un produit de diagonales, le prix est donc $\sqrt{\pi/2}\,\mathbb E_g\int r(D_t)\,dt$. Si toutes les coupures ont un rang source au moins égal au rang cible, cette intégration conserve l’inégalité pour **tout placement**. Réciproquement, placer un côté d’une coupure en 0 et l’autre en 1 lui donne exactement pour prix son log-rang. Dans cette classe, optimiser les placements a par conséquent la même force que tester toutes les coupures. Le manuscrit décrit le mécanisme des seuils et explique pourquoi la loi des sommes directes exige un point spectral sur les tenseurs généraux. [Argument du manuscrit](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L92-L119)

## Contrôles reproductibles

Depuis la racine du dépôt, exécuter

```sh
python3 -B experiments/distributed_label_cuts/verify.py
```

- **Chemin commuté.** Le script construit les matrices à partir des quatre triplets, calcule les rangs sur les rationnels et sur le corps à deux éléments, compare les carrés des valeurs spectrales et applique les trois filtres locaux donnant $\Delta(2)$.
- **Rectangle $3\times4$.** Les quatre sommets autorisent 64 graphes simples à liens binaires et 78 demandes constituées de zéro, une ou deux étiquettes binaires indépendantes, répétitions comprises. Chaque étiquette dessert au moins deux des quatre sites. Le script calcule les largeurs par demi-périmètre et teste séparément les sept coupures. Parmi 4 992 cas, 1 849 passent toutes les coupures et aucun de ces 1 849 n’est exclu par le prix du rectangle. Le nombre de cas qui passent ce seul placement est 3 564.
- **Triangle de contrôle.** Trois fils binaires indépendants sur les côtés d’un triangle $3,4,5$ et une étiquette commune à quatre valeurs ont tous deux les rangs $(4,4,4)$ et le prix 12. Sur le corps à deux éléments, contracter le site $A$ contre les 16 formes linéaires possibles vérifie néanmoins que la cible admet une tranche de rang un et la source aucune. Comme les rangs aux trois sites sont pleins et les dimensions égales, une restriction réalisant la cible devrait être localement inversible et préserver ces rangs de tranches. Cet exemple illustre la différence entre passer les tests et réaliser la transmission.

[Programme de vérification](../experiments/distributed_label_cuts/verify.py) · [Note de session et portée de la vérification Lean](../memory/2026-11-30.md)

Pour la préparation uniforme des quatre triplets, le [calcul de l’erreur minimale en variation totale](switched_ternary_total_variation.md) donne aussi le protocole optimal d’approximation de l’étiquette ternaire.
