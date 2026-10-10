# Frontière n=m+3 : rigidité des coupures et optimum à trois tours

Date : 2026-10-10. Boucle bornée de recherche ; preuve analytique et revue
interne, originalité non établie. État lu au début : jalon suivant le commit
28d0a81. Ce fichier ne modifie aucune preuve des familles précédentes.

## 1. Modèle et deux conclusions

La source émet T copies d'un label uniforme parmi n=m+3 labels. Le simulateur
possède m états persistants, des noyaux `K_t(y,s'|s)` dépendant du temps, une
préparation fixée et aucun accès gratuit au passé. L'horloge et la lecture
finale du transcript sont externes. Il s'agit d'émissions sur transitions.
Les résultats portent sur la TV non conditionnée.

Deux résultats sont établis :

1. Pour T>=3, aucun simulateur ne couvre pleinement m+1 masses diagonales
   de valeur 1/n. Pourtant cette couverture est réalisable à T=2. La condition
   de capacité d'une seule coupure n'est donc pas suffisante à plusieurs tours.
2. Pour m>=2 et T=3, l'optimum global vaut

`E_(m+3,m,3)=(21*sqrt(21)-69)/(10*(m+3))`.                 (R4.1)

Pour m=1, la classe reste celle des produits indépendants et la formule CP
antérieure s'applique. Aucun optimum pour n=m+3,T>=4 n'est revendiqué ici.

## 2. Rigidité : m+1 labels pleins deviennent impossibles après une deuxième coupure

Par la forme normale de `partition_refresh.md`, les mots constants ont des
probabilités `q_i=a_i R_i`, où R_i est le produit des probabilités d'émission
utiles et les labels occupent au plus m groupes à chaque coupure.

Supposons que K=m+1 labels satisfassent q_i>=1/n. À une coupure, deux de ces
labels i,j occupent le même groupe. Alors `R_i+R_j<=1`. Les masses initiales
nécessaires vérifient

`sum_(labels pleins) a_i >= (1/n)*sum_i 1/R_i`
`                           >= (4+(m-1))/n = 1`.

La deuxième inégalité utilise `1/R_i+1/R_j>=4` pour la paire et R_k<=1 pour
les autres labels. Toutes les inégalités doivent donc être des égalités.
Il en résulte `R_i=R_j=1/2`, `R_k=1` pour les m-1 autres labels, et aucune
masse initiale disponible pour un autre label.

À la coupure choisie, les deux probabilités d'émission de i,j valent
exactement 1/2 : chacune est au moins son rendement, et leur somme est au
plus 1. Comme leur produit temporel vaut déjà 1/2, toutes leurs probabilités
d'émission aux autres coupures doivent être égales à 1.

Or chaque autre coupure doit également confondre deux des m+1 labels pleins.
Aucun label k de rendement 1 ne peut partager son groupe avec un autre label
plein : sa probabilité d'émission y est 1, laissant une probabilité nulle à
l'autre. La seule paire encore possible est donc i,j. Mais ces deux labels
devraient alors être émis avec probabilité 1 chacun depuis le même groupe,
ce qui contredit la normalisation. Dès T>=3, une autre coupure existe.

Cela interdit m+1 labels pleins, et a fortiori davantage. À T=2, en revanche,
une paire peut émettre indépendamment ses deux labels avec probabilités 1/2
et avoir masse totale 4/n ; m-1 singletons de masse 1/n complètent la loi.
Les m+1 diagonales valent alors toutes 1/n. Ainsi le coût local
`C_(m,2)(m+1)=m+3=n` est exactement réalisable à une coupure mais pas aux deux
coupures d'un horizon T>=3.

Ce résultat est une obstruction à la suffisance d'une **borne scalaire de
capacité par coupure**. Il n'est pas présenté comme un tenseur dont toutes les
matricisations auraient le rang non négatif requis mais aucune réalisation
commune : cette autre assertion n'est pas démontrée ici.

## 3. Réduction exhaustive à deux arêtes lorsque T=3

L'optimisation de l'initialisation possède un sommet avec des labels pleins,
au plus un partiel, et les autres ignorés. Un recouvrement strictement supérieur
à m/n est réalisable par une paire biaisée et des singletons. Le résultat
précédent impose donc exactement m labels pleins, un partiel et deux ignorés.

Supprimer les labels ignorés et renormaliser les groupes ne peut dégrader les
diagonales utiles. Il reste m+1 labels ; raffiner chaque partition en m groupes
permet de considérer une paire et m-1 singletons à chacune des deux coupures.
Un groupe de masse nulle reçoit une loi arbitraire sur son sous-groupe.
Chaque coupure est ainsi décrite par une arête entre deux labels. Un sommet
est le label partiel rare ; les m autres sont pleins.

Les deux arêtes sont identiques, incidentes au rare, en chemin passant par un
plein, disjointes, ou sans aucune incidence au rare. La classification suivante
est exhaustive, en omettant les cas nécessitant plus de labels qu'il n'y en a.

### Arêtes identiques : classe statique

La partition ne change pas. L'optimum de cette classe est majoré par l'optimum
latent fixe global de `round2_candidates.md`. Ici celui-ci a K=m labels pleins
et un partiel, puisque `C_(m,3)(m)=m` et `C_(m,3)(m+1)=m+7>n`.
Son gain au-dessus de m/n, multiplié par n, vaut

`n*F_static=(4^(1/3)-1)^3 < 27/125 < 4/15`.

La première borne suit de `4^(1/3)<8/5`.

### Chemin rare–plein–plein : borne 1/8

