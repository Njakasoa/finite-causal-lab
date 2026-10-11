# Audit primaire37 — rationalité des plans et transport quadratique

Consultation11octobre2026. Audit ciblé autour de la fermeture rare/rare,
avec textes complets ; il ne constitue pas une recherche exhaustive.

## Rationalité sous structure de graphe

Röttger, Kahle, Schwabe, *Optimal designs for discrete choice models via
graph Laplacians*, [arXiv2208.08926v3](https://arxiv.org/pdf/2208.08926v3).
L'[historique](https://arxiv.org/abs/2208.08926) distingue v1 du18août2022,
v2 du18juin2025 et v3 du17juillet2025, annoncée comme version finale en revue.
Lecture ciblée : §4, théorème11, p9 duPDF ; preuve en annexeD, p18.
Le théorème obtient des poids rationnels en les paramètres pour un plan
D-optimal de comparaisons par paires dont le graphe support est décomposable.
Sa preuve utilise une complétion matricielle par cliques et séparateurs.

Différence : notre critère est δᵀL†δ avec contraintes de marges et de couches,
et non logdet. La fermeture RF ne suppose pas que le graphe optimal soit
chordal ; elle construit une face sans cooccurrence et satisfait l’équation
restante. Ce théorème11 ne donne donc pas directement RF. La rationalité de
plans structurés n’est cependant pas une idée nouvelle. L’accès PMC a rencontré
un contrôle navigateur ; aucune lecture complète n’en est revendiquée. Le
PDF arXiv, accessible, est la source examinée.

## Dépendance négative et sommes quadratiques

Koike, Lin, Wang, *Joint mixability and notions of negative dependence*,
[PDF auteur daté du1janvier2024](https://www.math.uwaterloo.ca/~wang/papers/2024Koike-Lin-Wang-MOR.pdf).
[Publication éditeur](https://pubsonline.informs.org/doi/abs/10.1287/moor.2022.0121) :
en ligne29janvier2024, Mathematics of Operations Research49(4), novembre2024,
2786–2802. Lecture ciblée : définitions1–2, exemple2, théorème3, §4.2–4.3,
théorèmes4–5 et preuve du théorème4, ppPDF4–8,11–14,27.
Les résultats concernent les sommes constantes, leurs liens avec la dépendance
négative et des coûts quadratiques soumis à une incertitude sur les composantes.
Le théorème4 suppose des marginales identiques et une famille symétrique
d’incertitudes. Le texte distingue explicitement le cas hétérogène.

Différence : les proportions IG diffèrent selon types et couches ; le potentiel
est lui-même optimisé. Le support sans cooccurrence est un outil connu de
couplage, tandis que RF doit encore établir sa compatibilité avec Lp=δ.
Aucune nouvelle propriété générale de mixabilité n’est revendiquée.

## Portée de la comparaison

| Résultat interne | Source proche | Statut de couverture |
|---|---|---|
| Rationalité RF | Röttger–Kahle–Schwabe, th11 | Critère et hypothèses différents ; pas une déduction directe établie. |
| Couplages sans cooccurrence | Koike–Lin–Wang, exemple2 et §4 | Outils de dépendance connus ; pas la stationnarité énergétique IG. |
| Dualité de l’énergie inverse | Sagnol, th4.3 déjà audité aux tours27–29 | Outil utilisable, aucune nouvelle dualité annoncée. |

La différence d’énoncé est précise, mais la nouveauté spécifique et la portée
majeure externe restent non établies. Les certificats exacts ne remplacent
ni cet audit de priorité ni une formalisation compilée.
