# Contre-revue root LC50

Avis favorable après lecture intégrale de proofs/low_collision_obstruction.md.
Le contrat conserve les huit populations, les deux paires dures et les
quatre lignes douces actives. L'élimination exacte deκ est correcte :
max(0,v2−αS)≤min(1−αS,v2) équivaut à0≤v2≤1 pour0≤αS≤1.
Les quatre inégalités dures résultent bien des neuf comparaisons deθ,
les cinq autres étant automatiques dans les bornes de populations.

La comparaison des modèles porte sur les25entrées deM et5entrées deb,
pas seulement un signe final. La matrice physique du couplage admissible
est la forme PSD après projection énergétique ; le texte ne suppose pas
queM(0,0,0) soit physiquement admissible. L'annulation des trois directions
surla courbe autorise seulement le calcul deA par cette matrice de base.

XA=B etXA′=2B′ découlent des produits radial et tangent de la stationnarité
complète, couplage fixé. C=0 s'ensuit algébriquement. A≥0 donneB≥0 ;ST
fournitQ=3qA(2DλX−1)≥0. Aucun passage parB/A ouA>0 n'est requis.
Le casA=B=0 produitJ=0, contredit égalementJ>0. Les facteursTsize,3q
et9pqTsize sont positifs aux tailles physiques ; les échelles concordent.

La borneλ≥Tsize/(p+4q)>1/3 justifie l'intervalle Bernsteinouvert choisi,
y compris lorsqueST est saturée. Les1147faces contrôlées excluent seulement
p=q=0 etne suppriment aucune masse nulle physique. Le bord du triangle
α+ρS=1 reste inclus. Le contrôle exact indépendant etles37comparaisons
avec le constructeur sontPASS ; les comptages ne sont pas déduits
d'une grille : ils portent sur164835coefficients et1147faces.

Les diagnostics1373profils n'ont servi qu'à choisir une tentative. Le témoin
asymptotique négatif réfute sa généralisation aucontinuum ; le contrôle
rootcheck_diagnostics.py vérifie indépendamment ses30masses positives,
sa valeurcritique etsoninadmissibilitéST. Aucun profilIG réalisé oupoint-selle
irrationnel n'est annoncé. TP50 doit être relu séparément comme raccord.
