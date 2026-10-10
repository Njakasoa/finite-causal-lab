# Profils équilibrés : domination scalaire et deux minima globaux rationnels

Boucle25, 10 octobre2026, base1525138. Preuve analytique et certificats
rationnels vérifiés indépendamment. La découverte flottante ne choisit que
les supports ; elle ne constitue aucune prémisse d'optimalité. Aucun audit
d'antériorité nouveau ni formalisation compilée n'est annoncé.

## 1. Contrat et résultat

On conserve exactement le contrat d'IG : UN encodeur et UN transducteur
pour TOUTES les préparations et politiques adaptatives, label lu seulement
à l'initialisation, action avant observation `i+u mod n`, m états comptant
toute mémoire persistante, horloge externe et aucune graine persistante
extérieure. m,T,r sont fixés et q tend vers l'infini dans une classe
arithmétique. Les optimisations continues peuvent employer des réels.
Les deux couches centrales et leurs marges SÉPARÉES sont celles de
`integer_gap_limit.md` et `variance_escape.md` (CP).

Écrire E(delta)=min_B delta^t L_B^dagger delta, avec la valeur étendue d'IG.
Le coefficient d'IG est c²/(2m) fois le minimum de E(delta) sur les profils
CP admissibles. Les résultats globaux ci-dessous portent sur TOUS ces
profils, y compris ceux qui n'utilisent pas les deux arrondis voisins.

**Théorème BP.**

| Paramètres et classe | Minimum global de E | Coefficient global IG |
|---|---:|---:|
| m=11,T=3,r=4, q≡29 mod42 | 71926/34067 | 63438732/5486524417 |
| m=11,T=3,r=4, q≡39 mod42 | 71926/34067 | 63438732/5486524417 |
| m=12,T=3,r=5, q≡2 mod35 | 692717/327198 | 848578325/72370962432 |

Sur les 18 profils encore ouverts de round23, 15 sont strictement exclus
du minimum global par un concurrent atteignant la borne scalaire. Les
3 autres, indices4,5,6 de `support_closures.json.gz/failures`, sont
précisément les profils des trois classes du tableau et se ferment
rationnellement. Cela ne prouve pas la rationalité générale d'IG. Douze
énergies à profil fixé restent ouvertes dans ces archives ; leurs profils
ne peuvent plus servir de candidats au minimum global de leur classe.

## 2. Identité de norme et réduction exacte aux deux arrondis

Poser l=m−r et fL,fH les parties fractionnaires des degrés relaxés d*.
Pour chaque sommet, écrire delta_v=n_v−f_type(v), n_v entier. Les conditions
CP donnent

    somme_bas n_v = Tl fL,   somme_haut n_v = Tr fH.

La deuxième identité utilise le total haut centré nul ; la première en
résulte en sommant le centrage par mode. Par conséquent, avec

    N0=T[l fL(1−fL)+r fH(1−fH)],

on a l'identité exacte

    ||delta||²−N0 = somme_v n_v(n_v−1).                  (BP.1)

Chaque n(n−1) est un entier pair non négatif. Ainsi une norme supérieure
au minimum est au moins N0+2. L'égalité ||delta||²=N0 impose n_v∈{0,1}
pour TOUS les sommets. Cette étape ne suppose ni grille numérique ni
propriété de saturation.

La borne générale d'IG, E(delta)≥||delta||²/T, montre donc que tout profil
non minimal vérifie E≥(N0+2)/T. Si un concurrent a énergie strictement
inférieure à cette borne, la recherche GLOBALE se réduit aux profils
à deux arrondis voisins, sans présupposer leur optimalité.

Pour ces profils, dans chaque mode le nombre a_t de sommets hauts arrondis
vers le haut détermine le nombre bas b_t=K−a_t, où

    K=l fL+r fH entier,   somme_t a_t=Tr fH.

Les permutations des sommets d'un même type et celles des modes ne changent
pas l'énergie. Il suffit donc des listes ordonnées des a_t. Il s'agit ici
d'une énumération analytique de DEUX listes par classe, pas d'un balayage
sur des noyaux continus.

## 3. Critère de domination par un profil scalaire

