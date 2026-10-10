# Critère d’atteinte par covariances après symétrisation

Boucle19. Proposition analytique issue de la revue Claude, corrigée et
relue par root. Outils de symétrisation et de programmation linéaire connus ;
aucune priorité ni formalisation compilée. Le contrat opérationnel est
exactement celui d’IG (encodeur commun, toutes préparations et politiques,
action avant observation, m états persistants et horloge externe).

## SC.1 — Énoncé

Fixer les paramètres et le polytope P d’IG, puis un profil rationnel
réalisable δ≠0. Poser N=||δ||² et

    η_v=l si v haut, −r si v bas ;
    W=U∩η^⊥ ;
    D*=min_(B∈P) Σ_e B_e (Σ_(v∈e)δ_v)² ;
    F*=argmin_(B∈P) de ce programme linéaire.

Le minimum existe, la face F* est rationnelle. Supposer TN>D*.
Soit G le groupe fini des permutations de modes et des états, conservant
les types bas/haut et δ. Noter W^G son espace de vecteurs invariants.
Alors

    min_(B∈P) Φ(B,δ) ≥ c²N²/[2m(TN−D*)].               (SC.1)

L’égalité a lieu exactement lorsque le système linéaire suivant est
faisable : B∈F*, B invariant sous G, et pour une base de W^G∩δ^⊥,

    Σ_e B_e S_e(δ)S_e(ζ)=0 pour chaque vecteur ζ.        (SC.2)

Il suffit donc de dim(W^G)−1 équations de covariance supplémentaires.
Si dim(W^G)=1, l’atteinte est automatique. Cette condition de dimension est
SUFFISANTE,
pas nécessaire : les contrôles ternaires ont aussi des atteintes en
dimension supérieure. En dimension2, une seule fonctionnelle ψ intervient ;
la condition équivaut à min_(F*^G)ψ≤0≤max_(F*^G)ψ.
Si le système est infaisable, il possède un certificat de Farkas rationnel.

## SC.2 — Preuve

Pour chaque couche j, S_e(η)=jl−(T−j)r est constant. Comme les degrés
de chaque couche de B ne dépendent que du type du sommet, M_Bη est
constant par type, où M_B=Σ_e B_e 1_e1_e^t. De plus M_B préserve U :
la somme de ses coordonnées dans un mode vaut Σ_e B_e S_e(x)=Σ_v x_v,
nulle pour x∈U. Les vecteurs de U constants par type, avec les mêmes deux valeurs dans
tous les modes, forment une droite,
donc η est propre pour M_B et L_B=TI−M_B, pour TOUT B∈P.

Les profils réalisables ont Σ_Hδ=Σ_Lδ=0, donc δ∈W. La symétrie de L_B
rend W invariant. La condition propre L_Bδ=(T−D*/N)δ sur F* équivaut
alors à l’annulation de toutes les composantes de M_Bδ orthogonales à δ
dans W. Ces composantes sont exactement les covariances de SC.2.

Le minorant de Rayleigh donne SC.1. Son égalité exige et suffit que
B∈F* et l’équation propre soit satisfaite. Si une solution existe, sa
moyenne par G reste dans F* et conserve cette équation linéaire. Pour
une solution G-invariante, M_Bδ appartient à W^G ; tester sa projection
contre une base de W^G∩δ^⊥ suffit. Puisque δ est un vecteur invariant
non nul, cet espace a dimension dim(W^G)−1. Enfin, toutes les données
sont rationnelles ; l’alternative linéaire fournit le certificat annoncé.

Si aucune solution n’existe, la valeur minimale étendue Φ sur P compact
est strictement supérieure au minorant : Φ est semi-continue inférieure
par sa définition comme supremum de fonctions continues. Un minimiseur
fini donnerait sinon exactement les conditions d’égalité précédentes.
Le cas où toutes les valeurs seraient infinies est strict également.

## SC.3 — Version en degrés marqués et garde sur les fractions nulles

Supposer δ_v=ε_v−f_type(v), avec ε_v∈{0,1}, et que D* égale la borne
arithmétique AC. Dans la couche j, poser
Ω_j=(T−j)f_L+jf_H et θ_j={Ω_j}. Sur la face F*,
J_e=Σ_(v∈e)ε_v prend les deux entiers voisins de Ω_j ; si θ_j=0,
J_e=Ω_j exactement. Définir ν_v comme la masse incidente à v des
cellules satisfaisant J_e=floor(Ω_j)+1, uniquement dans les couches
où θ_j>0. Alors la condition propre équivaut à

    ν_v=(D*/N)δ_v+Σ_j θ_j d_v^(j)(B), pour chaque v.     (SC.3)

En effet S_e(δ)=−θ_j plus l’indicatrice du niveau STRICTEMENT supérieur.
La restriction θ_j>0 est essentielle : compter J_e=ceil(Ω_j) quand
Ω_j est entier compterait toutes les cellules et rendrait la formule fausse.

Ce critère sépare trois problèmes : accessibilité scalaire des sommes,
faisabilité avec les degrés, puis covariances orthogonales. Le résultat
VO fournit une obstruction au troisième problème pour tous les B du
profil minimal, avec constante exacte ; il réalise le type de forçage
local envisagé par SC.3. La condition de faible dimension explique aussi
certaines atteintes, sans établir une formule générale des constantes.
