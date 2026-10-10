# Minimum IG aux profils de norme N0 — attaque T=3

**Bilan.** La question globale n'est **pas tranchée** en général pour T=3. J'obtiens quatre choses :

- une identité exacte sur la norme des profils ;
- une borne inférieure universelle, plus forte que IG.7 ;
- un critère d'exclusion de tous les profils N>N0 ;
- l'application de ce critère à de nombreuses classes à T=3.

J'ai aussi trouvé une classe résolue par égalité exacte, et une classe où le critère échoue.

Statuts : **[P]** preuve analytique manuelle, non relue indépendamment. **[C]** calcul manuel, non certifié. Aucun outil, aucun fichier, aucun audit de nouveauté. Le registre et STATE.md ne sont pas mis à jour, conformément à la consigne.

## Notations

- E(B,δ)=δᵗ(L_B|U)^†δ, de sorte que Φ=c²E/(2m). On pose F(δ)=min_{B∈P} E(B,δ).
- On suppose h>0. Le cas h=0 relève de CG.
- f_L et f_H sont les parties fractionnaires de d*_bas et d*_haut. On écrit δ_v=j_v−f_v avec j_v entier.
- σ_t est la somme haute de δ dans le mode t. CP impose Σ_t σ_t=0.

## 1. Identité de norme [P], tout T

On a (j−f)² = j(1−2f) + f² + j(j−1).

Or Σ_haut j = T·r·f_H et Σ_bas j = T·l·f_L sont fixés par CP. Donc, pour tout profil :

  ‖δ‖² = N0 + 2·Σ_v C(j_v,2), avec N0 = T[l·f_L(1−f_L) + r·f_H(1−f_H)].

Conséquences :

- Les profils de norme N0 sont **exactement** les arrondis voisins (j_v∈{0,1}).
- Toutes les normes sont dans N0+2ℕ.
- Les arrondis voisins existent : il faut Y_t∈[max(0,s−l), min(r,s)] et ΣY_t = T·r·f_H, où s = l·f_L + r·f_H ∈ ℤ. Leur réalisabilité pour q grand repose sur CP.

## 2. Borne des résidus de cellules [P], tout T

Posons φ_j = frac(j·f_H + (T−j)·f_L) et κ' = (m−h)·φ_k(1−φ_k) + h·φ_{k+1}(1−φ_{k+1}).

Ingrédients :

- Pour une cellule e de couche j, δ(e) ∈ −φ_j + ℤ, et ce **quel que soit le profil**.
- Sur chaque couche, la moyenne pondérée par B de δ(e) vaut (u_H−u_L)·Σ_t σ_t = 0.
- Une variable à valeurs dans −φ+ℤ et de moyenne nulle a un second moment ≥ φ(1−φ).

