# Revue ciblée de l'auxiliaire classique77

Avis analytique favorable sur `proofs/rational_pencils_and_quadrics.md`.
Cette revue ne transforme aucun résultat générique en faisabilité ou en
optimalité causale. Aucun appel Claude n'est réalisé par le relecteur.

Le noyau d'un faisceau rationnel PSD sur un intervalle non dégénéré est
constant dans l'intérieur et égal à l'intersection des noyaux aux deux bords.
Le quotient rationnel par ce noyau est bien PD. Une base rationnelle W
arbitraire, non nécessairement orthonormale, convient : le résidu du système
est à la fois dans le noyau et orthogonal à celui-ci. Le rang de D est conservé
au quotient parce que D annihile le noyau commun.

Le complément de Schur sur ker D donne un déterminant de degré k=rank D
et un numérateur non constant de degré≤k−1. Le numérateur de la dérivée a
donc degré≤2k−2. Les cas k=0 et1 sont distingués. La convexité stricte hors
branche plate vient de f''=2(Eu)'H⁻¹(Eu), et non d'une hypothèse de généricité.

Au bord, G est positif parce qu'une direction additionnelle de noyau avec
forme D nulle resterait dans le noyau intérieur. Le développement par blocs
donne un pôle simple exactement si la charge n'est pas orthogonale au noyau
complet au bord. Si la limite est finie, sa valeur énergétique est celle du
pseudo-inverse, mais le vecteur limite peut différer de la solution de norme
minimale. Le contre-exemple de l'intervalle singleton préserve cette limite
de portée ; aucun inverse arbitraire au point singulier n'est utilisé.

Pour une seule quadrique et un polyèdre à contraintes rationnelles mixtes,
les inégalités larges actives définissent une face affine rationnelle.
Autour du zéro réel, les autres inégalités ont une marge stricte relative.
Si le gradient restreint est non nul, deux ouverts de signes opposés
contiennent des points rationnels ; leur segment reste dans cette boule,
et la restriction univariée donne un même corps réel de degré≤2 pour toutes
les coordonnées. Si le gradient est nul, le système critique affine est
rationnel, ses points rationnels sont denses et la quadrique y est constante
égale à zéro. Les dimensions0 et les restrictions identiquement nulles sont
incluses. Plusieurs quadriques simultanées ne sont pas couvertes.

La correction Taylor signalée par la racine est exacte : avec w=gradient q,
le terme linéaire de q(u±εw) est±ε||w||². Aucun facteur2 supplémentaire.
L'énumération décrite est une semi-décision des témoins ; aucune décision
complète d'infaisabilité ou complexité uniforme n'en résulte.

Lecture primaire ciblée : Boyd–Vandenberghe, *Convex Optimization*,2004,
impression corrigée2009, exemple3.4 p76, pseudo-inverse p649 et Schur
pp650–651, dans le [PDF auteur](https://www-leland.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf).
Ces passages confirment le contexte de convexité fractionnelle, les conditions
d'image pour les formes singulières et les éliminations par blocs. On ne
leur attribue ni la borne2k−2 ni le lemme du corps quadratique ni le raccordIG.
L'extraction texte est accessible ; les captures de ces pages Boyd ont
échoué par timeout/cache, et aucune observation visuelle n'est prétendue.

Les dix groupes exacts du checker racine accompagnent ces arguments comme
exemples et identités sélectionnées. Cette revue analytique n'ajoute pas un
nouveau calcul coûteux ni un contrôle global d'antériorité.
