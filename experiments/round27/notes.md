# Session27 — profils globaux et classes strictes

Base dd23b6b. Le tour précédent est classé comme progrès : preuves PG/EF/S3,
certificats, reproduction complète et commit local vérifiés. Objectif de
percée majeure toujours actif, sans assimiler une nouvelle borne à une
preuve de nouveauté ou de portée majeure.

Délégation : un lot Sol6.1Max et une invocation ClaudeOpus5.5High à délai
1800s, avec seulement les deux documents autorisés. Pas de redémarrage
sur observation expirée. Les calculs locaux restent séparément bornés à
470s et séquentiels par agent, au plus quatre processus.

Root recherche d’abord les fractions égales avec Tf non entier : zéro sur
1368classes dans m≤48,T≤16. Le calcul est une découverte bornée ; AF démontre
ensuite la divisibilité universelle par réduction de gcd(m,r). Sol relit
l’argument. Avec EF/CG, le critère d’égalité devient fL=fH pour tous IG.
Toute irrationalité globale requiert donc des fractions différentes.

GN combine UR avec AC pour rendre la borne N²/(TN−D) strictement croissante
sur tout le domaine N≥N0,T≥3. Le nouveau seuil des profils non minimaux
est g(N0+2). Il ne prouve pas universellement l’optimalité de N0.

Autres pistes déléguées : obstruction à une preuve par seule convexité et
permutations ; couches extrêmes ; rationalité de profils identiques à T3.
Aucune de ces pistes n’est annoncée comme résolue avant contre-revue.

Essai extrême initial : q3 dans m5T2r1 et m7T3r6 donnait f0, hors de
la branche non triviale du constructeur. Assertion levée avant génération ;
le vérificateur suivant ne trouvait donc aucun fichier. Paramètres corrigés
vers q2 et q4 respectivement, sans ignorer de certificat contradictoire.

Premier essai du moteur EP : le helper historique solve lève AssertionError
pour un système incohérent, au lieu de retourner None. Une base colinéaire
a déclenché cet échec. Correction : exclure les triples affinement dépendants
et convertir seulement ce signal d’incohérence en rejet de candidat. Les
équations et la faisabilité finale sont contrôlées indépendamment.

Deuxième essai EP : absence de mélange primal dans m33. Diagnostic :
le helper suppose des entrées Fraction ; les constantes entières1 ont
introduit une division flottante dans sa première ligne. Aucune valeur
issue de cet essai n’est retenue. Toutes les entrées du helper sont désormais
converties en Fraction avant élimination ; le checker n’importe pas ce helper.

Jalon : EP tous horizons, GM-ext global, AF, GN et TP relus ; les preuves et
leurs limites sont détaillées dans reports/round27_review.md. Lot Sol gelé,
18empreintes ; Claude terminé en632,990s, aucune relance. Certificats root :
huit cas extrêmes, quatre profils EP, douze corruptions rejetées ; Sol :
16profils,13Farkas,6graines et huit corruptions. Aucune formalisation compilée.

Commandes : python3 -B experiments/round27/reproduce.py ; reproduction
complète python3 -B reproduce.py. Les durées et empreintes finales sont dans
reproduction.json et les journaux reports/round27_*.log. Les sorties Claude
sont figées et ne sont jamais réinvoquées par la reproduction.
