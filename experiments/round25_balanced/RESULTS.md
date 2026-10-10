# Boucle25 — profils équilibrés compétitifs

Base1525138, 10 octobre2026. Python standard/Fraction, un seul calcul à la
fois, alarmes480s ou470s. Aucun ancien fichier modifié ni commit.

Les dix-huit profils encore ouverts de round23 ne fournissent plus de
candidat irrationnel au minimum global : quinze sont strictement dominés
par un concurrent atteignant la borne scalaire, et les trois autres sont
fermés rationnellement, avec comparaison à TOUS les profils CP de leur
classe. Douze énergies à profil fixé restent ouvertes ; leur exclusion
globale ne prouve pas leur rationalité.

| Paramètres et classe | Énergie minimale globale | Coefficient global IG |
|---|---:|---:|
| m11,T3,r4,q29 ou39 mod42 | 71926/34067 | 63438732/5486524417 |
| m12,T3,r5,q2 mod35 | 692717/327198 | 848578325/72370962432 |

La sélection initiale était indices2,6,8 : normes minimales, petits
supports et absence de critère RT-K direct. Les indices2et8 sont dominés
par des profils scalaires présents dans les archives sources. Un seul
pivot, vers l'indice4 compétitif, donne avec l'indice6 deux fermetures
exactes en2,34s de découverte ciblée. Aucun balayage nouveau.

L'identité N−N0=Σn(n−1) rend la norme suivante au moins N0+2. Les bornes
(N0+2)/T excluent tous les profils non minimaux. Dans chacune des deux
classes restantes, il n'existe que deux listes ordonnées des nombres de
hauts arrondis vers le haut. Le dual de variance de la seconde liste donne
une borne strictement supérieure à l'énergie certifiée de la première.

Les duaux globaux exposent des faces de13orbites/dimension3 et12orbites/
dimension2, toutes deux à base de parallélogrammes. Les branches choisies
sont rationnelles. L'optimum comprimé m11 est un segment non dégénéré,
paramètre0≤t≤73/1577 ; l'optimum comprimé m12 est unique. Cette unicité
n'est pas annoncée pour tous les tenseurs non invariants.

Une fermeture auxiliaire m11,T3,r4,q1 mod42 vaut5847984/1926067. Elle suit
le mécanisme de l'ancienne orbite18 forcée nulle, puis est exclue du
minimum global. Les trois miroirs indices1,3,5 ont des permutations
explicites de catégories et d'orbites.

La preuve complète est `proofs/balanced_profile_obstruction.md`.
`certificates.json` contient les primaux/duaux globaux, les circuits,
les rangs, les quinze exclusions et les réalisations entières CP. Les
germes des deux nouveaux minima sont q71/113 etq72/107, après les seuils
CP66 et72. Le checker indépendant n'importe aucun constructeur ou solveur.
Quatorze corruptions sont rejetées. Les échecs sont expliqués dans
`FAILURES.md` et conservés dans les journaux/JSON.

Depuis la racine du dépôt, reproduction exacte en UN processus :

```sh
python3 -B experiments/round25_balanced/reproduce.py
```

Elle vérifie le manifeste et ses dépendances, régénère aux octets
identiques la sélection et tous les certificats finaux, puis relance le
checker indépendant et les quatorze contrôles négatifs. Les découvertes
flottantes sont conservées par empreinte ; elles ne servent pas de preuve.

Commandes de découverte et de validation conservées :

```sh
python3 -B experiments/round25_balanced/select.py experiments/round25_balanced/selection.json
python3 -B experiments/round25_balanced/close_selected.py experiments/round25_balanced/closures.json
python3 -B experiments/round25_balanced/targeted.py experiments/round25_balanced/targeted.json
python3 -B experiments/round25_balanced/build_certificates.py experiments/round25_balanced/certificates.json
python3 -B experiments/round25_balanced/verify_certificates.py experiments/round25_balanced/certificates.json
python3 -B experiments/round25_balanced/audit_corruptions.py
python3 -B experiments/round25_balanced/build_manifest.py
python3 -B experiments/round25_balanced/reproduce.py
```

Les trois premières commandes décrivent les essais archivés et ne sont
pas nécessaires à la reproduction exacte. Elles écrivent leurs sorties
au chemin fourni ; employer un autre répertoire pour une nouvelle découverte.
La portée est celle de ces archives et de ces classes, sans preuve de
rationalité générale, nouveauté historique ni formalisation compilée.
