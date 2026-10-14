# Quatre applications mathématiques déjà couvertes par les signatures compilées

Ces exemples sont des **instanciations** de G032, G041–G044 et du certificat D6, non de nouveaux théorèmes. Ils gardent la même interface : label préparé `i∈Z/nZ`, action `u_t` avant l'observation, réponse idéale `i+u_t mod n`, un encodeur qui lit `i` une fois, un transducteur commun à toutes les préparations/politiques, horloge externe, toute mémoire persistante dans les `m` états, pas de graine commune extérieure. La graine privée initiale du testeur, indépendante de la préparation et de la machine, peut être mesurable arbitraire au sens G043; elle est intégrée avant comparaison en TV. Les cellules des tenseurs ci-dessous sont des **multiplicités de labels**, pas des probabilités de transition. La machine rationnelle de l'exemple 1 en déduit ensuite des lignes stochastiques normalisées.

## 1. Trois labels, deux états, trois tours : erreur optimale exactement `3/4`

Prendre `m=2`, `T=3`, `q=1`, `r=1`, donc `n=3`. Étiqueter les trois labels par les intersections `110`, `101`, `011` de trois partitions binaires. Poser `A_{110}=A_{101}=A_{011}=1` et toutes les autres cellules à zéro. Dans chaque mode, les deux marges sont `(1,2)`; la masse est 3 et toute cellule occupée a deux coordonnées hautes. Le critère GH a `k=2`, `a=3`, `b=0`; `Tr=3` divise `ka=6` et `T(m−r)=3` divise `(T−k)a=3`. Le théorème Lean `DegreeSix.GeneralTensor.finite_gh_integer_minimum_eq_iff` donne `M_1=λ_1`. La formule scalaire G030 donne

`λ_1=max_{z>0} 3z²/(1+z³)=∛4`, avec maximum en `z³=2`.

Pour chaque tour, le bloc haut contient deux labels et émet chacun avec probabilité `1/2`; le bloc bas est singleton et émet son label avec probabilité 1. L'encodeur choisit le bloc du premier tour; après chaque proposition `z_t`, le noyau place le simulateur dans le bloc de `z_t` au tour suivant. La sortie contrôlée est `z_t+u_t`. Toutes les lignes sont rationnelles et normalisées. Pour chacun des trois labels, la probabilité d'émettre les trois bonnes propositions est `(1/2)²·1=1/4`. G041 (`minimax_spectral_formula`, `minimax_attained`) certifie que nul simulateur à deux états ne peut mieux faire simultanément pour toutes préparations et politiques : `s=1/4`, `ε=1−s=3/4`. G042 conserve la valeur avec le budget `k≤2`; G043 la conserve pour tout testeur à graine privée mesurable indépendante. L'atteinte rationnelle est **propre à cet exemple**; G043 ne l'affirme pas en général.

C'est un petit schéma de compression causale : trois symboles préparés, deux états persistants, trois interrogations adaptatives. Il donne une comparaison opérationnelle explicite, sans recours à une valeur décimale ni à un solveur flottant.

Sources : `formal/degree_six/DegreeSix/GeneralTensorGHIntegerMinimum.lean`, `GeneralTensorGHMinimum.lean`, `GeneralCausalOperationalMinimax.lean`, `GeneralCausalStateBudget.lean`, `GeneralCausalRobustTerminal.lean`; certificats G032, G041–G043 dans `inventory_sol.json`.

## 2. Neuf contre onze labels : test exact d'atteinte de la relaxation

Garder `m=2`, `T=3`, `r=1`. Pour `q=4`, `n=9`, GH calcule `k=1`, `a=3`, `b=6`. Les deux divisibilités valent `3|3` et `3|6`. Un tenseur entier réalisant la relaxation est donné par la masse 1 sur chacune des trois cellules à une coordonnée haute (`100`, `010`, `001`) et la masse 2 sur chacune des trois cellules à deux coordonnées hautes (`110`, `101`, `011`); coins `000` et `111` nuls. La masse est `3+6=9` et les marges de chaque mode sont `(4,5)`. G032 certifie `M_4=λ_4`, donc le succès robuste exact atteint la borne relaxée `λ_4^{-3}` dans G041. Ici

`λ_4=max_{z>0}(3z+6z²)/(1+z³)`.

Pour `q=5`, `n=11`, on obtient `k=1`, `a=4`, `b=7`; les divisibilités deviennent `3∤4` et `3∤8`. Le théorème Lean `finite_gh_integer_gap_pos_iff` conclut **pour tous les tenseurs entiers de masse 11**, sans grille ni hypothèse de support, `M_5>λ_5`. Le succès optimal est donc strictement inférieur à `λ_5^{-3}`. Aucune valeur numérique de `M_5` ni taille minimale du gap n'est déduite de ce seul test.

Cette paire montre comment les contraintes d'intégralité changent l'atteinte d'une borne spectrale alors que mémoire, horizon et interface restent identiques. Les calculs `q=4/5`, `n=9/11`, `k=1`, `(a,b)=(3,6)/(4,7)` et les restes modulo 3 ont été recalculés avec Python standard; tous sont entiers exacts. L'énoncé universel vient de Lean G032, puis de G041 pour le sens causal.

Sources : `formal/degree_six/DegreeSix/GeneralTensorGHIntegerMinimum.lean`, `GeneralTensorGHIntegerConstruction.lean`, `GeneralTensorGHMinimizerEquality.lean`, `GeneralCausalOperationalMinimax.lean`.

