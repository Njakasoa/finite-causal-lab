# Notes de session — boucle26

Base 9e152ae. Cible : réciproque SE sous h>0, en conservant la question
causale IG et tous ses quantificateurs. Répartition déléguée : un lot
Sol6.1Max et une invocation ClaudeOpus5.5High, plafond1800s demandé par
l'utilisateur. Les deux documents autorisés uniquement sont envoyés.

Le filtre arithmétique retient1264classes (m≤48,T≤16), sans optimiser les
noyaux. Sol teste trois classes choisies et fournit trois témoins globaux,
deux séparations Farkas de profils non gagnants et six graines CP.
Root réduit les couplages à huit comptes entiers ; PG classe leur enveloppe
convexe par deux coupes de parité. Le contrôle20564cas (m≤40,T≤24) oriente
la conjecture mais n'intervient pas dans la preuve. Son script a été
reconstitué après l'exécution initiale en ligne ; le contenu reproduit est
identique hors durée d'origine conservée, minimum17/15.

La combinaison des bornes par dénominateur Sol et du cas T=3 root prouve
EF universellement. Une formulation de symétrie dans le cas e=1 est
corrigée avant gel : valeur absolue directe, sans échanger les parités.
Les fichiers Sol gelés sont inventoriés séparément. Les sources des anciens
lots, y compris SE avec sa question historiquement ouverte, restent intactes.

Échecs conservés : contre-exemple cube T2,C=j=L1 (marges réelles insuffisantes),
profils minimaux (1,3,4) et(2,2,4) infaisables dans m9T3r4, absence initiale
de l'alias python dans le lot Sol. Les scripts utilisent python3. Douze
mutations root et huit Sol doivent être refusées par les vérificateurs.

Commandes reproductibles :

    python3 experiments/round26/arithmetic_filter.py /tmp/round26-arithmetic.json
    python3 experiments/round26/parity_arithmetic.py /tmp/round26-parity.json
    python3 experiments/round26/build_cube.py /tmp/round26-cube.json
    python3 experiments/round26/build_decompositions.py /tmp/round26-decompositions.json
    python3 experiments/round26_equal/reproduce.py
    python3 experiments/round26/reproduce.py
    python3 reproduce.py

Les calculs locaux sont séquentiels, chaque expérience ≤590s. Les
certificats sont rationnels exacts ; les scans sont des découvertes bornées,
les théorèmes PG/EF sont analytiques, aucune formalisation compilée.
Le registre FCL126–130 et les documents d'état consignent ce jalon.
La généralité d'EF ferme l'égalité à la borne de norme ; la rationalité
globale des classes strictes et la portée majeure restent ouvertes.

Claude termine en923,323s (Opus5.5 servi confirmé). Sa réponse indépendante
ferme T3 et classifie les profils par un intervalle rationnel ; root vérifie
ce complément dans S3 et le compare aux trois profils Sol. Elle laisse
T≥4 ouvert et ne prétend pas relire PG/EF, qu'elle n'a pas reçus. Les
exemples manuels non employés restent identifiés dans assessment.md.
