# Quatre tours binaires : exclusion indépendante des couches extérieures

10 octobre 2026, boucle quatorze, base `0c8f22c`. Preuve analytique,
constantes recalculées en fractions exactes ; aucune formalisation compilée.
Relecture intégrale par le sous-agent construction et contrôle séparé des
constantes par root, sans défaut identifié. Texte gelé après ces revues.
Les outils de concavité et de stabilité AM–GM sont connus. Cette note
ne déduit aucune priorité de l'audit `../literature/round14.md`.

## 1. Contrat et énoncé conditionnel

On conserve le contrat robuste : un même encodeur et les mêmes noyaux
pour toutes les préparations et politiques adaptatives, action avant
observation, deux états persistants comptés, temps externe, aucune
graine persistante extérieure. La réduction du laboratoire donne la
norme multilinéaire l4 d'un tenseur entier non négatif A de format
2×2×2×2 et de masse n=2q+1. Le succès vaut nu(A)^(-4).

**Proposition FL.1.** Si q>=4, tout minimiseur parmi les tenseurs dont
les quatre marges sont (q,q+1) est porté sur les couches de Hamming 2
et 3. Plus précisément, il existe un tenseur entier B à ces marges tel
que tout tenseur entier équilibré possédant une cellule positive dans
les couches 0,1 ou 4 ait nu(A)>nu(B).

L'équilibre des marges est une HYPOTHÈSE de cette proposition ; son
exclusion globale pour les minimiseurs entiers relève d'une autre preuve.
Les petits q=1,2,3 ne sont pas couverts par les constantes ci-dessous.

## 2. Pénalité exacte d'une couche extérieure

Spécialiser GH à m=2,T=4,n=2q+1. Les masses relaxées sont a=2q−1 sur
la couche 2 et b=2 sur la couche 3. Écrire

    lambda = max_(z>0) [(2q-1)z^2+2z^3]/(1+z^4),
    P_q(z) = 2(2q-1)+6z-2(2q-1)z^4-2z^5.

La racine positive z=z_*>1 de P_q est unique et maximise le quotient.
Les vecteurs maximisants communs sont (u,v), avec v=zu et u^4+v^4=1.
Soit N_j la masse de la couche j d'un concurrent équilibré. Alors

    sum_j N_j=2q+1,      sum_j j N_j=4(q+1).

La droite entre (2,z²) et (3,z³) a pour défauts

    D_0 = 1-3z²+2z³ = (z-1)²(2z+1),
    D_1 = z-2z²+z³ = z(z-1)²,
    D_2 = D_3 = 0,
    D_4 = z⁴-2z³+z² = z²(z-1)².

L'évaluation diagonale donne exactement

    nu(A) >= lambda + [N_0 D_0+N_1 D_1+N_4 D_4]/(1+z⁴).

Si une cellule entière extérieure est positive, N_0+N_1+N_4>=1,
d'où

    nu(A) >= lambda + z(z-1)²/(1+z⁴).                 (FL.1)

## 3. Un candidat entier avec toutes les paires disponibles

Poser h=floor((q−1)/3), s=q−1−3h, donc s appartient à {0,1,2}.
Identifier les quatre modes à 0,1,2,3. Placer un label dans chacun des
deux triples omettant respectivement 0 et 1. Ajouter h exemplaires de
chaque paire, puis les paires résiduelles suivantes :

| s | Paires ajoutées, avec multiplicité |
|---|---|
| 0 | 01 |
| 1 | 01, 02, 13 |
| 2 | 01, 02, 12, 13, 03 |

Les degrés résiduels sont (s+1,s+1,s,s), donc les degrés de la couche
des paires sont (q,q,q−1,q−1). Avec les triples, chaque marge haute
vaut q+1 et chaque marge basse q. La masse des paires est 2q−1.
Ce candidat B est entier, et chacune des six paires a poids au moins h.
Pour q>=4, h>=1.

Dans les coordonnées probabilistes p_i=x_(i,1)^4, la fonction objective
est une somme concave de moyennes géométriques :

    F_B(p)=sum_e B_e prod_(i=0..3) p_(i,e_i)^(1/4),
    p_(i,1)=p_i, p_(i,0)=1-p_i.

Au point diagonal p*=(v⁴,v⁴,v⁴,v⁴), sa valeur est lambda.

## 4. Défaut de tangente uniforme

Pour q=4, la substitution exacte donne

    P_4(17/16) = -91841/524288 < 0.

Le coefficient de q dans P_q(z) est 4(1−z⁴)<0 pour z>1. Il s'ensuit
que, pour tout q>=4,

    1<z<17/16,    z⁴<(17/16)⁴=83521/65536<3/2.

Les deux coordonnées p*_0=1/(1+z⁴), p*_1=z⁴/(1+z⁴) sont donc
supérieures à 2/5. Pour tout p dans le cube fermé, les ratios
R_i=p_(i,e_i)/p*_(e_i) appartiennent à [0,5/2].

