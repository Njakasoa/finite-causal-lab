# Lot24 — contre-revue quartique et transfert équilibré

Travail local du sous-agent Sol6.1Max, 10 octobre2026. Propriété exclusive :
ce répertoire et `proofs/asymmetric_profile_structure.md`. Aucun commit,
push, dépendance ou effet externe.

## Résultat principal vérifié

Le candidat du parent, m4,T3,r1,q2mod3, avec triplets bas
(-10,0,10),(-11,0,11),(-14,0,14) et charges hautes nulles, a une énergie
optimale irrationnelle de degré4, E≈282.8098347301651. Le profil est CP
réalisable à q=44 puis dans toute la classe au-dessus de ce seuil.

`review_quartic.py` construit indépendamment le primal et son dual dans
Q[v]/P, puis vérifie les54cellules : marges par couche, L_Bh=delta,
54inégalités duales, complémentarité et énergie égale à la valeur duale.
Les18masses positives et20cellules tendues sont explicites.
L'irréductibilité du polynôme de E est vérifiée modulo2 ; celle de P modulo17.
Les signes reposent exclusivement sur des intervalles rationnels.

Le vérificateur indépendant du parent, sans import du constructeur ou du
solveur, accepte le certificat final : `independent_parent_check.json`.

`optimal_rank.py` prouve aussi l'unicité du primal : rang des marges16,
rang des marges et contraintes inverses20 sur les20colonnes tendues. Un
certificat compact modulo13, v→5, conserve le rang20. Les cellules7et13
(indexation zéro) sont tendues mais forcément nulles.

Il s'agit de l'optimum d'un profil fixé. La constante globale IG de cette
classe vaut zéro grâce au profil nul. Le profil quartique a trois valeurs
basses et n'est pas équilibré au sens de BR. Aucune irrationalité globale,
aucune nouveauté historique ni formalisation compilée n'est revendiquée.

## Contre-exemple préservé

Le transport haut antitrié uniforme n'est pas optimal pour tous les
potentiels ordonnés. Pour(1,2,10), son coût292/3 dépasse celui d'un
transport faisable de coût92. Le certificat conserve les54poids rationnels
et vérifie toutes les marges hautes. Cette réserve ne touche pas le
candidat quartique, dont les54inégalités duales sont contrôlées directement.

## Transfert borné vers des blocs équilibrés

Six profils m8,T3,r3,q1mod45 ont au plus deux charges adjacentes dans chacun
des blocs mode/type. Le correctif haut j_t−4/3 est paramétré par trois
entiers de somme4. Tous six se ferment rationnellement, avec graines CP
à q=91, égalités inverses et duals globaux indépendamment vérifiés.

| j | Énergie rationnelle |
|---|---|
| (-10,4,10) | 152313608/2134253 |
| (-5,4,5) | 142593054/6728959 |
| (-4,-1,9) | 7499160/238717 |
| (-4,2,6) | 4153512/238717 |
| (-2,1,5) | 5069896047083/568183234984 |
| (0,1,3) | 103402791/44711638 |

Les archives initiales contiennent quatre fermetures et deux échecs de
support. Les reprises exactes, conservées séparément, ferment ces deuxcas.
Ce petit lot n'est ni une classification ni une obstruction générale.
La découverte initiale réellement non antisymétrique est conservée dans
`discovery_initial.json` : elle reste numérique et n'établit aucune
irrationalité.

## Reproduction, échecs et empreintes

```bash
python3 -B experiments/round24_asymmetric/reproduce.py
python3 -B certificates/irrational_profile.py experiments/round24_asymmetric/quartic_review.json
```

La reproduction régénère les trois artefacts exacts et compare leurs octets
aux archives ; PASS en1,125secondes. Les archives de découverte ne sont pas
régénérées : leurs certificats rationnels sont vérifiés indépendamment.
Aucun résultat flottant n'est utilisé comme preuve.

Le premier échec de programmation du vérificateur, un NameError, reste dans
`quartic_review_failed_name.log`. Les échecs des deux supports initiaux et
leurs paramètres restent dans `balanced_transfer.json`, et toutes les
reprises dans `balanced_refinement.json`.

Toutes les commandes utilisent Python standard, au plus un processus de
calcul dans ce lot et une alarme de480secondes par expérience. La plus
longue expérience achevée dure27,422secondes. `manifest.json` conserve les
empreintes du lot, de sa note et des helpers importés.
