# Contre-revue indépendante du manuscrit 0.14-local

Date : 13 octobre 2026. Revue documentaire et visuelle en lecture seule. Aucun pipeline de certification manuscrit n’a été exécuté et aucun fichier du lot de rendu n’a été modifié.

## Empreintes et état du rendu

La source préparée `main_v0_14.tex` a le SHA-256 `d92c156166de6b8bc08d28f7a5285f9cec85c75922af14b09336e8ef76e50855`. Le PDF de `attempt001/main_v0_14.pdf` a le SHA-256 `829e654eac5744652d7cb6c409ed45055d8cfcae84b48805e3266a5a82237cea` et comporte 33 pages. Ces empreintes concordent avec celles annoncées pour le rendu. La compilation enregistrée indique Tectonic 0.17.0 sous WSL2, mode cache local uniquement, code retour 0, durée 1,166 s et `source_unchanged_during_compilation=true`. Le manifeste de préparation est lié au certificat G037 SHA-256 `700daebe2146c5973f22f79c24a1a485460bfa29acb5639a509b857487ee4882`.

## Fidélité éditoriale et couverture formelle

La préparation répertorie 124 identifiants Lean : les 114 antérieurs sont tous préservés dans le même ordre, et les dix nouveaux identifiants G037 sont insérés avant les anciennes entrées FCL-083/FCL-135. Les dix nouveaux noms figurent dans l’audit de déclarations G037. Les 14 blocs d’énoncés mathématiques et les 13 blocs de preuve sont identiques octet pour octet à 0.13 ; les 15 entrées bibliographiques sont également inchangées. J’ai recalculé les empreintes des 24 artefacts manuscrits antérieurs et des 110 artefacts de vérification antérieurs référencés dans les certificats 0.13, 0.12, 0.11 et 0.10 : toutes correspondent.

Le tableau de couverture (page 26) distingue bien l’extraction des minimiseurs et le résultat variationnel par classe, avec les quatre puis six noms Lean correspondants. Le nouveau texte des pages 28–29 donne les hypothèses `m,T≥2`, `0<r<m`, `P>0`, `s<P`, la suite divergente et la congruence éventuelle. Il décrit un même `D` choisi pour le format, les graines naturelles réellement structurées (sans exiger que la graine minimise), les tenseurs IG faisables et le minorant du liminf du vrai gap `q³(M_q−λ_q)`. Il dit explicitement qu’il ne prouve ni limsup ni limite complète par classe. Les pages 27 et 30 maintiennent FCL-073, FCL-075 intégral et le raccord causal général ouverts ; elles ne revendiquent ni nouveauté ni publication. La portée écrite est cohérente avec les signatures G037 et la contre-revue mathématique indépendante.

## Inspection du PDF et limites du contrôle

J’ai inspecté visuellement les pages 1, 26, 28–32, puis extrait le texte du PDF. La page de garde et le résumé sont lisibles ; le tableau G037, les équations et la définition de la famille de classe restent dans la page ; l’annexe et la carte des artefacts sont lisibles. Un contrôle textuel local retrouve 33 pages non vides, aucun caractère de remplacement ou séquence `??`, et aucun bloc de texte hors des limites des pages.

Les journaux ne signalent pas de nouvelle boîte débordante : l’unique `Overfull \hbox` de 3,97133 pt et les trois avis `Underfull` (badness 2229, 4013 et 2443) sont les mêmes que pour 0.13 ; ils sont répétés dans la sortie console et le journal TeX. L’avis `inputenc` signalé par le journal TeX était également présent en 0.13. Aucun message de référence indéfinie, caractère manquant ou séquence de contrôle indéfinie n’apparaît.

Au moment de cette revue, le certificat `verification.json` du manuscrit 0.14 n’est pas encore émis. Ce rapport confirme le rendu et le texte préparés ; il ne se substitue pas au contrôle final du certificat par le responsable du pipeline.
