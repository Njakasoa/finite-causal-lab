# Rapport d'arbitrage : « Finite Memory and Causal Simulation of a Labelled Source » (main_v0_1) et supplément (supplement_v0_1)

**Portée de ce rapport.** Je n'ai rien compilé ni exécuté, et je n'ai pas lu les sources primaires citées. Les contrôles ci-dessous ont été faits à la main sur le texte fourni. Les contrôles numériques (par exemple $P_E(E_*)\approx0$) sont des recalculs manuels de précision limitée, pas des certifications. Les notes analytiques archivées (C1, FD/AW, DG54, Q54…) ne figurent pas dans les textes fournis. Les énoncés qui en dépendent sont donc classés « non vérifiables ici », et je ne reconstruis pas les arguments manquants.

---

## 1. Verdict

**Erreur mathématique bloquante (au niveau de l'énoncé, corrigeable localement) : une.**
Le Théorème `thm:classe` du manuscrit définit $\mathcal K_s(\delta)$ comme la partie de la fibre « pour laquelle une suite de recouvrement entière est disponible » et affirme que le minimum est atteint. La preuve esquissée prétend aussi qu'une graine et ses pentes entières « recouvrent la valeur de $\Phi$ pour toute paire réalisable ». Lu ainsi, l'énoncé est contredit par le dossier lui-même :
- dans l'instance D6, le couplage optimal $B_*$ est irrationnel ;
- le Théorème `thm:ray` du supplément exclut toute suite affine entière atteignant $C$ ;
- FCL‑077 exhibe une famille convergeant vers un $B$ singulier dont la constante réelle ($27/320$) dépasse $\Phi(B,\delta)=27/640$.

Le résultat compilé (G037–G040) porte sur la fibre fermée entière. Il suffit d'aligner l'énoncé dessus (constat 1).

**Preuve insuffisante dans le texte fourni :**
- le Théorème `thm:32` (degré $\le32$), qui contient aussi une tension dimensionnelle possible (constat 3) ;
- le Théorème `thm:t3-degree` (degré $\le6$ à $T=3$), en tension avec plusieurs entrées tardives du catalogue (constat 4) ;
- les résultats C1, `prop:static` et les cas limites de `thm:mplus1` (constat 12).

**Écarts de portée :**
- hypothèse d'action neutre absente du résumé ;
- la Remarque « trois contrats, trois valeurs » ne compare pas les trois contrats ;
- finitude de $\Delta_s$ sans rayon $D$ ;
- « pentes entières » ;
- avertissement contradictoire sur la période 45 ;
- attribution du cas $T=2$.

**Éditorial :** voir les constats 9 à 16.

**Ce qui tient.** Je n'ai trouvé aucune erreur dans les éléments suivants, dans la mesure où ils sont vérifiables à partir du texte :
- le noyau D6 du supplément (§§1–5) ;
- les identités causales (`thm:identite`, `prop:cond`, `prop:composition`) ;
- le critère d'atteinte entière `thm:atteinte` et la table GH ;
- les quatre applications.

Cela ne signifie pas que ces éléments sont corrects dans leur totalité. Les certificats exacts et les preuves Lean restent à contrôler par l'équipe locale.

---

## 2. Constats numérotés

### Constat 1 — `thm:classe` : ensemble $\mathcal K_s(\delta)$, atteinte et recouvrement aux supports singuliers (erreur d'énoncé)

**Problème.** L'énoncé restreint le minimum aux $B$ « pour lesquels une suite de recouvrement entière est disponible ». Il affirme ensuite « The minimum is attained ». La preuve dit : « the class seed and its integer slopes yield a schedule sequence for every realizable pair and recover the value of (phi) ».

1. **Lecture « graine + incrément rationnel fixe ».** C'est la lecture de la preuve. Seuls des $B$ rationnels sont alors recouvrables.
   - Dans D6, le minimiseur $B_*$ a des masses dans $\mathbb Q(\theta)$, de degré 6 (Théorème `thm:field`).
   - Le Théorème `thm:ray` montre qu'aucun rayon entier affine n'atteint $C$ : $\liminf\ge C+\epsilon_D$.
   - L'infimum sur $\mathcal K_s(\delta)$ vaut bien $C$, par régularisation, mais **n'est pas atteint**. L'énoncé est donc faux dans l'instance de référence de l'article.
2. **Lecture « suite entière de profil fixe avec $A_q/q\to B$ atteignant $\Phi(B,\delta)$ ».** L'appartenance de $B_*$ n'est pas démontrée. Le lemme de courbure du supplément (`lem:curvature`) exige $A_e\ge\kappa q$ sur **toutes** les cellules centrales. Or $B_*$ ne charge que 2136 des 2880 cellules permises, donc la branche « limite strictement positive » de `prop:IG` ne s'applique pas à $B_*$.
3. **Le catalogue contredit l'affirmation de recouvrement.** FCL‑077 donne une somme directe pour laquelle $\Phi=27/640$ mais la constante réelle de la famille vaut $27/320$. Une famille entière convergeant vers un $B$ singulier ne réalise donc pas $\Phi(B,\delta)$ en général.
4. **La preuve correcte est dans le supplément.** La partie « Regularization of singular faces » de `prop:IG` mélange $B$ avec $B_0>0$, approxime par des couplages rationnels positifs, recouvre chacun, puis fait tendre $\eta\to0$. Les jalons Lean G038/G039 font de même. Le minimum est pris sur la fibre fermée $\mathcal F_h$, sans condition de recouvrement.

**Correction (énoncé) :**
> "Let $\mathcal F(\delta)$ be the closed IG fiber of nonnegative tensors $B$ of mass $m$ with unit margins, support in layers $k,k+1$ and the four limiting layer degrees above; no recovery condition is imposed on $B$. Then $q^3(M_q-\lambda_q)\to C_s=\min_{\delta\in\Delta_s}\min_{B\in\mathcal F(\delta)}\Phi(B,\delta)$, and the minimum is attained, possibly at a singular or irrational coupling that is not the slope of any integer ray."

**Correction (preuve) :**
> "Conversely, for each seeded profile $\delta$ and each $B\in\mathcal F(\delta)$ with $\Phi(B,\delta)<\infty$, we mix $B$ with a strictly positive reference coupling, approximate the mixture by strictly positive rational couplings in the same fiber, and recover each approximant by an integer ray issued from the seed. The upper bound follows by letting the mixing parameter tend to zero. A singular limit is never recovered directly: an integer family converging to a singular $B$ need not achieve $\Phi(B,\delta)$ (FCL‑077)."

Supprimer aussi « Curvature at the face boundary controls the deviations… » ou le restreindre :
> "Curvature on the closed product of simplices, under a uniform cell floor on the dominant support, localizes the maximizers of the recovered (positive) approximants; it is not used at the singular limit."

### Constat 2 — $\Delta_s$, « période suffisante », « pentes entières » et hypothèse de graine (écart de portée)

- **(a) Finitude de $\Delta_s$.** Sans rayon, l'ensemble des profils centrés réalisés par une graine dans la classe est **infini**. Tout profil borné vérifiant les congruences et les sommes nulles est réalisable à $q$ assez grand, par le critère CP de `eq:CP`/FCL‑096. Le terminal Lean $\mathcal C_{P,s,D}$ fixe un rayon $D$ avant $P$ et $s$. Le manuscrit doit faire de même.
- **(b) « Sufficient period ».** Le terme n'est pas défini dans le manuscrit. Je propose : une période $P$ telle que la limite existe sur chaque classe, et telle que $P\,u_L$ et $P\,u_H$ soient entiers.
- **(c) « integer degree slopes », « actual integer slopes ».** Les pentes $u_L=2/9$ et $u_H=1/15$ (D6) ne sont pas entières. Ce qui compte, c'est l'intégralité des produits période × pente (hypothèse de FCL‑140).
- **(d) L'hypothèse de graine est automatiquement satisfaite.** D'après G037, les minimiseurs eux-mêmes fournissent une graine centrée dans chaque classe de la période construite. L'hypothèse « class containing an actual schedule seed » est donc automatique pour cette période. La phrase « Without the seed and its integer slopes, this formula does not identify the limit » suggère à tort l'existence de classes sans graine.

**Correction :**
> "Fix $D\ge0$ and a period $P>0$, chosen before the residue $s$, such that $P u_L, P u_H\in\mathbb Z$. Let $\Delta_s$ be the finite set of centered profiles $\delta$ with $\|\delta\|\le D$ realized by a central integer tensor at some $q_0\ge 2mT$, $q_0\equiv s\pmod P$. For the period constructed in Theorem 6.x, every residue class admits such a seed (an eventual integer minimizer is one), so the formula applies to all classes."

Je suggère aussi de fusionner `thm:global-classes` et `thm:classe`.

### Constat 3 — `thm:32` (degré $\le32$ à tout horizon fixé) : preuve absente et tension dimensionnelle (preuve insuffisante, point de vigilance majeur)

1. **Aucune preuve dans les textes fournis.** L'esquisse (« face and symmetry reductions… stationary system of bounded rank… elimination ») ne permet aucune vérification. Le catalogue renvoie à FCL‑222 (Q54 : le minimum d'un maximum coercif de quadratiques rationnelles sur $\mathbb R^k$ est de degré $\le\max_a 2^a\binom ka$, « including degeneracies ») et à FCL‑223/225.
2. **La valeur 32 suppose $k=4$.** On a $\max_a 2^a\binom4a=2^3\binom43=32$. Pour $k=5$, la borne serait $80$ ($a=3$ ou $4$).
   - Dans la paramétrisation D6, les potentiels « bruts » $(0,x,0,z)$ et $(0,u,0,w)$ ont exactement quatre contrastes. Ce choix annule aussi le décalage de type inter‑groupes $y=(h_{AH0}-h_{AL0})-(h_{BH0}-h_{BL0})$.
   - FCL‑232 (O59, plus tardif que DG54/UW55) établit que **$y\neq0$ à l'optimum unique** dans deux classes CP à $T=5$.
   - Décompte générique : 8 potentiels de catégories, moins 2 centrages par groupe, moins la direction propre commune de type (FCL‑146), soit **5** variables. Ce sont $x,z,u,w,y$.
   - Si DG54 suppose $y=0$, la réduction est fausse en général. Si DG54 conserve $y$, il faut expliquer comment l'on obtient $k=4$.
   - Les constantes de FCL‑232 sont rationnelles, donc cela ne réfute pas la borne 32. Cela met en doute sa **preuve**.
