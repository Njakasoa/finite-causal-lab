# MM76 — cartes dures10, fibre douce01, t>1

Statut : preuve analytique avec trois certificats rationnels vérifiés ; reconstructions scalaires, revues indépendantes et mutations finales favorables. Paquet gelé sur instruction explicite de la racine après corrections documentaires et vérification des empreintes. Aucune formalisation compilée, nouveauté externe ou percée majeure n’est revendiquée.

## Contrat et famille

Conserver IG/CP/PB : encodeur et transducteur communs à toutes les préparations et politiques adaptatives, action avant observation, label initial seul, m états persistants, horloge externe, aucune graine persistante gratuite. Fixer m,T=3,r et la classeCP avant la limiteIG ; aucun transport limite n’est présenté comme noyau optimal à taille finie.

Les huit populations entières sont strictement positives, c=2l−r>0 et h=2r−l>0. Le supporthard1000 est strict avec exactement une paire dure utilisable. Les sept colonnes de la carte douce sont tendues pour le même dual. Toutes les masses peuvent s’annuler et les matrices énergétiques peuvent être singulières. Aucune égalité n’est transmise à un sous-support dont les sept colonnes cesseraient d’être tendues.

Poser α=a0/l,ρ=b0/r,p=1/l,q=1/r,s=±1,αS=α−sp,ρS=ρ+sq, a=z/X,b=u/X. Les contrastes a,b∈(0,1) restent deux variables indépendantes, avec l’ordre physique déterminé par les coûts réduits, jamais par a=b supposé. Le contexte commun est(eh,lh,order)=(1,0,1), fibre douce(J,K)=(0,1), et y/X=1−ab.

|Cartes|Paire douce(e,L)|t=w/X|Domaine angulaire physique|
|---|---|---|---|
|188,189|(1,1)|1+a+b−ab|carré entier|
|190,191|(0,1)|1+b(1−a)|a≤b|
|192,193|(1,0)|1+a(1−b)|a≤b|
|206,207|(1,0)|1+a(1−b)|b≤a|
|208,209|(0,1)|1+b(1−a)|b≤a|

Ainsi t>1 sur chaque domaine ouvert. La frontière75 contient quinze obligations encore ouvertes pour ces dix cartes :188±,189+,190±,191+,192±,193+,206±,207+,208±,209+. Les autres signes des cartes impaires sont déjà exclus marginalement ; ils ne constituent aucune fermeture nouvelle de ce lot.

## Contenu effectif et raccord diagonal

Le relecteur76 reconstruit directement les coûts réduits de toutes les colonnes manquantes, sur chaque ordre angulaire et chaque couche. Son audit dual_target couvre44domaines et308colonnes :300coûts stricts,8colonnes nulles supplémentaires sur la diagonale.188/189 n’ont aucun ajout, même sur a=b. Pour190..193 l’ordre b<a possède un coût réduit manquant strictement négatif et ne peut être physique ; pour206..209 il en va de même de l’ordre a<b.

Dans les deux couches, le rang des quatorze incidences vaut6, égal au rang des sept colonnes tendues. Toute colonne manquante appartient donc à leur espace vectoriel. Deux solutions des prix du même dual qui conviennent aux colonnes tendues ont les mêmes coûts sur toutes les colonnes ; les slacks stricts et négatifs sont invariants aux prix libres. L’exclusion de l’ordre opposé ne suppose ainsi aucune unicité du dual. Les audits renforcés sont dans final_auxiliary/exposure_target du relecteur ; les lignes de coûts et unions des audits initiaux sont inchangées.

Hors diagonale, les coûts stricts assurent que le transport stationnaire reste contenu dans les sept colonnes de la carte ; l’obstructionMX72 peut donc y reconstruire toutes ses masses sans supprimer une colonne active. Sur a=b,190/191 peuvent ajouterligne10 ;192/193ligne11 ;206/207ligne01 ;208/209ligne20. Les huit colonnes de l’union196pour un indice pair ou197pour un indice impair sont tendues pour le même dual. Le théorèmeDL65 les exclut sous le même contrat, masses nulles et singularités incluses. Ceci traite toute la diagonale ; la masse ajoutée n’est pas fixée à zéro par convenance.

## Reconstruction et contradiction commune

MX72 donne une énergie scalaireA, une chargeB>0, les facteursH=3(p+q)(2q−p)>0 etJs=3(p+q)(2p−q)>0, ainsi que les contraintes nécessaires

    Ga = 2 B_a A − B A_a = 0,
    Gb = 2 B_b A − B A_b = 0.

Les masses libres sontθ=Nh/(HB),φ=Ns/(aJsB). Les quatorze masses ont des numérateursN_i=base_iD+k_iN, oùD vautHB ouaJsB, strictement positifs. Toute réalisation stationnaire exige doncN_i≥0 pour chaque masse. Le modèle peut aussi utiliser les nécessités d’échelleA−6(p+q)B≥0 etA−6(p+q)tB≥0. Ces identités ne divisent par aucune matrice énergétique.

Pour chaque simplexe de profils, on cherche un témoin

    P = R + c Ga + d Gb > 0,

