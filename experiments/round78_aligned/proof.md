# Raccord78 — D6 réalise la carte113 et réfute une réduction quadratique des selles

Statut : preuve analytique locale et vérification exacte distincte. Le résultat
de degré six est celui de D6/52, déjà établi ; le présent lot corrige son
absence de raccord au catalogue des cartes restantes. Aucune formalisation
compilée, priorité historique ou nouveauté externe n'est revendiquée.

## Contrat, sources et quantificateurs

Conserver IG/CP/PB : UN encodeur et UN transducteur communs à toutes les
préparations et politiques adaptatives ; action avant observation ; label
accessible seulement initialement ; m états persistants ; horloge externe ;
aucune graine persistante extérieure gratuite. Fixer m,T,r et la classe CP
avant la limite q→∞. Les transports ci-dessous sont des couplages limites ;
aucun noyau optimal à q fini n'est annoncé.

Sources internes lues : instructions AGENTS, cadrage courant README/STATE/
RESEARCH_QUESTION ; `proofs/degree_six_integer_gap.md`,
`proofs/canonical_profile_congruences.md`,
`proofs/cp_transport_connectivity.md`,
`proofs/rational_pencils_and_quadrics.md`,
`proofs/mixed_full_stationarity_reconstruction.md`,
`experiments/round64_review/catalogue_alignment.md` et les deux catalogues
gelés SC51/round64. Les preuves publiques d'IG/CP/PB ne sont pas redémontrées
par ce lot. Aucun accès externe ni appel Claude n'a été effectué par l'agent.

Les coordonnées de variations sont A=(0,x,y,y+z), S=(0,u,0,w).
H0 est y=0 ; H1 est Y=y−x+z+u−w=0. Leur projection physique SG77 conserve
x,y,z,u,w ; on ne confond pas ces cinq coordonnées avec huit potentiels
bruts sans centrage. Dans la branche hard1000 stricte,
x>max(z,u)>0 et w>0.

Une égalité de circuit requiert toutes ses colonnes tendues pour un même
dual. Une masse nulle n'en supprime aucune. Ici les quatorze masses sont
strictement positives : toutes les colonnes déclarées sont utilisables,
et leurs duals sont contrôlés sur les quatorze orbites de chaque couche.

## Proposition A : réalisation exacte de113+

D6 utilise (l,r,a,b,s)=(6,10,3,1,+1), m=16,T=3. Les populations sont
nA=(3,3,9,1), nS=(4,2,8,2), et les fréquences fL=4/9,fH=2/15.
La réalisation CP est exactement q≡7mod45. Le nouveau contrôleur construit
une graine entière q=97 et un incrément45, puis vérifie leurs96degrés par
couche. Le passage de la période suffisante2700 à45 conserve60classes
ayant le même profil canonique et la même énergie, comme dans D6.

Les supports entièrement exposés sont :

| Couche | Cubes | Lignes |
|---|---|---|
| dure1 |100,010,001,011|10,01,11|
| douce2 |000,001,010,100|00,01,10|

La seconde ligne coïncide exactement avec SC51[113], sans permutation
silencieuse de groupes ni de coordonnées. Son unique fibre complète est
(J,K)=(0,0), sa paire douce est(ε,L)=(0,0), et son unique circuit impose
y=0. La couche dure porte la paire(εh,Lh)=(0,1), avec singleton10.
La quadrique dure est xy+zu−xw=0, soit zu=xw sur H0. Le contexte complet
est [εh,Lh,t_order,ab_order]=[0,1,−1,−1] : w<x et z<u.

Le contrôleur reconstruit les huit lignes de la projection physique SG77
depuis les populations, puis l'énergie comme une somme de différences
quadratiques sur chaque triple. Les quatorze masses D6 satisfont16marges
catégorielles et les8équations de stationnarité catégorielle complète.
Une élimination indépendante résout les deux minorants du carré COMPLET
des sommes physiques ; elle donne exactement14égalités et14écarts
strictement positifs. Aucun circuit supplémentaire ni seconde paire dure
n'est oublié.

