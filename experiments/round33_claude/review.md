# Boucle 33 — rationalité globale à T=3 : factorisation sur les 14 colonnes, sans localisation sur V

## 0. Verdict

- **Théorème OF (preuve complète ci-dessous).** On suppose seulement, en un potentiel optimal invariant p0, la condition faible :
  - (W1) si x,z,u>0, alors x ≤ max(z,u) ;
  - (W2) si z,x,w>0, alors z ≤ max(x,w).

  Sous (W), l'énergie E du profil PB est rationnelle, il existe un potentiel optimal rationnel, et Opt(P,δ) est un polytope rationnel non vide. Par conséquent C_IG est rationnel.
- **Ce que le théorème n'utilise pas :** ni localisation sur V, ni A4, ni restriction aux colonnes centrales. Les 14 colonnes de chaque couche sont traitées.
- **Lien avec l'ordre étudié par Sol :** l'ordre x≤u, z≤w implique (W). (W) est strictement plus faible : seul le plus grand des deux contrastes A doit être dominé.
- **Théorème OS (inconditionnel).** (W1) et (W2) ne peuvent pas échouer simultanément. Si E est irrationnel, alors en CHAQUE potentiel optimal invariant, exactement une couche est « dure ». Le support de cette couche est entièrement rigide (§6) et l'obstruction se réduit à UNE quadrique de rang 4, parmi deux classes à changement de coordonnées rationnel près.
- **Non établi :** la localisation sur V. Elle n'est ni démontrée ni réfutée ici, et elle devient inutile pour la rationalité sous (W).
- **Non établi :** (W) elle-même, l'exclusion du cas dur, et une borne de degré nouvelle.

## 1. Conventions

**Catégories et potentiels.**
- Catégories d'un mode : (L−, L+, H−, H+), de charges −fL, 1−fL, −fH, 1−fH.
- Potentiel invariant : (a0..a3) dans chaque mode A, (s0..s3) dans le mode S.
- Coordonnées invariantes de jauge : x=a1−a0, z=a3−a2, u=s1−s0, w=s3−s2, y=(a2−a0)−(s2−s0).
- Ces cinq quantités sont invariantes par les constantes par mode et par le contraste commun de type. Elles coïncident avec A=(0,x,y,y+z), S=(0,u,0,w).
- MC est utilisé uniquement sous la forme : contrastes présents ≥ 0. La borne 1/2 n'est pas utilisée.

**Problème linéaire à p fixé.**
- Pour une cellule e, P_e est la somme des produits deux à deux des trois potentiels. On a Q_e = 2Σp_v² − 2P_e.
- Les degrés étant fixés sur P, le terme Σ_e B_e Σ_{v∈e} p_v² est constant. Les B optimaux à p0 MINIMISENT donc Σ B_e P_e.
- C'est un problème de transport par couche. Avec un dual φ, les coûts réduits r_e = P_e − φ(e) vérifient r_e ≥ 0, et r_e = 0 sur le support K.

**Indicateurs d'une cellule de couche 1.**
- Bloc S-bas (8 colonnes) : I=[indice A-bas en L+], J=[indice A-haut en H+], K=[indice S en L+].
- Bloc S-haut (6 colonnes) : n = nombre de L+ parmi les deux indices A-bas, et L=[indice S en H+].

**Fonctions linéaires de marges invariantes.**
- Bloc S-bas : c_l + πI + κJ + ρK.
- Bloc S-haut : c_h + πn + θL.
- π est commun aux deux blocs. Cela donne la dimension 6 = rang des marges, donc un noyau de dimension 8 sur 14 colonnes.

**Coûts réduits utiles.** Modulo ces fonctions, et en absorbant xyI dans π :

    f'(I,J,K) = xz·IJ + xu·IK + zu·JK
    g'(n,L)   = x²[n=2] − xy·n + xw·nL

## 2. Lemme RL (restriction rationnelle)

**Énoncé.** Soit K le support maximal des couplages LP-optimaux à p0, au niveau des orbites. Soit W_K le lieu commun d'annulation des formes de circuits Φ_Δ = Σ Δ_e P_e, pour les circuits supportés dans K. S'il existe un sous-espace linéaire rationnel Λ tel que p0 ∈ Λ ⊂ W_K, alors :
- E ∈ ℚ ;
- il existe un potentiel optimal rationnel ;
- Opt est un polytope rationnel non vide.

