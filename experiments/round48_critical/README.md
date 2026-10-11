# Tour48 — MH48, critique du support haut/s+

**Contrôle indépendant PASS.** Le support médian1000/P10, douxp10/A<B,
triangle haut,s=+1, est exclu sur les sept simplexes0..6 restants.
Avec MS46, cela ferme le domaine haut/s+ sous le contrat de huit
populations entières positives,c,h>0 etx=w>u>z>0. Voir
[la preuveMH48](../../proofs/middle_high_plus_obstruction.md).

Le mécanisme principal est sans division : l'adjugée et la stationnarité
complète imposentCν=2(NZ Ry−NX Ru)=0 même pourD=0. Le certificat donne
Cν/(p+q)>0 pour1/3<ν<1, conséquence nécessaire deST. Aucun correcteur
de masse n'est requis. NZ>0 est contrôlé comme résultat auxiliaire.

Les14 formes couvrent302505 coefficients :230240 positifs et72265 nuls.
Le checker reconstruit les comptes45, contrôle17 identités polynomiales,
emploie une conversion directe Pascal, inverse les identités, examine434
faces et rejette22 mutations. Il contrôle14 évaluations rationnelles
indépendantes des signes. Les faces nulles imposentp=q=0.

Reproduction scientifique non destructive :

```bash
python3 experiments/round48_critical/check_certificate.py --output /tmp/mh48_verification.json
```

Contrôle rapide de l'inventaire :

```bash
python3 experiments/round48_critical/check_certificate.py --baseline
```

La construction se reproduit sans écrire dans les archives :

```bash
python3 experiments/round48_critical/build.py --output /tmp/mh48_certificate.json
```

Tous les calculs utilisent Python standard etFraction, un processus à la
fois, avec alarme interne530s. `commands.md` consigne les durées et les
rapports. Les essais terminaux, les signes mixtes deH et la carte0 de
degré23 sont conservés ; aucun échec de représentation ne devient une
impossibilité physique. Les collisions avec colonnes supplémentaires,
la rationalité générale et la priorité historique restent distinctes.
