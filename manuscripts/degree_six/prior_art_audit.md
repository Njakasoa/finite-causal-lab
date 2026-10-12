# Audit d’antériorité du premier manuscrit — 12 octobre 2026

**Statut : audit primaire ciblé ; priorité historique non établie.** Quinze textes primaires ont des passages directement ouverts et lus. Cela ne signifie pas que quinze articles ont été lus intégralement. Huit dossiers d’accès incomplet ou de pistes historiques restent distincts. Les résumés ci-dessous sont nos comparaisons, sans reproduction des textes. Les pages PDF sont comptées à partir de 1; les pages imprimées sont précisées lorsqu’elles diffèrent.

## Cible comparée

Tenseurs entiers non négatifs 16³, masse 16q+10, norme multilinéaire ℓ3, q≡7 modulo45. Constante de q³(Mq−λq), où λq conserve les marges entières et autorise les cellules réelles. Profil CP global via PB, énergie de Laplacien avec singularités, degré de la **valeur** exactement six. Conséquences : corps des couplages optimaux, incrément entier fixe, séparation en dénominateur, absence de partie infinie semilinéaire du graphe des optima. Le contrat causal utilise un encodeur et un transducteur communs à toutes préparations et politiques, trois tours, seize états persistants, action avant observation et aucune graine extérieure persistante.

## Textes et passages vérifiés

### 1. [Lu–Man, Connected Hypergraphs with Small Spectral Radius](https://arxiv.org/pdf/1402.5402v3)

Version : arXiv:1402.5402v3, 7 mars 2014; la date automatique du corps ne remplace pas celle de version. Lecture : Lemmes 3–4 et leurs preuves, pages PDF 4–6.

Les pondérations normales relient produits de poids d’incidence et rayon spectral; leur inégalité AM–GM couvre la méthode du calendrier fixé. Notre calendrier est triparti, autorise les arêtes parallèles et utilise ν=ρ/2! à trois tours. Ces ajustements sont redémontrés. Minimiser sur les calendriers entiers et identifier leur écart asymptotique est une autre étape.

Conséquence éditoriale : Méthode spectrale couverte; aucune nouveauté de ce principe revendiquée.

### 2. [Ben-Shimon–Eisner–Hoory, A New Lower Bound on the Spectral Radius of Graphs with Prescribed Average Degree](https://arxiv.org/pdf/2607.17895v1)

Version : arXiv:2607.17895v1, dépôt 20 juillet 2026; page de titre 21 juillet. Lecture : §1.3, théorèmes 1.4–1.6, pages PDF 3–4; preuve du théorème 1.5 et théorème 5.1 avec preuve, page PDF 12.

Minimisation du rayon de matrices symétriques non négatives à sommes de lignes entières; deux degrés consécutifs, réalisation graphique et développement à grand degré. Le raccord matriciel T=2 est déjà reconnu dans literature/round13.md. Le théorème 5.1 compare la relaxation à la moyenne, à l’ordre inverse du degré. Notre cible est un tenseur à trois modes, norme ℓ3, entrées entières avec multiplicité, puis l’écart supplémentaire Mq−λq à l’ordre q^-3.

Conséquence éditoriale : Antécédent couvrant matriciel réexaminé, pas nouvelle découverte bibliographique. Ces passages ne donnent pas le certificat D6.

### 3. [Cao–He–Li–Wang, Extreme ratio between spectral and Frobenius norms of nonnegative tensors](https://arxiv.org/pdf/2206.07879v1)

Version : arXiv:2206.07879v1, 16 juin 2022; page de titre 17 juin. Lecture : Introduction, équations (1)–(2), pages PDF 1–2.

Optimisation de normes sur des tenseurs non négatifs. Les vecteurs de la norme spectrale y sont normalisés en norme euclidienne; l’objectif est un rapport à Frobenius. Ici chaque mode utilise ℓ3, le format reste 16³ et la masse entière varie. Aucune équivalence de ces objectifs n’est supposée.

Conséquence éditoriale : Voisin de vocabulaire, écart de modèle vérifié sur les définitions; résultats ultérieurs non audités intégralement.

