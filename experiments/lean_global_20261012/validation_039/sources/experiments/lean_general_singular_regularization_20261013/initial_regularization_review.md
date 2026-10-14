# Revue initiale Luna — régularisation de l’énergie IG singulière

Cette note fixe le contrat mathématique et les limites de portée à vérifier pendant G038. À l’inventaire courant, le lot contient le baseline, le registre gelé, le helper et la note de session; les modules de preuve sont encore en préparation. Aucun module n’a été compilé ici.

## Préservation et statut

Le baseline G038 a le SHA `6798de8bd836ed9c9e3e4b5019a55879b7fae5a721236b4cca199295bcc36887`. Il référence G037 à SHA `700daebe2146c5973f22f79c24a1a485460bfa29acb5639a509b857487ee4882`, 905 entrées antérieures, 410 modules et 2576 déclarations, 26 artefacts manuscrits et 128 artefacts de vérification. Le `final_integrity.json` du scratch indépendant correspond au SHA préservé `25673bd4bb7ee53027e24db82b51bdbc93b052debb069006b7c77f57a08f5d07`; ses 63 artefacts scratch sont également recensés. J’ai vérifié les SHA de ces 217 fichiers manuscrits/vérification/scratch : aucun fichier manquant ou modifié. `registry_before.json` (SHA `0d076bb99508de0492512a3d4792fff12bc19f126462adb79d51c90b7e6fc4a1`) correspond au `reports/claims.json` courant. L’état archivé et la note de session classent le jalon précédent PROGRÈS; le goal reste actif et non achevé.

Le scratch (T=2,m=4,r=2) reste un résultat isolé : vraie graine GH et énergie infinie prouvées, sans minimiseur, famille générale en (q), ni résultat de limite. Il n’est pas une prémisse de G037 et ne ferme ni FCL-073 ni FCL-075.

## Contrat de régularisation à formaliser

Dans les coordonnées physiques de G037, pour (x\in U),

```text
J_{B,δ}(x) = -(c/T) ⟨δ,x⟩ - (m/(2T²)) Q_B(x),
Φ(B,δ) = sup_{x∈U} J_{B,δ}(x) ∈ EReal.
```

Fixer `B` et une référence `B₀` dans la même fibre IG (même orientation `high`, mêmes contraintes linéaires) avec cellules non négatives, puis (B_η=(1-η)B+ηB₀), (0≤η<1). La faisabilité de `Bη` suit de la convexité de la fibre. La positivité du coefficient de `B₀` donne, point par point,

```text
Q_{Bη}(x) = (1-η) Q_B(x) + η Q_{B₀}(x) ≥ (1-η) Q_B(x)
J_{Bη,δ}(x) ≤ J_{B,δ}((1-η)x)/(1-η).
```

Comme (x\mapsto(1-η)x) est une bijection de `U`, cette domination implique Φ((B_η,δ))≤Φ((B,δ))/(1−η), avec traitement explicite du cas `EReal.top`. Pour chaque `x` fixé, (J_{B_η,δ}(x)\to J_{B,δ}(x)); le supremum est donc s.c.i. en `B`, d’où Φ((B,δ))≤liminf Φ((B_η,δ)). Ensemble : si Φ est finie, Φ((B_η,δ))\toΦ((B,δ)); si elle vaut (+∞), la limite étendue vaut (+∞). Si Φ=0, le test nul et la borne supérieure donnent Φ((B_η,δ))=0. Aucune pseudo-inverse ni coercivité n’est nécessaire pour ce seul théorème.

L’étape de domination doit conserver le facteur exact (1-η) dans les deux termes; le facteur (m/(2T²)) est celui de l’objectif physique G037. Les contraintes et supports doivent être définis pour un même `high`; on ne mélange pas deux fibres avant d’avoir transporté l’orientation.

## Caveat concret : le mélange n’est pas toujours coercif

Dans l’exception (T=2,m=2r), le (B₀) canonique a deux composantes. Pour (T=2,m=4,r=2), son support relie les hauts du mode 0 aux bas du mode 1, et les bas du mode 0 aux hauts du mode 1, sans arête entre ces deux blocs. La contrainte IG interdit la couche haut-haut; ainsi le mélange avec cette référence ne garantit pas un graphe connexe sur `U`. Le contre-exemple compilé montre en outre qu’un couplage admissible peut avoir un noyau encore plus grand que celui de (B₀).

La convergence d’énergie par mélange reste valable et n’exige pas cette coercivité. En revanche, un lemme ultérieur qui utilise le support connexe pour localiser un maximiseur ne peut pas invoquer `Bη` coercif dans tous les formats. Il faut traiter l’exception par la branche exacte δ=0 lorsque pertinente, ou prouver une hypothèse distincte adaptée; ne pas inférer la finitude de l’énergie depuis l’orthogonalité au seul noyau grossier. Pour Φ finie, la condition correcte est l’annulation de la partie linéaire sur tout le noyau de la forme quadratique correspondante.

## Obligations séparées

La densité rationnelle doit être établie dans l’espace affine rationnel exact des marges, degrés et cellules nulles, avec `B₀` comme point rationnel. Après mélange positif sur les cellules actives, une approximation assez proche peut préserver un minorant cellulaire et fournir le majorant d’énergie; un arrondi indépendant des cellules ne conserve pas les contraintes. Le transport par permutations indépendantes des modes doit prouver l’invariance conjointe des marges, couches, degrés centrés, `Q`, objectif et `Φ`, ainsi que la compatibilité avec la référence orientée.

La répartition annoncée est cohérente : root intègre le scratch et traite le mélange/convergence de finitude; Sol A traite graphe, domination et majorant d’énergie; Sol transporte les orientations. Ces modules devront encore compiler et être audités par leurs propres empreintes avant tout gel global G038. Le présent avis confirme le schéma de régularisation sous les hypothèses ci-dessus, et signale comme unique précaution concrète que ce mélange n’implique pas l’inversibilité ou la connexité dans l’exception. Le goal intégral demeure ouvert.
