# Classification tensorielle de tous les minimiseurs GH.1 — portée compilée

13 octobre 2026. Source nouvelle et gelée :
`formal/degree_six/DegreeSix/GeneralTensorGHMinimizers.lean`, SHA-256
`1fa4f19fb885e4b6d59ec68275c34dac5bc7e9dec075377c4037864d21cd5470`.
Le théorème final est
`DegreeSix.GeneralTensor.finite_gh_all_relaxed_minimizers_iff`.

## Énoncé exact

Sous `2 ≤ m`, `2 ≤ T`, `1 ≤ q`, `0 < r` et `r < m`, pour chaque
`A : RealTensor m T`, il prouve l'équivalence entre

```text
A ∈ relaxedDomain m T q r ∧ norm A = relaxedMinimum m T q r
```

et `finiteGHRowLayerProfile m T r q A`. Le domaine à gauche contient
les tenseurs **réels non négatifs** de masse `m*q+r`, avec toutes les
marges à un indice dans `ℕ`. La norme est le vrai maximum multilineaire
sur `T` potentiels indépendants, chacun non négatif et de norme `ℓ_T`
égale à un. L'énoncé n'exige ni coefficients entiers, ni symétrie,
connexité, rang donné, ou même un ensemble haut commun aux modes.

Le profil à droite exhibe `high : Fin T → Fin m → Bool` avec exactement
`r` états hauts dans **chaque** mode. Il contient explicitement :

1. `A e ≥ 0` pour chaque cellule ; toutes les marges individuelles
   valent `q+1` du côté haut et `q` du côté bas ;
2. le support est contenu dans les couches `k` et `k+1` de
   `rowHighCount high`, où `k=finiteGHK m T r q` ; leurs masses sont
   `a=finiteGHA m T r q` et `b=finiteGHB m T r q` ;
3. pour **tout** mode et état, les quatre marges de couche valent
   respectivement `(T-k)a/(T(m-r))`, `(T-k-1)b/(T(m-r))` pour un état
   bas, et `ka/(Tr)`, `(k+1)b/(Tr)` pour un état haut.

Les dénominateurs sont non nuls sous les hypothèses ci-dessus. Les
quantificateurs portent sur **tous** les minimiseurs faisables, dans
leurs coordonnées originales ; aucune permutation commune ou réduction
à des tenseurs équilibrés n'est supposée. La réciproque donne une vraie
minimalité globale parmi tous les tenseurs de la relaxation, par le
certificat `weighted_norm_eq` et la borne scalaire G030.

## Chaîne de nécessité et bords

`all_relaxed_minimizers_scalar_structure` construit, à partir d'un
minimiseur arbitraire, les groupes hauts par mode, un `z>1` maximisant
la vraie norme, les sommes hautes exactes `r(q+1)` et le support
`k/k+1`. `finite_gh_minimizer_margin_rigidity` utilise les bornes
strictes `q<relaxedMinimum<q+1` et l'intégralité des marges pour déduire
les marges individuelles `q/q+1`. Le double comptage de la masse et des
incidences hautes donne `a,b`. La stationnarité du maximiseur positif,
puis le double comptage des incidences de chaque couche, donnent les
quatre degrés uniformes. Ces ingrédients sont des théorèmes compilés,
et le module final les raccorde sans ajouter d'hypothèse au côté gauche
de l'équivalence.

La division euclidienne définit `b` comme reste, donc `b=0` est admis.
Dans ce cas le profil conserve formellement la couche `k+1` avec masse
nulle ; la non-négativité implique qu'elle ne contient aucune cellule
positive. Le cas `k=0` est admis : le degré haut de la couche basse est
alors zéro, sans division par `k`. Le cas `k=T-1` est admis : le degré
bas de la couche haute vaut zéro. Toutes les divisions portent sur
`T`, `r` et `m-r`, strictement positifs. Aucune étape ne suppose `b>0`
ni `0<k<T-1`.

## Limites

La classification est **tensorielle** : elle porte sur le minimum réel
avec marges entières, pas sur le domaine des tenseurs à cellules
entières. Le module ne formalise pas le critère arithmétique GH.5 de
réalisation entière, le calendrier fini et le transducteur du protocole
opérationnel, ni la valeur entière dans les classes où GH.5 échoue.
Il ne conclut donc pas, à lui seul, le succès robuste exact du problème
à mémoires finies. Le régime `q=0`, `r=0`, `T<2` ou `m<2` n'est pas
inclus dans cette équivalence. La nouveauté et la priorité restent non
établies sans audit précis des textes primaires proches.

## Compilation et provenance

L'essai final
`gh_minimizers_attempt_1791890821303551902_DegreeSix_GeneralTensorGHMinimizers.{lean,log,json}`
archive la source, le journal et la commande exacte. Il a retourné
`0` en 6,689 s avec `lake env lean -j2 -T4000000 -o`, timeout 540 s,
source inchangée et journal vide. Toutes les tentatives antérieures,
y compris leurs échecs, restent sous `gh_minimizers_attempt_*` dans ce
dossier. Les compilations ont utilisé le verrou externe
`flock -w 45 /tmp/finite_causal_lab_lean.lock`. Aucun `sorry`, `admit`,
`native_decide` ou axiome nouveau n'apparaît dans la source finale.
Cette compilation du module ne revendique pas un nouveau rejeu global.
