# Revue37 : réduction structurelle de Ry=0 à une seule inégalité scalaire

**Statut.** Je n'ai ni preuve universelle ni contre-exemple. J'obtiens une réduction exacte : les huit tests de coins se ramènent à **un seul scalaire G** comparé à deux marges, dont je prouve la positivité. Le cas f=g est fermé. L'obstruction restante est un terme explicite unique, proportionnel à (g−f)·P. Tous les calculs sont faits à la main, sans outil. Ce sont des propositions à vérifier symboliquement, pas des résultats validés.

## R1. Identités préalables (ingrédients RP36 seuls)

- **c, h.** On a c=2l−r et h=2r−l. Donc 2c+h=3l, c+2h=3r, et 9lr−2m²=ch>0. On en déduit Ω=ch+m².
- **Notations.** σ:=sm/(3lr) et d:=g−f.
- **Paramètres A et S.** α=f+s/(3l), αS=f−2s/(3l), ρ=g−s/(3r), ρS=g+2s/(3r).
- **Bornes du rectangle, toutes exactes.** Ce sont des fonctions de μ1, μ2 et σ :
  - 2−2α−2ρ−2αS = 2(1−μ1)+2σ
  - 1−2ρ−αS = (1−μ2)+2σ
  - 1−2α−ρS = (1−μ1)−2σ
  - 2−2α−2ρ−2ρS = 2(1−μ2)−2σ
- **Projection.** Poser Z:=lr·d·P/D, avec P=mK+3lr−m² (= le facteur de C1). Alors :
  - e := x−u = z−w = 3C1/4 = (9/2)sZ ;
  - x−z = (3/2)A0·Z = sA0e/3. Cela utilise B0−m²(1−f−g)=P.
- **Résidu.** Y0 = −s(x/l+z/r) + e(d+2σ).

## R2. Théorème de réduction (proposé)

On pose les quatre marges, puis G :

- A⁺ = min(2(α−σ), 2(1−μ1))
- A⁻ = min(2(α+σ), 1−μ1)
- B⁺ = min(2(ρ−σ), 1−μ2)
- B⁻ = min(2(ρ+σ), 2(1−μ2))

    G = s[c(1−μ1)+h(1−μ2)]/m − κd,
    κd = (g−f)·P·W/(mD),  W = ch(m+s(l−r)A0) + 3sΩlr(g−f).

Alors on a, exactement :

- **Recentrage.** τ−2α ∈ [2σ−A⁻, 2σ+A⁺] et τ′−2ρ ∈ [−2σ−B⁺, B⁻−2σ].
- **Résidu central.** Ψ := (2/(3m))(ΩY0+3ms) = 2σ(cx+hz) − G. Donc G est, au facteur près, le résidu Ry au point rationnel (τc, τ′c) = (2α+2σ, 2ρ−2σ).
- **Critère.** Ry=0 est faisable ⟺ **−(cxA⁺+hzB⁺) ≤ G ≤ cxA⁻+hzB⁻**.
- **Branches.** Les huit inégalités de coins correspondent aux 2×2 choix de branches dans chaque min.

**Contrôles internes.**
- Le miroir (l↔r, c↔h, f↔g, s→−s) envoie G→−G et A⁺↔B⁻, A⁻↔B⁺. P, D et W sont invariants : le système est auto-miroir.
- Pour d=0, deux calculs directs indépendants (coin second et branche pure) redonnent les mêmes pentes.

## R3. Positivité des marges : l'intégralité est utilisée ici

Pour s=+1 et a,b≥1, on a α−σ ≥ h/(3lr) > 0 et ρ−σ ≥ c/(3lr) > 0. Pour s=−1, α+σ ≥ h/(3lr) et ρ+σ ≥ c/(3lr). Avec μi≤1, on obtient **A±, B± ≥ 0**. En particulier :

