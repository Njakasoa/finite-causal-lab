# Écart entier variationnel : minorant, contrôles et limites singulières

10 octobre 2026, boucle seize, base `317b5de`. Note analytique de
contre-exemples et de relecture interne. Les identités rationnelles
complémentaires sont dans `../experiments/round16_counterexamples/`.
Aucune formalisation compilée, validation externe ou priorité n'est
annoncée. EC, ES, EL et les classifications binaires antérieures restent
les prémisses analytiques ; un certificat fini ne les remplace pas.

## 1. Contrat et notations

Le contrat robuste conserve UN encodeur et UN transducteur communs à
TOUTES les préparations et politiques adaptatives. Le label est lu une
fois à l'initialisation ; l'action précède l'émission i+u modulo n. Les
m états comprennent toute mémoire persistante avant et après émission ;
le temps est externe, sans graine ni registre auxiliaire persistant.
Les calendriers de la forme normale sont des tenseurs entiers A de masse
n=mq+r et format m^T. Leur succès optimisé est nu(A)^(-T), l'erreur TV
minimax un moins ce succès, dans la normalisation multilinéaire lT.

Fixer m,T>=2 et 0<r<m. Pour q assez grand, ES impose aux minimiseurs
les marges q/q+1 et les couches k,k+1, k=floor(Tr/m). Poser l=m-r et
noter lambda_q,z_q,p*_q les objets GH. EL donne

    q(z_q-1)->c>0, p*_q->p0=(1/m,...,1/m) par mode.

Le profil delta_v est le degré de couche k moins son degré GH d*_v(q).
Il appartient à un réseau fixe (1/L)Z, L=lcm(Tl,Tr), et sa somme est
nulle dans chaque mode. EC et EL donnent respectivement un écart
optimal <=C/q³ et un ensemble fini de profils centrés d'optima éventuels.
Le temps T reste fixé avant le passage à la limite.

## 2. Ordre inférieur strict dans toutes les classes obstructives

Supposer qu'au moins une divisibilité GH échoue. Un degré GH de couche
k est alors non entier, donc le degré entier correspondant d'un
minimiseur vérifie |delta_v|>=1/L. Au point p*_q, le gradient résiduel est

    g_(q,v)=(1-z_q)z_q^(k-T sigma_v)delta_v/T,

avec sigma_v=0 en bas et1 en haut. La direction tangente e_i-p* du mode
concerné a exactement cette dérivée, par Euler. Une borne uniforme de la
Hessienne par Hq sur un compact intérieur et le même Taylor que dans EL
impliquent

    nu(A)-lambda_q >= g_(q,v)²/(2Hq).

Le pas g_(q,v)/(Hq) est admissible pour q assez grand : au préalable
|delta_v|<=q+1 et z_q-1<1/q bornent g_(q,v), sans supposer la conclusion.
Comme q(z_q-1)->c>0, on obtient une constante c_->0 telle que

    c_-/q³ <= M_q-lambda_q <= C/q³.                   (VC.1)

Les constantes sont uniformes sur tous les q obstructifs assez grands
à m,T,r fixés. Aucun inverse de Hessienne ni hypothèse de connexité sur
le minimiseur ne sont nécessaires. Les classes où GH est atteint ont
au contraire un écart exactement nul.

## 3. Énergie locale et minoration universelle

Pour une suite centrale équilibrée à profil delta fixe et A_q/q->B,
les degrés limites de CHAQUE couche sont ceux prescrits par GH. Les
marges de B valent1. Sur l'espace tangent U des vecteurs de somme nulle
par mode, poser

    Q_B(x)=sum_e B_e sum_(v<w dans e)(x_v-x_w)²=x^t L_B x,
    Phi(B,delta)=sup_(x dans U)
      {-c delta.x/T-m Q_B(x)/(2T²)}.                  (VC.2)

La seconde identité élémentaire utile est

    Q_B(x)=T||x||²-sum_e B_e(sum_(v dans e)x_v)²
           <=T||x||².                               (VC.3)

Le Laplacien préserve U : la somme de ses coordonnées dans le mode t
vaut T fois la somme de x dans ce mode, moins la somme de x sur tous
les modes. Cette identité utilise les marges1 de B.

Le test p*_q+x/q² et Taylor donnent, pour tout x fixé, la valeur de
VC.2 dans la limite de q³(F_A-lambda_q). Par conséquent

    liminf q³(nu(A_q)-lambda_q)>=Phi(B,delta),         (VC.4)
    Phi(B,delta)>=c²||delta||²/(2mT).                 (VC.5)

Pour VC.5, choisir x=-c delta/m dans VC.2 et employer VC.3. L'inégalité
reste valable pour B déconnecté. Elle borne les profils potentiellement
minimisants et donne, après extraction des profils finis EL,
liminf q³(M_q-lambda_q)>=c²/(2mT L²) sur une classe obstructive.

