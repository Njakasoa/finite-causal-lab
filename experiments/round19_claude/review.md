# Atteinte de l'énergie IG au minimum de variance : une réduction linéaire exacte et un nouveau cas atteint (m4,T3,r2)

**Statuts.** Les §1 à §3 sont des preuves analytiques, IG/GH/ES/EL étant pris comme prémisses. Le §4 est une vérification exacte faite à la main, sans outil. Aucune nouveauté n'est revendiquée. Je n'ai **pas** trouvé d'obstruction valable pour tous les B. Je donne à la place le critère exact qui la certifierait ou l'exclurait, et un cas où la symétrie ne suffit pas mais où l'atteinte a lieu quand même.

Notations : M_B = Σ_e B_e 1_e 1_eᵀ, donc L_B = T·I − M_B et (M_Bx)_v = Σ_{e∋v} B_e S_e(x).

## 1. Lemme U : vecteur propre universel

Soit η le vecteur valant κ_H sur les hauts et κ_L sur les bas, dans tous les modes, avec r·κ_H + l·κ_L = 0. Alors **η est un vecteur propre de L_B pour tout B∈P**. De plus δ⊥η équivaut à Σ_hauts δ = 0.

*Preuve.*
- Pour e∈E_j, S_e(η) = jκ_H + (T−j)κ_L =: σ_j ne dépend que de la couche.
- Donc (Mη)_v = Σ_j σ_j d^j_v ne dépend que du type de v, car les degrés de couche ne dépendent que du type.
- M préserve U : la somme sur un mode vaut Σ_e B_e S_e(x) = Σ_w x_w = 0, puisque tous les degrés valent 1.
- Les vecteurs « constants par type » de U forment une droite. Donc Mη ∝ η.
- Enfin δ·η = (κ_H − κ_L)·Σ_H δ, puisque Σ_L δ = −Σ_H δ. ∎

Ainsi W := U ∩ η^⊥ est invariant par **tous** les L_B, B∈P. La contrainte « somme sur les hauts nulle » est exactement δ∈W.

## 2. Théorème R : réduction linéaire et symétrie

Fixons δ∈W et posons :
- F* = argmin_{B∈P} Σ_e B_e S_e² (une face de P) ;
- D* la valeur de ce minimum ;
- G le groupe des permutations de modes et d'états qui préservent le type haut/bas et δ.

On suppose TN > D*.

**(R1)** On a min_P Phi(·,δ) ≥ c²N²/(2m(TN−D*)). L'égalité a lieu si et seulement s'il existe B∈F* tel que

```
Σ_e B_e S_e(δ) S_e(ζ) = 0   pour tout ζ ∈ W ∩ δ^⊥.        (COV)
```

**(R2)** On peut se restreindre à B G-invariant, et à ζ parcourant une base de W^G ∩ δ^⊥. L'atteinte est donc la faisabilité d'un programme linéaire à **dim W^G − 1** équations supplémentaires. Une non-atteinte possède un certificat de Farkas rationnel :
- un multiplicateur par degré de couche ;
- un multiplicateur pour la variance ;
- un multiplicateur par équation COV.

**(R3)** Si dim W^G = 1, l'atteinte est automatique au niveau D*.

Si dim W^G = 2, il n'y a qu'une seule fonctionnelle ψ(B) = Σ B_e S_e(δ)S_e(ζ). L'atteinte équivaut alors à min_{F*^G} ψ ≤ 0 ≤ max_{F*^G} ψ, soit deux programmes linéaires.

*Preuve.*
- L_Bδ ∝ δ équivaut à M_Bδ ∈ ℝδ. Comme M_Bδ∈W (§1), cela équivaut à ⟨ζ, M_Bδ⟩ = 0 pour tout ζ∈W∩δ^⊥. Or ⟨ζ, Mδ⟩ = Σ B_e S_e(ζ)S_e(δ).
- Phi ≥ Rayleigh(B) ≥ c²N²/(2m(TN−D*)). L'égalité exige B∈F* et l'équation propre.
- Si aucun B ne convient, le minimum, atteint par semi-continuité inférieure sur un compact, est strictement plus grand.
- P et F* sont G-invariants et COV est G-équivariante. La moyenne sur G d'une solution reste donc solution.
- Pour B G-invariant, Mδ ∈ W^G. Seuls les ζ de W^G comptent. ∎

