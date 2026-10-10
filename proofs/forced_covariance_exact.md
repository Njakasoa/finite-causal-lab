# Constante exacte pour une famille infinie de covariances forcées

Boucle 20, 10 octobre 2026. Preuve analytique avec certificat d'identités
rationnelles universelles et de signes, contrôlé par un programme indépendant.
Ce statut ne désigne ni une formalisation compilée ni une nouveauté établie.

## FX.1 — Énoncé et contrat

Reprendre le contrat opérationnel IG et FC : UN encodeur et UN transducteur
pour TOUTES les préparations et politiques adaptatives ; le label n'est lu
qu'à l'initialisation, action avant observation i+u modulo n ; m états
comptent toute mémoire persistante, horloge externe, aucune graine persistante
extérieure. M_q est le minimum de norme multilinéaire entière, lambda_q la
relaxation GH et le succès optimisé est M_q^(-3).

Fixer un entier PAIR r>=4, puis

    T=3, m=2r+1, l=r+1, n=mq+r,
    q0=1+3r/2, P0=3r(r+1)/gcd(r+2,6),
    P(r)=12r^4+13r^3−12r^2−18r−4,
    A(r)=108r^4+5r^3−160r^2−28r+48.

Alors, sur TOUTE la classe q=q0 modulo P0, q→infini,

    q^3(M_q−lambda_q) → C(r),
    C(r)=3r^2(r+1)^2 A(r) / [16(2r+1)^5 P(r)].        (FX.1)

Cette constante est STRICTEMENT supérieure à la borne scalaire AC au profil
minimal. Les profils minimaux sont les seuls profils possibles des optima
entiers pour q assez grand dans cette classe. Cela ne détermine ni la valeur
exacte à q fini ni tous les tenseurs minimisants. Les paramètres r et T sont
fixés avant q ; aucune uniformité en r n'est affirmée.

Le cas r=2 relève de VO, avec C(2)=11502/978125. Il ne faut PAS substituer
r=2 dans FX.1 : certains poids de la construction intérieure deviennent
négatifs. L'extension aux r impairs échoue déjà sur l'arithmétique de FC.3.

## FX.2 — Profil et problème inverse

FC.3 classe tous les profils minimaux, uniques à symétries près. Catégories :
A0 bas non marqués, A1 bas marqué, A2 hauts ; B0 bas, B1 hauts non marqués,
B2 haut marqué dans chacun des deux autres modes B,C. Poser

    fL=1/(3l), fH=2/(3r),
    delta=(-fL,1−fL,−fH,−fL,−fH,1−fH),
    K=(r,1,r,2l,2(r−1),2),
    uL=2(r+2)/(3l), uH=(r+2)/(3r),
    N=(9r^2+4r−4)/(3rl),
    D=(27r^4+13r^3−36r^2−12r+8)/(9r^2l^2),
    c=3rl/[2(2r+1)^2].

K compte les sommets, avec B,C réunis. Le polytope 𝒫 impose à chaque sommet
ses degrés u_type et 1−u_type dans les couches hautes j=1,2. Pour tout
B∈𝒫, L_B=3I−Σ_e B_e1_e1_e^t et

    Phi(B,delta)=c^2/(2m) sup_x [2delta·x−x·L_Bx].

L'énergie est infinie si delta n'est pas dans l'image de L_B. Pour démontrer
le minimum global, il suffit d'un B* et d'un h tels que L_B*h=delta, puis
d'un majorant linéaire en B de Q_B(h)=h·L_Bh, saturé en B*. Le majorant
ci-dessous porte sur TOUTES les cellules centrales, sans hypothèse de
symétrie sur le concurrent. Les symétries servent à décrire le candidat.

## FX.3 — Construction positive sur neuf orbites

Poser J=36r^3+23r^2−43r−34 et

    t=(36r^6−61r^5−2r^4+283r^3+52r^2−280r−136)/(3rlJ).

