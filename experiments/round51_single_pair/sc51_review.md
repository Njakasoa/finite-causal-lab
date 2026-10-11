# Contre-revue SC51 — favorable

Revue par l'agent single_pair51 du texte proofs/single_pair_soft_catalogue.md,
du constructeur soft_orders.py et du contrôleur check_orders.py. Aucun de ces
fichiers n'a été modifié par ce relecteur. La revue concerne la couverture
combinatoire et les identités affines ; aucun optimum n'est certifié ici.

La différence croisée du coût réduit est xw−d(π), où0≤d≤min(zx,zw).
Comme min(zx,zw)≤zw, la borne w(x−z)>0 est valable aussi pour w>x.
Le raisonnement par dualπ fixé justifie les deux triangles malgré la marge
I+n partagée : il ne suppose pas qu'on puisse modifier librementI seul.

Les deux ordres internes sont corrects : cube0,min(1,t),max(1,t),1+t ;
lignes−ab,min(a,b)−ab,max(a,b)−ab,a+b−ab, avec la translation dure.
Les quatre facteurs pourK=Lh donnent les comparaisons strictes annoncées.
La génération par sous-ensembles minimaux couvre exactement les extensions
faibles du poset ; la reconstruction par extensions linéaires et coupures
compatibles est indépendante. Les sur-ordres non réalisables demeurent
explicitement permis. Les marges RHS sont(2,1,2α,2ρS,αS,4ρ).

Rejeu en lecture seule de la fonction check() du contrôleur :260ordres,
7800instances,222supports, dont167de rang6 et55de rang5. Le compte rendu
est sc51_read_only_check.json. Il ne s'agit pas d'un troisième contrôleur
indépendant nouvellement implémenté, mais d'une revue et d'un rejeu.

Suggestion transmise à root et acceptée : expliciter le complément général
Y↦1+t−a−b−Y, avec complément de toutes les marques. La formule w=x du
tour39 ne doit pas être réutilisée hors de son contrat. Aucun autre blocage
mathématique détecté.
