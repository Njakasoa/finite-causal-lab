# Antériorité des constantes de parité sur le chemin commuté

Audit ciblé du 30 novembre 2026. La quantité étudiée est l’erreur optimale $\varepsilon_n$ en variation totale sur les **trois sorties jointes**, pour une cible diagonale ternaire uniforme. Les $n$ usages sont indépendants, le mot des modes est public, et chaque bit restant est visible des deux sites incidents. Les noyaux locaux peuvent traiter tous les registres ensemble.

## Une antériorité explicite pour les valeurs numériques

Ray Ganardi, Marek Miller, Tomasz Paterek et Marek Żukowski calculent la loi produit bipartite la plus proche d’une loi diagonale de poids $p_i$. Leur théorème 5, section 3.2, donne le minimum et un optimiseur. La distance après transposition partielle utilisée dans l’article coïncide avec la TV sur ces lois diagonales classiques. Lorsque le premier poids est $p$ et que le reliquat $1-\sqrt p$ tient dans la capacité $\sqrt{p_2}$ du deuxième symbole, leur équation (11) donne $1-p-(1-\sqrt p)^2$. [Ganardi et al., *Hierarchy of correlation quantifiers comparable to negativity*, Quantum 6, 654 (2022), théorème 5, équations (11)–(12) et annexe C](https://arxiv.org/pdf/2111.11887v2)

| Cible du calcul bipartite antérieur | Erreur optimale vers un seul produit | Lien avec le jalon |
|---|---|---|
| $(1/3,1/3,1/3)$ | $2/\sqrt3-2/3$ | Constante des $n$ pairs. |
| $(2/3,1/3)$ | $2\sqrt{2/3}-4/3$ | La constante des $n$ impairs en est le double. |

Les radicaux et le mécanisme local de saturation en racine carrée ont donc un antécédent précis. Le théorème 5 optimise sur **un seul** produit. L’identification des limites de $2^n\varepsilon_n$ demande en plus de contrôler simultanément $2^n$ modes, de traiter le site central et de réaliser la borne avec ses bits accessibles.

## Autres résultats proches

| Source primaire | Portée pour cette comparaison |
|---|---|
| Böcherer et Geiger, *Optimal Quantization for Distribution Synthesis* (2013, révision 2016), lemme 3 et algorithme d’arrondi. [Texte](https://arxiv.org/pdf/1307.6843) | Si les sites appliquent une même fonction déterministe à leur seule graine commune uniforme à $M$ valeurs, la loi retournée a des masses multiples de $1/M$. Les effectifs les plus équilibrés donnent, pour une cible uniforme à $q$ valeurs, une TV de $r(q-r)/(Mq)$ où $r=M\bmod q$. Pour $M=2^n$ et $q=3$, on retrouve $2/(3M)$ pour les deux parités. La TV du lab vaut la moitié de la norme $\ell^1$ de l’article. |
| Wang, *Polynomial Sample Complexity of Noninteractive Simulation over Finite Alphabets* (prépublication du 9 novembre 2026), cas de corrélation maximale égale à 1 dans les preuves pour les sorties binaires puis finies. [Texte](https://arxiv.org/html/2611.11974v1) | Deux agents partitionnent les atomes d’une variable déjà commune. Si son plus gros atome vaut $p$, l’erreur est majorée par une constante d’alphabet fois $p^n$. Dans notre cas cette construction s’applique directement aux trois sites avec $p=1/2$. Une majoration $O(2^{-n})$ seule était donc déjà accessible. |
| Jain, Shi, Wei et Zhang, *Efficient protocols for generating bipartite classical distributions and quantum states* (SODA 2013), introduction et cadre de génération. [Texte des auteurs](https://www.cse.cuhk.edu.hk/~syzhang/papers/QStateGen.pdf) | Le rang non négatif classique compte le nombre de termes produits avec des **poids libres**. Une diagonale ternaire admet immédiatement trois termes de poids $1/3$. La contrainte du lab impose les poids $2^{-n}$ des modes et une ressource locale précise dans chacun. Une borne sur le nombre de termes seule perd cette information. |
| Kamath et Anantharam, *On Non-Interactive Simulation of Joint Distributions* (2015, révision 2016). [Texte](https://arxiv.org/abs/1505.00769) · Chan, Mukherjee, Vippathalla et Zhou, *Multiterminal Secret Key Agreement with Nearly No Discussion* (2019). [Texte](https://arxiv.org/abs/1904.11383) | Le premier étudie la simulation en TV par deux agents à partir d’observations i.i.d. Le second relie la capacité multiterminale à la fonction commune de Gács–Körner dans le régime de discussion de taux nul. La capacité porte sur un débit asymptotique de clé. Ici la cible reste une seule étiquette à trois valeurs pendant que $n$ croît. |

## Conclusion de la recherche

Les recherches ont porté sur la simulation non interactive, les mots de mode communs, la quantification à dénominateur fixé, le rang non négatif et les mélanges équipondérés de lois produits. Des recherches par les deux constantes numériques et par les références au théorème 5 ont complété la comparaison. Dans les sources primaires examinées, aucun énoncé identifié ne donne, pour ce réseau, **les deux limites de parité de l’erreur optimale et le contrôle du reste en $O(8^{-n})$ sur $\varepsilon_n$**. C’est cet énoncé au niveau du réseau que le lab peut présenter comme son nouveau jalon. La priorité internationale reste ouverte.
