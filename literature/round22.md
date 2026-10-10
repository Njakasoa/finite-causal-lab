# Audit primaire ciblé — boucle22, 10 octobre2026

Cet audit attribue les outils BR/FA et repère deux voisinages précis. Il ne
certifie ni nouveauté historique ni importance majeure du résultat causal.
Les différences de contrats ci-dessous sont notre analyse des textes lus.

- Boyd–Vandenberghe, *Convex Optimization* (2004), exemple3.4 p76 et
  §3.2.5 pp87–88 : convexité de la fonction matricielle fractionnaire et
  conservation par minimisation partielle. Ce sont les outils connus de BR.
  La version singulière utilisée ici est prouvée par le supremum quadratique.
  [Livre des auteurs](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf).
- Buliga, *Four applications of majorization to convexity in the calculus of
  variations*, §3 pp5–6, théorèmes3.2,3.4,3.5 : enveloppes de permutations,
  convexité symétrique et transferts à deux coordonnées. Article primaire
  lu pour cette exposition ; les originaux HLP/Rado ne sont pas directement
  audités. L’équilibrage BR applique ces outils à une fibre entière de CP.
  [Texte de l’auteur](https://www.imar.ro/~mbuliga/major_stem.pdf).
- Basu–Pollack–Roy, *Algorithms in Real Algebraic Geometry*, 2eédition,
  théorème14.16 pp549–550, PDF553–554 : élimination réelle quantitative,
  degrés de sortie et tailles binaires. Avec un bloc d’au plus4^T variables
  et une variable libre, ce résultat justifie FA.5. Le minimum fini des
  profils ne multiplie pas le degré, car il sélectionne une valeur.
  [Livre, copie universitaire](https://www.cs.umd.edu/~gasarch/COURSES/752/S26/slides/AlgorithmsInRealAlgGeom.pdf).
  L’adresse Rennes `https://perso.univ-rennes1.fr/marie-francoise.roy/bpr-ed2-posted2.pdf`
  a retourné404 ; aucun contenu n’en a été supposé. La copie UMD est lue.
- Gatermann–Parrilo, *Symmetry groups, semidefinite programs, and sums of
  squares*, prépublication2002, publication2004 : §3, théorème3.3 et preuve
  par moyenne de groupe lus. L’égalité avec le programme restreint invariant
  est classique ; FA ne revendique pas cette technique. Son étape spécifique
  est BR+CP, donnant au plus quatre catégories par mode et une liste entière
  de taille polynomiale en m à horizon fixé. L’article traite des SDP
  invariants généraux ; les passages audités n’énoncent pas la limite IG.
  [Texte primaire](https://arxiv.org/html/math/0211450).
- Riener, *On the degree and half degree principle for symmetric polynomials*,
  version2 (2011), pp1–2 théorèmes1.1,1.3 et §4 : réduction des problèmes
  polynomiaux symétriques à des points avec peu de valeurs distinctes,
  attribuée à Timofte. Le rapprochement avec les quatre catégories de FA
  est réel, mais BR utilise convexité et intégralité, sans invoquer ce
  principe polynomial. Les passages lus ne suffisent pas à exclure une
  reformulation antérieure de notre conclusion par ces méthodes.
  [Texte primaire](https://arxiv.org/pdf/1001.4464).

Le statut prudent reste : preuve analytique de FA relue, application spécifique
à IG, priorité ouverte. Les certificats rationnels contrôlent des compressions
finies ; aucun moteur d’élimination réelle n’a été exécuté. MF fournit un
critère conditionnel de rationalité et un profil exact, pas la rationalité
générale. Les articles originaux de Timofte et les extensions multisymétriques
restent à auditer précisément avant toute annonce de nouveauté.