3. **Cas dégénérés.** Pour un ensemble critique de dimension positive, borner le degré de la **valeur** est plausible : la valeur est constante sur une composante. Choisir un **point** témoin de degré borné (JT55) demande un argument que les comptes génériques (Nie–Ranestad, ED‑degree) ne fournissent pas, comme le manuscrit le reconnaît. Les entrées FCL‑142/148/156 citent « BPR 14.16 » (Basu–Pollack–Roy), qui est absent de la bibliographie.
4. **Formulation.** « the optimal constant … can be chosen » est impropre : la constante est fixée, seul le témoin se choisit.

**Correction :**
> "Assume the reduction of [technical note X, §Y] of the class problem to the minimum of a coercive maximum of finitely many rational quadratics in $k=4$ real variables, including the intergroup type offset or a proof that it vanishes. Then $C_s$ is algebraic of degree at most $\max_a2^a\binom4a=32$, and some optimal limiting pair (potential, coupling) has all coordinates in one real field of degree at most $32$. This concerns the limiting variational problem, not finite-size schedules or kernels."

Tant que la réduction n'est pas fournie, marquer `thm:32` « [A, proof in archived notes, not reproduced] ».

### Constat 4 — `thm:t3-degree` (degré $\le6$ pour tout paramètre admissible à $T=3$) : vérifiable partiellement ; tension avec le catalogue

