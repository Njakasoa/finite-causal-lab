# LD42 — déterminant des supports inférieurs

Preuve analytique avec certificat exact ; audit root passé et contre-revue
analytique Sol6.1Max favorable (ld42_review.md). Aucun changement d’interface, mémoire ou quantificateurs IG/CP :
un encodeur/transducteur pour toutes préparations et politiques, action
avant observation, horloge externe et aucune graine persistante gratuite.

## Énoncé

T3,k1, l,r,a,b entiers,s±1, les huit catégories A/S strictement positives,
c=2l−r>0,h=2r−l>0. Sur1000/P10, x=w=X>max(z,u)>0, supposer le couplage
doux contenu dansπ0 oup00 du triangle bas, avec masses de la tâche41.
Les masses nulles sont autorisées. Poserα=a/l,ρ=b/r,p=1/l,q=1/r,
λ=z/X et utiliser les normalisations CL40 :

    Mhat=9pq(p+q)M, bhat=3pq b,
    Pλ(X,U)=(X,X−λU,λX,U,X), K=PλᵀMhat Pλ, D=detK.

Alors D>0 pour0<λ<1. Le résultat certifié inclut égalementλ=0 sur
la relaxation nécessaire, mais pasλ=1. Il ne prouve pasΨ4 définie
positive, ni l’existence ou l’absence d’une selle.

## Couverture et certificat

Les six marges déterminent uniquement les masses douces sur chaque
support. Les paramètres dursθ,η s’annulent dans K. Les contraintes
écrites danslesdomaines41 sont nécessaires : huit populations entières,
rapports1/2≤l/r≤2, intervalleθ nonvide et masses douces≥0.
`check_domains.py` reconstruit indépendamment ces contraintes, tous
les sommets et les chaînes orientées :4domaines,42simplexes,240faces,
402chaînes ;4altérations volontaires sont rejetées.

D est divisible exactement par p+q. Pour chaque simplex, le polynôme
D/(p+q), de degrés7 dans(α,ρ,p,q) et4 enλ, possède1650coefficients
Bernstein tous≥0. Les69300coefficients sont reconstruits depuis le
modèle39 puis par une formule combinatoire directe, distincte du
constructeur41 ; toutes les conversions concordent exactement.

Pour0<λ<1, chaque base enλ est strictement positive. L’audit exhaustif
des31faces nonvides du simplex montre qu’une face portant un zéro
du polynôme est contenue dansp=0,q=0,2p=q ou2q=p. Ces égalités sont
exclues par les tailles finies et c,h>0. Le même audit pour la tranche
λ=0 établit le bord inférieur. Puisque p+q>0, D>0.

## Utilisation et limites

Une vraie stationnarité projetée donne

    (X,U)=3(p+q)(NX,NU)/D.

Cette inversion est donc licite sur les deux supports, sous les
hypothèses indiquées. Elle ne vérifie ni les masses reconstruites,
ni l’équation critique, ni les autres conditions duales. La singularité
deΨ4 reste une question différente. Les domaines sont des relaxations
nécessaires ; leur couverture ne prouve pas la réalisationCP.

Le contrôleur `experiments/round42/check_contract.py` établit douze
identités de marges, rang six, les deux ordres et quatre compléments.
Les phases contenues sont −1,0,1 pourπ0 et1,2,3 pourp00. Pour
0<λ,ν<1, le prix p00=λ(1−λν) est strictement positif et
λ−p00=λ²ν, p10−p00=λ², p01−p00=λν sont strictement positifs.
Ces inégalités survivent àν=λ : aucune colonne supplémentaire ne
devient active à ces deux prix lors de cette collision. Les conclusions
couvrent donc les deux ordres et cette collision pour les supports
contenus indiqués, y compris leurs masses nulles.

Le complément change1000 en1110, (I,J,K) en(1−I,1−J,1−K),
(n,L) en(2−n,1−L), s en−s et le triangle bas en haut. Le prix
π devient2λ−π :π0 correspond àπ2λ etp00 àp11 sur1110.
La transformation inversible conserve la non-singularité projetée ;
le déterminant normalisé change éventuellement par un carré non nul.
Aucun autre support, ni collision avec colonnes arbitraires, n’est
couvert par un simple rapprochement de nom.

Reproduction :experiments/round42/check_domains.py et
experiments/round42/check_determinant.py ; rapportsdomain_verification.json
etdeterminant_verification.json. Aucune formalisation compilée.
