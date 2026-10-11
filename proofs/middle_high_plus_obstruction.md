# MH48 — obstruction critique du support médian haut/s+

Preuve analytique et certificat rationnel exact distingués. Le contrôle
indépendant reconstruit les comptes de catégories du modèle45 ; il
n'importe ni le constructeur40, ni la projection inverse46.
Aucune nouveauté historique ni formalisation compilée revendiquée.
L'interface T3,k1, les préparations, les quantificateurs, l'action avant
observation et toutes les mémoires sont ceux de RESEARCH_QUESTION.md et TP39.

## Contrat et conclusion

Considérer une vraie selle globale T3,k1 avec l,r,a,b entiers, s=+1,
c=2l−r>0, h=2r−l>0 et les huit populations

    (l−a,a,r−b,b,l−a+1,a−1,r−b−1,b+1)

strictement positives. Le support dur est contenu dans1000/P10 et le
support doux dans p10/A<B, triangle haut. Les masses nulles et les
sous-supports contenus sont admis. Les contrastes satisfont
x=w=X>u>z>0. Poser

    α=a/l, ρ=b/r, p=1/l, q=1/r,
    αS=α−p, ρS=ρ+q, T=p+q, R=p+4q,
    λ=z/X, ν=u/X, 0<λ<ν<1.

**MH48.** Aucune telle selle n'existe sur les simplexes0..6 du domaine
haut/s+ dans `experiments/round39/line_domains.json`. Avec MS46, qui
exclut les simplexes7..17, cela ferme tout le domaine haut/s+ sous ce
contrat. Les sommets sont identifiés par le catalogue gelé :

| Simplexe | Indices globaux des sommets |
|---|---|
| 0 | 0,1,2,3,12 |
| 1 | 0,1,2,9,14 |
| 2 | 0,1,2,12,14 |
| 3 | 0,1,8,9,14 |
| 4 | 0,1,8,11,13 |
| 5 | 0,1,8,13,14 |
| 6 | 0,1,12,13,14 |

La couverture du domaine nécessaire est celle auditée au tour44 ; ce
résultat ne présume aucune réalisation IG d'un point de la relaxation.
Le support doux contient les cubes110,101,011 et les lignes10,20,01 ;
leurs six masses sont fixées par les marges. Le prix dual effectif peut
se déplacer tant que le vrai support reste contenu dans ces colonnes.

ST donne ν≥k(1−λ), avec k=T/(3q) et1/2<k<1. Puisqueλ<ν,

    ν>k/(1+k)=T/R>1/3.

Le certificat emploie seulement la conséquence1/3<ν<1 ; il n'est pas
nécessaire de conserver la borne rationnelleT/R dans le changement de
variables polynomial.

## Projection et équation critique sans division

Les normalisations sont les mêmes qu'aux tours40–47 :

    Mhat=9pqT M, bhat=3pq b, τ=3T(2q−p)>0,
    Mhat(θ,η)=Mhat0+θMt+ηMe.

Le vrai couplage est fixé. Les paramètresθ,η sont ses deux masses libres
normalisées ; aucune optimisation séparée des masses n'intervient dans
les équations suivantes. À ν fixé, définir

    Pν(X,Z)=(X,X−νZ,Z,νX,X),
    K=PνᵀMhat0Pν, d=Pνᵀbhat,
    D=detK, (NX,NZ)=adj(K)d, N=d0NX+d1NZ,
    vnum=Pν(NX,NZ), Rvec=Mhat0 vnum−bhat D.

Les formes xy−x²+zu et x(w−x) s'annulent sur toute cette image.
Les six identités symétriquesPνᵀMtPν=PνᵀMePν=0 sont contrôlées
polynomialement. La stationnarité du vrai potentielv=Pν(X,Z) donne
alors, avant toute inversion,

    K(X,Z)=3T d,
    D(X,Z)=3T(NX,NZ),
    vnum=D v/(3T).

La dernière identité vaut également lorsqueD=0. En multipliant la
stationnarité complète parD/(3T), on obtient dans tous les cas

    Rvec+θMt vnum+ηMe vnum=0.

Les identités des rangéesy etu sont

    (Mt vnum)y=−τNX, (Mt vnum)u=−τNZ,
    (Me vnum)y=(Me vnum)u=0.

Par conséquentRy=θτNX etRu=θτNZ. Sans division parD,NX ouNZ,

    NZ Ry−NX Ru=0.

