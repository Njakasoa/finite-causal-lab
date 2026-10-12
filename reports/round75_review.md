# Jalon75 — six exclusions mixtes et décomposition PB

MM75 exclut126,127,128,129,216,217 pour les deux signes. Le contrat est
IG/CP/PB,T=3, huit populations entières strictement positives,c,h>0,
hard1000 strict, exactement une paire dure utilisable et sept colonnes
douces tendues pour le même dual. Les masses nulles, matrices singulières
et deux angles indépendants sont inclus. La preuve concerne le couplage
effectif, sans transférer les égalités à des sous-supports arbitraires.
Le modèle causal conserve encodeur/transducteur communs, toutes préparations
et politiques adaptatives, action avant observation, label initial seul,
m états persistants, horloge externe et aucune graine persistante gratuite.
m,T,r et classeCP sont fixés avant la limiteIG.

| Famille | Obligations | Simplexes | Positions Bernstein | Coefficients positifs | Faces nulles non physiques |
|---|---:|---:|---:|---:|---:|
|216/217|4|64|190080|166320|134|
|126..129|8|164|869880|768703|237|
|Total|12|228|1059960|935023|371|

Chaque témoin est −N_i+cGa+dGb>0, contrairement à N_i≥0 et Ga=Gb=0.
Pour216/217 les multiplicateurs sont nuls. Pour trois cellules126..129,
la substitution a=u,b=uv couvre strictement b<a ; la diagonale ne vient
pas d'une positivité supposée à v=1. L'exposition reconstruit28domaines et
196colonnes,192strictes et quatre supplémentaires sur a=b. Les unions116/117
se raccordent séparément à DL65. Les listes rationnelles complètes,
couvertures, inverses affines et angulaires sont comparés indépendamment.
Les36mutations ciblées sont rejetées, dont valeurs avec empreintes
cohérentes, confusion des gradients après substitution et retrait du raccord
diagonal. Construction et contre-revue Sol6.1Max favorables, revue analytique
de la racine favorable. Voir `proofs/mixed_mass_obstructions_75.md`.

PB75/FCL-251 apporte une simplification structurelle. À charges fixes,
le même couplage stationnaire et le même dual physique donnent une identité
de permutation en formes quadratiques et coûts réduits non négatifs, avec
résidus de stationnarité explicites. La version coercive rend PB strict
pour huit populations positives et b<1. PB est ainsi déjà impliqué par la
stationnarité complète, les marges, les masses et tous les coûts réduits
valides. Le contrôle exact porte sur47contextes signés ;1316représentations
de prix vérifient directement le passage au sous-gradient primaire.
Aucune exclusion supplémentaire n'en est déduite. Les singularités restent
admises. Voir `experiments/round75_pb/pb_swap_decomposition.md`.

FCL-252 borne la portée de notre méthode de certification. La source
primaire Sloth2017, théorème1, section3 et appendiceA, a été lue. Le calcul
local donne le coefficient −24uh²/[n(n−1)(n−2)]<0 pour tout n≥4 ; un argument
géométrique traite aussi les recouvrements triangulaires finis fermés,
même non conformes ou chevauchants. Ce sont des inférences locales sans
revendication de priorité. La condition suffisante de terminaison exige
une factorisation avec résidu strictement positif sur le fermé. La seule
positivité intérieure ne garantit pas la terminaison. Les identités sont
vérifiées rationnellement ; les arguments de géométrie, compacité et
convergence sont relus analytiquement. Source et preuve :
`experiments/round75/public_source_audit.json`,
`proofs/bernstein_boundary_limits.md`.

Claude Opus5.5High a terminé normalement l'unique revue publique en482,392s
avec timeout3600s, outils désactivés, cwd/tmp et aucun accès au dépôt.
Le prompt ne contient que le polynôme public et des questions classiques.
La réponse n'a pas lu la source ; la racine l'a vérifiée. Seules les parties
auditées sont retenues. La référence secondaire citée de mémoire et un
lemme optionnel ne sont pas importés. Aucun appelAPI n'est effectué lors
du rejeu. Le nouveau payload interne74 reste bloqué avant lancement par
la revue automatique, accord spécifique déjà demandé et non reçu.

Le catalogue passe de28à22étiquettes mixtes, de24à18horsH0∪H1 et de47à35
obligations signées,40à28horsH0∪H1. Les quatre compatibles113,161,164,165
n'ont pas de réalisation ou optimalité démontrée. Les158supports sans
circuit, populations absentes et raccord global restent ouverts. Borne32
et degré maximal certifié6 inchangés ; aucune formalisation compilée,
priorité historique ou percée majeure établie. Ce jalon est un progrès
vérifié local ; l'objectif majeur reste actif.

La validation ciblée rejoue les trois affectations ajoutées au lanceur
global : six contrôles de masses/revue, deux tranches PB disjointes24/23,
le compagnon primaire, les identités Bernstein et la provenance Claude
hors ligne. Chaque partie est bornée à540s, un enfant à la fois. Les deux
tranches doivent reproduire exactement les47résultats canoniques ; ce
partitionnement ne change aucune équation. Résultats et durées effectives :
`reports/round75_validation.json`. Les415tests historiques inchangés ne
sont pas relancés. Les249affirmations et3683fichiers historiques hors les
six fichiers de suivi doivent rester préservés.
