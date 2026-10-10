# Revue indépendante de la limite de l'écart entier

10 octobre 2026, boucle seize, base `317b5de`. Relecture analytique
intégrale de `integer_gap_limit.md`, sections 1–9, et de la note
indépendante `integer_gap_variational_construction.md`. Aucun calcul
lourd, solveur flottant ou test fini n'a servi à valider les passages
asymptotiques. Cette revue ne constitue ni une formalisation compilée,
ni une évaluation de priorité scientifique.

## 1. Versions examinées et résultat de la revue

Empreintes SHA256 relevées après lecture :

```text
integer_gap_limit.md
6f5285376742ac6af55110a65520ba014f4c231b216da6a451acd91d7af51a3c
integer_gap_variational_construction.md
661b67dc28c873e5e1c2c5a7ba6b490876a5003f5c344ab64877b558e3063974
eventual_integer_structure.md
dccf42f7ffccd7989fcb3f3978140095c8b76b5665980374a85f9b8bf1115be3
eventual_layer_construction.md
abf29b92d32c6bf8bce1a9087f2281982d40fa8857aca4ea581a781aa2ed145e
eventual_layer_counterexamples.md
adf2333462304a0123efa4d1efc129bcc7421e7ca98e9cabdd0dbaf196d97276
../literature/round16.md
cde041fdc8ec04c1a9fabd4b7f8587b3a822a5680cd4f107171790ef6930f3f8
```

Aucun défaut dans l'argument mathématique d'IG.8 n'a été identifié.
Deux précisions de rédaction ont été signalées à l'auteur :

- §8, « ses minimiseurs ont delta=0, de norme nulle » : c'est la
  norme du **profil** qui est nulle, et non la norme du tenseur ;
- §2, expliciter que, pour `T=2,r=m/2`, `0` appartient à chaque
  `D_s` et `Phi(B,0)=0`. Cette branche se conclut directement ;
  l'argument de connexité de B0 en §7 ne la concerne pas.

Ces points n'invalident pas la preuve : la branche exacte est déjà
écartée explicitement lorsque la connexité devient nécessaire.
Les développements ci-dessous justifient la conclusion de la revue.

Complément de la même session : les deux précisions ont été relues
dans la version d'IG d'empreinte
`95a199392699da3898544730943ca6856452346bd570f8bd2d359bfc87e4b369`.
Le texte attribue aussi explicitement le programme continu au
théorème4.3 de Sagnol et renvoie à la note IV pour le contre-exemple.
Ces modifications résolvent les deux remarques ; aucun défaut
restant n'a été identifié. L'empreinte de la première version est
conservée ci-dessus pour tracer la portée de la relecture initiale.

## 2. Paramètres, couches et profils

La formule `h=Tr-km` donne `0<=h<m`. Les masses stabilisées sont

```text
a=(m-h)q+r(k+1-T), b=hq+r(T-k), a+b=mq+r.
```

Le seuil `q>=2mT` employé pour les graines est suffisant pour la
stabilisation du plancher GH, par EC.4. La masse de la couche haute
reste constante lorsque h=0 ; aucun passage ne lui attribue alors
une masse proportionnelle à q.

Pour toute table centrale équilibrée, chaque mode possède exactement
a incidences dans la couche k. Les degrés GH y ont la même somme,
donc `sum_i delta_(t,i)=0`. C'est cette identité qui place le profil
dans l'espace tangent U. Les choix des r états hauts peuvent être
orientés de façon fixe, par permutation des états dans chaque mode,
sans changer la norme ou les marges. ES justifie cette orientation
pour tous les minimiseurs éventuels.

Les contraintes définissant le polytope P gardent les degrés de
chaque couche, pas seulement les marges totales. Elles sont bien
la limite des contraintes à profil centré fixe. P est non vide
(B0), fermé, borné par sa masse m, et rationnel. Si h=0, sa couche
k+1 est nécessairement nulle, en accord avec la masse bornée b(q).

## 3. Période et récupération entière

La formule IG.1 est exactement la condition d'intégralité des deux
valeurs constantes de `P0 B0`. Puisque les degrés de cette table
sont entiers, `P0 u_v` est entier pour chaque sommet. Les parties
fractionnaires de `d*_v(q)` sont donc constantes modulo P0.