Une ligne désigne A et la paire NON ordonnée B,C. Répartir uniformément sa
masse sur toutes les cellules de l'orbite.

| j | A | B,C | Masse |
|---|---|---|---|
| 2 | 2 | 0,2 | (32r^3+20r^2−34r−36)/J |
| 2 | 2 | 0,1 | (72r^4−122r^3−192r^2+120r+176)/(3J) |
| 1 | 2 | 0,0 | (r+2)/3 |
| 2 | 1 | 1,1 | (r−1)/(3l) |
| 1 | 1 | 0,1 | 2(r+2)/(3l) |
| 2 | 0 | 1,2 | (48r^4−112r^3−162r^2+144r+136)/(3rJ) |
| 2 | 0 | 1,1 | t |
| 1 | 0 | 0,2 | 2(r+2)/(3r) |
| 1 | 0 | 0,1 | 2(r+2)(r^2−r−1)/(3rl) |

Les quatre autres orbites centrales ont masse nulle. Tous les numérateurs
et dénominateurs affichés ont, après r=4+s, des coefficients non négatifs
et un terme constant positif. Les neuf masses sont donc positives pour
TOUT r réel>=4. La somme des incidences de chaque catégorie dans chaque
couche est K_i u_type, respectivement K_i(1−u_type). La symétrie B↔C et
l'uniformité interne transforment ces six identités en tous les degrés
individuels. Ainsi B*∈𝒫. Toutes les cellules positives portent zéro ou un
sommet marqué : la variance vaut D, comme dans FC.5.

## FX.4 — Inverse et certificat dual global

Définir h=H/(6P(r)), avec les six numérateurs dans l'ordre des catégories :

    H_A0=−4+12r+7r^2−12r^3,
    H_A1=−16r−42r^2+7r^3+36r^4,
    H_A2=20+30r−14r^2−24r^3,
    H_B0=10r+5r^2−12r^3,
    H_B1=24+28r−16r^2−24r^3,
    H_B2=24−6r−59r^2−r^3+36r^4.

Les identités rationnelles donnent les deux centrages par mode,
L_B*h=delta, et

    h_A0+h_B1=h_A2+h_B0,
    delta·h=A(r)/(6P(r))=:E(r).                       (FX.2)

L'inverse est pris dans l'espace complet des sommets : l'action calculée
sur chaque catégorie, constante par symétrie, vaut bien delta à CHAQUE
sommet. Une projection sur seulement six coordonnées ne suffit pas sans
cet argument. Puisque L_B* est symétrique positif, L_B*h=delta implique
que l'énergie étendue est finie et égale à delta·h, même avec un noyau.

Pour vérifier le dual, poser

    F(x,y,z)=3(x²+y²+z²)−(x+y+z)²,
    d=h_B2−h_B1=rJ/(6P)>0,
    g=h_A1−h_A0=(4−28r−49r²+19r³+36r⁴)/(6P)>0.

Dans chaque couche, prendre p_B0=p_B1=0, et les autres potentiels :

    p1_A0=F(h_A0,h_B0,h_B1),
    p1_A1=F(h_A1,h_B0,h_B1),
    p1_A2=F(h_A2,h_B0,h_B0),
    p1_B2=F(h_A0,h_B0,h_B2)−p1_A0,
    p2_A0=F(h_A0,h_B1,h_B1),
    p2_A1=F(h_A1,h_B1,h_B1),
    p2_A2=F(h_A2,h_B0,h_B1),
    p2_B2=F(h_A2,h_B0,h_B2)−p2_A2.

Sur les neuf orbites positives, Σ_v p_j,v−F(h_e)=0. Sur les quatre autres,
les différences valent :

| j | A | B,C | Différence duale |
|---|---|---|---|
| 2 | 1 | 2,2 | 2d(2g+d) |
| 2 | 1 | 1,2 | 2dg |
| 1 | 1 | 0,2 | 2dg |
| 2 | 0 | 2,2 | 2d² |

