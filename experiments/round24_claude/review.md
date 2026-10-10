# Rationalité des énergies limites IG : réduction structurelle démontrée, sans exemple irrationnel

## Bilan

**Pas d'exemple irrationnel.** La seule construction irrationnelle que j'ai tentée échoue, et l'échec est démontré au §6.

**Démontré dans cette réponse** (preuve analytique, non relue indépendamment) :

- une forme duale exacte de l'énergie de profil `E(δ) = min_{B∈P} Φ(B,δ)` ;
- un critère de rationalité par factorisation rationnelle des formes d'arêtes de la face optimale ;
- deux nullités universelles de ces formes ;
- la conséquence principale : **E(δ) ∈ Q pour tous m, T, r et tout profil δ invariant sous un groupe G de symétries de type tel que dim U^G ≤ 2, ou dim U^G = 3 avec un mode fixé par G.**

Cette classe contient des profils différents selon les modes : deux blocs de modes, ou trois blocs dont un mode isolé.

**Calculs exacts manuels** (aucun outil, aucun fichier écrit) :

- à m=2, T=5, r=1, la valeur BO `25/4288` est reproduite ;
- la nouvelle énergie de profil `2675/164016` est obtenue pour un profil à trois valeurs.

Aucune nouveauté n'est revendiquée. Le lien avec AO et MF n'est pas vérifiable à partir des deux documents seuls.

---

## 1. Cadre et hypothèses

On conserve les notations d'IG.

- **Polytope P.** P = P_k × P_{k+1}. Chaque P_j contient les tenseurs de la couche j dont tous les degrés sont prescrits : u_v pour la couche k, 1−u_v pour la couche k+1. Ces degrés ne dépendent que du type (bas ou haut) du sommet v.
- **Constantes.** α = c/T et β = m/(2T²). Toutes deux sont rationnelles.
- **Sommes de cellule.** x(e) = Σ_{v∈e} x_v et w_e(x) = x(e)².

Comme tous les degrés de B ∈ P valent 1, IG.4 s'écrit x^t L_B x = T‖x‖² − ⟨B, w(x)⟩. Posons :

```
f(B,x) = −α δ·x − βT‖x‖² + β⟨B,w(x)⟩,        Φ(B,δ) = sup_{x∈U} f(B,x)   (IG.5)
LP_j(x) = min_{B_j∈P_j} ⟨B_j,w(x)⟩,          Ψ(x) = −α δ·x − βT‖x‖² + β Σ_j LP_j(x).
```

**Hypothèse H0.** L_{B0} est définie positive sur U. C'est ce qu'affirme IG en §2 et §7 (connexité de B0 par EC). Le cas T=2, r=m/2 est exclu.

**Hypothèse H1.** δ ∈ U ∩ Q^{mT}. La réalisabilité du profil n'intervient pas dans la preuve de rationalité.

## 2. Lemme D (dualité)

**Énoncé.** E(δ) = max_{x∈U} Ψ(x), et ce maximum est atteint.

**Preuve.**

1. f est linéaire et continue en B, sur P compact convexe. Elle est concave et continue en x.
2. Le théorème de Sion donne min_P sup_U f = sup_U min_P f = sup_U Ψ.
3. On a Ψ ≤ f(B0,·). Par H0, f(B0,·) tend vers −∞ à l'infini sur U.
4. Ψ est concave et continue (minimum sur les sommets finis de P), donc son maximum est atteint. ∎

## 3. Lemme N (nullités universelles)

Soit D une direction de couche j qui préserve les degrés : Σ_{e∈E_j, e∋v} D_e = 0 pour tout v. Posons Q_D(x) = Σ_e D_e x(e)² et notons B_D sa forme polaire.

**(a) z0 est dans le radical de Q_D.** Définissons z0 par 1 sur les états hauts et −r/l sur les états bas. Alors z0 ∈ U. Sur E_j, la valeur z0(e) = j − (T−j)r/l =: c_j est constante. Donc :

```
B_D(z0,x) = c_j Σ_v x_v Σ_{e∋v} D_e = 0   pour tout x.
```

**(b) Les vecteurs d'un seul mode sont isotropes.** Si x est porté par un seul mode t (x ∈ U_t), alors :

```
Q_D(x) = Σ_i x_{t,i}² Σ_{e∋(t,i)} D_e = 0.
```

**Remarque.** Pour un tenseur central à marges q/q+1, les masses de couche sont forcées à a(q) et b(q). On en déduit Σ_{v haut} δ_v = 0, donc δ·z0 = 0.

## 4. Théorème RT (tangence rationnelle)

