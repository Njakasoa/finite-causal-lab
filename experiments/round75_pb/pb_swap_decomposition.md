# PB75 — sous-gradient physique et identité de permutation

Statut : dérivation analytique contre-relue favorablement par la racine ;
vérification symbolique rationnelle PASS sur47contextes signés.
Aucun nouveau contexte exclu. Aucune formalisation compilée,
priorité historique ou percée majeure externe revendiquée.

## Contrat et obligations conservées

On conserve IG/CP/PB, T=3 : un encodeur et un transducteur communs à toutes
les préparations et politiques adaptatives ; action avant observation ;
label seulement initial ; m états persistants ; horloge externe ; aucune
graine persistante gratuite. m, T, r et une classe CP sont fixés avant la
limite IG. Les transports ci-dessous sont des couplages limites, pas des
noyaux optimaux annoncés à taille finie.

Le présent sous-lot concerne les 47 contextes signés de
`experiments/round74/remaining_after.json`, avec huit populations entières
positives, c=2l−r>0, h=2r−l>0, hard1000 strict, une paire dure utilisable,
et sept colonnes douces tendues pour le même dual. Il conserve les quatorze
masses éventuellement nulles et les matrices énergétiques singulières.
Les contrastes a=z/X et b=u/X restent indépendants.

Les identités de permutation sont plus générales que ce catalogue. Leur
conséquence de signe demande toutes les marges, la stationnarité complète
et toutes les inégalités duales du carré physique. Une stationnarité
angulaire seule, un transport optimal différent ou un sous-support dont
les sept colonnes cessent d'être tendues ne suffisent pas.

## 1. Les charges restent fixes lors de l'échange

Les quatre catégories sont L0,L1,H0,H1. Pour chacun des trois modes,
fixer la même liste de charges

    δ=(−fL,1−fL,−fH,1−fH),
    fL=α−sp/3, fH=ρ+sq/3, p=1/l, q=1/r.

Les populations d'un mode A et du singleton S sont

    nA=(l−a0,a0,r−b0,b0),
    nS=nA+s e, e=(1,−1,−1,1), s∈{−1,1}.

On a δ·e=0 et nA·δ=nS·δ=0. Le total haut centré sur les trois modes est
également nul. Échanger les modes A1 et S permute les lignes de n et les
indices du tenseur catégoriel β. Cela ne modifie ni fL, ni fH, ni δ, ni s,
ni les types des catégories. Chaque couche et chaque pente u_type,j est
conservée. Les sommes par mode, le total haut et les congruences CP le
sont aussi : il s'agit du même multiensemble de populations réordonné.

Cette opération est une comparaison dans le problème variationnel PB.3 ;
elle n'ajoute aucune mémoire ou réorganisation cachée au modèle causal.
L'invariance employée est exactement l'invariance sous permutation des
modes de la preuve locale `proofs/population_balancing_global.md`, §2.

## 2. Primal, dual inférieur et sens de PB

Pour un tenseur β admissible aux marges PB.2, écrire

    Qβ(h)=3 Σ_(t,c) n_(t,c) h_(t,c)^2
           −Σ_e β_e (Σ_t h_(t,e_t))^2,
    Ψ(β,n,h)=2 Σ_(t,c) n_(t,c)δ_c h_(t,c)−Qβ(h).

Les marges totalisées sur les couches donnent exactement

    Qβ(v)=Σ_e β_e Σ_(t<t') (v_(t,e_t)−v_(t',e_t'))^2 ≥ 0.       (1)

Il n'est donc pas nécessaire d'inverser une matrice énergétique, même
singulière. Soit μ_j un dual INFÉRIEUR du carré physique à h :

    r_e(h,μ)=(Σ_t h_(t,e_t))^2−Σ_t μ_(t,e_t),j ≥ 0.

Supposer que β est supporté sur des colonnes tendues pour ce même μ.
Le sous-gradient relatif historique CO31 est alors

    G_(t,c)=2δ_c h_(t,c)−3h_(t,c)^2
             +Σ_j u_type(c),j μ_(t,c),j.                    (2)

Cela vient directement de PB.3 par dualité faible, puis égalité au
point-selle. Le dual SUPÉRIEUR de CO31 pour le coût Q est
λ_(t,c),j=3h_(t,c)^2−μ_(t,c),j ; les pentes somment à 1, ce qui explique
le signe +μ et le terme −3h² de (2).

Si π échange A1 avec S et n'=πn, alors

    Σ nG−Σ n'G=s(D_S−D_A), D_G=e·G_G.                       (3)

La convexité et l'invariance PB donnent Fhat(n')=Fhat(n), tandis que
l'inégalité de sous-gradient donne Σ(n'−n)G≤0. Donc

    s(D_S−D_A)≥0.                                           (4)

