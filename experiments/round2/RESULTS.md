# Deuxième exploration : mémoire statique et mémoire réinscriptible

10 octobre 2026. Bibliothèque Python standard ; numpy et scipy absents et non
installés. Un processus de calcul à la fois ; chaque commande termine en moins
de dix minutes. Aucune nouveauté scientifique n'est revendiquée par ce dossier.
Les preuves générales et leur audit sont distincts des calculs bornés ci-dessous.

## Interface explorée

La source sans action émet trois fois le même symbole X uniforme dans {0,1,2}.
Le simulateur possède deux états persistants, une horloge externe gratuite et
des noyaux conjoints émission/transition. Sa préparation est l'état 0, sans
étiquette initiale ni graine persistante extérieure. Il n'a pas accès à ses
anciennes sorties, sauf information conservée dans ses deux états.

Pour trois tours, toute loi de cette classe s'écrit

`Q(i,j,k)=sum_(a,b) A(i,a) M(j,b|a) C(k|b)`,

avec A une distribution jointe, M deux lignes normalisées sur (j,b), et C deux
distributions. L'objectif est le recouvrement diagonal
`sum_i min(1/3,Q(i,i,i))`, dont le complément vaut exactement TV à la source.
À deux tours, cette classe est exactement celle des matrices de probabilités
de rang non négatif au plus deux.

La classe statique comparée choisit une fois un latent à deux valeurs, puis
émet indépendamment aux différents tours, conditionnellement à ce latent.
La mémoire latente reste lisible mais n'est jamais réécrite. Ce sont les
mélanges d'au plus deux lois produits, sans contrainte préalable de supports
disjoints. La réduction analytique de cette classe à des supports partitionnés
doit être prouvée ; elle ne découle pas de la recherche numérique.

## Témoin rationnel conservé

Le premier noyau émet et mémorise :

| Sortie | État suivant | Probabilité |
| --- | --- | ---: |
| 0 | 0 | 4/9 |
| 1 | 0 | 1/9 |
| 2 | 1 | 4/9 |

Au milieu, l'état 0 émet 0 et reste en 0 avec probabilité 3/4 ; il émet 1 et
passe en 1 avec probabilité 1/4. L'état 1 émet 2 et reste en 1.
Au dernier tour, l'état 0 émet 0 ; l'état 1 émet 1 avec probabilité 1/4 et 2
avec probabilité 3/4. L'état final est sans importance.

Les masses sur 000,111,222 sont respectivement `1/3,1/144,1/3`.
Le recouvrement est **97/144**, et l'erreur exacte **47/144**.
Les sorties intermédiaires réinterprètent donc effectivement le contenu des
deux états. L'initialisation du témoin ne conserve aucun latent à trois valeurs.

Le certificat `switching_witness.json` et son vérificateur indépendant
`verify_witness.py` conservent ce modèle simple. Le vérificateur somme les 16
chemins d'états sur chacun des 27 transcripts ; il n'importe pas le noyau.
SHA-256 du certificat :

`6ef8e520cfaf4caa406f406da0255a6f2526e1c1cf64cc953f41abf9c53975db`.

La formule optimale statique proposée par la preuve séparée est

`e_static = (2/3)*(1/2-(1-2^(-1/3))^3)`.

La comparaison stricte avec cette formule est vérifiée sans flottants :
`(79/100)^3<1/2`, donc `e_static>490739/1500000>47/144`.
La conclusion sur **toute** la classe statique utilise en plus sa preuve
d'optimalité, pas seulement ce calcul rationnel.

## Recherche bornée et famille améliorée

`search_memory.py` optimise alternativement des lignes stochastiques.
À une ligne fixée, les probabilités diagonales sont affines dans celle-ci ;
la maximisation par morceaux se résout par remplissage des plafonds selon le
gain marginal. L'optimisation jointe demeure non convexe. Des redémarrages
aléatoires et des perturbations du meilleur modèle explorent des bassins locaux.

La recherche conserve une graine analytique dans les deux cas ; ces valeurs
ne sont donc pas présentées comme une découverte aveugle du solveur.

