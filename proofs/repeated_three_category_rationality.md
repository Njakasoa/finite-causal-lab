# RC — Trois catégories répétées et optimalité rationnelle

Boucle32, basee7e0e24. Preuve root, contre-relue indépendamment par Claude Opus5.5High.
Ce document sépare preuve analytique, contrôles finis et portée historique.
Aucune nouveauté ni formalisation compilée revendiquée.

## Contrat et hypothèses

Conserver IG/CP : UN encodeur et transducteur pour toutes préparations et
politiques adaptatives, action avant observation, label initial seulement,
m états persistants, horloge externe, sans graine extérieure. Fixer m,T,r,
puis q tend vers l'infini dans sa classe. P conserve les marges de CHAQUE
couche k,k+1 ; les couches de masse nulle peuvent être omises.

Pour le lemme général, fixer un profil rationnel δ∈U et un groupe fini G
qui préserve types, P, U et δ. Supposer B0∈P avec L_B0 défini positif sur U.
IG satisfait cette hypothèse pour T≥3. Noter H=U^G et P_G=P^G, rationnels.
La symétrisation et le minimax donnent

    E=min_(B∈P_G) sup_(p∈H) f(B,p)=max_(p∈H) Ψ(p),
    f(B,p)=2δ·p−p'L_Bp, Ψ(p)=min_(B∈P_G) f(B,p).

Les optima primal et dual existent, comme dans RT : compact P_G,
semi-continuité inférieure de l'énergie étendue, et coercivité duale via B0.
Aucune inversibilité de tous les couplages concurrents n'est supposée.

## RC.1 — Renforcement du critère de factorisation RT

Soit p* un maximum dual et F la face de P_G minimisant le coût transport
Σ B_e(Σ_t p*_(t,e_t))². Supposer que pour chaque arête de F, de direction D,

    Q_D(p)=Σ_e D_e(Σ_t p_(t,e_t))²

restreinte à H est nulle ou produit de deux formes linéaires rationnelles.
Alors il existe un potentiel dual optimal rationnel p0. E est rationnel,
et l'ensemble COMPLET des couplages optimaux de P est un polytope rationnel.
Il admet donc des points rationnels, y compris des couplages invariants.

**Preuve de la rationalité du potentiel.** Les sommets de P_G sont
rationnels et en nombre fini. Pour chaque arête non nulle de F, choisir
un facteur qui s'annule en p*. Leur intersection W est un sous-espace
rationnel contenant p*. Par connexité du graphe d'arêtes de F, les
quadratiques f(B_v,p) de ses sommets coïncident sur W. Noter q leur valeur
commune. Tous les sommets hors F ont un écart strictement positif en p* ;
ils le gardent dans un voisinage O de p*. Ainsi Ψ=q sur W∩O.

p* est donc critique pour la quadratique rationnelle q restreinte à W.
Son ensemble critique C est un espace affine rationnel non vide, et q
y est constant. Les points rationnels de C sont denses dans C : choisir
une solution particulière rationnelle et une base rationnelle du noyau,
puis approcher les coefficients réels de p* par des rationnels. On peut
donc choisir p0∈C∩O rationnel. Alors Ψ(p0)=q(p0)=q(p*)=E. Ceci complète
le point laissé ouvert dans RT : un point critique arbitraire peut sortir
de O ; un point choisi suffisamment proche ne le fait pas.

**Description de tous les couplages optimaux.** Prenons un optimum primal
B*. Pour TOUT optimum dual p, les inégalités de selle donnent

    E=min_B f(B,p)≤f(B*,p)≤max_h f(B*,h)=E.

En particulier p0 maximise f(B*,·) ; la stationnarité projetée donne
L_B*p0=δ sur U, et E=δ·p0. Réciproquement, tout B∈P satisfaisant cette
stationnarité a p0 pour maximiseur de sa quadratique concave, donc énergie
δ·p0=E. Ainsi

    Opt(P,δ)={B∈P : proj_U(L_Bp0−δ)=0}.              (RC.1)

Cette description est linéaire rationnelle en B ; P est compact rationnel.
L'ensemble est non vide, donc possède des sommets rationnels. Il comprend
les optima non invariants : la symétrie a servi à construire p0, qui est
également dual optimal pour P complet. La semi-définition positive rend
la stationnarité suffisante même si L_B est singulier. Aucun passage
non continu à une pseudo-inverse n'est utilisé.

