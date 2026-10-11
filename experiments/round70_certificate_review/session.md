# Session locale de contre-audit70

Base assignée : 657 c7785 cf8 ebb4 e18216 c48 b6 b51 a962 b47 fd7 c.
Seul dossier modifié par cette revue : experiments/round70_certificate_review/.
Les travaux jusqu'au jalon69 sont préservés. Aucun suivi racine n'est modifié.
Langue française ; Python standard, Fraction, aucun réseau, solveur ou Claude.
Aucun autre agent lancé. Les expériences sont séquentielles, un seul processus
calculateur, chacune protégée par signal.alarm(540). Aucun processus persistant
n'est laissé après les verdicts terminaux.

## Lecture et indépendance

README.md, STATE.md, RESEARCH_QUESTION.md et AGENTS.md ont été relus au
raccord70. La preuve canonique finale est
proofs/pure_line_positive_resultant_obstruction.md,
SHA256 3 d77190207434969 bec5 ee9 f077 a826 b54 dbe110552 fe31 dd60 ae6 a5 fa6 ca024.
Le certificat canonique est experiments/round70/certificate.json,
SHA256 dbdf7 a6 ea4738630 d57 fcfaa97 db722 ca2 f44 a2 e14 e3 fc32276 a9 e18 b49 de466.
Aucun manifeste d'une autre feuille 70 n'a été lu avant notre GEL70.

Les fonctions catégorielles et transformations indépendantes 69 gelées sont
réutilisées. La géométrie64 est contrôlée à partir des lignes de marges locales,
y compris les quatre domaines entiers de dimension 2. Les fonctions de calcul
racines, LP, résultants et Bernstein ne sont pas importées, même transitivement.
Les quotients archivés69 sont des candidats : leur multiplication retour
exacte retrouve notre résultant reconstruit indépendamment. Les sorties racines
servent seulement à des comparaisons après reconstruction.

## Commandes scientifiques exécutées

Chaque commande est lancée depuis la racine du dépôt, avec -B pour éviter
les caches Python. Les checkers acceptent --output /tmp/nom.json pour les replays
sans modifier les sorties gelées.

    python3 -B -m experiments.round70_certificate_review.pilot_check
    python3 -B -m experiments.round70_certificate_review.check
    python3 -B -m experiments.round70_certificate_review.integer_check
    python3 -B -m experiments.round70_certificate_review.check --candidate experiments/round70/certificate.json
    python3 -B -m experiments.round70_certificate_review.derivative_check

Le premier check positif local a précédé l'export canonique : candidat
positive_certificate.json, résultat provisional_verification.json et journal
provisional_check.log conservés. Le raccord canonique a été rejoué après ajout
du comparateur de cinq empreintes/dix-neuf faces et après la dernière version
de la preuve. L'audit entier a été rejoué après ajout de U=0 explicite. Les
résultats terminaux actuels sont verification.json, integer_verification.json,
derivative_verification.json ; les diagnostics et leurs journaux sont conservés.

## Résultats et échecs conservés

Certificat positif : 5 cellules, 25025 positions, 18060 positifs, 19 faces
physiquement exclues, 136 faces ancrées, 5 identités inverses et 4 mutations
rejetées. Aucune exception arithmétique ni frontière singulière retirée.

Pilote brut : 36 cellules, 33 strictes, 180180 positions, 150313 positifs,
17 négatifs. Les cellules114−0, 3, 4 ne sont pas certifiées.

Partition entière : 25 cellules, 22 strictes, 125125 positions, 87593 positifs,
47 négatifs. Les trois cellules a0_ge2/0, a0_eq1_k2/0 et a0_eq1_k3/0
ne sont pas certifiées. Les deux valeurs Q(1)<0 et deux valeurs Q(a)<0,
a<1, sont retrouvées exactement dans leurs domaines faibles sur U=0.
Les profils ne sont pas entiers ; aucune conclusion de point-selle n'en découle.

Lemme auxiliaire : identité de ∂tN_h reconstruite pour k=2, 3 ; 30 coefficients
tensoriels stricts, minima 45 et 17919/64, deux identités inverses. Il prouve la
monotonie annoncée, sans exclusion114−. Le calcul dure moins d'une seconde.

La limite de recherche, les subdivisions incomplètes, les négatifs véritables
et les contraintes du contrat sont explicités dans resultant_argument.md.
Les balayages CP racines de grande taille ne sont pas rejoués par cette revue.
Leur lecture dans la preuve canonique n'est pas présentée comme un contrôle
indépendant. Aucun résultat numérique flottant ni formalisation compilée.

## Avis

Favorable pour le composant positif canonique 114+/115+ et pour le lemme
auxiliaire de dérivée ; favorable à la réduction entière comme condition
nécessaire. La positivité uniforme relaxée114− est réfutée par les deux points
rationnels, et l'exclusion énergétique114− reste ouverte. Aucune nouveauté,
priorité historique ou percée majeure n'est revendiquée. Les suivis globaux
sont à la charge de la racine ; cette revue demeure dans son dossier assigné.
