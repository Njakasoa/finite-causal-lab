# Session76 — revue indépendante

Relecteur Sol6.1 Max. Écritures limitées à `experiments/round76_review/*`.
Lecture initiale : AGENTS,README,STATE,RESEARCH_QUESTION actuels,
MX72,DL65, preuve MM75 et données du catalogue restant75. Aucun sous-agent,
contact externe, lanceur ou registre global ; intégration laissée à la racine.
Les lots gelés jusqu’au75 sont seulement lus.

Le modèle et le checker75 sont copiés localement ; les interfaces76 sont
adaptées aux obligations indépendantes des groupes g188/g190/g206 et aux
deux triangles. Aucun module constructeur76 n’est importé.

Commandes achevées (shell /bin/bash,login=false,workdir absolu du dépôt,
sandbox_permissions=require_escalated) :

    python3 -B -m experiments.round76_review.exposure --output experiments/round76_review/dual_target > experiments/round76_review/exposure_target.log 2> experiments/round76_review/exposure_target.stderr
    python3 -B -m experiments.round76_review.exposure --index 48 --index 49 --index 51 --index 109 --index 110 --index 111 --index 112 --index 162 --output experiments/round76_review/dual_other > experiments/round76_review/exposure_other.log 2> experiments/round76_review/exposure_other.stderr

Premier audit :44 domaines,308 coûts manquants,300 stricts+8 diagonaux nuls,
PASS en0,243 s environ. Second audit :36 domaines,252 coûts,
246 stricts+6 diagonaux nuls,PASS en0,184 s environ. Résultats et empreintes
des dépendances conservés dans leurs répertoires. Les fichiers stderr sont
vides. Ordres et unions transmis au constructeur et à la racine.

Une lecture a cherché `experiments/round75/catalogue_after75.json`, absent ;
la bonne source `experiments/round75/remaining_after.json` a ensuite été lue.
Ce défaut de chemin n’a déclenché aucun calcul ni aucune modification75.

La revue a libéré son processus à la demande de la racine pour son petit
contrôle SDP76, puis repris après son signal. Un seul calcul de revue à
la fois, chacun muni d’une alarme 540 s ; plafond d’équipe 4 processus.
Les sorties finales des certificats iront dans final_g188/,final_g190/,
final_g206/. Aucun gel n’est effectué à ce stade.

Premier certificat final disponible : g188 reconstruit par

    python3 -B -m experiments.round76_review.check --certificate experiments/round76_construct/certificate_g188.json --output experiments/round76_review/final_g188 > experiments/round76_review/check_g188.log 2> experiments/round76_review/check_g188.stderr
    python3 -B -m experiments.round76_review.mutations --certificate experiments/round76_construct/certificate_g188.json --output experiments/round76_review/mutations_g188 > experiments/round76_review/mutations_g188.log 2> experiments/round76_review/mutations_g188.stderr

PASS 8,278117 s pour27 simplexes,107580 positions,86075 positifs,51 faces
exclues. Mutations PASS 36 rejets en 20,886762 s. Aucun défaut de certificat.
Les calculs ont été séquentiels ; sorties et stderr conservés.

Une recherche ultérieure a essayé le chemin absent
`proofs/mixed_mass_obstructions_74.md` ; `rg --files proofs` a retrouvé
`proofs/mixed_mass_obstructions.md`, primaire MM74 relu pour les cinq
signes négatifs impairs antérieurement exclus. Deux corrections de documents
par apply_patch ont échoué sur un contexte de texte, sans écriture partielle ;
elles ont été reprises avec des contextes exacts. Aucun échec mathématique.

Les audits initiaux dual_target/dual_other sont préservés, car les recherches
triangulaires du constructeur les référencent avec SHA. Le commentaire
d’exposition a depuis été précisé sans modification de calcul ; les rejeux
avec dépendances du code final iront dans final_auxiliary/exposure_target/
et final_auxiliary/exposure_other/. Les mutations finales iront dans
final_auxiliary/mutation_verification.json.

Paquet g190 reconstruit par

    python3 -B -m experiments.round76_review.check --certificate experiments/round76_construct/certificate_g190.json --output experiments/round76_review/final_g190 > experiments/round76_review/check_g190.log 2> experiments/round76_review/check_g190.stderr

