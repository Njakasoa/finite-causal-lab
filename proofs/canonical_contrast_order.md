# COX — l'ordre faible global des contrastes canoniques est faux

Boucle33, base e50e42e, travail Sol6.1Max. Dérivation analytique et certificat
primal/dual rationnel complet ; vérificateur indépendant en Python standard.
Aucune découverte flottante, formalisation compilée ou nouveauté historique
revendiquée. Une seule nouvelle classe, sélectionnée par une formule de signe.

## COX.1 — Contrat, énoncé et portée

Conserver IG/CP/PB : UN encodeur et un transducteur communs à toutes les
préparations et politiques adaptatives, label seulement initial, action avant
observation, m états persistants, temps externe et aucune graine persistante
extérieure. Fixer m,T,r et la classe arithmétique de q avant de faire q→∞.
Les couplages ci-dessous sont les incidences limites d'IG, avec marges
fixées SÉPARÉMENT dans les couches ; ils ne sont pas directement des noyaux
opérationnels à q fini.

Pour T=3,k=1 et le profil canonique PB, appeler A le groupe de DEUX modes
identiques et S le singleton. Dans l'ordre des catégories (L0,L1,H0,H1),
noter les contrastes du potentiel invariant p :

    x=p_A,L1−p_A,L0, z=p_A,H1−p_A,H0,
    u=p_S,L1−p_S,L0, w=p_S,H1−p_S,H0,
    y=p_A,H0−p_A,L0−p_S,H0+p_S,L0.

**COX.** Dans la classe réelle IG

    m=28, T=3, r=10, q≡93 modulo135,

les HUIT catégories canoniques sont positives. Le minimum énergétique
GLOBAL de PB vaut

    E=2486187/450938,
    C=c²E/(2m)=45310758075/3880404462592,
    c=135/392.

Le potentiel optimal est unique sur U et satisfait

    y=0, x−u=z−w=627/901876>0.                         (COX.1)

Ainsi les deux inégalités faibles globales x≤u,z≤w sont réfutées, même
avec toutes les catégories présentes et A au compte haut SUPÉRIEUR.

La portée est essentielle : les moyennes de marques sont

    μ1=2fL+fH=86/135, μ2=fL+2fH=97/135,              (COX.2)

toutes deux inférieures à1. Le témoin est RARE, hors du régime central
μ1,μ2∈[1,2]. Il ne réfute donc ni l'ordre restreint au régime central,
ni le théorème conditionnel de rationalité centrale CM. Sa propre valeur
est rationnelle ; il ne fournit aucun minimum global irrationnel.

## COX.2 — Arithmétique canonique et faisabilité CP

Ici l=18,k=1,h=2,a(q)=26q−10 et

    dL*=a/27, dH*=a/30,
    fL=5/27, fH=4/15,
    uL=26/27, uH=13/15,
    K=l fL+r fH=6, Tr fH=8.

Les comptes hauts marqués sont3 dans deux modes et2 dans le troisième.
Les populations exactes sont donc

    n_A=(15,3,7,3), n_S=(14,4,8,2).                  (COX.3)

Ce sont bien les populations PB (l−K+j,K−j,r−j,j), avec j_A=3,j_S=2.
Les charges de chaque groupe sont

    δ=(-5/27,22/27,−4/15,11/15).

Chaque somme modale est nulle ; le total haut centré vaut
2(3−8/3)+(2−8/3)=0. Une graine est q0=228 : les degrés bas sont219 ou220,
les hauts197 ou198. Ils restent dans [0,q0] et [0,q0+1], chaque mode a
la somme a(q0)=5918 et le total haut est également5918. CP.1 assure donc
un tenseur central entier. CP.4 donne la persistance dans cette classe ;
P_deg=lcm(27,15)=135 et les deux pentes sont strictement entre0 et1.

PB identifie le minimum de ce profil canonique au minimum sur TOUS les
profils CP. La preuve ci-dessous optimise d'abord sur TOUS les couplages
du profil fixé ; c'est PB, et non la symétrie du seul témoin, qui donne
ensuite la portée globale IG.

## COX.3 — Potentiel et couplage rationnels explicites

Poser D=901876. Le potentiel, centré dans chaque mode, vaut

    p_A=(−65219,286462,−95997,263626)/D,
    p_S=(−64801,286253,−95579,263417)/D.               (COX.4)

Dans l'ensemble des TROIS modes, il est orthogonal au vecteur de type
commun obtenu en répétant z_type=(−r,−r,l,l). Cette orthogonalité n'est
pas imposée séparément dans chaque mode. Les quatre contrastes sont

    (x,z,u,w)=(351681,359623,351054,358996)/D.

Ils sont tous dans(0,1/2), conformément à CO.2 ; (COX.1) suit directement.

Une orbite est spécifiée par le multiensemble des DEUX catégories A et
la catégorie S. Sa masse est répartie uniformément entre les permutations
des modes A et les labels internes des catégories. Toutes les masses non
listées sont nulles :

