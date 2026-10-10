# Revue contradictoire consolidée — boucle quatorze

10 octobre 2026, base de recherche `0c8f22c`. Revue interne par le sous-agent
counterexamples, distincte des rédactions FB, BF, FL, FG et du constructeur
des modèles. Aucun défaut mathématique ou faux positif de vérification n'a
été identifié dans les passages examinés. Ce constat ne constitue ni une
formalisation compilée, ni une preuve de priorité bibliographique.

Ce rapport est rédigé pendant l'intégration. Il ne donne aucun résultat
anticipé de la validation globale : celle-ci doit être établie séparément
par son journal. Les succès de tests mentionnés ci-dessous sont uniquement
les commandes locales effectivement exécutées dans cette sous-tâche.

## 1. Contrat et séparation des niveaux de validation

La source préparée en i répond i+u modulo n durant quatre tours ; l'action
précède l'observation. Un même encodeur E lit i initialement et transmet
un des deux états persistants. Un même transducteur Q sert toutes les
préparations et toutes les politiques adaptatives. Le temps est externe,
les tirages privés sont frais et aucun registre de label, historique ou
aléa partagé persistant n'est fourni gratuitement.

La forme normale ramène tous ces noyaux à des calendriers de partitions,
puis à des tenseurs entiers 2×2×2×2 de masse n. Le succès robuste du
calendrier est la puissance inverse quatrième de sa norme multilinéaire
l4. Le rayon utilisé n'est pas un rayon Z euclidien ni le rayon matriciel
du graphe auxiliaire des paires.

Les preuves analytiques ci-dessous traitent tous les concurrents. Les
énumérations n9/n11 et les 19 modèles sont des validations supplémentaires
finies. Le solveur flottant sert uniquement à proposer des candidats et
des poids ; les exclusions et modèles sont ensuite vérifiés en fractions
exactes. Aucune loi complète de transcript ni aucun arbre de politiques
adaptatives n'est énuméré dans les nouveaux certificats de modèles. Leur
garantie uniforme utilise la réduction analytique et le contrat commun E,Q.

## 2. FB : exclusion de toutes les marges déséquilibrées

Fichier relu : [binary_four_round_balance.md](../proofs/binary_four_round_balance.md).

La borne de Collatz est justifiée directement par AM–GM sur les quatre
coordonnées de chaque cellule ; la somme des quatrièmes puissances sur
les quatre parts vaut4. Les quatre rapports du candidat ont été contrôlés,
ainsi que la domination par les deux expressions L,H retenues.

Les deux identités FB.4 ont été recalculées par arithmétique polynomiale
entière. Après développement en q puis substitution q=t+2, les coefficients
sont exactement

    469,3020,2400,512 ;       433,332,64.

Leur positivité établit le majorant strict pour tous q>=2, sans devoir
supposer l'optimalité du candidat. Deux tests autonomes refont ces
développements dans `tests/test_binary_four_round_certificates.py`.

La borne provenant d'une marge utilise correctement le facteur2^(-3/4)
de la dualité l4/l(4/3). Pour p=4/3, le produit des quatre coefficients
de dérivation vaut40/81 ; divisé par24, il donne5/243 dans FB.6. Le
terme du comparateur vaut1/162. Leur différence positive établit une
séparation stricte pour x>0, et la continuité couvre x=1. Le petit cas
q=1 utilise seulement un témoin de succès au moins1/8 ; la comparaison
des normes se réduit bien à8<9. L'équilibre global n'est donc pas une
hypothèse importée de la recherche numérique.

## 3. BF, FL et FG : classification analytique complète

Fichiers relus : [construction BF](../proofs/binary_four_round_construction.md),
[couches FL](../proofs/binary_four_round_independent_notes.md) et
[assemblage FG](../proofs/binary_four_round_global.md).

Dans BF, les deux possibilités de la couche3 sont exhaustives, puisque sa
masse est2. Les paramétrisations des multigraphes de paires ont été
contrôlées. L'involution simultanée des deux paires de modes suffit, par
concavité dans les probabilités, à obtenir le quotient à deux arguments.
Le quotient dépend des arêtes croisées par leur somme, et l'ajout du
paramètre w a bien pour différence w(r-s)^2 au numérateur.

L'équation BF.4 résulte de la substitution x=N(y)/y^4 dans les égalités
de produits, après annulation du facteur strictement positif h+2y.
Le membre gauche est strictement décroissant sur la branche admissible,
le membre droit strictement croissant ; leurs signes aux extrémités
donnent existence et unicité. Le cas h=0 a été contrôlé séparément :
R_1 y est une expression auxiliaire, sans label croisé. Il donne bien
le succès (9-sqrt(17))/32.

