# Mission 46 : branches p10/A<B (bas,s− ; bas,s+ ; haut,s+)

**Bilan.**
- Je n'ai ni contradiction générale sur les trois branches, ni contre-exemple.
- J'apporte une **identité exacte** : les masses n'interviennent dans la forme quadratique qu'à travers h et x(w−x).
- J'en tire un **théorème de dualité convexe**, prouvé analytiquement sous une hypothèse de semi-définie positivité explicite. Il fournit :
  - le remplacement de « racine unique » par « maximiseur global » ;
  - deux tests sans masses en forme close ;
  - un certificat de Farkas par coupes dans le plan des masses ;
  - une monotonie stricte.
- Tout est dérivé à la main. **Rien n'a été exécuté.** La vérification T0 (§5) conditionne tout le reste.
- L'argument est de la dualité convexe standard (enveloppe/minimax). Il n'est présenté comme nouveau que pour ce modèle.

---

## 1. Lemme 1 (identité d'indifférence) — preuve analytique

Pour tout v=(x,y,z,u,w) et tout (θ,η) réels, les masses douces étant fixées (bas ou haut) :

**vᵀM(θ,η)v = vᵀM(0,0)v − 2t1·θ·h(v) + 2t1·(θ+η)·x(w−x)**, avec h = xy − x² + zu.

*Preuve.* Notons Q_w(v) = vᵀB_w v, la somme des carrés des différences des valeurs (0,x,y,y+z,0,u,0,w) sur les trois paires.

Dérivée en θ, partie cubes :
- La combinaison est Q(1,2,4) − Q(0,3,4) − Q(0,2,5) + Q(0,3,5).
- Elle vaut (x−y)² + x² − (y+z)² − (y−u)² + (y+z−u)², soit 2x² − 2xy − 2zu = −2h.

Partie lignes (via v1, ∂θ(m01)=+1, ∂θ(m11)=−1) :
- Q(0,0,7) − Q(1,0,7) = 2w² − x² − (x−w)² − w² = 2x(w−x).

Dérivée en η :
- −Q(1,0,6) + Q(1,1,6) + Q(0,0,7) − Q(1,0,7) = 0 + 2x(w−x).

Les termes doux et de rang 2 ne dépendent pas de (θ,η). ∎

*Contrôle de cohérence.* Sur x=w, on retrouve Ψθ = Ψ − 2t1θH de l'énoncé.

**Coordonnées naturelles (θ, m11).** On pose θ+η = 3μ1−3−m11 et M̂ := M(θ=0, m11=0). Alors :
- vᵀMv = vᵀM̂v − 2t1θ·h(v) − 2t1·m11·x(w−x).
- Le polygone des masses s'écrit
  **P = { θ− ≤ θ ≤ θ+, 0 ≤ m11 ≤ ρS, 3μ1−4+ρS ≤ θ+m11 ≤ 3μ1−3 }**,
  avec θ− = max(0, 2ρ+2αS−2) et θ+ = min(2ρ, 2αS).
- Les huit masses dures ≥ 0 ⇔ (θ,m11) ∈ P.

On pose Z := {h=0, x(w−x)=0}. La branche est contenue dans Z, et **sur Z la forme vᵀM(p)v ne dépend pas de p**.

## 2. Théorème 1 (dualité) — preuve analytique

Définitions :
- F(v) := 2b5·v − vᵀM(0,0)v ;
- φ(p) := sup_{v∈ℝ⁵} [2b5·v − vᵀM(p)v] ∈ (−∞,+∞] ;
- Γ := sup_Z F.

**Énoncé.** Soit (v_c, p_c) une stationnarité complète : M(p_c)v_c = b5 et v_c ∈ Z. On suppose **(H_c) : M(p_c) ⪰ 0**, ce qui est vrai si p_c ∈ P et si la PSD issue du couplage est acquise. Alors

**F(v_c) = b5·v_c = Γ = φ(p_c) = min_{p∈ℝ²} φ(p).**

*Preuve.*
1. Pour tout p et tout v∈Z, φ(p) ≥ 2b5·v − vᵀM(p)v = F(v) (Lemme 1). Donc φ ≥ Γ partout.
2. Par (H_c), la fonction v ↦ 2b5·v − vᵀM(p_c)v est concave et de gradient nul en v_c. Donc φ(p_c) = b5·v_c.
3. Comme v_c ∈ Z, cette valeur égale F(v_c), qui est ≤ Γ.
4. Avec le point 1, toutes les inégalités sont des égalités. ∎

Le résultat vaut pour bas/haut, pour s=±1 et pour tous les ordres (λ<ν ou non) à la fois.

## 3. Conséquences

