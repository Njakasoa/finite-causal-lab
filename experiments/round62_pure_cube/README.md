# PC62 — obstruction uniforme79 et contre-revue finie

Base73d8243. Dossier propre Sol6.1Max, sans modification de61ou antérieur.
Contrat IG/CP/PB : mêmes préparations et politiques, action avant
observation, m états persistants, horloge externe, label initial seulement
et aucune graine persistante gratuite. T3 et classe CP fixes avant q→∞ ;
marges conservées séparément dans chaque couche.

Cible : CK51 indices78,79,218,219, strictement une paire dure1000,
w=x, x>max(z,u)>0. La carte79 est exclue UNIFORMÉMENT pour les deux
signes, huit populations positives et masses nulles admises. Les cartes
78,218,219 restent ouvertes. Aucune conclusion globale d'alignement,
de degré, de nouveauté historique ou de formalisation.

Le modèle PC52 conserve les paramètres de massesθ etφ. La projection
sur w=x et la quadrique dure utilise v=X(1,−ab,a,b,1) pour78/79 ou
X(1,2−ab,a,b,1) pour218/219, a=z/x,b=u/x∈(0,1). Les réponses aux cinq
différences d'équations par état sont un raccord possible, sans inversion
du Laplacien singulier.

La preuve est dans card79_obstruction.md. Les marges excluent s=−1 ;
pour s=+1, elles ramènent la carte à trois familles entières. Un certificat
Bernstein de256coefficients exacts rend 2B_a A−B A_a strictement positif,
en contradiction avec la stationnarité sans inversion. Les frontières
d=3, les masses nulles et les Laplaciens singuliers sont conservés.

Commande canonique, depuis la racine du dépôt :

    python3 -B -m experiments.round62_pure_cube.check

Option --output pour un rejeu sans écraser verification.json. Le contrôleur
importe uniquement les deux modules symboliques de ce dossier. Il reconstruit
les marges par comptes catégoriels et RREF, puis les huit matrices symboliques
des quatre cartes et deux signes. Il vérifie les256coefficients uniformes79
et rejoue indépendamment les480cartes du lot fini root, en contrôlant35
intervalles ouverts et5points rationnels. Son succès sur ce lot ne ferme
pas les trois cartes restantes pour tous profils.

Les diagnostics probe_tangent.py et probe_universal.py sont distincts de
la preuve. Le premier importe PC52 et ne traite que le pool fini archivé ;
le second conserve l'échec réel du test G=Ga−bGb sur une relaxation plus
large. Aucun nouveau profil numérique n'est exploré dans ce dossier.
Les erreurs et sorties intermédiaires sont conservées dans errors.md et
les fichiers JSON de diagnostic. review.md distingue les portées ;
commands.md donne les commandes. Le manifeste final exclut les suivis
évolutifs README/STATE/RESEARCH_QUESTION de ses dépendances.
