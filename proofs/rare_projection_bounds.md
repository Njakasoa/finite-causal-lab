# RP36 — projection rationnelle dans le régime rare/rare

Statut : argument analytique et certificat polynomial exact, contrôlé par
une implémentation indépendante. Pas de formalisation compilée. Nouveauté
historique non établie. Les interfaces, préparations, quantificateurs et
mémoires restent ceux de RESEARCH_QUESTION.md ; cette note concerne seulement
l’énergie limite IG pour T=3, k=1, profil canonique A2/S1.

## 1. Domaine et portée

Écrire l=m−r, c=2l−r>0, h=2r−l>0 et s∈{−1,+1}. Les populations sont
A=(l−a,a,r−b,b), S=(l−a+s,a−s,r−b−s,b+s), toutes strictement positives.
Poser f=(a−s/3)/l, g=(b+s/3)/r et supposer

    f,g≥0, μ1=2f+g≤1, μ2=f+2g≤1.

Ces hypothèses imposent l,r≥3. Dans les coordonnées invariantes déjà fixées,
les contrastes sont (x,y,z,u,w). On optimise ici uniquement sous y=0,
sur les couplages sans cooccurrence de marques. Cette restriction ne suffit
pas à donner un optimum global. L’équation de stationnarité en y reste
explicitement à satisfaire (§4).

## 2. Projection et absence de singularité

Dans l’ordre (x,z,u,w), définir

    G=diag(2a,2b,a−s,b+s),
    U=(a,b,−(a−s),−(b+s)),
    V=(−2ra,2lb,−r(a−s),l(b+s)),
    M4=2G−(2/m)UUᵀ−2m VVᵀ/(9l²r²),
    b4=(2a(1−f),2b(1−g),(a−s)(1−f),(b+s)(1−g)).

Les carrés bruts sur une cellule contenant au plus une marque sont affines
dans les indicatrices ; leurs marges donnent cette matrice, après élimination
des deux jauges. La note indépendante review_v_projection.md fournit les
cinq contractions de Woodbury et le complément de Schur.

Poser K=lf+rg, A0=2m−3K, B0=3lr−m(rf+lg), D=3lr A0 B0−2m³.
Comme K=(cμ1+hμ2)/3≤m/3 et rf+lg=(hμ1+cμ2)/3≤m/3,
A0≥m. De plus m²≤9lr/2, donc B0≥3lr/2. Ainsi

    D≥(9/2)m lr(lr−2)>0.

Les diagonales du complément symétrique sont A0/(2m), B0/(3lr), son
déterminant D/(18ml²r²)>0. Donc M4 est définie positive. La projection
est unique et rationnelle. En posant

    C1=6s lr(g−f)[mK−(l²−lr+r²)]/D,
    C2=m(g−f)[3lr A0(1−f−g)−2m]/D,

elle vaut

    x=(1−f)/2+C1/4−rC2/2,
    z=(1−g)/2+C1/4+lC2/2,
    u=(1−f)/2−C1/2−rC2/2,
    w=(1−g)/2−C1/2+lC2/2.

## 3. Borne universelle des quatre contrastes

Pour toutes les marges du §1, x,z,u,w≥1/4. Voici le certificat fini qui
porte sur tout ce domaine continu, et non sur une grille.

Par échange des types, il suffit de l≥r ; cet échange permute les quatre
contrastes et change s en −s, les deux signes étant traités. Paramétrer
r=3+N, l/r=1+T avec N≥0, T∈[0,1]. Le quadrilatère rare/rare se décompose
en deux triangles : (f,g)=(u0/2+v0/3,v0/3) et son miroir, avec
u0,v0≥0, u0+v0≤1. Ici u0,v0 sont des paramètres, distincts du contraste u.

Pour chaque signe, triangle et contraste q, développer

    Pq=12(D/r³)(q−1/4).

C’est un polynôme en N,T,u0,v0. Conserver les puissances ordinaires de N ;
exprimer T en base de Bernstein de degré 4 et (u0,v0) en base de Bernstein
sur le triangle de degré 3. Chaque bloc possède 3×5×10=150 coefficients.
Les seize blocs donnent 2400 coefficients rationnels, tous strictement
positifs (minimum 10), vérifiés par reconstruction indépendante de Cramer,
division exacte par r³ et changement de base. Chaque fonction de base est
non négative sur le domaine, et D/r³>0 : la borne suit.

Le constructeur est experiments/round36/gap_bernstein.py ; le certificat
est gap_certificate.json. Le contrôle indépendant est dans
experiments/round36_gap_review/. Il ne réutilise pas le constructeur root.
L’essai antérieur à 1/3 avait douze coefficients négatifs et reste archivé :
il s’agit d’un échec de ce certificat, pas d’une réfutation de la borne 1/3.

## 4. L’équation restante : critère, pas théorème de faisabilité universelle

Poser α=a/l, ρ=b/r, αS=(a−s)/l, ρS=(b+s)/r et

    L1=max(0,4α+ρS−1), U1=min(4α,2−2ρ−2αS),
    L2=max(0,4ρ+αS−1), U2=min(4ρ,2−2α−2ρS).

Les couplages sans cooccurrence sont paramétrés par le rectangle
τ∈[L1,U1], τ′∈[L2,U2], lorsque ces intervalles sont non vides. Leurs cubes
ont les masses (000,100,010,001) respectivement

    (2−τ−2ρ−2αS, τ, 2ρ, 2αS),
    (2−2α−τ′−2ρS, 2α, τ′, 2ρS),

et leurs lignes (00,10,01) les masses

    (1−4α+τ−ρS, 4α−τ, ρS),
    (1−4ρ+τ′−αS, 4ρ−τ′, αS).

Multiplier par c/3 ou h/3 dans les couches correspondantes. Pour la
projection p=(x,0,z,u,w), les quatre équations restreintes sont déjà
satisfaites. Le résidu Ry=(M p−b)y est affine, de pentes −cx/3 en τ et
+hz/3 en τ′. Comme x,z>0, son minimum est au coin (U1,L2), son maximum
au coin (L1,U2). Si et seulement si cet intervalle contient zéro, une
solution rationnelle de la stationnarité complète existe dans ce rectangle.
Avec les contrastes positifs et y=0, les coûts croisés sont non négatifs
et les supports sans cooccurrence donnent les duaux de transport requis :
cette solution est alors un point-selle global du profil PB.

La présence de zéro dans cet intervalle pour toutes les marges n’est PAS
prouvée ici. Les 11892 classes CP testées jusqu’à m=50 satisfont ce critère,
mais ce contrôle borné ne remplace pas la preuve universelle. Aucune
rationalité globale universelle ne découle donc de RP36 seul.
