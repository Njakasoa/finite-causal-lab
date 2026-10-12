# Session du 12 octobre 2026 — faisabilité et optimalité du couplage D6 dans Lean

Demande explicite : « continue avec la formalisation Lean de la faisabilité et de l’optimalité du couplage, avec toutes les hypothèses explicites. On garde tout en local. » Base locale `b8c9c67`, branche `codex/first-milestone`. README.md, STATE.md, RESEARCH_QUESTION.md et AGENTS.md lus avant la poursuite. Aucun sous-agent, appel Claude, téléchargement, contact ni accès réseau pendant ce jalon.

## Périmètre et contrat mathématique

La cible est le couplage du problème variationnel **à profil de charges canonique D6 fixé**, proposition d’optimalité du certificat dans le manuscrit. Elle est distincte de la comparaison PB entre tous les profils, de la réalisation entière CP et du raccord IG/asymptotique.

Les modes A₀, A₁ et S ont chacun 16 étiquettes. Les populations (bas non marqués, bas marqués, hauts non marqués, hauts marqués) sont respectivement (3,3,9,1), (3,3,9,1) et (4,2,8,2). Les charges correspondantes sont (-4/9,5/9,-2/15,13/15). Un concurrent est un tableau réel arbitraire sur deux couches et trois indices étiquetés; aucune invariance par catégories ou permutation n’est imposée. Les entrées sont non négatives et nulles en dehors de la couche à un indice haut ou de celle à deux indices hauts, selon l’indice de couche. Toutes les marges de chaque couche sont imposées séparément : 2/9 sur les bas, 1/15 sur les hauts, puis les compléments à 1. La définition `Feasible` contient ces conditions explicitement et universellement.

La valeur est le supremum, dans EReal, de `2*dot charge q-quadratic B q`, sur tous les potentiels dont la somme est nulle dans chaque mode. La forme quadratique est exactement la somme des trois différences au carré par cellule, pondérée par B. Les faces singulières et les valeurs +∞ sont incluses. Aucune hypothèse d’inversibilité ou de connexité du concurrent n’est introduite.

Le contrat causal du manuscrit reste m=16, T=3, r=10, q≡7 mod45, toutes les préparations et politiques adaptatives, action avant observation, label seulement à l’initialisation, toutes les mémoires comptées. Ce contrat relève du raccord ultérieur; le présent module formalise le certificat de son problème variationnel à profil fixé, sans supposer ce raccord.

## Résultat compilé

