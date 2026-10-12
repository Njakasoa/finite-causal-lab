# Construction 77

Recherche locale sur les treize signes ouverts de huit cartes mixtes `w<X` : 48,49,51,109,110,111,112,162. Les trois certificats passent les rejeux exacts locaux et indépendants : 190 simplexes, 1 173 150 positions, 955 785 coefficients positifs, 342 faces exclues. Contre-revue finale favorable et 75 mutations rejetées. Paquet gelé sur accord explicite de la racine après stabilisation de la feuille revue.

`continuous_pilot.py` éprouve une relaxation continue et conserve les zéros flottants rejetés. `check_continuous_roots.py --output TEMP` certifie et rejette exactement les trois racines découvertes, sans exhaustivité. `probe.py` et `batch_probe.py` cherchent des séparateurs rationnels en lecture seule des outils75. `curate.py` écrit les coefficients explicites par sous-lot. `check.py --certificate PATH --output TEMP` est un rejoueur exact dont la seule écriture est TEMP ; modèle scalaire72 distinct du modèle matriciel74 de découverte.

Sous-lots :g48=(48,49,51),g109=(109..112),g162=(162). Les fichiers canoniques sont `certificate_g*.json` et `verification_g*.json`. La portée, les domaines, les masses nulles, les matrices singulières et le raccord diagonal sont explicités dans `mass_obstruction_77.md`. Le résultat établi concerne cette strate de circuits ; le lemme global `w<X ⇒ H0∪H1` reste distinct.

Les commandes, paramètres, échecs et durées sont consignés dans `session.md`. Les14appels scientifiques propres totalisent549,889s, avec maximum182,444s. `execution_summary.json` contient les histogrammes exacts :23Gb directs,23masses directes,144combinaisons. Le manifeste terminal est `provenance.json`, produit après accord explicite de la racine et gel de `experiments/round77_review/manifest.json`.
