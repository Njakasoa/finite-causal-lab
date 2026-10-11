# Recherche 39 — une seule paire dure : réponse négative, avec des lemmes partiels

Ce travail est entièrement analytique et manuscrit : outils désactivés, aucun calcul machine, aucun fichier écrit.

## 0. Verdict

- **Aucune exclusion énergétique universelle** de la face « une paire dure » n'est obtenue.
- **Aucune instance globale irrationnelle** n'est obtenue.
- Je n'ai pas démontré le critère du type dominant (CM).

Les apports sont les suivants :

- trois lemmes exacts (FL, PG, TD), à auditer ;
- une équivalence structurelle entre dureté stricte et violation de CM ;
- un diagnostic rigoureux montrant qu'un argument local au cube ne peut pas suffire ;
- un programme résiduel précis.

Les conventions et le contrôle croisé de U38 (§4) ne sont que des re-dérivations. Nouveauté historique : non établie.

## 1. Conventions re-dérivées

On a F(p,B)=2δ·p−3‖p‖²+Σ_e B_e s_e(p)², où s_e(p) est la somme des potentiels de la cellule e. Le couplage B **minimise** Σ B_e s_e². Le dual vérifie donc coût ≥ dual, avec égalité sur le support.

Modulo les marges, on obtient bien :
- coût du cube : xz·IJ+xu·IK+zu·JK ;
- coût de la ligne : g_L(n)=x²[n=2]−xy·n+xw·nL.

Seul le prix π des incidences « A bas marqué » est partagé entre cube et ligne : τ+ν=4α.

Contrôle de cohérence. La base 1000 donne π=β=zu et exige x≥max(z,u). La base 1110 donne β=xz+xu−zu sous la même condition. Les masses retrouvées sont exactement (τ, 2−τ−2αS, 2−τ−2ρ, τ−2+2ρ+2αS). Pour 1110, les masses sont (100,110,101,011)=(4−τ−2ρ−2αS, τ−2+2ρ, τ−2+2αS, 2−τ).

## 2. Lemme FL (fenêtres de la ligne) — preuve complète

**Énoncé.** On suppose x>0, w>0, w≠x, ν∈(0,2) et ν hors des points de rupture. L'optimum de ligne, à ν et ρS fixés, est alors unique. Il possède **exactement une** paire consécutive (ε,L), déterminée par ν et par le signe de w−x :

| ν | w<x | w>x |
|---|---|---|
| (0, 1−ρS) | (0,0) ; L=1 en n=0 | (0,0) ; L=1 en n=0 |
| (1−ρS, 1) | (0,1) ; L=0 en n=1 | — |
| (1, 2−ρS) | (1,0) ; L=1 en n=1 | — |
| (1−ρS, 2−2ρS) | — | (1,0) ; L=1 en n=0 |
| (2−2ρS, 2−ρS) | — | (0,1) ; L=0 en n=2 |
| (2−ρS, 2) | (1,1) ; L=0 en n=2 | (1,1) ; L=0 en n=2 |

On a alors π=b_{ε,L}:=x(εx+wL−y). Les masses sont affines en ν. Par exemple, pour (1,0) avec w<x : q₂=ν−1 et q₁=2−ρS−ν.

**Preuve.**
1. La seule contrainte couplante est la moyenne ν. Le lagrangien en π découple donc les deux lignes L.
2. Chaque ligne L minimise g_L(n)−πn. Cette fonction est convexe en n, car sa différence seconde vaut x²>0. Son argmin est donc un ensemble de valeurs consécutives.
3. Les ruptures de la ligne L sont g_L(ε+1)−g_L(ε)=b_{ε,L}.
4. On a b₀₀<b₀₁ car w>0, et b₁₀<b₁₁. De plus, b₀₁<b₁₀ si et seulement si w<x.
5. La fonction ν(π) est croissante et constante par morceaux. Les paliers 0, 1−ρS, 1 ou 2−2ρS, 2−ρS, 2 donnent le tableau.
6. À l'intérieur d'une fenêtre, π est forcé et seule la ligne de la paire est indécise. Le partage est alors fixé par ν. ∎

**Conséquences.**
- E[n|L=1] ≤ E[n|L=0] toujours.
- (0,0) et (1,1) ne dégénèrent jamais en deux paires.
- Le cas à deux paires est exactement w=x avec ν∈(1−ρS, 2−ρS). C'est P10 de ST, ce qui est cohérent.
- Le miroir pour la ligne 2 a des ruptures b′_{ε,K}=z(εz+y+uK). L'ordre y dépend de sign(u−z). On retrouve ainsi l'hyperplan doux u=z de ST.
- Les fenêtres en τ s'obtiennent par τ=4α−ν. Elles donnent des conditions arithmétiques de compatibilité avec les intervalles de cube. Ce ne sont pas des conditions de stationnarité.

## 3. Lemme PG (pente = écart de prix) et dichotomie

Sur une face cube 1000 ou 1110 avec la paire (ε,L), soit D la variation qui augmente τ. Alors

  Σ_e D_e s_e² = 2(β − b_{ε,L}).

