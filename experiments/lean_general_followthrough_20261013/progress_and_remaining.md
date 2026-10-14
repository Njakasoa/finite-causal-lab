# Avancement réel et prochaine étape — 13 octobre 2026

Classification du tour précédent : **progrès**, avec PB général compilé
G028 et manuscrit0.4. Classification de ce tour : **progrès**, par onze
nouvelles sources de preuve, leurs contre-revues et l’audit de156 signatures.
Le nouvel état ne réduit pas l’objectif aux résultats déjà obtenus.

| Exigence de l’objectif | Évidence actuelle | Portée / suite nécessaire |
|---|---|---|
| PB général, retour canonique et CP | G028 ; `PBGeneral.ig_physical_canonical_minimum`, `ig_physical_minimum_of_nonempty_class` | Clos sur les classes admissibles non vides et profils éventuellement CP ; pas de classement à petit q. |
| Véritable noyau spectral général | `GeneralTensorNorm` et `GeneralTensorScalarReference` | Domaines indépendants fermés, candidat CP réel et égalité de norme sous racine positive stationnaire ; existence/unicité de la racine et réduction globale à GH ouvertes. |
| Construction entière générale FCL-071 | Preuve analytique ; CP général compilé | Majorant spectral O(q^-3) pour chaque m,T,r fixé encore à formaliser hors D6. |
| Structure de tous les minimiseurs FCL-072 | Preuve analytique ; D6 compilé | Lissage, équilibrage et centralité généraux pour TOUS les minimiseurs encore ouverts. |
| Limite IG et interprétation causale générales | D6 compilé ; PB général compilé | Limites, énergies générales et raccord minimax hors D6 encore ouverts ; toutes les mémoires restent à expliciter pour chaque format. |
| Corps collectif des optima NP53.1 | `Arithmetic.eventual_cp_optimal_spatial_field` | Inclusion universelle, cellule irrationnelle, degré divisible par6 sous algébricité des4096 cellules ; degré minimal du champ du témoin particulier distinct et ouvert. |
| Rayons proches / incréments fixes NP53.2–3 | `near_affine_ray_fixed_structure` | Orientation et support fixes dérivés du vrai défaut ; profil de première couche, raccord incrément entier→rayon et liminf strict encore ouverts. |
| Séparation quantitative NP53.4 | `pencil_energy_uniform_rational_separation` | den(x)^-6 compilé ; N^-270 conditionnel à une borne de hauteur encore à prouver pour les vraies énergies rationnelles. |
| Semilinéarité / Presburger NP53.5–6 | Preuves analytiques, contrôles exacts historiques | Formalisation complète encore ouverte. |
| Contre-exemples historiques | FCL-083 et FCL-135 compilés dans ce lot |083 : noyau énergétique et variance universelle ; comparaison avant/après échange distincte.135 : CP éventuel mod42 et tout orbitope. Ce lot n’épuise pas les262 affirmations. |
| Exigences pondérées et anciennes normalisations | Notes analytiques et registre historique | Correspondance formelle exhaustive encore à établir. |
| Manuscrit synchronisé | Version0.5 et PDF WSL validés dans ce tour |25 pages,47 noms Lean contrôlés ;14 énoncés,13 preuves,15 références conservés. Versions0.2–0.4 préservées. |
| Nouveauté / antériorité | Audit primaire antérieur conservé | Aucun nouvel audit externe dans ce tour ; nouveauté non établie. |

Prochaine étape mathématique : démontrer l’existence de la racine positive
GH.4 pour les masses pertinentes (cas extrêmes k=0 et k=T−1 inclus), puis
retirer cette hypothèse du certificat de norme du candidat CP. Ensuite,
identifier le vrai minimum relaxé général et reprendre la construction
entière et la stabilité de tous les minimiseurs. En parallèle restent le
corps minimal du témoin D6, le liminf des incréments fixes et la hauteur
rationnelle. Aucune de ces tâches n’est déclarée achevée par le présent
certificat.

Tout demeure dans le dépôt local, sans commit ni publication. Les sous-agents
de ce lot utilisent Sol, effort Max, jamais Ultra.

Le PDF0.5 a passé `PASS_WSL_MANUSCRIPT_V0_5_FOLLOWTHROUGH_SYNC`, SHA
446ddcb16bf9ef714601cf4edae06cffc448c26bd0256cbd8cff18d1c648b732.
La note `next_general_gh_root_plan.md` prépare la racine GH par un intervalle
explicite et le théorème des valeurs intermédiaires. C’est un plan analytique
local, non une nouvelle formalisation compilée ; il ne ferme aucune ligne
ouverte de ce tableau.

Le rejeu G029 a réussi :322 modules,2020 déclarations publiques auditées,156 nouveaux théorèmes ;12 nouveaux modules fraîchement compilés,310 objets et466 entrées G028 conservés. SHA du rapport :1352a39d5960144e1e65d1c8cd1fd46ce552205af13e6200c1cc7c3417d9acbd. Les109 essais Lean de développement (62 réussis,47 échoués) sont archivés ; le précontrôle Python initial et son correctif restent tracés dans preflight001*.
