# Portée — quotient GH scalaire centré

Le module `DegreeSix.GeneralTensorGHScalarSecondOrderBound` suppose
`m,T≥2`, `0<r<m` et `q≥2mT`. L'indice et les masses GH sont les vrais
paramètres stabilisés du minimum relaxé : `k=floor(Tr/m)`, reste `h=Tr mod m`,
`a+b=mq+r` et `b=hq+r(T−k)`. Le quotient `finiteGHScalar` conserve les deux
couches et le dénominateur `(m−r)+r z^T`; les cas `h=0`, `k=0` et `k=T−1`
sont inclus. Les puissances et masses sont réelles dans les estimations, avec
des égalités issues des comptes naturels exacts.

`finite_gh_centered_numerator_identity` est algébrique pour tout incrément
réel `d`, sans racine. Le numérateur soustrait la ligne de base `q+r/m` ;
son reste cubique reçoit une borne absolue de l'ordre `q⁻²` pour
`d=y/q`, `0≤y≤1`. La perturbation du dénominateur est
`Δ=mr((1+y/q)^T−1)≥0`, et l'identité de fractions compare ce **numérateur
centré** au polynôme `scalarStableParabola`. Le théorème public
`finite_gh_centered_quotient_error hm hT hr hrm hq y hy0 hy1` prouve
exactement

```text
|finiteGHScalar m T r q (1+y/q) − q − r/m
  − scalarStableParabola m T r y/(m²q)| ≤ 14 T⁴ 4^T/q².
```

Cette borne est uniforme sur l'intervalle fermé `y∈[0,1]` et ne présume
aucune stationnarité. Elle utilise les bornes de puissances et de variance
du module racine déjà compilé, ainsi que le module cubique. L'assemblage
avec la racine positive construite et la correction moyenne, puis le
théorème terminal sur `relaxedMinimum`, appartient au module distinct
`GeneralTensorGHScalarCompletion` et n'est pas affirmé par le présent
certificat. Aucune conclusion causale, entière ou de nouveauté historique
n'est déduite ici.

Compilation locale sous le verrou `/tmp/finite_causal_lab_lean.lock`,
Lean 4.34.1/mathlib épinglé, deux threads, timeout 540 s par essai. Le
résultat accepté
`scalar_attempt_1791912208734284444_DegreeSix_GeneralTensorGHScalarSecondOrderBound`
a `returncode=0`, un journal vide et `source_unchanged_during_compilation=true`.
Empreinte SHA256 de la source :
`a03f1f96c4adb5450e6e1ede5aeb7675d9a382b6ae543e0b68928728ece9c33d`.
Les sources, journaux et paramètres de chaque essai, échecs compris, sont
conservés localement. Il s'agit d'une formalisation compilée du quotient,
distincte du plan analytique et des consultations Claude archivées.
