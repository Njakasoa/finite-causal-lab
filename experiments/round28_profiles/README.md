# Séparation quantitative des profils minimaux asymétriques

Base 19f1ee0, lot Sol6.1Max de boucle 28. Fichiers exclusifs : ce dossier et
`proofs/asymmetric_minimal_profiles.md`. Aucun autre fichier modifié,
aucun commit, aucun sous-agent, bibliothèque standard/Fraction uniquement.

Le théorème AM donne, pour chaque profil minimal, une borne rationnelle
par le dual échangeable du système répliqué, renforcée par la variance
de ses comptes hauts entre modes. Les dix profils des deux anciennes
classes m15T3r6q4mod9 et m33T3r12q29mod42 sont contrôlés, sans calculer
séparément leurs huit énergies asymétriques.

Combiné au seuil GN gelé, cela prouve les valeurs GLOBALES
`E=288/107, C=3888/334375` et
`E=1567500/247501, C=41895000/3623662141`, avec une unique orbite de
profil optimal dans chaque classe. L'unicité des couplages n'est pas affirmée.

Le checker indépendant reconstruit 383 inégalités duales de cellules et
96 cellules primales, rejette dix mutations et contrôle un contre-exemple
à l'extension abusive des plans duaux sur une grille non bornée.

Reproduction déterministe, enfants de calcul strictement séquentiels,
limite 470s par commande :

    python3 experiments/round28_profiles/reproduce.py

Commandes élémentaires :

    python3 experiments/round28_profiles/build.py /tmp/round28_profiles.json
    python3 experiments/round28_profiles/check.py /tmp/round28_profiles.json

Les nouveaux théorèmes RP/PB de root et Claude sont contre-relus et cités
dans la preuve. Ils ne sont pas gelés par ce sous-lot ; les deux clôtures
finies sont vérifiées indépendamment de PB. Le manifeste du lot conserve
les empreintes de ses fichiers et des dépendances anciennes gelées.
