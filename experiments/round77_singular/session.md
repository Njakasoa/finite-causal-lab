# Session77 — classification des singularités du transport catégoriel

Propriétaire exclusif experiments/round77_singular/. Base vérifiée
5c80a903916bd8bd38d4e7d2902e0990c3d454dd. AGENTS,README,STATE,RQ et IC76/LO76
relus. Écritures limitées à ce répertoire et aux destinations/tmp des tests
d'interface. Aucun sous-agent, réseau, installation, contact, publication,
push, modification historique ou globale. Aucun gel avant instruction de
la racine. Shell /bin/bash, loginfalse, require_escalated ; aucun rejet
d'approbation automatique rencontré. Python3 standard/Fraction, un seul
calcul propre à la fois, chaque expérience protégée par signal.alarm(540).

Le parent a demandé une classification des faces singulières et des limites
de la condition PD. La première piste était propre au hard1000/SP51, puis
les bilans des DEUX couches ont donné un résultat plus uniforme : toute
déconnexion du graphe8 imposerait l=r=L,2a=L+s,2b=L−s. La première
congruence CP impose L|s, impossible avec huit populations positives et
s=±1. Aucun balayage borné de profils n'entre dans cette preuve.

La matrice brute8 conserve une constante dans son noyau. La conclusion PD
concerne exactement le sous-espace PHYSIQUE invariant5, après centrage
par mode et orthogonalité au contraste commun de types. La projection
est injective pour tout profil : quatre contrastes sont conservés ainsi
que la différence croisée de types y. Les identités propres des trois
directions écartées et l'appartenance des charges au sous-espace prouvent
que la stationnarité projetée5 équivaut aux huit résidus primaires.

Le raccord IC76 lève la condition PD pour CHAQUE transport effectif du
contrat, même aux extrémités, avec masses forcées nulles ou intervalle
singleton. Cela ne garantit aucune faisabilité d'étiquette. La masse dureθ,
le circuit quadratique et le prix libre rang5 restent explicites. Au bord
rationnel le potentiel stationnaire est rationnel ; aucune dérivée d'Euler
intérieure n'est imposée. Si les colonnes du circuit sont toutes tendues
pour le même dual, la quadrique reste exigée par l'égalité de circuit.

## Garde-fous et contre-exemples conservés

Hors CP, le profil(3,3,2,1,+) donne un transport deux-couches exact singulier
avec B⊥ker, une famille affine complètement stationnaire et des potentiels
satisfaisant même la branche stricte. Son dual dur échoue par une direction
de coût−4xw<0 ; CP échoue également. Il n'est pas un optimum IG. La famille
affine reste entière, sans choix arbitraire de pseudo-inverse.

Le profil abstrait(2,2,1,1,0) donne B non orthogonal au noyau et aucune
stationnarité. Le profil CP-compatible(5,5,3,2,−) montre qu'une couche dure
peut être déconnectée : seule l'utilisation des deux couches justifie le
théorème uniforme. Ces trois contre-exemples sont reconstruits exactement.
LO76 reste inadmissible à cause de x−z<0 ; il n'est pas reclassé.

Une réserve documentaire du parent et du relecteur sur la phrase
«les sept masses sont positives à l'intérieur» a conduit à utiliser seulement
les SIX masses dont dH≠0. Elles suffisent au circuit, puisque dH,7=0.
Dans le présent contrat8populations, la septième singleton vautρS ou1−ρS
et est positive ; cette observation a ensuite été confirmée par le
relecteur. Aucun argument ne dépend de ce renforcement. La fausse piste
rang2 de76 n'est jamais réintroduite : six variations indépendantes
reconstituent rankD=4 et le mineur principal de valeur1.

## Expériences et commandes conservées

