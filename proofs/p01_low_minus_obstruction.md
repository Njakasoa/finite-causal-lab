# P01L49 — obstruction quadratique de p01/A<B bas/s−

Preuve analytique appuyée sur un certificat rationnel exact reconstruit
indépendamment. L'interface T3,k1, les préparations, les quantificateurs,
l'action avant observation et toutes les mémoires restent ceux de
RESEARCH_QUESTION.md et TP39. Aucune nouvelle mémoire gratuite ni
modification du modèle initial n'est introduite. Aucune nouveauté
historique ni formalisation compilée revendiquée.

## Contrat et domaine nécessaire

Considérer une vraie selle globale T3,k1 avec l,r,a,b entiers, s=−1,
c=2l−r>0, h=2r−l>0 et les huit populations

    (l−a,a,r−b,b,l−a−1,a+1,r−b+1,b−1)

strictement positives. Le support dur est contenu dans1000/P10 ; le doux
est contenu dans p01/A<B, triangle bas. Les masses nulles et les
sous-supports contenus sont admis. Les contrastes vérifient x=w=X>u>z>0.
Poser

    α=a/l, ρ=b/r, p=1/l, q=1/r,
    αS=α+p, ρS=ρ−q, T=p+q, R=p+4q,
    λ=z/X, ν=u/X, 0<λ<ν<1,
    μ1=2α+ρ+2p/3−q/3, v0=3μ1−3.

**P01L49.** Aucune telle selle n'existe.

Le support doux contient les cubes100,110,101 et les lignes20,01,11.
Leurs masses normalisées, fixées uniquement par les six marges, sont
respectivement

    2(1−α−ρS), 2α, 2ρS,
    1−αS, 4−4ρ−αS, 4ρ−4+2αS.

Le choix de ligne20 est propre à l'ordre A<B. CL41 traite l'autre ordre
avec la ligne10 ; ses expressions de masses ne sont pas transférées ici.
Ces six formules sont contrôlées comme identités polynomiales dans la
reconstruction indépendante du présent certificat.

Le domaine fermé nécessaire est celui de p01/A<B bas/s− dans
`experiments/round39/line_domains.json`, phase8. Il impose les contraintes
de tailles, de populations entières positives, les bornes de masses du
support dur, le triangle et les six masses douces non négatives. Le
nouvel audit géométrique reconstruit24 contraintes originales, contrôle
les21 contraintes stockées, énumère exactement14 sommets et vérifie la
couverture par17 simplexes :89 faces de polytope et147 chaînes orientées.
Il ne réutilise pas une assertion de couverture p10 ou p01/A>B.

| Simplexe | Indices globaux des sommets |
|---|---|
| 0 | 0,1,2,3,7 |
| 1 | 0,1,2,7,8 |
| 2 | 0,1,2,8,9 |
| 3 | 0,1,3,4,7 |
| 4 | 0,1,4,7,8 |
| 5 | 0,1,4,8,9 |
| 6 | 0,2,5,12,13 |
| 7 | 0,2,8,9,13 |
| 8 | 0,2,8,12,13 |
| 9 | 0,4,7,8,12 |
| 10 | 0,4,7,10,11 |
| 11 | 0,4,7,10,12 |
| 12 | 0,4,8,9,13 |
| 13 | 0,4,8,12,13 |
| 14 | 0,4,10,11,13 |
| 15 | 0,4,10,12,13 |
| 16 | 0,6,7,10,11 |

Les phases voisines7 et9 sont des sous-supports contenus de la phase8,
comme le contrôle de catalogue le vérifie. Un prix dual réel différent
de p01 est admis tant que le support reste contenu dans ces colonnes.
Aucune réalisation IG d'un point arbitraire de la relaxation n'est supposée.

La borne ST donneν≥k(1−λ), avec k=T/(3q)∈(1/2,1). Puisqueλ<ν,

    ν>k/(1+k)=T/R>1/3.

Le certificat utilise seulement la conséquence1/3<ν<1.

## Projection et équation critique sans inversion

Employer les normalisations gelées

    Mhat=9pqT M, bhat=3pq b, τ=3T(2q−p)>0,
    Mhat(θ,η)=Mhat0+θMt+ηMe.

Le vrai couplage est fixé etθ,η sont ses deux masses libres normalisées.
Définir

    Pν(X,Z)=(X,X−νZ,Z,νX,X),
    K=PνᵀMhat0Pν, d=Pνᵀbhat,
    D=detK, (NX,NZ)=adj(K)d, N=d0NX+d1NZ,
    vnum=Pν(NX,NZ), Rvec=Mhat0 vnum−bhat D.

Les deux formes de variation xy−x²+zu et x(w−x) s'annulent identiquement
sur l'image dePν, doncPνᵀMtPν=PνᵀMePν=0. La stationnarité complète
Mhat(θ,η)v=3T bhat du vrai potentielv=Pν(X,Z) implique

    K(X,Z)=3T d,
    D(X,Z)=3T(NX,NZ),
    vnum=Dv/(3T),
    Rvec+θMt vnum+ηMe vnum=0.

