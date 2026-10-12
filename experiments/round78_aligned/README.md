# Alignement78 — raccord exact D6/113

Le témoin D6 gelé au jalon52 réalise déjà113+ sous hard1000, avec
14masses positives et deux duals complets. Son énergie a degré6 : une
réduction de toutes les selles complètes à un corps de degré≤2 est fausse.
Le complément réalise le support doux161 avec hard1110 et CP3mod45 ;
ceci ne ferme pas161/hard1000.164/165 restent non fermés ici.

La preuve et les limites figurent dans `proof.md`, la proposition de
registre dans `claim_proposal.json`. Le contrôleur principal reconstruit
les données depuis les formules D6 et les populations, sans importer de
modèle historique. Toutes les égalités et les signes sont vérifiés
exactement dans un corps de degré6, par arithmétique rationnelle.

Commandes séquentielles :

    python3 -B experiments/round78_aligned/verify_bridge.py
    python3 -B experiments/round78_aligned/audit_history.py

Les deux programmes acceptent `--output fichier.json` ou `--output dossier`.
L'audit accepte aussi `--input verification.json` pour lire un rejeu frais.
Le lanceur global peut ainsi conserver les canoniques gelés.

Sorties : `verification.json`, `history_verification.json`. Un calcul à
la fois ; plafond interne540s ; aucune dépendance tierce ou externe.
Les erreurs initiales, scripts correspondants, paramètres, commandes et
empreintes sont conservés dans ce dossier. Aucun fichier historique,
suivi global ou commit modifié par l'agent.
