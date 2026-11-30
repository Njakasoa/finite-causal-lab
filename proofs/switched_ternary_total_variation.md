# Erreur minimale pour une étiquette ternaire sur le chemin commuté

En un usage, l’erreur minimale en variation totale est **$0{,}3285525206332467\ldots$**. Notons $\tau$ l’unique racine de $3t^4+6t^2-4t-1=0$ dans $[1/\sqrt3,1]$. La valeur exacte est

$$
\varepsilon_* = \frac13-g(\tau),\qquad
g(t)=\frac{(1-t)^2(3t^2-1)}{6(1+t^2)}.
$$

## Ressource et critère

La préparation donne la même probabilité $1/4$ à chacun des quatre triplets du [chemin commuté](distributed_label_cuts.md). Les trois sites connaissent le mode, gauche ou droite. Un bit équitable est partagé par $A,B$ dans le mode gauche, et par $B,C$ dans le mode droit. Le site isolé connaît seulement le mode. Chacun émet une valeur dans $\{0,1,2\}$ en appliquant un noyau stochastique à son registre avec des tirages privés indépendants. Les trois sorties sont simultanées, sans communication ni graine commune supplémentaire.

La cible $U$ attribue $1/3$ à chacun des triplets $000,111,222$. Pour une loi de sortie $Q$, le critère est la distance **jointe** $\mathrm{TV}(Q,U)=\tfrac12\sum_z|Q(z)-U(z)|$. Les marginales de sortie sont libres. Il suffit de maximiser le chevauchement

$$
1-\mathrm{TV}(Q,U)=\sum_{i=0}^2\min\{1/3,Q(i,i,i)\}.
$$

Avoir trois sorties identiques à chaque essai ne suffit pas à minimiser cette distance. Si chacun recopie le mode, les trois sorties sont toujours d’accord, mais leur loi donne une erreur de $1/3$. C’est aussi l’optimum parmi les protocoles déterministes, car la sortie fixe du site isolé limite les accords à une étiquette par mode.

## Borne pour tous les protocoles

**1. Séparer les modes.** Écrivons $d_{mi}=\Pr(i,i,i\mid m)$ pour les deux modes $m=0,1$ et $k=2/3$. Alors $Q(i,i,i)=(d_{0i}+d_{1i})/2$. L’inégalité $\min(k,u+v)\le\min(k,u)+\min(k,v)$ pour $u,v\ge0$ donne

$$
1-\mathrm{TV}(Q,U)\le\frac12\sum_{m=0}^1\sum_i\min(k,d_{mi}).
$$

**2. Borner un mode.** Pour chacun des deux états $s$ du bit, soient $a_{si},b_{si}$ les probabilités que les deux sites actifs sortent $i$. Soit $c_i$ cette probabilité pour le site isolé. Conditionnellement au bit et au mode, les sorties sont indépendantes. Posons $x_i=(a_{0i}+b_{0i})/2$ et $y_i=(a_{1i}+b_{1i})/2$. Ce sont deux vecteurs de probabilités. Par $ab\le((a+b)/2)^2$,

$$
d_i=c_i\frac{a_{0i}b_{0i}+a_{1i}b_{1i}}{2}
\le c_i p_i,\qquad p_i=\frac{x_i^2+y_i^2}{2}.
$$

Trions les trois $p_i$ en ordre décroissant et appelons $p,r$ les deux plus grands. Si $p\le k$, alors $\sum_i\min(k,d_i)\le p\sum_i c_i\le k$. Si $p>k$, et si $c$ désigne la probabilité que le site isolé alloue à l’étiquette de poids $p$, le chevauchement du mode est au plus $\min(k,pc)+r(1-c)$. Cette fonction de $c$ croît jusqu’à $k/p$ puis décroît au sens large. Son maximum est $k+(1-k/p)r$.

**3. Utiliser la taille du bit partagé.** Soient $a,b\in[0,1]$ les deux coordonnées de $x,y$ pour l’étiquette de poids $p$. Ainsi $a^2+b^2=2p$. Toute autre étiquette a des coordonnées au plus $1-a$ et $1-b$, donc $r\le((1-a)^2+(1-b)^2)/2$. Écrivons $t=\sqrt{2p-1}$, d’où $1/\sqrt3<t\le1$. On a $a+b\ge a^2+b^2>1$ et

