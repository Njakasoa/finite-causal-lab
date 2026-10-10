# Audit 2 — diagonales, mélanges et mémoire dynamique

Consultation : **10 octobre 2026**. Audit borné de la continuation de C3, sans
revendication de nouveauté. Les textes complets ci-dessous ont été ouverts ;
les sections effectivement examinées sont précisées. « Non trouvé » signifie
uniquement non identifié dans ce corpus et ces recherches. Ce document ne
remplace ni la preuve mathématique, ni une revue externe, ni un audit exhaustif.

## Conclusion utilisable

Le cas multipartite à **un** composant possède un antécédent structurel exact :
la région des diagonales de distributions produits est déjà caractérisée par
Kubjas–Rosen, puis Kahle–Kubjas–Kummer–Rosen. La formule du premier jalon se
réduit à une optimisation scalaire sur cette région. Elle ne constitue donc pas
une base raisonnable pour annoncer une percée.

Pour **m ≥ 2**, trois énoncés internes plus précis ont été proposés pendant
cet audit : réduction des mélanges de produits à des blocs disjoints pour une
cible diagonale ; formule explicite de leur optimum uniforme ; réduction des
générateurs séquentiels à des partitions du dernier symbole qui peuvent changer
avec le temps. Aucun énoncé primaire identique n'a été identifié ici. La bonne
qualification reste **antériorité non établie**, avec preuves internes à relire.

La différence générale entre mélange statique et mémoire mise à jour est
classique. Le candidat distinct serait une caractérisation exacte de l'erreur
pour cette cible, puis une séparation quantitative rigoureuse entre les deux
classes à ressources égales. Un exemple seul ne résout pas l'optimum HMM général.

## Objets à ne pas confondre

Pour n ≥ 2 et T ≥ 2, écrire

    D_p(i_1,...,i_T) = p_i si i_1=...=i_T=i, et 0 sinon.
    TV(D_p,Q) = 1 - sum_i min(p_i, Q(i,...,i)).

Un mélange statique à m composantes est une loi
`Q = sum_{s=1}^m w_s product_t q_{t,s}` : son rang CP non négatif est au plus m.
Les facteurs peuvent dépendre de t ; imposer des facteurs identiques serait
une restriction supplémentaire, avant tout théorème de symétrisation. À T=2,
c'est exactement le rang non négatif d'une matrice de probabilités.

Un générateur à m états avec noyaux joints `K_t(y,s'|s)` peut changer de
composante au cours du temps. Ses probabilités sont données par un train de
tenseurs non négatif de dimension interne au plus m. L'horloge publique autorise
des noyaux différents à chaque pas. Ces conventions sont celles du laboratoire.
Les modèles homogènes sur une suite infinie et les HMM où l'émission dépend
seulement du nouvel état demandent des comparaisons séparées.

Toute coupure passé/futur d'un tel générateur a une factorisation non négative
à m termes. Cette nécessité ne fournit pas, à elle seule, une construction
compatible de toutes les transitions. Inversement, la séparation entre CP_m
et HMM_m ne prouve pas que toutes les factorisations de coupures de rang m
sont incompatibles : la contrainte CP impose une seule variable latente globale.
L'audit n'a pas résolu l'éventuelle suffisance du maximum des rangs non négatifs
des coupures pour une réalisation finie au même budget.

## Sources primaires rapprochées

### KR14/16 — région exacte à un composant

