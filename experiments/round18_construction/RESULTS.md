# Constructions exactes : trois états, quatre tours

10 octobre 2026, base b666860. Lot local de construction et de contre-vérification.
Les preuves et rapports sont en français ; le code emploie uniquement Python
standard et `Fraction`. Un seul processus, limite de 590 secondes par commande.

Les quatre graines aux paramètres q=1,2,3,4 ont les bons degrés de chaque couche.
Elles représentent 34 labels dans 32 cellules distinctes au total. L'incrément
H de période 4 représente 12 labels dans 10 cellules ; ses degrés de couche 1
valent (3,3,2) et ceux de couche 2 (1,1,2) dans chaque mode.

Les trois témoins limites archivés ont chacun 36 cellules. Les classes q≡0
et q≡2 utilisent le même tenseur et des profils opposés. La classe q≡3
utilise un second tenseur. Toutes les marges totales valent 1 ; les marges
séparées par couche valent (3/4,3/4,1/2) et (1/4,1/4,1/2). Les douze
coordonnées de l'équation L_B delta=(15/4)delta sont vérifiées exactement.

| q modulo 4 | Profil construit | Norme carrée | Énergie Phi |
| ---: | --- | ---: | ---: |
| 0 | deux modes (−1/4,−1/4,1/2), deux (3/4,−1/4,−1/2) | 5/2 | 16/2025 |
| 1 | nul | 0 | 0 |
| 2 | opposé de la classe 0 | 5/2 | 16/2025 |
| 3 | (1/2,−1/2,0) dans les quatre modes | 2 | 64/10125 |

Neuf régularisations epsilon=1/2,1/5,1/17 ont des blocs entiers de périodes
D=96,240,816 respectivement. Pour chacune, tous les restes modulo D/4 et les
trois nombres de blocs j=0,1,3 sont contrôlés : 2592 calendriers au total.
Les comptes exacts, listes de cellules, lois de sommes et profils sont dans
`certificate.json`.

Commandes reproductibles depuis la racine du dépôt :

```bash
python3 -B experiments/round18_construction/build.py experiments/round18_construction/certificate.json
python3 -B experiments/round18_construction/check.py experiments/round18_construction/certificate.json
python3 -B experiments/round18_construction/validate.py experiments/round18_construction/validation.json
```

Les générateurs refusent d'écraser leurs fichiers cibles. Pour répéter une
commande qui produit un fichier déjà présent, choisir un autre chemin cible
dans le répertoire du lot. `validate.py` régénère le certificat en mémoire,
compare ses octets à l'archive et exécute le vérificateur indépendant.

`check.py` n'importe ni `build.py` ni `src`. Il recalcule les incidences et le
Laplacien par contributions des paires de sommets, méthode différente de la
formule 4delta_v−sum_e B_e S_e utilisée par le constructeur. La reproduction
aux octets identiques, les durées, la version Python, les commandes et les
empreintes SHA256 sont conservées dans `validation.json`.

Le défaut de démarrage du sandbox local lors des premières lectures est
consigné dans le manifeste ; les actions locales ont ensuite été autorisées
par l'auto-review. Aucun échec mathématique n'a été observé dans ce lot.

La preuve `proofs/ternary_four_construction.md` démontre la récupération sur
TOUTE chaque classe modulo 4, en fixant epsilon avant q→infini. Les vérifications
finies ne remplacent pas cette preuve. Cette pièce donne des majorants de
construction ; la minoration universelle et les constantes optimales relèvent
de `proofs/ternary_four_gap.md`. La recherche flottante antérieure reste une
découverte, sans rôle de prémisse. Aucun optimum à q fini, aucune nouveauté,
aucune expertise externe et aucune formalisation compilée ne sont annoncés
pour ce lot.
