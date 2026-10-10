# Stabilité de la relaxation : ce que donne la preuve lue

10 octobre 2026. Audit borné d'une seule source. Le présent fichier est
une note de lecture avec deux prolongements analytiques vérifiés ci-dessous,
pas une attribution de ces prolongements à l'article ni une revendication
d'originalité. Les sections 1–5 conservent la portée de la lecture initiale ; le complément
de la section 6 indique le résultat global obtenu ensuite.

## 1. Source et passages relus

Sonny Ben-Shimon, Idan Eisner et Shlomo Hoory, *A New Lower Bound on the
Spectral Radius of Graphs with Prescribed Average Degree*,
[arXiv:2607.17895v1](https://arxiv.org/abs/2607.17895), 20 juillet 2026,
[PDF](https://arxiv.org/pdf/2607.17895v1).

Relus intégralement : pp.7–12 imprimées, corollaire 2.7 et lemme 2.8,
lemmes 3.1–3.2 et preuve du théorème 1.4, lemmes 4.1–4.4, affirmation
4.5 et preuve du théorème 1.5. Le théorème 5.1 et son développement
asymptotique p.12 ont également été relus pour la comparaison de variance.
La proposition 1.2 p.2 donne la borne par la moyenne des carrés des
degrés ; son emploi ci-dessous se vérifie directement par `||A1||`.
Aucune nouvelle recherche large ni lecture de référence secondaire.

Les théorèmes 1.4–1.5 déterminent les minimiseurs **exacts** de la
relaxation réelle à degrés entiers. Les passages relus n'énoncent pas
de stabilité quantitative, ni de minoration de l'écart d'intégralité
en fonction d'une obstruction de divisibilité.

Le mécanisme de leurs preuves est néanmoins pertinent :

- Le lemme 2.8 exhibe une dérivée strictement négative, proportionnelle
  à `−(χ_U−χ_W)²/||x||²`, lorsqu'il reste des arêtes internes dans
  deux classes de coordonnées de Perron distinctes.
- Au théorème 1.4, une équation propre force les sous-degrés à être
  constants dans la seconde classe lorsque la première est indépendante.
- Le lemme 4.3 lisse deux degrés par une combinaison avec une conjuguée
  par transposition. Il utilise le cas d'égalité de la convexité de la
  norme, sans borne quantitative sur son défaut.
- Le lemme 4.4 élimine qualitativement le cas de trois degrés. Le
  passage aux composantes utilise une monotonie stricte, sans constante.

Ainsi, une constante uniforme ne résulte pas du seul mot « strict ».
En particulier, on ne peut pas transformer ces passages en une preuve
que les minimiseurs **entiers** ont toujours des marges équilibrées.

## 2. Notation commune

Écrire `n=mq+r`, `0<r<m`, `q>=1`, et

`M(n,m)=min{||A||₂ : A entière non négative m×m, somme A=n}`.

Renommer les groupes équilibrés `(g,D)` et `(l,F)` pour que

```text
g+l=m,   {D,F}={q,q+1},   gD+lF=n,   gD<=lF.
t=gD/l,   η=gD mod l,
λ=[F−t+sqrt((F−t)²+4Dt)]/2.
```

La valeur λ est la relaxation couverte par la source. L'obstruction
entière est `η!=0`. Les résultats du §3 supposent que les sommes de
lignes **et** de colonnes de A sont équilibrées. On peut réordonner
indépendamment lignes et colonnes pour aligner les deux groupes.

## 3. Prolongement vérifié : stabilité sous marges équilibrées

Soit `B=[[0,A],[Aᵀ,0]]`, de norme et rayon `μ=||A||₂`. Ses classes
de degrés D,F ont tailles 2g,2l. Considérer le vecteur positif v prenant
les valeurs a,b sur ces classes, défini par

```text
λa=Db,   λb=ta+(F−t)b,   2ga²+2lb²=1.
d=(a−b)²=1/[2(l+gD²/λ²)(λ+t)²].
```

L'identité pour d utilise `(λ+t)(a−b)=(D−F)b` et `|D−F|=1`.

### Bloc de la première classe non vide

Noter `K=sum_(i,j dans classe a) B_ij`. Le comptage des masses des
quatre blocs donne exactement

`vᵀBv=λ+dK`.

Si le bloc est non vide, K est un entier pair positif : chaque entrée
du bloc aa de A apparaît deux fois dans B. Donc

`μ−λ>=2d`.                                               (R9.1)

Cette minoration est d'ordre q⁻² à m,r fixés. La construction globale
en O(q⁻³) exclut donc ce cas, à horizon de densité q assez grand,
parmi les minimiseurs qui ont déjà leurs marges équilibrées.

### Bloc de la première classe vide

Les 2l sommets de la classe b ont des sous-degrés entiers c_i vers a.
Chaque côté biparti fournit l sommes c_i de moyenne t. Avec un total
fixé, la variance de l entiers est minimale au plancher/plafond ; ainsi

`sum_(i dans classe b)(c_i−t)² >= 2η(l−η)/l`.

Le vecteur v a maintenant quotient de Rayleigh λ et son résidu exact est

`Bv−λv = (0 sur classe a, (a−b)(c_i−t) sur classe b)`.

Le résidu est orthogonal à v. Par conséquent, sans hypothèse de connexité,

```text
μ² >= ||Bv||²
   = λ²+||Bv−λv||²
   >= λ²+2dη(l−η)/l.
```

En réunissant les deux cas, toute matrice entière à marges équilibrées
satisfait la minoration explicite

`μ−λ >= min{2d, sqrt(λ²+2dη(l−η)/l)−λ}`.                 (R9.2)

Elle est strictement positive lorsque η!=0. Il s'agit d'une extension
élémentaire de la structure d'égalité lue, **non d'un énoncé trouvé dans
la source**. Elle utilise seulement Rayleigh, une variance entière et
la norme appliquée à un vecteur ; aucun contrôle du second vecteur de
Perron ni de la connexité n'est requis.

Pour m,r fixés et q assez grand, les groupes sont constants : g est la
plus petite taille, l la plus grande. Sur une sous-suite où le reste
obstructif η est fixé,

`liminf q³(μ−λ) >= η(l−η)l/(2m³) > 0`.                 (R9.3)

En effet `q²d -> l²/(2m³)` et `λ/q ->1`. Le premier terme de (R9.2)
est d'ordre q⁻² ; le second donne la constante affichée. Les restes η
possibles sont en nombre fini. Avec le majorant constructif du projet,
le minimum **restreint aux marges équilibrées** est donc à distance
Θ(q⁻³) sur chaque famille obstructive. Cette constante inférieure
n'est pas annoncée comme optimale : pour m=3 elle donne 1/27, alors
que les deux familles résolues donnent 4/81.

## 4. Marges non équilibrées : exclusion partielle par la variance

Poser `α=r/m`. Le plus petit carré moyen des marges entières équilibrées
est `q²+2αq+α`. Tout vecteur entier non équilibré de même somme a une
somme de carrés augmentée d'au moins 2. Si les lignes ou les colonnes
de A ne sont pas équilibrées, `||A1||/||1||` ou la même expression
pour Aᵀ donne

`μ² >= q²+2αq+α+2/m`.                                  (R9.4)

Le théorème 5.1 de la source, avec écart de degrés un, donne

`λ=q+α+c/q+O(q⁻²)`,
`c=α(1−α)max(α,1−α)`.

D'où

`λ²=q²+2αq+α+α(1−α)|2α−1|+O(q⁻¹)`.

Lorsque

`2/m > α(1−α)|2α−1|`,                                  (R9.5)

(R9.4) impose un écart Ω(q⁻¹). Une matrice construite à écart O(q⁻³)
est strictement meilleure dès que q est assez grand. Tout minimiseur
entier a alors ses deux marges équilibrées ; (R9.2) devient une borne
globale sur M(n,m). Sur chaque sous-suite obstructive, le gap global
est donc Θ(q⁻³) sous la condition (R9.5).

La fonction `α(1−α)|2α−1|` a pour maximum `sqrt(3)/18`, strictement
inférieur à 1/10. Ainsi (R9.5) couvre **tous les restes pour m<=20**,
et certains restes pour chaque m plus grand. Le seuil éventuel en q
n'est pas calculé ici. Au cas d'égalité ou d'inversion de (R9.5), cette comparaison ne conclut pas : elle ne fournit aucun contre-exemple.

## 5. Conclusion bornée

La source établit la relaxation et ses cas d'égalité. Sa preuve ne
fournit pas explicitement la stabilité de l'écart entier. La structure
permet toutefois (R9.2), une minoration positive de l'ordre q⁻³ pour
**chaque obstruction de divisibilité sous marges équilibrées**.
La combinaison avec sa borne de variance et son théorème 5.1 rend
l'argument global dans la région (R9.5), notamment pour m<=20.

Pour m arbitraire hors de cette région, quantifier la perte due à des
marges entières non équilibrées reste le maillon non résolu par cette
lecture. Ni la compacité à q fixé, ni les contradictions strictes des
lemmes 4.3–4.4 ne donnent à elles seules un ordre uniforme en q.
Il serait incorrect de conclure ici un théorème global Θ(q⁻³) pour
toute dimension. Les prolongements ci-dessus sont des preuves
analytiques internes, non des certificats numériques ou une
formalisation compilée ; leur nouveauté reste non établie.


## 6. Complément relu : stabilité entière globale avec seuil explicite

La preuve `proofs/eventual_integer_balance.md` complète le maillon non
résolu par la seule comparaison de variance. Elle utilise la borne
constructive en O(q⁻³), obtenue indépendamment de tout équilibre entier,
pour borner les offsets des degrés. Les lissages rationnels possibles
ont alors des dénominateurs uniformément bornés. Le vecteur à deux
niveaux du quotient détecte trois pertes : bloc interdit non nul,
contraction stricte, ou degré assigné erroné. Leurs ordres sont trop
importants pour un minimiseur à écart O(q⁻³).

Conséquence : pour tout m>=2, tout reste 0<r<m, et
`q>=Q(m)=64m(4m)^(2m)`, tous les minimiseurs entiers ont leurs marges
équilibrées et le bloc de la classe de plus faible masse nul. La variance
entière des sous-degrés donne alors globalement l’ordre Θ(q⁻³) dans
chaque classe où eta=gD mod l est non nul, et zéro si eta=0.

Le texte intégral a été relu par root et literature après rédaction par
counterexamples. La section quantitative ajoutée par root a été relue
séparément par les deux autres agents : base du quotient, dénominateurs,
pertes de norme et constantes du seuil contrôlés. Il s’agit d’une revue
analytique interne, sans compilation formelle.

La différence avec la source est précise : les théorèmes 1.4–1.5
portent sur une relaxation à entrées réelles et sur ses minimiseurs
exacts. Le nouveau raisonnement élimine des concurrents à entrées
entières pouvant avoir une valeur STRICTEMENT supérieure au minimum
relâché ; il ne déduit pas leur équilibre du seul cas d’égalité connu.
Le seuil explicite et la dichotomie entière ne sont pas des énoncés
trouvés dans les passages de cette source effectivement relus.

## 7. Recherches complémentaires bornées et limite d’accès

Root a recherché les formulations « multigraph minimum spectral radius
degree », « nonnegative integer matrices minimum spectral norm »,
« spectral radius almost regular multigraphs minimum », « spectral radius
integer integrality gap minimum », puis trois requêtes ciblées sur les
contractions de multigraphes et la somme d’entrées entière. Aucun texte
couvrant précisément cette stabilité n’a été identifié par ces recherches.
Les résultats secondaires et les pages sans rapport n’ont pas été utilisés
comme preuves d’antériorité ou d’absence d’antériorité.

Une référence ancienne complémentaire a été identifiée : James McKee,
*A contraction theorem for the largest eigenvalue of a multigraph*,
Linear Algebra and its Applications 557 (15 novembre 2018), 339–349,
[DOI 10.1016/j.laa.2018.07.032](https://doi.org/10.1016/j.laa.2018.07.032).
Les métadonnées et le résumé de la page éditeur décrivent la variation
spectrale sous contraction d’une arête, opération changeant l’ordre.
Le [manuscrit institutionnel](https://pure.royalholloway.ac.uk/files/30287715/contractionv2.pdf)
est indexé, mais son ouverture a renvoyé HTTP 403 ; deux recherches
supplémentaires n’ont pas donné de copie complète accessible. La preuve
n’a donc pas été lue ici : sa couverture éventuelle reste non vérifiée.
Le résumé ne suffit pas à l’exclure définitivement du périmètre.

Cet audit borné délimite une contribution candidate. Il ne certifie ni
priorité, ni originalité mondiale, ni importance équivalente à une percée
majeure. Les restrictions de seuil, de multiplicité et d’horizon demeurent
parties intégrantes de l’énoncé.

Le complément LB.11–12 de la preuve compare aussi le majorant par résidu
exact à la minoration entière : la construction approche l’écart entier
à facteur asymptotique au plus deux. C’est une conséquence des deux
arguments internes, relue séparément, pas un énoncé attribué à la source.
