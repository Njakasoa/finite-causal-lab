# Contrelecture indépendante78 — verdict favorable

Feuille propre de `/root/mixed75_review`, écrite exclusivement dans
`experiments/round78_review`. Aucun exécutable constructeur ou historique
n'est importé par les contrôleurs propres : seuls les JSON scientifiques
sont lus, puis les incidences et énergies sont reconstruites avec Python
standard et Fraction. Preuves analytiques, calculs exacts et lecture
documentaire sont distingués ci-dessous. Aucune formalisation compilée ou
nouveauté externe n'est annoncée.

## Contrat commun

IG/CP/PB : un encodeur et un transducteur communs à toutes les préparations
et politiques adaptatives, action avant observation, label accessible
initialement seulement, m états persistants, horloge extérieure, aucune
graine persistante gratuite. Fixer m,T,r et la classe CP avant la limite.
Les transports sont des couplages limites ; aucun optimum opérationnel
à quotient fini n'est établi par cette feuille. Branche canonique
T=3,k=1,A2/S1,c=2l−r>0,h=2r−l>0,s=±1.

La connexion SG78 admet les populations nulles. Les exclusions IC78 et D6
conservent leurs huit populations strictement positives. Les masses des
transports peuvent être nulles. Un support déclaré entièrement exposé
impose toujours ses égalités pour le même dual, même aux colonnes de masse
nulle. Le sous-support positif ne remplace jamais ce support déclaré.

## SG78 : catégories absentes

Avis analytique favorable, détaillé dans `sg_population_boundary.md`.
Les deux bilans de composantes ont déterminant ch/(3lr)>0. Ils imposent
AL=SL,AH=SH puis AL/l=AH/r>0. Chaque composante rencontre les quatre
blocs mode/type. Si une catégorie est absente, un bloc a un seul sommet
présent, ce qui exclut deux composantes. CP n'intervient pas sur cette
frontière ; SG77 reste nécessaire pour le cas huit populations positives.

Sur les N catégories présentes, le noyau de l'énergie est la constante,
les trois contraintes de jauge ont rang3, et la forme physique est PD
en dimension N−3. La préservation de ce sous-espace par L et δ∈H donnent
l'équivalence entre stationnarité réduite et toutes les équations présentes.
Aucune PD5 ni injection de cinq coordonnées n'est transférée aux catégories
absentes. La rationalité du potentiel nécessite un transport rationnel.

Le contrôle propre `boundary.py` retrouve intégralement les80motifs de
présence et1840coupures de root, les trois contrôles physiques N=4/6/7,
puis un quatrième contrôle indépendant l=r=1,s=+1. Leurs dimensions
physiques sont1/3/4, et1. Les80motifs sont une sur-couverture combinatoire
abstraite ; les exemples de profils ne remplacent pas la preuve universelle.
Calcul propre PASS en0,0168s. Les anciennes empreintes de la sortie initiale
restent archivées ; la source canonique root finale est épinglée séparément.

## D6 : raccord113+, corps commun et métrique de rang1

Le théorème D6/52 existait avant ce tour. Le suivi77 annonçant les quatre
cartes113/161/164/165 sans réalisation/optimalité démontrée était trop fort :
le profil(6,10,3,1,+1),m16,T3,r10,CP7mod45 réalise exactement113+ sous
hard1000strict, contexte(0,1,−1), ordre z<u. Le raccord78 identifie ce
témoin dans le catalogue ; il ne crée pas un nouvel optimum.

Le contrôleur propre `aligned.py` reconstruit la projection physique et
le Gram des différences depuis huit catégories, les mineurs de P0 et
P(θ*), les polynômes de Cramer et la sextique irréductible modulo53.
Il compare les potentiels et τ, puis vérifie16marges,8stationnarités,
14masses positives,14égalités et14écarts stricts sur tous les coûts.
Le relèvement uniforme comporte2136cellules positives et48sommets connexes.
La congruence CP est contrôlée sur sa période dérivée45. Calcul propre
PASS en0,0866s.

L'énergie et la distance pondérée à la variété de rang1 ont degré6.
P0 est rationnelle PD et P(θ*) PD ; l'identité de différence des distances
donne bien l'unique minimiseur global du problème géométrique. L'argument
contre une selle complète dans un même corps réel de degré≤2 est correct :
δ est rationnel et l'énergie de degré6 appartient au corps d'un potentiel,
ou à celui d'une solution rationnelle du système linéaire d'un transport
optimal. Le lemme77 concernant une seule quadrique rationnelle reste valide.
Il ne décrit pas, par reconstruction rationnelle définie sur les témoins,
l'ensemble complet des selles D6. Un paramétrage rationnel de la seule
quadrique de contrastes reste possible.

164/165 imposent y=w, ce qui ne force H1 que si x=z+u. Leur compatibilité
avec un gabarit H1 signifie une intersection possible, pas une inclusion
de tous leurs potentiels. Le complément réel de D6 possède le support
doux161 mais le tétraèdre dur1110 et CP3mod45 ; ce n'est pas un témoin de
161/hard1000. La preuve et le contrôleur d'archives aligned78 distinguent
correctement ces contrats. Le petit audit de neuf témoins archivés reste
borné ; notre reconstruction propre principale porte sur D6/113+.

