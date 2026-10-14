# G036 — extension singularité et borne de liminf

Ce lot formalise le test d’amplitude normalisé et la borne inférieure de l’énergie singulière au moyen de 13 modules Lean, suivis de l’audit `GeneralSingularIGLiminfAudit`. Les sources et signatures finales sont fixées; les essais de preuve ont leurs archives locales. Les scripts de scope et de replay sont préparés mais restent en attente de l’inspection et du signal du responsable du dépôt. Aucun statut PASS G036 n’est encore revendiqué.

## Baseline et intégrité

Le lot repart de `validation_035` : 695 entrées de source, 381 modules compilés, 2456 déclarations auditées et 20 artefacts de manuscrit. La validation prévue est `validation_036`. Le contrôle conservera les 4976 fichiers protégés, les neuf dépendances Lean, le snapshot PB figé en G028 et les 42 générateurs antérieurs; le générateur d’audit G036 porte le total à 43.

Les essais de compilation seront tous archivés, y compris les échecs et expirations. Une source ne sera admise que si son SHA correspond à la source active, si `source_unchanged_during_compilation` vaut vrai, si le code retour est zéro et si le journal ne contient ni avertissement ni erreur. La revue indépendante et les notes figées seront également hashées. Le vérificateur `--check validation_036` sera en lecture seule; le replay global attend le signal explicite du responsable.

## Ordre final des modules

La séquence des 13 modules suit les imports Lean et les dépendances mathématiques :

1. `GeneralTensorAmplitudeTestData`, `GeneralTensorAmplitudeCentering` et `GeneralTensorFiniteProductExpansion` fixent les tests, leur centrage exact et le développement fini du produit.
2. `GeneralTensorAmplitudeRawLimit`, `GeneralTensorAmplitudeNormalization` et `GeneralTensorAmplitudeNormalizedLimit` établissent la limite normalisée pour chaque test centré fixé.
3. `GeneralTensorAmplitudeEnergy` et `GeneralTensorIGEnergyCoordinates` définissent et relient l’énergie étendue aux coordonnées du profil.
4. `GeneralTensorSingularIGLiminf` formalise le test universel, la borne de chaque valeur d’adhérence finie et la divergence lorsque l’énergie vaut (+infty).
5. `GeneralTensorGHLimitTensorData` établit les propriétés non négatives, les marges unitaires et le support central du tenseur limite.
6. `GeneralTensorGHAmplitudeBridge` établit les limites scalaires, le produit pondéré, l’évaluation exacte et le résidu GH à partir des identités et profils obtenus.
7. `GeneralTensorGHLimitLayerData` dérive ensuite les masses, degrés inférieurs et contraintes du profil limite; il importe les deux modules GH précédents.
8. `GeneralTensorGHSingularIGLiminf` relie conditionnellement les suites GH structurées aux théorèmes singuliers. Ses signatures finales fixent une orientation `high` le long du filtre et supposent explicitement la convergence cellule par cellule `A/q → B` ainsi que la convergence du profil centré. Elles ne prouvent ni existence/compacité de ces limites ni extraction d’une orientation constante pour une suite arbitraire dont l’orientation varie.

Le générateur d’audit vérifie cet ordre topologique avant de créer ou contrôler l’audit.

## Portée mathématique

Les modules compilés affirment, sous les hypothèses exactes de leurs théorèmes, la limite de l’amplitude normalisée pour chaque test centré fixé, une borne inférieure de l’énergie pour toute valeur d’adhérence finie du gap mis à l’échelle, puis la divergence du gap lorsque l’énergie étendue est infinie. La certification globale G036 doit encore confirmer la préservation et l’audit transitif. Le lot ne donne pas de borne supérieure pour l’énergie finie ni de limite complète dans ce régime.

Le raccord GH ne sera déclaré achevé que dans sa portée conditionnelle exacte : profil `high` fixe, structure entière éventuelle, limites cellule par cellule et limite du profil centrée posées comme hypothèses, avec évaluation et résidu identifiés par les constantes exactes. Les limites abstraites seules ne constituent pas ce raccord. Ce résultat ne prouve ni existence de ces limites, ni compacité d’une suite de minimiseurs, ni extraction d’une orientation constante quand `high` varie.

Le lot ne ferme ni FCL-073 ni FCL-075 ni le goal général. Les obligations causales et opérationnelles, la borne supérieure singulière à énergie finie, les autres obligations historiques et l’audit de littérature primaire restent ouvertes. Aucune nouveauté n’est revendiquée.

## Vérifications attendues

Après inspection du responsable : préparer le scope et le manifeste de toutes les tentatives; générer puis compiler l’audit des déclarations; préserver les artefacts G035; contrôler le replay G036 avec les contraintes de SHA, journaux, axiomes et dépendances; enfin effectuer une vérification indépendante en mode `--check validation_036`. Ces étapes ne sont pas exécutées par cette note.
