# Vérification numérique indépendante — `manuscripts/lab_review/main_v0_1.tex`

Date : 14 octobre 2026. Python 3.14.6, bibliothèque standard uniquement. Au plus 2 processus, chacun sous `timeout 600`. Aucun code des auteurs n'a été réutilisé.

Ce rapport a été rendu sous forme de texte par le sous-agent, qui n'avait pas le droit d'écrire. La session principale l'enregistre ici. Les scripts, les fichiers `out_*`/`log_*` et les `SHA256SUMS_*.txt` sont dans ce dossier.

**Statut épistémique.**
- Les vérifications marquées *exactes* utilisent `Fraction` ou des entiers.
- Tout le reste est un contrôle numérique flottant : ce sont des indices, pas des preuves.
- Une recherche bornée ne prouve aucune impossibilité générale, et un nombre fini d'instances n'établit aucun quantificateur universel.

## Méthodes communes

- **Norme ‖A‖_T** (`common.py`).
  - Borne inférieure : ascension alternée par blocs. La mise à jour d'un bloc est en forme close, x_t ∝ g^{1/(T−1)} normalisé en ℓ_T, avec 6 départs.
  - Borne supérieure (certificat AM-GM) : ‖A‖_T ≤ (1/T)Σ_t max_j F_{t,j}(y)/y_t(j)^{T−1}, valable pour tout y>0. On pose θ_{c,t} = Π_u y_u(c_u)/y_t(c_t)^T, de sorte que Π_t θ_{c,t} = 1 ; l'AM-GM pondérée donne alors la borne.
- **Calcul de M** : énumération exhaustive des multi-ensembles de n mots.
  - Brisure de symétrie : le mot 0…0 est présent.
  - Élagage par des bornes de boîtes A(S)/Π|S_t|^{1/T}.
  - On en tire un encadrement M ∈ [min lo, min hi], de largeur typique 1e-9 à 1e-8.
- **λ_q** : bissection sur le numérateur de la dérivée, en flottants ou en Decimal à 80 chiffres.
- **Optimisation C1** (`lp_bca.py`) : chaque bloc donne un programme linéaire, résolu par un simplexe écrit à la main. Les erreurs obtenues sont des majorants de l'optimum.
- **Lois de transcription** (`causal.py`) : récursion exacte en `Fraction`.

## Tableau des vérifications

