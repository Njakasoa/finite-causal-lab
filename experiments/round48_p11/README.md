# Certificat critique p11 du tour48

`domains.py` construit deux relaxations nécessaires, communes aux deux ordres.
`critical_full.py` construit les dix certificats Cν/(p+q)>0, surν∈(0,1).
`count_model.py` adapte le modèle de comptes45 au supportp11 explicitement ;
`independent_critical.py` reconstruit la projection et l'identité sans division.
`check.py` contrôle les coefficients, les faces et la géométrie indépendante.

Commandes effectivement exécutées, une expérience à la fois côté root :

```
python3 -B experiments/round48_p11/domains.py
python3 -B experiments/round48_p11/planar_probe.py
python3 -B experiments/round48_p11/critical_probe.py
python3 -B experiments/round48_p11/critical_full.py
python3 -B experiments/round48_p11/check.py
```

Chaque processus est borné à540s. Les diagnostics préalables sont conservés :
la contrainte planaire θ≤2αS ne fournit pas un signe universel sur le trapèzeST ;
NZ échoue sur la carte représentative s+ pourν∈(0,1). Ces échecs ne réfutent
pas le résultat critique, qui ne requiert niNZ>0 ni inversion deD.

Le contrôle utilise les comptes de catégories et une conversion combinatoire
Pascal, distincts du modèle par différences de paires et du convertisseur du
constructeur. Les matrices, l'adjugée, la dérivée et l'identité d'enveloppe
sont reconstruites ; aucune assertion sur un échantillon ne remplace un signe
polynomial global. Le facteur strictement positif retiré est exactementp+q.

Voir `proofs/central_p11_obstruction.md`, `verification.json` et la revue Sol.

Après la revue Sol, le contrôleur permanent dérive aussiMt etMe directement
des variations des masses des cellules dures. Ce contrôle supplémentaire
sera exécuté dans la reproduction globale48 ; il conserve les coefficients
et la sortie scientifique attendue du certificat.
