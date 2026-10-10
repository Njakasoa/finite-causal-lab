# CH — stationnarité complète d’une branche centrale dure

Boucle35, base1097859. Dérivation analytique Sol6.1Max et certificat
polynomial rationnel indépendant. Aucune instance IG irrationnelle,
formalisation compilée ou nouveauté historique n’est annoncée.

## CH.1 — Contrat et branche étudiée

Conserver intégralement IG/CP/PB : un encodeur et un transducteur communs à
toutes les préparations et politiques adaptatives, action avant observation,
m états persistants, horloge externe et aucun aléa persistant extérieur
gratuit. Fixer m,T,r et la classe q avant la limite. Un couplage limite ne
constitue pas à lui seul un noyau opérationnel à q fini. Les marges des
deux couches restent séparées.

Ici T=3,k=1,l=m−r,h=2r−l>0,c=2l−r>0 et rfH n’est pas entier. PB donne
deux modes A identiques et un singleton S. Poser a=aL,b=aH et
s=jS−jA∈{−1,1}. Dans l’ordre (L0,L1,H0,H1), les populations sont

    A=(l−a,a,r−b,b),        S=(l−a+s,a−s,r−b−s,b+s).

On suppose ces huit populations positives. Avec f=fL,g=fH,

    f=(a−s/3)/l, g=(b+s/3)/r,
    α=a/l, ρ=b/r, αS=(a−s)/l, ρS=(b+s)/r,
    t1=c/3, t2=h/3.

Les coordonnées brutes de CM/FD sont

    A:(0,x,y,y+z),        S:(0,u,0,w).

Elles décrivent les variations de transport ; le potentiel énergétique
est leur projection orthogonale dans U∩ζ⊥, où ζL=−r,ζH=l est le vecteur
propre commun. La projection conserve les quatre contrastes.

La branche étudiée impose

    x>z=u>0, w=x, y=x−z²/x.                          (CH.1)

La couche1 utilise le cube dur1000 et les deux paires P10. La couche2
utilise le triangle de cube110,101,011, toutes ses cellules ayant deux
marqués, et les deux paires P10. Cette dernière restriction de support
est une hypothèse de branche. Ni sa localisation universelle, ni u=z,
ne sont déduits de PB. ST exclut les deux paires dures à w=0, mais
n’établit pas les autres hypothèses de CH.1.

## CH.2 — Toutes les masses sur ce support

Les masses suivantes sont divisées par tj dans leur couche. En couche1,
le cube a un A bas marqué I, un A haut marqué J, et S bas marqué K.

| IJK | Masse |
|---|---|
|100|2−2ρ−2αS+θ|
|010|2ρ−θ|
|001|2αS−θ|
|011|θ|

Le nom1000 désigne la fonction I(J,K), dont les valeurs sont1000, et
non la liste de quatre mots IJK. Écrire

    ν1=4α−2+2ρ+2αS−θ,
    v1=ν1+ρS−1=3(2f+g)−3−θ.

Dans les lignes, n est le nombre de A bas marqués et L le marqueur S haut :

| (n,L) | Masse |
|---|---|
|1,0|1−ρS−η|
|2,0|η|
|0,1|ρS−v1+η|
|1,1|v1−η|

En couche2, le cube a un A haut marqué I, un A bas marqué J et S haut
marqué K. Ses trois masses sont

    q110=2−2ρS, q101=2−2α, q011=2α+2ρS−2.

Poser ν2=4ρ−4+2α+2ρS et v2=ν2+αS−1=3(f+2g)−5. Les lignes contiennent
deux A hauts ; n compte leurs marques et L marque S bas :

| (n,L) | Masse |
|---|---|
|1,0|1−αS−κ|
|2,0|κ|
|0,1|αS−v2+κ|
|1,1|v2−κ|

Ces tableaux sont la solution générale des marges sur les quinze orbites
indiquées. On peut le vérifier en additionnant les comptes de chaque
catégorie. Une orbite est la loi uniforme sur les cellules étiquetées de
ses comptes, incluant l’échange des deux modes A. La nonnégativité de
TOUTES les masses est le critère exact de faisabilité. En particulier,

    max(0,v1−ρS)≤η≤min(1−ρS,v1),
    max(0,v2−αS)≤κ≤min(1−αS,v2).

Pour que tout le cube dur soit utilisable et les moyennes des deux paires
dures soient intérieures, θ doit appartenir à l’intervalle ouvert

    max(0,2ρ+2αS−2,3(2f+g)−4)
       < θ < min(2ρ,2αS,3(2f+g)−3).

Le triangle doux demande α+ρS≥1. Si ses trois masses sont positives et
les deux paires douces ont leurs moyennes intérieures, 5/3<f+2g<2.
Le critère fermé ci-dessous autorise les masses nulles ; il ne les
confond pas avec des colonnes utilisables de la face optimale.

