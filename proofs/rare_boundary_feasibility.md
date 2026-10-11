# RB37 — catégorie singleton absente et moyennes extérieures

Statut : preuve analytique et certificat polynomial rationnel indépendant,
prolongeant RF37. Pas de formalisation compilée, de nouveauté historique ni
de portée majeure externe établie. Les conventions opérationnelles d'IG/PB
restent inchangées : un encodeur et transducteur communs à toutes préparations
et politiques adaptatives, action avant observation, m états persistants,
label initial seulement, horloge externe, aucune graine persistante gratuite.

## 1. La seule frontière nouvelle dans le régime rare

Conserver T=3,k=1,c=2l−r>0,h=2r−l>0, le profil canonique A2/S1, et
s=±1. Supposer les quatre catégories de A présentes et μ1=2f+g≤1,
μ2=f+2g≤1, avec f=(a−s/3)/l, g=(b+s/3)/r.

Pour s=+1, A présente donne 1≤a≤l−1 et 1≤b≤r−1. Dans S,
l−a+1 et b+1 sont strictement positifs. Si r−b−1=0,
g=1−2/(3r)>1/2 puisque r≥2, ce qui contredit μ2≤1.
La seule catégorie S absente possible est donc la marque basse a−1=0.
Elle impose a=1, f=2/(3l), et les autres catégories S sont présentes.
Le miroir des types traite s=−1.

Ici r≥3. Si r=3, h>0 donne l≤5 et
μ2≥8/9+2/15=46/45>1. Donc r≥4. Si l=2, c>0 impose r<4,
contradiction ; ainsi l≥3. Le domaine restant est exactement inclus dans

    l≥3, r≥4, c,h>0,
    f=2/(3l), 4/(3r)≤g≤(1−f)/2.                         (RB37.1)

La borne supérieure exprime μ2≤1. Puisque f≤2/9,
μ1≤2f+(1−f)/2=(1+3f)/2≤5/6<1 ; la première moyenne est automatiquement
rare. Ce domaine continu est plus grand que l'ensemble arithmétique CP.

## 2. Projection avec omission de la catégorie vide

Les trois coordonnées présentes sont (x,z,w). Définir

    G3=diag(2a,2b,b+1),
    U3=(a,b,−(b+1)), V3=(−2ra,2lb,l(b+1)),
    M3=2G3−(2/m)U3U3ᵀ−2m V3V3ᵀ/(9l²r²),
    b3=(2a(1−f),2b(1−g),(b+1)(1−g)).

La coordonnée u de la marque singleton basse absente est omise avant toute
inversion. Pour chacun des cinq produits de Woodbury UᵀG⁻¹U,
UᵀG⁻¹V,VᵀG⁻¹V,UᵀG⁻¹b,VᵀG⁻¹b, le terme de cette catégorie,
après simplification, est proportionnel à sa population a−1=0.
En effet U_i, V_i et b_i sont chacun proportionnels à G_ii.
Les contractions sur les trois catégories présentes sont donc exactement
les expressions RP36 évaluées en a=1, sans division par zéro.

Le complément de Schur conserve ses diagonales A0/(2m), B0/(3lr) et
son déterminant D/(18ml²r²), avec D de RP36. Sur la fermeture de RB37.1,
D≥(9/2)m lr(lr−2)>0 puisque lr≥12. Ainsi M3 est définie positive.
Sa projection unique rationnelle (x,z,w) est donnée par les mêmes C1,C2
et les mêmes formules RP36, en supprimant u. La valeur formelle de u peut
servir dans les identités mais ne représente aucune catégorie physique.

La borne x,z,w≥1/4 suit également du certificat polynomial RP36.
Ce certificat porte sur les fonctions rationnelles du domaine continu
l,r≥3,c,h≥0,f,g rares. Ses identités et signes ne supposent pas que la
population a−s soit positive ; seul D>0 est nécessaire pour conclure.
On utilise donc uniquement les contrastes réellement présents.

Le nouveau checker vérifie en outre directement les trois identités
polynomiales M3(x,z,w)ᵀ=b3. Il multiplie la matrice par
9m l²r²(3H)², H=6lr, et les contrastes par leur dénominateur 4H³D.
Il vérifie aussi 3lF−2H=0, soit αS=0 exactement. Il ne se contente pas
de prolonger formellement un système4×4 inversant une population nulle.

## 3. Rectangle et résidu

Prendre α=1/l, αS=0, ρ=g−1/(3r), ρS=g+2/(3r), et les quatre bornes
L1,U1,L2,U2 de RP36. On a 0<α,ρ,ρS<1. Comme f+g≤2/3,

    ρ+αS≤2/3,
    α+ρS=f+g+1/(3l)+2/(3r)≤2/3+1/9+1/6=17/18<1.

Les comparaisons de RF37§3 donnent L1≤U1 et L2≤U2 avec αS=0 :
les deux dernières inégalités sont toujours 3μ1≤3 et 3μ2≤3.
Le rectangle est donc non vide. Les masses associées à la catégorie
singleton absente sont nulles, et les autres masses ont les marges requises.

L'identité EY=(9m/2)Ry de RF37 reste valide ; son terme ΩαS u est nul.
Ses pentes restent −cx/3 et +hz/3, donc les extrêmes sont
Ry(U1,L2) et Ry(L1,U2). Les huit choix de branches de min/max sont
conservés, y compris ceux qui ne réalisent pas le coin effectif.

## 4. Certificat universel de signe

