# Réponse : route directe FCL072 et construction de référence

Tout ce qui suit est une **proposition** à faire vérifier par compilation Lean. Les faits que vous déclarez compilés ou établis sont marqués **[compilé]** ou **[donné]**. Je ne revendique aucune nouveauté.

## 0. Verdict

**(i) Le raccourci est valide.** Je n'ai trouvé aucun contre-exemple. Le lemme dur (C) se démontre **sans Hessien et sans perturbation de taille 1/q**, par une formule exacte de dual de Hölder à un mode. Un seul état « déficitaire » suffit, et le gain obtenu est d'ordre c/q.

**Conséquence importante.** Le théorème structurel n'utilise que l'hypothèse ν(A) ≤ λ + ε_q avec ε_q = o(q⁻²), et un seuil explicite. Le fait (1) ne sert qu'à garantir que la racine z > 1 est unique ; la valeur du relâché n'est pas utilisée.

**(A) et (B) servent uniquement à démontrer (2).** Ils fournissent la construction M_q ≤ λ + C/q³ via votre théorème de courbure [compilé]. L'unique cas dégénéré, T = 2 avec m = 2r, admet une construction **exacte** (ν = λ).

## 1. Bornes sur la racine

Notations : P(z) = ka + (k+1)bz et Q(z) = (T−k)a + (T−k−1)bz. L'équation de la racine s'écrit **l·P(z) = r·z^T·Q(z)**.

Comme ka + (k+1)b = TH et a + b = n, on a :

- **P(1) = TH**
- **Q(1) = Tn − TH = T·l·q**, car n − H = lq.

On a k ≤ T−1, puisque r(q+1) < mq + r. Donc T−k−1 ≥ 0.

**Lemme R1.** (P/Q)′ a le signe de ab[(k+1)(T−k) − k(T−k−1)] = abT ≥ 0. Comme z ≥ 1 [donné] :

z^T = lP(z)/(rQ(z)) ≥ lP(1)/(rQ(1)) = (q+1)/q.

**Lemme R2.** Pour z ≥ 1, on a P(z) = zP(1) − ka(z−1) et Q(z) = Q(1) + (T−k−1)b(z−1) ≥ Q(1). D'où :

z^T ≤ z(1+1/q) − ka(z−1)/(rTq) ≤ z(1+1/q).

Donc z^{T−1} ≤ 1 + 1/q, et l'inégalité est stricte :
- si k ≥ 1, car ka(z−1) > 0 ;
- si k = 0, car (T−1)b(z−1) > 0 avec b = TH > 0.

**Le cas k = 0 n'exige donc aucun traitement séparé.**

**Corollaire R3.** On utilise e^s ≥ 1+s, log(1+x) ≥ x/(1+x) et Bernoulli concave :

- 1/(T(q+1)) ≤ z − 1 < 1/((T−1)q), donc q(z−1) ≥ 1/(2T) ;
- z^T < (1+1/q)² ≤ 4 ;
- z^{T−1} < 2 ;
- **m ≤ D = l + r·z^T < 4m**.

**Lemme R4 (constante c_T).** On pose c_T = 1/2 si T ≥ 3, et c_2 = 1/(2m). Alors **q(z−1) ≤ 1 − c_T**.

- **T ≥ 3.** Immédiat par R3.
- **T = 2, k = 0.** On a b = 2H et Q(z) = Q(1) + b(z−1), d'où z = (1+1/q)/(1 + b(z−1)/(2lq)). Avec z − 1 ≥ 1/(2(q+1)), on obtient b(z−1)/(2lq) ≥ r/(2lq). Donc q(z−1) ≤ 1 − r/(2l) ≤ 1 − 1/(2m).
- **T = 2, k = 1.** On a a = 2lq et Q ≡ a. R2 donne (z−1)(z + l/r) ≤ z/q, donc q(z−1) ≤ 1/(1 + l/(2r)) = 1 − l/(m+r) ≤ 1 − 1/(2m).

**Audit de votre inégalité.** On a φ(1) − φ(z) = Tlr, avec φ(z) = lP − rz^TQ. On vérifie :

