# Tour43 — implication terminale et admissibilité physique

Base18dfa69744b513eb4f297940fd5cd7511f050d03 propre. README, STATE,
RESEARCH_QUESTION et les notes/preuveLP42 relus. Propriété exclusive
de ce dossier et de proofs/lower_physical_obstruction.md si une preuve
est obtenue. Aucun lot≤42 ne sera modifié, aucun sous-agent.

Premier objectif : sur les domaines nécessairesπ0/p00, décider si
C(1)<0 impliqueG(1)=NU(1)−NX(1)>0. Priorité à une identité ou un
contre-exemple rationnel motivé ; aucune reconstruction des certificats42.
Root traite le lieuG=0 et l'énergie de frontière, Claude une approche
analytique distincte. Un seul calcul actif ici, Pythonstandard/Fraction,
alarme≤530s.

LP42 donne déjà une seule racine éventuelle, simple,λ>1/2,C(1)<0.
Cela ne vérifie niν<1 ni les huit masses. Les conjectures conditionnelles,
diagnostics exacts, preuves et échecs seront explicitement distingués.

## Résultats et commandes43

1. `python3 experiments/round43_lower/endpoint_gap.py` : G(1)/(p+q)
   non négatif sur42cartes, degré6, 8820coefficients. Les huit cartesπ0
   sont strictes ; les zéros supplémentaires p00 doivent être classifiés.
   L'essai de facteurs affines est conservé, sans être requis par la preuve.
2. `python3 experiments/round43_lower/classify_zeros.py` : PASS en7,659s.
   Toutes les14+2faces p00 non exclues imposent μ1=μ2=1 ; C(1)=G(1)=0
   identiquement sous la substitution du coin, pour s±.
3. `python3 experiments/round43_lower/build.py` : certificat déterministe
   construit en8,345s depuis le modèle40. Aucun runtime dans le certificat.
4. `python3 experiments/round43_lower/check.py` : PASS en8,964s depuis
   le modèle39, conversion combinatoire directe/inverse,1302faces,
   22mutations rejetées. Rapportverification.json. Aucune reconstruction
   scientifique supplémentaire nécessaire après les seuls ajouts de prose
   et d'inventaire.
5. Racine : H=L+G>0 sur42/42cartes,55440coefficients,45550positifs,
   22identités et14mutations, PASS en196,802s. Contre-revue analytique
   favorable : identité sans division, ds>0 affine, contradiction par
   continuité ; ni S>0 ni G′ ne sont requis.
6. Relecture entière de LB43 parroot favorable. Couverture racine :
   24nouveaux cas signés exclus,40restants dont20aprèscomplément.
   Ce compte ne traite pas arbitrairement des collisions supplémentaires.

Les trois premières commandes sont de nouvelles opérations43 ; aucune
régénération42. Tous les calculs ont une alarme≤520s et sont séquentiels
chez cet agent. Les échecs uniformes42 sont conservés dans leurs lots.
L'implication terminale est maintenant prouvée, pas simplement diagnostique.

Un essai de lecture `sed ... experiments/round42_lower/manifest.py` a
renvoyé « No such file or directory » : le fichier historique se nomme
freeze.py. Aucun fichier ni calcul n'a été modifié par cet échec de chemin.
Une première application du patch de documentation a échoué sur un
contexte de ligne mal recopié ; le patch a été corrigé, sans changement
de code mathématique ni de certificat.

Après gel : `python3 experiments/round43_lower/freeze.py`, puis
`python3 experiments/round43_lower/reproduce.py --baseline` pour les
empreintes et les trois mutations de manifeste seulement. Le replay
scientifique optionnel `--all --report /tmp/fcl43-terminal.json` demeure
distinct du contrôle racine H et des lots historiques.
