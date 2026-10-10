# Revue contradictoire de la boucle quinze

10 octobre 2026, base `41816fc`. Relecture interne des preuves EC, ES et
EL, du constructeur et du vérificateur ; tests ciblés exécutés. La
validation globale était en cours lors de cette revue initiale ; son
résultat final, ajouté après exécution, se trouve en section8. Cette revue n'est ni une expertise externe, ni une
formalisation compilée, ni une certification de priorité scientifique.

## 1. Résultat examiné et contrat conservé

Les preuves portent sur le contrat robuste : UN encodeur lit une
préparation parmi n labels une seule fois ; UN transducteur sert TOUTES
les préparations et politiques adaptatives. L'action précède l'émission,
la réponse cible est i+u modulo n, l'heure est externe et les m états
comptent toute mémoire persistante avant et après chaque émission.
Aucune graine persistante extérieure ni relecture gratuite du label
n'est fournie. La forme normale donne T partitions et un tenseur entier
non négatif A de format m^T et de masse n. Son succès optimal est
nu(A)^(-T), avec la norme multilinéaire lT de GH ; l'erreur TV minimax
vaut un moins ce succès.

Fixer m,T>=2 et 0<r<m, puis faire tendre q vers l'infini dans n=mq+r.
[EC](../proofs/eventual_layer_construction.md) construit un tenseur
entier dont la norme excède la relaxation GH d'au plus C/q³, avec C
et un seuil de construction explicites. [ES](../proofs/eventual_integer_structure.md)
en déduit que TOUS les minimiseurs entiers ont éventuellement leurs
marges q/q+1 et leur support dans les deux couches centrales GH.
[EL](../proofs/eventual_layer_counterexamples.md) précise les cas limites,
le coût de sécante et la finitude des profils centrés de degrés.

Les quantificateurs fixent m,T,r AVANT q. Le seuil de structure éventuelle
n'est pas annoncé minimal ; EC donne un seuil de construction explicite
et grossier, pas une formule exacte de l'optimum entier à tout q.

## 2. Construction EC : points contrôlés

La construction prend les planchers des poids de C_* cellule par cellule
sur les deux couches complètes. Les degrés de cette partie entière sont
uniformes dans chaque groupe bas/haut ; les déficits jusqu'à q et q+1
sont donc des entiers non négatifs. Le compteur cyclique des modes hauts
CONTINUE entre les deux couches du résidu. Son total est T r d_R, ce
qui donne exactement r d_R occurrences hautes par mode ; l'affectation
cyclique aux états donne ensuite les marges individuelles exactes.

Les cas résidu nul, k=0 et k=T-1 sont couverts. Le défaut par cellule est
borné indépendamment de q. Le gradient résiduel au vecteur GH est
proportionnel à (z_q-1) fois un défaut de degré borné, donc O(1/q).
La stabilité AM–GM et la connexité d'une couche dominante complète
fournissent une perte quadratique globale de taille q, jusqu'au bord
des simplexes. Cela donne O(q^-3), sans supposer que le maximiseur du
tenseur arrondi reste dans un voisinage choisi à l'avance.

La constante a été recalculée : avec les notations EC, elle vaut
64 M m² N²(N-1)R². Le contrôle z_q<1+1/q et les facteurs des estimations
EC.14–19 sont cohérents. Aucun défaut n'a été identifié dans cette revue.

### Dégénérescence réelle, mais cas exact

Pour T>=3, une couche complète intérieure j contient toutes les arêtes
de cooccurrence bas_s–haut_t avec s!=t. Des chemins explicites relient
tous les états, y compris quand l ou r vaut1. Si Tr/m est entier, la
couche supérieure peut avoir une masse constante ; la couche dominante
intérieure suffit à la courbure.

Pour T=2,r=m/2, la couche dominante1 a réellement deux composantes et
une direction tangente de courbure nulle. Il serait faux d'appliquer la
preuve de connexité sans exception. Les conditions GH sont cependant
satisfaites pour tout q dans cette branche : un tenseur entier atteint
exactement la relaxation. Cette exception est donc traitée par égalité,
et non dissimulée dans une constante de courbure prétendument positive.

