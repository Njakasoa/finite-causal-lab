# Produit des tables et terminal conjoint — Sol

Base disponible : signal `BASELINE_READY` du root reçu avant toute écriture Lean.
Fichiers réservés : `GeneralCausalTableProduct.lean`, `GeneralCausalRobustTerminal.lean`.

Le produit indépendant est construit comme une vraie `Distribution` sur toutes
les fonctions de l’ensemble fini des nœuds vers les actions, puis transporté
par currification vers le type préexistant `DeterministicPolicy T A O`.
La normalisation est la distributivité finie. Le cylindre injectif donne
directement la masse de compatibilité, sans division par une probabilité.
La distinction des nœuds visités repose sur leurs temps.

Le raccord aux vraies lois attend l’API `GeneralCausalTableRealization` et sa
factorisation de la vraie récursion. L’extension mesurable est à la charge du
root. Le terminal conjoint conservera la vraie union de tous budgets k≤m,
les noyaux rationnels exactement normalisés et le supremum sur toutes les
préparations et stratégies privées. Aucune atteinte rationnelle n’est visée.

Les arguments Claude restent analytiques et leurs mentions historiques ne
constituent pas un audit primaire. Tous les essais Lean seront archivés par le
lanceur local sous verrou partagé. Aucun fichier acquis, registre, état,
manuscrit, goal ou dépôt distant n’est modifié.
