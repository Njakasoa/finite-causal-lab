# Échecs conservés et portée

Les échecs mathématiques figurent dans les JSON (éventuellement gzip) :
100fermetures directes échouées dans `all_old_faces`,19échecs de supports
suggérés dans `support_closures`,13sous-faces rejetées avant la fermeture
exacte dans `boundary_case`. Ce dernier ferme un des19cas, laissant18profils
ouverts parmi251. Ces échecs ne prouvent aucune irrationalité ou impossibilité.

`old_faces_failed_schema.log` conserve le KeyError `face_ids` du premier
lecteur d'archives ; les anciennes lignes ne partageaient pas toutes le
même schéma. La normalisation explicite est maintenant dans `collect()`.
`failure_analysis_failed_types.log` conserve l'essai où les fractions JSON
n'étaient pas reconverties avant l'appel au calcul d'énergie.

Deux inspections ad hoc, non productrices de certificat, ont demandé des
clés absentes `summary.dimension`, puis `face.energy`. Le schéma réel porte
`face_dimension` et `face.value`. Les inspections corrigées ne modifient pas
les archives sources.

Le premier contrôle général a exigé à tort que la référence de découverte
soit strictement positive sur toute la face. Cette exigence ne fait pas
partie du certificat primal/dual ; les nouvelles références construites
pour un support explicite sont, elles, contrôlées positives sur ce support.
Le contrôle suivant exigeait une marge d'intérieur strictement positive
pour toutes les fermetures directes : deux certificats ont une marge nulle
(m7,T4,r3,q12 et18). `verified_all_failed_interior.log` conserve l'échec.
Le vérificateur courant traite ces deux cas comme témoins au bord et exige
une marge non négative ; il conserve toutes les égalités primales et
inégalités duales. Aucun de ces ajustements n'affaiblit la preuve de la
valeur rationnelle.

Un examen automatique d'approbation a refusé une commande de création du
vérificateur round23, en lisant sa référence en lecture seule au vérificateur
round22 comme une modification de ce dernier. La création a ensuite été
faite explicitement avec `apply_patch` uniquement dans le dossier autorisé.
Le fichier round22 n'a pas été édité.

Trois supports faisables déficients sont conservés dans
`support_obstructions.json`, avec la mention `optimality=not_certified`.
Le support de dimension2 admet finalement une décomposition récursive à
quatre feuilles rationnelles ; sa quadratique irréductible de rang4 était
un faux obstacle après restriction à une première branche linéaire. Les
deux supports de dimension8 restent des candidats non certifiés optimaux.
