# Boucle quatorze — transferts spectraux et stabilité des couches

10 octobre 2026. Base locale vérifiée : `0c8f22c`. README, STATE et
RESEARCH_QUESTION relus, avec conservation du contrat robuste. Recherche
publique bornée ; aucun contact, publication ou dépôt distant. L'absence
d'un passage couvrant dans ce corpus ne prouve aucune nouveauté.

## 1. Problème précis et critères de comparaison

La cible est le minimum de

    nu(A)=max sum_(e dans {0,1}^4) A_e prod_(i=1..4) x_(i,e_i),
          x_i>=0, x_(i,0)^4+x_(i,1)^4=1,

sur les tenseurs ENTIERS non négatifs de masse n=2q+1. Le domaine
inclut initialement toutes les marges. Il correspond à un hypergraphe
4-parti, 4-uniforme, avec deux sommets par partie et arêtes parallèles
autorisées. Le rayon pertinent est H, avec la normalisation d'adjacence
1/3!, et coïncide avec nu par le pont multipartite ; ce n'est ni un rayon
Z, ni le rayon matriciel d'une 2-section.

L'étape combinatoire « graphe des paires avec deux triples » code les
cellules par leurs modes hauts APRÈS restriction aux couches 2 et 3.
Ce graphe auxiliaire a quatre sommets, mais son rayon matriciel n'est
pas l'objectif. Il faut conserver les quatre contraintes l4 et les
contributions des deux triples. Les théorèmes de graphes ordinaires
ne se transfèrent donc pas par simple identification de ce graphe.

Les questions nouvelles de cette boucle sont : exclusion des marges
entières déséquilibrées, exclusion des couches 0/1/4, minimum entier
et toutes ses égalités dans les deux couches restantes. Le calcul GH
du relaxé est déjà acquis ; son audit n'est pas recommencé ici.

## 2. Stabilité AM–GM : outil directement couvert

