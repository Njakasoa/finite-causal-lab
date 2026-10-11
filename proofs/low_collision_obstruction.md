# LC50 — obstruction de la collision basse complète

Statut : preuve analytique et certificat rationnel exact reconstruit
indépendamment. Aucune formalisation compilée, rationalité générale ou
nouveauté historique n'est annoncée.

## LC50.1 — Contrat

Conserver IG/CP/PB et les conventions de
[CH](central_hard_stationarity.md) : un encodeur et un transducteur
communs à toutes les préparations et politiques adaptatives, action avant
observation, m états persistants, label initial seulement, horloge externe,
aucune graine persistante extérieure gratuite. Fixer la classe IG et les
paramètres avant la limite. Aucun noyau optimal à horizon fini de la
progression IG n'est construit ici.

Prendre T=3,k=1,l=m−r,c=2l−r>0,h=2r−l>0 et deux modes A identiques avec
un singleton S. Leurs populations entières, dans l'ordre L0,L1,H0,H1, sont

    A=(l−a,a,r−b,b), S=(l−a+s,a−s,r−b−s,b+s), s∈{−1,1}.

Les huit populations sont strictement positives. Poser

    p=1/l, q=1/r, Tsize=p+q,
    α=ap, ρ=bq, αS=α−sp, ρS=ρ+sq,
    f=α−sp/3, g=ρ+sq/3, t1=c/3, t2=h/3.

Tsize distingue ici la taille réciproque de l'horizon T=3. Les coordonnées
brutes A:(0,x,y,y+z), S:(0,u,0,w) satisfont

    x=w=X>z=u=λX>0, 0<λ<1, y=X(1−λ²).

Le support dur est le tétraèdre1000 et les quatre lignes P10. Le support
doux comprend les cubes100,110,101 et les QUATRE lignes10,20,01,11.
Toutes leurs masses peuvent s'annuler. La restriction de triangle est
α+ρS≤1 ; le cas strict demandé est donc inclus.

**Théorème LC50.** Aucun point-selle global du problème canonique complet
ne satisfait ces conditions, pour aucun des deux signes. Les sous-supports
contenus sont inclus en conservant les égalités de potentiel ci-dessus.
Le complément des marques donne la branche1110 haute correspondante.
Les autres motifs, une seule paire dure, les populations absentes et les
frontières des contrastes ne sont pas exclus par ce théorème.

## LC50.2 — Masses et élimination exacte

Les masses sont divisées par tj dans leur couche. Écrire

    v0=6α+3ρ−2sp+sq−3, v2=4ρ+αS−3.

Les huit masses dures sont

| Cellule | Masse |
|---|---|
|cube100|2−2ρ−2αS+θ|
|cube010|2ρ−θ|
|cube001|2αS−θ|
|cube011|θ|
|ligne10|1−ρS−η|
|ligne20|η|
|ligne01|ρS−v0+θ+η|
|ligne11|v0−θ−η|

Les sept masses douces sont

| Cellule | Masse |
|---|---|
|cube100|2−2α−2ρS|
|cube110|2α|
|cube101|2ρS|
|ligne10|1−αS−κ|
|ligne20|κ|
|ligne01|αS−v2+κ|
|ligne11|v2−κ|

Ces tableaux sont la solution générale des marges. Le contrôle indépendant
recalcule les huit comptes catégoriels de chaque couche : rang6 pour
huit colonnes dures, donc deux libertés, et rang6 pour sept colonnes
douces, donc une liberté. θ est la masse cube011, η la masse ligne20
dure, κ la masse ligne20 douce ; leurs directions sont indépendantes.

Avec 0≤ρ,ρS,α,αS≤1, la faisabilité dure équivaut à

    max(0,2ρ+2αS−2,v0−1) ≤ θ ≤ min(2ρ,2αS,v0),
    max(0,v0−θ−ρS) ≤ η ≤ min(1−ρS,v0−θ).

L'élimination de θ laisse quatre comparaisons non triviales :

    v0≥0,
    4α+ρ+sq−1≥0,
    4−6α−ρ+2sp−sq≥0,
    4−4α−3ρ−sq≥0.

Les cinq autres comparaisons sont 2ρ,2αS,2(1−αS),2(1−ρ),1≥0.
La liberté douce est exactement

    max(0,v2−αS) ≤ κ ≤ min(1−αS,v2).