**Vérifié.**
- Les quatre branches sont exhaustives. Avec $k=\lfloor3r/m\rfloor\in\{0,1,2\}$ et $h=3r-m$, on a $k=1\iff 0\le h<m$, c'est‑à‑dire $c=2m-3r>0$, et $h=0\iff\beta=0$ (cas commensurable CG).
- Le mécanisme du degré 6 est cohérent. Sur une branche à un paramètre, $E(\theta)=N(\theta)/D(\theta)$ avec $\deg D=4$ (rang 4 du pinceau) et $\deg N=3$. Le numérateur $N'D-ND'$ a pour coefficient dominant $(3-4)n_3d_4\neq0$, donc il est de degré exactement 6, ce qui donne la borne $2\operatorname{rank}D-2=6$ de FCL‑258.
- Dans D6, le coefficient dominant de $\det P(X)$ vaut bien $(2/3)^2(2/3)^2=16/81$ (permutation $(14)(23)$, signe $+$), ce qui concorde avec l'Annexe A.
- Identité générale utile : pour $T=3$, $k=1$, on a $V=9p(1-p)-\beta(1-\beta)=2$ identiquement (avec $\beta=3p-1$). C'est cohérent avec $V=2$ en D6.

**Non vérifiable ici.** Les preuves FD (FCL‑178 : « image of variations of dimension at most one and rank at most four », 115 circuits par couche) et AW (FCL‑179) ne sont pas fournies.

**Tension interne à expliciter.**
- FCL‑233 (manche 60, $T=3$, $m=9$, $r=4$) énonce un degré **$\le12$** conditionnel (« an optimum in H0∪H1 has degree at most 12; universal coverage is not proved »).
- FCL‑254 et FCL‑262 (manche 79, $T=3$) redémontrent des bornes $\le6$ conditionnelles à des strates de support.
- FCL‑261 laisse 450 obligations de fermeture ouvertes.

Si FCL‑180 (manche 34) donnait déjà le degré $\le6$ universel à $T=3$ pour la valeur et un témoin, ces entrées portent nécessairement sur d'autres objets : tous les points‑selles, le corps joint de chaque optimum, ou la rationalité. Le manuscrit affirme « its closure obligations do not undermine the three-round algebraic existence bound » sans le justifier.

**Correction :** ajouter une phrase de dépendance explicite, par exemple :
> "Theorem 6.3 is an existence statement for one optimal limiting pair and for the value. The later catalogue entries FCL‑233, FCL‑254 and FCL‑262 concern the fields of *all* complete saddles in specified strata (respectively degree $\le12$ under alignment and $\le6$ in four declared strata). Their open closure obligations (FCL‑261) bear on these uniform statements and on rationality, not on Theorem 6.3."

Cette phrase n'est acceptable que si c'est réellement le cas. Sinon, la preuve de FCL‑180 est incomplète.

Préciser aussi « joint witness » :
> "…the class constant and at least one optimal limiting pair (potential, coupling) lie in a real number field of degree at most six; no claim is made about finite-size schedules or kernels."

