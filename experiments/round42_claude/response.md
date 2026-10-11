# Revue 42 — frontière λ = 1 pour p00/π0

## 0. Résumé

1. **Prouvé (calcul analytique, à revérifier par machine).** Il existe une famille de codimension 2, f = g = 1/3, c'est-à-dire μ1 = μ2 = 1, avec des représentants entiers. Sur cette famille, ξ0 = (0, 1/3, 1/3, 1/3) résout exactement Ψξ0 = b′ et vérifie h(ξ0) = 0. On a de plus D(1) > 0. Donc P(1) = 0 exactement. La conjecture « P > 0 sur [0,1] » au sens strict est fausse sur la région fermée, et ce coin se trouve dans p00.
2. **Asymptotique au premier ordre (limite continue s/l → 0, non certifiée).** Près de ce coin, le signe de P(1) est gouverné par une forme linéaire explicite. Sur l'arête μ2 = 1, cette forme a le signe de −φ(τ), avec τ = t1/t2 = c/h, et φ change de signe en τ* ≈ 0,6597.
3. **Instance entière candidate (calcul manuel en flottant, NON certifié).** Paramètres l = 330, r = 462, a = 113, b = 152, s = −1. Toutes les populations et marges p00 sont vérifiées, et on trouve g′(1) ≈ +1,23·10⁻⁴, donc P(1) < 0. Ce n'est **pas** une selle : au même point, ν(1) ≈ 1,0043 > 1.
4. **Conséquence.** La positivité de P sur [0,1] ne peut pas fermer p00. Je propose un certificat disjonctif : P ≠ 0, ou ν ≥ 1, ou θ ∉ J. Cette piste reste ouverte.

Aucune nouveauté n'est revendiquée. Aucun outil n'a été exécuté. Tous les nombres ci-dessous sont des calculs manuels.

---

## 1. Structure exacte à λ = 1 (dérivée ici à partir des données fournies)

À λ = 1, on a c1 = (1,1,1,0) et c2 = (−1,0,0,1). On prend la base e1 = c1 + c2 = (0,1,1,1), c2. Le changement de base est unimodulaire, donc D est inchangé, et ξ = X·e1 + V·c2 avec V = U − X.

**(a) Orthogonalités.** Avec v = (r, A, b, −(a−s)), on a v·e1 = A + b − (a−s) = 0. De plus w·e1 = (2ρ+ρS) − (2α+αS) = 3(g−f) et v·c2 = −(r+a−s).

**(b) Colonne Ψe1.** Elle découle de la décomposition D0 − (2/(3T))(vvᵀ + T²wwᵀ) :
- (Ψe1)_z = 4ρ(r − T(g−f))
- (Ψe1)_u = 2αS(l + T(g−f))
- (Ψe1)_X = 2κ + 2t1 − 2T(g−f)B
- (Ψe1)_y, avec la formule p00 de ω, et F = f − 1/3, G = g − 1/3 :
  −2s + 2(t1−2t2)G + 2(2t1−t2)F.

**(c) Colonne Ψc2.**
- (Ψc2)_u = 2αS(1−αS)(l²+T²)/(3T)
- (Ψc2)_z = (2ρ/(3T))[αS(lr+2T²) − (t1²+6t1t2+4t2²)] + t2ω
- (Ψc2)_y = −2Q(1−αS)/(3T)

**(d) Matrice réduite et second membre.**
- k11 = e1ᵀΨe1 = 6[t1 + t2μ2 − T(g−f)²]
- d1 = b′·e1 = 3lf(1−f) + 3rg(1−g)
- d2 = 2s/3 + (a−s)(1−f)

**Mini-lemme : k11 > 0.** Comme f, g ∈ (0,1), on a (g−f)² ≤ |g−f| ≤ max(f,g) ≤ f + 2g = μ2. On a aussi (g−f)² < 1. Donc t1(1−(g−f)²) + t2(μ2−(g−f)²) > 0.

**(e) Dérivée à λ = 1.** La rangée c2 impose r_y = r_u, donc g′(1) = X·r_z − U·r_u. Avec les quantités sans dénominateur :
- X̃ = k22·d1 − k12·d2
- Ṽ = k11·d2 − k12·d1
- Ũ = X̃ + Ṽ
- r̃ = X̃·Ψe1 + Ṽ·Ψc2 − D·b′

On obtient **P(1) = −2(X̃·r̃_z − Ũ·r̃_u)**, ce qui est entièrement polynomial.

