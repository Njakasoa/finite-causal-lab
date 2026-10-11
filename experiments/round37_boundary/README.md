# Frontière singleton absente — extension certifiée

Domaine s=+1,a=1,l≥3,r≥4,c,h>0,f=2/(3l),
g∈[4/(3r),(1−f)/2]. Le miroir traite s=−1.

`boundary_polynomials.py [output_directory]` :24 blocs,33630 coefficients
non négatifs. Le constructeur est une adaptation explicite du constructeur
root principal ; il n'est PAS un vérificateur indépendant. Le contrôle
indépendant est achevé dans `../round37_boundary_review/` : 33 mutations
rejetées, reconstruction et ré-expansion exactes, reproduction aux octets
identiques. La preuve est `proofs/rare_boundary_feasibility.md`.

`build_witness.py [output_json]` et `check_witness.py input_json` donnent
3 contrôles finis,21 équations stationnaires,63 inégalités de transport,
36 égalités de support et13 mutations rejetées. Les catégories de population
nulle sont omises dans la stationnarité et les cellules admissibles.

Ces contrôles ponctuels ne remplacent pas la preuve du domaine entier.
Les degrés de la table utilisent une variable triangulaire auxiliaire
inactive ; cela reste une base non négative couvrant U∈[0,1].