1 ≤ q(z^T − 1) + z^T(T−k−1)b(z−1)/(Tl) ≤ q[(z^T − 1) + z^T(z−1)],

en utilisant (T−k−1)b ≤ Q(1). Pour z ≤ 2, cela donne q(z−1) ≥ 1/((T+2)2^{T−1}) ≥ 1/((T+1)2^T).

Votre énoncé est donc **correct mais plus faible** que R3.

## 2. Identités scalaires (lemme S)

On pose γ = (a+bz)/D, de sorte que λ = z^k·γ.

Soient X = Q(z) et Y = P(z). On a X + Y = T(a+bz) = TγD et lY = rz^T·X. On en déduit :

- **Tlγ = Q(z)**
- **Trγz^T = P(z)**

D'où, avec θ_L = (T−k−1)b(z−1)/(Tl) ≥ 0 et θ_H = (k+1)b(z−1)/(Tr) ≥ 0 :

- **γ = q + θ_L ≥ q**
- **γz^T = q + 1 + θ_H**
- **γz^T ≤ z(q+1) < 2(q+1)**
- **λ ≥ q**

Ces faits sont purement scalaires et indépendants de A.

## 3. Théorème structurel

**Hypothèses.** A est naturel, de masse n, et ν(A) ≤ λ + ε. On fixe les choix high(t,·) du fait (3). On note E_t ≥ 0 les excès entiers.

### Étape 1 (budget [compilé])

On a D·ε ≥ Σ_e A_e·défaut_{j(e)} + G·Σ_t E_t, avec G ≥ z − 1 ≥ 1/(2Tq) et D < 4m. Les deux termes sont positifs.

- **Excès nuls.** Si 8mTε·q < 1, alors Σ E_t < 1, donc E_t = 0.
- **Cellules hors couches nulles.** Si 16mT²q²ε < 1, alors toute cellule hors couches (A_e ≥ 1, défaut ≥ (z−1)² ≥ 1/(4T²q²)) donnerait une contradiction. Donc **A_e = 0 hors des couches k et k+1**.
- **Masses des couches.** On a mass_k + mass_{k+1} = n et k·mass_k + (k+1)·mass_{k+1} = TH. Donc mass_{k+1} = b et mass_k = a.
- **Sommes de groupes.** Les sommes high valent exactement H, donc les sommes low valent exactement lq.

### Étape 2 (état déficitaire)

Si les marges ne sont pas toutes q/q+1, il existe :
- soit un état low de marge M ≤ q−1 (sa moyenne vaut q) ;
- soit un état high de marge M ≤ q (sa moyenne vaut q+1).

### Étape 3 (gain exact à un mode) — le lemme dur

On fixe le mode t. On note ε_i = 1 si i est high, et on prend le test y_{s,i} = z^{ε_i}/D^{1/T}.

À y_{s≠t} fixé, l'objectif est **linéaire** en x_t : F(x_t) = Σ_i c_i x_{t,i}. Par Hölder, avec p = T/(T−1) :

**ν(A) ≥ max_{x≥0, Σx^T=1} ⟨c, x⟩ = ‖c‖_p** [votre gain exact à une coordonnée, compilé].

Comme A est porté par les couches k et k+1, on pose d0(i) et d1(i), les masses de couche passant par (t,i), et g_i = d0 + z·d1 = M_i + (z−1)·d1. Alors c_i = D^{−(T−1)/T}·z^{k−1}·z^{1−ε_i}·g_i.

On définit u_i = y_{t,i}^T = z^{Tε_i}/D ≥ 1/D > 1/(4m) et ρ_i = g_i/(γ·z^{Tε_i}). Alors :

- Σ_i u_i ρ_i = (Σ_i g_i)/(γD) = (a+zb)/(γD) = 1, puisque Σ_i d0 = a et Σ_i d1 = b.
- c_i = λ·y_{t,i}^{T−1}·ρ_i.

On en tire la **formule exacte** :

**ν(A)/λ ≥ ‖c‖_p/⟨c,y_t⟩ = (Σ_i u_i ρ_i^p)^{1/p}**, et ⟨c,y_t⟩ = λ.

