# Trois tours binaires : équilibrage exact d'une famille et réduction scalaire

10 octobre 2026. Preuve analytique de la boucle douze. Les résultats
ci-dessous établissent l'équilibrage et la valeur de la famille définie.
Son optimalité globale, sans supposer la forme des concurrents, est prouvée
séparément dans `binary_three_round_corners.md`. Les anciens certificats
n=5 et n=7 restent des contrôles finis indépendants. Aucune nouveauté
ni formalisation compilée annoncée.

## 1. Contrat, tenseurs et famille

Le contrat robuste est celui de `preparation_robust_encoding.md` : un même
encodeur E lit une préparation i et transmet un des deux états comptés ;
un même transducteur réalise trois émissions avec mises à jour de ces
états. Horloge externe, aléas frais, aucune graine persistante extérieure.
Le même E et les mêmes noyaux couvrent toutes les préparations p via E#p
et toutes les politiques modulaires ; l'action précède l'observation.
Le succès est le minimum des probabilités de reproduire i^3 et l'erreur
TV minimax vaut un moins ce succès.

La forme normale produit trois partitions en deux blocs. Pour n=2q+1,
q>=1, leur incidence est un tenseur entier non négatif A de format2x2x2,
de somme n. À calendrier fixé, le succès optimal est Lambda(A)^(-3), où

    Lambda(A)=max_(x,y,z>=0; sum x_i^3=sum y_i^3=sum z_i^3=1)
                    sum_(i,j,k) A_ijk*x_i*y_j*z_k.        (BT.1)

Cette convention équivaut à celle de `partition_hypergraph_bridge.md` :
au maximum global, les trois parties portent chacune un tiers de la
masse cubique. Le calcul à calendrier fixé relève du théorème connu de
pondération normale, non d'une nouvelle réduction spectrale.

Définir la famille A(a_1,a_2,a_3), a_i entiers non négatifs,

    A_000=A_111=0,
    A_(e_i)=a_i, A_(1-e_i)=a_i+1,
    a_1+a_2+a_3=q-1.                                    (BT.2)

Chaque marge de coordinate0 vaut q et celle de coordinate1 vaut q+1.
Les trois cellules complémentaires de poids a_i+1 sont toujours présentes ;
elles rendent l'hypergraphe connexe, y compris si certains a_i sont nuls.

## 2. Équilibrage entier dans toute la famille

**Proposition BT.1.** Parmi les tenseurs (BT.2), un minimum global de
Lambda est obtenu lorsque les a_i diffèrent d'au plus un. Tous les
triplets ainsi équilibrés ont la même valeur.

Preuve. Lambda est convexe en a : c'est le maximum de fonctions affines
de a sur un domaine de vecteurs indépendant de a. Permuter les trois
tours permute les a_i et conserve Lambda. Si a_i-a_j=k>=2, le triplet
obtenu en diminuant a_i de un et en augmentant a_j de un est

    a'=(1-1/k)*a+(1/k)*swap_(i,j)(a).

