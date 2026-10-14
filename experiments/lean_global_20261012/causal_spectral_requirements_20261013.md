# Préparation — borne et atteinte spectrales des calendriers

13 octobre 2026. Préparation de la prochaine formalisation, sans nouveau théorème compilé revendiqué. Les lemmes cités ci-dessous ont été lus dans les sources locales ; les étapes proposées restent ouvertes. La réduction spectrale et le succès contrôlé ne sont pas conclus par cette note.

## Objets de référence

Les étiquettes sont Fin(16q+10), les trois fonctions de blocs prennent leurs valeurs dans Fin16. Le tenseur naturel A compte les intersections avec multiplicité. `calendar_tensor_sum` transporte exactement une somme pondérée sur les cellules en somme sur les labels. `calendar_constant_probability` donne le produit des trois poids d’incidence. Chaque ligne de b est une vraie `Distribution`, donc normalisée et non négative.

La norme cible est `DegreeSix.Tensor.norm (castTensor A)`, maximum sur `unitDomain` de trois profils indépendants non négatifs avec somme des cubes égale à1 dans chaque mode. `TensorNorm.norm_maximizer`, `evaluate_le_norm`, `norm_nonnegative`, `norm_mono` et `TensorContinuity.norm_continuous` sont déjà compilés. Le théorème `weighted_norm_le` donne une borne à partir d’un potentiel strictement positif et de marges pondérées ; il ne fournit pas encore les poids de chaque arête/label et ne doit pas être confondu avec la formule recherchée.

## Borne nécessaire : voie polynomiale fermée

Formuler d’abord le lemme sans racine : pour r≥0, si chaque label i satisfait b0(i)b1(i)b2(i)≥r³, alors r·ν(A)≤1. Les b_t(i) abrègent b_t(f_t(i),i). Les profils compétiteurs peuvent avoir des coordonnées nulles ; aucun poids d’incidence n’est divisé.

Pour un profil p du domaine unité et une arête i, poser a=b0(i)p0(f0(i))³, b=b1(i)p1(f1(i))³, c=b2(i)p2(f2(i))³. Ils sont non négatifs. Une inégalité AM–GM sous forme cubique donne (a+b+c)³≥27abc≥(3r·p0p1p2)³. La monotonie du cube donne alors3r·p0p1p2≤a+b+c. On peut prouver la première inégalité par une identité polynomiale et des carrés pondérés, ou un lemme primaire de mathlib local, sans invoquer de dérivabilité au bord.

Après sommation sur les labels, chaque terme de mode est

    Σi b_t(f_t(i),i) p_t(f_t(i))³ ≤ Σs p_t(s)³ Σi b_t(s,i)=1.

La première inégalité est une majoration d’une somme sur les fibres par la somme complète, avec poids non négatifs. Elle n’exige même pas le support des lignes dans les blocs. `calendar_tensor_sum` et le vrai maximiseur de la norme donnent r·ν(A)≤1. Une conversion ultérieure avec s≥0 et r³=s fournit s·ν(A)³≤1 ; le cas s=0 doit rester explicite. La positivité de ν(A) pour une masse positive doit être dérivée avant toute inversion.

## Atteinte : régularisation et compacité à vérifier

Pour Aε=castTensor(A)+ε·1 avec ε>0, il faut prouver la positivité de toutes les coordonnées des vrais maximiseurs et leurs équations de stationnarité mode par mode. Ces équations ne sont pas encore des théorèmes du développement. La preuve peut utiliser une variation d’une seule coordonnée suivie d’une normalisation : l’objectif varie linéairement, tandis que la contrainte de cubes est un polynôme exact. Pour une coordonnée initialement nulle, le gain linéaire positif doit dominer le coût cubique de normalisation ; pour une coordonnée positive, les variations de deux signes doivent imposer la stationnarité.

Avec p positif et ν=ν(Aε), les équations attendues sont Σjk Aε(s,j,k)p1(j)p2(k)=νp0(s)² et les analogues. Pour chaque vraie arête e=(s,j,k), proposer les trois poids p0(s)p1(j)p2(k)/(νp_t(vertex)³). Leur produit est ν⁻³. Leurs sommes sur les seules arêtes réelles sont ≤1, par A≤Aε et stationnarité. Compléter la masse restante dans chaque bloc occupé donne des lois normalisées qui préservent les produits minorés. Les lignes vides sont arbitraires.

Choisir ε_n>0 rationnel tendant vers0. Le produit fini des simplexes de lignes est compact ; extraire une sous-suite, conserver normalisation/support et passer à la limite des produits. La continuité de la norme donne alors la minoration ν(A)⁻³. La masse positive implique ν(A)>0. Cette voie pourrait traiter simultanément composantes disjointes, cellules nulles, blocs vides et arêtes parallèles ; elle reste à formaliser entièrement et n’est pas une preuve compilée.

## Raccord opérationnel distinct

La forme normale aux actions nulles et les deux sens de réalisation des tenseurs fournissent la borne nécessaire depuis `d6WorstCaseError`. L’atteinte contrôlée nécessite encore une machine qui émet une proposition z et répond z+a modulo le nombre de labels, tout en mettant à jour son état à partir de z. Le transcript et les politiques doivent être reliés causalement ; aucune lecture gratuite du label ou de l’historique ne peut être introduite dans les noyaux.

Le jalon019 permet d’étendre ensuite une garantie uniforme sur les tables déterministes à tous les testeurs indépendants, y compris graines infinies à fibres mesurables. Ce n’est qu’après ce raccord et les comparaisons des infimum/supremum que ε_q=1−M_q⁻³ pourra être conclu. Les limites inverses cubiques actuelles restent tensorielles jusque-là.

Aucune nouvelle priorité ni lecture de texte primaire externe n’est revendiquée ici. L’objectif intégral comprend toujours dérivées/hessienne explicites, autres conséquences et rattrapage des262affirmations historiques.
