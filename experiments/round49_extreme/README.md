# EX49 : support extrême twoA haut

Preuve : proofs/extreme_stationarity_obstruction.md. La réponse Claude49
est une proposition analytique ; le contrôle indépendant local reconstruit
la matrice par les comptes de catégories45, adaptés au support twoA.

Commande : `python3 -B experiments/round49_extreme/audit.py`.
Le script a un plafond Python120s (distinct de Claude sans timeout).
Vérifie22identités exactes et huit mutations pour les deux signes.
Le signe des termes relève de la preuve ; le contrôle n'est pas une
formalisation compilée de l'implication complète. EG40 est une dépendance
antérieure vérifiée, non rejouée par cette commande.
