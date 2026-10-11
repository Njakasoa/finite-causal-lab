# Incidents conservés — tour 53

Aucune recherche flottante ni échec mathématique nouveau n'est masqué.
Les incidents ci-dessous concernent les chemins ou le contrat de lecture.

1. Les chemins supposés `proofs/eventual_layer_independence.md` et
   `proofs/eventual_layer_support.md` étaient absents. Les preuves réelles
   ont été retrouvées avec `rg --files`, notamment ES, EL et IV. Aucun
   contenu n'a été attribué aux fichiers absents.
2. Une lecture de `proofs/integer_gap_second_order.md` a échoué : ce chemin
   est également absent. Les textes corrects sont `integer_gap_limit.md`
   et `integer_gap_variational_construction.md`.
3. Un précontrôle avec `python -B` a échoué (`python: command not found`).
   Toutes les expériences et commandes reproductibles utilisent `python3`.
4. La première invocation de `check.py` a échoué avant tout calcul : elle
   attendait le statut générique `PASS`, alors que le rapport D6 gelé porte
   `PASS_INDEPENDENT_LABELED_GLOBAL_REVIEW`. La seule correction a été de
   vérifier ce statut exact, puis le degré six sur une ligne distincte.
   SHA-256 du checker initial échoué, reconstruit avec cette seule ligne
   antérieure :
   `81c22aa9c87b094a4df54070c992fa902cf7647f9687c302bacdbc8b0bbc6c7c`.
   Le rapport source gelé n'a pas été modifié. L'invocation corrigée et la
   reproduction avec `--output /tmp/fcl_round53_periodic_replay.json` passent.

Pendant la revue analytique, le constructeur root a signalé que le gradient
résiduel de NP53.2 n'est pas nécessairement tangent. La preuve utilise
maintenant explicitement sa projection orthogonale sur U, avec comparaison
de norme, avant toute perturbation. Il s'agit d'une précision nécessaire
de la preuve ; aucune expérience numérique n'avait servi à ce passage.

Les deux seconds membres non estimables introduits volontairement dans
le checker sont rejetés exactement. Ils restent décrits dans `review.md`
et `verification.json` ; aucune exclusion générale n'est inférée d'une
recherche bornée.
