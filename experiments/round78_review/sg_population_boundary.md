# SG78 — contrelecture analytique des populations absentes

Avis analytique favorable sur la proposition racine, sous le contrat ci-dessous.
Cette note n'exécute aucun contrôle Python et ne constitue pas une formalisation
compilée. Les vérifications exactes que prépare la racine restent distinctes.
Les fichiers des tours antérieurs ne sont pas modifiés.

## Contrat et énoncé précis

Conserver les préparations, politiques adaptatives, action avant observation,
encodeur/transducteur communs, label initial seul, mémoire persistante m et
horloge publique du contrat IG/CP/PB. Fixer les paramètres avant la limite.
L'assertion concerne seulement le transport catégoriel invariant A2/S1 à T=3.

Soient l,r>0 et les populations canoniques non négatives

    nA=(l−a,a,r−b,b),
    nS=(l−a+s,a−s,r−b−s,b+s), s=±1,
    c=2l−r>0, h=2r−l>0.

L'extension de connexion à la frontière ne demande pas CP et n'utilise pas
l'intégralité ; son application au laboratoire conserve le profil entier.
Les quatre sommes de blocs AL,AH,SL,SH sont l,r,l,r. Chaque bloc contient
donc au moins un sommet présent. On garde exactement les N catégories de
population strictement positive, avec4≤N≤7 lorsqu'une catégorie est absente.

Le transport est non négatif et invariant sous échange des deux A. Dans
CHAQUE couche séparément ses marges sont celles de SG77 :

    uL,1=2c/(3l), uH,1=c/(3r),
    uL,2=h/(3l),  uH,2=2h/(3r).

Les masses de cellules peuvent être nulles ou forcées nulles. La marge nulle
d'une catégorie absente et la non-négativité retirent automatiquement toutes
les cellules qui la rencontrent. On ne conserve pas de sommet artificiellement
isolé de population nulle dans le graphe.

**Conclusion.** Le graphe sur les N catégories présentes est connecté. Sa
forme brute a pour noyau les constantes, et sa restriction à l'espace physique
de dimension N−3 est définie positive. Aucune PD de la matrice5×5 de coordonnées
historiques, ni injection de R5, n'en résulte à la frontière.

## Preuve de connexion

Tous les sommets présents ont une marge strictement positive dans les deux
couches. Une composante K non vide porte donc une masse de couche1 positive.
Noter AL,AH,SL,SH ses sommes de populations. Chaque cellule contient deux A
et un S ; les deux bilans sont

    uL,j(AL−SL)+uH,j(AH−SH)=0, j=1,2.

Leur déterminant ch/(3lr)>0 donne AL=SL et AH=SH. En couche1 une cellule
contient un haut et deux bas. Si σ1 est sa masse totale dans K,

    σ1=c AH/r, 2σ1=2c AL/l,
    AL/l=AH/r=SL/l=SH/r>0.

Chaque composante rencontre donc les quatre blocs. S'il manque une catégorie,
son bloc possède un seul sommet présent. Ce sommet ne peut appartenir à deux
composantes distinctes ; le graphe est connecté. Il n'y a ici ni recherche de
profils, ni limite de taille, ni recours à une congruence CP.

Le calcul combinatoire proposé par la racine sur80 motifs est une sur-couverture
de présence : chaque bloc offre trois choix non vides, soit3^4−1=80 motifs
hors huit catégories positives. Si k blocs ont leurs deux catégories présentes,
N=4+k et il existe C(4,k)2^(4−k) motifs. Le nombre de coupures non orientées
non triviales est

    Σ[k=0..3] C(4,k)2^(4−k)(2^(3+k)−1)
      =112+480+744+504=1840.

Ces comptes accompagnent l'argument du bloc singleton ; ils ne sont pas ses
quantificateurs. Le cas N=8 est celui de SG77, où CP exclut l'échiquier.

## Forme physique et charges

Sur les seules catégories présentes, W=diag(2nA,nS) est strictement positif.
L'énergie de triangles est

    Qβ=3W−Σ β_e γ_e γ_e',
    h'Qβh=Σ β_e Σ[i<j dans e](h_i−h_j)^2.