### Constat 5 — `thm:instance` : avertissement contradictoire sur la période 45 (incohérence de portée)

**Problème.** Le manuscrit écrit : « Neither a sufficient or minimal period of 45 nor the same constant in incompatible classes is asserted. » Or :
- le Théorème `thm:main` du supplément démontre la limite le long de **toute** la classe $q\equiv7\pmod{45}$ ;
- le supplément recolle les 60 sous‑classes modulo 2700 par `prop:PB` ;
- la ligne Lean G017 affirme la même chose.

Le dernier paragraphe de §`sec:d6-class-constant` (« including possible terms outside class 7 modulo 45 ») est vide si $45\mid P$. C'est le cas dès que $P u_L=2P/9$ et $P u_H=P/15$ sont entiers, ce qu'exige la construction d'incrément de FCL‑140. Dans le cas contraire, la phrase impliquerait l'égalité de $C$ entre classes modulo 45 de fractions canoniques différentes, ce qui serait non trivial et non démontré.

Cohérence vérifiée : la seule classe d'atteinte GH est $q\equiv5\pmod{45}$ (il faut $30\mid 2q-10$ et $9\mid 2q-10$). Elle ne peut pas partager une classe modulo $P$ avec 7 si $45\mid P$, ce qui concorde avec la positivité de $C$.

**Correction :**
> "The limit along the whole class $q\equiv7\pmod{45}$ is proved (Supplement, Theorem 1.1). Since the constructed period $P$ satisfies $Pu_L,Pu_H\in\mathbb Z$, it is a multiple of $45$, so condition (compatible-class) is equivalent to $s\equiv7\pmod{45}$. We assert neither that $45$ is a sufficient period for the other residues modulo $45$, nor any value of $C_s$ in those residues, nor minimality of any period."

L'équipe doit vérifier dans la signature Lean que $45\mid P$.

### Constat 6 — Résumé et introduction : hypothèse d'action neutre omise (écart de portée)

L'identité $\varepsilon^\star=1-M^{-T}$ n'est démontrée (et compilée, G041) que pour des interfaces dotées d'une action neutre $a_0$ avec $R(i,a_0)=i$, et avec $\mathsf O=\mathsf L$. Sans action neutre, la borne inférieure s'effondre. Exemple : si toutes les actions renvoient une observation constante, la source est triviale et l'erreur vaut 0. Le résumé et la première puce de l'introduction énoncent l'identité sans cette hypothèse.

**Correction (résumé) :**
> "Under the robust contract, for interfaces with a neutral action that returns the label, the minimax error is $1-M(n,m,T)^{-T}$…"

### Constat 7 — `rem:trois-valeurs` : les « trois valeurs » ne sont pas celles des trois contrats (écart de portée)

Les trois valeurs ont été vérifiées :
- C1 : $\sqrt2-1$, car $(1-2^{-1/2})^2=3/2-\sqrt2$ ;
- C2 : $3/4$, car $M(2,1,2)=2$ ;
- graine partagée : succès $\min(1,m/n)=1/2$.

En revanche, la troisième valeur appartient à une classe de ressources hors contrat, pas à C3, qui est asymptotique et exige $m\ge2$. L'introduction (« We separate three contracts … and show, even in the smallest instance, that they have different values ») est donc inexacte.

**Correction :**
> "Remark (Contract and resource dependence). For $n=2,m=1,T=2$, the C1 error for a uniform bit is $\sqrt2-1$, whereas the robust C2 error is $3/4$; contract C3 is asymptotic and has no value at this size. If a persistent seed shared by the encoder and the transducer is supplied outside the budget, the robust error becomes $1/2$; this is a different resource class, outside C1 and C2."

### Constat 8 — Attributions (antériorité)

- **Cas $T=2$.** Le supplément (§`sec:prior`) reconnaît que Ben‑Shimon–Eisner–Hoory [bsh] couvre la relaxation matricielle à sommes de lignes entières et sa réalisation, et qu'elle « must be attributed ». FCL‑043 dit aussi qu'aucune nouveauté n'est revendiquée. Pourtant, le manuscrit rattache ce cas à [gale, courtois] et classe [bsh] parmi les travaux qui « do not automatically identify our multilinear norm ». Pour $T=2$, la norme multilinéaire **est** la norme d'opérateur.
  **Correction :**
  > "For $T=2$, the relaxation with integer margins and its integer realization are covered by Ben‑Shimon, Eisner and Hoory [bsh] for nonnegative symmetric matrices; we include the matrix case for completeness and claim no novelty for it."
- **Pondération normale.** La preuve de `thm:identite` utilise la pondération normale de Lu–Man [lu], comme le dit le supplément (`prop:normal`). Il faut la citer dans le corps.
- **Références absentes.** Ajouter Basu–Pollack–Roy (cité « BPR 14.16 » dans FCL‑142/148/156). Signaler Kunert–Martin comme non vérifié, ce que fait déjà le supplément.
- **Décompte des textes.** Le supplément annonce 21 textes distincts (concorde avec les 21 entrées bibliographiques : 15 + 6, avec 4 relectures parmi 10 consultations). Mais §`sec:formal-frontier` répète « fifteen primary texts ». À harmoniser.

