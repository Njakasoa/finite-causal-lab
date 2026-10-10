# Pas d'exemple irrationnel certifié, mais deux lemmes prouvés et une classe de profils exclue

Je n'ai utilisé aucun outil et n'ai écrit aucun fichier. Les preuves ci-dessous sont analytiques et courtes. Elles n'ont été ni relues indépendamment ni vérifiées par une machine, et leur nouveauté n'est pas établie.

## Rappels utilisés

Pour B dans P, on a x^tL_Bx = T‖x‖² − Σ_e B_e s_e(x)², où s_e(x) = Σ_{v∈e} x_v.

On pose Φ(B,x) = 2δ·x − x^tL_Bx. P est compact et Φ est linéaire en B, concave en x, donc le théorème de Sion donne :

min_P δ^tL_B^†δ = max_U F, avec F(x) = 2δ·x − T‖x‖² + Ψ(x) et Ψ(x) = min_P Σ B_e s_e(x)².

Le maximum de F est atteint, car F ≤ Φ(B0,·), qui est coercive puisque B0 est connexe. Tout couple (B\*, x\*) formé d'un optimum primal et d'un optimum dual est un point-selle. En particulier, B\* minimise Σ B_e s_e(x\*)² sur P. Enfin, P est le produit des polytopes de chaque couche, donc ker A = ⊕_L ker A_L.

## Lemme S : seuls les moments d'ordre deux comptent

