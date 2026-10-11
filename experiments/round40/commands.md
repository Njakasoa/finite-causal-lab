# Commandes root40

Python3 standard, rationnels Fraction. Un calcul root à la fois, en parallèle
avec au plus un calcul Sol et l'appel Claude. Sources≤39 figées.

```bash
python3 -B experiments/round40/remaining_phases.py
python3 -B experiments/round40/extreme_models.py
python3 -B experiments/round40/extreme_domains.py
python3 -B experiments/round40/extreme_gap_attempt.py
python3 -B experiments/round40/extreme_combination.py --event twoA
```

Les expériences de modèles et de signes ont une alarme550s. Les temps
sont archivés dans leurs résultats. Un échec de base Bernstein ne donne
aucune conclusion sur les racines admissibles. Couverture et modèle
indépendants restent nécessaires avant toute exclusion universelle.

```bash
python3 -B experiments/round40/extreme_combination.py --event twoA --direction -1
python3 -B experiments/round40/extreme_root_diagnostic.py
```

Le premier rapport twoA_combination.json correspond au signe+1 avant
l'ajout de l'argument direction ; il est conservé. Le signe−1 ne donne
pas davantage de certificat. Les27 points du diagnostic de racines sont
les sommets finis et barycentres des cartes indiquées ; ils ne sont pas
présumés des profils entiers ou des classes CP. Les15 racines isolées
violent toutesNX>NU, sous contrôle de signe exact au zéro algébrique.

```bash
python3 -B experiments/round40/extreme_gap_cut.py
python3 -B experiments/round40/extreme_gap_cut.py --cutoffs 1/4 1/3 2/5 --output extreme_gap_cut_lower.json
python3 -B experiments/round40/extreme_combination.py --event twoA --lambda-hi 1/2
python3 -B experiments/round40/extreme_combination.py --event twoA --direction -1 --lambda-hi 1/2
python3 -B experiments/round40/extreme_combination.py --event twoA --lambda-hi 1/4
python3 -B experiments/round40/extreme_mass_attempt.py
python3 -B experiments/round40/extreme_mass_combination.py
python3 -B experiments/round40/check_domains.py
python3 -B experiments/round40/check_extreme_gap.py
python3 -B experiments/round40_claude/check_reduced_form.py
```

Combinaisons critiques et de masses : échecs conservés, aucune conclusion
d’exclusion par leur seul échec. Gap2λ sur[1/4,1] : PASS indépendant,
2640coefficients et4mutations. Domaines :6PASS,4mutations. Chaque
commande nouvelle est bornée par une alarme550s.

```bash
python3 -B experiments/round40/check_line_gap.py
python3 -B experiments/round40/coverage_after.py
python3 -B -m experiments.round40.reproduce
```

Le replay utilise des sorties temporaires pour préserver les octets
archivés ; seuls les temps de calcul sont ignorés à la comparaison.
Aucun appelClaude ni essai exploratoire lourd n’est relancé.
