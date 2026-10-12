# Dépendances et interfaces75construct

Paquet gelé après revue indépendante finale favorable et instruction explicite de la racine. Les scripts, certificats et sorties exactes sont conservés inchangés ; seules les présentes mises à jour de statut documentent le gel.

## Rejeu216/217

    python3 -B -m experiments.round75_construct.check --certificate experiments/round75_construct/certificate_216_217.json --output /tmp/mm75_216_217_replay.json

Arguments uniques : --certificate PATH, --output PATH. Défauts :certificate_216_217.json etverification_216_217.json dans ce répertoire. L’effet externe au calcul est uniquement l’écriture du chemin--output ; aucun certificat,donnée ou historique n’est réécrit. Sortie locale réellement produite :verification_216_217.json, journalcheck_216_217.log,9.730s.

## Rejeu126..129

    python3 -B -m experiments.round75_construct.family_check --certificate experiments/round75_construct/certificate_126_129.json --output /tmp/mm75_126_129_replay.json

Arguments uniques : --certificate PATH, --output PATH. Défauts :certificate_126_129.json etverification_126_129.json dans ce répertoire. L’effet externe au calcul est uniquement l’écriture du chemin--output. Sortie réellement produite :/tmp/mm75_126_129_replay.json, copiée octet-identique dansverification_126_129.json, journalcheck_126_129.log,62.856s. Les totaux sont contrôlés parassertions avant écriture.

Chaque rejoueur installealarm540s ; aucun sous-processus, solveur flottant, inverse énergétique, réseau ou bibliothèque horsPythonstandard n’est appelé. L’optionpython−B empêche l’écriture des cachesPython.

## Dépendances du rejeu

Code historique importé :

- experiments/round72/full_stationarity.py : reconstruction scalaireMX72.
- experiments/round64_double/model.py : seule fonctioncell_sum utilisée parMX72.
- experiments/round62_pure_cube/universal_polynomial.py : représentation rationnellePoly etvariable.
- experiments/round74_construct/check.py : sommets/facettes/pulling, expansion affine, conversionBernstein directe et inverse, faces strictes, empreintes.
- experiments/round74_construct/model.py : import transitif du vérificateur74 ; sa reconstruction n’est pas appelée par les rejoueurs75.
- experiments/round51/soft_orders.json etexperiments/round64_review/inventory.json : données de catalogue lues parMX72.

Code propre importé :family_check.py réutiliseprojected_rows/sources decheck.py. Ces fonctions reconstruisent les contraintes depuis les masses scalaires72. Aucun moduleprobe/curate n’est importé par les rejoueurs.

## Dépendances de découverte/curatage seulement

Modèle74, mass_probe74, separator_probe74, curate74, domaine65 etsolve/rank deprofile_domain62, affine_integer/bernstein deprobe_universal62. Leur réutilisation est explicitement distincte de la reconstruction scalaire et de la contre-revue75. Les probes utilisent les données de catalogue comme données, sans exécuter un code tiers.

## Dépendances analytiques

- proofs/mixed_full_stationarity_reconstruction.md : contenu de support, positivitéB, reconstruction des masses et gradients, masses nulles/singularités.
- proofs/double_link_integer_obstruction.md :DL65 pour les unions116/117 sura=b dans126..129. Les circuits restent présents car toutes les colonnes de l’union sont tendues pour le même dual. Aucun simple support abstrait n’est substitué à cette hypothèse.
- Les bornes de populations entières et les projections complètes des masses sont redérivées dans les preuves75 et les fonctionsprojected_rows, sans hypothèse de profilsCP échantillonnés.

## Avis constructeur final et gel

Aucun défaut identifié. Les deux rejoueurs exacts passent et les deux familles ont une revue indépendante finale favorable :216/217 en13.557s et126..129 en59.744s. L’audit commun contrôle28domaines et196coûts réduits,192stricts et4diagonaux nuls explicitement raccordés àDL65 ;36corruptions sont rejetées. Les228simplexes,1059960positions,935023coefficients positifs et371faces nulles exclues concordent intégralement. Les statuts candidats des JSON sont conservés comme photographies historiques, sans réécriture des calculs. Le jalon porte sur six étiquettes/douze obligations signées sous contrat, pas surH0∪H1 global, les158supports sans circuit ou les populations absentes. Aucune formalisation compilée, priorité historique ou portée majeure externe n’est établie.
