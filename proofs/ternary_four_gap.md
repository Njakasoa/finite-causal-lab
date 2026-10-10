# Trois états, quatre tours : coefficient de l’écart pour n=3q+1

Statut : preuve analytique, constructions rationnelles et vérifications
finies distinctes. Dépendances : ES, EL, IG et AC ; construction détaillée
dans `ternary_four_construction.md`. Aucune formalisation compilée,
aucune nouveauté établie ; voir `../literature/round18.md`.

## TF.1 — Énoncé et contrat

UN encodeur et UN transducteur servent TOUTES les préparations et politiques
adaptatives. Le label i n’est disponible qu’à l’initialisation ; action u
avant observation i+u modulo n ; trois états persistants, temps externe,
aucune graine persistante extérieure. T=4, n=3q+1. M_q est le minimum
entier de la norme multilinéaire l4 ; succès robuste optimal s_q=M_q^(−4).
λ_q est la relaxation GH à marges entières.

Dans chaque classe modulo4,

| q modulo4 | limite de q³(M_q−λ_q) |
|---|---|
| 0 | 16/2025 |
| 1 | 0 |
| 2 | 16/2025 |
| 3 | 64/10125 |

Dans la classe1, GH est atteint exactement. Dans chaque autre classe,
q⁴(1−s_q/λ_q^(−4)) et q⁸(λ_q^(−4)−s_q) tendent vers quatre fois la
constante affichée. Aucune valeur exacte à q fini ni classification
complète des calendriers optimaux à q fini n’est annoncée.

## TF.2 — Minoration de tous les profils admissibles

Le régime GH est stabilisé k=1 dès q≥2, puisque 1<4(q+1)/(3q+1)<2.
Pour q=1 la couche inférieure a masse0 ; l’atteinte exacte est vérifiée
séparément par la graine. Ici h=1,l=2,a=2q−2,b=q+3,c=4/15,
d*_L=3(q−1)/4,d*_H=(q−1)/2. Dans P les masses des couches1 et2 sont2 et1,
et les degrés de couche1 sont (3/4,3/4,1/2) dans chaque mode.

Pour q≡0, écrire δ_bas=z−1/4 et δ_haut=w−1/2. Par mode,
z0+z1+w=1 ; globalement Σw=2. L’identité exacte

    ||δ||² = 5/2 + Σ_(toutes les 12 coordonnées entières) j(j−1)

donne N≥5/2. Égalité si tous ces entiers sont0 ou1 : deux modes A
ont δ=(−1/4,−1/4,1/2), deux modes B ont δ=(3/4,−1/4,−1/2), à échanges
des modes et des deux bas près. Le profil fractionnaire de q≡2 est
l’opposé de celui de q≡0 ; la négation préserve les contraintes linéaires,
donc donne la même borne sur tous les profils et des minimiseurs opposés.
Leurs réalisations entières seront établies séparément par les graines.

Pour q≡3, écrire δ_bas=z−1/2, δ_haut=w. On a z0+z1+w=1 et Σw=0, puis

    ||δ||² = 2 + Σ_(toutes les 12 coordonnées entières) j(j−1) ≥2.

Égalité impose w=0 partout et un bas de chaque signe dans chaque mode.

Dans les classes paires, AC donne D=2·(1/4)(3/4)+(1/2)(1/2)=5/8.
Dans la classe3, D=2·(1/2)(1/2)+0=1/2. Les bornes AC.2 sont strictement
croissantes pour N≥5/2 ou N≥2 respectivement. À ces minima, elles valent
16/2025 et64/10125. Ces minorations couvrent tous les profils, sans borne
sur leurs coordonnées. ES/EL et la minoration IG les transfèrent aux
liminf des optima globaux, sans supposer leurs marges a priori.

Pour q≡1, les deux degrés relaxés sont entiers ; le critère GH donne
l’atteinte exacte dans le régime stabilisé. La graine q1 traite le petit cas.

## TF.3 — Atteinte et passage à la limite

La construction associée donne, dans chaque classe non nulle, B rationnel
avec les degrés de chaque couche prescrits et L_Bδ=(15/4)δ. Les lois
exactes de Σ_cellδ atteignent les variances minimales de AC :

- classes paires, couche1 : −1/4 de masse3/2 et3/4 de masse1/2
  (signes inversés en classe2) ; couche2 : ±1/2 de masse1/2 chacune ;
- classe3, couche1 : ±1/2 de masse1 chacune ; couche2 :0 de masse1.

Alors Φ(B,δ)=c²N/[6·(15/4)] est exactement la borne inférieure.
Les graines A_s pour q=1,2,3,4 et l’incrément H de période4 établissent
la faisabilité entière des profils dans chaque classe jusqu’à l’infini.

Pour éviter tout passage injustifié à un inverse singulier, fixer ε>0
rationnel et poser B_ε=(1−ε)B+εB0. Choisir D entier, multiple de4,
tel que DB_ε soit entier ; écrire q−q_s=uD+4t avec0≤4t<D.
Le tenseur A_s+uDB_ε+tH a le profil δ et les marges requises pour tout
q assez grand de cette classe ; normalisé par q, il tend vers B_ε.
La récupération connectée de IG donne la constante Φ(B_ε,δ), qui tend
vers Φ(B,δ) quand ε↓0. Prendre q→∞ avant ε↓0. On obtient donc une
limsup égale à la minoration, et la limite annoncée pour toute classe
modulo4. IG.10 fournit les deux coefficients de succès.