Les substitutions r=xy,s=y donnent les deux stationnarités BF.13.
L'hypothèse r=s conduirait à (r-1)(r^4+1)=0 malgré r>1. Pour les
triples égaux, la différence de dérivées BF.15 est exactement2s(1-s)
divisée par le dénominateur commun ; les dérivées du dénominateur se
compensent. Elle exclut l'égalité résiduelle. Le compte des orbites tient
compte de l'orientation canonique des marges distinctes : les échanges
d'états n'identifient aucun partage supplémentaire de u,v.

FL est explicitement conditionnel aux marges équilibrées et commence
à q=4. Le défaut AM–GM1/160, la somme des six paires et la matrice de
la forme quadratique ont été vérifiés. Ses valeurs propres sont au
moins96 sur les constantes et64 sur leur orthogonal. Le gradient FL.5
a le bon signe et le bon facteur1/4. La comparaison stricte reste

    écart du candidat < (10201/25600)(z-1)^2
                       < (2/5)(z-1)^2
                       < coût d'une cellule extérieure.

Le candidat auxiliaire n'est pas supposé minimiser dans les couches.
L'estimation porte sur tout le cube de probabilités, bord compris.

FG traite indépendamment q=1,2,3. Les produits ont été recalculés
directement depuis les poids X,C,Y et les quatre masses de blocs.
Toutes les fractions du tableau sont retrouvées. Les huit produits
croisés sont exactement

    q1 : 77,8 ;
    q2 : 3680575,32551900,13938500 ;
    q3 : 4572500,2876194000,50694571600.

Les trois comparaisons avec la borne extérieure donnent exactement

    1141068068380 ;
    109748683535120000 ;
    1049874622473669820896.

Le défaut minimal de la droite entre les couches2/3 vaut z(z-1)^2
pour tout z>1. Une cellule extérieure entière en apporte au moins une
unité ; cela justifie FG.4 pour tous les petits concurrents, sans
énumération. FB, puis FL et ces trois témoins, puis BF imposent ainsi
la famille globale à tout minimiseur. La preuve classe les calendriers,
pas tous les noyaux réalisateurs, et ne déduit pas un résultat universel
d'une grille ou d'un nombre fini de cas.

## 4. Recherche contradictoire n9/n11 et certification exacte

La découverte a annoncé les domaines avant optimisation et utilisé une
décomposition en deux moitiés de huit cellules, puis un quotient par S4.
Le vérificateur n'importe pas cet énumérateur. Il retrouve le cardinal
équilibré par un programme de coefficients générateurs, puis contrôle
la disjonction et la couverture des orbites fournies.

| n | Tenseurs bruts couverts | Tenseurs équilibrés | Types S4 | Exclusions | Optima |
|---|---:|---:|---:|---:|---:|
| 9 | 1 307 504 | 2 452 | 201 | 199 | 2 |
| 11 | 7 726 160 | 8 739 | 598 | 595 | 3 |

La couverture totale est9 033 664 tenseurs, par quotient et exclusion
analytique des marges déséquilibrées ; ces millions de tenseurs n'ont
pas été énumérés individuellement. Les794 exclusions sur799 types
emploient des poids duaux entiers et des comparaisons de puissances
entières. Tous les témoins retenus dépassent un seuil rationnel qui
domine aussi la borne uniforme de chaque calendrier déséquilibré.

Les deux puis trois gagnants appartiennent exactement à la famille BF.
Leur égalité exacte découle des produits symboliques indépendants du
partage croisé, et non de décimales égales. La découverte n'a pas trouvé
de contre-exemple à l'équilibre ni aux couches2/3 dans ces domaines
complets. Les durées observées sont0,084s et0,267s pour la découverte,
puis0,303s pour la construction et vérification initiales du certificat.

Les68 arrondis de poids infructueux sont conservés dans
`experiments/round14_search/build_diagnostics.json`. La régénération
dans un TemporaryDirectory a reproduit exactement les octets du
certificat et des diagnostics ; une nouvelle vérification a réussi.
Le certificat est empreinté
`17954d0ca596124661335dd7ab8ad7d64ea69ff595192effda6a2f611557ec02`.

La commande locale

    python3 -m unittest discover -s tests -p test_binary_four_round_certificates.py -v

a exécuté12 tests avec succès en0,350s : certificat complet, rejet d'une
exclusion manquante, d'un doublon d'orbite, d'un faux seuil, d'un dual
non excluant, d'un faux produit, d'une fausse probabilité, d'un champ
inconnu, d'un flottant et d'un booléen, plus les deux identités FB.4.
Cette commande locale ne remplace pas la validation globale en cours.

## 5. Revue du vérificateur des modèles

Fichier relu intégralement :
[binary_four_round_models.py](../certificates/binary_four_round_models.py).
Il n'importe aucun constructeur. L'archive fournit19 modèles,152
noyaux normalisés et675 produits de mots constants. Ces comptes sont
finis et ne désignent pas une énumération de toutes les politiques.

