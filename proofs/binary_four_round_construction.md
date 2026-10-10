# Deux états, quatre tours : optimum dans les couches centrales

10 octobre 2026, boucle quatorze. Preuve analytique dans la classe décrite
ci-dessous, relue intégralement par les sous-agents littérature et
contre-exemples sans défaut identifié. La dérivation a été menée conjointement
par root et le sous-agent construction. Aucun résultat global sur les autres
marges ou couches n'est supposé ici, aucune priorité ni formalisation compilée
n'est affirmée.

## 1. Contrat et domaine exact de l'énoncé

On conserve le contrat robuste : un encodeur E et un transducteur Q communs
à toutes les préparations et politiques adaptatives, deux états persistants
comptés, horloge externe, action avant observation et aucun aléa persistant
extérieur. La forme normale donne quatre partitions des n labels. Le tenseur
entier A sur {0,1}^4 compte leurs intersections ; son succès optimal est
nu(A)^(-4), où

    nu(A)=max sum_e A_e product_(i=1)^4 x^(i)_(e_i),
          x^(i)>=0, (x^(i)_0)^4+(x^(i)_1)^4=1.          (BF.1)

Fixer q>=1 et n=2q+1. On restreint ici A aux marges (q,q+1), orientées
avec le grand bloc comme bit1, et aux couches de Hamming2 et3. Les contraintes
imposent une masse2q-1 dans la couche2 et une masse2 dans la couche3.
Un ensemble de modes note la cellule dont les bits1 sont ces modes.

**Théorème BF.1.** Dans cette classe, tous les minimiseurs sont, à permutation
des modes près, les tenseurs suivants, où u,v sont entiers non négatifs :

    A_{12}=1,        A_{34}=0,
    A_{13}=A_{24}=u, A_{14}=A_{23}=v,
    A_{134}=A_{234}=1,      u+v=q-1.                    (BF.2)

Toutes les autres cellules sont nulles. Leur norme commune est

    L_q=max_(r,s>0) [r²+2(q-1)rs+2rs²]
                       /sqrt[(1+r^4)(1+s^4)].          (BF.3)

Il y a exactement floor((q-1)/2)+1 orbites de tels tenseurs sous les
permutations des modes et échanges indépendants d'états, après retour
à l'orientation du grand bloc. Deux paramètres correspondent à la même
orbite exactement si leurs paires non ordonnées {u,v} sont égales.
L'énoncé classe les calendriers, pas tous les noyaux réalisateurs.

**Théorème BF.2.** Poser h=q-1. Si h>=1, définir

    N(y)=h+2y-hy^4,
    rho=unique racine de N(y)=0 dans (1,2).

Il existe une unique solution y dans (1,rho) de l'équation polynomiale

    N(y)^4(h+y)=y^8(h+2y+y^5).                          (BF.4)

Poser x=N(y)/y^4>0. Le succès commun des calendriers BF.2 est exactement

    S_q=1/[(x+h)(h+y)(h+2y)(x+h+y)],
    L_q=S_q^(-1/4).                                    (BF.5)

Pour q=1, la même construction s'obtient avec

    y=(sqrt(17)-1)^(1/4), x=2/y^3,
    S_1=2/(9+sqrt(17)).                                (BF.6)

Des poids1 pour les 2h labels des paires croisées, x pour l'unique label
12 et y pour chacun des deux triples fournissent des probabilités optimales
après normalisation dans chaque bloc. Lorsque h=0, il n'y a aucun label
de poids1. Les paramètres peuvent être algébriques ; leur rationalité
générale n'est pas affirmée.

## 2. Réduction des deux formes de triples

Noter t_i la multiplicité du triple omettant le mode i. Alors sum_i t_i=2.
La couche2 est un multigraphe sans boucle sur les quatre modes : son degré
en i est q+1-(2-t_i)=q-1+t_i. Deux cas seulement sont possibles.

Si les triples sont distincts, les relabeler comme134 et234. Les degrés
sont (q,q,q-1,q-1). Les six multiplicités d'arêtes vérifient nécessairement

    A_{12}=w+1, A_{34}=w,
    A_{13}=A_{24}=u, A_{14}=A_{23}=v,
    w+u+v=q-1,   w,u,v>=0 entiers.                    (BF.7)

