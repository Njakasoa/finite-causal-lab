# Obstruction par résultant des cartes114+/115+ — PL70

Statut : preuve analytique et contrôles rationnels exacts ; contre-revues
consignées dans reports/round70_review.md après leur gel favorable.
Aucune formalisation compilée ni priorité historique annoncée.

## Énoncé et contrat

Sous IG/CP/PB, T=3, huit populations entières positives, c=2l−r>0,
h=2r−l>0, hard1000 strict et exactement une paire dure utilisable, aucun
point-selle énergétique global sur114 ou115 ne peut avoir s=+1.
Les sept colonnes douces de la carte doivent rester tendues pour le même
dual. Masses nulles et matrices singulières sont admises. Une colonne qui
cesse d'être tendue change le contrat ; aucune exclusion de sous-support
n'est déduite par inclusion.

Avec PL66–PL69, il reste une seule carte pure ligne signée :114−, dans
hard10,t>1 et l≠r. Les huit autres étiquettes pures ligne sont exclues sous
ce contrat. Les42cartes mixtes,158sans circuit, populations absentes et
raccord global restent des obligations distinctes. H0∪H1 reste ouvert,
borne universelle32 et degré maximal certifié6 inchangés.

Conserver un même encodeur/transducteur pour toutes les préparations et
politiques adaptatives, action avant observation, label initial seulement,
m états persistants, horloge externe et aucune graine persistante gratuite.
Fixer m,T,r et la classeCP avant la limiteIG. Les couplages sont des
couplages limites ; aucun optimum de noyau à taille finie n'est affirmé.

## Identité nécessaire, sans division par une pente

PL69 réduit les cas ouverts à114−,114+,115+ dans hard10,t>1,l≠r.
On garde ses notations

    α=a0/l, ρ=b0/r, p=1/l, q=1/r, S=p+q,
    αS=α−sp, ρS=ρ+sq, a∈[1/2,1), t=w/X>1.

Le symbole q=1/r n'est pas le paramètre de taille de la limiteIG.
Les cinq équations de stationnarité donnent en particulier

    angular=A0+A1*t=0, radial=R0+R1*t=0.

Les coefficients sont polynomiaux dans(α,ρ,p,q,a). Donc

    E=A0*R1−A1*R0=0.                                    (PL70.1)

Cette implication vaut même lorsque les pentes s'annulent ; aucune
division par A1,R1 ou un déterminant n'est effectuée.

La reconstruction catégorielle exacte donne l'identité polynomiale

    E=36*C*S*Q, C=p*(ρ+s*q)*(3*(1−ρ)−s*q).               (PL70.2)

Les quotients Q114,+ et Q115,+ sont ceux archivés au jalon69. Le contrôle
indépendant70 reconstruit angular/radial depuis les matrices catégorielles,
forme E et vérifie(PL70.2) par multiplication retour, coefficient par
coefficient. L'identité est vérifiée aussi aux frontières C*S=0 ; aucune
division ponctuelle n'y est appliquée.

Sur le domaine physique, C*S>0 : p,q>0,ρS>0 et, pour s=+1,
1−ρ≥2q donnent3(1−ρ)−q≥5q>0. Ainsi Q>0 contredit(PL70.1).

## Positivité uniforme des deux quotients

Les domaines fermés sont les projections exactes des quatorze marges
non négatives, augmentées des contraintes nécessaires des huit populations
positives et de p,q,2p−q,2q−p≥0. Ils sur-couvrent les profils physiques.
Ils n'imposent aucune borne supérieure à l,r et ne requièrent pas CP.

Les deux domaines ont respectivement2et3simplexes. Substituer
a=(1+τ)/2,0≤τ<1. Chaque quotient a degré profil10, degréτ4 et est
indépendant de t. Sur chacun des5simplexes, tous les coefficients de
Bernstein sont non négatifs :25025positions,18060coefficients positifs.
Les empreintes des listes rationnelles figurent dans verification.json.

Pour chaque face physique de profil, un coefficient positif d'indiceτ=0
a son support barycentrique inclus dans cette face. Son facteur(1−τ)^4
reste strictement positif pourτ<1, doncQ>0. Les19faces sans cet ancrage
ont p,q,2p−q ou2q−p identiquement nul et ne contiennent aucun profil
physique. Aucun retrait par non-intégralité ou congruenceCP n'est utilisé.
Les masses nulles et les autres frontières restent incluses.

Le certificat canonique est experiments/round70/certificate.json.
Le checker racine reconstruit domaines et coefficients sans recherche.
Le contre-audit emploie des transformations affines, conversionsBernstein
et reconstructions matricielles distinctes ; l'inverse de la base retrouve
exactement chaque polynôme. La couverture géométrique contrôle sommets,
facettes et chaînes orientées positives. Il ne s'agit pas d'une grille.

Ainsi les deux contextes restants114+/115+ sont exclus uniformément.
Avec PL69, cela démontre l'énoncé et laisse explicitement114−ouvert.

## Réduction entière nécessaire du cas114−

