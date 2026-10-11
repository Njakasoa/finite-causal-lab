# Audit ciblé de openai/math — 11 octobre 2026

## Conclusion

La copie publique a été récupérée et deux agents **Luna Max** ont audité séparément la pertinence mathématique et les formalismes. Les pistes les plus utiles sont des méthodes de certification ; aucun théorème importé ne ferme notre cas196−, ne réduit la borne32 ou ne prouve la couverture H0∪H1. Cet examen ciblé ne tranche pas la nouveauté historique du laboratoire.

Source figée : `fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb` ; copie locale `.research_sources/openai-math`. Les références ci-dessous sont relatives à cette copie. Provenance : `experiments/openai_math_audit/provenance.json`. Aucun programme de ce dépôt ni compilation Lean exécuté pendant cet audit.

## Utilité concrète

| Piste | Vérification effectuée | Transfert au laboratoire |
|---|---|---|
| Certificats matriciels rationnels | Lecture du lemme `rational_ldl_posSemidef`, `lean/OAI/Analysis/LaughlinFock/LDL.lean:27–50`, et de `Certificate16.lean:238–266`. L’identité M=L·diag(d)·Lᵀ et d≥0 impliquent la positivité semi-définie ; les pivots nuls sont admis. L’instance contrôle l’identité avec `decide +kernel` et les pivots avec `fin_cases`/`norm_num`. | Patron concret pour une future formalisation de certificats matriciels finis. Il reste à produire nos données, vérifier leur lien avec le contrat IG/CP/PB et compiler le module. Ne formalise pas à lui seul toute notre preuve. |
| Signes polynomiaux exacts | Lecture des conventions de `preprints/Hellinger-contraction-with-arbitrary-Boolean-output-bias-September-24-2026/build/sections/arithmetic.tex` : Bernstein tensoriel, subdivision rationnelle, intervalles et contrôle du signe des dénominateurs. | Consolider les certificats locaux et leur couverture des frontières. Méthode classique déjà présente dans le labo, pas une nouvelle exclusion. Les certificats de ce manuscrit n’ont pas été rejoués ici. |
| Faces actives et rang tangent | Lecture Luna des sections de géométrie et d’entropie de *Entropy and Face Dimension of the Perfect-Matching Polytope*, détaillée dans `relevance/rapport.md`. | Modèle possible pour organiser les faces dégénérées ; les bornes spécifiques aux appariements doivent être redémontrées pour notre polytope. Aucun transfert automatique de théorème. |
| Énoncés formels et portée | Lecture de `lean/ComparatorChallenges/README.md` et des configurations. Certaines comparaisons ne couvrent explicitement que des résultats auxiliaires. Un `sorry` dans un fichier de défi ne démontre pas un trou dans la solution séparée. | Séparer notre énoncé cible, les hypothèses et le vérificateur ; contrôler la chaîne de dépendances et les axiomes lors d’une compilation future. La simple présence d’un fichier Lean ne certifie pas un théorème. |

## Conséquence pour196−

Le contre-exemple exact archivé dans le travail64 montre que G peut être négatif sur le domaine de marges élargi. Une subdivision de ce même domaine ne peut donc établir G>0 partout. Une suite pertinente serait un certificat utilisant davantage les contraintes de masses et les égalités de stationnarité, avec vérification rationnelle indépendante et traitement des faces. Les multiplicateurs constants et l’essai c(a)=−2(2a−1) ont déjà échoué et restent conservés. Aucun manuscrit lu n’apporte directement le multiplicateur manquant.

## Limites et pistes écartées

L’optimisation d’entropie à marges fixées et la géométrie SDP sont des analogies à examiner sous leurs propres hypothèses ; elles ne s’identifient pas à notre minimax énergétique. Le manuscrit *Incompressible Box Transport and Finite Computation* concerne des écoulements lisses forcés et des codes symboliques à queues infinies : il ne fournit pas de borne pour nos transducteurs à mémoire finie.

Les preuves annoncées dans le catalogue ne sont pas toutes vérifiées par cette revue. Aucun build global, nouvelle dépendance, publication ou changement de licence du laboratoire. Les travaux64 restent distincts de cet audit documentaire. L’objectif de percée majeure demeure ouvert.

## Dossier de revue

- `experiments/openai_math_audit/relevance/rapport.md` : lecture mathématique Luna Max ; trois manuscrits sélectionnés et hypothèses comparées.
- `experiments/openai_math_audit/formal/audit.md` : portée formelle et certificats Luna Max.
- `experiments/openai_math_audit/root_sources.json` : sources contre-lues par le coordinateur et SHA-256.
- `experiments/openai_math_audit/session.md` : notes de session.
