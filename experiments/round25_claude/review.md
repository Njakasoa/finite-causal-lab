# Théorème SE (égalité scalaire) : minoration universelle de C_s, critère d'égalité et classe infinie résolue

Résumé : j'ai suivi une seule piste. Le théorème obtenu borne C_s inférieurement pour tous les paramètres. Il donne une condition arithmétique nécessaire pour atteindre cette borne, et la constante exacte sur une famille infinie. Pour cette famille, h>0 : elle n'est ni commensurable, ni à m=2, ni dans FX. Aucun outil ni autre fichier n'a été utilisé. Les vérifications sont des calculs à la main.

## 0. Notations

Notations IG (§1–3). En plus, dans une classe s :

```
φ_L = {d*_bas(q)} = {(T−k)a(q)/(Tl)},   φ_H = {d*_haut(q)} = {k a(q)/(Tr)}
Λ_s = c²[ l φ_L(1−φ_L) + r φ_H(1−φ_H) ] / (2m)
```

Ces parties fractionnaires sont constantes dans la classe, car P0·u_v est entier. J'écris φ_H et non β, qui désigne déjà h/m dans IG.

Pour B∈P et δ fixés, une cellule e a pour somme s_e = Σ_{v∈e} δ_v. J'appelle **profil d'arrondi** un profil dont chaque degré de couche k vaut le plancher ou le plafond du degré GH, c'est-à-dire δ_v ∈ {−φ, 1−φ} selon le type.

## 1. Énoncé

**Théorème SE.** Fixer m,T≥2, 0<r<m et une classe s mod P0.

- **(A) Minoration universelle.** C_s ≥ Λ_s.
- **(B) Rigidité.** On a C_s = Λ_s si et seulement s'il existe un profil d'arrondi δ∈D_s et un B∈P tels que s_e=0 sur tout le support de B. Dans ce cas, tout couple optimal de IG.8 est de cette forme.
- **(C) Obstruction arithmétique.** Si h>0 et C_s=Λ_s, alors φ_L=φ_H=:φ et Tφ∈ℤ. De façon équivalente : `Tlr | h·a(q)` et `r | k·a(q)`. Toute classe avec h>0 et φ_L≠φ_H vérifie donc C_s > Λ_s strictement.
- **(D) Suffisance produit.** Supposer φ_L=φ_H=φ∈(0,1) et lφ, rφ, Tφ ∈ ℤ. Alors C_s = Λ_s = c²φ(1−φ)/2, qui est rationnel.
- **(E) Invariance d'échelle.** Le passage (m,r)→(cm,cr), à T fixé, conserve k, p, h/m, c, d*_bas(q), d*_haut(q), donc φ_L, φ_H et Λ_s.

Toute classe vérifiant (C) relève donc de (D) dès que dén(φ) divise c·pgcd(l,r).

## 2. Preuves

**(A).** Tout δ∈D_s provient d'un tenseur central à marges q/q+1, supporté sur les couches k,k+1. Le décompte des incidences hautes force la masse de couche k :

(k+1)n − Tr(q+1) = (m−h)q + r(k+1−T) = a.

On en déduit Σ_mode d^(k) = a = Σ_mode d*, puis Σ_hauts d^(k) = k·a = Σ_hauts d*. Donc Σ_hauts δ = 0 et Σ_bas δ = 0.

Écrire δ_v = j_v − φ avec j_v∈ℤ. L'inégalité

(j−φ)² − (1−2φ)j − φ² = j(j−1) ≥ 0

donne, en sommant avec Σ_bas j = Tlφ_L et Σ_hauts j = Trφ_H :

‖δ‖² ≥ T[lφ_L(1−φ_L) + rφ_H(1−φ_H)].

Il y a égalité si et seulement si tous les j_v sont dans {0,1}. IG.7 donne ensuite Φ ≥ c²‖δ‖²/(2mT), puis IG.8 donne (A).

**(B).** On a L_B ≤ T sur U (IG.4). Si Φ est fini, Cauchy–Schwarz sur l'image donne

δᵀL†δ ≥ ‖δ‖⁴/δᵀLδ ≥ ‖δ‖²/T.

L'égalité impose δᵀLδ = T‖δ‖², soit Σ B_e s_e² = 0. Réciproquement, si s_e=0 sur le support, alors L_Bδ = Tδ − Σ B_e s_e 1_e = Tδ. Donc δ est dans l'image de L_B|U et Φ = c²‖δ‖²/(2mT).

Les minima de IG.8 sont atteints, y compris en des B déconnectés. Ce point est admis d'IG. L'équivalence s'en déduit.

Pour l'appartenance de δ à D_s : ‖δ‖² = 2mTΛ_s/c² ≤ 2mTC/c² ≤ R, car Λ_s ≤ C_s ≤ C par EC.

**(C).** Si h>0, B a une masse m−h>0 sur la couche k et h>0 sur la couche k+1. Il existe donc une cellule de chaque couche dans le support. Pour une cellule de couche j :

s_e = #montants − [(T−j)φ_L + jφ_H].

Les deux crochets doivent être entiers. Leur différence φ_H−φ_L doit l'être aussi, donc φ_L=φ_H, puis Tφ∈ℤ.

On a de plus d*_bas − d*_haut = ha/(Tlr), via l'identité (T−k)r − kl = h.

**(D).** Choisir, dans chaque mode, lφ bas montants et rφ hauts montants. Ce profil δ est dans U, de somme haute nulle. Ce sont des degrés entiers d'arrondi, donc δ∈D_s par CP (voir §4).

