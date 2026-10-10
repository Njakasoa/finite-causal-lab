# Capacité diagonale : borne entropique, égalité arithmétique et familles optimales

Date : 2026-10-10. Statut : preuve analytique et revue interne ; nouveauté non
établie. Cette contribution candidate doit être comparée aux résultats de
réalisation positive, factorisations non négatives et capacités de protocoles.
Aucune validation Lean ni priorité scientifique n'est revendiquée.

## 1. Coût de couvrir K mots constants

Fixons K>=1 labels, m>=1 états et N>=1 coupures, soit T=N+1 tours. Les noyaux
sont `K_t(y,s'|s)`, dépendants du temps, avec émissions sur transitions,
horloge externe et sans mémoire gratuite. La préparation est unique.

Définissons `C_dyn(K,m,N)` comme la plus petite **masse initiale totale** d'un
transducteur à m états, autorisé ici à utiliser une mesure initiale non
normalisée, dont chacun des K mots constants possède une masse au moins 1.
Les noyaux de transition restent stochastiques et normalisés. Cette masse
est un outil analytique : normaliser un modèle de masse A divise toutes ses
probabilités par A. Elle n'est pas présentée comme une préparation physique
supérieure à une probabilité totale de 1.

La forme normale de `partition_refresh.md` préserve la loi du premier label
et domine les masses diagonales. À partitions et émissions futures fixées,
soit R_i>0 le produit des N probabilités utiles du label i. Couvrir sa
masse diagonale à 1 exige une masse initiale a_i>=1/R_i. Ainsi

`C_dyn(K,m,N)=min_(partitions,émissions) sum_(i=1)^K 1/R_i`.  (EC.1)

Un R_i nul donne un coût infini. Des labels extérieurs aux K labels utiles
peuvent être supprimés et leurs émissions redistribuées sans augmenter le
coût. Cette formulation est également la version à cible uniforme du cadre
plus général de `diagonal_capacity.md`.

## 2. Borne universelle

Écrivons `K=m*q+r`, avec `0<=r<m`. Posons `0*log(0)=0` et

`S=(m-r)*q*log(q)+r*(q+1)*log(q+1)`,
`A=K*exp((N/K)*S)`.

**Théorème de capacité.** Toujours `C_dyn(K,m,N)>=A`.

Si K<=m, cette borne vaut K et est atteinte pour tout N. Si K>m et r=0,
elle vaut `K*q^N` et est encore atteinte pour tout N.

Si K>m et 0<r<m, posons `L=r*(q+1)`. Alors

`C_dyn(K,m,N)=A  si et seulement si  K divise N*L`.         (EC.2)

Lorsque la divisibilité est satisfaite, `D=N*L/K` est un entier et

`A=K*q^(N-D)*(q+1)^D`.                                   (EC.3)

La formule donne donc un entier, une construction rationnelle et un horizon
fini exact. Lorsque la divisibilité échoue, la borne A est strictement
inférieure au coût optimal ; elle n'est pas déclarée suffisante.

### Preuve de la borne

Pour un modèle de la forme normale, notons b_(t,B)(i) la probabilité d'émettre
i dans son bloc B à la coupure t. La moyenne arithmétique domine la moyenne
géométrique :

`sum_i 1/R_i >= K*exp((1/K)*sum_t sum_i -log b_(t,B(i))(i))`.

Dans un bloc B de taille k, ses probabilités somment à 1. Une nouvelle
application de la même inégalité donne

`sum_(i in B) -log b_(t,B)(i) >= k*log(k)`,

avec égalité exactement pour la distribution uniforme dans ce bloc. Si un
terme utile est nul, le coût est infini et la borne reste immédiate.

À chaque coupure, il faut répartir K labels en au plus m blocs. La convexité
stricte de x log x, ou un échange d'une unité entre deux tailles différant
d'au moins deux, montre que le minimum de `sum_B |B| log|B|` est S : les
tailles sont q ou q+1, avec m-r petits blocs et r grands. Des blocs vides
sont autorisés. Additionner les N bornes prouve C_dyn>=A.

## 3. Nécessité de la condition de divisibilité

