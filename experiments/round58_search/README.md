# Recherche bornée58

Toutes les sorties de ce dossier sont flottantes, jamais des preuves.
scan.py énumère un réservoir fini puis le mélange avec graine58001.
Le lot s'arrête après37profils/10candidats,21,353s. Les paramètres complets,
les échecs éventuels et les temps sont dans scan.json.

precise_optimize.py et precise_lp.py réduisent la tolérance de coût réduit
pour candidate_004. central_precise.json sert seulement à choisir un
support de reconstruction. La preuve NS58 repose sur les contrôles exacts
séparés de round58_central et round58_review.

Le scan ne couvre ni tous les profils ni tous les noyaux. Aucun degré
algébrique ne se déduit d'un petit écart numérique ou d'un résidu scalaire.

Un second scan (broad_scan.py, graine58002) autorise aussi les groupes à
un mode :24198profils dans le réservoir,120exécutés en81,294s,0exception.
Aucun candidat ne passe simultanément le filtre heuristique de contrastes
non linéaires et l'écart numérique<1e−6. Certains calculs sont inachevés
(gap maximal environ4,5e−4) : ceci n'est pas une exclusion mathématique.
Les paramètres et résidus de tous les essais restent dans broad_scan.json.

Le premier profil non convergé de la file a été raffiné :m33,T4,r16,q467.
Tolérance plus stricte,923itérations,6,155s ; gap numérique−2,1e−13.
Il satisfait finalement x=u et y=0 à environ1,4e−13, contrairement à
l'impression donnée par son itéré incomplet. La différence z−w reste
non nulle. Cette piste ne justifie donc pas une relation non linéaire ni
un degré algébrique nouveau. Sortie complète préservée séparément.
