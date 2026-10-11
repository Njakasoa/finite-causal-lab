# Session37 — faisabilité universelle rare/rare

Tour36 classé progrès : HEAD ff6537870acadeaae42e1e3e0ff6527bdac5e0c4,
dépôt propre vérifié ; README, STATE et RESEARCH_QUESTION relus. Objectif
majeur actif. Un Sol6.1Max et un ClaudeOpus5.5High ; appel Claude unique
session77048, délai1800s, tâche et deux documents autorisés seulement.

Root : les populations entières et rare/rare donnent s+1,l≥5,r≥4.
Deux triangles décalés en f,g et trois régions du domaine l,r couvrent
l’ensemble, frontières comprises. Huit coins formels remplacent les
min/max de Ry.48 polynômes donnent84840 coefficients non négatifs.
Sol confirme la couverture et reconstruit maintenant le certificat de façon
indépendante ; résultat global non encore inscrit au registre.

Normalisation :109 contrôles exacts confirment EY=(9m/2)Ry sur la projection.
384 évaluations rationnelles relient les polynômes au résidu EY avec facteur
24lr(6lr)^4D, après restauration du facteur monomial positif retiré.
Ces contrôles finis ne sont pas utilisés comme preuve universelle du signe.
Le changement de base polynomial et la reconstruction indépendante portent
la preuve universelle en cours de revue. Aucun échec numérique masqué.

Incident de revue : l'ancien Sol a subi deux erreurs de flux terminales
(91ace932-c209-4b45-b8c2-dbf1ed9f2111 puis f33eac3a-7d3f-49fa-ab5b-250ec89192c9).
Un remplaçant Sol6.1Max, contexte limité, reprend le même lot. Aucun appel
Claude relancé. La CLI Claude est confirmée vivante après12min48, PID172257.
Le remplaçant a reçu le correctif d'environnement shell escaladé déjà
utilisé par root ; aucun changement global du système.

Extension frontière candidate : avec s+1 et A4 présente, une catégorie S
absente dans rare/rare impose a=1 (S_L1 absente), ou le miroir s−1.
Domaine l≥3,r≥4,f=2/(3l),g∈[4/(3r),(1−f)/2].24 blocs polynomialement
non négatifs,33630 coefficients, en attente de contrôle indépendant.
Trois témoins complets avec une catégorie omise passent ; énergies
4427/2937,10393/6173 et complément4427/2937. Aucun coefficient n’a été
interprété comme une probabilité sur une catégorie vide.

Contrôle indépendant principal reçu :16 identités génériques,48 réexpansions,
84840 coefficients non négatifs dont18378 zéros ; premières16 mutations
rejetées. Le remplaçant Sol poursuit métadonnées, mutations et preuve complète.
RC37 ajoute une construction rationnelle par interpolation diagonale et une
formule fermée d'énergie ; le défaut de transport strict dès deux marques
implique que tout couplage optimal appartient à la face sans cooccurrence.
Cette conséquence est en revue distincte ; elle ne suppose pas l'unicité
du potentiel ni du couplage.

## Résultat validé37 — rationalité de tous les régimes extérieurs

RF37 et RB37 résolvent universellement la dernière équation de stationnarité
rare/rare, frontières comprises. Les certificats indépendants couvrent72
blocs et118470 coefficients rationnels non négatifs, avec66 mutations rejetées.
RC37 donne une formule explicite d’énergie, un couplage et un potentiel
rationnels, et décrit tous les optima sans cooccurrence lorsque A4 est présent.
Le complément traite dense/dense ; EP et RC32 complètent les catégories absentes.
Ainsi, pour T3,k1,c,h>0 et μ1,μ2∈[0,1]∪[2,3], E_IG et C_IG sont rationnels,
et le polytope optimal du profil canonique fixé est rationnel. RC32 seul
n’implique aucune localisation sur V. Registre FCL-188 à190.

Une éventuelle irrationalité globale dans ce régime exige désormais au moins
une moyenne strictement centrale. La rationalité générale, la classification
des noyaux à q fini, la priorité historique et la portée majeure externe
restent ouvertes. Voir proofs/rare_feasibility.md, rare_optimal_construction.md
et rare_boundary_feasibility.md, et literature/round37.md.

ClaudeOpus5.5High : un appel, plafond1800s, succès1573,223s. Sa réduction
scalaire est contrôlée par12 identités polynomiales ; il n’avait pas démontré
le dernier signe. RF/RB sont validés séparément par Sol6.1Max. Le remplacement
du premier Sol après deux erreurs de flux est documenté ; aucun Claude relancé.
L’objectif majeur reste actif. Reproduction intégrale PASS :415 tests
en47,205s ; toutes les reproductions en276,974s. Lot37 :75 empreintes,
93 mutations rejetées, certificats régénérés aux octets identiques.
Registre190 entrées,187 antérieures préservées.


Gel37 : aucun échec de validation intégrale ; code0,276,973600589s,
plafond590s. Les seules erreurs de cette revue étaient deux interruptions
terminales du premier agent Sol, conservées ci-dessus. Claude a fini sans
relance ni timeout. Pas de nouveau scan de classes ; la preuve de signe est
universelle sur les domaines continus paramétrés. L’audit primaire ciblé est
conservé sans revendication de priorité. Prochain chantier : localisation
et stationnarité des faces avec au moins une moyenne dans(1,2), sans
réutiliser l’ordre global déjà réfuté par COX. Objectif majeur actif.
