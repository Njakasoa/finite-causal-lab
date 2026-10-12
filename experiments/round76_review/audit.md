# Audit 76 — contrat, exposition et certificats

Avis final favorable aux dix étiquettes 188..193/206..209, après exposition,
reconstruction exacte des trois groupes et 49 mutations ciblées. Sous-lot
gelé sur autorisation explicite de la racine. Aucun résultat
global d’alignement, optimalité à taille finie, nouveauté historique ou
formalisation compilée n’est annoncé.

## Contrat conservé

IG/CP/PB, trois tours, même encodeur et transducteur pour toutes les
préparations et politiques adaptatives, action avant observation, label
accessible seulement à l’initialisation, m états persistants, horloge
externe et aucune graine persistante gratuite. Fixer m,T=3,r et la classe
CP avant la limite IG ; le q=1/r de population n’est pas la taille IG.

Les huit populations entières sont strictement positives ;
c=2l−r>0,h=2r−l>0 ; hard1000 est strict et une seule paire dure est
utilisable. Sept colonnes douces doivent être tendues pour le même dual.
Le couplage stationnaire effectif doit être contenu dans ces colonnes,
condition obtenue par les coûts réduits et la complémentarité après
traitement des diagonales. Un autre transport optimal ne suffirait pas.
Les masses individuelles peuvent être nulles et la matrice énergétique
singulière. Les deux angles a=z/X,b=u/X restent indépendants dans(0,1).

## Reconstruction indépendante de l’exposition

`model.py` compte les huit catégories de chaque cellule et reconstruit leurs
covecteurs. Pour chaque couche, `exposure.py` résout les sept égalités de coût
quadratique dans les huit prix de catégories (rang6), vérifie les égalités
résiduelles et calcule le coût réduit de chacune des quatorze cellules.
Aucun dual historique ou constructeur n’est repris. Les quatorze incidences
de chaque couche ont rang6, comme les sept colonnes tendues. Ces dernières
engendrent donc tout l’espace des incidences ; tout changement de prix
libres annulant les sept égalités annule aussi chaque coût manquant.
Les signes de coûts et l’exclusion de l’ordre contraire ne dépendent ainsi
d’aucun choix de jauge duale. Les deux rangs sont vérifiés exactement.

Sur chaque domaine angulaire, les coûts manquants sont convertis en base
Bernstein rectangulaire, puis reconvertis exactement en puissances. Une
liste non négative contenant un coefficient positif donne un coût strict
dans l’intérieur ouvert. L’ordre contraire aux cartes à un seul triangle
est exclu séparément par un coût manquant strictement négatif sur tout ce
triangle, également certifié et inversé exactement.

| Cartes | Domaine ouvert physique | Colonne douce supplémentaire sur a=b | Union DL65 |
|---|---|---|---|
|188,189|carré entier|aucune|aucune|
|190,191|a<b|line10|196,197|
|192,193|a<b|line11|196,197|
|206,207|b<a|line01|196,197|
|208,209|b<a|line20|196,197|

Toutes ces cartes ont (eh,lh,ordre t)=(1,0,+1), fibre douce(0,1),
y/X=1−ab et t>1. La paire douce est11 pour 188/189,01 pour 190/191,
10 pour 192/193 et206/207,01 pour 208/209. La carte de paire11 donne
t=1+a+b−ab ; la paire01 donne t=1+b−ab ; la paire10 donne t=1+a−ab.

Les huit colonnes de chaque union diagonale sont tendues pour le dual
reconstruit depuis les sept colonnes : la huitième a un coût identiquement
nul sur a=b. La fibre et les deux paires sont donc présentes, comme
l’exige DL65. La comparaison de l’union au catalogue SC51 contrôle son
identité, sans réduire l’argument à une inclusion abstraite de supports.
La masse de la huitième colonne n’est jamais fixée implicitement à zéro.
DL65 exclut le candidat global même si certaines masses s’annulent ou si
la matrice est singulière.

Les huit autres cartes restantes hors H0∪H1 ont aussi été vérifiées :48/49
couvrent le carré entier sans ajout ;51/109/110/111/112/162 imposent a<b.
Sur a=b,51 ajoute line10 et donne59 ;109/110 ajoutent line10 et donnent
116/117 ;111/112 ajoutent line11 et donnent116/117 ;162 ajoute line10
et donne167. Ce contrôle de domaine ne constitue pas une exclusion
énergétique supplémentaire de ces huit cartes.

