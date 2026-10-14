# Revue locale : extraction des minimiseurs et minoration globale

Revue de l’auteur, sans revue indépendante revendiquée. Cette note ne vaut pas
compilation : le rapport de rejeu et ses journaux font foi.

- `LayerLimitFeasibility` part des cellules réelles des couches, de leur
  non-négativité et support, des marges totales et des erreurs de première
  couche convergentes. Les marges normalisées convergent exactement vers
  `target 0` et `target 1`. `Feasible C` est une conclusion. Le filtre est
  explicitement non trivial ; aucune cellule limite positive n’est requise.
- `CanonicalProfileFeasibility` déduit les bornes naturelles de degrés, le
  centrage de chaque mode et le centrage haut du vrai profil entier central
  équilibré. L’équivalence CP déjà compilée fournit un plan `RealizesProfile`.
  La comparaison PB porte sur tous les couplages faisables, sans `ProfileMoves`.
- `CanonicalMinimizerSequence` choisit un vrai minimiseur à chaque paramètre.
  La stabilité fournit les permutations canoniques pour tous les paramètres
  assez grands. Les valeurs plus petites conservent le minimiseur initial.
  Ni centralité, ni équilibre, ni positivité des cellules ne sont supposés.
- La famille finie des profils fournit une sous-suite de profil exactement
  constant. La compacité conjointe des couches dans `[0,26]` et du véritable
  gap dans `[0,C0]` fournit une seconde sous-suite. La composition est
  strictement croissante, et préserve divergence et congruence éventuelle.
- Les vrais tests dominés par la norme donnent `energy(C,δ)≤L/γ`. Une valeur
  de la sous-suite satisfaisant centralité, équilibre et congruence fournit
  les conditions CP du profil constant ; PB donne `γE_*≤L`.
- Une bonne sous-suite ne suffirait pas seule à minorer toutes les valeurs.
  `IntegerGapGlobalLower` extrait d’abord toute sous-suite hypothétique de
  valeurs ≤a<γE_*, puis applique le résultat de cluster à cette sous-suite.
  La contradiction prouve la borne éventuelle et son énoncé sur toute la
  classe q≡7mod45. Les quantificateurs ε>0, ∃Q, ∀q≥Q sont explicites.

La majoration à limite positive, la récupération entière au profil exact,
la limite tensorielle complète, le raccord causal et le rattrapage historique
restent ouverts. Cette formalisation ne change ni le manuscrit/PDF ni l’audit
d’antériorité ; aucune priorité historique n’est établie. Tout reste local.
