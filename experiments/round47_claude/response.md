Je n'ai pas pu calculer les signes. Les sorties d'exécution de cette session sont corrompues : `print(5714-4773)` a affiché `6` au lieu de `941`, et `V0` du profil a pris trois valeurs différentes, toutes fausses. Je n'en tire donc aucun résultat numérique. Ce qui suit est analytique et calculé à la main ; la note complète est dans `experiments/round47_claude/NOTE_round47_claude.md`.

## 1. PD 5×5 : noyau identifié (preuve analytique)

J'écris M = L − κ1 v0v0ᵀ − κ2 w0w0ᵀ, avec κ1 = 2/(l+r) et κ2 = 2(l+r)/9. L = t1·L_dur + t2·L_doux est la somme des carrés de différences de valeurs ; le tableau terme par terme est dans la note.

**Lemme A.** En bas/s+, si α, αS, ρS > 0 et si toutes les masses sont ≥ 0, alors L ≻ 0 pour tout (θ, η).
- La masse d110 = 2α force x = 0 et y+z = 0.
- d101 force w = 0, et dr01 force u = y.
- Si dr10 > 0, alors v = 0.
- Si dr10 = 0, il reste v = (0,1,−1,1,0), et vᵀL_dur v = 2(αS + θ) > 0.

Le couplage n'apporte donc aucun noyau. Toute perte de PD vient du rang 2 :
- M ≻ 0 équivaut à S = K⁻¹ − GᵀL⁻¹G ≻ 0, avec G = [v0 w0]. C'est un test 2×2 : S11 > 0 et det S > 0.
- Le noyau résiduel est ker M = L⁻¹G·ker S.
- L'ensemble où M est PD est convexe. Donc M ≻ 0 aux sommets de P suffit pour M ≻ 0 sur tout P, ce qui couvre pc. Cela remplace l'argument « énergie de Laplacien », que je n'ai pas pu reconstruire : les décalages de groupe naïfs donnent une correction qui dépend de θ, ce qui n'est pas le cas ici.

## 2. Coupe duale effective à un seul point (théorème)

On suppose M ≻ 0 aux sommets de P. On prend un point rationnel p*, éventuellement **hors de P**, tel que :
- M(p*) ≻ 0 ;
- g* = 2t1·(h(v*), x*(w*−x*)) ≠ 0, avec v* = M(p*)⁻¹b5 ;
- g*·(q − p*) ≥ 0 pour chaque sommet q de P.

Alors aucun point stationnaire n'existe, sur aucune composante de Z.

**Preuve.** Comme vc ∈ Z, φ(pc) ≤ φ(p) pour tout p. Par convexité, φ(pc) ≥ φ(p*) + g*·(pc − p*) ≥ φ(p*). Donc p* est un minimiseur global de φ, ce qui force g* = 0 : contradiction.

**Version Farkas** avec plusieurs points p_i, si un seul ne suffit pas : on cherche des multiplicateurs rationnels λ_i ≥ 0 sur les coupes et μ_j ≥ 0 sur les contraintes de P, tels que
- Σλ_i g_i = Σμ_j a_j ;
- Σλ_i g_i·p_i ≤ −Σμ_j c_j.

**Signes à contrôler**, tous exacts et rationnels :
- les 5 pivots LDL de M(p*) ;
- pour chaque sommet q, avec ṽ = adj M(p*)·b5 : h(ṽ)(θ_q − θ*) + J(ṽ)(m_q − m*) ≥ 0.

Deux points posés sur une arête laissent une lunule non vide. Un point légèrement hors de P devrait suffire en général, mais c'est une heuristique non prouvée.

**Contre-exemple possible du critère.** La coupe exclut aussi les composantes {x=0, z=0} et {x=0, u=0} de Z. Si le minimiseur de φ sur P est stationnaire sur l'une d'elles, aucun certificat de ce type n'existe pour ce profil. Ce cas n'a pas été calculé.

## 3. Identité primal–dual (calcul à la main)

On reconstruit p(λ) avec t1·θ·NX = R̃_y et θ+η = −R̃_w/(t1·NX), et on pose v = Pλ(NX,NU)/D. Alors :

  **M(p(λ))·v − b5 = −C/(2·NX·D) · (−λ, 0, 1, 0, 0)**

Conséquences :
- La stationnarité de branche équivaut à l'existence de λ avec C(λ) = 0, p(λ) ∈ P, M ⪰ 0 et 0 < λ < ν < 1.
- Le gradient dual le long de la courbe vaut g(p(λ)) = 2t1·ε·(∇h·w_λ, ∇J·w_λ) + O(ε²), avec ε = C/(2·NX·D) et w_λ = M⁻¹(−λ,0,1,0,0). C'est ce qui relie le signe de C à celui de la coupe.

## 4. Profil (37,43,9,31,+1), valeurs exactes à la main

- V0 = 941/1591, et le profil est dans le triangle bas.
- Masses douces : 40/1591, 18/37, 64/43, 1088/1591, 159/1591, 8/37.
- P est un pentagone, en unités de 1/1591 : A(0,534), B(0,941), C(688,253), D(688,0), E(534,0).
- Conditions de cône normal à tester :
  - en E : g_m ≥ g_θ ≥ 0 ;
  - en D : g_θ ≤ 0 ≤ g_m ;
  - sur l'arête m = 0 : g ∝ (0,1).
- **Les signes de g n'ont pas été calculés.**

## Calculs non exécutés
- Vérification exacte du tableau de L et de l'identité du §3.
- LDL et signe de g aux 5 sommets du profil.
- Choix de p*(marges) sur le simplexe [0,1,2,4,5], puis preuve des signes par Bernstein.

Les scripts `model47.py`, `polygon.py` et `check_identity.py` sont écrits mais non validés. Le fichier `out_polygon_*.txt` est corrompu ; je l'ai gardé comme trace d'échec. Je n'ai modifié ni STATE.md ni le registre des affirmations, puisque rien n'a été vérifié.
