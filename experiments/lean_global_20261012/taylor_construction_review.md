# Revue — Taylor sur les segments réellement admissibles

13 octobre 2026. Revue de l’auteur uniquement. Les dix modules de preuve et l’audit des 46 nouveaux énoncés ont compilé proprement en développement. Le rejeu gelé de l’extension est accepté ; l’enregistrement local utilise la procédure de clôture associée. L’objectif intégral du laboratoire reste actif.

## Fonction et dérivées

La fonction est `probabilityObjective A`, sur les 48 coordonnées de Potential=Fin3→Fin16→ℝ, avec trois modes indépendants. Ses dérivées sont les véritables dérivées ambiantes de Fréchet. Le nouveau reste `probabilityTaylorRemainder A p d` est défini par G_A(p+d)−G_A(p)−DG_A(p)[d]−D²G_A(p)[d,d]/2, et non par un polynôme de coefficients supposés.

`TensorProbabilitySmooth` prouve la régularité de tout ordre autorisé par mathlib sur l’ouvert où chaque coordonnée probabiliste est strictement positive. Les identités de régularité et de dérivation acceptent des tenseurs réels signés. Aucune dérivée à une coordonnée probabiliste nulle n’est revendiquée.

`TensorProbabilitySegments` définit la droite p+u·d et prouve sa dérivée d. Pour le raccord entre p₀ et p₁, u∈[0,1], les bornes coordonnées communes a≤p≤b sont conservées, ainsi que les trois normalisations de simplex. Les simplexes sont fermés et admettent des zéros ; la condition a>0 intervient séparément pour Taylor.

`TensorProbabilityPath` identifie les trois dérivées scalaires successives à DG[d], D²G[d,d] et D³G[d,d,d]. Le passage aux dérivées itérées ordinaires utilise l’égalité locale des fonctions dérivées sur la préimage ouverte du domaine positif. Une seule valeur dérivée au point ne remplace pas cette égalité locale.

## Reste avec facteur 1/6

`ScalarSegmentTaylor` applique le théorème local mathlib `taylor_mean_remainder_lagrange_iteratedDeriv` à l’ordre deux, sur [0,1]. La régularité au point initial identifie les coefficients des dérivées dans l’intervalle aux dérivées ordinaires, y compris à son bord. Le facteur est exactement 1/6. Ce bord concerne le paramètre scalaire du segment, et non une coordonnée probabiliste nulle.

Pour deux extrémités coordonnées au moins a>0, l’identité de Lagrange est prouvée sans contrainte de simplex, sans borne supérieure et pour A réel quelconque. Pour le majorant quantitatif, les hypothèses supplémentaires sont A≥0 et les deux extrémités coordonnées au plus 1. La borne troisième déjà compilée et trois évaluations de norme opératorielle donnent

    |R_A(p₀,p₁−p₀)| ≤ 5·masse(A)·‖p₁−p₀‖³/(3a³).

Un corollaire déduit automatiquement la borne supérieure1 de l’appartenance aux simplexes. Aucun support connexe ni cellule strictement positive n’est requis pour ce majorant.

## Vrais maximiseurs

La localisation antérieure porte sur tout vrai maximiseur en amplitudes appartenant à `unitDomain`. Le raccord actuel passe à ses cubes, qui sont de vrais points des simplexes probabilistes. Les hypothèses sont q≥6, couches non négatives, support central exact, marges totales q+highIndicator, κ>0 fixé avec chaque cellule centrale au moins κq, R≥0 fixé et erreurs de marges de première couche de valeur absolue au plus R. La valeur du profil est exactement la vraie norme tensorielle.

La constante K est `localizationConstant κ R`. La norme sup de la différence des coordonnées probabilistes est majorée par la racine de la somme des48 carrés de déplacement, donc par √K/q². Si K/q⁴<1/4096, chaque coordonnée du maximiseur est strictement supérieure à 1/64. Le seuil découle de K/q⁴→0 et q→∞ pour tout filtre de paramètre naturel divergent ; les hypothèses sur les couches et maximiseurs sont éventuellement satisfaites. L’intériorité du maximiseur est une conclusion.

Le minorant κq n’est pas ajouté aux résultats concernant les essais ou les limites hessiennes singulières. La borne au bord historique reste la preuve AM–GM sur le domaine fermé.

## Essais réellement construits

`referenceTrial q h` est exactement referenceProbability(q)+((q:ℝ)⁻¹)²·h. La direction h est fixe, réelle et centrée séparément dans chacun des trois modes. Pour q≥6, les normalisations sont exactes. Sous q⁻²‖h‖≤1/64, le point est coordonnée par coordonnée au moins 1/64. Il appartient alors aux simplexes et est automatiquement au plus 1. Cette condition est finalement vraie, sans hypothèse sur les cellules limites. La distance exacte à la référence est q⁻²‖h‖.

## Reste après changement d’échelle