**Kaie Kubjas et Zvi Rosen**, *Matrix Completion for the Independence Model*.
[arXiv:1407.3254](https://arxiv.org/abs/1407.3254), v1 du 11 juillet 2014,
v2 du 28 avril 2016 ; [texte v2, 21 pages](https://arxiv.org/pdf/1407.3254v2).
Th.2.2, §4.1 Th.4.1 et §4.3 lus, avec les arguments de complétion.

Le Th.2.2 donne la condition `sum_i sqrt(a_i) ≤ 1` pour compléter une diagonale
en matrice de probabilités de rang un. Le Th.4.1 étend exactement cette condition
à un tenseur d'ordre T : `sum_i a_i^(1/T) ≤ 1`. Sur la frontière, les facteurs
symétriques réalisent les masses diagonales. La section sur les rangs supérieurs
donne des exemples, dont un cas de rang deux, et non une réduction générale de
l'optimum TV à des partitions. La numérotation ci-dessus est celle de v2 : une
référence plus ancienne à « Proposition 5.2 » ne doit pas être copiée telle quelle.

### KKKR16/17 — description semialgébrique et attribution

**Thomas Kahle, Kaie Kubjas, Mario Kummer et Zvi Rosen**, *The geometry of rank-one
tensor completion*. [arXiv:1605.01678](https://arxiv.org/abs/1605.01678), v1
du 5 mai 2016, v2 du 2 décembre 2016 ; SIAM J. Applied Algebra and Geometry
**1(1), 200–221 (2017)**,
[DOI 10.1137/16M1074102](https://doi.org/10.1137/16M1074102).
[Texte v2, 24 pages](https://arxiv.org/pdf/1605.01678v2), §4 Th.4.1 et 4.6 lus.

Le Th.4.1 reprend la région diagonale exacte et l'attribue à Kubjas–Rosen.
Le Th.4.6 la traduit en conditions polynomiales. La complétion est plus précise
qu'une simple borne de Hölder : toutes les diagonales satisfaisant l'inégalité
sont réalisables. Il reste une optimisation de l'intersection avec les plafonds
`a_i ≤ p_i` pour obtenir une valeur TV ; la formule du labo n'est pas présentée
comme une citation littérale de cet article.

### JSWZ13 — ressource aléatoire partagée et rang approché

**Rahul Jain, Yaoyun Shi, Zhaohui Wei et Shengyu Zhang**, *Efficient Protocols for
Generating Bipartite Classical Distributions and Quantum States*, IEEE Trans.
Information Theory **59(8), 5171–5178 (2013)**,
[DOI 10.1109/TIT.2013.2258372](https://doi.org/10.1109/TIT.2013.2258372).
[Manuscrit auteur, 14 pages](https://www.comp.nus.edu.sg/~rahul/allfiles/QStateGen.pdf),
introduction, Déf.1.2, Cor.1.1 et Th.1.3 examinés.

Le coût classique biparti exact est relié au logarithme du rang non négatif ;
la version approchée optimise ce rang sur les distributions voisines. Le texte
relie aussi l'approximation à l'information commune de Wyner. **Sa convention
d'erreur est la norme L1 sans le facteur 1/2** : une tolérance ε y correspond à
TV ≤ ε/2. Le Th.1.1 concerne le rang PSD et le coût quantique, pas le théorème
classique. Cette source établit le cadre de ressource de C3, mais ne donne pas
l'optimum diagonal sous un budget m, ni une réalisation séquentielle compatible.

### GSPeC19 — HMM et train de tenseurs

**Ivan Glasser, Ryan Sweke, Nicola Pancotti, Jens Eisert et J. Ignacio Cirac**,
*Expressive power of tensor-network factorizations for probabilistic modeling,
with applications from hidden Markov models to quantum machine learning*.
[arXiv:1907.03741](https://arxiv.org/abs/1907.03741), v1 du 8 juillet 2019,
v2 du 29 novembre 2019 ; NeurIPS 2019.
[Texte v2, 28 pages](https://arxiv.org/pdf/1907.03741v2), §3.1, propositions
de séparation et appendice 1.1 examinés.

Le texte étudie les inclusions et écarts de représentation entre factorisations
de probabilités. Attention au comptage : pour la convention HMM à émission
d'état utilisée dans sa conversion, un train de dimension r se transforme avec
au plus `min(d r,r²)` états, où d est la taille de l'alphabet. Un graphe à émission
de transition évite ce surcoût. Le laboratoire utilise précisément un noyau
joint émission/transition ; une affirmation « mêmes m états » doit le rappeler.
Les séparations de rang exact du texte ne donnent pas l'optimum TV pour D_p.

### BJLP13/16 — rang approché amorti et information commune

**Gábor Braun, Rahul Jain, Troy Lee et Sebastian Pokutta**, *Information-theoretic
approximations of the nonnegative rank*, ECCC TR13-158, révision 3,
manuscrit daté du **2 mars 2016**.
[Texte primaire, 31 pages](https://eccc.weizmann.ac.il/report/2013/158/revision/3/download/),
§2.1, exemple diagonal ouvrant §4 et énoncé du Th.4.1 lus ; la preuve complète
du théorème n'a pas été revérifiée.

Le Th.4.1 relie l'information commune au logarithme amorti du rang non négatif
sous erreur L1 globale, pour des puissances tensorielles d'une matrice. L'exemple
diagonal sépare rang exact et information commune. Cette métrique est pertinente,
contrairement à l'erreur maximale entrée par entrée, mais le régime est asymptotique
sur des **copies indépendantes de paires**. Ce n'est pas T observations d'un même
label persistant, ni la formule exacte à n,m,T finis proposée ici. La borne est
écrite pour des matrices non négatives avec erreur relative à leur masse ; toute
utilisation comme borne TV de probabilités doit vérifier leur normalisation.

### FGS06/10 — approximation de HMM et contrainte de réalisation

**Lorenzo Finesso, Angela Grassi et Peter Spreij**, *Approximation of stationary
processes by Hidden Markov Models*,
[arXiv:math/0606591, 23 juin 2006](https://arxiv.org/abs/math/0606591),
[texte, 22 pages](https://arxiv.org/pdf/math/0606591) ; puis *Two-step Nonnegative
Matrix Factorization Algorithm for the Approximate Realization of Hidden Markov
Models*, [arXiv:1007.3435, 20 juillet 2010](https://arxiv.org/abs/1007.3435),
[texte, 6 pages](https://arxiv.org/pdf/1007.3435). Sections de factorisation et
réalisation examinées, plus particulièrement §§II–V du second texte.

Leur approche factorise une matrice de Hankel de probabilités puis ajuste les
transitions en respectant les récurrences de réalisation. Elle montre pourquoi
une approximation matricielle et une approximation dynamique sont deux étapes
distinctes. L'objectif est une divergence de type KL/I-divergence, dans un cadre
stationnaire non contrôlé. L'optimisation NMF initiale est non convexe ; la
convergence conditionnelle d'une étape ne certifie pas un optimum global TV.
Ce n'est ni un théorème d'optimalité des partitions, ni une preuve d'incompatibilité
de toutes les petites factorisations possibles à horizon fini.

### F75 — antécédent ancien de la compatibilité positive

**Michel Fliess**, *Séries rationnelles positives et processus stochastiques*,
Annales de l'Institut Henri Poincaré, section B, **11(1), 1–21 (1975)**.
[Notice archivistique](https://www.numdam.org/item/AIHPB_1975__11_1_1_0/),
[texte primaire, avec couverture](https://www.numdam.org/article/AIHPB_1975__11_1_1_0.pdf).
Th.2.2 pp.4–6 et Th.3.1 pp.8–9, preuve et définitions, lus.

Sur un corps, le rang de Hankel détermine la dimension minimale d'une
représentation linéaire. Pour une représentation positive, le Th.3.1 demande
que les lignes ou colonnes soient contenues dans un cône positif polyédral
stable sous les décalages. La stabilité ajoute une exigence dynamique au rang.
La source traite une série sur tous les mots, avec transitions homogènes,
et pas l'optimum TV fini de cette session. Elle attribue l'inspiration du
critère à Heller ; l'original de Heller n'a pas été relu ici.

### V09/11 — réalisation HMM par ensemble stable de distributions

**M. Vidyasagar**, *The Complete Realization Problem for Hidden Markov Models:
A Survey and Some New Results*, Mathematics of Control, Signals, and Systems
**23(1), 1–65 (2011)**,
[DOI 10.1007/s00498-011-0066-7](https://doi.org/10.1007/s00498-011-0066-7).
[Manuscrit intégral déposé par l'auteur](https://www.researchgate.net/publication/220210303_The_complete_realization_problem_for_hidden_Markov_models_A_survey_and_some_new_results),
daté du 23 mars 2009 ; Th.4.1, §5 et Th.6.1 examinés. Les anciennes adresses PDF
UT Dallas redirigeaient vers une page web ; elles ne sont pas données comme
preuves d'un téléchargement réussi.

Le Th.6.1 caractérise la réalisabilité HMM d'une distribution de fréquences
par l'existence d'un ensemble convexe polyédral stable de distributions valides
qui la contient. Le rang de Hankel seul ne suffit pas en général. Les exemples
historiques sont discutés, avec une correction d'un argument ancien : ils
ne sont pas attribués ici comme des originaux indépendamment revérifiés.
Là encore, la cohérence de toutes les longueurs et l'homogénéité diffèrent du
budget fini, avec horloge libre, du laboratoire.

### SAMRB20 et DdCN19/20 — dictionnaire et précautions de rang

**Siddarth Srinivasan, Sandesh Adhikary, Jacob Miller, Guillaume Rabusseau et
Byron Boots**, *Quantum Tensor Networks, Stochastic Processes, and Weighted
Automata*, [arXiv:2010.10653v1, 20 octobre 2020](https://arxiv.org/abs/2010.10653),
[texte, 25 pages](https://arxiv.org/pdf/2010.10653v1), §3 lu. Les équivalences
stationnaires/infinies et la discussion de réalisation positive fournissent
un dictionnaire utile ; elles ne permettent pas de transférer une difficulté
infinie ou un résultat d'indécidabilité à une optimisation semialgébrique de
dimension finie.

**Gemma De las Cuevas et Tim Netzer**, *Mixed states in one spatial dimension:
decompositions and correspondence with nonnegative matrices*,
[arXiv:1907.03664](https://arxiv.org/abs/1907.03664), v2 du 16 avril 2020,
[texte, 18 pages](https://arxiv.org/pdf/1907.03664v2), Déf.12, §V et comparaisons
de rangs ciblés. Leur « separable rank » est une dimension de liaison d'une
décomposition en chaîne, pas le nombre de termes du mélange CP statique utilisé
ici. Le « cp-rank » de matrices complètement positives constitue encore une
autre terminologie. Aucun optimum TV diagonal n'a été identifié dans ce texte.

## Comparaison des énoncés internes avec les antécédents

| Énoncé à examiner | Trois antécédents les plus proches lus | Différence qui reste à démontrer et à auditer |
|---|---|---|
| Réduction CP_m à une partition de labels, chaque bloc produit symétrique | KR14/16 (région m=1) ; KKKR16/17 (complétion diagonale) ; JSWZ13 (rang non négatif approché) | Domination de toutes les masses diagonales, budget m conservé, m arbitraire ; aucune de ces sources ne fournit ici l'arrondi en axes proposé. |
| Valeur fermée pour D uniforme, n,m,T arbitraires | KR14/16 ; JSWZ13 ; Aaronson et al.2013, déjà lus au premier audit | Optimisation globale multi-composantes, massification de K labels complets et d'au plus un label partiel ; le cas n=2,m=1,T=2 reste explicitement connu. |
| Forme normale HMM en partitions successives et avantage strict sur CP_m | GSPeC19 ; FGS06/10 ; F75/V09/11 | Optimisation TV d'une cible diagonale sous nombre d'états fixe, horizon fini ; aucune implication automatique depuis les théorèmes généraux de représentation. |

Le candidat CP consiste à transformer chaque vecteur de contributions à une
diagonale en un vecteur porté par un seul axe, sans augmenter la masse totale
du tenseur symétrisé. Pour T=2 cela suggère un optimum en blocs symétriques de
rang un. L'extension à T utilise la norme ℓ_T et doit justifier chaque étape
d'arrondi, les zéros et la renormalisation. Cette description provient des
preuves de la session ; elle n'est pas attribuée aux articles.

La formule interne annoncée pour la cible uniforme définit

    C_m,T(K) = (m-r) q^T + r (q+1)^T,
    q = floor(K/m), r = K mod m,
    K = max { k ≤ n : C_m,T(k) ≤ n }.

Elle donne erreur zéro si K=n ; sinon, en posant
`x = (q^T+n-C_m,T(K))^(1/T)-q`, elle donne `1-(K+x^T)/n`.
L'audit bibliographique ne valide pas à lui seul cette optimisation.

Pour n=3,m=2,T=3, le coordinateur rapporte un HMM rationnel d'erreur **47/144**,
inférieure à la valeur CP candidate
`[1-(2^(1/3)-1)^3]/3 = 2^(2/3)-2^(1/3) = (2/3) epsilon_3`.
Le témoin et sa comparaison exacte appartiennent aux preuves/certificats
internes, non aux sources citées. Si vérifiés, ils établissent un avantage
strict de mémoire mise à jour pour cette cible. **Mise à jour en fin d'audit :**
le coordinateur rapporte aussi une preuve interne indépendante de l'optimum HMM
global `(13 sqrt(13)-41)/18`. Cette preuve distincte, et non le seul témoin
47/144, doit justifier l'optimalité. Aucun article donnant cette constante dans
ce problème n'a été identifié par les recherches ciblées ; ce fait ne certifie
pas sa priorité.

La minimalité annoncée doit rester **dans la famille des cibles diagonales et
les conventions présentes** : à T=2, HMM_m et CP_m coïncident ; à m=1, les
sorties sont produits ; à n≤m, la cible se réalise exactement. Cela exclut ces
cas comme séparations, sans établir une minimalité parmi tous les processus,
toutes les interfaces ou toutes les mesures de ressources.

La forme normale HMM proposée est plus forte que l'unifilarité usuelle : elle
demande `s_t=f_t(y_t)`, indépendant de l'état précédent, alors qu'un modèle
unifilaire permet `s_t=f_t(s_(t-1),y_t)`. Une preuve par choix du meilleur état
pour le suffixe constant, puis suppression des émissions qui ne contribuent
à aucune diagonale, doit conserver les masses de **chaque** mot constant,
normaliser les états inaccessibles et traiter les blocs vides. Elle ne doit pas
être formulée comme une préservation de toute la loi ou de toutes les expériences.
Le coordinateur propose en outre que l'ordre des partitions soit indifférent
pour cet objectif diagonal et que les répétitions d'un même bloc puissent être
symétrisées par moyenne géométrique normalisée. Ces corollaires ne sont pas
couverts par une source précise identifiée ici ; leur portée est l'objectif
diagonal, pas une équivalence de processus sous tests généraux.

## Recherche négative, lacunes et prochaine vérification

Les recherches ont combiné « diagonal », « nonnegative rank », « nearest »,
« total variation », « mixture of products », « disjoint supports », « tensor
train », « hidden Markov », « unifilar », « monochromatic words » et « positive
realization ». Beaucoup de résultats « total variation NMF » concernent une
pénalité spatiale de régularisation, sans rapport avec la distance probabiliste.
Les approximations de l'identité en erreur maximale entrée par entrée et les
approximations de Frobenius ne doivent pas être importées dans une loi normalisée
avec erreur L1 globale.

Des travaux de Montúfar sur les modèles de partitions et mélanges à supports
disjoints ont été repérés. Leur métrique annoncée est KL, et la recherche
renvoie à des sous-modèles donnant des bornes d'approximation. L'ouverture du
texte intégral de la thèse a échoué dans cet audit : cela reste une **piste à
lire**, pas une exclusion certaine d'antériorité.

Les anciennes réalisations positives méritent également une suite ciblée :
Heller (1965), Dharmadhikari et Nadkarni (1970), puis la comparaison entre rang
non négatif de Hankel et dimension positive. Une note Benvenuti–Farina (1998)
apparaît dans une source primaire récente, mais une correction publiée en 2006
a aussi été repérée ; aucun argument dépendant de cette note n'est utilisé ici.

La vérification bibliographique prioritaire suivante est de chercher un théorème
de **projection L1 d'une loi diagonale sur le modèle de classes latentes à m
classes**, y compris sous les noms « latent class approximation », « common
randomness approximation » et « bounded mixture order ». Pour la partie
dynamique, chercher l'optimisation conjointe des probabilités d'un ensemble de
mots constants à nombre d'états fixé, en distinguant transition déterministe,
unifilarité et remise à zéro sur l'observation. Ces lacunes restent substantielles.

Les PDF récupérés pour lecture restent dans `/tmp/finite-causal-audit/round2/`,
hors dépôt ; aucune redistribution, prise de contact ou publication n'a été
faite. Seul ce rapport a été ajouté pour cette mission.

## Complément borné — un état manquant, n=m+1

Ce complément examine le théorème de `proofs/one_missing_state.md`, lu après
sa création, ainsi que `partition_refresh.md` et `dynamic_three_symbol.md`.
Il conserve le statut **preuve interne, originalité non établie**. La recherche
a ciblé la mémoire finie, la distorsion prédictive, la compression des HMM et
la génération de distributions, sans ouvrir un programme quantique distinct.

### Antécédents additionnels réellement consultés

**Y23 — Chengran Yang et al.**, *Provably superior accuracy in quantum stochastic
modeling*, Physical Review A **108, 022411**, publié le 10 août 2023,
[DOI 10.1103/PhysRevA.108.022411](https://doi.org/10.1103/PhysRevA.108.022411).
[Texte intégral institutionnel](https://scholars.cityu.edu.hk/ws/portalfiles/portal/175182276/166097151.pdf) :
§§II–IV et appendice F, notamment Lemmes 7, 9 et Th.2, lus. C'est un
précurseur structurel proche : fusion des états causaux et remise à jour
indépendante de l'état antérieur pour une source markovienne. Son cadre est
unifilaire et prédictif ; son objectif est un taux de KL conditionnelle
stationnaire. Il ne fournit pas la domination diagonale de tous les noyaux
joints, les partitions variables avec le temps, ni leur optimum TV fini.

**WN10 — Hao Wu et Frank Noé**, *Probability Distance Based Compression of
Hidden Markov Models*, Multiscale Modeling & Simulation **8(5), 1838–1861
(2010)**, publication en ligne le **9 novembre 2010**,
[DOI 10.1137/090774161](https://doi.org/10.1137/090774161).
[Manuscrit primaire, 24 pages](https://publications.imp.fu-berlin.de/786/2/Stochastic_Compression_7.pdf),
§2 et §3.1, Déf.3.1/équation (3.1), Th.3.1(1–2) et début de sa preuve lus.
Le modèle est homogène à émission d'état (Remarque 2.1). Leur défaut local
d'opérateurs `D_TV(H1,H2,R)` donne
`2 TV(output_1:t) ≤ ||pi1-R pi2||_1 + t D_TV(H1,H2,R)`.
La compression minimise cette borne calculable, pas exactement la TV globale.
Ce texte est un antécédent direct du **cadre** de compression sous TV. Il ne
donne pas la formule uniforme n=m+1 dans la classe à horloge libre du labo.
La direction (3) du théorème n'est pas utilisée : sa preuve n'a pas été auditée.

**MZ05 — Neri Merhav et Jacob Ziv**, *On the Wyner-Ziv problem for individual
sequences*, [arXiv:cs/0505010v1, 4 mai 2005](https://arxiv.org/abs/cs/0505010),
[texte primaire, 21 pages](https://arxiv.org/pdf/cs/0505010v1). Définitions du
codeur/décodeur à états finis, fonction de distorsion et Th.1 lus ; argument
comparant codes à états finis et codes par blocs parcouru. Le nombre d'états
apparaît dans un terme de redondance `2 log M / ell`, avec un terme de délai
distinct. C'est un problème de transmission/reconstruction d'une séquence
d'entrée avec distorsion additive moyenne et information latérale. Le générateur
du labo ne reçoit pas cette entrée et minimise une distance entre lois complètes.
Un débit d'information ou une longueur de fenêtre ne se substitue donc pas au
nombre m d'états persistants sans réduction supplémentaire.

Deux autres textes complets ont été ouverts pour vérifier leur objet, sans
audit intégral :

- **Leonardo Banchi**, *Accuracy vs Memory Advantage in the Quantum Simulation
  of Stochastic Processes*, [arXiv:2312.13473](https://arxiv.org/abs/2312.13473),
  [PDF, 12 pages](https://arxiv.org/pdf/2312.13473), section de comparaison
  par fidélité, Eq.(24)–(27), ciblée. La lecture ne fournit pas une optimisation
  classique exacte en TV de la diagonale uniforme.
- **Chengran Yang, Marta Florido-Llinàs, Mile Gu et Thomas J. Elliott**,
  *Dimension reduction in quantum sampling of stochastic processes*,
  [arXiv:2404.10338](https://arxiv.org/abs/2404.10338),
  [PDF, 15 pages](https://arxiv.org/pdf/2404.10338), Th.1–2 et début de
  l'appendice B ciblés. Il s'agit de troncature de coefficients de Schmidt
  et de taux de divergence de fidélité de q-samples ; les bornes ne sont pas
  des formules d'optimum parmi tous les générateurs classiques à m états.

Han–Verdú, *Approximation Theory of Output Statistics* (1993), et Banse et al.,
*Memory-dependent abstractions of stochastic systems through the lens of
transfer operators*, arXiv:2502.04240, ont été repérés. Leurs textes primaires
n'ont pas été examinés suffisamment dans ce complément : ils restent des
pistes, et aucune exclusion d'antériorité ne repose sur eux.

### Portée exacte de l'extension interne

La cible est uniforme sur les n=m+1 mots constants de longueur T≥2. L'infimum
porte sur tous les noyaux joints à m états, initialisation comprise, avec
horloge externe, sans graine persistante supplémentaire. L'objectif porte
sur la loi complète non conditionnée ; la première marginale peut être biaisée.
Ces conditions correspondent aux conventions du laboratoire et diffèrent
des trois antécédents principaux Y23, WN10 et MZ05.

Le résultat interne combine trois étapes supplémentaires, dont la combinaison
exacte n'a pas été retrouvée dans les sources consultées :

1. Le programme linéaire sur l'initialisation permet de choisir un optimum
   qui couvre m labels au plafond 1/(m+1) et un label partiellement. C'est une
   assertion d'**existence** d'un optimum de cette forme, pas d'unicité de tous
   les modèles optimaux.
2. Une paire contenant deux labels pleins demanderait une masse initiale
   d'au moins `(m+2)/(m+1)>1`. Les paires utiles forment donc une étoile autour
   du label partiel. Le qualificatif « rare » décrit une masse sous Q ; il
   ne change pas la loi uniforme cible.
3. La concavité jointe de
   `r log(1-exp(-log(1+u)/r))`, puis la symétrie des labels pleins, permettent
   de choisir des comptes d'occurrences équilibrés. La perspective concave
   est un outil classique ; l'application à cette réduction combinatoire et
   à cet objectif doit être évaluée séparément pour sa priorité.

En posant `N=T-1=mk+s`, les comptes sont k ou k+1, et seuls les comptes
strictement positifs interviennent dans les équations. Avec
`ell=min(m,N)`, le texte définit `t_j(lambda)` par

    lambda t_j^(r_j+1) + t_j = 1,
    lambda + sum_{r_j>0} t_j^(-r_j) = 1 + ell.

La racine pertinente satisfait `0<lambda<1` et `0<t_j<1`. L'erreur annoncée
est `1/(m+1) - lambda/(m+1) product_j (1-t_j)^r_j`.
Quand N=mk avec k≥1, elle devient

    (m+1)t^(k+1) - (m-1)t - 1 = 0,
    E = 1/(m+1) - (1-t)^T/[1+(m-1)t].

Les domaines sont indispensables : T=1 est séparé, les comptes nuls sont
inactifs, et la spécialisation divisible emploie k≥1. Les contrôles m=1,
T=2 et m=2,T=3 concordent algébriquement avec les cas précédents. Le texte
n'affirme heureusement pas une irrationalité générale de l'optimum ; la
coïncidence de l'infimum rationnel avec le minimum réel vient de la densité
et de la continuité à horizon fini. Cette relecture bibliographique n'est
pas une preuve formelle ni une validation exhaustive de l'optimisation.

### Conclusion de ce complément

Il existe désormais des précurseurs directs qu'il faut citer avant toute
présentation : **Y23 pour la fusion optimale et le reset dans un cadre
prédictif**, **WN10 pour la compression HMM contrôlée par TV**, et **KR14/16
pour la géométrie diagonale produit**. La formule exacte n=m+1, tous m,T, sous
les conventions présentes n'a pas été identifiée dans ces textes. Cela justifie
une poursuite ciblée et une revue contradictoire ; cela ne suffit pas à établir
une percée majeure ou une priorité scientifique.
