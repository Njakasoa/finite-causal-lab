# Session44 — p10/A<B

Base0b2d851 propre ;43 progrès vérifié. Un Sol6.1Max et un ClaudeOpus5.5High, délai1800s. Root vérifie domaines et candidats exacts, sans présumer exclusion ni unicité. Tous les lots≤43 sont préservés.

## Audit initial

Les quatre domaines p10/A<B sont vérifiés indépendamment : 56 simplexes,
290 faces et 493 chaînes ; quatre mutations géométriques rejetées.
Commande : `python3 experiments/round44/check_domains.py` (3,608 s).
Il s'agit de domaines nécessaires fermés, sans affirmation de suffisance.

Une erreur de transcription a été détectée dans le prompt Claude44 :
v0_y=l au lieu de r. Le prompt original est préservé ; l'appel poursuit
son exécution sans relance. Toute proposition sera reconstruite avec r.
Voir experiments/round44/claude_prompt_correction.md.

## Diagnostics bornés conservés

`candidate_diagnostic.py` sélectionne au plus quatre profils IG réalisés
par domaine, par ordre lexicographique avec l≤24. Les seize retenus n'ont
aucune racine critique dans (0,1), par isolation exacte de Sturm (2,091 s).
Cela ne constitue ni une exhaustion des profils ni une exclusion générale.

`check_physical_model.py` confirme les douze expressions affines des masses
douces et compare 48 matrices (seize profils et trois paramètres affines) :
toutes concordent après correction v0_y=r ; 42 diffèrent avant correction.
Durée : 0,476 s. La comparaison de matrices reste un contrôle borné ; les
expressions de masses sont vérifiées symboliquement.

Le premier essai Bernstein de C sur les deux cartes s=+1, triangle bas,
échoue : négatifs aux indices1, puis aussi6 pour la deuxième carte.
Les coefficients mixtes ne démontrent pas un changement de signe du
polynôme. Le rapport original est préservé ; une seule subdivision en
λ est examinée pour préciser cette limite, sans étendre le calcul coûteux.

## Résultat vérifié et appel Claude terminal

MD44/FCL-202 est la seule nouvelle affirmation. Le contrôleur indépendant
reconstruit92400 coefficients sur56 cartes, avec les deux extrémités et
24 mutations de certificat ; la géométrie ajoute4 mutations. La contre-revue
Sol est favorable. Aucun nouveau cas exclu ;40 restent ouverts.

Claude a terminé en810,477s, un appel et aucun dépassement de1800s. Son
exemple symétrique est confirmé exactement mais incompatible avec la
réalisation IG. Le filtre d'énergie conditionnel est relu avec ses limites.
Une comparaison à λ=1 sur les deux cartes s+ bas garde un signe Bernstein
mixte sur la seconde ; aucun balayage supplémentaire n'est lancé.

Le premier lancement de la suite sans PYTHONPATH=src a échoué à importer
deux modules (394 tests exécutés, deux erreurs d'import). Son journal est
préservé dans round44_tests_initial_missing_path.log. Le lancement corrigé
utilise explicitement PYTHONPATH=src ; son résultat est le journal principal.

La contre-revue R3 de Sol a été reçue par message et incorporée dans
experiments/round44_claude/assessment.md. La revue MD44 est persistée par
Sol dans son dossier. Après réception des conclusions et arrêt de tous
les calculs, l'agent a été interrompu pour figer l'inventaire ; aucune
expérience en cours n'a été supprimée et aucun résultat n'a été perdu.

## Validation finale

Suite corrigée :415tests PASS48,996s. Le nouveau raccord du lanceur global
est exécuté réellement : cinq contrôles indépendants vers des fichiers
temporaires, PASS37,070s. Inventaire82 entrées,29 mutations distinctes.
1978 fichiers historiques hors suivi/lanceur inchangés ;201 affirmations
préservées, registre202. Les anciens lots ne sont pas rejoués. MD44 reste
un progrès structurel sans nouvelle exclusion ni percée majeure établie.
