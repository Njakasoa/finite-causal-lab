# FCL-073 — portée du réseau des profils centrés

Les modules `GeneralTensorCenteredProfileLattice.lean` et
`GeneralTensorFiniteLayerProfiles.lean` ont été compilés localement avec
Lean 4.34.1, deux threads, `timeout=540`, sous le verrou partagé. Les
snapshots, journaux et rapports JSON de **tous** les essais, y compris les
échecs, sont dans ce répertoire. Les derniers journaux des deux modules sont
vides : zéro avertissement et zéro erreur.

Pour chaque format `m,T,r`, on prend le dénominateur fixe
`L = T*r*(m-r)`. Pour un vrai tenseur naturel `A`, un entier `q` et une
orientation `high : Fin T → Fin m → Bool` arbitraire (donc propre à chaque
mode), `centeredLayerNumerator` est une table d'entiers calculée avec les
vrais degrés naturels de la couche `finiteGHK` et la vraie masse
`finiteGHA`. Sous `T>0`, `r>0`, `r<m`, Lean prouve coordonnée par coordonnée

`centeredLayerDeviation r q A high t i =
  (centeredLayerNumerator r q A high t i : ℝ) / L`.

Les deux valeurs GH de la couche basse sont exactement
`k*a/(T*r)` côté haut et `(T-k)*a/(T*(m-r))` côté bas, avec les
soustractions naturelles finies justifiées. Les formules GH de la couche
supérieure sont raccordées aux marges `q/q+1`. Si les vraies marges sont
`q/q+1` et le support se limite à `k,k+1`, son écart supérieur est l'opposé
de l'écart inférieur à chaque sommet. Si chaque ensemble haut a cardinal
`r` et la masse de la couche basse vaut `a`, la somme des écarts inférieurs
est nulle dans **chaque mode**.

Pour toute borne réelle uniforme `D`, la famille
`centeredLayerProfileFamily m T r D` est finie et ne dépend pas de `q`.
Tout vrai profil de degrés dont `|δ_{t,i}| ≤ D` appartient à cette famille.
La finitude vaut pour les tables **centrées** ; ni le nombre des tenseurs
réalisant une table ni les degrés absolus croissant avec `q` ne sont bornés.
Le rattachement inconditionnel de tous les minimiseurs à une borne `D`
relève du module de borne uniforme du lot parallèle ; il n'est pas affirmé
par ces deux seuls modules.

Cette vérification est une formalisation compilée d'une implication
arithmétique et de finitude. Elle n'établit aucune priorité historique ni
classification des normes dans une même famille de profils. L'audit précis
des textes primaires proches reste ouvert.