Le relèvement uniforme d'une orbite de masse μ se fait sur

    N = nA,i nA,j nS,k × (2 si i≠j, sinon1)

triples étiquetés. Chaque sommet d'un mode A reçoit μ cA,i/(2nA,i),
chaque sommet S reçoit μ cS,k/nS,k. Les marges et équations catégorielles
impliquent donc séparément les96marges et48stationnarités étiquetées.
Le contrôleur énumère leurs2880cellules autorisées ;2136sont positives
et relient les48sommets. Leur Laplacien est défini positif sur U.

Les minorants valent cellule par cellule, pour tout transport concurrent
C, invariant ou non. Avec le potentiel physique p et la stationnarité
Lβp=δ, ils donnent

    E_C(δ) ≥ 2δ·p−pᵀL_Cp ≥ δ·p = E_β(δ).

β est donc une vraie selle du problème continu complet. PB et IG donnent
la même portée globale que D6 ; aucun résultat énergétique nouveau n'est
déduit d'une grille. La connexité rend le potentiel optimal sur U unique.

Conséquence de suivi : la formulation «113/161/164/165 n'ont aucune
réalisation ou optimalité démontrée» est trop forte.113+ a déjà le témoin
D6 sous le même contrat hard1000. Ce raccord ne ferme pas113−, ni161±,
ni164±, ni165+.

## Proposition B : aucune selle complète en corps de degré≤2 pour D6

Le contrôleur dérive le polynôme f de D6 par Cramer sur la restriction
physique y=0 et le numérateur de zu−xw. Il isole sa racine θ avec Sturm,
puis vérifie son irréductibilité modulo53. Les huit potentiels, masses
et prix sont calculés dans K=Q(θ), [K:Q]=6, sans flottants.
L'énergie E=b·v annule son polynôme D6 et1,E,…,E⁵ ont rang6 sur Q.
Ainsi [Q(E):Q]=6. La constante C=2025E/524288 a le même degré.

Si un autre potentiel optimal physique avait toutes ses coordonnées dans
un même corps réel L de degré≤2, δ étant rationnel, E=δ·p appartiendrait
à L : contradiction. Plus fortement Q(p) a degré6 pour le témoin D6,
puisque p∈K et E∈Q(p). Les prix et les masses du témoin sont également
dans K ; le corps commun de toute la selle construite est exactement K.
L'unicité sur U exclut un autre choix de potentiel de plus petit degré.

Un transport optimal dont toutes les masses appartiendraient à L, avec
[L:Q]≤2, aurait un Laplacien sur L. Résoudre son système stationnaire
linéaire avec les contraintes rationnelles de U produirait une solution
sur L et une énergie sur L, même en présence d'un noyau. Contradiction
encore. Ceci concerne le couplage limite, pas un noyau fini opérationnel.

L'outil77 sur UNE quadrique rationnelle dans un polyèdre rationnel mixte
reste correct. Il ne peut pas s'appliquer tel quel à l'ensemble des
selles complètes de113. En particulier, aucune description équivalente
de cet ensemble par une seule équation quadratique rationnelle et des
contraintes affines rationnelles, avec reconstruction rationnelle définie
sur les témoins, ne peut donner la selle D6 : l'outil77 fournirait alors
un témoin dans un même corps de degré≤2, contradiction avec E.

La quadrique de contraste seule possède bien le paramétrage rationnel
(x,z,u,w)=x(1,a,b,ab). Ce fait n'est pas réfuté. Ce sont les contraintes
de stationnarité complète et d'optimalité qui ne deviennent pas toutes
affines dans un tel paramétrage. Une unique égalité quadratique de
compatibilité des coûts n'est pas une unique égalité quadratique pour
l'ensemble des variables KKT de la selle.

## Interprétation exacte comme approximation de rang1 pondérée

Dans l'ordre v=(x,z,u,w), la restriction y=0 donne le faisceau D6
P(θ)=P0+θD et la charge b=(10/3,26/15,10/9,26/15). Les mineurs
principaux successifs de P0 valent

    527/72, 6122/225, 11056/135, 1031582362/4100625,

