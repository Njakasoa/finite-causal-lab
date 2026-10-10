# Revue indépendante du profil quartique et limite du transport haut

Lot24, 10 octobre2026. Cette note consigne une contre-revue analytique et une
vérification exacte indépendante de la construction initiale. Aucun résultat
bibliographique nouveau ni formalisation compilée n'est revendiqué.

## Contrat et portée

Même contrat que IG et CP : un encodeur et un transducteur communs à toutes
les préparations et politiques adaptatives, label lu uniquement au départ,
action avant observation modulo n, m états persistants avant et après émission,
horloge externe, aucune graine extérieure persistante.

On fixe m=4,T=3,r=1 et q≡2 modulo3. La couche basse0 a masse1 et chaque
sommet bas a degré1/3. La couche haute1 a masse3, chaque sommet bas a degré2/3
et chaque sommet haut a degré1. Toutes ces marges sont imposées PAR COUCHE.
L'énergie considérée est E=min_B delta' L_B^dagger delta ; le coefficient
IG au profil fixé est Phi=(9/512)E, puisque c=3/8.

Les charges basses sont (-10,0,10),(-11,0,11),(-14,0,14), les trois charges
hautes sont nulles. CP donne une graine à q0=44 : dL*=14, donc les degrés bas
de couche0 sont (4,14,24),(3,14,25),(0,14,28), tous compris entre0et44.
Le profil persiste dans la classe modulo3. Il n'est pas équilibré dans chaque
bloc bas. BR exclut donc sa pertinence pour un minimum global sur les profils.
De plus, la même classe contient le profil nul, de constante globale nulle.

## Corps exact et certificat complet

Le paramètre v est l'unique racine dans [3519/1000,3520/1000] de

    P(v)=3529v^4−44064v^3+111168v²−5184v+20736.

Le signe de P aux bornes est opposé et P' est strictement négatif sur cet
intervalle. L'irréductibilité modulo17 garantit que Q[v]/(P) est un corps.
Poser theta=v−3, H=144−18v−v² et

    p=(756−84v)/H, d=−2/v,
    x=(p+d)/2, y=(p−d)/2, z=(1008−189v)/H.

Le vérificateur établit 0<theta<1,0<x<y<z et

    4pz−3p²+3d²=0.

Le potentiel est h_t=(-x_t,0,x_t,0), x_t=x,y,z. La couche0 mélange :

- avec poids1−theta, les six permutations de (-,0,+), de masses1/6 chacune ;
- avec poids theta, les cellules (--+),(++−),(000), de masses1/3 chacune.

La couche1 contient, dans chacun des trois groupes définis par le mode haut,
les trois couples bas (-,+),(0,0),(+,−), de masses1/3 chacun.

