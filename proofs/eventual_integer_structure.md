# Structure des optima entiers à mémoire et horizon fixés

10 octobre 2026, boucle quinze, base41816fc. Preuve analytique relue
intégralement par deux sous-agents, sans défaut identifié. Elle dépend
du lemme de construction de `eventual_layer_construction.md` ; aucune
formalisation compilée ni priorité établie. Les constantes dépendent
de m,T,r fixés.

## 1. Contrat et énoncé

Le contrat est celui de GH : UN encodeur E et UN transducteur Q communs
à TOUTES les préparations et politiques adaptatives, actions avant les
observations, interface modulaire i+u, m états persistants comptés avant
et après chaque émission, temps externe, aucune mémoire ou graine
persistante extérieure. La forme normale transforme le problème en la
minimisation de la norme multilinéaire lT, nu(A), d'un tenseur entier
non négatif de format m^T, de somme n. Le succès est nu(A)^(-T),
l'erreur TV minimax du transcript complet est un moins ce succès.

Fixer m>=2, T>=2 et r dans {1,...,m−1}. Faire tendre q vers l'infini
avec n=mq+r ; poser l=m−r et mu=n/m. Les quantificateurs sont

    pour chaque m,T,r, il existe Q, pour chaque q>=Q,
    pour CHAQUE minimiseur entier A, les conclusions suivantes valent.

Q n'est pas annoncé uniforme en m ou T. Pour chaque q, noter lambda_q
et z_q>1 la valeur et le paramètre de la relaxation GH. Après stabilisation,

    k=floor(Tr/m), b=Tr(q+1)−k(mq+r), a=n−b.

**Théorème ES.1.** Pour q assez grand, chaque minimiseur entier a,
dans chaque mode, l marges q et r marges q+1. Après orientation des
indices bas/hauts, toutes ses cellules sont dans les couches k,k+1
comptant le nombre d'indices hauts. Leurs masses valent a,b.

**Théorème ES.2.** Pour tous q assez grands,

    0 <= min_entier nu(A)−lambda_q <= C/q^3,           (ES.1)

où C dépend seulement de m,T,r. Une famille entière explicite donne
le majorant. Cela n'affirme pas qu'elle soit exactement optimale pour
chaque q ni qu'elle classe tous les optima à l'intérieur des couches.

Les cas r=0 sont déjà exacts : toutes les marges des minimiseurs sont q.
T=1 n'est pas couvert. Les contraintes de mémoire et horizon fixes sont
essentielles à la portée de la conclusion démontrée ici.

## 2. Ingrédients quantitatifs et dépendances

Le lemme de construction indépendant donne un tenseur entier B_q à marges
q/q+1, support dans les deux couches, et

    nu(B_q)<=lambda_q+C/q^3.                          (ES.2)

Il repose sur une réalisation entière des marges, une approximation à
distance bornée du tenseur réel symétrique GH, puis une concavité
quantitative de taille q et un gradient résiduel de taille 1/q.
Le cas déconnecté T=2,r=m/2 est traité par atteinte exacte de GH.
ES.2 est un ingrédient prouvé séparément, pas une hypothèse numérique.

Les notes `eventual_layer_counterexamples.md` établissent, pour m,T,r
fixés, les estimations

    lambda_q=mu+O(1/q),
    z_q−1 asymptotique à c/q, avec c>0.               (ES.3)

On peut aussi les obtenir directement par Taylor de GH.3 : poser
p=r/m, beta=Tp−floor(Tp),

    V=T^2 p(1−p)−beta(1−beta)>0,
    g=T p(1−p), c=g/V.

La dérivée logarithmique au point z=1 vaut g/mu ; la dérivée seconde
limite est −V. La racine stationnaire positive est unique par GH.
Un encadrement local de cette racine suffit, sans hypothèse sur un
maximum numérique. En particulier lambda_q−mu=O(1/q).