**Écart de convexité.** Soit φ(ρ) = ρ^p − 1 − p(ρ−1) ≥ 0. On a Σ u φ(ρ) = Σ u ρ^p − 1. De plus, φ est décroissante sur [0,1] et φ″(ξ) = p(p−1)ξ^{p−2} ≥ p(p−1) sur ]0,1], car p ≤ 2. Si ρ_i ≤ 1 − δ avec δ ≤ 1, alors :

Σ u ρ^p ≥ 1 + y₀, avec y₀ = u_i·p(p−1)δ²/2 ≤ 1.

Ensuite, (1+y)^{1/p} ≥ 1 + log(1+y)/p ≥ 1 + y/(2p) pour y ≤ 1, et la fonction est monotone en y. Comme p − 1 = 1/(T−1) :

**ν(A) − λ ≥ λ·u_i·δ²/(4(T−1))**  (G)

**Bornes sur δ.** On utilise g ≤ z·M, γ ≥ q et γz^T ≥ q+1 (lemme S), R4, et γ ≤ γz^T < 2(q+1).

- **État low déficitaire :** γ − g ≥ q − z(q−1) = 1 − (q−1)(z−1) ≥ c_T.
- **État high déficitaire :** γz^T − g ≥ q + 1 − zq ≥ c_T.

Donc **δ ≥ c_T/(2(q+1)) ≥ c_T/(4q)**. Avec λ ≥ q et u_i > 1/(4m), (G) donne :

**ν(A) − λ ≥ c_T²/(256·m·(T−1)·q)**.

### Bilan et seuils

Le théorème vaut dès que les trois conditions suivantes sont satisfaites :
- 8mTqε < 1 ;
- 16mT²q²ε < 1 ;
- 256m(T−1)qε < c_T².

Avec ε = C/q³ (construction (2) [donné]), il suffit que q² > max(8mTC, 256m(T−1)C/c_T²) et q > 16mT²C.

**Remarques sur la preuve.**
- Les cellules nulles sont admises (ρ_i = 0 est permis) et u_i > 0 toujours. Aucune intériorité ou maximalité du point test n'est utilisée.
- Les signes positifs se traitent aussi. Si ρ_i ≥ 1 + δ avec δ ≤ 1, alors φ(1+δ) ≥ p(p−1)δ²·2^{p−2}/2 ≥ p(p−1)δ²/4. Ce cas est inutile, car l'état déficitaire existe toujours.
- La mise en garde « pas d'équilibre déduit de la stationnarité » est respectée. On ne suppose jamais ρ ≡ 1 : on minore quantitativement l'écart.

## 4. (B) Référence constante par couches, et arrondi

On fixe high = {1..r} dans chaque mode. Soit L_j la couche des cellules ayant j coordonnées high, N_j = C(T,j)·r^j·l^{T−j}, et c_j(t,i) = #{e ∈ L_j : e_t = i}. On a :

- Σ_i c_j(t,i) = N_j ;
- Σ_t Σ_{i high} c_j(t,i) = j·N_j ;
- c_j/N_j = (T−j)/(Tl) pour un état low, et j/(Tr) pour un état high.

**Définition.** C* = v_0·1_{L_k} + v_1·1_{L_{k+1}}, avec v_0 = a/N_k et v_1 = b/N_{k+1}. On a k+1 ≤ T, donc L_{k+1} ≠ ∅.

**Degrés de C*.** Pour un état low : τ⁰ = a(T−k)/(Tl) et τ¹ = b(T−k−1)/(Tl). La somme vaut Q(1)/(Tl) = q. Pour un état high : τ⁰ + τ¹ = TH/(Tr) = q+1. Avec le lemme S, on obtient g = γ·z^{Tε}, c'est-à-dire **KKT exact : Mrg_{t,i}(C*, y) = λ·y_{t,i}^T**.

**Lemme CW (AM-GM, élémentaire).** Soit y > 0 unitaire. Si Mrg_{t,i}(A,y) ≤ R·y_{t,i}^T pour tous t et i, alors ν(A) ≤ R.

