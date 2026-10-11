# Revue NP53 et contrôles ciblés

11 octobre 2026. Avis analytique favorable, après correction du gradient
projeté dans NP53.2. Le constructeur root a relu NP53.1–5, puis la correction
de projection et le corollaire NP53.6 ; ses avis favorables ont été transmis
dans les messages de coordination du tour 53. Aucune délégation ni nouvel
appel Claude n'a été fait par ce dossier.

## Raccords universels relus

**Corps nécessaire.** Dans une base rationnelle de U, le système compatible
`Ah=c` a coefficients dans le corps `K` des coordonnées du couplage et un
second membre rationnel. L'égalité des rangs sur K et R assure une solution
sur K même au rang déficient. L'énergie `cᵀh` vaut alors E*. Si K est une
extension algébrique finie, son degré est divisible par six. Une extension
plus grande reste possible ; aucune unicité n'est requise.

**Calendriers proches.** Les étapes ES/EL utilisent seulement un majorant
fixe `nu(A)−lambda_q≤K0/q³`. Après support central et marges équilibrées,
le gradient résiduel n'est pas nécessairement tangent. NP53.2 emploie
explicitement sa projection `g_U` ; l'identité `delta∈U` et les facteurs
`z_q^(1−3sigma)=1+O(1/q)` donnent `||g_U||≥c0||delta||/q`. L'amélioration
tangentielle et la Hessienne O(q) bornent delta sans supposer cette borne
initialement. Les estimations s'appliquent à des sous-suites proches, sans
optimalité exacte ni connexité.

**Incrément fixe.** Pour `A_j=A0+jH`, la limite est `B=H/D` rationnelle.
Une sous-suite à écart `O(q^-3)` force, par affinité, des labels bas/hauts
fixes, des marges de pente un, un support central fixe et delta constant.
La minoration IG.13 reste valable sur une face singulière : elle suffit.
L'énergie finie est rationnelle, donc strictement supérieure à E*, et la
borne en dénominateur rend cette séparation uniforme à D fixé. Le théorème
ne remplace jamais la minoration par une égalité sur une face singulière.

**Hauteur.** Le bloc réduit a diagonale quatre. Un bloc principal défini
positif de taille égale au rang permet de résoudre le système compatible
sans coordonnées hors de ce bloc. Cramer et Hadamard donnent un dénominateur
au plus `2025(4N)^45`. Le polynôme minimal entier de degré six, suivi de
la majoration de sa dérivée sur [0,5], donne la séparation `const·N^-270`.
Aucune borne sur le numérateur des charges ni convexité stricte globale
n'intervient. L'exposant est très grossier.

**Description additive.** Une composante linéaire infinie d'un ensemble
semilinéaire contient un rayon non constant. La masse impose `sum H=16D` ;
la nonnégativité force D>0, puis la classe impose 45|D. Un rayon d'optima
exacts contredirait l'obstruction précédente. Le raccord Presburger est
classique : Ginsburg–Spanier (1966), théorème 1.3, pp. 288–289, lu directement
sur le [PDF primaire de l'éditeur](https://msp.org/pjm/1966/16-2/pjm-v16-n2-p09-s.pdf).
Il n'implique aucune indécidabilité.

## Vérification exacte effectuée

La source algébrique est le rapport indépendant gelé du tour 52 ; son
irréductibilité déjà certifiée est une dépendance, et n'est pas recalculée.
Le checker construit la matrice des six puissances `1,E*,…,E*^5` et exprime
explicitement theta puis tau dans cette base. Il vérifie aussi que le
polynôme minimal indiqué annule E*. Cela confirme `Q(theta)=Q(E*)` pour
le témoin D6, dont les masses appartiennent à ce corps.

Une régression linéaire singulière sur `Q(theta)` ajoute une ligne et une
colonne nulles au système stationnaire D6 à quatre variables. Son rang
reste quatre et son énergie reste E*. Un second membre non nul dans la
nouvelle direction est rejeté. Ce test est explicitement synthétique ;
il ne constitue pas un nouveau couplage optimal singulier.

Le second contrôle reconstruit un vrai couplage B∈P, sans importer de modèle
root. Dans chaque mode, partager les six labels bas en deux groupes de trois,
et les dix hauts en deux groupes de cinq. Autoriser seulement les triples
dont les labels sont dans le même groupe. Chaque cellule de couche 1 a
poids 1/135, et chaque cellule de couche 2 a poids 7/225. Cela donne :

| Donnée | Valeur exacte |
|---|---:|
| Cellules positives | 720 |
| Masse totale | 16 |
| Dénominateur commun N | 675 |
| Composantes du graphe | deux, de 24 sommets chacune |
| Rang du Laplacien complet | 46, par ses composantes |
| Rang sur U, vérifié par Gauss | 44 |
| Énergie estimable pour la charge canonique | 1438/355 |

Les marges des 48 sommets sont exactement 2/9 ou 1/15 en couche 1,
et leurs compléments en couche 2. Les populations globales sont celles
D6 : A=(3,3,9,1) dans les deux premiers modes, S=(4,2,8,2) dans le troisième.
Pour les nombres de marqués bas/hauts, le premier groupe a `(1,1)`, `(2,0)`,
`(1,1)` et le second `(2,0)`, `(1,1)`, `(1,1)`. Les charges s'annulent par
composante et par mode. Le checker vérifie les 48 équations complètes
`L_B p=delta`, les 96 marges de couche et l'énergie rationnelle.

La sélection d'un bloc principal de rang 44 redonne exactement la même
énergie. Son déterminant entier est positif, satisfait Hadamard, et
`den(1438/355)` divise `2025 det(K_II)`. L'incrément entier `H=675 B` a
masse `16·675`, les marges et les degrés de couche entiers attendus.
Aucune graine de calendrier n'est construite par ce contrôle, et aucune
égalité asymptotique sur cette face singulière n'est revendiquée.

Enfin, déplacer un label haut marqué entre les deux composantes du premier
mode préserve toutes les populations canoniques globales. Les sommes de
charges deviennent −1 et +1 ; le système est alors exactement incompatible.
Cette mutation vérifie que le cas d'énergie infinie n'est pas remplacé par
une solution arbitraire d'un sous-système.

Le premier contrôle final et sa reproduction vers `/tmp` donnent le même
contenu exact après retrait du seul temps de calcul. Les fichiers ≤52
n'ont pas été modifiés. La portée opérationnelle et les limites figurent
explicitement dans NP53 §7.
