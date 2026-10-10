# ID — Dilatation intérieure d'une classe extrême

Boucle32, basee7e0e24. Preuve par identités rationnelles et certificat
indépendant ; la découverte flottante n'est pas une prémisse. Aucune
formalisation compilée ni nouveauté historique établie. Une seule nouvelle
classe a été explorée, (m,T,r,q)=(32,3,20,19).

## ID.1 — Contrat, profil canonique et portée globale

On conserve exactement IG/CP : un encodeur et un transducteur communs à
toutes préparations et politiques adaptatives, label initial seulement,
action avant observation i+u modulo n, m états persistants, horloge externe,
aucune graine extérieure persistante. m,T,r sont fixés avant q→∞ dans sa
classe arithmétique. Les tenseurs continus B gardent les marges de chacune
des deux couches séparément ; leur masse totale est m. Le résultat porte
sur la constante asymptotique IG, pas sur une valeur finie en q.

Pour m32,T3,r20,l12,q≡19mod45, on a k1,h28 et

    a=4q−20, dL*=2(q−5)/9, dH*=(q−5)/15,
    fL=1/9, fH=14/15, K=l fL+r fH=20.

Les deux modes A et le singleton S du profil canonique PB ont, dans
l'ordre L0,L1,H0,H1, les populations

    A=(11,1,1,19), S=(10,2,2,18).

Les charges sont δ=(-1/9,8/9,−14/15,1/15), dans chaque groupe. Les
effectifs totaux des huit catégories sont K_i=(2A,S). Chaque mode est
centré et la somme des charges hautes sur les trois modes est nulle.
Les marges de couche1 par sommet valent uL=2/9,uH=1/15 ; celles de
couche2 sont leurs compléments. Le checker contrôle CP aux degrés entiers
de la graine q199≥2mT, avec période45 et bornes persistantes.

PB prouve que le minimum GLOBAL de cette classe est celui de ce profil
canonique. Il suffit donc de certifier son énergie sur le polytope complet.
Le résultat n'affirme pas que tous les profils globaux ex aequo sont
canoniques, ni que la localisation sur V vaut en général.

## ID.2 — Certificat complet de l'énergie

Noter c=(c_i) les huit comptes d'une orbite : deux choix dans A, un dans S,
avec un ou deux états hauts. Il y a28orbites. Leur masse est β_c ; à
l'intérieur de chacune, on répartit uniformément sur les cellules
étiquetées. Poser γ=45/128 et p_i=γδ_i. Pour un potentiel invariant p,

    Q_c(p)=3Σ_i c_i p_i²−(Σ_i c_i p_i)².

Voici les seules masses positives du certificat β4. Une paire de catégories
A indique leur multiensemble ; sa masse est celle de l'orbite entière.

| Couche | Catégories A | Catégorie S | Masse |
|---|---|---|---:|
| 1 | L0,L0 | H1 | 8/9 |
| 1 | L0,H1 | L0 | 20/9 |
| 1 | L0,H1 | L1 | 14/45 |
| 1 | L0,H0 | L1 | 2/15 |
| 1 | L0,L1 | H1 | 14/45 |
| 1 | L0,L1 | H0 | 2/15 |
| 2 | H1,H1 | L0 | 70/9 |
| 2 | H0,H1 | L1 | 14/9 |
| 2 | L1,H1 | H0 | 14/9 |
| 2 | L0,H1 | H1 | 742/45 |
| 2 | L0,H1 | H0 | 14/45 |
| 2 | L0,H0 | H1 | 14/45 |

Les marges séparées de ces masses sont K_i u_i et K_i(1−u_i).
La stationnarité est l'identité rationnelle, pour chaque catégorie i,

    3K_i p_i−Σ_c β4_c c_i(c·p)=K_i δ_i.              (ID.1)

Elle donne L_B p=δ, après division par les effectifs de chaque catégorie.
Le potentiel est centré dans chacun des trois modes. Son énergie vaut

    E=Σ_i K_i δ_i p_i=41/16.

Pour vérifier l'optimalité sur TOUTES les cellules, poser M=Σ_i c_i mark_i,
μ1=52/45, μ2=89/45 et définir, dans la couche j,

    λ_(j,i)=3γ²δ_i²−γ²(3−2μ_j)mark_i−γ²(μ_j²−2)/3.

