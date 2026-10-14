# Revue scientifique finale du manuscrit principal — Luna Max

**Verdict.** Sur la cible exacte `manuscripts/lab_review/main_v0_1.tex` (SHA-256 `9eed92d4fc96437eb2fa31ec0b7976d622090b52959d1fe39cabb8982abb32e4`), je ne relève pas d’erreur mathématique ou de portée qui bloque la compilation du PDF. La révision 006 corrige le seul manque substantiel de définition rencontré en 005 : les coûts de capacité dynamique et statique sont maintenant définis comme des masses initiales non normalisées, avec la formule statique explicitée. Le texte distingue convenablement les résultats analytiques, les contrôles exacts finis et les portées Lean.

Cet avis est une revue scientifique et éditoriale du TeX source, pas une re-preuve indépendante de tous les résultats ni un avis de pair humain. Je n’ai pas compilé ni inspecté le PDF final; la passe de compilation et de contrôle visuel reste à faire.

## Contrats, hypothèses et statut des résultats

Le manuscrit sépare correctement la préparation fixée C1, le contrat robuste C2 et la limite C3. Il définit l’interface, la préparation, la loi marginale des transcripts, l’ordre action puis observation, les états facturés, l’horloge externe et le statut d’une graine privée. La graine persistante gratuite est explicitement exclue du contrat robuste. La remarque sur les valeurs différentes des contrats ne mélange pas la loi jointe au label avec la loi marginale effectivement comparée.

Les principaux résultats sont assortis de domaines adaptés à leur preuve. L’identité robuste et l’atteinte entière GH sont formulées sur leurs domaines généraux; l’ancien témoin cyclique est séparé de la construction effectivement couverte par Lean. La formule du défaut d’intégralité par classes distingue l’existence globale de constantes sur une période suffisante de l’identification énergétique, conditionnée par une graine, des pentes entières et des profils CP réalisables. Les noyaux singuliers restent inclus avec la condition d’annulation sur le noyau du laplacien. La classe D6 demande un témoin commun compatible et n’impose pas à tort `45 | P`. La borne de degré 32 reste limitée au régime asymptotique IG/CP à paramètres fixés; la borne de degré six à trois tours est annoncée comme analytique, sur tous les paramètres IG admissibles, et non comme Lean compilé.

Les mentions `[A]`, `[L]`, `[X]` et `[Lp]` n’assimilent pas une vérification d’instances à un énoncé universel. Le résultat de degré six pour T=3, le résultat analytique de degré 32 et les spécialisations FCL-054/FCL-033 restent distingués des théorèmes compilés. Le supplément épinglé conserve le catalogue des 262 affirmations et leur traçabilité; son contrôle scientifique séparé est consigné dans `supplement_scientific_luna.md`.

## Capacité C1 et applications

La version finale définit `C_dyn` comme la masse initiale totale minimale d’un transducteur à états facturés et noyaux normalisés qui donne une masse au moins un à chacun des mots constants, et `C_stat` par le même problème avec l’état latent fixe. La formule

`C_stat = (m-r_c) q_c^(N+1) + r_c (q_c+1)^(N+1)`

et la convention de masse non normalisée sont cohérentes avec les notes analytiques `proofs/capacity_asymptotics.md` et `proofs/entropy_capacity.md`. Le rapport indique clairement que ces coûts ne sont pas des probabilités physiques et que l’écart de capacité ne signifie pas une séparation TV uniforme.

Les quatre exemples sont des applications mathématiques exactes, pas des études empiriques : (i) le calendrier à trois labels et deux états, (ii) les cas `q=4` et `q=5` du critère GH, (iii) le dimensionnement `n=12, T=3` à erreur `1/2`, et (iv) la perturbation de noyaux joints avec borne `1/625`. Les témoins, fractions et hypothèses sont cohérents avec les certificats épinglés. En particulier, le cas `q=5` établit seulement un écart strict, sans prétendre en calculer la taille; l’optimalité `m_min=10` repose sur la preuve analytique FCL-054; et la loi idéale de Dirac dans le premier exemple exige une préparation ponctuelle et une politique déterministe.

Les quatre figures suivent les mêmes limites : le schéma causal ne transmet que `Y_t` au testeur; les valeurs exactes sont séparées des coordonnées logarithmiques de placement; les légendes de calendrier citent les théorèmes qui donnent l’optimalité globale; le graphique de mémoire signale son statut analytique. `figures.py --check` réussit sur les sources épinglées.

## Points éditoriaux et limites du contrôle

Aucun défaut bloquant ne subsiste dans le TeX relu. Le manuscrit décrit correctement l’audit de priorité comme ciblé et non exhaustif, ne revendique aucune priorité et laisse les sources inaccessibles au statut non vérifié. Cet avis ne constitue donc pas une validation de nouveauté.

Le corps renvoie les démonstrations analytiques détaillées, notamment C1, à un « dossier technique » plutôt que de toutes les imprimer. Pour une soumission, ce dossier doit accompagner le PDF avec ses versions et empreintes. Le contrôle racine indique qu’il sera inclus dans le bundle de relecture; le fichier `review_material_v0_1.zip` n’était toutefois pas présent dans le checkout consulté au moment de ma vérification. Je le traite comme une action d’empaquetage avant remise, pas comme une objection mathématique au manuscrit.

Les applications sont des exemples théoriques vérifiés; le texte ne présente pas de validation sur des données ou un système réel. C’est fidèle à son contenu. Enfin, l’anonymat est conservé dans le TeX (`\author{}` vide), mais les métadonnées et le gabarit de la revue restent à ajouter au moment approprié.

## Fichiers épinglés

- Principal : `manuscripts/lab_review/main_v0_1.tex`, SHA-256 `9eed92d4fc96437eb2fa31ec0b7976d622090b52959d1fe39cabb8982abb32e4`.
- Brouillon source identique : `experiments/lab_scientific_review_20261014/drafts/main006.tex`, même SHA-256.
- Supplément : `experiments/lab_scientific_review_20261014/drafts/supplement003.tex`, SHA-256 `5f56200022aee923b186fd86b575875a32a2d1129023606d493b75fc1bd07a54`.
- Catalogue : `experiments/lab_scientific_review_20261014/catalogue.json`, SHA-256 `bb5b9a1e1a39afcbf08007c7f605865641a41854e534e721bcb1da9e688f773b`.
- Fragments et certificat des figures : `figures.py` `98d994751b57a3913a14b67e5c763d8cabf5044f4c5439635964240768b8f63a`; `figures.tex` `d66307cef2f5b268c9a17e0d87e5c81d993e83bbdfd5b1cf1f042beb6da0bdab`; `checkcertificate.json` `69f8326f0594148a6496782cd338968ffb26a78bffa8700e2ac41395d7c05f3f`.
- Exemples exacts : `examples/check.py` `f043ea28a1c0ea8231c037398575a4cc54bd6143c0345d41b1ff879d8710059d`; `examples/certificate.json` `7606750ceef8dab11871d3d254654a34594088f5af9f7f4b81c8558e30129133`.

Contrôles statiques sur la cible de release : 51 labels, aucun doublon ni renvoi interne manquant; 23 occurrences de citation, toutes résolues et références citées; quatre environnements figure équilibrés; champ auteur vide et aucun placeholder ou identifiant interne de suivi détecté. La vérification `figures.py --check` renvoie `status: ok` pour quatre figures. Aucune compilation Lean ou nouvelle expérience n’a été lancée dans cette revue.
