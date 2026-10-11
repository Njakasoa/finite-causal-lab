# Élimination exacte de la masse douce libre

Variables : α=a/l,ρ=b/r,αS=α−s/l,ρS=ρ+s/r. On suppose les huit
populations positives et les deux nombres de couches positifs. Le contrôle
symbolique accepte aussi les frontières de poids nuls. Chaque poids doux
normalisé de SC51 s'écrit Ai+ki φ, avec Ai affine en(α,ρ,s/l,s/r).

La condition Ai+ki φ≥0 impose φ≥−Ai/ki si ki>0 et φ≤−Ai/ki si ki<0.
Il existe donc φ si et seulement si Ai≥0 pour les ki=0, et
Ai/ki−Aj/kj≥0 pour chaque paire ki>0,kj<0. Les deux ensembles sont
non vides dans chacune des quatre cartes. Cette élimination est exacte,
y compris lorsque l'intervalle admissible se réduit à un point.
`eliminate_soft_mass.py` reconstruit ces combinaisons à partir des lignes
rationnelles de SC51 et les réduit par facteurs positifs entiers.

Sous les bornes de populations 0≤α,ρ,αS,ρS≤1, les seules contraintes
supplémentaires douces sont :

| Carte | Inégalités nécessaires et suffisantes |
|---|---|
|78| α+ρS≤1 ; α+2ρ+ρS≥2 |
|79| α+ρS≥1 ; ρ≥1/2 ; α+2ρ+ρS≤3 |
|218| α+ρS≤1 ; ρ≤1/2 ; α+2ρ+ρS≥1 |
|219| α+ρS≥1 ; α+2ρ+ρS≤2 |

Pour78, les deux contraintes impliquent ρ≥1/2. Pour219, elles impliquent
ρ≤1/2. Elles ne prouvent ni la faisabilité des poids durs ni la stationnarité
énergétique. La borne supérieure de79 découle aussi de certaines contraintes
dures, mais elle est conservée ici pour décrire exactement la couche douce.

## Erreur détectée et conservée

Le premier domaine proposé pour78 retenait seulement ρ≥1/2 etα+ρS≤1,
omettant α+2ρ+ρS≥2. Il était une relaxation, pas une description équivalente.
Le contrôle fini trouve quatre faux positifs, de paramètres(l,r,a,b,s)
(11,16,3,9,−1),(13,9,4,5,−1),(6,7,1,4,−1),(5,7,1,4,−1).
Leurs poids durs sont admissibles, mais aucun choix de φ ne rend tous les
poids doux non négatifs. La sortie initiale reste dans facet_verification.json.

Avec la correction, l'audit des contraintes dures et douces concorde sur
les480cartes. Cette concordance finie ne remplace pas l'élimination analytique
ci-dessus ; inversement, l'élimination ne prouve aucune exclusion énergétique.
