# Audit formel Lean — `openai/math`

Date : 2026-10-11. Source locale lue en lecture seule, commit `fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb` (`git status --short` vide). Cet audit porte sur des sources et configurations ciblées ; je n’ai ni compilé ni exécuté le dépôt.

## Résultat utile au labo

Le patron réutilisable le plus concret est un certificat PSD fini à données rationnelles. Dans `OAI/Analysis/LaughlinFock/LDL.lean:27-50`, `rational_ldl_posSemidef` déduit la semi-définie-positivité complexe de l’identité rationnelle

\[
M=L\,\operatorname{diag}(d)\,L^{\mathsf T},\qquad d_i\ge 0.
\]

Le lemme ne demande ni que `L` soit triangulaire ni que `M` soit inversible ; des pivots nuls sont admis. `Certificate16.lean:239-266` instancie ce schéma : l’identité matricielle est vérifiée par `decide +kernel` (l. 252-254), les signes des pivots par `fin_cases` et `norm_num` (l. 256-258), puis `integer_certificate_16` applique le lemme générique. Les zéros dans la liste `fourPivotData_16` sont explicites (`Certificate16Data.lean:50`). Le théorème `Main.lean:69-72` utilise ensuite les certificats pour établir le résultat asymptotique `thm_fock`.

C’est un patron de preuve exacte pour une obligation matricielle, pas un résultat sur IG, les noyaux causaux ou les couplages du labo. Le fichier `PolynomialPositivity.lean:13-20` ne fournit qu’une positivité univariée à coefficients non négatifs sur `x>0`; ses lemmes de polynôme caractéristique donnent une autre voie vers PSD (`:24-37`, `:66-88`). Je n’y ai trouvé, dans ces artefacts audités, ni lemme de positivité multivariée sur une base de Bernstein, ni certificat Farkas pour le problème de couplage causal.

Le labo possède déjà les briques numériques exactes correspondantes : `certificates/verify.py:1-5,23-49` annonce un contrôle indépendant à `Fraction` des arbres finis, `certificates/attainment_scan.py:18-34` vérifie une séparation Farkas stricte, et `experiments/round63_review/check_transforms.py:45-58` contrôle les changements de base, l’identité inverse, les coefficients Bernstein et les faces strictes. Recommandation : conserver ces contrôleurs Python indépendants ; si un besoin PSD apparaît, ajouter un format de certificat LDL rationnel et un vérificateur minuscule. Une formalisation Lean ultérieure devrait commencer par un module isolé pour une identité/certificat fini, puis seulement formaliser séparément le théorème analytique qui justifie la réduction et la couverture universelle.

## Portée et confiance

Le `sorry` de `ComparatorChallenges/LaughlinFock.lean:58-60` est dans le module de défi qui énonce la cible. Le JSON associe cette cible au module solution `OAI.Analysis.LaughlinFock.Main`, désigne `OAI.LaughlinFock.thm_fock` et autorise `propext`, `Quot.sound`, `Classical.choice`. Le corps correspondant du module solution est une preuve (`Main.lean:69-72`), pas le `sorry` du défi. Un balayage textuel limité aux cinq sources solution citées (`LDL`, `PolynomialPositivity`, `Certificate16`, `Certificate16Data`, `Main`) n’y a trouvé ni `sorry`, ni `admit`, ni déclaration `axiom`; ce constat statique ne remplace pas le contrôle des axiomes transitifs par Lean.

Le catalogue `formalization.yaml` associe l’article « A Fock-space inequality and the Laughlin spectral gap » à une source PDF (l. 102-104), mais son entrée de résultat Laughlin désigne un autre défi et un autre théorème, `OAI.Laughlin.mainTarget_proved` dans `OAI/Analysis/Laughlin/Main.lean` (l. 1349-1351). Je n’ai pas trouvé d’entrée YAML `LaughlinFock`. La présence du fichier et de sa configuration Comparator ne suffit donc pas à conclure que ce sous-résultat est le résultat principal catalogué de l’article. Je n’ai pas audité ici l’équivalence de ces énoncés avec le manuscrit.

