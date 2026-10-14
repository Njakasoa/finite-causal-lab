# Revue du raccord des minimiseurs GH

13 octobre 2026. Revue interne des énoncés et du suivi des égalités,
distincte du contrôle du noyau Lean et de l'audit documentaire extérieur.

Le côté gauche de `finite_gh_all_relaxed_minimizers_iff` contient seulement
le vrai domaine réel non négatif à marges naturelles et l'égalité au vrai
infimum. Pour m,T>=2, q>=1 et 0<r<m, la chaîne est : sélection des groupes
hauts, égalité dans la borne scalaire G030, support par sécante stricte,
test positif maximisant, stationnarité par variation d'une coordonnée
normalisée, q<lambda<q+1 et intégralité des marges, masses de couches par
double comptage, puis les quatre degrés constants par stationnarité.
La réciproque utilise le certificat pondéré de la vraie norme et la borne
globale. Les groupes hauts sont indépendants par mode et les degrés sont
quantifiés sur chaque état de chaque mode.

Les dénominateurs T, r et m-r sont strictement positifs. Aucune division
par k ou b n'exclut b=0, k=0 ou k=T-1. La non-négativité des cellules
fait disparaître une couche de masse nulle. Le minimum est une norme
multilinéaire sur T vecteurs indépendants ; aucune égalité avec un rayon
spectral symétrique ou avec un optimum causal général n'est ajoutée.

Cette correspondance ferme FCL-061 dans son domaine tensoriel précis.
FCL-062/GH.5 entier, FCL-071/072, les limites et le raccord causal généraux,
les obligations arithmétiques restantes et l'antériorité restent ouverts.
PB/FCL-140 est déjà compilé dans la portée G028 : profil canonique
éventuellement CP sur chaque classe admissible non vide, horizon physique
T, vraie énergie EReal. Ce lot préserve ce résultat sans l'étendre aux
optima à petit q ni à une unicité générale.
