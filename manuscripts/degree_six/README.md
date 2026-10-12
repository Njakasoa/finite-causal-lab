# Premier manuscrit : constante de degré six

Version locale 0.1 du 12 octobre 2026. Le [source LaTeX autonome](main.tex) contient le premier texte rédigé : problème et contrat opérationnel, résultat principal, passage asymptotique, profil global, certificat explicite, degré de la valeur, corps nécessaires, incréments fixes, séparation quantitative et conséquence Presburger. Les annexes donnent les polynômes exacts et la carte des dépendances.

L’[audit d’antériorité](prior_art_audit.md), également disponible en [JSON](prior_art_audit.json), compare les passages directement lus de quinze textes primaires. Huit dossiers partiels ou non vérifiés restent signalés. Le degré six en optimisation, l’énergie de c-optimalité et l’irrationalité comme obstacle aux plans exacts ont des antécédents. La contribution candidate est la réalisation certifiée dans la famille entière précise et ses conséquences. **La priorité historique reste non établie.**

Les replays exacts D6 et NP53 passent. Le contrôle de transcription compare les polynômes, le faisceau, les masses et le profil du manuscrit aux données gelées. Il vérifie aussi les références et la conservation des travaux préexistants. Il ne remplace pas les preuves analytiques.

La compilation PDF n’a pas pu être effectuée : le compilateur intégré demande la configuration du bac à sable Windows, et aucun compilateur TeX n’est installé dans cet environnement. Le source est conservé; la demande d’ouverture dans Codex est enregistrée comme mise en file. Aucun PDF ni aucune formalisation logique compilée ne sont annoncés.

Prochain jalon du manuscrit : intégrer les estimations détaillées de stabilité et de courbure, puis relire toute la chaîne IG/CP/PB de manière autonome. La preuve de stabilité de la version 0.1 est explicitement condensée et renvoie aux pièces analytiques du dépôt. En parallèle, fermer les lacunes bibliographiques Kunert–Martin/Kiefer, vérifier les versions finales et les corrigenda, puis reprendre la comparaison historique. Auteurs et affiliations restent à renseigner avant toute soumission.

Les 136 supports ouverts et les questions sur 164/165 restent des pistes distinctes du labo; ils ne sont pas des hypothèses du résultat D6. Cette version réexpose FCL-218 à FCL-221 et n’ajoute pas de nouvelle affirmation mathématique.

Reproduction depuis la racine du dépôt, commandes séquentielles :

```bash
python3 -B experiments/round52/reproduce.py --report experiments/manuscript_degree_six_20261012/round52_replay.json > experiments/manuscript_degree_six_20261012/round52_replay.log 2>&1
python3 -B experiments/round53/reproduce.py --report experiments/manuscript_degree_six_20261012/round53_replay.json > experiments/manuscript_degree_six_20261012/round53_replay.log 2>&1
python3 -B experiments/manuscript_degree_six_20261012/verify_manuscript.py
```

Ces commandes utilisent Python standard et des sorties séparées des artefacts historiques. Le lot D6 relit les consultations anciennes uniquement hors ligne; il ne transmet rien et n’effectue aucun nouvel appel Claude. Les expériences sont bornées à moins de dix minutes chacune et exécutées séquentiellement. Tout le manuscrit et ses artefacts restent locaux, sans push, dépôt public ou licence nouvelle.
