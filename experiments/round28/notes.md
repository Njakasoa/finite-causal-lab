# Session28 — symétrisation par réplication

Base19f1ee0. Tour précédent : progrès vérifié, commit et patch reconstruits,
415tests PASS et reproduction globale196,072s. Objectif toujours actif.

Un lot Sol6.1Max et une revue ClaudeOpus5.5High à plafond1800s, uniquement
les deux documents autorisés. Handle Claude40123 ; ne pas relancer sur
observation expirée. Calculs locaux standard Python rationnels, ≤470s.

Root dérive RP : T copies cycliques rendent les sommes par type nulles dans
chaque grand mode ; BR puis le quotient des copies prouvent l'optimalité
globale du profil identique dès rfH entier. Sol contre-vérifie immédiatement
les marges séparées, CP, la somme directe et le scaling exact des énergies.
La borne du clone reste globale sans divisibilité, mais le retour au système
d'origine ne s'effectue alors pas automatiquement. Aucun résultat non
commensurable n'est annoncé par cette preuve.

Premier appel du checker global : rejet attendu de son nouveau nom de schéma
par le checker EP gelé. L’adaptateur fournit maintenant explicitement le
sous-document EP ; aucune assertion du checker historique n’est supprimée.

Claude termine normalement470,236s ; MB établit la convexité en populations.
Root combine MB, dilation rationnelle, BR et quotient : PB résout la suffisance
universelle de N0 et l'équilibrage des comptes hauts, même sans rfH entier.
Sol valide le retour entier et les restrictions CP persistantes. Le seul
contre-exemple orbitope précédent reste valide, mais n'interdit pas la dilation.

UD remplace la liste des profils par deux groupes de modes, quatre catégories
par groupe ; cinq comptes libres et dualité LP donnent24variables maximum.
Théorème BPR14.16 lu au primaire : degré algébrique uniformément borné,
algorithme théorique polynomial en T numérique. Aucune QE exécutée.
Sol relit la formule et clôt AM, deux orbites de profils globaux uniques.

Contrôles : trois témoins RP globaux, trois transferts cycliques, deux transferts
après mélange/dilation dans le cas rfH2/3,94orbites indépendamment énumérées.
Seize mutations root et dix Sol rejetées. Le checker des populations retourne
1289/1131 contre69/29 initial, sans prétendre optimiser le couplage témoin.
Le lot Sol conserve aussi une réfutation de l'extension de son dual aux comptes
non binaires. Les preuves universelles ne sont pas remplacées par ces contrôles.

Commandes locales : python3 -B experiments/round28/build_global.py OUTPUT ;
mêmes commandes pour build_replication.py, build_population.py et build_orbits.py.
Vérifier par verify_global.py, verify_replication.py, verify_population.py,
verify_orbits.py CERTIFICATE. Audit négatif : audit_corruptions.py.
Reproduction : python3 -B experiments/round28/reproduce.py ; lot Sol :
python3 -B experiments/round28_profiles/reproduce.py. Le reproducteur global
python3 reproduce.py exécute aussi tous les tests et archives précédents.
Une seule computation locale à la fois, timeout enfant470s et lot590s.
Aucun nouvel appel Claude lors des vérifications. Registre et état actualisés.

Dernière relecture : corrigé une phrase trop forte sur les pentes u=1.
À h=0, les charges ne sont pas nécessairement nulles. L'argument valide est
la préservation de l'intervalle entier [0,q+sigma] par mélange de populations,
dilation, transferts BR et quotient. Théorèmes inchangés ; bornes CP.4
traitées directement. RP renvoie maintenant explicitement à PB pour N0.
