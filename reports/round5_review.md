# Revue : préparations pondérées, seuil exact et certificats

10 octobre 2026. Quatrième jalon local, cinquième boucle de recherche.
Objectif de percée majeure toujours actif. Nouveauté candidate dans le
périmètre audité ; aucune priorité établie, publication ou preuve compilée.

## Résultats et chaîne logique

1. **Préfixe global.** Le coût diagonal C(d) est un infimum de fonctions
   linéaires positives, donc concave sur l'orthant fermé ; l'invariance par
   permutation le rend Schur-concave. Le remplissage des plafonds p triés
   par préfixe majorise tout vecteur de même recouvrement. Un optimum peut
   donc couvrir les plus gros poids entièrement, puis un seul poids partiel.
   La concavité du coût ne rend pas son sous-niveau convexe.
2. **Un état manquant.** Pour n=m+1, le coût d'une paire de pleins dépasse
   un à toute coupure. Tous les optima réduits utiles sont donc des étoiles,
   à tous les horizons, sans hypothèse uniforme. Une équation scalaire
   unique calcule chaque allocation entière de rencontres. En dimension
   deux, la concavité de log F réduit la comparaison entière à deux voisins.
3. **Préparations générales.** À p,n,m fixés, le coût des collisions pleines
   limite leur nombre. Toute collision perd un facteur exponentiel face
   à une étoile à grand horizon. Le budget logarithmique maximal B est
   obtenu au niveau c défini par sum_(i<=m)max(p_i,c)=1.
4. **Allocation.** La relaxation des comptes est exacte dans les réels,
   mais un nombre réel de rencontres n'est pas un protocole. Arrondir les
   comptes actifs en conservant les rendements pleins ne coûte que O(1/N)
   dans le logarithme du gain. Cela donne l'équivalent entier
   cB exp(-1-B/2)(B/N)^N/N. On ne prétend pas qu'un arrondi arbitraire donne
   l'optimum exact pour m>2.
5. **Critère de comparaison.** Pour n=m+1,m>=2, un gain dynamique existe
   à un horizon exactement si p_(m-1)<p_m+p_(m+1). Dans l'autre branche,
   égalité comprise, la relaxation a déjà un seul compte actif entier :
   le modèle statique est optimal pour tous T. Dans la branche stricte,
   B dépasse le budget de la seule plus petite paire, ce qui établit
   un gain à tous les horizons assez grands. Le rapport exponentiel porte
   sur les gains résiduels, pas sur les erreurs TV elles-mêmes.

Preuves : `proofs/majorization_prefix.md`, `nonuniform_one_missing_state.md`,
`nonuniform_long_horizon.md`, `nonuniform_allocation.md`. Les outils de
majorisation, niveau d'allocation, concavité et stationnarité sont classiques.

## Relecture contradictoire et limites

Les tâches construction, contre-exemples et antériorité ont utilisé des
fichiers distincts. Le résultat asymptotique pondéré a été prouvé séparément,
puis les trois autres textes ont été relus intégralement par un autre agent.
La revue détaillée figure dans `literature/round5.md`, section6. Elle vérifie
le sens de majorisation, l'atteinte au bord, la normalisation, le coefficient
alpha/p_i des racines, le préfacteur, l'arrondi et le seuil d'égalité.
Ces relectures appartiennent à la même session, sans expertise externe.

Deux corrections documentaires : un « membre de droite non positif » a été
remplacé par le budget B-J log4 non positif, afin d'éviter une ambiguïté
sur une puissance paire ; le nom de l'archive pondérée a été corrigé.
Le cas m=1, où statique et dynamique coïncident, est explicite.

Les probabilités restent positives et fixes dans les limites. Les poids
p_i=c sont inactifs dans la relaxation finie ; la convergence des fractions
de rencontres seule ne force pas leur compte entier à être nul. Le modèle
est réoptimisé pour chaque horizon. Le transfert contrôlé utilise un même Q
pour toutes les politiques, mais Q peut dépendre de la préparation fixe p.
Le résultat ne construit pas un même Q pour toutes les préparations.

## Contrôles exacts et reproduction

`python3 -B reproduce.py` : **PASS, 85 tests en 3,788 s**, commande complète
en **7,726 s**, journal `reports/round5_validation.log`. Un seul processus
enfant à la fois, timeout 600 s ; aucune dépendance ajoutée.

La cinquième boucle ajoute 81 témoins rationnels pour cinq lois, horizons
T3..10 ; neuf duaux entiers couvrent les trois calendriers équilibrés et
leurs trois choix de label partiel à p=(1/2,1/4,1/4),T3. Ils prouvent que
toute cette classe a TV>393/1600, erreur atteinte par un témoin non équilibré.

Une seconde archive couvre tous les comptes r=0,...,N pour les 40 instances.
Des inégalités rationnelles encadrent chaque racine et chaque gain. La borne
inférieure du gagnant dépasse chaque borne supérieure concurrente : 27
optima statiques, 13 gains dynamiques stricts. Il s'agit d'optima encadrés,
conditionnels au théorème analytique, distincts des 81 témoins réalisables.

Les vérificateurs n'importent ni les générateurs ni le noyau de simulation.
Les 16 nouveaux tests contrôlent les archives valides et rejettent couverture
incomplète, duaux insuffisants, modèle non normalisé, racines déplacées,
gagnant incorrect et mauvaise conclusion statique. Aucun optimum continu
n'est inféré de l'échec d'une recherche flottante. Les 34 cas, 4 régimes,
10 histogrammes d'exclusion et 256 paires antérieurs passent également.

Le noyau `src/finite_causal` est inchangé. La commande racine appelle la
nouvelle boucle ; son empreinte dans le manifeste d'entropie antérieur est
actualisée. Les octets des anciens certificats restent inchangés. La
reproduction régénère les nouveaux certificats en dossier temporaire et
contrôle la provenance sans réécrire les archives par défaut.

Empreintes SHA256 :

- `certificate.json` : 549ec03ef359ff13dc182d15ba567865b3ab68228746926a1c992dc4c88875da
- `optimal_counts.json` : 6fd014535e84b2ae3fe5a93e11bdcd0dfd61bc967ddcbebe6f824e98c1e68f8c

## Antériorité examinée

La première boucle primaire ciblée traite les bornes spectrales HMM de
Kulesza–Rao–Singh, la réduction locale de Tzortzis et al. et l'approximation
WFA/AAK de Lacroce et al. Les hypothèses, normes, normalisations et tentatives
de spécialisation sont comparées dans `literature/round5.md`, sections1–5.

L'audit pondéré a relu Kubjas–Rosen Th4.1 et sa preuve, Temme–Verstraete
définition2/lemme2 et leur preuve, puis Lim–Comon Th6.1/proposition6.2/
corollaire6.3 et leurs preuves. La région diagonale rang un couvre exactement
le bloc statique binaire et, après Taylor, son préfacteur. L'existence
d'optima CP non négatifs est également connue. Ces faits ne sont pas
présentés comme des découvertes indépendantes.

Aucune réduction couvrante trouvée dans ces textes pour la domination
diagonale globale au même budget d'états, son critère pondéré de gain ou
le préfacteur multiactif. Cette observation bornée ne démontre pas la priorité.
Le maillon à auditer en priorité demeure la réduction globale en partitions,
car une optimisation exacte de la seule famille étoile ne suffirait pas.
