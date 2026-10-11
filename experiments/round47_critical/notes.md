# Tour47 — équation critique de la projection par ν

Base `1b70e67`, lots jusqu'à46 gelés. Propriété de ce dossier et de
`proofs/middle_low_plus_obstruction.md`. Python standard et `Fraction`,
un seul calcul à la fois, alarmes au plus540s. Aucun sous-agent nouveau.

Contrat : T3,k1, huit populations entières positives, c=2l−r>0,h=2r−l>0,
dur contenu dans1000/P10, doux contenu dans p10/A<B, triangle bas,s=+1,
x=w=X>u>z>0. Cible exclusive : simplex1 [0,1,2,4,5] du domaine39
bas/s+ ; MR46 exclut déjà simplex0. Les conventions d'interface, de
préparations, de quantificateurs et de mémoires restent celles de RQ/TP39.
Aucune réalisation IG des points de la relaxation n'est supposée.

## Plan défini avant le calcul

À ν=u/X fixé, Pν(X,Z)=(X,X−νZ,Z,νX,X), Z=z. Les formes libres s'annulent,
donc K=PνᵀMhat0Pν et d=Pνᵀbhat sont indépendants de θ,η. Poser

    D=detK, (NX,NZ)=adj(K)d, N=d0NX+d1NZ,
    R=Mhat0 Pν(NX,NZ)−bhat D, Cν=N′D−ND′.

L'identité d'enveloppe attendue est

    Cν=2(NZ Ry−NX Ru).

Elle est construite puis vérifiée polynomialement. Une vraie stationnarité
donne θ=Ry/(τNX), puis Ru−θτNZ=0, et impose Cν=0. Avant cette division,
les identités DX=3(p+q)NX,DZ=3(p+q)NZ permettent de déduire D>0,NX>0
lorsque NZ>0 etZ>0. Les masses nulles et singularités sont traitées ainsi.

Domaine nécessaire : ST+MC etλ<ν donnentν>(p+q)/(p+4q). Poser
ν=[p+q+3q t]/(p+4q),0<t<1. Premier calcul : identité d'enveloppe et
un seul examen Bernstein de Cν sur ce simplex, avec facteurs strictement
positifs identifiés. Si son signe reste mixte, chercher une implication
conditionnelle à Cν=0 utilisant J=νNX−NZ>0 ou une masse, sans répéter
les signes bruts46 ni les quatre comparateurs énergétiques déjà échoués.
Une représentation Bernstein mixte ne prouve aucune selle.

## Échecs conservés et changement motivé

`critical_inspection.json` : degré paramétrique23, degré en t6 ; un seul
coefficient négatif parmi122850, terminal en t et sur la face partagée
[0,1,2,4]. L'élévation exacte23→24 conserve ce négatif (fois6), sans
conclusion sur le signe du polynôme. La restriction terminale native
Cν(1)/(p+q), degré17, conserve un seul négatif. L'essai d'absorption par
un carré échoue : le voisin requis(5,5,6,1,0) est nul ; aucune paire
symétrique de monômes positifs ne couvre le négatif.

Au point barycentrique(5,12,5,1,0)/23, Cν(1)>0, mais λ>ν et la masse11
reconstruite est négative. Il ne fournit donc aucune selle physique.

Deux premiers correcteurs terminaux échouent avec une borne supérieure
κ=0. Les composantes homogènes expliquent l'échec : Cν/T s'annule à
l'ordre7 en tailles p,q, H/T à l'ordre4. Cela motive le correcteur

    γ=T³ β2²=49(p+q)³(1−α−ρ−q)², H=−Rw−(3μ1−3)τNX.

En effet, sur le simplexe1, β1=5(2q−p), β3=6(2p−q),
β2=7(1−α−ρ−q). Tous ces facteurs sont rationnels et γ≥0.
Le terminal Cν(1)+κγH(1) a des coefficients non négatifs pour
9/49≤κ≤4341384/1020425, donc pourκ=1. L'examen sur toutt∈[0,1]
est distinct ; aucun transfert du signe terminal n'est supposé.

Le diagnostic J doit être lu avec son ordre natif exact2, affiché dans
`balanced_terminal.json`, et non avec l'ordre3 de sa composante locale
sur la face. L'essai T⁴β2⁴J ne corrige donc pas complètement les ordres
de tailles et reste un échec archivé. Aucune conclusion ne l'utilise.

## Résultat final

La combinaison Cν+γH est strictement positive sur tout le domaine
nécessaire du simplexe1. Le certificat inclut NZ>0, qui impose D>0 et
NX>0 à tout candidat stationnaire avant l'emploi du signe de H.
Le contrôle indépendant par comptes de catégories45 et conversion Pascal
est PASS en29,183s :124170 coefficients,31769 positifs,92401 nuls,
62 faces et20 mutations. ML47 complète MR46 et ferme bas/s+ ; le parent
audite le complément et le bilan exact de deux nouveaux cas signés.
