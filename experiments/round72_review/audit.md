# Contrelecture scientifique du jalon72

Avis favorable limité aux deux preuves canoniques MX72/CO72 et aux résultats
exacts détaillés ci-dessous. La racine a contre-lu favorablement les contrôles
catégoriels, d'exposition et CO, puis autorisé le gel après documents et
vérification des dépendances. Aucune recherche additionnelle n'a suivi cet avis.

## Contrat opérationnel et quantificateurs

Conserver IG/CP/PB : un encodeur et un transducteur communs à toutes les
préparations et politiques adaptatives ; action avant observation ; label
initial seul ; m états persistants, horloge externe, aucune graine persistante
extérieure gratuite. Fixer m,T=3,r et la classe CP avant la limite IG. Les
couplages limites ne sont pas présentés comme des noyaux optimaux à taille
finie. Les assertions uniformes de cette feuille concernent tous les paramètres
physiques du contrat écrit, avec huit populations entières strictement positives,
c=2l−r>0,h=2r−l>0, hard1000 strict et une seule paire dure utilisable.

L'ordre des potentiels est A=(0,X,y,y+z),S=(0,u,0,w),X>max(z,u)>0,w>0 ;
a=z/X,b=u/X,t=w/X. Les deux variables a,b restent indépendantes. La fermeture
a=b est analysée explicitement. Les faces a=0,1 ou b=0,1 ne sont pas des
cas du hard strict ; elles servent uniquement aux certificats de signe par
continuité. Les masses de cellules peuvent s'annuler. Aucun déterminant
énergétique ni aucune pente de signe inconnu n'est inversé.

## Inventaire et ordres forcés

inventory.py reconstruit les supports par phases des ordres faibles SC51,
au lieu d'importer les nouveaux catalogues72. Les222 supports/7 800 instances
de phase sont recollés ; les42 cartes de taille7 ayant une fibre cube et une
paire de lignes ont rang6 et noyau1 par élimination rationnelle locale. Le
vecteur du circuit est vérifié contre le noyau obtenu indépendamment.

Le circuit et la quadrique dure imposent K=1−lh, puis
 t=(2lh−1)(J−eh+ab−εa−Lb).
La division n'est que par±1. Les quatre valeurs de coin de ce polynôme
bilinéaire donnent strictement0<t<1 ou1<t<2 sur le carré ouvert, sans grille.
L'ordre a−b n'est pas identifié à l'ordre t−1. Les80 contextes bruts deviennent
48 contextes normalisés lorsqu'on oublie le premier. Dix bruts, soit six
normalisés, sont impossibles : indices113,161,162,163,172,173 dans l'ordre
factice t>1. Il reste70 bruts et42 normalisés, soit84 cas signés physiques.

Une comparaison au catalogue64 figé intervient après la reconstruction, et
confirme les étiquettes, fibres, paires et contextes. Les six cartes seulement
compatibles avec un plan d'alignement sont107,108,113,161,164,165 ; le circuit
force directement H0 pour113 et H1 pour161. Une compatibilité n'établit ni
stationnarité ni réalisation CP.

## Reconstruction des quatorze masses

energy.py reconstruit chaque matrice par les comptes des huit catégories,
leurs potentiels et les sept sommes de cellules de chaque couche. Les marges
sont résolues localement. Les ancres sont θ=cube011 dur et φ=ligne supérieure
de la paire douce. Les variations sont dh=H nh et ds=−a Js ns, avec H,Js>0.
Le signe doux négatif est reconstruit, et non repris d'une autre ancre.

Le mineur y,w des normales vaut K−lh=±1. Le contrôle reconstruit A,B,Ga,Gb,
Nh,Ns et les1 344 numérateurs sans inverser la matrice. Les1 152 marges,
960 composantes des variations et480 composantes de MX72.5 sont des identités
polynomiales exactes. Les96 cas signés comprennent les12 ordres non physiques
conservés comme sur-couverture. Aucune positivité générale des numérateurs
ni exclusion énergétique n'est déduite de ces seules identités.

L'argument B>0 est analytique : c0 est concave en α ; aux extrémités des
intervalles entiers, c0≥16pq/3 pour s=+1 et c0≥10pq/3 pour s=−1. Ainsi
c0>2pq=|c1|. Les autres termes c2*a,c3*b et(c4+lh*c1)t sont positifs, avec
c4+c1=p(1−ρ−sq)(3ρ+sq)>0. Comme |eh−ab|<1, B>0. L'identité stationnaire
XA=3(p+q)B impose A>0. Cette implication reste valable en matrice singulière.

Après reconstruction, check.py compare directement les six polynômes et
quatorze numérateurs des96 cas au résultat canonique racine :1 920 empreintes
concordantes. La seule normalisation est order=0 chez la racine si eh=lh ;
l'ordre physique forcé est comparé séparément. Cas manquant, mauvaise empreinte
de masse, mauvaise empreinte de source et mauvais ordre sont tous rejetés.

## Portée du support et colonnes supplémentaires

Sept égalités duales ne suffisent pas à supposer un support de transport
contenu dans7. exposure_check.py résout les deux duals depuis les coûts et
les colonnes locales, puis reconstruit leurs28 coûts réduits. Le rang6 impose
l'unicité du dual ; les sept égalités sont vérifiées. Les deux cartes douces
a<b et a>b sont paramétrées exactement par a=u,b=u+(1−u)v et l'échange des
variables ; les diagonales a=b=u sont ajoutées lorsqu'elles manquaient.

