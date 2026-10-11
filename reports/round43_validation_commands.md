# Validation ciblée43

Base18dfa69744b513eb4f297940fd5cd7511f050d03. Les résultats scientifiques
historiques≤42 restent gelés ;200affirmations antérieures conservées.

Commandes effectivement exécutées pour les nouveaux résultats :

```bash
python3 -B experiments/round43/build_gap_zero.py
python3 -B experiments/round43/check_gap_zero.py
python3 -B experiments/round43_lower/build.py
python3 -B experiments/round43_lower/check.py
PYTHONPATH=src python3 -B -m unittest discover -s tests -v
python3 -B -m experiments.round43.reproduce --baseline --report experiments/round43/reproduction.json
python3 -B experiments/round43_lower/reproduce.py --all
```

L’affectation round_forty_three_terminal est exécutée depuis reproduce.main
par extraction AST, après validation du chemin et des arguments. Le nouvel
appel root complet est vérifié statiquement ; sa baseline est exécutée et
les empreintes du contrôle H déjà passé sont conservées. Ce contrôle de
196,802s n’est pas répété après ajout du wrapper. La validation ne prétend
pas avoir relancé tous les anciens lots ni le nouveau wrapper root complet.

Pour rejouer l’audit mathématique H avec ses contrôles de provenance :

```bash
python3 -B -m experiments.round43.reproduce
```

Le lanceur global reproduce.py inclut cette commande et le replay terminal.
Les vérificateurs sont séparés des constructeurs, avec modèles distincts39/40,
conversions combinatoires directes, identités inverses et examen des faces.
Aucun solveur flottant, recherche de profils ou nouveau test miroir du code.
39mutations distinctes :14H,22terminales,3manifestes.

Script local d’intégration : `/tmp/finite-causal-round43-validation.py`.
Ses résultats sont conservés dans round43_validation.json et.log. Chaque
expérience est bornée sous600s. L’unique appel Claude,770,671s, utilise
le délai1800s demandé ; aucune relance ni processus laissé en cours.
