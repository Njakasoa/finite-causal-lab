# Mission 43 — revue Claude : réduction planaire exacte, dual en θ et second ordre

## 0. Statut

**Aucune fermeture universelle π0/p00 n'est obtenue.** Aucun calcul n'a été exécuté. Toutes les dérivations ci-dessous sont faites à la main à partir des seules données de l'énoncé. Elles doivent être contrôlées en arithmétique exacte.

Apports :

- **(A)** Une identité de lignes exacte pour C. Le signe de C devient l'écart entre deux multiplicateurs candidats, tirés des rangées y et z.
- **(B)** Une **forme planaire** en (λ,ν), où ν est une coordonnée.
  - Toutes les conditions physiques à la racine deviennent **affines en λ**, de degré ≤ 2 en ν.
  - Les six bornes de masses dures sont **bilinéaires**. Elles se décident donc par un test aux quatre coins, sans connaître λ*.
- **(C)** Un **dual en θ**. Tout point stationnaire du cône, y compris le cas Ψθ singulier, annule un polynôme 𝒞θ de degré ≤ 6. Les huit masses dures deviennent le *domaine* J.
- **(D)** Un **résultat de second ordre**. À la racine, Ψθ* est définie positive sur l'hyperplan tangent, et sign φ′(θ*) = sign det Ψθ*.
- **(E)** Une preuve conceptuelle de la stratégie coordonnée, avec hypothèse minimale, et une interprétation de L.

