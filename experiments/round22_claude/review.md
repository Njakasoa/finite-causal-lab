# Revue contradictoire : face de variance et énergie au profil minimal

## Verdict

Je n'ai trouvé ni théorème ni contre-exemple pour la question principale. Je ne propose donc pas de conjecture comme résultat.

Quatre énoncés sont prouvés ci-dessous :

- **(D)** Une dualité exacte. La bonne face est celle du **potentiel dual**, pas celle de δ. Elle fournit aussi des certificats rationnels d'échec ou de succès.
- **(A)** L'équilibrage à l'intérieur d'un mode, rendu rigoureux.
- **(O)** Une obstruction exacte : convexité et symétrie ne comparent **jamais** deux profils minimaux de répartitions différentes.
- **(S)** Un calcul fermé au point symétrique B0, qui quantifie le compromis entre modes.

(D) est la dualité standard du c-optimal design réécrite ici. Aucune nouveauté n'est revendiquée.

**Notations.**

- E_B(δ) = sup_{x∈U}(2δ·x − x^tL_Bx), qui vaut δ^tL_B^†δ ou +∞.
- E\*(δ) = min_P E_B(δ), de sorte que Phi = c²E\*/(2m).
- V_x(B) = Σ_e B_e(Σ_{v∈e}x_v)², linéaire en B. Par IG.4, x^tL_Bx = T‖x‖² − V_x(B).
- v(x) = min_P V_x (valeur d'un PL), F_x = argmin_P V_x, et N(x) = T‖x‖² − v(x) = max_P x^tL_Bx.

---

## 1. Théorème D

**Énoncé.**

- (i) E\*(δ) = max_{x∈U\{0}} (δ·x)²/N(x).
- (ii) Soit x\* un maximiseur normalisé par δ·x\* = N(x\*). L'ensemble des B optimaux est **exactement** O = {B ∈ F_{x\*} : L_B x\* = δ}.

**Preuve. Suffisance.**

1. Supposons L_Bx = δ et B ∈ F_x. Alors E_B(δ) = x^tL_Bx.
2. Pour tout B' de P, E_{B'}(δ) ≥ 2δ·x − x^tL_{B'}x = 2x^tL_Bx − x^tL_{B'}x.
3. Comme V_x(B') ≥ V_x(B), on a x^tL_{B'}x ≤ x^tL_Bx, donc E_{B'}(δ) ≥ x^tL_Bx = E_B(δ).

**Preuve. Nécessité.**

1. Poser f(B,x) = 2δ·x − x^tL_Bx. Elle est affine en B sur le compact convexe P, et concave continue en x.
2. Le théorème de Sion donne min_B sup_x f = sup_x min_B f = sup_x (2δ·x − N(x)) =: g.
3. On a N(x) ≥ x^tL_{B0}x ≥ λ0‖x‖², avec λ0 > 0 car B0 est connexe hors du cas trivial. Donc g est coercive et atteint son maximum en un point x\*.
4. Pour B\* optimal : g(x\*) = min_B f(B,x\*) ≤ f(B\*,x\*) ≤ sup_x f(B\*,x) = E\*(δ) = g(x\*).
5. L'égalité à gauche donne B\* ∈ F_{x\*}, car f(B,x\*) = cste + V_{x\*}(B).
6. L'égalité à droite dit que x\* maximise une quadratique concave sur U. Comme L_{B\*} préserve U, cela donne L_{B\*}x\* = δ.
7. N est homogène de degré 2. Optimiser l'échelle donne la forme quotient de (i) et la normalisation de (ii). □

**Conséquences.**

- **D1 (cas de l'équation propre).** Prendre x = δ donne la borne scalaire ‖δ‖⁴/(T‖δ‖² − v(δ)). Il y a égalité si et seulement si δ est un maximiseur. Dans ce cas, **tous** les optima sont dans F_δ : ce sont ceux qui vérifient L_Bδ = (N(δ)/‖δ‖²)δ.
- **D2 (reformulation exacte de la question).** La propriété demandée équivaut à O ∩ F_δ ≠ ∅.
  - Hors de D1, x\* n'est pas colinéaire à δ, et rien n'impose que F_{x\*} rencontre F_δ.
  - Dans le contre-exemple non minimal, si ρ = −1/3 est l'optimum sur P, D impose qu'il minimise V_{x\*}. Il ne minimise pas V_δ (16 > 14). C'est exactement le mécanisme d'échec.
- **D3 (certificats rationnels, sans calculer x\* ni B\*).**
  - F_δ = P ∩ {V_δ ≤ v(δ)} est un polytope rationnel ; v(δ) est certifié par le dual du PL.
  - La dualité faible appliquée à F_δ donne, pour tout x' rationnel et tout w certifié par dual PL avec w ≥ max_{F_δ} x'^tL_Bx' : min_{F_δ} E ≥ (δ·x')²/w.
  - **Certificat d'échec :** un B rationnel de P avec E_B(δ) strictement plus petit. E_B(δ) se calcule exactement par un système linéaire rationnel.
  - **Certificat de succès :** un triplet (B, x, y) avec B ∈ F_δ, L_Bx = δ, et y un dual PL prouvant B ∈ F_x.
  - Les recherches négatives devraient produire ces certificats de succès, plutôt qu'une simple absence de témoin.

---

## 2. Réduction exacte par symétrie

**Le groupe G.** Il est engendré par les permutations des modes, appliquées simultanément aux types, et par les permutations à l'intérieur de chaque bloc (mode, type).

- P est G-invariant : u_v ne dépend que du type, et la couche d'une cellule ne dépend que de son nombre d'indices hauts.
- Soit G_δ le stabilisateur de δ.

**Réduction.**

1. E_B(δ) est convexe en B, et F_δ est convexe et G_δ-invariant.
2. Donc min_P E et min_{F_δ} E sont tous deux atteints en des B G_δ-invariants, par moyennisation.
3. De même, x\* peut être choisi G_δ-invariant, car le problème dual est concave et invariant.

**Conséquence pour δ minimal.**

- x\* est constant sur chaque classe (mode t, type τ, valeur haute ou basse de δ).
- Il est identique sur les modes de même comptage n_t.
- Avec J comptages distincts, cela donne au plus 3J paramètres : 4 classes par orbite de modes, moins 1 contrainte de somme par mode.
- La question devient, pour chaque δ, la comparaison de deux programmes convexes sur P^{G_δ}. Les variables sont les poids des motifs de cellules, et les Laplaciens réduits sont de taille au plus 3J.

**Cas J = 1 (répartition uniforme).**

- On a s_t = 0, donc δ = δ_h + δ_l, somme de fluctuations hautes et basses.
- On a x\* = aδ_h + bδ_l + cν, où ν vaut 1/r sur les états hauts et −1/l sur les états bas, dans chaque mode.
- D1 équivaut à a = b et c = 0. L'échec exige donc que les fluctuations hautes et basses soient pondérées différemment, ou une composante ν non nulle.

---

## 3. Théorème A (équilibrage intra-mode)

**Convexité de E\*.** E\* est convexe et semi-continue inférieurement sur U. En effet, (δ,B) ↦ 2δ·x − x^tL_Bx est affine pour x fixé. Le sup est donc conjointement convexe, et la minimisation partielle sur le compact P conserve la convexité. E\* est de plus G-invariante.

**Énoncé.** Soit δ réalisable au sens de CP. Soit δ̂ obtenu en remplaçant chaque bloc par le vecteur à deux valeurs consécutives de son réseau translaté, de même somme. Alors :

- E\*(δ̂) ≤ E\*(δ) ;
- δ̂ est réalisable dans la même classe s ;
- ‖δ̂‖ ≤ ‖δ‖.

**Preuve.**

1. Un vecteur de réseau à deux valeurs consécutives est majorisé par tout vecteur du même réseau ayant la même somme.
2. Le théorème de Rado, appliqué bloc par bloc, donne δ̂ ∈ conv(Kδ), où K est le produit des groupes de blocs.
3. Convexité et invariance donnent alors E\*(δ̂) ≤ E\*(δ).
4. Les sommes de blocs sont conservées, donc aussi les sommes par mode et le total haut.
5. Les nouvelles valeurs restent entre le min et le max du bloc initial, donc dans les bornes CP.
6. La norme est Schur-convexe, donc la borne R de D_s est conservée. □

**Conséquence.** C_s est atteint sur un profil équilibré par blocs. Il reste à choisir le vecteur des sommes hautes s = (s_t), avec s_t ∈ −ka/T + Z et Σs_t = 0.

**Minorant inter-modes rigoureux.**

1. Soit μ(s) la moyenne bloc-constante. On a μ(s) ∈ conv(Kδ), donc E\*(δ) ≥ E\*(μ(s)).
2. L'application s ↦ E\*(μ(s)) est convexe et symétrique en les modes, donc Schur-convexe.
3. Par le même argument de réseau, on obtient C_s ≥ (c²/2m)·E\*(μ(s_bal)), où s_bal est équilibré.
4. Ce minorant est nul si T divise ka.

---

## 4. Théorème O (obstruction exacte)

**Énoncé.**

- (i) On a φ(δ') ≤ φ(δ) pour **toute** φ convexe G-invariante si et seulement si δ' ∈ conv(Gδ).
- (ii) conv(Gδ) est l'ensemble des δ' pour lesquels il existe D bistochastique T×T tel que, pour tout (t,τ), δ'_{t,τ} ≺ Σ_u D_{tu}(δ_{u,τ})↓. **La même matrice D** sert pour les deux types.
- (iii) Si δ et δ' sont tous deux minimaux, alors δ' ∈ conv(Gδ) ⇔ δ' ∈ Gδ ⇔ (n'_t) est une permutation de (n_t).

**Preuves.**

- **(i)** Si δ' ∉ conv(Gδ), on sépare par un vecteur w et on pose φ(y) = max_g w·gy. Cette fonction est convexe, G-invariante, et vérifie φ(δ') > φ(δ).
- **(ii)**
  1. conv(Gδ) = Σ_σ λ_σ ∏_t Π(δ_{σ⁻¹t}), où Π désigne le permutoèdre de chaque type.
  2. Une somme de Minkowski de produits est le produit des sommes de Minkowski.
  3. Σ_u D_{tu} Π(y_u) = Π(Σ_u D_{tu} y_u↓), par additivité des fonctions d'appui h_{Π(y)}(w) = Σ_i y↓_i w↓_i.
  4. On conclut avec Birkhoff, puis Rado.