On utilise le raffinement classique suivant :

    (sum_i R_i)/4 - (prod_i R_i)^(1/4)
      >= (1/16) sum_(i<j) (sqrt(R_i)-sqrt(R_j))²
      >= (1/160) sum_(i<j) (R_i-R_j)².               (FL.2)

La première inégalité est AM–GM appliquée aux racines carrées, puis
l'identité de variance ; c'est le cas uniforme du théorème 0.1 d'Aldaz,
*Self-improvement of the inequality between arithmetic and geometric
means*, [préprint primaire](https://arxiv.org/pdf/0807.1788), pp.1–2.
La seconde utilise (sqrt(R_i)+sqrt(R_j))²<=10. Si les deux nombres sont
nuls, l'inégalité est immédiate, sans division par zéro.

Noter Delta_i=p_i−v⁴, et Delta_(i,1)=Delta_i,
Delta_(i,0)=−Delta_i. Pour une cellule, le défaut entre sa tangente en
p* et sa valeur est son monôme en p* multiplié par le membre gauche de
FL.2. Pour une paire, ce monôme vaut z²/(1+z⁴)>2/5.
Les autres cellules ont un défaut non négatif. Ainsi

    F_B(p*)+grad F_B(p*) dot Delta-F_B(p) >= (h/400) Q(Delta),

    Q(Delta)=sum_(e:|e|=2) sum_(i<j)
      [Delta_(i,e_i)/p*_(e_i)-Delta_(j,e_j)/p*_(e_j)]². (FL.3)

Poser S=1/p*_0 et U=1/p*_1. Pour chaque paire de modes, les motifs
00 et 11 apparaissent chacun une fois parmi les six cellules ; 01 et
10 apparaissent chacun deux fois. La matrice de Q possède donc

    diagonale : 9(S²+U²),
    hors diagonale : -(S²+U²)+4SU.

Ses valeurs propres sont 6(S+U)² sur les constantes et
10(S²+U²)−4SU sur leur orthogonal, avec multiplicité trois.
Comme S+U=SU>=4, elles valent au moins 96 et 64 respectivement.
En conséquence, sur TOUT le cube, y compris son bord,

    F_B(p) <= lambda + g dot Delta - (4h/25)||Delta||²,
    g=grad F_B(p*).                                  (FL.4)

## 5. Gradient d'arrondi et comparaison stricte

Noter t_i le nombre de triples qui omettent le mode i. Pour B,
t=(1,1,0,0), et poser delta_i=t_i−1/2. Le vecteur delta a norme
euclidienne carrée un. Les degrés de paire hauts et bas sont
q−1+t_i et q−t_i ; ceux des triples sont 2−t_i et t_i.
Différencier explicitement F_B donne

    4g_i = z^(-2)(q-1+t_i)-z²(q-t_i)
           +z^(-1)(2-t_i)-z³t_i
         = -delta_i (z-1)(z²+z^(-2)).                (FL.5)

Le terme constant pour t_i=1/2 s'annule par l'équation P_q(z)=0.
En maximisant le quadratique FL.4 sur R⁴, on obtient

    nu(B)-lambda <= 25||g||²/(16h)
      = 25(z-1)²(z²+z^(-2))²/(256h).                (FL.6)

La fonction z²+z^(-2) est croissante pour z>=1, et

    (17/16)²+(16/17)² = 149057/73984 < 101/50.

Puisque h>=1,

    nu(B)-lambda
      < [10201/25600](z-1)²
      < (2/5)(z-1)²
      < z(z-1)²/(1+z⁴).                             (FL.7)

La dernière inégalité utilise z>1 et 1+z⁴<5/2. Comparer FL.7 à FL.1
exclut strictement toute cellule extérieure chez un minimiseur équilibré
et prouve FL.1 pour tout q>=4.

## 6. Vérification et limites

Les trois substitutions rationnelles de la section 4 et de FL.7 ont été
recalculées avec `fractions.Fraction` dans une commande Python standard,
un seul processus, sans solveur :

    z=Fraction(17,16)
    P4=14+6*z-14*z**4-2*z**5
    assert P4 == Fraction(-91841,524288)
    assert z**4 < Fraction(3,2)
    assert z*z+1/(z*z) < Fraction(101,50)
    assert Fraction(25,256)*Fraction(101,50)**2 == Fraction(10201,25600)
    assert Fraction(10201,25600) < Fraction(2,5)

Ces calculs contrôlent des constantes de la preuve, sans remplacer ses
quantificateurs universels. Aucun nouveau fichier de certificat n'est
nécessaire pour ces identités élémentaires. Le candidat B ne prétend pas
être optimal à l'intérieur des couches 2 et 3. La minimisation de cette
famille, les marges déséquilibrées et les petits q sont traitées séparément.
