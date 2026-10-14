# Revue indépendante du finalizer G031 / manuscrit 0.7

13 octobre 2026, **avant exécution**. Lecture seule de
`finalize.py` (SHA-256
`7da65450cfe8371446e6dad6d71567e7b9753d080f5e4b52fcffbeecaf5d4810`),
de `experiments/lean_general_gh_minimizers_20261013/verify.py`, du
rapport G031 et du registre courant. Je n'ai exécuté ni `--finalize`
ni `--check`, ni compilé le PDF, ni modifié le registre ou les documents.

## Correspondance scientifique et registre

Le rapport G031 actuellement présent a le SHA-256
`c8b42f60850bcd0db2b3aa9cd33cd64019b600ffcbff4107160d6b0e1b0924f9`,
le statut `PASS_LEAN_GENERAL_GH_ALL_MINIMIZERS`, 340 modules,
2162 déclarations auditées dont 57 nouvelles, et neuf recompilations
fraîches. Son objet `general_gh_minimizers_scope` est identique au
`scope.json` local (SHA-256
`6648b6c62c43c141828c4eda2dd05ab77b7816b168d380caec63bf1c6710fa3a`).
Il attribue `full_claim_closed: true` à FCL-061 **dans la portée précise**
des tenseurs réels non négatifs, marges à un indice naturelles,
`m,T≥2`, `q≥1`, `0<r<m`, vraie norme sur potentiels indépendants.
L'énoncé original de FCL-061 dans le registre décrit cette portée, la
valeur, l'unique maximum scalaire `z>1` et tous les minimiseurs. La
modification prévue retire la mention de formalisation partielle et
ajoute la formalisation complète **qualifiée tensorielle** ; elle ne
réécrit pas l'énoncé. Elle conserve explicitement les obligations
GH.5 entier/FCL-062, FCL-071/072, IG causal général et NP53.

Le registre courant a 262 affirmations et 32 jalons, et son SHA-256
`3bfeb07e155f5690d1b1e6b4ccabecdb42b27c6531fc35688dc64eb1c37ce048`
est identique au `registry_before.json` gelé. Le finalizer part d'une
copie profonde de cet instantané, ne remplace que les champs `status`,
`evidence` et `formal_correspondence` de FCL-061, puis ajoute un jalon
Lean et un brouillon/sortie de manuscrit. Son `check()` exige ensuite
262 affirmations, 33 jalons, la conservation exacte de **toutes** les
autres affirmations (donc FCL-062 et PB/FCL-140), des anciennes entrées
de jalons et de manuscrits, ainsi que des autres clés du registre.
Il vérifie aussi que la nouvelle correspondance FCL-061 est exactement
celle du rapport G031 et que l'énoncé de la revendication est inchangé.

## Documents, provenance et intégrité

Les dix documents de synthèse visés existent et ne contiennent pas
encore le titre du nouveau jalon. Le texte inséré présente la
classification FCL-061 comme tensorielle, limite PB/FCL-140 à la portée
G028 éventuellement CP, et laisse ouverts FCL-062/GH.5, FCL-071/072,
les limites IG, hauteur, rayons et Presburger. Les liens au certificat
G031 sont rendus relativement à chaque document. La source 0.7 et son
PDF sont produits par les scripts distincts `prepare.py`,
`compile_wsl.py`, `verify.py`; ce dernier contrôle la reproduction
depuis 0.6, les 14 énoncés, 13 preuves, 15 références et les empreintes
du rendu. `finalize.py` exige le statut du certificat PDF, son lien au
SHA G031 et les empreintes de chaque artefact déclaré avant de muter.

Le contrôle `v.check(folder)` revalide G031 et préserve les 526 entrées
G030, les 331 objets antérieurs, les neuf dépendances épinglées, les
4976 fichiers protégés et les manuscrits 0.2–0.6. Le finalizer ajoute
un `final_integrity.json` qui hache le registre, les dix documents,
les scripts, le certificat et les artefacts PDF, les essais archivés et
les revues requises. La version relue place désormais l'existence des
notes requises **avant** les écritures. Son `check()` compare statut,
chemin, SHA G031, `goal_complete=false`, `no_commit=true`, l'ensemble
exact des chemins attendus et toutes leurs empreintes ; il revalide
aussi les empreintes du certificat PDF. La correction élimine les deux
faiblesses relevées dans une lecture initiale : contrôle tardif des
notes et test seulement partiel du manifeste d'intégrité.

## Condition préalable à l'exécution

Au moment de cette revue, `verification.json` du PDF, sa
`internal_review.md`, `verification_independent_review.md` et
`progress_and_remaining.md` n'existent pas encore. Le présent rapport
fournit la cinquième pièce, `finalization_independent_review.md` ; la
revue Lean `validation_independent_review.md` existe. Il faut terminer
la compilation/vérification PDF et créer les trois autres notes **avant**
`--finalize`. L'absence du certificat PDF entraîne un échec sans
mutation ; les notes sont maintenant testées avant mutation également.

Verdict sur la version relue : **aucun bloquant logique restant dans le
finalizer**, sous réserve des artefacts et notes précédents. Ce verdict
est statique ; seul l'exécution de `--finalize` suivie de `--check`
pourra constater la synchronisation effective et ses empreintes finales.

## Addendum avant finalisation

La version finale relue de `finalize.py` porte le SHA-256
`c84bdf76990215a0e84762154f34a73a1be77e6203c087625fe3c165c2fa27bf`.
Son **unique delta textuel** par rapport à la version auditée ci-dessus
est l'ajout de `visual_review.md` à deux listes : les `required_notes`
contrôlées avant toute mutation et les `expected` dont les empreintes
sont exigées par `check()`. La suppression en mémoire de ces deux seules
occurrences redonne exactement le SHA antérieur
`7da65450cfe8371446e6dad6d71567e7b9753d080f5e4b52fcffbeecaf5d4810`.
`visual_review.md` est présent ; certificat PDF et autres revues restent
des préconditions, non une finalisation déjà constatée. Le registre garde
à cet instant son SHA antérieur `3bfeb07e155f5690d1b1e6b4ccabecdb42b27c6531fc35688dc64eb1c37ce048`.
