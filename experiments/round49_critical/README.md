# Tour49 — ML49, support médian bas/s−

**Contrôle indépendant PASS.** Le support1000/P10, doux p10/A<B,
triangle bas,s=−1, est exclu sur les treize simplexes restants
[0,1,2,3,4,9,10,11,12,13,14,15,16]. MS46 couvre les dix-sept autres.
Voir [la preuveML49](../../proofs/middle_low_minus_obstruction.md).

La stationnarité impose Cν=0 sans division parD,NX ouNZ. La masse dure
ligne11 donne NXH=−τNX²m11≤0, avec H=−Rw−v0τNX. Le certificat commun

    (Cν+13NXH/8)/(p+q)>0, 1/3<ν<1

contredit ces deux nécessités, même pourD=0 ouNX=0. Aucun signe deNZ
n'est requis et aucun correcteur47 n'est transféré.

Les treize formes de degrés(17,7) comportent622440 coefficients :503915
positifs,118525 nuls. Toutes les faces nulles imposentp=q=0. Le checker
reconstruit indépendamment les comptes45, contrôle18 identités
polynomiales, utilise une conversion Pascal directe et l'identité inverse,
examine403 faces, vérifie13 évaluations rationnelles et rejette25 mutations.
Durée58,892s, Python standard/Fraction, un processus, alarme530s.

Reproduction scientifique non destructive :

```bash
python3 experiments/round49_critical/check_certificate.py --output /tmp/ml49_verification.json
```

Contrôle rapide de l'inventaire :

```bash
python3 experiments/round49_critical/check_certificate.py --baseline
```

Construction sans écriture dans les archives :

```bash
python3 experiments/round49_critical/build.py --output /tmp/ml49_certificate.json
```

`commands.md` décrit les étapes et durées. Les échecs sont conservés :
critique pur réellement négatif dans la relaxation maisλ>1, correcteur
linéaire motivé incompatible, contrainte d'ordre insuffisante et choix5/3
trop grand sur trois cartes. Une erreur de retrait de facteursT a été
corrigée et conservée séparément ; elle n'intervient dans aucun certificat.
Les inégalités affines exactes enκ ont motivé13/8, avant validation continue.

Masses nulles et sous-supports contenus sont inclus. Collisions actives
avec colonnes supplémentaires, rationalité générale, nouveauté historique
et comptage global du catalogue restent des questions distinctes.
