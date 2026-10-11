# MS46 — région stationnaire du support médian

Preuve analytique et certificat rationnel exact, contrôle indépendant
PASS. Aucune formalisation compilée ou nouveauté historique annoncée.
Le contrat d'interface T3,k1, l'action avant l'observation, les préparations,
les quantificateurs et les mémoires restent ceux de la question formelle et
TP39. Ce résultat ne ferme aucune phase entière : les 36 cas signés encore
ouverts au jalon 45 restent ouverts.

## Contrat et région de marges

Considérer une vraie selle globale avec huit populations entières strictement
positives, c=2l−r>0 et h=2r−l>0. Son support dur est contenu dans 1000/P10,
son support doux dans p10/A<B ; x=w=X>max(z,u)>0 et
0<λ=z/X<ν=u/X<1. Poser α=a/l, ρ=b/r, p=1/l, q=1/r,
αS=α−sp et ρS=ρ+sq, où s∈{−1,+1}. Les masses nulles sont permises.

Les domaines nécessaires fermés de marges sont ceux de
`experiments/round39/line_domains.json`, événement p10, ordre A<B. Ils
comprennent les huit bornes de populations, c,h≥0, les marges dures et la
positivité des six masses douces. Leur audit géométrique indépendant du tour 44
couvre les 56 simplexes de dimension quatre. La région de ce résultat est
l'union des simplexes numérotés à partir de zéro :

- triangle bas, s=−1 : 5, 6, 7, 8 et 17 à 29, soit 17 simplexes ;
- triangle haut, s=+1 : 7 à 17, soit 11 simplexes.

Les paramètres peuvent appartenir à plusieurs simplexes ; toute appartenance
à cette union suffit à l'obstruction. Les autres simplexes ne sont pas
exclus par ce certificat. La relaxation ne garantit aucune réalisation arithmétique IG.
Le triangle haut avec s=−1 reste exclu séparément par MP45.

## MS46.1 — couverture rationnelle imposée par ST

ST.2 et MC donnent

    ν≥k(1−λ), k=(l+r)/(3l)=(p+q)/(3q), 1/2<k<1.

Comme λ<ν, on a ν>v=k/(1+k)=(p+q)/(p+4q). Le domaine fermé relaxé
0≤λ≤ν≤1, ν≥k(1−λ) est le quadrilatère de sommets

    (λ,ν)=(0,k),(0,1),(1,1),(v,v).

À ν fixé, son intervalle en λ est
[max(0,1−ν/k),ν]. Pour une forme affine en λ, trois bords suffisent :

    λ=0, ν∈[k,1] ; λ=ν, ν∈[v,1] ;
    ν=k(1−λ), ν∈[v,k].

Ils sont paramétrés exactement par Z∈[0,1], T=p+q, R=p+4q :

    bord0 : λ=0, ν=[T+(2q−p)Z]/(3q),
    bord diagonal : λ=ν=[T+3qZ]/R,
    bord ST : λ=T(1−Z)/R, ν=T[3q+TZ]/(3qR).

Les dénominateurs sont strictement positifs pour toute taille finie. Les
identités ν−λ≥0, ν−k(1−λ)≥0 et les extrémités se vérifient
algébriquement. Cette couverture précède le certificat ; aucune grille
ou élimination du polynôme critique n'est utilisée.

## MS46.2 — obstruction de masse

Employer la normalisation planaire MP45.1 :

    Mhat=9pq(p+q)M, bhat=3pq b,
    vhat=(1,1−λν,λ,ν,1), ψhat=Mhat(θ=η=0)vhat,
    βhat=bhat_z−νbhat_y, Θhat=bhat_z ψhat_y−bhat_y ψhat_z,
    τ=3(p+q)(2q−p)>0.

Les deux rangées y,z de la stationnarité imposent
θ=Θhat/(τβhat), avec βhat>0 par MP45.1. La masse dure donnant
θ≤2αS exige donc

    F(λ,ν)=Θhat−2αSτβhat≤0.

La forme F est bilinéaire en λ,ν, donc affine en λ à ν fixé. Le
certificat utilise les trois polynômes suivants, toujours de même signe
que la restriction de F au bord considéré :

    (3q/p) F(bord0),
    (R²/p) F(bord diagonal),
    (3qR²/p) F(bord ST).

