# Dixième boucle : témoins de la constante asymptotique

10 octobre 2026. Seize matrices entières symétriques construites par deux
arrondis cycliques. Ces certificats concernent les matrices témoins C ; ils
ne constituent ni une recherche exhaustive ni une affirmation d'optimalité
de C pour un q fini. La constante limite du minimum global relève de la
preuve analytique `proofs/sharp_integer_gap_asymptotics.md`.

## Méthode exacte et portée

Chaque matrice a dimension m, somme mq+r, marges D/F équilibrées et premier
bloc g×g nul. Le premier arrondi équilibre les sous-degrés croisés ; le
second arrondit les arêtes entre les deux classes de sous-degrés dans le
bloc inférieur. Le reste des degrés est placé sur une diagonale. Lorsque
les classes ont la même taille, la classe de plus faible degré restant
est choisie en premier ; sa masse ne dépasse alors pas celle de l'autre.

Les encadrements de lambda et de ||C|| ont largeur exactement 2^−192.
Tous les calculs utilisent des entiers et `fractions.Fraction` :

- lambda est encadrée par le changement de signe de son polynôme
  quadratique, dont l'unique racine positive est connue analytiquement ;
- à la borne supérieure x=p/d de ||C||, tous les mineurs dominants de
  pI−dC sont strictement positifs ; le critère de Sylvester donne x>||C|| ;
- à la borne inférieure, det(pI−dC)<=0, ce qui interdit x>||C|| puisque C
  est symétrique ; sa non-négativité identifie la norme à la racine de Perron ;
- la soustraction dirigée des deux intervalles, puis la multiplication par
  q³, encadre exactement q³(||C||−lambda).

L'archive contient 85 mineurs dominants positifs et 16 déterminants
inférieurs négatifs. Les compteurs portent uniquement sur ces témoins ;
aucun nouveau transducteur, mot ou domaine complet de matrices n'est compté.
Le vérificateur indépendant `certificates/double_rounded_spectrum.py`
recalcule les entrées cycliques par une formule de différences de planchers,
et les déterminants par élimination rationnelle. Le générateur utilise une
énumération cyclique et l’algorithme entier de Bareiss ; aucun import du
générateur par le vérificateur. Relecture de counterexamples : aucune erreur
identifiée, notamment dans le critère de borne inférieure par déterminant.

## Résultats

Les décimales ci-dessous sont des élargissements rationnels dirigés des
intervalles du certificat, avec douze chiffres après la virgule. La colonne
C_eta donne la formule analytique
`l² k(l−k)²/[m³(l²−gk)]`, k=min(eta,l−eta). Elle n'affirme pas une égalité
entre C_eta et la valeur finie mesurée. Les paires et triplets conservent eta.

| m | q | r | eta | C_eta | Intervalle de q³(||C||−lambda) |
|---:|---:|---:|---:|---:|:---|
| 3 | 18 | 1 | 1 | 4/81 | [0.047420354943, 0.047420354944] |
| 3 | 198 | 1 | 1 | 4/81 | [0.049190175822, 0.049190175823] |
| 3 | 1998 | 1 | 1 | 4/81 | [0.049363506636, 0.049363506637] |
| 4 | 30 | 1 | 1 | 9/128 | [0.068543196666, 0.068543196667] |
| 4 | 300 | 1 | 1 | 9/128 | [0.070123427416, 0.070123427417] |
| 4 | 3000 | 1 | 1 | 9/128 | [0.070293470610, 0.070293470611] |
| 4 | 32 | 3 | 2 | 9/128 | [0.065793775573, 0.065793775574] |
| 4 | 302 | 3 | 2 | 9/128 | [0.069806634352, 0.069806634353] |
| 5 | 30 | 2 | 2 | 36/875 | [0.038030613742, 0.038030613743] |
| 5 | 300 | 2 | 2 | 36/875 | [0.040816978595, 0.040816978596] |
| 7 | 40 | 3 | 3 | 144/4459 | [0.030400086314, 0.030400086315] |
| 7 | 400 | 3 | 3 | 144/4459 | [0.032096363691, 0.032096363692] |
| 10 | 60 | 4 | 4 | 36/875 | [0.039546704398, 0.039546704399] |
| 10 | 600 | 4 | 4 | 36/875 | [0.040979494516, 0.040979494517] |
| 6 | 40 | 2 | 2 | 4/81 | [0.048457604549, 0.048457604550] |
| 6 | 400 | 2 | 2 | 4/81 | [0.049287048135, 0.049287048136] |

Les deux derniers cas traitent eta=l/2. Les cas r=1 et r=m−1 sont présents,
ainsi que les orientations eta<l/2 et eta>l/2 du second arrondi. Ces exemples
illustrent la limite prouvée ; leur nombre fini ne démontre pas la convergence.

## Reproduction et ressources

```bash
python3 -B -m experiments.round10.build --output /tmp/round10-certificate.json
python3 -B certificates/double_rounded_spectrum.py /tmp/round10-certificate.json
python3 -B -m experiments.round10.reproduce
python3 -B reproduce.py
```

Le programme refuse d'écraser un fichier existant. Pour enregistrer aussi
les mesures, ajouter `--timings /tmp/round10-timings.json`. Les données
déterministes et les timings sont séparés. Un seul processus, aucun solveur,
aucune dépendance externe, aucune graine aléatoire ; limite interne 590 s.

Le premier témoin m3,q18 a pris 0,0022 s avant extension. La génération
complète archivée a pris 0,155 s sous Python 3.12.3, sur cette machine.
Ces durées sont des observations de ressources, pas des garanties de performance.

La reproduction indépendante archive les commandes, versions et empreintes
dans `experiments/round10/reproduction.json`. Sa première exécution a pris
0,240 s. Les 14 nouveaux tests passent : contrôles par les cubiques connues
à trois états, constante indépendante à quatre états et rejets d’altérations.
La validation complète passe **140 tests en 8,078 s**, puis tous les
certificats en **16,303 s** au total ; journal `reports/round10_validation.log`.
La génération initiale du manifeste n’avait aucun manifeste antérieur à
vérifier (`provenance_checked=false`) ; la reproduction complète ultérieure
vérifie ses empreintes avant et après régénération.

SHA256 de `certificate.json` (59 265 octets) :

`e6ea604776eb02e1e946883c383411972523e2dbc0d39917001049ee8eb379b8`