Les audits initiaux sont conservés pour les références SHA de la découverte.
Les résultats de code final sont `final_auxiliary/exposure_target/` et
`final_auxiliary/exposure_other/` ; les coûts et domaines sont inchangés,
avec explicitation supplémentaire des rangs et de l’invariance de jauge.

## Reconstruction des certificats

Les masses affines et leurs deux directions libres sont reconstruites
depuis les huit marges. La matrice normalisée est assemblée par produits
extérieurs des covecteurs de catégories et de cellules. Les deux variations
normales, cinq identités de stationnarité et quatorze images de marges sont
vérifiées en polynômes rationnels ; aucune inversion de la matrice n’est
effectuée. H*B et a*Js*B sont strictement positifs par MX72.2–3.

Les polynômes admis sont −N d’une masse, les deux bornes d’échelle
−A+6(p+q)B et−A+6(p+q)tB, ou±Ga/±Gb, auxquels s’ajoutent cGa+dGb.
Ils sont non positifs au point stationnaire supposé. Une positivité stricte
sur le domaine donne la contradiction, y compris pour un témoin directement
égal à Ga. Les obligations restantes sont 3 signes pour 188/189,6 pour 190..193
et 6 pour 206..209 ; les cinq signes négatifs impairs avaient été exclus au74.

Les contraintes de profils viennent des populations entières et de
l’élimination exacte des deux paramètres de masses non négatives.
Le checker énumère tous les sommets, facettes et simplexes de tirage depuis
les demi-espaces reconstruits. La couverture découle récursivement des
cônes depuis un sommet sur toutes les facettes qui ne le contiennent pas.

La conversion en Bernstein homogénéise dans les cinq barycentriques,
indépendamment de l’algorithme affine du constructeur. Chaque coefficient
rationnel est comparé à la liste explicite ; les empreintes complètent ce
contrôle sans le remplacer. L’inverse angulaire retrouve le polynôme
homogène, et les deux produits de l’inverse affine du simplexe sont
contrôlés exactement.

Pour b<a, a=u,b=uv avec inverse u=a,v=b/a ; pour a<b, a=uv,b=v avec
inverse u=a/b,v=b. Les deux inverses de monômes sont contrôlés exactement.
Ga et Gb restent les gradients originaux avant substitution. Les
certificats triangulaires n’affirment de strictesse que pour u,v dans(0,1).
Leur bord diagonal (v=1 ou u=1 respectivement) est traité par l’exposition
et DL65. Les faces de profils sans terme positif ne sont exclues que si
p,q,2p−q ou2q−p y est identiquement nul ; aucun profil physique n’y figure.

## Résultat g188

Le paquet `certificate_g188.json` a été reconstruit sans défaut :188− sur
22 simplexes,188+ sur 2,189+ sur 3. Total 27 simplexes,107580 positions,
86075 coefficients strictement positifs,51 faces nulles exclues par les seuls
p,q,c,h. Temps 8,279 s environ. Les sorties canoniques complètes sont
`final_g188/verification.json` et `final_g188/coefficients.json`.

Tous les certificats couvrent le carré entier ; la diagonale n’ajoute
aucune colonne. Les sources peuvent être un gradient direct (Ga), une
masse négative ou une masse négative avec gradients. Le signe 189− est
déjà exclu par l’identité marginale −2q de MM74, dont la preuve primaire
`proofs/mixed_mass_obstructions.md` a été relue. Les étiquettes 188/189
sont donc favorables sous le contrat annoncé, sans restriction sur des
masses nulles ou sur l’inversibilité de M.

Le premier contrôle de mutations utilisant g188 rejette 36 corruptions en
20,887 s. Il couvre aussi les deux raccords diagonaux 190/206 par les duals ;
les mutations portant sur des cellules triangulaires attendaient alors les
autres paquets. Les sorties initiales et leurs empreintes restent conservées.

## Résultat g190

Le paquet g190 passe sans défaut en 30,641400 s :190− sur 27 simplexes,
190+ sur 2,191+ sur 3,192− sur 30,192+ sur 5,193+ sur 8. Total 75 simplexes,
317130 positions,237352 coefficients positifs,147 faces nulles exclues.
Les 45 cellules190±/191+/192+/193+ utilisent a=uv,b=v et sont strictes
pour u,v dans(0,1) ; les 30 cellules192− sur-couvrent le carré entier.
Les sources originales et gradients sont reconstruits avant substitution,
et l’inverse de chaque monôme triangulaire retrouve leur combinaison.

