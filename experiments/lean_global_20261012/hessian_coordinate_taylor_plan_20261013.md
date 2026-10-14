# Préparation locale — coordonnées et segments de Taylor

13 octobre 2026. Préparation pendant le rejeu gelé du jalon hessienne. Ce document ne constitue pas une preuve Lean compilée et ne ferme aucune obligation supplémentaire. Aucune source Python ou Lean du rejeu n’est modifiée.

## Gradient et tangente

Pour A réel quelconque et y strictement positif dans les48 coordonnées, poser p=y³. La prochaine identité à compiler est

    DG_A(p)[z] = Σ_r Σ_i marge(A pondéré par y,r,i) z_ri / (3 y_ri³).

La dérivée générale est déjà identifiée à fderiv. Le monôme en p vaut le produit des trois amplitudes y. Regrouper ensuite la somme des cellules avec `all_margin_test`, appliqué à z_ri/(3 y_ri³), plutôt que développer les4096 cellules. Cette identité s’applique à des tenseurs signés et n’exige aucune contrainte de simplex sur y.

Une base de coordonnées peut être définie par le produit des deux indicatrices de r et i. L’évaluation de l’identité générale donne le coefficient de chaque coordonnée. Appliquer alors `stationary_central_coefficient` à y=normalizedReference(t). Ses hypothèses restent explicites : support sur les cellules `allowed`, marges totales q+highIndicator, t≥1 et scalarStationarity(q,t)=0. On obtient la composante constante scalarQuotient(q,t)/3 et le résidu centralResidual(q,t,B).

Pour une direction z de somme nulle dans chacun des trois modes, la composante constante s’annule. La formule résiduelle attendue est (1−t)t^(1−3σ)δ/3. Choisir et préciser la convention de puissance pour l’exposant négatif ; les cas σ=0 et σ=1 permettent de prouver l’identité à partir de la définition rationnelle existante. Ne pas employer une soustraction naturelle tronquée pour 1−3σ. Le raccord à `amgm_tangent_displacement_identity` doit citer la vraie dérivée, et non seulement la coïncidence de coefficients.

## Matrice de la hessienne

La vraie hessienne uniforme vaut −16/9 fois `bilinear B`. Pour les vecteurs de base e_(r,i), il reste à compiler les évaluations suivantes, en conservant B réel quelconque jusqu’aux corollaires de faisabilité :

- même coordonnée : −32/9 fois la somme des deux marges de B en ce sommet ;
- coordonnées distinctes dans le même mode : zéro ;
- coordonnées dans des modes distincts :16/9 fois la somme des poids des deux couches sur les cellules contenant les deux sommets.

Pour un couplage faisable dont la marge totale vaut1, la diagonale devient −32/9. Ces conclusions peuvent être déduites de l’identité déjà compilée avec le Laplacien, après évaluation explicite de ses trois branches. L’absence d’une coordonnée dans une cellule donne séparément un coefficient nul, par `cellProjection`.

## Segments réellement admissibles

Poser d=p₁−p₀ et s(u)=p₀+u·d, pour u∈[0,1]. Si p₀ et p₁ appartiennent aux trois simplexes, prouver les trois normalisations de s(u). Si leurs coordonnées sont dans [a,1], avec a>0, prouver les mêmes bornes sur tout le segment. Ces faits doivent précéder l’application d’un théorème de Taylor.

Pour f(u)=G_A(s(u)), identifier successivement les trois dérivées scalaires aux véritables dérivées de Fréchet évaluées sur d. La borne troisième déjà compilée donne |f'''(u)|≤10·masse(A)·‖d‖³/a³ lorsque A≥0. La régularité continue requise sur le segment reste à démontrer à partir des puissances réelles sur l’ouvert positif.

L’API locale épinglée contient `taylor_mean_remainder_bound` dans Mathlib/Analysis/Calculus/Taylor.lean. Pour n=2, sa conclusion utilise le dénominateur2!, et fournit donc la borne prudente

    |G_A(p₁)−G_A(p₀)−DG_A(p₀)[d]−D²G_A(p₀)[d,d]/2|
      ≤ 5·masse(A)·‖d‖³/a³.

Le facteur1/6 usuel ne découle pas de cette signature précise. Une amélioration peut passer par le théorème de reste de Lagrange scalaire, avec ses propres hypothèses vérifiées. L’objectif immédiat est un contrôle explicite suffisant, sans annoncer un facteur non prouvé.

Raccorder enfin les extrémités aux références et maximiseurs effectifs. La référence a déjà des coordonnées dans [1/32,1] pour q≥6 ; pour le maximiseur, déduire une borne intérieure commune des résultats de localisation et de convergence pertinents. Ne pas supposer l’intériorité d’un maximiseur sur un support singulier sans la démontrer dans la portée considérée. La preuve globale au bord par AM–GM et la preuve polynomiale de la limite restent autonomes.

`central_maximizer_localization` fournit déjà une somme de48 carrés majorée par localizationConstant(κ,R)/q⁴. Ses hypothèses comprennent explicitement κ>0, un minorant κq sur chaque cellule centrale, des couches non négatives de support central, les marges totales q+highIndicator et un majorant R des erreurs de première couche. Pour K=localizationConstant(κ,R) fixé, il reste à relier cette somme à la norme sup de d, puis à choisir un seuil tel que ‖d‖≤1/64. Toutes les coordonnées du maximiseur et du segment sont alors au moins1/64. La masse vaut16q+10 ; le reste de Taylor est O(q⁻⁵), donc son produit par q³ tend vers zéro. Ce calcul de taux est une cible analytique de formalisation, pas une limite nouvellement compilée.

Les profils d’essai p_essai=referenceProbability(q)+q⁻²h pour une direction h fixe centrée par mode demandent un raccord distinct : la normalisation découle du centrage et la positivité d’un seuil dépendant de ‖h‖. Cette construction ne requiert pas à elle seule un minorant strict sur toutes les cellules du couplage limite. Préserver la distinction avec l’argument de localisation des vrais maximiseurs.

## Discipline

Cette préparation reste distincte des83 théorèmes du jalon hessienne. Ses propositions ne doivent entrer dans le registre des résultats compilés qu’après création des modules, compilation propre, audit, rejeu et correspondance des exigences. Préserver les372 entrées gelées, les4976 fichiers historiques, les262 affirmations scientifiques, le manuscrit/PDF et HEAD. L’objectif intégral reste actif ; tout reste local.
