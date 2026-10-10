# Boucle 12 — tenseurs entiers 2×2×2 à somme fixée

10 octobre 2026. Audit borné de trois textes primaires et déductions
transmises à l’équipe. Nouveauté et importance scientifique non établies.
Aucun contact, dépôt distant ou publication.

## 1. Cible et conventions à conserver

Le simulateur du contrat préparé possède deux états pendant trois tours :
encodeur E commun à toutes les préparations, noyaux communs à toutes les
politiques modulaires, action avant observation, horloge externe, aucune
graine persistante extérieure. Trois partitions des n labels donnent un
tenseur A dans N_0^(2×2×2), de masse n. Les entrées comptent des labels
distincts qui peuvent suivre les mêmes blocs ; elles ne sont pas des
probabilités et ne sont pas limitées à un.

Définir

    nu(A)=max sum_(i,j,k) A_ijk x_i y_j z_k,
          x,y,z>=0, ||x||_3=||y||_3=||z||_3=1.

Cette norme égale R_3 de l’hypergraphe triparti à six sommets : chaque part
d’un maximiseur global porte un tiers de la masse cubique. Le succès du
calendrier est nu(A)^(-3). Un rayon Z sur la sphère euclidienne, une norme
tensorielle usuellement définie avec p=2, ou le rayon d’une matrice de
2-section ne répondent donc pas à la question.

Pour n=2q+1, le candidat transmis a coins A_000=A_111=0, coefficients
a_i sur les trois mots de poids de Hamming un, et a_i+1 sur leurs
compléments. Les a_i totalisent q−1 et sont aussi équilibrés que possible.
La conjecture d’optimalité entière globale ne découle pas du seul fait
que les six degrés sont q ou q+1.

## 2. Trois textes primaires examinés