Le facteur p est exactement commun aux numérateurs ; aucun facteur
s'annulant en Z n'est retiré. Les degrés Bernstein, pour un simplex
paramétrique de dimension quatre et le segment Z, sont respectivement
(6,1), (7,2), (8,2). Le certificat couvre les 28 simplexes indiqués, trois
bords par simplex, soit 81 060 coefficients exacts. Tous sont non négatifs :
51 010 sont positifs et 30 050 nuls.
Toute face paramétrique où les coefficients pertinents s'annulent pour
0<Z<1 est contenue dans p=0, q=0, 2p=q ou 2q=p. Ces faces sont exclues
par les tailles finies et c,h>0. Les trois restrictions sont donc
strictement positives à l'intérieur de leurs segments. Les mêmes tests
sont exécutés séparément aux deux extrémités de chacun des 84 bords :
les 168 extrémités sont elles aussi strictement positives aux vrais profils.

Voici le raccord aux extrémités, à paramètres fixés. Pour v<ν<k, les
bords diagonal et ST sont intérieurs et strictement positifs. Pour
k<ν<1, les bords diagonal et 0 sont intérieurs et strictement positifs.
Au point ν=k, le bord 0 est une extrémité certifiée ; le bord diagonal
reste intérieur, avec Z=k²∈(0,1). Les deux sont strictement positifs.
Ainsi, pour toute valeur physique 0<λ<ν<1 satisfaisant ST,

    F(λ,ν)>0,

ce qui contredit F≤0. Les extrémités ν=v, ν=1 et λ=0 servent au
certificat fermé ; le contrat physique conserve 0<λ<ν<1. La collision
active complète λ=ν n'est pas étendue par ce résultat.

Les rangées utilisées sont celles du vrai couplage. Il n'est pas nécessaire
que son prix dual soit exactement p10 : tout sous-support contenu est
inclus, même avec des masses nulles. Aucune division par D, Ψ ou une masse
n'intervient ; un système projeté singulier n'échappe donc pas à cette
contradiction. Le complément de marques TP39 transporte la même région
en remplaçant (a,b,s) par (l−a,r−b,−s), en échangeant les triangles et
1000/p10 avec 1110/p01. Il ne crée aucune fermeture de phase entière.

## Vérification et limites

Le constructeur emploie le modèle 45 par comptes de catégories et la
substitution rationnelle 46. Le vérificateur reconstruit indépendamment F
comme A+Bλ+Cν+Dλν depuis le modèle 40 par différences de paires ; les
numérateurs des trois bords sont reconstruits explicitement. La conversion
Bernstein est recalculée par la formule combinatoire directe, puis inversée
vers les puissances. Les 31 faces non vides sont contrôlées sur le segment
intérieur et séparément à ses deux extrémités. Le constructeur et le
vérificateur sont distincts.

Le certificat vérifié est
`experiments/round46_planar/region_certificate.json`. Les signes mixtes
sur les autres cartes sont conservés dans `boundary_theta.json` ; ils ne
prouvent aucune existence de selle. Les dix cartes nouvelles haut/s+
7 à 16 échouaient au bord λ=0 avec la relaxation ν≥1/3 du tour 45 : la
borne ν≥k sur ce bord est la nouvelle implication décisive. La carte 17
haut/s+ et les 17 cartes bas/s− avaient déjà passé des essais exploratoires
de signe au tour 45, sans contrôle indépendant propre à ces régions.
Ce jalon établit une région exclue plus grande, sans réduire
les 36 cas signés ouverts, ni prouver la rationalité centrale générale.

Le contrôle indépendant final est PASS en 5,664 s, avec le contrôle explicite
des deux extrémités de chaque bord. Il reconstruit 14 identités de bord, examine
7 812 faces et rejette 20 mutations de signe, domaine, facteur positif,
normalisation, coefficient, degré, bord, simplex et face. Le rapport final
`verification.json` consigne le contrôle de la version gelée. Le vérificateur
reconstruit exactement le certificat déterministe ; le lanceur root écrit
les rapports runtime dans un dossier temporaire. La revue analytique de
Claude46 et son audit T0 sont séparés de MS46.
