# Fractions égales : réciproque de l’égalité scalaire

Boucle 26, 10 octobre 2026. Construction et contre-revue Sol6.1Max, avec
dérivations analytiques communes à root. La réduction par les tables binaires
et la preuve du cas T=3 viennent de root ; les bornes par le dénominateur et
leur combinaison générale ont été proposées ici puis relues par root.
Preuve analytique et certificats rationnels distincts. Aucun audit
d’antériorité ni formalisation compilée n’est revendiqué.

## 1. Résultat et contrat

Le contrat est celui de IG : encodeur et transducteur communs à toutes les
préparations et politiques adaptatives, label seulement à l’initialisation,
action avant observation, m états persistants, horloge externe, aucune graine
persistante extérieure. Fixer m,T,r et une classe CP de q ; les marges des
deux couches sont conservées séparément. Poser l=m−r, k=floor(Tr/m),
h=Tr−km. On suppose h>0 et

    f_L=f_H=f ∈ (0,1),     Tf entier.                   (EF.1)

Alors la borne scalaire de SE est atteinte globalement :

    min_delta min_(B∈P) E_B(delta) = m f(1−f),
    C_s = c_IG² f(1−f)/2.                              (EF.2)

Les minima portent sur les profils CP de la classe fixée et leurs noyaux
admissibles. Le témoin peut être choisi rationnel. Avec la nécessité déjà
prouvée dans `scalar_equality_product.md`, cela ferme la réciproque SE sous
h>0. Le cas f=0 possède le profil nul ; aucune affirmation pour h=0 n’est
ajoutée ici. Ce résultat ferme une famille de candidats à une énergie
globalement irrationnelle, sans trancher les classes où les fractions
diffèrent ou Tf n’est pas entier.

## 2. Profil à deux groupes et critère de parité

Le centrage impose mf entier. Si rf et lf sont entiers, le produit de SE
suffit. Supposer désormais eta={rf}∈(0,1), et poser

    a=floor(rf), b=floor(lf)=mf−a−1,
    C=T eta, L=Tf.

C et L sont des entiers entre 1 et T−1. Marquer a+1 hauts et b bas dans C
modes, puis a hauts et b+1 bas dans les T−C autres. Les charges valent
1−f sur les sommets marqués et −f ailleurs. Le profil a la norme minimale
N0=Tm f(1−f), le centrage par mode et le centrage haut. Ces nombres sont
admissibles même si une catégorie est vide. CP fournit la réalisation
entière éventuelle ; les bornes persistantes aux pentes 0 ou 1 sont celles
de UR. Dans le régime présent k=0 donnerait f_H=0 et k=T−1 donnerait
f_L=0. Donc

    T≥3,       1≤k≤T−2,       1≤j≤T−1

pour chacune des couches j=k,k+1.

Le lemme exact de `two_group_parity_criterion.md` est rappelé ici pour que
le raisonnement ne dépende pas d’une vérification numérique. Pour huit
comptes x_(g,t,u)≥0, g,t,u∈{0,1}, à marges entières

    Σx=T,    Σg x=C,    Σt x=j,    Σu x=L,

l’enveloppe convexe des tables entières s’obtient en ajoutant exactement

    masse impaire ≥ (C+j+L) mod 2,
    masse paire   ≥ (T−C−j−L) mod 2.                    (EF.3)

Justification : les bases de la matrice aux colonnes (1,g,t,u) ont
déterminant absolu 1, sauf les deux tétraèdres de parité, de déterminant
absolu 2. Pour le voir, envoyer un sommet à 000 par flips ; un vecteur
unité réduit le déterminant à un mineur 2×2 de valeur absolue au plus 1.
Sinon les autres sommets sont parmi 110,101,011,111 ; seul le triple
110,101,011 a déterminant absolu 2. Tout sommet fractionnaire porte donc
quatre comptes demi-entiers strictement positifs sur une seule parité.
Sur chacune de ses quatre arêtes entre un unique compte opposé w ; les
anciens comptes varient par ±w/2. Le premier zéro arrive pour w entier
impair au moins 1. La coupe w=1 rencontre l’arête en une table entière.
Les deux coupes sont parallèles, tronquent seulement les sommets
fractionnaires et ne créent que des sommets entiers. Pour T=2 elles
peuvent coïncider ; pour T=1 l’assertion est immédiate. Cette preuve
couvre aussi les marges dégénérées.

Dans une couche j, les comptes moyens imposés par les marges séparées sont,
avec G_1=C et G_0=T−C,

    x_(g,1,1)=G_g (j/T)(a+g)/r,
    x_(g,1,0)=G_g (j/T)(r−a−g)/r,
    x_(g,0,1)=G_g ((T−j)/T)(mf−a−g)/l,
    x_(g,0,0)=G_g ((T−j)/T)(l−mf+a+g)/l.             (EF.4)

