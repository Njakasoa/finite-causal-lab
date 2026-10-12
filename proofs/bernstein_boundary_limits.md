# Limites des certificats Bernstein en présence de zéros au bord

Statut75 : audit d’un résultat classique public, calcul rationnel direct et
preuves élémentaires ci-dessous ; contrelecture Claude publique terminée
et audit sélectionné favorable.
Aucune nouveauté, formalisation compilée ou exclusion de carte du labo.
Ce résultat règle un choix de méthode, sans modifier le contrat IG/CP/PB.

La source primaire lue est Christoffer Sloth, *Nonnegative Polynomial with
no Certificate of Nonnegativity in the Simplicial Bernstein Basis*,
arXiv:1710.05735v1 (2017), théorème1, section3 et appendiceA :
https://arxiv.org/html/1710.05735. Le texte établit une obstruction à la
subdivision ; l’extension explicite à tous les degrés ci-dessous est
une déduction locale, sans revendication de priorité.

## Un échec qui ne disparaît pas en augmentant le degré

Sur le triangle x≥0, y≥0, x+y≤1, considérer le polynôme public

    P=21x⁴+24x³y−36x³+18x²y²−24x²y+18x²+12xy³−12xy²+30y⁴.

Écrire v=(x,x²,xy,y²). Le contrôle exact retrouve P=vᵀMv et

    M = [18 −18 −12 −6; −18 21 12 0; −12 12 18 6; −6 0 6 30],
    M = L diag(18,3,10,78/5) Lᵀ,
    L = [1 0 0 0; −1 1 0 0; −2/3 0 1 0; −1/3 −2 1/5 1].

Ainsi P>0 sauf en (0,0), où P=0. Considérer un recouvrement fini du triangle par triangles fermés non
dégénérés contenus dans celui-ci. Une cellule contient une infinité de
points(0,1/m) ; par fermeture et convexité elle contient l’origine et un
segment vertical non trivial. L’origine est un point extrême du domaine,
donc un sommet de cette cellule. La droite d’appui x=0 y coupe une arête
[0,(0,h)],h>0. Le troisième sommet(u,v) a u>0 par non-dégénérescence.
Cet argument, proposé par Claude et relu ici, ne requiert ni conformité
ni absence de chevauchements. Dans ses coordonnées barycentriques s,t,

    x=u s, y=v s+h t.

Pour le coefficient Bernstein d’indice (n−3,1,2), n≥4, seuls les monômes
s^i t^j avec i≤1,j≤2 peuvent contribuer. L’expansion exacte de P en
(u,v,h,s,t) montre qu’il n’en reste qu’un : −12u h² s t². La formule de
conversion puissance/Bernstein donne donc

    b_(n−3,1,2) = −24u h² / [n(n−1)(n−2)] < 0.

Cette obstruction vaut pour tout degré entier n≥4 et toute cellule
frontière ainsi décrite. Les degrés peuvent varier entre cellules.
Aucun recouvrement fini triangulaire ainsi défini ne certifie donc P par coefficients
Bernstein tous non négatifs, même avec élévation arbitraire du degré.
La positivité sur l’intérieur relatif n’est pas une garantie de terminaison.
Les148 régressions rationnelles du checker illustrent l’identité ; la
preuve universelle repose sur le calcul symbolique des monômes admissibles.

## Condition suffisante avec des facteurs de faces

Soit Δ un simplexe rationnel, λ ses coordonnées barycentriques, et z∈[0,1]^k.
Supposer une factorisation exacte

    R(λ,z)=λ^γ Π_j z_j^a_j(1−z_j)^b_j Q(λ,z),

avec exposants entiers non négatifs et Q strictement positif sur le produit
FERMÉ Δ×[0,1]^k. Une élévation finie des degrés donne à Q des coefficients
Bernstein tous strictement positifs. Pour justifier aussi la version tensorielle,
développer Q en un nombre fini de monômes des coordonnées libres de Δ et z.
À l’indice (β,j) de degrés N,M, le coefficient d’un monôme λ^α z^ν est

    (β)_α/(N)_{|α|} · Π_t (j_t)_{ν_t}/(M_t)_{ν_t},

avec factorielles descendantes. Pour chaque monôme, ce quotient converge
uniformément vers (β/N)^α Π_t(j_t/M_t)^ν_t quand tous les degrés tendent
vers l’infini. Les exposants sont fixes ; développer les factorielles en
puissances donne directement une erreur uniforme tendant vers0. La somme
finie conserve cette convergence uniforme. La continuité et la compacité
donnent min Q=ε>0 ; les coefficients sont alors >ε/2 à degrés assez grands.
Aucune borne numérique universelle de degré n’est supposée.

Les facteurs se réintroduisent avec des multiplicateurs positifs explicites :
si q_β est un coefficient simplexe de degré d, le coefficient déplacé est

    r_(β+γ)=q_β · binom(d;β)/binom(d+|γ|;β+γ).

Pour un intervalle, avec degré e et indice i,

    r_(i+a)=q_i · binom(e,i)/binom(e+a+b,i+a).

Les autres indices ont coefficient0. Les deux formules se multiplient
pour le produit tensoriel. Elles résultent de la multiplication des
monômes des fonctions de base. Un checker rationnel peut vérifier la
factorisation puis essayer des degrés croissants pour Q ; cette recherche
termine sous l’hypothèse stricte sur le fermé. Elle ne bénéficie d’aucune
garantie si cette hypothèse n’est pas prouvée. Le contre-exemple précédent
interdit de la remplacer par la seule positivité intérieure de R.

## Critère exact de stricte positivité à coefficients non négatifs

Supposer déjà tous les coefficients r_(β,j)≥0. Pour une face de Δ ayant
pour ensemble de sommets I et un point de son intérieur relatif, une base
simplexe est positive exactement lorsque support(β)⊆I. Sur le cube OUVERT,
chaque base angulaire est positive. Ainsi R>0 sur l’intérieur relatif de
cette face fois le cube ouvert si et seulement s’il existe un coefficient
r_(β,j)>0 avec support(β)⊆I. Sinon R y est identiquement nul.

Ce critère inclut sommets, arêtes et toutes les faces de dimension inférieure.
Il justifie les tests de faces physiques utilisés par les certificats du labo,
sans affirmer que toute fonction positive y possède un tel certificat.
Pour le facteur précédent, la stricte positivité de Q implique que l’ensemble
des zéros de R sur le fermé est exactement l’union des faces prescrites par
les facteurs ; sur le cube ouvert, seules les faces λ_i=0 avec γ_i>0 restent.

Le prochain choix de recherche doit donc distinguer : certificat trouvé et
vérifié ; garantie de terminaison sous hypothèses prouvées ; recherche bornée
infructueuse. La troisième situation ne tranche pas le signe d’un polynôme.

Claude Opus5.5High a terminé l’appel public unique en482,392s. Les preuves
sélectionnées ont été relues avec les calculs exacts ; voir
experiments/round75_claude/audit.md. Aucun autre lemme optionnel de la réponse
n’est utilisé, et aucune source non consultée n’est considérée vérifiée.
