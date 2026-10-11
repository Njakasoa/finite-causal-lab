# Obstruction p01 haut dans les deux signes — P01H49

## Contrat

Interface canonique IG, action avant observation, préparations, quantificateurs
et mémoires de RESEARCH_QUESTION.md et TP39, sans ajout de label persistant
ou de graine partagée gratuite. Branche T3,k1, huit populations entières
strictement positives, c=2l−r>0, h=2r−l>0. Motif dur1000/P10,
x=w=X>u>z>0, λ=z/X<ν=u/X<1, y=X(1−λν).

Le support doux est contenu dans p01/A<B haut, cubes110,101,011 et
lignes20,01,11. Les masses nulles et sous-supports sont admis. Pour
α=a/l,ρ=b/r,p=1/l,q=1/r,αS=α−sp,ρS=ρ+sq, les masses sont

    cube110 : 2−2ρS ; cube101 : 2−2α ; cube011 : 2α+2ρS−2 ;
    line20 : 1−αS ; line01 : 6−2α−4ρ−αS−2ρS ;
    line11 : −6+2α+4ρ+2αS+2ρS.

**P01H49.** Aucune telle selle globale n'existe, pour s=−1 ou s=+1.
Le complément TP39 transporte l'exclusion au motif1110. Les collisions
complètes avec colonnes supplémentaires positives sont hors de ce contrat.

## Contraintes quadratiques sans division

Poser T=p+q et τ=3T(2q−p)>0. Employer Mhat=9pqT M,
bhat=3pq b, Pν(X,Z)=(X,X−νZ,Z,νX,X),
K=PνᵀMhat0Pν, d=Pνᵀbhat, D=detK, (NX,NZ)=adj(K)d,
R=Mhat0Pν(NX,NZ)−D bhat. Comme dans ML49, la stationnarité complète
implique, sans division par D ou NX,

    D(X,Z)=3T(NX,NZ),
    Ry=θτNX, Ru=θτNZ, Rw=−(θ+η)τNX,
    Cν=2(NZ Ry−NX Ru)=0.

Les masses dures normalisées considérées sont
m11=v0−θ−η≥0, v0=6α+3ρ−2sp+sq−3,
et m001=2αS−θ≥0. Définir les correcteurs polynomiaux

    Q11=NX(−Rw−v0τNX),
    Q001=−NX(2αSτNX−Ry).

Aux points stationnaires,

    Q11=−τNX²m11≤0,  Q001=−τNX²m001≤0.

Cette déduction n'exige aucun signe de D,NX,NZ et couvre D=0 et NX=0.
Pour tout κ≥0, Cν+κQ≤0 à une selle. Un certificat strictement positif
sur tout le domaine physique donne donc une contradiction.

La borne ST implique ν≥T(1−λ)/(3q). L'ordre λ<ν donne
ν>T/(p+4q)>1/3. Il suffit de travailler sur1/3<ν<1.

## Couverture par certificats

Les domaines nécessaires fermés et leurs triangulations sont ceux de
experiments/round39/line_domains.json pour p01/A<B/high. Leur reconstruction
par contraintes, sommets et chaînes orientées est effectuée séparément
par experiments/round49_p01_high/check_domains.py.

Chaque carte utilise F=(Cν+κQ)/T ; T est retiré exactement une fois.
Les paramètres suivants correspondent aux indices gelés des simplexes :

| Signe | Simplexes | Correcteur | κ |
|---|---|---|---|
| −1 | 0,3,4,5,10 | aucun | 0 |
| −1 | 1,2,6,11,12 | Q11 | 3/2 |
| −1 | 7,8,9 | Q001 | 4 |
| +1 | 0,1,2,3 | Q001 | 10 |

La représentation Bernstein après ν=1/3+2t/3 a degré17 en paramètres,
et degré7 avec Q11, degré6 avec Q001 ou sans correcteur. Tous les coefficients
sont non négatifs ; l'audit des31faces non vides de chaque simplexe
montre que les seules faces nulles imposent une taille ou un rapport
exclu par p,q,2p−q,2q−p>0. Pour0<t<1, les bases de l'intervalle sont
strictement positives ; ainsi F>0 sur toute face physique, pas seulement
à l'intérieur paramétrique. Les bornes t=0,1 ne sont pas requises.

## Indépendance du contrôle et limites

Le constructeur root utilise le modèle par différences de paires40 et
la projection inverse46. Le vérificateur utilise les comptes de catégories45
adaptés explicitement au support p01, puis reconstruit projection, adjointe,
résidus et identités. Les coefficients sont calculés par additions Pascal,
comparés aux rapports constructeurs, inversés vers les puissances et
contrôlés par une évaluation rationnelle d'échelle par carte. Les faces et
les mutations du contrat sont vérifiées explicitement.

Le choix des correcteurs est motivé par les intervalles exacts de coefficients.
Q11 seul n'a aucun κ constant admissible sur les cartes7,8,9 : il faudrait
κ≥28/19 et κ≤11/8. Le diagnostic des huit masses sélectionne Q001,
puis la conversion continue vérifieκ4 etκ10. Un échec de représentation
Bernstein n'est jamais interprété comme une possibilité de selle physique.
Les essais, paramètres et échecs sont archivés dansround49_p01.

Preuve analytique avec certificat rationnel exact, non formalisation compilée.
La couverture du catalogue hors collision est vérifiée séparément.
Aucune rationalité générale ni nouveauté historique ne découle de ce seul
résultat régional.
