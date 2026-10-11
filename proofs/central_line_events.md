# Événements de ligne centraux — tour40

Ce document contient les identités CL40.1–2 et l'exclusion ciblée CL40.3,
distinctes de TP39. Les quatre contrôles indépendants de CL40.3 sont PASS,
avec48mutations rejetées ; les fichiers de vérification en donnent le détail.
Les populations, l'interface, l'ordre action/observation et les mémoires
sont ceux du problème T3,k1 canonique et de TP39 ; aucune mémoire nouvelle
ni aucun changement des quantificateurs n'est introduit ici.

## Domaine nécessaire avant calcul

On étudie un vrai point-selle global avec huit catégories de populations
entières strictement positives, `c=2l−r>0`, `h=2r−l>0`, support dur
1000/P10 (ou son complément 1110/P10), et `x=w>max(z,u)>0`.
Écrire `λ=z/x`, `ν=u/x`. Les événements de ligne `p10,p01` sont ceux de
TP39 ; l'ordre A>B signifie `ν<λ`. La collision active complète `ν=λ`
reste séparée ; CL40.3 traite son sous-support à cellule supplémentaire nulle.

ST.2 et CO.2 donnent respectivement

    u ≥ 1/2 − z − c(x−z)/(3l),       x ≤ 1/2.

En divisant la première inégalité par `x>0`, puis en utilisant la seconde,

    ν ≥ 1/(2x) − λ − c(1−λ)/(3l)
      ≥ (l+r)(1−λ)/(3l).

Par conséquent, dans l'ordre `ν<λ`,

    λ > (l+r)/(4l+r) > 1/3,

car `r>l/2`. Le domaine fermé `λ∈[1/3,1]` contient donc toutes les selles
de cet ordre, quel que soit l'événement `p10` ou `p01`, avec toutes les
contraintes de marges nécessaires du tour39 conservées. Ce domaine est
une relaxation nécessaire ; ses points ne sont pas tous réalisables CP
ni tous stationnaires. Pour l'ordre A<B, aucune telle coupure n'est
déduite de cet argument.

La substitution testée est `λ=1/3+2Z/3`, `0≤Z≤1`. Une obstruction de
coefficients sur l'ancien intervalle `[0,1]` ne réfute aucun signe sur ce
nouveau domaine. Inversement, un nouvel échec Bernstein ne prouve ni
l'existence d'une selle, ni une impossibilité universelle.

## CL40.1 — Reconstruction linéaire des masses dures

Cette identité analytique concerne le motif1000, les deux paires P10,
et un support doux `p10` ou `p01` de TP39, avec tous ses sous-supports.
La collision active `ν=λ` n'est pas ajoutée. Poser `p=1/l`, `q=1/r`,
`α=a/l`, `ρ=b/r`, `αS=α−sp`, `ρS=ρ+sq`, et

    tau=3(p+q)(2q−p),  Mhat=9pq(p+q)M,  bhat=3pq b.

La matrice de projection est celle de TP39 :
`v=(X,X−λU,λX,U,X)`. Construire `K=PᵀMhat P`, `d=Pᵀbhat`,
`D=det K`, `NX,NU=adj(K)d`, `N=d0 NX+d1 NU`, puis

    Vn=(NX,NX−λNU,λNX,NU,NX),
    R=Mhat Vn−bhat D,      δ=tau NX.

Les amplitudes physiques sont `3(p+q)(NX,NU)/D`, comme TP39.
Dans cette section, `Mhat` désigne la valeur de référence `θ=η=0`.
Les variations des deux masses dures ont, avant normalisation, les formes
quadratiques exactement

    vᵀMθv = −2t1 [x(y−w)+zu],
    vᵀMηv = −2t1 x(x−w),       t1=c/3.

Cela se vérifie en développant les quatre cellules du cube dur et les
quatre cellules de ligne P10, dont les variations de masses sont
respectivement `(1,−1,−1,1)`, `(0,0,1,−1)` pour θ et
`(−1,1,1,−1)` pour η sur la ligne. Sur le plan dur `w=x`,
`y=x−λu`, les vecteurs correspondants dans la normalisation inverse sont

    qθ=tau (λNU,−NX,−NU,−λNX,NX),
    qη=tau (−NX,0,0,0,NX).

Ils sont orthogonaux aux deux colonnes de `P`. Les équations stationnaires
de coordonnées `y,w` imposent donc, si `NX>0`,

    θ=Ry/δ,             η=−(Ry+Rw)/δ.            (CL40.1)

Ici `δ>0` puisque `p,q>0` et `c>0`. Le carré du dénominateur utilisé
dans la reconstruction générale TP39 se simplifie exactement ; aucune
division par une masse cellulaire n'est effectuée.

Noter `q00=2−2ρ−2αS`, `q10=2ρ`, `q01=2αS`,
`v0=4α−q00+ρS−1`. Les numérateurs des huit masses dures normalisées
par `t1` sont, avec le même dénominateur positif `δ` :

