# Revue analytique FD et périmètre du contrôle

Travail Sol6.1Max, boucle33. Contrat IG inchangé : un encodeur et un
transducteur pour toutes les préparations et politiques adaptatives,
action avant observation, label initial seulement, m états persistants,
temps externe et aucune graine persistante extérieure. Cette revue porte
sur l'énergie limite à paramètres fixés, pas sur un nouveau protocole.

## Circuits et moments

La matrice de marges est reconstruite avec deux modes A et un singleton S,
quatre catégories par groupe et un nombre haut de1ou2. Chaque couche a
14colonnes et rang6 ; ses circuits ont donc taille≤7. Tous ces supports
sont parcourus. Ceux contenant un circuit plus petit déjà démontré sont
écartés comme non minimaux ; les autres sont réduits sur Q. Chaque noyau
unidimensionnel à support plein est rendu entier primitif et orienté par
son premier coefficient non nul positif.

Le checker ne déduit pas les moments de formules préclassifiées : il
recalcule ΣD_e s_e s_eᵀ avec
s_e=(c_A,L1,c_A,H0+c_A,H1,c_A,H1,c_S,L1,c_S,H1).
L'égalité aux matrices archivées, leurs rangs et les quatre familles sont
ensuite vérifiés. La symétrie de couche2 est contrôlée sur chaque moment,
avec(x,y,z,u,w)↦(z,−y,x,w,u).

## Exposition et limites

Le coût de produits deux à deux est vérifié modulo les MÊMES marges
sur les deux blocs : on soustrait xy c_A,L1+yu c_S,L1. Il devient

    cube : xz IJ+xu IK+zu JK,
    ligne : x²[n=2]−xy n+xw nL.

Le seuil de fibre est xzJ+xuK. Pour chacun des huit cinq-circuits du cube,
éliminer π donne des inégalités homogènes en a=xz,b=xu≥0 ; le checker
prouve l'infaisabilité exacte de a+b=1. Ainsi a=b=0 ; le moment de circuit
conserve un coefficient zu non nul, donc zu=0. Cela justifie l'annulation
sur les hyperplans rationnels des deux contrastes nuls.

Les10motifs tétraédriques D≠0 sont interpolés exactement. Huit sont
exclus pour x,z,u>0 par une inversion de l'ordre des seuils. Les seuls
motifs admissibles sont1000et1110 ; leurs quatre coûts complémentaires
sont respectivement(zu,xz−zu,xu−zu,xz+xu−zu) et
(xz+xu−zu,xu−zu,xz−zu,zu). La nonnégativité équivaut alors à
x≥max(z,u). Il s'agit de conditions d'exposition du support, pas d'une
preuve d'existence d'un optimum global pour chaque choix de contrastes.

Les deux motifs de parité0110et1001 ont D=−2et2. Ils donnent12circuits
supplémentaires PAR COUCHE,24au total. Leur exclusion dans le régime
strictement positif ne permettait pas de les omettre de la classification.
Le checker conserve leurs moments et leurs factorisations sur les axes.
La paire non consécutive de ligne exige x=0, par la seconde différence x².

Toutes les formules mixtes sont vérifiées, avec
ε=([n1=2]−[n0=2])/(n1−n0). Les factorisations aux axes, à x=z ou x=u
pour les deux motifs admissibles, sont des identités coefficientielles.
Aucune localisation sur V ni domination couche par couche n'intervient.

## Contre-relecture intégrale de FD

Verdict analytique favorable, communiqué à root séparément :

- Le traitement des cinq-circuits est valable même avec contrastes nuls.
- Sous x>max(z,u),z,u>0, les écarts complémentaires sont tous stricts :
  le support cube dur est exactement l'un des deux tétraèdres. Deux paires
  de lignes donnent w=(ε0−ε1)x, donc w=0ou x sous nonnégativité.
- Les deux couches ne peuvent être simultanément dures. Après les
  restrictions rationnelles et refactorisations, l'image des variations
  a dimension≤1 et rang≤4.
- FD.7 découle des deux inégalités du point-selle : tout B de la face a
  f(B,p*)=E, et un vrai primal optimal a son supremum projeté égal à E.
  Aucun échange minimax supplémentaire n'est nécessaire. La valeur
  projetée, et non une inversion complète arbitraire, est minimisée.
- Le noyau commun est rationnel ; les matrices intérieures du faisceau
  sont définies positives après quotient. Un bord fini rationnel donne
  une valeur rationnelle. Schur donne degD≤4,degN≤3, puis une dérivée
  de degré≤6 pour un minimum intérieur non constant.
- Supprimer une catégorie S ne crée aucun circuit minimal. Les colonnes
  utilisées dans les échanges d'exclusion emploient des catégories déjà
  présentes dans le circuit ; poser formellement u=0ou w=0 est légitime.

Cette relecture est une preuve analytique auditée, distincte du calcul
fini des circuits. Aucune formalisation compilée, irrationalité globale
ou nouveauté historique n'est revendiquée. Aucun fichier FD/COX ou autre
fichier gelé n'a été modifié par cet agent.
