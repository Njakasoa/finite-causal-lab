# Recherche 38 : rapport (calcul manuel, sans outils)

## Verdict

**Aucune exclusion universelle des quadriques dures dans le régime central, et aucune instance IG irrationnelle.** Je n'ai démontré ni l'ordre central conditionnel x≤u, z≤w, ni une localisation, ni une instance IG irrationnelle.

Sont établis ci-dessous, par calcul manuel non vérifié par machine :

- **Théorème D** : une dualité de complément exacte. Combinée au miroir, elle réduit toute branche dure à « couche 1, cube 1000 ».
- **Proposition U** : une identité exacte pour u sur les faces 1000 et 1110, et une borne supérieure stricte qui en découle.
- **Remarque O** : elle explique pourquoi l'ordre x≤u ne peut pas venir du cube dur lui-même.

Ces résultats réduisent et orientent la recherche. Ils ne la concluent pas.

---

## Théorème D — dualité de complément (preuve analytique)

**Énoncé.** Soit C le complément des marques dans les huit catégories, à profil fixé. Il agit ainsi :

- **Profil** : (α,ρ,αS,ρS,s) ↦ (1−α,1−ρ,1−αS,1−ρS,−s). Donc f↦1−f, g↦1−g, μi↦3−μi. Les paramètres l, r, c, h, m sont inchangés.
- **Contrastes** : (x,y,z,u,w) ↦ (x, x+w−y−z−u, z, u, w).
- **Variables de couplage** : τ↦2−τ et τ′↦2−τ′.
- **Faces** : cube 1000 ↔ cube 1110, paire de ligne (ε,L) ↔ (1−ε,1−L), et donc P10 ↔ P10.

Les propriétés suivantes en découlent :

1. L'énergie de point-selle du profil fixé, le polytope des couplages optimaux (à relabellisation près) et la rationalité sont invariants.
2. Le régime central est invariant, ainsi que la stricte dureté 1 (x>max(z,u)>0), puisque les contrastes x, z, u, w sont fixes.
3. **Covariance de la quadrique.** Posons Q₁₀₀₀ = zu + x(y−wL−εx). Alors Q₁₁₁₀(C·) = −Q₁₀₀₀. Il en va de même pour Y : Y(C·) = −Y. EY est covariante et EE est invariante.

**Preuve.**

- *Invariance de l'énergie.* Le complément envoie δ sur −δ, car (1−marque)−(1−f) = −(marque−f). Or E(−δ) = E(δ), avec p↦−p.
- *Lecture des contrastes.* On relabellise les catégories, puis on recentre par la jauge de chaque mode. On ramène enfin le haut non marqué de S à 0 par tζ. Cette dernière opération décale uniformément de mt l'écart haut−bas dans chaque mode, et ζ est projeté de l'énergie. Le mode A devient (0, x, x−y−z, x−y) et S devient (0, u, u−w, u). D'où y′ = x+w−y−z−u.
- *Covariance de la quadrique.* Avec β′ = xz+xu−zu, L′ = 1−L et ε′ = 1−ε :
  β′ + x(y′−wL′−ε′x) = xz+xu−zu + x(−y−z−u+wL+εx) = −zu − xy + xwL + εx² = −Q₁₀₀₀.
- *Cube 1110.* Les cellules 100, 010, 001, 011 de 1000 deviennent 011, 101, 110, 100. On obtient le cube 1110 de poids (100, 110, 101, 011) = (4−τ−2ρ−2αS, τ+2ρ−2, τ+2αS−2, 2−τ). Ses marges valent (τ, 2ρ, 2αS) et sa masse 2, et la pente en τ vaut xz+xu−zu = β₁₁₁₀.
- *Covariance de Y.* Y′ = (x+w−y−z−u) − (1−α)x + (1−ρ)z + (1−αS)u − (1−ρS)w = −Y.
- *Covariance de EY.* τ−2α ↦ −(τ−2α) et −3ms ↦ +3ms, donc les deux membres changent de signe.
- *Invariance de EE.* Les termes de variance sont invariants, et −2sY/3 ↦ −2(−s)(−Y)/3.
- *Commutation avec le miroir.* C commute avec le miroir Σ : (x,y,z,u,w)↦(z,−y,x,w,u). Les deux composées donnent (z, y+z+u−x−w, x, w, u). Le groupe engendré est d'ordre 4.

**Corollaires.**

- (a) Toute branche dure se ramène à la couche 1 avec le cube 1000, au prix de s↦−s et du complément du profil.
- (b) Les exposabilités 1000 et 1110 que vous donnez sont exactement échangées par C : 3f<2 ↔ 3f>1, 2α+ρ<2 ↔ 2α+ρ>1, 3f+ρ>1 ↔ 3f+ρ<3. C'est un contrôle de cohérence.
- (c) La branche 1000/P10 de Sol couvre automatiquement 1110/P10, avec y = x−z−u+zu/x.
- (d) Tout énoncé d'ordre portant sur x−u ou z−w n'est à prouver que sur la face 1000.