Si B a un support connexe fournissant une courbure d'ordre q, le défaut
AM-GM global donne ||p_max-p*_q||=O(q^-2). Le Taylor est alors uniforme
sur tous les maximiseurs, et VC.4 devient une égalité. Cela s'applique
en particulier à B positif sur toutes les cellules dominantes du
point symétrique. Il n'est pas permis de remplacer cette hypothèse par
la seule annulation du noyau par delta : voir la section suivante.

## 4. Trois attaques concrètes contre des raccourcis

### 4.1 Profil borné, couches correctes, mais énergie infinie

Pour m=2,T=4, nommer une cellule par l'ensemble des modes hauts et poser

    A_13=q, A_24=q-1, A_124=A_234=1,

les autres cellules étant nulles. Pour tout q>=1, les marges valent q/q+1,
les couches sont2/3 et le profil est borné. La limite B a deux cellules
13 et24 de poids1, donc deux composantes. En notant e les écarts aux
sommets hauts, avec -e aux bas,

    e=(1/2,-1/2,1/2,-1/2).

Le vecteur tangent x=-delta appartient au noyau de L_B, mais
-c delta.x/T=1/8>0, puisque c=1/4. Ainsi Phi=+infini. VC.4 prouve

    q³(nu(A_q)-lambda_q)->+infini.

Un support central et un profil borné ne garantissent donc pas un écart
O(q^-3) pour TOUS les tenseurs réalisant ce profil. Cette borne ne vaut
que pour les optima ou pour des constructions supplémentaires prouvées.

### 4.2 Énergie finie au bord, mais valeur locale trop petite

Le contre-exemple de la note
[IV](integer_gap_variational_construction.md) a été contrôlé séparément.
Prendre m=4,T=3,r=2, q=3t+1, t>=1, et la somme directe de deux tenseurs
binaires de la famille BT. La première composante a triplet (t,t,t),
la seconde (t+1,t-1,t). La première atteint GH ; la seconde a profil
haut eta=(1,-1,0), profil bas -eta, de norme carrée4.

La norme d'une somme directe est le maximum des normes des composantes :
Hölder sur leurs masses de chaque mode donne la majoration et concentrer
les arguments sur la meilleure composante donne l'égalité. Le calcul
connecté binaire de la section5 donne donc une vraie constante27/320.
En revanche, l'énergie du tenseur limite m4 au point uniforme partagé
vaut27/640 : le coefficient m dans VC.2 double, à profil inchangé.
Le profil annule bien le noyau de chaque composante, donc Phi est finie.

C'est un contre-exemple exact à « VC.4 est une égalité dès que Phi est
finie ». Les déplacements macroscopiques dans les directions plates du
problème limite peuvent sélectionner la meilleure composante. VC.4 reste
valable ; la régularisation des faces utilisée dans IG évite ce raccourci.

### 4.3 Un vecteur du bon réseau n'est pas forcément réalisable

Toujours m2,T4, les deux triples ont une masse totale2. Si t_i compte
les triples omettant le mode i, alors t_i>=0 et sum_i t_i=2. Le profil
haut de la couche2 vaut e_i=t_i-1/2. Le vecteur

    e=(-3/2,1/2,1/2,1/2), delta_bas=-e,

appartient au bon réseau et satisfait les sommes tangentes nulles,
mais imposerait t=(-1,1,1,1). Il est impossible. La définition d'une
liste de profils doit donc inclure une vraie faisabilité entière ou
une graine, pas seulement des congruences et une borne euclidienne.
Cette difficulté est particulièrement visible lorsque la couche
supérieure garde une masse constante.

## 5. Contrôles rationnels issus des classifications exactes

Les calculs suivants utilisent les tenseurs optimaux déjà prouvés dans
BT/BI et BF/FG. Ils ne sont pas déduits d'un solveur flottant.

### m=2,T=3

Dans les classes q≡2 et0 modulo3, le profil haut est respectivement

    e=(2/3,-1/3,-1/3) ou son opposé ; delta_bas=-e.

Le tenseur limite B vaut1/3 sur les six cellules centrales ; son graphe
est connexe. Pour x dont la coordonnée haute du mode i vaut h_i et la
basse -h_i, on trouve exactement

    Q_B(x)=(10/3)||h||²+(2/3)(sum_i h_i)².

Ici c=3/8, et l'énergie devient -e.h/4-Q_B(x)/9. Son maximiseur est
h=-27e/80, donnant

    lim q³(M_q-lambda_q)=9/320 pour q≡0,2 mod3.       (VC.6)

La classe q≡1 atteint GH et donne0. Plus généralement, remplacer e par
eta=(1,-1,0) dans cette même famille connectée donne27/320, valeur
employée dans le contre-exemple de somme directe.

### m=2,T=4

Choisir parmi les optima FG les parts u,v qui diffèrent d'au plus un.
Leur limite B vaut1/2 sur les quatre paires croisées13,24,14,23 ; elle
est connexe. Le profil haut est e=(1/2,1/2,-1/2,-1/2), et c=1/4. Alors

    Q_B(x)=6||h||²+4h_1h_2+4h_3h_4,
    Phi=sup_h {-e.h/8-Q_B(x)/16}=1/128.              (VC.7)

