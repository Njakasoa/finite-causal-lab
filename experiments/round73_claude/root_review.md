# Tri de la contrelecture publique par le coordinateur

Le résultat JSON de la seconde tentative indique returncode=0, is_error=false,
terminal_reason=completed et le modèle réel claude-opus-5-5. Le prompt est
identique à celui de la première tentative ; il ne contient que les extraits
publics listés dans public_provenance.json. Les outils étaient désactivés.
Le timeout de 3 600 s n’a été atteint par aucune tentative. L’échec initial
max_output_tokens et toutes ses traces sont conservés.

## Partie retenue comme avis analytique ciblé

La décomposition de KL en corrélation totale K et informations mutuelles
donne Σ I(S_i;W) = I(S_1,…,S_t;W) + K − K_W. Pour W fini et K fini, tous
ces termes sont finis. L’égalité des lois (S_i,W) permet de remplacer la
somme par t fois un terme désigné. La forme sommée ne demande pas cette
égalité. Pour soustraire l’identité projetée et comparer les corrélations
conditionnelles, B doit être indépendant conjointement du tuple et de W.
Une indépendance séparée ne suffit pas. Cette condition doit tenir dans
l’expérience conditionnée si une variable C est ajoutée.

L’appariement par répliques postérieures demande W indépendant du signal
sachant les données sur lesquelles le postérieur est construit. Si W dépend
de l’état antérieur C, ce conditionnement doit l’inclure ; le prior résultant
peut alors être non uniforme. La revue ne vérifie pas les estimations
quantitatives nécessaires pour traiter ce prior dans le théorème gaussien.

La sélection de graine repose sur le succès moyen sous un prior et sur
l’indépendance conjointe (initialisation, graine) vis-à-vis du signal et des
échantillons. Elle ne permet pas d’inverser les quantificateurs en une graine
valable pour chaque signal. Le comptage de padding (T+2)2^M est cohérent
avec l’encodage de l’indice d’arrêt. Il ne borne pas un transcript extérieur.

Le coordinateur a contrôlé les identités finies ci-dessus et les trois
contre-exemples rationnels du lot racine. La revue indépendante Luna est
conservée dans independent_luna_review.md. Ces lectures ne constituent
ni la certification d’un théorème externe global ni une compilation Lean.

## Propositions conservées sans import scientifique

Les observations gaussiennes de singularité et de remplacement borélien
sont des questions de périmètre pour une lecture future ; aucune erreur
du théorème global n’est déduite de sections non auditées.

L’exemple de canal binaire symétrique proposé à la fin de l’avis n’est pas
utilisé dans les affirmations locales. En particulier, le choix optimisé
de t affiché demande un traitement séparé de M=0 ou δ=0 ; la comparaison
SDPI demanderait sa propre source primaire. Les lignes originales restent
intactes dans review.md. Aucun calcul ni nouveauté du labo n’en dépend.

## Statuts distincts

- Deux lemmes publics : lecture analytique ciblée et avis favorable conditionnel.
- Trois contre-exemples classiques : vérification exacte locale avec Fraction.
- Théorèmes externes globaux : non certifiés par ce jalon.
- Formalisation : aucune compilation réalisée.
- Effet sur les cas du labo : aucune nouvelle exclusion, aucun résultat72 modifié.
