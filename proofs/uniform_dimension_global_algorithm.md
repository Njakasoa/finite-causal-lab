# Constante globale : dimension réelle uniformément bornée

Boucle28. Conséquence analytique UD de PB ; construction root, contre-revue
Sol6.1Max des orbites, des marges et du sens de la dualité. L'élimination
réelle est un outil classique ; aucun moteur QE n'est exécuté ici.

## 1. Un seul profil et deux groupes

Conserver le contrat IG/PB avec m,T,r fixés et q dans une classe CP.
PB donne un profil global canonique. Ses modes forment au plus deux groupes,
de tailles t0,t1, t0+t1=T. Chaque groupe a au plus quatre catégories
(L non marqué,L marqué,H non marqué,H marqué). Noter n_(g,tau) leur
population PAR MODE, delta_tau leur charge et K_(g,tau)=t_g n_(g,tau).
Les catégories ou groupes vides sont omis. Le cas exceptionnel déjà nul
T2,r=m/2 est traité séparément.

L'énergie du profil est convexe en B et invariante sous les permutations
des modes de chaque groupe et des états de chaque catégorie. Moyenner B
ne peut l'augmenter ; le dual peut être moyenné sous le même groupe sans
diminuer sa valeur. Il suffit de potentiels h_(g,tau), au plus huit.
Les contraintes U deviennent, pour chaque groupe actif,

    Σ_tau n_(g,tau) h_(g,tau)=0.                         (UD.1)

## 2. Orbites et marges exactes

Une cellule invariante est décrite par ses huit comptes entiers
c_(g,tau)≥0. Ils vérifient

    Σ_tau c_(g,tau)=t_g,             g=0,1,
    Σ_(g,tau haut) c_(g,tau)=j,      j=k ou k+1.          (UD.2)

Un compte associé à une catégorie vide doit être nul. Toute solution
restante est réalisable : attribuer les catégories aux modes du groupe
uniformément avec ces comptes, puis un état uniforme de chaque catégorie.
Aucune condition d'injectivité n'est ajoutée entre modes.

Il y a O(T^5) orbites par couche : choisir le nombre de hauts du premier
groupe, puis les marqués hauts et bas de chacun des deux groupes. Chacun
des cinq comptes libres a au plus T+1 valeurs. Avec un seul groupe il
reste au plus O(T²) orbites.

Si beta_(j,c) est la masse de l'orbite, les marges séparées sont exactement

    Σ_c beta_(j,c) c_(g,tau) = b_(j,g,tau),
    b_(j,g,tau)=t_g n_(g,tau) u_(type(tau),j).             (UD.3)

La nécessité vient du comptage des incidences ; la suffisance du relèvement
uniforme décrit ci-dessus. Les équations de masse de couche sont déjà
impliquées par UD.2–3. Chaque polytope de beta est non vide et compact.

## 3. Éliminer les masses par la dualité linéaire

À h fixé, la variance minimale dans la couche j est le programme linéaire

    min_(beta≥0, A_j beta=b_j) Σ_c beta_c (c·h)².

Son dual, atteint, est

    max_lambda b_j·lambda_j,
    c·lambda_j ≤ (c·h)²   pour toute orbite c.             (UD.4)

Il y a au plus huit lambda par couche. La somme des deux minima est
indépendante par couche. La formule minimax de l'énergie et l'atteinte
du potentiel, assurée par B0 positif sur U, donnent donc EXACTEMENT

    E_global = max_(h,lambda)
      [2 Σ K_tau delta_tau h_tau − T Σ K_tau h_tau²
         + Σ_j b_j·lambda_j],                            (UD.5)

sous UD.1 et UD.4. Le maximum est atteint, même si un couplage optimal est
singulier : le potentiel et les deux duaux LP ont des réalisateurs finis.
Aucune continuité du pseudoinverse n'est requise.

**Théorème UD.** Toute constante globale IG est c²/(2m) fois le maximum
atteint d'un programme polynomial rationnel comportant au plus24 variables
réelles, au plus2 égalités linéaires de jauge et O(T^5)inégalités de degré2.
Cette dimension ne dépend NI de m NI de T. La formulation n'est pas annoncée
comme un programme quadratique convexe en l'ensemble des variables : son
utilité ici est algébrique.

## 4. Conséquences de l'élimination réelle classique

Pour une variable libre z, écrire l'existence de (h,lambda) satisfaisant
UD.1,UD.4 et l'objectif≥z. Il s'agit d'un SEUL bloc existentiel d'au plus
24variables, avec z comme unique variable libre, et de polynômes de degré
au plus2. Son ensemble de solutions en z est exactement (−∞,E_global].
Les coefficients sont rationnels et ont une taille binaire polynomiale
en la taille des paramètres ; on les rend entiers par dénominateurs positifs.

Le théorème14.16 de Basu–Pollack–Roy donne une formule sans quantificateur
dont les degrés sont bornés par une constante ABSOLUE lorsque le nombre
de variables, le nombre de blocs et le degré d'entrée sont ainsi fixés.
Cette borne de degré est indépendante du nombre des polynômes d'entrée.
Le bord fini E_global est racine d'au moins un polynôme non nul de cette
formule. Son degré algébrique, et celui de C_s, est donc uniformément
borné indépendamment de m,T,r,q. On ne prétend pas donner la meilleure
constante ni un degré générique exact.

Le nombre de contraintes vaut O(T^5). Les mêmes bornes d'élimination,
puis isolation univariée, donnent un algorithme exact théorique dont le
coût binaire est polynomial en T et en la taille binaire des données
m,r,q (ou d'un représentant de classe). Cela n'est PAS une borne polynomiale
en log T : l'énumération des orbites est déjà polynomiale en la VALEUR T.
Les exposants et constantes de cet algorithme peuvent être énormes.

Aucune QE, isolation générale ni représentation algébrique nouvelle n'est
calculée dans ce lot. La nouveauté éventuelle concerne PB et son effet sur
la dimension du problème IG ; elle ne concerne ni la dualité LP ni les
algorithmes classiques d'élimination. La rationalité de toutes les valeurs
globales reste une question distincte d'un degré algébrique borné.
