# Question globale des profils de norme minimale

Boucle 27, base dd23b6b. Dérivations Sol6.1Max et relectures croisées avec
root. Preuves analytiques et certificats rationnels séparés. Aucun audit
d’antériorité nouveau, aucune formalisation compilée. Les autres lots
sont préservés et aucun commit n’est effectué.

## 1. Question et conclusions

Le contrat causal reste IG : encodeur et transducteur communs à toutes les
préparations et politiques adaptatives, label seulement à l’initialisation,
action avant observation, m états persistants, horloge externe, aucune graine
persistante extérieure. Fixer m,T,r, puis faire tendre q vers l’infini dans
une classe CP. Conserver les marges SÉPARÉES des couches k,k+1. Poser
l=m−r, k=floor(Tr/m), h=Tr−km et

    F(delta)=min_(B∈P) E_B(delta),
    N0=T[l fL(1−fL)+r fH(1−fH)].

La question est : le minimum global de F exige-t-il parfois N>N0, ou
existe-t-il toujours un minimiseur avec N=N0 ? Ce lot ne tranche pas cette
question générale, même à T=3 dans le régime intérieur strict. Il établit :

1. Pour tout T≥2, dans les régimes extrêmes k=0 ou k=T−1, TOUS les profils
   globalement optimaux ont N=N0, et la valeur globale est explicite.
2. Pour T≥3, une borne scalaire croissante exclut simultanément TOUS les
   profils non minimaux dès qu’un seul témoin vérifie un seuil rationnel.
3. Trois classes intérieures nouvelles satisfont ce seuil. L’une possède
   un minimum global exact supplémentaire ; les deux autres sont ramenées
   à trois et sept profils minimaux, sans calcul de leur valeur globale.
4. La convexité et les seules symétries BR ne suffisent pas à prouver que
   chaque profil non minimal domine un profil minimal dans son orbitope.

La rationalité des profils identiques dans tous les modes est traitée
séparément par `exchangeable_profile_rationality.md` (EP), dérivation de
root contre-relue ici. Elle ne prouve pas que l’optimum global a cette
symétrie. La preuve EP concerne même les horizons supérieurs à trois.

## 2. Une borne globale croissante

Pour delta_v=n_v−f_type(v), avec n_v entier, CP impose
Σ_bas n_v=Tl fL et Σ_haut n_v=Tr fH. Donc

    N−N0=Σ_v n_v(n_v−1)∈2 Z_{≥0}.                    (GM.1)

N=N0 signifie que chaque n_v appartient à {0,1}. Tout autre profil a
N≥N0+2. Cette comparaison porte sur tous les profils, avant BR.

Dans la couche j, poser f_j=frac((T−j)dL*+j dH*) et M_k=m−h,M_(k+1)=h.
Les marges séparées et les centrages CP donnent

    V_B(delta)=Σ_e B_e S_e(delta)² ≥ D,
    D=Σ_j M_j f_j(1−f_j).

Le potentiel parallèle à delta fournit la borne AC

    F(delta)≥g(N),     g(N)=N²/(TN−D).                 (GM.2)

Un dénominateur nul signifie une énergie infinie. Pour N0>0 et T≥3,
g est STRICTEMENT croissante sur [N0,∞). Voici la vérification proposée
par root. Le profil minimal de UR donne

    D≤V_(B0)(delta0)=N0−alpha W0≤T N0/(T−1).

Si T>3, cela implique 2D<TN0. Si T=3 et h>0, alpha>−1/2 et W0≤N0
donnent encore l’inégalité stricte. Si h=0, les degrés relaxés ont la même
fraction f et Tf est entier, donc D=0. Ainsi

    g'(N)=N(TN−2D)/(TN−D)²>0,       N≥N0.             (GM.3)

**Critère GM.** Si un profil minimal possède un témoin rationnel d’énergie

    E_upper < g(N0+2),                                (GM.4)