Le fichier `quartic_review.json` contient les54cellules, les18masses positives,
le potentiel et un dual complet. Chaque élément du corps est encodé par
quatre chaînes Fraction, coefficients ascendants dans la base(1,v,v²,v³).
Le vérificateur reconstruit les marges et établit exactement

    L_B h=delta,
    A' dual >= Q_e(h),
    b' dual=delta' h,
    B_e[(A' dual)_e−Q_e(h)]=0 pour toute cellule e,

avec Q_e(h)=3 sum_(v∈e)h_v²−(sum_(v∈e)h_v)². Il y a20cellules dualement
tendues. Les signes sont prouvés par évaluations d'intervalles rationnels
sur120bissections, jamais par les flottants utilisés pour choisir une base.
Ces égalités et inégalités prouvent l'optimalité globale sur P, y compris
les faces singulières. Elles ne supposent aucune classification de transport.

L'énergie

    E=(44100−7056v)/H+2/v

annule exactement

    2025E^4−2209761E³+896156307E²−159772253787E+10539100307773.

Modulo2 ce polynôme est X^4+X³+X²+X+1. Il n'a aucune racine dans F2 et n'est
pas divisible par le seul quadratique monique irréductible X²+X+1 ; il est
donc irréductible de degré4. Le vérificateur contrôle plus directement tous
les quadratiques moniques. L'énergie est irrationnelle de degré4.

## Un faux raccourci réfuté exactement

Le transport antitrié de couche1 ci-dessus n'est PAS optimal pour tous
les potentiels 0≤x≤y≤z. Les marges2/3 sont agrégées sur deux groupes hauts ;
imposer1/3 par sommet dans chacun des groupes serait une contrainte ajoutée.

Pour (x,y,z)=(1,2,10), le transport uniforme antitrié a coût292/3. Un
transport concurrent de coût92, strictement inférieur, est le suivant :

- groupe haut du mode1 : couples bas (-,+),(+,−), masses1/2 chacune ;
- chacun des deux autres groupes : couples (-,+),(+,−), masses1/6 chacune,
  couples (-,0),(+,0) avec l'extrémité non nulle dans le mode1, masses1/6,
  et couple(0,0), masse1/3.

Chaque sommet bas garde degré2/3, et chaque sommet haut degré1. Les
covariances des paires(12),(13),(23) sont (-1/3,-1/3,-1), contre
(-2/3,-2/3,-2/3) pour le transport uniforme. Le concurrent améliore le
coût lorsque z(y−x)>xy. Les54poids rationnels et toutes les marges de ce
contre-exemple sont archivés dans le même JSON.

Ce contre-exemple ne remet pas en cause le candidat quartique : son dual
est vérifié directement sur toutes les cellules. Il interdit seulement
la justification par un transport haut antitrié universel.

## Reproduction et recherches bornées

Commande de contre-revue, un seul processus et plafond480secondes :

```bash
python3 -B experiments/round24_asymmetric/review_quartic.py experiments/round24_asymmetric/quartic_review.json
```

La commande régénère le certificat. Le premier échec de programmation
(NameError, variable non liée) est conservé dans `quartic_review_failed_name.log`.
La découverte initiale non antisymétrique se trouve dans `discovery_initial.json`
et reste numérique : aucune irrationalité n'en est déduite.

Une recherche ciblée de transfert utilise m8,T3,r3,q1mod45, avec des blocs
bas et hauts équilibrés à deux charges adjacentes. Un entier j_t définit le
correctif total haut deltaH_t=j_t−4/3 ; la somme des trois j_t vaut4.
Les restes de4−j_t modulo5 et de j_t modulo3 déterminent les multiplicités
basses et hautes, sans altérer les marges de couche. Les six choix archivés
sont (-4,2,6),(-5,4,5),(-10,4,10),(-4,-1,9),(-2,1,5),(0,1,3).
La fermeture n'est déclarée rationnelle qu'avec potentiel et masses
rationnels, égalité inverse et dual sur toutes les orbites. Les échecs de
fermeture ne constituent aucune preuve d'irrationalité ; un transfert au
minimum global IG reste ouvert.

Les six profils de transfert sont finalement tous rationnels, après réduction
exacte des cellules forcées nulles pour deux des supports suggérés. Leur
certificat indépendant est `balanced_verification.json`. Les essais initiaux
contiennent quatre fermetures et deux échecs ; `balanced_refinement.json`
conserve les reprises et ferme exactement les deux cas restants. Chaque
profil a une graine CP vérifiée à q=91. Aucune conclusion générale de
rationalité des profils équilibrés n'en découle.

```bash
python3 -B experiments/round24_asymmetric/balanced_transfer.py experiments/round24_asymmetric/balanced_transfer.json
python3 -B experiments/round24_asymmetric/refine_balanced.py experiments/round24_asymmetric/balanced_refinement.json
python3 -B experiments/round24_asymmetric/verify_balanced.py experiments/round24_asymmetric/balanced_transfer.json experiments/round24_asymmetric/balanced_refinement.json experiments/round24_asymmetric/balanced_verification.json
```

## Unicité du primal quartique

Tout optimum C doit satisfaire deux égalités : son support est contenu
dans les20cellules dualement tendues, et L_Ch=delta. La première découle de
la somme de slacks non négatifs, la seconde de l'égalité dans la formule
variationnelle quadratique, même pour une matrice singulière.

Sur ces20colonnes, les marges ont rang16 et la matrice augmentée par les
contraintes L_Ch=delta a rang20 dans Q[v]/P. Le primal est donc unique.
Les deux cellules supplémentaires tendues, indices7et13 dans l'ordre du
certificat, sont forcément nulles ; les18autres portent les masses décrites.

Le certificat `optimal_rank.json` contient aussi une vérification compacte :
modulo13, v s'évalue en5, racine de P ; aucun dénominateur canonique du
potentiel n'est divisible par13. La matrice augmentée garde rang20 après
cette réduction, ce qui prouve son rang plein dans le corps initial. Le
mineur non nul utilise les lignes

    0,4,12,5,17,18,21,9,10,13,8,29,2,14,24,25,16,19,20,26

avec indexation commençant à zéro, d'abord les24lignes de marge puis les
12contraintes inverses. Commande reproductible :

```bash
python3 -B experiments/round24_asymmetric/optimal_rank.py experiments/round24_asymmetric/quartic_review.json experiments/round24_asymmetric/optimal_rank.json
```