Le cas BO binaire est l'instance dim W^G = 1 : une orbite pour les modes marqués, une pour les autres, plus la contrainte η. Le contre-exemple de la boucle 17 est un B non moyenné.

**Conséquence structurelle.** La variance scalaire minimale, jointe au profil minimal, ne suffit que si dim W^G = 1. Sinon, il faut dim W^G − 1 covariances supplémentaires.

## 3. Corollaire β : régime à deux valeurs consécutives

On écrit δ_v = ε_v − φ_v, avec ε_v∈{0,1} (sommet « haut de profil ») et φ_v la partie fractionnaire du type. Pour e∈E_j :
- S_e = J_e − Φ_j, où J_e est le nombre de sommets ε=1 dans e et Φ_j = jφ_H + (T−j)φ_L ;
- f_j = {Φ_j}.

Si D* = Σ_j w_j f_j(1−f_j) est atteint, toute cellule de F* a J_e ∈ {⌊Φ_j⌋, ⌈Φ_j⌉}. Notons ν_v la masse que B met sur les cellules « hautes » (J = ⌈Φ_j⌉) contenant v. Alors, sur F*,

```
équation propre  ⟺  ν_v = κ δ_v + Σ_j f_j u^j_v   pour tout v,   κ = D*/N.     (β)
```

*Preuve.* On a Σ_{e∋v} B_e S_e = −Σ_j f_j d^j_v + ν_v, et l'équation propre s'écrit Σ_{e∋v} B_e S_e = κδ_v. ∎

Sur cette face, ψ = Σ_v ζ_v ν_v. En effet, les sommes de couche de S(ζ) sont nulles car ζ∈W.

(β) est une condition de **régularité des degrés hauts**, linéaire et locale. Elle donne un test d'obstruction suffisant. Si, dans la couche j, aucune cellule basse (ou aucune cellule haute) admissible ne contient v, alors ν_v est forcé. La non-atteinte suit dès que la valeur forcée diffère du membre de droite de (β). Je n'ai pas trouvé de cas où ce forçage échoue ; dans les cas calculés, il est cohérent.

**Application au cas de Sol (m3,T5), sans le recalculer.**

- t=1 : les orbites de G sont A-bas, A-haut, B-bas₁, B-bas₂, B-haut. Il y a trois contraintes, donc **dim W^G = 2** : un seul test ψ. Un ζ entier convient : A=(−2,−2,4), B=(−1,2,−1). Il est bien dans U, vérifie Σ_H ζ = 4 − 4 = 0, et ⟨ζ,δ⟩ = 0.
- Avec κ = 1/5, la condition (β) devient **ν_v = 3/5 + ε_v/5**, sous réserve que D = 16/25 soit atteignable.
- t=2 : de même, dim W^G = 2.

Pour Sol, la question se réduit donc au signe de ψ sur F*^G, soit deux programmes linéaires.

## 4. Nouveau cas : m=4, T=3, r=2, q≡0 mod 3

**Paramètres** (vérifiés depuis IG §1) :
- k = 1, h = 2, l = 2, a(q) = 2q − 2 ;
- d*_L = (2q−2)/3 et d*_H = (q−1)/3 ;
- u: bas (2/3 en couche 1, 1/3 en couche 2), hauts (1/3, 2/3) ;
- w₁ = w₂ = 2 ;
- p = 1/2, g = 3/4, β = 1/2, V = 2, c = 3/8 ;
- M_k = M_{k+1} = 24, P0 = 12.

Pour q≡0 mod 3 : φ_L = 1/3 et φ_H = 2/3.

**Profils minimaux.** Pour δ_L ∈ {−1/3, 2/3} et δ_H ∈ {−2/3, 1/3} :
- la somme nulle par mode impose deux ε=1 par mode ;
- Σ_H δ = 0 impose quatre hauts à ε=1 et deux bas à ε=1 ;
- donc N = 12/9 + 12/9 = **8/3** pour tout profil admissible à deux valeurs.

