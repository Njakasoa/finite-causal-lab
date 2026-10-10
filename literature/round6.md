# Préparations adverses et mémoire de répétition — audit primaire ciblé

10 octobre 2026. Recherche bornée à trois nouveaux textes primaires proches,
avec lecture des passages et preuves indiqués ci-dessous. Cette note ne
conclut pas à une priorité scientifique et ne remplace pas la preuve interne
de la nouvelle forme normale.

## 1. Modèle effectivement audité

Un adversaire choisit i parmi n labels. Un encodeur informé E(s|i) prépare
un des m états initiaux comptés. Ensuite, un unique générateur Q, à m états
et noyaux joints émission/transition dépendant du temps, produit T sorties.
Il ne reçoit plus i. Les tirages frais privés sont permis ; ni graine
commune gratuite entre encodeur et générateur, ni stockage persistant
externe ne sont permis. Le succès est

    σ = min_i Σ_s E(s|i) Pr_Q(i^T | s).

L'erreur TV conditionnelle maximale vaut exactement 1−σ. Pour un Q fixé,
remplacer chaque E(·|i) par un état maximisant Pr_Q(i^T|s) augmente tous
les succès simultanément. L'encodeur peut donc être déterministe.

Ce problème diffère du précédent, où une unique loi initiale était choisie
pour approcher la loi non conditionnelle Σ_i p_i δ_(i^T). Il diffère aussi
d'un modèle sans encodeur informé, où les n lois conditionnelles du
simulateur seraient identiques dès le départ.

## 2. Trois textes primaires nouveaux et limites exactes des réductions

### 2.1 Stockage classique, enveloppes convexes et gains moyens

