# Revue indépendante : supplément v0.1, partie 1 (lignes 1–1540)

Relecteur : sous-agent Claude Opus 5.5, 14 octobre 2026. Ce rapport a été rendu sous forme de texte par le sous-agent, qui n'avait pas le droit d'écrire ; la session principale l'enregistre ici.

Périmètre : `manuscripts/lab_review/supplement_v0_1.tex`, lignes 1–1540 (provenance, §1–§8, annexes A et B), confronté à `main_v0_1.tex`, lu en entier.

Conditions :
- aucun fichier existant modifié ;
- pas de réseau, pas de git ;
- Python 3.14.6, bibliothèque standard uniquement (sympy absent, donc aucun recoupement sympy).

Empreintes SHA-256 :
- supplement_v0_1.tex : a38254905aadedb619d431682da88479e91ea5f502f9ea30e0c8bc9bc3790ef3
- main_v0_1.tex : fcd3c005a18193620832573316c824b321d0e5d54a11cf0a1a23738f16b12f35

Niveaux de validation :
- [X] vérification exacte (rationnels ou Q(θ)) ;
- [A] relecture analytique ;
- [N] sonde numérique flottante, qui n'est pas une preuve.

Scripts : `degree_six_check.py`, `gh_data_check.py`, `pb_numeric_probe.py` et leurs `.out`, dans ce dossier.

## 0. Verdict

Le résultat de degré six paraît correct. Toutes les données exactes ont été recalculées indépendamment, à partir des seules formules imprimées, et concordent.

Aucune erreur de signe, de constante ou de quantificateur n'invalide le Théorème 1.1. Le seul point « Majeur » est une lacune de rédaction de la Prop. PB (M1), étape porteuse du résultat.

> Note de la session principale : l'audit Lean (`../lean/REPORT.md`) indique que PB global est formalisé et compilé dans G044 (`global_pb_formalized: true`, `PhysicalGlobalPB.lean`). M1 est donc une lacune d'exposition du texte, non une lacune de validation.

## 1. Recalculs exacts

### 1.1 Polynôme f et racine θ [X]
- f a un contenu de 1 et est sans facteur carré.
- f a 2 racines réelles, dont exactement une dans I (suite de Sturm).
- Test de Rabin mod 53, conforme à la l. 596 : coefficient dominant ≡ 15 ; pgcd(f̄, X^{53²}−X) = pgcd(f̄, X^{53³}−X) = 1 ; X^{53⁶} ≡ X.
- Le test réussit aussi mod 73, 79, 97 et 103. Donc [Q(θ):Q] = 6.
- θ = 0,0265161750574058…

### 1.2 Pencil [X]
- zu = xw exactement ; 0<z,u,w<x<1/2.
- det P(θ) ≈ 251,41 > 0 ; τ ≈ 0,328870 ∈ (0, 2/5) ; α ≈ 0,123614.
- D(X) et N(X) sont identiques à l'annexe A, et E = N(θ)/D(θ).

### 1.3 Degré de E* [X]
- 1, E, …, E⁵ sont de rang 6.
- Le noyau de (1, …, E⁶) est identique au P_E imprimé ; P_E(E) = 0 exactement, et P_E est irréductible mod 53.
- Une seule racine dans (3,4] et dans l'intervalle de l'annexe.
- E* = 3,008137596435651957476340360…
- C = 0,0116185734420436767843…
- Γ = c²/(2m) = 2025/524288.

### 1.4 Couplage étiqueté sur 48 sommets [X]
- 14 masses d'orbite > 0 ; 2880 cellules permises et 28 orbites ; le support compte 2136 cellules.
- Les 96 marges sont exactes, les 48 équations L_{B*}p = δ sont exactes, et δ·p = E.
- Le support est connexe et p est centré dans chaque mode.
- Certificat dual résolu indépendamment (nullité 6, jauges uniquement) : les 14 écarts hors support sont strictement positifs. Chacun vaut exactement 2 fois l'écart imprimé (l. 563–574), un facteur commun sans effet.
- La logique de la Prop. 3.1 est correcte.

### 1.5 Données GH (16,3,10), classe 7 mod 45 [X]

Paramètres :
- p = 5/8, k = 1, β = 7/8, g = 45/64, V = 2, c = 45/128, g²/(2V) = 2025/16384 ;
- k(q) = 1 si et seulement si q ≥ 6 ; a = 2q−10 et b = 14q+20 ;
- degrés limites (2/9, 7/9, 1/15, 14/15).

Classe :
- (f_L, f_H) = (4/9, 2/15) si et seulement si q ≡ 7 mod 45 ;
- N₀ = 356/45 ;
- le critère d'atteinte échoue sur toute la classe (vérifié jusqu'à 10⁵) ; il n'est vrai que pour q ≡ 5 (45).

Graine et incréments :
- graine q = 97 construite explicitement (2mT = 96) ;
- 7 mod 45 contient 60 sous-classes mod 2700 ;
- 2700 est le plus petit P tel que P·B₀ soit entier.