Le dépôt épingle Lean `v4.34.1` et Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`. Dans cet environnement, `command -v lean` et `command -v lake` n’ont rendu aucun chemin ; seul `/usr/bin/python3` était présent. Je n’ai lancé ni compilation Lean, ni `lake update`, ni Comparator, ni installation. Les empreintes ci-dessous documentent les textes lus, pas une compilation. La documentation Comparator précise aussi que plusieurs configurations nommées `*Support` vérifient des résultats auxiliaires et non le théorème principal de leur article (`ComparatorChallenges/README.md:12-28`). Un JSON de comparaison, sa liste d’axiomes permis et un défi avec `sorry` sont des déclarations de configuration ; sans exécuter l’outil, je ne les rapporte pas comme résultat Comparator obtenu.

## Fichiers audités : lignes et SHA-256

Les chemins du dépôt externe sont relatifs à `.research_sources/openai-math/`; les autres sont relatifs à la racine de `finite-causal-lab`.

| Fichier | Lignes examinées | SHA-256 |
|---|---:|---|
| `README.md` | 14-20 | `5e8878ee04866f52ec942852552b9c28db278f65691c7ab49a87c9e93a9199fd` |
| `lean/README.md` | 3-11 | `292ff9d539f494158dfbf68d989ba85a82782a4343b2fe43088f8fa62525bf1b` |
| `lean/ComparatorChallenges/README.md` | 12-28 | `2ed835b3c59709be6feffe0dec54fc9783fb26aa22d35517475a82ef5199c555` |
| `lean/formalization.yaml` | 102-104, 1349-1351 | `5a8a164259591208886cd018416e61552665265ec9e20cff636f9d51117c2278` |
| `lean/lean-toolchain` | 1 | `d5edba4e4b8faad9c1baeadb265716d20d03be4d1a2647dc5e35b0c0325bea7b` |
| `lean/lake-manifest.json` | 4-13 | `cf6105a25d9dca2f166b241d9191bd12c7e13305890dc9c4d0952351cccc0794` |
| `lean/OAI/Analysis/LaughlinFock/LDL.lean` | 1-50 | `ea405ba175e63103a4210e3a6ffce766ae0dcf8946399438d29f887016dc9b5e` |
| `lean/OAI/Analysis/LaughlinFock/PolynomialPositivity.lean` | 13-88 | `500230d8cded2b837332b9f64c3566da0b18c5987f15906fa952b672408370be` |
| `lean/OAI/Analysis/LaughlinFock/Certificate16Data.lean` | 14, 26, 38, 50 | `9c94e5943dabd771099f770c0842e12c5b9960b6c1e9582ae495634440769209` |
| `lean/OAI/Analysis/LaughlinFock/Certificate16.lean` | 239-266 | `3fcdc08d92c3fc2c9bd8b62ad8e0f1645ea636e17674ca4a81faab55b8674215` |
| `lean/OAI/Analysis/LaughlinFock/Main.lean` | 38-72 | `a0aab47382dcfe0fbfdcd2b60fd0d6dba8d06f2b093218f1faa625191fd2b13f` |
| `lean/ComparatorChallenges/LaughlinFock.lean` | 58-60 | `bf325bca1126710ec1fec832aad8135036848a3ddc1ebbcf5cdfea14107b84bf` |
| `lean/ComparatorChallenges/LaughlinFock.json` | 1-14 | `b2bcf9db7a53217790c506a54bdf8d32e6161afec0ce1d2372f20a7256596703` |
| `certificates/verify.py` | 1-5, 23-49 | `4de3532fd368bf2af8f33d1673cd62431c64c8d966bfcb4f66906696dd5c8df5` |
| `certificates/attainment_scan.py` | 18-34, 37-55 | `68dae4d717eab74325069d7dd4f6e15a70460c94ed13f1ae9206d096558fbd5f` |
| `experiments/round63_review/check_transforms.py` | 45-58 | `faa031d4e1d90510c10ad6604ddafdbfd068b2dbca6b29b1c81601c2f93a874` |

