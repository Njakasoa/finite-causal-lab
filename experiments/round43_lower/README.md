# TG43 et LB43 — supports inférieurs exclus

TG43 établit G(1)≥0 et C(1)<0⇒G(1)>0 sur les deux domaines nécessaires
π0/p00 du triangle bas 1000/P10, pour les huit catégories positives et
c,h>0. La preuve [LB43](../../proofs/lower_physical_obstruction.md)
combine ce lemme terminal, LP42/LD42 et le nouveau certificat racine
H=L+G>0 sur [1/2,1). Elle exclut une stationnarité complète sur ces
supports, leurs sous-supports et leurs compléments 1110 indiqués.
La rationalité centrale générale reste ouverte.

Le constructeur build.py utilise le modèle par différences de paires40.
Le contrôleur check.py utilise les produits extérieurs39 et une formule
combinatoire directe de Bernstein ; il vérifie aussi l'identité inverse,
les 31 faces de chaque simplex et les annulations symboliques au coin
μ1=μ2=1. Il n'importe ni le constructeur43 ni le modèle40.

| Contrôle terminal | Résultat |
| --- | --- |
| Domaines / cartes | 4 / 42 |
| Degrés paramètres / λ | 6 / 0 |
| Coefficients | 8820 = 7086 positifs + 1734 nuls |
| Faces examinées | 1302 |
| Faces de cartes nulles admissibles | 16, toutes au coin μ1=μ2=1 |
| Mutations scientifiques | 22 rejetées |
| Durée du contrôle indépendant | 8,964s |

Les 16 faces se recouvrent entre cartes ; elles ne représentent pas
16 profils physiques distincts. À ce coin, C(1)=G(1)=0 identiquement.
Ce traitement n'a besoin d'aucune exclusion arithmétique IG.

Depuis la racine du dépôt :

```sh
python3 experiments/round43_lower/reproduce.py --baseline
python3 experiments/round43_lower/reproduce.py --all --report /tmp/fcl43-terminal.json
```

Le premier appel contrôle l'inventaire et les empreintes ; le second
reconstruit entièrement TG43 et vérifie 22 mutations scientifiques plus
trois mutations de manifeste. Stdout est un unique objet JSON. Le rapport
runtime est écrit dans un fichier temporaire afin de préserver l'inventaire
gelé. Chaque appel est limité à 525s ; aucun calcul nouveau n'est lancé
par la vérification de manifeste.

Le certificat H et ses 14 mutations sont distincts :

```sh
python3 experiments/round43/check_gap_zero.py --output /tmp/fcl43-gap-zero.json
```

Ce contrôle est déjà PASS en 196,802s. Les deux pièces nouvelles font
64260 coefficients et 36 mutations scientifiques, avant les trois mutations
du manifeste terminal. Les domaines, le déterminant et la structure du
critique42 restent des dépendances figées ; ces commandes ne prétendent
pas réexécuter tous les lots historiques.

Régénération facultative du certificat, à comparer à certificate.json :

```sh
python3 experiments/round43_lower/build.py --output /tmp/fcl43-terminal-certificate.json
```

Les premières explorations endpoint_gap.py/classify_zeros.py et leurs
rapports restent conservées. Leurs constats ont été promus en certificat
déterministe puis contre-vérifiés indépendamment. Aucun échec de signe
n'est effacé et aucun scan de profils ne soutient l'exclusion.
