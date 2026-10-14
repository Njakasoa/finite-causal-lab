# Étape suivante GH.4 : construire la racine positive — note de travail, 13 octobre 2026

Cette note est une **analyse préparatoire non compilée**. Je n'ai créé ni
modifié de source Lean et n'ai lancé aucune expérience. Elle vise le
paramètre `z` encore fourni en hypothèse à
`GeneralTensor.two_layer_norm_eq_scalar` et
`GeneralTensor.exists_gh_reference_norm` dans
`formal/degree_six/DegreeSix/GeneralTensorScalarReference.lean`. Elle ne
prouve ni le minimum global de la relaxation IG, ni la classification des
minimiseurs, ni une formule de succès causal pour tous `m,T`.

## Hypothèses et équation exacte

Noter `l = lowSize high`, `r = highSize high`. Le noyau scalaire du module
existant porte sur `T ≥ 2`, `l>0`, `r>0`, `k<T`, deux masses naturelles
`a,b` et la fonction réelle polynomiale

\[
 F(z)=l\,[ka+(k+1)bz]
      -r z^T[(T-k)a+(T-k-1)bz].
\]

L'hypothèse `hstationary` existante est exactement `F(z)=0` (à réécrire
par `sub_eq_zero`). Les soustractions `T-k-1` sont **réelles** dans
l'équation Lean ; `k<T` garantit qu'elles sont non négatives et permet le
cas d'égalité `k=T−1`. Pour un lemme d'existence indépendant de `q`, les
hypothèses suffisantes sont `0<a` et `0<F(1)` en plus des précédentes ;
`b:ℕ` est automatiquement non négatif. Il faut conserver `hF1` dans ce
lemme générique : des masses naturelles arbitraires n'impliquent pas que
la racine soit supérieure à 1. Les masses **pertinentes GH** déchargeront
`hF1` avec leurs deux identités de conservation.

Dans GH.2, `m≥2`, `T≥2`, `q≥1`, `0<r<m`, `l=m-r`,
`n=mq+r`, `H=r(q+1)`, `k=⌊TH/n⌋`, `b=TH-kn`, `a=n-b`.
On a `H<n`, donc `k<T`, et la division euclidienne donne `0≤b<n`,
donc `a>0`. Même si `b=0`, les identités

\[
 a+b=n,\qquad ka+(k+1)b=TH=T r(q+1)
\]

impliquent exactement

\[
 F(1)=l\,TH-r(Tn-TH)=Tlr>0.
\]

Dans le **régime stable déjà formalisé** (`q≥2mT`), prendre
`k = GeneralPopulation.IG.layerIndex m T r = Tr/m`, puis
`a = finiteLowerMass m T r q` et
`b = finiteUpperMass m T r q`. Les lemmes existants
`finite_layer_mass_sum`, `finite_high_incidence_identity`,
`low_size_real`, `layer_index_lt` et `finite_layer_masses_natural`
fournissent les identités ci-dessus, `k<T` et les témoins naturels.
`finite_layer_masses_nonnegative` donne seulement `a,b≥0` : le pont à
ajouter doit démontrer **`a>0`**. Directement,
`a≥q-rT>0` puisque `m-layerRemainder≥1`, `q≥2mT` et `r<m`.
On a même `b>0`, car
`b=layerRemainder·q+r(T-k)` et `r>0`, `T-k≥1`.
Ces preuves de positivité n'imposent ni `k>0` ni `k<T−1`.

## Signe à droite avec une borne finie uniforme

Il n'est pas nécessaire de formaliser une limite en `+∞` ou de calculer
le degré du polynôme. Pour `z≥1`, `T≥2`, `k<T`, `a>0` et `b≥0`, on a

\[
 ka+(k+1)bz \le T(a+b)z,
\qquad (T-k)a+(T-k-1)bz\ge a,
\qquad z^T\ge z^2.
\]

Ainsi `F(z) ≤ z[lT(a+b)-ra z]`. Avec `a,b,l,r,T` naturels et
`r,a≥1`, choisir le **nombre réel explicite**

\[
 M=1+lT(a+b)>1.
\]

Alors `raM≥M>lT(a+b)`, donc `F(M)<0`. Cette borne fonctionne telle
quelle lorsque `k=T−1` : le coefficient de `bz^(T+1)` est alors nul,
mais le terme `-ra z^T` suffit. Elle fonctionne aussi pour `b=0`.
Pour un lemme aux masses réelles strictement positives, prendre plutôt
`M=1+lT(a+b)/(ra)` ; le cas naturel évite une division supplémentaire.

L'expression `F` est continue par les opérations algébriques et la
puissance naturelle. Sur `[1,M]`, on a `F(1)>0>F(M)` ; le théorème des
valeurs intermédiaires construit `z∈[1,M]` avec `F(z)=0`. Comme
`F(1)≠0`, ce `z` satisfait **`1<z≤M`**. On récupère ainsi la racine
positive exigée par `exists_gh_reference_norm`, sans la supposer et sans
raisonnement sur un maximum numérique.

