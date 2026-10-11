# Session66 — trois supports purs ligne exclus

Base f8b9fd332a6f4d6d12283d83ca5c0229bbf3a550. Le jalon65 est un progrès
scientifique vérifié : les sept doubles liaisons sont fermées. Objectif majeur
actif, sans percée majeure extérieure établie. L'audit public openai/math par
deux agents Luna Max, demandé par l'utilisateur, est déjà conservé au jalon65
dans reports/openai_math_audit.md ; aucun théorème importé n'y résout IG.

Root et Sol6.1Max single_pair51 travaillent dans des dossiers distincts,
round66_line etround66_review. Aucun nouvel appel Claude, push, publication,
contact, paiement, installation ou changement de licence. Tous les calculs
de découverte et contrôles Python sont bornés à540secondes ; au plus quatre
processus de calcul. L'absence de timeout Claude demandée reste inchangée.

Les neuf cartes ont un circuit purement ligne, imposant u=z=aX. La paire
dure imposey/X=εh+Lh*t−a² ;t=w/X reste libre. Le modèle exact possède deux
paramètres tangentiels a,t ;Gt est affine en t. La reconstruction indépendante
des38contextes signés conserve les contextes satisfaisant l'exposition faible,
avant de rejeter certains d'entre eux par CO. Les directions libres dure et
douce disparaissent deA,B,Ga,Gt sans supposer de matrice inversible.

L'exposition+CO exclut54/55 hard00 et166 hard10. Pour166 hard11,t≥1/2.
Pour194/195 hard10,l'exposition donnet≥1+a−a². Les coefficients de v dans
t=t_lower(a)+v,v≥0 fournissent des certificats uniformesGa+cGt>0 pour
166±,194± et195+. Le cas195− n'a aucun profil physique : son domaine fermé
est un segment p=q=0. 57− a même une relaxation fermée vide par une
combinaison linéaire de trois marges. Les deux obstructions sont reconstruites
symboliquement dans le contrôleur indépendant.

Le diagnostic initial s'est arrêté sur195−, parce qu'un séparateur historique
appelaitmin()sur un dictionnaire vide après restriction à une cellule où
Ga=Gt=0. Cet échec et sa sortie sont archivés dans initial_failure.txt.
Le diagnostic nouveau reconnaît la paire nulle mais exige toujours le contrôle
de chaque face ; seules les faces physiquement interdites de195− passent.
Aucun fichier historique n'a été modifié pour corriger ce cas.

Commandes de découverte et contrôles initiaux :

    python3 -B -m experiments.round66_line.probe
    python3 -B -m experiments.round66_line.probe --index 195 --output experiments/round66_line/initial195.json
    python3 -B -m experiments.round66_line.probe --index 166 --output experiments/round66_line/initial166.json
    python3 -B -m experiments.round66_line.probe --index 194 --output experiments/round66_line/initial194.json
    python3 -B -m experiments.round66_line.certificate
    python3 -B -m experiments.round66_line.check
    python3 -B -m experiments.round66_review.check

Le contrôle root a passé133cellules en38,309s et rejeté trois mutations.
La contre-vérification a passé les mêmes133cellules en41,173s avec modèle
catégoriel indépendant, développement binomial indépendant de(a,t), substitution
affine indépendante, inverse Bernstein exact, couverture par chaînes orientées
et frontières physiques. Totaux identiques :735570positions de coefficients,
658551positifs,228faces interdites. Les rapports individuels conservent les
empreintes rationnelles de chaque cellule.

CO S bas etw≤1/2 donnent aussi t≤2a, valable pour les neuf cartes. Les
diagnostics bornés suivants ne ferment pas56±/57+ ; les résultats et paramètres
échoués sont conservés, sans les traiter comme des contre-exemples physiques :

    python3 -B -m experiments.round66_line.bounded_probe --index 56 --sign -1
    python3 -B -m experiments.round66_line.bounded_probe --index 56 --sign 1
    python3 -B -m experiments.round66_line.bounded_probe --index 56 --sign -1 --mass
    python3 -B -m experiments.round66_line.bounded_probe --index 56 --sign 1 --mass
    python3 -B -m experiments.round66_line.bounded_probe --index 57 --sign 1 --mass

Ga+cGt n'en ferme aucune des31/37cellules56−/56+. AjouterdNθ,d≤0,
ne ferme que0/31,1/37 et4/12cellules56−,56+,57+. La découverte de(c,d)
est bornée au carré[−10^6,10^6]×[−10^6,0] ; son échec n'a aucune portée
générale. Nθ est une condition nécessaire à un candidat stationnaire PSD,
mais aucune exclusion uniforme ne dépend de ce nouveau diagnostic de masse.

Après PL66, restent six étiquettes pures ligne54,55,56,57,114,115,42 mixtes
et158sans circuit. Leurs sous-contextes restent des obligations distinctes.
H0∪H1 demeure ouvert, la borne32 inchangée, degré exact maximal certifié6.
Pas de compilation Lean ni nouvel audit bibliographique de priorité66.
Le dépôt openai/math fournit des patrons de certification, pas cette preuve.

Le gel et la validation finale sont effectués par les scripts round66 ;
reports/round66_validation.json consigne les replays réellement achevés.
