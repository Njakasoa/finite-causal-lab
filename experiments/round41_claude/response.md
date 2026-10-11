# Revue mathématique 41 : supports doux π0 / p00, branche 1000

## 0. Verdict

**La branche n'est pas fermée.** Je n'ai ni obstruction uniforme ni selle explicite.

Ce que j'apporte :

- **Quatre résultats algébriques (A à D)**, dérivés à la main. Chacun est falsifiable par identités polynomiales. La seule validation est un recoupement numérique manuel de A, D et de l'identité r_z = ρ(r_y + E).
- **Une réduction univariée (E)**, exacte et valable sans aucune hypothèse de positivité sur Ψθ. Elle remplace l'argument de convexité en θ par une équation en λ de degré au plus 6.
- **Des calculs manuels (F)** sur deux échantillons. Ce sont des limites continues, pas des instances entières. Ils suggèrent une conjecture précise : Φ < 0 sur (0,1), ce qui exclurait la branche indépendamment de θ.

Rien n'a été exécuté. Aucune nouveauté n'est revendiquée.

---

## A. Ψ = flèche creuse − terme de rang 2 (preuve analytique manuscrite)

On pose v = (r, A, b, −(a−s)) et w = (2, B, 2ρ, −αS). Ainsi Π = (2/3T)·v·ξ et Ω = (2T/3)·w·ξ. Alors

  **Ψ = D0 − (2/3T)(v vᵀ + T² w wᵀ)**.

Dans l'ordre (y, X, z, u), D0 est une matrice en flèche sur y :

| | y | X | z | u |
|---|---|---|---|---|
| y | 2(r+T) | −κ | 4b − t2ω | −2TαS |
| X | | 2κ + 2t1 | 0 | 0 |
| z | | | 4b | 0 |
| u | | | | 2(a−s) |

**Vérifications.** Pour chaque entrée, on ajoute (2/3T)(v_i v_j + T² w_i w_j) à l'entrée fournie de Ψ. Les seules identités non triviales sont :

- Q + r² + 4T² = 3T(r+T), ce qui donne yy ;
- (t1² + 6t1t2 + 4t2²) + r² + 4T² = 6Tr, ce qui donne yz ;
- Q − rl − 2T² = −3T², ce qui donne yu ;
- Q + l² + T² = 3lT, ce qui redonne Ψuu ;
- l'entrée XX donne 2κ + 2t1 parce que 2t1(3 − 2ρ − 2αS) + 4t2(α + ρS) = 2κ + 2t1.

Les entrées Xz, Xu et zu de D0 s'annulent exactement.

**Avec θ.** On a D0θ = D0 − 2t1θH. Trois changements seulement :

- κ devient κθ := κ + t1θ = t1·q00 + 2t2(α + ρS) ≥ 0, en position yX ;
- l'entrée XX devient 2κθ + 2t1 ;
- une entrée zu = −t1θ apparaît.

**Lignes de stationnarité.** On note r := Ψξ − b′ le résidu. La stationnarité s'écrit r = 2t1θHξ. Les quatre lignes deviennent :

- (Y) 2(r+T)y − κθX + (4b − t2ω)z − 2TαS·u − rΠ − 2Ω = −2s/3
- (X) −κθ·y + (2κθ + 2t1)X − AΠ − BΩ = b′_X
- (Z)/ρ (4r − t2ω/ρ)y + 4rz − t1θu/ρ − rΠ − 2Ω = 2r(1−g)
- (U)/αS −2Ty + 2lu − t1θz/αS + lΠ + Ω = l(1−f)

L'identité « sans projections » fournie est exactement (Y) − (Z)/ρ. Cela tient à v_z = ρ·v_y et w_z = ρ·w_y. Le fait que mes lignes la redonnent sert de contrôle de cohérence de A.

### Corollaire B : critère de positivité (prouvé, conditionnellement à A)

Ψθ est le complément de Schur du bloc C = diag(3T/2, 3/(2T)) dans la matrice

  𝔅 = [[D0θ, −V], [−Vᵀ, C]], avec V = [v, w].

On en déduit trois choses :

