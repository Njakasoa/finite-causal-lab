# Revue scientifique des figures

Les quatre figures épinglées passent le contrôle de cohérence et leurs valeurs exactes concordent avec les formules et témoins cités. Je n’ai pas inspecté de PDF rendu. Le schéma causal est cohérent : le noyau produit la sortie jointe, mais seule la projection $Y_t$ rejoint l’historique du testeur; $S_t$ reste privé pour l’état suivant. L’horloge externe et la graine du testeur restent distinctes des états facturés.

Pour la figure 2, les succès sont exactement $q^{-T}$ aux deux choix $(n,m,q)=(6,3,2)$ et $(6,2,3)$, pour $T=2,\ldots,8$. Les fractions sont exactes; les points de placement et les ordonnées $-\log_2 s$ sont décimaux. La légende précise maintenant que $M=q$ dans le cas divisible par Hölder et par le calendrier diagonal, puis applique l’identité robuste.

Pour la figure 3, les mots $110,101,011$ donnent les partitions affichées, les marges $(1,2)$ dans chaque mode et un succès conditionnel $1/4$ par label sous les propositions uniformes dans les blocs. L’optimalité globale est correctement attribuée aux deux étapes : le théorème d’atteinte GH fixe la valeur du problème de norme, puis le théorème d’identité donne le succès minimax.

Pour la figure 4, les substitutions donnent exactement $1/3$ à $m=9$, $1/2$ à $m=10$, et $1/8$ pour la référence statique à $m=10$. Au seuil d’erreur $1/2$, la formule analytique donne $K=2$ et $m_{\min}=10$. Cette conclusion reste conditionnelle à FCL-054/FCL-033, qui ne sont pas présentés comme une nouvelle preuve Lean.

Le générateur a passé `python3 -B experiments/lab_scientific_review_20261014/figures/figures.py --check` (quatre figures; certificat et TeX cohérents avec les sources épinglées). Ce contrôle établit la cohérence des fichiers, pas les résultats universels. Les empreintes définitives figurent dans le rapport JSON adjacent. Aucun PDF n’a été rendu ou relu dans cette revue.