Ces treize cas couvrent toutes les catégories de cellules centrales.
La positivité de P,J et du numérateur de g suit encore de r=4+s.
Pour tout concurrent, même non symétrique,

    Q_B(h)=Σ_e B_e F(h_e) ≤ Σ_(j,v) d_v^(j) p_j,v
           =Q_B*(h)=delta·h=E(r).

Le test x=h dans la représentation variationnelle donne
Phi(B,delta)>=c²(2E−Q_B(h))/(2m)>=c²E/(2m), avec égalité en B*.
C'est un certificat GLOBAL sur 𝒫, pas un minimum restreint à la face de
variance D. En remplaçant E par FX.2, on obtient exactement FX.1.

## FX.5 — Exclusion des autres profils et récupération entière

FC.3 donne N'>=N+2 pour tout autre profil central. La borne AC(N') est
croissante sur N'>=N, et les identités de signes du certificat établissent

    c² N²/[2m(3N−D)] < C(r)
        < c² (N+2)²/[2m(3(N+2)−D)]                 (FX.3)

pour tout réel r>=4. Ces deux différences sont des fractions dont les
numérateurs et dénominateurs translatés en r−4 ont des coefficients non
négatifs et un terme constant positif. Ce certificat algébrique fini est
archivé et vérifié ; ce n'est pas une interpolation de signes observés.
Ainsi chaque profil non minimal coûte strictement plus que C(r).
ES/EL et IG imposent l'équilibre central et un ensemble fini de profils
aux optima pour q assez grand ; l'écart strict les exclut alors.

FC.6 construit une graine et un incrément entier pour CHAQUE q=q0+tP0.
Pour récupérer B*, fixer d'abord epsilon>0 rationnel et mélanger avec le
point strictement positif B0 d'IG. Choisir D0 multiple de P0 avec
D0 B_epsilon entier. Pour chacune des classes modulo D0 contenues dans
q0 modulo P0, les graines de FC.6 fournissent le décalage entier nécessaire.
Appliquer IG à q→infini, epsilon fixé, puis epsilon→0. Il n'y a ni échange
de limites ni hypothèse que le tenseur rationnel B* soit déjà un calendrier
entier. La minoration IG et l'exclusion FX.3 s'appliquent uniformément sur
les sous-classes finiment nombreuses. Elles donnent la limite sur toute
la classe annoncée. Comme lambda_q/q→1, on a aussi

    q^4[1−(lambda_q/M_q)^3] → 3C(r).

## FX.6 — Vérification indépendante et portée

`experiments/round20/symbolic_family.py` construit le certificat en fonctions
rationnelles exactes. `certificates/forced_family_exact.py` n'importe ni ce
constructeur ni son algèbre symbolique. Il contrôle la couverture des treize
orbites, les marges, les six coordonnées de l'inverse, le centrage, les
inégalités duales, les valeurs, les signes et les deux exclusions de FX.3.

Le vérificateur construit un dénominateur commun Q. Si G=deg Q et H majore
les degrés des numérateurs remontés à Q, chaque identité contrôlée, une fois
multipliée par Q^4, a degré au plus 4H+4. Les fractions élémentaires N,D,c
sont incluses, et les identités qui réduisent N et D à ces expressions sont
contrôlées avant leur utilisation. Au plus quatre facteurs rationnels et
quatre degrés polynomiaux explicites apparaissent dans un terme. Le dossier
actuel donne degré<=352 ; 353 zéros rationnels DISTINCTS établissent alors
chaque identité universelle par le théorème élémentaire des racines d'un
polynôme. Les signes sont prouvés par les coefficients en r−4, jamais par
ces évaluations. Les restrictions opérationnelles restent r entier pair.

Les explorations des extrémités et du milieu de la face n'avaient pas de
dual positif pour r>=4 ; elles sont conservées comme tentatives échouées.
La construction intérieure est distincte. Ni les calculs exploratoires,
ni cette preuve dans notre modèle, ne prouvent la nouveauté historique.
