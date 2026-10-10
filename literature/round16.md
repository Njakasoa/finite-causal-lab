# Écart entier d'ordre trois : audit primaire ciblé

10 octobre 2026 ; base relue `317b5de`. Recherche publique bornée,
sans contact ni publication. `README.md`, `STATE.md`,
`RESEARCH_QUESTION.md` et `literature/round10.md` ont été relus.
Cette note distingue les outils déjà couverts de l'identification
d'une constante asymptotique propre au problème entier.

## 1. Cible et quantificateurs

Fixer `m,T>=2`, `0<r<m`, puis faire tendre q vers l'infini dans
`n=mq+r`. `M_q` désigne le minimum de la norme multilinéaire lT
sur les tenseurs entiers non négatifs de format `m^T` et de masse n.
`lambda_q` est le minimum GH, qui autorise les cellules réelles en
conservant les marges entières. La normalisation hypergraphique est
celle du rayon H avec coefficients d'adjacence `1/(T-1)!` ; le
rayon Z n'est pas interchangeable avec cet objet.

EC, ES et EL ont établi localement `0<=M_q-lambda_q=O(q^-3)`,
l'équilibre et le confinement éventuels de tous les minimiseurs,
puis la finitude des profils de degrés de couche centrés. La cible
de cette boucle est l'existence et la description des limites
`q^3(M_q-lambda_q)` le long de classes de congruence. Ce n'est ni
la seule proximité bornée des tables entières, ni le développement
du minimum relâché autour du degré moyen.

Le programme proposé associe à chaque profil delta un tenseur
limite réel B dans un polytope de marges et de degrés de couches
prescrits, puis une énergie quadratique pouvant être singulière.
L'audit porte sur chacune de ces composantes et leur articulation.

## 2. Faisabilité périodique : un antécédent classique couvrant

