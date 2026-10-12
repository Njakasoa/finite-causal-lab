# LO76 — masses douces rationnelles et stationnarité locale irrationnelle

Statut : preuve analytique et vérification exacte PASS. Ce témoin échoue
le contrat hard1000 strict et son dual complet ; il n'est ni une selle
causale admissible ni un optimum IG irrationnel. Aucun degré sextique
irréductible ou nouvelle borne globale n'est revendiqué.

Le contrat d'interface et de mémoire est celui de `reduction.md` : IG/CP/PB,
T=3, action avant observation, préparations communes, label initial seulement,
m états persistants, horloge externe, aucun aléa persistant gratuit. On ne
change ni les charges ni les préparations pour obtenir le témoin local.

## Données exactes

Fixer(l,r,a0,b0,s)=(5,6,2,3,+1). Les populations sont
nA=(3,2,3,3) et nS=(4,1,2,4), toutes positives. Les charges communes sont
δ=(−1/3,2/3,−5/9,4/9). La classeQ≡4 mod45 satisfait CP. Une graine
Q=49 donne degrés bas25ou26, degrés hauts10ou11, somme190dans chaque
mode et total haut190. Ce contrôle de profil CP ne réalise pas le témoin
comme optimum causal.

Prendre le support doux19, de rang5 :

    cubes010,011,101 ; lignes01,10.

Ses masses uniques sont(2/3,2/15,6/5,1/5,4/5), rationnelles et positives.
La compatibilité est3−2α−4ρ−αS=0, vérifiée exactement.

Les colonnes dures sont100,010,001,011 et lignes01,11,10 ; leurs masses
sont

    (3/5+θ,1−θ,2/5−θ,θ,θ,2/3−θ,1/3), 0≤θ≤2/5.

Les sept sont strictement positives à l'intérieur. Le contexte de
construction est(εh,Lh,ordre t)=(0,1,−1), mais ses inégalités d'exposition
ne sont pas présumées vraies au point stationnaire.

## Système rationnel et racine isolée

Dans les cinq coordonnées brutes v=(x,y,z,u,w), le système stationnaire
complet projeté s'écrit

    [A+14850θD0]v=2475(12,−3,12,3,8),
    xy+zu−xw=0,

où

    A=[[63576,−10440,9630,−306,17355],
       [−10440,33525,21960,6705,−22350],
       [9630,21960,88200,11520,−25035],
       [−306,6705,11520,19161,−4470],
       [17355,−22350,−25035,−4470,44600]],

    D0=[[0,−1,0,0,1],
        [−1,0,0,0,0],
        [0,0,0,−1,0],
        [0,0,−1,0,0],
        [1,0,0,0,0]].

Cela correspond à Mhat0=A/101250, D=(11/75)D0 et
B=(11/450)(12,−3,12,3,8). Les marges des deux couches sont vérifiées.
Le vérificateur reconstruit les sommes d'orbites, la projection physique
et les HUIT résidus catégoriels, qui sont identiquement nuls comme
polynômes enθ après multiplication par detMhat.

La quadrique impose la racine du polynôme entier

    P(θ)=9791120948157−181578454171560θ+6059061555750θ²
          +66204698760000θ³−7370898937500θ⁴
          −10318937500000θ⁵+207046875000θ⁶.

Il possède exactement une racine dans(0,2/5), isolée dans

    [18145273/335544320, 36290547/671088640].

Les changements de signe et le comptage de Sturm sont exacts. Les deux
matrices aux extrémités de cet intervalle sont PD par leurs cinq mineurs
principaux ; leur combinaison affine est donc PD sur tout l'intervalle.
Les identités d'adjugée vérifient la stationnarité et la quadrique sans
substituer une racine flottante.

## Irrationalité locale, puis échec d'exposition

Le nombre19 est premier. Le coefficient dominant deP vaut7 modulo19.
Les valeurs P(0),…,P(18) modulo19 sont

    (3,14,6,11,17,4,4,14,9,17,9,3,2,13,14,2,8,3,18),

toutes nonnulles. Une racine rationnelle réduite a/b aurait b inversible
modulo19 : sinon l'équation homogénéisée imposerait7a⁶=0 modulo19 et
contredirait la coprimalité. Elle donnerait alors une racine dansF19,
impossible. Doncθ est irrationnel. Cela ne prouve pas l'irréductibilité
sextique.

Les intervalles rationnels de Cramer prouvent x,z,u,w>0 et x−z<0.
Or(Dv)_y=−(11/75)x≠0. Si v était rationnel, la composante y de
Mhat0v+θDv=B forceraitθ rationnel. Le potentiel stationnaire est donc
irrationnel lui aussi. La projection est rationnelle et injective sur
les cinq coordonnées : le potentiel physique reste irrationnel.

La même certification x<z invalide hard1000 strict. Elle invalide aussi
le dual inférieur sur le tétraèdre dur complet : son coût réduit cube101
est2u(x−z)<0, une fois les égalités de circuit imposées. Les masses
admissibles et la stationnarité complète ne suffisent donc pas à produire
un point-selle exposé. Le témoin est un contre-exemple LOCAL à l'inférence
« masses douces uniques rationnelles ⇒ potentiels stationnaires rationnels ».
Il ne réfute aucune rationalité encore ouverte des véritables optima IG.

## Interface

    python3 -B -m experiments.round76_independent.check_local_obstruction --output /tmp/lo76

`--output` accepte fichier ou dossier ; toutes ses écritures suivent cette
destination. La sortie canonique est `local_obstruction_verification.json`.
Le vérificateur ne lit pas la sortie de la recherche bornée ; données,
polynôme, intervalle et résidus primaires sont reconstruits séparément.