Lemme 2.1, Prop. 2.4 et constantes :
- q(t_q − 1) → 45/128 et q(λ_q − μ_q) → 2025/16384, cohérent avec le Thm 6.1 de l'article ;
- la construction de la Prop. 2.4 a été exécutée pour q = 7200, 7201, 7207, 7252, 9999 et 123457 ;
- Φ_article = Γ·F_supplément.

### 1.6 Sonde de la Prop. PB [N, pas une preuve]

| Profil | Énergie |
|---|---|
| canonique (1,1,2) | 3,0081376 (= E*) |
| (0,2,2) | 3,0083179 |
| (0,1,3) | 3,0553252 |
| (0,0,4) | 3,4205880 |
| canonique avec un bloc déséquilibré | 3,9748861 |

Les quatre premiers profils ont la même norme N₀. L'écart avec (0,2,2) n'est que d'environ 1,8·10⁻⁴ : l'argument PB porte vraiment le résultat, comme le dit l'article (« Optimality does not follow from N₀ alone »).

## 2. Constats

### Majeur

**M1. La preuve de la Prop. PB (l. 465–485) est trop condensée pour être vérifiée.** Aucune erreur n'a été trouvée, mais trois points manquent.
- (a) Domaine de x dans Ψ. La convexité conjointe en (β, n) exige que x parcoure un domaine indépendant de n. La preuve tient avec x sans contrainte, grâce à la décomposition bloc-diagonale entre potentiels centrés et constantes de mode. Cette justification doit être écrite.
- (b) Retour après dilatation. La phrase « multiples of s » et la préservation de la réalisabilité entière ne sont pas démontrées. De plus, s désigne aussi la classe de résidus.
- (c) Invariance par permutation des modes. Elle reste implicite et doit être énoncée.

À faire : écrire la preuve complète, ou renvoyer explicitement aux jalons Lean G003/G028.

### Mineur

- **m1.** E* n'est pas défini dans `thm:instance` (main l. 903). Il faut écrire E* = (2m/c²)C_s = min δᵀ(L_B|_U)^†δ.
- **m2.** P₀ = 2700 est qualifié de « the sufficient period » (l. 384), alors que le P de l'article est la période construite par Lean. Il faut distinguer les deux.
- **m3.** L'article demande une « actual seed », la Prop. 8.6 un simple entier. Les deux sont équivalents, mais il faut harmoniser.
- **m4.** Preuve du Thm 5.1 (l. 629) : il faut extraire une sous-suite à permutation fixe.
- **m5.** Deux renvois de l'article vers le supplément restent introuvables :
  - « symmetric block representation » (main l. 646) n'existe nulle part dans le supplément ;
  - « zero-weight histories » (main l. 268) n'est traité que pour les tables (l. 1356).
- **m6.** Les renvois « Appendix M/N » sont écrits en dur ; ils sont corrects aujourd'hui mais fragiles.
- **m7.** Le réseau (1/90)ℤ est justifié par « lcm(18,30) », alors que (1/45)ℤ est le réseau naturel.
- **m8.** L'ordre des indicateurs s'inverse entre les orbites C₁ et C₂ ; la convention est cohérente mais source d'erreur.
- **m9.** Prop. 1.2 (l. 132) : « term of order η^k, k<3 » est imprécis ; le gain est d'ordre η¹.
- **m10.** Nombreux conflits de notation.
  - Supplément : s (classe et succès s_q dans le même énoncé, l. 1392–1398), c, K, b, M, N, D, P, τ, t, r, q₀.
  - Article : k désigne à la fois la couche, un nombre de variables et un budget ; ℓ = m−r entre en conflit avec ℓ = min(m,N) ; λ entre en conflit avec λ_q.
- **m11.** Les compteurs Lean sont cohérents : 196 + 23 = 219 identifiants, 487 + 2 = 489 modules, et les chemins de l'annexe B existent.

### Typo et présentation
- **t1.** l. 625 : ε_D est renvoyé au Thm 5.2, qui définit ε_N.
- **t2.** l. 489 : écrire plutôt 2q−10 ≡ 4 (9) et q−5 ≡ 2 (15).
- **t3.** l. 1511 : écrire la borne 3008137596435651958/10¹⁸.
- **t4.** a_j (l. 169) et « A_e ≥ a » (l. 744) réutilisent a.
- **t5.** l. 1455 : `q\_n$\to$$\infty$` donne un rendu mixte.
- **t6.** l. 203 : 1/32 est correct mais lâche (on a 1/26).
- **t7.** Six entrées de la bibliographie ne sont pas citées dans le supplément.

## 3. Toute la classe 7 mod 45, ou par classes de P ?

Il n'y a pas de surinterprétation. La conclusion s'obtient de deux façons indépendantes :
- voie analytique : les 60 sous-classes mod 2700, puis PB et la Prop. 3.1 ;
- voie Lean (Prop. 8.6) : les classes mod ppcm(45, P).

L'article ne prétend ni que 45 soit une période suffisante ailleurs, ni que 45 divise P. Seules réserves : m2 et m3.

## 4. Non vérifié
- Compilation Lean (traitée par l'audit Lean séparé).
- Textes primaires.
- Partie catalogue (l. ≥ 1539).
- Preuve complète de la Prop. PB (sonde [N] seulement).
