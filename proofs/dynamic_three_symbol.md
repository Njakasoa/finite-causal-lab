# Optimum exact : trois copies d'un label uniforme, HMM à deux états

Date : 2026-10-10. Statut : preuve analytique avec revue interne de la même
session. Nouveauté non établie ; audit primaire requis. Cette preuve complète
la séparation rationnelle de `round2_candidates.md` en déterminant l'optimum
sur **tous** les HMM à deux états, y compris les noyaux stochastiques et
l'initialisation aléatoire admissibles.

## 1. Modèle et résultat

La source émet `(X,X,X)`, avec X uniforme sur {0,1,2}. L'interface possède une
seule action ; le transcript est le triplet des observations. Un simulateur
est un transducteur classique à au plus deux états persistants, noyaux
dépendant du temps `K_t(y,s'|s)` et préparation fixée. Son état initial peut être
aléatoire ; cette randomisation ne crée aucune graine supplémentaire accessible
ensuite. Les observations précédentes ne sont pas fournies gratuitement aux
noyaux. L'horloge et la lecture finale du transcript sont externes au compte
des états. La distance est la TV de la loi complète non conditionnée.

**Théorème.** Pour les paramètres réels,

`min_(Q HMM à deux états) TV(D,Q) = (13*sqrt(13)-41)/18`.

Cette valeur est environ 0,326231. Avec des noyaux entièrement rationnels,
c'est un infimum non atteint. Un témoin rationnel simple a erreur 47/144.
L'optimum parmi les mémoires latentes fixes à deux valeurs est strictement
supérieur et vaut `2^(2/3)-2^(1/3)`.

## 2. Réduction de tous les HMM à deux partitions

On peut choisir un optimum dont l'état après l'émission du label i au tour 1
est une fonction g(i), et dont l'état après ce label au tour 2 est une fonction
f(i). En outre, les émissions du tour 2 depuis l'état s sont supportées par
`{i:g(i)=s}`, et les émissions du tour 3 par `{i:f(i)=s}`. Voici la preuve
spécialisée, indépendante de l'assertion générale de `partition_refresh.md`.

Fixons les distributions terminales `C_s(i)`. Pour chaque label i, choisissons
`f(i)` maximisant C_s(i). Au tour 2, depuis chaque état courant s, gardons la
probabilité totale d'émettre i, mais envoyons tout ce flux vers f(i). Les
noyaux restent normalisés. Pour chaque mot constant iii, son flux au dernier
tour a ainsi une probabilité de succès au moins aussi grande ; aucune autre
masse diagonale ne diminue.

Après cette modification, depuis chaque état s au début du tour 2, notons
V_s(i) la probabilité d'émettre encore ii. Au tour 1, gardons la probabilité
marginale a_i d'émettre i mais envoyons tout ce flux vers un état g(i)
maximisant V_s(i). Cela est permis même si l'état initial était aléatoire :
on agrège son premier noyau et sa distribution initiale. Toutes les masses
diagonales augmentent ou restent constantes.

Enfin, toute probabilité du tour 2 d'émettre i depuis un état différent de
g(i) ne contribue à aucun mot constant. Redistribuons ces probabilités sur les
labels j tels que g(j)=s ; pour les groupes non vides, cela augmente seulement
les facteurs utiles aux mots constants. Un groupe vide peut avoir un noyau
arbitraire. Appliquons la même opération au tour 3 avec f. Les états suivant
une émission continuent d'être respectivement g(i) et f(i). Nous obtenons le
modèle de partitions annoncé, dont la diagonale domine celle du modèle initial.

Le recouvrement avec D est `sum_i min(1/3,Q(iii))`, donc une domination
composante par composante de la diagonale ne peut dégrader l'objectif. Cette
réduction couvre ainsi les optima globaux, sans postuler des partitions avant
l'optimisation. L'espace des paramètres HMM à état borné est compact et la TV
continue, donc un optimum existe.

## 3. Classification des partitions

Une partition de trois labels en au plus deux groupes est soit constante,
soit constituée d'une paire et d'un singleton.

Si l'une des deux partitions est constante, la loi est un produit à cette
coupure. Écrivons les masses diagonales sous la forme `a_i b_i`, avec
`sum_i a_i<=1` et `sum_i b_i<=1`, en regroupant les observations de part et
d'autre de la coupure. Alors

`sum_i min(1/3,a_i*b_i) <= (1/sqrt(3))*sum_i sqrt(a_i*b_i)`
`                         <= 1/sqrt(3) < 2/3`,

par Cauchy–Schwarz. Ces partitions ne peuvent battre un recouvrement 2/3.

Si les deux partitions non constantes sont identiques, l'état ne change pas
sur les supports utiles. La loi est un mélange de deux produits à supports
disjoints, et son meilleur recouvrement est celui de `round2_candidates.md`.

Si les partitions sont non constantes et différentes, à une permutation des
labels près, elles sont

`g : {0,1} | {2}`, `f : {0} | {1,2}`.

Le modèle utile est alors entièrement décrit par une loi initiale
`a0+a1+a2=1` et deux paramètres b,c dans [0,1]. Sa diagonale est

`q0=a0*b`, `q1=a1*(1-b)*(1-c)`, `q2=a2*c`.                 (D3.1)

Tous les modèles de cette forme sont réalisables avec deux états : depuis le
premier groupe, émettre 0 avec probabilité b ou 1 avec 1-b ; le singleton
émet 2. Après la deuxième émission, le singleton 0 émet encore 0, tandis que
le groupe {1,2} émet 2 avec probabilité c et 1 avec 1-c.

