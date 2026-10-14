# Exception matricielle GH.5 — portée locale

Nouveau module : `DegreeSix.GeneralTensorGHMatrixException`.
Sous `r>0`, `q≥1`, avec `T=2` et `m=2*r`, les identités finies exactes
sont `finiteGHK=1`, `finiteGHB=r` et `finiteGHA=2*r*q`. Elles impliquent
directement les deux divisibilités de `finiteGHIntegerCriterion`, sans
hypothèse de divisibilité ni de réalisation ajoutée.

`finite_gh_matrix_integer_minimum_eq` prouve l'égalité du vrai minimum
sur **tous** les tenseurs naturels admissibles et du minimum relaxé réel.
`finite_gh_matrix_integer_attainment` produit un tenseur naturel admissible
dont la norme réelle atteint ce minimum, avec
`finiteGHRowLayerProfile` complet. Ce dernier certificat contient les
marges individuelles `q/q+1`, le support dans les couches `1/2`, leurs
masses et les quatre degrés ; il est obtenu par la réalisation CP compilée
dans G032. Aucune restriction de support ou de marges n'est ajoutée au
domaine de minimisation initial.

Cette preuve donne l'existence mathématique du tenseur naturel ; elle
n'extrait pas de formule matricielle cyclique ni de construction à partir
d'une permutation explicite. La proposition cyclique issue de la
consultation Claude reste une piste séparée, non validée ici dans Lean.
L'énoncé est tensoriel, pas un raccord causal général ; FCL-071/072 et
les obligations opérationnelles demeurent ouverts. Aucune revendication
de nouveauté historique n'est faite sans audit des textes primaires.

Compilation locale : `flock -w45 /tmp/finite_causal_lab_lean.lock python3 -B
experiments/lean_general_eventual_20261013/compile.py
DegreeSix.GeneralTensorGHMatrixException --tag matrix_exception` ; `-j2`,
timeout 540 s. L'essai final
`matrix_exception_attempt_1791900307802034566_DegreeSix_GeneralTensorGHMatrixException`
a code retour 0 et journal vide. SHA-256 de la source finale :
`56a357fb5038225634bf4f1198d4335e147f34cb6e55f90539e1f0c5c42b49f2`.
Les deux essais antérieurs, dont le diagnostic de soustraction naturelle,
restent archivés avec source, journal et JSON. Aucun ancien module modifié.
