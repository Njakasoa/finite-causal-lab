# Revue de construction — vraie limite des minima D6

Revue locale de l’auteur, sans revue indépendante revendiquée. Les modules
nouveaux ont compilé individuellement sans avertissement avant le gel du
rejeu intégral. Le résultat de celui-ci fait seul autorité pour le jalon final.

## Énoncé et objets effectivement raccordés

`Tensor.norm` maximise sur trois vecteurs indépendants non négatifs, chacun
avec somme des cubes égale à1. `integerMinimum q` est le minimum sur toutes
les4096cellules naturelles de somme16q+10. `relaxedMinimum q` conserve les
marges à un indice entières et permet des cellules réelles non négatives.
Il ne s’agit ni d’un infimum d’énergie renommé ni de minima sur un support
présélectionné.

Pour θ dans l’intervalle isolant et thetaPoly(θ)=0, les nouveaux théorèmes
`d6_integer_minimum_gap_global_convergence`, `integer_minimum_gap_sequence_limit`
et `d6_integer_minimum_gap_limit` établissent la convergence effective de
q³(M_q−λ_q) vers γ·pencilEnergy(θ), γ=2025/524288, sur tous les grands q
avec q%45=7. Le premier quantifie explicitement tout ε>0 et tous les q
au-delà d’un seuil commun. Le second couvre toute suite naturelle divergente
finalement dans la classe. Le troisième utilise le filtre atTop restreint
à cette classe. Le théorème d’existence `d6_actual_minimum_degree_six_limit`
relie cette même limite à son polynôme minimal de degré exactement six.
L’existence de θ et la preuve du degré viennent des certificats précédents.

L’énoncé final n’a pas d’hypothèse de symétrie, support, profil, couplage,
positivité des cellules, minimiseur convergent, cluster ou reste de Taylor.
La classe arithmétique, l’intervalle isolant et l’équation du paramètre
restent explicites. Aucune autre instance ni congruence n’est revendiquée.

## Approximation rationnelle positive

`RationalCouplingData` construit des versions rationnelles explicites de
τ, des quatorze masses et des normalisateurs. Les identités de cast sont
prouvées pour tous les paramètres rationnels, y compris un éventuel
paramètre à dénominateur nul selon la convention de corps de Lean. La
faisabilité n’est appliquée qu’à l’intervalle où les dénominateurs sont
prouvés strictement positifs. Les cellules uniformes et leurs mélanges
rationnels restent rationnels.

`RationalPositiveApproximation` prouve la continuité locale de l’énergie
par sa formule numPoly/denPoly et la positivité du dénominateur. Deux
applications du théorème de densité de ℚ donnent des paramètres rationnels
dans l’intervalle et des coefficients rationnels a∈(0,1) tendant vers zéro.
La borne compilée de régularisation fournit R=pencilEnergy(t)/(1−a).
Ainsi pour tout ε>0 un couplage rationnel faisable, strictement positif sur
toutes les cellules permises, vérifie EnergyBound C charge R et R<E_θ+ε.
On ne suppose pas une densité du polytope optimal, ni une approximation
rationnelle d’un inverse singulier.

## Cellules entières et profil exact

`RationalCouplingIncrement` prend le produit de tous les dénominateurs des
8192cellules de couche. Ce produit m est strictement positif. La divisibilité
par45m et la non-négativité fournissent H à cellules naturelles avec
cast(H)=45m·C. Support et marges sont déduits de la faisabilité de C.
Aucune borne artificielle sur m ni calcul effectif de cet entier n’est requis
par ce théorème d’existence.

`ExactProfileRecovery` définit, pour tous k naturels,

    q_k = 97+45k,
    Z_k = naturalLayers(canonicalPlan(k%m)) + (k/m)H.

Le reste et le quotient sont explicitement naturels avant le cast vers ℝ.
Une première tentative les avait interprétés comme opérations réelles ;
Lean l’a rejetée. Les sources et journaux de ces erreurs sont conservés.
L’identité k=(k%m)+m(k/m) prouve les marges de Z_k : première couche
relaxedDegree(q_k)+charge et total q_k+highIndicator. La fusion des deux
couches est un véritable tenseur naturel de masse16q_k+10. Elle appartient
à integerDomain q_k, et son vrai norm majore le vrai integerMinimum q_k.
Le cas k/m=0 et le premier indice sont inclus.

## Toute la suite, puis toute la classe

Pour une cellule fixée,

    B_k/q_k = C + (seed(k%m)−q_(k%m)C)/q_k.

Le numérateur parcourt un ensemble fini car m>0. Son maximum absolu est
borné par la somme sur Fin m ; sa division par q_k→∞ tend vers zéro.
`finite_residue_div_limit` et `recovery_scaled_cell_limit` traitent directement
toute la suite. Cela remplace le plan initial d’un raccord séparé sur chaque
résidu suivi d’une union finie, avec exactement les mêmes quantificateurs
finaux. Le profil converge parce qu’il est exactement constant dès le début.

La positivité sur toutes les cellules permises implique celle des cellules
centrales fusionnées. Le théorème positif du jalon016 s’applique alors et
fournit la borne γR+ε pour les normes de récupération et donc pour M_q.
Choisir l’approximation à ε/(2γ), puis la marge supérieure à ε/2, donne la
majoration à γE_θ+ε. L’identité q=97+45((q−97)/45), pour q≥97 et q%45=7,
transporte le seuil à toute la classe. La minoration globale du jalon015
ferme l’encadrement. Aucun passage d’une seule sous-suite à toute la suite
n’est supposé dans cet argument.

## Contrôles et limites du jalon

Les sept modules de preuve ajoutent42théorèmes ; un huitième module affiche
leurs types et leurs axiomes. Le nouveau rejeu reprend l’ordre des180modules
anciens depuis le rapport016 contrôlé par empreinte, et le même exécuteur
borné. Il n’importe plus récursivement tous les anciens scripts, sans
modifier leurs sources gelées ni retirer leurs compilations ou générateurs.
Chaque module est recompilé ; sources, objets et journaux sont contrôlés
entre les deux lots, et les anciens fichiers sont contrôlés par empreinte.

Un premier processus a été arrêté explicitement avant la création d’un
dossier de validation, après l’échec de syntaxe du script documentaire.
`integer_minimum_limit_replay_interruption.json` conserve la commande,
les erreurs et le code143. Aucun PASS ne lui est attribué. Les tentatives
Lean échouées, un avertissement de tactique ensuite supprimé et leurs
sources/logs/empreintes restent archivés.

La hessienne explicite dans les coordonnées cubiques n’est pas déduite par
ce jalon : le raccord utilise des polynômes exacts en amplitudes. La réduction
causale et les pertes de succès du manuscrit, les conséquences sur les corps
et incréments fixes, Presburger et les autres affirmations historiques restent
à formaliser. La proposition IG générale du manuscrit sur les autres classes
modulo2700 n’est pas revendiquée par le théorème D6 de ce jalon. La priorité
historique reste non établie. Manuscrit/PDF et sources historiques préservés ;
aucun réseau, commit ou publication. L’objectif intégral reste actif.
