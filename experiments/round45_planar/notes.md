# Tour45 — coordonnées planaires du support médian

Base `c96eab73ff2228b2815ed7796f5f43ada8a46a0a`, propre au départ.
Propriété de ce dossier et de `proofs/middle_planar_obstruction.md` si une
preuve d'obstruction est obtenue. Les lots jusqu'à44 restent figés.
Python standard et `Fraction`, un seul calcul actif, alarme au plus520s.

Contrat : T3, k1, c=2l−r>0, h=2r−l>0, huit populations entières
strictement positives, motif dur1000/P10, x=w=X>max(z,u)>0 et
0<λ=z/X<ν=u/X<1. Le support doux est contenu dans p10/A<B, triangle
bas ou haut. Les quatre domaines nécessaires sont ceux du catalogue39.
Les préparations, l'ordre action avant observation et toutes les mémoires
restent ceux de RESEARCH_QUESTION.md. Aucune nouvelle convention externe.

Nouvelle représentation : ξ=(y,X,z,u), ξ=X(1−λν,1,λ,ν). On construit
Ψ0 par restriction x=w de la matrice à θ=η=0, sans inverser Ψ et sans
éliminer par le polynôme critique. Les rangées y et z donnent directement
β=bz−ν by>0, Θ=bz ψy−by ψz, θ=Θ/(t1 β). Les six bornes de θ deviennent
des formes bilinéaires en λ,ν. On commence par leurs deux bornes
supérieures θ≤2αS et θ≤2ρ ; η et les autres rangées restent disponibles.

Les échecs des correcteurs de masses projetées44 ne sont pas relancés.
Un signe mixte en Bernstein reste un échec de représentation, et non un
contre-exemple physique. Aucun balayage entier, contact ou sous-agent.

Root contrôle le contrat et les normalisations ; Claude reçoit une
mission analytique distincte. L'originalité et la rationalité générale
restent non établies.

## Résultat et contrôles

MP45.2 exclut le support p10/A<B du triangle haut avec s=−1, ainsi
que ses sous-supports, par θ>2αS. Le complément explicite donne
1110/p01, triangle bas, s=+1. Quatre cas signés supplémentaires sont
exclus ; 36 restent ouverts. La collision n'est couverte qu'avec les
colonnes supplémentaires à masse nulle.

Le modèle planaire par comptes de catégories concorde avec le modèle40
par différences de paires : 128 identités exactes sur quatre domaines.
Les six formes de θ sont bilinéaires en λ,ν et de degré paramétrique
cinq après retrait du facteur p>0. Les essais directs des trois autres
domaines sont mixtes ; ils ne prouvent aucune existence.

ST impose ν>1/3. Pour le domaine haut/s−, la forme Θ−2αSτβ est
strictement positive aux deux bords λ=0 et λ=ν, puis dans tout
l'intervalle par affinité. Le certificat compte 3780 coefficients,
dont 2327 positifs et 1453 nuls, sur six simplexes. Le contrôleur
indépendant est PASS en 2,487 s, avec dix mutations rejetées. Aucun
inverse, D, C ou dénominateur de masse n'entre dans l'obstruction.

La preuve et ses raccords ont été relus par root. L'audit géométrique44
est réutilisé ; le contrat et le complément ont leur propre contrôleur
root45. Les preuves analytiques, les identités exactes et les diagnostics
sont séparés. Il n'y a aucune formalisation compilée.

L'audit Claude45 donne 82 identités PASS en 8,335 s. Sa région
d'exclusion F(1)≥0 est hors de nos domaines nécessaires : le contrôle
de degré deux donne F(1)<0 sur 56/56 simplexes, 840 coefficients.
La proposition conserve une borne λ conditionnelle. Voir
`claude_review.md` ; aucune exploration supplémentaire n'est lancée.

## Commandes, limites et échecs conservés

Toutes les commandes ont été exécutées depuis la racine du dépôt avec
`/bin/bash`, `login=false`, accès élevé autorisé pour contourner l'échec
technique de création du processus dans le bac à sable ordinaire.
Chaque expérience porte une alarme520s, une seule était active à la fois.

- `python3 experiments/round45_planar/build_forms.py` : PASS, 128 identités.
- `python3 experiments/round45_planar/theta_edge_probe.py` : quatre domaines,
  deux bornes supérieures et deux bords ; échecs de signe conservés dans
  `theta_edge_probe.json`.
- `python3 experiments/round45_planar/high_minus_certificate.py` : certificat
  déterministe des six cartes haut/s−.
- `python3 experiments/round45_planar/check_high_minus.py` : PASS, conversion
  directe, conversion inverse, toutes faces et dix mutations.
- `python3 experiments/round45_planar/audit_claude.py` : PASS, 82 identités,
  contrôle F(1) sur les domaines nécessaires. L'option `--output` permet
  une reproduction temporaire sans modifier le rapport gelé.

Deux lectures initiales de fichiers inexistants sont sans effet :
`experiments/round40_central/bernstein_exact.py` et
`proofs/stationarity_contrast_bounds.md`. Les bons fichiers ont été
retrouvés par `rg --files` et `rg -l` : `round39_central/bernstein_exact.py`
et `proofs/singleton_stationarity_bounds.md`. Aucun fichier gelé n'a
été modifié. Les notes de STATE, le registre et le lanceur global
relèvent de root.