Ces comptes ont les marges entières requises. Une table entière choisit
les catégories de chaque mode ; un tirage uniforme des modes à l’intérieur
des groupes, puis des sommets à l’intérieur des catégories, la relève en
cellules. Une catégorie vide a un compte moyen nul : elle reste nulle dans
toute décomposition non négative. Une décomposition convexe rationnelle
existe dès EF.3, par algèbre linéaire rationnelle dans ce polytope fini.
Multiplier la loi par m−h ou h donne les marges originales de la couche.

La masse paire de EF.4 s’écrit

    V_j = j A + (T−j) B,
    A = [a(1−eta)+(r−a−1)eta]/r,
    B = [b eta+(l−b−1)(1−eta)]/l.                    (EF.5)

La masse impaire est T−V_j. Il suffit donc de montrer que ces deux masses
sont au moins 1. Nous prouvons même qu’elles sont strictement supérieures
à 1 dans ce régime.

## 3. Bornes uniformes par le dénominateur

Écrire f=s/D sous forme irréductible, D≥2. Comme mf et Tf sont entiers,
D divise m et T. Si m=D, Tr/m est entier puisque D divise T, contredisant
h>0 ; donc m≥2D. Écrire eta=e0/D, avec e0 entier de 1 à D−1, et poser

    epsilon=min(eta,1−eta),  e=D epsilon≥1,
    z_j=j/r+(T−j)/l.

Dans A et B, les coefficients non négatifs de eta et 1−eta totalisent
respectivement r−1 et l−1. Leurs compléments ont r+1 et l+1 coefficients.
Ainsi

    A≥epsilon(1−1/r),       B≥epsilon(1−1/l),
    1−A≥epsilon(1+1/r),   1−B≥epsilon(1+1/l).

Il en résulte

    V_j ≥ epsilon(T−z_j),
    T−V_j ≥ epsilon(T+z_j) > T/D ≥1.                  (EF.6)

La centralité des couches fournit la borne stricte

    z_j = 2T/m + (j−Tr/m)(1/r−1/l)
        < 2T/m+1 ≤ T/D+1.                           (EF.7)

En effet |j−Tr/m|<1, car h>0, et |1/r−1/l|<1. Aucune borne sur une
grille de noyaux n’intervient.

Si D≥3 et T≥2D, EF.6–7 donnent

    V_j > (T−T/D−1)/D ≥ 2−3/D ≥1.                  (EF.8)

Comme D divise T, il ne reste que T=D ou D=2. Supposer T=D≥4. Si e≥2,

    V_j > e(D−2)/D ≥1.                             (EF.9)

Si e=1, eta appartient à {1/D,1−1/D}. La masse paire s’écrit directement,
sans changer les types ni les groupes,

    V_j = D/2 [1+(1−2eta)(1−2j/D)(1−2f)]
                    −2(D−1) z_j/D².               (EF.10)

On a |1−2eta|=1−2/D. Les entiers j et Df sont entre 1 et D−1, donc
les deux autres facteurs ont une valeur absolue au plus 1−2/D. La partie
produit de EF.10 est ainsi au moins

    D/2 [1−(1−2/D)^3] = 3−6/D+4/D².

EF.7 donne z_j<2. Par conséquent

    V_j > 3−10/D+8/D²
        = 1+2(D−1)(D−4)/D² ≥1.                    (EF.11)

Cela traite tous les dénominateurs D≥4, ainsi que tous leurs multiples
T≥2D. Les deux petits cas ci-dessous terminent la preuve générale.

## 4. Dénominateur 2 et cas T=3

Pour D=2, f=eta=1/2 et T est pair, T≥4. Comme rf n’est pas entier, r et
l sont impairs. EF.5 donne exactement

    V_j=T/2−z_j/2.

Si r,l≥3, z_j≤T/3 et V_j≥T/3≥4/3. Si r=1,l≥3, la centralité donne
j≤T/(l+1)+1≤T/4+1, puis

    z_j≤T/3+2j/3≤T/2+2/3,
    V_j≥T/4−1/3≥7/6                    pour T≥6.

Pour T=4,r=1, m=l+1≥4 : m=4 donnerait h=0, et m>4 donnerait k=0,
impossible pour f_H>0. Le cas l=1 est symétrique. Enfin r=l=1 donne
m=2 et h=0. Ainsi D=2 est entièrement traité.

Pour T=D=3, f vaut 1/3 ou 2/3. Complémenter le marquage puis échanger
les types au besoin permet de prendre f=eta=1/3, r≡1 mod 3 et l≡2
mod 3. Le régime non trivial impose k=1, donc

    1/3 < r/m < 2/3.

