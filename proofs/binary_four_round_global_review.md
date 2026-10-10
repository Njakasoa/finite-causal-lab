# Revue indépendante de l'optimum global à deux états et quatre tours

10 octobre 2026, boucle quatorze. Revue analytique intégrale de
`binary_four_round_global.md`, 168 lignes, SHA-256 :

    d034cb2b323f54a936b90d34f65e3cf75f3a906005e91dcd76651dfca3ad5fae

Le lemme `binary_four_round_balance.md` a également été relu en entier.
La construction centrale avait déjà fait l'objet d'une relecture
intégrale séparée ; les notes d'exclusion FL ont été rédigées ici puis
contrôlées indépendamment par construction et root.

**Conclusion : aucune erreur identifiée.** Les petits cas ont été
recalculés indépendamment en fractions exactes depuis les cellules,
sans importer un générateur, un vérificateur ou les archives. La preuve
globale ne dépend pas d'une énumération. Cette revue n'est pas une
formalisation compilée et n'établit aucune priorité. Fichier gelé.

## 1. Équilibre des marges et assemblage universel

Dans FB, les quatre rapports de Collatz ont le bon dénominateur X_v³.
La majoration par AM–GM utilise une masse quatrième totale quatre,
donc aucun facteur supplémentaire n'est perdu. Avec w=2q+1, le nombre
K vaut (2w²+3)/(4w) ; les deux numérateurs polynomiaux de FB.4
correspondent bien aux différences K−L et K−H et sont positifs pour q>=2.

La borne obtenue en ne faisant varier qu'un mode est bien
[(d_0^(4/3)+d_1^(4/3))/2]^(3/4). La dérivée quatrième du moyen
symétrique H_(4/3) est au moins 40/81, donnant le coefficient 5/243.
Le Taylor opposé donne 1/162. Leur comparaison stricte justifie FB.7,
y compris le bord par continuité. Pour q=1, les comptes de paires
(2,1,1) donnent au pire trois collisions, donc succès au moins 1/8,
strictement meilleur que ce que permet une marge (0,3).

FB couvre ainsi tous les tenseurs entiers, y compris les blocs vides.
Après orientation, FL exclut toutes les cellules extérieures pour q>=4.
FG.4 et les témoins de la section 3 excluent celles-ci pour q=1,2,3.
Chaque exclusion est STRICTE par comparaison à un tenseur entier
admissible, sans supposer ce témoin déjà optimal.

La construction classe ensuite tous les tenseurs des couches restantes :
triples égaux strictement exclus, paramètre w>0 strictement exclu,
et tous les partages croisés u+v=q−1 de même norme. Cela établit
l'exhaustivité de FG.1, et pas seulement l'existence d'un minimiseur
dans cette famille. L'équivalence entre paramètres est exactement
{u,v}, d'où floor((q−1)/2)+1 orbites. Le passage des modes 1,...,4
de la construction aux modes 0,...,3 de FG est cohérent.

Pour n pair, le tuple uniforme donne nu>=q, l'égalité dans la borne
de marge impose (q,q) dans chaque mode, et Collatz au vecteur constant
prouve la réciproque. Les cas n<=2 sont correctement distingués.

## 2. Petits cas : reconstruction des témoins et exclusions

Pour FG.1 avec u=0, les masses des blocs bas/hauts recalculées sont :

| q | Modes 0 et 1 | Modes 2 et 3 |
|---:|---|---|
| 1 | (25,41) | (16,50) |
| 2 | (62,90) | (57,95) |
| 3 | (207,273) | (200,280) |

Le produit des quatre probabilités normalisées a été recalculé label
par label. Les huit fractions distinctes concordent avec les trois
lignes de FG. Toutes les différences aux seuils et les trois entiers
d'exclusion concordent également :

| q | Différences positives aux seuils | Entier positif d'exclusion |
|---:|---|---:|
| 1 | 77 ; 8 | 1141068068380 |
| 2 | 3680575 ; 32551900 ; 13938500 | 109748683535120000 |
| 3 | 4572500 ; 2876194000 ; 50694571600 | 1049874622473669820896 |

Pour chaque q, on a donc exactement

    minimum des produits du témoin > t > C_q(z)^(-4).

FG.4 n'utilise pas une approximation du maximiseur du relaxé : toute
valeur rationnelle z>1 y est admissible. La masse entière extérieure
donne bien au moins une unité de défaut de sécante. L'exclusion porte
sur tous les concurrents équilibrés concernés, sans liste à énumérer.

