# Commandes, découvertes et échecs — central30

Base4b17cc4. Python standard/Fraction, aucun sous-agent, un calcul à la fois.
Les processus de découverte ont duré4,052s puis3,925s, sous alarme460s.
Rapports en français, identifiants anglais. Les sorties JSON de découverte
ne sont pas des preuves d'optimalité exacte.

```sh
python3 -B experiments/round30_central/structure.py experiments/round30_central/structure.json
python3 -B experiments/round30_central/explore.py experiments/round30_central/exploration.json
python3 -B experiments/round30_central/explore.py experiments/round30_central/exploration_second.json 11 3 4 26
python3 -B experiments/round30_central/build.py experiments/round30_central/certificate.json
python3 -B experiments/round30_central/check.py experiments/round30_central/certificate.json experiments/round30_central/verification.json
python3 -B experiments/round30_central/freeze.py
python3 -B experiments/round30_central/reproduce.py
```

1. Première version de structure.py : les quatre circuits nonfactorisés
   ont6colonnes, mais l'essai ne cherchait que des circuits à7colonnes.
   Sortie incompletement interprétable :0exposition par couche,12circuits,
   distribution8rangs2/4rangs4. Ce zéro n'a jamais été utilisé comme une
   impossibilité. Correction : prolonger chaque circuit de6colonnes par
   une colonne commune pour atteindre le rang des marges ; huit expositions
   exactes par couche trouvées dans le petit ensemble rationnel choisi.
   La première sortie n'a pas été conservée en fichier ; cette note conserve
   explicitement la sortie et sa limite, sans prétendre à une archive brute.
2. Lecture d'un README inexistant round25_balanced : échec de chemin,
   corrigé en lisant RESULTS.md. Une commande ls avec des jokers de sources
   primaires absentes a aussi interrompu le chaînage ; GLS a ensuite été
   lu directement au chemin fourni par root. Aucun contenu absent supposé.
3. Frank–Wolfe m7 : bornes rationnelles affichées en décimal
   [1,7959180829546688 ;1,795918630038313],180itérations. Le contrôle exact
   ultérieur établit88/49 ; les poids flottants ne servent pas de certificat.
4. Frank–Wolfe m11 : [2,6446278933278484 ;2,6446283823107484],180itérations.
   Le contrôle exact ultérieur établit320/121. Aucun troisième cas.
5. Les expositions génériques ont seulement sélectionné CM.7. Le certificat
   final utilise un point rationnel explicite et les vraies marges m7.
   L'activité de l'arête au vrai optimum concerne sa FACE DE TRANSPORT,
   pas l'affirmation que tous ses points sont énergétiquement optimaux.

Contre-revues communiquées à root, sans modifier ses fichiers : BX oracle
convexe/GLS/corps centré/hauteur et sortie de valeur validés sous les lectures
primaires effectuées par root ; GLS4.3.2,4.2.5,6.4.9,6.5.15 relus directement
dans la copie auteur locale. Claude30 : K/Q/LB/SW conditionnels ; SW n'est
que suffisant pour une sortie, les cycles plus longs ne sont pas exclus et
H+ n'est pas acquis pour le problème restreint. Aucun audit de nouveauté
historique complémentaire n'est annoncé par ce lot.
