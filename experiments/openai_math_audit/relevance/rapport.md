# Audit de pertinence mathématique — OpenAI Math

**Périmètre.** Instantané local du dépôt `openai/math`, commit `fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb`. J’ai cribé `CONTENTS.md`, `overview.tex` et les titres/sections repérés autour des marges, polytopes, énergie quadratique, degré algébrique et positivité, puis lu les énoncés et les arguments centraux des trois manuscrits ci-dessous. Je ne trouve dans cet instantané aucun résultat portant directement sur la constante limite IG du labo, le même transducteur pour toutes les préparations, ou le degré des optimiseurs de l’énergie de couplage. C’est une conclusion circonscrite à ce dépôt et à cet instantané, pas une affirmation de nouveauté dans toute la littérature.

Le problème du labo, d’après `RESEARCH_QUESTION.md`, réduit les constantes IG à une optimisation énergétique sur des couplages sous protocole et quantificateurs fixés ; les travaux locaux donnent une borne générale de degré 32, un témoin de degré 6 et la conjecture ouverte que l’optimum est atteint sur $H_0:y=0$ ou $H_1:Y=0$. La cible 196− est la non-existence d’un point admissible satisfaisant simultanément $G=0$ et $N_\theta\ge0$.

## Trois rapprochements effectivement lus

### 1. Entropie et dimension des faces du polytope d’appariement parfait

**Référence.** OpenAI, *Entropy and Face Dimension of the Perfect-Matching Polytope* (23 septembre 2026), dépôt à `fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb`, PDF `preprints/Entropy-and-Face-Dimension-of-the-Perfect-Matching-Polytope-September-23-2026/main.pdf`. Énoncé principal, « Pointwise entropy bounds », `build/sections/01-introduction.tex:19–54`, théorème lignes 33–40. Géométrie de la face minimale : `build/sections/02-polytope.tex:166–221`; borne de codimension : proposition lignes 246–313. Loi exponentielle sur la face : `build/sections/03-entropy.tex:63–111`; obstruction par seconde variation, covariance et trace : lignes 118–197; déduction du théorème : lignes 199–225.

**Hypothèses et résultat.** Pour un multigraphe sans boucle à $2m$ sommets admettant un appariement parfait, $x$ appartient au polytope des moyennes d’arêtes d’appariements parfaits. L’entropie maximale $H(x)$, parmi les lois sur les appariements ayant moyenne $x$, vérifie $F(x)-(2-2/m)B(x) ≤ H(x) ≤ F(x)$, y compris au bord. L’argument pertinent combine la géométrie de la face minimale, un rang/codimension, puis une variation de la famille exponentielle et une identité de trace de covariance.

**Statut de preuve.** Le manuscrit expose des preuves analytiques et traite explicitement les faces de bord ; je les ai suivies dans les sections citées, sans audit ligne par ligne de toutes les preuves longues ni compilation Lean. `lean/docs/113.md` annonce une formalisation de la borne d’entropie, mais précise que la borne globale de dimension des faces n’est pas dans l’énoncé formalisé sélectionné. Cette notice est une déclaration de portée du dépôt, pas une compilation que j’ai exécutée.

**Lien avec le labo.** C’est le rapprochement mathématique le plus proche pour le traitement exact des faces actives, des contraintes de marges et de la dégénérescence au bord. Mais les variables sont des marginales d’arêtes d’appariements, et l’objectif est une entropie maximale sur des lois discrètes ; ce n’est ni le polytope de transport des couplages du labo ni son énergie quadratique. Aucun résultat sur IG, transducteurs communs ou degré des optimiseurs n’en découle directement.

**Action utile.** Réutiliser comme modèle de preuve pour stratifier le domaine selon ses contraintes actives et contrôler un rang tangent à chaque face ; il faudrait établir séparément la géométrie et l’inégalité de trace propres aux couplages du labo.

### 2. Contraction de Hellinger avec biais de sortie booléen arbitraire

**Référence.** OpenAI, *Hellinger contraction with arbitrary Boolean output bias* (24 septembre 2026), même commit. PDF `preprints/Hellinger-contraction-with-arbitrary-Boolean-output-bias-September-24-2026/main.pdf`. Énoncé, pour $f:{−1,1}^n → {−1,1}$ sous bruit produit uniforme : `build/main.tex:46–71`, théorème lignes 54–61. Architecture analytique annoncée : lignes 126–171. Profils et signes polynomiaux requis : `build/sections/scalar.tex:505–580`; domaine, transformations de Bernstein et couverture des boîtes : lignes 650–732; arithmétique entière exacte : lignes 736–806. Le README de vérification (`verification/README.md:1–40`) précise les prérequis et que les contrôles finis doivent être reliés au théorème par l’argument analytique du manuscrit.

**Hypothèses et résultat.** Le manuscrit affirme l’inégalité de Hellinger pour toute dimension, toute fonction booléenne et tout paramètre de corrélation ρ dans $[-1,1]$, sous mesure uniforme du cube. La preuve est analytique par régimes, avec un nombre fini d’inégalités scalaires polynomiales. Pour ces dernières, les auteurs décrivent des substitutions rationnelles, des coefficients de Bernstein, une subdivision de De Casteljau et des contrôles par entiers exacts.

**Statut de preuve.** Le texte affirme que ces vérifications arithmétiques finies certifient les inégalités scalaires et donne les recettes nécessaires. J’ai lu ces arguments et la documentation, mais je n’ai exécuté ni `verify_all.py` ni compilateur ; je ne certifie donc pas la reproductibilité effective de la suite. La notice `lean/docs/119.md` porte sur un manuscrit distinct, *Sharp binary-information contraction on the discrete cube* : elle ne formalise pas, à elle seule, le théorème de Hellinger ci-dessus.

