# Suite après le raccord causal D6

13 octobre 2026. Cette feuille conserve le périmètre intégral du laboratoire. Les preuves du transport contrôlé, de l’atteinte du minimax original et des limites opérationnelles ont passé le rejeu022 complet :233modules,1252déclarations auditées dont38nouvelles. Aucune clôture du laboratoire n’est déduite de ce jalon.

## Prochaine obligation : vraies dérivées et hessienne

Le relevé `hessian_formalization_requirements_20261013.md` reste la référence de portée. Il faut travailler dans les coordonnées probabilistes p_ri, sur l’ouvert où toutes les coordonnées sont strictement positives, avec trois normalisations Σ_i p_ri=1 lorsque le domaine admissible est utilisé. Le raccord p=x³ relie le fonctionnel à la norme déjà définie. Les dérivées ne sont pas revendiquées aux coordonnées nulles ; la courbure globale au bord reste démontrée par AM–GM.

Ordre de construction prévu :

1. Définir le monôme positif h=(p_0p_1p_2)^(1/3), prouver les identités de puissances et calculer ses vraies dérivées premières avec leurs hypothèses de positivité.
2. Calculer la vraie dérivée seconde de Fréchet, identifier ses coefficients diagonaux et croisés, puis démontrer la formule bilinéaire −h/9 fois la somme des trois produits de différences z_u/p_u−z_v/p_v et w_u/p_u−w_v/p_v.
3. Dériver les coefficients troisièmes10/27, −2/27 et1/27. Établir une borne uniforme sur un compact intérieur p_v≥a>0, p_v≤1. Les hypothèses A≥0 et ΣA=16q+10 doivent contrôler la somme des bornes.
4. Étendre par somme finie au vrai fonctionnel tensoriel ; identifier les coordonnées absentes et les zéros entre deux coordonnées distinctes d’un même mode.
5. Relier la hessienne au Laplacien compilé et prouver q⁻¹D²G_(A_q)(p*_q)[z,w]→−(16/9)bilinear(B,z,w), sous convergence cellulaire des couches divisées par q et convergence strictement positive des références vers1/16. Aucune positivité de toutes les cellules limites de B n’est nécessaire pour ce calcul.
6. Énoncer séparément tout Taylor : points et segments contenus dans le compact intérieur, norme des directions, contrôle du reste et contraintes des trois modes. Ne pas remplacer cette obligation par la voie polynomiale exacte déjà compilée.

Chaque dépendance nouvelle doit compiler proprement avant usage. Aucun tableau défini par les coefficients attendus ne suffit à établir qu’il s’agit de la vraie hessienne. Les échecs et paramètres seront archivés ; un nouveau rejeu et une mise à jour du registre suivront un jalon cohérent.

## Conséquences arithmétiques et rigidité

Comparer précisément les énoncés historiques sur champs, irrationalité, minimalité, rigidité des profils et Presburger aux objets Lean effectifs. Le degré six de la limite D6 est déjà compilé ; les conséquences supplémentaires doivent posséder leurs propres signatures et preuves. Maintenir séparées existence classique, récupération rationnelle/entière et extraction algorithmique d’un optimiseur.

## Rattrapage exhaustif des262affirmations

Les inventaires historiques préservent les textes et les empreintes mais ne constituent pas leur formalisation. Réexaminer chaque affirmation et ses quantificateurs ; rattacher un théorème compilé, une spécialisation explicitement partielle, une obligation ouverte ou un contre-exemple compilé. Les assertions réfutées doivent conserver leur statut et recevoir la preuve de la réfutation, pas une preuve fictive de leur énoncé initial.

Pour les références031,037 et075, le raccord actuel ferme seulement D6 : trois tours, seize états, exigences unitaires. Restent notamment T et m généraux, poids arbitraires, variantes IG, la conversion de l’ancienne normalisation globale vers les trois normalisations indépendantes et les contre-exemples de quantificateurs. La graine privée indépendante du testeur n’est pas la graine externe partagée avec un simulateur.

## Règles de poursuite

Préserver les341entrées021 et toutes les nouvelles entrées022 après acceptation, les4976fichiers historiques protégés, le manuscrit/PDF et HEAD. Rester en local ; pas de commit ou publication dans ce jalon. Les nouvelles recherches doivent être accompagnées de Lean et compiler avant tout futur commit autorisé. La nouveauté reste non établie sans audit précis des textes primaires proches ; aucune nouvelle lecture primaire externe n’est revendiquée ici. L’objectif intégral reste actif tant que ces obligations subsistent.


Rejeu de référence accepté : `validation_022/verification.json`, SHA256 `497125fa482537e14134260931ba69355934e3cdf0784693440940e5e81ba4e7`. Les356entrées gelées de ce jalon devront désormais être conservées. La préparation locale des dérivées est consignée dans `hessian_local_api_plan_20261013.md` ; ses nouvelles preuves restent à construire.