La seule division est par3T>0. PourD=0, l'adjugée imposeNX=NZ=0,
vnum=0 etRvec=0 ; les mêmes relations restent valides.

Les rangées reconstruites satisfont

    (Mt vnum)y=−τNX, (Mt vnum)u=−τNZ,
    (Mt vnum)w=(Me vnum)w=τNX,
    (Me vnum)y=(Me vnum)u=0.

AinsiRy=θτNX, Ru=θτNZ et Rw=−(θ+η)τNX. L'identité d'enveloppe est

    Cν=N′D−ND′=2(NZ Ry−NX Ru).

Elle est contrôlée directement en polynômes ; N etD ont degré au plus4
enν etCν au plus6. Les rangéesy,u donnentCν=0 sans division parD,NX
ouNZ, et sans hypothèse sur leurs signes.

## Masse dure ligne11 et contradiction

La masse dure normalisée estm11=v0−θ−η≥0. Poser

    H=−Rw−v0τNX.

La rangéew donneH=−τNXm11 et donc

    NXH=−τNX²m11≤0.

Cette inégalité est vraie pour tous les signes deNX ainsi queNX=0.
Le certificat continu exact établit sur les dix-sept cartes

    F=(Cν+(3/2)NXH)/T>0, 1/3<ν<1.

À une vraie selle,Cν=0 etNXH≤0 imposeraientF≤0, contradiction. Le
scalaire3/2 est positif ; aucune positivité deNX ouNZ n'est utilisée.
Aucune division par une masse et aucune exclusion deD=0 n'est ajoutée.

## Coefficients, faces et reconstruction indépendante

Aprèsν=1/3+2t/3,0<t<1, le polynômeF a les degrés Bernstein(17,7).
La division parT est polynomiale exacte etT>0 aux vraies tailles ; aucun
facteur t ou1−t n'est retiré. Les813960 coefficients sont non négatifs :
695934 strictement positifs et118026 nuls. Les deux échelles entières
positives de chaque carte sont explicites dans
`experiments/round49_p01_certificate/certificate.json`.

Les527 faces paramétriques non vides sont examinées. Sur chaque carte,
l'unique face nulle maximale est le sommet local0, de coordonnées
(α,ρ,p,q)=(0,1,0,0). Pour0<t<1, toutes les bases Bernstein de l'intervalle
sont positives ; la nullité est donc impossible àp,q>0. Cela établit le
signe strict sur toutes les faces physiques, même lorsque des masses sont
nulles. Les bornesν=1/3 etν=1 ne sont pas revendiquées comme physiques.

Le constructeur est le modèle40 par différences de paires. Chaque carte
est aussi comparée exactement au constructeur root
`experiments/round49_p01/corrected_full.json`. Le checker reconstruit
Mhat,bhat par comptes de catégories45, avec l'événementp01 explicitement
paramétré, puis formePν, l'adjugée, les résidus,H,Cν etF indépendamment.
Il n'importe ni le constructeur40, ni la projection46, ni le constructeur
critique local. Vingt-quatre identités polynomiales contrôlent l'adjugée,
la projection, l'enveloppe, les rangées, la marge dure ligne11 et les six
marges douces p01/A<B.

La conversion directe par additions Pascal diffère de celle du constructeur.
L'inversion vers les puissances et dix-sept évaluations rationnelles
indépendantes des signes vérifient les identités et normalisations.
Vingt-cinq mutations scientifiques sont rejetées. Le même checker rejoue
l'audit géométrique et ses quatre mutations :29 mutations au total.
Voir `verification.json`, `domain_verification.json` et le manifeste.

Une assertion supplémentaire de marges avait initialement repris la
ligne10 deCL41/A>B ; elle a arrêté le contrôle avant toute vérification
de coefficients. Le modèle de comptes employait déjà correctement la
ligne20 de p01/A<B. Cette assertion a été corrigée, et sa source ainsi
que sa trace sont conservées dansfailures/. Aucun PASS n'a été émis
pour la version fautive.

## Sous-supports, complément et limites

La preuve emploie les masses du vrai couplage fixé ; elle couvre donc
les sous-supports contenus et les masses nulles sans fixer le vrai prix
dual àp01. La collision activeλ=ν avec colonnes supplémentaires reste
hors du contrat strictλ<ν. Les autres triangles, signes ou événements
ne sont pas exclus parP01L49 seul.

Le complémentTP39 envoie(a,b,s) sur(l−a,r−b,−s),1000/p01 vers1110/p10,
le triangle bas/s− vers haut/s+ et conserve l'ordreλ<ν. La couverture
signée globale du catalogue reste un audit séparé. Aucune rationalité
centrale générale, réalisation IG arbitraire ou priorité historique
n'est déduite de cette obstruction.
