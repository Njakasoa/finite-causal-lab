# Limite générale de l’écart entier : profils et énergie de Laplacien

10 octobre 2026, boucle seize, base317b5de. Preuve analytique relue intégralement
par plusieurs sous-agents dans cette session. Aucun solveur flottant ni certificat fini n’est
utilisé comme prémisse ; aucune formalisation compilée ni priorité établie.

## 1. Contrat et paramètres

UN encodeur et UN transducteur servent TOUTES les préparations et
politiques adaptatives. Le label est lu uniquement à l’initialisation ;
l’action précède l’observation, interface i+u modulo n. Les m états
comptent toute mémoire persistante avant et après émission ; le temps
est externe et aucune graine extérieure ne persiste. La forme normale
donne un tenseur entier non négatif A de format m^T et masse n.
Sa norme multilinéaire lT est nu(A), son succès optimisé nu(A)^(-T),
et son erreur TV minimax un moins ce succès. Les probabilités optimales
peuvent être réelles ; des approximants rationnels existent.

Fixer m,T>=2, 0<r<m, puis n=mq+r, q entier tendant vers l’infini.
Écrire M_q=min_entier nu(A) et lambda_q pour la relaxation GH à marges
entières. Toutes les constantes et périodes dépendent de m,T,r fixés.
Aucun horizon croissant avec q n’est inclus.

Notations stabilisées de GH, EC, ES et EL :

    l=m−r, k=floor(Tr/m), h=Tr−km, beta=h/m,
    a(q)=(m−h)q+r(k+1−T), b(q)=h q+r(T−k),
    p=r/m, g=Tp(1−p), V=T²p(1−p)−beta(1−beta), c=g/V>0.

Le point de GH en coordonnées probabilistes est p*_q, avec coordonnées
1/(l+r z_q^T) en bas, z_q^T/(l+r z_q^T) en haut. EL donne
q(z_q−1)→c et p*_q→p0=(1/m,...,1/m) dans chaque mode.
Les degrés GH de couche k sont

    d*_v(q)=(T−k)a(q)/(Tl) si v est bas,
             k a(q)/(Tr) si v est haut.

Noter u_v le coefficient de q dans cette fonction affine. La couche
k+1 a degré limite 1−u_v. Les profils CENTRÉS sont

    delta_v=d_v^(k)(A)−d*_v(q).

Ils ont somme nulle dans chaque mode. Le support central et les marges
q/q+1 ne sont pas présupposés pour les concurrents globaux : ES les
impose à TOUS les minimiseurs pour q assez grand, puis EL borne leurs
profils centrés. Les résultats ci-dessous s’appuient sur ces théorèmes.

## 2. Polytope continu, période et liste finie de profils

E_j désigne les cellules de couche j et M_j=|E_j|.
Définir le polytope rationnel compact

    P={B>=0 : support(B) dans E_k union E_(k+1),
       d_v^(k)(B)=u_v, d_v^(k+1)(B)=1−u_v pour chaque v}.

Chaque B a toutes ses marges égales à1 et masse m. Il faut fixer les
degrés de CHAQUE couche : ne garder que les marges totales serait faux.
Le point symétrique B0 vaut (m−h)/M_k sur E_k et h/M_(k+1) sur
E_(k+1). Il appartient à P. Si h=0, toute la couche supérieure de P
est nulle ; B0 reste positif sur toutes les cellules de la couche k.
Sinon il est positif sur les deux couches.

Soit P0 le plus petit entier positif rendant H=P0 B0 entier. Par exemple,

    P0=lcm(M_k/gcd(M_k,m−h), M_(k+1)/gcd(M_(k+1),h)),       (IG.1)

avec gcd(M,0)=M. Chaque degré de H est entier ; P0 u_v est donc entier.
Le profil fractionnaire de d*(q) est constant dans une classe q mod P0.
Cette période suffisante n’est pas annoncée minimale.

Noter C la constante EXPLICITE EC.1 du majorant M_q−lambda_q<=C/q³,
et fixer

    L=lcm(Tl,Tr), R=2mT(C+1)/c².                           (IG.2)

