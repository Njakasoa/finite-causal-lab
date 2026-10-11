# Revue PL66 — trois cartes pures ligne exclues

## Résultat et portée

Revue analytique root/Sol6.1Max favorable. Sous IG/CP/PB, T=3, huit
populations entières positives et branche strictement dure1000 à une paire
utilisable, les cartes SC51 166,194,195 sont exclues pour les deux signes.
Les égalités des circuits sont nécessaires ; masses nulles et matrices
singulières restent admises. 57− est aussi exclue par les marges, mais
57+ demeure ouverte. Le résultat ne couvre pas tous les supports contenus
dans ces étiquettes lorsque les égalités de circuit ne sont plus présentes.

## Preuve et contre-vérification

Les cinq cas166±,194±,195+ sont couverts par133cellules de profils et un
certificat Ga+cGt strictement positif. Les équations Ga=Gt=0 sont des
conséquences de la stationnarité radiale et tangentielle, sans inversion,
division par l'énergie ni hypothèse de matrice régulière.

Après a=(1+τ)/2, t=t_lower(a)+v,v≥0, les coefficients de chaque puissance
de v sont non négatifs en base Bernstein. Le bloc v⁰ est strict sur chaque
face admissible pourτ<1. Le contrôle est uniforme sur la demi-droite entière
de t. Les735570positions de coefficients comprennent658551coefficients
positifs ;228faces sans ancrage strict sont physiquement interdites.

La contre-vérification ne lit les moments root qu'après sa reconstruction
catégorielle. Elle reconstruit les masses par RREF, compare les38modèles
signés et vérifie les domaines à partir de ses propres marges. Les couvertures
sont auditées par sommets complets et chaînes orientées positives. Les
substitutions(a,t) sont développées par binomiaux indépendamment de
Poly.substitute ; l'affine est reconstruite séparément et l'inverse Bernstein
restitue chaque coefficient de puissance. Les empreintes rationnelles de
chaque cellule concordent avec root lors de la reproduction finale.

L'arithmétique Poly, certaines routines historiques exactes et le catalogue
SC51 sont partagés. Il s'agit d'une contre-vérification indépendante de
construction au sein de la même équipe, pas d'une validation externe ni
d'une formalisation compilée. Le contrôle root rejette trois mutations :
cellule manquante, mauvaise demi-droite et suppression de l'endpoint strict.

## Arguments analytiques contrôlés

- 166 hard10 impose t≤a(1−a)≤1/4 ; CO impose t≥1/2. Le cas166 hard11,
incluant t=1, est traité par le certificat.
- 195− a un domaine fermé entièrement contenu dans p=q=0 : aucune population
finie physique. Le segment exact est aussi reconstruit par les marges.
- 57− n'a même pas de profil dans la relaxation fermée ; une combinaison
positive de trois marges vaut−4−11p−20q<0. Le filtre d'exposition ne laisse
que hard00 avant l'emploi de cet argument.
- CO66 donne t≤2a pour les neuf cartes pures ligne. Cette borne n'est pas
nécessaire aux certificats133cellules ; elle est utile à la suite.

## Échecs conservés et conclusions non établies

La première recherche s'est arrêtée sur une paire de polynômes nuls du
domaine non physique195− ; sa sortie est préservée. La correction se limite
au nouveau diagnostic et conserve le contrôle de stricte positivité.

Sur56±, le domaine borné1/2≤t≤2a ne donne pas de séparateur uniforme
Ga+cGt. Ajouter une contrainte de masseNθ≥0 ne ferme que0/31,1/37 et
4/12cellules pour56−,56+,57+. La recherche de multiplicateurs de masse
est bornée ; son échec ne réfute aucun théorème et aucun de ces diagnostics
ne fonde l'exclusion des trois cartes réussies.

Restent six étiquettes pures ligne54,55,56,57,114,115,42mixtes et158sans
circuit. H0∪H1 demeure ouvert. Borne universelle32 inchangée, degré exact
maximal certifié6 ; aucune percée majeure ou priorité historique établie.
L'audit Luna demandé de openai/math est conservé séparément et n'importe
aucun théorème IG pour ce jalon.

## Validation reproductible

Les trois contrôles scientifiques ciblés sont exécutés par

    python3 -B -m experiments.round66.reproduce

Le script de validation appelle réellement l'affectation round_sixty_six
du lanceur global, contrôle les239affirmations antérieures et la conservation
de tous les anciens fichiers hors des six fichiers de suivi autorisés :

    python3 -B -m experiments.round66.validate

Les durées et résultats effectivement obtenus figurent dans
reports/round66_validation.json. La suite historique de415tests, dont les
sources sont inchangées, n'est pas relancée ; il ne s'agit pas d'une exécution
de tous les jalons du lanceur historique. Aucun code externe exécuté,
installation, nouvelle licence, push ou publication.
