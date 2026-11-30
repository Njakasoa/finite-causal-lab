# Deux constantes de parité pour l’extraction d’un trit

Soit $\varepsilon_n$ l’erreur minimale en variation totale pour extraire une étiquette ternaire uniforme de $n\ge1$ usages indépendants du chemin commuté. Le nombre d’usages détermine le coefficient dominant de l’erreur.

| Nombre d’usages | Limite de $2^n\varepsilon_n$ sur cette parité |
|---|---|
| Pair | $2/\sqrt3-2/3=0{,}4880338717\ldots$ |
| Impair | $4\sqrt{2/3}-8/3=0{,}5993196570\ldots$ |

**Théorème.** Posons $M=2^n=3h+r$, $s=r/3$, $t=\sqrt{s}$ et $C_r=2r(t-s)$. Le reste satisfait la borne uniforme

$$
0 < \varepsilon_n-\frac{C_r}{M}\ \le\ \frac{3}{4M^3}.
$$

En particulier le taux $-\log_2(\varepsilon_n)/n$ tend vers 1, tandis que la suite $2^n\varepsilon_n$ possède exactement les deux valeurs d’adhérence du tableau. La borne inférieure est stricte à chaque longueur finie. Le protocole ci-dessous fournit aussi un majorant rationnel généralement plus précis que le reste uniforme.

## Ressource et critère

Les $n$ commutateurs donnent un mot public uniforme parmi les $M$ mots en $L,R$. Les $n$ bits de données sont équitables et indépendants des modes et les uns des autres. Les sites $A,B$ partagent le bit de chaque lettre $L$, et $B,C$ celui de chaque lettre $R$. Après les $n$ usages, chaque site traite conjointement ses registres avec un noyau stochastique ternaire et des tirages privés indépendants. Il n’y a ni communication entre les sites ni source commune supplémentaire. L’erreur porte sur la loi jointe de leurs trois sorties. La cible attribue $1/3$ à chacun de $000,111,222$. [Un usage](switched_ternary_total_variation.md) · [Deux usages](switched_two_use_total_variation.md)

Écrivons $d_{mi}=\Pr(i,i,i\mid m)$, $S_m=\sum_i d_{mi}$ et $Z_i=\sum_m d_{mi}$. En unités de $1/M$, le chevauchement entre une loi de sortie et la cible est $T=\sum_i\min(h+s,Z_i)$. Son erreur vaut $(M-T)/M$.

## Borne inférieure pour tous les noyaux

**Un mode.** Une fois le mot $m$ fixé, les extrémités $A,C$ voient des sous-ensembles disjoints de bits indépendants. Si $x,y$ sont leurs distributions ternaires et $w=(x+y)/2$, alors

$$
d_{mi}\le x_i y_i\le w_i^2.
$$

Soient $p=\max_i w_i$, $H=t^2+(1-t)^2$, $\delta=1-H=2t(1-t)$ et $\lambda=(1-t)/(1+t)$. On a $\delta=(1-\lambda)(1-s)$. On appelle un mode faible si $p\le t$ et fort si $p>t$.

- Dans un mode faible, $S_m\le H$. En effet, $\sum_i w_i^2\le p$ si $p\le1/2$. Pour $1/2\le p\le t$, la somme est au plus $p^2+(1-p)^2\le H$.
- Dans un mode fort, appelons principale une étiquette réalisant $p$. Son accord a une masse $a$. La somme $b$ des deux autres accords vérifie $b\le(1-p)^2\le\lambda(1-p^2)\le\lambda(1-a)$. Le rapport $(1-p)/(1+p)$ est strictement décroissant. Pour $p<1$ la borne $b\le\lambda(1-a)$ est donc stricte. Pour $p=1$, l’égalité exige $a=1$.

**Les comptes entiers.** Soit $l$ le nombre de modes faibles, et $k_i$ le nombre de modes forts de principale $i$. Posons $J=\{i:k_i>h\}$. Si $l\ge r$, les seuls modes faibles donnent $M-T\ge l\delta\ge r\delta$. Supposons $l<r$. Pour $i\in J$, majorons $\min(h+s,Z_i)$ par $(1-\lambda)(h+s)+\lambda Z_i$. Pour les autres étiquettes, utilisons $Z_i$. Dans cette somme pondérée, un mode fort de principale dans $J$ contribue au plus $\lambda a+b\le\lambda$, un autre mode fort au plus 1, et un mode faible au plus $H$. Par conséquent

$$
M-T\ge l\delta+(1-\lambda)\sum_{i\in J}(k_i-h-s).
$$

Les $k_i-h$ positifs sont des entiers. Chacun vérifie $k_i-h-s\ge(1-s)(k_i-h)$ et leur somme est au moins $\sum_i(k_i-h)=r-l$. L’inégalité précédente donne $M-T\ge r\delta=C_r$. Le comptage fonctionne aussi lorsque $h=0$.

