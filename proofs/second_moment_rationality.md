# Quotient des moments et une famille rationnelle à trois tours

Boucle23. Propositions issues de ClaudeOpus5.5High puis vérifiées et
précisées par root ; formule MS relue par Sol6.1Max. Même contrat IG/CP,
encodeur et transducteur communs à toutes préparations et politiques,
action avant observation, m états persistants, horloge externe. Aucune
nouveauté établie, aucune formalisation compilée.

## SQ — Le quotient des formes quadratiques suffit

Dans les notations AO, pour un support J, poser

    S(z)=Σ_e z_e c_e c_e',   R_z(x)=x'S(z)x,   z∈ker(A_J).

Si l’image des R_z, restreints au sous-espace rationnel des jauges U, est
engendrée par des produits de formes linéaires rationnelles qui proviennent
de tels z, tout optimum fini dans l’intérieur relatif de P_J a une énergie
rationnelle et admet un témoin rationnel. Il n’est pas nécessaire que les
z choisis engendrent eux-mêmes tout ker(A_J).

Preuve : la stationnarité annule chaque produit au potentiel optimal x*.
Choisir un facteur nul de chacun définit H rationnel contenant x*. Toutes
les restrictions R_z|H sont nulles par l’hypothèse d’engendrement. Les
restrictions Q_w|H sont donc constantes sur P_J. Choisir une référence
rationnelle strictement positive sur J ; les équations normales sur H
ont une solution rationnelle x0. L’argument du noyau commun d’AO.2 donne
Q_(w*)x0=f, puis le programme linéaire rationnel de récupération fournit
un primal rationnel. La version avec arbre récursif fonctionne de même
en factorisant une base de l’image, plutôt qu’une base du noyau entier.

En particulier, les directions où R_z|U=0 ne sont jamais une obstruction.
Dans les coordonnées étiquetées par mode, S(z) a blocs diagonaux nuls et
ses autres blocs sont les marges deux à deux. Après compression regroupant
plusieurs modes, les comptes c_e peuvent dépasser1 : la diagonale de S(z)
n’est plus nécessairement nulle. SQ utilise la forme complète et reste
valable dans ces coordonnées. Cette distinction corrige la formulation
abrégée de la réponse Claude.

## SW — Une condition d’échange nécessaire, classique

Travailler ici avec les cellules étiquetées. À un point-selle (B*,x*), B*
minimise Σ B_e s_e(x*)² sur P. Couper les modes en I et son complément.
Prendre deux cellules positives a=(sigma,tau), b=(sigma',tau') telles
que sigma,sigma' aient le même nombre d’indices hauts, de même que tau,tau'.
Les cellules croisées c=(sigma,tau'), d=(sigma',tau) restent dans la même
couche. Déplacer epsilon de a,b vers c,d conserve les marges par couche.
En notant X et Y les sommes des potentiels dans les deux parties, le coût
varie de

    −2epsilon [X(sigma)−X(sigma')][Y(tau)−Y(tau')].

L’optimalité impose donc que le produit soit <=0. C’est une adaptation
contrainte de la Σ-contre-monotonie connue, avec conservation des couches ;
voir Puccetti–Wang, définition3.8 et preuve du théorème3.7, auditées dans
literature/round23.md. Cette condition est nécessaire, pas suffisante.

À T=3, fixer un sommet du troisième mode et les types des deux autres.
Si les potentiels sont injectifs sur les blocs concernés, le support de
la fibre est antitrié. Son graphe biparti est une forêt : dans un cycle,
la ligne maximale et ses deux colonnes voisines imposeraient un ordre
contradictoire. Pour une couche donnée, les blocs de types possibles
sont disjoints. Une circulation dont deux marges doubles partageant le
mode fixé sont nulles est donc nulle dans chaque fibre. Ainsi toute
circulation non nulle de ce support a au moins deux marges doubles non
nulles. L’injectivité est essentielle ; ce corollaire ne classe pas les
circuits transverses ni leurs supports optimaux.

## MS.1 — Une réduction exacte à trois variables

Fixer m=4,T=3,r=1,q≡2mod3 et un profil dont le sommet haut a charge0
et dont les trois charges basses ont le même multiensemble entier centré
d=(d1,d2,d3) dans chaque mode. Relabeller indépendamment les trois blocs
bas pour avoir d1<=d2<=d3. CP est finalement satisfait : par exemple
q0=2+3 max|di| donne des degrés bas (q0−2)/3+di entre0etq0 ; la période3
conserve l’intégralité, et les bornes persistent lorsque q croît.

Dans le dual IG, la moyenne des potentiels par permutation des modes ne
diminue pas l’objectif concave. On peut donc prendre les mêmes potentiels
bas u=(u1,u2,u3) dans chaque mode et le potentiel haut −s, où s=Σu.
La couche0 a masse1 et marges basses1/3. Jensen donne un coût minimal s²,
atteint par les trois permutations cycliques de u, de masses1/3.

La couche1 a trois groupes, selon le mode haut. Après symétrisation,
chaque groupe est un transport symétrique à trois lignes de marges1/3.
Le transport antitrié minimise le carré de la somme. Pour u1<=u2<=u3,
le coût total de cette couche vaut 2u2²+(2u2−s)². L’invariance du coût
sous permutation de u et le réarrangement du terme linéaire permettent
ce tri sans perdre le maximum. L’énergie optimale du profil est donc

    E(d)=max_(u1<=u2<=u3) [6d·u−u'Mu],
    M=[[16,9,7],[9,14,9],[7,9,16]].                   (MS.1)

M a valeurs propres5,9,32 et est définie positive. Le même calcul vaut
pour toute charge rationnelle centrée ; CP détermine ensuite quelles
charges sont réalisées dans une classe entière donnée.

## MS.2 — Formule explicite sur tous ces profils

La solution libre est

    u=((5d1−2d2)/15, 3d2/5, (5d3−2d2)/15).

Les deux inégalités d’ordre donnent exactement :

| Région des charges triées | Énergie optimale |
|---|---|
| 11d2>=5d1 et 5d3>=11d2 | d1²+d2²+d3²+(6/5)d2² |
| 11d2<5d1 | 27d3²/16 |
| 5d3<11d2 | 27d1²/16 |

Les deux régions strictes sont disjointes : la première exige d2<0,
la seconde d2>0. Dans la première, u1=u2=−3d3/16 et u3=3d3/8 ; dans
la seconde, u1=3d1/8 et u2=u3=−3d1/16. Les KKT donnent des multiplicateurs
non négatifs respectivement3(5d1−11d2)/8 et3(11d2−5d3)/8 pour l’objectif
u'Mu−6d·u. Les valeurs coïncident aux frontières. Ces trois calculs prouvent
la formule, y compris d=0.

Un primal rationnel existe : le potentiel optimal est rationnel, l’atteinte
primal/dual fournit un B réel satisfaisant L_Bh=delta, et ces contraintes
avec les marges sont linéaires rationnelles. Un point rationnel en découle.
Dixcertificats indépendants contrôlent540inégalités duales centrales,
les équations inverses, CP et les trois branches, avec quatre corruptions
rejetées. La preuve générale repose sur MS.1–2, pas sur ces dixcas.

Cette famille exclut les mêmes multiensembles modaux comme candidats à
une énergie irrationnelle dans ce petit problème. Elle ne traite ni les
profils modaux différents, ni le minimum sur tous les profils, ni l’optimum
à q fini. La classe entière contient déjà le profil nul atteignant GH ;
aucune nouvelle constante globale positive ne résulte de MS.
