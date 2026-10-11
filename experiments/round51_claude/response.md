# Branche à une paire dure (motif 1000) : compte rendu

## Statut

- **Aucune obstruction universelle n'est démontrée, et aucun contre-exemple n'a été trouvé.**
- Plusieurs résultats sont établis analytiquement, à la main. Aucun n'a été vérifié par calcul exact, car la consigne excluait les outils. Ils sont repérés **[PA]**.
- Les points non établis sont repérés **[NE]**.
- Rien n'a été écrit dans le dépôt : ni registre, ni `STATE.md`, ni notes de session. Je peux le faire sur autorisation.
- Aucune revendication de nouveauté.

Notations utilisées dans tout le compte rendu :

- Y := y + zu/x. L'équation dure s'écrit Y = τ_h := ε_h·x + L_h·w.
- m_0 = 1 − ρS et m_1 = ρS sont les masses des lignes de la couche 1.
- (I) marque l'exposant aux deux catégories L de la couche 2, de masses 1 − αS et αS.

---

## 1. Couche 1 : face dure et fenêtres d'utilisabilité [PA]

**Duaux.** On a π_I = π_J = π_K = zu et une constante −zu.

Les coûts réduits hors de la face sont :
- 000 : zu
- 110 : z(x−u)
- 101 : u(x−z)
- 111 : x(z+u) − zu

Ils sont tous strictement positifs dès que x > max(z,u). La face est donc exactement tendue.

**Pourquoi θ est libre.** On minimise d'abord en I. L'interaction résiduelle en (J,K) vaut :

Δ̃₁ = zu − x·min(zu/x, z, u, z+u−zu/x) = zu − zu = 0.

La projection (J,K) est donc dégénérée. C'est exactement la source du paramètre libre θ.

**Fenêtres pour que la paire soit utilisable.** On note ν = 4α − 2 + 2ρ + 2αS − θ, avec θ ∈ (max(0, 2ρ+2αS−2), min(2ρ, 2αS)).

| cas | (L0;L1) | Y | w | ν utilisable | n_o (singleton) |
|---|---|---|---|---|---|
| A | (01;0) | 0 | w>0 | 0 < ν < 1−ρS | 0 |
| B | (1;01) | w | w<x | 1−ρS < ν < 1 | 1 |
| C | (12;1) | x | w<x | 1 < ν < 2−ρS | 1 |
| D | (2;12) | x+w | w>0 | 2−ρS < ν < 2 | 2 |
| E | (12;0) | x | w>x | 1−ρS < ν < 2(1−ρS) | 0 |
| F | (2;01) | w | w>x | 2(1−ρS) < ν < 2−ρS | 2 |

**Distinction tendue / utilisable.** Aux bords w = x, la seconde catégorie devient une paire tendue. Elle a alors une masse forcée nulle ou pleine. Ce n'est donc pas une seconde paire utilisable.

---

## 2. Lemme d'exposition (direction θ) [PA]

Le long de la face (dp/dθ = −1), on a M(θ) = M₀ − t₁θD. Les seules entrées non nulles de D sont :

D_xx = −2ε_h, D_xy = 1, D_zu = 1, D_xw = −L_h.

Il en découle :

d := Dv = (−ε_h·x − zu/x, x, u, z, −L_h·x), avec vᵀDv = 0, donc v·d = 0.

Conséquences :

1. **L'exposition ne fixe pas θ.** Le coût de transport est plat en θ, et vᵀMv ne dépend pas de θ.
2. **C'est la stationnarité globale qui fixe θ, de façon unique** (car d_y = x > 0) :
   t₁·θ·x = (M₀v)_y + 2s/3.
3. **Équations sans θ.** Il en reste quatre, indépendantes de θ : q·(M₀v − b) = 0 pour q ∈ d^⊥. Une base explicite :
   - (0, u, −x, 0, 0)
   - (0, z, 0, −x, 0)
   - (0, L_h, 0, 0, 1)
   - (x, ε_h·x + zu/x, 0, 0, 0)
4. **Certificat PSD exploitable.** M_zz et M_uu ne dépendent pas de θ, d'où la condition nécessaire :
   (M⁰_zu − t₁θ)² ≤ M_zz·M_uu.

   Les termes valent :
   - M⁰_zu = −t₂R₂ + 2b(a−s)/(l+r) + 4(l+r)b(a−s)/(9lr)
   - M_zz = 6b − 2t₁ρ − t₂(μ_I + Q₂) − 2b²/(l+r) − 8(l+r)b²/(9r²)
   - M_uu = (a−s)[2 − 2(a−s)/(l+r) − 2(l+r)(a−s)/(9l²)], qui est > (a−s)/3

**Fait général.** Toute direction libre d'un plan optimal (θ, découpage de fibre, paire) agit sur Mv par un vecteur orthogonal à v.

---

## 3. Couche 2 : rigidité (J,K) et catalogue exhaustif des supports doux [PA]

