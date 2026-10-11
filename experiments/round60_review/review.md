# Revue60 : verdict et contrôle fini

Les deux lemmes analytiques conditionnels sont établis dans ce dossier.
La couverture universelle H0∪H1 demeure ouverte : aucune présence
forcée d'un rectangle serré n'a été déduite de la stationnarité.
La borne12 est une implication sous cette hypothèse, pas une nouvelle
borne universelle. Aucun contre-exemple énergétique aux deux plans
n'a été certifié ici.

## Détecteur exact root

Lecture intégrale de `experiments/round60_rectangles/check.py` : favorable.
Le script reconstruit les compositions de groupes et toutes les colonnes
de chaque couche. Il recalcule les slacks exacts depuis les certificats
JSON, puis exige quatre coins distincts appartenant à l'ensemble serré
d'un même minorant. Les directions p etq sont celles du lemme ; il
contrôle la relation de marges, l'identité mixte2(p·h)(q·h)=0 et
la stricte positivité du contraste avant de conclure q·h=0.

La sortie archive cinq rectangles pour chacun de trois témoins :

| Certificat déjà établi | Alignement détecté | Couches et nombres |
|---|---|---|
| NS58 | H0 | 2:3rectangles ; 3:2rectangles |
| O59 | H1 | 3:3rectangles ; 4:2rectangles |
| Complément NS58 | H1 | 2:3rectangles ; 3:2rectangles |

Ce sont des comptes d'occurrences du détecteur, pas une classification
des circuits minimaux. Les coins peuvent être serrés sans être positifs
dans le témoin choisi ; cela suffit pour l'identité du lemme.
Le contrôle n'a pas pour objet de recertifier tout IG/PB, déjà traité
par les vérificateurs historiques. Il n'énonce aucune présence universelle
de rectangle et ne parcourt pas tous les profils CP.

Les sous-gradient PB contiennent les multiplicateurs de transport ; les
supprimer pour fabriquer un ordre entre groupes serait injustifié.
CO.2 ne donne pas la positivité stricte de tous les contrastes. Le
potentiel CT29 normalisé décrit dans `conditional_alignment.md` satisfait
les bornes CO.2 et reste hors des deux plans : les conditions nécessaires
de signe et de support ne remplacent pas la stationnarité énergétique.

## Exclusion stationnaire au potentiel CT29 fixé

Lecture intégrale de `experiments/round60/exposure_stationarity.md` et
de `check_scaled_exposure.py` : favorable, portée fixée correctement.
Le calcul autonome `check_scaled_stationarity.py` lit seulement le
certificat29, reconstruit les14colonnes, les sept slacks nuls et sept
stricts, puis calcule lui-même le noyau de la matrice des marges serrées.
Il ne lit pas le champ `direction` du certificat ni les scripts root.

Son rang vaut6 ; le noyau reconstruit sur les colonnes positives est
(1,1,−1,−1,−1,0,1). L'intervalle de non-négativité est[−1/5,1/5].
Les valeurs de R1−R0 aux extrémités sont−157/512et−151/512,
et au milieu−77/256. L'orientation est inverse de celle du certificat
historique ; l'ensemble des extrémités et le défaut minimal151/640
coïncident exactement avec root. L'affinité sur le segment, l'échange de
CO§2 sur l'autre couche et l'équation CO.1 excluent toute complétion énergétiquement optimale
au potentiel fixé, y compris après désymétrisation. Cela n'exclut aucun
autre potentiel hors H0∪H1.

Les deux scripts root ont été rejoués vers `/tmp` avec `--output` ; leurs
sorties concordent avec les références gelées. Le script indépendant
est PASS ; aucun solveur ni calcul flottant n'intervient.

## Portée et provenance

Les preuves réutilisées sont CS, Q54/DG54, CT29, CO et O59. Aucun appel
externe, nouveau sous-agent, nouveau solveur ou balayage n'a été lancé
par cette revue. Le contrôle root porte uniquement sur trois certificats
antérieurs ; les raffinements numériques root restent dans leur dossier
propre et ne sont pas une prémisse des implications analytiques.
Les preuves ne sont pas formellement compilées et aucune nouveauté
historique n'est revendiquée. Aucun fichier historique ou suivi global
n'a été modifié par cette revue.
La contre-lecture root des deux notes est favorable et gelée dans
`experiments/round60/root_review.md`.
