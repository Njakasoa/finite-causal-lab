# Session30 — localisation, rationalité centrale et complexité binaire

Base4b17cc4 propre. Tour précédent : progrès autoritatif, trois preuves,
415tests PASS49,515s, reproduction178,869s, patch reconstruit997fichiers.
Objectif majeur reste actif ; nouveauté historique non établie.

Délégation équilibrée : Sol6.1Max possède round30_central et preuve dédiée,
ClaudeOpus5.5High travaille sur localisationV, délai1800s, handle32710,
seulement tâche et deux documents autorisés. Pas de relance sur timeout
d'observation. Root analyse la complexité binaire et les antécédents.

Piste root : séparation des LP orbitaux par minimisation quadratique convexe
(c·p)^2−c·lambda sur8variables entières bornées parT. KP2000 théorème1.2
s'applique en temps polynomial en bits. Le dual énergétique concave admet
un oracle d'évaluation et de supergradient si l'on récupère un primal du LP.
BPR14.16 borne aussi la hauteur des polynômes de valeur indépendamment du
nombre de contraintes. Kannan–Lenstra–Lovasz1988 permet reconstruction exacte
à partir de suffisamment de bits, sous bornes degré/hauteur. Cette chaîne
reste à rédiger et contre-vérifier avant enregistrement comme théorème.

Jalon analytique : BX rédigé et contre-relu par Sol. L'appartenance à un
hypographe centré évite de dépendre de la récupération du primal pour
l'approximation ; la tangente BX.3 justifie aussi cette récupération.
BPR14.16 vérifié au texte primaire : la hauteur ne dépend pas du nombre
de contraintes. KLL reconstruit une valeur algébrique exacte. Aucun moteur
générique n'est implémenté ; sortie valeur seule, pas calendrier ni témoin
par cellule. Les constantes de complexité peuvent être énormes.

Claude achevé588,954s, modèle confirmé. K/Q/LB/SW relus avec Sol, deux
surinterprétations écartées : SW ne décide pas toute sortie, et H+ manque
pour les optima restreints. Pas de nouvelle invocation. Sources et prompt
archivés avec instantanés des deux fichiers autorisés.

Contrôles root :16évaluations LP rationnelles sur4paramètres,1480coûts,
216528identités tangentielles,64coupes de supergradient. Deux certificats
universels par carré pour des horizons de40et100bits : minimiseur donné,
aucune énumération. Ce sont des contrôles d'oracle et non une implémentation
de l'algorithme théorique complet. Treize altérations prévues.

Source primaire GLS1988 téléchargée temporairement depuis le site auteur,
SHA2567eda7ba2d7196d4e603e006c70f762f74b53bd6601a938ac3293c8893861b744,
37232140octets. Livre non recopié dans le dépôt ; références et passages lus
dans literature/round30.md. La reprise n'a besoin que des certificats locaux.

Commandes root :
- python3 -B experiments/round30/build_oracle.py experiments/round30/oracle_certificate.json
- python3 -B experiments/round30/verify_oracle.py experiments/round30/oracle_certificate.json
- python3 -B experiments/round30/audit_corruptions.py
- python3 -B experiments/round30/reproduce.py --report experiments/round30/reproduction.json
- python3 -B reproduce.py

Le registre154–158 distingue l'oracle, l'approximation, la hauteur, la sortie
exacte et les critères conditionnels Claude. Anciennes empreintes contrôlées
avant mise à jour de l'unique hash d'orchestration dans entropy_provenance.

Jalon Sol relu : CM réduit les variations centrales actives à une quadrique
sous localisation et monotonie explicites. Root a vérifié le passage au
minimax PROJETÉ, le noyau commun rationnel et le complément de Schur4×4 :
la valeur est de degré≤6 sous ces hypothèses. Aucun résultat universel de
localisation ni irrationalité n'est inféré. Deux contrôles globaux E88/49
et320/121 ;24circuits,56inégalités,1176cellules,14mutations. Registre159–162.
Clarifications éditoriales demandées avant gel, sans nouvelle expérience.
