# Réplication cyclique et rationalité de minima globaux

Boucle28, base19f1ee0. Dérivation root et contre-revue Sol6.1Max. Preuve
analytique ; aucune formalisation compilée ni nouveauté historique établie.

## 1. Contrat, paramètres et résultat

Conserver IG : UN encodeur et transducteur servent toutes préparations et
politiques adaptatives ; label lu seulement à l'initialisation, action avant
observation, m états persistants, temps externe, aucune graine extérieure.
Fixer m,T≥2,0<r<m et une classe CP de q. Les marges des DEUX couches sont
fixées. Écarter le cas T2,r=m/2, déjà de constante globale nulle. Poser
l=m−r, k=floor(Tr/m), h=Tr−km, fH={dH*}, fL={dL*}, et

    F_m(delta)=min_(B∈P_m) E_B(delta).

CP impose Tl fL et Tr fH entiers et K=l fL+r fH entier. La condition

    r fH entier                                             (RP.1)

équivaut donc à l fL entier. Sous RP.1, définir delta_id, identique dans
chaque mode, avec r fH charges hautes1−fH et les autres−fH, et l fL
charges basses1−fL et les autres−fL.

**RP — Théorème global.** Sous RP.1, delta_id est CP admissible et

    min_(delta CP) F_m(delta)=F_m(delta_id).                 (RP.2)

En particulier un minimiseur global a norme N0. EP implique que l'énergie,
la constante globale C_s=c²F_m(delta_id)/(2m), un couplage limite optimal
et un potentiel dual sont rationnels. EP donne un calcul de la valeur par
O(T²)quadratiques planes et O(T^8)opérations rationnelles, hors complexité
binaire. Ce résultat vaut pour tous les horizons, pas seulement T3.
Il ne classe pas TOUS les profils minimisants ni les optima entiers à q fini.

L'hypothèse se teste sans fractions de grandes dimensions :

    r fH entier  <=>  T divise k a(q),
    a(q)=(m−h)q+r(k+1−T).                                 (RP.3)

Le cas fH=fL=0 donne directement le profil nul. Les catégories vides de
RP.2 sont couvertes par la branche univariée d'EP.

## 2. Les paramètres sont invariants par dilation des états

Pour s entier positif, remplacer (m,r) par (sm,sr), avec T et q inchangés.
Alors k'=k,h'=sh,a'=sa,l'=sl. Les degrés dH*,dL*, les pentes uH,uL, les
fractions fH,fL, p=r/m et le coefficient c restent EXACTEMENT inchangés.
Chaque sommet dilaté exige donc les mêmes marges de couche qu'un sommet
d'origine de même type. La masse des tenseurs limites est multipliée par s.
La classe peut être suivie par les mêmes q ; aucune limite conjointe en q
et m n'est utilisée dans RP.2.

## 3. Somme directe et réplication d'un profil

Prendre s copies disjointes des états de chaque mode. Une cellule porte
une masse seulement si ses T états appartiennent à la même copie. Placer
un couplage B de P_m dans chaque copie donne un élément de P_sm ; chaque
sommet conserve ses marges de chacune des couches.

Si chaque copie a son profil propre, de somme nulle dans chaque mode,
l'énergie de la somme directe est la SOMME des énergies des copies. En
effet L est bloc diagonal ; les potentiels maximisants peuvent être choisis
dans U pour chaque copie et rassemblés dans le grand U. Tout potentiel du
grand U se décompose par copie ; les constantes de modes éventuelles ne
contribuent pas au terme linéaire, et leur composante orthogonale à U ne
peut améliorer le dual, puisque L préserve U et est positif semi-défini.
Le même raisonnement traite une limite singulière de valeur finie.

Voici aussi l'identité de réplication exacte. Pour un profil delta, noter
J_s delta sa répétition s fois par sommet. Alors

    F_sm(J_s delta)=s F_m(delta).                           (RP.4)

La somme directe donne ≤. Pour ≥, moyenner un couplage optimal sur les
permutations des s copies de CHAQUE sommet, indépendamment dans les modes.
Le profil est invariant et la convexité en B ne peut augmenter l'énergie.
Le couplage moyen descend sur les états d'origine en sommant les masses
sur les indices de copies et en divisant par s. Il appartient à P_m.
Un potentiel invariant est J_s x ; sa forme quadratique et son produit
avec J_s delta valent s fois ceux du quotient. Le dual peut être moyenné
sur ce même groupe sans diminuer sa valeur. Son supremum vaut donc
s E_B(delta), d'où RP.4. Réciproquement, le relèvement uniforme de B place
s^(1−T)B_e sur chaque cellule au-dessus de e, et vérifie les mêmes identités.