## 3. Tolérance explicite à une perturbation rationnelle des noyaux

Reprendre la machine rationnelle optimale de l'exemple 1. Pour chaque ligne de son encodeur `E` sur deux états, poser `E'=(999/1000)E+(1/1000)U_2`, où `U_2` est uniforme sur les deux états. Pour chaque ligne de son noyau joint observation–état suivant, poser `K'_t=(1999/2000)K_t+(1/2000)U_6`, où `U_6` est uniforme sur les `3×2` paires `(observation, état)`. Toutes les lignes de `E'` et `K'_t` restent des probabilités rationnelles exactement normalisées, avec le même budget de deux états. La TV de chaque ligne initiale change d'au plus `α=1/1000`; celle de chaque ligne jointe d'au plus `β=1/2000`.

La stabilité compilée G042 donne, pour `T=3`, une variation de TV du transcript d'au plus `α+3β=1/400`, **uniformément** pour toutes préparations et politiques adaptatives. Par triangle, l'erreur de la machine perturbée face à l'idéal est donc au plus `3/4+1/400=301/400`. G043 transporte la même assertion aux lois intégrées de tout testeur à graine privée mesurable du contrat, puisque leur politique comportementale commune reproduit ces lois. La garantie concerne l'erreur de cette machine construite; son optimalité après perturbation n'est pas affirmée. La perturbation uniforme ajoute éventuellement du support : elle illustre la stabilité, tandis que le théorème de densité rationnelle G042 permet séparément de préserver des zéros lorsque c'est requis.

Sources : `formal/degree_six/DegreeSix/GeneralCausalStability.lean`, `GeneralCausalMeasurableMinimax.lean`, `GeneralCausalRationalApproximation.lean`; arithmétique exacte `1/1000+3/2000=1/400`, `3/4+1/400=301/400`.

## 4. Famille D6 : pénalité asymptotique irrationnelle sous seize états

Fixer `m=16`, `T=3`, `r=10` et `q=7+45h`, `h→∞`; le nombre de labels est `n=16q+10=122+720h`. Le minimum tensoriel entier `M_q` et la relaxation `λ_q` sont ceux du manuscrit 0.19, avec `λ_q=max_{t>0}[(2q−10)t+(14q+20)t²]/(6+10t³)` pour `q≥6`. Le certificat D6 construit une racine physique isolée `θ`, une énergie `E_*` de degré six, puis `C=(2025/524288)E_*`. Le théorème principal compilé donne

`q³(M_q−λ_q)→C`, `q⁴(1−s_q/λ_q^{-3})→3C`, `q⁷(λ_q^{-3}−s_q)→3C`, où `s_q=M_q^{-3}`.

Le manuscrit indique seulement à titre d'orientation `E_*≈3.008137596435652` et `C≈0.011618573442043676`; les valeurs prouvées reposent sur polynômes, isolations et égalités exactes. Le degré exactement six porte sur **la constante globale de la classe**, pas seulement sur une énergie de profil fixé. G044 confirme que toute classe `s (mod P)` de la période générale construite possédant un témoin simultané `q₀≡s (mod P)` et `q₀≡7 (mod 45)` a cette même constante et ces deux limites opérationnelles, même pour des suites de cette classe qui ne restent pas dans `7 (mod 45)`. Ne pas étendre l'égalité aux classes sans témoin ni prétendre que `P` est minimal. Ne pas lire la limite comme une valeur exacte à `q=7` ou à un `h` fini.

C'est une application du théorème général de simulation à mémoire finie à une obstruction arithmétique mesurable sur l'erreur optimale. La machine minimax réelle existe et est commune à toutes préparations/politiques; des machines rationnelles de budget `≤16` s'en approchent uniformément sous G042–G043, mais l'atteinte rationnelle générale n'est pas annoncée.

Sources : `manuscripts/degree_six/main_v0_19.tex`, `formal/degree_six/DegreeSix/GeneralD6ClassConstant.lean`, `DegreeSix/GeneralCausalClassLimits.lean`, `experiments/lean_global_20261012/validation_044/verification.json`.

## Contrôle des paramètres et place éditoriale

Une vérification rationnelle minimale en Python standard des paramètres des exemples 1–3 renvoie : pour `q=1`, `(n,k,a,b)=(3,2,3,0)` et deux divisibilités vraies; pour `q=4`, `(9,1,3,6)` et deux vraies; pour `q=5`, `(11,1,4,7)` et deux fausses. Le tenseur de l'exemple 1 a masse 3, marges `(1,2)` par mode et toute sa masse en couche 2. Celui de l'exemple 2 a masse 9, marges `(4,5)` par mode, masses de couche 1 et 2 égales à 3 et 6. Les fractions de l'exemple 3 sont exactes. Ce contrôle **illustre** les hypothèses; les quantificateurs sur toutes les machines et politiques viennent des théorèmes compilés cités.

L'exemple 1 peut ouvrir la section opérationnelle du PDF; l'exemple 2 introduit GH.5; l'exemple 3 motive la robustesse des implémentations rationnelles; l'exemple 4 constitue le cas d'étude central après la théorie IG. Les preuves de calcul de paramètres tiennent dans le texte; les données algébriques D6 et la carte Lean appartiennent aux annexes.
