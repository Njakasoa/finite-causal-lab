# IC78 — marges indépendantes, plafond entier prouvé et régularité SG77

Statut gelé : dix-huit exclusions uniformes sous contrat, preuve analytique
et certificats rationnels exacts, contre-revue indépendante favorable
PASS en28.907774999010144s. Le relecteur a reconstruit les incidences et
l'énergie primaire à huit catégories sans importer nos modèles ou
exécutables historiques ; couverture664,51plafonds,159pinceaux et275bords
concordent. Sortie : `experiments/round78_review/initial_independent/independent_verification.json`.
Le rejeu autonome global est prêt mais NON EXECUTE ici. Aucune antériorité
externe auditée, nouveauté historique ou formalisation compilée annoncée.
Le résultat ne force pas H0∪H1 pour toutes les154étiquettes. Les potentiels
irrationnels alignés de D6 restent admis.

## Contrat et interfaces

Conserver IG/CP/PB, T=3,k=1 : UN encodeur et UN transducteur communs à toutes
les préparations et politiques adaptatives, action avant observation, label
seulement initial, m états persistants, horloge externe et aucune graine
persistante gratuite. Fixer m,T,r et la classe CP avant la limite. Les
transports ci-dessous sont catégoriels limites, sans optimalité annoncée à
taille finie. Les calculs restent locaux, Python standard/Fraction, un seul
processus de calcul à la fois et plafond 540s par lancement.

Fixer l,r,a0,b0 entiers, s∈{−1,+1}, et

    nA=(l−a0,a0,r−b0,b0),
    nS=(l−a0+s,a0−s,r−b0−s,b0+s),
    c=2l−r>0, h=2r−l>0.

Toutes les huit populations sont positives. Poser
p=1/l,q=1/r,α=a0/l,ρ=b0/r,αS=α−s p,ρS=ρ+s q.
Les coordonnées brutes sont v=(x,y,z,u,w), A=(0,x,y,y+z),S=(0,u,0,w),
avec hard1000 strict x>max(z,u)>0,w>0. H0 est y=0 ; H1 est
y−x+z+u−w=0. La distinction entre préparation, mémoire système et mémoire
de l'expérimentateur reste celle du contrat historique ; aucun transcript
ou aléa persistant n'est donné gratuitement au système.

Le support doux déclaré reste ENTIEREMENT exposé par un même dual lorsque
l'exposition est requise, même si certaines de ses masses sont nulles.
Le rang5 conserve sa compatibilité de profil et son prix libre ζ ; le
rang6 conserve son prix unique. Les exclusions de marges ci-dessous sont
plus fortes : elles ne demandent ni exposition, ni stationnarité et valent
sur les intervalles fermés et les singletons de masses dures.

## 1. Deux exclusions analytiques sans énumération

Les supports16 et17 ont les trois cubes doux001,010,011, donc I=0 et
J+K≥1, et leurs lignes sont respectivement00,01,10 ou seulement01,10.
Les marges cubes donnent

    α+ρS≥1.

Le moment partagé i+n vaut4ρ ; comme I=0 et n≤1−L sur toutes ces lignes,

    4ρ≤1−αS.

Il en résulte3ρ≤s(p+q). Pour s=−1 c'est impossible. Pour s=+1,
multiplier par r donne

    3b0≤r/l+1<3,

où r/l<2 suit de c>0. Ainsi b0<1, contrairement à la population entière
AH1=b0>0. Les supports16(rang6) et17(rang5) sont donc incompatibles avec
le contrat, indépendamment du motif dur, de CP, de θ, des potentiels et
des coûts réduits. Les masses nulles ne modifient pas cet argument.

## 2. Sources linéaires exactes et certificats Farkas

Toutes les formes sont représentées dans l'ordre(1,α,ρ,p,q,θ).
Les douze formes strictement positives sont

    p,q,2q−p,2p−q,
    α,1−α,ρ,1−ρ,α−s p,1−α+s p,ρ+s q,1−ρ−s q.

Les colonnes de marges et les cibles sont celles d'IC76 :

    couche1 cube(i,j,k)=(1,0,i,j,0,k), ligne(n,L)=(0,1,n,0,L,0),
    b1=(2,1,4α,2ρ,ρS,2αS),
    couche2 cube(i,j,k)=(1,0,j,k,0,i), ligne(n,L)=(0,1,0,0,L,n),
    b2=(2,1,2α,2ρS,αS,4ρ).

Chaque support doux indépendant fixe ses masses comme formes affines et,
en rang5, une équation de compatibilité dont les deux signes sont ajoutés.
Les sept colonnes dures sont100,010,001,011 puis la paire(εh,Lh),
(εh+1,Lh) et le singleton SP51. Ancrerθ à cube011 donne

    massesH=baseH+θ(1,−1,−1,1,1,−1,0).