**Vérification pour 1000.** Le cube contribue (x+y)²+(y+z+u)²−(y+z)²−(y+u)². La ligne contribue (εx+wL)²−((ε+1)x+wL)². La somme vaut 2(zu+xy−εx²−xwL).

**Vérification pour 1110.** Le calcul analogue redonne 2(xz+xu−zu−b).

Donc E′(τ)=2w_D·(β−b_{ε,L})(p(τ)) avec w_D>0. Par convexité, l'écart de prix est croissant en τ.

**Dichotomie à un point-selle.**
- Soit τ* est à une borne de fenêtre ou d'intervalle de cube. Le couplage est alors un sommet et p est rationnel.
- Soit on a un **verrouillage de prix** β(p*)=b_{ε,L}(p*) avec τ* intérieur. C'est la quadrique de rang ≤4 déjà connue.

Toute irrationalité exige ce verrouillage.

## 4. Lemme TD (dureté = indice partagé maximal) et équivalence avec CM

**Les six bases du cube.** Ce sont 1000 et 1110, avec indice spécial i∈{I,J,K}. Leur faisabilité duale exige que le contraste de l'indice i soit ≥ aux deux autres.

**Valeur du prix partagé.**
- Si i est l'indice partagé, π vaut le produit des deux autres contrastes (type 1000) ou a·s+b·s−ab (type 1110).
- Sinon, π est **divisible par le contraste partagé**.

J'ai calculé explicitement les six cas pour le cube 2, et les cas J et K pour le cube 1. Dans le second cas, la liaison avec la ligne est linéaire : c'est une variation factorisée. On obtient donc :

- couche 1 dure ⇔ x>max(z,u) ;
- couche 2 dure ⇔ z>max(x,w).

**Proposition.** La version stricte de CM exclut toute couche strictement dure. Inversement, une couche 1 dure en un optimum viole CM : on a x≥z mais x>u.

La mission « une paire dure » est donc *exactement* CM restreint aux faces dures. Sous dureté 1, le cube 2 a pour indice spécial J′ si w<x et K′ si w>x.

Contrôle croisé : avec les identités de contraste du §5, j'ai re-dérivé U38, soit u ≤ 1/2 − cτ(x−z)/(6l(1−αS)), exactement. Le diagramme de signes de ST.4 est retrouvé : une liaison douce exige K≠Lh. Par exemple, Lh=K=1 donne Q=u(z−x)−ε′xz−εx²<0.

## 5. Diagnostic : l'auto-cohérence locale du cube ne suffit pas

**Identités de contraste.** Pour chaque sommet, 2p_v−N_v=δ_v+λ_t, où N_v est la somme moyenne des partenaires. On en déduit :

- 2x−1 = N(A,b1)−N(A,b0) ;
- de même pour z, u et w.

**Écarts conditionnels dans le cube 1000.**
- Δ_I = −(2ρz+2αS·u)/(2−τ) ;
- Δ_K = −z(2−2ρ−τ)/(2αS) − τ(x−z)/(2(1−αS)).

**Contre-diagnostic exact.** Prenons τ=1 et ρ=αS=3/10, ce qui donne les masses (1, 2/5, 2/5, 1/5). Prenons x=2/5, z=1/5, u=1/10 ; on a bien x>z>u et la base 1000 est duale-faisable. Alors

  Δ_I−Δ_K = 5x/7 − 68z/105 − 3u/5 = **101/1050 > 0**.

L'indice spécial ne reçoit donc pas le plus fort anti-assortiment conditionnel. Toute preuve de CM sur les faces dures doit utiliser conjointement la ligne et la couche 2. L'exemple CC38 (x>u) confirme déjà qu'il n'y a pas de comparaison A/S purement locale.

## 6. Ce qui reste, sous forme finie

Sous dureté 1 avec une paire, le couplage est entièrement étiqueté par :

- le cube 1 (1000 ou 1110) ;
- la fenêtre FL (4 choix) ;
- sign(w−x), qui fixe l'indice spécial du cube 2 ;
- le type du cube 2 ;
- la fenêtre de la ligne 2 (4 choix) ;
- sign(u−z).

Cela donne au plus 256 sous-faces, chacune paramétrée par (τ,τ′) affinement.

- La liaison douce est linéaire.
- La seule non-linéarité est le verrouillage β=b.
- EY élimine τ, car son coefficient (3m/2)cx est non nul.

Le problème devient alors un système carré en (x,z,u,w). Je n'ai pas pu fixer le signe de l'écart de prix sur ces sous-faces sans calcul.

**Heuristique, non établie.** Le verrouillage est de codimension 1 en p et stable. S'il est optimal pour un paramètre, il l'est sur une région ouverte de la relaxation réelle. Le polynôme séculaire, de degré ≤6, n'y aurait aucune raison générique d'avoir une racine rationnelle. Il est donc plausible que la rationalité globale soit essentiellement équivalente à l'exclusion des faces dures, c'est-à-dire à CM strict sur ces faces. Ce n'est pas une preuve.

**Limites.**
- Ce sont des preuves manuscrites sans contrôle exact.
- Les supports de cube non listés (dégénérés, à égalités factorielles) sont seulement renvoyés aux résultats FD/ST existants.
- Aucune recherche bornée n'a été faite ; aucune contribution ne porte sur l'ordre complet réfuté.
