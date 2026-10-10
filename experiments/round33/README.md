# Boucle33 — intervalles exacts et circuits complets

Python standard, Fraction exclusivement dans les certificats. Aucun solveur
flottant ni installation. Basee50e42e ; contrat IG/CP inchangé.

`build_intervals.py` calcule vingt contrôles du critère CI, dont deux horizons
de41et101bits. `check_intervals.py` reconstruit indépendamment les sommets des
lois de comptes : tous les comptes pour18petits cas, les quatre extrémités
suffisantes par affinité pour deux grands cas. Treize mutations rejetées.
`check_outer_factors.py` vérifie40coefficients de factorisation OV dans
quatre configurations et rejette deux facteurs incorrects.

`build_full_circuits.py` énumère tous les supports de taille≤7 des14colonnes
par couche, avec le réducteur rationnel gelé de round30_central/check.py.
Il archive115circuits par couche, avec matrices de moments et rangs. Le
vérificateur indépendant appartient à round33_full_review ; il n'importe
ni ce constructeur ni le réducteur historique. L'erreur de103circuits dans
la réponse brute Claude reste conservée dans round33_claude/review.md.

Reproduction séquentielle, sans aucun appel extérieur :

```sh
python3 -B experiments/round33/reproduce.py
```

Elle compare les octets régénérés, appelle les vérificateurs, les deux lots
Sol (COX et revue complète), contrôle les empreintes Claude et les deux
snapshots de documents autorisés. Chaque commande a une limite470secondes,
le lot590secondes. Aucune expérience locale ne dépasse600secondes.
Le délai1800secondes de Claude concerne sa revue distante déjà achevée.

La preuve FD est une réduction analytique universelle dans son régime
T3k1h>0rfHnonentier. Le contrôle des230circuits vérifie une classification
finie ; il n'est pas une exploration des marges ni une preuve expérimentale
d'une rationalité universelle. Aucun moteur général d'optimisation algébrique
ni formalisation compilée. Nouveauté et portée majeure non établies.