En effet, la différence des sommes de degrés des deux premières et deux
dernières coordonnées impose A12-A34=1 ; les différences à l'intérieur
de chaque paire donnent A13=A24 et A14=A23. La réciproque est immédiate.

Si les deux triples sont égaux, les relabeler comme deux exemplaires de234.
Les degrés des paires sont (q+1,q-1,q-1,q-1). Le même calcul impose

    A_{12}=a_1+1, A_{34}=a_1,
    A_{13}=a_2+1, A_{24}=a_2,
    A_{14}=a_3+1, A_{23}=a_3,
    a_1+a_2+a_3=q-2,  a_i>=0 entiers.                 (BF.8)

Ce cas n'existe pas pour q=1.

## 3. Quotient exact et disparition de la répartition u/v

La norme nu est convexe en A et invariante sous les permutations des modes.
Dans les variables p^(i)_j=(x^(i)_j)^4, sa forme multilineaire devient
une somme non négative de moyennes géométriques, donc une fonction concave
sur le produit de quatre simplexes.

Le tenseur BF.7, même avec u,v réels non négatifs, est invariant sous
l'involution (12)(34). Moyenner un tuple de probabilités avec son image
par cette involution ne diminue pas la forme et égalise les arguments
des modes1/2 ainsi que ceux des modes3/4. Il suffit donc de poser

    x^(1)=x^(2)=(1,r)/(1+r^4)^(1/4),
    x^(3)=x^(4)=(1,s)/(1+s^4)^(1/4).

Sa norme est ainsi le maximum, bords compris, de

    f_w(r,s)=[(w+1)r²+w s²+2(q-1-w)rs+2rs²]
                        /sqrt[(1+r^4)(1+s^4)].        (BF.9)

La norme ne dépend donc que de w et u+v, et non de leur répartition,
y compris quand un coefficient est nul ou quand u,v sont fractionnaires.
De plus,

    f_w(r,s)-f_0(r,s)=w(r-s)²/sqrt[(1+r^4)(1+s^4)]>=0. (BF.10)

Un maximiseur positif (r,s) de f_0 avec r!=s sera construit ci-dessous.
Il s'ensuit que w=0 minimise la branche et que tout w>0 donne une norme
strictement plus grande.

## 4. Une racine scalaire et un témoin positif optimal

Pour les calendriers BF.2, attribuer les poids x,1,y de BF.2 aux trois
classes de labels. Les masses des deux blocs des modes1/2 sont

    high=x+h+y, low=h+y,

et celles des modes3/4 sont

    high=h+2y, low=x+h.

Les produits de probabilités des trois classes sont

    R_x=x^4/[(x+h+y)^2(x+h)^2],
    R_1=1/[(x+h+y)(h+y)(h+2y)(x+h)],
    R_y=y^4/[(x+h+y)(h+y)(h+2y)^2].                   (BF.11)

Lorsque h=0, R_1 est une expression auxiliaire, sans label correspondant.
Les équations R_x=R_1=R_y équivalent à

    (x+h)y^4=h+2y,
    x^4(h+y)(h+2y)=(x+h)(x+h+y).                     (BF.12)

La première donne x=N(y)/y^4. Substituer dans la seconde et diviser
par le facteur positif h+2y donne précisément BF.4.

Pour h>=1, N(1)=2 et N(2)=4-15h<0 ; N'(y)=2-4hy^3<0 pour y>=1.
D'où une unique racine rho dans (1,2). Sur [1,rho), le membre gauche
N(y)^4(h+y) de BF.4 a pour dérivée N(y)^3 fois

    4N'(y)(h+y)+N(y)=9h+10y-16h²y³-17hy^4<0.

La dernière inégalité suit de 16h²y³>=16h et17hy^4>=17y. Le membre droit
y^8(h+2y+y^5) est strictement croissant. En y=1, la différence vaut
16(h+1)-(h+3)=15h+13>0 ; en rho, elle est strictement négative.
Cela prouve l'existence et l'unicité de la solution annoncée.
Pour h=0, BF.4 se simplifie en y^8+2y^4=16 et donne BF.6.

À cette solution, les produits BF.11 sont tous égaux à S_q. Le témoin
primal normalise ces poids dans chaque bloc. Pour la borne opposée,
utiliser les mêmes poids positifs dans le dual entropique : la moyenne
pondérée des log R_i vaut exactement log S_q. Primal et dual coïncident,
d'où l'optimalité réelle exacte S_q pour chaque calendrier BF.2. Ce
calcul n'emploie ni solveur flottant ni énumération de noyaux.

