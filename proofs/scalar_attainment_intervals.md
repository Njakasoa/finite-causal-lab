# CI — Critère de covariance pour atteindre la borne arithmétique

Boucle33, preuve root relue intégralement par Sol6.1Max. Preuve analytique,
contrôles exacts séparés, aucune nouveauté historique ni formalisation compilée.

## CI.1 — Contrat et notations

Conserver IG/CP/PB : un encodeur et un transducteur communs à toutes les
préparations et politiques adaptatives, action avant observation, label
initial seulement, m états persistants, temps externe, aucune graine
persistante gratuite. Fixer m,T,r et la classe q avant q→∞. Ici T≥3,
0<r<m, l=m−r, k=floor(Tr/m), h=Tr−km. Les deux couches j=k,k+1 ont
masses b_k=m−h et b_(k+1)=h ; omettre une couche de masse nulle.

Les fractions IG sont f=fL,g=fH. Un profil minimal a les charges
δ=−f ou1−f en bas, −g ou1−g en haut. Chaque mode possède K=lf+rg
marques et les totaux de marques bas/hauts sont Tlf/Trg. Ces derniers
sont des entiers par CP. Poser

    N=T[lf(1−f)+rg(1−g)],
    μ_j=(T−j)f+jg, d_j=floor(μ_j), τ_j=μ_j−d_j,
    D=Σ_j b_j τ_j(1−τ_j), B_AC=N²/(TN−D).

Si N=0, l'énergie et B_AC sont nulles ; traiter ce cas séparément.
Pour N>0, TN−D>0 dans IG (voir GN). AC et PB donnent E_global≥B_AC.
L'égalité à profil minimal exige simultanément M∈{d_j,d_j+1} presque
sûrement dans chaque couche et L_Bδ=(T−D/N)δ. C'est l'égalité de Cauchy
pour l'énergie inverse et l'égalité dans la variance arithmétique.
Lorsque τ_j=0, la condition signifie M=d_j exactement.

## CI.2 — Intervalle exact de covariance dans une couche

Fixer une couche j. Noter X le nombre de marques basses, Y celui de
marques hautes, M=X+Y. Toute loi réalisant les marges d'un profil minimal
satisfait EX=x=(T−j)f et EY=jg. Sous égalité AC, M=d+Z où Z∈{0,1}
et P(Z=1)=τ. Pour z=0,1 les bornes combinatoires sont exactement

    L_z=max(0,d+z−j) ≤ X ≤ U_z=min(T−j,d+z).

Poser v=E[XZ]. Les deux moyennes conditionnelles imposent

    v_- = max(τ L_1, x−(1−τ)U_0),
    v_+ = min(τ U_1, x−(1−τ)L_0).                  (CI.1)

Un v est réalisable si et seulement si v_-≤v≤v_+. La nécessité vient
immédiatement des bornes. Pour la suffisance, dans chaque branche z de
probabilité non nulle, choisir X sur les deux entiers voisins de sa moyenne :
v/τ pour z1, (x−v)/(1−τ) pour z0. Les bornes L_z,U_z étant entières,
ce choix reste dans l'intervalle autorisé. Puis Y=d+z−X est admissible.
Les branches de masse nulle sont omises ; aucune division par zéro.
Cette construction utilise au plus quatre couples entiers(X,Y) par couche.

Ainsi l'ensemble des covariances réalisables est précisément

    I_j=[v_-−xτ, v_+−xτ].                         (CI.2)

Si cet intervalle est vide, aucune loi de cette couche ne peut atteindre
la variance arithmétique. L'énoncé est une caractérisation de lois de comptes ;
il n'affirme pas encore leur réalisation avec des populations modales différentes.

## CI.3 — Nécessité pour tous les profils minimaux

Supposer qu'un couplage minimal atteint AC. L'équation propre implique

    Σ_e B_e X_e(M_e−μ_layer(e))
       = (D/N) Σ_(sommets bas marqués) δ_v
       = (D/N) Tlf(1−f).                         (CI.3)

En effet, sommer Σ_(e contenant v) B_e Σ_(w∈e)δ_w=(D/N)δ_v sur les
sommets bas marqués compte chaque cellule X_e fois. La somme des charges
d'une cellule est M−μ_j. Les marges de chaque couche assurent EM=μ_j,
donc le membre gauche est Σ_j b_j Cov_j(X,M).

Par CI.2, une condition nécessaire, indépendante de l'allocation des marques
entre modes, est donc

    Σ_j b_j inf I_j ≤ (D/N)Tlf(1−f) ≤ Σ_j b_j sup I_j,
    tous les I_j étant non vides.                (CI.4)

Si CI.4 échoue, l'énergie globale est STRICTEMENT supérieure à B_AC : PB
fournit un optimum minimal ; l'égalité de sa valeur imposerait CI.3.
L'existence de l'optimum est celle d'IG. Le résultat ne dépend pas d'un
scan et ne suppose pas la faisabilité de V.

## CI.4 — Suffisance et formule globale lorsque rg est entier

Supposer rg entier. K=lf+rg étant entier, lf l'est aussi. Le profil
canonique PB est identique dans tous les modes, avec populations
(l(1−f),lf,r(1−g),rg). Si CI.4 passe, choisir des covariances rationnelles
c_j∈I_j telles que Σ_j b_j c_j=(D/N)Tlf(1−f). Par exemple interpoler
simultanément tous les intervalles avec le même θ∈[0,1], rationnel ;
si leur largeur totale est nulle, prendre leur unique valeur.