Conséquence : les couplages rationnels sont denses dans cet ensemble
optimal ; pour tout support d'un optimum réel, l'intersection imposant
zéro hors de ce support est encore un polytope rationnel contenant cet
optimum. On peut y choisir un point rationnel proche et strictement positif
sur le même support. Cela ne borne pas le nombre de cellules étiquetées.

## RC.2 — T−1 modes avec au plus trois catégories

Supposer T≥3 ; T−1 modes A ont le même profil, avec a≤3 catégories
(type,charge) occupées ; le singleton S a des catégories rationnelles
arbitraires. Chaque type contient au moins un état puisque0<r<m, donc
2≤a≤3. Prendre G engendré par les permutations des modes A et celles
des états dans chaque catégorie. Les potentiels invariants se décomposent

    H=H_A⊕H_S, dim H_A=a−1≤2,

avec les jauges de moyenne nulle pondérée par population, séparément dans
A et S. Le vecteur commun z vaut−r en bas et l=m−r en haut. Sa composante
z_A est non nulle et appartient à H_A.

Pour toute direction D conservant les marges de chaque couche, z est dans
le radical de Q_D : dans une couche j, Σ_t z_(t,e_t)=mj−Tr est constant,
et Σ_e D_eΣ_t p_(t,e_t)=0 par les marges. De plus Q_D est nul sur H_S :
une cellule contient exactement un sommet S, donc chaque carré de potentiel
S est multiplié par une marge nulle de D.

Choisir une forme rationnelle φ sur H_A telle que φ(z_A)=1. Soustraire
φ(p_A)z ne change pas Q_D ; la composante A restante est dans kerφ,
de dimension au plus1. Si cette dimension est nulle, Q_D est identiquement
nul, comme dans SA. Sinon, choisir un générateur rationnel ξ porté par A.
Tout potentiel modulo z s'écrit vξ+s avec s∈H_S, et

    Q_D(vξ+s)=v[v Q_D(ξ)+2 B_D(ξ,s)].                (RC.2)

La forme se factorise sur Q pour chaque D rationnel. En particulier elle
se factorise pour toutes les arêtes de la véritable face optimale. RC.1
s'applique sans hypothèse de localisation ni de monotonie des contrastes.

**Théorème RC.** Tout tel profil a une valeur, un potentiel et un couplage
optimaux rationnels ; son ensemble optimal complet est un polytope rationnel.
Ce théorème concerne un profil fixé. Il ne déclare pas ce profil optimal
contre d'autres profils sans un argument global supplémentaire.

## RC.3 — Application canonique à trois tours

Pour T3,k1,0<h<m et rfH non entier, PB a deux modes A identiques et un
singleton S, chacun avec au plus quatre catégories. Si A a une catégorie
absente, RC.2 s'applique. PB donne alors un potentiel et un couplage globaux
rationnels ; E_IG et C_IG sont rationnels. Cela comprend la famille VF.3,
où V est vide, sans encore calculer sa formule énergétique explicite.

Si les quatre catégories de A sont présentes, VF.2 assure V non vide.
Ainsi, dans ce régime T3k1, une éventuelle irrationalité globale nécessite
un A à quatre catégories et une face V réalisable. Ceci ne localise pas
l'optimum énergétique dans V. Les catégories du singleton peuvent être
absentes ; elles ne sont pas artificiellement remplacées par des contrastes0.

Sous a≤3 et au plus quatre catégories S, le nombre total de catégories
est v≤7. CS donne d≤v−3≤4 dimensions utiles et au plus v−2≤5 marges par
couche. Avec le potentiel rationnel de RC.1, le système de marges et de
stationnarité est rationnel. La dépendance de complémentarité de CS donne
un optimum rationnel porté par au plus10+4−1=13orbites si δ≠0 ; si δ=0,
les marges seules donnent au plus10orbites. Ce sont des orbites, pas des
états physiques ni treize cellules étiquetées.

## Statut

Preuve analytique relue ; voir experiments/round32_claude/assessment.md. La
factorisation RC.2 est une identité structurelle pour toutes les directions
de marges, pas une extrapolation d'un scan. Les contrôles rationnels finis,
la priorité historique, la formalisation compilée et une formule explicite
pour toute la famille VF.3 sont des questions distinctes.