**Lien avec 196−.** C’est le meilleur exemple de technique pour une positivité polynomiale exacte sur un domaine compact découpé : décrire précisément le domaine, transformer rationnellement, borner par Bernstein, subdiviser jusqu’à obtenir des signes stricts et traiter les frontières. Le problème traité n’a cependant ni contraintes de masses de couplage ni certificat par multiplicateurs. Bernstein et l’arithmétique rationnelle sont des outils classiques, déjà employés localement ; ce manuscrit ne constitue ni antériorité du résultat IG ni nouveauté de méthode pour le labo.

**Action utile.** Pour une prochaine tentative 196−, produire un certificat strict par simplexe avec transformations exactes et couverture explicite des faces. Il faut vérifier tous les morceaux du domaine ; une grille ou un solveur flottant ne suffit pas.

### 3. Échantillonnage uniforme exact de tables de contingence à marges arbitraires

**Référence.** OpenAI, *Exact Uniform Sampling of Contingency Tables with Arbitrary Margins* (24 septembre 2026), même commit. PDF `preprints/Exact-Uniform-Sampling-of-Contingency-Tables-with-Arbitrary-Margins-September-24-2026/main.pdf`. Définition des tables entières à marges prescrites et théorème d’échantillonnage : `build/sections/introduction.tex:3–32`. États, masses et énergie de graphe : `build/sections/model-and-graph.tex:47–75, 108–115`. Lemme de transport conditionnel et preuve par flux, sommation par parties et Cauchy–Schwarz : `build/sections/transport.tex:59–85`. Théorème de Poincaré du graphe et preuve : lignes 273–338.

**Hypothèses et résultat.** Les entrées sont des vecteurs entiers non négatifs de sommes communes ; l’objet est l’ensemble fini des matrices entières non négatives ayant ces marges. Le résultat principal construit un échantillonneur uniforme exact (et un échantillonneur borné approximatif). L’analyse utilise un graphe d’états pondéré, une énergie de Dirichlet quadratique et une inégalité de Poincaré.

**Statut de preuve.** Le manuscrit donne un argument algorithmique explicite. `lean/docs/115.md` déclare une formalisation du sampler, sans que je l’aie compilée ici. La lecture des arguments cités ne remplace pas un audit complet du sampler ou de sa formalisation.

**Lien avec le labo.** Le lien exact est l’existence d’une énergie quadratique sur un graphe et de marges fixes. L’obstacle est structurel : l’espace est un ensemble discret de tables entières, l’énergie contrôle une variance par conductances, et le théorème porte sur échantillonnage ; il n’optimise pas une distribution/couplage réel sous le contrat commun encodeur-transducteur du labo. C’est une analogie de technique, pas une antériorité du résultat étudié.

**Action utile.** À consulter seulement si une future réduction du labo devient discrète ou demande un argument de gap spectral. Pas d’importation directe dans la preuve actuelle.

## Piste ciblée pour 196− et essais déjà négatifs

Une piste classique de type Farkas/Lagrange, proposée par cet audit — **pas un résultat importé d’un manuscrit du dépôt, ni une percée** — consiste à exploiter les slacks exacts de masse $g_i\ge0$. Si $c\le0$, alors sur un point cible où $G=0$ et $N_\theta\ge0$, on a $G+cN_\theta\le0$. Pour des égalités de masse $h_j=0$, une forme candidate est

\[
P=G+cN_\theta-\sum_i\lambda_i g_i+\sum_j\mu_jh_j,
\qquad \lambda_i\ge0,
\]

avec μ_j libres. Tout point cible vérifie alors $P\le0$. Un certificat rationnel montrant strictement $P>0$ sur chacun des simplexes fermés du domaine exclurait ces points. Il faudrait vérifier aussi la validité des slacks projetés, les signes des multiplicateurs, les faces et la couverture exacte. C’est une formulation de travail à tester, pas un certificat acquis ; autoriser des multiplicateurs polynomiaux non négatifs demanderait également d’en certifier la positivité.

Les diagnostics locaux de `experiments/round64_double/` ne ferment pas cette piste : le multiplicateur constant `c` ne réussit que sur 26 des 32 simplexes, avec 6 échecs ; le choix affine déjà essayé, $c(a)=-2(2a-1)$, donne des coefficients de Bernstein négatifs sur les 32 simplexes. La subdivision enregistrée compte 24 feuilles certifiées localement et 8 non résolues, et son statut demande encore l’audit des frontières et de la couverture. Ces statuts restent diagnostiques, pas des preuves globales. Voir les scripts et JSON identifiés dans `provenance.json`.

## Conclusion de pertinence

Dans les trois textes lus, aucun ne donne le certificat de positivité avec multiplicateurs de masse qui manque à 196−, et aucun ne prouve le résultat IG ou la conjecture $H_0/H_1$. Les meilleures pistes réellement transférables sont (i) la géométrie des faces/rangs du manuscrit sur les appariements et (ii) le protocole de certificat Bernstein exact du manuscrit de Hellinger. Le troisième texte apporte surtout un parallèle d’énergie de graphe à marges entières, avec un objet et des quantificateurs différents. Il n’y a donc pas d’antériorité directe identifiée dans cet instantané ; l’incertitude sur la littérature extérieure reste entière.
