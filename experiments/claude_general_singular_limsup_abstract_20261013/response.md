# Borne supérieure (limsup) pour q³(M_q − λ_q) : preuve par lemmes et plan Lean

Ce texte est un plan analytique à contre-vérifier. Il ne prétend à aucune nouveauté. Tout ce qui est marqué **(importé)** est repris tel quel de votre énoncé et n'est pas redémontré.

**Résumé**

- Les étapes 1 à 5 sont correctes, sous les hypothèses explicitées ci-dessous.
- L'étape 1 vaut sous une hypothèse plus faible que la vôtre : seule la **connexité du graphe de supp B** est utilisée. Aucune constante de coercivité n'intervient, et la rationalité de B n'est pas nécessaire.
- La route via w_q est valide, mais elle centre selon π et non selon U. Elle n'est pas nécessaire pour la borne supérieure.
- Un seul point peut réellement casser l'identification avec Φ(B,δ) : la convention des degrés GH (Lemme 1.1, alerte A1).
- Le format exceptionnel est exactement T=2, m=2r. Il se règle par la caractérisation ‖A‖ = λ_q ⇔ δ = 0.

---

## 0. Notations et hypothèses explicites

**Format.** m, T ≥ 2, 0 < r < m, p = r/m, k = ⌊Tr/m⌋ ≤ T−1, h = Tr − km, β = h/m.

**Configuration.** On fixe `high` = (high_t), avec |high_t| = r. Pour une cellule e, ν(e) = #{t : e_t ∈ high_t}. Les sommets sont 𝒱 = {(t,i)}, avec N = mT.

**Couches.** a_q = (m−h)q − r(T−k−1) est la masse de la couche k, et b_q = hq + r(T−k) celle de la couche k+1.

**Hypothèses importées.**

