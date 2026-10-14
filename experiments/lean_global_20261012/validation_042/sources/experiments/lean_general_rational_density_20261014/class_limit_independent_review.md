# Contre-revue indépendante de la limite variationnelle par classe

Cette revue porte sur `GeneralTensorGHClassLimit.lean` et sur les interfaces
dont son argument dépend dans `GeneralTensorGHClassVariationalLower.lean`,
`GeneralTensorGHClassUpper.lean`, `GeneralTensorIGPositiveApproximation.lean`
et `GeneralTensorGHNormLimsup.lean`. Elle vérifie le raccord des
quantificateurs et des bornes, sans recompilation ni prétention à refaire les
preuves antérieures de G036–G038.

## Portée exacte du résultat

Pour chaque format fixé `m,T ≥ 2`, `0 < r < m`, le terminal
`gh_global_class_variational_limit` choisit une famille finie de profils avec
une même borne `D ≥ 0`, puis une période `P > 0`, avant de traiter les classes
`s < P`. Pour chaque classe il produit une orientation `high`, un profil `δ`,
un tenseur faisable `B` et un réel `M ≥ 0` tels que

```text
ghClassVariationalMinimum = igProfileEnergyGeneral B δ scalarRootSlope = M
```

et, pour toute suite `q` qui diverge et est éventuellement congrue à `s`
modulo `P`,

```text
ghScaledIntegerGap m T r (q n) → M.
```

Le minimum variationnel de chaque classe est fini et atteint. La conclusion
est une limite **par classe** pour une période valide choisie dans la preuve;
elle ne dit ni que `P` est minimale, ni que les `M` de classes différentes
sont égaux. Elle n’implique donc pas à elle seule une limite le long de toute
suite de tailles dont les classes peuvent alterner.

La graine dans `ghClassSeedProfile` est effective au sens précis où elle
contient un témoin naturel `q₀ ≥ 2*m*T` et un tenseur entier `A₀` réellement
dans la classe, avec la structure GH et le profil `δ` exacts. Elle atteste que
le profil apparaît dans la classe. Ni la définition du minimum ni la preuve
ne supposent que cette graine minimise la norme entière. Le candidat
énergétique minimisant est le couple profil/orientation et le tenseur réel
faisable obtenu par le théorème d’atteinte G037; la graine sert à établir la
récupération ultérieure.

## Vérification du raccord inférieur et de l’atteinte

`gh_global_class_variational_lower` fixe d’abord `D` et la famille uniforme.
Pour chaque `P,s`, il fournit un profil effectivement ensemencé et un point
faisable `B` dont l’énergie égale l’infimum étendu de la classe. Il établit
aussi la non-négativité et une majoration par un réel `L`, donc l’infimum est
fini. `gh_class_variational_real_value` déplie correctement ces deux bornes
dans `EReal` pour produire le réel `M ≥ 0`.

Pour toute suite divergente de la classe, la borne inférieure G037 donne
éventuellement `b ≤ gap` pour chaque `b < M`. Dans
`gh_class_gap_tendsto_of_eventual_upper`, le choix intermédiaire entre `a`
et `M` établit la condition inférieure de convergence; la condition
supérieure découle de l’hypothèse d’upper bound avec `ε = b-M`. Cette étape
n’utilise aucun cluster préalablement choisi et ne transforme pas seulement
une assertion de liminf en convergence.

## Vérification du transfert d’énergie et de la récupération supérieure

Pour un tenseur faisable `B` d’énergie finie, la densité rationnelle G039
fournit des tenseurs rationnels `Bₙ` dans la même fibre affine exacte, avec les mêmes
cellules nulles et `Bₙ → B`. Sur les cellules positives, le nombre de
coordonnées est fini; on peut donc choisir `εₙ → 0` avec
`Bₙ(e) ≥ (1-εₙ) B(e)` partout. Les cellules nulles satisfont aussi cette
inégalité par conservation exacte du support. Comme la forme de graphe est
une somme de termes quadratiques non négatifs pondérés par les cellules,
`Q_{Bₙ}(x) ≥ (1-εₙ) Q_B(x)` pour chaque potentiel centré `x`. Le lemme G038
`ig_energy_quadratic_domination_bound` transfère alors la borne de supremum
par le facteur `1/(1-εₙ)`. Le terme linéaire est préservé par la
renormalisation du potentiel de test exposée dans ce lemme. La semi-continuité
inférieure de l’énergie et cette majoration donnent la convergence `EReal`.
Cette route n’exige ni positivité simultanée sur toutes les données réelles,
ni finitude universelle de l’énergie.

Pour l’upper bound, `gh_ig_positive_rational_energy_approx` part du véritable
minimiseur `B` d’énergie finie. Il le mélange avec une référence faisable
positive sur les cellules dominantes, puis rationalise dans la fibre exacte.
Le contrôle du mélange suit de `Q_{(1-η)B+ηB₀} ≥ (1-η)Q_B`; la positivité de
la référence est requise seulement sur le support dominant. Le résultat est
une cible rationnelle faisable, uniformément positive sur ces cellules et
d’énergie au plus `M+τ`. Il ne requiert pas que la référence ait une énergie
finie.

`gh_uniform_class_seed_rational_recovery` applique cette cible à la graine
effective, et produit des tenseurs naturels à toute taille assez grande de
la classe, avec le même profil `δ` et un décalage cellulaire borné par une
constante uniforme. La graine n’est pas traitée comme minimiseur. La borne
normique `gh_norm_eventual_upper_from_positive_limit`, sous sa condition
explicite `T=2 → layerRemainder>0`, transforme l’énergie en majoration
éventuelle du coût du tenseur récupéré. La comparaison au vrai minimum entier
donne l’upper bound du gap. Le même `P` est déjà fixé avant `s`, `δ`, `B` et
la suite `q`.

## Branche exceptionnelle et limites de portée

La séparation des cas est exhaustive : si la condition régulière échoue,
`T=2` et `layerRemainder=0`. Dans ce cas, l’identité exacte entre minima
entier et relaxé à toute taille positive rend le gap exactement nul. Le long
d’une suite divergente, le résultat inférieur G037 force alors le minimum
variationnel ensemencé à zéro. La preuve ne réclame pas la coercivité absente
dans ce format.

La revue ne trouve pas de défaut dans les quantificateurs ni dans le raccord
inférieur/supérieur des deux branches. Le terminal ne classe pas les noyaux
singuliers, ne construit pas de pseudo-inverse, n’établit pas les conséquences
opérationnelles ou causales de FCL-075, et ne ferme pas FCL-073 causal ni le
goal global. Ces éléments restent ouverts. Une limite le long de tailles
arbitraires sans restriction de classe demanderait en plus de traiter
l’éventuelle différence entre les constantes `M` des résidus.

## État de compilation observé

Sans relancer Lean, j’ai comparé le source actif et son instantané archivé :
ils ont tous deux l’empreinte SHA-256
`92036a96dbe6728c25e10b559c992ed3f9e731372a34e884733f48746ae35cf4`.
`class_limit_scope.md` cite cette empreinte pour la source compilée; je ne lui
attribue pas cette empreinte comme empreinte propre de la note. Le JSON de
l’essai final archivé enregistre un code retour `0`, un journal vide,
`source_unchanged_during_compilation=true` et 3,02 secondes d’exécution.
Cela confirme l’enregistrement local de la compilation de cette source
précise; cette contre-revue n’est pas une nouvelle compilation ni un audit
indépendant des résultats antérieurs.
