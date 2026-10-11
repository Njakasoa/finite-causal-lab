# Obstruction par les quatorze masses — PL67

Statut : preuve analytique contre-relue favorablement ; contrôles rationnels
root et indépendant PASS. Aucune formalisation compilée ni priorité historique.

## Énoncé et contrat

Sous IG/CP/PB, T=3, huit populations entières positives et hard strict1000
à exactement une paire dure utilisable, les cartes pures ligne SC51 **56,57**
ne peuvent réaliser un point-selle énergétique global, pour aucun des deux
signes. Les sept colonnes douces de la carte considérée doivent être tendues,
en particulier les quatre du circuit ; leurs masses peuvent être nulles.
Les matrices énergétiques singulières sont admises. Aucune
exclusion de sous-support incomplet n'est déduite par simple inclusion.

Conserver un même encodeur/transducteur pour toutes les préparations et
politiques adaptatives, action avant observation, m états persistants,
horloge externe, label de préparation initial seulement, et aucune graine
persistante gratuite. Fixer m,T=3,r et la classe CP avant q_IG→∞. Il s'agit
de couplages limites, sans conclusion d'optimalité à taille finie.

Poser l=m−r, c=2l−r>0, h=2r−l>0, s∈{−1,+1},
α=a0/l, ρ=b0/r, p=1/l, q=1/r, αS=α−sp, ρS=ρ+sq.
Les huit populations entières positives sont

    (l−a0,a0,r−b0,b0,l−a0+s,a0−s,r−b0−s,b0+s).

Le symbole q est ici 1/r, distinct de q_IG. Le potentiel brut est
A=(0,X,y,y+z), S=(0,u,0,w), X>max(z,u)>0 et w>0. Le circuit des quatre
lignes douces01,10,11,20 impose u=z=aX. L'exposition faible des trois cubes
doux des cartes56/57 impose η≤min(1,t), avec

    t=w/X, d=a(1−a)>0, η=εh+Lh*t+d.

Seule hard00 est donc possible : hard01 donne η>t, hard10 donne η>1,
hard11 viole les deux bornes. Ainsi y=−a²X et V=(1,−a²,a,a,t).
Les bornes CO déjà contre-vérifiées au jalon66 donnent

    1/2≤a<1, X,w≤1/2, t≥1/2,
    t≤[2a(p+q)+2q−p]/(3q).                         (1)

La dernière borne conserve f=2(2q−p)/(3q) dans
X[2a(2−f)+f]≥1 et w=tX≤1/2. Elle sur-couvre le domaine nécessaire.

## Reconstruire les masses depuis les cinq équations

Les formules complètes et leur dérivation figurent dans
experiments/round67_review/elimination.md. Les deux masses réellement libres
sont θ=hard cube011 et φ=soft ligne20. Écrire

    M=M0+θ Dh+φ Ds, H=3(p+q)(2q−p)>0, J=3(p+q)(2p−q)>0,
    Dh V=H(a²,−1,−a,−a,0), Ds V=J(0,0,−a,a,0).

Ici M=9pq(p+q) M_physique et cvec=3pq b5. La stationnarité complète est
XMV=3(p+q)cvec. Poser rvec=M0V ; la lettre rvec ne désigne pas la taille r.
Les directions libres n'ont aucune composante w et

    cw=pρS[3(1−ρ)−sq]>0.

L'équation w impose rw>0 et X=3(p+q)cw/rw. Puis les équations y et u−z
imposent exactement

    Nh=cw*ry−cy*rw, θ=Nh/(Hcw),
    Ns=rw*(cu−cz)−cw*(ru−rz), φ=Ns/(2aJcw).

Les dénominateurs sont strictement positifs. Chacune des sept masses hard
m=m0+dθ et des sept masses soft m=m0+dφ fournit donc une inégalité
nécessaire, respectivement

    Ni=Hcw*m0+dNh≥0,  Ni=2aJcw*m0+dNs≥0.           (2)

Ces quatorze signes sont conservés ; θ≥0 et φ≥0 seuls ne les remplacent
pas. Ajouter rw≥0 et les deux bornes d'échelle nécessaires

    rw−6(p+q)cw≥0, rw−6(p+q)t cw≥0.               (3)

Avec A=VᵀM0V, B=cvecᵀV, la stationnarité implique

    radial=rw B−cw A=0,
    angular=rw B_a−cw A_a/2=0.                    (4)

