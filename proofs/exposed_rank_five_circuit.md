# EF56 — circuit de rang cinq strictement exposé avec marges CP

Tour56, base6258af2. Résultat fini exact de géométrie du transport, avec
raccord arithmétique CP. Il ne démontre ni stationnarité de l'énergie IG,
ni optimum global, ni constante de degré supérieur à six. Nouveauté
historique et portée majeure non établies. Pas de formalisation compilée.

## 1. Contrat et sens du dual

Conserver IG/CP/PB : un encodeur et un transducteur pour toutes préparations
et politiques, action avant observation, m états persistants, temps externe,
label de préparation initial uniquement et aucune graine persistante gratuite.
m,T,r sont fixés pendant q→infini. Le présent certificat ne change aucune
mémoire ; il concerne les masses limites d'orbites UD.

Deux groupes A,B de deux modes chacun, catégories L0,L1,H0,H1 par groupe.
La couche2 est l'ensemble Omega des34vecteurs c∈N^8 tels que
sum_A c=sum_B c=2 et c2+c3+c6+c7=2. Toutes catégories sont non vides.
À potentiel x fixé, UD.4 minimise sum beta_c(c·x)^2 sous A beta=b,
beta≥0. Le dual est un MINORANT : lambda·c≤(c·x)^2.

## 2. Pourquoi le circuit CR55 ne suffisait pas

Les deux premières colonnes CR55 sont
u=(0,0,1,1;0,2,0,0), v=(0,0,1,1;2,0,0,0).
Le milieu w=(u+v)/2=(0,0,1,1;1,1,0,0) appartient à Omega et est absent
des sept colonnes CR55. Pour le slack g(c)=(c·x)^2−lambda·c,

    g(w)=(g(u)+g(v))/2−((u−v)·x)^2/4.

Ainsi g≥0 et g(u)=g(v)=0 imposent x_BL0=x_BL1 et g(w)=0.
Les sept colonnes CR55 ne peuvent donc constituer EXACTEMENT l'ensemble
serré d'un minorant. Une saturation simultanée reste possible : x=e_AH0,
lambda=e_AH0 donnent g(c)=c_AH0(c_AH0−1)≥0, avec31orbites serrées.
Il serait faux d'en déduire que tous les potentiels exposants sont des jauges.

Pour un potentiel exposant CR55, après ajout de deux constantes de groupe
et d'une indicatrice haute commune, prendre x=(0,a,b,c;0,0,0,d).
La COMPRESSION de D_CR55 à ce sous-espace a matrice

    [-4 0  2  4]
    [ 0 0  0  0]
    [ 2 0  0 -2]
    [ 4 0 -2  8].

Son rang est3, mineur sur(a,c,d)=−48. Ce n'est pas le rang de D appliqué
à ce domaine vers tout R^8 (qui vaut4). Aucune borne sur le degré d'une
énergie inverse n'est déduite de cette compression.

CR55 admet cependant des marges CP strictement positives : le contrôle
experiments/round56_cp/check.py fournit une réalisation. Complétée par la
loi uniforme de couche3, elle n'est pas optimale : un transfert rationnel
vers w préserve les marges et diminue strictement son énergie. Ces échecs
sont conservés, sans exclusion d'autres couplages ni d'autres profils.

## 3. Nouveau circuit

Dans l'ordre indiqué, les sept colonnes sont

    c0=(0,0,1,1;1,1,0,0)
    c1=(1,0,0,1;1,0,0,1)
    c2=(0,2,0,0;0,0,0,2)
    c3=(0,2,0,0;0,0,1,1)
    c4=(0,0,1,1;0,2,0,0)
    c5=(0,1,1,0;1,0,1,0)
    c6=(1,1,0,0;0,0,2,0).

La relation d=(2,−1,1,−1,−1,−1,1) vérifie sum d_i c_i=0.
Le mineur des six premières colonnes aux lignes(0,1,2,3,4,6) vaut−2.
Tous les d_i étant non nuls, c'est un circuit minimal de rang de colonnes6.

D=sum d_i c_i c_i^t annule les deux indicatrices de groupe et l'indicatrice
haute commune, qui sont indépendantes. Le mineur principal de D aux indices
(0,1,2,4,6) vaut−2 ; donc rank D=5 exactement.

