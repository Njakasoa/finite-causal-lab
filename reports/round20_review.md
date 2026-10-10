# Revue de session — vingtième boucle

10 octobre2026. Base1e3dd0bd6820c67ec616d6bd8fc5278598bdb887, état initial
propre. Objectif majeur actif. Travail local, sans publication ni push.

## Résultat et portée

FC transforme l'obstruction isolée VO en une famille infinie : r pair>=2,
m=2r+1,T=3. Au profil minimal, un sommet marqué impose une covariance
incompatible avec l'équation propre sur toute la face de variance minimale.
La face existe, ainsi que des graines et incréments entiers ; ni une
impossibilité des degrés ni une grille de noyaux ne sont confondues avec
cette obstruction. Le contrôle q≡2mod9 avec r=2 atteint au contraire AC.

FX calcule ensuite la constante exacte pour tous r pairs>=4. Le candidat
intérieur a neuf orbites positives ; son inverse est rationnel en r et son
dual couvre treize orbites, donc toutes les cellules, y compris celles hors
support. Les quatre différences non nulles valent2d(2g+d),2dg,2dg,2d².
L'optimum reste sur la face de variance minimale malgré l'échec propre.
Les autres profils sont strictement exclus. La récupération utilise les
graines FC et la régularisation IG, epsilon fixé AVANT q→infini. r=2 est
séparé : la formule intérieure y donne des poids inadmissibles.

QC rend quantitative l'obstruction propre sur tout le polytope. La revue
Claude apporte une borne réciproque et un certificat tangent en six classes,
confirmés en rationnels ; la borne VO obtenue est5832/498575, inférieure à
la valeur optimale déjà connue. Aucune nouvelle valeur exacte finie à q
arbitraire et aucune formalisation compilée ne sont annoncées.

## Délégation conforme et attribution

Un lot **gpt-6.1-sol Max**, agent structural_family, a construit FC, son
certificat fini et un vérificateur distinct, puis a relu FX. Un lot
**Claude Opus5.5 High** a traité la pénalité quantitative, via la CLI WSL.
La répartition des deux lots est moitié/moitié ; aucun Astra délégué.
Claude a reçu uniquement la tâche et les deux fichiers explicitement
acceptés : RESEARCH_QUESTION.md et proofs/integer_gap_limit.md. La commande
fixe --model claude-opus-5-5,--effort high, désactive outils, MCP et persistance.
Le modèle servi est confirmé dans modelUsage. Code0,540,797s<590s ; aucun
processus laissé actif. Le coût affiché est une estimation catalogue.

Root a construit la formule FX après exploration de la face à un paramètre.
Claude n'a pas reçu cette découverte parallèle : aucune revue FX ne lui
est attribuée. Les comptes rendus d'agents sont des revues internes par
modèles distincts, pas des expertises humaines ou une certification formelle.

La réponse brute Claude est conservée. Son argument d'égalité imagine
rho>0,Lr=Tr ; ce cas est impossible par symétrie et orthogonalité. QC.5
corrige l'égalité finie en rho=0. La mention Gauss–Radau n'est pas adoptée
sans vérification primaire. Les cinq variables doivent être non négatives,
non strictement positives. Le gradient et la borne chiffrée passent une
reconstruction indépendante qui n'importe aucune table de sa réponse.

## Vérification et échecs conservés

Le constructeur manipule des fonctions rationnelles exactes. Le vérificateur
indépendant n'importe ni le générateur ni son module symbolique. Après
réduction explicite de N,D, toute identité débarrassée des dénominateurs a
degré<=352 ;353 évaluations distinctes suffisent alors par le théorème des
racines. Les signes utilisent les coefficients translatés en r−4 et des
dénominateurs positifs, pas la grille d'évaluation. Ces deux arguments ont
des fonctions différentes et ne doivent pas être amalgamés.

Le lot FC conserve huit valeurs de r,92332 cellules,3032 incidences marquées,
1465 cellules de graines/incréments,84 cellules de contrôle et cinq corruptions
rejetées. Leur portée est finie ; le théorème FC est analytique. Dix tests
FX/QC ciblés passent en1,207s, dont huit corruptions de domaine, dénominateur,
signe, couverture, inverse, dual, valeur et exclusion du profil suivant.

Les candidats aux extrémités et au milieu de la face échouent au dual pour
r>=4 ; leurs données restent archivées. Les tentatives impaires échouent sur
les congruences. Aucun échec borné n'est transformé en impossibilité générale.
Deux appels à `python` ont échoué car seul `python3` est disponible ; aucun
calcul n'a eu lieu avant correction. L'argument de degré a été précisé avant
validation, avec N et D inclus comme fractions élémentaires du dénominateur
commun. Aucun ancien certificat n'a été réécrit.

## Audit et prochaine question

Pukelsheim–Rieder1992 montre que les constantes d'arrondi périodiques et
l'annulation du premier ordre sont déjà connues. La c-optimalité contrainte
est également attribuée aux textes lus. Voir literature/round20.md.
L'audit ne suffit pas à établir la nouveauté de la formule FX, ni sa portée
majeure. La prochaine cible est un critère structurel déterminant quand
l'optimum énergétique reste sur la face de variance minimale, et quand il
doit la quitter ; ne pas supposer que le comportement de FX est universel.

Revue Sol achevée sans erreur trouvée :86identités par coefficients,16polynômes
de signe et audit terme à terme du degré352. Script en lecture seule conservé
et intégré à la reproduction ; voir round20_family/exact_review.md.

Validation finale : python3 -B reproduce.py PASS.368tests en55,172s,
toutes les reproductions exactes passent, durée totale136,185s. Journal
reports/round20_validation.log. Le nouveau lot régénère2certificats aux
octets identiques, protège45empreintes et exécute les deux vérificateurs,
la revue par coefficients et le recalcul Claude en4,086s. Le seul ancien
hash actualisé est celui du lanceur root dans la provenance d'entropie ;
les autres ont été contrôlés avant modification. Aucun calcul laissé actif.

Jalon local : patch reports/nineteenth-milestone.patch, base1e3dd0b. Le commit
est identifié par git log -1 ; le patch est hors suivi pour éviter une
référence circulaire. Sa reconstruction doit être contrôlée octet par octet.
L'objectif majeur reste actif : un résultat établi dans le labo ne suffit
pas à conclure sa nouveauté historique ou son importance majeure.
