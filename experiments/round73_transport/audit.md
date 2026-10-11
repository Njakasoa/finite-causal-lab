# Audit ciblé — transport, stabilité et certificats exacts dans `openai/math`

Date : 2026-10-12. Instantané local du dépôt public `openai/math`, commit `fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb`. Cet audit complète le rapport du 11 octobre : il cible les préprints 373 et 374, puis examine seulement une technique de certificat du 087. Il ne constitue ni un balayage de la collection, ni une vérification de nouveauté générale.

## Cadre du laboratoire

Au jalon 72, le résultat local porte sur un problème fini à noyaux stochastiques causaux, avec ordre action puis observation et mémoire persistante explicitée. Le sous-problème CO72 utilise huit populations entières positives, des paramètres strictement positifs, une paire dure unique et sept colonnes tendues par un même dual; les masses nulles et matrices singulières sont permises. Douze étiquettes mixtes sont exclues, trente restent, dont vingt-six hors de `H0 ∪ H1`; la couverture globale par `H0 ∪ H1` reste ouverte, car l’existence d’un candidat global dans ces cartes n’est pas tranchée. La borne 32 et le degré certifié 6 ne changent pas. Les objets étudiés sont des couplages limites; aucune optimalité par noyau fini n’en découle.

Ce cadre est distinct des transports continus de Monge/Kantorovich et de la stabilité quadratique de Brenier. Les hypothèses exactes du laboratoire sont résumées ici à partir de `README.md`, `STATE.md`, `RESEARCH_QUESTION.md` et des deux preuves CO72, lus comme contexte mutable. Ces fichiers ne sont pas figés par empreinte dans ce complément.

## 373 — obstruction de sélection dans le problème de Coulomb à trois marges

Le résultat énonce une non-attainment de Monge, malgré l’égalité des infima de Monge et Kantorovich. Pour une densité lisse particulière à support compact dans `R³` (avec racine carrée lisse à support compact), le coût est la somme des trois interactions de Coulomb et les trois marges sont cette même densité. Le minimum Kantorovich est atteint, mais aucune paire de transformations boréliennes préservant la mesure `T₂,T₃` ne rend le plan `(Id,T₂,T₃)#μ` optimal. Des paires préservant les marges approchent néanmoins l’infimum de Monge. L’énoncé se trouve dans `introduction.tex` (lignes 15–20, 31–48); le mécanisme est inspecté dans `proof.tex` (lignes 85–105) et la construction d’approximation dans `infima.tex`.

Le mécanisme le plus transférable est un argument de capacité, pas la construction Coulomb elle-même. Un potentiel dual impose un support d’égalité constitué de branches; sur la composante centrale, une carte déterministe doit choisir une branche. Si, pour un ensemble mesurable `S`, la carte choisie envoie `S` dans `B`, la préservation de la mesure impose

`μ(S) ≤ μ(T⁻¹(B)) = ν(B)`.

Dans la construction du papier, les ensembles de branche donnent au contraire `μ(S_j)=ν(S_j)/3` et `ν(H_j(S_j))=ν(S_j)/6`, alors que la contrainte de support forcerait `T₂(S_j) ⊂ H_j(S_j)`. C’est une contradiction exacte pour toute carte mesurable, sans hypothèse d’inversibilité. Les sections `splitting.tex`, `local.tex` et `proof.tex` construisent les branches et justifient les lacunes strictes du support; `certificate.tex` expose les vérifications quantitatives utilisées.

La version noyau, utile comme filtre de faisabilité, est la simple inégalité de poussée en avant

`∫_S K(B | x) dμ(x) ≤ ν(B)`

