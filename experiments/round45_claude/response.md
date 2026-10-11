# Mission 45 : obstruction par les rangées d'amplitude u et w dans (λ, ν)

**Statut.** Tous les calculs sont manuels. Aucun outil n'a été exécuté et aucun calcul exact n'a été fait. Chaque identité marquée **[à vérifier]** doit être contrôlée par polynômes rationnels exacts avant d'entrer au registre. Je ne revendique aucune nouveauté historique.

**Résultat en bref.**
- Je n'obtiens ni preuve universelle d'exclusion, ni candidat admissible.
- J'obtiens trois identités exactes sans θ ni η isolé, sans inversion et sans hypothèse ΨPD (sections 1 à 3).
- J'en tire une proposition d'exclusion paramétrique, avec une borne inférieure conditionnelle sur λ (section 4).
- Je décris un système de fenêtres sans X qui en découle (section 5).

## 0. Notations

- N = l+r = 3T et t1 + t2 = T. On a aussi 2t1 + t2 = l, 2t1 + 4t2 = 2r et 2t1 + 2T = 2l.
- Branche : v = X·(1, ŷ, λ, ν, 1), avec ŷ = 1−λν et Ŝ = ŷ+λ = 1+λ−λν.
- P̂ = v0·v / X = a + rŷ + bλ − (a−s)ν − (b+s).
- Ŵ = w0·v / X = −2α + 2ŷ + 2ρλ − αSν + ρS.
- κ = α + ρS. Le triangle bas correspond à κ ≤ 1, le triangle haut à κ ≥ 1.

## 1. Dépendance exacte en θ, η : la rangée w ne voit que σ = θ+η (manuel)

À partir des masses dures et des triplets fournis :
- coefficient de θ dans vᵀMv : t1·[−2h + 2x(w−x)], avec h = xy − x² + zu ;
- coefficient de η dans vᵀMv : t1·[2x(w−x)].

Sur la branche (x = w = X), les rangées deviennent :
- y : (M0v)_y − t1θX = b_y
- z : (M0v)_z − t1θνX = b_z
- u : (M0v)_u − t1θλX = b_u
- x : (M0v)_x + t1θλνX − t1ηX = b_x
- w : (M0v)_w + t1σX = b_w

Ces formules redonnent exactement t1·NX·θ = R̃_y et η = −(R̃_y + R̃_w)/(t1·NX) du prompt. Les conventions concordent.

Notons m11 = 3μ1−3−σ la masse normalisée de la ligne dure 11. Les huit masses dures s'écrivent alors :
- colonnes : 2−2ρ−2αS+θ, 2ρ−θ, 2αS−θ, θ ;
- lignes : 1−ρS−(σ−θ), σ−θ, ρS−m11, m11.

La fenêtre complète est donc :
- θ ∈ [max(0, 2ρ+2αS−2), min(2ρ, 2αS)] ;
- σ ∈ [max(θ, 3μ1−3−ρS), min(θ+1−ρS, 3μ1−3)].

Projeter sur θ redonne exactement J, puisque σ existe si et seulement si 3μ1−4 ≤ θ ≤ 3μ1−3. La rangée w ajoute donc un vrai paramètre σ, avec la contrainte de paire 0 ≤ m11 ≤ ρS.

## 2. Factorisation des rangées u et w (manuel, [à vérifier])

**Rangée u.** La masse douce ne fait intervenir u que par la ligne 01 (αS), qui est la même dans les deux triangles. Les coefficients de rang un sont v0_u = −lαS et w0_u = −αS. La rangée u se factorise donc globalement par αS :

  **(U)** t1·λ·X·θ = αS·(X·Φ_u − l(1−f))

avec
- Φ_u = 2lν − 2Tŷ + (2l/N)·P̂ + (2N/9)·Ŵ ;
- b_u = lαS(1−f).

Sous forme bilinéaire, Φ_u = c0 + cλ·λ + cν·ν + cλν·λν, avec :
- c0 = (2l/N)(a+r−b−s) + (2N/9)(2−2α+ρS) − 2N/3
- cλ = 2lb/N + 4Nρ/9
- cν = 2l − (2l/N)(a−s) − (2N/9)αS
- cλν = 2N/9 − 2lr/N, qui est < 0 car l²−7lr+r² < 0 pour r/2 < l < 2r.

