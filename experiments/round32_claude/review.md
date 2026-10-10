# Revue indépendante, boucle 32 : propositions A et B

Aucun outil n'a été exécuté et aucun fichier n'a été lu ni modifié. Les seules sources sont les deux documents fournis et le contexte établi de l'énoncé. Ce qui suit est une preuve analytique rédigée par un seul agent. Ce n'est ni une vérification exacte d'instance ni une formalisation compilée.

## 0. Verdict

- **A est valide** sous les hypothèses énoncées. La preuve se simplifie : la connexité du graphe de F devient inutile, grâce à la linéarité en D du facteur ℓ_D (§3).
- **B est valide** et peut être renforcée. Pour tout potentiel dual optimal, l'ensemble de TOUS les couplages optimaux est un polytope. Ce polytope est rationnel dès qu'un potentiel dual optimal rationnel existe. On a en outre E=−cδ·p0/(2T).
- **Aucune faille trouvée.** Les points sensibles (catégories absentes, couche nulle, noyaux de L_B, non-unicité des optima) sont traités au §5.
- **Limites réelles :** l'argument échoue dès que le groupe A a 4 catégories, ou dès que S compte plus d'un mode (§6).

## 1. Cadre

On fixe les notations suivantes :

- s_e(x)=Σ_t x_{t,e_t}
- q_B(x)=Σ_e B_e s_e(x)²
- x·L_B x=T|x|²−q_B(x)
- f(B,x)=−cδ·x/T−(m/2T²)x·L_B x
- Φ(B,δ)=sup_U f(B,·)
- E=min_P Φ
- 𝒟(x)=min_{B∈P} f(B,x)=−cδ·x/T−(m/2T²)(T|x|²−τ(x)), avec τ=min_P q_B
- Q_D=Σ_e D_e s_e², pour D∈Lin(P), c'est-à-dire les degrés de CHAQUE couche nuls
- f(B,·)−f(B',·)=(m/2T²)Q_{B−B'}

Toutes les données sont rationnelles : u, δ et c=g/V. Pour c, on a p=r/m et β=h/m.

**Lemme S (minimax et symétrie).**

1. P est compact et convexe. f est affine continue en B et concave continue en x. Le théorème de Sion donne min_P sup_U f = sup_U 𝒟 = E.
2. B0∈P est défini positif sur U (contexte établi, T≥3). Donc 𝒟≤f(B0,·) est coercive, et un maximiseur dual existe.
3. f est G-invariante. On peut moyenner sur G un maximiseur dual, et un minimiseur de q_·(x) pour x invariant. On obtient p*∈U^G, et sur U^G on a 𝒟=min sur les sommets de P^G.
4. P^G est un polytope rationnel non vide (il contient B0). Ses sommets sont rationnels.

L'invariance par permutation des modes A est légitime : la couche d'une cellule et les u_v dépendent du type seul, et δ dépend de la catégorie seule.

## 2. Lemme F (factorisation)

**Hypothèses.** T−1 modes A ont les mêmes effectifs de catégories, avec c_A≤3 catégories (type, charge). S est un unique mode. On a 0<r<m.

**Énoncé.** Il existe une forme linéaire rationnelle v sur U^G (v≡0 si c_A=2) et, pour tout D∈Lin(P), une forme linéaire rationnelle ℓ_D, linéaire en D, telles que Q_D|_{U^G}=v·ℓ_D.

**Preuve.**

(i) z est dans le radical de Q_D. Pour une cellule de couche j, on a s_e(z)=γ_j=jm−Tr. On en déduit β_D(z,x)=Σ_j γ_j Σ_v x_v d_v^{(j)}(D)=0, et Q_D(z)=Σ_jγ_j²·(1/T)Σ_v d_v^{(j)}(D)=0. Les degrés **par couche** sont indispensables ici : le degré total ne suffirait pas.

(ii) Si y est porté par S, alors Q_D(y)=Σ_i y_i² deg_{(s,i)}(D)=0, car chaque cellule n'a qu'un sommet dans S. Ce n'est pas une propriété de radical : seulement d'isotropie.