Si r=1, cette inégalité exigerait l<2, alors que l≡2 mod 3. Si l=2,
elle exigerait r<4, alors que r≡1 mod 3 ; r=1 serait encore exclu.
Donc r≥4,l≥5. Les deux couches j=1,2 vérifient

    V_j = (15−j−4[j/r+(3−j)/l])/9,
    V_1≥19/15,    V_2≥17/15.

En outre V_j≤(15−j)/9≤14/9, donc T−V_j≥13/9. Les deux masses sont
strictement supérieures à 1. Avec EF.3–4, toutes les couches possèdent
leur loi rationnelle de cellules à charge totale nulle. Ainsi
L_B delta=T delta et E_B(delta)=N0/T, ce qui prouve EF.2.

## 5. Trois classes certifiées et une extension réfutée

Les expériences ont été limitées aux trois classes suivantes. La recherche
sur les noyaux n’a consisté qu’en un problème de faisabilité rationnelle
sur les orbites de cellules à charge totale nulle.

| m,T,r ; classe de q | f | plafonds hauts par mode | C_s exact | orbites positives / toutes |
|---|---:|---|---:|---:|
| 9,3,4 ; 4 mod 10 | 2/3 | 2,3,3 | 100/6561 | 10/10 |
| 8,4,3 ; 9 mod 15 | 1/2 | 1,1,2,2 | 225/25088 | 8/20 |
| 10,15,1 ; 8 mod 27 | 4/5 | trois 0 et douze 1 | 729/2000000 | 6/16 |

Les seuils CP sont respectivement 54,64,300. Six tenseurs entiers sont
recomptés directement : q=54,64 ; q=69,84 ; q=305,332.

Dans la première classe, tous les profils minimaux, à permutations des
modes et des sommets près, ont j_t∈{1,2,3,4}, Σj_t=8. Ce sont exactement

    (1,3,4), (2,2,4), (2,3,3).

Les deux premiers sont infaisables sur la face de charge nulle, avec
certificats de Farkas yA≥0 et yb<0 valant respectivement −27/5 et −12/5.
Le troisième est faisable. Cela réfute l’extension abusive « tout profil
minimal atteint la borne scalaire ». Cela ne contredit ni EF.2 ni
l’existence du profil équilibré. Les profils infaisables sont conservés
avec toutes leurs orbites et leurs duals, sans remplacer un échec local
par une impossibilité globale.

Les témoins fournissent aussi trois familles paramétriques à deux groupes
de modes : remplacer chaque état par d clones, donc (m,r) par (dm,dr),
conserver T et la classe de q, répéter chaque charge d fois, et donner
à chaque cellule de clones le poids ancien divisé par d^(T−1). Chaque
clone retrouve exactement la marge de son état original, les masses de
couche sont multipliées par d, et les sommes de charges restent nulles.
Les fractions et c_IG sont inchangés ; N0 et E sont multipliés par d,
donc C_s reste inchangé. Le nombre de hauts marqués par mode devient
d j_t, ce qui est un profil minimal à deux groupes, sans être forcément
le profil équilibré de UR. Ces familles ont rf non entier lorsque 3 ne
divise pas d, d est impair, ou 5 ne divise pas d, respectivement. Ce
relèvement est une preuve paramétrique ; aucune grille de d n’a été lancée.

## 6. Certificats, indépendance et reproduction

`experiments/round26_equal/build_cases.py` utilise seulement le simplex
Fraction de phase I et le constructeur CP préexistants, en lecture seule.
`check_cases.py` n’importe ni le constructeur ni aucun solveur. Il
reconstruit les catégories et toutes les orbites, vérifie les marges
séparées, les poids rationnels et les duals de Farkas, et recompte les
six tenseurs entiers. Pour les trois témoins, il contrôle aussi le dual
global h=delta/T : avec y_(couche,i)=T h_i², pour chaque cellule e,

    y·a_e−q_e(h)=(Σ_(i∈e)h_i)²≥0,
    b·y=N0/T,       2 delta·h−b·y=N0/T.

Cette inégalité est vérifiée sur toutes les orbites des couches actives,
y compris hors de la face de charge nulle. La norme N0 est minimale sur
tous les profils CP de la classe, ce qui rend les valeurs C_s globales.
Huit mutations invalides sont rejetées. Les empreintes des fichiers du
lot et des dépendances gelées sont conservées dans le manifeste. Une
seule expérience de calcul a tourné à la fois ; chaque commande possède
une alarme à 470 secondes. Le temps observé des cinq profils est inférieur
à une seconde. L’absence initiale de l’alias `python` est enregistrée ;
les commandes reproductibles utilisent `python3`.

    python3 experiments/round26_equal/build_cases.py /tmp/round26_equal_cases.json
    python3 experiments/round26_equal/check_cases.py /tmp/round26_equal_cases.json
    python3 experiments/round26_equal/reproduce.py

La preuve universelle des sections 2–4 est analytique : elle n’utilise
aucun nombre de cas testés comme prémisse.
