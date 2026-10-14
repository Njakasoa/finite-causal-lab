# Compatibilité du pipeline manuscrit 0.18 — revue statique

Revue effectuée le 14 octobre 2026 par Sol, propriétaire du pipeline manuscrit. Les quatre scripts de finalisation ont été lus, sans être exécutés ni modifiés. Cette note constate seulement leur compatibilité avec les scripts et le préflight actuellement présents. Elle ne constitue ni une revue visuelle future, ni une acceptation de G041, ni le certificat indépendant des scripts réservé à Luna.

Empreintes des versions lues :

| Script | SHA-256 |
| --- | --- |
| `finalize_manuscript.py` | `8ba00a30f026a635098523ceeacee306a407253aaf5554ca6415ce310be971d2` |
| `finalize_registry.py` | `3bac15dc930543a0bec7e21b909f3b03ffcc4bea3121551554266e5cec1233e8` |
| `update_state.py` | `8a0bb216a49a384863aff37a72bae4bb0900e68f3c16e51f0b560571acf34b89` |
| `verify_final.py` | `3718a7886c3de25d3be97af7c6235ca5f2bbf1bca93d3a9d778c4b15c926bb50` |

Les onze inputs du préflight manuscrit restent conformes à leurs empreintes. Brouillon : `b9e07c5c375b4c4b5f2b7408cc495bb9b2f930339b86dd1f3dc83da9e89d04fc`. Préflight : `12fd59f92a0bc5bf73fc7708193ab8ddce36ee6d6c15a1916ee048eaeadcc944`. Aucun de ces inputs n'a été modifié pendant la revue.

## Résultat

Aucune incompatibilité bloquante de clé, cible, statut ou commande n'a été trouvée. Aucun correctif de code aux quatre scripts n'est requis par cette comparaison. Les points de séquencement ci-dessous doivent être respectés lors de leur exécution réelle.

Le pipeline produit exactement le statut `PASS_WSL_MANUSCRIPT_V0_18_GENERAL_CAUSAL_HORIZON_SYNC`, la version `0.18-local`, les chemins `manuscripts/degree_six/main_v0_18.tex` et `main_v0_18.pdf`, ainsi que les liens de provenance exigés par `check_manuscript`. Les quatre compteurs Lean proviennent du véritable G041 : 470 modules, 2996 déclarations, 166 nouvelles et 24 compilations fraîches. Les quatre indicateurs de préservation attendus portent les mêmes noms que ceux produits par `verify.py`.

La comparaison AST des accès directs à la variable `m` dans les scripts de finalisation ne trouve aucune clé absente du certificat construit par le pipeline. Les sous-dictionnaires `registry_draft`, `registry_output` et `compilation` ont aussi les champs effectivement consommés : chemins, versions, pages, empreintes de source/PDF, outil, plateforme, timeout et modes hors ligne. Le certificat contient 196 identifiants uniques, dont les 172 précédents et 24 nouveaux; les deux terminaux minimax/classes exigés par la finalisation sont présents. Les 32 manuscrits et 254 artefacts antérieurs restent dans les tables d'empreintes contrôlées.

`finalize_manuscript.py` intègre ces enregistrements après le registre et l'état G041; il n'essaie pas de lancer une commande manuscrit incorrecte. `verify_final.py` contrôle ensuite les mêmes enregistrements, les PDFs et la chaîne registre/état/manuscrit. `finalize_registry.py` et `update_state.py` sont compatibles avec les compteurs et la portée du brouillon, sans dépendre d'une autre forme du certificat manuscrit.

## Séquencement réel à respecter

