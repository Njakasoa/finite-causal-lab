Recherche mathématique autonome, sans outils : étudier la branche à UNE paire dure ci-dessous. Chercher une obstruction énergétique universelle, ou une réduction démontrée des supports doux ; si vous trouvez un contre-exemple, donner les équations vérifiables. Aucune limite de durée. Ne pas annoncer de nouveauté ni confondre exposition du transport et stationnarité globale.

Paramètres entiers l,r,a,b,s, s=±1, c=2l−r>0,h=2r−l>0 ; huit populations (l−a,a,r−b,b,l−a+s,a−s,r−b−s,b+s)>0. α=a/l,ρ=b/r,αS=(a−s)/l,ρS=(b+s)/r,f=(a−s/3)/l,g=(b+s/3)/r,t1=c/3,t2=h/3.
Coordonnées A=(0,x,y,y+z),S=(0,u,0,w), x>max(z,u)>0, 0<x,z≤1/2,w>0. Huit lignes e0=0,e1=(1,0,0,0,0),e2=(0,1,0,0,0),e3=(0,1,1,0,0),e4=0,e5=(0,0,0,1,0),e6=0,e7=(0,0,0,0,1).
Matrice physique M = 3Σ_i multiplicity_i population_i e_i e_i^T − Σ_cells weight_cell row_cell row_cell^T − 2/(l+r) U U^T − 2(l+r)/(9l²r²) V V^T,
avec multiplicity_i=2 pouri<4 et1sinon,
U=(a,r,b,−(a−s),−(b+s)),V=(−2ra,2rl,2lb,−r(a−s),l(b+s)),
bvec=(2a(1−f),−2s/3,2b(1−g),(a−s)(1−f),(b+s)(1−g)).
La stationnarité complète est Mv=bvec, v=(x,y,z,u,w).


Chaque couche transporte une masse cube2 et une masse lignes1, multipliées par tj. Couche1 : cube(I,J,K) a pour row eI+e(2+J)+e(4+K), et ligne(n,L) a pour row n e1+(2−n)e0+e(6+L). Contraintes normalisées : Σcube J=2ρ, Σcube K=2αS, Σcube I+Σligne n=4α, Σligne L=ρS.
Couche2 : row cube=eJ+e(2+I)+e(6+K), row ligne=n e3+(2−n)e2+e(4+L). Contraintes : Σcube J=2α, Σcube K=2ρS, Σcube I+Σligne n=4ρ, Σligne L=αS. Toutes masses≥0.

À potentiel fixé, chaque couche minimise la somme des coûts suivants à ces marges :
F1(I,J,K)=xz IJ+xu IK+zu JK ; G1(n,L)=x²[n=2]−xy n+xw nL.
F2(I,J,K)=zx IJ+zw IK+xw JK ; G2(n,L)=z²[n=2]+zy n+zu nL.
Les pentes de dual partagées sont πI etπn ; les autres pentes et constantes sont indépendantes par marges. Toute colonne utilisable a coût réduit nul, les autres coûts réduits sont≥0.

Face dure1 : cube exactement100,010,001,011 (motif1000). Masses 2−2ρ−2αS+θ,2ρ−θ,2αS−θ,θ toutes utilisables. Penteπ=zu. Une seule ligne Lh porte une paire consécutive εh,εh+1, avec εh∈{0,1}. Donc y=εh x+Lh w−zu/x. L'autre ligne a un singleton. Les six possibilités de support (L0 ; L1) sont (01;0),(1;01),(12;1),(2;12),(12;0),(2;01), où01 et12 désignent des paires. Les quatre premières ont respectivement w/x>0,0<w/x<1,0<w/x<1,w/x>0 ; les deux dernières w/x>1. La moyenne ν des lignes vaut 4α−2+2ρ+2αS−θ. La catégorie L1 a masseρS. Ne pas supposer w=x. Le motif1110 s'obtient par complément des marques (a,b,s)→(l−a,r−b,−s), (I,J,K)→(1−I,1−J,1−K), (n,L)→(2−n,1−L).

Bornes globales nécessaires : w≥1/2−x+h(x−z)/(3r), u≥1/2−z−c(x−z)/(3l), M positive semi-définie. La stationnarité complète Mv=b est obligatoire.
Résultat acquis : une face dure avec DEUX paires utilisables est exclue sous ces huit populations. Reste UNE paire. Une liaison douce fibre cube complète aux marques(J,K) et paire de ligne(ε,L) impose y+uL+εz=Jx+Kw. En substituant l'équation dure, on prouve K≠Lh. Deux liaisons non identiques impliquent u=z ou x=u+z ; les deux simultanément factorisent la quadrique dure. Ces restrictions ne démontrent pas leur réalisation ni une exclusion.

Livrable : chercher une contradiction universelle exploitant la stationnarité des catégories et les marges, ou un petit catalogue exhaustif des supports doux compatibles avec cette unique paire dure. Bien distinguer paire tendue et paire utilisable : une colonne peut être tendue mais avoir masse forcée nulle. Éviter un balayage de grille comme preuve. Une réponse négative précise et une identité utile valent mieux qu'une exclusion non démontrée.


MISSION52 PRÉCISE : concentrer tout effort sur les QUATRE supports purs du cube doux suivants (deux paires de fibres, mais aucune paire de ligne douce). Les masses non mentionnées sont nulles. Ne cherchez pas à classer de nouveau tous les supports.
1. Hard1000, paire dure(εh,Lh)=(0,0),w=x=X,y=−zu/X,0<z,u<X. Lignesdures00,10,01. Lignesdouces20,21, cube doux dans l'un des deux triangles ci-dessous.
2. Hard1000,paire dure(1,1),w=x=X,y=2X−zu/X. Lignesdures20,11,21. Lignesdouces00,01,mêmes deux triangles doux.
Triangle doux bas : cubes001,010,100,101,110. Trianglehaut : cubes001,010,011,101,110. Les deuxfibres complètesJK=(0,1),(1,0) sont exposées au mêmeprixπ2=zx. Il subsiste une masse douce libre, à conserver.
Danschaquecas,touteslesmasses doivent être≥0, les quatre cubes durs et la paire dure doiventêtre utilisables. La seconde marge de ligne dure estpositive. Une variation d'insertion prouve désormais que toute autre colonne de ligne dure tendue est utilisable : ne pas prétendre qu'une seconde paire tendue est forcément forcée nulle.
Les bornes physiques sont0≤x,z,u,w≤1/2 (touteslescatégoriesprésentes), et les deux bornesinférieuresST citées plushaut. Une différence de formesannulée surw=x ne justifie pas de fixer une masse libre avant projection ; on peut calculer la matriceprojetée via une solutionparticulièrerationnelle uniquement après vérifier l'indépendance.
But : obstruction universelle de stationnarité pour ces quatre supports et les deuxsigness, ou véritable contre-exempleadmissible avec dualcomplet et classeIG à préciser. Une combinaison sansdivision, un lemme de signe analytique ou une réduction àpolynômes contrôlables exacts estutile. Les cas singuliers et massesnulles doivent rester explicites. Aucune limitation de durée.
