# Commandes et traces49

Base de travail : `ebd85d694392fc50bc77bbbf3f95617ffe5516bc`.
Répertoire de travail : racine du dépôt. Chaque expérience emploiePython
standard/Fraction, un seul processus, alarme interne530s. Les calculs
ci-dessous sont séquentiels. Les rapports JSON conservent les paramètres,
les empreintes polynomiales et les résultats exacts.

| Commande | Rapport | Résultat et durée |
|---|---|---|
| `python3 experiments/round49_critical/probe.py` | probe.json | Carte0, Cν/T mixte ;9,911s |
| `python3 experiments/round49_critical/terminal_analysis.py` | terminal_analysis.json | Correcteur linéaire incompatible ;4,890s |
| `python3 experiments/round49_critical/quadratic_terminal.py` | quadratic_terminal.json | NXH intervalle[8/5,83/48] ;6,892s |
| `python3 experiments/round49_critical/quadratic_probe.py` | quadratic_probe.json | κ=5/3,carte0 continue PASS ;12,044s |
| `python3 experiments/round49_critical/build.py` (version5/3 conservée) | failures/kappa_5over3_allcharts.json |10cartesPASS,3échecs ;59,275s |
| `python3 experiments/round49_critical/scalar_intervals.py` | scalar_intervals.json | Bornes exactes motivant13/8 ;27,006s |
| `python3 experiments/round49_critical/build.py` | certificate.json |13cartesPASS ;59,950s |
| `python3 experiments/round49_critical/check.py` | verification.json | Reconstruction indépendantePASS ;58,892s |
| `python3 experiments/round49_critical/freeze_manifest.py` | manifest.json | Inventaire des fichiers possédés et dépendances gelées |
| `python3 experiments/round49_critical/check_certificate.py --baseline` | sortie standard | Contrôle rapide des empreintes |

Les premières sources et sorties du diagnostic linéaire retirant trop de
facteursT sont conservées dansfailures/terminal_analysis_extra_factor.*.
Une assertion du diagnostic quadratique a ensuite empêché de retirer les
quatre facteursT du correcteur d'ordre ; aucune conclusion n'a été émise,
etfailures/quadratic_extra_total.txt conserve cette trace. Les deux versions
actuelles retirent exactement le facteur commun annoncé.

La variante5/3 se reproduit en exécutant la source conservée depuis ce
dossier, après l'avoir copiée vers un nomPython temporaire dans le même
dossier ; elle reste un diagnostic en échec. La reproduction scientifique
finale doit écrire les rapports hors de l'inventaire, par exemple dans/tmp.
Aucune grille de profils, solveur flottant, recherche IG ou sous-agent
supplémentaire n'a été employé.
