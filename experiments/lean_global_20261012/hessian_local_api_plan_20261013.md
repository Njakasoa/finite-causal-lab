# Préparation technique locale des dérivées de Fréchet

13 octobre 2026. Lecture de la bibliothèque épinglée pendant le rejeu022. Ce document est un plan de preuve ; aucun énoncé nouveau n’y est déclaré compilé.

## Bibliothèque et interfaces vérifiées

Mathlib au commit d13f23b723b8a846827a245b89c10fc7d3f11612, Lean4.34.1. Les sources locales de `Mathlib/Analysis/SpecialFunctions/Pow/Deriv.lean` fournissent `Real.hasDerivAt_rpow_const` sous x≠0∨1≤p et `HasFDerivAt.rpow_const`, dont la dérivée est `(p*f(x)^(p−1)) • f'`. La positivité de chaque coordonnée implique ici la branche x≠0 ; aucune dérivée de la puissance1/3 en0 ne sera utilisée.

`Mathlib/Analysis/Calculus/FDeriv/Prod.lean` fournit `hasFDerivAt_apply`. `FDeriv/Mul.lean` fournit les règles `HasFDerivAt.mul` et `HasFDerivAt.smul_const` ; `FDeriv/Add.lean` fournit `HasFDerivAt.fun_sum`. `FDeriv/Congr.lean` fournit `Filter.EventuallyEq.fderiv_eq`. Ces signatures ont été lues, mais leur utilisation dans les nouveaux modules reste à compiler.

`Mathlib/Analysis/SpecialFunctions/Pow/Real.lean` fournit `Real.rpow_sub_one` sous x≠0, `Real.rpow_sub` sous x>0, `Real.mul_rpow` sous les non-négativités, `Real.rpow_mul` sous x≥0 et `Real.rpow_natCast`. Elles permettront de relier la dérivée issue de la bibliothèque à h/(3p_v) et de démontrer le raccord des cubes aux amplitudes. Toujours préciser le type réel de l’exposant1/3.

## Construction proposée et identification réelle

Commencer sur E=(Fin3→ℝ), avec sa norme usuelle de fonction finie, et h(p)=p_0^(1/3)p_1^(1/3)p_2^(1/3). Calculer une vraie `HasFDerivAt h` par trois règles de projection, puissance et produit. Définir ensuite le champ de dérivée comme somme de trois projections continues pondérées par h(p)/(3p_i), puis prouver qu’il égale `fderiv ℝ h p` dans l’ouvert positif.

Dériver ce champ à valeurs dans E→L[ℝ]ℝ au moyen des règles de produit, quotient, somme et multiplication d’une constante vectorielle. La positivité est ouverte, donc l’égalité avec la vraie dérivée est éventuelle au voisinage de chaque point positif. `EventuallyEq.fderiv_eq` permettra d’identifier la dérivée du champ à `fderiv ℝ (fderiv ℝ h) p`. Cette étape est indispensable : définir un tableau symétrique ne prouve pas qu’il est une hessienne.

Évaluer cette seconde dérivée sur deux directions et réorganiser les neuf termes par arithmétique exacte, sous les trois non-annulations explicites. Obtenir la somme des trois produits de différences, puis sa négativité sur une direction répétée. Pour le troisième ordre, dériver les coefficients du vrai champ de seconde dérivée et conserver l’identification locale avec l’itérée réelle. Le produit de trois puissances donne les coefficients10/27, −2/27,1/27 selon les multiplicités des indices.

Le raccord à `DegreeSix.Coupling.Potential` se fait par extraction linéaire continue des trois coordonnées d’une cellule. La somme finie pondérée par A fournit le vrai fonctionnel complet. La positivité requise ne porte que sur le point de dérivation ; A et ses cellules peuvent être nuls.

## Bornes explicites candidates à démontrer

Sur a≤p_v≤1 avec a>0, h≤1. Les coefficients de seconde dérivée ont module au plus2/(9a²), ceux de troisième au plus10/(27a³). Pour chaque cellule, il y a neuf termes de seconde dérivée et vingt-sept termes de troisième dérivée. Avec la norme sup sur les coordonnées, les majorants opératoriels prudents sont donc2/a² et10/a³ respectivement. Sous A≥0 et ΣA=16q+10, les bornes attendues sont

    ‖D²G_A(p)‖ ≤ 2(16q+10)/a²,
    ‖D³G_A(p)‖ ≤ 10(16q+10)/a³.

Ce sont des cibles de preuve analytique, pas des théorèmes Lean déjà vérifiés. Il faudra rendre explicites le type des applications multilinéaires, leur norme opératorielle et le passage des bornes directionnelles aux bornes de norme. La masse contrôle la somme, sans hypothèse de connexité ni minoration des cellules de A.

## Limite et Taylor

Après identification de la vraie hessienne, une somme finie des limites cellulaires et des quotients, aux références positives p*_q→1/16, doit donner −16/9 fois `Coupling.bilinear B z w`. Les deux couches sont sommées selon la définition existante ; vérifier signe, facteur et ordre des directions contre `bilinear_laplace`. Les limites de couplages singuliers sont admises pour ce calcul, car le point de dérivation reste intérieur.

Un Taylor ultérieur devra vérifier tout le segment dans un compact intérieur commun et utiliser la borne troisième réellement compilée. La courbure globale sur le domaine fermé, déjà compilée par AM–GM, reste indépendante de ces calculs. Aucune revendication de dérivabilité au bord, de symétrie des maximiseurs ou d’inversion d’un Laplacien singulier.

