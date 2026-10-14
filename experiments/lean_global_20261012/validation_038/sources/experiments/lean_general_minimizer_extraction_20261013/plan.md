# Plan du lot G037 — extraction des minimiseurs et borne de classe

## Point de départ gelé

Le lot préserve G036 à partir de `validation_036/verification.json` (735 entrées, 395 modules compilés, 2 538 déclarations auditées), ainsi que l’intégrité finale G036 et les artefacts des manuscrits antérieurs : 24 fichiers et 110 artefacts de vérification. Il conserve également les 43 générateurs antérieurs, les 4 976 fichiers protégés, les 9 dépendances Lean et le générateur PB gelé G028. Le nouveau certificat attendu est `validation_037`.

## Sources et contrôle Lean

Le générateur d’audit fixe explicitement l’ordre topologique des 14 modules G037. Il extrait les noms publics `theorem` et `lemma`, vérifie les imports dans cet ordre et produit l’audit `GeneralMinimizerExtractionAudit`. Le total attendu est de 38 nouveaux énoncés publics, soit 410 modules et 2 576 déclarations audités après préservation de G036.

Le vérificateur G037 reprend le mécanisme de G036 : il contrôle l’intégrité des instantanés antérieurs et des dépendances, compare les anciens générateurs au certificat antérieur et à leur source gelée PB G028, archive chaque essai Lean avec sa source, son journal et ses métadonnées, puis vérifie les empreintes et l’audit d’axiomes. L’acceptation des sources actives exige un code retour nul, une source inchangée pendant la compilation, une empreinte égale à la source active et un journal sans avertissement ni erreur. Les essais échoués et expirés restent conservés. La relecture indépendante `--check validation_037` ne doit pas recompiler les sources.

Ordre de finalisation, après revue des scripts par le responsable du dépôt : générer puis compiler l’audit ; exécuter `prepare_scope.py` pour enregistrer le manifeste de tous les essais et les empreintes des notes ; faire examiner `scope.json` ; enfin lancer le rejeu complet une fois et vérifier son certificat en mode lecture seule. Ce plan ne déclenche aucune de ces commandes.

## Résultat formalisé et quantificateurs

Pour `m,T ≥ 2` et `0 < r < m`, les preuves extraient des suites arbitraires de véritables minimiseurs entiers lorsque leurs tailles naturelles tendent vers l’infini. Une seule constante `D` et une famille finie de profils centrés sont fixées uniformément avant le choix d’une période `P`, d’un résidu `s` ou d’une suite de minimiseurs. L’extraction fournit une sous-suite stricte avec orientation fixe, profil dans cette famille, tenseur-limite GH/IG faisable, et un cluster fini du déficit minimisé.

Pour chaque `P > 0` et `s < P`, l’extraction depuis de véritables minimiseurs prouve la non-vacuité de la classe et fournit un candidat d’énergie finie. Le prédicat de graine lui-même exige seulement un témoin entier naturel structuré GH avec le profil centré correspondant ; le témoin n’a pas à être minimiseur. Le minimum variationnel de classe, défini sur ces couples orientation/profil effectivement semés et leurs tenseurs limites faisables, est fini et atteint. Pour toute suite `qₙ → ∞` finalement congrue à `s` modulo `P`, ce minimum est inférieur ou égal au `liminf` étendu-réel du déficit entier mis à l’échelle ; toute borne réelle strictement inférieure au minimum borne éventuellement le déficit de la suite.

La preuve ne fournit ni `limsup`, ni récupération, ni limite complète par classe. Elle ne s'étend pas à tous les profils abstraits ou simplement faisables : le prédicat de classe exige un témoin naturel entier de structure GH et de profil centré, mais ce témoin n'a pas à être minimiseur. La non-vacuité de chaque classe et son candidat d’énergie finie sont, eux, établis par extraction de véritables minimiseurs. Les obligations FCL‑073 causales et FCL‑075 générales demeurent ouvertes, notamment la récupération de tous les profils, la densité rationnelle et la régularisation générale, les questions d’orientation et de périodicité, les conséquences D6 et l’audit des textes primaires.

## Notes incluses dans la revue

Le gel de portée doit inclure les revues et notes de périmètre existantes du lot, la note `notes/global_class_lower_plan.md`, `sol_variational_liminf_review.md`, `final_minimizer_extraction_review.md` et le présent `plan.md`. `notes/session.md` reste un journal mutable et n’est pas une entrée gelée.
