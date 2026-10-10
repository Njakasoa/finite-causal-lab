# Fractions égales, boucle 26

Résultat analytique : la condition nécessaire SE est aussi suffisante sous
`h>0` : si les fractions de degrés sont égales à `f` et `T*f` est entier,
la borne scalaire globale est atteinte par un profil équilibré. La preuve
est dans `proofs/equal_fraction_obstruction.md`. Elle combine le lemme des
tables binaires de root avec des bornes par `D=den(f)` proposées ici et
contre-vérifiées par root. Aucune nouveauté historique ni compilation
formelle revendiquée.

Les certificats expérimentaux couvrent exactement trois classes choisies,
avec cinq profils au total. Ils contiennent trois témoins rationnels,
deux certificats de Farkas réfutant un renforcement excessif, six graines
entières CP et huit mutations rejetées. Le générateur peut importer deux
helpers gelés ; le vérificateur est autonome et n’importe aucun solveur
ni générateur. Les probabilités et coûts utilisent exclusivement Fraction.

À la racine du dépôt :

```sh
python3 experiments/round26_equal/reproduce.py
```

Cette commande contrôle les empreintes du manifeste, régénère l’archive
exactement à l’identique dans un dossier temporaire et exécute le checker
indépendant. Les sous-processus sont séquentiels. Chaque commande possède
une alarme à 470 secondes. Aucun balayage de noyaux ni de classes n’est
réalisé ; les trois familles par clonage sont prouvées analytiquement.

Les commandes initiales et l’échec de l’alias `python` sont conservés dans
`runs.md`. `cases.json` est déterministe ; les durées ne font pas partie
des certificats. `verification.json` conserve le résumé du contrôle exact.
