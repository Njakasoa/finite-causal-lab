# SG77 — connexion des deux couches et régularité du bloc invariant

Statut au 12 octobre 2026 : preuve analytique contre-lue favorablement par
la racine et par la contrelecture indépendante terminale. Contrôles exacts
de classification et du raccord aux153pinceaux IC76 PASS. Feuille gelée
sur accord explicite de la racine ; raccord global77 encore en attente. Aucun optimum causal, exclusion supplémentaire des154supports,
priorité historique, formalisation compilée ou percée majeure annoncé.
Aucun outil externe ni réponse Claude n'entre dans cette preuve.

## 1. Contrat et énoncé

Conserver le contrat IG/CP/PB : UN encodeur et UN transducteur communs à
toutes les préparations et politiques adaptatives ; action avant observation ;
label accessible seulement initialement ; m états persistants ; horloge
externe ; aucune graine persistante extérieure gratuite. Fixer m,T,r et la
classe CP avant la limite. Les transports étudiés sont des couplages limites,
non des noyaux déclarés optimaux à taille finie.

On se place dans T=3,k=1, avec deux modes échangeables A et un singleton S.
Fixer des entiers l,r,a,b et s∈{−1,+1} tels que

    nA=(l−a,a,r−b,b),
    nS=(l−a+s,a−s,r−b−s,b+s),
    c=2l−r>0, h=2r−l>0.                                  (SG.1)

Toutes les huit populations sont strictement positives. C'est la branche
canonique PB à deux groupes non confondus. En particulier l,r≥3. Les
catégories vides, s=0 et les couches absentes c=0 ou h=0 sont hors de
l'énoncé. Leur traitement historique n'est pas remplacé par cette preuve.

Supposer qu'il existe un entier Q tel que

    2cQ≡2r+3a−s (mod3l).                                  (SG.2)

Cette condition est NÉCESSAIRE à CP, et suffit à l'argument de connexion.
On ne la déclare pas suffisante à une réalisation CP complète. En effet,
IG donne dL*=2(cQ−r)/(3l), dH*=(cQ−r)/(3r), et le profil canonique a
fL=(3a−s)/(3l), fH=(3b+s)/(3r). L'égalité des parties fractionnaires donne
SG.2 et la seconde condition cQ≡r+3b+s (mod3r). Les bornes de degrés,
préparations et quantificateurs CP ne sont jamais remplacés par SG.2.
Voir les dérivations locales primaires `proofs/integer_gap_limit.md` et
`proofs/canonical_profile_congruences.md`.

Considérer N'IMPORTE QUEL transport catégoriel non négatif invariant sous
l'échange des deux A, sur les triples de couche1 ou2. Dans CHAQUE couche,
les marges par mode et catégorie sont n_type u_type,j, avec

    uL,1=2c/(3l), uH,1=c/(3r),
    uL,2=h/(3l),  uH,2=2h/(3r).                            (SG.3)

On ne suppose ni optimalité, ni stationnarité, ni coût réduit, ni ordre des
contrastes, ni localisation hard1000, ni support doux particulier. Les
masses individuelles peuvent être nulles et forcées nulles. L'invariance
sert à travailler avec huit catégories et des potentiels A2/S1 ; aucune
connexion d'un transport étiqueté non symétrisé n'est revendiquée.

**Théorème SG77.** Sous SG.1–3, le graphe des huit catégories, où chaque
triple de masse strictement positive relie ses catégories, est connecté.
Son énergie de Dirichlet brute8 a pour noyau les constantes. Sa restriction
au sous-espace physique invariant de dimension5 est définie positive.
Cela vaut sur TOUTES les faces de transport admissibles, notamment les
extrémités et intervalles réduits à un point. L'énoncé ne prétend pas que
chaque étiquette d'inventaire admet un transport satisfaisant ces marges.

## 2. Lemme de composante à deux couches

Pour une composante K, noter AL,AH,SL,SH les sommes des populations des
catégories de K, dans les quatre blocs mode/type. Les deux A sont comptés
ici comme UN mode : leurs incidences agrégées portent donc un facteur2.
Chaque triple positif reste entièrement dans K et contient2A et1S.
Ainsi, dans chaque couche j,

    uL,j(AL−SL)+uH,j(AH−SH)=0.                             (SG.4)

