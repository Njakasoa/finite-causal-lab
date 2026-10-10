# Une famille infinie de covariances forcées

Boucle 20, 10 octobre 2026. Preuve analytique locale, avec contrôles rationnels
finis séparés dans `experiments/round20_family/`. Le passage aux constantes
asymptotiques dépend des théorèmes IG, ES et EL déjà présents. Aucune
formalisation compilée, nouveauté, priorité ou percée majeure n'est établie.

## FC.1 — Contrat et résultat

Le contrat est celui d'IG : UN encodeur et UN transducteur servent TOUTES les
préparations et TOUTES les politiques adaptatives. Seul l'encodeur lit le label
initial. L'action précède l'observation, qui vaut i+u modulo n pour la source.
Les m états comptent toute mémoire persistante avant et après émission ;
l'horloge est externe et aucune graine persistante extérieure n'est admise.
La forme normale utilise un tenseur entier de masse n, avec T modes.
M_q désigne son minimum de norme multilinéaire, lambda_q la relaxation GH ;
le succès optimisé vaut M_q^(-T). La présente famille fixe T=3.
Le polytope continu d'IG est noté 𝒫 ; P ci-dessous est une période entière.

**Théorème FC.** Pour tout entier r pair, r>=2, fixer

    T=3, m=2r+1, l=r+1, n=mq+r,
    q0=1+3r/2, g=gcd(r+2,6), P=3r(r+1)/g.

Dans toute la classe q=q0 modulo P :

1. les profils centrés de norme minimale sont uniques à symétries près et
   réalisables par des tenseurs entiers centraux ;
2. la variance scalaire minimale de AC est réalisable dans le polytope 𝒫 d'IG ;
3. AUCUNE distribution de ce profil et de cette variance ne satisfait
   l'équation propre de AC. L'obstruction provient d'un seul sommet marqué,
   indépendamment du choix des poids ;
4. la borne scalaire calculée au profil minimal est strictement inférieure
   au liminf de q^3(M_q−lambda_q) sur cette classe.

Le point 4 ne calcule pas la constante optimale, n'affirme pas que tous les
optima ont le profil minimal et ne classe pas les calendriers finis. IG donne
des limites dans ses sous-classes arithmétiques ; une limite unique sur toute
la classe modulo P n'est pas utilisée ici. Le cas r=2 est l'obstruction VO.
Les tailles de mémoire couvertes forment la famille infinie m=5,9,13,...,
avec trois tours fixés, et non un horizon croissant avec q.

## FC.2 — Critère combinatoire d'un sommet marqué

Reprendre AC et un profil d'arrondi binaire

    delta_v=epsilon_v−f_type(v), epsilon_v dans {0,1}.

Dans chaque couche j de masse positive, poser

    Omega_j=(T−j)f_L+j f_H.

Supposer 0<Omega_j<1 dans TOUTES ces couches. La condition scalaire
d'égalité dans AC force J_e=sum_(v dans e) epsilon_v à appartenir à {0,1}.
Si epsilon_v=1, toute cellule incidente à v a J_e>=1 : elle a donc J_e=1.
Ainsi, pour TOUT B réalisant la variance D de AC,

    R_v=(M_B delta)_v
       =sum_j d_v^(j)(B)(1−Omega_j)=:R0_v,            (FC.1)

où M_B=sum_e B_e 1_e 1_e^t. Les degrés par couche sont fixés dans 𝒫.
L'équation propre de AC demande au contraire

    R_v=(D/N)delta_v, N=||delta||^2.

**Critère.** Si un sommet marqué satisfait

    kappa_v=(D/N)(1−f_type(v))−R0_v !=0,              (FC.2)

aucun B de la face de variance minimale n'atteint AC. Ce test n'énumère
aucun tenseur, ne suppose aucune symétrie des poids et ne résout aucun
programme de faisabilité. La faisabilité de la face reste une question
distincte, traitée explicitement ci-dessous. Les seules hypothèses portant
sur les cellules sont l'intégralité de J et le fait qu'une cellule contient
au plus un sommet par mode.

L'hypothèse kappa_v!=0 est essentielle : FC.7 donne un profil à cinq états
où le même forçage J=1 a lieu, mais kappa_v=0 et AC est atteint.

## FC.3 — Fractions et classification de tous les profils minimaux

