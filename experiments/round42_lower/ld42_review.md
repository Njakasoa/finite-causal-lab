# Contrelecture LD42 — déterminant des supports inférieurs

Lecture de `proofs/lower_support_determinant.md` et des rapports parent
de couverture et de déterminant. Revue analytique favorable, conditionnée
aux contrats de supports déjà explicités dans le texte ; aucune nouvelle
exécution de la conversion du déterminant n'est revendiquée ici.

Le facteur retiré p+q est strictement positif pour les tailles finies.
La non-négativité de toutes les bases de degré7×4, puis l'examen exhaustif
des faces nulles, établit D>0 pour lambda∈(0,1). L'audit séparé de la
tranche j=0 établit bien le bord lambda=0. Aucune conclusion à lambda=1
n'est utilisée. Le certificat couvre 42 simplexes et 69300 coefficients.

Pour un couplage contenu dans le support fermé, les six marges déterminent
les six masses douces de façon unique. Les paramètres durs θ,η
disparaissent polynomialement de K. La matrice certifiée est donc la
bonne projection du vrai couplage, même sur les frontières de masses.
L'inversion donnée dans LD42 est licite. D>0 seul ne prouve ni Ψ4
définie positive, ni stationnarité complète, ni admissibilité des masses.

Le raccord d'ordre est cohérent : en1000, p00=lambda(1−lambda nu)
est strictement entre0 etlambda pour0<lambda,nu<1. Les événements
π0/p00 précèdent donc tous les seuils de paires qui peuvent permuter
lorsque nu traverse lambda. Le support à ces deux prix reste identique.
La collision nu=lambda ne crée pas de colonne supplémentaire active
à ces prix ; cette observation doit être confirmée par le catalogue
exact dans le contrat final, comme le demande le texte LD42.

Le complément de marques change1000 en1110 et le triangle bas en haut.
Il transforme les cellules de cube par (I,J,K)→(1−I,1−J,1−K), les lignes
par (n,L)→(2−n,1−L), et le prixπ en2lambda−π. Ainsiπ0 correspond à
π2lambda etp00 àp11 du motif1110, pas aux supports extrêmes1000
du tour40. Il faut garder cette distinction dans tout corollaire.

Aucun trou identifié dans la preuve LD42. La version finale a été
relue après ajout du contrat root42 : douze marges, quatre rangs6,
quatre contrats d'ordre, phases contenues et quatre compléments PASS.
Les écarts de prix sont stricts à nu=lambda et justifient donc aussi
la collision à support contenu. Les limites indiquées sont conservées.
