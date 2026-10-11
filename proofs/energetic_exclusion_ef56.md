# EE57 — les sept orbites EF56 ne peuvent être énergétiquement serrées

Tour57, base6e108536. Preuve analytique, identités polynomiales contrôlées
exactement par `experiments/round57_review/check_exchanges.py`. Pas de
formalisation compilée ; aucune priorité historique revendiquée.

## 1. Contrat et portée

Conserver IG/CP/PB : un encodeur et un transducteur communs à toutes les
préparations et politiques adaptatives, action avant observation, label
seulement initial, quatre émissions, m états persistants, horloge externe,
aucune graine persistante extérieure. Ici T=4 désigne l'horizon. m,r sont
fixés pendant q→∞ ; le couplage étudié est le tenseur limite d'IG.

Deux groupes A,B ont chacun deux modes. Dans chaque groupe les quatre
catégories L0,L1,H0,H1 sont non vides, les charges sont −f_type et
1−f_type, et les marges de chaque couche de compte haut j sont identiques
pour les deux marques d'un même type : u_type,j≥0, de somme1 sur j. Les
deux modes d'un groupe ont les mêmes populations. Le polytope conserve
TOUTES les marges de CHAQUE couche. Sa couche2 permet toutes les34orbites

    Ω2={c∈N^8 : Σ_A c=Σ_B c=2, c2+c3+c6+c7=2}.

Un potentiel invariant optimal h signifie ici un optimum du dual global
du profil fixé : max_h[2δ·h−max_B hᵀL_Bh]. Un couplage optimal et un tel
potentiel satisfont L_Bh=δ et, à h fixé, minimisent le coût de transport
Σ_c β_c(c·h)². Pour ce dernier LP, le dual a le sens

    λ·c ≤ (c·h)².                                      (EE57.1)

**Théorème EE57.** Aucun potentiel invariant énergétiquement optimal ne
possède un minorant (EE57.1) serré simultanément sur les sept colonnes EF56
énumérées au§3. D'autres orbites serrées sont permises dans cette assertion.
En particulier, aucun couplage invariant optimal ne peut donner une masse
strictement positive aux sept orbites de ce circuit dans sa couche2.

On peut aussi symétriser un couplage optimal quelconque et un potentiel
dual optimal sous les permutations internes aux catégories et aux deux
modes de chaque groupe. La convexité primale et la concavité duale
préservent l'optimalité ; tout couple primal/dual optimal est un point-selle.
Ainsi la dernière exclusion vaut également lorsqu'un couplage étiqueté
optimal aurait une masse agrégée positive sur chacune des sept orbites.
Elle ne concerne pas, à elle seule, les extrémités à six orbites du segment
EF56, les autres circuits ou les profils ayant une catégorie absente.

## 2. Borne des contrastes et normalisation admissible

Le raisonnement CO.1–2 de `global_contrast_order.md` vaut pour tout horizon
fini. Pour le rappeler, dans un mode et un type, noter g=h1−h0. Une
permutation d'un marqué et d'un non marqué conserve le polytope de
couplages et max_B hᵀL_Bh. Si g<0, elle augmente δ·h de −g>0. Donc g≥0.

À h fixé, échanger ces deux sommets entre deux cellules positives de la
même couche conserve toutes ses marges. En écrivant leurs sommes h1+a et
h0+b, la variation du coût est2g(b−a). Si g>0, elle est non négative, donc
a≤b pour toute paire de cellules positives. En particulier, les moyennes
R1,j et R0,j des sommes des trois AUTRES potentiels conditionnellement à
la marque satisfont R1,j≤R0,j. Les équations L_Bh=δ, dont les charges
diffèrent de1 et les marges totales valent1, donnent

    3g = 1+Σ_j u_type,j(R1,j−R0,j).                      (EE57.2)

Il en résulte0≤g≤1/3 ; si g=0, la borne supérieure est immédiate.
Toutes les catégories considérées sont non vides. Les couches de pente
nulle n'interviennent pas dans leurs moyennes conditionnelles.

Soustraire deux constantes de groupe et une indicatrice haute COMMUNE
permet d'écrire

    h=(0,x,y,y+z ; 0,u,0,w),  0≤x,z,u,w≤1/3.            (EE57.3)

L'indicatrice haute est seulement une **jauge de coût à couche fixée**,
pas une jauge du Laplacien global. En effet, noter h_old le potentiel
avant soustraction et h_new=h_old−v. Si c·v=s_j est constant sur la couche
j, le remplacement

    λ_j → λ_j−2s_j h_old+(s_j²/4)1

conserve les slacks pour h_new. De même, à type fixé dans une couche j,
soustraire v ajoute une constante identique aux sommes des trois autres
potentiels conditionnellement aux marques0 ou1. Leurs différences et
(EE57.2) sont donc conservées, même si L_B h_new=δ n'est plus affirmé.

## 3. Quatre échanges et le circuit