où c,d sont des constantes rationnelles écrites explicitement. Les sources effectivement retenues sont R=−N_i, R=Ga ou R=Gb. À une stationnarité physique, tous ces choix imposent P≤0. Une positivité uniforme sur le domaine donne donc contradiction. Le certificat retient84 gradients directs (39Ga et45Gb),34 masses directes et114 masses combinées aux gradients. Le choix de témoin peut varier d’une cellule à l’autre ; aucun signe strict d’un gradient sur toute une carte ne découle automatiquement de ce choix.

En particulier,190− utilise25Ga directs et2 masses doucescube001 directes ;190+ utilise2Ga ;191+ utilise2Ga et1 masse doucecube001 directe. Ces histogrammes sont confirmés indépendamment par le relecteur. Les descriptions initiales trop générales ont été corrigées ; aucune liste rationnelle n’a changé.

Le domaine fermé des profils est la projection complète des marges, pas une grille. On conserve les bornes des huit populations

    s=+1 : 2p≤α≤1−p, q≤ρ≤1−2q,
    s=−1 : p≤α≤1−2p, 2q≤ρ≤1−q,
    p,q≥0, 2q−p≥0, 2p−q≥0.

Pour chaque couche de massesbase_i+k_iθ, on conservebase_i≥0 sik_i=0 et−k_jbase_i+k_ibase_j≥0 pour chaque pairek_i>0,k_j<0. Ces inégalités sont exactement l’existence d’un intervalle de masse libre non vide et sur-couvrent tous les profils physiques. Le certificat inclut sommets, facettes et triangulation rationnels complets.

ChaqueP est converti en baseBernstein sur un simplexe de profils et un carré angulaire.188/189 utilisent directement le carréa,b. Pour les autres cartes, les cellules peuvent sur-couvrir ce même carré ou utiliser le triangle physique :a=uv,b=v couvre0<a<b<1 ;a=u,b=uv couvre0<b<a<1, avecu,v∈(0,1). Les polynômesGa,Gboriginaux sont combinés puis substitués ; on ne les confond pas avec les dérivées après changement de variables. Les frontièresu=1 ouv=1correspondant àa=b relèvent séparément deDL65.

Tous les coefficients rationnels doivent être non négatifs. Pour chaque face barycentrique ne portant aucun coefficient positif, le vérificateur exige qu’elle soit entièrement dansp=0,q=0,2q−p=0 ou2p−q=0. Ces quatre faces sont exclues parp,q,c,h>0. Les bases angulaires sont strictement positives sur les carrés ouverts ; ainsi chaqueP est strictement positif sur toute partie physique de son simplexe, même sur les frontières de masses nulles. L’inversion exacteBernstein vers la base des puissances confirme l’identité des polynômes et des listes.

## Sous-lots et reproduction

Les certificats canoniques sont séparés : certificate_g188.json pour trois signes, certificate_g190.json pour six signes, certificate_g206.json pour six signes. Les trois sont produits et vérifiés :

| Sous-lot | Simplexes | Positions | Coefficients positifs | Faces exclues |
|---|---:|---:|---:|---:|
| g188 | 27 | 107580 | 86075 | 51 |
| g190 | 75 | 317130 | 237352 | 147 |
| g206 | 130 | 679800 | 591768 | 168 |
| Total | 232 | 1104510 | 915195 | 366 |

g188 utilise le carré entier sur les27 cellules. g190 utilise le carré sur les30 cellules de192− et a=uv,b=v sur les45 autres cellules. g206 utilise a=u,b=uv sur ses130 cellules. Les15 obligations encore ouvertes des dix cartes sont exclues sous le contrat précisé, avec le raccord diagonalDL65. Aucun calcul n’est fusionné au-delà de l’alarme540s. Le curateur réutilise explicitement en lecture seule les sources et outils gelés75. Le rejoueur utilise le modèle scalaire72, distinct du modèle matriciel74 de découverte ; les primitives historiques de domaine et de conversion restent communes et ne constituent pas une indépendance supplémentaire.

    python3 -B -m experiments.round76_construct.curate --group g188 --output experiments/round76_construct/certificate_g188.json
    python3 -B -m experiments.round76_construct.check --certificate experiments/round76_construct/certificate_g188.json --output /tmp/mm76_g188_replay.json

La même interface vaut pourg190/g206. Le vérificateur écrit uniquement le chemin--output ; aucun certificat ou historique n’est modifié. Il impose la liste exacte des obligations de chaque sous-famille depuis la frontière75, les contextes, les circuits, l’ordre physique et les changements de variables autorisés.

Les sorties canoniques verification_g188.json, verification_g190.json et verification_g206.json sont des copies byte pour byte des sorties temporaires validées. Les trois rejeux locaux passent en5,158s,21,541s et78,256s ; les revues indépendantes correspondantes passent en8,278s,30,641s et82,377s, avec comparaison intégrale des listes et inverses. Les49 mutations finales sont rejetées en38,471s. Les22 appels scientifiques totalisent680,531s, avec un maximum de104,628s pour un appel, tous séquentiels.

Les recherches de multiplicateurs sont bornées à[−10000,10000]² ; leurs échecs restent archivés et ne donnent aucun contre-exemple physique. Un succès devient une exclusion uniforme seulement après les coefficients, faces nulles, domaine, raccord et revues vérifiés. Aucune conclusion sur le raccord global, les158supports sans circuit, les populations absentes ou la nouveauté externe n’est attribuée automatiquement à ces feuilles. Borne universelle32 et degré maximal établi6 inchangés. Aucune formalisation compilée.
