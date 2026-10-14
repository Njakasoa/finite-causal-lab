# Revue — dérivées réelles et hessienne du fonctionnel probabiliste

13 octobre 2026. Revue de l’auteur ; aucune revue indépendante revendiquée. Cette note accompagne la construction de dix modules de preuve et de leur audit. Les compilations propres et leur audit ont été confirmés par le rejeu intégral validation_023 ; l’enregistrement au registre est contrôlé séparément par le protocole de clôture.

## Domaine et fonction réellement dérivée

Les probabilités sont un élément de Potential=Fin3→Fin16→ℝ, avec sa norme sup de fonction finie. Le domaine admissible est le produit des trois simplexes fermés : p_ri≥0 et Σ_i p_ri=1 séparément dans chaque mode. Le fonctionnel G_A(p) est la somme sur Fin16³ des A_e multipliés par le produit des trois puissances réelles p_v^(1/3). Le raccord p=x³ et son inverse par puissances1/3 sont prouvés aux coordonnées non négatives, zéro compris. Le maximum admissible de G est exactement la vraie norme tensorielle existante, atteinte ; aucune normalisation diagonale ou symétrie des trois profils n’est introduite.

Les dérivées de Fréchet sont celles de cette fonction ambiante sur les 48 coordonnées, à un point dont toutes les coordonnées sont strictement positives. Elles ne sont pas des dérivées définies seulement sur une face du simplexe. Les identités de dérivation acceptent tout tenseur réel A, signé ou non ; A≥0 intervient dans la négativité de la hessienne et dans les majorations par sa masse. Aucune dérivée au bord probabiliste n’est revendiquée. La courbure globale au bord déjà compilée conserve sa preuve AM–GM distincte.

La définition existante `Tensor.norm A` est exactement le supremum de `evaluate A` sur les trois profils non négatifs normalisés séparément. Le raccord des maxima est valable pour tout A réel avec cette définition ; l’interprétation de norme tensorielle utilisée pour les minimiseurs concerne les tenseurs non négatifs. Les normes opératorielles des dérivées sont les normes usuelles des applications linéaires continues et gardent cette signification indépendamment du signe de A.

## Produits de puissances et dérivées itérées

Le calcul commence par un produit de trois puissances d’exposants réels arbitraires. Une première dérivée explicite est obtenue à partir des vraies règles de projection, puissance et produit. Diminuer successivement un exposant d’une unité produit des champs de dérivées secondes et troisièmes. Leur dérivation est prouvée, et les égalités avec les itérées `fderiv` sont établies localement sur l’ouvert positif. La dérivée de Fréchet d’un champ opératoriel n’est donc pas remplacée par un tableau défini avec les coefficients espérés.

La spécialisation aux exposants 1/3 donne les coefficients normalisés suivants : h/(3p_i) au premier ordre ; −2h/(9p_i²) en diagonale et h/(9p_ip_j) hors diagonale au deuxième ;10h/(27p_i³), −2h/(27p_i²p_j), h/(27p_ip_jp_k) au troisième selon les répétitions des indices. Les coefficients sont déduits des règles de dérivation et simplifiés par arithmétique exacte.

La vraie hessienne du monôme s’écrit −h/9 fois la somme des trois produits de différences z_i/p_i−z_j/p_j et w_i/p_i−w_j/p_j. Sa négativité sur une direction répétée est démontrée. Une extraction linéaire continue sélectionne les trois coordonnées d’une cellule ; le transport des trois dérivées, puis leur somme finie pondérée par A, identifient les vraies dérivées tensorielles. Les coordonnées absentes de chaque cellule ne sont pas lues par cette extraction.

## Normes et bornes uniformes

Les normes des dérivées sont les normes opératorielles emboîtées des applications linéaires continues. Les projections et leurs produits tensoriels ont norme au plus1. Sous a>0 et a≤p_v≤1, le monôme vaut au plus1 ; ses coefficients d’ordres deux et trois sont majorés en valeur absolue par2/(9a²) et10/(27a³). La somme des neuf et vingt-sept applications élémentaires donne les bornes prudentes2/a² et10/a³.

Les extractions de cellules sont contractantes pour la norme sup. Pour A≥0, sommer les bornes avec les poids A_e donne

    ‖D²G_A(p)‖≤2·masse(A)/a²,
    ‖D³G_A(p)‖≤10·masse(A)/a³.

Les énoncés spécialisés à masse(A)=16q+10 sont explicites. La connexité du support, la positivité des cellules de A et la faisabilité d’un couplage ne sont pas requises pour ces bornes.

