# Quitter la face de variance minimale : classification à profil fixé

Boucle21, 10 octobre2026. Preuve analytique locale ; nouveauté non établie.
Ce résultat distingue un profil fixé de l'optimum sur tous les profils.

## VP.1 — Contrat et polytope complet

Même contrat IG : un encodeur/transducteur commun à toutes préparations et
politiques, lecture du label seulement à l'initialisation, action avant
observation, m états persistants, horloge externe, sans graine extérieure.
Fixer m=3,T=2,r=1,n=3q+1 et q impair. Les deux états bas sont0,1 et le
haut est2. On a k=0,h=2,uL=1/2,uH=0 et c=2/3.

Tout B du polytope des degrés de CHAQUE couche est exactement

    B(rho)=[ [1/4+rho/2,1/4−rho/2,1/2],
             [1/4−rho/2,1/4+rho/2,1/2],
             [1/2,       1/2,       0 ] ],
    −1/2<=rho<=1/2.                                   (VP.1)

En effet la couche0 est le carré bas-bas de marges1/2 ; les quatre cellules
bas-haut/haut-bas sont imposées à1/2 et haut-haut est exclu. Il ne s'agit
pas d'une restriction aux concurrents symétriques : le transport2×2 à ces
marges possède exactement ce paramètre et est automatiquement symétrique.

Les profils centrés possibles pour q impair sont

    delta_A=(a,−a,0), delta_B=(b,−b,0), a,b entiers.

Toute paire d'entiers est réalisable pour tous q impairs assez grands :
avec d=(q−1)/2, choisir une table entière bas-bas de marges d±a,d±b,
non négatives dès d>=max(|a|,|b|), puis compléter les marges totales q
par les cellules bas-haut et haut-bas. Leurs valeurs sont (q+1)/2∓a
et (q+1)/2∓b, donc restent non négatives. La masse est3q+1.

## VP.2 — Classification exacte de l'énergie et de la variance

L'espace des vecteurs antisymétriques bas est invariant sous le Laplacien
biparti L=[[I,−B],[-B^t,I]]. Dans les deux coordonnées de mode,
sa matrice est [[1,−rho],[-rho,1]], avec poids métrique2. Delta appartient
à cet espace ; il est orthogonal aux autres sous-espaces invariants.
Comme |rho|<=1/2, son énergie inverse est finie et vaut

    E(rho)=2(a²+b²+2rho ab)/(1−rho²),
    V(rho)=2(a²+b²)+4rho ab.                           (VP.2)

Pour ab!=0, poser s=min(|a|,|b|), t=max(|a|,|b|)>0 et sigma=sgn(ab).
La face de variance minimale est le point rho_F=−sigma/2.
La minimisation de E donne

    rho*=−sigma min(s/t,1/2),
    E*=2t²                         si 2s<=t,
    E*=8(s²+t²−st)/3              si 2s>=t.          (VP.3)

Preuve : réduire à0<a<=b par permutations et changements de signe. L'identité

    E(rho)=2b²+2(a+rho b)²/(1−rho²)

donne le minimum2b² quand rho=−a/b est admissible. Sinon la dérivée a
le signe de (a+b rho)(b+a rho), positif sur rho>−1/2, d'où le bord gauche.
Les transformations ramènent aux autres signes. Les deux branches coïncident
quand2s=t. Aucun calcul flottant ou recherche de grille n'intervient.

Si0<s<t/2, l'optimum est STRICTEMENT hors de la face F, avec

    V(rho*)−V(rho_F)=2s(t−2s)>0,
    E(rho_F)−E*=2(t−2s)²/3>0.                         (VP.4)

Le mécanisme dépend donc de l'asymétrie des deux modes. Le seuil1/2 vient
de la contrainte complète du polytope, pas du cône arbitraire des matrices
positives. Si a=b=0, toutes les énergies sont nulles. Si un seul est nul,
V est constant sur tout P, donc F=P : rho*=0 minimise E mais il n'y a
aucune sortie d'une face propre. Ne pas étendre VP.4 à s=0.

## VP.3 — Contre-exemple entier concret et limite conditionnelle

Prendre a=1,b=3. Alors N=20, rho_F=−1/2, rho*=−1/3 et

    V_F=14, E_F=56/3, V*=16, E*=18.

À q0=7, une graine est

    A0=[[4,0,3],[2,0,5],[1,7,0]].

Ses marges valent7,7,8 dans chaque mode ; ses degrés bas-bas sont4,2 et6,0,
soit delta_A=(1,−1,0),delta_B=(3,−3,0) autour de d*=3.
L'incrément

    H2=[[1,0,1],[0,1,1],[1,1,0]]

ajoute2 à chaque marge et1 aux degrés bas-bas, préservant delta. Le candidat
B*=B(−1/3) est rationnel à dénominateur12 et positif sur toutes les cellules
centrales. Pour q impair assez grand, écrire q−7=12u+2v avec0<=v<6 et
prendre A_q=A0+vH2+12uB*. Cette recette a le profil fixé pour toute la classe
et A_q/q→B*. La condition de connexité utilisée par IG est satisfaite.
Pour la face F, B_F=B(−1/2) a dénominateur2 et le graphe biparti à six
sommets est connexe ; une récupération analogue utilise2B_F.

Définir ici le minimum contraint sur les tenseurs CENTRAUX à marges q/q+1
et au profil delta fixé. L'argument local IG.11–17 s'applique à ce problème
sans supposer que delta figure dans la liste tronquée D_s des optima globaux.
Il donne
le coefficient c²E*/(2m)=4/3. Imposer en plus une limite B∈F donne au
mieux112/81, strictement plus. Ce n'est PAS le coefficient global du problème
à trois états : pour q impair le profil minimal delta=0 est réalisable et
atteint la relaxation GH. Le contre-exemple réfute la restriction universelle
à F pour tout profil fixé, mais ne réfute pas cette restriction au profil
minimal ni pour un optimum entier global. Cette question plus forte reste ouverte.

## VP.4 — Une borne de mode et une condition linéaire d'égalité

Pour tout polytope biparti de marges1 (donc T=2), écrire delta=(u,v).
Le test x=(u,0), puis x=(0,v), dans la formule variationnelle donne

    E(B)>=max(||u||²,||v||²).                          (VP.5)

Si ||v||>=||u||, l'égalité E=||v||² a lieu exactement lorsque

    Bv=−u.                                           (VP.6)

La nécessité vient de la stationnarité du vecteur test (0,v), qui doit
être maximisant en cas d'égalité ; la suffisance vient de L(0,v)=delta.
Cela couvre aussi les matrices singulières et utilise la condition d'image.
La faisabilité de VP.6 se teste linéairement avec TOUS les degrés de couche.
Dans VP.1, l'équation devient rho b=−a et redonne la première branche.

Le lien avec une condition de moyenne conditionnelle et les couplages
martingales est classique en principe ; aucun théorème d'antériorité précis
n'est utilisé ici sans audit. Cette borne ne remplace pas l'identification
IG entre énergie et erreur opérationnelle.