**Nikiforov, 2016/2017.** V. Nikiforov, *Combinatorial methods for the
spectral p-norm of hypermatrices*,
[arXiv:1605.08665v3](https://arxiv.org/pdf/1605.08665v3), version lue du
16 avril 2017 (première version 27 mai 2016) ;
Linear Algebra and its Applications 529 (2017), 324–354,
[DOI](https://doi.org/10.1016/j.laa.2017.04.023).
Lus : définition (3) p.3 ; énoncé du théorème 2 p.4 ; construction du
symmetrant, théorème 16 et preuve pp.15–17 ; preuve du théorème 2 p.17.
Le théorème 2 identifie norme
multilinéaire et maximum diagonal pour un tenseur symétrique non négatif
lorsque p est au moins son ordre. Le théorème 16 relie un tenseur
rectangulaire à son plongement symétrique multipartite, avec facteur
r!/r^(r/p). À r=p=3, il justifie le calcul diagonal d’un tenseur réellement
symétrisé. Il ne permet pas de supposer symétrique un minimiseur entier.
Les passages examinés ne donnent pas de minimum sur les huit coefficients
entiers de masse fixée. Le vocabulaire « r-matrix » y signifie tenseur
d’ordre r, et non matrice ordinaire.

**Friedland–Gaubert–Han, 2009/2013.** S. Friedland, S. Gaubert et L. Han,
*Perron–Frobenius theorem for nonnegative multilinear forms and extensions*,
[arXiv:0905.1626v3](https://arxiv.org/pdf/0905.1626v3), 20 novembre 2010
(première version 11 mai 2009) ; LAA 438 (2013), 738–749,
[DOI](https://doi.org/10.1016/j.laa.2011.02.042).
Lus : équations (1.1)–(1.2), définitions et théorème 1.1 pp.1–2 ; début
de la preuve, lemme 3.1 p.4 ; exemples 2×2×2 §6 pp.11–12.
Le théorème traite l’unicité d’une solution positive des équations
stationnaires sous connexité du graphe multipartite et p_j>=d. Il couvre
donc des outils d’identification pour p_j=d=3. Les exemples à exposant
inférieur montrent que cette condition n’est pas décorative. Le texte ne
minimise pas la norme sur les tenseurs entiers ni sur leurs degrés. Les
notions d’irréductibilité sont distinctes ; leur équivalence générale ne
doit pas être supposée depuis le cas matriciel.

**Liu–Kang–Shan, 2018.** Lele Liu, Liying Kang et Erfang Shan,
*On the irregularity of uniform hypergraphs*,
[arXiv:1802.02146v1](https://arxiv.org/pdf/1802.02146v1), 6 février 2018,
[DOI](https://doi.org/10.1016/j.ejc.2018.02.034).
Lus : lemme 3.2, preuve et corollaire 3.1 pp.7–8 ; application du
corollaire dans la preuve du théorème 1.1 pp.9–11. Le corollaire construit
un hypergraphe dont les degrés diffèrent d’au plus un dans chaque part,
en bornant le nombre d’arêtes changées. **Il n’affirme pas que ce
rééquilibrage diminue le rayon spectral.** La preuve contrôle ensuite une
différence par une inégalité de type Weyl. Les objets de départ sont des
ensembles d’arêtes ; transporter l’argument aux multiplicités exige une
vérification. Ce texte est proche du problème d’équilibre, mais ne résout
pas l’optimisation entière proposée et n’autorise pas à imposer les marges
équilibrées à tout minimiseur du laboratoire.

## 3. Lissage utile : déduction explicite, portée limitée au relaxé

La recherche n’a pas fourni un théorème nommé de lissage tensoriel qui
règle directement le cas entier. La propriété suivante découle toutefois
immédiatement de Jensen et de la définition de la norme ; elle a été
transmise à root pour construction et revue indépendante.

Si P est une matrice bistochastique, alors ||P^t x||_3<=||x||_3.
Agir par P sur un mode du tenseur remplace x par P^t x dans la forme,
d’où nu(P·A)<=nu(A). Les marges des autres modes et la masse totale
sont conservées. Après orientation d’un mode de degrés k,n−k avec
k<=q, prendre

    theta=(q−k)/(n−2k),
    P=[[1−theta,theta],[theta,1−theta]].

On a 0<=theta<1/2 ; ses nouvelles marges sont q,q+1. Répéter sur les
trois modes donne un tenseur réel non négatif B à marges équilibrées et
de norme au plus celle de A. Ses **entrées peuvent être fractionnaires**.
Cela donne une minoration globale par un problème relâché ; cela ne
construit pas un concurrent entier de norme inférieure.

Moyenner B sur les permutations des trois modes diminue encore la norme,
par convexité. Pour le tenseur obtenu, noter u,v les coins, a la valeur
commune des mots de poids un et b celle des mots de poids deux. Les
marges imposent

    a=(q−1−2u+v)/3,  b=(q+2+u−2v)/3.

Le candidat relâché C a u=v=0, a=(q−1)/3, b=a+1. Le théorème 2 de
Nikiforov permet un maximiseur diagonal (r,s), avec r³+s³=1. On peut
choisir r,s>0 et r!=s. Son évaluation sur le tenseur symétrisé moins
son évaluation sur C est exactement

    u*r*(r−s)^2 + v*s*(r−s)^2 >=0.

Ainsi la norme de C est une borne inférieure globale pour tout A entier
de somme 2q+1, sans supposer ses marges équilibrées au départ. Plus
précisément, C atteint le minimum sur les tenseurs réels à marges entières.
Ce domaine reste contraint : sur tous les tenseurs réels de masse 2q+1,
le tenseur uniforme a norme (2q+1)/2, strictement plus petite.
Poser t=r/s ; l’équation stationnaire est

    a*t^4+2(a+1)*t^3−2a*t−a−1=0,
    nu(C)=3*(a*t²+(a+1)*t)/(1+t³).

Le polynôme possède une seule racine positive par la règle des signes,
et elle est dans (0,1). Pour q=1, a=0 et t³=1/2, donnant nu(C)^3=4.
Lorsque q≡1 modulo trois, C est entier : cette famille atteint donc
la borne. C’est une déduction proposée dans cette session, à distinguer
des énoncés primaires lus ; elle ne prouve pas le candidat arrondi dans
les deux autres classes arithmétiques.

Les égalités donnent aussi un contrôle complet de l’atteinte du relaxé.
Le tuple diagonal maximisant C garde son évaluation sous la moyenne des
modes. Une égalité de normes le rend donc maximisant avant cette moyenne.
Un vrai lissage theta>0 contracterait strictement ce vecteur non constant ;
les marges originales doivent alors être déjà équilibrées. Les coins sont
nuls, puis les marges imposent b_i=a_i+1. Les différences des dérivées
dans deux modes valent (a_i−a_j)s(s−r), imposant a_1=a_2=a_3.
Ce raisonnement est désormais démontré dans
`proofs/binary_three_round_relaxation.md`, relu intégralement par le
sous-agent construction sans défaut identifié. Le fichier donne aussi
une preuve autonome du maximum diagonal par concavité après passage aux
cubes. Cette déduction de la session n'est pas un certificat fourni par
la bibliographie.

## 4. Résultat de l’audit borné

Requêtes : « nonnegative tensor minimum spectral radius sum » ;
« hypergraph minimum spectral radius degree sequence » ; « 2x2x2 spectral
norm nonnegative » ; « integer tensors spectral radius minimum » ;
« hypergraphs minimum spectral radius six vertices » ; « tensor multilinear
doubly stochastic norm » ; « minimum spectral norm tensor nonnegative » ;
« smallest spectral radius multihypergraphs » ; « minimum spectral radius
integer hypergraph ». Les textes effectivement audités sont ceux du §2.

Aucun passage couvrant directement le minimum entier 2×2×2 de masse
2q+1 n’a été identifié. Ce constat ne certifie aucune nouveauté. Le calcul
de la norme, la symétrisation au sens diagonal, Perron et les principes
de convexité sont des outils antérieurs. Le lissage réel garde des degrés
entiers mais perd les entrées entières ; franchir cet écart reste un
résultat distinct. La cible finale transmise par root est le minimum
entier complet, avec coins nuls et coefficients a_i aussi équilibrés que
possible pour tout q. Les arguments supplémentaires d'exclusion des marges
et des coins doivent être évalués dans leurs preuves propres ; aucun
des trois passages primaires audités ne fournit directement cette
classification entière. Leur absence ne constitue pas une priorité.

Les trois PDF ont été accessibles. Aucun contenu d’une source inaccessible
n’est utilisé. Aucune recherche numérique, aucune preuve universelle par
grille et aucune formalisation compilée ne sont revendiquées par cet audit.


## 5. Énoncé final soumis à cet audit

Les preuves complémentaires ferment désormais le minimum entier pour
chaque q : BB exclut les autres marges, BC exclut les coins, puis BI
rend tout transfert d’équilibrage strict. Il y a une seule orbite de
calendriers minimaux pour n impair ; pour n pair, exactement les tenseurs
à six marges égales. BT.4–8 fournit une valeur scalaire exacte. Les q2,3
sont traités par fractions explicites, sans dépendance à l’énumération.
Ces ajouts sont des preuves de la session, et non des affirmations
attribuées aux sources primaires. La portée de l’audit reste les passages
précisés ci-dessus ; aucune nouveauté n’est déduite de leur non-couverture.
