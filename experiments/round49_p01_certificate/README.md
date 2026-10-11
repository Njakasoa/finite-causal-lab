# Tour49 — P01L49, p01/A<B bas/s−

**Contrôle indépendant PASS.** Le support dur1000/P10 et doux p01/A<B,
triangle bas,s=−1,x=w>u>z>0, est exclu sur les17cartes de son domaine
nécessaire. Voir [la preuveP01L49](../../proofs/p01_low_minus_obstruction.md).

La stationnarité imposeCν=0 etNXH=−τNX²m11≤0 sans division parD,NX ouNZ.
Le certificat(Cν+3NXH/2)/(p+q)>0 surν∈(1/3,1) contredit ces deux nécessités,
matrices singulières et masses nulles comprises.

Le checker adapte explicitement le modèle de comptes45 à l'événementp01.
Il contrôle24identités polynomiales, dont les6marges douces propres à
p01/A<B : cubes100,110,101 etlignes20,01,11. La ligne10 deCL41/A>B n'est
pas transférée. Les813960coefficients sont695934positifs et118026nuls.
527faces paramétriques,17évaluations rationnelles et25mutations sont
contrôlées. Chaque carte correspond exactement au constructeurroot
`experiments/round49_p01/corrected_full.json`.

La géométrie p01/A<B fait l'objet d'un nouvel audit :14sommets,17simplexes,
24contraintes originales/21stockées,89faces de polytope et147chaînes.
Les phases contenues sont7,8,9 ;4mutations géométriques sont rejetées.
Le checker complet rejoue également cette géométrie :PASS90,747s.
Python standard/Fraction,un processus,alarme530s.

Reproduction scientifique sans modifier l'archive :

```bash
python3 experiments/round49_p01_certificate/check_certificate.py --output /tmp/p01l49_verification.json
```

Inventaire rapide :

```bash
python3 experiments/round49_p01_certificate/check_certificate.py --baseline
```

Construction et géométrie séparées :

```bash
python3 experiments/round49_p01_certificate/build.py --output /tmp/p01l49_certificate.json
python3 experiments/round49_p01_certificate/check_domains.py --output /tmp/p01l49_geometry.json
```

`commands.md` conserve les commandes et durées ;failures/ conserve
l'assertion initiale ayant employé par erreur les marges de l'autre ordre.
Cette assertion a interrompu le contrôle avant toutPASS et n'avait pas
modifié la matrice de comptes, déjà correctement paramétrée parp01/A<B.
Les collisions actives avec colonnes supplémentaires, la rationalité
générale et la nouveauté historique restent distinctes.