### 4. [Sagnol, Computing optimal designs of multiresponse experiments reduces to second-order cone programming](https://arxiv.org/pdf/0912.5467v3)

Version : arXiv:0912.5467v3, 25 novembre 2010; publication JSPI 141(5), 2011, 1684–1708, DOI 10.1016/j.jspi.2010.11.031 confirmé sur la page éditeur. Lecture : §4.2, théorème 4.3 et preuve, pages PDF 15–16.

c-optimalité avec contraintes linéaires sur les poids, critère cᵀM†c et cas singuliers estimables. Avec R une base rationnelle de U, M(B)=RᵀL_BR et c=Rᵀδ, notre énergie à profil fixé est exactement de cette forme. Les égalités de marges se codent par deux inégalités. Ce programme ne sélectionne pas à lui seul le profil entier canonique et ne prouve pas le passage asymptotique depuis les tenseurs entiers.

Conséquence éditoriale : Programme continu couvert; contribution candidate limitée au raccord arithmétique et au certificat de l’instance.

### 5. [Giovagnoli–Pukelsheim–Wynn, Group invariant orderings and experimental designs](https://d-nb.info/1275986579/34)

Version : Copie institutionnelle complète, article 1987, JSPI 17, 159–171; DOI 10.1016/0378-3758(87)90109-1 déjà identifié dans literature/round29.md. Lecture : §§4–5, comparaison des matrices réduites et théorème 5, pages imprimées 166–169 (PDF 8–11); définition de majorisation §2.

Comparaison par groupes, convexité, symétrisation et amélioration de matrices d’information de plans de blocs. PB conserve deux marges de couche par sommet et des charges entières décalées. Le mélange de populations peut être rationnel; la dilation puis le retour exact aux populations initiales exigent une preuve propre. La symétrisation seule ne démontre pas cette étape.

Conséquence éditoriale : Outils de comparaison classiques. Comparaison du théorème PB avec l’ensemble de la littérature historique encore incomplète.

### 6. [Nie–Ranestad–Sturmfels, The Algebraic Degree of Semidefinite Programming](https://arxiv.org/pdf/math/0611562v3)

Version : arXiv:math/0611562v3, 8 septembre 2008. Lecture : Introduction, exemple 1, pages PDF 2–3; rappel du degré dual dans la discussion du théorème 13, page PDF 17.

Section plane du cône PSD 3×3; degré six et coordonnées optimales algébriques pour données rationnelles. Il s’agit déjà d’une réalisation de degré six en optimisation convexe. Le cadre ne fournit pas directement nos populations CP et marges de deux couches. Il faut certifier la valeur E*, pas seulement un paramètre ou un degré générique.

Conséquence éditoriale : Aucune revendication de première apparition du degré six ou de l’irrationalité en optimisation.

### 7. [Nie–Ranestad, Algebraic Degree of Polynomial Optimization](https://arxiv.org/pdf/0802.1233v1)

Version : arXiv:0802.1233v1, 9 février 2008. Lecture : §3.3, équation (3.3), hypothèses de généricité et exemple 3.3, pages PDF 10–11.

Bornes de degré de programmes SOCP et exemple atteignant un degré 48. Un décompte générique de points critiques ne garantit ni l’irréductibilité d’une spécialisation arithmétique, ni la réalité et positivité d’un témoin, ni le degré de sa valeur. D6 vérifie ces obligations séparément.

Conséquence éditoriale : Théorie générique classique; réalisation dans la famille particulière à apprécier séparément.

### 8. [Draisma–Horobeţ–Ottaviani–Sturmfels–Thomas, The Euclidean Distance Degree of an Algebraic Variety](https://arxiv.org/pdf/1309.0049v3)

Version : arXiv:1309.0049v3, 27 novembre 2014. Lecture : Exemple 2.3, page PDF 5; exemple 7.2, page PDF 32; exemple 7.4, page PDF 33.

Le déterminant 2×2 en coordonnées générales définit une quadrique de degré ED six; la métrique de Frobenius distingue un cas spécial. La relation zu=xw du certificat appartient à cette géométrie. Le degré ED compte des points critiques complexes génériques, tandis que D6 doit prouver un optimum réel, des marges rationnelles réalisables et le degré exact de E*. Les passages ne certifient pas ces données spécifiques.

