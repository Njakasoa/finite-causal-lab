# TP39 — deux paires dures, couche douce générale

Classification analytique et réduction rationnelle reconstruites,
classification auditée séparément par root. L'exclusion universelle du
support doux de référence π=λ et de ses sous-supports est certifiée par
vérification rationnelle intégrale et revue analytique. Les autres
branches centrales restent ouvertes. Aucun résultat
de rationalité générale, aucune instance IG irrationnelle ni nouveauté historique annoncés.
Les lots≤38 restent gelés.
Il ne s'agit pas d'une formalisation compilée.

## TP39.1 — Contrat et paramètres

Conserver IG/CP/PB/FD/ST : encodeur et transducteur communs pour toutes les
préparations et politiques adaptatives, action avant observation, m états
persistants, label seulement initial, horloge externe, aucune graine
persistante extérieure gratuite. Fixer m,T,r et la classe q avant la limite.
Un couplage limite ne constitue pas un noyau optimal à q fini. Les marges
de chaque couche sont conservées séparément.

Ici T3,k1,l=m−r,c=2l−r>0,h=2r−l>0, profil A2/S1, huit catégories
positives. Poser A=(l−a,a,r−b,b),S=(l−a+s,a−s,r−b−s,b+s),s=±1 et
f=(a−s/3)/l,g=(b+s/3)/r. Les coordonnées brutes sont
A:(0,x,y,y+z),S:(0,u,0,w). On étudie

    x>max(z,u), z,u>0, w=x.

Après normalisation x=1, poser A=z/x,B=u/x∈(0,1),Y=y/x. Les deux motifs
durs donnent

    Y=1−AB (1000), Y=(1−A)(1−B) (1110).

Cette note classe la couche douce sans supposer B=A.
Les inégalités strictes seules ne sont pas un équivalent de l'existence
d'une face dure irréductible : on suppose en plus le motif de tétraèdre
exposé et les deux paires P10 utilisables. Le catalogue affine peut contenir
des colonnes forcées nulles ; il ne les déclare pas utilisables.

## TP39.2 — Un prix commun pour le cube et les lignes doux

Dans le cube doux, I marque A haut, J marque A bas, K marque S haut.
Modulo les termes affines des marges et le facteur x², le coût est

    A IJ+A IK+JK.

Dans les lignes douces, n∈{0,1,2} est le nombre de A hauts marqués,
L∈{0,1} marque S bas. Le coût est

    A²[n=2]+AY n+AB nL.

Le prix π commun de la marque haute A soustrait πI au coût cube et πn
au coût des lignes. Pour J,K fixés, I minimise

    I[A(J+K)−π].

Les seuls seuils cube sont donc 0,A,2A. Le coût réduit en J,K a une
interaction strictement positive :

    Δg=1 (π≤0 ou π≥2A),
    Δg=1−π (0≤π≤A), Δg=1−2A+π (A≤π≤2A).

Comme 0<A<1, Δg>0 dans tous les cas. Les marques J,K se couplent donc
sur le triangle bas {00,10,01} si α+ρS≤1, sur le triangle haut
{10,01,11} si α+ρS≥1 ; à égalité, seul le segment {10,01} est utilisable.
Les masses des trois J,K sont déterminées par leurs marges. Les choix de
I restent ceux du seuil ci-dessus, avec une liberté seulement aux égalités.

Catalogue des mots IJK tendus, avant suppression des masses forcées nulles :

|Prix|Triangle bas α+ρS≤1|Triangle haut α+ρS≥1|
|---|---|---|
|π<0|000,010,001|010,001,011|
|π=0|000,100,010,001|010,001,011|
|0<π<A|100,010,001|010,001,011|
|π=A|100,010,110,001,101|010,110,001,101,011|
|A<π<2A|100,110,101|110,101,011|
|π=2A|100,110,101|110,101,011,111|
|π>2A|100,110,101|110,101,111|