Une graine ne suppose ni saturation d'un semi-groupe ni arrondi
préservant automatiquement les contraintes. Son existence est une
condition explicite de D_s. Ajouter `H=P0 B0` conserve le profil et
augmente chaque marge de P0. Toutes les contraintes sont homogènes
pour cet incrément, y compris les deux familles de degrés de couche.

Pour un B rationnel de P et D multiple de P0 avec DB entier,
chaque entier `q>=q0` dans la classe possède l'écriture

```text
q-q0=jD+tP0, j>=0, 0<=t<D/P0.
```

La table `A0+tH+jDB` est non négative, entière et a exactement les
degrés voulus. L'identité

```text
A_q-qB=A0-q0B+tP0(B0-B)
```

donne une proximité bornée sur **toute** la classe. Le paramètre t
reste dans un ensemble fini. Lorsque h=0, la couche supérieure
provient entièrement de la graine : ce cas est également exact.
La constante de proximité peut dépendre de B, D et de la graine ;
aucune uniformité superflue n'est utilisée ensuite.

## 4. Laplacien et facteurs de normalisation

Pour une cellule e de T sommets,

```text
sum_(v<w dans e)(x_v-x_w)^2
 = T sum_(v dans e)x_v^2-(sum_(v dans e)x_v)^2.
```

Les degrés de B valent1 ; sommer donne IG.4. Si
`s_t=sum_i x_(t,i)`, la somme des coordonnées de `L_B x` dans le
mode t est `T s_t-sum_j s_j`. L'opérateur préserve donc U.

Au point uniforme, le monôme vaut1/m. Sa dérivée seconde dans la
direction x est

```text
-m/T^2 sum_(v<w dans e)(x_v-x_w)^2.
```

Cela confirme le coefficient de la Hessienne, et non seulement
son signe. Le gradient exact EC.12 donne `q g_q -> -c delta/T`.
L'optimisation de la quadratique sur l'image de `L_B|U` donne

```text
Phi=c^2/(2m) delta^t (L_B|U)^dagger delta.
```

Si delta n'est pas orthogonal au noyau, une direction du noyau
rend le supremum infini. Le pseudoinverse seul ne représente donc
pas la définition dans ce cas. Avec `L_B<=T I`, optimiser dans la
direction delta donne précisément
`Phi>=c^2 ||delta||^2/(2mT)`, facteur utilisé dans IG.2 et IG.7.

## 5. Liminf et égalité sous connexité

Pour x fixé, `p*_q+x/q^2` est admissible dès que q est assez grand.
Sur un compact intérieur, toutes les dérivées d'ordre trois d'un
monôme sont bornées, et la masse de A_q est O(q). Le reste de Taylor,
après multiplication par q^3, est donc `O(q^-2)` pour x borné.
La convergence `A_q/q -> B` suffit pour la Hessienne normalisée ;
une vitesse de convergence des coefficients n'est pas nécessaire.

Prendre le liminf du maximum, puis le supremum sur les directions
fixées, est légitime même si Phi est infinie. Cela prouve IG.13
sans hypothèse de connexité et sans échange du maximum avec la
limite d'une famille de directions non bornée.

Pour une limite positive sur le support connexe de B0, chaque
cellule de ce support apporte au moins `eta q` exemplaires dans
A_q. Les défauts AM–GM des autres cellules sont non négatifs.
EC.14–17 donne donc une coercivité **globale**, bord compris.
Comparer un maximiseur à p*_q impose un déplacement O(q^-2).
Taylor est alors uniforme sur tous ces maximiseurs et sa limite
quadratique possède une Hessienne strictement négative sur U.
La borne supérieure par Phi et le liminf précédent coïncident.

La note IV prouve plus généralement ce passage pour tout B connexe,
ce qui est compatible avec l'hypothèse suffisante employée dans IG.
Le cas `T=2,r=m/2` est exactement GH ; sa preuve ne requiert pas
de coercivité sur le support dominant déconnecté.

## 6. Faces singulières et rationalisation

La définition de Phi comme supremum d'affines continues en B
donne convexité et semi-continuité inférieure. La compacité de P
donne l'atteinte du minimum ; dans la branche non exceptionnelle,
B0 rend sa valeur finie pour tout profil de D_s.

