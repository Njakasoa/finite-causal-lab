# Contre-vérification mathématique indépendante — G037

Date : 13 octobre 2026. Revue des sources Lean gelées, des scopes du lot G037 et du certificat, sans modifier ces fichiers, les preuves, le registre, `STATE.md` ni le goal.

## Contrôle indépendant

Après le signal PASS, j’ai exécuté une seule fois :

```text
python3 -B experiments/lean_general_minimizer_extraction_20261013/verify.py --check validation_037
```

Résultat : `PASS_LEAN_GENERAL_MINIMIZER_EXTRACTION_AND_CLASS_LOWER`, 410 modules, 2576 déclarations auditées, certificat SHA-256 `700daebe2146c5973f22f79c24a1a485460bfa29acb5639a509b857487ee4882`. Le SHA recalculé en lecture seule correspond à celui du signal. Le certificat rapporte 38 nouvelles déclarations, 15 modules recompilés, 395 modules G036 et 735 entrées précédentes préservés, 26 tentatives (21 réussies, 5 échouées ou expirées, 78 fichiers d’essai). Je n’ai pas relancé le vérificateur.

## Résultat mathématique confirmé

Pour `m,T ≥ 2` et `0 < r < m`, les hypothèses d’entrée de l’extraction sont bien des suites arbitraires `qₙ → ∞` de vrais minimiseurs naturels : l’appartenance au domaine et l’égalité à `integerMinimum` sont éventuelles. Ni convergence des cellules, ni convergence du gap, ni profil limite, ni orientation stabilisée ne sont supposés.

La borne de profil `D ≥ 0` et la famille finie G034 sont choisies avant les périodes, résidus et suites. Le contrôle G034 s’applique à tout vrai minimiseur assez grand et autorise des orientations hautes indépendantes dans chaque mode. La finitude de l’ensemble des orientations et celle de la famille centrée donnent une sous-suite strictement croissante à orientation et profil exactement fixes. La compacité des cellules normalisées `A/q` et du gap vrai `q³(integerMinimum − relaxedMinimum)` utilise leurs bornes uniformes ; elle produit simultanément un tenseur limite `B` et un cluster réel `L ∈ [0,C]`, sans hypothèse de limite en entrée.

Les hypothèses G036 requises pour passer à l’IG sont dérivées du domaine entier, des marges, du support GH et du profil fixé. La définition formalisée de faisabilité autorise les zéros et supports déconnectés : `B ≥ 0`, masse `m`, marges unitaires, support dans les deux couches GH et degrés exacts de la couche inférieure. Elle n’impose ni positivité stricte ni connexité. Le pont G036 construit la référence GH et établit l’énergie physique `igProfileEnergyGeneral B δ (scalarRootSlope m T r) ≤ L`, avec le gap défini par la vraie norme minimum moins le minimum relaxé.

Le domaine du minimum variationnel par classe est précisément celui décrit dans les sources : couples orientation/profil de la famille finie qui possèdent un témoin naturel `A` réellement dans le domaine entier, à une taille `q ≥ 2mT`, de résidu `q % P = s`, satisfaisant la structure GH et dont le profil centré vaut exactement `δ`; pour chaque couple, on minimise ensuite sur les tenseurs IG faisables de cette orientation. Le témoin de graine n’a pas à être minimisant. L’extraction depuis de vrais minimiseurs le long de `qₙ=s+Pn` établit cependant, pour chaque `P>0` et `s<P`, la non-vacuité effective, un candidat faisable et une énergie finie. La compacité du domaine faisable fermé et la semi-continuité inférieure EReal donnent un minimum atteint; le candidat fini place ce minimum dans `[0,L]`.

Enfin, le résultat liminf porte sur toute suite `qₙ → ∞` qui reste finalement dans la classe. La preuve construit les minimiseurs entiers, montre que tout cluster fini du gap donne une paire effectivement ensemencée et une énergie au plus le cluster, puis utilise la borne globale `[0,C]` pour transformer ce contrôle de tous les clusters en minorant éventuel. La conclusion exacte est `classMinimum ≤ liminfₙ qₙ³(M(qₙ)−λ(qₙ))`, avec sa formulation « tout réel strictement sous le minimum est finalement sous le gap ».

## Portée et limites

La conclusion est un **minorant de liminf et une atteinte finie** dans la famille uniforme de profils effectivement ensemencés, pour chaque classe arithmétique. Elle ne prouve pas le limsup, l’égalité de limite, une récupération entière de tous les profils ensemencés, la graine de tous les profils IG abstraits, la densité/régularisation rationnelle, ni un transport universel des incréments ou des orientations. Elle ne ferme donc ni FCL-075 intégral ni FCL-073 causal ; la nouveauté n’est pas établie.

J’ai relu en particulier les signatures et arguments de `GeneralTensorGHMinimizerCompactness`, `GeneralTensorGHMinimizerOrientation`, `GeneralTensorGHMinimizerExtraction`, `GeneralTensorBoundedClusterLower`, `GeneralTensorGHMinimizerIGCluster`, `GeneralTensorGHMinimizerUniformExtraction`, `GeneralTensorGHMinimizerUniformIGCluster`, `GeneralTensorGHClassVariationalData`, `GeneralTensorGHClassSeedCluster`, `GeneralTensorIGVariationalCompactness`, `GeneralTensorGHClassEnergyAttainment`, `GeneralTensorGHClassLiminf` et `GeneralTensorGHClassVariationalLower`, ainsi que le pont G036 `gh_singular_ig_finite_cluster_bound`. Les quantificateurs du théorème global gardent un seul `D` avant `∀P>0, ∀s<P` et avant les suites.

Je ne relève pas de défaut mathématique dans la portée G037 telle que formalisée et annoncée par le certificat. Cette contre-revue indépendante ne remplace ni l’audit historique des sources primaires ni les obligations explicitement laissées ouvertes.
