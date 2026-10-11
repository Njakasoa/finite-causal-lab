# Commandes root41

Un calcul root à la fois, en parallèle avec au plus un calculSol et un
appelClaude. Chaque expérience Python porte une alarme550s. Les fichiers
scientifiques≤40 sont gelés.

```bash
python3 -B experiments/round41/extreme_physical_lp.py
```

Essai nouveau : combiner −(p+q)mass2,−mass5 et(p+q)^4(NU−NX),
nécessairement≤0 aux selles physiques, surλ∈[0,1/4]. Aucun résultat
n'est déduit d'un éventuel échec du solveur rationnel.

```bash
python3 -B experiments/round41/extreme_physical_lp.py --all-masses
python3 -B experiments/round41/extreme_energy_split.py
python3 -B experiments/round41/check_domains.py
python3 -B experiments/round41/check_order_gap.py
```

Les deux LP (restreint et huit masses), pour chaque signe, retournent
LP_NO_WITNESS. L’échec concerne ces multiplicateurs constants seulement.
La décomposition énergétique vérifie quatre identités génériques :
N S = D(d0+d1)²+G² et son identité dérivée, pour les deux signes.
Le signe requis de −L est opposé sur toute la base Bernstein ; les
coefficients de (DS)′ sont mixtes. Cette route ne donne pas d’exclusion.
Les candidats de positivité D,S,d0+d1 ne sont pas inscrits comme théorèmes.

Audit géométrique p01 : quatre domaines,112simplexes,358faces et733chaînes
orientées vérifiés ; quatre mutations rejetées. Le premier démarrage du
contrôleur de gap a échoué sur un nom de champ de métadonnées
(`lambda_interval` contre `parameters.lower/upper`) ; correction locale
sans changement du certificat ni de l’arithmétique.

```bash
python3 -B experiments/round41/lower_domains.py
python3 -B experiments/round41/lower_sign_attempt.py --event zero
python3 -B experiments/round41/lower_sign_attempt.py --event p00
python3 -B experiments/round41/lower_conjecture_diagnostic.py
python3 -B experiments/round41_claude/check_identities.py
python3 -B experiments/round41/coverage_after.py --output experiments/round41/coverage_after.json
```

π0 :32.11s, D candidat sur8cartes ; Pcrit mixte surles8.
p00 :167.97s, D candidat sur34cartes ; Pcrit certifié sur16, mixte sur18.
Ces domaines42cartes n’ont pas encore d’audit géométrique indépendant :
aucune nouvelle preuve de positivité globale n’est inscrite. Diagnostic
780points entiers exacts sans Pcrit négatif, sans portée universelle.
80identités A/C sont vérifiées génériquement en7.28s.
