# Ordre global des contrastes : ce qui est établi et ce qui résiste

Boucle31, base972ab45. Travail Sol6.1Max, contre-revue VF séparée.
Preuves analytiques et certificat rationnel ; aucune formalisation compilée
ni nouveauté historique revendiquée. Une seule classe nouvelle a été calculée.

## 1. Contrat, hypothèses et conclusion bornée

Conserver IG/CP/PB : UN encodeur et un transducteur communs à toutes les
préparations et politiques adaptatives, action avant observation, label
seulement initial, m états persistants, horloge externe et aucun aléa
persistant extérieur. Fixer m,T,r et la classe de q, puis q tend vers
l'infini. Les marges sont fixées séparément dans les deux couches ; le
couplage limite n'est pas présenté comme un noyau opérationnel à q fini.

La question est l'ordre faible x≤u,z≤w au potentiel optimal GLOBAL du
profil canonique T3,k1, groupes A2/S1 de CM.1. Cet ordre n'est ici ni
démontré ni réfuté. Aucune localisation sur la face arithmétique V n'est
supposée. Le lot apporte :

- une borne analytique globale 0≤contraste≤1/(T−1), dès que les deux
  catégories d'un même bloc mode/type existent ;
- le sous-gradient exact donné par PB, qui inclut les multiplicateurs
  de transport et ne se réduit pas aux quatre contrastes ;
- un véritable optimum global non scalaire, avec A au compte haut
  supérieur, qui réfute une domination des résidus séparément dans
  chaque couche. Les contributions des deux couches se compensent.

Les archives CT29/CM30 satisfont l'ordre faible : trois atteintes scalaires
ont x=u,z=w ; m14r5q93 donne u−x=w−z=57/40246>0. Les anciennes classes
m11r4q29 et m12r5q2 ont la catégorie H0 du singleton absente : leur
contraste w est indéfini. L'extraction exacte est archivée dans
`experiments/round31_contrasts/archive_review.json`.

## 2. Borne globale de chaque contraste

Soient B un couplage optimal et p un potentiel-col associé. Dans un
mode/type ayant les deux charges −f et1−f, supposer le potentiel invariant
dans chacune des deux catégories. Noter g=p1−p0. La permutation d'un marqué
et d'un non marqué conserve P et la pénalité max_B Q_B(p). Le terme
2δ·p augmenterait si g<0 ; donc g≥0, comme dans MC de CT29.

À p fixé, B minimise Σ_e B_e s_e², où s_e est la somme des potentiels de
la cellule. Fixer UNE couche et deux cellules positives utilisant, dans
ce mode/type, un marqué et un non marqué. Écrire leurs sommes p1+a et
p0+b. Échanger ces deux sommets conserve les types, la couche et TOUTES
les marges de cette couche. La variation du coût est

    (p0+a)²+(p1+b)²−(p1+a)²−(p0+b)²=2g(b−a).

Si g>0, l'optimalité impose a≤b pour toute telle paire. Par conséquent,
dans chaque couche de pente u_j>0, la moyenne R1,j de la somme des AUTRES
potentiels conditionnellement au marqué est au plus R0,j. Les pentes
u_j sont identiques pour les deux catégories et Σ_j u_j=1.

L'équation L_Bp=δ, et la masse totale1 à chaque sommet, donnent exactement

    (T−1)g=1+Σ_j u_j(R1,j−R0,j).                      (CO.1)

Donc g≤1/(T−1). Si g=0, la borne est immédiate. Ainsi

    0≤g≤1/(T−1), et en particulier 0≤x,z,u,w≤1/2.     (CO.2)

Une pente nulle supprime seulement sa couche du raisonnement. Aucun
argument d'invariance de B0 n'est utilisé : l'échange est admissible
pour tout couplage du polytope complet. Les deux catégories doivent être
présentes ; pour un bloc de taille1 ou une catégorie absente, g n'est
pas une coordonnée physique définie.

Si g=1/(T−1)>0, chaque différence moyenne dans CO.1 s'annule. L'ordre
de TOUTES les paires a≤b force alors a=b : dans chaque couche active,
toutes les cellules utilisant ce mode/type ont la même somme des autres
potentiels. Cette condition de saturation est une conséquence de support,
pas une classification de tous les optima.

Pour comparer deux groupes, CO.1 fournit seulement

    2(u−x)=Σ_j uL,j(ΔR_S,L,j−ΔR_A,L,j),
    2(w−z)=Σ_j uH,j(ΔR_S,H,j−ΔR_A,H,j),              (CO.3)

où ΔR=R1−R0. Chaque ΔR≤0 ; cela ne compare pas les groupes. Une
domination couche par couche serait suffisante, mais le §4 la réfute.

## 3. Ce que la convexité des populations impose exactement

Fixer les charges des quatre catégories. Pour un potentiel p, utiliser
le coût Q_e=TΣ_i c_ei p_i²−(Σ_i c_ei p_i)². Soit λ_j un dual SUPÉRIEUR
du transport, donc c_e·λ_j≥Q_e dans chaque couche. Pour toute population
admissible n, la dualité faible donne la minoration affine

    Fhat(n)≥Σ_(t,i) n_ti G_ti,
    G_ti=2δ_i p_ti−Σ_j u_type(i),j λ_ti,j.             (CO.4)

À un point-selle optimal, il y a égalité : G est un sous-gradient relatif
de la fonction convexe Fhat de PB.4. Cela suit aussi directement de la
forme PB.3 ; le terme −Tp² est déjà incorporé dans λ pour le coût Q.

