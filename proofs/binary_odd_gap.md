# Coefficient entier explicite à deux états et tout horizon impair

10 octobre 2026, boucle dix-sept, base abbcf1b. Preuve analytique avec
relecture contradictoire dans la même session ; aucune formalisation compilée,
expertise externe ou priorité annoncée. Les calculs finis sont des contrôles,
pas des prémisses de la preuve universelle.

## 1. Contrat et énoncé BO

Même contrat que IG : UN encodeur et UN transducteur pour TOUTES les
préparations et politiques adaptatives. Le label i est lu uniquement à
l'initialisation ; l'action précède l'observation i+u modulo n. Deux états
persistants comptent toute la mémoire avant et après émission ; horloge
externe, aucune graine persistante extérieure. La forme normale donne
M_q=min nu(A) sur les tenseurs entiers binaires de masse n=2q+1.
Le succès optimisé est s_q=M_q^(-T), l'erreur TV minimax est 1−s_q.
Les noyaux optimaux peuvent être réels ; les certificats combinatoires
ci-dessous ne sont pas des noyaux optimisés.

Fixer T=2k+1>=3. Pour q dans une classe modulo T, poser

    c=T/(T²−1), theta={k(q−k)/T}, s=T theta,
    v=T theta(1−theta), tau={k theta}, d=tau(1−tau).

**Théorème BO.1.** Lorsque theta>0,

    ell=T−4d/v>0,
    lim q³(M_q−lambda_q)=C=c² v/(2 ell).                 (BO.1)

La limite porte sur TOUS les q de la classe modulo T. Si theta=0,
GH est atteint exactement pour q>=k+1 et C=0. Comme gcd(k,T)=1,
cela équivaut à q≡k modulo T. Lambda_q est la relaxation GH à marges
entières, pas une relaxation de tous les noyaux supposée exacte.
Le théorème ne calcule pas M_q à q fini et ne classe pas les calendriers
optimaux finis. L'horizon T est fixé dans chaque limite.

En particulier, pour T=5 et les classes q=0,1,2,3,4 modulo5,

    C = (25/5472, 25/4288, 0, 25/4288, 25/5472).

Le coefficient de déficit relatif de succès à l'échelle q⁴, et celui
du déficit absolu à l'échelle q^(T+4), valent tous deux T C (IG.10).
Avec CG, le coefficient binaire est donc explicite pour tout T>=2 :
aux horizons pairs il vaut 0 si T≡2 modulo4, et 1/(8T²) si T≡0 modulo4.
Dans ces cas pairs, l'atteinte exacte éventuelle est celle précisée par CG.

## 2. Profils de couche et norme minimale

Pour q>=k+1, les couches GH sont k et k+1, de masses

    a=q−k, b=q+k+1.

Le degré haut de la couche k vaut d*=ka/T et son degré bas (k+1)a/T.
Son coefficient de q est k/T en haut et (k+1)/T en bas ; la couche
supérieure a les coefficients complémentaires. ES impose ces couches
et les marges q/q+1 à tous les minimiseurs éventuels. EL donne une
liste finie de profils centrés. Écrire

    delta_(t,high)=e_t, delta_(t,low)=−e_t,
    e_t=z_t−theta, z_t entier, somme_t z_t=s.

La somme des e_t est nulle. L'identité

    somme_t e_t² = v + somme_t z_t(z_t−1)

donne somme e²>=v. Chaque z(z−1) est un entier pair non négatif.
L'égalité exige exactement s coordonnées e=1−theta et T−s coordonnées
e=−theta. Tout autre profil a somme e²>=v+2. Noter I les s modes du
premier groupe. Jusqu'à permutation, il n'y a qu'un profil minimal.

Le cas theta=0 satisfait les deux divisibilités GH, car T divise a
puisque gcd(k,T)=1. Il est désormais écarté ; 1<=s<=T−1, v>0.

## 3. Minoration pour un profil minimal, sans symétrie des concurrents

Soit B dans le polytope P d'IG. Sa masse est1 dans CHAQUE couche.
Dans la couche inférieure, une cellule s'identifie à un k-sous-ensemble
S des tours. La variable entière J=|S intersect I| a moyenne k s/T=k theta,
par les degrés individuels de cette couche. La somme des delta sur cette
cellule est 2(J−k theta). Dans la couche supérieure, prendre le complément
de la cellule : on retrouve un k-sous-ensemble de mêmes degrés k/T et
la somme des delta est l'opposé de 2(J−k theta).