## 4. Optimisation exacte de la classe croisée

À b,c fixés, écrivons les rendements

`k0=b`, `k1=(1-b)*(1-c)`, `k2=c`.

Optimiser `sum_i min(1/3,a_i*k_i)` en a est un problème de sac à dos fractionnaire :
allouer la masse initiale aux rendements les plus élevés, sans bénéfice au-delà
de chaque plafond 1/3. Un optimum peut être choisi avec tous les termes sauf
au plus un à 0 ou au plafond. Formellement, remplacer a_i par la masse utile
`z_i=min(1/3,a_i*k_i)` donne le programme linéaire

`max sum_i z_i`, sous `0<=z_i<=1/3`, `sum_(k_i>0) z_i/k_i<=1`,

et z_i=0 lorsque k_i=0. Un optimum est atteint en un sommet, avec au plus une
coordonnée strictement intermédiaire.

Tout optimum de recouvrement strictement supérieur à 2/3 doit donc saturer au
moins deux plafonds. Mais une paire comprenant le rendement central k1 est
impossible : `k1+b<=1` et `k1+c<=1`. Pour deux rendements positifs k,k' de somme
au plus 1, saturer les deux plafonds demanderait une masse initiale

`1/(3k)+1/(3k') >= 4/(3*(k+k')) >= 4/3 > 1`.

Si l'un des rendements est nul, c'est également impossible. Les deux plafonds
saturés sont donc les extrémités q0=q2=1/3. Toute la masse initiale restante
va au rendement central ; si aucune ne reste, le recouvrement vaut seulement
2/3. La masse diagonale centrale maximale est ainsi

`F(b,c)=(1-1/(3b)-1/(3c))*(1-b)*(1-c)`,

sur `b,c>0`, `1/b+1/c<=3`. Elle ne peut atteindre 1/3, car cela saturerait une
paire de plafonds déjà exclue. L'optimum recherché dans cette classe est
`2/3+max F` ; les paramètres incapables de saturer les deux extrémités ne
peuvent produire un optimum de recouvrement supérieur à 2/3.

Posons `u=1/b-1`, `v=1/c-1`, `s=u+v`. Alors u,v>=0, s<=1 et

`F=(1-s)*u*v / (3*(1+s+u*v))`.

À s fixé, cette expression est croissante en uv. Comme `uv<=s^2/4`, elle est
maximale pour u=v, donc b=c. L'optimisation se réduit à

`max_(0<=s<=1) h(s)`, `h(s)=s^2*(1-s)/(3*(s+2)^2)`.

Sa dérivée est

`h'(s)=s*(4-6s-s^2)/(3*(s+2)^3)`.

Elle est positive avant `s=sqrt(13)-3` et négative ensuite. Les extrémités
donnent zéro. Le maximum global est donc atteint en

`t=b=c=(1+sqrt(13))/6`,
`a0=a2=1/(3t)=(sqrt(13)-1)/6`,
`a1=(4-sqrt(13))/3`.

Ces paramètres sont positifs et normalisés. La masse centrale est

`F_max=(47-13*sqrt(13))/18`.

Le recouvrement optimal croisé vaut `2/3+F_max`, et son erreur vaut donc
`(13*sqrt(13)-41)/18`.

## 5. Comparaison globale, rationalité et contrôle des ressources

La classe croisée contient le témoin rationnel `b=c=3/4`,
`a0=a2=4/9`, `a1=1/9`. Son erreur est 47/144, strictement inférieure à l'optimum
latent fixe : avec r=2^(1/3),

`r^2-r > (34/27)^2-34/27 = 238/729 > 47/144`.

La première inégalité suit de `34^3<2*27^3` et de la monotonie de x^2-x sur
[1/2,+infini). La dernière différence est 1/11664. Les partitions identiques
sont donc moins bonnes que la classe croisée. Les partitions constantes ont
recouvrement inférieur à 2/3, alors que la classe croisée le dépasse. La
classification est exhaustive : le minimum calculé est celui de tous les HMM
à deux états.

La valeur optimale est irrationnelle. Une loi produite par des noyaux
entièrement rationnels sur un horizon fini est rationnelle, ainsi que sa TV
contre D. Aucun tel simulateur n'atteint donc cette valeur. En revanche, choisir
des rationnels t tendant vers `(1+sqrt(13))/6` et utiliser b=c=t,
`a0=a2=1/(3t)`, `a1=1-2/(3t)` donne des noyaux rationnels admissibles pour
`2/3<=t<=1`, dont les erreurs tendent vers le minimum réel. L'infimum rationnel
est ainsi le même.

La courbe exacte en nombre d'états pour ce problème précis est par conséquent :

| États persistants | Erreur optimale réelle |
| ---: | --- |
| 1 | `3^(2/3)-3^(1/3)` |
| 2 | `(13*sqrt(13)-41)/18` |
| au moins 3 | 0 |

Le premier cas est la formule des produits indépendants de
`round2_candidates.md` ; le dernier conserve le label dans un état. Ces
résultats ne bornent pas une classe avec une graine persistante externe, un
accès gratuit au transcript, une horloge comprise dans les états ou des
préparations supplémentaires révélant X. Aucun optimum HMM pour d'autres
alphabets ou horizons n'est revendiqué ici.
