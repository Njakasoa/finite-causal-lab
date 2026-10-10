# Rationalité IG à T=3 : preuve dans une classe structurale, obstacle exact au-delà

**Pas de preuve générale à T=3, pas de contre-exemple irrationnel.**

J'obtiens trois choses :

1. **MC**, un lemme de monotonie valable pour tout T.
2. **NX**, une preuve de rationalité à T=3 sous deux inégalités explicites. Un exemple non dégénéré vérifie ces inégalités.
3. Un **obstacle exact** hors de NX : un circuit à six cellules dont la forme quadratique est de rang 4.

Statut : preuve analytique faite à la main dans cette session, sans relecture indépendante. Aucun outil n'a été utilisé et aucun fichier n'a été écrit. Le registre et STATE.md ne sont pas mis à jour. Aucun audit de nouveauté n'a été fait. Les outils utilisés sont classiques (Sion, Frank–Wolfe, KKT).

## 0. Réduction des cas

- **k=0 ou k=2.** Le document attribue ces cas à GM-ext, avec une énergie g(N0). Je cite ce résultat sans l'avoir relu ici.
- **fL=fH.** Ce cas relève de EF/AF.
- **rfH entier.** Ce cas relève de RP.
- **Reste : k=1**, soit m<3r<2m et h=3r−m>0. Les groupes sont A (deux modes, même j_A) et S (un mode, j_S), avec |j_A−j_S|=1.

Notations : α_g=(K−j_g)/l, ρ_g=j_g/r. Normalisation IG.5 avec T=3 :

```
C = sup_x F(x),  F(x) = −(c/3)δ·x − (m/18)(3‖x‖² − Π(x)),  Π(x) = min_{B∈P} Σ_e B_e s_e(x)²
```

Cette forme vient de Sion (B dans P compact convexe, fonction linéaire en B et concave en x) et de l'identité IG.4.

## 1. Lemme MC (tout T, profil canonique)

**Énoncé.** Soient v non marqué et w marqué, de même mode et de même type. Tout maximiseur de F vérifie x_w ≤ x_v.

**Preuve.**
- La transposition σ=(v w) préserve P, car les couches et les u ne dépendent que du type. Donc R(σx)=R(x), avec R(x)=max_B xᵀL_Bx.
- Comme δ_w−δ_v=1, on a F(σx)−F(x) = (c/T)(x_w−x_v).
- Si x_w>x_v, alors σx serait strictement meilleur, ce qui contredit l'optimalité. ∎

En moyennant sur le groupe G (permutations internes aux catégories, échange des deux modes de A), on peut prendre x invariant. Ses potentiels sont X_τ sur A et Z_τ sur S. Posons :

```
b_A=X_LM−X_LU, a_A=X_HM−X_HU, b_S, a_S analogues   (tous ≤0 : cône M)
g_A=X_HU−X_LU, g_S=Z_HU−Z_LU                          (signes libres)
```

Sur M, tout produit de deux écarts d vaut au moins 0.

## 2. Structure par blocs à k=1

**Couche 1** (exactement un haut par cellule) :
- La masse haute par mode y vaut r·u_H=(m−h)/3=:w.
- On obtient trois blocs de masse w : β_S (haut en S), β_1 et β_2 (haut en A1, resp. A2).

**Couche 2** (exactement un bas par cellule) :
- La masse basse par mode y vaut h/3=:w'.
- On obtient trois blocs : γ_S (bas en S), γ_1 et γ_2.

Π se sépare par couche.

**Fractions marquées.** Pour x invariant, on peut prendre B symétrique, et toutes les fractions sont imposées sauf un paramètre par couche :
- **β_S** : (φ, φ, ρ_S).
- **β_1** : (ρ_A, 2α_A−φ, α_S).
- **γ_S** : (ψ, ψ, α_S).
- **γ_1** : (α_A, 2ρ_A−ψ, ρ_S).

Les domaines sont φ ∈ [max(0,2α_A−1), min(1,2α_A)], et de même pour ψ avec ρ_A.

**Coût dans un bloc.** Dans un bloc de base c, s = c+Σd_iε_i, ce qui donne :

```
Σ B s² = w c² + Σ_i (2c d_i + d_i²) P_i + 2 Σ_{i<j} d_i d_j O_ij
```

Ici P_i est la masse marquée et O_ij le chevauchement. Le coefficient total de μ=φw vaut **4 b_A (g_S − g_A)** ; les termes en b_A² se compensent.

Produits de paires possibles par bloc :
- **β_S** : b_A², b_A a_S — tous multiples de b_A.
- **β_1** : a_A b_A, b_A b_S, et **a_A b_S**.
- **γ_S** : a_A², a_A b_S — tous multiples de a_A.
- **γ_1** : a_A b_A, a_A a_S, et **b_A a_S**.

Les seuls produits non multiples de b_A (couche 1) ou de a_A (couche 2) sont a_A b_S dans β_1 et b_A a_S dans γ_1.

## 3. Théorème NX

**Énoncé.** Soient T=3, k=1 et le profil canonique PB. Si

```
(L1)  ρ_A + α_S + min(1, 2α_A) ≤ 1
(L2)  α_A + ρ_S + min(1, 2ρ_A) ≤ 1
```

alors la constante globale C_s est rationnelle.