Le déterminant de ces deux équations est ch/(3lr)>0. Il s'ensuit

    AL=SL, AH=SH.                                         (SG.5)

Tout sommet a une marge STRICTEMENT positive dans les deux couches, par
SG.1 et SG.3. Toute composante non vide porte donc une masse σ1>0 de
couche1. Chaque triple de cette couche a exactement1haut et2bas :

    σ1=uH,1(2AH+SH)=c AH/r,
    2σ1=uL,1(2AL+SL)=2c AL/l.

En conséquence,

    AL/l=AH/r=SL/l=SH/r>0.                                (SG.6)

Ce calcul utilise les marges SÉPARÉES des deux couches. Une couche seule
ne suffit pas ; le contre-exemple de la section6 le montre sous CP.

Chaque composante rencontre les quatre blocs {AL0,AL1}, {AH0,AH1},
{SL0,SL1}, {SH0,SH1}. Chaque bloc a exactement deux sommets. Il existe donc
une ou deux composantes. En cas de déconnexion, chacune contient exactement
une catégorie de chacun des quatre blocs.

## 3. Classification exhaustive et contradiction CP

Prendre la composante contenant AL1. Il y a huit partitions possibles,
selon les choix AHj,SLk,SHL. Si k=1, SG.5 donne a=a−s, impossible. Donc
k=0 et

    2a=l+s.                                              (SG.7)

Si L=j, l'équation haute de SG.5 donne ±s=0, impossible. Donc L=1−j et

    2b=r−s.                                              (SG.8)

Si j=1, SG.6 devient (l+s)/(2l)=(r−s)/(2r), soit s(l+r)=0, impossible.
Ainsi j=0 et L=1. SG.6 devient (l+s)/(2l)=(r+s)/(2r), d'où l=r=L0.
La SEULE déconnexion possible avant CP est donc

    K1={AL1,AH0,SL0,SH1}, K2={AL0,AH1,SL1,SH0},
    l=r=L0, 2a=L0+s, 2b=L0−s.                            (SG.9)

Sous SG.2, L0 divise3a−s ; SG.7 donne alors L0 divisant
2(3a−s)=3L0+s. Ainsi L0 divise s. Or |s|=1 et L0≥3. Contradiction.
Ce n'est pas une recherche de profils : elle exclut la déconnexion pour
TOUS les entiers satisfaisant le contrat.

Le checker conserve aussi une identité entière, sans division par2.
Avec E=2(2l−r)Q−2r−3a+s−3lk, où k est le quotient entier de SG.2,

    2E+3(2a−l−s)
      = l(4Q−7−6k)−s+(l−r)(4Q+4).                        (SG.10)

Les trois termes E,2a−l−s,l−r s'annulent dans SG.9, ce qui redonne l|s.

Une seconde voie, plus étroite mais sans CP, est disponible pour IC76.
Sous la déconnexion SG.9, la marge positive de SH1 force la ligne dure21 ;
celle de SH0 force la ligne dure00. Aucun des SIX motifs authentiques de
SP51 ne contient simultanément21 et00. Le contrôle reconstruit les six
motifs depuis (εh,Lh,ordre) et vérifie ce fait. Par conséquent la connexion
reste vraie pour ces motifs sous SG.1 et SG.3 même sans SG.2. Cette voie
n'est pas transférée à un support dur plus grand ni à une paire non
consécutive. La voie CP ci-dessus ne dépend, elle, d'aucun motif dur.

## 4. Énergie brute8 et projection physique5

Pour les huit potentiels h, l'énergie primaire est exactement

    Qβ(h)=Σ_(j,e) βj,e Σ_(i<k dans e)(h_i−h_k)².           (SG.11)

Chaque terme est non négatif. Qβ(h)=0 signifie que h est constant sur
chaque triple positif, donc sur chaque composante du graphe, et
réciproquement. La connexion prouvée donne ker Qβ=R·1 sur R8. Ce lemme
élémentaire classique est démontré ici ; aucun théorème de nouveauté sur
les Laplaciens n'est revendiqué.

Le sous-espace PHYSIQUE invariant H5 est défini par trois contraintes :

    ΣnA hA=0, ΣnS hS=0,
    2ΣnA ξ hA+ΣnS ξ hS=0, ξ=(−r,−r,l,l).                 (SG.12)

