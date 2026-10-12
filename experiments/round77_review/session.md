# Session indépendante77 — terminée et gelée sur accord racine

Écriture exclusive dans `experiments/round77_review/`. Lots historiques≤76 lus sans écriture.
La racine conserve l’intégration, les registres et les documents globaux.

Tâches : audit des13 obligations signées48/49/51/109..112/162 ; revue analytique
SG77 de connexité catégorielle CP, masses nulles comprises, et raccord à la forme
physique projetée5 ; revue ciblée de l’auxiliaire classique après ces priorités.

Historique ciblé relu : AGENTS/README/STATE/RESEARCH_QUESTION actuels,
AR52 `proofs/canonical_profile_congruences.md`, TP27
`proofs/three_round_block_projection.md`, IP24 `proofs/irrational_profile_energy.md`,
modèle et pinceaux indépendants76, notre modèle/checker/exposition76 gelés.
Les modèles constructeur77 et SG77 sont inspectés comme données de revue,
jamais importés par le checker de certificats mixtes.

Le premier chemin supposé `experiments/round77_independent/` n’existait pas ;
la recherche des fichiers a identifié `experiments/round77_singular/`.
Aucune conclusion scientifique ne dépend de cette erreur de chemin.

Calculs : un seul processus propre à la fois, plafond540s, Python standard/Fraction.
Aucun sous-agent, contact, publication, push ou appel Claude.

Les calculs propres ont été séquentiels. Le contrôleur local emploie
`signal.alarm(540)` et toutes les commandes utilisent Python3 avec `-B`.
Shell local explicite `/bin/bash`, `login:false`, répertoire absolu du dépôt,
`sandbox_permissions:require_escalated`. Aucun processus propre ne reste actif.

## Commandes et résultats

```bash
python3 -B -m experiments.round77_review.check --certificate experiments/round77_construct/certificate_g48.json --output experiments/round77_review/initial_g48 > experiments/round77_review/check_g48_initial.log 2> experiments/round77_review/check_g48_initial.stderr
python3 -B -m experiments.round77_review.check --certificate experiments/round77_construct/certificate_g109.json --output experiments/round77_review/initial_g109 > experiments/round77_review/check_g109_initial.log 2> experiments/round77_review/check_g109_initial.stderr
python3 -B -m experiments.round77_review.check --certificate experiments/round77_construct/certificate_g162.json --output experiments/round77_review/initial_g162 > experiments/round77_review/check_g162_initial.log 2> experiments/round77_review/check_g162_initial.stderr
python3 -B -m experiments.round77_review.connectivity --output experiments/round77_review/initial_connectivity > experiments/round77_review/connectivity_initial.log 2> experiments/round77_review/connectivity_initial.stderr
python3 -B -m experiments.round77_review.connectivity --output experiments/round77_review/final_auxiliary/connectivity > experiments/round77_review/connectivity_final.log 2> experiments/round77_review/connectivity_final.stderr
python3 -B -m experiments.round77_review.exposure --output experiments/round77_review/final_auxiliary/exposure > experiments/round77_review/exposure_final.log 2> experiments/round77_review/exposure_final.stderr
python3 -B -m experiments.round77_review.mutations --certificate experiments/round77_construct/certificate_g48.json --certificate experiments/round77_construct/certificate_g109.json --certificate experiments/round77_construct/certificate_g162.json --output experiments/round77_review/final_auxiliary > experiments/round77_review/mutations_final.log 2> experiments/round77_review/mutations_final.stderr
python3 -B -m experiments.round77_review.histograms --output experiments/round77_review > experiments/round77_review/histograms_final.log 2> experiments/round77_review/histograms_final.stderr
```

Les trois groupes passent en11,358849497s,73,587168065s et30,332623859s.
Les canoniques `final_g*` sont copiés byte pour byte depuis `initial_g*` après
vérification des SHA de tous les codes et dépendances référencés. Aucun code
du modèle/checker n'a changé entre ces contrôles et les copies finales.
Total190 simplexes/1173150 positions/955785 positifs/342 faces exclues.

Le premier SG passe avec61 identités en0,047619s ; cette sortie antérieure
est conservée avec son empreinte source et n'est pas une référence finale.
L'extension finale ajoute les identités de projection et d'énergie explicites :
102 identités,28 comptages,127 coupures,12 contrôles motif/signe,
PASS0,082959106s. Exposition PASS0,182015682s sur36 domaines/252 coûts.
Les75 mutations passent en38,275296426s. Aucun stderr scientifique n'est non vide.

Le petit balayage singleton initial, borne10 et52 contextes examinés,
est une découverte auxiliaire conservée dans `singleton_search_initial.json`,
avec ses journaux. Le témoin CP(4,3,1,2,−1),Q≡7mod18,θ=1/3 est entièrement
reconstruit et contrôlé par la version finale de `connectivity.py`, qui inclut
aussi les deux autres contre-épreuves. Le balayage2208 profils/784CP est
distinct de la preuve analytique universelle de composantes et de congruence.

L'histogramme final indépendant concorde exactement :23 Gb directs,
23 masses directes,144 combinaisons ;30 carrés et160 triangles a=uv,b=v.
La réserve initiale sur une septième masse forcée nulle a été levée sous
huit populations positives : elle vautρS ou1−ρS. Les six masses variables
suffisent au circuit. La distinction support déclaré exposé/sous-support
positif et les contraintes duales au bord sont conservées dans `sg_review.md`.

La racine et PB ont reçu l'avis SG terminal favorable après lecture de SG.13b/c
et du bridge final153/306/1071. Le constructeur a reçu l'avis MM favorable
après les trois groupes, l'exposition et75 mutations. Les dix groupes exacts
classiques racine ont été contre-lus analytiquement ; le Taylor public erroné
est conservé par la racine et sa correction justifiée dans notre revue.

Lecture courte de l'adaptateur racine77 `verify_leaves.verify` après deux
échecs de schéma archivés : favorable en lecture seule. Les deux clés SG
spécifiques gardent la vérification de tous les digests ; aucun test scientifique
supplémentaire n'est nécessaire. Ce helper mutable n'est pas une dépendance.

## Intégrité et gel

L'intégrité du manifeste de revue76, SHA256
`f357be11b32b7b8f1419b3b380716cfde933b9eaec95033860ec62c40c40b7e1`,
est vérifiée sur ses76 entrées propres/de dépendances. Aucun fichier≤76 n'est
modifié. La dernière passe d'intégrité77 vérifie toutes les dépendances des
six sorties scientifiques finales, l'égalité des copies canoniques et les
empreintes de fichiers propres. Le manifeste décrit les lectures scientifiques
stables ; ni les futurs manifestes, ni README/STATE/RQ/claims/reproduce globaux,
ni les statuts documentaires constructeur ne créent de dépendance circulaire.

La racine a explicitement autorisé la finalisation documentaire et le manifeste
FROZEN après le bilan favorable, sans nouveau calcul scientifique. Le manifeste
terminal est la dernière écriture de cette feuille ; son SHA est transmis à
la racine et au constructeur. Aucune écriture ni processus propre ensuite.
