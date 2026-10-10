# Revue indépendante : structure entière éventuelle

10 octobre 2026 ; boucle quinze, base `41816fc`. Notes de literature,
distinctes des rédactions de root et construction. Il s'agit d'une
relecture analytique, sans formalisation compilée ni expérience servant
de preuve. L'audit d'antériorité borné est dans `literature/round15.md`.

## 1. Textes et portée de la revue

Relus intégralement :

- `proofs/eventual_layer_construction.md`, EC.1–EC.19 ;
- `proofs/eventual_integer_structure.md`, ES.1–ES.12 et les sept sections.

Empreintes SHA-256 des versions relues :

```text
abf29b92d32c6bf8bce1a9087f2281982d40fa8857aca4ea581a781aa2ed145e  eventual_layer_construction.md
fa1649fdaf18c1fe6e605b4f8177a335879db5b37462ea77e490e6b11e7e8c7b  eventual_integer_structure.md
```

Aucune erreur mathématique identifiée dans les versions relues. Le résultat
est asymptotique à **m,T,r fixés**, pour **chaque** minimiseur entier,
avec un seuil de structure dont la valeur n'est pas calculée. Il ne
classe pas les minimiseurs à l'intérieur des deux couches et ne fournit
pas leur valeur entière exacte dans toutes les classes obstructives.

## 2. Contrôle de la construction

La stabilisation du plancher dans EC.4 utilise correctement la grille
de pas 1/m et la correction strictement inférieure à 1/(2m). Lorsque
`Tr/m` est entier, la masse supérieure `b=r(T-k)=k(m-r)` est constante :
le texte ne lui attribue pas à tort une masse proportionnelle à q.

Les planchers de cellules complets ont des degrés identiques et entiers
dans chaque groupe d'un mode. Les déficits sont non négatifs puisque
le tenseur plancher est inférieur au tenseur GH cellule par cellule.
Le compteur des fenêtres résiduelles doit effectivement continuer entre
les deux couches ; son total divisible par T rend le nombre de hauts
égal dans chaque mode. La distribution interne cyclique réalise alors
tous les déficits d_L,d_R. Aucune divisibilité des degrés de chaque
couche séparée n'est supposée. Les masses résiduelles donnent bien
`|delta_v|<R` et la proximité cellule par cellule annoncée.

Les équations stationnaires EC.9 donnent `1<z<1+1/q`, y compris le cas
`k=0`, traité par le degré haut de la seule couche1. Aux coordonnées
probabilistes, le gradient du résidu est exactement

```text
g_v=(1-z) z^(k-T sigma) delta_v/T.
```

La constante `lambda/T` du gradient GH s'annule sur les directions de
chaque simplexe. Les facteurs 2, T et N dans EC.13 sont donc corrects.
L'annulation des marges du résidu est essentielle au gain `O(1/q)` :
la seule proximité bornée des cellules ne suffirait pas.

## 3. Vérification autonome du point de courbure

Associer à la couche complète j un graphe sur les Tm coordonnées : deux
coordonnées sont voisines lorsqu'une cellule les contient ensemble.
Pour `T>=3` et `1<=j<=T-1`, toute coordonnée haute d'un mode i coexiste
avec toute coordonnée basse d'un mode h différent ; on choisit encore
j-1 hauts parmi T-2 modes. Le graphe des types est donc le graphe
biparti complet T par T privé des T paires de même mode. Il est connexe
pour T>=3. Remplacer un type par ses r ou l états conserve la connexité.

Pour T=2, la couche1 seule a deux composantes. Dans EC, c'est précisément
le cas `r=m/2`, où les divisibilités GH donnent une réalisation entière
exacte. Les réunions couches0/1 et couches T-1/T sont connexes même
pour T=2. L'exception n'est donc pas dissimulée dans la constante.

L'inégalité EC.14 est la stabilité AM–GM d'Aldaz suivie de
`(sqrt(t_i)+sqrt(t_j))^2<=8m`. Elle reste valable sur le bord. Pour
`alpha_v=(p_v-p*_v)/p*_v`, chaque monôme donne EC.15. La connexité
implique, par un chemin minimum–maximum de longueur au plus N-1,

```text
(max alpha-min alpha)^2 <= (N-1) Q_E(alpha).
```

Comme `sum_v p*_v alpha_v=0`, chaque valeur absolue est inférieure à
cette oscillation. D'où le facteur `N(N-1)` d'EC.17. Cette preuve
n'utilise pas la connexité d'un concurrent arbitraire : elle s'applique
au support complet contenu dans le témoin construit.

Avec `q>=4M`, le plancher contient au moins `q/(4M)` copies de chaque
cellule dominante. Recalcul des constantes :

```text
gamma = 1/[64 M m^2 T^2 N(N-1)],
||g||_2^2 <= 4 N R^2/(T^2 q^2),
||g||_2^2/(4 gamma q)
 <= 64 M m^2 N^2(N-1) R^2/q^3.
```

Le majorant EC.3 est ainsi global sur le produit des simplexes.

## 4. Contrôle de la preuve globale