## IC78 : couverture, plafonds et listes CP

Le contrôleur propre `independent.py` reconstruit les36domaines de seuil,
les260ordres faibles et7800instances de phases, puis les222supports.
Les diagonales a=b et t=1 figurent dans cette couverture. Les contextes
t=1 à deux paires dures sont retirés conformément au contrat une paire.
Après les quatre exclusions historiques0/14/15/29, les154supports
indépendants donnent exactement664obligations normalisées, deux signes
compris. Aucun transfert par simple inclusion de supports n'est employé.

Les marges réduites sont extraites des huit incidences catégorielles, et
les huit équations originales sont contrôlées modulo les compatibilités.
Les163combinaisons Farkas non négatives produisent une contradiction avec
un poids strict positif. Les51plafonds exacts produisent K(p+q)−1≥0.
Comme p<2q et q<2p, on obtient l,r<3K ; le plafond entier est bien
ceil(3K)−1, jamais ceil(3K). Les huit populations positives imposent l,r≥3.
Les énumérations sous ces plafonds PROUVÉS sont donc exhaustives.

Toutes les listes et compteurs de profils ont été reconstruits, avec
masses douces non négatives, compatibilités de rang5, intervalles durs
fermés et singletons. Chaque congruence CP est résolue par pgcd puis
inverse modulaire, les deux classes étant raccordées par CRT général.
Aucun balayage de Q avec un plafond arbitraire n'est utilisé. Il en
résulte26obligations sans profil CP marginal et25listes finies restantes.
La preuve analytique particulière16/17, qui donne3ρ≤s(p+q), est correcte
sur leurs cellules réelles et exclut tous leurs contextes sans CP.

## IC78 : stationnarité sur les intervalles complets

Les159pinceaux des25listes sont reconstruits depuis l'énergie des triples
et la projection physique à huit catégories, puis normalisés par le facteur
positif9pq(p+q). Le circuit est dérivé des sept colonnes dures déclarées,
y compris celles dont la masse est nulle.

Les275matrices aux extrémités ont chacune cinq mineurs strictement positifs.
Par affinité et convexité du cône PD, tout l'intervalle est PD. Tous les275
potentiels rationnels de bord ont un circuit non nul ; les43singletons
sont ainsi exclus. Les116autres pinceaux donnent des déterminants et
numérateurs de degré≤4. Les identités polynomiales Mnum=detM·B et
Pcrit=−num'Dnum sont vérifiées coefficient par coefficient.

Sturm donne61intervalles sans racine intérieure et55avec une racine.
Les intervalles rationnels isolants certifient50violations de x−z>0 et
5violations de w>0. Aucun de ces points n'atteint donc le contrôle des
duals complets ; il serait inutile et incorrect de les déclarer selles.
Le prix libre de rang5 n'est pas fixé arbitrairement : il n'est simplement
pas nécessaire aux rejets antérieurs par la branche stricte.

Calcul propre complet PASS en28,9078s. Les18étiquettes fermées sont
16,17,18,19,33,34,39,40,45,46,69,70,71,73,83,149,150,151 :11rang6 et7rang5.
Les9exclusions par seules marges+CP y sont incluses, et16/17 sont incluses
dans ces9. Il reste136des154étiquettes,450obligations non fermées par cette
méthode. Les275bords ne constituent pas une grille d'un domaine ouvert.

## Rejeu, mutations et limites

`reproduce.py --output FILE_OR_DIRECTORY` réalise séquentiellement cinq
groupes : SG,D6,IC,concordance intégrale des quatre étapes IC,18mutations
ciblées. Le canonique final est assemblé à partir des contrôles déjà PASS,
sans répéter les calculs mathématiques ; le rejeu global exécutera réellement
ces cinq groupes. La sortie ne contient aucun chemin temporaire ni SHA de
ses propres JSON régénérés. Les empreintes des entrées stables et du code
final sont distinctes des comparaisons scientifiques.

Les18mutations rejettent notamment multiplicateur négatif, source altérée,
contradiction sans poids strict, K ou plafond entier incorrect, profil CP
omis, résidu CRT faux, colonne nulle non déclarée, circuit de bord nul
inventé, singleton oublié, déterminant/sextique corrompus, isolant hors
intervalle, signe de branche inversé, coupure omise, PD5 fictive, dual D6
et cible métrique altérés. PASS en0,2207s ; ce n'est pas une garantie générale
de résistance à toutes les corruptions.

Lecture analytique favorable de `round78/public_tools.md` sur son noyau
limité : degré séculier≤6 hors singularités, rationalité des strates
scindées et persistance locale sous hypothèses explicites. Les corrections
aux réponses Claude sont conservées par root. Aucun appel externe ni
consultation primaire indépendante n'a été effectué ici ; les assertions
externes de priorité restent non établies par notre feuille. Ces outils
génériques ne sont pas des dépendances scientifiques de nos trois avis.

La borne globale32 reste inchangée. Aucun alignement universel H0∪H1,
aucune borne universelle6, aucune fermeture des quatre cartes mixtes
restantes, ni aucune infinité de nouveaux profils IG/CP n'est déduite.
