# Revue finale de portée et d’attribution

Date : 2026-10-10. Relecture bornée de `proofs/semantics.md`, `proofs/adaptivity.md` et `proofs/memory_minimax.md`, avec confrontation des passages pertinents des textes primaires Aaronson et Ganardi. Revue interne de la même session ; aucune validation externe ou formelle, aucune nouveauté revendiquée.

## Correction intégrée

Dans `semantics.md`, « Conditions locales utilisables », **0≤epsilon_t≤1 et 0≤eta≤1** et la troncature des budgets à 1 ont été ajoutés après signalement. La formule `1−(1−eta)prod_t(1−epsilon_t)` exige ce domaine. Sans lui, deux budgets epsilon_t=3 satisferaient trivialement les hypothèses de TV mais donneraient une borne négative. Le raisonnement de couplage est correct avec cette précision. Les deux références directes demandées plus bas ont également été ajoutées à la preuve minimax.

## Normalisation et couverture bibliographique

**Benjamin Aaronson, Rosario Lo Franco, Giuseppe Compagno et Gerardo Adesso (2013)**, *Hierarchy and dynamics of trace distance correlations*, [arXiv:1307.3953v2](https://arxiv.org/pdf/1307.3953v2). Les Eq.(6) et (13) utilisent la demi-norme trace ; Eq.(19), §3.1, donne `sqrt(1+Rmax)−1`. Pour la loi diagonale uniforme sur 00 et 11, Rmax=1, et cette distance est exactement la TV du laboratoire : **sqrt(2)−1**, sans correction de facteur 2. L’argument n’utilise pas l’ansatz seulement testé numériquement du §3.2. Le cas T=2 est correctement présenté comme couvert.

**Ray Ganardi (2022)**, *Correlations in mediated dynamics*, [Th.3.3, pp.23–24](https://group.paterek.info/assets/phd_ganardi.pdf). Précision à conserver dans toute citation : le théorème concerne `sigma=sum_i p_i |ii><ii|`, avec p_i décroissants, et non toute loi diagonale p_ij. Q_PROD y utilise la distance après transposition partielle, définie avec facteur 1/2 (Déf.3.1/Eq.3.10). Pour les lois diagonales, cette transposition est triviale ; sur l’ensemble des états produits, elle est une bijection. Le minimum pertinent coïncide donc avec la TV au produit classique le plus proche. L’exemple juste avant le théorème écrit explicitement sqrt(2)−1. Sa généralité porte sur les probabilités et dimensions **bipartites** ; elle ne couvre pas directement le produit de T≥3 facteurs indépendants.

## Quantificateurs et portée des preuves

La famille minimax fixe **un Q avant toutes les politiques**. La borne inférieure par action constante couvre tout Q à un état ; la construction supérieure est commune à toutes les politiques. La réduction produit, la symétrie, la contrainte de préfixe uniforme et la non-atteinte rationnelle sont cohérentes. Le prolongement en T conserve honnêtement le statut « audit incomplet, nouveauté non établie ».

La conversion adaptative compte la mémoire de sélection des actions, en laissant l’enregistreur final hors budget ; cette restriction est explicite. L’absence d’observation avant la première action explique T−1. Le raisonnement de comptage et les témoins de saturation sont cohérents. Les antécédents Vaudenay/Maurer étayent le cadre de distinction ; aucune priorité n’est attribuée à la variante avec budget m.

Les règles de contexte utilisent un adaptateur commun, indépendant, sans accès à l’état caché ; les préparations et budgets sont conservés explicitement. Aucun excès de revendication scientifique identifié dans ces passages. Pour faciliter une lecture autonome, ajouter dans la preuve minimax les deux références directes ci-dessus serait utile ; les renvois actuels passent par l’audit du laboratoire.
