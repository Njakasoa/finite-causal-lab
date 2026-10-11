# Session58

Base9e265dadb9f3aaf3c392b92aa7af13f62a9b8fa8. Le tour57 est classé
progrès : deux résultats scientifiques et leurs contrôles ont été intégrés.
Lecture des trois fichiers d'orientation à la reprise. Objectif majeur actif.

Un Sol6.1Max réutilisé pour le critère scalaire et la contre-vérification.
L'unique appel Claude56 autorisé est observé sur la même session79442 :
non terminal lors des observations, aucun timeout de calcul ni relance.
Aucun nouveau contenu transmis ; aucune réponse importée à ce checkpoint.

Recherche bornée T5/T6 :1872profils admissibles présélectionnés, graine58001,
37profils exécutés en21,353s jusqu'à10candidats non scalaires numériques.
La sélection privilégie les changements de plancher entre couches et les
couches rares. Aucune exhaustivité annoncée. candidate_004 est central :
m23,T5,r10,q81, groupes2+3, moyennes599/325et811/325.

Raffinement du LP : tolérance de coût réduit1e−13 au lieu de1e−8,37itérations,
0,576s. L'énergie est stable mais cela reste une découverte flottante.
L'analyse des29colonnes positives suggère le sous-espace linéaire brut
(0,x,v,v+z;0,u,v,v+z). Les quadratiques de transport s'y annulent.
Reconstruction en Fraction, puis ajustement exact des masses stationnaires
et réduction à14orbites. Le certificat n'utilise plus les flottants.

Le contrôle distinct root reconstruit108orbites,16marges agrégées et
8stationnarités, les slacks complets, la classe arithmétique et la connexité
sur115sommets. Les3887000cellules sont couvertes par symétrie, pas énumérées
individuellement. Cinq mutations sont rejetées. NS58 donne un potentiel
unique non scalaire mais une énergie rationnelle : aucune irrationalité
ne résulte de la seule non-scalarité.

Sol rappelle que SC19/CI33 contiennent déjà les critères de covariance.
Il n'est pas nécessaire de réinventer ces critères ni de déclarer une
nouveauté historique. Le défaut de capacité conditionnelle observé est
un diagnostic distinct, pas une prémisse du certificat primal/dual NS58.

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
