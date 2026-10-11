# Revue boucle 36 — branche extérieure 1000/P2

Aucun outil n'a été utilisé, et aucun fichier ni contact n'a servi. Tout ce qui suit est du raisonnement écrit. Les nombres de la §4 sont des calculs flottants faits à la main.

## 0. Verdict

- **Pas d'exclusion analytique universelle obtenue**, et pas de famille IG irrationnelle.
- **Réduction structurelle prouvée (CV)** : sur la face 1000/P2, l'énergie est **convexe** en τ. Sa dérivée vaut exactement (2c/3)(xy+zu).
- Sous μ1≤1 et ρ+αS≤1, le bord inférieur du segment est le couplage **sans aucune cooccurrence** N, qui est rationnel.
- La branche entière se ramène donc au **signe d'un seul nombre rationnel** φ_N. Il n'y a ni intervalle HO, ni inversion, ni singularité à traiter.
- Si φ_N=0, l'énergie est rationnelle. Une irrationalité par cette face exige φ_N<0 **strictement**.
- **Cible m13** : la résolution à la main donne φ_N≈+0,148>0. Si le calcul exact le confirme, la branche 1000/P2 de la cible est exclue.

## 1. Lemme CV (preuve analytique, élémentaire)

**Le segment.** Fixer la couche 2 au couplage B2* imposé par P2 : τ′=τ′m, sans cooccurrence. Ce couplage est unique :
- cube2 : 100=2α, 010=τ′m, 001=2ρS, le reste en 000 ;
- ligne2 : (1,0)=ν′, (0,1)=αS, le reste en (0,0).

En couche 1, prendre en unités c/3 :
- cube : q100=τ, q010=2ρ−t, q001=2αS−t, q011=t, avec t=τ−2+2ρ+2αS ;
- ligne : ℓ10=ν=4α−τ, ℓ01=ρS, ℓ00=1−ν−ρS.

Tous les degrés restent égaux à 1. On a donc p′L_Bp = 3‖p‖² − Σ B_e p_e², et

  F(τ) = sup_p Ψ_τ(p),  Ψ_τ(p) = 2δp − 3‖p‖² + Σ_e B_e(τ) p_e².

**Convexité.** Ψ_τ est affine en τ, donc F est convexe, y compris aux bords singuliers.

**Dérivée.** Calcul de Σ dB_e p_e², avec p_IJK = G1 + xI + zJ + uK et Λ_n = G1′ + xn :
- cube : (G1+x)² − (G1+z)² − (G1+u)² + (G1+z+u)² = 2G1x + x² + 2zu ;
- ligne : −Λ1² + Λ0² = −2G1′x − x² ;
- comme G1−G1′ = y en jauge, la somme vaut (c/3)·2(xy+zu).

D'où, pour tout maximiseur p_τ :

  **F(τ′) ≥ F(τ) + (τ′−τ)(2c/3)φ(p_τ), avec φ = xy + zu.**

**Contrôles de cohérence.**
- F′=0 redonne exactement P2 : y=−zu/x.
- Le même calcul sur 1110 donne φ = xy + x(z+u) − zu, ce qui reproduit la correction SY.

**Bord inférieur = couplage sans cooccurrence.** La contrainte de ligne est τ ≥ 4α+ρS−1. Comme 4α+ρS+2ρ+2αS = 3μ1 pour tout s, on obtient l'équivalence

  4α+ρS−1 ≤ 2−2ρ−2αS ⟺ μ1 ≤ 1.

Sous μ1≤1 et ρ+αS≤1, on a donc τ_lo = τ_N = 2−2ρ−2αS. En ce point :
- t=0 ;
- ℓ00 = 3(1−μ1) ;
- N n'a aucune cellule à deux marques, dans les deux couches.

**Corollaires.**
1. τ ↦ φ(p_τ) est non décroissante. P2 admet donc au plus un intervalle de racines.
2. Si un optimum global est dans la face stricte, il minimise F sur le segment, donc φ(p_N) ≤ 0.
3. Si φ(p_N) = 0, F(τ*) = F(N) = δ′L_N^†δ. Cette valeur est rationnelle, car N et δ sont rationnels.
4. Si φ(p_N) > 0, l'intérieur de la face est exclu, sans aucune hypothèse x>max(z,u).
5. Dans tous les cas, F(N) est un majorant rationnel de E.

**Portée.** C'est du Danskin/convexité, outil connu. L'apport est seulement le raccord exact de la face dure au couplage N.

