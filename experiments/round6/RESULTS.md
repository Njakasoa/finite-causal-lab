# Un simulateur pour toutes les préparations — sixième boucle

10 octobre 2026. Constructions rationnelles déterministes, bibliothèque
standard, un processus de calcul ; chaque commande est limitée à 120 secondes.
Cette boucle change explicitement le contrat d'initialisation.

## Interface informée

La préparation est un label i. La cible est le mot constant i^T. Un encodeur
fixé E(s|i) reçoit i et choisit l'état initial parmi m états ; seuls cet état
et l'horloge externe sont ensuite disponibles au simulateur. Les noyaux sont
**les mêmes pour toutes les préparations**. Aucun accès ultérieur à i, aux
anciennes sorties ou à une graine persistante supplémentaire n'est permis.

L'action unique 0 précède chaque observation. Les T partitions incluent celle
du code initial f_0(i), puis celles utilisées après les émissions successives.
Dans un bloc, le noyau tire un label, l'émet et rejoint son bloc de la partition
suivante. L'état final est fixé à zéro. Toutes les lignes sont normalisées,
y compris celles inaccessibles pour une préparation donnée.

Pour chaque i, le succès est Q_i(i^T), produit de ses T probabilités utiles.
La TV contre la cible déterministe vaut 1-Q_i(i^T) ; l'erreur robuste est
donc `1-min_i Q_i(i^T)`. L'encodeur compte dans l'interface, sa sortie compte
dans la mémoire. Ce problème diffère d'une préparation moyenne p connue du
concepteur avec un état initial indépendant du label.

## Cycles rationnels

Écrire n=mq+r et L=r(q+1). Lorsque n divise T*L, prendre aux coupures t les
L labels consécutifs tL,...,(t+1)L-1 modulo n comme grands blocs, et émettre
uniformément dans chaque bloc. Chaque label appartient D=T*L/n fois à un
grand bloc ; son succès est `q^(-(T-D))*(q+1)^(-D)`.

| n | m | T | Succès par préparation | Erreur robuste |
|---:|---:|---:|---|---|
| 4 | 3 | 2 | 1/2 | 1/2 |
| 3 | 2 | 3 | 1/4 | 3/4 |
| 5 | 2 | 5 | 1/108 | 107/108 |

Le certificat contient l'encodeur, toutes les partitions et tous les noyaux
clairsemés. Le vérificateur reconstruit séparément la loi **complète** de chaque
préparation, calcule directement sa distance L1, puis prend la pire. Il
vérifie les conditions arithmétiques d'égalité avec la borne entropique.
Le calcul fini ne prouve pas la borne universelle sur tous les simulateurs ;
cette implication dépend de la preuve analytique avec encodeur informé.

## Contrôle adaptatif vérifié

Pour n=3,m=2,T=3, les actions et observations sont 0,1,2. À chaque tour,
y=(proposition+action) mod 3 ; la cible répond y=(i+action) mod 3, dès le
premier tour. Les transitions internes restent celles du noyau sur propositions.
Le même encodeur et les mêmes noyaux contrôlés sont utilisés pour chaque i.

Une DP indépendante sur masses sous-normalisées calcule le minimum et le
maximum sur toutes les politiques déterministes. Elle visite 820 nœuds pour
chaque préparation et trouve **min=max=3/4**. Elle ne réutilise pas la DP du
dépôt et ne normalise pas séparément les branches.

Pour les politiques randomisées, l'égalité repose en plus sur l'identité
causale suivante : sur chaque transcript compatible avec la cible préparée i,
la masse du simulateur est exactement Q_i(i^T) fois celle de la cible, puisque
les facteurs de la politique sont communs. La masse totale compatible est
donc Q_i(i^T), indépendamment de la randomisation. La DP seule ne transforme
pas une égalité des minima déterministes en théorème général sur les minima
randomisés.

## Hors divisibilité : n=3,m=2,T=2

Les partitions `{0,1}|{2}` puis `{0}|{1,2}`, avec biais a pour0 au premier
bloc et b pour1 au deuxième, donnent les succès `(a,(1-a)b,1-b)`.
Si leur minimum est z, a>=z et b<=1-z impliquent `z<=(1-z)^2`.
Le meilleur succès est donc `z=(3-sqrt(5))/2`, atteint avec a=z,b=1-z.
Pour deux partitions identiques, la moyenne géométrique des deux succès
concurrents est au plus1/4 ; toutes les suites de deux paires se réduisent
à ces deux motifs, par renommage. La portée globale de cette conclusion
dépend de la réduction analytique aux partitions informées.

Le témoin **a=3/8,b=5/8** est entièrement rationnel : succès
`(3/8,25/64,3/8)`, erreur robuste **5/8**. Une bissection rationnelle de
`z^2-3z+1` archive un encadrement à80bits de l'optimum réel. La vérification
`upper(z)^3 < 1/16` établit l'écart strict avec la borne entropique
`success <= 2^(-4/3)` dans ce cas non divisible. Aucun solveur flottant n'est
nécessaire à cette exploration ; le cas a été réduit algébriquement.