$$
(a+b-1)^2-t^2=2(1-a)(1-b)\ge0.
$$

Il s’ensuit que $a+b\ge1+t$, puis que $r\le(1-t)^2/2$. En remplaçant $p$ par $(1+t^2)/2$ dans la borne du mode, on obtient $k+g(t)$. Cette borne vaut également $k$ à l’extrémité $t=1/\sqrt3$.

**4. Maximiser exactement.** Pour $P(t)=3t^4+6t^2-4t-1$, la dérivée est

$$
g'(t)=-\frac{(1-t)P(t)}{3(1+t^2)^2}.
$$

Sur l’intervalle considéré, $P'(t)=12t^3+12t-4>0$. Comme $P(1/\sqrt3)<0<P(1)$, $g$ atteint son maximum à l’unique racine $\tau$. Le chevauchement de toute la machine est donc au plus $2/3+g(\tau)$.

## Protocole qui atteint la borne

Le mode gauche a pour étiquette principale $0$, le mode droit a pour principale $1$ et les deux ont pour secondaire $2$. Prenons $t=\tau$ et $c=4/[3(1+t^2)]$. Ces deux probabilités valent environ $0{,}71595726$ et $0{,}88148745$.

| Registre local | Règle de sortie |
|---|---|
| Site actif, bit 0 | Émettre l’étiquette principale du mode. |
| Site actif, bit 1 | Émettre la principale avec probabilité $t$, sinon émettre $2$. Chacun fait son propre tirage. |
| Site isolé | Émettre la principale avec probabilité $c$, sinon émettre $2$. |

Dans un mode donné, la probabilité d’accord sur la principale est $c(1+t^2)/2=2/3$. Celle d’accord sur $2$ est $(1-c)(1-t)^2/2=g(t)$. Les deux modes ont donc, après mélange, les masses diagonales

$$
Q(0,0,0)=Q(1,1,1)=1/3,\qquad Q(2,2,2)=g(\tau).
$$

On a $0<g(\tau)<1/3$, par exemple parce que $(1-\tau)^2/2<1/8$ et $0<1-c<1$. La formule de chevauchement donne exactement la borne annoncée. Le gain des tirages privés sur le meilleur protocole déterministe vaut $g(\tau)=0{,}00478081270008655\ldots$. Comme contrôle rationnel, le même protocole avec $t=2/3$ et $c=12/13$ donne déjà une erreur de $77/234$.

## Rejeu

Depuis la racine du dépôt, le certificat accessible avec Python standard s’exécute par

```sh
python3 -B experiments/distributed_label_cuts/verify_total_variation.py
```

Le certificat vérifie les 27 masses de sortie comme identités polynomiales, borne la racine par dichotomie rationnelle et recalcule l’erreur par la définition de la TV sur l’exemple $t=2/3$. Pour les protocoles déterministes, il énumère les $3^{3+4+3}=59\,049$ choix de sorties locales et retrouve les six qui atteignent $1/3$.

Le développement Lean définit un mode par les cinq lignes de probabilités utilisées par ses sites. Le théorème `attained_minimum` borne l’erreur pour toute paire de modes et construit les dix lignes du protocole qui l’atteint. Il représente l’erreur par un moins le chevauchement diagonal. Le passage entre cette expression et la demi-somme des 27 écarts absolus est l’identité de variation totale donnée au début de la preuve. [Théorème Lean](../formal/degree_six/DegreeSix/SwitchedTernaryTV.lean) · [Borne sur les noyaux](../formal/degree_six/DegreeSix/SwitchedTernaryTVBound.lean) · [Maximum scalaire](../formal/degree_six/DegreeSix/SwitchedTernaryTVOptimum.lean)

[Programme de vérification](../experiments/distributed_label_cuts/verify_total_variation.py) · [Certificat exact](../experiments/distributed_label_cuts/total_variation.json) · [Note de session](../memory/2026-11-30.md)

En deux usages indépendants de cette ressource, le [protocole conjoint optimal](switched_two_use_total_variation.md) a une erreur de $71/576$.
