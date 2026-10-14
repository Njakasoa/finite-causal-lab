# GH.4 — existence et unicité de la racine positive compilées

13 octobre 2026. Nouveau module uniquement :
`formal/degree_six/DegreeSix/GeneralTensorGHRoot.lean`, SHA-256 final
`7aa1756f5cd70658e8dee69cd6aa85b98faadd16c3da29fd467e854c16ae5754`.
Le fichier importe `GeneralTensorScalarReference` gelé, sans le modifier.

## Énoncés effectivement formalisés

Dans `DegreeSix.GeneralTensor`, la définition publique
`ghStationarity (T k l r a b : ℕ) (z : ℝ)` est **exactement**

\[
 l\,[ka+(k+1)bz]
 -r z^T[(T-k)a+(T-k-1)bz].
\]

Tous les coefficients et soustractions sont calculés dans `ℝ` après
conversion des six paramètres naturels ; seul l'exposant `T` reste
naturel. Elle est la différence des deux membres de GH.4 du texte
`proofs/general_horizon_integer_margins.md`, avec `l` états bas,
`r` états hauts, masses des couches `k` et `k+1` respectivement `a,b`.

`gh_root_exists_gt_one` suppose `2≤T`, `k<T`, `0<l`, `0<r`, `0<a` et
`0<ghStationarity T k l r a b 1`. Il conclut
`∃ z : ℝ, 1<z ∧ ghStationarity T k l r a b z=0`.
Le paramètre naturel `b` peut être nul. L'inégalité à `z=1` est une
**hypothèse explicite** du lemme général ; elle ne vaut pas pour des
masses arbitraires. Le module de masses IG distinct peut la décharger
par les identités de conservation des vraies masses finies.

`gh_root_unique_positive` prend les mêmes hypothèses structurelles
`2≤T`, `k<T`, `0<l`, `0<r`, `0<a`, puis deux nombres réels `x,y>0`
satisfaisant chacun `ghStationarity ... = 0`. Il conclut `x=y`,
sans exiger le signe en 1. Ensemble, les deux théorèmes donnent une
unique racine positive dans le régime où `F(1)>0` est établi.

## Preuves et cas de bord

Pour `z≥1`, la preuve majore la partie positive par
`lT(a+b)z`, minore la partie soustraite par `ra z²` puisque
`T≥2` et `T-k≥1`, puis choisit la borne finie
`M=1+lT(a+b)`. Les comptes naturels `r,a≥1` donnent `ra≥1` ; ainsi
`F(M)<0`, tandis que `F(1)>0` est supposé. La continuité polynomiale
et `intermediate_value_Icc'` sur `[1,M]` produisent `F(z)=0` ; le
signe strict en 1 force `z>1`. Aucun résultat asymptotique sur un
polynôme ni aucune valeur de racine n'est admis en prémisse.

L'unicité est prouvée sans dérivation ni règle de Descartes. Pour
`0<x<y`, écrire `N(z)=ka+(k+1)bz` et
`D(z)=(T-k)a+(T-k-1)bz`. On a
`xN(y)≤yN(x)`, `D(x)>0`, `D(x)≤D(y)`, et
`yx^T<xy^T` car `T−1>0`. Si `F(x)=0`, ces inégalités donnent
strictement `F(y)<0`, donc `y` ne peut être une seconde racine.

Les trois bords annoncés sont couverts sans branche spéciale :

- `k=0` : `F(0)=0` peut être une racine de bord parasite ; la preuve
  travaille sur `[1,M]` et donne `z>1`.
- `k=T−1` : le coefficient de `bz^(T+1)` s'annule, mais le terme
  `-ra z^T` suffit au signe négatif de `F(M)`.
- `b=0` : les mêmes preuves fonctionnent lorsque `F(1)>0`. La masse
  inférieure `a>0` reste essentielle ; avec `a=0`, il peut ne pas y
  avoir de racine positive.

`T=1`, `m=0`, `r=0` et `l=0` restent hors du régime IG visé.
Le module ne conclut ni le minimum de la relaxation tensorielle sur
**tous** les tenseurs admissibles, ni la structure des minimiseurs,
ni un résultat d'atteinte entière. Le certificat de norme réelle du
tenseur à deux couches appartient déjà à
`GeneralTensorScalarReference.exists_gh_reference_norm` lorsqu'on lui
fournit cette racine ; son raccord aux masses IG finies est traité
dans le module distinct `GeneralTensorGHMasses`.

## Validation reproductible

Chaque tentative de compilation a été exécutée localement sous le
verrou partagé, avec `lean -j2`, limite de 540 secondes, et snapshot
source, journal et JSON dans cette session. La commande était :

```bash
flock -w45 /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_gh_20261013/compile.py DegreeSix.GeneralTensorGHRoot --tag gh_root
```

Les cinq essais `gh_root_attempt_*.{lean,log,json}` restent archivés :
deux diagnostics de développement (casts et inégalités), deux succès
intermédiaires dont un avertissement de paramètre inutilisé, puis le
succès final. Le dernier JSON est
`gh_root_attempt_1791887397114522262_DegreeSix_GeneralTensorGHRoot.json` :
code retour 0, `source_unchanged_during_compilation=true`, durée
12,44 secondes, et journal **vide** de SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Le snapshot `.lean` du même préfixe porte exactement le SHA de la source
active. Le module ne contient ni `sorry`, ni `admit`, ni déclaration
`axiom`. Aucun ancien module G029, manuscrit, registre ou autre source
du dépôt n'a été modifié par ce travail.
