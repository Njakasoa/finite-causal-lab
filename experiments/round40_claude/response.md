# Mission 40 : supports doux π = 0 et π = p00 du motif dur 1000

## Verdict

L'exclusion analytique uniforme **n'est pas établie**. Je n'ai pas non plus de contre‑exemple. Ce que j'apporte est rigoureux mais partiel. Les résultats R1, R3 et R5 sont des preuves analytiques. R2 et R4 sont des dérivations exactes faites à la main : aucune n'a été recompilée par calcul formel, puisque les outils sont désactivés.

- **R1.** Le couplage doux est entièrement forcé par les paramètres, et les deux supports forment une seule famille.
- **R2.** Une forme exacte 4×4 Ψ, indépendante de λ, dont K(λ) = PλᵀΨPλ découle. K11 a une forme close.
- **R3.** Une reformulation en θ, strictement convexe. Il existe **au plus une selle** de ce type par jeu de paramètres. L'exclusion équivaut à un test de signe aux deux extrémités de l'intervalle de θ.
- **R4.** Une identité exacte sans projections, et des formules explicites de reconstruction pour θ et η.
- **R5.** Sur ces supports, μ1 est toujours central : μ1 ∈ [1, 2).

Je n'ai lu ni modifié aucun fichier du dépôt. Le registre des affirmations, STATE.md et les notes de session sont donc **à mettre à jour**.

---

## R1. Couplage doux forcé (preuve analytique)

**Hypothèses.** Triangle bas, c'est‑à‑dire α + ρS ≤ 1 ; λ, ν ∈ (0,1) ; x = w ; Y = y/x > 0.

Posons g = (b + s/3)/r. On a 2ρ + α + ρS = α + 3g. Posons aussi :

- ω := masse de la ligne douce (1,0) = 2(α + 3g − 1) ;
- cI = 4ρ − ω ;
- masse du cube 000 = 2(1 − α − 3g) ;
- masse de la ligne (0,0) = 1 − αS − ω.

Sur le support p00, la masse de la ligne (0,0) vaut **3(1 − μ2)**, car αS + 2α = 3f.

**Cas α + 3g < 1.** Toutes les cellules de coût strictement positif ont un coût > 0 :

- cubes 110 et 101 : coût λ ;
- cube 011 : coût 1 ;
- cube 111 : coût > 0 ;
- lignes avec n ≥ 1 : coût ≥ λY > 0.

Le support π = 0 a un coût nul. C'est donc l'**unique** couplage optimal, pour tout v du régime.

**Cas α + 3g > 1 et μ2 ≤ 1.** Un certificat dual vaut pour tout λ :

- π = λY, φJ = φK = π, φL = 0 ;
- coûts réduits : 000 → π ; 110 et 101 → λ²ν ; 011 → 1 − π ; 111 → 2λ + 1 − 2π ; ligne (2,0) → λ² ; ligne (1,1) → λν ; lignes (2,1) → λ² + 2λν.

Ces coûts réduits sont tous strictement positifs. Le support p00 est donc l'unique optimum.

**Conséquences.**

- **Région ciblée = triangle bas ∩ {μ2 ≤ 1}.**
  - π = 0 ⇔ α + 3g ≤ 1.
  - π = p00 ⇔ α + 3g ≥ 1 ≥ μ2.
  - L'égalité α + 3g = 1 donne le sous‑support 0 < π < p00.
  - On a α + 3g − μ2 = g + s/(3l) > 0, d'où π = 0 ⇒ μ2 < 1.
- **R5.** Le motif dur exige 0 ≤ θ ≤ 3μ1 − 3, donc μ1 ≥ 1. Par ailleurs μ1 = 2μ2 − 3g ≤ 2 − 3g < 2. Le régime extérieur n'est donc jamais applicable, sauf au bord μ1 = 1.
- **Obstruction à une preuve combinatoire.** Les conditions duales douces n'imposent **aucune** contrainte sur λ. Toute exclusion devra donc être quantitative.

