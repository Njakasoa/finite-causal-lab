# Portée compilée — noyau complet et pseudo-inverse IG

Les cinq nouveaux modules root sont `GeneralQuadraticEnergy`,
`GeneralQuadraticPseudoInverse`, `GeneralTensorIGKernelGeometry`,
`GeneralTensorIGKernelEnergy` et `GeneralTensorIGPseudoInverseEnergy`.
Ils contiennent 34 théorèmes publics. Leurs sources finales compilent avec
journaux vides ; chaque essai antérieur reste archivé. Ils ne remplacent
aucune source G039 et ne suffisent pas seuls à certifier le futur lot global.

## Domaine effectif et noyau

Pour des entiers m,T>0, B est un tenseur réel non négatif arbitraire.
Ni marges, ni support GH, ni rationalité, ni connexité, ni plancher strict
sur les cellules ne sont ajoutés. Le potentiel δ est centré séparément dans
chaque mode. L’espace H est construit comme sous-module de l’espace euclidien
des coordonnées (t,i), avec les équations de centrage exactes.

L’incidence R est un vrai opérateur linéaire de H vers l’espace euclidien
des cellules et paires ordonnées de modes, de coordonnées
sqrt(B_e/2)*(x_(s,e_s)−x_(t,e_t)). Sa norme au carré vaut exactement Q_B(x).
Son noyau est caractérisé par l’égalité des coordonnées sur chaque cellule
de poids strictement positif. Le Laplacien L_H=R*R est construit sur H ;
l’adjoint contient donc le centrage requis. Le noyau d’une autre référence
ou le Laplacien sur l’espace non contraint ne lui sont pas substitués.

## Finitude et valeur exacte

Pour c≠0, l’énergie physique EReal est finie si et seulement si
δ·x=0 pour TOUT x centré vérifiant Q_B(x)=0. Le sens fini utilise les identités
de rang/adjoint en dimension finie pour construire v∈H tel que L_H v=δ.
Cette existence n’est pas une hypothèse du théorème de finitude. Si une
direction du noyau n’est pas annulée, les homothéties de cette direction
donnent exactement +∞.

Pour toute solution normale v, le carré complété donne la valeur
c²/(2m)*δ·v et tous les maximiseurs sont −cT v/m + ker R. Une pseudo-inverse
G est construite sur TOUT H : projection de la donnée sur (ker R)⊥ puis
unique solution normale orthogonale au noyau. Sa linéarité est prouvée,
ainsi que L_H G L_H=L_H, G L_H G=G et l’auto-adjonction de L_H G et G L_H.
Les deux produits sont exactement la projection orthogonale sur (ker R)⊥.

Sous la garde du noyau, l’énergie vaut c²/(2m)*δ·Gδ. Le théorème de dichotomie
donne ce réel ou +∞ selon la même garde. Employer cette formule finie sans
la garde serait faux. La formule normale finie elle-même tolère c=0 ;
l’équivalence de finitude et la branche infinie exigent explicitement c≠0.
Le cas B=0, les supports déconnectés et les cellules nulles sont inclus.
Pour m=1 ou T=1 les mêmes hypothèses et constructions restent valables ;
aucun résultat non dégénéré n’est affirmé à m=0 ou T=0.

## Frontière

La description combinatoire par composantes connexes, la formule Rayleigh
et les exemples de pseudo-inverse de la consultation restent analytiques,
pas de nouveaux théorèmes Lean retenus ici. Les poids signés, profils non
centrés et interfaces causales ne font pas partie de ces nouveaux terminaux.
Il n’y a ni finitude universelle de l’énergie ni assertion d’optimalité
opérationnelle. Le raccord D6/général complet, FCL-073 causal, FCL-075
intégral, les obligations historiques et l’antériorité restent ouverts.
