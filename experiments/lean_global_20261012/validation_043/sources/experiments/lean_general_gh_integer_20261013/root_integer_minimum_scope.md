# Raccord GH.5 aux vrais minima entiers

13 octobre 2026. Source finale `GeneralTensorGHIntegerMinimum.lean`, SHA-256
`cedb81474d2b024275dd536059da797693f39d5fe3c32acca7a1742c30e43260`.
Compilation individuelle réussie, journal vide, 4,681 s ; source, journal
et commande archivés sous `integer_minimum_attempt_1791893175299160227`.

Pour m,T>=2, q>=1 et 0<r<m, les trois théorèmes publics donnent :

1. un tenseur naturel de masse mq+r atteint le vrai minimum relaxé si
   et seulement si Tr divise ka et T(m-r) divise (T-k)a ;
2. le vrai minimum entier égale le minimum relaxé exactement sous ces
   deux conditions ;
3. leur différence est strictement positive exactement quand le critère
   échoue.

Les paramètres sont ceux de la division euclidienne finie de TH par
n=mq+r, H=r(q+1), sans seuil asymptotique. Le domaine entier conserve
toutes les tables naturelles de cette masse, sans équilibre ou support
initial imposé. La finitude et l'atteinte du vrai minimum sont démontrées
dans `GeneralTensorGHIntegerDomain`, puis la classification G031 donne
la nécessité et la construction CP fournit la suffisance.

Les trois signatures ne supposent aucun témoin entier d'égalité. Les cas
b=0, k=0 et k=T-1 sont admis. Le résultat reste tensoriel : ni succès
robuste lambda^(-T), ni transducteur commun général, ni limite de l'écart
entier hors D6 ne sont conclus. Aucune estimation numérique remplace la
preuve de l'écart strict. La borne n'est pas quantitative en q.