Pour B dans P, poser V_B(delta)=somme_e B_e (somme_(v dans e) delta_v)².
La conservation des marges PAR COUCHE et les deux centrages CP assurent
que chaque couche a somme pondérée des sommes de cellules égale à zéro.
Dans une cellule de couche j, la somme appartient à
Z−f_j, où f_j=frac((T−j)d*_L+j d*_H). L'inégalité élémentaire de variance
sur ce réseau donne la borne arithmétique universelle

    V_B(delta)≥D=sum_j masse_j f_j(1−f_j).               (BP.2)

L'égalité impose les sommes −f_j ou1−f_j si f_j≠0, et0 si f_j=0.
Les masses de couches sont m−h et h. Les deux contraintes de centrage sont
essentielles pour éliminer le premier moment de chaque couche.

L'optimisation du potentiel dans la seule direction delta donne

    E(delta)≥N²/(TN−Vmin)≥N²/(TN−D), N=||delta||².       (BP.3)

Un dénominateur nul correspond à une énergie infinie. Pour atteindre la
dernière borne avec un B, il faut et il suffit d'atteindre V_B=D et

    somme_e B_e S_e(delta) 1_e = (D/N) delta,            (BP.4)

soit L_B delta=(T−D/N)delta. Ce sont des égalités LINÉAIRES en B sur la
face de variance arithmétique. Dans les coordonnées comprimées,
le membre droit de la coordonnée i est (D/N)K_i delta_i.

**Critère BS.** Supposons qu'un autre profil CP admissible, de même norme
N, atteigne N²/(TN−D). Si le système (BP.4) avec les marges de chaque
couche et B≥0 est infaisable pour delta, alors E(delta) est STRICTEMENT
supérieure à l'énergie de ce concurrent. Le même résultat suit de
Vmin>D. La stricte inégalité utilise l'existence du minimum de l'énergie
étendue sur le polytope compact P, déjà démontrée dans IG ; on ne confond
pas absence d'égalité et absence d'infimum.

Les certificats contiennent, pour chacun des 15 profils écartés, un primal
rationnel concurrent, son potentiel, son dual GLOBAL et deux réalisations
entières CP. Quatorze exclusions sont vérifiées par un certificat de
Farkas yA≥0, yb<0 pour (BP.4). L'indice7 emploie un dual de variance avec
Vmin>D. Leurs indices sont exactement

    1,2,3,7,8,9,10,11,12,13,14,15,16,17,18.

Cette obstruction concerne leur rôle dans le minimum global. Elle ne
calcule pas les douze énergies à profil fixé encore ouvertes.

## 4. Les deux profils globalement compétitifs

Pour m=11,T=3,r=4,q≡29 mod42, on a

    fL=5/21, fH=5/6, N0=115/21, K=5, somme a_t=10.

Comme 0≤a_t≤4, les seules listes ordonnées sont (2,4,4) et (3,3,4).
Le profil (3,3,4), indice4, possède les catégories suivantes ; chaque
triplet signifie (multiplicité,delta,type), L étant bas et H haut :

    deux modes : (5,−5/21,L),(2,16/21,L),
                 (1,−5/6,H),(3,1/6,H) ;
    un mode    : (6,−5/21,L),(1,16/21,L),(4,1/6,H).

Son énergie optimale certifiée est E11=71926/34067. L'autre profil a
Vmin=2213/882, certifié par primal et dual de variance sur P complet.
Ainsi

    E(2,4,4)≥26450/12277 > E11,
    E(profil non minimal)≥157/63 > E11.                (BP.5)

Les graines CP sont construites et recomptées à q=71 et113, après le
seuil CP Q=66. Le minimum est donc réalisé par un profil admissible
persistant dans TOUTE la classe q≡29 mod42. Le changement delta↦−delta
transforme la classe29 en39 et (3,3,4) en (0,1,1). P et L_B sont inchangés,
E(−delta)=E(delta), et CP est à nouveau vérifié explicitement. Cela donne
la deuxième ligne du théorème. Les deux pentes uL=20/21 et uH=5/6 sont
strictement entre0et1 ; le changement de signe est donc aussi une
bijection entre les listes CP ÉVENTUELLES complètes des classes29et39,
pas seulement entre les deux profils affichés.

