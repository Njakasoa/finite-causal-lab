# Contre-revue Luna — consultation abstraite sur le limsup singulier

La consultation archivée est conforme à la politique : Opus 5.5 High, un tour, plafond 128 000 tokens, outils désactivés et aucun relancement. `run.json` indique `TERMINAL_OK`, code 0, sans timeout/interruption, durée 778,080987 s sur 2700 s, sortie 91 662 tokens dont 77 762 de réflexion. `prepared_command.json` correspond à cette invocation, avec réserve de nettoyage de 4 s. Le prompt abstrait ne joint ni code, ni source privée, ni données; son SHA correspond au manifeste. Aucun nouvel appel, vérificateur ou compilateur n’a été lancé pour cette revue.

## Corollaire exceptionnel réfuté

La réponse brute Claude (`result.json`) affirme au §4 que, pour `T=2, m=2r`, l’orthogonalité de `δ` au seul vecteur `x_K` du noyau grossier de `B₀` entraîne `Φ(B,δ)<+∞` pour tout couplage faisable. C’est faux : un `B` faisable peut avoir un noyau plus grand que celui de `B₀`.

Pour `T=2, m=4, r=2`, prenons

```text
B = [[0,0,1,0], [0,0,0,1], [1,0,0,0], [0,1,0,0]]
x₀ = (-1,1,0,0),  x₁ = (0,0,-1,1)
δ₀ = δ₁ = (1,-1,0,0).
```

`B` a marges 1, masse 4, degré inférieur 1 et support dans la couche `k=1` : il est IG faisable avec `h=0`. `x` est centré par mode et constant le long des quatre arêtes de `B`, donc `Q_B(x)=0`; pourtant `δ·x=-2` et `δ·τ*=0`. Ici `p=1/2`, `β=0`, `g=1/2`, `V=1`, donc `c=1/2`. Ainsi `J_{B,δ}(n x)=n/2` pour tout entier `n≥0`, ce qui donne `Φ(B,δ)=+∞`.

Le contre-exemple est compatible avec de vraies graines structurées de profil fixe :

```text
A(q) = [[0,0,q,1], [0,2,0,q-1], [q,0,0,0], [1,q-1,0,0]].
```

Pour `q≥1`, cette famille a masse `4q+2`, marges `q+1/q`, masses de couches `4q/2`, profil inférieur `(1,-1,0,0)` dans chaque mode, et `A(q)/q→B` avec offset borné. Aucune minimalité de ces tenseurs n’est supposée. Le certificat rationnel archivé vérifie les identités et les exemples `q=16,17,100,1000000` sans flottants; la généralisation universelle n’est pas formalisée en Lean. La branche exceptionnelle distincte `δ=0`, qui fournit `M_q=λ_q`, n’est pas mise en défaut. G037 autorise `Φ=+∞` et n’en dépend pas.

La revue analytique de root intègre correctement cette correction. Ses autres limites de portée sont justes : les degrés GH utilisés sont les degrés finis exacts et l’orthogonalité doit porter sur des profils réellement structurés, pas sur chaque point abstrait de la grille G034; la localisation proposée requiert support limite connexe et offset borné et reste analytique; rationalité exige l’espace affine exact; une période arbitraire suffisante pour le minorant G037 ne prouve ni recovery ni égalité de limite. La consultation ne prouve donc ni limsup Lean, ni limite complète par classe, ni période minimale, ni fermeture de FCL-073/075. `response.md` est identique à `json.loads(result.json)["result"] + "\n"`; la correction est ajoutée uniquement à `root_analytic_review.md` et `sol_analytic_review.md`, pas à la sortie Claude.

Empreintes : `run.json` `8bff0f18dc8bf6d1c5e34a965ebfddb804631c9267295b40e5b8adcc13718d11`; `prompt.txt` `96b16744f431b666c9c644666843a1389de1104d4432b5d9ca147c84989ebe89`; sortie brute `result.json` `0193e32246ad56c051062e565cf093a22609b90dfcadc23037286bd4e9ed764e`; certificat du contre-exemple `exceptional_kernel_counterexample.json` `b805073ccb246b888f989d704696f2bfdbf56cb3bbfa4c1fd2a2f5b6b1bdad60`.

Les deux rapports indépendants précédents restent gelés : `math_independent_review.md` SHA `b78925379a5644a4d240e465a8f619a2c3727dbe1e39edf97a11612a62e7233a`; `manuscript_independent_review.md` SHA `7c8b185686972a8c712982399a4556c12b6b35d2e06803719dc9112cf7080563`. Le seul ajout de cette revue est le présent fichier; aucun fichier Lean, registre, `STATE.md` ou goal n’a été modifié.