## CH.3 — Exposition sur les quatorze orbites complètes

Poser X=x,Z=z et λ=Z/X∈(0,1). Les coûts quadratiques modulo les marges
s’écrivent, en couche1,

    XZ IJ+XZ IK+Z² JK,
    X²[n=2]−Xy n+X²nL.

Un dual de transport a les coefficients de cube

    (constante,πI,κcJ,ρcK)=(−Z²,Z²,Z²,Z²)

et la valeur de ligne −X²+Z²n+X²L. Sous y=X−Z²/X, il est égal au coût
exactement sur le cube1000 et les quatre lignes P10. Les autres écarts
sont strictement positifs pour 0<Z<X.

En couche2, les coûts modulo marges sont

    ZX IJ+ZX IK+X²JK,
    Z²[n=2]+Zy n+Z²nL.

Avec π=Zy+Z², choisir

    constante=2ZX−2π−X²,
    κc=ρc=X²−ZX+π,
    ligne=−Z²+πn+Z²L.

Ici ZX<π<2ZX. Les égalités sont exactement le triangle110,101,011 et
les quatre lignes P10. Tous les autres écarts sont strictement positifs.
Le checker développe les vingt-huit écarts et certifie leur signe sur
λ∈(0,1) par leurs coefficients de Bernstein non négatifs. L’ajout des
termes affines de marges redonne le dual pour le carré complet. Les
constantes retirées lors de la projection du potentiel ont, dans chaque
couche, une somme fixe ; elles n’altèrent pas l’optimalité du transport.

Ces duals sont faisables pour toutes les marges. Ils sont OPTIMAUX pour
les marges considérées seulement si les masses de CH.2 sont faisables.
On ne déduit donc pas une localisation sur ce support à partir de leur
seule exposition.

## CH.4 — Critère universel de stationnarité sur cette branche

Noter v=(x,y,z,u,w), et vi le vecteur brut d’une catégorie. Définir

    G=Σ_i multiplicité_i population_i vi viᵀ,
    R=3G−Σ_e Be se seᵀ,
    U=(a,r,b,−(a−s),−(b+s)),
    V=(−2ra,2rl,2lb,−r(a−s),l(b+s)),
    λtype=2m²/(3lr),
    M=R−(2/m)UUᵀ−λtype VVᵀ/(3mrl),
    b5=(2a(1−f),−2s/3,2b(1−g),(a−s)(1−f),(b+s)(1−g)).

La multiplicité vaut2 pour A et1 pour S ; se est la somme des vecteurs
bruts de l’orbite. Les deux soustractions sont exactement les projections
sur les jauges de groupes et sur ζ. Ainsi Mv=b5 équivaut à L_Bp=δ sur
l’espace invariant. L’invariance, les jauges et l’orthogonalité à ζ
étendent cette stationnarité à toutes les coordonnées étiquetées.

Restreindre à W={u=z,w=x}, avec coordonnées (x,y,z). Poser M0=M(0,0,0),
AW=MW(0), bW la restriction de b5 et

    Φ=x(y−x)+z²,             a(λ)=(1,1−λ²,λ),
    A(λ)=a(λ)ᵀ AW a(λ),     B(λ)=bWᵀa(λ).

Les matrices des variations vérifient exactement

    MW(θ,η,κ)=AW−2t1 θ QΦ,
    (∂η M)v=t1 X(−1,0,0,0,1),
    (∂κ M)v=t2 Z(0,0,−1,1,0)                  sur W.

Les coefficients A,B sont rationnels, de degrés au plus4 et2.
Sur Φ=0, les termes θ,η,κ disparaissent du coût. La stationnarité radiale
et tangentielle impose

    X=B(λ)/A(λ)>0,
    C(λ):=2B′(λ)A(λ)−B(λ)A′(λ)=0.                    (CH.2)

Au candidat réel, A>0 et B>0 : le coût vaut X²A=δ·p>0. Le terme de
degré5 de C s’annule, donc deg C≤4. Sa nullité est une condition de
stationnarité, pas seulement une égalité entre coûts de transport.

Réciproquement, prendre une racine λ∈(0,1) avec A,B>0 et X=B/A. Former
v=X(1,1−λ²,λ,λ,1), puis calculer

    θ=((M0v)y−(b5)y)/(t1 X),
    r5=b5−M(θ,0,0)v,
    η=(r5)w/(t1 X),       κ=(r5)u/(t2 Z).             (CH.3)

CH.2 rend le résidu projeté sur W nul après le choix de θ : les vecteurs
radial et tangent à Φ=0 engendrent son plan tangent, et (QΦv)y=X/2≠0.
Le résidu complet est alors dans W⊥ ; les deux variations η,κ ci-dessus
en forment une base. CH.3 impose donc TOUTE la stationnarité Mv=b5.

