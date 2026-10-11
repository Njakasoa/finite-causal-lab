# Revue séparée de Claude46

Réponse relue : `experiments/round46_claude/response.md`, appel unique
terminé en 646,613 s selon root. Cette revue ne sert pas de prémisse à MS46.
Aucun test T1 à T4 proposé par Claude n'est exécuté ici.

## T0 — contrôle exact PASS

`audit_claude.py` reconstruit le modèle40 corrigé sur les quatre domaines
p10/A<B, deux triangles et s±1. Les 328 identités passent en 9,135 s :
200 entrées des deux matrices libres,72 entrées des restrictions Q1/Q2,
24 composantes des vecteurs linéaires et 32 identités de masses donnant P.
Les coefficients sont tous des `Fraction`, avec contrôle explicite de
leur type. Q1 et Q2 sont correctes également pour les cubes du triangle
haut ; leur transcription ne demande aucune correction.

Le premier passage de l'audit contenait trois divisions Python produisant
des flottants. Son résultat n'est pas accepté comme vérification exacte ;
source et sortie sont conservées dans `failures/`. Le passage définitif
emploie `Fraction` et le contrôle de types, avec le rapport
`claude_t0_audit.json`.

## Identité et polygone des masses

Le modèle donne exactement

    vᵀM(θ,η)v=vᵀM0v−2t1θh(v)+2t1(θ+η)x(w−x),
    h(v)=xy−x²+zu.

Avec v0=3μ1−3 et m11=v0−θ−η, les huit masses sont

    2−2ρ−2αS+θ, 2ρ−θ, 2αS−θ, θ,
    1−ρS−v0+θ+m11, v0−θ−m11, ρS−m11, m11.

Leur non-négativité équivaut au polygone P de Claude. Le changement de
coordonnées est affine et inversible. Dans ces coordonnées, M0 est
remplacée par M(θ=0,m11=0) ; les deux références donnent la même énergie
sur Z={h=0,x(w−x)=0}.

## Dualité et portée PSD/PD

Le théorème de dualité de la section 2 est correct sous ses hypothèses : stationnarité complète
M(pc)vc=b, vc∈Z et M(pc)PSD. La concavité quadratique sur tout R⁵ donne
φ(pc)=b·vc ; l'indifférence sur Z donne φ(p)≥Γ pour tout p, et donc
Γ=φ(pc)=min φ. La PSD provient d'un vrai couplage lorsqu'elle est
établie ; elle ne découle pas du seul second ordre sur Z. La PD n'est
pas nécessaire à cette égalité de valeurs.

Pour x≠0, Z est paramétré par Pλ(X,U) avec X≠0. La formulation exacte est

    Z=(union sur λ réel de range Pλ) union S1 union S2,
    S1={x=0,z=0}, S2={x=0,u=0}.

Le candidat doit donc maximiser globalement le supremum quadratique
ψ(λ), et dominer aussi les deux valeurs sur S1,S2. Sur une restriction
K positive définie, ψ=N/D ; pour D=0, employer le supremum quadratique,
avec compatibilité d∈range K. Un rapport N/D indéfini n'est pas un test.
Sous une vraie stationnarité PSD, cette compatibilité est automatique
pour chaque restriction. Hors de cette hypothèse, d hors de range K
produit un supremum infini et exclut le candidat.

L'hypothèse H_PD d'un M(p0) strictement positif définit bien K(λ)>0 et
D(λ)>0 pour tout λ réel, par indépendance des deux colonnes de Pλ.
Elle reste conditionnelle : ni la faisabilité de P ni MD44 ne démontrent
la PD de M. La borne à l'infini par le bloc y,z exige également la PD
de ce bloc. Au candidat physique, MD44 suffit pour D>0 ; un maximum
implique C=0 et C′≤0. Aucun transfert de l'unicité LP42 n'est permis.
La limite de trois maxima vaut seulement pour des maxima isolés de la
fonction rationnelle non constante, sur les régions où celle-ci est
bien définie ; le cas C identiquement nul reste distinct.

La PD à un candidat rend son potentiel unique : tout autre candidat
PSD a le même potentiel par l'identité d'indifférence. L'ensemble des
multiplicateurs est convexe ; sans hypothèse sur les normales, sa
réduction à un point ou segment n'est pas automatique. Dans notre
branche x>0, les deux normales sont indépendantes, et les rangées y,w
fixent θ,η de façon unique une fois le potentiel fixé.

## Bornes, coupes strictes et limites

La majoration stricte B♯ est correcte sous X≤1/2,0<λ<ν<1 et les
populations positives : les coefficients des modes z,u sont positifs,
et le terme by·y est majoré par 0 pour s+ et par 1/3 pour s−. Les tests
N1/N2 sont donc nécessaires, avec les suprema singuliers traités comme
ci-dessus. Pour les polynômes normalisés des scripts, ajouter les
facteurs : ψphys=(l+r) Nhat/Dhat et X=3(p+q)NXhat/Dhat.

Sur Ω={M>0}, le gradient annoncé est correct. La convexité donne une
monotonie non décroissante, pas strictement croissante sans condition.
La dérivée seconde dans une direction Ms vaut
2(Ms v)ᵀM⁻¹(Ms v), strictement positive seulement si Ms v≠0.

Une coupe g(p)·(pc−p)<0 est nécessaire si g(p)≠0 : alors φ(p)>Γ.
Un point avec g=0 ne doit pas fournir une fausse coupe 0<0. Les points
hors de P sont admissibles uniquement si M(p)>0 est établi. Pour
certifier l'incompatibilité de coupes strictes, contrôler le slack commun
par un programme rationnel, ou donner une combinaison non négative
contenant un poids strictement positif sur une coupe. La simple
incompatibilité des versions fermées peut suffire ; leur faisabilité
sur une frontière ne règle pas les versions strictes.

L'alternative au minimum sur P est correcte sous P non vide compact et
M>0 partout sur P : gradient nul donne un unique potentiel candidat
sur Z ; gradient non nul au minimum de bord exclut tout candidat PSD
contenu dans P. Cela ne garantit pas les inégalités physiques du
potentiel. Les assertions d'obstruction structurelle U/W et les essais
T1 à T4 restent des pistes ; aucune exclusion générale des trois
branches restantes n'en découle dans la réponse de Claude.
