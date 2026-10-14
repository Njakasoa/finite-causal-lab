# Contre-revue Luna — normalisation des vrais maximiseurs

La consultation archivée est `TERMINAL_OK` (un tour; durée rapportée 120.520414475 s; 14134 tokens de sortie, dont 8454 de raisonnement). Cette note vérifie l’argument sur les énoncés locaux du dépôt. Je n’ai ni modifié `rawresponse`, ni lancé de compilation, ni traité la consultation comme une preuve compilée.

## Verdict

La transformation normalisée, l’identification du facteur physique \(x_{\rm phys}=(T/m)u\) et la contradiction par sous-suite donnent bien la borne analytique \(\limsup G_n\le\Phi\), sous les hypothèses de données GH et surtout une constante de localisation \(K\) uniforme sur tous les maximiseurs sélectionnés. Le recollement artificiel de \(w_n\) hors de la sous-suite proposé dans la consultation est inutile : le théorème de Taylor normalisé du dépôt accepte déjà un filtre non trivial arbitraire et des suites de données arbitraires satisfaisant ses hypothèses. La borne de cluster G036, à elle seule, ne donne toutefois que le sens opposé \(\Phi\le L\); c’est l’expansion normalisée qui fournit la contradiction de limsup.

## Identité exacte et localisation

Fixons un indice où \(q_n>0\), un maximiseur \(x\in\mathcal D\), et la référence GH positive \(y_n\in\mathcal D\). Posons \(\pi_{n,t i}=y_{n,t i}^{T}\), \(v_{n,t i}=x_{t i}/y_{n,t i}\), et
\[
s_{n,t}=\sum_i\pi_{n,t i}v_{n,t i}
       =\sum_i y_{n,t i}^{T-1}x_{t i},\qquad
w_{n,t i}=q_n^2\left(\frac{v_{n,t i}}{s_{n,t}}-1\right).
\]
Comme \(\sum_i x_{t i}^{T}=1\), chaque mode contient une coordonnée positive; avec \(y_{n,t i}>0\), cela donne \(s_{n,t}>0\). Hölder donne aussi \(s_{n,t}\le1\). Alors
\[
\sum_i\pi_{n,t i}w_{n,t i}=0,
\qquad y_{n,t i}\left(1+\frac{w_{n,t i}}{q_n^2}\right)
       =\frac{x_{t i}}{s_{n,t}}.
\]
La somme des puissances \(T\) du membre droit vaut \(s_{n,t}^{-T}\); la normalisation de mode multiplie donc par \(s_{n,t}\) et restitue \(x_{t i}\) exactement. Les coordonnées nulles restent nulles. La positivité de \(s\) ne dépend donc pas de la localisation; la division par \(q_n^2\) dans la reconstruction suppose \(q_n>0\), automatique pour les indices GH admissibles et, au minimum, éventuelle lorsque \(q_n\to\infty\).

Pour la borne uniforme, il faut réellement une estimation du type
\[
q_n^4\sum_{t,i}(x_{t i}^{T}-\pi_{n,t i})^2\le K
\]
uniforme sur tous les maximiseurs. Si \(\pi_{n,t i}\ge1/(2m)\), alors \(|v_{n,t i}^{T}-1|\le2m\sqrt K/q_n^2\). Pour \(v\ge0\), \(|v-1|\le|v^T-1|\), donc avec \(D=2m\sqrt K\), \(|v-1|\le D/q_n^2\). Si \(q_n^2\ge2D\), on a \(v\ge1/2\) et \(s\ge1/2\); par conséquent \(|s-1|\le D/q_n^2\) et \(|w|\le4D\).

Cette localisation n’est pas automatique pour toute fibre singulière. Les résultats `gh_row_maximizer_q4_displacement` et `gh_row_maximizer_q4_of_positive_limit` dans `GeneralTensorGHAmplitudeLocalization.lean` demandent notamment un profil uniformément borné et une activité positive uniforme sur les cellules centrales pertinentes. Pour une cible à cellules centrales nulles, il faut justifier une régularisation positive ou une autre borne de localisation; la seule convergence d’énergie ne fournit pas \(K\).

## Taylor, facteur physique et contradiction globale

Le théorème `amplitude_normalized_scaled_limit` dans `GeneralTensorAmplitudeNormalizedLimit.lean` est quantifié sur un type d’indices \(\iota\), un filtre \(l\) avec `[NeBot l]`, et des données arbitraires \(q,A,y,w,D,g,u,\beta\) satisfaisant les convergences affichées dans son énoncé. On peut donc prendre directement \(\iota=\mathbb N\), \(l=\mathrm{atTop}\), et restreindre toutes les données à la sous-suite puis à la sous-sous-suite choisie. Les convergences et les hypothèses éventuelles passent à cette restriction. Le recollement proposé au §4 de la consultation n’est pas nécessaire.

