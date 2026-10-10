# Boucle18 — borne arithmétique et coefficient ternaire

Paramètres fixes : m=3,T=4,r=1,n=3q+1. Les constantes de la norme
optimisée sont16/2025,0,16/2025,64/10125 pour q modulo4=0,1,2,3.
La preuve universelle est `proofs/ternary_four_gap.md`, avec le lemme
`proofs/arithmetic_curvature_bound.md` et la construction séparée
`proofs/ternary_four_construction.md`. Les probabilités opérationnelles
restent optimisées ; ces certificats ne sont pas des noyaux à q fini.

Commandes depuis la racine :

```bash
python3 -B -m experiments.round18.reproduce
python3 -B certificates/ternary_four_gap.py experiments/round18_construction/certificate.json
python3 -B -m unittest discover -s tests -p test_ternary_four_gap.py -v
```

Résultats ciblés :12tests PASS en0,791s. Reproduction PASS en1,094s,
aux octets identiques ;4graines,3témoins limites,9régularisations et
2592calendriers de récupération. Empreinte SHA256 du certificat :
`54cb20111b902ada075c4abc9d001cf2cbc8db58f71a5e237ce45d00dd0eb98b`.
Les8sources et l’archive sont protégées dans `reproduction.json`.
Un processus de calcul par expérience, limites590s, Python3.12.3,
bibliothèque standard et arithmétique Fraction exclusivement pour certificats.

`discover.py` et `discovery.json` conservent la phase exploratoire :
énumération rationnelle des sommets de deux petits polytopes, sélection
numérique d’un minimum de l’enveloppe en t=0,4. Elle n’est pas une preuve ;
les constructions, identités propres et minorations analytiques la remplacent.
Les générateurs et vérificateurs sont séparés, sans import du générateur
par le vérificateur. Les tests altèrent constantes, poids, mélanges,
incréments, couverture et lois de sommes pour vérifier leur rejet.

Antériorité : `literature/round18.md`. Variance minimale et énergie inverse
sont des outils connus. Aucune priorité, percée majeure ou formalisation
compilée n’est établie par ces résultats.

Validation globale finale :342tests PASS en53,543s ; toutes les
reproductions exactes PASS, durée totale129,018s. Journal :
reports/round18_validation.log. Aucun calcul de ce lot laissé actif.