## 2. Système en N (dérivation à contre-vérifier contre EE/EY)

Notations : y = D = (b−a)−(b′−a′), stationnarité 3p_v − Σ_{e∋v} B_e p_e = δ_v. Différence marqué/non marqué de chaque type :

- **(Ex)** 2x + [c(νx + 2ρz + 2αS·u + 2ρS·w) + h(τ′z + 2ρS·w)] / (6l(1−α)) − c(τ−2α)y / (6lα(1−α)) = 1
- **(Ez)** 2z − ctu/(6rρ) + [c(τx + (2αS−t)u) + h(2αx + 2ρS·w + ν′z + 2αS·u)] / (6r(1−ρ)) − h(2ρ−τ′)y / (6rρ(1−ρ)) = 1
- **(Eu)** 2u − ctz/(3lαS) + [c(τx + (2ρ−t)z) + hν′z] / (3l(1−αS)) = 1
- **(Ew)** 2w + [cνx + h(2αx + τ′z)] / (3r(1−ρS)) = 1
- **(EY)** l'équation fournie.

En N, t=0. Aucune autre équation n'est nécessaire.

**Faits structurels**
- Les équations du singleton S, (Eu) et (Ew), **ne contiennent pas y**. y ne se couple que par (Ex), (Ez) et EY.
- **Lemme de signe (prouvé).** Si s=+1 et que les hypothèses P2 tiennent, alors τ−2α>0 sur tout le segment et 2ρ−τ′m>0.
  - Première inégalité : α+αS+ρ = 2α+ρ−1/l ≤ 1 − 1/(3l) − 1/(3r) < 1.
  - Seconde inégalité, cas τ′m>0 : 2α+τ′m+2ρS ≤ 2 donne α+2ρ ≤ 1 + 1/(3l) − 2/(3r), donc 2ρ+αS < 1.
  - Les coefficients de x et z dans EY sont donc strictement positifs.
  - Le seul terme qui pousse y vers le négatif est la constante −3m/Ω, d'ordre O(1/m).
- **Critère suffisant d'exclusion.** y_N ≥ 0 avec x_N ≥ 0 et z_N·u_N ≥ 0 implique φ_N ≥ 0. La positivité générale de x_N, z_N, u_N n'est pas prouvée ici.

## 3. Ce qui manque pour l'universel

- Il faut minorer φ_N = x_N·y_N + z_N·u_N pour tous les paramètres de la branche.
- Le système en N est linéaire et rationnel en (l, r, aL, aH, s). Le test est donc **une fonction rationnelle explicite** des paramètres, et non une collection de cas.
- Je n'ai pas établi son signe en général. Le scénario dangereux est s=+1 avec m petit, où −3m/Ω≈−0,2.
- Je ne prétends à aucune exclusion asymptotique.

## 4. Cible m13 r5 l8, s=+1 (découverte numérique, calcul à la main)

Données : c=11, h=2, Ω=191, τ_N=11/10, ν_N=2/5, τ′=1/20, ν′=3/4.

**En τ=11/10 (point N).** Les cinq équations ont été vérifiées par substitution :

| x | z | u | w | y | φ_N |
|---|---|---|---|---|---|
| 0,37153 | 0,33626 | 0,32002 | 0,37635 | **+0,10849** | ≈ **+0,148** |

**En τ=1,3.** y≈+0,2275 et φ≈0,237. φ est croissante, ce qui est cohérent avec CV.

**Conséquences prédites**
- F′(τ_N⁺) ≈ +1,09 en unités internes.
- P2 exigerait y = −zu/x ≈ −0,29. On en est loin.
- La normalisation EE donne E(N) ≈ 2,8856, majorant de E de la cible.

**À faire par Root, en exact.** Résoudre le système rationnel en τ=11/10 et confirmer φ_N>0. Cela exclut seulement la branche 1000/P2 de la cible. Les branches 1110, couche 2 dure et centrales restent à traiter.

## 5. Statuts

- **Preuve analytique** : CV et corollaires 1–5, raccord μ1≤1 ⟺ bord N, lemme de signe s=+1.
- **Dérivation non revue** : équations (Ex)–(Ew), à comparer avec les identités EE/EY de Claude35.
- **Numérique flottant** : valeurs de la cible.
- **Non établi** : exclusion universelle, positivité de x_N, z_N, u_N, irrationalité IG, nouveauté historique.