1. Ψθ ≻ 0 équivaut à : D0θ ≻ 0 **et** S2 := C − Vᵀ D0θ⁻¹ V ≻ 0 (test 2×2).
2. det Ψθ = (4/9) · det D0θ · det S2.
3. Sur les bornes de cube, les autres mineurs de D0θ sont automatiquement positifs :
   - 2κθ + 2t1 ≥ 2t1 > 0 ;
   - 4b > 0 ;
   - 8b(a−s) − t1²θ² > 0, car 8b(a−s) = 8rlραS ≥ 16t1²ραS et θ² ≤ 2ρ·2αS.

   Donc D0θ ≻ 0 équivaut à une **seule** inégalité :

  A1(pq − τ²) − m²q − e²p + 2meτ > 0,

avec A1 = 2(r+T) − κθ²/(2κθ + 2t1), m = 4b − t2ω, e = 2TαS, p = 4b, q = 2(a−s), τ = t1θ.

---

## C. Γ sans projections (preuve analytique manuscrite)

On résout (Z)/ρ et (U)/αS en U1 = lΠ + Ω et U2 = rΠ + 2Ω. On utilise ensuite rU1 − TU2 = t1(rΠ − Ω), qui découle de l − T = t1 et r − 2T = −t1. On obtient :

**t1Γ = r(l + r − a − b) + 2rt1X − 2(rT + t1t2)y + (Tt2ω/ρ)y − 2rlu − 4rTz + t1θ(rz/αS + Tu/ρ).**

Γ est donc affine en θ, avec un coefficient strictement positif.

## D. Fenêtre raffinée (prouvé)

On a exactement v1 = 3μ1 − 3 − θ. On pose γ := Γ/(t1X), forcé par la rangée w, et Θ := θ + ρS·γ. Les huit masses donnent exactement :

- max(0, 2ρ + 2αS − 2) ≤ θ ≤ min(2ρ, 2αS) ;
- 0 ≤ γ ≤ 1 ;
- **3μ1 − 4 + ρS ≤ Θ ≤ 3μ1 − 3**.

L'intervalle J est la projection de ces conditions en γ libre. Or γ n'est pas libre : avec C, ces contraintes deviennent des inégalités explicites en (ξ, θ). La fenêtre est donc strictement plus fine que J.

Cas particulier : si μ1 = 1, alors θ = 0 et Γ = 0. Le système est alors surdéterminé (5 équations pour 3 inconnues). C'est une exclusion générique, non prouvée.

---

## E. Réduction par génératrices du cône (prouvé, sans hypothèse de positivité)

θ est le multiplicateur de Lagrange de L(ξ) = ½ξᵀΨξ − b′ᵀξ sous la contrainte h = 0. Avec X ≠ 0, le cône h = 0 est la réunion des plans Pλ(R²). On a PλᵀHPλ = 0, car h∘Pλ ≡ 0.

On note c1 = (1, 1, λ, 0), c2 = (−λ, 0, 0, 1), ζ = (X, U) et c(λ) = Pλᵀb′.

**Théorème.** Soit λ ∈ (0,1) avec D(λ) = det K ≠ 0. Il y a équivalence entre :

- (i) ξ = Pλζ résout Ψθξ = b′ pour un certain θ ;
- (ii) ζ = K⁻¹c **et** Φ(λ) := X·r_z − U·r_y = 0.

Alors θ = r_y/(t1X), et Φ = g′(λ), où g(λ) = −½ cᵀK⁻¹c.

**Preuve.**

1. Pλᵀ(Ψθξ − b′) = Kζ − c ne dépend pas de θ. On a alors Pλᵀr = 0. Cela donne r_u = λr_y et r_X = −r_y − λr_z.
2. r appartient donc au plan annulateur N de Pλ, qui contient Hξ ≠ 0.
3. r est colinéaire à Hξ si et seulement si r_y(Hξ)_z = r_z(Hξ)_y, c'est-à-dire U·r_y = X·r_z.
4. Par le théorème de l'enveloppe, g′ = r·∂λ(Pλζ) = r·(−U, 0, X, 0) = Φ. ∎

Ce théorème n'utilise jamais Ψθ⁻¹ et ne confond pas la singularité de Ψθ avec D = 0.

**Identité complémentaire.** Pour tout ξ, on a r_y − r_z/ρ = −E, où E est le membre droit de l'identité fournie. Donc :

  **Φ/X = ρE − (ν − ρ) r_y.**

**Degré.** On pose N = cᵀ adj(K) c (degré ≤ 4) et D (degré ≤ 4). Alors Φ = −(N′D − ND′)/(2D²). Le coefficient dominant s'annule, donc **P := N′D − ND′ est de degré ≤ 6**.