J. M. Aldaz, *Self-improvement of the inequality between arithmetic and
geometric means*, Journal of Mathematical Inequalities 3(2), 213–216
(2009). [Préprint primaire arXiv:0807.1788v1](https://arxiv.org/pdf/0807.1788),
juillet 2008. Lus : théorème 0.1, sa preuve pp.1–2 ; remarques de portée p.2.

Le théorème donne, pour des poids positifs de somme un, une minoration
de la différence arithmético-géométrique par la variance des racines
carrées. Pour quatre poids égaux et R_i dans [0,M], cela implique

    avg(R)-prod(R)^(1/4)
      >= (1/16) sum_(i<j)(sqrt(R_i)-sqrt(R_j))²
      >= (1/(64M)) sum_(i<j)(R_i-R_j)².

La première étape et sa preuve par AM–GM sont donc connues. Le passage
à la deuxième borne utilise seulement (sqrt(R_i)+sqrt(R_j))²<=4M.
Le texte ne traite pas de tenseurs d'incidence entiers, de couches de
Hamming ou de marges prescrites. Son application au défaut de tangente
de notre objectif est explicitée séparément, sans revendiquer un nouveau
principe de stabilité.

## 3. Déplacement d'arêtes : direction et hypothèses explicites

Honghai Li, Jia-Yu Shao, Liqun Qi, *The extremal spectral radii of
k-uniform supertrees*, Journal of Combinatorial Optimization 32 (2016),
741–764, publication en ligne en 2015.
[Texte primaire chez l'auteur](https://www.polyu.edu.hk/ama/staff/new/qilq/LiShaoQi-Published.pdf),
[DOI](https://doi.org/10.1007/s10878-015-9896-4).
Lus : normalisation et définition 14 p.750 ; théorème 15 et preuve de
sa partie adjacence p.751 ; définition 22, proposition 23, théorème 24
et preuve p.756 ; théorème 26 et preuve p.757.

Le théorème 15 augmente STRICTEMENT le rayon lorsqu'on déplace des
arêtes vers un sommet dont la coordonnée de Perron est au moins celles
des sommets quittés. L'hypergraphe initial est connexe et le résultat
du déplacement doit être sans arêtes multiples. Le déplacement ne
préserve pas les degrés. Le théorème 24 diminue le rayon par réunion
de deux chemins pendants ; le minimum au chemin du théorème 26 porte
sur les puissances d'arbres ordinaires.

Ces résultats ne fournissent donc pas l'équilibrage entier général de
nos marges, ni l'exclusion des couches pour huit sommets avec multiplicités.
Une inversion du déplacement demanderait de contrôler le Perron du
nouveau tenseur. La direction de l'inégalité ne peut être inversée
en conservant sans preuve le vecteur de l'ancien.

## 4. Échange préservant les degrés : comparaison conditionnelle

Feifei Wang, Haiying Shan, Zhiyi Wang, *On some properties of the
alpha-spectral radius of the k-uniform hypergraph*, Linear Algebra and
its Applications 589 (2020), 62–79.
[Préprint primaire arXiv:1905.07691v1](https://arxiv.org/pdf/1905.07691),
[DOI](https://doi.org/10.1016/j.laa.2019.12.010).
Lus : domaine simple p.3, normalisation et équations pp.4–5 ; définition
4.1, théorème 4.1 et preuve pp.6–7 du préprint.

Le 2-switch conserve les degrés. Sous des ordres opposés des produits
de Perron sur les deux morceaux échangés, le théorème donne une
augmentation du rayon alpha. À alpha=0, il concerne bien le rayon H.
La preuve variationale factorise la différence évaluée en un produit
des deux écarts, avec facteur k(1−alpha). Les nouvelles arêtes doivent
être des k-ensembles absents du graphe simple initial.

Ce théorème conditionnel n'impose pas une minimisation selon la seule
suite des degrés. Le préprint contient après sa formule (4) une
inférence de comparaison composante par composante à partir des rayons,
qui n'est pas utilisée ici ; la comparaison variationale précédente
justifie l'inégalité large. Ni le cas multihypergraphe entier ni une
classification minimale multipartite ne sont déduits de ce passage.

## 5. Ce que l'audit permet d'utiliser dans la preuve locale

La note `../proofs/binary_four_round_independent_notes.md` établit une
exclusion CONDITIONNELLE aux marges équilibrées, pour tout q>=4.
L'évaluation au vecteur diagonal du relaxé donne le coût d'une cellule
extérieure aux couches 2/3 :

    nu(A)-lambda >= z(z-1)²/(1+z⁴).

Un candidat entier contenant h=floor((q−1)/3) exemplaires de chacune
des six paires et deux triples distincts permet de sommer les défauts
de tangente. Le raffinement connu d'Aldaz fournit une forme quadratique
dont la plus petite valeur propre est au moins 64. Les comptes locaux
et le gradient d'arrondi donnent

    nu(B)-lambda < [10201/25600](z-1)²
                 < (2/5)(z-1)²
                 < z(z-1)²/(1+z⁴).

Cette comparaison est analytique sur tout le cube, bord compris. Les
petits q et les marges déséquilibrées restent des étapes distinctes.
Le candidat à six paires n'est pas annoncé optimal : il sert à dominer
les concurrents extérieurs. L'inégalité AM–GM est attribuée ; le calcul
des incidences et des constantes est donné intégralement dans la note.

La construction centrale `../proofs/binary_four_round_construction.md`
a aussi été relue intégralement sans erreur identifiée. Vérifiés :
paramétrisations des deux formes de triples, quotient par l'involution,
indépendance de la répartition u/v, racine scalaire unique, stationnarité,
exclusion stricte des triples égaux et compte des orbites. Cette revue
ne transforme pas son domaine conditionnel en théorème global.

## 6. Recherche bornée, accès et limite de conclusion

Requêtes utilisées : « minimum spectral radius degree sequence graph »,
« hypergraphs edge-moving spectral radius », « hypergraphs degree sequence
switching spectral radius », « minimum spectral radius multipartite
hypergraph degrees », « minimum spectral radius multihypergraphs »,
« tensor 2x2x2x2 minimum spectral », et les titres/noms des trois sources.

Le texte de Chang Liu et Jianping Li,
[*On the alpha-spectral radius of the k-uniform supertrees*](https://arxiv.org/pdf/2206.03114),
a servi au repérage : définition 2.3 et lemme 2.6 pp.4–5, énoncé du
théorème 4.8 p.13 et références. Son théorème porte sur un maximum parmi
les superarbres à degrés fixés. Sa référence [17] a conduit au texte
primaire de Wang–Shan–Wang, audité ci-dessus. La preuve générale de
classification de Liu–Li n'est pas présentée comme intégralement auditée.

Le lien PDF éditeur d'Aldaz a retourné une erreur ; son préprint est
accessible et a été lu. Le DOI de Wang–Shan–Wang a également retourné
une erreur ; le contenu audité est explicitement celui du préprint.
Le texte intégral de
[*Perturbations on bidegreed graphs minimizing the spectral radius*](https://www.sciencedirect.com/science/article/abs/pii/S1571065313000085)
(2013) n'a pas été obtenu : son résumé ne vaut pas vérification d'un
théorème. Aucun contenu inaccessible n'est supposé.

Dans les passages primaires lus, les outils de stabilité et de transferts
sont connus. Aucun passage couvrant exactement le minimum entier de
format 2×2×2×2 à masse impaire, son exclusion globale des marges/couches
et toutes ses égalités n'a été identifié. Ce constat borné ne démontre
ni absence d'antécédent, ni priorité, ni importance scientifique majeure.
