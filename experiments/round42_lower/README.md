# LP42 — racine critique unique et borne inférieure

Sur les supports bas1000/P10, doux contenu dansπ0 oup00 du triangle
bas, le polynôme critique a au plus une racine dans(0,1). Une racine
exige C(1)<0 etλ>1/2. Les huit populations entières positives et c,h>0
restent des hypothèses. LD42 assure D>0 ; les masses nulles,
sous-supports, deux ordres et collisionν=λ à support contenu sont
inclus. Le complément porte sur1110/twoA oup11, triangle haut.

Ce résultat ne ferme aucun de ces supports. La conjecture forte C>0
sur leur relaxation nécessaire est réfutée sur deux vraies classes IG,
mais les témoins et leurs racines projetées violent la dominanceν<1.
Aucune selle ni irrationalité globale n'est établie.

## Certificats et contrôles

Quatre domaines,42simplexes. La reconstruction complète porte sur
1 759 590 coefficients de degrés17×6. Les1559coefficients négatifs sont
tous dans la tranche terminale jλ=6 ; les six autres tranches sont
non négatives et la tranche jλ=0 est strictement positive après exclusion
des faces de taille ou de rapport interdites.

La restrictionλ=Z/2 possède1 476 741coefficients positifs et282 849nuls,
tous non négatifs. Ses deux extrémités sont contrôlées explicitement.
Le bord supérieur est aussi calculé directement, puis comparé par
empreinte primitive à la restriction. Chaque conversion possède une
identité inverse exacte.

Le constructeur emploie les différences de paires40 ; le contrôleur
reconstruit le modèle depuis les produits extérieurs39. La géométrie,
le déterminant, les contrats et les deux contre-exemples IG sont audités
séparément par root42. La preuve est
[LP42](../../proofs/lower_support_obstruction.md).

Contrôle indépendant complet PASS : quatre domaines en215,976s,
96mutations scientifiques rejetées. Les trois mutations de manifeste
sont vérifiées séparément par le replay. Aucune conversion supplémentaire
n'est requise pour la validation ciblée du jalon.

## Reproduction bornée

Un seul des modes suivants suffit pour le contrôle complet ; les quatre
domaines peuvent aussi être exécutés séparément. Tous les scripts
scientifiques arment une alarme530s, le replay540s.

```bash
python3 -B experiments/round42_lower/reproduce.py --baseline
python3 -B experiments/round42_lower/reproduce.py --all
```

Pour partitionner le contrôle, employer chacune des quatre commandes
`--s -1|1 --event zero|p00`. L'option `--report CHEMIN` écrit un rapport
hors de l'inventaire ; stdout contient un seul objet JSON. Le replay
vérifie le manifeste avant et après, puis rejette trois mutations
d'inventaire. Chaque domaine rejette24mutations scientifiques.

Le constructeur complet, distinct du replay, se relance par

```bash
python3 -B experiments/round42_lower/build.py --all
```

Les sorties de diagnostic, y compris échecs de représentation et
témoins terminaux négatifs, sont conservées. Les commandes initiales
et changements de piste figurent dans[notes.md](notes.md). Les rapports
`verification_all.json` et `upper_endpoint_verification.json` donnent
les contrôles complets et le bord ajouté.
