# Avis externe Claude — texte intégral conservé

Avis généré par Claude Opus 5.5 High sur le seul prompt public empreinté.
Réponse réussie de la seconde tentative ; la première tentative sans avis
est conservée séparément. Ce texte est une contrelecture, pas un certificat
local ni une formalisation compilée. Voir root_review.md pour le tri retenu.

# Audit de deux arguments (lemme des répliques ; fixation de l'aléa et padding)

**Périmètre.** Je n'examine que les deux extraits fournis. Je ne vérifie ni le théorème principal, ni le lemme `borel-rules`, ni les calculs gaussiens des sections suivantes. Je ne me prononce pas sur la nouveauté.

---

## 1. Inégalité d'information des répliques

### 1.1 Reconstruction

On écrit le cas discret pour la lisibilité. Le cas borélien standard suit par les mêmes règles de chaîne pour l'entropie relative.

Posons $K=\mathrm{TC}(S_{1:t})=\mathrm{KL}(Q\Vert p^{\otimes t})$ et $K_W=\mathbb E_W\,\mathrm{KL}(P_{S_{1:t}\mid W}\Vert\bigotimes_i P_{S_i\mid W})$.

**Identité (1).** On décompose $D:=\mathrm{KL}(P_{S_{1:t},W}\Vert p^{\otimes t}\otimes P_W)$ dans les deux ordres :
- en conditionnant d'abord sur le tuple : $D = K + I(S_{1:t};W)$ ;
- en conditionnant sur $W$ : $D = \mathbb E_W\,\mathrm{KL}(P_{S\mid W}\Vert p^{\otimes t}) = K_W+\sum_i I(S_i;W)$.

Donc $\sum_i I(S_i;W)=I(S_{1:t};W)+K-K_W$. Comme $D\le K+H(W)<\infty$, tous les termes sont finis et la soustraction est licite. **L'appariement des lois de paires sert seulement à remplacer $\sum_i I(S_i;W)$ par $t\,I(S;W)$.**

**Identité (2).** C'est la même décomposition, conditionnellement à $B$, pour $U_i=\phi_B(S_i)$. Il faut que la loi de $U_{1:t}$ sachant $B=b$ soit $(\phi_b^{\otimes t})_\#Q$, de marginales $p_b$. Cela exige $B\perp S_{1:t}$. Pour remplacer $\sum_i I(U_i;W\mid B)$ par $t\,I(\phi_B(S);W\mid B)$, il faut de plus que $(S_i,W,B)$ ait la même loi pour tout $i$. Cela exige $B\perp(S_i,W)$ pour chaque $i$, en plus de l'appariement.

**Monotonicité.** La corrélation totale décroît sous des applications coordonnée par coordonnée : le poussé en avant du produit des marginales est le produit des marginales poussées. On en tire $K'\le K$. Pour $K'_W\le K_W$, il faut que la loi de $S_{1:t}$ sachant $(B,W)=(b,w)$ soit celle sachant $W=w$. C'est ici qu'intervient **l'indépendance jointe** $B\perp(S_{1:t},W)$.

**Identité de projection.** Par la règle de chaîne,
$I(S,B;W)=I(B;W)+I(\phi_B(S);W\mid B)+I(S;W\mid B,\phi_B(S))$.
Par ailleurs, $I(S,B;W)=I(S;W)+I(B;W\mid S)$. Si $B\perp(S,W)$, on a $I(B;W)=0$ et $I(B;W\mid S)=0$, d'où l'identité énoncée.

**Conclusion.** En soustrayant (2) de (1) :
$$\textstyle\sum_i I(S_i;W\mid B,U_i)=I(S_{1:t};W\mid B,U_{1:t})+(K-K')-(K_W-K'_W),$$
où l'on a utilisé $I(S_{1:t};W)-I(U_{1:t};W\mid B)=I(S_{1:t};W\mid B,U_{1:t})\le H(W)$.

La preuve est correcte sous les hypothèses énoncées.

### 1.2 Observation : forme sommée sans appariement

Le calcul ci-dessus établit, **sans hypothèse d'appariement des paires** (avec $K,K'$ relatifs aux produits des marginales effectives) :
$$\textstyle\sum_{i=1}^t I(S_i;W\mid B,\phi_B(S_i))\le H(W)+K-K'.$$
L'appariement sert uniquement à rendre les $t$ termes égaux. Sans lui, la conclusion vaut pour la moyenne, donc pour le minimum, mais pas pour un indice désigné à l'avance. C'est la bonne façon de dire pourquoi « marginales égales » ne suffit pas.

### 1.3 Contre-exemples minimaux (alphabets finis, $B$ trivial sauf mention)

