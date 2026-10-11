# Session65 — l'intégralité ferme196−

Base f3b691662591777182911c535b2f8f33f99d7b92. Le précédent tour a effectué
un audit ciblé réel de openai/math : classé progrès documentaire vérifié,
sans théorème importé. Ce tour reprend les travaux64 conservés non gelés.
Root et Sol6.1Max single_pair51 travaillent séparément ; aucun nouvel appel
Claude, aucun push, publication ou changement de licence.

L'audit64 a reconstruit14 modèles,80 certificats de signe et les couvertures.
Root a contre-lu les arguments CO fermant58/59/167 et le raccord G=0 sans
inversion. Les modèles64 n'ont pas été modifiés pendant65.

La recherche de séparateurs constants par intervalles du contraste échoue
sur6 cellules proches de a=1. L'intégralité a0=1 ou a0≥2 ferme la seconde
branche sur25simplexes. La branche a0=1 résiste encore sur2tétraèdres.
Les coupes l≥6/l≥12, le poids pG+cqNθ et les subdivisions jusqu'à profondeur8
restent insuffisants. Un point rationnel avecG<0 etNθ>0 àa=1 a pourtant
r−b0=1492/1109, non entier. Cela suggère la seconde distinction exacte
r−b0=1 ou≥2, qui ferme les2triangles et6tétraèdres restants.

Toutes les branches se certifient finalement sans subdivision de a et avec
un c rationnel constant par cellule. Les diagnostics échoués et l'exemple
adversaire dans la relaxation continue sont conservés dans round65_separator.
Ils ne sont pas des contre-exemples IG. Le scan flottant64 n'est pas une
preuve et n'est pas rejoué.

Commandes de découverte (fichiers historiques de sortie gardés, certains
noms de sortie enrichis au cours de l'écriture du script) :

    python3 -B -m experiments.round65_separator.probe --depth 3
    python3 -B -m experiments.round65_separator.probe --branch many --depth 2
    python3 -B -m experiments.round65_separator.probe --branch one --depth 2
    python3 -B -m experiments.round65_separator.probe --branch one --min-l 6 --depth 1
    python3 -B -m experiments.round65_separator.probe --branch one --min-l 12 --depth 1
    python3 -B -m experiments.round65_separator.probe --branch one --weight pq --depth 1
    python3 -B -m experiments.round65_separator.refine --depth 3
    python3 -B -m experiments.round65_separator.refine --depth 8
    python3 -B -m experiments.round65_separator.probe --branch one_k1 --depth 1
    python3 -B -m experiments.round65_separator.probe --branch one_kmany --depth 1

Le certificat curaté copie uniquement domaines et c des trois branches
réussies ; son statut CANDIDATE conserve l'état au moment de sa génération.
Les rapports PASS et le manifeste ultérieurs attestent sa validation.
Le contrôle root rejette trois mutations : c positif, cellule manquante,
branche incorrecte. La contre-revue reconstruit Nθ, vérifie les matrices,
les domaines, la transformation affine, l'inverse Bernstein et les frontières.
Aucune compilation Lean. Tous les calculs Python sont bornés à540secondes.

Validation finale via python3 -B -m experiments.round65.validate : exécute
réellement le nouvel appel du lanceur global et trois replays scientifiques.
Les résultats sont consignés dans reports/round65_validation.json ; la suite
historique415tests, inchangée, n'est pas relancée. Objectif majeur actif.