Il y a deux arrangements :
- X,X,Z : dim W^G = 1, atteinte au niveau D* par R3 ;
- **X,Y,Y** : X a ses deux hauts à ε=1, Y = (L↑, L↓, H↑, H↓). Ici **dim W^G = 3**, donc la symétrie ne suffit pas.

**Variance accessible.**
- Φ₁ = 4/3, f₁ = 1/3 ; Φ₂ = 5/3, f₂ = 2/3.
- D_AC = 2·(2/9) + 2·(2/9) = 8/9.
- κ = 1/3.
- (β) exige ν = 1/3 + ε/3 : 2/3 pour les sommets ε=1, 1/3 pour les autres.

**Construction X,Y,Y** (mode 1 = X, modes 2 et 3 = Y, symétrie 2↔3, poids agrégés sur les deux copies de mode 1, paramètre a∈[0,1/3]) :

```
couche 1 : (H1,L↑,L↓)=(H1,L↓,L↑)=a        J2
           (H1,L↓,L↓)=2/3−2a               J1
           (L1,L↑,H↑)=(L1,H↑,L↑)=1/3−a     J2
           (L1,L↑,H↓)=(L1,H↓,L↑)=1/3       J1
           (L1,L↓,H↑)=(L1,H↑,L↓)=a         J1
couche 2 : (H1,L↑,H↓)=(H1,H↓,L↑)=1/3       J2
           (H1,L↓,H↑)=(H1,H↑,L↓)=1/3−a     J2
           (H1,L↓,H↓)=(H1,H↓,L↓)=a         J1
           (L1,H↑,H↑)=2a                   J2
           (L1,H↑,H↓)=(L1,H↓,H↑)=1/3−a     J1
```

**Vérifications exactes faites :**
- les 16 degrés de couche ;
- les masses hautes : 2/3 = w₁f₁ et 4/3 = w₂f₂ ;
- les 6 conditions (β) : par exemple L↓ donne a + (1/3 − a) = 1/3, et H↑ donne (1/3 − a) + (1/3 − a) + 2a = 2/3 ;
- un contrôle direct en L↓ : Σ B S = (a − 2/9) + (1/9 − a) = −1/9 = κδ ✓.

On obtient Q = 8 − 8/9 = 64/9, λ = 8/3, et

```
min_B Phi(B,δ_XYY) = c²N²/(2mQ) = c²/8 = 9/512.
```

**Profils non minimaux.** Un tel profil a une valeur |δ_v| ≥ 4/3. Le cas N = 3 est exclu par Σ_H δ = 0, d'où N' ≥ 28/9. IG.7 donne alors Phi ≥ c²N'/24 = 7/384 > 9/512.

**Conclusion conditionnelle.** Si IG est admis, on a C_s ≥ 9/512 pour s≡0 mod 3. L'égalité a lieu **si et seulement si** un profil d'énergie 8/3 possède une graine entière dans la classe s. **Cette graine n'est pas vérifiée ici.** La classe q≡2 s'y ramène par l'échange haut↔bas, qui permute les couches 1 et 2. Le cas est non commensurable (4 ∤ 6) et non binaire, donc hors de CG et BO.

## 5. Bilan et limites

- **Prouvé :**
  - la réduction de l'atteinte à un programme linéaire G-invariant à dim W^G − 1 covariances ;
  - l'atteinte automatique si dim W^G = 1 ;
  - la reformulation (β) en régime à deux valeurs.
- **Vérifié à la main :** un cas avec dim W^G = 3 où l'atteinte a lieu.
- **Non obtenu :** une obstruction pour tous les B. Pour l'obtenir, il faut un profil minimal où F* est atteint à D_AC mais où ψ garde un signe strict sur F*^G. Le certificat attendu est un vecteur dual de Farkas, et non une énumération.
- **Piste de recherche :** forcer certains ν_v par l'absence de cellules J = ⌊Φ_j⌋ autour d'un sommet, quand le nombre de sommets ε=1 disponibles dans les autres modes est trop faible.
- Les deux intercepts de (β) coïncident entre types dans les deux cas calculés. Ce n'est pas démontré en général.
