# Session24 — profil quartique, 10 octobre2026

Base locale2e3cb75f675c8070c34c3da42758ed9659623519. Objectif de percée
majeure actif. Une délégation Sol6.1Max et une délégation ClaudeOpus5.5High.
Les fichiers des deux lots sont distincts ; aucun push ni publication.

## Découverte et vérification

Une énumération rationnelle de320bases réalisables sur14orbites donne
40points de covariance pour la couche zéro ternaire signée. Cette découverte
suggère le mélange de deux couplages et la frontière quadratique
z(x+y)=3xy. Les amplitudes10,11,14 produisent le paramètre quartique et
l'énergie de degré4. La tentative initiale de formule globale pour la couche
un impose à tort des marges séparées ; Sol fournit un contre-exemple exact,
conservé dans sa revue. La preuve finale utilise54inégalités globales et
aucune restriction erronée des marges.

Constructeur algébrique Sol et vérificateur root distinct ; coefficients
Fraction dans Q[v]/P, signes par intervalles rationnels, polynôme irréductible
modulo2. Primal18cellules positives, dual20cellules tendues. Les contraintes
d'optimalité ont rang20 sur ces20cellules, donc primal unique. Revue par
élimination algébrique et modulo13 ; root par modulo103,v25. Premier essai
root modulo101 sans racine conservé. Les approximants ont masses rationnelles,
54inégalités exactes et encadrement de largeur<2^−100. La décimale affichée
ne joue aucun rôle dans la preuve.

Faisabilité CP pour chaque q≥44,q2mod3 ; aucune constante globale irrationnelle
n'est obtenue. Profil nul admissible dans cette classe, donc globaleIG=0.
Six profils équilibrés m8T3r3 explorés par Sol sont tous fermés rationnellement
après raffinement de supports. Aucun résultat négatif universel n'en suit.

## Commandes utiles

```bash
python3 -B experiments/round24/ternary_moment_polytope.py /tmp/ternary_moments.json
python3 -B experiments/round24/algebraic_candidate.py /tmp/algebraic_candidate.json
python3 -B experiments/round24_asymmetric/review_quartic.py /tmp/quartic_review.json
python3 -B certificates/irrational_profile.py /tmp/quartic_review.json
python3 -B experiments/round24/build_rational_bounds.py /tmp/rational_bounds.json
python3 -B -m unittest tests.test_irrational_profile -v
```

Tous les calculs locaux sont bornés à480s ou590s ; bibliothèque Python
standard, pas de solveur externe. Le constructeur peut choisir une base en
flottants mais le certificat final et son contrôle sont exacts. La reproduction
ne relance pas les explorations non déterministes ni le service Claude.

## Claude et périmètre autorisé

Timeout1800s demandé explicitement par l'utilisateur. Un premier prompt
avec résumés d'autres preuves a été refusé avant exécution par le contrôle
automatique. L'appel effectif contient seulement une tâche mathématique et
les deux documents autorisés RESEARCH_QUESTION.md et proofs/integer_gap_limit.md.
Outils Claude désactivés. Les nouveaux résultats IP ne lui ont pas été transmis.
L'archive du lot conserve commande, demande, réponse et statut réel.

## Décision scientifique

La rationalité de tous les profils est réfutée. La question centrale restante
porte sur les profils équilibrés BR et leur minimum global. L'irrationalité
conique en soi est connue ; literature/round24.md examine notamment Sagnol,
Nie–Ranestad et les outils de degré algébrique. Aucun statut de nouveauté
historique, de percée majeure ou de formalisation compilée n'est attribué.

Une réduction bornée des amplitudes strictement distinctes1..14 suggère
(4,5,6) comme candidat plus petit de la même construction. Archive et script
smaller_candidates : découverte seulement ; aucun dual complet ni polynôme
irréductible n'est encore certifié pour ce candidat. Ce lot ne prouve pas
la minimalité en mémoire, horizon ou amplitude. Prochaine vérification
locale possible avant une nouvelle recherche sur les profils équilibrés.


Compléments achevés : le candidat4,5,6 est maintenant certifié dans le lot
round24_reduced, sans écraser la découverte préliminaire smaller_candidates.
Claude a terminé en925,118s (modèle servi vérifié). RT–K est intégré après
relecture, et ses deux valeurs sont reconstruites par duals complets.
Le lot Claude conserve la réponse brute et l'évaluation critique ; sa
réfutation du segment pentagonal n'est pas utilisée sans reconstruction.
