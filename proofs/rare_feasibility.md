# RF37 — faisabilité universelle de l'équation rare/rare

Statut : preuve analytique avec certificat polynomial rationnel indépendant.
La vérification exacte couvre un domaine continu. Aucune formalisation compilée,
priorité historique ou portée majeure externe n'est établie.

Les conventions opérationnelles sont celles de RESEARCH_QUESTION.md : un même
encodeur et un même transducteur pour toutes les préparations et toutes les
politiques adaptatives, action avant observation, m états persistants avant et
après émission, label initial accessible seulement à l'encodeur, temps externe,
aucune graine persistante gratuite. Cette note concerne l'énergie limite IG à
T=3, k=1, du profil canonique PB A2/S1 ; la construction d'un couplage limite
ne produit pas à elle seule un noyau optimal à q fini.

## 1. Énoncé et réduction arithmétique

Soient l,r,a,b entiers, m=l+r, c=2l−r>0, h=2r−l>0 et s∈{−1,+1}.
Supposer strictement positives les huit populations

    A=(l−a,a,r−b,b), S=(l−a+s,a−s,r−b−s,b+s),

et poser f=(a−s/3)/l, g=(b+s/3)/r, μ1=2f+g≤1, μ2=f+2g≤1.
Soit p=(x,0,z,u,w) la projection rationnelle de RP36.
Alors le rectangle [L1,U1]×[L2,U2] de RP36 est non vide et

    Ry(U1,L2) ≤ 0 ≤ Ry(L1,U2).                              (RF37.1)

Il contient donc un couplage rationnel vérifiant les cinq équations de
stationnarité. Les contrastes x,z,u,w sont ≥1/4 par RP36.

Par échange des types, il suffit de prouver le résultat pour s=+1.
Alors a≥2, b≥1, l≥3, r≥3, et

    f≥f0=5/(3l), g≥g0=4/(3r).

Si l=3, μ1≥10/9>1. Si l=4, c>0 impose r≤7 et
μ1≥5/6+4/21=43/42>1. Si r=3, h>0 impose l≤5 et
μ2≥1/3+8/9=11/9>1. Ainsi l≥5 et r≥4.

## 2. Couverture exacte du domaine continu

On certifie le domaine plus grand l≥5, r≥4, c≥0, h≥0, avec
f≥f0, g≥g0, μ1≤1, μ2≤1. On a f0,g0≤1/3.
Le polygone des fractions est la réunion des deux triangles fermés

    Δ0 : (f0,g0), ((1−g0)/2,g0), (1/3,1/3),
    Δ1 : (f0,g0), (f0,(1−f0)/2), (1/3,1/3).

Pour chaque triangle, écrire (f,g)=(1−u0−v0)V0+u0 V1+v0 V2,
avec u0,v0≥0 et u0+v0≤1. Ces deux triangles décomposent le quadrilatère
obtenu en coupant les deux demi-plans rares par f≥f0 et g≥g0 ; leur
arête commune relie (f0,g0) à (1/3,1/3). La description reste valable
lorsqu'un triangle se réduit à un segment ou que l=r+1=5 donne un point.
Les identifiants `u,v` des fichiers désignent ici u0,v0 et non les contrastes.

Les tailles sont couvertes par trois régions :

| Région | l | r | Paramètres |
|---|---|---|---|
| center | 5+2A+B | 4+A+2B | A,B≥0 |
| right | 5+2N+3T | 4+N | N≥0, 0≤T≤1 |
| left | 5+N | 4+2N+6T | N≥0, 0≤T≤1 |

En effet, dans center, A=(c−6)/3 et B=(h−3)/3.
Si h≤3, right a N=r−4≥0 et T=(3−h)/3∈[0,1].
Si c≤6, left a N=l−5≥0 et T=(6−c)/6∈[0,1].
Les cas restants vérifient c≥6 et h≥3. Enfin c+h=l+r≥9,
donc c<6 et h<3 ne peuvent se produire ensemble.
Cette couverture est une identité analytique ; elle n'emploie aucune grille.