Les mots 000 ou111 montrent pourquoi une localisation centrale ne doit
pas être supposée avant cette classification. La liste est un catalogue
de supports exposés ; elle n'affirme pas leur faisabilité sur les marges
ni leur stationnarité énergétique.

## TP39.3 — Seuils des lignes et ordre exhaustif

Les deux seuils de chaque ligne L sont

    p0L=A(Y+BL), p1L=A(Y+BL+A).

Pour π<p0L, seul n=0 minimise ; à égalité, n=0,1. Entre p0L,p1L, seul
n=1 minimise ; à p1L, n=1,2. Au-delà, seul n=2 minimise.

Pour 1000 :

    0<p00<A<min(p10,p01)≤max(p10,p01)<p11<2A.

Pour 1110 :

    0<p00<min(p10,p01)≤max(p10,p01)<A<p11<2A.

Enfin p10−p01=A(A−B). Donc si u≠z, les sept événements
0,p00,p10,p01,p11,A,2A sont distincts, et leurs huit intervalles ouverts
plus sept événements ponctuels donnent exactement quinze phases par
orientation A<B ou A>B et par motif dur. Si u=z, p10=p01 et seules ces
deux paires peuvent apparaître simultanément. Aucun seuil de ligne ne
coïncide avec un seuil cube, ce qui redonne ST.3.

Le catalogue se lit sans grille : choisir le motif et l'ordre A/B, trier
les sept seuils selon les deux lignes ci-dessus, puis combiner la ligne du
catalogue cube avec les deux règles n(L). Les égalités de marges suppriment
les colonnes inutilisables ; elles ne créent aucune autre phase.

## TP39.4 — Complément explicite

Le complément des marques envoie1000 sur 1110 en conservant A,B et en
transformant

    Y↦2−Y−A−B, π↦2A−π.

Il échange triangle bas et triangle haut et inverse les quatre seuils
p00↔2A−p11,p10↔2A−p01. Le complément de CU38 a donc un support doux
différent de son triangle initial ; aucune exclusion n'est transférée sans
cette transformation complète des mots et des marges.

## TP39.5 — Marges et réduction exacte à une variable

Écrire α=a/l,ρ=b/r,αS=(a−s)/l,ρS=(b+s)/r et normaliser les masses
de la couche2 par t2=h/3. Les six marges douces sont

    somme cube=2, somme lignes=1,
    somme cube J=2α, somme cube K=2ρS,
    somme lignes L=αS, somme cube I+somme lignes n=4ρ.

Une colonne cube IJK a donc vecteur de marges (1,0,J,K,0,I), une colonne
ligne nL a vecteur (0,1,0,0,L,n). Une élimination rationnelle donne, pour
chacun des 120 cas, les masses affines en (1,α,ρ,αS,ρS), les éventuelles
équations de compatibilité et le noyau. Il y a 48 cas de rang6 et 72 de
rang5 ; 112 cas ont un noyau nul et les 8 cas de noyau1 sont exactement les
événements cube π=A. Les rangs se rapportent aux colonnes du catalogue,
avant suppression des masses forcées nulles. En particulier une phase
ouverte de rang5 peut exister sur une égalité de marges ; elle n'est pas
écartée comme nongénérique.

Pour le cube dur, poser

    q00=2−2ρ−2αS+θ, q10=2ρ−θ,
    q01=2αS−θ, q11=θ.

La marque basse A y est I=1 seulement en00 pour 1000, et partout sauf11
pour 1110. Si qI est sa moyenne, la moyenne de n dans les lignes dures
vaut n1=4α−qI. Poser v1=n1+ρS−1. Les quatre masses P10 sont

    (10):1−ρS−η, (20):η, (01):ρS−v1+η, (11):v1−η.

Ces expressions reconstruisent toutes les marges, couche par couche.
Elles ne supposent pas que la solution particulière θ=η=0 soit positive.