Conséquence éditoriale : Mécanisme géométrique du degré six classique; ne pas le présenter comme une nouvelle géométrie.

### 9. [Ottaviani–Spaenlehauer–Sturmfels, Exact Solutions in Structured Low-Rank Approximation](https://members.loria.fr/PJSpaenlehauer/data/papers/OttSpaStu14.pdf)

Version : Copie auteur de l’article SIAM J. Matrix Anal. Appl. 35 (2014), 1521–1542. Lecture : §2, définition des équations critiques et table 1, pages imprimées 1524–1526 (PDF 4–6).

Pour n=2 et s=0, le degré vaut 2 sous poids unitaires et 6 sous poids génériques. Cette distinction empêche de ramener automatiquement le faisceau physique D6 à la SVD usuelle par la seule relation déterminantale. Le tableau compte les solutions complexes; le certificat de notre énergie garde les obligations de réalité, marges, optimalité et irréductibilité.

Conséquence éditoriale : Antécédent géométrique proche confirmé; données de notre instance non fournies par le tableau.

### 10. [Zheng, Universally optimal designs for two interference models](https://arxiv.org/pdf/1405.6257v2)

Version : arXiv:1405.6257v2, 3 avril 2015; réimpression électronique Ann. Statist. 43(2), 501–518, DOI 10.1214/14-AOS1287. Lecture : §5, discussion suivant le corollaire 1, page 16 de la réimpression (PDF 16).

Le passage relie explicitement proportions optimales irrationnelles et absence de plan exact universellement optimal; il attribue des cas à Kunert–Martin 2000 et Kunert–Mersmann 2011. Notre obstruction rationnelle au problème limite n’est pas un principe nouveau. La séparation en dénominateur et l’absence de rayon optimal dans le graphe entier sont des applications spécifiques de D6. Les textes originaux cités par Zheng n’ont pas été intégralement vérifiés ici.

Conséquence éditoriale : Antécédent conceptuel à citer expressément; aucune revendication de première obstruction par irrationalité.

### 11. [Pukelsheim–Rieder, Efficient Rounding of Approximate Designs](https://www.math.uni-augsburg.de/htdocs/emeriti/pukelsheim/1992c.pdf)

Version : Copie auteur de Biometrika 79(4), 1992, 763–770. Lecture : Introduction et §§2–3, pages imprimées 763–765 (PDF 2–4).

Pertes d’efficacité d’arrondi d’ordres inverse et quadratique sous hypothèse de différentiabilité, avec exemples. Un arrondi dont les proportions varient avec la taille reste possible chez nous. L’obstruction porte sur un incrément entier fixe atteignant la constante optimale de l’écart Mq−λq. Les critères et leur normalisation diffèrent; aucun taux du texte n’est transféré gratuitement.

Conséquence éditoriale : Approximation rationnelle et analyse quadratique déjà connues; ne pas prétendre interdire tout arrondi.

### 12. [Harman–Filová–Rosa, The polytope of optimal approximate designs: extending the selection of informative experiments](https://link.springer.com/article/10.1007/s11222-024-10527-0)

Version : Texte intégral éditeur HTML; publication 1 novembre 2024, Statistics and Computing 34, article 211. Lecture : §2.5; théorème 3 et contexte des représentations du polytope optimal.

Une description rationnelle du polytope optimal donne des sommets rationnels et des plans exacts; le théorème 3 est une représentation convexe par sommets. La rationalité de la description optimale est une hypothèse supplémentaire, non une conséquence des seules données rationnelles du programme initial. Le cadre D/A ne s’identifie pas automatiquement à notre c-optimalité contrainte. D6 n’est donc pas une contradiction à ces énoncés.

Conséquence éditoriale : Correction de portée essentielle: ne pas citer le théorème 3 comme théorème de rationalité sans §2.5.

### 13. [Ginsburg–Spanier, Semigroups, Presburger formulas, and languages](https://msp.org/pjm/1966/16-2/pjm-v16-n2-p09-s.pdf)

Version : Texte éditeur, Pacific J. Math. 16(2), 1966, 285–296. Lecture : §1, définitions des ensembles linéaires et semilinéaires, théorème 1.3 et début de preuve, page PDF 5.