Pour s dans {0,...,P0−1}, D_s est la liste des vecteurs delta tels que :

- delta appartient à (1/L)Z^(mT), ||delta||²<=R ;
- il existe un entier q0>=2mT, q0≡s mod P0, et un tenseur entier A0
  central à marges q0/q0+1, dont le profil centré est exactement delta.

La liste est FINIE. La deuxième condition est une faisabilité linéaire
entière après élimination des dénominateurs ; elle n’est pas un test
spectral. Une fois un témoin A0 connu, tous A0+jH, j>=0, ont le même
profil dans les paramètres q0+jP0. Cette preuve de persistance ne suppose
ni saturation générale des semi-groupes, ni intégralité d’un polytope.
Le caractère fini de D_s ne signifie pas que son énumération soit rapide.

Les résultats ci-dessous prouvent en particulier que D_s est non vide.
Le cas T=2,r=m/2 est déjà exactement GH pour tout q ; sa constante vaut0. Ici 0 appartient à chaque D_s et Phi(B,0)=0
pour tout B, donc IG.8 vaut directement sans connexité.
Dans le reste de la preuve on peut l’écarter lorsque la connexité de B0
est nécessaire : EC établit cette connexité dans tous les autres cas.

## 3. Énergie quadratique, y compris les matrices singulières

L’espace tangent est

    U={x dans R^(mT) : sum_i x_(t,i)=0 pour chaque mode t}.

Pour B dans P, définir le Laplacien par sa forme quadratique

    x^t L_B x=sum_e B_e sum_(v<w dans e)(x_v−x_w)².       (IG.3)

Chaque degré de B vaut1, donc

    x^t L_B x=T||x||²−sum_e B_e(sum_(v dans e)x_v)²
                <=T||x||².                              (IG.4)

L_B préserve U : sommer ses coordonnées dans un mode donne une
combinaison des sommes des autres modes, car toutes les marges valent1.
Il est positif semi-défini. Poser la valeur étendue

    Phi(B,delta)=sup_(x dans U) {
       −c delta·x/T − m x^t L_B x/(2T²)}.                (IG.5)

Elle vaut +infini si delta n’annule pas le noyau de L_B sur U ; sinon

    Phi(B,delta)=c²/(2m) delta^t (L_B|U)^dagger delta.    (IG.6)

Le symbole dagger désigne l’inverse sur l’image, nul sur le noyau.
IG.5 est la définition première et n’exige aucune continuité du
pseudoinverse. En particulier, IG.4 et l’optimisation dans la direction
de delta donnent

    Phi(B,delta)>=c²||delta||²/(2mT).                   (IG.7)

Les delta réalisables ont bien delta dans U. L’optimisation continue
inf_(B dans P) Phi(B,delta) est un programme de c-optimal design sous
contraintes linéaires, outil connu : Sagnol2011, théorème4.3, dans `literature/round16.md`.
Le résultat nouveau candidat concerne son identification à l’écart entier,
pas l’invention de l’énergie inverse ni de son optimisation conique.

## 4. Théorème et conséquences

**Théorème IG.1.** Pour chaque classe s mod P0, la limite existe et vaut

    lim_(q→infini, q≡s mod P0) q³(M_q−lambda_q)
       = C_s := min_(delta dans D_s) min_(B dans P) Phi(B,delta). (IG.8)

Le minimum en B est pris pour la valeur étendue ; il est atteint,
mais son réalisateur peut être déconnecté. IG.8 est une caractérisation
variationnelle finie, pas une formule fermée élémentaire ni une
classification des calendriers optimaux à q fini.

Dans la classe s, les conditions de divisibilité GH sont constantes
pour q assez grand, car les fractions des degrés de couche sont fixes.
Si elles sont satisfaites, C_s=0 et GH est atteint exactement. Sinon

    0<C_s<infini, M_q−lambda_q est équivalent à C_s/q³.  (IG.9)

