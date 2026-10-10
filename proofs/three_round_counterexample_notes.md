# Trois tours, deux états : calendriers exacts et échec de la répétition

10 octobre 2026. Résultat fini certifié, sous les réductions analytiques déjà
prouvées. Aucune formule fermée du succès optimal, aucune nouveauté établie
et aucune formalisation compilée. Les calculs flottants ne sont employés
que pour proposer les poids des certificats rationnels.

## 1. Modèle et deux conjectures distinctes

La préparation ponctuelle i est lue une seule fois par un canal E(s|i)
vers m états. Un même E et un même transducteur Q conviennent à toutes les
préparations. Les émissions et transitions sont conjointes, dépendent du
temps connu et utilisent de l'aléa frais sans graine persistante extérieure.
Le succès est min_i Pr_Q(i^T|E(i)) ; l'erreur TV vaut un moins ce succès.
Le transfert modulaire conserve ces quantificateurs et place l'action avant
l'observation, comme dans `preparation_robust_encoding.md`.

La forme normale donne T partitions, celle de l'encodeur comprise. Dans
chaque bloc, les probabilités des labels somment à un. Le succès de chaque
label est le produit de ses T probabilités. Les lois de bloc restent libres
quand un calendrier est fixé.

Les deux questions testées sont :

1. Un calendrier optimal peut-il toujours avoir toutes ses partitions
   équilibrées, avec tailles de blocs différant d'au plus un ?
2. Répéter l'une des deux partitions d'un calendrier optimal à deux tours
   donne-t-il un calendrier optimal à trois tours, après réoptimisation
   complète de ses trois lois d'émission ?

Les cas (n,m,T)=(5,2,3) et (7,2,3) réfutent la seconde affirmation.
Ils ne réfutent pas la première : leurs calendriers optimaux de forme
normale sont tous équilibrés. Cette conclusion concerne les calendriers
de forme normale, pas les noyaux internes de chaque représentation optimale.

## 2. Classification finie obtenue

Avec deux états et trois tours, chaque label définit un mot de blocs
(a,b,c) dans {0,1}^3. Le tenseur d'incidence contient les huit nombres
entiers A_abc>=0, de somme n, dans l'ordre 000,001,...,111. Les labels
ayant le même mot restent distincts. Les zéros et les partitions à un seul
bloc sont inclus dans l'énumération.

Deux tenseurs équivalents par permutation des trois tours ou échange des
deux blocs à chaque tour ont le même optimum. Ce groupe possède 48 éléments.
La permutation des labels disparaît déjà dans leurs multiplicités.

| n | Tenseurs bruts | Types sous les 48 symétries | Types équilibrés | Type optimal unique |
|---:|---:|---:|---:|---|
| 5 | 792 | 32 | 7 | (0,0,0,2,1,1,1,0) |
| 7 | 3432 | 114 | 14 | (0,0,1,2,1,2,1,0) |

« Unique » signifie ici une seule orbite de calendriers, sans assertion
d'unicité des lois d'émission qui les optimisent.

Pour n=5, le calendrier indiqué admet un témoin entièrement rationnel de
succès

    4322781189/72332302300 > 59/1000.

Pour chacun des 31 autres types, le certificat prouve que toutes ses lois
d'émission ont un succès strictement inférieur à 59/1000. Pour n=7, le
témoin du calendrier indiqué donne

    93242088/4139133965 > 9/400,

et les 113 autres types sont tous strictement sous 9/400. Ces inégalités
strictes classent les calendriers globalement, malgré l'absence de valeur
fermée pour l'optimum du calendrier gagnant.

Les valeurs numériques suggérées pour ces deux optima sont respectivement
0,059782406354597 et 0,022539088551206. Ces décimales ne constituent pas
les conclusions exactes du certificat.

## 3. Contre-exemple à la répétition de deux tours

Pour n=2q+1 et m=2, `robust_two_state_two_round.md` prouve que toute matrice
optimale de deux partitions est, à permutations indépendantes près,

    [[1,q],[q,0]].

L'unicité de cette classe suit des inégalités strictes sur les marges non
équilibrées et de la stricte croissance de lambda(a) dans cette preuve.
Répéter la première partition produit le tenseur

    (1,0,q,0,0,q,0,0).

Répéter la seconde donne un tenseur équivalent, par transposition de la
matrice et permutation des tours. L'orbite est exclue par les certificats
ci-dessus pour q=2 et q=3, même en autorisant de nouvelles probabilités à
chaque occurrence de la partition répétée. Il s'agit donc d'un échec de
la répétition des partitions elles-mêmes, pas seulement d'un mauvais choix
de probabilités hérité du problème à deux tours.

