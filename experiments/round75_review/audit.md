# Revue indépendante MM75 — six cartes mixtes

Avis mathématique favorable sous le contrat énoncé ci-dessous. Les quatre
obstructions126±/127±/128±/129±/216±/217± passent une reconstruction rationnelle
indépendante, avec comparaison de toutes les listes exactes. Aucun défaut
n'est détecté. Cette conclusion reste locale ; aucune formalisation
compilée, nouveauté historique ou clôture globale n'est annoncée. Le sous-lot
est gelé sur autorisation explicite de la racine, avec `manifest.json`.

## Contrat

IG/CP/PB, T=3, huit populations entières strictement positives,
c=2l−r>0, h=2r−l>0, hard1000 strict, exactement une paire dure
utilisable et sept colonnes douces tendues pour un même dual. Un encodeur
et un transducteur sont communs à toutes les préparations et politiques
adaptatives. L'action précède l'observation ; label initial seul, m états
persistants, horloge externe, aucune graine persistante gratuite. Fixer
m,T,r et la classeCP avant la limiteIG. Les couplages limites ne sont pas
présentés comme des noyaux optimaux à taille finie.

Les deux angles a=z/X et b=u/X sont indépendants dans(0,1). Les masses
peuvent s'annuler et la matrice énergétique peut être singulière. Les
égalités des sept colonnes ne sont pas transmises à un sous-support dont
elles cesseraient d'être tendues. Le contenu concerne le couplage
stationnaire effectif ; l'existence d'un autre transport optimal supporté
dans les sept cellules ne suffirait pas.

## Reconstruction catégorielle

`model.py` est copié localement du modèle indépendant74, puis étendu pour
vérifier les images des quatorze numérateurs de masses. Chaque cellule
SC51 est développée en occurrences des huit catégories
AL0,AL1,AH0,AH1,SL0,SL1,SH0,SH1. Les deux familles de sept masses sont
résolues depuis ces marges et leurs noyaux de dimension1 ; aucune formule
de cellule du constructeur75 n'est importée.

La matrice de moments, la charge, les variations des ancres, les deux
normales, les deux tangentes et les cinq identitésMX72.5 sont reconstruits
exactement. Les images de marges des quatorze numérateurs sont vérifiées
par multiplication retour. Seul le petit conteneur polynomial rationnel
Poly62 est importé de l'historique ; aucun vérificateur, modèle scalaire,
domaine ou convertisseur constructeur74/75 n'est importé.

Les cartes216/217 ont(eh,lh,ordre)=(1,1,0) et
(J,K,epsilon,L)=(1,0,0,0). Leurs deux circuits imposent t=ab et y/X=1.
Avec θ la masse durecube011, les marges donnent les trois bornes exactes

    h_cube010 = 2ρ−θ,
    h_cube001 = 2αS−θ,
    h_line21 = U−θ,
    U = 6α+3ρ−4−2sp+sq.

Ces trois identités sont directement contrôlées dans le modèle indépendant.
MX72 impose au stationnaire θ=Nh/(H B), avec
H=3(p+q)(2q−p)>0 et B>0. La positivité deB est analytique dansMX72.3,
sur tous les profils physiques et sans hypothèse sur les masses. Aucun
déterminant énergétique n'est inversé.

Chaque témoin est donc le négatif d'un des numérateurs

    N010 = 2ρ H B−Nh,
    N001 = 2αS H B−Nh,
    N21 = U H B−Nh.

Les quatorze signes de masses restent nécessaires, y compris lorsqu'une
masse s'annule. Tous les multiplicateursGa/Gb du certificat216/217 sont
nuls ; la reconstruction des gradients est néanmoins auditée.

## Domaine, couverture et strictesse

Les huit populations positives donnent

    s=+1 : 2p≤α≤1−p, q≤ρ≤1−2q,
    s=−1 : p≤α≤1−2p, 2q≤ρ≤1−q,
    p,q≥0, 2q−p≥0, 2p−q≥0.

Le contrôle ajoute les projections complètes des deux intervalles de
masses : chaque masse de pente nulle a une base non négative ; chaque
borne inférieure est au plus chaque borne supérieure. Ces contraintes
sont nécessaires et suffisantes pour chaque famille affine à un paramètre.
Le domaine fermé sur-couvre tous les profils physiques ; aucun bord de
masse nulle n'est retiré.

`check.py` énumère rationnellement tous les sommets par intersections de
quatre hyperplans. Le domaine est borné puisque les huit contraintes de
populations imposent α,ρ∈[0,1] et p,q∈[0,1/3]. Toutes les facettes de
chaque face sont reconstruites depuis les inégalitésH. La couverture
repose sur l'union des cônes depuis un sommet vers les facettes qui ne le
contiennent pas, appliquée récursivement. Les sommets, facettes et
simplexes concordent avec le certificat.

