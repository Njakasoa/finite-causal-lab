# Contre-vérification Luna Max — répliques et fixation de l’aléa

## Périmètre et limites

J’ai relu le champ result de experiments/round73_claude/retry_128k/result.json et vérifié ses étapes algébriques contre les seuls extraits publics déjà désignés : Posterior-replicas.../sections/02-replicas.tex:1–96 et Memory-and-precision.../sections/01-model-endpoint.tex:285–346. Je n’ai ni recherché d’autres sources, ni vérifié le théorème gaussien global, le lemme borel-rules, les estimations gaussiennes ultérieures ou l’exemple applicatif final. Aucun code tiers n’a été exécuté et aucune compilation n’a été faite.

## Lemme d’information des répliques

Soit \(Q\) la loi du tuple \(S_{1:t}\), de marginales communes \(p\), avec \(K=D(Q\Vert p^{\otimes t})<\infty\), et soit \(W\) fini. En développant
\[
D\!\left(P_{S_{1:t},W}\middle\Vert p^{\otimes t}\otimes P_W\right)
\]
conditionnellement, d’une part, à \(S_{1:t}\), puis d’autre part à \(W\), on obtient exactement
\[
K+I(S_{1:t};W)=K_W+\sum_i I(S_i;W),
\]
où \(K_W=\mathbb E_W D(P_{S_{1:t}|W}\Vert\bigotimes_iP_{S_i|W})\). L’appariement des lois \((S_i,W)\) remplace la somme par \(tI(S_1;W)\). La finitude nécessaire suit de \(D\le K+H(W)<\infty\).

