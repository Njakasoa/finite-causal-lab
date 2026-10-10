# Revue35 — contraintes énergétiques des faces difficiles

Base1097859, dépôt initial propre. Répartition respectée : un Sol6.1Max,
un ClaudeOpus5.5High via CLI. L’appel Claude a duré1059,315396013s sur1800,
sans timeout ni relance. Snapshots des deux seuls documents autorisés
et tâche conservés. Aucun autre agent ni service sollicité.

## ST : revue croisée intégrale

Root a établi les bornes des contrastes du singleton en bornant l’étendue
des sommes des autres potentiels dans chaque couche. Sol a vérifié les
pentes, la stationnarité, le cas contraste nul et la nécessité de présence
des catégories. Sur une face strictement dure, ces bornes interdisent
les deux motifs à deux paires P00/P11 : seule P10 à w=x subsiste.
Les huit expressions bilinéaires sont strictement entre entiers et
excluent tout circuit mixte doux fibre/paire. La classification de face
ne crée pas de quadrique binaire ; cela n’exclut pas une valeur quadratique
fortuite. Une égalité u=z effectivement vraie au potentiel, même
accidentelle, permet de renforcer le degré commun à4. Cette précision
est issue de la contre-revue et figure dans le texte corrigé.

ST.4 traite une seule paire : les marques S haut des liaisons mixtes
douces doivent être opposées à celles de la paire dure. La différence
de deux équations impose seulement u=z ou x=u+z. Ces conditions ne
prouvent pas la faisabilité d’un support ni son optimalité énergétique.
Le checker indépendant vérifie les identités d’étendue, huit intervalles,
32cas d’étiquettes, les différences linéaires et quatre rangs ;16mutations
sont rejetées. Sol a relu ST.4 après son ajout.

## CH : critère complet sur une branche explicitement restreinte

Sol a fixé le cube dur1000, les lignes P10 des deux couches, le triangle
doux à deux marques et u=z,w=x. Root a relu la paramétrisation générale
des masses, les duals de transport, les projections de jauges/type et
la réduction sur la quadrique. La stationnarité radiale fixe l’échelle,
la tangentielle donne un polynôme de degré≤4 ; les trois résidus restants
reconstruisent θ,η,κ. Avec masses non négatives, il s’agit bien d’un
point-selle global, et non seulement d’un minimum sur une sous-variété.
La condition inverse est également démontrée sur cette branche.

La famille l3n,r5n,f1/9,g14/15 n’a aucune racine critique sur cette branche :
la positivité de quarante coefficients Bernstein est universelle en n.
La cible m40r25q19 est abandonnée avant tout calcul de couplage ; aucune
nouvelle énergie IG n’est annoncée. Le signe s−1 avait déjà des témoins
scalaires dans ID. La branche tout-I1, le motif1110, u≠z et les faces à
une seule paire restent ouverts. La preuve est distincte du certificat
symbolique indépendant ; l’interpolation exploratoire seule ne suffit pas.

## Claude : audit séparé

Les équations EE/EY et les quatre identités de covariances sont contrôlées
indépendamment par root. La dérivation directe de type est consignée dans
assessment.md ;48contrôles exacts comparent288identités de résidus du
Laplacien sans présupposer la stationnarité. Les résultats bruts SY/EO/P2
ont reçu une contre-revue Sol distincte : SY/EO/P2 validés avec les
corrections consignées dans sol_review.md. Le complément SY doit distinguer
1000 de1110 ; HO reste incomplet (intervalle et singularités). La
rationalité du cas m8r3q20 est confirmée par exclusion des supports durs,
sans calcul de son énergie ni témoin explicite.

## Portée

Registre182–184, preuves analytiques relues, certificats finis et contrôles
symboliques explicitement distingués. L’audit primaire35 rattache les
outils de réarrangement aux antécédents, sans prétendre que leurs théorèmes
s’appliquent directement aux marges de type fixes du labo. Priorité
spécifique et portée majeure non établies ; pas de formalisation compilée.

Conséquences ST.4 relues par Sol : u=z OU x=u+z réduit le rang à3 et
le degré commun à4. Les deux égalités ensemble donnent u=z=x/2 ;
le facteur linéaire dur est rationnel, donc des témoins globaux rationnels
existent. Aucune réalisation de ces égalités n’est supposée.24contrôles
de rang supplémentaires et16mutations root au total passent.