alors aucun profil de norme supérieure n’est globalement optimal. Le
critère n’exige PAS que ce témoin optimise son propre profil. Il compare
simultanément toute la liste UR, et même les profils en dehors de cette
liste. Si le témoin atteint g(N0), il donne le minimum global exact.

Pour une classe stricte IG sous h>0, il suffit désormais de prendre
fL≠fH : l’hypothèse supplémentaire Tf entier dans EF est automatique
lorsque fL=fH. En effet, avec g0=gcd(m,r), M=m/g0,R=r/g0,L=M−R,
H=TR−kM,A=(M−H)q+R(k+1−T), on a

    dH*=kA/(TR),       dL*−dH*=HA/(TLR).

Une différence entière donne R|HA. Or H≡−kM mod R et gcd(M,R)=1,
donc R|kA, soit TdH* entier. Il en résulte Tf entier. Cet argument
arithmétique ne dépend d’aucun filtre fini.

## 3. Régimes extrêmes : valeur globale explicite

**Théorème GM-ext.** Pour T≥2 et k∈{0,T−1}, si N0>0,

    min_delta F(delta)=N0²/(TN0−D),
    C_s=c_IG² N0²/[2m(TN0−D)].                        (GM.5)

Tous les minimiseurs ont N=N0. Si N0=0, le profil nul donne la valeur zéro.

Pour k=0, CP a uH=vH=0. Les charges hautes sont non négatives ; leur total
centré nul les force toutes à zéro. Le centrage par mode impose une somme
nulle dans chaque bloc bas. BR équilibre ce bloc sur les deux voisins de
dL*, sans changer sa somme ni augmenter F. On obtient directement N=N0,
avec lfL entier et le même profil minimal dans chaque mode. Pour k=T−1,
dL*=q et la borne supérieure persistante force delta_L≤0, donc delta_L=0 ;
le même argument équilibre les hauts.

Construisons un témoin pour k=0. Dans chaque couche j=0,1, choisir les j
modes hauts uniformément. Sur les T−j modes bas, choisir un nombre de
marqués parmi floor((T−j)fL) et ceil((T−j)fL), avec moyenne (T−j)fL ;
choisir uniformément le sous-ensemble de modes marqués. Dans chaque mode,
choisir ensuite un état uniforme de la catégorie correspondante. Les
lfL états bas marqués ont charge 1−fL, les autres −fL, les hauts zéro.
Les catégories vides sont omises. Les marges de chaque couche sont
exactes, puisque chaque emplacement bas a probabilité de marquage fL.
La somme de charges vaut le nombre marqué moins (T−j)fL, donc V=D.
Le cas k=T−1 se construit de même sur les j emplacements hauts.

Il reste à vérifier l’équation propre, et pas seulement V=D. Moyenner sur
les permutations des modes et des états dans chaque catégorie. Le
sous-espace invariant de U a dimension au plus 2 : contraste des types
z0 et une direction interne du type actif, parallèle à delta. Le vecteur
commun z0, égal à 1−p sur les hauts et −p sur les bas, est propre pour
TOUT B∈P, parce que sa somme de cellule ne dépend que de la couche et les
marges de chaque couche sont fixées. Explicitement sa valeur propre est

    lambda0=T−(uL−uH)>0.

Comme delta⊥z0 et L_B est symétrique, delta est propre sur l’espace
invariant restant. Sa valeur propre est T−V/N0=T−D/N0. Le témoin atteint
donc GM.5. CP puis IG assurent la récupération entière dans la classe.

Enfin ce profil a W0=0, donc D≤V_(B0)(delta)=N0. Cette identité vaut
également à T=2 : conditionnellement aux types, B0 choisit les états
indépendamment et chaque contraste interne a moyenne nulle. La fonction g est
strictement croissante pour N>N0, même à T=2 : son seul point critique
possible dans [N0,∞) est N0 quand T=2,D=N0. Ainsi tout N>N0 est strictement
plus coûteux que le témoin. Cela renforce l’existence obtenue par BR.