Après permutation des labels et éventuellement de l'ordre des coupures, les
rendements des trois labels affectés sont

`R_0=b`, `R_1=(1-b)*(1-c)`, `R_2=c`,

où 0,1 sont pleins et 2 est rare. Les m-2 autres pleins sont des singletons.
Le gain possible satisfait

`n*F=c*(5-1/b-1/((1-b)*(1-c)))`.

L'allocation aux pleins consomme les masses indiquées ; si le membre entre
parenthèses est négatif, cette saturation est impossible. Pour c<1,

`1/b+1/((1-b)*(1-c)) >= (1+1/sqrt(1-c))^2 >= 4+2*c`.

La première inégalité vient de Cauchy–Schwarz ; la seconde de
`(1-c)^(-1)>=1+c` et `(1-c)^(-1/2)>=1+c/2`. Ainsi

`n*F <= c*(1-2*c) <= 1/8 < 4/15`.

Les cas limites n'améliorent pas cette borne.

### Deux arêtes disjointes, dont une rare–plein

L'autre arête joint deux pleins et coûte au moins 4/n de masse initiale.
Le plein adjacent au rare a rendement b, et le rare rendement 1-b. Les
m-3 autres pleins coûtent 1/n chacun. D'où

`n*F <= (2-1/b)*(1-b) <= 3-2*sqrt(2) < 1/5 < 4/15`.

Le maximum du terme en b est atteint en b=1/sqrt(2). La borne stricte utilise
`sqrt(2)>7/5`.

### Aucune arête incidente au rare : saturation impossible

Si les deux arêtes sont disjointes, quatre pleins coûtent au moins 8/n, et
les autres au moins (m-4)/n : le total `(m+4)/n` dépasse 1.

Si elles sont identiques, les deux rendements concernés ont la forme
p_1*p_2 et (1-p_1)*(1-p_2). La normalisation géométrique permet de majorer ces
rendements par p^2 et (1-p)^2. Les deux masses initiales coûtent alors au
moins 8/n ; avec les m-2 autres pleins, le total dépasse encore 1.

Si elles forment un chemin de trois pleins, leur coût non normalisé est

`S=1/b+1/c+1/((1-b)*(1-c))`.

Poser z=(b+c)/2 donne `S>=2/z+1/(1-z)^2`. Cette quantité est strictement
supérieure à 6 : pour z<=1/3, le premier terme vaut au moins 6 ; pour
1/3<=z<=1/2, la somme vaut au moins 4+9/4 ; pour z>=1/2, elle est strictement
supérieure à 2+4. Les m-3 autres pleins coûtent au moins m-3, donc le coût
total dépasse m+3=n. Tous ces cas sont impossibles.

## 4. L'étoile gagne, et son optimum est exact

Il reste deux arêtes distinctes incidentes au rare, avec deux pleins actifs et
m-2 singletons. Écrivons b,c les probabilités données aux deux pleins. Les
masses initiales pleines imposent

`n*F=(5-1/b-1/c)*(1-b)*(1-c)`.

Le témoin b=c=3/5 donne `n*F=4/15`. Il bat strictement toutes les classes
écartées au §3, y compris l'optimum statique global. Le vrai optimum est donc
nécessairement une étoile.

Pour l'optimiser, poser `u=1/b-1`, `v=1/c-1`, `s=u+v`. Le gain vaut

`n*F=(3-s)*u*v/(1+s+u*v)`.

À s fixé dans [0,3], il croît en uv ; son maximum a donc u=v et b=c=t.
La fonction restante est `(5-2/t)*(1-t)^2`, avec 2/5<=t<=1. Sa dérivée a le
signe de `1+t-5*t^2`. Le maximum est atteint à

`t=(1+sqrt(21))/10`,
`n*F=(99-21*sqrt(21))/10`.

Puisque l'erreur est `3/n-F`, cela prouve (R4.1).

## 5. Témoin rationnel et portée

Pour n=5,m=2,T=3, prendre la même chaîne croisée que dans les jalons précédents,
avec les trois probabilités initiales égales à 1/3 et les deux biais 3/5.
Les deux autres labels sont ignorés. Sa diagonale vaut

`(1/5,4/75,1/5,0,0)`.

Son recouvrement vaut 34/75 et sa TV **41/75**. L'optimum réel est
`(21*sqrt(21)-69)/50`. Pour m>2, ajouter m-2 singletons de masse 1/n et donner
à chaque label actif la masse initiale 5/(3n) reproduit le même gain
normalisé : le témoin a erreur `41/(15*n)`.

La valeur optimale (R4.1) est irrationnelle, donc aucun noyau entièrement
rationnel sur cet horizon fini ne l'atteint ; des biais rationnels tendant
vers t l'approchent avec masses initiales rationnelles admissibles.
Le transfert modulaire de `partition_refresh.md` donne la même valeur sous
`inf_(UN Q) sup_(TOUTES politiques adaptatives)` pour l'interface contrôlée
spécifiée dans ce document.

La tentative d'imposer une étoile par le seul coût d'une paire pleine avait
échoué à n=m+3 : elle laissait une masse initiale positive. La classification
complète à deux coupures répare cet argument pour T=3, sans justifier son
extension à davantage de coupures. Pour T>=4, les graphes de paires possèdent
d'autres formes ; ce problème reste ouvert ici. Le mécanisme général mis en
évidence est la rigidité d'une borne saturée à une coupure, et son incompatibilité
avec une deuxième coupure au même budget. L'audit doit distinguer cette
obstruction, la classification présente et les résultats antérieurs.
