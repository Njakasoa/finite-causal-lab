# Audit d'intégrité et de reproductibilité — revue scientifique locale 0.1

Date : 14 octobre 2026. Auditeur : sous-agent Claude Opus 5.5.

Ce rapport a été rendu sous forme de texte par le sous-agent, qui n'avait pas le droit d'écrire. La session principale l'enregistre ici.
- Données brutes et scripts : `scripts/`, `*.json`, `pdftext/`, `recompile/`, `tests/`, `zip_extract/`, `files_with_home_paths.txt`.
- Aucun fichier préexistant n'a été modifié. `git status` compte 567 lignes, soit 566 au départ plus le dossier de cette revue. Les 7 fichiers suivis modifiés sont les mêmes qu'avant l'audit.

## Bilan

Les livrables sont intègres et reproductibles. Quatre points demandent une action :
- le ZIP n'est pas anonyme ;
- il contient des sources Lean tierces, contrairement à ce qu'annonce son propre README ;
- `reproduce.py` échoue sous Python 3.14 ;
- un `git add -A` ferait entrer environ 5 Gio dans le dépôt.

## Tableau PASS/FAIL

| Contrôle | Verdict |
|---|---|
| SHA-256 des 6 livrables contre tous les certificats, reçus, `reviews/*.json` et le registre | PASS |
| Empreintes chemin→hash (environ 11 000 entrées) | PASS : 7 écarts, tous dans des instantanés « avant » datés (voir plus bas) |
| Chronologie tex → PDF → README → ZIP → reçus | PASS |
| Pages (21 / 123) | PASS |
| Recompilation hors ligne Tectonic 0.17.0 | PASS : seuls `CreationDate` et `/ID` diffèrent, texte identique |
| `??`, Overfull, références non définies | PASS (0 / 0 / 0) |
| 4 figures vectorielles | PASS |
| Anonymat du tex et des métadonnées PDF | PASS |
| Manifeste, CRC et chemins du ZIP ; copies identiques aux livrables | PASS (4 681 / 4 681) |
| Secrets dans le ZIP | PASS : aucun |
| Anonymat du ZIP | FAIL |
| Conformité du ZIP à son `REVIEW_README.txt` | FAIL |
| ZIP mentionné dans le README livrable | FAIL (mineur) |
| Registre ↔ catalogue ↔ supplément (262, 10 familles) | PASS |
| Chiffres annoncés | PASS |
| unittest | PASS (415 tests, 59 s) |
| `certificates/verify.py` | PASS |
| `examples/check.py --verify` | PASS |
| `reproduce.py` complet | PARTIEL / FAIL |
| `.lake` et `.tools` ignorés | PASS |
| Risque de commit massif | FAIL |
| Règles AGENTS.md | PASS |

Détail des contrôles :
- **Écarts chemin→hash** : `baseline.json`, `catalogue.json` et `main_claim_map*.json` portent l'empreinte du registre `ef26b550…`, antérieure à la finalisation. Les documents racine actuels ne diffèrent de l'ancien contenu que par l'insertion d'un bloc. Le registre ne diffère que par l'ajout de 2 brouillons et 2 sorties.
- **Chronologie** :
  - sources tex à 10:01 et 10:10, rendu à 10:41 ;
  - PDF et `verification.json` à 10:56 ;
  - README livrable, documents racine et `claims.json` à 11:00:46, `final_integrity.json` à 11:00:53 ;
  - ZIP à 11:10:33, puis son reçu à 11:10:34 ;
  - revue Luna à 11:21, `delivery_receipt.json` à 11:28.

  Les 4 681 membres du ZIP sont identiques aux fichiers actuels du dépôt.