On en déduit δᵗL_Bδ = T‖δ‖² − Σ_e B_e δ(e)² ≤ TN − κ'. Par Cauchy–Schwarz, pour **tout** B∈P :

  **E(B,δ) ≥ R(N) := N²/(TN−κ')**, avec N=‖δ‖².

Propriétés :

- R est croissante dès que TN ≥ 2κ'.
- **Cas d'égalité :** δ est vecteur propre de L_B, et le support de B n'utilise que les résidus −φ_j et 1−φ_j.
- **Lien avec EF :** κ'>0 équivaut à l'exclusion de f_L=f_H=f avec Tf entier. On retrouve donc la nécessité dans EF, avec un écart quantitatif : C_s ≥ c²N0²/(2m(TN0−κ')).
- Je ne sais pas si cette borne coïncide avec la borne AC : AC n'est pas définie dans les documents.

## 3. Critère d'exclusion [P]

Supposons qu'il existe un profil minimal δ0 et un B∈P tels que E(B,δ0) < R(N0+2), avec T(N0+2) ≥ 2κ'.

Alors, dans la classe s :

- tout profil de C_s est de norme N0 ;
- par IG §8, pour q assez grand, **tout minimiseur entier** a ses degrés de couche dans {⌊d*⌋, ⌈d*⌉}.

## 4. Spectre de B0 sur l'espace des profils [P]

Je l'ai recalculé à la main ; il coïncide probablement avec celui de UR. On décompose δ = δ_σ (constant par bloc mode/type) + ε (somme nulle par bloc). Les valeurs propres de L_{B0} sont :

- T−1 sur ε ;
- λ⊥ = T(T−2)/(T−1) + β(1−β)/((T−1)g) sur δ_σ, lorsque Σσ=0 ;
- V/g = 1/c sur la direction Σσ≠0, qui est exclue par CP.

D'où E(B0,δ0) = ‖ε‖²/(T−1) + ‖δ_σ‖²/λ⊥.

**Spécifique à T=3 [P] :**

- B0 est l'**unique** point de P invariant par les permutations internes aux blocs. En effet, les masses des motifs J de taille 1 ou 2 sont alors forcées.
- λ⊥ < 2.

Conséquences, par convexité jointe de Φ et moyennisation sur le stabilisateur de δ :

- F(δ) ≥ ‖δ_σ‖²/λ⊥ pour tout profil δ.
- Si δ est constant par bloc, F(δ) = ‖δ‖²/λ⊥ exactement, ce qui est rationnel.
- **Aucun profil constant par bloc de norme >N0 n'est optimal**, car (N0+2)/λ⊥ > N0/λ⊥ ≥ E(B0,δ0).

## 5. Classes décidées à T=3 [C]

Dans chaque classe ci-dessous, le meilleur arrondi voisin donne E(B0,δ0) < R(N0+2), donc le critère du §3 s'applique.

| Cas | Classes couvertes | E(B0) contre R(N0+2) |
|---|---|---|
| m4 r1, r3 | toutes, hors classe exacte | 1 < 24/17 |
| m4 r2 | toutes | 7/5 < 98/59 |
| m5 r1, r4 | toutes | 3/2 < 50/29 |
| m5 r2, r3 | 4 types de classes | marge minimale 107/58 < 1250/643 |
| m6 r1 | toutes | 9/5 < 196/99 |
| m6 r3 | toutes | 2 < 54/25 |
| m7 r1 | toutes | 2 < 27/13 |
| m7 r2 | toutes | 9/5 < 2 |
| m7 r3 | q mod 18 ∉ {0, 5, 7, 12} | marge minimale 2,154 < 784/361 ≈ 2,172 |

Les cas m6 r5 et m7 r4–r6 n'ont pas été calculés. La symétrie haut/bas est plausible, mais je ne l'ai pas démontrée.

**m7 r3, q≡0 ou 12 mod 18 (f_L=1/2, f_H=1/3) : égalité exacte [P+C].**

- Le profil minimal symétrique vaut, par mode, (2/3, −1/3, −1/3 | ½, ½, −½, −½), avec N0=5 et κ'=25/18.
- Un B explicite, invariant par le stabilisateur, utilise des classes de cellules pondérées. Couche 1 : 8/3, 2/3, 1, 2/3. Couche 2 : 1, 2/3, 1/3, 0.
- Ce B rend δ0 vecteur propre, de valeur propre 49/18, avec tous les résidus optimaux.
- On obtient E = 90/49 = R(N0), la borne universelle elle-même.
- Ainsi **C_s = 14580/7⁷**, qui est rationnel, et tous les profils optimaux sont minimaux.

## 6. Ce qui manque

- **Le cas général reste ouvert.** Pour m grand, E(B0,δ0) ≈ N0/2 alors que R(N0+2) ≈ (N0+2)/3. Le critère via B0 échoue donc nécessairement. Il manque un contrôle de l'adaptation de B à la partie ε des profils minimaux, c'est-à-dire un analogue général de la construction du §5.
- **Plus petit cas non décidé trouvé :** m7 r3, q≡5 ou 7 mod 18 (f_L=2/3, f_H=4/9).
  - Le meilleur profil minimal satisfait R(N0) ≈ 1,796 ≤ F ≤ E(B0) ≈ 2,487.
  - Les profils non minimaux satisfont F ≥ 961/391 ≈ 2,458.
  - Il faut soit un B adapté avec E < 2,458, soit un contre-exemple. Ce dernier est peu probable vu la marge, mais n'est pas exclu.
- **Réduction de norme :** aucune opération conservant les marges n'a été trouvée. Les moyennes de permutations ne restent dans le réseau que si les parités de j se correspondent bloc à bloc, ce qui échoue sur les échanges élémentaires.
- **Rationalité globale à T=3 :** elle est établie seulement là où l'égalité R(N0) est atteinte. Elle n'est pas décidée ailleurs.
- **Relecture et certification :** la relecture indépendante et la certification exacte des tables restent à faire, en particulier la vérification par la machine des valeurs du §5 et du témoin de m7 r3.