| Branche | Sommets | Facettes | Simplexes | Positions | Positifs | Faces nulles exclues |
|---|---:|---:|---:|---:|---:|---:|
|216−|18|10|22|65340|57600|44|
|216+|8|6|4|11880|7920|20|
|217−|8|6|4|11880|9630|12|
|217+|20|10|34|100980|91170|58|
|Total|||64|190080|166320|134|

La conversion indépendante homogénéise les quatre profils dans les cinq
variables barycentriques. Elle développe des produits de formes linéaires
entières après une échelle commune, puis divise par les facteurs
multinomiaux et convertit les deux angles. Chaque coefficient rationnel
recalculé est comparé directement à la liste explicite du constructeur,
puis son empreinte est comparée. Les empreintes ne remplacent pas le
calcul. `coefficients.json` conserve toutes les listes recalculées.

L'inverse angulaire exact retrouve les coefficients homogènes. Pour les
64simplexes, l'inverse affine rationnel est reconstruit et les deux produits
matriciels sont vérifiés : la substitution de profils est injective sur
la somme barycentrique1. Ces contrôles récupèrent donc le polynôme source,
sans se limiter à quelques évaluations.

Tous les coefficients sont non négatifs. Sur une face barycentrique,
au moins un coefficient positif a son support dans cette face, sauf sur
les134faces répertoriées. Chacune de ces exceptions est entièrement
contenue dans p=0, q=0, 2q−p=0 ou2p−q=0, égalités exclues physiquement.
Les bases angulaires sont strictement positives pour0<a,b<1, y compris
sur a=b. Chaque témoin choisi est donc strictement positif sur toute
partie physique de sa cellule. Au stationnaire, il serait le négatif
d'un numérateur de masse non négatif : contradiction.

## Duals et contenu du support

`exposure.py` résout directement les égalités des deux duals depuis les
huit catégories. Tous les coûts réduits des14colonnes par couche sont
reconstruits. Les triangles a<b et a>b, puis la diagonale a=b, donnent
12domaines et84colonnes hors support. Chaque coût non nul a une
conversionBernstein non négative avec coefficient positif, et l'inverse
angulaire exact retrouve le polynôme.

Tous ces84coûts sont stricts sur leur domaine ouvert. La paire douce00/L0
ne produit aucune colonne supplémentaire sur la diagonale. La
complémentarité impose donc le contenu effectif dans les sept colonnes,
sans supprimer silencieusement une masse additionnelle. La branche
doubleDL65 n'est pas nécessaire à cette famille.

## Extension126..129 : deux triangles et la diagonale

La reconstruction catégorielle retrouve exactement(eh,lh,ordre)=(0,1,−1)
et la fibre(J,K)=(1,0). Pour126/127, la paire douce est(1,0),
t=1−a(1−b) et y/X=1−a. Pour128/129, elle est(0,1),
t=1−b(1−a) et y/X=1−b. Ces relations donnent0<t<1 sur le carré
angulaire ouvert.

L'ordre physique b≤a est reconstruit depuis les coûts réduits, en plus de
la comparaison àSC64. Sur le triangle contraire a<b, la substitution
b=a+(1−a)v couvre0<a<b<1. Au moins un coût réduit hors support est
strictement négatif sur tout ce triangle, certifié par une conversion
Bernstein exacte de son opposé. Les sept colonnes ne peuvent donc pas
être tendues pour un dual faisable dans cet ordre.

Pour b<a, chaque cellule utilise

    P = −N_i+c Ga+d Gb,

avec c,d rationnels constants inscrits dans le certificat. Ga etGb sont
les gradients originaux deMX72. Au stationnaire, ils s'annulent et P≤0.
La positivité certifiée donne la contradiction sans division par la
matrice énergétique.

Les huit domaines signés sont entièrement reconstruits et couverts par
164simplexes :36/2 pour126−/126+,2/8 pour127−/127+,74/14 pour128−/128+,
1/27 pour129−/129+. Les869880positions comportent768703coefficients
strictement positifs et237faces nulles, toutes contenues dans une
égalité p=0,q=0,2q−p=0 ou2p−q=0.

161cellules certifient tout le carré angulaire ouvert. Les cellules
126−23 et127−0,1 utilisent a=u,b=uv, dont l'inverse est u=a,v=b/a pour
0<b<a<1. Le contrôle combine les gradients originaux avant la
substitution. L'inverse polynomial exact transforme chaque monôme
u^m v^n en a^(m−n)b^n et retrouve le polynôme original ; m≥n est vérifié
pour tous les monômes. Les inverses de base et les listes rationnelles
sont contrôlés comme dans la première famille.