Pour les paramètres FC.1, k=1, h=r−1, les masses limites des couches 1 et 2
sont w_1=r+2 et w_2=r−1. À q fini, a=(r+2)q−r et b=(r−1)q+2r.
Leurs degrés GH de couche 1 sont

    d*_L=2a/(3l), d*_H=a/(3r).

À q0, 2a=3l^2+1 et a=3r(r/2+1)+2. Les fractions valent donc

    f_L=1/(3l), f_H=2/(3r).                          (FC.3)

Le passage q→q+P ajoute les entiers

    P u_L=2r(r+2)/g, P u_H=l(r+2)/g,
    u_L=2(r+2)/(3l), u_H=(r+2)/(3r).

Les fractions FC.3 restent ainsi constantes sur toute la classe annoncée.
Les deux degrés complémentaires de couche 2 valent 1−u_L et 1−u_H.

Pour tout profil entier central équilibré de cette classe, écrire
delta_L=z−f_L, delta_H=z−f_H, avec z entier. Les sommes nulles par mode
imposent sum_mode z=l f_L+r f_H=1. Les sommes globales séparées par type
imposent sum_L z=1 et sum_H z=2, car la masse haute de la couche 1 est a.
On obtient exactement

    ||delta||^2=N_min+sum_v z_v(z_v−1),
    N_min=3−1/(3l)−4/(3r)
         =(9r^2+4r−4)/(3r(r+1)).                    (FC.4)

Pour chaque entier z, z(z−1) est pair et non négatif. Donc N>=N_min,
avec égalité exactement quand chaque z vaut 0 ou 1. Chaque mode porte
alors un unique sommet marqué ; un seul de ces sommets est bas, les deux
autres sont hauts. À permutations des modes et des labels bas/hauts près,
appeler les modes A,B,C et fixer le profil suivant :

    A : un bas marqué, r bas non marqués, r hauts non marqués ;
    B,C : l bas non marqués, r−1 hauts non marqués, un haut marqué.

Il est unique à ces symétries près. Tout autre profil a N>=N_min+2.
Ce raisonnement classe tous les profils arithmétiques de norme minimale ;
FC.6 fournit leur faisabilité entière, sans l'inférer de l'arrondi seul.

## FC.4 — Défaut propre imposé et non nul

Noter v le bas marqué de A. Les sommes soustraites aux comptes J sont

    Omega_1=2f_L+f_H=(4r+2)/(3r(r+1)),
    Omega_2=f_L+2f_H=(5r+4)/(3r(r+1)).

Pour r>=2, elles appartiennent à (0,1) : les différences entre les
dénominateurs et les numérateurs sont respectivement
3r^2−r−2=(r−1)(3r+2) et 3r^2−2r−4>0. Ainsi FC.2 s'applique.

Poser

    D=(r+2)Omega_1(1−Omega_1)+(r−1)Omega_2(1−Omega_2),
    R0=u_L(1−Omega_1)+(1−u_L)(1−Omega_2).

Pour TOUT B de variance minimale, R_v=R0. Les développements exacts sont

    D=(27r^4+13r^3−36r^2−12r+8)/(9r^2(r+1)^2),
    R0=(9r^3+5r^2−10r−4)/(9r(r+1)^2).

Comme delta_v=1−f_L=(3r+2)/(3(r+1)), la différence imposée vaut

    kappa=(D/N_min)delta_v−R0
         =4(r+2)(r−1)/[3(r+1)(9r^2+4r−4)]>0.          (FC.5)

Par exemple r=2 redonne N_min=20/9, D=94/81, R0=34/81 et kappa=2/45.
La preuve de non-atteinte vaut pour tous les poids réels dans 𝒫, y compris
les poids non invariants par symétrie. Elle ne dit pas que la variance
minimale est impossible : le tableau suivant la réalise.

## FC.5 — Réalisation rationnelle de la face de variance minimale

Catégories dans A : A0={bas non marqués}, A1={bas marqué}, A2={hauts} ;
leurs tailles sont r,1,r. Dans B et C : B0={bas}, B1={hauts non marqués},
B2={haut marqué} ; leurs tailles sont l,r−1,1. Une ligne du tableau
désigne la catégorie A et la paire NON ordonnée des catégories B,C.
Distribuer uniformément la masse sur toutes les cellules de cette orbite.