Les deux premières centrent chaque mode ; la troisième retire le contraste
commun de types, suivant le contrat historique. Dans le produit scalaire
pondéré par (2nA,nS), la norme carrée de ξ vaut3lr(l+r)>0 et ξ est déjà
orthogonal aux constantes de chaque mode. Ces trois contraintes ont rang3.
La constante globale non nulle viole les deux premières. Ainsi SG.11 est
strictement positive sur tout h∈H5 non nul.

Pour v=(x,y,z,u,w), partir de A=(0,x,y,y+z), S=(0,u,0,w), centrer chaque
mode, puis projeter orthogonalement contre ξ. Noter P(v) le résultat.
La projection conserve les quatre contrastes x,z,u,w. Elle conserve aussi

    (hA,H0−hA,L0)−(hS,H0−hS,L0)=y.                       (SG.13)

Donc P(v)=0 impose les CINQ coordonnées nulles, pour tous les profils.
Plus explicitement, si x=z=u=w=0, le résultat est

    hA=(-ry,−ry,ly,ly)/(3(l+r)),
    hS=(2ry,2ry,−2ly,−2ly)/(3(l+r)),

et le contraste A haut−bas vaut y/3. P:R5→H5 est donc un isomorphisme.
La forme matricielle physique est Mphysical=P'Qβ P ; la normalisation IC76
est Mhat=9pq(p+q)Mphysical, p=1/l,q=1/r. Le facteur est strictement positif.
Ainsi Mhat est PD pour tout transport satisfaisant SG.1–3.

La matrice brute8 n'est PAS PD : elle garde la constante globale dans son
noyau. Les trois directions retirées dans SG.12 ne sont pas déclarées
toutes radicales de l'énergie brute.

Pour expliciter la STATIONNARITÉ COMPLÈTE, poser W=diag(2nA,nS) et
L=W^−1Qβ. L est auto-adjoint pour le produit scalaire W. Les marges donnent

    L1=0,
    Lγ=3γ, γ=(1,1,1,1,−2,−2,−2,−2),
    Lξ=λξ, λ=3−ch/(3lr)=2(l+r)²/(3lr)>0.                 (SG.13b)

Pour la dernière identité, la somme de ξ dans chaque triple vaut−h en
couche1 et c en couche2. La composante basse de Lξ vaut−3r+ch/(3l),
la haute3l−ch/(3r), ce qui donne λ. Les trois directions sont orthogonales
pour W et engendrent H5 perpendiculaire. Ainsi L préserve H5. Les charges
δ=(−fL,1−fL,−fH,1−fH) répétées sur A et S sont dans H5 : leurs sommes
par mode et leur somme haute agrégée sont nulles, d'après SG.1 et les
fréquences de la section1. En conséquence, pour h=P(v),

    P'QβP v=P'Wδ  équivaut à  Qβh=Wδ.                    (SG.13c)

En effet Lh−δ appartient à H5 et est orthogonal à H5 s'il satisfait la
stationnarité projetée ; il est alors nul. Les CINQ équations projetées
ne perdent donc aucune des HUIT équations catégorielles. Les identités
SG.12–13c sont contrôlées symboliquement, après multiplication par le
dénominateur strictement positif3lr(l+r), pas seulement sur trois profils.
On ne confond ni cette projection physique avec un inverse arbitraire de matrice brute, ni les cinq valeurs
brutes sans centrage avec les cinq coordonnées physiques.

## 5. Raccord exact à IC76 et aux frontières

Fixer un profil rationnel provenant du contrat entier CP ci-dessus, un
des158supports doux indépendants, ses masses compatibles NON NÉGATIVES,
et un des six motifs durs SP51. Les quatre incompatibilités0,14,15,29 de
IC76 restent exclues ; le nouvel argument ne ferme aucune des154autres.
Le rang5 conserve son équation de compatibilité et son prix libre ζ ; le
rang6 conserve le prix unique. Les masses douces sont rationnelles.
Dans le corollaire IC76, ζ est le paramètre dual du support déclaré
ENTIÈREMENT EXPOSÉ par le même dual. Il n'est jamais le prix d'un seul
sous-support de masses positives. Une masse nulle ne retire donc aucune
égalité déclarée ; la seule positivité définie SG77 n'utilise, elle, aucune
hypothèse d'exposition. Les duals d'un autre sous-support nécessitent leur
propre vérification complète.

