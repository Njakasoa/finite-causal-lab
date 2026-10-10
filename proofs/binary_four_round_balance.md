# Quatre tours binaires : toutes les marges optimales sont équilibrées

10 octobre 2026, boucle quatorze. Preuve analytique, indépendante d'une
énumération ou d'un solveur. Originalité non établie ; aucune formalisation
compilée. Les bornes de Collatz utilisées sont démontrées par AM–GM.

## 1. Contrat et énoncé

Même contrat robuste que `preparation_robust_encoding.md` : un encodeur
E lit une préparation parmi n labels et ne transmet que l'un de deux
états persistants. Un même transducteur sert toutes les préparations et
toutes les politiques adaptatives. L'action précède l'observation ;
l'interface est la réponse modulo n. Le temps est externe, les noyaux
dépendent du tour, sans registre de label ni aléa commun persistant gratuit.
Deux états sont comptés avant et après chacune des quatre émissions.

La forme normale donne un tenseur entier non négatif A sur {0,1}^4,
de masse n, et le succès du calendrier est nu(A)^(-4), où nu est la
norme multilinéaire l4 de GH.1. Les blocs vides ne sont pas exclus a priori.

**Théorème FB.1.** Pour tout n=2q+1, q>=1, chaque minimiseur entier
de nu possède, dans chaque mode, les marges q et q+1.

Cette conclusion porte sur les calendriers de la forme normale, sans
classifier tous les noyaux qui réalisent la même valeur. Le cas pair
reste élémentaire : pour n=2q, le minimum vaut q et ses minimiseurs
sont exactement les tenseurs dont toutes les marges valent q.

## 2. Candidat et majorant rationnel explicite

Pour q>=2, poser h=q−1 et choisir des entiers u,v>=0 de somme h.
Une cellule est désignée par l'ensemble des modes où son bit vaut1.
Construire le tenseur D suivant, les autres cellules étant nulles :

    D_{01}=1, D_{23}=0,
    D_{02}=D_{13}=u, D_{03}=D_{12}=v,
    D_{023}=D_{123}=1.                                  (FB.1)

La masse est 1+2h+2=2q+1. Ses marges valent q,q+1. Les deux sommets
hauts des modes0,1 ont un degré de triples égal à1 ; ceux des modes2,3
ont un degré de triples égal à2. Tous les autres degrés en découlent.

Pour un vecteur positif dont toutes les coordonnées basses valent1
et toutes les coordonnées hautes valent z>1, les rapports de Collatz
sont les quatre expressions suivantes :

    low modes0,1 : (q−1)z²+z³,
    low modes2,3 : q z²,
    high modes0,1 : q z^(-2)+z^(-1),
    high modes2,3 : (q−1)z^(-2)+2z^(-1).

Les première et quatrième dominent les deux autres. Ainsi

    nu(D)<=max{L,H},
    L=(q−1)z²+z³, H=(q−1)z^(-2)+2z^(-1).              (FB.2)

Justification autonome : pour des coordonnées positives X_v, noter
R le maximum de [sum_(e contenant v) D_e prod_(w≠v)X_w]/X_v³.
Pour tout tuple Y de vecteurs l4 unitaires, AM–GM sur chaque cellule donne

    F_D(Y)<= (1/4)sum_v Y_v⁴/X_v⁴ sum_(e contenant v)D_e prod_w X_w
           <= (R/4)sum_v Y_v⁴ = R.

Poser maintenant mu=q+1/2 et choisir

    z=(8q+3)/(8q+1),  K=mu+3/(8mu).                    (FB.3)

Ce choix donne STRICTEMENT L<K et H<K pour tout q>=2. Voici des
identités entières qui certifient ces deux inégalités sur l'ensemble
infini des q. Écrire t=q−2>=0, d=8q+1, e=8q+3 et w=2q+1.
Les dénominateurs étant positifs, les numérateurs des différences sont

    4w d³(K−L)
      =[2w²+3]d³−4w e²(qd+2)
      =469+3020t+2400t²+512t³ >0,

    4w e²(K−H)
      =[2w²+3]e²−4w d[(q+1)d+4]
      =433+332t+64t² >0.                               (FB.4)

Donc un candidat entier a norme strictement inférieure à K.
Ce calcul n'exige pas que D soit déjà démontré optimal.

## 3. Une marge non équilibrée impose une norme supérieure à K

Fixer les trois autres vecteurs à (2^(-1/4),2^(-1/4)). Optimiser le
quatrième par la dualité l4/l(4/3) donne, pour toute marge (d0,d1),

    nu(A)>= [(d0^(4/3)+d1^(4/3))/2]^(3/4).             (FB.5)

Leur somme vaut 2mu. Par convexité stricte, cette expression croît avec
leur demi-différence. Si les marges entières ne sont pas (q,q+1), cette
demi-différence est au moins3/2. Il suffit de traiter d0=mu−3/2,
d1=mu+3/2. Poser x=3/(2mu), avec 0<x<=1.

Pour p=4/3 et 0<=x<1, définir

    H_p(x)=[(1+x)^p+(1−x)^p]/2.

Sa dérivée quatrième est au moins p(p−1)(p−2)(p−3)=40/81,
car la moyenne de (1±x)^(-8/3) est au moins1 par convexité. Les
dérivées impaires initiales sont nulles. Intégrer quatre fois donne

    H_p(x)>=1+2x²/9+5x⁴/243.                           (FB.6)

D'autre part, la dérivée troisième de (1+y)^(4/3) est négative pour
y>=0. Taylor au second ordre donne

    (1+x²/6)^(4/3)<=1+2x²/9+x⁴/162.

Comme 5/243>1/162, FB.6 est strictement plus grand pour x>0.
La continuité étend la comparaison à x=1. Élever à la puissance3/4
puis multiplier par mu prouve

    nu(A)>mu(1+x²/6)=mu+3/(8mu)=K.                    (FB.7)

Cela contredit le majorant strict du candidat de la section2, pour
chaque q>=2. Toutes les marges d'un minimiseur sont donc équilibrées.

## 4. Trois labels et frontières

Pour q=1, un calendrier de quatre partitions en paire et singleton,
avec les trois comptes de paires (2,1,1), et des émissions uniformes
dans chaque bloc, donne succès au moins1/8. Sa norme est donc au plus
8^(1/4)=2^(3/4). Une marge déséquilibrée est (0,3), donc FB.5 impose
nu(A)>=3/2^(3/4). La comparaison est stricte puisque 8<9. Cela exclut
aussi tous les déséquilibres pour q=1, sans utiliser un optimum déjà connu.

Pour n pair, le tuple uniforme donne la borne q. L'égalité dans FB.5
force chaque marge (q,q). Réciproquement, ces marges et Collatz avec
X_v=1 donnent nu(A)<=q. Pour n<=2, le simulateur reproduit la source
exactement. Tous ces bords sont compatibles avec le contrat initial.

L'équilibre seul ne force pas le support dans les couches2/3. Cette
exclusion constitue une étape distincte, traitée dans les notes de la
même boucle ; aucune conclusion de ce type n'est supposée ici.
