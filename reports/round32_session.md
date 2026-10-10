# Session32 — synthèse d'exécution

Base e7e0e24, répertoire initial propre. Jalon31 achevé, patch local vérifié.

Une mission Sol6.1Max sur la seule instance32,3,20,19 ; prolongement ensuite
par une identité affine, aucune seconde instance cherchée. Root : preuves
RC/OH, vérificateurs indépendants, revue ID et intégration. Un appel Claude
Opus5.5High sur RC, délai1800s, terminé397,529146s ; aucun redémarrage.
Modèle servi confirmé dans result.json, paramètres et entrées hachés.
Les deux seuls documents transmis sont ceux expressément autorisés.

RC : trois classes,34directions nulles,8mutations. OH : dix classes,6mutations.
ID :28inégalités,12masses initiales,16masses dérivées,20mutations ; marges,
stationnarité, dual, CP et arbre96sommets contrôlés en rationnels exacts.
Root a relu ID.1–6, Sol a relu OH intégralement, Claude a contre-relu RC.
Normalisation de la revue Claude explicitée. Registre169–172, STATE/RQ
actualisés à chaque jalon ; aucune preuve ancienne gelée réécrite.

Audit primaire32 ciblé ; Vavasis1990 inaccessible403. Les nouveautés
historiques et l'importance majeure ne sont pas établies. Pas de Lean/lake
compilé, pas de publication ni push. Objectif de recherche toujours actif.

Commandes root : python3 -B experiments/round32/build_factors.py OUTPUT ;
python3 -B experiments/round32/check_factors.py OUTPUT ; analogues
build_odd_classes.py et check_odd_classes.py. Ces commandes sont limitées
à470s. Le lanceur32 impose590s et un seul enfant à la fois. La CLI externe
1800s reste distincte de ces expériences locales. Les logs Sol gardent
ses commandes, paramètres, découverte flottante et limites.

Validation finale : python3 -B reproduce.py, sortie0,415tests PASS48,083s,
toutes les reproductions PASS,total225,81s (mur225,876s). Journal
reports/round32_validation.log. Lot32PASS0,421s,51empreintes,34mutations.
L'empreinte de reproduce.py dans entropy_provenance a été actualisée avant
le lancement ; aucun premier échec ni aucune découverte relancée.
