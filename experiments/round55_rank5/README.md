# Préparation à un exemple de degré supérieur à six

Recherche exacte bornée, graine55056, maximum5000supports de sept colonnes,
arrêt au13e essai. Groupes de modes2+2, couche2 parmi quatre tours :34orbites
catégorielles. Direction entière [1,-1,2,4,-6,-2,2]. Toutes ses coordonnées
sont non nulles et un mineur6×6 des colonnes vaut−4 : c'est un circuit.
La variation D=Σd_c ccᵀ annule les deux jauges de groupe et le type haut.
Un mineur principal5×5 vaut192 : son rang est exactement5.

Le contrôle indépendant du calcul par Gauss utilise uniquement des
déterminants par permutations et les identités entières. Il reconstruit
deux extrémités non négatives de mêmes marges et rejette une direction
altérée. Aucun flottant, un processus, limitesPython540secondes.

ATTENTION : ces marges construites ne sont PAS annoncées marges IG/CP.
Ni exposition d'une face énergétique, ni réalisation arithmétique, ni
optimalité globale, ni degré algébrique>6 n'est établi. L'objet sert de
candidat combinatoire à la recherche suivante, sans dépendance de UW55.

Commandes : python3 -B experiments/round55_rank5/search.py ;
python3 -B experiments/round55_rank5/check.py. Le contrôleur accepte
--output pour une reproduction temporaire sans modifier les archives.
