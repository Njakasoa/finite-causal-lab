# Rationalité : le support minimal réel, puis les parallélogrammes

Boucle23, 10 octobre2026. Preuve analytique et vérification exacte en Python
standard ; aucune formalisation compilée ni revendication d'antériorité.
Cette note précise le critère conditionnel MF.3 de
`proofs/minimal_profile_face.md`. Elle ne prouve ni rationalité universelle,
ni irrationalité d'une constante IG.

## AO.1 — Contrat et polytope complet

Même contrat IG : un transducteur commun à toutes les préparations et
politiques adaptatives, action avant observation i+u modulo n, label connu
seulement à l'initialisation ; m états persistants avant et après émission,
horloge externe, aucune graine ou mémoire persistante extérieure. m,T,r et
une classe des degrés entiers sont fixés ; q tend vers l'infini dans cette
classe. CP fournit une graine entière lorsqu'elle satisfait ses contraintes.

Fixer un profil centré rationnel delta réalisable. La symétrisation par un
groupe fini conservant delta, les types et les modes réduit exactement le
minimum de l'énergie : la convexité de E permet de moyenner un optimiseur.
P désigne ici le **polytope complet** des masses d'orbites centrales,

    P={w>=0 : Aw=b},  Q_w=T diag(K)−Σ_e w_e c_e c_e',  f=K delta.

