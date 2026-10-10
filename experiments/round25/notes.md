# Notes de session — boucle25

Base1525138f7d29349e8ccf745c590fab6d9a627585. Objectif actif : percée majeure.
La boucle précédente constitue un progrès vérifié ; aucun blocage ni pause.

Délégation respectée : un lot Sol6.1Max (profils équilibrés, puis revue UR),
un lot ClaudeOpus5.5High via CLI WSL (théorème global à partir des deux seuls
documents autorisés). Claude terminé en547,332s, plafond1800s ; même handle
repris jusqu'à sa terminaison, aucune relance sur simple timeout d'observation.
Tous les calculs locaux sont séquentiels et bornés à590s au plus dans la
reproduction ; les sous-expériences Sol ont leurs limites480/470s.

BP : les18anciens profils ouverts cessent d'être candidats irrationnels
au minimum global. Quinze sont strictement dominés, trois fermés exactement.
Douze énergies fixées restent ouvertes. Deux minima globaux nouveaux (trois
classes avec le miroir) sont prouvés par norme et comparaison exhaustive
des deux listes minimales de chaque classe. Les500échecs de sélection de
support et les pivots sont conservés dans le lot Sol ; recherche non générale.

UR : calcul du spectre de B0 par covariance échangeable ; rayon compétitif
N≤TE0≤(T−1)N0/(T−2), T≥3. Il donne O_T(m^(T−1)) profils après BR et le
coût théorique O_T(m^(T−1)poly(log m)) de FA. E0 est aussi le minimum exact
à B0 fixé. Cela ne prouve pas l'optimalité globale des profils de norme N0.

SE : la construction produit de Claude donne une famille infinie où la
borne de norme est atteinte. Root a vérifié la congruence, les conditions CP,
les marges de chaque couche et les deux exemples rationnels. L'implication
finale 'irrationnel implique fL différent de fH' est rejetée : nécessité
n'est pas suffisance. Le témoin manuel m8 hors produit reste non vérifié.

Douze contrôles UR reconstruisent toutes les cellules centrales et une
base propre complète de U ; deux contrôles SE vérifient210cellules comprimées
et des graines entières q129/q510 (95et514cellules). Huit altérations rejetées.
Le lot BP a son vérificateur indépendant et14altérations rejetées.
Commandes : python3 -B experiments/round25/build_controls.py OUTPUT ;
python3 -B experiments/round25/verify_controls.py CERTIFICATE ;
python3 -B experiments/round25/audit_corruptions.py ;
python3 -B experiments/round25_balanced/reproduce.py ;
python3 -B experiments/round25/reproduce.py ; python3 reproduce.py.

L'audit primaire rapproche SE de la mixabilité de Bernoulli connue et CP
de Gale. Pas de preuve d'antériorité exhaustive ni de nouveauté majeure.
La piste suivante doit traiter l'obstacle global restant, pas accumuler
sans cible des profils non minimaux : suffisance éventuelle de SE.1 sous
contraintes conjointes, ou structure des vrais supports hors égalité.