Supposons K>m, 0<r<m, et qu'un modèle atteigne A. Toutes les inégalités de la
preuve doivent être des égalités. Les partitions de chaque coupure sont donc
équilibrées en tailles q,q+1 ; chaque émission est uniforme dans son bloc ;
et tous les rendements R_i sont égaux.

Soit d_i le nombre de coupures où le label i appartient à un grand bloc.
Alors

`R_i=q^(-(N-d_i))*(q+1)^(-d_i)`.

Comme q>=1 et (q+1)/q>1, l'égalité des R_i impose l'égalité de tous les entiers
d_i. À chaque coupure, les grands blocs contiennent exactement L=r(q+1)
labels, donc `sum_i d_i=N*L`. Leur valeur commune doit être `D=N*L/K`, qui
est entière. La divisibilité de (EC.2) est nécessaire.

Le coût minimal existe. Il y a un nombre fini de suites de partitions ; pour
chacune, les émissions vivent dans un produit compact de simplexes. La
fonction coût, prolongée par +infini lorsqu'un R_i s'annule, est semi-continue
inférieurement et possède au moins un point de coût fini. Le minimum est
atteint. Si la divisibilité échoue, l'égalité est impossible même au minimum :
l'inégalité C_dyn>A est donc stricte, et pas seulement une non-atteinte d'un
infimum.

## 4. Construction atteignant la borne

Supposons la divisibilité vérifiée. Identifier les K labels à Z/KZ. À la
coupure t=0,...,N-1, prendre comme ensemble des grands blocs les L labels
consécutifs

`G_t={t*L, t*L+1, ..., (t+1)*L-1} modulo K`.

Ici 0<L<K. Partager G_t en r blocs de taille q+1, et son complément en m-r
blocs de taille q. L'ordre des labels et les subdivisions peuvent être fixés
déterministement. Émettre uniformément dans chaque bloc.

La concaténation des listes G_t est la liste des entiers 0,...,N*L-1 modulo K.
Puisque K divise N*L, chaque label apparaît exactement D fois dans les grands
ensembles. Tous les rendements valent donc

`R=q^(-(N-D))*(q+1)^(-D)=K/A`.

Une masse initiale `a_i=1/R=A/K` pour chaque label couvre exactement une unité
diagonale, avec masse totale A. L'état à chaque coupure est simplement
l'identifiant du bloc courant du label émis ; il y a m états persistants.
Les émissions sont rationnelles et l'horloge est externe.

Si r=0, une partition fixe en m blocs de taille q donne immédiatement
R_i=q^(-N), et le coût K*q^N. Si K<=m, un état par label donne R_i=1 et le
coût K. Ces cas ne nécessitent aucune condition arithmétique supplémentaire.

## 5. Familles uniformes dont l'erreur globale est exactement déterminée

Prenons un cas d'égalité ci-dessus et définissons l'alphabet cible de taille
`n=A`, entier donné par (EC.3), ou par les formules des cas triviaux. La source
émet T=N+1 copies d'un label uniforme parmi les n labels. Le simulateur n'est
pas obligé d'émettre tous ces labels.

**Corollaire.** Parmi tous les transducteurs à m états,

`min_Q TV(D_uniforme_n,Q)=1-K/n`.                          (EC.4)

Pour l'atteindre, utiliser la construction du §4 sur K labels choisis, avec
initialisation uniforme sur ces K labels. Le rendement est K/n, donc chaque
masse diagonale utile vaut `(1/K)*(K/n)=1/n`. Les autres labels sont ignorés.
Le recouvrement est exactement K/n.

Pour la borne inférieure, appliquer la forme normale et choisir un sommet
optimal du programme linéaire d'initialisation. Il comporte des labels
pleinement couverts à 1/n, au plus un label partiel et les autres ignorés.
Si moins de K labels sont pleins, le recouvrement vaut au plus K/n.

