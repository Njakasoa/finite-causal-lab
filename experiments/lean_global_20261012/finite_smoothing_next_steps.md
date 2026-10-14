# Prochaine obligation : lissage fini des tenseurs proches

## Frontière après le rejeu validation_013

La stabilité structurelle uniforme est compilée pour tous les tenseurs proches : centralité, équilibre individuel, permutations canoniques et famille finie commune de profils de première couche. Restent Taylor, hessienne, limites singulières, extraction compacte, faisabilité limite, récupération et limite tensorielle complète. La minoration des cellules n’est pas une conclusion générale de stabilité. Le plan antérieur reste ci-dessous.

## Frontière après le rejeu validation_012

La normalisation indépendante, l’absence uniforme de mélange entre niveaux, les groupes initiaux construits six/dix et leurs sommes de degrés sont compilés. Les couches extérieures sont exclues pour tous les tenseurs entiers proches au-delà d’un seuil commun. Cette centralité porte sur les groupes dérivés. Restent alignement canonique, équilibre individuel, profils de première couche bornés, Taylor, extraction, récupération et limite complète. Le plan antérieur reste ci-dessous.

## Frontière après le rejeu validation_011

Le lissage effectif avec longueur bornée, la famille finie commune aux tenseurs entiers proches, l’adjoint et ses matrices bistochastiques sont compilés. La minoration positive commune des coefficients, le défaut cubique pondéré et le test scalaire ramené au tenseur original sont clos. L’exclusion des mélanges entre niveaux reste ouverte ; elle exige encore la normalisation des tests et la contradiction asymptotique uniforme. Puis viennent centralité, équilibre individuel, profils de première couche, Taylor, extraction et récupération. Le plan antérieur est conservé ci-dessous.

Plan non compilé. Les offsets des marges totales sont bornés sans centralité
supposée. Il faut maintenant conserver les opérateurs effectifs de chaque
transfert, avant de déduire la séparation des niveaux bas et hauts.

## Sources déjà disponibles

- `TensorMarginBalancing.margin_transfer_mix` réalise chaque transfert de
  marge par un mélange avec une transposition d’étiquettes, de poids
  1/(D_ti−D_tj), avec écart naturel au moins 2.
- `margin_certificate_transfer` conserve non-négativité, masse, marges
  naturelles et contracte la norme. `exists_balanced_tensor` termine par
  la somme naturelle des carrés des degrés.
- `TensorBalancedDegrees` déduit exactement six marges q et dix q+1.
- `NearMarginOffsetFamily` fournit désormais un ensemble fini commun des
  offsets initiaux de tous les tenseurs entiers proches, q≥6.

## Garder les trajectoires et une longueur bornée

Le certificat existant oublie l’opérateur appliqué au tenseur original.
Enrichir la réalisation de `Blocks.Moves` par une liste de pas, les tenseurs
successifs et la composition des mélanges. Une induction sur la relation
permet de construire une telle liste, sans supposer une stratégie donnée.

La quantité réelle E_q(D)=Σ_ti(D_ti−q)² diminue de 2(D_ti−D_tj−1)≥2
à chaque pas et reste non négative. La somme des degrés est conservée, donc
la différence avec la mesure naturelle ΣD² est une constante. L’état
initial a E≤3[832(2+K)+25/4]. Une borne naturelle de cette constante borne
la longueur de toute trajectoire terminante et chaque offset intermédiaire.
Prouver la conservation et la descente, ne pas remplacer ce résultat par
une recherche de trajectoires sur une grille.

## Ensemble fini d’opérateurs

Une borne entière N des offsets donne 2≤D_ti−D_tj≤2N à chaque pas.
L’alphabet des pas (mode,indices,écart) est fini, et la longueur est bornée.
Les listes et leurs opérateurs finaux appartiennent donc à un ensemble
fini indépendant de q. Inclure les permutations finales qui orientent les
six/dix niveaux. Il n’est pas nécessaire de fixer une règle de choix des
paires si toutes les listes de longueur bornée sont traitées.

Définir pour chaque mode la matrice bistochastique du mélange et sa
composition. Prouver l’identité d’adjonction entre l’action tensorielle et
les profils transformés, ainsi que la contraction des sommes des cubes.
Les propriétés du tenseur lissé sont des conclusions du constructeur.

## Exclure les mélanges entre niveaux

Le test scalaire du tenseur lissé donne λ_q≤Φ_A(P0ᵀy,P1ᵀy,P2ᵀy).
Chaque facteur a normeℓ3≤1. Pour chaque matrice finale qui mélange une
colonne entre un bas et un haut, le défaut cubique quantitatif et les
poids positifs bornés inférieurement dans l’ensemble fini donnent un
défaut≥c(u_q−v_q)². Les limites scalaires et du normalisateur donnent
q(u_q−v_q)→constante non nulle, donc un défaut≥c'/q².

Comme ν(A)≤λ_q+K/q³ et λ_q/q→1, le test contracté serait finalement
strictement inférieur à λ_q. Construire le seuil uniforme pour toutes
les matrices du fini. Aucune colonne ne peut donc mélanger les groupes.
La bistochasticité donne six colonnes originales basses et dix hautes,
et leurs sommes de degrés sont 6q et 10(q+1). Cela ne prouve pas encore
l’équilibre de chaque degré individuel.

Ensuite seulement, le défaut entier des couches extérieures exclut le
support non central ; les variations locales et les bornes de Hessienne
prouvent l’équilibre individuel puis la bornitude de δ. La famille finie
des profils de première couche et la limite complète restent à établir.

## Route polynomiale pour le défaut de lissage

La contraction stricte peut elle aussi être traitée sans dérivées. Pour des
poids w_i≥0 de somme 1, des x_i≥a>0 et μ=Σw_i x_i, l’identité exacte est

  Σw_i x_i³−μ³=Σw_i(x_i−μ)²(x_i+2μ).

La moyenne μ≥a donne une minoration par 3a fois la variance, et

  Σw_i(x_i−μ)²=(1/2)Σ_ij w_i w_j(x_i−x_j)².

Une colonne du mélange avec un poids bas et un poids haut, chacun≥η,
a donc un défaut au moins3aη²(u_q−v_q)². La finitude des matrices fournit
η>0 commun. La somme des cubes d’au moins un facteur est≤1−c/q².
Les autres facteurs ont somme des cubes≤1 par bistochasticité.

Il est possible de rester en puissances cubiques : définir la normalisation
de trois vecteurs positifs indépendants, puis prouver
Φ_A(v0,v1,v2)³≤ν(A)³∏_tΣ_i v_ti³. Combiné au test λ_q≤Φ_A(Pᵀy),
on aurait λ_q³≤ν(A)³(1−c/q²). La borne ν(A)≤λ_q+K/q³ et λ_q/q→1
contredit cette inégalité à grand q, par des estimations polynomiales.
Ce passage doit être prouvé avec un seuil commun ; il n’est pas compilé ici.