(iii) Les deux types sont présents, donc z_A≠0. Si c_A=3, on choisit un w rationnel complétant z_A dans U_A^G. On a alors U^G=Rz⊕Rw⊕U_S^G, et la coordonnée v de w est rationnelle. On obtient Q_D(az+vw+y)=v(vQ_D(w)+2β_D(w,y))=:v·ℓ_D. Si c_A=2, alors U^G=Rz⊕U_S^G et Q_D≡0.

## 3. Théorème A : E est rationnel

**Cas c_A=2.** Q_D≡0 sur U^G pour tout D. Tous les B∈P^G donnent donc la même quadratique, et 𝒟=f(B0,·) sur U^G. La valeur E=max_{U^G}f(B0,·) est rationnelle. De plus, tout couplage invariant est optimal.

**Cas c_A=3.** Soit F* la face optimale du transport min_{P^G} q_B(p*). C'est une face d'un polytope rationnel. Pour deux sommets B,B' de F*, on a Q_{B−B'}(p*)=0, d'où v(p*)ℓ_D(p*)=0. On distingue deux cas.

- **Si v(p*)=0.** On pose W⁰={v=0}. Tous les Q_D y sont nuls, donc 𝒟=f(B0,·) sur tout W⁰ (pas seulement localement).
- **Si v(p*)≠0.** On a ℓ_D(p*)=0 pour les différences de sommets, qui engendrent Lin(F*). Par linéarité en D, on pose W¹_{F*}={ℓ_D=0 ∀D∈Lin F*}, sous-espace rationnel. Q_D y est nul pour D∈Lin F*, donc tous les points de F* donnent la même quadratique f_{F*}. La connexité du graphe est correcte mais superflue.

Dans les deux cas, les sommets hors F* vérifient f_j(p*)>E. Il existe donc un voisinage N de p* sur lequel 𝒟=f_{F*} sur W∩N. Comme p* maximise 𝒟, il est critique pour la quadratique concave rationnelle f_{F*}|_W. Les points critiques forment un sous-espace affine C. Ce sous-espace est rationnel (système linéaire rationnel compatible), et la valeur y est constante. Donc E∈ℚ.

## 4. Théorème B : potentiel et couplage rationnels

1. **Potentiel.** p*∈C, et les points rationnels sont denses dans C. On prend p0∈C∩ℚ∩N. Alors 𝒟(p0)=f_{F*}(p0)=E, donc p0 est dual optimal sur U tout entier. La densité répare exactement le défaut de RT : le point critique rationnel est choisi DANS la région active, et non arbitrairement.

2. **Lemme O.** Pour tout dual optimal p0, même réel, l'ensemble des couplages optimaux est O_P=Π(p0). Π(p0) est l'ensemble des B∈P qui vérifient deux conditions :
   - stationnarité : L_B p0=−(cT/m)δ (L_B préserve U) ;
   - complémentarité : q_B(p0)=τ(p0).

   *Preuve.* Si B est optimal, alors E=𝒟(p0)≤f(B,p0)≤Φ(B,δ)=E. Les égalités donnent les deux conditions. Réciproquement, si B∈Π(p0), la concavité donne Φ(B,δ)=f(B,p0)=𝒟(p0)=E. Le couple est donc un point-selle, pour TOUS les primaux et TOUS les duaux.

   Avec p0 rationnel, Π(p0) est un polytope rationnel non vide. L'invariance est stable : L_{gB}p0=gL_Bp0. On obtient donc un couplage B rationnel et G-invariant. De plus, E=f(B,p0)=−cδ·p0/(2T) est rationnel.

3. **Noyaux.** ker(L_B|U) peut être non nul et l'ensemble dual peut être de dimension positive, sans incidence. La stationnarité place δ dans l'image de L_B, donc Φ(B,δ)=c²δ·L_B^†δ/(2m) est fini et égal à E.

