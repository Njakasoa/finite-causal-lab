# Partie 1 — Asymptotique GH purement algébrique

## 1.1 Normalisation, vérifiée contre les fichiers joints

Paramètres de Lean : `k := layerIndex m T r`, `h := layerRemainder m T r`. On a `layer_division : T*r = k*m + h` et `0 ≤ h < m`. On pose aussi `l := m - r` et `b0 := r*(T-k)`.

Pour `q ≥ 2*m*T`, deux lemmes compilés s'appliquent :

- `finite_gh_index_stabilizes` donne `finiteGHK = k` ;
- `finite_gh_upper_mass_stabilizes` donne `b = h*q + b0`.

On en déduit `a = n - b = (m-h)q + r(k+1-T)`.

Correspondance avec les notes :

| Lean / ici | IG | EL / IV | Remarque |
|---|---|---|---|
| `h` | `h` | `m·β_EL` | Le `β` d'EC.5 vaut `m·β_EL` ; IG et EL utilisent `β = h/m`. |
| `Trl/m²` | `g` | `c0` | Ne pas confondre avec le `g(z)` d'EL. |
| `ghVNum := m²V` | `m²V` | `m²V` | Entier naturel. |
| `c := Trl/ghVNum` | `c = g/V` | `c0/V` | Même valeur. |

**Définition entière de V.**

```text
ghVNum := m*((m-h)*k*(T-k) + h*(k+1)*(T-k-1))      (ℕ, aucune soustraction douteuse car k<T, h<m)
       = T²rl − h(m−h)                              (identité dans ℝ/ℤ)
       = m²k(T−k) + mh(T−2k−1)
```

Preuve de la deuxième égalité. On écrit `T²rl = (km+h)((T−k)m−h)`, en utilisant `Tl = m(T−k)−h`. On développe, puis on utilise `(k+1)(T−k−1) = k(T−k)+T−2k−1`. C'est un `nlinarith` ou `linear_combination` à partir de `layer_division`.

**Positivité.** On a `ghVNum ≥ m ≥ 2`, par une disjonction sur `k`, entièrement dans ℕ :

- si `k ≥ 1`, alors `(m−h)·k·(T−k) ≥ 1` ;
- si `k = 0`, alors `h = Tr ≥ 1` et `(k+1)(T−k−1) = T−1 ≥ 1`.

Les bords `k=0` et `k=T−1`, ainsi que le cas `h=0`, sont inclus.

**Formules de cas.**

| Cas | `ghVNum` | `c` |
|---|---|---|
| `h = 0` | `T²rl` | `1/T` |
| `k = 0` (donc `h = Tr`) | `Trm(T−1)` | `l/(m(T−1))` |
| `k = T−1` (donc `m−h = Tl`) | `Tlm(T−1)` | `r/(m(T−1))` |

**Coefficient de λ.**

```text
Λ2 := c0²/(2V) = (T r l)² / (2 m² ghVNum).
```

## 1.2 Identité secante et identité stationnaire linéarisée (Lemme A)

**Identité de pente.** C'est une identité exacte, qui n'utilise que la division :

```text
r(T−k−1) − l(k+1) = h − m.
```

**Lemme A (identité exacte).** Hypothèses :

- `q ≥ 2mT` ;
- `ghStationarity T k l r a b z = 0`.

Notations : `d := z−1`, `w := z^T`, `E2 := w − 1 − T d`.

```text
ghVNum·q·d − T r l = −T r l·q·E2 + (m−h)·b0·d − r(T−k−1)·b·d·(w−1).      (A)
```

Preuve (à ne pas refaire en Taylor).

1. `hshift` est un `have` interne de `finite_gh_root_gap`. Il faut l'extraire en lemme public :
   `l(Tr(q+1) + (k+1)b d) = r w (T l q + (T−k−1) b d)`.
2. On en tire `Trl = Trl·q(w−1) + b d [r(T−k−1)(w−1) + r(T−k−1) − l(k+1)]`.
3. On applique l'identité de pente.
4. On remplace `w−1 = Td+E2`, puis `b = hq+b0`, puis `T²rl − h(m−h) = ghVNum`.

Le résultat est un `linear_combination` des quatre hypothèses (`hshift`, `hb`, `hV`, `hsec`) ; aucune autre hypothèse n'intervient.

**Bornes utilisées.** Toutes sont compilées, mais certaines sont `private` et doivent être rendues publiques :