Les huit vecteurs bruts sont ceux de TP39.1. Pour une cellule e, noter se
leur somme et Be sa masse réelle. La matrice et le terme linéaire sont

    M=3G−Σe Be se seᵀ−(2/m)UUᵀ−[2m/(9l²r²)]VVᵀ,
    U=(a,r,b,−(a−s),−(b+s)),
    V=(−2ra,2rl,2lb,−r(a−s),l(b+s)),
    b=(2a(1−f),−2s/3,2b(1−g),(a−s)(1−f),(b+s)(1−g)),

où G est la norme catégorielle, avec multiplicité2 pour A et1 pour S.
Les deux corrections de rang1 sont les projections des jauges et du type.
Ainsi la stationnarité complète est Mv=b, dans les cinq contrastes, et
l'énergie au point-selle est bᵀv.

Écrire λ=z/x et garder les amplitudes X=x,U0=u. Le vecteur brut est
v=P(λ)(X,U0)ᵀ, avec

    1000 : v=(X,X−λU0,λX,U0,X),
    1110 : v=(X,(1−λ)(X−U0),λX,U0,X).

Les variations θ,η et le noyau doux π=A s'annulent identiquement dans
PᵀMP. On peut donc choisir leurs valeurs nulles pour calculer

    K=PᵀMP, d=Pᵀb, D=K00K11−K01²,
    NX=K11 d0−K01 d1, NU=K00 d1−K01 d0,
    N=d0 NX+d1 NU.

Si K est définie positive,

    X=NX/D, U0=NU/D, ν=U0/X=NU/NX, E=N/D,
    Pcrit=N′D−ND′=0.

Les degrés de N,D sont au plus4, ceux de NX,NU au plus3, et celui de
Pcrit au plus6. La collision ν=λ reste exclue de ce calcul : les deux
paires de lignes douces apparaissant alors ont une liberté qui ne s'annule
que sous cette contrainte supplémentaire, et pas sur le plan entier.

La positivité de K est prouvée pour une face dure dont les quatre colonnes
du tétraèdre sont utilisables. Moyenner un couplage positif sur chacune
donne B0 positif sur les quatre. Si l'énergie quadratique d'un potentiel
projeté est nulle, les trois valeurs de chaque cellule positive sont
égales. Les quatre cellules1000, ou les quatre1110, relient les six
catégories A et S bas et imposent x=z=u=0. Sur le plan ci-dessus cela
impose X=U0=0, ce qui prouve K>0. Cette preuve utilise la préservation des
contrastes par la projection. Si une colonne du tétraèdre est forcée nulle
et qu'aucun tel B0 n'existe, l'inversion n'est pas étendue à D=0 sans
argument supplémentaire. Ces cas dégénérés restent hors du présent
critère d'inversion ; le catalogue de supports les conserve.

La construction symbolique indépendante emploie les facteurs positifs

    dM=9m l²r², db=3lr, Mtilde=dM M, btilde=db b.

Elle calcule les mêmes formules tildées, avec E=m Ntilde/Dtilde. Les
facteurs sont indépendants de λ, donc les deux équations critiques sont
proportionnelles par un facteur positif.

## TP39.6 — Masses reconstruites et inégalités nécessaires

La stationnarité en y détermine θ. Pour 1000,

    θ=((M0v)y−by)/(t1 X),

et le signe s'inverse pour 1110. Après cette correction, la stationnarité
en w donne η=(b−Mθv)w/(t1 X). Le noyau doux est conservé sous la forme
d'une variable ξ, et toutes les masses finales sont affines en ξ, avec
dénominateur commun positif (t1 NX)². Le constructeur vérifie exactement
que les cinq numérateurs résiduels sont divisibles par Pcrit et que ξ,
compensé dans η, ne change aucun résidu.

Une preuve générique ne dépend pas de ces divisions finies. La variété
F1=w−x=0, F2=xy−x²+zu=0 pour 1000 (et
F2=xy−(x−z)(x−u)=0 pour 1110) a deux gradients indépendants, puisque
∂F2/∂y=x>0. Elle est paramétrée par (X,U0,λ). L'inversion K résout
les deux dérivées d'amplitudes ; Pcrit=0 résout la troisième direction
tangente. Le résidu complet est donc dans le plan normal. Les variations
η et θ du Laplacien produisent ses deux directions indépendantes : η
agit sur la normale F1, et θ a une composante y non nulle. Les deux
équations y,w déterminent ainsi leurs coefficients et annulent tout le
résidu. Le noyau doux agit dans la direction F1 et se compense dans η.

