# Revue locale — optimalité spectrale des calendriers et minoration causale

13 octobre 2026. Revue de l’auteur, sans tiers ni sous-agent. Onze nouveaux modules de preuve contiennent 57 théorèmes ; un douzième module affiche toutes leurs hypothèses et leurs axiomes. Les compilations de développement sont propres. Le rejeu intégral gelé reste le critère d’acceptation du jalon ; son rapport et les contrôles de complétion donnent le résultat définitif.

## Interface et quantificateurs

Le type de labels L est fini, et explicitement non vide pour la formule inverse cubique et l’atteinte. Trois applications f_t:L→Fin16 définissent les blocs. A(e) compte les labels dont les trois blocs forment la cellule e ; les labels parallèles restent distincts et contribuent leur multiplicité naturelle. Une ligne b_t(s,·) est une vraie `Distribution L`, donc ses poids sont non négatifs et leur somme vaut1. Le support dans le bloc n’est exigé que pour une ligne occupée.

La norme ν(A) est `Tensor.norm (castTensor A)`, maximum de l’évaluation multilinéaire sur trois profils indépendants p_t≥0, avec Σ_i p_t(i)³=1 pour chacun des trois modes. Aucune réduction diagonale ou symétrie des profils n’est supposée. Le succès du calendrier aux actions constantes est le produit des trois poids d’incidence, par l’identité de transcript compilée au jalon020.

Pour chaque f, un même b est choisi avant le label testé et garantit à tous les labels un produit au moins ν(A)⁻³. Réciproquement, pour chaque famille c de lignes normalisées, il existe un label dont le produit est au plus ν(A)⁻³. Les quantificateurs portent sur toutes les lois réelles normalisées ; il ne s’agit ni d’une grille rationnelle ni d’une recherche bornée.

## Borne nécessaire, y compris au bord

`CausalCalendarSpectralBound` prouve d’abord 27abc≤(a+b+c)³ pour a,b,c≥0 par une identité polynomiale et des carrés pondérés. Si r≥0 et r³≤uvw, la monotonie du cube donne

    3rxyz ≤ ux³+vy³+wz³.

Tous les facteurs peuvent être nuls. Pour chaque label, les facteurs u,v,w sont ses poids d’incidence et x,y,z les coordonnées correspondantes d’un profil compétiteur. Après sommation, chaque terme de mode est au plus1 : on majore la somme sur les incidences par la somme sur toutes les lignes, puis on utilise leur normalisation et la contrainte de cubes. Cette étape n’a pas besoin de l’hypothèse de support.

L’identité `calendar_tensor_sum` relie l’évaluation réelle à la somme sur les labels. Un vrai maximiseur donne rν(A)≤1. La conversion ultérieure pose r=s^(1/3), avec s≥0 et r³=s prouvés ; elle inclut s=0. La positivité de ν(A) est démontrée séparément avant toute inversion : une cellule occupée contient au moins un label et le profil de base de cette cellule donne A(e)≤ν(A).

## Variations des vrais maximiseurs

`TensorAdditiveVariation` ajoute t≥0 à une seule coordonnée d’un seul mode. L’évaluation varie exactement de t·modeSlope ; la masse cubique du mode varie exactement de 3p²t+3pt²+t³. Le lemme de normalisation déjà compilé, qui accepte les coordonnées nulles, donne l’inégalité cubique contre la vraie norme.

Après soustraction et factorisation par t>0, un passage à la limite à droite impose

    modeSlope(A,p,r,i) ≤ ν(A) p_r(i)².

La preuve ne suppose pas p_r(i)>0. Elle requiert explicitement A≥0, p dans le domaine unité, une évaluation égale à la vraie norme et ν(A)>0. Les identités de variation sont polynomiales exactes ; aucune assertion de hessienne ou de troisième dérivée n’est ajoutée.

`TensorCellBasis` prouve que l’évaluation d’un profil de base est exactement la cellule choisie, puis la positivité de la norme à partir d’une cellule positive. Chaque mode d’un profil unité a au moins une coordonnée strictement positive.

Pour un tenseur B strictement positif en toutes ses cellules, chaque `modeSlope` est strictement positif : deux coordonnées positives des autres modes donnent un terme positif de la somme. L’inégalité de variation impose donc la stricte positivité de chaque coordonnée de chaque vrai maximiseur. L’identité d’Euler et la normalisation des cubes donnent une somme nulle de défauts non négatifs. Chacun est nul ; diviser par une coordonnée est alors légitime. `TensorPositiveStationarity` conclut

    margin(weightedTensor(B,p),r,s) = ν(B) p_r(s)³.

La positivité et la stationnarité sont ainsi des conclusions, sans hypothèse supplémentaire d’interiorité ou d’unicité.

## Construction des lignes sur les seuls labels originaux

Pour B strictement positif et majorant A, `CausalPositiveSpectralCalendar` choisit un vrai maximiseur p et propose, à chaque incidence réelle du label i,

    w_t(i) = p_0(f_0(i)) p_1(f_1(i)) p_2(f_2(i)) / (ν(B) p_t(f_t(i))³).

Tous les dénominateurs sont strictement positifs. L’identité exacte des marges calendaires, A≤B et les équations spectrales montrent que la somme des poids proposés dans chaque ligne est au plus1. Leur produit pour chaque label est exactement ν(B)⁻³, sans oublier les multiplicités des labels.

