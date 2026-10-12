# Correction du raccord de statut76

Le premier rejeu global passe les trois familles en14,096s,53,210s et155,399s.
Il s'arrête dans le bloc auxiliaire sur le statut de `search_cp` : la sortie
canonique dit `BOUNDED_EXACT_DIAGNOSTIC`, tandis que le helper racine exige
un préfixe `PASS`. La comparaison récursive intégrale des deux JSON, en ne
retirant que `elapsed_seconds`, avait déjà passé. Aucun résultat scientifique
ni fichier d'une feuille gelée n'est modifié pour corriger cette interface.

`integration_failure_initial/archive.json` inventorie les sept fichiers
préservés : premier manifeste racine, sources initiales des deux adaptateurs,
journal de l'échec et trois résultats de familles réussis. Le premier manifeste
décrit le gel initial, avant la correction des deux adaptateurs ; il est
conservé comme état historique, sans prétendre décrire les sources corrigées.

Le helper accepte maintenant un statut exact explicitement demandé, en
conservant le contrôle `PASS` par défaut. Seul `search_cp` reçoit le statut
`BOUNDED_EXACT_DIAGNOSTIC`. Tous les champs scientifiques, dépendances et
statuts sont toujours comparés au canonique, sans autre champ ignoré.
La portée bornée de la recherche demeure explicite dans FCL-254 et le bilan.

Après conservation de cet échec, le manifeste racine est régénéré et les
quatre affectations sont rejouées entièrement. Ce rejeu supplémentaire est
motivé par le changement des adaptateurs et du manifeste partagé ; les trois
certificats et toutes les feuilles scientifiques restent octet-identiques.
Aucun ancien lot, test historique ou appel Claude n'est relancé.

Commandes : `python3 -B -m experiments.round76.freeze`, puis
`python3 -B -m experiments.round76.validate`, sortie dirigée vers
`reports/round76_validation.log`. Les résultats effectifs figurent dans
`reports/round76_validation.json` et la note terminale après réussite.