Équivalence effective entre ensembles semilinéaires et ensembles de Presburger dans N^d. La caractérisation logique est entièrement classique. Notre preuve exclut d’abord les rayons du graphe d’optima par D6, puis applique cette équivalence. Elle ne démontre ni indécidabilité ni impossibilité de toute description algorithmique.

Conséquence éditoriale : Théorème classique attribué; seule l’application au graphe précis est candidate.

### 14. [Gale, A theorem on flows in networks](https://msp.org/pjm/1957/7-2/pjm-v7-n2-p04-p.pdf)

Version : Texte éditeur, Pacific J. Math. 7(2), 1957, 1073–1082. Lecture : Remarque d’intégralité p.1078; §3, critère p.1080, algorithme glouton et preuve pp.1081–1082 (PDF 7–11).

Construction entière de matrices binaires à sommes de lignes et colonnes prescrites. Le critère CP utilise le cas où toutes les colonnes ont le même poids j, puis affecte les sommets aux occurrences de leur type. Ce glouton est classique et ne suppose pas l’intégralité d’un polytope de transport multidimensionnel.

Conséquence éditoriale : Réalisation d’une couche par outil classique; raccord aux charges IG redémontré.

### 15. [Courtois–Denuit, S-convex extremal distributions with arbitrary discrete support](https://files.ele-math.com/articles/jmi-02-18.pdf)

Version : Texte éditeur, J. Math. Inequal. 2(2), 2008, 197–214. Lecture : Proposition 3.1 et preuve pour s=2, pp.202–203; proposition 4.2, formule (6) et preuve, p.205 (PDF 6–7 et 9).

À moyenne fixée sur une grille, le minimum pour l’ordre convexe porte sur les deux points consécutifs entourant la moyenne. Appliquer ce principe à j↦t^j donne les masses des deux couches relaxées. Les marges par sommet et le certificat entier asymptotique ne découlent pas du principe seul.

Conséquence éditoriale : Concentration sur couches adjacentes classique; aucun nouveau principe extrémal revendiqué.

## Sources partielles et non vérifiées

Aucun résultat de ces corps inaccessibles ne sert de prémisse. Une attribution rapportée par un article lu reste une attribution indirecte.

