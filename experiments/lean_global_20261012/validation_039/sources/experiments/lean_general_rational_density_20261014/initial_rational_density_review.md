# Contre-revue initiale : densité rationnelle et domination IG

Le baseline du nouveau lot correspond bien à l’empreinte annoncée `48dbe530a3142e85a3e8cd0974804ae6a602d8c23afd5ddccfd880e1ebe3ebbf` et référence G038 accepté. Cette note est une revue analytique des interfaces et preuves déjà compilées ; je n’ai lancé ni compilation ni vérificateur et je n’affirme aucune clôture nouvelle.

## Fibre exacte et candidat canonique

Pour un format fixé avec \(m,T\ge2\) et \(0<r<m\), une orientation `high` ayant exactement \(r\) labels hauts par mode, posons
\[
k=\left\lfloor\frac{Tr}{m}\right\rfloor,\qquad h=Tr-km,\qquad
L_j=\{e:\operatorname{rowHighCount}(\operatorname{high},e)=j\},\qquad N_j=|L_j|.
\]
La définition compilée `ghIGLimitFeasible` dans `GeneralTensorMinimizerExtractionData.lean` impose exactement \(B_e\ge0\), \(\sum_e B_e=m\), toutes les marges \(\sum_{e:e_t=i}B_e=1\), \(B_e=0\) hors de \(L_k\cup L_{k+1}\), et, pour chaque \((t,i)\), la marge de la couche inférieure égale à `igLowerDegreeSlope`. Les quatre pentes sont rationnelles :

\[
\ell_{0}=\frac{(T-k)(m-h)}{T(m-r)},\qquad
u_{0}=\frac{k(m-h)}{Tr},\qquad
\ell_{1}=\frac{(T-k-1)h}{T(m-r)},\qquad
u_{1}=\frac{(k+1)h}{Tr}.
\]

Leurs dénominateurs sont non nuls sous \(T\ge2\) et \(0<r<m\). Les contraintes de support sont des égalités à zéro; toutes les autres contraintes sont des équations affines à coefficients et seconds membres rationnels. La densité doit donc rester dans cette fibre exacte, orientation fixée, sans approcher les marges ou les degrés.

La référence compilée `igCanonicalReference` est constante sur les deux couches : \((m-h)/N_k\) sur \(L_k\), \(h/N_{k+1}\) sur \(L_{k+1}\), et zéro ailleurs. `ig_canonical_reference_data` établit sa faisabilité et `ig_canonical_increment_cast` la représente comme un multiple entier positif; cela donne un témoin rationnel. Les cardinaux \(N_k,N_{k+1}\) sont strictement positifs dans le domaine des paramètres. La covariance G038 par permutations indépendantes transporte ce candidat à chaque orientation, sans hypothèse de symétrie sur le tenseur cible.

**La stricte positivité de la référence est relative au support effectif.** Si \(h>0\), elle est strictement positive sur \(L_k\cup L_{k+1}\); si \(h=0\), elle est nulle sur \(L_{k+1}\). La preuve compilée de densité traite directement le support effectif du tenseur cible et conserve chaque zéro; elle ne suppose pas que la référence soit strictement positive sur les deux couches.

Le cas \(T=2,m=2r\) est précisément \(h=0,k=1\). La fibre effective porte sur les cellules croisées à une haute coordonnée; leur nombre est \(N_1=2r^2\), donc la référence vaut \(1/r\) sur chacune (et \(1/2\) pour \(m=4,r=2\)). Ce cas ne permet pas de supposer une forme quadratique coercive sur tout le sous-espace centré : son graphe a deux composantes. Le théorème matriciel compilé `finite_gh_matrix_integer_minimum_eq` ferme l’écart entier dans ce format exceptionnel, mais ne rend pas finie l’énergie de chaque couple faisable \((B,\delta)\). Le contre-exemple G038 exhibe une graine GH structurée et un couplage faisable d’énergie infinie. Cela ne contredit pas le minimum entier nul : la graine n’est pas postulée minimisante.

## Ce que G038 donne déjà sur l’énergie

