# Boucle 35 — point-selle global dur hors de V : réponse de Claude (Opus 5.5)

**Conditions.** Un seul appel, sans outil ni contact. Les calculs sont faits à la main en arithmétique exacte, puis recoupés sur les données COX. Tout doit être revérifié par le checker de Sol avant inscription au registre. Aucune nouveauté historique n'est revendiquée.

## 0. Verdict

1. **Équation de type EY.** Elle est exacte et vaut pour tout couplage optimal invariant A2/S1. Elle ne dépend du couplage que par deux scalaires : la masse τ des marques I dans le cube 1 et la masse τ′ des marques J dans le cube 2. S'y ajoutent une formule linéaire exacte de l'énergie (EE) et le système complet de stationnarité (EX, EZ, EU, EW), exprimé en covariances par paires.
   - Contrôles sur COX : EE redonne exactement E = 2486187/450938. EU, EW et EY donnent la même droite exacte en (τ, τ′).
2. **Lemme SY (signe de y).** Dans une couche dure, une moyenne extérieure force, via les masses positives des lignes, le signe de y : μ1 ≤ 1 impose y < 0, μ1 ≥ 2 impose y > 0, et l'image miroir vaut pour la couche 2.
3. **Théorème EO (exclusion énergétique).** EY combiné à SY et aux bornes MC exclut les deux tétraèdres durs pour une famille explicite. Le critère est unilatéral en s : s = −1 pour la couche 1 avec μ1 ≤ 1, s = +1 pour la couche 2 avec μ2 ≤ 1, et les variantes μ ≥ 2 de signe opposé.
4. **Instance IG réelle : m = 8, r = 3, q ≡ 20 mod 45.** EO exclut le tétraèdre 1000 dans la couche 1 (y > 20/213 serait forcé alors qu'il faudrait y < 0). Le tétraèdre 1110 n'y est pas exposable, et la couche 2 ne peut pas être dure car S n'a pas de marque haute. C'est une exclusion complète des supports durs pour cette classe.
5. **Hors du domaine d'EO.** Le lemme P2 verrouille la couche douce au sommet rationnel de V2. Il reste un système explicite de 5 équations linéaires plus une quadrique en (x, y, z, u, w, τ).
6. **Où chercher un IG irrationnel.** Le terme constant −3ms/Ω d'EY va contre la dureté dans le cas s = −1 (couche 1). Une construction dure hors V doit donc viser s = +1 avec μ1 ≤ 1 en couche 1 (ou le miroir). Il s'agit d'une indication, pas d'un théorème.

## 1. Notations

- Constantes : ω1 = c/3, ω2 = h/3, c = 2l − r, h = 2r − l.
- Ω = 9rl − m² = 7rl − l² − r². Ω > 0 car l/r ∈ (1/2, 2).
- Fractions : α = aL/l, ρ = aH/r, αS = (aL − s)/l = α − s/l, ρS = (aH + s)/r = ρ + s/r.

**Couche 1** (masses normalisées par ω1) :
- Cube (A bas I, A haut J, S bas K) de masse 2, de marginales τ, 2ρ, 2αS. Paires : P_IJ, P_IK, P_JK.
- Ligne (n, L) de masse 1, avec ν = 4α − τ et un total de L égal à ρS. Q_2 = b(n = 2), Q_L = Σ n·L·b.

**Couche 2** (normalisée par ω2) :
- Cube (I, J, L′) de marginales 2α, τ′, 2ρS. Paires : P′_IJ, P′_IL, P′_JL.
- Ligne (n′, K′) avec ν′ = 4ρ − τ′ et un total de K′ égal à αS. Paires : Q′_2, Q′_K.

**Potentiels absolus :**
- A = (a0, a0 + x, b0, b0 + z) ;
- S = (c0, c0 + u, d0, d0 + w) ;
- y = (b0 − a0) − (d0 − c0) ;
- P = somme de p sur les hauts d'un mode A.

## 2. Jauge, contraste et énergie exacte

**Contraste z0.** Le vecteur z0 (−r sur les bas, l sur les hauts, dans tous les modes) est un vecteur propre commun : L_B z0 = (2m²/(3lr)) z0 pour tout B ∈ P. Cela confirme CS. Comme δ ⊥ z0, on a p* ⊥ z0. Il en découle que Σ_hauts p = 0 et que S1 = S2 = 0, où S_j = Σ_{couche j} B_e s_e.

**Jauge.** Avec la convention précédente :

```
a0 = −(P + aL x)/l,   b0 = (P − aH z)/r,
c0 = (2P − (aL−s)u)/l, d0 = (−2P − (aH+s)w)/r,
P = (rl/3m)·Y',   Y' := y − αx + ρz + αS u − ρS w.
```

**(EE)** Comme E = δ·p* = Σ_{sommets marqués} p :

```
E = 2lα(1−α)x + 2rρ(1−ρ)z + lαS(1−αS)u + rρS(1−ρS)w − (2s/3)·Y'.
```

Contrôle sur COX (dénominateur 901876, y = 0, Y′ = 55486,2/901876) :

1758405 + 1510416,6 + 1092168 + 574393,6 + 36990,8 = 4972374,

d'où E = 2486187/450938, **exact**. Ce contrôle confirme aussi P, la jauge, et la relation P_A,H = 118899 qui équilibre les modes.

## 3. Proposition EY (équation de type)

On prend la direction v_y = (−r sur les bas, +l sur les hauts) dans les modes A seulement, et 0 en S. On a v_y ∈ U et δ·v_y = −2ms/3. Les sommes s_e(v_y) valent :

| Cellule | s_e(v_y) |
|---|---|
| cube 1 | l − r |
| ligne 1 | −2r |
| cube 2 | l − r |
| ligne 2 | 2l |

Comme S1 = S2 = 0, v_y′ L_B p = 6mP − m(Γ1 − Γ2). Γ_j, la somme sur le cube j, ne dépend que des marginales :

```
Γ1/ω1 = (2/3)y + x(τ − 8α/3) + (2/3)(ρz + αS u − ρS w),
Γ2/ω2 = −(2/3)y + z(τ' − 8ρ/3) + (2/3)(αx + ρS w − αS u).
```

On obtient alors :

```
(EY)  Ω·(y − αx + ρz + αS u − ρS w) = (3m/2)[c·x(τ − 2α) − h·z(τ' − 2ρ)] − 3ms.
```

- **Invariance miroir.** EY est invariant par l'échange (x,y,z,u,w) → (z,−y,x,w,u), α↔ρ, αS↔ρS, l↔r, c↔h, s→−s, τ↔τ′.
- **Seule équation de type.** Les directions constantes par (mode, type) forment l'espace engendré par z0 et v_y. EY est donc l'unique équation de stationnarité « de type ».

## 4. Système complet de stationnarité

Pour une classe (mode, type) de N sommets dont une fraction θ est marquée, on pose Var = N·θ·(1−θ). La stationnarité s'écrit :

2·(marque) − 1 = Π / Var, avec Π = Σ_{incidences} (indicatrice − θ)·(somme des partenaires).

```
(EX) 2lα(1−α)(2x−1) = ω1[(τ−2α)y + z(P_IJ−2αρ) + u(P_IK−2ααS) + x(2Q_2−αν) + w(Q_L−2αρS)]
                       + ω2[z(P'_IJ−ατ') + w(P'_IL−2αρS)]
(EZ) 2rρ(1−ρ)(2z−1)  = ω1[x(P_IJ−ρτ) + u(P_JK−2ραS)]
                       + ω2[−(τ'−2ρ)y + x(P'_IJ−2ρα) + w(P'_JL−2ρρS) + z(2Q'_2−ρν') + u(Q'_K−2ραS)]
(EU) lαS(1−αS)(2u−1) = ω1[x(P_IK−αSτ) + z(P_JK−2ραS)] + ω2·z(Q'_K−αSν')
(EW) rρS(1−ρS)(2w−1) = ω1·x(Q_L−ρSν) + ω2[x(P'_IL−2αρS) + z(P'_JL−ρSτ')]
```

**Forme variance de l'énergie.**

E = ½[Σ Var + Σ Π] − (2s/3)·Y′.

**Contrôle COX** (support supposé dans V, au plus une marque par cellule, donc toutes les paires nulles). EU, EW et EY donnent chacune exactement la même droite :

9143706·τ − 719246·τ′ = 1917042.

C'est cohérent avec la non-unicité primale de COX, et y = 0 y est compatible avec l'égalité d'échange cube/ligne.

## 5. Lemme SY : le signe de y est forcé par les masses positives

On se place dans une couche 1 dure : x > max(z,u) et z, u > 0. Les coûts réduits sont :
- cube : x·y·I + x·z·I·J + x·u·I·K + z·u·J·K ;
- ligne : x²·[n = 2] + x·w·n·L.

| Cas | Masse positive forcée | Échange | Conclusion |
|---|---|---|---|
| 1000, μ1 ≤ 1 | b(0,0) ≥ t > 0 | −100 −011 +010 +001 ; ligne (0,0)→(1,0) | xy + zu ≤ 0, donc **y ≤ −zu/x < 0** |
| 1110, μ1 ≤ 1 | b(0,0) ≥ 2 − b100 > 0 | −110 −101 +100 +011 ; (0,0)→(1,0) | **y ≤ −(z + u − zu/x) < 0** |
| 1000, μ1 ≥ 2 | b(2,1) ≥ 2 − t > 0 | +100 +011 −010 −001 ; (2,1)→(1,1) | **y ≥ x + w − zu/x > w** |
| 1110, μ1 ≥ 2 | b(2,1) ≥ b100 > 0 | −100 −011 +110 +101 ; (2,1)→(1,1) | **y ≥ w + (x−z)(x−u)/x > w** |

**Compléments :**
- Si μ1 ≤ 1 et w > 0, la ligne est contenue dans {00, 10, 01}.
- Si de plus ν > 0, on a **égalité** xy = −zu. C'est Φ = 0 avec ε = 0, ce qui concorde avec la formule FD.
- **Couche 2 (miroir).** Hypothèses : z > max(x,w) et x, w > 0. Si μ2 ≤ 1, alors y ≥ xw/z > 0. Si μ2 ≥ 2, alors y < −u < 0.

## 6. Théorème EO (exclusion énergétique)

Hypothèses : saddle global, A2/S1, bornes MC 0 ≤ x, z, u, w ≤ ½.

**(i) Couche 1, μ1 ≤ 1, s = −1.** On pose τ_V = max(0, 2 − 2ρ − 2αS). Le tétraèdre 1000 force τ > τ_V (car t > 0) ; le tétraèdre 1110 force τ ≥ max(2 − 2ρ, 2 − 2αS). On pose aussi

B_x = −1/l − ρ + (3m/2Ω)·c·(τ_V − 2α) − 3mhρ/Ω.

Si

```
3m/Ω + ½·min(0, B_x) > 0,
```

aucun tétraèdre dur n'est actif dans la couche 1.

*Preuve.* Le membre de droite d'EY est croissant en τ et en w, décroissant en z, u et τ′. On le minore aux valeurs extrêmes z = u = x, τ = τ_V, τ′ = 4ρ, w = 0. On obtient Ω·(y − x·B_x) ≥ 3m, et donc y > 0, ce qui contredit SY.

**(ii) Couche 1, μ1 ≥ 2, s = +1.** On pose τ_max = min(4α, 2). Si

```
½[α + (3m/2Ω)·c·(τ_max − 2α) + max(0, ρ(3mh/Ω − 1))] < 3m/Ω,
```

alors EY donne y < w, ce qui contredit SY.

**(iii) et (iv).** Ce sont les images miroir : couche 2 avec μ2 ≤ 1 et s = +1, puis couche 2 avec μ2 ≥ 2 et s = −1.

**Limites :**
- Le critère est seulement suffisant, et grossier : le terme zu/x est abandonné et les bornes sont prises au pire.
- Pour m grand, (i) exige à peu près (3/2)·(τ_V − 2α) ≳ ρ. C'est une famille, pas un résultat universel.
- Le cas μ1 ≤ 1 avec s = +1 en couche 1 reste **ouvert**. EY y pousse justement y vers le négatif.

## 7. Instance IG réelle

**Paramètres.** m = 8, r = 3, l = 5, k = 1, h = 1, c = 7, Ω = 71.
- a = 7q − 3 ≡ 2 mod 45 si et seulement si q ≡ 20 mod 45.
- f = 4/15, g = 2/9, s = −1, aL = aH = 1, K = 2 (PB vérifié).
- A = (4, 1, 2, 1) : quatre catégories. S = (3, 2, 3, 0) : pas de catégorie H1.
- α = 1/5, ρ = 1/3, αS = 2/5, ρS = 0.
- μ1 = 34/45, μ2 = 32/45.
- Exposition HM du tétraèdre 1000 : 3f = 4/5 < 2, 2α + ρ < 2, 3f + ρ = 17/15 > 1. Il est **exposable**.

**Application d'EO(i).** On a τ_V = 8/15 et B_x = −104/213. Le critère vaut 3m/Ω + ½·B_x = 72/213 − 52/213 = 20/213 > 0. EY impose donc y ≥ 20/213 > 0, alors que SY exige y < 0. **Le tétraèdre 1000 est exclu.**

**Autres supports durs :**
- 1110 en couche 1 : non exposable, car 3f < 1.
- Couche 2 : la marque L′ (S haut marqué) est absente. Le cube 2 se réduit à un carré, sans tétraèdre possible.

**Conséquence proposée (à relire par Sol).** Aucun support dur n'est actif. Avec la classification FD (seuls ces tétraèdres portent des quadriques irréductibles) et FD.1, E est rationnel pour cette classe. Deux points sont à vérifier :
- que le passage « exposable mais énergétiquement exclu » vers la factorisation est bien couvert par FD/HM ;
- que cette classe n'était pas déjà couverte par RC ou CS.

## 8. Hors d'EO : verrouillage de la couche douce et système HO

**Lemme P2.** Hypothèses : μ1 ≤ 1, tétraèdre 1000 dur, w > 0 et ν > 0. Alors y = −zu/x, d'où |y| < min(z,u).

Si de plus le couplage V2 avec τ′_m = max(0, 4ρ + αS − 1) est réalisable (2α + τ′_m + 2ρS ≤ 2) et si x, z, w > 0, alors **tout** couplage optimal de la couche 2 vérifie τ′ = τ′_m, sans aucune co-occurrence.

*Preuve.* On utilise n′ ≤ (1 − K′) + n′K′ + [n′ = 2]. Le coût est alors au moins −yz·τ′_m + z(z + y)·Q′_2 + z(u + y)·Q′_K, avec égalité stricte seulement en τ′ = τ′_m.

**Système HO (explicite).** On note t = τ + 2ρ + 2αS − 2. Le paramètre τ parcourt l'intervalle (max(0, 2 − 2ρ − 2αS), 4α).

```
2lα(1−α)(1−2x) = ω1[−(τ−2α)y + 2αρz + 2ααS u + α(4α−τ)x + 2αρS w] + ω2·α(τ'_m z + 2ρS w)
2rρ(1−ρ)(1−2z) = ω1[ρτx − (t−2ραS)u] + ω2[(τ'_m−2ρ)y + 2ραx + 2ρρS w + ρν'z + 2ραS u]
lαS(1−αS)(1−2u) = ω1[αSτx − (t−2ραS)z] + ω2·αS ν' z
rρS(1−ρS)(1−2w) = ω1·ρS(4α−τ)x + ω2·ρS(2αx + τ'_m z)
EY avec τ' = τ'_m ;   Φ : xy + zu = 0.
```

Il faut aussi vérifier les signes x > max(z,u) et z, u, w > 0. On obtient p(τ) rationnel en τ, puis Φ(τ) = 0, puis E par EE. Ce degré reste compatible avec FD (≤ 6) ; aucune nouvelle borne n'est revendiquée.

Si ν = 0, alors τ = 4α : la couche 1 est à un sommet rationnel, ce qui renvoie aux cas factorisés de FD (avec réserve).

## 9. Statut et contrôles proposés à Sol

- **Démontré analytiquement ici, à relire :** z0 vecteur propre, EE, EY, EX à EW, SY, EO, P2.
- **Contrôles exacts faits à la main :** EE sur COX ; concordance EU/EW/EY sur COX ; les chiffres de l'instance m8r3.
- **Conditionnel :** la rationalité de la classe m8r3 dépend de FD/HM. Le système HO décrit un cas sans construire de solution.
- **Non établi :**
  - rationalité universelle ;
  - cas μ1 ≤ 1 avec s = +1 en couche 1 (et son miroir) ;
  - régime central (laissé à Sol) ;
  - existence d'un IG irrationnel.
- **Checker suggéré :**
  - recalculer EE, EY, EU, EW sur COX ;
  - vérifier B_x et 20/213 pour m8r3 ;
  - mutations : signe de s, Ω, τ_V, ρS ≠ 0 ;
  - tester le critère EO sur les classes IG de petite taille par une preuve symbolique, sans balayage de cas.