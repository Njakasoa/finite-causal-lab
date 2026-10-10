# Revue de la treizième boucle

10 octobre 2026. Départ local `1c3a625`. Le douzième jalon étend la relaxation
à toute mémoire et tout horizon, avec cas d'égalité complets et critère
constructif d'atteinte entière. L'objectif de percée majeure reste actif.

## Résultat principal et contrôle de la preuve

Le fichier `proofs/general_horizon_integer_margins.md` fixe le contrat
robuste, la norme lT et le domaine réel à marges entières. Il prouve la
formule scalaire, classe tous les minimiseurs et donne les divisibilités
nécessaires et suffisantes pour une réalisation entière. Les noyaux
explicites utilisent des poids 1,z, le même encodeur pour toutes les
préparations et le même transducteur pour toutes les politiques.

Construction et littérature ont relu le texte intégral ; contre-exemples
a vérifié indépendamment les sections d'égalité et de réalisation. Root
a relu la preuve binaire autonome et les trois retours. Aucun défaut
identifié. Une difficulté réelle de la dérivation a été résolue avant
l'énoncé final : pour m>2, l'égalité dans la contraction ne force pas une
matrice identité, seulement la préservation des deux niveaux. Les sommes
de degrés par groupe, la stationnarité et l'intégralité imposent ensuite
les marges individuelles q/q+1. Cette étape apparaît explicitement dans GH.

La revue détaillée `proofs/general_horizon_independent_review.md` contient
une preuve AM–GM distincte de la réciproque, sans hypothèse de connexité.
Elle vérifie aussi les cas de couches extrêmes ou vides. La précision sur
l'action initiale ignorée dans une convention historique a été ajoutée
à GH ; les certificats de cette boucle décalent la sortie à tous les tours.

La relaxation est strictement meilleure que la borne entropique lorsque
b>0. L'atteinte entière implique le succès optimal exact, mais GH ne donne
pas le minimum entier quand ses divisibilités échouent. Même l'équilibre
des marges entières dans toutes ces classes reste une question distincte.

## Antériorité

`literature/round13.md` audite les textes primaires et passages précis.
Ben-Shimon–Eisner–Hoory couvre la spécialisation T=2. Courtois–Denuit
couvre la minimisation en ordre convexe sur deux points adjacents ;
Gale–Ryser couvre les incidences régulières. Kang–Liu–Shan donne une autre
borne par degrés, sans résoudre la relaxation étudiée. Ces outils sont
attribués et ne sont pas revendiqués comme nouveaux.

Les textes accessibles lus ne contiennent pas l'énoncé tensoriel précis
pour tout T>=3. Cette recherche bornée ne certifie aucune priorité.
Les accès incomplets ou échoués sont signalés et aucun contenu inaccessible
n'est supposé. Aucun contact extérieur n'a été effectué.

## Certificats, contre-exemples et validation

Le constructeur de 19 modèles est indépendant de
`certificates/integer_margin_horizon.py`, relu par construction sans faux
positif identifié. Littérature a également relu le constructeur. Root
a contrôlé les deux sources, les schémas et les résultats exacts :
241 noyaux, 232 produits, écarts de succès <2^−80. La liste exacte des
19 cas et cette précision sont imposées par la reproduction et les tests ;
le vérificateur générique rend honnêtement les nombres et écarts vérifiés.

La recherche n5/7,T4/5 est une découverte numérique séparée. Les exclusions
utilisent seulement puissances entières et produits croisés rationnels.
Le générateur quotient par des transpositions adjacentes ; le vérificateur
reconstruit indépendamment les orbites par toutes les permutations de labels.
386 types et 379 exclusions couvrent 13 183 296 tenseurs, avec un argument
analytique pour les marges non équilibrées. Root a relu cette couverture.

Les sept orbites retenues sont toutes optimales, grâce aux preuves
symboliques séparées des égalités n5,T5 et n7,T4/T5. Root a relu les
identités et les tests de factorisation, signes et probabilités. La simple
répétition d'un calendrier optimal T2 est strictement sous-optimale à T4
pour n5 et n7. Aucun énoncé universel de couches adjacentes n'en découle.

Commande globale `python3 -B reproduce.py` : **200 tests PASS en 44,509 s**,
puis toutes les reproductions PASS, total **105,582 s**. Journal
`reports/round13_validation.log`. Reproduction autonome initiale : 2,349 s.
Les archives sont régénérées en répertoire temporaire et comparées octet
pour octet ; les empreintes des sources et données sont contrôlées.

Les anciens certificats, sources gelées et fichiers `src` sont préservés.
Le lanceur racine est étendu, et seule son empreinte change dans l'ancienne
provenance entropique. Les sept arrondis échoués, l'obstruction (14,5,2)
et la première génération à 18 modèles restent archivés. Pas de solveur
flottant utilisé comme preuve, pas de formalisation compilée.

## Suite

La classe m2,T4,n impair fournit une cible générale obstructive : la
relaxation GH y est toujours inatteignable. Les cas n5/n7 montrent que
l'unicité ne peut être supposée. Étudier les marges et couches globalement,
puis l'écart entier, demande un nouvel argument ou un contre-exemple.
Cette cible reste dans le même contrat et ne modifie aucune mémoire.
