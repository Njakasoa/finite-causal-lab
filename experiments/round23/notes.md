# Notes de session — boucle23

Base14e03714eb424b8acc30a90307175715155afc9e, dépôt initial propre.
Le tour22 a produit un progrès vérifié ; objectif de percée toujours actif.
README,STATE,RESEARCH_QUESTION et demande originale relus. Priorité :
rationalité/irrationalité des constantes après FA, et audit des outils proches.

Deux lots : Sol6.1Max sur les supports optimaux ; ClaudeOpus5.5High via WSL
sur rationalité et obstacles, avec seuls tâche et deux documents autorisés.
Root démontre TR et poursuit l’audit primaire. Aucun changement de licence,
push, publication ou contact supplémentaire. Un calcul local par lot, chacun<=590s.

TR : CP force un bloc de profil nul à deux tours. Symétriser ce bloc réduit
à C bistochastique, alpha=|m−2r|/max(r,m−r)<1. Minimax et réarrangement
ramènent l’énergie à un seul QP sur deux suites triées. Rationalité de TOUS
les profils CP et forme quadratique rationnelle par morceaux ; le coefficient
global à T2 était déjà connu. Sol a relu les cas r<l,r=l,r>l sans erreur trouvée.

Calculs root :16profils,11avec contraintes de tri actives,300inégalités
primal/dual complètes, graines CP entières,8tests dont7mutations rejetées.
Les duaux sur toutes les cellules certifient l’optimum en B indépendamment
du solveur de QP. L’énoncé universel utilise la preuve TR, pas ces16cas.

Commandes :

```bash
python3 -B experiments/round23/build_two_round.py OUTPUT_NEW
python3 -B certificates/two_round_ordered_profiles.py experiments/round23/two_round.json
PYTHONPATH=src python3 -m unittest discover -s tests -p test_two_round_ordered_profiles.py -v
```

Sorties build.log,verification.json,tests.log ; OUTPUT_NEW doit être un chemin
nouveau lors de la reproduction. Les recherches du lot Sol conservent leurs
échecs, notamment «infeasible» et quadratiques de base libre irréductibles.
Cela ne prouve ni irrationalité ni impossibilité : voir ses résultats exacts.

Audit primaire : Görlach–Riener–Weißer réduit déjà par symétrie à une dimension
bornée par degré et nombre de colonnes ; le temps polynomial en dimension
ambiante à degrés fixés est donc une technique antérieure. Bemporad et al.
établissent la structure par morceaux des QP paramétriques ; corrigendum
consulté séparément. Les différences spécifiques CP/IG restent à auditer
avant une revendication de nouveauté. Sources inaccessibles consignées dans
literature/round23.md, sans contenu supposé.

Lot Claude terminé par timeout à590,031s, sans réponse mathématique. Le
modèle demandé était Opus5.5High ; modèle servi non confirmé. Aucun résultat
ni validation attribué à cette tentative. Commande, prompt autorisé, sorties
et empreintes conservés ; aucun redémarrage automatique de la même expérience.

L’utilisateur a ensuite demandé explicitement d’accorder trente minutes à
Claude et de cibler son travail. Nouvel appel dans round23_claude_extended,
timeout1800s, mêmes deux documents autorisés et outils désactivés. Le prompt
fournit TR, le critère de support AO et les cas déjà clos ; la recherche porte
sur un exemple irrationnel exact ou une obstruction supplémentaire à T>=3.
Cette prolongation concerne l’inférence distante, pas les expériences locales.

Audit complémentaire pendant l’appel prolongé : Harman–Filová–Rosa2024
sections2.1–2.3/2.5 attribue explicitement supports maximaux et polytopes
optimaux rationnels ; Filová–Harman AQuA sections3/5.4–5.5 attribue
l’optimisation entière d’une approximation quadratique. Les hypothèses
diffèrent de la rationalité préalable à établir dans AO ; aucune nouveauté
ne découle de cette distinction. Références et limites dans literature/round23.md.

Intégration de reproduce.py : première substitution arrêtée avant écriture
par une assertion (clé attendue elapsed_seconds, clé réelle total_seconds).
Correction locale, puis vérification de toutes les empreintes round4 avant
actualisation de la seule empreinte de reproduce.py.

Complément Sol séparé round23_followup : les deuxsupports de dimension8/rang7
admettent des arbres complets (23et29feuilles), sans branche irréductible.
Optimalité noncertifiée ; aucun nouveau profil fermé et sous-faces ouvertes.
Reproduction3,03s,3corruptions rejetées, lot initial inchangé.

Root complète le cas AO.3 par OP : tous les optima comprimés forment un
trapèze rationnel de dimension2, supportmaximal14, quatrecoins.21bornes
coordonnées avec duaux exacts, paramétrisation affine,4corruptions rejetées.
Échec initial d’import du checker conservé puis corrigé (check, non verify).
Les optima non symétrisés et les autres profils ne sont pas classifiés.

Appel Claude prolongé réussi en538,191s avant le plafond1800s, modèle servi
confirmé. Réponse brute et extraction conservées avec empreintes. Retenus :
SQ quotient de formes, SW échange contraint (antécédent audité), MS famille
symétrique T3. Corrections documentées dans reports/round23_review.md.
Root calcule la formule MS à troisbranches ; Sol relit positivement.
10certificats,540inégalités duales,4corruptions ; générateur et vérificateur
séparés build_symmetric_three_round.py/verify_symmetric_three_round.py.
Le délai distant de trente minutes reste la préférence utilisateur ; aucun
calcul local de ce jalon n’a besoin de dépasser dixminutes.
