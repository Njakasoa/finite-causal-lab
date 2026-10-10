# Contrôles35 — stationnarité du singleton

`build_stationarity.py` encode les coefficients de ST ; le checker indépendant
`check_stationarity.py` n'importe aucun constructeur ni ancien vérificateur.
Il reconstruit les étendues par compte des autres types, contrôle les bornes
rationnelles symboliques en l,r, huit intervalles bilinéaires STRICTS par
leurs coefficients Bernstein et les rangs4/3 des deux formes dures.

Aucune grille de paramètres, aucun solveur flottant, aucune instance IG
irrationnelle annoncée. Seize altérations rejetées. Python standard, une
alarme470secondes par commande, au plus quatre calculs simultanés dans le labo.
La preuve universelle ST est distincte du certificat de coefficients.

Commandes exécutées avec succès :

    python3 -B experiments/round35/build_stationarity.py
    python3 -B experiments/round35/check_stationarity.py experiments/round35/stationarity_certificate.json

La revue Sol a corrigé la portée de l'égalité u=z : si elle est vraie au
potentiel optimal, elle peut être ajoutée comme restriction rationnelle,
même si aucun circuit ne l'impose. Les restrictions imposées par la face
ne créent pas de section binaire ici, ce qui n'exclut pas une valeur de
degré2fortuite. Le brouillon marginal erroné par facteur2est consigné dans
reports/round35_session.md ; il n'est utilisé dans aucune preuve.

ST.4 ajoute32contrôles d’étiquettes, les deux différences linéaires
possibles et24rangs de restrictions. Le checker vérifie aussi les facteurs
rationnels1/4et3/4qui donnent la rationalité lorsque les deux égalités
tiennent. Seize mutations sont rejetées au total.

`check_type_identities.py` est un contrôle indépendant des formules de
Claude :48couplages/potentiels rationnels,288identités de résidus, avec
perturbations de rectangles qui conservent les marges et modifient les
covariances. Les potentiels ne sont pas présupposés optimaux. Il contrôle
aussi les constantes Ω71,τV8/15,Bx−104/213 et20/213du cas extérieur.
Ce sont des contrôles finis de formules, pas des certificats d’optimalité IG.

    python3 -B experiments/round35/check_type_identities.py
    python3 -B experiments/round35/reproduce.py

La reproduction régénère les certificats ST et CH aux octets identiques,
vérifie les empreintes de la revue Claude et n’appelle aucun service.
Les conclusions et limites de Claude sont conservées dans son sous-dossier.
