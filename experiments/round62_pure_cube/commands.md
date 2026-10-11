# Commandes62

Toutes depuis /home/njakasoa/.openclaw/workspace/projects/github/finite-causal-lab,
shell /bin/bash, Python standard exact, option -B et alarme540s. Aucun
nouveau profil numérique, appel externe, délégation, push ou publication.

    python3 -B -m experiments.round62_pure_cube.probe_tangent
    python3 -B -m experiments.round62_pure_cube.probe_universal --index 78 --sign -1 --output experiments/round62_pure_cube/bernstein_78_minus.json
    python3 -B -m experiments.round62_pure_cube.check

Le premier programme réutilise seulement les120profils archivés pour un
diagnostic de signes, et importe le modèle PC52 historique. Le second
produit un diagnostic exact non concluant sur la relaxation fermée.
Le dernier programme est le vérificateur scientifique indépendant ; il
importe uniquement des fichiers propres et ne lance aucun sous-processus.

Rejeu sans écrasement des sorties archivées :

    python3 -B -m experiments.round62_pure_cube.check --output /tmp/round62-pure-cube-replay.json

Les premiers contrôles interactifs de formules24points et des familles79
ont été remplacés par des identités symboliques dans check.py et le
certificat complet dans verification.json. Ils n'ont créé aucun fichier
historique ni servi seuls de preuve. Le contrôle de l'exclusion79 est
uniforme, le rejeu480cartes reste fini. La contre-vérification root est :

    python3 -B -m experiments.round62_uniform.check --output /tmp/round62-uniform-root-replay.json

Ce dernier reconstructeur est relu, mais sa sortie archivée n'est pas
réécrite par notre vérificateur. La sélection des intervalles du lot fini
vient de la sortie root ; leurs signes sont recalculés indépendamment.

Exécution finale propre : PASS en1,283s ; rejeu --output : PASS en1,269s.
Les deux sorties coïncident après suppression du seul champ elapsed_seconds.
Le diagnostic78avec8simplexes a été rejoué en0,474s. Aucun de ces calculs
n'approche le plafond540s ; le vérificateur principal ne lance aucun
processus de calcul supplémentaire.