| Horizon | Graine | Redémarrages réalisés | Meilleur recouvrement flottant |
| --- | ---: | ---: | ---: |
| 2 | 20261012 | 1000 | 0,7238576250846033 |
| 3 | 20261013 | 1000 | 0,6737685232181619 |

La limite était de 20 secondes par horizon, non atteinte. Les modèles retenus
ont été arrondis en lignes rationnelles normalisées de dénominateur 10^8,
puis vérifiés par le noyau exact. Paramètres, améliorations et résultats sont
dans `search_results.json`. Aucun autre meilleur modèle trouvé ne constitue
une preuve d'impossibilité ou d'optimalité globale.

Une famille rationnelle transparente remplace 3/4 par t et les masses initiales
par `1/(3t), 1-2/(3t), 1/(3t)`, pour `2/3<=t<=1`. Son erreur exacte vaut

`1/3 - (1-2/(3t))*(1-t)^2`.

L'optimisation **de cette famille** donne
`t*=(1+sqrt(13))/6` et `e*=(13*sqrt(13)-41)/18≈0,326231476724`.
Le statut d'optimum de tous les HMM à deux états vient de la réduction et de
la preuve séparées, pas de cette optimisation unidimensionnelle.

Deux approximants utiles sont conservés par leur formule :

| t | Erreur rationnelle exacte |
| --- | --- |
| 33/43 | 59717/183051 |
| 95949/125000 | 1467261748133953/4497609375000000 |

## Contrôle cyclique et quantificateur sur les politiques

L'extension contrôlée révèle X au premier tour, en ignorant l'action, puis
répond `y_t=(X+u_t) mod 3`, avec actions dans {0,1,2}. Le simulateur applique
la même transformation à ses propositions internes, sans modifier son état
selon l'action. L'action précède toujours la sortie.

Pour une politique fixée, les propositions déterminent récursivement le
transcript. Réciproquement, elles se décodent par `b_1=y_1` et
`b_t=(y_t-u_t) mod 3`. Cette bijection conserve TV pour toute politique
déterministe. Pour une politique randomisée indépendante, la projection du
transcript vers les propositions donne la borne inférieure par contraction ;
la convexité en mélange de politiques donne la borne supérieure. L'égalité
vaut donc également pour toutes ces politiques randomisées.

`controlled_certificates.json` archive le témoin simple et le témoin proche
de l'optimum. `verify_controlled.py` vérifie la transformation cyclique puis
recalcule, par chemins cachés indépendants, le **minimum et le maximum** de TV
sur l'arbre complet des politiques déterministes. Les deux extrêmes sont égaux :

- témoin simple : minimum = ouvert = adaptatif = **47/144** ;
- t=95949/125000 : minimum = ouvert = adaptatif =
  **1467261748133953/4497609375000000**.

Chaque calcul d'optimum visite 820 préfixes ; il ne se contente pas du témoin
de politique fourni. Un encadrement exact de sqrt(13), obtenu par 80 étapes de
dichotomie rationnelle, encadre aussi la formule e*. La dernière étape confirme
que le modèle rationnel est strictement au-dessus de cet intervalle, sans
annoncer une atteinte exacte de la valeur irrationnelle.

SHA-256 du certificat contrôlé :

`dff06a7eab5d6af17cd18100c2f9068a9ae49de629d60be09b1dd6351566be39`.

## Reproduction

```text
PYTHONPATH=src python3 -m experiments.round2.reproduce
PYTHONPATH=src python3 experiments/round2/search_memory.py --seconds 20 --restarts 1000
PYTHONPATH=src python3 -m experiments.round2.search_star --seconds 15 --restarts 300
```

La première commande régénère les trois certificats dans un dossier temporaire,
compare leurs octets aux archives sans réécrire celles-ci, puis lance les
vérificateurs séparément. Versions, commandes, durées
et empreintes des sources sont consignées dans `reproduction.json`.
Par défaut elle vérifie ces empreintes archivées et affiche seulement le compte
rendu. La création ou mise à jour explicite du manifeste utilise
`--report experiments/round2/reproduction.json` ; la reproduction ordinaire ne
réécrit pas ce fichier.
Les autres sont des expériences exploratoires distinctes : les paramètres et les
valeurs sont reproductibles, mais le champ de durée mesurée peut varier.