**Conventions supposées** (seules compatibles avec NS = D·ds² + G², identité que j'ai revérifiée à la main pour K symétrique 2×2) :

- d = P_λᵀb′ ;
- (NX, NU) = adj(K)·d ;
- N = dᵀ adj(K) d ;
- X = NX/D, u = NU/D.

**Notations** :

- résidu R(ξ) = Ψξ − b′ ;
- b′ = (b_y, b_X, b_z, b_u), avec b_y = −2s/3 et b_z = 2b(1−g) ;
- ξ̂(λ,ν) = (1−λν, 1, λ, ν), de sorte que ξ = X·ξ̂ ;
- ψ(λ,ν) = Ψξ̂, qui est **bilinéaire** en (λ,ν) ;
- m(λ,ν) = 2Hξ̂ = (1, −1−λν, ν, λ) ;
- β_ν = b_z − ν·b_y = 2(b(1−g) + sν/3) ;
- V(λ,ν) = ψ_z − ν·ψ_y.

---

## 1. Identité d'enveloppe — [Preuve]

**Proposition 1.** Pour tout λ tel que D ≠ 0, on pose ξ_N = (NX − λNU, NX, λNX, NU) = D·ξ et R̃ = Ψξ_N − D·b′. Alors

  **C = 2·[NU·R̃_y − NX·R̃_z] = 2D²(u·R_y − X·R_z).**

*Preuve.*

1. On pose E(λ,v) = ½ξᵀΨξ − b′ᵀξ avec ξ = P_λ v. Alors E = ½vᵀKv − dᵀv.
2. Au point critique v* = K⁻¹d (D ≠ 0 suffit, la positivité de K n'est pas requise), on a E* = −N/(2D). Donc E*′ = −C/(2D²).
3. Par le théorème de l'enveloppe, E*′ = (∂_λξ)ᵀR, avec ∂_λξ = (−u, 0, X, 0).
4. Donc −C/(2D²) = X·R_z − u·R_y.
5. Les deux membres sont polynomiaux en λ. L'identité vaut donc partout.

**Contrôle de conventions.** Le membre de droite est formellement de degré 7. Le terme de degré 7 doit s'annuler, puisque deg C = 6. C'est un test immédiat de la convention sur d.

**Corollaire 1a.** On définit t1·θ̂_y·X = R_y et t1·θ̂_z·u = R_z. Alors

  C = 2t1·NX·NU·(θ̂_y − θ̂_z).

Dans la zone physique (NX, NU > 0) :

- C > 0 ⇔ θ̂_y > θ̂_z ;
- la racine λ* est exactement le point où les deux multiplicateurs coïncident.

**Corollaire 1b.** Soit λ* une racine de C avec Kv = d et X ≠ 0. Alors la stationnarité 4×4 **complète** est satisfaite avec t1θ*X = R_y.

*Vérification* : (Hξ)_y = X/2, (Hξ)_z = u/2, (Hξ)_X = (−X−λu)/2, (Hξ)_u = λX/2. Les deux combinaisons e₁ = (1,1,λ,0) et e₂ = (−λ,0,0,1) annulent les termes en θ. La rangée w reste à part.

---

## 2. Forme planaire (λ,ν)

### Lemme 2 — [Preuve]

Sur x = w, avec h = 0 et X ≠ 0, la stationnarité équivaut à

  **b′ = X·ψ(λ,ν) − τ·m(λ,ν), avec τ = t1·θ·X.**

En effet, Ψθξ̂ = b′/X.

### Formules de Cramer

Elles sont valides à la racine (lignes y,z ; y,u ; y,X) :

- **X* = β_ν / V(λ,ν)**
- X* = (b_u − λb_y) / (ψ_u − λψ_y)
- X* = (b_X + (1+λν)b_y) / (ψ_X + (1+λν)ψ_y)
- **t1·θ* = (b_z·ψ_y − b_y·ψ_z) / β_ν**

### Lemme de signe — [Preuve]

Pour ν ∈ [0,1], β_ν > 0.

- Si s = +1 : b ≥ 1 et g < 1, car r − b − 1 ≥ 1.
- Si s = −1 : 3b(1−g) − 1 = (r − b)(3b − 1)/r > 0.

Conséquences :

- X* > 0 ⇔ V > 0 ;
- tous les dénominateurs ci-dessus sont positifs dans la boîte.

### Théorème 3 — la racine comme point de la boîte — [Preuve, à partir de la Prop. 1 et du Lemme 2]

On suppose C(1) < 0. Le couple (λ*, ν*) est l'unique zéro commun, dans (1/2,1)×(0,1) avec V > 0, de

- M_u := β_ν(ψ_u − λψ_y) − (b_u − λb_y)·V, de bidegré ≤ (2,2) ;
- M_X := β_ν(ψ_X + (1+λν)ψ_y) − (b_X + (1+λν)b_y)·V, de bidegré ≤ (2,3).

Il faut exclure les points parasites où rang[ψ, m] = 1.

Unicité : λ* est unique, et v = K⁻¹d est unique car D > 0. L'application (θ,ξ) ↦ ξ est injective, puisque Hξ ≠ 0.

### Théorème 4 — admissibilité affine en λ — [Dérivation exacte, contrôle CAS requis]

À la racine, **chaque** condition physique s'écrit P(λ,ν) ≥ 0 ou P(λ,ν) > 0. Chaque P est affine en λ et de degré ≤ 2 en ν, parce que ξ̂ est affine en λ.

**(A1) X ≤ 1/2**

- V − 2β_ν ≥ 0.

**(A2) Borne stationnaire en X** : X(2 − h(1−λ)/(3r)) ≥ 1/2

- 2β_ν(2 − h(1−λ)/(3r)) − V ≥ 0.

**(A3) Borne stationnaire en u** : X(ν + λ + c(1−λ)/(3l)) ≥ 1/2

- 2β_ν(ν + λ + c(1−λ)/(3l)) − V ≥ 0.
- Combinée avec (A1), elle redonne ν ≥ (l+r)(1−λ)/(3l). C'est une cohérence vérifiée.

**(A4) Masses dures, six formes bilinéaires**

On pose 𝓗_σ := b_zψ_y − b_yψ_z − t1·σ·β_ν.

- Bornes supérieures : 𝓗_σ ≤ 0 pour σ ∈ {2ρ, 2αS, 3μ1−3}.
- Bornes inférieures : 𝓗_σ ≥ 0 pour σ ∈ {0, 2ρ+2αS−2, 3μ1−4}.

**(A5) Rangée w**

Coefficients de Γ en (X,u) :

- γ_X(λ) = 2T + 2r(r + A + bλ)/(3T) − (2T/3)(2 + B + 2ρλ) ;
- γ_u(λ) = 2t2λ − 2r(rλ + a − s)/(3T) + (2T/3)(2λ + αS).

On pose 𝒢 := (γ_X + νγ_u)·β_ν − r(1−g)·V. Alors Γ/(t1X) = 𝒢/(t1β_ν). Conditions :

- 0 ≤ 𝒢 ≤ t1β_ν ;
- t1(3μ1−3)β_ν − (b_zψ_y − b_yψ_z) − ρS·𝒢 ≥ 0, ce qui équivaut à η ≥ 0 ;
- t1(4 − 3μ1 − ρS)β_ν + (b_zψ_y − b_yψ_z) + ρS·𝒢 ≥ 0, ce qui équivaut à 1 − ρS − η ≥ 0.

**(A6) Boîte**

- 1/2 < λ < 1 et 0 < ν < 1.
- La condition ν < 1 **est** G < 0 dans ces coordonnées.

### Corollaires décisionnels — [Preuve]

- **Test aux coins.** Une forme bilinéaire atteint son extremum sur un rectangle en un coin.
  - Si 𝓗_σ > 0 aux quatre coins de [1/2,1]×[0,1] pour une borne supérieure σ (ou 𝓗_σ < 0 pour une borne inférieure), alors une masse dure est négative à toute racine possible. La carte est fermée sans connaître λ*.
  - Une partition en sous-rectangles avec des bornes différentes donne la « disjonction de violations » demandée.
- **Test des bords.** Pour une forme de bidegré (1,2), la violation sur toute la boîte se ramène à deux quadratiques en ν, sur les bords λ = 1/2 et λ = 1.
- **Région Ω.** Ω = {(A1)–(A6)} contient (λ*, ν*).
  - À ν fixé, Ω est un intervalle en λ.
  - Ω = ∅ se ramène, pour chaque ν, à un conflit entre une borne inférieure i et une borne supérieure j. Ce conflit est une inégalité polynomiale **de degré ≤ 4 en ν** : A_j·B_i − A_i·B_j, avec ses signes.
  - Cette représentation est entièrement nouvelle par rapport aux échecs déjà notés (G, L, C + κ·D·d0·G).

---

## 3. Dual en θ, sans λ — [Preuve]

On pose 𝒩θ = b′ᵀ adj(Ψθ) b′ (cubique), Δθ = det Ψθ (quartique), et **𝒞θ := 𝒩θ′·Δθ − 𝒩θ·Δθ′**, de degré ≤ 6.

**Théorème 5.** Tout point stationnaire (ξ, θ) avec h(ξ) = 0 vérifie 𝒞θ(θ) = 0.

*Preuve.*

1. On a F = 𝒩θ/Δθ et F′ = 2t1·h(ξθ). Ceci vaut dès que Ψθ est inversible ; la positivité n'est pas requise.
2. On a h(ξθ) = h(adj(Ψθ)b′)/Δθ². Donc 2t1·h(adj(Ψθ)b′) = 𝒞θ, identité polynomiale valable partout puisque Δθ ≢ 0 (coefficient dominant t1⁴θ⁴).
3. **Cas singulier** Δθ = 0 :
   - b′ = Ψθξ appartient à l'image, donc à (ker Ψθ)^⊥ ;
   - adj(Ψθ) vaut c·kkᵀ (rang 3) ou 0 (rang ≤ 2) ;
   - donc adj(Ψθ)b′ = 0, et 𝒞θ = 0.

Le cas singulier est donc couvert sans confondre Δθ = 0 avec D = 0.

**Corollaires.**

- **Fermeture.** Si 𝒞θ n'a aucun zéro sur J, aucun point stationnaire n'a ses huit masses dures ≥ 0. La conclusion vaut quels que soient λ, ν et la rangée w.
- **Correspondance des racines.** Les zéros avec Δθ ≠ 0, X ≠ 0 et λ(θ) ∈ (0,1) sont en bijection avec les racines de C dans (0,1). Il y en a donc au plus un.
- **Termes dominants.**
  - Δθ = t1⁴θ⁴ − 2t1³θ³(Ψyy + ΨyX + Ψzu) + … + det Ψ.
  - 𝒩θ = −(t1³/2)·θ³·b′ᵀH⁻¹b′ + …, où b′ᵀH⁻¹b′ = 4b_y² + 4b_y·b_X + 4b_z·b_u.
  - H⁻¹ a pour seules entrées non nulles : yy = 4, yX = 2, zu = 2.

**Proposition 6 (second ordre).** On suppose λ* racine simple (C′ < 0), D(λ*) > 0 et X* ≠ 0. Alors :

1. Ψθ* est **définie positive sur T = (Hξ*)^⊥**.
   - Le hessien de E en (λ, X, u) vaut JᵀΨθ*J, car le gradient du lagrangien est nul.
   - Son complément de Schur vaut −C′(λ*)/(2D²) > 0, et K est définie positive.
   - J est de rang 3 et a pour image T.
2. Donc Ψθ* a au moins trois valeurs propres > 0.
3. Si Δθ* ≠ 0, alors **sign φ′(θ*) = sign Δθ***. Par le lemme bordé, Δ·gᵀΨθ*⁻¹g > 0, avec F″ = 8t1²·gᵀΨθ⁻¹g.
4. **Filtre** : le zéro physique de 𝒞θ est simple et vérifie Δθ·𝒞θ′ > 0. Tout zéro de J avec Δθ·𝒞θ′ < 0 est écarté.
5. **Dichotomie** :
   - Si Δθ* > 0 : Ψθ* est définie positive, et θ* est l'unique zéro de φ sur la composante positive I.
   - Dans ce cas, l'existence d'une racine dans J ∩ I exige φ(θ_lo) ≤ 0 ≤ φ(θ_hi).
   - Dualité faible : N(λ)/D(λ) ≤ F(θ) pour tout θ ∈ I.

---

## 4. Stratégie coordonnée — [Preuve conceptuelle]

**Proposition 7.** On suppose :

- C(1) < 0 ;
- G(1) > 0 ;
- ds·L > 0 en tout point de {G = 0} ∩ [λ*, 1].

Alors G(λ*) > 0, donc ν* > 1 (ou X* ≤ 0). La carte est exclue.

*Preuve.*

1. Aux zéros de G, C·S² = D²·ds·L > 0.
2. Or C ≤ 0 sur [λ*, 1]. G n'a donc aucun zéro sur [λ*, 1].
3. En particulier G(1) ≠ 0 est automatique.
4. Le signe de G est donc constant sur [λ*, 1].

**Interprétation de L** [identité exacte]. On note ξ_d = (ds/S)·ξ̂(λ,1) l'optimum diagonal. Alors

  **L = 2S·(R_y − R_z)(ξ_d).**

Donc L > 0 ⇔ θ̂_y > θ̂_z au point ν = 1. Cela découle de ds′ = b_z − b_y et S′ = 2(Ψξ̂₁)_z − 2(Ψξ̂₁)_y.

---

## 5. Limites, conditions et prochains contrôles

**Non établi.**

- Je ne sais pas si Ω ≠ ∅ en général.
- Je ne sais pas si 𝒞θ s'annule dans J.
- Le Théorème 4 relâche les deux équations M_u et M_X. Si Ω ≠ ∅, il faut intersecter avec la courbe M_u = M_X = 0.

**Hypothèses reprises de l'énoncé, non revérifiées.**

- Formule de Γ et rôle de la rangée w.
- Bornes stationnaires et coefficients de Ψ et b′.

**Contrôles exacts proposés** (Fractions, ≤ 10 min chacun) :

1. Prop. 1 comme identité polynomiale, avec annulation du degré 7. Ce test valide la convention d = P_λᵀb′.
2. Test aux coins (A4) sur les 42 cartes et sur les deux classes IG π0 et p00 de l'énoncé. Leurs masses dures négatives sont rapportées par l'énoncé, non vérifiées ici.
3. Ω = ∅ par conflits de degré 4 en ν.
4. Bernstein de 𝒞θ sur J, avec le filtre Δθ·𝒞θ′ > 0.

**Hypothèse de travail, pas une conjecture établie.** L'obstruction serait plutôt une masse dure « uniforme sur la boîte » que le signe de G.

Aucun fichier n'a été modifié, conformément à la consigne. Le registre et STATE.md restent à mettre à jour après les contrôles.