Cette minoration non stricte s’applique plus généralement à une cible uniforme sur $q$ symboles et $M=qh+r$ modes équiprobables, dès que les extrémités sont indépendantes conditionnellement à chaque mode. En posant $s=r/q$ et $t=\sqrt{s}$, on obtient $M\,\mathrm{TV}\ge 2r(t-s)$. Si $t<1/2$, chaque mode faible a directement $S_m\le p\le1/2\le H$. Le cas $r=0$ donne la borne triviale et l’on peut répartir les modes également entre les symboles. La construction asymptotiquement optimale démontrée ici vise le cas ternaire.

**Pourquoi l’égalité est impossible à longueur finie.** Dans un mode faible, atteindre $S_m=H$ exigerait $p=t>1/2$, les deux autres masses de $w$ concentrées sur une seule étiquette, et $x_i=y_i=w_i$ pour chaque étiquette. Il faudrait en outre récupérer au centre tous les accords des extrémités sur les deux symboles du support. Or $t$ est irrationnel pour les deux valeurs de $s$. Un noyau déterministe sur un ensemble uniforme de mots binaires a des probabilités dyadiques. À chaque extrémité existe donc au moins un registre pour lequel les deux symboles ont probabilité strictement positive. Ces deux registres apparaissent ensemble avec probabilité positive par indépendance. Même après observation de tous les bits, le centre ne peut prévoir les deux issues des tirages privés. Une des deux masses d’accord est strictement inférieure au produit des marges. Tout mode faible perd ainsi strictement plus que $\delta$.

Dès qu’il y a un mode faible, sa contribution pondérée est ainsi strictement inférieure à $H$, ce qui rend la borne globale stricte. S’il n’y a aucun mode faible, $J$ est non vide. L’égalité demanderait $a=1$ pour tous les modes forts de principale dans $J$. Mais alors, pour $i\in J$, $Z_i\ge k_i>h+s$ et la majoration affine de $\min(h+s,Z_i)$ est stricte. Cela exclut aussi ce cas. À $n$ fixé les noyaux appartiennent à un produit fini de simplexes compacts et la TV est continue. Le minimum est atteint, d’où la borne inférieure stricte sur $\varepsilon_n$ lui-même.

## Protocole parallèle et majorant

Réservons le mot $L^n$ si $r=1$, et les deux mots $L^n,R^n$ si $r=2$. Les $3h$ mots restants sont répartis en trois groupes de $h$ mots. Dans chaque groupe, les trois sites retournent son étiquette fixe. Chaque mot réservé a une principale distincte parmi $0,1$ et la même secondaire $2$.

Dans un mot réservé, deux sites partagent **tous** les $n$ bits. Ils interprètent ces bits comme un entier uniforme de $0$ à $M-1$. Ils émettent la principale sur les $j$ premières valeurs, et $2$ sinon. Posons

$$
j=\left\lfloor Mt+\tfrac12\right\rfloor,\qquad p=j/M,\qquad c=s/p .
$$

Le site isolé émet la principale avec probabilité $c$, et $2$ sinon. Le calcul n’emploie qu’un tirage privé rationnel dans chaque mot réservé. Le choix de $p$ donne $|p-t|\le1/(2M)$ et $p\ge s$. Pour cette dernière inégalité, si $n\ge2$ on a $1/(2M)\le1/8<t-s$, ce qui se vérifie en élevant $s+1/8$ au carré pour les deux valeurs de $s$. À $n=1$, $p=1$. Ainsi $0<c\le1$.

Conditionnellement à un mot réservé, l’accord principal a pour probabilité $pc=s$. L’accord secondaire a pour probabilité

$$
(1-p)(1-c)=(1-t)^2-\frac{(p-t)^2}{p}.
$$

Sur chaque principale réservée, les contributions cumulées atteignent exactement $h+s$. La secondaire reçoit au plus $h+r(1-t)^2<h+s$, puisque $(1-t)^2<1/3$. Les masses des autres étiquettes sont aussi sous leurs plafonds. L’erreur de ce protocole est donc **exactement**

$$
E_n=\frac{r}{M}\left[1-s-(1-p)(1-s/p)\right]
    =\frac{C_r}{M}+\frac{r(p-t)^2}{Mp}.
$$

Il s’ensuit que $\varepsilon_n\le E_n\le C_r/M+3/(4M^3)$, car $p\ge s=r/3$. L’existence des deux limites annoncées suit de $2^n\bmod 3=1$ pour les $n$ pairs et 2 pour les $n$ impairs.

## Les tirages privés changent-ils les constantes ?

**Les deux constantes restent optimales pour des sorties entièrement déterministes.** Voici un protocole qui utilise uniquement les bits déjà présents dans la ressource. Pour $n\ge3$, prenons $k=\lfloor n/3\rfloor$, $K=2^k$ et $J=2^{n-k}$. Réservons $r$ mots de modes distincts contenant chacun exactement $k$ lettres $L$. Il en existe au moins deux car $1\le k<n$. Pour chaque mot réservé, les $k$ bits de gauche et les $n-k$ bits de droite forment deux entiers uniformes indépendants, connus tous les deux du centre.

