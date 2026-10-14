# Revue indépendante — construction entière, référence par couche et racine GH

Date : 13 octobre 2026. Revue des signatures gelées, de leurs hypothèses et quantificateurs, ainsi que des audits de compilation archivés. Aucun source Lean n’a été modifié et aucune compilation n’a été relancée.

## Identité et provenance des compilations

Les sources et snapshots vérifiés ont des empreintes identiques aux trois valeurs demandées :

- GeneralTensorEventualConstruction.lean : SHA-256 a041c99adbfdf17aee081e825e7ad1b30c82d9e992702fffa7ba78a3272dd737. Audit construction_attempt_1791898463065354610 : retour 0, 13,95 s, limite 540 s, deux threads Lean.
- GeneralTensorLayerConstantReference.lean : SHA-256 948a31411d34a5805eae6667e437d727ce9fb367cd97cf66a85c02b9c09bbe19. Audit layer_constant_attempt_1791899654318550886 : retour 0, 4,58 s, limite 540 s, deux threads.
- GeneralTensorGHRootEstimates.lean : SHA-256 9b807e23f717c62d1c84f5347397910badd8afdcf0fe795664550f22e5e39f53. Audit root_estimates_attempt_1791899370207960598 : retour 0, 26,13 s, limite 540 s, deux threads.

Dans les trois JSON d’audit, la source est restée inchangée pendant la compilation; le snapshot archivé correspond exactement à la source et le journal est vide, avec l’empreinte SHA-256 d’un fichier vide. Cette provenance confirme la compilation des sources gelées, pas la fermeture des obligations FCL-071/072.

## Construction entière et support éventuel

GeneralTensorEventualConstruction contient une construction combinatoire de calendrier mixte pour les couches adjacentes k et k+1. Les hypothèses de moment combiné répartissent les R₀+R₁ lignes sans exiger une divisibilité séparée de chaque couche. Le calendrier typed réalise les degrés prescrits; le tenseur obtenu a masse, marges et support exacts. L’arrondi par plancher complète les résidus et donne une erreur cellule par cellule bornée par |Cell m T|+1, indépendante de q.

Pour chaque m,T≥2, q≥1 et 0<r<m, finite_gh_bounded_integer_reference fournit un même ensemble haut de taille r pour tous les modes, un minimiseur réel de relaxedMinimum et un tenseur entier avec marges q/q+1 et support k/k+1, à distance cellule par cellule au plus |Cell m T|+1. Ce témoin entier est un compétiteur admissible; le théorème ne dit pas qu’il minimise norm parmi les tenseurs entiers, ni ne borne norm A − relaxedMinimum.

Les théorèmes eventual_lower_layer_integer_support et eventual_both_layer_integer_support renforcent la conclusion pour q au-dessus du seuil explicite
max(2mT, 4D(|Cell m T|+1)), où D=|Cell m T|·T·m². Pour chaque format fixé m,T,r, ils fournissent un entier A dont chaque cellule de la couche basse active a poids au moins q/(4D). La borne s’étend à l’union des deux couches seulement si le reste supérieur IG est strictement positif; le cas de reste nul ne donne pas de borne linéaire dans la couche haute. Les deux résultats fournissent aussi un minimiseur relaxé C et la même erreur cellule par cellule constante.

## Référence réelle constante sur chaque couche

GeneralTensorLayerConstantReference vérifie les cardinalités et incidences des couches sous les hypothèses explicites de positivité des deux classes de labels et de T. Pour une couche j de M_j cellules, les formules de fibres donnent j M_j/(T r) pour un label haut et (T−j)M_j/(T(m−r)) pour un label bas. Ces formules établissent les degrés réels sans conditions de divisibilité. Les couches k et k+1 ont une cardinalité positive si les deux classes sont non vides et k<T.

constant_two_layer_data construit un tenseur réel constant sur chaque couche active, de masses a et b, et établit les quatre degrés de couche. finite_gh_constant_integer_reference s’applique à m,T≥2, q≥1 et 0<r<m. Il produit un ensemble haut commun aux modes, le tenseur C exactement égal à cette référence constante GH, avec C dans relaxedDomain et norm C=relaxedMinimum, puis un A entier à marges q/q+1, support k/k+1 et erreur cellule par cellule au plus |Cell m T|+1. Le cas de masse supérieure b=0 est inclus; la valeur constante sur la couche haute est alors nulle.

Cette conclusion établit l’existence d’une référence optimale symétrique, pas que tous les minimiseurs relaxés sont constants sur leurs couches. Le théorème terminal ne donne pas de minoration linéaire de A sur toutes les cellules actives. Séparément, le théorème de support éventuel fournit cette minoration pour un certain couple A,C, mais sa signature ne dit pas que son C est constant sur chaque couche. Les deux résultats n’exhibent donc pas encore, à eux seuls, un même couple portant simultanément ces deux certificats.

## Estimations de la racine scalaire

Pour m,T≥2, q≥1 et 0<r<m, finite_gh_quantitative_root fournit une racine réelle z>1 de l’équation GH.4, avec égalité exacte entre relaxedMinimum et finiteGHScalar à cette racine. Il prouve
1/((T+1)2^T) ≤ q(z−1) < 1
et la borne supérieure
relaxedMinimum ≤ q+r/m + (T+2T²2^T)/q.
La borne inférieure de séparation vient de l’équation racine et des incidences finies exactes; l’estimation de valeur utilise un reste quadratique des puissances sur [1,2] et l’annulation du terme d’ordre un dans le quotient. Le résultat vaut pour chaque jeu fini de paramètres indiqué. Il fournit une entrée de séparation de racine d’ordre 1/q, mais ne donne ici ni classification de quasi-minimiseurs ni stabilité FCL-072.

## Interface aux objectifs et frontière

La construction fournit un compétiteur entier aux marges exactes et un support actif quantifié; la référence par couche est un vrai minimiseur relaxé; les estimations de racine donnent sa valeur et une séparation explicite de z−1. Ces conclusions sont des composants utiles pour FCL-071. La sortie de construction choisit un groupe haut commun à tous les modes, et son résultat est existentiel; elle ne classe pas tous les tenseurs entiers proches de l’optimum.

Je ne trouve dans aucun des trois modules un énoncé de la forme norm A − evaluate A x ≤ C/q³, ni une borne de déficit de norme entier-relaxé en q⁻³. La seule erreur d’arrondi annoncée est une borne absolue, indépendante de q, cellule par cellule; l’estimation de valeur de la racine est d’ordre 1/q. Aucune conclusion q⁻³ ne doit être considérée comme acquise à partir de ces sources. Le raccord au contrôle variationnel/Poincaré et à FCL-072, ainsi qu’un théorème réunissant les sorties nécessaires pour un même témoin, reste distinct et ouvert.
