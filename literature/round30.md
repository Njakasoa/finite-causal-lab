# Audit primaire30 — complexité binaire de la valeur IG

10–11 octobre2026. Questions : séparation sans énumérer les orbites, précision
binaire de l'optimisation convexe, hauteur algébrique, reconstruction exacte.
Les résultats généraux sont classiques ; BX est leur composition avec PB/CS.
Aucune nouveauté historique ni portée majeure externe n'est établie.

## Khachiyan–Porkolab2000 : oracle entier convexe

[Texte intégral éditeur](https://link.springer.com/content/pdf/10.1007/PL00009496.pdf),
*Integer Optimization on Convex Semialgebraic Sets*, Discrete & Computational
Geometry23,207–224. Texte consulté pp208–212,222–223 ; théorèmes1.1/1.2,
application à l'optimisation polynomiale convexe p209, proposition2.1.
Dimension entière fixée : le calcul exact est polynomial dans l'encodage
binaire des coefficients. BX minimise (c·p)²−c·lambda sur huit comptes
entiers à contraintes linéaires ; son Hessien2pp′ est PSD. Un épigraphe
ajoute au plus une variable, toujours en dimension absolue constante.
Ce texte couvre l'oracle, pas le choix canonique PB ni la constante IG.

## Grötschel–Lovasz–Schrijver1988 : oracles convexes et LP

[Copie intégrale des auteurs](https://www.zib.de/userpage/groetschel/pubnew/paper/groetschellovaszschrijver1988.pdf),
*Geometric Algorithms and Combinatorial Optimization*,1988.
Lien repéré dans la [bibliographie de Grötschel](https://www.zib.de/userpage/groetschel/pubnew/biblio.html).
Le lecteur web renvoyait une erreur ; téléchargement urllib réussi HTTP200,
PDF37232140octets,374pages. Texte extrait localement avec fitz déjà installé ;
aucune installation. Pages imprimées effectivement lues :104–107,112,
179,185–187. L'édition1993 n'est pas substituée à l'édition1988 consultée.

4.3.2 +4.2.5 donnent optimisation faible depuis appartenance faible pour
un corps CENTRÉ : boule intérieure et centre connus, pas seulement rayon
extérieur. BX les construit explicitement.6.4.9 traite les polyèdres bien
décrits, même avec linéalité.6.5.15 permet une solution duale basique à
partir des contraintes retournées ; le resserrement de leurs seconds
membres est contrôlé par l'identité tangentielle BX.3. La récupération
primal n'est pas nécessaire à la voie par appartenance utilisée pour BX.

Les PDF des articles1981 et corrigendum1984 ont été trouvés mais leurs
corps scannés n'ont pas été lus : aucun énoncé ne leur est attribué ici.

## Basu–Pollack–Roy : hauteur indépendante du nombre de contraintes

[Texte intégral, deuxième édition](https://www.cs.umd.edu/~gasarch/COURSES/752/S26/slides/AlgorithmsInRealAlgGeom.pdf),
*Algorithms in Real Algebraic Geometry*. Théorème14.16, pp549–550
(PDF553–554), relu ;13.11p514 pour contexte d'échantillonnage.
À dimension et degré fixés, les polynômes éliminants ont degré borné et
coefficients de taille O(tau), indépendamment du nombre s de polynômes
d'entrée. La taille de la FORMULE et le temps de QE dépendent de s.
BX utilise uniquement cette borne de hauteur, sans exécuter QE sur les
O(T^5)contraintes. Les dénominateurs sont éliminés par polynôme, jamais
par un PPCM global sur toutes les orbites. La frontière finie de la
demi-droite de valeurs fournit un polynôme non nul qui annule l'optimum.

## Kannan–Lenstra–Lovasz1988 : reconstruction certifiée

[Texte primaire dans un recueil de cours](https://www.math.cmu.edu/~af1p/Teaching/AdditiveCombinatorics/LLLL.pdf),
*Polynomial Factorization and Nonrandomness of Bits of Algebraic and Some
Transcendental Numbers*, Mathematics of Computation50,235–250.
Pages239–241 lues, notamment algorithme1.16 et théorème1.19.
Une approximation suffisamment précise, avec bornes a priori de degré ET
hauteur, permet de reconstruire le polynôme minimal en temps polynomial.
BX normalise alpha=E/m∈[0,3/4], utilise les bornes prouvées par BPR et
calcule les bits par l'oracle convexe. Une relation entière détectée sur
une approximation sans ces garanties ne suffirait pas. Le choix de la
racine passe ensuite par isolation et séparation algébriques standard.

## Comparaison et limites

L'amélioration propre au labo est la chaîne PB→oracle en huit comptes→
optimisation binaire→hauteur bornée→valeur exacte, supprimant la dépendance
polynomiale en T NUMÉRIQUE de UD. Les quatre outils généraux ne sont pas
nouveaux. Aucun de ces textes ne constitue une attribution vérifiée du
résultat spécifique IG ; leur silence n'établit pas sa nouveauté.

Les antécédents proches de PB en plans optimaux et symétrie, signalés en
boucle29, restent partiellement inaccessibles. Métadonnées ou fragments
indexés ne valent pas lecture intégrale. Aucune priorité n'est conclue.
Les identités d'échange de Claude sont des outils élémentaires conditionnels ;
son rapprochement Monge n'a pas été audité et n'est pas retenu comme résultat.
