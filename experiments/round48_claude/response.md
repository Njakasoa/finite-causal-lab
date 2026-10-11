# Mission 48 — branche p11, régime mixte central/extérieur

## 0. Statut

**Objectif non atteint.** Je n'ai ni contradiction universelle p11, ni contre-exemple rationnel.

Ce que j'apporte est une réduction exacte qui n'est pas une dualité :

- **Mécanisme de la réduction.** À (λ,ν) fixé, la stationnarité complète devient un système linéaire 5×3 en (θ̂,η̂,ξ). Les deux corrections de rang 1 s'isolent dans exactement deux équations scalaires.
- **Conséquence 1.** Toutes les fenêtres de masses et de ST ne dépendent que des parties physiques positives.
- **Conséquence 2.** Les cas D=0 ne demandent aucune inversion de K.
- **Ordres.** Les deux ordres λ<ν et ν<λ sont traités sans distinction.

Je donne aussi un lemme de signe (Pλ≥0) et deux identités correction-free à coefficients signés.

**Étiquette.** Tout ce qui suit est **[DM] : dérivation manuelle non contrôlée par calcul**. Rien n'a été exécuté, aucun fichier n'existe. Les seuls contrôles faits sont des recoupements à la main, signalés comme tels.

---

## 1. Identité de branche [DM]

Les directions libres des masses dures sont les suivantes :

- θ : +cube100, −cube010, −cube001, +cube011, +ligne01, −ligne11.
- η : −ligne10, +ligne20, +ligne01, −ligne11.

Les formes quadratiques correspondantes valent :

- Qθ(v) = Σ±q = **2(xw − xy − uz)**
- Qη(v) = **2x(w − x)**

Calcul détaillé de Qθ : q100 = 2x²−2xy+2y², q010 = 2(y+z)², q001 = 2y²+2u²−2yu, q011 = 2(y+z)²+2u²−2u(y+z), q01 = 2w², q11 = 2x²+2w²−2xw. Leur somme signée donne 2(xw−xy−uz).

Donc M(θ,η) = M0 + t1θ·Bθ + t1η·Bη, avec :

- Bθv = (w−y, −x, −u, −z, x)
- Bηv = (w−2x, 0, 0, 0, x)

Pour x≠0, la branche 1000 est exactement {Qθ = 0, Qη = 0}, c'est-à-dire w = x et y = x − uz/x.

**Conséquences :**

- θ̂ = t1θ et η̂ = t1η sont exactement les multiplicateurs de Lagrange des deux équations de branche pour F(v) = 2b5·v − vᵀM0v.
- Cela explique pourquoi K et d ne dépendent ni de θ ni de η.
- Recoupement : cette identité redonne Cλ ∝ NU·Ry − NX·Rz, ce que j'ai vérifié à la main ligne par ligne.

## 2. Linéarisation à (λ,ν) fixé [DM]

Posons p = (1, 1−λν, λ, ν, 1), v = Xp, ξ = 1/X > 0 et m = M0p. Alors :

- Bθp = (λν, −1, −ν, −λ, 1)
- Bηp = (−1, 0, 0, 0, 1)

**Système (S)** : m + θ̂·Bθp + η̂·Bηp = ξ·b5, soit 5 équations linéaires en (θ̂, η̂, ξ).

Cela donne immédiatement :

- θ̂ = m_y + (2s/3)ξ
- ξ = (m_z − ν·m_y)/βz = (m_u − λ·m_y)/βu
- η̂ = ξ·b5w − m_w − θ̂

avec βz = 2b(1−g) + 2sν/3 et βu = (a−s)(1−f) + 2sλ/3.

**Lemme : βz > 0 et βu > 0** pour s = ±1 et λ,ν < 1.

- Cas s = −1 pour βz : il se réduit à 3bk > k, avec k = r−b ≥ 1.
- Cas s = −1 pour βu : il se réduit à (3a+1)(k−1) > 0, avec k = l−a ≥ 2.
- Cas s = +1 : les deux sont immédiats.