Reconstruire la famille dure bH+θdH, dH=(1,−1,−1,1,1,−1,0). La positivité
produit un intervalle rationnel fermé I. Si I est vide, il n'y a pas de
transport pour ce profil/motif. Si I est non vide, CHAQUE θ∈I donne,
avec les masses douces fixées, un transport auquel SG77 s'applique.
Aucune utilisabilité simultanée des sept colonnes n'est requise pour PD.
Les masses nulles, forcées nulles, extrémités et I singleton sont incluses.

On a donc Mhat(θ)>0 sur tout I. Le besoin de tester B⊥kerMhat puis de
conserver une famille affine disparaît DANS CE contrat CP8populations ;
il reste obligatoire hors de ce contrat. Les exemples de la section6
illustrent exactement cette distinction, sans pseudo-inverse gratuit.

La stationnarité complète devient v(θ)=Mhat(θ)^−1B. Si I={θ0}, θ0 est
rationnel et v(θ0) aussi. Aucune dérivée suivant θ n'est exigée à ce point.
Si I a deux extrémités distinctes, celles-ci sont rationnelles et leurs
potentiels complètement stationnaires aussi, qu'ils passent ou échouent
les conditions de branche et les deux duals.

Pour un point INTERIEUR d'un intervalle de transport non dégénéré, les SIX
masses dont la direction dH est non nulle sont strictement positives. La
septième masse a direction0 ; elle n'est pas utilisée par le circuit. Dans
le contrat SG.1 positif elle vaut d'ailleursρS ou1−ρS>0, mais ce fait n'est
pas requis ici. La complémentarité des six masses variables à un transport
optimal les rend tendues pour le même dual. Comme dH,7=0, cela suffit au
circuit de marges qui impose directement

    xy+zu−εh x²−Lh xw=0, soit v'Dv=0.                    (SG.14)

La même équation est nécessaire à une extrémité si l'on suppose EN PLUS
que toutes les sept colonnes déclarées sont tendues pour ce même dual :
c'est une égalité de circuit des coûts, pas un argument d'Euler intérieur.
Si seules les colonnes de masse positive sont supposées tendues au bord,
SG.14 n'est pas importée. La face de masses fixe θ rationnel et la
stationnarité physique donne déjà v rationnel ; les coûts réduits complets
restent à contrôler. Cette distinction couvre aussi I singleton.

À l'intérieur, les identités IC76 restent valides sans hypothèse PD ajoutée :

    E=B'Mhat^−1B, E'=−v'Dv,
    E''=2(Dv)'Mhat^−1(Dv)≥0.

Si Dv=0 en un point, v est constant sur I. Dans la branche x>0, ceci est
impossible car (Dv)_y=−3(p+q)(2q−p)x≠0. Il existe donc au plus une racine
stationnaire intérieure par profil/support/motif, également en conservant
le paramètre dual rang5. Le rang de D est4, pas2 ; la direction isolée de
paire qui aurait rang≤2 viole les marges et reste rejetée.

La formule de Cramer donne detMhat de degré≤4 et les numérateurs v de
degré≤4. Avec N=B' adj(Mhat)B, la dérivée a un numérateur

    N' detMhat−N(detMhat)' de degré≤6.

Le terme de degré7 s'annule. Dans le cas non plat admissible, θ et v
appartiennent donc à un même corps réel de degré≤6. Aux faces de masses
rationnelles et à I singleton, le corps peut être Q. Les contraintes
douces de IC76 sont linéaires en(v,ζ) ; leur intervalle non vide admet un
point du même corps. Les transformations physiques des prix sont
polynomiales en v et ζ, donc restent dans ce corps. Tous les duals et
inégalités doivent cependant être vérifiés : aucun profil admissible ou
optimum global nouveau ne résulte de la seule stationnarité.

Ce raccord lève la condition PD de IC76 sur les transports effectifs de
cette strate canonique. Il ne rend pas réalisables les154étiquettes, ne
prouve pas la rationalité de θ, ne corrige pas LO76 qui viole x−z>0, et ne
change ni la borne universelle32 ni le degré global maximal certifié6.

## 6. Contre-exemples exacts aux extensions trop fortes