Les contraintes du domaine strict et les bornes MC/CO/ST donnent en plus

    NX>NU>0, D>0, 0<λ<1, NU≠λ NX,
    D−2NX≥0, D−2NU≥0,
    2NU+2[λ+c(1−λ)/(3l)]NX−D≥0,
    2[2−h(1−λ)/(3r)]NX−D≥0.

Le signe de NU−λNX doit correspondre à l'orientation des seuils de TP39.3.
Les masses doivent toutes être positives ou nulles. Avec ξ libre, cela
équivaut exactement à la compatibilité de toutes ses bornes inférieures
et supérieures. Ces inégalités ne sont pas remplacées par leurs valeurs
aux milieux des boîtes isolantes : le diagnostic les décide par Sturm,
PGCD et arithmétique d'intervalles rationnelles, au zéro algébrique isolé.

Sur dix profils entiers formels explicitement choisis, 38 phases ont les
marges dures et douces faisables. Leur élimination fournit une seule
racine critique dans (0,1), rejetée exactement car U0>X et parce que son
ordre λ>ν est faux. Les 37 autres phases n'ont aucune racine critique dans
cet intervalle. Ces résultats sont une vérification exacte finie, sans
certification de réalisation CP pour les profils, et non une exclusion
universelle. Les fichiers analyze_profiles.py/json conservent les
paramètres, coefficients et motifs de rejet.

La piste NU−NX≥0 sur toutes les marges faisables est fausse : une phase
faisable du profil l3,r4,a1,b3,s−1 donne NU−NX<0 à λ=3/8. Son équation
critique est cependant strictement positive en base Bernstein6. Ce
contre-exemple à une obstruction auxiliaire ne donne pas un point-selle.

La suite ouverte est donc un signe conjoint de Pcrit, des contrastes et
des masses, ou un point-selle algébrique satisfaisant aussi toutes les
inégalités duales et une classe CP réelle. Ni le catalogue ni les dix
profils ne tranchent cette alternative.

## TP39.7 — Obstruction pour le support fermé autour du prix cube π=λ

Cette section concerne les couplages doux contenus dans le support de
référence du catalogue TP39.2 à π=λ, avec un couplage dur contenu dans
le tétraèdre 1000 ou 1110 et les deux paires P10. Le vrai prix dual n'est
pas supposé égal àλ. Les
masses nulles sont autorisées, sans supposer les huit colonnes dures
utilisables. On conserve les huit catégories de populations entières
positives, c,h>0 et x>max(z,u),z,u>0. La section ne suppose ni le
triangle doux de CU38 ni une réalisation CP de toutes les marges du
domaine élargi. Les quatre certificats ont passé leur contrôle indépendant.
La restriction u≠z du catalogue global n'est pas nécessaire ici : pour
1000, p00<λ<min(p10,p01) reste strict même lorsqueν=λ. Les lignes
actives restent (1,0),(0,1), la seule liberté douce est celle du cube et
le même K est valable dans un voisinage traversant ν=λ. Le complément
donne la même conclusion pour 1110. Cette sous-branche inclut donc aussi
la diagonale u=z.

Les deux intervalles voisins du prix λ ont chacun un sous-support de ce
support de référence. L'exclusion porte donc sur les trois phases

    1000 : p00<π<min(p10,p01),
    1110 : max(p10,p01)<π<p11,

incluant l'événement π=λ et ses deux intervalles ouverts adjacents.
Dans les huit groupes motif/ordre/triangle, cela représente exactement
24 phases des 120. Le contrôle indépendant check_phase_tables.py de root
vérifie les 24 inclusions de supports. Aux événements bornes de ces
intervalles, le résultat reste valable si les colonnes supplémentaires ont
masse nulle ; il ne couvre pas leurs nouveaux couplages de masse positive.