Les étiquettes principales, la secondaire et les $3h$ mots ordinaires sont assignés comme précédemment. À gauche, un seuil sur l’entier donne la principale avec fréquence $p=\lceil Kt\rceil/K$. À droite, un autre seuil la donne avec fréquence $v=\lceil J s/p\rceil/J$. Le centre rend la principale exactement quand les deux seuils la donnent et la secondaire sinon. L’accord principal a masse $pv\ge s$, et l’accord secondaire a masse $(1-p)(1-v)$. La perte de masse secondaire par rapport au profil limite vaut exactement

$$
(1-t)^2-(1-p)(1-v)
=\frac{(p-t)^2}{p}+(1-p)(v-s/p).
$$

Elle est positive et au plus $1/(tK^2)+1/J$. Les accords principaux sont écrêtés à leur quota dans le calcul du chevauchement et la secondaire reste sous son plafond. En notant $\varepsilon_n^{\rm det}$ l’optimum déterministe et en utilisant $M^{1/3}/2<K\le M^{1/3}$, on obtient

$$
\frac{C_r}{M}<\varepsilon_n\le\varepsilon_n^{\rm det}
 \le\frac{C_r}{M}+\frac rM\left(\frac{1}{tK^2}+\frac1J\right)
 =\frac{C_r}{M}+O(M^{-5/3}).
$$

Un coefficient explicite du reste est 12. En effet, en écrivant $n=3k+j$ avec $j\in\{0,1,2\}$, on a $M=2^j K^3$, $J=2^jK^2$ et $t>1/2$. Multiplier le reste majoré par $M^{5/3}$ donne au plus $2(2+2^{-j})2^{2j/3}<12$ dans les trois cas. Le taux $5/3$ est une garantie pour cette construction. Ainsi le gain des tirages privés, strict à un et deux usages, est $o(2^{-n})$. Les bits partagés par paires suffisent pour les deux limites optimales.

## Repères numériques

La colonne de gauche est une approximation de la borne inférieure stricte. À droite figure l’erreur du protocole explicite, en arithmétique exacte.

| Usages | $C_r/2^n$ (approché) | $E_n$ (atteint) |
|---:|---:|---:|
| 1 | 0,299659829 | $1/3$ |
| 2 | 0,122008468 | $1/8$ |
| 3 | 0,074914957 | $17/224$ |
| 4 | 0,030502117 | $211/6912$ |
| 6 | 0,007625529246 | $3467/454656$ |

Aux deux premières longueurs, les optimums antérieurs du lab se situent strictement à l’intérieur de ces intervalles. Pour comparaison, appliquer une fonction déterministe au seul mot public et répartir ses $M$ valeurs de façon aussi équilibrée que possible donne une erreur de $2/(3M)$ pour les deux parités. Les bits partagés par paires abaissent les deux constantes et font apparaître leur alternance. Les radicaux eux-mêmes se retrouvent dans le calcul bipartite de Ganardi et al. pour un seul produit. L’apport du lab est leur rôle dans le réseau à trois sites, avec ses $2^n$ modes et ses contraintes de réalisation. [Antériorités et portée](../literature/switched_parallel_ternary_prior_art.md)

Le certificat Python rejoue la loi complète pour $1\le n\le6$, vérifie les comparaisons arithmétiques sans flottants jusqu’à $n=256$ et contrôle le comptage des modes jusqu’à $n=5$. La preuve ci-dessus établit le résultat pour tout $n\ge1$.

```sh
python3 -B experiments/distributed_label_cuts/verify_parallel.py
python3 -B experiments/distributed_label_cuts/verify_parallel_deterministic.py
```

[Certificat du protocole à pièce privée](../experiments/distributed_label_cuts/parallel_ternary.json) · [Certificat du protocole déterministe](../experiments/distributed_label_cuts/parallel_deterministic.json)

**Portée de Lean.** Le minorant non strict est formalisé pour tous les tableaux dont les diagonales sont dominées par les produits des marginales conditionnelles des extrémités. Les autres modules vérifient les seuils, les chevauchements et les bornes de reste des deux constructions, ainsi que les deux limites de toute suite satisfaisant l’encadrement stochastique. L’identification des tableaux aux registres du réseau et la stricte non-atteinte à longueur finie sont justifiées dans la preuve écrite. [Minorant](../formal/degree_six/DegreeSix/SwitchedParallelLower.lean) · [Construction à pièce privée](../formal/degree_six/DegreeSix/SwitchedParallelUpper.lean) · [Limites](../formal/degree_six/DegreeSix/SwitchedParallelLimits.lean) · [Construction déterministe](../formal/degree_six/DegreeSix/SwitchedParallelDeterministic.lean)
