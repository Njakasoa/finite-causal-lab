# IP — une énergie de profil irrationnelle à trois tours

## Énoncé et portée

Dans le programme continu d'IG, il existe un profil entier éventuellement
réalisable CP dont l'énergie optimale est algébrique de degré **quatre**.
Prendre m=4,T=3,r=1,q≡2 modulo3 et, dans les trois modes,

    δ₁=(-10,0,10,0), δ₂=(-11,0,11,0), δ₃=(-14,0,14,0).

Les trois premières coordonnées sont basses, la quatrième haute. Alors

    min_(B∈P) δᵀL_B†δ = E ≈ 282.8098347301651,

avec la convention +∞ hors de l'image, et

    2025E⁴−2209761E³+896156307E²−159772253787E
      +10539100307773 = 0.

Le polynôme est irréductible sur Q. Ce résultat réfute la rationalité de
**tous les profils CP** dès T=3, après la rationalité à T=2 de TR.
Il ne réfute pas la rationalité des constantes globales IG : ici le profil
nul est réalisable et leur minimum global vaut zéro. BR équilibre chaque
bloc ; notre profil à trois valeurs distinctes dans les blocs bas n'est
pas un profil équilibré minimisant ce problème global.

Preuve analytique par certificat primal/dual algébrique, vérification
indépendante en arithmétique rationnelle ; aucune formalisation compilée.
La nouveauté historique et l'importance majeure ne sont pas établies.

## Contrat et faisabilité

Le contrat causal IG est conservé : interface i+u modulo n, action avant
observation, UN encodeur et UN transducteur communs à TOUTES les préparations
et politiques adaptatives ; m états persistants avant/après émission,
horloge externe, sans graine persistante gratuite. Les présentes masses B
sont des incidences limites, pas directement des noyaux opérationnels.

Fixer les paramètres et le profil avant de faire q→∞ dans q≡2 modulo3.
Les degrés de couche zéro des bas sont (q−2)/3+δ_ti et ceux des hauts zéro.
Les sommes par mode valent q−2. Pour q≥44 dans cette classe, tous ces degrés
sont entre zéro et q ; CP donne une réalisation entière pour chaque q.
Les degrés des autres couches sont les compléments des marges q ou q+1.

P contient les 54 cellules e∈{0,1,2,3}³ avec au plus un indice3 : couche
zéro (27 cellules) ou un (27 cellules). Pour chaque mode, les marges par
couche valent (1/3,1/3,1/3,0) et (2/3,2/3,2/3,1). Noter A cette matrice
d'incidence à24lignes, b ces marges, et L_B=3I−Σ_e B_e 1_e1_eᵀ.
L_B est positif semi-défini car c'est une somme de Laplaciens de triangles.

## Le témoin algébrique

Soit v l'unique racine dans (3519/1000,3520/1000) de

    P(v)=3529v⁴−44064v³+111168v²−5184v+20736.

Les signes aux extrémités sont opposés et P' est strictement négatif sur
cet intervalle (contrôle rationnel par intervalles). Poser

    θ=v−3, H=144−18v−v²,
    p=(756−84v)/H, d=−2/v,
    x=(p+d)/2, y=(p−d)/2, z=(1008−189v)/H,
    h=(-x,0,x,0; −y,0,y,0; −z,0,z,0).

On a 0<θ<1 et 0<x<y<z. Dans la couche zéro, mettre (1−θ)/6 sur chacune
des six permutations de (0,1,2), et θ/3 sur (0,0,2),(2,2,0),(1,1,1).
Dans la couche un, pour chaque position de l'indice3, mettre1/3 sur les
trois couples bas (0,2),(1,1),(2,0). Toutes les autres masses sont nulles.
Ces18masses positives satisfont AB=b et L_Bh=δ. Chaque mode de h est centré.
La relation P(v)=0 équivaut ici à4pz−3p²+3d²=0. Elle égalise les deux
coûts de la couche zéro utilisés dans le mélange. On calcule

    δᵀh = (44100−7056v)/H+2/v = E.

La résolution inverse implique que l'énergie de ce B vaut E, y compris
si L_B est singulier : δ est dans son image et toute solution donne la
même énergie.

## Optimalité sur toutes les 54 cellules

Pour chaque cellule, écrire

    Q_e(h)=3Σ_(i∈e) h_i²−(Σ_(i∈e)h_i)².

