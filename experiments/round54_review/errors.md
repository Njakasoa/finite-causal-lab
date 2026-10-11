# Incidents et pistes conservés

Aucun calcul scientifique ni test universel n'a été exécuté par cette revue.
Aucun échec numérique n'est masqué.

- Le chemin supposé `proofs/uniform_degree_global_solver.md` était absent.
  Le texte UD réel a été trouvé avec `rg` :
  `proofs/uniform_dimension_global_algorithm.md`, puis lu en entier.
- Une lecture groupée des trois longs fichiers de suivi a produit une
  sortie tronquée. Les passages courants et tous leurs changements depuis
  la base du tour 53 ont ensuite été lus séparément ; CS, UD et les deux
  projets de preuve54 ont été lus intégralement.
- La piste64 n'est pas réfutée : l'épigraphe compactifié donnait une borne
  valide mais moins fine. Root la conserve dans
  `experiments/round54/degree64_intermediate.md`. Le passage à32 élimine
  la variable d'épigraphe avant de compter les points critiques.
- Deux formulations initiales pouvaient prêter à confusion : M(B) n'est
  rationnelle qu'aux B rationnels, et la positivité sur U concerne L_B0,
  non le tenseur B0. Elles ont été précisées par root avant gel.
- Le lemme a été renforcé aux polynômes rationnels de degré au plus deux
  dont le maximum est coercif, sans convexité individuelle. Le chemin vers
  des cibles PD conserve la coercivité uniforme, même si ses polynômes
  intermédiaires ne sont pas convexes.

Les arguments invalides de perturbation arbitraire et de simple convergence
de valeurs de degrés bornés sont explicitement exclus dans `review.md`.
Aucun résultat des tours jusqu'au53 n'a été modifié.
