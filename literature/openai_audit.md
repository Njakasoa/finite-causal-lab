# Audit ciblé du catalogue OpenAI

Consultation : **10 octobre 2026**, date vérifiée par l'environnement et les pages.
Commit consulté : **fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb**, horodaté
2026-10-08T05:20:00Z par l'API GitHub publique. Aucun clone complet effectué.

## Ce qui a été consulté

L'[annonce du 6 octobre 2026](https://openai.com/index/sharing-ai-progress-in-mathematics/)
présente des résultats et des formalisation associées ; elle n'est pas une
preuve des énoncés. Le [README au commit consulté](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/README.md)
décrit 719 manuscrits dans 372 familles, à des stades de vérification différents.
Ces nombres et le taux de formalisation sont des informations du dépôt,
pas des résultats vérifiés par ce laboratoire.

L'[historique](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/history.md)
signale au 7 octobre trois retraits liés à un argument de classes de Weil,
14 corrections de manuscrits et des mises à jour de références dépendantes.
Il est donc incorrect de traiter la collection comme un ensemble uniformément
validé. Les deux manuscrits retenus ci-dessous ne sont pas cités dans cette
liste de corrections ; cela ne certifie pas l'absence de défaut ou d'autre révision.

Le [catalogue](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/CONTENTS.md)
et l'[aperçu](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/overview.tex)
ont été récupérés. Criblage par causalité, mémoire, automates, Markov,
contrôle, adaptation, bisimulation, puis lecture des entrées voisines en
informatique théorique. Les familles 119, 122, 129, 137, 139, 140 ont été
repérées ; les familles 129 et 140 ont fait l'objet d'une lecture de manuscrit
ci-dessous. Ce criblage n'est **pas un audit des 719 preuves**.

## Manuscrits examinés

| Manuscrit primaire | Lecture, énoncé et pertinence | Statut |
|---|---|---|
| [OpenAI, *Memory and precision in noiseless Gaussian regression*, 27 septembre 2026](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/Memory-and-precision-in-noiseless-Gaussian-regression-September-27-2026/paper.pdf) | PDF complet obtenu, 42 pages ; pp.1–5, Déf.1.1, Th.1.2 et Cor.1.3–1.4 lus. Observations gaussiennes exactes indépendantes ; apprenant à mémoire persistante finie, objectif d'estimation angulaire. La borne annoncée lie nombre d'observations, dimension et précision pour mémoire <=A d² bits. Pas d'actions adaptatives sur les observations, ni simulation uniforme des transcripts. La graine partagée admissible y choisit les règles ; notre simulateur n'a pas de registre aléatoire persistant gratuit. | Différence d'objet établie ; outil de comparaison des ressources seulement. Preuve globale non auditée et non compilée. |
| [OpenAI, *An exponential state lower bound for two-way nondeterministic complementation*, 25 septembre 2026](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/An-exponential-state-lower-bound-for-two-way-nondeterministic-complementation-September-25-2026/paper.pdf) | PDF complet obtenu, 18 pages ; pp.1–5, Th.1.1, modèle d'automates, Th.2.1 et Prop.2.3 lus. Complémentation d'automates non déterministes à tête bidirectionnelle sur alphabet croissant. La complexité mesurée compte les états, pas la taille complète de la table. Ce problème de langage reconnu n'a ni noyaux probabilistes, ni TV, ni horizon contrôlé du labo. | Comparaison mémoire pertinente ; ne fournit pas notre profil d'erreur. Preuve globale non auditée et non compilée. |

Les README spécifiques attribuent les deux manuscrits à OpenAI. Aucune
publication en revue confirmée ici. L'absence de Lean/lake dans l'environnement
et l'absence d'exécution du catalogue formel sont consignées : **aucune
formalisation OpenAI n'a été compilée ou validée sémantiquement par ce labo**.
Les mentions Lean du catalogue restent des annonces de disponibilité.

## Traçabilité des téléchargements

Les fichiers de consultation sont temporaires (`/tmp/finite-causal-openai`)
et ne sont pas redistribués. SHA-256 des contenus obtenus :

| Fichier | SHA-256 |
|---|---|
| CONTENTS.md | cc7c0b8a1cdedd845a777e77cf682657308503daf8346c1349e06e9259d063c2 |
| README.md | 5e8878ee04866f52ec942852552b9c28db278f65691c7ab49a87c9e93a9199fd |
| history.md | 41c2a2d470014b3628695c7aabf5fd0c93f6f687621fca172062f22b59ed6a1e |
| overview.tex | aa54c8e14b7647226264045ae846df7ce6803d2ded48aa3183195e45f9f91962 |
| PDF famille 129 | 302292b182622e126913eaa4ee8d73ecdd98b148e3364028a7cb9dfa6ac897b4 |
| PDF famille 140 | a46ccc95821da00954309e8fe793099ff82f03eaa4b6c060d5eac5406571decc |

L'ouverture web des PDF bruts a échoué ; leur téléchargement public par Python
a réussi. `pdftotext` était indisponible ; extraction avec le `pypdf` déjà
installé, sans modification globale. Les sources `.tex` devinées `paper.tex`
et `main.tex` ont renvoyé 404 ; aucun contenu ne leur est attribué.
