# Boucle 30 — localisation de l'optimum T3,k1 sur la face V

## Verdict

Je n'ai **ni preuve générale de localisation, ni instance de sortie**. J'établis trois résultats analytiques. Ils n'ont pas été relus indépendamment, aucun calcul exact n'a été fait et aucun fichier n'a été écrit, conformément à la consigne.

1. **Critère exact K.** La localisation équivaut à un certificat dual linéaire évalué au potentiel x_V de l'optimum restreint à V.
2. **Théorème LB (bases tendues).** Il ramène toute la vérification hors V à la tension de quelques orbites « extrêmes » de V. Les identités sont exactes, sans approximation.
3. **Obstacle précis.** Toute sortie de V exige un **déséquilibre de squelette** : une orbite extrême de V reste non chargée par tous les optima restreints, ou bien un squelette n'a qu'un seul niveau V accessible. Un **certificat d'échange SW** exact du premier ordre détecte la sortie. Il est impossible dans le régime proportionnel x∝δ.

## 0. Cadre et quantificateurs

Les paramètres IG sont fixés : T=3, k=1, h=3r−m. Le profil δ est le profil PB, avec fL≠fH et rfH non entier. On note 𝒫 le polytope IG (degrés par couche fixés) et V la sous-face des cellules de couche j vérifiant M∈I_j, où I_j est l'ensemble des entiers voisins de μ_j. La question est min_𝒫 E = min_{𝒫∩V} E, où E(B)=δ'L_B^†δ.

- **Hypothèse V≠∅** : 𝒫∩V est supposé non vide. Ce n'est pas démontré ici.
- **Symétrie.** Le groupe G permute les sommets à l'intérieur de chaque catégorie et échange les deux modes A. Il préserve 𝒫, V, δ et E. On peut donc prendre B_V et ses duaux G-invariants : les conditions ci-dessous portent sur des orbites, c'est-à-dire des comptes c∈ℕ⁸.
- **Hypothèse (N)** : L_{B_V} est inversible sur U, et l'on pose x_V=L_{B_V}^{-1}δ. Le cas singulier demanderait Danskin ou la régularisation IG.17 ; il n'est pas traité.

## 1. Critère exact K

E est convexe. Sous (N), E est différentiable en B_V dans toutes les directions admissibles D de 𝒫, avec

  dE(B_V)[D] = Σ_e D_e s_e(x_V)²,  où s_e(x)=Σ_{v∈e} x_v.

