# MM77 — les circuits mixtes restants avec w<X

Statut : preuve analytique accompagnée de trois certificats rationnels, rejeux locaux et reconstructions indépendantes favorables ; 75 mutations rejetées. Paquet gelé sur accord explicite de la racine après stabilisation de la feuille revue. Aucune formalisation compilée et aucune nouveauté externe revendiquée.

## Contrat et portée du lemme recherché

Conserver IG/CP/PB : encodeur et transducteur communs à toutes les préparations et politiques adaptatives, action avant observation, label initial seul, m états persistants, horloge externe, aucune graine persistante gratuite. Fixer m,T=3,r et la classe CP avant la limite IG. Un transport limite n'est pas présenté comme un noyau optimal à taille finie.

Les huit populations entières sont strictement positives, c=2l−r>0 et h=2r−l>0. Le support hard1000 est strict et possède exactement une paire dure utilisable. Les sept colonnes de la carte douce sont tendues pour un même dual. Les deux duals complets sont admissibles. Toutes les masses peuvent s'annuler et les matrices énergétiques peuvent être singulières. Aucune égalité n'est transmise à un sous-support dont une colonne cesserait d'être tendue.

Le lemme global hypothétique « w<X force H0∪H1 » n'est pas démontré ici. Le résultat visé est l'exclusion des treize obligations encore ouvertes des huit cartes mixtes hors alignement de la frontière76. Les branches indépendantes sans circuit et les populations absentes ne sont pas couvertes. Une fermeture de ces huit cartes complèterait uniquement la réduction des circuits mixtes déjà traités aux jalons précédents.

Poser α=a0/l,ρ=b0/r,p=1/l,q=1/r,s=±1,αS=α−sp,ρS=ρ+sq et a=z/X,b=u/X,t=w/X. Les contrastes a,b sont deux variables indépendantes dans(0,1).

| Cartes | Contexte(eh,lh,order) | Fibre(J,K) | Paire(e,L) | t | y/X | Angles hors diagonale |
|---|---|---|---|---|---|---|
|48,49|(0,0,0)|(0,1)|(1,1)|a+b−ab|−ab|carré entier|
|51|(0,0,0)|(0,1)|(0,1)|b(1−a)|−ab|a<b|
|109,110|(0,1,−1)|(1,0)|(0,1)|1−b(1−a)|1−b|a<b|
|111,112|(0,1,−1)|(1,0)|(1,0)|1−a(1−b)|1−a|a<b|
|162|(1,0,−1)|(1,1)|(0,1)|b(1−a)|1−ab|a<b|

Ainsi 0<t<1 partout dans les domaines ouverts. Les signes nouveaux sont 48±,49+,51+,109−,110±,111±,112±,162±. Les signes déjà exclus marginalement ou aux jalons antérieurs ne sont pas recomptés.

## Épreuve de la relaxation continue

Le pilote conserve le polytope exact des marges et les bornes des huit populations, mais relâche l'intégralité et la congruence CP. Il prend jusqu'à cinq profils rationnels stricts par obligation et au plus seize départs angulaires. Les 460 départs Newton ont fourni trois zéros flottants distincts, tous sur 51+, en 12,101 s. Aucun ne satisfait tous les tests numériques nécessaires. L'un respecte a<b ; les quatre numérateurs de masses cube011 dure, ligne00 dure, cube101 douce et ligne01 douce sont toutefois négatifs. Les deux autres ont en outre le mauvais ordre angulaire. Ce pilote est borné et n'établit aucune absence uniforme.

Le zéro intérieur du pilote72 avait lui aussi a>b sur51+ ; son existence n'est donc pas un contre-exemple au contrat des duals complets. PB ne donne pas ici une contrainte supplémentaire indépendante : la décomposition exacte75 en fait déjà une conséquence de la stationnarité complète, des masses admissibles et des coûts réduits admissibles.

Un contrôle rationnel local certifie chacun des trois zéros du jalon 77 dans une boîte explicite par contraction de Banach, puis vérifie B>0,A>0 et une borne supérieure strictement négative du numérateur hard cube011 sur toute la boîte. Les trois découvertes sont ainsi rejetées exactement, en 0,642 s. Ce contrôle n'énumère pas tous les zéros de la relaxation. L'inversion du jacobien central n'y sert qu'à certifier ces racines locales ; aucune matrice énergétique ni branche singulière n'est retirée de la preuve uniforme.