### Constat 9 — `prop:bit` : formulation conditionnelle inexacte (éditorial à contenu mathématique)

« is not attained when the optimal probabilities are irrational » : pour tout $T\ge2$, $p=1-2^{-1/T}$ est irrationnel. J'ai vérifié l'unicité de l'optimum, à la symétrie $0\leftrightarrow1$ près :
- à $\prod(1-p_t)=1/2$ fixé, la concavité stricte de $u\mapsto\log(1-e^u)$ force $p_t$ constant ;
- la branche où les deux masses diagonales sont $<1/2$ ne fait pas mieux.

**Correction :**
> "For every $T\ge2$ the optimum is attained exactly at the two bit-symmetric product laws with $(1-p)^T=1/2$, whose parameter is irrational; hence no rational machine attains it, although rational machines approach it."

### Constat 10 — « Four rational applications » (éditorial)

Dans l'application 2, $\lambda_4$ est la valeur en la racine positive de $2z^4+2z^3-4z-1=0$ (calcul direct de la dérivée). Ce polynôme n'a pas de racine rationnelle, donc $\lambda_4$ est très probablement irrationnel. Dans l'application 1, $M=\sqrt[3]4$, même si le succès $1/4$ est rationnel.

**Correction :** « Four exact applications », déjà employé comme titre de section.

### Constat 11 — `prop:energie` : « positive quadratic form » (éditorial)

$\operatorname{Graph}_B$ est seulement semi‑définie positive, et l'énoncé traite justement son noyau.

**Correction :** « define the positive semidefinite quadratic form ».

### Constat 12 — Contrat C1 (§`sec:C1`) : obligations non vérifiables ici ; identités vérifiées

Les preuves C1 sont archivées séparément.

**Vérifié :**
- `thm:mplus1` avec $m=1$ redonne `prop:bit`.
- Avec $m=2$, $T=3$ ($k=1$, $s=0$), l'équation scalaire $3t^2-t-1=0$ donne exactement $\mathcal E=1/3-(1-t)^3/(1+t)=(13\sqrt{13}-41)/18$. Le calcul : $(5-\sqrt{13})^3=320-88\sqrt{13}$, puis $\mathcal E=(26\sqrt{13}-82)/36$. C'est la même valeur que celle annoncée, et la forme réduite de FCL‑016 est cohérente.
- Unicité de $(\lambda,t_j)$ par monotonie : pour $\lambda>0$, $t\mapsto\lambda t^{r+1}+t$ croît de $0$ à $1+\lambda$ ; ensuite, $\lambda+\sum t_j^{-r_j}$ croît en $\lambda$, de $\ell$ (en $\lambda\to0$) à une valeur $>1+\ell$ (en $\lambda=1$).
- $2/(e\log2)\approx1{,}0614757$ concorde avec FCL‑024.
- Les exposants de coût ($N+1$ pour $C_{\rm stat}$, $N$ dans $A$) sont cohérents, contrôlés sur $K=m$ et sur $m=1,K=2$, où $C_{\rm stat}=A=2^{N+1}$.

**Non vérifiable ici :**
- les cas limites de `thm:mplus1` et l'avantage strict « exactement quand $m\ge2$, $T\ge3$ » ;
- la non‑atteinte rationnelle pour $(13\sqrt{13}-41)/18$, qui exige l'unicité de l'optimum dans toute la classe HMM ;
- les bornes de capacité et le préfixe majorant ;
- `prop:static` et `eq:min-memory`.

Pour ces derniers, je n'ai vérifié que la cohérence algébrique : $L\le K\iff n-D\ge\lceil n/K\rceil$ redonne `eq:min-memory`, avec $\varepsilon=0\Rightarrow m_{\min}=n$.

### Constat 13 — Application 2 : formulation incomplète

« This verdict determines neither $M(11,2,3)$… » est vrai pour le critère seul. Cependant, le manuscrit (§5) et FCL‑059 affirment que la valeur à deux états et trois tours est déterminée pour tout $n$.

**Correction :**
> "The criterion alone determines neither $M(11,2,3)$ nor the gap; the exact value follows from the separate two-state, three-round classification (FCL‑059), which is not reproduced here."

### Constat 14 — Phrases internes ou de procédure dans le manuscrit (éditorial)

- « The three-round degree-six result already covers all admissible IG parameters, so it should not be listed as open at that horizon. » se lit comme une consigne aux auteurs.
  **Remplacer par :**
  > "At three rounds, Theorem 6.3 gives the degree bound six for all admissible parameters; the open question concerns horizons $T\ge4$."
