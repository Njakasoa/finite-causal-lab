## 0. Statut

- **Pas de preuve universelle.** Je ne prétends pas exclure ce support pour tous les paramètres entiers.
- **Pas de contre-exemple.**
- **Établi analytiquement** (vérifiable à la main) :
  - la réduction exacte (§1) ;
  - les formes closes en λ=1 (§2) ;
  - une obstruction exacte aux certificats scalaires (§3).
- **Non établi** : la positivité de C sur toute la fenêtre admissible. J'identifie deux familles où la marge de C(1) tend vers 0 (§4).
- Les valeurs décimales du §4 sont des **calculs manuels**. Elles sont à recertifier en rationnels exacts.

## 1. Réduction exacte (preuve analytique)

Notation : p = 1−λ², P₁ = p+λ, v = X·aλ.

**Directions des masses libres.** Écrivons M = M₀ − t1θ·T_θ − t1η·T_η − t2κ·T_κ. Pour x = (x1,…,x5) :
- T_θx = (x2−x5, x1, x4, x3, −x1), d'où τ := T_θaλ = (−λ², 1, λ, λ, −1).
- T_ηx = (2x1−x5, 0, 0, 0, −x1), d'où ε := T_ηaλ = (1, 0, 0, 0, −1).
- T_κx = (0, 0, 2x3−x4, −x3, 0), d'où k := T_κaλ = (0, 0, λ, −λ, 0).

τ, ε et k sont orthogonaux à aλ et à aλ' = (0, −2λ, 1, 1, 0). C'est pourquoi A et B ne dépendent ni de θ, ni de η, ni de κ.

**Système équivalent.** Posons R := X·M₀aλ − bvec. La stationnarité Mv = bvec équivaut à :
- aλ·R = 0, c'est-à-dire AX = B ;
- aλ'·R = 0, c'est-à-dire (A'/2)X = B', soit C = 0 ;
- t1θX = R₂, t1ηX = −(R₂+R₅), 2t2κX = R₃−R₄.

κ est donc conservé et entièrement déterminé par R₃−R₄. Aucune projection fixant ν n'intervient.

**Signes de B et B'.** B > 0 et B' > 0 sur [0,1], pour s = ±1, dès que les populations sont > 0 :
- B' = (4s/3)λ + 2b(1−g) + (a−s)(1−f).
- Pour s = −1 : 2b(1−g) ≥ 16/9 > 4/3, minimum atteint aux extrémités b = 2 ou b = r−1.

Conséquence : A ≤ 0 n'admet aucune solution avec X > 0. On doit donc avoir A > 0.

**Combinaisons sans rang un.** Les vecteurs suivants sont orthogonaux à U et à V :
- z_A = (0, b, −r, 0, 0)
- z_B = (0, (a−s)(b+s)(l+r), 0, 3lr(b+s), −cr(a−s))
- z_C = (3lr(b+s), a(b+s)h, 0, 0, 2ar(l+r))

Pour chacun : z·(X·G − bvec) = X(t1θ z·τ + t1η z·ε + t2κ z·k), où G est M₀aλ sans les deux termes de rang un. Par exemple :

  X·[bG₂ − rG₃ − t1θ(b−rλ) + t2κr] = −2b(r−b).

## 2. Formes exactes

Posons :
- m' = l·f(1−f), n' = r·g(1−g) ;
- ũ = U·aλ = (1−λ)(a − s + r − b + rλ) ;
- ω = V·aλ/(lr) = 2p − 2α + ρS + (2ρ−αS)λ.

Alors :
- A = Λ − (2/(l+r))ũ² − (2(l+r)/9)ω², avec Λ = D − t1L1 − t2L2, où :
  - D = 6a + 6(r−b)p² + 6bP₁² + 3(a−s)λ² + 3(b+s) ;
  - L1 = 2(1−σ₁)(1+p)² + 2σ₁P₁² + 1 + 3v0 ;
  - L2 = 2(1−σ₂)P₁² + 2σ₂(1+P₁)² + (1−v2)(2p+λ)² + 4v2P₁² ;
  - σ₁ = ρ+αS, σ₂ = α+ρS.
- B = (2+λ)m' + (1+2λ)n' + (2s/3)(1−λ)(1−λ−f−g).

En λ = 1 (ũ = 0, et ω(1) = 3(g−f)) :
- A(1) = 2(l+r)·(1 − (g−f)²)
- B(1) = 3(m'+n')
- B'(1) = m' + 2n' + (2s/3)(f+g)
- A'(1) = (4/3)·[3l + a − 2b − l(5b+s)/r + 2r(2a−s)/l + (l+r)(g−f)(4 − 2b/r + (a−s)/l)]
- C(1) = 2B'(1)A(1) − B(1)A'(1)

Ces formules ont été recoupées par calcul direct sur deux points.

Autre fait exact : v0 = 6f + 3g − 3.

## 3. Obstruction exacte aux certificats scalaires

**Lemme.** Fixons λ et traitons A comme inconnue. Les contraintes scalaires sont :
- X ≤ 1/2, soit A ≥ 2B ;
- Q ≥ 0, soit A ≤ 2DλB.

Elles confinent A dans l'intervalle [2B, 2DλB]. C est affine en A et s'annule en A* = BA'/(2B').