## 3. Non-vacuité du rectangle

Écrire α=f+1/(3l), ρ=g−1/(3r), αS=f−2/(3l), ρS=g+2/(3r), et

    L1=max(0,4α+ρS−1), U1=min(4α,2−2ρ−2αS),
    L2=max(0,4ρ+αS−1), U2=min(4ρ,2−2α−2ρS).

Les populations donnent 0<α,ρ,αS,ρS<1. De μ1+μ2≤2, on déduit
f+g≤2/3. Ainsi ρ+αS≤2/3, et

    α+ρS≤2/3+1/15+1/6=9/10<1.

Pour L1≤U1, les quatre comparaisons entre termes du max et du min
se réduisent à α≥0, ρ+αS≤1, ρS≤1 et

    4α+2αS+2ρ+ρS=3μ1≤3.

Pour L2≤U2, elles se réduisent à ρ≥0, α+ρS≤1, αS≤1 et

    4ρ+2ρS+2α+αS=3μ2≤3.

Les deux intervalles sont donc non vides, y compris sur μ1=1 ou μ2=1.
Les masses des cubes et des lignes de RP36§4 sont alors non négatives et
ont exactement les marges imposées. Certaines masses ou longueurs peuvent
être nulles ; aucune division par ces masses ou longueurs n'est utilisée.

## 4. Résidu exact et numérateurs indépendants

On conserve le D non redimensionné de RP36 :

    K=lf+rg, A0=2m−3K, B0=3lr−m(rf+lg),
    D=3lr A0 B0−2m³ > 0.

La positivité reste vraie sur la fermeture du domaine : K≤m/3,
rf+lg≤m/3, m²≤9lr/2 et lr≥20 donnent
D≥(9/2)m lr(lr−2)>0. La projection est donc définie jusque sur les bords.

Poser Ω=9lr−m² et

    EY=Ω(−αx+ρz+αS u−ρS w)
       −(3m/2)c x(τ−2α)+(3m/2)h z(τ′−2ρ)+3m.

L'identité EY=(9m/2)Ry ne suppose pas la stationnarité en y.
Elle suit de la ligne y de la matrice réduite complète sur les masses
sans cooccurrence :

    (9m/2)Myx=−Ωα−(3m/2)c(τ−2α),
    (9m/2)Myz= Ωρ+(3m/2)h(τ′−2ρ),
    (9m/2)Myu= ΩαS, (9m/2)Myw=−ΩρS, by=−2/3.

Les contractions des cubes et lignes, puis les deux corrections de Schur
U,V de RP36, donnent ces quatre identités. `verify_row_identity()` les
contrôle coefficient par coefficient après multiplication par 9m, sans
substitution d'échantillons. Par conséquent les pentes de Ry sont −cx/3
et +hz/3. Le minimum est au coin (U1,L2), le maximum au coin (L1,U2).

Le checker reconstruit C1,C2 par Cramer dans le système

    A0 C1+2m C2=2(g−f),
    m² C1+3lr B0 C2=3m lr(g−f)(1−f−g).

Son déterminant est D. Pour chaque triangle, poser H=6lr, F=Hf, G=Hg.
Multiplier la première équation par H et la seconde par H² donne un
système polynomial de déterminant H³D. Les numérateurs des quatre
contrastes ont le dénominateur commun 4H³D, ceux de α,ρ,αS,ρS le
dénominateur 3lrH. Le facteur exact qui libère EY de ses dénominateurs est

    2(3lrH)(4H³D)=24lrH⁴D > 0.                            (RF37.2)

Cette normalisation est reconstruite indépendamment du programme root.

## 5. Certificat fini universel des huit coins

Conserver séparément les deux termes de chaque borne :

    U1i∈{4α,2−2ρ−2αS}, L1i∈{0,4α+ρS−1},
    U2j∈{4ρ,2−2α−2ρS}, L2j∈{0,4ρ+αS−1}.

