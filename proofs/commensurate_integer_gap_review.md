# Revue indépendante de la constante commensurable

10 octobre 2026, boucle seize, base `317b5de`. Lecture intégrale de
`commensurate_integer_gap.md`, CG.1–23 et sections1–8. Cette revue
est analytique ; elle ne repose sur aucun calcul exhaustif ou solveur.
Aucune formalisation compilée, priorité ou validation externe n'est
annoncée.

## 1. Version et conclusion

Version examinée, SHA256 :

```text
proofs/commensurate_integer_gap.md
06641b861d6ddc2ac6838ec8c8a0e9ae26d427e7f9bf1b00171efce9a1f53748
proofs/integer_gap_variational_construction.md
661b67dc28c873e5e1c2c5a7ba6b490876a5003f5c344ab64877b558e3063974
```

Aucun défaut identifié dans la preuve de

```text
lim_(q->infini) q^3(M_q-lambda_q)=f(1-f)/(2T^2),
f={k(T-k-1)/T}, k=Tr/m entier.
```

Les quantificateurs fixent m,T,r avant q. La limite porte bien sur
tous les q, et non seulement une classe. L'indépendance de m doit
se comprendre **à T et k fixés** : faire varier m,r en gardant
r/m=k/T ne change pas la constante. Il ne s'agit pas d'une
indépendance de r/m lorsque k change.

La revue d'IV et des dépendances EC, ES, EL est consignée dans
`integer_gap_limit_review.md`. CG utilise le liminf et les lemmes
de récupération d'IV ; sa preuve explicite ne dépend pas d'une
énumération de la liste de profils d'IG.

## 2. Réduction arithmétique et minoration

L'identité `r/m=k/T` donne les mêmes degrés GH inférieurs
`q-rho` à chaque sommet, où `rho=k(T-k-1)/T`. La différence de
la moyenne haute exacte à k vaut `k(T-k)/(Tq+k)` ; elle est
strictement entre0 et1 exactement quand q>rho. Ainsi q0=D+1,
avec D=floor(rho), est stabilisé, y compris lorsque f=0.

Les nombres `mf` et `Tf` sont entiers, car mrho et Trho le sont.
Dans un mode, écrire delta=f+u, u entier, et sommer
`u(u+1)>=0`. Comme `sum u=-mf`, on obtient
`sum delta^2>=mf(1-f)`, avec égalité exactement pour les valeurs
f et f-1, cette dernière apparaissant mf fois.

Dans le cas commensurable, c=1/T. La borne universelle
`Phi>=c^2||delta||^2/(2mT)` donne donc précisément
`f(1-f)/(2T^2)`. ES et EL fournissent d'abord la structure et
une liste finie des profils optimaux ; l'extraction d'un profil
fixe, puis d'une limite B, justifie le liminf pour les optima.
La finitude n'est pas supposée pour tous les tenseurs concurrents.

Si f=0, tous les degrés GH sont entiers dans le régime stabilisé ;
les conditions d'atteinte GH s'appliquent directement. Il n'est
pas nécessaire d'employer une construction connectée dans cette
branche, qui inclut toute possibilité commensurable à T=2.

## 3. Vérification des deux compteurs cycliques

Avec g=gcd(m,r), M=m/g, R=r/g, on a gcd(M,R)=1 et M divise T.
Écrire T=LM donne k=LR. Le résidu
`tau=-R(k+1) modulo M` est bien Mf ; ainsi t=g tau et j=L tau.

Pour une ligne indexée par (c,a), l'état au mode (b,h) est
`(c,a+h)`. Pour un mode fixé, cette application est une bijection
sur les m états ; la table B a donc marges1 et masse m.
Pour un bloc b fixé, h parcourt tous les résidus : a+h appartient
exactement R fois au groupe haut. Le nombre total de hauts est LR=k.

L'appartenance au groupe négatif `I+2h+epsilon_b` devient
`a-h-epsilon_b dans I`. Elle a exactement tau solutions en h.
Chaque ligne possède donc L tau=j négatifs, indépendamment du
choix des epsilon_b. Les deux nombres imposés sont simultanés,
et non obtenus par deux permutations incompatibles.

## 4. Vérification de la correction de parité

La somme des intersections haut/négatif sert à réaliser ensuite
les degrés de chaque couche. Elle est différente des comptages
ligne par ligne précédents et doit être contrôlée séparément.