- `z < 1+1/q`, donc `d ≤ 1/q` et `z ≤ 2` ;
- `0 ≤ E2 ≤ T²2^T d²` (`gh_power_quadratic_bound` et Bernoulli) ;
- `w−1 ≤ T2^T d` (`gh_power_difference_bound`) ;
- `b ≤ mq + mT` et `b0 ≤ mT`.

Chaque terme du membre droit est alors au plus `·/q`, avec :

```text
|ghVNum·q·d − Trl| ≤ (T³m²2^T + m²T + m²T²(T+1)2^T)/q ≤ 3m²T³2^T/q.
```

**Corollaire A.** Pour `q ≥ 2mT` et `x := q(z_q−1)` :

```text
|x − c| ≤ Kc/q,   Kc := 3 m T³ 2^T      (car ghVNum ≥ m).
```

Ce corollaire n'utilise pas la minoration `1/((T+1)2^T) ≤ x` ; `0 ≤ x < 1` suffit.

## 1.3 Développement exact du quotient (Lemme B)

**Reste de degré 3.** Pour `j : ℕ` et `u : ℝ`, on pose :

```text
ρ j u := (1+u)^j − 1 − j u − (j(j−1)/2) u².
```

Récurrence exacte :

```text
ρ (j+1) u = (1+u)·ρ j u + (j(j−1)/2)·u³,     ρ 0 u = 0.
```

Elle donne, pour `|u| ≤ 1` et pour les deux signes de `u` :

```text
|ρ j u| ≤ j³ 2^j |u|³
```

L'étape de récurrence utilise `2j³2^j + j² ≤ (j+1)³2^(j+1)`. Le même lemme servira en Partie 2.

**Lemme B (identité polynomiale pour tout `d` réel).** Hypothèses :

- `a+b = n` ;
- `b = hq+b0` ;
- `n = mq+r` ;
- `Tr = km+h` ;
- `l = m−r`.

```text
m(a(1+d)^k + b(1+d)^(k+1)) − n(l + r(1+d)^T)
  = T r l·d − (ghVNum/2)·q·d² + σ0·d² + m(a ρ_k(d) + b ρ_(k+1)(d)) − n r ρ_T(d),     (B)
σ0 := (m k(k−1) r + 2 m k b0 − r² T(T−1))/2,    |σ0| ≤ 2m²T².
```

Vérification des coefficients :

- **Ordre 1.** On a `ka+(k+1)b = Tr(q+1)`, donc `m·Tr(q+1) − nrT = Trl`. Il n'y a pas de facteur `q`.
- **Ordre 2.** On utilise `S2 := C(k,2)a + C(k+1,2)b = k((k−1)n+2b)/2`. Le coefficient de `q` dans `m·S2 − n r C(T,2)` vaut `(m/2)[mk(k−1) + 2kh − (km+h)(T−1)]`. Ce crochet vaut `−m k(T−k) − h(T−2k−1) = −ghVNum/m`, d'où le coefficient `−ghVNum/2`.

**Estimation uniforme.** On pose `f(z) := (a z^k + b z^(k+1))/(l+r z^T)`, c'est-à-dire `finiteGHScalar`. Pour `q ≥ 2mT`, `0 ≤ y ≤ 1` et `d = y/q`, on écrit `mD = m² + Δ`, avec `0 ≤ Δ = m r(w−1) ≤ m²T2^T/q`. On obtient :

```text
| f(1+y/q) − q − r/m − (Trl·y − ghVNum·y²/2)/(m² q) | ≤ K2/q²,   K2 := 14 T⁴ 4^T.
```

Détail de la constante :

- reste de numérateur : `|ε1|/m² ≤ 6T³2^T/q²`, avec `ε1 = σ0 d² + ρtot` et `|ρtot| ≤ 4m²T³2^T y³/q²` ;
- correction de dénominateur : `|Num|·Δ/m⁴ ≤ 8T⁴4^T/q²`.

**Théorème λ.** On évalue en `y = x = q(z_q−1) ∈ (0,1)`, on utilise `relaxedMinimum = f(z_q)` et l'identité exacte

```text
(Trl·x − V x²/2) = (Trl)²/(2V) − V(x−c)²/2
```

avec `V = ghVNum`. Le Corollaire A donne alors :

```text
| relaxedMinimum m T q r − q − r/m − Λ2/q | ≤ Kλ/q²,   Kλ := 19 m² T⁸ 4^T.
```

Le terme `V(x−c)²/(2m²q) ≤ T²Kc²/(2q³)` est absorbé dans `Kλ`.