Les sept colonnes sont

    c0=(0,0,1,1;1,1,0,0),  c1=(1,0,0,1;1,0,0,1),
    c2=(0,2,0,0;0,0,0,2),  c3=(0,2,0,0;0,0,1,1),
    c4=(0,0,1,1;0,2,0,0),  c5=(0,1,1,0;1,0,1,0),
    c6=(1,1,0,0;0,0,2,0).

Supposer toutes ces colonnes serrées. Prendre deux colonnes et échanger
une marque1 de la première avec une marque0 du même groupe et type dans
la seconde. Les deux nouvelles colonnes appartiennent à Ω2 et leur somme
est conservée. Par(EE57.1), la variation du coût quadratique est donc
non négative, qu'elles soient ou non déjà serrées.

| Type échangé | Colonnes, marque1 puis0 | Variation du coût |
|---|---|---|
| BH | c2,c6 | −2w(x+w) |
| AL | c2,c1 | 2x(y+z−x−w) |
| BL | c4,c5 | 2u(x−y−z−u) |
| BL | c4,c1 | 2u(w−y−u) |

La première ligne donne w=0 puisque x,w≥0. Plus précisément, les nouvelles
colonnes sont c3 et p=(1,1,0,0;0,0,1,1) ; son slack est−2w(x+w).
Ainsi même une exposition stricte des seules sept colonnes est impossible
dès que x,w≥0 : si elles sont serrées, w=0 et p est aussi serrée.

Avec w=0, les deuxième et troisième lignes empêchent x>0 et u>0 : elles
imposeraient y+z≥x et y+z≤x−u. Donc xu=0. La relation de colonnes

    d=(2,−1,1,−1,−1,−1,1),  Σ_i d_i c_i=0

et l'égalité des sept coûts à λ·c imposent aussi

    0=Σ_i d_i(c_i·h)²=2[y(y+z−x)−u²]  lorsque w=0.      (EE57.4)

Si u>0, alors x=0 et les deux échanges BL imposent y≤−u et y+z≤−u.
Le produit y(y+z)=u² donne alors y=y+z=−u, donc z=0. Si u=0,
(EE57.4) donne y=0 ou y=x−z. On obtient les deux possibilités nécessaires

    A : u=w=0, y∈{0,x−z}, 0≤x,z≤1/3 ;
    B : x=z=w=0, y=−u,    0<u≤1/3.                    (EE57.5)

Elles ne sont pas déclarées suffisantes pour l'existence d'un minorant.

## 4. Contradiction avec la stationnarité BH

Dans les deux cas w=0. Pour le type haut d'un mode B, (EE57.2) exigerait

    Σ_j u_H,j(R1,j−R0,j)=−1.                            (EE57.6)

Dans A, les potentiels B sont tous nuls. Les quatre valeurs A sont
(0,x,0,z) ou(0,x,x−z,x), d'étendue max(x,z)≤1/3. Les trois autres
potentiels d'une cellule utilisant ce mode B comprennent deux valeurs A
et une valeur B nulle. Leur étendue, même avant de fixer la couche, vaut
au plus2max(x,z)≤2/3. Donc chaque différence de moyennes de(EE57.6) est
au moins−2/3, et leur moyenne pondérée aussi. Contradiction.

Dans B, les valeurs sont h_A=(0,0,−u,−u) et h_B=(0,u,0,0). Conditionner
sur une catégorie haute du mode B considéré. Si la couche est j, noter
H l'indicatrice « autre mode B haut » et M celle « autre mode B bas
marqué ». Elles sont exclusives ; les deux modes A portent j−1−H hauts.
La somme des trois autres potentiels vaut exactement

    −u(j−1)+u(H+M),  H+M∈{0,1}.                        (EE57.7)

Son étendue dans chaque couche est au plus u≤1/3. Chaque différence de
moyennes de(EE57.6) est donc au moins−1/3, contradiction de nouveau.
Comme Σ_j u_H,j=1, les couches inactives n'affectent aucun argument.

La preuve est ainsi uniforme sur les paramètres entiers et les populations
positives du contrat. Elle ne suppose aucun ordre entre les contrastes de
deux groupes, ni aucune convexité stricte globale de l'énergie.

## 5. Distinction avec le profil m9 et vérification

L'obstruction ci-dessus concerne les sept orbites simultanément serrées.
Le certificat rationnel distinct du profil(m,T,r,q)=(9,4,5,6mod40), dans
`experiments/round57_exact/`, permet une conclusion plus forte pour SON
segment EF56 : tout point du segment fermé, ses extrémités comprises,
a une énergie strictement supérieure à l'optimum global. Sa contre-revue
autonome et son écart15730400/63186601 sont consignés dans
`experiments/round57_review/review.md` et `scalar_verification.json`.

Le vérificateur des échanges reconstruit Ω2, contrôle les quatre échanges,
le circuit et son identité polynomiale. Il contrôle aussi les étendues
des sommes restantes sur toutes les catégories de couches fixes, sans
grille de potentiels ni solveur flottant. Ces identités finies soutiennent
la preuve analytique ; elles ne remplacent pas ses quantificateurs globaux.
