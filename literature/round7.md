# Minimum de norme des matrices entières : audit ciblé

10 octobre 2026. Recherche bornée sur le régime n≥2m, m≥3. L'objectif
est de chercher une couverture effective, pas d'inférer une nouveauté
du silence d'une recherche. Lu–Man, les chemins de Csikvári et la
réduction des calendriers en hypergraphes ont déjà été audités dans
`round6.md` et ne sont pas réaudités ici.

## 1. Problème exact et distinctions nécessaires

Nous cherchons

`M(n,m)=min { ||A||₂ : A∈N₀^(m×m), ΣA_ij=n }`.

La matrice symétrique `B=[[0,A],[Aᵀ,0]]` représente un multigraphe
biparti à au plus m sommets dans chaque partie, après suppression des
sommets isolés ; `ρ(B)=||A||₂`. Les arêtes parallèles sont permises.
Ni connexité ni restriction binaire ne sont imposées. À T=2, le succès
de préparation robuste est `M(n,m)^(−2)`.

Les résultats pour graphes simples, ceux sur le maximum spectral,
ceux sur le Laplacien et ceux à poids réels libres ne sont donc pas
interchangeables avec notre minimum entier.

## 2. Trois sources primaires proches, passages réellement lus

### 2.1 Cioabă–Gupta–Marques : couverture du cas simple n=m²−1