| Couche | A | Paire B,C | Masse |
|---|---|---|---|
| 2 | 2 | 0,2 | 4(r−1)/(3r) |
| 2 | 2 | 0,1 | 2(r−2)(r−1)/(3r) |
| 1 | 2 | 0,0 | (r+2)/3 |
| 2 | 1 | 1,1 | (r−1)/(3l) |
| 1 | 1 | 0,1 | 2(r+2)/(3l) |
| 2 | 0 | 1,1 | r(r−1)/(3l) |
| 1 | 0 | 0,2 | 2(r+2)/(3r) |
| 1 | 0 | 0,1 | 2(r+2)(r^2−r−1)/(3rl) |

Toutes les masses sont non négatives pour r>=2 ; seule la deuxième est
nulle lorsque r=2. Chaque cellule du support a J=0 ou 1.
Les degrés de A1 sont u_L et 1−u_L. Ceux de A0 sont, après multiplication
par sa taille r, r u_L et r(1−u_L). Ceux de A2 sont r u_H et r(1−u_H).

Dans B et C, les deux modes ont le même degré par symétrie. Sur la catégorie
B2, la somme de leurs degrés est 2u_H en couche 1 et 2(1−u_H) en couche 2,
par les septième et première lignes. Sur B1, elle est 2(r−1)u_H en couche 1
et 2(r−1)(1−u_H) en couche 2. Par exemple la seconde identité vaut

    (r−2)(1−u_H)+2l(1−u_L)=2(r−1)(1−u_H).

Les degrés de B0 suivent des masses de couches r+2 et r−1, car un mode
contient exactement un sommet de chaque cellule. Leur total par couche
est donc l u_L et l(1−u_L). Le tableau appartient à 𝒫.
Dans chaque couche, la moyenne pondérée de S_e(delta)=J_e−Omega_j est
nulle par AC.1. Puisque J vaut 0 ou 1, sa variance est exactement
Omega_j(1−Omega_j). La variance totale est bien D. Il ne s'agit donc pas
d'une obstruction aux degrés, mais de l'échec de l'équation propre sur une
face non vide de variance minimale.

## FC.6 — Graine entière, incrément et ordre des limites

Poser p=r/2. À q0=3p+1, les degrés entiers de couche 1 sont :

    A : bas non marqués l, bas marqué l+1, hauts p+1 ;
    B,C : bas l, hauts non marqués p+1, haut marqué p+2.

Pour réaliser les incidences hautes de cette couche, prendre X=r(p+1)
colonnes dont le seul mode haut est A, puis X+1 dont le seul mode haut
est B et X+1 dont le seul mode haut est C. Leur nombre est a(q0)=3X+2.
Dans chaque mode, affecter les labels bas et hauts indépendamment selon
les degrés prescrits ; leurs totaux sont précisément les nombres de
positions de leur type. Cette affectation construit de vraies cellules.

Les degrés complémentaires de couche 2 sont :

    A : bas non marqués p, bas marqué p−1, hauts l ;
    B,C : bas p, hauts non marqués l, haut marqué l−1.

Prendre r l/2 colonnes hautes sur AB, autant sur AC, puis r l/2−1 sur BC.
Leurs incidences hautes sont r l dans A et r l−1 dans B,C ; leur masse
vaut b(q0). Les affectations de labels indépendantes réalisent exactement
les degrés. Toutes les prescriptions sont entières et non négatives,
y compris p−1=0 quand r=2. Les marges finales sont q0 pour les bas,
q0+1 pour les hauts. Le profil est celui de FC.3.

Pour l'incrément H_P, prescrire en couche 1 les degrés P u_L et P u_H
à chaque label du type correspondant, et en couche 2 leurs compléments
à P. Utiliser P(r+2)/3 singletons hauts de chaque mode en couche 1,
puis P(r−1)/3 exemplaires de chacune des paires AB,AC,BC en couche 2.
Ces nombres sont entiers : g divise r+2 et r(r−1)(r+1). L'affectation
indépendante des labels est de nouveau possible. H_P a masse mP,
toutes ses marges P et exactement les degrés limites multipliés par P.
A0+tH_P fournit donc une graine pour tout q=q0+tP, t>=0, avec profil fixe.
En particulier, on atteint des q>=2mT requis par la définition D_s d'IG.