Pour toute variable entière J de moyenne mu, avec j=floor(mu),
(J−j)(J−j−1)>=0 donne

    Var(J)>={mu}(1−{mu}),

avec égalité exactement si J appartient à {j,j+1} presque sûrement.
Appliqué séparément aux deux couches, cela donne

    somme_cellules B_cell (somme_cell delta)² >= 8d,
    delta^t L_B delta <= 2T v−8d = 2v ell.             (BO.2)

Par IG.5, restreindre x au rayon de delta fournit

    Phi(B,delta)>=c² ||delta||^4/(4 delta^t L_B delta)
                 >=c² v/(2 ell).                    (BO.3)

Si le dénominateur est nul, Phi=+infini ; aucune inverse singulière
n'est utilisée dans cette minoration. Comme d<=1/4 et
v=s(T−s)/T>=(T−1)/T, ell>=T−1/v>0 pour T>=3.

## 4. Un tenseur rationnel qui atteint la borne quadratique

Poser mu=k theta, j=floor(mu). Le nombre d'intersections d'un k-ensemble
avec I appartient à l'intervalle entier

    max(0,k−(T−s)) <= J <= min(k,s).

La moyenne mu=k s/T est dans cet intervalle ; son plancher et son
plafond aussi. Donner probabilité 1−tau à J=j et tau à J=j+1,
puis, conditionnellement à J, distribuer uniformément la masse entre
les binom(s,J) binom(T−s,k−J) k-sous-ensembles correspondants.
Si tau=0, seul J=j est utilisé. Appeler cette loi D.
Elle vérifie, pour chaque mode t,

    P_D(t dans S)=k/T,

par E J/s=k/T dans I et (k−E J)/(T−s)=k/T ailleurs.
Définir B_S=D(S) dans la couche k et B_(S complément)=D(S) dans k+1.
Toutes les contraintes de CHAQUE couche sont donc satisfaites exactement.

Montrons que delta est propre, pas seulement que son quotient de Rayleigh
est correct. Sur le tangent U, écrire x_high=h, x_low=−h et
w_S=2 1_S−1. La forme d'IG.4 devient

    x^t L_B x = 2 h^t [T Id−E_D(w_S w_S^t)] h.        (BO.4)

Comme somme w_S=−1 et E w_S=−1/T, la matrice E(w w^t) envoie le
vecteur constant sur (1/T) fois lui-même. Elle est symétrique et
invariante par les permutations internes à I et I^c. Le sous-espace
des vecteurs constants dans chacun des deux groupes est invariant ;
sa droite orthogonale au vecteur constant est engendrée par e.
Donc e est un vecteur propre. Enfin

    e^t E(w w^t)e = E(2J−2k theta)² = 4d,

d'où L_B delta=ell delta. L'équation est dans tout U, pas seulement
sur un sous-espace de test. Elle donne delta dans l'image de L_B
puisque ell>0. IG.6 conclut Phi(B,delta)=c²v/(2ell), même si B est
déconnecté. Cette dernière phrase concerne l'énergie, pas la norme
de chaque suite entière convergeant vers B.

## 5. Exclusion stricte de tous les autres profils

IG.7 et ||delta||²=2 somme e² donnent, pour un profil non minimal,

    Phi(B,delta)>=c²(v+2)/(2T)>c²v/(2ell).             (BO.5)

Pour la stricte inégalité, il suffit de 4d(v+2)<2Tv. Comme 4d<=1,
il suffit de (2T−1)v>2, ce qui suit de
v>=(T−1)/T et T>=3. Cette étape exclut les profils non minimaux
sans supposer une optimalité locale des arrondis.

## 6. Graines entières et récupération dans toute la classe modulo T

Fixer un q0>=k+1 dans la classe voulue. Les degrés hauts de couche k sont

    d_t=floor(k(q0−k)/T)+1_(t dans I),

de somme k a ; chacun est dans [0,a] avec a=q0−k>=1. Pour construire
une matrice d'incidence à a lignes et T colonnes, parcourir les colonnes
et placer leurs d_t unités dans les lignes successives modulo a,
en CONTINUANT le compteur entre colonnes. Chaque colonne a d_t unités
distinctes ; la longueur totale k a donne exactement k unités par ligne.
Les lignes sont donc des cellules de couche k. Les répétitions de lignes
sont leurs multiplicités entières.