### Couverture rationnelle des marges

Pour 1000, passer aux coordonnées (α,ρ,p,q), avec p=1/l,q=1/r. Ainsi

    αS=α−sp, ρS=ρ+sq,
    μ1=2α+ρ−2sp/3+sq/3, μ2=α+2ρ−sp/3+2sq/3.

Les huit populations entières positives impliquent, pour s=+1,

    2p≤α≤1−p, q≤ρ≤1−2q,

et, pour s=−1,

    p≤α≤1−2p, 2q≤ρ≤1−q.

Les conditions c,h>0 donnent 2p>q et 2q>p. On les remplace par leurs
versions larges, et l'on autorise p=q=0 dans la fermeture compacte. Cette
fermeture contient tous les profils entiers concernés et plus de points
réels ; aucun de ses sommets n'est présumé réaliser une classe CP.

Le paramètre θ du tétraèdre et les masses P10 imposent

    max(0,2ρ+2αS−2,3μ1−4)≤θ≤min(2ρ,2αS,3μ1−3).

Si les huit colonnes dures sont utilisables, une moyenne de leurs
couplages donne toutes leurs masses strictement positives, donc les trois
bornes inférieures sont strictement sous chacune des trois bornes
supérieures. Le domaine fermé conserve seulement les inégalités larges.
Cette stricte version n'est pas nécessaire à TP39.7 : les masses nulles
satisfont les mêmes bornes larges et restent dans les domaines certifiés.
Outre les bornes de populations, elles impliquent

    1≤μ1≤2,
    4α+ρ+sq≥1,
    6α+ρ−2sp+sq≤4,
    4α+3ρ+sq≤4.

Dans le support de référence 1000, les lignes douces sont exactement
(n,L)=(1,0),(0,1), de masses
1−αS etαS. La masse cube de la marque I vaut donc

    Ic=4ρ+αS−1.

Dans le triangle bas, 2−2α−2ρS≤Ic≤2. Cela donne μ2≥1 et
α+4ρ−sp≤3. En ajoutant deux fois α+ρ+sq≤1 à cette dernière
inégalité, on obtient 3μ2≤5. Dans le triangle haut,
0≤Ic≤4−2α−2ρS donne α+4ρ−sp≥1 et μ2≤5/3. La borne
μ2≥1 s'y déduit aussi du triangle :

    μ2≥1+ρ−s(p+q)/3.

Pour s=−1, le dernier terme ajouté est positif. Pour s=+1, utiliser
ρ≥q et p≤2q. Les quatre domaines peuvent donc inclure 1≤μ2≤2.

Les demi-espaces correspondants sont explicités dans piA_polytope.py et
dans piA_domains.json. L'audit indépendant de root reconstruit les marges
des 120 phases et vérifie 70 certificats de Farkas impliquant ces
demi-espaces : experiments/round39/audit_piA_coverage.py et
piA_coverage_audit.json. Cet audit prouve une couverture nécessaire ;
aucune équivalence réciproque ni positivité polynomiale n'en est déduite.

|s|Triangle|Sommets|Facettes|Simplexes de dimension 4|
|---|---|---:|---:|---:|
|−1|bas|20|10|32|
|−1|haut|5|5|1|
|+1|bas|16|9|20|
|+1|haut|19|10|28|

L'énumération des sommets résout chaque choix de quatre contraintes
actives indépendantes puis teste toutes les inégalités. Elle est complète
pour ces polytopes bornés de dimension 4. Les facettes sont exactement les
ensembles de sommets d'une inégalité active, de dimension 3. La
triangulation tire depuis le premier sommet de chaque face et conifie les
facettes qui ne le contiennent pas, avec le même ordre global de sommets
sur toutes les faces. Par récurrence sur la dimension, ces cônes couvrent
la face et leurs intérieurs sont disjoints ; leurs restrictions communes
sont les mêmes triangulations. Les 81 simplexes couvrent donc les quatre
domaines, y compris leurs bords. Le contrôle géométrique indépendant de
root ne réutilise pas ce triangulateur : check_polytope_cover.py et
piA_polytope_cover_audit.json vérifient toutes les intersections de quatre
hyperplans, 328 faces et 627 chaînes orientées de frontières. Les mutations
de simplex manquant ou dupliqué et de sommet déplacé sont rejetées.