tous strictement positifs. P0 est donc une métrique rationnelle définie
positive. Les seules entrées non nulles de D sont D_xw=D_wx=2/3 et
D_zu=D_uz=−2/3 ; vᵀDv=(4/3)(xw−zu). La cible rationnelle a=P0⁻¹b vaut

    (201060495/515791181,
     189910410/515791181,
     398277783/1031582362,
     190929960/515791181).

Le problème de distance

    min (v−a)ᵀP0(v−a),  det([[x,z],[u,w]])=0

a v* comme UNIQUE minimiseur global. En effet P*=P(θ*) est défini positif
(SG77, et les quatre mineurs sont aussi contrôlés exactement). Pour tout
v vérifiant det=0, vᵀP0v=vᵀP*v. Puisque P*v*=b,

    distance(v,a)−distance(v*,a)=(v−v*)ᵀP*(v−v*)≥0,

avec égalité seulement en v=v*. Sa valeur aᵀP0a−E a degré6. C'est une
interprétation classique de géométrie algébrique de la donnée D6 ; elle
ne prouve aucune nouveauté externe. L'audit primaire d'antériorité est
supervisé séparément par la racine, sans source externe consultée ici.

## Complément et limites des autres cartes

Le complément de marques p'=−Sp, n'=Sn, δ'=−Sδ transporte coûts,
masses et stationnarité. Le profil devient nA'=(3,3,1,9),
nS'=(2,4,2,8), s'=−1. Les congruences donnent q≡3mod45 ; une nouvelle
graine q=138 et l'incrément45 sont construits exactement. Le support doux
est alors EXACTEMENT SC51[161] et Y'=0. Mais son support dur est

    cubes011,100,101,110 ; lignes10,11,20,

c'est le tétraèdre1110, pas1000. Il satisfait
x(y−x+z+u)−zu=0 et viole l'équation hard1000 xy+zu−x²=0 du contexte161
restant. Ce témoin complémentaire est réel et CP, mais ne ferme pas
161/hard1000. Son énergie garde le degré6.

Un audit borné des neuf témoins nommés29/30/31/32/33/38, avant et après
échange des types (18enregistrements), ne fournit pas de nouveau candidat
dans113/161/164/165 sous les conditions nécessaires hard1000. NS58 et
O59 ont T=5. Ce petit audit d'archives n'est ni un inventaire exhaustif du
dépôt ni une preuve de non-existence.

164/165 imposent seulement y=w. Sous leur quadrique hard1000 et H1,
x=z+u et w=x−zu/x. La compatibilité d'un gabarit aligné ne démontre pas
que leurs optima s'alignent, ni qu'ils existent. Aucun théorème nouveau
d'exclusion de164/165 n'est annoncé dans ce lot.

## Reproduction et erreurs conservées

Exécuter séquentiellement depuis la racine :

    python3 -B experiments/round78_aligned/verify_bridge.py
    python3 -B experiments/round78_aligned/audit_history.py

Les deux CLI acceptent `--output fichier.json` ou `--output dossier` ;
l'audit accepte `--input certificat_principal.json`. Le rejeu global doit
choisir sa propre sortie pour préserver les canoniques gelés. Les empreintes
scientifiques portent uniquement sur les preuves et catalogues stables,
sans dépendre des README/STATE/RESEARCH_QUESTION globaux actualisés par
l'intégration.

Chaque programme a un plafond interne540s, utilise Python standard,
Fraction et des polynômes à coefficients rationnels. Le calcul terminal
est inférieur à une seconde par programme. `verification.json` et
`history_verification.json` sont les sorties canoniques.

Deux erreurs de développement sont archivées : une présomption initiale
erronée z>u (la vérification exacte donne z<u), puis un import manquant
`itertools.product` dans l'audit d'archives. Les scripts et traces initiaux
portent le suffixe `.initial` ; aucun résultat final ne dépend d'eux.
Sept assertions erronées ciblées sont explicitement rejetées par le
contrôle principal ; cela ne prétend pas un audit général de résistance
aux corruptions. Les masses nulles n'apparaissent pas dans D6 mais la
distinction entre masse et égalité déclarée est conservée dans l'énoncé.
