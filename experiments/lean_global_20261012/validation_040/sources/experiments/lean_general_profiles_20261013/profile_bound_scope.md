# FCL-073 — portée du majorant uniforme des degrés de couche

Date : 13 octobre 2026. Travail local, sans commit, push ni publication. Les deux
modules de ce lot sont `GeneralTensorProfileResidualBound.lean` et
`GeneralTensorLayerDegreeBound.lean`. Les modules G033 préexistants sont restés
inchangés. Le raccord utilise les modules distincts
`GeneralTensorCenteredProfileLattice.lean` et
`GeneralTensorFiniteLayerProfiles.lean` du lot réseau.

## Énoncé compilé

Pour tout format fixé `m,T≥2`, `0<r<m`, et tout `C≥0`, le théorème
`finite_gh_eventual_near_minimizer_layer_degree_bound` construit `D≥0` et
`Q≥1`. Pour chaque `q≥Q` et **chaque** tenseur naturel du domaine complet
dont la vraie norme dépasse le minimum réel relaxé d'au plus `C/q³`, il
construit des groupes hauts indépendants dans les `T` modes. Leurs marges
sont exactement `q/q+1`, le support est dans les couches `k,k+1` et leurs
masses sont `a,b`, avec `k=finiteGHK m T r q`, `a=finiteGHA m T r q` et
`b=finiteGHB m T r q`. Chaque degré de chaque couche, mode et label diffère
du degré GH correspondant d'au plus le **même** `D`, indépendant de `q` et
du tenseur.

Le théorème terminal `finite_gh_eventual_integer_minimizer_layer_profiles`
applique le majorant entier G033 à **tous** les vrais minimiseurs naturels.
Il affirme en plus que leur table de degrés de couche inférieure centrée
appartient à la famille finie, indépendante de `q`,
`centeredLayerProfileFamily m T r D`. L'autre table est déterminée par les
marges exactes. Il ne conclut ni finitude des degrés absolus, qui croissent
avec `q`, ni finitude des tenseurs réalisant un profil, ni classement de
leurs normes dans la famille.

Le cas `T=2, m=2r` est inclus dans l'énoncé uniforme. Le corollaire compilé
`finite_gh_matrix_all_integer_minimizers_exact_profile` précise davantage :
pour tout `q≥1`, le minimum entier égale le minimum relaxé et **chaque**
minimiseur entier a exactement le profil GH, donc écart de degré nul.

## Mécanisme vérifié

L'identité `row_layer_tangent_residual_identity` est exacte, pour des groupes
hauts différents selon le mode et sans supposer stationnarité du tenseur :
la pente tangente, multipliée par l'amplitude positive du label, vaut
`z^k(z−1)` fois l'écart du degré supérieur, divisé par le dénominateur
scalaire. La somme des deux degrés est la marge prescrite. Les équations GH
de référence sont dérivées de la racine positive et des identités de masses,
sans supposer un profil GH pour le tenseur étudié.

Avant d'utiliser le petit écart de norme, `row_layer_tangent_residual_uniform`
borne la valeur absolue de chaque pente par `G=2B·2^T`, avec `B=m·2^T`.
Cette étape utilise uniquement support central, marges `q/q+1`,
`z−1<1/q`, `z≤2` et amplitude au moins `1/B`. Le lemme
`exists_proportional_tangent_step` construit un `κ>0` fixe. La variation
normalisée de pas `κ|g|/q`, via `tangent_norm_gain_inv_q`, donne
`|qg|≤1+4C/κ`. Enfin `q(z−1)≥d=1/((T+1)2^T)` et l'identité exacte donnent
le choix explicite `D=B(1+4C/κ)/d`. Les constantes sont volontairement
larges ; seule leur uniformité est revendiquée.

## Interface et limites

Le domaine entier contient tous les tenseurs à cellules naturelles de masse
`mq+r`. La norme est le vrai supremum multilinéaire sur `T` vecteurs
indépendants non négatifs de norme `ℓ_T` unitaire, bords inclus. Le contrat
causal historique exige l'action avant l'observation, un encodeur lisant le
label une fois et toute mémoire persistante dans les `m` états ; aucun pont
opérationnel général nouveau n'est formalisé dans ces modules. L'orientation
haute est choisie séparément dans chaque mode après obtention des marges.

Il s'agit d'une formalisation Lean compilée du corollaire de finitude
uniforme de la section 7 de `proofs/eventual_layer_counterexamples.md`,
dans le domaine et les quantificateurs ci-dessus. Elle ne prouve pas une
nouveauté historique. Aucun audit exhaustif des textes primaires proches
n'a été réalisé dans ce lot ; toute prétention de priorité reste ouverte.
Les résultats ne classent pas les tenseurs à petit `q`, les couplages
entiers internes des couches, ni les constantes optimales.

## Compilation et traces

Commande du module terminal, sous le verrou partagé :

```bash
flock -w 45 /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_profiles_20261013/compile.py DegreeSix.GeneralTensorLayerDegreeBound --tag profile
```

Le helper archive avant chaque essai un instantané `.lean`, puis `.log` et
`.json` (commande, SHA-256, durée, code de retour). Il impose `-j2` et un
timeout de 540 secondes. Vingt essais `profile_attempt_*` sont conservés,
dont six échecs de développement et quatorze succès. La dernière compilation
des deux modules réussit, sans avertissement, `sorry`, `admit`, axiome nouveau
ni `native_decide`.

SHA-256 des sources finales :

- `GeneralTensorProfileResidualBound.lean` :
  `99fb3deffdf20eae1d38883b2571ea8f3312ac0be725ce211cb67b18ba8564b8`.
- `GeneralTensorLayerDegreeBound.lean` :
  `9e9fb3e3d5ffac470613e7665832017b7053e171dfb5efdb45a34a3fa0f5ab6d`.

La compilation ciblée n'est pas à elle seule un rejeu global ni un audit
des dépendances G033. Le jalon global sera distinct.
