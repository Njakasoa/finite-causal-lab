# Commandes et portée

Reconstruction et vérification indépendantes des résultats retenus :

    python3 -B experiments/round38/build_central_counterexample.py /tmp/cc38-m15.json 15 3 7 21
    python3 -B experiments/round38/check_central_counterexample.py /tmp/cc38-m15.json
    python3 -B experiments/round38/build_central_counterexample.py /tmp/cc38-m19.json 19 3 9 91
    python3 -B experiments/round38/check_central_counterexample.py /tmp/cc38-m19.json

Les deux certificats régénérés ont été comparés aux octets archivés et les
sorties des vérificateurs aux fichiers *_verification.json : identité exacte.

Diagnostics conservés (ne pas relancer pour vérifier le résultat) :

    python3 -B experiments/round38/common_contrasts.py OUTPUT m 3 r q
    python3 -B experiments/round38/recover_m15.py OUTPUT m 3 r q
    python3 -B experiments/round38/search_common.py OUTPUT
    python3 -B experiments/round38/search_common.py OUTPUT --strict
    python3 -B experiments/round38/search_common.py OUTPUT --near-boundary
    python3 -B experiments/round38/family_candidates.py OUTPUT

Les versions historiques du sélecteur sont archivées à part. Les sorties
numériques de découverte ne constituent aucune preuve ; les paramètres
retenus sont ensuite reconstruits en Fraction. Le programme d’agrégation
central_common_model.py est conservé comme échec documenté, pas comme un
modèle exact du transport avec marges modales.