Donc X > 0 ⇔ m_z − ν·m_y > 0.

**Aucune inversion de K n'intervient, donc D = 0 est couvert.** La matrice [Bθp | Bηp | b5] est de rang 3, car b5z > 2/3 > |2sν/3|. En conséquence, (θ̂, η̂, ξ) est unique s'il existe.

**Fenêtres, toutes linéaires en (θ̂, η̂, ξ) :**

- θ̂ ∈ t1·[max(0, 2ρ+2αS−2), min(2ρ, 2αS)]
- η̂ ∈ t1·[0, 1−ρS]
- θ̂ + η̂ ∈ t1·[v0−ρS, v0]
- ST : 2 ≤ ξ ≤ ξmax := min( 2(λ+ν) + 2c(1−λ)/(3l), 4 − 2h(1−λ)/(3r) )

L'inégalité ξmax ≥ 2 impose en particulier λ + ν + c(1−λ)/(3l) ≥ 1.

## 3. Séparation des corrections [DM]

L'annulateur de {v0vec, w0vec} est de dimension 3. En voici une base, chaque vecteur ayant été vérifié orthogonal aux deux :

- y1 = (0, ρ, −1, 0, 0)
- ỹ2 = (3rρS, hαρS, 0, 0, 2(l+r)α)
- ỹ3 = (0, (l+r)αSρS, 0, 3rρS, −cαS)

**Fait vérifiable : s disparaît de chaque yk·b5.**

- y1·b5 = −2ρr(1−ρ)
- ỹ2·b5 = 2αρS·r·[3l(1−α) + (l+r)(1−ρ)]
- ỹ3·b5 = rαSρS·[3l(1−α) − c(1−ρ)]

En notant m^ph = t1·h + t2·s (parties physiques ci-dessous), on obtient trois équations **sans corrections** :

- **(E1)** (ν−ρ)θ̂ + 2ρr(1−ρ)ξ = G1 := m^ph_z − ρ·m^ph_y
- **(E3)** Ψθ̂ + cαS·η̂ + rαSρS[3l(1−α) − c(1−ρ)]ξ = G3 := ỹ3·m^ph, avec Ψ = (l+r)αSρS + 3rρSλ + cαS > 0
- **(E2)** [3rρSλν − hαρS + 2(l+r)α]θ̂ + [2(l+r)α − 3rρS]η̂ − ỹ2·b5·ξ = −ỹ2·m^ph

Les **corrections n'entrent que dans deux équations scalaires.** Posons r := m^ph + θ̂Bθp + η̂Bηp − ξb5. Il faut alors :

- **(C1)** r_y − 2r_w/ρS = (6r/(l+r))·⟨v0vec, p⟩
- **(C2)** r_y + r_w/ρS = (2(l+r)/3)·⟨w0vec, p⟩

avec :

- ⟨v0vec, p⟩ = a + r(1−λν) + bλ − (a−s)ν − (b+s)
- ⟨w0vec, p⟩ = 2 − 2α + ρS + 2ρλ − αSν − 2λν

**Si Δ := det(E1, E2, E3) ≠ 0**, alors (θ̂, η̂, ξ)(λ,ν) est une fonction rationnelle **indépendante des corrections**, et toutes les fenêtres du §2 sont correction-free. Si Δ = 0, une combinaison y annule Bθp, Bηp et b5, et y·m^ph = 0 devient une condition pure sur (λ,ν), à traiter séparément.

## 4. Lignes physiques sur p (θ = η = 0) [DM]

Notations : S = 4 − 2α − 2ρS, L11 = 6 − 2α − 4ρ − 2ρS, L21 = 3μ2 − 6.

**Parties dures :**

- hx = (2−2ρ−2αS)(1+λν) + 2(1−ρS) + v0
- hy = 2 + 2ρ + 2αS + 4ρλ − 4λν − 2αSν
- hz = 4ρ(1+λ−λν)
- hu = 2αS(2ν − 1 + λν)
- hw = 2ρS − v0

