# Construction 77 — session clôturée après revue et accord de gel

Base reçue : `5c80a903916bd8bd38d4e7d2902e0990c3d454dd`. Écritures limitées à ce répertoire ; lots historiques gelés et importés en lecture seule. Un calcul propre à la fois, chaque expérience bornée à 540 secondes, Python standard. Le gel, initialement non autorisé, a reçu l'accord explicite de la racine après la revue favorable consignée en fin de session.

Objectif : éprouver un éventuel lemme commun `w<x` sous IG/CP/PB, T3, huit populations positives, hard1000 strict, une paire dure, masses et deux duals complets. Les treize obligations ouvertes des cartes 48,49,51,109,110,111,112,162 sont la première strate visée. Une exclusion de cette strate ne conclurait pas les 154 branches indépendantes ni la question globale.

Le pilote 72 ne concernait que trois profils CP par carte. Son zéro intérieur sur 51+ a `a>b`, alors que l'audit complet 76 impose `a<b` hors diagonale ; il ne constitue pas un contre-exemple physique. Les décompositions PB 75 sont une conséquence de la stationnarité complète et des masses/duals admissibles, et n'ont fourni aucune exclusion supplémentaire.

Premier essai prévu : relaxation continue des profils, conservant les contraintes marginales projetées et les inégalités strictes des huit populations et des classes. Les zéros seront d'abord des découvertes flottantes, soumis aux quatorze masses, deux échelles, `A,B>0`, `w<x` et ordre angulaire autorisé par les duals complets. Ni l'absence de convergence ni un coefficient négatif ne seront interprétés comme une impossibilité.

## Commandes et résultats provisoires

Shell utilisé à chaque lancement : `/bin/bash`, `login:false`, escalade explicitement demandée pour l'accès local autorisé. Tous les appels scientifiques ont une alarme de540s et sont séquentiels. `python` est absent : le premier lancement a retourné127 ; `continuous_pilot.stderr` et le journal vide correspondant sont conservés. Les appels suivants utilisent `python3 -B`, sans écriture de bytecode dans les historiques.

    python -B -m experiments.round77_construct.continuous_pilot --profiles 5 --output experiments/round77_construct/continuous_pilot.json > experiments/round77_construct/continuous_pilot.log 2> experiments/round77_construct/continuous_pilot.stderr
    python3 -B -m experiments.round77_construct.continuous_pilot --profiles 5 --output experiments/round77_construct/continuous_pilot.json > experiments/round77_construct/continuous_pilot_run.log 2> experiments/round77_construct/continuous_pilot_run.stderr

Résultat continu :460départs,3racines flottantes,15convergences dupliquées,0racine sans rejet nécessaire ;12,101s. Les profils sont rationnels, dans l'intérieur strict des inégalités de classes/populations ; l'intégralité et la congruence CP sont relâchées. La troisième catégorie de conclusion « contre-exemple physique » reste explicitement fausse pour les trois découvertes.

    python3 -B -m experiments.round77_construct.probe --index 48 --sign -1 --limit 3 --output experiments/round77_construct/pilot_separator_48_-1.json > experiments/round77_construct/pilot_separator_48_-1.log 2> experiments/round77_construct/pilot_separator_48_-1.stderr
    python3 -B -m experiments.round77_construct.probe --index 109 --sign -1 --limit 3 --output experiments/round77_construct/pilot_separator_109_-1.json > experiments/round77_construct/pilot_separator_109_-1.log 2> experiments/round77_construct/pilot_separator_109_-1.stderr
    python3 -B -m experiments.round77_construct.probe --index 162 --sign -1 --limit 3 --output experiments/round77_construct/pilot_separator_162_-1.json > experiments/round77_construct/pilot_separator_162_-1.log 2> experiments/round77_construct/pilot_separator_162_-1.stderr

Les trois pilotes passent3/3cellules, en3,490s,6,658s et5,673s. Ils ne sont pas des couvertures complètes ; les archives sont distinctes des recherches suivantes. Tous les échecs de clipping de coefficients avant choix du témoin sont conservés et ne sont pas des exemples physiques.

    python3 -B -m experiments.round77_construct.batch_probe --group g48 > experiments/round77_construct/discovery_g48.log 2> experiments/round77_construct/discovery_g48.stderr
    python3 -B -m experiments.round77_construct.curate --group g48 --output experiments/round77_construct/certificate_g48.json > experiments/round77_construct/curate_g48.log 2> experiments/round77_construct/curate_g48.stderr
    python3 -B -m experiments.round77_construct.check --certificate experiments/round77_construct/certificate_g48.json --output /tmp/mm77_g48_replay.json > experiments/round77_construct/check_g48.log 2> experiments/round77_construct/check_g48.stderr
    cp /tmp/mm77_g48_replay.json experiments/round77_construct/verification_g48.json