Le Counter des lignes impose exactement la famille FG.1. Les types
JSON sont contrôlés et les flottants/booléens des cas sont rejetés.
Les fractions doivent être canoniques. L'intervalle de racine satisfait
lo>1, N(lo)>0, N(hi)>0, les signes opposés et la largeur annoncée.
Pour h>=1, ces conditions sélectionnent la branche (1,rho) ; pour
h=0, le polynôme16-y^4(2+y^4) est traité séparément. Un intervalle
réduit à un singleton n'est accepté que pour une racine exacte.

Les poids positifs, masses de blocs, états initiaux de l'encodeur, probabilités et
destinations sont tous reconstruits. La longueur de chaque liste de
sorties égale celle du bloc ; chaque label appartient au bloc et ne
peut apparaître deux fois. Cela garantit la couverture entière du bloc.
Les probabilités doivent être exactement proportionnelles aux poids,
sommer à1 et envoyer vers le bloc du label proposé au tour suivant.
La dernière transition conserve l'état courant. Aucun état caché n'est
introduit par les paramètres algébriques ou les fractions.

La normalisation de Rayleigh est correcte : pour les rapports r,r,s,s,
le quatrième pouvoir du dénominateur est le produit des quatre
facteurs1+rapport^4. Le succès supérieur est ce produit divisé par
la quatrième puissance du numérateur. Il borne d'abord le succès
optimal de ce calendrier ; son interprétation comme borne supérieure
GLOBALE utilise FG et l'identité de norme de toute la famille. Cette
dépendance analytique est explicitement annoncée dans SCOPE.

Le champ bits impose une précision de racine. L'écart de succès est
recalculé exactement, puis rapporté ; le seuil de qualité2^(-96)
annoncé pour l'archive est calculé séparément par le constructeur,
sans être une exigence du vérificateur générique
pour tous les certificats possibles. Les modèles sont des approximants
rationnels explicites, pas une affirmation d'atteinte rationnelle
générale de l'optimum réel.

## 6. Échecs conservés et test initial défectueux

La reproduction autonome des petits témoins conserve108 essais
d'arrondi exacts, dont101 échecs. Les premiers succès de la recherche
par échelles donnent28,29,33 à l'échelle29 pour q2, et66,67,73 à
l'échelle67 pour q3. L'archive distingue cette reproduction déterministe
des choix déjà employés dans la preuve d'une éventuelle archive
antérieure de leur découverte, qu'elle ne prétend pas posséder.
Voir `experiments/round14_small/RESULTS.md` et `derivation.json`.

Le premier lancement des14 tests de modèles a eu un échec :
`test_wrong_probability_is_rejected` attendait une exception après
avoir remplacé par1 une probabilité de bloc singleton qui valait déjà1.
Le certificat n'était pas altéré et le vérificateur l'acceptait à raison.
Le test utilise maintenant1/2. Le constructeur, le certificat, le
vérificateur et les énoncés n'ont pas été modifiés pour masquer cet
échec. La trace est conservée dans
[round14_test_correction.md](round14_test_correction.md). Ce rapport
ne présume pas le résultat de la réexécution globale qui suit la correction.

## 7. Antériorité et limites scientifiques

L'[audit ciblé](../literature/round14.md) attribue explicitement la
stabilité AM–GM à Aldaz et examine les hypothèses et directions des
transferts spectraux de Li–Shao–Qi et des échanges de Wang–Shan–Wang.
Il distingue les hypergraphes simples de nos multiplicités et les
résultats conditionnels de Perron d'une minimisation universelle.

Cette revue s'appuie sur le compte rendu d'accès et de lecture de
l'agent d'antériorité ; elle ne constitue pas une seconde recherche
bibliographique exhaustive. Les accès éditeur échoués, les préprints
effectivement lus et le texte2013 non obtenu restent identifiés.
Aucun contenu inaccessible n'est supposé.

L'audit n'a pas repéré, dans les passages primaires consultés, un
théorème couvrant exactement l'optimum entier 2×2×2×2, l'exclusion de
toutes les autres marges/couches et toutes les égalités décrites ici.
Ce constat borné n'établit ni absence d'antécédent, ni priorité,
ni importance scientifique majeure. Le résultat démontré porte sur
deux états et quatre tours ; il ne résout pas toutes les classes
obstructives de GH à mémoire et horizon arbitraires. Aucun élément
de cette revue n'est une formalisation Lean compilée.


## 8. Clôture de l'intégration — vérification par root

La commande `python3 -B reproduce.py` a terminé avec statut PASS :
230 tests en51,448s, puis toutes les reproductions, total122,806s.
Le journal complet est `round14_validation.log`. La reproduction propre
à round14 a d'abord pris0,863s ; modèles, exclusions, petits témoins et
diagnostics sont identiques octet par octet. Les25 empreintes de sources,
archives et preuves sont inchangées. Aucun processus de calcul ne reste
actif. Cette validation finale complète les contrôles locaux décrits
ci-dessus sans en changer la portée mathématique.
