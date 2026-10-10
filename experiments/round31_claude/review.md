# Boucle 31 : localisation centrale sur V

**Statut global.** Les résultats ci-dessous sont des preuves analytiques à la main, non relues par un tiers. Aucun calcul n'a été exécuté, aucun outil ni document hors des deux autorisés n'a été utilisé. Aucune nouveauté historique n'est revendiquée.

**Résultat principal.** La localisation n'est pas prouvée inconditionnellement. Elle est réduite à une condition explicite et vérifiable sur le potentiel global p*, qui ne fait référence à aucune base ni à aucun couplage. La faisabilité générale de V dans la face centrale est en revanche démontrée.

**Hypothèses communes.**
- Face centrale : μ1 = 2fL+fH et μ2 = fL+2fH sont dans ]1,2[.
- Les huit catégories sont non vides. Les cas vides relèvent de NX.
- d = j_A−j_S vaut ±1.
- Parts marquées : α_G = (K−j_G)/l et ρ_G = j_G/r. On a donc α_S−α_A = d/l et ρ_A−ρ_S = d/r.
- p* est un potentiel-col symétrisé, ce qui est légitime car l'ensemble des cols est convexe et invariant. Ses contrastes x, z, u, w sont **strictement** positifs.

## Ω — l'ensemble optimal est un polytope linéaire (analytique)

Ω = { B ∈ P : L_B p* ≡ δ mod U^⊥ }.

Si B ∈ P vérifie cette équation, alors p* est stationnaire, donc maximal, pour la fonction concave 2δ·p − p′L_B p sur U. On obtient Φ(B) = δ·p* = E. La tension des cellules et le coût nul sont alors **automatiques**. Pour qu'un mouvement ξ préserve l'optimalité, la seule condition est Σ_e ξ_e s_e 1_e ≡ 0, en plus des marges.

Forme utile : 2p_v = δ_v + λ_t + R̄_v, où R̄_v est la moyenne pondérée par B de la somme des deux autres potentiels de la cellule. Ce lemme recoupe peut-être K de la boucle 30.

## Structure IG en motifs (analytique)

Les cellules se répartissent en quatre motifs. Les sommes sont données à une constante près par couche.

| Couche | Motif | Masse | Somme s |
|---|---|---|---|
| 1 | P_S | (m−h)/3 | wε + x(a1+a2) |
| 1 | P_A | 2(m−h)/3 | y + uε + xa + zb |
| 2 | Q_S | 2h/3 | y + wε + xa + zb |
| 2 | Q_A | h/3 | 2y + uε + z(b1+b2) |

Comptes de fentes :
- Les contraintes IG (3r·u_H1 = m−h, etc.) donnent **autant de fentes A-basses dans P_S que dans P_A**, et autant de fentes A-hautes dans Q_S que dans Q_A.
- Seule une part θ_j par couche est libre.

Moyennes de M par motif :
- Couche 1 : X1 = ρ_S + 2θ1 et Y1 = α_S + ρ_A + 2α_A − θ1, avec X1 + 2Y1 = 3μ1.
- Couche 2 : X2 = ρ_S + α_A + θ2 et Y2 = α_S + 4ρ_A − 2θ2, avec 2X2 + Y2 = 3μ2.

## VF — V est non vide dans la face centrale (analytique, nouveau ici)

**Énoncé.** V ∩ P ≠ ∅ dès que les huit catégories sont non vides.

**Preuve.** Il faut trouver θ1 et θ2 qui placent les quatre moyennes dans [1,2]. L'arrondi de Bernoulli à l'intérieur de chaque motif, puis la symétrisation, donnent alors un point de V.

Les intervalles sont compatibles si et seulement si sept inégalités sont vérifiées :
- **Trois découlent directement de μ ∈ ]1,2[ :** α_S+ρ_A+2α_A ≥ 1, ρ_S+α_A+2ρ_A ≥ 1 et ρ_S+α_A+2ρ_A ≤ 3.
- **Les quatre autres** sont ρ_S+4α_A ≥ 1, ρ_S+4α_A ≤ 4, α_S+4ρ_A ≥ 1 et α_S+4ρ_A ≤ 4.

Chacun des quatre échecs, combiné avec μ_j ∈ ]1,2[, donne 3α_A < d·m/(lr) ou l'une de ses trois variantes. Comme m/3 < r < 2m/3, on a m/(3r) < 1 et m/(3l) < 1. Le compte entier concerné est donc nul :
- K = j_A, ou
- K−j_A = l, ou
- j_A = 0, ou
- j_A = r.

Ces cas sont exclus par l'hypothèse de catégories non vides.

## TL — deux niveaux par motif (analytique)

**Énoncé.** Si les contrastes sont strictement positifs, alors dans **tout** couplage LP-optimal à p*, et donc dans tout optimum global, M prend deux valeurs consécutives à l'intérieur de chaque motif.

**Preuve.** Prendre deux cellules du même motif telles que |S| ≥ |T|+2, où S et T sont leurs ensembles de marques. Alors T ⊂ S. Transférer une marque i ∈ S\T change le coût de −2κ_i·Σ_{S\T, j≠i} κ_j < 0, ce qui contredit l'optimalité.

Seules des **conditions nécessaires** d'optimalité sont utilisées. Les cycles longs ne posent donc pas de problème.

**Conséquence.** Un optimum est dans V si et seulement si X1, Y1, X2 et Y2 sont tous dans [1,2]. V est une face : un optimum symétrisé est dans V si et seulement si tous les optima y sont.

## Théorème L31 — localisation sous une fenêtre en y (analytique)

Notations :
- ζ_x = min(u, z, uz/x)
- ζ_z = min(x, w, wx/z)
- S = w + x − u − z

**Énoncé.** Si y et S−y appartiennent tous deux à ]−ζ_x, ζ_z[, alors **tous** les optima globaux sont dans V.

**Preuve.** On utilise TL, les échanges croisés entre motifs (seule la coordonnée A-basse ou A-haute est échangeable), et l'existence des cellules voulues, garantie par la non-vacuité. Chaque violation de V entraîne alors une inégalité sur y :

| Violation | Conséquence nécessaire |
|---|---|
| X1<1 ou X2<1 | y ≤ −ζ_x |
| Y1<1 ou Y2<1 | y ≥ ζ_z |
| X1>2 ou X2>2 | y ≥ S + ζ_x |
| Y1>2 ou Y2>2 | y ≤ S − ζ_z |

**Branches dégénérées.** Ce sont les cas x ≥ max(u,z) et z ≥ max(x,w), qui retrouvent les inégalités d'exposition de CM31. Elles sont fermées par des mouvements à trois cellules :
- Couche 1 : variation de coût −2xy − 2uz, d'où y ≤ −uz/x.
- Couche 2 : variation de coût 2zy − 2wx, d'où y ≥ wx/z.
- Les branches miroirs pour X > 2 et Y > 2 se traitent de la même façon.

**Contrôles.**
- *Contrastes égaux à κ avec y = 0* (cas m7, m11, où p ∝ δ) : on a ζ = κ et S = 0. La fenêtre est satisfaite, ce qui est cohérent avec les cas connus.
- *Exemple m14* : S = (w−z) − (u−x) = 57/40246 − 57/40246 = 0. Le critère se réduit à |y| < x = 15663/40246. Le y de cet optimum n'a pas été calculé dans cette boucle.

**Combinaison avec l'autre agent.** Sous x ≤ u et z ≤ w, on obtient ζ_x = min(u,z) et ζ_z = min(x,w). Ces deux inégalités ne suffisent pas à elles seules : la fenêtre en y reste nécessaire pour cet argument. Avec CM31 tel qu'énoncé, la localisation donne ensuite une énergie de degré ≤ 6.

## Lemme Y — identité exacte pour l'écart (analytique, à relire)

D'après Ω, on a 2y = ΔR̄_A − ΔR̄_S et κ_τ = ½(1 + R̄_τ1 − R̄_τ0).

La partie de base donne y·(2 − c_y) = Mk, avec :
- c_y = 1 − u_L1 + u_L1·σ_PS − (1−u_H1)·π_QS, qui appartient à [u_H1 − u_L1, 1] ;
- σ_PS et π_QS : parts de fentes non marquées dans P_S et dans Q_S ;
- Mk : différence A − S des moyennes conditionnelles des marques, pondérées par les contrastes.

Il en résulte |y| ≤ |Mk|.

## Ce qui résiste

1. Démontrer la fenêtre, c'est-à-dire borner Mk et S−y à partir de l'équation inverse. C'est le seul verrou restant pour la localisation centrale générale.
2. Les contrastes nuls, pour lesquels TL ne s'applique plus en forme stricte.
3. L'adaptation aux faces non centrales ou mixtes ; la méthode semble s'y transposer, mais rien n'est vérifié.

**Obstruction précise.** Tout contre-exemple global central doit avoir un écart A/S haut-bas, y ou S−y, au moins égal à l'échelle ζ d'un contraste. C'est le seul mécanisme possible : la répartition des marques entre motifs.

Je n'ai mis à jour ni le registre ni STATE.md, puisque la consigne limitait les documents. Je peux archiver ce compte rendu dans `experiments/round31_claude/` si vous le souhaitez.
