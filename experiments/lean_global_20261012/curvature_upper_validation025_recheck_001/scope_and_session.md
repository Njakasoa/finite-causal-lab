# Reprise locale — courbure globale et majorant q⁻³ — 13 octobre 2026

La demande est satisfaite dans le cadre D6 : trois modes indépendants, seize coordonnées par mode, six labels bas et dix hauts. Ces preuves existaient depuis le jalon 009. Cette reprise les recompile et les audite, sans les présenter comme de nouveaux théorèmes ni comme une formalisation pour tous les formats IG.

## Courbure, hypothèses et bord

Dans `DegreeSix.Tensor.global_curvature_closed_domain`, les hypothèses sont exactement :

- A est un tenseur réel sur (Fin16)³ et A(e)≥0 pour toute cellule e ;
- a≥0 et A(e)≥a sur chaque cellule centrale, c’est-à-dire avec un ou deux labels hauts ; des cellules non centrales supplémentaires sont autorisées ;
- 1≤t≤7/6, extrémités comprises ;
- x:Fin3→Fin16→ℝ, avec x(r,i)≥0 et Σᵢx(r,i)³=1 pour chacun des trois modes séparément.

Pour y=normalizedReference(t), la conclusion est

    evaluate(A,x) + a/14155776 · Σ_(r,i)(x(r,i)³−y(r,i)³)²
      ≤ amgmTangent(A,y,x).

`global_curvature_manuscript_constant` donne aussi le dénominateur 83165184 du manuscrit. Les coordonnées nulles de x sont admises ; seule y est strictement positive, ce qui est démontré. Le défaut polynomial AM–GM et la coercivité du graphe prouvent l’inégalité sur tout le domaine fermé. Aucune dérivée aux coordonnées nulles n’est supposée. Le cas a=0 est valide, avec coefficient de courbure nul ; la coercivité stricte exige a>0. Le raccord p=x³ aux trois simplexes probabilistes fermés est déjà compilé dans la base025.

## Majorant de la norme et écart des minima

Le résultat intermédiaire `DegreeSix.Tensor.central_norm_gap_upper` suppose :

- q:ℕ et q≥6 ; deux couches réelles B≥0 ;
- B=0 hors des cellules autorisées de chaque couche centrale ;
- marge(B₀,r,i)+marge(B₁,r,i)=q+highIndicator(r,i) pour chaque r,i ;
- B(l,i,j,k)≥q/7200 sur toutes les cellules autorisées ;
- R≥0 et |marge(B₀,r,i)−relaxedDegree(q,r,i)|≤R pour chaque r,i.

Il conclut

    ν(mergedTensor B) ≤ λ_q + normGapConstant(R)/q³,
    normGapConstant(R) = 64·1800·16²·48²·47·R².

La tangente exacte a un résidu majoré par 2R/(3q). La complétion des carrés contre la courbure globale s’applique à tous les profils admissibles, bord compris, puis à leur vrai maximum.

`exists_uniform_rounded_tensor` construit réellement, pour tout q≥7200, un tenseur naturel de masse 16q+10 et les couches ci-dessus avec R=2880. Ainsi `DegreeSix.Tensor.integer_norm_gap_upper` a pour seule hypothèse finale q≥7200 et prouve

    0 ≤ M_q−λ_q ≤ 26488523603312640000/q³.

M_q est le vrai minimum de la norme multilinéaire sur les tenseurs naturels de masse 16q+10 ; λ_q est le vrai minimum sur les tenseurs réels non négatifs de cette masse et dont toutes les marges à un indice sont entières. La norme maximise sur les trois profils ℓ³ indépendants décrits plus haut. La décroissance q⁻³ concerne cet écart des minima. La norme elle-même est d’ordre q ; aucune distance entre tenseurs n’est affirmée. Aucune congruence, symétrie ou positivité d’un minimiseur n’est supposée dans le théorème final. La constante est explicite mais son optimalité n’est pas revendiquée.

## Vérification de cette reprise

Commande locale exécutée depuis la racine du dépôt :

    python3 experiments/lean_global_20261012/recheck_curvature_upper_validation025.py

Chaque compilation emploie `lake env lean -j2 -T4000000`, avec délai maximal 540 s. Les commandes complètes, sources, journaux et objets compilés sont archivés dans ce dossier. Résultats :

| Module | Code | Durée |
|---|---:|---:|
| TensorGlobalCurvature | 0 | 3,119 s |
| TensorIntegerNormUpper | 0 | 3,069 s |
| GlobalCurvatureAudit | 0 | 2,869 s |

Les 57 signatures et ensembles d’axiomes de l’audit correspondent à la base025. Seuls `propext`, `Classical.choice` et `Quot.sound` apparaissent. Aucun avertissement, `sorry`, `admit`, nouvel axiome ou `native_decide`. Lean 4.34.1, neuf dépendances locales épinglées, dont mathlib d13f23b723b8a846827a245b89c10fc7d3f11612. Une compilation Lean à la fois, deux threads.

Trois revues internes parallèles ont examiné la courbure, la chaîne du majorant et la traçabilité historique, sans édition ni compilation supplémentaire. Elles n’ont trouvé aucune lacune dans ces deux résultats D6. Les textes analytiques locaux relus incluent `proofs/eventual_layer_construction.md` (EC.1–EC.19) ; leurs versions générales ne sont pas déclarées formalisées par cette spécialisation. Aucune expertise ou vérification externe de nouveauté n’est revendiquée.

Le rapport `verification.json`, SHA256 eb6fbef65fc226e062eb7ab9f931fa2b6ee7a2ab43b4202d512af3fe8136ab46, confirme la conservation des 399 entrées gelées de 025, des 261 artefacts compilés certifiés et des 4976 fichiers historiques protégés. Les 19 sources Lean supplémentaires en développement ont également été conservées ; elles ne sont pas certifiées par ce contrôle. Registre inchangé : 262 affirmations scientifiques, 28 jalons formels. Aucun nouveau jalon n’est ajouté pour une recompilation de preuves inchangées.

HEAD bc21ff368d744a3890b8d0074ed60391d2708aed, manuscrit et PDF sont conservés. Tout reste local : aucun réseau, commit, push ou publication.

## Obligations qui restent ouvertes

Les résultats généraux pour d’autres nombres de modes/états, notamment les signatures complètes FCL-071 et FCL-072, ne sont pas clos. FCL-073 et FCL-075 gardent leur correspondance partielle. Le rattrapage PB général, les conséquences arithmétiques/de rigidité et la couverture exhaustive des 262 affirmations restent à achever. Les anciennes notes du jalon 009 mentionnant Taylor et le raccord causal D6 ouverts sont historiques : ces deux blocs ont depuis été compilés aux jalons 025 et 022. Ce contrôle ciblé ne clôt pas l’objectif intégral du laboratoire.