La couche supérieure a b=q0+k+1 lignes et degrés hauts q0+1−d_t.
Ils appartiennent à [0,b], leur somme est (k+1)b ; la même construction
donne k+1 unités par ligne. La somme des deux couches a marges q0/q0+1
et profil exactement delta. Ainsi chaque profil minimal a une vraie
graine, pas seulement des conditions de réseau. Si nécessaire choisir
q0>=4T pour satisfaire la convention D_s d'IG.

Pour obtenir T comme période suffisante de récupération, prendre H
formé des T rotations cycliques d'un k-ensemble consécutif, chacune
de multiplicité1, et de leurs compléments. Ses degrés de couche k sont
k en haut et k+1 en bas ; ses marges valent T. Il augmente donc q de T
sans changer delta. Aucun minimalisme de période supplémentaire n'est requis.

Régulariser B par B_epsilon=(1−epsilon)B+epsilon B0, epsilon rationnel
strictement positif fixé. B0 est uniforme sur les deux couches, donc
connexe et rationnel. Choisir D multiple de T tel que D B_epsilon soit
entier. Pour tout q≡q0 modulo T, q>=q0, écrire

    q−q0=uD+tT, 0<=t<D/T,
    A_q=A0+u D B_epsilon+tH.                          (BO.6)

Chaque A_q a exactement le profil delta et A_q/q→B_epsilon. IG.15
donne la limite Phi(B_epsilon,delta), puis IG.17 la convergence vers C
quand epsilon→0. On garde epsilon fixé avant de prendre q→infini.
Les limites d'optima, compactes par ES/EL, satisfont les minorations
BO.3/BO.5 ; toute sous-suite admet un profil fixe et une limite B.
Cela prouve BO.1 sur la classe complète modulo T, sans supposer qu'une
famille non régularisée atteint son énergie locale.

## 7. Structure éventuelle supplémentaire et portée

L'écart strict BO.5 et la finitude des profils EL imposent aussi à
TOUS les minimiseurs éventuels des degrés hauts de couche k égaux au
plancher ou au plafond de k(q−k)/T. Cela ne classe pas leurs cellules.
Pour toute limite B d'optima de profil minimal, BO.2 doit être une égalité :
sinon BO.3 donne une constante trop grande. Dans chaque couche, le
nombre d'indices dans I (ou dans le complément de la cellule supérieure)
se concentre donc sur les deux entiers voisins de k theta. Cette propriété
ne suffit pas, isolément, à assurer l'optimalité de n'importe quelle suite.

## 8. Contre-exemple : la variance minimale seule ne suffit pas

Prendre T=5, theta=3/5 et I={0,1,2}. Dans la loi D construite au §4,
chaque paire ayant un indice dans I a poids2/15, chaque paire ayant
deux indices dans I a poids1/15. Modifier ces poids de 1/30 par le
mouvement suivant, puis modifier aussi les cellules complémentaires :

    −{0,3}, −{1,2}, +{0,1}, +{2,3}.

Les degrés de chaque couche, la loi de J et sa variance4/25 sont
inchangés. Les 18 cellules restent strictement positives. Mais, en
coordonnées hautes, L_B e−(67/15)e=(-2/15,0,2/15,0,0). Le quotient
de Rayleigh est inchangé, tandis que e n'est plus propre. La solution
exacte de L_B h=e a pour coordonnées hautes

    h=(1004808,926778,836508,−1387347,−1380747)/10284761.

L'énergie vaut alors 3844575/658224704, strictement plus que 25/4288.
Le certificat `experiments/round17/archive/counterexample.json` vérifie
l'équation entière rationnelle par incidences de paires, séparément du
calculateur. Ce contre-exemple réfute la suffisance des seuls comptes
d'intersections pour l'optimalité quadratique. Il n'est pas une nouvelle
classification spectrale à q fini. Le §4 de BO vérifie justement
l'équation propre complète qui manque ici.

## 9. Antériorité et limites

Les outils de variance entière, symétrie des moments et énergie inverse
sont classiques. L'audit primaire est consigné dans literature/round17.md.
La seule cible de priorité possible est la formule d'écart tensoriel entier
avec ses contraintes opérationnelles et sa récupération. Aucun résultat
de nouveauté ou de percée majeure n'est déduit d'une recherche sans réponse.
