Le lot70_construct cherche activement un contre-candidat stationnaire asymétrique pour114−,114+ ou115+, hard10,t>1. Les recherches initiales certifient 7 918 résultants sans racine ; une bande distincte de grands profils CP fournit ensuite **1 479 racines algébriques, toutes rejetées exactement par l'exposition et trois masses négatives**. Aucun candidat stationnaire admissible ni point-selle global n'est construit. Deux profils CP à marges admissibles donnent Q<0 à a<1 : la positivité brute de Q114− est donc fausse même en conservant CP. Les conclusions restent bornées aux expériences explicites ; aucune exclusion uniforme114− ni nouveauté historique n'est revendiquée. Les fichiers ≤69 et le suivi racine restent intacts.

Le contrat conservé est IG/CP/PB, T=3, huit populations entières positives, hard1000 strict, exactement une paire dure utilisable et sept colonnes douces tendues pour un même dual. Les masses peuvent s'annuler et les matrices énergétiques être singulières. Un seul encodeur/transducteur sert toutes les préparations et politiques ; l'action précède l'observation, le label initial n'agit que par l'encodeur, m états persistent avant et après émission, l'horloge est externe et aucune graine persistante extérieure n'est gratuite. Fixer m,r,T et la classe CP avant la limite IG. Ici q=1/r est distinct du paramètre de taille IG.

Le support dur est fixé aux lignes10,20,01, avec V=(1,1−a²,a,a,t). On cherche a∈[1/2,1),t>1, l≠r. Le modèle gelé68 reconstruit les quatorze masses, R et les deux équations affines en t : angular=A0(a)+A1(a)t, radial=R0(a)+R1(a)t. Toute stationnarité impose E=A0R1−A1R0=0, sans division par une pente. Les facteurs gelés69 donnent E=36*C*(p+q)*Q avec C>0 au physique. Aucun déterminant énergétique n'est inversé.

| Expérience | Cas proposés | Physiques et marginalement réalisables | Racines en[1/2,1) |
|---|---:|---:|---:|
|Profils rationnels continus|1 094|991|0|
|Trois cellules114− ciblées|4 551|4 018|0|
|Profils CP asymétriques jusqu'à30|142 359|2 909|0|

Les 7 918 contrôles cumulés peuvent contenir des doublons entre expériences. La première propose sommets, milieux d'arêtes, centres, points proches des sommets et mélanges rationnels déterministes des simplexes, graine7001. Les 103 points non physiques sont conservés dans les comptes et exclus seulement par p,q,2p−q,2q−p>0 et positivité des huit populations. Tous les autres satisfont les marges.

La deuxième cible les cellules0,3,4 du domaine114−, celles signalées par le pilote racine pour des coefficients Bernstein de profil négatifs au degré angulaire maximal. Elle utilise exactement les poids barycentriques k_i/12, k_i entiers non négatifs et somme12, **pas tous les dénominateurs ≤12**. Toutes les faces de cette grille sont incluses. Un point supplémentaire de dénominateur10 est ajouté. Les doublons entre les trois cellules sont retirés ; 533 points restants sont non physiques. La définition précise est enregistrée dans verification.json ; la formule informelle degree<=denominator du champ scope de découverte doit se lire à la lumière de ces paramètres explicites. Aucun argument d'exhaustivité continue n'est tiré de cette grille.

Les domaines sont relus dans l'archive gelée69 puis contre-vérifiés par les contraintes de marges catégorielles indépendantes66 : égalité complète des sommets, facettes, dimensions et chaînes orientées. Les trois domaines comptent respectivement19,6,7 sommets et31,2,3 simplexes. Aucun manifeste d'agent ni résultat racine mutable n'est utilisé comme autorité.

La troisième énumère tous les profils entiers asymétriques 3≤l,r≤30, c=2l−r>0,h=2r−l>0,s=±1 avec les huit populations

    (l−a0,a0,r−b0,b0,l−a0+s,a0−s,r−b0−s,b0+s)

positives. Le minimum3 est imposé par les déplacements d'une unité ; la borne30 est une extension finie autorisée, sans portée au-delà. On compte242 900 profils entiers positifs,94 906 réalisables CP, chacun essayé sur les cartes/signatures encore ouvertes. Les 139 450 cas à marges impossibles sont rejetés avant l'élimination. Parmi les 2 909 cas réalisables marginalement : 2 201 sont114−,443 sont114+ et265 sont115+.

