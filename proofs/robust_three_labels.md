# Trois préparations, deux états : optimum robuste pour tous les horizons

10 octobre 2026. Preuve analytique interne, nouveauté non établie. La source
répète i, i dans{0,1,2}. Un encodeur E(s|i) vers deux états et un seul
transducteur sont choisis pour toutes les préparations et toutes les
politiques modulaires. Horloge externe, noyaux joints dépendant du temps,
aléas frais sans graine commune persistante. Voir `preparation_robust_encoding.md`.

Noter s_T le succès robuste optimal et e_T=1-s_T l'erreur TV minimax.
Le temps T compte les partitions de code et d'émission, **pas T-1**.

## 1. Les trois comptes de paires sont équilibrés

La forme normale donne T partitions en deux blocs. Toute partition plus
grossière peut être raffinée sans perdre de succès : une partition utile
comporte donc une paire et un singleton. Soient c_01,c_02,c_12 les nombres
de chaque paire, entiers positifs ou nuls, de somme T.

Pour ces comptes, le dual de `robust_capacity_asymptotics.md` est

`ell(c)=max_(w dans simplex_3) sum_(i<j) c_ij*g_ij(w)`,
`g_ij(w)=(w_i+w_j)log(w_i+w_j)-w_i log w_i-w_j log w_j`.

C'est un maximum de fonctions linéaires en c, donc une fonction convexe.
Toute permutation des trois arêtes est induite par une permutation des
trois labels ; ell est donc symétrique en toutes ses coordonnées.

Si c_i-c_j>=2, remplacer ces deux comptes par c_i-1,c_j+1 donne une
combinaison convexe du vecteur original et du vecteur échangeant i et j :
le coefficient du vecteur échangé est 1/(c_i-c_j). Convexité et symétrie
impliquent que ell n'augmente pas. Répéter cet échange produit des comptes
différant d'au plus un. Cela prouve leur optimalité globale à tout T.

Cet argument utilise une particularité de trois labels. Pour quatre labels
ou davantage, toutes les permutations des arêtes ne proviennent pas de
permutations des labels ; aucun théorème analogue n'est déduit ici.

## 2. Symétrisation des biais

À comptes fixés, Hölder permet de répéter une seule loi par paire distincte.
Le programme en biais et en borne logarithmique ell est convexe. Une
permutation de labels préservant les comptes transforme toute solution en
une autre de même valeur. Leur moyenne est encore faisable avec une borne
au moins aussi bonne. On peut donc prendre des biais invariants sous les
symétries indiquées ci-dessous, puis comparer deux probabilités de succès.

### T=3k, k>=1

Les trois comptes valent k. Les probabilités1/2 sur chaque paire donnent
chaque succès égal à 2^(-2k), atteignant la borne entropique. Ainsi

`s_(3k)=2^(-2k)`.

### T=3k+1, k>=0

Les comptes sont (k+1,k,k), avec la paire{0,1} la plus fréquente. L'échange
0<->1 impose une loi uniforme sur cette paire et une probabilité a pour
le label0 ou1 dans chacune des deux autres paires. Les succès sont

`R_0=R_1=2^(-(k+1))*a^k`, `R_2=(1-a)^(2k)`.

Pour k=0, les deux dernières paires sont absentes, donc s_1=1/2. Pour k>=1,
le premier terme croît strictement avec a et le second décroît ; leur
minimum est maximal à l'unique croisement. Poser d=2^(-(k+1)/k). Alors

`(1-a)^2=d*a`,
`a=(2+d-sqrt(d²+4d))/2`,
`s_(3k+1)=2^(-(k+1))*a^k`.                                (RT.1)

### T=3k+2, k>=0

Les deux paires contenant0 ont compte k+1, et{1,2} a compte k. L'échange
1<->2 permet une loi uniforme sur{1,2} et le même biais a pour0 sur les
deux autres paires. Les succès sont

`R_0=a^(2k+2)`, `R_1=R_2=2^(-k)*(1-a)^(k+1)`.

Ils s'équilibrent à l'unique croisement. Poser d=2^(-k/(k+1)). Alors

`a²=d*(1-a)`,
`a=(sqrt(d²+4d)-d)/2`,
`s_(3k+2)=a^(2k+2)`.                                      (RT.2)

Pour k=0, la paire{1,2} est absente ; sa loi arbitraire n'affecte rien.
Les racines dans (RT.1)-(RT.2) sont des nombres réels algébriques ; la
densité rationnelle donne le même supremum rationnel sans atteinte générale.

## 3. Premiers horizons et comparaison de ressources

| T | Succès robuste dynamique s_T | Succès statique |
|---|---|---|
| 1 | 1/2 | 1/2 |
| 2 | (3-sqrt5)/2 | 1/4 |
| 3 | 1/4 | 1/8 |
| 4 | (9-sqrt17)/32 | 1/16 |
| 6 | 1/16 | 1/64 |

La mémoire dynamique améliore strictement la mémoire fixe dès T=2, et à
chaque horizon suivant. Preuve courte sans estimer les racines : pour T>=2,
une suite de paires équilibrée utilise au moins deux arêtes. Au biais1/2,
un label i a succès2^(-d_i), où d_i est son nombre de rencontres. Si tous
d_i<T, le pire succès dépasse2^(-T). Sinon un seul label participe à tous
les T tours ; les deux autres en ont strictement moins. Augmenter légèrement
les biais de ce label dans ses paires améliore son succès et garde les deux
autres strictement au-dessus de2^(-T), par continuité. Pour trois arêtes
présentes, tous les d_i<T ; ces cas couvrent chaque T>=2.

À T=2, un témoin rationnel utilise successivement{0,1}|{2}, puis{0}|{1,2},
avec probabilités3/8 pour0 dans la première paire et5/8 pour1 dans la
seconde. Ses succès sont (3/8,25/64,3/8), soit erreur robuste5/8. Le
certificat de la sixième boucle vérifie ces lois, les deux classes de
calendriers (paires égales ou distinctes) et un intervalle rationnel de
la racine optimale. Il est distinct de la preuve pour tous T ci-dessus.

Avec une graine commune gratuite, indépendante de la préparation et
accessible au simulateur pendant toute l'expérience, le succès devient2/3
pour tous T. À T=3, les trois valeurs sont donc1/8 (mémoire fixe privée),
1/4 (mémoire dynamique privée) et2/3 (graine commune extérieure). Ce sont
bien trois classes de ressources différentes, pas trois implementations
du même budget mémoire physique.

Enfin la réduction modulaire donne un seul encodeur et un seul simulateur
atteignant ces erreurs pour toutes les politiques adaptatives autorisées.
Le choix des actions ne change pas l'état de mémoire du générateur de
propositions ; la conversion sortie/action utilise uniquement le tour courant.