pour tout noyau `K` de première marge `μ` et deuxième marge `ν`, sans hypothèse de support : c’est une partie de l’identité de marginalité `∫ K(B | x)dμ(x)=ν(B)`. La conséquence utile est que si les contraintes forcent `K(B | x)=1` pour `μ`-presque tout `x∈S`, alors `μ(S)≤ν(B)`. Elle ne donne une contradiction que si les contraintes certifiées forcent cette masse de `S` vers `B`. Un noyau aléatoire peut répartir sa masse entre les branches et contourner l’argument déterministe; le papier ne fournit pas à lui seul le support discret, les contraintes d’action/mémoire, ni les inégalités nécessaires pour CO72. Piste concrète : pour un candidat fini déjà muni d’un support optimal certifié, chercher des ensembles de branches et tester cette inégalité avec des masses rationnelles exactes. Ce serait un nouveau certificat local de faisabilité/impossibilité, pas un transfert du théorème de Coulomb.

L’artefact de travail [transfer_guards.json](../round73/transfer_guards.json) illustre cette différence sur une source atomique de masse 1 et deux cibles de masse 1/2 : une application déterministe ne peut pas partager l’atome, tandis qu’un noyau frais `(1/2, 1/2)` réalise la cible. C’est un garde-fou rationnel du laboratoire, pas une reproduction de la construction Coulomb; il n’est pas figé par empreinte ici.

La preuve de l’égalité des infima découpe les composantes séparées en petites cellules, apparie les masses cellule-produit à un plan optimal, puis utilise l’absolue continuité pour fabriquer des cartes ayant ces masses; la séparation contrôle l’oscillation du coût par une borne de l’ordre de `6δ/η²`. Cette approximation s’appuie sur des sources continues non atomiques et sur une géométrie qui n’existe pas dans le modèle fini à mémoires. Elle ne prouve ni attainment ni non-attainment pour les noyaux causaux du laboratoire.

**Décision :** piste de transfert limitée mais utile sous forme de lemme de capacité rationnel, si une preuve locale établit un support forcé de branches. Aucun impact direct sur les trente mixtes restantes ni sur `H0 ∪ H1` n’est établi.

## 374 — stabilité au tiers des applications de Brenier

Le théorème étudié suppose une source uniforme sur un compact convexe de dimension pleine dans `Rᵈ`, `d ≥ 2`, un coût quadratique, et des mesures cibles arbitraires sur un compact fixé. Les applications optimales sont uniques et leur distance `L²` est majorée par une constante fois `W₂(μ,ν)^(1/3)`; l’exposant est annoncé optimal, déjà pour des cibles à trois atomes. La constante ne dépend pas du nombre d’atomes, de leurs masses ni de leur séparation. Les hypothèses et l’énoncé sont dans `introduction.tex` et `finite_stability.tex`; la sharpness est traitée dans `sharpness.tex`.

L’argument est spécifique à une famille semi-discrète géométrique : cellules de Laguerre, intégrales exactes de leurs faces, Laplacien pondéré du graphe d’adjacence (noyau les constantes), contrôle des moments des cellules et interpolation convexe. Le calcul de moments fournit une estimation uniforme des perturbations de sites; la dernière étape convertit le contrôle des potentiels en exposant `1/3`. Il n’y a pas d’application Brenier, de source convexe uniforme ou de distance `W₂` dans l’interface finie du laboratoire. En particulier, « constante indépendante du nombre d’atomes » ne signifie pas stabilité uniforme pour les politiques causales finies.

**Décision :** analogie méthodologique, sans transfert démontré. Elle pourrait inspirer une preuve si une future question du laboratoire introduit explicitement une famille de coûts convexes/géométriques et une métrique de perturbation des marges. Pour le problème CO72 courant, aucune action algorithmique ou borne nouvelle ne suit du papier.

## 087 — ce que les certificats rationnels apportent réellement

Je n’évalue ici ni ne revendique le théorème complet de Mahler. Les sections scalaires et « segments » et les scripts associés montrent une architecture de certificat : calcul fini exact aux nœuds rationnels, interpolation analytique entre nœuds, puis bornes de queue séparées. Les décimales finies sont interprétées comme rationnels exacts; des intervalles rationnels à arrondi dirigé encadrent des fonctions non polynomiales, et les identités polynomiales sont contrôlées par arithmétique exacte. Les scripts lus utilisent `Fraction`/entiers pour les intervalles et bornes de racines; la synthèse de polynômes utilise SymPy rationnel. La preuve analytique entre nœuds et dans la queue est indispensable : les valeurs nodales seules ne certifient pas l’inégalité continue.