La découverte vérifie CP par le CRT gelé52. Le checker indépendant énumère Q_IG modulo ppcm(3l,3r) et dérive directement les classes de a0,b0 depuis

    2cQ_IG≡2r+3a0−s (mod3l),
    cQ_IG≡r+3b0+s (mod3r).

Il contrôle chaque classe et sa période sans appeler le CRT de découverte. Ce contrôle fini du module est exact pour toute la classe congruentielle, et ne borne pas Q_IG. La faisabilité des marges est reconstruite par les intervalles de masses libres de chaque couche, en autorisant leurs extrémités.

Pour chaque profil physique marginalement réalisable, la découverte isole toutes les racines du résultant par Sturm, en incluant a=1/2 et excluant a=1. Les résultants identiquement nuls et les branches où les deux pentes s'annulent restent des obligations non résolues dans le code. Aucun cas de cette nature n'apparaît ici. Le checker utilise un autre modèle gelé, construit depuis les matrices catégorielles68_review, et un autre certificat de signe : chacun des 7 918 résultants primitifs possède cinq coefficients Bernstein univariés strictement positifs sur[1/2,1]. Il inverse exactement chaque base et retrouve le résultant transformé. Ainsi les absences ne reposent pas sur une évaluation en grille de a. Le fallback Sturm indépendant du checker n'est utilisé dans aucun cas. Aucun Bernstein de profil n'est calculé dans ce lot.

Le checker régénère les points rationnels et tous les profils CP, puis compare exactement les trois ledgers compacts de découverte. Son ledger de certificats vaut

    0d33b61c263eec6075940ad5ad8e2b1baaedaa1705c653188321dec165e9dbc9.

Un profil suggéré par un coefficient de profil négatif a été contrôlé explicitement. Sur le simplex[0,1,2,3,18], les poids(2/5,2/5,0,1/5,0) donnent

    (α,ρ,p,q)=(1/12,97/120,1/12,11/120),
    (l,r,a0,b0)=(12,120/11,1,97/11).

Il s'agit d'un profil rationnel relaxé, pas d'un profil CP entier. Le modèle matriciel indépendant donne

    Q(1)=17194453/622080000000>0.

Cette valeur est aussi le minimum de ses cinq coefficients Bernstein univariés. point_review.json conserve le polynôme entier et la base inversée. Ce point est déjà inclus dans les 4 018 contrôles ciblés. Il montre seulement que le point barycentrique associé au coefficient négatif n'est pas un contre-exemple ; il ne certifie pas toute la cellule.

Après une éventuelle racine, le code distingue : profil rationnel relaxé, profil entier non CP, profil CP, candidat stationnaire admissible, duals complets de couche, puis obligation du raccord énergétique global. Il contrôle t>1, exposition t≤1+a−a², CO, R>0 donc X>0, les quatorze masses non négatives et les quatorze slacks de chaque couche. Aucune racine n'atteint ces filtres dans les trois expériences initiales ; leurs sorties de racines et dégénérescences restent vides. Les racines de la bande ajoutée ci-dessous sont conservées séparément. Aucun dual/global optimum n'est annoncé.

Commandes historiques, un seul calcul simultané dans ce lot, stdlib/Fraction et alarm540s par processus :

```bash
python3 -B -m experiments.round70_construct.search --mode continuous --max-seconds 480 --output experiments/round70_construct/continuous.json
python3 -B -m experiments.round70_construct.targeted --degree 12 --max-seconds 480 --output experiments/round70_construct/targeted12.json
python3 -B -m experiments.round70_construct.search --mode cp --max-size 30 --max-seconds 480 --output experiments/round70_construct/cp30.json
```

Durées observées :8,97s,16,12s,42,20s. Le premier checker indépendant termine PASS en79,46s. Le point précis est contrôlé en0,09s. Reproduction principale sans réécrire données ni logs archivés :

```bash
python3 -B -m experiments.round70_construct.check --output /tmp/round70_construct_verification.json
```

