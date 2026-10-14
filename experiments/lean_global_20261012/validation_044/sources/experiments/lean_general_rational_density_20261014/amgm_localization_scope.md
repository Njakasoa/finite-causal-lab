# Portée du défaut AM–GM et de la localisation des amplitudes

Les deux nouveaux modules `GeneralTensorAMGMDefect` et
`GeneralTensorGHAmplitudeLocalization` compilent avec le helper du lot,
code retour zéro, journaux finaux vides et sources inchangées. SHA-256 des
sources : `0fd084c1ea447b135fa4d87bf430beaf3815c4ad514aeba122bc78183651b716`
et `f9967bf1b7006a3448c7618b8638dd108fa75a6dfd7db7b1362a93342863ee8e`.
Les trois essais AM–GM et les dix-neuf essais de localisation, dont les échecs,
sont conservés en instantanés, journaux et JSON dans ce lot.

Le premier module majore la somme des différences carrées des racines des
puissances par le défaut AM–GM multilineaire, cellule par cellule. Les
amplitudes peuvent être nulles ; aucune borne supérieure de rapport ni
strict positivité n'est supposée. Il transporte ensuite la majoration à une
énergie pondérée sur un support choisi.

Le second module construit la permutation canonique des orientations hautes
indépendantes selon le mode et applique le Poincaré de couche G033 au support
GH central dominant. Sous activité strictement positive des seules cellules
dominantes, il borne la distance quadratique d'un **vrai** maximiseur à la
racine scalaire GH par le carré du résidu. L'identité exacte du résidu et la
borne du profil centré donnent, pour des marges naturelles et un profil
borné, une borne uniforme de `q^4 * squaredDisplacement`. Si le tenseur
normalisé est proche cellule par cellule d'une limite `B` strictement positive
sur ce support, l'activité dominante est dérivée. `B` peut être nulle hors
du support. La variante `T=2` avec reste nul est exclue par l'hypothèse
explicite `T = 2 → 0 < remainder`; le noyau exceptionnel y empêche cette
coercivité globale.

Il ne s'agit pas encore d'un limsup de la vraie norme : la représentation
normalisée du maximiseur et la compacité des potentiels inverses sont des
obligations séparées. Le présent travail est une formalisation compilée des
inégalités indiquées, sans affirmation d'antériorité scientifique nouvelle ;
un audit des textes primaires reste nécessaire pour une telle affirmation.