Les huit contrôles et graines de cette construction sont dans le lot
distinct de root, `experiments/round27/`. Ils ne sont pas reconstruits ici.

## 4. Trois classes intérieures et comparaison exhaustive

Les trois classes ont T=3 et fL≠fH. Elles ont été choisies avant le calcul :
la première a une norme dense proche du maximum ; les deux autres sont
des clones par 3 des obstructions strictes VO et BP, avec arrondis
identiques possibles dans les trois modes. UR seul laisse des normes
supérieures dans son rayon N≤TE0 ; le critère GM les élimine réellement.

| m,r ; q modulo P_deg | N0 | E_upper rationnelle | borne de TOUS les N>N0 |
|---|---:|---:|---:|
| 14,5 ; 31 mod135 | 1414/135 | 71407/18176 | 1417928/309139 |
| 15,6 ; 4 mod9 | 20/3 | 288/107 | 507/152 |
| 33,12 ; 29 mod42 | 115/7 | 1567500/247501 | 99846/14293 |

Chaque énergie du tableau est STRICTEMENT sous la borne de sa colonne
droite. Tous les optima globaux de ces classes ont donc N=N0. Pour m14,
le témoin atteint g(N0), d’où le nouveau minimum global exact

    E_global=71407/18176,
    C_s=185913225/11171987456.                          (GM.6)

Pour m15 et m33, le certificat EP distinct de root établit désormais
l’optimalité EXACTE de ces deux témoins pour leurs profils identiques
fixés, respectivement j=(2,2,2) et j=(10,10,10). Les deux premiers cas
de `experiments/round27/exchangeable_certificate.json`, contrôlés par
`verify_exchangeable.py` dans le même dossier, donnent 288/107 et
1567500/247501. Cette optimalité à profil fixé ne compare pas les autres
profils minimaux : les deux valeurs globales restent ouvertes dans ce lot.

Toutes les listes minimales sont reconstruites exactement à partir de
j_t∈[max(0,K−l),min(r,K)], Σj_t=Tr fH, K=l fL+r fH, puis ordonnées :

- m14 : (0,3,5),(0,4,4),(1,2,5),(1,3,4),(2,2,4),(2,3,3).
- m15 : (0,3,3),(1,2,3),(2,2,2).
- m33 : (6,12,12),(7,11,12),(8,10,12),(8,11,11),
  (9,9,12),(9,10,11),(10,10,10).

Dans m14, les trois dernières listes atteignent la borne arithmétique AC.
Les treize autres profils, toutes classes confondues, échouent à l’équation
propre sur la face V=D ; chacun possède un Farkas exact, conservé. Aucun
profil minimal de m15 ou m33 n’atteint AC. Par compacité et atteinte de
l’énergie étendue, leur minimum global est donc STRICTEMENT supérieur à
g(N0). Cela n’exclut pas une irrationalité de leur valeur globale.

## 5. Obstruction à une preuve uniquement par orbitope

On pourrait espérer que tout profil non minimal ait un profil minimal
dans l’enveloppe convexe de ses permutations autorisées, puis utiliser la
convexité BR. Cela est faux, même après équilibrage des blocs.

Prendre la classe gelée m11,T3,r4,q29 mod42, fL=5/21,fH=5/6,K=5.
Décrire les charges par les entiers n=delta+f_type. Choisir :

- mode 1 : hauts (2,1,1,1), bas tous 0 ;
- mode 2 : hauts (1,0,0,0), bas quatre 1 et trois 0 ;
- mode 3 : hauts (1,1,1,1), bas un 1 et six 0.

Les sommes par mode valent 5, la somme haute vaut 10=Tr fH. CP est
satisfait éventuellement : toutes les pentes sont strictement entre 0 et
1. Chaque bloc est déjà BR, et GM.1 donne N=N0+2, à cause de l’unique 2.