| Couche | Catégories A | Catégorie S | Masse |
|---|---|---|---|
| 1 | L1,H0 | L0 | 99932564/47476935 |
| 1 | L0,H1 | L0 | 26/5 |
| 1 | L0,H0 | L1 | 104/27 |
| 1 | L0,H0 | L0 | 293246794/47476935 |
| 1 | L0,L1 | H0 | 174378616/47476935 |
| 1 | L0,L0 | H1 | 26/15 |
| 1 | L0,L0 | H0 | 30958960/9495387 |
| 2 | H0,H1 | L0 | 14/27 |
| 2 | H0,H0 | L1 | 4/27 |
| 2 | L1,H0 | H0 | 2/9 |
| 2 | L0,H1 | H0 | 38/135 |
| 2 | L0,H0 | H1 | 4/15 |
| 2 | L0,H0 | H0 | 76/135 |

Les masses des couches sont26 et2. Écrire n=(2n_A,n_S), c_e les huit
comptes d'une orbite, β_e sa masse, et u_i=uL ou uH. Les identités exactes
vérifiées sont

    Σ_(e couche1) β_e c_ei=n_i u_i,
    Σ_(e couche2) β_e c_ei=n_i(1−u_i),
    3n_i p_i−Σ_e β_e c_ei(c_e·p)=n_i δ_i.             (COX.5)

La dernière identité est L_Bp=δ après désagrégation uniforme. Elle donne
δ·p=pᵀL_Bp=E. Elle vérifie les HUIT équations, et pas seulement leurs
projections sur y=0. Les contraintes séparées des couches sont conservées.

## COX.4 — Dual sur toutes les cellules et unicité du potentiel

Définir le potentiel brut

    v=(0,x,0,z ; 0,u,0,w).

La différence p−v est la somme de constantes modales et d'un multiple
du contraste de type commun. Pour chaque couche j, la somme
C_j=c_e·(p−v) est donc indépendante de la cellule e de cette couche.
Définir un dual SUPÉRIEUR du coût Q_e(p)=3Σ_i c_ei p_i²−(c_e·p)² par

    Λ_ji=3p_i²−v_i²−2C_j v_i−C_j²/3.                (COX.6)

Pour TOUTE cellule, sans restriction de support préalable,

    c_e·Λ_j−Q_e(p)
      =(c_e·v)²−Σ_i c_ei v_i²
      =2Σ_(s<t dans la cellule) v_s v_t ≥0.          (COX.7)

La dernière inégalité utilise seulement la positivité des quatre
contrastes et la nullité des valeurs brutes non marquées. L'égalité vaut
exactement quand la cellule contient M≤1 marques. Chacune des13orbites
positives du tableau satisfait cette égalité. Les marges de (COX.5)
donnent ainsi

    Σ_(j,i) n_i u_ij Λ_ji=Σ_e β_e Q_e(p)=E.

Pour n'importe quel couplage C du polytope COMPLET,

    Q_C(p)≤E,
    E_C(δ)=sup_(t∈U)[2δ·t−Q_C(t)]≥2δ·p−Q_C(p)≥E.  (COX.8)

Le témoin atteint E par L_Bp=δ, y compris avec la convention étendue du
pseudoinverse. Les inégalités (COX.7) s'appliquent aussi aux couplages
non invariants : les cellules étiquetées ont le même vecteur de comptes.
Les28orbites couvrent15 120cellules étiquetées dans les deux couches.

La stricte positivité du membre droit de (COX.7) dès M≥2 impose à tout
optimum de ce profil canonique son support dans V (ici M=0 ou1). Cette
localisation est DÉDUITE du dual complet, jamais présupposée.

Le certificat contient en outre un arbre de83arêtes, sur les84sommets
mode/label, chaque arête appartenant à une cellule positive du témoin.
Le graphe du Laplacien est donc connexe. Son noyau est la seule constante
globale et L_B est définie positive sur U. La fonction
2δ·t−Q_B(t) est alors strictement concave sur U, de maximum E en p.
Le dual global Ψ(t)=min_(C∈P)[2δ·t−Q_C(t)] est inférieur à cette fonction
et atteint E en p. Tout autre maximiseur de Ψ devrait donc également
maximiser cette quadratique strictement concave : p est UNIQUE sur U.
La violation (COX.1) ne dépend pas du choix d'un potentiel optimal.

Cette unicité ne concerne pas le couplage. Sur les14orbites tendues,
le rang des marges est12 et celui des marges augmentées de stationnarité
est13 ; nous ne revendiquons aucune unicité de B.

## COX.5 — Mécanisme analytique du changement de signe

