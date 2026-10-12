# Session76 — branche des supports doux indépendants

Écritures limitées à experiments/round76_independent/. Aucun sous-agent,
réseau, contact, publication, installation, modification des tours≤75,
registre global ou gel. AGENTS,README,STATE,RQ et notes75 relus. Un seul
calcul Python standard/Fraction à la fois ; chaque lancement plafond540s.
Le shell local fiable utilise /bin/bash, loginfalse, require_escalated ;
aucun rejet d'approbation automatique n'a été rencontré.

## Jalon intermédiaire

L'inventaire indépendant reconstitue158matrices depuis les cellulesSC51,
55rang5 et103rang6. Les55gardent une compatibilité affine et un paramètre
dual, dont la coordonnée du moment partagé vaut1. Quatre cartes0,14,15,29
imposentρ=0ou1 et contredisent les huit catégories positives.154restent.
Cette exclusion de marges n'est pas une classification de stationnarité.

Le lemme IC76 réduit tout le dual doux à un prix scalaireζ dans un
intervalle exact de formes linéaires en v. Les14coûts réduits sont couverts
par la preuve analytique, avec écart strict≥2w(x−z) au quatrième sommet
JK. La masse dureθ, son circuit quadratique et le paramètre dualrang5
restent explicites. À profil rationnel fixé et Mhat PD, la stationnarité
intérieure devient un polynôme de degré≤6 et un ensemble de signes de
degré≤4. L'énergie est strictement convexe enθ sauf cas plat, impossible
dans la branche x>0. Les extrémités singulières et les colonnes forcées
nulles restent des obligations séparées.

La fausse piste « variation dure de rang≤2, donc degré≤2 » est conservée
ici comme échec analytique : déplacer uniquement la paire viole le moment
I+n de−1. La direction complète(1,−1,−1,1,1,−1,0) a rang exactement4,
mineur(x,y,z,u)=1. Cette correction a été transmise à la racine.

## Échecs conservés

Le premier check_reduction a échoué sur le choix AUXILIAIRE d'un profil
d'identité pour la carte72 : des poids arithmétiques gardaient p,q ou
p+q dégénérés. Le code check_reduction_initial_profile_failed.py et le
journal reduction_attempt1.log sont conservés. Des poids en puissances
évitent la dégénérescence ; aucune donnée physique ni certificateur
historique n'a été modifié.

La première rechercheCP a compté les clés vides d'un defaultdict comme
cartes avec profil :158au lieu113. Code search_cp_initial_counter_failed.py,
sortie cp_search_initial_counter.json et cp_search_attempt1.log conservés.
Le compteur est corrigé par nombre de listes nonvides ; le même domaine
fini est rejoué, sans nouvelle exploration.

Lectures sans conséquence : python absent, remplacé par python3 ; chemins
reports/round75_next_steps.md, experiments/round64_review/check_inventory.py
et experiments/round72_construct/search.py absents, aucune donnée supposée.
La clé de compatibilité de l'inventaire64 est
margin_compatibility_order_1_alpha_rho_alphaS_rhoS, pas compatibility_conditions.

## Lot CP borné et témoin local

Le domaine fini est taille m≤18, premier profil marginalCP par support,
au plus360pinceaux,28bissections rationnelles par racine.832profilsCP
vérifiés ;113cartes ont un profil marginal dans ce domaine,41n'en ont pas.
153pinceaux effectivement testés :99sans racine intérieure,54racines
rejetées exactement, dont48parx−z≤0 et6parw≤0. Aucun candidat admissible.
Ces nombres ne sont PAS des exclusions uniformes des154cartes.

53racines ont un certificat modulaire excluantθ rationnel. Le compagnon
LO76 isole support19/rang5, profil(5,6,2,3,+), classeQ≡4mod45, graine49.
Masses douces rationnelles positives, masses dures positives, stationnarité
primaire complète et quadrique dure exacte, maisθ etv irrationnels. Il
échoue x>z et au dual dur ; aucune selle causale ni optimumIG irrationnel.
Le premier modulo19 est contrôlé, coefficient dominant7nonzero et aucune
racine résiduelle. L'irréductibilité sextique n'est pas inférée.

Contre-revue analytique distincte du SDP3 de la racine conservée dans
classical_review.md : lecture seule, favorable, pas d'audit primaire importé.

## Interfaces stabilisées pour la contre-revue

    python3 -B -m experiments.round76_independent.check_inventory --output FILE_OR_DIRECTORY
    python3 -B -m experiments.round76_independent.check_reduction --output FILE_OR_DIRECTORY
    python3 -B -m experiments.round76_independent.check_local_obstruction --output FILE_OR_DIRECTORY
    python3 -B -m experiments.round76_independent.search_cp --max-size 18 --max-pencils 360 --output FILE_OR_DIRECTORY

Les trois premiers sont des vérificateurs exacts ; le dernier une recherche
bornée conservée. Toutes les écritures suivent--output. Les SHA du code
sont dans les sorties. Le temps seul doit être neutralisé au raccord ;
les listes rationnelles et empreintes restent comparables intégralement.
Pas de gel effectué ; attente de la contre-revue et d'une instruction explicite.

## Rejeux canoniques après stabilisation

Tous les fichiers Python sont stabilisés. Rejeux un à un : inventairePASS
0.248014311s ; réductionPASS3.668594632s ; compagnonlocalPASS0.019853707s ;
même lotCP corrigé2.524015920s. Les153records CP sont identiques avant/après
correction du compteur. Aucune seconde exploration de profils n'a été faite.

La racine a contre-lu favorablement la réduction, avec réserve correctement
intégrée : la PD par connexion demande l'utilisabilité des sept colonnes
dures ; l'inventaire ne la garantit pas. Elle a aussi contre-lu le compagnon
local (PD, modulo19, Dv_y, résidus primaires, rejet debranche), et prévoit
ses trois interfaces dans le raccord global. La contre-revue ne transforme
pas le diagnostic borné en preuve uniforme ni le témoin local en selleIG.
Le lot reste REVIEW_READY_NOT_FROZEN avant instruction explicite.

## Gel autorisé par la racine

Après contre-revue favorable du lemmeIC76 et du témoinlocalLO76, la racine
a explicitement autorisé le gel. Aucun fichier Python, preuve scientifique
ou certificat vérifié n’est modifié. Le raccord global de15contrôles reste
en attente ; ses rejeux incluent les trois vérificateurs et le même
diagnosticCP corrigé. Statut final de feuille :
FROZEN_REVIEWED_IC76_LO76_GLOBAL_REPLAYS_PENDING. Aucune autre écriture
ni calcul scientifique ne suivra ce gel dans cette feuille.