- « Likewise, failure of a weaker divisibility test does not refute the complete criterion » est obscur. À préciser ou supprimer.
- Le supplément v0_1 cite des « versions 0.2, 0.3‑local, 0.4‑local, 0.5‑local ». À harmoniser avec les noms de fichiers.
- « G044 : 3144 déclarations, sept nouvelles depuis G043 » alors que l'index G042–G044 liste 23 identifiants. Ce n'est pas contradictoire, mais il faut préciser quelles déclarations sont nouvelles en G044.

### Constat 15 — Comptabilité mémoire (aucun défaut, deux précisions)

- Le contrat est cohérent partout : lecture unique de l'étiquette, action avant observation, horloge externe, toute mémoire persistante comptée. La graine et l'historique du testeur ne sont pas comptés, car ils appartiennent à l'adversaire. Le clonage PB est un outil de comparaison « sans mémoire ajoutée ».
- FCL‑006 utilise un « full final recorder outside the controller's memory budget », et FCL‑052 change explicitement mémoire et horizon. Ni l'un ni l'autre n'est utilisé par le corps. Je recommande une phrase dans le guide de lecture du catalogue :
  > "Entries FCL‑006 and FCL‑052 use different resource accounting and are not invoked by the main text."
- Les coûts de capacité ($C_{\rm dyn}$, $C_{\rm stat}$, $A$) sont des masses non normalisées. Le manuscrit le dit correctement.

### Constat 16 — Hypothèse de `thm:relaxation` « with boundary conventions detailed in the supplement »

Le supplément ne détaille pas ces conventions au‑delà de la ligne Lean G031 (« Includes $b=0$, $k=0$, $k=T-1$ »).

**Indépendamment, j'ai vérifié la réciproque** : tout tenseur à degrés constants sur les couches $k,k+1$ a pour norme $\lambda_q$. En coordonnées de probabilité, $G_A$ est concave. Au point à deux niveaux, le gradient est constant par mode si et seulement si la condition scalaire stationnaire est satisfaite. C'est la condition KKT, et le maximum est global.

**Correction :**
> "…is minimizing; the cases $b=0$, $k=0$ and $k=T-1$ are included in the compiled statement (G031)."

---

## 3. Identités vérifiées et affirmations non vérifiées

### 3.1 Vérifiées à la main

**Contrat causal**
- `prop:cond` : la preuve est correcte. Le recouvrement sur $F^c$ est $\le1-b$, et $\min(P/a,Q/b)\ge\min(P,Q)/b$.
- `prop:composition` : la borne additive $\alpha+T\beta$ par couplage est correcte.
- `thm:identite` est cohérent sur deux cas : divisible ($M=q$ par Hölder et vecteurs constants) et $n\le m$ ($M=1$).
- Logique de la borne supérieure : les propositions $z_t$ sont indépendantes des actions, donc le succès ne dépend pas de la politique. Pour une politique déterministe et une préparation ponctuelle, l'erreur en variation totale vaut $1-$succès. On conclut par convexité jointe de la variation totale.

**Données GH**
- $0\le k<T$ équivaut à $r<m$ ($q\ge1$).
- Table des quatre degrés : les degrés hauts somment à $(kn+b)/(Tr)=q+1$ et les degrés bas à $\ell q/\ell=q$.
- Instance D6 : $k=1$ pour $q\ge6$, $a=2q-10$, $b=14q+20$, $d_L^*=(2q-10)/9$, $d_H^*=(q-5)/15$.
- Table de la fibre : limites $a/q\to m(1-\beta)$ et $b/q\to m\beta$.

**Critère d'atteinte (`thm:atteinte`)**
- La nécessité découle de l'intégralité des degrés de couche $k$. Ceux de la couche $k+1$ en découlent.
- La suffisance découle d'une construction de type Gale, avec $T\mid ka$ comme conséquence.
- Pour $m=2$, $r=1$, le critère se réduit à $T\mid nk(k+1)$.
- Cohérence avec le reste du dossier :

| Cas | Classes atteintes | Concorde avec |
|---|---|---|
| $m=3,T=2,r=1$ | $q$ impair | FCL‑043/045 |
| $m=3,T=2,r=2$ | $q$ pair | FCL‑043/045 |
| binaire $T=3$ | $q\equiv1\pmod3$ | FCL‑057 |
| $m=3,T=4,r=1$ | $q\equiv1\pmod4$ | FCL‑086 |
| $m=3,T=5,r=1$ | $q\equiv3\pmod5$ | FCL‑090 |
| $m=5,T=3,r=2$ | $q\equiv4\pmod9$ obstrué | FCL‑089 |
| D6 | $q\equiv5\pmod{45}$ | — |

- Cas limite $b=0$ (application 1 : $k=T-1=2$, $a=3$) : les deux divisibilités tiennent.