Pour tout z>1 et tout entier j hors de {k,k+1}, le défaut de sécante

    D_j(z)=z^j−z^k−(j−k)(z^(k+1)−z^k)

est au moins (z−1)^2. En effet, les défauts adjacents extérieurs sont
z^(k−1)(z−1)^2 en dessous, quand k>=1, et z^k(z−1)^2 au-dessus,
quand k+2<=T. Les différences successives ont le signe qui éloigne
de la sécante. Les frontières k=0 et k=T−1 ne demandent que le côté
existant. Avec ES.3, chaque unité entière extérieure coûte au moins

    (z_q−1)^2/(l+r z_q^T) >= c_out/q^2               (ES.4)

pour une constante c_out>0 et q assez grand.

## 3. Les déviations de toutes les marges sont bornées

Soit A un minimiseur entier. ES.2 et ES.3 donnent

    nu(A)<=mu+C_0/q.                                 (ES.5)

Dans un mode, noter d_i ses m degrés, de somme n, et delta_i=d_i−mu.
Fixer les T−1 autres vecteurs à leurs coordonnées uniformes et optimiser
le mode restant par dualité lT/lP, avec P=T/(T−1). Alors

    nu(A)>=[(1/m)sum_i d_i^P]^(1/P).                 (ES.6)

Sur [0,n], la dérivée seconde de x^P est au moins P(P−1)n^(P−2),
au sens continu au bord quand P<2. Taylor avec terme linéaire dont la
somme est nulle implique

    (1/m)sum_i d_i^P >= mu^P
      +[P(P−1)/(2m)] n^(P−2) sum_i delta_i^2.        (ES.7)

Par ES.5, le membre gauche est au plus (mu+C_0/q)^P. La différence
de ce dernier avec mu^P est O(q^(P−2)), par le théorème des
accroissements finis. Comme n^(P−2) est du même ordre, ES.7 donne

    sum_i delta_i^2 <= K_0.                          (ES.8)

La constante est indépendante de q, du minimiseur et du mode. Les
entiers e_i=d_i−q appartiennent donc à un ensemble fini, avec somme r.
Cette étape couvre initialement les blocs vides et ne suppose aucune
connexité ni aucun support particulier du tenseur.

## 4. Un lissage issu d'un ensemble fini

Appliquer l'équilibrage GH dans chaque mode : si d_i>=d_j+2, mélanger
les tranches par la matrice bistochastique de paramètre
1/(d_i−d_j), donnant les nouveaux degrés d_i−1,d_j+1. Fixer une règle
déterministe pour choisir la paire et pour orienter les marges finales.
La somme des carrés des e_i décroît strictement ; les autres marges
ne changent pas lors du lissage d'un mode.

Grâce à ES.8, les matrices finales P_t possibles appartiennent à un
ensemble FINI indépendant de q : les paramètres ne dépendent que des
différences e_i−e_j, et le nombre d'étapes est borné. Les permutations
finales sont incluses dans P_t. Le tenseur

    B=(P_1 tensor ... tensor P_T)A

a marges q/q+1 et peut être réel. Il n'est pas employé comme candidat
entier. Poser X_q=(u,...,u,v,...,v), où v=z_q u et
l u^T+r v^T=1 ; ses coordonnées tendent vers m^(-1/T).

La sécante GH, appliquée aux marges équilibrées de B, donne

    lambda_q <= F_B(X_q,...,X_q)
      =F_A(P_1^t X_q,...,P_T^t X_q)
      <=nu(A) product_t ||P_t^t X_q||_T.              (ES.9)

Chaque facteur est au plus1. Si une colonne d'un P_t a du poids à la
fois parmi les indices bas et hauts, Jensen est quantitativement strict.
Sur un voisinage compact positif des coordonnées de X_q, la dérivée
seconde de x^T est minorée par une constante positive. Les deux masses
de cette colonne sont minorées parmi l'ensemble fini des matrices. Donc

    1−||P_t^t X_q||_T >= c_mix (u−v)^2
                           >= c'_mix/q^2.           (ES.10)

