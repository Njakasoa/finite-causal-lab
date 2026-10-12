# Deux garde-fous classiques sur les SDP rationnels

Cette note contient deux exemples élémentaires reconstruits localement. Leur
originalité n'est pas revendiquée. Ils ne constituent ni des modèles causaux
IG/CP/PB ni des exclusions de supports du laboratoire. Le fichier
`experiments/round76_classical/check.py` vérifie les identités finies exactes
de la preuve analytique ci-dessous, sans formalisation compilée.

## Données rationnelles et optimum irrationnel

Maximiser X12 sous X11=1, X22=2 et X symétrique positive semi-définie donne
X12≤sqrt(2), par le déterminant principal. L'optimum unique est
X*=[[1,sqrt(2)],[sqrt(2),2]]. Le dual minimise u+2v sous
Y=[[u,-1/2],[-1/2,v]] positive semi-définie. Il impose u,v≥0 et uv≥1/4.
L'inégalité u+2v≥2sqrt(2uv)≥sqrt(2), avec égalité seulement lorsque
u=2v et uv=1/4, donne l'unique optimum u=sqrt(2)/2, v=sqrt(2)/4.
On vérifie exactement X*Y*=0 et rang X*=rang Y*=1.

Les matrices diag(1,2) au primal et [[1,-1/2],[-1/2,1]] au dual sont
strictement positives définies : les deux conditions de Slater sont remplies.
Le corps des optimiseurs est exactement Q(sqrt(2)), de degré2. Des données
rationnelles, même avec unicité et Slater des deux côtés, n'imposent donc pas
des optimiseurs rationnels. Ce contre-exemple est classique et élémentaire.

## Unicité et Slater sans complémentarité stricte

Considérer le primal de dimension3 :

    minimiser X11,
    X22=1, X12-X33=0, X symétrique positive semi-définie.

Avec le produit scalaire trace, A1=E22 et A2=(E12+E21)/2-E33, le dual est

    maximiser u,
    Y(u,v)=[[1,-v/2,0],[-v/2,-u,0],[0,0,v]] positive semi-définie.

Le primal possède le point strict [[2,1,0],[1,1,0],[0,0,1]], dont les mineurs
principaux initiaux valent2,1,1. Le dual possède le point strict u=-1,v=1,
dont les mineurs principaux initiaux valent1,3/4,3/4.

La positivité semi-définie donne X11≥0. Si X11=0, la première ligne et la
première colonne sont nulles : |X1j|²≤X11 Xjj. La contrainte impose alors
X33=X12=0, donc la troisième ligne est aussi nulle. Avec X22=1, le seul
optimum est X*=diag(0,1,0). Au dual, -u≥0 impose u≤0. À u=0, le mineur
principal (1,2) vaut -v²/4, donc v=0 et Y*=diag(1,0,0) est l'unique optimum.
Les deux valeurs valent0 et X*Y*=0.

Les deux matrices optimales ont rang1. La somme des rangs vaut2<3 : la
complémentarité stricte échoue malgré Slater et l'unicité des deux côtés.

De plus, les équations KKT algébriques complexes contiennent toute la droite

    X(t)=[[0,0,0],[0,1,t],[0,t,0]], Y=diag(1,0,0), u=v=0, t∈C.

Les égalités affines et X(t)Y=0 sont identiques en t. Pour t réel, le mineur
principal (2,3) vaut -t², donc X(t) est positive semi-définie seulement pour
t=0. Ainsi l'unique optimum réel positif semi-défini ne garantit pas une
variété KKT complexe de dimension zéro. Ni l'unicité réelle, ni Slater ne
justifient seuls l'application d'une formule de degré générique.

## Antériorité et portée de l'audit

Le texte primaire de Nie, Ranestad et Sturmfels, *The Algebraic Degree of
Semidefinite Programming*, [arXiv:math/0611562](https://arxiv.org/abs/math/0611562),
est lu de façon ciblée : section2 et théorème3, section3 et preuve du
théorème7, corollaire8, énoncé du théorème10. Les conclusions de finitude,
réduction et complémentarité stricte y dépendent d'hypothèses génériques
sur les données et les strates de rang. Les exemples précédents sont des
vérifications locales indépendantes ; ils ne sont pas attribués au texte.
L'exemple4 de cet article et ses degrés particuliers ne sont pas reproduits.

La borne universelle32 et le degré maximal certifié6 du laboratoire ne sont
pas modifiés. Une réduction structurée doit traiter ses rangs, paramètres
duaux, frontières et composantes dégénérées par ses propres arguments.
