# Arbitrage indépendant — supplément v0.1, partie 2 (lignes 1540–4800)

Relecteur : sous-agent Claude Opus 5.5, 14 octobre 2026. Ce rapport a été rendu sous forme de texte par le sous-agent, qui n'avait pas le droit d'écrire ; la session principale l'enregistre ici.

Aucun fichier préexistant n'a été modifié. Scripts et sorties sont dans ce dossier ; les empreintes sont dans `SHA256SUMS_part2.txt`. Pas de réseau ni de git ; Python standard seulement ; au plus 2 processus, chacun sous `timeout 600`.

**Sources (SHA-256) :**

| Fichier | SHA-256 |
|---|---|
| `supplement_v0_1.tex` | a38254905aadedb619d431682da88479e91ea5f502f9ea30e0c8bc9bc3790ef3 |
| `main_v0_1.tex` (lu en entier) | fcd3c005a18193620832573316c824b321d0e5d54a11cf0a1a23738f16b12f35 |
| `catalogue_english.json` | f68b4769cc781d750fc5453b4727427cc54e16268e021f6dd4522473def80560 |
| `reports/claims.json` | bfe7a3680e813ae1477dd32b78c9002c7c165782fc2753cc1f1a73d1ccf5471d |

Notes auxiliaires lues : `proofs/full_three_round_degree.md` (FD, en entier), `proofs/sparse_memory_threshold.md` §3–4, `proofs/integer_gap_variational_counterexamples.md` §4–5.

## 0. Verdicts

- **Annexe M (borne ≤ 32, thm:32) : convaincante.** Lacunes mineures de rédaction.
- **Annexe N (T=3, degré ≤ 6, thm:t3-degree) : lacunes réparables, pas de lacune grave.** La combinatoire est reproduite exactement, mais l'exposition n'est pas autonome (Majeur, rédaction).
- **Catalogue :** fidèle au JSON pour 262/262 entrées ; statuts conformes au registre sauf FCL-062 ; 28 contrôles concordants.

## 1. Annexe M (l. 4240–4457)

### 1.1 Quotient à cinq contrastes (l. 4256–4285)

- **g ≤ 2 groupes de modes.** Cela vient de PB (FCL-140, compilé dans Lean) : dans chaque mode, le nombre de hauts marqués vaut ⌊r f_H⌋ ou ⌈r f_H⌉.
- **Restriction aux objets invariants.** Elle est justifiée par une moyenne sur le stabilisateur : le dual est concave et invariant, et u ↦ uᵀL_Bu est linéaire en B.
- L'annexe n'explicite pas ces deux points ; elle dit seulement « PB and UD reductions » (l. 4257).
- **Vecteur propre z_type.** L_B z_type = λ z_type avec λ = T − h(m−h)/(Tr(m−r)). Vérifié en arithmétique exacte pour 1932 triplets (m ≤ 24, T ≤ 8), sans échec.
- **δ·z_type = 0** découle du centrage par mode. Sa suppression conserve le maximum du dual.
- d = v − g − 1 ≤ 5. Correct.

### 1.2 Normalisation (l. 4287–4329)

- Le minimax découle de Sion.
- La coercivité suppose une référence B₀ invariante connexe ; c'est vrai hors du cas T=2, r=m/2. Il faut citer la source (G039 ou FCL-075).
- Le passage de cinq à quatre variables est la normalisation bᵀz = 1.

### 1.3 Degré du minimum (l. 4331–4397)

1. **Conditions génériques**, toutes ouvertes de Zariski non vides : pas de zéro commun pour a > k ; KKT zéro-dimensionnel et réduit à 2^a·C(k,a) points (Nie–Ranestad, Thm 2.2) ; LICQ. Correct, mais il faut les énumérer (l. 4336–4340).
2. **Convergence.** F_ε ≥ (1−ε)F − εC, donc min F_ε → min F.
3. **Spécialisation non nulle : rigoureuse.** En chassant les dénominateurs puis en divisant par ε^j, on obtient P ∈ ℚ[ε][Y] avec P(·,0) ≢ 0, d'où P(min F, 0) = 0. La borne de degré survit donc à la limite. Seule réserve : « after excluding finitely many bad specializations » (l. 4377–4379) demande une ligne de justification.
4. **Comptage.** Pour k = 4 : 1, 8, 24, 32, 16, donc D_k ≤ 32.

### 1.4 Corps commun (l. 4399–4446)

- Un élément primitif rationnel existe, d'où [K₀:ℚ] ≤ 32. Le résultat est existentiel, ce que l'annexe dit.
- Les sommets du polytope optimal sont dans K₀.
- Les cas b = 0 et d = 0, et l'exception T=2, r=m−r, sont corrects.

## 2. Annexe N (l. 4460–4772)

- **Branches.** Exhaustives. Les trois branches faciles reposent sur des notes externes A/X : GM-ext (FCL-133), CG (FCL-076/079), RP et EP (FCL-139/145).
- **Témoin IT.** `it_witness.py` (r = 1…5, exact) vérifie : marges unitaires, L_Bδ = 3δ, E = 2r/3 et C = 1/81.
- **Circuits.** `fd_circuits.py`, à partir des seules données de l'annexe, retrouve tout ce qui est annoncé :
  - rang 6 et 115 circuits (12 + 8 + 11 + 24 + 60) ;
  - 60 formes sur 60 proportionnelles à D·Φ ;
  - 10 motifs sur 16 avec D ≠ 0 ;
  - seuls 1000 et 1110 sont exposables ; on en déduit x ≥ max(z,u).