## Duals complets, contenu du transport et diagonales

L'audit gelé 76 `final_auxiliary/exposure_other/exposure_verification.json` reconstruit 36 domaines et 252 coûts manquants : 246 stricts et 6 zéros diagonaux. Dans chaque couche, les quatorze incidences et les sept tendues ont le même rang 6. Les coûts manquants sont donc invariants aux prix libres du dual. Sur les six cartes triangulaires, l'ordre b<a entraîne un coût réduit manquant strictement négatif ; il est impossible pour tout choix des prix admissible sur les sept colonnes.

Hors diagonale, la stricte positivité des coûts manquants et la complémentarité imposent le contenu du vrai transport stationnaire dans les sept cellules de la carte. L'existence d'un autre transport optimal ayant ce support ne suffirait pas ; c'est bien ce contenu effectif qui est utilisé dans MX72.

48/49 n'ajoutent aucune colonne sur a=b. Sur les autres cartes, une ligne douce peut devenir tendue : 51 ajoute ligne10 et forme l'union 59 ; 109/110 ajoutent ligne10 et forment 116/117 ; 111/112 ajoutent ligne11 et forment 116/117 ; 162 ajoute ligne10 et forme 167. Les huit colonnes de chaque union sont explicitement tendues pour le même dual. DL65 exclut chacune de ces doubles liaisons sous le même contrat, masses nulles et singularités comprises. La masse ajoutée n'est pas arbitrairement fixée à zéro. Ceci raccorde toute la diagonale à la preuve hors diagonale.

## Argument commun par masses et gradients

MX72 reconstruit les masses sans inverser la matrice énergétique. Écrire A=V·M0V,B=C·V>0 et

    Ga=2B_aA−BA_a, Gb=2B_bA−BA_b,
    H=3(p+q)(2q−p)>0, Js=3(p+q)(2p−q)>0.

Les deux ancres ont θ=Nh/(HB),φ=Ns/(aJsB), et les quatorze numérateurs de masses sont N_i=D·base_i+k_iN avec D=HB ou aJsB. Le mineur des normales utilisé pour résoudre Nh,Ns vaut±1 : aucune branche singulière n'est supprimée. La multiplication retour est

    2(Res−Nh·nh+Ns·ns)=(−aGa−bGb,0,Ga,Gb,0).

Tout candidat impose Ga=Gb=0 et N_i≥0. Les éventuelles sources d'échelle sont−(A−6(p+q)B) et−(A−6(p+q)tB), elles aussi non positives sur un candidat.

Sur chaque cellule de profils, le certificat écrit explicitement

    P=R+cGa+dGb,

avec c,d rationnels et R opposé d'un numérateur nécessaire non négatif, ou R égal à un gradient signé. À une stationnarité physique, P≤0. La vérification démontre P>0 sur toute la partie physique de la cellule. Le choix de masse ou de gradient peut varier entre cellules ; il ne prouve pas automatiquement qu'un gradient a un signe strict sur une carte entière.

L'histogramme exact des 190 cellules est 23 Gb directs, 23 masses directes et 144 masses combinées aux gradients. Aucune source d'échelle n'est finalement requise. Les 144 combinaisons emploient 51 fois hard cube001, 4 fois hard cube011, 2 fois hard ligne00, 42 fois hard ligne11, 1 fois soft cube010, 17 fois soft cube111, 8 fois soft ligne11 et 19 fois soft ligne21. Les masses directes sont 2 fois hard cube100, 5 fois hard ligne00 et 16 fois soft cube111. Les 23 Gb directs se répartissent 18 sur 162− et 5 sur 162+ ; les autres cellules de 162− emploient 15 combinaisons de soft cube111, celles de 162+ 16 masses soft cube111 directes et 2 combinaisons.

Quelques cas ont même un témoin identique sur tout leur polytope de profils : 49+ utilise −N(hard ligne00)+(1/8)Ga ; 51+ utilise −N(hard ligne00) ; 110− utilise −N(hard cube001)+(1/2)Ga+Gb ; 112− utilise −N(hard cube001)+(1/2)Ga+(1/2)Gb. Leur stricte positivité est vérifiée sur chacune des cellules couvrantes. Les autres témoins restent explicitement donnés cellule par cellule ; aucune identité unique pour toute la famille n'est supposée.