## 3. Structure ES : aucune hypothèse préalable sur les concurrents

Le contrôle par power mean, combiné à EC, borne les déviations de toutes
les marges indépendamment de q. Le lissage entier canonique appartient
alors à un ensemble fini de matrices bistochastiques. Si une colonne de
lissage mélange les futurs groupes hauts et bas, Jensen perd un ordre
q^-2 sur le vecteur, donc q^-1 sur la norme. Cette perte est incompatible
avec l'écart O(q^-3) du témoin EC.

Si les groupes sont préservés, leurs sommes de marges sont exactement
celles de GH. Elles suffisent à appliquer la sécante AVANT de connaître
les marges individuelles. Pour tout indice extérieur j,

    z^j-z^k-(j-k)(z^(k+1)-z^k)>=(z-1)².

La récurrence des défauts prouve cette inégalité également à k=0 et
k=T-1. EL établit q(z_q-1)->c>0 à m,T,r fixés ; une unité entière hors
couches coûte donc au moins c_out/q². Elle est exclue face à EC.

Enfin, un sommet bas de degré au moins q+1 ou un sommet haut de degré au
plus q donne un gradient tangent uniformément séparé de zéro au point
GH. Une perturbation admissible de taille O(1/q), avec Hessienne bornée
par O(q) sur un compact intérieur, améliore la norme d'un ordre q^-1.
C'est encore incompatible avec EC. Les sommes de groupes imposent donc
les marges individuelles exactes. Cette chaîne couvre tous les
concurrents, sans supposer leur symétrie, connexité ou support central.
La relecture intégrale n'a pas identifié de défaut dans ces étapes.

## 4. Deux limites à ne pas effacer

L'extension uniforme en horizon de certains lemmes est fausse. Avec
m=2,r=1,n=T=2q+1, le plancher exact GH vaut q+1, alors que
floor(Tr/m)=q. De plus z_q=((q+1)/q)^(1/(2q+1)), donc z_q-1 est
équivalent à 1/(2q²) : le coût élémentaire devient d'ordre q^-4.
Cet exemple réfute la stabilisation et le coût q^-2 UNIFORMES EN T ;
il ne réfute pas ES, dont T est fixé.

Le corollaire EL borne les écarts des degrés individuels de couche par
rapport à ceux de GH pour TOUS les minimiseurs éventuels. Ces écarts
appartiennent à un réseau rationnel fixe, donc leurs profils CENTRES
forment un ensemble fini indépendant de q. Les profils absolus croissent
avec q ; plusieurs tenseurs peuvent partager le même profil. On n'en
conclut ni un nombre borné de tenseurs, ni leur classification interne,
ni les constantes exactes de leurs écarts spectraux.

## 5. Constructeur, vérificateur et données exactes

Le code [build.py](../experiments/round15_construction/build.py) a été
relu : bibliothèque standard, fractions exactes, planchers de toutes
les cellules autorisées, compteur continu et affectations d'états
conformes à EC. La bissection conserve deux signes stricts, y compris
si une racine dyadique est rencontrée. Le CLI borne le calcul à590s et
refuse un dossier de sortie existant. Aucun appel au vérificateur ni
au noyau src n'intervient dans la construction.

Le [vérificateur séparé](../certificates/eventual_layer_models.py) a été
relu intégralement. Il reconstruit les cellules autorisées et leurs
multiplicités depuis les planchers et le résidu, sans importer le
constructeur. Il impose la couverture lexicographique des cellules
positives et des intervalles de labels, recalcule les marges, les degrés
de couche, le défaut maximal Y COMPRIS aux cellules autorisées absentes,
les masses de blocs, probabilités par label et produits constants.
Il contrôle la normalisation comprimée, les signes de racine, les bornes
Rayleigh et Collatz, les constantes EC et le contrat opérationnel.
Aucun faux positif n'a été identifié lors de cette revue.

Les 26 modèles couvrent treize triplets (m,T,r), chacun en q=Q et q=10Q.
Le résultat exact est :

- 954 cellules de multiplicité positive ;
- 52 482 labels représentés par ces multiplicités ;
- 718 lignes résiduelles ;
- 278 noyaux temporels par état courant.

