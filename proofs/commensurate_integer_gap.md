# Écart entier commensurable : constante principale fermée

10 octobre 2026. Boucle seize, base317b5de. Preuve analytique fondée sur
GH, ES et les lemmes IV de `integer_gap_variational_construction.md`.
Aucune formalisation compilée ni priorité scientifique établie. Le
calendrier combinatoire est explicite ; aucune exploration numérique
n'intervient dans la preuve.

## 1. Contrat et théorème

Le contrat robuste est inchangé : UN encodeur reçoit une préparation
parmi n labels et transmet un état parmi m ; UN transducteur commun à
TOUTES préparations et politiques adaptatives reçoit chaque action avant
son émission et met à jour son état. Le temps est externe, l'interface
est i+u modulo n et m compte toute mémoire persistante. Aucun registre
extérieur de préparation, historique ou aléa persistant n'est fourni.
La forme normale est un tenseur entier A de T partitions. Sa norme
multilinéaire lT est nu(A), son succès optimisé nu(A)^(-T).

Fixer m,T>=2 et 0<r<m en supposant

    k=Tr/m entier.                                  (CG.1)

On a 1<=k<=T-1. Poser

    rho=k(T-k-1)/T, D=floor(rho), f=rho-D,
    t=mf, j=Tf.                                     (CG.2)

Les nombres t,j sont des entiers : m rho=r(T-k-1) et T rho sont entiers.
Ainsi 0<=t<m, 0<=j<T et 0<=f<1.

Pour n=mq+r, noter M_q le minimum de nu sur tous les tenseurs entiers
de masse n et lambda_q le minimum GH sur les tenseurs réels à marges
entières. Les noyaux sont optimisés dans ces deux valeurs.

**Théorème CG.1.** Sous CG.1,

    lim_(q->infini) q³(M_q-lambda_q)
       = f(1-f)/(2T²).                               (CG.3)

La limite porte sur TOUS les entiers q, sans restriction de classe.
Si f=0, M_q=lambda_q exactement dès que les couches sont stabilisées.
Si f>0, la constante CG.3 est strictement positive. La formule de
l'erreur minimax reste un moins M_q^(-T) ; CG.3 est d'abord un résultat
sur la norme optimisée, non sur un choix arbitraire de poids.

Le cas f=0 n'affirme pas l'égalité pour les petits q où les couches GH
diffèrent de k,k+1. Le seuil exact de stabilisation est q>rho, soit
q>=D+1 pour les q entiers.

## 2. Minoration universelle de la constante

Quand Tr/m=k, le paramètre beta d'EL et IV vaut0. Les degrés GH de la
couche inférieure sont les mêmes pour TOUS les sommets :

    d*_(q,v)=q-rho, a_q=m(q-rho), b=r(T-k),
    q(z_q-1)->c=1/T.                                (CG.4)

Les degrés supérieurs GH valent rho sur les bas et rho+1 sur les hauts.
En effet, la moyenne haute exacte s'écrit

    Tr(q+1)/(mq+r)=k+k(T-k)/(Tq+k).

Elle appartient strictement à (k,k+1) si et seulement si q>rho.
Dans le régime stabilisé, si f=0 tous ces degrés sont entiers ; GH
construit alors un calendrier entier d'égalité. Cela traite ce cas.

Supposons maintenant f>0. Tout profil centré entier delta satisfait
delta_v dans f+Z et, dans chaque mode, sum_v delta_v=0. Écrire
delta_v=f+u_v, u_v entier. Comme u_v(u_v+1)>=0,

    sum_(v dans un mode)delta_v² >= m f(1-f),
    ||delta||² >= Tm f(1-f).                        (CG.5)

En effet, sum u_v=-mf et u_v²>=-u_v. L'égalité exige que u_v soit0
ou-1, avec exactement t=mf valeurs-1 dans chaque mode.

Pour toute limite dominante B du polytope P de IV, chaque degré vaut1.
Son laplacien vérifie

    h^t L_B h
      =sum_e B_e [T sum_(v dans e)h_v²-(sum_(v dans e)h_v)²]
      <=T||h||².                                    (CG.6)

Par la définition variationnelle IV.6 et H_B=(m/T²)L_B,

    Phi(B,delta)
      >=sup_(h dans U){-(c/T)delta dot h-(m/(2T))||h||²}
      =c²||delta||²/(2mT)
      >=f(1-f)/(2T²).                                (CG.7)

Cette minoration inclut les Hessiennes dégénérées et les valeurs infinies.

Pour les minimiseurs M_q, ES donne éventuellement le support central,
les marges q/q+1 et une liste finie de profils delta. Leurs tenseurs
divisés par q vivent dans un ensemble compact. Sur toute sous-suite,
on peut donc extraire un profil fixe et une limite B dans P. IV.8 puis
CG.7 donnent

    liminf_q q³(M_q-lambda_q)>=f(1-f)/(2T²).         (CG.8)

