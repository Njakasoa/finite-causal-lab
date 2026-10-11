# Boucle36 — résultats exacts et découvertes bornées

Depuis la racine : `python3 experiments/round36/reproduce.py`.
Cette reproduction n'appelle aucun service externe et ne relance pas les
recherches exploratoires. Elle contrôle les empreintes de leurs journaux.

- `outer_candidate.py` : calcul exact HO pour m13 et son miroir.
- `build_endpoint_certificate.py` / `check_endpoint_certificate.py` :
  exclusion de deux branches strictes, neuf mutations rejetées.
- `gap_bernstein.py` : constructeur polynomial ; son exécution directe
  conserve l'essai échoué1/3, pas la borne retenue.
- `build_gap_certificate.py` : certificat universel1/4 sur la projection y0.
  Contrôle indépendant dans `../round36_gap_review/`.
- `search_boundary_sign.py` :109 classes jusqu'à m22, aucun contre-exemple.
- `search_v_feasibility.py` :11892 classes jusqu'à m50, aucun contre-exemple.
- `v_projection.py` : diagnostic exact des109 premières classes.

Les recherches utilisent uniquement Fraction, un processus de calcul et
une alarme470s. Elles ne prouvent aucune impossibilité générale. Les témoins
et paramètres sont conservés en JSONL. La projection y0 ne devient un
point-selle global que si son équation restante est satisfaite. Aucune
rationalité universelle ni irrationalité globale n'est revendiquée ici.
