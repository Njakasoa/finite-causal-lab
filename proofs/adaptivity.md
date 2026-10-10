# Tests adaptatifs, mémoire du contrôleur et feedback

Date : 2026-10-10. Statut : preuve analytique et reproduction structurelle.
Aucune nouveauté revendiquée ; les normes de tests adaptatifs et leur composition
ont des antécédents identifiés dans l'audit. Le résultat central mémoire-erreur
du jalon est dans `memory_minimax.md`.

## 1. Modèle et ressources

P et Q sont des transducteurs classiques finis de même interface. À chaque tour
t=1,...,T, une action u_t dans U précède une observation y_t dans Y, avec noyau
`K_t(y,s'|s,u)`. Le temps est accessible gratuitement ; les distributions
initiales sont fixées, et ne partagent pas d'aléa avec le testeur. Il n'y a pas
d'observation publique préalable. Le transcript est
`H_T=(u1,y1,...,uT,yT)`.

`Delta_ol` est le maximum de TV pour un mot d'actions fixé avant l'expérience.
`Delta_ad` est le maximum sur toutes les politiques causales. Un contrôleur
déterministe à m états persistants satisfait

`u_t=g_t(r_(t-1)), r_t=f_t(r_(t-1),y_t)`, avec r dans un ensemble de taille m.

Son état initial est fixe, indépendant de la source. `Delta_m` restreint la
sélection des actions à ces contrôleurs, en autorisant aussi leurs versions à
tirages frais privés. L'observateur final a accès à tout H_T : **m ne borne que
la mémoire de sélection en ligne des actions, pas la taille d'un enregistreur
de transcript ni la mémoire de lecture finale**. Une distance bornant toute
la mémoire du testeur serait une autre notion. Les paramètres des tables et
l'horloge ne sont pas compris dans m.

Pour des préparations multiples, les mêmes énoncés s'appliquent séparément à
chaque préparation fixée, puis au supremum sur celles-ci. Une préparation
aléatoire munie d'un signal initial accessible au testeur exige de réexaminer
le premier choix d'action ; ce n'est pas l'interface utilisée ici.

## 2. Théorème de conversion sharp

Soient a=|U|>=1, b=|Y|>=1, m>=1 et T>=1. Alors

`Delta_ol <= Delta_m <= min(1, min(m,a,b)^(T-1) Delta_ol)`,

et, sans contrainte de mémoire du contrôleur,

`Delta_ad <= min(1, min(a,b)^(T-1) Delta_ol)`.

Si b>=2, le facteur multiplicatif est optimal pour chaque T,a,b,m. Un modèle
à mémoire limitée de la source n'est pas supposé dans cette borne. Les exemples
qui la saturent sont néanmoins de taille constante lorsque les alphabets le
sont. Pour T=1, toutes ces distances sont égales. Pour b=1, elles sont toutes
nulles ; la valeur du facteur n'a alors pas de sens comme ratio de distances
strictement positives. Pour a=1 ou m=1, la conversion a le facteur 1.

### Réduction des contrôleurs randomisés

Sur un horizon fini, on peut pré-échantillonner les tirages indépendants dans
chaque table (t,r) de choix d'action et (t,r,u,y) de transition. Un seul élément
de chacune de ces tables est utilisé à un temps donné. Conditionner sur ces
tables produit un contrôleur déterministe à m états, possiblement dépendant
du temps. Un état initial randomisé se conditionne de même. Les poids du
mélange sont les mêmes sous P et Q. La convexité de TV réduit donc le supremum
aux contrôleurs déterministes. Cette démonstration ne donne pas une mémoire
gratuite au contrôleur : chaque réalisation est une table de programme fixe.
Elle ne s'applique pas à une graine persistante, hors des m états, qui est
corrélée avec la source ou qui stocke le passé.

### Preuve de la borne

Fixons une politique déterministe pi. Son premier choix d'action est fixe.
Pour chaque mot v d'actions qu'elle peut produire, soit E_v l'ensemble des
mots d'observations pour lesquels pi produit v. Si p_v et q_v sont les lois des
observations lorsque v est joué en boucle ouverte, la loi de pi vaut p_v ou
q_v sur E_v. Les classes de transcripts correspondant aux différents v sont
disjointes. D'où

`TV(P^pi,Q^pi) = (1/2) sum_v sum_(y in E_v) |p_v(y)-q_v(y)|`
`              <= sum_v TV(p_v,q_v) <= N_pi Delta_ol`.

Les actions après la première ont au plus a choix à chaque tour, donc
`N_pi<=a^(T-1)`. Elles sont déterminées par les T-1 premières observations,
donc `N_pi<=b^(T-1)`. Pour un contrôleur à m états, g_t prend au plus m valeurs,
donc `N_pi<=m^(T-1)`. Prendre les minima, puis le maximum sur les contrôleurs,
prouve la borne. Les mots et histoires de probabilité nulle peuvent être
inclus ; ils ne contribuent pas aux sommes et ne requièrent aucun conditionnement.
La borne TV<=1 et l'inclusion des mots fixés dans les contrôleurs donnent le reste.

## 3. Famille saturante : défis successifs

