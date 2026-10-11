# Contrelecture documentaire MO74 — cartes144/145

Avis : favorable sur la logique analytique, les quantificateurs, la couverture
annoncée et le traitement des frontières. Aucun défaut mathématique concret
n'est identifié dans les textes lus. La vérification arithmétique indépendante
des329670 positions de coefficients reste confiée à mixed74_review ; elle
n'est ni rejouée ni remplacée par cette contrelecture. Aucun gel décidé ici.

Lecture ciblée le12octobre2026 : experiments/round74_construct/
mass_obstruction.md, model.py, check.py et les métadonnées de certificate.json ;
preuves MX72 et DL65 relues pour leurs hypothèses. Les listes courtes de
marges, cellules, multiplicateurs et contraintes de faces ont été consultées.
Aucun scan, nouveau profil, appel de service ou calcul de coefficients lancé.

## 1. Même contrat et même couplage stationnaire

Le contrat IG/CP/PB est conservé : T=3, huit populations entières strictement
positives, c=2l−r>0,h=2r−l>0, hard1000 strict, exactement une paire dure
utilisable, et sept colonnes douces tendues pour le même dual. Encodeur et
transducteur communs à toutes les préparations/politiques, action avant
observation, label initial seul, mémoire persistante m, horloge externe et
aucune graine persistante gratuite restent explicites.

La reconstruction doit porter sur le transport stationnaire du point-selle
supposé, pas seulement sur l'existence d'un autre transport optimal ayant
les mêmes sept colonnes. mass_obstruction.md formule cette condition et
renvoie au raccord MX72. Les masses nulles restent autorisées et les deux
angles a=z/X,b=u/X ne sont pas identifiés. Les données144/145 utilisent
(eh,lh,order)=(0,1,+1),(J,K,ε,L)=(1,0,0,0), d'où

    t=1+ab, y/X=1, V=(1,1,a,b,1+ab).

Pour0<a,b<1, l'ordre t>1 est strict ; aucune collision t=1 n'est perdue
à l'intérieur du contrat. Le carré angulaire entier est admissible pour les
égalités de ces cartes ; aucune contrainte a≤b ou b≤a n'est ajoutée.

## 2. Dénominateur strictement positif et masse retenue

Les hypothèses physiques donnent p,q>0,p+q>0 et2p−q>0.
MX72.3 donne B>0 sans utiliser d'inverse énergétique et sans supposer les
masses strictement positives. Ce résultat s'applique aux deux signes.
Sur144/145, y/X=1 permet aussi de voir directement

    B=c0+c1+a*c2+b*c3+(1+ab)*c4.

Pour s+, c0≥16pq/3 et c1=−2pq donnent c0+c1≥10pq/3>0.
Pour s−, c0≥10pq/3 et c1=2pq donnent c0+c1>0.
Les c2,c3,c4 sont strictement positifs sous les huit populations positives.
Donc, pour les trois branches certifiées,

    Dsoft=a*3(p+q)(2p−q)*B>0.

Il n'est pas nécessaire que B soit positif sur toute la relaxation fermée,
notamment lorsque p=q=0 : le signe du dénominateur est utilisé uniquement
au candidat physique. Le certificat polynomial n'effectue aucune division
sur ces faces relâchées.

Les deux cartes ont les lignes douces00,01,10. La marge SL0 implique
m00+m10=1−αs. L'ancre φ est précisément m10, donc

    m00=(1−αs)−φ,
    φ=Ns/Dsoft,
    N00=Dsoft*(1−αs)−Ns.

Il s'agit bien du numérateur de la masse douce ligne00, avec le signe
correct. La positivité faible m00≥0 suffit à N00≥0. La frontière m00=0
n'est pas retirée.

## 3. Nécessité de Ga=Gb=0 et signe du séparateur

Les changements des deux paramètres libres appliqués à V valent
H*nh et−a*Js*ns, comme dans MX72. Les deux normales sont orthogonales
à V et aux deux tangentes angulaires. Les variations de masses n'affectent
donc pas A et les deux équations tangentielles, même si une masse est nulle.
La relation radiale XA=3(p+q)B, avec X,B>0, donne A>0 au physique.
Aucun déterminant de la matrice énergétique n'est utilisé.

La stationnarité complète du point-selle supposé implique alors

    Ga=2B_a*A−B*A_a=0, Gb=2B_b*A−B*A_b=0.

