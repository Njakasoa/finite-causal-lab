# Contrôle fini62 — quatre cartes pure cube

## Portée

Le contrôle porte uniquement sur les120profils CP archivés dans
`projected.json`, pour T=3, groupes2+1, huit catégories positives et les
cartes SC51 d'indices78,79,218,219. Il ne prouve aucune exclusion uniforme,
aucune couverture universelle par H0∪H1 ni amélioration de la borne32.
Le contrat IG/CP reste celui des preuves du laboratoire : même transducteur
pour toutes les préparations et politiques, action avant observation,
m états persistants, horloge externe, aucune graine persistante gratuite,
m,T,r fixés avant q→∞. Ce calcul concerne le problème limite, pas un
optimum à q fini ni une nouvelle réalisation de mémoire.

## Vérification exacte

`python3 -B -m experiments.round62_search.check_finite`

Le programme contrôle les congruences CP de chaque profil et la présence
exactement une fois de chacune des quatre cartes. Les poids sont affines
en deux masses libres séparées theta et phi. Leurs intervalles admissibles
fermés sont calculés par intersection de toutes les inégalités de poids.
450cartes ont un intervalle vide ;30restent, frontières comprises.

Écrire lambda=z/x dans(0,1), X=x et U=u. Les équations de la restriction
à la surface pure cube donnent K(lambda)(X,U)^t=d(lambda), avec les
notations D=detK, NX etNU de `round52_cube/model.py`. La restriction
élimine exactement theta etphi. Le déterminant a des coefficients de
Bernstein non négatifs, dont au moins un strictement positif, pour chacune
des30cartes : D>0 sur(0,1). Il n'y a donc pas de cas singulier perdu dans
ce lot fini. Les amplitudes stationnaires sont NX/D etNU/D.

Poser N=d0*NX+d1*NU. La stationnarité dans lambda impose
C=N'D−ND'=0. Les30cartes sont exclues par une couverture de(0,1) en
intervalles rationnels et points rationnels : soit C a signe strict,
soit D>0 etNU−NX>0, en contradiction avec U<X. Les points de subdivision
sont contrôlés séparément, car un signe Bernstein strict dans l'intérieur
d'un intervalle ne prouve pas automatiquement le même signe aux extrémités.
Tous les coefficients et divisions sont rationnels exacts.

Sur28cartes, le signe Bernstein de C est déjà positif sur tout(0,1).
Les deux cartes restantes ont l'indice78 et les paramètres(l,r,a,b,s)
(4,4,1,3,−1) et(24,14,1,13,−1). Le même contrôleur les ferme par
subdivision et/ou exclusion de l'ordre U<X. Aucun calcul flottant n'est
utilisé dans cette certification. Les sorties conservent les coefficients.

## Découverte numérique distincte

`projected.py` avait trouvé152racines numériquement sur480cartes, avec
113rejets d'ordre ou borne,37masses négatives et2déterminants projetés
nonpositifs au seuil numérique. Aucun candidat n'avait été retenu.
Ce constat seul n'aurait pas constitué une preuve, notamment pour les
racines multiples ou les déterminants singuliers. Le contrôle rationnel
ci-dessus est plus fort sur ce lot, mais reste strictement fini.

`feasible_bernstein.json` est un diagnostic intermédiaire conservé ;
`finite_verification.json` est la sortie du contrôle exact reproductible.
Pas de formalisation compilée, pas d'audit de nouveauté propre à ce
contrôle fini et pas de résultat sur tous les noyaux ou tous les profils.