Pour relier explicitement ce témoin au quotient, poser s=y et r=xy.
Les deux identités BF.12 équivalent aux équations stationnaires de f_0 :

    r=s(h+s)(r^4-1),
    h+2s-hs^4-rs^3=0.                                (BF.13)

Elles donnent un point strictement positif. La symétrie (12)(34) implique
que la stationnarité dans les deux arguments communs est la stationnarité
dans les quatre modes. Dans les variables de probabilités, la concavité
donne alors un maximum global. Cela établit BF.3 et son maximum intérieur.
Cette seconde vérification est indépendante de l'expression logarithmique
du dual. La première équation impose r>1 ; on a déjà s>1.

On ne peut avoir r=s : la première équation donnerait
(h+r)(r^4-1)=1, et la seconde, après substitution, donnerait
(r-1)(r^4+1)=0, en contradiction avec r>1. L'inégalité stricte requise
dans BF.10 est ainsi justifiée.

## 5. Exclusion stricte des triples égaux

Soit A dans BF.8, et soit A' son image par l'échange des modes1 et2.
Le tenseur moyen (A+A')/2 a les deux triples distincts134 et234. Dans
BF.7, ses paramètres sont

    w=a_1, u=v=(a_2+a_3+1)/2.

Les coefficients peuvent être demi-entiers ; cela est permis pour la
comparaison convexe, et BF.9 reste valide. La convexité donne

    nu(A)>=nu((A+A')/2)>=L_q.                          (BF.14)

Si a_1>0, la seconde inégalité est stricte par BF.10. Il reste à exclure
une égalité quand a_1=0. Au tuple positif (r,r,s,s) construit ci-dessus,
les deux formes A et A' ont même valeur, car leurs deux premiers arguments
sont égaux. Cette valeur est celle du tenseur moyen, donc L_q. Si nu(A)=L_q,
ce tuple devrait aussi être stationnaire pour A.

Écrire sa forme avec les quatre rapports libres r_1,...,r_4. Le numérateur
est le polynôme en monômes correspondant à BF.8 et à deux triples234.
Au tuple (r,r,s,s), la différence des dérivées par rapport à r_1 et r_2
vaut

    2s(1-s)/sqrt[(1+r^4)(1+s^4)].                     (BF.15)

Les contributions dérivées du dénominateur se compensent, puisque
r_1=r_2. Comme s>1, cette différence est non nulle, contradiction.
Ainsi toute la branche des triples égaux est strictement sous-optimale.
Cela termine la preuve des minimiseurs décrits dans BF.1.

## 6. Orbites, ressources et limite de la conclusion

Dans BF.2, les deux triples distinguent intrinsèquement la paire des modes
qu'ils omettent. Toute permutation de modes qui conserve un tenseur orienté
préserve donc cette paire et sa complémentaire. Son action sur les paires
croisées ne peut qu'échanger u et v. Réciproquement, échanger les modes1 et2
réalise cet échange. Il y a floor((q-1)/2)+1 paires non ordonnées d'entiers
non négatifs de somme q-1.

Les marges étant q et q+1 distinctes, un échange des deux états d'un mode
est annulé lors du retour à l'orientation canonique du grand bloc. Il ne
crée donc aucune identification supplémentaire entre les paramètres u,v.
Pour n=7, les deux possibilités {u,v}={0,2} et {1,1} ont des supports5
et7, ce qui retrouve l'égalité analytique de la boucle treize. Pour n=5,
il n'y a qu'une orbite. Pour n=3, BF.6 retrouve le problème déjà résolu
à trois labels.

Le même encodeur déterministe choisit le premier bloc du label préparé.
À chaque tour, les probabilités BF.11 sont obtenues en normalisant les
poids dans le bloc courant ; l'état suivant est le bloc du label émis
au prochain tour. La sortie modulaire ajoute l'action courante. Le temps
reste externe, aucune mémoire supplémentaire n'est requise, et le même
modèle couvre toutes les préparations et politiques par la bijection causale.

La présente preuve porte seulement sur les marges équilibrées et les
couches2/3. Exclure les autres marges et les autres couches est une tâche
mathématique distincte ; aucune extrapolation des cas finis n'est employée
pour la considérer accomplie ici.
