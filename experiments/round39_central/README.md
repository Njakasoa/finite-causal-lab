# Round39 — deux paires dures générales

TP39.7 exclut universellement la stationnarité lorsque le couplage doux
est contenu dans le support de référence du prix cube π=λ=z/x. Cela
couvre l'événement et ses deux intervalles voisins, soit 24 phases des
120 du catalogue hors collision. Le résultat inclut u=z, les masses nulles
et D=0. Il suppose T3,k1,c,h>0, huit catégories de populations entières
positives, x=w>max(z,u),z,u>0, et le couplage dur contenu dans le
tétraèdre 1000 ou 1110 et les deux paires P10. L'ordre strict des
contrastes seul ne garantit pas ce support dur.

La preuve est dans `proofs/central_two_pair_general.md`. La combinaison
exacte Hκ=[Pcrit+κDd0(NU−NX)]/(p+q) est strictement positive sur
quatre domaines rationnels couvrant tous ces paramètres. À une
stationnarité admissible elle serait non positive ; à D=0 elle serait
nulle. Il n'est pas nécessaire que le vrai prix dual soit π=λ : les
couplages des phases voisines sont des sous-supports du même modèle.

|s|Triangle|Simplexes|Coefficients vérifiés|Mutations rejetées|
|---|---|---:|---:|---:|
|−1|bas|32|1 723 680|11|
|−1|haut|1|53 865|11|
|+1|bas|20|1 077 300|11|
|+1|haut|28|1 508 220|11|

Chaque contrôleur indépendant reconstruit les numérateurs depuis les
différences de paires dans les cellules, sans importer le constructeur
de transport. Il régénère tous les coefficients Bernstein et leurs
identités inverses. L'arithmétique polynomiale et le changement de base
sont partagés, et ne constituent pas deux bibliothèques indépendantes.
Root vérifie séparément les 70 implications de Farkas, les 81 simplexes,
328 faces et 627 chaînes de leur couverture. Aucune formalisation compilée.

La reproduction est partitionnée, une commande par domaine :

```sh
python3 -B experiments/round39_central/reproduce.py --baseline --report /tmp/round39_baseline.json
python3 -B experiments/round39_central/reproduce.py --s -1 --triangle low --report /tmp/round39_piA_s-1_low.json
python3 -B experiments/round39_central/reproduce.py --s -1 --triangle high --report /tmp/round39_piA_s-1_high.json
python3 -B experiments/round39_central/reproduce.py --s 1 --triangle low --report /tmp/round39_piA_s1_low.json
python3 -B experiments/round39_central/reproduce.py --s 1 --triangle high --report /tmp/round39_piA_s1_high.json
```

Le stdout contient un objet JSON et chaque expérience possède une alarme
de 570 secondes. Les rapports runtime restent hors de l'inventaire gelé.
Les commandes de construction et les échecs conservés figurent dans
`commands.md`. Les certificats compacts archivent κ et les empreintes
exactes ; le replay vérifie chaque coefficient, sans se limiter aux
empreintes.

Le baseline reproduit les 120 tables affines, dix profils entiers formels,
leur unique racine critique rejetée, le contre-exemple à une obstruction
auxiliaire et 28 identités polynomiales génériques. Il rejette trois
mutations supplémentaires, soit 47 mutations pour tout ce lot. Ces profils
ne sont pas présumés réaliser des classes CP et ne donnent aucune exclusion
universelle par recherche finie. Les autres phases centrales, un optimum
IG irrationnel, la rationalité générale et toute priorité historique
restent non établis. Les lots≤38 sont préservés.
