# Revue contradictoire du calcul et de la preuve générale

10 octobre 2026. Relecture indépendante par l'agent chargé de l'énumération,
sans modification de `proofs/integer_matrix_extrema.md`.

## Calcul fini

Le certificat couvre 288 925 matrices pour n7…12, sans restriction sur les
marges ni exclusion des blocs vides. La paramétrisation indépendante par
séparateurs est bijective avec les neuf entrées non négatives. La positivité
utilise les **sept** mineurs principaux, et non seulement les trois mineurs
dominants. Ces derniers suffiraient pour la positivité stricte mais pas pour
la positivité semi-définie requise ici.

La séparation est rigoureuse : toutes les matrices hors classes archivées
ont une valeur propre maximale strictement supérieure au séparateur. Les
classes restantes ont exactement la même racine algébrique, identifiée par
leur polynôme caractéristique, la division exacte et les encadrements. La
canonisation traite séparément permutations de lignes, colonnes et transposition.

L'audit rejette treize altérations : cas ou type manquant, blocs vides retirés,
domaine modifié, séparateur flottant, fausse racine, polynôme ou matrice altérés,
type dupliqué et compteurs inexacts. Il contrôle également les 6 435 matrices
distinctes de n7 et la présence des matrices à une seule entrée non nulle.
Ces tests détectent des régressions ciblées ; leur rôle ne remplace pas
l'argument mathématique de couverture.

## Deux parités cubiques, section 5 de la preuve

Aucune erreur bloquante trouvée dans la version relue. Les identités suivantes
ont été recalculées manuellement, indépendamment de l'énumération.

- Pour C₁, les marges sont `(2h+1,2h,2h)` et le polynôme caractéristique est
  `z³−z²−(3h²+2)z−(2h³−h²−4h−1)`. Pour C₂, les marges sont
  `(2h+1,2h+2,2h+2)` et le polynôme est
  `z³−z²−(3h²+4h+2)z−(2h³+3h²−1)`.
- Dans la première parité, la réduction modulo l'équation quadratique de β
  donne exactement `p_h(β)=4h+1−2β>0`. Dans la seconde, elle donne
  `p_h(β)=2β−4h−3=2δ−1>0`. Les bornes respectives
  `1/3<δ<1/2` et `2/3<δ<3/4` suivent par signes aux extrémités et
  monotonie de leurs quadratiques, pour les plages h annoncées.
- Les dérivées cubiques sont positives et croissantes au-dessus de q.
  Comme λ>q et p_h(λ)=0, les signes précédents impliquent λ<β.
  Les carrés β² restent strictement sous les seuils de marges non équilibrées.
  Cet ordre justifie l'exclusion globale des mauvaises marges avant d'appliquer
  la compression qui impose la case singleton a=0.
- Après permutations **indépendantes** des deux lignes et des deux colonnes
  restantes, les écarts entiers x,y sont non négatifs. La case d du bloc
  restant est non négative. Les marges donnent exactement
  `(A+Aᵀ)/2=C+((x+y)/2)D+dL`, y compris lorsque A est non symétrique.
- Les différences des équations de Perron donnent v₀>v₁>v₂ pour C₁ et
  v₀<v₁<v₂ pour C₂. Ainsi `vᵀDv=2(v₀−v₂)(v₁−v₂)>0` et
  `vᵀLv=(v₁−v₂)²>0`. Le quotient vᵀAv/(vᵀv) est une borne inférieure
  de la norme opérateur même pour A non symétrique. L'inégalité est stricte
  dès que x+y>0 ou d>0 : l'unicité à permutations près est justifiée.

Le cas C₁,h=1 reste connexe malgré une arête nulle, donc son vecteur de
Perron est strictement positif. C₂,h=0 est explicitement traité séparément
par le cas des chemins ; l'argument de section 5.2 n'est pas utilisé hors de
sa plage q≥3. Les familles quadratiques et le cas divisible complètent bien
toutes les sommes n positives pour m=3.

Cette revue valide l'argument analytique présenté ; elle n'est pas une
formalisation compilée, ni un audit d'antériorité. Les listes exhaustives de
types n7…12 sont certifiées séparément. Pour n13/n14, l'énumération flottante
est seulement une confrontation supplémentaire avec les valeurs analytiques.
