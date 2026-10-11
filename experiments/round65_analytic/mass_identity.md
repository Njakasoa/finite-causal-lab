# Identité de masse et distinctions entières pour196−

Sous le contrat IG/CP/PB des notes64, fixer T=3, huit populations positives,
hard1000 strict et ses égalités de circuits. Écrire p=1/l, q=1/r,
α=a0/l, ρ=b0/r, s=−1. Ces p,q ne sont pas la taille asymptotique.
Les populations donnent p,q,2p−q,2q−p>0, p≤α≤1−2p et2q≤ρ≤1−q.
CO.1–2 et les supports de compagnons donnent a≥1/2 ; hard strict donne a<1.
Le potentiel brut est XV, X>0, avec

    V=(1,1−a²,a,a,1+a−a²).

Conserver un même encodeur/transducteur, action avant observation, label
initial seulement, m états persistants, horloge externe et aucune graine
persistante gratuite. Fixer m,r et la classe CP avant la limite. On étudie
des couplages limites et un point-selle global, pas des noyaux à taille finie.

## La masse dure doit être non négative

Dans l'échelle9pq(p+q), choisir M0 avec θ=masse du cube011=0 et les deux
paramètres doux nuls. Ce choix doit être explicite : un particulier RREF
différent ne représente pas nécessairement θ=0. Les trois variations D
vérifient VᵀDV=0 identiquement. Donc A=VᵀM0V et B=chargeᵀV ne dépendent
pas de ces masses. La stationnarité complète donne

    XMV=3(p+q)charge, XA=3(p+q)B, G:=2B'A−BA'=0.

Les deux variations douces ont (DV)_x=0. Pour la variation dure, la somme
des contributions avant le facteur −3(p+q)(2q−p) est y−2=−(1+a²), d'où

    d_x=(D_hV)_x=3(p+q)(2q−p)(1+a²)>0.

Combiner les équations x et radiale sans inversion donne

    Nθ:=A charge_x−B(M0V)_x=Bθd_x≥0.

Le signe B>0 suit directement des cinq composantes de charge :

    2qα(3−3α−p), 2pq, 2pρ(3−3ρ+q),
    q(α+p)(3−3α−p), p(ρ−q)(3−3ρ+q).

Elles sont positives puisque3−3α−p≥5p>0, ρ−q≥q>0 etρ≤1−q.
Toutes les composantes de V sont positives. Cette preuve n'inverse ni M
ni A et couvre les masses nulles, notamment θ=0.

## L'intégralité change le domaine nécessaire

a0 et k=r−b0 sont des entiers positifs. Les trois branches exhaustives sont

| Branche | Contraintes supplémentaires | Dimension | Cellules |
|---|---|---:|---:|
|a0≥2|α≥2p|4|25 simplexes|
|a0=1, k=1|α=p, ρ=1−q|2|2 triangles|
|a0=1, k≥2|α=p, ρ≤1−2q|3|6 tétraèdres|

Les marges faibles projetées64 s'ajoutent dans chaque branche. Ces domaines
fermés peuvent contenir des profils non CP ; leur sur-couverture suffit.
Le contrôle reconstruit leurs inégalités à partir des masses, vérifie tous
les sommets et la couverture par chaînes de bord orientées.

Pour chaque cellule, le certificat conserve c≤0 tel que G+cNθ>0 sur les
profils physiques et1/2≤a<1. À un point-selle, G=0 etNθ≥0 donnent au
contraire G+cNθ≤0 : contradiction. La positivité vient d'identités exactes
en base Bernstein, pas d'évaluations sur une grille.

La substitution a=(1+τ)/2 donne0≤τ<1. Les polynômes ont degré7 dans les
coordonnées du profil et4 dans τ. Une ancre positive d'indice τ=0 donne la
stricteté sur chaque face physique ; toutes les autres faces ont p,q,2p−q
ou2q−p identiquement nul. Les domaines de dimension2 ou3 sont tirés en
arrière du simplexe4D par répétition d'un sommet, application surjective.
Ainsi les frontières de masses et a=1/2 sont incluses ; a=1 est hors contrat.