Les colonnes de A sont les incidences par catégorie **ET PAR COUCHE**.
Le vecteur c_e seul oublie la couche et ne remplace pas A_e. Les marges
impliquent Σ_e w_e c_e=K. Ainsi

    Q_w=Σ_e w_e Q_e,  Q_e=T diag(c_e)−c_e c_e' >=0,
    E(w)=sup_(x∈U) [2 f·x−x'Q_w x],

où U est le tangent rationnel défini par les jauges par mode. Le supremum
vaut +infini lorsque f n'est pas dans l'image de l'opérateur restreint.
La suite porte seulement sur un minimum fini. La face de variance minimale
F=argmin_P Σ_e w_e(c_e·delta)^2 peut être utilisée pour la découverte,
mais n'intervient pas dans l'hypothèse du théorème.

## AO.2 — Une condition nécessaire à une énergie irrationnelle

Pour w*∈P optimal, poser J={e:w*_e>0}. La plus petite face de **P**
contenant w* est P_J={w∈P:w_e=0 hors J}. w* est dans son intérieur relatif,
et sa dimension est |J|−rang(A_J).

Un mouvement de parallélogramme sur J est

    z=e_a+e_b−e_c−e_d,  A_a+A_b=A_c+A_d,

avec répétitions autorisées et mouvement non nul. Noter D_J l'espace
rationnel engendré par ces mouvements. D_J⊂ker(A_J). L'égalité des colonnes
de A implique celle des comptes c_a+c_b=c_c+c_d. Par conséquent

    R_z(x)=Σ_e z_e(c_e·x)^2
          =2[(c_a−c_c)·x][(c_a−c_d)·x].              (AO.1)

**Théorème conditionnel.** Si un optimiseur w* vérifie

    dim D_J=|J|−rang(A_J),                            (AO.2)

alors min_P E est rationnel. Un optimiseur rationnel existe. Ce résultat
vaut pour tout profil rationnel réalisable, sans hypothèse de norme minimale.

**Preuve.** Dans l'intérieur relatif de P_J, toutes les masses de J sont
positives. Le noyau de Q_w y est constant : par positivité des Q_e, il est
l'intersection des noyaux des Q_e, e∈J. L'énergie finie y est donc
différentiable sur l'image commune. Prendre un potentiel x* qui résout
Q_(w*)x*=f dans U. La stationnarité selon chaque z∈ker(A_J) donne
R_z(x*)=0. Par AO.2, choisir une base de parallélogrammes. Pour chacun,
AO.1 permet de choisir un facteur rationnel nul en x*.

Le sous-espace rationnel H⊂U défini par ces facteurs contient x*. Toutes
les formes Q_w, w∈P_J, ont la même restriction à H. Choisir une référence
rationnelle w_ref dans l'intérieur relatif de P_J. Le maximum de
2f·x−x'Q_ref x sur H a donc la valeur E(w*). Ses équations normales sont
un système linéaire rationnel compatible ; elles ont une solution rationnelle
x0. Sa valeur f·x0 est rationnelle.

Pour récupérer un optimiseur rationnel, poser d=x0−x*. Ce sont deux
maximiseurs sur H, donc d'Q_ref d=0. Comme w_ref est positif sur J,
Q_e d=0 pour chaque e∈J. Il en résulte Q_(w*)x0=f. Le système en w

    Aw=b, w>=0, w_(hors J)=0, Q_w x0=f

est linéaire rationnel et possède la solution réelle w*. Il admet une
solution rationnelle, qui atteint la même énergie. Cela inclut les
Laplaciens singuliers. Les identités sont celles des opérateurs restreints
à U si les jauges ne donnent pas déjà une égalité dans toutes les coordonnées.

**Contraposée utile.** Si min_P E est irrationnel, alors pour **chaque**
optimiseur, le support minimal J vérifie

    dim D_J < |J|−rang(A_J).                          (AO.3)

AO.3 est nécessaire, pas suffisante. Une base non factorisable choisie
arbitrairement ne prouve même pas AO.3. Une base de parallélogrammes sur
la face F complète ne garantit pas AO.2 sur le support d'un optimiseur
au bord. Inversement, AO.3 n'exclut pas d'autres bases de quadratiques
factorisables, ni une valeur rationnelle pour d'autres raisons.

Il existe toujours un support optimal maximal : moyenner un nombre fini
d'optimiseurs portant toutes les coordonnées possibles. Sa face est encore
une face de P, et le théorème peut aussi être testé sur ce support. Une face
suggérée par des poids numériques ou des coûts réduits approchés n'est pas
un support optimal certifié.

**Renforcement par factorisation récursive.** AO.2 n'est pas nécessaire à
la rationalité. Sur une face de support J, prendre une base quelconque des
R_z, puis partir de H=U. Si une restriction R_z|H non nulle se factorise
en deux formes linéaires rationnelles, créer les deux branches obtenues en
annulant l'un ou l'autre facteur dans H. Répéter sur chaque branche. Si cet
arbre fini aboutit exclusivement à des sous-espaces rationnels sur lesquels
tous les R_z sont identiquement nuls, tout optimiseur dans l'intérieur
relatif de P_J a une énergie rationnelle.

En effet, son potentiel x* annule tous les R_z. À chaque embranchement,
il appartient à l'une des deux branches, donc à une feuille H. Sur cette
feuille, la preuve précédente s'applique mot pour mot : Q_w|H est constante,
les équations normales sont rationnelles et la positivité commune fournit
un optimiseur rationnel. Il suffit aussi d'une seule chaîne de branches
contenant x*, lorsque cette appartenance est établie séparément. Si
l'énergie est irrationnelle, aucun support optimal ne possède un tel arbre
complet. L'échec d'un ordre particulier de factorisation ne prouve pas
l'inexistence d'un autre arbre.

## AO.3 — Un optimum obligatoirement au bord d'une face entièrement factorisable

Prendre m=8,T=3,r=3, q≡1 modulo45. Les fractions relaxées sont
f_L=8/15, f_H=4/9. Le profil, donné par (multiplicité,delta,type), est :

- un mode : (1,−8/15,L), (4,7/15,L), (3,−4/9,H) ;
- deux modes identiques : (3,−8/15,L), (2,7/15,L),
  (1,−4/9,H), (2,5/9,H).

Les sommes par mode et par type sont nulles. Toutes les coordonnées sont
aux deux arrondis voisins, et

    N=268/45=T[l f_L(1−f_L)+r f_H(1−f_H)],

soit la norme minimale globale pour cette classe. CP est vérifié à la
graine q0=91, puis sur la classe de période45 ; q=1 n'est qu'un représentant.

P possède21orbites ; F possède15orbites et dimension5. Ici
V_min=D_AC=4036/2025. ker(A_F) possède une base de cinq parallélogrammes.
Pourtant **aucun optimiseur n'est dans l'intérieur relatif de F**.

Numéroter les catégories dans l'ordre donné ci-dessus, puis les orbites
comme dans `experiments/round23_algebraic/boundary_case.json`. L'orbite18
a pour comptes (1,0,0,0,1,1,0). La sous-face F∩{w18=0} a14orbites et
dimension4 ; ses quatre circuits ont une base de parallélogrammes. La
fermeture exacte donne

    h=(−82056,68109,−63460,−73856,63189,−68380,81785)/380972,
    min_(w∈P) E(w)=213083/95243.                       (AO.4)

Le certificat conserve un témoin rationnel Q_w h=f et un dual p vérifié
sur les21orbites. Il satisfait b·p=E, A'p>=Q_e(h). Sur les15orbites de F,
le seul écart dual strict est celui de l'orbite18 :

    (A'p)_18−Q_18(h)=6006600/221249489 >0.

Ainsi pour tout w∈F,

    E(w)>=2 f·h−h'Q_w h
         =213083/95243 +(6006600/221249489) w18.       (AO.5)

Tout optimiseur porté par F annule donc w18. Les six orbites hors F ont
aussi un écart dual strict, de sorte que tout optimiseur global est porté
par F∩{w18=0}. Le certificat ne détermine pas l'ensemble complet des
supports optimaux à l'intérieur de cette sous-face.

Le coefficient IG à **ce profil fixé** vaut
431493075/24967380992. Aucun optimum sur les autres profils de norme
minimale, ni coefficient IG global, n'est annoncé.

## AO.4 — Résultats bornés, vérification et limites

Les30cas optimisés de `round22_minimal/proper_extended.jsonl` se ferment
tous rationnellement. Les251profils optimisés distincts des cinq archives
round21 donnent151fermetures directes. Parmi leurs100échecs, les noyaux des
100faces complètes sont tous engendrés par des parallélogrammes respectant A.
Un changement de base et des supports suggérés par les archives ferment
81cas supplémentaires. AO.3 ferme ensuite un autre cas :233des251profils
archivés ont désormais une énergie rationnelle certifiée ;18restent ouverts.

Trois supports faisables suggérés pour m=8,T=5,r=3,q=5 ou44 ont un rang
de parallélogrammes insuffisant : deux ont dimension8/rang7 ; le troisième
(q=5) a dimension2/rang1. Leur optimalité n'est pas établie : ils ne
vérifient pas les quantificateurs d'AO.3 et ne constituent pas des exemples
irrationnels.

Le troisième illustre un obstacle supplémentaire au diagnostic : sa base
contient une quadratique de rang4, non factorisable, mais après CHACUNE des
deux branches du parallélogramme, sa restriction a rang2 et se factorise
sur Q. Les deux équations de stationnarité ont donc un arbre complet de
sept nœuds et quatre feuilles rationnelles. Ce support ne peut pas être
la face minimale d'un optimiseur à énergie irrationnelle, malgré son
défaut de rang de parallélogrammes. Le certificat
`recursive_factor_tree.json` et son vérificateur indépendant conservent
les noyaux rationnels, les facteurs, leurs relèvements et les quatre
feuilles. Ce résultat reste conditionnel à l'optimalité intérieure sur
cette face ; il ne ferme pas le problème global de ce profil.

Le vérificateur `verify_closures.py` n'importe ni constructeur ni solveur.
Il reconstruit les21orbites du cas AO.3, toutes les orbites des autres
cas, les incidences par couche, les profils, les jauges et les bornes CP.
Il contrôle les égalités primales, toutes les inégalités duales globales,
les facteurs et les rangs en Fraction. Le lot vérifie263certificats
(certains se recoupent), et huit corruptions sont rejetées. Les deux
fermetures directes dont la marge d'intérieur est nulle sont identifiées
comme témoins au bord ; cela n'affecte pas leurs preuves primales/duales.
Un second contrôle indépendant vérifie les100bases de parallélogrammes,
l'arbre à quatre feuilles et rejette trois corruptions structurelles.

La reproduction séquentielle et le manifeste sont dans
`experiments/round23_algebraic/`. Aucun solveur flottant, nouvel échantillonnage
FW ou balayage de paramètres n'est utilisé par cette reproduction.
