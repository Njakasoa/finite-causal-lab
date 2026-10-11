# Revue indépendante de MD44

Relecture analytique du texte `proofs/middle_support_determinant.md` et du
contrôleur `experiments/round44/check_determinant.py`, après le producteur
local `inspect_low_degree.py`. Avis favorable, sans exclusion physique
supplémentaire.

Le contrat impose huit populations entières strictement positives,
`c=2l−r>0`, `h=2r−l>0`, le support dur 1000/P10 et un support doux contenu
dans p10/A<B. Les masses nulles sont permises. Les douze masses douces du
texte concordent avec le système affine gelé ; les deux triangles et les
deux signes sont présents. Les quatre domaines sont nécessaires et leur
couverture indépendante compte 56 simplexes, 290 faces et 493 chaînes.

La normalisation `Mhat=9pq(p+q)M`, `bhat=3pq b` et la projection
`Pλ(X,U)=(X,X−λU,λX,U,X)` sont cohérentes avec la formule finale de
`(X,U)`. Le retrait exact du facteur `p+q>0` du déterminant est légitime.
Les 92 400 coefficients de degrés (7,4) sont contrôlés depuis le modèle39
par produits extérieurs, distinct du producteur40. Le contrôle des 31
faces de chaque simplex traite l'intérieur en λ et séparément les deux
extrémités. Les seules faces nulles sont exclues par `p,q,2p−q,2q−p>0`.
Cela donne bien `D>0` sur `[0,1]`, y compris lorsque certaines masses
s'annulent.

Les 24 mutations scientifiques du déterminant et les quatre mutations
géométriques sont distinguées. La preuve n'infère pas la positivité définie
de la matrice complète à quatre variables, ni une stationnarité physique,
ni l'exclusion d'un cas du catalogue. La collision avec des colonnes
supplémentaires exige un autre contrat. Aucune nouveauté historique ou
formalisation compilée n'est revendiquée.
