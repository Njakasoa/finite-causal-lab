# Contre-revue Luna — noyau IG et formule exacte

Date : 14 octobre 2026. La réponse revue est `response.md`. Les métadonnées de `run.json` indiquent un appel CLI Claude Opus 5.5 High réussi, un tour, 235,471 s, timeout de 2700 s, outils désactivés, réponse JSON complète et 28 818 tokens de sortie dont 20 510 de raisonnement. Cette contre-revue est indépendante du résultat du modèle ; aucun Lean n’a été compilé ici.

## Verdict sur le noyau effectif et la formule retenue

Sous `m,T ≥ 1`, `B_e ≥ 0`, `c ≠ 0` et `δ ∈ H`, le cœur analytique est correct.

Avec `S = {e : B_e > 0}`, le noyau de la forme quadratique sur l’espace complet est

\[
K_B=\{x:x_{s,e_s}=x_{t,e_t}\quad(e\in S,\ s,t)\}.
\]

Chaque terme de `Q_B` est non négatif ; `Q_B(x) = 0` équivaut donc à ces égalités. Celles-ci disent que `x` est constant sur chaque composante connexe de l’hypergraphe de support. Les composantes incluent les sommets non couverts comme singletons. Pour la maximisation restreinte, le noyau pertinent est `K_B ∩ H`, et non `K_B` tout entier : sur `H`, la forme polarisée est représentée par l’opérateur auto-adjoint positif

\[
L_H=\Pi L|_H=R_H^*R_H,
\qquad \langle x,L_Hy\rangle=b(x,y),
\]

qui vérifie `⟨x,L_H x⟩ = Q_B(x)`. L’opérateur complet `L = R*R` ne préserve pas nécessairement `H`, donc remplacer `L_H` par `L|_H`, ou employer `L⁺` non projeté, est incorrect en général.

Pour `c ≠ 0`, le supremum est fini exactement lorsque `δ ⟂ K_B ∩ H`. En effet, une composante linéaire non nulle dans une direction de noyau rend l’objectif non borné ; dans l’autre sens, en dimension finie, la forme `b` induit un isomorphisme `H/ker b → (H/ker b)*`, donnant une solution `v ∈ H` de

\[
b(v,y)=\langle\delta,y\rangle\quad\text{pour tout }y\in H
\quad\text{(équivalent à }L_Hv=\delta\text{)}.
\]

La complétion du carré donne alors

\[
J(x)=\frac{c^2}{2m}Q_B(v)
-\frac{m}{2T^2}Q_B\!\left(x+\frac{cT}{m}v\right),
\]

donc `Φ = c²/(2m) Q_B(v) = c²/(2m)⟨δ,v⟩`, atteinte, avec ensemble des maximiseurs `−cT v/m + (K_B ∩ H)`. Le scalaire est indépendant du choix de solution. La forme pseudo-inverse sur `H` est correcte à condition qu’elle soit gardée sous l’hypothèse de noyau ; le pseudo-inverse complet `L⁺` ne l’est pas. La preuve de solvabilité par rang-noyau et annihilateur est valide en dimension finie. Elle et la complétion du carré sont les seules briques nécessaires à la route Lean retenue.

Le critère du noyau requiert `B ≥ 0`, tandis que l’argument de solvabilité demande seulement `L_H ⪰ 0`. Les divisions de la complétion du carré requièrent `m,T > 0`. Le critère de finitude demande `c ≠ 0` ; le `c > 0` du cadrage correspond à la pente physique positive. Si `c = 0` et `B ≥ 0`, `Φ = 0` pour tout δ, et l’équivalence de finitude au critère orthogonal échoue. Le centrage `δ ∈ H` rend l’équation `L_H v = δ` correcte ; pour un δ arbitraire, il faut le remplacer par `Πδ`.

## Deux corrections nécessaires au texte de Claude

**L’implication via la référence dépend des noyaux restreints, pas d’une équivalence de supports.** L’inclusion `supp B₀ ⊆ supp B` entraîne `K_B ∩ H ⊆ K_{B₀} ∩ H`, donc `δ ⟂ K_{B₀} ∩ H` suffit pour la finitude à `B`. Cette inclusion de supports n’est pas nécessaire. Par exemple, avec `T = m = 2`, prenez `B₀` strictement positif sur les quatre cellules et `B` strictement positif sur les trois cellules `(1,1),(1,2),(2,1)`, nul sur `(2,2)`. Les deux hypergraphes de support sont connexes, d’où `K_{B₀} ∩ H = K_B ∩ H = {0}`, malgré l’absence de `supp B₀ ⊆ supp B`. La condition de référence suffit alors pour tout δ centré. Pour un δ fixé, elle peut être suffisante même lorsque les noyaux ne sont pas inclus. La condition uniforme exacte est `K_B ∩ H ⊆ K_{B₀} ∩ H`, pas l’inclusion de supports.

L’exemple E2 établit bien l’autre garde-fou : avec `T = m = 2`, un `B` porté par `(1,1),(2,2)` a `K_B ∩ H = span(1,−1 | 1,−1)`, alors que le `B₀` plein a noyau restreint nul. `δ = (1,−1 | 1,−1)` est donc orthogonal au noyau de `B₀` mais non à celui de `B`, et `Φ = +∞`. L’inclusion de supports est une hypothèse suffisante sûre, jamais un « si et seulement si ».

**La formule de Rayleigh doit couvrir le cas où `Q_B` s’annule partout sur `H`.** Sous le critère de finitude, la formule de Claude sur `Q_B(y) > 0` est valable si cet ensemble est non vide. Mais il est parfois vide : notamment `B = 0`, `T = 1`, ou `m = 1` avec `H = {0}`. Dans le cas fini où `Q_B|_H ≡ 0`, l’orthogonalité impose `δ = 0` et `Φ = 0`, alors que le supremum réel sur l’ensemble vide n’est pas défini. Employer explicitement

\[
\Phi=\frac{c^2}{2m}\sup\!\left(\{0\}\cup
\left\{\frac{\langle\delta,y\rangle^2}{Q_B(y)}:
y\in H,\ Q_B(y)>0\right\}\right)
\]

ou séparer le cas `Q_B|_H ≡ 0`. Cela corrige aussi la phrase de la réponse disant que les cas `Q_B(y) = 0` ont une contribution interne égale à zéro : cette contribution vaut zéro lorsque le couplage linéaire s’annule sur ces directions, mais `+∞` autrement.

## Portée conseillée

Le critère support/hypergraphe, l’opérateur projeté effectif, la solvabilité de l’équation normale dans le cas fini et la complétion du carré passent la contre-revue analytique. Corriger la ligne finale sur l’inclusion des supports et ajouter une convention au quotient de Rayleigh avant de réutiliser ces corollaires. Les exemples E1/E2 et E3 sont cohérents avec les calculs affichés. La pseudo-inverse spectrale, le transfert causal et les corollaires de représentation peuvent rester hors de la première intégration Lean ; s’ils sont repris, ils demandent une preuve et des hypothèses explicites distinctes. Cette revue ne constitue ni compilation Lean ni audit de dépendances.
