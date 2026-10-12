# R79 — réduction conditionnelle des quatre circuits doux à un pinceau de dimension4

Statut : preuve analytique contre-lue favorablement, contrôle rationnel exact
distinct PASS dans `verify.py` ; avis dans `experiments/round79_degree_review/review.md`.
Aucun résultat global, existence
nouvelle de selle, optimum causal nouveau, priorité historique ou
formalisation compilée n’est annoncé. Aucun artefact78 gelé n’est modifié.

## 1. Interface, profils et quantificateurs

Conserver IG/CP/PB : un encodeur et un transducteur communs à toutes les
préparations et politiques adaptatives, action avant observation, label
accessible seulement initialement, m états persistants, horloge externe,
aucune graine persistante extérieure gratuite. Fixer m,T=3,r et la classeCP
avant la limite. Les objets ci-dessous sont des potentiels et transports
limites invariants A2/S1 ; aucun noyau optimal à taille finie n’est produit.

Fixer UN profil canoniqueCP, et non une famille continue de profils :

\[
n_A=(l-a_0,a_0,r-b_0,b_0),\qquad
n_S=(l-a_0+s,a_0-s,r-b_0-s,b_0+s),\quad s=\pm1,
\]

avec les huit populations entières positives et c=2l−r>0, h=2r−l>0.
L’hypothèseCP est celle du laboratoire ; sa condition de congruence SG77.2
sert à la PD, sans être déclarée suffisante àCP. Tous les coefficients du
profil, des marges et des charges sont rationnels.

Les coordonnées brutes, dans l’ordre p=(x,y,z,u,w), sont
A=(0,x,y,y+z), S=(0,u,0,w). Supposer hard1000 strict,
x>max(z,u)>0 et w>0, exactement une paire dure et l’un des SIX motifs
SP51. Son support déclaré contient les quatre cubes100,010,001,011,
les lignes(εh,Lh),(εh+1,Lh) et le singleton de l’autre ligne. Supposer le
transport doux supporté dans la carte SC51[113], [161], [164] ou [165].
Chaque couche a sept cellules déclarées. Les quatorze égalités de coûts
du même dual sont conservées, y compris sur les cellules à masse nulle.
L’inclusion du transport et l’exposition de ces supports sont deux
hypothèses distinctes. Le présent théorème ne les obtient pas à partir
du seul indice d’une carte.

**Proposition conditionnelle.** Si une selle complète satisfaisant ce
contrat existe à ce profil fixé, ses contrastes, son potentiel physique,
ses quatorze masses et son énergie appartiennent à un même corps réel
K de degré au plus6 surQ. Ses deux duals complets peuvent être choisis
dans K. Les prix ne sont pas annoncés entiers au sens arithmétique.
Une projection marginale réduite à un singleton donne K=Q. Sur un
intervalle marginal non réduit, il existe au plus une valeur admissible
du paramètre dur satisfaisant les deux circuits et la stationnarité.

Cette proposition porte uniquement sur ces quatre supports et les
profils/branches déclarés. Elle n’établit aucune borne globale sur tous
les motifs, aucune réalisationCP nouvelle, ni l’optimalité d’une racine
du polynôme séculaire. Pour113+, l’existence D6 ancienne reste une
dépendance séparée du tour52, raccordée au catalogue au tour78.

## 2. Les quatre identités exactes de coût

Les cellules et les six marges sont celles de SC51/IC76. En couche douce,

\[
C^s_{ijk}=(y+jx+iz+kw)^2,\qquad L^s_{nL}=(2y+nz+Lu)^2.
\]

Les quatre supports ont rang de marges6 et noyau1. Dans leur ordreSC51,
le générateur est dS=(1,0,0,−1,−1,0,1). Il est orienté pour donner
+1 à la ligne supérieure de la paire et −1 à sa ligne inférieure :

| Carte | Variation de coûts | Identité | Forme ℓ=nᵀp |
|---|---|---|---|
|113|C000+L10−C100−L00|2zy|y|
|161|C011+L21−C111−L11|2z(y−x+z+u−w)|Y=y−x+z+u−w|
|164|C001+L10−C101−L00|2z(y−w)|y−w|
|165|C001+L10−C101−L00|2z(y−w)|y−w|