Seymour Ginsburg et Edwin H. Spanier, *Semigroups, Presburger
formulas, and languages*, Pacific Journal of Mathematics 16(2)
(1966), 285–296, DOI `10.2140/pjm.1966.16.285`.
[PDF de l'éditeur](https://msp.org/pjm/1966/16-2/pjm-v16-n2-p09-p.pdf).
Lus : définitions pp.286–287, théorèmes 1.1 et 1.3, preuve de 1.3
pp.288–289. Les dépendances antérieures de cette preuve ne sont pas
réauditées ici.

Le théorème 1.3 identifie les ensembles définissables en arithmétique
de Presburger aux unions finies de translations de monoïdes
finiment engendrés dans `N^d`. Le théorème 1.1 donne notamment la
stabilité par projection. Les descriptions sont effectives.

À profil delta fixé, les équations de marges et de couches sont
linéaires en q et dans les cellules entières ; leurs dénominateurs
sont fixes. Après multiplication par ces dénominateurs, l'existence
d'une table est donc une formule de Presburger. Sa projection sur q
est semi-linéaire dans N, donc éventuellement périodique. Cette
conséquence couvre déjà la périodicité de faisabilité des profils.
Elle ne contient ni norme tensorielle ni coefficient spectral.

Le résultat plus général de Bogart–Goodrick–Woods, *Parametric
Presburger Arithmetic: Logic, Combinatorics, and Quasi-polynomial
Behavior*, Discrete Analysis 2017:4, DOI `10.19086/da.1254`,
[PDF intégral](https://www2.oberlin.edu/faculty/kwoods/research/param_presburger.pdf),
a aussi été consulté : propriété 1, théorème 1.15 et corollaire 1.16,
pp.5–7. Il couvre la périodicité des paramètres de non-vacuité dans
un cadre plus large et les sélections pour objectifs linéaires.
Sa preuve générale n'est pas réauditée. Il n'est pas nécessaire
pour nos coefficients fixes et ne transforme pas un objectif
spectral non linéaire en objectif Presburger.

La preuve élémentaire envisagée dans le dépôt est plus adaptée à
la récupération : un incrément entier `H=P B_dense` prolonge un
témoin d'une classe par `A_0+jH`. Pour un B rationnel admissible,
prendre D multiple de P avec DB entier et écrire
`q-q_0=jD+tP`, `0<=t<D/P` ; la table
`A_0+tH+jDB` conserve le profil et se normalise vers B. Cette
vérification utilise les mêmes parties homogènes des contraintes.
Elle reste à distinguer du seul énoncé de périodicité.

## 3. Programme limite continu : c-optimalité déjà couverte

Guillaume Sagnol, *Computing optimal designs of multiresponse
experiments reduces to second-order cone programming*, Journal of
Statistical Planning and Inference 141(5) (2011), 1684–1708,
DOI `10.1016/j.jspi.2010.11.031`.
[Prépublication intégrale](https://arxiv.org/pdf/0912.5467).
Lus : définition de l'estimabilité et critère c pp.4–5 ;
§4.2, équations (15)–(20), théorème 4.3 et preuve pp.14–16
de la prépublication. Les numéros de pages désignent ce PDF.

Le théorème 4.3 minimise `c^T M(w)^- c`, avec
`M(w)=sum_i w_i A_i^T A_i`, sous contraintes linéaires arbitraires
`Rw<=b`, `w>=0`. Il donne une formulation SOCP, valable aussi
pour M singulière si c appartient à son image. La preuve exprime
le critère par une décomposition de c et transforme
`||h_i||^2<=mu_i w_i` en contraintes de cône du second ordre.

Ce résultat couvre exactement l'optimisation continue de l'énergie
à profil fixé décrite ci-dessous. Il ne porte pas sur les profils
entiers réalisables, la périodicité de ceux-ci, ou leur identification
à un coefficient asymptotique de norme tensorielle.

**Correspondance calculée ici.** Soit V l'ensemble des mT sommets,
`H={h: sum_i h_(t,i)=0 pour chaque mode t}` et Q une base
orthonormale de H. Pour chaque cellule e, former une matrice D_e
dont les lignes sont `(e_v-e_w)^T Q`, pour toutes les paires de
sommets distincts de e. Alors

```text
L_H(B) = sum_e B_e D_e^T D_e,
h^T L(B) h = sum_e B_e sum_(v<w dans e) (h_v-h_w)^2.
```

Si `c0=lim q(z_q-1)` et `delta_H=Q^T delta`, le programme proposé
dans cette boucle est

```text
Phi(B,delta)
 = sup_(h dans H) {-c0 delta·h/T - m h^T L(B)h/(2T^2)}
 = c0^2/(2m) delta_H^T L_H(B)^dagger delta_H,
```

à condition que `delta_H` appartienne à l'image de `L_H(B)` ;
la valeur est `+inf` sinon. La dernière identité se vérifie en
complétant le carré dans une base propre. Prendre `w_e=B_e`,
`A_e=D_e`, `c=delta_H` réalise donc le critère de Sagnol, au
facteur positif `c0^2/(2m)` près. Les égalités définissant le
polytope s'écrivent comme deux inégalités linéaires. Le cas
`delta_H=0` a simplement valeur nulle.

L'énergie de Laplacien et les formulations SDP étaient déjà
attribuées dans `literature/round10.md` à Ghosh–Boyd–Saberi,
*Minimizing Effective Resistance of a Graph* (2008),
[PDF des auteurs](https://web.stanford.edu/~boyd/papers/pdf/eff_res.pdf).
Ces passages ne sont pas réaudités dans la présente boucle ;
Sagnol apporte ici la correspondance précise avec le problème
continu à contraintes de couches et ses matrices singulières.

## 4. Perturbation tensorielle : portée et hypothèses

Guoyin Li, Liqun Qi et Gaohang Yu, *Semismoothness of the maximum
eigenvalue function of a symmetric tensor and its application*,
Linear Algebra and its Applications 438(2) (2013), 813–833,
DOI `10.1016/j.laa.2011.10.043`.
[Version des auteurs révisée le 19 septembre 2011](https://web.maths.unsw.edu.au/~gyli/papers/qly_Sep_10_2011_revised2%20%281%29.pdf).
Lus : §3 pp.4–7, énoncé du théorème 4.1 p.9 ; condition de
croissance quadratique et théorème 4.2 avec preuve pp.12–13.
Les pages sont celles imprimées dans cette version.

Le texte concerne le maximum H des tenseurs symétriques réels
d'ordre **pair**. Il établit convexité, sous-différentiel et
semi-lissité ; une hypothèse de multiplicité géométrique un, puis
une condition suffisante du second ordre sur l'espace tangent,
donnent des estimations renforcées. Le théorème 3.4 obtient une
dépendance analytique sous simplicité algébrique.

Ces outils ne fournissent pas directement la cible : celle-ci
inclut T impair et des limites dont le Laplacien tangent peut
être singulier. Les hypothèses de simplicité ou de courbure
stricte ne sont pas automatiques. Aucune minimisation sur des
cellules entières de masse croissante n'est formulée dans ces
passages. Le papier distinct des mêmes auteurs sur les
**Z**-eigenvalues n'a pas été utilisé comme résultat sur la norme lT.

## 5. Ce que l'identification de la limite exige encore

L'identité quadratique, sa convexité et sa reformulation conique
ne démontrent pas à elles seules la convergence du problème entier.
Il faut relier sa Hessienne au Laplacien avec les bons facteurs,
justifier une borne inférieure pour toute suite de minimiseurs,
puis construire une suite entière de récupération dans chaque
classe admissible. La finitude des profils ne rend pas les
tenseurs eux-mêmes finis et ne permet pas d'intervertir ces étapes
sans argument.

Le bord singulier demande la valeur étendue ci-dessus, et non un
pseudoinverse employé sans condition d'image. Le supremum des
quadratiques affines en B est semi-continu inférieurement. Pour
une valeur finie et `B_eps=(1-eps)B+eps B_dense`, l'ordre des
formes quadratiques donne

```text
Phi(B_eps,delta) <= Phi(B,delta)/(1-eps).
```

Combinée à la borne inférieure, cette inégalité donne la
convergence sous régularisation dense ; elle ne suppose aucune
continuité générale du pseudoinverse. Une approximation rationnelle
à l'intérieur peut ensuite alimenter la récupération arithmétique.
Ces observations sont des vérifications mathématiques locales,
pas un théorème de priorité ou une formalisation compilée.

## 6. Recherche bornée et attribution retenue

Requêtes ciblées : « integer tensor spectral norm fixed mass
asymptotic », « parametric Presburger affine semigroups »,
« semismooth maximum H eigenvalue tensor », « constrained
c-optimal design singular information matrix », « Laplacian
inverse energy optimal design ». Trois textes principaux ont
été examinés aux passages indiqués ; BGW fournit un recoupement
arithmétique plus général. Les recherches sur les tenseurs 0/1
maximaux et les blow-ups n'ont pas été assimilées à notre minimum
à format fixe et arêtes parallèles.

Les notices seules de résultats de perturbation de rayon
tensoriel ou de tables de contingence ne servent pas de prémisses.
Une source dont le texte intégral n'a pas été consulté reste
non vérifiée ; aucun contenu supplémentaire n'est supposé.

La périodicité de faisabilité est déjà couverte par les ensembles
semi-linéaires. L'optimisation continue de chaque profil est un
problème classique de c-optimalité contraint, et la perturbation
spectrale possède des outils antérieurs précis. Aucun passage
audité ici n'établit l'identification complète de ces problèmes
avec la limite de `q^3(M_q-lambda_q)` pour nos tenseurs entiers
multipartis à format fixé. Cette conclusion délimite le corpus
lu ; elle ne prouve ni absence d'un résultat couvrant ailleurs,
ni nouveauté, ni importance scientifique majeure.

## 7. Complément du 10 octobre 2026 : régime commensurable

Ajout postérieur à la rédaction de CG, sans modifier l'audit initial.
La nouvelle cible est `m|Tr`, `k=Tr/m`,
`f={k(T-k-1)/T}` et

```text
lim_(q->infini) q^3(M_q-lambda_q)=f(1-f)/(2T^2).
```

La preuve `../proofs/commensurate_integer_gap.md` réalise un profil
de variance entière minimale, puis un tenseur B dont chaque cellule
annule la somme du profil. Le terme c-optimal atteint alors la
borne `L_B<=T I`. Ce calcul utilise un programme continu déjà
attribué en §3 ; il ne crée pas un nouveau critère d'optimalité.
La relecture combinatoire est conservée séparément dans
`../proofs/commensurate_integer_gap_review.md`.

**Antécédent de l'équilibrage par colonnes.** Utz-Uwe Haus,
*Bounding stochastic dependence, joint mixability of matrices,
and multidimensional bottleneck assignment problems*, Operations
Research Letters43(1) (2015),74–79,
DOI `10.1016/j.orl.2014.11.009`.
Consulté : [prépublication arXiv:1407.6475v1](https://arxiv.org/pdf/1407.6475),
définition pp.1–2 et théorème1 pp.2–3. Une matrice binaire de
m lignes admet des permutations indépendantes de ses colonnes
rendant toutes les sommes de lignes égales exactement lorsque
sa somme totale est divisible par m. C'est un comptage scalaire.
Le programme spectral, ses profils de couches et la constante
d'ordre q^-3 ne figurent pas dans cet énoncé.

Fabio Bellini, Oya Ekin Karaşan et Mustafa Ç. Pınar,
*Joint mixability of some integer matrices*, Discrete Optimization20
(2016),90–104, DOI `10.1016/j.disopt.2016.03.003`,
[PDF institutionnel intégral](https://repository.bilkent.edu.tr/bitstreams/4e7bc6f3-b404-426a-b768-29db24e9fecd/download).
Lus : §2, théorèmes1–2 et preuve du théorème2, pp.93–94 ;
§3, lemmes3–4 et théorème3, pp.94–95. Le théorème1 reprend
explicitement Haus. Le théorème2 donne les extrema plafond et
plancher quand la divisibilité binaire échoue. Le texte traite
aussi des colonnes de valeurs entières consécutives et des
constructions dépendant de la parité. Ce sont des antécédents
précis aux techniques de réarrangement et d'équilibrage.

**Différence de portée vérifiée.** Dans CG, une cellule doit avoir
simultanément k indices hauts et Tf indices de profil f-1. Les
ensembles de ces deux types se recoupent dans chaque mode ; leur
total d'intersection doit aussi valoir Trf pour permettre la
réalisation entière des couches. Deux réarrangements binaires
indépendants ne garantissent pas ce couplage. Le théorème scalaire
de mixabilité ne démontre donc pas directement CG.11–15. La
construction locale vérifie ces trois exigences par des décalages
cycliques, avec correction quand M est pair et tau impair.

Les fenêtres de colonnes utilisées pour les graines sont un cas
élémentaire d'équilibrage binaire à sommes prescrites. La preuve
locale en donne la réalisation directe ; aucune nouveauté de
cet outil n'est revendiquée. La formule explicite exige encore
le couplage précédent, l'identité `L_B delta=T delta` et la
récupération vers des mélanges connexes pour tous les q.

Requêtes complémentaires bornées : « joint mixability integer
matrices », « cyclic c-optimal design », « minimum spectral
radius integer tensor asymptotic », « spectral radius fractional
part hypergraph ». Les résultats sur les maxima de tenseurs0/1,
les blow-ups d'ordre croissant et les rayons secondaires n'ont
pas été assimilés à CG. Aucun passage primaire examiné dans ce
complément ne couvre la formule commensurable complète. Cela ne
prouve pas qu'elle soit absente de toute la littérature ; sa
priorité et son importance scientifique restent non établies.
