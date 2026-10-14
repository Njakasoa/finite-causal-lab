# Après l'identité scalaire : majorant entier et courbure

## Frontière après le rejeu validation_009

La courbure globale au bord, la tangente exacte, le contrôle du résidu et le majorant effectif de norme C0/q³ sont désormais compilés et audités : 107modules,686déclarations dont57nouvelles. Le théorème final integer_norm_gap_upper porte sur tous les q≥7200 et les véritables minima, sans hypothèses de faisabilité ou de stabilité supposées. La suite ouverte est la stabilité, Taylor, extraction et récupération pour la limite complète, puis le raccord causal et le rattrapage historique. Le plan antérieur ci-dessous est conservé comme historique.

Plan historique ; la construction entière et ses erreurs sont désormais compilées
et auditées par validation_008. La courbure et le majorant de norme restent ouverts. Sources : manuscrit0.2,
experiments/manuscript_stability_20261012/check_stability.py et preuves Lean
existantes. Ne pas réduire la portée de la proposition du manuscrit :
elle fournit le majorant pour tous les q>=7200, pas seulement7mod45.

## Préliminaire scalaire plus précis

Avec mu=q+5/8, s=t-1, vérifier par ring :

    scalarNumerator q t-mu*scalarDenominator t
      = (45/4)s+(-16q+5/4)s^2-(10q+25/4)s^3.

Pour q>=6 et1<=t<=1+1/q, les deux derniers termes sont non positifs.
La borne grossière lambda_q<=mu+2/q suffit à l'argument d'offsets bornés.
Cette borne quantitative n'est pas encore compilée ; lambda_q/q->1 ne
la remplace pas. Garder le scalaire construit et sa stationnarité prouvée.

## Construction entière sur tous les q

Définir a=2q-10 et b=14q+20 en naturels sous q>=7200. Les deux couches
complètes ont M1=1080 et M2=1800 cellules. Mettre c1=a/1080 et c2=b/1800
(divisions naturelles) dans leurs cellules. Le tenseur entier J est sous
referenceTensor q cellule par cellule.

Ses marges par type sont :

    bas : 120c1+100c2 ; hauts : 36c1+120c2.

Les déficits dL=q-(120c1+100c2), dH=q+1-(36c1+120c2) sont naturels.
Les restes R1=a-1080c1 et R2=b-1800c2 vérifient

    R1<1080, R2<1800, n0=R1+R2<2880,
    R1+2R2=30dH, n0-10dH=6dL.

Construire R1 lignes de poids haut1 et R2 lignes de poids haut2. Les
positions hautes consécutives, numérotées de0àR1+2R2-1, sont assignées
aux modes modulo3. Un segment de longueur1ou2 a des modes distincts ;
chaque mode reçoit10dHslots hauts et6dLslots bas. Pour chaque mode,
une bijection finie des slots hauts avec Fin10×FindH et des slots bas avec
Fin6×FindL attribue les étiquettes. Les cas dL=0, dH=0 et n0=0 restent
inclus sans division par zéro. Le tensorOfSchedule naturel compte les
lignes ; démontrer sa masse et ses marges avant de l'ajouter à J.

Obtenir Atilde=J+D, central et équilibré, avec erreur de chaque cellule
et chaque degré de couche <2880, et Atilde_e>=q/(4*1800) sur toutes les
cellules centrales. La vérification Python sur2700résidus est un contrôle
exact fini conservé, pas la formalisation universelle de ce constructeur.
La seule graine97+incrément45 ne prouve pas ce résultat sur tous les q.

## Courbure et bord : route possible à vérifier dans Lean

Pour0<=x,y,z et x^3,y^3,z^3<=32, l'identité déjà utilisée donne

    x^3+y^3+z^3-3xyz
      = (x+y+z)*((x-y)^2+(x-z)^2+(y-z)^2)/2.

Poser K=32^(1/3), prouver K>0,K^3=32 puis x,y,z<=K. Pour S=x^2+xy+y^2,
les bornes S<=3K^2 et S<=2K(x+y) donnent S^2<=192(x+y). Donc

    (x^3-y^3)^2 <=192(x+y)*(x-y)^2.

