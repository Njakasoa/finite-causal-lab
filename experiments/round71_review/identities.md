# Identités indépendantes et couverture physique71

Le contrat conserve IG/CP/PB,T=3,huit populations entières positives,
c=2l−r>0,h=2r−l>0,hard1000 strict,exactement une paire dure utilisable
et les sept colonnes douces tendues pour un même dual. Un même encodeur/
transducteur sert toutes les préparations et politiques adaptatives : action
avant observation,label initial seulement,m états persistants,horloge externe,
aucune graine persistante gratuite. Fixer m,T,r et la classeCP avant la limiteIG.
Il s'agit de couplages limites et non de noyaux optimaux finis.

## Reconstruction catégorielle

Le fichier local algebra.py est identique octet pour octet à la reconstruction
indépendante 69. Il forme les quatorze masses comme deux familles affines à un
paramètre libre chacune,depuis les cellules des couches. Les matrices de
marges ont rang6,chaque base satisfait les six marges,chaque direction est
dans le noyau,et le support doux est comparé aux catégories SC51 gelées.
Les poids des masses sont conservés distincts. Aucune matrice énergétique
n'est inversée et aucune positivité de la base particulière n'est supposée.

Avec V=(1,1−a²,a,a,t),r=M0*V et charge=b,on pose

    C=charge_w,R=r_w,H=3(p+q)(2q−p),
    N_h=C*r_y−charge_y*R,
    angular=R*(∂aV·charge)−C*(∂aV·r),
    radial=R*(V·charge)−C*(V·r).

Les identités de compatibilité et la reconstruction des deux paramètres
libres sont contrôlées dans le modèle. À un candidat stationnaire,angular=
radial=0 et N_h=HCθ,avec θ la masse dure011. C=p(ρ−q)[3(1−ρ)+q]
et H sont strictement positifs sur tout profil physique de114− : p,q>0,
ρ≥2q,1−ρ≥q et2q−p>0. θ=0 reste admis.

## Disjonction entière complète

Poser A=a0≥1,k=r−b0≥1,α=Ap,ρ=1−kq. La somme
hard_line20+hard_cube011 élimine le paramètre libre et vaut

    U=6α−3+3ρ+2p−q=(6A+2)p−(3k+1)q.

Comme U≥0 et

    U+(6A+2)(2q−p)=3(4A+1−k)q,

les strictes centralité et populations donnent k<4A+1,puis l'intégralité
k≤4A. Ainsi A≥3 ou A=2,k1..8 ou A=1,k1..4 est exhaustif sans borne
de taille. Les deux autres sommes nécessaires sont

    (hard_line10+hard_cube001)/2=(2k+1)q−2Ap,
    soft_line11+soft_line20=1+(A+1)p−4kq.

Leurs coefficients sont vérifiés exactement. Les domaines partent des lignes
marginales projetées indépendamment par comparaison de toutes les bornes des
deux paramètres libres,puis ajoutent les égalités α=Ap,ρ=1−kq ouα≥3p.
Les11 couvertures géométriques ont dimensions 4,2,2,2,2,2,2,2,2,2,2.
L'outil64 retrouve tous les sommets et facettes puis vérifie les chaînes
orientées positives ; une comparaison de listes de simplexes ne suffit pas.

## Résultant et26 cellules

Écrire angular=A0+A1t,radial=R0+R1t. Une racine commune impose

    E=A0R1−A1R0=R1*angular−A1*radial=0.

Le quotient Q archivé69 est traité comme candidat. La reconstruction vérifie
exactement E=36*C*(p+q)*Q par multiplication retour,coefficient par coefficient,
y compris aux frontières C(p+q)=0. Aucune division ponctuelle n'est appliquée.
Sur un profil physique le facteur36*C*(p+q) est strictement positif.

CO donne a≥1/2 et le contrat dur strict donne a<1. La substitution a=(1+τ)/2
surτ∈[0,1) puis les conversions indépendantes donnent130130 positions,
67680 coefficients positifs,aucun négatif. Les26 conversions inverses retrouvent
les polynômes. Chaque face physique possède un ancrage positif d'indiceτ=0,
dont le facteur(1−τ)^4 reste strict. Les126 faces sans ancrage ont p,q,2p−q
ou2q−p identiquement nul ; les680 autres faces sont ancrées. Le format à cinq
sommets répète le premier sommet pour les simplexes de dimension 2.
Aucune exclusion de face par non-intégralité ou congruenceCP n'intervient.

Le résultat exclut A≥3,A=2,k1..8,A=1,k1/4. Il laisse A=1,k2/3 pour le
second composant. Ce premier résultat isolé n'est pas une exclusion114−.

