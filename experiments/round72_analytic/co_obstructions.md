# CO72 — douze exclusions analytiques de cartes mixtes

Statut : preuve analytique avec contrôle rationnel autonome, contre-revues
favorables, GEL scientifique72. Portée : le contrat de circuits_and_domains.md, sept cellules
douces tendues pour le même dual, masses nulles et matrices singulières admises.
Les contrastes a=z/X et b=u/X restent indépendants. Aucun recours à une
réalisation CP complémentaire ni à un changement des noms A/S.

## 1. Moyennes conditionnelles et borne générale

CO.1–2 donnent, pour chaque contraste g dont les deux catégories existent,

    2g=1+Σ_j slope_j ΔR_j,   ΔR_j=R1,j−R0,j,   0<g≤1/2.

À potentiel fixé, le couplage optimal minimise le coût somme-des-potentiels
au carré. Les échanges conservent les marges et ordonnent les compagnons
marqués sous les compagnons non marqués. Une moyenne conditionnelle ne
demande pas que toutes les cellules du support aient une masse positive :
les marges de catégorie positives suffisent.

Pour S bas, poser f=2c/(3l), 1−f=h/(3l), donc0<f<1. Dans le tétraèdre dur,
les compagnons normalisés sont

    non marqués : y/X+1, y/X+a ;  marqués : y/X, y/X+a.

Ainsi ΔR_h≥−X. Dans les lignes douces, les compagnons valent2y+n z avec
n∈{0,1,2}, donc ΔR_s≥−2aX. Il suit

    X[2b+f+2(1−f)a]≥1,
    2b+f+2(1−f)a≥2.                              (CO72.1)

Cette dernière inégalité ne donne pas a≥1/2 séparément. Par exemple
(a,b,f)=(1/4,3/4,1/2) la satisfait strictement. C'est un contre-exemple à
cette seule déduction algébrique, pas un couplage stationnaire.

Si les lignes douces sont12/L0 avec11/L1, ou20/L0 avec12/L1, alors
ΔR_s≥−aX. CO devient

    2b+f+(1−f)a≥2,
    2b≥1+(1−f)(1−a)>1, donc b>1/2.              (CO72.2)

Pour le type haut, les deux pentes sont c/(3r) et2h/(3r), positives et de
somme1. Une borne ΔR_h,ΔR_s≥−X implique

    2g≥1−X, donc g/X≥1/2.                       (CO72.3)

## 2. Sept cellules tendues et support effectif : raccord dual explicite

Les bornes de compagnons sont d'abord valides lorsque les masses positives
sont contenues dans les cellules considérées. Le serrage de sept colonnes
ne doit pas être remplacé par cette propriété sans justification.

La fibre douce fixe l'incrément dual de la marque A haute à

    β=z²+2z(y+Xδ),    δ=J+Kt.

Après minimisation sur I, les quatre coûts JK, à une fonction affine près,
sont donnés par

    g(J′,K′)=(y+J′X+K′w)²
              +min(0,2z[J′X+K′w−Xδ]).

Leur interaction croisée exacte est

    g11−g10−g01+g00 = 2Xw                    si fibre00 ou11,
                    = 2[Xw−z min(X,w)]       si fibre10 ou01.

Elle est strictement positive puisque0<z<X et w>0. Le plan affine passant
par les trois JK de la carte est donc strictement sous le quatrième JK.
En outre, t≠1 et t>0 rendent les quatre seuils0,1,t,1+t distincts : seul
le JK de la fibre a ses deux choix I tendus. Il n'existe aucune autre
cellule cube tendue.

Sur les lignes, une paire consécutive laisse à la troisième cellule un
slack2z²>0. Pour les douze cartes ci-dessous, les autres slacks, divisés
par X², sont parmi

    2a², 2ab, 2a(a+2b),
    2a(b−a), 2a(2b−a)     si a≤b,
    2a(a−b)               si b≤a.

