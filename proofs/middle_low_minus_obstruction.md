# ML49 — obstruction du support médian bas/s− par la masse au carré

Preuve analytique et certificat rationnel exact distingués. Le checker
reconstruit la matrice par les comptes de catégories45 et les coefficients
par additions Pascal ; il n'importe ni le constructeur40, ni la projection
inverse46. Aucune nouveauté historique ni formalisation compilée revendiquée.
L'interface T3,k1, les préparations, les quantificateurs, l'action avant
observation et toutes les mémoires sont ceux de RESEARCH_QUESTION.md et TP39.
Aucun registre de préparation, transcript ou aléa persistant gratuit n'est
ajouté par cette réduction algébrique du problème déjà fixé.

## Contrat et conclusion

Considérer une vraie selle globale T3,k1 avec l,r,a,b entiers, s=−1,
c=2l−r>0, h=2r−l>0 et les huit populations

    (l−a,a,r−b,b,l−a−1,a+1,r−b+1,b−1)

strictement positives. Le support dur est contenu dans1000/P10 et le
support doux dans p10/A<B, triangle bas. Les masses nulles et les
sous-supports contenus sont admis. Les contrastes vérifient x=w=X>u>z>0.
Poser

    α=a/l, ρ=b/r, p=1/l, q=1/r,
    αS=α+p, ρS=ρ−q, T=p+q, R=p+4q,
    λ=z/X, ν=u/X, 0<λ<ν<1,
    μ1=2α+ρ+2p/3−q/3, v0=3μ1−3.

**ML49.** Aucune telle selle n'existe sur les treize simplexes ci-dessous
du domaine bas/s− de `experiments/round39/line_domains.json`. MS46 exclut
les dix-sept autres ; cela ferme tout ce domaine sous le contrat indiqué.

| Simplexe | Indices globaux des sommets |
|---|---|
| 0 | 0,1,2,3,18 |
| 1 | 0,1,2,6,17 |
| 2 | 0,1,2,17,18 |
| 3 | 0,1,3,5,14 |
| 4 | 0,1,3,14,18 |
| 9 | 0,1,11,14,18 |
| 10 | 0,1,11,17,18 |
| 11 | 0,3,5,8,13 |
| 12 | 0,3,5,13,14 |
| 13 | 0,3,8,10,16 |
| 14 | 0,3,8,13,16 |
| 15 | 0,3,13,14,18 |
| 16 | 0,3,13,16,18 |

La couverture géométrique est celle auditée au tour44. Le support doux
contient les cubes100,110,101 et les lignes10,20,01 ; ses six masses sont
fixées par les marges. Le prix dual effectif peut se déplacer tant que le
vrai support reste contenu dans ces colonnes. Aucune réalisation IG d'un
point arbitraire de la relaxation n'est supposée.

La borne ST donne ν≥k(1−λ), avec k=T/(3q) et1/2<k<1. Puisqueλ<ν,

    ν>k/(1+k)=T/R>1/3.

Le certificat utilise seulement la conséquence1/3<ν<1.

## Identités de stationnarité sans division

Employer les normalisations gelées

    Mhat=9pqT M, bhat=3pq b, τ=3T(2q−p)>0,
    Mhat(θ,η)=Mhat0+θMt+ηMe.

Les paramètres θ,η sont les masses libres normalisées du vrai couplage,
fixé dans les équations de stationnarité. À ν fixé, définir

    Pν(X,Z)=(X,X−νZ,Z,νX,X),
    K=PνᵀMhat0Pν, d=Pνᵀbhat,
    D=detK, (NX,NZ)=adj(K)d, N=d0NX+d1NZ,
    vnum=Pν(NX,NZ), Rvec=Mhat0 vnum−bhat D.

Les formes xy−x²+zu et x(w−x) s'annulent sur toute cette image ; les
identités PνᵀMtPν=PνᵀMePν=0 sont polynomiales. La stationnarité complète
du vrai potentiel v=Pν(X,Z) donne, avant toute inversion,

    K(X,Z)=3T d,
    D(X,Z)=3T(NX,NZ),
    vnum=D v/(3T).

La division par3T est autorisée puisqueT>0. Aucune division parD,NX ouNZ
n'intervient. Multiplier la stationnarité complète parD/(3T) donne

    Rvec+θMt vnum+ηMe vnum=0.

Ces relations sont valides pourD=0 également ; l'adjugée impose alors
NX=NZ=0 etRvec=0. Les identités de rangées sont

    (Mt vnum)y=−τNX, (Mt vnum)u=−τNZ,
    (Mt vnum)w=(Me vnum)w=τNX,
    (Me vnum)y=(Me vnum)u=0.

Elles imposent Ry=θτNX, Ru=θτNZ et Rw=−(θ+η)τNX. En posant

    Cν=N′D−ND′=2(NZ Ry−NX Ru),