Paramétrer g=(1−u0)4/(3r)+u0(1−2/(3l))/2, 0≤u0≤1.
On peut ajouter v0≥0, u0+v0≤1, avec v0 inactif ; ce triangle auxiliaire
contient tout le segment v0=0. Les numérateurs des fractions sont

    H=6lr, F=Hf=4r,
    G=Hg=8l+u0[(3l−2)r−8l].

La fermeture des tailles l≥3,r≥4,c,h≥0 est couverte par

| Région | l | r | Paramètres |
|---|---|---|---|
| center | 3+2A+B | 4+A+2B | A,B≥0 |
| right | 3+2N+5T | 4+N | N≥0, 0≤T≤1 |
| left | 3+N | 4+2N+2T | N≥0, 0≤T≤1 |

Dans center, A=(c−2)/3 et B=(h−5)/3. Si h≤5, right a
N=r−4 et T=(5−h)/5∈[0,1]. Si c≤2, left a N=l−3 et
T=(2−c)/2∈[0,1]. Le reste relève de center ; c+h=l+r≥7
exclut c<2 et h<5 simultanément.

Comme RF37, les huit polynômes signés sont

    Pmin,ij=−24lrH⁴D·EY(U1i,L2j),
    Pmax,ij=+24lrH⁴D·EY(L1i,U2j), i,j∈{0,1}.

Le checker reconstruit leurs numérateurs indépendamment depuis Cramer et
les définitions de marges. Il rétablit exactement les facteurs l^a r^b
retirés, qui sont positifs ; aucun facteur u0 ou v0 n'est retiré.
Les trois régions donnent24 blocs et33 630 coefficients rationnels≥0,
dont6 312 nuls. La base garde les puissances ordinaires de A,B ou N,
la base de Bernstein de T pour les deux bandes, et la base triangulaire
de degré3 ou4 selon le bloc. Ces degrés sont enregistrés et vérifiés.
Le v0 inactif n'introduit aucune restriction supplémentaire sur u0.

Le générateur utilise les coefficients binomiaux directs. Le checker
indépendant homogénéise puis ré-expanse exactement chaque table en
puissances ordinaires, et vérifie toutes les identités. Toute fonction de
base est non négative sur son domaine. Comme 24lrH⁴D et9m/2 sont positifs,

    Ry(U1,L2)≤0≤Ry(L1,U2).                              (RB37.2)

L'interpolation rationnelle RF37§6 résout donc Ry=0, y compris lorsque le
rectangle est dégénéré. Le miroir traite s=−1 sans autre certificat.

## 5. Optimum rationnel et complément dense

Les duals RC37 avec les seuls contrastes présents x,z,w s'appliquent.
Leur défaut est2Σ_{i<j}d_i d_j, strictement positif dès qu'une cellule
admissible contient deux marques. La projection et RB37.2 donnent un
point-selle rationnel sur le profil canonique PB ; son énergie est RC37.1
évaluée aux paramètres de frontière. Le potentiel de la catégorie vide
n'est pas inclus dans les équations ni les cellules.

Comme dans RC37§4, tous les couplages optimaux de ce profil sont sans
cooccurrence et satisfont L_Bp*=δ pour le même potentiel rationnel p*.
Leur ensemble complet, avant moyennisation, est un polytope rationnel.
Cette conclusion signifie qu'il a des sommets et témoins rationnels,
non que chacun de ses points soit rationnel.

Le complément des marques (a,b,s,f,g)↦(l−a,r−b,−s,1−f,1−g)
couvre le domaine dense/dense μ1,μ2≥2. Il permute les catégories et
oppose la source, conservant l'énergie ; tous les optima ont alors au
plus un non marqué par cellule.

## 6. Corollaire — toutes les moyennes extérieures

Dans le régime canonique T3,k1,c,h>0, si

    μ1,μ2 ∈ [0,1]∪[2,3],                               (RB37.3)

l'énergie globale, C_IG, un potentiel et un couplage optimaux sont
rationnels. L'ensemble optimal complet du profil canonique fixé est un
polytope rationnel.

Si rfH est entier, cela relève de RP/EP. Sinon PB donne A2/S1.
Si A occupe au plus trois catégories, RC32.2–3 garantit la rationalité
sans hypothèse de localisation sur V ; ce cas inclut des profils où V
est vide. Si A a quatre catégories, le domaine rare/rare est couvert
par RF37 ou par l'unique frontière singleton RB37 ; le dense/dense
s'en déduit par complément.

Enfin un cas mixte μ1≤1, μ2≥2 impose f=0,g=1 :
g≤1−2f et g≥1−f/2 donnent f≤0, puis g=1.
Le miroir donne f=1,g=0. Ces cas ont des catégories A absentes et
relèvent donc de RC32. Ainsi tout cas de RB37.3 est couvert.

Par contraposée, une éventuelle irrationalité globale dans ce régime
exige au moins une moyenne strictement centrale, μj∈(1,2).
La localisation sans cooccurrence n'est affirmée que pour A à quatre
catégories et les régimes rare/rare ou dense/dense concernés ; RC32 seul
ne localise pas sur V. Ce corollaire ne résout pas la rationalité générale.

## 7. Vérification et limites

Lot `experiments/round37_boundary_review/` : build/check indépendants du
constructeur root, certificat complet, vérification,33 mutations rejetées,
reproduction temporaire aux octets identiques et manifeste final.
Les8 identités de numérateurs,24 ré-expansions et3 identités M3p=b3
sont exactes ; aucun scan de classes ne sert de prémisse. Les trois témoins
root (21 équations,63 duals,13 mutations) sont des diagnostics distincts.

La construction est limite IG ; la récupération entière reste celle d'IG/CP.
Aucun optimum général à q fini, nouveauté historique, formalisation compilée
ou importance majeure externe n'est établi.
