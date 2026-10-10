# Revue du vingt et unième jalon — boucle22

BR réduit le minimum global IG aux profils équilibrés à l’intérieur de chaque
bloc mode/type. Convexité conjointe étendue, interpolation avec une permutation,
baisse stricte de norme et conservation des conditions CP ont été relues par
root et Sol6.1Max. Cela ne réduit pas aux seuls profils de norme minimale.

FA en déduit au plus4T catégories,4^T masses et un bloc PSD de taille4T+1.
La charge est K delta, avec les multiplicités par mode ; toutes les jauges
peuvent rester dans le bloc PSD, qui encode aussi la condition d’image.
Tous les mineurs principaux sont requis pour l’élimination. À horizon fixé,
Basu–Pollack–Roy donne un degré algébrique borné indépendamment de m,r,s et
un algorithme théorique polynomial en m numérique. Revue finale Sol favorable
sur FA.4–5. Ni temps polynomial en log(m), ni solveur pratique implémenté,
ni rationalité générale, ni optimum fini ne sont affirmés.

MF ferme un cas difficile à profil fixé m24,T12,r5,q74mod95 : énergie
22447514/22539019, quatre circuits avec facteur commun. Le dual porte sur
les24orbites ; il démontre l’optimalité sur P pour ce profil. Il ne compare
pas tous les profils. Le critère général de rationalité exige factorisation
rationnelle et optimum dans l’intérieur relatif de la face considérée.
Root a relu les étapes de restriction quadratique, noyau constant et LP.

Un lot Sol6.1Max et un lot ClaudeOpus5.5High exécuté via la CLI WSL, modèle
servi confirmé. Seuls tâche mathématique et deux documents autorisés envoyés.
Claude confirme BR et propose l’obstruction de comparaison BR.6. Sa remarque
J1 permet à tort une composante duale globale de type : SC impose qu’elle
soit nulle, puisque ce vecteur propre commun a une valeur propre positive
et est orthogonal au profil. Réponse brute conservée ; les autres pistes
spectrales ne sont pas enregistrées comme nouveaux théorèmes vérifiés.

Exploration m5,T3,r2 : un autre profil minimal améliore déjà le profil minimal
médiocre qui motivait la recherche. Les profils non minimaux examinés sont
exclus par des bornes, sans principe universel de face ni de norme minimale.
Les balayages numériques archivés restent bornés. Voir notes de session,
RESULTS du lot MF et audit primaire literature/round22.md.

Validation finale :393tests en52,917s et toutes reproductions exactes,
total131,704s. Le lot22 régénère trois certificats identiques en0,700s,
contrôle50empreintes et rejette huit altérations MF. Dix tests nouveaux
incluent huit mutations BR/FA. L’empreinte historique de reproduce.py a été
mise à jour après vérification préalable de toutes les anciennes empreintes
du fichier entropy_provenance.json ; aucun ancien certificat changé.
