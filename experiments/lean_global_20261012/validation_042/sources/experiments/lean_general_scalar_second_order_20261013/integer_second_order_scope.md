# Portée — expansion du minimum entier GH

Module neuf : `formal/degree_six/DegreeSix/GeneralTensorGHIntegerSecondOrderBound.lean`.
SHA-256 final : `296b903c25115c3a85690c90b1a241d57f4a5be93d86eecd9a523e3362030e62`.

Pour `m,T≥2`, `0<r<m`, le centre commun est

```text
E(q)=q+r/m+scalarMeanCorrection(m,T,r)/q.
```

Le lemme `second_order_bound_transfer` est purement algébrique : si `q≥1`, `C≥0`, `0≤M−L≤C/q³` et `|L−E|≤K/q²`, alors `|M−E|≤(K+C)/q²`. Son application au vrai minimum entier utilise `finite_gh_eventual_integer_upper` de G033, qui donne `C≥0` et un seuil `Q₀` dépendant du format, puis la borne scalaire relaxée pour `q≥2mT`. Le seuil entier est `max Q₀ (2mT)` et le coefficient explicite de la partie scalaire est `19m²T⁸4^T`; le `C` ajouté est celui du majorant entier G033. L'exception matricielle `T=2,m=2r` est déjà traitée dans G033 par égalité exacte des valeurs.

Les théorèmes de limites emploient un filtre arbitraire `l` et toute fonction `q : ι→ℕ` telle que `Tendsto q l atTop`. Ils déduisent sans hypothèse de convergence préalable

```text
q·(relaxedMinimum(m,T,q,r)−q−r/m) → scalarMeanCorrection(m,T,r),
q·(integerMinimum(m,T,q,r)−q−r/m) → scalarMeanCorrection(m,T,r).
```

Le domaine entier contient tous les tenseurs à cellules naturelles et de masse `mq+r`. La relaxation contient tous les tenseurs réels non négatifs de cette masse dont chaque marge à un indice est naturelle. La norme est le vrai supremum sur T vecteurs indépendants non négatifs de norme ℓT unitaire, bords inclus. Aucun support central, équilibre des marges, symétrie, connexité ou stationnarité n’est imposé initialement aux compétiteurs. Le résultat porte sur les **valeurs minimales** ; il ne prouve ni convergence des minimiseurs comme tenseurs, ni coefficient IG de l'écart `q³(M−λ)`, ni limite énergétique sur les supports singuliers, ni pont causal général. L'identification de `scalarMeanCorrection` avec le cas D6 est dans `GeneralTensorScalarParameters`.

Deux tentatives `integer_attempt_*` sont archivées : un échec initial dû au théorème scalaire alors absent, puis un succès après import de `GeneralTensorGHScalarCompletion`. Le dernier essai a code 0, journal vide, source inchangée durant la compilation et empreinte ci-dessus. Tous les essais utilisent le verrou partagé, `compile.py`, `-j2`, timeout 540 secondes, instantané source, journal et JSON. Aucun `sorry`, `admit`, axiome nouveau ou `native_decide`. Aucun ancien module G033/G034, registre, STATE ou goal n'est modifié par ce lot.
