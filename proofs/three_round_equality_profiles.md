# Trois tours : tous les profils réalisant l’égalité de norme

Boucle26. Proposition S3 de ClaudeOpus5.5High, relue et précisée par root.
Contrat, quantificateurs et mémoires exactement ceux d’IG et EF : m,r fixés,
T=3, q dans une classe CP, h>0, marges séparées des deux couches. Aucun
optimum général à q fini ni nouveauté historique revendiqués.

Supposer fL=fH=f∈(0,1), 3f entier. Par complémentation des sommets marqués,
normaliser les charges à celles de f=1/3 : remplacer y_t par r−y_t lorsque
f=2/3. Cette opération nie delta et conserve les cellules de charge nulle.
Poser mu=m/3 entier, l=m−r. Nécessairement k=1, donc r/2<mu<r.
Un profil minimal admissible possède y_t hauts marqués, mu−y_t bas marqués,
avec somme_t y_t=r. Poser alpha_t=y_t/r et beta_t=(mu−y_t)/l ; chacune
de ces deux suites est non négative, de somme1.

**Critère S3.** Ce profil atteint l’égalité scalaire si et seulement si
pour chaque t=1,2,3,

    r(r−mu)/(r+3mu) ≤ y_t ≤ r(4mu−r)/(6mu−r).        (S3.1)

Il s’agit d’un critère sur un profil déjà admissible, pas d’une suppression
des contraintes de catégories ou du total haut.

Preuve. Dans la couche1, noter s l’unique mode haut et n l’unique mode
marqué. La matrice de leur loi a sommes de lignes1/3, diagonale alpha_t/3,
et sommes de colonnes hors diagonale2beta_t/3. Il faut donc un transport
à diagonale interdite de marges (1−alpha_t)/3 et2beta_t/3, de masse2/3.
Pour trois lignes, toute paire de lignes a accès à toutes les colonnes.
Les seules coupes non automatiques du critère de flot sont les singletons,
soit 2beta_t−alpha_t≤1. Cela est nécessaire et suffisant, y compris avec
des marges nulles, et admet une solution rationnelle.

Dans la couche2, noter s l’unique mode bas. La même preuve échange alpha
et beta et impose 2alpha_t−beta_t≤1. Les deux conditions se résolvent
exactement en S3.1. Le relèvement uniforme dans chaque catégorie donne les
marges de chaque sommet. Une catégorie vide porte une probabilité nulle.
SE puis CP/IG donnent l’égalité pour ce profil et la récupération éventuelle.

Cela donne une seconde preuve de la suffisance globale à T=3 : Lo<r/5,
Up>r/2 parce que r/2<mu<r. Ici r≥3. Pour r=3, le profil équilibré vaut1 ;
pour r≥4, floor(r/3)≥r/5 (vérifier r=4,5, puis r≥6) et ceil(r/3)≤r/2.
Tout arrondi équilibré de r/3 satisfait donc S3.1 et le total r.

Exemple m9,r4,mu3 : intervalle[4/13,16/7]. Les profils normalisés
(2,1,1), (3,1,0), (2,2,0) correspondent, pour f=2/3, à (2,3,3),
(1,3,4), (2,2,4). Seul le premier satisfait S3.1, en accord avec le primal
et les deux Farkas indépendants du lot round26_equal. Le certificat
`experiments/round26/claude_profile_check.json` recompte ces conditions.

Le critère de transport est classique, attribué à Gale dans l’audit primaire.
La preuve générale EF dépasse T=3 et ne dépend pas de cette seconde voie.
