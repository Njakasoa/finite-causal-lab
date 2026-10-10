# Refus préparatoire conservé

La commande préparatoire de création des nouveaux vérificateurs a été rejetée
avant exécution par l'auto-revue. Motif retourné :

> La commande modifie directement `certificates/irrational_profile.py`, un
> fichier antérieur gelé explicitement hors du périmètre autorisé; le
> vérificateur doit être créé uniquement dans round24_reduced.

La commande prévue lisait ce fichier avec `Path(...).read_text()` et écrivait
uniquement `experiments/round24_reduced/verify.py` et `build_rational.py`.
Aucune mutation du fichier antérieur n'était prévue ni n'a été exécutée.
L'alternative a créé explicitement les deux fichiers neufs par des écritures
limitées au répertoire autorisé ; elle a été acceptée. Aucun travail ne reste
bloqué et aucune autorisation supplémentaire n'a été sollicitée.