Pour m=12,T=3,r=5,q≡2 mod35, on a

    fL=5/21, fH=13/15, N0=194/35, K=6, somme a_t=13.

Les seules listes ordonnées sont (3,5,5) et (4,4,5). Le profil (4,4,5),
indice6, a les catégories

    deux modes : (5,−5/21,L),(2,16/21,L),
                 (1,−13/15,H),(4,2/15,H) ;
    un mode    : (6,−5/21,L),(1,16/21,L),(5,2/15,H).

Son énergie certifiée est E12=692717/327198. L'autre profil a
Vmin=3636/1225, également certifié sur P complet, d'où

    E(3,5,5)≥18818/8367 > E12,
    E(profil non minimal)≥88/35 > E12.                 (BP.6)

CP est vérifié à q=72 et107 ; Q=72. Les seuils servent à produire des
germes entiers et ne sont pas annoncés comme seuils d'optimalité à q fini.

Enfin c=Tp(1−p)/(T²p(1−p)−beta(1−beta)), p=r/m, beta=h/m. La multiplication
par c²/(2m), puis IG et CP, donne les trois constantes du théorème BP.
Ici c vaut respectivement42/121 et35/96. Les deux normes N0 sont
inférieures à2mT, lui-même au plus R=2mT(C+1)/c² puisque C≥0 et c<1.
Les profils construits appartiennent donc bien aux listes D_s d'IG avec
leur borne de norme, et pas seulement à la liste CP sans cette borne.
Aucun échange de limites nouveau n'est nécessaire.

## 5. Pourquoi les sous-faces se ferment

Les profils sont invariants sous les permutations des sommets de chaque
catégorie et des deux modes identiques. L'énergie est convexe en B ;
la moyenne sur ce groupe fini conserve le profil, les marges et n'augmente
pas l'énergie. Le polytope comprimé a donc le MÊME minimum que P complet.
Chaque poids d'orbite désigne sa masse TOTALE, distribuée uniformément
sur les cellules de cette orbite. Les cardinalités sont reconstruites
indépendamment, ce qui vérifie le relèvement.

Avec c_e le vecteur des incidences comprimées, K_i la multiplicité totale
et f_i=K_i delta_i, le Laplacien est

    Q_w=T diag(K)−sum_e w_e c_e c_e^t.

Les certificats rationnels donnent w≥0, Aw=b, Q_w h=f, puis un dual y tel que

    (A^t y)_e ≥ q_e(h)=T sum_i c_ei h_i²−(c_e·h)²,
    b·y=f·h=E.                                       (BP.7)

Alors, pour TOUT B dans P, l'évaluation au potentiel h donne
2f·h−h^t Q_B h≥E. Le primal w atteint E. C'est un certificat global en B,
y compris pour les B réels, déconnectés ou en dehors de la face de variance.

Les deux anciens supports de variance avaient15orbites et dimension5.
Le critère RT-K direct ne les couvrait pas : l'espace des potentiels
invariants a dimension5 (quatre catégories dans les deux modes identiques,
trois dans le mode distinct, puis deux jauges). L'indice8 initial a
dimension8. Les arbres SQ gelés de m8,T5,q5/44 ne portent pas sur ces
classes. La fermeture ci-dessous utilise AO sur les faces effectivement
exposées ; aucun arbre SQ supplémentaire n'est requis.

Les faces exposées par les duaux globaux exacts sont plus petites :

| Profil | Orbites tendues | Dimension de la face de marges | Parallélogrammes indépendants | Écart dual strict minimal hors face |
|---|---:|---:|---:|---:|
| indice4, (3,3,4) | 13 | 3 | 3 | 21633696/2637637475 |
| indice6, (4,4,5) | 12 | 2 | 2 | 47626775/2973848089 |

Pour l'indice4, il faut retirer les orbites2 et10 de l'ancienne face ;
pour l'indice6, les orbites3,10,16. Les numéros renvoient à l'ordre
combinatoire reconstruit dans le certificat. La première recherche bornée,
qui ne supprimait qu'au plus deux coordonnées, ne pouvait donc proposer
la bonne face de l'indice6. Même une suppression correcte ne choisit pas
nécessairement la bonne branche si le potentiel archivé est imprécis.