- **(H1)** z_q > 1 maximise φ_q(z) = (a_q z^k + b_q z^{k+1})/(r z^T + m − r) sur ]0,∞[. On a λ_q = φ_q(z_q) et q(z_q − 1) → c = g/V.
  - On fixe q_Z tel que, pour q ≥ q_Z : 1 < z_q ≤ 2 et q(z_q − 1) ≤ c + 1.
  - L'existence de q_Z découle de la convergence ; ce seuil n'est pas calculé.
- **(H2) Référence.**
  - ω_q = 1/(r z_q^T + m − r), y_{t,i} = Y_hi = z_q ω_q^{1/T} si i ∈ high_t, et Y_lo = ω_q^{1/T} sinon.
  - Pour A structuré (marges q+1/q, support dans les couches k et k+1, masses a_q, b_q) : F_A(y_q) = ω(a z^k + b z^{k+1}) = λ_q.
- **(H3)** Minoration universelle et extraction, telles qu'énoncées.
- **(H4)** Données de recovery H = P·B0 et K = P·M·B, toutes deux naturelles.

**Notations de travail.**

- π_{t,i} = y_{t,i}^T, donc Σ_i π_{t,i} = 1.
- w_e = A_e ∏_t y_{t,e_t} = A_e ω z^{ν(e)}.
- W_{t,i} = Σ_{e_t=i} w_e et R = W − λπ.
- d^lo_{t,i}(A) = Σ_{e_t=i, ν(e)=k} A_e.
- J_B(x) = −(c/T)⟨δ,x⟩ − (m/(2T²)) Q_B(x), et Φ(B,δ) = sup_U J_B ∈ [0,+∞] (car J_B(0) = 0).

---

## 1. Borne supérieure pour B à support connexe

### Lemme 1.1 (résidu exact et vrais degrés GH)

**Énoncé.** Sous (H1) et (H2), pour tout A structuré, on pose :

- d^GH_hi(q) = k·a_q/(T r),
- d^GH_lo(q) = (T−k)·a_q/(T(m−r)),
- δ = d^lo − d^GH.

On a alors **exactement** :

R_{t,i} = −ω z^k (z−1) δ_{t,i}.

De plus :

- (i) δ est centré dans chaque mode (le centrage est automatique) ;
- (ii) ⟨δ, τ*⟩ = 0, où τ*_{t,i} = 1_{i∈high_t} − p ;
- (iii) si δ est constant le long d'une suite, q·R → −(c/m)δ.

**Preuve.**

1. Par le calcul de couches, W_{t,i} = ω z^k [z μ_{t,i} − (z−1) d^lo_{t,i}], où μ est la marge.
   - Comme μ et λπ ne dépendent que du type, on obtient R = −ω z^k (z−1)(d^lo − d*), avec d* constant par type.
2. Première équation sur (d*_hi, d*_lo).
   - Σ_i W_{t,i} = F_A(y) = λ = Σ_i λπ_{t,i}, donc Σ_i R_{t,i} = 0.
   - Comme Σ_i d^lo_{t,i} = a_q, on obtient r d*_hi + (m−r) d*_lo = a_q.
3. Seconde équation.
   - Σ_t Σ_{high_t} R = 0 équivaut à z·(log φ)'(z) = 0, c'est-à-dire au théorème de Fermat en z_q, point intérieur pour une fonction lisse d'une variable.
   - Comme Σ_t Σ_{high_t} d^lo = k·a_q, on obtient T r d*_hi = k a_q.
4. Le système est inversible, donc d* = d^GH.
5. Pour (iii) : ω → 1/m, z^k → 1 et q(z−1) → c. ∎

> **Alerte A1.** Les degrés GH qui rendent R proportionnel au profil sont forcés. Ils contiennent le terme constant −r(T−k−1) de a_q.
>
> - Si vos « degrés GH finis » diffèrent de ceux-ci par un vecteur constant par type (g_hi, g_lo) avec g_hi ≠ g_lo, votre δ diffère du vrai par (g_hi − g_lo)·τ*.
> - Dans ce cas, le terme linéaire de **la borne supérieure** est P_⊥δ (projection orthogonale à τ*), et non δ.
> - Exemple : si l'on prend d^GH = q·(degrés de B), on obtient g_hi − g_lo = −(T−k−1)h/(T(m−r)). Ce terme est non nul dès que h > 0 et k < T−1.
> - **Test à faire sur votre famille finie : ⟨δ,τ*⟩ = 0 pour tout profil.** Votre minoration (H3) doit utiliser la même convention.

### Lemme 1.2 (identité de défaut ★, bords inclus)

**Énoncé.** Soient A ≥ 0, y > 0 avec Σ_i R_{t,i} = 0, et x ≥ 0 avec Σ_i x_{t,i}^T = 1. On pose u = x/y, v = u^T et Δ_T(v_e) = (1/T)Σ_t v_{t,e_t} − ∏_t u_{t,e_t} ≥ 0. Alors :

F_A(x) − λ = (1/T) Σ_{t,i} R_{t,i}(v_{t,i} − 1) − Σ_e w_e Δ_T(v_e),

avec la contrainte linéaire Σ_i π_{t,i} v_{t,i} = 1.

**Preuve.** On a F_A(x) = Σ_e w_e ∏_t u_{t,e_t}. Par ailleurs Σ_e w_e·(1/T)Σ_t v_{t,e_t} = (1/T)Σ_{t,i} W v = λ + (1/T)Σ R v. On conclut avec Σ_i R = 0. ∎

Aucune hypothèse d'intériorité n'est faite : v = 0 est autorisé.

### Lemme 1.3 (défaut par paire)

**Énoncé.** Pour u ∈ [0,∞)^T et s ≠ t : Δ_T ≥ (1/T)(√v_s − √v_t)².

**Preuve.**

1. On remplace u_s et u_t par √(u_s u_t). Le produit ∏ est inchangé.
2. La somme (1/T)Σ v baisse exactement de (1/T)(√v_s − √v_t)².
3. On applique AM-GM à la nouvelle famille. ∎

### Lemme 1.4 (chemin)

**Énoncé.** Soit G un graphe connexe sur 𝒱. Si |ψ_a − ψ_b| ≤ D sur chaque arête, alors |ψ_a − ψ_b| ≤ (N−1)D pour tous a, b.

**Preuve.** Il existe un chemin de longueur au plus N−1 ; on télescope. ∎

### Proposition 1.5 (localisation de tout le sur-niveau, bords inclus)

**Hypothèses.**

- (H1) et (H2) ;
- A structuré, de profil δ ;
- B ≥ 0 réel, avec S = supp B ;
- G_S connexe, où (s,e_s) ~ (t,e_t) pour e ∈ S et s ≠ t ;
- |A − qB|_∞ ≤ C_off.

**Constantes explicites.**

| Constante | Définition / borne |
|---|---|
| π_min | ≥ 1/(m 2^T) |
| ψ_max | ≤ (m 2^T)^{1/2} |
| C_R | 2^T (c+1)\|δ\|_∞ / m |
| b_min | min_S B |
| q_2 | 2 C_off / b_min |
| C_D | 2^{T+2} m N(N−1) ψ_max C_R / b_min |
| C_loc | 3(N−1)C_D + (N−1)² C_D² |
| q_3 | max(q_Z, q_2, 1, √(6 C_loc)) |

**Énoncé.** Pour q ≥ q_3, tout x admissible avec F_A(x) ≥ λ_q vérifie :

- |√v − 1|_∞ ≤ C_loc/q² ;
- |ξ|_∞ ≤ 3C_loc/q² ≤ 1/2, où ξ = v − 1 ;
- ‖x − y_q‖_∞ ≤ 3C_loc/q².

En particulier, cela vaut pour **tout** maximiseur. Leur existence n'est même pas requise.

**Preuve.** On pose ψ = √v.

1. **Minoration du défaut.** On retire de ★ les cellules hors S : leur contribution w_eΔ est positive, ce qui va dans le bon sens pour une majoration.
   - Sur S, pour q ≥ q_2 : A_e ≥ qB_e/2, donc w_e ≥ q b_min/(2^{T+1}m).
   - Soit D l'oscillation maximale de ψ sur une arête de G_S. Par 1.3 : Σ_S w Δ ≥ q b_min D²/(2^{T+1} m T).
2. **Majoration du terme linéaire.** On choisit c₀ = ψ_{a₀}. Comme Σ_i R = 0, on a Σ R(v − 1) = Σ R(ψ − c₀)(ψ + c₀).
   - Par 1.4 et |R| ≤ C_R/q, ce terme est au plus (1/T)·N·(C_R/q)·(N−1)D·2ψ_max.
3. **Bilan.** On obtient 0 ≤ (C₁/q)D − (C₂ q)D², donc D ≤ C_D/q².
4. **Normalisation.** La contrainte Σ_i π ψ² = 1 donne |c₀ − 1| ≤ 2D' + D'², avec D' = (N−1)D.
5. **Retour à x.** On utilise |u − 1| ≤ |u^T − 1| pour u ≥ 0 et y ≤ 1. ∎

Aucun développement de Taylor et aucune stationnarité ne sont utilisés.

### Lemme 1.6 (défaut cubique local)

**Énoncé.** Si |ξ|_∞ ≤ 1/2, alors :

Δ_T(1+ξ) ≥ (1/(2T²)) Σ_{s<t}(ξ_s − ξ_t)² − 5|ξ|_∞³.

**Preuve.** On utilise des inégalités élémentaires en une variable :

1. log(1+ξ) ≤ ξ − ξ²/2 + |ξ|³/3 pour ξ > −1. On l'obtient par la dérivée.
2. e^u ≤ 1 + u + u²/2 + |u|³ pour |u| ≤ 1.
3. On applique 2 à u = ξ̄ − m₂/2 + m₃/3. On a |u| ≤ 3/4 et u² ≤ ξ̄² + (5/2)|ξ|³.
4. On conclut avec l'identité m₂ − ξ̄² = T^{−2} Σ_{s<t}(ξ_s − ξ_t)². ∎

### Théorème 1 (borne supérieure)

**Hypothèses.** Celles de la Proposition 1.5. On suppose de plus que la suite structurée A_n, prise en q = q₀ + Pn, a un profil δ **exactement constant** et un offset borné.

**Énoncé.**

1. Pour tout réel Φ₀ ≥ sup_U J_B et tout q ≥ q_3 :
   q³(‖A_n‖ − λ_q) ≤ Φ₀ + C_err/q + C_lin·ε_q,
   - où ε_q = |q ω_q z_q^k (z_q − 1) − c/m|·|δ| tend vers 0 ;
   - et où C_err est un polynôme explicite en (m, T, c, |δ|, C_off, b_min, |B|, C_loc).
2. Par conséquent, limsup q³(‖A_n‖ − λ_q) ≤ Φ(B,δ).
3. Avec (H3), on a l'égalité de la limite.

**Preuve.**

1. **Cas trivial.** Si F(x) < λ, le résultat est immédiat car Φ₀ ≥ 0.
2. **Mise en forme.** Sinon, x est localisé. On applique ★ restreint à S, puis 1.6, et on pose ζ = q²ξ (borné).
3. **Bilan des termes.**

| Terme | Ordre | Contribution après ×q³ |
|---|---|---|
| (1/T)ΣRξ | q^{−1}·q^{−2} | (1/T)Σ(qR)ζ |
| Σ_S w_e·(quad.) | q·q^{−4} | (1/(2mT²))Q_B(ζ) |
| Reste cubique | λ·q^{−6} | O(q^{−2}) |
| w_e − qB_e/m = O(1) (offset, et mωz^ν − 1 = O(1/q)) | 1·q^{−4} | O(q^{−1}) |
| qR + (c/m)δ | ε_q | O(ε_q) |

4. **Centrage.** On a Σ_i π ζ = 0 : c'est un centrage selon π, pas selon U. On pose ζ' = P_U ζ.
   - Pour la partie forme, l'écart est |ζ − ζ'| ≤ |mπ − 1|_∞|ζ| = O(1/q), ce qui donne Q_B(ζ) ≥ Q_B(ζ') − O(1/q).
   - Pour la partie linéaire, ⟨δ,ζ⟩ = ⟨δ,ζ'⟩, car δ est centré.
5. **Changement de variable.** Avec ζ' = m·x :
   (1/m)[−(c/T)⟨δ,ζ'⟩ − Q_B(ζ')/(2T²)] = J_B(x) ≤ Φ₀.
6. **Conclusion.** On passe au sup sur x (csSup_le). ∎

**Facteurs.**

- Le facteur m de Φ provient de w_e ≈ qB_e/m, puis du changement de variable ζ' = m x, par homogénéité.
- Pour B coercif : Φ = (c²/(2m))⟨δ, (G_B|_U)^{−1} δ⟩. Cette formule n'est qu'une remarque ; elle n'est pas utilisée.

### 1.8 Vérification de votre route par w_q

**Ce qui est correct.**

- Après localisation, on a s_t = Σπu = 1 + O(q^{−4}). En effet Σπu^T = 1, d'où Σπ(u−1) = O(|u−1|²).
- On en déduit w_q = q²(u − 1) + O(q^{−2}) et ζ = T w_q + O(q^{−2}).
- Le test limite correspondant est donc x = (T/m)·P_U w_q + O(1/q).

**Ce qui est inexact.**

- Le « centrage exact » obtenu est un centrage selon π, pas selon U.
- s_t ne sert pas à localiser : il ne devient proche de 1 qu'*après* la localisation.

**Ce qui est inutile pour la borne supérieure.** Représenter le maximiseur comme un vrai test normalisé n'est utile que côté minoration.

### Corollaire 1.9 (maximiseurs)

**Énoncé.** Si G_B est connexe (donc Q_B coercif sur U), tout maximiseur vérifie :

x_q = y_q ∘ (1 + (m/(T q²)) x* + o(q^{−2})), avec x* = argmax_U J_B.

**Preuve.**

- J_B(x*) − J_B(x) = (m/(2T²)) Q_B(x − x*).
- Combiné à la limite exacte du Théorème 1, cela force ζ'_q/m → x*. ∎

---

## 2. Régularisation sans pseudo-inverse

On pose B_η = (1−η)B + ηB0. B_η est admissible (combinaison convexe) et Q_{B_η} = (1−η)Q_B + ηQ_{B0} ≥ (1−η)Q_B.

### Lemme 2.1 (inégalité ponctuelle)

**Énoncé.** Pour η ∈ [0,1[ et x ∈ U :

J_{B_η}(x) ≤ J_B((1−η)x)/(1−η).

**Preuve.**

1. On part de J_{B_η}(x) ≤ −(c/T)⟨δ,x⟩ − (1−η)(m/(2T²))Q_B(x).
2. On calcule J_B((1−η)x) = (1−η)[−(c/T)⟨δ,x⟩ − (1−η)(m/(2T²))Q_B(x)].
3. U est stable par homothétie, ce qui conclut. ∎

### Corollaire 2.2

1. **Encadrement.** Φ(B_η,δ) ≤ Φ(B,δ)/(1−η) pour tout η.
2. **Minoration.** Pour x fixé, J_{B_η}(x) → J_B(x), car c'est une fonction affine de η. Le sup d'une famille de fonctions continues est s.c.i., donc liminf Φ(B_η) ≥ Φ(B).
3. **Convergence.** Il en résulte Φ(B_η,δ) → Φ(B,δ), sans inverser Q.

**Cas particuliers.**

- **Φ = +∞.** La borne supérieure est vide ; ce cas est sans intérêt.
- **Φ = 0.** Alors Φ(B_η) = 0 pour tout η. De plus, Φ(B,δ) = 0 ⇔ δ = 0 : si δ ≠ 0, le test x = −εδ donne J > 0 pour ε petit.

Aucune hypothèse h > 0 ni aucune connexité n'est imposée à B.

---

## 3. Approximation rationnelle

### Système de contraintes

- **Variables.** B_e pour e dans les couches k et k+1.
- **Équations rationnelles.**
  - marges Σ_{e_t=i} B_e = 1 ;
  - degrés inférieurs ℓ_hi = k(m−h)/(Tr) et ℓ_lo = (T−k)(m−h)/(T(m−r)) ;
  - B_e = 0 hors de J := supp B ∪ supp B0.
- **Espace affine.** On note 𝒜_J l'ensemble des solutions. Il est **défini sur ℚ** et contient un point rationnel explicite, B0. C'est ce qui justifie la densité.
- **Contre-exemple de densité.** Dans un espace affine non défini sur ℚ, la densité est fausse : {x₁ = √2 x₂} ∩ ℚ² = {0}.

### Lemme 3.1 (élimination)

**Énoncé.** Soit E ∈ ℚ^{p×d}, f ∈ ℚ^p et b ∈ ℝ^d avec Eb = f. Alors pour tout ε > 0, il existe b' ∈ ℚ^d avec Eb' = f et |b' − b|_∞ < ε.

**Preuve.** Récurrence sur d.

1. **Cas d'une colonne nulle.** Si la colonne d est nulle, b_d est libre. On l'approche par un rationnel.
2. **Cas d'un coefficient non nul.** Sinon, on choisit E_{jd} ≠ 0 et on exprime b_d comme forme ℚ-affine des b_{<d}.
   - On substitue dans les autres lignes ; on obtient un système rationnel en d−1 variables.
   - On applique la récurrence, puis on reconstruit b'_d.
   - La reconstruction est lipschitzienne, ce qui contrôle l'écart. ∎

### Proposition 3.2

**Énoncé.** Soit B admissible réel (éventuellement singulier) et θ ∈ ]0,1[. Il existe B' rationnel admissible tel que :

- supp B' = J ;
- J_{B'}(x) ≤ J_B((1−θ)x)/(1−θ) pour tout x ∈ U ;
- par conséquent Φ(B',δ) ≤ Φ(B,δ)/(1−θ).

**Preuve.**

1. On choisit η avec (1−η)² ≥ 1−θ. Comme B_η > 0 sur J, on applique 3.1 au système sur J avec ε = η·min_J B_η.
2. On obtient (1−η)B_η ≤ B' cellule par cellule, donc Q_{B'} ≥ (1−η)Q_{B_η}.
3. On compose deux fois l'inégalité 2.1. ∎

**Données de recovery.** On prend M = dénominateur commun de B', de sorte que K = P·M·B' est naturel.

---

## 4. Coercivité de B0 et format exceptionnel

### Lemme 4.1 (coercivité ⇔ connexité)

**Énoncé.** Pour B admissible, Q_B est coercif sur U si et seulement si G_B est connexe.

**Preuve.**

1. Q_B(x) = 0 ⇔ x est constant sur chaque composante. Il n'y a pas de sommet isolé, car toutes les marges valent 1.
2. Pour une composante C, la marge donne |C ∩ mode t| = masse(C), indépendamment de t.
3. La condition x ∈ U se réduit donc à **une seule** équation Σ_C x_C·masse(C) = 0.
4. Le noyau est de dimension #composantes − 1. ∎

**Remarque.** Le Théorème 1 n'utilise que la connexité, via le Lemme 1.4 ; aucune constante θ n'est nécessaire.

### Lemme 4.2 (B0 explicite et sa connexité)

**Valeurs de B0.** On note N_j = C(T,j) r^j (m−r)^{T−j}. Alors :

- B0 vaut (m−h)/N_k sur la couche k ;
- B0 vaut h/N_{k+1} sur la couche k+1.

**Vérification des contraintes.**

| Contrainte | Calcul | Valeur |
|---|---|---|
| Marge haute | (mk+h)/(Tr) | 1 |
| Marge basse | (m(T−k)−h)/(T(m−r)) | 1 |
| Degrés inférieurs | — | ℓ_hi, ℓ_lo |

**Énoncé.** G_{B0} est connexe si et seulement si (T,m) ≠ (2,2r).

**Preuve.** Dans la couche j, avec s ≠ t, on a :

- une arête bas–bas si et seulement si j ≤ T−2 ;
- une arête haut–bas si et seulement si 1 ≤ j ≤ T−1 ;
- une arête haut–haut si et seulement si j ≥ 2.

On distingue ensuite les cas :

1. **T ≥ 3 et k ≥ 1.** La couche k contient H_s–L_t pour tous s ≠ t. Le chemin H₁–L₂–H₃–L₁–H₂ relie tout.
   - Ce cas couvre h = 0 et k = T−1.
2. **k = 0.** Alors h = Tr > 0. La couche 0 relie tous les sommets bas. La couche 1, active, relie chaque haut à des bas.
3. **T = 2, k = 1, h > 0.** La couche 2 relie H₁ et H₂, ce qui joint les deux composantes {H₁, L₂} et {L₁, H₂}.
4. **T = 2, k = 1, h = 0.** On a alors m = 2r, et le graphe est **déconnecte**. Le vecteur noyau x_K vaut ±1 sur les deux composantes ; il est centré car r = m−r. ∎

**Conséquence.** Hors format exceptionnel, tout B' positif sur supp B0 est à support connexe. L'hypothèse de l'étape 1 est donc automatique.

### Lemme 4.3 (caractérisation exacte, tout format)

**Énoncé.** Pour A structuré et z_q > 1 : ‖A‖ = λ_q ⇔ δ(A) = 0.

**Preuve.**

1. **(⇐)** Si δ = 0, alors R = 0. Par ★, F ≤ λ partout ; et F(y) = λ.
2. **(⇒)** On choisit v = 1 + εR/π, qui est π-centré.
   - On a Δ(1+η) ≤ |η|² pour |η| ≤ 1/2, car log(1+η) ≥ η − η².
   - Par ★ : F − λ ≥ (ε/T)ΣR²/π − λε²|R/π|²_∞ > 0 pour ε petit. ∎

### Format exceptionnel T=2, m=2r

**Paramètres.** k = 1, h = 0, a_q = 2rq.

**Degrés GH.** d^GH_hi = d^GH_lo = q, qui sont **entiers**.

**Tenseur explicite.** A = [[I_r, qI_r], [qI_r, 0]] vérifie :

- marges (q+1, q) ;
- masse de la couche 2 égale à r ;
- δ = 0.

Par 4.3, ‖A‖ = λ_q. On retrouve ainsi M_q = λ_q pour tout q ≥ 1, et tous les minimiseurs ont δ = 0.

**Structure de tout B admissible.**

- ℓ_hi = 1 = marge, donc tout B admissible n'a aucune masse en couche 2.
- Tout B admissible est donc déconnecté.
- De plus ⟨δ, x_K⟩ = 4 Σ_{H₁} δ = 0 identiquement : le total du bloc haut–bas vaut rq. Donc Φ < ∞.

**Ce qui n'est pas affirmé.** Le Théorème 1 n'est **pas** affirmé dans ce format pour δ ≠ 0 : la direction x_K n'est pas contrôlée à l'échelle q^{−2} par la masse principale.

**Pourquoi c'est sans conséquence.**

- La limite de classe vaut 0.
- Elle est égale à Λ = 0, car Φ ≥ 0 et Φ(B,0) = 0.
- Le profil optimal δ = 0 est unique : V(δ) > 0 pour δ ≠ 0, puisque Q_B ≤ C|x|² uniformément sur l'ensemble admissible compact, ce qui donne V(δ) ≥ c²|δ|²/(2mT²C).

---

## 5. Recovery, transport et conclusion de classe

### Lemme 5.1 (contrôle des données H, K)

**Hypothèses.** P·B0 ∈ ℕ^cells, M·P·B ∈ ℕ^cells, et une graine A0 structurée avec la **même** configuration `high` que B0 et B.

**Énoncé.** Pour tout n, A_n = A0 + (n mod M)H + ⌊n/M⌋K vérifie :

1. A_n ≥ 0, comme somme de termes positifs ;
2. marges q+1/q, car H a des marges P et K des marges PM ;
3. support dans les couches k et k+1 ;
4. masses de couches : la couche k de H vaut P(m−h) = a_{q+P} − a_q, et la couche k+1 vaut Ph = b_{q+P} − b_q ;
5. profil identique : d^lo(H) = Pℓ, d^lo(K) = PMℓ, et d^GH(q+P) − d^GH(q) = Pℓ, car a_q est affine de pente m−h ;
6. offset borné : A_n − qB = (A0 − q₀B) + (n mod M)·P·(B0 − B).

Toutes ces vérifications sont de l'arithmétique linéaire cellule par cellule.

### Lemme 5.2 (transport d'orientation)

**Énoncé.** Pour σ = (σ_t), une permutation indépendante dans chaque mode :

- ‖σ·A‖ = ‖A‖ ;
- y_q se transporte en la référence associée à σ(high) ;
- d^lo, d^GH, δ, B, U, Q_B et J_B sont covariants ;
- Φ(σB, σδ) = Φ(B,δ).

Ce transport est **indispensable**, mais seulement parce que H et K sont construits pour des configurations `high` identiques. Aucun transport de graine entre classes n'est nécessaire.

### Théorème 5.3 (limite de classe)

**Cadre.** Soit P une période *suffisante*, c'est-à-dire P·B0 entier, plus toute condition de votre construction de H. Soit 𝒬 = {q ≡ q₀ mod P}.

**Définitions.**

- Δ(𝒬) est l'ensemble des profils, en orientation canonique, qui possèdent une graine q₁ ∈ 𝒬 avec q₁ ≥ 2mT.
- V(δ) = inf_{B admissible} Φ(B,δ).

**Énoncé.** lim_{q∈𝒬} q³(M_q − λ_q) = min_{δ∈Δ(𝒬)} V(δ) =: Λ(𝒬).

**Preuve.**

1. **Minoration.** On prend une sous-suite qui réalise la liminf.
   - Le minimiseur en q est une graine de son propre profil, donc ce profil appartient à Δ(𝒬).
   - On extrait (B,δ) avec δ constant, ce qui est possible car la famille est finie.
   - (H3) donne liminf ≥ Φ(B,δ) ≥ Λ.
2. **Majoration.** Soit δ* un argmin.
   - V(δ*) < ∞, car Λ ≤ C par la minoration.
   - Pour θ > 0, on choisit B avec Φ ≤ V + θ.
   - On applique 3.2 pour obtenir B', puis 4.2 (connexité), puis 5.2 et 5.1 sur la graine de δ* dans 𝒬, puis le Théorème 1.
   - Comme M_q ≤ ‖A_n‖ pour **tout** q ∈ 𝒬 avec q ≥ q₁, on obtient limsup ≤ (V + θ)/(1 − θ).
   - On conclut avec θ → 0. ∎

### 5.4 Périodes

- Les périodes suffisantes sont exactement les multiples de P₀ = ppcm(N_k/pgcd(N_k, m−h), N_{k+1}/pgcd(N_{k+1}, h)). Le second facteur n'intervient que si h > 0.
- La fonction L(q) = Λ(classe de q) est bien définie indépendamment de la période suffisante choisie : deux choix donnent la même limite sur l'intersection des classes.
- Ses périodes forment un sous-groupe de ℤ qui contient P₀. Sa période minimale **divise** P₀ et peut être strictement plus petite ; aucune égalité n'est affirmée.
- La limite globale lim_q existe si et seulement si L est constante.
- Corollaire de 4.3 : Λ(𝒬) = 0 ⇔ 0 ∈ Δ(𝒬).

---

## 6. Points à contre-vérifier

| Point | Statut | Action |
|---|---|---|
| A1 | Convention GH | Tester ⟨δ,τ*⟩ = 0 sur la famille finie ; sinon remplacer δ par P_⊥δ dans les deux bornes. |
| A2 | Hypothèses de l'étape 1 | Seules la connexité de supp B et un offset borné sont nécessaires. « Positif sur B0 » sert seulement à garantir la connexité (4.2). |
| A3 | Route w_q | Valide, avec un centrage selon π et le facteur x = (T/m)P_U w. Inutile pour la majoration. |
| A4 | Format exceptionnel | Étape 1 non établie pour δ ≠ 0 ; conclusion de classe obtenue par 4.3. |
| A5 | Densité rationnelle | Correcte uniquement parce que 𝒜_J est défini sur ℚ et contient B0. |

Aucune étape de votre schéma ne s'avère fausse sous ces précisions. Je ne dispose d'aucun contre-exemple.

---

## 7. Plan de formalisation Lean

Principes :

- pas de Taylor global ;
- un seul théorème de Fermat, appliqué en z_q, point intérieur en une variable ;
- pas d'existence de maximiseur ;
- Φ n'est jamais manipulé dans ℝ∞ : on travaille avec un majorant réel Φ₀ de J_B sur U.

```
-- Données
structure Format (m T r : ℕ) : 2 ≤ m, 2 ≤ T, 0 < r, r < m
Cell := Fin T → Fin m ;  Vtx := Fin T × Fin m
Sph := {x | ∀ a, 0 ≤ x a} ∩ {x | ∀ t, ∑ i, x (t,i)^T = 1}
tnorm A := sSup (F A '' Sph)

-- L1 amgm_pair : 0 ≤ u → s ≠ t →
--    (√(u s^T) - √(u t^T))^2 / T ≤ (∑ u^T)/T - ∏ u
--    via Real.geom_mean_le_arith_mean_weighted
-- L2 defect_identity (★) : (∀ t, ∑ i, R (t,i) = 0) → x ∈ Sph →
--    F A x - λ = (1/T) ∑ R (v-1) - ∑ e, w e * defect e      -- Finset.sum_comm
-- L3 osc_of_connected : G.Connected → (∀ a b, G.Adj a b → |ψ a - ψ b| ≤ D)
--    → |ψ a - ψ b| ≤ (card Vtx - 1) * D                    -- Walk.IsPath.length_lt
-- L4 localize : q ≥ q₃ → x ∈ Sph → F A x ≥ λ → ∀ a, |x a - y a| ≤ 3*C_loc/q^2
--    (constantes de 1.5, réelles explicites)
-- L5 defect_cubic : (∀ t, |ξ t| ≤ 1/2) →
--    var/2 - 5*‖ξ‖^3 ≤ defect (1+ξ)   -- log_le..., Real.exp_bound
-- L6 residual_formula : IsMaxOn φ (Ioi 0) z → 1 < z →
--    R = -(ω*z^k*(z-1)) • (dlo - dGH)                        -- IsLocalMax.deriv_eq_zero
-- L7 upper_pointwise : q ≥ q₃ → x ∈ Sph →
--    q^3*(F A x - λ) ≤ J B δ (P_U ζ / m) + C_err/q + C_lin*ε q
-- L8 upper_norm : (∀ x ∈ U, J B δ x ≤ Φ₀) →
--    ∀ ε>0, ∃ n₀, ∀ n ≥ n₀, q^3*(tnorm (A n) - λ) ≤ Φ₀ + ε   -- csSup_le
-- L9 J_reg : 0 ≤ η < 1 → x ∈ U → J (Bη) δ x ≤ J B δ ((1-η)•x) / (1-η)
-- L10 rat_approx : E *ᵥ b = f (E,f sur ℚ) →
--    ∀ ε>0, ∃ b' : ℚ^d, E *ᵥ b' = f ∧ ‖↑b' - b‖ < ε        -- récurrence sur d
-- L11 coercive_iff_connected ; B0_connected : ¬(T = 2 ∧ m = 2*r) → (G (supp B0)).Connected
--    -- chemins explicites par cas k = 0 / T ≥ 3 / T = 2
-- L12 norm_eq_lambda_iff : tnorm A = λ ↔ δ A = 0
-- L13 recovery_spec : marges ∧ support ∧ masses ∧ δ (A n) = δ ∧ ‖A n - q•B‖ ≤ C_off
--    -- omega / ring cellule par cellule
-- L14 tnorm_perm, Φ_perm
-- L15 class_limit : (H3 importée en hypothèse) → Tendsto ... (𝓝 Λ)
```

**Quantificateurs du Théorème 1 (L8).**

- ∀ format, ∀ `high`, ∀ graine (A0, q₀) de profil δ ;
- ∀ B ≥ 0 tel que G_{supp B} soit connexe et K = PMB entier ;
- ∀ Φ₀ ≥ sup_U J_B, ∀ ε > 0 ;
- ∃ n₀, ∀ n ≥ n₀, la majoration de L8 est vraie.

**Seuils.** q₃ est explicite. n₀ ne dépend en plus que de la vitesse de convergence de ε_q, qui provient de (H1). Si (H1) fournit une vitesse, n₀ devient explicite.
