# Trois tours binaires : équilibre nécessaire de toutes les marges

10 octobre 2026. Preuve analytique de la boucle douze ; première relecture
interne par le sous-agent construction. Ni nouveauté ni formalisation compilée
annoncée. La preuve ne repose sur aucune recherche bornée.

## Contrat et énoncé

On reprend exactement le contrat de `binary_three_round_construction.md` :
action avant observation, trois tours, n=2q+1 préparations, deux états
persistants comptés, horloge externe, un même encodeur et les mêmes noyaux
pour toutes les préparations et politiques adaptatives, aucune graine
persistante extérieure. La réduction démontrée dans
`preparation_robust_encoding.md` et `partition_hypergraph_bridge.md` donne
le minimum de la norme multilinéaire l3 d'un tenseur entier non négatif
2x2x2 de masse n. Le succès robuste vaut le cube inverse de ce minimum.

**Théorème BB.1.** Pour tout entier q>=1, tout tenseur minimisant cette
norme possède, dans chaque mode, les deux marges q et q+1.

La conclusion concerne tous les minimiseurs de la forme normale ; elle
n'affirme pas une unicité de tous les noyaux opérationnels réalisateurs.

## 1. Une majoration constructive

Poser mu=q+1/2. Choisir la famille BT.2 du fichier compagnon avec les
entiers a_i équilibrés, de somme q-1. Alors

    max a_i <= (q+1)/3,       min a_i >= (q-3)/3.

Le second minorant peut être négatif ; il reste une borne légitime pour
q=1,2. Poser z=1+3/(8mu)>1 et donner à chaque partie le vecteur positif
(1,z). Le principe de Collatz, prouvé ci-dessous, donne

    Lambda <= max_i { L_i, H_i },
    L_i=(q-1-a_i)z+(a_i+1)z^2,
    H_i=a_i/z^2+(q+1-a_i)/z.                         (BB.1)

Comme L_i croît avec a_i et H_i décroît avec a_i,

    L_i <= mu+19/(64mu)+21/(128mu^2)
         <= mu+31/(64mu),
    H_i <= mu+31mu/(8mu+3)^2
          < mu+31/(64mu).                          (BB.2)

La seconde inégalité pour L utilise seulement mu>=3/2 (mu>=7/8 suffirait).
Ces identités sont obtenues par substitution exacte de z et des bornes
des a_i, sans approximation asymptotique.

Pour justifier le principe employé, soit un vecteur positif X sur les
six sommets et R=max_v [sum_(e contenant v) A_e prod_(u in e sauf v)X_u]/X_v^2.
Pour tout Y>=0, l'inégalité arithmético-géométrique appliquée aux trois
nombres (Y_v/X_v)^3 sur chaque arête donne

    3 sum_e A_e prod_(v in e)Y_v
    <= sum_v [sum_(e contenant v) A_e prod_(u in e sauf v)X_u] * Y_v^3/X_v^2
    <= R sum_v Y_v^3.

Si chaque partie de Y a masse cubique un, sum_v Y_v^3=3, donc la norme
multilinéaire est au plus R. Aucun Perron exact ni irréductibilité n'est
nécessaire à cette majoration.

## 2. Une marge non équilibrée coûte davantage

Pour une marge de sommes d_0,d_1, fixer les deux autres vecteurs à
(2^(-1/3),2^(-1/3)), puis optimiser le vecteur restant par dualité l3/l(3/2).
On obtient

    Lambda >= [(d_0^(3/2)+d_1^(3/2))/2]^(2/3).       (BB.3)

La somme d_0+d_1=2mu est fixée et la fonction t^(3/2) est strictement
convexe. Si les marges entières ne sont pas q,q+1, leur demi-différence
est au moins 3/2. Il suffit donc de prendre d_0=mu-3/2,d_1=mu+3/2.

Noter x=(3/(2mu))^2, avec 0<x<=1. Le cube du membre de droite de BB.3,
divisé par mu^3, vaut

    [1+3x+(1-x)^(3/2)]/2.

Pour 0<=x<1, Taylor avec reste positif, ou l'intégration de la dérivée
troisième 3/[8(1-x)^(3/2)]>=3/8, donne

    (1-x)^(3/2) >= 1-3x/2+3x^2/8+x^3/16.

L'inégalité s'étend à x=1 par continuité. Par conséquent

    [1+3x+(1-x)^(3/2)]/2
    >= 1+3x/4+3x^2/16+x^3/32
     > (1+x/4)^3,                                  (BB.4)

la dernière inégalité étant stricte pour x>0. Ainsi toute marge non
équilibrée impose

    Lambda > mu+9/(16mu) = mu+36/(64mu).             (BB.5)

Cela dépasse strictement la majoration constructive BB.2. Un minimiseur
ne peut donc avoir aucune marge non équilibrée. QED.

## 3. Ce que ce résultat laisse ouvert

Après échange indépendant des deux états de chaque mode, toutes les
marges sont orientées (q,q+1). L'identité BT.11 décrit alors les tenseurs
par leurs coins x=A000,y=A111 et les trois a_i. L'équilibre des marges
ne prouve pas que x=y=0. La comparaison de la pénalité BT.12 à l'écart entier du candidat est
désormais établie dans `binary_three_round_corners.md`.
