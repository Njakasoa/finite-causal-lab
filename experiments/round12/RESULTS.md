# Boucle douze : reproduction des certificats binaires à trois tours

10 octobre 2026. Python standard, un processus de calcul, limite de
590 secondes pour le reproducteur. Aucune source ni archive gelée de
`round12_search` ou `round11_counterexamples` n'est modifiée.

Le contrat utilise un même encodeur informé E et un même transducteur
à deux états pour toutes les préparations, trois émissions, une horloge
externe et aucun aléa commun persistant. L'erreur robuste vaut un moins
le succès minimal de reproduction du mot constant. Le transfert modulaire
et la forme normale sont des dépendances analytiques explicites.

## Couverture exacte des certificats

| Labels | Tenseurs entiers couverts | Types de calendriers | Types strictement exclus |
|---:|---:|---:|---:|
| 9 | 11 440 | 336 | 335 |
| 11 | 31 824 | 862 | 861 |
| 13 | 77 520 | 1 987 | 1 986 |
| Total | 120 784 | 3 185 | 3 182 |

Dans chaque cas, une seule orbite de calendriers reste optimale sous les
permutations des trois tours et les échanges des blocs. Le certificat
compare un témoin primal rationnel à une borne duale stricte pour chaque
concurrent. L'évaluation flottante ne sert qu'à proposer des poids entiers.
La vérification des exclusions emploie uniquement des puissances rationnelles.

Cette reproduction ne prouve ni une formule universelle en q ni une valeur
fermée du succès. Les autres preuves de la boucle ont leur portée analytique
propre. Les distinctions sont détaillées dans
`proofs/binary_three_round_counterexamples.md`.

## Reproduire sans écraser les archives

```sh
python3 experiments/round12/reproduce.py
```

Le programme contrôle les empreintes du manifeste gelé et du rapport de
référence, reconstruit le certificat dans un `TemporaryDirectory` via
`build(output_dir=...)`, compare ses octets et ceux des diagnostics, puis
relance le vérificateur exact sur le fichier régénéré. Il contrôle de nouveau
toutes les empreintes protégées avant de terminer. La découverte flottante
n'est pas relancée. La génération et la vérification se font dans le même
processus, successivement, avec un budget total de 590 secondes.

La reproduction initiale a réussi en 48,985 secondes : reconstruction
25,749 secondes, puis vérification autonome 23,212 secondes. Les octets du
certificat et des diagnostics sont identiques ; toutes les sources et archives
protégées ont conservé leurs empreintes.

Le rapport initial est créé, sans écrasement possible, par :

```sh
python3 experiments/round12/reproduce.py --report experiments/round12/reproduction.json
```

`reproduction.json` conserve les versions, empreintes définitives des sources
et des tests, archives, étapes, durées et résultats. Ses clés de couverture
pour le lanceur général sont `covered_tensors`, `verified_types` et
`excluded_types`. L'option `--report` sert à créer un nouveau rapport ; les
reproductions ordinaires utilisent la commande sans option et vérifient ce
rapport enregistré.

L'empreinte du certificat gelé est
`875551c6b26d8b5b853479fe907edd73fd9fd86c6b1236ab16de308cb8b519fd`.

## Tests ciblés

```sh
python3 -m unittest discover -s tests -p test_binary_three_round_certificates.py -v
```

Le fichier contient treize tests significatifs : une vérification complète,
dix corruptions ciblées et deux petits témoins analytiques. Les mutations
portent sur le premier cas pour éviter de réénumérer n=13 à chaque rejet.
Elles couvrent une exclusion manquante ou dupliquée, une probabilité primale
incorrecte, un succès fictif, des poids duaux valides mais incapables de
prouver l'exclusion, les champs non autorisés, un seuil négatif, un flottant,
un booléen et un tenseur contenant une valeur négative malgré sa bonne somme.

Les onze tests initiaux ont passé en 33,427 secondes. Les deux tests ajoutés
ensuite, sélectionnés par `-k small`, ont passé en 0,005 seconde. Ainsi les
treize tests différents ont été validés en deux exécutions ciblées, sans
répéter inutilement la vérification complète.

Les petits tests développent les labels individuels, recalculent les six
sommes de blocs, toutes les probabilités normalisées et les produits de
succès. Ils vérifient ensuite exactement les deux bornes de coins de
l'annexe 8 de `proofs/binary_three_round_construction.md` :

- q=2 : seuil 59/1000, borne 876/341 et différence entière 9 240 184 ;
- q=3 : seuil 9/400, borne 4400/1241 et différence entière 2 159 791 600.

L'argument analytique qui étend ces bornes à tous les coins n'est pas remplacé
par les tests. Leur rôle est de contrôler indépendamment l'arithmétique des
témoins et les comparaisons strictes utilisées dans la preuve.

Un échec de test a été conservé ici : la première attente q=3 utilisait
986 pour le produit croisé de la fraction déjà normalisée par `Fraction`.
Or 4913/218246 se simplifie par 17 ; son produit croisé normalisé vaut 58.
L'attente a été corrigée et le produit croisé non réduit 986 est contrôlé
séparément. Aucun nombre de la preuve ni aucune archive gelée n'a été changé.