### Polynôme et multiplicateur de contraste

Dans les coordonnées inverses, employer les facteurs positifs

    Mhat=9pq(p+q)M, bhat=3pq b.

Construire K,d,D,NX,NU,N à partir de ces matrices comme dans TP39.5.
L'énergie physique vaut E=mN/D, les amplitudes physiques sont
3(p+q)(NX,NU)/D, et leur rapport reste ν=NU/NX. Les facteurs sont
constants en λ.

Fixer le vrai couplage B contenu dans ces supports. Sa matrice M_B est
constante lorsque λ varie ; ses masses se décrivent par les mêmes
θ,η,ξ, avec des zéros autorisés. L'annulation de ces trois paramètres
est polynomiale : K_B(λ)=P(λ)ᵀM_BP(λ) est donc identique au modèle
pour tout λ, même si le vrai prix dual est différent de λ. La
stationnarité complète M_Bv=b impose la dérivée tangentielle nulle.
Lorsque D>0, l'élimination des amplitudes donne ainsi
Pcrit=N′D−ND′=0. Aucun argument de dualité au prix de référence λ
n'est utilisé pour cette implication.
Pour tout vrai couplage, M est la forme d'énergie projetée, donc M et K
sont positives semi-définies et D≥0. Si D>0, K est définie positive,
l'inversion est valide et x>u impose NU−NX<0. Cela ne requiert pas
l'utilisabilité des colonnes si D>0 est connu par ce raisonnement.

Si D=0, la stationnarité d'amplitudes s'écrit

    K(Xphys,Uphys)ᵀ=3(p+q)d.

En multipliant par adj(K), on obtient NX=NU=0, puisque p+q>0.
Alors N=d0NX+d1NU=0 et Pcrit=N′D−ND′=0 au même λ, sans
supposer N′=0. Le numérateur de Hκ vaut donc 0 pour tout κ. Le
certificat strict ci-dessous exclut aussi ce cas singulier. Cette
exception propre à TP39.7 n'étend pas l'inversion générale de TP39.5
aux autres phases de rang déficient.

Le terme d0 est strictement positif. Pour s=−1, toutes les composantes
de b intervenant dans d0=bx+by+λbz+bw sont positives. Pour s=+1,
by=−2/3, tandis que a≥2,l−a≥1 donnent

    bx=2a(1−f)≥16/9>2/3.

En effet, à a fixé ce terme croît avec l≥a+1, et sa valeur minimale
vaut 8a/[3(a+1)]≥16/9.
Les autres termes sont positifs ; multiplier par 3pq préserve leur signe.

Pour chaque simplex, le certificat choisit un rationnel κ≥0 et vérifie

    Hκ=[Pcrit+κD d0(NU−NX)]/(p+q)>0.

La division par p+q est exacte dans l'anneau polynomial. Ce facteur est
strictement positif pour les profils finis. Si Pcrit=0 et x>u, alors
Hκ≤0, y compris lorsque κ=0. La stricte positivité de Hκ interdit
donc la stationnarité sur cette phase lorsque D>0 ; le cas D=0 donne
Hκ=0 et est également exclu. L'indépendance de K par rapport à θ,η,ξ
est une identité polynomiale, donc elle reste valable quand des masses
sont forcées nulles. Aucune résolution de racines ni
reconstruction de masses à un zéro algébrique n'est nécessaire ici.

### Certificat complet de signe, stricte positivité et indépendance

