# AW — Témoins optimaux dans un corps de degré au plus six

Boucle34, preuve root relue intégralement par Sol6.1Max. Dépendances FD33/RC32 ;
aucune nouveauté historique ou formalisation compilée revendiquée.

## AW.1 — Portée

Conserver intégralement IG/CP, son interface et ses quantificateurs : un
encodeur et transducteur pour toutes les préparations et politiques,
action avant observation, m états persistants et horloge externe. Aucun
label ou aléa persistant extérieur gratuit. Seule l'optimisation limite
à m,T,r fixés dans une classe q admissible est considérée.

Dans le régime FD (T3,k1,h>0,rfH non entier), il existe un corps réel K,
[ K:Q ]≤6, un potentiel dual optimal et un couplage primal global optimal
dont toutes les coordonnées appartiennent à K. Les orbites peuvent être
réparties uniformément sur les cellules sans agrandir K.
Tous les couplages optimaux DU PROFIL CANONIQUE FIXÉ forment un polytope
défini sur K, et ses points
à coordonnées dans K sont denses, y compris sur tout support optimal fixé.
Ce résultat ne dit PAS que K est toujours Q ni qu'un témoin doit avoir
exactement le degré de la valeur.

Sous la réduction FD, si le minimum projeté est atteint à une extrémité
rationnelle du faisceau, ou si son énergie est constante, K=Q suffit.
Si le minimum est intérieur et non constant, K peut être choisi Q(θ*),
où θ* est le paramètre critique de FD, de degré≤6. De plus

    [Q(θ*):Q(E)]≤2.                              (AW.1)

Ainsi une énergie rationnelle admet ici des témoins dans un corps de degré
au plus deux ; la rationalité des témoins dans ce dernier cas n'est pas
conclue. L'énoncé principal reste existentiel, sans borne nouvelle de hauteur.

## AW.2 — Densité dans un espace critique

Si les variations sur W sont nulles, RC donne directement K=Q. Sinon
reprendre W rationnel, p*∈W et la face de transport F de FD. Les matrices
projetées sont A+θQ, θ∈[α,β], intervalle rationnel non dégénéré ; rankQ≤4. Garder W avec
son noyau commun au lieu de le supprimer définitivement. Les autres sommets
du transport ont des écarts stricts au voisinage de p*. Ainsi le dual
restreint à W près de p* est exactement

    g(p)=min_(θ∈[α,β]) [2b'p−p'(A+θQ)p],          (AW.2)

où b est la projection rationnelle de δ. Toute construction assez proche
de p* avec g(p)=E donne un véritable potentiel dual global optimal.

Soit B* un primal global optimal, et θ0 son paramètre projeté. Le point-selle
donne (A+θ0Q)p*=b et sup_W f(B*,.)=E. Par ailleurs p*'Qp*=0, puisque tous
les transports de F sont actifs en p*. Lorsque α<θ0<β, le noyau de A+θ0Q
est le noyau commun H, rationnel, et QH=0 (différence de deux matrices).
Les solutions critiques forment q(θ0)+H, où q peut être choisi par résolution
linéaire après quotient rationnel par H. Si θ0 est algébrique, q(θ0) est
défini sur Q(θ0) ; les points de cet espace affine sur ce corps sont denses.
Tous ont la même valeur de p'Qp et la même énergie critique.

Si l'énergie R(θ) est non constante et θ0 intérieur, FD fournit un polynôme
rationnel non nul de degré≤6 annulant θ0. Puis R'(θ0)=−q(θ0)'Qq(θ0)=0.
Choisir un point défini sur K=Q(θ0) assez proche de p* donne p'Qp=0 et
f(B,p)=E pour TOUS B∈F. Les sommets hors F restent strictement séparés ;
ce point est dual optimal pour le problème complet.

Si R est constante et θ0 intérieur, choisir un θ rationnel intérieur
assez proche de θ0. Le quotient inverse dépend continûment de θ. Avec
une composante dans H rationnelle et proche de celle de p*, on obtient
un p rationnel proche de p*. R'=0 assure p'Qp=0 et AW.2 vaut E. Ceci
traite le cas constant intérieur sans supposer θ0 lui-même rationnel.

## AW.3 — Minimum à une extrémité, y compris singulière

