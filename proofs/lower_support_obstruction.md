# LP42 — structure du polynôme critique sur les supports bas

Preuve analytique appuyée par reconstruction rationnelle exacte ; le
contrôle indépendant des quatre domaines est PASS,96mutations rejetées.
Cette note ne ferme pas les supports π0/p00 et ne construit aucune
selle admissible. Aucun changement de l'interface IG/CP : action avant
observation, un même transducteur pour toutes préparations et politiques,
horloge externe et aucune mémoire ou graine persistante gratuite.

## Contrat et normalisation

On conserve le contrat [LD42](lower_support_determinant.md) : T3,k1,
l,r,a,b entiers, s∈{−1,+1}, huit
catégories A/S strictement positives, c=2l−r>0, h=2r−l>0. Le support dur
est 1000/P10, x=w=X>max(z,u)>0 ; le support doux est contenu dans π0 ou
p00 du triangle bas. Les masses nulles sont permises. Poser
α=a/l, ρ=b/r, p=1/l, q=1/r, λ=z/X et ν=u/X. Les supports bas ne
dépendent pas de l'ordre entre λ et ν. Le contrat comprend aussi ν=λ
lorsque le support reste contenu : 0<p00=λ(1−λν)<λ et les écarts
p10−p00=λ², p01−p00=λν restent stricts. Aucune nouvelle colonne n'y
apparaît. Les collisions avec des colonnes supplémentaires de masse
positive restent exclues du contrat.

Les six marges déterminent les six masses douces ; les paramètres durs
θ,η s'annulent polynomialement dans la projection

    Pλ(X,U)=(X,X−λU,λX,U,X),
    Mhat=9pq(p+q)M, bhat=3pq b,
    K=PλᵀMhat Pλ, d=Pλᵀbhat, D=detK,
    NX=K11 d0−K01 d1, NU=K00 d1−K01 d0,
    N=d0 NX+d1 NU, C=N′D−ND′.

Les amplitudes physiques valent 3(p+q)(NX,NU)/D. LD42 établit D>0
pour λ∈[0,1) sur les deux supports ; ceci ne prouve aucune positivité
de la matrice 4×4 de Claude. La stationnarité complète implique C=0
par dérivation tangentielle du vrai couplage fixé. Cet argument vaut
pour tout sous-support contenu, sans imposer que son vrai prix soit
exactement 0 ou p00. LD42 exclut donc ici le cas singulier D=0 avant
toute inversion. Les supports voisins contenus sont exactement les
phases −1,0,1 pour π0 et 1,2,3 pour p00, dans les deux ordres. Le
complément TP39.4 conserve λ,ν, échange le signe de s et les triangles,
envoie 1000 sur1110 et π sur2λ−π ; les supports correspondants sont
donc π2λ et p11 du triangle haut de1110. Le contrôle indépendant
[`check_contract.py`](../experiments/round42/check_contract.py) vérifie
les douze identités de marges, les quatre rangs6, les inclusions et
les quatre compléments. Aucune conclusion sur le support extrême
1000/π2λ ne découle de ce complément.

## Tranches intérieures et unicité éventuelle

Le facteur p+q se retire exactement de C. Écrire, à paramètres fixés,

    C(λ)/(p+q)=Σ(j=0..6) b_j B(j,6)(λ).

La couverture nécessaire est auditée indépendamment : quatre domaines,
42 simplexes, 240 faces, 402 chaînes orientées. Les contraintes sont
nécessaires aux huit populations entières, aux marges dures et aux six
masses douces ; les domaines ne sont pas présentés comme une
classification de profils réalisables CP.

La reconstruction de leurs 1 759 590 coefficients, aux degrés17 en
(α,ρ,p,q) et6 enλ, donne
b0>0 et b1,…,b5≥0 pour les tailles finies et c,h>0. La stricte positivité
de b0 est certifiée par toutes les 31 faces non vides de chaque simplex :
toute face nulle est contenue dans p=0, q=0, 2p=q ou 2q=p. Les 1559
coefficients négatifs du certificat complet portent tous l'indice j=6.
Cela ne donne aucun signe à b6=C(1)/(p+q).

Si b6≥0, C est strictement positif sur [0,1). Si b6<0, il possède
exactement une racine simple dans (0,1). En effet, avec
t=λ/(1−λ)>0, l'équation critique devient

    −b6=Σ(j=0..5) binom(6,j) b_j t^(j−6).

Le membre droit est strictement décroissant, de +∞ à 0, puisque b0>0.
Sa dérivée est strictement négative, ce qui établit aussi la simplicité
de la racine. Une vraie stationnarité impose donc C(1)<0. Le signe
du polynôme terminal est une contrainte nécessaire nouvelle ; il ne
peut pas être remplacé par une hypothèse de positivité universelle.

La restriction λ=Z/2 admet également 1 759 590 coefficients tous≥0 :
1 476 741 strictement positifs et282 849 nuls. Si b_j désigne un
coefficient de la base enλ, ses coefficients restreints sont

    b'_j=2^(−j) Σ(k=0..j) binom(j,k) b_k.

