# Revue indépendante des circuits complets à trois tours

Base e50e42e. Vérification structurelle des deux matrices de14colonnes,
sans nouvelle classe IG, sans import du constructeur ni des anciens
vérificateurs. Python standard et arithmétique rationnelle exacte.

`check.py` reconstruit les colonnes par compositions2A+1S, énumère tous
les supports de taille≤7 et leurs noyaux primitifs, puis recalcule moments,
familles, rangs, coûts réduits et conditions d'exposition. Les circuits
archivés sont l'entrée `experiments/round33/full_circuits.json`.

La preuve FD a été relue séparément : `proofs/full_three_round_degree.md`.
Elle n'est pas une entrée calculatoire et n'est pas empreintée par ce lot,
afin de laisser root finaliser son statut. La vérification des circuits
n'est pas une formalisation compilée de la preuve universelle.

Le premier passage avait déjà validé les circuits mais a échoué sur une
mutation remplaçant family par sa valeur existante. Le harnais corrigé
est `check.py` ; le code et les sorties du premier passage sont conservés
dans `first_failed_check.py`, `first_failed.log`, `first_failed.stderr`.
Cet échec de harnais n'est pas un contre-exemple mathématique.

```bash
python3 -B experiments/round33_full_review/reproduce.py
```

La reproduction vérifie les empreintes puis relance seulement le checker
dans un enfant, avec sortie temporaire et comparaison exacte du résultat.
Chaque enfant est borné à580s ; aucun calcul n'est lancé en parallèle.
