# Contre-revue indépendante de la borne scalaire GH

Source relue en lecture seule :
`formal/degree_six/DegreeSix/GeneralTensorScalarLower.lean`, SHA-256
`951166d2bec158c22c7ca11b7ad97a85338f491cdc6870f57f85fb824e6f1869`.
L'archive `scalar_lower_attempt_1791887294278524546_DegreeSix_GeneralTensorScalarLower.json`
atteste un retour Lean nul et un journal vide pour cette empreinte. Je n'ai
modifié aucune source et n'ai lancé aucune recompilation pour cette revue.

## Sélection des `r` marges

`exists_high_subset` part, dans **un mode donné**, de vrais entiers naturels
`d i` de somme `mq+r`. Si au moins `r` marges valent au moins `q+1`, il en
choisit `r`. Sinon il inclut toutes ces grandes marges dans un sous-ensemble
de cardinal `r` ; chaque marge restante à l'extérieur vaut au plus `q`.
La masse extérieure est alors au plus `(m-r)q`, donc la masse intérieure au
moins `r(q+1)`. Les deux cas couvrent aussi les égalités et ne demandent
aucun profil équilibré, ni ordre particulier des cellules. L'hypothèse
`r≤m` est explicite. Dans `integral_margins_scalar_lower`, le choix est fait
séparément pour chaque `t : Fin T`, à partir des entiers extraits de
`hints`; `sum_margins` et `hmass` justifient la même somme `mq+r` dans chaque
mode.

## Test de la vraie norme

`rowScalarPotential` autorise un ensemble haut différent à chaque mode.
`row_scalar_mem` vérifie la normalisation `∑ᵢ x_{t,i}^T=1` mode par mode,
avec coordonnées non négatives. Comme chaque ensemble haut a cardinal `r`,
`row_scalar_product` calcule réellement le produit des `T` amplitudes
indépendantes : pour une cellule `e`, c'est `z^(rowHighCount high e)` divisé
par le **même** dénominateur `(m-r)+r z^T`. Le dénominateur est strictement
positif pour `m,T>0` et `z>0`, y compris aux cas limites `r=0` ou `r=m`.
`row_scalar_test_le_norm` applique ensuite `evaluate_le_norm` à ce potentiel
admissible. Le `norm` utilisé est bien le supremum de la forme multilineaire
sur le produit des boules positives `ℓ_T`, avec un vecteur distinct par mode ;
aucune diagonalisation, symétrie du tenseur ou symétrie d'un maximiseur
n'entre dans cette étape.

`row_high_moment` est le changement exact d'ordre des sommes : la somme
pondérée des nombres de coordonnées hautes des cellules égale la somme des
marges sélectionnées dans tous les modes. Les choix précédents donnent donc
au moins `Tr(q+1)`. Pour `z≥1`, `power_chord_lower` place la corde entre
les puissances des couches adjacentes `k,k+1` sous chaque puissance entière,
y compris pour une couche en dessous de `k`. `weighted_chord_lower` multiplie
par les cellules non négatives ; sa pente non négative rend l'inégalité de
moment orientée dans le bon sens. Les égalités `a+b=mq+r` et
`ka+(k+1)b=Tr(q+1)` fournissent exactement l'ordonnée et l'abscisse de
cette corde. Division par le dénominateur positif puis test admissible donnent
`integral_margins_scalar_lower` pour **tout** tenseur non négatif à marges
entières naturelles et masse `mq+r`.

## Portée et conclusion

Je n'ai trouvé ni choix caché d'un même ensemble haut dans tous les modes,
ni restriction implicite à un test diagonal ou à un tenseur symétrique. La
borne compilée est ponctuelle pour `z≥1` et suppose la non-négativité du
tenseur, l'intégralité naturelle de toutes ses marges, `m,T>0`, `r≤m`, la
masse `mq+r` et les deux égalités sur `a,b,k`. À elle seule, elle ne construit
ni ces masses, ni une racine GH.4, ni un minimiseur. Ces objets sont raccordés
séparément dans les modules GH finis et du minimum relaxé. Aucune conclusion
sur la structure des minimisateurs entiers à petit `q` n'en découle.
