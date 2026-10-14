# FCL-073 — préparation du lot scalaire de second ordre après gel G034

13 octobre 2026. Cette note audite la [réponse Claude](response.md), §1 et les points de portée de §2, contre les définitions Lean actuelles. Elle ne constitue pas une formalisation Lean. Aucun module existant ni registre partagé n'est modifié dans ce jalon. Les nouveaux modules décrits ci-dessous attendent le gel et le rejeu G034 par root.

## Identités à formaliser et interfaces déjà acquises

On garde `k=layerIndex m T r`, `h=layerRemainder m T r`, `l=m-r`, `b0=r(T-k)`, `V=scalarVarianceNumerator m T r` et `C0=T*r*l`. Pour `q≥2mT`, `finite_gh_index_stabilizes` et `finite_gh_upper_mass_stabilizes` donnent exactement `finiteGHK=k` et `b=hq+b0`. Le quotient `finiteGHScalar` est bien `(a z^k+b z^(k+1))/(l+r z^T)`. `scalarRootSlope=C0/V` et `scalarMeanCorrection=C0²/(2m²V)` sont **déjà définis**, donc aucun doublon `ghVNum`, `ghC` ou `ghLambda2` n'est requis.

Le nouveau `GeneralTensorScalarRootLimit.lean` fournit déjà une racine `finiteGHPositiveRoot`, l'identité géométrique exacte `finite_gh_root_geometric_identity`, le numérateur positif et `q(z_q−1)→scalarRootSlope`. Cette limite ne donne pas à elle seule la vitesse `O(1/q)` ni l'expansion de la valeur. L'interface G033 `finite_gh_quantitative_root` donne stationnarité, vraie valeur relaxée et `1<z<1+1/q`. Tous les appels à ces données resteront explicites.

L'identité (A) de Claude est correcte. Depuis l'identité géométrique compilée, avec `d=z−1`, `w=z^T`, `E2=w−1−Td`, on obtient

```text
C0 = C0 q(w−1) + b d [r w(T−k−1) − l(k+1)].
r(T−k−1) − l(k+1) = h−m.
V = T C0 − h(m−h),       b=hq+b0.
V qd − C0 = −C0 q E2 + (m−h)b0 d − r(T−k−1)b d(w−1).
```

La deuxième ligne découle de `Tr=km+h`; la troisième est la formule existante `scalar_variance_numerator_formula`. Il n'est donc pas nécessaire de rééditer le `have hshift` privé G033 : un nouveau lemme public peut être prouvé directement à partir de l'identité géométrique.

L'identité (B) est également correcte pour tout `d` réel, sans stationnarité. En posant `n=mq+r`, `D=l+r(1+d)^T`, `N=m(a(1+d)^k+b(1+d)^(k+1))−nD` et `ρ_j(d)=(1+d)^j−1−jd−j(j−1)d²/2`, elle s'écrit

```text
N = C0 d − (V/2) qd² + σ0 d²
    + m(aρ_k(d)+bρ_(k+1)(d)) − nrρ_T(d),
σ0 = [m k(k−1)r + 2mkb0 − r²T(T−1)]/2.
```

Le coefficient linéaire est `m[ka+(k+1)b]−nrT=C0`, puisque `ka+(k+1)b=Tr(q+1)`. Le coefficient quadratique en `q` est `−V/2`. La récurrence exacte `ρ_(j+1)(u)=(1+u)ρ_j(u)+j(j−1)u³/2` donne `|ρ_j(u)|≤j³2^j|u|³` pour `|u|≤1`, y compris `u<0`.

## Audit rigoureux des constantes

Toutes les inégalités ci-dessous supposent `m,T≥2`, `0<r<m`, `q≥2mT` et, pour la racine, `1<z<1+1/q`. On a `0<d<1/q`, `z≤2`, `C0≤Tm²`, `b0≤mT`, `b≤mq+mT` et `V≥m`. La dernière minoration suit de la définition entière `V=m·S`, où `S≥1` : si `k≥1`, le premier terme de `S` est positif ; si `k=0`, alors `h=Tr>0` et le second terme est positif. Le théorème existant donne seulement `0<V` ; il faudra exporter `m≤V` dans le nouveau module.

**Borne de racine.** Bernoulli et la borne quadratique des puissances sur `[1,2]` donnent `0≤E2≤T²2^T d²` et `0≤w−1≤T2^T d`. Les trois termes du membre droit de (A) sont bornés respectivement par

```text
m²T³2^T/q,
m²T/q,
m²T²(T+1)2^T/q.
```

Dans la troisième ligne, on a utilisé `b≤mq+mT` puis `1/q²≤1/q`. Pour `T≥2`, `T³2^T+T+T²(T+1)2^T≤3T³2^T`. Ainsi `|V·q d−C0|≤3m²T³2^T/q`, puis

```text
|q(z−1) − scalarRootSlope m T r| ≤ Kc/q,
Kc = 3mT³2^T.
```

Ce contrôle vaut aussi à `h=0`, `k=0` et `k=T−1`. Il utilise la stationnarité de la **racine GH** et sa vraie valeur pour obtenir l'intervalle réciproque ; il ne suppose aucune stationnarité tensorielle générale.