Cette implication part de la stationnarité du potentiel pour le couplage
fixé du point-selle. Elle n'exige pas que le même transport reste optimal
après toute variation des angles, et n'exige pas la positivité de chaque
masse. Le modèle local contrôle la multiplication retour MX72.5.

Le séparateur écrit dans la preuve et construit par check.py est bien
P=−N00+cGa+dGb. Les multiplicateurs peuvent avoir n'importe quel signe,
puisque les deux égalités sont nulles. Ici leurs listes sont entières pour
144− et nulles pour144+/145+. Au stationnaire,

    P=−N00≤0.

Une preuve P>0 au physique suffit donc à la contradiction. Les signes du
séparateur ne sont pas inversés. Pour144+/145+, le résultat est même
N00<0 dans tout le domaine physique, indépendamment des deux gradients.

## 4. Relaxation des populations et projection exacte des marges

projected_rows(data) retient les huit inégalités physiques suivantes :

    p,q≥0,2p−q≥0,2q−p≥0 ;
    s+ : 2p≤α≤1−p, q≤ρ≤1−2q ;
    s− : p≤α≤1−2p,2q≤ρ≤1−q.

Elles proviennent directement des huit populations entières positives et
du décalage signé d'une unité. Les inégalités strictes de p,q et des deux
pentes sont seulement relâchées en faibles pour former le domaine fermé.
Tous les profils physiques y sont contenus ; aucune borne supérieure de
l ou r et aucune approximation de CP n'interviennent. Les congruences CP
ne sont pas nécessaires à cette exclusion puisqu'elle vaut sur un
sur-domaine qui contient aussi des profils non CP.

Les contraintes supplémentaires sont les projections des deux familles
base_i+k_i*τ≥0. Pour k_i=0, elles imposent base_i≥0. Pour k_i>0 et k_j<0,
la comparaison des deux bornes de τ donne

    −k_j*base_i+k_i*base_j≥0.

Le signe est correct. Il y a une direction positive et une direction
négative dans chacun des deux noyaux ; ces comparaisons décrivent donc
exactement la non-vacuité des intervalles de masses de chaque couche.
La RREF douce a rang6, sur7 colonnes, et vérifie toutes les identités de
marges ; aucune condition résiduelle non écrite n'est présumée satisfaite.

Les bornes de populations impliquent0≤α,ρ≤1 et0≤p,q≤1/3. Le domaine est
ainsi borné et ne possède aucune direction de récession oubliée. Cette
couverture concerne des profils continus relâchés, pas une grille finie de
populations.

## 5. Sommets et couverture par pulling

Le contrôleur énumère toutes les intersections de quatre hyperplans
indépendants parmi les inégalités, puis conserve exactement les points
satisfaisant toutes les inégalités. Dans un polytope borné de dimension4,
chaque sommet possède quatre contraintes actives indépendantes ; cette
procédure contient donc tous les sommets. La dimension affine4 est vérifiée
explicitement pour chaque domaine.

Une facette d'un H-polytope à intérieur non vide est contenue dans au moins
un hyperplan définissant une de ses inégalités. Le recensement des ensembles
de sommets de dimension3 où une inégalité s'annule retrouve donc toutes
les facettes, y compris lorsque certaines inégalités sont redondantes.

L'algorithme récursif prend comme apex le sommet de plus petit indice et
cone vers les facettes qui ne le contiennent pas. L'intersection d'une face
avec les facettes du polytope fournit ses propres facettes. Le même ordre
global des sommets est conservé dans la récurrence ; cela donne la
triangulation pulling habituelle, de couverture complète. Le code exige
à chaque niveau que les cellules aient dim+1 sommets et le rang affine
attendu. Il compare ensuite toutes les cellules et tous les sommets au
certificat. Cette logique justifie une couverture, indépendamment d'une
recherche bornée de profils.

Les métadonnées concordent sur27 cellules pour144−,28 pour144+,35 pour145+,
soit90. Elles décrivent respectivement17,18,19 sommets et les listes de
facettes du domaine. Cette lecture documentaire ne recalcule pas leurs
coordonnées ni leurs90 expansions.

## 6. Bernstein et stricteté, masses nulles comprises

