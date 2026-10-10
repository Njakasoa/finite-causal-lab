# Boucle34 — témoins algébriques et frontière entière des types

Base45cce7c. Python standard, rationnels exacts. Pas de nouvelle recherche
sur une grille de paramètres ni de solveur flottant.

`build_witness_controls.py` et `check_witness_controls.py` contrôlent quatre
faisceaux PSD ABSTRAITS : minimum intérieur quadratique irrationnel,
extrémité singulière avec sous-niveau strict, extrémité à minimum nul,
et énergie constante avec noyau commun. Ils ne sont PAS des problèmes
IG. Le checker implémente indépendamment les opérations dans Q(sqrt(2)),
les signes exacts, la stationnarité et la positivité aux extrémités.
Dix altérations sont rejetées, dont une fausse promotion en exemple IG.

`build_boundary.py` et `check_boundary.py` portent sur la famille IG
m3r,T3,h0k1, de valeur déjà établie par CG16. IT donne un témoin
canonique compact alternatif. Sept valeurs r :1,2,3,4,7,10,10^30+1. Ils contrôlent les
fractions, CP aux graines q18r+1, les marges de chaque catégorie, les
probabilités uniformes par label, l'équation propre, E2r/3 et C1/81.
Dix altérations sont rejetées. La grande mémoire reste comprimée en au
plus9types de cellules ; aucune énumération de3m sommets n'est annoncée.

Les preuves AW/IT sont séparées de ces contrôles finis. Les sources et
certificats ne revendiquent aucune nouveauté historique ni formalisation
compilée. Les lots antérieurs restent gelés. Délai local470secondes par
commande et concurrence totale≤4 ; la revue Claude externe a1800secondes.

Le contrôle NG `check_geometric_control.py` vérifie un cinquième faisceau
abstrait, proposé par Claude, dans Q(sqrt(5)). Il corrige son approximation
de θ et rejette cinq mutations. Aucun exemple IG irrationnel n'en résulte.