**Preuve.**
1. (L1) dit que l'excès de β_1, soit P1+P2+P3−w, est au plus 0 pour tout φ admissible. Les ensembles marqués peuvent donc être rendus disjoints. Sur M, les chevauchements coûtent au moins 0, donc la contribution de β_1 et β_2 est nulle à l'optimum. De même pour γ_1 et γ_2 sous (L2).
2. Il reste Π = A(x) + b_A ψ₁(x) + a_A ψ₂(x). Ici A est une forme quadratique rationnelle. ψ₁ et ψ₂ sont des extrema d'une famille finie de formes linéaires rationnelles, indexée par les sommets des polytopes rationnels (φ, arrangements de β_S) et (ψ, arrangements de γ_S).
3. Comme b_A et a_A ont un signe constant sur M, les cellules où un sommet est optimal sont des polyèdres rationnels qui recouvrent M.
4. Sur chaque cellule, F = F_{B*} pour un tableau fixe B* ∈ P. F y est donc une forme quadratique concave rationnelle, majorée par C.
5. Frank–Wolfe donne un maximiseur sur la cellule. La stationnarité sur l'enveloppe affine de sa face minimale est un système linéaire rationnel, et F y est constante ; la valeur est donc rationnelle.
6. MC garantit que le sup global est atteint dans M. C est alors un maximum fini de rationnels. ∎

La preuve n'utilise ni la positivité de B0 ni une invariance de blocs pour un B arbitraire. Seule l'invariance de x à l'optimum est utilisée.

## 4. Exemple non dégénéré dans NX

Paramètres : m=13, r=6, T=3, q≡26 mod 63. Calcul :
- h=5, l=7, a=8q−6.
- d_haut=a/18 et d_bas=2a/21. Pour q=26 : a=202, d'où fH=2/9 et fL=5/21. On a bien fL≠fH et rfH=4/3, non entier.
- K=3, et 3rfH=4=3·1+1. A a deux modes avec j=1, S en a un avec j=2.

Tailles des catégories (LU, LM, HU, HM) :
- A : (5, 2, 5, 1).
- S : (6, 1, 4, 2).

Toutes sont non vides. Vérification des conditions :
- (L1) : 1/6+1/7+4/7 = 37/42 ≤ 1.
- (L2) : 2/7+1/3+1/3 = 20/21 ≤ 1.

C_s y est donc rationnelle. Le dénominateur n'est pas calculé.

## 5. Obstacle exact hors de NX

Considérons le circuit 𝔇 à six cellules, de couche 1, écrit (A1, A2, S) :

```
−(HU,LM,LU) −(HM,LU,LM) +(HM,LU,LU) +(HU,LU,LM)   [β_1]
−(LU,LU,HU) +(LU,LM,HU)                             [β_S]
```

**C'est un circuit.** Les équations de marges sur ce support ont un noyau de dimension 1 : c1=c2=c5=−c3=−c4=−c6.

**Sa forme quadratique.** Les carrés se compensent et les marges de paires donnent :

```
Q_𝔇(x) = Σ D s² = 2 [ b_A (g_S − g_A) − a_A b_S ]
```

Le symétrisé sous G a la même forme, à un facteur près.

- Q_𝔇 est de **rang 4** : b_A(g_S−g_A) est de rang 2 et a_A b_S porte sur des variables disjointes. Q_𝔇 n'est donc pas un produit de formes linéaires, même sur ℝ.
- Sur M, Q_𝔇 change de signe, car g_S−g_A est libre. Ses zéros dans M forment un vrai cône quadrique.

**Interprétation.**
- Si (L1) échoue et que |b_A| est le plus grand des trois écarts de β_1, le chevauchement forcé passe par (A1H, SL).
- La pente de Π en φ contient alors un multiple de a_A b_S, et l'égalité de pentes est cette quadrique.
- L'analogue en couche 2 est 2[a_A(g_A−g_S) − b_A a_S].

Ces circuits sont exactement les échanges intergroupes non factorisables : une case marquée de A transite entre le bloc β_S et le bloc mixte β_1.

**Ce que l'obstacle ne montre pas.** Il bloque la méthode des secteurs linéaires. Il ne prouve pas l'irrationalité, car je n'ai pas établi qu'un optimum se place sur cette quadrique.

## 6. Prochaine cible proposée

La classe m=7, r=3, T=3, q≡5 mod 18 est un premier candidat :
- Paramètres : a≡4 mod 18, fH=4/9, fL=2/3, K=4.
- A : (1, 3, 2, 1). S : (2, 2, 1, 2).
- (L1) et (L2) échouent toutes les deux.

Le problème invariant y a 6 dimensions avec les deux couplages φ et ψ. Un calcul exact (QP par cellules et polynôme minimal si φ* est intérieur) trancherait entre un contre-exemple irrationnel et une rationalité supplémentaire. Je n'affirme rien sur cette classe ; il faut d'abord vérifier qu'elle n'est pas déjà traitée dans le registre.

## Registre suggéré (non écrit)

- **MC** : preuve analytique, tout T.
- **NX** : preuve analytique à relire, T=3, k=1.
- **Exemple m13** : vérification arithmétique manuelle.
- **𝔇** : obstacle calculé exactement, statut d'activité ouvert.

Nouveauté non établie.