Les directions Dh,Ds s'annulent sur les produits tangents V,Va,Vt.
Les identités Gt=−2radial et cw Ga−B_a Gt=2B angular raccordent les
équations66. La preuve utilise directement (4), sans division par A,B
ou déterminant. Elle reste valable pour une matrice singulière et des
masses nulles. Le système complet reconstruit les deux masses et conserve
leurs signes ; leur élimination seule ne fournit aucune égalité nouvelle.

## Certificats rationnels uniformes

Pour chaque cellule de profils, certificate.json donne ε∈{−1,+1}, un
rationnel k libre et17 rationnels di≥0, un pour chaque inégalité (2),(3)
et rw≥0. Le polynôme

    P=ε*angular+k*radial−Σ di Ni                  (5)

est strictement positif pour tout profil physique et tout (a,t) dans (1).
Au point-selle supposé, (2)–(4) imposent au contraire P≤0 : contradiction.

Les domaines fermés de profils sont les projections exactes des deux
systèmes de marges non négatives, augmentées de
p,q,2p−q,2q−p≥0 et des huit contraintes nécessaires de populations.
Ils sur-couvrent les profils physiques. La couverture compte

| Cas | Simplexes de profils |
|---|---:|
|56−|31|
|56+|37|
|57+|12|

Toutes les sources de (5) sont affines en t. Substituer

    a=(1+τ)/2, 0≤τ<1,
    6q*t=3q+[3q+2τ(p+q)]v, 0≤v≤1.

Multiplier (5) par6q>0 donne un polynôme de degré profil≤8, degréτ≤4 et
degrév≤1. Sur chaque simplexe, ses coefficients Bernstein dans le profil,
τ etv sont tous non négatifs. Pour chaque face de profil admissible et
chacun des deux endpoints v=0,1, un coefficient positif d'indiceτ=0 a
son support barycentrique contenu dans cette face. Son terme est strict
pourτ<1. Par linéarité en v, cela prouve la stricte positivité sur tout
l'intervalle, endpoints inclus.

Les80cellules donnent396000positions de coefficients,335447coefficients
positifs et293faces sans ancrage strict. Parmi elles,290 ont p,q,2p−q
ou2q−p identiquement nul. Les trois autres sont traitées ci-dessous.

## Deux profils frontières non physiques

Les cellules56+ numérotées16,35,36 présentent une face exceptionnelle
uniquement àv=0. Chaque face est réduite à un seul profil exact ; aucune
enveloppe de profils nonCP distincts n'est supprimée.

1. (α,ρ,p,q)=(18/35,3/14,9/35,3/14) impose l=35/9 etr=14/3,
   incompatibles avec des populations entières.
2. (α,ρ,p,q)=(1/2,1/4,1/4,1/4) impose (l,r,a0,b0,s)=(4,4,2,1,+1).
   La congruence CP nécessaire AR52,
   2cQ≡2r+3a0−s (mod3l), devient8Q≡13 (mod12).
   Elle n'a aucune solution entière, puisquegcd(8,12)=4 ne divise pas13.

Ces exclusions concernent les profils eux-mêmes et suffisent quels que
soient a,t. Toutes les autres faces ont l'ancre stricte décrite plus haut.
Le cas57− est déjà exclu par les marges de PL66, avant la stationnarité :
3Hmargin+5Lmargin+23Cmargin=−4−11p−20q<0, les trois formes étant
nécessairement non négatives. Son raccord ne dépend pas d'un nouveau scan.

## Contrôles et limites

Root différentie directement l'énergie scalaire catégorielle ; Sol reconstruit
séparément la matrice catégorielle et les solutions RREF des marges. Les
deux constructions conservent les14masses, les directions, les charges et
les échelles. Le contrôle ciblé des modèles, la couverture des polytopes,
les transformations et la stricte positivité restent des obligations
distinctes des seuls signes calculés par le programme de découverte.

Les échecs précédents de Ga+cGt, de l'élimination simple de t et des
premières ancres de56+ sont conservés. L'échec d'un ansatz borné ne prouve
ni impossibilité générale ni existence d'un point stationnaire. L'appel
Claude67 a terminé sans timeout, mais n'a fourni aucune conclusion
mathématique exploitable ; aucune de ses invocations textuelles n'est
exécutée ni importée dans cette preuve.

Restent les quatre étiquettes pures ligne54,55,114,115,42mixtes et158sans
circuit, ainsi que le raccord global et les populations absentes. Pour
54/55 hard01, t=a² n'est pas démontré ;114/115 conservent des contextes
horsH0∪H1. Aucune couverture universelle par ces deux plans, réduction de
la borne32, degré exact>6, priorité historique ou percée majeure extérieure
n'est établie. Aucun nouvel audit primaire de priorité67 n'est annoncé.