**Limite.** Ce théorème concerne le problème à profil fixé. Je n'affirme pas que C(profil PB) soit le profil canonique d'une classe IG. Un lemme d'exclusion ne se transfère que s'il n'utilise aucune arithmétique de classe.

---

## Proposition U — identité exacte pour u sur la face 1000

**Hypothèses.** Le cube de la couche 1 est 1000 au point-selle, et z,u>0 (sinon la quadrique se factorise). Notons ω = τ−2+2ρ+2αS > 0 le poids de 011, γ = 2c/(3l) et η = h/(3l).

**Énoncé.**

  2u−1 = γ[ zω/(2αS) − z − τ(x−z)/(2(1−αS)) ] + η·z·D″,

où D″ = E[n′ | S bas marqué] − E[n′ | S bas non marqué] dans la ligne 2. De plus D″≤0. Par conséquent :

  **u ≤ 1/2 − cτ(x−z)/(6l(1−αS))**, et donc u<1/2 sous stricte dureté 1.

Par le Théorème D, la version 1110 est : u ≤ 1/2 − c(2−τ)(x−z)/(6l·αS).

**Preuve.**

- *Stationnarité par catégorie.* On a 3p_v − E_v[S_e] = δ_v + λ_mode, en sommant sur la catégorie. La différence marqué−non marqué donne u = (1+ΔP)/2, où ΔP est la différence des sommes moyennes des partenaires.
- *Pourquoi les constantes se compensent.* Les sommets S bas ont la même répartition entre couches, γ et η, qu'ils soient marqués ou non. Les constantes de couche s'annulent donc.
- *Contribution de la couche 1.* En couche 1, S bas n'apparaît que dans le cube 1. Pour K=1, la somme des partenaires vaut y+zJ, avec J=1 seulement sur 011. Pour K=0, elle vaut y+x sur 100 et y+z sur 010.
- *Contribution de la couche 2.* En couche 2, S bas n'apparaît que dans la ligne 2, où la somme des partenaires vaut 2y+zn′.
- *Signe de D″ (échange).* Le coût de la ligne 2 vérifie c(n′,1) − c(n′,0) = zu·n′. Supposons qu'une cellule (n₁,1) et une cellule (n₀,0) avec n₁>n₀ soient toutes deux dans le support. Échanger leurs étiquettes conserve les marges et change le coût de zu(n₀−n₁) < 0. C'est impossible pour un couplage optimal au point-selle, donc D″≤0.
- *Conclusion.* Enfin ω ≤ 2αS. Pour 1110, le calcul direct donne ΔP = −(2−τ)(x−z)/(2αS) − z(τ+2ρ−2)/(2−2αS), ce qui est cohérent avec D.

La même combinaison retrouve la borne inférieure ST : u ≥ 1/2 − z − c(x−z)/(3l). C'est un contrôle de cohérence.

---

## Remarque O — pourquoi l'ordre central doit venir d'ailleurs

Cette remarque est une conséquence de U, pas un théorème d'exclusion.

Sur la face 1000, le cube dur lui-même abaisse u. Plus τ(x−z) est grand, plus u est petit, ce qui pousse vers x>u, c'est-à-dire vers la stricte dureté.

Une preuve éventuelle de x≤u au centre devrait donc venir des termes de la ligne 1 et du cube 2 dans l'équation de x, ou de l'équation de liaison y = εx+wL−zu/x combinée avec EY. Elle ne peut pas venir d'une comparaison des cubes. C'est cohérent avec COX et avec l'échec de la domination couche par couche (m22r8q29).

Je n'ai pas obtenu le signe pondéré requis.

---

## Lacunes exactes

1. Je n'ai pas résolu le système complet sur la face 1000 au centre : les cinq équations Mv = b5, la liaison, EY, et le paramètre libre τ′ de la couche douce. Pour exclure la face, il faudrait que l'arête dure soit monotone, c'est-à-dire que le τ prescrit par EY sorte de l'intervalle ouvert (fenêtre du cube ∩ fenêtre de la paire).
2. Pour les fenêtres de ligne, j'ai seulement les ordres gloutons : intervalles en ν selon que w<x ou w>x. Je n'ai rien prouvé au-delà.
3. Aucune instance avec toutes les inégalités duales globales n'a été construite.

## Contrôles machine suggérés

Ce sont des identités polynomiales simples :

- Q₁₁₁₀∘C = −Q₁₀₀₀, Y∘C = −Y, et EE∘C = EE ;
- les poids et les marges du cube 1110 image ;
- l'identité U, sur des points-selles rationnels déjà archivés (COX, m8r3, NX), en exploitant aussi la réduction de cas de D ;
- une mutation qui inverse le signe de D″ doit être rejetée.

Nouveauté historique et portée majeure : non établies.
