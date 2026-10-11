# Commandes MH48

Python standard etFraction ; un seul calcul actif à la fois. Alarme interne530s.
Les lectures et écritures utilisent`/bin/bash`,sans shell de connexion.

| Commande | Rapport | Durée observée | Résultat |
|---|---|---|---|
| `python3 experiments/round48_critical/terminal_probe.py` | `terminal_probe.json` | 4.941s | Diagnostic initial préexistant ; carte0,ν=1 |
| `python3 experiments/round48_critical/inspect_interval.py` | `interval_probe.json` | 118.048s | Carte0,intervalle nécessaireν>T/R ; Cν strict au degré23,H mixte |
| `python3 experiments/round48_critical/remaining_terminal.py` | `remaining_terminal.json` | 8.831s | Terminaux cartes1..6 ; Cν positif,H mixte |
| `python3 experiments/round48_critical/broad_interval.py` | `broad_interval.json` | 15.333s | Cartes représentatives0et4 ; Cν/T strict au degré17 |
| `python3 experiments/round48_critical/build.py` | `certificate.json` | 31,392s | Construction des sept cartes,PASS |
| `python3 experiments/round48_critical/check.py` | `verification.json` initial | 32,190s | Premier contrôle indépendant,PASS |
| `python3 experiments/round48_critical/check.py` | `verification.json` | 29.287s | Version finale indépendante : PASS,302505coefficients,22mutations |

Le second contrôle scientifique suit la précision de portée qui rendNZ
auxiliaire et explicite l'identité sans division,D=0 compris. Les nombres
et empreintes des coefficients sont inchangés. Le certificat final a
l'empreinte canonique rapportée dans`verification.json`.

Après gel, employer`check_certificate.py --output /tmp/mh48_verification.json`
et`build.py --output /tmp/mh48_certificate.json`pour préserver les archives.
`check_certificate.py --baseline`contrôle les empreintes sans reconversion.
Aucune des commandes de ce lot ne lance de sous-processus de calcul.

Le premier`freeze_manifest.py`retourne1avant écriture : dépendance
`round46_planar/region_verification.json`absente. Le chemin est corrigé en
`round46_planar/verification.json`;la relance gèle l'inventaire et le
contrôle`--baseline`passe. Le premier`--baseline`,sans manifeste,retourne1.
