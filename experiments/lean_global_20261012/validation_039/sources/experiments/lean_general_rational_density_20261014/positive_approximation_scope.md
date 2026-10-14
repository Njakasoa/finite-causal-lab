# Approximation IG rationnelle positive — 14 octobre 2026

Délégation locale supplémentaire de root à Sol Max : nouveau module exclusif
`DegreeSix.GeneralTensorIGPositiveApproximation`, importé au-dessus des trois
modules de densité précédemment acceptés. Ces trois sources restent gelées.
Aucun goal partagé, registre, STATE, manuscrit ni fichier préexistant n’est modifié
par ce sous-agent.

## Interface exacte

Fixer m,T≥2,0<r<m, et une orientation `high : Fin T → Fin m → Bool` dont CHAQUE
ensemble haut a exactement r labels. `rowDominantLayerCells high r` est la vraie
union des couches k et k+1 si `layerRemainder m T r>0`, et la seule couche k si
ce reste est nul. Tous les quantificateurs de cellules portent sur le type fini
`Cell m T = Fin T → Fin m`.

`ig_positive_reference_exists` construit B0 réel tel que B0 soit IG faisable,
entièrement rationnel et possède un b0>0 minorant B0(e) pour TOUTE cellule
dominante. Le témoin B0 est la référence canonique littérale constante par couche,
transportée par les permutations indépendantes de G038 effectivement construites
à partir des fibres hautes/basses ; aucune permutation n’est postulée.

`gh_ig_positive_rational_energy_approx` prend en plus un B réel IG faisable, un
potentiel réel δ, une pente réelle c, un L réel tel que Φ(B,δ,c)≤(L:EReal), et τ>0.
Il construit C tel que :

- `ghIGLimitFeasible m T r high C` : toutes contraintes de masse, marges, support
  prescrit et degrés sont exactes ;
- `igRationalTensor C` ;
- ∃b>0,∀e∈`rowDominantLayerCells high r`, b≤C(e) ;
- Φ(C,δ,c)≤(L+τ:EReal).

La rationalisation conserve exactement les zéros du MELANGE intermédiaire.
Elle ne conserve pas nécessairement ceux du B initial : le mélange remplit le
support dominant précisément pour la localisation future. Aucun ordre
causal/action-observation ni nouvelle mémoire n’est ajouté à l’interface
présente ; le résultat concerne la fibre tensorielle IG préexistante.

## Preuve formalisée

`ig_canonical_reference_pos_on_dominant` lit les valeurs littérales par couche.
Sur la couche basse, la masse naturelle m−`layerRemainder` est strictement positive
par `layer_remainder_lt`. Sur la couche haute dominante, le reste est strictement
positif par définition de ce support. Un témoin e appartenant à sa couche prouve
que le dénominateur, cardinal de cette couche, est strictement positif. Aucun
raisonnement de connexité n’intervient.

`row_dominant_cells_relabel_mem_iff` transporte l’appartenance au support par le
vrai `cellRelabel`. La référence orientée est obtenue depuis
`ig_oriented_canonical_increment_exists` ; faisabilité et rationalité viennent
exactement de G038. La positivité précédente est transportée, puis
`positive_finset_uniform_lower_bound` construit un minorant commun par induction
sur le support fini, en prenant des minimums de nombres strictement positifs.

L≥0 est dérivé du test énergétique nul. Choisir
η=(τ/2)/(2(L+τ/2)) donne 0<η<1 et L/(1−η)≤L+τ/2. Le vrai mélange
M=(1−η)B+ηB0 est IG faisable et strictement positif sur chaque cellule dominante,
par non-négativité de B et positivité de B0. Le théorème G038
`ig_energy_mix_bound` donne Φ(M)≤L+τ/2 SANS hypothèse de finitude sur Φ(B0).
Appliquer `gh_ig_rational_energy_additive_approx` de la densité précédente avec
budget τ/2 produit un C rationnel faisable de mêmes zéros que M et d’énergie
≤L+τ. Puis C(e)≥0 et C(e)≠0 pour chaque cellule dominante donnent C(e)>0 ; le
lemme fini construit le minorant commun final b>0.

Le cas T=2 à reste nul est inclus dans cette construction. Il n’est pas déclaré
satisfaire une inégalité de Poincaré de support : l’exclusion exceptionnelle des
lemmes de localisation reste exactement celle des modules G039 préexistants.
Aucune graine minimale ni énergie finie de toutes les cibles n’est affirmée.

## Compilation et audit

Chaque essai est conservé séparément en source `.lean`, journal `.log` et rapport
`.json`, avec paramètres, empreintes, durée, code retour et vérification de source
inchangée pendant compilation. Les essais utilisent la commande dédiée :

```text
flock -w 45 /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_rational_density_20261014/compile.py DegreeSix.GeneralTensorIGPositiveApproximation --tag positive_approx
```

Le lanceur impose 540s, -j2 et un verrou partagé. Les trois premiers essais
échoués sont conservés : réduction des appartenances au support et coercitions
réelles. Le quatrième compile avec des avertissements de noms conditionnels
anciens et séquences tactiques ; le cinquième compile avec journal vide. Les
avertissements sont corrigés dans la nouvelle source seulement. Un audit
`#print axioms` des CINQ déclarations est exécuté et conservé ; ces commandes
sont retirées avant la compilation finale. Le contrôle final doit vérifier le
code0, le journal vide, l’absence de commandes d’audit/termes interdits et
l’égalité des empreintes source/snapshot.

## Limites

Ce lot fournit le témoin positif rationnel à énergie presque minimale nécessaire
au futur limsup entier par classe. Il ne prouve pas seul ce limsup, l’égalité de
limite FCL-075, le pont causal FCL-073 ou les correspondances générales/D6 et
opérationnelles. Les autres obligations historiques restent ouvertes dans leur
portée préexistante, jusqu’aux raccords root compilés. Aucune nouveauté historique
n’est établie et aucun nouvel audit primaire extérieur n’est mené. Aucun réseau,
appel Claude, publication, push, contact, paiement, changement de licence ou
commit. Les échanges avec root et `general_profile_bound` utilisent uniquement
la collaboration locale explicitement autorisée.

## État final validé

Source finale SHA256 `77a85b947a4d7b6bee1a16e9ac19fd6f9397590d7be12f3fa5dc4f8d7e974ee6` ; dernier rapport
`positive_approx_attempt_1791927692214695125_DegreeSix_GeneralTensorIGPositiveApproximation.json`. Compilation réellement exécutée : code0,
journal vide, source inchangée, 3.820s.
7 essais conservés, dont 3 échecs, soit 21 traces source/journal/paramètres. Aucun timeout.
Audit des cinq déclarations : uniquement propext, Classical.choice et Quot.sound.
Les empreintes des trois modules de densité précédemment gelés sont contrôlées
et identiques aux versions remises au parent. Le terminal positif est transmis
à root et à general_profile_bound ; aucun raccord de classe n’est attribué à ce
seul module.