La stricte positivité de ces trois cellules est affirmée seulement pour
0<u,v<1. Aucune positivité des bases angulaires n'est supposée sur v=1.
La diagonale a=b relève de la reconstruction duale suivante, pour toutes
les cellules et pour les deux signes.

Sur a=b,126/127 ajoutent exactement ligne01 ;128/129 ajoutent exactement
ligne20. Ces colonnes ont coût réduit identiquement nul pour le même
dual que les sept colonnes initiales. Toutes les huit égalités sont donc
présentes, y compris si la masse ajoutée s'annule. Les unions de cellules
sont comparées directement àSC51 :116 pour126/128 et117 pour127/129.
Leurs circuits sont présents par ces égalités communes ; il ne s'agit
pas d'une simple inclusion de supports. DL65 exclut ces deux doubles
liaisons sous le même contrat, masses nulles et singularités comprises.
Aucune masse additionnelle n'est silencieusement fixée à zéro.

L'audit commun des six étiquettes reconstruit28domaines d'ordre et
196colonnes hors support :192coûts strictement positifs et ces4coûts
diagonaux nuls. Les quatre obligations diagonales mentionnent
explicitementDL65. Hors diagonale, la complémentarité impose le contenu
effectif dans les sept cellules de chaque carte.

Les deux familles totalisent12branches signées,228simplexes,
1059960positions,935023coefficients positifs et371faces nulles exclues.
Elles excluent donc les six étiquettes pour leurs deux signes sous le
contrat précis, après le raccord diagonal décrit.

## Corruptions, reproduction et limites

Les36corruptions ciblées sont toutes rejetées : contexte et circuit,
population signée, indépendance des angles, cellule et signe du numérateur,
couverture, degrés, valeurs rationnelles avec empreintes cohérentes,
comptages, faces nulles, obligation signée et prix dual. Le test de signe
du numérateur avec empreinte polynomiale cohérente échoue sur les
coefficients négatifs effectivement recalculés. La face intérieure
artificiellement nulle est refusée par le contrôle de strictesse.
Les dix essais supplémentaires ciblent l'ordre physique, le map
triangulaire avec empreinte cohérente, les dérivées prises après changement
de variables, une obligation familiale manquante, l'omission de la
diagonale ou de sa masse, la mauvaise union116/117, l'absence deDL65 et
l'omission du témoin de coût réduit négatif sur l'ordre contraire.

    python3 -B -m experiments.round75_review.check --output OUTPUT_DIRECTORY
    python3 -B -m experiments.round75_review.check --certificate experiments/round75_construct/certificate_126_129.json --output OUTPUT_DIRECTORY
    python3 -B -m experiments.round75_review.exposure --index 126 --index 127 --index 128 --index 129 --index 216 --index 217 --output OUTPUT_DIRECTORY
    python3 -B -m experiments.round75_review.mutations --output OUTPUT_DIRECTORY

Chaque commande utilise un seul processus, Python standard et une
alarme540s. Tous les effets secondaires sont redirigés dans le répertoire
demandé. Les données d'entrée restent en lecture seule lors d'un rejeu.
Les premiers résultats sont conservés dans `review_216_217/` et
`review_126_129/`. Les sorties canoniques du code final sont séparées dans
`final_216_217/`, `final_126_129/` et `final_auxiliary/`. Les fichiersJSON
de vérification se comparent après retrait de la seule clé supérieure
`elapsed_seconds`. Les archives de coefficients se comparent octet pour
octet. Les empreintes de dépendances incluent le code final et les
certificats effectivement lus.

Les quatre contrôles finaux passent avec ce code :216/217 en13.557494s,
126..129 en59.744107s, exposition commune en0.135999s et36mutations en
21.817313s. Toutes les empreintes de dépendances déclarées ont été relues.
Les archives de coefficients initiales et finales sont byteidentiques.
Les fichiers d'erreurs sont vides et aucun calcul de cette feuille ne
reste actif. La racine garde la validation et le gel globaux.

La découverte était une recherche bornée de témoins. Les certificats
contrôlés couvrent intégralement les douze domaines signés annoncés ; leurs
échecs exploratoires ne réfutent aucune conjecture physique. Les autres
cartes mixtes,158supports sans circuit, populations absentes et raccord
global restent séparés. Borne universelle32 et degré maximal certifié6
inchangés. L'audit primaire de priorité, le registre et STATE.md relèvent
de la racine.
