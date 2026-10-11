# Verdict indépendant PL66

Revue analytique favorable de proofs/pure_line_halfline_obstruction.md :
CO66, exclusion166 hard10, t=1 inclus pour166 hard11, contradictions de
marges195−/57− et projections radiale/tangentielles sont corrects. Le raccord
exposé de57 à hard00 a été explicité dans la preuve root après signalement.
Aucune contradiction mathématique détectée. Pas de formalisation compilée
ni revendication de priorité historique.

Le modèle indépendant reconstruit les matrices catégorielles et les marges
RREF pour les38 contextes signés réellement possibles avant CO. Il n'importe
ni les moments root ni les particuliers SC51 comme données de reconstruction.
Une comparaison finale deA/B/Ga/Gt/V concorde coefficient par coefficient.
Les deux directions libres sont éliminées identiquement sans fixer t.
check_models.py vérifie aussi les deux contradictions de marges et le segment
fermé195−. Résultat PASS en3,368s.

Pour les cinq cas166±,194±,195+, check.py ne lit que le certificat curaté,
reconstruit les polynômes avec notre modèle et audite les domaines à partir
de nos propres marges projetées. Il vérifie tous les sommets et les chaînes
de bord orientées des triangulations. La substitution a=(1+τ)/2,t=t_lower+v
est développée par binomiaux, sans appeler Poly.substitute. Pour194/195,
t_lower=(5−τ²)/4 est utilisé directement. Chaque puissance de v est ensuite
traitée séparément : v est non borné et reste non négatif.

Une substitution affine monomiale indépendante et la conversion Bernstein
inverse par différences finies reconstruisent les coefficients exacts.
Tous sont non négatifs. Le bloc v⁰ possède une ancre positive d'indiceτ=0
sur chaque face physique ; les autres faces ont p,q,2p−q ou2q−p identiquement
nul. Ainsi P>0 vaut aussi sur les frontières de masses et en a=1/2, tant
quea<1, sans condition d'inversibilité.

Résultat PASS en41,173s :133cellules,735570positions de coefficients,
658551coefficients positifs,228faces physiquement interdites. Les totaux
concordent avec le contrôle root. Ga etGt sont dérivés avant substitution ;
leur combinaison n'est pas la dérivée d'un autre quotient paramétré.

Les cartes166/194/195 sont exclues pour les deux signes dans cette branche ;
57− est exclue par les marges.54/55 hard00 sont aussi exclus par CO.
56± et57+ restent ouverts. Les quatre autres étiquettes54/55/114/115 ne
sont pas forcément alignées : plusieurs contextes sont hors des deux plans,
et les contextes compatibles gardent une équation supplémentaire à prouver.
Leur cartographie est conservée dans exposure_and_co.md.

La simple exposition, les bornes CO nécessaires ou l'échec d'un séparateur
ne constituent pas la stationnarité globale. Aucun sous-support arbitraire,
aucune catégorie absente ni optimalité à taille finie n'est couvert. H0∪H1
reste ouvert et la borne générale32 inchangée.

Statut administratif : GELÉ, `FROZEN_FAVORABLE_EXACT_REVIEW`. La contre-revue
root est favorable et la stabilité des dépendances scientifiques confirmée.
La cartographie finale explicite l'incompatibilité de114/115 hard01 avecH0,
conformément à l'inventaire64 ; l'omission initiale est conservée danserrors.md.
