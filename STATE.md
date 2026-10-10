# État reprenable — 10 octobre 2026

**Objectif actif : « continuer jusqu’à ce qu’on a un percée majeur ».**
Ne pas clôturer cet objectif parce qu'un jalon, une preuve interne ou une
reproduction réussit. Aucun blocage ni autorisation manquante. Résultats
généraux dans la cible C3 classique diagonale ; priorité et portée majeure
non établies. Aucun service, expérience ou planificateur laissé en arrière-plan.

## Résultat principal actuel : préparations quelconques

Pour p_1>=...>=p_n>0 fixée, la source tire X puis le répète pendant T tours.
Tous les simulateurs à m états utilisent des noyaux joints émission/transition
dépendant du temps, une horloge externe, sans historique ni graine persistante
gratuits. Le modèle peut dépendre de p et de T. Dans l'interface modulaire,
un même Q couvre toutes les politiques adaptatives pour chaque p fixé.
Il ne s'agit pas encore d'un seul Q commun à toutes les préparations.

**Préfixe à tous horizons.** Le coût diagonal C(d) est symétrique et concave
sur l'orthant fermé. Par majorisation, un optimum remplit un préfixe des
plus gros poids, puis un seul poids partiel et des zéros. Si p majorise p',
E(p)<=E(p'). Preuve : proofs/majorization_prefix.md. Existence d'un optimum
réduit, pas caractérisation de tous les noyaux optimaux ni convexité globale.

**n=m+1 à tous horizons.** Une paire de labels pleins demanderait une masse
initiale supérieure à un ; une étoile est donc globalement optimale pour
tous T>=2. Chaque allocation entière se résout par une racine scalaire
monotone. Pour m2, seuls les deux comptes voisins du maximum continu restent
à comparer : proofs/nonuniform_one_missing_state.md.

**Critère exact du gain dynamique, m>=2.** Il existe un horizon avec erreur
strictement meilleure que toute mémoire latente fixe si et seulement si

    p_(m-1) < p_m+p_(m+1).

L'égalité appartient au régime sans avantage à aucun horizon. Pour n3,m2,
le critère est p_1<1/2. La branche stricte garantit un gain à tout horizon
assez grand, pas dès T2. À p=(9/20,3/10,1/4), le premier horizon est T6 :
T2 est statique pour toute loi, T3..5 sont certifiés statiques, T6 strict.
Pour m1, les classes coïncident.

**Tous n>m à horizon long.** Un optimum est une étoile dès que T est assez
grand, pour p,n,m fixés : proofs/nonuniform_long_horizon.md. Définir c par
sum_(i<=m)max(p_i,c)=1, B=sum_(i<=m)log(c/p_i)_+, N=T-1. Alors

    1-sum_(i<=m)p_i-E ~ [cB exp(-1-B/2)/N] (B/N)^N.

Les fractions de rencontres tendent vers log(c/p_i)_+/B. Preuve d'allocation,
relaxation réelle exacte et arrondi avec perte logarithmique O(1/N) :
proofs/nonuniform_allocation.md. Au seuil p_i=c, la limite de fraction nulle
n'implique pas à elle seule un compte entier finalement nul. Pas de limite
uniforme quand p atteint le bord ; les noyaux sont réoptimisés pour chaque N.
Le cas uniforme retrouve c=1/m, B=m log(n/m) et le préfacteur précédent.

## Vérification de cette boucle

Commande unique : python3 -B reproduce.py. Python3.12 standard, aucune
installation. Dernier résultat **PASS, 85 tests en 3,788 s**, total **7,726 s**.
Journal reports/round5_validation.log ; revue reports/round5_review.md.

La cinquième boucle ajoute :
- 81 témoins rationnels pour cinq lois à n3,m2,T3..10 ;
- neuf duaux entiers couvrant toute la classe équilibrée à p=(1/2,1/4,1/4),T3,
  qui prouvent TV>393/1600, valeur d'un témoin non équilibré ;
- 40 optima globaux de comptes encadrés en rationnels, avec TOUS les comptes
  concurrents couverts :27 statiques et13 gains dynamiques stricts.

L'optimalité universelle est conditionnelle aux lemmes analytiques identifiés,
pas formalisée par les tests. Les vérificateurs séparés ne chargent ni le noyau
ni les générateurs. Les16 nouveaux tests incluent altérations des racines,
couvertures, duaux, normalisation et gagnants. Archives régénérées à l'identique
en dossier temporaire ; la recherche flottante est archivée et non relancée.

SHA256 :
- experiments/round5/certificate.json :549ec03ef359ff13dc182d15ba567865b3ab68228746926a1c992dc4c88875da
- experiments/round5/optimal_counts.json :6fd014535e84b2ae3fe5a93e11bdcd0dfd61bc967ddcbebe6f824e98c1e68f8c

Le noyau initial reste inchangé. Seule l'empreinte de reproduce.py a changé
dans experiments/round4/entropy_provenance.json pour intégrer la nouvelle
boucle. Les anciens certificats restent inchangés et passent :34 cas,
4 régimes étoile,10 histogrammes d'exclusion,256 paires initiales.

## Acquis précédents conservés

- Forme normale universelle : tout HMM dominé sur les mots constants par
  un HMM dont l'état après émission est le bloc du dernier label. La loi
  entière n'est pas dominée : proofs/partition_refresh.md.
- Optimum statique uniforme tous n,m,T ; dynamique n=m+1 et m+2 tous T,
  séparation stricte m>=2,T>=3. Cas n=m+3,T3 : (21sqrt21-69)/(10(m+3)).
- Coût C_P(d) convexe en émissions à partitions fixées, dual entropique
  exact ; minimum fini combinatoire sur histogrammes. Outils GP connus,
  aucune complexité polynomiale globale revendiquée : diagonal_capacity.md.
- Capacité K=mq+r : A=K exp(NS/K), S=(m-r)qlogq+r(q+1)log(q+1), C>=A.
  Si K>m,r>0, égalité ssi K divise Nr(q+1). Calendrier cyclique rationnel.
  À n=A entier, TV optimale1-K/n ; n8m3T3 donne1/2, n12m2T4 donne3/4,
  n24m4T4 donne3/4, n540m2T6 donne107/108 : entropy_capacity.md.
- Hors divisibilité C/A<=2/(e log2)<1,062 ; C/A=1+O(1/N) à K,m fixés.
  Séparation exponentielle des coûts statique/dynamique si K>m et m ne
  divise pas K : capacity_asymptotics.md. Pas un écart TV constant.
- E_(5,2,3)>544681/1000000 et témoin<=525509/964800 ; largeur<10^-6.
  Quatre sélections globales d'étoile à (n,m,N)=(5,2,5),(8,2,10),(12,2,14),
  (8,3,11), seuils suffisants pour ces instances uniquement. Le théorème
  d'étoile éventuelle est analytique : long_horizon_star.md.

## Antériorité et statut scientifique

Claims FCL-001 à FCL-030 dans reports/claims.json. Dernier audit literature/round5.md.
Trois textes primaires autour de HMM spectral, réduction locale et WFA/AAK
ont été comparés avec leurs hypothèses. Une seconde boucle ciblée a relu
Kubjas–Rosen Th4.1, Temme–Verstraete déf2/lemme2, Lim–Comon Th6.1/prop6.2/
cor6.3 et leurs preuves. Lim–Comon couvre l'existence des approximants CP.
Kubjas–Rosen couvre le gain du bloc binaire statique et son préfacteur après
Taylor ; toute branche à une seule paire active est donc reliée à ce connu.

Aucune réduction exacte trouvée dans les textes lus pour le critère HMM
pondéré ou le préfacteur à plusieurs indices actifs. Cela ne prouve pas
l'originalité. Le maillon non couvert demeure la domination diagonale
universelle au même budget mémoire et ses conséquences globales. Les outils
de majorisation, niveau d'allocation et arrondi ne sont pas présentés comme
nouveaux. Revues internes dans la même session, pas expertise externe.

Audits précédents conservés : Yang2023 reset unifilaire sous KL prédictive,
Wu–Noé2010 TV locale ; Fliess1975 cônes positifs ; sMPS et NTT positives
équivalentes après normalisation aux noyaux joints ; compatibilité entre
coupures déjà soulignée par Temme–Verstraete. Audit initial des8 entrées et
catalogue OpenAI au commit fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb conservé.
Aucune formalisation Lean compilée ; Lean/lake absents, aucune installation.

## Prochaine action précise

1. Traiter une classe non triviale de PLUSIEURS préparations avec un seul Q
   commun et une initialisation explicitement indépendante du label caché.
   Commencer la source répétée avec toutes les préparations ponctuelles :
   tester le lien minimax avec le coût C(1,...,1), sans donner gratuitement
   à Q le label de préparation. C'est une extension des quantificateurs
   dans la même cible, pas une réorientation physique.
2. Auditer le maillon structurel plutôt que réauditer indéfiniment les outils
   d'optimisation classiques. Une antériorité positive impose d'expliciter
   la réduction, comme pour la branche rang1.
3. Frontière quantitative possible : premier horizon de gain à p_1 approchant
   1/2 par valeurs inférieures, en distinguant activation continue et entière.
   Autre frontière : horizons intermédiaires n>m+1 et collisions pleines.
4. Formalisation ciblée du préfixe/forme normale seulement avec outils
   disponibles ; les certificats présents ne compilent pas les théorèmes.

## Dépôt et autonomie

Branche locale codex/first-milestone ; Git isolé, aucun distant. Jalons
cedc528,28d0a81,60e0bc4 ; ce quatrième jalon est identifié par git log -1.
Patch reports/fourth-milestone.patch basé sur 60e0bc4, hors suivi pour éviter
l'autoréférence. Les trois anciens patchs restent disponibles. Aucun push,
publication, contact, paiement, licence ou changement global du système.