---

## R2. Forme réduite exacte (dérivation à la main, à recompiler)

**Notations.**

- t1 = c/3, t2 = h/3, T = t1 + t2 = m/3, donc l = 2t1 + t2 et r = t1 + 2t2.
- Q = t1² + 3t1t2 + t2² = lr − T² > 0.
- A = a − b − s, B = ρS − 2α.
- κ = 2t1(1 − ρ − αS) + 2t2(α + ρS).

Les variables sont ξ = (y, X, z, u), avec x = w = X. On a Ψ = R4 − (2/m)UUᵀ − (2m/9)ṼṼᵀ, où Ṽ = V/(lr).

Entrées de Ψ :

| Entrée | Valeur |
|---|---|
| Ψyy | 2Q/(3T) |
| Ψyu | 2QαS/(3T) |
| Ψyz | (2ρ/(3T))(t1² + 6t1t2 + 4t2²) − t2ω |
| ΨyX | −κ − (2/(3T))(rA + 2T²B) |
| ΨXz | −(2ρ/(3T))(rA + 2T²B) |
| ΨXu | (2αS/(3T))(lA + T²B) |
| ΨXX | 2t1(3 − 2ρ − 2αS) + 4t2(α + ρS) − (2/(3T))(A² + T²B²) |
| Ψzz | 4ρr − (2ρ²/(3T))(r² + 4T²) |
| Ψzu | (2ραS/(3T))(rl + 2T²) |
| Ψuu | 2lαS − (2αS²/(3T))(l² + T²) |

Le second membre réduit est b′ = (−2s/3, 2a(1−f) + (b+s)(1−g), 2b(1−g), (a−s)(1−f)).

Avec Pλ(X,U) = (X − λU, X, λX, U), on obtient :

- K00 = Ψyy + 2ΨyX + ΨXX + 2λ(Ψyz + ΨXz) + λ²Ψzz
- K01 = Ψyu + ΨXu − λ(Ψyy + ΨyX − Ψzu) − λ²Ψyz
- **K11 = (2Q/(3T))(λ − αS)² + 2(a − s)(1 − αS) > 0**
- d0 = b′y + b′X + λb′z
- d1 = −λb′y + b′u

**Différence entre les deux supports.** Elle tient au seul terme −t2ω dans Ψyz. Concrètement, K00 reçoit −2t2ωλ et K01 reçoit +t2ωλ².

**Contrôles effectués.**

- Chaque entrée de R4 a été recalculée indépendamment par la somme des carrés d'écarts par paires de cellules.
- K11 a été vérifié numériquement à l=r=1, αS=1/2, pour λ=0 et λ=1.
- K00(0) a été recoupé avec le développement direct.

---

## R3. Reformulation en θ et unicité (preuve analytique)

Sur le plan w = x, le terme θ de M vaut −2t1θh, avec h = Xy − X² + zu. Le terme η y est nul.

**Système équivalent.** Les équations Mv = b5 sous le motif dur équivalent exactement à :

- Ψθξ = b′, avec Ψθ = Ψ − 2t1θH, θ ∈ J ;
- h(ξ) = 0.

Ici J = [max(0, 2ρ + 2αS − 2, 3μ1 − 4), min(2ρ, 2αS, 3μ1 − 3)], H est la matrice de h (det H = 1/16), et λ = z/X.

Ce système implique Kw = d et Pcrit = 0, car PλᵀHPλ ≡ 0.

**Proposition.** Supposons Ψθ ≻ 0 sur J ; le cas singulier relève de la branche D = 0, à traiter à part. Posons F(θ) = b′ᵀΨθ⁻¹b′ et φ(θ) = h(Ψθ⁻¹b′). Alors :

- F′(θ) = 2t1 φ(θ) ;
- F″(θ) = 8t1²(Hξ)ᵀΨθ⁻¹(Hξ) > 0, puisque H est inversible et b′z = 2b(1−g) > 0.

