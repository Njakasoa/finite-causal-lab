# Revue28 — profil canonique global et dimension uniforme

Base19f1ee0. Délégation : un lot Sol6.1Max et une revue ClaudeOpus5.5High,
plafond1800s, deux seuls documents autorisés. Modèle Claude servi confirmé,
fin normale470,236s. Aucune relance ni publication.

## Résultat central

PB prouve que le profil de norme N0 dont les comptes hauts sont floor(rfH)
ou ceil(rfH), avec le bon total TrfH, atteint toujours le minimum global IG.
La preuve élimine la recherche discrète résiduelle, à tous m,T,r et toutes
classes CP. Elle ne dit pas que tous les profils minimaux sont optimaux.

MB (Claude, vérifié root/Sol) étend exactement l'énergie à des populations
rationnelles et donne convexité, homogénéité et invariance par permutations.
PB (root, revue Sol) équilibre les sommes entières hautes par mélange de
populations, dilate pour rendre ces populations entières, applique BR puis
revient par quotient. La divisibilité des populations finales vient de
l'intégralité des sommes hautes équilibrées, pas de l'hypothèse rfH entier.
CP, les couches persistantes u0/1 et les catégories vides sont conservés.

RP (root, revue Sol), argument indépendant par copies cycliques, donne déjà
la rationalité globale si rfH est entier, via EP. Sans cette hypothèse,
il fournit une borne rationnelle de relaxation et les valeurs des dilations
commensurables, sans affirmer la rationalité générale du problème original.

UD (root, revue Sol) ne garde que deux groupes de modes et quatre catégories
par groupe. Cinq comptes libres énumèrent O(T^5)orbites ; la dualité LP élimine
les masses et laisse au plus24variables réelles et des contraintes de degré2.
Basu–Pollack–Roy implique un degré algébrique borné par une constante absolue
et une complexité exacte théorique polynomiale en la valeur de T et les bits
des autres paramètres. Les dimensions, marges et sens de la dualité ont été
contre-vérifiés ; aucun moteur QE n'a été exécuté. Audit literature/round28.md.

AM (Sol, revue root) donne une pénalité stricte de déséquilibre des comptes
sur la grille minimale. Avec GN, les classes m15T3r6q4 et m33T3r12q29 ont une
unique orbite de profil global optimal, respectivement E288/107 et
E1567500/247501. Aucune unicité de couplage n'en suit. L'extension du dual AM
aux comptes entiers arbitraires échoue : contre-exemple exact conservé.

## Vérification exacte et limites

Trois nouveaux témoins globaux intérieurs, aux horizons4,5,6, sont contrôlés
par le vérificateur EP antérieur et de nouvelles graines CP : E8/3,275/184,21/11.
Leurs constantes valent16/2025,1546875/398688256,4725/1362944.
La somme directe cyclique conserve exactement l'énergie ; trois transferts
BR conduisent à la norme minimale. Un autre témoin, rfH=2/3 non entier,
mélange deux modes, dilate par2, applique deux transferts BR et revient à m5,
énergie du couplage final1289/1131≤69/29. Aucun optimum de ce couplage final
n'est revendiqué. Les calculs reconstruisent les Laplaciens rationnels.

Trois contrôles indépendants comparent94orbites à tous les mots de catégories,
avec marges et formes quadratiques. Ils ne prouvent pas la formule universelle.
Le lot Sol vérifie10profils,383inégalités duales et96cellules primales.
Seize mutations root et dix Sol sont rejetées. Les certificats, commandes,
échecs et empreintes sont archivés et régénérés ; voir les journaux de validation.

Un calcul manuel Claude utilise une formulation trop générale d'une propriété
propre de bloc ; cette phrase n'est pas prémisse de MB/PB/UD. La correction
et les attributions sont explicites dans round28_claude/assessment.md.

Percée structurelle interne : oui, l'ancienne question globale N0 est résolue
analytiquement et la dimension devient uniforme en T. Priorité historique et
importance majeure externe : non établies. Formalisation compilée : absente.
Rationalité générale du profil canonique non commensurable et optima à q fini :
toujours ouverts. L'objectif de recherche reste actif.

Correction rédactionnelle avant gel : les pentes u=1 ne forcent pas des
charges nulles, comme le montre h=0. RP/PB invoquent maintenant directement
l'intervalle entier [0,q+sigma], préservé à toutes les étapes. Aucune borne
persistante CP n'est omise et aucun nouveau théorème n'est requis.
