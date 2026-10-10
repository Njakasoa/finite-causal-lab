# Essais et limites conservés

La construction visait un point-selle dur1000/P10 avec triangle doux M2,
u=z,w=x. L’unique cible locale motivée, m40T3r25q19, a un numérateur
critique strictement positif sur [0,1]. Elle est donc abandonnée sur
cette branche avant toute résolution de masses ou calcul d’énergie.
Ce constat n’exclut aucun autre support de la même classe.

Le constructeur a utilisé une interpolation Laurent à trois valeurs
formelles de n, avec un quatrième contrôle exact. Certaines populations
formelles ne sont pas entières : ces valeurs ne sont PAS des expériences
IG. Le checker corrige cette limite méthodologique en développant
l’identité dans l’anneau symbolique pour tout n ; aucun argument de
grille n’est utilisé dans la preuve.

Le cas s=−1,n=4 ne satisfait pas la faisabilité du triangle doux. La
positivité algébrique s’y applique quand même ; ce cas déjà traité dans
ID n’est pas présenté comme une classe nouvellement fermée. La famille
s=−1 réellement compatible avec ce triangle commence à n=7.

Les premières exécutions archivées des constructeurs et du checker ont
réussi. Aucun échec de harnais, sortie flottante ni essai de solveur
n’est à conserver dans ce lot. La commande interactive initiale du
calcul cible n’avait pas été enregistrée comme script distinct ; ses
paramètres et son résultat sont maintenant conservés et reproduits
par `verify_failed_target` du checker indépendant.

L’extension de la positivité à toutes les marges canoniques PB n’a pas
été prouvée. Le critère universel CH.2–3 reste utilisable pour cette
branche sans transformer cette limite en impossibilité générale.
