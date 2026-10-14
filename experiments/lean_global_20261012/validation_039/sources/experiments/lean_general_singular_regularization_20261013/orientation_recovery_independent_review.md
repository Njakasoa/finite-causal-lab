# Contre-revue indépendante — transport, orientation canonique et récupération

## Sources et vérification des snapshots

J’ai relu les cinq interfaces de transport et de récupération. Les SHA-256
des sources actives correspondent aux essais finaux archivés :

| Module | SHA-256 source finale | Essai final |
|---|---|---|
| `GeneralTensorIGOrientationData` | `a4216f51d250ae89b0aa724072adf659d1792724aa41f7b278419633f8c1c197` | `orientation_attempt_1791923113110200860`, rc=0 |
| `GeneralTensorIGOrientationTransport` | `713c02787e557f201f18b6eab4986daf6facfcdffeb982f29518d007ccd3146e` | `orientation_attempt_1791923204415656004`, rc=0 |
| `GeneralTensorIGCanonicalOrientation` | `0f7399d7459a25395206e0a04da0a0f99fe89e03e3373ade4fa3bfe97dbed0a0` | `canonical_orientation_attempt_1791923491326491938`, rc=0 |
| `GeneralTensorIGOrientedIncrement` | `25e0b1db25e3c65be78ec45a69f0e34213164b48d5a7e559c2ee7b41cfc6fa3d` | `oriented_increment_attempt_1791923904483245084`, rc=0 |
| `GeneralTensorIGOrientedRecovery` | `67a28d793dd7edbc1bf2eb8b3730be39d9058e6e6692f6ee7256e62a340cd1d0` | `oriented_recovery_attempt_1791924176181573052`, rc=0 |

Pour chacun, l’archive indique `source_unchanged_during_compilation=true` et
un journal vide. Les tentatives antérieures, y compris les échecs, restent
archivées. Le contrôle statique du générateur confirme que `δ_centered` est
capturé et que les 22 théorèmes d’OrientationData sont tous recensés, dont
les dix déclarations avec attribut `@[simp]` inline.

## Portée mathématique vérifiée

Les permutations agissent indépendamment sur les labels de chaque mode, avec
la convention de préimage déjà utilisée par `cellRelabel`, `permuteTensor`
et `relabelPotential`. Les identités compilées transportent dans les deux
sens domaines entiers et relaxés, marges, couches, degrés, centrage, tests,
objectifs, énergies étendues et graine structurée de classe. Les égalités
d’énergie restent valables à `+∞`. Il n’y a ni symétrie entre modes postulée,
ni hypothèse de support connexe, ni hypothèse de coercivité. Le transport
conserve une graine fournie et sa classe ; il n’en crée pas pour un profil
sans témoin entier.

La canonicalisation construit, séparément dans chaque mode, une permutation
entre les fibres booléennes `high=true/false` de même cardinalité. Elle
prouve l’égalité `relabelHigh σ high = fun _ => hcanon`, puis utilise les
permutations inverses pour ramener les références et incréments canoniques à
l’orientation demandée. `ig_high_set_exists` fournit ensuite un groupe commun
de taille `r` depuis `r≤m`. Ainsi, pour `m,T≥2` et `0<r<m`, le terminal
uniforme choisit un seul `P>0` avant de quantifier sur `q₀`, l’orientation, la
graine et la cible. `P` est suffisant, pas déclaré minimal ; l’incrément
naturel est construit pour chaque orientation par transport.

La récupération exige explicitement `q₀≥2mT`, un tenseur naturel `A₀` dans
le domaine avec `ghMinimizerStructure`, et une cible `B` qui satisfait toute
la faisabilité IG pour la même orientation et est rationnelle cellule par
cellule. Elle construit l’incrément associé au témoin canonique, puis efface
les dénominateurs de `B` pour obtenir un second incrément entier. Pour
`qₙ=igRecoveryIndex q₀ P n`, elle préserve exactement les marges, le support
GH et le profil centré de `A₀`; les cellules normalisées tendent vers `B`.
La somme finie des bornes par cellule donne un `C≥0` unique pour tous `n` et
toutes les cellules, et chaque `q≥q₀` dans la même classe modulo `P` est
couverte.

`ghMinimizerStructure` ne formalise ici que cardinalités hautes, marges et
support ; la preuve ne dit donc pas que `A₀` ou les tenseurs récupérés
minimisent l’énergie. Elle ne construit pas de graine, ne prouve pas la
densité des cibles rationnelles, ne couvre pas les cibles irrationnelles et
ne donne ni `limsup` du vrai minimum ni convergence de sa valeur. Les
obligations historiques et FCL-073/FCL-075 restent ouvertes. Aucun audit de
nouveauté n’est fait. Le rejeu et le contrôle global G038 restent à effectuer.