Supposer θ0=α (le cas β s'obtient en remplaçant Q par −Q). La matrice
M=A+αQ est rationnelle PSD. L'espace affine critique

    S={p∈W:Mp=b}

est rationnel et contient p*. Tous ses points ont la même valeur critique
E, rationnelle. Sur S, il suffit de p'Qp≤0 pour que le minimum AW.2 soit
pris à α, donc soit E. On doit approcher p* par des points RATIONNELS de
ce sous-niveau ; il ne suffit pas d'approcher sans conserver l'inégalité.

Sur H0=kerM, la restriction Q est PSD : M+tQ est PSD pour t≥0 assez petit,
donc v'Qv≥0 pour v∈H0. Par conséquent q(p)=p'Qp est une quadratique
convexe rationnelle sur S. Elle vaut0 en p*.

Si q prend une valeur strictement négative sur S, tout segment de p* vers
un point de valeur négative a q<0 sauf éventuellement à p*. Les rationnels
de S sont denses ; chaque point intérieur ainsi obtenu peut être approché
par des rationnels conservant q<0. On approche donc p* par des points
rationnels de q≤0.

Sinon q≥0 sur S et son minimum0 est atteint en p*. L'ensemble de ses
minimiseurs est l'espace affine rationnel défini par ses équations
linéaires de stationnarité. Ses points rationnels sont denses. On peut donc
encore approcher p* par des rationnels de q=0.

Dans les deux cas, choisir l'approximant dans le voisinage où les sommets
hors F restent séparés. Il est dual global optimal et rationnel. Ceci
prouve le cas singulier sans invoquer une continuité injustifiée de la
pseudo-inverse au bord. La construction peut réduire la face active de F,
ce qui est permis : elle conserve exactement la valeur globale.

## AW.4 — Primal et polytope de tous les optima

Fixer le profil canonique δ et le potentiel global optimal p0∈K obtenu
précédemment. Comme dans RC,
tous les primaux optimaux de ce profil fixé satisfont la stationnarité complète

    proj_U(L_B p0−δ)=0.

Réciproquement cette équation pour B∈P donne E(B)=δ'p0=Eglobal, par PSD
et stationnarité, donc l'optimalité. Ainsi

    Opt={B∈P:proj_U(L_Bp0−δ)=0}.                  (AW.3)

Les marges et inégalités de P sont rationnelles, les équations sont sur K.
Ce polytope non vide possède des sommets sur K : résolution d'un système
linéaire de contraintes actives indépendantes, avec pivots dans K. Les
combinaisons convexes à coefficients rationnels sont denses, et restent
sur K. Sur une face correspondant à un support optimal fixé, la même
preuve s'applique ; choisir un point relatif intérieur donne la densité
avec ce support exactement. Cela couvre également les primaux non invariants.

La borne de support CS s'applique aux équations sur K de la même façon :
un sommet du polytope de poids tendus donne un optimum sur≤16orbites.
Cette borne ne compte pas les cellules étiquetées ni les états physiques.
Les catégories absentes sont déjà traitées par FD/RC, sans agrandir K.

## AW.5 — Extension au-dessus du corps de la valeur

Pour le minimum intérieur non constant, écrire R(θ)=γ+N(θ)/D(θ), avec
N,D∈Q[θ], degD≤s≤4, degN≤s−1, D(θ0)≠0. Poser E=R(θ0), et considérer

    H(X)=N(X)−(E−γ)D(X) ∈ Q(E)[X].

H est non nul (R non constante), de degré≤4. Comme R'(θ0)=0,
H(θ0)=H'(θ0)=0. Le polynôme minimal irréductible μ de θ0 sur Q(E)
est séparable et divise à la fois H et H'. Il apparaît donc avec
multiplicité au moins deux dans H. Par conséquent

    2 degμ≤degH≤4,

ce qui prouve AW.1. Comme E∈Q(θ0), la tour de corps est bien définie.
Pour E rationnel, [K:Q]≤2 ; pour degréE≥4, la borne[K:Q]≤6 impose K=Q(E).
Aux bords et dans le cas constant, AW.3 donne déjà K=Q.

## Statut et limites

Preuve analytique relue ; contrôles abstraits exacts séparés. La preuve FD de degré de valeur ne
suffisait pas seule à annoncer ces témoins : le traitement des espaces
critiques et des extrémités est ajouté ici. Aucun exemple global irrationnel
ni rationalité universelle n'est déduit. Aucune borne de taille binaire des
témoins, aucun moteur de calcul dans les corps algébriques exécuté à ce stade.
