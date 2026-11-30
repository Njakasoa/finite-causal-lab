# Deux usages indépendants du chemin commuté

L’erreur minimale en variation totale vers une étiquette ternaire uniforme vaut **$71/576=0{,}123263888\ldots$**. Le protocole optimal est rationnel. Avec des sorties locales déterministes, le minimum vaut $1/8$.

## Expérience et protocole

Chaque usage fournit un mode équitable $L$ ou $R$, visible des trois sites, et un bit équitable indépendant du mode. Le bit est partagé par $A,B$ en mode $L$ et par $B,C$ en mode $R$. Les deux usages sont indépendants. Après avoir reçu leurs deux registres, les sites émettent chacun une valeur dans $\{0,1,2\}$. Chaque noyau local peut dépendre de toute son information et disposer de tirages privés indépendants. Il n’y a ni communication entre les sites pendant l’expérience ni graine commune supplémentaire. Les marginales de sortie sont libres. La cible $U$ a trois atomes $000,111,222$ de masse $1/3$. [Ressource à un usage](distributed_label_cuts.md) · [Optimum à un usage](switched_ternary_total_variation.md)

| Modes | Sorties |
|---|---|
| $LL$ | Tous émettent $0$. |
| $RR$ | Tous émettent $1$. |
| $RL$ | Tous émettent $2$. |
| $LR$ | $A$ utilise le premier bit, $C$ le second. Si son bit vaut zéro, l’extrémité émet $0$. S’il vaut un, elle émet $0$ avec probabilité $1/6$ et $1$ sinon. Le site $B$ émet $1$ exactement lorsque les deux bits valent un. |

En mode $LR$, la probabilité de $000$ vaut $(1+1/6+1/6)/4=1/3$. Celle de $111$ vaut $(5/6)^2/4=25/144$. Après mélange des quatre modes, les masses diagonales, dans l’ordre $0,1,2$, sont

$$
(192,169,144)/576.
$$

Elles sont toutes au plus $1/3$. Leur somme vaut $505/576$. La formule $\mathrm{TV}(Q,U)=1-\sum_i\min(1/3,Q(i,i,i))$ donne l’erreur annoncée.

## Pourquoi aucun protocole ne fait mieux

Écrivons $d_{mi}=\Pr(i,i,i\mid m)$ pour chacune des quatre suites de modes. Le total $s_m=\sum_i d_{mi}$ est la probabilité d’accord dans ce mode. Posons $H=73/144$ et $\lambda=25/96$. Nous utiliserons la propriété suivante de chaque mode dont $s_m>H$. Il existe une étiquette principale $i$ telle que, pour $a=d_{mi}$ et $b=\Pr(A\ne i,B\ne i,C\ne i\mid m)$,

$$
b\le\lambda(1-a). \tag{1}
$$

L’événement de probabilité $b$ contient tous les accords sur les étiquettes secondaires. Sa définition autorise aussi des désaccords. Les deux cas locaux sont démontrés plus bas.

**Combinaison des quatre modes.** Mesurons le chevauchement en unités de $1/4$, soit $T=\sum_i\min(4/3,\sum_m d_{mi})$. Si un mode vérifie $s_m\le H$, alors $T\le 3+H=505/144$. Sinon chaque mode a une principale, et deux des quatre modes ont la même principale puisque l’alphabet a trois valeurs. Accordons une contribution d’au plus un à chacun des deux autres modes. Avec $x=a_1+a_2$ dans les deux modes retenus, il vient

$$
T\le 2+\min(4/3,x)+b_1+b_2
 \le 2+\min(4/3,x)+\lambda(2-x)
 \le 2+4/3+(2/3)\lambda=505/144.
$$

La dernière expression est maximale à $x=4/3$, car $0<\lambda<1$. En divisant par quatre on obtient $\mathrm{TV}(Q,U)\ge 71/576$.

**Choix de la principale.** Conditionnellement aux modes, $A$ et $C$ dépendent de bits disjoints et de tirages privés indépendants. Si $p,q$ sont leurs distributions et $z=(p+q)/2$, alors

$$
s_m\le\sum_i p_iq_i\le\sum_i z_i^2\le\max_i z_i.
$$

Pour $s_m>H>1/2$, choisissons $i$ maximisant $z_i$. Alors $p_i+q_i>1$. En regroupant les autres étiquettes, on a aussi $s_m\le p_i q_i+(1-p_i)(1-q_i)=1/2+2(p_i-1/2)(q_i-1/2)$. Les deux marges $p_i,q_i$ dépassent donc $1/2$.

### Modes croisés $LR,RL$

Les extrémités voient chacune un bit indépendant, et $B$ voit les deux. Après regroupement binaire autour de la principale, notons $r_j,s_k$ les probabilités que les extrémités la choisissent sur leurs bits, et $w_{jk}$ cette probabilité au centre. Ainsi

$$
4a=\sum_{jk} r_js_kw_{jk},\qquad
4b=\sum_{jk}(1-r_j)(1-s_k)(1-w_{jk}).
$$

Posons $u=r_0+r_1-1$ et $v=s_0+s_1-1$. Ces nombres sont dans $[0,1]$, et chaque $r_j\ge u$, chaque $s_k\ge v$. Écrivons $D=(1-u)(1-v)$. Si $D=0$, alors $b=0$. Sinon $0\le 4b\le D$ et $h=1-4b/D\in[0,1]$. L’inégalité $D r_js_k\ge uv(1-r_j)(1-s_k)$, pondérée par $1-w_{jk}$ et sommée, donne

