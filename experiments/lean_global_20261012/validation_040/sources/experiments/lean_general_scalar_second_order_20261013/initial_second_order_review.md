# Contre-revue initiale — expansion scalaire de second ordre

Date : 13 octobre 2026. Cette note porte sur le plan `experiments/claude_general_ig_20261013_128k/second_order_implementation_plan.md`, les interfaces Lean existantes qu’il cite et le contrôle des constantes proposées. Elle ne constitue pas une preuve compilée. Aucune compilation ni inférence n’a été lancée.

## État de la baseline

Le SHA-256 de `registry_before.json` est `4c30c9e6b4a2b29046f96e4e6b0435d81705e82181d999444dc41381440fa0d9`, égal au SHA inscrit dans `baseline.json`; son contenu est identique à `reports/claims.json` au moment de la revue. La baseline référence 666 entrées, 373 modules compilés, 2414 déclarations auditées et 18 artefacts de manuscrit préservés. La note et les artefacts gelés G034, manuscrit 0.10 et politique Claude n’ont pas été modifiés.

## Hypothèses et identités à conserver dans les futurs énoncés

Fixer des entiers `m,T ≥ 2`, `0 < r < m` et `q ≥ 2mT`. Poser

```text
k = layerIndex m T r,   h = layerRemainder m T r,   l = m-r,
Tr = mk+h,               b0 = r(T-k),               C0 = T r l,
V = scalarVarianceNumerator m T r = T C0-h(m-h).
```

Par `finite_gh_index_stabilizes` et `finite_gh_upper_mass_stabilizes`, les couches du profil GH fini sont bien `k` et `k+1`, avec `b=hq+b0` et `a+b=mq+r`. Ces stabilisations sont exactes sous `q≥2mT`, y compris lorsque `h=0`, `k=0` ou `k=T-1`.

Les noms déjà définis ont une normalisation importante : `scalarRootSlope=C0/V` et `scalarMeanCorrection=C0²/(2m²V)`. En effet `scalarFirstDerivative=C0/m²` et `scalarVariance=V/m²`. Le futur énoncé de valeur doit donc comparer `relaxedMinimum` à `q+r/m+scalarMeanCorrection/q`, avec le signe **plus**.

Pour la racine, les hypothèses ne peuvent pas être remplacées par « toute racine positive » : il faut une racine GH vérifiant la stationnarité et l’égalité à la vraie valeur relaxée. Le théorème existant `finite_gh_quantitative_root` donne un tel témoin et `1<z<1+1/q`; le wrapper `finiteGHPositiveRoot` en conserve explicitement les propriétés. Le contrôle de pente ne vaut que pour ce témoin de minimum.

## Vérification de (A) et de l’erreur de racine

Avec `d=z-1`, `w=z^T`, `E2=w-1-Td`, l’identité géométrique compilée donne exactement

```text
C0 = C0 q(w-1) + b d [r w(T-k-1)-l(k+1)].
```

Comme `r(T-k-1)-l(k+1)=h-m`, en séparant `w-1` et en utilisant `V=T C0-h(m-h)`, on obtient bien

```text
V qd-C0 = -C0 q E2 + (m-h)b0 d-r(T-k-1)b d(w-1).
```

Les signes et facteurs sont cohérents avec `finite_gh_root_geometric_identity`; aucun lemme d’interface de G033 n’a besoin d’être modifié. Pour `0<d<1/q` et `z≤2`, les estimations proposées sont valides : `0≤E2≤T²2^T d²`, `0≤w-1≤T2^T d`, `C0≤m²T`, `b0≤mT`, `b≤mq+mT`. Les trois termes sont majorés respectivement par

```text
m²T³2^T/q,
m²T/q,
m²T²(T+1)2^T/q.
```

Pour `T≥2`, leur somme est au plus `3m²T³2^T/q`. La borne `V≥m` est justifiée : `V=mS` avec `S` entier positif; la positivité est déjà prouvée et couvre les cas limites. Il suit

```text
|q(z-1)-scalarRootSlope(m,T,r)| ≤ 3mT³2^T/q.
```

Ainsi la constante `Kc=3mT³2^T` est suffisante sous les hypothèses précitées. Cette étape ne donne pas à elle seule le développement de la valeur.

## Vérification de (B), du quotient et de la constante finale

Définir précisément le numérateur centré

```text
N(d)=m(a(1+d)^k+b(1+d)^(k+1))-(mq+r)(l+r(1+d)^T).
```