Dans le régime GH, les limites requises sont \(\beta_{t i}=1/m\), \(D=B/m\), \(g=-c\delta/m\), et \(\mathrm{value}=1\), où \(q_n\) fois le résidu converge vers \(-c\delta/m\). L’expansion donne alors
\[
-\frac{c}{m}\sum_{t,i}\delta_{t i}u_{t i}
-\frac{1}{2m}Q_B(u).
\]
En effet, les marges de \(B\) valent un et
\[
Q_B(u)=(T-1)\sum_{t,i}u_{t i}^2
-2\sum_e B_e\sum_{s<t}u_{s,e_s}u_{t,e_t}.
\]
Le centrage suit de \(\sum_i\pi_{n,t i}w_{n,t i}=0\) et \(\pi_{n,t i}\to1/m\), donc \(\sum_i u_{t i}=0\). Avec \(x_{\rm phys}=(T/m)u\), on obtient exactement
\[
J(x_{\rm phys})=-\frac{c}{T}\,\delta\!\cdot x_{\rm phys}
-\frac{m}{2T^2}Q_B(x_{\rm phys})
=-\frac{c}{m}\,\delta\!\cdot u-\frac{1}{2m}Q_B(u)\le\Phi.
\]

Pour la contradiction globale, dans le cas \(\Phi<\infty\), supposons \(\limsup G_n>\Phi\) et choisissons \(\theta\) strictement entre les deux. Une sous-suite satisfait \(G_{n_k}>\theta\). Pour chaque indice on choisit un vrai maximiseur; la borne \(|w_{n_k}|\le4D\), en dimension finie, fournit une sous-sous-suite convergeant vers \(u\). L’application directe du théorème générique ci-dessus donne alors \(G_{n_{k_j}}\to J((T/m)u)\le\Phi<\theta\), contradiction. Il n’est pas besoin de supposer d’avance une limite ou une borne supérieure du gap. Le cas \(\Phi=+\infty\) est immédiat pour cette inégalité étendue.

`gh_singular_ig_finite_cluster_bound` dans `GeneralTensorGHSingularIGLiminf.lean` a aussi un filtre arbitraire et des données arbitraires, mais son résultat est \(\Phi\le L\) pour un cluster fini \(L\). Il confirme le liminf; il ne remplace pas l’expansion normalisée et ne prouve pas à lui seul la contradiction ci-dessus.

## Candidat variationnel et graine effective

La nouvelle `GeneralTensorIGRationalEnergy.lean` est utile pour la construction du candidat : `gh_ig_rational_energy_density_sequence` donne des approximants rationnels de la même fibre et du même support nul, avec convergence cellule par cellule et convergence de l’énergie EReal, y compris vers \(+\infty\). Je n’ai pas recompilé ce module. Ce résultat n’implique ni énergie finie universelle ni majorant uniforme des maximiseurs.

Dans G037, le candidat énergétique est un triplet \((\mathrm{high},\delta,B_*)\) minimisant l’énergie sur les profils de `ghClassSeedProfile` et leurs fibres IG. Ce prédicat exige une **graine effective** : un tenseur entier GH réellement existant \(A_0\), à \(q_0\ge2mT\) dans la classe de résidu prescrite, qui témoigne des marges, du support et du profil \(\delta\). Il ne demande jamais que \(A_0\) minimise la norme à \(q_0\). On utilise la graine pour établir l’appartenance effective du profil à la classe et lancer la récupération; l’optimisation porte sur le candidat variationnel, et les vrais minimiseurs utilisés pour le liminf restent une suite séparée.

## Portée et statut

La consultation donne une route analytique convaincante pour le limsup sous la localisation uniforme et les limites GH annoncées. La revue n’a pas vérifié une nouvelle compilation du théorème global d’upper bound. Avant de l’utiliser comme résultat formel, il reste à composer dans Lean la localisation des maximiseurs de chaque tenseur récupéré, l’identité du test reconstruit, l’application directe de `amplitude_normalized_scaled_limit` sur le filtre de sous-suite, puis la contradiction par compacité. La borne G036 seule est de sens liminf. La rationalité et la convergence d’énergie apportent le candidat mais ne ferment pas le raccord de la vraie norme entière.

Aucun audit des textes primaires voisins n’est inclus ici; la nouveauté historique demeure non établie.