$$
4a\le 1+u+v+h uv,\qquad 4b=(1-h)(1-u)(1-v).
$$

Avec $t=(u+v)/2$, on obtient $a\le A=(1+2t+h t^2)/4$ et $b\le B=(1-h)(1-t)^2/4$, par $uv\le t^2$. Si $t\le1/6$, alors $4(A+B)=2+t^2+h(2t-1)\le 2+1/36$. On aurait $s_m\le a+b\le H$, en contradiction avec $s_m>H$. Donc $t>1/6$. Vérifions $96B\le25(1-A)$. La différence est affine en $h$. Multipliée par quatre, elle vaut $(6t-1)(21-16t)\ge0$ en $h=0$ et $25(3-2t-t^2)\ge0$ en $h=1$. Cela prouve (1).

### Modes identiques $LL,RR$

Un site isolé émet la principale avec probabilité $y>1/2$. Les deux autres partagent quatre mots de bits équiprobables. Pour chaque mot $j$, notons $r_j,s_j$ leurs probabilités d’émettre la principale et $v_j=(r_j+s_j)/2$. Par $rs\le((r+s)/2)^2$, appliqué aussi aux complémentaires,

$$
a\le y\,\mathrm{moy}(v_j^2),\qquad b\le(1-y)\,\mathrm{moy}((1-v_j)^2).
$$

Si $\bar v=\mathrm{moy}(v_j)\le1/2$, ces majorants ont une somme au plus $y\bar v+(1-y)(1-\bar v)\le1/2$. Donc $\bar v>1/2$. À somme fixée, on peut augmenter simultanément les deux moyennes de carrés en déplaçant de la masse de la plus petite de deux entrées fractionnaires vers la plus grande, jusqu’à ce que l’une soit 0 ou 1. En effet, remplacer $v\le w$ par $v-e,w+e$ augmente la somme des carrés de $2e(w-v)+2e^2$, et celle des carrés complémentaires du même montant. Après au plus trois opérations, le vecteur contient $k$ unités, une entrée $t\in[0,1]$ et des zéros, avec $k=2$ ou 3 (quatre unités se codent par $k=3,t=1$). Nous avons alors

$$
a\le A=yP,\quad b\le B=(1-y)S,\quad
P=(k+t^2)/4,\quad S=(4-k-2t+t^2)/4,\quad P\ge S.
$$

Au seuil $y_0=1/(3P)$ on a $A=1/3$ et $B\le1/6$. Pour vérifier cette dernière inégalité, il suffit de montrer que $2(k+t^2)-(4-k-2t+t^2)(3k+3t^2-4)\ge0$. Pour $k=2$, cette différence vaut $t[1+3(1-t)(1-t+t^2)]$. Pour $k=3$, elle vaut $1+t(10-6t)+3t^3(2-t)$. Les deux expressions sont positives ou nulles sur $[0,1]$.

Si $y\le y_0$, alors $A+B\le1/2$ puisque $P\ge S$. Cela exclut $s_m>H$. Pour $y\ge y_0$, la quantité $A+4B$ est affine en $y$ et vaut au plus 1 aux deux extrémités $y_0$ et 1. Ainsi $4b\le1-a$, ce qui implique (1).

## Meilleur protocole déterministe

Un protocole déterministe sur seize entrées équiprobables donne des masses multiples de $1/16$. Son chevauchement avec la cible et son erreur sont donc des multiples de $1/48$. La borne $71/576$ impose une erreur d’au moins $6/48$. Dans le protocole du tableau, remplacer $1/6$ par zéro donne les masses diagonales $(5,5,4)/16$, soit exactement $1/8$. Les tirages privés gagnent donc **$1/576$** sur le meilleur protocole déterministe.

## Rejeu exact

Depuis la racine du dépôt, exécuter

```sh
python3 -B experiments/distributed_label_cuts/verify_two_uses.py
```

Le programme construit la loi sur les 27 sorties à partir des registres effectivement visibles sur chacune des seize entrées. Il calcule la TV par la demi-somme des écarts absolus. Pour les deux polynômes des modes identiques et les deux polynômes aux extrémités du cas croisé, il certifie la positivité sur un intervalle entier par des coefficients de Bernstein non négatifs. [Programme](../experiments/distributed_label_cuts/verify_two_uses.py) · [Certificat](../experiments/distributed_label_cuts/two_use_total_variation.json) · [Note de session](../memory/2026-11-30.md)

Dans le modèle Lean, un mode identique comporte deux tables de quatre distributions et une distribution pour le site isolé. Un mode croisé comporte deux tables de deux distributions pour les extrémités et une table de quatre pour le centre. On peut permuter les deux extrémités pour placer l’isolé au même argument dans les deux modes identiques, puisque cette permutation conserve chacune des trois masses d’accord. [Modèle des noyaux et théorème d’optimalité](../formal/degree_six/DegreeSix/SwitchedTwoUseCertified.lean)

Pour un nombre arbitraire d’usages, le [théorème de parité](switched_parallel_parity.md) détermine le coefficient dominant de l’erreur et borne le reste à longueur finie.