**Preuve.**
1. **Choix du dual et du couplage.** Goldman–Tucker fournit un dual φ0 strictement complémentaire : r_e > 0 hors K. Prendre B̄ rationnel dans l'intérieur relatif de {B ∈ P : supp B ⊂ K}.
2. **Prolongement continu du dual.** Pour p ∈ Λ, toutes les formes de circuits de K s'annulent. Donc Q|_K appartient à l'espace des lignes de M_K. On pose φ(p) = φ0 + (M_Kᵀ)⁺(Q_K(p) − Q_K(p0)) : c'est continu, et les coûts réduits restent > 0 hors K près de p0.
3. **Identification locale de F.** Par conséquent F(p) = q_B̄(p) pour p ∈ Λ∩U proche de p0.
4. **Maximum sur Λ.** La fonction concave 2δp − q_B̄(p) atteint en p0 un maximum local sur Λ∩U, donc un maximum global sur Λ∩U, de valeur E. L'ensemble M de ses maximiseurs est affine rationnel, et ses points rationnels sont denses.
5. **Potentiel et couplage rationnels.** Les points de M proches de p0 sont des potentiels optimaux globaux. Prendre un tel point rationnel p̂. Alors Opt = {B LP-optimal à p̂ : L_B p̂ = δ} est rationnel, par la structure des points-selles.
6. **Retour aux cellules.** Le passage orbites→cellules se fait par répartition uniforme sur chaque orbite. ∎

Ce lemme reprend le mécanisme de RC.1, réécrit pour être autonome ; aucune nouveauté n'est revendiquée.

## 3. Deux lois de coûts réduits (pour tout dual optimal)

- **(F) Loi de fibre.** r(1,J,K) − r(0,J,K) = t_JK − π, avec t_JK = xzJ + xuK.
  - Sur une fibre, I=1 n'est dans K que si t ≤ π, et I=0 que si t ≥ π.
  - Une fibre entièrement dans K force π = t.
- **(C) Convexité S-haut.** r(0,L) + r(2,L) − 2r(1,L) = x².
  - Si x>0, K contient au plus deux colonnes S-haut par L, et elles sont consécutives.
  - En effet, (0,L),(2,L) ∈ K forcerait r(1,L) = −x²/2 < 0.

## 4. Classification des circuits de couche 1 (géométrie affine, à la main)

Les circuits sont les dépendances minimales des vecteurs (1,0,I,J,K,0) et (0,1,n,0,0,L). Il y en a 103 au total.

| Famille | Nombre | Formes |
|---|---|---|
| Bloc S-bas, 4 points coplanaires (6 faces et 6 plans diagonaux) | 12 | xz, xu, zu, x(z±u), z(x±u), u(x±z) |
| Bloc S-bas, 5 points (tétraèdre de parité ∪ 1 point) | 8 | ±(xz+xu+zu) ; xz+xu−zu ; xz−xu+zu ; −xz+xu+zu (chacune deux fois) |
| Bloc S-haut | 11 | x², et x·(linéaire) |
| Mixtes : arête en I + paire S-haut de même L | 24 | x·(linéaire) |
| Mixtes : tétraèdre « un point par fibre » de motif I_JK + paire | 48 | Φ = (1/D)[zu + a·xz + b·xu] + x(y − wL − εx) |

Paramètres de la dernière ligne :
- D = I00 − I10 − I01 + I11 ≠ 0, a = I11 − I10, b = I11 − I01 ;
- ε = 0, 1 ou 1/2 pour les paires (0,1), (1,2), (0,2).

Justification de la complétude :
- Les 5-circuits sont exactement les 5-ensembles sans 4 points coplanaires. Tout ensemble de type 3+2 en parité contient l'une des six paires impaires coplanaires.
- La partie S-bas d'un circuit mixte doit porter un moment en I non nul avec des moments totaux, en J et en K nuls. Sa projection sur la grille (J,K) est donc un multiple du damier. On obtient soit une arête en I, soit un point par fibre avec D ≠ 0. Les triangles sont impossibles.
- Les formes de tétraèdres sont de rang 4, donc irréductibles.

Contrôles de cohérence :
- On retrouve exactement F1 et F2 (motif 1110) et F3 et F4 (motif 1000) de CM30.
- On retrouve les écarts 2u(x−z) et 2z(x−u).

## 5. Exposition

Toutes les catégories utilisées dans les arguments ci-dessous apparaissent déjà dans le circuit concerné. A4 n'est donc pas nécessaire.