Ni la stationnarité comme condition d'extremum, ni une borne inférieure de `x`, ni des dérivées ne sont utilisées.

**Corollaires utiles à la Partie 2** (tous explicites, à `q ≥ 2mT`) :

- **Dénominateur :** `D_q := l + r z^T` vérifie `|D_q − m| ≤ mT2^T/q`.
- **Point GH :** `p*_low = 1/D` et `p*_high = z^T/D` sont à distance `≤ T2^T/q` de `1/m`.
- **Poids de cellule :** `π_j := z^j/D` (valeur d'une cellule de couche `j` au point GH) vérifie `|π_j − 1/m| ≤ 2T2^T/q`.
- **Coefficient de gradient :** `κ_q := z^k(z−1)/D` vérifie `|qκ_q − c/m| ≤ K/q`, avec `K := Kc + 2T2^T`.
- **Rapport λ/q :** `|λ/q − 1| ≤ 2/q`.
- **EL.13 :** `q²(z−1)²/D → c²/m`.

## 1.4 Contrôles exacts sur deux exemples

**Exemple 1 : `T=2, m=2, r=1`** (branche exceptionnelle).

- Paramètres : `k=1`, `h=0`, `b0=1`, `ghVNum=4`, `c=1/2`, `Λ2=1/8`, `σ0=1`.
- (B) donne `2d + d² − 2qd²` ; c'est exactement `2(2qz+z²) − (2q+1)(1+z²)`.
- (A) donne `4qd − 2 = 2d − 2qd²`. C'est exactement l'équation `q(z²−1) = z`.

**Exemple 2 : `T=3, m=2, r=1`.**

- Paramètres : `k=h=1`, `b0=2`, `ghVNum=8`, `c=3/8`. La valeur `c=3/8` concorde avec la note IV.
- `Λ2 = 9/64`, ce qui concorde avec `c0²/(2V) = (9/16)/4`.
- (A) donne `8qd − 3 = −3qE2 + 2d − (q+2)d(w−1)`. Je l'ai vérifié à la main depuis la stationnarité.

---

# Partie 2 — Audit de la preuve IG et plan de théorèmes

## 2.1 Verdict

Je n'ai trouvé aucune faille mathématique bloquante dans IG.8, sous les théorèmes GH, EC, ES et EL.

En revanche, plusieurs étapes s'appuient sur des énoncés plus forts ou plus lourds que nécessaire. D'autres dépendent d'interfaces G033 que je ne peux pas vérifier depuis ce paquet. La liste suit ; elle est classée par risque.

## 2.2 Points vérifiés (calculs refaits)

- **Gradient au point GH.** Pour `A` central et équilibré, en coordonnées rapport `v = v*(1+u)` :
  `Σ_{e∋v} A_e π_{j(e)} = λ p*_v − κ_q δ_v`.
  - C'est exact, avec le même facteur pour les sommets bas et hauts.
  - Cela équivaut à IG.11, puisque la composante en `u` vaut `T p*_v` fois la composante en `p`.
  - La preuve utilise uniquement les identités de coordonnées GH (`gh_root_coordinate_identities`, `private`) et les deux sommes d'incidence.
- **Hessienne au point uniforme.** On retrouve `−(m/T²) Σ_{s<t}(δ_s−δ_t)²`. Le facteur est confirmé.
- **IG.4–IG.7.** On a `L_B ≤ T·I` et `Φ ≥ c²‖δ‖²/(2mT)` sur `U`.
- **Période IG.1.** `P0 B0` est entier si et seulement si `M_k/gcd(M_k,m−h)` et `M_{k+1}/gcd(M_{k+1},h)` divisent `P0`. La formule par `lcm` est donc la plus petite période de ce type.
  - Degrés de `B0` : en bas, `(m−h)C(T−1,k)r^k l^(T−1−k)/M_k = (m−h)(T−k)/(Tl) = u_low` ; en haut, `u_high = (m−h)k/(Tr)`.
  - Couche `k+1` en bas : `h(T−k−1)/(Tl) = 1−u_low`, car `Tl = m(T−k)−h`.
- **Si `h=0`.** Alors `u_v = 1` pour tout `v` ; la couche `k+1` de `P` est nulle, ainsi que celle de `B0`.
- **Récupération IG.16.**
  - Les degrés, les marges, la masse `mq+r` et le profil sont exacts.
  - `A_q − qB` est borné.
  - Dans le cas `h=0`, la couche haute reste celle de la graine.
- **Régularisation IG.17.** `Φ(B_ε) ≤ Φ(B)/(1−ε)` découle de la définition par supremum et d'un changement d'échelle.
- **Contre-exemple de somme directe.** J'ai recalculé :
  - les marginales de paires `1/3, 2/3` ;
  - `L_{B2}δ = (5/3)δ` ;
  - `c = 3/8` pour `(m,T,r) = (2,3,1)` comme pour `(4,3,2)`, car `ghVNum = 8` et `32` respectivement ;
  - `Φ = 27/320` pour la composante, contre `27/640` pour la somme directe.

  Ce contre-exemple est compatible avec IG.8 : la vraie constante de cette famille, 27/320, est strictement supérieure à l'infimum, et la régularisation `B_ε` de `B2 ⊕ B2`, combinée à la graine de somme directe, approche 27/640.

- **IG.10.** Les deux limites `T·C_s` sont correctes. En Lean, on n'a pas besoin du théorème des accroissements finis : `(1+e)^T − 1 = Te + O(e²)` par le binôme suffit.

## 2.3 Risques et failles précis

**R1 — égalité au bord (critique si mal formalisée).**

- Il ne faut jamais énoncer IG.13 comme une égalité.
- Il ne faut jamais appliquer IG.15 à un `B` simplement « connexe » obtenu comme limite : le contre-exemple IV.19–22 réfute l'extension naïve.
- Dans le plan ci-dessous, la borne supérieure n'est appliquée qu'à des `B` rationnels tels que `B ≥ η·B0` sur `S := supp B0`.
- Le lemme général IV.2 (« `B` connexe ») n'est pas nécessaire et ne doit pas entrer dans le lot.

**R2 — interface de coercivité G033 (moyen).** IG.14 exige une coercivité globale pour TOUT tenseur central `A` qui vérifie deux conditions :

- `A_e ≥ ηq` sur chaque cellule de `S` ;
- un profil arbitraire, avec un résidu `O(1/q)`.

La linéarisation doit être faite au point `p*_q`. G033 annonce « cellules actives `≥ q/(4N)` ».

- Il faut vérifier que le lemme compilé est paramétré par `η`.
- Il doit valoir pour le support `E_k ∪ E_{k+1}` quand `T=2` et `h>0`, puisqu'aucune couche seule n'est connexe dans ce cas.
- Il doit exporter la **localisation** (`‖v/v* − 1‖ ≤ K/q²` pour tout `v` tel que `F(v) ≥ λ`), et pas seulement la conclusion `≤ C/q³`.

Comme les monômes sont concaves, le défaut est monotone en `A`. Si G033 est formulé pour un sous-tenseur, la réduction est donc immédiate.

**R3 — orientation (faible, mais à écrire).** Le profil, `P`, `B0` et `Φ` dépendent du choix des états hauts. L'orientation est intrinsèque : les états hauts sont ceux de marge `q+1`. On a cependant besoin, soit d'une orientation canonique via un lemme d'invariance de `ν` par permutations d'états mode par mode, soit d'une version de tout le lot paramétrée par les ensembles hauts `H_t`. Je recommande la réduction par permutation.

**R4 — lemmes `private`.** `gh_root_coordinate_identities`, `gh_power_difference_bound` et `gh_power_quadratic_bound` doivent devenir publics. Le `have hshift` doit être extrait en lemme.

**R5 — dichotomie IG.9.**

- `C_s = 0 ⟺ 0 ∈ D_s`. Preuve : un profil non nul vérifie `‖δ‖² ≥ 1/(T·max(l,r))²` ; et si `δ=0`, la concavité donne `ν = λ`.
- `0 ∈ D_s ⇒ d*(q) ∈ ℤ^V`.
- La réciproque, « divisibilité GH ⇒ `C_s = 0` », exige la partie constructive du cas d'égalité GH (GH.5). Elle n'est pas dans IG et doit être citée depuis G033 si elle y est compilée.
- Il faut aussi vérifier que les « conditions de divisibilité GH » de Lean coïncident avec `d*_v(q) ∈ ℤ`.

**R6 — dépendance EL.** L'extraction d'un profil constant demande, pour TOUS les minimiseurs à partir d'un seuil, une borne `|ε_v| ≤ D` en orientation canonique. Le lot IG doit consommer exactement cette interface ; voir §3.

**R7 — densité rationnelle.** IG §7 affirme sans preuve que les points rationnels de `P` sont denses. C'est vrai, mais c'est une obligation propre (lemme R ci-dessous). La continuité du pseudo-inverse, invoquée dans IG §7, est inutile.

**R8 — exception `T=2, m=2r`.** La connexité échoue. La limite vaut néanmoins 0, et `C_s = 0` :

- G033 donne `M_q = λ_q` pour tout `q`. Je lis « T2m2r » comme `T=2, m=2r` ; à confirmer.
- ES donne la centralité.
- La borne EL sur le profil, avec un résidu nul, donne `δ=0`.
- Le minimiseur est donc une graine de profil 0 dans chaque classe, et `Φ(·,0) = 0`.

Aucune récupération n'est nécessaire.

**R9 — atteinte du minimum en B.** IG l'affirme par semi-continuité inférieure et compacité. Ce n'est pas nécessaire pour la limite : il suffit de prendre un infimum à valeurs dans `ℝ≥0∞`. L'atteinte reste un lemme optionnel.

## 2.4 Simplifications correctes (avec justification)

**S1 — `Φ` défini seulement par le supremum, en coordonnées rapport.**

```text
Ψ_B,δ(y) := −(c/m) δ·y − (1/(2m)) Σ_e B_e Σ_{s<t}(y_{s,e_s} − y_{t,e_t})²
Φ(B,δ) := ⨆_{y∈U} ENNReal.ofReal(Ψ_B,δ(y))
```

- Le passage `x = (T/m)y` montre que c'est le `Φ` d'IG.5, car `U` est stable par homothétie.
- Le coupage à 0 par `ofReal` est inoffensif, puisque `Ψ(0) = 0`.
- **Aucun pseudo-inverse n'est utilisé.** Trois faits suffisent :
  - (i) antitonie : si `B' ≥ κB` entrée par entrée, alors `Φ(B') ≤ Φ(B)/κ`, car la forme laplacienne est une somme de termes positifs ;
  - (ii) `Φ(B,δ) ≥ c²‖δ‖²/(2mT)` ;
  - (iii) `Φ(B,0) = 0`.

**S2 — profils entiers.**

```text
ε_v := T l·deg_k(A,v) − (T−k)a(q)   pour v bas
ε_v := T r·deg_k(A,v) − k a(q)      pour v haut
δ_v := ε_v/(Tl)                     pour v bas
δ_v := ε_v/(Tr)                     pour v haut
```

Ces profils évitent le réseau `(1/L)ℤ`. La positivité s'énonce `‖δ‖² ≥ 1/(Tm)²` pour `ε ≠ 0`, ce qui est meilleur que `1/L²`.

**S3 — supprimer `R` et la finitude de la définition de `D_s`.**

```text
D_s := {ε | ∃ q0 ≥ 2mT, q0 ≡ s [MOD P], ∃ A0 central équilibré à q0, profil ε}
```

L'infimum est pris sur cet ensemble éventuellement infini. La borne inférieure produit un `ε` de cet ensemble, et la borne supérieure vaut pour chacun de ses éléments. La valeur est donc la même que dans IG.8. Le minimum sur la boule de rayon `R` devient un corollaire, conséquence de (ii) et de la finitude des points entiers d'une boule. La non-vacuité est **dérivée** dans la borne inférieure.

**S4 — période paramétrique, instance triviale.**

- Énoncer le théorème pour tout `P` muni d'un tenseur naturel `H` explicite tel que `H = P·B0`.
- Instance recommandée : `P := M_k·M_{k+1}`, avec `H := M_{k+1}(m−h)` sur `E_k` et `M_k·h` sur `E_{k+1}`. Il n'y a aucune division en Lean.
- Le cas `P0` minimal (IG.1) devient une instance optionnelle, qui ne demande que de l'arithmétique de `gcd`.

Cette version n'est pas affaiblie : pour un `P` multiple de `P0`, la persistance via `P0·B0` montre que `C_s^(P)` ne dépend que de `s mod P0`.

**S5 — rationnels sous forme naturelle.** Un `B` rationnel de `P`, positif sur `S`, s'écrit `B = Bnat/Dn` avec :

- `P ∣ Dn` ;
- `Bnat` un ℕ-tenseur central, `Bnat > 0` sur `S` ;
- `layerDeg_k(Bnat, v) = (Dn/P)·layerDeg_k(H, v)`, et de même pour la couche `k+1`.

**S6 — Taylor remplacé par des identités polynomiales.** On écrit `v = v*(1+u)`, avec `v*_low^T = 1/D` et `v*_high = z·v*_low`. On a alors :

```text
F_A(v*(1+u)) = Σ_e A_e π_{j(e)} Π_t (1+u_{t,e_t})
contrainte : Σ_i p*_{t,i}(1+u_{t,i})^T = 1
```

- `Π(1+u_t) = 1 + e1 + e2 + R_e` est exact, avec `|R_e| ≤ 2^T‖u‖³_∞` pour `‖u‖ ≤ 1`.
- La contrainte donne exactement
  `T Σ p* u = −C(T,2) Σ p* u² − Σ p* ρ_T(u)`.
- En combinant avec la formule de gradient, avec `y := q²u` :

```text
q³(F − λ) = −qκ_q δ·y
          + q^{-1}[Σ_e A_e π_e e2(y_e) − λ((T−1)/2) Σ_v p*_v y_v²]
          + O_K(1/q)          uniformément pour ‖y‖ ≤ K,
```

et le crochet divisé par `q` tend vers `−(1/(2m)) yᵀL_B y` dès que `A_q/q → B ∈ P`. On utilise ici l'identité, valable pour des degrés tous égaux à 1 :

```text
Σ_e B_e e2(y_e) − ((T−1)/2)‖y‖² = −½ Σ_e B_e Σ_{s<t}(y_s−y_t)²
```

**Borne inférieure.** Pour `y0 ∈ U` fixé, on prend `y_q := y0 − (Σ_j p*_{t,j}y0_{t,j})_t`, ce qui tue exactement la contrainte linéaire. On utilise ensuite :

- la normalisation `ν ≥ F(w)/Π_t S_t^{1/T}` ;
- la borne `S_t^{1/T} ≤ 1 + (S_t−1)/T` (Bernoulli d'exposant `≤ 1` ; vérifier dans Mathlib le nom probable `Real.rpow_one_add_le_one_add_mul_self`) ;
- la borne `1/Π(1+a_t) ≥ 1 − Σa_t`.

**Borne supérieure.** On utilise la localisation R2, puis le fait que `dist(y, U) → 0`, car `p* → 1/m`, puis la continuité uniforme de `Ψ` sur les bornés.

Il n'y a aucune dérivée troisième ni `ContDiff` de `rpow`.

**S7 — seulement un `limsup` pour la récupération.** `limsup q³(ν(A_q)−λ) ≤ Φ(B,δ)` suffit pour la borne supérieure globale. L'égalité IG.15 n'est pas requise.

**Lemme R (densité, obligation réelle).** Soit `M : κ → ι → ℤ`, avec `κ` et `ι` finis. Les points rationnels de `{Y : M·Y = 0}` sont denses dans cet espace.

La preuve se fait par récurrence sur les contraintes. Si `f` n'est pas identiquement nulle sur `K_s`, on choisit un point rationnel `w` de `K_s` avec `f(w) ≠ 0` ; il existe par hypothèse de récurrence. La projection `Y ↦ Y − (f(Y)/f(w))·w` envoie `K_s ∩ ℚ` dans `K_{s∪{f}} ∩ ℚ`, fixe `K_{s∪{f}}` et est lipschitzienne.

**Application.** On a `B_ε − B0 ∈ K`. Une approximation rationnelle `Y'` à distance `≤ ε'·ε·min B0` donne `B' := B0 + Y' ≥ (1−ε')B_ε` ; d'après (i), `Φ(B') ≤ Φ(B)/((1−ε)(1−ε'))`.

*Variante sans le lemme R, pour la seule forme rationnelle :* on approche `B_lim` par `(A_q − A0 + tH)/(q − q0 + tP)`, restreint à la couche `k` si `h=0`. Mais la formule avec `P` réel exige de toute façon le lemme R ; je recommande donc le lemme R.

## 2.5 Plan de théorèmes : acquis G033 et nouvelles obligations

**Acquis G033 (à consommer, ne pas refaire) :**

- stabilisation, avec `k, a, b` affines pour `q ≥ 2mT` ;
- racine GH et bornes `1 < z < 1+1/q` ;
- `λ = f(z)` ;
- borne supérieure EC `q³(M_q−λ_q) ≤ C`, et `M_q ≥ λ_q` ;
- ES : tous les minimiseurs à partir d'un seuil sont centraux et équilibrés `q/q+1`, avec des groupes hauts de taille `r` ;
- branche exacte `T=2, m=2r` ;
- coercivité globale, sous réserve de R2.

**En cours (Sol Max) :** EL, c'est-à-dire la borne uniforme des profils de tous les minimiseurs à partir d'un seuil.

**Nouvelles obligations :**

| # | Énoncé | Remarque |
|---|---|---|
| N1 | Partie 1 : (A), (B), λ, et les corollaires `κ, p*, π`. | |
| N2 | Formule de gradient exacte en coordonnées rapport. | |
| N3 | Développement polynomial (S6) : identités et restes. | |
| N4 | `liminf` : pour `A_q/q → B` à profil constant `δ`, `liminf q³(ν−λ) ≥ Φ(B,δ)`, sans connexité. | |
| N5 | Localisation par coercivité, puis `limsup ≤ Φ(B,δ)` pour `A ≥ ηq` sur `S`. | |
| N6 | `H`, `B0 ∈ P`, persistance des graines, suites de récupération sur TOUTE la classe. | |
| N7 | `Φ` : antitonie, homogénéité, borne en `‖δ‖²`, régularisation, lemme R, et `inf_P = inf_{rationnels positifs}`. | |
| N8 | Assemblage : borne inférieure par extraction, puis borne supérieure. | |
| N9 | Corollaires : `C_s < ⊤`, dichotomie R5, IG.10, minimum fini sur la boule. | Optionnel |

---

# Partie 3 — Lot suivant minimal

Les noms marqués ⟨G033⟩ sont à substituer par les identifiants réels, que je n'ai pas vus.

## Ordre des dépendances

```text
IG0 GHAsymptotics (N1)  ──┐
IG1 LayerCombinatorics (N6, S2, S4, S5)  ──┤
IG2 Energy (N7, lemme R) — indépendant ────┤
IG3 RatioExpansion (N2, N3) ← IG0 ─────────┤
IG4 Localization (N5) ← IG3, coercivité G033
IG5 Assembly (N4, N8) ← tout + ES + EL
IG6 Corollaires (N9)
```

IG0, IG1 et IG2 sont parallélisables.

## API (signatures paramétrées)

```lean
-- IG0
def ghVNum (m T r : ℕ) : ℕ := m*((m-h)*k*(T-k) + h*(k+1)*(T-k-1))   -- k,h := layerIndex/Remainder
theorem ghVNum_pos (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) : m ≤ ghVNum m T r
theorem ghVNum_real : (ghVNum m T r : ℝ) = T^2*r*(m-r:ℕ) - h*(m-h:ℕ)
def ghC (m T r) : ℝ := T*r*(m-r:ℕ) / ghVNum m T r
def ghLambda2 (m T r) : ℝ := (T*r*(m-r:ℕ))^2 / (2*m^2*ghVNum m T r)
structure GHRootData (m T r q : ℕ) (z : ℝ) : Prop :=   -- packaging of finite_gh_quantitative_root
  (gt : 1 < z) (root : ghStationarity …) (value : relaxedMinimum m T q r = finiteGHScalar m T r q z)
  (upper : z < 1 + 1/q)
theorem gh_shifted_root (…) : l*(T*r*(q+1) + (k+1)*b*(z-1)) = r*z^T*(T*l*q + (T-k-1)*b*(z-1))
theorem gh_root_linear_identity (hq : 2*m*T ≤ q) (hz : GHRootData m T r q z) : (A)
theorem gh_root_scaled_bound (…) : |q*(z-1) - ghC m T r| ≤ 3*m*T^3*2^T / q
theorem pow_cubic_remainder (u : ℝ) (hu : |u| ≤ 1) (j : ℕ) : |ρ j u| ≤ j^3*2^j*|u|^3
theorem gh_scalar_expansion_identity (d : ℝ) (hyps…) : (B)
theorem gh_relaxed_second_order (hq : 2*m*T ≤ q) :
  |relaxedMinimum m T q r - (q + r/m + ghLambda2 m T r / q)| ≤ 19*m^2*T^8*4^T / q^2
theorem gh_kappa_bound, gh_pstar_bound, gh_pi_bound   -- explicit O(1/q)

-- IG1
def IsCentralBalanced (m T r q) (A : (Fin T → Fin m) → ℕ) : Prop      -- canonical highs
def profileZ (A) (q) : Fin T → Fin m → ℤ
def layerH (m T r) : (Fin T → Fin m) → ℕ                 -- P := M_k*M_(k+1), explicit
theorem layerH_degrees : layerDeg k (layerH) v = M_k*M_(k+1)*u_v   -- stated over ℕ with Tl/Tr cleared
theorem seed_persist : IsCentralBalanced q0 A0 → IsCentralBalanced (q0+P) (A0+layerH) ∧ profileZ same
def RatPos (P) (Dn : ℕ) (Bnat) : Prop    -- S5
theorem recovery_seq (seed) (RatPos P Dn Bnat) : ∀ q ≥ q0, q ≡ q0 [MOD P] →
  ∃ A, IsCentralBalanced q A ∧ profileZ A q = ε ∧ ∀ e, |A e - q*Bnat e/Dn| ≤ K ∧ (e ∈ S → η*q ≤ A e)
theorem canonicalize (A) : ∃ σ : Fin T → Equiv.Perm (Fin m), ν (A ∘ σ) = ν A ∧ …   -- if ⟨G033⟩ lacks it

-- IG2
def PhiE (B δ) : ℝ≥0∞ := ⨆ y ∈ tangentU, ENNReal.ofReal (Ψ B δ y)
theorem PhiE_antitone (hB : ∀ e, κ*B e ≤ B' e) (hκ : 0 < κ) : PhiE B' δ ≤ PhiE B δ / κ
theorem PhiE_ge_norm (hB : B ∈ layerPolytope) : ofReal (c^2*‖δ‖^2/(2*m*T)) ≤ PhiE B δ
theorem rat_dense_kernel (M : κ → ι → ℤ) … -- lemme R
theorem inf_polytope_eq_inf_ratpos : ⨅ B ∈ layerPolytope, PhiE B δ = ⨅ (Dn Bnat) (_ : RatPos …), PhiE (Bnat/Dn) δ
                                       -- hors exception T=2,m=2r

-- IG3/IG4
theorem ratio_gradient (hA : IsCentralBalanced q A) : Σ_{e∋v} A e*π e = λ*p*_v - κ_q*δ_v
theorem lower_fixed_direction (y0 ∈ U) (hlim : A_j/q_j → B) (hprof) : ∀ η>0, ∀ᶠ j, Ψ B δ y0 - η ≤ q_j^3*(ν A_j - λ)
theorem upper_localized (hpos : ∀ e∈S, η*q ≤ A e) (hlim) : limsup q^3*(ν A - λ) ≤ PhiE B δ

-- IG5
def gapConstant (m T r P s) : ℝ≥0∞ := ⨅ ε ∈ seedProfiles m T r P s, ⨅ B ∈ layerPolytope, PhiE B (δ ε)
theorem integer_gap_limit (hm hT hr hrm) (s : ℕ) :
  gapConstant m T r P s < ⊤ ∧
  Tendsto (fun j => ((s+j*P : ℕ):ℝ)^3 * (⟨G033 integerMinimum⟩ m T (s+j*P) r - relaxedMinimum m T (s+j*P) r))
          atTop (𝓝 (gapConstant m T r P s).toReal)
```

## Preuve de `integer_gap_limit` (assemblage)

**Borne inférieure.**

1. On prend une sous-suite qui réalise le `liminf`.
2. On canonicalise les minimiseurs, puis on applique ES et EL pour obtenir des profils entiers bornés.
3. Par pigeonnier, on extrait un profil constant `ε`.
4. Bolzano–Weierstrass donne `A/q → B`.
5. On a `B ∈ P`, par passage à la limite dans les contraintes affines fermées.
6. `ε ∈ D_s`, avec le minimiseur lui-même comme graine. C'est la non-vacuité.
7. N4 donne `liminf ≥ Φ(B,δ) ≥ C_s`.

**Borne supérieure.** On combine N6, N5 et `inf_polytope_eq_inf_ratpos`, puis on prend l'infimum sur `D_s`.

**Finitude.** `C_s ≤ C` découle de EC.

**Branche exceptionnelle.** On applique R8 ; l'égalité `inf_polytope_eq_inf_ratpos` n'y est pas utilisée.

## Informations à dériver, jamais à supposer

- `c` et `V>0` ;
- les seuils en `q` et toutes les constantes (`Kc`, `Kλ`, coercivité `γ`, `η`, borne de profil `D`) ;
- l'intégralité de `H`, `B0 ∈ P` et la connexité de `S` hors exception ;
- `B_lim ∈ P` ;
- la non-vacuité de `D_s`, et `C_s < ⊤` ;
- l'appartenance des profils des minimiseurs à `D_s`.

Les seules hypothèses du théorème principal sont `2 ≤ m`, `2 ≤ T`, `0 < r` et `r < m`. Le paramètre `P` est instancié par `M_k·M_{k+1}`, et son intégralité est prouvée.

Rien de ce qui précède n'a été compilé. Tous les énoncés exigent une recompilation Lean indépendante, et les points R2, R3 et R5 exigent de lire G033.
