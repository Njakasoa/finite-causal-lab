# Verdict indépendant DG54

11 octobre 2026, base `df5e4f8b69ae508cc9cccb20d7ab71dcdd8351ec`.
**Avis analytique favorable à la borne universelle 32**, sans objection
mathématique restante identifiée. La piste 64 est valide mais conserve
une variable d'épigraphe inutile. La version finale relue est
`proofs/universal_degree_thirty_two.md`, après les précisions ci-dessous.
Cette revue n'est ni une formalisation compilée ni un calcul universel.

## Réduction interne et normalisation

CS donne bien `d=v−g−1≤5` : les catégories vides sont omises, les g jauges
sont indépendantes, et la direction commune de type z est non nulle et
orthogonale aux jauges. CP impose `delta·z=0`. L'identité propre commune
a une valeur `lambda≥T−1>0`, donc supprimer cette direction préserve
exactement le maximum dual, même pour des couplages singuliers.

La matrice P doit relever les potentiels sur les sommets étiquetés ; les
populations catégorielles sont alors incluses dans `Pᵀdelta` et `PᵀL_B P`.
M dépend de B avec coefficients rationnels ; elle n'est pas déclarée
rationnelle pour un B réel quelconque. Aux sommets rationnels du polytope
invariant, ses coefficients sont rationnels. La positivité de `L_(B0)|U`,
hors du cas T2 déjà nul, rend `M(B0)` définie positive. Ainsi le maximum
Q des formes est coercif, même si certaines formes sont dégénérées.

Le sens du maximum sur B est correct : dans UD, minimiser la variance
des sommes de potentiels maximise la forme laplacienne. La dualité atteinte
donne `E=max_x(2b·x−Q(x))`. Pour b non nul, le minimum rho sur `b·y=1`
est positif et atteint. L'homogénéité donne `2s−rho s²≤1/rho`, avec
égalité en `x=y*/rho`. Donc **E=1/rho**, sans constante omise. Le cas
b=0 donne E=0. Une paramétrisation rationnelle de l'hyperplan laisse
`k=d−1≤4` variables ; le cas k=0 est directement rationnel.

## Transfert dégénéré : points réellement contrôlés

1. **Une seule droite rationnelle.** Pour un ensemble S de a+1 indices,
   transformer le tuple de quadratiques en son premier élément et ses
   a différences est linéaire et inversible. Les conditions génériques
   pour tous les S sont donc simultanément possibles. Leur intersection
   finie, ouverte et dense au sens de Zariski, rencontre l'ouvert euclidien
   où les Hessiennes cibles sont toutes définies positives. L'intersection
   est euclidiennement ouverte et contient des coefficients rationnels.
   Le segment `f_i,epsilon=(1−epsilon)f_i+epsilon h_i` passe par ces données
   génériques à epsilon=1. Aucun polynôme d'exception ne peut donc être
   identiquement nul sur la droite ; il n'y a que finitement d'exceptions.
2. **Compacité uniforme.** Toutes les cibles h_i sont bornées inférieurement
   par une même constante −C. Ainsi
   `F_epsilon≥(1−epsilon)F−epsilon C`. Un point fixé borne supérieurement
   les valeurs minimales. Pour epsilon≤1/2, tout minimiseur appartient
   donc à un sous-niveau FIXE de F, compact par coercivité. Cette étape
   ne demande pas que les quadratiques initiales soient convexes, ni que
   les intermédiaires le deviennent. La convergence uniforme sur ce
   compact prouve `v_epsilon→v`, sans choisir une branche de minimiseurs.
3. **Vrai minimum local sous égalités.** Au minimiseur perturbé, prendre
   TOUTES les quadratiques actives. Plus de k+1 actives est génériquement
   impossible. Les autres restent strictement inférieures dans un voisinage.
   Sur la variété des différences actives, F_epsilon coïncide donc localement
   avec le premier polynôme actif. Il s'agit bien d'un minimum local avec
   égalités, dont les gradients sont indépendants : KKT s'applique. Aucune
   règle non justifiée sur la dérivée d'un maximum non différentiable
   n'est nécessaire.