- **(iii)**
  1. Gδ est inclus dans l'ensemble des sommets du pavé ∏_v [−f_{τ(v)}, 1−f_{τ(v)}].
  2. δ' est un sommet de ce pavé, donc un point extrême.
  3. Toute combinaison convexe d'éléments de Gδ égale à δ' n'a donc que des termes égaux à δ'. □

**L'obstacle, précisément.**

- (A) est la conclusion **maximale** que l'on peut tirer de la convexité et de la symétrie.
- Mélanger des modes produit des lignes fractionnaires, moins dispersées que les vecteurs de réseau.
  - Exemple : avec D = ½, les lignes (1−f, 1−f, −f) et (−f, −f, −f) se mélangent en (½−f, ½−f, −f).
  - Cette ligne est majorisée **par** (1−f, −f, −f), et non l'inverse.
- Le choix de la répartition (n_t) dépend donc de la géométrie de P à travers N, c'est-à-dire des marges de paires (et d'ordre supérieur) de B.
- Pour T ≥ 3, ces marges ne sont pas fixées par P.

---

## 5. Proposition S (point symétrique, formule fermée)

Soit W_flu le sous-espace des vecteurs à somme nulle dans chaque bloc, et W_blk celui des vecteurs constants par bloc.

**Énoncé.**