*Preuve.* On pose w = (x/y)^T. L'inégalité AM-GM donne Π_t x_{t,e_t} ≤ Π_t y_{t,e_t}·(1/T)·Σ_t w_{t,e_t}. On somme sur e, puis on utilise Σ_i y^T·w = Σ_i x^T = 1. ∎

**Conséquence.** ν(C*) = λ : la borne ≤ vient de CW, la borne ≥ vient du test. Cela **ne requiert pas le fait (1)**.

**Symétrisation.** Elle est optionnelle, mais elle donne l'unicité de la référence invariante.

On définit G = (S_r × S_l)^T ⋊ S_T, agissant par (g·e)_t = σ_t(e_{π⁻¹(t)}), et (g·A)_e = A_{g⁻¹e}. Cette action préserve ν (on renomme les coordonnées et on permute les vecteurs) et préserve l'ensemble des marges q/q+1.

**Orbites = couches.** Soient e et e′ dans L_j, avec motifs S et S′ (|S| = |S′| = j). On prend π telle que π(S) = S′, puis σ_t envoyant e_{π⁻¹t} sur e′_t. C'est possible car r ≥ 1 et l ≥ 1, et S_r, S_l sont transitifs. L'argument vaut pour k = 0 et pour k = T−1.

**Unicité.** Soit A* un minimiseur relâché, aligné (marges q/q+1 par (1)). Sa moyenne Ā est G-invariante et vérifie ν(Ā) ≤ λ par convexité. L'identité de défaut réelle, avec Σ Ā·j = TH, donne Σ Ā·défaut ≤ 0. Donc Ā est porté par les couches k et k+1, avec masses a et b. Comme Ā est constant sur les orbites, **Ā = C***.

**Bornes inférieures.** k+1 est le plus petit entier > TH/n ≥ Tr/m, et Tr/m ∈ ℤ/m. Donc k + 1 − Tr/m ≥ 1/m, et comme TH/n = Tr/m + Trl/(mn) :

**a ≥ (n − Trl)/m** pour tout q.

Si n > Trl, alors k = ⌊Tr/m⌋. Deux cas :
- **Tr/m ∉ ℤ :** b ≥ n·frac(Tr/m) ≥ n/m ≥ q.
- **Tr/m = κ ∈ ℤ :** b = κ·l = Trl/m, qui est borné (cas stabilisé).

Pour q ≥ 2(Tl + m^T), on obtient ⌊v_j⌋ ≥ q/(2m^T) sur les couches dominantes : L_k toujours, et L_{k+1} si Tr/m ∉ ℤ.

**Lemme Box.** Soient des entiers L_i ≤ U_i et un entier S tel que Σ L ≤ S ≤ Σ U. Il existe alors des entiers d_i ∈ [L_i, U_i] avec Σ d = S. *Preuve :* récurrence, en incrémentant une coordonnée à la fois.

**Arrondi (sans divisibilité).** On pose L_{t,i} = ⌊v_1⌋·c_1(t,i) et U_{t,i} = M_{t,i} − ⌊v_0⌋·c_0(t,i). On a L ≤ τ¹ ≤ U et U − L < c_0 + c_1 ≤ m^{T−1}.

1. On applique Box aux B_t (somme (k+1)b), dans les intervalles entiers [max(Σ_hi L, b − Σ_lo U), min(Σ_hi U, b − Σ_lo L)]. Ces intervalles contiennent B*_t = Σ_hi τ¹.
2. On applique Box dans chaque mode pour obtenir d¹_{t,i} ∈ [L, U], avec Σ_hi d¹ = B_t et Σ_lo d¹ = b − B_t.
3. On définit les résidus ρ¹ = d¹ − ⌊v_1⌋c_1 ≥ 0 et ρ⁰ = M − d¹ − ⌊v_0⌋c_0 ≥ 0. Leurs sommes par mode valent s_1 = b − ⌊v_1⌋N_{k+1} et s_0 = a − ⌊v_0⌋N_k. Leurs moments high valent (k+1)s_1 et k·s_0.
4. La réalisation CP [donnée] fournit des tenseurs naturels R^j portés par L_j, de masse s_j < N_j.

