# Conséquence de degré12 : énoncé strictement conditionnel

Sous le contrat IG/CP/PB rappelé dans `conditional_alignment.md`, fixer
un profil canonique à huit catégories présentes. Supposer qu'il existe
UN potentiel dual optimal invariant appartenant àH0∪H1. Alors l'énergie
de ce profil et sa constante IG sont algébriques de degré au plus12.
L'hypothèse d'alignement n'est pas démontrée par cette conséquence.

CS fournit l'espace rationnel W, dim W=5, obtenu en retirant les deux
constantes de groupe et la direction propre commune des types. Noter R
l'espace engendré par ces trois directions. Les deux formes y etY
annulent R et ne sont pas nulles comme formes sur R^8. Puisque W est
un complément de R, aucune ne s'annule identiquement sur W. Donc

    dim(W∩H0)=dim(W∩H1)=4.

Le représentant d'un optimum dans W conserve son appartenance au plan,
car y etY sont invariants sous ces suppressions. Choisir i∈{0,1} tel
que h*∈W_i=W∩H_i. Une base rationnelle P_i de W_i donne

    E_i=max_x[2b_iᵀx−Q_i(x)],
    b_i=P_iᵀδ, Q_i(x)=max_B xᵀP_iᵀL_B P_i x.

Toutes les coordonnées étiquetées et leurs multiplicités sont incluses
dans P_i. Le polytope des B est le polytope COMPLET des mêmes marges ;
il n'est pas remplacé par une face supposée. La restriction ne peut
augmenter E, et h* atteint E dans W_i. Ainsi E_i=E.

Le témoin rationnel B0 de IG/UD est positif défini sur U dans le régime
non exceptionnel ; sa restriction à W_i est positive définie. Donc Q_i
est coercive. Si b_i=0, E_i=0 est rationnelle. Sinon, l'homogénéité donne
exactement, comme DG54§2,

    E=1/ρ_i, ρ_i=min_(b_iᵀx=1) Q_i(x)>0.

La normalisation rationnelle laisse au plus3variables. Le polytope des B
a un nombre fini de sommets rationnels : Q_i est donc un maximum fini
de quadratiques rationnelles. Q54, qui inclut les données dégénérées,
donne

    [Q(ρ_i):Q]≤max_(0≤a≤3) 2^a binom(3,a)=max(1,6,12,8)=12.

Le passage E=1/ρ_i puis C_IG=c_IG²E/(2m), de facteur rationnel, ne
fait pas croître le degré. Il n'y a pas de facteur24 : on utilise UN
plan contenant l'optimum, et non le corps composé des valeurs des deux
problèmes restreints.

Si une catégorie est absente, CS donne déjàd≤4 et la même borne12
sans hypothèse d'alignement. Un seul groupe donne d≤2. Les cas E=0
et T2,r=m/2 sont rationnels. Par conséquent une couverture universelle
H0∪H1 dans le cas à huit catégories suffirait à une borne universelle12.
Cette couverture reste conjecturale ; DG54≤32 reste la borne établie.
Le présent argument ne réduit pas automatiquement le nombre de lignes
de stationnarité complète ni le support CS≤16.