Ils sont strictement positifs lorsque a≠b, sauf ceux appartenant déjà aux
sept cellules et nuls par définition. Donc, pour a≠b, toute masse positive
d'un transport optimal est contenue dans les sept cellules. Le calcul ne
suppose pas l'utilisabilité de chacune d'elles.

Lorsque a=b, les cartes50,52,53,74,75,76,77,163,172,173 ont éventuellement
une huitième cellule DE LIGNE tendue. Leur t=a(1−a)≤1/4 ; l'argument S haut
ci-dessous n'utilise que les cubes doux, inchangés par cette cellule.
Ces frontières sont donc exclues directement. Pour107/108, les trois
slacks de ligne extérieurs sont2a²,2ab,2a(a+2b), tous stricts, y compris
sur a=b. Aucune huitième cellule n'altère leurs moyennes S bas.

Ce raccord traite les colonnes additionnelles au même dual. Il n'autorise
pas le transfert d'un circuit à un sous-support où une de ses colonnes
cesse d'être tendue.

## 3. Borne S haut pour les douze cartes

Toutes leurs paires dures ont t<1. Les compagnons S haut durs sont nX avec
marqués/non marqués appartenant à deux entiers consécutifs ; ΔR_h≥−X.
Les listes douces exactes, divisées par X, sont :

|Cubes doux|Non marqués S haut|Marqués S haut|
|---|---|---|
|001,010,100,101|1,a|0,a|
|001,010,011,101|1|0,1,a|
|010,100,101,110|1,a,1+a|a|
|010,011,101,110|1,1+a|1,a|
|011,101,110,111|1+a|1,a,1+a|

Chaque différence marqué−non marqué est≥−1 sur0<a<1. Par CO72.3,

    t≥1/2.                                      (CO72.4)

Cette borne reste vraie si une cellule douce de ligne supplémentaire est
tendue : les lignes douces n'utilisent pas S haut.

## 4. Les contradictions

|Cartes|Information supplémentaire|Borne contradictoire à t≥1/2|
|---|---|---|
|52,53,163|exposition a≤b ; t=a(1−b)|t≤a(1−a)≤1/4|
|76,77,173|exposition b≤a ; t=b(1−a)|t≤a(1−a)≤1/4|
|74,75,172|CO72.2 donne b>1/2 ; t=a(1−b)|t<1/2|
|107,108|CO72.2 donne b>1/2 ; t=(1−a)(1−b)|t<1/2|
|50|CO A haut donne a≥1/2 ; t=b(1−a)|t≤b/2<1/2|

Pour50, les compagnons A haut durs sont non marqués{1,b}, marqués{0,b}.
Les compagnons doux sont non marqués{t,1,t+a}, marqués{0,t,a(1−b)}, avec
t=b(1−a). Tous sont dans[0,1], car t+a=a+b−ab<1. Ainsi les deux
différences conditionnelles A haut sont≥−X, et CO72.3 donne a≥1/2.
La frontière a=b de50 a déjà été traitée au §2.

Les contrôles ne sont pas des échantillonnages : chaque borne de compagnons
est vérifiée pour TOUT couple marqué/non marqué par coefficients rationnels
sur le carré angulaire, puis la conversion Bernstein est inversée. Les
identités t, les slacks et(1/4−a(1−a))=(a−1/2)² sont aussi contrôlés.

## 5. Portée exacte

Les douze étiquettes50,52,53,74,75,76,77,107,108,163,172,173 sont exclues
pour les deux signes de population, sous le contrat indiqué. Dix étaient
hors H0∪H1 ;107/108 étaient seulement compatibles avec H0 lorsque a+b=1.
Leur exclusion ne dit pas que les autres cartes compatibles sont optimales.

Il reste30 étiquettes mixtes à cette étape, dont26 hors des deux plans et
quatre compatibles113,161,164,165. Aucun résultat de ce dossier ne ferme
ces30 étiquettes, les158 supports sans circuit, les populations absentes
ni le raccord global. Borne universelle32 et degré maximal certifié6
inchangés. Aucune formalisation compilée ou nouvelle priorité historique.