## Extrémités et dégénérescences à conserver explicitement

- `k=0` : `F(0)=0`, donc un TVI sur `[0,M]` serait insuffisant ; il pourrait
  rendre la racine parasite `0`. Pour `z>0`,
  `F(z)=z[lb-rz^(T-1)(Ta+(T-1)bz)]`. Dans GH.2, `b>0` lorsque `k=0`
  puisque `TH=b>0`. L'intervalle `[1,M]` contourne entièrement la racine
  nulle et fournit `z>1`.
- `k=T−1` : `T-k-1=0`, donc le terme de degré `T+1` disparaît.
  L'argument de signe doit utiliser `a>0`, et non une hypothèse sur ce
  coefficient dominant. L'équation est
  `l[(T−1)a+Tbz]=rz^T a`; le même `M` fonctionne.
- `b=0` : ce cas **peut se produire** à `q` fini (par exemple
  `m=5,r=2,T=4,q=2`, donnant `k=2,a=12,b=0`). Alors
  `z^T=lk/[r(T-k)]`; `F(1)>0` impose `k>0` et un rapport supérieur à 1.
  Il ne faut pas exiger `b>0` dans le lemme générique. Le régime
  `q≥2mT` possède néanmoins `b>0`.
- `a=0` : l'argument uniforme échoue réellement ; à `k=T−1` et `b>0`,
  `F(z)=lTb z>0` pour tout `z>0`, donc aucune racine positive.
  `a=b=0` donne `F≡0` et détruit toute unicité. Le pont GH fournit `a>0`.
- `T=1` : GH est hors domaine. Pour ses masses formelles `k=0`,
  `a=lq`, `b=r(q+1)`, on obtient `F(z)=lr z>0`, donc aucun optimum
  intérieur ; l'exposant `T≥2` est indispensable au signe à droite.
  De même, `r=0`, `l=0` ou `m=0` ne sont pas des cas IG.

## Interfaces Mathlib locales examinées et découpage Lean proposé

`Mathlib/Topology/Order/IntermediateValue.lean` fournit
`intermediate_value_Icc' hab hc hz` : `hab : 1≤M`,
`hc : ContinuousOn F (Set.Icc 1 M)` et
`hz : 0∈Set.Icc (F M) (F 1)` donnent directement
`⟨z, z∈Icc 1 M, F z=0⟩`. Le module compilé
`DegreeSix/ScalarMaximum.lean`, théorème `scalar_root_exists`, est un
exemple local de cette application et de l'exclusion de l'extrémité 1.
`fun_prop` établit `Continuous F`, donc `Continuous.continuousOn` donne
`hc`. `pow_le_pow_right₀ (show 1≤M) (show 2≤T)` fournit
`M²≤M^T` ; `one_le_pow₀` est aussi disponible.

Une alternative asymptotique existe dans
`Mathlib/Analysis/Polynomial/Basic.lean` :
`Polynomial.tendsto_atBot_of_leadingCoeff_nonpos`. Elle exigerait la
construction d'un `Polynomial ℝ` et un calcul de degré distinct lorsque
`k=T−1` ou `b=0`. La borne `M` évite ces branchements et donne un
intervalle fini réutilisable. Pour une étape ultérieure d'unicité,
`one_div_lt_one_div_of_lt` et `pow_lt_pow_left₀` sont disponibles : sur
`z>0`, l'équation se réécrit

\[
 l\left(\frac{ka}{z^T}+
          \frac{(k+1)b}{z^{T-1}}\right)
   =r[(T-k)a+(T-k-1)bz].
\]

Le membre gauche est strictement décroissant si `k a>0` ou `b>0`, ce
que `F(1)>0` impose dans le régime considéré ; le droit est croissant.
C'est une voie formalisable vers l'unicité, distincte de la seule
existence demandée ici. Elle traite `k=0` par le terme en `b/z^(T-1)`
et `k=T−1` par le terme en `a/z^T`.

Après le gel G029, l'étape Lean recommandée est un **nouveau module**
important `GeneralTensorGHRoot` (nom à coordonner) qui : (1) définit
`F` avec la normalisation exacte de `GeneralTensorScalarReference` ;
(2) prouve le lemme générique `a>0 ∧ F(1)>0 → ∃z>1, F(z)=0` via
la borne `M` et le TVI ; (3) décharge `a>0,F(1)>0` depuis les masses
IG finies et leurs témoins naturels à `q≥2mT` ; (4) passe ce `z` au
théorème **déjà compilé** `exists_gh_reference_norm`.
L'unicité, la réduction globale de tous les couplages relaxés et le
traitement entier asymptotique restent des obligations séparées.
