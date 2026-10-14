# Revue indépendante — noyau effectif et pseudo-inverse IG

Date : 14 octobre 2026. Revue locale des cinq sources Lean terminales, de leurs snapshots et rapports de compilation. Aucune compilation n’a été relancée. Les deux fichiers de revue créés dans ce tour sont ce rapport et `kernel_pseudoinverse_review_inventory.json`.

## Verdict

Les cinq modules donnent un raccord cohérent entre le critère abstrait de finitude, l’espace des potentiels centrés réellement admissibles, l’opérateur d’incidence pondéré, son laplacien et le pseudo-inverse construit. Pour les paramètres physiques, l’énergie est finie si et seulement si le profil force s’annule sur tout le noyau effectif centré. Cette condition donne, par orthogonalité et rang fini, une solution normale réelle; celle-ci n’est pas postulée. Le terme d’énergie obtenu est bien `c²/(2m) · ⟨δ,v⟩`.

Le pseudo-inverse construit est celui du laplacien centré `L = R*R`, où `R` est l’incidence IG. Il est linéaire, inclut la projection sur la portée normale et vérifie les quatre identités de Penrose, y compris dans les cas singuliers. Je ne trouve pas de prémisse de connectivité, de cellule strictement positive ni de support complet cachée. Les résultats physiques requièrent explicitement `B≥0`, `δ` centré, `c≠0` pour le critère de finitude, et `m,T>0` pour la normalisation physique.

## Critère abstrait de finitude et existence de la solution normale

Dans `GeneralQuadraticEnergy.lean`, l’objectif est `−a⟨δ,x⟩ − (b/2)‖Rx‖²` et l’énergie son supremum étendu. Quand `a≠0` et `b>0`, `energy_ne_top_iff_kernel_annihilation` établit la finitude si et seulement si `δ` s’annule sur `ker R`. Si une direction `z∈ker R` détecte `δ`, une mise à l’échelle de `z` rend l’objectif arbitrairement grand, donc l’énergie vaut `⊤`. Dans le sens fini, l’orthogonalité donne `δ∈(ker R)⊥`; l’identité de dimension finie `(ker R)⊥=range(R*R)` produit `v` avec `R*(Rv)=δ`.

`completion_of_squares` et `energy_eq_of_normal_solution` donnent ensuite la valeur exacte et l’ensemble des maximisateurs. La pénalité doit être strictement positive pour le passage au supremum fini; la preuve n’utilise aucune injectivité.

## Réalisation IG sur l’espace centré effectif

`GeneralTensorIGKernelGeometry.lean` définit comme vrai espace de départ le sous-espace euclidien des potentiels centrés séparément dans chaque mode. Les conversions entre `Potential` centré et ce sous-espace préservent le produit scalaire. `igIncidence B` est une application linéaire dont les coordonnées sont `sqrt(B(e)/2)` multipliées par les différences entre modes. Sous `B(e)≥0`, la preuve établit `⟨R x,R x⟩=amplitudeGraphGeneral B x`; ainsi `R x=0` équivaut à un graphe quadratique nul.

Le lemme de support caractérise plus finement le noyau : pour chaque cellule de poids strictement positif, toutes les valeurs de potentiel observées par cette cellule doivent coïncider entre les modes. Les cellules de poids nul n’imposent aucune égalité. Il s’agit bien du noyau de cette incidence sur le sous-espace centré, non d’un noyau de référence ni d’une fermeture supposée du support. `igLaplacian B` est défini par `R*R`, et `ig_laplacian_kernel` identifie exactement son noyau à celui de `R`.

Le pont de coordonnées montre que les deux supremums parcourent exactement les potentiels centrés admis. En conséquence, `ig_profile_energy_ne_top_iff_full_kernel` traduit l’équivalence abstraite en

`∀ x, centered(x) → amplitudeGraphGeneral B x = 0 → amplitudeDotGeneral δ x = 0`.

Les hypothèses de cet énoncé sont `m>0`, `T>0`, `B≥0`, `δ` centré et `c≠0`. L’hypothèse `c≠0` est essentielle : avec pente nulle, la partie linéaire disparaît et le critère noyau ne caractérise plus la finitude. Le cas `B=0` est bien couvert : le noyau effectif est tout l’espace centré, et un `δ` centré n’est orthogonal à celui-ci que s’il est nul.

## Valeur physique et solution normale

La normalisation abstraite prend `a=c/T` et `b=m/T²`. Avec `m,T>0`, on a `a≠0` exactement quand `c≠0`, et `b>0`. Pour toute solution réelle `v` de `L v=δ`, la formule obtenue est

`E(B,δ,c) = (c²/(2m)) · amplitudeDotGeneral(δ, vectorPotential(v))`.

Le coefficient se réduit directement : `(c/T)² / (2(m/T²)) = c²/(2m)`. `ig_normal_solution_exists` construit une telle `v` depuis la condition sur le noyau; cette existence n’est donc pas un paramètre supplémentaire du résultat de finitude. La formule via pseudo-inverse est utilisée uniquement avec cette même condition de noyau; le théorème de dichotomie renvoie `⊤` lorsqu’elle échoue. Les maximisateurs sont exactement les translations du solveur normal par le noyau réel de l’incidence, avec translation `cT/m · v`.

## Pseudo-inverse et quatre équations de Penrose

`normalPseudoInverse R` projette d’abord une force arbitraire sur `(ker R)⊥`, puis choisit l’unique solution de `R*R v=Pδ` qui est elle-même orthogonale à `ker R`. L’existence vient de la construction de solution normale; l’unicité vient de l’intersection de `ker(R*R)=ker R` avec son orthogonal. Les identités d’additivité et d’homogénéité sont établies par cette unicité, puis donnent une véritable application linéaire `normalPseudoInverseMap R`. Ce n’est pas un choix point par point de solutions indépendantes.

En prenant `A=R*R` et `G=normalPseudoInverseMap R`, les quatre identités prouvées sont `AGA=A`, `GAG=G`, `(AG)*=AG` et `(GA)*=GA`. Plus précisément, les deux produits `AG` et `GA` sont la même projection orthogonale sur `(ker R)⊥`. `igPseudoInverse B` instancie cette construction pour le laplacien IG centré; `ig_pseudo_inverse_penrose` reprend les quatre identités au niveau de `igLaplacian B`. Il s’agit du pseudo-inverse de `L=R*R`, pas d’une affirmation que la définition renvoie le pseudo-inverse de l’application d’incidence `R` elle-même.

Le module terminal `GeneralTensorIGPseudoInverseEnergy.lean` a un décideur classique explicite pour sa dichotomie, et son rapport de compilation final est réussi. Aucune preuve échappatoire (`sorry`, `admit`, `axiom`, `unsafe`) n’apparaît dans les cinq sources vérifiées.

## Compilation et limites de portée

Les cinq JSON terminaux consignent chacun `returncode=0` et une source inchangée pendant la compilation; leurs empreintes de source concordent avec les fichiers actifs et snapshots, et leurs journaux sont vides. Des tentatives antérieures échouées ou interrompues restent archivées; elles ne sont pas confondues avec les snapshots terminaux inventoriés ici. Cette revue n’a pas relancé Lean.

Les corollaires secondaires discutés dans la consultation Claude ne sont pas nécessaires aux cinq modules ni promus par cette revue. Les résultats restent des énoncés tensoriels/linéaires formalisés; ce rapport ne revendique ni pont causal général ni nouveauté bibliographique. La revue séparée de `GeneralTensorGHClassZeroRecovery` et des extensions de classes GH appartient au travail suivant.