**Formules utiles**, avec ζ = (X, U) :

- K_XX = 6T + 2λ(4b − t2ω) + 4bλ² − (2/3T)[(r + A + λb)² + T²(2 + B + 2λρ)²]. Le terme κ disparaît.
- K_XU = −λ(2(r+T) − κ + λ(4b − t2ω)) − 2TαS − (2/3T)[(r + A + λb)(−λr − (a−s)) + T²(2 + B + 2λρ)(−2λ − αS)].
- K_UU = 2Q(λ − αS)²/(3T) + 2(a−s)(1 − αS). C'est la formule fournie sous le nom K11 : dans cet ordre, il s'agit de l'entrée UU.

---

## F. Découverte numérique manuelle (non exécutée, environ 4 chiffres)

Il s'agit de la **limite continue s = 0**, avec t1 = t2 = ½ et T = 1. Ce ne sont pas des instances entières.

**Échantillon π0** : α = 0,5, ρ = 0,15 (ω = 0, μ1 = 1,15, μ2 = 0,8).

| λ | X | U | r_y | r_z | Φ |
|---|---|---|---|---|---|
| 0,1 | 0,3559 | 0,2754 | 0,2588 | −0,1725 | −0,133 |
| 0,5 | 0,3548 | 0,3995 | 0,2055 | −0,0795 | −0,110 |
| 0,9 | 0,3517 | 0,4377 | 0,0964 | −0,0139 | −0,047 |
| 1 | 0,3493 | 0,4308 | 0,0708 | +0,0001 | −0,030 |

**Échantillon p00** : α = 0,5, ρ = 0,2 (ω = 0,2).

| λ | r_y | r_z | Φ |
|---|---|---|---|
| 0,1 | 0,2655 | −0,2299 | < 0 |
| 0,5 | 0,2112 | −0,0930 | < 0 |
| 0,9 | 0,1017 | +0,0012 | −0,042 |

**Contrôles réussis :**

- c1·r ≈ 0 et c2·r = 0 ;
- r_z = ρ(r_y + E) vérifié à λ = 0,1 et à λ = 0,9 ;
- K_XX et K_XU recalculés via A concordent.

**Mécanisme observé.** E < 0, r_y > 0 et ν > ρ. Le multiplicateur lu sur la ligne z est donc bien inférieur à celui lu sur la ligne y. g décroît vers la frontière z = X.

---

## G. Conjecture falsifiable et protocole

**Conjecture C.** Sur π0 et sur p00, pour tous les entiers admissibles, on a P(λ) = N′D − ND′ > 0 et D > 0 sur [0,1]. Autrement dit, g′ < 0.

Par E, cela exclurait la branche 1000 **pour tout θ**, avant même de consulter les masses. Une version plus faible, C′, se restreindrait aux λ admissibles (ν < 1, X ≤ ½, bornes stationnaires).

**Protocole exact, instance par instance (rationnels).**

1. Construire K, c, N, D et P dans Q[λ].
2. Faire un comptage de Sturm de D et de P sur [0,1].
3. Pour chaque racine de P, isoler un intervalle rationnel, puis calculer ζ, θ = r_y/(t1X), et Γ (via C).
4. Tester B et D, et traiter séparément les λ où D(λ) = 0 (vérifier si c appartient à l'image de K).

**Protocole uniforme.** Écrire P en fonction de (λ, α, ρ, t1/T, s/l, s/r). Chercher une base de Bernstein en λ sur [0,1] dont les coefficients sont positifs sur la région 1 ≤ μ1 < 2, μ2 ≤ 1, α + ρS ≤ 1. Commencer par un balayage de la limite continue en (τ, α, ρ) : un seul Φ > 0 avec racine admissible réfuterait C.

---

## Statut

- **Prouvé, manuscrit :** A, B, C, D et le théorème E. Ces résultats doivent passer des identités polynomiales indépendantes.
- **Numérique manuel :** F. Seulement deux points de paramètres, limite continue, τ = ½.
- **Ouvert :**
  - la conjecture C (ou C′) ;
  - les cas D(λ) = 0 ;
  - les instances entières de petite taille, où s/l n'est pas négligeable ;
  - les signes de φ aux bornes de J, que je n'ai pas calculés.
