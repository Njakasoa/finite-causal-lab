# Structure entière éventuelle : résultat général et contrôles exacts

10 octobre 2026, quatorzième jalon local, boucle quinze.

Pour chaque mémoire m>=2, horizon T>=2 et reste 0<r<m fixés,
[ES](../../proofs/eventual_integer_structure.md) établit que, pour q
assez grand et n=mq+r, TOUS les calendriers minimisant la norme ont
leurs marges q/q+1 et leur support dans deux couches adjacentes.
Aucune restriction préalable de support, de marges ou de symétrie
n'est imposée. Le seuil dépend des paramètres fixés.

[EC](../../proofs/eventual_layer_construction.md) fournit une construction
entière explicite avec un excès de norme au-dessus de la relaxation GH
au plus C/q³. La constante et le seuil de construction sont explicites.
Les profils centrés des degrés de couche des minimiseurs forment un
ensemble fini indépendant de q ; cela ne borne pas le nombre de tenseurs.
Le succès robuste optimisé présente un déficit relatif O(q^-4) à GH,
et un déficit absolu O(q^(-(T+4))). Les valeurs entières exactes et la
classification interne générale des deux couches restent ouvertes.

UN encodeur et UN transducteur servent TOUTES les préparations et
politiques adaptatives, avec action avant observation, interface i+u
modulo n, m états persistants, horloge externe et aucune graine extérieure
persistante. Les théorèmes utilisent les probabilités optimisées.

## Vérification finie indépendante

| Contrôle | Résultat |
|---|---:|
| Triplets (m,T,r) | 13 |
| Valeurs de q par triplet | Q et 10Q |
| Modèles rationnels comprimés | 26 |
| Cellules de multiplicité positive | 954 |
| Labels représentés | 52 482 |
| Lignes résiduelles | 718 |
| Noyaux temporels normalisés | 278 |
| Échecs de construction | 0 |
| Tests ciblés, altérations incluses | 26 PASS |

Le [vérificateur](../../certificates/eventual_layer_models.py) n'importe
ni le constructeur ni src. Il reconstruit les multiplicités à partir des
planchers et du résidu, les marges et degrés, les masses des blocs,
les probabilités par label, les produits constants, les encadrements
de racine et les bornes de Rayleigh et Collatz. Les poids rationnels1
et z définissent des modèles faisables ; leur optimalité n'est pas
supposée et la précision asymptotique EC ne leur est pas attribuée.

Les labels répétés sont représentés par multiplicité. Les n^T mots et
les arbres de politiques ne sont pas énumérés : la garantie universelle
repose sur les preuves analytiques. Les vérifications finies ne prouvent
ni ES ni le majorant asymptotique de EC. Le contre-exemple à horizon
croissant d'[EL](../../proofs/eventual_layer_counterexamples.md) exclut
une extrapolation uniforme des lemmes de stabilisation et de sécante.

## Commandes et provenance

```bash
python3 -B -m experiments.round15.reproduce
python3 -B reproduce.py
```

Le premier lancement a utilisé
`python3 -B -m experiments.round15.reproduce --report experiments/round15/reproduction.json`.
Il a réussi en 0,257 s. Les certificats et l'archive vide des échecs sont
régénérés à l'identique ; le manifeste ne diffère que par ses durées.
Quatre sources et neuf archives, dont les quatre preuves et relectures,
sont protégées par SHA256. Le rapport initial refuse l'écrasement ;
les reproductions ultérieures travaillent dans un répertoire temporaire.
Un seul calcul à la fois, limite de 590 secondes, Python3.12.3 standard.

Certificat SHA256 :
`0110f1e237d7faa89ea4098bfd0da9cd5ffd83b23b71740d29df7a9e82a2ab77`.

La [revue interne](../../reports/round15_review.md) et l'[audit primaire](../../literature/round15.md)
attribuent les outils connus et distinguent les niveaux de preuve.
Aucune formalisation compilée, publication, priorité ou percée majeure
certifiée.

## Validation globale

`python3 -B reproduce.py` : 256 tests PASS en 49,629 s, puis toutes
les reproductions PASS ; total 120,927 s. Le journal complet est
[round15_validation.log](../../reports/round15_validation.log).
Les anciennes preuves, certificats et le noyau src restent inchangés.
La commande unique est étendue de sept lignes ; son empreinte change
dans la provenance de la quatrième boucle.