**Conséquences.**

1. φ est strictement croissante. Il y a **au plus une** selle de ce type par jeu de paramètres, donc au plus un λ* admissible.
2. **Critère exact.** Une selle existe si et seulement si φ(θlo) ≤ 0 ≤ φ(θhi), **et** si l'unique θ* obtenu vérifie l'admissibilité (X > u > 0, λ* ∈ (0,1), contrastes, ST) ainsi que la condition sur η de R4.
3. L'exclusion uniforme se ramène donc au signe de deux fonctions rationnelles des paramètres, sans variable λ. Les bornes de J étant des max/min de formes linéaires, cela fait au plus 3 × 3 branches.
4. **Relaxation non physique.** F est strictement convexe sur l'intervalle ouvert où Ψθ ≻ 0, et y tend génériquement vers +∞ aux bords. Il existe donc un unique θrelax. S'il tombe hors de J, il correspond à des masses négatives. Il n'est alors pas physique, et l'optimum de la face est en une extrémité, où l'énergie est rationnelle.
5. **Seule source d'irrationalité de cette face.** C'est la racine θ* ∈ J du numérateur de φ, de degré ≤ 6. Ce numérateur est équivalent à Pcrit ; le coefficient dominant de det Ψθ est t1⁴. Je n'ai trouvé aucune factorisation.

---

## R4. Identités sans projections (dérivation exacte)

La direction e_y − e_z/ρ est orthogonale à U et à Ṽ. Les rangées y et z donnent :

**(★★)** 2r(1−ρ)(1−2z) + t2ω(y/ρ − z) + t1θu/ρ = 2t2y + [t1q00 + 2t2(α + ρS)]X + 2TαSu

On en tire θ sans Π ni Ω :

t1θ(u/ρ − X) = 2t2y + κX + 2TαSu − 2r(1−ρ)(1−2z) − t2ω(y/ρ − z)

**Reconstruction de η par la rangée w.** Posons Γ = 2rX − 2t2y + rΠ − Ω − r(1−g), avec :

- Π = (2/m)(ry + AX + bz − (a−s)u) ;
- Ω = (2m/9)(2y + BX + 2ρz − αSu).

Les masses de lignes dures valent alors :

- ligne (1,1) : ρSΓ/(t1X) ;
- ligne (0,1) : ρS(1 − Γ/(t1X)) ;
- ligne (2,0) : η = v1 − ρSΓ/(t1X).

La faisabilité exige donc 0 ≤ Γ ≤ t1X, v1 ≥ ρSΓ/(t1X), et 1 − ρS − v1 + ρSΓ/(t1X) ≥ 0.

L'identité (★★) n'est contradictoire ni avec ST ni avec les contrastes à elle seule. Elle ne suffit pas à exclure.

---

## Ce qui reste ouvert

- **Le signe de φ(θlo) et de φ(θhi)** sur la région ciblée. C'est le seul obstacle restant pour cette face. Je ne le conjecture pas.
- **La branche Ψθ singulière sur J**, soit le cas D = 0.
- **Les autres triangles et événements doux**, non traités ici.
- **Pour un vrai contre‑exemple,** il faudrait des entiers tels que φ(θlo) < 0 < φ(θhi). θ* s'isole alors par bissection rationnelle exacte, puisque φ est monotone. Il faudrait encore vérifier l'admissibilité et la condition sur Γ, puis l'irréductibilité du polynôme de degré 6. Rien de cela n'a été calculé.

**Entrées suggérées pour le registre :**

- R1 et R5 : preuves analytiques ;
- R3 : preuve analytique sous l'hypothèse Ψθ ≻ 0 sur J ;
- R2 et R4 : dérivations manuscrites à recompiler symboliquement ;
- exclusion π = 0 / π = p00 : **ouverte**.