| Cellule | Numérateur |
|---|---|
| cube100 | `q00 δ+Ry` |
| cube010 | `q10 δ−Ry` |
| cube001 | `q01 δ−Ry` |
| cube011 | `Ry` |
| ligne10 | `(1−ρS)δ+Ry+Rw` |
| ligne20 | `−Ry−Rw` |
| ligne01 | `(ρS−v0)δ−Rw` |
| ligne11 | `v0 δ+Rw` |

Ces huit numérateurs doivent être positifs ou nuls à toute vraie selle
sur ces supports. Ce sont des contraintes supplémentaires, absentes des
quatre correcteurs constants essayés au tour39. L'essai de correcteurs
constants sur le domaine large `[1/3,1]` ne fournit toutefois pas de
certificat ; cet échec est conservé sans conclusion de signe.

## CL40.2 — Raccord exact à l'équation critique

L'identité `K(NX,NU)ᵀ=Dd` donne

    Rx+Ry+λRz+Rw=0,       Ru=λRy.

La formule d'enveloppe rationnelle donne identiquement, sans supposer
stationnarité ni positivité des masses,

    Pcrit=N′D−ND′=2NU Ry−2NX Rz.                 (CL40.2)

Après les substitutions CL40.1, les cinq résidus normalisés deviennent

    (−λ,0,1,0,0) [Rz−(NU/NX)Ry].

Par conséquent, si `D>0` et `NX>0`, la reconstruction des huit masses
dures annule **toutes** les équations stationnaires exactement si
`Pcrit=0`. L'argument est une identité symbolique générale, indépendamment
des contrôles finis de division de TP39. Il autorise les masses nulles.

Cette réduction vaut aussi si le vrai couplage doux est contenu dans le
support de l'événement, sans que le prix vrai soit précisément `p10` ou
`p01`. Ses masses sont alors les mêmes solutions affines, avec certaines
colonnes nulles. Fixer ce couplage : sa matrice `M_B` est constante, et
les variations θ,η disparaissent de `PᵀM_BP` pour toute valeur de λ.
La stationnarité complète impose donc la même équation critique. Une
exclusion certifiée sur le support fermé couvre automatiquement ses
intervalles voisins et leurs autres sous-supports, comme CL40.3 ci-dessous.

Les contrôles du lot40 reconstruisent `Mhat` par différences de paires
dans chaque cellule, au lieu de réutiliser le constructeur matriciel de
TP39. Seuls le catalogue des supports et l'arithmétique polynomiale exacte
gelés sont importés. Les identités contre la réduction39 et les contrôles
rationnels de masses figurent dans `model_verification*.json`.

## CL40.3 — Exclusion du support médian p10 lorsque u≤z

Conserver les prémisses globales précédentes. Supposer le couplage dur
contenu dans1000/P10 et le couplage doux contenu dans le support de
référence `p10/A>B` : cube100,110,101 en trianglebas, ou cube110,101,011
en trianglehaut, et lignes10,20,11 dans les deux cas. Autoriser toutes
les masses nulles. Alors **aucune selle globale ne vérifie `u≤z`**.
Le complément TP39 donne la même exclusion sur le support complémentaire
`p01` du motif1110. Aucune hypothèse d'inversibilité n'est omise.

Le nom `A>B` désigne le support limite où ν<λ ; la conclusion autorise
également ν=λ sous cette même hypothèse de support contenu. Elle ne
porte pas sur la collision active complète : la nouvelle cellule de
l'autre paire douce doit avoir une masse nulle. Le support du prix vrai
n'a pas besoin d'être égal à ce support de référence.

### Couverture nécessaire des marges

La couverture est définie avant le certificat. Pour chacun des deux
signes s et des deux triangles, utiliser la relaxation fermée des
variables `(α,ρ,p,q)` déterminée par les contraintes suivantes :

* `p,q≥0`, `2p≥q`, `2q≥p` ; les vrais profils ont ces quatre inégalités
  strictes, car les tailles sont finies et `c,h>0`.
* `α≥max(1,1+s)p`, `1−α≥max(1,1−s)p`,
  `ρ≥max(1,1−s)q`, `1−ρ≥max(1,1+s)q`, conséquences exactes des huit
  populations entières positives.
* Chacune des neuf comparaisons entre les trois bornes inférieures et
  les trois bornes supérieures de θ dans TP39.5 :

      max(0,2ρ+2αS−2,3μ1−4) ≤ min(2ρ,2αS,3μ1−3).

* Les six masses douces ci-dessous sont positives ou nulles. Dans le
  trianglebas, les trois masses de cube sont
  `2(1−α−ρS),2α,2ρS` ; dans le trianglehaut elles sont
  `2(1−ρS),2(1−α),2(α+ρS−1)`. Les masses de lignes10,20,11 sont
  `1−αS−ω,ω,αS`, avec `ω=4ρ−3` en bas et
  `ω=6ρ+2α+2sq−5` en haut.

