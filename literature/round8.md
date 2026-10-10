# Marges équilibrées : antécédent couvrant pour la relaxation globale

10 octobre 2026. **Couverture théorique précise identifiée.** La borne
globale obtenue par équilibrage des marges, puis quotient à deux classes,
est déjà établie pour une relaxation plus générale dans un préprint de
juillet 2026. Les réalisations entières de ce quotient donnent des
conséquences directes pour notre problème. Le cas où la relaxation n'est
pas réalisable reste distinct de l'équilibrage dans la relaxation.

## 1. Source primaire décisive et lecture effectuée

Sonny Ben-Shimon, Idan Eisner et Shlomo Hoory, *A New Lower Bound on the
Spectral Radius of Graphs with Prescribed Average Degree*,
[arXiv:2607.17895v1](https://arxiv.org/abs/2607.17895), dépôt du 20 juillet
2026, PDF daté du 21 juillet,
[texte intégral](https://arxiv.org/pdf/2607.17895v1). Il s'agit d'un
préprint ; aucune publication en revue n'est attestée ici.

Lus : pp.1–5, modèles et énoncés ; pp.7–12, lemme 2.8, §3 et §4
avec les preuves des théorèmes 1.4–1.5 ; pp.13–14, lemmes 6.1–6.2,
théorèmes 1.6–1.7 et preuves. Les résultats de comptage du §7 ne sont
pas audités. Le théorème 5.1 a été parcouru, sans audit algébrique complet.

Leur classe M_(v,e) contient toutes les matrices symétriques non
négatives, à sommes de lignes entières et somme totale 2e, sans
connexité imposée. Le théorème 1.5 impose des degrés équilibrés à tout
minimiseur de cette relaxation. Le théorème 1.4 donne sa valeur par un
quotient à deux classes et caractérise l'égalité. Le lemme 4.3 lisse
une matrice avec sa conjuguée par une transposition. Le théorème 1.6
caractérise les réalisations **simples** ; ses contraintes de capacité
doivent être adaptées pour nos multiarêtes.

## 2. Réduction exacte de notre problème à cette borne

Conserver la notation du projet :

`M(n,m)=min { ||A||₂ : A∈N₀^(m×m), ΣA_ij=n }`.

Pour tout A admissible, `B=[[0,A],[Aᵀ,0]]` appartient à la classe
M_(2m,n) de la source et `ρ(B)=||A||₂`. Les degrés entiers de B sont
les sommes de lignes et de colonnes de A. La relaxation autorise des
poids réels, des boucles et des supports non bipartis ; cela élargit
l'ensemble admissible et fournit donc bien une borne inférieure.

Écrire `n=mq+r`, `0≤r<m`. Pour r=0, `M(n,m)=q`, atteint par qI_m.
Pour r>0, poser `p=m−r`. Il y a, dans le vecteur équilibré global,
2p degrés q et 2r degrés q+1. Sélectionner les paramètres

```text
(d_a,h_a,d_b,h_b) = (q,p,q+1,r)       si pq ≤ r(q+1),
                   (q+1,r,q,p)       sinon.
```

La lettre a désigne donc la classe ayant la plus petite **masse de
degrés**, pas nécessairement le plus petit degré. Poser

`c=h_a*d_a/h_b`,

`L(n,m)=[d_b−c+sqrt((d_b−c)²+4*d_a*c)]/2`.

Les théorèmes cités donnent, pour tous n,m,

`M(n,m) ≥ L(n,m) = ρ([[0,d_a],[c,d_b−c]])`.           (R8.1)

Ce résultat ne requiert pas de démontrer au préalable que les marges
d'un minimiseur **entier** sont équilibrées. C'est exactement la portée
utile de la relaxation, déjà couverte par la source.

La réduction par lissage bistochastique fournit aussi une vérification
directe de la direction de la borne : chaque vecteur entier de somme n
majorise b, le vecteur équilibré. Des matrices bistochastiques D,E
permettent de donner à DAE les marges b,b, et leurs normes opérateur
valent 1, donc `||DAE||₂≤||A||₂`. Mais DAE n'est généralement plus
entière. Cette observation ne démontre donc pas, seule, l'existence
d'un minimiseur entier à marges équilibrées.

## 3. Quand le quotient est réalisable avec nos multiarêtes

La conséquence suivante est vérifiée directement, en distinguant notre
classe bipartie de la classe simple de la source. Pour r>0,

`M(n,m)=L(n,m)  ⇔  h_b divise h_a*d_a`.              (R8.2)

**Nécessité.** Si une matrice entière A atteint la borne, B atteint
l'optimum de la relaxation globale. Ses degrés sont donc q/q+1.
Chacune des deux parties de taille m somme à n ; elle a nécessairement
p degrés q et r degrés q+1. La caractérisation de l'égalité impose
aucune arête au sein de la classe a et un degré constant d_b−c au
sein de la classe b. Chaque sommet b a donc un nombre entier c
d'incidences vers a. D'où la divisibilité. Pour q=0, elle est automatique.

**Suffisance.** Si c est entier, choisir une matrice entière non
négative X, de taille h_a×h_b, avec sommes de lignes d_a et sommes
de colonnes c. Elle existe car les marges entières ont la même somme,
sans aucune borne supérieure sur les entrées : un remplissage glouton
des marges suffit. Choisir `Z=(d_b−c)I_(h_b)` et poser

`A=[[0,X],[Xᵀ,Z]]`.

Cette matrice a les marges prescrites et masse n. Dans B, la partition
par classes a,b est équitable avec quotient de (R8.1), donc sa norme
est L(n,m). Pour d_a>0, un vecteur propre strictement positif constant
sur les deux classes le vérifie directement ; pour d_a=0, il reste
un bloc d_b-régulier et des sommets isolés.

Explicitement, le critère est

```text
r | q(m−r)          si q(m−r) ≤ (q+1)r,
(m−r) | (q+1)r      sinon.
```

Ce transfert supprime les contraintes de capacité des graphes simples,
sans créer une nouvelle borne spectrale. Il caractérise exactement
l'atteinte de la relaxation ; il ne donne pas le minimum entier quand
le critère échoue.

## 4. Familles du projet désormais couvertes par conséquence directe

Pour m pair et `n=mq+m/2`, on a h_a=h_b=m/2, c=q. Ainsi,

`M(mq+m/2,m)=[1+sqrt(1+4q²)]/2`                      (R8.3)

pour **tout q≥0, sans seuil m<16q**. Un témoin est la somme directe
de m/2 blocs `[[0,q],[q,1]]`. Cette famille relève de (R8.1)–(R8.2)
et de la relaxation publiée ; elle ne doit pas être présentée comme
une nouvelle borne générale.

La même substitution couvre les autres réalisations équitables déjà
obtenues dans le projet :

- `n=m²−1` : q=m−1, p=1, r=m−1, donc c=1. La valeur de
  `near_square_integer_extrema.md` découle de la relaxation avec
  réalisation entière. Sa preuve autonome garde son intérêt de
  vérification et de description des égalités.
- m=3, r=1, q impair : choisir comme a la classe de degré q+1
  (en cas d'égalité q=1 aussi) donne c=(q+1)/2 ; le quotient de
  `round7.md` est entier.
- m=3, r=2, q pair : c=q/2 ; le second quotient de `round7.md`
  est entier.

Pour m=3, r=1, q pair positif, ou r=2, q impair≥3, la valeur requise
de c est demi-entière. La relaxation n'est alors pas atteinte dans la
classe entière. La détermination de l'écart entier et des témoins
optimaux dans ces deux familles ne découle pas des théorèmes lus.
Les petits cas q=0,1 se traitent séparément avec le critère, en tenant
compte du changement de classe de plus petite masse de degrés.

## 5. Contre-exemples annoncés à Hong : vérifier la classe admissible

Tamás Réti, *Graph Irregularity and a Problem Raised by Hong*, Acta
Polytechnica Hungarica 15(6), 2018, pp.27–43,
[PDF éditeur](https://acta.uni-obuda.hu/Reti_85.pdf).
Lus : titre, résumé, §3 pp.32–33 avec propositions 6–8 et leurs preuves,
début de la proposition 9 p.34. Le reste des preuves sur les lollipops
n'est pas audité ici.

Les contre-exemples de ces passages minimisent parmi les graphes
**irréguliers** : ils excluent les concurrents réguliers même lorsqu'ils
existent. Les exemples de six sommets et neuf ou douze arêtes ont un
degré moyen entier. Ils ne réfutent donc pas notre question, qui
autorise les matrices régulières et atteint alors la borne moyenne.
De même, les cycles sont retirés de la famille unicyclique irrégulière.
La note de bas de page p.4 du préprint de 2026 distingue explicitement
cette formulation de la question actuelle. Aucun de ces exemples
n'est un contre-exemple à l'existence d'un optimum entier équilibré
dans notre modèle.

## 6. Ce qui demeure non établi par cet audit

Les sources 2024/2025 de `round7.md` n'ont pas été relues intégralement.
Le nouveau préprint donne une réponse complète au problème relâché,
mais présente encore comme ouverte la question générale pour les
graphes simples à ordre et taille fixés. Les classes simples et
multigraphes biparties ne permettent pas un transfert automatique de
cette question ouverte dans un sens ou dans l'autre.

Dans notre modèle, (R8.2) prouve l'équilibrage de tous les minimiseurs
lorsque la relaxation est atteinte. Lorsque la divisibilité échoue,
ni ce résultat ni le lissage réel n'impliquent qu'un minimiseur entier
possède des marges équilibrées. Aucun contre-exemple pertinent, ni
théorème général couvrant ce dernier point, n'a été identifié dans
cette recherche bornée. L'existence d'un optimum équilibré et
l'affirmation que tous les optima le sont doivent aussi rester
distinguées. Aucune conclusion de nouveauté n'est tirée de ce constat.

## 7. Complément : arrondi entier et écart spectral O(q⁻³)

La cible suivante est distincte de la relaxation : pour m fixé et
`n=mq+r`, construire une matrice entière dont la norme excède L(n,m)
d'au plus `1/[4q²(q−2m)]`, quand q>2m. Deux outils couvrants ont été
identifiés ; leur application précise au quotient équilibré est à
distinguer de leur antériorité.

Donald E. Knuth, *Two-Way Rounding*, SIAM Journal on Discrete Mathematics
8(2), 281–290 (1995),
[DOI](https://doi.org/10.1137/S0895480194264757),
[préprint du 1er avril 1995](https://arxiv.org/pdf/math/9504228v1).
Lus : définition, lemme initial et preuve complète par flot, pp.1–2 ;
les raffinements optimaux de discrépance ne sont pas nécessaires ici.
Le lemme arrondit chaque entrée et tous les préfixes de deux ordres
par plancher/plafond. Appliqué aux ordres par lignes et par colonnes,
il conserve les marges entières. Ce résultat fournit notamment l'arrondi
d'un bloc rectangulaire à sommes de lignes entières exactes et sommes
de colonnes plancher/plafond. Il ne promet pas, tel quel, la symétrie
d'une matrice carrée arrondie : elle doit être conservée par construction.

Joshua Cape, Minh Tang et Carey E. Priebe, *The Kato–Temple inequality
and eigenvalue concentration with applications to graph inference*,
Electronic Journal of Statistics 11 (2017), 3954–3978,
[DOI](https://doi.org/10.1214/17-EJS1328),
[préprint v3 du 12 septembre 2018](https://arxiv.org/pdf/1603.06100v3).
Lus : §2, pp.3–4 imprimées, lemmes 2.1–2.2, théorème 2.3 et remarque
2.4. Le théorème 2.3 reproduit l'inégalité classique de Kato–Temple :
l'erreur est bornée par le carré du résidu divisé par la séparation
spectrale. La remarque 2.4 expose la dilation pour les valeurs
singulières. Les théorèmes probabilistes ultérieurs ne sont pas
invoqués ; la preuve historique originale n'a pas été relue ici.

### Vérification de l'application proposée

Le parent a fourni une construction explicitement **symétrique**.
Avec g=h_a, l=h_b, D=d_a, F=d_b, t=gD/l, elle prend un bloc X
à sommes de lignes D et sommes de colonnes
`c_j∈{floor(t),ceil(t)}`, puis

```text
Y=floor((F−t)/l) J_l
  +diag(F−c_j−l floor((F−t)/l)),
C=[[0,X],[Xᵀ,Y]].
```

Les diagonales sont non négatives puisque
`l floor((F−t)/l)≤floor(F−t)=F−ceil(t)≤F−c_j`.
Cette vérification est importante : un arrondi non symétrique suivi
d'une dilation pourrait avoir une seconde valeur propre positive
proche de la première et ne justifierait pas le dénominateur annoncé.

Soit A* le quotient réalisé par blocs constants, λ=L(n,m), et
`v=(a1_g,b1_l)` son vecteur de Perron unitaire. La différence E=C−A*
conserve les marges et les sommes globales de blocs. Avec
`η_j=c_j−t`, on obtient

```text
E1=0,   Σ_j η_j=0,   vᵀEv=0,
Ev=(0_g,(a−b)η),
Σ_j η_j²=l θ(1−θ)≤l/4,   θ=t−floor(t).
```

Comme a/b=D/λ, λ≥q, |D−λ|≤1 et b²≤1/l,
`||Ev||²≤1/(4q²)`. L'arrondi cyclique du bloc constant X donne
des erreurs d'entrée <1. Les sommes absolues de lignes de E sont
alors majorées par `g+2l−1≤2m`, donc `||E||≤2m`.

A* est symétrique de rang deux, avec une seule valeur propre positive.
Sur v⊥, sa plus grande valeur propre est donc ≤0. Par complément de
Schur, ou par la borne classique résidu/separation,

`0≤λ_max(C)−λ≤||Ev||²/(λ−2m)≤1/[4q²(q−2m)]`.

La symétrie et la non-négativité de C impliquent
`||C||₂=λ_max(C)`. Ces calculs vérifient le mécanisme et les constantes
à partir de la construction transmise. Une lecture complète ultérieure
de `proofs/integer_gap_asymptotics.md`, §§1–6, a confirmé les domaines,
la construction, les marges, le résidu et le dénominateur utilisés.
La preuve écrite donne même l'identité plus précise
`(λ+t)(a−b)=(D−F)b`. L'outil de perturbation est classique.

### Portée bibliographique du complément

Le §5 de Ben-Shimon–Eisner–Hoory traite l'asymptotique de la valeur
**relâchée** elle-même ; il autorise déjà de grands degrés dans le
modèle pondéré. Il ne traite pas l'écart additionnel imposé par les
coefficients entiers à dimension fixée. Ne pas confondre ces deux
développements asymptotiques.

Pour les succès opérationnels, la perte relative due à un excès
δ=M−L est `1−(L/M)²≤2δ/L`. Le majorant précédent donne donc
une perte relative `O(q⁻⁴)` à m fixé. Cette conséquence algébrique
n'est pas une nouvelle inégalité spectrale.

Aucune source primaire couvrant exactement le majorant constructif
entier en O(q⁻³) n'a été identifiée par les recherches supplémentaires
« minimum spectral radius rounding », « integer matrices spectral norm
asymptotic » et « spectral radius integrality gap ». Cela laisse un
candidat d'application quantitative des outils connus, dont la
nouveauté et l'importance ne sont pas établies par cet audit borné.

## 8. Complément : ordre optimal et constantes des familles entières

La lecture de `proofs/integer_gap_asymptotics.md`, §5, et des polynômes
(IME.7)–(IME.8) dans `proofs/integer_matrix_extrema.md` confirme une
portée supplémentaire : la puissance du majorant précédent ne peut
être améliorée uniformément, même à dimension fixée m=3. Les familles
concernées sont `n=3q+1`, q pair, et `n=3q+2`, q impair, lorsque q tend
vers l'infini. L'utilisation du minimum entier exact dépend de la
classification à trois états déjà prouvée dans ce dernier fichier ;
cette relecture ciblée ne répète pas toute cette classification.

Vérification algébrique autonome : en posant `δ=λ−q`, les équations
quadratiques respectives sont

```text
q(3δ−1)+2δ²+δ−1=0,
q(3δ−2)+2δ²−2δ=0.
```

Ainsi `δ→r/3` et `q(δ−r/3)→4/27`. La réduction exacte du polynôme
cubique p_q par la quadratique de λ donne, dans chaque famille,

`p_q(λ)=(3q+r−3λ)/4`, donc `q p_q(λ)→−1/9`.

Sur `[λ,M]`, la borne constructive déjà prouvée assure
`M−λ=O(q⁻³)` ; les coefficients des deux cubiques donnent
`p_q′(z)/q²→9/4` uniformément. Le théorème des accroissements finis
produit alors

```text
q³(M−λ) → 4/81,
q⁴[1−λ²/M²] → 8/81,
q⁶[λ⁻²−M⁻²] → 8/81.
```

Ces constantes établissent l'ordre optimal, et non l'optimalité de la
constante générale du majorant. Elles n'affirment pas non plus un
coefficient positif de cet ordre pour toute famille non divisible.

La séparation bibliographique reste précise : Ben-Shimon–Eisner–Hoory
donne la quadratique relâchée et étudie son écart à la moyenne des
degrés ; la classification cubique entière et l'écart additionnel
`M−λ` ne sont pas des énoncés des passages lus. Les outils de réduction
polynomiale et de perturbation sont usuels. Aucune source primaire
couvrant ces deux constantes d'intégralité n'a été identifiée dans
l'audit borné effectué ; aucune nouvelle recherche large n'a été
entreprise pour cette relecture. Cela ne constitue ni une preuve
d'originalité, ni une qualification de percée majeure.