## Laplacien et point de référence

Le point uniforme probabiliste est1/16 dans les 48 coordonnées, le monôme y vaut1/16 exactement. Pour les deux couches fusionnées d’un poids B arbitraire, la vraie hessienne en ce point vaut −16/9·bilinear(B,z,w), soit −16/9·dot(laplace B z,w). L’identité de somme de cellules fusionnées conserve exactement les deux couches et les multiplicités.

Sous convergence cellulaire de A_n/q_n vers un tenseur C et convergence des points probabilistes vers l’uniforme, les hessiennes normalisées convergent dans la norme opératorielle emboîtée vers le champ hessien de C au point uniforme. Cet énoncé général ne requiert pas que A ou C soient non négatifs. L’intérieur positif éventuel découle de la convergence des points et de l’ouverture du domaine. L’évaluation continue sur deux directions donne le raccord bilinéaire.

La référence effective est le cube du profil normalisé du paramètre scalaire déjà construit. Les limites antérieures de ses cubes donnent sa convergence vers1/16 ; pour q naturel≥6, elle appartient aux simplexes et toutes ses coordonnées sont dans [1/32,1]. Le raccord final s’applique à tout paramètre naturel divergent, à toutes les limites cellulaires des deux couches, y compris singulières. Aucune hypothèse de positivité de toutes les cellules limites, de centrage des directions ou d’inversion d’un Laplacien n’est ajoutée.

## Obligations distinctes et conservation

Le raccord du gradient résiduel aux vraies coordonnées et les coefficients matriciels détaillés dans les 48 coordonnées restent une obligation de présentation formelle distincte. Le reste de Taylor sur les points et segments effectivement admissibles demeure ouvert : une borne troisième compilée ne suffit pas à déclarer ce Taylor compilé. Les autres conséquences arithmétiques/de rigidité, formats IG généraux et l’ensemble des262 affirmations historiques restent dans le périmètre intégral.

Les tentatives échouées conservent leurs sources, commandes et journaux, notamment les annotations de projections, instances récursives des espaces de dérivées, égalités de sommes opératorielles, fusion des couches et évaluation des limites. Les compilations dépendent uniquement de modules ayant préalablement compilé proprement. Un processus Lean à la fois, deux threads, borne540s par compilation ; le rejeu préparé utilise trois lots sous590s chacun. Ses372 entrées comprennent les 356 entrées antérieures ;4976 fichiers historiques restent protégés.

Les trois axiomes logiques usuels propext, Classical.choice et Quot.sound sont les seules dépendances autorisées. Aucun nouvel axiome, sorry, admit ou native_decide accepté. L’audit généré contrôle83 théorèmes nouveaux. Le registre scientifique reste inchangé :262 affirmations. Manuscrit, PDF et HEAD sont conservés. Tout reste local, sans commit, publication ou nouvelle lecture primaire externe. La nouveauté et la clôture intégrale du laboratoire ne sont pas établies.


## Acceptation du rejeu gelé

Le [rapport accepté](validation_023/verification.json) valide 244 modules, 1335 déclarations auditées, dont 83 nouveaux théorèmes, 31 générateurs et 9 dépendances épinglées. Aucun avertissement ou nouvel axiome accepté. Les 372 entrées gelées sont conservées, dont les 356 entrées022, ainsi que 4976 fichiers historiques protégés.

| Lot | Modules | Durée en secondes |
| --- | ---: | ---: |
| 1 | 100 | 515.008043 |
| 2 | 90 | 272.686755 |
| 3 | 54 | 483.947578 |

Durée cumulée : 1271.642376s. Chaque lot est inférieur à 590 s et chaque compilation à 540 s.

Empreinte SHA-256 du rapport : `e76f73eb581b0a38902ec03fe9731ef392035b4bb2cb49034aec934ed3b2d45d`.

La correspondance des exigences ferme neuf blocs dans leur portée explicite ; les deux blocs de coordonnées restent partiels et Taylor reste ouvert. Les affirmations historiques FCL-073 et FCL-075 conservent leur portée générale et leur statut de correspondance partielle. Le [contrôle de correspondance](hessian_correspondence_integrity_20261013.json) protège aussi la préparation locale des coordonnées et de Taylor.

Empreinte SHA-256 du contrôle de correspondance : `5a76abbd78e71ba6433aa9474176fd70ee1ac89ea994a6490146f73c4833d632`. Objectif intégral actif ; aucune nouveauté historique ou clôture supplémentaire revendiquée.