On pose **A = ⌊v_0⌋·1_{L_k} + R⁰ + ⌊v_1⌋·1_{L_{k+1}} + R¹**. Ce tenseur a :
- la masse n ;
- des marges exactes q/q+1 ;
- des masses de couches a et b ;
- |A − C*|_∞ < m^T ;
- |d¹ − τ¹| < m^{T−1}.

## 5. (A) Coercivité explicite

On pose w = (x/y)^T = 1 + v. La contrainte unitaire impose Σ_i P_{t,i}·v_{t,i} = 0, avec P = y^T ≤ 1. On a :
- E(A,y,x) = Σ_e α_e·Σ_{(s,t)} (v_{s,e_s} − v_{t,e_t})², avec α_e = A_e·Π y ≥ A_e/D ;
- Σ(x^T − y^T)² = Σ P²v² ≤ Σ v².

**Lemme Poincaré discret.** Soit Γ un graphe sur N sommets, connexe, de diamètre ≤ d. On suppose Σ_{i∈mode 1} P_{1,i}·v_{1,i} = 0, où P est une probabilité. Alors :

**Σ v² ≤ 2dN(N+1)·Q_Γ(v)**, où Q_Γ(v) = Σ_{arêtes} (Δv)².

*Preuve.* On fixe c = v_{x₀}. Par Cauchy-Schwarz le long d'un chemin, (v_x − c)² ≤ d·Q, donc Σ(v_x − c)² ≤ NdQ. Ensuite c = Σ_i P_{1,i}(c − v_{1,i}), donc c² ≤ Σ(v_x − c)² par Jensen. Enfin Σv² ≤ 2Σ(v−c)² + 2Nc². ∎

**Arêtes.** Chaque cellule e d'une couche dominante relie (s,e_s) et (t,e_t) pour s ≠ t. Une couche L_j complète contient :
- des arêtes **LH** (low(s,·) – high(t,·), s ≠ t) si 1 ≤ j ≤ T−1, car il faut j−1 ∈ [0, T−2] high parmi les autres modes ;
- des arêtes **LL** si j ≤ T−2 ;
- des arêtes **HH** si j ≥ 2.

**Connexité.** On prend N = Tm et d = 3.

- **T ≥ 3, k ≥ 1 :** L_k seule, y compris dans le cas stabilisé. Le graphe LH complet entre modes distincts est connexe :
  - L–L de modes quelconques : distance 2, via un high d'un troisième mode ;
  - H–H : distance 2 ;
  - L–H de modes distincts : distance 1 ;
  - L–H du même mode : distance 3.
- **T ≥ 3, k = 0 :** on a Tr < m, donc Tr/m ∉ ℤ et L_1 est dominante. L_1 contient les arêtes LH, et le même argument s'applique.
- **T = 2, k = 0 :** les deux couches L_0 (LL) et L_1 (LH) sont dominantes. Diamètre 3.
- **T = 2, k = 1, 2r > m :** L_1 (LH) donne deux composantes, {H1, L2} et {L1, H2}. Mais 2r/m ∉ ℤ, donc L_2 (HH) est dominante, avec b ≥ q. Elle les relie, et le diamètre vaut 3.
- **Exception T = 2, m = 2r :** on a b = r, et L_2 est éparse.
  - Le noyau approché v = (α sur {H1, L2}, −α sur {L1, H2}) ne viole la contrainte que d'un facteur 2π − 1 = (z²−1)/(1+z²) = O(1/q).
  - **La coercivité d'ordre q est donc fausse dans ce cas.** C'est un vrai contre-exemple à un énoncé de coercivité uniforme.

**Constantes.** Soit A_min ≥ q/(2m^T) le minimum de A sur les couches dominantes. On a B = 4m (car w ≤ 1/y^T ≤ D < 4m) et 8BT²γ = A_min/(6DTm(Tm+1)). D'où :

**γ ≥ q/(1536·m^{T+3}·T³·(Tm+1))**

**Résidu.** Les marges de A sont exactes, donc :

