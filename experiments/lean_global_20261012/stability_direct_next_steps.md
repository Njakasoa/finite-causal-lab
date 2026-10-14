# Suite du raccord : localisation, stabilité et Taylor

## Frontière après le rejeu validation_013

La stabilité structurelle uniforme est compilée pour tous les tenseurs proches : centralité, équilibre individuel, permutations canoniques et famille finie commune de profils de première couche. Restent Taylor, hessienne, limites singulières, extraction compacte, faisabilité limite, récupération et limite tensorielle complète. La minoration des cellules n’est pas une conclusion générale de stabilité. Le plan antérieur reste ci-dessous.

## Frontière après le rejeu validation_012

La normalisation indépendante, l’absence uniforme de mélange entre niveaux, les groupes initiaux construits six/dix et leurs sommes de degrés sont compilés. Les couches extérieures sont exclues pour tous les tenseurs entiers proches au-delà d’un seuil commun. Cette centralité porte sur les groupes dérivés. Restent alignement canonique, équilibre individuel, profils de première couche bornés, Taylor, extraction, récupération et limite complète. Le plan antérieur reste ci-dessous.

## Frontière après le rejeu validation_011

Le lissage effectif avec longueur bornée, la famille finie commune aux tenseurs entiers proches, l’adjoint et ses matrices bistochastiques sont compilés. La minoration positive commune des coefficients, le défaut cubique pondéré et le test scalaire ramené au tenseur original sont clos. L’exclusion des mélanges entre niveaux reste ouverte ; elle exige encore la normalisation des tests et la contradiction asymptotique uniforme. Puis viennent centralité, équilibre individuel, profils de première couche, Taylor, extraction et récupération. Le plan antérieur est conservé ci-dessous.

## Frontière après le rejeu validation_010

La localisation de tous les maximiseurs en O(q⁻²), la minoration uniforme déduite d’une limite centrale positive et l’intériorité finale sont compilées. Le développement scalaire et l’étape des offsets de marges totales sont clos pour tous les tenseurs entiers proches, sans support central supposé. Les étapes restantes sont le lissage fini et la séparation des niveaux, la centralité et l’équilibre individuels, puis les profils de première couche, Taylor, extraction et récupération. Le plan antérieur est conservé ci-dessous.

Plan de travail, aucune obligation ci-dessous n’est attestée comme compilée
par cette note. La courbure globale et la majoration entière en q⁻³ ont leurs
propres sources et audit. Conserver la portée complète du point2 et ne pas
confondre la localisation d’un maximiseur avec la structure de tous les
tenseurs entiers quasi-minimiseurs.

## Prochaine conséquence directe : tous les maximiseurs

Pour un tenseur central équilibré B dont les cellules centrales fusionnées
sont ≥κq, κ>0, et le profil de première couche vérifie |δ_ti|≤R, la courbure
et la tangente exacte donnent, dès G_A(x)≥λ_q,

  c D ≤ Σ g_ti Δ_ti,
  c=κq/83165184,
  D=Σ Δ_ti², Δ=x³−y³, |g_ti|≤2R/(3q).

Appliquer `bounded_quadratic_envelope` avec c/2, puis sommer les 48
coordonnées : D≤48[2R/(3q)]²/c². C’est une borne explicite d’ordre q⁻⁴
sur D, donc d’ordre q⁻² sur la distance euclidienne. Elle est valable pour
tous les maximiseurs et tous les profils au moins aussi bons que le test
de référence. Elle ne suppose pas leur intériorité. La borne inférieure
uniforme y³≥1/32 et la petite distance permettront ensuite de placer ces
profils dans un compact intérieur, par exemple x³≥1/64 à grand q.

Pour une suite A_q/q→B∞ strictement positive sur toutes les cellules
centrales, la finitude de ces cellules permet de choisir κ>0 uniformément
à partir de leur minimum. Construire cette constante et son seuil, ne pas
la prendre comme une nouvelle hypothèse de la limite finale.

## Stabilité globale des tenseurs entiers proches

Le lemme `near` de main.tex, lignes285 et suivantes, porte sur tous les
A∈integerDomain q avec norm A−λ_q≤K0/q³, sans support ni équilibre imposés.
Ses obligations doivent rester distinctes :

1. Une vraie minoration de norme par les marges via le test ℓ3/ℓ(3/2), puis
   une convexité quantitative de x^(3/2) sur [0,16q+10], zéro compris,
   bornent les offsets entiers d_i−q. La borne λ_q=q+5/8+O(1/q) est encore
   à établir ; λ_q≤q+1 seule est trop faible pour ce contrôle.
2. Les transferts entiers de marges sont déjà construits et terminants.
   Il faut en conserver les matrices bistochastiques, borner le nombre
   d’étapes à partir des offsets et obtenir un ensemble fini de matrices
   indépendant de q. Aucun mélange entre niveaux bas et hauts n’est
   possible à grand q : son défaut cubique serait au moins c/q².
3. Les six/dix colonnes ainsi séparées déterminent des groupes originaux
   dont les sommes des marges sont 6q et 10(q+1). Cela ne prouve pas encore
   que chaque marge individuelle est q ou q+1.
4. Le défaut exact de la corde sur les couches extérieures est (t−1)²
   et t(t−1)². L’intégralité de leurs cellules et q(t−1)→45/128 excluent
   toute cellule extérieure. Les masses centrales sont alors exactes.
5. Une variation locale uniforme et une borne de Hessienne O(q) excluent
   les marges individuelles incorrectes, avant de contrôler δ.
6. La variation signée g/(Hq) donne g²/(2Hq) de gain. La proximité de norme
   force g=O(1/q), puis δ=O(1) avec la pente scalaire non nulle. Enfin,
   montrer l’appartenance au réseau rationnel et la finitude des profils.

L’étape1 est un prochain socle indépendant. Les résultats conditionnels
avec support central ou δ borné ne ferment pas ce lemme global.

## Développement local et limite complète

Définir les coordonnées cubiques du simplexe, puis les dérivées du
monôme (p0 p1 p2)^(1/3) sur un compact intérieur commun. Prouver les
bornes de troisième dérivée O(q), le calcul explicite de Hessienne et
sa limite −16L_B/9. Raccorder le développement uniforme aux vrais
maximiseurs localisés et au polynôme limite déjà compilé.

Compacité des tenseurs normalisés, extraction des profils, minoration
variationnelle y compris énergie infinie, récupération entière pour chaque
couplage rationnel positif, densité rationnelle et régularisation sont
encore nécessaires. La limite sur toute la classe q≡7mod45 ne doit pas
être déduite d’une simple borne O(q⁻³), d’une sous-suite choisie ou de la
seule famille canonique. Le raccord causal et les conséquences restent
ensuite dans le rattrapage intégral demandé.
