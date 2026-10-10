# IT — Témoin canonique compact sur la frontière entière à trois tours

Boucle34, preuve root relue intégralement par Sol6.1Max. Conserver IG/CP, encodeur et
transducteur communs à toutes les préparations et politiques, action avant
observation, m états persistants, horloge externe et absence de mémoire
extérieure gratuite. La cible est la limite à m,T,r fixés et q dans sa classe.

La valeur de cette frontière est déjà établie par CG en boucle16, dans
[la preuve commensurable](commensurate_integer_gap_review.md), puis rappelée
par [AF](automatic_fraction_divisibility.md). IT fournit une construction
alternative explicite sur au plus neuf types pour le profil canonique PB ;
il ne revendique aucune nouvelle valeur ni nouvelle famille résolue.
La fraction de CG vaut ici1/3, complémentaire de la fraction de degré2/3 ;
leur produit f(1−f) est identique.

## IT.1 — Cas m=3r, T=3 : témoin compact de la valeur connue 1/81

Ici k=1,h=0,l=2r et a=mq−r. Les deux degrés relaxés valent q−1/3,
donc fL=fH=2/3 pour toute classe q. Tout profil CP vérifie

    N≥N0=3m(2/3)(1/3)=2r.

Comme L_B≤3I, toute énergie finie est≥N/3≥2r/3. Nous construisons un
profil CP minimal et un couplage rationnel atteignant cette borne.

Choisir trois entiers a_1,a_2,a_3 parmi floor(2r/3),ceil(2r/3), de somme2r.
Le mode t possède les populations, dans l'ordre L0,L1,H0,H1,

    (a_t,2r−a_t,r−a_t,a_t).

Il a exactement2r marqués, donc somme des charges nulle. Le total haut
marqué est2r, comme requis par CP. Les charges sont−2/3 ou1/3 ; les
degrés de couche1 sont q−1 ou q. Pour q assez grand les bornes CP sont
satisfaites ; les bornes persistantes à pente1 le sont également puisque
les degrés bas≤q et hauts≤q+1. CP réalise le profil dans chaque classe.

Construire une matrice symétrique W de taille3, de lignes et colonnes
indexées par les modes, par

    W_ii=r−a_i,
    W_ij=(a_i+a_j−a_k)/2,  {i,j,k}={1,2,3}, i≠j.

Comme Σa_i=2r, W_ij=r−a_k. Tous ces nombres sont non négatifs :
max a_i=ceil(2r/3)≤r pour r≥1. Chaque ligne et chaque colonne a somme r.
La masse totale est3r=m.

La cellule de type(i,j) a son unique sommet HAUT dans le mode i et son
unique sommet NON MARQUÉ dans le mode j. Ces règles déterminent la
catégorie de chacun des trois sommets, même si i=j. Répartir W_ij
uniformément entre les labels de ces trois catégories. Si W_ij=0, omettre
la cellule. Une catégorie vide ne reçoit pas de masse : ses marges ci-dessous
valent zéro, et la nonnégativité exclut automatiquement son utilisation.

Dans le mode t, les masses de catégories sont

    H0:W_tt=r−a_t,
    H1:Σ_(j≠t)W_tj=a_t,
    L0:Σ_(i≠t)W_it=a_t,
    L1:m−(r−a_t)−a_t−a_t=2r−a_t.

Elles sont exactement les populations. Après répartition uniforme, chaque
sommet a marge1 dans la couche1 ; la couche2 limite est nulle, comme h=0
l'exige. Ainsi B∈P, sans oublier les marges séparées.

Chaque cellule porte deux marqués et un non marqué, donc sa somme de
charges vaut0. Par conséquent L_Bδ=3δ ; p=δ/3 donne un point-selle global,
avec

    Eglobal=N0/3=2r/3=2m/9.

Puis c_IG=1/3 lorsque h=0, d'où

    C_IG=c_IG² Eglobal/(2m)=1/81.                  (IT.1)

Le résultat vaut pour tout r≥1 et toute classe q admissible. Le témoin
rationnel utilise au plus9types (mode haut, mode non marqué), avant
éventuel regroupement par les deux groupes canoniques. Aucun nombre
constant de labels ou d'états persistants n'est affirmé.

## IT.2 — Autre frontière h=0 à trois tours

Pour 0<r<m et T3, h0 impose k=1 ou2. Si k2, alors m=3l,r=2l et a=mq ;
les degrés relaxés sont q dans les deux types. Le profil nul est CP
admissible éventuellement ; Eglobal=C_IG=0, avec témoin rationnel B0 et
potentiel nul. Les équations de limite n'exigent pas l'annulation de la
masse entière de la couche supérieure à q fini.

## IT.3 — Couverture de tous les paramètres à trois tours

Fixer m≥2,T3,0<r<m et une classe CP. Les cas sont exhaustifs :

- k0 ouk2 : GM-ext donne une valeur et un point-selle rationnels ;
- k1,h0 : CG donne E2m/9 et C1/81 ; IT.1 explicite un témoin canonique rationnel ;
- k1,h>0,rfH entier : RP/EP donnent valeur et point-selle rationnels ;
- k1,h>0,rfH non entier : FD et AW donnent un corps réel de degré≤6
  contenant valeur, potentiel et couplage global optimaux.

Donc pour TOUS les paramètres IG à trois tours, E et C_IG ont degré≤6,
et des témoins optimaux existent dans un même corps de degré≤6, par la
preuve AW relue. La borne de16orbites CS reste valable. Ceci ne résout
pas la rationalité universelle dans la dernière branche. Les dépendances
historiques sont citées ; ni nouveauté ni formalisation compilée établies.