Toutes les masses sont NON NÉGATIVES ; aucun zéro n'est supprimé. Le
système de formes source est donc entièrement linéaire, sans grille de
potentiels ni sélection d'un prix ζ.

Un certificat direct est une combinaison à coefficients rationnels
non négatifs donnant une constante≤0 avec au moins une forme strictement
positive de poids non nul. Les163certificats archivés ont tous été
substitués exactement dans leurs formes source. L'absence d'un certificat
dans le solveur de découverte n'est aucune assertion d'existence.

## 3. Plafond entier uniforme puis contrôle CP exhaustif

Pour51obligations supplémentaires, une combinaison non négative de formes
source vaut exactement

    K(p+q)−1, K>0 rationnel.                              (IC78.1)

Toutes les formes source sont alors utilisées seulement comme≥0 ; les
compatibilités sont des égalités. Ainsi p+q≥1/K. D'autre part c,h>0 donnent
p<2q et q<2p. Donc

    p+q<3p, p+q<3q,
    l<3K, r<3K,
    3≤l,r≤ceil(3K)−1.                                  (IC78.2)

Le plafond est une conséquence analytique uniforme des marges. Enumérer
TOUS les entiers sous CE plafond est donc exhaustif sur l'obligation,
contrairement à une recherche bornée arbitrairement. Les candidats sont
filtrés par huit populations positives, c,h>0, compatibilité douce, toutes
les masses douces≥0, puis intervalle dur fermé NON VIDE. Les endpoints et
singletons sont conservés. Enfin on impose les conditions nécessaires CP

    2cQ≡2r+3a0−s (mod3l),
    cQ≡r+3b0+s (mod3r).                                (IC78.3)

Chaque congruence aQ≡b modm demande gcd(a,m)|b ; après division on trouve
un résidu par inverse modulaire. Les deux résidus sont compatibles
exactement lorsque leur différence est divisible par le pgcd des modules
réduits. L'échec de ce CRT suffit à exclure le profil ; aucune suffisance
globale de CP n'est nécessaire aux exclusions. Les graines et degrés des
profils restants sont conservés comme diagnostics, sans optimum annoncé.

L'énumération des51obligations prouvées donne26sans profil CP marginal et
25avec une liste finie de profils CP marginaux. Les450obligations sans
plafond trouvé restent ouvertes par cette méthode. Les7premiers plafonds
supérieurs au seuil d'exécution24 sont conservés dans la sortie initiale :
les obligations63/64/71 ont ensuite K=6, max(l,r)≤17 ; les quatre autres
gardent les plafonds25ou27, tous réellement énumérés. Aucun échec de
découverte d'un K plus petit n'est présenté comme optimalité du plafond.

La conjonction des certificats directs et de cette énumération ferme,
dans toutes leurs phases SC51 physiques et les deux signes, les9étiquettes

    16,17,34,39,40,45,46,69,70.

Ce sont4supports de rang6 et5de rang5. L'inventaire IC76 excluait déjà
0,14,15,29 ; ces quatre exclusions historiques sont distinctes. Il reste
donc145des154étiquettes par le seul résultat présent, avant toute nouvelle
vérification de stationnarité des profils finis restants.

## 4. Portée de SG77 et fermeture des listes CP finies

SG77 donne Mhat(θ)>0 pour chaque transport canonique CP admissible, sur
l'intervalle fermé entier et les singletons. On peut donc utiliser
v(θ)=Mhat(θ)⁻¹B sans retirer une frontière. Si toutes les sept colonnes
dures déclarées restent tendues, même à masse nulle, leur circuit impose
v'Dv=0 aux endpoints aussi. Si seules les colonnes de masse positive
étaient tendues au bord, cette égalité ne serait pas automatiquement
importée ; c'est un autre contrat.

Les25listes finies restantes ont été étudiées exactement sur TOUT leur
intervalle θ : points de bord rationnels, singletons, puis unique éventuelle
racine intérieure du polynôme critique de degré≤6. Le total est159pinceaux.

Pour chaque pinceau les CINQ mineurs principaux sont calculés exactement
aux deux extrémités distinctes, ou au seul point d'un singleton. Ils sont
strictement positifs. Puisque Mhat est affine, la convexité du cône PD donne
aussi la positivité sur tout l'intervalle fermé, indépendamment de la seule
référence à SG77. Ces275matrices de bord donnent275listes de cinq mineurs.

Tous les275points de bord rationnels échouent le circuit déclaré v'Dv=0.
Les43pinceaux à intervalle singleton sont donc complètement exclus, sans
les supprimer comme dégénérés. Pour les116autres, la reconstruction par
adjugée vérifie exactement

    Mhat(θ)num(θ)=detMhat(θ)B,
    Pcrit(θ)=−num(θ)'Dnum(θ).