Pour les populations canoniques nS=nA+s e, s=jS−jA∈{−1,1} et
e=(1,−1,−1,1), permuter un mode A avec S et appliquer CO.4 donne

    s(D_S−D_A)≥0,  D_G=e·G_G.                        (CO.5)

Cette inégalité est rigoureuse. Elle contient les écarts des multiplicateurs
dans CHAQUE couche ; les éliminer pour obtenir séparément x≤u,z≤w
demande un argument supplémentaire. L'équation stationnaire CO.1 ne
permet pas cette élimination. Dans le contrôle du §4, CO.5 est strictement
positive alors que les deux différences de contrastes sont nulles.
La tentative consistant à remplacer le sous-gradient PB par les seuls
contrastes n'est donc pas une preuve de leur ordre.

Le complément formel des marques transforme f en1−f, δ en−δ, jG en
r−jG et p en−p avec échange des catégories0/1. Les quatre contrastes
restent identiques ; y devient w+x−u−z−y. Ainsi l'ordre faible est
invariant pour les deux problèmes quadratiques formellement complémentaires.
Il ne faut pas en déduire que le complément est toujours une autre classe
IG réelle des mêmes(m,r). Par exemple m9,T3,r5 donne

    dH*=q/5−1/3,  dL*=q/2−5/6.

La complémentation haute exigerait 3(q+q')−10 divisible15, impossible
pour q,q' entiers. Nous n'avons donc pas réduit les vraies classes IG
au seul signe s=1. Une catégorie vide ne peut pas être remplacée par
un contraste0 : son potentiel fictif serait libre, sans signification
pour l'optimum physique.

## 4. Obstruction exacte à un ordre couche par couche

L'unique nouvelle classe est m22,T3,r8,q≡29mod42. C'est le double en
nombre d'états du cas de bord archivé m11r4q29 ; ses fractions restent
fL=5/21,fH=5/6 et ses pentes uL=20/21,uH=5/6. Les huit catégories sont
maintenant présentes :

    A=(11,3,1,7),  S=(10,4,2,6),  K=10, s=−1.

A est donc le groupe de deux modes portant ceil(rfH)=7, et S porte6.
PB rend ce profil véritablement global. Le certificat complet donne

    E=11419675/2704603,
    c_IG=42/121,
    C=5036076675/435579017753.                        (CO.6)

Avec D=10818412, le potentiel est

    A:(−996325,3191915,−3441200,689290)/D,
    S:(−998950,3189290,−3443825,686665)/D.

Il vérifie y0 et

    x=u=1047060/2704603,
    z=w=2065245/5409206,  x>z>0.                      (CO.7)

Les 28inégalités orbitales des deux couches sont contrôlées ;15sont
tendues et les15poids correspondants sont strictement positifs. Les
marges ont rang12, et marges+stationnarité rang15 sur ces colonnes : le
couplage invariant optimal est UNIQUE. Un arbre utilisant son support
relie les66sommets étiquetés ; le potentiel optimal global est donc unique
sur U. Les7392cellules étiquetées autorisées sont comptées indépendamment.
La graine q155≥2mT et la période42 satisfont les bornes et sommes CP.

Pour ce couplage, les différences A−S des ΔR de CO.1 sont exactement :

| Type | Couche1 | Couche2 |
|---|---|---|
| L | 9449895/1904040512 | −47249475/476010128 |
| H | 86307/37864442 | −431535/37864442 |

Elles sont POSITIVES dans la couche1 et NÉGATIVES dans la couche2.
Elles s'annulent seulement après pondération respectivement par
(20/21,1/21) et(5/6,1/6), conformément à CO.7. Une preuve de x≤u,z≤w
qui exigerait ΔR_A,type,j≤ΔR_S,type,j dans CHAQUE couche échoue donc
à ce vrai optimum global. L'unicité du couplage invariant interdit de
réparer cette preuve en choisissant un autre réalisateur invariant.
Symétriser un réalisateur quelconque conserve ces résidus moyennés par
groupe/catégorie ; la même obstruction vaut pour ces moyennes physiques.

Enfin s(D_S−D_A)=53274375/60453532129>0 dans CO.5. Le contrôle montre
donc simultanément une stricte information PB et deux égalités de
contrastes. Il n'est ni un contre-exemple à l'ordre faible ni un optimum
irrationnel. Aucun nouveau circuit non factorisé isolé n'est utilisé.

## 5. Découverte, échecs et clôture

Un seul calcul de découverte a été lancé,220itérations,4.55secondes.
Il donnait x−u≈0.0000346 et z−w≈0.000578, avec un encadrement d'énergie
trop large pour conclure. Ces deux apparentes violations sont FAUSSES :
CO.7 est exact. La récupération sur les seuls hyperplans y0,x=u a été
rejetée par le certificat global et conservée dans `failed_walls.json`.
Ajouter z=w permet la récupération rationnelle exacte ; toutes les
inégalités globales et la stationnarité sont alors vérifiées par un
checker distinct, sans import de constructeur ni solveur.

Seize mutations sont rejetées : paramètres IG, fractions, groupes,
populations canoniques, contraste annoncé, potentiel, poids, couche,
dual, énergie, coefficient, graine, période et arbre. Les commandes,
empreintes et échecs sont conservés dans le répertoire réservé.

L'ordre faible global reste ouvert dans le régime à huit catégories
positives, de même que sa conséquence via CM lorsque la localisation
centrale est acquise. La borne CO.2, le sous-gradient CO.5 et l'obstacle
couche par couche sont établis séparément. La relecture externe de VF.1
et VF.3 valide leurs substitutions et congruences, sans ajouter une
localisation énergétique. Aucune grille ni autre nouvelle classe n'a été
exécutée pour ce lot.