## Extension exploratoire : n=m+1 et collisions en étoile

Six modèles supplémentaires couvrent m=2,3 et T=4,5,7. Le symbole rare 0
partage un état avec le symbole plein j pendant r_j coupures successives,
où les compteurs r_j sont équilibrés et somment à T-1. Toutes les autres
classes sont des singletons. L'horloge détermine la partition courante ; les
m états restent seuls responsables de la mémoire persistante.

Avec un biais p_j pour la réponse du symbole plein lors de ses collisions,
la préparation choisit la masse `a_j=1/((m+1)*p_j^r_j)` pour chaque j>=1 et
`a_0=1-sum_j a_j`. Les masses diagonales pleines sont exactement 1/(m+1),
et la masse rare est `a_0*prod_j(1-p_j)^r_j`.

Les biais du modèle faisable sont rationalisés avant certification. Lorsque
T-1=mk, la proposition analytique fournit un biais commun t, racine positive de

`(m+1)*t^(k+1)-(m-1)*t-1=0`,

et la formule d'erreur proposée est

`1/(m+1)-(1-t)^T/(1+(m-1)*t)`.

Ces formules ne reçoivent pas une preuve globale par les expériences. Pour les
compteurs non uniformes, le générateur résout numériquement le système
`(m+1)*a_0*p_j^(r_j+1)+p_j-1=0`, puis remplace les biais par des rationnels
et recalcule exactement la préparation. Le vérificateur ne suppose pas que
les biais rationnels satisfont exactement les équations irrationnelles.

| m | n | T | Compteurs | Erreur du modèle rationnel | Formule statique, indicative |
| ---: | ---: | ---: | --- | ---: | ---: |
| 2 | 3 | 4 | (2,1) | 0,332758047031218 | 0,332906135934010 |
| 2 | 3 | 5 | (2,2) | 0,333294173115554 | 0,333309100200343 |
| 2 | 3 | 7 | (3,3) | 0,333333236879004 | 0,333333289203976 |
| 3 | 4 | 4 | (1,1,1) | 0,249491836327764 | 0,249679601950508 |
| 3 | 4 | 5 | (2,1,1) | 0,249966100749824 | 0,249981825150257 |
| 3 | 4 | 7 | (2,2,2) | 0,249999901857948 | 0,249999966902982 |

La dernière colonne correspond à `1/n-(2/n)*(1-2^(-1/T))^T` pour n=m+1.
Pour chaque ligne, `verify_star.py` calcule indépendamment les probabilités
diagonales par chemins cachés, vérifie les normalisations et compare l'erreur
rationnelle à une **borne inférieure rationnelle** de cette formule statique.
Les six inégalités sont strictes, y compris à T=7 ; les décimales du tableau
ne servent pas à les établir. La formule statique universelle exige sa preuve
analytique séparée.

Une recherche sur les noyaux HMM généraux effectue 300 redémarrages par cas,
soit 1800 au total, avec graines `20261010+100*m+T`. Aucun candidat n'améliore
le modèle étoile fourni comme point de départ. La limite de 15 secondes par
cas n'est atteinte dans aucun cas ; le plus long dure environ 1,32 seconde.
Les redémarrages non guidés sont nettement moins bons : ils atteignent au plus
m/(m+1) dans cinq cas, et seulement 1/2 pour m=3,T=7. Cette limitation concrète
du solveur renforce la nécessité d'une preuve indépendante ; ce n'est pas un
argument d'optimalité. Les performances guidées et non guidées sont conservées
séparément dans `star_search_results.json`.

SHA-256 de `star_certificates.json` :

`576f74c35f3a8d8a6f2a10c6d93d95d2211f3a859ee71f227f5a4a57dbece904`.

La reproduction complète des trois archives et de leurs vérificateurs a passé
en 0,295 seconde après cet ajout. Elle n'exécute pas les recherches heuristiques.

Le dossier n'affirme ni priorité scientifique, ni formalisation compilée, ni
conclusion sur une autre source, un autre horizon ou une autre comptabilité
de l'horloge. Les contre-exemples à l'hypothèse « mémoire statique suffisante »
restent disponibles même si une antériorité est retrouvée.
