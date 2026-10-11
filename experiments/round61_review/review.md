# Contre-revue61 — rayon favorable, couverture ouverte

Lecture intégrale de `experiments/round61/ray_stationarity.md` et de son
contrôleur final. Verdict favorable pour le critère nécessaire général et
l'exclusion de TOUTES les échelles positives de la direction CT29 fixée.
La preuve ne dépend pas d'un contraste saturé. Aucun résultat universel
d'alignement n'en découle.

Le signe est correct : le transport actif minimise le carré des sommes,
donc maximise la quadratique laplacienne. Les marges par couche donnent
exactement1=s[(T−1)g−ΣD_g,j]. Dans D, la pente u est déjà incluse par le
rapport c_i/K_i ; elle ne doit pas être remise une seconde fois.
Le passage aux couplages non invariants est justifié par moyennage à
potentiel invariant fixé. Les masses nulles sont conservées.

Les16certificats root utilisent des majorants linéaires pour maximiser
les fonctions ±D sur la face tendue, avec témoins primaux non négatifs
ayant les bonnes marges. Les duals de transport inférieurs, leurs écarts
stricts hors de la face et une masse faisable tendue identifient bien
toute cette face, plutôt qu'un sous-support arbitraire.

Le contrôle autonome `check.py` importe seulement Python standard. Il
ne lit pas les16témoins d'extrema ni leurs objectifs : il reconstruit
les14colonnes, les marges et les faces via leurs duals, puis énumère tous
les sous-ensembles de colonnes indépendantes. Cela donne deux sommets en
couche1 et un seul en couche2, tous inclus, y compris les extrémités.
La reconstruction DIRECTE de L_Bv sur les deux sommets du produit donne :

| Contraste | Intervalle de A=(L_Bv)_1−(L_Bv)_0 |
|---|---|
|AL|[831/640,837/640]|
|AH|[8/15,17/30]|
|BL|[3/5,5/8]|
|BH|[81/80,89/80]|

Les coordonnées affichées sont par état, après division par les populations
totales de catégories. Leur inversion redonne les quatre intervalles root.
Mieux, le minimum JOINT de A_AL−A_AH vaut281/384>0. Les deux équations
stationnaires demanderaient sA_AL=sA_AH=1, impossibles pour s>0.
Le rapport autonome est PASS en0,03245054499711841s lors du calcul initial.

Le raccord T3 est détaillé dans `t3_obligations.md`. Les cartes TP50 sont
fermées ; une paire dure et les faces rationalisées FD ne le sont pas
pour l'alignement. L'audit des restrictions CK51 distingue113/H0 et
161/H1 des autres sur-supports. Les cartes pures cube78/79/218/219 sont
automatiquement hors des deux plans si elles sont réellement exposées
dans la branche stricte, mais leur exclusion énergétique uniforme n'est
pas démontrée ici. Ce bilan conserve la question existentielle : exhiber
un potentiel hors des plans ne suffirait pas sans exclure des optima
alignés alternatifs.

Aucun scan nouveau, appel extérieur, sous-agent, degré nouveau, priorité
historique ou formalisation compilée. Les dernières phrases historiques
de FD/ST sur l'ancienne rationalité ouverte sont lues chronologiquement :
D6 a depuis certifié le degré6, et TP50 a fermé les deux paires. Ces mises
à jour ne changent pas leurs hypothèses de branche et ne prouvent pas
l'alignement.