Les degrés sont≤4 pour le déterminant et chaque numérateur de potentiel,
≤6 pour Pcrit. La stricte convexité de B'Mhat⁻¹B sur la branche x>0 donne
au plus une racine critique intérieure ; le cas plat impose x=0 par la
composante y de Dv, donc ne donne aucun potentiel admissible. Les comptages
de Sturm sont calculés exactement sur les intervalles rationnels fermés,
après séparation d'éventuelles racines de bord (aucune ici, par le contrôle
direct précédent).

Parmi ces116pinceaux,61n'ont aucune racine intérieure et55en ont une. Les
signes des numérateurs de Cramer sont certifiés à la racine isolée, par
arithmétique d'intervalles rationnels et/ou PGCD polynomial :50racines
violent x−z>0, les5autres violent w>0. Aucune des55racines n'atteint donc
l'étape de validation des deux duals. Ce sont des conditions NECESSAIRES
du contrat strict ; aucun potentiel stationnaire hors branche n'est
annoncé comme point-selle causal.

Le prix libre ζ de rang5 demeure celui du support entièrement exposé. Les
bornes `threshold_rows` sont conservées dans les contrôles de signes, sans
choix ζ=0 ni retrait des colonnes de masse nulle. Les échecs de branche
surviennent avant ces contrôles ; l'exclusion n'en dépend donc pas.

Les25obligations finies sont ainsi toutes exclues. Avec les163Farkas et
les26listes CP vides, cela exclut214des664obligations normalisées. La
fermeture d'une étiquette exige que TOUTES ses phases SC51 et les deux
signes figurent parmi ces214obligations ; la liste obtenue est exactement

    16,17,18,19,33,34,39,40,45,46,69,70,71,73,83,149,150,151.

Ce sont11supports de rang6 et7de rang5 ; il reste136des154étiquettes,
avec450obligations sans plafond trouvé. Les9exclusions de la section3 sont
incluses dans ces18, et les2preuves analytiques16/17 sont incluses dans
les9. Aucun transfert par simple inclusion de supports, ni réutilisation
d'une égalité de circuit perdue, n'est employé.

## 5. Echecs et interfaces reproductibles

La première tentative Fourier–Motzkin globale a été interrompue par
l'auteur au passage de85, pour remplacer un mécanisme lent par des
multiplicateurs exacts ; aucun résultat non sérialisé n'est utilisé.
Le diagnostic ciblé `margin_targeted.json` conserve les certificats27/28.
Ces cartes sont exclues pour hard00 et hard10,t>1 par certaines identités,
mais d'autres phases restent possibles. Un premier message avait annoncé
une fermeture entière par lecture erronée d'un affichage limité aux
contradictions ; le périmètre a été corrigé immédiatement avant tout
énoncé ou intégration. Ces deux cartes ne figurent PAS dans les9exclues.

Commandes réellement exécutées, depuis la racine, chaque calcul<540s :

    python3 -B -m experiments.round78_independent.discover_margin_certificates --output experiments/round78_independent/margin_certificates.json
    python3 -B -m experiments.round78_independent.finite_profile_reduction --output experiments/round78_independent/finite_profile_reduction.json --max-enumerated-bound 24
    python3 -B -m experiments.round78_independent.tighten_finite_bounds --output experiments/round78_independent/tightened_profile_reduction.json
    python3 -B -m experiments.round78_independent.check_finite_stationarity --output experiments/round78_independent/finite_stationarity.json

Les quatre interfaces acceptent un fichier ou dossier et y dirigent leurs
écritures. Les journaux `.jsonl` conservent chaque obligation terminée en
cas d'interruption ; une collision de journal existant est rejetée.
Les sorties portent des SHA256 des entrées et sources utilisées.
Le solveur exact historique n'est qu'un outil de DECOUVERTE : les
identités de certificats sont contrôlables par une reconstruction séparée
des incidences, sans exécuter ce solveur.

Le rejeu autonome complet est

    python3 -B -m experiments.round78_independent.reproduce --output FILE_OR_DIRECTORY

Il exécute les quatre étapes séquentiellement sous une seule alarme540s,
compare les champs scientifiques et les records aux quatre sorties
canoniques, puis produit `reproduction_verification.json`. Les SHA des
sources et entrées sont contrôlés séparément ; les seuls champs omis de
la comparaison scientifique sont durée, SHA d'une entrée régénérée et SHA
du code lorsqu'il est déjà contrôlé par le manifeste. Les sorties initiales
et échecs restent présents. Le rejeu est prêt mais NON EXECUTE ici ; la
racine lancera son unique exécution dans la validation globale finale,
après la contre-revue indépendante favorable déjà reçue. Aucun nouveau
calcul mathématique n'a été lancé après ce verdict.