Le constructeur multiplie ces coefficients par64, facteur positif,
et contrôle une deuxième identité Bernstein inverse. Toutes les faces
nulles pour0<Z<1, la tranche Z=0 et la tranche Z=1 sont contenues
dans les mêmes frontières de taille ou de rapport interdites. Le bord
λ=1/2 est aussi reconstruit directement avant substitution affine, et
son empreinte primitive est comparée à celle de la restriction.
Ainsi C>0 sur [0,1/2], bords inclus. Toute vraie stationnarité sur ces
supports impose donc

    λ>1/2, C(1)<0, et λ est l'unique racine simple dans(0,1).

Ce résultat traite les matrices singulières par LD42 et les masses
nulles par support contenu. Il ne prouve aucune admissibilité de
l'unique racine éventuelle.

## Contre-exemple exact à la conjecture de signe

Le profil (l,r,a,b,s)=(28,55,15,2,−1) a c=1,h=82. Ses populations sont
(13,15,53,2) et (12,16,54,1), toutes positives. Il appartient à la
relaxation nécessaire π0. Le raccord arithmétique IG donne une vraie
classe calendrier Q≡1380 modulo2310 ; f=23/42 et g=1/33. Pour une
vérification directe, A=cQ−r=1325 et les parties fractionnaires de
2A/(3l) et A/(3r) donnent exactement ces fractions.

Noter Cphys le critique de la normalisation physique non dégagée du
modèle39. Les deux normalisations sont reliées par
C=[9pq(p+q)]³(3pq)² Cphys, facteur strictement positif indépendant deλ.
On obtient

    Cphys(0)=70554663959563037696/34674240602925 >0,
    Cphys(1)=−11210653856924179648/76283329326435 <0.

Sturm isole exactement une racine dans

    [536253034535/549755813888,
     1072506069071/1099511627776].

À cette racine, D,X,U,STu,STw et X≤1/2 satisfont leurs signes requis,
et les cinq résidus après reconstruction de θ,η sont exactement nuls.
En revanche ν>1 et U>1/2 ; les huit masses dures ont les signes
(+,-,-,+,+,-,-,+). Il s'agit d'une racine projetée inadmissible, pas
d'une selle, et encore moins d'un optimum global irrationnel.

Les cinq autres perturbations fixées avant calcul présentent la même
obstruction. Les trois contrôles s=+1 ne sont pas réalisables IG par
parité et restent explicitement des profils entiers formels. Aucun
argument exhaustif ne découle de ces six profils.

Le contrôle indépendant root réfute aussi la conjecture forte sur le
domaine nécessaire p00 d'une vraie classe IG :
(l,r,a,b,s)=(330001,462001,113333,151667,−1),
Q≡200105441376 modulo457382376003. Les deux témoins ont C<0 au point
rationnel λ=999999/1000000, avec D>0 et NU>NX>0. Leurs signes sont
reconstruits exactement depuis les produits extérieurs39 dans
[`sign_counterexample_verification.json`](../experiments/round42/sign_counterexample_verification.json).
La réfutation porte sur la conjecture de signe sur les domaines
nécessaires, et non sur la positivité à tous les points physiquement
admissibles : ces témoins violent justement ν<1.

## Vérification et reproduction

Le constructeur utilise les différences de paires40. Le contrôleur
reconstruit indépendamment K,d,N,D,C depuis les produits extérieurs39,
puis vérifie les coefficients, les facteurs positifs, les deux identités
inverses et toutes les faces nulles. Une reconstruction complète par
domaine est réutilisée pour les mutations. Le statut final et les
commandes figurent dans le dossier
[`round42_lower`](../experiments/round42_lower/README.md).
`verification_all.json` donne quatre PASS en215,976s,24mutations
rejetées par domaine ; les3mutations de manifeste sont distinctes.
Cette vérification scientifique est ciblée, pas une réexécution des
anciens lots. La première différence tuple/liste JSON est conservée
avec sa correction ; aucun coefficient n'a été changé pour l'obtenir.

## Limites et prochaine action

Les certificats de tranches ne ferment ni le domaine C(1)<0, ni les
bornes de θ,η et les huit masses à la racine unique. La queue du gap
NU−NX ne possède pas le certificat simple tenté sur [1/2,1] ; cet échec
de représentation n'est pas un contre-exemple physique. Une obstruction
complémentaire doit employer la dominance ν<1 ou les masses reconstruites.
Les deux essais supplémentaires Rz−2ρδ et Rz−2αSδ échouent aussi en
représentation Bernstein sur les42cartes de[1/2,1] ; ils restent
archivés sans conclusion sur le signe réel. À une stationnarité physique,
Rz=νRy et0≤Ry/δ≤min(2ρ,2αS), δ>0, donc leur stricte positivité aurait
suffi. Les échecs n'autorisent ni une fermeture ni l'annonce d'une selle.
La rationalité générale, la nouveauté et une formalisation compilée
restent non établies.