Cette faisabilité entière ne suppose pas que la graine appartienne à la face
de variance minimale. Réciproquement, le tableau rationnel de FC.5 n'est
pas utilisé sans régularisation pour annoncer sa propre constante entière.
Pour une récupération éventuelle de son énergie, fixer d'abord epsilon>0
rationnel et B_epsilon=(1−epsilon)B+epsilon B0, choisir un entier D
multiple de P tel que DB_epsilon soit entier, puis appliquer la recette
IG.16 avec A0 et H_P. Prendre q→infini à epsilon fixé ; epsilon→0 ne vient
qu'ensuite. La présente preuve n'effectue aucun échange de limites.

## FC.7 — Séparation globale et limites des généralisations

Pour chaque r fixé, définir

    A_min=c^2 N_min^2/[2m(3N_min−D)],
    c=3r(r+1)/[2(2r+1)^2].

La valeur de c découle de IG : g_IG=3r(r+1)/(2r+1)^2 et V_IG=2.
On a N_min>=20/9 et D<3, car (r+2)Omega_1+(r−1)Omega_2=3.
Donc 3N_min>2D. La borne AC(N) est strictement croissante pour tout
N>=N_min. Chaque profil non minimal a ainsi la borne uniforme
AC(N_min+2)>A_min.

Pour le profil minimal, Phi est semi-continue inférieure sur 𝒫 compact et
possède un minimum fini (B0 donne une énergie finie). Si ce minimum valait
A_min, les deux conditions d'égalité d'AC seraient satisfaites, en
contradiction avec FC.5. Il existe donc e_r>0 tel que

    min_(B dans 𝒫) Phi(B,delta_min)>=A_min+e_r.

Tous les profils minimaux donnent le même minimum par symétries. Les autres
profils ont un écart au moins AC(N_min+2)−A_min>0. IG.13 et ES/EL donnent
alors, sur toute la classe q=q0 modulo P,

    liminf q^3(M_q−lambda_q)
      >=A_min+min(e_r, AC(N_min+2)−A_min)>A_min.         (FC.6)

La justification peut utiliser les sous-classes en nombre fini modulo
lcm(P,P0), où P0 est la période suffisante d'IG. La formule explicite
quantitative de `quantitative_covariance_gap.md`, lorsqu'elle est relue,
remplace l'argument de compacité ; FC.6 n'en dépend pas.

Trois contrôles négatifs sont conservés.

1. Étendre FC.3 aux r impairs échoue avant toute covariance : l=r+1 est
   pair et 2a=1 modulo 3l est impossible. La formule q0=1+3r/2 n'est
   alors pas un entier. Aucun échec propre universel n'en est conclu.
2. Pour m=5,T=3,r=2,q=2 modulo 9, prendre dans CHAQUE mode un bas marqué :
   delta=(-1/3,-1/3,2/3,0,0). Alors N=2, Omega_1=2/3, Omega_2=1/3,
   D=10/9. Chaque bas marqué force encore J=1 sur la face, mais
   R0=10/27=(D/N)(2/3), donc kappa=0. Une loi propre de cette face est
   obtenue en répartissant uniformément les masses 4/3,8/3,2/3,1/3 sur
   les classes (j,J)=(1,0),(1,1),(2,0),(2,1). Les degrés et l'équation
   propre sont vérifiés exactement dans l'archive locale. Ainsi la présence
   d'un sommet marqué forcé ne suffit pas, et toutes les classes q d'un
   même triplet (m,T,r) ne sont pas obstructives.
3. Dans le témoin précédent, ajouter 1/180 aux cellules (0,2,3) et (1,0,3),
   puis le soustraire aux cellules (0,0,3) et (1,2,3). Les labels bas sont
   0,1,2, le bas marqué est 2 et les labels hauts sont 3,4. Les deux labels
   0 et 1 ont le même delta. Cet échange conserve chaque degré de CHAQUE
   couche et la variance D=10/9, mais crée un résidu propre 1/180 au sommet
   (mode A,label 0). L'archive `mutations.json` conserve les quatre poids
   avant et après. Une variance minimale réalisable n'impose donc pas que
   chacune de ses réalisations satisfasse l'équation propre.

Les contrôles finis du constructeur et du vérificateur distinct évaluent
FC.3–5, la face, les graines, les incréments et le contrôle négatif pour
des valeurs explicites de r. Ils ne démontrent pas la quantification sur
une infinité de r : celle-ci repose sur les identités analytiques ci-dessus.