1. Root accepte G041 et renseigne les empreintes exactes et le statut réel dans `root_release.json`. Ouvrir les portes de préparation et de rendu, puis exécuter les commandes existantes `prepare.py validation_041` et `compile_wsl.py validation_041`. Les quatre scripts de finalisation ne remplacent aucune de ces étapes.
2. Effectuer `verify.py validation_041 --candidate-check` et les exports de `review_pages.py validation_041` avant la création du certificat manuscrit final. Ces commandes écrivent des artefacts de contrôle dans le dossier du candidat; les relancer après certification pourrait changer un fichier déjà épinglé par `artifacts_sha256`.
3. La sélection automatique de `review_pages.py` couvre la nouvelle section et ses voisines, la première et la dernière page. Le rendu final remplace aussi le paragraphe « Le certificat accepté le plus récent est G040 » par son équivalent G041. La page réelle contenant ce paragraphe doit être ajoutée à la liste de revue si elle n'est pas déjà sélectionnée. Utiliser l'option existante `--pages` pour la liste complète des pages effectivement annoncées comme modifiées; ne pas assimiler la sélection automatique à une preuve exhaustive de couverture.
4. Consigner les revues réellement effectuées root et Luna dans le `internal_review.md` du pipeline, avec les empreintes exactes du TeX final, du PDF candidat et de G041. Ce sont les données requises par le `verify.py` manuscrit avant installation; aucune revue future n'est préremplie ici.
5. Root ouvre les portes finales, puis `verify.py validation_041` crée effectivement le PDF installé et le certificat manuscrit. Les portes peuvent avoir été ouvertes par étapes : le pipeline conserve l'identité mathématique de la libération et archive ses versions. Une fois le certificat écrit, ne plus modifier `root_release.json` ni les autres fichiers compris dans `artifacts_sha256`.
6. L'attestation de finalisation `manuscript_visual_review.json` est distincte du `pdf_preflight.json` et du `visual_preflight.json` générés par le pipeline. Les préflights ont expressément un statut de contrôle/revue en attente; ils ne peuvent pas être renommés en attestation indépendante achevée. Après la vraie revue et la création du certificat manuscrit, root/Luna devront remplir l'attestation de finalisation en la liant aux résultats réels.

Pour cette dernière attestation, `verification_sha256` signifie l'empreinte du **certificat manuscrit 0.18**, et non celle du certificat Lean G041. Les champs `source_sha256`, `pdf_sha256` et `pages` désignent le même candidat réellement revu puis installé. `required_pages` et `reviewed_pages` sont des listes d'entiers en base un, avec couverture effective des pages requises; `all_announced_modified_pages_reviewed` et l'absence de constat bloquant ne doivent refléter que la revue réalisée. `review_sha256` vise le fichier `manuscript_independent_review.md` dans le dossier de finalisation, tandis que le pipeline utilise son propre `internal_review.md`. Ces deux pièces peuvent documenter la même revue réelle, mais leurs chemins et fonctions ne sont pas interchangeables.

## Précisions de portée

Le modèle `Machine` est défini pour tout horizon naturel; les terminaux de formule et d'atteinte utilisés ici supposent m>0, T≥2 et |L|=mq+r>0. Les cas T=0/1 et le passage à au plus m états ne sont pas annoncés comme clos. Les sorties dans un autre type fini sont déjà couvertes par la domination contrôlée; l'identification minimax hors du contrat d'observations indexées par L ou sans action neutre reste distincte.

Les obligations historiques détaillées par les scripts restent séparées : FCL-071 historique, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées, correspondances historiques d'énergies/profils et antériorité. Ni cette revue ni le brouillon ne clôt les claims intégraux FCL-073/FCL-075 ou le laboratoire.

## Commandes et limite de la vérification

La syntaxe des quatre scripts a été analysée et les champs directs du certificat ont été comparés par AST, sans appel à leurs fonctions de mutation. Un premier extracteur textuel a produit un faux positif en capturant la fin de `item[... ]` comme un accès à `m[... ]`; cet essai a été abandonné. L'extracteur AST exact identifie 19 clés directes réellement consommées et aucune clé manquante. Il confirme aussi les onze empreintes de pipeline inchangées.

Aucun rendu, certificat final, fichier de revue visuelle future, changement de registre/état ou modification des scripts n'a été produit par cette revue. La vérification complète sur les véritables certificats et pages reste à exécuter après leur disponibilité.
