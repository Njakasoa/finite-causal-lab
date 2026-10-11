# HO — fermeture du système extérieur dur1000

Boucle36, base de85af7573048ce8b7cb2818cefe99ca4e7bf3ae.
Dérivation analytique Sol6.1Max ; contrôles symboliques rationnels séparés.
Aucune nouveauté historique, formalisation compilée ni irrationalité IG
n’est revendiquée.

## HO.1 — Contrat et hypothèses exactes

Conserver IG/CP/PB : un encodeur et un transducteur communs à toutes les
préparations et politiques adaptatives, action avant observation, m états
persistants, horloge externe, label accessible seulement initialement,
aucun aléa persistant extérieur gratuit. Fixer m,T,r et la classe q avant
q→∞. Toutes les marges sont conservées séparément dans chaque couche.
Le couplage limite n’est pas, à lui seul, un calendrier à q fini.

Ici T=3,k=1,l=m−r,h=2r−l>0,c=2l−r>0. Le profil canonique PB a deux
modes A et un singleton S. Dans l’ordre (L0,L1,H0,H1), écrire

    A=(l−a,a,r−b,b),       S=(l−a+s,a−s,r−b−s,b+s),
    s∈{−1,1}, f=(a−s/3)/l, g=(b+s/3)/r,
    α=a/l, ρ=b/r, αS=(a−s)/l, ρS=(b+s)/r,
    t1=c/3, t2=h/3, μ1=2f+g, μ2=f+2g.

Les huit catégories sont présentes. Cette condition est nécessaire pour
les quatre contrastes positifs de la branche considérée ; on ne crée pas
de contraste physique pour une catégorie absente. Supposer μ1≤1.

La branche cible est un point-selle global invariant dont la couche1
utilise les quatre colonnes du tétraèdre1000, avec

    x>max(z,u), z,u,w>0, ν>0.

Dans les coordonnées brutes de FD,

    A:(0,x,y,y+z),       S:(0,u,0,w),

le complément SY corrigé donne

    xy+zu=0,       donc y=−zu/x<0.                    (HO.1)

Cela force la paire de lignes basse00/10 et le singleton01 ; les autres
lignes ont un écart strict. Le motif1110 n’est pas traité par HO.1.

Enfin poser

    d=max(0,4ρ+αS−1),       ν′=4ρ−d,
    2α+d+2ρS≤2.                                     (HO.2)

HO.2 est la faisabilité explicite de P2. Elle implique μ2≤1 ; elle
n’est pas déduite de μ1≤1. Sous HO.1–2, P2 force τ′=d et aucune
co-occurrence marquée dans la couche2. L’absence de ces hypothèses
laisse d’autres branches ouvertes.

## HO.2 — Le couplage est entièrement déterminé par τ

Normaliser les masses par tj dans leur couche. En couche1, I,J,K marquent
respectivement A bas,A haut,S bas. La masse du cube vaut2. Poser τ=q100
et t=τ+2ρ+2αS−2. Toutes les masses sont

| Orbite cube1 | Masse |
|---|---|
|100|τ|
|010|2−2αS−τ|
|001|2−2ρ−τ|
|011|t|

Les lignes contiennent deux A bas ; n compte leurs marques et L marque
S haut. Avec ν=4α−τ, leurs masses sont

    b00=1−ρS−ν,       b10=ν,       b01=ρS.            (HO.3)

La totalité de la faisabilité STRICTE de cette couche est

    τ∈I=(a0,b0),
    a0=max(0,2−2ρ−2αS),
    b0=min(4α,2−2ρ,2−2αS).                          (HO.4)

En effet, les quatre masses cube et ν sont strictement positives
exactement sous HO.4 ; ρS>0 et

    b00−t=3(1−μ1)≥0

assurent b00>0. Une égalité μ1=1 ne détruit donc pas cette positivité.
Si a0≥b0, la branche est marginalement impossible.

En couche2, I,J,K marquent respectivement A bas,A haut,S haut. P2 fixe
les quatre masses cube

    q000=2−2α−d−2ρS, q100=2α, q010=d, q001=2ρS

et les trois lignes, contenant deux A hauts et S bas,

    b′00=1−αS−ν′,       b′10=ν′,       b′01=αS.       (HO.5)

Elles sont non négatives par HO.2 et la définition de d. Si d>0,
b′00=0 ; si d=0,q010=0. À 4ρ+αS=1, ces deux masses sont nulles.
Des masses supplémentaires peuvent s’annuler à la frontière HO.2.
Aucune de ces colonnes nulles n’est déclarée utilisable.

Ces quatorze comptes d’orbites et leurs masses donnent TOUTES les marges
de catégories, séparément dans chaque couche. Chaque orbite signifie
la loi uniforme sur les cellules étiquetées de ses comptes, avec échange
des deux modes A et choix uniforme des états de chaque catégorie.
Les marges déterminent le couplage invariant Bτ de façon unique.
Cette unicité ne concerne pas les couplages non invariants.

