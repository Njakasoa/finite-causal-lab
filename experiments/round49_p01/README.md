# Découverte p01 au tour49

Tous les calculs emploient Fraction et des expériences Python≤540s.
Les scripts ont été exécutés avec `python3 experiments/round49_p01/NOM.py`.
Chaque sortie correspondante est conservée sousNOM.json ; les échecs de
normalisation initiale sont dansfailures/.

Ordre motivé : representative, high_minus_full, integer_families,
family_critical, profile_probe, terminal_correctors, corrected_representative,
corrected_full, high_minus_intervals, mass_intervals, cube001_continuous.
Les intervalles terminaux seuls n'établissent pas un signe sur toutν.
Le correcteurligne11 permet la construction complète basse ; le correcteur
cube001 ferme les cartes hautes restantes. Les certificats indépendants sont
séparés dansround49_p01_certificate etround49_p01_high.

integer_families etfamily_critical sont des diagnostics auxiliaires, non
requis par les théorèmes49. Le profil isolé n'est pas une recherche exhaustive.
Les intervalles de coefficients incompatibles ne sont pas des théorèmes
d'impossibilité physique. corrected_full.py/.json etmass_model.py sont gelés
comme dépendances du manifeste P01L49.