**Asymptotiques.** Poser `p=r/m`, `beta=Tp-floor(Tp)`,
`g=Tp(1-p)` et `V=T^2p(1-p)-beta(1-beta)`. La dérivée logarithmique
de la fonction GH en z=1 est `g/mu`. Sa dérivée seconde logarithmique
limite est `-V`. On a V>0 : la variance minimale d'un entier de moyenne
Tp vaut beta(1-beta), strictement inférieure à la variance
`T^2p(1-p)` de la loi sur {0,T}, puisque T>=2 et 0<p<1. Le théorème
local des fonctions implicites au paramètre `1/q=0`, puis l'unicité
GH de la racine, donnent bien `z-1~g/(Vq)` et
`lambda-mu=O(1/q)`. Ce calcul a été refait indépendamment.

**Offsets bornés.** La dualité du mode restant avec les autres vecteurs
uniformes donne exactement ES.6, avec exposant `P=T/(T-1)` et facteur
m correct. Sur [0,n], la minoration du second dérivé de x^P par
`P(P-1)n^(P-2)` est valide aussi pour P<2, par intégration au bord.
Comparer avec `nu(A)<=mu+O(1/q)` borne uniformément les offsets
entiers `d_i-q` de tous les modes.

**Lissages.** Les différences entières bornées et la décroissance de
leur somme de carrés rendent fini l'ensemble des matrices de lissage.
La perte Jensen d'une colonne mélangeant deux niveaux est donc
uniformément `Omega((u-v)^2)=Omega(q^-2)`. Dans ES.9 elle est multipliée
par une norme d'ordre q ; elle contredit le majorant `O(q^-3)`.
L'absence de colonne mixte préserve les sommes de groupes, mais ne
force pas la matrice à être l'identité. La rédaction maintient cette
distinction nécessaire.

**Couches.** Les sommes de groupes suffisent à fixer la moyenne du
nombre de hauts. Chaque cellule entière extérieure coûte
`Omega((z-1)^2)=Omega(q^-2)` par la sécante discrète. Aucune marge
individuelle équilibrée n'est utilisée avant cette exclusion.

**Degrés individuels.** Après confinement, un bas de degré au moins
q+1 donne `T partial_i F>=q+1`, tandis qu'un haut de degré au plus q
donne `T partial_i F<=q`. Puisque `F=mu+O(1/q)`, la dérivée dans l'un
des deux sens de `e_i-p*` reste éloignée de zéro. Le point p* reste
uniformément intérieur ; un segment de taille `Theta(1/q)` y est
admissible dans ce sens. Le contrôle du second dérivé par `O(n)`
donne un gain `Omega(1/q)`, incompatible avec EC.3. Les sommes de
groupes imposent enfin l'égalité de chaque degré avec q ou q+1.

Tous les arguments sont uniformes sur les minimiseurs, sans hypothèse
de connexité, de symétrie ou de positivité de leur maximiseur propre.
L'ordre action–observation, les noyaux communs et les mémoires restent
ceux de GH ; aucun registre ou aléa persistant supplémentaire n'est
introduit.

## 5. Attribution et limites de cette revue

Le théorème de proximité de Cook–Gerards–Schrijver–Tardos couvre déjà
l'existence d'un arrondi à distance bornée sous faisabilité entière.
La construction EC donne ici une preuve élémentaire explicite et
n'en dépend pas. La stabilité AM–GM est connue. Le théorème matriciel
de Ben-Shimon–Eisner–Hoory porte sur la relaxation à cellules réelles.
Leur combinaison ne permet pas d'attribuer automatiquement à ces
sources le théorème ES pour tous les minimiseurs entiers. Inversement,
l'audit borné n'établit aucune nouveauté d'ES.

Cette revue ne constitue ni un certificat informatique de tous les q,
ni une formalisation compilée. Les essais finis éventuels et leur
validation relèvent de leurs rapports distincts.

## 6. Complément : version finale ES et profils centrés

Le complément final de `eventual_integer_structure.md`, section7,
a été relu avec l'intégralité de `eventual_layer_counterexamples.md`,
notamment EL.10–15 et le corollaire EL.1. Les empreintes précédentes
sont conservées comme historique de la première revue. Versions finales :

```text
dccf42f7ffccd7989fcb3f3978140095c8b76b5665980374a85f9b8bf1115be3  eventual_integer_structure.md
abf29b92d32c6bf8bce1a9087f2281982d40fa8857aca4ea581a781aa2ed145e  eventual_layer_construction.md
```

Aucune erreur identifiée dans ce complément. EL borne d'abord le
gradient résiduel uniformément, puis choisit le pas admissible
`g_v/(Hq)` ; le gain `g_v^2/(2Hq)` impose `g_v=O(1/q)`, puis un écart
de degré de couche `O(1)`. Le réseau de dénominateur fixe donne bien
la finitude des profils CENTRES, sans borner le nombre de tenseurs
réalisant un profil. Il n'y a pas d'hypothèse circulaire de petitesse
du gradient dans le choix du pas.

Le passage de `M_q-lambda_q=O(q^-3)` au succès donne les ordres
absolu `q^(-(T+4))` et relatif `q^-4` d'ES.13 : le facteur dérivé de
`x^(-T)` est de l'ordre `q^(-(T+1))`. Enfin le Taylor EL.10–12 donne
le correctif positif `g^2/(2Vq)` d'ES.14. La correction entière
`O(q^-3)` ne modifie pas ce terme. Ces garanties concernent la norme
optimisée et le succès optimal ; elles ne sont pas attribuées à tout
choix de poids rationnels du constructeur.
