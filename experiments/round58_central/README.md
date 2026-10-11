# NS58

build.py reconstruit exactement un candidat depuis ses supports numériques.
check.py ne l'importe pas : il contrôle les données rationnelles, toutes les
orbites, le dual, les marges, la stationnarité, la connexité et cinq mutations.
La couverture des cellules étiquetées utilise les symétries vérifiées.

    python3 -B -m experiments.round58_central.check --output /tmp/ns58.json

Preuve et contrat : proofs/central_nonscalar_five_round.md.
Aucune formalisation compilée ; aucun degré>6 ou priorité revendiqué.