**Retirer CP dans l'énoncé sans support dur imposé.** Prendre
(l,r,a,b,s)=(3,3,2,1,+1), donc nA=(1,2,2,1), nS=(2,1,1,2). Les masses
normalisées sont aussi les masses réelles, car c/3=h/3=1 :

    couche1 : cube100=4/3, cube011=2/3, ligne21=2/3, ligne00=1/3 ;
    couche2 : cube011=4/3, cube100=2/3, ligne00=2/3, ligne21=1/3.

Toutes les marges sont exactes et les populations positives. Le graphe a
exactement les deux composantes SG.9, la matrice brute8 a rang6 et la
matrice physique5 rang4. Son noyau est engendré en coordonnées v par

    k=(1,2,−1,−1,1).

Le second membre est orthogonal au noyau ; la stationnarité primaire des
HUIT catégories a exactement la famille affine

    v=(-3/20,−27/20,6/5,27/20,0)+ξk.                      (SG.15)

Il faut conserver cette famille ; choisir un pseudo-inverse n'est pas une
classification des potentiels. Pour ξ∈(3/4,6/5), la branche stricte
x>max(z,u)>0,w>0 est satisfaite. Par exemple ξ=1 donne
v=(17/20,13/20,1/5,7/20,1). Mais la direction dure qui ajoute les lignes20
et01 et retire00et21 préserve les marges, et change le coût du carré de

    (2x)²+w²−(2x+w)²=−4xw=−17/5<0.

Le dual dur est donc impossible. CP est aussi impossible dans toute sa
période3. Ce témoin n'est ni un point-selle IG, ni un optimum irrationnel.
Il montre toutefois que stationnarité complète et branche stricte seules
ne permettent pas de déclarer la matrice PD ou tous les potentiels rationnels.

**Ne pas tester B⊥kerM.** Le profil abstrait équilibré
(2,2,1,1,0), avec masses normalisées couche1=(100:1,011:1,20:1/2,01:1/2)
et couche2=(010:1,101:1,00:1/2,21:1/2), donne encore rang4 en dimension5.
Le noyau est engendré par(−1,−1,1,1,1) et le produit avec B vaut1.
Aucune solution stationnaire n'existe. Ce profil est hors de SG.1.

**Ne regarder que le graphe dur.** Le profil CP-compatible
(5,5,3,2,−1), Q≡2mod3, admet les masses normalisées dures

    cube100=6/25,101=24/25,110=4/25,111=16/25,
    ligne00=4/5,21=1/5.

La couche dure a deux composantes, {AL0,SH0} et les six autres catégories.
Ajouter le transport produit doux, reconstruit avec les marges SG.3,
connecte les huit catégories et donne rang5 au bloc physique. Cet exemple
ne relève pas du tétraèdre hard1000 ; il réfute l'extension «la seule
couche dure est toujours connectée sous CP».

## 7. Vérification et portée

`check_classification.py` reconstruit les4140partitions des huit sommets,
les9partitions rencontrant tous les blocs, puis les8candidates déconnectées.
Les identités polynomiales exactes rejettent4candidates par le bilan bas,
2par le bilan haut,1par l+r>0,1par CP. Il reconstruit les six motifs SP51 et leurs six variations de rang4,
28identités de comptage des cellules, la projection primaire et les trois
contre-exemples. Ce calcul fini vérifie la classification ; la conclusion
sur tous les profils est la preuve SG.4–10, pas un balayage de profils.

`check_reduction_bridge.py` reconstruit indépendamment les153pinceaux
archivés de la recherche bornée76, leurs masses et leurs deux extrémités.
Il compare les déterminants et numérateurs critiques aux données gelées,
vérifie exactement les306matrices de bord et conserve leurs masses nulles.
Il ne réexécute pas la recherche CP et ne transforme aucune absence bornée
en exclusion générale. Les sources historiques restent intactes.

Interfaces, plafond540s par lancement, Python standard/Fraction seulement :

    python3 -B -m experiments.round77_singular.check_classification --output FILE_OR_DIRECTORY
    python3 -B -m experiments.round77_singular.check_reduction_bridge --output FILE_OR_DIRECTORY

Toutes les écritures suivent --output. Les sorties portent les empreintes
SHA256 de tous les scripts locaux ; le raccord porte aussi celles des deux
JSON historiques lus. Les échecs, s'il en survient, sont conservés séparément.