Le certificat `experiments/round24_asymmetric/quartic_review.json` donne
24coefficients duals y, chacun sous la forme canonique Σ_(j=0)^3 a_jv^j,
a_j∈Q, et vérifie exactement

    Aᵀy≥Q(h),  bᵀy=E,  B_e[(Aᵀy)_e−Q_e(h)]=0.

Ce sont des inégalités sur **toutes** les cellules, pas uniquement le
support du témoin. Les opérations se font modulo P ; les signes sont
isolés sur un intervalle rationnel obtenu par120bissections. Le vérificateur
`certificates/irrational_profile.py`, sans importer le constructeur ni son
solveur, recalcule les marges, L_Bh=δ, les54inégalités, la complémentarité
et les deux évaluations de E. Il utilise une enclosure par puissances,
distincte de l'enclosure de Horner du constructeur. La sélection initiale
d'une base de transport peut être flottante : la validité finale ne dépend
que des identités et signes rationnels recontrôlés.

Pour tout C∈P,

    hᵀL_Ch = Σ C_e Q_e(h) ≤ bᵀy = E,
    énergie(C) ≥ 2δᵀh−hᵀL_Ch ≥ E.

La seconde inégalité est la représentation variationnelle de l'énergie,
valable aussi avec valeur+∞. Le témoin B atteint E : c'est un optimum global
**à profil fixé**, sans hypothèse de symétrie sur le concurrent C.

Une première tentative supposait chaque groupe de la couche un doté de
marges basses1/3 séparées. Cette hypothèse est fausse : les marges2/3 sont
agrégées entre groupes. Le contre-exemple de la revue est conservé. La
preuve ci-dessus repose sur le dual complet, sans cette formule globale.

## Unicité du couplage optimal

Le dual possède20cellules tendues. Tout optimum C est porté sur ces
cellules. L'égalité dans la représentation variationnelle impose aussi
L_Ch=δ. En effet, L_C préserve l'espace U des sommes modales nulles :
les marges totales valent1 et Σ_e C_eΣ_(i∈e)h_i=Σ_i h_i=0.
Il n'y a donc pas de multiplicateur modal omis dans cette équation.

Les24équations de marges, augmentées des12équations inverses, ont rang
colonne20 sur ces20cellules. La revue le vérifie dans Q[v]/P et modulo13.
Le vérificateur root reconstruit indépendamment un rang20 modulo103,
avec v→25, P(25)=0 modulo103 et tous les dénominateurs inversibles.
Un mineur non nul après cette réduction est non nul dans Q[v]/P : si
son représentant était multiple de P, sa réduction en25 serait nulle.
L'irréductibilité de P assure que cette non-annulation vaut à la racine
réelle choisie. Le système possède donc au plus une solution : le témoin
B est **l'unique couplage optimal**. Deux cellules tendues sont ainsi
forcées nulles par les équations inverses, pas par le seul dual.

## Degré algébrique et probabilités rationnelles

Le calcul de δᵀh puis la réduction modulo P donnent le polynôme de E
annoncé. Modulo2, il devient X⁴+X³+X²+X+1, sans racine dans F₂ et non
divisible par l'unique quadratique irréductible X²+X+1 (reste X+1).
Il est donc irréductible sur F₂, puis sur Q par Gauss ; E a degré4.
Le vérificateur contrôle aussi l'irréductibilité de P modulo17 en excluant
les facteurs de degrés1et2. Les polynômes ont des coefficients entiers
premiers entre eux. Aucun solveur flottant ne certifie cette conclusion.

Un B entièrement rationnel ayant énergie finie aurait une solution
rationnelle de L_Bh=δ, donc une énergie rationnelle. Il n'existe donc aucun
réalisateur optimal entièrement rationnel pour ce profil. L'optimum
algébrique ne constitue pas un certificat de probabilités rationnelles.

Pour fournir également un témoin rationnel, `round24/rational_bounds.json`
remplace v par un rationnel de l'intervalle isolant. Les18masses restent
rationnelles, positives et satisfont exactement les marges ; la formule
rationnelle de h résout encore L_Bh=δ. Un dual rationnel légèrement corrigé
satisfait les54inégalités. Il donne un encadrement inférieur/supérieur de
largeur <2^−100, vérifié séparément. Cet encadrement seul ne prouve pas
l'irrationalité : celle-ci repose sur le certificat algébrique précédent.

Le coefficient du profil dans la normalisation Φ d'IG est9E/512, car
c=3/8 et2m=8. Il ne s'agit pas de la constante globale, qui vaut zéro
pour cette classe. Les récupérations entières et la régularisation relèvent
d'IG ; aucune valeur optimale générale à q fini n'est ajoutée ici.