Alors `N(0)=0`; son coefficient linéaire est `C0`, et son coefficient en `q d²` est `-V/2`. La formule annoncée est cohérente pour tout `d` réel :

```text
N(d)=C0 d-(V/2)q d²+σ0 d²
      +m(aρk(d)+bρ(k+1)(d))-(mq+r)rρT(d),
σ0=[m k(k-1)r+2mkb0-r²T(T-1)]/2,
ρj(u)=(1+u)^j-1-ju-j(j-1)u²/2.
```

La récurrence exacte `ρ_(j+1)=(1+u)ρ_j+j(j-1)u³/2` permet bien une borne absolue pour les deux signes, par exemple `|ρj(u)|≤j³2^j|u|³` pour `|u|≤1`. Avec `0≤y≤1`, `d=y/q`, `n=mq+r≤2mq`, les estimations du plan donnent `|σ0|≤2m²T²`, un reste cubique au plus `4m²T³2^T/q²`, puis `|ε|≤6m²T³2^T/q²` pour `ε=N-P(y)/q` et `P(y)=C0y-Vy²/2`.

Le passage au quotient doit garder le centrage. En posant `D=l+r(1+d)^T`, `Δ=mr((1+d)^T-1)`, on a `mD=m²+Δ` et l’identité exacte

```text
N/(m²+Δ)-P(y)/(m²q)
  = ε/m²-NΔ/[m²(m²+Δ)].
```

Avec `0≤Δ≤m²T2^T/q` et `|N|≤7m²T³2^T/q`, cela donne une erreur au plus `13T⁴4^T/q²`, donc la constante annoncée `K2=14T⁴4^T` est valide. Il faut impérativement appeler `N` le numérateur **centré** : si l’estimation `O(q^-2)` est appliquée au numérateur brut `a z^k+b z^(k+1)`, elle est fausse.

À la vraie racine, poser `x=q(z-1)∈(0,1)`. L’identité

```text
P(x)=C0²/(2V)-V(x-C0/V)²/2
```

et la borne de pente donnent une perte d’au plus `(9/2)m²T⁸4^T/q²`. L’erreur de quotient est au plus `14T⁴4^T/q²≤14m²T⁸4^T/q²`. Leur somme est inférieure à la cible annoncée. Le théorème central, s’il compile avec toutes ces hypothèses, doit expliciter l’énoncé absolu

```text
|relaxedMinimum m T q r -
  ((q:ℝ)+(r:ℝ)/m+scalarMeanCorrection m T r/(q:ℝ))|
    ≤ 19 m² T⁸ 4^T/(q:ℝ)².
```

Les bornes sont volontairement grossières, mais je n’ai trouvé ni erreur de signe, ni facteur manquant dans (A), (B), `Kc`, `K2` ou `19m²T⁸4^T/q²` sous les hypothèses listées.

## Portée et points de vigilance

1. Les identités et estimations ci-dessus restent des obligations de preuve jusqu’à compilation des nouveaux modules; elles ne ferment pas le jalon par simple présence dans ce plan.
2. Cette expansion est scalaire, à format fini fixé `(m,T,r)` et pour `q≥2mT`. Elle ne prouve ni une borne de Taylor universelle sur les tenseurs singuliers, ni une limite inférieure singulière générale, ni le raccord causal/spectral ou l’interprétation en succès opérationnel.
3. Elle ne donne pas la limite entière ni les incréments canoniques IG. Les corollaires `κ,p*,π` doivent rester hors du premier jalon et ne peuvent entrer dans les constantes sans leurs propres lemmes compilés.
4. La correction du point Claude sur les sommes directes reste nécessaire : le contre-exemple déconnecté ne réfute pas le cas connecté d’IV.2. Cette question n’est pas une prémisse de la preuve scalaire.
5. Revue d’antériorité primaire et nouveauté demeurent non établies.

## Outil de compilation préparé

Je n’ai pas exécuté `compile.py`. Le helper archive un snapshot, mais passe ensuite le chemin source vivant à Lean et consigne seulement `source_unchanged_during_compilation`; il ne transforme pas un changement concurrent en échec lui-même. Pour attribuer un résultat à l’instantané, il faudra exiger dans la validation `returncode=0`, journal vide, et `source_unchanged_during_compilation=true` avec empreinte identique à l’instantané. Le délai de 540 secondes plus la terminaison SIGTERM de 5 secondes reste sous la limite générale de dix minutes.