Sebastian M. Cioabă, Vishal Gupta et Celso Marques, *On the minimum
spectral radius of connected graphs of given order and size*, Special
Matrices 12 (2024), article 20240027,
[DOI](https://doi.org/10.1515/spma-2024-0027).
[Préprint v2](https://arxiv.org/pdf/2405.15046v2), déposé le 30 août 2024,
daté du 4 septembre dans le PDF ; v1 du 23 mai 2024.

Lus : pp.1–4, définitions, théorèmes 2.2–2.8 et lemme 3.2 ; pp.14–17,
notamment propositions 4.4–4.6 et leurs preuves ; pp.19–22, discussion
et références. Les autres cas denses ne sont pas intégralement audités.

Le modèle est celui des graphes simples connexes. Pour v pair et
e=v²/4−1, les propositions 4.4–4.6 donnent des degrés v/2−1 ou v/2
et le minimum `(v−2+sqrt(v²+4v−12))/4`. Le graphe biparti complet
moins une arête l'atteint. La preuve utilise une borne par les carrés
des degrés puis le quotient associé aux deux sommets faibles.
Le théorème 2.8, p.3, donne la compression/interlacement du quotient ;
le théorème 2.7 traite le quotient équitable. Le problème de régularité
presque uniforme n'est résolu que pour certaines familles, pas en général.

### 2.2 Gupta : suppression de la connexité dans certaines familles simples

Vishal Gupta, *Problems in Spectral and Extremal Graph Theory*, thèse
de doctorat, University of Delaware, été 2025,
[PDF institutionnel](https://udspace.udel.edu/server/api/core/bitstreams/7485b6a3-c863-4be0-961f-4deb919310ed/content).

Lus : titre et sommaire, introduction du chapitre 2, §2.4 entier,
pp.57–62 imprimées, et §2.5, pp.63–65. Les numéros de page du PDF
sont décalés de 13 ; le reste de la thèse n'est pas audité ici.

La classe sans connexité reste une classe de graphes simples. La
proposition 2.4.11, p.60, montre que les minimiseurs pour e=v²/4−1
sont connexes. Le théorème 2.4.8 traite e=dv/2−1 pour d pair ; le
théorème 2.4.12 traite une autre plage dense. La preuve de la
proposition 2.4.11 utilise la simplicité : elle n'autorise donc pas,
à elle seule, le transfert aux multigraphes. La discussion §2.5 conserve
des cas ouverts, notamment des obstacles au contrôle des degrés pour
e=3v/2−1. Cette thèse n'établit pas une classification générale des
matrices entières à masse prescrite.

### 2.3 Kostić–Dražić–Savić–Stanić : bornes et cas semi-régulier

Kristina Kostić, Zorica Dražić, Aleksandar Savić et Zoran Stanić,
*Variable neighbourhood search for connected graphs of fixed order and
size with minimal spectral radius*, Kuwait Journal of Science 51 (2024),
100142, publication en ligne le 31 octobre 2023,
[DOI](https://doi.org/10.1016/j.kjs.2023.10.009),
[PDF institutionnel](https://research.matf.bg.ac.rs/bitstream/123456789/1326/1/kjs3.pdf).

Lus : pp.1–5 imprimées, modèle, contexte, propositions 2–5 et preuves,
début de l'algorithme. Le PDF comporte une couverture supplémentaire.
Les expériences et annexes ne sont pas intégralement auditées.

Le modèle est encore simple et connexe. Les propositions 2–3 exploitent
la borne par la moyenne quadratique des degrés. La proposition 5
identifie le minimum lorsqu'un graphe biparti semi-régulier de degrés
consécutifs existe ; elle couvre notamment K_(s,s+1). La recherche
heuristique ne certifie pas l'optimum pour les grands paramètres.
Avec deux parties de même taille, les deux degrés constants distincts
d'un graphe semi-régulier connexe ne peuvent satisfaire l'égalité des
sommes de degrés. Ce cas ne résout donc pas automatiquement notre
problème. La borne quadratique, en revanche, se transfère directement.

## 3. Résultat transférable, avec preuve autonome

Le cas `n=m²−1` est couvert dans la classe simple par la première
source. Une vérification autonome des deux arguments étend sa valeur
aux multigraphes bipartis, sans connexité supposée :

`M(m²−1,m)=(m−1+sqrt(m²+2m−3))/2`, pour m≥3.

La preuve et tous les cas d'égalité sont dans
`proofs/near_square_integer_extrema.md`. Les minimiseurs sont, à
permutations de lignes et colonnes près,

`A=[[0,1ᵀ],[1,C]]`,

où C est entière non négative, de taille m−1, et a toutes ses sommes de
lignes et colonnes égales à m−1. Ainsi les multiplicités créent plusieurs
minimiseurs. Il s'agit d'une adaptation explicite d'une preuve connue,
pas d'une priorité établie sur l'énoncé multigraphe.

La preuve ne suppose pas que tous les minimiseurs entiers ont des
degrés presque égaux. Pour cette seule famille, elle élimine les autres
degrés par une inégalité stricte avant de calculer le quotient. Une
conjecture de régularité ne doit pas être importée comme un lemme.

## 4. Outil quotient et familles m=3

La référence directement lue est Cioabă–Gupta–Marques, théorèmes
2.7–2.8, p.3. Ils renvoient à Brouwer–Haemers, *Spectra of Graphs*,
§2.5, et Godsil–Royle, *Algebraic Graph Theory*, lemme 9.5. Ces livres
n'ont pas fait l'objet d'une nouvelle lecture dans ce tour. La preuve
par compression symétrique donnée dans la note autonome vaut pour
les multiplicités et les graphes déconnectés.

Les deux quotients suivants illustrent l'application du même outil aux
familles en cours d'étude ; ils ne constituent pas ici une preuve de
minimalité globale :

| Masse | Hypothèse de réalisation équitable | Quotient | Rayon |
|---|---|---|---|
| 3q+1, q impair | quatre degrés q, deux degrés q+1 ; grands degrés indépendants | `[[ (q−1)/2,(q+1)/2 ],[ q+1,0 ]]` | `(q−1+sqrt(9q²+14q+9))/4` |
| 3q+2, q pair | deux degrés q, quatre degrés q+1 ; petits degrés indépendants | `[[ 0,q ],[ q/2,q/2+1 ]]` | `(q+2+sqrt(9q²+4q+4))/4` |

La parité permet les nombres entiers d'incidences de ces quotients.
Le calcul du rayon d'un témoin équitable est une application de l'outil
connu. Exclure tous les autres degrés et tous les quotients concurrents
reste un argument distinct. Aucun énoncé publié couvrant exactement ces
deux familles multigraphes n'a été identifié dans les passages consultés.

## 5. Relaxation continue et autres modèles écartés

Svatopluk Poljak, *Minimum spectral radius of a weighted graph*, Linear
Algebra and its Applications 171 (1992), 53–63,
[DOI](https://doi.org/10.1016/0024-3795(92)90249-A).
Seuls la notice et le résumé étaient accessibles : **preuve non lue**.
Le problème décrit distribue des poids réels non négatifs de somme fixée
sur un support fixé. Il ne doit pas être cité comme solution du problème
entier. Pour notre relaxation complète, la valeur n/m est élémentaire ;
les contraintes de divisibilité expliquent déjà la différence.

Christoph Helmberg, Israel Rocha et Uwe Schwerdtfeger, *A Combinatorial
Algorithm for Minimizing the Maximum Laplacian Eigenvalue of Weighted
Bipartite Graphs*, prépublication du 16 juillet 2015,
[PDF institutionnel](https://www.tu-chemnitz.de/mathematik/preprint/2015/PREPRINT_12.pdf).
Lus : modèle pp.1–2, théorème 1.1, propositions 2.1–2.3 et leurs preuves,
lemme 2.9 ; pas l'algorithme entier. Ce texte optimise le **Laplacien**
avec poids réels et support fixé. Ni l'opérateur ni le domaine discret
ne coïncident avec notre problème. Aucune réduction couvrante n'en est
tirée ici.

## 6. Borne générale vérifiable et limite de cet audit

Écrire `n=mq+r`, 0≤r<m. Les outils précédents donnent

`M(n,m)² ≥ q²+(2q+1)r/m`.

En effet, `ρ(B)²≥Σ_v d_v²/(2m)` et l'équilibrage entier des degrés
minimise leur somme de carrés. Cette borne n'affirme pas que la matrice
minimisante réalise les degrés équilibrés. Pour r=0, la borne `M≥n/m`
est atteinte, par exemple par `A=qI_m` ; ce cas est donc élémentaire.

Le calcul interne transmis pour m=3,n=7 propose un témoin comportant
des coefficients 2, meilleur que les témoins binaires optimaux. Son
certificat exhaustif relève du noyau de calcul et n'est pas réaudité
dans cette note. Cette observation motive de ne pas restreindre la
recherche aux graphes simples.

Aucune des trois sources proches effectivement lues ne classifie les
minimiseurs pour tous m≥3,n≥2m en autorisant les arêtes multiples.
La recherche a porté sur minimum spectral à ordre/taille fixés,
régularité presque uniforme, matrices entières et graphes pondérés ;
elle reste bornée. L'absence de couverture générale identifiée n'établit
ni nouveauté, ni priorité, ni une percée. Le résultat positif de cet
audit est une antériorité proche avec une extension de preuve vérifiée.

## 7. Complément ciblé : classification entière 3×3 à toutes les masses

La nouvelle cible interne traite M(n,3) pour toute masse entière n,
avec témoins dépendant du quotient et du reste modulo 3, puis d'une
parité. Cette affirmation est plus précise que le seul cas n=m²−1.
Les familles équitables de la section 4 et les comparaisons par un
vecteur de Perron restent des applications d'outils classiques ; une
classification discrète complète exige cependant des exclusions
supplémentaires. Les preuves de cette classification sont confiées à
une autre revue, et ne sont pas certifiées par le présent audit.

Yen-Jen Cheng et Chih-wen Weng, *A matrix realization of spectral bounds*,
Journal of Combinatorial Theory, Series B 174 (septembre 2025), 1–27,
[DOI](https://doi.org/10.1016/j.jctb.2025.04.006),
[PDF auteur](https://jupiter.math.nycu.edu.tw/~weng/papers/2025_matrix_spectral_bounds.pdf).
Lus : introduction et plan, §2 p.6, lemme 3.1 et preuve p.7,
théorèmes 3.4–3.5 p.9, théorème 5.4 et preuve p.15 ; les classifications
de maxima du §6 ne sont pas intégralement auditées.

Le corollaire 2.8, p.6, affirme pour toute matrice non négative que
le rayon égale celui d'un quotient équitable, sans connexité supposée.
Le lemme 3.1 compare les valeurs propres par multiplication de vecteurs
non négatifs ; le théorème 3.5 combine comparaison de colonnes et de
sommes de lignes, sous une condition explicite sur le vecteur propre
du témoin. L'outillage de quotient pour multigraphes est donc directement
couvert par une formulation matricielle publiée. Les problèmes à somme
prescrite annoncés au §6 concernent des **maxima**, avec d'autres
contraintes. Ni ces énoncés ni le théorème 3.5 ne classifient directement
toutes les matrices entières 3×3 de somme n : ses hypothèses de
comparaison doivent d'abord être vérifiées pour chaque concurrent.

Les recherches supplémentaires ont ciblé les expressions « integer
matrices minimum spectral norm », « minimum spectral radius sum of
entries », « bipartite multigraphs minimum spectral radius », « 3x3
minimum spectral radius » et « six vertices minimum spectral radius ».
Elles n'ont pas identifié d'énoncé primaire exact pour M(n,3), toutes
sommes. Le texte de Schwarz (1964), cité par Cheng–Weng à propos de
réarrangements d'une liste fixée d'entrées, n'a pas été obtenu en texte
intégral dans cette recherche ; il n'est donc ni déclaré couvrant ni
écarté après lecture. Cette limite documentaire subsiste. Le statut
reste : antécédents méthodologiques établis, couverture de la nouvelle
classification non trouvée dans une recherche bornée, nouveauté non
établie.
