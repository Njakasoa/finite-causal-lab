# Revue locale — séparation uniforme et centralité dérivée

Cette revue est celle de l’auteur de la formalisation. Elle ne constitue pas
une contre-revue indépendante. Le rejeu intégral `validation_012` est réussi : 142 modules, 852 déclarations
auditées, dont 62 nouveaux théorèmes, sans avertissement ni nouvel axiome.

## Hypothèses et quantificateurs

`near_integer_central_groups` quantifie d’abord sur K réel non négatif,
puis fournit un entier Q≥40 commun à tous q≥Q et tous les tenseurs entiers
A de masse 16q+10 tels que ν(A)−λ_q≤K/q³. Le seuil ne dépend pas d’un
minimiseur choisi. La norme porte sur trois profils ℓ3 indépendants.
Les groupes σ sont une conclusion existentielle : leurs composantes valent
zéro ou un, leurs comptes par mode valent six et dix. Le support central
est relatif à ces groupes construits. Les marges individuelles ne sont pas
supposées q/q+1, et cette conclusion n’est pas encore démontrée.

`integer_minimizer_central_groups` réutilise le véritable majorant uniforme
C0/q³ et fournit un seuil commun ≥7200 pour tous les minimiseurs entiers.
Il ne suppose pas une suite sélectionnée ni une convergence de cellules.

## Chaîne compilée et points de vigilance

1. La normalisation est indépendante dans chacun des trois modes.
   Le cas d’une somme de cubes nulle est traité séparément : toutes les
   coordonnées correspondantes, puis l’évaluation, sont nulles.
   L’inégalité évaluation³≤norme³×produit des masses cubiques couvre donc
   toutes les faces du domaine non négatif.
2. L’estimation scalaire antérieure donne q(t_q−1)≥45/256 dès q≥40.
   Avec le normalisateur ≥1/4, l’écart entre niveaux vaut au moins
   45/(1024q). Aucun passage à la limite non démontré n’est utilisé.
3. La finitude des mots fournit un même plancher η>0 pour leurs coefficients
   matriciels positifs. Une ligne mélangeant les deux niveaux perd au moins
   c(η)/q² de masse cubique, où c(η)=(3/8)η²(45/1024)²>0.
   Le test scalaire transporté, la normalisation et les bornes effectives
   de λ_q contredisent cette perte lorsque K≤q et 19K<c(η)q².
   Un entier Q satisfaisant simultanément ces conditions est construit.
4. L’adjoint agit sur les profils dans l’ordre inverse des lissages.
   L’action sur les marges est E=PᵀD. Seules les matrices des pas individuels
   sont déclarées symétriques ; leur produit ne l’est pas supposé.
5. Les lignes de P sans mélange déterminent les groupes initiaux.
   Les sommes des lignes et colonnes transmettent le profil à deux niveaux,
   les comptes six/dix et le moment pondéré des degrés. On obtient les
   sommes exactes 6q et 10(q+1) dans les groupes du tenseur original.
   Ces sommes ne signifient pas que chaque degré est q ou q+1.
6. Le défaut de corde t^j−[(2−j)t+(j−1)t²] est nul aux couches un et deux.
   Pour j=0 ou 3 et t≥1, il est au moins (t−1)². La masse et le moment
   total en labels hauts calculent exactement la somme de la corde.
   Une seule cellule extérieure de masse ≥1 impose donc
   ν(A)−λ_q≥(45/1024)²/(4q²).
7. L’intégralité intervient explicitement pour transformer une cellule
   non nulle en une cellule de masse au moins un. La contradiction avec
   K/q³ est uniforme dès K<[(45/1024)²/4]q.

## Limites maintenues

L’alignement des groupes sur les labels canoniques, l’équilibre individuel,
la bornitude des profils de première couche, Taylor, l’extraction et la
récupération restent ouverts. La limite tensorielle complète et son raccord
causal ne sont pas annoncés. Le manuscrit et le PDF ne changent pas.
Aucune nouvelle affirmation scientifique, priorité historique ou publication
n’est revendiquée. Les tentatives échouées et leurs empreintes sont conservées.

La validation finale doit enregistrer tous les modules recompilés, l’audit
d’axiomes, les entrées antérieures préservées et les durées des deux lots.

Validation finale : `validation_012/verification.json`, SHA-256 f187754b04a0713d185bda03cea3da4b521bdcd04e111c6deba4df6bb5d1789d.
Les deux lots comportent 50 et 92 modules, en 402.7157293929995 s et 280.61516195200056 s.
Les 205 entrées figées, les 186 entrées du précédent jalon et les 4976 fichiers historiques protégés sont conservés.
