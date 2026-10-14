# Revue indépendante — exception matricielle GH.5

Date : 13 octobre 2026. Revue locale de `DegreeSix.GeneralTensorGHMatrixException`, de sa note de portée et de son archive de compilation. Aucun fichier Lean ni goal n’a été modifié.

## Source et compilation

- Source : `formal/degree_six/DegreeSix/GeneralTensorGHMatrixException.lean`.
- SHA-256 vérifié sur la source et son snapshot d’essai : `56a357fb5038225634bf4f1198d4335e147f34cb6e55f90539e1f0c5c42b49f2`.
- JSON d’audit : `matrix_exception_attempt_1791900307802034566_DegreeSix_GeneralTensorGHMatrixException.json` ; code retour `0`, délai maximal `540 s`, durée `3.524 s`, `-j2`, source inchangée pendant la compilation.
- Le journal correspondant est vide ; son SHA-256 est `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

## Vérification mathématique et portée

Les hypothèses sont `r > 0`, `q ≥ 1`, horizon `T = 2` et format `m = 2r`. Les identités finies établies donnent `finiteGHK = 1`, `finiteGHB = r` et `finiteGHA = 2rq`. Elles rendent automatiquement vraies les deux divisibilités GH.5 : chacune se réduit à `2r ∣ 2rq`. La preuve ne prend donc aucune divisibilité ou réalisation comme hypothèse.

Le critère d’équivalence importé donne alors l’égalité entre le vrai minimum sur tout le domaine des tenseurs à cellules naturelles et le minimum relaxé. La preuve d’`finite_gh_matrix_integer_minimizer_profile` obtient ensuite un témoin naturel dans `integerDomain`, avec norme égale au minimum et profil complet de couches. Elle passe par le théorème de réalisation CP compilé `finite_gh_integer_construct_profile`, puis par le critère suffisant du profil.

La conclusion est une **existence** de matrice/tensor naturel admissible et une égalité des minima. Elle ne fournit pas de matrice cyclique explicite, de permutation réalisatrice ni de formule fermée pour les cellules du témoin. La piste cyclique mentionnée dans la note de portée demeure donc séparée et n’est pas validée par ce module. Le résultat est un cas spécial `T=2, m=2r` ; il ne clôt pas FCL-071/072 ni un raccord causal général.

La portée décrite dans la note locale concorde avec les signatures et la preuve inspectées. Cette revue confirme la compilation archivée et la portée de l’énoncé, sans établir de nouveauté historique ni remplacer un audit des sources primaires.
