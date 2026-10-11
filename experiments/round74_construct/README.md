# Construction74 — certificat de masse144±/145+

Statut : preuve analytique et vérification rationnelle exacte PASS ; contrelectures documentaire et arithmétique indépendantes favorables. GEL74 autorisé explicitement par la racine après ces revues. La branche145− relève d’un certificat de marges distinct du lot analytique74.

Le certificat local établit l’exclusion uniforme des branches144−,144+,145+ sous IG/CP/PB,T=3,huit populations entières positives,c>0,h>0,hard1000 strict,exactement une paire dure et les sept colonnes douces tendues pour le même dual. Les masses nulles et matrices énergétiques singulières restent admises. Les contrastes a=z/X,b=u/X sont indépendants.

Le certificat prend P=−num(masse douce ligne00)+cGa+dGb. Pour144+/145+,c=d=0. Pour144−,des multiplicateurs entiers par cellule suffisent. Les90 cellules portent329670 positions de coefficients Bernstein,310915 positifs et79 faces nulles physiquement exclues. Le vérificateur indépendant des primitives de découverte reconstruit les domaines, les coefficients et leur conversion inverse vers puissance ; premier PASS en24.2155s.

Depuis la racine :

```sh
python3 -B -m experiments.round74_construct.check
python3 -B -m experiments.round74_construct.check --output /tmp/round74_construct_replay.json
```

Le second appel écrit seulement la sortie demandée et conserve les archives. Le premier résultat local est verification.json. Les scripts de découverte restent séparés dans mass_probe.py,separator_probe.py,curate.py avec leurs paramètres, sorties et journaux. Les échecs de signe direct144− restent conservés ; aucune des neuf boîtes72 n’est recalculée.

model.py reconstruit les marges depuis les cellules SC51/64, utilise les masses dures fermées et une RREF douce locale, compare deux expansions de l’énergie et contrôle MX72.5. Sa seule dépendance de code scientifique historique est la représentation Poly62. check.py partage ce modèle mais réimplémente énumération de sommets,pulling,expansion affine,sommation Bernstein directe et inverse. La contrelecture externe reconstruit séparément l’énergie depuis les huit catégories.

Voir mass_obstruction.md pour la preuve, session.md pour les commandes et durées. Revues favorables : experiments/round74_analytic/mass_obstruction_review.md et experiments/round74_review/audit.md. Les statuts candidats des archives JSON restent conservés comme états chronologiques de leur production. Aucun candidat optimal, couverture H0∪H1, priorité historique ou formalisation compilée n’est annoncé. Les suivis globaux relèvent de la racine après revue.
