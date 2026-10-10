# Revue : préparations communes, capacité et réduction spectrale

10 octobre 2026. Cinquième jalon local, sixième boucle de recherche.
Objectif de percée majeure actif ; aucune priorité établie. Cette boucle
change l'information d'initialisation explicitement, dans la même source C3.

## Résultats démontrés et limites

Un canal E(s|i) encode la préparation dans m états ; un même E et les mêmes
noyaux Q conviennent à toutes les préparations. Q est initialisé par E#p,
pas par une loi indépendante de p. Aucun label ou aléa extérieur n'est
conservé après ce canal. Les noyaux joints et l'horloge externe restent ceux
du labo. Le minimax inclut toutes les politiques adaptatives modulaires.

La forme normale exige T partitions, initialisation comprise. La redirection
arrière domine d'abord tous les mots constants depuis chaque état initial ;
après choix d'un encodeur déterministe, l'élagage conserve seulement les
succès pertinents depuis cet encodeur. Cette distinction a été relue par
un agent indépendant ; aucune domination de toutes les lois n'est annoncée.

Résultats précis, avec s la probabilité minimale de reproduire tout le mot :

- Borne s<=exp(-TS/n), S=(m-r)qlogq+r(q+1)log(q+1), n=mq+r. Pour n>m,r>0,
  égalité exactement si n divise T r(q+1), par cycles rationnels.
- À n,m fixés, s/exp(-TS/n)=1-O(1/T). La correction peut être nulle ; les
  paramètres du modèle dépendent de T, et les constantes ne sont pas uniformes.
- Succès statique ceil(n/m)^(-T). Gain dynamique strict exactement si
  T>=2,n>m et m ne divise pas n. La construction décalée à T2 a norme
  strictement sous ceil(n/m), puis se prolonge à tous les horizons.
- T2 : optimum 1/min||A||_2², A entière non négative m×m de somme n.
  Pour n<2m, valeur1/[4cos²(pi/(ceil(n/(2m-n))+2))] ; forêts de chemins
  avec bipartition m:m, isolés permis. Pas d'unicité des graphes affirmée.
- m2,T2,tousn : n pair2q donne1/q² ; n impair2q+1 donne
  4/(1+sqrt(1+4q²))². Cas n<=m exacts séparément.
- n3,m2,tousT : comptes des trois paires équilibrés par convexité symétrique ;
  trois formules selon T modulo3. La symétrie complète des arêtes est propre
  à trois labels et ne se généralise pas automatiquement.

Ces résultats sont des preuves analytiques relues, pas des théorèmes compilés.
Les erreurs1-s peuvent tendre vers un ; le gain exponentiel asymptotique
porte sur le succès résiduel, pas sur un écart constant entre erreurs TV.

## Aléa commun : un autre contrat de mémoire

Une graine indépendante de la préparation, accessible à E et Q pendant tous
les tours et non comptée dans m, donne s=min(1,m/n), à tout horizon. Elle
permet d'interpréter les mêmes noms d'états selon le code sélectionné et
tient lieu de mémoire extérieure. Avec la préparation choisie après la graine,
l'ordre E_theta min_i remplace min_i E_theta et rétablit le succès privé s_*.
Cette séparation est un contrôle classique des ressources, pas un argument
pour offrir la graine gratuitement dans le modèle principal.

## Antériorité couvrante trouvée

L'audit `literature/round6.md` a lu des textes primaires de Frenkel–Weiner,
Lalonde–Mande–de Wolf et Bergou–Feldman–Hillery. Le rang non négatif du canal
vers un mot complet ne compte pas la mémoire séquentielle du décodeur ;
l'enveloppe convexe des canaux peut, elle aussi, introduire un aléa commun
absent du modèle. Les passages lus et les différences sont consignés.

Le pont spectral a ensuite conduit à un **antécédent couvrant** : Lu–Man,
*Connected Hypergraphs with Small Spectral Radius*, arXiv1402.5402v3,
définitions3–4 et lemmes3–4, preuves lues. Les poids d'émission sont leurs
poids d'incidence alpha-normaux. Tout calendrier se traduit en hypergraphe
T-parti T-uniforme ; l'outil spectral est donc connu pour tous les horizons,
pas uniquement pour T2. Les arêtes répétées et les poids d'exigence sont
vérifiés explicitement dans `partition_hypergraph_bridge.md`.

La convention locale Lambda utilise T devant le polynôme ; celle de Lu–Man
emploie T!, soit rho=(T-1)! Lambda. Pour les exigences d positives,
le succès normalisé est Lambda^(-T). Avec une partie initiale singleton,
on retrouve aussi le coût ancien C_P(d)=Lambda^T. À T2, les coefficients
pondérés sont A_ab=sum sqrt(d_e), entiers seulement quand d_e=1.

La formule n<2m utilise le minimum spectral classique du chemin, lu dans
Csikvári, *On a poset of trees*, cor4.8(a), p9, avec preuve et attribution
historique à Lovász–Pelikán1973. L'article original1973 est resté inaccessible ;
aucun contenu supplémentaire ne lui est attribué. Le pont et ce lemme ne
sont pas comptés comme découvertes nouvelles. La contribution éventuelle
reste l'identification opérationnelle et l'optimisation entière contrainte.

## Relectures et corrections

Relectures indépendantes dans cette session, sans expertise externe :
forme normale conditionnelle et quantificateurs ; dual sans H initial ;
stationnarité, limites et symétries ; construction bipartie et parité ;
formule2x2 ; extension pondérée du pont et positivité de son maximiseur.

Précisions intégrées après revue : h=0 pour n<=m ; ratio exact du cycle
séparé de sa borne1/a ; coefficients sqrt(d_e) à T2 ; d identiquement nul
traité par C(0)=0 ; composantes déconnectées traitées séparément sans emprunter
une assertion stricte d'un théorème qui demanderait des hypothèses en plus.

## Validation et intégration

`python3 -B reproduce.py` : **PASS, 101 tests en 3,542 s**, temps total **7,554 s**.
Journal `reports/round6_validation.log`. Les 16 nouveaux tests vérifient les
contrats communs, préparations omises, encodeurs invalides, mémoire cachée,
racines, Gram, graine et faux extrema adaptatifs.

Six modèles privés donnent **28 lois conditionnelles complètes** :15 pour
cycles/croisement,13 pour les modèles spectraux. Trois extrema contrôlés sont
calculés par une DP indépendante,820 nœuds par préparation. Un contre-exemple
à graine commune est archivé séparément, avec ses trois lois moyennées.

Les vérificateurs ne chargent ni src ni les générateurs ; le vérificateur
spectral réutilise le lecteur de lois de l'autre vérificateur. Les racines
sont encadrées à 80 bits, les calculs matriciels sont rationnels. L'optimalité
globale sur tous les graphes et transducteurs reste analytique. La reproduction
régénère les archives dans un dossier temporaire, compare leurs octets et
contrôle la provenance sans les réécrire.

Le noyau src et les anciens certificats sont inchangés. La commande racine
ajoute round6 ; seule son empreinte est actualisée dans le manifeste d'entropie
antérieur. Tous les contrôles des cinq premières boucles passent également.

Empreintes SHA256 :
- `certificate.json` :14035c4b0012e37084759772f627b8af1778e175d427fb59ec660c2db8d9a151
- `shared_seed_certificate.json` :6505474feb5b84ae1c9404551b7f8db8ff50b84d251e016e4c52203bc614d9d5
- `spectral_certificate.json` :cf52bd1bb4d5eb955a5961486fd458d050aafbfb26929402d80fca3269dcc25b