on obtient Cν=0 sans hypothèse de signe ou d'inversibilité. L'identité
d'enveloppe est reconstruite directement en polynômes ; N etD sont de
degré au plus4 enν etCν de degré au plus6.

## Correcteur de masse au carré

La masse dure normalisée de la ligne11 est m11=v0−θ−η≥0. Définir

    H=−Rw−v0τNX.

La rangée w donne directement, sans inversion,

    H=−τNX m11,
    NXH=−τNX²m11≤0.

Cette seconde inégalité reste vraie pour NX de signe quelconque et pour
NX=0. Elle ne requiert ni certificat NZ>0, ni contrôle préalable deD.
Le certificat exact établit sur les treize simplexes, pour1/3<ν<1,

    F=(Cν+(13/8)NXH)/T>0.

À toute vraie selle, Cν=0 et NXH≤0 imposeraient F≤0 : contradiction.
Le scalaire13/8 est strictement positif ; NX lui-même n'est jamais déclaré
positif. Les zéros de m11 ouNX ne créent pas d'exception.

Le choix du scalaire est motivé par des inégalités exactes de coefficients.
La carte0 admetκ∈[8/5,83/48] dans(Cν+κNXH)/T. Le premier choix5/3
échouait seulement sur les cartes1,2,10, au terminalν=1. Leurs bornes
supérieures sont24851/15200 ;13/8 appartient à l'intersection pertinente.
L'extension continue aux treize cartes vérifie ensuite ce choix commun.
Aucune valeur47 du correcteur linéaire enH n'est transférée.

## Certificat continu et faces

Écrireν=1/3+2t/3,0<t<1. La division parT est polynomiale exacte ; aucun
facteur t ou1−t n'est retiré. Le polynômeF a les degrés Bernstein(17,7),
soit47880 coefficients par carte et622440 au total :503915 strictement
positifs,118525 nuls, aucun négatif. Ces coefficients sont des entiers
obtenus après deux dénominateurs communs strictement positifs, explicités
dans `experiments/round49_critical/certificate.json`.

Les403 faces paramétriques non vides sont examinées. Sur la carte1, la
face nulle maximale est locale[0,2,3] ; sur les cartes0 et2, elle est
[0,2] ; sur les dix autres, elle est[0]. Toutes imposentp=q=0. Pour0<t<1,
les bases Bernstein de l'intervalle sont strictement positives. Un point
physique avecp,q>0 échappe donc à toute face nulle : une contribution
strictement positive subsiste sur chaque face physique du domaine.
Les bornesν=1/3 etν=1 ne sont pas revendiquées comme physiques.

## Contrôle indépendant, échecs et portée

`experiments/round49_critical/check_certificate.py` reconstruit Mhat,bhat,
τ, les deux variations et l'expression de la marge ligne11 depuis les
comptes45. Il formeH etCν puis(Cν+13NXH/8)/T avant tout changement de
coordonnées. Il contrôle les identités d'adjugée, de projection, de
rangées et d'enveloppe ainsi que la marge ligne11, sans importer le
constructeur critique49, les différences de paires40 ou la projection46.

La conversion directe par additions Pascal diffère du convertisseur du
constructeur. L'inversion vers les puissances et treize évaluations
rationnelles indépendantes des signes vérifient l'identité et les
échelles. Vingt-cinq mutations scientifiques du signe, domaine,
correcteur, normalisation, coefficient, degré, identité et face sont
rejetées. Le rapport indépendant est `verification.json` ; le manifeste
fige les sources, certificats, échecs et dépendances mathématiques.

Le critique pur n'est pas universellement positif dans la relaxation :
un point rationnel conservé dans `terminal_analysis.json` donne Cν<0,
maisλ=NZ/NX>1 et n'est pas admissible. Le premier correcteur T³δ²H échoue
par incompatibilité exacte de bornes surκ. Une erreur initiale retirait
ses puissancesT supplémentaires ; son fichier et son rapport sont
conservés séparément, et les bornes corrigées sont seules utilisées.
Le correcteur d'ordre D(NZ−νNX) échoue également dans la représentation
essayée. Ces échecs ne sont jamais présentés comme des impossibilités
physiques, ni comme des réalisations IG.

Les masses nulles et sous-supports contenus restent couverts : aucune
positivité stricte des masses libres n'a été ajoutée. Les collisions
activesλ=ν avec colonnes supplémentaires sont hors du contrat strictλ<ν.
Les autres supports, triangles et signes ne sont pas exclus parML49 seul.
Le complément TP39 envoie(a,b,s) sur(l−a,r−b,−s),1000/p10 vers1110/p01,
le triangle bas/s− vers haut/s+ et conserveλ<ν. L'audit de couverture et
le nombre de cas signés nouveaux relèvent du catalogue global séparé.
Aucune rationalité centrale générale ni priorité historique n'en découle.
