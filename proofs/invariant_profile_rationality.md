# RT–K — rationalité par petite dimension invariante

Proposition de ClaudeOpus5.5High, preuve ci-dessous précisée par root puis relue par Sol6.1Max.
Statut : preuve analytique, sans formalisation compilée. Outils minimax,
quadratiques rationnelles et factorisation antérieurs ; aucune nouveauté
historique ni importance majeure revendiquée. Ce résultat complète MF/AO/SQ.

## Hypothèses et énoncé

Conserver le contrat causal, les quantificateurs et les mémoires d'IG. Ici
l'objet étudié est l'énergie continue d'un profil fixé δ∈U∩Q^(mT).
P est le polytope rationnel des marges par couche k,k+1, avec marges totales1.
Supposer qu'il contient un B0 tel que L_B0 soit défini positif sur U.
IG fournit cette propriété hors du cas T=2,r=m/2, exclu de cet énoncé.
La réalisabilité CP n'est pas nécessaire au résultat continu.

G est un groupe de permutations des modes et des états qui préserve les
types haut/bas et fixe δ. Il préserve P, U et la norme euclidienne. Alors
l'énergie optimale est rationnelle si

1. dim(U^G)≤2 ; ou
2. dim(U^G)=3 et G fixe au moins un mode.

« Fixer un mode » signifie qu'aucun élément de G ne déplace ce mode ; ses
états peuvent être permutés en préservant leur type. La dimension utilisée
est celle de tout l'espace invariant U^G, avant suppression d'une direction.
Ce résultat concerne la valeur optimale ; il n'annonce pas ici un
réalisateur rationnel pour toute la classe ni une nouvelle constante globale.

## Dualité et atteinte

Travailler en énergie non normalisée

    E(δ)=min_B sup_(h∈U) [2δ·h−hᵀL_Bh].

Écrire f(B,h) l'expression entre crochets et Ψ(h)=min_B f(B,h).
P est compact convexe, U convexe, f continue, affine en B et concave en h.
Le corollaire de Sion, page174 autorise l'échange min/sup.
Comme Ψ(h)≤f(B0,h), la positivité sur U donne Ψ(h)→−∞ lorsque ||h||→∞.
Le minimum d'un nombre fini de quadratiques est continu : le maximum de Ψ
est atteint. Par concavité et invariance, il possède un maximiseur h*∈U^G.
Pour h invariant, moyenner B sur G conserve son coût : on peut remplacer
P par P^G, polytope rationnel.

## Critère RT sur la face exposée

Pour une direction D préservant toutes les marges de chaque couche, poser

    Q_D(h)=Σ_e D_e(Σ_(i∈e)h_i)².

Soit F la face de P^G minimisant Σ_e B_e(Σ_(i∈e)h*_i)². Supposer que,
pour chaque arête de F, Q_D restreinte à U^G est identiquement nulle ou
produit de deux formes linéaires rationnelles. Les différences entre
sommets rationnels de chaque arête sont des directions D admissibles.

Aux deux extrémités d'une arête, les coûts sont égaux en h*, donc Q_D(h*)=0.
Choisir un facteur nul en h* pour chaque forme non nulle. Leur intersection
de noyaux W⊂U^G est un sous-espace rationnel contenant h*. Le graphe des
arêtes de F est connexe ; tous ses sommets définissent donc la même
quadratique sur W. Les autres sommets, en nombre fini, restent strictement
au-dessus près de h*. Ainsi Ψ coïncide localement sur W avec la quadratique
rationnelle f(B_v,·) d'un sommet rationnel B_v de F.

h* est un maximum local de cette quadratique sur W. Son système critique
est linéaire rationnel et possède une solution, donc une solution rationnelle.
Tous les points critiques d'une quadratique ont la même valeur. La valeur
en h*, donc E(δ), est rationnelle. La solution rationnelle ainsi obtenue
peut être hors de la région où Ψ=f(B_v,·) ; cela ne gêne pas l'identité des
valeurs critiques, mais interdit d'en déduire sans preuve un point-selle
rationnel. Cette distinction évite un renforcement implicite du théorème.

## Nullités structurelles et preuve de K

Poser l=m−r et z0 égal à1 sur les hauts, −r/l sur les bas, dans tous les
modes. z0∈U^G. Sur chaque couche j, sa somme de cellule est constante.
Comme chaque degré de D est nul, la forme polaire vérifie

    B_D(z0,h)=0 pour tout h.

Cette égalité vaut couche par couche puis pour leur somme. En outre,
Q_D(h)=0 dès que h est porté par un seul mode : chaque carré de coordonnée
est multiplié par un degré nul. Les directions satisfaisant les marges
par couche, et non seulement les marges totales, sont indispensables.

Si dim(U^G)≤2, quotientons par la droite rationnelle z0. Chaque Q_D devient
un multiple rationnel d'un carré en une variable, donc se factorise sur Q.
Les dimensions0ou1 sont immédiates.

Si dim(U^G)=3 et le mode t0 est fixé, soit z_t0 le vecteur égal à l sur ses
hauts, −r sur ses bas, et nul ailleurs. Il est invariant, isotrope pour Q_D
et indépendant de z0 (T≥2). Compléter ces deux vecteurs en une base
rationnelle (z0,z_t0,ξ). Alors

    Q_D(s z0+u z_t0+v ξ)
      =v[2u B_D(z_t0,ξ)+v Q_D(ξ)].

Chaque forme se factorise rationnellement. RT s'applique à la face réelle
optimale, quelle qu'elle soit ; il n'y a aucune hypothèse de support intérieur.

## Classes couvertes et contrôles

Un profil constant par type dans deux blocs de modes a dim(U^G)≤2 pour le
groupe de toutes les permutations préservant ces blocs et types. Trois
blocs donnent dim≤3 et satisfont la seconde condition si l'un est singleton.
Les valeurs peuvent différer entre blocs. Pour les profils binaires, cela
inclut deux valeurs de charge haute avec multiplicités arbitraires, et trois
valeurs lorsqu'au moins l'une apparaît dans un seul mode. Ne pas étendre
l'énoncé à trois blocs sans mode fixé ni à une dimension invariante supérieure.

Les deux calculs manuels de Claude à m2,T5,r1 ont été reconstruits avec
primal et dual rationnels sur les20cellules complètes : Φ=25/4288 pour
charges hautes(3,3,−2,−2,−2)/5, et Φ=2675/164016 pour
(3,3,3,−2,−7)/5. Ici Φ=25E/2304. Le second profil est non minimal ;
sa valeur n'est pas une nouvelle constante globale. Ces certificats finis
contrôlent les exemples et les normalisations, pas le théorème universel.

IP a une dimension invariante trop grande pour K ; son irrationalité
certifiée est donc compatible avec cette classe de rationalité.
