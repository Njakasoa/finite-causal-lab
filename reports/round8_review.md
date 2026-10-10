# Revue de la huitième boucle — 10 octobre 2026

Le résultat central est un complément quantitatif à une relaxation connue.
Pour le minimum M(n,m) des normes de matrices entières non négatives m×m
de somme n=mq+r, la borne relâchée lambda de Ben-Shimon–Eisner–Hoory
2026 est globale. Son atteinte entière est caractérisée par une divisibilité
explicite. Cette borne, ses égalités et les familles équitables du projet
sont attribuées dans `literature/round8.md`.

## Énoncé obtenu et différence précise

`proofs/integer_gap_asymptotics.md` construit une matrice entière symétrique
à marges exactes et prouve, pour q>2m,

`0 <= M(n,m)−lambda <= 1/[4q²(q−2m)]`.

Pour q>=4m, le succès robuste s=M^(-2) satisfait
`1−q^(-4) <= s/lambda^(-2) <=1` et `lambda^(-2)−s<=q^(-6)`.
La preuve n'impose pas des marges équilibrées aux concurrents entiers.
Elle combine un arrondi cyclique symétrique, un résidu de Perron de carré
au plus 1/(4q²) et un complément de Schur. Les outils sont classiques ;
l'écart supplémentaire imposé par les entrées entières est la cible.

Les branches cubiques m3 donnent les limites exactes 4/81 pour q³(M−lambda)
et 8/81 pour les déficits de succès multipliés par q⁴ et q⁶. Elles prouvent
l'ordre optimal d'une borne uniforme. Ni la constante 1 du majorant,
ni une minoration pour chaque obstruction ne sont annoncées optimales.

Le contrat opérationnel demeure : un encodeur commun E(s|i), m états
persistants, deux émissions, noyaux communs à toutes les préparations et
politiques modulaires, horloge externe et aucune graine commune offerte.
L'erreur TV vaut 1−s et tend vers un lorsque q grandit. Il ne s'agit donc
pas d'un écart TV constant entre modèles.

## Vérification

La construction, l'argument de perturbation et les limites ont été relus
séparément par les agents root, counterexamples et literature. Le
vérificateur de certificats ne dépend ni du générateur ni du noyau `src`.
Cette revue interne n'est ni une expertise externe ni une formalisation
compilée.

Commande exécutée : `python3 -B reproduce.py`.
Résultat : **126 tests PASS en 9,472 s**, reproduction totale **18,189 s**,
journal `reports/round8_validation.log`. Les anciens contrôles passent
également, avec régénération déterministe et provenance vérifiée.

- Trois optima à quatre états, n=9,10,11 : domaine de 12 302 424 matrices,
  couvert par exclusions exactes des marges et 2 103 tables énumérées.
  Cinq types minimaux, multiplicités 96,648,576 par instance.
- Cinq constructions d'arrondi, m=5,7,7,10,6 : identités rationnelles,
  résidus et 35 mineurs dominants strictement positifs vérifiés directement.
- Audits distincts : 17 altérations du certificat d'optimisation et
  16 altérations du certificat de construction rejetées.
- Aucun nouveau modèle opérationnel ajouté aux compteurs existants.

SHA256 des certificats :

```text
certificate.json
648ed195f901b2cdb5d8e30dda3a8d9f3140c47b205287f3a884cfe7230278ae
gap_certificate.json
7e4c49c147c69cab72dfb9aeda05195bc3c37597b6456df53f189fcc9f7ca26d
```

## Audit et prochaine frontière

La lecture des théorèmes 1.4–1.5, de leurs preuves et des réalisations de
Ben-Shimon–Eisner–Hoory distingue la relaxation de son écart d'intégralité.
Les outils d'arrondi de Knuth et de perturbation de Kato–Temple sont connus.
Aucune couverture exacte du complément entier n'a été identifiée dans
l'audit borné. Cela ne prouve pas sa nouveauté ni son importance scientifique.

L'objectif de percée majeure reste actif. La prochaine question précise
est une minoration pour chaque obstruction, y compris parmi les matrices
à marges déséquilibrées. Les recherches de stabilité en cours sont
conservées séparément ; elles ne sont pas comptées parmi les résultats
validés de cette revue.