Les catégories répétées d'un même triangle sont comptées avec multiplicité.
Le noyau est exactement la constante par composante ; la connexion donne
ker Qβ=R·1 et rang Qβ=N−1.

Les trois jauges1A,1S,ξ, avec ξ=−r sur les bas et l sur les hauts, restent
W-orthogonales. Leurs normes carrées sont2m,m,3lrm, m=l+r. Elles sont
non nulles même pour les plus petits l,r ; leur rang vaut donc3. Poser

    H={h : <h,1A>W=<h,1S>W=<h,ξ>W=0}.

Alors dim H=N−3 et une constante globale non nulle n'appartient pas à H.
La restriction Qβ|H est PD. Les formules pondérées de SG77 restent valides
sur les sommets présents :

    L=W^−1Qβ,
    L1=0, L(1A−2·1S)=3(1A−2·1S),
    Lξ=[3−ch/(3lr)]ξ=[2m²/(3lr)]ξ.

L est auto-adjoint pour W, donc préserve H. Il n'y a aucune division par une
population nulle : ces catégories ont été retirées avant de former W^−1.

Les fréquences canoniques fL=(3a−s)/(3l), fH=(3b+s)/(3r) sont les moyennes
pondérées des marques par type. La charge δ=marque−f_type satisfait encore

    Σ nA δA=Σ nS δS=0,
    2Σ_bas nA δA+Σ_bas nS δS=3a−s−3lfL=0,
    2Σ_haut nA δA+Σ_haut nS δS=3b+s−3rfH=0.

Les sommes ignorent les catégories absentes sans modifier ces identités.
Ainsi δ∈H. Pour toute base rationnelle P de H, la stationnarité réduite

    P'QβP v=P'Wδ

équivaut aux N équations présentes QβPv=Wδ, par l'invariance de H.
Les coordonnées des catégories absentes ne sont pas des équations physiques
supplémentaires à résoudre.

## Petites tailles et limite de PD5

Un contrôle analytique explicite est l=r=1,a=1,b=0,s=+1. Les présents sont
AL1,AH0,SL0,SH1, avec N=4. Les masses réelles suivantes satisfont les marges :

    couche1 : cube100=2/3, ligne21=1/3 ;
    couche2 : cube011=2/3, ligne00=1/3.

Le graphe est connecté. W=(2,2,1,1), ξ=(−1,1,−1,1), et H est engendré par
v=(1,−1,−2,2). La somme directe des différences carrées vaut v'Qβv=20,
strictement positive. Les fréquences sont2/3 et1/3 et δ=v/3. Les deux
congruences nécessaires CP sont compatibles pour Q≡2mod3 ; aucune réalisation
CP complète ni optimalité n'est déduite de ce seul exemple de transport.

Le paramétrage historique à cinq coordonnées, restreint aux présents puis
projeté sur H, est surjectif sur H mais n'est plus injectif. En effet ses
cinq covecteurs bruts, complétés par les trois jauges, engendrent R8 ; leurs
restrictions engendrent RN. Après projection ils engendrent H. Son rang vaut
donc N−3 et son noyau a dimension8−N. La matrice5×5 ainsi obtenue a rang N−3,
pas5. Pour l'exemple ci-dessus elle a rang1.

Il faut utiliser une base du quotient physique ou conserver la famille affine
de coordonnées redondantes, sans choisir arbitrairement un pseudo-inverse.
L'énergie et les potentiels physiques présents sont uniques après les trois
contraintes ; les valeurs attribuées aux catégories absentes ne le sont pas.

## Limites de cette contrelecture

Le raisonnement n'inclut pas l=0,r=0,c=0,h=0, un bloc mode/type entièrement
absent, un transport non invariant ou des marges non séparées par couche.
Il ne change ni la borne globale32, ni les exigences de branche, d'exposition
et de réalisation. Il ne ferme aucune carte indépendante par lui-même.
Le raccord aux supports et aux coûts réduits doit tenir compte de la dimension
effective ; les preuves historiques PD5 ne sont pas transférées aveuglément.
