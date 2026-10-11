# Modèle de comptes indépendant — collision basse50

count_model.py adapte45 à sept colonnes douces, avecκbase0 conservé comme
variation indépendante. scalar_model.py vérifie l'annulation des trois
variations suraλ et construitA,B,C,Q,J avec normalisations explicites.

Commandes exécutées : `python3 -B experiments/round50_scalar/NOM.py`, où
NOM=profile_probe,check_charts,check_st_charts,representatives,check_J_charts.
Les sorties exactes sont conservées sousNOM.json. Chaque calcul est borné540s.
L'erreur d'appel initialevent est documentée dansfailures.md.

1373profils finis ne suffisaient pas : les tentatives continuesC/T échouent,
etuncontre-exemple àleursignepur est conservé dansround50_collision.
J/T passe37cartes,164835coefficients. La vérification indépendante par
paires/Pascal est dansround50_collision ; aucune grille n'est assimilée à
une preuveuniverselle. Le modèle etles résultatsJ sont gelés comme ses
dépendances ; aucune collision àlibertéκ n'est réduite auxsixmasses p10/p01.