Il reste à construire un profil réalisable et un B qui atteignent CG.7.

## 3. Calendrier dominant à deux nombres imposés

Définir

    g=gcd(m,r), M=m/g, R=r/g, L=T/M,
    k=LR, tau=Mf.                                   (CG.9)

Les entiers M>=2 et R dans[1,M-1] sont premiers entre eux. CG.1 implique
M|T, donc L est entier. De plus

    rho=k-R(k+1)/M,
    tau = le résidu de -R(k+1) modulo M dans[0,M-1],
    t=g tau, j=L tau.                               (CG.10)

Les T modes sont indexés par (b,h), avec 0<=b<L et h dans Z/MZ.
Les m états sont indexés par (c,a), avec 0<=c<g et a dans Z/MZ.
Un état est HAUT lorsque 0<=a<R, indépendamment du mode ; les autres
sont bas. Chaque mode possède bien r=gR états hauts.

Poser I={0,...,tau-1}, vide si tau=0. Dans le mode (b,h), déclarer
NEGATIFS les états tels que

    a appartient à I+2h+epsilon_b modulo M.          (CG.11)

Ce groupe N_(b,h) comporte t=g tau états. Le décalage epsilon_b est0,
sauf si M est pair et tau impair ; dans ce cas epsilon_b=b modulo2.
Ce dernier choix est possible parce que L est alors pair : R est impair
et CG.10 donne

    tau = L+1 modulo2.                              (CG.12)

Construire B comme la somme de m lignes, une pour chaque (c,a), dont
l'état au mode (b,h) est

    (c,a+h modulo M).                                (CG.13)

Chaque mode voit chaque état exactement une fois, donc B est entier
et toutes ses marges valent1. Une ligne visite R états hauts dans chaque
bloc b, donc elle contient exactement k=LR indices hauts. Elle visite
aussi tau états négatifs dans chaque bloc : CG.11 devient
a-h-epsilon_b dans I, et h parcourt tout Z/MZ. Elle contient donc
exactement j=L tau indices négatifs. Ainsi B est porté à la fois sur

    nombre d'indices hauts = k,
    nombre d'indices négatifs = j.                  (CG.14)

En particulier B appartient au polytope dominant P de IV dans le cas
beta=0. La construction ne suppose pas B connexe.

## 4. Total des intersections et correction de parité

Noter x_(b,h)=|H_(b,h) intersection N_(b,h)|. Il nous faut

    sum_(b,h)x_(b,h)=Trf.                            (CG.15)

Dans chaque copie d'états, l'intersection est celle de {0,...,R-1}
avec I+2h+epsilon_b.

Si M est impair, h->2h est une permutation : la somme sur h des tailles
d'intersection vaut R tau pour chaque bloc b.

Si M est pair et tau pair, I contient tau/2 éléments de chaque parité.
Les décalages2h visitent chaque résidu pair exactement deux fois ; chaque état
haut appartient à exactement tau des ensembles I+2h. La somme vaut
encore R tau.

Si M est pair et tau impair, R est impair également. Les intervalles
{0,...,R-1} et I contiennent chacun un élément pair de plus qu'impair.
Le total d'intersection vaut R tau+1 lorsque epsilon_b=0 et R tau-1
lorsque epsilon_b=1. Par CG.12, L est pair ; les décalages alternés
annulent ces écarts. Dans les trois cas,

    sum_(b,h)x_(b,h)=g L R tau=Trf,

ce qui prouve CG.15. Les x_(b,h) ne sont pas nécessairement les deux
arrondis de rf ; aucune telle restriction n'est requise.

## 5. Profil minimal et valeur quadratique

Définir sur les états des différents modes

    delta_v=f-1_(v négatif).                         (CG.16)

Chaque mode possède t=mf négatifs, donc delta appartient à U et
||delta||²=Tm f(1-f). Par CG.14, chaque cellule positive de B vérifie

    sum_(v dans e)delta_v=Tf-j=0.

L'identité du laplacien et les degrés1 donnent donc

    L_B delta=T delta.                              (CG.17)

Ainsi delta est orthogonal au noyau de L_B et IV.6–7 donnent

    Phi(B,delta)=c²||delta||²/(2mT)
               =f(1-f)/(2T²).                      (CG.18)

Cela prouve l'atteinte de la borne quadratique, même si B est réductible.
On n'en déduit PAS une égalité asymptotique pour toute suite tendant
vers ce B : le contre-exemple IV.22 interdit cette inférence. La
régularisation de la section7 traitera précisément ce point.

## 6. Graine entière avec les degrés de couche prescrits

Fixer q dans le régime stabilisé avec q>=D+1. Demander les degrés

    lower_v=q-D-1_(v négatif),
    upper_v=D+sigma_v+1_(v négatif),                 (CG.19)