Comme c·δ=M−μ_j et Σ_i c_i=3, on obtient exactement

    c·λ_j−Q_c(p)=γ²(M−1)(M−2)≥0.                  (ID.2)

L'égalité vaut exactement pour M1 ou2. Toutes les masses du tableau y
sont portées. Par les marges et ID.1,

    Σ_(j,i) K_i u_(j,i) λ_(j,i)=E.

Pour tout B admissible, la formule variationnelle donne
F(B,δ)≥2δ·p−p'L_Bp≥2E−E=E. Le tableau atteint E grâce à ID.1.
La symétrisation conserve δ et le polytope ; le dual invariant est donc
aussi valable sur chaque cellule étiquetée, et contre les couplages
non invariants. PB conclut à la valeur globale de la classe IG :

    E_global=41/16,
    C=c_IG² E_global/(2m)=83025/16777216,
    c_IG=45/128.

Contrôle scalaire supplémentaire : N0=328/45, D=2296/2025 et
N0²/(3N0−D)=41/16. Ce contrôle n'est pas utilisé à la place de ID.1.
La faisabilité de V seule n'aurait pas suffi à prouver l'optimalité inverse.

## ID.3 — Localisation et contrastes pour cette classe

ID.2 est strictement positif hors de M1/2. Tout couplage optimal du
profil canonique doit donc être porté par V, y compris s'il n'est pas
invariant. C'est une conséquence du dual complet, et non une hypothèse de
l'optimisation. Il y a20orbites tendues, dont12dans le témoin.

Le certificat contient un arbre de95arêtes sur les96sommets étiquetés,
porté par des cellules de masse positive. Ainsi L_B est positif sur U
pour ce témoin. La stricte concavité du dual quadratique correspondant
implique l'unicité du potentiel optimal global sur U. Dans les coordonnées
CM, ce potentiel vérifie

    x=u=z=w=45/128, y=0.

Les deux inégalités faibles entre groupes sont ici des égalités. Aucun
énoncé universel sur leurs signes ne découle de ce cas. Les rangs sur les
20orbites tendues valent12pour les marges et16après stationnarité ; ces
rangs ne prouvent pas l'unicité du couplage, que nous ne revendiquons pas.

## ID.4 — Prolongement exact à une famille de dilatations

Fixer maintenant un entier s≡1mod3,s≥4, puis fixer m=8s,r=5s,T3 avant
de faire tendre q→∞ dans la classe19mod45. Les fractions et les pentes
restent les mêmes. Le profil canonique a les populations

    A_s=((8s+1)/3,(s−1)/3,(s−1)/3,(14s+1)/3),
    S_s=((8s−2)/3,(s+2)/3,(s+2)/3,(14s−2)/3).

Elles sont entières et strictement positives. Les dérivées formelles des
populations sont identiques dans les trois modes :

    n'=(8/3,1/3,1/3,14/3).

Il s'agit de populations rationnelles servant à une identité affine, pas
d'un profil CP entier à huit états. Cela n'attribue aucune énergie nouvelle
à la classe SA d'origine.

Construire une direction β' explicite comme suit. Un défaut est L1 ou H0.
Dans chaque couche, choisir uniformément la position des états hauts
parmi les trois modes. Noter X le nombre de défauts bas, Y celui de défauts
hauts. Leurs lois sont

| Couche | (X,Y) | Probabilité |
|---|---|---:|
| 1 | (0,0) | 7/9 |
| 1 | (1,0) | 7/45 |
| 1 | (1,1) | 1/15 |
| 2 | (0,0) | 13/15 |
| 2 | (0,1) | 1/45 |
| 2 | (1,1) | 1/9 |

Placer ensuite les X défauts uniformément parmi les bas et les Y défauts
uniformément parmi les hauts. Les masses totales de couche sont1et7.
Agrégées sous A2/S1, ces lois donnent16masses orbitales positives.
Explicitement, pour c de couche j,

    β'_c = b_j [2!/Π_(i∈A)c_i!] P_j(X,Y)
                  /[3 binom(3−j,X) binom(j,Y)],
    b_1=1, b_2=7.