Huit modules sont ajoutés à `formal/degree_six/DegreeSix/`, sans modification des sources Lean algébriques antérieures : CouplingModel, CouplingData, CouplingSigns, CouplingLift, CouplingStationarity, CouplingDual, CouplingMain et CouplingAudit. Lean 4.34.1, Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612` et les neuf dépendances restent figés. Les exécutables et objets Mathlib déjà présents sous WSL sont réutilisés; la bibliothèque entière n’est pas reconstruite.

`candidate_feasible` démontre la positivité des quatorze masses et toutes les 96 marges étiquetées, à tout paramètre de l’intervalle ouvert isolant. Le lemme de sommation sur les catégories justifie le levage à toutes les étiquettes; ce n’est pas une hypothèse de symétrie sur les concurrents. `candidate_stationary` démontre les 48 équations du Laplacien. Le potentiel inclut ses moyennes et la correction de type du manuscrit; son centrage, le centrage des charges et la valeur linéaire exacte sont démontrés.

`fixed_profile_optimal` démontre la faisabilité du candidat, sa valeur finie E=bᵀP(theta)⁻¹b et la comparaison à tout couplage admissible du profil fixé. Ses seules hypothèses sur theta sont l’appartenance à l’intervalle ouvert rationnel isolant et l’annulation de thetaPoly. `fixed_profile_minimum` exprime le minimum atteint par `IsLeast`. `physical_optimal_certificate` utilise l’existence et l’unicité de la racine réelle déjà prouvées et assemble l’existence effective du couplage optimal, la stationnarité et les degrés six de E et C=2025E/524288.

La chaîne de signes comprend quinze identités polynomiales positives sur [1/40,3/100], contenant l’intervalle isolant. Chacune écrit le polynôme comme une constante rationnelle strictement positive plus des produits non négatifs en `t-1/40` et `3/100-t`. `ring` vérifie les identités et `positivity` leurs signes. La relation critique est l’identité des numérateurs `Z*U-X*W=-540*thetaPoly(t)`. Les bornes 0<z,u,w<x<1/2 et 0<tau<2/5 et l’équation de tau sont prouvées, sans approximation flottante utilisée comme prémisse.

Les équations de stationnarité de catégories sont des combinaisons linéaires rationnelles des quatre lignes du faisceau et de l’équation de tau. Les coefficients sont conservés dans `stationarity_coefficients.json`; 13 coefficients symboliques de chaque identité sont aussi comparés exactement en Python avant émission, et Lean vérifie les identités finales.

Le dual contient les prix des **coûts complets**, avec le centrage et la correction de type. Les écarts sont vérifiés sur chaque triplet de catégories admissible, puis transportés à toutes les cellules étiquetées. La complémentarité du candidat, les marges et l’identité de Dirichlet donnent le minorant pour tous les concurrents. La stationnarité et la positivité semidéfinie donnent l’égalité au candidat par carré complété; la connexité n’est pas nécessaire à cet argument.

## Commandes et validation

Génération des témoins depuis la racine :

```bash
python3 -B experiments/lean_coupling_20261012/generate_data.py
python3 -B experiments/lean_coupling_20261012/generate_signs.py
python3 -B experiments/lean_coupling_20261012/generate_stationarity.py
python3 -B experiments/lean_coupling_20261012/generate_dual.py
python3 -B experiments/lean_coupling_20261012/generate_audit.py
```

Les générateurs sont en Python standard avec Fraction. Ils émettent des candidats, jamais des axiomes ni des oracles Lean. Leur mode `--check` compare les sources présentes sans les réécrire.

Développement : `python3 -B experiments/lean_coupling_20261012/compile.py DegreeSix.CouplingModel`, puis les autres modules. Le lanceur sauvegarde un snapshot source avant toute compilation, son empreinte, la commande complète, le code de retour, les paramètres et la sortie brute. Les deux compilations indépendantes Stationarity et Dual ont été lancées ensemble : au plus deux processus Lean de calcul, deux fils chacun; les autres compilations sont séquentielles. Chaque commande scientifique a un plafond de 540 secondes. Aucun essai n’a atteint cette limite; maximum de développement 73,341 secondes.

Rejeu final intégral :

```bash
python3 -B experiments/lean_coupling_20261012/verify.py > experiments/lean_coupling_20261012/final_replay_console.log 2>&1
```

Résultat : **PASS_LEAN_D6_COUPLING_FEASIBILITY_AND_FIXED_PROFILE_OPTIMALITY**, code 0, **269,699403829 secondes**. Les 17 modules, dont les neuf historiques, sont recompilés séquentiellement et sans avertissement. Les six commandes de comparaison des générateurs, les versions, la transcription historique et les empreintes sont contrôlées. Toutes les sources auditées sont identiques avant et après le rejeu. Les snapshots et rapports sont dans `validation_001/`.

Les 130 déclarations auditées comprennent les 63 historiques et les 67 nouveaux théorèmes, avec leurs dépendances transitives. Toutes n’utilisent que `propext`, `Classical.choice` et `Quot.sound`. Aucun sorry, admit, nouvel axiome, native_decide ou oracle Python dans les sources finales. Les signatures de Feasible, de l’énergie et des théorèmes principaux sont imprimées explicitement.

Les cardinalités 25 triplets de catégories positifs, 48 admissibles, 2 136 cellules étiquetées positives et 2 880 admissibles sont également calculées exactement en Python. Ce sont des contrôles explicatifs; elles ne sont pas des prémisses des preuves Lean. Les contraintes de marge et de stationnarité sont des théorèmes universels compilés.

## Essais conservés et corrections

Quinze tentatives de compilation de développement sont conservées, dont six échecs. Les numéros et noms de modules rendent chaque snapshot distinct.

- 001 : identités de sommes, réduction des vecteurs finis, dépliage avant réécriture et API de coercition EReal corrigés.
- 002 : import explicite du lemme de positivité des sommes.
- 004 : dépliage de l’écart pondéré avant réécriture de la somme.
- 007 et 008 : normalisation explicite des indices Fin dans les bornes et réécriture des produits de quotients; paramètre d’intervalle inutilisé nommé explicitement `_ht` pour éliminer l’avertissement.
- 010 : fonctions et types de sommation rendus explicites dans le levage.

Ces échecs sont des diagnostics de développement, sans contre-exemple mathématique découvert. Ils n’étayent aucune affirmation finale; le rejeu intégral fait foi. Aucune interruption forcée, aucun échec de provenance ni collision de snapshot pour ce jalon.

Une approximation exploratoire de contrôle donnait x≈0,3892761, z≈0,3699168, u≈0,3876966, w≈0,3684158 et tau≈0,3288701 à t=2651617506/10¹¹. Elle a uniquement guidé le choix d’un intervalle rationnel; les conclusions utilisent les preuves exactes compilées. Une correction d’échappement des formules Markdown et un avertissement Python correspondant sont purement documentaires, hors sources de preuve.

## Conservation et suite

L’inventaire initial contient **4 610 fichiers suivis**. Le contrôle final conserve **4 604 fichiers identiques**, aucun manquant; seuls six documents ou points de registre sont enrichis : README.md, STATE.md, RESEARCH_QUESTION.md, manuscripts/degree_six/README.md, formal/degree_six/README.md et reports/claims.json. Toutes les entrées historiques du registre, y compris la première formalisation algébrique, sont conservées. Une seconde entrée formal_verifications consigne ce jalon; aucune affirmation mathématique nouvelle n’est ajoutée aux 262 existantes.

Le manuscrit LaTeX, son PDF et toutes les sources scientifiques Lean et certificats préexistants sont inchangés. `check_integrity.py` contrôle de nouveau les empreintes, les entrées antérieures et les sources du rejeu; son rapport est `final_integrity.json`. Ce script de conservation est ajouté après le rejeu et n’en modifie aucun résultat.

Le contrôle Git des espaces signale uniquement un espace de fin de ligne à la ligne 14 du générateur de signes, présent aussi dans son snapshot du rejeu. Ces octets sont conservés exactement avec leurs empreintes validées; toutes les sources Lean et la documentation passent le contrôle. La première classification des chemins avait omis le snapshot et a été corrigée. Commandes, chemins et codes sont conservés dans `whitespace_check.json`.

Restent à formaliser : comparaison PB entre profils, réalisation entière CP, réduction IG, stabilité/courbure et identification de C à la limite q³(Mq−lambda_q). Le noyau exact du Laplacien et ses composantes ne sont pas établis dans Lean ici, et ne sont pas nécessaires à cette preuve d’optimalité. La priorité historique reste non établie; aucun nouvel audit bibliographique ni examen humain indépendant n’est revendiqué. Prochaine étape formelle proposée : PB entre profils, puis CP et raccord asymptotique. Relecture scientifique indépendante et audit d’antériorité demeurent les priorités éditoriales.

Tout reste local. Aucun push, publication, dépôt distant, contact, paiement, appel Claude, nouvelle licence ou objectif applicatif créé. Le jalon est sauvegardé par un commit local.