Sur98 domaines,1 372 coûts réduits hors support sont certifiés par6 696
coefficients Bernstein non négatifs, dont3 682 positifs. La transformation
inverse vers les puissances est exacte pour chaque polynôme. Un polynôme
non nul de ce type est strict dans le domaine ouvert ; les28 polynômes
identiquement nuls restent explicitement enregistrés. Ce sont uniquement
des lignes douces supplémentaires à a=b, pour les paires10/L0 ou01/L1.

Les28 unions à huit colonnes sont reconnues cellule par cellule dans SC51 :
58,59,116,117,167,196,197. Le texte primaire DL65 a été relu : les égalités
des circuits de ces unions sont présentes, donc l'exclusion historique
s'applique sous son contrat IG/CP/PB à huit populations, y compris masses
nulles et matrices singulières. Il ne s'agit pas d'une exclusion par simple
inclusion abstraite de support. Hors ces branches, tout transport optimal
pour le dual considéré est contenu dans7 par complémentarité. MX72 porte
correctement sur le couplage stationnaire effectivement considéré ; l'existence
d'un autre transport optimal contenu dans7 serait insuffisante.

## Douze obstructions CO uniformes

co_check.py repart des comptes de catégories et de chaque compagnon total
moins potentiel du sommet marqué/non marqué. Toutes les différences de
paires annoncées sont minorées exactement sur[0,1]² par176 coefficients
Bernstein, dont87 positifs ; l'inversion est vérifiée. Il y a115 bornes de
paires. Les covecteurs CO reproduisent la charge, les marges de catégories,
l'identité stationnaire de base et chacune des deux directions libres, pour
36 couples signe/groupe. Les dénominateurs sont les marges des catégories,
strictement positives par les huit populations ; les masses individuelles
peuvent être nulles.

Pour toutes les douze cartes, Shigh donne ΔR≥−X dans les deux couches,
donc2w≥1−X et X≤1/2 donnent t≥1/2. Les52/53/163 imposent a≤b et
t=a(1−b)≤a(1−a)≤1/4 ; les76/77/173 imposent b≤a et
t=b(1−a)≤a(1−a)≤1/4. Pour74/75/107/108/172, Slow doux a la borne−z,
donc2b+f+(1−f)a≥2 et b>1/2 puisque a<1 et0<f<1. Les expressions forcées
a(1−b) ou(1−a)(1−b) sont alors<1/2. Enfin50 donne a≥1/2 et
 t=b(1−a)<1/2. Chaque contradiction concerne les deux signes.

La frontière a=b des dix cartes autres que107/108 donne directement
 t=a(1−a)≤1/4 ; la ligne supplémentaire n'affecte aucun compagnon Shigh.
Pour107/108, aucune colonne supplémentaire n'apparaît et la preuve Slow
s'applique telle quelle. CO12 ne dépend donc pas de DL65 pour cette frontière.
La borne générale Slow−2z ne suffirait pas : elle donne seulement
2b+f+2(1−f)a≥2, et ne force pas a≥1/2. Cette distinction est conservée.

## Témoins et limites

Le diagnostic exact de points bornés utilise3≤l,r≤12,2l>r,2r>l,
huit populations≥1, soit2 525 profils par signe. Les marges sont éliminées
exactement, puis leurs solutions non négatives sont vérifiées contre les
six équations de chaque couche. Cent seize des140 contextes bruts signés
ont un témoin ;40 cartes ont un témoin hors H0∪H1. Ces témoins associent
exposition et marges, et respectent les bornes individuelles de contrastes
après choix de X. Ils réfutent une exclusion fondée sur ces seules conditions.
Ils ne satisfont pas une stationnarité annoncée, et leur réalisation CP
n'est pas contrôlée. Leur présence pour certaines cartes CO12 n'est donc
pas un contre-exemple à CO12. Une absence sur cette borne n'est pas une
impossibilité générale.

Un exemple archivé est la carte50, signe−1, l=r=3,a0=1,b0=2,
avec les huit populations(2,1,1,2,1,2,2,1),a=1/6,b=1/4,t=5/24,
Y=−1/24 et X=1/2. Les deux duals exacts exposent les cartes ; les masses
non négatives résolvent toutes les marges. On a y=−1/48, alors que H0
exigerait0 et H1 exigerait19/48. Ce témoin démontre que marges, exposition,
populations positives et bornes individuelles de contrastes ne suffisent
pas à forcer l'alignement. La carte50 est néanmoins exclue par CO12 au
point-selle global : cet exemple ne revendique précisément pas cette
stationnarité. Tous ses poids,duals et coûts réduits sont dans points.json.

Les douze cartes sont fermées, dont dix des36 hors H0∪H1. Restent30 mixtes,
dont26 hors alignement et quatre compatibles113,161,164,165. Les neuf racines
bornées du constructeur mentionnées par le texte racine n'ont pas été
rejouées dans cette feuille et ne participent pas à l'avis sur CO12/MX72.
Aucun nouveau scan, aucun accès réseau ni envoi Claude n'a été effectué.
Les supports sans circuit, populations absentes, autres régimes et le raccord
global restent ouverts. Borne universelle32 et degré maximal6 inchangés ;
aucune formalisation compilée ou nouvelle priorité historique établie.
