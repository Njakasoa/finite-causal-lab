# Revue locale — limites inverses cubiques et fondations causales

Revue de l’auteur, 13 octobre 2026. Aucun tiers ni sous-agent sollicité. Les six modules de preuve sont nouveaux ; aucune source gelée au jalon017 n’est modifiée. L’audit ajoute35théorèmes aux1056déclarations précédentes. La compilation de développement précède le rejeu intégral ; seul le rapport final du rejeu ferme le présent jalon.

## Conséquences tensorielles : hypothèses exactes

`TensorMinimumFirstOrder` utilise les véritables `integerMinimum` et `relaxedMinimum`, leurs domaines et le majorant universel déjà compilé. La borne λ_q≥q+5/8 prouve λ_q>0 et M_q>0 pour tout q naturel, y compris0. Le majorant0≤M_q−λ_q≤C0/q³ pour q≥7200 donne (M_q−λ_q)/q→0 puis M_q/q→1 sur tous les paramètres naturels, sans congruence. La division par q=0 est totale dans Lean et n’affecte pas une limite à l’infini ; les factorisations ultérieures sont appliquées seulement après avoir dérivé q≥1.

`InverseCubeAlgebra` prouve deux identités de corps. En posant u=M/q et v=L/q :

    q⁴(1−M⁻³/L⁻³)=q³(M−L)(u²+uv+v²)/u³,
    q⁷(L⁻³−M⁻³)=q³(M−L)(u²+uv+v²)/(u³v³).

La première identité suppose q≠0 et M≠0 ; elle n’exige pas L≠0 avec les conventions de corps de Lean. La seconde exige aussi L≠0. Les limites des coefficients vers3 sont prouvées pour deux fonctions u,v→1 sur un filtre arbitraire.

`TensorInverseCubeLimits.minimum_inverse_cube_limits` suppose une fonction naturelle q tendant vers l’infini et une limite C déjà prouvée de q³(M_q−λ_q). Premier ordre, positivité et non-annulations sont déduits. Pour D6, la limite du jalon017 fournit C=γ·pencilEnergy(θ), γ=2025/524288. Les seuls paramètres algébriques sont θ∈Ioo(lower,upper) et thetaPoly(θ)=0. Lean donne les deux limites sur toute la classe q≡7mod45, sur toute suite naturelle divergente finalement dans cette classe, et un même seuil Q pour les deux erreurs à tout ε>0. Aucune identité opérationnelle de succès n’entre dans ces définitions ou preuves.

## Interface probabiliste et mémoires

`CausalFiniteProbability.Distribution α` contient une fonction α→ℝ sur un type fini, la preuve de non-négativité et la somme égale à1. `pure`, `bind` et `map` construisent de telles lois. La composition est une somme finie de produits de probabilités conditionnelles ; aucune graine partagée avec la machine ou mémoire cachée n’est ajoutée. L’associativité est prouvée par permutation de sommes. La variation totale est (Σ|p−q|)/2 ; bornes0/1, identité contre un point et convexité sous un mélange commun sont démontrées.

`CausalThreeRoundModel` distingue la mémoire de la machine de l’historique observable du testeur. `encode : Label→Distribution State` lit le label une seule fois. `transition : Fin3→State→Action→Distribution(Observation×State)` ne reçoit ni label ni historique. Le temps est une horloge externe autorisée. Une seule variable State porte toute la mémoire persistante de la machine, y compris l’éventuel aléa qui persisterait ; les autres tirages sont frais.

À chaque tour, la politique choisit une action à partir de tous les couples action/observation précédents ; ensuite le noyau de la machine émet l’observation et l’état suivant ; enfin le couple est ajouté au transcript. La politique est comportementale : un noyau de loi d’action est fourni pour chaque temps et chaque passé. Les tirages du testeur sont indépendants des tirages privés de la machine. Les lois finales gardent les trois actions et les trois observations, puis marginalisent le seul état de la machine. Leur normalisation et non-négativité sont démontrées.

La source idéale garde le label dans son propre état, dont le budget est distinct de celui du simulateur. Pour une politique déterministe et un label ponctuel, son transcript est une masse de Dirac explicitement construite. C’est dans ce seul cas que l’identité TV=1−probabilité du transcript idéal est appliquée. Pour une politique randomisée, la source idéale n’est pas déclarée ponctuelle.

## Contrat D6 et quantificateurs

Dans `CausalD6Contract`, Label=Action=Observation=Fin(16q+10), State=Fin16 et la réponse idéale est i+u modulo16q+10. Tous les q naturels, y compris0, ont des labels et des machines. Une machine constante et une politique constante sont construites pour justifier la non-vacuité des domaines d’optimisation.

Le même encodeur et les mêmes trois noyaux servent tous les labels et toutes les politiques. L’erreur est définie par

    ε_q = inf_M sup_(i,π) TV(transcript(M,π,i), transcript(ideal,π,i)).

La définition est indépendante des tenseurs et de M_q⁻³. Les bornes0≤ε_q≤1 utilisent les bornes de TV et la non-vacuité explicite, afin de ne pas dépendre des conventions sur un supremum vide ou non borné. Pour un même M et une même π, toute distribution de préparation ρ donne une erreur≤sup_(i,π) ; elle est traitée par mélange commun des lois ponctuelles.

## Obligations non couvertes

La conversion de testeurs portant une graine privée persistante indépendante vers les politiques comportementales n’est pas encore prouvée. Le modèle présent contient explicitement les politiques comportementales ; l’équivalence avec une présentation par graines reste une obligation et ne doit pas être présumée. La purification de l’encodeur, la forme normale par calendriers, l’optimalité spectrale avec composantes et zéros, le transport causal des actions et l’identité ε_q=1−M_q⁻³ restent ouverts. Les limites inverses cubiques ne sont donc pas encore des théorèmes sur le succès causal.

La hessienne et les dérivées explicites, les conséquences arithmétiques/de rigidité restantes et les autres résultats historiques ne sont pas couverts par ce jalon. PB global D6 et la limite tensorielle D6 déjà compilés ne prouvent pas les énoncés IG sur tous les paramètres. Aucun changement du manuscrit/PDF, aucune priorité historique établie, aucun commit ou publication.

## Vérification et conservation

Le nouveau vérificateur reprend l’ordre188du rapport017 contrôlé par empreinte, puis les six nouveaux modules et leur audit. Il n’importe pas récursivement tous les anciens scripts. Les195modules sont recompilés en deux lots bornés ;26générateurs sont contrôlés avec `--check`, les neuf dépendances Git sont figées, les1091déclarations auditées n’utilisent que `propext`, `Classical.choice`, `Quot.sound`. Les entrées, objets et journaux du premier lot sont contrôlés avant la reprise et après chaque lot. Chaque lot doit terminer sous590s, chaque compilation sous540s ; la somme des deux lots peut dépasser dix minutes. Les278entrées précédentes,4976fichiers historiques,262affirmations scientifiques et20anciennes entrées formelles doivent rester intacts. Le registre ajoute uniquement une entrée formelle si le rejeu final réussit.

Les échecs de développement sont conservés avec sources et empreintes. Un premier nom de champ `initialize`, réservé par Lean, provoquait une erreur de syntaxe et des placeholders d’élaboration dans le journal échoué. Ils ne sont pas des preuves acceptées. Le champ final est `encode` et la compilation propre est exigée. Les autres erreurs de tactique, simplification et instances inutilisées sont archivées. Aucun lancement dépendant n’est validé avant la compilation propre de sa dépendance dans ce jalon.