Si K labels sont pleins, leur seule masse initiale nécessaire est au moins
`C_dyn(K,m,N)/n=A/n=1`. Aucun autre label ne peut avoir une masse initiale
positive, donc aucune autre diagonale ne peut contribuer au recouvrement.
Cela interdit aussi davantage de K labels pleins. Le recouvrement reste
au plus K/n. L'argument porte sur l'optimum global de tous les noyaux, sans
supposer une partition particulière ni l'absence de labels supplémentaires
dans le simulateur original.

Pour justifier l'emploi du coût sur un sous-ensemble de labels : supprimer les
masses initiales des labels extérieurs et redistribuer leurs émissions dans
les blocs utiles conserve cette masse initiale du sous-ensemble et ne diminue
pas ses diagonales. La borne de capacité s'applique donc à cette masse seule.

## 6. Séparation stricte avec toute mémoire latente fixe

Supposons maintenant K>m et 0<r<m, avec la divisibilité de (EC.2). Le coût pour
couvrir K diagonales à 1 avec une mémoire latente fixe vaut

`C_static(K,m,N)=(m-r)*q^(N+1)+r*(q+1)^(N+1)`.

Ce résultat est aussi une conséquence du théorème de partition CP de
`round2_candidates.md`. Posons

`alpha=q*(m-r)/K`, `beta=(q+1)*r/K`.

Ces poids sont strictement positifs et somment à 1. Alors

`C_static/K=alpha*q^N+beta*(q+1)^N`
`             > (q^N)^alpha*((q+1)^N)^beta = A/K`,

par l'inégalité arithmético-géométrique stricte. Ainsi `C_static>A=n`.

Aucun modèle statique ne peut couvrir K masses diagonales à 1/n. Le théorème
CP et son optimisation scalaire fournissent un optimum avec au plus un label
partiel ; cet optimum a donc un recouvrement strictement inférieur à K/n.
L'erreur statique optimale est strictement supérieure à (EC.4).

Les conditions K>m et r>0 sont essentielles à cette stricte comparaison. Si
K<=m, on stocke exactement les K labels. Si m divise K, tous les blocs ont la
même taille et la construction statique atteint elle-même la borne A.
L'affirmation «m ne divise pas K implique un gain strict» serait fausse sans
la restriction K>m.

## 7. Exemples et portée opérationnelle

| K utiles | États m | Coupures N | Tours T | n=A | Erreur dynamique exacte |
| ---: | ---: | ---: | ---: | ---: | --- |
| 4 | 3 | 2 | 3 | 8 | 1/2 |
| 3 | 2 | 3 | 4 | 12 | 3/4 |
| 6 | 4 | 3 | 4 | 24 | 3/4 |
| 5 | 2 | 5 | 6 | 540 | 107/108 |

Dans le premier exemple, chaque coupure contient un bloc de taille deux et
deux singletons. Les deux grands ensembles sont {0,1} puis {2,3}, donc chaque
label est ambigu exactement une fois. Avec une initialisation uniforme sur
ces quatre labels, chaque diagonale vaut 1/8. Toute mémoire latente fixe à
trois valeurs aurait un coût pour quatre diagonales égal à 10>8.

Dans le deuxième exemple, les trois paires successives peuvent être
{0,1}, {2,0}, {1,2}, avec le troisième label singleton à chaque fois. Chaque
label est ambigu deux fois ; sa diagonale vaut 1/12. Le coût statique pour
ces trois diagonales serait 17>12.

Les constructions sont entièrement rationnelles et finies. Leur garantie
s'étend à toutes les politiques adaptatives de l'interface
`y1=X`, `y_t=X+u_t mod n`, par le transfert causal (P.2) de
`partition_refresh.md`, avec un seul simulateur pour toutes les politiques
et sans mémoire persistante supplémentaire.

Cette famille établit une capacité exacte et une séparation globale de classes
sur des paramètres infinis satisfaisant une condition arithmétique explicite.
Elle ne résout pas les cas où la divisibilité échoue, les cibles non diagonales,
les sources stationnaires, les testeurs à mémoire finale limitée ou les
instruments quantiques. Une erreur optimale élevée, comme 107/108 dans le
dernier exemple, est un benchmark d'impossibilité de forte compression ; elle
n'est pas présentée comme une approximation prédictive précise.