Les lemmes G038 ferment trois étapes réelles, qu’il faut éviter de redémontrer ou de surinterpréter : `gh_ig_limit_feasible_mix` conserve exactement la fibre par mélange ; `ig_energy_mix_bound` donne, si \(\Phi(B,\delta)\le L<\infty\), en posant \(B_\eta=(1-\eta)B+\eta B_0\),
\[
\Phi(B_\eta,\delta)\le \frac{L}{1-\eta},\quad 0\le\eta<1,
\]
car \(Q_{B_\eta}=(1-\eta)Q_B+\eta Q_{B_0}\ge(1-\eta)Q_B\). Il suffit ici que \(B_0\ge0\) pour la borne ; sa faisabilité dans la même fibre est utilisée par `gh_ig_feasible_regularization`. Enfin `ig_energy_mix_tendsto` prouve la convergence EReal sous \(\eta\to0\), y compris vers \(+\infty\). Cela ne prouve ni rationalité ni que chaque mélange ait une énergie finie. Cette régularisation reste disponible, mais n’est pas nécessaire pour densifier une cible arbitraire ni, si son énergie est finie, pour contrôler l’énergie de ses approximants rationnels.

### Densité exacte compilée

`GeneralRationalAffineDensity.lean` construit des applications ℚ-linéaires de ℝ vers ℚ dont les valeurs réelles convergent point par point vers l’identité, puis les normalise pour fixer exactement 1 et donc tous les rationnels. Ce ne sont pas des applications ℝ-linéaires et aucune positivité simultanée sur ℝ n’est affirmée. Pour chaque système fini de coordonnées et toute famille, même non finie, d’équations affines à coefficients et seconds membres rationnels, l’application conserve exactement les équations. La convergence sur l’ensemble fini des cellules fournit un seuil commun qui préserve les coordonnées strictement positives; les coordonnées nulles restent exactement nulles. Il n’est supposé ni que la fibre possède déjà un point rationnel, ni qu’on fournisse une base rationnelle du noyau.

`GeneralTensorIGRationalDensity.lean` applique ce résultat directement à `ghIGLimitFeasible`, avec orientation haute fixée mais indépendante entre modes. Les équations de masse, de toutes les marges et de toutes les pentes de degré inférieur ont des données rationnelles exactes; les zéros hors des couches autorisées sont préservés par conservation exacte du support nul. Le théorème produit donc, pour toute cible faisable, une suite rationnelle dans la même fibre à chaque indice, avec exactement le même support nul et convergence cellule par cellule. Son corollaire donne une approximation arbitrairement précise. Cela couvre aussi les fibres de bord, les couches forcées nulles et les graphes déconnectés.

### Transfert d’énergie de la suite rationnelle

La composition est maintenant explicitement formalisée dans `GeneralTensorIGRationalEnergy.lean`. Le théorème `gh_ig_rational_energy_density_sequence` prend toute cible faisable \(B\), tout profil \(\delta\) et tout coefficient \(c\), puis construit une suite rationnelle dans la même fibre, de support nul exactement identique, convergeant cellule par cellule et en énergie EReal. Le cas \(+\infty\) est inclus; l’énergie \(-\infty\) est exclue par le test nul. Cette preuve n’exige ni référence strictement positive, ni connexité, ni finitude universelle de l’énergie. Je n’ai pas recompilé ce nouveau module dans cette revue.

Voici le contrôle direct qui explique le transfert pour une cible faisable \(B\) d’énergie finie et sa suite \(R_n\). Comme `Cell m T` est fini et que les zéros sont conservés exactement, sur l’ensemble fini \(S=\{e:B_e>0\}\) on a \(R_n(e)/B_e\to1\) et ces rapports sont strictement positifs. Posons
\[
\varepsilon_n=\max\left(0,1-\min_{e\in S}\frac{R_n(e)}{B_e}\right).
\]
Dans le domaine usuel \(m\ge2\), \(S\ne\varnothing\) puisque la masse vaut \(m\). Alors \(\varepsilon_n\to0\), \(0\le\varepsilon_n<1\), et

\[
R_n(e)\ge(1-\varepsilon_n)B(e)\quad\text{pour toute cellule }e.
\]