## 4. Exposition stricte exacte

Soit t la petite racine de303t²−168t+5=0, dans
(31558/10^6,31559/10^6). Elle vaut(84−sqrt5541)/303 ;
74²<5541<75² prouve que le corps est quadratique. Poser

    x=(3,−6,5,−8;−1,0,1,7)+t(2,−4,9,6;5,0,8,−4).

Le minorant lambda=a+t b est donné par

    a=(−10315/303,−34/303,−2455/101,2989/101,
        1246/303,0,1612/101,0),
    b=(11700/101,3936/101,11586/101,−8076/101,
        2730/101,0,−3744/101,0).

Le vérificateur reconstruit les34orbites, réduit chaque slack dans Q(t)
via t²=(168t−5)/303, puis contrôle exactement :

- sept slacks nuls, précisément les colonnes ci-dessus ;
- les27autres strictement positifs ; leur borne inférieure commune obtenue
  avec l'intervalle rationnel de t est14041367/18937500>0.

Donc le support est EXACTEMENT une face inférieure exposée par ce coût
quadratique de rang un. Ce constat réfute une éventuelle obstruction
universelle qui exclurait tous les circuits de variation de rang cinq
pour le seul motif de l'exposition quadratique inférieure.

Les coordonnées x ne sont pas présentées comme un potentiel optimal IG.
Pour les imposer dans W, soustraire les moyennes pondérées de groupe puis
la composante selon z=(-r,−r,l,l;−r,−r,l,l). Chaque soustraction modifie
c·x d'une constante s=c·(x−x_W) sur cette couche, où x_W est le
potentiel projeté. Le changement
lambda→lambda−2s x+(s²/4)1 conserve alors tous les slacks. Les contraintes
de jauge et d'orthogonalité commune n'obstruent donc pas cette exposition.
La projection n'ajoute aucun nombre au corps Q(t).

## 5. Réalisation des marges CP

Prendre m=9,l=4,r=5,T=4,k=2,h_arith=2 et q≡6 modulo40.
Alors a(q)=7q−5, d*_L=a(q)/8, d*_H=a(q)/10.
Les parties fractionnaires sont fL=5/8,fH=7/10 ; K=6,J=14.
PB donne deux modes avec3hauts marqués et deux avec4 :

    populations A=(1,3,2,3), B=(2,2,1,4).

Elles sont strictement positives. Les marges de couche2 sont

    b=(7/4,21/4,14/5,21/5;7/2,7/2,7/5,28/5).

Sur les sept colonnes de§3, choisir les poids

    beta=(7/4,63/40,63/40,7/8,7/8,7/40,7/40).

Ils sont tous positifs, ont somme7 et satisfont exactement sum beta_i c_i=b.
La couche3 de masse2 peut être complétée indépendamment par B0 uniforme
étiqueté. Le relèvement uniforme UD conserve les marges par mode et état.
Le coût minimal du LP DE COUCHE2 à x fixé est certifié par égalité
primal/dual :

    beta·cost = b·lambda = 198821/6060 + (43974/101)t.

Les27slacksstricts forcent tout optimum de ce LP à être supporté sur les
sept colonnes. Leur rang6 et leur circuit donnent donc exactement la face
optimale beta+s d, avec −7/40≤s≤7/40. Les sept masses sont strictement
positives à l'intérieur de cet intervalle. Sa variation quadratique est D.

Ce nombre de degré2 est un coût de transport à un potentiel choisi,
PAS la constante globale IG. Un potentiel choisi dans un corps quadratique
ne démontre aucune borne ou valeur algébrique pour l'optimum énergétique.

## 6. Portée et prochaine obligation

On dispose désormais simultanément d'un circuit de variation de rang5,
de marges CP positives et d'une exposition strictement sur ses sept orbites.
Il manque encore le point-selle : les deux couches doivent minimiser leur
variance au même potentiel ET satisfaire L_B x=delta après normalisation.
Puis seulement il faudra déterminer le degré de l'énergie, certifier le
dual complet des deux couches et appliquer IG/PB. Aucune de ces obligations
n'est remplacée par les certificats finis présents.
