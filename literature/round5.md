# Audit contradictoire ciblé — forme normale et étoile à long horizon

10 octobre 2026. Boucle bornée ; trois nouveaux textes primaires examinés.
Fichiers internes relus : `STATE.md`, `proofs/partition_refresh.md`,
`proofs/long_horizon_star.md` et fin de `literature/round4.md`.
Cette note évalue des réductions précises, pas une priorité scientifique.

## 1. Résultat à chercher et conventions indispensables

La cible est la loi `D_p(i^T)=p_i`. Le simulateur est un générateur normalisé,
à au plus m états persistants, avec noyaux **joints émission/transition**
dépendant du temps ; l'horloge externe ne consomme pas de mémoire.
La perte est `TV=||D_p-Q||_1/2`, sur le transcript complet de longueur T.

Deux assertions distinctes réclament un antécédent couvrant :

1. Pour **chaque** générateur Q, un générateur de même budget peut dominer
   simultanément tous les `Q(i^T)`, avec état après émission égal à une
   fonction du dernier label et du temps. Les partitions peuvent changer
   entre coupures. La domination ne concerne pas les autres mots.
2. Pour n>m fixés et N=T−1 suffisamment grand, un optimum uniforme peut
   être choisi comme étoile équilibrée sur m labels pleins et un label
   partiel. Le gain sur la mémorisation de m labels vérifie

       F_N ~ [b exp(−1−B/2)/N] (B/N)^N,
       b=log(n/m), B=mb.

Ce second énoncé porte sur un **optimum global à chaque horizon** ; il ne
dit ni que tous les noyaux optimaux sont des étoiles, ni que le même noyau
fixe réalise tous les horizons. Le gain tend superexponentiellement vers
zéro ; l'erreur tend vers `1−m/n` et ne tend généralement pas vers zéro.

## 2. Trois nouveaux textes primaires : énoncés et tentatives de réduction

### 2.1 Kulesza–Rao–Singh : approximation spectrale avec perte L1 des mots

