# Audit primaire34 — degré algébrique et témoins exacts

11 octobre2026. Audit ciblé ; aucune nouveauté spécifique ou portée majeure
établie. Les preuves internes sont séparées des antécédents généraux.

## Degré des programmes semi-définis

Nie, Ranestad, Sturmfels, *The Algebraic Degree of Semidefinite Programming*,
[arXiv math/0611562v3](https://arxiv.org/pdf/math/0611562),8septembre2008 ;
lecture introduction, exemples1–4, §2, ppPDF1–7. Les auteurs étudient les
coordonnées algébriques des optima de SDP rationnels sous généricité,
et les relient aux équations critiques et aux rangs. Leur exemple plan
sur matrices3×3 a déjà degré six ; l'exemple4 illustre des degrés16et10.
Un degré six, pris isolément, n'est donc pas un phénomène nouveau.

FD/AW portent sur une famille très structurée, sans hypothèse de généricité,
et traitent explicitement les faces et les extrémités singulières. Le texte
lu ne fournit pas directement leur réduction uniforme par les circuits IG.
Cela ne prouve aucune priorité pour cette application. L'échantillonnage
algébrique et l'étude des corps de coordonnées sont des outils antérieurs.

## Faisabilité exacte des LMI

Henrion, Naldi, Safey El Din, *Exact Algorithms for Linear Matrix Inequalities*,
[texte auteur](https://www.unilim.fr/pages_perso/simone.naldi/papers/2016_exactlmi.pdf),
SIAM J. Optimization26(4),2016,2512–2539. Lecture ciblée §1,1.1–1.2 et
passage CheckLMI§5.2. Le travail construit des représentations algébriques
exactes de points réalisables, sous ses hypothèses explicites, sans exiger
un intérieur non vide. Une paramétrisation rationnelle désigne des fonctions
rationnelles d'une racine algébrique ; elle ne signifie pas que le point
obtenu a toutes ses coordonnées dans Q.

AW donne une borne spécifique sur un corps commun via le faisceau FD,
puis reconstruit le primal par équations linéaires sur ce corps. Aucun
nouvel algorithme général pour les LMI ni moteur de cet article n'est
implémenté dans le labo. Les quatre contrôles de faisceaux abstraits ne
sont pas des instances IG et ne prouvent pas d'irrationalité globale IG.

## Limites de l'audit

Les recherches indicatives sur les faisceaux à un paramètre et les points
rationnels de spectraèdres ne constituent pas une revue exhaustive. Les
résultats secondaires ou notes non auditées n'ont pas été utilisés comme
prémisses. Les audits Sagnol/CP/variance précédents restent inchangés.
Aucun contact, publication, licence nouvelle ou formalisation compilée.
