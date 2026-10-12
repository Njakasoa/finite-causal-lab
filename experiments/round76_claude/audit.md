# Contre-revue de la consultation publique76

Un unique appel à Claude Opus5.5High a terminé normalement en389,519s,
avec un timeout de3600s et les outils désactivés. Le seul document transmis
est `prompt_prepared.md`, de SHA256
`29434d8b0f51610cf6562ddd1213c9106307fb37be56558d7ce3985df71176d5`.
Le prompt contient des SDP classiques publics et la question de leurs
hypothèses génériques. Aucun fichier, équation ou donnée interne du labo
n'y figure. Le prompt privé74 demeure distinct et n'a pas été transmis.

Le résultat brut est conservé, SHA256
`c15d1fe52ec9d05c77d8d3897ee654422f32b3f45d87d147da6dc1a2d6cb2578`.
Claude indique expressément ne pas avoir accédé à Nie–Ranestad–Sturmfels
et ne pas avoir exécuté son code. Les sources primaires sont donc auditées
par la racine, séparément de cette consultation ; les souvenirs bibliographiques
de Claude ne sont pas importés.

Le cas2×2 retrouve la preuve reconstruite par la racine. Pour le cas3×3,
Claude propose max(-X33), X11=1, X22+2X13=0, X positive semi-définie,
avec dual min(a), Y=[[a,0,b],[0,b,0],[b,0,1]] positive semi-définie.
La preuve d'unicité est directe : X33=0 annule la ligne3, puis X22=0
annule la ligne2 ; au dual a=0 impose b=0. Les optimums sont E11 et E33,
de rang1 chacun, à valeur0. Les deux points stricts annoncés ont leurs
mineurs rationnels exacts vérifiés par `round76/check_public_review.py`.
La droite KKT X=E11+t(E12+E21), Y=E33 a pour mineur principal -t² ;
elle est positive semi-définie seulement en t=0 réel.

Une erreur algébrique précise est corrigée : en notant gij=(XY)ij,
la table de Claude donne b²=g22+2b*g13, alors que le membre de droite
vaut2b². L'identité correcte est b²=g22/2+b*g13. Le vérificateur établit
les deux valeurs et les inclusions réciproques entre l'idéal KKT et
I=(q+b,a,s,r,pb,b²). Aucun résultat ne dépend de l'identité erronée.

Les assertions de minimalité en dimension et nombre de contraintes,
les références de non-dégénérescence rappelées de mémoire et toute borne
uniforme obtenue depuis un degré générique ne sont pas retenues. Le script
proposé par Claude n'est pas exécuté ; la racine vérifie des identités
transcrites et inspectées séparément. Il s'agit de garde-fous classiques,
sans revendication de nouveauté, fermeture causale ou formalisation compilée.

La preuve locale indépendante de la racine, construite avant la lecture du
résultat, figure dans `proofs/sdp_genericity_guards.md`. Sa version3×3
diffère de celle de Claude et a également reçu une contre-revue analytique
Sol6.1Max en lecture seule.
