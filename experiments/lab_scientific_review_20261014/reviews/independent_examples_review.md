# Contre-vérification indépendante des exemples d’application

Date : 14 octobre 2026. Revue de Luna Max. Objet : cohérence des quatre exemples de `examples/applications.md` et `examples/applications.tex`, vérification de leur contrat et de leur chaîne de preuves. Ce rapport ne constitue ni une relecture exhaustive des preuves du laboratoire ni un audit d’antériorité.

## Avis

Les quatre exemples sont mathématiquement cohérents dans les régimes annoncés, sous réserve de garder visibles leurs niveaux de preuve. Les contrôles Python sont des calculs finis exacts en fractions rationnelles. Les énoncés universels cités viennent des résultats Lean G030/G032/G041–G043 ou des preuves analytiques FCL-033/FCL-054. Aucun des quatre exemples n’est un résultat empirique, et ces contrôles ne démontrent pas de nouveauté.

La correction éditoriale de `applications.tex` est nécessaire : la loi idéale du transcript est une Dirac seulement pour une préparation ponctuelle et une politique déterministe. Pour une politique randomisée, le transcript idéal peut être une loi mélangée; on ne peut alors déduire l’égalité de TV à `3/4` à partir de l’événement de succès `1/4`. La borne universelle applicable reste celle du théorème cité.

## Reconstitution des quatre exemples

### Trois labels, deux états, trois tours

Les mots `110`, `101`, `011` définissent les partitions `f_t`. Pour une ligne `(t,s,a)`, l’ensemble `B_{t,s}={j:f_t(j)=s}` est non vide et le noyau compte chaque `j` de ce bloc avec poids `1/|B_{t,s}|`, en envoyant simultanément l’observation `(j+a) mod 3` et l’état suivant `f_{t+1}(j)` (état final fixé à zéro). Cela produit un vrai noyau joint. Il y a `3×2×3=18` lignes; chacune est normalisée, avec masses dans `{0,1/2,1}`. Le calendrier tensoriel contient une unité sur chacun de `110,101,011`, a masse `3`, marges `(1,2)` dans chaque mode, et est tout entier sur la couche de poids deux.

Pour un label fixé `i` et une politique déterministe, le transcript idéal est déterminé récursivement. Pour le reproduire au tour `t`, le seul `j` possible est `i`; le poids conditionnel est donc `1/|B_{t,f_t(i)}|`. Chaque mot a exactement deux coordonnées égales à un, donc le produit des trois poids vaut `1/4`. La loi idéale étant une Dirac dans ce cas, la TV de cette construction vaut exactement `1−1/4=3/4`. Cette égalité ne doit pas être étendue aux politiques randomisées.

La vérification dynamique a bien l’état joint `(h,s)`: pour la loi conditionnelle à un label, `μ_{t+1}(h·(a,y),s')=Σ_s μ_t(h,s)Q_t(y,s'|s,π(h))`; l’action `a=π(h)` est choisie avant l’observation. La marginalisation de l’état n’intervient qu’au terme, `P(h)=Σ_s μ_T(h,s)`. Le certificat vérifie quatre politiques déterministes explicites et quatre préparations, donc 16 cas. Les TV obtenues sont `3/4` pour les Dirac, `7/12` pour l’uniforme, et `13/24` pour `(1/2,1/3,1/6)`, répétées pour chacune des quatre politiques. Cette sélection finie n’est pas l’énumération de toutes les politiques; l’universalité et l’optimalité proviennent de G030/G032/G041 (et les variantes de graine privée des portées propres à G042/G043).

### Seuil d’intégralité, q=4 contre q=5

Avec `m=2,T=3,r=1`, `n=2q+1`, `k=floor(3(q+1)/n)`, `b=3(q+1)−nk`, `a=n−b`. Pour `q=4`, `(n,k,a,b)=(9,1,3,6)` et les deux conditions sont `3|ka=3` et `3|(3−k)a=6`. Le témoin a une unité sur `100,010,001`, deux sur `110,101,011`, masse `9`, marges `(4,5)` dans les trois modes et couches `(0,3,6,0)`. Pour `q=5`, `(11,1,4,7)` viole les deux conditions puisque `3∤4` et `3∤8`. Les théorèmes G032 `finite_gh_integer_minimum_eq_iff` et `finite_gh_integer_gap_pos_iff` donnent respectivement l’atteinte à `q=4` et le strict gap à `q=5` parmi tous les tenseurs entiers du domaine considéré. Le certificat contrôle le témoin et les restes; il ne calcule ni `M_5` ni la taille du gap.