Le checker ne lit aucun certificat ou vérification racine70 mutable. Il n'importe aucun constructeur de recherche70, n'appelle ni LP ni constructeur Bernstein historique ; les imports historiques transitifs du modèle gelé sont conservés comme dépendances et ne servent pas aux signes. Toutes les dépendances scientifiques et les données sont empreintées. README/STATE/RESEARCH_QUESTION/AGENTS ont été lus mais ne sont pas gelés comme dépendances scientifiques de suivi.

La piste de construction échoue dans ce premier domaine fini. Elle ne constitue ni une impossibilité générale ni une preuve d'optimalité. Le lot racine traite les signes uniformes de Q séparément, et le lot analytique traite CP/marges/gcd. Les 42 cartes mixtes,158 sans circuit, populations absentes et raccord global restent distincts. Aucune installation, réseau, publication, appel Claude ou formalisation compilée ; borne32 et degré maximal certifié6 inchangés par ce seul lot.

La seconde piste conserve a0=1, b0=r−k, s=−1, k∈{2,3}. Les points relaxés proposés par la racine avaient Q(1)<0 sur la frontière U=8p−(3k+1)q=0, où les masses marginales θ et hard20 peuvent s'annuler. La continuité motivait un contrôle de voisins entiers du côté U>0 ; elle ne suffisait pas à produire un candidat. La bande est précisément

    100≤l≤1000,
    r∈{floor(7l/8)−2,…,floor(7l/8)+2} pour k=2,
    r∈{floor(5l/4)−2,…,floor(5l/4)+2} pour k=3,
    8r−(3k+1)l>0.

Parmi 9 010 propositions, 5 406 échouent à U>0 et 1 704 au test CP. Les **1 900 profils CP restants** ont les huit populations strictement positives et des marges réalisables, extrémités de masses libres incluses. La borne porte sur l ; pour k=3, r peut dépasser1 000. Le balayage dure26,74s, termine entièrement et conserve toutes les racines. Les nombres1 900/1 479 concernent exclusivement large_band.json, sans les pilotes et sans ajout aux 7 918 absences initiales.

Les 1 900 résultants sont non nuls et de degré4. Ils ont 1 479 racines simples dans[1/2,1), au plus une par profil :663 pour k=2 et816 pour k=3. Aucune racine aux bornes, aucune pente angulaire nulle ni branche t libre n'apparaît. À chacune, la pente choisie reconstruit t=N(a)/D(a), D>0 ; les deux compatibilités sont exactement nulles. Toutes ont t>1, R>0 et violent strictement

    (1+a−a²)D−N≥0.

La découverte s'arrête au premier filtre négatif, weak_exposure, mais le contre-check reconstruit ensuite les quatorze masses à toutes les racines. Exactement trois ont un numérateur négatif à chacune des 1 479 racines : hard cube100, hard cube011=θ et soft line01. Les onze autres sont strictement positives. H,C,J,a>0 sur ces profils ; les signes sont donc bien ceux des masses et non ceux d'un dénominateur indéterminé. R>0 donne X>0. Aucune inversion de matrice énergétique n'intervient, et aucune hypothèse de positivité stricte de toutes les masses n'est ajoutée.

Les premiers exemples détaillés des deux branches sont

    k=2 : (l,r,a0,b0,s)=(101,89,1,87,−1),
          Q_IG≡20822 (mod26967), U=5/8989,
    k=3 : (l,r,a0,b0,s)=(395,494,1,491,−1),
          Q_IG≡225536 (mod292695), U=1/97565.

Les fichiers conservent leurs polynômes quartiques primitifs, intervalles isolants rationnels, N,D et intervalles rationnels de t. Le contre-check vérifie également tous les signes CO et les28slacks de couche à ces deux racines. Les contraintes CO passent ; le seul slack négatif est doux cube001, en accord avec l'échec de l'exposition. Les sept colonnes actives de chaque couche ont slack identiquement nul. Ce contrôle du dual de couche ne prétend pas résoudre le raccord énergétique global.

Ces mêmes profils CP ont des valeurs rationnelles strictement négatives de Q dans l'intervalle permis :

    k=2, a=1023/1024 :
      Q=−42940319921011953910217635/
         12906192083378331156645289614142078976,
    k=3, a=1048575/1048576 :
      Q=−69402345629181956740797967110583834269/
         25754961184878270349426888279174689383946631983923200000.