## Reproduction et portée

```bash
python3 -B certificates/robust_preparations.py experiments/round6/certificate.json
python3 -B -m experiments.round6.reproduce
```

Le vérificateur n'importe ni `src` ni le générateur. Il certifie quatre
modèles, quinze lois de préparation et trois calculs contrôlés. La reproduction
contrôle les empreintes archivées, régénère le certificat dans un dossier
temporaire et compare ses octets, sans réécriture par défaut. `--report PATH`
est requis pour créer ou actualiser le manifeste.

Nouveauté et priorité non établies ; aucune formalisation compilée. Les
preuves analytiques de capacité et de réduction sont séparées de ces calculs.

## Contre-exemple avec graine commune extérieure

Un certificat séparé, `shared_seed_certificate.json`, autorise une graine
uniforme à trois valeurs, indépendante de la préparation et accessible au
simulateur pendant les trois tours. Pour chaque graine, deux labels sont
retenus et stockés exactement dans deux états ; les trois rotations excluent
chacune un label différent. L'encodeur dépend de i et de la graine. Les noyaux
conditionnels sont fixes pendant les trois tours.

Le vérificateur reconstruit les trois lois conditionnelles puis les mélange
avec les poids1/3. Pour chaque préparation, le succès vaut **2/3**, contre
le benchmark privé **1/4** ; l'erreur robuste vaut **1/3**. La graine n'est
pas retirée et redessinée à chaque émission : elle est persistante.
Ce contre-exemple est **hors de la classe principale à deux états privés**.
Il utilise deux états conditionnels et une ressource externe à trois valeurs,
soit jusqu'à six configurations persistantes conjointes. Aucun caractère
gratuit ni besoin minimal de six états n'est affirmé.

```bash
python3 -B certificates/robust_preparations.py --shared-seed experiments/round6/shared_seed_certificate.json
```

La reproduction inclut cet artefact, avec le compteur séparé
`shared_seed_counterexamples=1` ; il n'augmente pas les quatre modèles de la
classe principale. L'optimalité du benchmark privé reste analytique.

## Deux tours et certificats spectraux

Le complément `spectral_certificate.json` traite deux nouveaux encodeurs
informés, sans graine extérieure. Pour deux partitions P,Q, la matrice entière
A compte les labels dans chaque intersection P_a∩Q_b. Le théorème analytique
en cours d'intégration relie le meilleur succès pour ces partitions à
`1/||A||_2^2`. Le vérificateur ci-dessous contrôle les constructions et les
identités matricielles ; il ne prouve pas l'optimisation sur tous les graphes.

Pour n=8,m=5,T=2, prendre deux chemins à quatre arêtes orientés en sens
opposés. Avec `B=[[1,0],[1,1],[0,1]]`, on obtient `A=diag(B,Bᵀ)`.
Le vecteur droit positif v=(1,1,1,2,1) vérifie
`Av=(1,2,1,3,3)` et `AᵀAv=3v`. La matrice
`diag(v)^(-1) AᵀA diag(v)` a toutes ses sommes de lignes égales à3 : sa norme
infinie borne le rayon spectral, et le vecteur propre atteint cette borne.
Ainsi `||A||_2²=3` exactement.

Pour le label correspondant à l'arête(a,b), les probabilités sont
`x_i=v_b/(Av)_a`, puis `y_i=(Av)_a/(3v_b)`. Chaque ligne est normalisée et
chaque produit vaut1/3. Le vérificateur reconstruit les **huit lois complètes**,
le code initial et les mises à jour ; toutes les TV valent2/3. Le succès1/3
dépasse le benchmark statique1/4. La portée universelle de ce benchmark et
de l'optimalité globale des chemins dépend des preuves analytiques séparées.

Bonus n=5,m=3,T=2 : le chemin à cinq arêtes donne
`A=[[1,0,0],[1,1,0],[0,1,1]]` et le polynôme caractéristique du Gram
`z³−5z²+6z−1`. Sa plus grande racine est encadrée rationnellement à80bits :
le quotient de Rayleigh du vecteur constant vaut3, la somme de ligne maximale
vaut4 et le polynôme croît strictement sur[3,4]. Son inverse encadre le succès
optimal pour cette partition. Un vecteur rationnel
`v=(2247000,2802009,1247000)` produit un modèle normalisé de succès minimal
**1000/3247**. Ses cinq lois sont aussi reconstruites exactement.

```bash
python3 -B certificates/robust_spectral.py experiments/round6/spectral_certificate.json
```

Le vérificateur réutilise seulement le lecteur de lois de l'autre vérificateur
indépendant ; il n'importe ni `src` ni les générateurs. La reproduction archive
les deux modèles et treize lois supplémentaires avec les compteurs séparés
`spectral_models=2` et `spectral_preparation_laws_verified=13`.