Le polynôme critique défini par

    Cν=N′D−ND′

satisfait l'identité exacte d'enveloppe

    Cν=2(NZ Ry−NX Ru).

Le checker reconstruit le membre de droite à partir des comptes45 et
contrôle indépendamment la dérivée du membre de gauche. N etD sont
quartiques enν ; le terme de degré7 s'annule exactement etCν a degré≤6.
Ainsi **toute stationnarité physique imposeCν=0**, sans hypothèse de
signe ni d'inversibilité. En particulier,D=0 imposeNX=NZ=0 par
l'adjugée, puisRvec=0 etCν=0. Les candidats singuliers sont donc inclus.

## Signe strict sur les sept cartes

Le facteurT est retiré par division polynomiale exacte, et

    Q=Cν/T

a degrés(17,6) dans les quatre paramètres etν. Aucune autre puissance
de taille, aucun facteur d'intervalle et aucun correcteur de masse n'est
retiré. Employer

    ν=1/3+2t/3, 0<t<1.

Pour chaque simplexe, l'identité entre puissances et base Bernstein est
vérifiée exactement. Les sept représentations deQ couvrent293265
coefficients :223608 positifs et69657 nuls, sans coefficient négatif.
Les seules faces paramétriques maximales oùQ s'annule identiquement
pour0<t<1 sont les faces suivantes, en indices globaux :

| Simplexe | Face nulle maximale |
|---|---|
| 0 | 0,3,12 |
| 1 | 0 |
| 2 | 0,12 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0,12 |

Toutes imposentp=q=0. Elles ne contiennent donc aucun point de tailles
finies positives. Sur toute autre face, un coefficient positif subsiste ;
toutes les bases Bernstein de l'intervalle sont strictement positives
pour0<t<1. Il en résulteQ>0, doncCν>0, sur toutes les faces physiques
des sept simplexes. Cela contreditCν=0 à une stationnarité.

Un contrôle auxiliaire fournit aussiNZ>0 sur les sept mêmes cartes pour
1/3<ν<1 :9240 coefficients de degrés(7,3),6632 positifs et2608 nuls.
Ses faces nulles sont les mêmes. ParDZ=3T NZ etZ>0, il impliquerait
D>0, puisNX>0 parDX=3T NX. Ce contrôle n'est **pas nécessaire** à la
contradiction principale, qui traite déjàD=0 sans division.

## Contrôle indépendant et portée

`experiments/round48_critical/check.py` reconstruitMhat0,bhat depuis les
comptes de catégories45 et vérifie17 identités polynomiales. Il forme
le critique depuis les résidus avant de le comparer àN′D−ND′. Sa
conversion combinatoire directe emploie des additions Pascal, sans
appeler le convertisseur Bernstein du constructeur. L'identité inverse
vers les puissances et14 évaluations rationnelles aux barycentres
contrôlent les normalisations. Les434 faces paramétriques non vides
sont examinées et22 mutations de domaine, signe, carte, intervalle,
facteur, degré, coefficient, identité et face sont rejetées.

Le certificat total contient302505 coefficients :230240 positifs,
72265 nuls. Voir `experiments/round48_critical/certificate.json` et
`verification.json`. La reconstruction indépendante est exacte ; il ne
s'agit ni d'une recherche de profils sur grille ni d'un solveur flottant.

Les sous-supports contenus et les masses nulles restent couverts : les
formes libres s'annulent surPν pour le vrai couplage et les marges sont
conservées. Les collisions activesλ=ν avec colonnes supplémentaires
restent hors du contrat strict. Les autres événements ne sont pas
exclus parMH48 seul. Le complémentTP39 envoie1000/p10/haut/s+ vers
1110/p01/bas/s− et conserveλ<ν ; son comptage dans le catalogue est
un audit de couverture distinct. Aucune rationalité centrale générale
n'est déduite de cette exclusion.

Les diagnostics préalables sont conservés. Cν(1)/T passe aux sept
cartes ;H(1)/T reste mixte et est négatif aux barycentres des cartes4,5,6.
Le premier calcul sur l'intervalle renforcéT/R donne un certificat de
degré23 sur la carte0. Le passage motivé à l'intervalle plus large(1/3,1)
réduit le degré à17 et réussit sur les cartes représentatives0et4, puis
sur les sept cartes. Aucun multiplicateur du tour47 n'est transféré.
