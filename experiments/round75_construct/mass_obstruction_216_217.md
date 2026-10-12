# MM75 — famille dure11, douce00, t=ab

Statut : preuve analytique avec certificat rationnel explicite vérifié ; reconstruction indépendante, audit des supports et contre-revue75 favorables. Paquet gelé sur instruction explicite de la racine. Aucune formalisation compilée, nouveauté historique ou percée majeure externe revendiquée.

## Contrat et portée

Conserver IG/CP/PB : encodeur et transducteur communs à toutes les préparations et politiques adaptatives, action avant observation, label initial seul, m états persistants, horloge externe, aucune graine persistante gratuite. Fixer m,T=3,r et la classeCP avant la limiteIG. Aucun transport limite n’est présenté comme noyau optimal à taille finie.

Supposer les huit populations entières strictement positives, c=2l−r>0 et h=2r−l>0, hard1000 strict avec exactement une paire dure utilisable, et les sept colonnes de la carte douce216 ou217 tendues pour le même dual. Les masses nulles et matrices énergétiques singulières sont admises. Aucune égalité n’est transmise à un sous-support dont les sept colonnes cesseraient d’être tendues. Les contrastes a=z/X et b=u/X parcourent indépendamment(0,1).

On conserve le raccord de supportMX72 : tous les cubes hors carte sont stricts ; la paire douce00/L0 ne crée aucune ligne supplémentaire, même sur a=b. Aucun transport stationnaire ayant une masse additionnelle n’est supprimé. Le cas général des paires douces10/L0 ou01/L1 se raccorde séparément àDL65, sans usage silencieux ici.

## Obstruction commune par trois bornes de masse dure

Les deux cartes ont eh=lh=1 et circuit(J,K,e,L)=(1,0,0,0). Les deux circuits imposent exactement

    t=ab, y/X=1, V=(1,1,a,b,ab).

Poser α=a0/l,ρ=b0/r,p=1/l,q=1/r,s=±1,αS=α−sp,ρS=ρ+sq. Avec θ la masse durecube011, les marges donnent

    h_cube010 = 2ρ−θ,
    h_cube001 = 2αS−θ,
    h_line21 = U−θ,
    U = 6α+3ρ−4−2sp+sq.

La faisabilité physique exige donc θ≤min(2ρ,2αS,U). MX72 reconstruit à toute stationnarité complète

    θ = Nh/(H B), H=3(p+q)(2q−p)>0, B>0.

Elle ne divise pas par une matrice énergétique et reste nécessaire si une masse s’annule. Ainsi les trois numérateurs nécessaires sont

    N010 = 2ρ H B−Nh ≥0,
    N001 = 2αS H B−Nh ≥0,
    N21 = U H B−Nh ≥0.

Le certificat sur le domaine complet des populations montre que, pour chaque point physique, au moins une des trois quantités −N010,−N001,−N21 est strictement positive. La stationnarité placerait donc θ au-delà d’au moins une borne supérieure. Aucun gradient n’est utilisé : tous les multiplicateursGa/Gb sont nuls.

## Domaine et certificat exact

Les huit populations entières donnent les bornes fermées

    s=+1 : 2p≤α≤1−p, q≤ρ≤1−2q,
    s=−1 : p≤α≤1−2p, 2q≤ρ≤1−q,
    p,q≥0, 2q−p≥0, 2p−q≥0.

Pour chaque couche, toutes les masses ont la forme base+kθ ou base+kφ. Pour k=0 on conserve base≥0 ; pour chaque k_i>0 et k_j<0 on conserve−k_j base_i+k_i base_j≥0. Ces contraintes sont exactement la projection de l’existence d’une masse libre compatible et non une sélection de profilsCP numériques. Elles sur-couvrent donc tous les profils physiques, avec masses nulles admises.

Le certificat explicite certificate_216_217.json couvre les quatre branches signées par64simplexes :22 pour216−,4 pour216+,4 pour217−,34 pour217+. Chaque cellule choisit un des trois témoins ci-dessus. Le polynôme est transformé sur le simplexe des profils et le carré angulaire fermé, puis développé en baseBernstein. Les degrés et toutes les listes de coefficients rationnels sont écrits explicitement.

On obtient190080positions de coefficients, dont166320strictement positives. Tous les autres coefficients sont nuls. Les134faces sans coefficient positif sont entièrement dans p=0,q=0,2q−p=0 ou2p−q=0. Elles sont exclues par p,q,c,h>0. Les bases angulaires sont strictement positives sur(0,1)². Chaque témoin choisi est donc strictement positif sur toute partie physique de sa cellule, y compris aux frontières de masses nulles.

Au stationnaire, ce même témoin serait le négatif d’un numérateur de masse non négatif : contradiction. Sous le contrat précis, les cartes216 et217 sont donc exclues pour les deux signes. La contre-revue indépendante finale est favorable.

## Reproduction et limites

    python3 -B -m experiments.round75_construct.check --certificate experiments/round75_construct/certificate_216_217.json --output /tmp/mm75_216_217_replay.json

Le vérificateur écrit uniquement le fichier demandé. Il reconstruit l’énergie par le modèle scalaire72, distinct du modèle matriciel74 de découverte, reconstruit les sommets et la triangulation, recalcule chaque coefficient exact et compare les listes rationnelles entrée par entrée. Il inverse la conversionBernstein pour retrouver les polynômes transformés. Le code de domaine/transformation provient du vérificateur74 déjà archivé ; cette réutilisation n’est pas une troisième implémentation indépendante.

Les diagnostics conservés dans probe_*.json/log sont des recherches bornées de témoins, pas des recherches exhaustives d’optima. Leur succès devient une preuve de la portée exacte couverte par les certificats ; leurs échecs ne seraient pas des contre-exemples physiques. Aucun argument sur les autres cartes, les158supports sans circuit, les populations absentes ou le raccord global ne découle automatiquement de ce lot. La borne universelle32 et le degré maximal établi6 ne changent pas.
