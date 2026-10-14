# Revue — gradient résiduel et coefficients hessiens

13 octobre 2026. Revue de l’auteur ; aucune revue indépendante revendiquée. Les cinq modules de preuve et leur audit ont compilé proprement en développement. Le rejeu intégral gelé validation_024 est accepté ; l’enregistrement local est effectué par la procédure de clôture associée. Ce jalon ne clôt pas l’objectif intégral.

## Fonction, domaines et coordonnées

La fonction est exactement `probabilityObjective A` du jalon023, sur Potential=Fin3→Fin16→ℝ, avec les trois modes indépendants. Les dérivées sont les véritables itérées ambiantes de fderiv. Le domaine de dérivation est l’ouvert des 48 coordonnées strictement positives. La base de coordonnées, son expansion et l’expansion de toute forme linéaire continue sont prouvées. A peut être réel signé dans les identités de ce jalon.

Pour toute amplitude y strictement positive, au point p=y³, la vraie dérivée sur z vaut la somme des marges de `weightedTensor A y`, multipliées par z_ri/(3y_ri³). La formule coordonnée est déduite par évaluation sur la base. Aucune contrainte de simplex ou de centrage n’est nécessaire pour cette première identité.

## Résidu central et limite de gradient

Le raccord central impose exactement le support `allowed`, les marges totales q+highIndicator, t≥1 et scalarStationarity(q,t)=0. La composante constante est scalarQuotient(q,t)/3. Le résidu vaut (1−t)t^(1−3σ)δ/3, où δ est l’erreur de marge de première couche par rapport à relaxedDegree. L’exposant est un entier : 1 pour σ=0 et −2 pour σ=1 ; aucune soustraction naturelle tronquée n’intervient.

Sur une direction centrée dans chacun des trois modes, la composante constante s’annule. Au point de référence réellement construit pour tout naturel q≥6, scalarQuotient devient exactement relaxedMinimum(q), donc la constante est λ_q/3. Les hypothèses de support et de marges restent présentes. La non-négativité des couches n’est pas requise pour ces identités algébriques.

La vraie coordonnée de gradient moins value/3 est reliée à `amplitudeResidual A y value` divisé par 3y_ri³. La limite résiduelle d’amplitude antérieure et la limite y_ri³→1/16 donnent alors q(DG_A(p*)[e_ri]−λ_q/3)→−15δ_ri/128. L’énoncé couvre tout filtre et tout paramètre naturel divergent ; support et marges sont éventuellement exacts, et les erreurs de première couche convergent coordonnée par coordonnée. Aucune positivité du couplage limite n’est ajoutée à cet énoncé.

## Cellules et matrice complète

Une coordonnée absente d’une cellule a projection nulle. Les vraies dérivées de cellule d’ordres un, deux et trois sont nulles dès qu’une des coordonnées différentiées est absente. Les énoncés couvrent chacune des positions des dérivées emboîtées, par une disjonction explicite. Les formules premières et secondes sur toutes les coordonnées sont prouvées, puis sommées pour le tenseur entier. Deux coordonnées distinctes dans un même mode ont un coefficient second nul pour tout A réel sur tout l’ouvert positif.

`probabilityHessianCoordinate` est défini par évaluation de la vraie dérivée seconde sur deux vecteurs de base. Au point uniforme, sa diagonale vaut −32/9 fois la somme des marges des deux couches. Entre modes distincts, le coefficient vaut 16/9 fois `pairedMargin`, la somme des poids des cellules contenant les deux sommets, dans les deux couches. Les six paires ordonnées de modes sont traitées. Un couplage `Feasible` a marge totale 1, d’où la diagonale −32/9.

Les limites coordonnées de la matrice sont déduites du raccord bilinéaire antérieur au point de référence construit. Elles couvrent tout paramètre naturel divergent sous convergence cellulaire de A/q vers les couches fusionnées de B, avec B réel quelconque. Les limites singulières et les cellules nulles sont admises ; la faisabilité intervient uniquement dans le corollaire de diagonale constante. Le nouveau calcul de coordonnées ne remplace pas la convergence opératorielle déjà compilée.

## Vérification et conservation

Le générateur produit 36 contrôles et audits d’axiomes. Les compilations acceptées ont un journal sans avertissement ni erreur ; les seules dépendances logiques autorisées sont propext, Classical.choice et Quot.sound. Aucun sorry, admit, nouvel axiome, native_decide ou unsafe n’est accepté.

Les tentatives échouées et celles contenant des avertissements restent archivées avec sources, commandes, journaux et empreintes. Les difficultés comprennent les imports de marges pondérées, la réduction des trois projections, les deux cas de puissance entière, les simplifications de produits et les instances des conditions de sommes. Les six sommes finales entre modes ont été explicitement retapées avant leur simplification, afin de conserver une expression de décision cohérente. Aucun échec n’est effacé.

Le contrôle préalable protège les 372 entrées du jalon023 et les 4976 fichiers historiques. Le nouveau rejeu fige 383 entrées, 250 modules, 32 générateurs et neuf dépendances épinglées. Un seul processus Lean de deux threads à la fois, compilation sous 540 s et chacun des trois lots sous 590 s. Le registre conserve 262 affirmations scientifiques ; le nouveau jalon formel est enregistré seulement après acceptation complète.

## Périmètre restant

Taylor sur les points et segments réellement construits reste ouvert. Les bornes troisièmes, le gradient résiduel et la matrice ne suffisent pas à déclarer ce reste compilé. Les conséquences arithmétiques/de rigidité, formats IG généraux, autres nombres de tours/états, exigences pondérées et la formalisation exhaustive des 262 affirmations restent dans le périmètre intégral. Les correspondances générales073 et075 restent partielles.

Manuscrit, PDF et HEAD conservés. Aucune lecture primaire externe nouvelle ; nouveauté non établie. Tout reste local, sans commit ni publication.

## Acceptation du rejeu gelé

Le rapport validation_024 accepte 250 modules et 1371 déclarations auditées, dont 36 nouveaux théorèmes. Lots : 100 modules en 526.795 s, 90 modules en 273.282 s, 60 modules en 517.909 s. Chaque lot reste sous 590 s. SHA-256 du rapport : `cc88cddd75b03581ca6055fefdc27f576c48074433d464ad478c174af1890c68`. SHA-256 du manifeste de correspondance : `f60542dc208f94a94fa6cf07dc08371a52339dc03df19e035142d7344c29ab3a`.

Les onze obligations compilées sur les douze de la liste de calcul différentiel renvoient toutes à des déclarations de l’audit accepté ; Taylor reste ouvert. Les affirmations historiques générales073 et075 conservent une correspondance partielle, sans changement de leur énoncé original. Le contrôle des constantes de préparation est rationnel exact et distinct d’une preuve Lean de Taylor. Objectif intégral actif.
