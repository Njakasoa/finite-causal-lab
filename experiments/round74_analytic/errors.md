# Échecs et limites conservés74

- Le premier lancement terminal sans élévation échoue avant tout calcul :
  CreateProcess, no such file or directory. Les lectures et calculs locaux
  suivants utilisent /bin/bash,login=false,require_escalated.
- Le premier margin_probe.py utilisait1/k sur un entier Python dans une
  normalisation FME. Il a produit un float, puis AttributeError:
  'float' object has no attribute 'denominator'. Aucun résultat scientifique
  n'a été produit par ce lancement. La source fautive est conservée dans
  margin_probe_initial_failed.py. La correction remplace1/k par Fraction(1)/k,
  et−1/k par Fraction(−1)/k. Le diagnostic corrigé et ses sorties sont gardés.
- margin_probe.py ne traitait initialement comme contradictoire qu'une
  constante négative. Les lignes−q≥0 étaient donc présentes sans le marqueur
  contradictory=True. Leur extraction a ensuite utilisé p,q>0 ; les preuves
  finales n'utilisent pas ce marqueur du pilote.
- Les50 signes non certifiés par la génération FME ne sont pas déclarés
  faisables. Aucune exhaustivité d'un solveur d'infaisabilité n'est affirmée.
- La première reconnaissance de compagnons évaluait des polynômes à un point
  rationnel pour choisir des bornes candidates. Aucune exclusion uniforme
  n'en est dérivée. Le résultat final MG74 est une identité de marges.
- Le témoin48− satisfait seulement quatre intervalles extrémaux indépendants.
  Ses choix de moyennes ne sont pas les marges d'un même couplage.
- Le poids ajouté sur line10 pour109+ est−1. Omettre cette masse serait
  une fausse exclusion de la diagonale ; le raccord DL65/116 est indispensable
  à la conclusion globale présentée.
- Aucun audit primaire externe, appel de service, installation, publication,
  push ou nouveau sous-agent n'est réalisé dans ce sous-lot.
