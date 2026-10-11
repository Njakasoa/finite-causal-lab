# Revue indépendante MM74

Avis mathématique favorable sous le contrat précis ci-dessous. Les dix
obstructions marginales et les trois obstructions énergétiques 144−, 144+,
145+ passent une reconstruction rationnelle distincte. Avec 145−, les
étiquettes 144 et 145 sont donc entièrement exclues sous ce contrat.
Aucune formalisation compilée, nouveauté historique ou clôture globale
n'est conclue. Avis favorable transmis à la racine ; le sous-lot est
gelé sur son autorisation explicite, avec manifeste SHA256 local.

## Contrat contrôlé

IG/CP/PB, T=3, huit populations entières strictement positives,
c=2l−r>0, h=2r−l>0, hard1000 strict, exactement une paire dure
utilisable, sept colonnes douces tendues pour le même dual. Un encodeur
et un transducteur sont communs à toutes les préparations et politiques
adaptatives ; action avant observation, label initial seul, m états
persistants, horloge externe, aucune graine persistante gratuite. Fixer
m,T,r et la classe CP avant la limite IG. Les objets sont des couplages
limites ; aucun noyau optimal à taille finie n'est déclaré.

Les masses de cellules peuvent être nulles et la matrice énergétique
singulière. Les angles a=z/X et b=u/X parcourent indépendamment (0,1).
Le contenu du support est celui du transport stationnaire considéré ;
un autre transport optimal sur les mêmes marges ne suffirait pas.
Les égalités ne sont pas transférées à un sous-support dont les colonnes
cessent d'être tendues.

## Reconstruction et indépendance

`model.py` lit les cellules SC51 et les contextes SC64. Chaque cellule
est développée en occurrences des huit catégories
AL0,AL1,AH0,AH1,SL0,SL1,SH0,SH1. Les deux familles de quatorze masses
sont résolues depuis ces huit marges, puis ancrées aux deux cellules
prescrites. Les covecteurs physiques des cellules sont obtenus en sommant
les covecteurs de catégories, plutôt qu'en reprenant les formules de
cellules du modèle constructeur.

La matrice de moments, sa charge, les variations des deux noyaux, les
normales, leurs tangentes et les cinq composantes de MX72.5 sont
recalculées exactement. Le seul module historique importé est le petit
conteneur polynomial rationnel `Poly` du jalon62. Aucun modèle74,
vérificateur constructeur, solveur ou procédure historique de domaine
ou de Bernstein n'est importé.

`check.py` retrouve tous les sommets par intersections de quatre
hyperplans, puis toutes les faces à chaque niveau depuis les inégalités
H. La couverture utilise récursivement le fait géométrique qu'un
polytope convexe est l'union des cônes depuis un sommet sur les facettes
qui ne le contiennent pas. Les huit premières contraintes bornent
alpha,rho dans [0,1] et p,q dans [0,1/3] ; aucune direction non bornée
n'est omise. Les listes de sommets, facettes et simplexes concordent.

La conversion de base est distincte de la transformation affine Horner
du constructeur : elle homogénéise le polynôme dans les cinq variables
barycentriques, développe des produits de formes linéaires intégrales,
divise par les facteurs multinomiaux et convertit les deux angles.
L'inverse angulaire exact retrouve la totalité des coefficients homogènes.
Toutes les listes rationnelles produites sont conservées dans
`coefficients.json`. Les empreintes comparées ne remplacent pas le
calcul : elles portent sur des listes intégralement recalculées.

## Dix identités marginales

Les 140 images de colonnes et les 50 coefficients de marges sont vérifiés
directement, indépendamment de l'élimination Farkas du constructeur.
Les membres de gauche ont des coefficients non négatifs ; leurs membres
de droite sont :

| Signes | Valeur |
|---|---|
|49−,51−|−6q|
|109+|−2p−4q|
|145−|−6p−8q|
|165−|−2p−8q|
|189−,191−,193−,207−,209−|−2q|

p,q>0 donne une contradiction stricte même si plusieurs masses sont
nulles. Les identités ne dépendent pas des deux angles.

`exposure.py` reconstruit séparément les duals communs et tous les coûts
réduits hors support sur 42 domaines d'ordre, soit 294 colonnes. Les
triangles a<b, a>b et leur diagonale sont contrôlés exactement. Tous
les coûts non nuls sont strictement positifs à l'intérieur du domaine.
Les seules colonnes nulles additionnelles sont les lignes diagonales
déjà identifiées par MX72.