où sigma_v indique un état haut. Ils sont non négatifs, leur somme est
q+sigma_v et leur différence au degré GH inférieur q-D-f est CG.16.
Dans chaque mode, leurs sommes sont respectivement

    m(q-D)-t=a_q,      mD+r+t=b.

Les comptes hauts de la couche supérieure dans le mode t sont

    h_t=r(D+1)+x_t.

Ils sont compris entre0 et b, puisque les degrés bas sont non négatifs
et la masse totale de ce mode est b. On peut aussi contrôler explicitement
la borne haute : f>0 implique D<=T-k-2, donc
h_t<=r(D+2)<=r(T-k)=b. Par CG.15,

    sum_t h_t=Tr(D+1)+Trf=(k+1)b.                  (CG.20)

Construire une matrice binaire de b lignes et T colonnes, chaque ligne
ayant k+1 indices hauts et la colonne t en ayant h_t : parcourir
0,...,(k+1)b-1 modulo b et découper ce parcours en T segments successifs
de longueurs h_t. Chaque segment visite des lignes distinctes puisque
h_t<=b ; chaque ligne est visitée exactement k+1 fois au total.

Dans chaque mode, affecter aux occurrences hautes les états hauts avec
les multiplicités upper_v prescrites ; faire de même pour les occurrences
basses. Les sommes coïncident avec les nombres de places. Les états de
modes distincts n'imposent aucune contrainte supplémentaire. Cela réalise
un tenseur entier supérieur, entièrement dans la couche k+1.

La couche inférieure se construit exactement de la même façon, avec
a_q lignes de k indices hauts et les comptes hauts

    h'_t=r(q-D)-x_t,
    sum_t h'_t=Tr(q-D-f)=k a_q.                      (CG.21)

Les degrés lower_v sont non négatifs et totalisent a_q par mode,
donc 0<=h'_t<=a_q. Les fenêtres de colonnes modulo a_q puis l'affectation
des états réalisent toutes les multiplicités lower_v. Réunir les deux
couches donne une graine A0 de profil delta. Un choix suffisant est

    q0=D+1.                                         (CG.22)

Le choix q0=D+1 est déjà stabilisé et donne la masse inférieure compacte
a_(q0)=m(1-f). Les cellules répétées sont des labels distincts autorisés. Aucun
théorème supplémentaire de réalisation de marges n'est nécessaire.

## 7. Récupération connexe pour tous q et conclusion

Soit B0 le tenseur dominant uniforme de IV. Si f>0, on a T>=3 :
le seul cas commensurable T=2 a k=1 et rho=0. EC/EL assurent donc
que le support de B0 est connexe.

Pour epsilon rationnel dans(0,1), poser
B_epsilon=(1-epsilon)B+epsilon B0. Il est rationnel, connexe et dans P.
Choisir un entier J>=1 tel que J B_epsilon soit entier. Pour chaque
q>=q0, écrire q-q0=uJ+s, 0<=s<J, et poser

    A_q=A0+uJ B_epsilon+sB.                         (CG.23)

Ici B lui-même est ENTIER et possède chaque degré de couche inférieure
égal à1, aucun dans la couche supérieure. Tous les termes ajoutés ont
donc le bon incrément de marges et de degrés. A_q conserve exactement
le profil delta, sur TOUS les entiers q, et A_q/q->B_epsilon avec
erreur O(1/q). IV.12 donne

    q³[nu(A_q)-lambda_q] -> Phi(B_epsilon,delta).

La régularisation IV.17 et CG.18 impliquent

    Phi(B_epsilon,delta)<=f(1-f)/[2T²(1-epsilon)].

Comme M_q<=nu(A_q), prendre le limsup puis epsilon->0 donne la borne
supérieure correspondante à CG.8. Ensemble, elles prouvent CG.3.
Le passage epsilon->0 se fait APRES la limite q->infini ; aucune
estimation uniforme avec epsilon dépendant de q n'est supposée.

## 8. Portée exacte

Le théorème couvre tout m,T,r FIXÉ avec m|Tr. Il donne une constante
fermée pour l'écart à la relaxation GH, y compris les classes entières
obstructives f>0 ; elle ne varie pas avec q modulo une période.
Il ne classe pas tous les calendriers finis optimaux et ne donne pas
leur norme exacte à q fixé. Pour m qui ne divise pas Tr, la formule
variationnelle générale reste une question distincte de cette construction.

Tous les passages sont analytiques : minoration laplacienne, calendrier
cyclique, contrôle de parité, réalisation des deux couches et régularisation.
Aucun certificat fini n'est utilisé comme prémisse universelle et aucune
nouveauté autonome n'est déduite de la seule absence d'un antécédent trouvé.

