# Prochaine étape après la réduction des testeurs indépendants

Objectif intégral toujours actif. Ce jalon clôt l’égalité des erreurs maximales comportementales, déterministes et à graine privée indépendante pour toute machine D6. Il ne clôt pas la réduction spectrale opérationnelle.

La préparation détaillée de la prochaine construction est dans [causal_normal_form_design_20261013.md](causal_normal_form_design_20261013.md). Elle distingue la domination aux actions nulles, la réalisation des calendriers et une piste de régularisation pour les supports singuliers ; aucune de ces étapes n’y est présentée comme déjà compilée.

1. Construire la forme normale causale depuis le contrat déjà compilé : purification de l’encodeur pour une garantie uniforme, redirection des erreurs et calendriers de réponses sans lecture répétée du label. Garder une seule machine commune, trois noyaux, seize états persistants et l’horloge externe. Prouver les deux sens de correspondance avec les partitions/calendriers ; ne pas supposer leur optimalité.
2. Formaliser la formule du succès optimal ν(A)⁻³ depuis les lois probabilistes : dualité des profils, construction des noyaux, composantes disjointes, coordonnées et cellules nulles. Expliciter toute non-annulation requise et couvrir les supports dégénérés. Les résultats tensoriels actuels ne suffisent pas à cette étape.
3. Construire le transport causal des actions modulaires et prouver ε_q=1−M_q⁻³ pour le minimax déjà défini. Ensuite seulement interpréter les limites tensorielles inverses cubiques en termes d’erreur ou de succès causal.
4. Achever séparément les dérivées/hessienne explicites dans les coordonnées cubiques positives, selon `hessian_formalization_requirements_20261013.md`. La voie polynomiale exacte déjà compilée reste une preuve de limite indépendante de cette correspondance différentielle.
5. Continuer le registre exhaustif des 262 affirmations : géométrie/arithmétique restantes, résultats IG généraux, hypothèses de graines communes, et contre-exemples des conjectures réfutées. `historical_selector_resolution_20261013.json` vérifie les références, pas le contenu mathématique des preuves.

Avant tout commit de recherche : compilation propre, audit des axiomes, conservation des sources et échecs, mise à jour du registre et de STATE.md. Aucun commit ni publication n’est effectué ici ; antériorité toujours non établie sans audit des sources primaires proches. Toutes les obligations non encore compilées restent ouvertes.