Le polytope fermé des profils contient

    s=+1 : 2p≤α≤1−p, q≤ρ≤1−2q,
    s=−1 : p≤α≤1−2p, 2q≤ρ≤1−q,
    p,q,2q−p,2p−q≥0,

ainsi que toutes les inégalités projetées de marges. Pour une couche base_i+k_iθ, elles sont base_i≥0 lorsque k_i=0, et−k_jbase_i+k_ibase_j≥0 pour chaque k_i>0,k_j<0. Elles expriment exactement qu'un intervalle de masse libre n'est pas vide. La couverture rationnelle est une triangulation complète de ce polytope ; aucune grille de profils n'est substituée aux quantificateurs continus.

48/49 utilisent le carré a,b. Les six autres cartes utilisent a=uv,b=v avec u,v∈(0,1), dont l'inverse est u=a/b,v=b pour0<a<b<1. Les gradients originaux sont combinés avant substitution ; on ne les remplace pas par des dérivées dans les nouvelles coordonnées. La frontière u=1 est la diagonale traitée par DL65.

Chaque P est exprimé exactement en base Bernstein sur le simplexe de profils et le carré angulaire. Les coefficients sont non négatifs. Toute face barycentrique sans coefficient positif est entièrement contenue dans p=0,q=0,2q−p=0 ou2p−q=0 ; ces faces sont interdites par p,q,c,h>0. Les facteurs de base angulaire sont strictement positifs dans le carré ouvert. Il en résulte P>0 sur toute partie physique de chaque simplexe, y compris les frontières où des masses s'annulent. L'inversion rationnelle vers la base des puissances est contrôlée, ainsi que chaque coefficient explicite.

## Sous-lots et reproduction

Les sous-lots sont g48=(48,49,51), g109=(109..112), g162=(162), soit 4,7,2 signes. Les chemins canoniques sont `certificate_g48.json`, `certificate_g109.json`, `certificate_g162.json`, avec leurs sorties `verification_g*.json`. Les trois sont produits et vérifiés localement :

| Sous-lot | Simplexes | Positions | Coefficients positifs | Faces exclues |
|---|---:|---:|---:|---:|
|g48|32|156750|126014|62|
|g109|102|673200|517171|200|
|g162|56|343200|312600|80|
|Total|190|1173150|955785|342|

Les 30 cellules de 48/49 utilisent le carré a,b. Les 160 autres utilisent a=uv,b=v et le raccord diagonal indiqué. Les sorties canoniques sont des copies byte pour byte des sorties temporaires des rejeux validés, qui passent en 7,005 s, 57,178 s et 34,576 s. Les 14 appels scientifiques propres totalisent 549,889 s, avec maximum 182,444 s ; ils sont tous séquentiels et sous 540 s chacun. Les résumés et histogrammes sont conservés dans `execution_summary.json` et ne constituent pas une validation indépendante supplémentaire.

    python3 -B -m experiments.round77_construct.curate --group g48 --output experiments/round77_construct/certificate_g48.json
    python3 -B -m experiments.round77_construct.check --certificate experiments/round77_construct/certificate_g48.json --output /tmp/mm77_g48_replay.json

Le vérificateur écrit uniquement le chemin--output. Il reconstruit le modèle scalaire72 indépendamment du modèle matriciel74 de découverte et réutilise en lecture seule les primitives de domaines/conversion75. Les listes d'obligations, contextes, circuits, domaines complets, ordre angulaire, unions diagonales et transformations autorisées sont imposés. Cette réutilisation historique n'est pas présentée comme une troisième implémentation indépendante.

Les recherches de multiplicateurs sont bornées à[−10000,10000]². Chaque échec archivé ne concerne que l'ansatz de coefficients choisi et ne produit aucun contre-exemple physique. La stricte positivité vérifiée, les modèles, les domaines, le raccord diagonal et la revue sont requis avant d'intégrer une exclusion. La borne universelle32, le degré maximal établi6 et la question globale restent inchangés.