Pour \(B_e=0\), les deux membres sont nuls; sur \(S\), l’inégalité vient du minimum des rapports. La forme de graphe est une somme de coûts non négatifs multipliés par les cellules, donc \(Q_{R_n}(x)\ge(1-\varepsilon_n)Q_B(x)\) pour tout potentiel réel \(x\). Le lemme G038 `ig_energy_quadratic_domination_bound`, avec \(a=1-\varepsilon_n>0\), donne alors \(\Phi(R_n,\delta,c)\le\Phi(B,\delta,c)/(1-\varepsilon_n)\). Cela ne suppose aucune positivité sur toutes les données réelles.

Pour chaque potentiel centré fixé, l’objectif est continu en les cellules du tenseur. Le supremum de ces objectifs est semi-continu inférieur; combiné à la borne précédente, il donne la convergence EReal. Le nouveau théorème Lean formalise cette conclusion, y compris lorsque l’énergie cible vaut \(+\infty\). Le contre-exemple G038 demeure essentiel : il interdit d’en déduire une finitude universelle pour les couples faisables.

### Candidat énergétique de classe et graine effective

Dans G037, le minimum variationnel est pris sur les profils du domaine fini \(\texttt{ghClassSeedProfile}\) et les tenseurs de leur fibre IG exacte. Ce prédicat exige que \(\delta\) appartienne à la famille de profils fixée et qu’il existe une vraie graine entière \(A_0\), avec \(q_0\ge2mT\), dans la classe \(q_0\bmod P=s\), satisfaisant domaine, marges, support et profil GH. Cette graine est un témoin **effectif** que le profil apparaît dans la classe. La définition ne demande pas \(A_0\) minimise la norme pour \(q_0\), et aucune étape de récupération ne doit lui attribuer cette propriété. Le candidat \((\texttt{high},\delta,B_*)\) minimise l’énergie variationnelle sur ces profils effectivement ensemencés et leurs couplages faisables; la graine sert à établir l’existence de la classe et à lancer la récupération.

## Obligations encore ouvertes

La densité rationnelle exacte et la convergence EReal des énergies sur chaque fibre `ghIGLimitFeasible` sont maintenant formalisées dans les nouveaux modules; je n’ai pas relancé leur compilation. Elles ne doivent plus figurer parmi les ouvertures mathématiques. Les étapes suivantes demeurent distinctes :

- raccorder le candidat énergétique minimal \((\texttt{high},\delta,B_*)\), muni d’une graine effective non postulée minimisante, au profil admissible et au vrai limsup entier de chaque classe, avec les quantificateurs et orientations de G037/G038 ;
- obtenir le majorant de la vraie norme pour le tenseur de récupération. Le lemme de cluster G036 donne le sens liminf (énergie de la limite ≤ cluster fini), pas l’inégalité inverse nécessaire au limsup entier. Il faut encore une localisation uniforme des maximisateurs ou une borne directe de la norme, y compris pour les graphes singuliers;
- établir le limsup général puis l’égalité de limite entière. La densité dans la fibre, même jointe à la convergence de l’énergie d’une cible finie, n’établit pas à elle seule ce raccord normique.

Dans le cas \(T=2,\ m=2r\), le théorème matriciel G037 ferme séparément l’écart du vrai minimum ; cela ne rend pas finie l’énergie de chaque paire faisable. Aucune positivité sur toutes les données réelles ni finitude universelle de \(\Phi\) n’est revendiquée. Cette revue ne compile rien et n’ajoute aucun audit des textes primaires : le limsup général, la limite complète de FCL-075, FCL-073 causal et l’antériorité restent ouverts.

## Mise à jour après la limite par classe

Ce paragraphe de clôture reflète l’état antérieur à `GeneralTensorGHClassUpper`
et `GeneralTensorGHClassLimit`. Ces deux modules ont depuis été compilés et
revus indépendamment. Ils ferment le raccord upper et la limite du vrai gap
entier le long de toute suite divergente éventuellement contenue dans une
classe modulo une période commune. Les obligations de limsup entier et de
limite **par classe** ci-dessus sont donc historiques et ne doivent plus être
comptées parmi les obligations courantes. Cette mise à jour n’affirme pas que
les limites de résidus distincts sont égales, ni que FCL-075 complet ou
FCL-073 causal est fermé; voir `class_limit_scope.md` et
`class_limit_independent_review.md` pour la portée retenue.