Tous les essais scientifiques ont PASS ; aucun échec de calcul supprimé
ou dissimulé. Une lecture initiale a visé un nom inexistant
proofs/integer_gap_three_round.md ; les sources réelles ont été trouvées
par rg --files et lues, sans contenu supposé.

    python3 -B -m experiments.round77_singular.check_classification --output experiments/round77_singular/classification_initial.json
    python3 -B -m experiments.round77_singular.check_reduction_bridge --output experiments/round77_singular/reduction_bridge_initial.json
    python3 -B -m experiments.round77_singular.check_classification --output experiments/round77_singular/classification_universal_initial.json

Durées respectives0.081396230s,3.256790859s,0.077441529s. Les sorties
initiales restent conservées ; les enrichissements ultérieurs sont les
identités universelles, la famille stricte avec rejet dual, et les variations
hard6motifs. Les153records du bridge initial et canonique sont exactement
identiques. Aucun relancement du long calcul75 ou rechercheCP76.

## Interfaces et sorties canoniques stabilisées

    python3 -B -m experiments.round77_singular.check_classification --output FILE_OR_DIRECTORY
    python3 -B -m experiments.round77_singular.check_reduction_bridge --output FILE_OR_DIRECTORY

Après stabilisation de TOUS les scripts locaux, replays séquentiels :
classification_verification.json PASS0.076461922s ;
reduction_bridge_verification.json PASS3.144741370s.

La classification couvre4140partitions,8candidates déconnectées, les
six motifs SP51,28identités d'orbites et les identités symboliques de jauge.
Le bridge reconstruit153pinceaux/113étiquettes,306extrémités PD et1071
évaluations exactes des polynômes critiques archivés. Il ne prouve aucune
branche ou validité duale de bord, ni aucune exclusion de support.

Test de répertoire --output vers/tmp :

    python3 -B -m experiments.round77_singular.check_classification --output /tmp/sg77_singular_directory_replay

PASS0.077492108s. La sortie est exactement égale au canonique en neutralisant
UNIQUEMENT elapsed_seconds. Aucune écriture n'échappe à la destination.
Les sorties canoniques portent les SHA de tous les Python du sous-lot ;
le bridge porte aussi les SHA des deux sourcesJSON gelées.

## Revue et statut

La racine a relu favorablement les bilans, partitions, congruence, projection
et portée du théorème. Le relecteur mixed75_review a reconstruit séparément
les127coupures et les mêmes contre-exemples, premier PASS0.048s, sans
importer nos modèles. Sa contrelecture finale reste en cours. La racine
assure l'audit primaire classique et les revues publiques génériques ;
aucune réponse Claude ou contenu externe n'est utilisé comme hypothèse
scientifique SG77. La priorité historique et la nouveauté ne sont pas établies.

Livrables : classification.md, independent_bridge.md, claim_proposal.json
(FCL-257 proposé), cinq modulesPython, deux sorties canoniques et trois
sorties initiales. État : REVIEW_READY_NOT_FROZEN. Attente de l'accord
explicite du parent ; aucune modification du registre/STATE global.

## Revue terminale et gel autorisé

Le relecteur mixed75_review a livré un avis analytique terminal favorable
à SG77, SG.13b/c et au bridge153. Son contrôle distinct final PASS≈0.083s
porte102identités polynomiales,28identités de cellules et127coupures.
Il a aussi vérifié séparément un vrai singletonCP(4,3,1,2,−), classe7mod18,
θ=1/3, deux masses dures nulles. Ce témoin n'est pas ajouté aux153records
historiques ni présenté comme un calcul de notre feuille.

La précision finale de contrat est ajoutée aux textes et à la proposition :
ζ est le prix du support doux déclaré ENTIÈREMENT EXPOSÉ, pas celui du
seul sous-support positif. Aucun codePython ni certificat n'est changé.
Les deux contrôles canoniques PASS gardent exactement leurs empreintes.

Après cet avis favorable, la racine a confirmé explicitement le gel.
Statut final : FROZEN_REVIEWED_SG77_IC76_GLOBAL_REPLAYS_PENDING.
Tous les fichiers de ce sous-lot sont désormais immuables ; aucun calcul
scientifique, écriture ou édition supplémentaire n'y suivra ce gel. La
racine assure les rejeux globaux et l'intégration sans modifier cette feuille.
