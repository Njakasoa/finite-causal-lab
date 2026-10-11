# ML47 — obstruction critique et masse du support médian bas/s+

Preuve analytique appuyée sur un certificat rationnel exact ; contrôle
indépendant PASS dans `experiments/round47_critical/check.py`.
Aucune nouveauté historique ni formalisation compilée revendiquée.
Les conventions d'interface T3,k1, d'action avant observation, de
préparations, de quantificateurs et de mémoires restent celles de
RESEARCH_QUESTION.md et TP39.

## Contrat et conclusion

Considérer une vraie selle globale T3,k1 avec l,r,a,b entiers, s=+1,
c=2l−r>0, h=2r−l>0 et les huit populations

    (l−a,a,r−b,b,l−a+1,a−1,r−b−1,b+1)

strictement positives. Le support dur est contenu dans1000/P10 ; le doux
est contenu dans p10/A<B, triangle bas. Les masses nulles et sous-supports
sont admis. Les contrastes vérifient x=w=X>u>z>0 ; poser

    α=a/l, ρ=b/r, p=1/l, q=1/r,
    αS=α−p, ρS=ρ+q, T=p+q, R=p+4q,
    λ=z/X, ν=u/X, 0<λ<ν<1,
    μ1=2α+ρ−2p/3+q/3, v0=3μ1−3.

**ML47.** Aucune telle selle n'existe. Le nouveau certificat exclut
le simplexe1 du domaine bas/s+ de `experiments/round39/line_domains.json`.
MR46 exclut déjà le simplexe0 ; ces deux simplexes couvrent tout le
domaine nécessaire. Aucune réalisation arithmétique IG d'un point de la
relaxation n'est présumée.

Le simplexe1 a les sommets d'indices[0,1,2,4,5], en coordonnées(α,ρ,p,q) :

    V0=(0,1,0,0), V1=(2/15,11/15,1/15,2/15),
    V2=(1/7,5/7,0,0), V4=(2/9,13/18,1/9,1/18),
    V5=(1/3,2/3,0,0).

L'appartenance à ce simplexe suffit, y compris ses faces lorsque les
tailles et rapports restent stricts. La couverture géométrique des
domaines p10/A<B est auditée au tour44. Le support doux contient les
cubes100,110,101 et les lignes10,20,01 ; les marges en fixent les six
masses. Le contrat et ces marges sont contrôlés séparément dans
`experiments/round47/check_contract.py` et `contract_verification.json`.

## Projection par ν et absence de singularité

Employer les normalisations gelées

    Mhat=9pqT M, bhat=3pq b, τ=3T(2q−p)>0,
    Mhat(θ,η)=Mhat0+θMt+ηMe.

À ν fixé, poser

    Pν(X,Z)=(X,X−νZ,Z,νX,X), Z=z,
    K=PνᵀMhat0Pν, d=Pνᵀbhat,
    D=detK, (NX,NZ)=adj(K)d, N=d0NX+d1NZ.

Les formes xy−x²+zu et x(w−x) s'annulent sur toute cette image.
Par conséquent PνᵀMtPν=PνᵀMePν=0, identités polynomiales indépendantes
des masses libres. Les vraies rangées de stationnarité donnent, avant
toute inversion,

    K(X,Z)=3T d,
    D X=3T NX, D Z=3T NZ.

ST.2 et MC impliquent ν≥k(1−λ), k=T/(3q), avec1/2<k<1.
Puisqueλ<ν, on obtient strictementν>k/(1+k)=T/R>1/3. Le premier
certificat donne NZ>0 sur le simplexe1 et1/3<ν<1. CommeZ>0 etT>0,
l'identitéD Z=3T NZ imposeD>0 ; puisD X=3T NX imposeNX>0.
Un candidatD=0 est donc exclu sans hypothèse préalable d'inversibilité,
de positivité définie deΨ ou d'utilisabilité de toutes les colonnes.

## Équation critique issue de la rangée u

Poser vnum=Pν(NX,NZ) et

    Rvec=Mhat0 vnum−bhat D,
    Cν=N′D−ND′,

où les primes désignent la dérivation enν. L'identité d'enveloppe exacte est

    Cν=2(NZ Ry−NX Ru).

Elle peut se déduire de la dérivée de dᵀK⁻¹d surD≠0 puis se prolonger
comme identité polynomiale ; le vérificateur la reconstruit directement
en polynômes, sans division parD. Les termes de degré7 enν s'annulent
exactement : N etD sont quartiques etCν a degré au plus6.

Les rangées y etw et les matrices de variation donnent

    (Mt vnum)y=−τNX, (Mt vnum)u=−τNZ,
    (Mt vnum)w=(Me vnum)w=τNX,
    (Me vnum)y=(Me vnum)u=0,
    θ=Ry/(τNX), η=−(Ry+Rw)/(τNX).

La rangée u imposeRu−θτNZ=0. DoncNX Ru−NZ Ry=0 etCν=0.
Il s'agit d'une conséquence de la stationnarité complète ; aucune
unicité de racine ou propriété du polynôme critique du tour42 n'est
transférée à cette projection.

