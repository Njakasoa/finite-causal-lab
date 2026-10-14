# Portée — reste cubique scalaire

Le module `DegreeSix.GeneralTensorScalarCubicRemainder` définit exactement
`scalarCubicRemainder n d = (1+d)^n − 1 − nd − n(n−1)d²/2` pour `n : ℕ` et
`d : ℝ`. Sa récurrence algébrique vaut pour tout `d`, des deux signes. Pour
`|d| ≤ 1`, Lean prouve la borne bilatérale
`|scalarCubicRemainder n d| ≤ n³ 2^n |d|³`, y compris `n=0` et les
extrémités `d=−1,1`. Aucune hypothèse de racine ou de stationnarité n'entre
dans ce module.

La compilation locale archivée
`scalar_attempt_1791909950818559737_DegreeSix_GeneralTensorScalarCubicRemainder`
a `returncode=0`, un journal vide et `source_unchanged_during_compilation=true`.
Empreinte SHA256 de la source :
`b9bcb1abbeb6c926b6b5a99a8a2d53841ca794318afd42381d621186b4419022`.
Les essais antérieurs, y compris les échecs, restent archivés dans le même lot.
Ce lemme exact est une brique de l'expansion scalaire GH ; il n'établit ni
l'expansion du vrai minimum, ni une affirmation d'antériorité.
