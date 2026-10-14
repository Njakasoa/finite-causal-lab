# Majoration du limsup de q_n³(N(A_n) − λ_n) par passage de vrais maximiseurs en tests normalisés

**Résumé.** La route proposée est correcte, avec quatre précisions.

- **s_n(t) > 0 sans localisation.** Cette positivité vaut pour tout n et tout point du domaine, sans aucune localisation. La localisation sert seulement à la borne uniforme s_n ≥ 1/2.
- **Pas besoin de s_n − 1 = O(q_n⁻⁴).** La borne O(q_n⁻²) suffit, parce que la division par s_n rend le centrage pondéré exact.
- **Application du théorème de Taylor le long d'une sous-suite.** Elle demande une justification, car le théorème est énoncé le long de n. Je donne un recollement explicite qui l'évite.
- **La borne de gap 0 ≤ q_n³(N − λ_n) ≤ C est inutile ici.** La minoration est triviale et la majoration est redémontrée comme corollaire.

Les facteurs de la formule de Taylor ont été recontrôlés par un développement direct (voir §6).

---

## 0. Notations et constantes

- Domaine : 𝒟 = {x ≥ 0 : Σ_i x_(t,i)^T = 1 pour tout t}.
- Fonctionnelle limite : J(x) = −(c/T)Σ_(t,i) δ_(t,i)x_(t,i) − m Q_B(x)/(2T²), sur H₀ = {x : Σ_i x_(t,i) = 0 pour tout t}.
- On pose Φ = sup_(H₀) J. On a J(0) = 0, donc Φ ∈ [0, +∞].
- G_n = q_n³(N(A_n) − λ_n). Comme y_n ∈ 𝒟, on a N(A_n) ≥ F_(A_n)(y_n) = λ_n, donc **G_n ≥ 0 pour tout n**.

**Constantes.**
- D := 2m√K.
- n₁ est tel que π_n(t,i) ≥ 1/(2m) pour tout n ≥ n₁ et tout (t,i). Il existe car il y a un nombre fini de coordonnées et π_n → 1/m.
- n₂ est tel que q_n² ≥ 2D pour tout n ≥ n₂. Il existe car q_n → ∞. Si K = 0, alors D = 0 et la condition est vide.
- n* := max(n₀, n₁, n₂).

Pour x ∈ 𝒟, on pose v(t,i) = x(t,i)/y_n(t,i), s(t) = Σ_i π_n(t,i)v(t,i) et w = q_n²(v/s − 1).

---

## 1. Lemme A (algébrique, pour tout n et tout x ∈ 𝒟, sans localisation)

**(a) Positivité de s.** On a π_n v = y_n^T · x/y_n = y_n^(T−1)x, donc s(t) = Σ_i y_n(t,i)^(T−1)x(t,i).

Comme Σ_i x(t,i)^T = 1, il existe i avec x(t,i) > 0. Comme y_n > 0 strictement, on obtient **s(t) > 0**. En particulier, w est bien défini et fini pour tout n.

On a en outre **s(t) ≤ 1**. En effet, par Jensen (ou Hölder) avec les poids π_n(t,·), qui somment à 1 :
s = Σπv ≤ (Σπv^T)^(1/T) = (Σx^T)^(1/T) = 1.

**(b) Centrage pondéré exact.**
Σ_i π_n w = q_n²(Σ_i π_n v / s − Σ_i π_n) = q_n²(1 − 1) = 0.

**(d) Reconstruction exacte.**
- Le vecteur brut est a = y_n(1 + w/q_n²) = y_n v/s = x/s (mode par mode).
- On a Σ_i a^T = s^(−T)Σ_i x^T = s^(−T) > 0.
- Le facteur de normalisation vaut donc (s^(−T))^(−1/T) = s.
- Par conséquent, normalized(a) = s · x/s = **x exactement**.

Le cas des coordonnées nulles est inclus. Si x(t,i) = 0, alors v = 0, w = −q_n² et a(t,i) = 0 ≥ 0, et l'identité reste vraie. Seule la *borne* sur w exclura ce cas (Lemme B).

---

## 2. Lemme B (quantitatif, pour tout n ≥ n* et TOUT maximiseur x de F_(A_n))

**(c1) Contrôle de |v − 1|.**
- Chaque terme d'une somme de carrés est majoré par la somme. La localisation donne donc |x^T − π_n| ≤ √K/q_n².
- Or x^T − π_n = π_n(v^T − 1) et π_n ≥ 1/(2m), d'où |v^T − 1| ≤ 2m√K/q_n² = D/q_n².
- Pour v ≥ 0, on a v^T − 1 = (v − 1)(1 + v + ⋯ + v^(T−1)), et le second facteur est ≥ 1. Donc |v − 1| ≤ |v^T − 1|.