Voici le calcul indépendant exécuté avec Python standard, un processus,
sans écriture de données ni import du code du laboratoire :

```python
from fractions import Fraction as F
from math import prod

cases = [(1,16,1,25,F(3,20),F(6,5)),
         (2,28,29,33,F(233,10000),F(10,9)),
         (3,66,67,73,F(1591,250000),F(14,13))]
for q,X,C,Y,t,z in cases:
    cells = [({0,1},X,'special')]
    cells += [({0,3},C,'cross')] * (q-1)
    cells += [({1,2},C,'cross')] * (q-1)
    cells += [({0,2,3},Y,'triple'), ({1,2,3},Y,'triple')]
    masses = [[sum(w for e,w,_ in cells if int(i in e)==bit)
               for bit in (0,1)] for i in range(4)]
    products = {}
    for e,w,kind in cells:
        p = prod(F(w,masses[i][int(i in e)]) for i in range(4))
        assert kind not in products or products[kind] == p
        products[kind] = p
    border = ((2*q-1)*z**2+2*z**3+z*(z-1)**2)/(1+z**4)
    differences = [p.numerator*t.denominator-p.denominator*t.numerator
                   for p in products.values()]
    exclusion = t.numerator*border.numerator**4-t.denominator*border.denominator**4
    assert min(products.values()) > t > 1/border**4
    print(q, masses, products, differences, border, exclusion)
```

Cette vérification ponctuelle contrôle les témoins écrits. La validité
pour tous q>=4 provient de FL, et celle de FG.4 pour tous les concurrents
provient de son argument analytique, pas de cette commande.

## 3. Valeur exacte, quantificateurs et mémoire

La racine scalaire de FG.2 est recherchée seulement dans (1,rho), où
N(y)>0. L'unicité y est justifiée par monotonie opposée et signes aux
extrémités. On ne déduit rien des éventuelles autres racines du polynôme.
Les produits des poids x,1,y et les équations stationnaires du quotient
ont été vérifiés dans la revue de construction. Le cas q=1 donne bien
2/(9+sqrt(17))=(9−sqrt(17))/32.

La classification porte sur les calendriers de la forme normale.
Elle ne prétend pas classifier tous les encodeurs et noyaux réalisateurs.
Leur valeur optimale concerne cependant tous les noyaux admis, grâce
à la réduction robuste préalable. L'encodeur est commun aux préparations,
et les noyaux sont communs aux politiques. Une émission et sa transition
forment un seul noyau joint ; aucun label supplémentaire ne doit être
conservé entre les tours. Deux états persistants et le temps externe
suffisent à la construction.

Le transfert modulaire reste causal. Il s'applique à chaque préparation
ponctuelle, puis aux mélanges par convexité de TV ; il traite chaque
politique déterministe, puis l'aléa privé indépendant du testeur par
conditionnement. Ignorer l'action initiale modifie seulement le premier
décodage. L'absence de graine persistante extérieure est conservée.
Les approximants rationnels positifs ne constituent pas une affirmation
d'atteinte rationnelle du maximum réel.

## 4. Contrôle de lecture du constructeur

`../experiments/round14_models/build.py` a aussi été relu intégralement,
sans exécution ni modification. Aucune erreur identifiée. Les extrémités
du premier encadrement gardent N>0 du côté admissible et les signes du
polynôme ; la bisection reste ensuite dans cette région. Le cas h=0
emploie correctement 16−2y⁴−y⁸. Les cellules, poids, probabilités,
états initiaux et transitions coïncident avec le contrat annoncé.

Le quotient de Rayleigh à r=xy,s=y est inférieur ou égal à L_q.
Son inverse quatrième est donc une borne supérieure du succès optimal
GLOBAL en utilisant FG, comme annoncé dans la portée du certificat.
Il ne serait pas à lui seul une preuve de l'optimalité de la famille.
Le minimum des produits rationnels fournit la borne réalisable opposée.
Ce contrôle de lecture ne remplace pas le vérificateur indépendant.

## 5. Statut scientifique

La présente revue valide l'assemblage analytique à deux états et quatre
tours dans le modèle fixé. Elle ne résout pas les autres horizons ni
les classes obstructives générales de GH. L'audit primaire borné de
`../literature/round14.md` attribue les outils utilisés ; il ne certifie
ni absence d'antécédent, ni priorité, ni importance scientifique majeure.