| # | Affirmation | Méthode | Résultat | Verdict |
|---|---|---|---|---|
| 1 | M=q si m∣n ; M≥λ_q ; M=λ_q ⇔ Tr∣ka et T(m−r)∣(T−k)a | Énumération certifiée (flottant), 86 cas | 33/33 cas divisibles : M=q. 43/43 cas 0<r<m : M≥λ, critère en accord (19 égalités, 24 strictes, 0 ambigu). Écart strict minimal 9,1e-5 ; largeur des encadrements ≤ 6e-8 | CONFIRMÉ (cas finis) |
| 2a | σ*=1/(4cos²(π/(L+2))) | Encadrements de la vérif. 1 | 12 cas (10 avec T=2, 2 avec T=3), accord à 1e-8 ; aucun cas T=4 (expiré) | CONFIRMÉ (couverture limitée) |
| 2b | m_min=⌈((T−1)n+⌈n/K⌉)/T⌉ | m minimal par force brute, 15 tolérances | 195 tests, tous en accord | CONFIRMÉ (petits cas) |
| 3 | Statique : ⌈n/m⌉^{-T} | Argument min ≤ moyenne géométrique puis AM-GM, construction exacte, recherche aléatoire | Jamais dépassé, atteint par la construction | CONFIRMÉ |
| 4 | m=1 : ½−(1−2^{-1/T})^T, √2−1 ; C2 = 3/4 | Recherche aléatoire, grille, crête Π(1−p)=½, T=2…6 | Jamais battu ; M(2,1,2)=2 | CONFIRMÉ |
| 5 | (9−√17)/32 ; q^{-3}, q^{-4} | Vérif. 1 | 0,152402949199 ∈ [0,1524029484 ; 0,1524029492] ; M=q pour T=3 (n≤16) et T=4 (n≤10) | CONFIRMÉ |
| 6 | (13√13−41)/18 ≈ 0,3262315 | LP-BCA | Meilleur trouvé 0,3262386, par au-dessus. Égal exactement à la formule m+1 en (2,3). Mémoire fixe : 0,3274800 | CONFIRMÉ (numérique) |
| 7 | Théorème m+1 ; strict ⇔ m≥2 et T≥3 | (oms) résolu par bissection ; LP-BCA dynamique et fixe | (1,2), (1,3), (2,2), (3,2) : écart < 3e-9, fixe = dynamique. (2,3), (2,4), (3,3) : dynamique strictement sous le fixe | CONFIRMÉ (indices) |
| 8 | Développement de λ_q ; q(z−1)→g/V | Decimal 80 chiffres, 12 triplets, q jusqu'à 10^6 | q²·reste se stabilise ; q(z−1)−c = O(1/q) ; V>0 | CONFIRMÉ (sur λ_q) |
| 9 | q^4(1−σλ^T)→TC, q^{T+4}(λ^{-T}−σ)→TC | Développement + test synthétique | Convergence à l'ordre 1/q | CONFIRMÉ |
| 10 | Conditionnement | 157 190 tests exacts + recherche adverse | 0 violation, borne atteinte | CONFIRMÉ |
| 11 | α+Tβ ; 4ᵉ exemple | 1600 tests exacts ; les 2187 politiques déterministes | 0 violation. α=1/1000, β=1/5000, somme 1/625 ; TV réelle max ≈ 3,9e-4 | CONFIRMÉ (exact) |
| 12 | Quatre applications | Fractions + encadrements | (a) TV=3/4 exactement (masse ponctuelle, politique déterministe), ≤3/4 sinon. (b) témoin de norme λ_4. (c) M(11,2,3)=5,5256191 > λ_5=5,5254213. (d) arithmétique exacte | (a–c) CONFIRMÉ ; (d) arithmétique seulement |
| 13 | C_stat ; A ≤ C_dyn ≤ 2A/(e log 2) | Interprétation : N+1 émissions, C=1/max min μ | C_stat = formule (9/9) ; bornes vérifiées (9/9) | CONFIRMÉ (indices, selon l'interprétation) |

## Réserves

- **Vérif. 5** : les tenseurs optimaux à T=3, n impair, ont bien des coins nuls après renommage. Le reste de l'énoncé n'a pas été testé.
- **Vérif. 12d** : la minimalité de m=10 n'a pas été testée directement (taille trop grande).
- **Méthodes en échec, conservées** : l'optimiseur Adam (`hmm_opt.py`, sous-convergé) et le premier passage max-min de la vérif. 13 (`log_c1_capacity.txt`).
- **Hypothèse personnelle** : la forme close du fixe, (2/(m+1))(½−(1−2^{-1/T})^T), est une conjecture du relecteur, non une affirmation de l'article.
- **Expirations, non relancées** : (5,2,9) ; (6,2,8), (7,2,8), (5,3,6), (6,3,7), (4,4,5).

## Conclusion

Aucune affirmation testée n'a été contredite, et aucun contre-exemple n'a été trouvé.

## Reproduction

Depuis ce dossier :
- `python3 check01_bruteforce_M.py A` (puis B à F), puis `summarize_check01.py` ;
- `check02_03_static_path.py` ;
- `check04_06_07_13_c1.py`, avec l'argument `bit`, `c1n3` ou `mplus1` ;
- `check04b_bit_ridge.py`, `check05_two_state.py`, `check07b_long.py`, `check08_09_asymptotics.py` ;
- `check10_conditioning.py`, `check11_stability.py`, `check12_applications.py`, `check13_capacity.py`.

Les graines sont fixées.