Les six égalités de marges fixent ces masses de façon unique. Elles
restent valides quand une cellule devient nulle. Cette relaxation peut
contenir des profils non réalisables CP ; seule son inclusion nécessaire
est utilisée. Le contrôle root `check_domains.py` reconstruit les
contraintes indépendamment, énumère toutes les intersections de quatre
hyperplans et vérifie la couverture convexe par chaînes de frontières
orientées. Son rapport `domain_verification.json` compte, pour ces quatre
domaines, respectivement10,16,2,8simplexes, soit36cartes.

Les trois phases7,8,9 du catalogue1000/A>B/triangle de TP39 ont des
supports contenus dans cette liste : l'intervalle `p01<π<p10`,
l'événement `π=p10`, puis l'intervalle `p10<π<p11`. Les contraintes
du support fermé couvrent donc les trois phases, ainsi que tout autre
sous-support contenu. La complémentation échange `p10↔p01`,
`trianglebas↔trianglehaut`, `(α,ρ,s)↔(1−α,1−ρ,−s)`.

### Deux signes polynomiaux sur une partition motivée

Les seuls polynômes de l'exclusion sont `Pcrit` et `G=NU−NX`.
On ne cherche aucun multiplicateur constant global. La borne ST/CO
et `ν≤λ` imposent d'abord

    λ ≥ (l+r)/(4l+r) > 1/3.

Les certificats `certificate_s*_*.json` donnent exactement :

| Domaine | Simplexes | Coefficients Pcrit | Coefficients G |
|---|---:|---:|---:|
| s−, bas | 10 | 418950 | 13200 |
| s−, haut | 16 | 670320 | 21120 |
| s+, bas | 2 | 83790 | 2640 |
| s+, haut | 8 | 335160 | 10560 |
| Total | 36 | 1508220 | 47520 |

Pour `Pcrit`, on retire exactement le facteur positif `p+q`, puis on
substitue `λ=1/3+Z/6`, `Z∈[0,1]`. La base est Bernstein de degré17
dans le4-simplexe et de degré6 en Z. Tous les coefficients sont
positifs ou nuls. Pour `G`, on substitue `λ=1/2+Z/2` et utilise les
degrés7 et3 ; tous les coefficients sont également positifs ou nuls.
Les échelles entières de chaque conversion sont strictement positives.
Les identités sont vérifiées par retour exact de la base Bernstein
aux puissances et par reconstruction indépendante des polynômes.

La stricte positivité ne suppose pas que tous les sommets du domaine
soient réalisables. Sur chaque carte, les31faces non vides sont
examinées : avec des coefficients non négatifs, une restriction à une
face est nulle exactement lorsque tous ses coefficients sont nuls.
Toutes les faces nulles maximales sont contenues dans `p=0`, `q=0`,
`2p=q` ou `2q=p`. Elles ne contiennent aucun vrai profil. Pour la bande
intérieure `0<Z<1`, toutes les fonctions de Bernstein en Z sont positives.
Pour le bord `Z=0` du certificat de G, la même vérification porte sur
le seul indice de bande0. Le bord `Z=1`, soit λ=1, n'appartient pas à
la branche strictement dure. Il en résulte

    Pcrit>0 pour 1/3<λ<1/2,
    G>0 pour 1/2≤λ<1.                             (CL40.3)

Le constructeur40 utilise les différences de paires ; le checker du
lot40 utilise le modèle matriciel extérieur gelé39. L'audit root
`check_line_gap.py` reconstruit en outre les47520coefficients de G
par la formule combinatoire directe, différente de la conversion
productrice, et retrouve toutes les faces nulles.

### Contradiction stationnaire, y compris D=0

Fixer un vrai couplage B contenu dans les supports indiqués. Les
annulations polynomiales des variations θ,η donnent le même K pour
toute valeur de λ, même si le vrai prix dual diffère de p10 et même
si ν=λ. La stationnarité projetée impose

    K(X,U)ᵀ=3(p+q)d,             X>U>0.

Pour un vrai couplage, K est semi-définie positive ; donc D≥0.
Si D>0, K est positive définie, les amplitudes sont celles de CL40.1,
et la stationnarité complète impose `Pcrit=0` par CL40.2. L'intervalle
`1/3<λ<1/2` est donc exclu. Pour `1/2≤λ<1`, l'adjugée donne

    G = D(U−X)/(3(p+q)) < 0,

contrairement au certificat strict.

Si D=0, multiplier la stationnarité projetée par adj(K) donne
`NX=NU=0`, puis `N=0`, `G=0` et `Pcrit=N′D−ND′=0`.
Aucune hypothèse `N′=0` n'est utilisée. Les deux signes stricts de
CL40.3 excluent donc aussi ce cas sur toute la partition. Enfin les
λ≤1/3 sont déjà exclus par ST/CO. La contradiction est exhaustive.

Portée restante : ce résultat ne ferme pas l'ordre `u>z` sur ces
supports, les événements de ligne différents, ni la collision active
complète. Il ne prouve aucune rationalité centrale générale et ne
construit aucune instance IG irrationnelle. Statut : preuve analytique
appuyée sur des certificats rationnels exhaustifs vérifiés indépendamment ;
aucune nouveauté historique ni formalisation compilée revendiquée.
