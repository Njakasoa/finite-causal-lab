# Audit primaire39 — certificats de Bernstein et limites

Consultation11octobre2026. Audit ciblé de la méthode de certificat ;
aucune priorité spécifique pour TP39 n'en est déduite.

## Changement de base et signe

Jihad Titi et Jürgen Garloff, *Matrix methods for the simplicial Bernstein
representation and for the evaluation of multivariate polynomials*,
Applied Mathematics and Computation315(2017),246–258,
[PDF auteur](https://www-home.htwg-konstanz.de/~garloff/AMC17.pdf),
DOI10.1016/j.amc.2017.07.026. Texte complet accessible ; lecture ciblée
§3–4, pp248–250, équations7–12,17–21. Les auteurs donnent la formule
de conversion, l'encadrement par les coefficients et des transformations
matricielles de Pascal. Cela couvre les outils de base employés ici ;
aucun nouveau principe général de positivité ni de conversion n'est annoncé.
TP39 apporte un polynôme de stationnarité particulier, ses domaines
nécessaires et un choix de multiplicateurs, dont le raccord au problème
IG doit être prouvé séparément. Notre implémentation entière n'utilise
pas de FFT.

## Un échec de certificat n'est pas une réfutation du signe

Christoffer Sloth, *Nonnegative Polynomial with no Certificate of
Nonnegativity in the Simplicial Bernstein Basis*,
[arXiv1710.05735v1](https://arxiv.org/pdf/1710.05735v1),
[historique](https://arxiv.org/abs/1710.05735) :12octobre2017, seule version
affichée. Lecture ciblée §2–3 et annexeA, pp2–5,7–8. L'exemple conserve
un coefficient négatif sur un simplex de chaque triangulation malgré
la nonnégativité du polynôme avec un zéro isolé. Ce résultat sur la
subdivision ne justifie pas une affirmation générale sur toutes les
méthodes de preuve. Il interdit surtout de traiter l'échec de nos cartes
de ligne comme une réfutation du signe recherché. Les certificats réussis
de TP39 sont vérifiés directement, sans hypothèse de complétude de la
méthode sur les bords p=q=0.

## Accès non vérifié et périmètre

Le document HAL00589945 de Richard Leroy a rencontré un contrôle d'accès
automatique ; son texte complet n'a pas été lu depuis HAL. Les extraits
indexés et les citations par Sloth ne remplacent pas cet accès. Aucun
énoncé de ce document n'est utilisé comme prémisse nouvelle.

| Objet interne | Texte primaire examiné | Comparaison |
|---|---|---|
| Conversion et bornes de Bernstein | Titi–Garloff, §3–4 | Outils connus, directement pertinents. |
| Échecs de certificat sur des frontières | Sloth, §3 | Une nonnégativité peut échapper à la subdivision ; pas de conclusion sur nos polynômes particuliers. |
| Obstruction des24 phases IG | TP39 et audits antérieurs du transport | Aucun théorème des deux textes ne fournit ce raccord énergétique ; cela n'établit pas sa nouveauté. |

Les audits de dépendance négative, transport et plans optimaux des
tours35 et37 restent pertinents. Priorité historique, portée majeure
externe et formalisation compilée restent non établies.
