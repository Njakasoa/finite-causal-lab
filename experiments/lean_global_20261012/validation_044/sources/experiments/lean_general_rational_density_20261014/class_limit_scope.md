# Portée de la limite variationnelle entière par classe

`GeneralTensorGHClassLimit.lean` compile avec le helper du lot, code retour
zéro, journal final vide et source inchangée. SHA-256 final :
`92036a96dbe6728c25e10b559c992ed3f9e731372a34e884733f48746ae35cf4`.
Les neuf essais, y compris les échecs intermédiaires, restent archivés avec
instantanés, journaux et JSON.

Le terminal `gh_global_class_variational_limit` traite chaque format fixé
`m,T≥2`, `0<r<m`. Il choisit d'abord une borne `D≥0` et la même famille
finie de profils de G037 pour toutes les classes, puis une période `P>0`.
Pour chaque `s<P`, il fournit une orientation `high`, un profil `δ`, un
tenseur IG faisable `B` et un réel `M≥0` tels que la graine `high,δ` soit
réellement réalisée dans cette classe et
`ghClassVariationalMinimum = igProfileEnergyGeneral B δ scalarRootSlope = M`
dans `EReal`. Le minimum variationnel de la classe est donc fini **et
atteint**, malgré les fibres vides qui valent `+∞` dans sa définition.
Pour toute suite `q_n→∞` éventuellement congrue à `s` modulo `P`, le vrai
gap entier `q_n³(integerMinimum−relaxedMinimum)` converge vers `M`.

La preuve régulière construit à partir du minimiseur variationnel une cible
rationnelle positive sur les cellules dominantes, puis des tenseurs naturels
de profil exactement constant à toutes les grandes tailles de la classe.
Elle applique la majoration de la vraie norme et la borne inférieure G037.
Pour `T=2` et reste nul, l'égalité exacte des minima entier et relaxé donne
une limite de classe nulle et force le minimum variationnel à zéro, sans
employer la coercivité absente dans ce format.

La période est une période valide, sans assertion de minimalité. Le résultat
ne classifie ni tous les noyaux singuliers ni les classes à constante
strictement positive ; il ne construit pas de pseudo-inverse. Il n'établit
aucun énoncé causal ou historique général et ne revendique aucune nouveauté
sans audit distinct des textes primaires proches.