- **Journaux TeX** : 4 et 6 Underfull.
- **Figures** : environnements `picture`, aucune image matricielle (0 XObject), légendes Figure 1 à 4 présentes.
- **Anonymat de l'article** : `\author{}`, pas de champ `/Author` dans le PDF. `/Title` est absent (cosmétique).
- **Registre ↔ catalogue** : mêmes identifiants dans le même ordre, pointeurs et preuves exacts, empreintes des énoncés 262 / 262. Le supplément cite les 262 identifiants FCL.
- **Chiffres** : 46 jalons formels ; G044 donne 489 modules et 3 144 déclarations auditées ; les 219 identifiants `\path{DegreeSix…}` figurent tous dans l'`axiom_audit` G044, avec les seuls axiomes standard.
- **Textes primaires** : 21 = 15 + 6, soit 8 lus par Sol et 2 par root, moins 4 relectures ; cela correspond aux 21 `\bibitem`.
- **Consultations Claude** : la première a duré 854,19 s (14 min 14 s) pour 86 866 jetons de sortie dont 59 223 de réflexion. La seconde a duré 1 028 s (17 min 08 s) pour 125 092 jetons. Les deux se terminent par `end_turn`, donc sans troncature.
- **`reproduce.py`** :
  - Sous Python 3.14, échec au round17 avec « manifest changed ». La seule différence est le champ `python` (3.14.6 contre 3.12.3 archivé) ; `certificate.json` et `failures.json` sont régénérés à l'identique.
  - Sous `/usr/bin/python3.12`, les étapes du round 2 au round 38 passent, ainsi que la base du round39, puis le timeout de 600 s est atteint (44 étapes, `rc=124`). Aucun processus orphelin ne subsiste.
  - Par ailleurs, `experiments.run`, `round2` et `round3` régénèrent leurs sorties octet pour octet. Elles sont réécrites en place, mais à l'identique.
- **Règles AGENTS.md** : aucun remote, essais Claude expirés conservés, contre-exemples conservés, rapports en français.

## Constats par sévérité

**Moyenne**
1. **ZIP non anonyme.** 92 fichiers contiennent `/home/njakasoa/.openclaw/...` (17 931 occurrences), surtout les journaux de `lean_global_20261012/validation_0xx`. Le ZIP se déclare lui-même « not a blind submission archive », mais il ne peut pas accompagner une soumission anonyme en l'état.
2. **Sources Lean tierces incluses.** 2 520 fichiers du cœur Lean 4.34.1 (35 Mo, sans LICENSE) sont dans le ZIP. Cause : `make_review_bundle_v2.py`, ligne 31, `formal.rglob("*.lean")` n'exclut que `.lake`, pas `.tools`. Cela contredit le `REVIEW_README.txt` (« Third-party dependencies … are not bundled ») et la revue Luna ne l'a pas relevé.
3. **Risque de commit.** 57 727 fichiers non suivis et non ignorés, environ 5,0 Gio, dont 3,6 Gio de `.olean` dans `experiments/lean_global_20261012/*/compiled/`, le ZIP de 35 Mo et 2 `render.lock` vides. Il faut ajouter au `.gitignore` les `*.olean`, `*.ilean`, `compiled/`, `*.zip` et `render.lock`.
4. **`reproduce.py` non reproductible sous Python 3.14** : le manifeste du round17 enregistre la version de l'interpréteur. Le parcours complet dépasse aussi la limite de 10 minutes.

**Faible**
5. Le ZIP n'est mentionné ni dans `manuscripts/lab_review/README.md` ni dans README, STATE ou RESEARCH_QUESTION.
6. `final_integrity.json` code en dur les constantes 262, 10, 21, 8, 4, 489 et 3144, ainsi que deux champs ambigus `preservation_check_*: false`. Les valeurs sont exactes d'après le recalcul.
7. La revue Claude indépendante portait sur des sources antérieures (`ace010e0…`, `89a0ab34…`). Les sources finales en dérivent par un delta revu par Luna.
8. 348 fichiers suivis et environ 11 157 fichiers non ignorés contiennent des chemins absolus, dont `STATE.md` ligne 2123.

**Info**
9. FCL-073 et FCL-075 sont dits « périmètre original établi » dans le registre FR et le catalogue EN, alors que G044 porte `fcl07x_full_claim_closed: false`. C'est cohérent seulement si l'on distingue périmètre original et identification historique IG.1/IG.2 ; la nuance mériterait d'être explicitée.
10. Les deux certificats du round75 (64 Mo) dominent le ZIP, mais ils sont cités.

## Commandes principales

- Empreintes : `sha256sum manuscripts/lab_review/*`, puis les scripts de `scripts/` (`path_hash_audit.py`, `zip_audit.py`, `registry_audit.py`, `pdf_text.py`, `pdf_stream_diff.py`), lancés avec `python3 -I`.
- Recompilation : `recompile/run.sh`, qui appelle `tectonic --untrusted --only-cached` avec une copie du cache.
- Tests :
  - `PYTHONPATH=src timeout 600 python3 -B -m unittest discover -s tests`
  - `TMPDIR=integrity/tests/tmp timeout 600 python3[.12] -B reproduce.py`

## Écarts aux consignes

- `pypdf`, déjà installé, a servi en lecture seule faute de `pdftotext`.
- Le Tectonic de `/tmp/finite-causal-tex-wsl` a été exécuté tel quel.
