# GH.1 fini pour tout q positif — portée du nouveau module

Source compilée : `formal/degree_six/DegreeSix/GeneralTensorGHFiniteMasses.lean`,
SHA-256 `1774f9b41c64e5d61864434e649f702e501c4a921a656b7a60cb659cc44bc3e5`.
Le module antérieur `GeneralTensorGHMasses.lean` est resté inchangé
(SHA-256 `854bb26fe459923c2d76498c2c83ed5fddc609612aaeba6c2d834e4591b4bc36`).
Il a été recompilé proprement contre le `GeneralTensorGHRoot.lean` définitif
(SHA-256 `7aa1756f5cd70658e8dee69cd6aa85b98faadd16c3da29fd467e854c16ae5754`).

La compilation finale du nouveau module a réussi sans diagnostic avec
`flock -w45 /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_gh_20261013/compile.py DegreeSix.GeneralTensorGHFiniteMasses --tag gh_finite`.
Archive finale :
`gh_finite_attempt_1791887604163951610_DegreeSix_GeneralTensorGHFiniteMasses.{lean,log,json}`.
Les six tentatives sont toutes archivées, dont deux échecs intermédiaires.
Lean s'est exécuté avec deux threads et une limite de 540 secondes par essai.

Sous `2≤m`, `2≤T`, `1≤q` et `0<r<m`, les cinq définitions sont les vrais
entiers finis GH.1 : `n=mq+r`, `H=r(q+1)`, `k=TH/n` (division naturelle),
`b=TH%n`, `a=n-b`. Les lemmes `finite_gh_*` prouvent `n>0`, `H<n`, `k<T`,
`b<n`, `a>0`, `a+b=n` et `ka+(k+1)b=TH`. Aucune stricte positivité de `b`
n'est nécessaire ni affirmée ; `b=0` reste permis.

`finite_gh_stationarity_one` donne exactement `F(1)=T(m-r)r`, et
`finite_gh_root` en tire une racine `z>1` de GH.4 sans supposer la
stationnarité. `finite_gh_total_margin_formulas` établit que les degrés de
chaque paire de couches s'additionnent à `q` côté bas et `q+1` côté haut.
Enfin `finite_gh_cp_reference` construit une partition de `m` états, un
tenseur réel non négatif obtenu des deux couches CP naturelles, son support et
ses masses de couches `a,b`, toutes les marges exactes `q/q+1`, et la vraie
norme multilineaire égale à `(a z^k+b z^(k+1))/((m-r)+r z^T)`.

La conclusion est une **réalisation finie GH.1 et sa norme exacte pour chaque
q≥1**. Elle ne dit pas que ce tenseur est minimiseur de tous les tenseurs
relâchés, ne classifie pas tous les minimisateurs, et ne prouve pas la
structure entière générale à petit `q`. Ce dernier raccord relève du module
de minimum séparé. Aucun `sorry`, `admit`, `axiom` ou `native_decide` n'est
introduit.