## Domaines des trois séparateurs

Pour A=1,poser z=p/q=r/l. Les sommes de masses donnent

    z≥(3k+1)/8,z<2,q>0,(4k−2z)q≤1.

La population douce l−A−1≥1 impose l≥3,donc3zq≤1. Pour k2,
les dénominateurs8−2z et3z sont égaux à z=8/5 ; leur maximum vaut
8−2z sur [7/8,8/5] et3z sur [8/5,2]. Les deux boîtes fermées se
recouvrent en 8/5,et q=v/L(z),v∈[0,1] couvre tous les profils correspondants.
Pour k3,L=12−2z est positif sur [5/4,2] ; sa seule borne suffit à sur-couvrir
les profils. Chaque minimum de L est strictement positif. Les certificats
incluent les frontières de toutes les boîtes,même q=0 etz=2 après prolongement
polynomial ; les profils physiques gardent q>0 etz<2.

## Identités du séparateur sans division par pente

Écrire aussi N_h=N0+N1t et T=1+a−a². Les trois identités exactes sont

    E=R1*angular−A1*radial,
    Fexp=A0+A1T=angular+A1(T−t),
    Fθ=A1N0−N1A0=A1*N_h−N1*angular.

Au candidat stationnaire,E=0. La positivité prouvée de A1 et l'exposition
faible t≤T donnent Fexp≥0. La masse θ≥0 donne N_h=HCθ≥0,puis Fθ≥0.
Aucune division par A1,N1 ou un déterminant n'est utilisée. La pente N1<0
et la reparamétrisation NR70/NR71 ne sont pas nécessaires à ce raisonnement.

Les monômes retirés et puissances ajoutées sont

    A1 : q^4,L^3 ; E : q^9,L^5 ; Fexp : q^5,L^2 ; Fθ : q^9,L^4.

Les quotients sont reconstruits exactement. Après q=v/L,la multiplication
retour v=qL retrouve L^d*(P/q^e) pour chaque source. Les facteurs q,L
sont strictement positifs au domaine physique ; aucune difficulté de signe
ne découle de leurs puissances différentes. Les transformations affines
z=low+(high−low)x et a=(1+τ)/2 sont également inversées exactement.

Les trois témoins(μ,ν) sont(10000,1),(0,1),(0,7),orientation+1. Pour
chacune des trois boîtes,A1_hat et

    S_hat=E_hat−μFexp_hat−νFθ_hat

ont chacun390 coefficients tensoriels stricts de degrés (12,5,4),soit2340
au total. Six inverses exacts retrouvent les polynômes. Toutes les listes
et les SHA denses au format constructeur,ainsi que les minima,concordent
directement avec experiments/round71_construct/certificate.json.
Les minima A1/S sont respectivement

    274640625/16384 ;3109507365234375/134217728,
    380215296/15625 ;478304758923264/1953125,
    10185615/64 ;391891537125/2048.

Au candidat,les signes nécessaires etμ,ν≥0 imposent S_hat≤0,alors que
les coefficients stricts imposent S_hat>0 sur la boîte fermée. Contradiction.
L'exposition est utilisée seulement dans la première boîte,μ=0 ailleurs.
θ=0 et toutes les matrices singulières restent incluses ; aucune face n'est
supprimée dans ce composant. Les autres signes de masses et duals ne sont
pas requis pour cette obstruction nécessaire.

## Portée cumulée et diagnostics

La combinaison des deux composants exclut toute 114− sous le contrat,et les
résultats PL66–PL70 ferment alors les neuf étiquettes pures ligne 54,55,56,
57,114,115,166,194,195. Cette revue vérifie les nouveaux composants71 ;
les preuves historiques ne sont pas toutes rejouées. Les cartes mixtes,
sans circuit,les populations absentes et H0∪H1 restent distincts et ouverts.
Borne universelle32 et degré maximal certifié6 inchangés.

Les premiers essais exposés t=1+(a−a²)w et les combinaisons annulant q⁴
conservent des coefficients négatifs. Leur insuffisance est archivée dans
probe.json. Le défaut de schéma du premier comparateur26 est aussi conservé :
les 26 calculs scientifiques avaient passé avant KeyError:index. La correction
porte seulement sur les champs comparés et le lien SHA du certificat.
Les vrais points Q<0 du jalon70 ne contredisent pas les nouveaux séparateurs,
qui utilisent des contraintes nécessaires supplémentaires. Aucun diagnostic
borné ou échec de conversion ne vaut preuve générale d'impossibilité.
Aucune formalisation compilée ni priorité historique n'est revendiquée.
