# Substitution du résultant114− et échec de positivité brute

Statut : identités exactes à partir du quotient gelé69, aucune exclusion
énergétique nouvelle. Le domaine est celui de integer_reduction.md.

`reduce_quotient.py` lit seulement resultants.json du jalon69. Il développe
exactement α=p,ρ=1−kq par la formule du binôme, puis p=zq avec z=r/l.
Le quotient Q a un facteur pq pour chaque k=1,2,3,4. Pour k=2,3,
Q/(pq) a degrés au plus(5,6,4) en(p,q,a), degré total(p,q) au plus8.
Après p=zq, le facteur q⁶ laisse un polynôme de degrés au plus
(6,4,4) en(z,q,a). Les coefficients complets sont archivés dans
quotient_reduction.json ; aucune reconstruction flottante n'intervient.

À q=0 et a=1, les deux polynômes résiduels se factorisent exactement :

    k=2 : 2z(z−1)(10z³−93z²+171z−23),
    k=3 : 2z(3z−4)(4z³−39z²+81z−11).

Leurs facteurs cubiques sont strictement positifs sur les segments
z∈[7/8,2] et z∈[5/4,2], respectivement ; le checker vérifie leurs quatre
coefficients Bernstein stricts. Ainsi le signe limite est négatif sur
7/8≤z<1 pour k=2, et5/4≤z<4/3 pour k=3. Les facteurs p,q n'annulent
pas ce changement de signe à proximité du domaine physique.

Deux contre-exemples rationnels explicites sur la relaxation marginale,
avec un angle strictement inférieur à1, sont également vérifiés :

| k | (α,ρ,p,q,a) | Q |
|---|---|---|
|2|(7/800,49/50,7/800,1/100,999/1000)|−571489099441225565607/163840000000000000000000000000000|
|3|(5/2432,605/608,5/2432,1/608,999999/1000000)|−38352115976655198934798991824923/431435433031506327569956864000000000000000000000|

Les deux ont U=8p−(3k+1)q=0 et des intervalles marginaux non vides,
mais l=1/p n'est pas entier. Ils ne sont pas des contre-exemples IG,
ni des racines stationnaires, ni des potentiels exposants. Ils empêchent
seulement de prétendre Q>0 sur tout le domaine marginal relaxé.
Les frontières de masses ont été conservées dans ce diagnostic.

Le lemme NR70 fournit une autre coordonnée normale de signe contrôlé.
Il ne transforme pas ces échecs en une exclusion. Aucune recherche de
nouveaux profils CP ou de racines stationnaires n'est effectuée ici.