PASS 30,641400 s,75 simplexes, 317130 positions, 237352positifs, 147 faces ;
45 cellules triangulaires a=uv,b=v,30 cellules carrées. Aucun défaut de
modèle, coefficient, inverse, frontière ou raccord diagonal trouvé.
Les deux rejeux d’exposition avec code final ont été exécutés séquentiellement
vers final_auxiliary/exposure_target et final_auxiliary/exposure_other.

    python3 -B -m experiments.round76_review.mutations --certificate experiments/round76_construct/certificate_g190.json --output experiments/round76_review/mutations_g190 > experiments/round76_review/mutations_g190.log 2> experiments/round76_review/mutations_g190.stderr

Mutations g190 PASS 41 rejets32,354447 s : gradient direct, omission et
orientation de la carte triangulaire, remplacement des gradients originaux
par gradients après changement de coordonnées, et raccord diagonal inclus.

Ajout d’un contrôle exact explicite : le rang des quatorze incidences est 6
pour chaque couche, égal au rang des sept colonnes tendues. Les slacks
manquants sont donc invariants aux prix libres. Une troisième tentative
apply_patch a échoué sur un contexte documentaire mal recopié ; la reprise
a réussi, sans défaut de certificat. Rejeux d’exposition finaux PASS avec
compteurs inchangés ; le premier état final sans ces champs de rang est
conservé dans initial_final_auxiliary/. La mutation de l’invariance de jauge
a été ajoutée au code pour le rejeu final combiné g190,puis g206.

Dernier paquet et mutations finales :

    python3 -B -m experiments.round76_review.check --certificate experiments/round76_construct/certificate_g206.json --output experiments/round76_review/final_g206 > experiments/round76_review/check_g206.log 2> experiments/round76_review/check_g206.stderr
    python3 -B -m experiments.round76_review.mutations --certificate experiments/round76_construct/certificate_g190.json --certificate experiments/round76_construct/certificate_g206.json --output experiments/round76_review/final_auxiliary > experiments/round76_review/mutations_final.log 2> experiments/round76_review/mutations_final.stderr

g206 PASS 82,376985 s, 130 simplexes, 679800 positions, 591768 positifs,
168 faces exclues. Mutations combinées PASS 49 rejets en 38,471328 s.
Total 232 simplexes,1104510 positions,915195 positifs,366 faces exclues.
Avis final favorable aux dix étiquettes sous IG/CP/PB et le contrat de l’audit.

Lecture primaire du texte constructeur `mass_obstruction_76.md` favorable
pour le contrat, le support effectif, les rangs, les bases ouvertes et DL65.
Les simplifications de prose sur les témoins ont ensuite été corrigées :
190− a 25 Ga + 2 masses directes ;190+ a 2 Ga ;191+ a 2 Ga + 1 masse directe.
L’histogramme propre ci-dessous confirme les comptes directement depuis
les sorties indépendantes, sans reprendre les derniers résumés de journaux.

    python3 -B -m experiments.round76_review.compare_exposure --output experiments/round76_review > experiments/round76_review/compare_exposure.log 2> experiments/round76_review/compare_exposure.stderr
    python3 -B -m experiments.round76_review.histograms --output experiments/round76_review > experiments/round76_review/histograms.log 2> experiments/round76_review/histograms.stderr

Accord exact des 80 lignes d’exposition initiale et finale, après contrôle
des champs de rang ajoutés. Histogramme final :39 Ga + 45 Gb directs,
34 masses directes,114 masses avec gradients. Aucun défaut dans les
certificats rationnels ni changement scientifique suite à ces corrections.

Contrôle bref de provenance :52 empreintes des six résultats finaux,
13 dépendances distinctes, toutes conformes aux fichiers courants
(`final_dependency_check.json`). Les versions antérieures de exposure.py
et mutations.py sont reconstruites comme textes inactifs et leurs SHA
comparés aux empreintes d’origine :PASS, `source_history.json` et
`historical_sources/`. Les journaux et stderr de ce contrôle sont conservés.

Autorisation explicite de gel reçue de la racine après les calculs et les
49 mutations. Finalisation limitée aux documents et au manifeste ; code
mathématique et sorties scientifiques conservés. Le manifeste auto-exclut
sa propre empreinte, inventorie tous les fichiers du sous-lot et les
dépendances scientifiques, puis son SHA est communiqué à la racine.
Aucun processus long ne reste actif et les écritures cessent après ce gel.