4. **Degré de la valeur et spécialisation.** Sur `K=Q(epsilon)`, l'algèbre
   réduite des points critiques est finie ; les multiplicateurs sont uniques
   par indépendance des gradients. La multiplication par l'objectif
   QUADRATIQUE est un endomorphisme de cette algèbre. Son polynôme
   caractéristique a degré au plus sa dimension, sans facteur deux
   supplémentaire. Les identités se spécialisent hors d'un ensemble fini
   après inversion des dénominateurs et des facteurs de mauvaise
   spécialisation. Un ensemble actif revient sur une sous-suite infinie ;
   on garde son seul annihilateur. Après suppression des dénominateurs et
   de la puissance commune d'epsilon, le polynôme spécialisé à zéro est
   non nul, rationnel, et annule v par convergence des valeurs.

Ce dernier argument couvre un lieu KKT initial de dimension positive :
aucune algèbre critique finie n'est postulée à epsilon=0. Il ne nécessite
ni une branche analytique unique, ni le produit de tous les annihilateurs.

## Source primaire et comptage

Nie–Ranestad, *Algebraic degree of polynomial optimization*,
[arXiv:0802.1233v1](https://arxiv.org/pdf/0802.1233), proposition 2.1,
théorème 2.2 et corollaire 2.5, pp. 5–8, ont été lus directement.
Ils donnent le comptage critique générique et une borne non générique
lorsque le système critique est de dimension zéro. Cette dernière clause
ne couvre pas seule les données initiales dégénérées ; la perturbation
et la spécialisation ci-dessus sont des arguments supplémentaires.

Avec k variables, un objectif quadratique et a égalités quadratiques,
la substitution dans le comptage donne `N_a=2^a binom(k,a)`. Pour a=0,
la stationnarité est linéaire ; pour a=k, les k égalités ont 2^k zéros
génériques. Le tableau est obtenu par substitution élémentaire :

| k | Valeurs pour a=0,…,k | Maximum |
|---|---|---:|
| 0 | 1 | 1 |
| 1 | 1, 2 | 2 |
| 2 | 1, 4, 4 | 4 |
| 3 | 1, 6, 12, 8 | 12 |
| 4 | 1, 8, 24, 32, 16 | 32 |

L'inversion rho↦1/rho et le facteur IG rationnel non nul ne changent pas
le corps de la valeur. La borne 32 est indépendante du nombre de sommets
rationnels du polytope, bien que ce nombre intervienne dans le nombre
fini de sous-ensembles examinés pour choisir le chemin générique.

## Corrections, arguments écartés et portée

Les précisions de rationalité de M, de positivité de `L_(B0)|U` et de degré
«au plus deux» ont été intégrées dans le texte principal. La convexité
initiale a été retirée des hypothèses de Q54, car l'inégalité de coercivité
reste vraie sans elle. Ces changements ne réduisent pas le contrat IG.

Une perturbation arbitraire peut perdre tout minimiseur : le maximum
`F(y)=max(y,−y)=|y|` est coercif, tandis qu'ajouter `−epsilon y²` à ses deux
polynômes donne un maximum non borné inférieurement. Le segment vers les
cibles bornées inférieurement évite précisément ce défaut. La convergence
de nombres algébriques de degré borné, seule, serait également insuffisante :
une suite de rationnels peut converger vers n'importe quel réel.

Le résultat concerne la VALEUR asymptotique, chaque m,T,r étant fixé avant
q→∞. Il ne donne ni le degré commun d'un potentiel et d'un couplage,
ni un optimum à q fini, ni un moteur d'élimination exécuté. D6 impose une
borne universelle au moins six ; aucune atteinte de 32 n'est établie.
La borne six à trois tours demeure plus fine dans son propre domaine.
L'audit d'antériorité et celui de la réponse Claude restent séparés, sous
responsabilité de root ; l'accord de reviewers n'est pas une preuve formelle.
