# Audit root du tour39 — résultats vérifiés

L'objectif majeur reste actif. Les lots≤38 restent gelés. Aucune priorité
historique, formalisation compilée ou percée externe n'est revendiquée.
Les résultats ci-dessous ont des portées distinctes.

## Catalogue et reconstruction

check_phase_tables.py ne charge pas le constructeur. Il reconstruit les
matrices de marges des120 supports, vérifie le noyau et le lieu exact de
compatibilité par espaces de lignes :72 rang5,48 rang6,8 noyaux de dimension1.
Les720 identités affines sont universelles en marges ; les sept mutations
rejetées contrôlent des corruptions concrètes. Le tri analytique TP39.3
complète le contrôle de support à un représentant rationnel par chambre.

compare_reductions.py confronte50 réductions à une référence fondée sur
la matrice gelée38 et99 compléments. check_reconstruction.py remplace les
orbites dans cette matrice et vérifie342 substitutions rationnelles :
marges séparées par couche et cinq résidus complets. Ces comparaisons
sont finies ; elles ne remplacent pas une identité symbolique générique.
Les représentants de masses signés ne sont pas des couplages réalisateurs.

## Domaines de marges : preuve exacte de couverture nécessaire

Variablesα,ρ,p=1/l,q=1/r ; αS=α−sp,ρS=ρ+sq,s=±1. Les huit populations
entières positives impliquent les bornes affine≥1 utilisées. Leur relaxation
réelle est plus large que les profils entiers et les classes CP.

affine_phase_feasibility.py examine240 cas. Cent sont contradictoires ;
140 admettent un point dans cette relaxation. check_affine_feasibility.py
reconstruit indépendamment les inégalités à partir des tables auditées et
vérifie les combinaisons de Farkas ou les points, en fractions exactes.
Aucun point réel de relaxation n'est promu en réalisation entière ou CP.

Pourπ=A, audit_piA_coverage.py vérifie70 implications : les contraintes
génériques de marges impliquent chacun des demi-espaces des quatre domaines
proposés. La vérification utilise une seconde reconstruction des contraintes.
Cela garantit une inclusion nécessaire, pas une équivalence inverse.

## Couverture géométrique indépendante

check_polytope_cover.py ne charge aucun constructeur de triangulation.
Il vérifie d'abord les bornes explicitesα,ρ∈[0,1],p,q∈[0,1/3], puis
énumère toutes les intersections admissibles de quatre hyperplans de rang4.
Cela reconstruit tous les sommets des polytopes compacts de dimension4.

Pour chaque face convexe, il oriente les simplexes par un déterminant
rationnel dans une projection de rang plein. Les faces intérieures doivent
s'annuler dans la chaîne de frontière ; chaque face restante doit appartenir
à un unique véritable bord convexe. Tous ces bords doivent être présents,
et leur couverture est vérifiée récursivement jusqu'aux sommets.

Justification : la chaîne possède des multiplicité positives sur les
simplexes de dimension maximale, tous contenus dans le polytope convexe.
L'annulation de sa frontière intérieure rend sa multiplicité constante
sur l'intérieur, au sens des chaînes orientées. La frontière extérieure,
vérifiée récursivement avec multiplicité1, impose cette constante à1.
Ainsi il n'y a ni région oubliée ni région intérieure couverte plusieurs
fois. Il s'agit d'un contrôle exact de chaînes, pas d'une comparaison de
volumes flottants ni d'un simple contrôle de sommets des simplexes.

Les quatre domaines passent :81 simplexes(32/1/20/28),328 faces et627
chaînes vérifiées. Trois corruptions sont rejetées : simplex supprimé,
simplex dupliqué, sommet déplacé. Rapport piA_polytope_cover_audit.json.
Ce contrôle ne prouve aucun signe polynomial.

## Facteurs positifs et stationnarité

Pour le motif1000, d0=bx+by+λbz+bw>0. Si s−1, by=2/3 et les autres
termes sont positifs. Si s+1, bx=2a(l−a+1/3)/l≥16/9 sous a≥2,l−a≥1,
ce qui domine by=−2/3 ; bz,bw>0. Le diagnostic fini vérifie aussi ce signe.

Avec les quatre colonnes du tétraèdre dur utilisables, leur moyenne fournit
un couplage positif sur ces colonnes. Une direction d'énergie nulle impose
l'égalité des potentiels dans chaque triple, donc x=z=u=0 dans les six
catégories reliées. Les projections préservent ces contrastes. Sur le plan
paramétré parX,U àλ fixé, la formeK est donc définie positive etD>0.
Un tétraèdre seulement exposable avec colonne forcée nulle ne suffit pas.

Si les quatre colonnes des deux paires dures sont également utilisables,
une même moyenne peut rendre les huit masses dures strictement positives.
Alors les bornes surθ sont strictes :

    max(0,2ρ+2αS−2,3μ1−4) < min(2ρ,2αS,3μ1−3).

Les neuf inégalités correspondantes peuvent servir à exclure certains
bords ; elles ne doivent pas être imposées aux supports seulement formels.

La combinaisonHκ=Pcrit+κDd0(NU−NX),κ≥0, est non positive à une racine
physiquement admissible dePcrit, puisqueD,d0>0 etNU<NX. Une preuveHκ>0
sur un domaine nécessaire exclut donc cette racine. Cette implication ne
localise pas tous les optima dans ce domaine.

## Échecs préservés

Le signeU−X seul est réfuté exactement. La première élimination affine a
atteint470s sans résultat ; après suppression des contraintes parallèles
dominées, le calcul complet dure5,269s. Le premier code et son empreinte
sont conservés. Aucun résultat n'est déduit d'un arrêt temporel.