Sur chacun des 81 simplexes, le degré total en ses quatre coordonnées
libres est au plus 17, et le degré en λ au plus 8. Le constructeur
exprime Hκ dans la base produit Bernstein du simplex de degré 17 et de
l'intervalle λ∈[0,1] de degré 8. Il y a

    binom(21,4)×9=53865 coefficients par simplex.

Tous les coefficients sont rationnels exacts. Leur nonnégativité donne
Hκ≥0. La stricte positivité utilise en plus chaque sommet fini v_i,
c'est-à-dire p_i+q_i>0 : au moins un coefficient de la tranche pure
τ_i^17 est strictement positif. Si p+q>0 dans le simplex, au moins un
sommet fini a un poids barycentrique τ_i>0. Tous les polynômes de
Bernstein de l'intervalle sont strictement positifs lorsque 0<λ<1.
Le terme ainsi choisi est donc strictement positif, même sur les faces
de ratio ou de marges. Il n'est pas nécessaire de supposer les
coordonnées barycentriques toutes strictement positives.

La normalisation entière ne change aucun signe. Si V est le PPCM des
dénominateurs des sommets et C celui des coefficients de Hκ, la
substitution affine est multipliée par CV^17. Pour un coefficient
puissance a_{β,k}, sa contribution au coefficient Bernstein d'indices
(i,j) est

    a_{β,k} [∏t binom(i_t,β_t)] (17−|β|)!∏t β_t!/17!
             ×binom(j,k)/binom(8,k),

avec β≤i,k≤j. Les quatre indices libres i_t ont somme au plus 17,
le cinquième indice barycentrique valant 17−Σi_t. Le code applique
exactement cette formule par quatre transformations binomiales puis
vérifie son inverse. Un dénominateur commun 17! PPCM_k binom(8,k)
est strictement positif et rend tous les calculs intermédiaires entiers.

Les certificats compacts piA_domain_s{-1,1}_{low,high}.json conservent
les domaines, simplexes, κ, nombres de coefficients et empreintes exactes
de tous les coefficients. Une empreinte seule ne constitue pas la
vérification de signe : check_piA_domain.py régénère chaque coefficient,
vérifie tous les signes, toutes les tranches strictes et l'identité
inverse complète vers la base puissance.

Le modèle de ce contrôleur, independent_piA.py, ne lit ni le constructeur
de stationnarité ni les tables de phases. Il additionne directement les
trois différences de paires dans chaque cellule, puis soustrait les deux
projections. Ses K,d,N,D,NX,NU,Pcrit coïncident par 28 identités
polynomiales génériques avec le constructeur, pour les quatre domaines
(independent_piA_identities.json). L'arithmétique polynomiale et les
changements de base sont partagés, et chaque changement de base possède
une identité inverse vérifiée exactement.

Les quatre rapports piA_verification_s{-1,1}_{low,high}.json sont PASS :
81 simplexes,4 363 065 coefficients,44 mutations rejetées. Chaque
expérience de contrôle dure moins de 225 secondes et possède une alarme
de 570 secondes. Les corruptions portent sur le domaine, une carte
manquante, les sommets, la normalisation, les degrés, le multiplicateur
et les coefficients. Ces nombres n'incluent pas les audits séparés de
root ni les diagnostics finis.

Les tentatives antérieures à coefficients Bernstein négatifs sont
conservées. Elles ne réfutent pas un signe sur le domaine et ne donnent
pas de point-selle. Une première tentative avec degré λ fixé à 6 a
omis les termes du multiplicateur de degré 8 ; l'identité inverse l'a
rejetée avant toute certification, et piA_combination_failure.json
conserve cet échec.

Le complément TP39.4 conserve le prix de référence π=λ et échange les
deux triangles et le signe de s. L'exclusion s'étend donc à 1110 avec
ses mots complémentés, dont les lignes douces (2,0),(1,1). Les événements
de ligne comportant une nouvelle colonne de masse positive, les autres
événements cube et les autres intervalles restent hors de cette
obstruction. Aucune rationalité centrale générale n'est conclue.
