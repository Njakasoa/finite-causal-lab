# LB43 — exclusion physique des deux supports inférieurs

Preuve analytique avec certificats rationnels exacts. Les deux contrôles
indépendants sont PASS et la contre-revue analytique racine est favorable. Le résultat
concerne des supports précis de T3,k1. Il ne démontre pas la rationalité
générale de CP, ne produit aucun optimum irrationnel et ne revendique aucune
nouveauté. L'interface IG/CP est inchangée : action avant observation, un
même transducteur pour toutes préparations et politiques, horloge externe
et aucune mémoire ou graine persistante gratuite.

## Énoncé et couverture

Soient l,r,a,b entiers, s∈{−1,+1}, les huit catégories A/S strictement
positives, c=2l−r>0 et h=2r−l>0. On considère le support dur 1000/P10 et
des contrastes réels

    x=w=X, 0<z<X, 0<u<X,
    λ=z/X, ν=u/X,
    α=a/l, ρ=b/r, p=1/l, q=1/r,
    f=α−sp/3, g=ρ+sq/3, μ1=2f+g, μ2=f+2g.

Le couplage doux est contenu dans l'un des deux supports bas suivants,
dans la notation cube/ligne de [TP39](central_two_pair_general.md) :

| Support | Colonnes du cube | Colonnes de ligne (n,L) |
| --- | --- | --- |
| π0 | 000,100,010,001 | (0,0),(0,1) |
| p00 | 100,010,001 | (0,0),(1,0),(0,1) |

Alors aucun couplage sur ces supports ne satisfait la stationnarité
complète. Les masses nulles sont autorisées, y compris dans le support
dur. Les deux ordres ν<λ et ν>λ et la collision ν=λ sont couverts.
Les phases contenues sont −1,0,1 pour π0 et 1,2,3 pour p00 : l'énoncé
porte sur leur union et sur tout autre couplage contenu, sans exiger que
son vrai prix dual soit précisément 0 ou p00.

Les six marges déterminent les six masses douces. Les domaines nécessaires
de la tâche41, audités dans la tâche42, couvrent leurs paramètres :
quatre domaines, 42 simplexes, 240 faces, 402 chaînes orientées.
Ils imposent les populations entières, les marges dures et les masses
douces non négatives. Il s'agit de relaxations nécessaires, sans assertion
de réalisation CP pour tous leurs points. Les tailles et rapports stricts
donnent p,q,2p−q,2q−p>0.

## Réduction et identité sans division

On utilise exactement les normalisations de [LP42](lower_support_obstruction.md)
et [LD42](lower_support_determinant.md) :

    Pλ(X,U)=(X,X−λU,λX,U,X),
    Mhat=9pq(p+q)M, bhat=3pq b,
    K=PλᵀMhat Pλ, d=Pλᵀbhat, D=detK,
    NX=K11 d0−K01 d1, NU=K00 d1−K01 d0,
    N=d0 NX+d1 NU, C=N′D−ND′,
    ds=d0+d1, S=K00+2K01+K11, G=NU−NX,
    L=2ds′S−ds S′.

Les primes désignent la dérivée en λ, les marges étant fixées. Les deux
identités polynomiales suivantes valent sans supposer un déterminant
non nul et sans diviser par S :

    NS=D ds²+G²,
    C S²=D² ds L+G[2DS G′−(D′S+DS′)G].

La première est une identité pour toute matrice symétrique 2×2 ; la
seconde découle de sa dérivée et de la définition de C. En particulier,

    G=0  ⇒  C S²=D² ds L.                         (1)

Les paramètres durs θ,η s'annulent polynomialement dans K, y compris
sur les bords de masses. Pour un vrai couplage fixé B contenu dans le
support, M_B ne dépend pas de λ et PλᵀM_B Pλ est bien ce même modèle
pour toutes les variations tangentielles. La stationnarité complète
implique donc C=0, sans utiliser une stabilité du prix dual de référence.
LD42 donne D>0 pour λ∈[0,1) sur les deux supports ; aucun cas singulier
D=0 n'est omis. Ceci n'affirme rien sur la positivité d'une autre matrice
4×4. Une stationnarité impose aussi

    (X,U)=3(p+q)(NX,NU)/D, NX>0,
    ν=NU/NX<1, donc G<0.                          (2)

## TG43 — signe terminal conditionnel

Le certificat terminal est

    G(1)/(p+q)≥0.

Le facteur p+q est retiré par division exacte. Sur les 42 simplexes,
les 8820 coefficients Bernstein de degré6 dans (α,ρ,p,q) sont tous
non négatifs : 7086 positifs et 1734 nuls. Le polynôme n'a plus de
variable λ. Toutes les 31 faces non vides de chaque simplex sont
examinées ; une face nulle maximale décrit entièrement les zéros de
ce polynôme non négatif sur le simplex.

Pour π0, toute face nulle est contenue dans p=0, q=0, 2p=q ou 2q=p.
Par conséquent G(1)>0 pour les tailles finies et c,h>0. Pour p00,
les seules faces nulles qui ne sont pas exclues par ces quatre
inégalités satisfont μ1=μ2=1. Cette propriété affine est vérifiée à
chacun de leurs sommets ; elle vaut donc sur toute la face. Il y a
14 telles faces de cartes pour s=−1 et deux pour s=+1, avec des
recouvrements entre cartes.

Au coin μ1=μ2=1, soit f=g=1/3, la substitution

    α=(1+sp)/3, ρ=(1−sq)/3