Ces identités se développent coefficient par coefficient. Les normales
sont n113=(0,1,0,0,0), n161=(−1,1,1,1,−1), et
n164=n165=(0,1,0,0,−1). Comme z>0, le circuit doux tendu impose
EXACTEMENT ℓ=0. Pour164/165, y=w ne force ni H0 ni H1 : H1
nécessiterait encore x=z+u. Aucune étape ci-dessous n’ajoute cet alignement.

L’égalité des coûts reste nécessaire lorsque les quatre coefficients
non nuls du circuit concernent des cellules dont certaines masses sont
nulles : elle provient du dual tendu sur les sept cellules déclarées.

Pour le support dur, orienter dH=(1,−1,−1,1,1,−1,0), avec ancre cube011.
Les coûts bruts Cᵸijk=(y+ix+jz+ku)², LᵸnL=(nx+Lw)² donnent

\[
\sum_e d_{H,e}C^h_e=2q_h(p),\qquad
q_h=xy+zu-\varepsilon_hx^2-L_hxw.
\]

Le septième coefficient nul conserve l’égalité du singleton déclaré.
Cette identité et le rang6 valent pour les six vrais motifsSP51.

## 3. Marges rationnelles et polytope fermé, sans retrait des bords

Dans chaque couche, les six colonnes indépendantes donnent une solution
particulière rationnelle à profil rationnel. Le seul noyau est le circuit
ci-dessus. Après normalisation des masses de couche par
κh=c/3>0 et κs=h/3>0, écrire

\[
\mu_h=\mu_h^0+\theta d_H,\qquad
\mu_s=\mu_s^0+\tau d_S.
\]

Choisir les solutions particulières nulles aux ancres cube011 et ligne
supérieure de la paire douce. Alors θ et τ sont ces masses normalisées.
Les cibles des six marges sont

\[
b_h=(2,1,4\alpha,2\rho,\rho_S,2\alpha_S),\qquad
b_s=(2,1,2\alpha,2\rho_S,\alpha_S,4\rho),
\]

où α=a0/l, ρ=b0/r, αS=(a0−s)/l, ρS=(b0+s)/r. Les conventions de
colonnes sont données dans `verify.py` et contrôlées depuis les huit
incidences catégorielles ; la somme des masses normalisées vaut3.

La non-négativité des quatorze masses définit un polytope rationnel
compact P⊂R², éventuellement vide. Avec ces coordonnées séparées,
P=Ih×Is, où chaque intervalle est l’intersection des inégalités
μ0+d t≥0. Les bornes sont les maxima/minima d’un ensemble fini de
rationnels ; les cellules avec d=0 sont contrôlées séparément. La
projection I={θ:∃τ,(θ,τ)∈P} est donc vide, un singleton rationnel, ou
un intervalle rationnel fermé. Cet argument resterait vrai après un
changement affine rationnel mêlant les deux paramètres.

On ne remplace pas P par son intérieur. En particulier, une masse
nulle à une extrémité, ou forcée nulle sur tout P, ne retire aucune
égalité de coût déclarée. Si P est vide, la proposition conditionnelle
n’a pas de selle à laquelle s’appliquer.

## 4. Passage des coûts bruts à l’énergie physique

SG77.12–13c définit un isomorphisme rationnel Pphys:R5→H5⊂R8 : centrer
chaque mode, puis retirer le contraste commun de types dans la métrique
W=diag(2nA,nS). Pour une couche fixée, chaque cellule contient2A et1S
et le même nombre de catégories hautes. La projection modifie donc sa
somme brute par une même forme linéaire tj(p), indépendante de la cellule.
Une variation de marges d satisfait Σd=0 et Σd c=0, d’où

\[
\sum_e d_e(s_e+t_j)^2=\sum_e d_es_e^2.
\]

L’énergie primaire est Σβe[3Σi∈e hi²−(Σi∈e hi)²]. Le premier terme
est constant sous une variation de marges. Ainsi, si EH et ES sont les
matrices symétriques des variations de COÛT 2qh et 2zℓ,

\[
M(\theta,\tau)=M_0+\theta D_h+\tau D_s,\quad
D_h=-\kappa_hE_H,\quad D_s=-\kappa_sE_S.
\]