CI.2 construit une loi rationnelle de(X,Y) dans chaque couche. Pour chaque
couple, répartir uniformément les quatre catégories entre les T modes avec
comptes(T−j−X,X,j−Y,Y), puis choisir uniformément les états de chaque
catégorie. Les catégories absentes sont nécessairement inutilisées, car
leurs comptes non négatifs ont espérance nulle. Multiplier par la masse b_j.

L'échangeabilité donne à chaque sommet bas marqué sa marge
b_j (T−j)/(Tl), identique à la marge bas IG ; de même pour les autres
catégories, avec b_j j/(Tr) en haut. C'est donc un couplage du profil
répliqué, conservant séparément toutes les marges de couche.

L'égalité CI.3 donne l'équation propre pour chaque bas marqué : par
symétrie, le moment par sommet est (D/N)(1−f). La somme des moments
de tous les sommets bas vaut Σ_j b_j(T−j)E(M−μ_j)=0, donc les bas
non marqués ont le moment opposé nécessaire, −(D/N)f. Pour les hauts,
utiliser Cov(Y,M)=Var(M)−Cov(X,M) et

    N=Tlf(1−f)+Trg(1−g).

Leur moment total marqué vaut (D/N)Trg(1−g) ; les non marqués suivent
de la même somme nulle. Si une catégorie est absente, son équation est
omise ; la catégorie restante a charge nulle et moment nul. Ainsi
L_Bδ=(T−D/N)δ sur TOUS les sommets. Prendre p=Nδ/(TN−D) donne
stationnarité et énergie B_AC. PB conclut globalement.

**Théorème CI.** Pour tout paramètre IG avec T≥3,N>0 et rg entier,
E_global=B_AC si et seulement si CI.4. En cas d'égalité, un couplage
optimal rationnel explicite existe sur au plus huit orbites de comptes.
En cas d'échec, la valeur est strictement plus grande ; le théorème ne
calcule pas cette valeur stricte, déjà rationnelle par RP/EP.

Huit orbites ne signifient ni huit cellules étiquetées ni huit états
persistants. La construction ne donne pas un calendrier optimal à q fini.
La période et la récupération de tels témoins restent celles de CP/IG.

## CI.5 — Dilation : classification exacte des multiples répliqués

Fixer une vraie classe IG (m,T,r,q). Remplacer m,r par sm,sr avec s entier
positif, et conserver q. Alors k reste le même, h,m−h,a sont multipliés par s ; c_IG reste inchangé,
les degrés idéaux et leurs fractions f,g restent inchangés. Les pentes de
degrés et leur période restent inchangées. Les grandes valeurs q de la
classe réalisent le nouveau profil par CP.

Soit d0 le dénominateur réduit de rg. Puisque Trg est entier, d0 divise T.
Pour chaque s multiple de d0, le profil canonique dilaté est répliqué.
Les intervalles I_j sont inchangés, N,D,b_j sont multipliés par s : CI.4
est donc invariant sous cette dilation. On obtient la dichotomie exacte :

- si CI.4 passe, pour TOUS les multiples positifs s de d0,
  E_global(sm,T,sr)=s B_AC(m,T,r), et C_IG est indépendant de s ;
- si CI.4 échoue, aucune dilation entière, même non multiple de d0,
  n'atteint la borne AC, par CI.3.

Pour s non multiple de d0, un test positif n'est que nécessaire. Exemple
m8,T3,r5,q19mod45 : CI.4 passe mais à s1 la face V est vide (VF.4),
et E=1021/1065>B_AC=41/64. Les multiples de3 atteignent la borne par CI,
tandis que la famille s4+3n la réalise par la construction distincte ID.
Les deux mécanismes ne sont pas confondus.

## CI.6 — Décision et témoin comprimé en taille binaire

Soit L la longueur binaire de(m,T,r,q). Le test utilise un nombre constant
de sommes, produits, quotients, divisions euclidiennes et comparaisons :
deux couches et quatre bornes entières par couche. Chaque nombre intermédiaire
a O(L)bits, car la profondeur des expressions est constante. La décision
CI.4 est donc polynomiale en L ; elle est effectivement implémentée dans
build_intervals.py, sans moteur de QE, d'ellipsoïde ou de programmation entière.

En cas de réplication et d'égalité, θ et les moyennes conditionnelles ont
aussi O(L)bits. Les au plus huit comptes et masses ont cette même borne.
C'est une description comprimée avec choix uniforme à l'intérieur des
orbites. Elle ne calcule pas explicitement chaque probabilité étiquetée :
les cardinalités d'orbites peuvent avoir une taille exponentielle en logT.
Aucun algorithme binaire polynomial pour énumérer les cellules n'est affirmé.

Le vérificateur contrôle deux horizons de41et101bits. Pour ces cas, il ne
parcourt pas X=0,…,T : à M fixé, tous les moments (1,X,M,X(M−μ)) sont
affines en X, donc l'enveloppe des comptes est engendrée par ses deux
extrémités. L'énumération des sommets de lois sur au plus quatre extrémités
contrôle indépendamment les bornes. Pour les18petits cas, toutes les
valeurs entières de X,Y sont énumérées.

## Statut

Preuve relue. Les contrôles rationnels indépendants reconstruisent les lois
de comptes, toutes les marges et l'équation
propre ; les échecs d'intervalle sont aussi certifiés. Vingt contrôles
par énumération indépendante de sommets, treize altérations rejetées. L'argument ne
résout ni la rationalité générale ni la localisation canonique hors de la
classe répliquée. Nouveauté et importance majeure externes non établies.
