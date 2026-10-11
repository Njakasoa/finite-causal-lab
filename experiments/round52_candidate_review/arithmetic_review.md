# Contre-revue AR52 — favorable

Lecture intégrale de `proofs/canonical_profile_congruences.md` et de
`experiments/round52_arithmetic/realization.py`, 11 octobre2026.

Les congruences proviennent exactement de
fL={2(cQ−r)/(3l)}, fH={(cQ−r)/(3r)}. La positivité des huit populations
place3a−s et3b+s strictement entre0 et leur module ; aucune ambiguïté de
partie fractionnaire ne subsiste. Pour s=+1, J=3b+1 donne deux modes à b
et un à b+1 ; pour s=−1, J=3b−1 donne deux modes à b et un à b−1.
Avec K=a+b, les populations basses sont bien a,a,a−s. Le raccord à PB
est donc correct pour les deux signes.

La résolution de dQ=e(modN) par gcd puis la combinaison CRT généralisée
sont correctes, y compris lorsque le module réduit vaut1. Le filtre
2rn=a−2b−s(modl) est présenté seulement comme nécessaire ; l'algorithme
conserve la seconde condition cQ−r=A0, ce qui évite un faux critère suffisant.

Contrôles directs de raccord :

- (6,10,3,1,+1) donne Q=7(mod9), Q=7(mod15), donc Q=7(mod45).
- (4,7,2,1,+1) impose2Q=19(mod12), impossible par parité.
- (5,8,3,1,+1) donne Q=6(mod15), Q=6(mod12), donc Q=6(mod60).

Le contrôle indépendant root de1376profils et79392résidus est cohérent
avec le théorème universel ; son énumération finie ne remplace pas la
preuve de congruences. Aucune conclusion énergétique ne découle du seul
critère AR52. Pour le témoin D6, une graine entière q97 et un incrément45
sont construits séparément par le contrôleur de cette revue.
