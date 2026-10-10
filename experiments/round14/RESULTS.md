# Quatre tours et deux états : résultat global et reproduction exacte

10 octobre 2026, treizième jalon local, boucle quatorze.

Le théorème [FG](../../proofs/binary_four_round_global.md) détermine
l'optimum robuste pour tout nombre de préparations et classe tous les
calendriers optimaux. Pour n=2q+1, ils sont les tenseurs de cellules
01:1, 02:13:u, 03:12:v, 023:123:1, avec u+v=q−1. Tous les partages
ont la même norme ; floor((q−1)/2)+1 orbites subsistent. La notation
02:13:u signifie que les cellules02 et13 ont chacune multiplicité u.
Les formules scalaires, le cas n3 et les cas pairs sont dans la preuve.

Un même encodeur et un même transducteur servent toutes les préparations
et politiques adaptatives. L'action précède l'observation ; deux états
persistent avant et après émission, le temps est externe et aucun registre
ou aléa partagé persistant n'est gratuit. Les noyaux sont réels à l'optimum ;
les certificats contiennent des approximants rationnels positifs.

## Résultats effectivement vérifiés

| Contrôle | Résultat |
|---|---:|
| Modèles rationnels | 19 |
| Noyaux normalisés | 152 |
| Produits de mots constants | 675 |
| Plus grand nombre de préparations d'un modèle | 201 |
| Écart absolu entre succès et borne supérieure | <2^−96 |
| Écart relatif | <2^−80 |
| Types équilibrés n9/n11 | 799 |
| Exclusions rationnelles | 794 |
| Orbites optimales n9/n11 | 2 et3 |
| Tenseurs équilibrés orientés couverts | 11 191 |
| Tenseurs couverts avec exclusion des autres marges | 9 033 664 |
| Arrondis duaux infructueux conservés | 68 |
| Essais des petits témoins, échecs inclus | 108, dont101 échecs |

La recherche flottante a guidé les candidats. Le vérificateur exact des
exclusions n'utilise pas son solveur, et le vérificateur des modèles
n'importe pas leur constructeur. Les tests des trois petits témoins
recalculent leurs fractions depuis quatre blocs explicites. Les millions
de tenseurs sont couverts par quotient et exclusion analytique ; ils ne
sont pas tous énumérés individuellement.

La preuve pour tout n utilise FB (équilibre), FL (couches extérieures
pour q>=4), trois témoins rationnels (petits q), puis BF (classification
dans les couches). Elle ne prend aucune recherche finie pour prémisse.
La borne supérieure des certificats utilise explicitement cette preuve
analytique. Les nouveaux certificats n'énumèrent pas les lois complètes
ni tous les arbres de politiques adaptatives.

## Commandes et provenance

```bash
python3 -B -m experiments.round14.reproduce
python3 -B reproduce.py
```

Le premier lancement archivé a utilisé
`python3 -B -m experiments.round14.reproduce --report experiments/round14/reproduction.json`.
Il a pris 0,863 s. Tous les certificats et diagnostics régénérés sont
identiques octet par octet ; dix sources et quinze archives, dont quatre
preuves, sont protégées par SHA256. Le rapport refuse l'écrasement.
Les régénérations ultérieures utilisent des répertoires temporaires,
un seul calcul à la fois et une limite de 590 secondes.

| Archive | SHA256 |
|---|---|
| Modèles | `0856597b01b4f670cbe9d602df08c8dcabcb31ca36da235d95e081bed298bea2` |
| Exclusions | `17954d0ca596124661335dd7ab8ad7d64ea69ff595192effda6a2f611557ec02` |
| Petits témoins | `489c18cdf893c5b7d5dedb369f2e22dc4e33caa718b424e734a17b23cdc73039` |

Le [test initial défectueux](../../reports/round14_test_correction.md)
est conservé et expliqué : sa mutation laissait la probabilité inchangée.
Les autres échecs d'arrondi sont conservés dans les archives correspondantes.
La reconstruction des petits témoins est postérieure à leur découverte et
est étiquetée comme telle. Aucun journal antérieur n'est supposé.

La [revue contradictoire](../../reports/round14_review.md) ne relève pas
de défaut dans les preuves et le vérificateur. L'[audit primaire](../../literature/round14.md)
attribue les outils connus sans établir la priorité du résultat. Aucune
formalisation compilée, publication ou percée majeure certifiée.


## Validation globale

`python3 -B reproduce.py` : 230 tests PASS en51,448s, puis toutes les
reproductions PASS ; durée totale122,806s. Le journal complet est
[round14_validation.log](../../reports/round14_validation.log).
Aucun fichier du noyau src ni ancien certificat n'a été modifié.
