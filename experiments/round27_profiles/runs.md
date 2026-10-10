# Commandes et essais conservés

Base annoncée `dd23b6b`. Périmètre exclusif : ce dossier et
`proofs/global_minimal_profile_question.md`. Helpers et archives antérieurs
lus sans modification. Shell `/bin/bash`, `login=false`, escalade requise
par l’environnement ; calculs séquentiels et alarmes 470 secondes.

1. `python3 experiments/round27_profiles/build.py experiments/round27_profiles/cases.json`
   teste les trois classes préannoncées, avec leur profil minimal équilibré
   ou identique. Durée initiale 0,104 s. m14 atteint AC, m15 et m33 échouent
   à l’équation propre ; les témoins rationnels proposés excluent pourtant
   tous leurs profils non minimaux.
2. La même commande complète les listes minimales des TROIS MÊMES classes,
   sans quatrième classe et sans recherche continue de noyaux. Seize profils
   au total, trois attainers AC et treize Farkas ; durée environ 0,53 s.
3. Après fixation du potentiel scalaire explicite des attainers AC, l’archive
   est régénérée. Ce choix permet un dual global vérifié cellule par cellule.
4. `python3 experiments/round27_profiles/check.py experiments/round27_profiles/cases.json`
   passe indépendamment : toutes les orbites et marges séparées, les treize
   Farkas, les témoins, UR et la comparaison à `g(N0+2)`, six graines CP,
   huit mutations invalides. Durée observée environ 0,57 s.
5. `python3 experiments/round27_profiles/reproduce.py` contrôle les empreintes,
   régénère une archive identique et relance le checker dans des enfants
   séquentiels. Les durées sont exclues des certificats déterministes.

Pour m15 et m33, quatre mélanges seulement ont été évalués : fractions de
B0 `0,1/100,1/10,1/2`, les autres poids provenant d’une phase I sur la face
de variance arithmétique. Leur meilleur témoin est le premier (`0`) dans
chaque cas. Aucun optimum de profil n’est déduit de ces évaluations.

Les treize Farkas n’impliquent pas l’irrationalité ; ils excluent seulement
l’égalité AC. Les valeurs globales m15 et m33 restent ouvertes. Aucun
contre-exemple global à la suffisance de N0 n’a été découvert dans ces
trois classes ; cette recherche bornée ne prouve pas sa validité générale.

Relecture finale EP, sans nouvelle expérience : les deux premiers certificats
exacts distincts de root dans `experiments/round27/exchangeable_certificate.json`
établissent l’optimalité des témoins 288/107 et 1567500/247501 pour leurs
profils identiques fixés. Ces résultats croisés sont ajoutés à la preuve ;
ils ne ferment pas les valeurs globales. La reproduction du présent lot
est relancée après mise à jour de son manifeste.