- Pour tout B K-invariant, W_flu et W_blk sont L_B-invariants, et L_B = (T−1)I sur W_flu.
- Pour B0, L_{B0} = λ_blk·I sur la partie standard de W_blk ∩ U, celle où Σ_tα_t = 0, avec

      λ_blk = T − 1/((T−1)c),  c = g/V (notations EL),  et 0 < λ_blk < T−1.

**Preuve.**

1. Partir de la forme bilinéaire x^tL_By = T x·y − Σ_e B_e(Σ_e x)(Σ_e y).
2. Termes croisés : la K-invariance rend les marges de paires constantes par types. Les termes croisés entre blocs distincts s'annulent donc, de même que les termes entre fluctuations et vecteurs bloc-constants.
3. Pour x et y dans le même bloc, les degrés valent 1, ce qui donne T x·y − x·y = (T−1)x·y.
4. Partie bloc-constante : poser α sur les états hauts et β = −rα/l sur les états bas.
   - On a ‖x‖² = (rm/l)‖α‖².
   - Pour une cellule e, Σ_{v∈e}x = (m/l)Σ_{t∈S_e}α_t, où S_e est l'ensemble des modes hauts de e.
5. Sous B0, S_e est uniforme parmi les j-parties. On en déduit E[(Σ_S α)²] = c_j‖α‖², avec c_j = j(T−j)/(T(T−1)).
6. Les masses des couches valent m−h et h. Interpoler c_j linéairement donne V/(T(T−1)), d'où la formule de λ_blk.
7. L'inégalité λ_blk < T−1 équivaut à β(1−β) < Tp(1−p). On la vérifie par cas :
   - si Tp < 1, alors β = Tp et 1 − Tp < 1 − p ;
   - si 1 ≤ Tp ≤ T−1, alors Tp(1−p) ≥ (T−1)/T > 1/4 ;
   - le cas Tp > T−1 est symétrique. □