Toute combinaison signée de C, Q et P := A−2B dont les multiplicateurs sont indépendants de A exclut C = 0 seulement si A* est hors de cet intervalle, c'est-à-dire si A' < 4B' ou A' > 4B'Dλ. L'identité utile est C − 2B'P = B(4B' − A').

**Contre-exemple au certificat.** Prenons (l, r, a, b, s) = (4, 4, 1, 3, −1). Ce point est admissible :
- populations (3, 1, 1, 3, 2, 2, 2, 2) ;
- σ₂ = 3/4, v2 = 1/2, v0 = 1 ;
- boîtes non vides : θ ∈ [1/2, 1], η ∈ [0, 1/2], θ+η ∈ [1/2, 1], κ ∈ [0, 1/2].

On a f = 1/3 et g = 2/3. Les valeurs exactes en λ = 1 :

| Quantité | Valeur |
|---|---|
| A(1) | 128/9 |
| B(1) | 16/3 |
| B'(1) | 2 |
| A'(1) | 28/3 |
| X(1) | 3/8 ≤ 1/2 |
| Q(1) | 64/9 > 0 |

Comme 4B' = 8 < A' = 28/3 < 16 = 4B'·D(1), aucun certificat scalaire n'existe au voisinage de λ = 1 (par continuité).

Pourtant C(1) = 64/9 > 0. La vraie valeur A = 128/9 dépasse A* = 112/9.

**Conséquence.** Une preuve doit utiliser la structure polynomiale de A(λ) (par exemple la forme close de A(1)), et pas seulement des bornes sur X.

**Sens du signe.** Sur tous les points évalués, C > 0 : B²/A croît vers λ = 1. L'exclusion à démontrer est donc C > 0 sur la fenêtre {A ≥ 2B, Q ≥ 0, λ ≥ (l+r)/(4l+r)}. Ce n'est pas démontré.

## 4. Familles critiques : la marge de C(1) s'annule

**Régime.** a et k := r−b fixés, r → ∞, κ := l/r fixé. Posons A_ = a − s/3 et K_ = k − s/3.

**Développement d'ordre dominant** (dérivation analytique, reste non borné) :

(κ/4)·C(1) ≈ (2κ−1)A_² + (1+4κ−3κ²)A_K_ + κ(2−κ)K_² + (s/3)[(8+κ−4κ²)A_ + (4+κ)K_]

Ce terme est ≥ 0 sur la région admissible du coin. Il s'annule dans deux cas :
- κ → 2 (h/r → 0) avec a = k ; alors v0 → 0.
- κ → 1/2 (c/r → 0) avec a = k = 1, s = −1 ; alors σ₂ → 1.

Pour a = k = 1 et s = −1, il vaut ≈ 32·c·h/(3lr).

**Valeurs manuelles de C(1)** (positives, mais petites devant les termes en jeu, d'environ 150) :

| (l, r, a, b, s) | C(1) | Formule asymptotique |
|---|---|---|
| (79, 40, 1, 39, −1) | ≈ 0.388 | 0.398 |
| (79, 40, 3, 37, +1) | ≈ 3.29 | — |
| (20, 39, 1, 38, −1) | ≈ 0.755 | 0.793 |

**Obstruction.** Pour c = 1 ou h = 1, le terme dominant est lui-même d'ordre 1/r, comme les termes négligés. Aucune preuve par limite continue ou par marge uniforme ne peut donc conclure. Il faut un contrôle exact à l'ordre 1/r.

Dans ces coins, les boîtes de masses sont très étroites. Exemple pour (20, 39, 1, 38, −1) : θ ∈ [0.149, 0.2] et κ ∈ [0.897, 0.9]. Les équations complètes en θ et κ y sont probablement l'outil décisif.

## 5. Ce qui reste à établir pour une exclusion

1. **C(1) > 0** pour tout entier admissible. La formule exacte du §2 est une fonction rationnelle explicite ; il faut la prouver, en traitant séparément les coins du §4 à l'ordre 1/r.
2. **Absence de changement de signe intérieur.** Écrire C comme polynôme en μ = 1−λ, borner la fenêtre {A ≥ 2B} et borner les coefficients de A sur cette fenêtre.
3. **Petits paramètres.** Énumération finie en rationnels exacts, en conservant les commandes et les empreintes.

Hypothèses utilisées : c, h > 0 ; populations > 0 ; couche 2 basse ; masses ≥ 0 (zéros admis) ; 0 < λ < 1 et X > 0.

Rien ici n'établit une nouveauté historique ni une conclusion globale au-delà de cette branche. À inscrire au registre comme « réduction prouvée ; exclusion non établie ».