La séparation ne réfute pas l'idée plus souple de garder les deux premières
partitions optimales puis de choisir librement une troisième partition :
les deux calendriers gagnants contiennent au moins une paire de partitions
dont la matrice d'intersection est optimale à deux tours.

## 4. Pourquoi les exclusions sont exactes

Fixer un tenseur A et donner à chacun des labels de cellule e un poids
entier k_e>=0. Poser W=sum_e A_e k_e>0 et, pour chaque bloc (t,b),

    M_(t,b)=sum_(e:e_t=b) A_e k_e.

Lorsque k_e>0, définir r_e=prod_t k_e/M_(t,e_t). Les poids normalisés
w_i=k_e/W donnent dans le dual entropique de
`robust_capacity_asymptotics.md` la borne

    s^W <= product_e r_e^(A_e k_e).                     (TC.1)

Les cellules de poids nul ne contribuent pas au produit. Tous les blocs
rencontrés par un label de poids positif ont une masse M positive. Les
poids nuls sont permis dans ce dual. Chaque exclusion vérifie exactement

    product_e r_e^(A_e k_e) < threshold^W

en arithmétique rationnelle Python, sans logarithme ni approximation.
Cela exclut toutes les lois de bloc du calendrier, pas seulement une grille.

Pour le calendrier gagnant, les k_e sont positifs sur toutes les cellules
occupées et b_t(i)=k_e/M_(t,e_t) donne directement des lois de bloc
normalisées. Le minimum de leurs produits est le succès rationnel annoncé.

## 5. Couverture, commandes et fichiers

Le programme `experiments/round11_counterexamples/explore.py` énumère les
compositions de n en huit parties et prend le représentant minimal sous
les 48 symétries. Il optimise ensuite numériquement le polynôme spectral
par mises à jour successives des trois parties. Ses bornes flottantes et
ses critères d'arrêt ne servent pas de preuve.

Le vérificateur `experiments/round11_counterexamples/certify.py` n'importe
ni cet optimiseur ni sa fonction de couverture. Il régénère les tenseurs
par les séparateurs de la formule étoiles-et-barres, recalcule les orbites,
vérifie que chaque type non gagnant apparaît exactement une fois, puis
recalcule les lois et chaque inégalité (TC.1). Le mode de construction
utilise le flottant uniquement pour proposer des poids entiers, avant de
leur faire subir le même contrôle exact.

Commandes exécutées, un processus à la fois :

```sh
python3 experiments/round11_counterexamples/explore.py
python3 experiments/round11_counterexamples/certify.py --build
python3 experiments/round11_counterexamples/certify.py
```

Les 146 types, dont 144 exclus strictement, sont conservés dans
`certificate.json`. Les probabilités exactes du témoin et les poids duaux
de chaque concurrent y sont explicites. `exploration.json` conserve les
valeurs flottantes, paramètres et compteurs ; `manifest.json` conserve les
empreintes SHA-256 des programmes et archives. La construction et sa
vérification exacte initiale ont pris moins d'une seconde dans cet
environnement ; aucune expérience n'a approché la limite de 600 secondes.

## 6. Question universelle restante et piste des collisions

La classification finie ne prouve pas l'équilibre pour tous n,m,T. Une
prochaine question structurelle précise est de déterminer si, à T=3,
l'équilibre des tailles de blocs est toujours réalisable par un optimum,
ou de produire un calendrier strictement meilleur que tous les équilibrés.
La répétition de l'optimum à deux tours est déjà exclue comme méthode
universelle, mais une extension choisissant librement les partitions
supplémentaires reste compatible avec ces deux exemples.

Une réduction analytique complémentaire proposée dans la même boucle
est valide : après raffinement à m blocs, une émission dans un bloc B de
taille k, de probabilités p_i, peut être remplacée par k−1 collisions
centre–feuille. Une feuille i reçoit p_i et le centre reçoit 1−p_i.
Le produit du centre satisfait product_i(1−p_i)>=1−sum_i p_i=p_c,
tandis que le succès de chaque feuille est préservé. Par conséquent

    s(n,m,T) <= s(n,n−1,T(n−m)).

Cela donne un graphe de D=T(n−m) collisions sur les n labels. Tout cycle,
y compris deux arêtes parallèles, force un succès au plus 1/4 : le produit
des deux probabilités de chaque arête est au plus 1/4, puis on prend la
moyenne géométrique des succès des sommets du cycle. Les autres facteurs
sont au plus un. Ainsi D>=n implique s<=1/4.

Pour D<n, la classification optimale des arbres et sa réalisation par
coloriage des chemins sont traitées séparément dans la preuve de
construction de cette boucle. Cette piste ne dépend pas de l'énumération
ci-dessus et n'est pas incorporée aux certificats de calendrier de ce fichier.