Le certificat utilise le degré7 en coordonnées barycentriques de profil,
puis les degrés angulaires(3,3) pour144− et(2,2) pour144+/145+.
check.py contrôle que ces degrés dominent les monômes du polynôme exact.
Sa conversion directe utilise les rapports de factorielles décroissantes
pour le simplexe et les rapports binomiaux pour les deux angles. Sa
conversion inverse développe séparément la base barycentrique et les
bases angulaires ; elle est comparée à la base de puissance entière,
avant toute conclusion de signe.

Pour a,b dans le carré ouvert, chaque facteur de Bernstein angulaire est
strictement positif, y compris lorsque a=b. Si le profil appartient à la
face minimale F du simplexe, une base barycentrique est strictement positive
si et seulement si son support d'indices est contenu dans F. Il suffit donc
qu'un coefficient positif ait son support contenu dans F.

strict_zero_faces énumère les31 faces barycentriques non vides. Une face
sans aucun tel coefficient positif n'est rejetée que si une même forme
p,q,2q−p ou2p−q s'annule à tous ses sommets. Comme ces formes sont affines,
elle s'annule sur la face entière ; cette face ne contient aucun profil
physique du contrat strict. On ne rejette pas une face seulement parce
que ses sommets individuellement violent des contraintes différentes.

Les contraintes physiques testées sont bien :

    2q−p=c/(lr)>0,2p−q=h/(lr)>0.

Cette preuve inclut toutes les faces où une ou plusieurs masses de
cellules s'annulent, sauf si une des quatre conditions physiques strictes
ci-dessus s'annule aussi. Aucun zéro de masse n'est utilisé à tort pour
conclure la stricte positivité.

Les métadonnées annoncent329670 positions,310915 coefficients positifs et
79 faces nulles physiquement exclues. Le contrôle arithmétique indépendant
de ces nombres, des empreintes et des expansions reste séparé.

## 7. Raccord dual144/145 sur a=b

Les deux cartes ont la paire douce00/L0 et l'autre ligne douce01.
Elles n'ont pas le mécanisme de double paire des paires10/L0 ou01/L1.
On peut le vérifier sans hypothèse a≠b. Dans les unités X², y/X=1,
la pente de marque vaut β=a²+4a. Les coûts réduits des trois lignes
absentes sont exactement

    line20 : 2a²,
    line11 : 2ab,
    line21 : 2a(a+2b).

Ils sont strictement positifs pour tous0<a,b<1, donc aussi sur a=b.
Aucune huitième masse douce n'apparaît sur cette diagonale et aucun recours
à DL65 n'est nécessaire pour144/145.

Pour les cubes, l'ordre0<1<t<1+t est strict puisque t=1+ab.
La fibre(1,0) est la seule où les deux marques sont tendues. La différence
croisée des coins vaut

    2(t−a)=2(1−a+ab)>0.

Le quatrième coin du triangle a donc un coût réduit strictement positif.
Aux coins non fibres du triangle, l'autre marque a un coût réduit strict
par les écarts1,ab,t, tous positifs. Cela justifie le contenu dans les
quatre cellules cube de chacune des cartes, sur a=b également.

## 8. Conclusion et obligations préservées

Sous réserve du contrôle arithmétique indépendant déjà engagé, la preuve
MO74 exclut144−,144+,145+ de manière uniforme sous le contrat. Avec
MG74 qui exclut145− par les marges, les deux étiquettes144 et145 sont
fermées pour les deux signes. Cela ne ferme aucune autre étiquette et
ne constitue ni la couverture H0∪H1, ni une classification des optima.

Le certificat final est une preuve de signes et d'identités sur tout le
domaine, même si sa découverte a utilisé des multiplicateurs dans une
boîte bornée. Un échec de cette recherche de multiplicateurs n'aurait pas
prouvé l'impossibilité générale d'un certificat ; les essais infructueux
restent distincts du certificat trouvé.

Borne32, degré maximal certifié6,158 supports sans circuit, populations
absentes et raccord global restent dans leur statut antérieur. Aucun audit
primaire externe nouveau, aucune priorité historique, aucune percée majeure
externe ou formalisation compilée n'est établi par cette contrelecture.

Le manifeste de mon sous-lot peut être préparé avec les fichiers MG74,
son certificat et son vérificateur direct, le témoin48−, les notes de
provenance/échecs et la présente revue. Il reste candidat et ne sera gelé
qu'après instruction explicite de la racine et revue finale favorable.