**Lemme de rigidité.** On minimise en I avec la pente π_I = zσ. L'interaction résiduelle vaut :

Δ̃₂ = xw − z·min(σ, x, w, x+w−σ)₊ ≥ xw − z·min(x,w) > 0, car z < x.

Elle est strictement positive pour tout σ. Par conséquent, **la projection (J,K) de tout plan optimal de la couche 2 est l'unique couplage anti-monotone**, et elle est indépendante de v :

- q₁₁ = 2(α+ρS−1)₊
- q₀₀ = 2(1−α−ρS)₊
- q₁₀ = 2α − q₁₁
- q₀₁ = 2ρS − q₁₁

Le support S_JK est donc {10, 01}, plus 11 si α+ρS > 1, ou plus 00 si α+ρS < 1. Ce contraste avec Δ̃₁ = 0 explique pourquoi seule la couche 1 possède une face libre.

**Paramétrage par σ.** Les seuils sont les suivants.
- Seuil de fibre : τ_JK = Jx + Kw. La fibre (J,K) prend I = 1 si τ_JK < σ, et I = 0 si τ_JK > σ.
- Seuils de ligne : ℓ_εL = y + uL + εz. La catégorie L prend n = ε+1 au-dessus de ℓ_εL.

La balance donne Σ q_JK·i_JK + Σ m_L·n̄_L = 4ρ, avec I(σ) monotone et des sauts aux seuils.

**Catalogue exhaustif.** Chaque support doux est de l'un des types suivants :
- **G_c(JK)** : σ = τ_JK seul. Une fibre est scindée et les lignes sont des singletons.
- **G_l(ε,L)** : σ = ℓ_εL seul. Une paire de ligne est présente et les fibres sont pures.
- **P (plateau)** : σ strictement entre deux seuils. Cela exige l'identité rationnelle 4ρ = somme partielle de sauts, ce qui est possible avec des entiers.
- **Dégénérescences** : liaison fibre-ligne (§4) ; x = w (deux fibres scindées) ; z = u (ℓ₁₀ = ℓ₀₁).

**Comptage.** Si toute colonne tendue est utilisable, chaque type donne un système carré.
- G et P : (v, θ) pour 6 inconnues, face à Mv = b plus l'équation dure, soit 6 équations.
- Chaque dégénérescence ajoute 1 équation et 1 masse libre.

**Le comptage ne fournit donc aucune obstruction.** Seule une colonne tendue mais non utilisable surdétermine le système, et seulement d'une unité.

**Position des seuils sous l'équation dure.** On a ℓ_εL = τ_h + δ_εL avec :
- δ₀₀ = −zu/x
- δ₁₀ = z(x−u)/x
- δ₀₁ = u(x−z)/x
- δ₁₁ = x − (x−u)(x−z)/x

Ils s'ordonnent ainsi :

τ_h − x < ℓ₀₀ < τ_h < ℓ₁₀, ℓ₀₁ < ℓ₁₁ < τ_h + x, avec ℓ₁₀ ≶ ℓ₀₁ selon que z ≶ u.

**Réductions déterministes** (ce sont de vraies réductions, valables par régime de populations) :
- **Cas A.** ℓ₀₀ est le plus petit seuil.
  - Si 4ρ < 1−αS, alors σ = y et le support est entièrement déterminé : cube (0,J,K), L0 ∈ {0,1} avec masse 4ρ sur n=1, et L1 en n=0.
  - Si 4ρ > 1−αS, alors L0 vérifie n ≥ 1.
- **Cas D.** ℓ₁₀, ℓ₀₁ et ℓ₁₁ dépassent tous les seuils de fibre.
  - Si 4ρ > 4−αS, alors σ = ℓ₁₁ : le cube est saturé, L0 vaut n=2, et L1 porte la paire (1,2).
  - Si 4ρ > 3−αS, le cube est saturé.

---

## 4. Liste finie des liaisons [PA]

Une liaison impose τ_JK − τ_h = δ_εL, avec K = 1−L_h. J'ai revérifié que K ≠ L_h, ce qui équivaut à exclure (x−z)(x−u) = 0. Il y a 16 liaisons possibles :

- **A** : fibre (0,1), avec w ∈ {δ₁₀, δ₀₁, δ₁₁}.
- **B** :
  - fibre (0,0), seulement si α+ρS < 1, avec w = zu/x et la paire (0,0) ;
  - fibre (1,0), avec w = x − δ_εL et (ε,L) ≠ (0,0).
- **C** :
  - fibre (1,1), seulement si α+ρS > 1, avec w = δ_εL et (ε,L) ≠ (0,0) ;
  - fibre (0,1), avec w = x − zu/x et la paire (0,0).
- **D** : fibre (1,0), avec w = zu/x et la paire (0,0).
- **E** : fibre (0,1), avec w = x + δ_εL et (ε,L) ≠ (0,0).
- **F** : fibre (1,0), avec w = x + zu/x et la paire (0,0).