On obtient **q_n²|v − 1| ≤ D**.

**Intériorité (démontrée, non supposée).** v ≥ 1 − D/q_n² ≥ 1/2 > 0. Donc x(t,i) ≥ y_n(t,i)/2 > 0 : tout maximiseur est intérieur pour n ≥ n*.

**(a') Borne sur s.** Puisque Σ_i π_n = 1, on a |1 − s| ≤ Σ_i π_n|v − 1| ≤ D/q_n². Donc **1/2 ≤ 1 − D/q_n² ≤ s ≤ 1**.

**(c) Borne uniforme sur w.**
|v/s − 1| = |(v − 1) + (1 − s)|/s ≤ 2(D/q_n² + D/q_n²) = 4D/q_n²,
donc **|w| ≤ 4D = 8m√K**, uniformément en n ≥ n* et en le maximiseur.

**Remarque.** Le développement v^T − 1 = T(v − 1) + O((v − 1)²) combiné avec Σπ(v^T − 1) = 0 donnerait 1 − s = O(q_n⁻⁴). Ce résultat n'est **pas** utilisé. La seule conséquence serait que u = lim q_n²(v − 1) aussi, ce qui est superflu.

---

## 3. Lemme C (limites, pour toute sous-suite n_k ≥ n* le long de laquelle w_(n_k) → u)

**(e1) Centrage non pondéré de u.** On a 0 = Σ_i π_(n_k)w_(n_k) → Σ_i (1/m)u_(t,i). Donc **Σ_i u_(t,i) = 0** pour tout t.

**(e2) Identification de la limite.** On pose x̄ = (T/m)u. Alors x̄ ∈ H₀ et, comme Q_B est homogène de degré 2 :

J(x̄) = −(c/T)(T/m)Σδu − m(T/m)²Q_B(u)/(2T²) = **−(c/m)Σδu − Q_B(u)/(2m)**.

C'est exactement la limite du théorème de Taylor. Donc cette limite vaut J(x̄) ≤ Φ.

---

## 4. Lemme D (Taylor le long d'une sous-suite, par recollement explicite)

Soit n_k ≥ n* avec x_(n_k) un maximiseur et w_(n_k) → u. Le théorème est énoncé le long de n. On définit donc une suite complète ŵ :
- ŵ_n = w_n si n = n_k ;
- ŵ_n(t,i) = u_(t,i) − Σ_j π_n(t,j)u_(t,j) sinon.

Vérification des hypothèses du théorème :
- **Centrage exact.** Il est assuré par le Lemme A(b) sur la sous-suite. Hors sous-suite, Σ_i π_n ŵ_n = Σπu − (Σπ)(Σπu) = 0.
- **Convergence vers u.** Hors sous-suite, Σ_j π_n u_(t,j) → (1/m)Σ_j u_(t,j) = 0 par (e1).
- **Borne.** |ŵ_n| ≤ max(4D, 2 max|u|).

Le théorème donne alors la limite le long de tout n. On la restreint aux n_k. Par le Lemme A(d), normalized(a_(n_k)) = x_(n_k), donc F_(A_(n_k))(·) = N(A_(n_k)). On obtient :

**G_(n_k) → J((T/m)u).**

Si le théorème est formalisé pour toute suite de données vérifiant 1–2, l'application directe à la sous-suite marche aussi. Les données 1–2, la positivité de y et q → ∞ passent en effet aux sous-suites. Le recollement évite simplement cette relecture.

---

## 5. Théorème : limsup_n G_n ≤ Φ

Pour chaque n ≥ n*, on choisit un maximiseur x_n. Il existe par compacité de 𝒟 et continuité de F. Le choix est arbitraire : le Lemme B est uniforme sur tous les maximiseurs.

**Cas Φ = +∞.** Il n'y a rien à démontrer.

**Cas Φ < ∞.**
1. Supposons L := limsup G_n > Φ. Comme G_n ≥ 0, on a L ∈ [0, +∞].
2. Prenons un réel θ avec Φ < θ < L, ce qui couvre aussi L = +∞. Il existe une infinité de n ≥ n* avec G_n > θ ; on les note n_k.
3. Par le Lemme B, w_(n_k) ∈ [−4D, 4D]^(Tm), qui est compact. Bolzano–Weierstrass fournit une sous-suite n_(k_j) avec w → u.
4. Par les Lemmes C et D, G_(n_(k_j)) → J((T/m)u) ≤ Φ < θ.
5. Cela contredit G_(n_(k_j)) > θ. Donc L ≤ Φ.

Cet argument porte sur toute la suite, pas sur un cluster choisi. Il n'utilise aucune limite a priori des maximiseurs ou du gap, aucune stationnarité, ni aucune finitude de Φ sur d'autres supports. Seule la valeur J en un point de H₀ intervient.

**Corollaire (redondance de C).** Toute sous-suite de (G_n) admet une sous-sous-suite convergeant vers une limite *finie*. Donc (G_n) est bornée. La borne q_n³(N − λ_n) ≤ C de l'hypothèse 4 découle donc de la seule borne K ; elle n'a pas besoin d'être une donnée séparée.

---

## 6. Contrôle indépendant des facteurs de la formule de Taylor

On pose ε = q_n⁻² et on utilise Σπw = 0.

**Normalisation.**
- Σ_i π(1 + εw)^T = 1 + (T(T−1)/2)ε²Σπw² + O(ε³).
- Le produit des facteurs de normalisation vaut donc 1 − ((T−1)/2)ε²Σ_(t,i)πw² + O(ε³).

**Numérateur.** Il vaut λ + εΣRw + ε²Σ_e C_e Σ_(s<t)w_s w_t + O(qε³), car Σ_(e_t=i)C_e = λπ + R.

**Passage à la limite après multiplication par q³ :**
- εq³ΣRw = Σ(qR)w → −(c/m)Σδu ;
- q³ε²C_e = C_e/q → B_e/m ;
- λq³ε² = λ/q → 1 ;
- Σπw² → (1/m)Σu².

**Identification.** Comme Σ_(e_t=i)B_e = 1, on a Σ_(t,i)u² = Σ_e B_e Σ_t u_(t,e_t)². De plus, Σ_(s<t)(a_s − a_t)² = (T−1)Σa_t² − 2Σ_(s<t)a_s a_t. Le terme d'ordre 2 vaut donc −Q_B(u)/(2m).

**Cohérences.**
- Σ_e C_e = λ_n entraîne Σ_e B_e = m, ce qui est cohérent avec la donnée 3.
- Σ_i R_n(t,i) = 0 exactement, ce qui est cohérent avec Σ_i δ = 0.

---

## 7. Erreurs ou conditions manquantes signalées dans la route

1. **s_n > 0** ne demande pas la localisation (Lemme A). La borne s ≥ 1/2 en demande une, et s ≤ 1 est gratuite.
2. **Passage puissances → linéaire.** Il faut π_n ≥ 1/(2m) et l'inégalité |v − 1| ≤ |v^T − 1| pour v ≥ 0. Sans la minoration de π_n, la borne D ne suit pas.
3. **Normalisation par s.** Sans division par s, w′ = q²(v − 1) vérifie seulement Σπw′ = q²(s − 1) = O(1), pas 0. Le théorème ne s'applique alors pas tel quel. La division par s est absorbée exactement par la normalisation (d).
4. **Taylor sur sous-suite.** Ce point demande soit la relecture « données stables par sous-suite », soit le recollement du Lemme D. Le recollement utilise le centrage *non pondéré* de u, donc (e1) doit précéder (f).
5. **Rôle de C.** Inutile pour cette étape (voir le corollaire). Seuls K et N ≥ λ_n servent.
6. **Coordonnées nulles.** Elles sont compatibles avec (d), mais exclues pour n ≥ n* par la borne |w| ≤ 4D (w = −q_n² < −4D lorsque q_n² > 4D ; sinon v ≥ 1/2 suffit directement).

---

## 8. Lemmes et quantificateurs

- **L0 (seuils).** ∃ n* tel que ∀ n ≥ n*, ∀ (t,i) : π_n(t,i) ≥ 1/(2m), q_n² ≥ 2D et n ≥ n₀, avec D = 2m√K.
- **L1 (algèbre).** ∀ n, ∀ x ∈ 𝒟, ∀ t : 0 < s(t) ≤ 1, Σ_i π_n w = 0 et normalized(y_n(1 + w/q_n²)) = x.
- **L2 (puissance).** ∀ v ≥ 0, ∀ T ≥ 1 : |v − 1| ≤ |v^T − 1|.
- **L3 (localisation → potentiels).** ∀ n ≥ n*, ∀ maximiseur x de F_(A_n), ∀ (t,i) :
  - q_n²|v − 1| ≤ D ;
  - v ≥ 1/2 ;
  - s ≥ 1/2 ;
  - |w| ≤ 4D.
- **L4 (limite centrée).** ∀ sous-suite avec w → u : ∀ t, Σ_i u_(t,i) = 0.
- **L5 (identification).** ∀ u ∈ H₀ : J((T/m)u) = −(c/m)Σδu − Q_B(u)/(2m), avec (T/m)u ∈ H₀.
- **L6 (Taylor sur sous-suite).** ∀ sous-suite n_k ≥ n*, ∀ choix de maximiseurs, si w_(n_k) → u, alors G_(n_k) → J((T/m)u).
- **Théorème.** limsup_n G_n ≤ Φ dans [0, +∞]. Corollaire : (G_n) est bornée.