**Constantes C3**
- $c=\lim q(z_q-1)=g/V$ par dérivation logarithmique en $z=1$. L'écart vaut $Tr\ell/(nm)\sim g/q$ et la pente vaut $-V$.
- $V>0$ pour $T\ge2$.
- D6 : $g=45/64$, $V=2$, $c=45/128$, $S_q(1)=180$, $S_q'(1)=-512q+40$, $f'(1)=45/64$, $g^2/(2V)=2025/16384$.
- $\Gamma=c^2/(2m)=2025/524288$.
- Changement de variable $x=-(3c/16)p$ : coefficients $c^2/16$ et $c^2/32$ corrects.
- Limite de la hessienne $-\tfrac{16}{9}L_B$ : diagonale $-32/9$, termes croisés $16/9$.
- $L_B\le3I$, $F\ge\|\delta\|^2/3$, et le rayon de profil $96(C_0+1)/c^2$.

**Normalisation de l'énergie, vérifiée indépendamment sur deux cas**
- $m=2,T=3,r=1$, $\theta=1/3$ : la fibre est unique (1/3 sur six cellules) et $F=4/5$, d'où $C=\tfrac{9}{256}\cdot\tfrac45=9/320$, comme dans FCL‑076.
- $m=3,T=2,r=1$, $q$ pair : $F=2/3$ au couplage de bord $w=0$, d'où $C=\tfrac{2}{27}\cdot\tfrac23=4/81$, comme dans FCL‑045 (obtenu par la voie matricielle).
- La relation $C=\tfrac{c^2}{2m}E$ est reproduite exactement pour FCL‑144 (deux classes), 145 (trois), 151 (deux), 160 (deux), 172, 175, 229 et 231.

