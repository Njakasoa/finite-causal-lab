# Revue de construction : vrais tests asymptotiques en amplitudes

Revue par l’auteur de la formalisation, sans revue indépendante revendiquée.
L’attestation repose sur les compilations, les sources gelées et l’audit
complet des axiomes ; cette note ne remplace pas ces preuves.

## Objets et quantificateurs

Le format reste trois modes indépendants, chacun indexé par Fin16.
La norme est le maximum de Φ_A(p) sur p≥0 et Σ_i p_ri³=1 pour chaque mode.
Les suites sont indexées par un type quelconque ι avec un filtre l ;
q:ι→ℕ tend vers atTop. La minoration de cluster impose NeBot l.
Les formulations couvrent donc les sous-suites naturelles divergentes.
Aucune symétrie entre modes n’est supposée.

Le lemme général prend un profil y unitaire, les poids β=y³ et une
amplitude h. Les identités sont exactes, sans dérivée au bord :

    Φ_A(y(1+h))−Φ_A(y) = Σ margin(C)h + Q_C(h)+R_C(h), C=A·Πy,
    Q_C(h)=Σ C(h0h1+h0h2+h1h2), R_C(h)=Σ Ch0h1h2.

Si y(1+h) est aussi unitaire, Σβh=−Σβh²−Σβh³/3 dans chaque mode.
Le module TensorAmplitudePolynomial prouve donc aussi l’identité exacte
avec résidu margin(C)−Φ_A(y)β et reste cubique explicite. Les coordonnées
nulles de y ou du concurrent ne sont pas exclues dans ces identités.

## Tests et normalisation effectivement construits

Pour un potentiel centré x fixé, y_q est normalizedReference(t_q) et
w_q,ri=x_ri−Σ_j y_q,rj³ x_rj. Lean prouve Σβ_q w_q=0 exactement
et w_q→x, puisque β_q→1/16 et Σx=0. Le test brut est y_q(1+w_q/q²).
Il est finalement non négatif ; ses masses cubiques tendent vers un.
Les trois modes sont réellement normalisés par vectorCubeNormalizer,
et normalizedAmplitudeTest appartient finalement à unitDomain.
Aucune admissibilité ou domination du test n’est une hypothèse.

Le calcul de chaque masse est exact : U_r=1+3V_r/q⁴+T_r/q⁶.
CubeNormalizerLimit établit N³U=1, N→1, puis

    (N−1)(N²+N+1)=−N³(U−1).

Si k(U−1)→D, alors k(N−1)→−D/3. Avec k=q⁴, la correction vaut −V_r.
Le télescopage du produit N0N1N2 donne −Σ_r V_r. Ces corrections ne sont
pas cachées dans une hypothèse de Taylor et portent sur les vrais
normalisateurs du test, chacun calculé séparément.

## Passage au polynôme limite

Les modules génériques demandent des limites de cellules pondérées,
cubes de référence et résidus, puis en déduisent la limite du vrai test.
ReferenceAmplitudeLimits décharge ces demandes pour le paramètre scalaire
effectivement construit : t_q→1, β_q→1/16, Πy_q→1/16 et
q(t_q−t_q²)/(6+10t_q³)→−(45/128)/16.
Pour les couches B_q centrales à marges totales q+highIndicator,
Φ_(merged B_q)(y_q)=λ_q. La stationnarité donne exactement
margin(C_q)−λ_q β_q=(t_q−t_q²)δ_q/(6+10t_q³).

Supposons que merged(B_q)/q→merged(C), δ_q→δ et que C soit Feasible.
Lean en déduit, pour tout x centré, la limite de la valeur normalisée
multipliée par q³ :

    −(45/128)/16 · dot(δ,x) − quadratic(C,x)/32.

L’identité Q_(merged C)−Σ x²=−quadratic(C,x)/2 est prouvée par sommes
finies, sous la marge totale unitaire déduite de Feasible C.
En posant x=−(45/128)p, le polynôme est exactement
γ·objective(C,δ,p), γ=(45/128)²/32=2025/524288.
La carte d’amplitude fournit la minoration requise ; elle ne revendique
pas encore une formalisation de toutes les dérivées/hessiennes historiques.

## Cluster et faces singulières

La valeur de chaque test admissible est dominée par la véritable norme.
Pour tout cluster fini L de q³(ν(merged B_q)−λ_q), le théorème
central_sequence_cluster_energy_bound conclut energy(C,δ)≤L/γ dans EReal,
en prenant tous les potentiels centrés. Les cellules nulles, les supports
déconnectés et les couplages singuliers sont admis. Ni inverse ni rang,
ni positivité uniforme du couplage limite ne sont utilisés. Une énergie
infinie serait incompatible avec un tel cluster fini.

## Obligations délibérément ouvertes

Le théorème final demande explicitement la centralité, l’équilibre,
les convergences de cellules fusionnées/profils et la faisabilité de C.
Il ne suppose aucune limite de test ni domination, mais il ne constitue
pas encore l’extraction de ces objets depuis tous les minimiseurs.
La stabilité compilée fournit la structure éventuelle et la famille finie
des profils ; l’extraction compacte et la faisabilité limite restent à
raccorder. La majoration asymptotique à limite centrale positive, le
contrôle des amplitudes des maximiseurs, la récupération entière et la
limite sur toute la classe q≡7mod45 restent ouverts. Le raccord causal,
les conséquences et les autres affirmations historiques restent dans
l’objectif intégral. Aucun nouveau résultat de priorité historique,
commit, réseau, modification du manuscrit/PDF ou publication.
