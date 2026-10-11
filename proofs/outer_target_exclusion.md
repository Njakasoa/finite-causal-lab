# OT36 — exclusion des branches HO d’une cible précise

La classe IG m=13,T=3,r=5,q≡39 mod60 donne l=8,f=1/3,g=4/15,
a=3,b=1,s=+1. On traite la branche stricte HO.1000/P2 de couche1 et sa
contrepartie de couche2 par échange des types. Le miroir est une réécriture
de la même cible, sans supposer q=39 dans un autre problème arithmétique.

Les deux systèmes (l,r,a,b,s) sont (8,5,3,1,+1) et (5,8,1,3,−1).
Leurs intervalles HO sont respectivement (11/10,3/2) et (9/20,4/5).
Le certificat endpoint_certificate.json donne les quatorze masses,
la matrice M et la source b à chacune des quatre extrémités. Un checker
indépendant reconstruit la base des huit catégories, puis le Laplacien
complet et les marges ; il ne réutilise pas la formule matricielle du
constructeur. Les matrices des quatre extrémités sont définies positives.
Par affinité, elles le restent sur chaque segment fermé.

Aux deux bords gauches, les potentiels dans l’ordre (x,y,z,u,w) valent

    (476022897,138998160,430827957,410021949,482203233)/1281252898,
    (6209427,917560,5891277,5763113,6224889)/17449318.

Les valeurs de Φ=xy+zu sont respectivement

    242815225413697713/1641608988633398404 > 0,
    39649616903421/304478698665124 > 0.

Pour R(τ)=bᵀM(τ)⁻¹b, la convexité HO et l’identité
R′(τ)=2cΦ(τ)/3 impliquent R′>0 sur tout l’intérieur. Aucun point critique
strict HO n’y existe. Les deux branches sont donc exclues pour cette cible.
La vérification inclut 100 coefficients matriciels, 64 marges, 50 coefficients
de variation et neuf mutations rejetées.

Portée : exclusion des branches strictes HO seulement. Les faces amputées,
ν=0, le motif1110 et les autres branches ne sont pas exclus par ce calcul.
Aucune énergie globale ni rationalité globale nouvelle ne sont annoncées.
Preuve analytique et vérification exacte séparées ; aucune formalisation
compilée et aucune nouveauté historique revendiquée.
