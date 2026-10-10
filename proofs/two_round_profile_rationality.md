# Deux tours : énergie de profil et régression quadratique ordonnée

Boucle23. Preuve analytique relue par root et Sol6.1Max ; aucune nouveauté établie.
Contrat IG inchangé, action avant observation, préparations et politiques
arbitraires avec encodeur/transducteur commun, m états et horloge externe.
Ce résultat porte sur l'énergie limite d'un profil CP fixé, pas sur la norme
optimale à q fini. Le coefficient global à deux tours était déjà connu.

## TR.1 — Réduction des profils et du polytope

Fixer T=2,m>=2,0<r<m,l=m−r. Un profil rationnel delta satisfaisant CP
éventuellement dans une classe de q a sommes nulles par mode et total haut
nul. Si r<l, k=0 et d*_H=0 : CP impose delta_H>=0, donc delta_H=0 partout.
Si r>=l, k=1 et d*_L=q : CP impose delta_L<=0, donc delta_L=0 partout,
puisque les sommes modales et le total haut sont nuls. Chaque bloc restant
a lui-même somme nulle. Poser n=max(l,r), alpha=|l−r|/n∈[0,1), et appeler
u,v∈Q^n les deux blocs restants (blocs hauts lorsque r=l).

Pour r<l, les cellules LL,LH,HL sont actives. Les degrés imposent :
LL a toutes ses marges égales à alpha ; LH a marge r/l sur chaque ligne
basse et1 sur chaque colonne haute ; HL est son analogue transposé.
Ces trois transports sont indépendants. Lorsque r>l, échanger haut et bas :
HH a marges alpha et les deux blocs croisés ont leurs marges imposées.
Lorsque r=l, seuls les blocs croisés subsistent, alpha=0.

Moyenner B par toutes les permutations du bloc à profil nul dans CHAQUE mode
n'augmente pas l'énergie (convexité en B). Cela rend chaque bloc croisé
uniforme et conserve le bloc variable, qui s'écrit alpha C avec C doublement
stochastique n×n. Pour alpha=0 ce bloc est absent. Le Laplacien restreint
aux fluctuations de somme nulle du bloc variable est donc

    L_C = [[I,−alpha C],[−alpha C',I]].                (TR.1)

Le profil est nul dans les autres sous-espaces invariants. L'énergie complète
est exactement (u,v)' L_C^(-1)(u,v). Cette matrice est positive définie car
||C||_2<=1 et alpha<1. Pour alpha=0, l'énergie vaut ||u||²+||v||²,
y compris les éventuels noyaux du Laplacien complet dans le cas r=l.
La moyenne de B justifie l'égalité des minima, pas seulement une borne.

## TR.2 — Un seul cône de tri suffit

Soient u↑ et v↑ les valeurs triées indépendamment dans l'ordre croissant,
et R la permutation qui renverse n coordonnées. Poser

    H_alpha=[[I,−alpha R],[−alpha R,I]],
    K={ (x,y): x_1<=...<=x_n, y_1<=...<=y_n,
                  somme x_i=somme y_i=0 }.

Alors l'énergie optimale du profil est exactement

    F(u,v)=max_(x,y∈K) [2u↑·x+2v↑·y−(x,y)'H_alpha(x,y)]. (TR.2)

Preuve : minimax convexe avec ensemble compact des C donne
F=max_(x,y) 2u·x+2v·y−N(x,y), où
N=||x||²+||y||²−2alpha min_C x'Cy. Le minimum du produit scalaire est
atteint par le couplage antitrié (inégalité de réarrangement). Donc, pour
x,y croissants, N=(x,y)'H_alpha(x,y). N est invariant par permutations
indépendantes ; trier x dans le même sens que u, et y comme v, augmente
les termes linéaires sans changer N. Les contraintes de somme sont préservées.
Cela prouve TR.2. L'inégalité ||C||<=1 donne coercivité uniforme, donc le
maximum existe. H_alpha est rationnelle définie positive.

## TR.3 — Rationalité, construction et structure par morceaux

Le maximiseur unique de TR.2 satisfait les KKT d'un programme quadratique
rationnel à contraintes linéaires. Fixer les égalités de coordonnées actives
au maximiseur ; sur ce sous-espace rationnel, la stationnarité est un système
linéaire rationnel inversible après choix d'une base. Sa solution, et la
valeur F, sont donc rationnelles. Le multiplicateur des autres contraintes
est nul ; c'est pourquoi cette restriction donne la bonne stationnarité.
Une énumération finie des partitions contiguës dans x et y, avec vérification
des inégalités et multiplicateurs, fournit un algorithme exact. Aucune
polynomialité de cette implémentation par énumération n'est affirmée.

Plus précisément, sur chaque région de tri de u,v et chaque ensemble
admissible de contraintes actives, le maximiseur est linéaire rationnel en
(u,v), et les conditions KKT sont des inégalités linéaires rationnelles.
La valeur F est donc une forme quadratique rationnelle par morceaux sur une
subdivision conique polyédrique rationnelle. Aux frontières, les valeurs
coïncident par unicité et continuité. Cette description vaut pour toutes les
charges rationnelles centrées u,v ; CP sélectionne celles qui représentent
un profil entier éventuel du contrat causal.

Il existe aussi un C optimal rationnel. Prendre le potentiel rationnel obtenu ;
les contraintes C>=0, marges1 et L_C h=(u,v) sont linéaires rationnelles.
Le minimax et l'atteinte primale garantissent leur faisabilité : à une paire
optimale, h atteint le supremum quadratique de C. Un polytope rationnel
non vide contient un point rationnel. Recomposer les blocs croisés uniformes
donne un B rationnel. Les certificats contrôlent directement inverse et dual.

## TR.4 — Portée

Tous les profils CP à T=2 ont une énergie optimale rationnelle ; un candidat
irrationnel de ce type doit donc avoir T>=3. Cela ne démontre pas la rationalité
pour T>=3, ni pour des profils arbitraires qui violent les contraintes CP
persistantes. La rationalité des constantes globales à deux tours était déjà
établie par leur formule explicite ; l'apport ici est une description de
TOUS les profils fixés admissibles et de leur énergie par morceaux.
Réarrangement, minimax et programmation quadratique sont des outils classiques.
La nouveauté de l'application est non établie, et aucune formalisation compilée
n'est annoncée.

## TR.5 — Vérifications exécutées

Seize profils CP, dont onze avec des multiplicateurs d’ordre strictement
positifs, sont construits en Fraction. Le vérificateur indépendant contrôle
les graines entières, les degrés de couches, L_B h=delta et un dual global
sur les300cellules centrales cumulées. Il ne dépend pas du générateur ni
de son solveur quadratique. Cela certifie les minima de ces profils sur P,
sans utiliser un résultat numérique de tri comme prémisse. La portée pour
tous m,r,u,v repose sur TR.1–3. Voir experiments/round23/two_round.json,
certificates/two_round_ordered_profiles.py et literature/round23.md.