annule identiquement C(1) et G(1), pour les deux signes de s. Les
identités sont reconstruites avant restriction au domaine. On obtient
ainsi sur chacun des deux supports

    C(1)<0  ⇒  G(1)>0.                           (3)

Cette implication ne nécessite pas une condition arithmétique IG
supplémentaire. Le profil entier formel au coin peut exister ; il
est traité par l'identité C(1)=0, plutôt que supprimé du domaine.

## Positivité sur le lieu G=0

Le certificat racine de la tâche43 établit

    H=L+G>0  pour λ∈[1/2,1).                    (4)

Son coefficient de G vaut exactement 1 sur tous les domaines. La
construction et le contrôle indépendant portent sur 55440 coefficients
Bernstein de degrés7 en (α,ρ,p,q) et3 dans la variable Z=2λ−1.
La non-négativité et toutes les faces nulles sont auditées, y compris
la tranche λ=1/2. La borne supérieure λ=1 reste ouverte. Sur le lieu
G=0, (4) donne donc L>0. Ce certificat diffère des multiplicateurs
physiques non négatifs de C tentés sans succès dans la tâche42 : il
certifie un signe uniquement sur le lieu G=0.

Enfin ds>0 se prouve analytiquement. Écrire ds=3pq dsphys.
La fonction dsphys est affine en λ et ses valeurs aux bornes sont

    dsphys(1)=3lf(1−f)+3rg(1−g)>0,
    dsphys(0)=(3a−s)(1−f)+(b+s)(1−g)−2s/3.

On a 0<f,g<1 par les populations positives. Pour s=−1, les termes
de la deuxième ligne sont positifs. Pour s=+1,

    (3a−1)(1−f)−2/3
      =[(9a−5)(l−a)+a−1]/(3l)>0,

puisque a≥1 et l−a≥1 ; le terme (b+1)(1−g) est aussi positif.
Ainsi ds>0 sur [0,1]. Aucune hypothèse S>0 n'est nécessaire dans (1).

## Contradiction à l'unique racine critique

Supposons un couplage stationnaire sous le contrat annoncé.
LP42 montre que C(1)<0, que C possède exactement une racine λ* dans
(0,1), que λ*>1/2 et que C≤0 sur [λ*,1]. En particulier la vraie
valeur de λ est λ*. L'implication (3) donne G(1)>0 ; (2) donne
G(λ*)<0. Par continuité du polynôme G, il existe

    γ∈(λ*,1), G(γ)=0.

À γ, (4) donne L(γ)>0, LD42 donne D(γ)>0 et le lemme précédent
donne ds(γ)>0. L'identité (1) impose alors

    C(γ) S(γ)²=D(γ)² ds(γ)L(γ)>0.

Cela contredit C(γ)≤0. Le raisonnement exclurait même G(λ*)=0,
en prenant γ=λ*. Il n'utilise ni le signe de G′, ni une inversion
de S, ni les huit signes de masses reconstruits à la racine.

## Sous-supports, complément et limites

La preuve concerne un couplage contenu, dont les masses nulles sont
conservées. Le contrôle de contrat42 vérifie les rangs6, les inclusions
de phases et les identités de prix

    p00=λ(1−λν)>0, λ−p00=λ²ν,
    p10−p00=λ², p01−p00=λν.

Elles restent strictes à ν=λ ; aucune colonne supplémentaire n'est
créée aux deux prix bas. Les collisions avec d'autres colonnes de
masse positive ne sont pas incluses arbitrairement.

Le complément TP39.4 conserve λ,ν, échange s et le triangle, et
envoie 1000 sur 1110, le cube (I,J,K) sur (1−I,1−J,1−K), la ligne
(n,L) sur (2−n,1−L) et le prix π sur 2λ−π. Les deux exclusions
couvrent donc également 1110/P10 avec les supports hauts π2λ et p11
ainsi obtenus. Elles ne ferment pas par leur nom les supports extrêmes
1000/π2λ ou 1000/p11. Les autres phases centrales, les catégories
absentes et les collisions avec supports supplémentaires nécessitent
leurs propres arguments.

## Vérification et reproduction

TG43 est construit par les différences de paires40. Son checker
reconstruit indépendamment les polynômes depuis les produits
extérieurs39, convertit chaque coefficient par la formule combinatoire
directe de Bernstein, vérifie l'identité inverse et toutes les faces
nulles, puis contrôle les deux identités au coin. Les mutations ne
relancent pas la reconstruction : elles sont comparées à la totalité
du certificat indépendant déjà reconstruit.

Le rapport TG43 donne PASS en 8,964s, 8820 coefficients, 1302 faces
et 22 mutations rejetées. Le contrôle racine de H donne PASS en
196,802s, 55440 coefficients dont 45550 positifs, 22 identités de
polynômes et de degrés et 14 mutations rejetées. Les deux certificats
totalisent donc 64260 coefficients et 36 mutations scientifiques.
Les mutations de manifeste sont comptées séparément.

Les chemins et les commandes de reproduction figurent dans
[`round43_lower`](../experiments/round43_lower/README.md). Le certificat
H et sa vérification indépendante sont conservés dans
[`round43`](../experiments/round43/gap_zero_certificate.json).
Les contre-exemples de signe42 sont préservés : C peut devenir
négatif, mais son unique zéro ne peut satisfaire la dominance physique
sur ces supports. Aucune grille numérique n'intervient dans la preuve,
et aucune formalisation compilée n'est annoncée.