g48 passe32/32simplexes,156750positions,126014coefficients positifs,62faces nulles exclues. Découverte40,391s,curatage15,040s,rejeu scalaire72 indépendant7,005s. Les quatre signes sont48−,48+,49+,51+.48/49 utilisent le carré entier ;51 utilise le triangle physique a=uv,b=v, et la diagonale est raccordée à l'union59/DL65. Le candidat canonique a été transmis au relecteur dès disponibilité.

    python3 -B -m experiments.round77_construct.batch_probe --group g109 > experiments/round77_construct/discovery_g109.log 2> experiments/round77_construct/discovery_g109.stderr
    python3 -B -m experiments.round77_construct.curate --group g109 --output experiments/round77_construct/certificate_g109.json > experiments/round77_construct/curate_g109.log 2> experiments/round77_construct/curate_g109.stderr
    python3 -B -m experiments.round77_construct.check --certificate experiments/round77_construct/certificate_g109.json --output /tmp/mm77_g109_replay.json > experiments/round77_construct/check_g109.log 2> experiments/round77_construct/check_g109.stderr
    cp /tmp/mm77_g109_replay.json experiments/round77_construct/verification_g109.json

g109 passe102/102simplexes,673200positions,517171coefficients positifs,200faces exclues. Découverte182,444s,curatage76,593s,rejeu57,178s. Les sept signes sont109−,110±,111±,112±. Toutes les cellules utilisent le triangle physique a=uv,b=v ; unions116/117 sur diagonale. Candidat et sortie canonique transmis au relecteur.

    python3 -B -m experiments.round77_construct.batch_probe --group g162 > experiments/round77_construct/discovery_g162.log 2> experiments/round77_construct/discovery_g162.stderr

    python3 -B -m experiments.round77_construct.curate --group g162 --output experiments/round77_construct/certificate_g162.json > experiments/round77_construct/curate_g162.log 2> experiments/round77_construct/curate_g162.stderr
    python3 -B -m experiments.round77_construct.check --certificate experiments/round77_construct/certificate_g162.json --output /tmp/mm77_g162_replay.json > experiments/round77_construct/check_g162.log 2> experiments/round77_construct/check_g162.stderr
    cp /tmp/mm77_g162_replay.json experiments/round77_construct/verification_g162.json

g162 passe56/56simplexes,343200positions,312600coefficients positifs,80faces exclues. Découverte83,610s,curatage24,490s,rejeu34,576s. Les33cellules négatives et23positives utilisent a=uv,b=v, avec union167/DL65 sur diagonale. Le candidat a été transmis au relecteur avant la fin de mon rejeu.

    python3 -B -m experiments.round77_construct.check_continuous_roots --output /tmp/mm77_continuous_roots_replay.json > experiments/round77_construct/check_continuous_roots.log 2> experiments/round77_construct/check_continuous_roots.stderr
    cp /tmp/mm77_continuous_roots_replay.json experiments/round77_construct/continuous_roots_verification.json
    python3 -B -m experiments.round77_construct.summarize --output experiments/round77_construct/execution_summary.json > experiments/round77_construct/execution_summary.log 2> experiments/round77_construct/execution_summary.stderr

Les trois racines de relaxation sont certifiées par contraction rationnelle, puis rejetées exactement par une masse hard cube011 strictement négative, en0,642s. Le jacobien central inversé pour ces boîtes locales n'est pas une matrice énergétique ; aucune branche singulière n'est exclue de la preuve uniforme. Ce contrôle ne prouve aucune exhaustivité des racines.

Total local :13signes,8cartes,190simplexes,1173150positions,955785coefficients positifs,342faces nulles exclues. Les14appels scientifiques propres totalisent549,889s, maximum182,444s, tous séquentiels. Aucun appel scientifique supplémentaire prévu. Les inspections de fichiers, copies byte pour byte et comptages documentaires ne sont pas des recherches mathématiques supplémentaires.

Les histogrammes sont comptés dans les listes canoniques, sans extrapolation des dernières lignes de journaux :23Gb directs,23masses directes,144combinaisons masse+gradients.162− utilise18Gb et15combinaisons de soft cube111 ;162+5Gb,16masses soft cube111 directes et2combinaisons. Le détail des treize signes est conservé dans `execution_summary.json`.

Les trois sous-lots ont leurs certificats et sorties canoniques stables. La contre-revue indépendante finale est favorable sur les 13 signes : 190 simplexes, 1 173 150 positions, 955 785 coefficients positifs, 342 faces exclues et 75 mutations rejetées. Elle confirme les histogrammes 23 Gb directs, 23 masses directes, 144 combinaisons, ainsi que 30 carrés et 160 triangles. Les trois canoniques indépendants sont des copies byte pour byte de rejeux dont les codes et dépendances ont été revérifiés. Aucune preuve mathématique, aucun certificat et aucun Python n'a été modifié après cet avis ; seules les lignes de statut documentaire ont été actualisées.

Précontrôle documentaire du manifeste : ses32dépendances historiques existent ; les9fichiers Python locaux sont syntaxiquement analysables. Les40empreintes de fichiers possédés par le lot75 et les58du lot76 concordent toutes avec leurs feuilles terminales. Ce contrôle de fichiers n'est ni une nouvelle recherche, ni une formalisation compilée de la preuve.

La racine a explicitement autorisé le gel après l'avis indépendant favorable. La commande terminale ci-dessous est exécutée seulement lorsque la feuille revue `experiments/round77_review/manifest.json` est gelée. Elle revérifie toutes les empreintes des lots constructeurs 75 et 76 avant de produire l'unique sortie `provenance.json`. Après son succès, toute écriture de la feuille constructeur cesse ; aucune nouvelle expérience n'est lancée.

    python3 -B -m experiments.round77_construct.manifest --frozen-after-root-instruction --output experiments/round77_construct/provenance.json