Soit G le groupe complet des permutations autorisées des modes et des
états de même type. Supposer qu’un profil minimal eta appartient à
conv(G delta). Les n de toutes les sources sont non négatifs. Une
coordonnée cible n=0 force donc cette coordonnée à zéro dans chaque
réarrangement de poids positif. Le mode source 2 possède exactement cinq
1 et aucun 2. Lorsqu’il est affecté à un mode cible, ses cinq positions
non nulles doivent toutes appartenir aux cinq positions 1 de cette cible.
Les supports coïncident donc ; ce mode cible a exactement un haut marqué.
Mais tout profil minimal de la classe a trois comptes hauts d’au plus 4,
de somme 10. Un compte égal à 1 donnerait un total au plus 1+4+4=9.
Contradiction. Aucun profil minimal n’est dans cet orbitope.

Cette obstruction porte sur une méthode de comparaison, pas sur l’énergie
IG : BP a déjà exclu énergétiquement ce profil et fermé cette classe.
Elle réfute la stratégie universelle consistant à placer un profil
minimal dans l’orbitope de chaque profil concurrent.

## 6. Rationalité et limites de la conclusion

Pour T=3 et un profil BR identique dans tous les modes, le contraste z0
se retire et l’espace restant a au plus deux potentiels internes. Une
direction d’arête du polytope invariant varie une seule couche. Dans la
couche j=1, la direction interne haute est isotrope, car chaque cellule
contient un unique haut ; dans j=2, la direction interne basse est isotrope.
Chaque différence quadratique binaire a donc un facteur linéaire rationnel.
Le critère RT sur la face exposée réelle prouve la rationalité de l’énergie.

La généralisation EP à tout T utilise une grille des nombres de marqués
hauts/bas. Hors des droites de collision rationnelles, un plan dual et
Jensen strict imposent au plus trois points actifs affinement indépendants.
En effet, quatre sommets actifs formeraient un quadrilatère de réseau vide,
donc un parallélogramme unimodulaire par Pick ; son identité de coûts
imposerait deux projections égales. L’optimum LP est alors unique et stable
dans chaque secteur. Le dual énergétique est quadratique rationnel par
secteurs rationnels, d’où la conclusion EP. Ce raisonnement a été relu
séparément avec root ; le théorème complet et ses certificats restent dans
son fichier distinct.

Un profil CP BR identique dans tous les modes a somme haute nulle dans
chaque mode ; il utilise donc les deux voisins de d* dans chaque type et
possède N=N0. Mais rien ici ne force le minimiseur global à avoir des modes
identiques. Les profils asymétriques minimaux et les classes intérieures
ne passant pas GM.4 restent la cible de la question initiale.

## 7. Vérification et reproduction

Le constructeur `experiments/round27_profiles/build.py` utilise les helpers
gelés en lecture seule. Un seul processus de calcul, alarme 470 secondes,
trois classes nouvelles exactement. Les seize tests sont des LP Fraction
de faisabilité sur des profils minimaux de ces trois mêmes classes ; aucun
balayage continu de noyaux n’est lancé. Lorsque l’égalité AC échoue, quatre
mélanges rationnels prédéfinis fournissent des témoins, sans optimisation.
Les échecs et les duaux sont conservés, y compris lorsqu’ils ne servent
pas à prouver une valeur optimale.

Le checker indépendant ne charge ni constructeur ni solveur. Il
reconstruit toutes les orbites et les marges séparées, contrôle les treize
Farkas, les trois primaux/duaux arithmétiques globaux, toutes les équations
d’énergie des témoins, UR, GM.4 et six graines CP. Huit mutations invalides
sont rejetées. Le manifeste conserve les empreintes des sources et des
dépendances. La reproduction ne modifie aucune archive gelée :

    python3 experiments/round27_profiles/reproduce.py

Les preuves universelles ne prennent aucune expérience finie comme prémisse.
