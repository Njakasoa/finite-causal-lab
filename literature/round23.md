# Audit ciblé de rationalité et de réduction de dimension — 10 octobre2026

Périmètre : FA (degré uniforme), TR (profils à deux tours), MP (supports
optimaux). Les liens ci-dessous sont des textes primaires effectivement lus.
La colonne «différence» est notre comparaison, pas une affirmation des auteurs.

| Source et localisation lues | Résultat utilisable | Comparaison avec la cible |
|---|---|---|
| Görlach–Riener–Weißer, *Deciding positivity of multisymmetric polynomials*, arXiv v3 du4octobre2015, publication JSC74 (2016), pp603–616 ; définition9, propositions11/13, théorème14 et §4 | Minimum sur sphères atteint parmi des configurations avec un nombre borné de lignes distinctes ; enumeration polynomiale en n quand cette borne est fixe. | Couvre la méthode de réduction dimensionnelle par symétrie et son principe de complexité. Ne fournit pas directement CP, les quatre catégories de BR, ni l’énergie inverse singulière IG. La nouveauté du schéma général de FA serait une revendication excessive. |
| Bemporad–Morari–Dua–Pistikopoulos, *The explicit linear quadratic regulator for constrained systems*, Automatica38 (2002),3–20 ; théorème4 p9 (page PDF7, indexée à partir de0). | Optimiseur d’un QP strictement convexe paramétrique affine par morceaux ; fonction valeur quadratique par morceaux. | Couvre l’outil final de TR.3. La réduction exacte du polytope causal au QP ordonné de TR.1–2 reste l’application à comparer. Aucun gain de nouveauté dû à la seule structure par morceaux. |
| Puccetti–Wang, *Extremal dependence concepts*, §3.1 théorème3.1, pp10–11 de la version auteur | Le couplage antitrié minimise les espérances supermodulaires à deux marges ; le carré de la somme en est un cas. | Couvre le réarrangement de TR.2. Le passage à un seul cône utilise en plus l’invariance de l’énergie et les contraintes CP. La propriété de dépendance négative elle-même est classique. |

Textes : [Görlach et al.](https://arxiv.org/pdf/1409.2707),
[Bemporad et al.](https://cse.lab.imtlucca.it/~bemporad/publications/papers/automatica-mpqp.pdf),
[Puccetti–Wang](https://www.math.uwaterloo.ca/~wang/papers/2015Puccetti-Wang-STS.pdf).

Le [corrigendum2003 de Bemporad et al.](https://cse.lab.imtlucca.it/~bemporad/publications/papers/automatica-mpqp-corrige.pdf)
a été lu intégralement (deux pages). Il corrige un calcul de matrice terminale
et l’exemple7.1, avec partitions correspondantes ; il ne remplace pas le
théorème4. TR donne sa propre preuve par contraintes actives rationnelles.

[Nie–Ranestad, *Algebraic degree of polynomial optimization*](https://mathweb.ucsd.edu/~njw/PUBLICPAPERS/polyoptdeg_siopt5.pdf),
introduction et théorème2.2, pp1–2 et6 : formule de degré sous hypothèses de
généricité ; majoration dans le cas non générique lorsque les équations KKT
restent de dimension zéro. Cela confirme l’antériorité du thème «degré
algébrique d’optimisation». Cette formule ne s’applique pas gratuitement
aux singularités et faces positives dimensionnelles de IG ; FA emploie
l’élimination réelle et non une hypothèse de généricité implicite.

Deux accès ont échoué pendant cette boucle :
`https://www.gpeyre.com/ot4ml/latex/OT4ML.pdf` et
`https://math.univ-lyon1.fr/~santambrogio/OTAM-cvgmt.pdf` (erreur interne de
lecture). Aucun passage de ces documents n’est utilisé comme preuve vérifiée.
Les originaux historiques du réarrangement et l’ensemble des travaux sur
QP paramétriques ne sont pas prétendus audités exhaustivement.

Conclusion de l’audit : les outils centraux de FA/TR sont antérieurs. Les
applications au contrat IG sont prouvées dans le dépôt sous leurs lemmes,
mais l’antériorité de leur combinaison précise reste ouverte. Aucun exemple
irrationnel n’est déduit d’une formule générique, d’une quadratique irréductible
isolée ou d’un échec de reconstruction. Pas de percée majeure déclarée.


## Complément : supports optimaux rationnels et approximation quadratique

**Harman–Filová–Rosa, 2024**, *The polytope of optimal approximate designs:
extending the selection of informative experiments*, Statistics and Computing34,211,
[texte primaire](https://link.springer.com/article/10.1007/s11222-024-10527-0).
Lecture des sections2.1–2.3, lemme1, et2.5. Le support optimal maximal et
la description des poids optimaux par un polytope sont déjà explicites.
La section2.5 exige la rationalité de la matrice d’information optimale
et des matrices élémentaires ; elle en déduit la rationalité des sommets
et des calculs exacts. Elle ne déduit pas cette hypothèse de la seule
rationalité des données initiales. Les critères traités imposent ici une
matrice d’information optimale unique ; AO travaille avec une énergie
inverse dirigée et des marges supplémentaires. Notre inférence : la
reconstruction par polytope rationnel et le support maximal sont des outils
antérieurs ; ce passage ne fournit pas le critère de factorisation des
quadratiques de stationnarité utilisé pour obtenir la rationalité en amont.
Aucune priorité n’en résulte.

**Filová–Harman**, *Ascent with Quadratic Assistance for the Construction
of Exact Experimental Designs*, [prépublication primaire](https://arxiv.org/pdf/1801.09124).
Lecture des sections3 (équation3, pp.4–5),5.4–5.5 (p.8). L’approximation
quadratique du critère autour d’une matrice optimale mène à un programme
quadratique entier ; cette méthode et son extension conique sont antérieures.
La section5.5 indique les limites des garanties générales et de convergence
du schéma itératif. Le passage lu ne donne pas la limite IG avec récupération
singulière et profils CP ; il interdit néanmoins de présenter l’idée
«développement quadratique puis optimisation entière» comme nouvelle.
L’article Harman–Filová2014 cité comme prédécesseur n’a pas été audité
intégralement dans cette boucle ; sa couverture précise reste à vérifier.


Complément au même texte Puccetti–Wang : version auteur corrigée jusqu’en
mai2026, définition3.8 et preuve du théorème3.7, pp19–20. Tout minimiseur
du carré de la somme à marges fixées y est montré Σ-contre-monotone. SW
réutilise l’échange après avoir vérifié la conservation des couches. La
proposition3.6(a), p18, couvre aussi le mélange complet d’une loi uniforme
sur d points ; le couplage cyclique à trois points de MS en est un cas.
Ces outils ne sont pas nouveaux. Leur application au dual IG reste distincte
d’une priorité établie.