- U1−L1 = A⁺+A⁻ ≥ 0 et U2−L2 = B⁺+B⁻ ≥ 0, donc le rectangle est non vide.
- C'est exactement ce qui échoue au point continu f=g=0, s=+1. Là, a=1/3 et α−σ<0.
- L'hypothèse **aL, aH ≥ 1** suffit ; la positivité des catégories S n'a pas été utilisée à ce stade.

## R4. La partie principale est toujours faisable

Pour s=+1, avec x, z ≥ 1/4, m≥6 et l/2<r<2l :

- 2x(α+σ) ≥ ½(4/(3l)+1/(3r)) > 1/m ;
- 2z(ρ+σ) > 1/m ;
- x, 2z ≥ 1/m.

Donc c(1−μ1)/m ≤ cxA⁻ et h(1−μ2)/m ≤ hzB⁻, et l'inégalité basse est triviale. Le cas s=−1 suit par miroir. Les deux marges

    Mup := cxA⁻+hzB⁻−P0 ≥ 0,  Mlow := cxA⁺+hzB⁺+P0 ≥ 0,  avec P0 = s[c(1−μ1)+h(1−μ2)]/m,

donnent la forme équivalente :

    **Ry=0 faisable ⟺ −Mup ≤ κd ≤ Mlow.**

## R5. Cas fermé f=g

Si f=g, alors C1=C2=0, κd=0, et le critère tient par R4. Les pentes se factorisent. Pour s=+1, avec X=(1−f)/2 :

- coin second haut : (1−μ)(3lX+s) ;
- coin second bas : (1−μ)(3rX−s) ;
- branche pure : 2XmαS + (1−μ) ;
- branches mixtes : 2cXρ + (1−μ)(hX+1) et (1−μ)(2cX+1) + 2hX(ρ−σ).

À f=g=1/3, l'égalité est atteinte exactement : coin dégénéré, solution unique. Ce cas semble rare dans les vraies classes IG ; l5r7 ne donne que f=1/3, hors IG. **Non vide parmi les classes IG : non vérifié.**

## R6. Obstruction résiduelle : un seul terme

κd s'annule si g=f ou si P=0, c'est-à-dire mK = l²−lr+r². Sa taille dépend du produit d·P.

- **Majorations faciles.**
  - D ≥ 3lrA0B0(1−9/m²) ;
  - |P| ≤ m²/3 et P = B0−m²(1−f−g) ;
  - |d| ≤ max(1−μ1, 1−μ2) ;
  - K ≥ r·d⁺ + l·d⁻, ce qui interdit d grand avec P très négatif.
- **Estimations heuristiques.**
  - Pour l=r, |κd| reste de l'ordre de quelques 10⁻² pour des marges O(1).
  - Pour c=1, μ2=1 : P>0 et κd ≈ 0,03/l, pour une marge Mlow ≈ 0,67/l.
  - Aucun cas dangereux trouvé, mais **ces estimations ne constituent pas une preuve**.
- **Régime critique à traiter.** c ou h petit (t=lr/m² proche de 2/9), avec μ1 ou μ2 proche de 1. Dans ce régime, une partie des marges est O(1/l), et le terme 3Ωlr·d²·P/(mD) n'a pas de facteur ch.

## R7. Suite proposée (root/Sol)

1. **Vérification symbolique.** Vérifier l'identité Ψ = 2σ(cx+hz) − G après multiplication par mD, ainsi que les identités e et x−z de R1. Mutations suggérées : signe de σ, échange A⁺/A⁻, facteur 3 dans W.
2. **Contrôle sur les classes existantes.** Sur les 11892 classes, calculer min(Mup−(−κd), Mlow−κd) et le ratio |κd|/marge. S'il reste uniformément ≪1, prouver |κd| ≤ marge avec les majorations de R6, puis découper le régime critique par Bernstein, comme pour RP36.
3. **Contre-exemple éventuel.** S'il existe, il est à chercher là où sgn(κd) est défavorable : s·d·P·W de signe adverse, c ou h petit, μ proche de 1.

**Non établi :** universalité de Ry=0, rationalité globale, existence d'instances IG avec f=g, nouveauté historique et portée majeure.