**Énoncé.** Soit G un sous-groupe de Γ. Γ est le groupe des permutations de sommets qui permutent les modes et préservent le type haut/bas ; il préserve couches, P, U, z0 et la norme. Supposons Gδ = δ, et soit x̄ un maximiseur de Ψ dans U^G. Soit F* la face de P^G où ⟨B, w(x̄)⟩ est minimal.

Si, pour chaque arête D de F*, la forme Q_D restreinte à U^G est nulle ou produit de deux formes linéaires à coefficients rationnels, alors **E(δ) ∈ Q**.

**Preuve.**

1. **Réduction aux invariants.** Ψ est concave et G-invariante, donc la moyenne d'orbite d'un maximiseur est un maximiseur invariant. Pour x ∈ U^G, la moyenne d'un B optimal reste optimale. Cette moyenne préserve les degrés par couche, car ils ne dépendent que du type. Donc LP_j(x) = min_{P_j^G}, et E = max_{U^G} Ψ. Les objets P^G et U^G sont rationnels.
2. **Choix du sous-espace W.** Les deux extrémités d'une arête D de F* sont optimales en x̄, donc Q_D(x̄) = 0. Pour chaque arête, on choisit un facteur rationnel ℓ_D qui s'annule en x̄. On pose W = ∩ ker ℓ_D. C'est un sous-espace rationnel qui contient x̄.
3. **Les sommets de F* coïncident sur W.** Les sommets de F* sont reliés par ses arêtes, et Q_D s'annule sur W pour chacune. Tous les sommets de F* donnent donc la même valeur ⟨B, w(x)⟩ sur W.
4. **Ψ est une quadratique locale.** Près de x̄, seuls les sommets de F* réalisent le minimum ; les autres sommets restent strictement au-dessus par continuité. Pour un sommet rationnel fixé B_v de F*, on a donc Ψ = ψ_v sur un voisinage de x̄ dans W ∩ U^G, où :
   ```
   ψ_v = −αδ·x − βT‖x‖² + β⟨B_v, w(x)⟩.
   ```
5. **Le maximum local est global.** x̄ est un maximum local de la quadratique ψ_v sur ce sous-espace. Son gradient s'y annule et sa hessienne y est négative, donc x̄ est un maximum global sur ce sous-espace.
6. **Rationalité.** Le système critique de ψ_v est linéaire, rationnel et soluble, donc il a une solution rationnelle x_Q. Tous les points critiques d'une quadratique ont la même valeur. Ainsi E = ψ_v(x̄) = ψ_v(x_Q) ∈ Q. ∎

## 5. Corollaire K (classe résolue)

On a dim U^G = Σ_{O orbite de modes} (ω_O − 1), où ω_O est le nombre d'orbites d'états dans un mode de O. Le vecteur z0 appartient à U^G.

**Énoncé.** E(δ) ∈ Q si :

- **(i)** dim U^G ≤ 2 ; ou
- **(ii)** dim U^G = 3 et G fixe un mode t0.

**Preuve.**

- **Cas (i).** On écrit U^G = vect(z0, ξ) avec ξ rationnel. Par N(a), Q_D(s·z0 + v·ξ) = v²·Q_D(ξ). C'est un carré rationnel.
- **Cas (ii).** Soit x_{t0} le vecteur valant l sur les états hauts et −r sur les états bas du mode t0, nul ailleurs. Il est G-invariant. On écrit U^G = vect(z0, x_{t0}, ξ). Par N(a) puis N(b) :
  ```
  Q_D(s·z0 + u·x_{t0} + v·ξ) = v·(2u·B_D(x_{t0},ξ) + v·Q_D(ξ)).
  ```
  C'est un produit de deux formes rationnelles.

Dans les deux cas, RT s'applique. ∎

**Profils couverts.**

- Profils constants par type sur deux blocs de modes O1 ⊔ O2.
- Profils sur trois blocs dont un est un mode isolé.
- Variantes avec trois orbites d'états, pour tous m, T, r.

Les profils peuvent donc différer selon les modes. Dans le cas binaire, dim U^G est le nombre d'orbites de modes.

**Mécanisme.** La condition de stationnarité, qui donnerait une racine carrée, devient linéaire. L'exemple 6(b) l'illustre.

## 6. Vérifications exactes manuelles, m=2, T=5, r=1

### Paramètres et réduction

Paramètres : k=2, h=1, c=5/24, u_haut=2/5. Les deux couches (paires et triplets) se replient par complément sur le même polytope ; le repli est sans perte par convexité.

Pour tout F, polytope des couplages parfaits fractionnaires de K5, posons B = (2/5)F. La réduction binaire est la suivante :

