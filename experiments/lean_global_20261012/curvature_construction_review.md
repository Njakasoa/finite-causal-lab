# Revue de construction : courbure globale et majorant de norme

Revue par l’auteur de la formalisation, pas une revue indépendante. Ce fichier
explique les interfaces et les constantes ; l’attestation formelle repose sur
le rejeu complet et l’audit d’axiomes, pas sur cette note.

## Domaine et quantificateurs

`unitDomain` contient trois fonctions indépendantes x_t:Fin16→ℝ, chacune
non négative et de somme des cubes 1. Il inclut les vecteurs ayant des
coordonnées nulles. La variable du simplexe du manuscrit est p_ti=x_ti³.
`normalizedReference t` est y_ti=(6+10t³)^(-1/3)t^σ_ti, σ=highIndicator.
Les lemmes de courbure supposent explicitement 1≤t≤7/6, la non-négativité
de toutes les 4096cellules de A, et A_e≥a sur chaque cellule centrale.
Le théorème de courbure demande a≥0. Le support de A peut contenir des
cellules supplémentaires non centrales : leurs défauts AM–GM sont non négatifs.

Le contrôle local demande seulement 0≤z≤4. Les bornes y³≥1/32 et x³≤1
prouvent cette condition pour z=x/y. La positivité n’est requise que pour y.
La stationnarité scalaire n’est pas supposée dans le lemme général de courbure.

## Calcul de la constante de courbure

Le défaut AM–GM est au moins la somme des trois différences cubiques au
carré divisée par 2304. Chaque paire de modes a une complétion centrale :
haut 6 si les deux indices sont bas, bas 0 sinon. Les trois lemmes de paires
prouvent le contrôle de chaque différence entre modes par Q. Une paire du
même mode utilise un autre mode, donnant le facteur 4. La variance pondérée
avec w=y³, somme 3 et moyenne pondérée de α=(x/y)³−1 nulle, donne
Σ(wα)²≤192Q. Enfin ∏y≥1/32 donne le dénominateur
32·2304·192=14155776. La preuve affaiblit à83165184=16·16²·9·48·47,
exactement celui du manuscrit. Aucun recours à une dérivée au bord.

## Tangente exacte et résidu

Pour tout tenseur de couches central équilibré B, sans symétrie imposée,
les masses sont 2q−10 et 14q+20. Elles donnent G_B(y)=λ_q au paramètre
scalaire construit. Les marges pondérées donnent exactement

  g_ti=(t−t²)δ_ti/[3(t^σ_ti)³],
  δ_ti=margin(B,0,t,i)−relaxedDegree(q,t,i).

Le terme constant λ_q/3 de chaque coefficient disparaît carΣ(x³−y³)=0.
Les hypothèses 0<q,1≤t≤2,t−1≤1/q,0≤R,|δ|≤R suffisent à prouver
|g|≤2R/(3q). Le paramètre scalaire satisfait toutes ces hypothèses dès q≥6.
La complétion du carré est point par point ; la vraie norme est atteinte
sur `unitDomain`, donc la borne porte sur son maximum intégral, sans
restriction à des vecteurs symétriques ou intérieurs.

## Raccord au tenseur entier effectif

`exists_uniform_rounded_tensor` construit, pour chaque naturel q≥7200,
un tenseur A et ses couches B avec masse16q+10, cellules naturelles,
non-négativité, support central, marges totales q/q+1, chaque cellule permise
≥q/7200 et|δ|<2880. `merged_central_lower` prouve que les cellules
fusionnées satisfont la minoration requise, même en présence de deux couches.
Ces propriétés sont déduites dans `integer_norm_gap_upper`, dont l’unique
hypothèse d’entrée est 7200≤q. Pas de congruence ni de découverte numérique.

Avec R=2880 et M=1800, la complétion du carré donne exactement

  0≤M_q−λ_q≤C0/q³,
  C0=64M·16²·48²·47·R²=26488523603312640000.

Cette constante grossière est celle du manuscrit ; il n’est pas affirmé
qu’elle soit optimale. La borne concerne tous les q≥7200. La limite fine
le long de q≡7mod45 n’est pas une conséquence déjà formalisée de cette borne.

## Obligations qui restent ouvertes

La stabilité de tous les quasi-minimiseurs, leur centralité/équilibrage
éventuels et la finitude de leurs profils ne sont pas supposées pour le
majorant. Elles restent à démontrer. Le contrôle des maximiseurs pour un
couplage limite strictement positif peut ensuite réutiliser la courbure.
Les estimations de dérivées et de Taylor uniformes, la compacité/extraction,
la minoration variationnelle, la récupération et la limite tensorielle
complète restent ouvertes, ainsi que le raccord causal et le rattrapage
historique. Aucun résultat de nouveauté, publication, commit ou changement
du manuscrit/PDF n’est produit par ce jalon.