(L = 3I − S_B donne dL = −S_D et dE = x'S_D x.)

**Prop. K.** B_V est un optimum global sur 𝒫 si et seulement si B_V minimise le programme linéaire min_{B∈𝒫} Σ B_e s_e(x_V)². Par dualité, cela équivaut à l'existence de φ_{j,v} (G-invariants) tels que :
- ψ_φ(e) := Σ_{v∈e}φ_{j,v} − s_e(x_V)² ≤ 0 pour **toutes** les cellules de 𝒫 ;
- ψ_φ = 0 sur le support de B_V.

L'optimalité restreinte fournit déjà un tel φ avec ψ≤0 sur les seules cellules de V.

**Variante stricte.** Tous les optima restreints inversibles partagent x_V. En effet, sur un segment d'optima, la dérivée seconde 2x'DL^{-1}Dx s'annule, donc Dx=0. Le même argument montre que tout optimum global B* a son support dans les cellules de coût réduit nul ; il suffit de l'appliquer à B_{1/2}, qui contient le support de B*.

## 2. Lemme du cube Q (identité exacte)

Soit e une cellule de couche j et A un ensemble de d positions marquées de e. On suppose que chaque position t∈A possède un sommet non marqué w_t de même mode et de même type. Notons b la cellule obtenue en remplaçant chaque v_t par w_t, et c_t = x_{v_t} − x_{w_t}. Pour tout φ séparable :

  **ψ(e) = Σ_{t∈A} ψ(b+t) − (d−1)ψ(b) − 2Σ_{t<t'∈A} c_t c_{t'}.**

*Preuve.* La fonction T ↦ ψ(b∪T) est modulaire moins le carré de s_b+Σ_{t∈T}c_t. C'est donc un polynôme quadratique en indicatrices, sans terme d'ordre ≥3, de coefficient de paire −2c_tc_{t'}. On l'évalue en T=A. ∎

La même identité vaut en montée (marquage de positions non marquées), avec le même signe des paires. Toutes les cellules intermédiaires gardent les mêmes types, donc la même couche : elles appartiennent à 𝒫.

## 3. Théorème LB — localisation par bases tendues

Un **squelette** σ est la donnée, dans une couche, du mode qui porte le type minoritaire (A ou S). Une position est **libre** si les deux catégories, marquée et non marquée, de son couple (groupe, type) sont peuplées. Sinon elle est **forcée**. Les populations sont n_g=(l−K+j_g, K−j_g, r−j_g, j_g).

**Théorème LB.** Placer B_V, φ et x_V sous (N), et poser I_j={i,i+1}. On suppose :
- **(H+)** les contrastes c utilisés ci-dessous sont de même signe (par exemple tous ≥0) ;
- **(B)** toute orbite hors V au-dessus de I (M≥i+2) admet une descente libre vers une orbite b de niveau i telle que ψ_φ(b)=0. Symétriquement, toute orbite au-dessous (M≤i−1) admet une montée libre vers une orbite tendue de niveau i+1.

Alors ψ_φ ≤ −2Σ_{paires}cc ≤ 0 sur toutes les cellules hors V. B_V est donc **optimal global** : la localisation tient.

Si de plus Σcc>0 pour chacune de ces descentes et montées, alors **tout** optimum global est dans V (variante stricte du §1).

*Preuve.* On applique Q avec ψ(b)=0. Les cellules b+t sont de niveau i+1 (resp. b−t de niveau i) : elles sont dans V, donc ψ(b±t)≤0 par faisabilité duale restreinte. Q donne alors ψ(e) ≤ −2Σcc. On conclut par K. ∎

**Corollaire pratique.** Il suffit qu'**un** optimum restreint charge, dans chaque squelette à deux niveaux accessibles, les orbites extrêmes. Selon le cas :
- **I={0,1}** : l'orbite « tout non marqué » de chaque squelette ;
- **I={2,3}** : l'orbite « tout marqué » ;
- **I={1,2}** : une orbite de niveau 1 et une orbite de niveau 2 dont les positions changées sont libres. Je ne développe pas ces faces centrales, déjà étudiées par un autre agent.

Une orbite chargée est tendue pour tout dual optimal. On a donc au plus 4 orbites à tester par couche.

## 4. Obstacle précis

### 4.1 Certificat d'échange SW (exact, premier ordre)

Prendre e1 et e2 dans le support de B_V, dans la même couche j. Au même mode et au même type, e1 contient un sommet non marqué w et e2 un sommet marqué v. On pose c = x_v − x_w et Δ = s_{e2}(x_V) − s_{e1}(x_V). On déplace la masse ε vers e1+t (w→v) et e2−t (v→w). Cette direction respecte toutes les marges, et

  **dE = 2c(c − Δ)·ε.**

Cela a deux conséquences :

- **Inégalité d'étalement interne.** Si e1 est de niveau i et e2 de niveau i+1, l'échange reste dans V. L'optimalité restreinte impose donc Δ ≤ c (pour c>0).
- **Certificat de sortie.** Si Δ>c pour une paire de même niveau (i+1,i+1) ou (i,i), ou pour une paire (i+1,i), alors E décroît strictement. C'est une **preuve exacte de sortie**, vérifiable rationnellement sur x_V.

Dans le régime proportionnel x=κδ, on a Δ=κ(M2−M1) ≤ 0 pour ces paires, alors que c=κ : la sortie y est impossible. Une sortie exige donc que la composante non proportionnelle de x_V fasse varier la somme s **entre orbites support de même niveau** de plus que le contraste.

Les écarts observés (57/40246 pour m14r5) en sont très loin. Cela explique pourquoi les optima calculés restaient dans V, sans le prouver en général.

### 4.2 Condition nécessaire de sortie

Supposons que la localisation échoue. Pour chaque dual restreint optimal φ, il existe alors une orbite O hors V avec ψ(O)>0. Par Q, toute base admissible b de O vérifie

  (d−1)·(−ψ(b)) > 2Σcc + Σ_t(−ψ(b±t)) ≥ 2Σcc.

Sous (H+), l'orbite extrême du squelette de O est donc lâche. Par complémentarité, **aucun** optimum restreint ne la charge.

Autrement dit, **une sortie requiert un déséquilibre de squelette**. Les masses par squelette sont fixées par les marges : (m−h)/3 et 2(m−h)/3 en couche 1. En revanche, la répartition des marques basses dans A entre les deux squelettes ne l'est pas. V peut donc concentrer les marques dans un squelette et laisser vide l'orbite extrême de l'autre. C'est le seul mécanisme compatible avec Q.

### 4.3 Squelettes à niveau V unique : le vrai trou

Si μ_j est entier, ou si les positions forcées ne laissent qu'un niveau V accessible dans σ, l'identité Q n'a plus qu'un niveau tendu. Elle donne alors seulement

  ψ(niveau i±d) ≤ Σ ψ(niveaux i±1) − 2Σcc.

La localisation s'y réduit **exactement** aux cellules des niveaux i±1, mais la convexité de s² ne donne **aucun signe** à ce premier ordre. Seul SW décide ce cas. C'est le point où une preuve générale par convexité échoue nécessairement.

Ce cas existe dans la classe restante : par exemple fL=0,4 et fH=0,2 donnent μ₁=1. Je n'ai pas vérifié la réalisabilité IG d'un tel couple.

### 4.4 Raison conceptuelle (hypothèse explicative, non auditée)

À T=2, le coût f(x+y) avec f convexe est anti-Monge. Renverser un axe donne alors un transport trié, ce qui correspond au mécanisme de TR. À T=3, le coût est anti-Monge dans les **trois** paires d'axes simultanément, et aucune orientation ne le rend Monge. Les seules inégalités disponibles sont donc celles du cube Q, locales autour de bases tendues.

Le rapprochement avec la littérature multi-indices de Monge n'est pas vérifié ici (source non consultée).

## 5. Statut et suite

- **Prouvé analytiquement, non relu** : K, Q, LB et sa variante stricte, SW, la condition nécessaire 4.2.
- **Non prouvé** :
  - V≠∅ en général ;
  - (H+) en x_V : l'argument d'échange connu porte sur l'optimum global, et le transposer à x_V serait circulaire ;
  - le cas L_{B_V} singulier ;
  - les niveaux uniques ;
  - l'existence d'une sortie.
- **Prochaine étape, sans grand scan.** Sur les instances exactes déjà connues (m14r5 et les témoins NX), vérifier (B) en lisant les orbites extrêmes chargées. Une réussite donne une localisation certifiée par LB. Pour chercher une sortie, viser délibérément une couche à μ_j entier ou un squelette à marques forcées (j_g=0 ou K=j_g), puis tester SW, ce qui demande seulement 2 orbites et une inégalité rationnelle.
- **Registre** : non actualisé, puisque aucun fichier n'était autorisé. Je propose d'y ouvrir les entrées K/Q/LB/SW avec le statut « preuve analytique, relecture requise ; nouveauté non établie ».