Le résultat général de décroissance accepte tout paramètre naturel divergent, tout tenseur éventuellement non négatif de masse 16q+10, deux familles d’extrémités dans un intérieur commun [a,1], a>0, et une borne de déplacement ‖d‖≤H/q², H réel fixe. Il prouve q³R→0. L’identité rationnelle normalisant le majorant donne une combinaison explicite de q⁻² et q⁻³ ; la conclusion utilise une borne de la valeur absolue, et non un solveur flottant.

Les corollaires pour les vrais maximiseurs et les essais vérifient effectivement ces hypothèses. Pour les maximiseurs centraux, la masse 16q+10 est déduite des marges totales, et non postulée. Pour les essais, la spécialisation générique n’exige que la non-négativité finale, la masse et le centrage de h.

## Développement énergétique effectif

`ProbabilityTrialLimit` déduit le vrai gradient sur toute direction centrée des limites coordonnées acceptées au jalon 024. La composante constante λ_q/3 s’annule par la somme nulle de h dans chacun des trois modes. Le gradient multiplié par q tend vers −15·dot(δ,h)/128.

Le résultat complet exige q naturel divergent, couches éventuellement non négatives et centrales, marges totales éventuellement exactes q+highIndicator, convergence de chaque erreur de première couche vers δ, et convergence de chaque cellule fusionnée normalisée par q vers celle d’un tenseur fusionné C. Il n’exige ni connexité ni positivité stricte de C, ni choix de maximiseur. La direction h est fixe et centrée par mode. Taylor, la limite hessienne et le reste nul donnent

    q³(G_A(referenceTrial(q,h))−G_A(referenceProbability(q)))
      → −15·dot(δ,h)/128−8·quadratic(C,h)/9.

`ProbabilityTrialEnergy` choisit h=−135u/2048, u centré par mode, et raccorde cette vraie limite à γ·objective(C,δ,u), γ=2025/524288, en réutilisant l’identité algébrique antérieure. La voie polynomiale autonome de la vraie limite entière D6 reste conservée.

## Validation et conservation

Le protocole distingue le socle déjà compilé de l’extension fraîche. Les250 modules du rapport 024 et ses1371 déclarations sont conservés : empreintes du rapport, de ses383 entrées et de leurs snapshots, des journaux propres et des artefacts compilés. Les11 nouveaux modules sont recompilés dans l’ordre des dépendances, sur399 entrées gelées. Tous les261 artefacts compilés sont archivés dans le nouveau dossier de validation. Les33 générateurs sont contrôlés, ainsi que les neuf dépendances épinglées et HEAD. Il ne s’agit pas d’une affirmation de recompilation nouvelle des250 anciens modules.

L’audit vérifie les46 nouveaux théorèmes, avec uniquement propext, Classical.choice et Quot.sound. Aucun sorry, admit, nouvel axiome, native_decide, unsafe, avertissement ou erreur n’est accepté. Les tentatives en échec et celles contenant des avertissements restent archivées avec leurs sources, commandes, paramètres et empreintes, notamment addition d’une constante, portée d’une somme, dérivée dans un intervalle et normalisation des compositions d’opérateurs.

Les383 entrées du jalon 024 et les4976 fichiers historiques protégés sont conservés. Le registre garde262 affirmations scientifiques et ajoute uniquement le jalon formel après acceptation. Chaque compilation reste bornée à 540 s, le rejeu de l’extension à 590 s ; au plus deux compilateurs indépendants ont été utilisés en développement et un seul dans le rejeu, chacun sur deux threads.

## Périmètre intégral

Les douze obligations D6 de calcul différentiel ne constituent pas l’ensemble des262 affirmations historiques. Les énoncés généraux073 et075 gardent une correspondance partielle : autres m,T,r, toutes les classes, contrôle général des profils, arithmétique et rigidité ne sont pas couverts par cette spécialisation. Les formats IG généraux, exigences pondérées, ancienne normalisation commune, champs et contre-exemples réfutant d’anciennes conjectures restent à formaliser dans leurs signatures complètes.

Manuscrit, PDF et HEAD conservés. Aucune nouvelle lecture primaire externe ni revendication d’antériorité ; nouveauté non établie. Tout local, sans commit ni publication.

## Acceptation de la validation gelée

validation_025 accepte la chaîne de compilation de 261 modules et 1417 déclarations auditées, dont 46 nouveaux théorèmes. Les 11 nouveaux modules sont fraîchement recompilés en 402.151 s ; la validation complète de cette extension prend 404.395 s, sous 590 s. Les 250 modules antérieurs restent ceux du certificat024, vérifiés et archivés, sans affirmation de nouvelle recompilation de ce socle.

SHA-256 du rapport : `7903349ef56fb1a85737765f8712d1a9f64f7c9d473a7b4d5609c79adc618b28`. SHA-256 du manifeste des correspondances : `5e4d5764c603f15e4882e3c74f244455ddfe7a5d40465fe672628daad75482a2`. Les douze obligations D6 de calcul différentiel renvoient toutes à l’audit accepté. Les correspondances historiques générales restent partielles ; FCL-140 général est prioritaire dans la suite. Objectif intégral actif ; aucune publication ni commit.