Les moyennes des défauts valent respectivement (2/9,1/15) et(1/9,2/15).
Elles donnent les marges dérivées de n'. La stationnarité dérivée est

    3K'_i p_i−Σ_c β'_c c_i(c·p)=K'_i δ_i,
    K'=(2n',n').                                    (ID.3)

On peut la contrôler directement par les six probabilités du tableau.
Par exemple, pour D_j=X−Y, les covariances avec X dans les couches1/2
sont49/405 et1/405 ; celles avec Y sont−7/675 et−13/675.
Après pondération par1et7, elles valent56/405 et−98/675.
Ce sont exactement (7/45)fois les normes internes bas8/9 et haut14/15,
avec le signe opposé pour le défaut haut. L'échangeabilité des trois
modes et les marges donnent les mêmes identités pour chaque catégorie ;
ID.3 est également vérifiée, sans solveur, sur ses huit coordonnées.

Définir alors

    β_s=β4+(s−4)β'.                                 (ID.4)

Ces masses sont non négatives. Les marges et les équations stationnaires
étant affines en s, ID.1 et ID.3 les prouvent pour β_s. Le dual ID.2
reste identique, car δ,γ et μ_j ne changent pas. Par conséquent, PB donne
pour toute la famille

    E_global(s)=41s/64,
    C(s)=83025/16777216.

Le support de ID.4 a au plus16orbites, indépendamment de s. Les anciennes
12orbites restent positives. En incorporant les32anciens états dans les
nouvelles catégories, l'arbre ancien reste présent ; tout nouvel état se
rattache en remplaçant un état ancien de même catégorie dans une de ses
cellules positives. Le graphe étiqueté reste donc connexe. Le potentiel
unique est p=γδ et tous les optimums de ce profil restent dans V.

Une graine CP uniforme en s est q_s=90s+19≥48s=2mT. Les degrés bas
valent20s+3ou20s+4, les degrés hauts6sou6s+1 ; leurs sommes par mode
sont a_s=s(90s+14) et leur somme haute totale vaut a_s. Les bornes
0≤d_v≤q_s+type_v sont immédiates. Cette réalisation respecte toutes les
contraintes CP et la période45.

## ID.5 — L'équilibrage modal améliore strictement l'énergie

Le profil obtenu en clonant directement s fois la classe SA m8,r5,q19
possède A=(3s,0,0,5s), S=(2s,s,s,4s). Il est CP et utilise uniquement
les deux voisins de d*. Sa norme est la même norme minimale que celle
du profil canonique,

    N0(s)=82s/45.

SA/RP donnent son énergie optimale FIXÉE s·1021/1065. Dans la famille
ID.4, le profil canonique a une énergie globale strictement inférieure :

    s·1021/1065−41s/64=21679s/68160>0.

La norme minimale ne rend donc pas les allocations modales équivalentes.
Le profil SA cloné garde V vide, alors que le canonique intérieur atteint
la borne scalaire sur V. Cela explique un mécanisme réel de fermeture
rationnelle, sans prouver que toute dilatation, toute base SA.4, ou tout
profil canonique intérieur se comporte ainsi.

## ID.6 — Vérification, reproduction et limites

`experiments/round32_interior/build.py` construit le témoin via un LP
rationnel exact ; `family.py` donne la direction explicite. `check.py`
n'importe aucun fichier du dépôt et n'utilise aucun solveur. Il reconstruit
les paramètres IG, les populations canoniques, les28orbites, les marges
séparées, le dual, la stationnarité, la graine CP et la connexité. Il
contrôle la famille par les identités affines et rejette20mutations.
Les23 040cellules étiquetées sont comptées indépendamment.

Le manifeste inclut les sources réservées, cette preuve et les entrées
gelées effectivement utilisées. `reproduce.py` vérifie leurs empreintes,
régénère certificat et contrôle dans /tmp et compare les octets, avec
un seul processus de calcul enfant à la fois. La découverte9,466s est
archivée, sans être relancée ni promue au rang de preuve.

Ce lot ne tranche ni la rationalité globale générale, ni les contrastes
faibles universels, ni la localisation sur V hors de la famille démontrée.
La revue arithmétique OH demandée séparément a été communiquée à root ;
aucun fichier partagé n'a été modifié.
