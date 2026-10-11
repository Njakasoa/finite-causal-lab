# Obstruction entière des doubles liaisons — DL65

Statut : preuve analytique contre-relue favorablement ; certificat rationnel
root et contre-vérification indépendante Sol6.1Max PASS. Pas de formalisation compilée.

## Énoncé et portée

Sous IG/CP/PB, à trois tours, avec les huit populations strictement positives,
aucun point-selle énergétique global de la branche strictement dure1000 à
une paire dure utilisable ne réalise l'une des sept doubles liaisons SC51
58,59,116,117,167,196,197, pour l'un ou l'autre signe s.
Les égalités des circuits doivent être présentes : une simple inclusion de
supports ne suffit pas. Les masses nulles et matrices singulières sont admises.

Le contrat demeure un même encodeur/transducteur pour toutes les préparations
et politiques adaptatives, action avant observation, m états persistants,
horloge externe, label accessible uniquement à l'initialisation et aucune
graine persistante gratuite. Fixer m,T=3,r et la classe CP avant la limite q_IG.
Les lettres p=1/l et q=1/r ci-dessous ne désignent pas la taille q_IG.

Ce théorème est une exclusion locale uniforme, pas une preuve de l'alignement
universel H0∪H1. Les autres supports et les populations absentes restent hors
de sa portée. Aucun résultat sur l'optimalité à taille finie n'est annoncé.

## Les treize cas déjà réduits

Les preuves détaillées sont dans experiments/round64_review/double_link_bounds.md.
CO.1 et CO.2 impliquent a=z/X=u/X≥1/2 et X,w≤1/2. Pour58/59/167,
les compagnons conditionnels de S haut ont étendue X dans les deux couches,
donc2w≥1−X et w/X≥1/2. Les circuits imposent pourtant w/X=a(1−a)≤1/4.
Cette contradiction exclut les six cas signés, masses nulles comprises.

Pour116±,117±,196+,197+, les80 simplexes de profils du contrôle indépendant64
donnent G>0, tandis que la stationnarité exige G=0. Le domaine197− est
entièrement contenu dans p=q=0 et ne contient donc aucun profil physique.
Reste196−, traité ci-dessous.

## Une masse dure fournit une inégalité supplémentaire

Poser α=a0/l, ρ=b0/r, p=1/l, q=1/r et s=−1. Les contraintes entières donnent

    p,q>0, 2p−q>0, 2q−p>0,
    p≤α≤1−2p, 2q≤ρ≤1−q.

La courbe196 donne V=(1,1−a²,a,a,1+a−a²) avec1/2≤a<1, et le potentiel
brut vaut XV, X>0. Écrire M0 pour la matrice dans l'échelle9pq(p+q), avec
les paramètres libres nuls dans model.py. Le paramètre dur θ est exactement
la masse de cube011, donc θ≥0. Les deux autres paramètres concernent la couche
douce. Les identités VᵀDV=0 sur toute la courbe éliminent ces paramètres de

    A=VᵀM0V, B=chargeᵀV, G=2B' A−B A'.

La stationnarité complète et sa projection radiale donnent

    X M V=3(p+q)charge,    X A=3(p+q)B,    G=0.

Dans la coordonnée x, les deux variations douces s'annulent. La variation dure
vaut d_x=(D_hV)_x=3(p+q)(2q−p)(1+a²)>0 : la somme des contributions des
colonnes avant le facteur −3(p+q)(2q−p) est y−2=−(1+a²).
Éliminer X entre les équations x et radiale donne, sans inversion,

    Nθ := A charge_x−B(M0V)_x = B θ d_x ≥0.

Le signe B>0 est explicite. Les cinq composantes de charge sont

    2qα(3−3α−p), 2pq, 2pρ(3−3ρ+q),
    q(α+p)(3−3α−p), p(ρ−q)(3−3ρ+q).

Elles sont toutes strictement positives : notamment3−3α−p≥5p>0 etρ−q≥q>0.
Toutes les composantes de V sont positives. Le polynôme Nθ est conservé dans
experiments/round64_double/hard_mass.py et reconstruit indépendamment lors
de la contre-revue65. Cette inégalité ne demande aucune matrice inversible.

## Deux distinctions entières exhaustives

La relaxation continue oubliant les populations entières est trop large.
On conserve les marges projetées exactes64 et les trois branches suivantes :

| Branche | Condition entière | Contrainte de profil | Dimension | Cellules |
|---|---|---|---:|---:|
|many|a0≥2|α≥2p|4|25 simplexes|
|one_k1|a0=1, r−b0=1|α=p, ρ=1−q|2|2 triangles|
|one_kmany|a0=1, r−b0≥2|α=p, ρ≤1−2q|3|6 tétraèdres|

Puisque a0 et r−b0 sont des entiers positifs, ces trois branches couvrent
chaque profil physique. Aucune borne supérieure sur l ou r, aucun balayage
fini et aucune approximation de CP n'interviennent. On travaille sur des
sur-domaines fermés ; les faces p=0,q=0,2p−q=0,2q−p=0 seront exclues
uniquement parce qu'elles ne contiennent pas de profil physique.

## Les33 certificats de contradiction

certificate.json, dans experiments/round65_separator, donne pour chaque
cellule un rationnel c≤0 tel que

    P=G+cNθ>0

sur ses profils physiques et1/2≤a<1. Au point-selle supposé, G=0 etNθ≥0
impliquent au contraire P≤0. Cela exclut196−.

La vérification substitue a=(1+τ)/2 avec0≤τ<1, puis les coordonnées
barycentriques de chaque cellule. La base Bernstein a degré7 dans le profil
et degré4 dans τ. Tous ses coefficients sont non négatifs. Pour les cellules
de dimension inférieure, répéter l'apex jusqu'à cinq sommets donne une
application affine surjective du simplexe4D ; aucune indépendance affine
n'est requise pour le certificat de signe tiré en arrière.

Sur chaque face paramétrique physique, au moins un coefficient strictement
positif d'indice τ=0 a son support barycentrique contenu dans cette face.
Son terme est strictement positif carτ<1. Les autres faces ont p,q,2p−q ou
2q−p identiquement nul. Ce contrôle traite aussi a=1/2 et les masses nulles.
Il ne prétend pas exclure a=1, hors du contrat strict.

## Statut scientifique

La preuve utilise des outils classiques : stationnarité, positivité d'une
masse, séparation linéaire et coefficients de Bernstein. L'audit ciblé
openai/math ne fournit pas ce résultat ; l'exploitation des populations
entières est dérivée ici. Aucune priorité historique ou portée majeure
extérieure n'est établie. La borne universelle de degré32 reste inchangée.