Si M est impair, la permutation h->2h donne R tau par bloc et
par copie d'états. Si M et tau sont pairs, chaque parité apparaît
tau/2 fois dans I ; chaque état haut appartient à tau translatés.
On retrouve R tau.

Si M est pair et tau impair, R est impair. Les nombres d'éléments
pairs/impairs dans les deux intervalles sont `(R+1)/2,(R-1)/2`
et `(tau+1)/2,(tau-1)/2`. Les décalages pairs donnent donc

```text
2[(R+1)(tau+1)/4+(R-1)(tau-1)/4]=R tau+1.
```

Un décalage impair échange les deux parités et donne R tau-1.
Enfin `tau=-R(LR+1) modulo M` implique
`tau=L+1 modulo2`. Comme tau est impair, L est pair. Alterner
epsilon_b=0,1 fournit autant de chaque signe. Avec les g copies,
la somme totale vaut `gLR tau=Trf`, exactement CG.15.

## 5. Énergie et graines des deux couches

Le profil `delta=f-1_N` est tangent et de norme carrée
`Tm f(1-f)`. Chaque cellule de B a j=Tf négatifs ; sa somme de
delta est donc nulle. L'identité
`L_B=T I-sum_e B_e 1_e 1_e^t` donne `L_B delta=T delta`.
Le profil est ainsi orthogonal au noyau, et la valeur quadratique
atteint exactement le minorant. La connexité de B n'est pas
supposée et n'est pas nécessaire à cette égalité quadratique.

À q0=D+1, les degrés inférieurs `q-D-1_N` sont0 ou1 ; les
supérieurs `D+sigma+1_N` sont non négatifs. Leur somme vaut la
marge q+sigma. La masse inférieure est `m(1-f)>0`, entière.

Pour la couche supérieure, les comptes hauts par mode sont
`h_t=r(D+1)+x_t`. Ils sont entre0 et b puisque tous les degrés
sont non négatifs et leur somme dans le mode vaut b. Le total
des h_t vaut `(k+1)b`, grâce à CG.15. Parcourir les lignes modulo b
en segments de longueurs h_t donne une matrice binaire : aucun
segment ne répète une ligne, et chaque ligne est visitée k+1 fois.

La même vérification pour `h'_t=r(q-D)-x_t` donne des segments
de longueurs entre0 et a_q et un total k a_q. Les affectations
des états à l'intérieur de chaque mode ne portent aucune autre
contrainte. Les deux tableaux de couches réalisent donc tous
les degrés prescrits exactement, sans théorème d'intégralité
supplémentaire.

## 6. Récupération sur tous les entiers

Si f>0, T>=3 et le support de la couche complète k est connexe.
Le mélange rationnel `B_epsilon=(1-epsilon)B+epsilon B0` reste
dans P et possède cette connexité. Choisir J tel que J B_epsilon
soit entier, puis écrire chaque `q-q0=uJ+s`, `0<=s<J`, donne

```text
A_q=A0+uJ B_epsilon+sB.
```

L'incrément B est lui-même entier et a degré1 à chaque sommet,
tout dans la couche k. Il absorbe donc le reste s sans changer
delta. A_q est réalisable pour chaque q>=q0 et se normalise
vers B_epsilon. IV donne sa constante exacte pour epsilon fixé.
La borne `Phi(B_epsilon,delta)<=Phi(B,delta)/(1-epsilon)`
et le passage epsilon->0 donnent ensuite le limsup optimal.

Cette succession de limites n'exige aucune estimation uniforme
en epsilon. Elle évite l'inférence fausse « Phi finie implique
égalité pour toute suite vers une limite déconnectée ».

## 7. Recoupements et attribution

Les substitutions m2,T4,r1 et m3,T3,r1 donnent respectivement
f=1/2 et f=1/3, donc1/128 et1/81, en accord avec VC. Le cas
binaire à trois tours est non commensurable et n'est pas déduit
de CG ; sa constante9/320 vient de la preuve distincte antérieure.

Le complément daté de `../literature/round16.md` compare la
construction à la mixabilité des matrices binaires : l'équilibrage
d'un seul comptage par permutations de colonnes est classique.
CG réalise en plus deux comptages simultanés et le total de leurs
intersections nécessaire aux graines. Aucun théorème couvrant
exactement cette combinaison et sa constante spectrale n'a été
identifié dans les passages examinés. Cette recherche bornée
n'établit ni nouveauté ni importance majeure.