**(a) Marginales égales sans lois de paires égales.**
- Données : $t=2$, $S_1,S_2$ bits uniformes i.i.d., $W=S_1$, $\phi$ constant.
- Valeurs : $K=K'=0$, $H(W)=\log 2$.
- Bilan : $t\,I(S_1;W)=2\log2>\log 2$. **L'énoncé affaibli est faux.**
- La forme sommée tient, elle : $\log2+0\le\log2$.

**(b) Indépendance de $B$ seulement par blocs séparés.**
- Données : $t\ge2$, $S_i$ bits uniformes i.i.d., $B$ bit uniforme indépendant, $W=S_1\oplus B$, $\phi_B$ constant.
- Hypothèses vérifiées en apparence :
  - les paires $(S_i,W)$ sont toutes de loi uniforme produit, donc l'appariement tient ;
  - $B\perp S_{1:t}$ et $B\perp W$ ;
  - $K=K'=0$.
- Mais $B\not\perp(S_1,W)$, et $I(S_1;W\mid B)=\log2$.
- Bilan : $t\log2>\log2=H(W)$. **L'indépendance jointe de la projection auxiliaire est indispensable.**

**(c) Forme conditionnelle : indépendance seulement non conditionnelle.**
- Données : $S_{1:t},B,W$ bits uniformes mutuellement indépendants, et $C=B\oplus W\oplus S_1$.
- Sachant $C$ :
  - $S_{1:t}$ reste i.i.d. uniforme, donc $K_C=0$ ;
  - $(S_1,W)$ reste uniforme produit, ce qui préserve l'appariement conditionnel ;
  - mais $W=C\oplus B\oplus S_1$, donc $I(S_1;W\mid B,C)=\log2$.
- Bilan : $t\log2>H(W\mid C)=\log2$. La phrase « all of these hypotheses hold there » doit donc se lire comme **$B\perp(S_{1:t},W)\mid C$**. L'indépendance non conditionnelle ne suffit pas.

**(d) $K<\infty$ n'est pas décoratif.**
- En régression sans bruit avec $n$ lignes génériques et $n\ge d-1$, la tranche $\{x\in S^{d-1}:Ax=Y\}$ est finie : deux points si $n=d-1$, un seul si $n\ge d$.
- Le postérieur est donc atomique. $Q$ charge alors la diagonale $\{S_1=S_2\}$, qui est $p\otimes p$-négligeable, et $K=+\infty$.
- Le lemme ne dit rien pour des blocs de cette longueur. **À vérifier dans les sections non fournies :** les blocs utilisés ont-ils strictement moins de $d-1$ lignes, et $K$ y est-il effectivement fini ?

### 1.4 Couplage par répliques postérieures

L'argument « conditionner sur les données » est correct **à condition que $W\perp S\mid(A,Y)$**, et que les données conditionnantes contiennent tout ce dont $W$ dépend (hors aléa indépendant). Deux points méritent attention.

1. **Message qui dépend de lignes antérieures.** Si $W$ est l'état en fin de bloc et dépend de lignes antérieures, les répliques tirées du postérieur sachant le *seul* bloc courant ne vérifient pas l'appariement. Il faut tirer sachant (état antérieur $C$, bloc courant). Dans ce cas, la marginale commune $p$ devient $P_{S\mid C}$, qui n'est plus uniforme.
2. **Mesures exactes à labels égaux.** Les « mesures exactes à labels égaux » annoncées dans le titre de section sont calculées, a priori, sous le prior uniforme. **Point à vérifier :** l'application conditionnelle utilise-t-elle la loi des répliques sous $P_{S\mid C}$, ou une borne qui la contrôle ? Je ne peux pas en juger avec l'extrait.

