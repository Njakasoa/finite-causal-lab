# Portée du minorant variationnel global par classe

`GeneralTensorGHClassVariationalLower.lean` compile avec code 0, journal strictement vide et source inchangée, SHA-256 `012b959e4fff1f43c97761ae6d65380fde2f3cda0b0e26ac08c0d69bb38eddd7`. Le helper G037 a archivé cette tentative sous verrou partagé, avec source, journal et JSON. Le module importe les versions compilées de `GeneralTensorGHClassLiminf.lean` (SHA `ac8405ce804e90eb1efde35dbb5fa78bbcefb3d075c6a8a3971ab052937b5e8f`) et `GeneralTensorGHClassEnergyAttainment.lean` (SHA `350b85963cd5eaf68037d500aaabae41df27573fabd461728c996cbac671a7ea`).

`gh_global_class_variational_lower` choisit **une seule** borne `D≥0` et un contrat `ghUniformMinimizerProfileFamily m T r D` avant de quantifier sur les classes arithmétiques. La famille `centeredLayerProfileFamily m T r D` est finie, indépendamment de la classe et de la suite. Pour **chaque** `P>0` et `s<P`, `gh_class_seed_feasible_energy_bounded_on_ray` construit de vrais minimiseurs le long de `s+Pn`, extrait une paire `(high,δ)` avec graine naturelle effective dans cette classe et un tenseur `B` admissible, d'énergie finie. `gh_class_variational_finite_minimum_attained` livre alors une paire ensemencée et un tenseur qui atteignent exactement `ghClassVariationalMinimum m T r P s D`, avec `0≤minimum≤(L:EReal)` pour un réel `L`. Ni minimum de classe, ni graine, ni limite n'est une hypothèse.

Pour **toute** suite `q_n→∞` telle que `q_n mod P=s` éventuellement, le théorème établit le minorant exact en réels étendus

```
ghClassVariationalMinimum m T r P s D ≤
  Filter.liminf (fun n => (ghScaledIntegerGap m T r (q n) : EReal)) atTop.
```

Il donne aussi la version opérationnelle : pour tout `b:ℝ` avec `(b:EReal)<minimum`, l'inégalité `b≤ghScaledIntegerGap m T r (q n)` vaut éventuellement. Le gap est celui de la **vraie** norme minimum entière moins `relaxedMinimum`, à l'échelle `q³`. Les orientations hautes restent indépendantes entre modes ; aucune cellule strictement positive ni connexité du tenseur limite n'est requise. Le cas `T=2,m=2r` est inclus. Ce résultat ne fournit aucun limsup, aucune récupération entière de tous les couples admissibles, ni limite complète par classe ; ces obligations FCL-075 restent séparées.
