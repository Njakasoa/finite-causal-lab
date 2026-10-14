# Construction entière du profil GH fini

Source gelée : `formal/degree_six/DegreeSix/GeneralTensorGHIntegerConstruction.lean`, SHA-256 `fc86dcb3c42afedbb82dfa55c5571e4845b23191bae07b990f2c7aec79f6b38b`. Dernier essai : `construction_attempt_1791893115307563574_DegreeSix_GeneralTensorGHIntegerConstruction.json`, code de retour 0, journal vide, 20,94 s. Les 12 essais du module, y compris les échecs, conservent chacun la source, le journal et le JSON. Aucun `sorry`, `admit`, `axiom` ou `native_decide` dans cette source.

Sous `m,T ≥ 2`, `q ≥ 1`, `0 < r < m`, les deux hypothèses sont exactement

* `T*r ∣ finiteGHK m T r q * finiteGHA m T r q` ;
* `T*(m-r) ∣ (T-finiteGHK m T r q)*finiteGHA m T r q`.

`finite_gh_natural_degrees` extrait de ces divisibilités deux degrés naturels `u,v`, prouve `u ≤ q+1`, `v ≤ q` et `r*u+(m-r)*v=finiteGHA`. Les identités de masse et d'incidence de `GeneralTensorGHFiniteMasses` donnent les sommes par mode et le moment haut requis. `GeneralCP.central_realizable_iff` **construit** alors les tenseurs naturels des couches `k` et `k+1`, avec marges et supports exacts. Ce n'est pas une hypothèse de réalisabilité.

`finite_gh_integer_construct_profile` somme ces deux couches en un `IntegerTensor m T`, prouve son appartenance à `integerDomain m T q r`, puis le profil complet `finiteGHRowLayerProfile` de son cast réel : nonnégativité, marges `q/q+1`, support adjacent, masses `a/b` et quatre degrés de couche. `finite_gh_integer_realization` applique le certificat de suffisance de G031 et prouve `norm (integerToReal A) = relaxedMinimum m T q r`. La preuve admet `finiteGHB=0`, `k=0` et `k=T-1` sans branche séparée ni hypothèse de positivité de la couche supérieure.

Portée : tenseurs finis à entrées naturelles avec modes indépendants et leur norme variationnelle GH. Ce résultat établit la suffisance des deux divisibilités pour l'atteinte entière. La nécessité est dans le module distinct `GeneralTensorGHIntegerArithmetic` ; l'équivalence et la comparaison des minima appartiennent au wrapper du parent. Aucun énoncé causal, IG asymptotique, ni propriété opérationnelle de mémoire n'est déduit ici. L'antériorité des résultats reste non auditée.
