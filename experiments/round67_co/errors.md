# Échecs et corrections root67

- Les lectures de noms supposés de fichiers AR52 ont échoué ; la source
  effective est proofs/canonical_profile_congruences.md et le contrôleur
  experiments/round52_arithmetic/check.py. Aucun contenu absent supposé.
- Le premier schéma de packaging exigeait que toutes les ancres strictes
  continues passent. Trois cellules56+ échouent seulement sur des profils
  physiquement impossibles. La correction conserve les coefficients et
  contrôle explicitement la non-intégralité ou la congruence CP de ces
  singletons, sans supprimer de face convexe non triviale.
- L'élimination de t donne D strictement positif sur toutes les cellules
  testées, mais pas un numérateur angulaire de signe uniforme. Aucun
  théorème d'exclusion n'est tiré de ce seul diagnostic.