Contrôles faits à la main : les formules (b)–(d) recoupent les entrées Ψ fournies aux points (l,r,a,b,s) = (6,6,3,1,1), au coin continu t1 = t2 et au coin continu (t1,t2) = (1,3).

## 2. Lemme du coin (preuve analytique)

**Énoncé.** Si 3a − s = l et 3b + s = r, c'est-à-dire f = g = 1/3, alors Ψ(e1/3) = b′.

**Preuve.** On utilise F = G = 0 et g − f = 0.
- **Composante z :** (4/3)ρr = 2b(1 − 1/3).
- **Composante u :** (2/3)(a−s) = (a−s)(1 − 1/3).
- **Composante y :** −2s/3 = b′_y.
- **Somme e1 :** k11/3 = 2T, et d1 = (2/3)(l+r) = 2T. La composante X s'en déduit.

**Conséquences directes.**
- **Appartenance à p00.** On a α + 3g = 1 + α > 1, donc le coin est dans p00 avec ω = 2α > 0. Ses masses sont admissibles, avec ligne00 = 3(1 − μ2) = 0.
- **Position sur le cône.** h(ξ0) = 0 − 1/9 + 1/9 = 0, et λ = ν = 1.
- **D(1) > 0 au coin.** On a k12 = 2a et D(1) = (4(l+s)/(9l²))·[(l+s)(4Q−l²) + 6Tl(l−2s)].
  - 4Q − l² = 8t1t2 + 3t2² > 0.
  - Si s = +1, alors l ≥ 3, donc l − 2s > 0. Si s = −1, alors l − 2s = l + 2 > 0.
  - Donc D(1) > 0.
- **Annulation de P(1).** Le minimiseur 2D à λ = 1 est ξ0 et r = 0. Donc g′(1) = 0 et P(1) = 0.
- **Le multiplicateur.** On a Hξ0 ≠ 0, donc le multiplicateur vaut θ = 0, qui appartient à J = [0, 3μ1−3] = {0} lorsque ρ ≤ 2α.

**Exemple entier.** l = 5, r = 4, a = 2, b = 1, s = 1. Populations (3,2,3,1) et (4,1,2,2). D(1) = 9216/225.

**Ce que cela explique.** Les coefficients d'indice jλ = 6 sont exactement les coefficients de Bernstein de P(1,·). Toute cellule fermée qui touche la face {μ1 = μ2 = 1, λ = 1} ne peut pas recevoir un certificat strict.

**π0 n'est pas concerné.** Dans π0, α + 3g ≤ 1 et 2f + g ≥ 1 imposent approximativement g ≤ 1/5. π0 reste donc loin de ce coin.

## 3. Linéarisation au coin (limite continue s = 0, premier ordre)

On paramètre le coin de la région par p = (1−μ2)/3 ≥ 0 et q = (μ1−1)/3 ≥ 0. On a alors e1·ε = 3(t1q + t2p) et c2·ε = (4t1q + 7t2p)/3, avec ε = b′ − Ψe1/3, et D = (4/9)W.

Le résultat est :

  g′(1) = [t1·φ·q − t2·ψ·p] / (3·T·W) + O(p² + q²),

avec :
- W = 12t1² + 26t1t2 + 9t2² ;
- φ = −6t1³ − 9t1²t2 + 4t1t2² + 3t2³ ;
- ψ = 27t1³ + 74t1²t2 + 55t1t2² + 12t2³ > 0.

On a aussi U − X ≈ 9[t1(4t1+6t2)q + t2(10t1+12t2)p]/(4W) > 0.

**Lecture du signe.**
- φ(τ,1) = 0 en τ* ≈ 0,6597.
- Si c/h > τ*, alors P(1) > 0 au premier ordre sur tout le coin.
- Si c/h < τ*, alors P(1) < 0 dans le mince secteur 0 ≤ p < (t1φ/(t2ψ))·q. À τ = 1/3, ce rapport vaut ≈ 0,026.

**Contrôles par évaluation directe des formules.**
- À t1 = t2, les coefficients c1 et c2 prédits correspondent aux valeurs calculées.
- À (t1,t2) = (1,3), au point q = 0,005 sur l'arête μ2 = 1, la prédiction est r_z − r_u ≈ +4·10⁻⁴. Le calcul direct donne +4,14·10⁻⁴, et g′ ≈ +1,28·10⁻⁴.
- Le terme quadratique vaut environ −8q². L'inversion de signe ne survit donc que pour q ≲ 0,015.

