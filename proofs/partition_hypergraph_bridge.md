# Calendriers de partitions et pondérations normales d'hypergraphes

10 octobre 2026. **Antécédent couvrant identifié.** Le calcul spectral d'un
calendrier est une application des pondérations alpha-normales de Lu–Man,
*Connected Hypergraphs with Small Spectral Radius*, arXiv:1402.5402v3,
lemmes3–4. Il n'est pas présenté comme un nouvel outil spectral. L'audit et
les conventions de normalisation sont détaillés dans `literature/round6.md`.

La preuve ci-dessous rend la réduction explicite, y compris les arêtes
multiples et les composantes. L'étape distincte qui la relie à tous les
transducteurs est la forme normale opérationnelle de
`preparation_robust_encoding.md` ou de `partition_refresh.md`.

## 1. Traduire un calendrier

Un calendrier de T partitions P_0,...,P_(T-1) définit un hypergraphe H :

- un sommet (t,B) pour chaque bloc B de la partition au temps t ;
- une arête e_i pour chaque label i, contenant les T blocs qui le contiennent.

H est T-parti et T-uniforme. Deux labels peuvent avoir la même arête : ils
restent deux arêtes distinctes. Le nombre de sommets dans chaque partie
est au plus m dans le modèle avec encodeur informé. Les sommets isolés
éventuels sont inutiles et peuvent être retirés.

La probabilité d'émettre i depuis le bloc B est précisément un poids
d'incidence b((t,B),e_i). La normalisation des noyaux donne

`sum_(e contenant v) b(v,e)=1` pour chaque sommet v.

Le succès conditionnel du label i est le produit des T poids de son arête.
L'ordre des parties ne change pas ces produits, même si la loi complète
des sorties du simulateur change.

## 2. Théorème spectral à exigences pondérées

Soient d_e>0 les exigences de chaque arête. Pour T>=2, définir

`Lambda(H,d)=max_(x>=0,sum_v x_v^T=1) T sum_e d_e^(1/T) prod_(v in e)x_v`.

Alors

`max_b min_e [prod_(v in e)b(v,e)/d_e] = Lambda(H,d)^(-T)`.   (HB.1)

Dans la convention de Lu–Man, pour d_e=1, le rayon rho vaut
(T-1)! Lambda. Le facteur factoriel doit donc être conservé lorsqu'on
compare les formules des deux textes. À T=2, Lambda est le rayon de
la matrice d'adjacence du graphe biparti pondéré, donc la norme singulière
de A_ab=sum_(e reliant a,b)sqrt(d_e). Pour d_e=1 seulement, A compte les
labels et ses coefficients sont entiers.

### Borne supérieure sur le succès

Supposer que tous les produits d'arête sont au moins s*d_e. AM-GM donne,
pour tout x admissible,

`T*d_e^(1/T)*prod_(v in e)x_v <= s^(-1/T)*sum_(v in e)b(v,e)*x_v^T`.

Sommer sur les arêtes et utiliser les normalisations aux sommets donne
`Lambda<=s^(-1/T)`, soit s<=Lambda^(-T). Cela fonctionne terme à terme
pour des arêtes parallèles aussi bien que pour un hypergraphe simple.

### Atteinte

Traiter d'abord une composante connexe avec au moins une arête. Un maximum
du polynôme est atteint par compacité. Il peut être pris strictement positif.
En effet, si son support est propre, la connexité donne une arête comportant
à la fois des coordonnées positives et k coordonnées nulles, avec1<=k<T.
Ajouter une petite valeur delta aux coordonnées nulles crée un gain positif
d'ordre delta^k, tandis que la renormalisation sous sum x_v^T=1 coûte
seulement O(delta^T), contradiction. Tous les coefficients d_e^(1/T) sont
strictement positifs.

La stationnarité au maximum positif donne, avec Lambda la valeur optimale,

`Lambda*x_v^T=sum_(e contenant v) d_e^(1/T)*prod_(u in e)x_u`.

Le multiplicateur est bien Lambda en sommant sur les sommets et en utilisant
l'homogénéité. Définir alors

`b(v,e)=d_e^(1/T)*prod_(u in e)x_u / (Lambda*x_v^T)`.

Les poids sont positifs et somment à un à chaque sommet. Sur chaque arête,
leur produit vaut exactement d_e/Lambda^T. Cela atteint la borne.

Pour un hypergraphe déconnecté, Lambda est le maximum des valeurs de ses
composantes : le polynôme et la contrainte se décomposent, et l'homogénéité
de degré T répartit linéairement la masse de norme entre les composantes.
Utiliser la construction positive dans chacune donne partout un succès
au moins Lambda_global^(-T), avec égalité dans une composante maximale.
Aucune inégalité stricte issue d'une composante ne doit être étendue sans
condition à l'ensemble déconnecté.

Pour T=1, (HB.1) se lit séparément : chaque label est une arête à un sommet,
Lambda=max_v sum_(e contenant v)d_e, et distribuer les émissions proportion-
nellement à d_e dans chaque bloc atteint1/Lambda. Aucun argument différentiel
sur un support intérieur n'est nécessaire dans ce cas.

## 3. Deux problèmes opérationnels, deux contraintes de parties

**Toutes préparations avec encodeur informé.** Prendre d_e=1 et au plus m
sommets dans chaque partie. Le minimax robuste est

`s(n,m,T)=1 / [min_H Lambda(H,1)]^T`,

le minimum portant sur les T-partis T-uniformes à n arêtes étiquetées,
avec multiplicité permise, et au plus m sommets par partie. Le code initial
f_0 et les mises à jour réalisent exactement ces calendriers. Le résultat
porte sur tous les transducteurs uniquement grâce à la forme normale prouvée.

**Préparation fixe et coût diagonal C_P(d).** La première partie possède
un seul sommet, incident à toutes les arêtes : ses poids sont les premières
probabilités a_i. Les T-1 autres parties ont au plus m sommets. Pour ce
calendrier enraciné, le plus grand facteur s tel que q_i>=s*d_i avec une
loi normalisée est1/C_P(d), par homogénéité du coût et normalisation.
L'identité (HB.1) donne donc

`C_P(d)=Lambda(H_P,d)^T`.                                  (HB.2)

Pour m=1, toutes les arêtes sont parallèles et (HB.2) se réduit à
`C(d)=(sum_i d_i^(1/T))^T`, la région diagonale de rang un déjà connue.
Cela retrouve les résultats antérieurs sans revendiquer un nouveau théorème
de Perron ou une nouvelle dualité géométrique.

## 4. Portée de l'antécédent

Le papier de Lu–Man traite les hypergraphes simples. Ici les arêtes restent
étiquetées et peuvent être parallèles ; la preuve AM-GM et la construction
variationnelle ci-dessus vérifient explicitement cette extension. Les poids
strictement positifs d_e se traitent par coefficients d_e^(1/T). Les exigences
nulles peuvent être supprimées avant de construire H si au moins une
exigence reste positive. Le cas d identiquement nul se traite séparément
par C_P(0)=0, sans minimum sur un ensemble vide d'arêtes.

L'identification du maximin à calendrier fixé est donc couverte par une
méthode spectrale connue. Minimiser sur les calendriers sous contraintes de
parties reste un problème combinatoire. La classification opérationnelle,
les quantificateurs de préparation, les seuils entiers et les conséquences
pour la mémoire doivent être comparés aux résultats d'hypergraphes correspondants.
Une traduction nouvelle de vocabulaire seule ne suffit pas à constituer
une percée. L'audit de cette connexion est conservé comme résultat positif,
pas comme absence d'antériorité.