1. **Paires (0,2).** Par (C), elles imposent x=0. Toutes les formes deviennent alors des produits.
2. **5-circuits.** Chacun contient une fibre pleine (pigeonnier), qui fixe π. La loi (F) sur les trois autres points donne xz = xu = 0. Exemples :
   - E∪{100} : π = 0, puis 110 et 101 donnent xz ≤ 0 et xu ≤ 0 ;
   - O∪{011} : π = xz+xu, puis 010 donne xu = 0 et 001 donne xz = 0.

   La forme impose ensuite zu = 0. Deux des trois variables x,z,u sont nulles, et la forme est identiquement nulle sur ce sous-espace rationnel. Ces circuits sont exclus sans aucune hypothèse d'ordre.
3. **Tétraèdres mixtes avec x,z,u>0.** On a t00 < t10, t01 < t11. Par (F), le motif est décroissant ; avec D ≠ 0, seuls les motifs 1000 et 1110 restent. Par ailleurs π = β, la pente en I de l'interpolant affine de f'.
   - Motif 1000 : β = zu ≤ min(xz, xu).
   - Motif 1110 : β = xz+xu−zu ≥ max(xz, xu).

   Dans les deux cas, x ≥ max(z,u).
4. **Factorisation au bord.** Si x = u ou x = z, les huit formes de tétraèdres deviennent x·(forme linéaire rationnelle). Par exemple, pour 1000 avec x=u : x(z + y − wL − εx). Si l'une des variables x, z, u est nulle, elles se factorisent aussi.

**Couche 2.** La substitution (x,y,z,u,w) → (z,−y,x,w,u) a été revérifiée directement sur les P_e : la variable partagée est alors la catégorie A-haute. Les conclusions deviennent :
- tétraèdre actif avec z,x,w>0 ⇒ z ≥ max(x,w) ;
- factorisation si z ∈ {x, w}.

## 6. Théorèmes

**OF.**
- On pose R = intersection des équations de la liste {x=0, z=0, u=0, w=0, x=u, x=z, z=w} qui sont vraies en p0.
- Sous (W), le §5 montre que chaque forme d'un circuit de K se restreint à R en un produit de formes linéaires rationnelles, ou en la forme nulle.
- Pour chaque circuit, un facteur s'annule en p0, puisque Φ(p0) = 0. On pose Λ = R ∩ (ces facteurs).
- Alors p0 ∈ Λ ⊂ W_K, et RL conclut. ∎

**OS.**
- Pour que la couche 1 soit dure, il faut x > z ; pour que la couche 2 le soit, il faut z > x. Les deux ne peuvent donc pas être dures en même temps.
- Si E est irrationnel, alors en tout potentiel optimal invariant, l'une des deux couches est dure. Par exemple H1 :
  - **Ordre strict :** x > max(z,u) et z,u > 0.
  - **Support S-bas exact :** K1 ∩ S-bas est EXACTEMENT T1000 = {100, 010, 001, 011} ou T1110 = {100, 110, 101, 011}. Les complémentaires ont des coûts réduits |t − π| > 0.
  - **Paire S-haut :** K1 contient une paire consécutive, (0,1) ou (1,2), sur au moins un L.
  - **Équation unique :** Ψ + x(y − wL − εx) = 0, avec Ψ = zu ou xz+xu−zu.
  - **Cas de deux paires :** si deux paires sont présentes sur des L différents, on a de plus w = x ou w = 0.
- Toutes les autres conditions sont linéaires rationnelles. Les huit quadriques possibles se réduisent à deux, via le changement unimodulaire y ↦ y − wL − εx.

## 7. Limites et suites

1. **Dépendances.** Les résultats dépendent de PB, de MC (positivité seulement) et de l'invariance par symétrie.
2. **Énumération non contrôlée par machine.** L'énumération des 103 circuits est analytique et n'a pas été contrôlée par machine. Je recommande un vérificateur exact qui couvre :
   - les noyaux ;
   - les formes ;
   - les lois (F) et (C) ;
   - huit mutations : motif non monotone, paire (0,2), 5-circuit, substitution de couche 2, etc.
3. **Ce qui reste ouvert.**
   - (W) n'est pas démontrée et H1 n'est pas exclu.
   - Le transfert de la borne de degré ≤ 6 de CM30 aux formes non centrales G1–G4 n'est pas revérifié : je n'ai pas l'argument sous la main. Sa forme est seulement compatible avec un changement de coordonnées rationnel.
4. **Cible conseillée pour Sol.** Prouver (W) dans une seule couche, par contradiction à partir du support rigide de H1. C'est plus fort et plus localisé que l'ordre complet.
5. **Antériorité.** Goldman–Tucker et les circuits du cube sont classiques. Aucune nouveauté n'est revendiquée.