Mrg_{t,i}(A,y) − λy^T = z^k(z−1)(d¹ − τ¹)/D, et |…| < 2m^{T−2}/((T−1)q).

Votre théorème de courbure [compilé] donne alors, en prenant R = λ et sachant que eval(A,y) = λ :

**ν(A) ≤ λ + 1536·T⁴·(Tm+1)·m^{3T} / ((T−1)²·q³)**

Ceci démontre (2), hors exception, pour n > Trl et q ≥ 2(Tl + m^T).

**Exception T = 2, m = 2r (construction exacte).** On a k = 1 pour tout q, a = 2rq et b = r. On prend A = [[P₀, B], [B′, 0]], où :
- P₀ est une matrice de permutation r×r ;
- B et B′ sont des matrices r×r naturelles dont toutes les lignes et colonnes somment à q (par exemple Σ_{s<q} cyc^s).

Alors d¹(low) = 0 = τ¹ et d¹(high) = 1 = τ¹. Le KKT est donc exact, et le lemme CW donne **ν(A) = λ**, donc M_q = λ.

## 6. Découpage Lean proposé

Notation : ✓ = compilé selon vous ; ◇ = à écrire, algèbre ou calcul élémentaire.

1. ◇ `PQ_at_one` : P(1) = TH et Q(1) = Tlq.
2. ◇ `PQ_ratio_mono` : numérateur de la dérivée = abT.
3. ◇ `zT_ge`, `zTm1_lt` (R1, R2, avec les deux cas de stricte inégalité), `z_sub_one_bounds`, `zT_lt_four`, `D_bounds`.
4. ◇ `q_z_le_T2` (R4, cas k = 0 et k = 1).
5. ◇ `gamma_identities` (lemme S).
6. ✓ budget de défaut, défaut ≥ (z−1)², raccourci sécante. ◇ `excess_zero`, `offlayer_zero`, `layer_masses`.
7. ◇ `deficient_state_exists`.
8. ◇ `rho_low_bound`, `rho_high_bound`.
9. ✓ gain exact à une coordonnée. ◇ `holder_ratio_eq` : ‖c‖_p/⟨c,y⟩ = (Σ uρ^p)^{1/p}.
10. ◇ `pow_gap_one_coord` et `rpow_inv_lower`.
11. ◇ `structure_theorem`, avec seuils explicites.
12. ◇ `layer_counts`, `Cstar_kkt`, `cw_amgm`, `Cstar_norm_eq`. Puis, optionnels, `orbit_eq_layer` et `average_eq_Cstar`.
13. ◇ `box_integer`, `residual_tables`. Puis réalisation CP [donnée] et `rounding_close`.
14. ◇ `graph_poincare`, `LH_edges`, `dominant_connected` (quatre cas), `coercivity`, `residual_bound`.
15. ✓ théorème de courbure. ◇ `construction_q3`.
16. ◇ `exceptional_T2` : KKT exact plus CW.

## 7. Hypothèses résiduelles et cas spéciaux

- **Dépendance du théorème structurel.** Il ne dépend que de ε_q = o(q⁻²), de z > 1 et de l'unicité de la racine. Il ne dépend ni de ν(C*) = λ ni de la valeur du relâché.
- **Seuil de stabilisation de k.** La condition n > Trl garantit k = ⌊Tr/m⌋ dans tous les cas, puisque 1 − frac ≥ 1/m.
- **Cas stabilisé, Tr/m = κ ∈ ℤ.**
  - Si T ≥ 3, κ ∈ [1, T−1], et L_k seule est connexe. La couche supérieure (b = κl) n'intervient que dans le résidu, qui reste O(1/q).
  - Si T = 2, c'est le cas m = 2r : la coercivité est fausse, mais la construction exacte s'applique.
- **Points à vérifier dans vos énoncés compilés.**
  - **Somme sur les paires dans E.** Ma borne vaut que E somme sur les paires ordonnées ou non ordonnées.
  - **Liberté du paramètre R** dans le théorème de courbure. Ici R = λ = eval(A,y).
- **Constantes.** Elles ne sont pas optimisées. L'exposant m^{3T} est grossier, mais il est fixe pour m et T donnés.
