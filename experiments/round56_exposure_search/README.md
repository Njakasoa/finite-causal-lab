# EF56 — découverte flottante puis certificat exact distinct

search.py : simplex primal sur les marges CP fixées, rayons de potentiels
entiers et premiers changements de face. Graine56001, plafond1000tentatives,
540secondes. Résultat au200e essai. Le fichier candidate.json conserve la
sortie FLOTTANTE, explicitement non probante.

check.py : aucun import du simplex ; il reconstruit34orbites, circuit minimal,
rang5 par mineur, marges positives, dual et27slacks stricts dans Q(t),
303t²−168t+5=0. Trois mutations ciblées rejetées.

`python3 -B experiments/round56_exposure_search/check.py`

Ni stationnarité énergétique, ni optimum global IG, ni degré énergétique>6.
Le degré2 du potentiel construit est une propriété du certificat de transport.
