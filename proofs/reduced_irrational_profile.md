# Profil irrationnel réduit : amplitudes (4,5,6)

Lot24 réduit, 10 octobre2026. Preuve par certificat primal/dual algébrique,
vérificateur indépendant et encadrement rationnel. Aucune formalisation
compilée ni nouveauté historique n'est revendiquée.

## Contrat, profil et faisabilité

Même contrat IG : UN encodeur et UN transducteur communs à TOUTES les
préparations et politiques adaptatives, action avant observation i+u modulo n,
label lu seulement à l'initialisation, m états persistants avant/après émission,
horloge externe et aucune graine extérieure persistante. Les masses limites
B sont des incidences ; elles ne sont pas directement des noyaux opérationnels.

Fixer m=4,T=3,r=1 et q≡2mod3. Les charges centrées du profil sont

    delta1=(-4,0,4,0), delta2=(-5,0,5,0), delta3=(-6,0,6,0).

Les trois premières coordonnées sont basses, la quatrième haute. La couche0
contient27cellules et impose les degrés(1/3,1/3,1/3,0) dans chaque mode ; la
couche1 contient27cellules et impose(2/3,2/3,2/3,1). Ces marges sont séparées
PAR COUCHE. Le polytope complet P a54cellules et aucune restriction de
symétrie n'est ajoutée aux concurrents.

Les degrés entiers de couche0 valent(q−2)/3+delta_ti en bas et zéro en haut.
Leur non-négativité force q≥20, à cause de la charge−6. Réciproquement,
tous ces degrés sont entre0etq pour chaque q≥20 dans la classe ; leurs
sommes modales valent q−2. CP donne donc une réalisation pour chaque tel q.
Le certificat contient des tenseurs entiers complets à q20etq26. Ce second
choix satisfait aussi la clause q0≥2mT=24 de la définition IG des graines.

## Valeur exacte et témoin

Soit v l'unique racine dans(3597/1000,3598/1000) de

    P(v)=649v⁴−8064v³+20448v²−5184v+20736.

Les signes de P aux bornes sont opposés et P' est strictement négatif sur
cet intervalle, par arithmétique d'intervalles rationnels. P est irréductible
modulo7, donc sur Q. Poser

    theta=v−3, H=144−18v−v²,
    p=(324−36v)/H, d=−2/v, z=(432−81v)/H,
    x=(p+d)/2, y=(p−d)/2.

Alors0<theta<1,0<x<y<z. Le potentiel est

    h=(-x,0,x,0; −y,0,y,0; −z,0,z,0).

La couche0 porte(1−theta)/6 sur les six permutations de(0,1,2), et theta/3
sur(0,0,2),(2,2,0),(1,1,1). Pour chaque position de l'indice haut3 dans la
couche1, mettre1/3 sur les trois couples bas(0,2),(1,1),(2,0). Les18masses
positives satisfont exactement AB=b et L_Bh=delta. La relation de mélange
suit de

    4pz−3p²+3d² = 12P(v)/(v²H²) = 0.

L'énergie obtenue est

    E=delta'h=(8100−1296v)/H+2/v ≈52,4033740715007.

## Optimalité globale et degré quatre

Le certificat fournit un dual y à24coordonnées dans Q[v]/P. Pour chacune
des54cellules e, il vérifie

    (A'y)_e >= Q_e(h),
    Q_e(h)=3 sum_(i∈e)h_i²−(sum_(i∈e)h_i)²,
    b'y=E,
    B_e[(A'y)_e−Q_e(h)]=0.

Pour tout C∈P, la représentation variationnelle, valable aussi avec valeur
infinie ou Laplacien singulier, donne donc

    énergie(C) >= 2delta'h−h'L_Ch >= E.

Le témoin B atteint E. Ce dual global suffit ; aucune formule universelle
pour le transport antitrié de la couche haute n'est utilisée.

L'énergie annule exactement

    Q(E)=2025E⁴−406701E³+30389427E²−999141867E+12161336473.

Le résultant en v de P(v) et

    −288+(144E−8064)v+(1298−18E)v²−Ev³

donne ce polynôme primitif. Modulo2, Q devient X⁴+X³+X²+X+1, qui est
irréductible : pas de racine dans F2 et pas de facteur X²+X+1. Q est donc
le polynôme minimal de E, de degré4. L'intervalle(52403/1000,52404/1000)
isole E : signes opposés et Q' strictement positif sur cet intervalle.

## Unicité et témoins rationnels

Tout optimum est porté sur les20cellules dualement tendues et satisfait
L_Ch=delta. La matrice de ces équations et des marges a rang20. Un mineur
20×20 reste non nul modulo23, avec v envoyé sur8, racine de P modulo23.
Tous les dénominateurs sont inversibles ; le déterminant du mineur vaut7
modulo23. Le primal optimal est donc unique. Les cellules7et13, tendues
mais absentes du support positif, sont forcément nulles.

Le fichier `rational_bounds.json` contient aussi18masses rationnelles
positives, un potentiel rationnel résolvant exactement l'équation inverse
et un dual rationnel corrigé sur toutes les cellules. Ils encadrent E avec
largeur strictement inférieure à2^−100. Ces bornes ne prouvent pas à elles
seules l'irrationalité ; celle-ci repose sur le polynôme minimal et le
certificat algébrique.

Le coefficient IG au profil fixé est9E/512. Ce profil n'est pas équilibré
au sens de BR et la classe contient le profil nul. Sa constante globale
IG vaut donc zéro ; aucune irrationalité de la constante globale n'est
établie par cette construction réduite.

## Vérification et reproduction

`experiments/round24_reduced/verify.py` n'importe ni constructeur ni solveur.
Il utilise une enclosure par puissances distincte de Horner dans le générateur,
reconstruit les marges,54inégalités, équations inverses, polynômes, graines,
complémentarité et mineur d'unicité. Sept altérations sont rejetées.

```bash
python3 -B experiments/round24_reduced/reproduce.py
python3 -B experiments/round24_reduced/verify.py experiments/round24_reduced/certificate.json --rational experiments/round24_reduced/rational_bounds.json
```

Les quatre artefacts exacts sont régénérés aux octets identiques ; Python
standard, un seul processus de calcul, plafond480secondes par expérience.
Le lot antérieur `round24_asymmetric` demeure gelé et intact.