Supposons T>=2, b>=2 et d=min(m,a,b)>=2. Choisissons d actions et d observations
étiquetées par les mêmes symboles j=0,...,d-1. P et Q émettent, aux temps
1,...,T-1, des défis y_t indépendants et uniformes sur ces d symboles.
Au temps T, Q émet toujours le symbole 0. P émet 1 si

`u_(t+1)=y_t pour tout t=1,...,T-1`,

et émet 0 sinon. P ignore u1. Des actions hors des d symboles choisis échouent.
Les symbols finaux 0 et 1 appartiennent à Y, même si leur rôle diffère de celui
des défis ; l'horloge donne leur signification.

Pour tout mot d'actions fixé dans le sous-alphabet choisi, exactement un des
`d^(T-1)` préfixes de défis entraîne le succès. Les deux lois ne diffèrent que
par le symbole final de ce préfixe. Donc `Delta_ol=d^(-(T-1))`.
Un contrôleur à d états mémorise le dernier défi et joue ce symbole à l'action
suivante. Il force le succès sous P et l'échec sous Q, d'où `Delta_m=1`.

P peut être réalisé avec d états «dernier défi j et aucun échec» et un état
«échec passé». Même après l'échec, il continue d'émettre des défis uniformes.
Le premier noyau initialise le défi sans interpréter l'état initial. Au dernier
tour, il vérifie encore l'action avant d'émettre le verdict. Q a un état.
Pour T=2, aucun drapeau d'échec passé n'est nécessaire : d états suffisent à P.
Pour T=1 ou d=1, une différence terminale déterministe entre deux sources à un
état réalise le facteur 1 (si b>=2).

| Composant | États persistants suffisants | Remarque |
| --- | ---: | --- |
| Source P, T>=3 | d+1 | aucune minimalité générale affirmée |
| Source P, T=2 | d | seul le défi précédent est requis |
| Simulateur Q | 1 | défis frais, verdict terminal 0 |
| Contrôleur gagnant / feedback | d | conserve le dernier défi |
| Horloge | externe | serait à compter pour un modèle stationnaire |
| Enregistreur final | transcript complet | hors budget m de sélection des actions |

Les états correspondent à `ceil(log2 n)` bits lorsqu'on les implémente dans un
registre binaire de taille fixe. Remplacer le verdict de succès de P par une
pièce de probabilité rationnelle lambda donne `Delta_m=lambda` et
`Delta_ol=lambda*d^(-(T-1))`, sans changer le facteur.

## 4. Composition : règle corrigée et échec en boucle ouverte

Un adaptateur causal A à r états reçoit une action externe, choisit une action
interne avec son état courant, reçoit l'observation interne, puis produit
l'observation externe et son nouvel état. Il fait exactement un appel interne
par tour ; les horloges sont alignées. Ses tirages privés sont indépendants du
système et du contrôleur externe. Il ne lit pas un historique hors de son état.

Pour un contrôleur externe à m états, le couple de ses états avec ceux de
l'adaptateur forme un contrôleur interne à au plus mr états. Après fixation des
tirages privés, le transcript externe est une fonction du transcript interne.
La contraction de TV par cette fonction, puis la convexité pour les tirages,
donnent la règle avec budget explicite

`Delta_m(A[P],A[Q]) <= Delta_(m*r)(P,Q)`.

Sans limite de mémoire du contrôleur, cela donne
`Delta_ad(A[P],A[Q])<=Delta_ad(P,Q)`. Avec une limite m, on ne peut supprimer le
facteur r dans le budget sans autre hypothèse. Pour la comparaison de trois
sources de même interface et de mêmes préparations, l'inégalité triangulaire
donne une somme des erreurs sous une même classe de tests. Une succession de
changements de description ne conserve donc pas automatiquement un seuil fixe.

En particulier, prenons l'adaptateur à d états de la famille saturante : il
ignore les actions externes, mémorise le dernier défi, le rejoue, et transmet
les observations. Avec un alphabet externe d'actions singleton, tous les tests
externes sont en boucle ouverte, pourtant

`Delta_ol(A[P],A[Q])=1`, contre `Delta_ol(P,Q)=d^(-(T-1))`.

C'est un contre-exemple explicite à la contraction de Delta_ol par tout
adaptateur causal. À d=2 fixe, le rapport croît comme 2^(T-1) : aucune constante
dépendant seulement du nombre r>=2 d'états de l'adaptateur ne peut remplacer ce
facteur uniformément en l'horizon. L'adaptateur possède réellement ces états ;
il ne bénéficie pas d'un accès gratuit à tout le transcript.

## 5. Domaine de validité

L'ordre action/observation, l'absence de signal initial et la comptabilité de
l'horloge sont essentiels à l'exposant T-1. Avec un défi public y0 avant la
première action, la même construction peut ajouter un facteur d. Les lois sont
non conditionnées : ces garanties ne valent pas automatiquement après
post-sélection. Les sources ont une préparation fixée, et aucun aléa partagé
avec le testeur. Les résultats ne portent pas sur des politiques choisies avec
connaissance de l'état caché. Ils ne fournissent pas une borne générale sur le
coût minimal en états d'un simulateur ; cette optimisation différente est
traitée seulement pour une famille précise dans `memory_minimax.md`.