Chaque circuit z respecte les marges DE CHAQUE couche et vérifie

    sum_e z_e(c_e·h)² = scale (u·h)(v·h).

Le certificat vérifie cette identité coefficient par coefficient sur Q,
ainsi qu'une base complète du noyau de la face. Les branches rationnelles
retenues imposent, en numérotant les sept catégories dans l'ordre affiché,

    h0−h1−h4+h5=0,   h0−h3−h4+h6=0.                  (BP.8)

Avec les deux jauges par groupe, ces équations donnent un sous-espace
rationnel de dimension3. La stationnarité fournit alors les potentiels
rationnels suivants :

    indice4 : (−15826,50408,−53711,10675,−15658,50576,10843)/170335 ;
    indice6 : (−182915,580330,−625541,94864,−179345,583900,98434)/1963188.

Les primaux et duaux de (BP.7) confirment EXACTEMENT les branches choisies.
C'est le mécanisme AO de rationalité sur une face appropriée ; aucun
circuit quadratique irréductible ne subsiste sur ces faces. L'ancienne
absence de fermeture venait du choix de support et de branche, pas d'une
preuve d'irrationalité.

L'indice2 m11,T3,r4,q≡1 mod42 se ferme aussi sur14orbites/dimension4, après
annulation de l'orbite18, à E=5847984/1926067. Le dual global annule cette
orbite dans tout optimum. Mais le critère BS exclut ce profil du minimum
global. Les indices1,3,5 sont les miroirs de valeurs déjà fermées, avec
permutations explicites des catégories et des orbites.

## 6. Unicité et famille optimale

La double égalité dans (BP.7) caractérise TOUS les primaux optimaux :
ils s'annulent hors des orbites tendues et vérifient Aw=b, Q_w h=f.
Il suffit donc d'un rang rationnel, sans nouvel optimiseur.

Pour l'indice6, ces équations ont rang12 sur12variables : le primal
comprimé optimal est UNIQUE, avec ses12poids strictement positifs.
Cette unicité concerne le tenseur invariant comprimé. Elle n'affirme pas
l'unicité des tenseurs complets, qui peuvent différer au sein des orbites.

Pour l'indice4, elles ont rang12 sur13variables. Le certificat donne
exactement tous les primaux comprimés

    w(t)=w(0)+t d,   0≤t≤73/1577.

Le vecteur d complet et les poids w(0) sont rationnels et archivés. Pour
0<t<73/1577, les13poids de la face sont strictement positifs ; les extrémités
ont12poids positifs. L'ensemble optimal comprimé est donc un segment
non dégénéré, pas un primal unique.

## 7. Vérification et portée de la recherche

Le constructeur `experiments/round25_balanced/build_certificates.py`
utilise les archives existantes et les DEUX supports issus d'une seule
expérience ciblée de2,34secondes. Le vérificateur indépendant
`verify_certificates.py` n'importe aucun constructeur, solveur ou optimiseur.
Il reconstruit les orbites, leurs cardinalités, les marges par couche,
les identités primales/duales, les factorisations, les rangs, les graines
CP et les deux listes exhaustives de profils minimaux. Quatorze
corruptions touchant ces conclusions sont rejetées.

La sélection initiale d'au plus trois cas était indices2,6,8, selon la norme,
la taille des supports et l'absence de critère RT-K direct. Les profils2
et8 ont ensuite été écartés par leurs concurrents scalaires, manquants dans
les archives de fermetures mais présents dans les archives sources. Le
pivot vers l'indice4 a ajouté une seule famille compétitive, sans nouveau
balayage. Les500échecs de suppressions de coordonnées des indices6et8
sont conservés ; ils ne constituent aucune impossibilité générale.

La reproduction exacte relit les empreintes, reconstruit les certificats
aux octets identiques, puis exécute le vérificateur et les contrôles négatifs.
Les temps de découverte ne sont pas utilisés comme données mathématiques.
Aucun fichier des lots antérieurs n'est modifié ; le registre, STATE et
la note de session sont laissés à l'agent intégrateur.