L'ordre `L_((1-eps)B+eps B0)>=(1-eps)L_B` donne bien IG.17,
en changeant l'échelle de la variable d'optimisation. Pour Phi
finie, cette borne et la semi-continuité inférieure font converger
les valeurs régularisées vers Phi. La positivité sur le support
de B0 est préservée par une approximation rationnelle assez proche,
et l'inverse restreint à U est continu à chacun de ces points.

On fixe d'abord la régularisation et l'approximation rationnelle,
puis on applique la récupération entière à ce B fixé. Leur infimum
donne ensuite la borne globale. Il n'est pas nécessaire de choisir
des paramètres tendant vers zéro à une vitesse uniforme en q.
La preuve ne suppose donc aucune continuité du pseudoinverse au
bord ni égalité locale sur toutes les faces singulières.

Le contre-exemple IV.19–22 a aussi été vérifié algébriquement :
dans la composante binaire, `L delta=(5/3)delta`,
`||delta||^2=4` et `c=3/8`, d'où27/320. La somme directe à quatre
états double le facteur de Hessienne au point uniforme global,
d'où Phi=27/640, tandis que la norme de la somme directe prend
le maximum des normes des composantes. Ce calcul confirme que
la prudence sur les faces n'est pas seulement formelle.

## 7. Finitude, limite globale et classes obstructives

EL fournit d'abord une liste finie, indépendante de q, de profils
de **tous** les minimiseurs éventuels. Elle évite la circularité
qui consisterait à supposer d'emblée la borne explicite IG.2.
Sur une sous-suite de profil fixe et de coefficients normalisés
convergents, EC et IG.13 donnent

```text
c^2 ||delta||^2/(2mT) <= C.
```

Les profils dont le carré de la norme dépasse
`R=2mT(C+1)/c^2` ne peuvent donc revenir infiniment. Comme leur
nombre est déjà fini, tous disparaissent après un seuil commun.
Un minimiseur restant est lui-même une graine admissible ; cela
prouve la non-vacuité de D_s dans chaque classe.

Le liminf global vient d'une sous-suite réalisant ce liminf, puis
de l'extraction d'un profil constant et d'un B. Le limsup global
est majoré par chaque suite de récupération sur la classe entière.
L'infimum en B, puis le minimum sur D_s, réunissent ces deux bornes.
Les profils supplémentaires de D_s, même s'ils ne sont jamais
optimaux à q fini, ne faussent pas la majoration : chacun possède
sa propre récupération effective.

Les degrés GH ont dénominateur divisant L. Dans une classe où
les divisibilités échouent, delta=0 n'a aucune graine, par les cas
d'égalité GH. Tout delta admissible est alors non nul dans le
réseau `(1/L)Z`, d'où la borne positive
`c^2/(2mT L^2)`. Dans la branche exacte `T=2,r=m/2`, les degrés
GH sont entiers pour chaque q et fournissent delta=0 dans chaque
classe ; le minimum IG.8 vaut donc0 directement.

Enfin `lambda_q/q -> 1` et `M_q-lambda_q ~ C_s/q^3`
donnent par la dérivée de `x^(-T)` les deux limites IG.10, avec
le même facteur `T C_s`. Ces conclusions concernent le succès
optimisé et non les probabilités de poids rationnels arbitraires.

## 8. Attribution et portée

L'audit `../literature/round16.md` identifie précisément la
faisabilité périodique comme conséquence de Ginsburg–Spanier1966,
et le programme continu à profil fixé comme un c-optimal design
contraint couvert par Sagnol2011, §4.2, théorème4.3. L'énergie
inverse, les cas singuliers sous condition d'image et sa
formulation conique sont donc attribués à des outils existants.

La présente revue contrôle l'assemblage reliant cette énergie à
la limite entière dans IG.8, conditionnellement aux théorèmes
GH, EC, ES et EL déjà relus. Elle ne calcule pas toutes les
constantes en forme fermée, ne classe pas tous les minimiseurs
finis et n'étend pas le résultat à T croissant. Le corpus primaire
lu ne tranche pas la priorité de cet assemblage ; aucune
nouveauté ou importance majeure n'est établie par cette revue.