- **Pinceau.** Le degré est ≤ 2s−2 ≤ 6 et [ℚ(θ*):ℚ(E)] ≤ 2.
- **Témoin joint.** Il manque l'étape p* ∈ q(θ*)+H. On l'obtient par convexité de R et unicité du minimiseur.
- **Ce qui manque pour que l'annexe soit autonome** (comparaison avec FD) :
  - (a) la dérivation des 14 colonnes, des coordonnées A/S et des coûts ;
  - (b) la source des signes x,z,u,w ≥ 0 (MC) ;
  - (c) les catégories absentes (RC.2 = FCL-170) ;
  - (d) la substitution de couche 2 ;
  - (e) l'étape p* ∈ q(θ*)+H.

## 3. Catalogue et contrôles

- `parse_catalogue.py` : 262 entrées sur 262 ; 19 écarts, tous d'encodage ; sections conformes aux 10 familles.
- `status_crosscheck.py` : une seule incohérence réelle (FCL-062).
- Échantillon de plus de 90 entrées, couvrant les 10 familles.

| Affirmation | Méthode | Résultat |
|---|---|---|
| (9−√17)/32 = s(3,2,4) | force brute flottante | 0,152402949200 |
| FCL-068, n = 5 et 7 | force brute | écart < 1e−13 |
| σ_L (FCL-053/054) | 8 cas | écart < 3e−13 |
| Critère GH | 18 cas, dont M(9,2,3) = λ₄ et M(11,2,3) > λ₅ | concordant |
| Minimiseurs FCL-055/059 (n = 5, 7, 9, 11) | force brute | reproduits |
| FCL-076, constantes 9/320 et 1/128 | précision 50 chiffres | concordant |
| (13√13−41)/18 = formule m+1 (m=2, T=3) | exact dans ℚ(√13) | identique |
| C1 : dynamique contre statique (n=3, T=3) | recherche flottante | 0,32640 contre 0,32753 |
| Capacité (23 cas) | calendriers déterministes exacts | C_det/A ≤ 1,06100 < 2/(e ln 2) ; C_stat concordant |
| C = c²E/(2m) | exact | 10/10 ; facteur D6 2025/524288 exact |
| Quartique de FCL-120 | précision 40 chiffres | résidu −1,7e−7 pour des termes de 1,5e10 |

Le premier essai C1, trop court (`c1_a.out`), est conservé comme échec de recherche.

## 4. Constats

### Majeur

1. **Annexe N non autonome pour un théorème vedette [A] sans Lean** (l. 4460–4772 ; main l. 956–978). Il manque les points (a)–(e) du §2. Il faut intégrer FD §2, §4, §5 et §7, et citer les dépendances par identifiant FCL :

   | Sigle | Identifiant |
   |---|---|
   | PB | FCL-140 |
   | GM-ext | FCL-133 |
   | RP | FCL-139 |
   | CS | FCL-147 |
   | RC | FCL-169/170 |
   | CM | FCL-161/162 |
   | FD | FCL-177/178 |
   | AW | FCL-179 |
   | corollaire | FCL-180 |

### Mineur

1. **Annexe M** : conditions génériques et spécialisation à énumérer et à justifier (l. 4336–4340, 4373–4379).
2. **Annexe M, dépendances implicites** : g ≤ 2 vient de PB ; la coercivité suppose une référence connexe ; CS n'est que A/X.
3. **Portée de thm:32 et thm:t3-degree par rapport à C_s de thm:global-classes.** Il faut une phrase de raccord : chaque classe de période P est une classe CP admissible au sens de PB. Sinon, restreindre explicitement.
4. **Annexe N** : signes non sourcés (l. 4544–4545).
5. **Annexe N** : catégories absentes et étape p* ∈ q(θ*)+H (l. 4700–4709).
6. **FCL-062** (l. 2248). Le catalogue dit « superseded », mais `claims.json` dit toujours « PARTIELLE ». Mettre le registre à jour, ou citer le théorème G041.
7. **FCL-077** (l. 2350). « True constant 27/320 » est la limite d'une famille non minimisante. Dans la classe m=4, T=3, r=2, q ≡ 1 (mod 3), on a C_s = 0. La formulation est trompeuse.
8. **Main l. 491–493.** La formule des chemins est FCL-053, prouvée via Zhang–Li–Guo Thm 2, et non FCL-054. Il faut citer zhang dans prop:static.
9. **Note de lecture** (l. 1539–1546). FCL-055 réfute aussi une conjecture, et FCL-036 (autre classe de ressources) n'est pas listée.
10. **FCL-233** (l. 3842–3846). Il faut préciser le quantificateur de la borne conditionnelle de degré 12. Même remarque pour FCL-242 et FCL-254.
11. **Lisibilité.** Formules en ASCII, 74 occurrences de `\textasciicircum{}`, et `\textasciitilde{}` utilisé pour l'équivalence asymptotique (l. 1806, 1826).

### Typo

1. Collisions de notation : β (l. 4262 contre 4426) ; λ (l. 4266) contre λ_q ; ρ (l. 4309 contre 4559) ; β contre [α,β] (l. 4607, 4660).
2. Main l. 317–318 : « not attained for every T » → « for any T ».
3. Main l. 971–972 : « one rational parameter of rank at most four » → « a one-parameter pencil whose direction has rank ≤ 4 ».
4. Commentaire résiduel « Proposed insert » (l. 4235).

## 5. Incident

Deux sorties temporaires des scripts du relecteur ont d'abord été écrites à la racine du dépôt. Elles ont été supprimées aussitôt, et un `SHA256SUMS.txt` créé par erreur a été déplacé hors du dépôt. Aucun fichier préexistant n'a été touché ; la session principale l'a confirmé (`git status` : 7 fichiers suivis modifiés, inchangés depuis le début de la session).
