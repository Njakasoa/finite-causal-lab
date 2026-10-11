# Revue44 — déterminant du support médian

Le résultat vérifié est MD44 : D>0 sur p10/A<B, les deux triangles et
s±1, avec λ∈[0,1], bords inclus. Les 92400 coefficients sont reconstruits
à partir d'un autre modèle et d'une formule combinatoire directe. Les
56 simplexes sont couverts par un audit indépendant de leurs contraintes,
faces et chaînes. Les 28 mutations scientifiques incluent 24 altérations
de certificat et quatre de géométrie.

Ce résultat autorise l'inversion du système projeté à λ fixé. Il ne ferme
aucun cas de support : 40 cas signés restent ouverts. L'équation critique,
les masses reconstruites et toutes les contraintes physiques restent à
vérifier pour un candidat. On ne transfère ni l'unicité LP42 ni sa borne
λ>1/2 vers ce nouveau support.

## Diagnostics et échecs

Seize profils IG réalisés (quatre par domaine, sélection lexicographique
bornée l≤24) ont été contrôlés par Sturm : aucune racine critique dans
(0,1). Cela ne donne aucune conclusion universelle. Le rapport conserve
les profils, classes CRT et polynômes exacts.

Sur les deux cartes s+ du triangle bas, le certificat Bernstein direct
de C échoue. Une subdivision unique en deux moitiés ne résout pas le
problème : trois des quatre demi-cartes gardent des coefficients négatifs.
Un coefficient Bernstein négatif ne démontre pas que C est négatif.

Les identités de circuit établies par Sol relient p10/A<B à p01/A>B.
Les essais de positivité de l'opposé des masses cube001 et ligne20
échouent directement. Le premier correcteur par la dominance laisse un
coefficient négatif non modifiable sur chaque carte. Ces échecs sont
conservés ; ils ne produisent aucun contre-exemple stationnaire admissible.

## Contrôle du modèle envoyé à Claude

L'unique appel44 a une limite1800s et n'est pas relancé. Le prompt contient
une erreur détectée pendant l'audit : v0_y=l au lieu de r. Les modèles39
et40 concordent sur r. Les douze masses douces sont vérifiées symboliquement ;
un contrôle supplémentaire des matrices sur seize profils confirme48
comparaisons avec le modèle corrigé et42 désaccords avant correction.

Aucune conclusion spécifique à la matrice erronée ne sera retenue sans
reconstruction indépendante. Le prompt original et sa correction restent
archivés. L'appel a terminé en810,477s. Son exemple symétrique est vérifié exactement,
mais incompatible avec les fractions IG. Sa comparaison énergétique est
valide sous PSD et stationnarité ; l'essai ciblé conserve des coefficients
mixtes. Voir experiments/round44_claude/assessment.md et la contre-revue Sol.

Aucune formalisation compilée, priorité historique ni percée majeure
externe n'est établie. L'objectif de recherche demeure actif.