Cette section explique la sélection du cas ; elle ne remplace pas le
contrôle global précédent. Considérer une configuration rare M≤1 et y=0,
avec quatre contrastes g=(x,z,u,w). Noter aL,aH les nombres marqués dans
A, bL,bH ceux de S, K=aL+aH=bL+bH et s=bH−aH=±1. Alors

    fL=(aL−s/3)/l, fH=(aH+s/3)/r,
    w_cat=(2aL,2aH,bL,bH),
    U=(aL,aH,−bL,−bH),
    V=(−2r aL,2l aH,−r bL,l bH).

Le contraste z_type est un vecteur propre commun de tous les L_B, de
valeur propre λ=3−h(m−h)/(3lr). Cela découle directement des deux
sommes de type constantes par cellule et des marges séparées. Comme
δ⊥z_type, on peut projeter le potentiel brut sur U puis sur z_type⊥.
Sur la face rare, (Σv)²=Σv² dans chaque cellule. La quadratique projetée
est donc, indépendamment du choix de B dans cette face,

    Q(g)=2Σ_i w_cat,i g_i²
          −(2/m)(U·g)²−λ(V·g)²/(3mrl).              (COX.9)

Le premier terme correctif retire les constantes modales : la différence
des moyennes A et S vaut(U·g)/m, et il y a deux paires A/S. Le second
retire z_type, de norme carrée3mrl. Le terme linéaire δ·v est
Σ_i w_cat,i(1−f_type(i))g_i.

Poser A0=U·g, B0=V·g, Δ=fH−fL et

    P=1−3K/(2m), S0=1−λ(rfL+lfH)/(2m),
    Q0=λs/(6lr), D0=P S0−Q0 s.

Les équations stationnaires de la quadratique projetée donnent

    P A0+Q0 B0=sΔ/2,
    s A0+S0 B0=(3lr/2)Δ(1−fL−fH),                  (COX.10)

car l'inverse de diag(2w_cat) envoie U sur(1/4,1/4,−1/2,−1/2)
et V sur(−r/2,l/2,−r/2,l/2). Si D0≠0, éliminer B0 donne

    A0=[sΔ/(2D0)] [1−λ(1−K/m)/2],
    u−x=w−z=−3A0/(2m).                              (COX.11)

Dans le cas choisi,

    P=19/28, S0=11939/18225, Q0=−49/18225,
    D0=225469/510300>0,
    s=−1, Δ=11/135, 1−λ(1−K/m)/2=−19/135,
    A0=2926/225469, B0=4155030/225469.

(COX.11) prédit exactement u−x=w−z=−627/901876. Le candidat était donc
obtenu par inversion rationnelle de DEUX équations, avant tout solveur.
Le certificat valide ensuite sa stationnarité complète et le signe des
coûts réduits sur les28orbites. Aucune stationnarité dans une sous-face
n'a été assimilée à l'optimalité globale.

Le témoin CT29 m14,r5,q93 avait les mêmes fractions mais s=+1 et vérifiait
u−x=w−z=57/40246>0. La dilation par2 change ici la partie fractionnaire
de rfH et donc le signe s ; le facteur entre crochets dans (COX.11)
dépend seulement des proportions et des fractions. Ce mécanisme sélectionne
un unique test et explique pourquoi une majorisation naïve des contrastes
ne se transmet pas par dilation. Ce n'est pas une nouvelle grille.

La convexité de PB reste respectée. Le vérificateur évalue le sous-gradient
COMPLET G_i=2δ_i p_i−Σ_j u_ij Λ_ji de CO.4 et contrôle
s(e·G_S−e·G_A)≥0, e=(1,−1,−1,1). Le terme de multiplicateurs Λ n'a pas
été supprimé. Cette inégalité ne peut donc pas être remplacée en général
par x≤u et z≤w.

## COX.6 — Vérification, échecs et limites

`experiments/round33_order/build.py` construit les contrastes par
(COX.10), puis utilise les solveurs rationnels gelés pour les masses.
Il contrôle le primal/dual complet avant de sérialiser. Le dual final
est la formule explicite(COX.6), remplaçant une première sélection de
dual linéaire également valide ; les deux exécutions et leurs durées
sont conservées.

`experiments/round33_order/check.py` n'importe AUCUN fichier du dépôt
ni solveur. Il recalcule les fractions et populations canoniques, les
28inégalités, les marges des deux couches, les huit équations de
stationnarité, les valeurs E et C, la graine CP, l'arbre, les rangs,
le sous-gradient PB et l'inversion(COX.10). Vingt mutations doivent être
rejetées, notamment une fausse population canonique, la suppression de
la violation, une mauvaise masse, un dual, la période et le signe s.

Les hypothèses nécessaires à la dérivation rare ont été contrôlées,
sans extension au régime central. La conjecture d'ordre GLOBAL est le
contre-exemple conservé ; aucun échec numérique ni autre classe nouvelle
n'est masqué. La rationalité globale générale et l'ordre sous hypothèse
centrale demeurent ouverts. Commandes, sorties et empreintes sont dans
le répertoire réservé ; la reproduction est séquentielle.