Alex Kulesza, N. Raj Rao, Satinder Singh, *Low-Rank Spectral Learning*,
AISTATS 2014, PMLR 33:522–530, 22–25 avril 2014.
[Notice](https://proceedings.mlr.press/v33/kulesza14.html),
[texte intégral](https://proceedings.mlr.press/v33/kulesza14.pdf).
Passages lus : §§2–4, théorème 1 complet, lemmes intermédiaires et fin de
preuve, pp.523–529. La perte (2) est L1, sans facteur 1/2.
Le théorème 1 suppose notamment émission de plein rang, initialisation
stationnaire strictement positive, au moins quatre états sources. Sa borne
porte sur le prédicteur issu de la projection spectrale ; il n'optimise pas
sur les générateurs stochastiques positifs de taille fixée.

**Spécialisation calculée ici.** Pour notre source uniforme avec n≥4,
prendre `O=P=I_n`, `π=1/n`. Alors `P21=I_n/n` et la borne (11) devient
`n^((T+2)/2)`, inutilisable pour établir une TV optimale. Une projection sur
m coordonnées prédit `1/n` sur les m mots constants retenus, zéro ailleurs :
sa masse vaut m/n. Sa normalisation donne seulement TV=`1−m/n`.
Cette application précise ne produit ni reset dominant ni gain rare.

### 2.2 Tzortzis et al. : approximation de processus par contraintes TV locales

Ioannis Tzortzis, Charalambos D. Charalambous, Themistoklis Charalambous,
Christoforos N. Hadjicostis, Mikael Johansson, *Approximation of Markov
Processes by Lower Dimensional Processes via Total Variation Metrics*.
[arXiv:1410.3976v1](https://arxiv.org/abs/1410.3976v1), 15 octobre 2014 ;
[PDF intégral](https://arxiv.org/pdf/1410.3976v1) ; publication IEEE TAC
62(3):1030–1045, 2017, [DOI](https://doi.org/10.1109/TAC.2016.2578299).
Le pied du PDF indique « July 21, 2021 » ; ce n'est pas sa date de priorité.
Lus : §II.A–B, problème II.1 (4), définition de la seconde méthode,
théorème III.1 complet (19)–(20), pp.4–7 et 12–13 du préprint.

Le problème II.1 maximise un paiement linéaire sous
`Σ_i μ_i Σ_j |Φ_ij−P_ij|≤R`. La seconde méthode contraint l'invariant,
puis réalise une approximation KL. Leur TV est L1, à valeurs dans [0,2].
Le nombre de classes résulte du paramètre R. La chaîne source est supposée
homogène, irréductible, apériodique. La source constante `P=I_n`, n>1,
échoue déjà à l'irréductibilité. Surtout, même sans cette hypothèse,
l'objectif local n'est pas notre TV globale à horizon fixé et budget m.
Le théorème de remplissage ne fournit donc pas la réduction recherchée.

### 2.3 Lacroce–Balle–Panangaden–Rabusseau : minimisation optimale WFA/AAK

Clara Lacroce, Borja Balle, Prakash Panangaden, Guillaume Rabusseau,
*Optimal Approximate Minimization of One-Letter Weighted Finite Automata*.
[arXiv:2306.00135v1](https://arxiv.org/abs/2306.00135v1), 31 mai 2023 ;
[PDF intégral](https://arxiv.org/pdf/2306.00135v1) ; MSCS 34:807–833 (2024),
[DOI](https://doi.org/10.1017/S0960129524000276).
Lus : théorème 12/AAK p.6, hypothèses et problème §§4.1–4.2 pp.10–11,
théorèmes 20–22 et preuves pp.15–16, limites §§8.2–8.3 p.22.

Le théorème 21 réalise l'optimum de rang k en norme opérateur de Hankel
pour un automate minimal réel **unaire**, avec rayon spectral <1.
Le théorème 22 en déduit une borne ℓ2, pas un optimum TV positif normalisé.
Les poids réels sont admissibles sans contrainte stochastique.

**Réduction tentée.** Identifier tous nos labels à la même lettre détruit
l'information à mémoriser : à horizon fixé la loi projetée est un mot unique.
Garder seulement `Pr(i^t)=1/n` sur toutes les longueurs produit un Hankel
constant non borné sur ℓ2, hors hypothèses. Un arrêt géométrique rendrait
le problème sommable mais changerait la perte et l'horizon. Ces opérations
ne transfèrent donc ni la forme normale ni l'équivalent asymptotique.

## 3. Position vis-à-vis des précédents les plus proches déjà audités

Ces sources ne comptent pas comme nouvelles lectures ; leurs passages précis
et limites sont consignés dans `round2.md` et `round4.md`.

| Antécédent | Élément réellement partagé | Ce qui reste à établir pour couvrir nos deux énoncés |
|---|---|---|
| [Temme–Verstraete 2010](https://arxiv.org/pdf/1003.2545v3), définitions et lemme 2 | sMPS positifs, borne L1 par queues de coupures, difficulté de compatibilité explicitée | Un optimum global positif de la loi diagonale ; une domination coordonnée par partitions et une étoile éventuelle |
| [Yang et al. 2023](https://doi.org/10.1103/PhysRevA.108.022411), appendice F, lemme 9 et théorème 2 | Reset à partir du passé pertinent, dernier symbole pour source markovienne | Passage de leur classe prédictive/unifilaire et coût KL à tous les noyaux joints et TV finie, sans augmentation mémoire |
| [Wu–Noé 2010](https://doi.org/10.1137/090774161), définition 3.1 et théorème 3.1(2) | Compression HMM et majoration de TV des sorties par un défaut local | Optimiser exactement la TV globale, avec noyaux non homogènes et support diagonal |

La représentation sMPS/NTT positive à bords ouverts est bien équivalente,
après normalisation par masses suffixes, à notre convention de noyau joint.
Cette identification est un outil connu et ne constitue pas une contribution
candidate. La troncature de la représentation canonique de D_n, en gardant
les mêmes m labels puis en normalisant, donne `1−m/n` ; un théorème donnant
seulement cette construction ne couvre pas le gain strict F_N.
Cela ne démontre pas que toute autre exploitation du même article échoue.

La redirection arrière interne ressemble au choix d'une action extrême
dans une optimisation linéaire de type programmation dynamique. Les outils
élémentaires ne sont pas nouveaux. Le point précis à comparer est le choix
simultané d'un meilleur suffixe **pour chaque label émis**, indépendant de
l'état entrant, puis l'élagage des émissions hors bloc, sans perte de m.
Une politique déterministe optimale pour un seul paiement agrégé ne donne
pas automatiquement cette domination coordonnée de toutes les diagonales.

## 4. Obstacles exacts à une réduction asymptotique rapide

La positivité, la normalisation et le budget de mémoire doivent rester
simultanément imposés. Ni la faible dimension d'une représentation linéaire,
ni la seule faiblesse du rang à chaque coupure n'assurent une réalisation
positive commune de même largeur. Une factorisation CP à latent fixe impose
en outre une seule mémoire conservée ; les partitions successives internes
peuvent changer. Aucun argument de rang isolé ne sélectionne l'étoile.

L'asymptotique interne réoptimise les biais et les partitions pour chaque N.
Une analyse spectrale d'un unique automate homogène fixé traite des suites
de la forme `α A_i^T β`, pas cette enveloppe d'optimisation. Elle ne suffit
donc pas, sans un théorème supplémentaire d'échange limite/optimisation,
à obtenir le terme `−N log N` ou le préfacteur affiché. Ceci est une
observation de périmètre, pas une impossibilité de toute approche spectrale.

La preuve interne utilise trois faits supplémentaires : exclusion éventuelle
de m+1 masses pleines ; coût logarithmique positif de toute collision entre
deux masses pleines, comparé à un témoin étoile ; optimisation concave de
l'étoile et expansion de ses conditions de stationnarité. Aucun des
théorèmes nouveaux lus ne fournit cette chaîne d'implications. Le cas m=1
reste une conséquence de la région diagonale de rang un déjà auditée ;
il ne peut servir de revendication autonome de nouveauté.

## 5. Bilan borné et formulation scientifique admissible

Les trois textes retenus ont des résultats complets utiles à la comparaison,
mais aucune réduction couvrant les deux énoncés internes n'a été obtenue.
La piste la plus proche demeure sMPS/NTT positive avec compatibilité des
coupures ; le reset de Yang et al. est un précédent à citer expressément.

Statut exact : **résultats analytiques internes, antériorité non établie**.
Cet audit exclut les spécialisations décrites, pas toute conséquence possible
de ces articles, encore moins toute antériorité. Il ne certifie ni nouveauté,
ni importance majeure, ni formalisation mécanique. Les preuves internes
doivent rester accompagnées des conventions de mémoire, du facteur 1/2
dans TV, des quantificateurs d'existence et du caractère non uniforme du
seuil en n,m. Aucun quatrième texte primaire n'a été ajouté à cette boucle.

## 6. Revue contradictoire des extensions non uniformes

Revue mathématique bornée, sans nouvelle recherche bibliographique. Textes
lus intégralement : `majorization_prefix.md`, `nonuniform_allocation.md`,
`nonuniform_one_missing_state.md` ; dépendance `nonuniform_long_horizon.md`
également lue, et réduction statique de `round2_candidates.md` recontrôlée.
Aucune erreur bloquante repérée dans les arguments examinés. Cette revue
ne transforme pas leur statut en résultat formalisé ni en nouveauté établie.

**Coût, plafonds et préfixe.** L'infimum de fonctions linéaires en d est
bien concave, même si la minimisation porte aussi sur les partitions. Le
lissage des émissions permet d'utiliser des coefficients finis sur tout
l'orthant fermé. La compacité avec masses initiales bornées assure l'atteinte
nécessaire au critère `C(d)≤1`. Ajouter la masse initiale résiduelle garantit
une domination de d, pas l'égalité de toutes ses coordonnées.

Le sens de la Schur-concavité est correct. Pour tout ensemble de j indices,
`Σ d_i≤Σ p_i≤S_j` ; le vecteur glouton g(O) a sommes partielles exactement
`min(O,S_j)`. Il majorise donc tout recouvrement admissible de même somme.
Appliqué à un optimum, le modèle dominant g(O) ne peut procurer de
recouvrement supplémentaire, sinon l'optimalité serait contredite. Cela
justifie le préfixe aux plafonds, y compris la formulation avec une seule
masse partielle. Les zéros et les égalités aux sommes S_j sont couverts.
K compte les plafonds pleins du préfixe, pas tous les sous-ensembles possibles.

**Allocation réelle et entière.** Le changement `y_i=w_i exp(x_i)` donne
la maximisation concave de `Σ log(y_i/w_i)` avec contraintes inférieures.
La condition de niveau et `B'(α)=−1/v` ont les bons signes. La dérivée du
logarithme de (NA.3) donne bien
`α=v(exp(B(α)/N)−1)`. Le membre droit de (NA.4) décroît strictement sur
chaque intervalle actif ; les changements d'ensemble actif sont continus.

Pour les poids fixés, `v_N<c` converge vers c ; les poids égaux à c restent
inactifs dans cette relaxation. Avec k actifs,
`k log(v_N/c)=−z_N−(k−1)z_N²/(2k)+O(z_N³)`, d'où
`z_N=B/(N+1)+O(N^−3)` et `α_N=cB/N+O(N^−2)`. Les constantes du préfacteur
`cB exp(−1−B/2)` sont cohérentes. L'arrondi préserve x et α et donc la
normalisation ; les dérivées premières en r sont communes, leur somme
linéaire s'annule, et le reste est O(1/N) dans le logarithme du gain.
Cela prouve un équivalent entier, pas l'optimalité exacte de tout arrondi
coordonnée par coordonnée en dimension supérieure à deux.

**Un état manquant et mémoire statique.** Le préfixe contient exactement
m pleins et un partiel positif : les m pleins sont réalisables avec gain,
tandis que l'exactitude sur m+1 labels est impossible à une coupure. Une
paire de pleins imposerait le coût
`1−p_rare+2√(p_i p_j)>1`, donc elle est exclue à tout horizon. La dérivation
de (NM.2) donne bien le coefficient `α/p_i`. Sa contrainte budgétaire est
strictement croissante entre des valeurs encadrant un ; elle fournit un
modèle normalisé et le plafond rare est automatiquement respecté.

La réduction statique antérieure autorise une paire et des singletons.
Le coût des singletons laisse exactement `p_j+p_rare` pour la paire ; son
gain produit décroît avec p_j à poids rare fixé. La formule (NM.3) compare
donc bien à toute la classe des m mélanges de produits. Lorsque
`p_(m−1)≥p_m+p_(m+1)`, un seul indice est actif dans la relaxation à tout
N fini, y compris à l'égalité : les comptes sont entiers et le statique
atteint la borne dynamique. Dans l'autre sens, transférer une petite masse
initiale du coût c_0 au voisin de poids strictement inférieur augmente B.
L'équivalent entier donne alors le rapport exponentiel des gains annoncé.
Le critère concerne l'existence d'un horizon, pas un gain dès T=2.

**Vérification numérique secondaire.** Un calcul indépendant en bibliothèque
standard a comparé tous les comptes `r_1=0,...,N` à leurs deux voisins de
l'optimum continu pour sept lois à trois labels et N=1,...,12 : 84 cas,
aucune discordance au seuil logarithmique 2·10^−9. Lois utilisées :
(0,5;0,25;0,25), (0,8;0,1;0,1), (0,49;0,30;0,21),
(0,4;0,35;0,25), uniforme, (0,6;0,399;0,001), (0,499;0,499;0,002).
Les cas de poids maximal au moins 1/2 donnent la valeur statique.
Ces calculs flottants ne prouvent ni l'optimalité globale ni le premier
horizon de gain ; la justification du test plancher/plafond est la concavité
unidimensionnelle de log F, vérifiée séparément.

## 7. Antériorité ciblée du critère pondéré et du préfacteur cB

Nouvelle boucle bibliographique bornée, 10 octobre 2026. Cibles exactes :
pour n=m+1, m≥2 et p trié strictement positif, le critère
`∃T≥2 : E_dynamic<E_static ⇔ p_(m−1)<p_m+p_(m+1)` ; et l'équivalent
`F_N ~ cB exp(−1−B/2)(B/N)^N/N`, où
`Σ_(i≤m) max(p_i,c)=1`, `B=Σ_(i≤m) log(c/p_i)_+`.

### 7.1 Réduction positive à un résultat connu : le bloc statique

**Kubjas–Rosen**, *Matrix Completion for the Independence Model*,
[arXiv:1407.3254v2](https://arxiv.org/pdf/1407.3254v2), 28 avril 2016
(v1 du 11 juillet 2014). Théorème 4.1 et preuve relus intégralement,
pp.16–17 : les diagonales d d'un produit de T lois satisfont exactement
`Σ d_i^(1/T)≤1`.

**Déduction ici, pas formule citée du papier.** Pour un composant binaire
de masse c_0 saturant une diagonale w, la plus grande seconde diagonale est

`G=c_0[1−(w/c_0)^(1/T)]^T`.

Avec N=T−1 et B_0=log(c_0/w), un développement direct donne

`G ~ [c_0 B_0 exp(−1−B_0/2)/N](B_0/N)^N`.

Le bloc de la mémoire statique interne a `w=p_m` et
`c_0=p_m+p_(m+1)`. Ainsi son gain et son préfacteur ne doivent pas être
présentés comme indépendants de la région diagonale de rang un connue.
Lorsque l'allocation n'a qu'un indice actif, `c=c_0`, `B=B_0` : la valeur
asymptotique obtenue est exactement celle-ci. La région rang un ne prouve
cependant pas, à elle seule, que toute mémoire dynamique est dominée par
ce bloc ; cette optimalité utilise encore la réduction structurelle interne.

### 7.2 Tentative par sMPS : une borne ne donne pas le seuil des poids

**Temme–Verstraete**, *Stochastic Matrix Product States*,
[arXiv:1003.2545v3](https://arxiv.org/pdf/1003.2545v3), 20 juin 2010,
PRL 104, 210502 (2010). Définition 2, équations (4)–(7), lemme 2 et
preuve relus, pp.2–3 ; borne `||p−p_D||_1≤2Σ_k ε_k(D)`.

Pour la représentation canonique de D_p, retenir les mêmes m labels à
chaque coupure élimine le label de poids p_(m+1). Le modèle renormalisé
a TV exactement p_(m+1) ; la borne publiée donne au plus
`N p_(m+1)`. Le bloc statique précédent améliore déjà strictement cette
troncature pour tous poids positifs et T fini. Cette spécialisation ne
distingue donc pas les deux côtés du critère pondéré. Elle ne réfute pas
toute autre réduction possible au papier.

### 7.3 Contrôle d'un théorème général d'approximation positive

**Lek-Heng Lim et Pierre Comon**, *Nonnegative approximations of nonnegative
tensors*, J. Chemometrics 23:432–441 (2009), publication en ligne 23 juin
2009, [DOI](https://doi.org/10.1002/cem.1244),
[texte primaire des auteurs](https://www.stat.uchicago.edu/~lekheng/work/jchem.pdf).
Théorème 6.1 et preuve, proposition 6.2 et corollaire 6.3 lus intégralement,
pp.437–438 : existence de meilleurs approximants de rang CP non négatif
borné, fermeture de cette classe, extension à toute norme. La preuve utilise
des facteurs dans les simplexes et des coefficients non négatifs de masse
totale libre. Ajouter la normalisation à un ne crée aucune difficulté
d'existence dans notre classe compacte.

Ce résultat couvre l'existence de l'optimum statique comme fait connu ;
il ne caractérise pas cet optimum pour D_p et ne compare pas le rang CP
à la largeur de chaîne positive. Il ne fournit donc pas le critère pondéré
ou le préfacteur dynamique à plusieurs indices actifs. L'existence seule
ne doit pas être comptée comme contribution candidate.

### 7.4 Ce qui reste propre à la réduction interne, sans priorité établie

Le critère des poids est exactement l'activation d'au moins deux coordonnées
dans l'allocation continue : une seule est active si et seulement si
`p_(m−1)≥p_m+p_(m+1)`. Une fois la réduction globale en étoile établie,
la direction « aucun gain » utilise une relaxation déjà entière ; l'autre
direction utilise `B>B_0` et un arrondi dont le coût logarithmique tend vers
zéro. Le calcul de niveau, la concavité, les conditions de stationnarité et
le développement asymptotique sont des outils classiques. Leur caractère
élémentaire ne suffit ni à établir une antériorité ni à justifier une
revendication forte d'originalité.

Le maillon non couvert par les énoncés lus demeure la domination diagonale
au même budget m, puis l'exclusion de toutes les paires plein–plein pour
n=m+1. Sans lui, une optimisation exacte dans la seule famille étoile ne
prouverait pas la comparaison avec tous les HMM. Pour plusieurs indices
actifs, la lecture n'a pas trouvé un résultat fournissant le préfacteur
`cB exp(−1−B/2)` pour cet optimum global.

Requêtes ciblées effectuées autour de « hidden Markov / mixture of products /
total variation / diagonal », « nonnegative tensor train / total variation »,
« finite memory / copies / approximation » et « rank-one / diagonal /
independence model ». Les réponses de filtrage HMM, de régularisation TV
d'images et d'approximation euclidienne avec zéros n'ont pas été utilisées
comme théorèmes couvrants. Trois textes ont effectivement été examinés dans
cette boucle, dont deux relectures ciblées ; aucune publication ni prise de
contact. Bilan : couverture partielle explicite du bloc rang un et des outils
d'existence, **aucune antériorité exacte trouvée pour le critère global**,
ce qui ne signifie pas originalité établie ni audit exhaustif.