J à deux variables n'est pas certifié sur les domaines grossiers testés.
Hκ réussit sur douze phases de quatre profils finis, puis échoue comme
certificat uniforme àκ constant sur deux branches de ligne (10 et6 cartes).
L'ajout de deux multiplicateurs pourNU>0 etν<λ échoue sur une première
carte : un coefficient négatif n'a aucun correcteur non nul. Ces faits
portent sur les méthodes de certificat essayées, pas sur l'existence ou
l'absence d'une selle globale. Tous les rapports sont conservés.

Les quatre certificats universelsπ=A ont passé leur contrôle indépendant :
4363065 coefficients,44 mutations rejetées.
Les événements de ligne, les autres prix et les branches à une seule paire
dure ne sont pas résolus par ces audits. Le raccord singulier spécifique
au prixπ=A est traité ci-dessous.

## Normalisations et base de Bernstein

La reconstruction inverse utilise dM=9pq(p+q),db=3pq, tous deux strictement
positifs aux tailles finies. Ktilde=dM K,dtilde=db d. Par conséquent,
Dtilde=dM²D,NXtilde=dM db NX,NUtilde=dM db NU et
Pcrit_tilde=dM³db²Pcrit. Le termeDtilde dtilde0(NUtilde−NXtilde) possède
exactement ce dernier facteur commun. Le multiplicateurκ conserve donc
son sens ; diviser la combinaison par(p+q)>0 ne change aucun signe.
L'énergie originale vaut(l+r)Ntilde/Dtilde, facteur constant enλ.

Pour un simplex4D, écrire les coordonnées barycentriques(t0,…,t4), avec
t0=1−t1−…−t4. Si le polynôme transformé estΣ c_{k,h}t^k λ^h, de degré
paramétrique total≤n et de degréλ≤d, son coefficient de Bernstein à
l'indice(β1,…,β4;j), |β|≤n, est exactement

    Σ_{k≤β,h≤j} c_{k,h}
       [∏_{i=1}^4 binom(βi,ki)] / multinomial(n;k1,k2,k3,k4,n−|k|)
       × binom(j,h)/binom(d,h).

Le produit des quatre transformations binomiales et la transformation
univariéeλ implémentent cette identité, issue du théorème binomial. Le
calcul entier multiplie les coefficients par le facteur positif
n!×LCM_h binom(d,h), après dénominateurs des sommets et des coefficients.
Les transformations inverses emploient les mêmes identités binomiales
avec signes alternés et doivent retrouver tous les coefficients de la
base monomiale exactement ; le degréλ8 de la combinaison doit être conservé.

Si tous les coefficients sont non négatifs, le polynôme est non négatif
sur le simplex fermé ×[0,1]. Pourλ∈(0,1), les bases de Bernstein enλ
sont strictement positives. Si chaque sommet de taille finie possède un
coefficient strictement positif au monôme barycentrique pur de ce sommet,
alors tout point avec p,q>0 reçoit au moins un terme strictement positif :
il utilise un sommet fini avec poids barycentrique positif. Les autres
sommets satisfont p=q=0 par les contraintes de ratio. C'est précisément
la condition forte de stricte positivité vérifiée par les certificats.

## Diagonale u=z pour le prixπ=A

Le catalogue général sépare u<z,u>z et la collision u=z. Cependant, pour
le support particulierπ=A en motif1000, p00<A<min(p10,p01) reste strict
pour tous A,B∈(0,1), y comprisA=B. Les lignes actives restent(1,0)/(0,1) ;
seul le cube porte la liberté de masse déjà annulée dans K. La réduction
et la dernière dérivée restent donc valables dans un voisinage traversant
A=B. L'obstruction de ce support peut couvrir la diagonale, sans étendre
aux autres prix la réduction à deux amplitudes du cas hors collision.

## Raccord singulier au prixπ=A

L'indépendance de K,d vis-à-vis de θ,η,ξ est polynomiale et demeure
valable lorsque certaines masses sont nulles. Pour un couplage réel,
la matrice projetée M et sa restriction K sont semi-définies positives.
Ainsi D≥0. En normalisation inverse, la stationnarité donne
K(X,U)=3(p+q)d. Si D=0, multiplication par adj(K) impose NX=NU=0,
puis N=0 et Pcrit=N′D−ND′=0, sans supposer N′=0. Hκ=0 contredit
sa stricte positivité. Si D>0, l'argument inversé s'applique.
Cette extension dispense TP39.7 de l'utilisabilité des huit colonnes
dures, mais conserve huit catégories positives, les égalités du motif
et le support douxπ=A. Elle ne s'étend pas aux autres phases.

L'ajout du quatrième correcteur N[6(p+q)NX−D], issu de x≤1/2,
ne répare pas la première carte de ligne testée. Après50,181s, le
certificat de Farkas réduit à la contrainte9 : coefficient strictement
négatif, quatre correcteurs nuls. Résultat archivé, aucune conclusion
sur une selle réelle.

## Sous-supports des intervalles voisins

Le contrôleur des tables vérifie24 inclusions exactes : pour chacun des
huit groupes motif/ordre/triangle, les phases A−1,A,A+1 sont les seuls
supports complets inclus dans le support de référenceπ=A. Ce résultat
de combinatoire complète le raccord analytique : garder le vrai couplage
B constant et faire varier P(λ) donne K_B(λ)=PᵀM_BP, identique au modèle
pour toutλ par indépendanceθ,η,ξ. M_Bv=b impose la dérivée tangentielle
nulle même si le prix dual véritable diffère de A. Ainsi l'obstruction
couvre p00<π<min(p10,p01) en1000 et max(p10,p01)<π<p11 en1110.
Les événements bornes ne sont inclus que si toutes leurs colonnes
supplémentaires ont masse nulle. Aucun nouveau calcul de signe requis.