Le bord a=b n’est pas déclaré strict depuis les bases triangulaires.
Les lignes supplémentaires line10 pour 190/191, line11 pour 192/193 sont
tendues pour le même dual ; les unions 196/197 sont exclues par DL65.
Avec 191− et 193− déjà exclus par l’identité −2q de MM74, avis favorable
aux quatre étiquettes 190..193 sous le contrat conservé. Sorties complètes
dans `final_g190/verification.json` et `final_g190/coefficients.json`.

## Résultat g206

Le paquet g206 passe sans défaut en 82,376985 s : 206− sur 31 simplexes,
206+ sur 2, 207+ sur 3, 208− sur 58, 208+ sur 14, 209+ sur 22. Total
130 simplexes, 679800 positions, 591768 coefficients positifs, 168 faces
nulles exclues. Toutes les cellules utilisent a=u,b=uv, avec inverse
u=a,v=b/a contrôlé exactement et strictesse pour u,v dans(0,1).

Sur a=b, les lignes supplémentaires line01 pour 206/207 et line20 pour 208/209
restent présentes dans le même dual. Les unions 196/197 sont exclues par DL65.
Avec 207− et 209− déjà exclus par MM74, avis favorable aux quatre étiquettes
206..209 sous le même contrat. Sorties complètes dans
`final_g206/verification.json` et `final_g206/coefficients.json`.

## Totaux et correction des histogrammes

| Groupe | Signes reconstruits | Simplexes | Positions | Coefficients positifs | Faces exclues |
|---|---:|---:|---:|---:|---:|
|g188|3|27|107580|86075|51|
|g190|6|75|317130|237352|147|
|g206|6|130|679800|591768|168|
|Total|15|232|1104510|915195|366|

Les faces nulles sont comptées par cellule, comme dans les certificats.

Les 57 cellules carrées, 45 cellules a=uv,b=v et 130 cellules a=u,b=uv
couvrent leurs domaines physiques avec le raccord diagonal décrit.
Les cinq signes négatifs impairs 189/191/193/207/209 étaient déjà exclus
par l’identité marginale −2q de MM74 ; les 15 obligations restantes
complètent donc les dix étiquettes sous le contrat annoncé.

Les résumés initiaux de découverte simplifiaient à tort certains témoins.
L’histogramme calculé depuis les sorties indépendantes, dans
`witness_histograms.json`, établit exactement :

- 188− : 13 masses douces cube001 directes et 9 masses line21 avec gradients ;
- 190− : 25 Ga directs et 2 masses douces cube001 directes ;
- 190+ : 2 Ga directs ;
- 191+ : 2 Ga directs et 1 masse douce cube001 directe ;
- 192− : 8 Ga directs et 22 masses avec gradients.

Au total, 39 Ga et 45 Gb directs, 34 masses directes et 114 masses avec
gradients. La prose du constructeur a été corrigée. Le certificat et
l’argument cellule par cellule demeurent ceux qui ont été vérifiés ; aucun
défaut mathématique n’a été trouvé.

## Mutations finales et conservation

Le rejeu final appelle les deux certificats g190 puis g206 et rejette
49 corruptions en 38,471328 s. Les attaques portent sur contextes, circuits,
signe de population, angles artificiellement identifiés, source et signe du
numérateur, multiplicateurs, listes rationnelles avec empreintes cohérentes,
degrés, sommets, inégalités, facettes, simplexes et faces nulles.
Les deux orientations triangulaires sont ciblées : omission, inversion et
remplacement des gradients originaux par ceux du ratio reparamétré. Les
diagonales 190/206 sont ciblées par suppression du domaine ou de la masse
supplémentaire, mauvaise union, omission de DL65 ou du témoin d’ordre.
Un prix dual altéré et une fausse dépendance aux prix libres sont rejetés.

Les six résultats scientifiques finaux conservent 52 entrées d’empreintes,
toutes conformes aux 13 dépendances distinctes courantes. Les listes de
coefficients sont des archives intégralement recalculées. Les journaux et
résultats initiaux sont conservés, ainsi que trois textes de code historique
dont les SHA reproduisent exactement les empreintes enregistrées.

Le gel autorisé porte sur ce sous-lot, ses preuves de portée et dépendances,
dans `manifest.json` (auto-exclu). Aucun lot antérieur n’est modifié ;
l’intégration des affirmations et le raccord global sont laissés à la racine.
