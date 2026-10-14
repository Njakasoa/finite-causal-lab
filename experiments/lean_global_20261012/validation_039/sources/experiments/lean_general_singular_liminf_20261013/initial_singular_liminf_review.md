# Revue initiale — limite de test et liminf singulier

Date : 13 octobre 2026. Portée : baseline G035, contrat mathématique abstrait conservé, interfaces visibles du module commun `GeneralTensorAmplitudeTestData` et instantanés de développement disponibles. Cette revue ne lance aucune compilation ni vérification globale. Elle ne modifie pas les sources, le registre, `STATE.md`, le goal ou G035.

## Baseline et provenance

Le baseline désigne bien G035 : 695 entrées, 381 modules et 2456 déclarations auditées; il conserve 20 artefacts manuscrits 0.2–0.11. L’empreinte G035 est `195e01e3496238ae0bbd49a0d063b33f2016d6f260f7da3f711976c1cf78b69c`. Les empreintes du certificat antérieur et de `registry_before.json` concordent avec le baseline; les 20 artefacts manuscrits ont été retrouvés avec leurs empreintes attendues. Le goal reste actif et incomplet. Ces vérifications de lecture ne constituent pas un nouveau gel de validation.

Le module commun [GeneralTensorAmplitudeTestData.lean](../../formal/degree_six/DegreeSix/GeneralTensorAmplitudeTestData.lean) a l’empreinte `4f91939d4ea872e71b0299f1379711903ba28ab92e009627ca042a223bf9d002`. Son essai archivé a rendu le code 0, journal vide et `source_unchanged_during_compilation=true`. Il fixe des interfaces utiles : tests d’amplitude, centrage pondéré, résidu marginal, masses et racines par mode, normalisation et énergie de graphe.

Le lanceur [compile.py](compile.py) archive une copie source, son journal, son code de retour et les empreintes; son délai de 540 s respecte la limite locale de dix minutes. Il annonce explicitement que l’appelant doit tenir le verrou partagé. Il faut donc conserver cette discipline d’appel et n’accepter un module que sur son propre instantané final, avec empreinte alignée et code 0.

## Contrat abstrait à préserver

Pour (m,T\ge2), une suite (q_n\to\infty), des tenseurs (A_n\ge0), des références strictement positives (y_n) dans le domaine unitaire, et (lambda_n=F_{A_n}(y_n)), l’entrée abstraite conservée de la consultation est :

\[
A_n/q_n\to B\ge0,\quad y_n(t,i)\to m^{-1/T},\quad
\lambda_n/q_n\to1,
\]

les marges à un indice de (B) valent 1, et pour

\[
W_n(e)=A_n(e)\prod_t y_n(t,e_t),\qquad
R_n(t,i)=\sum_{e:e_t=i}W_n(e)-\lambda_n y_n(t,i)^T,
\]

on a (q_nR_n(t,i)\to-c\delta_{t,i}/m), où (c>0) et chaque mode de \(\delta\) est centré. Le résultat visé est, pour tout test fixe (u) centré par mode, un test réellement admissible (x_n) tel que

\[
q_n^3(F_{A_n}(x_n)-\lambda_n)\to
-c\,\delta\!\cdot u/m-Q_B(u)/(2m),\qquad
Q_B(u)=\sum_e B_e\sum_{s<t}(u(s,e_s)-u(t,e_t))^2.
\]

Aucune positivité stricte ou connexité de (B) ne fait partie des prémisses; des cellules nulles sont admises. Il ne faut pas transformer ce théorème en convergence de l’écart complet lorsque le supremum est fini. En revanche, si le supremum étendu (S=\sup_u[-c\delta\cdot u/m-Q_B(u)/(2m)]) vaut (+\infty), le choix d’un test fixe dépassant chaque seuil (M+1) montre que (q_n^3(\nu(A_n)-\lambda_n)\to+\infty). La caractérisation supplémentaire du noyau de la réponse Claude a un cas rédactionnel manquant (K^\perp=\{0\}); elle n’est pas nécessaire au théorème central et doit rester séparée.

## Audit des interfaces et des identités

Dans le module de données, `amplitudeCenterGeneral` soustrait exactement la moyenne pondérée par (y^T); `amplitude_center_exact` en prouve l’annulation. Ainsi, si (u) est centré non pondéré et (y_n^T\to1/m), le déplacement centré (w_n=u-\sum_j y_n^T u_j) tend vers (u), tout en satisfaisant l’orthogonalité pondérée exacte à chaque indice. Le test brut est (y_n(1+q_n^{-2}w_n)). La positivité de (y_n) et (1+q_n^{-2}w_n>0) pour (n) assez grand suffit; aucun plancher uniforme sur les coordonnées limites de (B) n’est requis.

Les identités compilées `amplitude_mode_mass_eq_raw`, `normalized_amplitude_general_value` et `amplitude_margin_linear_test` ont la bonne orientation : la masse de chaque mode est celle du test brut à la puissance (T), l’évaluation du test normalisé se factorise par le produit inverse des racines, et la dérivée linéaire se réécrit par les marges pondérées. Ces identités algébriques seules ne prouvent pas que les racines sont positives ou que le test normalisé appartient au domaine; les hypothèses de positivité de la masse par mode et de racine réelle doivent rester explicites dans le lemme de normalisation.

