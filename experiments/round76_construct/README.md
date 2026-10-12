# Constructeur76 — obstructions mixtes à t>1

Répertoire exclusif. Tous les lots≤75 restent gelés et sont consultés en lecture seule. Ce lot contient trois certificats distincts : g188 pour188±,189+ ; g190 pour190±,191+,192±,193+ ; g206 pour206±,207+,208±,209+. Les trois rejeux exacts et revues indépendantes sont favorables ;49 mutations finales sont rejetées. Paquet gelé sur instruction explicite de la racine, après corrections documentaires et contrôle des empreintes.

probe.py réutilise explicitement les outils75 en lecture seule. Les trois pilotes188−/190−/192− ont d’abord sur-couvert le carré ; les triangles physiques ne sont admis qu’après l’audit indépendant du dual76, avec sa référence et son SHA. Les échecs et paramètres restent dans probe_*.json/log et triangle_*.json/log. L’alarme de chaque appel vaut540s ; un seul processus de calcul propre est lancé à la fois.

    python3 -B -m experiments.round76_construct.curate --group g188 --output experiments/round76_construct/certificate_g188.json
    python3 -B -m experiments.round76_construct.check --certificate experiments/round76_construct/certificate_g188.json --output /tmp/mm76_g188_replay.json

Remplacer g188 par g190 ou g206 pour les autres sous-familles. Le rejoueur reconstruit le modèle scalaire72, les domaines, chaque coefficient rationnel et les inverses exactes Bernstein ; il écrit uniquement --output. Les sorties temporaires validées sont copiées byte pour byte vers verification_g188.json, verification_g190.json et verification_g206.json. La preuve et ses limites sont dans mass_obstruction_76.md ; le raccord diagonal conserve les huit colonnes de196/197 pour le même dual et applique DL65. L’audit renforcé contrôle aussi le rang des incidences et l’invariance des slacks aux prix libres.

Les commandes, durées, échecs et sources sont conservés dans session.md et execution_summary.json :232 simplexes,1104510 positions,915195 coefficients positifs,366 faces exclues pour15 obligations signées. Le choix de témoin est uniforme cellule par cellule :39Ga et45Gb directs,34 masses directes,114 masses+gradients. Les descriptions initiales trop générales ont été corrigées ; les données de calcul sont inchangées.

provenance.json est le manifeste final ; freeze_integrity.json contrôle l’intégrité des53 fichiers de calcul avant les seules corrections documentaires. manifest.py produit une provenance candidate par défaut et n’a été exécuté en gel qu’après autorisation explicite. Les statuts candidats des sorties de calcul restent des photographies historiques, sans réécriture des calculs. Les écritures cessent après le manifeste final. Aucune formalisation compilée, portée globaleH0/H1 ou nouveauté externe établie.