Les facteurs κh,κs ne doivent pas être oubliés. Cette formule est
vérifiée depuis les matrices brutes8. Les variations brutes annulent
les deux constantes de modes et l’indicatrice haute : la compression
par la projection physique conserve exactement ces variations.

La charge b=PphysᵀWδ est rationnelle et indépendante de θ,τ. Les cinq
équations M p=b sont équivalentes aux HUIT équations catégorielles
Qβ Pphys(p)=Wδ, par SG77.13c. Il ne s’agit pas d’un inverse de la matrice
brute8, qui possède un noyau constant. Pour tout (θ,τ)∈P, SG77 rend M
définie positive, y compris aux bords de masses et aux singletons.

## 5. Compression4 et paramètre doux purement normal

Paramétrer ℓ=0 par p=L v avec v=(x,z,u,w). Les lignes de L sont
(1,0,0,0), puis respectivement (0,0,0,0), (1,−1,−1,1) ou (0,0,0,1)
pour y, puis les trois vecteurs de coordonnées z,u,w.
L a rang4, nᵀL=0 et ny=1 dans les quatre cas.

Puisque ES=e_z nᵀ+n e_zᵀ,

\[
L^tD_sL=0,\qquad D_sLv=-\kappa_s z\,n.                 \tag{R79.1}
\]

Les quatre stationnarités tangentielles sont donc

\[
G(\theta)v=\beta,\qquad
G(\theta)=L^t(M_0+\theta D_h)L=G_0+\theta H,\quad
H=L^tD_hL,\quad \beta=L^tb.                             \tag{R79.2}
\]

Pour chaque θ∈I, choisir un τ qui le relève dans P. SG77 et le rang4
de L donnent G(θ)>0. G est indépendante du τ choisi ; ainsi
Δ(θ)=detG(θ)>0 sur TOUT I. Aucune positivité de G0 hors I n’est supposée.

Pour un θ satisfaisant(R79.2), le résidu r=(M0+θDh)Lv−b est normal
à kerℓ, donc r=a n avec a=ry. La cinquième stationnarité donne

\[
\tau=\frac{[(M_0+\theta D_h)Lv-b]_y}{\kappa_s z}.        \tag{R79.3}
\]

Le dénominateur est strictement positif dans la portée annoncée.
Il n’existe donc pas ici de branche g=0 à supprimer ou de τ libre caché.
La valeur calculée doit néanmoins satisfaire (θ,τ)∈P ; une valeur hors
de l’intervalle doux rejette le candidat. Cinq stationnarités ne sont
obtenues qu’APRÈS cette reconstruction normale, puis SG77 donne les huit.

## 6. Sextique, bords, singletons et cas plat

Par Cramer, v=N(θ)/Δ(θ), avec Ni de degré au plus3, car la colonne
remplacée par β est constante. La dernière compatibilité de coût dure
vᵀHv=0 devient

\[
\mathcal P(\theta)=N(\theta)^tH N(\theta)=0,
\qquad \deg\mathcal P\le6.                             \tag{R79.4}
\]

Il faut prouver que ce polynôme n’est pas identiquement nul à un candidat
strict ; une simple borne de degré ne suffirait pas. Au voisinage de tout
θ0∈I, la PD est ouverte, même si θ0 est un bord ou I un singleton.
Sur ce voisinage, poser F(θ)=βᵀG(θ)⁻¹β. Alors

\[
F'=-v^tHv,\qquad F''=2(Hv)^tG^{-1}(Hv)\ge0.
\]

Si P≡0, F′=F″=0, donc Hv=0 et v est constant. Or Hv=0 implique
Dh p∈span(n). À un facteur non nul −κh près,

\[
D_hp\ \sim\ (y-2\varepsilon_hx-L_hw,\ x,\ u,\ z,\ -L_hx).
\]

Pour n=y et n=y−w, les composantes z,u imposent u=z=0. Pour n=Y,
la composante y identifie le multiple à x, et les composantes z,u
imposent u=z=x. Ces conclusions contredisent toutes hard1000 strict.
Les noyaux des24 compressions (quatre cartes×six motifs) sont contrôlés
exactement ; aucun motif particulier n’est supposé en silence.