## 4. Symétrisation cyclique puis équilibrage entier

Soit delta un profil CP arbitraire. Dans T copies disjointes, mettre les
T permutations CYCLIQUES de ses modes et les couplages correspondants.
La somme directe a énergie T F_m(delta). Dans chaque grand mode, chaque
mode d'origine apparaît exactement une fois. Son multiset de charges est
donc identique à celui des autres grands modes. Surtout, la somme des
charges de chaque TYPE dans chaque grand mode est nulle : c'est la somme
sur les T modes d'origine, imposée par CP.

Les grands blocs hauts ont taille Tr, les bas Tl. Les degrés restent des
entiers moins le même d* ; BR peut donc équilibrer chacun jusqu'aux deux
voisins de d*, sans augmenter F. Les nombres marqués sont Tr fH et Tl fL,
qui sont entiers, même lorsque RP.1 échoue dans le système d'origine.
Le profil résultant eta est minimal et identique dans les grands modes.
Les bornes CP sont préservées : à q assez grand, les degrés de chaque
sommet d'un type appartiennent au même intervalle entier [0,q+sigma].
Leur duplication puis chaque transfert BR restent dans cet intervalle.
Cela vaut aussi pour les bornes persistantes CP.4 lorsque u=0 ou u=1 ;
u=1 ne force pas en général les charges à être nulles (notamment h=0).

Sous RP.1, eta est à permutations internes près exactement J_T delta_id.
Ainsi

    T F_m(delta_id)=F_Tm(eta)≤T F_m(delta),

par RP.4. Ceci prouve RP.2 pour TOUS les profils concurrents, y compris
ceux de norme>N0 ; aucune énumération bornée ni comparaison à B0 ne sert
de prémisse. CP réalise delta_id et IG fournit la récupération entière.

Cette preuve ne contredit pas l'obstruction d'orbitope GM : l'équilibrage
se fait dans un système dilaté, puis RP.4 permet de revenir à l'origine
seulement lorsque ses nombres marqués sont entiers. Le passage au système
dilaté est mathématique, sans graine ni mémoire gratuite dans le modèle.

## 5. Borne globale même sans divisibilité

Même sans RP.1, le profil eta du système (Tm,Tr) est disponible. Poser

    E_rel(m,r,T,q)=F_Tm(eta)/T,
    C_rel=c² E_rel/(2m).                                   (RP.5)

Ces nombres sont rationnels par EP et

    min_delta F_m(delta)≥E_rel,      C_s≥C_rel.             (RP.6)

C'est une borne sur le problème d'origine, pas l'affirmation que eta y
est réalisable. Puisque eta est minimal, GN donne aussi E_rel≥g(N0) pour
T≥3 ; les masses, N0 et D sont multipliés par T dans le système dilaté.
La borne peut être strictement meilleure qu'AC, par exemple les classes
clonées des anciennes obstructions VO et BP.

Soit d le dénominateur réduit de r fH : d divise T et

    d=T/gcd(T,k a(q)).                                     (RP.7)

Pour toute dilation s multiple de d, RP.1 est satisfaite ; RP.2 et le
quotient par catégories donnent C_s^(sm,sr)=C_rel. Les proportions des
catégories et les moments EP ne changent pas sous dilation ; l'énergie
est proportionnelle à la masse. Toute éventuelle irrationalité globale
requiert donc r fH non entier, et fL≠fH par AF. Ces conditions nécessaires
ne prouvent aucune irrationalité dans les classes restantes.

## 6. Limites et vérifications

RP résout un domaine global strictement plus large que GM-ext : il comprend
des couches intérieures, tout horizon et des valeurs strictement au-dessus
d'AC. Il ferme notamment les valeurs auparavant seulement fixées des
classes m15T3r6q4 et m33T3r12q29. Les profils asymétriques ne sont pas
présumés symétriques ; leur comparaison utilise explicitement le système
dilaté. RP seul ne traite pas la suffisance globale de N0 sans RP.1 ;
la preuve PB de cette même boucle la résout.

Les outils sont convexité de l'énergie inverse, symétrisation, majorisation
entière et quotient. Un audit primaire doit distinguer ces outils connus
d'une éventuelle nouvelle application. Aucune percée majeure historique
n'est déduite de la seule preuve ou des certificats finis.
