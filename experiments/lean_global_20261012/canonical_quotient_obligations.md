# Suite précise : quotient canonique D6

Plan de formalisation déduit de main.tex, section PB. Ce document n'est pas
une preuve Lean ni un nouveau résultat mathématique. Le rejeu en cours couvre
les composants jusqu'à BalancedBlockCounts, sans cette spécialisation.

## Interface visée

Fixer k naturel et q=45k+7. Sur les seize labels, six sont bas et dix hauts.
Donner les degrés naturels D(t,i) de couche1, avec bornes 0..q+side(i), et
les charges δ(t,i)=D(t,i)−a(side(i)), où

    a(low)=10k+4/9,   a(high)=3k+2/15.

Exiger les sommes de charges nulles par mode et la somme haute globale nulle.
Pour tout couplage limite admissible B et toute borne réelle R de son dual
centré, construire un certificat canonique au même seuil R. En déduire
E_*≤R par le théorème canonique déjà compilé. Aucun chemin ProfileMoves ne
doit être supposé et aucune borne de recherche ne doit remplacer ce contrat.

## Chaîne à construire

1. Encoder les catégories initiales par (side,degree), avec degree dans
   Fin(q+2), et agréger. La rationalité/non-négativité des populations vient
   des cardinalités. Le théorème centré/non restreint donne le certificat
   universel requis par balanced_clone_certificate.
2. Les effectifs bas/hauts sont6/10 par mode. La somme totale des degrés de
   couche1 vaut90k+4 par mode. Les degrés hauts H_t sont naturels, leur somme
   vaut90k+4. Ce sont des conséquences des contraintes de charge explicites.
3. Appliquer balanced_clone_certificate, avec w(c)=degree(c) sur les hauts
   et0 sur les bas, bornes L=0 et U=q+side. Récupérer les moments H'_t à
   partir de population_moves_moments et la chaîne construite. Toutes les
   autres contraintes linéaires communes et globales sont conservées.
4. Déduire de l'équilibre et de la somme que chaque H'_t vaut30k+1 ou30k+2,
   avec exactement un mode du second type. Le lemme balanced_marks existant
   peut servir après la soustraction entière de30k ; ne pas supposer que les
   différences naturelles sont positives sans preuve.
5. Les blocs clonés ont6s labels bas et10s hauts. Leurs sommes de degrés sont
   respectivement s(90k+4−H'_t) et sH'_t, par les moments de blocs préservés.
   Les moyennes sont strictement entre10k et10k+1 sur les bas, entre3k et3k+1
   sur les hauts. balanced_two_levels impose exactement ces niveaux.
6. Poser j_t=H'_t−30k, donc j_t∈{1,2} et somme j_t=4. Le nombre de hauts
   marqués vaut sj_t et celui de bas marqués s(4−j_t), par
   replicated_mark_count. Les non marqués sont leurs compléments dans10s/6s.
7. Réencoder les labels clonés dans Fin4 : bas non marqué, bas marqué,
   haut non marqué, haut marqué. Leurs charges sont exactement
   (−4/9,5/9,−2/15,13/15). Les marges et le support ne dépendent que du côté.
   Agréger donne un certificat pour les populations

       s*(2+j_t, 4−j_t, 10−j_t, j_t).

8. certificate_smul_iff ramène ce certificat à la population non clonée et
   au seuil R. Échanger les modes, si nécessaire, place le seul j_t=2 au
   troisième mode. Identifier alors les populations canoniques D6.
9. Appliquer d6_population_lower_bound et la borne universelle du certificat.
   La conclusion compare tous les profils satisfaisant les contraintes
   initiales. Pour couvrir toutes les valeurs étendues, distinguer une
   énergie infinie du cas possédant une borne réelle ; aucune finitude
   générale des concurrents ne doit être supposée.

## Obligations qui ne disparaissent pas

- Raccorder ces contraintes de profils à tout témoin entier central du
  manuscrit, avec toutes les marges de chaque couche.
- Formaliser CP général et sa construction pour les profils admissibles.
- Définir les véritables minima tensoriels, puis leurs estimations,
  extractions et suites de récupération pour la limite complète.
- Raccorder le contrat causal et les conséquences arithmétiques, puis
  traiter les autres résultats historiques inclus dans le rattrapage.

La formalisation des deux équilibrages ne clôt donc ni PB global ni
l'objectif applicatif intégral. Aucun commit ou publication n'est autorisé
par ce seul plan.