## 4. Instance entière candidate (à certifier exactement)

**Paramètres.** l = 330, r = 462, a = 113, b = 152, s = −1.
- c = 198, h = 594, donc t1 = 66, t2 = 198 et τ = 1/3.
- Populations : (217, 113, 310, 152) et (216, 114, 311, 151), toutes ≥ 1.
- α = 113/330, αS = 19/55, ρ = 76/231, ρS = 151/462. Triangle bas : α + ρS ≈ 0,669 ≤ 1.
- f = 34/99, g = 65/198, μ2 = 1, μ1 = 67/66.
- α + 3g > 1, donc support p00, avec ω = 36/55.

**Masses p00.**
- Cubes : ≈ 0,6615 ; 0,6848 ; 0,6537.
- Lignes : 0 ; 36/55 ; 19/55.
- J = [0, 1/22].

**Données exactes, divisées par 66.**
- k11 = 8710/363
- k12 = 2028/605
- k22 = 10944/3025
- d1 = 314145/39204
- d2 = 136/121
- b′_y = 1/99

**Résultats manuels en flottant.**
- D ≈ 75,572
- X ≈ 0,3337545, V ≈ 0,0014373, U ≈ 0,3351918
- r_z ≈ 0,0075479
- r_u ≈ 0,0071474, recoupé par r_y et par r_X + r_z + r_u ≈ 1·10⁻⁶
- **g′(1) ≈ +1,23·10⁻⁴, donc P(1) < 0.**

**À vérifier en exact.** Calculer P(1) = −2(X̃·r̃_z − Ũ·r̃_u) en rationnels avec les entrées Ψ fournies. Je ne revendique pas ce signe tant que ce calcul n'est pas fait.

**Ce que ce point n'est pas.** Ce n'est pas une selle. À λ = 1, on a ν > 1, et λ = 1 est hors de l'intervalle admissible. Si P(λ0) > 0 pour un certain λ0 < 1, il existe une racine λ* ∈ (λ0, 1). Avant toute conclusion, il faudrait encore vérifier en λ* :
- ν < 1 et X > u ;
- θ ∈ J ;
- la fenêtre Γ : 0 ≤ γ ≤ 1 et 3μ1 − 4 + ρS ≤ θ + ρSγ ≤ 3μ1 − 3 ;
- les bornes stationnaires.

## 5. Piste d'obstruction contournant λ = 1 (ouverte)

Près du coin, l'intervalle J se réduit à [0, 9q]. Le point stationnaire est donc forcé dans un voisinage d'ordre O(p+q) de ξ0. Par ailleurs U − X > 0 au premier ordre à λ = 1.

**Certificat proposé.** Sur les cellules qui touchent le coin, trouver un multiplicateur m(λ), de signe libre puisque P = 0 est une égalité, tel que :

  Ũ(λ) − X̃(λ) + m·P(λ) > 0,

ou bien la même inégalité avec la contrainte θ ≤ 3μ1 − 3 appliquée à θ = θ(ξ). Sur les autres cellules, on garde la condition P > 0.

**Étape analytique préalable.** Linéariser au coin le système Ψξ − b′ = 2t1θHξ, avec Hξ0 = (1/6)(1,−2,1,1), sous la contrainte (1,−2,1,1)·Δ = 0. Puis montrer que θ ∈ [0, 9q] est incompatible avec Δ_X > max(Δ_z, Δ_u). Cela demande Ψ⁻¹ au coin, que je n'ai pas calculé.

## 6. Statut

| Assertion | Statut |
|---|---|
| Formules λ = 1 (§1), k11 > 0 | Preuve algébrique ; recoupements manuels en 3 points |
| Lemme du coin, P(1) = 0, D(1) > 0 au coin | Preuve analytique (à reconfirmer en exact) |
| Formule linéaire et seuil τ* | Analyse asymptotique s = 0 ; correction O(1/l) non bornée |
| P(1) < 0 sur l'instance 330/462 | Évaluation flottante manuelle, **non certifiée** |
| Selle ou admissibilité d'une racine de P | **Non établi** |
| Fermeture de π0 | Non traitée ; le coin ne la concerne pas |
| Fermeture de p00 | Ouverte ; la voie « P > 0 » est à abandonner près de μ1 = μ2 = 1 |