Si \(B\perp(S_{1:t},W)\) et \(U_i=\phi_B(S_i)\), la même décomposition conditionnelle à \(B\) donne
\[
K'+I(U_{1:t};W\mid B)=K'_W+\sum_i I(U_i;W\mid B).
\]
Les applications coordonnées donnent \(K'\le K\) et \(K'_W\le K_W\); pour la seconde inégalité, l’indépendance doit rester vraie après conditionnement par \(W\), ce que garantit l’indépendance **jointe** de \(B\) avec \((S_{1:t},W)\). Comme \(U_{1:t}\) est fonction de \((B,S_{1:t})\), cette même indépendance donne
\[
I(S_{1:t};W)-I(U_{1:t};W\mid B)=I(S_{1:t};W\mid B,U_{1:t}).
\]
La soustraction est donc l’identité exacte aux lignes 69–75 de l’extrait. Enfin \(I(S_{1:t};W\mid B,U_{1:t})\le H(W)\) et \(K_W-K'_W\ge0\), ce qui prouve l’inégalité annoncée. Je ne trouve pas d’erreur algébrique dans le lemme sous ses hypothèses (02-replicas.tex:34–79).

Sans appariement des paires, la même soustraction borne la somme
\[
\sum_i I(S_i;W\mid B,U_i)\le H(W)+K-K'.
\]
Elle borne donc la moyenne et, a fortiori, le minimum des indices, mais pas un indice fixé à l’avance. L’appariement est précisément ce qui permet de remplacer la somme par \(t\) fois un même terme.

## Pourquoi l’indépendance doit être conjointe

L’affaiblissement à deux indépendances marginales est réellement faux. Prenons \(S_i\) des bits iid équitables, \(B\) un bit équitable indépendant du tuple et \(W=S_1\oplus B\), avec \(\phi\) constante. Les paires \((S_i,W)\) ont toutes la même loi produit; \(B\perp S_{1:t}\) et \(B\perp W\) séparément. Pourtant \(K=K'=0\), \(H(W)=\log 2\) et \(I(S_1;W\mid B)=\log 2\). Pour \(t\ge2\), la conclusion faiblement hypothésée demanderait \(t\log 2\le\log 2\), contradiction. Le défaut exact est \(B\not\perp(S_{1:t},W)\), puisque \(B=S_1\oplus W\). Ce calcul confirme le contre-exemple du résultat relu.

La version conditionnelle a la même exigence dans chaque strate. Si \(S_{1:t},B,W\) sont initialement des bits mutuellement indépendants et \(C=B\oplus W\oplus S_1\), alors sachant \(C\), le tuple reste iid uniforme et chaque paire \((S_i,W)\) reste produit avec la même loi. Mais \(B\) n’est pas indépendant conjointement de \((S_{1:t},W)\) sachant \(C\), et \(I(S_1;W\mid B,C)=\log 2\), tandis que les autres termes correspondants valent zéro. Ainsi la clause « toutes les hypothèses » de la version conditionnelle (02-replicas.tex:41–44) doit inclure \(B\perp(S_{1:t},W)\mid C\), et pas seulement l’indépendance non conditionnelle ou l’appariement des paires conditionnellement à \(C\).

## Fixation de la graine : moyenne contre garantie universelle

Si \(f(r)\) est le succès moyenné sur le prior uniforme et les autres aléas conditionnellement à la graine \(r\), \(\mathbb E f(R)\ge p\) implique qu’il existe, dans tout ensemble de graines admissibles de mesure pleine, une graine avec \(f(r)\ge p\). La preuve donnée aux lignes 313–325 est correcte : si \(f<p\) presque sûrement, la fonction \(p-f\) serait strictement positive presque sûrement et aurait une intégrale positive. L’indépendance conjointe de (initialisation, graine) avec le signal et les lignes garantit aussi que, pour presque toute graine fixée, l’initialisation conditionnelle reste indépendante des données. Des indépendances séparées de l’initialisation et de la graine ne suffiraient pas.

Cette sélection garantit seulement le **succès moyen sous le prior**. Elle n’extrait pas une graine qui réussit pour chaque signal. L’exemple binaire de la contre-revue — graine uniforme \(R\), sortie \(R\), signal uniforme sur deux valeurs — vérifie cette distinction : la règle randomisée réussit avec probabilité \(1/2\) pour chaque signal, tandis qu’après fixation d’une graine le pire cas vaut zéro. La dérandomisation ultérieure, par pré-échantillonnage des choix finis et de la sortie, ne donne explicitement que tout seuil \(p'<p\) (lignes 327–338) et conserve elle aussi la moyenne sur le prior. Le padding compte l’état gelé et l’indice d’arrêt, d’où \((T+2)2^M\) (lignes 340–345); il ne transforme pas la garantie moyenne en garantie uniforme.

## Rôle du prior conditionnel

L’extrait du lemme est abstrait en son marginal commun \(p\); \(p\) n’a pas à être uniforme. Il peut donc être appliqué après conditionnement par une variable de passé \(C\), mais seulement si, pour presque tout \(c\), la loi des répliques a marginale \(p_c=P(S\mid C=c)\), les lois de paires \((S_i,W)\mid C=c\) sont appariées, \(B\perp(S_{1:t},W)\mid C=c\), \(W\) reste fini et \(K_c<\infty\). Ce sont les hypothèses à vérifier dans chaque expérience conditionnelle, pas des conséquences automatiques du lemme.

Le couplage des lignes 81–94 est valide sous sa condition : \(W\) est tiré depuis les données, conditionnellement indépendamment du signal, puis les répliques sont tirées iid du posterior sachant ces mêmes données et indépendamment de \(W\). Alors chaque paire \((S_i,W)\) reprend la loi originale. Si \(W\) dépend aussi d’un état antérieur \(C\), des répliques tirées sachant seulement le bloc courant ne garantissent plus cet appariement en général. Il faut inclure \(C\) (ou toute l’information antérieure pertinente) dans la condition; le prior devient alors \(p_c\), qui n’est généralement plus uniforme. L’inégalité informationnelle abstraite reste utilisable avec \(p_c\), mais une formule de mesures exactes établie sous prior uniforme ne peut être réutilisée sans démonstration distincte. Les deux extraits fournis ne permettent pas de décider si l’application ultérieure effectue correctement cette étape, ni si \(K_c\) y est fini. Je classe donc ce point comme une obligation de vérification non résolue, pas comme une faille démontrée du théorème.

## Conclusion de cette contre-vérification

Aucun problème réel n’est trouvé dans les identités du lemme, dans la nécessité de l’indépendance jointe, ni dans la sélection d’une graine au niveau du succès moyen. Les contre-exemples du champ result soutiennent correctement les réserves sur les hypothèses affaiblies. La seule réserve ouverte dans le périmètre fourni est l’application bloc par bloc sous le prior conditionnel induit par l’état antérieur : les bons objets conditionnels sont identifiables, mais les extraits ne montrent pas la finitude de \(K_c\) ni le transfert des estimations exactes. Cela ne suffit pas à conclure à une lacune du résultat global.
