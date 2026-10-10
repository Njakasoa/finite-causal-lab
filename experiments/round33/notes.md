# Session33 — critère de covariance et noyau central

Basee50e42e propre vérifiée. Tour32 classé progrès : preuvesRC/OH/ID,
415tests et reproduction intégralePASS,commitlocal,patch reconstruit1150fichiers.
Objectif majeur actif ; nouveauté et importance externe non établies.

Délégation équilibrée : Sol6.1Max examine l'ordre faible global, sans scan
au départ ; ClaudeOpus5.5High examine localisation/rationalité conditionnelle,
timeout1800s, session2476. Un appel, deux documentsautorisés, pasderelance.
Root dérive un critère nécessaire AC via moments(X,M), suffisant pour les
profils répliqués. Conséquence par dilation rendant rfH entier. En cours de
preuve et revue : ne pas encore considérer ce critère comme acquis.

Découverte préliminaire Pythonstdlib/Fraction : sixcasantérieurs et première
classe répliquée échouant au critère, pourT3..8,m3..24,r1..m−1,q1..49.
Calcul≤1s, aucun solveur, aucune optimisation flottante. Conserver script et
sortie avantcertification ; ce scan ne prouve aucune impossibilité générale.

Jalon intermédiaire : CI.1–5 relus intégralement par Sol, FCL173–174 ajoutés,
STATE/RQ actualisés.20contrôles,13mutations. Sol a identifié analytiquement
un contre-exemple à l’ordre GLOBAL, puis l’unique test ciblé autorisé l’a
confirmé : m28T3r10q93 ; checker/preuve à finaliser. Le cas est rare,
pas central. OV proposé pour découpler rationalité extérieure et ordre ;
40coefficients et deuxfauxfacteurs contrôlés, revue en cours.


### FD33 : degré global au plus six sans localisation, preuve relue

Sol6.1Max a relu intégralement FD et validé son argument analytique :
les115circuits complets par couche conduisent, après restrictions
rationnelles contenant p*, à une seule variation de rang≤4. Dans le régime
T3k1h>0rfH non entier, E et C_IG ont degré≤6, sans supposer V optimal
ni ordre faible. Le point-selle justifie directement la réduction projetée,
y compris les bords singuliers. Critère suffisant FD.1 de rationalité et
polytope rationnel des optima ; la rationalité universelle reste ouverte.
Registre177–178. Le checker exact complète la classification finie ; il
est distinct de la preuve universelle. Aucun résultat de nouveauté historique,
de formalisation compilée ou de portée majeure externe. Objectif actif.