`CausalIncidenceCompletion` ajoute la masse restante à un représentant du bloc occupé. Il n’applique aucun facteur qui diminuerait un poids proposé. La ligne est une distribution normalisée, le support utile est conservé et le produit de chaque label ne diminue pas. Pour un bloc vide, un label arbitraire fournit une ligne normalisée ; aucun support dans l’ensemble vide n’est imposé. L’ensemble de labels est inchangé.

## Supports singuliers et compacité

`TensorPositiveRegularization` définit B_n(e)=A(e)+1/(n+1). Chaque B_n est strictement positif, majore A et converge vers A ; la vraie norme converge également par la continuité déjà compilée.

Les calendriers construits pour B_n utilisent uniquement les labels de A, même si B_n possède des cellules supplémentaires. `CausalEmissionCompactness` représente toutes les lignes par un tableau réel fini, avec contraintes fermées de non-négativité et de somme1. Chaque poids est entre0 et1 ; le domaine est donc compact. Une même sous-suite fait converger toutes les lignes et tous les poids. Les équations de support des blocs occupés restent vraies à la limite.

La norme ν(A) est positive car L est non vide. La continuité de l’inversion cubique et des produits permet de conserver pour chaque label le minorant ν(A)⁻³. `CausalCalendarSpectralAttainment` couvre ainsi cellules nulles, composantes séparées, blocs vides et labels parallèles. Aucune hypothèse de support connexe, de degré positif dans tous les états ou de positivité du maximiseur limite n’apparaît dans son énoncé.

`CausalCalendarSpectralOptimality` joint cette atteinte et la borne nécessaire. Le choix du label le moins favorisé est justifié par la finitude et la non-vacuité de L. Tout tenseur du domaine entier D6 est réalisé par un calendrier, pour tout q naturel, y compris0.

## Minoration du minimax original

`CausalD6SpectralLowerBound` repart de `d6_calendar_success_from_worst`, démontré depuis le transcript causal original au jalon020. Pour toute machine M, le calendrier choisi a tous ses succès au moins1−d6WorstCaseError(q,M). La borne spectrale, puis M_q≤ν(A), donnent

    1−M_q⁻³ ≤ d6WorstCaseError(q,M).

La positivité de M_q est déjà prouvée pour tout q, y compris0 ; le sens des inversions cubiques est vérifié. Passer à l’infimum sur toutes les machines communes donne1−M_q⁻³≤ε_q. La définition de ε_q reste l’infimum du supremum des erreurs TV du transcript complet sur labels et politiques comportementales adaptatives. Aucune formule spectrale n’est insérée dans sa définition.

Les machines calendaires actuellement utilisées ignorent l’action dans leur génération d’observation. Le transport contrôlé z↦z+a modulo16q+10 reste nécessaire à la majoration opérationnelle. La formule calendaire n’affirme donc pas encore ε_q=1−M_q⁻³, ni les limites de succès causales.

## Vérification et conservation

Le nouveau rejeu reprend les 213 modules du rapport020 contrôlé par empreinte, puis les onze nouveaux modules et leur audit : 225 modules et 1214 déclarations auditées. Il contrôle 29 générateurs avec `--check`, neuf dépendances Git figées et les seuls axiomes logiques `propext`, `Classical.choice`, `Quot.sound`. Chaque compilation est bornée à540s, chaque lot de rejeu à590s ; un processus Lean avec deux threads est lancé à la fois. La somme des deux lots peut dépasser dix minutes.

Les tentatives échouées et avec avertissement restent archivées avec leurs sources, paramètres, commandes et journaux. Les dépendances ne sont utilisées qu’après compilation propre. Les 322 entrées du jalon020, les 4976 fichiers historiques protégés, les 262 affirmations scientifiques et les 23 anciennes entrées formelles sont conservés. Le manuscrit et son PDF restent inchangés. Tout est local, sans réseau, commit ou publication.

Le transport contrôlé, l’égalité du minimax, les dérivées/hessienne explicites, les autres conséquences arithmétiques/de rigidité et le rattrapage intégral des affirmations historiques restent ouverts. La présente spécialisation D6 ne clôt pas les formats IG généraux ni les anciens contre-exemples. Aucun nouvel audit de textes primaires externes n’est effectué ; aucune priorité n’est établie.

Une correspondance partielle conserve les énoncés originaux de FCL-031, FCL-037 et FCL-075 dans `causal_spectral_historical_correspondence_20261013.json`. Aucune de ces affirmations générales n’est marquée close. FCL-037 emploie une contrainte globale de norme et des exigences d’arêtes pondérées ; la conversion formelle avec les trois normalisations séparées de Lean, tous les nombres de tours et toutes les dimensions restent distincts. Les empreintes des preuves historiques garantissent leur conservation, sans constituer une lecture nouvelle des textes primaires externes ni une preuve de couverture intégrale.

## Résultat du rejeu accepté

Le rapport `validation_021/verification.json` confirme PASS sur les 225 modules et 1214 déclarations, dont 57 nouveaux théorèmes. Les lots durent 384.541913270s, 521.319469880s ; durée totale 905.861384810s. Aucun avertissement ni nouvel axiome. Les 322 entrées précédentes et les 4976 fichiers protégés sont conservés. Empreinte SHA-256 du rapport : `81fec2c49b2d1ae58220bb36fc52a010ff49ae694cd977bbd83ce80c93a18e31`. L’objectif intégral reste actif ; le transport contrôlé et l’inégalité minimax opposée restent ouverts.
