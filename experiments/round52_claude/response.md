# Mission 52 : quatre supports purs du cube doux, avec une seule paire dure

Tout ce qui suit a été dérivé à la main, sans outil, comme demandé. Rien n'a été vérifié en arithmétique exacte. Chaque affirmation ci-dessous est donc une **preuve analytique manuelle, à vérifier**. Aucun fichier n'a été écrit, ni registre ni STATE.md.

**Résultat principal.** Je n'obtiens **ni obstruction universelle ni contre-exemple**. J'obtiens à la place :
- (i) une exposition duale stricte et rigide pour les quatre supports ;
- (ii) des restrictions arithmétiques exactes par les marges, dont l'exclusion du support (cas 1, haut) pour s = −1 ;
- (iii) l'élimination exacte des deux masses libres. La stationnarité se réduit à 3 équations en (X, z, u) seulement.

Notations : t1 = c/3, t2 = h/3. On utilise sans cesse les identités 2t1 + t2 = l et t1 + 2t2 = r. On pose D = 2α + 2ρS − 2 et ν0 = 4α − 2 + 2ρ + 2αS.

## 1. Exposition duale : stricte, donc aucune colonne tendue cachée

On suppose 0 < z, u < X et w = x = X.

**Couche 1, cube.** On a πI = πJ = πK = zu et c0 = −zu. Coûts réduits hors support :
- 000 : zu ;
- 101 : u(X − z) ;
- 110 : z(X − u) ;
- 111 : X(z + u) − zu.

**Couche 2, cube.**
- Bas : π = zX, et 011 a pour coût réduit X(X − z).
- Haut : πI = zX et πJ = πK = X², et 100 a pour coût réduit X(X − z).
- Dans les deux triangles, π2 = zX, ce qui donne bien w = x.

**Cas 1 (paire dure (0,0)).**
- Lignes dures : λ = 0, πL = 0. Coûts réduits : 20 → X², 11 → X², 21 → 3X².
- Lignes douces : πL = 2zu, λ = z² + 2zy − 2zX. Coûts réduits :
  - 00 → z(2X − z − 2y) ;
  - 10 → z(X − z − y) ;
  - 01 → (z/X)(2X² − zX − 2u(X − z)), qui est strictement supérieur à z² ;
  - 11 → z(X − z)(X − u)/X.

**Cas 2 (paire dure (1,1)).**
- Lignes dures : λ = −3X², πL = 2X². Coûts réduits : 00 → 3X², 10 → X², 01 → X².
- Lignes douces : λ = πL = 0. Coûts réduits :
  - 10 → z(X² − zu)/X ;
  - 11 → z(X² − zu + uX)/X ;
  - 20 → (z/X)(zX + 2X² − 2zu).

**Conséquence.** Tous ces coûts réduits sont strictement positifs. Il n'existe donc aucune autre colonne tendue, et la clause « insertion » est ici vide. Cela reste de l'exposition du transport, pas de la stationnarité.

## 2. Masses et restrictions par les marges

**Couche 1.** Les masses sont m100 = A1 = 2 − 2ρ − 2αS + θ, m010 = 2ρ − θ, m001 = 2αS − θ, m011 = θ. On a ν = ν0 − θ.
- Cas 1 : masse de 10 = ν, masse de 00 = 1 − ρS − ν.
- Cas 2 : masse de 11 = 2 − ν, masse de 21 = ν − 2 + ρS.

**Couche 2.** On a Ic = Σ I_cube.
- Cas 1 : Ic = 4ρ − 2, donc **ρ ≥ 1/2**.
- Cas 2 : Ic = 4ρ, donc **ρ ≤ 1/2**.

**Triangle bas.**
- q100 = −D est forcé, ce qui exige D < 0.
- On a q101 = φ, q110 = T − φ, q001 = 2ρS − φ, q010 = 2α − T + φ, avec T = Ic − 2 + 2α + 2ρS.

**Triangle haut.**
- q011 = D est forcé, ce qui exige D > 0.
- On a q101 = φ, q110 = Ic − φ, q001 = 2 − 2α − φ, q010 = 2 − 2ρS − Ic + φ.

**Le signe de D sépare donc bas et haut.** Pour D = 0, on obtient le support singulier commun à quatre cubes. Il est à traiter à part.

**Lemme A (cas 1, haut).** Ce support n'est possible que pour s = +1, a = 2, b = r − 2, r ≥ 4 et 8r/5 < l < 2r.
- On combine θ < 2αS et ν < 1 − ρS. Cela donne 4α + 2ρ + ρS < 3.
- La condition D > 0 s'écrit (k − 1)/r < a/l avec b = r − k.
- On en tire (k − 1)/r < a/l < (3k − 1)/(4r), donc k < 3.
- Pour s = −1, la même combinaison donne α + 2/r < 0, ce qui est impossible.
- **Le support (1, haut) est donc exclu pour s = −1 par les marges seules.**

**Lemme B (cas 1, bas).**
- On combine T ≥ 0 et 4α + 2ρ + ρS < 3. On obtient α < 1/3.

**Témoins de faisabilité des marges.** Seules les marges sont vérifiées ici, pas la stationnarité. Pour chaque support, les fenêtres de θ et de φ sont non vides :