## HO.3 — Dual complet, sans condition de transport cachée

Modulo les marges, les coûts de la couche1 peuvent s’écrire

    xy I+xz IJ+xu IK+zu JK,
    x²[n=2]+xw nL.

Sous HO.1, le dual cube est −zu+zuJ+zuK, de pente commune zéro en I
et n ; les deux constantes de lignes valent zéro. Les égalités sont
exactement100,010,001,011 et00,10,01. Les écarts des autres colonnes sont

    cube000 : zu ; cube110 : z(x−u) ;
    cube101 : u(x−z) ; cube111 : xz+xu−zu ;
    ligne20 : x² ; ligne11 : xw ; ligne21 : x²+2xw.

Ils sont strictement positifs. Le transport complet de couche1 a donc
exactement ce support utilisable lorsque τ∈I.

En couche2, le coût modulo les marges est

    −yz J+xz IJ+xw IK+zw JK,
    z²[n=2]+zu nK.

Si d=0, le dual zéro est faisable, avec égalités cube000,100,001 et
lignes00,10,01. Si d>0, prendre le dual cube −yzJ et le dual ligne
−yz(n+K−1). Leur valeur totale est −yzd. Les égalités sont alors les
quatre cubes sans co-occurrence et les lignes10,01. En particulier,
les écarts de lignes20 et11 valent z(z+y),z(u+y), strictement positifs
car −y=zu/x<min(z,u). L’écart21 vaut z²+2zu+2yz>0. Toutes les autres
colonnes ont un co-produit de coefficient strictement positif.

À d=0=4ρ+αS−1, les deux duals sont optimaux et le support utilisable
est contenu dans leur intersection. Les masses de HO.5 satisfont bien
ces égalités. Ces constructions vérifient toutes les quatorze colonnes
de chaque couche ; aucun test d’échange limité ne remplace le dual.
Les termes de marges retirés se rajoutent pour redonner le carré complet.

La projection du potentiel brut ajoute des constantes par groupe et un
contraste commun de type, dont la somme est fixe dans chaque couche.
Le carré change donc par une fonction affine des comptes. Les duals
restent valides après cette projection.

## HO.4 — Projection exacte et absence de singularité intérieure

Soit v=(x,y,z,u,w). Noter vi le vecteur brut de la catégorie i et se sa
somme sur l’orbite e. Avec la multiplicité2 pour A et1 pour S, poser

    G=Σ_i multiplicité_i population_i vi viᵀ,
    U=(a,r,b,−(a−s),−(b+s)),
    V=(−2ra,2rl,2lb,−r(a−s),l(b+s)),
    λtype=2m²/(3lr),
    Mτ=3G−Σ_e Bτ,e se seᵀ−(2/m)UUᵀ−λtype VVᵀ/(3mrl),
    b5=(2a(1−f),−2s/3,2b(1−g),(a−s)(1−f),(b+s)(1−g)).

Alors vᵀMτv est l’énergie quadratique du potentiel projeté dans U∩ζ⊥,
où ζL=−r,ζH=l. Le terme en U retire les jauges de groupes ; celui en V
retire le vecteur propre commun ζ. La même projection donne b5ᵀv=δ·p.
Les huit catégories présentes rendent cette paramétrisation injective
sur l’espace invariant de dimension5. La stationnarité complète équivaut
donc à Mτv=b5, puis s’étend par invariance à tous les états étiquetés.

**Lemme de connexion.** Pour tout τ∈I, Mτ est définie positive.

En effet,

    pᵀL_Bp=Σ_e B_e Σ_(i<j dans e)(p_i−p_j)².

Les orbites100 et010 de couche1 relient, via S_L0, les quatre catégories
de A dans chacun des deux modes. Les orbites001/011 relient S_L1 ; les
lignes00 et01 relient S_H0 et S_H1. Toutes ces masses sont strictement
positives par HO.4. L’uniformité interne et l’échange des A rendent le
graphe sur les états étiquetés connecté. Son noyau est seulement la
constante globale, qui ne rencontre U que suivant zéro. La couche2 ajoute
une forme positive semi-définie et ne peut créer de noyau.

Il n’y a donc AUCUNE strate singulière intérieure omise par une inversion
générique. Les bornes de I, en revanche, peuvent supprimer des orbites ;
elles sont traitées séparément dans HO.6. Cette preuve de rang utilise
le support effectivement positif, pas la présence de colonnes simplement
dualement tendues.

## HO.5 — Critère global nécessaire et suffisant et unicité

La seule variation de Bτ vérifie

    M′τ=−2t1 Q,       vᵀQv=xy+zu, rank Q=4.

Les paramètres de projection ne dépendent pas de τ. Définir sur I

    vτ=Mτ⁻¹b5,       R(τ)=b5ᵀMτ⁻¹b5.