**Énoncé.** Pour z ∈ ker A, on a R_z(x) = x^T S(z) x = 2 Σ_{t<t'} x_t^T M_{tt'}(z) x_{t'}, où :
- S(z) = Σ z_e c_e c_e^T ;
- M_{tt'}(z) désigne les marges deux à deux de z.

Le terme diagonal est nul, car il est fixé par les incidences. Par conséquent, L_B et l'énergie ne dépendent de B qu'à travers S(B).

**Renforcement de (4).** Supposons que S(ker A_J) soit engendré par des S(z_i), avec z_i ∈ ker A_J et R_{z_i} produit de deux formes linéaires rationnelles. Alors l'énergie est rationnelle et il existe un témoin rationnel.

*Preuve.*
1. J est intérieur relatif, donc R_{z_i}(x\*) = 0, et un facteur ℓ_i s'annule en x\*.
2. Sur le sous-espace rationnel W = {ℓ_i = 0}, on a R_z ≡ 0 pour tout z ∈ ker A_J, car R est linéaire en S(z).
3. Ainsi x^tL_Bx est constant sur P_J pour x ∈ W, d'où Φ(B̂,·) = Φ(B\*,·) sur W pour un sommet rationnel B̂ de P_J.
4. x\* maximise Φ(B\*,·) sur U, donc aussi Φ(B̂,·) sur W. C'est un QP concave rationnel : sa valeur est rationnelle. ∎

**Exclusion obtenue.** Les directions du noyau telles que S(z) = 0 ne sont jamais un obstacle. Exemple : le cube alterné Σ(−1)^{i+j+l} e_{ijl} dans une seule couche. La condition nécessaire d'irrationalité devient : S(ker A_J) n'est pas engendré par les S(z) factorisables. Elle est plus forte que le déficit de parallélogrammes de (4).

## Lemme Σ : échange par bipartition des modes

**Énoncé.** Soient (B\*, x\*) un point-selle et S|S^c une bipartition des modes. Soient a = (σ,τ) et b = (σ',τ') deux cellules de supp B\* telles que h(σ) = h(σ') et h(τ) = h(τ'), où h compte les indices hauts. Alors :

(X_σ − X_σ')(Y_τ − Y_τ') ≤ 0, avec X_σ = Σ_{t∈S} x\*_{t,σ_t} et Y_τ défini de même sur S^c.

*Preuve.*
1. Les cellules a, b, c = (σ,τ') et d = (σ',τ) sont toutes dans la même couche.
2. Transférer ε de {a,b} vers {c,d} conserve tous les degrés par couche, donc reste dans P.
3. Le coût Σ B s² varie de −2ε(X_σ − X_σ')(Y_τ − Y_τ').
4. B\* minimise ce coût sur P, donc la variation ne peut pas être strictement négative. ∎

C'est l'analogue discret de la Σ-contre-monotonie de Puccetti–Wang (2015). Ce rapprochement vient de mémoire, n'a pas été vérifié et doit être audité.

**Corollaire Σ.1 (T = 3).** Fixons une couche L, un mode t3, un sommet f de t3 et des types pour t1 et t2. Supposons x\* injectif sur ces deux blocs (mode, type).

- Les cellules (i,j,f) de J forment alors une chaîne pour l'ordre (x_{t1}↑, x_{t2}↓). Ce graphe biparti est acyclique : à la ligne maximale d'un cycle, les deux colonnes voisines contredisent la chaîne.
- Dans le cas h(i) + h(j) = 1, la fibre se scinde en deux blocs complets disjoints, et l'argument s'applique à chacun.
- Soit z ∈ ker A_{J∩E_L} avec M_{t1t3}(z) = M_{t2t3}(z) = 0. Les marges par couche étant nulles, ses restrictions aux fibres sont des circulations sur une forêt, donc z = 0.
- Deux blocs quelconques parmi M12, M13, M23 partagent un mode. Par conséquent, **tout z non nul de ker A_{J∩E_L} a au moins deux blocs S non nuls.**

**Classe exclue.** Sous l'hypothèse d'injectivité, toute circulation confinée à une fibre à deux modes est exclue. Cela inclut les hexagones : pour eux, R = 2a^TMb avec M de rang 2, forme de rang 4, non factorisable. Les parallélogrammes de type {t}|{t',t''} restent permis ; ils ont deux blocs et sont factorisables.

**Obstacle restant pour T = 3.** Il s'agit des circuits transverses à au moins deux blocs. Exemple vérifié, dans la couche 0 de m4, r1 : z = e111 + e222 + e333 − e123 − e231 − e312. On a S(z) = (I−P, I−P², I−P), où P est le décalage cyclique.
- Restreint à c = 0, R vaut 2a^T(I−P)b. I−P est inversible sur les vecteurs de somme nulle (valeurs propres ω, ω²), donc R est de rang 4 et non factorisable.
- Ni S ni Σ n'excluent ce circuit. J'ignore s'il apparaît dans un support optimal.

## Proposition M : les profils mode-symétriques de m4, T3, r1 sont rationnels

**Énoncé.** Dans la classe q ≡ 2 mod 3, prenons δ_H = 0 et le même triplet bas entier centré dans les trois modes. Alors min_P δ^tL_B^†δ est rationnel.

*Preuve.*
1. F est invariant sous S3 et concave, donc on peut supposer x mode-symétrique : x = (u1, u2, u3) en bas dans chaque mode, avec α = −S, où S = Σu.
2. Couche 0 : Ψ0 ≥ (Σ B s)² = S², et le couplage latin de masse 1/3 rend la somme constante. Donc Ψ0 = S².
3. Couche 1 : après symétrisation, on a N1 = N2 = N3 = N, avec N symétrique, de lignes 1/3 et de masse 1. Le coût convexe de u_j + u_l rend le couplage antitone optimal. On obtient Ψ1 = 2u_méd² + (2u_méd − S)².
4. F est donc quadratique par morceaux, avec des raccords sur les hyperplans rationnels u_i = u_j.
5. Le maximum d'un QP concave rationnel sur un cône polyédral rationnel est rationnel. ∎

**Conséquence pour la piste suggérée.** Le petit cas m4, T3, r1 n'a de chance de donner un exemple irrationnel que si les multiensembles de valeurs basses diffèrent selon les modes. Sinon, le mélange latin parfait de la couche 0 supprime tout raccord quadratique.

## Tentative et raison de son échec

J'ai d'abord essayé des réductions par symétrie vers deux paramètres, avec δ = (1,1,−2) ou (1,0,−1) dans chaque mode. Les deux couches se ramènent alors à Jensen sur un seul compte, qui donne y_1 = 1, z_0 = 1 et z_1 = 2. Le résultat est une seule quadratique, donc une énergie rationnelle.

Un exemple irrationnel exige, dans la couche 0, un vrai problème à trois marges distinctes. Le maximiseur dual doit alors se trouver sur un raccord de type « circuit transverse » comme ci-dessus. Résoudre et certifier ce PL 3×3×3 couplé à la couche 1 dans les corps quadratiques Q(√D) n'était pas faisable sans outil dans le temps imparti.

## Test proposé sur vos supports m8, T5

Pour chaque support candidat, vérifier à x\* :
- les signes de Σ sur toutes les bipartitions ;
- le quotient de ker A_J par ker S.

Un support qui viole Σ n'est pas optimal. Un support dont le déficit disparaît modulo ker S est rationnel.
