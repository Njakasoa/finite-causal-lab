# Audit de la réponse Claude55

Un appel Opus5.5High, sans limite de durée, terminé normalement en
894,349secondes. Le prompt porte seulement sur le lemme générique de
degré joint et sur les sommets de polytopes, sans document du dépôt.

La réponse valide l'ordre des quantificateurs : un même tuple limite,
un même ensemble actif et une même dimension, puis toutes les combinaisons
rationnelles et enfin une combinaison primitive. Elle valide aussi le
passage d'un polytope réel non vide sur K à un sommet dans K, sans nouvelle
extension pour assurer sa nonnégativité dans le plongement réel fixé.
Ces arguments concordent avec la preuve root/Sol préexistante.

Le «gap» de criticalité signalé dans le prompt abrégé n'existe pas dans
la preuve complète : Q54§4 impose explicitement la lissité et l'indépendance
des gradients pour chaque ensemble actif, et écarte les paramètres
exceptionnels ; Q54§6 les utilise au minimiseur choisi. UW55 invoque ce
même chemin et ces mêmes exceptions. L'argument local avec égalités est
donc licite, sans remplacer notre preuve par une règle non lisse.

La variante Gordan proposée n'est pas utilisée. Elle contient d'ailleurs
une incohérence de signe : avec g_j=f_j−f_0 et stationnarité
∇f_0+Σmu_j∇g_j=0, les coefficients sont mu_j=lambda_j, pas−lambda_j.
Ce signe n'affecte aucune étape de notre preuve, qui ne l'importe pas.
La borne de compacité de Q54 se lit F(y_e)≤(M+eC)/(1−e) et ne suppose
pas F≥0 partout. Les avertissements de qualification et de bornitude
sont donc déjà traités dans le texte complet.

Claude annonce des appels d'outils en boucle et un calcul Sympy non retourné.
Ces allégations ne sont pas étayées par des sorties utilisables dans les
archives de cet appel configuré sans outils ; aucun calcul n'en est retenu.
Le comptage NR est une prémisse donnée dans le prompt, vérifiée par les
lectures primaires root/Sol au54, pas par cette réponse.

Les identités de caractérisation du couplage et les marges séparées sont
établies dans UW55, pas supposées depuis cette revue générique. Les suggestions
non utilisées et les affirmations non vérifiées restent conservées dans
response.md. Aucun résultat de nouveauté ou de priorité ne découle de
l'accord des reviewers ; la preuve reste analytique, non compilée.
