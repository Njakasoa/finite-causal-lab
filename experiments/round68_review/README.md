# Sous-lot68 — reconstruction uniforme et moyennes conditionnelles

Dossier gelé après contrôle exact et contre-revue root favorable. Fichiers
historiques≤67 préservés. Aucun appel externe ou sous-agent depuis ce dossier.

`full_stationarity.py` expose `mass_polynomials(index,sign,eh,lh,order)` pour
les22contextes signés des cartes54/55/114/115 après exposition et CO66.
Ordre des variables : `(alpha,rho,p,q,a,t)`. Les deux masses réelles sont
θ=hardcube011 etφ=softligne20. `closed_layers` fournit leurs14formules
affines explicites. `conditional_co.py` expose les différences conditionnelles
exactes Shigh/Alow et les numérateurs de leurs bornes CO.

`elimination.md` prouve le covecteur uniforme d'échelle, ses charges positives,
les14numérateurs et les deux compatibilités sans inversion. `co_bounds.md`
dérive les bornes exactes et le renforcement strict54/55
a(2p+5q)−2(p+q)>0. `review.md` fixe le verdict et la portée.

Contrôle standard, avec comparaison au modèle scalaire indépendant root :

```bash
python3 -B -m experiments.round68_review.check --output /tmp/round68-review.json
```

PASS22contextes,308formules de masses,9,891s lors du dernier contrôle. Les
identités sont polynomiales exactes, pas une grille d'évaluations. Python
standard et fractions rationnelles ; plafond540s, un processus de calcul
de notre côté. L'option `--no-root-comparison` contrôle seulement les
identités locales ; elle n'est pas la commande de référence du manifeste.

La sortie archivée `verification.json` reste gelée ; `--output` permet un
rejeu ailleurs. `manifest.json` énumère les fichiers propres et les sources
scientifiques lues avec leurs empreintesSHA256. Les fichiers globaux de
suivi mutables n'en font pas partie.

Ce sous-lot n'établit ni exclusion uniforme d'une carte, ni alignement
H0/H1, ni optimalité d'un noyau à taille finie. La borne32 et la portée
historique restent inchangées ; aucune formalisation compilée.
