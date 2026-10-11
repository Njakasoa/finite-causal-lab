# Revue indépendante JT55 / UW55

11 octobre2026 ; base `6377a8c`. **Avis analytique favorable** à
`proofs/universal_algebraic_witnesses.md`, sous IG/CP/PB et les prémisses
DG54, UD et CS déjà contre-relues. Aucune objection mathématique non
résolue identifiée. Il ne s'agit ni d'un test universel ni d'une formalisation.

## Corps joint

Le point limite y* et un ensemble actif récurrent S sont fixés AVANT
les combinaisons linéaires. Toutes les multiplications par c·Y, c∈Q^k,
agissent sur la même algèbre critique sur Q(epsilon), de dimension
N=2^a binom(k,a), a=|S|−1. N est indépendant de c.

Pour chaque c fixé, le polynôme caractéristique annule c·y_epsilon hors
finitement de paramètres. Ses exceptions propres enlèvent seulement
finitement de termes de la MÊME sous-suite. Éliminer les dénominateurs
et la puissance commune maximale d'epsilon donne un polynôme spécialisé
non nul qui annule c·y*. Aucun choix diagonal n'est requis.

Les formes coordonnées rendent d'abord K0=Q(y*) fini. Une combinaison
linéaire rationnelle primitive se choisit ensuite en séparant les
plongements. L'assertion universelle précédente s'applique à cette forme
choisie APRÈS la limite : [K0:Q]≤N≤32 pour k≤4. Cela valide JT55, sans
valuation ni branche semialgébrique, pour tout maximum coercif fini de
polynômes rationnels de degré au plus2. La convexité individuelle est
superflue. Ni les degrés individuels ni la convergence seule ne suffiraient.

Le théorème2.1 et sa preuve, §2 p2 des
[notes de Brian Conrad](https://math.stanford.edu/~conrad/210BPage/handouts/sepfield.pdf),
ont été lus directement : ils justifient la combinaison primitive par
séparation des plongements. Le comptage Nie–Ranestad conserve l'audit54.

## Potentiel et couplage

La paramétrisation affine rationnelle, la valeur rho égale à une des
valeurs quadratiques, puis h=P y*/rho et le facteur IG conservent K0.
P est le relèvement physique de DG54, avec les multiplicités de populations.

CS fournit déjà un primal optimal invariant B' sur I≤16orbites. Tout
primal optimal et tout dual optimal forment une selle : E≤f(B',h)≤E.
Ainsi L_(B')h=delta, même singulier et sans unicité. Le polytope marges
et moments CS.5 restreint à I est non vide, compact et défini sur K0.
Un sommet réel appartient à K0, car ses colonnes positives indépendantes
se résolvent par un système carré sur K0. Aucun coefficient de B' ni
multiplicateur dual n'est adjoint. Le relèvement uniforme conserve le corps.

Si E=0 et h=0 est optimal, la selle impose delta=0 : le maximum en p=0
de 2delta·p−pᵀL_Bp ne peut avoir un terme linéaire non nul. Un sommet
rationnel de marges suffit. Pour T=2,r=l=m/2 : k=1,h_arith=0,a(q)=mq,
donc IG§1 donne d*_L=d*_H=q et delta canonique=0. Le poids2/m sur LH/HL
a les marges1 et représente une seule orbite ; la non-connexité est sans effet.

## Polytope optimal et portée

h reste dual optimal sur le polytope étiqueté : moyenner B conserve
hᵀL_Bh. La selle donne la nécessité de L_Bh=delta. Réciproquement,
f(B,p)=delta·h−(p−h)ᵀL_B(p−h)≤E donne la suffisance, même singulier.
Donc Popt={B∈Pcal:L_Bh=delta} est exactement un polytope compact sur K0,
y compris les couplages non invariants. Ses sommets sont dans K0.

Les combinaisons convexes rationnelles de ces sommets sont denses.
Sur la face des zéros hors J, une approximation assez proche conserve
positives les coordonnées de J : même support exact. Cette densité est
sur K0, pas sur Q ; le profil delta est FIXÉ, sans union des autres profils CP.

Le corps est un sous-corps de R dans le plongement choisi, sans affirmation
qu'il soit totalement réel. La borne32 est existentielle ; tous les points
optimaux ne sont pas annoncés algébriques. L'horizon fini est fixé avant
q→infini. Seize orbites ne borne ni cellules, ni états persistants, ni
calendriers entiers. Aucun optimum à q fini, solveur exécuté, atteinte de32,
formalisation compilée ou priorité historique n'est affirmé.