Péter E. Frenkel et Mihály Weiner, *Classical information storage in an
n-level quantum system*, Communications in Mathematical Physics
340(2):563–574, 2015, [DOI](https://doi.org/10.1007/s00220-015-2463-0).
[Préprint v3](https://arxiv.org/pdf/1304.5723v3), 4 décembre 2014 ; v1 du
21 avril 2013. Lus : pp.2–8, définitions 1–2, théorème 3 et preuve entière.

Le théorème 3 identifie les enveloppes convexes de deux ensembles de
canaux, classique et quantique, à dimension de stockage fixée. Le modèle
évalue un gain linéaire moyen avec une loi d'entrée fixée. La preuve emploie
des discriminants mixtes et un couplage pour obtenir une combinaison de
canaux classiques déterministes. Elle ne caractérise pas les canaux
individuels sans convexification. Cette distinction empêche une réduction
directe à notre maximin : une graine commune peut précisément réaliser la
combinaison de protocoles, alors que son maintien n'est pas gratuit dans
notre modèle. Le résultat est un antécédent pertinent sur le stockage et
les jeux de transmission, sans contrainte de T sorties à mémoire comptée.

### 2.2 Rang non négatif approché de l'identité : décision d'égalité

Olivier Lalonde, Nikhil S. Mande et Ronald de Wolf, *Tight Bounds for the
Randomized and Quantum Communication Complexities of Equality with Small
Error*, FSTTCS 2023, LIPIcs 284, article 32,
[DOI et notice](https://doi.org/10.4230/LIPIcs.FSTTCS.2023.32),
[texte intégral](https://drops.dagstuhl.de/storage/00lipics/lipics-vol284-fsttcs2023/LIPIcs.FSTTCS.2023.32/LIPIcs.FSTTCS.2023.32.pdf).
Lus : modèles et énoncés pp.2–4, théorème 7, corollaire 8 et preuve du
théorème 7/protocole 1 p.8.

Le théorème 7 donne un protocole privé d'Equality sur des entrées de b bits
de coût au plus log₂(b/ε²)+4 ; le corollaire 8 en déduit
`rank⁺_ε(I_(2^b)) ≤ 16b/ε²`, pour 0<ε<1/2. L'identité est ici la matrice
d'acceptation de la fonction booléenne Equality. L'approximation est
entrée par entrée ; la factorisation n'est pas celle d'un canal de
probabilité normalisé. Chaque joueur dispose de son entrée et d'un calcul
local non borné. Ce résultat ne fournit ni répétition conditionnelle de
labels, ni contrainte de mémoire pendant chaque émission. La coïncidence
du mot « identité » ne permet donc pas d'appliquer ce corollaire à σ.

### 2.3 Discrimination séquentielle : réussite de tous les observateurs

János Bergou, Edgar Feldman et Mark Hillery, *Extracting information from a
qubit by multiple observers: Toward a theory of sequential state
discrimination*, Physical Review Letters 111, 100501 (2013),
[DOI](https://doi.org/10.1103/PhysRevLett.111.100501),
[préprint v2](https://arxiv.org/pdf/1305.4290v2), 4 septembre 2013 ; v1 du
18 mai 2013. Lus : pp.1–4, équations (1)–(17) et leur dérivation ; supplément
pp.5–6 non audité ici.

Plusieurs observateurs reçoivent successivement un qubit préparé dans
l'un de deux états purs non orthogonaux fixés. Leur discrimination est
sans erreur mais autorise une réponse inconclusive. Sous la contrainte
explicite d'échecs équiprobables entre les deux entrées, l'équation (17)
donne `(1−s^(1/L))^L` pour la réussite de L observateurs, s étant le
recouvrement initial. Les auteurs distinguent cette contrainte d'une
optimisation moyenne permettant de sacrifier une entrée. Le problème est
structurellement proche d'une réussite répétée sur la même préparation,
mais ses encodages fixés, son espace quantique et l'interdiction d'erreur
empêchent une réduction au codage classique optimisé avec n>m.

## 3. Deux vérifications autonomes qui excluent des réductions trop faibles

### 3.1 Une seule factorisation du canal de mots ne compte pas la mémoire

Le canal i→mot complet d'un protocole admissible se factorise certes
par ses m états initiaux. La réciproque est fausse si le décodeur de mots
est arbitraire : partitionner les labels en m blocs équilibrés, transmettre
le bloc, puis tirer uniformément un label j du bloc et retourner j^T
donne un canal de rang non négatif au plus m, de succès
`1/ceil(n/m)` pour tout T. Ce décodeur doit cependant conserver le j tiré
pendant toute la production ; la factorisation initiale ne compte pas
cette mémoire. Les seules contraintes d'une coupure ne suffisent donc pas.

À T=1, `σ=1/ceil(n/m)` est bien l'optimum privé. Après choix d'un encodeur
déterministe, au moins une ligne de décodage dessert ceil(n/m) labels ;
leur probabilité minimale est au plus l'inverse de ce nombre. Les blocs
équilibrés avec tirage uniforme atteignent cette valeur. Cette preuve est
élémentaire ; elle n'est pas attribuée aux articles ci-dessus.

### 3.2 Une graine commune persistante change exactement la réponse

Si l'encodeur et Q disposent gratuitement d'une même graine accessible
pendant tout l'horizon, alors

    σ_public = min(1,m/n), pour tout T≥1.

Pour chaque graine z, poser v_(s,i,z)=Pr_Q(i^T|s,z). Les événements i^T
étant disjoints, Σ_i v_(s,i,z)≤1. Ainsi

    Σ_i Pr(i^T|i,z) ≤ Σ_i max_s v_(s,i,z)
                       ≤ Σ_s Σ_i v_(s,i,z) ≤ m.

Moyenner sur z puis utiliser min≤moyenne donne la borne. Pour m<n,
choisir publiquement et uniformément un sous-ensemble de m labels. Si i
est retenu, encoder son indice et le répéter exactement avec cet état et
la graine ; sinon l'échec est permis. Chaque i est retenu avec probabilité
m/n. Pour m≥n, la mémorisation exacte suffit.

En particulier, n=3,m=2,T=1 donne succès privé 1/2 contre succès public
2/3. Une preuve passant gratuitement à l'enveloppe convexe des stratégies
résoudrait un autre problème. Frenkel–Weiner éclaire ce point, sans être
cité comme source de la formule séquentielle démontrée ici.

## 4. Partie statique déjà couverte par un outil connu

Pour un état latent conservé, les sorties sont conditionnellement
indépendantes, avec des lois éventuellement différentes suivant le temps.
L'encodeur déterministe affecte chaque label à un des m composants.
Pour un bloc de k labels, Hölder impose que les masses diagonales d_i
satisfassent `Σ_i d_i^(1/T)≤1`. Donc `min_i d_i≤k^(−T)` ; des facteurs
uniformes sur ce bloc atteignent cette borne. Un bloc contient au moins
ceil(n/m) labels et une partition équilibrée suffit :

    σ_static = ceil(n/m)^(−T).

Pour T≥2, la région complète de diagonales de rang un est précisément le
théorème 4.1 de Kaie Kubjas et Zvi Rosen, *Matrix Completion for the
Independence Model*, [arXiv:1407.3254v2](https://arxiv.org/pdf/1407.3254v2),
28 avril 2016, pp.16–17 ; énoncé et preuve déjà audités dans round4–round5.
La formule statique ci-dessus en est une conséquence simple, avec
affectation des labels et principe des tiroirs. Elle ne constitue pas à
elle seule une cible crédible de nouveauté.

## 5. Portée précise de la cible dynamique restante

La forme normale proposée comporte T partitions : la première représente
l'encodage initial, puis T−1 mises à jour. Si cette réduction est établie
pour le modèle conditionnel, le succès du label i est un produit de T
probabilités de blocs. Écrire n=mq+r, 0≤r<m, et

    S=(m−r)q log q+r(q+1)log(q+1).

Pour n>m, la moyenne géométrique des n succès et l'inégalité
arithmético-géométrique dans chaque bloc donnent directement

    σ ≤ exp(−T S/n).

En effet, une partition contribue au plus
`exp(−Σ_B |B|log|B|)` au produit de tous les succès ; les tailles équilibrées
minimisent la somme. L'égalité exige des blocs équilibrés, des émissions
uniformes dans chaque bloc et un même nombre de participations aux grands
blocs pour chaque label. Pour 0<r<m, cela exige

    n divise T r(q+1).

Cette condition est suffisante dans le modèle des partitions. Poser
L=r(q+1), g=gcd(n,L). Sur le cercle de n labels, prendre à l'instant t les
L labels consécutifs commençant en tL modulo n comme grands blocs,
découpés en r groupes de q+1 ; découper le complément en groupes de q.
Sur n/g instants, chaque label appartient exactement L/g fois à un grand
bloc. Répéter ce calendrier couvre tous les T divisibles par n/g. Pour
r=0, les blocs de taille q donnent déjà l'égalité à chaque T. Pour m≥n,
les singletons donnent σ=1 sans recours à la formule avec blocs vides.

Ces calculs sont des déductions internes explicites, pas des énoncés
trouvés dans les trois sources nouvelles. L'étape nécessitant une preuve
propre reste la réduction simultanée de tous les succès conditionnels
d'un générateur arbitraire à ces T partitions. La forme normale pour une
loi initiale unique ne doit pas être invoquée sans vérifier cette portée.

## 6. Conclusion bornée de l'audit

Les outils de rang non négatif, les jeux de transmission à gain moyen et
la discrimination séquentielle donnent des comparaisons utiles, mais
aucun des passages primaires examinés ne couvre le théorème conditionnel
avec encodeur informé, absence de graine commune et mémoire comptée à
chaque sortie. La valeur statique est une conséquence d'un résultat connu.
La borne entropique et son calendrier d'égalité deviennent élémentaires
une fois la forme normale conditionnelle prouvée ; c'est cette dernière
réduction qui porte l'essentiel de la question structurelle.

L'absence d'un antécédent couvrant dans cet audit limité n'établit aucune
originalité. Les résultats de communication sur Equality ne sont pas une
preuve de couverture ; les résultats quantiques à deux préparations ne
sont pas une preuve d'extension. Aucune publication ni prise de contact
n'a été effectuée.

## 7. Relecture contradictoire de la preuve conditionnelle complète

Relecture du 10 octobre 2026, bornée à six minutes. Le fichier
`proofs/preparation_robust_encoding.md` a été lu entièrement, §§1–7.
Aucune recherche bibliographique supplémentaire. Cette section remplace
le statut « forme normale encore à vérifier » de §§5–6 par le constat
suivant : **pas de faille mathématique identifiée dans la preuve fournie**,
sous ses conventions explicites. Ce constat n'établit pas sa nouveauté.

**Encodeur.** Pour Q fixé, chaque ligne E(·|i) se choisit indépendamment.
Maximiser une fonction linéaire sur cette ligne fournit un état f₀(i)
qui domine le succès antérieur de cette préparation. Il n'y a ni
contrainte marginale globale sur E ni injectivité imposée ; sans cette
indépendance des lignes, l'argument ne serait plus automatique. Le texte
ne suppose aucune de ces contraintes supplémentaires.

**Domination simultanée avant élagage.** Avec les noyaux futurs fixés,
noter V_(t+1)(s,i) la probabilité du suffixe i^(T−t) depuis s. Si e_t(i|s)
est la probabilité d'émettre i, remplacer tous les successeurs après i
par un maximiseur f_t(i) transforme

    Σ_(s') Q_t(i,s'|s) V_(t+1)(s',i)
    en e_t(i|s) max_(s') V_(t+1)(s',i).

La seconde quantité est au moins la première pour chaque s et chaque i.
Les redirections des différents labels conservent leurs masses
d'émission et donc la normalisation des lignes. L'induction arrière
justifie bien la domination de tous les mots constants depuis tous les
états initiaux. Réoptimiser f₀ après ces redirections est licite.

**Portée exacte de l'élagage.** Après choix de f₀, le trajet associé au
succès de la préparation i visite uniquement f_(t−1)(i) avant le tour t.
Supprimer l'émission i d'une autre ligne ne peut donc modifier ce succès.
Redistribuer la masse supprimée dans le bloc utile ne diminue aucune
émission utilisée par un trajet constant pertinent. Une ligne de bloc
vide n'est visitée par aucun de ces trajets ; les trajectoires ayant déjà
commis une erreur peuvent y parvenir sans affecter le raisonnement.
Le texte conserve correctement les n succès depuis l'encodeur choisi,
et ne revendique plus la domination depuis chaque état initial après
cette étape. Aucun échange illégitime de ces deux quantificateurs relevé.

**Ressources et quantificateurs.** Le reset dépend du label qui vient
d'être émis, à l'intérieur du noyau joint émission/transition autorisé ;
aucune copie persistante de ce label n'est conservée hors des m états.
Le temps est fourni par l'horloge externe explicitement admise. Le
passage de max_i aux distributions p emploie un même E,Q : convexité de
TV pour la borne, préparations ponctuelles pour l'égalité. À politique
déterministe et préparation fixées, l'interface modulaire est une
bijection causale des transcripts ; conditionner sur les aléas du
testeur donne la borne pour les politiques randomisées. La politique
nulle fournit la borne inverse, même si d'autres politiques révèlent i
par leurs actions. Cela ne donne pas au simulateur un accès gratuit à i.

**Graine et cas limites.** Le §7 précise correctement que la préparation
est choisie avant la graine publique pour `min_i E_θ R_i(θ)` ; le cas
`E_θ min_i R_i(θ)` est traité séparément et revient à s_*. À T=1,
aucune redirection n'est nécessaire : l'encodage et l'élagage fournissent
la partition unique et la valeur privée `1/ceil(n/m)`. À m=1, la valeur
est n^(−T) ; à n≤m elle vaut un. La divisibilité, la stricte inégalité
hors divisibilité grâce à la compacité, et la construction cyclique
sont cohérentes avec ces limites. Pas de correction demandée.

## 8. Deux tours : pont spectral et conséquence classique sur les chemins

Audit supplémentaire borné à dix minutes. **La formule proposée est
cohérente, mais ses outils spectraux possèdent des antécédents couvrants.**
L'identification du modèle de simulation avec ces objets doit rester
distinguée d'un nouveau théorème spectral.

### 8.1 Antécédent direct du pont : étiquetage α-normal

Linyuan Lu et Shoudong Man, *Connected Hypergraphs with Small Spectral
Radius*, [arXiv:1402.5402v3](https://arxiv.org/pdf/1402.5402v3), 7 mars 2014
(v1 : 21 février 2014). Le PDF porte aussi une date interne « January 29,
2018 » ; elle ne remplace pas la date de version du dépôt.
Lus intégralement : définitions 1–4, lemmes 3–4 et leurs preuves, pp.3–6.

Leur matrice d'incidence pondérée a somme un à chaque sommet ; le produit
sur chaque hyperarête vaut α. Le lemme 3 construit ces poids depuis un
vecteur de Perron ; le lemme 4 borne le rayon lorsque les produits sont
au moins α. Pour un graphe biparti de matrice A, spécialiser à r=2 donne
exactement le succès optimal `α=||A||₂^(−2)`. Pour T partitions, prendre
l'hypergraphe T-parti des blocs, avec un label par hyperarête : la même
méthode donne `α=((T−1)!/ρ)^T` pour un calendrier fixé. Leur définition
exclut les hyperarêtes répétées ; leur preuve s'étend terme à terme aux
multiplicités. Les composantes sont traitées séparément. La partie
**stricte** du lemme 4 n'est pas utilisée sur un objet déconnecté.

### 8.2 Vérification du pont dans les conventions du laboratoire

Poser `A_ab=|P_a∩Q_b|`, avec blocs vides éventuellement ajoutés pour
obtenir m lignes et m colonnes. Chaque label i correspond à une arête,
éventuellement parallèle, et porte deux probabilités x_i,y_i. Les x
somment à un aux sommets de gauche, les y à un aux sommets de droite.
Pour une composante non triviale, des vecteurs singuliers positifs u,v
associés à son rayon λ fournissent

    x_i=v_b/(λu_a),   y_i=u_a/(λv_b),   x_i y_i=λ^(−2).

Les lignes se normalisent grâce à Av=λu et Aᵀu=λv. Le cas déconnecté
exige des vecteurs locaux, car un vecteur de Perron global peut s'annuler
sur certaines composantes. L'optimum global du calendrier est celui de
la composante de plus grand rayon. Tout tableau entier non négatif de
somme n se réalise par deux partitions de n labels, donc

    s_*(n,m,2)=1 / min_{A∈N₀^(m×m), Σ_ab A_ab=n} ||A||₂².

Il s'agit d'une application de l'outil précédent au modèle de préparation,
et non d'une nouvelle caractérisation autonome du rayon spectral.

### 8.3 Source primaire du minimum parmi les arbres

László Lovász et József Pelikán, *On the eigenvalues of trees*, Periodica
Mathematica Hungarica 3:175–182, mars 1973,
[notice éditeur](https://doi.org/10.1007/BF02018473), reçu le 27 octobre
1971. La notice et le PDF scanné déposé par l'auteur ont été ouverts,
mais le corps du scan n'a pas été lisible par les outils disponibles :
aucun numéro de théorème original n'est donc affirmé ici.

Une preuve primaire alternative a été lue : Péter Csikvári, *On a poset of
trees*, Combinatorica 30(2):125–137 (2010),
[manuscrit auteur](https://csikvarip.web.elte.hu/csikvarin2002uj.pdf).
Le corollaire 4.8(a), p.9 du manuscrit, donne le minimum au chemin parmi
les graphes connexes de même ordre ; la remarque 4.9 l'attribue à
Lovász–Pelikán. Chaîne de preuve lue : théorème 2.4 et corollaire 2.5,
pp.3–4 ; lemmes 4.3–4.4, corollaire 4.5, théorème 4.6 et corollaires
4.7–4.8, pp.6–9. Les déplacements d'arbres augmentent les nombres de
marches fermées ; leur croissance asymptotique donne le rayon spectral.

### 8.4 Conséquence pour n<2m, avec la contrainte bipartie vérifiée

Poser c=2m−n>0 et L=ceil(n/c). La matrice A est l'adjacence bipartie
d'un multigraphe sur 2m sommets, et son rayon est ||A||₂. Une multiplicité
au moins deux donne déjà ||A||₂≥2 ; un cycle simple donne également un
rayon au moins deux. Une forêt de chemins fournit une valeur strictement
inférieure à deux, donc un minimiseur peut être cherché parmi les forêts
simples. Une telle forêt possède exactement c composantes, isolés inclus.
L'une contient au moins L arêtes ; le théorème classique et la croissance
du rayon des chemins donnent alors

    ||A||₂ ≥ 2 cos(π/(L+2)).

Pour atteindre la borne, distribuer n arêtes en c chemins dont les
longueurs diffèrent d'au plus un. Le total des sommets vaut n+c=2m.
Les chemins à nombre pair de sommets ont des parts biparties égales ;
ceux à nombre impair de sommets ont un déséquilibre d'une unité. Le
nombre de ces derniers est pair, puisque le total des sommets est pair.
En orienter la moitié dans chaque sens donne exactement m sommets de
chaque côté, y compris lorsque certains chemins sont des isolés. Ainsi

    s_*(n,m,2)=1 / [4 cos²(π/(ceil(n/(2m−n))+2))],  n<2m.

Le cas n≤m se réduit bien à un succès égal à un. Les forêts de chemins
équilibrées constituent des optimiseurs ; cet argument ne caractérise
pas tous les optimiseurs et ne doit pas être présenté comme une unicité.

### 8.5 Classement après cette recherche

La formule de faible densité est une conséquence courte de l'extrémalité
classique du chemin, avec une vérification de bipartition. Le pont pour
calendrier fixé est couvert par l'étiquetage α-normal. Les recherches
sur « minimum spectral norm / prescribed sum / nonnegative integer
matrices » n'ont pas identifié ici une formule générale supplémentaire.
Ce résultat négatif limité n'établit aucune nouveauté de l'identification
avec le problème de préparation. La forme normale du simulateur reste
le maillon spécifique à notre modèle ; les corollaires spectraux doivent
être attribués et présentés comme applications.

## 9. Traduction exacte pour tous les horizons et arêtes répétées

Complément de portée à la demande du parent. Il explicite l'application
du résultat déjà attribué en §8.1 ; il ne propose pas un nouvel outil
spectral. Fixer T≥2 partitions P₀,…,P_(T−1). Les sommets sont les couples
(t,B), où B est un bloc non vide de P_(t−1). Le label i donne une
hyperarête indexée

    e_i={(1,P₀(i)), …, (T,P_(T−1)(i))}.

Les copies temporelles sont distinctes : chaque arête a exactement T
sommets, un dans chaque part. Deux labels peuvent donner le même ensemble
de sommets ; ils restent deux arêtes indexées, car ils désignent deux
émissions différentes. Oublier cette multiplicité changerait le problème.
Réciproquement, tout tel multihypergraphe T-parti, avec n arêtes et au plus
m sommets non isolés par part, définit ces partitions de ses arêtes.

Pour un label i, poser B((t,P_(t−1)(i)),e_i)=b_t(i). Les contraintes de
normalisation dans les blocs deviennent exactement

    Σ_(i:v∈e_i) B(v,e_i)=1,

et le succès conditionnel de i est `Π_(v∈e_i) B(v,e_i)`. La forme normale
opérationnelle démontrée dans le fichier relu en §7 donne donc une
équivalence, et non seulement une relaxation, avec cette optimisation
d'incidences. Les probabilités peuvent être nulles dans la classe initiale ;
un optimum strictement positif sur chaque incidence existe pour chaque
calendrier, par la construction ci-dessous.

Pour éviter toute ambiguïté de convention, définir

    R_T(H)=max_{z≥0, Σ_v z_v^T=1} T Σ_(i=1)^n Π_(v∈e_i) z_v.

La convention de Lu–Man utilise T! devant la somme ; son rayon est donc
`ρ_LM=(T−1)! R_T`. À T=2, R₂ est le rayon de la matrice d'adjacence
bipartie, donc la norme spectrale de sa matrice rectangulaire A.

La spécialisation donne exactement

    max_B min_i Π_(v∈e_i) B(v,e_i)=R_T(H)^(−T).

**Vérification des multiplicités.** Si chaque produit vaut au moins α>0,
l'inégalité arithmético-géométrique appliquée séparément à chaque arête
indexée donne, pour tout z≥0,

    T Σ_i Π_(v∈e_i) z_v
      ≤ α^(−1/T) Σ_i Σ_(v∈e_i) B(v,e_i) z_v^T
      = α^(−1/T) Σ_v z_v^T.

La borne reste donc vraie avec répétitions. Pour une composante connexe
non vide, choisir un maximiseur de Perron strictement positif z et noter
R son rayon dans notre convention. Les équations stationnaires sont

    Σ_(i:v∈e_i) Π_(u∈e_i) z_u = R z_v^T.

Définir `B(v,e_i)=Π_(u∈e_i)z_u / (R z_v^T)` : les sommes aux sommets
valent un et chaque produit vaut R^(−T). Toutes les sommes comptent
explicitement les copies ; aucun passage de la preuve ne requiert des
arêtes distinctes. L'existence positive s'obtient comme dans le cas
simple : si le support d'un maximiseur omet un sommet d'une composante
connexe, une arête qui traverse son support donne un gain d'ordre ε^k,
avec 1≤k<T, contre un coût de renormalisation d'ordre ε^T.

Sur une union de composantes, R_T(H) est le maximum de leurs rayons.
Construire les poids dans chaque composante fournit l'optimum global
annoncé ; aucun vecteur global strictement positif n'est requis. Notre
usage ne demande aucune assertion stricte du lemme 4 de la source.

À T=1, traiter directement les arêtes singleton répétées : R₁(H) est le
plus grand nombre de labels dans un bloc et le succès vaut son inverse.
Il n'est pas nécessaire d'étendre un théorème de Perron hypergraphique à
cet horizon dégénéré.

La minimisation sur tous les calendriers devient ainsi une minimisation
de R_T sur cette classe de multihypergraphes T-partis à taille de parts
bornée. Les nouveaux résultats éventuels devront porter sur cette
optimisation combinatoire contrainte, ou sur son interprétation
opérationnelle, en conservant l'attribution de l'outil d'incidences.

**Relecture finale de l'extension pondérée.** Le fichier
`proofs/partition_hypergraph_bridge.md` a ensuite été lu entièrement.
La perturbation de toutes les coordonnées nulles donne bien un gain
positif d'ordre δ^k avec k<T sur une arête traversante, contre un coût
de normalisation O(δ^T). La connexité et d_e>0 justifient cette étape.
La stationnarité pondérée et les produits `d_e/Lambda^T` sont corrects ;
la décomposition en composantes utilise correctement l'homogénéité.

Pour la partie initiale unique, fixer les poids des autres parties donne
`a_i≥s d_i/Π_t b_t(i)`. Leur somme peut valoir un exactement lorsque
`s Σ_i d_i/Π_t b_t(i)≤1`, en distribuant la masse initiale restante.
Optimiser les autres poids donne s_max=1/C_P(d), d'où
`C_P(d)=Lambda(H_P,d)^T`. Le facteur `(T−1)!` de la source est conservé.

Deux précisions ont été transmises au parent : à T=2, la matrice du
problème pondéré est `A_ab=Σ_(e reliant a,b) sqrt(d_e)` et non la matrice
entière non pondérée ; si toutes les exigences sont nulles, traiter
directement `C_P(0)=0`, sans écrire un minimum de rapports sur un ensemble
d'arêtes vide. Aucune autre objection mathématique identifiée.