La première inégalité peut se voir par le défaut de Jensen et l'identité
de variance d'un mélange à deux valeurs, puis par
(1−d)^(1/T)<=1−d/T. Toutes les constantes sont positives et uniformes
sur les matrices concernées. ES.9 et ES.2 imposeraient alors

    lambda_q <= (lambda_q+C/q^3)(1−c'_mix/q^2)
               <lambda_q

pour q assez grand, puisque lambda_q est de l'ordre q. Contradiction.

Ainsi aucune colonne ne mélange les deux niveaux. La bistochasticité
impose exactement l colonnes dirigées vers le groupe bas et r vers
le groupe haut. Après permutation des indices ORIGINAUX de chaque mode,

    P_t^t X_q=X_q,
    sum_(i bas) d_i=lq, sum_(i haut) d_i=r(q+1).      (ES.11)

Ce raisonnement ne conclut pas que P_t est l'identité. Il autorise encore
des degrés individuels différents à l'intérieur d'un même groupe.

## 5. Le support de tout minimiseur est central

ES.11 assure que les masses N_j des couches de A vérifient
sum_j N_j=n et sum_j jN_j=Tr(q+1). La sécante donne directement

    F_A(X_q,...,X_q)
      >=lambda_q+sum_(j hors{k,k+1}) N_j D_j(z_q)/(l+r z_q^T).

Si A possédait une cellule entière extérieure, ES.4 et ES.2 donneraient

    lambda_q+c_out/q^2 <=nu(A)<=lambda_q+C/q^3,

impossible pour q assez grand. Son support est donc dans k,k+1.
Cette exclusion intervient AVANT d'avoir imposé les marges individuelles ;
les seules sommes de groupes de ES.11 suffisent à la sécante.

## 6. Les marges individuelles sont exactement équilibrées

Écrire l'objectif en coordonnées probabilistes p_(t,i)=x_(t,i)^T.
Il est concave sur le produit des simplexes. L'évaluer au tuple
p*=(X_q^T,...,X_q^T), et noter F sa valeur, entre lambda_q et
lambda_q+C/q^3. Ainsi F=mu+O(1/q).

Pour un sommet, noter d_k,d_(k+1) les degrés des deux couches ;
leur somme est son degré entier d. Les dérivées partielles valent

    bas : T partial_i F=z_q^k(d_k+z_q d_(k+1)),
    haut: T partial_i F=z_q^(k−T)(d_k+z_q d_(k+1)).  (ES.12)

Dans chaque mode, l'identité d'Euler est T sum_i p*_i partial_i F=F.
Si un sommet bas a d>=q+1, alors T partial_i F>=q+1 et donc

    T partial_i F−F >= l/m−O(1/q).

Si un sommet haut a d<=q, alors k+1<=T et z_q>1 imposent
T partial_i F<=q ; ainsi

    T partial_i F−F <=−r/m+O(1/q).

Dans les deux cas, la valeur absolue de la dérivée dans la direction
e_i−p* du simplex de ce mode est minorée par une constante positive c_1.
Choisir son signe pour augmenter l'objectif. Toutes les coordonnées de
p* tendent vers1/m ; un petit segment de longueur constante dans cette
direction reste donc dans un compact intérieur, uniformément en q.

Sur ce segment, la valeur absolue de la dérivée seconde est au plus C_1 n.
En effet, chaque monôme a ses variables dans ce compact, ses dérivées
secondes y sont bornées par une constante dépendant de m,T, et la somme
des coefficients A_e est n. Une perturbation de taille c_1/(C_2 n),
avec C_2 assez grand, donne par Taylor un gain au moins c_2/n.
Cela impliquerait

    nu(A)>=F+c_2/n>=lambda_q+c_2/n,

en contradiction avec ES.2, car n est de l'ordre q. Pour q assez grand,
tous les sommets bas ont donc d<=q et tous les hauts d>=q+1.
Les sommes de groupes ES.11 forcent alors chaque marge à valoir q ou q+1
selon son groupe. L'équilibre et le support annoncés sont démontrés.

## 7. Profils de degrés et garantie opérationnelle

**Corollaire ES.3.** Pour m,T,r fixés, les profils CENTRES des degrés
de couche de tous les minimiseurs éventuels appartiennent à un ensemble
fini indépendant de q. Plus précisément, chaque degré de couche diffère
d'au plus une constante D de son degré GH. Les degrés de couche k de GH
sont (T−k)a/(Tl) sur les sommets bas et ka/(Tr) sur les sommets hauts.

La preuve complète est le corollaire EL.1 de
`eventual_layer_counterexamples.md` §7. Après ES.1, F_A(p*)=lambda_q.
L'écart delta_v du degré de couche donne exactement le gradient résiduel

    g_v=(1−z_q)z_q^(k−T sigma_v)delta_v/T.

Sa moyenne pondérée dans chaque mode est nulle. La dérivée dans la
direction e_i−p*_t vaut donc g_v. On sait d'abord |delta_v|<=q+1,
et z_q−1<1/q, ce qui borne g_v sans supposer sa petitesse recherchée.
Une borne de Hessienne Hq sur un compact intérieur permet ensuite une
perturbation de taille g_v/(Hq) : elle améliore la valeur d'au moins
g_v^2/(2Hq). Par ES.2, ce gain est au plus C/q^3. Donc g_v=O(1/q),
puis delta_v=O(1) puisque q(z_q−1) tend vers c>0. Les delta_v vivent
dans le réseau (1/L)Z, L=lcm(Tl,Tr), d'où la finitude annoncée.
Cela ne borne PAS le nombre de tenseurs réalisant un même profil.

**Corollaire ES.4.** Noter s_q le succès robuste optimal entier. Alors

    0 <= lambda_q^(-T)−s_q = O(q^(-(T+4))),
    0 <= 1−s_q/lambda_q^(-T) = O(q^(-4)).            (ES.13)

En effet, si M_q=min_entier nu(A), ES.2 donne
0<=M_q−lambda_q<=C/q^3 et lambda_q est de l'ordre q. Le théorème des
accroissements finis appliqué à x^(-T) donne le premier encadrement ;
le diviser par lambda_q^(-T), de l'ordre q^(-T), donne le second.
Les constantes dépendent toujours de m,T,r. Ce succès est celui des
probabilités optimisées du calendrier, et non celui de n'importe quel
choix de poids rationnels dans ses blocs. Les approximants rationnels
du modèle réel peuvent s'en approcher arbitrairement pour chaque q.

Enfin EL.12 et ES.2 donnent le premier correctif universel

    M_q=q+r/m+g^2/(2Vq)+O(q^(-2)),                   (ES.14)

avec g,V définis en section2. Cette formule ne donne pas la constante
de l'écart entier d'ordre q^(-3), qui reste une autre question.

## 8. Portée et limites

La borne inférieure de ES.1 est GH ; son majorant est la construction
indépendante. Les exclusions précédentes prouvent la structure de TOUS
les minimiseurs entiers éventuels, sans postuler symétrie, connexité,
marges équilibrées ou support central au départ. Les quantificateurs
asymptotiques ne portent pas sur un horizon croissant avec q.

Le théorème ne donne ni seuil minimal Q, ni optimum exact dans chaque
classe obstructive, ni classification interne complète des deux couches.
Il n'autorise pas à confondre support central et atteinte de la relaxation :
GH exige en plus les degrés de couche exacts et ses divisibilités.
Les expériences finies éventuelles sont des contrôles supplémentaires,
pas la preuve de la conclusion asymptotique. L'audit primaire de la boucle
quinze doit comparer précisément ce résultat aux antécédents proches.
