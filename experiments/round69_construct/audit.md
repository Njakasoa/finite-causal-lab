Le lot69_construct fournit une absence stationnaire **bornée** et une obstruction **uniforme sur une famille diagonale précise**. Il ne fournit aucun candidat CP stationnaire, aucun certificat de point-selle global, ni une exclusion générale des cartes114/115. Les trois contextes asymétriques114±/115+, hard10,t>1, restent ouverts. Aucun calcul flottant, installation, réseau, publication ou compilation Lean n'a été effectué.

Le contrat est IG/CP/PB, T=3, huit populations entières strictement positives, hard1000 strict, exactement une paire dure utilisable et sept colonnes douces tendues pour un même dual. Les masses peuvent être nulles et les matrices énergétiques singulières. Un seul encodeur/transducteur sert toutes les préparations et politiques, avec action avant observation, label initial seulement, m états persistants avant/après émission, horloge externe et aucune graine persistante gratuite. Fixer m,r,T et la classe CP avant la limite IG. Ici p=1/l et q=1/r ; q n'est pas le paramètre de taille IG.

Dans tout ce lot, le support dur est celui du contexte hard10,t>1 : lignes10,20,01, avec V=(1,1−a²,a,a,t). Changer l'ordre de t peut changer le support ; les identités ne transmettent aucune conclusion à un autre contexte. La reconstruction complète conserve les quatorze masses. Aucun déterminant énergétique n'est inversé.

La recherche énumère tous les entiers 3≤l,r≤12 avec c=2l−r>0,h=2r−l>0, s=±1 et les huit populations (l−a0,a0,r−b0,b0,l−a0+s,a0−s,r−b0−s,b0+s) positives. Le minimum3 est imposé par la positivité des deux populations déplacées d'une unité. La borne12 est un choix d'expérience, sans prétention d'exhaustivité au-delà. Les deux congruences CP sont contrôlées exactement ; le checker indépendant énumère directement tous les résidus modulo ppcm(3l,3r), sans appeler le CRT historique.

| Cas | Profils CP | Marges réalisables | Résultants strictement positifs |
|---|---:|---:|---:|
|114−|860|94|94|
|114+|860|0|0|
|115−|860|0|0|
|115+|860|3|3|
|Total|3440 cas|97|97|

On compte5050profils entiers à populations positives,1720réalisablesCP, chacun essayé sur deux cartes. La faisabilité marginale est obtenue exactement par l'intervalle de la masse libre de chaque couche, en autorisant tous ses bords. Le checker la reconstruit depuis les formules fermées indépendantes gelées68_review.

Pour chaque profil marginalement réalisable, écrire angular=A0(a)+A1(a)t et radial=R0(a)+R1(a)t. Toute solution commune impose E(a)=A0R1−A1R0=0, sans division par une pente. Les97résultants sont non nuls, de degré4 ; leurs cinq coefficients Bernstein sur[1/2,1] sont tous strictement positifs. Ainsi aucun n'a de racine sur cet intervalle fermé. Ce contrôle est plus fort que la seule isolation Sturm effectuée par la découverte sur[1/2,1). Le checker inverse la base Bernstein et retrouve exactement chaque résultant reconstruit depuis le modèle matriciel indépendant.

Le code de découverte traite aussi les pentes nulles : pivot radial si possible, rejet des équations constantes incompatibles, conservation des résultants identiquement nuls et des racines où les deux équations s'annulent pour tout t comme branches non résolues. Aucune branche non résolue n'est présente dans le résultat. Les97pentes angular et les97pentes radial ne sont pas identiquement nulles ; des zéros ponctuels éventuels ne sont jamais supprimés par division dans le certificat d'absence. selfcheck.json contrôle en rationnels une racine multiple, les deux bornes, une racine quadratique irrationnelle et les deux situations de pente nulle.

La chaîne prévue après une racine stationnaire est t>1, t≤1+a−a², CO, R>0 donc X=3(p+q)C/R>0, quatorze masses≥0, puis les quatorze slacks de chacun des deux duals de couche. Aucun profil n'atteint cette chaîne dans le balayage. Ses filtres ultérieurs ne fondent donc aucune conclusion du présent certificat. Même un candidat passant ces duals aurait encore besoin du raccord énergétique global ; le champ global_optimality_established reste faux.