La définition `amplitudeGraphGeneral` est cohérente avec le coefficient demandé : elle vaut la somme sur (e) de (B_e\sum_{s<t}(u_{s,e_s}-u_{t,e_t})^2). Sous les marges unitaires de (B), l’identité à formaliser est

\[
\operatorname{Graph}_B(u)
=(T-1)\sum_{t,i}u(t,i)^2-2\operatorname{Pair}_B(u).
\]

Elle transforme le terme des paires du produit brut, combiné à la contribution de normalisation, exactement en (-Q_B(u)/(2m)). Pour les supports singuliers, la non-négativité de cette forme vient de (B_e\ge0) et des carrés; aucune étape ne doit diviser par une cellule ou supposer que son support est connexe.

Le produit fini est le point qui doit rendre la preuve autonome, et non faire appel à un lemme de Taylor déjà supposé. L’identité exacte ordre 0–2 et la récurrence du reste sont une bonne interface. Il reste à fournir une borne publique explicite du reste cubique, par exemple (C_T\eta^3) lorsque (\max_t|v_t|\le\eta\le1), puis à l’appliquer avec (\eta=O(q_n^{-2})). Le cas (T=2) doit réduire le reste d’ordre au moins 3 à zéro.

Pour le normaliseur, la simple limite (N_n\to1) est insuffisante. Il faut la limite de gain à l’échelle correcte : si \(\sigma_n(t)=\sum_i y_n(t,i)^T w_n(t,i)^2\), l’annulation linéaire exacte donne

\[
q_n^4\!\left(\prod_tN_n(t)^{-1}-1\right)
\to-\frac{T-1}{2}\sum_{t,i}\beta(t,i)u(t,i)^2,
\quad\beta(t,i)=1/m.
\]

Multipliée par (q_n^3\lambda_n\), cette limite fournit (-(T-1)\sum u^2/(2m)). Le radical doit être traité sans oracle différentiel, par l’identité géométrique exacte

\[
(N-1)\sum_{j<T}N^j=N^T-1,
\]

avec (N\to1); le produit fini des gains doit ensuite être borné explicitement. La borne scalaire cubique existante est une identité/récurrence sur une puissance entière et peut servir de brique exacte, à condition que l’énoncé ne présente pas sa borne comme un développement supposé.

## Statut des instantanés de développement

Le produit actif `GeneralTensorFiniteProductExpansion.lean` a l’empreinte `73e9df97e7575c2a654fbb600b309c4170944e6eac1d8025c0b49b98513982d2`; il contient l’identité exacte, la récurrence du reste et des bornes sur les termes linéaire et quadratique. L’ancien essai rc0 (`8e75fb3acc466f39bc091381963c9ecda8cb97076ec62b678c9ac7d94b00a21b`) ne contenait que l’identité exacte. L’essai plus récent archivé (`49912ed30e1564b7946e433c80b3cff0d54a2a0ee500b87b6a36f50962b96531`) a échoué sur une syntaxe de valeur absolue; la source active diffère et n’a pas encore de nouvel enregistrement aligné. Aucune borne publique du reste complet ni limite du test brut n’est présente dans cette source active.

La normalisation active `GeneralTensorAmplitudeNormalization.lean` a l’empreinte `5c72306fc28ccf5bcc4b874d725e58774fbcffbeacda5b713f8524ba8ee7d849`; elle contient maintenant des limites de masse, racine, produit normaliseur et l’appartenance éventuelle du test au domaine unitaire. Son essai archivé antérieur (`e147a73b47c539a89c8011f03f00b22a33934db430fecc3075f81838eed49654`) a échoué sur l’usage de l’unicité des limites, l’instance `NeBot` et l’inversion de la limite de racine. La source active a été corrigée depuis cet essai, mais n’a pas encore de nouvel enregistrement aligné. Le gain d’ordre quatre \(q^4(N-1)\), indispensable au terme principal après multiplication par \(q^3\lambda\), reste à ajouter. Je ne lance aucun de ces essais.

## Raccord à vérifier avant toute portée appliquée

La consultation abstraite ne fournit aucun lemme sur le laboratoire. Le raccord aux véritables tenseurs GH devra prouver depuis les signatures réelles que (A_q/q\to B), que les marges de (B) valent 1, que la référence choisie est strictement positive et tend vers l’uniforme, que sa valeur normalisée satisfait \(\lambda_q/q\to1\), et surtout que (qR_q\to-c\delta/m) découle des identités exactes des marges/degrés GH. Une convergence (y_q\to m^{-1/T}) ou la seule limite racine (q(z_q-1)\to g/V) ne donne pas à elle seule cette limite de résidu à l’ordre (q^{-1}).

Il faut également fixer la référence soustraite : le théorème abstrait utilise précisément \(\lambda_q=F_{A_q}(y_q)\). Pour conclure sur un écart de la forme (\nu(A_q)-\lambda_q^{\mathrm{GH}}\), le raccord doit établir l’égalité des bases ou contrôler leur différence à l’échelle (o(q^{-3})), ou bien inclure explicitement son terme dans la limite. Cette vérification est essentielle pour éviter de remplacer silencieusement la valeur de test par le minimum relaxé.

Le résultat abstrait fournit une minoration de cluster étendue, pas un limsup, une atteinte de l’infimum/supremum, une énergie minimale par classe, une régularisation rationnelle, des graines ou un pont causal. FCL-073/075 restent ouverts; la consultation Claude et sa contre-revue antérieure restent analytiques, non compilées et hors dépendances de preuve.