**Rangée w.** Les termes durs en w donnent t1·X·(2ρS − m11). La rangée w s'écrit alors :

  **(W)** t1·X·m11 = ρS·(X·Φ'_w − r(1−g)) − 2t2·(κ−1)₊·(1−λ)·X

avec Φ'_w = 2t1 + 2t2(1−λ+λν) + (2r/N)·P̂ − (2N/9)·Ŵ.

Le terme correctif provient de l'écart entre les deux triangles : (masse douce w du haut) − (masse douce w du bas) = −2(κ−1)(1−λ).

Les paires de masses sont donc gouvernées séparément :
- cube 011 et cube 001 (somme 2αS) par la seule rangée u ;
- lignes 11 et 01 (somme ρS) par la seule rangée w.

Dans les deux cas, il n'y a ni division par NX, ni hypothèse sur D.

## 3. Somme U/αS + W/ρS : les rangs un se simplifient (manuel, [à vérifier])

Dans Φ_u + Φ'_w, les termes Ŵ s'annulent. Les termes P̂ se combinent en 2P̂. Le terme λν disparaît, car cλν + dλν = 0, vérifié à la main. On obtient :

  **(★★)** t1·X·(λθ/αS + m11/ρS) = X·G − (N−a−b)

où :
- G = 2[(r+a−b−s) + (b−t2)·λ + (l−a+s)·ν] dans le triangle bas ;
- G_haut = G − 2t2(κ−1)(1−λ)/ρS dans le triangle haut.

Le second membre constant est s-libre, car l(1−f) + r(1−g) = N−a−b.

Le facteur de gauche vérifie λθ/αS + m11/ρS ∈ [0, 1+2λ], uniquement par les quatre masses 011, 001, 11 et 01. On en déduit un intervalle pour X :

  **I_X = [(N−a−b)/G, (N−a−b)/(G − t1(1+2λ))₊]**

Cet intervalle doit rencontrer [X_amp, 1/2], où :
- X_amp = max(1/(2A), 1/B) ;
- A = λ + ν + t1(1−λ)/l ;
- B = 4 − 2(t2/r)(1−λ), qui vérifie B > 8/3.

Ces deux minorations viennent directement des bornes d'amplitude du prompt.

## 4. Proposition d'exclusion paramétrique (preuve manuelle)

**Hypothèses utilisées** :
- les rangées u et w de Mv = b5 sur la branche ;
- les masses 011, 001, 11 et 01 ≥ 0 ;
- X ≤ 1/2 et u ≥ 1/2 − z − c(X−z)/(3l) ;
- ν < 1, strictement.

**Non utilisés** : la PSD de M, ΨPD, D, C, l'unicité critique, et les rangées x, y, z.

**Énoncé.** Posons q = (N−a−b)/l et :

  F(λ) = 2a − t1(1+2q) + 2λ·(b − T(1+q))

Pour l'extrémité λ = 1, on a la forme fermée F(1) = 4(a+b) − (10l+7r)/3. Pour λ = 0, on a 3l·F(0) = 6al − (2l−r)(3l+2r−2a−2b).

Tout point stationnaire physique de la branche vérifie :

  **ν ≥ 1 + F_★(λ) / (2(r−b−s))**, donc **F_★(λ) < 0**

avec F_★ = F dans le triangle bas, et F_★ = F − 2t2(κ−1)(1−λ)/ρS dans le triangle haut.

**Preuve.**
1. Si G − t1(1+2λ) ≤ 0, l'inégalité ci-dessous est triviale. Sinon, (★★) et X ≥ 1/(2A) donnent G − t1(1+2λ) ≤ 2(N−a−b)·A.
2. C'est une inégalité affine en ν, dont le coefficient de ν vaut −2(r−b−s) ≤ −2. On divise par ce coefficient.
3. Comme ν < 1, on obtient F_★(λ) < 0. ∎

**Conséquences.** F_★ est affine en λ, et F_haut(1) = F(1).
- Si F_★(0) ≥ 0 et F(1) ≥ 0, la branche est vide. Cela exige en particulier a+b ≥ (10l+7r)/12.
- Si F_★(0) > 0 > F(1), on obtient la borne conditionnelle λ > F_★(0)/(F_★(0) − F(1)). Elle est > 1/2 si et seulement si F_★(1/2) ≥ 0.

**Illustration algébrique en l = r** (évaluation de formules uniquement, ce n'est pas un témoin IG). On trouve F ∝ 8α + 2ρ − 5 + 2λ(2α + 5ρ − 6).
- Pour α = ρ = 3/4 dans le triangle haut, F_haut(0) et F(1) sont tous deux > 0 : la branche est exclue.
- Dans le triangle bas, F(1) < 0 toujours : il n'y a pas d'exclusion, seulement une borne conditionnelle sur λ.

**Portée honnête.** C'est une exclusion réelle d'une région de paramètres, essentiellement le triangle haut avec a+b grand. Le cœur du domaine, où a+b est modéré, n'est pas touché. Ce n'est pas une preuve universelle.

## 5. Système complet sans X ni θ (manuel, non exploité à fond)

**Conditions par rangée** (plus fortes que (★★), qui en est la somme) :
- X ∈ I_u = [l(1−f)/Φ_u, l(1−f)/(Φ_u − 2t1λ)₊] ;
- X ∈ I_w = [r(1−g)/Φ'_w, r(1−g)/(Φ'_w − t1)₊], avec la correction du triangle haut ;
- I_u ∩ I_w ∩ [X_amp, 1/2] ≠ ∅.

**Conditions croisées.** Par exemple l(1−f)·(Φ'_w − t1) ≤ r(1−g)·Φ_u. Ce sont des inégalités de bidegré au plus (2,2) en (λ,ν). C'est là que se trouve la « combinaison des fenêtres » demandée.

**Combinaison z − ρy sans rang un.** Elle tient parce que b = rρ, donc (v0, w0) ont des composantes y et z proportionnelles. Dans le triangle bas :

  **(★)** t1·θ·X·(ν − ρ) = X·Ω_ρ − 2b(1−ρ)

avec Ω_ρ = t1[2ρ(1−ρ)(1+2λ) − 2ραS(1−ν)] + t2[2(1−ρ)(1−κ) + ((1−ρ)(6+4ρ) − 2αS)λ + 2ραS·ν − 2(1−ρ)λν].

Points à noter :
- Sur la droite singulière ν = ρ, θ disparaît, et X = 2b(1−ρ)/Ω_ρ exige Ω_ρ > 0.
- Le côté de cette droite fixe l'usage de θ_min ou de θ_max.
- La version haute n'est pas développée ici.

**Combinaison x, u, w sans rang un.** Un troisième vecteur sans rang un existe : (N/α)·x − (h/αS)·u + (3l/ρS)·w. Il n'est pas exploité.

**Dernière étape, non faite.** Substituer X = β_ν/V, où β_ν ≥ 10/9 pour s = −1 par marge entière manuelle. Cela transforme I_u, I_w et (★) en inégalités polynomiales en (λ,ν), compatibles avec les six formes Θ de la piste centrale. Les rangées u et w y fournissent directement les paires {001, 011} et {01, 11}.

## 6. Cas singuliers et marges

- αS, ρS, l−a+s et r−b−s sont ≥ 1/l, ≥ 1/r, ≥ 1 et ≥ 1 par les populations : il n'y a pas de dénominateur nul.
- A et B sont > 0.
- Les masses nulles sont permises, avec des inégalités larges partout. La seule stricte vient de ν < 1, c'est-à-dire de X > u.
- λ → 0 : (U) reste valable sans division. θ n'est alors pas déterminé par u, mais par y.
- Si G − t1(1+2λ) ≤ 0, la borne supérieure de I_X est infinie et la proposition reste vraie.

## 7. À vérifier en priorité (calcul exact, sans balayage)

1. Les formes Qθ et Qη de la section 1.
2. (U) et (W), y compris Δw = −2(κ−1)(1−λ) dans le triangle haut.
3. G et l'identité cλν + dλν = 0.
4. F(1) = 4(a+b) − (10l+7r)/3 et la forme fermée de F(0).
5. (★) et Ω_ρ.

Si ces identités sont confirmées, la proposition de la section 4 devient une preuve analytique vérifiée, valable sous ses hypothèses déclarées. Le reste demeure une piste.
