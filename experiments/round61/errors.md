# Erreurs et limites61

- Premier appel du constructeur LP : lignes tuple incompatibles avec
  l’ancien solveur qui ajoute une colonne liste. Corrigé par conversion.
- Deuxième appel : conversion en listes d’entiers, causant des divisions
  flottantes dans l’ancien solveur. L’inégalité duale a rejeté le résultat.
  Corrigé en convertissant TOUTES les entrées en Fraction avant résolution.
  Aucun certificat issu de ces appels rejetés n’est accepté ou importé.
- Les scanners restent flottants ; les itérés insuffisamment convergés
  sont conservés et ne sont jamais des contre-exemples exacts.
