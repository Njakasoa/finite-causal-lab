# Témoin O59 direct

build.py reconstruit un support découvert numériquement dans le sous-espace
y=x−u,z=w, puis impose la stationnarité complète exactement. check.py ne
l'importe pas : contrôle des88orbites, marges, stationnarité, relèvement
cartésien, connexité et cinq mutations. Tous les calculs sont en Fraction.

    python3 -B -m experiments.round59_offset.check --output /tmp/o59.json

Preuve : proofs/nonzero_intergroup_offset.md. Pas de nouveau degré
algébrique, de formalisation compilée ou de priorité revendiquée.