Ce sont des contre-exemples exacts à une conjecture de positivité brute de Q sur les profils CP projetés à marges admissibles. L'angle rationnel n'est pas annoncé stationnaire ; la racine stationnaire proche est celle rejetée ci-dessus. Aucun de ces objets n'est un contre-exemple à une exclusion énergétique114−.

Les pilotes sont archivés séparément. large_pilot.json conserve les quatre premières propositions et trois racines, dont les deux points relaxés sur U=0 et le profil entier CP(100,87,1,85,−1), qui est **hors des marges** car U<0. large_pilot_v2.json ajoute CP(113,99,1,97,−1) et CP(103,129,1,126,−1), tous deux du côté U>0, et contient quatre racines au total. Ces pilotes ne sont ni additionnés à la bande ni utilisés comme preuve de faisabilité marginale des points exclus. Le contre-check vérifie leurs racines et rejets tout en conservant leur statut exact.

check_large.py n'importe ni la découverte70, ni model/inequalities68, ni l'isolateur historique69. Il forme angular/radial avec le modèle matriciel gelé68_review. Les routines locales de Sturm comptent toutes les racines sur l'intervalle complet et valident chaque intervalle archivé ; une autre routine locale réduit chaque prédicat modulo le polynôme quartique puis certifie son signe par intervalles rationnels raffinés. Les compatibilités nulles sont vérifiées par reste exactement nul. Le test CP indépendant résout la première congruence puis sa progression dans la seconde, vérifie les deux congruences retour et la période minimale. Les marges proviennent des solutions catégorielles gelées. Les duals sont reconstruits depuis les colonnes explicites et leurs coûts carrés par une inversion rationnelle de rang6, puis les sept égalités actives sont toutes vérifiées. Il ne s'agit pas d'une inversion énergétique ni d'un solveur flottant.

La régénération du domaine fini compare intégralement compteurs, profils, classes CP, polynômes Q, racines, rejets et ledger de découverte

    1ca7772be8307f800783f405eafa62c13148a6bfcb76393af9665dace8e2c11b.

Le ledger du contre-audit large vaut

    f87c0265f98c56a05cb142a72ece9c4e75afb41ab93793fa7d210303d2f99b25.

Les commandes supplémentaires de découverte sont historiques et écrivent seulement de nouvelles sorties :

```bash
python3 -B -m experiments.round70_construct.large_profiles --mode pilot --max-seconds 480 --output experiments/round70_construct/large_pilot_v2.json
python3 -B -m experiments.round70_construct.large_profiles --mode band --min-l 100 --max-l 1000 --radius 2 --max-seconds 480 --output experiments/round70_construct/large_band.json
```

Le pilote initial à quatre points précède l'ajout des deux derniers points au code ; il reste une archive contrôlée, sans prétendre être une sortie du script final à six points. Reproduction indépendante des données conservées, sans réécrire archives ni journaux :

```bash
python3 -B -m experiments.round70_construct.check --output /tmp/round70_initial_check.json
python3 -B -m experiments.round70_construct.check_large --output /tmp/round70_large_check.json
```

Le premier PASS dure79,46s ; son rejeu indépendant a duré78,86s et est identique hors elapsed_seconds. Le premier PASS large dure36,19s. Le total observé des deux contre-checks est inférieur à116s, chaque processus et leur somme étant sous540s. Le checker large relit la preuve canonique proofs/pure_line_positive_resultant_obstruction.md uniquement pour son empreinte ; son verdict ne dépend d'aucune vérification racine70 mutable. Sa contrelecture ne relève pas de correction d'énoncé, de portée ni de signe dans l'élimination de t du lemme préparatoire. Le certificat uniforme114+/115+ et la monotonie uniforme ne sont pas reproduits par ce lot de construction.

La bande fournit une direction concrète pour la suite : conjuguer exposition et θ≥0 dans114−, plutôt qu'affirmer Q>0. Le fait que ces1 479racines échouent ne prouve pas que toutes les autres échouent.114−, le raccord énergétique global et l'objectif majeur restent ouverts.