**Critère CH.** Une racine satisfaisant CH.2–3 et la nonnégativité de
toutes les masses de CH.2 fournit un point-selle GLOBAL du problème
canonique complet, grâce aux deux duals de CH.3. PB le rend global pour
la classe IG. Réciproquement, tout point-selle de la branche spécifiée
satisfait ce critère. Il n’y a plus de recherche de masses ni de condition
KKT omise sur cette branche.

Si C n’est pas identiquement nul, ce critère ne demande que des racines
d’un polynôme rationnel de degré≤4 puis des calculs rationnels dans leur
corps. S’il est identiquement nul, B²/A est constante rationnelle sur
tout intervalle où elle est définie ; ce cas n’autorise pas à attribuer
un degré particulier à un paramètre arbitrairement choisi.

## CH.5 — Exclusion exacte d’une famille infinie IG

La famille motivée par ID est

    l=3n,r=5n,m=8n,T=3,q≡19 (mod45),
    f=1/9,g=14/15, μ1=52/45,μ2=89/45.

La substitution dans les formules CP donne ces fractions pour tout n.
Le cas n≡0mod3 est répliqué et déjà couvert par RP. Pour n≡1mod3,
s=−1 et toutes les catégories existent dès n≥4. Pour n≡2mod3,
s=+1 et elles existent dès n≥5. Les degrés complets sont dans leurs
bornes à une graine q suffisamment grande de cette progression ; aucune
nouvelle réalisation opérationnelle n’est revendiquée.

Écrire A=nA1+sA0+A−1/n et B=nB1+sB0. Voici les coefficients par puissances
croissantes de λ ; les trois colonnes donnent A1,A0,A−1.

| j | A1 | A0 | A−1 |
|---|---|---|---|
|0|43871/18225|−23939/18225|−3049/72900|
|1|6539/18225|45827/36450|3049/36450|
|2|347891/72900|−49982/18225|−3049/72900|
|3|−701/162|2267/810|0|
|4|71/36|0|0|

    B1=(122+124λ)/135,
    B0=(−4−86λ+90λ²)/135.

Le certificat family.json développe nC dans la base de Bernstein de
degré4 en λ, puis chaque coefficient en puissances de v=n−nmin, avec
nmin=4 pour s=−1 et nmin=5 pour s=+1. Les quarante coefficients obtenus
sont strictement positifs. Le checker reconstruit A et B symboliquement
depuis les normes et produits de paires, sans interpolation, puis
vérifie ces deux changements de base. Par positivité des fonctions de
Bernstein,

    C(λ)>0 pour tout 0≤λ≤1 dans les deux familles.

La condition critique CH.2 n’a donc aucune solution. Aucun point-selle
global de ces classes ne peut avoir simultanément le support de CH.1–2
et ces rapports de potentiel. Ce résultat n’est pas une preuve de
rationalité de toutes ces classes ni une exclusion de tout support dur.
Pour s=−1,n=4, le triangle doux est déjà infaisable car α+ρS<1 ; la
positivité reste valable comme identité algébrique. Dans cette famille,
la faisabilité du triangle demande n≥6, donc n≥7 parmi n≡1mod3.

L’unique cible locale proposée avant la généralisation était n=5,
m40,r25,q19,s=+1. Son numérateur critique primitif est, par puissances
croissantes,

    (718757,−1506746,2630556,−753342,−917025).

Il est positif sur [0,1] par le même certificat. La recherche de couplage
a été abandonnée à cette étape analytique exacte ; aucune énergie globale
de cette classe n’a été calculée. Cette absence de candidat est conservée
dans failed_target.json. La famille n≡1mod3 avait déjà des optima scalaires
dans ID ; l’apport ici est l’exclusion de cette branche et la réduction
de stationnarité, pas une nouvelle résolution de ces classes.

## CH.6 — Vérification, limites et reproduction

derive.py construit les matrices exactes et interpole les coefficients
de la famille ; cette interpolation seule ne serait pas une preuve
universelle. check.py, sans import d’un autre fichier du dépôt, développe
indépendamment les identités en Q[n,n⁻¹,λ], les variations de matrices et
les écarts de transport. Il vérifie les quarante coefficients positifs
et des mutations du certificat. Les sorties et erreurs de harnais sont
archivées séparément.

La positivité n’a pas été démontrée sur tout le cône des marges PB.
La branche douce tout-I1, le motif dur1110, u≠z, les faces à une seule
paire et les catégories absentes ne sont pas fermés par cette preuve.
ST apporte des restrictions complémentaires mais pas ces localisations.
La rationalité globale générale et l’existence d’une classe IG à
minimum global irrationnel restent ouvertes.

Reproduction séquentielle depuis la racine :

```sh
python3 -B experiments/round35_central/reproduce.py
```

Les commandes, durées, paramètres, empreintes et la revue de ST sont
conservés dans experiments/round35_central/.
