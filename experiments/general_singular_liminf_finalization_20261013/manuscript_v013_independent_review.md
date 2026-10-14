# Contre-revue indépendante du manuscrit 0.13

Revue documentaire indépendante réalisée après la synchronisation du manuscrit 0.13. Aucun script `verify.py`, compilateur ou pipeline de préparation n’a été relancé. La source, les certificats, les instantanés et les journaux ont été lus; les empreintes déclarées ont été recalculées directement.

## Artefacts et empreintes

- Certificat final : `experiments/manuscript_general_singular_liminf_scope_sync_20261013/verification.json`, SHA-256 `8218f8b7ba0225c9c6769ffba41511b888aa44cc06240a0c0e8d0c019f39fd7f`.
- Source : `manuscripts/degree_six/main_v0_13.tex`, SHA-256 `ade188e2b0063cd38eb6d00f64fc6d28877919cf87ec3cda291196869e030ab0`.
- PDF : `manuscripts/degree_six/main_v0_13.pdf`, SHA-256 `e46aab429d763b8ee2249ed29c12c6c8bd8c6be2681b6a88057a5116465ab0e2`, 32 pages.
- Certificat Lean G036 inchangé : `experiments/lean_global_20261012/validation_036/verification.json`, SHA-256 `081b3272ab32d9b133ada111145dd85cafad29ea3f4e5e6cbaab8824fcaadab9`.

La source principale et son instantané de compilation ont la même empreinte. J’ai recalculé les empreintes de toutes les entrées des cinq cartes du certificat : les 17 artefacts 0.13, les 22 artefacts manuscrits antérieurs, les 35 artefacts de vérification 0.12, les 25 artefacts de vérification 0.11 et les 33 artefacts de vérification 0.10. Les 132 entrées concordent; aucune n’est manquante ou divergente. Cela confirme également la préservation de 0.12 et de ses artefacts.

## Comparaison mathématique et portée

La comparaison directe avec `main_v0_12.tex` montre seulement le changement des trois marqueurs de version et les deux précisions demandées : `q→∞` est maintenant énoncé explicitement dans le tableau G036 et dans le paragraphe de portée; les paramètres génériques sont définis avant `c=g/V`. Les 27 blocs d’énoncés et de preuves extraits sont identiques octet pour octet, les 15 références bibliographiques sont identiques, et les 114 identifiants Lean sont inchangés.

Les nouvelles définitions sont cohérentes avec les définitions compilées : `p=r/m`, `β=Tr/m−⌊Tr/m⌋`, `g=Tp(1−p)` et `V=T²p(1−p)−β(1−β)>0` sous `m,T≥2` et `0<r<m`; le quotient `g/V` est bien la pente scalaire GH employée dans le raccord. Le certificat conserve les mêmes compteurs G036 : 395 modules, 2538 déclarations auditées, 82 nouvelles déclarations et 14 modules recompilés.

La portée reste explicitement conditionnelle. Elle suppose une suite GH avec `q→∞`, orientation haute fixée le long du filtre et choisie indépendamment dans chaque mode, ainsi que les limites cellule par cellule `A_q/q→B` et `δ_q→δ`. Elle affirme la borne sur chaque cluster fini du gap mis à l’échelle et la divergence lorsque l’énergie limite vaut `+∞`. Le texte ne revendique ni limite complète, ni `limsup`, ni extraction de tous les minimiseurs/orientations, ni clôture de FCL-073 ou FCL-075. Le certificat conserve `goal_complete=false` et `novelty_established=false`.

## Compilation et rendu

Les métadonnées finales indiquent une compilation réussie (`returncode=0`), sans modification de la source pendant la compilation, avec Tectonic 0.17.0 en mode cache local et shell escape désactivé. Le certificat signale 32 pages, aucune référence non résolue, aucun caractère manquant et aucun texte hors page. Les 12 enregistrements de warnings typographiques ont les mêmes quatre types logiques que 0.12 (un overfull de 3.97133 pt et trois underfull, badness 2229, 4013 et 2443); `new_typographic_warnings` est vide.

L’inspection visuelle des pages 1, 18, 27, 28 et 29 confirme une mise en page lisible. La page 1 affiche bien la version 0.13. La page 27 rend lisibles les définitions ajoutées de `p`, `β`, `g`, `V` et `c`; la page 29, qui reçoit la pagination décalée, poursuit le statut G036 sans coupure ni débordement visible.

Conclusion : la synchronisation documentaire 0.13 concorde avec le certificat G036 annoncé et apporte les deux précisions d’hypothèses sans modifier les résultats mathématiques, le manuscrit 0.12 ou la portée ouverte du goal.
