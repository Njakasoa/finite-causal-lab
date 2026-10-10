# Revue contradictoire — capacité et régime à horizon long

10 octobre 2026. Relectures du responsable et de deux agents de la même
session ; elles ne constituent pas une expertise externe. Les preuves sont
analytiques, aucune formalisation compilée. La priorité scientifique reste
non établie.

## Résultats et dépendances contrôlées

Le coût diagonal à partitions fixées est convexe en les probabilités utiles.
La dualité entropique est prouvée par les inégalités variationnelle et de
Gibbs, puis par un point de KKT qui rend ces deux inégalités égales. Aucun
échange minimax injustifié n'est nécessaire. Le programme géométrique et
ses méthodes duales sont connus ; leur utilisation est explicitement attribuée.

La minimisation sur histogrammes reste combinatoire. L'ordre temporel peut
être oublié pour les masses diagonales, sans affirmer que les lois complètes
sont invariantes. L'infimum de fonctions linéaires en les exigences montre
que le coût est concave en ces exigences : son sous-niveau n'est pas déclaré
convexe. La normalisation donne une domination, pas nécessairement des égalités.

La formule TV générale utilise un optimum de l'initialisation avec des labels
pleins et au plus un partiel. La saturation rend possible le passage d'une
exclusion de capacité à une borne inférieure globale. Les certificats entiers
reconstruisent les partitions et tous les histogrammes ; ils ne font confiance
ni à une liste partielle ni à une sortie numérique d'optimisation.

Pour la capacité uniforme, les égalités dans AM-GM imposent des tailles de blocs
équilibrées, des émissions uniformes et un même nombre de grands blocs par
label. La condition de divisibilité est donc nécessaire. Le calendrier cyclique
la rend suffisante. La compacité interdit une égalité d'infimum non atteinte
lorsque la divisibilité échoue. Les cas K<=m et m divisant K sont séparés.

La séparation statique stricte exige K>m et un reste non nul : oublier K>m
donnerait une assertion fausse. Le corollaire n=A utilise tout le budget
initial pour K masses pleines ; il exclut ainsi un label partiel supplémentaire.
Les quatre exemples comprennent de grandes erreurs TV, présentées comme des
seuils d'impossibilité et non comme des approximations précises.

## Deux extensions asymptotiques

Le facteur 2/(e log2) vient d'un calendrier rationnel où les nombres de grands
blocs diffèrent d'au plus un. Il borne la performance de cette construction,
pas la meilleure constante universelle possible. Pour le raffinement 1+O(1/N),
les rotations choisies ont une union de blocs connexe. Cette condition est
nécessaire à l'argument de courbure du dual ; un calendrier d'égalité quelconque
peut être déconnecté. La constante O(1/N) dépend des paramètres fixés.

À n,m fixés, le coût interdit finalement m+1 labels pleins. Toute partition
utile peut être raffinée en une paire et des singletons. Une paire de deux
pleins dépense au moins log4 du budget total m log(n/m). Il ne peut donc en
subsister qu'un nombre borné. Les rendements rares de ces modèles sont
exponentiellement inférieurs au gain d'une étoile équilibrée lorsque N croît.
Cela prouve l'optimalité éventuelle de cette classe pour tous n>m fixés.

Une précision a été ajoutée lors de la revue : la diagonale rare positive rend
le budget des pleins strict. Elle impose J<=J_max **avant** l'hypothèse
N>J_max, y compris dans le cas limite J=N sans rencontre rare–plein. Ceci
évite un raisonnement circulaire dans le critère fini et exclut le cas
d'égalité qui épuiserait la préparation.

Le préfacteur est obtenu par les équations de stationnarité. Avec
b=log(n/m), les coûts logarithmiques pleins sont b+O(1/N), la masse initiale
rare est b/N+O(1/N²), et les comptes équilibrés éliminent les corrections
constantes dues aux arrondis. Le résultat concorde avec la formule exacte
connue à m=1. Il est à paramètres fixés et ne revendique pas de seuil minimal.

## Vérification et limites

Les témoins rationnels, les exclusions entropiques et les critères de sélection
de classe possèdent des vérificateurs distincts du générateur et du noyau
initial. Les tests altèrent notamment les ensembles de partitions, les
histogrammes, les poids duaux, les listes de collisions J, les intervalles de
racines, les noyaux et les empreintes des lois. Une proposition flottante est
acceptée seulement si les inégalités exactes passent.

La recherche exploratoire des probabilités reste heuristique, même quand ses
configurations discrètes ont été exhaustivement parcourues. Ses échecs et les
horizons antérieurs non certifiés sont archivés. Aucun résultat global ne
repose sur leur absence d'amélioration. Les quatre horizons certifiés sont
des instances suffisantes ; les tests ne prouvent pas qu'ils sont minimaux
ni que le même seuil fonctionne pour tous les horizons suivants.

L'audit primaire inclut Temme–Verstraete2010 : la difficulté de compatibilité
entre coupures y est explicite. Les factorisations non négatives de type
tensor-train sont une classe réellement proche, pas un vocabulaire à exclure.
Leur troncature connue ne donne pas les seuils exacts présents. Les nouveaux
résultats asymptotiques ont été développés après cette boucle bornée d'audit :
leur antériorité propre reste à approfondir. Voir `literature/round4.md`.

La prochaine priorité est une tentative active de réduction de la forme normale
et du théorème à horizon long aux résultats antérieurs les plus proches, puis
l'étude des horizons intermédiaires ou de cibles non uniformes. Le goal de
percée majeure reste actif ; ce jalon ne certifie ni priorité ni importance.
