# Sources locales de la carte GH.5 et responsabilités séparées

Cette session de manuscrit ne modifie aucune source Lean ni aucun certificat G031. La version 0.8 cite neuf nouveaux noms Lean confirmés par `validation_032/verification.json`, en plus des 67 noms préservés de 0.7 :

- `GeneralTensorGHIntegerDomain.lean` : `integer_domain_finite`, `integer_minimum_attained`. Ce module et sa note `experiments/lean_general_gh_integer_20261013/integer_domain_scope.md` sont compilés localement et gelés, source SHA-256 `298a7aa8c96f17ff874ece1f9911c640573a49af8f1b712b958d1d80f3db9109`.
- `GeneralTensorGHIntegerArithmetic.lean` : `finite_gh_integer_minimizer_divisibilities`, `finite_gh_integer_attainment_necessary`, `finite_gh_binary_integer_criterion_iff`. Cette dernière spécialise le critère à `m=2,r=1` et `T ∣ n*k*(k+1)` pour `T≥2,q≥1`. Source gelée SHA-256 `6670499067479db481052e23dd7e26505ac5e71db904766f3034721825114e55`, incluse dans G032.
- `GeneralTensorGHIntegerConstruction.lean` : `finite_gh_integer_realization`. La réalisation naturelle et ses cas dégénérés figurent dans G032.
- `GeneralTensorGHIntegerMinimum.lean` : `finite_gh_integer_attainment_iff`, `finite_gh_integer_minimum_eq_iff`, `finite_gh_integer_gap_pos_iff`. Ces wrappers d'assemblage sont audités dans G032.
- Le module d'audit G032 et ses générateurs fournissent les axiomes, empreintes et compteurs globaux; ils ne sont jamais remplacés par cette note documentaire. Le rapport accepté est SHA-256 `8fdc96e4abe0cfba4f24ad331280fa93b836b7e2ca84d981e807cea3a1de1392`.

Les auteurs des autres modules gardent leurs fichiers distincts. Cette session ne compile ni ne corrige leurs sources et n'infère aucun résultat opérationnel des seules preuves tensorielles.
