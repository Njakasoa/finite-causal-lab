# Tour47 — ML47, critique inverse et masse11

**PASS indépendant.** Le simplexe1 restant du support dur1000/P10,
doux p10/A<B, triangle bas,s=+1, est exclu pour x=w>u>z>0 et huit
populations entières positives,c,h>0. Avec MR46, tout le domaine bas/s+
est exclu. Le complément donne deux nouveaux cas signés fermés au total ;
34 restent ouverts. Voir [la preuve ML47](../../proofs/middle_low_plus_obstruction.md).

Le mécanisme est une implication de stationnarité complète :

    NZ>0 ⇒ D>0 et NX>0,
    Cν=2(NZ Ry−NX Ru)=0,
    H=−Rw−(3μ1−3)τNX≤0,
    γ=49(p+q)³(1−α−ρS)²≥0,
    Cν+γH>0.

Les deux polynômes du certificat continu couvrent124170 coefficients :
31769 positifs et92401 nuls. Les seules faces nulles imposentp=q=0.
Le checker indépendant recalcule la matrice depuis les comptes de
catégories45, forme γ globalement, emploie une conversion combinatoire
par additions Pascal, inverse les identités, contrôle62 faces et rejette
20 mutations. Temps observé29,183s ; alarme interne540s. Il ne suppose
ni l'inversion de Ψ, ni l'unicité d'une racine, ni la réalisation IG des
points de la relaxation. Les collisions activesλ=ν restent hors contrat.

Reproduction scientifique non destructive :

```bash
python3 experiments/round47_critical/check_certificate.py --output /tmp/ml47_verification.json
```

Contrôle rapide de l'inventaire gelé :

```bash
python3 experiments/round47_critical/check_certificate.py --baseline
```

`certificate.json` est déterministe. `verification.json` consigne le
contrôle scientifique déjà achevé. Le manifeste contient les empreintes
des fichiers propres et des dépendances mathématiques ; les rapports
runtime de reproduction sont écrits hors du dossier gelé.

La construction a été développée par étapes conservées :
`inspect_critical.py`, `elevate_degree.py`, les trois diagnostics
terminaux, `local_structure.py`, puis `balanced_terminal.py` et
`conditional_critical.py`. Ce dernier établit tous les coefficients de
la combinaison complète ; `build.py` finalise ce rapport et ajoute NZ.
Le checker ne lit aucun de ces rapports comme prémisse mathématique.
`commands.md` donne les commandes et durées observées.

Les échecs de Cν seul, de l'élévation23→24, du carré terminal et des
correcteurs insuffisamment équilibrés sont préservés. Un coefficient
négatif ne prouve aucune selle. Aucune nouveauté historique ni
formalisation compilée n'est revendiquée.