Le signe est celui de (4), pas son opposé. δ reste la même liste de
charges dans les deux évaluations.

## 3. Identité exacte, y compris hors stationnarité

Définir les résidus pondérés de stationnarité

    R_(t,c)=n_(t,c)δ_c−3n_(t,c)h_(t,c)
             +Σ_(e:e_t=c) β_e Σ_(t') h_(t',e_t').

Ainsi R=0 est la stationnarité complète de Ψ. Poser
β'=πβ, h'=πh et d_c=h_S,c−h_A,c. Les marges et les égalités duales du
support suffisent à l'identité suivante, sans supposer R=0 :

    s(D_S−D_A)=Qβ'(h'−h)+Σ_e β'_e r_e(h,μ)
                  +2 Σ_c (R_S,c−R_A1,c)d_c.                (5)

Preuve : Ψ(β',n',h')=Ψ(β,n,h) terme à terme, à charges fixes ;
Ψ(β,n,h)=ΣnG par complémentarité ;
Ψ(β',n',h)=Σn'G+Σβ'r. L'expansion quadratique autour de h' donne

    Ψ(β',n',h')−Ψ(β',n',h)
      =Qβ'(h'−h)+2(πR)·(h'−h).

Le dernier produit vaut Σ_c(R_S,c−R_A1,c)d_c, ce qui démontre (5).
L'égalité transporte explicitement le défaut de stationnarité ; aucune
racine angulaire numérique n'est présumée exacte.

À stationnarité complète les deux termes restants de (5) sont non négatifs.
PB n'est donc pas une contrainte indépendante après stationnarité complète,
positivité des masses et validité de tous les coûts réduits. Un signe PB
opposé sur une famille relaxée peut néanmoins fournir un séparateur plus
commode des mêmes conditions nécessaires.

## 4. Version coercive et stricte positivité

Pour une cellule originale (c1,c2,c3), l'échange donne
(h'−h)=(d_c3,0,−d_c1) sur sa cellule permutée. Donc

    3(d_c1²+d_c3²)−(d_c3−d_c1)²
       =d_c1²+d_c3²+(d_c1+d_c3)².

En sommant les deux premiers carrés par les marges, (5) devient exactement

    s(D_S−D_A)=Σ_c(nA,c+nS,c)d_c²
      +Σ_e β_e[(d_c1+d_c3)²+r_(πe)(h,μ)]
      +2Σ_c(R_S,c−R_A1,c)d_c.                              (6)

Ainsi, à stationnarité complète,

    s(D_S−D_A)≥Σ_c(nA,c+nS,c)d_c².                          (7)

Dans la jauge physique, d_L1−d_L0=X(b−1). Pour 0<b<1 et X>0, au moins
l'une de ces deux différences est non nulle. Les huit populations positives
donnent donc une borne STRICTE. Plus précisément, avec
W0=2l−2a0+s>0 et W1=2a0−s>0,

    s(D_S−D_A)≥[W0 W1/(2l)] X²(1−b)²>0.                  (8)

Les masses nulles ne gênent pas : les marges totalisées restent positives.
Cette stricte positivité ne fournit aucune exclusion nouvelle du catalogue.
Elle explique aussi pourquoi une inégalité PB stricte est compatible avec
les deux égalités de contrastes d'un optimum déjà connu de CO31 : même
lorsque b=1 et t=a, le décalage intergroupe peut rendre d non nul.

## 5. Restauration de la jauge et numérateur physique

Le représentant raw (0,1,η,η+a;0,b,0,t) sert aux différences de transports.
Il n'est généralement pas un potentiel stationnaire physique. Poser

    dA=(lα+rη+rρa)/(l+r), dS=(lαS b+rρS t)/(l+r),
    τ=(2η+2ρa+ρS t−2dA−dS)/(3l),
    αS=α−sp, ρS=ρ+sq.

Les potentiels physiques normalisés sont

    A=(−dA+τr,1−dA+τr,η−dA−τl,η+a−dA−τl),
    S=(−dS+τr,b−dS+τr,−dS−τl,t−dS−τl).

Les deux moyennes modales sont nulles et le contraste commun de types
z_type=(−r en bas,l en haut) est orthogonal. Ces conditions sont des
conditions physiques de projection ; un recentrage modal arbitraire n'est
pas une invariance universelle plate du primal PB.3.

Pour les prix du carré, les sommes de couche se décalent de
γ1=−2dA−dS+τ(2r−l) et γ2=−2dA−dS−τ(2l−r). Le dual doit être transformé
par le même décalage : ajouter 2γ_j fois les coefficients de la forme raw
et γ_j² au prix constant. Cela préserve TOUS les coûts réduits de chaque
couche, pas seulement ceux du support.

En utilisant les potentiels et prix physiques dans (2),

    D_S−D_A=2XP+X²Rphys,
    P=(1−fL)(1−b)−η+(1−fH)(t−a).

Les six prix orbitaux ont bien un représentant en huit prix catégoriels.
Pour la couche dure, choisir les bases AL0=AH0=0, SL0=λ1,0 et SH0=λ1,1,
puis les incréments (AL,AH,SL,SH)=(λ1,2,λ1,3,λ1,5,λ1,4).
Pour la couche douce, choisir AL0=AH0=0, SL0=λ2,1 et SH0=λ2,0,
puis (AL,AH,SL,SH)=(λ2,2,λ2,5,λ2,4,λ2,3).
Leur somme sur chaque cellule est exactement col·λ ; les deux libertés
restantes des bases n'affectent pas D_G=e·G_G. Les indices sont à base zéro.

La partie linéaire P est invariante sous cette projection, mais la partie
quadratique ne l'est pas. La correction préparée au jalon74 est exacte :

    Rphys−Rraw=2(dA−dS)(1−a−2t+2b)
      +(4τ(l+r)²/3)[−(1−b)/l+(t−a)/r].                    (9)

Le checker reconstruit les deux duals, sans importer le checker74, puis
vérifie cette identité comme un polynôme rationnel en six variables.
Il ne part jamais d'un sous-gradient brut annoncé physique.

## 6. Identité polynomiale dans la reconstruction MX72

Poser S0=p+q, L0=3qS0, HA=L0*Aphys et HS=L0*Sphys, sans facteur X.
Écrire N_A=pq*nA et N_S=pq*nS. Soient A,B,Ga,Gb,Nh,Ns et les quatorze
numérateurs Nm_h,Nm_s ceux de la reconstruction complète, avec

    X=3S0 B/A,
    h_e=Nm_h,e/[3S0(2q−p)B],
    v_e=Nm_s,e/[3aS0(2p−q)B].

B>0 puis A>0 au candidat stationnaire ; a,p,q,S0,L0>0. Aucune division par
un déterminant n'est utilisée. Soit Rnum*=3pq L0² Rphys et

    NPB=s[2pq L0² P A+S0 B Rnum*].

Alors le signe de NPB est celui de s(D_S−D_A), puisque

    s(D_S−D_A)=[3S0 B/(pq L0² A²)] NPB.                  (10)

Pour d*=HS−HA, définir Qe* comme la moyenne orbitale de
(d*_c1)²+(d*_c3)²+(d*_c1+d*_c3)² et re* comme le coût réduit physique,
multiplié par L0², de la cellule permutée. Le calcul symbolique donne

    3a NPB=Σ_h a Nm_h,e (Qe*+re*)
              +Σ_s Nm_s,e (Qe*+re*)+Def,
    Def=(aL0²/2)[(ab−t)Ga+(b²+b−2)Gb].                    (11)

La version coercive est

    3a[NPB−3S0 BΣ_c(N_A,c+N_S,c)(d*_c)²]
       =Σ_h a Nm_h,e[(d*_c1+d*_c3)²+re*]
        +Σ_s Nm_s,e[(d*_c1+d*_c3)²+re*]+Def.              (12)

Les moyennes orbitales comprennent les deux positions des modes A et,
sur la ligne n=1, les deux positions des marques. Tous leurs poids valent
1 ou 1/2. La correspondance de permutation est reconstruite cellule par
cellule dans le checker, sans supprimer de face nulle.

Le checker vérifie également les HUIT résidus catégoriels directs. Après
multiplication par 3a pq L0 A, ils sont exactement

    RA=( aL0(aGa+bGb)/4, −aL0(aGa+bGb)/4,
          −aL0 Ga/4, aL0 Ga/4 ),
    RS=( −aL0 Gb/2, aL0 Gb/2, 0, 0 ).                    (13)

Ainsi Ga=Gb=0 dans cette reconstruction implique bien la stationnarité
complète des huit catégories ; les masses reconstruites restent toutes
requises. Le terme Def de (11) est exactement
2Σ_c(RS,c−RA,c)d*_c. Ce n'est pas une substitution des seuls contrastes
à un sous-gradient global.

## 7. Diagonales, branches doubles, singularités et suite

L'identité générale (5) ne dépend d'aucun circuit ; elle reste valable sur
a=b et en présence d'une colonne additionnelle si toutes ses masses et
marges sont incluses. Pour les 47 contextes, le raccord historique MX72
et DL65 doit rester explicite : lorsqu'une huitième ligne devient tendue,
il faut utiliser la branche double complète déjà exclue sous son propre
contrat. Le checker75 ne supprime aucune masse additionnelle et ne prouve
pas à nouveau DL65. Aucun argument d'inversion ne retire une singularité.

Cette réduction s'applique aussi en principe aux supports independent_5
et independent_6 : PB ne crée pas une contrainte indépendante une fois un
point-selle complet établi. L'unicité rationnelle des masses DOUCES, lorsque
les colonnes douces sont indépendantes et les marges rationnelles, ne
force pas la rationalité du potentiel. La paire dure conserve un paramètre
de masse θ et un circuit quadratique ; le système prend la forme

    (M0+θΔM)v=b, v'ΔM v=0,

avec matrices rationnelles pour un profil rationnel. Ce système polynomial
peut demander une analyse algébrique ; aucun inverse, valeur rationnelle
ou exclusion des 158 supports n'est déduit ici. L'identité générale permet
seulement de ne pas traiter PB comme une nouvelle équation indépendante.
La classification exacte de ces supports reste un travail distinct.

Reproduction complète, un seul processus Python standard, plafond540s :

    python3 -B -m experiments.round75_pb.check_swap_decomposition --output /tmp/pb75

`--output` accepte un fichier ou un dossier ; toutes les écritures de ce
checker suivent ce chemin. Aucun constructeur72 ou checker74 n'est importé.
Seul le conteneur historique Poly62 fournit l'arithmétique polynomiale.
Le pilote48 vérifie deux signes ; le contrôle complet vérifie47contextes
en450.29784511899925s. Le compagnon primaire vérifie directement les8prix
catégoriels et les28orbites sur47contextes, soit1316représentations,
en8.718863036978291s. Le pilote de sortie dossier redirigée vérifie une
tranche0:1 en7.886191115976544s.

Interface de reproduction bornée, avec comparaison exacte des records au
contrôle canonique complet :

    python3 -B -m experiments.round75_pb.check_swap_slice --start 0 --stop 24 --output /tmp/pb75_first.json
    python3 -B -m experiments.round75_pb.check_swap_slice --start 24 --stop 47 --output /tmp/pb75_second.json
    python3 -B -m experiments.round75_pb.check_primary_subgradient --output /tmp/pb75_primary.json

La racine peut vérifier la disjonction et la couverture des deux listes ;
l'interface offre aussi `--merge FIRST SECOND --output FILE`, qui exige
24+23records, l'égalité exacte au catalogue47 et les empreintes concordantes.
Les deux moitiés complètes ne sont pas relancées dans ce sous-lot : elles
seront réellement exécutées par la validation globale75.
Le code mathématique principal reste inchangé depuis son exécution complète.
Les commandes, empreintes et échec initial de type Fraction sont conservés
séparément dans ce dossier. Les égalités symboliques sont exactes ; le
signe suit de la preuve analytique et de ses hypothèses physiques.
