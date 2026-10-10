# Audit primaire — populations, réplication et dimension uniforme

10 octobre2026. Recherche bornée, pas de certificat de nouveauté. L'apport
interne candidat est PB (réduction globale à un seul profil équilibré), puis
UD (dimension réelle bornée indépendamment de la mémoire ET de l'horizon).
Le contrat causal, les marges séparées et l'énergie IG doivent faire partie
de toute comparaison ; la convexité, la majorisation et la dualité sont connues.

## Textes lus et usage précis

- Boyd–Vandenberghe, *Convex Optimization*, exemple3.4 p76 et §3.2.5 pp87–88,
  [PDF primaire](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf),
  passages déjà audités en boucle22. Convexité fractionnelle et minimisation
  partielle : outils connus. MB applique une représentation comme supremum
  de fonctions affines aux populations de catégories et à leurs couplages.
- Buliga, *Majorisation with applications to the calculus of variations*,
  §3 pp5–6, théorèmes3.2,3.4,3.5,
  [texte auteur](https://www.imar.ro/~mbuliga/major_stem.pdf), lu en boucle22.
  Les transferts de deux coordonnées sont classiques. Les originaux HLP et
  Rado n'ont pas été lus directement : aucune attribution de contenu détaillé.
- Gatermann–Parrilo, *Symmetry groups, semidefinite programs, and sums of squares*,
  §3 théorème3.3, [texte auteur](https://arxiv.org/html/math/0211450), audité
  en boucle22. Moyennage de groupe connu. UD utilise les deux groupes de modes
  imposés par PB, puis la dualité LP des masses d'orbites.
- Basu–Pollack–Roy, *Algorithms in Real Algebraic Geometry*, deuxième édition,
  [PDF intégral](https://www.cs.umd.edu/~gasarch/COURSES/752/S26/slides/AlgorithmsInRealAlgGeom.pdf),
  théorème14.16 pp549–550 (pagesPDF553–554) et algorithme14.9 p556 lus ici.
  À dimension, blocs et degré fixés, les degrés de sortie sont bornés
  indépendamment du nombre de contraintes ; le coût est polynomial en ce
  nombre, avec contrôle des tailles binaires. UD en déduit, pour sa formule
  existentielle à24variables et degré2, un degré algébrique uniformément borné
  et un algorithme théorique polynomial en la valeur de T et la taille binaire
  des autres paramètres. Cette déduction est notre application ; l'algorithme
  d'élimination est entièrement classique. Aucun moteur QE exécuté.
- Pukelsheim–Rieder1992, *Efficient rounding of approximate designs*, Biometrika
  79(4),763–770, [PDF auteur](https://www.math.uni-augsburg.de/htdocs/emeriti/pukelsheim/1992c.pdf).
  Introduction et §§2–3 pp763–765 lus. Étudie l'arrondi de poids de plans
  approchés et des garanties d'efficacité, en conservant un support donné.
  Le texte n'annonce pas une recherche générale de plan exact global optimal.
  PB exige au contraire une comparaison exacte de tous les profils CP avec
  un profil canonique ; cette différence ne démontre pas une priorité historique.

## Sources proches partiellement accessibles

- Kiefer1959, *Optimum Experimental Designs*,
  [résumé éditeur](https://rss.onlinelibrary.wiley.com/doi/10.1111/j.2517-6161.1959.tb00338.x)
  lu ; PDF non récupéré. Le résumé évoque les plans invariants. Corps non vérifié.
- Kiefer1961, *Optimum Experimental Designs V*, pp381–405,
  [notice Berkeley](https://digicoll.lib.berkeley.edu/record/112899?ln=en).
  Notice et extraits indexés d'introduction/§2.2 p383 seulement. PDF Project
  Euclid retournant une pageHTML, accès nanna en échec de cache, PDF Berkeley403.
  Aucun audit intégral revendiqué ; aucun théorème supposé.
- Kiefer1971, *The Role of Symmetry and Approximation in Exact Design Optimality*,
  pp109–118, [résumé éditeur](https://www.sciencedirect.com/science/chapter/edited-volume/abs/pii/B9780123075505500101).
  Résumé seulement, corps non lu. Proximité potentiellement importante entre
  symétrie, réplication et optimalité exacte : priorité de lecture ultérieure.

Requêtes : optimal design replication symmetrization convex ; integer
majorization replication optimization ; inverse Laplacian majorization
optimization design ; Kiefer1959 invariant designs ; replication invariance
majorization ; The role of symmetry and approximation ; BPR fixed variables
algebraic degree complexity. L'absence de résultat de recherche ne prouve rien.

Conclusion de portée : PB et UD sont des preuves analytiques internes relues,
avec contrôles exacts finis séparés. Les techniques voisines sont attribuées.
Nouveauté historique, importance majeure externe et formalisation compilée
restent non établies ; les sources inaccessibles restent non vérifiées.
