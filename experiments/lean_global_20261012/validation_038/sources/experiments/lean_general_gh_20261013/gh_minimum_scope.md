# Minimum GH réel à marges entières — portée compilée

13 octobre 2026. Le module gelé `DegreeSix.GeneralTensorGHMinimum`
porte sur la norme `DegreeSix.GeneralTensor.norm` du tenseur à `T`
modes **indépendants**, sur le domaine des vecteurs non négatifs de norme
`ℓ_T` égale à un, bords inclus. Les paramètres du théorème principal sont
`2 ≤ m`, `2 ≤ T`, `1 ≤ q`, `0 < r < m` et `n=m*q+r`.

## Domaine, candidat et borne universelle

`relaxedDomain m T q r` exige des entrées réelles non négatives, une
masse `n` et **toutes** les marges à un indice égales à des naturels.
`two_level_margins_mem_relaxed` vérifie directement l'appartenance du
candidat aux contraintes de masse et de marge. La construction importée
`finite_gh_cp_reference` obtient d'abord deux calendriers entiers par
`GeneralCP.exists_two_layers`, puis divise leurs tenseurs d'incidence par
`S=T*lowSize*highSize`. Le tenseur final est donc réel rationnel et
admissible à la relaxation ; il n'est pas affirmé entier. Ses marges sont
exactement `q` ou `q+1`, ses masses de couches sont

`a=n-(T*r*(q+1) % n)`, `b=T*r*(q+1) % n`, `k=T*r*(q+1) / n`,

avec `a+b=n` et `k*a+(k+1)*b=T*r*(q+1)`. La possibilité `b=0` est incluse.
La racine `z>1` est construite par `finite_gh_root`, sans hypothèse de
stationnarité injectée dans le théorème du candidat. Les quatre degrés
par couche et l'équation GH.4 donnent la **vraie norme**, via
`two_layer_norm_eq_scalar` et `weighted_norm_le`, et pas seulement la
valeur d'un vecteur test.

`finite_gh_relaxed_minimum` prouve `IsMinOn norm (relaxedDomain m T q r) A`
pour ce candidat et `relaxedMinimum m T q r = norm A`. Pour chaque
concurrent `B` de la relaxation, la preuve extrait ses marges naturelles,
sa masse et sa positivité, puis applique `integral_margins_scalar_lower`
avec `z≥1`. Cette borne s'applique à **tous** les profils de marges
entières, sans équilibre, symétrie, support en deux couches ou ensemble
haut commun présupposés. `finite_gh_relaxed_minimum_eq_scalar_sup` identifie
en outre ce minimum au supremum de `finiteGHScalar m T r q w` pour
`w>0`; le supremum est atteint par `z>1`.

`finite_ig_gh_relaxed_minimum` reste un énoncé parallèle au seuil stable
`2*m*T≤q`. La version `finite_gh_relaxed_minimum` couvre déjà **tout**
`q≥1` aux autres hypothèses affichées et permet `b=0`. Le lemme antérieur
`relaxed_minimum_attained` prouve séparément l'existence d'un minimum par
compacité, même avant la formule explicite.

## Frontières exactes

Ce module établit la **valeur et l'atteinte du minimum réel à marges
entières** de GH.1 et la formule scalaire de GH.3 sous les hypothèses
ci-dessus. Il ne classe pas **tous** les minimiseurs de GH.1 ; le lemme
de mélange donne seulement l'existence d'un minimiseur équilibré. Il ne
prouve ni le critère entier GH.5, ni l'optimum entier dans les classes
obstructives, ni le raccord asymptotique IG, ni la traduction complète
vers le succès robuste du protocole. `gh_root_unique_positive`, dans
`GeneralTensorGHRoot`, porte sur l'unicité de la racine positive sous les
hypothèses de masses ; cette unicité n'est pas répétée dans la signature
du théorème du minimum. La priorité ou nouveauté de ces résultats reste
non établie sans audit précis des textes primaires proches.

## Provenance de compilation

`GeneralTensorGHMinimum.lean` : SHA-256
`b613d77e20b53d44c24c0036c355d3a467aff096a2f0636caf4995a032d7e6eb`.
Dernier essai :
`minimum_attempt_1791887772399284330_DegreeSix_GeneralTensorGHMinimum.json`
dans ce dossier ; code retour `0`, journal vide (SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`),
snapshot identique à la source, `lake env lean -j2 -T4000000 -o`, délai
540 s. Les six essais sont conservés en triplets `.lean`, `.log`, `.json`,
dont trois échecs de mise au point. Le module n'emploie ni `sorry`, ni
`admit`, ni `native_decide`, ni axiome nouveau. Le certificat global G030
est préparé séparément par le responsable du lot ; cette note n'en
anticipe pas le résultat.