Son élimination donne 0≤v2≤1, soit 3≤4ρ+αS≤4. Le cube doux exige
α+ρS≤1. Aucun choix préalable de κ n'est fait dans la stationnarité.

Les huit populations positives fournissent les quatre contraintes

    α≥max(1,1+s)p, 1−α≥max(1,1−s)p,
    ρ≥max(1,1−s)q, 1−ρ≥max(1,1+s)q.

Le domaine fermé certifié ajoute p,q,2p−q,2q−p≥0 aux sept contraintes
de masses ci-dessus, soit quinze demi-espaces en(α,ρ,p,q). Il est exactement
la projection des contraintes de masses sous ces bornes de populations.
Les conditions physiques p,q,2p−q,2q−p>0 sont gardées pour la stricte
positivité finale. L'intégralité et la réalisation CP ne sont pas affirmées
pour tous les points de cette relaxation.

Le domaine s=−1 possède21 sommets et35 simplexes ; celui s=+1 possède
6 sommets et2 simplexes. L'énumération indépendante complète des sommets
et les chaînes de bords orientées vérifient154 faces et282 chaînes.

Une confirmation de l'élimination est disponible sans géométrie : à la
borne supérieure de κ, soit κ=v2 et la masse ligne11 est nulle, soit
κ=1−αS et la masse ligne10 est nulle. On retrouve les supports affines
p10/A<B ou p01/A<B. Cela compare la faisabilité des marges ; cela ne
transfère pas leur stationnarité hors collision.

## LC50.3 — Projection de collision et stationnarité sans division

Noter v=(x,y,z,u,w), aλ=(1,1−λ²,λ,λ,1), W={u=z,w=x},
et Φ=x(y−x)+z² sur W. La matrice physique M et le vecteur b5 sont
ceux de CH.4, avec les masses de LC50.2. Le modèle indépendant reconstruit
3G−Σe Be se seᵀ par la somme des différences de paires de chaque cellule,
puis soustrait les projections de jauges et de type. Le constructeur
reconstruit directement les comptes catégoriels et les produits se seᵀ.
Leurs25 entrées de matrice et5 entrées linéaires coïncident exactement.

Poser Ksize=9pqTsize>0 et utiliser les polynômes

    Mhat=Ksize M, bhat=3pq b5,
    A(λ)=aλᵀ Mhat(0,0,0) aλ,
    B(λ)=3Tsize bhat·aλ=Ksize b5·aλ.

Les directions η et κ disparaissent sur tout W. La direction θ y vaut
−2τ QΦ avec τ=3Tsize(2q−p)>0. Comme Φ(aλ)=0 pour tout λ, les trois
directions de masses disparaissent de A et de sa dérivée sur la courbe.
Il s'agit d'identités polynomiales, vérifiées séparément pour les deux
signes. κ reste présent dans la matrice complète ; une projection
fixant ν=u/X avant λ=z/X n'est pas utilisée.

Pour le couplage physique fixé, la stationnarité complète Mv=b5 donne,
en prenant les produits par aλ et aλ′,

    X A=B, X A′=2B′.

Par conséquent C=2B′A−BA′=0, sans diviser par A. Les degrés en λ de
A,B,C sont au plus4,2,4 ; le terme potentiel de degré5 de C s'annule.

La matrice physique complète représente la forme positive semi-définie
L_B sur le potentiel projeté dans l'espace énergétique, comme en CH.4 ;
[IG.3](integer_gap_limit.md) donne explicitement la somme de carrés
Σe Be Σi<j(vi−vj)² avec Be≥0.
Ainsi A≥0 : l'identité d'indépendance des masses permet d'évaluer A avec
la matrice du couplage admissible, même si M(0,0,0) n'est pas admissible.
Puis X>0 et XA=B donnent B≥0. Cette justification n'exige ni A>0,
ni une matrice inversible. Si A=0, alors B=0 et les relations restent valables.

## LC50.4 — La borne de singleton donne le signe opposé

Les bornes universelles [CO](global_contrast_order.md) et
[ST.1](singleton_stationarity_bounds.md) donnent

    X≤1/2,
    λX≥1/2−λX−cX(1−λ)/(3l).

Poser

    Dλ=2λ+c(1−λ)/(3l),
    Dnum=3qDλ=(2q−p)+(4q+p)λ,
    Q=2Dnum B−3qA,
    J=3qλ C−2B(1−λ)² Q.

