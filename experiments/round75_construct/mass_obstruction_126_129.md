# MM75 — quatre cartes dures01, fibre douce10

Statut : preuve analytique et certificat rationnel explicite vérifié ; reconstructions locale et indépendante, audit des diagonales et contre-revue75 favorables. Paquet gelé sur instruction explicite de la racine. Aucune formalisation compilée, nouveauté historique ou percée majeure externe revendiquée.

## Contrat

Conserver IG/CP/PB : encodeur et transducteur communs à toutes les préparations et politiques adaptatives, action avant observation, label initial seul, m états persistants, horloge externe, aucune graine persistante gratuite. Fixer m,T=3,r et la classeCP avant la limiteIG. Aucun transport limite n’est présenté comme noyau optimal à taille finie.

Les huit populations entières sont strictement positives, c=2l−r>0,h=2r−l>0. Le supporthard1000 est strict avec exactement une paire dure utilisable. Les sept colonnes de la carte douce sont tendues pour un même dual. Les masses nulles et matrices énergétiques singulières restent admises ; aucune égalité n’est transmise à un sous-support dont les colonnes cessent d’être tendues.

## Structure commune et contenu du support

Noter α=a0/l,ρ=b0/r,p=1/l,q=1/r,s=±1,αS=α−sp,ρS=ρ+sq, et a=z/X,b=u/X. Les contrastes sont indépendants et0<a,b<1. Les quatre cartes ont le contexte dure(eh,lh,order)=(0,1,−1), la fibre douce(J,K)=(1,0), et l’ordre physique b≤a.

|Cartes|Paire douce(e,L)|t=w/X|y/X|
|---|---|---|---|
|126,127|(1,0)|1−a(1−b)|1−a|
|128,129|(0,1)|1−b(1−a)|1−b|

Donc0<t<1. Hors a=b, MX72 impose strictement les coûts réduits de toutes les colonnes hors des sept cellules : le transport stationnaire est contenu dans le support à sept. Sur a=b,126/127 peuvent ajouter ligne01,128/129 ligne20. L’union à huit colonnes est116 pour126/128 et117 pour127/129 ; ces deux doubles liaisons sont exclues parDL65 sous le même contrat. Les masses de ces colonnes supplémentaires ne sont pas mises à zéro sans argument. On applique donc les certificats à a>b, etDL65 à la diagonale entière.

## Contradiction de stationnarité et de masse

Le modèleMX72 reconstruit quatorze numérateurs de masses N_i, avec dénominateursH B oua Js B strictement positifs, et les deux gradients nécessaires

    Ga=2B_a A−B A_a=0,
    Gb=2B_b A−B A_b=0.

Le contenu de cette reconstruction reste valide aux matrices énergétiques singulières et aux masses nulles. Chaque candidat physique doit satisfaire N_i≥0 pour toutes les quatorze masses.

Chaque cellule du certificat choisit une masse i et deux rationnels constants c,d tels que

    P=−N_i+c Ga+d Gb>0

uniformément sur la cellule complète. À la stationnarité, P=−N_i≤0, contradiction. Les constantes sont écrites dans le certificat et ne dépendent pas d’un point de grille choisi.

Le domaine fermé des profils(α,ρ,p,q) vient des huit bornes de populations entières et de la projection complète de chaque intervalle de masse libre dure/douce. Pour une couche de massesbase_i+k_iθ, on conservebase_i≥0 sik_i=0 et−k_j base_i+k_i base_j≥0 pour toutes pairesk_i>0,k_j<0. Ces contraintes sur-couvrent tous les profils physiques. Sommets, facettes et triangulation sont reconstruits exactement.

La famille utilise164simplexes :36/2 pour126−/126+,2/8 pour127−/127+,74/14 pour128−/128+,1/27 pour129−/129+. Les161cellules autres que126−23 et127−0,1 sur-couvrent tout le carré0≤a,b≤1. Pour les trois cellules restantes, on substitue a=u,b=uv avec0<u,v<1, couvrant tout le triangle physique a>b>0. Il s’agit des polynômesGa,Gb originaux évalués par substitution : leur annulation nécessaire est conservée, sans confondre les dérivées avant et après changement de variables. La diagonalev=1 relève séparément deDL65.

Les869880positions de coefficientsBernstein sont non négatives, dont768703strictement positives. Les237faces sans coefficient positif sont entièrement dansp=0,q=0,2q−p=0 ou2p−q=0, toutes exclues par le contrat physique strict. Comme les bases angulaires sont strictement positives dans les carrés ouverts utilisés, chaque témoin P est strictement positif sur sa cellule physique, même aux frontières de masses nulles. Les listes rationnelles complètes figurent danscertificate_126_129.json.

La contre-revue indépendante finale est favorable ; cette contradiction exclut les cartes126,127,128,129 pour les deux signes. Elle ne requiert ni inverse énergétique ni unicité du transport.

## Reproduction et limites

    python3 -B -m experiments.round75_construct.family_check --certificate experiments/round75_construct/certificate_126_129.json --output /tmp/mm75_126_129_replay.json

Le vérificateur écrit seulement le chemin demandé. Le modèle scalaire72 reconstruit indépendamment l’énergie du modèle matriciel74 de découverte. Le code rationnel historique de domaine/transformation74 est réutilisé ; tous les domaines, listes de coefficients et transformations inverses sont recalculés et comparés. Le relecteur75 réalise en outre sa propre reconstruction catégorielle et arithmétique.

Le premier pilote carré a échoué sur trois cellules. Ces échecs et les rationnels initiaux volumineux restent conservés ; ils ne sont jamais présentés comme contre-exemples physiques. La recherche de multipliers était bornée à[−10000,10000]² ; les témoins trouvés portent, eux, sur les domaines continus entiers couverts. L’absence d’un témoin aurait seulement réfuté cet ansatz.

Aucune conclusion automatique sur les autres cartes,158supports sans circuit, populations absentes ou raccord global. Borne universelle32 et degré maximal établi6 inchangés. Aucun audit primaire nouveau ou résultat de priorité externe n’est fourni par cette feuille de construction.