Le maximiseur est h=-e/8. La valeur optimale de FG est indépendante du
partage u,v ; cette famille connexe calcule donc la constante de TOUS
les q. La limite déconnectée B_13=B_24=1 possède aussi la même énergie
pour ce profil e, contrairement au profil incompatible de la section4.1.
La norme limitée et le profil doivent être examinés ensemble.

### m=3,T=3,r=1

Ici k=1,a=3q-1,b=2,c=1/3. La couche supérieure est constituée de deux
cellules, chacune avec deux hauts et un bas. Il existe six cellules
possibles et exactement21 multisets de taille2. Le profil inférieur
est l'opposé de leur défaut supérieur par rapport à GH. Sa norme carrée
vaut2 si les modes bas diffèrent,4 si le mode bas est le même mais les
états bas diffèrent,6 si la cellule est doublée. Il y a respectivement
12,3,6 configurations. Ainsi VC.5 impose une constante au moins1/81.

Choisir les cellules supérieures (0,2,2),(2,0,2), avec états bas0/1 et
haut2. Le profil inférieur vaut -2/3 aux sommets (mode0,état0),
(mode1,état0),(mode2,état2), et1/3 aux six autres. La limite B de poids1
sur les cellules (2,0,0),(0,2,1),(1,1,2) a marges1 ; la somme de delta
sur chacune de ses cellules est nulle. Donc L_B delta=3 delta et

    Phi(B,delta)=1/81.                               (VC.8)

Une graine entière à q=1 est donnée par les cellules inférieures
(2,1,0),(1,2,1) et les deux supérieures précédentes, toutes de poids1.
Ajouter un nombre entier de copies de B conserve le profil et augmente
q d'autant. Des graines existent donc dans chaque classe arithmétique,
aussi grandes que demandé dans IG. La régularisation dense et IG.1,
avec cette graine, donnent la constante optimale1/81 pour tous les q
asymptotiquement. Ce dernier passage dépend du théorème général IG,
et non d'une égalité locale supposée pour cette limite déconnectée.

## 6. Relecture contradictoire du théorème général IG

[integer_gap_limit.md](integer_gap_limit.md) a été relu intégralement.
Aucun défaut n'a été identifié. Les points suivants sont nécessaires et
sont présents dans la preuve :

- le polytope fixe les degrés limites de CHAQUE couche, sans quoi ajouter
  D B ne conserverait pas le profil centré ;
- P0 rend entier le tenseur dense P0 B0, donc aussi ses degrés. Les
  parties fractionnaires de d*(q) sont fixes dans chaque classe q mod P0 ;
- la liste D_s impose une graine réelle de faisabilité entière. Une telle
  graine persiste par ajout de H=P0 B0 ; aucune saturation générale d'un
  semi-groupe n'est postulée ;
- pour une limite rationnelle B, écrire q-q0=jD+tP0 avec t dans un
  ensemble fini donne A_q=A0+tH+jDB=qB+O(1) sur TOUTE la classe ;
- lorsque Tr/m est entier, la couche supérieure bornée reste celle de
  la graine ; l'incrément dense n'y ajoute aucune masse ;
- le liminf utilise seulement les tests tangents fixés et reste valable
  sur les faces déconnectées, même avec Phi infini ;
- Phi((1-epsilon)B+epsilon B0,delta)<=Phi(B,delta)/(1-epsilon), puis la
  rationalisation dans la partie connectée, donnent le limsup global
  sans affirmer d'égalité locale sur une face plate.

La borne de liste R=2mT(C+1)/c² n'est pas circulaire : EL donne d'abord
une finitude non explicite ; extraction et VC.5 excluent définitivement
les profils de norme carrée supérieure à R, en contradiction avec EC.
La graine de chaque profil réellement optimal établit alors D_s non vide.
La semi-continuité inférieure de Phi, supremum de fonctions affines en B,
assure l'atteinte de son minimum sur le polytope compact. Le cas exact
T2,r=m/2 reste séparé aux endroits utilisant la connexité de B0.

Cette démonstration établit une caractérisation variationnelle ; elle
n'affirme ni une formule scalaire universelle, ni que tous les tenseurs
réalisant un même profil ont le même écart. Les exemples de la section4
interdisent précisément ces extensions.

## 7. Calcul fini et portée du certificat

Le générateur `../experiments/round16_counterexamples/build.py` a exécuté
UN calcul rationnel avec la bibliothèque standard, limité à590s et
terminé en0,00393s. Il archive trois contrôles principaux, deux contrôles
finis de frontières et un contrôle divergent, ainsi que les21 configurations
supérieures du cas m3,T3,r1. Les Laplaciens, gradients, directions tangentes,
valeurs et graines sont calculés en fractions exactes. Aucun optimiseur
spectral n'est importé ; les seuls flottants concernent la mesure de durée.

L'archive vérifie les identités quadratiques. Elle ne prouve pas EC/ES/IG,
ni l'optimalité spectrale finie à tous q. Un vérificateur distinct doit
recalculer ces identités indépendamment du générateur. Les sources et
empreintes sont conservées dans le manifeste ; aucun ancien certificat
ou fichier central n'a été modifié pour cette recherche.