- y = x_haut ;
- ζ = y − (Σy/4)·1 ;
- (2y_a + 2y_b − Σy)² = 4(ζ_a + ζ_b)² ;
- la direction 1 se découple.

On obtient :

```
E(d) = (125/1152) · min_{F} dᵗ(17I − 8F)^{-1} d   sur 1^⊥,   d_t = δ_{t,haut}.
```

### (a) Contrôle contre BO

Prenons d = (3,3,−2,−2,−2)/5, avec q ≡ 3 mod 5. Le minimum est atteint en F avec f_12 = 0, f_{ij} = 1/6 dans {3,4,5}, et 1/3 sur les arêtes croisées. Le vecteur d est propre pour F, de valeur propre −2/3.

On trouve E = (125/1152)·(18/335) = **25/4288**. C'est exactement la formule BO (θ=2/5, τ=4/5). Un second calcul direct en coordonnées (a,b) donne la même valeur.

### (b) Nouvel exemple à trois valeurs (S3 × 1 × 1, cas (ii))

Prenons d = (3,3,3,−2,−7)/5. Le polytope P^G est le segment suivant, pour U ∈ [0, 1/3] :

```
f_{12}=f_{13}=f_{23}=1/2−U,   f_{i4}=f_{i5}=U,   f_{45}=1−3U.
```

En résolvant (17I − 8F)ζ = d, on obtient pour d = (α,α,α,β,γ) :

```
G(U) = (15/2)α²/(9+40U) + (β−γ)²/(2(25−24U)).
```

**Stationnarité.** G'(U) = 0 équivaut à (9+40U)/(25−24U) = 5|α|/|β−γ|. Le rapport des pentes vaut 300/12 = 25, un carré : c'est la factorisation (a−b)(a−e) prévue par le Lemme N.

**Optimum.** Ici le point stationnaire est U = 33/56 > 1/3. G est donc décroissante sur [0, 1/3] et l'optimum est en U = 1/3. On trouve :

```
G = 81/670 + 1/34 = 856/5695,    E(d) = 2675/164016.
```

Par symétrisation, ce minimum est global sur P.

**Graine explicite** pour q = 5Q+3, avec Q ≥ 4 pour avoir q0 ≥ 20.

- Couche 2 : (Q−1) copies du cycle C5, plus les arêtes {12, 12, 13, 23, 34, 45}. Les degrés hauts valent (2Q+1, 2Q+1, 2Q+1, 2Q, 2Q−1), pour une masse de q−2.
- Couche 3 : par compléments, Q copies de C5 plus le même bloc. La masse vaut q+3.
- Les marges valent q/q+1 et le profil vaut exactement d.

**Non vérifié** : la borne de norme R de D_s, car la constante EC n'est pas fournie. Ce profil n'est pas minimal, donc 2675/164016 n'est pas une constante C_s.

## 7. Tentative et échec : segment pentagone/pentagramme

**Tentative.** F1 = ½A(C5) et F2 = ½A(pentagramme) commutent. Sur le segment qui les joint, la valeur vaut :

```
(n + √(n² − 4Δ²/5)) / 38,   n = ‖d‖²,  Δ = Σ d_i d_{i+1} − Σ d_i d_{i+2}.
```

Cette valeur est irrationnelle en général.

**Échec démontré.**

1. Au point d'égalité, ζᵗF1ζ = ζᵗF2ζ = ζᵗF0ζ, où F0 = (J−I)/4 est la moyenne de chaque orbite S5 de sommets.
2. Pour que le minimum global soit atteint sur ce segment, il faut que les 12 cycles hamiltoniens soient à égalité.
3. Les échanges 2-2 entre cycles imposent alors (ζ_a − ζ_d)(ζ_b − ζ_c) = 0 pour tout quadruplet. Donc ζ est soit une étoile, soit nul.
4. On a alors d_1 = 76κ, donc κ est rationnel et la valeur est rationnelle.

Aucun exemple irrationnel ne sort de cette construction.

## 8. Ce qui n'est pas résolu

- Les profils hors de la classe K. À m=2, T=5, ce sont les orbites de type (2,1,1,1) et les profils sans symétrie. À T=6, ce sont les orbites (2,2,2), sans mode fixé.
- La rationalité de C_s : elle suit seulement si un profil minimiseur de D_s est dans K.
- L'existence d'un exemple irrationnel : dans les cas non couverts, il demanderait une face optimale dont les formes d'arêtes, restreintes à U^G, ne se factorisent pas sur Q.

Les règles du labo demandent de mettre à jour le registre et STATE.md, mais la consigne « aucun autre fichier » l'interdit ici. Cette mise à jour reste à faire.