### Dimensionnement de mémoire, n=12

Ici `n=12,T=3,ε=1/2`, dans le régime analytique FCL-054 où `n>m` et `D=T(n−m)<n`. La suite utilisée est `σ_L=1/(4 cos²(π/(L+2)))`; `σ_2=1/2` et `σ_3<1/2`, donc `K=2`. À `m=10`, `D=6`, `L=ceil(12/(12−6))=2`, succès `1/2`; à `m=9`, `D=9`, `L=4`, succès `1/3`, erreur `2/3`. La formule entière de FCL-054 donne `ceil(((T−1)n+ceil(n/K))/T)=ceil((24+6)/3)=10`. À `m=10`, la comparaison statique FCL-033 donne succès `ceil(12/10)^{-3}=1/8`, erreur `7/8`.

La revue confirme les substitutions et les fractions, mais le caractère minimal global de dix états dépend de la preuve analytique FCL-054. Cette assertion n’est pas une formalisation Lean ni une preuve autonome du certificat. Le régime, `ε≤3/4`, l’horloge externe et l’absence de graine persistante doivent rester spécifiés.

### Perturbation de noyaux joints

Les encodeurs de base et perturbé ont respectivement les lignes `(1/2,1/2)` et `(501/1000,499/1000)`, de TV `α=1/1000`. Les noyaux n’utilisent que les issues jointes `(0,0)` et `(1,1)`. Pour l’état zéro, la masse sur `(0,0)` augmente de `β=1/5000` pour chacune des trois actions; sa masse complémentaire baisse de la même quantité. Pour l’état un, les lignes ne changent pas. Toutes les lignes restent non négatives et normalisées et les coordonnées jointes nulles restent nulles; la TV de ligne maximale est `β`. Ainsi `α+Tβ=1/1000+3/5000=1/625`.

Le programme propage les lois jointes `(h,s)` pour quatre politiques et quatre préparations, puis compare les lois de transcript après sommation sur l’état terminal. Il vérifie 16 cas exacts; leur maximum est `1751/5000000`, inférieur à `1/625=8000/5000000`. Le script ne couvre pas toutes les politiques adaptatives. La borne uniforme pour les noyaux joints vient de G042, pas des 16 calculs. G043 traite séparément l’intégration de tables privées mesurables dans sa propre portée.

## Limites éditoriales et de preuve

Dans le texte principal, présenter les résultats universels avec leurs hypothèses complètes; placer commandes, empreintes et tables de cas dans le supplément de reproductibilité. Maintenir une distinction visible entre (i) théorèmes Lean compilés G030/G032/G041–G043, (ii) substitutions exactes du certificat, et (iii) FCL-033/FCL-054 analytiques non Lean. Le fragment fournit quatre exemples quantitatifs théoriques mais aucun jeu de données ni validation sur un système réel. Les 16 cas ne représentent pas toutes les préparations ni toutes les politiques possibles. Les conclusions de nouveauté et de priorité restent hors de cette vérification.

Cette revue des quatre exemples ne remplace pas l’exemple D6 de plans/couplages demandé pour la synthèse complète : le scope séparé de la revue readiness le documente avec son statut Lean compilé et les limites NP53; si ce fragment TeX doit constituer à lui seul la section « applications », ajouter un renvoi explicite vers cette partie D6.

## Reproductibilité et empreintes

La commande de vérification déjà fournie a renvoyé `PASS_EXACT_FINITE_CHECKS` en 2,2 s avec un seul processus Python, en utilisant `fractions.Fraction`; aucun flottant ni solveur n’est impliqué. Le contrôle confirme 16 cas de machine à trois labels, 16 cas d’arrondi, l’atteinte GH à `q=4`, l’échec à `q=5`, le seuil FCL-054 spécialisé à 10 états et `α+Tβ=1/625`. Les empreintes et statuts de source sont consignés dans `independent_examples_review.json`. La SHA-256 actuelle du certificat est `7606750ceef8dab11871d3d254654a34594088f5af9f7f4b81c8558e30129133`.
