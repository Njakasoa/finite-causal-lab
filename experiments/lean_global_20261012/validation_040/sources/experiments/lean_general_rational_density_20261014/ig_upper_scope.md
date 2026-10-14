# Portée de la majoration supérieure générique IG

`GeneralTensorMaximizerIGUpper.lean` compile avec le helper du lot : code retour
zéro, journal strictement vide et source inchangée. SHA-256 final :
`510768aab61145232009f12d3b7ed298ab2de9c085c7cad322f969124ee868a8`.
Deux essais ont été archivés ; le premier compilait les trois premiers lemmes,
le second ajoute et compile le terminal. Les instantanés et JSON restent dans
le lot.

`singular_ig_centered_normalized_limit` applique le développement normalisé
G036 à des potentiels `w_n` quelconques, exactement centrés par les poids
`y_n^T`, convergeant coordonnée par coordonnée. L'identité du coefficient
quadratique avec `amplitudeEnergyObjectiveGeneral B δ c u` utilise les marges
unitaires de `B`. Ni stationnarité, ni inversion d'un graphe, ni positivité
stricte de `B` ne sont supposées.

`singular_ig_true_maximizer_cluster_limit` utilise la représentation inverse
normalisée exacte des vrais maximiseurs, y compris sur le bord du domaine.
Si leurs potentiels inverses convergent, le centrage non pondéré de la limite
est dérivé et le vrai gap de norme normalisé par `q^3` converge vers
`amplitudeEnergyObjectiveGeneral`. Cette convergence est une conclusion
conditionnelle sur **un cluster effectivement extrait**, pas une prémisse du
théorème supérieur.

`bounded_inverse_amplitude_subsequence` extrait ce cluster du produit fini
des intervalles compacts `[-W,W]`. Le terminal
`singular_ig_true_norm_eventual_upper` choisit les vrais maximiseurs avec
`norm_maximizer`, suppose seulement une borne éventuelle uniforme `W` de leur
potentiel inverse pour **tout** maximiseur, les données de limite G036 et
`amplitudeEnergyGeneral B δ c ≤ (L : EReal)`, puis conclut pour chaque
`ε>0` : `q_n^3 (norm A_n - evaluate A_n y_n) < L+ε` éventuellement. Une
extraction des indices récalcitrants prouve la conclusion pour toute la suite.
Aucune convergence des maximiseurs, borne préalable du gap, ni candidate
minimale n'est postulée.

Le terminal est générique : il ne comporte pas de paramètre `r` ni de
restriction `T=2`. Pour des tenseurs GH, la borne `W` devra être dérivée de
la localisation du module précédent ; cette dérivation exclut explicitement
`T=2` avec reste nul. Le présent module ne prouve pas encore un limsup GH
global, une équivalence liminf/limsup, ou une nouveauté scientifique auditée.