La positivité peut aussi être obtenue directement par la perturbation
EL et la distance>=1/L d’au moins un degré GH à l’entier réalisé.
Aucune connexité d’un minimiseur n’est exigée.

Pour le succès robuste optimal s_q=M_q^(-T), dans une classe obstructive,

    q⁴(1−s_q/lambda_q^(-T))→T C_s,
    q^(T+4)(lambda_q^(-T)−s_q)→T C_s.                 (IG.10)

Cela résout l’existence d’un coefficient principal dans chaque classe
arithmétique, sans le calculer en forme fermée pour tous m,T,r.

## 5. Minoration par Taylor : aucune hypothèse de connexité

Soit une suite centrale équilibrée à profil delta FIXE et A_q/q→B.
Alors B appartient à P. Au point p*_q, la valeur est lambda_q et le
gradient résiduel vaut exactement

    g_(q,v)=(1−z_q) z_q^(k−T sigma_v) delta_v/T,
    q g_q→−c delta/T.                                 (IG.11)

Pour chaque x dans U fixé, p*_q+x/q² est admissible pour q assez grand.
La Hessienne, divisée par q, tend vers −m L_B/T² ; c’est la dérivée
seconde du monôme moyenne géométrique au point uniforme. Les dérivées
troisièmes sont O(q) sur un compact intérieur, car la masse est O(q).
Taylor donne donc

    q³[G_(A_q)(p*_q+x/q²)−lambda_q]
       →−c delta·x/T−m x^t L_B x/(2T²).               (IG.12)

La norme étant le maximum, prendre le supremum sur les x FIXÉS donne

    liminf q³(nu(A_q)−lambda_q)>=Phi(B,delta).          (IG.13)

Cela reste vrai si Phi vaut +infini. Il serait FAUX de transformer
IG.13 en égalité pour toute limite déconnectée, même si delta annule
son noyau. La note `integer_gap_variational_construction.md` contient un
contre-exemple où la
constante réelle est le double de Phi au point uniforme partagé.

## 6. Récupération pour une limite connectée

Supposer B positif sur toutes les cellules dominantes de B0. Son graphe
est connexe dans les cas non triviaux considérés. Si A_q/q→B, il existe
eta>0 tel que A_q contient au moins eta q copies de chacune de ces
cellules pour q assez grand. Le défaut AM–GM global EC.14–18 donne

    G_(A_q)(p)<=lambda_q+g_q·(p−p*_q)
                         −gamma q||p−p*_q||².        (IG.14)

Comme g_q=O(1/q), tout maximiseur satisfait ||p−p*_q||=O(q^-2).
La borne est globale et couvre le bord des simplexes. Taylor IG.12 est
alors uniforme sur les x=q²(p−p*_q) ainsi bornés. La Hessienne sur U
est définie positive en signe opposé ; l’énergie a un maximiseur fini.
On obtient

    q³(nu(A_q)−lambda_q)→Phi(B,delta).                 (IG.15)

Fixons un delta de D_s, avec son témoin A0 à q0, et B rationnel positif
sur les cellules dominantes. Choisir un entier D multiple de P0 tel que
DB soit entier. Écrire, pour tout q≡s mod P0 assez grand,

    q−q0=jD+tP0, 0<=t<D/P0,
    A_q=A0+tH+jDB.                                    (IG.16)

Les degrés par couche sont exactement ceux demandés : les incréments
ont degrés D u_v et P0 u_v dans la couche k, et leurs compléments dans
la couche supérieure. Ainsi A_q est entier, non négatif, central,
équilibré, de profil delta, et A_q=qB+O(1). IG.15 s’applique sur TOUTE
la classe q≡s, pas seulement sur une sous-suite supplémentaire.
Si h=0, la couche supérieure reste celle du témoin A0 ; aucun ajout
artificiel de masse proportionnelle à q n’est effectué dans cette couche.

## 7. Régularisation des faces et rationalisation