4. **Support (Corollaire Σ).** La composante z de la stationnarité est fixée par les marges : L_Bz=Tz−Σ_jγ_j u^{(j)} est indépendant de B∈P. Un sommet de Π^G(p0), en variables d'orbites et support restreint par complémentarité stricte, a au plus 3(c_A+c_S)−5 orbites positives. Le décompte : 2(c_A+c_S)−2 équations de marges et c_A+c_S−3 équations de stationnarité. Cela donne 16 pour (3,4), ce qui est cohérent avec CS. Cette borne porte sur les orbites, pas sur les cellules.

## 5. Points audités

- **Catégories absentes.** Elles réduisent seulement U^G. Avec c_A=2, Q_D≡0 sans utiliser que P^G est un point.
- **Couche nulle.** (i) reste vrai, car γ_j n'apparaît que sur le support.
- **Singularités.** Seules la concavité des f_B et la définie positivité de B0 servent. Aucune inversibilité n'est requise.
- **Rationalité des données.** Elle est nécessaire (c, δ, u) et vérifiée dans le cadre IG.
- **Sans hypothèse V.** Aucune hypothèse V n'est utilisée.
- **Nature de la conclusion.** Rien ne localise l'optimum dans V.

## 6. Extensions et limites

**Lemme Z (critère général).** Supposons que, pour toute arête D de P^G, le lieu réel des zéros de Q_D|_{U^G} soit une réunion finie de sous-espaces rationnels. Alors les conclusions A et B valent. La preuve est celle du §3 : on choisit la composante contenant p*, puis on utilise la connexité du graphe de F*.

Ce critère couvre :
- les formes semi-définies, dont les zéros sont le radical, rationnel ;
- les produits de formes linéaires rationnelles, donc RT-K dimension≤2 et A.

Il échoue pour les formes indéfinies de rang≥3, ou de rang 2 scindées irrationnellement. Avec c_A=4, il y a deux coordonnées A et un rang jusqu'à 4. C'est cohérent avec la quadrique de rang 4 de la boucle 29, mais je ne l'ai pas revérifiée.

Si S compte au moins 2 modes, (ii) échoue à cause des marges à deux modes. À T≥4, A s'applique seulement si le nombre de modes « ceil » vaut 1 ou T−1.

**Proposition K (formule finie).** Pour c_A=3, on définit :
- e⁰=max_{W⁰}f(B0,·) ;
- pour chaque face F de P^G, e¹_F=sup_{W¹_F}f_F, avec R_F={p∈W¹_F : f_F(p)=e¹_F, f_j(p)≥e¹_F ∀ sommets j}.

Alors :

    E = max(e⁰, max{e¹_F : e¹_F<∞, R_F≠∅}).

*Preuve.* Chaque candidat admissible est réalisé par un p avec 𝒟(p)=e, donc e≤E. Le cas de p* atteint E.

Les candidats sont rationnels, en nombre fini à T fixé. Leur hauteur est polynomiale par Cramer : c'est une piste pour une reconstruction exacte via BX, pas une preuve rédigée. Le test R_F≠∅ est convexe, mais sa décision exacte n'est pas traitée.

## 7. Énoncés exacts et portée

**Théorème A/B.** Hypothèses :
- T≥3, données IG rationnelles ;
- un profil fixé δ∈U, G-invariant ;
- T−1 modes A de mêmes effectifs avec au plus 3 catégories occupées ;
- S constitué d'un seul mode.

Conclusions : E∈ℚ ; il existe un potentiel dual optimal rationnel invariant ; l'ensemble des couplages optimaux est un polytope rationnel ; il contient un couplage invariant rationnel à au plus 3(c_A+c_S)−5 orbites positives.

**Impact, conditionnel.** Les dépendances, que je n'ai pas vérifiées, sont : PB (optimalité globale du profil canonique), CP (réalisabilité), RP (cas rfH entier) et VF.2.

Sous ces dépendances, une constante IG T3 irrationnelle exigerait rfH non entier et les 4 catégories présentes dans le groupe A répété, donc V non vide. Ce n'est pas une preuve que l'optimum est dans V. Aucune instance n'a été calculée, aucune nouveauté n'est revendiquée, et rien ne remplace une relecture par un second agent.