**Critère HO.** Il existe un point-selle global dans la branche HO.1–2
si et seulement s’il existe τ∈I tel que

    (vτ)x>max((vτ)z,(vτ)u),
    (vτ)z,(vτ)u,(vτ)w>0,
    (vτ)x(vτ)y+(vτ)z(vτ)u=0.                        (HO.6)

Nécessité : SY et P2 imposent HO.2–5 ; toutes les masses sont celles
de Bτ et la stationnarité complète impose l’unique vτ.
Suffisance : HO.6 et les masses donnent les duals complets de HO.3,
donc Bτ minimise le transport au potentiel pτ. L’équation Mτvτ=b5
donne L_Bτpτ=δ ; pτ maximise la quadratique énergétique de Bτ. C’est
un point-selle du problème COMPLET, pas seulement du transport restreint.
PB conclut l’optimalité globale contre tous les profils CP.

Ce critère n’utilise ni une localisation universelle sur V, ni un ordre
faible des contrastes entre A et S. Les bornes MC suivent de l’existence
du point-selle ; elles ne sont pas des hypothèses supplémentaires cachées.

La dérivation de l’inverse donne exactement

    R′(τ)=2t1[(vτ)x(vτ)y+(vτ)z(vτ)u],
    R″(τ)=2(M′τvτ)ᵀMτ⁻¹(M′τvτ)≥0.                  (HO.7)

Si R″ s’annule en un point τ0∈I, M′vτ0=0. Alors le même vecteur vτ0
résout Mσv=b5 pour TOUT σ∈I ; l’inverse étant unique, vσ est constant
et R l’est aussi. Or ker M′={x=y=z=u=0}. Ce cas constant ne peut donc
contenir de point strictement dur. Sinon R″>0 partout sur I.

**Obstruction structurelle HO.** La branche possède au plus UN
point-selle invariant : son τ serait l’unique point critique du R
strictement convexe. Il faut encore vérifier les inégalités de HO.6 à
ce point critique ; minimiser R sur I ne suffit pas à un certificat global.
Le couplage invariant et le potentiel y seraient uniques. L’unicité des
couplages étiquetés non invariants n’est pas affirmée.

## HO.6 — Test de bord exact, y compris matrices singulières

Mτ est affine rationnelle et définie positive dans I. Aux bornes a0,b0,
elle est positive semi-définie. Toute limite de R y est rationnelle ou
+∞. Si b5 n’est pas dans l’image de la matrice de bord, R tend vers+∞.
Sinon la limite est b5ᵀMbord^†b5, calculable par un système linéaire
rationnel. Cela suit aussi du complément de Schur du noyau rationnel du
bord ; son bloc de premier ordre est défini positif, puisque l’intérieur
est défini positif.

Pour le TEST DE DÉRIVÉE, il faut prendre la limite unilatérale de R′,
et non substituer arbitrairement une solution de Mbordv=b5 dans xy+zu.
Le potentiel limite peut avoir une composante non nulle dans le noyau
du bord. R est une fraction rationnelle ; annuler les facteurs communs
à la borne donne la dérivée limite rationnelle si R y est finie. Si R
diverge, la dérivée tend vers−∞ à gauche, +∞ à droite.

Hors du cas constant (déjà exclu par dureté), les règles exactes sont :

* R′(a0+)≥0 exclut toute la branche ;
* R′(b0−)≤0 exclut toute la branche ;
* R′(a0+)<0<R′(b0−) donne un unique point critique intérieur, puis
  HO.6 décide s’il fournit un vrai point-selle global.

Ces tests exploitent la convexité démontrée, pas une extrapolation à
partir de plusieurs évaluations. Si Mbord est inversible, son inverse
rationnel suffit pour le test ; s’il est singulier, le calcul de limite
ci-dessus conserve toutes les composantes nécessaires.

Les bornes ne sont pas des points stricts de cette branche. Aucun résultat
sur ν=0, un tétraèdre amputé,1110, l’échec de P2 ou une autre couche
dure n’est déduit de ce test. La rationalité générale et la positivité
universelle du test au coin de variance restent ouvertes ici.

## HO.7 — Statut et contrôles

Le constructeur et le checker indépendant du lot round36_outer vérifient
les comptes de catégories, leurs marges affines, les rangs et moments de
variation, la connexion du support et les duals complets, par identités
rationnelles et Bernstein multivarié. Les contrôles de bords singuliers
sont des faisceaux abstraits, pas des classes IG nouvelles.

Aucune cible m13r5q39 ni son miroir n’a été recalculée dans ce lot : root
les traite séparément. Aucun scan de classes, solveur flottant ou appel
supplémentaire n’a été effectué. Les échecs, commandes, empreintes et
limites sont archivés ; la preuve ne dépend pas d’une grille.