Un point favorable : si $B$ est construit à partir de lignes futures (par exemple $\phi_B(s)=A's$), l'indépendance jointe $B\perp(S_{1:t},W)\mid C$ est naturelle. En effet, les lignes gaussiennes futures sont indépendantes de tout le passé, du signal et des répliques. Elle doit toutefois être énoncée, puisque (b) et (c) montrent qu'elle est nécessaire.

---

## 2. Fixation de l'aléa partagé et padding

### 2.1 Reconstruction

**Étape 1 : choix d'une graine.** Soit $f(r)$ le succès conditionnel à la graine $r$, sous le prior uniforme. On a $\mathbb E f\ge p$. Si l'on avait $f<p$ p.s., alors $\int(p-f)>0$ (intégrale d'une fonction p.s. strictement positive), ce qui est contradictoire. Donc $\{f\ge p\}$ est de mesure positive, et rencontre l'ensemble de mesure pleine où :
- la loi conditionnelle est l'expérience à graine fixée ;
- $(S,\text{lignes})$ garde sa loi d'origine ;
- l'initialisation conditionnelle reste indépendante de $(S,\text{lignes})$.

Ces deux dernières propriétés découlent de $(\text{init},\text{graine})\perp(S,\text{lignes})$. L'étape est correcte.

**Étape 2 : pré-génération de l'aléa.** Pour chaque couple (indice $j$, état $\sigma$), on tire un uniforme $V_{j,\sigma}$. La destination (y compris l'arrêt) est obtenue par la fonction de répartition du noyau $k(\sigma,X_j,Y_j;\cdot)$.

Chaque $V_{j,\sigma}$ sert au plus une fois, puisque l'indice $j$ n'est visité qu'une fois. Il est indépendant de $(X_j,Y_j)$ et du passé, donc la loi du chemin est inchangée. Même chose pour les sorties $O_{\sigma,\tau}$ pré-tirées. L'étape est correcte.

**Remarque sur $p'<p$.** L'argument de l'étape 1, appliqué à la fonction mesurable « succès sachant la réalisation », donne directement une réalisation de succès $\ge p$. La restriction $p'<p$ est donc inutile, mais inoffensive.

**Étape 3 : padding.** À la couche $j$, il y a au plus $2^M$ états actifs, plus une copie gelée par indice d'arrêt antérieur. Cela donne au plus $(T+1)2^M$ états gelés, d'où la borne $(T+2)2^M$ (légèrement lâche, mais valide). On obtient $H\le\log|\text{support}|=h_T$, et de même $H(\cdot\mid C)\le h_T$.

Le couple gelé (état, $\tau$) détermine bien la sortie après dérandomisation, car la règle de sortie dépend de $\tau$. Les échantillons ignorés laissent l'état inchangé. Dans un usage de type §1.4, ils font partie des « données » sur lesquelles on conditionne les répliques, et $W\perp S\mid$ données reste vrai.

### 2.2 Succès moyen sous le prior contre graine uniforme en le signal

Le lemme fournit une graine dont le succès **moyenné sur $s$ uniforme** est $\ge p$. Il ne fournit **pas** une graine qui réussit pour tout $s$.

**Contre-exemple minimal.**
- Données : $s\in\{0,1\}$, graine $R$ uniforme sur $\{0,1\}$, apprenant « sortir $R$ ».
- Version randomisée : succès $1/2$ pour **chaque** $s$.
- Version à graine fixée $r$ : succès $1$ si $s=r$, $0$ sinon. Le pire cas vaut $0$, et la moyenne sous le prior vaut $1/2$.

Le sens valide est celui de Yao :

pire cas randomisé $\ge p$ ⇒ moyenne sous le prior $\ge p$ ⇒ une graine déterministe de moyenne $\ge p$.

La première implication exige que $s\mapsto$ succès$(s)$ soit mesurable. C'est précisément ce que garantit l'exigence de mesurabilité jointe de la définition. **Toute la suite doit donc n'utiliser que le succès moyen sous le prior uniforme.** Une étape qui invoquerait, après fixation, une garantie « pour tout $s$ » ou « pour presque tout $s$ » serait fausse.

Corollaire : si l'on veut qu'une seule graine satisfasse simultanément deux critères en moyenne, il faut un argument de type Markov/union. Un seul passage à la moyenne ne suffit pas.

### 2.3 Indépendance jointe de (initialisation, graine)

**Contre-exemple.**
- Données : $s\in\{0,1\}$ uniforme, $R$ uniforme, $\text{init}=s\oplus R$.
- On a bien $\text{init}\perp s$ et $R\perp s$ séparément, mais pas conjointement.
- L'apprenant « sortir init $\oplus R$ » réussit avec probabilité $1$.
- À $R=r$ fixé, l'initialisation conditionnelle vaut $s\oplus r$ et dépend du signal. Le « fixed-seed experiment » n'est plus un apprenant admissible.

L'hypothèse jointe de la définition est donc exactement celle qu'il faut. C'est l'analogue de (b) au §1.

### 2.4 Remplacement borélien : rôle caché du prior uniforme et de $d\ge2$

Je ne vois pas `borel-rules`. Modifier une règle sur un ensemble $\lambda$-négligeable ne change le succès que si la loi de chaque $(X_j,Y_j)$ est absolument continue par rapport à $\lambda=\gamma_{1,d}\otimes dy$.

- **Sous le prior uniforme avec $d\ge2$, c'est vrai.** Sachant $X=x\ne0$, $Y=|x|\,u$ où $u$ a pour densité $\propto(1-u^2)^{(d-3)/2}$ sur $(-1,1)$. Comme il y a un nombre fini d'indices, une modification sur un ensemble négligeable change le chemin avec probabilité $0$.
- **Pour un signal fixé, c'est faux.** $(X,Y)$ vit alors sur le graphe $\{y=\langle x,s\rangle\}$, qui est $\lambda$-négligeable. La règle $\mathbf 1\{y=\langle x,s_0\rangle\}$ est $\lambda$-p.p. nulle, mais vaut $1$ p.s. quand $s=s_0$.
- **Pour $d=1$, c'est faux aussi** : $S^0=\{\pm1\}$, et la loi est singulière même sous le prior.

L'ordre « passer au prior uniforme, puis remplacer » du texte est donc nécessaire, et non un choix de commodité. **À vérifier :** `borel-rules` suppose-t-il explicitement $d\ge2$ ?

---

## 3. Ce qui est établi et ce qui ne l'est pas

**Établi (vérifié ici, sous hypothèses explicites) :**
- les identités (1), (2), l'identité de projection et l'identité exacte finale ;
- l'inégalité du lemme, ainsi que sa forme sommée sans appariement ;
- la propriété d'appariement des répliques postérieures lorsque $W\perp S\mid$ données ;
- la sélection d'une graine, puis d'une réalisation déterministe, en succès **moyen sous le prior** ;
- le comptage de padding, $h_T=M\log2+\log(T+2)$.

**Non vérifié (hors de l'extrait) :**
- le théorème de borne inférieure en régression gaussienne ;
- la loi explicite des mesures à labels égaux et la finitude de $K$ (cf. 1.3(d)) ;
- les estimations de $K-K'$ ;
- l'application conditionnelle bloc par bloc, sous un prior conditionnel non uniforme (cf. 1.4) ;
- le lemme `borel-rules`.

Les identités ci-dessus sont purement algébriques et informationnelles. Elles ne disent rien, à elles seules, sur la taille de $K-K'$, et c'est là que réside tout le contenu quantitatif d'une borne gaussienne.

---

## 4. Un petit usage en mémoire finie

**Hypothèses (toutes explicites).**
1. $S$ uniforme sur $\{-1,+1\}^n$.
2. $D_k=S_kN_k$, avec des $N_k$ i.i.d. indépendants de $S$ et $\Pr(N_k=1)=\tfrac{1+\delta}2$, où $\delta\in[0,1)$.
3. $W=f(D,R)$, avec $R\perp(S,D)$, et $W$ prend au plus $2^M$ valeurs. Exemple : l'état d'un automate à $M$ bits lisant $D$.
4. $S_1,\dots,S_t$ i.i.d. de loi $P_{S\mid D}$ sachant $D$, indépendants de $(S,W)$ sachant $D$.
5. $B$ trivial et $\phi$ constant, donc $K'=0$. Une vraie projection ne ferait qu'améliorer la borne.

**Vérification des hypothèses du lemme.** Par 3 et 4, $(S_i,W)\sim(S,W)$ (§1.4). L'alphabet est fini et $p$ a un support plein, donc $K<\infty$.

**Calcul de $K$.**
- Le rapport de vraisemblance s'écrit $\pi_D(s)=\prod_k(1+\delta s_kD_k)$, et $D$ est uniforme.
- Par $\mathrm{KL}\le\log(1+\chi^2)$, avec $D,D'$ i.i.d. :
$$K\le\log\mathbb E_{D,D'}\Big[\Big(\textstyle\int\pi_D\pi_{D'}\,dp\Big)^t\Big]=n\log\frac{(1+\delta^2)^t+(1-\delta^2)^t}{2}\le\frac{nt^2\delta^4}{2}.$$
- La dernière inégalité utilise $\tfrac12\big((1+a)^t+(1-a)^t\big)\le\cosh(ta)\le e^{t^2a^2/2}$.

**Conclusion.** Le lemme donne, pour tout entier $t\ge1$,
$$I(S;W)\le\frac{M\log2}{t}+\frac{nt\delta^4}{2}.$$
Avec $t=\lceil\sqrt{2M\log2/(n\delta^4)}\rceil$, on obtient
$$I(S;W)\le\delta^2\sqrt{2nM\log2}+\frac{n\delta^4}{2}.$$

**Portée, honnêtement.** Cet exemple illustre le mécanisme : le membre de gauche croît linéairement en $t$, tandis que la corrélation totale des répliques est quadratique en $t$ à faible rapport signal/bruit. Ce n'est pas une borne nouvelle ni optimale. Ici, l'inégalité forte de traitement des données (coefficient $\delta^2$ du canal binaire symétrique, qui tensorise) donne directement $I(S;W)\le\delta^2M\log2$, ce qui est meilleur dès que $M\log2<2n$.

Pour l'enchaîner sur un flux, il faut en plus :
- la dérandomisation et le padding du §2, qui donnent $H(W)\le h_T$ ;
- la version conditionnelle du lemme, avec indépendance **conditionnelle** de $B$ et des répliques tirées sachant (état antérieur, bloc courant).