B↦Phi(B,delta) est convexe et semi-continue inférieure, car c’est un
supremum de fonctions affines continues de B. Elle atteint son minimum
sur le polytope compact P. Dans les cas non triviaux conservés après §2, le minimum est fini
grâce au point B0 connexe.
Pour un B de valeur finie et 0<epsilon<1, poser

    B_epsilon=(1−epsilon)B+epsilon B0.

Alors L_(B_epsilon)>=(1−epsilon)L_B, donc, par IG.5 et un changement
d’échelle du vecteur x,

    Phi(B_epsilon,delta)<=Phi(B,delta)/(1−epsilon).    (IG.17)

La semi-continuité inférieure donne l’autre sens à la limite ; l’énergie
converge. Chaque B_epsilon a une courbure strictement positive sur U.
Les points rationnels de P sont denses, par sa description rationnelle
ou par combinaisons rationnelles de ses sommets rationnels. En restant
près de B_epsilon, on conserve la positivité sur les cellules dominantes
et la continuité de l’inverse sur U. Par conséquent,

    inf_(B rationnel positif sur les cellules dominantes) Phi(B,delta)
         = min_(B dans P) Phi(B,delta).               (IG.18)

C’est ici que les faces déconnectées sont traitées : aucune formule
locale exacte sur une face plate n’est utilisée. Pour chaque epsilon
FIXE, IG.16 fournit la suite entière et IG.15 sa limite ; on prend
ensuite l’infimum en epsilon. Aucun échange de limites non justifié.

## 8. Passage des suites aux optima globaux

ES et EL donnent, pour tous les minimiseurs éventuels, support central,
marges équilibrées et un ensemble fini de profils delta. Les tenseurs
A_q/q vivent dans un compact. Considérer une sous-suite dans une classe s,
extraire un profil constant puis une limite B. Par IG.7, IG.13 et EC,

    c²||delta||²/(2mT)<=liminf q³(M_q−lambda_q)<=C

si la sous-suite est choisie pour sa limite d’écart. Les profils avec
||delta||²>R de IG.2 ne peuvent donc apparaître une infinité de fois.
Ils sont en nombre fini par EL ; ils disparaissent tous au-delà d’un seuil.
Tout profil optimal restant appartient à D_s, et D_s est non vide.

Pour toute sous-suite d’optima, on peut ainsi extraire un profil delta de
D_s et une limite B. IG.13 donne la borne inférieure de IG.8, en
particulier sur une sous-suite réalisant la limite inférieure globale.
Inversement, pour tout delta dans D_s et tout B rationnel intérieur,
IG.16–15 donnent des concurrents entiers dont la limite d’écart vaut
Phi(B,delta). Prendre IG.18 puis le minimum sur la liste finie D_s
donne la borne supérieure pour la limite supérieure globale. Elles
coïncident : IG.8 est démontré.

Si GH est atteint dans la classe, ses minimiseurs ont delta=0, donc ||delta||=0,
et constituent un témoin de D_s ; C_s=0. Sinon aucun delta=0
n’est réalisable. Chaque delta de D_s est dans (1/L)Z et non nul, donc
IG.7 donne C_s>=c²/(2mT L²)>0. IG.10 suit de lambda_q/q→1 et du
théorème des accroissements finis pour x^(-T).

## 9. Portée scientifique

La limite résulte de trois ingrédients distincts : stabilité entière ES,
profils discrets EL, puis perturbation concave et réalisation périodique.
L’énergie inverse, le c-optimal design et la périodicité de faisabilité
linéaire sont des outils connus. L’audit primaire doit déterminer si
leur combinaison et le théorème IG.8 ont des antécédents couvrants.
Aucune nouveauté ou importance majeure n’est conclue ici.

La formule admet des limites singulières et des optimiseurs multiples.
Elle ne dit pas que chaque famille de tenseurs au même profil a le
même écart ; les contre-exemples montrent le contraire. Ni un seuil
structural minimal, ni une classification finie des calendriers à tout q,
ni une formule scalaire universelle ne sont annoncés. Les constantes
peuvent être calculées par des certificats supplémentaires, distincts
à la fois de cette preuve analytique et d’une formalisation compilée.
