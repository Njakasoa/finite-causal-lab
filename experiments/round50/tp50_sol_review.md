# Contre-revue Sol — TP50

Avis favorable sur proofs/two_hard_pair_exclusion.md et le raccord
experiments/round50/check_collision_catalogue.py, sous le contrat annoncé
de deux paires dures, huit populations positives et contrastes stricts.
Aucune correction nécessaire identifiée. LC50 a auparavant terminé son
contrôle indépendant et son gel ; aucun fichier de ce lot n'est modifié
par cette contre-revue.

## Prix et support fusionné

Avec λ=ν∈(0,1), les cinq différences successives des six prix sont
λ(1−λ)(1+λ), λ³, λ²(1−λ), λ², λ(1−λ)². Elles sont toutes strictement
positives. Seuls p10 et p01 fusionnent ; leur intervalle intermédiaire
disparaît. L'union des deux événements conserve les quatre lignes P10,
avec sept colonnes douces au total et une masse κ libre.

LC50 traite le triangle bas, les deux signes et le bord α+ρS=1.
CU38 traite exactement le triangle haut avec ces quatre lignes et
la relation y=X(1−λ²). À la frontière commune, la cellule supplémentaire
de chaque triangle a une masse nulle. Le raccord ne transporte donc
aucun modèle à six masses uniques dans la collision complète.

## Contrats des prix non fusionnés

LB43 annonce explicitement la collision ν=λ et les supports contenus.
Son argument de stationnarité utilise le couplage fixé, sans stabilité
supposée d'un prix dual ; les deux seuils voisins de π0/p00 restent
distincts. Les paramètres θ,η, les masses nulles et l'inversibilité
LD42 sous son contrat sont traités dans la preuve existante.

TP39.7 inclut explicitement u=z : p00<λ<min(p10,p01) demeure strict,
le support cube de référence et sa liberté ne changent pas. Les
intervalles adjacents sont des sous-supports exactement vérifiés.

P1148 annonce z=u sous support contenu. Le support p11 est identique
dans les deux ordres, aucun seuil nouveau ne s'y fusionne, et le
certificat porte sur tout ν∈(0,1). L'identité d'adjugée annule Cν sans
division même lorsque D=0. Aucune borne ν>λ n'est employée.

EX49 annonce tous les ordres ; sa factorisation accepte 0≤ν≤1 et les
masses nulles. EG40 utilise bien la positivité semi-définie d'une selle
globale physique et inclut les cas singuliers. Il n'y a aucune nouvelle
colonne au prix extrême ; le contrat support contenu est conservé.

Les contraintes des24 certificats de Farkas directs sont indépendantes
de λ,ν. Hors du prix fusionné, les ensembles de cellules sont inchangés,
donc leur réutilisation n'introduit aucune hypothèse d'ordre perdue.
Aucun certificat ML47 n'est transféré à son extrémité non revendiquée :
les supports concernés ont été remplacés par LC50/CU38.

## Complément et contrôles exécutés

Le complément transforme (a,b,s) en(l−a,r−b,−s), échange les triangles,
envoie le prix sur2λ−π et les cellules sur leurs mots complémentés.
La relation de potentiel1000 devient bien celle1110, puisque
2X−y−z−u=(X−z)(X−u)/X. Les contrastes, rapports de tailles et
populations strictement positives sont conservés.

Commande rejouée, sortie écrite hors du dépôt gelé :

```sh
python3 -B experiments/round50/check_collision_catalogue.py --output /tmp/tp50_sol_collision_verification.json
```

PASS en0,032s :104 cas signés,52 directs, six identités de prix,
24 certificats de Farkas directs et quatre mutations rejetées.
Répartition vérifiée : LC50:4, CU38:4, LB43:12, TP39:20, P1148:12,
EX49:4, impossibilité de marges:48. Le checker compare les ensembles
de cellules et leurs inclusions, pas seulement les décomptes.

Un contrôle exact supplémentaire a comparé les deux ordres du catalogue
pour chaque phase non fusionnée et pour l'union fusionnée, dans les
deux motifs et les deux triangles :52 comparaisons d'ensembles PASS.
Les identités proviennent de phase_tables.supports ; aucune grille de
λ et aucun nouveau calcul de coefficients historique n'ont été employés.

## Portée

TP50 exclut une branche à deux paires dures sous les hypothèses TP39,
collision complète comprise. La conclusion ne localise pas tous les
optima centraux sur cette branche. Une seule paire dure, les populations
absentes et les frontières des contrastes demandent leurs propres
raccords. Le texte conserve correctement cette limite et ne revendique
ni rationalité générale, ni nouveauté historique, ni formalisation compilée.