ST impose 2DλX≥1. Avec X≤1/2 on obtient Dλ≥1, donc

    λ≥(p+q)/(p+4q)>1/3,

où la dernière inégalité équivaut à2p−q>0. Ainsi toute selle de la
branche appartient à l'intervalle ouvert(1/3,1) utilisé par le certificat.

La relation XA=B donne directement

    Q=3qA(2DλX−1)≥0.

Avec C=0 et B≥0, on a J≤0. Si A=B=0, alors Q=J=0 ; cette éventualité
singulière est donc également incompatible avec la stricte positivité
ci-dessous. Aucune inversion, division par amplitude d'adjugée ou
positivité stricte de la matrice n'est requise.

## LC50.5 — Certificat exact de J/Tsize>0

La division par le facteur strictement positif Tsize est exacte. Le
polynôme J/Tsize a degré8 dans les paramètres(α,ρ,p,q) et degré8 en λ.
Sur chaque simplexe à cinq sommets, utiliser les coordonnées barycentriques
β0,…,β4 et λ=(1+2t)/3 avec t∈(0,1). Le certificat emploie le produit
de la base de Bernstein du simplexe de degré8 et de celle de l'intervalle
de degré8 :4455 coefficients par carte,164835 au total.

Le constructeur compte les catégories ; le checker reconstruit la forme
depuis les différences de paires, recalcule les coefficients par additions
de Pascal directes, développe la base inverse et compare les37
enregistrements aux archives du constructeur, notamment les empreintes
canoniques des listes complètes. Les normalisations sont positives ;
le facteur de conversion commun de la base est11289600. Trente-sept
évaluations rationnelles au centre barycentrique et àλ=2/3 vérifient
indépendamment les échelles.

On trouve132683 coefficients positifs et32152 nuls, aucun négatif. Le
checker examine les31 faces paramétriques non vides de chaque carte,
soit1147 faces. Dans chacune des37 cartes, l'unique face nulle maximale
est contenue dans p=q=0. Elle est exclue par les tailles physiques positives.
Toutes les fonctions de Bernstein de l'intervalle sont strictement
positives pour t∈(0,1). Il en résulte

    J/Tsize>0 sur chaque point physique du domaine, donc J>0.

Cela contredit LC50.4 et prouve le théorème, y compris les masses nulles,
le bord α+ρS=1 et les matrices singulières.

Le contrôle indépendant PASS vérifie164835 coefficients,1147 faces
paramétriques,37 évaluations exactes,44 identités de projection et32
identités marginales. Il rejette22 mutations du certificat ; l'audit
de réduction et de géométrie en rejette5 autres. Empreinte canonique :

    bb5224a35a656c36812d0cd538a93df64d4badb3f0e547d720a95d03c1605259

## LC50.6 — Échecs, reproduction et portée

Le test du signe pur C/T échoue sur les domaines continus, même avec la
borne de λ seule. Le diagnostic asymptotique explique pourquoi les essais
entiers limités ne suffisent pas : l=r=1000,a=1,b=999,s=−1,λ=17/50
donne C/Tsize<0 avec des masses toutes positives. Ce potentiel viole
cependant ST, qui demande λ≥2/5 ; ce n'est pas une selle physique ni
un contre-exemple IG. Les paramètres, masses et valeurs exactes sont
conservés dans asymptotic_probe.json. Les échecs de coefficients du
constructeur sont aussi conservés ; ils ont motivé l'utilisation de Q
dans la combinaison J, déjà employée pour le triangle haut par CU38.

Reproduction séquentielle depuis la racine :

```sh
python3 -B experiments/round50_collision/domain.py --output /tmp/lc50_domains.json
python3 -B experiments/round50_collision/check_reduction.py --output /tmp/lc50_reduction.json
python3 -B experiments/round50_collision/check.py --output /tmp/lc50_verification.json
python3 -B experiments/round50_collision/check.py --baseline
```

Le premier fichier régénéré doit être comparé aux domaines archivés en
ignorant sa seule durée de calcul. Les autres contrôles consomment le
domaine gelé et ne modifient aucun lot historique. Bibliothèque standard
et Fraction seulement ; un calcul à la fois, alarme530s par expérience.
Le constructeur racine, les dépendances et tous les fichiers propres sont
inventoriés dans le manifeste. LC50 ferme ce support complet sous son
contrat ; le raccord du catalogue et la rationalité globale demandent
des arguments distincts.