**Précision sur « deux liaisons ».** Les deux alternatives u = z ou x = u+z sont bien celles de deux *équations* de liaison : on a δ = δ' ou δ₁₁ − δ₀₀ = x. Mais dans un plan optimal, σ est unique. Deux liaisons réalisées imposent donc la même fibre et δ₁₀ = δ₀₁, c'est-à-dire **u = z seulement**. L'alternative x = u+z correspond à deux pentes distinctes, jamais utilisables simultanément.

---

## 5. Identités de stationnarité [PA]

Les formes normalisées utilisent 2t₁+t₂ = l et t₁+2t₂ = r. On note Φ = 2(U·v)/(l+r) et Ψ = 2(l+r)(V·v)/(9l²r²).

- **(E_u)** : 2u − 2(l+r)y/(3l) − z(t₁θ + t₂R₂)/(a−s) + Φ + rΨ = 1 − f
- **(E_w)** : 2w − 2(2r−l)y/(3r) − [t₁xR₁ + t₂(x·q₁₁ + z·P_IK)]/(b+s) + Φ − lΨ = 1 − g
  - Cette équation est sans θ si L_h = 0, et R₁ = 0 dans les cas A et E.
- **Identité de covariance (y,z)**, sans Φ ni Ψ :
  t₁·Cov₁ + t₂·Cov₂ = 2b(1−ρ)(3z−1), où :
  - Cov₁ = Σ_cube1 (J−ρ)·val = 2ρ(1−ρ)z − ρ(2−2ρ−2αS)x − 2ραS·u + θ(u−ρx)
  - Cov₂ = Σ_cube2 (I−ρ)·val + Σ_ligne2 (n−2ρ)·val

  Les poids de Cov₂ sont de somme nulle.

Je n'ai trouvé aucune contradiction de signe générale à partir de ces identités **[NE]**.

---

## 6. Énergie : rigidité et limite des obstructions énergétiques [PA]

On pose E(v) := max_π E_π(v), avec E_π = ½vᵀM_πv − b·v. C'est l'enveloppe des coûts minimaux, puisque t₁ > 0 et t₂ > 0.

**Théorème.** Soit 𝒮 l'ensemble des couples (v, π) tels que π est optimal en v, M_πv = b et M_π ⪰ 0. Alors :

1. Tout point de 𝒮 minimise E globalement, avec E(v) = −½·b·v. Plus précisément :
   E(v') ≥ E(v) + ½(v'−v)ᵀM_π(v'−v).
2. Si (v,π) et (v*,π*) sont dans 𝒮, alors :
   - π est optimal en v*, et π* est optimal en v ;
   - M_π·v* = b ;
   - v − v* ∈ ker M_π ∩ ker M_π* ;
   - b·v = b·v*.
3. Si M_π ≻ 0, le point stationnaire PSD est unique.

**Conséquences pour cette branche :**
- Toute comparaison d'énergie par vecteur test est plus faible que (M ⪰ 0, Mv = b). **Une obstruction énergétique ne peut rien apporter au-delà de la PSD.**
- En revanche, s'il existe pour des paramètres donnés un point admissible connu hors de la quadrique y + zu/x = ε_h·x + L_h·w, alors la branche est vide pour ces paramètres.
- L'exclusion universelle se ramène donc à exhiber un tel point pour tous les paramètres **[NE]**.

**Condition nécessaire indépendante du plan.** Le bloc M_SS pour S = {y,u,w} ne dépend d'aucun plan. Il donne :

b_Sᵀ·M_SS⁻¹·b_S ≤ b·v, et M_SS ⪰ 0 est une condition portant sur les seuls paramètres.

Les entrées valent :
- M_yy = (8r+2l)/3 − 2r²/(l+r) − 8(l+r)/9
- M_ww = (b+s)[2 − 2(b+s)/(l+r) − 2(l+r)(b+s)/(9r²)]
- M_uw = −2(a−s)(b+s)/(l+r) + 2(l+r)(a−s)(b+s)/(9lr)
- M_yu = (a−s)[−2(l+r)/(3l) + 2r/(l+r) + 4(l+r)/(9l)]
- M_yw = (b+s)[−2(2r−l)/(3r) + 2r/(l+r) − 4(l+r)/(9r)]

---

## 7. Non établi et suites proposées

**[NE] Points ouverts :**
- l'exclusion de chaque type doux (G_c, G_l, P, 16 liaisons, x = w, z = u) dans les cas A à F ;
- l'existence d'un contre-exemple.

**Suites proposées :**
1. Pour chaque type, résoudre le système carré de 6×6 en rationnels exacts. On élimine θ par §2.2 et on impose les fenêtres de §1, les coûts réduits et le mineur (z,u).
2. Recenser les points admissibles déjà connus dans d'autres branches, puis appliquer le théorème du §6.2.
3. Vérifier symboliquement les formules du §5 et du §6 avant toute inscription au registre.