La famille diagonale traitée uniformément est uniquement

    l=r=3n+1, a0=n, b0=2n+1, s=−1, n entier≥1,
    p=q=1/(3n+1), α=(1−p)/3, ρ=(2+p)/3.

Ses populations (2n+1,n,n,2n+1,2n,n+1,n+1,2n) sont toutes positives. Les deux seconds membres CP valent3l=3r ; la classe CP est Q_IG≡0(mod3). Cette suffisance CP est contrôlée symboliquement. La réduction de *toutes* les diagonales vers cette famille relève de la preuve analytique69, et ne découle pas du balayage borné.

La substitution exacte donne E=(64/27)p^6Q(p,a), où

    Q = 92−15a+69a²−5a³−45a⁴
      + p(9−282a+18a²−75a³+18a⁴)
      + p²(−222+345a−288a²+39a³+162a⁴)
      + p³(20+309a+78a²+217a³−144a⁴)
      + p⁴(126−438a+279a²−222a³−45a⁴)
      + p⁵(−21+69a−144a²+42a³+54a⁴)
      + p⁶(−4+12a−12a²+4a³).

Sur p∈[0,1/4],a∈[1/2,1], ses35coefficients tensoriels Bernstein de degré(6,4) sont strictement positifs, avec minimum1701/64. Le checker les développe en monômes par sommes binomiales signées et retrouve exactementQ après transformation affine. Il reconstruit aussi E depuis la matrice catégorielle gelée, via une expansion directe de α,ρ,q, distincte de la substitution de découverte. Puisque p>0 pour tout n fini admissible, E>0 et les deux équations de stationnarité ne peuvent s'annuler simultanément. Le bord p=0 ajouté pour le certificat est non physique ; le bord a=1 ajouté renforce le contrôle. La contradiction ne dépend ni d'une pente en t non nulle, ni d'un déterminant, ni de la positivité stricte des masses. Elle exclut cette famille dans le support dur fixé, même sans restreindre algébriquement t.

Le résultat général transmis comme outil, sans affirmation de signe, est

    E(index,s)=36*C*(p+q)*Q(index,s),
    C=p*(ρ+s q)*(3(1−ρ)−s q),

pour les quatre cas114±/115± hard10,t>1. Chaque quotient Q est exporté exactement :837termes pour114,1120pour115. Les divisions parC puis p+q sont exactes et multipliées en retour ; aucun autre facteur monomial n'est supprimé. Sous les huit populations positives, p>0,ρ+s q>0 et3(1−ρ)−s q>0 : pour s=−1 c'est immédiat ; pour s=+1, r−b0−1>0 implique1−ρ>q. Donc C>0 et p+q>0. Les strates où ces facteurs s'annulent ne sont pas physiques. Le signe uniforme du quotient général demeure non établi.

Le checker ne lit aucune vérification racine modifiable, n'importe aucun fichier de découverte69_construct, n'appelle ni LP ni constructeur Bernstein historique. Le modèle indépendant68_review possède des imports historiques transitifs ; ils sont conservés comme dépendances gelées et ne servent pas à contrôler les signes. Tous les fichiers scientifiques chargés sont empreintés. Les hash de provenance du modèle68, des sources d'inégalités et du CRT de découverte sont également comparés au contenu présent.

Commandes historiques, un seul processus de calcul à la fois, alarm540s :

```bash
python3 -B -m experiments.round69_construct.search --max-size 12 --max-seconds 480 --output experiments/round69_construct/search12.json
python3 -B -m experiments.round69_construct.structure
python3 -B -m experiments.round69_construct.resultant
python3 -B -m experiments.round69_construct.selfcheck
```

Reproduction indépendante après gel, en conservant toutes les données et logs gelés :

```bash
python3 -B -m experiments.round69_construct.check --output /tmp/round69_construct_verification.json
```

Durées observées : recherche2,18s, revue97+substitution0,78s, factorisation générale2,35s, checker indépendant environ2,7s. Aucune extension de la borne12 n'a été lancée : après le premier balayage, la priorité a été donnée à la structure des résultants et à la preuve diagonale. Les absences bornées, preuves exactes, dépendances et échecs de pistes restent distincts. La section « Résultant strict » de proofs/pure_line_asymmetric_reduction.md a été contre-lue avant gel : aucune correction mathématique requise. Aucune revendication de nouveauté historique ni de réduction de la borne32 n'est faite.
