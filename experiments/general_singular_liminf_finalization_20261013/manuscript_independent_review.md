# Contre-revue indépendante du manuscrit 0.12-local

## Certificat et empreintes

Je n’ai pas relancé le vérificateur d’installation. J’ai contrôlé directement le certificat final [verification.json](../manuscript_general_singular_liminf_sync_20261013/verification.json), dont le SHA256 est `ce40ea1ddce7e3fb5327b1f9ff8f1bb2c2ede3ccea6b01466b802792e6e3a1b8`. Son statut est `PASS_WSL_MANUSCRIPT_V0_12_GENERAL_SINGULAR_LIMINF_SYNC`, avec 31 pages et un SHA Lean G036 aligné sur `081b3272ab32d9b133ada111145dd85cafad29ea3f4e5e6cbaab8824fcaadab9`.

Les empreintes indiquées par le certificat correspondent aux fichiers présents : source 0.12 `14cb9222b04eb34fee16a06ab0803d3c296cb68499d44d0dffdfe9b8859e2f9c`, PDF `7583a607c328ad4d7ebdbbf6953988e5441d432b239631cc2f08b63f62f123da`. Les deux correspondent aussi aux snapshots de préparation et de compilation 003. J’ai comparé chaque entrée des quatre tables d’empreintes : les 35 artefacts 0.12, les 20 artefacts manuscrits précédents, les 25 artefacts du certificat 0.11 et les 33 artefacts du certificat 0.10 concordent tous avec le disque. Le SHA du certificat local 0.11 (`b4429084117bc928762bf461dbf5becda0d7e64c226ebf056f40c0b09802596e`) et celui de G036 sont également ceux référencés par le certificat final.

Les identifiants Lean sont 114 au total, sans doublon : les 104 noms de 0.11 sont tous conservés et les dix noms nouveaux correspondent exactement à la liste `NEW_NAMES` de `prepare.py` et aux déclarations auditées G036. Les 14 énoncés, 13 preuves et 15 références bibliographiques sont inchangés : j’ai comparé les blocs theorem/proof et la bibliographie directement entre les sources 0.11 et 0.12; leurs textes sont identiques.

## Portée mathématique et présentation

Le passage G036 reste un résultat de minoration conditionnel. Il fixe `high` le long du filtre, tout en permettant un choix indépendant dans chaque mode. Il suppose la structure GH éventuelle et les convergences cellule par cellule `A_q/q → B` et de profil centré `δ_q → δ`. Pour tout cluster fini `L` du vrai écart `q³(ν(A_q)−λ_q)`, il énonce bien `Φ(B,δ) ≤ L`; si `Φ(B,δ)=+∞`, le même écart diverge. Il n’annonce ni borne limsup, ni récupération de toutes les classes, ni limite complète FCL-075, ni pont causal FCL-073. Cette portée correspond aux signatures G036 relues : le raccord GH est conditionnel et la norme est reliée exactement au minimum relaxé `λ_q`.

La formule de `Graph_B` est cohérente avec Lean : le texte somme `B_e` fois les différences au carré sur `s<t`, donc sur les paires non ordonnées de modes. La définition Lean est la moitié de la somme ordonnée; le facteur `m/(2T²)` dans les coordonnées physiques est ainsi le bon facteur. L’énergie est un supremum étendu sur les directions centrées, sans hypothèse de connexité ni de positivité stricte des cellules.

J’ai inspecté visuellement les pages 1, 18, 25, 27 et 28 du PDF final. Le statut et le résumé sont lisibles en page 1; la table de certificat est lisible en page 18; la longue ligne de couverture G036 reste dans la page en page 25; le paragraphe G036, le choix d’orientation et la formule de graphe restent lisibles en page 27; la frontière de portée continue sans formule tronquée en page 28. L’extraction du certificat indique zéro texte hors page, aucune référence non résolue et aucun caractère manquant.

Les quatre avertissements typographiques distincts sont les mêmes que dans 0.11 : l’unique débordement `Overfull \hbox` de 3.97133 pt et les trois avertissements `Underfull \hbox` de badness 2229, 4013 et 2443. Les doublons console/journal sont conservés dans le certificat; aucun avertissement typographique nouveau n’apparaît dans la compilation finale.

Les trois compilations sont archivées avec leur JSON, source et journaux. La première a échoué (`returncode=1`) sur une accentuation entrée en mode math, puis les essais 002 et 003 ont réussi (`returncode=0`). L’essai 003 utilise la source inchangée pendant la compilation, le Tectonic WSL2 épinglé, le cache local seul et shell escape désactivé; l’upload et la publication sont déclarés faux. Les trois snapshots de préparation sont conservés.

## Précisions éditoriales

La portée formelle exige explicitement `q → ∞` (`hq : Tendsto q l atTop`). La prose G036 parle d’une suite, d’un filtre et de clusters, ce qui suggère cette limite, mais ne l’écrit pas littéralement dans la ligne de tableau. Ajouter `q → ∞` rendrait le quantificateur immédiatement vérifiable par le lecteur.

La notation générique `c=g/V` est également sous-définie dans le texte : les paragraphes G034/G035 emploient déjà `g` et `V`, avec `V>0` et les valeurs du cas D6, sans donner leur formule générique pour `m,T,r`. La remplacer par « pente scalaire GH » avec sa définition, ou par la notation du certificat `scalarRootSlope(m,T,r)`, éviterait cette ambiguïté. Ces deux remarques concernent la précision de la prose; les identités et la portée du résultat compilé sont cohérentes.

Le certificat conserve `novelty_established=false` et `goal_complete=false`; le texte garde FCL-073 et FCL-075 intégralement ouverts et n’annonce aucune publication. Aucun fichier du pipeline manuscrit, du lot Lean, du registre ou de `STATE.md` n’a été modifié dans cette contre-revue.