Ainsi P est non nul à toute selle de la portée. Si I a une longueur
positive et contient un candidat strict, Hv ne peut s’annuler ailleurs
sur I : une telle annulation rendrait v constant sur tout le pinceau PD.
Donc F″>0 sur I, et F′ a au plus une racine, extrémités comprises.
On résout l’ÉGALITÉ(R79.4) même à un bord : aucune simple inégalité de
stationnarité à une face de transport ne remplace le circuit déclaré tendu.

Si I={θ0}, sa rationalité donne directement v∈Q⁴, puis τ∈Q par(R79.3).
Les égalités de circuit et les inégalités de coût restent à vérifier.
Si I n’est pas réduit et une selle existe, θ est racine d’un polynôme
rationnel non nul de degré≤6. Avec K=Q(θ) dans le plongement réel de la
selle, v,p,τ,μh,μs et Pphys(p) appartiennent à K. L’énergie bᵀp appartient
à K également. Cette normalisation est Mp=b, sans division supplémentaire
par √E ; une telle renormalisation pourrait agrandir le corps.

Le traitement abstrait d’un pinceau plat hors de la branche stricte serait
existentiel : des paramètres libres pourraient être transcendants dans
une représentation donnée. Le présent argument exclut précisément ce cas
plat sous le contrat, au lieu d’attribuer un degré à tout paramètre libre.

## 7. Duaux complets et conditions qui ne découlent pas de la sextique

Dans chaque couche, la matrice des sept incidences par huit catégories a
rang6 et un unique circuit à gauche. Les deux égalités de circuit assurent
la compatibilité de TOUTES les sept équations de prix, sans en supprimer
une quand sa masse vaut zéro. Leurs seconds membres (c·Pphys(p))² sont
dans K ; élimination rationnelle donne donc un prix particulier dans K⁸.

Le noyau des prix est exactement de dimension2. Il est engendré par
γ=(1,1,1,1,−2,−2,−2,−2) et 3χhaut−j1 pour la couche j. Ces deux
vecteurs s’annulent contre CHACUNE des quatorze cellules permises, pas
seulement les sept déclarées. Les prix libres sont donc des jauges :
les fixer dans K ne modifie aucun coût réduit, même hors support.

Cela justifie le passage d’un dual éventuellement écrit avec des jauges
transcendantes à un dual dans K. Cela ne rend pas automatiquement les
quatorze coûts réduits non négatifs. Si l’on part d’une vraie selle, ils
le restent après fixation des jauges. Si l’on construit un candidat par
(R79.2–4), il faut contrôler séparément :

- toutes les masses, les marges par couche et la stationnarité complète ;
- les quatorze égalités déclarées et les vingt-huit coûts complets ;
- les ordres stricts et l’hypothèse d’un seul motif dur utilisable ;
- l’admissibilitéCP du profil, et les hypothèsesIG/PB avant tout raccord
  à une valeur causale globale ou à des noyaux de taille finie.

Les colonnes supplémentaires éventuellement tendues ne sont pas retirées
par le présent calcul. Si leur exclusion ou leur traitement exige DL65
ou un autre théorème, il s’agit d’un raccord distinct. Aucune absence de
nouvel optimum dans une recherche bornée n’est invoquée.

## 8. Sources locales et statut de vérification

Sources scientifiques lues : `proofs/single_pair_soft_catalogue.md`,
`proofs/single_pair_support_reduction.md`, `proofs/cp_transport_connectivity.md`
§4, `proofs/mixed_full_stationarity_reconstruction.md`,
`experiments/round76_independent/reduction.md` et `model.py`,
`experiments/round39_central/phase_tables.py`,
`experiments/round51/soft_orders.json`,
`experiments/round64_review/inventory.json`.

`verify.py` importe uniquement la bibliothèque standard. Il reconstruit
les incidences, les coûts quadratiques, les variations brutes8, les
compressions4, les noyaux de masses et les systèmes de prix. Il contrôle
des IDENTITÉS de coefficients et les24 noyaux rationnels, sans grille
de populations ni solveur flottant. Le degré≤6 est une preuve analytique
par Cramer et exclusion du cas plat, pas le résultat d’une recherche.
Les empreintes scientifiques et le résultat du contrôle unique sont
conservés dans `verification.json`. La contre-revue est indépendante.
