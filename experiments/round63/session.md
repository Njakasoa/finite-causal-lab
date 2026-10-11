# Session63 — fermeture uniforme de pure cube

Base f69554e3454c7e93b9fc3a49db14e23cf9ae567f. Root et Sol6.1Max
single_pair51 travaillent dans des dossiers distincts. Aucun push, contact
ou nouvel appel Claude. Objectif général de percée majeure toujours actif.

La borne ST63 renforcée est dérivée des conditionnelles S bas. Le signe
CO.1 a été rectifié avant gel, sans changer la borne. Sol construit les
certificats218/219 ; root contrôle indépendamment leurs83transformations
et trouve le certificat78+ sur6simplexes.

Pour78−, les séparateurs constants sur le premier domaine ne passent que
6/8simplexes ; les bissections de profils et rectangles de contrastes
restent incomplètes. Tous ces échecs sont conservés. La contrainte arithmétique
CP élimine ensuite r=3 ; le domaine q≤1/4 se certifie entièrement sur17
simplexes avec Ga−(3b/5)Gb. Aucun balayage fini ne remplace cette réduction.

Les fichiers finaux de root ont été explicitement gelés pour la revue Sol
après les deux PASS : check_negative78 (7,529s), check_transforms avec
géométrie sur89cellules. Le gel du manifeste Sol doit être reçu avant lecture
ou replay de ce manifeste. Les contrôles suivants utilisent des sorties
temporaires et vérifient les empreintes avant et après.

Commandes finales :

    python3 -B -m experiments.round63_margins.check
    python3 -B -m experiments.round63_review.check_transforms
    python3 -B -m experiments.round63_review.check_negative78
    python3 -B -m experiments.round63.reproduce --report experiments/round63/reproduction.json
    python3 -B -m experiments.round63.validate

Les commandes de découverte sont les modules probe, subdivide, probe_st
(Ga_half_bGb avec/sans --strong ; Ga_b2Gb --strong), variable_separator,
subdivide_strong, split_contrast, rectangles et probe_cut du dossier
round63_gradient. Leurs JSON et erreurs.md conservent paramètres et échecs.
Chaque calcul Python utilise signal.alarm(540). Les processus ont été suivis
jusqu'à leur état terminal ; les délais d'observation n'ont pas relancé de tâche.

Validation, portée et suites détaillées : reports/round63_validation.json,
reports/round63_review.md et reports/round63_next_steps.md. Les claims
antérieurs sont conservés ; aucun statut historique n'est réécrit.