### 3.1 Condition nécessaire : maximum global de ψ — preuve
- Z∩{x≠0} = ⋃_λ range(Pλ), et F(Pλξ) = 2dᵀξ − ξᵀKξ. Donc ψ(λ) := sup F sur range(Pλ) = N/D.
- Une vraie racine impose **ψ(λ_c) = max_{λ∈ℝ} ψ(λ)**, maximum global sur toute la droite réelle, y compris λ<0 et λ>1.
- On a ψ′ = C/D².
- deg N ≤ 4 et deg D ≤ 4, et le coefficient de λ⁷ de C s'annule. Donc **deg C ≤ 6**, avec au plus trois maxima locaux.
- **Seule la racine de C réalisant le maximum global est éligible.**
- On a aussi ψ(λ_c) ≥ lim_{|λ|→∞} ψ = valeur du bloc (y,z). Dénominateur : le déterminant de ce bloc 2×2, qui est > 0 sous (H_PD) ci-dessous.

### 3.2 D>0 sur ℝ et unicité — preuves conditionnelles
- **(H_PD(p0))** : il existe p0∈P avec M(p0) ≻ 0 (det M(p0) ≠ 0).
- Alors K(λ) = PλᵀM(p0)Pλ ≻ 0 pour tout λ∈ℝ, car Pλ est de rang 2 : son mineur sur les lignes (x,u) vaut 1.
- D'où **D>0 et K11>0 sur tout ℝ**. C'est une seconde preuve de MD44, conditionnelle à un seul déterminant 5×5.
- Sans hypothèse stricte, on a seulement K(λ) ⪰ 0 pour tout λ. **Contrôle de modèle :** un D(λ0) < 0 réel contredirait la PSD affirmée.
- **Unicité.** Soient deux racines p_c, p_c′ vérifiant (H_c). Sur [p_c, p_c′], φ est constante et égale au minimum, et v_c, v_c′ maximisent tous deux pour chaque M(p(t)). Donc M(p_c)(v_c − v_c′) = 0. **Si det M(p_c) ≠ 0, alors v_c est unique** (donc X, λ, ν aussi), et les multiplicateurs forment un ensemble convexe (point ou segment).
- Rang singulier : sinon, v_c n'est déterminé qu'à ker M(p_c) près.

### 3.3 Tests sans masses en forme close — conditions nécessaires prouvées
Sur la branche (X ≤ ½, 0<λ<ν<1, b ≥ 1, a−s ≥ 1, f<1, g<1) :

**b5·v_c < B♯ := ½[(3a−s)(1−f) + (3b+s)(1−g)] + [s=−1]/3.**

Par le Théorème 1, cela donne trois tests. **Si l'un échoue, aucune racine n'existe pour ce tuple (les trois branches à la fois) :**
- **(N1)** ψ(λ0) < B♯ pour tout réel λ0. Les points tests λ0 ∈ {0, −1, ∞} suffisent comme certificats.
- **(N2)** Γ_{S1} < B♯ et Γ_{S2} < B♯, avec S1 = {x=0, z=0} ⊂ Z et S2 = {x=0, u=0} ⊂ Z. Ces deux sous-espaces sont sans masses.

**Forme sur S1, v = (0,y,0,u,w)** (identique en bas et en haut) :

Q1 = t1[4y² + 4αS·u(u−y) + 2ρS·w²] + t2[(6−2αS)y² + 4ρS·w(w−y) + 2αS(y−u)²] − (2/N)(ry − (a−s)u − (b+s)w)² − (2N/9)(2y − αS·u + ρS·w)²,

avec b_{S1} = (−2s/3, (a−s)(1−f), (b+s)(1−g)).

**Forme sur S2, v = (0,y,z,0,w)**, avec Y = y+z :
- Partie dure : t1[4(1−ρ)y² + 4ρY² + 2ρS·w²].
- Cubes doux, bas : t2[4Y² + 4ρS·w(w−Y)].
- Cubes doux, haut : t2[(2−2ρS)·2Y² + (2−2α)(2Y² − 2Yw + 2w²) + (2α+2ρS−2)(2y² − 2yw + 2w²)].
- Lignes douces : t2[m10(z² + Y² + y²) + m20·2Y² + αS·2y²], avec m10 et m20 ceux de la branche.
- Rang 2 : −(2/N)(ry + bz − (b+s)w)² − (2N/9)(2y + 2ρz + ρS·w)².
- b_{S2} = (−2s/3, 2b(1−g), (b+s)(1−g)).

Dénominateurs et cas singuliers :
- Γ_{Si} = bᵀG_i⁻¹b, de dénominateur det G_i. On a G_i ⪰ 0 sous la PSD.
- Si det G_i = 0 et b ∉ range G_i, alors Γ = +∞ et le tuple est exclu.

Je ne sais pas si ces tests échouent quelque part : **non évalué**.

### 3.4 Alternative de Farkas, coupes et monotonie — preuve
Pour p avec M(p) ⪰ 0 et det M(p) ≠ 0, on pose v_p = M(p)⁻¹b5. Alors :