Si a0≥2, garder α≥2p. Sinon a0=1 ; poser k=r−b0≥1. Les marges
donnent nécessairement

    α=p, ρ=1−kq,
    8p−(3k+1)q≥0, (2k+1)q−2p≥0, 1+2p−4kq≥0.          (PL70.3)

La première inégalité et p<2q impliquent3k+1<16, donc k∈{1,2,3,4}.
Cela donne cinq branches entières nécessaires. Les intervalles complets
des masses, leur équivalence aux marges et les témoins CP stricts pour
chaque k sont détaillés dans round70_analytic/integer_reduction.md.
Cette réduction marginale n'est pas une exclusion énergétique.

La positivité brute de Q114,− sur les domaines relaxés est fausse. Pour
k=2, le profil(α,ρ,p,q)=(7/800,49/50,7/800,1/100) donne

    Q(1)=−2977404469389/655360000000000000000000.

Pour k=3, le profil(5/2432,605/608,5/2432,1/608) donne

    Q(1)=−2457366474915/27611867714016404964477239296.

Le checker conserve aussi un angle rationnel a<1 où Q<0 pour chaque
profil. Les deux profils sont non entiers et sur U=8p−(3k+1)q=0.
Ils réfutent la positivité sur les domaines relaxés ; ils ne constituent
ni un point-selle CP, ni un contre-exemple à une exclusion énergétique.
Toute nouvelle racine doit encore satisfaire t, les14masses, CO,
exposition, duals complets et raccord au problème global.

## Lemme préparatoire de monotonie pour k=2,3

Dans a0=1, poser z=p/q=r/l. La première marge de(PL70.3) donne
z≥(3k+1)/8, la centralité donne z<2, et la troisième marge donne
q≤1/(4k−2z). Les dénominateurs4k−2z sont positifs pour k=2,3.
Le numérateur dur N_h=HCθ, avec H,C>0 hérités de PL69, satisfait

    ∂tN_h=6(k+1)zq⁴ F_k(z,q),
    F_k=1−7z+z²
        +q[−2(k+1)+(14k+8)z−2(k+4)z²]
        +q²[(k+1)²−(k+1)(7k+1)z+(k+1)(k+7)z²].

L'identité est reconstruite depuis les supports et, indépendamment,
depuis N_h catégoriel. Substituer q=v/(4k−2z),0≤v≤1, puis
z=(3k+1)/8+[2−(3k+1)/8]u,0≤u≤1. Le polynôme

    −(4k−2z)² F_k(z,v/(4k−2z))

a15coefficients tensoriels Bernstein strictement positifs pour chaque k.
Leurs minima sont45 et17919/64. Les30coefficients et les identités
inverses sont vérifiés par deux calculs distincts. Donc ∂tN_h<0 pour
tout profil physique de ces deux branches. Poser θ=qζ permet alors
de reconstruire

    t=(N_h|t=0−HCqζ)/(−∂tN_h),

avec dénominateur strictement positif prouvé. Les masses nulles, y compris
ζ=0, restent incluses. Ce lemme prépare la suite ; il ne démontre pas
l'exclusion énergétique114− et ne donne aucun signe uniforme deQ114,−.

## Diagnostics et limites

Le pilote brut36cellules a33cellules strictes et17coefficients négatifs
sur les cellules114−0,3,4. Les subdivisions de profondeur4 laissent
7feuilles ouvertes. La partition entière25cellules laisse3cellules
ouvertes ; la subdivision de profondeur8 teste389nœuds et laisse80feuilles
ouvertes. Les116feuilles strictes ne constituent pas une couverture
complète. Tous ces diagnostics et échecs sont conservés.

Le balayage exact3≤l,r≤30 et les recherches rationnelles complémentaires
vérifient7918résultants sans racine dans[1/2,1) ; ce résultat est borné.
Les familles CP infinies114+/115+ à marges strictement positives montrent
que CP et les marges seules ne suffisaient pas : la stationnarité intervient
dans(PL70.1). Elles ne sont pas annoncées stationnaires.

Une bande distincte de grands profils teste100≤l≤1000,a0=1,b0=r−k,
k=2,3, avec r à±2 de floor(7l/8) ou floor(5l/4), et U>0. Parmi9010
propositions,1900sontCP et marginalement admissibles. Leurs1479racines
stationnaires isolées échouent toutes à l'exposition t≤1+a−a². Ces
racines et leurs rejets exacts sont conservés. L'observation reste bornée
à cette bande ; elle ne ferme pas114−. Les pilotes relaxés sont séparés.

Aucun nouvel audit primaire de priorité n'est réalisé ici. L'audit Luna du
dépôt openai/math est conservé au jalon65 ; il ne prouve pas la nouveauté
de PL70. La portée majeure extérieure et l'objectif global restent ouverts.
Claude Opus5.5High est prévu avec timeout3600s ; son prompt68 précis
attend toujours l'accord déjà demandé après rejet automatique. Aucun
résultat Claude70 n'intervient dans cette preuve.