**Contrôles.**

- Si h = 0 : λ_blk = T(T−2)/(T−1).
- Si m = 3, r = 1, T = 2 : c = 2/3 et λ_blk = 1/2.

**Conséquences pour δ minimal.**

- ‖δ‖² ne dépend que de Σ_t n_t, et ‖μ‖² = (m/(rl))Σ_t s_t². Donc

      E_{B0}(δ) = ‖δ‖²/(T−1) + (m/(rl))(1/λ_blk − 1/(T−1))·Σ_t s_t².

  Cette expression est strictement croissante en Σ_t s_t². **En B0**, les répartitions équilibrées sont donc strictement meilleures.
- Pour B K-invariant, E\*(μ) ≤ E\*(δ) ≤ E\*(μ) + ‖φ‖²/(T−1), où φ = δ − μ.
- Pour T = 2, P fixe la masse des cellules |S| = 1, donc E\*(μ) = ‖μ‖²/λ_blk exactement.
- Pour T ≥ 3, l'optimum peut modifier les marges de paires et réduire le coût de la composante moyenne. C'est précisément la liberté que (O) ne contrôle pas.

---

## Ce qui reste ouvert

- La propriété est vraie dès que D1 s'applique.
- Un échec exige que x\* ne soit pas colinéaire à δ et que O ∩ F_δ = ∅.
- Premiers candidats : T ≥ 3, en cherchant via D3 et la réduction du §2.
  - Pour J = 1, l'échec demande a ≠ b ou c ≠ 0.
  - Le cas J ≥ 2 est celui où la répartition n'est pas déterminée.
- Aucune conclusion générale n'est tirée des cas finis.
