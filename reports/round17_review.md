# Relecture contradictoire BO et vérifications finies

10 octobre 2026, base abbcf1b. Cette boucle a été effectuée par le même
agent ; elle ne constitue pas une expertise indépendante ou externe.
Le générateur et le vérificateur sont des programmes distincts, sans
import du générateur dans le vérificateur. Aucune formalisation compilée.

La relecture vérifie les points suivants dans `proofs/binary_odd_gap.md` :

1. Stabilisation q>=k+1, masses q−k et q+k+1, degrés k/T et (k+1)/T.
2. Profils delta=(-e,e), somme e=0, réseau e+theta entier. La formule
   somme e²=v+somme z(z−1) impose un écart d'au moins2 hors profils minimaux.
3. La variance entière est appliquée séparément aux deux couches ; on
   n'utilise pas des marges totales à la place des degrés de couche.
4. L'énergie sur le rayon donne une minoration universelle. L'égalité
   exige une direction propre ; BO la prouve grâce aux deux groupes
   de permutations et au vecteur constant propre de E(ww^t).
5. ell>0 et la séparation stricte des profils non minimaux sont établies
   pour tous T>=3, en utilisant v>=(T−1)/T et d<=1/4.
6. Les graines sont réalisables par colonnes cycliques pour chaque classe.
   L'incrément H augmente q de T avec les degrés exacts. La régularisation
   fixe epsilon avant q→infini, puis epsilon→0 ; aucune égalité sur une
   face singulière arbitraire n'est supposée.
7. Les conclusions sur les profils de TOUS les minimiseurs sont
   éventuelles. Elles ne classent pas les tenseurs à q fini.

Un raccourci a été activement réfuté : à T5, un échange de quatre paires
conserve les degrés, les intersections et le quotient de Rayleigh mais
perd l'équation propre. L'énergie exacte passe de25/4288 à
3844575/658224704. Un second test conserve les marges des graines tout
en plaçant des cellules dans les mauvaises couches ; le checker le rejette.

Premier échec conservé : le test du contre-exemple a révélé une attente
incorrecte de20 cellules dans le checker. Le support construit en contient
18 : les deux cellules correspondant à l'intersection vide n'y figurent
pas. L'attente a été corrigée à18 ; les poids et l'archive n'ont pas été
modifiés. Les 21 tests ciblés passent ensuite en0,495s, journal
`reports/round17_targeted_tests.log`. Les 18 tests précédents passaient
déjà avant l'ajout de ce contre-exemple.

Les 24 constructions couvrent toutes les classes pour T=3,5,7,9,
avec2560 cellules dominantes et328 cellules de graines. Le vérificateur
recalcule les incidences de paires, les degrés, la direction propre,
les constantes et les incréments. Pour le contre-exemple, il vérifie
l'équation inverse complète et la stricte inégalité d'énergie.
La reproduction propre à round17 a réussi en0,341800147s, avec tous
les certificats aux octets identiques. La validation globale a ensuite
réussi : 330 tests en51,752s et toutes les reproductions, total122,098s.
Journal : `reports/round17_validation.log`.

Version de la preuve relue et reproduite : SHA256
`496e9271952de43187e04d621d34189979ddc8a93076da466e32e48e6c660ae3`.
