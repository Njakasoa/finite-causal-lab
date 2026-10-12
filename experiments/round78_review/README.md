# Revue indépendante78

Verdict favorable sur SG78, le raccord historique D6/113+ et les18exclusions
IC78. Portée, preuves et limites dans `audit.md` ; démonstration analytique
des populations absentes dans `sg_population_boundary.md`.

Rejeu unique depuis la racine du dépôt :

    python3 -B -m experiments.round78_review.reproduce --output FILE_OR_DIRECTORY

Un dossier reçoit `reproduction_verification.json`. Statut attendu
`PASS_INDEPENDENT_ROUND78_REVIEW_REPRODUCTION`. Un seul processus, cinq
groupes réels séquentiels, plafond interne540s, durée attendue environ30s.
Tous les fichiers générés sont dirigés vers la sortie demandée.

Canonique : `final/reproduction_verification.json`. Ce fichier assemble les
trois contrôles initiaux PASS, la concordance des quatre étapes IC et les18
mutations PASS ; aucun résultat mathématique n'a été recalculé pour cet
assemblage. Les durées et anciennes empreintes restent dans les archives
`initial_boundary`, `initial_aligned`, `initial_independent` et leurs traces.
La racine exécutera le rejeu réel au raccord global.

Interfaces individuelles disponibles avec `--output` : `boundary`,
`aligned`, `independent` et `mutations`. Le contrôle IC accepte aussi
`--certificate PATH` ; aucun module constructeur/historique n'est importé.

Chiffres :80motifs/1840coupures SG ;16marges/8stationnarités/28coûts D6 ;
664obligations IC,163Farkas,51plafonds,159pinceaux,275bords et18cartes
fermées. Aucune promotion en borne globale ou nouveauté externe.

Feuille gelée sur autorisation de la racine. `manifest.json` exclut sa
propre empreinte et les documents globaux voués à l'intégration. Il ne
dépend d'aucun futur manifeste constructeur et ne crée aucun cycle.