| Support | (l, r, a, b, s) | Fenêtre de θ | Fenêtre de φ |
|---|---|---|---|
| cas 1 bas | (5, 6, 1, 4, −1) | (13/30, 4/5) | [0, 1/15] |
| cas 1 haut | (17, 10, 2, 8, +1) | (3/34, 2/17) | non vide |
| cas 2 bas | (5, 8, 3, 2, +1) | (0, 3/40) | [0, 3/4] |
| cas 2 haut | (10, 19, 6, 9, −1) | ≈ (0,747 ; 0,947) | ≈ [0,737 ; 0,8] |

**Conséquence.** Aucune obstruction ne peut venir des seules marges. Elle devrait utiliser la stationnarité.

## 3. Stationnarité réduite

On pose P1 = κ1·Uv et P2 = κ2·Vv. Avec les moyennes, on a :
- Uv = l(αX − αS·u) + r(y + ρz − ρS·X) ;
- Vv = rl[2(y + ρz − αX) + ρS·X − αS·u].

On pose Π = P1 + 2l·P2, A1 = 2 − 2ρ − 2αS + θ et B = t1·A1 + 2t2(α + ρS). Pour le triangle bas Q = 0 ; pour le triangle haut Q = D.

### Cas 1

Ici y = −zu/X et T = 4ρ + 2α + 2ρS − 4.

- E_x : 4aX − (t1·A1 + 2α·t2)·y − t2[(T − Q − φ)z + QX] − a·P1 + 2ra·P2 = 2a(1 − f)
- E_y : (4r − 2t2)y + (4b − 2t2)z − 2αS(t1 + t2)u − BX − rΠ = −2s/3
- E_z : (4b − 2t2)(y + z) − t1·θ·u − t2[(T − Q)X + 2αS·u] − bΠ = 2b(1 − g)
- E_u : 2(a − s)u − 2αS(t1 + t2)y − (t1·θ + 2αS·t2)z + (a − s)(P1 + r·P2) = (a − s)(1 − f)
- E_w : 2(b + s)X − 2ρS·t2·y − t2(QX + φz) + (b + s)(P1 − l·P2) = (b + s)(1 − g)

### Cas 2

Ici y = 2X − zu/X et T = 4ρ + 2α + 2ρS − 2.

Les termes 4b − 2t2 deviennent 4b. Les termes de ligne 2 en z disparaissent. On a :
- E_x : coefficient de X égal à 4a − t1(3ν − 4 + 2ρS) − t2·Q ;
- E_w : coefficient de X égal à 2(b + s) − t1(ν − 2 + 2ρS) − t2·Q.

Les autres termes de E_x et E_w sont identiques au cas 1.

### Identité d'isotropie (le point clé)

Les dérivées de M par rapport aux masses libres agissent sur v ainsi :
- ∂M/∂θ · v = −t1·g, avec g = (y, X, u, z, 0) dans le cas 1 et g = (y − 3X, X, u, z, −X) dans le cas 2 ;
- ∂M/∂φ · v = t2·z·(e_x − e_w).

On a v·g = 0 dans les deux cas. C'est exactement Xy + zu = 0 (cas 1), ou Xy + zu = 2X² (cas 2). On a aussi v·(e_x − e_w) = 0, puisque w = x.

La stationnarité Mv = b se projette donc **sans fixer aucune masse libre** sur l'orthogonal {g, e_x − e_w}⊥. On obtient trois équations en (X, z, u) seulement :
- R_a = u·E_y − X·E_z ;
- R_b = z·E_y − X·E_u ;
- R_c = v·E, c'est-à-dire le viriel vᵀM0·v = b·v, valable pour toute valeur de référence de θ et φ.

Les masses libres se récupèrent ensuite :
- θ = ε_y/(t1·X), où ε_y est le résidu de E_y sans le terme en θ ;
- φ s'obtient à partir de E_w.

Le support est admissible si et seulement si ces valeurs de θ et φ tombent dans les fenêtres du §2, et si M est semi-définie positive, en plus des bornes physiques et des deux bornes ST.

**Combinaison utile.** b·E_y − r·E_z tue simultanément U et V.

## 4. Statut

- **Établi (manuellement)** : exposition stricte des quatre supports ; restrictions de marges (lemmes A et B) ; exclusion de (cas 1, haut) pour s = −1 ; réduction exacte à 3 équations sans masse libre.
- **Non établi** :
  - une obstruction universelle pour les quatre supports ;
  - l'existence ou non de solutions admissibles du système R_a = R_b = R_c = 0 ;
  - le cas singulier D = 0.
- **Non vérifié** : aucune ligne n'a été vérifiée par calcul exact. Une réponse négative précise est préférable à une exclusion supposée.

## Prochaine étape proposée

Il faudrait l'autorisation d'utiliser des outils. Le travail serait alors :
1. Vérifier en `Fraction` les §1 à §3, notamment v·g = 0 et l'annulation de θ et φ dans R_a, R_b, R_c.
2. Sur la famille du lemme A, qui est infinie mais à deux paramètres (r, l), éliminer analytiquement par résultants.
3. Pour les trois autres supports, partir des témoins du §2. Résoudre exactement le système réduit, puis contrôler θ, φ, la positivité de M et les bornes. On ne présenterait jamais un balayage comme une preuve.
