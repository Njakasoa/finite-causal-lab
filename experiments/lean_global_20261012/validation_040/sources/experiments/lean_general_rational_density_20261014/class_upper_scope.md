# Portée de la récupération et de la majoration par classe

`GeneralTensorGHClassUpper.lean` compile avec le helper du lot, code retour
zéro, journal final vide et source inchangée. SHA-256 final :
`ee0fbb470e350e36adf3d84d5240dba4f33fabebc9065cadb14492b10bef45bd`.
Les cinq essais sont archivés dans le lot, y compris les diagnostics du
premier et de l'avant-dernier essai.

`gh_uniform_class_seed_rational_recovery` choisit `P>0` avant `s,D,high,δ,B`.
Une graine est exigée dans la définition effective `ghClassSeedProfile` :
un tenseur naturel de taille `q₀≥2mT` de la classe, avec marges et support GH,
et dont le profil centré est exactement `δ`. La graine n'est pas supposée
minimisante. Toute cible IG rationnelle faisable à cette orientation fournit
ensuite, à chaque taille assez grande de la classe, un tenseur naturel
structuré ayant le même profil et un décalage cellulaire borné par une seule
constante.

`gh_scaled_integer_gap_le_recovered` compare le vrai minimum entier à la
norme de n'importe quel tenseur naturel récupéré. Enfin,
`gh_uniform_class_integer_upper_of_positive_rational_targets` combine cette
comparaison avec `gh_norm_eventual_upper_from_positive_limit`. Si des cibles
rationnelles positives sur tout le support dominant existent à énergie
arbitrairement proche d'un seuil réel `L`, il conclut, pour toute suite de
tailles divergente de la classe et tout `ε>0`, que le vrai gap normalisé est
éventuellement inférieur à `L+ε`.

Ce dernier résultat est conditionnel sur les cibles positives. Le module
`GeneralTensorGHClassLimit` les construit depuis le minimum variationnel
atteint, au moyen de `gh_ig_positive_rational_energy_approx`. La branche
coercive conserve l'hypothèse explicite `T=2 → layerRemainder>0`. Aucune
positivité du tenseur limite hors du support dominant n'est exigée.
