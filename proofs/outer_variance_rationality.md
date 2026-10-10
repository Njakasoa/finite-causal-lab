# OV — Rationalité conditionnelle des faces de variance extérieures

Boucle33, preuve root relue intégralement par Sol6.1Max. T3,k1, profil canonique A2/S1.
Conserver IG/CP : mêmes préparations, quantificateurs et mémoires. Aucune
nouveauté historique ni formalisation compilée revendiquée.

Dans chaque couche j=1,2, supposer μ_j≤1 ou μ_j≥2. La face V impose
alors M0/1 ou M2/3 respectivement (aux moyennes entières, un seul M).
Supposer qu'UN couplage optimal GLOBAL est dans V. Cette hypothèse de
localisation est explicite, et n'est pas remplacée par la faisabilité de V.
Alors l'énergie globale et un couplage optimal sont rationnels, sans aucun
ordre faible x≤u,z≤w. Le contre-exemple COX33 ne contredit donc pas cet énoncé.

## Factorisation de toutes les variations d'une couche

Utiliser les coordonnées de CM pour les variations quadratiques :
A=(0,x,y,y+z), S=(0,u,0,w). Pour une cellule c de couche j, sa somme est

    y b_c + t_c,
    b_c=c_(A,H0)+c_(A,H1),
    t_c=x c_(A,L1)+z c_(A,H1)+u c_(S,L1)+w c_(S,H1).

Sur M≤1, au plus un des quatre comptes marqués vaut1, les autres valent0.
Ainsi t_c² est une fonction LINÉAIRE des comptes c, à coefficients
x²,z²,u²,w². Pour toute direction D de marges nulles dans cette couche,

    Q_D=Σ_c D_c(y b_c+t_c)²
       =y[yΣ_c D_c b_c²+2Σ_c D_c b_c t_c].           (OV.1)

C'est un produit de formes linéaires rationnelles pour tout D rationnel,
pas seulement pour des circuits préalablement sélectionnés.

Sur M≥2, complémenter FORMELLEMENT les marques. Ce changement de coordonnées
ne prétend pas produire une autre classe q réelle. Il donne au plus une
non-marque par cellule. Les bases L1 et H1 ont un contraste de type relatif

    y'=y+z−x−w+u.

Les variations quadratiques ne changent pas quand on soustrait des constantes
par groupe et un contraste commun de type. Le même calcul que OV.1 donne
un facteur y'. Les différences de signes des contrastes complémentaires
ne jouent aucun rôle. Une catégorie absente restreint simplement les formes.

## Rationalité sous localisation

Le polytope invariant P_V est rationnel et produit des polytopes de ses
couches. Chacune de ses arêtes varie dans une seule couche. OV.1 et son
complément donnent donc la factorisation rationnelle de toutes ses arêtes.

La condition B0 défini positif utilisée dans RC assure l'atteinte des
optima. Ici P_V peut ne pas contenir B0, mais l'atteinte est déjà fournie
par la localisation : prendre un optimum global B*∈P_V et un potentiel
dual optimal global p*. La symétrisation les rend invariants. On a

    min_(B∈P_V) f(B,p*)=f(B*,p*)=E_global
       =min_(B∈P_V) max_p f(B,p).

L'argument de RC.1 s'applique dès lors à ce point-selle atteint : choisir
les facteurs nuls sur la face active, puis un point critique rationnel
suffisamment proche pour conserver les inégalités strictes hors de cette
face. Il donne un potentiel rationnel optimal pour LE PROBLÈME RESTREINT,
puis un couplage rationnel de P_V satisfaisant la stationnarité complète.
Son énergie est E_global, donc c'est aussi un couplage global optimal.

Cette démonstration n'affirme pas que le nouveau potentiel rationnel soit
dual optimal pour P complet, ni que tous ses optima soient dans V. Elle ne
prouve pas la localisation. Elle isole la conséquence de rationalité sans
recourir à l'ordre faible global désormais réfuté par COX.

## Statut

Preuve analytique relue ; le vérificateur indépendant check_outer_factors.py
contrôle40identités coefficientielles sur quatre configurations extérieures
et rejette deux facteurs volontairement erronés. Les cas centraux μ∈(1,2) conservent les quadriques irréductibles CM.
La rationalité globale universelle reste ouverte.