Il est entier, non négatif, de même somme ; convexité et invariance
donnent Lambda(a')<=Lambda(a). Itérer réduit strictement la somme des
carrés des a_i jusqu'à leur équilibre. L'orbite des triplets équilibrés
est unique sous permutations, ce qui prouve la dernière assertion.
Cette preuve de convexité seule ne donne pas la rigidité. Le lemme BI.1
de `binary_three_round_rigidity.md` rend les transferts stricts et prouve
que tous les minimiseurs sont équilibrés.

La même moyenne sur toutes les permutations donne la relaxation interne

    Lambda(a)>=Lambda(h,h,h), h=(q-1)/3.                 (BT.3)

Le membre de droite autorise h réel. Il ne constitue une construction
entière que si q est congru à1 modulo3. Cette relaxation interne ne doit
pas être confondue avec une minoration globale déjà démontrée sur tous A.

## 3. Unicité du vecteur positif et symétries

L'hypergraphe connexe de (BT.2) possède un maximiseur strictement positif,
par l'argument du support de `partition_hypergraph_bridge.md`. Dans la
normalisation globale sum_v X_v^3=1, ses équations sont

    Lambda*X_v^2=sum_(e contenant v) multiplicity(e)*prod_(u in e\{v}) X_u.

Le vecteur positif normalisé est unique. En effet, pour deux vecteurs
positifs X,Y associés à Lambda, prendre R=max_v X_v/Y_v. Au sommet où
ce maximum est atteint, les équations imposent l'égalité dans la majoration
par R^2 de chacun des produits positifs. Les deux autres sommets de toute
arête incidente ont donc aussi le ratio R. La connexité propage ce ratio
à tous les sommets ; la normalisation force R=1. Si deux valeurs propres
possédaient des vecteurs positifs, appliquer les ratios maximum et minimum
dans les deux sens montrerait que leurs valeurs propres sont égales.

En sommant les équations multipliées par X_v dans chaque partie, on
obtient sum_(v dans une partie) X_v^3=1/3. Cela justifie BT.1 et permet
de transporter toute symétrie des tours vers les coordonnées du maximiseur.
En particulier, si a_2=a_3, les vecteurs des tours2 et3 sont identiques.

## 4. Formule scalaire pour chaque classe modulo3

Écrire le triplet équilibré sous la forme (a,b,b). Les trois cas sont

    q=3h+1 : a=b=h,                       h>=0 ;
    q=3h+2 : a=h+1,b=h,                   h>=0 ;
    q=3h+3 : a=h,b=h+1,                   h>=0.

Pour le tour exceptionnel, poser u=x_1/x_0 ; pour les deux autres,
v=y_1/y_0=z_1/z_0. Définir

    K(v)=2*b*v+(a+1)*v^2,
    J(v)=a+2*(b+1)*v.                                  (BT.4)

Ces deux fonctions sont positives pour v>0 dans tous les cas concernés,
y compris q=1. Alors

    Lambda= max_(u,v>0) [K(v)+u*J(v)] /
                   [(1+u^3)^(1/3)*(1+v^3)^(2/3)].

La maximisation en u est la dualité élémentaire entre les normes l3 et
l(3/2), ou se vérifie par différentiation. Elle donne u=sqrt(J/K), puis

    Lambda^(3/2)=max_(v>0) [K(v)^(3/2)+J(v)^(3/2)]/(1+v^3).  (BT.5)

Le maximum est intérieur et son point v est unique. Toute stationnarité
positive dans (u,v), avec y=z, donne la stationnarité dans les trois tours :
les deux dérivées individuelles des tours égaux sont identiques, et leur
somme est nulle. Elle produit donc un vecteur propre positif ; son unicité
prouvée au §3 exclut deux valeurs de v. L'existence découle du maximiseur
positif de BT.1. Ainsi la formule scalaire est un calcul exact, sans
présumer une unimodalité issue d'un tracé numérique.

L'équation du point critique unique est

    sqrt(K(v))*[b+(a+1)*v-b*v^3]
     +sqrt(J(v))*[(b+1)-a*v^2-(b+1)*v^3]=0.              (BT.6)

En notant U(v) et V(v) les deux crochets, on peut utiliser le polynôme

    K(v)*U(v)^2-J(v)*V(v)^2=0,                          (BT.7)

avec la condition de signe U(v)*V(v)<=0, pour ne pas importer les racines
étrangères créées par élévation au carré. Les radicaux positifs de BT.6
sont la définition privilégiée ; BT.7 n'a pas à lui seul une racine
positive unique. Le succès exact de cette famille équilibrée est

    s_family=(1+v^3)^2/[K(v)^(3/2)+J(v)^(3/2)]^2.        (BT.8)

La formule ferme la valeur optimale de la famille pour chaque q entier,
sans démontrer à elle seule son optimalité parmi toutes les incidences.

## 5. Classe symétrique et inégalité stricte interne

Lorsque q=3h+1, les trois vecteurs du maximiseur sont identiques. Poser
r=x_1/x_0. Alors

    Lambda=3*r*[h+(h+1)*r]/(1+r^3),
    h+2*(h+1)*r-2*h*r^3-(h+1)*r^4=0.                   (BT.9)

Cette dernière équation possède une unique racine positive, par le même
argument de Perron ; elle est strictement supérieure à un (le membre de
gauche vaut3h+2-2h-h-1=1 en r=1, et tend vers moins l'infini). Pour h=0,
r^3=2 et Lambda^3=4, donc le succès vaut1/4.

Pour tout q, la relaxation h=(q-1)/3 réelle possède aussi r>1 et fournit

    (q-1)+2*(q+2)*r-2*(q-1)*r^3-(q+2)*r^4=0.            (BT.10)

L'inégalité BT.3 est stricte si le triplet a n'est pas constant. En effet,
au vecteur symétrique du relâché, la valeur du polynôme A(a) ne dépend que
de sum a_i ; elle vaut donc exactement Lambda(h,h,h). Si BT.3 était une
égalité, ce vecteur positif maximiserait aussi A(a). Or la différence des
équations stationnaires des coordinate1 dans deux tours i,j, après
multiplication par leur coordonnée commune et suppression d'un facteur
positif commun, vaut

    (a_i-a_j)*r*(1-r).

Elle doit être nulle. Comme r>1, tous les a_i seraient égaux. Ainsi les
classes q non congrues à1 modulo3 ont un écart entier strict par rapport
à cette relaxation interne. Aucun taux asymptotique n'est déduit ici.

## 6. Identité pour les tenseurs à marges équilibrées

Cette identité situe la famille sans l'imposer aux concurrents. Supposer
seulement que chaque marge de coordinate0 d'un tenseur entier vaut q et
celle de coordinate1 vaut q+1. Poser x=A_000, y=A_111, a_i=A_(e_i),
b_i=A_(1-e_i). Les contraintes de marges donnent

    b_i=a_i+1+x-y pour chaque i,
    sum a_i=q-1-2x+y.                                  (BT.11)

Pour un même vecteur (u,v) à chacun des trois tours, u^3+v^3=1,
l'évaluation du tenseur est exactement

    (q-1)*u^2*v+(q+2)*u*v^2 +(u-v)^2*(x*u+y*v).          (BT.12)

La première partie est la valeur du relâché (a_i=(q-1)/3,x=y=0).
Évaluer en son vecteur positif, où v/u=r>1, donne une pénalité strictement
positive lorsque x+y>0. Cette pénalité seule ne suffit pas à exclure ces
cellules à l'optimum entier quand q n'est pas congru à1 modulo3 : il faut
la comparer à l'écart entier de la famille équilibrée. Ce maillon est
démontré séparément dans `binary_three_round_corners.md`.

## 7. Réalisateur et portée des deux cas déjà certifiés

Au maximiseur positif X de la famille choisie, donner à chacun des labels
d'une même cellule e la probabilité d'incidence

    b(v,e)=prod_(u in e)X_u / [Lambda*X_v^3].

Les équations de Perron normalisent chaque bloc ; la multiplicité est
comptée en répétant cette même probabilité pour chaque label de la cellule.
Le produit sur les trois incidences de chaque label vaut Lambda^(-3).
La première partition définit E, et chaque émission actualise l'état vers
le bloc du label émis au tour suivant. Cela réalise exactement BT.8 avec
deux états persistants et le contrat commun à toutes préparations.

Pour q=2, choisir (a,b,b)=(1,0,0). Pour q=3, choisir (0,1,1).
Les tenseurs sont les orbites gagnantes déjà certifiées exhaustivement
à n=5 et n=7 dans `experiments/round11_counterexamples/`. BT.8 fournit
maintenant leur valeur réelle exacte par une équation scalaire unique.
La preuve globale du fichier `binary_three_round_corners.md` étend
l'optimalité à tous q ; la présente formule seule ne suffirait pas. Les classes paires n=2q ont déjà
le succès q^(-3), par trois partitions égales en blocs de taille q.

## 8. Exclusion analytique des coins aux deux petits cas obstructifs

Cette section remplace la dépendance à une énumération exhaustive pour
les coins à q=2 et q=3. Elle suppose les marges équilibrées ; leur exclusion
préalable pour les autres tenseurs est un énoncé distinct. Une loi de bloc
utile ci-dessous s'obtient en donnant un poids positif w_e à CHAQUE label
de la cellule e, puis en divisant par la somme des poids du bloc. Les
multiplicités des cellules entrent donc dans ces dénominateurs. Le succès
d'un label est son poids cubé divisé par les trois sommes de ses blocs.

### q=2, n=5

BT.11 impose sum a_i=1-2x+y>=0. Ainsi, si x+y>0, on a toujours y>=1 :
c'est immédiat si x=0, et y>=2x-1>=1 si x>=1. Évaluer BT.12 au ratio
v/u=6/5. La contribution des coins est au moins celle de x=0,y=1,
donc tout tenseur à marges équilibrées avec un coin occupé satisfait

    nu(A)>=(2r+2r²+r³)/(1+r³)|_(r=6/5)=876/341.

Pour le candidat (a_1,a_2,a_3)=(1,0,0), les cellules non nulles et les
poids par label sont :

| Cellule | Multiplicité | Poids par label | Succès de chaque label |
|---|---:|---:|---:|
| 011 | 2 | 27 | 81/1352 |
| 100 | 1 | 20 | 125/2057 |
| 101,110 | 1 chacune | 24 | 144/2431 |

Les trois succès sont strictement supérieurs à 59/1000 : les différences
après produit croisé sont respectivement 1232,3637,571. Le pont à
calendrier fixé donne donc nu(candidat)^3<1000/59. Or

    59*876³-1000*341³=9240184>0.

Tous les coins sont ainsi strictement exclus pour q=2. La seule orbite
de triplets non négatifs de somme q-1=1 est équilibrée.

### q=3, n=7

Si x+y>0 et r>1, alors x+yr>=1. BT.12 est donc au moins sa valeur pour
x=1,y=0. Au ratio r=9/8, cela donne

    nu(A)>=(1+6r²)/(1+r³)|_(r=9/8)=4400/1241.

Pour le candidat de triplet (1,1,0), utiliser les poids suivants :

| Cellule | Multiplicité | Poids par label | Succès de chaque label |
|---|---:|---:|---:|
| 010,100 | 1 chacune | 30 | 4500/198989 |
| 011,101 | 2 chacune | 34 | 4913/218246 |
| 110 | 1 | 33 | 11979/531991 |

Tous les succès sont strictement supérieurs à 9/400 : les différences
après produit croisé sont 9099,986,3681. Donc nu(candidat)^3<400/9, tandis
que

    9*4400³-400*1241³=2159791600>0.

Cela exclut strictement tous les coins pour q=3. Le minimum parmi les
triplets de somme deux est donné par BT.1 ; cette section n'a pas besoin
d'une liste exhaustive des tenseurs ni d'un solveur. Les anciennes
exclusions machine demeurent une vérification indépendante des cas finis,
et non une hypothèse nécessaire à ces deux comparaisons analytiques.