Sommer les trois paires donne le défaut AM-GM en coordonnées probabilistes
avec constante1/1152. Avec h_e(p*)>=1/32, cela retrouve la constante locale
1/(16*16^2*3^2) du manuscrit, y compris si des coordonnées sont nulles.
Ces calculs sont une route de preuve, pas de nouveaux théorèmes annoncés.

Pour le graphe des couches complètes, toute paire de sommets de modes
distincts possède une complétion centrale ; une troisième étiquette peut
être choisie parmi les bas0ou les hauts6. Deux sommets d'un même mode
ont un chemin de longueur2 via un autre mode. Une borne min/max fournit
(range alpha)^2<=4Q(alpha). La moyenne pondérée nulle impose min<=0<=max,
d'où ||alpha||^2<=4*48*Q, plus fort que le facteur48*47 employé dans le
manuscrit. Démontrer d'abord chaque complétion et chaque extraction d'un
terme non négatif de Q ; ne pas supposer la connexion du support d'un
concurrent arbitraire. Seule la positivité sur toutes les cellules
centrales est utilisée pour ce majorant construit.

## Fermeture du majorant, puis suites proches

Le gradient résiduel exact au profil scalaire dépend des écarts de degrés
de couche. Leurs bornes et t_q-1<=1/q donnent ||g||^2<=4*48*2880^2/(9q^2).
Avec la courbure, compléter le carré et maximiser donne C0/q^3 avec le
C0 explicite du manuscrit. Garder ce majorant préalable indépendant de la
stabilité des minimiseurs. La stabilité, Taylor uniforme, extraction,
récupération vers le candidat D6, CP général et rattrapage causal/historique
restent ensuite à formaliser.

## Réutiliser la construction CP désormais compilée

FiniteAssignment.exists_refined_assignment fournit l'affectation exacte des
étiquettes à partir d'un motif binaire et des comptes de type. BinarySchedule
construit chaque couche pour n'importe quels comptes hauts H_t≤N avec somme
jN (j=1ou2), comptes nuls inclus. IntegerSchedule relie les lignes aux plans
entiers ; CentralIntegerConstruction assemble les deux couches. La clôture CP
D6 et son audit global sont consignés séparément dans cp_construction_review.md
et le nouveau verification.json. Ils ne prouvent pas encore ce majorant.

Pour la réparation uniforme, une alternative au compteur modulo3 consiste à
prendre H=10dH et

    H0_t=R1/3 + (si t.val<R1%3 alors1 sinon0),
    H1_t=H-H0_t.

Sous 3H=R1+2R2, prouver en naturels ΣH0=R1, H0_t≤R1,
H0_t≤H et H1_t≤R2, puis ΣH1=2R2. BinarySchedule construit alors
les deux motifs avec massesR1,R2. Leurs sommes disjointes ont chaque compte
haut H et chaque compte bas n0−H=6dL. Une seule affectation raffinée par
mode utilise les degrés résiduels uniformes dL/dH et préserve les couches.
Il faut étendre le raccord calendrier-plan à des couches dépendant de la
ligne, ou transporter la somme disjointe sur Fin(n0), avant de conclure.
Cette alternative et ses inégalités ne sont pas encore formalisées.

Ne pas remplacer la réparation par la seule construction CP du profilcanonique :
la classe7mod45 et la proximité uniforme cellule par cellule sont des exigences
différentes, et le majorant du manuscrit couvre tous les q≥7200.

## Frontière actuelle après le rejeu complet

exists_uniform_rounded_tensor clôt universellement la construction et ses bornes de proximité et de positivité. Le choix des motifs est réalisé par splitHigh et deux calendriers binaires, puis un raffinement unique par étiquettes. La réparation est un véritable IntegerPlan à couches variables. Le majorant C0/q³, la courbure, le gradient, la stabilité et la suite du raccord restent ouverts. Les mentions de construction non compilée ci-dessus décrivent le plan antérieur conservé. CP D6 est déjà clos.