## Masse11 et correcteur positif

La masse dure normalisée de la ligne11 estm11=v0−θ−η. Ainsi

    H=−Rw−v0τNX, m11=−H/(τNX).

À une vraie selle,m11≥0 etτNX>0, doncH≤0.
Écrire le point paramétrique sous la forme barycentrique
β0V0+β1V1+β2V2+β3V4+β4V5. Les identités exactes sont

    β1=5(2q−p), β3=6(2p−q),
    β2=7(1−α−ρ−q)=7(1−α−ρS),
    T=β1/5+β3/6.

Le multiplicateur retenu est donc un polynôme rationnel global :

    γ=T³β2²=49(p+q)³(1−α−ρS)²≥0.

Le second certificat établit strictement

    Cν+γH>0

sur le simplexe1 pourν∈(T/R,1). À toute vraie stationnarité,
Cν=0,H≤0 etγ≥0 imposeraientCν+γH≤0, contradiction.
Aucune division parγ oum11 n'intervient ; leurs zéros ne créent pas
d'exception sur les faces du domaine.

## Certificats continus et stricte positivité

PourNZ, employerν=1/3+2t/3,0<t<1. Les degrés Bernstein sont(7,3),
soit1320 coefficients :632 positifs et688 nuls.

PourCν+γH, la borne ST nécessaire justifie exactement

    ν=(T+3qt)/R, 0<t<1.

Le polynôme certifié est

    F=(R⁶/T)[Cν(ν(t))+γH(ν(t))].

Le dénominateurR⁶ est compensé exactement, et la division parT est
polynomiale exacte. Ces facteurs sont strictement positifs aux vraies
tailles. Aucun facteur s'annulant en t n'est retiré. Les degrés sont
(23,6), soit122850 coefficients :31137 positifs et91713 nuls.
Le coefficient du correcteur est1 ; aucun choix de solveur flottant
n'intervient.

Dans chacune des deux représentations, l'unique face paramétrique
maximale où tous les coefficients pertinents s'annulent a les indices
locaux[0,2,4], soit les sommetsV0,V2,V5. Elle imposep=q=0.
Les62 faces paramétriques non vides sont examinées. Pour0<t<1,
toutes les bases Bernstein de l'intervalle sont positives. Un point
avec p,q>0 n'appartient pas à la face nulle ; une contribution positive
subsiste donc sur toute face physique du simplexe. Cela prouve les
signes stricts annoncés, y compris sur les faces de marges.
Les bornesν=T/R etν=1 ne sont pas revendiquées comme physiques.

## Vérification, sous-supports et limites

Le constructeur emploie le modèle40 par différences de paires. Le checker
reconstruit Mhat,bhat avec le modèle45 par comptes de catégories et forme
le correcteur global49T³(1−α−ρS)²H avant tout changement de coordonnées.
Il n'importe ni le constructeur critique47, ni la projection inverse46,
ni leur construction de coefficients. La conversion combinatoire directe
est calculée par des additions Pascal exactes ; les identités inverses
vers les puissances et une évaluation rationnelle indépendante vérifient
la normalisation. Vingt mutations scientifiques de signe, domaine,
facteur, coefficient, identité, degré et face sont rejetées.
Voir `experiments/round47_critical/certificate.json` et `verification.json`.
Le contrôle indépendant final a duré29,183s :124170 coefficients,
31769 positifs,92401 nuls,62 faces paramétriques et20 mutations rejetées.
L'audit séparé `experiments/round47/critical_identity_verification.json`
reconstruit aussi17 identités depuis le modèle45.

Les vrais couplages sont fixés dans le raccord à la stationnarité.
L'annulation des formes libres vaut polynomialement surPν ; il n'est
pas nécessaire que le prix dual réel soit exactementp10. Tous les
sous-supports contenus dans les colonnes indiquées sont donc couverts,
même lorsque certaines masses sont nulles. Les collisions activesλ=ν
avec colonnes supplémentaires restent hors du contrat strictλ<ν.
Les autres triangles, signes et régions ne sont pas exclus par ML47 seul.

Le complément TP39 envoie(a,b,s) sur(l−a,r−b,−s),1000/p10 vers1110/p01,
le triangle bas/s+ vers haut/s− et conserve l'ordreλ<ν. La couverture
indépendante root enlève exactement deux cas signés nouveaux : l'événement
phase6 bas/s+ en1000 et son complément haut/s− en1110. Les sous-phases
voisines étaient déjà exclues. Le catalogue passe ainsi de36 à34 cas
signés ouverts, soit17 après complément ; voir
`experiments/round47/coverage_after.json`. Aucune rationalité centrale
générale n'en découle.

Les essais échoués restent conservés : Cν seul, son élévation23→24,
le carré terminal et deux correcteurs sans équilibrage des tailles.
Le passage au correcteurT³β2² est motivé par les ordres d'annulation
exacts7 et4 en tailles deCν/T etH/T. Un coefficient Bernstein négatif
ne localise pas le signe du polynôme à une face et ne prouve aucune selle.