**Borne du quotient.** Pour `y∈[0,1]`, poser `d=y/q`, `w=(1+d)^T`, `P(y)=C0y−Vy²/2` et `ε=N−P(y)/q`. La preuve de (B) donne `|σ0|≤2m²T²`, `n≤2mq` et

```text
|m(aρ_k+bρ_(k+1))−nrρ_T| ≤ 4m²T³2^T/q²,
|ε| ≤ 6m²T³2^T/q².
```

Comme `0≤V≤m²T²` et `T≤T²/2`, on a `|P(y)|≤m²T²`, donc `|N|≤7m²T³2^T/q`. Écrire `mD=m²+Δ` donne `0≤Δ=mr(w−1)≤m²T2^T/q`. L'identité de fractions exacte est

```text
N/(m²+Δ) − P(y)/(m²q)
  = ε/m² − NΔ/[m²(m²+Δ)].
```

Le premier terme vaut au plus `6T³2^T/q²`; le second au plus `7T⁴4^T/q²`. Puisque `T³2^T≤T⁴4^T`, cela donne `13T⁴4^T/q²`, donc valide la constante annoncée `K2=14T⁴4^T`. **Précision obligatoire :** le `Num` de la « correction de dénominateur » de Claude doit être ce `N` *centré*. Pris comme le numérateur brut `a z^k+b z^(k+1)`, l'estimation en `O(q^-2)` serait fausse. La formule en fractions ci-dessus lève l'ambiguïté.

**Borne de la valeur.** À `y=x=q(z−1)∈(0,1)`, l'identité `P(x)=C0²/(2V)−V(x−C0/V)²/2` est exacte. Comme `V≤m²T²`, la perte du carré est au plus `T²Kc²/(2q³)≤(9/2)m²T⁸4^T/q²`. L'erreur du quotient est au plus `14T⁴4^T/q²≤14m²T⁸4^T/q²`. Leur somme est inférieure à `19m²T⁸4^T/q²`. La constante `Kλ=19m²T⁸4^T` est donc valide, bien que grossière.

Les corollaires `p*`, `π_j`, `κ_q` et `λ/q` sont plausibles mais **ne font pas partie du premier jalon de compilation**. En particulier `j` doit être précisé (`0≤j≤T`) et la borne annoncée pour `κ_q` requiert l'auxiliaire `scalarRootSlope≤1` ainsi que `z^k/D≤1` ; ces faits doivent être prouvés, non implicites dans les constantes. La borne `|λ/q−1|≤2/q` suit déjà des bornes G033 plus fortes.

## Correction de portée sur la connexité

Le point R1 de Claude affirme que IV.19–22 réfuterait l'extension à une limite `B` « simplement connexe ». C'est **incorrect**. Dans [IV §7](../../proofs/integer_gap_variational_construction.md), chaque composante `B2` est connexe et satisfait IV.2 ; la limite de la somme directe `B2⊕B2` du contre-exemple est **déconnectée**. IV.22 réfute l'égalité déduite de la seule orthogonalité au noyau pour une limite réductible. Il ne réfute pas IV.2, qui suppose `B` connexe, ni IG.15 sous ses véritables hypothèses. Le futur lot scalaire n'a besoin d'aucune assertion sur IV.2.

Les pistes « infimum au lieu de minimum », « éviter le pseudo-inverse » et « profils éventuellement infinis » de Claude peuvent simplifier une étape de preuve. Elles ne suppriment ni l'atteinte du minimum, ni les formulations à profil fini, ni les autres cibles FCL075. Les anciens lemmes `private` G033 restent inchangés ; les interfaces publiques nécessaires seront redémontrées dans de nouveaux modules.

## Ordre précis du futur lot Lean

Créer **après le signal de root** un nouveau lot d'expériences avec helper de compilation à instantanés, verrou partagé, JSON et journaux, puis uniquement de nouveaux modules :

1. `GeneralTensorGHRootSecondOrderBound.lean`, important `GeneralTensorScalarRootLimit`. Ajouter des lemmes publics de puissances sur `[1,2]`, `m≤scalarVarianceNumerator`, l'identité de pente, (A) issue de `finite_gh_root_geometric_identity`, et `finite_gh_root_scaled_error_bound` sous `q≥2mT` avec `hroot` et `hvalue` explicites. Donner aussi un wrapper pour `finiteGHPositiveRoot`.
2. `GeneralTensorGHScalarSecondOrderBound.lean`, important le premier. Définir `scalarCubicRemainder`, prouver la récurrence et la borne pour les deux signes, (B) pour tout `d`, puis la borne uniforme du quotient pour `0≤y≤1`. Conclure `finite_gh_relaxed_second_order_bound` pour la vraie valeur `relaxedMinimum`, avec coefficient **existant** `scalarMeanCorrection` et constante `19m²T⁸4^T/q²`. Ajouter si utile le wrapper du choix canonique.
3. Après compilation des deux théorèmes centraux, ouvrir un module neuf distinct pour les corollaires `κ,p*,π` requis par IG, en prouvant leurs constantes au lieu de les importer comme hypothèses. Aucune expansion de λ ne sera déclarée acquise avant la compilation sans avertissement du module 2.

Les signatures devront conserver `m,T≥2`, `0<r<m`, `q≥2mT` et la vraie racine GH ; aucun `sorry`, `admit`, axiome nouveau ou `native_decide`. Aucune modification G033, G034, registre, STATE ou goal dans ce lot préparatoire.