**Noyau D6 (supplément)**
- Constantes du lemme de courbure : $1/(32\cdot1152)=1/(16m^2T^2)$, argument de chemin et $\gamma(\kappa)$.
- $C_0$ de `prop:upper`, construction cyclique et équations de déficit.
- Étapes de `lem:near` : $\ell_{3/2}$ et Taylor, mélange doublement stochastique, sécante, défauts $D_0,D_3$, dérivées $t(d^{(1)}+td^{(2)})$ et $t^{-2}(\cdots)$, Euler.
- Populations $(3,3,9,1)/(4,2,8,2)$, charges centrées, somme haute nulle, $N_0=356/45$.
- Congruences $\Rightarrow q\equiv7\pmod{45}$.
- Graine $q=97$ de masses $(184,1378)$ et incrément de masses $(90,630)$.
- Degrés de $B_0$ et $H_0=2700B_0$ (cellules 5 et 21).
- Masses de couche du certificat : 2 et 14.
- Signe des écarts tirés de `eq:orders`.
- Logique de dualité dans `prop:saddle`.
- Critère de Rabin modulo 53 (le coefficient dominant n'est pas divisible par 53).
- Logique de `thm:field`, `thm:height` (diagonale $4N$, Hadamard), `thm:ray` et `thm:presburger`.
- Contrôle numérique manuel : $P_E(3{,}008137596)\approx0$ à environ $10^{-9}$ près en relatif, et $f(\theta)\approx0$ près de $0{,}0265161750$.
- $\Gamma E_*\approx0{,}0116185734$.

**Comptages**
- 23 + 196 = 219 identifiants Lean (recompté ligne à ligne).
- 262 entrées de catalogue en 10 familles, sans identifiant manquant.
- 21 entrées bibliographiques.

### 3.2 Non vérifiées : obligations hors du texte fourni, ou certificats

- Coefficients de $D$, $N$ et $P_E$. Positivité de $\tau$. Les 2136 cellules et la connexité. Les 14 égalités duales. Le rang 6 de $1,E,\dots,E^5$.
- `prop:PB` (dilatation et réplication). Seule la logique a été suivie.
- Notes FD/AW (`thm:t3-degree`), Q54/DG54/JT55/UW55 (`thm:32`).
- Résultats C1 (constat 12) et `prop:static` (optimalité parmi toutes les programmations).
- Classification à quatre tours ($n=3$ : j'ai vérifié que le calendrier $\{1100,1011,0111\}$ donne exactement $(9-\sqrt{17})/32$, mais pas son optimalité).
- Toutes les portées Lean revendiquées.
- Tous les certificats du catalogue au‑delà des recoupements de §3.1.

---

## 4. Applications et figures vectorielles

**Application 1** ($n=3$, $m=2$, $T=3$) : **correcte.**
- Blocs : $B_{1,1}=\{0,1\}$, $B_{1,0}=\{2\}$, $B_{2,1}=\{0,2\}$, $B_{2,0}=\{1\}$, $B_{3,1}=\{1,2\}$, $B_{3,0}=\{0\}$.
- Succès par étiquette : $\tfrac12\cdot\tfrac12\cdot1$, $\tfrac12\cdot1\cdot\tfrac12$ et $1\cdot\tfrac12\cdot\tfrac12$, soit $1/4$ chacun.
- L'émission $j+a$ est injective en $j$. Pour une préparation ponctuelle et une politique déterministe, la probabilité de la transcription idéale vaut donc exactement $1/4$, et la variation totale vaut exactement $3/4$.
- $M=\lambda=\sqrt[3]4$ (avec $z^3=2$), car le tenseur est uniforme sur la couche $k=2$ et $b=0$.
- Recoupement : la borne entropique de FCL‑032 donne aussi $1/4$ (car $3\mid6$), et FCL‑035 donne $s_3=2^{-2}$.

**Application 2** : **correcte**, sous réserve des constats 10 et 13.
- $q=4$ : $(9,1,3,6)$. Le témoin a des marges $(4,5)$, et les degrés $(2,1,2,4)$ correspondent à la table.
- $q=5$ : $(11,1,4,7)$, avec $3\nmid4$ et $3\nmid8$. Le critère binaire $3\nmid22$ concorde.

**Application 3** : **arithmétique correcte.**
- $\sigma_2=1/2$, $\sigma_3\approx0{,}382$, $\sigma_4=1/3$, $K=2$, $m_{\min}=10$, statique $1/8$.
- Interprétation contrôlée : $L$ est la taille, en étiquettes, des composantes chemins.
  - $m=10$ : 6 paires, chacune en collision une fois (2 collisions par tour).
  - $m=9$ : 3 chemins de 4 étiquettes (3 collisions par tour).
  - $m=8$ : $D=n$, succès $1/4$.
- La minimalité dépend de `prop:static` [A], non fourni.

**Application 4** : **correcte.**
- $\alpha=1/1000$, $\beta=1/5000$ (deux entrées décalées de $1/5000$), $2501/5000$, et la borne $1/1000+3/5000=1/625$.
- Les lignes restent positives : $1251/5000$ et $3751/5000$.
- Le supplément précise à juste titre l'intégration de la graine privée.

**Figures (environnement `picture`, donc vectorielles)**
- **Fig. 1.** Topologie cohérente.
  - La légende affirme que « $S_t$ … initializes the next round », mais aucune flèche ne ramène $S_t$ à $S_{t-1}$. Ajouter une boucle, ou écrire « $S_t$ becomes $S_{t-1}$ at the next round (loop not drawn) ».
  - Les pointes de flèche de l'horloge ($y=28{,}5$) et de l'action ($y=30$) se superposent presque sur le bord gauche de $Q_t$.
  - Notation $Y_t$/$H_t$ dans la figure, mais $o_t$/$h_t$ dans le texte : à harmoniser.
- **Fig. 2.** Coordonnées vérifiées : $y=17+4T\log_2q$ en mm, soit $25\ldots49$ pour $q=2$ et $29{,}68\ldots67{,}72$ pour $q=3$. La légende est correcte.
- **Fig. 3.** Les blocs et les mots correspondent exactement à l'application 1.
- **Fig. 4.** L'échelle est linéaire (96 mm par unité) et les hauteurs 32, 48 et 12 sont correctes. La barre statique n'est remplie que sur 11 mm dans un cadre de 19 mm, alors que les barres dynamiques sont hachurées : style à unifier.

---

## 5. Vérifications prioritaires restantes

1. **`thm:classe`** : réécrire selon le constat 1 et vérifier mot à mot l'alignement avec `gh_global_class_variational_limit` et `gh_global_class_asymptotics` (fibre $\mathcal F_h$, rayon $D$, paires effectivement amorcées).
2. **`thm:32`** : produire la réduction explicite à $k$ variables, avec la valeur de $k$. Établir si le décalage inter‑groupes $y$ de FCL‑232 est éliminé ou conservé. Traiter les composantes critiques de dimension positive. Ajouter BPR à la bibliographie.
3. **`thm:t3-degree`** : fournir FD/AW, ou au moins la carte des dépendances. Justifier par écrit la compatibilité avec FCL‑233 (degré $\le12$ conditionnel à $T=3$), FCL‑254, FCL‑261 et FCL‑262.
4. **Lean** : vérifier que la période construite satisfait $Pu_L,Pu_H\in\mathbb Z$, donc $45\mid P$ en D6. Corriger l'avertissement de `thm:instance` (constat 5).
5. **Reconstruction indépendante du certificat D6** : $\tau>0$, $D(X)$, $N(X)$, $f=\mathrm{num}(N'D-ND')$ à normalisation près, $P_E$ comme polynôme minimal de $N/D$, les 2136 cellules et la connexité, les 14 écarts.
6. **Énoncés de portée** : action neutre dans le résumé, Remarque 2.1, $\Delta_s$ fini, « period × slope integral », « joint witness » limité au problème limite.
7. **Notes C1** : unicité et non‑atteinte rationnelle pour $(13\sqrt{13}-41)/18$, cas limites de `thm:mplus1`, optimalité de `prop:static`.
8. **Antériorité** : vérifier [bsh] (référence datée de juillet 2026, que je n'ai pas pu consulter), attribuer le cas $T=2$ dans le corps, citer [lu] dans la preuve de `thm:identite`.
9. **Éditorial** : constats 9 à 11, 13, 14 et 16, figures 1 et 4.

Après le constat 1, je n'ai pas identifié d'autre défaut affectant le noyau D6 ou les identités causales. Cela ne vaut pas certification : les certificats exacts, les preuves archivées et les portées Lean restent à contrôler par l'équipe locale.
