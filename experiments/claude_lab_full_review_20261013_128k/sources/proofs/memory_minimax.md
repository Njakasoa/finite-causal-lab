# Compression d'un bit prédictif : optimum exact à un état

Date : 2026-10-10. Statut : preuve analytique, examinée par deux agents de la
même session ; ce n'est pas une expertise externe ni une formalisation Lean.
Le cas T=2 est une reproduction couverte par l'antériorité identifiée dans
l'audit du laboratoire. L'extension à tout horizon est au §7 ; son audit reste
incomplet et aucune nouveauté n'est établie. La réduction explicite à
l'approximation d'une loi diagonale par une loi produit doit être conservée
dans toute comparaison bibliographique.

Antécédents du cas T=2 : [Aaronson, Lo Franco, Compagno et Adesso (2013),
§3.1, Eq.(19)](https://arxiv.org/pdf/1307.3953v2), avec demi-norme trace ;
[Ganardi (2022), pp.23–24, Th.3.3](https://group.paterek.info/assets/phd_ganardi.pdf),
pour la diagonale bipartite parfaitement corrélée. Sa transposition partielle
est triviale sur les lois diagonales et n'altère donc pas notre TV. Aucun de ces
passages n'est ici présenté comme une preuve de la priorité du cas T>=3.

## 1. Interface, source et quantificateurs

Deux tours, actions et observations binaires. À chaque tour : action, puis
observation. Le transcript complet est `H=(u1,X,u2,Z)` ; aucune observation
initiale ni étiquette secrète de préparation n'est disponible. La préparation
est unique et fixée. Les noyaux peuvent dépendre gratuitement du temps.

La source P ignore u1, émet X uniforme sur {0,1}, conserve X dans l'un de ses
deux états, puis émet Z=1 si u2=X, et Z=0 sinon. L'état final est sans importance.
Une réalisation a donc deux états, soit un bit de mémoire persistante ; la
position dans les deux tours est une horloge externe, non comptée dans ces deux
états. Une réalisation stationnaire doit aussi représenter sa phase.

Un simulateur Q à **un seul état** possède des noyaux stochastiques ordinaires :
le second tour ne peut dépendre que du temps et de u2. Il ne reçoit ni X, ni u1,
ni l'historique en entrée cachée. Ses tirages sont frais, sans graine persistante
non comptée et sans aléa partagé avec l'expérimentateur. Pour un u1 fixé, écrivons

- p = Pr_Q(X=0 | u1) ;
- x = Pr_Q(Z=1 | u2=0) ;
- y = Pr_Q(Z=1 | u2=1).

Les politiques choisissent u1 sans information du système, puis u2 à partir de
(u1,X). Leur éventuel aléa privé est indépendant du système. L'observateur final
peut lire tout H. La distance est

`Delta(P,Q) = sup_pi TV(Law_P(H|pi), Law_Q(H|pi))`.

La question est **inf_Q sup_pi**, avec un Q unique pour toutes les politiques.
Le simulateur n'est pas choisi après la politique. Nous distinguons les noyaux
réels des noyaux rationnels.

**Théorème.** Dans cette classe, le minimum réel est `sqrt(2)-1`. Il est atteint
par le simulateur indépendant de u1 défini par

`p=x=1/sqrt(2), y=1-1/sqrt(2)`.

Parmi les simulateurs dont tous les noyaux sont rationnels, l'infimum est encore
`sqrt(2)-1`, mais aucun simulateur ne l'atteint. Si l'on exige en outre que Q
reproduise exactement le préfixe uniforme X pour chaque u1, le minimum est 1/2.
Ces valeurs concernent ce processus précis et cette interface, pas une borne
universelle en fonction du seul nombre d'états.

## 2. Réduction aux politiques déterministes

Toute politique randomisée sur cet horizon fini est un mélange, indépendant
de P ou Q, de tables déterministes : fixer tous les tirages privés détermine
u1 puis les deux réponses possibles u2(X). Par convexité de la norme L1,
la TV du mélange est au plus le maximum des TV des tables déterministes.
Le suprémum est donc un maximum sur deux choix de u1 et quatre tables u2(X).
Cette réduction n'autorise pas un aléa corrélé avec le système.

Fixons u1. Comme les actions sont présentes dans H, des branches X différentes
restent disjointes, même si u2 est identique. Sur la branche X=0, la masse source
est 1/2 et sa valeur terminale est 1 si l'action est 0, sinon 0. Sur la branche
X=1, elle est 1 si l'action est 1, sinon 0. Pour toute loi q sur H et la loi
source r, `TV(r,q)=1-sum_h min(r(h),q(h))`. Le testeur peut minimiser séparément
le recouvrement de chacune des deux branches en choisissant son action. Ainsi

`Delta_{u1} = 1 - min(1/2,p min(x,1-y))`
`                 - min(1/2,(1-p) min(1-x,y)).`                 (1)

Cette identité énumère exactement les quatre politiques, sans discrétiser les
paramètres du simulateur.

## 3. Optimisation globale et certificat algébrique

Posons `z=min(x,1-y)` et `w=min(1-x,y)`. On a `z+w<=1`, car `z<=x` et `w<=1-x`.
Remplacer (x,y) par (z,1-z) conserve z et remplace w par 1-z>=w. Cela augmente
le recouvrement, donc ne peut augmenter Delta. Il suffit ainsi d'optimiser les
simulateurs satisfaisant y=1-x. Il s'agit d'une réduction démontrée ; nous
n'avons pas présumé la convexité de l'optimisation sur les simulateurs.

Par échange simultané des labels du défi X et de l'action u2, la source est
inchangée et p devient 1-p. Nous pouvons donc supposer p>=1/2. Le recouvrement
à maximiser devient

`O(p,x)=min(1/2,p*x)+(1-p)*(1-x)`,

car `(1-p)*(1-x)<=1/2`. Quand x<=1/(2p), sa pente en x est 2p-1>=0. Quand
x>=1/(2p), sa pente est -(1-p)<=0. Il atteint donc un maximum en x=1/(2p),
y compris aux extrémités p=1/2 et p=1. Par conséquent,

`Delta >= p + 1/(2p) - 1 >= sqrt(2)-1`.                      (2)

La seconde inégalité a le certificat exact

`p + 1/(2p) - sqrt(2) = (sqrt(2)*p-1)^2 / (2p) >= 0`.

L'égalité impose p=1/sqrt(2), puis x=1/(2p)=1/sqrt(2) dans la classe réduite.
Prendre y=1-x donne le simulateur annoncé et réalise effectivement l'égalité.
Nous ne revendiquons pas ici l'unicité de tous les paramètres (x,y) avant la
réduction ; elle n'est pas nécessaire au résultat.

Si Q dépend de u1 au premier tour, la distance totale est le maximum des
quantités (1) pour les deux u1. La borne (2) vaut séparément pour chaque racine.
L'atteinte ignore u1, donc la possibilité de cette dépendance ne change pas
l'optimum. Des états inaccessibles ajoutés au modèle ne réduisent pas le nombre
d'états accessibles nécessaire à cette réalisation.

## 4. Rationnels et témoin exact réfutant la borne 1/2

Si les paramètres sont rationnels, chaque quantité (1) est rationnelle et leur
maximum aussi. Il ne peut donc être égal à l'irrationnel sqrt(2)-1. Une suite de
rationnels p tendant vers 1/sqrt(2), avec x=1/(2p), y=1-x, fournit une suite de
simulateurs rationnels dont les erreurs tendent vers sqrt(2)-1. Les paramètres
restent admissibles lorsque 1/2<=p<=1. L'infimum rationnel est ainsi prouvé,
sans supposer qu'une grille finie épuise les noyaux.

Un témoin entièrement rationnel est

`p=2/3, x=3/4, y=1/4`.

Pour chacune des quatre tables `u2(0),u2(1)`, le recouvrement vaut
`min(1/2,1/2)+min(1/2,1/12)=7/12`, donc la TV vaut exactement **5/12**.
Cela réfute la conjecture « un état impose une erreur adaptative au moins 1/2 ».
Le gain exige ici de distordre la première marginale : `TV(Law_P(X),Law_Q(X))=1/6`.

Si le préfixe de Q doit être exactement uniforme, p=1/2. Après la réduction,
`O=(x+1-x)/2=1/2` ; tout simulateur a donc Delta>=1/2. Le simulateur émettant X
uniforme puis Z comme une pièce équitable indépendante atteint 1/2. Un argument
conditionnel utilisant l'uniformité du préfixe ne peut donc pas être transféré
à la classe non contrainte.

## 5. Réduction à un problème classique de dépendance

Lorsque y=1-x, Q peut être décrit comme suit : générer X avec Pr(X=0)=p,
puis générer indépendamment un bit B avec Pr(B=0)=x, et émettre Z=1 si u2=B.
Sous P, le bit correspondant est B=X, uniformément distribué.

Pour toute politique déterministe, le transcript permet de reconstruire B à
partir de (u2,Z). Réciproquement, (X,B), la table de politique et u1 déterminent
le transcript. Les deux lois sont donc reliées par une bijection sur leur
support et leur TV est exactement

`TV( (delta_(0,0)+delta_(1,1))/2, Bernoulli_0(p) tensor Bernoulli_0(x) )`.

La notation Bernoulli_0(p) signifie ici masse p en 0. Cette réduction explique
pourquoi toutes les politiques ont la même valeur au témoin rationnel. Elle
relie notre optimum à la meilleure approximation indépendante d'un bit copié,
et doit orienter l'audit d'antériorité. Le théorème analytique ne suffit pas à
établir une nouveauté scientifique.

## 6. Restrictions et attaques de l'énoncé

- **Mémoire du simulateur.** Deux états réalisent P exactement. Un état plus
  une graine persistante dont le second tour peut relire le bit X réalise aussi
  P, mais cette graine constitue de la mémoire et sort de notre classe.
- **Aléa partagé.** Un bit partagé entre les deux tours, tiré une seule fois et
  lisible ensuite, ne doit pas être appelé « tirage frais à un état ». Un bit
  partagé avec le testeur modifie en outre la loi jointe et la classe des tests.
- **Préparations et labels.** La préparation est unique. Révéler X gratuitement
  au simulateur au second tour ou fournir un label de préparation qui le code
  change l'interface ; le théorème ne s'y applique plus. Permettre seulement
  plusieurs préparations identiques ne change rien.
- **Historique.** Les noyaux de Q ne reçoivent pas l'historique. Autoriser cette
  entrée externalise exactement la mémoire qu'on cherche à comptabiliser.
- **Horloge.** La dépendance temporelle est admise pour P et Q ; les deux états
  de P ne comprennent pas un compteur de phase. Le résultat ne se présente pas
  comme un optimum pour transducteurs stationnaires sans horloge externe.
- **Histoires nulles.** La formule (1) reste valide pour p=0 ou p=1, avec masse
  zéro sur une branche de Q ; aucun conditionnement sur une histoire n'est
  utilisé. L'action de la politique sur cette branche reste définie.
- **Post-sélection.** L'optimum porte sur la loi non conditionnée de H. Il ne
  borne pas automatiquement une erreur après sélection d'un événement rare.
- **Famille rationnelle.** L'optimum réel est analytique et irrationnel ; le
  témoin 5/12 et les expériences du laboratoire sont rationnels. Un certificat
  rationnel fini ne prétend pas réaliser exactement l'optimum irrationnel.

## 7. Famille à lectures répétées : optimum pour tout horizon

Le cas à deux tours ci-dessus est couvert par une antériorité identifiée dans
l'audit du laboratoire (distance à une loi produit). Nous le conservons comme
reproduction. La famille suivante précise l'extension étudiée ; son audit pour
tout T reste incomplet et aucune découverte n'est revendiquée.

### Source et énoncé

Fixons T>=2. La source P_T ignore u1, émet un bit X uniforme au tour 1, le
conserve dans deux états, et émet `y_t=1` exactement si `u_t=X` à chaque tour
`t=2,...,T`. Les actions et observations restent binaires. La préparation,
l'absence de graine externe et la dépendance temporelle sont celles de la
section 1. L'état source demeure X : aucun compteur n'est inclus dans les deux
états, car l'horloge est externe.

Sur l'ensemble Q_1 des simulateurs à un état et noyaux réels, un Q unique étant
choisi avant toutes les politiques,

`min_(Q in Q_1) sup_pi TV(P_T^pi,Q^pi)`
`  = epsilon_T = 1/2 - (1 - 2^(-1/T))^T`.                    (3)

Deux états suffisent à obtenir l'erreur nulle, et sont nécessaires pour une
réalisation exacte lorsque T>=2 puisque epsilon_T>0. La même valeur optimale
epsilon_T est obtenue si l'on ne considère que les tests en boucle ouverte :
la borne inférieure utilise déjà un mot fixé, et la construction supérieure
couvre tous les tests adaptatifs. C'est une équivalence des optima pour cette
famille, pas une égalité des deux distances pour chaque simulateur.
Pour Q_1 à noyaux rationnels,
(3) est l'infimum mais il n'est pas atteint. Si l'on impose à Q_1 la première
observation exactement uniforme, le minimum vaut 1/2 pour chaque T>=2.
Pour T=1, un état suffit à réaliser la loi et la valeur est 0.

### Lemme : diagonale uniforme et produit de T bits

Soit D_T la loi de `(X,...,X)` avec X uniforme, et R une loi produit dont la
coordonnée i a masse p_i en 0. Écrivons

`A=prod_i p_i`, `B=prod_i (1-p_i)`,
`O=1-TV(D_T,R)=min(1/2,A)+min(1/2,B)`.

L'inégalité de Hölder appliquée aux T vecteurs
`(p_i^(1/T),(1-p_i)^(1/T))` donne

`A^(1/T)+B^(1/T)<=prod_i (p_i+(1-p_i))^(1/T)=1`.             (4)

Posons `a=2^(-1/T)>1/2`. Par échange simultané des deux symboles dans toutes
les coordonnées, supposons A>=B, et notons `v=A^(1/T)`, `w=B^(1/T)`. Alors
`w<=v` et `w<=1-v`.

1. Si v<=1/2, `O<=2*(1/2)^T<=1/2`.
2. Si 1/2<=v<=a, `O<=v^T+(1-v)^T`. Cette dernière expression est croissante
   sur [1/2,1] : sa dérivée vaut `T*(v^(T-1)-(1-v)^(T-1))>=0`.
   Elle est donc au plus `1/2+(1-a)^T`.
3. Si v>=a, `O<=1/2+(1-v)^T<=1/2+(1-a)^T`.

La valeur `1/2+(1-a)^T` est atteinte quand tous les p_i valent a. Ceci prouve
exactement le minimum de distance à une loi produit, sans solveur flottant.

Pour T>=2, l'égalité maximale impose v=a et w=1-a. Les cas v<=1/2 sont
strictement inférieurs ; les fonctions des deuxième et troisième cas sont
strictement monotones sauf à l'extrémité v=1/2. Tous les facteurs sont positifs
à l'égalité. Le cas d'égalité dans Hölder impose que les vecteurs de masses
`(p_i,1-p_i)` soient proportionnels. Comme chacun somme à 1, ils sont égaux :
tous les p_i valent a, ou tous valent 1-a après la symétrie globale.

### Borne inférieure pour tous les simulateurs

Le testeur fixe u1 et joue ensuite toujours u_t=0. Il convertit les observations
en bits `b1=y1`, `b_t=1-y_t` pour t>=2. Sous P_T, la loi est D_T. Sous n'importe
quel Q à un état, elle est un produit de T Bernoulli, éventuellement avec des
paramètres différents selon le temps. Les actions sont fixes et les noyaux ne
possèdent aucun état persistant ni historique externe : c'est précisément ce
qui garantit le produit. Le lemme donne

`Delta_ad(P_T,Q) >= TV(D_T,R_Q) >= epsilon_T`.

Si le premier noyau de Q dépend de u1, cette preuve s'applique séparément à
chacune de ses valeurs. Aucun choix de la racine ne contourne donc la borne.
Cette preuve ne fait aucune hypothèse de complémentarité entre les réponses
aux deux actions, contrairement à la réduction spécifique de la section 3.

### Simulateur atteignant la borne pour toutes les politiques

Prenons des bits frais indépendants `B1,...,BT` ayant chacun masse a en 0.
Q émet B1 au premier tour. Au tour t>=2 il émet `y_t=1` si u_t=B_t, sinon 0.
C'est un transducteur à un état : chaque B_t est un tirage local frais, et aucun
B_t précédent n'est conservé. Les paramètres peuvent être dépendants du temps,
mais cette construction utilise le même biais a partout.

Pour toute politique déterministe pi, le vecteur (B1,...,BT) détermine le
transcript récursivement : le préfixe complet du transcript détermine la prochaine
action via pi, puis le bit courant donne l'observation. Réciproquement,
`B1=y1`, et `B_t=u_t` si y_t=1, `B_t=1-u_t` si y_t=0. La transformation est donc
une bijection entre vecteurs de bits et transcripts compatibles avec pi.
Sous P_T, le vecteur correspondant vaut (X,...,X), donc sa loi est D_T.
Sous Q, c'est le produit du lemme. L'invariance de TV par bijection donne
`TV(P_T^pi,Q^pi)=epsilon_T` pour toute politique déterministe.
Une politique randomisée se conditionne sur son aléa privé indépendant ; la
convexité donne une erreur au plus epsilon_T, et une politique déterministe
l'atteint. Cela prouve (3) avec les quantificateurs requis.

### Noyaux rationnels et contrainte de préfixe

Le nombre a est irrationnel pour T>=2 : si `2^(1/T)=r/s` avec des entiers
premiers entre eux, `r^T=2*s^T` force s=1 puis r^T=2, impossible. L'égalité
précisée dans le lemme montre qu'une loi produit à paramètres rationnels ne
peut atteindre son optimum. Le test constant utilisé pour la borne inférieure
est déjà strictement au-dessus de epsilon_T pour tout Q entièrement rationnel.
Une suite de biais rationnels q tendant vers a, utilisée pour tous les bits
frais, donne pourtant des erreurs

`1-min(1/2,q^T)-min(1/2,(1-q)^T)`

tendant par continuité vers epsilon_T. L'infimum rationnel est donc (3), sans
atteinte. Ceci n'exige ni une grille exhaustive ni une assertion non démontrée
sur l'irrationalité de epsilon_T lui-même.

Si le premier bit de Q est exactement uniforme, la loi produit du test constant
satisfait p1=1/2. Son recouvrement avec D_T vaut

`(1/2)*(prod_(i=2)^T p_i + prod_(i=2)^T (1-p_i)) <= 1/2`,

car les deux produits sont les probabilités des deux événements disjoints
«tous les bits restants sont 0» et «tous sont 1». La borne d'erreur 1/2 est
atteinte par Q qui émet un premier bit uniforme puis répond toujours comme si
X=0 ; la même bijection montre l'erreur 1/2 sous toute politique déterministe.
Cette contrainte de préfixe transforme donc réellement le problème.

### Ressources, portée et composition

| Objet | États persistants | Information utilisée |
| --- | ---: | --- |
| P_T exact | 2 | conserve X, horloge externe |
| Q optimal réel | 1 | tirages frais, temps et action courante |
| Q rationnel approchant | 1 | mêmes ressources, biais rationnel fini |
| Adaptateur de bit B_t en réponse | 1 | action courante et bit courant |
| Expérimentateur | non limité ici | politique causale, lecture finale de H |

La précision de description des paramètres est une ressource distincte :
l'atteinte réelle utilise un biais algébrique irrationnel. Une représentation
symbolique de ce biais ne constitue pas à elle seule un sampler exact exécuté.
Les scripts du labo réalisent seulement les biais rationnels annoncés.

Le résultat décrit exactement cette famille, avec horloge gratuite. Une
extension à des transducteurs stationnaires, des sources partiellement
observables plus générales ou des contraintes sur l'enregistreur demanderait
un autre théorème. La bijection causale explique pourquoi ici aucune politique
adaptative n'aggrave l'erreur du simulateur construit ; cela ne se transfère pas
à d'autres sources. `adaptivity.md` donne précisément une famille où un feedback
à deux états amplifie au contraire exponentiellement une garantie en boucle
ouverte. Les deux exemples évitent donc de confondre erreur de mémoire et
stabilité arbitraire sous composition.