Prendre B = (m−h)μ_k + hμ_{k+1}. Ici μ_j est la loi suivante : un j-sous-ensemble uniforme H (modes hauts), un Tφ-sous-ensemble uniforme U (modes montants) indépendant de H, puis un sommet uniforme dans chaque classe (mode, type).

Vérification des degrés :
- couche k, haut : (m−h)·k/(Tr) = u_H ;
- couche k, bas : (m−h)(T−k)/(Tl) = u_L ;
- couche k+1, haut : h(k+1)/(Tr) = 1−u_H ;
- couche k+1, bas : h(T−k−1)/(Tl) = 1−u_L.

Les deux identités de la couche k+1 utilisent Tl = (T−k)m − h. Toute cellule a exactement Tφ montants, donc s_e=0. On conclut par (B).

**(E).** a(q) est multiplié par c, de même que l et r, donc d* est inchangé. p et h/m sont inchangés, donc c aussi.

## 3. Classe infinie explicite (preuve et calcul manuel)

Paramètres de base : m0=2T, r0=2k+1, avec 1≤k≤T−1, pgcd(T,2k+1)=1 et T∤k(k+1). Alors :

- h = T, ce qui n'est pas commensurable ;
- φ_L=φ_H si et seulement si l0r0 | a(q), ce qui donne une seule classe mod l0r0 ;
- sur cette classe, φ = {k(k+1)/T}.

Pour m = 2Tc et r = (2k+1)c, avec dén(φ) | c, on obtient par (D)+(E) :

```
C_s = P²φ(1−φ) / (2T²(P−1)²),   P = (2k+1)(2T−2k−1).
```

Exemple à k=1 : T ∈ {4,5,7,8,10,11,…}. Valeurs vérifiées à la main :

| Paramètres | Classe | φ | C_s |
| --- | --- | --- | --- |
| (m,T,r) = (50,5,15) | q≡6 mod 21 | 2/5 | 1323/250000 |
| (16,4,6) | q≡9 mod 15 | 1/2 | 225/25088 |

Pour (50,5,15), j'ai vérifié d*_bas=2,4 et d*_haut=1,4.

## 4. Recherche de contre-exemples (calculs manuels)

1. **CG (h=0).** La borne Λ redonne exactement f(1−f)/(2T²), avec φ = 1−f. Les cas m3T3r1 → 1/81 et m2T4r1 → 1/128 coïncident avec les valeurs connues.
2. **m2T3r1, q≡0 mod 3.** φ_L=1/3, φ_H=2/3 et Λ = 1/64 < 9/320. L'inégalité stricte prédite par (C) est confirmée.
3. **BO (m=2, T impair).** φ_L+φ_H ≡ 0, et Tφ∈ℤ avec T impair force φ=0. Toute classe obstructive est donc stricte. C'est cohérent avec τ=0 ⇔ θ=0, puisque pgcd((T−1)/2,T)=1. Au point τ=0, la formule BO se réduit à Λ.
4. **FX (r=4, q=7).** φ_L=1/15 ≠ φ_H=1/6, ce qui est cohérent avec « égalité scalaire interdite ».
5. **Conjecture naïve réfutée : « lφ, rφ ∈ ℤ sont nécessaires ».** Base (8,4,3), q≡9 mod 15, φ=1/2, l=5, r=3.
   - Profil y=(2,2,1,1), x=(2,2,3,3).
   - Couche 2 : H uniforme sur {13,14,23,24}, π = a sur H et b hors de H, de somme 2.
   - Couche 1 : matrice de transport hors diagonale, avec π_AA=1/3, π_AB=1/2, π_BA=13/30, π_BB=4/5. Lignes 4/3, 5/3 ; colonnes 6/5, 9/5 ; toutes vérifiées.
   - Les vecteurs de [0,1]^T de somme entière se décomposent sur les κ-sous-ensembles (hypersimplexe).
   - Conclusion : C_s = 225/25088 est atteint sans les hypothèses de (D).
6. **Les conditions de moyenne ne suffisent pas pour les lois à deux cardinalités.** Contre-exemple : T=2, mode 1 = ½HU+½LD, mode 2 = ½HD+½LU. Aucun motif entier n'est compatible. La suffisance générale ne peut donc pas se réduire aux moyennes.

## 5. Statut

| Élément | Statut |
| --- | --- |
| (A), (B), (C), (E) | Preuves analytiques complètes, à partir d'IG.4, IG.7 et IG.8 |
| Réalisabilité de δ dans (D) et dans l'exemple 5 | Admise via CP, tel que résumé dans RESEARCH_QUESTION.md (texte de preuve non lu) |
| §3 et §4 | Calculs manuels, sans certificat machine |
| Hypothèse H‑SE (h>0) : φ_L=φ_H et Tφ∈ℤ suffisent pour l'égalité | Non démontrée. Un seul témoin hors (D), aucun contre-exemple trouvé |

Conséquences structurelles :
- Dans tout le régime d'égalité scalaire, C_s est rationnel. Un exemple irrationnel de constante globale doit donc être cherché parmi les classes strictes de (C), c'est-à-dire h>0 avec φ_L≠φ_H.
- Dans ces classes strictes, la valeur exacte de C_s reste ouverte en général.
- Aucune nouveauté historique n'est revendiquée. L'outil de dualité et le design c‑optimal sont connus (Sagnol).