**Parties douces :**

- sx = (2−2ρS)(1−λ) + 2αλν
- sy = 6 − 2α − 2ρS + (4−2α−2ρS+4ρ)λ − 2αSν − 6λν
- sz = 4ρ + (10−4α−4ρS)λ + (6−2α−4ρ−2ρS−2αS)ν + (−4+2α−4ρ+2ρS)λν
- su = L11(2ν − 2 − λ + 2λν) − 2L21(1 + λ − λν − ν)
- sw = (2−2α)(1−λ) + 2ρSλν

**Recoupement manuel.** J'ai vérifié pᵀs = Σ masses·q(p) aux points (λ,ν) = (0,0), (1,0), (0,1), (1,1), et pᵀh = 6 aux points (0,0) et (1,1). C'est un contrôle partiel : ligne par ligne, seules les sommes pondérées sont recoupées.

## 5. Conséquences signées [DM]

**G1 explicite :**

G1 = t1·ρ[2 − 2ρ − 2αS + 4(1−ρ)λ + 2αSν] + t2·[2ρ(σ−1) + Pλ·λ + (L11 − 2αS(1−ρ))·ν + 2(σ+ρ−2)·λν]

avec σ = α + ρS ∈ [1, 2] et Pλ = 10 − 4σ − 4ρ + 2ρσ − 4ρ².

**Lemme Pλ ≥ 0.**

- L11 ≥ 0 équivaut à ρ ≤ (3−σ)/2.
- La dérivée ∂ρPλ = −4 + 2σ − 8ρ est strictement négative.
- Le minimum vaut donc (σ−1)(5−2σ), qui est ≥ 0 sur [1, 2].
- Le terme constant 2ρ(σ−1) ≥ 0 vient du triangle haut.

**Nécessaire par (E1), avec 0 ≤ θ̂ ≤ 2t1·min(ρ, αS) et 2 ≤ ξ ≤ ξmax :**

- Si ν ≥ ρ : 4ρr(1−ρ) ≤ G1 ≤ 2ρr(1−ρ)·ξmax + 2(ν−ρ)·t1·min(ρ, αS).
- Si ν ≤ ρ : G1 ≤ 2ρr(1−ρ)·ξmax.

Toute zone qui viole ces bornes est exclue, sans criticité et sans corrections. **Je n'ai pas démontré qu'une telle zone recouvre une partie non vide du régime mixte.** Heuristiquement, quand ν ≤ ρ, ρ est petit et λ est d'ordre 1, le terme t2·λ·Pλ semble dépasser 8b, mais ce n'est pas prouvé.

**(E3)** θ̂ et η̂ y apparaissent avec des coefficients strictement positifs. On en tire la fenêtre nécessaire :

0 ≤ G3 − ξ·ỹ3·b5 ≤ t1·[2·min(ρ, αS)·Ψ + (1−ρS)·cαS]

## 6. Ce qui reste, sans grille

**Q\*** : pour (λ,ν) ∈ (0,1)², λ ≠ ν, dans le régime a1 < μ1 < 2 ≤ μ2 < 3, la solution (θ̂, η̂, ξ) de (E1–E3) viole-t-elle une des fenêtres du §2 ?

- **Si oui, partout** : on obtient l'exclusion universelle p11, sans (C1) ni (C2).
- **Sinon** : seuls les points satisfaisant aussi (C1) et (C2) subsistent (ensemble fini générique). Le témoin rationnel est alors à chercher là.

**Hypothèses à contrôler par Root :**

- les lignes du §4 ;
- les trois produits yk·b5 ;
- les cas Δ = 0 ;
- les masses nulles (fenêtres fermées, sous-supports inclus) ;
- les bords μ2 = 2 (L21 = 0) et α + ρS = 1.

**Hors du périmètre de ce travail :** la collision λ = ν, qui implique un support à colonnes supplémentaires distinct, et tout ce qui concerne p10.