Les labels de la partie complète ne sont pas développés. Les n^T mots
ni toutes les politiques adaptatives ne sont pas énumérés ; la portée
opérationnelle universelle utilise la réduction analytique déjà prouvée.
Le [rapport de construction](../experiments/round15_construction/RESULTS.md)
consigne zéro échec et une reproduction temporaire aux octets identiques.
Cette reproduction de génération est distincte de la vérification
mathématique indépendante exécutée ici.

## 6. Tests de corruption exécutés

Commande locale :

```text
python3 -m unittest discover -s tests -p test_eventual_layer_models.py -v
```

Les **26 tests passent en 0,483s**. Ils comprennent une vérification
complète de l'archive, puis des sous-documents d'un modèle pour limiter
le coût des corruptions. Aucun constructeur n'est appelé par les tests.
Les rejets ciblent contrat avec mémoire extérieure, marges changées,
résidu faux ou hors couches, état hors mémoire comptée, multiplicité,
intervalles de labels chevauchants, cellule positive omise, planchers,
fractions de transition, produits constants, bornes de norme, constantes,
défauts, doublon de modèle, champs inconnus et types float/bool numériques.

Le test de racine ne se limite pas à falsifier un signe enregistré : il
déplace l'intervalle de sa largeur vers la droite et recalcule honnêtement
GH.4 aux deux bornes. La largeur reste correcte, mais les deux valeurs
sont négatives ; le vérificateur rejette cet encadrement invalide.

Empreintes SHA256 relevées pour cette revue :

```text
archive/certificate.json
0110f1e237d7faa89ea4098bfd0da9cd5ffd83b23b71740d29df7a9e82a2ab77
certificates/eventual_layer_models.py
4ef0300cc5f097faf23a4b58d44d9ae6b37c476e3876c09d53326ade56d918b8
tests/test_eventual_layer_models.py
08723ad55c1c12e9f75dd927a3f3f9c40a6788c1894a4f2eb5fd742e0684239d
```

## 7. Certification finie et conclusion analytique

Les fractions archivées donnent des modèles réalisables à poids1 et z.
Leurs produits de probabilités sont exacts ; ces poids ne sont pas
annoncés optimaux. Le champ C/q³ est recalculé à partir de la formule EC,
mais cela ne constitue pas une vérification numérique du théorème général.
L'écart O(q^-3) porte sur la norme OPTIMISEE du tenseur construit, et non
sur une telle précision de succès pour ces noyaux particuliers. Les
certificats ne prouvent donc pas ES ni sa portée sur tous les q.

Selon le [compte rendu de l'agent d'antériorité](../literature/round15.md),
les outils proches précisément relus comprennent Ben-Shimon–Eisner–Hoory
pour la relaxation matricielle, Cook–Gerards–Schrijver–Tardos pour la
proximité entière et Aldaz pour la stabilité AM–GM. Le résultat récent
sur stabilité tensorielle à couplage borné traite un maximum dans une
autre famille. L'audit limité n'a pas identifié de passage couvrant la
combinaison EC/ES à T>=3 ; ce constat n'établit ni absence dans toute la
littérature, ni nouveauté, ni importance scientifique majeure. Il s'agit
d'un travail d'agent dans cette session, pas d'un deuxième audit externe.

La preuve analytique relue et la vérification rationnelle sont des niveaux
de garantie distincts. Aucune formalisation compilée n'est annoncée. La
frontière reste la classification à l'intérieur des deux couches et les
écarts spectraux exacts dans les classes obstructives générales. Le
résultat global de validation est rapporté séparément ci-dessous.


## 8. Validation globale ajoutée après exécution

`python3 -B reproduce.py` termine avec code0 : 256 tests PASS en
49,629 s et toutes les reproductions exactes PASS ; durée totale
120,927 s. Voir [le journal complet](round15_validation.log).
La première reproduction round15 a réussi en 0,257 s ; quatre sources
et neuf archives ont leurs empreintes inchangées, et les certificats
régénérés ont les mêmes octets. Les 74 affirmations renvoient à204
fichiers présents. Aucun calcul ne reste en arrière-plan. Ces contrôles
n'élèvent pas la preuve analytique au rang de formalisation compilée.