La nouvelle ligne a poids0 pour 51−,191−,193−,207−,209− ; leurs témoins
restent valables même si sa masse est positive. Pour109+, le poids est
−1 sur la ligne10 : l'obstruction marginale ne vaut donc pas sur toute
l'union116. La fermeture de cette diagonale utilise explicitement
DL65/FCL-239, qui couvre116 et les masses nulles sous le même contrat.
Les cartes49,145,165,189 n'ajoutent aucune ligne.

## Masses 144−,144+,145+

La reconstruction retrouve (eh,lh,ordre)=(0,1,+1),
(J,K,epsilon,L)=(1,0,0,0), y/X=1 et t=1+ab. La paire00/L0 n'ajoute
aucune colonne sur a=b. La famille douce ancrée en ligne10 donne

    N00=a*Js*B*(1−alpha_s)−Ns.

MX72.3 donne B>0 ; a>0 et Js=3(p+q)(2p−q)>0 donnent un dénominateur
strictement positif. La stationnarité complète impose Ga=Gb=0 et
N00≥0. Aucun déterminant énergétique n'est inversé.

Chaque profil physique appartient au domaine obtenu en projetant
exactement les deux intervalles de masses. Les masses de pente nulle
doivent être non négatives ; chaque borne inférieure doit être inférieure
à chaque borne supérieure. Ces conditions sont nécessaires et suffisantes
pour chaque famille affine à un paramètre, et n'omettent aucun bord.

| Branche | Sommets | Facettes | Cellules | Positions Bernstein | Positifs | Faces nulles exclues |
|---|---:|---:|---:|---:|---:|---:|
|144−|17|9|27|142560|132000|32|
|144+|18|9|28|83160|76080|39|
|145+|19|11|35|103950|102835|8|
|Total|||90|329670|310915|79|

Sur chaque cellule, P=−N00+cGa+dGb a tous ses coefficients Bernstein
non négatifs. Pour144+/145+, c=d=0. Pour144−, les multiplicateurs sont
constants par cellule ; leurs valeurs sont vérifiées sans hypothèse sur
leur signe, puisque les deux gradients doivent s'annuler.

Les 79 faces de simplex sans coefficient strictement positif sont
entièrement contenues dans une même égalité p=0, q=0, 2q−p=0 ou
2p−q=0. Chaque égalité est interdite physiquement. Pour toute autre
face, au moins un coefficient positif a son support barycentrique dans
cette face. Les bases angulaires sont toutes strictement positives pour
0<a,b<1, aussi sur a=b. Il suit P>0 sur tout profil physique, y compris
sur les frontières de masses nulles. Au stationnaire, P=−N00≤0 :
contradiction. Aucune singularité de la matrice énergétique ne crée
de cas supplémentaire.

## Portée et reproduction

145− est fermé par les marges et145+ par le signe de N00 ;144− et144+
sont fermés par les certificats énergétiques. Restent28 étiquettes mixtes,
dont24 hors H0∪H1, avec47 obligations signées ouvertes, dont40 hors
H0∪H1. Les quatre compatibles113,161,164,165 ne sont pas réalisées
ou optimales par ce seul constat. Les158 supports sans circuit,
populations absentes et raccord global restent ouverts. Borne32 et
degré maximal certifié6 inchangés.

Commandes, chacune bornée à540s et n'utilisant qu'un processus de calcul :

    python3 -B -m experiments.round74_review.check --output OUTPUT_DIRECTORY
    python3 -B -m experiments.round74_review.exposure --output OUTPUT_DIRECTORY
    python3 -B -m experiments.round74_review.mutations --output OUTPUT_DIRECTORY

Tous les effets secondaires des trois commandes sont redirigés dans
OUTPUT_DIRECTORY. Les données gelées restent en lecture seule lors
d'un replay. `check_initial.py` et `before_output_verification.json`
conservent le premier contrôle avant ajout de cette redirection ; son
empreinte a été retrouvée exactement. Les tentatives exploratoires et
leurs échecs restent dans les dossiers des deux auteurs.

Le sous-gradient PB en jauge physique est indépendant de cette revue :
aucune proposition nouvelle de cette autre voie n'est nécessaire ici.
L'audit primaire de priorité et les démarches externes relèvent du parent.