Pour i,j∈{0,1}, le certificat porte sur

    Pmin,ij=−24lrH⁴D·EY(U1i,L2j),
    Pmax,ij=+24lrH⁴D·EY(L1i,U2j).

Tous ces huit polynômes sont non négatifs. Les coins qui réalisent les
min/max sont nécessairement l'un des quatre choix correspondants ; on ne
remplace jamais les min/max par une branche fixée sans justification.

Les deux triangles donnent16 polynômes génériques. Chaque facteur commun
l^a r^b retiré est rétabli exactement par le checker ; il est strictement
positif, et aucun facteur en u0 ou v0 n'est retiré. Après les trois
substitutions de tailles, on obtient48 blocs. Chaque bloc est exprimé en
puissances ordinaires de A,B dans center, ou de N dans right/left, puis en
base de Bernstein de T dans les deux bandes et en base triangulaire de
degré4 dans u0,v0 :

    Buv⁴=4!/[u!v!(4−u−v)!]·u0^u v0^v(1−u0−v0)^(4−u−v).

Chaque fonction de base est non négative sur son domaine, y compris ses
bords. Les84 840 coefficients rationnels enregistrés sont tous≥0,
dont18 378 sont nuls. Le générateur emploie la conversion binomiale directe ;
le vérificateur indépendant emploie l'homogénéisation puis ré-expanse les
coefficients enregistrés en puissances ordinaires. Il vérifie les16 identités
de Cramer/EY et les48 identités de changement de base. Les tables entières,
les zéros et les degrés font partie du certificat ; aucun minimum flottant
ni solveur numérique n'intervient.

De RF37.2 et du signe de ces polynômes, EY(U1,L2)≤0≤EY(L1,U2).
Comme 9m/2>0, ceci prouve RF37.1.

## 6. Miroir et construction rationnelle, cas dégénérés inclus

L'échange des types est

    (l,r,a,b,s,f,g,x,y,z,u,w,τ,τ′)
      ↦ (r,l,b,a,−s,g,f,z,−y,x,w,u,τ′,τ).

Il conserve les populations positives et le domaine rare, échange μ1,μ2
et c,h, et transforme EY en −EY. Une instance s=−1 devient donc une
instance s=+1 déjà couverte ; les extrémités du résidu sont échangées et
opposées. La présence de zéro dans l'intervalle est préservée.

Écrire R−=Ry(U1,L2), R+=Ry(L1,U2). Si R+>R−, poser
θ=−R−/(R+−R−)∈[0,1] et interpoler les deux coins extrêmes :

    τ=(1−θ)U1+θL1, τ′=(1−θ)L2+θU2.

L'affinité donne Ry=0. Si R+=R−, les deux inégalités imposent leur
valeur commune0 ; prendre θ=0. Cette règle inclut le rectangle réduit à
un segment ou un point et les moyennes égales à1. Toutes les données sont
rationnelles et aucun dénominateur potentiellement nul n'est inversé.
Les quatre équations restantes proviennent de RP36. Le point-selle et
l'énergie globale du profil PB suivent de la construction séparée RC37.

## 7. Reproduction et portée

Le lot est `experiments/round37_feasibility/` : `build.py`, `check.py`,
`certificate.json`, `verification.json`, `reproduce.py` et manifeste final.
Le fichier initial de l'agent interrompu est conservé dans `check_inherited.py` ;
son premier contrôle exact est `preliminary_verification.json`.
Les sources root sont archivées avec leurs SHA256. Les contrôles finis root
(384 identités et quatre témoins complets) sont distincts de cette preuve.

Ce théorème ferme la dernière équation dans ce régime avec huit catégories
présentes. Il ne démontre pas la rationalité de tous les paramètres à trois
tours, ne classe pas les noyaux optimaux à q fini et n'établit aucune priorité.