- **Kunert–Martin, On the determination of optimal designs for an interference model (2000)** — `FULL_TEXT_UNVERIFIED`. EconStor renvoie une page anti-bot; Project Euclid renvoie une erreur interne. Le résultat original est seulement signalé par Zheng; aucun contenu du corps n’est supposé. Accès essayés : [lien 1](https://www.econstor.eu/bitstream/10419/77265/2/2000-17.pdf), [lien 2](https://projecteuclid.org/journals/annals-of-statistics/volume-28/issue-6/On-the-determination-of-optimal-designs-for-an-interference-model/10.1214/aos/1015957478.pdf).

- **Kunert–Mersmann, Optimal designs for an interference model (2011)** — `PRIMARY_PREVIEW_ONLY`. Notice et aperçu éditeur accessibles, corps intégral non lu. L’aperçu tronque des formules; elles ne sont pas utilisées. Attribution d’irrationalité seulement telle que rapportée par Zheng. Accès essayés : [lien 1](https://www.sciencedirect.com/science/article/abs/pii/S0378375810005203).

- **Li–Zheng–Ai, Identification of universally optimal circular designs for the interference model (2017)** — `FULL_TEXT_UNVERIFIED`. Ouverture renvoyant une page HTML sans corps exploitable; piste de recherche, aucun théorème supposé. Accès essayés : [lien 1](https://projecteuclid.org/journals/annals-of-statistics/volume-45/issue-4/Identification-of-universally-optimal-circular-designs-for-the-interference-model/10.1214/16-AOS1496.pdf).

- **Kiefer, Optimum Experimental Designs V** — `HISTORICAL_ACCESS_GAP_NOT_RECHECKED`. Texte intégral non vérifié dans les audits historiques. Année bibliographique à réconcilier: 1960 dans Pukelsheim–Rieder, 1961 dans des notes du labo. Aucun contenu supposé. Source de la lacune historique : `literature/round29.md`.

- **Kiefer, The Role of Symmetry and Approximation in Exact Design Optimality (1971)** — `HISTORICAL_ACCESS_GAP_NOT_RECHECKED`. Résumé éditeur historique seulement; aucune preuve du corps vérifiée. Source de la lacune historique : `literature/round29.md`.

- **Giovagnoli–Wynn, A majorization theorem for the C-matrices of binary designs (1980)** — `HISTORICAL_ACCESS_GAP_NOT_RECHECKED`. Échec d’accès intégral historique; GPW1987 directement lu ne remplace pas cette vérification. Source de la lacune historique : `literature/round29.md`.

- **Giovagnoli–Wynn, Optimum continuous block designs (1981)** — `HISTORICAL_ACCESS_GAP_NOT_RECHECKED`. Résumé et extraits historiques seulement; ne pas inférer la portée du théorème 7 depuis GPW1987. Source de la lacune historique : `literature/round29.md`.

- **Kiefer, constructions par patchwork (piste 1975)** — `HISTORICAL_ACCESS_GAP_NOT_RECHECKED`. Corps non audité; piste historique prioritaire pour les constructions exactes par phases. Source de la lacune historique : `literature/round29.md`.

## Matrice de revendications

| Cible | Part déjà couverte | Position conservée |
|---|---|---|
| Calendrier fixé et rayon | Lu–Man | Méthode classique, contrat et normalisations explicités. |
| Relaxation et couches | BSH pour T=2; ordre convexe et Gale | Aucun nouveau théorème matriciel ou principe de concentration revendiqué. |
| Identification IG et profil PB | c-optimalité et symétrisation classiques | Différence précise de contraintes; comparaison historique encore incomplète. |
| D6 | Degré SDP/SOCP et géométrie ED six classiques | Certificat d’une spécialisation arithmétique, optimalité complète et degré exact de l’énergie. Priorité non établie. |
| Corps rationnels et incrément fixe | Obstruction par irrationalité déjà connue | Application spécifique; séparation prouvée par hauteur et polynôme entier. |
| Presburger | Équivalence semilinéaire classique | Application au graphe des optima par absence de rayon; aucune indécidabilité. |

L’exemple 7.2 de Draisma et la table 1 d’Ottaviani donnent un recouvrement géométrique plus précis que la simple mention « irrationnels en SDP ». Zheng empêche aussi de présenter l’absence de plan exact rationnel comme un phénomène inédit. Ces deux observations resserrent la formulation du manuscrit. Elles ne remplacent pas la comparaison de la limite entière et de la sélection des profils.

Aucun passage examiné n’a été identifié comme contenant directement l’ensemble de la constante D6 et de son corollaire sur le graphe entier. Ce constat est borné. **Il ne démontre ni priorité historique ni nouveauté établie.**

## Recherche et suite de l’audit

Les lectures sont effectuées sur des copies publiques des auteurs, éditeurs ou dépôts institutionnels. Les résultats de moteur ont servi à trouver ces copies; aucun résumé non primaire ne sert de preuve. La date d’indexation n’est pas une date de publication. Aucun paiement, contact ou transmission de notre manuscrit n’a été effectué.

Requêtes enregistrées de cette passe :

- `Kunert Martin 2000 On the determination optimal designs interference model irrational`
- `Kunert Mersmann 2011 optimal designs interference irrational optimal proportions`
- `"On the determination of optimal designs for an interference model" "pdf" -econstor -econpapers`
- `"The Algebraic Degree of Semidefinite Programming" "379" "405"`
- `"Computing optimal designs of multiresponse experiments" "1684" "1708"`
- `"The Euclidean Distance Degree of an Algebraic Variety" "99" "149"`

Les audits historiques complètent ces requêtes; leur existence n’est pas assimilée à une nouvelle lecture des corps inaccessibles. Avant une soumission : obtenir directement les textes Kunert–Martin et Kiefer, comparer leurs théorèmes de réalisation exacte et de phases, vérifier les versions finales et corrigenda, puis rechercher les reprises et citations des résultats les plus proches. Il faudra conserver toute modification de portée dans une nouvelle version du manuscrit.