**∇φ(p) = 2t1·( h(v_p), x_p(w_p − x_p) )** dans les coordonnées (θ, m11).

- **Monotonie.** Sur Ω = {M≻0}, à m11 fixé, θ ↦ h(v_p) est croissante. À θ fixé, m11 ↦ x_p(w_p − x_p) est croissante. Cela découle de la convexité de φ.
- **Coupe.** Pour une racine p_c : g(p)·(p_c − p) ≤ Γ − φ(p) < B♯ − b5·v_p, avec inégalité stricte vers 0 dès que g(p) ≠ 0. Les points p_i de la coupe peuvent être hors de P.
- **Certificat d'exclusion rationnel.** Il suffit que P ∩ ⋂_i {q : g_i·(q − p_i) < 0} = ∅. C'est un programme linéaire en dimension 2, avec multiplicateurs de Farkas exacts.
- **Alternative sous (H_PD sur tout P).** Soit p* = argmin_P φ. Ou bien g(p*) = 0, et v* est **le seul candidat** de toute la famille Z. Ou bien p* ∈ ∂P avec −g(p*) dans le cône normal, et aucune racine n'existe. Les deux cas s'excluent.
- **Conséquence.** La recherche d'un « vrai candidat physique » se réduit, pour chaque tuple, à une minimisation convexe 2D sur P, suivie de la vérification de 0<λ<ν<1.
- La preuve de haut,s− (θ_c > 2αS) s'y lit comme un argmin situé sur l'arête θ = θ+.

## 4. Réponse à la question prioritaire (U/W)

Je n'obtiens pas de contradiction par cette voie. Ce n'est pas un théorème d'impossibilité.

**Obstruction structurelle.**
- Le coefficient de λν dans Φu vaut 2(l² − 7lr + r²)/(9N) < 0, car l/r ∈ (½, 2).
- Donc ω1·U/αS + ω2·W/ρS, à poids constants, est sans λν **seulement si ω1 = ω2**.
- Or le couplage η de P porte sur θ + m11, c'est-à-dire sur des poids 1:1 en (θ, m11), et non sur (λ/αS, 1/ρS). Les combiner exige des poids dépendant de λ, ce qui réintroduit λν.
- Surtout, U, W, les boîtes et les contraintes ST laissent (X, λ, ν) libres en dimension 3. Toute fermeture doit injecter au moins une égalité sans masse : le système projeté, ou de façon équivalente l'énergie b5·v = vᵀM0v.

**Version utile.** Sur la courbe X = NX/D, ν = NU/NX, on pose

Σ(λ) := NX·2[(r+a−b−s) + (b−t2)λ] + 2(l−a+s)·NU − D0·D.

Ce polynôme est de degré ≤ 4. En haut, on retranche 2t2(κ−1)(1−λ)NX/ρS. La condition nécessaire en la racine est **0 ≤ Σ(λ_c) ≤ t1(1+2λ_c)·NX(λ_c)**, avec NX > 0. D'après 3.1, il suffit de la tester au seul argmax global de ψ.

## 5. Tâches pour Sol (calcul, distinctes du domaine polygonal (λ,ν) de l'autre agent)

- **T0** : vérifier symboliquement le Lemme 1, ainsi que les formes Q1 et Q2 contre la construction générale de M. Si T0 échoue, toute cette note est invalide.
- **T1** : comparer (N2) Γ_{S1}, Γ_{S2} et (N1) ψ(0), ψ(−1), ψ(∞) à B♯, en symbolique sur les domaines des trois branches.
- **T2** : pour chaque tuple, calculer l'argmax global réel de ψ ; tester λ ∈ (0,1), ν(λ) ∈ (λ,1), puis Σ, puis (θ, m11) ∈ P.
- **T3** : certificats d'arêtes de P. On minimise φ sur chaque arête (problème univarié rationnel de dénominateur det M), puis on vérifie les signes KKT. Tenter ensuite un signe paramétrique de h(v) sur l'arête θ = θ+.
- **T4** : si un tuple passe T1 à T3, calculer argmin_P φ, isoler λ_c par changement de signe de C, et certifier les marges. λ_c est génériquement algébrique : on attend un certificat d'intervalle, pas un rationnel exact.

## 6. Statuts

| Énoncé | Statut |
|---|---|
| Lemme 1, Théorème 1, 3.1, 3.4 | preuve analytique à la main, non compilée, T0 requis |
| D>0 sur ℝ, unicité de v | preuve conditionnelle à H_PD (det M ≠ 0 explicite) |
| N1, N2, borne Σ | conditions nécessaires prouvées, non évaluées |
| Exclusion de bas,s− / bas,s+ / haut,s+ | **non établie** |
| Candidat physique | **aucun** ; procédure de décision exacte proposée |