Pour le laboratoire, la contribution est une discipline de certificat, non une méthode de transport nouvelle. Si un futur lemme réduit une inégalité de masses à des expressions avec racines, logarithmes ou exponentielles, on peut encadrer ces expressions par intervalles rationnels et séparer explicitement le contrôle discret de l’argument analytique. Les objectifs présents sont surtout finis et rationnels; un solveur flottant ou une grille ne doit pas remplacer les certificats existants. Les manipulations Bernstein de polynômes ne sont pas comptées comme apport nouveau ici : l’audit du 11 octobre traite déjà ce thème.

Limite pratique observée : le reproducteur du package 087 lit `SOURCE-MANIFEST.json`. La vérification séparée du parent par lecture de l’arbre Git au commit épinglé (133 955 chemins) n’y trouve aucune occurrence; l’absence concerne donc l’arbre amont, pas seulement la copie matérialisée. Le reproducteur n’a pas été lancé. Aucun script n’a été exécuté et aucune sortie de vérification n’est revendiquée. Les scripts ont été lus statiquement seulement; SymPy est une dépendance déclarée de la chaîne de polynômes, tandis que le laboratoire exige des certificats Python standard/rationnels.

## État de la formalisation Lean

Pour 373 et 374, les pages `lean/docs` décrivent le périmètre de formalisation et `lean/ComparatorChallenges/*.lean` fournit les déclarations/terminaisons de comparateur; les fichiers JSON associent les noms de cible à des modules tels que `OAI.Analysis.CoulombTransport.Main` et `OAI.Analysis.Brenier.Stability`. Les déclarations de comparateur examinées se terminent par `sorry`. Cela établit uniquement qu’il s’agit de cibles de comparaison incomplètes dans ces fichiers. Le code source des modules d’implémentation référencés n’est pas présent dans l’instantané lu : aucun corps de preuve ni chaîne d’axiomes importés n’a été inspecté. Aucun build Lean n’a été réalisé. Ainsi, ni « preuve Lean complète », ni « théorème importé vérifié », ni « compilation » ne sont revendiqués.

Pour 087, `lean/docs/087.md` précise que la formalisation ne couvre pas l’inégalité fonctionnelle complète; le challenge `lean/ComparatorChallenges/GeneralMahler.lean` du théorème général lu est lui-même une cible terminée par `sorry`. Là encore, cela ne permet pas de conclure sur une implémentation absente du clone. Le statut est « énoncé-cible comparateur lu; preuve d’implémentation non inspectée; compilation non réalisée ».

## Bilan et suites possibles

1. **Suite la plus concrète :** formuler et vérifier un lemme de capacité de branches pour un noyau fini, puis l’appliquer uniquement à un support CO72 déjà certifié. Les masses rationnelles permettent un contrôle exact simple. Il faut d’abord démontrer que le support ou les contraintes causalité/mémoire forcent la quantité de masse utilisée dans l’inégalité.
2. **Ne pas importer le théorème 373 comme obstruction au jalon 72 :** le papier porte sur des cartes déterministes continues et un coût Coulomb; le noyau fini peut randomiser et le coût/protocole sont autres.
3. **Ne pas importer l’exposant 1/3 du 374 :** ses hypothèses géométriques et sa métrique ne sont pas celles du problème fini.
4. **Réutilisation prudente de 087 :** seulement si un certificat futur fait intervenir des fonctions non polynomiales; garder rationnels les bornes et prouver séparément interpolation et queue. Pas de dépendance SymPy dans le vérificateur standard du laboratoire sans décision spécifique.

Le résultat 373 est rapporté comme énoncé et mécanisme de preuve inspectés, non comme certification indépendante de toute la construction. Les preuves actuelles, les trente étiquettes restantes, la borne 32 et le degré 6 ne sont pas modifiés par cet audit. Sources et lignes effectivement lues : `source_hashes.json`; journal de périmètre et limites : `session.md`.
