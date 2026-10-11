# Commandes du tour47

Toutes les commandes scientifiques sont lancées depuis la racine du dépôt
avec Python standard, un seul calcul actif et une alarme interne540s.
Les lectures et écritures utilisent `/bin/bash`, sans shell de connexion.

| Commande | Rapport | Résultat observé |
|---|---|---|
| `python3 experiments/round47_critical/inspect_critical.py` | `critical_inspection.json` | Un coefficient négatif ;95,54s |
| `python3 experiments/round47_critical/elevate_degree.py` | `degree_elevation.json` | Élévation23→24 insuffisante ;98,55s |
| `python3 experiments/round47_critical/terminal_structure.py` | `terminal_structure.json` | Restriction exacte et point prescrit ;4,12s |
| `python3 experiments/round47_critical/terminal_square.py` | `terminal_square.json` | Carré voisin et paires symétriques insuffisants ;3,86s |
| `python3 experiments/round47_critical/local_structure.py` | `local_structure.json` | Ordres homogènes exacts ;3,91s |
| `python3 experiments/round47_critical/conditional_terminal.py` | `conditional_terminal.json` | Deux correcteurs mal équilibrés échouent ;3,92s |
| `python3 experiments/round47_critical/balanced_terminal.py` | `balanced_terminal.json` | Correcteur de masse équilibré passe au terminal ;3,93s |
| `python3 experiments/round47_critical/conditional_critical.py` | `conditional_critical.json` | Correcteur strict sur tout le domaine ;100,46s |
| `python3 experiments/round47_critical/build.py` | `certificate.json` | Finalisation et NZ préalable ;3,47s |
| `python3 experiments/round47_critical/check.py` | `verification.json` | Contrôle indépendant PASS ;29,18s |

Les coefficients négatifs, les bornes incompatibles et les commandes
échouées restent archivés ; ils ne sont pas des preuves d'impossibilité.

L'entrée stable `check_certificate.py` appelle le même checker indépendant.
Le parent effectue le replay final vers un dossier temporaire ; aucune
reconstruction scientifique supplémentaire n'est lancée par cet agent.
